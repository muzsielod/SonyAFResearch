#!/usr/bin/env python3
"""Read-only Sony A7 callback-wiring and event-table reference analysis."""
from __future__ import annotations

import argparse
import io
import json
import struct
from collections import defaultdict
from pathlib import Path

from capstone import (
    Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB,
    CS_MODE_LITTLE_ENDIAN, CS_MODE_BIG_ENDIAN,
    CS_OP_IMM, CS_OP_REG, CS_OP_MEM,
)
from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection
from elftools.elf.sections import SymbolTableSection

TARGET_NAMES = (
    "setPostEventFunc",
    "onSystemEventReceived",
    "s_postEventFunc",
    "CameraEventFocusModeInitCb",
    "CameraEventAutoFocusModeInitCb",
    "CameraEventFocusStartParamCb",
    "CameraEventFocusDoneEventCb",
    "CameraEventFocusModeEventCb",
    "CameraEventAutoFocusModeEventCb",
    "CameraEventAutoFocusAreaParamCb",
    "CameraEventFocusParamCb",
    "CameraEventFocusAreaInfoEventCb",
    "CameraEventFocusAreaInfoParamCb",
    "CameraEventAutoFocusLightEventCb",
    "g_sdComEventList",
    "g_sdComEventGroupList",
    "ScalarView",
    "EventDispatcher",
    "registerAllModelEvents",
    "registerModelEvents",
)

def relevant(name):
    return bool(name) and any(x.lower() in name.lower() for x in TARGET_NAMES)

def norm(value):
    return int(value) & ~1

def read_symbols(elf):
    seen = set()
    for tab in elf.iter_sections():
        if not isinstance(tab, SymbolTableSection):
            continue
        for sym in tab.iter_symbols():
            ndx = sym["st_shndx"]
            defined = ndx not in ("SHN_UNDEF", 0)
            section_name = ""
            if defined and isinstance(ndx, int) and ndx < elf.num_sections():
                section_name = elf.get_section(ndx).name
            rec = {
                "name": sym.name,
                "value": int(sym["st_value"]),
                "address": norm(sym["st_value"]),
                "size": int(sym["st_size"]),
                "type": sym["st_info"]["type"],
                "defined": defined,
                "section": section_name,
                "table": tab.name,
            }
            key = tuple(rec.items())
            if key not in seen:
                seen.add(key)
                yield rec

def relocation_symbol(elf, sec, rel):
    tab = elf.get_section(sec["sh_link"])
    index = int(rel["r_info_sym"])
    if isinstance(tab, SymbolTableSection) and 0 <= index < tab.num_symbols():
        return tab.get_symbol(index).name
    return ""

def section_for(elf, addr, executable=None):
    for sec in elf.iter_sections():
        start = int(sec["sh_addr"])
        size = int(sec["sh_size"])
        flags = int(sec["sh_flags"])
        if start <= addr < start + size:
            if executable is None or bool(flags & 4) == executable:
                return sec
    return None

def build_plt_map(elf):
    got_names = {}
    for sec in elf.iter_sections():
        if isinstance(sec, RelocationSection) and ".plt" in sec.name:
            for rel in sec.iter_relocations():
                got_names[int(rel["r_offset"])] = relocation_symbol(elf, sec, rel)

    endian = CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    result = {}
    for sec in elf.iter_sections():
        if sec.name not in (".plt", ".plt.sec", ".iplt") or int(sec["sh_size"]) < 12:
            continue
        md = Cs(CS_ARCH_ARM, CS_MODE_ARM | endian)
        md.detail = True
        decoded = {i.address: i for i in md.disasm(sec.data(), int(sec["sh_addr"]))}
        for first in decoded.values():
            second = decoded.get(first.address + 4)
            third = decoded.get(first.address + 8)
            if not second or not third:
                continue
            if (first.mnemonic, second.mnemonic, third.mnemonic) != ("add", "add", "ldr"):
                continue
            if len(first.operands) < 3 or len(second.operands) < 3 or len(third.operands) < 2:
                continue
            a, b, c = first.operands[:3]
            d, e, f = second.operands[:3]
            g, h = third.operands[:2]
            if not (
                a.type == CS_OP_REG and b.type == CS_OP_REG and c.type == CS_OP_IMM
                and d.type == CS_OP_REG and e.type == CS_OP_REG and f.type == CS_OP_IMM
                and g.type == CS_OP_REG and h.type == CS_OP_MEM
            ):
                continue
            regs = (
                first.reg_name(a.reg), first.reg_name(b.reg),
                second.reg_name(d.reg), second.reg_name(e.reg),
                third.reg_name(g.reg), third.reg_name(h.mem.base),
            )
            if regs != ("ip", "pc", "ip", "ip", "pc", "ip"):
                continue
            got = (
                first.address + 8 + int(c.imm) + int(f.imm) + int(h.mem.disp)
            ) & 0xFFFFFFFF
            if got in got_names and got_names[got]:
                result[first.address] = (got, got_names[got])
    return result

