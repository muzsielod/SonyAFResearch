#!/usr/bin/env python3
"""Read-only A7S helper-leaf and ARM import-stub probe 32 for SonyAFResearch."""
from __future__ import annotations
import argparse
import datetime as dt
import hashlib
import json
import struct
import sys
from pathlib import Path

A7_SPEC = {"size": 21420748, "sha256": "292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b"}
A7S_SPEC = {"size": 16184848, "sha256": "084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65"}

# New local callees reached by Probe30. The long 0x69361A trace gets a larger
# per-root budget because Probe30 explicitly hit its 180-instruction cap.
A7S_ROOTS = [
    0x00693D42,  # validation/operation path reached by 0x697D44
    0x00691B92,  # low-bit field update helper reached by 0x691E78
    0x00691D14,  # initializer called by 0x697B96
    0x00691D52,  # helper called by 0x691F38
    0x00696B32,  # output/copy helper called by 0x696C64
    0x0068E4FA,  # value helper called by 0x693536
    0x0069361A,  # previously capped helper called by 0x6937EC
    0x006937EC,  # caller/partner path for 0x69361A
]
ROOT_LIMITS = {
    0x0069361A: (40, 420),
    0x006937EC: (40, 260),
    0x00696B32: (32, 220),
}
ARM_STUBS = [
    0x000E0478,  # called from the 0x6975F4 validation path
    0x000E5DA4,  # called from 0x691CC4 / 0x6937EC diagnostic paths
]
SOURCE_EDGES = [
    {"from": "0x697d44", "at": "0x697d54", "to": "0x693d42", "kind": "BL"},
    {"from": "0x697d44", "at": "0x697d60", "to": "0x691e78", "kind": "tail B.W"},
    {"from": "0x697d44", "at": "0x691e8e", "to": "0x691b92", "kind": "BL"},
    {"from": "0x697b96", "at": "0x697b9c", "to": "0x691d14", "kind": "BL"},
    {"from": "0x691f38", "at": "0x691f58", "to": "0x691d52", "kind": "BL"},
    {"from": "0x696c64", "at": "0x696d24", "to": "0x696b32", "kind": "BL"},
    {"from": "0x693536", "at": "0x69353c", "to": "0x68e4fa", "kind": "BL"},
    {"from": "0x6937ec", "at": "0x693812", "to": "0x000e5da4", "kind": "BLX ARM"},
    {"from": "0x6975f4", "at": "0x69762e", "to": "0x000e0478", "kind": "BLX ARM"},
    {"from": "0x6937ec", "at": "0x6938ac", "to": "0x69361a", "kind": "BL"},
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


class Elf32Arm:
    """Minimal ELF32 little-endian ARM reader with executable VA and REL data."""
    def __init__(self, path: Path):
        self.path = path
        self.data = path.read_bytes()
        if self.data[:4] != b"\x7fELF":
            raise ValueError(f"Not an ELF file: {path}")
        if self.data[4] != 1 or self.data[5] != 1:
            raise ValueError("Expected ELF32 little-endian input")
        hdr = struct.unpack_from("<HHIIIIIHHHHHH", self.data, 16)
        self.machine = hdr[1]
        if self.machine != 40:
            raise ValueError(f"Expected EM_ARM (40), got {self.machine}")
        self.phoff, self.phentsize, self.phnum = hdr[4], hdr[8], hdr[9]
        self.shoff, self.shentsize, self.shnum, self.shstrndx = hdr[5], hdr[10], hdr[11], hdr[12]
        self.segments = []
        for i in range(self.phnum):
            off = self.phoff + i * self.phentsize
            p_type, p_offset, p_vaddr, _p_paddr, p_filesz, p_memsz, p_flags, _p_align = struct.unpack_from("<IIIIIIII", self.data, off)
            if p_type == 1:
                self.segments.append({"type": p_type, "offset": p_offset, "vaddr": p_vaddr,
                                      "filesz": p_filesz, "memsz": p_memsz, "flags": p_flags})
        self.sections = []
        self.relocations = {}
        self.dyn_symbols = {}
        self._parse_sections()

    def _parse_sections(self):
        if not self.shoff or not self.shnum or self.shentsize < 40:
            return
        raw = []
        for i in range(self.shnum):
            off = self.shoff + i * self.shentsize
            row = struct.unpack_from("<IIIIIIIIII", self.data, off)
            raw.append({"name_off": row[0], "type": row[1], "flags": row[2], "addr": row[3],
                        "offset": row[4], "size": row[5], "link": row[6], "info": row[7],
                        "align": row[8], "entsize": row[9]})
        shstr = b""
        if 0 <= self.shstrndx < len(raw):
            ss = raw[self.shstrndx]
            shstr = self.data[ss["offset"]:ss["offset"] + ss["size"]]
        def cstr(buf, pos):
            if pos < 0 or pos >= len(buf):
                return ""
            end = buf.find(b"\0", pos)
            if end < 0:
                end = len(buf)
            return buf[pos:end].decode("utf-8", "replace")
        for i, sec in enumerate(raw):
            sec["index"] = i
            sec["name"] = cstr(shstr, sec["name_off"])
            self.sections.append(sec)
        # Dynamic symbols, including the string-table names used by .rel.plt.
        for sec in self.sections:
            if sec["type"] != 11 or sec["entsize"] < 16 or sec["link"] >= len(self.sections):
                continue
            st = self.sections[sec["link"]]
            strings = self.data[st["offset"]:st["offset"] + st["size"]]
            count = sec["size"] // sec["entsize"]
            for i in range(count):
                off = sec["offset"] + i * sec["entsize"]
                st_name, st_value, st_size, st_info, st_other, st_shndx = struct.unpack_from("<IIIBBH", self.data, off)
                self.dyn_symbols[i] = {"name": cstr(strings, st_name), "value": st_value,
                                       "size": st_size, "info": st_info, "section_index": st_shndx,
                                       "table": sec["name"]}
        # SHT_REL entries. Keep exact relocation target slots and symbol resolution.
        for sec in self.sections:
            if sec["type"] != 9 or sec["entsize"] < 8:
                continue
            count = sec["size"] // sec["entsize"]
            for i in range(count):
                off = sec["offset"] + i * sec["entsize"]
                r_offset, r_info = struct.unpack_from("<II", self.data, off)
                sym_index, r_type = r_info >> 8, r_info & 0xff
                sym = self.dyn_symbols.get(sym_index, {}) if sym_index else {}
                rec = {"section": sec["name"], "section_index": sec["index"], "r_offset": r_offset,
                       "r_info": r_info, "symbol_index": sym_index, "type": r_type,
                       "symbol": sym.get("name", ""), "symbol_value": sym.get("value", 0)}
                self.relocations.setdefault(r_offset, []).append(rec)

    def va_to_offset(self, va: int, size: int = 1):
        for seg in self.segments:
            if seg["flags"] & 1 and seg["vaddr"] <= va and va + size <= seg["vaddr"] + seg["filesz"]:
                return seg["offset"] + (va - seg["vaddr"]), seg
        return None, None

    def executable(self, va: int) -> bool:
        off, _seg = self.va_to_offset(va, 2)
        return off is not None


def hx(v):
    return f"0x{v:08x}"


def direct_branch_target(ins):
    """Return the direct branch target, including CBZ/CBNZ's second operand."""
    try:
        operands = list(ins.operands or [])
        if ins.mnemonic.lower() in ("cbz", "cbnz"):
            candidates = operands[1:2]
        else:
            candidates = operands[:1]
        for operand in candidates:
            # Capstone ARM operand type 2 is an immediate.
            if operand.type == 2:
                return int(operand.imm) & 0xffffffff
    except Exception:
        return None
    return None


def disassemble_cfg(elf: Elf32Arm, root: int, capstone_mod, max_blocks=28, max_insns=180):
    from capstone import CS_ARCH_ARM, CS_MODE_THUMB, CS_MODE_LITTLE_ENDIAN, CS_GRP_CALL, CS_GRP_JUMP, CS_GRP_RET
    md = capstone_mod.Cs(CS_ARCH_ARM, CS_MODE_THUMB | CS_MODE_LITTLE_ENDIAN)
    md.detail = True
    visited = set()
    queue, seen_starts, all_insns, blocks, calls, branches, literals = [root], set(), 0, [], [], [], []
    while queue and len(blocks) < max_blocks and all_insns < max_insns:
        start = queue.pop(0) & ~1
        if start in visited or start in seen_starts:
            continue
        seen_starts.add(start)
        fileoff, seg = elf.va_to_offset(start, 2)
        if fileoff is None:
            blocks.append({"start": hx(start), "instructions": [], "stop": "not_file_backed_executable"})
            continue
        max_bytes = min(0x800, seg["offset"] + seg["filesz"] - fileoff)
        blob = elf.data[fileoff:fileoff + max_bytes]
        insns, stop = [], "instruction_limit"
        for ins in md.disasm(blob, start, count=max_insns - all_insns):
            if ins.address in visited:
                stop = "join"
                break
            visited.add(ins.address)
            all_insns += 1
            insns.append({"address": hx(ins.address), "size": ins.size, "bytes": ins.bytes.hex(" "),
                          "mnemonic": ins.mnemonic, "op_str": ins.op_str})
            if ins.mnemonic in ("tbb", "tbh"):
                if ins.address == 0x693638 and bytes(ins.bytes).hex() == "dfe803f0":
                    table = read_at(elf, ins.address + 4, 4)
                    for index, target in enumerate(targets(table)):
                        if not elf.executable(target):
                            raise ValueError("unmapped case")
                        branches.append(dict(at=hx(ins.address), mnemonic="tbb", index=index, target=hx(target)))
                        queue.append(target)
                    stop = "table_dispatch"
                else:
                    stop = "unresolved_table"
                break
            try:
                for op in ins.operands:
                    if ins.mnemonic.startswith("ldr") and op.type == 3 and op.mem.base == capstone_mod.arm.ARM_REG_PC:
                        lit = ((ins.address + 4) & ~3) + op.mem.disp
                        lit_off, _ = elf.va_to_offset(lit, 4)
                        value = struct.unpack_from("<I", elf.data, lit_off)[0] if lit_off is not None else None
                        literals.append({"at": hx(ins.address), "target": hx(lit), "value": hx(value) if value is not None else None,
                                         "relocations_at_target": elf.relocations.get(lit, [])})
            except Exception:
                pass
            is_call, is_jump, is_ret = ins.group(CS_GRP_CALL), ins.group(CS_GRP_JUMP), ins.group(CS_GRP_RET)
            imm = direct_branch_target(ins)
            if is_call:
                calls.append({"at": hx(ins.address), "mnemonic": ins.mnemonic, "target": hx(imm) if imm is not None else None,
                              "direct": imm is not None})
                continue
            if is_ret or ins.mnemonic == "bx" or (ins.mnemonic.split(".")[0] in ("pop","ldm","ldmia") and "pc" in ins.op_str) or ins.op_str.startswith("pc,"):
                stop = "return_or_indirect_exit"
                break
            if is_jump or ins.mnemonic.lower() in ("cbz", "cbnz"):
                if imm is not None:
                    branches.append({"at": hx(ins.address), "mnemonic": ins.mnemonic, "target": hx(imm)})
                    if ins.mnemonic in ("b", "b.w"):
                        if elf.executable(imm & ~1) and (imm & ~1) not in seen_starts:
                            queue.append(imm & ~1)
                        stop = "unconditional_branch"
                        break
                    if elf.executable(imm & ~1) and (imm & ~1) not in seen_starts:
                        queue.append(imm & ~1)
                elif ins.mnemonic in ("bx", "tbb", "tbh"):
                    stop = "indirect_branch"
                    break
            if all_insns >= max_insns:
                stop = "instruction_limit"
                break
        if not insns:
            stop = "decode_failed_or_empty"
        elif stop == "instruction_limit" and all_insns < max_insns:
            stop = "block_fallthrough_or_decode_end"
        blocks.append({"start": hx(start), "instructions": insns, "stop": stop})
    return {"entry": hx(root), "mode": "THUMB", "instruction_count": all_insns, "block_count": len(blocks),
            "blocks": blocks, "calls": calls, "branches": branches, "pc_relative_literals": literals,
            "limits": {"max_blocks": max_blocks, "max_instructions": max_insns,
                       "blocks_limit_reached": bool(queue) and len(blocks) >= max_blocks,
                       "instruction_limit_reached": all_insns >= max_insns}}


def targets(table):
    if table != bytes.fromhex("023f5cc2"):
        raise ValueError("unexpected TBB data")
    return [0x69363c+2*n for n in table]

def read_at(elf, addr, n):
    for seg in elf.segments:
        d = addr-seg["vaddr"]
        if 0 <= d and d+n <= seg["filesz"]:
            off = seg["offset"]+d
            return elf.data[off:off+n]
    raise ValueError("unmapped data "+hx(addr))

STUB_BYTES = {0xe0478:"0ec68fe21bca8ce2ccf5bce5",0xe5da4:"0ec68fe217ca8ce2c8f8bce5"}

def decode_arm_stub(elf, root, capstone_mod):
    blob = read_at(elf,root,12)
    if blob.hex()!=STUB_BYTES[root]:
        raise ValueError("unexpected ARM veneer")
    md = capstone_mod.Cs(capstone_mod.CS_ARCH_ARM,capstone_mod.CS_MODE_ARM)
    md.detail=True
    a,b,c = list(md.disasm(blob, root))
    slot = root+8+a.operands[2].imm+b.operands[2].imm+c.operands[1].mem.disp
    if slot != {0xe0478:0xefba4c,0xe5da4:0xefd674}[root]:
        raise ValueError("ARM slot mismatch")
    sections = [s["name"] for s in elf.sections if s["addr"]<=slot<s["addr"]+s["size"]]
    rels=elf.relocations.get(slot,[])
    symbols=[r["symbol"] for r in rels if r["type"]==22 and r["symbol"]]
    try:
        word=hx(int.from_bytes(read_at(elf,slot,4),"little"))
    except ValueError:
        word=None
    return dict(entry=hx(root),mode="ARM",mapping=elf.va_to_offset(root,4)[0],
                instructions=[dict(address=hx(i.address),bytes=i.bytes.hex(" "),mnemonic=i.mnemonic,op_str=i.op_str) for i in (a,b,c)],
                pc_relative_slots=[dict(slot=hx(slot),word=word,sections=sections,relocations=rels,jump_slot_symbols=symbols)])

def regression():
    import capstone
    assert targets(bytes.fromhex("023f5cc2"))==[0x693640,0x6936ba,0x6936f4,0x6937c0]
    def fixture(addr, data):
        e=Elf32Arm.__new__(Elf32Arm)
        e.sections=[]
        e.relocations={}
        e.data=data
        e.segments=[dict(offset=0,vaddr=addr,flags=5,filesz=len(data))]
        return e
    for root,raw in STUB_BYTES.items():
        e=fixture(root,bytes.fromhex(raw))
        slot={0xe0478:0xefba4c,0xe5da4:0xefd674}[root]
        e.segments.append(dict(offset=12,vaddr=slot,flags=6,filesz=4))
        e.data+=bytes.fromhex("78563412")
        e.relocations[slot]=[dict(type=22,symbol="fixture")]
        rec=decode_arm_stub(e,root,capstone)["pc_relative_slots"][0]
        assert rec["word"]==hx(0x12345678) and rec["jump_slot_symbols"]==["fixture"]
    data=bytearray(420)
    data[:8]=bytes.fromhex("dfe803f0023f5cc2")
    for addr in targets(data[4:8]):
        d=addr-0x693638
        data[d:d+4]=bytes.fromhex("bde8f081")
    tr=disassemble_cfg(fixture(0x693638,bytes(data)),0x693638,capstone)
    assert tr["instruction_count"]==5 and len(tr["branches"])==4
    tr=disassemble_cfg(fixture(0x1000,bytes.fromhex("00d000bf7047")),0x1000,capstone)
    assert tr["instruction_count"]==3

def self_test():
    class _FakeOperand:
        def __init__(self, kind, value):
            self.type, self.imm = kind, value
    class _FakeInstruction:
        def __init__(self, mnemonic, operands):
            self.mnemonic, self.operands = mnemonic, operands
    assert direct_branch_target(_FakeInstruction("cbz", [_FakeOperand(1, 0), _FakeOperand(2, 0x12345678)])) == 0x12345678
    assert direct_branch_target(_FakeInstruction("cbnz", [_FakeOperand(1, 1), _FakeOperand(2, 0x87654320)])) == 0x87654320
    assert direct_branch_target(_FakeInstruction("bne", [_FakeOperand(2, 0x10203040)])) == 0x10203040
    assert direct_branch_target(_FakeInstruction("mov", [_FakeOperand(1, 0), _FakeOperand(2, 0x1234)])) is None
    assert A7_SPEC["size"] == 21420748 and A7S_SPEC["size"] == 16184848
    assert len(A7S_ROOTS) == len(set(A7S_ROOTS)) == 8
    assert ROOT_LIMITS[0x0069361A][1] > 180
    assert 0x000E0478 in ARM_STUBS and 0x000E5DA4 in ARM_STUBS
    assert all(e["to"] in {"0x000e0478", "0x000e5da4", "0x693d42", "0x691b92", "0x691d14", "0x691d52", "0x696b32", "0x68e4fa", "0x69361a", "0x6937ec", "0x691e78"} for e in SOURCE_EDGES)
    regression()
    print("PROBE32_SELF_TEST PASS")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project-root", type=Path)
    ap.add_argument("--output-dir", type=Path)
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        self_test()
        return 0
    if not args.project_root or not args.output_dir:
        ap.error("--project-root and --output-dir are required unless --self-test is used")
    try:
        import capstone
    except Exception as e:
        raise SystemExit(f"Capstone import failed: {e}")
    project = args.project_root.resolve()
    a7_path = project / "extracted" / "A7" / "decrypted" / "firmware.tar_unpacked" / "0700_part_image" / "dev" / "nflasha15_unpacked_unpacked" / "lib" / "libObj.so"
    a7s_path = project / "extracted" / "A7S" / "firmware.tar_unpacked" / "0700_part_image" / "dev" / "nflasha15_unpacked_unpacked" / "lib" / "libObj.so"
    identities = {}
    for model, path, spec in (("A7", a7_path, A7_SPEC), ("A7S", a7s_path, A7S_SPEC)):
        if not path.is_file():
            raise SystemExit(f"Missing {model} library: {path}")
        size, digest = path.stat().st_size, sha256_file(path)
        if size != spec["size"] or digest != spec["sha256"]:
            raise SystemExit(f"{model} identity mismatch: size={size}, sha256={digest}")
        identities[model] = {"size": size, "sha256": digest, "identity_verified": True}
    elf = Elf32Arm(a7s_path)
    traces = []
    for root in A7S_ROOTS:
        max_blocks, max_insns = ROOT_LIMITS.get(root, (28, 180))
        traces.append(disassemble_cfg(elf, root, capstone, max_blocks=max_blocks, max_insns=max_insns))
    stubs = [decode_arm_stub(elf, root, capstone) for root in ARM_STUBS]
    for tr in traces:
        rows = [i["address"] for b in tr["blocks"] for i in b["instructions"]]
        if len(set(rows)) != len(rows):
            raise ValueError("duplicate instruction")
        if tr["entry"] == hx(0x69361a):
            if not set(map(hx, targets(read_at(elf, 0x69363c, 4)))).issubset(rows) or hx(0x6937ec) in rows:
                raise ValueError("case or boundary check failed")
        if tr["entry"] == hx(0x6937ec) and hx(0x6938e0) in rows:
            raise ValueError("literal pool reached")
    result = {
        "generated_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "probe": 32, "read_only": True, "libraries_modified": False,
        "python": sys.version, "capstone": getattr(capstone, "__version__", "unknown"),
        "purpose": "Recheck Thumb returns, the four-way TBB at 0x693638 and two ARM import slots.",
        "identities": identities,
        "A7S": {
            "model": "A7S", "elf_machine": elf.machine,
            "prior_edges_rechecked": SOURCE_EDGES,
            "expanded_function_traces": traces,
            "arm_state_stub_traces": stubs,
            "dynamic_link_sections": [{k: sec[k] for k in ("index", "name", "type", "addr", "offset", "size", "link", "info", "entsize")}
                                      for sec in elf.sections if sec["name"] in (".rel.plt", ".rel.dyn", ".dynsym", ".dynstr")],
            "interpretation_limits": [
                "Function entries are supplied local code targets; CFG boundaries remain bounded disassembly results, not recovered source symbols.",
                "The 0x69361A root is traced with a larger instruction budget; any remaining limit or cross-function tail edge is reported, not silently treated as a complete function.",
        "CBZ/CBNZ targets are extracted from their second Thumb instruction operand and queued as conditional CFG edges.",
                "ARM-state stub decoding records PC-relative slot words and exact REL entries when present; a stub's high-level meaning is not assigned unless its dynamic symbol/relocation resolves it.",
                "Direct-call and tail-branch relationships establish static code edges only; runtime invocation is not observed.",
                "Offsets, floating-point operations and data movement remain machine-level observations; no parameter/API or class names are assigned.",
                "No LIRO receiver acceptance, A7 setter invocation, capture-mode selection, sensor readout, or curtain suppression is inferred."
            ],
        },
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    json_path = args.output_dir / "A7S_A7_shutter_probe32.json"
    md_path = args.output_dir / "A7S_A7_shutter_probe32.md"
    summary_path = args.output_dir / "SUMMARY.txt"
    json_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    lines = ["# Sony A7 / A7S Silent-Shutter Probe 32", "", f"Generated UTC: {result['generated_utc']}",
             "Read-only static analysis. No firmware or library bytes were changed.", "", "## Verified local inputs", ""]
    for model, ident in identities.items():
        lines.append(f"- {model}: {ident['size']} bytes; SHA-256 `{ident['sha256']}`; identity verified.")
    lines += ["", "## Purpose", "", result["purpose"], "", "## Prior edges with corrected 0x693812 attribution", ""]
    for edge in SOURCE_EDGES:
        lines.append(f"- `{edge['from']}` at `{edge['at']}` -> `{edge['to']}` ({edge['kind']}).")
    lines += ["", "## Expanded A7S function traces", ""]
    for tr in traces:
        lines += [f"### {tr['entry']}", "", f"CFG: {tr['instruction_count']} decoded instructions in {tr['block_count']} blocks. Limits: `{tr['limits']}`.", ""]
        for block in tr["blocks"]:
            lines += [f"**Block {block['start']}** - stop: `{block['stop']}`", "", "```text"]
            for ins in block["instructions"]:
                lines.append(f"{ins['address']} {ins['bytes']:<12} {ins['mnemonic']:<10} {ins['op_str']}")
            lines += ["```", ""]
        lines += [f"Direct calls: `{json.dumps(tr['calls'])}`", f"Branches: `{json.dumps(tr['branches'])}`",
                  f"PC-relative literals: `{json.dumps(tr['pc_relative_literals'])}`", ""]
    lines += ["## ARM-state stub traces", ""]
    for stub in stubs:
        lines += [f"### {stub['entry']}", "", f"Mapping: `{json.dumps(stub.get('mapping'))}`", "", "```text"]
        for ins in stub.get("instructions", []):
            lines.append(f"{ins['address']} {ins['bytes']:<12} {ins['mnemonic']:<10} {ins['op_str']}")
        lines += ["```", "", f"PC-relative slots: `{json.dumps(stub.get('pc_relative_slots', []))}`", ""]
    lines += ["## Interpretation limits", ""] + [f"- {item}" for item in result["A7S"]["interpretation_limits"]]
    md_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    summary = ["SONY A7 / A7S SILENT-SHUTTER PROBE 32", f"Generated UTC: {result['generated_utc']}",
               "Read-only; exact A7/A7S library identities verified; no library modifications.",
               f"A7S roots traced: {len(traces)}", f"ARM stubs decoded: {len(stubs)}"]
    for tr in traces:
        summary.append(f"  {tr['entry']} | {tr['instruction_count']} instructions / {tr['block_count']} blocks | calls {len(tr['calls'])} | branches {len(tr['branches'])} | instruction-limit={tr['limits']['instruction_limit_reached']}")
    for stub in stubs:
        summary.append(f"  ARM {stub['entry']} | instructions {len(stub.get('instructions', []))} | slots {len(stub.get('pc_relative_slots', []))} | mapping={'yes' if stub.get('mapping') else 'no'}")
    summary += ["No runtime execution, setter, sensor, or curtain effect is inferred.", "No firmware or library bytes were changed."]
    summary_path.write_text("\n".join(summary) + "\n", encoding="utf-8")
    print("PROBE32_COMPLETE")
    print(f"A7S roots traced: {len(traces)}")
    print(f"ARM stubs decoded: {len(stubs)}")
    print(f"JSON: {json_path}")
    print(f"Markdown: {md_path}")
    print(f"Summary: {summary_path}")
    return 0

BRANCH="research/a7-ilce7-silent-shutter"
ORIGIN="https://github.com/muzsielod/SonyAFResearch.git"

def upload(repo,project):
    import subprocess,tempfile
    def git(cwd,*args):
        p=subprocess.Popen(["git","-c","core.fsmonitor=false","-C",str(cwd),*args],stdout=subprocess.PIPE)
        for t in range(10,301,10):
            try:
                out=p.communicate(timeout=10)[0]
                break
            except subprocess.TimeoutExpired:
                print("Git",args[0],"elapsed",t,"s",flush=True)
        else:
            raise TimeoutError("Check Git PID %d before retrying"%p.pid)
        if p.returncode:
            raise RuntimeError("Git failed: "+args[0])
        return out.decode("utf8","replace").strip()
    if any(git(repo,"remote","get-url",*opt,"--all","origin")!=ORIGIN for opt in ([],["--push"])):
        raise ValueError("Unexpected origin URL")
    self_test()
    ref="refs/heads/"+BRANCH
    remote="refs/remotes/origin/"+BRANCH
    print("Fetching research branch",flush=True)
    git(repo,"fetch","origin",ref+":"+remote)
    tag=dt.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    work=Path(tempfile.gettempdir())/("SonyAFResearch_Probe32_"+tag)
    folder="reports/A7S_A7_ShutterProbe32_"+tag
    print("Isolated checkout:",work,flush=True)
    git(repo,"worktree","add","--detach",str(work),remote)
    try:
        sys.argv=[sys.argv[0],"--project-root",str(project),"--output-dir",str(work/folder)]
        if main()!=0:
            raise RuntimeError("analysis failed")
        files=[folder+"/"+n for n in ("A7S_A7_shutter_probe32.json","A7S_A7_shutter_probe32.md","SUMMARY.txt")]
        git(work,"add","--",*files)
        if sorted(git(work,"diff","--cached","--name-only").splitlines())!=sorted(files):
            raise ValueError("Unexpected staged files")
        git(work,"commit","-m","probe: verify A7S dispatch and import slots (Probe 32)")
        sha=git(work,"rev-parse","HEAD")
        git(work,"push","origin","HEAD:"+ref)
        if git(work,"ls-remote","origin",ref).split()[0]!=sha:
            raise RuntimeError("Remote changed, check commit "+sha)
        print("PROBE32_UPLOAD_VERIFIED",sha,folder,flush=True)
        git(repo,"worktree","remove",str(work))
    except BaseException:
        print("Check retained checkout before retrying:",work)
        raise

if __name__=="__main__":
    if sys.argv[1:]==["--upload"]:
        upload(Path.home()/"Documents/GitHub/SonyAFResearch",Path(__file__).resolve().parent.parent)
    else:
        raise SystemExit(main())
