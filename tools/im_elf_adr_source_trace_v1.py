#!/usr/bin/env python3
"""Read-only trace of im.elf's AV-CAM address argument and LIRO's adr parameter."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import struct
from pathlib import Path

from capstone import Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB, CS_MODE_LITTLE_ENDIAN, CS_OP_IMM, CS_OP_MEM
from capstone.arm_const import ARM_REG_R7
from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection
from elftools.elf.sections import SymbolTableSection

EXPECTED = {
    "a7": {
        "label": "A7",
        "im": ("nflasha15_unpacked_unpacked/bin/im.elf", 23108,
               "1878e474c04fea3599657e60e67b12ac529195d74244a50884d7f6a5ff179a7d"),
        "liro": ("nflasha15_unpacked_unpacked/kmod/liro.ko", 65160,
                 "7846c11c02d81397284abe6822d00749c45797a3abbb04369004a4b041016a1d"),
        "format_call": 0xB3F0,
        "post_call": 0xB400,
    },
    "a7ii": {
        "label": "A7 II",
        "im": ("nflasha15_unpacked_unpacked/bin/im.elf", 23168,
               "33d629a30d02d5d3cc93ccd7efdabb6e68f39cda494d6f5765d043aa1ef295ff"),
        "liro": ("nflasha15_unpacked_unpacked/kmod/liro.ko", 64632,
                 "901b1e9186680ca3660bb23863de85db073852fd0873b70b4cd4f3e34bb210c6"),
        "format_call": 0xB520,
        "post_call": 0xB530,
    },
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def prel31(word: int, place: int) -> int:
    value = word & 0x7FFFFFFF
    if value & 0x40000000:
        value -= 0x80000000
    return (place + value) & 0xFFFFFFFF


def c_string(data: bytes, offset: int) -> str:
    if offset < 0 or offset >= len(data):
        return ""
    end = data.find(b"\0", offset)
    if end < 0:
        end = len(data)
    return data[offset:end].decode("utf-8", errors="replace")


def ehabi_text_and_starts(elf: ELFFile):
    exidx = elf.get_section_by_name(".ARM.exidx")
    if exidx is None or int(exidx["sh_size"]) % 8:
        raise ValueError("Missing or malformed .ARM.exidx")
    text = elf.get_section(int(exidx["sh_link"]))
    lower = int(text["sh_addr"])
    upper = lower + int(text["sh_size"])
    raw = exidx.data()
    starts = set()
    for off in range(0, len(raw), 8):
        word = struct.unpack_from("<I", raw, off)[0]
        address = prel31(word, int(exidx["sh_addr"]) + off) & ~1
        if lower <= address < upper:
            starts.add(address)
    if not starts:
        raise ValueError("No .ARM.exidx function starts resolved into text")
    return text, sorted(starts)


def function_bounds(elf: ELFFile, address: int):
    text, starts = ehabi_text_and_starts(elf)
    address &= ~1
    previous = [item for item in starts if item <= address]
    if not previous:
        raise ValueError("No EHABI function boundary before 0x%x" % address)
    start = previous[-1]
    following = [item for item in starts if item > start]
    end = following[0] if following else int(text["sh_addr"]) + int(text["sh_size"])
    if not start <= address < end:
        raise ValueError("EHABI range does not contain 0x%x" % address)
    return {"section": text.name, "start": start, "end": end, "size": end - start}


def disassemble_range(elf: ELFFile, bounds: dict, thumb: bool):
    section = elf.get_section_by_name(bounds["section"])
    data = section.data()
    offset = bounds["start"] - int(section["sh_addr"])
    mode = CS_MODE_THUMB if thumb else CS_MODE_ARM
    md = Cs(CS_ARCH_ARM, mode | CS_MODE_LITTLE_ENDIAN)
    md.detail = True
    rows = []
    for ins in md.disasm(data[offset:offset + bounds["size"]], bounds["start"]):
        r7_offsets = []
        calls = []
        for operand in ins.operands:
            if operand.type == CS_OP_MEM and operand.mem.base == ARM_REG_R7:
                r7_offsets.append(int(operand.mem.disp))
        if ins.mnemonic in ("bl", "blx") and ins.operands and ins.operands[0].type == CS_OP_IMM:
            calls.append(int(ins.operands[0].imm) & 0xFFFFFFFF)
        rows.append({
            "address": ins.address,
            "mnemonic": ins.mnemonic,
            "operands": ins.op_str,
            "r7_offsets": r7_offsets,
            "call_targets": calls,
        })
    return rows


def render(rows):
    result = []
    for row in rows:
        line = "0x%08X: %-9s %s" % (row["address"], row["mnemonic"], row["operands"])
        if row["r7_offsets"]:
            line += " ; R7 OFFSETS " + ",".join("0x%x" % value for value in row["r7_offsets"])
        if row["call_targets"]:
            line += " ; CALL " + ",".join("0x%x" % value for value in row["call_targets"])
        result.append(line.rstrip())
    return result


def map_plt_target(elf: ELFFile, target: int):
    plt = elf.get_section_by_name(".plt")
    relplt = elf.get_section_by_name(".rel.plt")
    if plt is None or relplt is None or not isinstance(relplt, RelocationSection):
        return []
    symbols = elf.get_section(int(relplt["sh_link"]))
    base = int(plt["sh_addr"])
    matches = []
    for index, relocation in enumerate(relplt.iter_relocations()):
        symbol = symbols.get_symbol(int(relocation["r_info_sym"]))
        for header_size in (0x14, 0x20, 0x2C, 0x30, 0x34):
            for stride in (12, 16):
                candidate = base + header_size + index * stride
                if candidate == target:
                    matches.append({
                        "symbol": symbol.name,
                        "relocation_index": index,
                        "header_size": header_size,
                        "entry_stride": stride,
                        "got_address": "0x%x" % int(relocation["r_offset"]),
                    })
    return matches


def analyze_im(path: Path, model: str):
    cfg = EXPECTED[model]
    relative_path, expected_size, expected_hash = cfg["im"]
    raw = path.read_bytes()
    if len(raw) != expected_size or sha256(raw) != expected_hash:
        raise ValueError("%s im.elf identity mismatch (%d bytes, SHA256=%s)" %
                         (model, len(raw), sha256(raw)))
    elf = ELFFile(io.BytesIO(raw))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM" or elf["e_type"] != "ET_EXEC":
        raise ValueError("%s im.elf is not ARM ELF32 ET_EXEC" % model)

    caller_bounds = function_bounds(elf, cfg["format_call"])
    caller_rows = disassemble_range(elf, caller_bounds, thumb=True)
    format_row = next((row for row in caller_rows if row["address"] == cfg["format_call"]), None)
    post_row = next((row for row in caller_rows if row["address"] == cfg["post_call"]), None)
    if format_row is None or post_row is None or not format_row["call_targets"]:
        raise ValueError("%s expected formatting or post-format call was not decoded" % model)

    plt_target = format_row["call_targets"][0]
    plt_matches = map_plt_target(elf, plt_target)
    plt_section = elf.get_section_by_name(".plt")
    plt_lower = int(plt_section["sh_addr"])
    plt_upper = plt_lower + int(plt_section["sh_size"])
    if not plt_lower <= plt_target < plt_upper:
        raise ValueError("%s formatting call target is outside .plt" % model)

    wrapper_target = post_row["call_targets"][0] & ~1 if post_row["call_targets"] else None
    if wrapper_target is None:
        raise ValueError("%s post-format wrapper target is not direct" % model)
    wrapper_bounds = function_bounds(elf, wrapper_target)
    wrapper_rows = disassemble_range(elf, wrapper_bounds, thumb=True)
    wrapper_calls = []
    for row in wrapper_rows:
        for target in row["call_targets"]:
            wrapper_calls.append({
                "instruction": "0x%x" % row["address"],
                "target": "0x%x" % target,
                "plt_matches": map_plt_target(elf, target),
            })

    rodata = elf.get_section_by_name(".rodata")
    strings = []
    if rodata:
        data = rodata.data()
        for needle in (b"%s adr=0x%x %s %s", b"fn=/system/av-cam.bin load=1 debug=1"):
            position = data.find(needle)
            strings.append({
                "text": needle.decode("ascii"),
                "found": position >= 0,
                "address": "0x%x" % (int(rodata["sh_addr"]) + position) if position >= 0 else None,
            })

    relevant_frame_refs = [
        row for row in caller_rows
        if any(0x3F0 <= value <= 0x420 for value in row["r7_offsets"])
    ]
    address_slot_refs = [
        row for row in caller_rows if 0x404 in row["r7_offsets"]
    ]

    return {
        "path": relative_path,
        "size": len(raw),
        "sha256": sha256(raw),
        "strings": strings,
        "format_call": {
            "address": "0x%x" % cfg["format_call"],
            "instruction": format_row,
            "plt_target": "0x%x" % plt_target,
            "plt_symbol_matches": plt_matches,
        },
        "caller": {
            "start": "0x%x" % caller_bounds["start"],
            "end": "0x%x" % caller_bounds["end"],
            "instructions": render(caller_rows),
            "r7_0x404_accesses": render(address_slot_refs),
            "r7_nearby_frame_accesses": render(relevant_frame_refs),
        },
        "post_format_call": {
            "address": "0x%x" % cfg["post_call"],
            "target": "0x%x" % wrapper_target,
            "wrapper_range": {
                "start": "0x%x" % wrapper_bounds["start"],
                "end": "0x%x" % wrapper_bounds["end"],
            },
            "instructions": render(wrapper_rows),
            "calls": wrapper_calls,
        },
    }


def symbol_section_name(elf: ELFFile, symbol):
    index = symbol["st_shndx"]
    if isinstance(index, int) and index < elf.num_sections():
        return elf.get_section(index).name
    return str(index)


def rel_addend(target_section, relocation):
    if "r_addend" in relocation.entry:
        return int(relocation["r_addend"])
    offset = int(relocation["r_offset"])
    data = target_section.data()
    if 0 <= offset <= len(data) - 4:
        return struct.unpack_from("<I", data, offset)[0]
    return 0


def analyze_liro(path: Path, model: str):
    cfg = EXPECTED[model]
    relative_path, expected_size, expected_hash = cfg["liro"]
    raw = path.read_bytes()
    if len(raw) != expected_size or sha256(raw) != expected_hash:
        raise ValueError("%s liro.ko identity mismatch (%d bytes, SHA256=%s)" %
                         (model, len(raw), sha256(raw)))
    elf = ELFFile(io.BytesIO(raw))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM" or elf["e_type"] != "ET_REL":
        raise ValueError("%s liro.ko is not ARM ELF32 ET_REL" % model)

    parameter_rows = []
    for relocation_section in elf.iter_sections():
        if not isinstance(relocation_section, RelocationSection):
            continue
        target = elf.get_section(int(relocation_section["sh_info"]))
        if target.name != "__param":
            continue
        symbol_table = elf.get_section(int(relocation_section["sh_link"]))
        groups = {}
        for relocation in relocation_section.iter_relocations():
            offset = int(relocation["r_offset"])
            symbol = symbol_table.get_symbol(int(relocation["r_info_sym"]))
            addend = rel_addend(target, relocation)
            name = ""
            symbol_section = symbol_section_name(elf, symbol)
            if symbol_section.startswith(".rodata"):
                string_section = elf.get_section(int(symbol["st_shndx"]))
                name = c_string(
                    string_section.data(),
                    int(symbol["st_value"]) + addend
                )
            row = {
                "offset": offset,
                "field": offset % 16,
                "type": int(relocation["r_info_type"]),
                "symbol": symbol.name,
                "symbol_section": symbol_section,
                "symbol_value": int(symbol["st_value"]),
                "addend": addend,
                "resolved_offset": int(symbol["st_value"]) + addend,
                "resolved_string": name,
            }
            base = offset - (offset % 16)
            groups.setdefault(base, {})[offset % 16] = row

        for base, fields in sorted(groups.items()):
            name = fields.get(0, {}).get("resolved_string", "")
            if not name:
                continue
            ops = fields.get(4, {})
            arg = fields.get(12, {})
            parameter_rows.append({
                "descriptor_offset": "0x%x" % base,
                "name": name,
                "ops_symbol": ops.get("symbol"),
                "argument_section": arg.get("symbol_section"),
                "argument_symbol": arg.get("symbol"),
                "argument_symbol_value": "0x%x" % arg.get("symbol_value", 0),
                "argument_addend": "0x%x" % arg.get("addend", 0),
                "argument_resolved_offset": "0x%x" % arg.get("resolved_offset", 0),
                "argument_relocation_type": arg.get("type"),
            })

    init_section = elf.get_section_by_name(".init.text")
    init_disassembly = []
    if init_section is None:
        raise ValueError("%s LIRO has no .init.text" % model)
    for symbol_section in elf.iter_sections():
        if not isinstance(symbol_section, SymbolTableSection):
            continue
        for symbol in symbol_section.iter_symbols():
            if symbol.name != "liro_init" or symbol["st_info"]["type"] != "STT_FUNC":
                continue
            start = int(symbol["st_value"]) & ~1
            size = int(symbol["st_size"])
            thumb = bool(int(symbol["st_value"]) & 1)
            mode = CS_MODE_THUMB if thumb else CS_MODE_ARM
            md = Cs(CS_ARCH_ARM, mode | CS_MODE_LITTLE_ENDIAN)
            relative_offset = start - int(init_section["sh_addr"])
            init_disassembly = [
                "0x%08X: %-9s %s" % (ins.address, ins.mnemonic, ins.op_str)
                for ins in md.disasm(
                    init_section.data()[relative_offset:relative_offset + size],
                    start
                )
            ]
            break

    bss_relocations = []
    for relocation_section in elf.iter_sections():
        if not isinstance(relocation_section, RelocationSection):
            continue
        target = elf.get_section(int(relocation_section["sh_info"]))
        if target.name != ".init.text":
            continue
        symbol_table = elf.get_section(int(relocation_section["sh_link"]))
        for relocation in relocation_section.iter_relocations():
            symbol = symbol_table.get_symbol(int(relocation["r_info_sym"]))
            if symbol_section_name(elf, symbol) == ".bss":
                bss_relocations.append({
                    "offset": "0x%x" % int(relocation["r_offset"]),
                    "type": int(relocation["r_info_type"]),
                    "symbol_value": "0x%x" % int(symbol["st_value"]),
                    "addend": "0x%x" % rel_addend(target, relocation),
                    "resolved_bss_offset": "0x%x" % (
                        int(symbol["st_value"]) + rel_addend(target, relocation)
                    ),
                })

    return {
        "path": relative_path,
        "size": len(raw),
        "sha256": sha256(raw),
        "parameters": parameter_rows,
        "liro_init_disassembly": init_disassembly,
        "init_text_bss_relocations": bss_relocations,
    }


def analyze_model(root: Path, model: str):
    cfg = EXPECTED[model]
    im_path = root / Path(cfg["im"][0])
    liro_path = root / Path(cfg["liro"][0])
    if not im_path.is_file():
        raise ValueError("Missing im.elf: %s" % im_path)
    if not liro_path.is_file():
        raise ValueError("Missing liro.ko: %s" % liro_path)
    return {
        "label": cfg["label"],
        "im.elf": analyze_im(im_path, model),
        "liro.ko": analyze_liro(liro_path, model),
    }


def make_markdown(report):
    lines = [
        "# A7 / A7 II AV-CAM address argument and LIRO adr parameter",
        "",
        "Read-only ARM ELF/EHABI trace. Relocations were inspected but not applied.",
        "",
        "Tool SHA-256: %s." % report["tool"]["sha256"],
        "",
    ]
    for key in ("a7", "a7ii"):
        model = report[key]
        im = model["im.elf"]
        liro = model["liro.ko"]
        lines += [
            "## %s" % model["label"],
            "",
            "### im.elf",
            "",
            "- SHA-256: %s." % im["sha256"],
            "- Format call: %s -> PLT %s" % (im["format_call"]["address"], im["format_call"]["plt_target"]),
            "- Exact PLT relocation matches: %s" % json.dumps(im["format_call"]["plt_symbol_matches"]),
            "- Caller EHABI range: %s..%s" % (im["caller"]["start"], im["caller"]["end"]),
            "",
            "#### Instructions accessing r7 + 0x404",
            "~~~asm",
            *im["caller"]["r7_0x404_accesses"],
            "~~~",
            "",
            "#### Nearby frame accesses",
            "~~~asm",
            *im["caller"]["r7_nearby_frame_accesses"],
            "~~~",
            "",
            "#### Complete containing function",
            "~~~asm",
            *im["caller"]["instructions"],
            "~~~",
            "",
            "- Post-format call: %s -> %s" % (im["post_format_call"]["address"], im["post_format_call"]["target"]),
            "- Wrapper EHABI range: %s..%s" % (
                im["post_format_call"]["wrapper_range"]["start"],
                im["post_format_call"]["wrapper_range"]["end"],
            ),
            "#### Wrapper calls",
        ]
        lines += [
            "- %s -> %s; PLT matches: %s" % (
                item["instruction"], item["target"], json.dumps(item["plt_matches"])
            )
            for item in im["post_format_call"]["calls"]
        ]
        lines += ["", "#### Complete wrapper", "~~~asm",
                  *im["post_format_call"]["instructions"], "~~~", "",
                  "### liro.ko", "",
                  "- SHA-256: %s." % liro["sha256"],
                  "",
                  "#### Module parameter descriptors"]
        lines += [
            "- %s: ops=%s; arg=%s+%s; addend=%s" % (
                item["name"], item["ops_symbol"], item["argument_section"],
                item["argument_symbol_value"], item["argument_addend"]
            )
            for item in liro["parameters"]
        ]
        lines += ["", "#### LIRO init references to BSS"]
        lines += [
            "- .init.text+%s -> .bss+%s (R_ARM_%s)" % (
                item["offset"], item["resolved_bss_offset"], item["type"]
            )
            for item in liro["init_text_bss_relocations"]
        ]
        lines += ["", "#### liro_init", "~~~asm",
                  *liro["liro_init_disassembly"], "~~~", ""]
    lines += [
        "## Interpretation limits",
        "",
        "- The formatted value is the second variadic argument after the first %s argument only if the call target is confirmed as snprintf.",
        "- PLT mapping hypotheses are based on the .rel.plt entry order and common ARM PLT header/stride layouts; the matching candidate is reported explicitly.",
        "- LIRO's adr pointer is compared with the .bss location referenced by liro_init; no relocation is applied.",
        "- The observed 0xC0000000 addition is reported as an arithmetic transformation only; its virtual/physical mapping semantics are not assumed.",
        "- The producer of the im.elf frame slot must be visible in the complete caller or remains unresolved.",
        "",
    ]
    return "\n".join(line.rstrip() for line in lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a7-dev-root", type=Path, required=True)
    parser.add_argument("--a7ii-dev-root", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    args = parser.parse_args()
    try:
        report = {
            "schema_version": 1,
            "analysis": "im.elf AV-CAM address variadic argument and LIRO adr parameter",
            "tool": {
                "name": Path(__file__).name,
                "version": "1.0.0",
                "sha256": sha256(Path(__file__).read_bytes()),
            },
            "a7": analyze_model(args.a7_dev_root, "a7"),
            "a7ii": analyze_model(args.a7ii_dev_root, "a7ii"),
        }
        prefix = args.output_prefix.expanduser().resolve()
        prefix.parent.mkdir(parents=True, exist_ok=True)
        json_path = prefix.with_suffix(".json")
        markdown_path = prefix.with_suffix(".md")
        json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        markdown_path.write_text(make_markdown(report), encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, struct.error) as error:
        print("ERROR: %s" % error)
        return 2

    print("AV-CAM address argument / LIRO adr trace complete.")
    print("Tool SHA256=%s" % report["tool"]["sha256"])
    for key in ("a7", "a7ii"):
        model = report[key]
        im = model["im.elf"]
        liro = model["liro.ko"]
        adr = [item for item in liro["parameters"] if item["name"] == "adr"]
        print("%s: format=%s -> PLT=%s PLT matches=%s" % (
            model["label"], im["format_call"]["address"],
            im["format_call"]["plt_target"], im["format_call"]["plt_symbol_matches"]
        ))
        print("  caller=%s..%s; r7+0x404 refs=%d" % (
            im["caller"]["start"], im["caller"]["end"],
            len(im["caller"]["r7_0x404_accesses"])
        ))
        print("  post-format wrapper=%s; calls=%s" % (
            im["post_format_call"]["target"], im["post_format_call"]["calls"]
        ))
        print("  LIRO adr descriptor=%s" % json.dumps(adr))
    print("JSON: %s" % json_path)
    print("Markdown: %s" % markdown_path)
    print("Firmware files were opened read-only; relocation entries were not applied.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