def function_records(symbols):
    return [
        s for s in symbols
        if s["defined"] and s["type"] == "STT_FUNC" and s["size"] > 0
    ]

def direct_references(elf, funcs, pmap):
    if not any(relevant(name) for _, name in pmap.values()):
        return []
    endian = CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    results = []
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
            operand = ins.operands[0]
            if operand.type != CS_OP_IMM:
                continue
            dst = norm(operand.imm)
            match = pmap.get(dst)
            if match and relevant(match[1]):
                results.append({
                    "function": fn["name"],
                    "function_address": fn["address"],
                    "site": ins.address,
                    "instruction": ins.mnemonic,
                    "target": match[1],
                    "target_address": dst,
                    "got": match[0],
                    "kind": "direct PLT branch",
                })
    return results

def pc_literal_references(elf, funcs, pmap):
    """Trace PC-relative LDR/ADR constants that equal a target PLT stub or GOT slot."""
    targets = {}
    for stub, (got, name) in pmap.items():
        if relevant(name):
            targets[stub] = {"target": name, "kind": "PLT address", "address": stub}
            targets[stub | 1] = {"target": name, "kind": "Thumb PLT address", "address": stub | 1}
            targets[got] = {"target": name, "kind": "GOT slot address", "address": got}

    if not targets:
        return []
    endian = CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    results = []
    for fn in funcs:
        sec = section_for(elf, fn["address"], True)
        if sec is None:
            continue
        off = fn["address"] - int(sec["sh_addr"])
        code = sec.data()[off:off + fn["size"]]
        mode = (CS_MODE_THUMB if fn["value"] & 1 else CS_MODE_ARM) | endian
        md = Cs(CS_ARCH_ARM, mode)
        md.detail = True
        insns = list(md.disasm(code, fn["address"]))
        for index, ins in enumerate(insns):
            reg = None
            literal_address = None
            value = None
            if ins.mnemonic == "ldr" and len(ins.operands) >= 2:
                dst, mem = ins.operands[0], ins.operands[1]
                if dst.type == CS_OP_REG and mem.type == CS_OP_MEM and ins.reg_name(mem.mem.base) == "pc":
                    reg = ins.reg_name(dst.reg)
                    if mode & CS_MODE_THUMB:
                        literal_address = ((ins.address + 4) & ~3) + int(mem.mem.disp)
                    else:
                        literal_address = ins.address + 8 + int(mem.mem.disp)
            elif ins.mnemonic == "adr" and len(ins.operands) >= 2:
                dst, src = ins.operands[0], ins.operands[1]
                if dst.type == CS_OP_REG and src.type == CS_OP_IMM:
                    reg = ins.reg_name(dst.reg)
                    literal_address = int(src.imm)

            if literal_address is not None:
                if ins.mnemonic == "adr":
                    value = literal_address
                else:
                    literal_sec = section_for(elf, literal_address, None)
                    if literal_sec is not None:
                        raw = literal_sec.data()
                        pos = literal_address - int(literal_sec["sh_addr"])
                        if 0 <= pos <= len(raw) - 4:
                            fmt = "<I" if elf.little_endian else ">I"
                            value = struct.unpack_from(fmt, raw, pos)[0]

            if value not in targets:
                continue

            target = targets[value]
            use = None
            aliases = {reg}
            trace_steps = []
            # Follow simple register copies and GOT dereferences. This catches the
            # common pattern: LDR literal -> GOT slot -> LDR function pointer -> BLX.
            for later in insns[index + 1:index + 32]:
                if later.mnemonic in ("blx", "bx") and later.operands:
                    op = later.operands[0]
                    if op.type == CS_OP_REG and later.reg_name(op.reg) in aliases:
                        use = {
                            "use_site": later.address,
                            "use_instruction": later.mnemonic,
                            "use_type": "indirect branch through loaded target",
                            "trace": trace_steps,
                        }
                        break

                newly_aliased = set()
                if later.mnemonic == "ldr" and len(later.operands) >= 2:
                    dstop, memop = later.operands[0], later.operands[1]
                    if dstop.type == CS_OP_REG and memop.type == CS_OP_MEM:
                        dst_name = later.reg_name(dstop.reg)
                        base_name = later.reg_name(memop.mem.base)
                        if base_name in aliases:
                            newly_aliased.add(dst_name)
                            trace_steps.append({
                                "site": later.address,
                                "operation": "dereference",
                                "register": dst_name,
                            })
                if later.mnemonic.startswith("mov") and len(later.operands) >= 2:
                    dstop, srcop = later.operands[0], later.operands[1]
                    if dstop.type == CS_OP_REG and srcop.type == CS_OP_REG:
                        dname, sname = later.reg_name(dstop.reg), later.reg_name(srcop.reg)
                        if sname in aliases:
                            newly_aliased.add(dname)
                            trace_steps.append({
                                "site": later.address,
                                "operation": "register copy",
                                "register": dname,
                            })

                try:
                    _, written = later.regs_access()
                    written_names = {later.reg_name(x) for x in written}
                except Exception:
                    written_names = set()
                aliases.difference_update(written_names - newly_aliased)
                aliases.update(newly_aliased)

            results.append({
                "function": fn["name"],
                "function_address": fn["address"],
                "load_site": ins.address,
                "literal_address": literal_address,
                "loaded_value": value,
                "target": target["target"],
                "target_kind": target["kind"],
                "target_address": target["address"],
                "loaded_register": reg,
                "use": use,
            })
    return results

