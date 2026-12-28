#!/usr/bin/env python3
"""Read-only, symbol-guided disassembly of the Sony A7 autofocus control path."""
from __future__ import annotations

import argparse
import io
import json
from pathlib import Path

from capstone import Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB, CS_MODE_LITTLE_ENDIAN, CS_MODE_BIG_ENDIAN, CS_OP_IMM
from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection
from elftools.elf.sections import SymbolTableSection

NEEDLES = {
    "libObj.so": (
        "CmnViewFocus", "isPhaseDetectAF", "PhaseDetect",
        "getPhaseDetectSensorLensAdapter", "getAutoFocusSetVal",
        "isPhaseDifferenceAutoFocusMode",
    ),
    "libScalarDaemon.so": (
        "CommandProcessorCameraAutoFocus",
        "CommandProcessorCameraCancelAutoFocus",
        "CommandProcessorCameraShiftFocusPosition",
        "SystemEventIssuerCamera15afStartForMovie",
        "SystemEventIssuerCamera15afStartForStill",
        "SystemEventIssuerCamera18focusStartForMovie",
        "SystemEventIssuerCamera18focusStartForStill",
        "SystemEventIssuerCamera17focusStopForMovie",
        "SystemEventIssuerCamera17focusStopForStill",
        "SystemEventIssuerCameraParameter16setTouchFlexSpot",
        "SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotSize",
        "SystemEventIssuerCameraParameter18setAfAreaLocalMode",
        "SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotMode",
        "SystemEventIssuerCameraParameter16setAfAreaModeAlt",
        "SystemEventIssuerCameraParameter13setAfAreaMode",
        "SystemEventIssuerCameraParameter12setFocusMode",
        "SystemEventIssuerCommon10issueEvent",
        "SystemEventIssuerCommon16setPostEventFunc",
        "ScalarDaemonIf16setPostEventFunc",
        "ScalarDaemon16setPostEventFunc",
        "FocusAreaPosition27normalizationAfAreaPosition",
        "FocusAreaPosition19getFlexibleSpotSize",
        "FocusAreaPosition17getAfAreaTypeInfo",
        "FocusAreaPosition19getCurrentYUVLayout",
        "FocusAreaPosition22getYUVCoordinateSystem",
        "FocusAreaPosition22getOsdCoordinateSystem",
        "FocusAreaPosition23convertToOsdCoordinates",
        "FocusAreaPosition26convertToScalarCoordinates",
        "CameraEventFocus",
        "CameraEventAutoFocus",
    ),
    "libInfraLensCommunicator.so": ("Lens", "Focus", "AutoFocus", "autofocus", "AF"),
    "libsencore.so": ("Lens", "Focus", "AutoFocus", "autofocus", "AF"),
}
IMPORT_TERMS = ("Focus", "focus", "AutoFocus", "autofocus", "Lens", "lens",
                "PhaseDetect", "issueEvent", "setPostEventFunc")


def read_symbols(elf):
    out, seen = [], set()
    for sec in elf.iter_sections():
        if not isinstance(sec, SymbolTableSection):
            continue
        for sym in sec.iter_symbols():
            ndx = sym["st_shndx"]
            defined = ndx not in ("SHN_UNDEF", 0)
            section = ""
            if defined and isinstance(ndx, int) and ndx < elf.num_sections():
                section = elf.get_section(ndx).name
            row = {
                "name": sym.name, "value": int(sym["st_value"]),
                "address": int(sym["st_value"]) & ~1,
                "size": int(sym["st_size"]), "type": sym["st_info"]["type"],
                "defined": defined, "section": section,
            }
            key = tuple(row.items())
            if key not in seen:
                seen.add(key)
                out.append(row)
    return out


def relocation_name(elf, relsec, rel):
    tab = elf.get_section(relsec["sh_link"])
    n = int(rel["r_info_sym"])
    return tab.get_symbol(n).name if isinstance(tab, SymbolTableSection) and n < tab.num_symbols() else ""


