#!/usr/bin/env python3
"""Read-only targeted ARM ELF analysis for Sony A7 autofocus event wiring."""
from __future__ import annotations
import argparse, io, json, struct
from collections import defaultdict
from pathlib import Path
from capstone import Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB, CS_MODE_LITTLE_ENDIAN, CS_MODE_BIG_ENDIAN, CS_OP_IMM, CS_OP_REG, CS_OP_MEM
from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection
from elftools.elf.sections import SymbolTableSection

NEEDLES = (
    "setPostEventFunc", "s_postEventFunc", "ScalarDaemonIf", "ScalarView",
    "EventHandler", "onSystemEventReceived", "CameraEventFocus",
    "CameraEventAutoFocus", "SDEventMap", "SDComEvent",
    "registerModelEvents", "registerAllModelEvents", "dispatchSystemEvent",
    "isPhaseDetectAF", "getPhaseDetectSensorLensAdapter",
    "requestModelExecuteSetAfAreaModeFlex", "doSetTouchPointInRange",
    "handleFlexSwitchingPoints",
)

def relevant(name):
    return bool(name) and any(x.lower() in name.lower() for x in NEEDLES)

def norm(addr):
    return int(addr) & ~1

def get_symbols(elf):
    seen = set()
    for tab in elf.iter_sections():
        if not isinstance(tab, SymbolTableSection):
            continue
        for sym in tab.iter_symbols():
            ndx = sym["st_shndx"]
            defined = ndx not in ("SHN_UNDEF", 0)
            secname = ""
            if defined and isinstance(ndx, int) and ndx < elf.num_sections():
                secname = elf.get_section(ndx).name
            rec = {
                "name": sym.name, "value": int(sym["st_value"]),
                "address": norm(sym["st_value"]), "size": int(sym["st_size"]),
                "type": sym["st_info"]["type"], "defined": defined,
                "section": secname, "table": tab.name,
            }
            key = tuple(rec.items())
            if key not in seen:
                seen.add(key)
                yield rec

def rel_symbol(elf, sec, rel):
    tab = elf.get_section(sec["sh_link"])
    idx = int(rel["r_info_sym"])
    if isinstance(tab, SymbolTableSection) and 0 <= idx < tab.num_symbols():
        return tab.get_symbol(idx).name
    return ""

def section_for(elf, addr, executable=None):
    for sec in elf.iter_sections():
        start, size, flags = int(sec["sh_addr"]), int(sec["sh_size"]), int(sec["sh_flags"])
        if start <= addr < start + size and (executable is None or bool(flags & 4) == executable):
            return sec
    return None

def plt_map(elf):
    got_names = {}
    for sec in elf.iter_sections():
        if isinstance(sec, RelocationSection) and ".plt" in sec.name:
            for rel in sec.iter_relocations():
                got_names[int(rel["r_offset"])] = rel_symbol(elf, sec, rel)
    endian = CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    mapping = {}
    for sec in elf.iter_sections():
        if sec.name not in (".plt", ".plt.sec", ".iplt") or int(sec["sh_size"]) < 12:
            continue
        md = Cs(CS_ARCH_ARM, CS_MODE_ARM | endian)
        md.detail = True
        decoded = {i.address: i for i in md.disasm(sec.data(), int(sec["sh_addr"]))}
        for ins in decoded.values():
            i2, i3 = decoded.get(ins.address + 4), decoded.get(ins.address + 8)
            if not i2 or not i3 or (ins.mnemonic, i2.mnemonic, i3.mnemonic) != ("add", "add", "ldr"):
                continue
            if len(ins.operands) < 3 or len(i2.operands) < 3 or len(i3.operands) < 2:
                continue
            a, b, c = ins.operands[:3]
            d, e, f = i2.operands[:3]
            g, h = i3.operands[:2]
            if not (a.type == CS_OP_REG and b.type == CS_OP_REG and c.type == CS_OP_IMM and d.type == CS_OP_REG and e.type == CS_OP_REG and f.type == CS_OP_IMM and g.type == CS_OP_REG and h.type == CS_OP_MEM):
                continue
            regs = (ins.reg_name(a.reg), ins.reg_name(b.reg), i2.reg_name(d.reg), i2.reg_name(e.reg), i3.reg_name(g.reg), i3.reg_name(h.mem.base))
            if regs != ("ip", "pc", "ip", "ip", "pc", "ip"):
                continue
            got = (ins.address + 8 + int(c.imm) + int(f.imm) + int(h.mem.disp)) & 0xFFFFFFFF
            if got in got_names and got_names[got]:
                mapping[ins.address] = (got, got_names[got])
    return mapping

