#!/usr/bin/env python3
"""Read-only A7/A7 II im.elf and LIRO loader control-flow trace."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import struct
from pathlib import Path

from capstone import Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB, CS_MODE_LITTLE_ENDIAN, CS_OP_IMM, CS_OP_MEM
from capstone.arm_const import ARM_REG_PC
from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection
from elftools.elf.sections import SymbolTableSection

EXPECTED = {
    "a7": {
        "label": "A7",
        "im.elf": ("nflasha15_unpacked_unpacked/bin/im.elf", 23108, "1878e474c04fea3599657e60e67b12ac529195d74244a50884d7f6a5ff179a7d"),
        "liro.ko": ("nflasha15_unpacked_unpacked/kmod/liro.ko", 65160, "7846c11c02d81397284abe6822d00749c45797a3abbb04369004a4b041016a1d"),
    },
    "a7ii": {
        "label": "A7 II",
        "im.elf": ("nflasha15_unpacked_unpacked/bin/im.elf", 23168, "33d629a30d02d5d3cc93ccd7efdabb6e68f39cda494d6f5765d043aa1ef295ff"),
        "liro.ko": ("nflasha15_unpacked_unpacked/kmod/liro.ko", 64632, "901b1e9186680ca3660bb23863de85db073852fd0873b70b4cd4f3e34bb210c6"),
    },
}
IM_NEEDLES = (b"fn=/system/av-cam.bin", b"adr=0x%x")
LIRO_NEEDLES = (b"parmtype=adr:uint", b"parmtype=load:int", b"Address not set",
                b"/proc/liro/start", b"Load firmware", b"entry_main", b"entry_pre", b"liro_entry")
SELECT_FUNCTIONS = {
    "liro_init", "init_module", "liro_proc_init", "liro_proc_exit",
    "liro_resume", "liro_suspend", "get_cp_start", "liro_enable_hook",
    "liro_disable_hook", "liro_create_entry", "liro_remove_entry",
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_c_string(data: bytes, offset: int) -> str:
    if offset < 0 or offset >= len(data):
        return ""
    end = data.find(b"\0", offset)
    if end < 0:
        end = len(data)
    return data[offset:end].decode("utf-8", errors="replace")


def find_strings(data: bytes, needles: tuple[bytes, ...]) -> list[dict]:
    out = []
    for m in re.finditer(rb"[\x20-\x7e]{4,}", data):
        value = m.group(0)
        if any(n.lower() in value.lower() for n in needles):
            out.append({"offset": m.start(), "text": value.decode("ascii", errors="replace")})
    return out


def pc_address(address: int, disp: int, thumb: bool) -> int:
    pc = ((address + 4) & ~3) if thumb else address + 8
    return (pc + disp) & 0xFFFFFFFF


def section_at(elf: ELFFile, address: int, executable: bool = False):
    for sec in elf.iter_sections():
        start, size = int(sec["sh_addr"]), int(sec["sh_size"])
        if start <= address < start + size and (not executable or int(sec["sh_flags"]) & 4):
            return sec
    return None


def word_at(elf: ELFFile, address: int):
    sec = section_at(elf, address)
    if sec is None:
        return None
    off = address - int(sec["sh_addr"])
    raw = sec.data()
    return struct.unpack_from("<I", raw, off)[0] if 0 <= off <= len(raw) - 4 else None


def disasm_at(elf: ELFFile, address: int, size: int, thumb: bool) -> list[str]:
    sec = section_at(elf, address, executable=True)
    if sec is None:
        return [f"[No executable section contains 0x{address:x}]"]
    off = address - int(sec["sh_addr"])
    md = Cs(CS_ARCH_ARM, (CS_MODE_THUMB if thumb else CS_MODE_ARM) | CS_MODE_LITTLE_ENDIAN)
    return [f"0x{x.address:08X}: {x.mnemonic:<9} {x.op_str}"
            for x in md.disasm(sec.data()[off:off + size], address)] or ["[No instructions decoded]"]


def analyse_im(path: Path, model: str) -> dict:
    relpath, expected_size, expected_hash = EXPECTED[model]["im.elf"]
    raw = path.read_bytes()
    if len(raw) != expected_size or sha256(raw) != expected_hash:
        raise ValueError(f"{model} im.elf identity mismatch ({len(raw)} bytes, SHA256={sha256(raw)})")
    elf = ELFFile(io.BytesIO(raw))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM" or elf["e_type"] != "ET_EXEC":
        raise ValueError(f"{model} im.elf is not the expected ARM ELF32 ET_EXEC")
    rodata = elf.get_section_by_name(".rodata")
    strings = []
    if rodata:
        base = int(rodata["sh_addr"])
        strings = [{**x, "address": base + x["offset"]} for x in find_strings(rodata.data(), IM_NEEDLES)]
    targets = {x["address"]: x["text"] for x in strings}
    xrefs = {}
    for sec in elf.iter_sections():
        if not (int(sec["sh_flags"]) & 4) or not int(sec["sh_size"]):
            continue
        for mode, thumb in ((CS_MODE_THUMB, True), (CS_MODE_ARM, False)):
            md = Cs(CS_ARCH_ARM, mode | CS_MODE_LITTLE_ENDIAN)
            md.detail, md.skipdata = True, True
            for ins in md.disasm(sec.data(), int(sec["sh_addr"])):
                if not ins.id:  # Capstone skipdata pseudo-instruction, not executable code.
                    continue
                literal = None
                for op in ins.operands:
                    if op.type == CS_OP_MEM and op.mem.base == ARM_REG_PC:
                        literal = pc_address(ins.address, int(op.mem.disp), thumb)
                        break
                hits = []
                if literal in targets:
                    hits.append((literal, "direct_pc_relative"))
                ptr = word_at(elf, literal) if literal is not None else None
                if ptr in targets:
                    hits.append((ptr, "pc_literal_pointer"))
                if ins.mnemonic == "adr":
                    hits += [(int(op.imm), "adr_immediate") for op in ins.operands
                             if op.type == CS_OP_IMM and int(op.imm) in targets]
                for target, kind in hits:
                    key = f"{'thumb' if thumb else 'arm'}@0x{ins.address:x}:{target:x}"
                    xrefs[key] = {
                        "section": sec.name, "instruction_address": ins.address,
                        "mode": "thumb" if thumb else "arm", "instruction": ins.mnemonic,
                        "operands": ins.op_str, "reference_kind": kind,
                        "target_address": target, "target_string": targets[target],
                        "literal_address": literal,
                        "context": disasm_at(elf, max(int(sec["sh_addr"]), ins.address - 0x20),
                                             0x60, thumb),
                    }
    entry = int(elf["e_entry"])
    return {
        "path": relpath, "size": len(raw), "sha256": sha256(raw),
        "entry": f"0x{entry:x}", "strings": strings, "string_xrefs": list(xrefs.values()),
        "entry_disassembly": disasm_at(elf, entry & ~1, 0x180, bool(entry & 1)),
        "executable_sections": [
            {"name": s.name, "address": f"0x{int(s['sh_addr']):x}", "size": int(s["sh_size"])}
            for s in elf.iter_sections() if int(s["sh_flags"]) & 4
        ],
    }


def symbols_and_relocations(elf: ELFFile):
    funcs, all_symbols, relocs, rel_by_section = [], [], [], {}
    for sec in elf.iter_sections():
        if not isinstance(sec, SymbolTableSection):
            continue
        for sym in sec.iter_symbols():
            ndx = sym["st_shndx"]
            secname = elf.get_section(ndx).name if isinstance(ndx, int) and ndx < elf.num_sections() else ""
            item = {"name": sym.name, "value": int(sym["st_value"]), "size": int(sym["st_size"]),
                    "type": sym["st_info"]["type"], "section": secname, "section_index": ndx}
            all_symbols.append(item)
            if item["type"] == "STT_FUNC" and item["size"] and secname:
                funcs.append({**item, "address": item["value"] & ~1, "thumb": bool(item["value"] & 1)})
    for sec in elf.iter_sections():
        if not isinstance(sec, RelocationSection):
            continue
        target = elf.get_section(int(sec["sh_info"]))
        symtab = elf.get_section(int(sec["sh_link"]))
        for rel in sec.iter_relocations():
            sym = symtab.get_symbol(int(rel["r_info_sym"]))
            ndx = sym["st_shndx"]
            sym_sec = elf.get_section(ndx).name if isinstance(ndx, int) and ndx < elf.num_sections() else ""
            row = {"target_section": target.name, "offset": int(rel["r_offset"]),
                   "type": int(rel["r_info_type"]), "symbol": sym.name,
                   "symbol_section": sym_sec, "symbol_value": int(sym["st_value"])}
            relocs.append(row)
            rel_by_section.setdefault(target.name, []).append(row)
    funcs = list({(x["section_index"], x["address"], x["name"]): x for x in funcs}.values())
    funcs.sort(key=lambda x: (x["section"], x["address"], x["name"]))
    return funcs, all_symbols, relocs, rel_by_section


def disasm_function(elf: ELFFile, fn: dict, relocs_by_section: dict) -> list[str]:
    sec = elf.get_section(fn["section_index"])
    off = fn["address"] - int(sec["sh_addr"])
    mode = CS_MODE_THUMB if fn["thumb"] else CS_MODE_ARM
    md = Cs(CS_ARCH_ARM, mode | CS_MODE_LITTLE_ENDIAN)
    annotations = {}
    for r in relocs_by_section.get(sec.name, []):
        annotations.setdefault(r["offset"], []).append(f"R_ARM_{r['type']} {r['symbol'] or r['symbol_section']}")
    out = []
    for ins in md.disasm(sec.data()[off:off + fn["size"]], fn["address"]):
        pos = ins.address - int(sec["sh_addr"])
        note = " ; " + ", ".join(annotations[pos]) if pos in annotations else ""
        out.append(f"0x{ins.address:08X}: {ins.mnemonic:<9} {ins.op_str}{note}")
    return out or ["[No instructions decoded]"]


def analyse_liro(path: Path, model: str) -> dict:
    relpath, expected_size, expected_hash = EXPECTED[model]["liro.ko"]
    raw = path.read_bytes()
    if len(raw) != expected_size or sha256(raw) != expected_hash:
        raise ValueError(f"{model} liro.ko identity mismatch ({len(raw)} bytes, SHA256={sha256(raw)})")
    elf = ELFFile(io.BytesIO(raw))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM" or elf["e_type"] != "ET_REL":
        raise ValueError(f"{model} liro.ko is not the expected ARM ELF32 ET_REL")
    funcs, all_symbols, relocs, rel_by_section = symbols_and_relocations(elf)
    chosen = [f for f in funcs if f["name"] in SELECT_FUNCTIONS]
    chosen += [f for f in funcs if f["section"] == ".init.text"][:40]
    chosen = list({(f["section_index"], f["address"], f["name"]): f for f in chosen}.values())
    chosen.sort(key=lambda x: (x["section"], x["address"], x["name"]))
    disassembly = {f"{f['section']}::{f['name']}@0x{f['address']:x}": disasm_function(elf, f, rel_by_section)
                   for f in chosen}
    str_sections = {s.name: s for s in elf.iter_sections()
                    if s.name.startswith(".rodata") or s.name == ".modinfo"}
    string_relocs = []
    for r in relocs:
        if r["type"] != 2 or r["symbol_section"] not in str_sections:
            continue
        target = elf.get_section_by_name(r["target_section"])
        data = target.data()
        off = r["offset"]
        if off < 0 or off + 4 > len(data):
            continue
        addend = struct.unpack_from("<I", data, off)[0]
        strsec = str_sections[r["symbol_section"]]
        str_off = r["symbol_value"] + addend
        text = read_c_string(strsec.data(), str_off)
        if not text:
            continue
        owners = [f for f in funcs if f["section"] == r["target_section"]
                  and f["address"] <= off < f["address"] + f["size"]]
        owner = min(owners, key=lambda x: x["size"]) if owners else None
        row = {**r, "string_section": strsec.name, "string_offset": str_off, "string": text,
               "owner": owner["name"] if owner else None}
        if owner:
            row["owner_disassembly"] = disasm_function(elf, owner, rel_by_section)
        string_relocs.append(row)
    modinfo = elf.get_section_by_name(".modinfo")
    parameters = [x.decode("ascii", errors="replace") for x in modinfo.data().split(b"\0")
                  if x and b"parm" in x.lower()] if modinfo else []
    param_symbols = [x for x in all_symbols if x["name"] and
                     re.search(r"(^|_)(adr|load|firmware|file)(_|$)", x["name"], re.I)]
    selected_relocs = [r for r in relocs if r["target_section"] in
                       (".init.text", ".init.data", ".data", "__param") or
                       (r["target_section"] == ".text" and r["symbol"] in SELECT_FUNCTIONS)]
    return {
        "path": relpath, "size": len(raw), "sha256": sha256(raw),
        "parameters": parameters, "parameter_symbols": param_symbols,
        "strings": [{ "section": s.name, **x}
                    for s in elf.iter_sections() if s.name in (".rodata", ".rodata.str1.1", ".modinfo")
                    for x in find_strings(s.data(), LIRO_NEEDLES)],
        "function_symbols": funcs, "disassembly": disassembly,
        "string_relocations": string_relocs, "selected_relocations": selected_relocs,
        "relocation_type_counts": {str(t): sum(1 for r in relocs if r["type"] == t)
                                   for t in sorted({r["type"] for r in relocs})},
    }


def analyse_model(root: Path, model: str) -> dict:
    result = {"label": EXPECTED[model]["label"], "files": {}}
    for name in ("im.elf", "liro.ko"):
        relpath = EXPECTED[model][name][0]
        path = root / Path(relpath)
        if not path.is_file():
            raise ValueError(f"{model} {name} not found: {path}")
        result["files"][name] = analyse_im(path, model) if name == "im.elf" else analyse_liro(path, model)
    return result


def make_markdown(report: dict) -> str:
    lines = ["# A7 / A7 II LIRO loader control-flow trace", "",
             "Read-only ARM ELF disassembly and relocation metadata. No relocations were applied and no firmware binary was modified.", "",
             f"Tool SHA-256: {report['tool']['sha256']}.",
             "The im.elf reference scan tests ARM and Thumb decodings; candidate instructions require manual control-flow review.", ""]
    for key in ("a7", "a7ii"):
        model = report[key]
        lines += [f"## {model['label']}", "", "### im.elf", ""]
        im = model["files"]["im.elf"]
        lines += [f"- SHA-256: {im['sha256']}; entry: {im['entry']}.", "#### AV-CAM configuration strings", ""]
        lines += [f"- {x['text']} at 0x{x['address']:08X}" for x in im["strings"]] or ["- No matching strings."]
        lines += ["", "#### String-reference candidates", ""]
        lines += [f"- {x['mode']} {x['section']} 0x{x['instruction_address']:08X}: {x['instruction']} {x['operands']} -> {x['target_string']} ({x['reference_kind']})"
                  for x in im["string_xrefs"]] or ["- No candidates found by this bounded scan."]
        for x in im["string_xrefs"]:
            lines += ["", f"Reference context: {x['mode']} at 0x{x['instruction_address']:08X}", "~~~asm", *x["context"], "~~~"]
        lines += ["", "#### Entry-point instructions", "~~~asm", *im["entry_disassembly"], "~~~", "",
                  "### liro.ko", "", f"- SHA-256: {model['files']['liro.ko']['sha256']}.",
                  "#### Module parameter metadata", ""]
        liro = model["files"]["liro.ko"]
        lines += [f"- {x}" for x in liro["parameters"]] or ["- No parameter metadata found."]
        lines += ["", "#### Parameter-related symbols", ""]
        lines += [f"- {x['name']} value 0x{x['value']:x} section {x['section']}"
                  for x in liro["parameter_symbols"]] or ["- No matching symbols."]
        lines += ["", "#### Loader string relocations", ""]
        lines += [f"- {x['target_section']}+0x{x['offset']:x} -> {x['string_section']}+0x{x['string_offset']:x}: {x['string'].rstrip()} (owner: {x['owner'] or 'unresolved'})"
                  for x in liro["string_relocations"]] or ["- No .rodata ABS32 relocations resolved."]
        for x in liro["string_relocations"]:
            if x.get("owner_disassembly"):
                lines += ["", f"String reference owner: {x['owner']}", "~~~asm", *x["owner_disassembly"], "~~~"]
        lines += ["", "#### Selected function disassembly", ""]
        for name, body in liro["disassembly"].items():
            lines += [f"##### {name}", "~~~asm", *body, "~~~", ""]
        lines += ["#### Selected initialization/data relocations", ""]
        lines += [f"- {x['target_section']}+0x{x['offset']:x} type {x['type']}: {x['symbol'] or x['symbol_section']}"
                  for x in liro["selected_relocations"]] or ["- None."]
        lines.append("")
    lines += ["## Interpretation limits", "",
              "- Strings and module parameter metadata prove the presence of configuration, not execution.",
              "- ET_REL relocation entries are inventoried only; they are not applied.",
              "- This report does not yet establish the final runtime address passed to LIRO or the AV-CAM vtable construction path.",
              "- Mixed ARM/Thumb sweep candidates must be checked against surrounding control flow before reachability is claimed.", ""]
    return "\n".join(line.rstrip() for line in lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--a7-dev-root", type=Path, required=True)
    ap.add_argument("--a7ii-dev-root", type=Path, required=True)
    ap.add_argument("--output-prefix", type=Path, required=True)
    args = ap.parse_args()
    try:
        report = {"schema_version": 1, "analysis": "A7/A7 II im.elf and LIRO module control-flow trace",
                  "tool": {"name": Path(__file__).name, "version": "1.0.0",
                           "sha256": sha256(Path(__file__).read_bytes())},
                  "a7": analyse_model(args.a7_dev_root, "a7"),
                  "a7ii": analyse_model(args.a7ii_dev_root, "a7ii")}
        prefix = args.output_prefix.expanduser().resolve()
        prefix.parent.mkdir(parents=True, exist_ok=True)
        jp, mp = prefix.with_suffix(".json"), prefix.with_suffix(".md")
        jp.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        mp.write_text(make_markdown(report), encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"ERROR: {exc}")
        return 2
    print("LIRO loader control-flow trace complete.")
    print(f"Tool SHA256={report['tool']['sha256']}")
    for key in ("a7", "a7ii"):
        m = report[key]
        print(f"{m['label']}: im.elf string refs={len(m['files']['im.elf']['string_xrefs'])}; "
              f"liro.ko functions={len(m['files']['liro.ko']['disassembly'])}; "
              f"string relocations={len(m['files']['liro.ko']['string_relocations'])}")
    print(f"JSON: {jp}\nMarkdown: {mp}")
    print("Firmware files were opened read-only; relocation entries were not applied.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
