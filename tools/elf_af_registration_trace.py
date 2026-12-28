#!/usr/bin/env python3
"""Targeted read-only trace of Sony A7 focus-event registration and ScalarView setup."""
from __future__ import annotations

import argparse
import io
import json
from pathlib import Path

from capstone import (
    Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB,
    CS_MODE_LITTLE_ENDIAN, CS_MODE_BIG_ENDIAN, CS_OP_IMM,
)
from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection
from elftools.elf.sections import SymbolTableSection

FOCUS_RE = (
    "CameraEventFocus", "CameraEventAutoFocus", "setPostEventFunc",
    "registerAllModelEvents", "registerModelEvents", "ScalarView",
    "EventHandlerWrapper", "SDComEvent",
)

LIBOBJ_FUNCTIONS = (
    "ScalarView6Create",
    "ScalarView12EventHandler",
    "ScalarView11SpecialOpen",
    "ScalarView17TriggerTableEvent",
    "EventHandlerWrapperC1",
    "EventHandlerWrapperC2",
)

SCALAR_FUNCTIONS = (
    "SystemEventIssuerCommon16setPostEventFunc",
    "ScalarDaemonIf16setPostEventFunc",
    "ScalarDaemon16setPostEventFunc",
    "SystemModelGroup22registerAllModelEvents",
    "SystemModel19registerModelEvents",
    "CameraEventFocusModeInitCb",
    "CameraEventAutoFocusModeInitCb",
    "SDComEventC1",
    "SDComEventC2",
    "SDComEvent10initialize",
    "SDComEventGroupElementC1",
    "SDComEventGroupElementC2",
    "EventDispatcher20initializeSDComEventEv",
)

def matches_any(name, needles):
    return any(n in name for n in needles)

def get_symbols(elf):
    results = []
    seen = set()
    for sec in elf.iter_sections():
        if not isinstance(sec, SymbolTableSection):
            continue
        for sym in sec.iter_symbols():
            ndx = sym["st_shndx"]
            defined = ndx not in ("SHN_UNDEF", 0)
            section_name = ""
            if defined and isinstance(ndx, int) and ndx < elf.num_sections():
                section_name = elf.get_section(ndx).name
            item = {
                "name": sym.name,
                "value": int(sym["st_value"]),
                "address": int(sym["st_value"]) & ~1,
                "size": int(sym["st_size"]),
                "type": sym["st_info"]["type"],
                "defined": defined,
                "section": section_name,
            }
            key = tuple(item.items())
            if key not in seen:
                seen.add(key)
                results.append(item)
    return results

def relocation_name(elf, relsec, rel):
    tab = elf.get_section(relsec["sh_link"])
    index = int(rel["r_info_sym"])
    if isinstance(tab, SymbolTableSection) and 0 <= index < tab.num_symbols():
        return tab.get_symbol(index).name
    return ""

def build_plt_map(elf):
    got_names = {}
    for sec in elf.iter_sections():
        if isinstance(sec, RelocationSection) and ".plt" in sec.name:
            for rel in sec.iter_relocations():
                got_names[int(rel["r_offset"])] = relocation_name(elf, sec, rel)

    endian = CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    result = {}
    for sec in elf.iter_sections():
        if sec.name not in (".plt", ".plt.sec", ".iplt"):
            continue
        md = Cs(CS_ARCH_ARM, CS_MODE_ARM | endian)
        md.detail = True
        decoded = {x.address: x for x in md.disasm(sec.data(), int(sec["sh_addr"]))}
        for ins in decoded.values():
            i2, i3 = decoded.get(ins.address + 4), decoded.get(ins.address + 8)
            if not i2 or not i3 or (ins.mnemonic, i2.mnemonic, i3.mnemonic) != ("add", "add", "ldr"):
                continue
            if len(ins.operands) < 3 or len(i2.operands) < 3 or len(i3.operands) < 2:
                continue
            a, b, c = ins.operands[:3]
            d, e, f = i2.operands[:3]
            g, h = i3.operands[:2]
            if not (a.type == b.type == d.type == e.type == g.type == 1 and c.type == f.type == 2 and h.type == 3):
                continue
            regs = (
                ins.reg_name(a.reg), ins.reg_name(b.reg),
                i2.reg_name(d.reg), i2.reg_name(e.reg),
                i3.reg_name(g.reg), i3.reg_name(h.mem.base),
            )
            if regs != ("ip", "pc", "ip", "ip", "pc", "ip"):
                continue
            got = (ins.address + 8 + int(c.imm) + int(f.imm) + int(h.mem.disp)) & 0xFFFFFFFF
            if got in got_names and got_names[got]:
                result[ins.address] = (got, got_names[got])
    return result