def owner_of(objects, addr):
    hits = [x for x in objects if x["address"] <= addr < x["address"] + max(1, x["size"])]
    if hits:
        return "owner: " + ", ".join(x["name"] for x in hits)
    prev = [x for x in objects if x["address"] <= addr]
    nxt = [x for x in objects if x["address"] > addr]
    p = max(prev, key=lambda x:x["address"]) if prev else None
    n = min(nxt, key=lambda x:x["address"]) if nxt else None
    return "previous: " + (f'{p["name"]}@0x{p["address"]:08X}' if p else "none") + "; next: " + (f'{n["name"]}@0x{n["address"]:08X}' if n else "none")

def call_references(elf, funcs, pmap, addr_names):
    endian = CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    out = []
    for fn in funcs:
        sec = section_for(elf, fn["address"], True)
        if sec is None:
            continue
        off = fn["address"] - int(sec["sh_addr"])
        code = sec.data()[off:off + fn["size"]]
        mode = (CS_MODE_THUMB if fn["value"] & 1 else CS_MODE_ARM) | endian
        md = Cs(CS_ARCH_ARM, mode)
        md.detail = True
        for ins in md.disasm(code, fn["address"]):
            if ins.mnemonic not in ("bl", "blx", "b", "b.w") or not ins.operands:
                continue
            op = ins.operands[0]
            if op.type != CS_OP_IMM:
                continue
            target_addr = norm(op.imm)
            plt = pmap.get(target_addr)
            names = addr_names.get(target_addr, [])
            target = plt[1] if plt else "; ".join(names)
            if relevant(target):
                out.append({
                    "caller": fn["name"], "caller_addr": fn["address"],
                    "callsite": ins.address, "instruction": ins.mnemonic,
                    "target": target, "target_addr": target_addr,
                    "got": plt[0] if plt else None,
                    "kind": "PLT" if plt else "local",
                })
    return out

def got_literal_references(elf, pmap):
    wanted = {got: (stub, name) for stub, (got, name) in pmap.items() if relevant(name)}
    if not wanted:
        return []
    endian = CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    fmt = "<I" if elf.little_endian else ">I"
    out = []
    for sec in elf.iter_sections():
        if not (int(sec["sh_flags"]) & 4) or sec["sh_type"] != "SHT_PROGBITS":
            continue
        data, base = sec.data(), int(sec["sh_addr"])
        for mode in (CS_MODE_ARM, CS_MODE_THUMB):
            md = Cs(CS_ARCH_ARM, mode | endian)
            md.detail = True
            for ins in md.disasm(data, base):
                if ins.mnemonic != "ldr" or len(ins.operands) < 2:
                    continue
                mem = ins.operands[1]
                if mem.type != CS_OP_MEM or ins.reg_name(mem.mem.base) != "pc":
                    continue
                lit_addr = (((ins.address + 4) & ~3) if mode == CS_MODE_THUMB else ins.address + 8) + int(mem.mem.disp)
                off = lit_addr - base
                if off < 0 or off + 4 > len(data):
                    continue
                value = struct.unpack_from(fmt, data, off)[0]
                if value in wanted:
                    stub, name = wanted[value]
                    out.append({
                        "section": sec.name, "instruction": ins.address,
                        "literal": lit_addr, "got": value, "plt": stub, "symbol": name,
                    })
    return out

def analyse(path, root):
    elf = ELFFile(io.BytesIO(path.read_bytes()))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM":
        return None
    syms = list(get_symbols(elf))
    defined = [x for x in syms if x["defined"]]
    funcs = [x for x in defined if x["type"] == "STT_FUNC" and x["size"]]
    objects = sorted([x for x in defined if x["type"] == "STT_OBJECT"], key=lambda x:x["address"])
    names = defaultdict(list)
    for x in defined:
        names[x["address"]].append(x["name"])
    pmap = plt_map(elf)

    relocs = []
    for sec in elf.iter_sections():
        if not isinstance(sec, RelocationSection):
            continue
        for rel in sec.iter_relocations():
            symbol = rel_symbol(elf, sec, rel)
            if relevant(symbol):
                off = int(rel["r_offset"])
                relocs.append({
                    "section": sec.name, "offset": off,
                    "type": int(rel["r_info_type"]), "symbol": symbol,
                    "data_owner": owner_of(objects, off),
                })

    imports = [
        {"plt": stub, "got": got, "symbol": name}
        for stub, (got, name) in pmap.items() if relevant(name)
    ]
    calls = call_references(elf, funcs, pmap, names)
    literals = got_literal_references(elf, pmap)
    focus_objects = [
        x for x in objects
        if x["section"] == ".data" and 0x001D1E00 <= x["address"] <= 0x001D2C00
    ]
    selected = [
        x for x in funcs
        if any(k in x["name"] for k in (
            "setPostEventFunc", "ScalarView", "EventHandler",
            "registerModelEvents", "registerAllModelEvents",
            "CameraEventFocus", "CameraEventAutoFocus", "SDComEvent",
            "dispatchSDEvent",
        ))
    ]
    return {
        "file": str(path.relative_to(root)).replace("\\", "/"),
        "plt_count": len(pmap),
        "symbols": [x for x in syms if relevant(x["name"])],
        "imports": imports, "relocations": relocs,
        "calls": calls, "got_literal_refs": literals,
        "focus_data_objects": focus_objects, "selected_functions": selected,
    }