def table_relocations(elf, symbols):
    tables = [
        s for s in symbols
        if s["defined"] and s["type"] == "STT_OBJECT"
        and s["name"] in (
            "_ZN12SCALARDAEMON16g_sdComEventListE",
            "_ZN12SCALARDAEMON21g_sdComEventGroupListE",
        )
    ]
    results = []
    for table in tables:
        start, end = table["address"], table["address"] + table["size"]
        entries = []
        for sec in elf.iter_sections():
            if not isinstance(sec, RelocationSection):
                continue
            for rel in sec.iter_relocations():
                offset = int(rel["r_offset"])
                if start <= offset < end:
                    entries.append({
                        "relative_offset": offset - start,
                        "address": offset,
                        "section": sec.name,
                        "relocation_type": int(rel["r_info_type"]),
                        "symbol": relocation_symbol(elf, sec, rel),
                    })
        entries.sort(key=lambda x: x["relative_offset"])
        results.append({
            "name": table["name"],
            "address": start,
            "size": table["size"],
            "entries": entries,
        })
    return results

def analyse_file(path, root):
    elf = ELFFile(io.BytesIO(path.read_bytes()))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM":
        return None
    symbols = list(read_symbols(elf))
    funcs = function_records(symbols)
    plt = build_plt_map(elf)
    imports = [
        {"stub": stub, "got": got, "symbol": name}
        for stub, (got, name) in plt.items() if relevant(name)
    ]
    targets = [
        s for s in symbols
        if s["defined"] and (
            "setPostEventFunc" in s["name"]
            or "onSystemEventReceived" in s["name"]
            or "CameraEvent" in s["name"] and ("Focus" in s["name"] or "AutoFocus" in s["name"])
        )
    ]
    relocs = []
    for sec in elf.iter_sections():
        if not isinstance(sec, RelocationSection):
            continue
        for rel in sec.iter_relocations():
            name = relocation_symbol(elf, sec, rel)
            if relevant(name):
                relocs.append({
                    "section": sec.name,
                    "offset": int(rel["r_offset"]),
                    "type": int(rel["r_info_type"]),
                    "symbol": name,
                })
    return {
        "file": str(path.relative_to(root)).replace("\\", "/"),
        "imports": imports,
        "targets": targets,
        "relocations": relocs,
        "direct_refs": direct_references(elf, funcs, plt),
        "pointer_refs": pc_literal_references(elf, funcs, plt),
        "event_tables": table_relocations(elf, symbols),
    }