def find_text_section(elf, addr):
    for sec in elf.iter_sections():
        start, size, flags = int(sec["sh_addr"]), int(sec["sh_size"]), int(sec["sh_flags"])
        if start <= addr < start + size and flags & 4:
            return sec
    return None

def nearest_object(objects, address):
    owners = [x for x in objects if x["address"] <= address < x["address"] + max(1, x["size"])]
    if owners:
        return "contains: " + ", ".join(x["name"] for x in owners)
    previous = [x for x in objects if x["address"] <= address]
    following = [x for x in objects if x["address"] > address]
    p = max(previous, key=lambda x: x["address"]) if previous else None
    n = min(following, key=lambda x: x["address"]) if following else None
    ptxt = f'{p["name"]}@0x{p["address"]:08X}' if p else "none"
    ntxt = f'{n["name"]}@0x{n["address"]:08X}' if n else "none"
    return f"unowned relocation; previous={ptxt}; next={ntxt}"

def disassemble_symbol(elf, sym, plt_by_address, symbols_by_address):
    sec = find_text_section(elf, sym["address"])
    if sec is None or sym["size"] <= 0:
        return [f"[No executable section for {sym['name']}]"]
    offset = sym["address"] - int(sec["sh_addr"])
    raw = sec.data()[offset:offset + sym["size"]]
    endian = CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    mode = (CS_MODE_THUMB if sym["value"] & 1 else CS_MODE_ARM) | endian
    md = Cs(CS_ARCH_ARM, mode)
    md.detail = True
    out = []
    for ins in md.disasm(raw, sym["address"]):
        annotation = ""
        if ins.mnemonic in ("bl", "blx", "b", "b.w") and ins.operands and ins.operands[0].type == CS_OP_IMM:
            target = int(ins.operands[0].imm) & ~1
            if target in plt_by_address:
                got, name = plt_by_address[target]
                annotation = f" ; PLT -> {name} [GOT 0x{got:08X}]"
            elif target in symbols_by_address:
                annotation = " ; " + " / ".join(symbols_by_address[target][:3])
        out.append(f"0x{ins.address:08X}: {ins.mnemonic:<9} {ins.op_str}{annotation}")
    return out or ["[No instructions decoded]"]