def make_plt_map(elf):
    got = {}
    for sec in elf.iter_sections():
        if isinstance(sec, RelocationSection) and ".plt" in sec.name:
            for rel in sec.iter_relocations():
                got[int(rel["r_offset"])] = relocation_name(elf, sec, rel)
    endian = CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    out = {}
    for sec in elf.iter_sections():
        if sec.name not in (".plt", ".plt.sec", ".iplt"):
            continue
        md = Cs(CS_ARCH_ARM, CS_MODE_ARM | endian)
        md.detail = True
        ins = {x.address: x for x in md.disasm(sec.data(), int(sec["sh_addr"]))}
        for a, x in ins.items():
            y, z = ins.get(a + 4), ins.get(a + 8)
            if not y or not z or (x.mnemonic, y.mnemonic, z.mnemonic) != ("add", "add", "ldr"):
                continue
            if len(x.operands) < 3 or len(y.operands) < 3 or len(z.operands) < 2:
                continue
            p, q, r = x.operands[:3]
            s, t, u = y.operands[:3]
            v, w = z.operands[:2]
            if not (p.type == q.type == s.type == t.type == v.type == 1 and
                    r.type == u.type == 2 and w.type == 3):
                continue
            regs = (x.reg_name(p.reg), x.reg_name(q.reg), y.reg_name(s.reg),
                    y.reg_name(t.reg), z.reg_name(v.reg), z.reg_name(w.mem.base))
            if regs != ("ip", "pc", "ip", "ip", "pc", "ip"):
                continue
            slot = (a + 8 + int(r.imm) + int(u.imm) + int(w.mem.disp)) & 0xFFFFFFFF
            if got.get(slot):
                out[a] = {"got": slot, "name": got[slot]}
    return out


def text_section(elf, address):
    for sec in elf.iter_sections():
        start, size = int(sec["sh_addr"]), int(sec["sh_size"])
        if start <= address < start + size and int(sec["sh_flags"]) & 4:
            return sec
    return None


def containing(funcs, address):
    matches = [f for f in funcs if f["address"] <= address < f["address"] + max(1, f["size"])]
    return min(matches, key=lambda x: x["size"]) if matches else None


def disasm(elf, fn, plt, by_addr):
    sec = text_section(elf, fn["address"])
    if sec is None or not fn["size"]:
        return ["[No executable section or function size]"]
    start = fn["address"] - int(sec["sh_addr"])
    raw = sec.data()[start:start + fn["size"]]
    endian = CS_MODE_THUMB if fn["value"] & 1 else CS_MODE_ARM
    endian |= CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    md = Cs(CS_ARCH_ARM, endian)
    md.detail = True
    out = []
    for ins in md.disasm(raw, fn["address"]):
        note = ""
        if ins.mnemonic in ("bl", "blx", "b", "b.w") and ins.operands and ins.operands[0].type == CS_OP_IMM:
            target = int(ins.operands[0].imm) & ~1
            if target in plt:
                note = f" ; PLT -> {plt[target]['name']} [GOT 0x{plt[target]['got']:08X}]"
            elif target in by_addr:
                note = " ; " + " / ".join(by_addr[target][:3])
        out.append(f"0x{ins.address:08X}: {ins.mnemonic:<9} {ins.op_str}{note}")
    return out



def direct_call_refs(elf, funcs, plt, selected):
    """Find immediate ARM branch/call references to selected function entries."""
    targets = {}
    for fn in selected:
        targets.setdefault(fn["address"], []).append(fn["name"])
    endian = CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    refs = []
    for caller in funcs:
        sec = text_section(elf, caller["address"])
        if sec is None or not caller["size"]:
            continue
        start = caller["address"] - int(sec["sh_addr"])
        raw = sec.data()[start:start + caller["size"]]
        mode = (CS_MODE_THUMB if caller["value"] & 1 else CS_MODE_ARM) | endian
        md = Cs(CS_ARCH_ARM, mode)
        md.detail = True
        for ins in md.disasm(raw, caller["address"]):
            if ins.mnemonic not in ("bl", "blx", "b", "b.w") or not ins.operands:
                continue
            if ins.operands[0].type != CS_OP_IMM:
                continue
            target = int(ins.operands[0].imm) & ~1
            if target not in targets:
                continue
            refs.append({
                "caller": caller["name"],
                "caller_address": caller["address"],
                "site": ins.address,
                "mnemonic": ins.mnemonic,
                "target": target,
                "target_names": targets[target],
            })
    return refs


