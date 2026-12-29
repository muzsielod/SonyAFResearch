#!/usr/bin/env python3
"""Read-only PLT and literal-pool inspection for the im.elf AV-CAM address producer."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import struct
from pathlib import Path

from capstone import Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB, CS_MODE_LITTLE_ENDIAN, CS_OP_IMM, CS_OP_MEM
from capstone.arm_const import ARM_REG_PC
from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection

EXPECTED = {
    "a7": {
        "label": "A7",
        "im": ("nflasha15_unpacked_unpacked/bin/im.elf", 23108,
               "1878e474c04fea3599657e60e67b12ac529195d74244a50884d7f6a5ff179a7d"),
        "format_call": 0xB3F0,
        "post_call": 0xB400,
    },
    "a7ii": {
        "label": "A7 II",
        "im": ("nflasha15_unpacked_unpacked/bin/im.elf", 23168,
               "33d629a30d02d5d3cc93ccd7efdabb6e68f39cda494d6f5765d043aa1ef295ff"),
        "format_call": 0xB520,
        "post_call": 0xB530,
    },
}
HEADERS = (0x14, 0x20, 0x2C, 0x30, 0x34)
STRIDES = (12, 16)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def prel31(word: int, place: int) -> int:
    value = word & 0x7FFFFFFF
    if value & 0x40000000:
        value -= 0x80000000
    return (place + value) & 0xFFFFFFFF


def thumb_literal_address(instruction_address: int, displacement: int) -> int:
    return (((instruction_address + 4) & ~3) + displacement) & 0xFFFFFFFF


def relocation_candidates(plt_address: int, target: int, relocation_count: int):
    result = []
    for header in HEADERS:
        for stride in STRIDES:
            delta = target - plt_address - header
            if delta < 0 or delta % stride:
                continue
            index = delta // stride
            if index < relocation_count:
                result.append({
                    "header_size": header,
                    "entry_stride": stride,
                    "relocation_index": index,
                })
    return result


def read_vaddr(elf: ELFFile, address: int, size: int):
    for section in elf.iter_sections():
        start = int(section["sh_addr"])
        length = int(section["sh_size"])
        if length and start <= address and address + size <= start + length:
            offset = address - start
            return section.data()[offset:offset + size], section.name
    return None, None


def c_string_at(elf: ELFFile, address: int):
    data, section_name = read_vaddr(elf, address, 1)
    if data is None:
        return None
    section = next(s for s in elf.iter_sections()
                   if s.name == section_name and int(s["sh_addr"]) <= address <
                   int(s["sh_addr"]) + int(s["sh_size"]))
    offset = address - int(section["sh_addr"])
    raw = section.data()
    end = raw.find(b"\0", offset)
    if end < 0:
        end = min(len(raw), offset + 256)
    value = raw[offset:end]
    if not value:
        return None
    try:
        text = value.decode("utf-8")
    except UnicodeDecodeError:
        return None
    if any(ord(ch) < 32 and ch not in "\t\r\n" for ch in text):
        return None
    return text


def function_bounds(elf: ELFFile, address: int):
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
        start = prel31(word, int(exidx["sh_addr"]) + off) & ~1
        if lower <= start < upper:
            starts.add(start)
    ordered = sorted(starts)
    address &= ~1
    previous = [start for start in ordered if start <= address]
    if not previous:
        raise ValueError("No EHABI function boundary before 0x%x" % address)
    start = previous[-1]
    following = [item for item in ordered if item > start]
    end = following[0] if following else upper
    if not start <= address < end:
        raise ValueError("EHABI range does not contain 0x%x" % address)
    return {"section": text.name, "start": start, "end": end, "size": end - start}


def disassemble(elf: ELFFile, section_name: str, address: int, size: int, mode: int):
    data, _ = read_vaddr(elf, address, size)
    if data is None:
        section = elf.get_section_by_name(section_name)
        start = int(section["sh_addr"])
        raw = section.data()
        off = address - start
        if off < 0 or off >= len(raw):
            return []
        data = raw[off:off + size]
    md = Cs(CS_ARCH_ARM, mode | CS_MODE_LITTLE_ENDIAN)
    md.detail = True
    rows = []
    for ins in md.disasm(data, address):
        calls = []
        literals = []
        for operand in ins.operands:
            if operand.type == CS_OP_IMM and ins.mnemonic in ("bl", "blx"):
                calls.append(int(operand.imm) & 0xFFFFFFFF)
            if operand.type == CS_OP_MEM and operand.mem.base == ARM_REG_PC:
                literals.append({
                    "address": thumb_literal_address(ins.address, int(operand.mem.disp))
                    if mode == CS_MODE_THUMB
                    else (ins.address + 8 + int(operand.mem.disp)) & 0xFFFFFFFF,
                    "displacement": int(operand.mem.disp),
                })
        rows.append({
            "address": ins.address,
            "size": ins.size,
            "bytes": ins.bytes.hex(),
            "mnemonic": ins.mnemonic,
            "operands": ins.op_str,
            "call_targets": calls,
            "literal_references": literals,
        })
    return rows


def get_relocations(elf: ELFFile):
    relplt = elf.get_section_by_name(".rel.plt")
    if relplt is None or not isinstance(relplt, RelocationSection):
        raise ValueError("Missing .rel.plt relocation section")
    symbols = elf.get_section(int(relplt["sh_link"]))
    items = []
    for index, relocation in enumerate(relplt.iter_relocations()):
        symbol = symbols.get_symbol(int(relocation["r_info_sym"]))
        items.append({
            "index": index,
            "symbol": symbol.name,
            "got_address": "0x%x" % int(relocation["r_offset"]),
            "relocation_type": int(relocation["r_info_type"]),
        })
    return items


def enrich_target(elf: ELFFile, target: int, plt_address: int, plt_size: int, relocs):
    candidates = relocation_candidates(plt_address, target, len(relocs))
    enriched = []
    for candidate in candidates:
        index = candidate["relocation_index"]
        row = dict(candidate)
        row.update(relocs[index])
        enriched.append(row)

    inside = plt_address <= target < plt_address + plt_size
    windows = {}
    if inside:
        for mode_name, mode in (("arm", CS_MODE_ARM), ("thumb", CS_MODE_THUMB)):
            rows = disassemble(elf, ".plt", target, 24, mode)
            windows[mode_name] = [
                "0x%08X: %-9s %s [%s]" % (
                    item["address"], item["mnemonic"], item["operands"], item["bytes"]
                )
                for item in rows
            ]
    return {
        "target": "0x%x" % target,
        "inside_plt": inside,
        "relocation_candidates": enriched,
        "instruction_windows": windows,
    }


def literal_details(elf: ELFFile, rows):
    result = []
    for row in rows:
        for literal in row["literal_references"]:
            raw, section_name = read_vaddr(elf, literal["address"], 4)
            word = struct.unpack("<I", raw)[0] if raw else None
            pointer_string = c_string_at(elf, word) if word is not None else None
            direct_string = c_string_at(elf, literal["address"])
            result.append({
                "instruction": "0x%x" % row["address"],
                "instruction_text": "%s %s" % (row["mnemonic"], row["operands"]),
                "literal_address": "0x%x" % literal["address"],
                "literal_section": section_name,
                "literal_word": "0x%x" % word if word is not None else None,
                "pointer_string": pointer_string,
                "direct_string": direct_string,
            })
    return result


def analyze_model(root: Path, model: str):
    cfg = EXPECTED[model]
    relative_path, expected_size, expected_hash = cfg["im"]
    path = root / Path(relative_path)
    if not path.is_file():
        raise ValueError("Missing im.elf: %s" % path)
    raw = path.read_bytes()
    if len(raw) != expected_size or sha256(raw) != expected_hash:
        raise ValueError("%s im.elf identity mismatch (%d bytes, SHA256=%s)" %
                         (model, len(raw), sha256(raw)))
    elf = ELFFile(io.BytesIO(raw))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM" or elf["e_type"] != "ET_EXEC":
        raise ValueError("%s im.elf is not ARM ELF32 ET_EXEC" % model)

    plt = elf.get_section_by_name(".plt")
    relocs = get_relocations(elf)
    plt_address = int(plt["sh_addr"])
    plt_size = int(plt["sh_size"])
    plt_layout_candidates = []
    for header in HEADERS:
        for stride in STRIDES:
            tail = plt_size - header - len(relocs) * stride
            if 0 <= tail < stride:
                plt_layout_candidates.append({
                    "header_size": header,
                    "entry_stride": stride,
                    "trailing_bytes": tail,
                })

    bounds = function_bounds(elf, cfg["format_call"])
    caller_rows = disassemble(elf, bounds["section"], bounds["start"],
                              bounds["size"], CS_MODE_THUMB)
    wrapper_target = next(
        (target for row in caller_rows if row["address"] == cfg["post_call"]
         for target in row["call_targets"]), None
    )
    wrapper_bounds = function_bounds(elf, wrapper_target) if wrapper_target is not None else None
    wrapper_rows = (
        disassemble(elf, wrapper_bounds["section"], wrapper_bounds["start"],
                    wrapper_bounds["size"], CS_MODE_THUMB)
        if wrapper_bounds else []
    )

    caller_calls = []
    for row in caller_rows:
        for target in row["call_targets"]:
            caller_calls.append(enrich_target(
                elf, target, plt_address, plt_size, relocs
            ))
    wrapper_calls = []
    for row in wrapper_rows:
        for target in row["call_targets"]:
            wrapper_calls.append(enrich_target(
                elf, target, plt_address, plt_size, relocs
            ))

    caller_literals = literal_details(elf, caller_rows)
    wrapper_literals = literal_details(elf, wrapper_rows)
    target_windows = []
    for address in (0x8E44, 0x8E50, 0x8E80, 0x8EF8, 0x909C) if model == "a7" else (
        0x8F08, 0x8F14, 0x8F44, 0x8FBC, 0x9160
    ):
        target_windows.append(enrich_target(
            elf, address, plt_address, plt_size, relocs
        ))

    plt_disassembly = disassemble(
        elf, ".plt", plt_address, plt_size, CS_MODE_ARM
    )
    return {
        "label": cfg["label"],
        "im_elf": {
            "path": relative_path,
            "size": len(raw),
            "sha256": sha256(raw),
            "plt": {
                "address": "0x%x" % plt_address,
                "size": plt_size,
                "relocation_count": len(relocs),
                "layout_candidates": plt_layout_candidates,
                "relocations": relocs,
                "arm_disassembly": [
                    "0x%08X: %-9s %s [%s]" % (
                        row["address"], row["mnemonic"], row["operands"], row["bytes"]
                    )
                    for row in plt_disassembly
                ],
            },
            "caller": {
                "range": ["0x%x" % bounds["start"], "0x%x" % bounds["end"]],
                "instructions": [
                    "0x%08X: %-9s %s" % (
                        row["address"], row["mnemonic"], row["operands"]
                    )
                    for row in caller_rows
                ],
                "calls": caller_calls,
                "literal_references": caller_literals,
            },
            "wrapper": {
                "target": "0x%x" % wrapper_target if wrapper_target is not None else None,
                "range": [
                    "0x%x" % wrapper_bounds["start"],
                    "0x%x" % wrapper_bounds["end"],
                ] if wrapper_bounds else None,
                "calls": wrapper_calls,
                "literal_references": wrapper_literals,
            },
            "target_windows": target_windows,
        },
    }


def make_markdown(report):
    lines = [
        "# A7 / A7 II im.elf PLT and AV-CAM address producer inspection",
        "",
        "Read-only ELF inspection. No relocations are applied and no firmware is modified.",
        "",
        "Tool SHA-256: %s." % report["tool"]["sha256"],
        "",
    ]
    for key in ("a7", "a7ii"):
        model = report[key]
        im = model["im_elf"]
        plt = im["plt"]
        lines += [
            "## %s" % model["label"],
            "",
            "- im.elf SHA-256: %s." % im["sha256"],
            "- PLT: %s, size %d bytes; .rel.plt entries: %d." % (
                plt["address"], plt["size"], plt["relocation_count"]
            ),
            "- Section-size layout candidates: %s" % json.dumps(plt["layout_candidates"]),
            "",
            "### Ordered .rel.plt entries",
            "",
            "| Index | Symbol | GOT address | Relocation type |",
            "|---:|---|---:|---:|",
        ]
        lines += [
            "| %d | %s | %s | %d |" % (
                r["index"], r["symbol"], r["got_address"], r["relocation_type"]
            )
            for r in plt["relocations"]
        ]
        lines += ["", "### Caller call targets and candidate PLT mappings", ""]
        lines += [
            "- Target %s; in .plt=%s; candidates=%s" % (
                call["target"], call["inside_plt"],
                json.dumps(call["relocation_candidates"])
            )
            for call in im["caller"]["calls"]
        ]
        lines += ["", "### Caller PC-relative literal references", ""]
        lines += [
            "- %s: literal %s (%s, word %s); pointed string=%s; direct string=%s" % (
                item["instruction"], item["literal_address"],
                item["literal_section"], item["literal_word"],
                json.dumps(item["pointer_string"]),
                json.dumps(item["direct_string"]),
            )
            for item in im["caller"]["literal_references"]
        ]
        lines += ["", "### Wrapper call targets", ""]
        lines += [
            "- Target %s; in .plt=%s; candidates=%s" % (
                call["target"], call["inside_plt"],
                json.dumps(call["relocation_candidates"])
            )
            for call in im["wrapper"]["calls"]
        ]
        lines += ["", "### Direct PLT target windows", ""]
        for target in im["target_windows"]:
            lines += [
                "#### %s" % target["target"],
                "",
                "- Relocation candidates: %s" % json.dumps(target["relocation_candidates"]),
                "",
                "ARM:",
                "~~~asm",
                *target["instruction_windows"].get("arm", []),
                "~~~",
                "",
                "Thumb:",
                "~~~asm",
                *target["instruction_windows"].get("thumb", []),
                "~~~",
                "",
            ]
        lines += ["### Complete .plt ARM disassembly", "", "~~~asm",
                  *plt["arm_disassembly"], "~~~", ""]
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
            "analysis": "im.elf ordered PLT relocation table, call target windows, and literal pools",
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

    print("im.elf PLT / literal-pool inspection complete.")
    print("Tool SHA256=%s" % report["tool"]["sha256"])
    for key in ("a7", "a7ii"):
        im = report[key]["im_elf"]
        print("%s: PLT=%s size=%d .rel.plt=%d layout_candidates=%s" % (
            report[key]["label"], im["plt"]["address"], im["plt"]["size"],
            im["plt"]["relocation_count"], im["plt"]["layout_candidates"]
        ))
        for call in im["caller"]["calls"]:
            print("  call %s -> %s" % (
                call["target"], call["relocation_candidates"]
            ))
        for item in im["caller"]["literal_references"]:
            if item["pointer_string"] or item["direct_string"]:
                print("  literal %s -> %s" % (
                    item["literal_address"],
                    item["pointer_string"] or item["direct_string"]
                ))
    print("JSON: %s" % json_path)
    print("Markdown: %s" % markdown_path)
    print("Firmware files were opened read-only.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