def analyse(path, role):
    elf = ELFFile(io.BytesIO(path.read_bytes()))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM":
        return None
    syms = get_symbols(elf)
    funcs = [x for x in syms if x["defined"] and x["type"] == "STT_FUNC" and x["size"]]
    objects = sorted(
        [x for x in syms if x["defined"] and x["type"] == "STT_OBJECT"],
        key=lambda x: x["address"],
    )
    by_addr = {}
    for s in syms:
        if s["defined"]:
            by_addr.setdefault(s["address"], []).append(s["name"])
    plt = build_plt_map(elf)

    needles = LIBOBJ_FUNCTIONS if role == "libObj" else SCALAR_FUNCTIONS
    selected = [x for x in funcs if matches_any(x["name"], needles)]
    focus_relocations = []
    for relsec in elf.iter_sections():
        if not isinstance(relsec, RelocationSection):
            continue
        for rel in relsec.iter_relocations():
            name = relocation_name(elf, relsec, rel)
            offset = int(rel["r_offset"])
            if matches_any(name, FOCUS_RE) or (role == "libScalarDaemon" and 0x001D2100 <= offset < 0x001D25C8):
                focus_relocations.append({
                    "section": relsec.name,
                    "offset": offset,
                    "type": int(rel["r_info_type"]),
                    "symbol": name,
                    "owner": nearest_object(objects, offset),
                })

    object_window = []
    if role == "libScalarDaemon":
        object_window = [
            x for x in objects
            if 0x001D1F00 <= x["address"] < 0x001D2700
        ]

    return {
        "file": path.name,
        "role": role,
        "symbols": selected,
        "plt": [
            {"stub": a, "got": got, "name": name}
            for a, (got, name) in plt.items()
            if "setPostEventFunc" in name
        ],
        "focus_relocations": focus_relocations,
        "object_window": object_window,
        "disassembly": {
            x["name"]: disassemble_symbol(elf, x, plt, by_addr)
            for x in selected
        },
        "all_functions": funcs,
    }

def main():
    parser = argparse.ArgumentParser(description="Targeted Sony A7 focus registration trace")
    parser.add_argument("--dev", required=True, help="Extracted firmware dev/ directory")
    parser.add_argument("--output", required=True, help="Markdown report destination")
    parser.add_argument("--json-output", required=True, help="JSON report destination")
    args = parser.parse_args()
    root = Path(args.dev).expanduser().resolve()
    if not root.is_dir():
        parser.error(f"Not a directory: {root}")

    targets = {}
    for p in root.rglob("*.so"):
        if p.name in ("libObj.so", "libScalarDaemon.so"):
            targets[p.name] = p
    if "libObj.so" not in targets or "libScalarDaemon.so" not in targets:
        parser.error("Could not locate both libObj.so and libScalarDaemon.so under --dev")

    records = [
        analyse(targets["libObj.so"], "libObj"),
        analyse(targets["libScalarDaemon.so"], "libScalarDaemon"),
    ]

    lines = [
        "# Sony A7 targeted focus registration trace", "",
        "> Read-only local ARM ELF analysis. No firmware binaries or raw data sections are written to the report.", "",
    ]
    for rec in records:
        lines += [f"## {rec['file']} ({rec['role']})", ""]
        if rec["plt"]:
            lines += ["### Post-event setter PLT entries", ""]
            for x in rec["plt"]:
                lines.append(f"- PLT 0x{x['stub']:08X} -> {x['name']} | GOT 0x{x['got']:08X}")
        if rec["object_window"]:
            lines += ["", "### Data objects around focus registration metadata", ""]
            for x in rec["object_window"]:
                lines.append(f"- {x['name']} | 0x{x['address']:08X} | size {x['size']} | {x['section']}")
        if rec["focus_relocations"]:
            lines += ["", "### Focus and callback relocations", ""]
            for x in rec["focus_relocations"]:
                lines.append(f"- {x['section']} 0x{x['offset']:08X} -> {x['symbol']} (type {x['type']}) | {x['owner']}")
        for name, instructions in rec["disassembly"].items():
            lines += ["", f"### Disassembly: {name}", "", "~~~asm"]
            lines += instructions
            lines += ["~~~"]
        lines.append("")

    out = Path(args.output).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    json_path = Path(args.json_output).expanduser().resolve()
    json_path.parent.mkdir(parents=True, exist_ok=True)
    # Omit the full function inventory from JSON to keep it focused.
    compact = []
    for rec in records:
        compact.append({k: v for k, v in rec.items() if k != "all_functions"})
    json_path.write_text(json.dumps({"files": compact}, indent=2), encoding="utf-8")
    print(f"Target libraries analysed: {len(records)}")
    print(f"Markdown: {out} ({out.stat().st_size:,} bytes)")
    print(f"JSON: {json_path} ({json_path.stat().st_size:,} bytes)")
    print("Firmware files were not modified.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