def analyse(path):
    elf = ELFFile(io.BytesIO(path.read_bytes()))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM":
        return None
    symbols = read_symbols(elf)
    funcs = [s for s in symbols if s["defined"] and s["type"] == "STT_FUNC" and s["size"]]
    by_addr = {}
    for s in symbols:
        if s["defined"]:
            by_addr.setdefault(s["address"], []).append(s["name"])
    plt = make_plt_map(elf)
    needles = NEEDLES[path.name]
    selected = [f for f in funcs if any(n in f["name"] for n in needles)]
    selected.sort(key=lambda f: (f["address"], f["name"]))

    # Resolve previous branch addresses, and include each containing function.
    probes = ()
    if path.name == "libObj.so":
        probes = (0x00505BD0, 0x00506294)
    elif path.name == "libScalarDaemon.so":
        probes = (0x000D1094, 0x000CB4C8, 0x000D3224, 0x000CD32C)
    for address in probes:
        owner = containing(funcs, address)
        if owner and all(x["address"] != owner["address"] for x in selected):
            selected.append(owner)

    selected.sort(key=lambda f: (f["address"], f["name"]))
    disassemblies = {f["name"]: disasm(elf, f, plt, by_addr) for f in selected}
    references = direct_call_refs(elf, funcs, plt, selected)
    imports = [
        {"plt": a, "got": x["got"], "name": x["name"]}
        for a, x in sorted(plt.items())
        if any(term in x["name"] for term in IMPORT_TERMS)
    ]
    address_context = []
    for address in probes:
        owner = containing(funcs, address)
        address_context.append({
            "address": address,
            "symbol": owner["name"] if owner else None,
            "function_address": owner["address"] if owner else None,
            "size": owner["size"] if owner else None,
        })
    return {
        "file": path.name, "function_count": len(funcs),
        "selected_functions": selected, "imports": imports,
        "direct_call_references": references,
        "address_context": address_context, "disassembly": disassemblies,
    }


def main():
    ap = argparse.ArgumentParser(description="Sony A7 AF control-path trace")
    ap.add_argument("--dev", required=True, help="Extracted firmware dev/ directory")
    ap.add_argument("--output", required=True)
    ap.add_argument("--json-output", required=True)
    args = ap.parse_args()
    root = Path(args.dev).expanduser().resolve()
    if not root.is_dir():
        ap.error(f"Not a directory: {root}")
    found = {}
    for p in root.rglob("*.so"):
        if p.name in NEEDLES:
            found[p.name] = p
    if not {"libObj.so", "libScalarDaemon.so"}.issubset(found):
        ap.error("Could not locate libObj.so and libScalarDaemon.so under --dev")
    records = [analyse(found[n]) for n in NEEDLES if n in found]
    lines = [
        "# Sony A7 autofocus control-path trace", "",
        "> Read-only local ARM ELF analysis. No firmware binaries or raw data sections are written.", "",
        "This report follows UI focus-area and phase-detection interfaces, AF command processors,",
        "system-event issuance, and lens-communication symbols. Symbol names and API references do",
        "not prove that a function implements the image-analysis AF algorithm.", "",
    ]
    for rec in records:
        lines += [f"## {rec['file']}", "",
                  f"- Defined ARM functions: {rec['function_count']}",
                  f"- Selected functions disassembled: {len(rec['disassembly'])}", ""]
        if rec["address_context"]:
            lines += ["### Address-to-symbol resolution", ""]
            for x in rec["address_context"]:
                if x["symbol"]:
                    lines.append(f"- 0x{x['address']:08X}: {x['symbol']} "
                                 f"(0x{x['function_address']:08X}, size {x['size']})")
                else:
                    lines.append(f"- 0x{x['address']:08X}: no containing function symbol")
        if rec["imports"]:
            lines += ["", "### Relevant imported functions", ""]
            lines += [f"- PLT 0x{x['plt']:08X} -> {x['name']} | GOT 0x{x['got']:08X}"
                      for x in rec["imports"]]
        if rec["direct_call_references"]:
            lines += ["", "### Direct references to selected AF functions", ""]
            for x in rec["direct_call_references"]:
                lines.append(
                    f"- {x['caller']} at 0x{x['site']:08X} "
                    f"({x['mnemonic']}) -> {', '.join(x['target_names'])}"
                )
        for name, body in rec["disassembly"].items():
            lines += ["", f"### Disassembly: {name}", "", "~~~asm"] + body + ["~~~"]
        lines.append("")
    md = Path(args.output).expanduser().resolve()
    js = Path(args.json_output).expanduser().resolve()
    md.parent.mkdir(parents=True, exist_ok=True)
    js.parent.mkdir(parents=True, exist_ok=True)
    md.write_text("\n".join(lines), encoding="utf-8")
    js.write_text(json.dumps({"files": records}, indent=2), encoding="utf-8")
    print(f"Libraries analysed: {len(records)}")
    for x in records:
        print(f"- {x['file']}: {x['function_count']} functions; {len(x['disassembly'])} disassembled")
    print(f"Markdown: {md} ({md.stat().st_size:,} bytes)")
    print(f"JSON: {js} ({js.stat().st_size:,} bytes)")
    print("Firmware files were not modified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