def main():
    ap = argparse.ArgumentParser(description="Read-only Sony A7 AF event cross-reference analysis")
    ap.add_argument("--root", required=True, help="Local extracted firmware dev/ directory")
    ap.add_argument("--output", required=True, help="Markdown report destination")
    ap.add_argument("--json-output", required=True, help="JSON report destination")
    args = ap.parse_args()
    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        ap.error(f"Not a directory: {root}")

    paths = []
    for p in root.rglob("*"):
        if p.is_file():
            try:
                with p.open("rb") as f:
                    if f.read(4) == b"\x7fELF":
                        paths.append(p)
            except OSError:
                pass
    paths.sort()
    results = []
    for p in paths:
        try:
            rec = analyse(p, root)
            if rec and (rec["symbols"] or rec["relocations"] or rec["imports"] or rec["calls"] or rec["got_literal_refs"]):
                results.append(rec)
        except Exception as exc:
            results.append({"file": str(p.relative_to(root)).replace("\\", "/"), "error": f"{type(exc).__name__}: {exc}"})

    lines = [
        "# Sony A7 autofocus event wiring deep-dive", "",
        "> Read-only local ARM ELF analysis. No firmware bytes or instruction dumps are included.", "",
        f"- ELF files scanned: {len(paths)}",
        f"- Files with relevant findings/errors: {len(results)}", "",
    ]
    for r in results:
        lines += [f"## {r['file']}", ""]
        if "error" in r:
            lines += [f"Scan error: {r['error']}", ""]
            continue
        lines.append(f"- Mapped PLT entries: {r['plt_count']}")
        for title, key in (
            ("Relevant imports and PLT stubs", "imports"),
            ("Direct calls and tail branches", "calls"),
            ("PC-relative loads of relevant GOT slots", "got_literal_refs"),
            ("Relevant dynamic relocations", "relocations"),
            ("Named data objects around focus event tables", "focus_data_objects"),
            ("Relevant function definitions", "selected_functions"),
        ):
            rows = r[key]
            if not rows:
                continue
            lines += ["", f"### {title}", ""]
            for x in rows:
                if key == "imports":
                    lines.append(f"- {x['symbol']} | PLT 0x{x['plt']:08X} | GOT 0x{x['got']:08X}")
                elif key == "calls":
                    got = f" | GOT 0x{x['got']:08X}" if x["got"] is not None else ""
                    lines.append(f"- {x['caller']} 0x{x['caller_addr']:08X} | {x['instruction']} 0x{x['callsite']:08X} -> {x['target']} 0x{x['target_addr']:08X} ({x['kind']}{got})")
                elif key == "got_literal_refs":
                    lines.append(f"- {x['section']} instruction 0x{x['instruction']:08X} | literal 0x{x['literal']:08X} = GOT 0x{x['got']:08X} for {x['symbol']} | PLT 0x{x['plt']:08X}")
                elif key == "relocations":
                    lines.append(f"- {x['section']} 0x{x['offset']:08X} -> {x['symbol']} | {x['data_owner']}")
                elif key == "focus_data_objects":
                    lines.append(f"- {x['name']} 0x{x['address']:08X}, size {x['size']}")
                else:
                    lines.append(f"- {x['name']} 0x{x['address']:08X}, size {x['size']}, {x['section']}")
        lines.append("")

    lines += [
        "## Interpretation limits", "",
        "- Imports establish dynamic-link dependencies, not runtime execution.",
        "- Direct branch references are static callsites, not proof of runtime reachability.",
        "- PC-relative GOT loads are candidate indirect-use references and need contextual validation.",
        "- Callback relocations identify stored callback pointers; they do not prove when registration occurs.",
        "- A missing direct call can indicate indirect use, stripped code, or an unused import.", "",
    ]
    out = Path(args.output).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    jp = Path(args.json_output).expanduser().resolve()
    jp.parent.mkdir(parents=True, exist_ok=True)
    jp.write_text(json.dumps({"root": str(root), "elf_count": len(paths), "files": results}, indent=2), encoding="utf-8")
    print(f"ARM ELF files scanned: {len(paths)}")
    print(f"Files with findings/errors: {len(results)}")
    print(f"Markdown: {out} ({out.stat().st_size:,} bytes)")
    print(f"JSON: {jp} ({jp.stat().st_size:,} bytes)")
    print("Firmware files were not modified.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