def main():
    parser = argparse.ArgumentParser(description="Read-only Sony A7 callback wiring scan")
    parser.add_argument("--root", required=True, help="Local extracted firmware dev/ directory")
    parser.add_argument("--output", required=True, help="Markdown report destination")
    parser.add_argument("--json-output", required=True, help="JSON report destination")
    args = parser.parse_args()
    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        parser.error(f"Not a directory: {root}")

    paths = []
    for p in root.rglob("*"):
        if p.is_file():
            try:
                with p.open("rb") as stream:
                    if stream.read(4) == b"\x7fELF":
                        paths.append(p)
            except OSError:
                pass
    paths.sort()

    results = []
    for path in paths:
        try:
            rec = analyse_file(path, root)
            if rec and (
                rec["imports"] or rec["targets"] or rec["relocations"]
                or rec["direct_refs"] or rec["pointer_refs"] or rec["event_tables"]
            ):
                results.append(rec)
        except Exception as exc:
            results.append({
                "file": str(path.relative_to(root)).replace("\\", "/"),
                "error": f"{type(exc).__name__}: {exc}",
            })

    lines = [
        "# Sony A7 callback installation and event-table analysis", "",
        "> Read-only local ARM ELF analysis. Reports references and relocation metadata, not firmware bytes.", "",
        f"- ELF files scanned: {len(paths)}",
        f"- Files with relevant findings/errors: {len(results)}", "",
    ]
    for rec in results:
        lines += [f"## {rec['file']}", ""]
        if "error" in rec:
            lines += [f"Scan error: {rec['error']}", ""]
            continue
        if rec["imports"]:
            lines += ["### Relevant PLT imports", ""]
            for x in rec["imports"]:
                lines.append(f"- {x['symbol']} | PLT 0x{x['stub']:08X} | GOT 0x{x['got']:08X}")
        if rec["direct_refs"]:
            lines += ["", "### Direct calls or tail branches", ""]
            for x in rec["direct_refs"]:
                lines.append(f"- {x['function']} 0x{x['function_address']:08X}: {x['instruction']} at 0x{x['site']:08X} -> {x['target']} 0x{x['target_address']:08X} | GOT 0x{x['got']:08X}")
        if rec["pointer_refs"]:
            lines += ["", "### PLT/GOT address loaded from PC-relative literal or ADR", ""]
            for x in rec["pointer_refs"]:
                use = "no indirect branch found in following 24 instructions"
                if x["use"]:
                    use = f"{x['use']['use_type']} at 0x{x['use']['use_site']:08X}"
                lines.append(f"- {x['function']} 0x{x['function_address']:08X}: load at 0x{x['load_site']:08X} -> {x['target']} ({x['target_kind']} 0x{x['target_address']:08X}), register {x['loaded_register']}; {use}")
        if rec["relocations"]:
            lines += ["", "### Relevant dynamic relocations", ""]
            for x in rec["relocations"]:
                lines.append(f"- {x['section']} 0x{x['offset']:08X} -> {x['symbol']} (type {x['type']})")
        for table in rec["event_tables"]:
            lines += [
                "", f"### Event table: {table['name']}",
                f"- Address: 0x{table['address']:08X}; size: {table['size']} bytes; relocations: {len(table['entries'])}", "",
            ]
            for x in table["entries"]:
                lines.append(f"- +0x{x['relative_offset']:04X} (0x{x['address']:08X}) -> {x['symbol']} [{x['section']}, type {x['relocation_type']}]")
        lines.append("")

    lines += [
        "## Interpretation limits", "",
        "- A PLT import is a link dependency; only a branch or pointer reference in a function identifies a code use.",
        "- A PC-relative load or ADR is a candidate function-pointer reference; inspect its surrounding instructions before assigning semantics.",
        "- The indirect-use check follows only simple register copies for a short instruction window.",
        "- Event-table relocations identify stored references, not registration timing or runtime execution.",
        "- No match does not prove a function is unused; computed addresses, stripped code and unsupported instruction forms may be missed.", "",
    ]

    out = Path(args.output).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    json_path = Path(args.json_output).expanduser().resolve()
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps({
        "root": str(root),
        "elf_count": len(paths),
        "files": results,
    }, indent=2), encoding="utf-8")

    print(f"ARM ELF files scanned: {len(paths)}")
    print(f"Files with findings/errors: {len(results)}")
    print(f"Markdown: {out} ({out.stat().st_size:,} bytes)")
    print(f"JSON: {json_path} ({json_path.stat().st_size:,} bytes)")
    print("Firmware files were not modified.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
