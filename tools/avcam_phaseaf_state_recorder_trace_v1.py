#!/usr/bin/env python3
"""Bounded, read-only trace of PhaseAF state initialization and helper/data paths."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
from collections import deque
from pathlib import Path
from typing import Any

BASE = 0x43541000
IMAGES = {
    "a7": (10_884_172, "2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54",
           "extracted/A7/decrypted/firmware.tar_unpacked/0700_part_image/dev/nflasha3_unpacked_unpacked/av-cam.bin"),
    "a7ii": (12_127_544, "412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4",
             "extracted/A7M2/decrypted/fwtool_unpack_20261228_225805/firmware.tar_unpacked/0700_part_image/dev/nflasha3_unpacked_unpacked/av-cam.bin"),
}
METHODS = {
    "a7": [("CPafStateS1E", 5, 0x570204)],
    "a7ii": [("CPafStateS1E", 5, 0x35CED4),
             ("CPafStateTrackSelectE", 1, 0x35CEA8),
             ("CPafStateEnterE", 1, 0x618F86)],
}
A7II_ROOTS = [
    ("state_init_target_2F3460", 0x2F3460),
    ("state_init_tail_target_631114", 0x631114),
    ("called_helper_5DD8EC", 0x5DD8EC),
    ("recorder_helper_23848", 0x23848),
    ("recorder_helper_230C54", 0x230C54),
    ("recorder_helper_230C98", 0x230C98),
    ("recorder_helper_23784", 0x23784),
    ("recorder_helper_237A0", 0x237A0),
    ("recorder_helper_23864", 0x23864),
    ("phaseaf_shared_helper_5FF824", 0x5FF824),
    ("global_value_getter_2F09D0", 0x2F09D0),
    ("S1_helper_230CF4", 0x230CF4),
]
A7_TBB = {"method": 0x570204, "tbb": 0x570218, "entry_count": 7}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def thumb_ldr_literal_address(address: int, displacement: int) -> int:
    return ((address + 4) & ~3) + displacement


def thumb_register_pc_value(address: int) -> int:
    return address + 4


def value_to_file_offset(value: int, image_size: int, base: int = BASE) -> tuple[int | None, str]:
    if base <= value < base + image_size:
        return value - base, "linked_address"
    if 0 <= value < image_size:
        return value, "raw_image_offset_candidate"
    return None, "outside_image"


def read_u32(data: bytes, offset: int) -> int | None:
    if 0 <= offset <= len(data) - 4:
        return struct.unpack_from("<I", data, offset)[0]
    return None


def printable_c_string(data: bytes, offset: int, limit: int = 160) -> dict[str, Any]:
    if offset < 0 or offset >= len(data):
        return {"offset": hex(offset), "in_image": False, "printable": False, "text": None}
    end = min(len(data), offset + limit)
    chunk = data[offset:end]
    nul = chunk.find(b"\x00")
    terminated = nul >= 0
    raw = chunk[:nul] if terminated else chunk
    decoded = raw.decode("ascii", errors="replace")
    visible = sum(ch.isprintable() or ch in "\r\n\t" for ch in decoded)
    printable = len(raw) >= 3 and visible / max(1, len(decoded)) >= 0.9
    return {"offset": hex(offset), "in_image": True, "nul_terminated_within_limit": terminated,
            "printable": printable, "byte_length": len(raw), "text": decoded if printable else None,
            "hex_preview": raw[:48].hex()}


def dump_words(data: bytes, offset: int, length: int = 0x30) -> dict[str, Any]:
    if offset < 0 or offset >= len(data):
        return {"offset": hex(offset), "in_image": False, "bytes_hex": "", "words_le": []}
    end = min(len(data), offset + length)
    chunk = data[offset:end]
    words = []
    for pos in range(0, len(chunk) - (len(chunk) % 4), 4):
        words.append({"at": hex(offset + pos), "value": hex(struct.unpack_from("<I", chunk, pos)[0])})
    return {"offset": hex(offset), "in_image": True, "length": len(chunk), "bytes_hex": chunk.hex(), "words_le": words}


def imm(ins: Any) -> int | None:
    from capstone.arm_const import ARM_OP_IMM
    for operand in ins.operands:
        if operand.type == ARM_OP_IMM:
            return int(operand.imm)
    return None


def is_conditional_branch(mnemonic: str) -> bool:
    return mnemonic in {"cbz", "cbnz", "beq", "bne", "bcs", "bcc", "bmi", "bpl", "bvs", "bvc",
                        "bhi", "bls", "bge", "blt", "bgt", "ble", "bhs", "blo"}


def literal_reference(image: bytes, ins: Any) -> dict[str, Any] | None:
    from capstone.arm_const import ARM_OP_MEM, ARM_REG_PC
    if not ins.mnemonic.lower().startswith("ldr") or len(ins.operands) < 2:
        return None
    op = ins.operands[1]
    if op.type != ARM_OP_MEM or op.mem.base != ARM_REG_PC:
        return None
    cell = thumb_ldr_literal_address(ins.address, int(op.mem.disp))
    value = read_u32(image, cell)
    if value is None:
        return {"at": hex(ins.address), "cell": hex(cell), "value": None,
                "file_offset": None, "value_kind": "literal_outside_image"}
    off, kind = value_to_file_offset(value, len(image))
    destination = ins.op_str.split(",", 1)[0].strip().lower()
    return {"at": hex(ins.address), "destination_register": destination, "cell": hex(cell), "value": hex(value),
            "file_offset": hex(off) if off is not None else None, "value_kind": kind}


def trace_cfg(md: Any, image: bytes, start: int, max_blocks: int = 48,
              max_instructions: int = 420, max_span: int = 0x20000) -> dict[str, Any]:
    queue = deque([start])
    queued = {start}
    seen: set[int] = set()
    blocks, calls, transfers, literals = [], [], [], []
    while queue and len(blocks) < max_blocks and len(seen) < max_instructions:
        block_start = queue.popleft()
        pc = block_start
        rows = []
        while 0 <= pc <= len(image) - 2 and abs(pc - start) <= max_span and len(seen) < max_instructions and pc not in seen:
            ins = next(iter(md.disasm(image[pc:min(pc + 4, len(image))], pc, count=1)), None)
            if ins is None:
                break
            seen.add(pc)
            mnemonic = ins.mnemonic.lower()
            rows.append({"address": hex(pc), "size": ins.size, "mnemonic": mnemonic,
                         "op_str": ins.op_str, "bytes": ins.bytes.hex()})
            lit = literal_reference(image, ins)
            if lit:
                literals.append(lit)
            nxt = pc + ins.size
            if mnemonic in {"bl", "blx"}:
                target = imm(ins)
                calls.append({"at": hex(pc), "mnemonic": mnemonic,
                              "target": hex(target & ~1) if target is not None else None,
                              "kind": "direct" if target is not None else "indirect", "operands": ins.op_str})
                pc = nxt
                continue
            if (mnemonic == "bx" and ins.op_str.lower().replace(" ", "") == "lr") or (mnemonic.startswith("pop") and "pc" in ins.op_str.lower()):
                break
            if mnemonic in {"tbb", "tbh"}:
                transfers.append({"at": hex(pc), "mnemonic": mnemonic, "kind": "table_dispatch", "operands": ins.op_str})
                break
            branch = mnemonic.split(".")[0] == "b" or mnemonic in {"bx", "bxj", "cbz", "cbnz"} or is_conditional_branch(mnemonic)
            if branch:
                target = imm(ins)
                if target is None:
                    transfers.append({"at": hex(pc), "mnemonic": mnemonic, "kind": "indirect_branch", "operands": ins.op_str})
                    break
                target &= ~1
                if 0 <= target < len(image) and abs(target - start) <= max_span and target not in queued:
                    queue.append(target)
                    queued.add(target)
                if is_conditional_branch(mnemonic):
                    pc = nxt
                    continue
                break
            pc = nxt
        blocks.append({"start": hex(block_start), "instructions": rows})
    return {"entry": hex(start), "block_count": len(blocks), "instruction_count": len(seen),
            "truncated": bool(queue), "blocks": blocks, "direct_calls": calls,
            "other_transfers": transfers, "literals": literals}


def flatten_instructions(function: dict[str, Any]) -> list[dict[str, Any]]:
    rows = {int(row["address"], 0): row for block in function["blocks"] for row in block["instructions"]}
    return [rows[x] for x in sorted(rows)]


def _reg_write(row: dict[str, Any], reg: str) -> bool:
    mnemonic = row["mnemonic"].split(".")[0]
    if mnemonic in {"cmp", "cmn", "tst", "teq", "str", "strb", "strh", "push", "stm", "stmia", "stmdb",
                    "b", "bl", "blx", "bx", "bxj", "cbz", "cbnz", "it", "nop", "tbb", "tbh"} or mnemonic.startswith("str"):
        return False
    first = row.get("op_str", "").split(",", 1)[0].strip().lower()
    return first == reg.lower()


def resolve_pc_adds(function: dict[str, Any], image: bytes) -> list[dict[str, Any]]:
    """Resolve ADD Rd,PC only when the same Rd has a prior literal-LDR value."""
    rows = flatten_instructions(function)
    found = []
    add_re = re.compile(r"\s*(r\d+|ip|sp|lr),\s*pc\s*$", re.I)
    ldr_re = re.compile(r"\s*(r\d+|ip|sp|lr),\s*\[pc,\s*#(0x[0-9a-f]+|[0-9]+)\]\s*$", re.I)
    for index, row in enumerate(rows):
        if row["mnemonic"].split(".")[0] != "add":
            continue
        match = add_re.fullmatch(row.get("op_str", ""))
        if not match:
            continue
        reg = match.group(1).lower()
        source = None
        next_address = int(row["address"], 0)
        for prev in reversed(rows[max(0, index - 12):index]):
            prev_end = int(prev["address"], 0) + int(prev["size"])
            if prev_end != next_address:
                break
            if prev["mnemonic"].split(".")[0] in {"b", "bl", "blx", "bx", "cbz", "cbnz", "tbb", "tbh"} or is_conditional_branch(prev["mnemonic"]):
                break
            lm = ldr_re.fullmatch(prev.get("op_str", "")) if prev["mnemonic"].startswith("ldr") else None
            if lm and lm.group(1).lower() == reg:
                disp = int(lm.group(2), 0)
                cell = thumb_ldr_literal_address(int(prev["address"], 0), disp)
                value = read_u32(image, cell)
                if value is not None:
                    target = thumb_register_pc_value(int(row["address"], 0)) + value
                    off, kind = value_to_file_offset(target, len(image))
                    source = {"literal_load_at": prev["address"], "literal_cell": hex(cell),
                              "literal_value": hex(value), "add_at": row["address"],
                              "pc_value": hex(thumb_register_pc_value(int(row["address"], 0))),
                              "computed_value": hex(target), "file_offset": hex(off) if off is not None else None,
                              "value_kind": kind}
                break
            if _reg_write(prev, reg):
                break
            next_address = int(prev["address"], 0)
        if source:
            found.append(source)
    return found


def resolve_indexed_loads(function: dict[str, Any], pc_adds: list[dict[str, Any]], image: bytes) -> list[dict[str, Any]]:
    """Resolve register-linked LDR [base,index] slots with both inputs still live."""
    rows = flatten_instructions(function)
    pc_add_by_addr = {item["add_at"]: item for item in pc_adds if item.get("file_offset")}
    literals: dict[str, int] = {}
    bases: dict[str, int] = {}
    ldr_literal_re = re.compile(r"\s*(r\d+|ip|sp|lr),\s*\[pc,\s*#(0x[0-9a-f]+|[0-9]+)\]\s*$", re.I)
    indexed_re = re.compile(r"\s*(r\d+|ip|sp|lr),\s*\[(r\d+|ip|sp|lr),\s*(r\d+|ip|sp|lr)\]\s*$", re.I)
    out = []
    previous_end = None
    for row in rows:
        address = row["address"]
        current_address = int(address, 0)
        if previous_end is not None and current_address != previous_end:
            literals.clear()
            bases.clear()
        previous_end = current_address + int(row["size"])
        lm = ldr_literal_re.fullmatch(row.get("op_str", "")) if row["mnemonic"].startswith("ldr") else None
        im = indexed_re.fullmatch(row.get("op_str", "")) if row["mnemonic"].startswith("ldr") else None
        if lm:
            dest = lm.group(1).lower()
            cell = thumb_ldr_literal_address(int(address, 0), int(lm.group(2), 0))
            value = read_u32(image, cell)
            if value is not None:
                literals[dest] = value
                bases.pop(dest, None)
        elif address in pc_add_by_addr:
            item = pc_add_by_addr[address]
            dest = row.get("op_str", "").split(",", 1)[0].strip().lower()
            literals.pop(dest, None)
            bases[dest] = int(item["file_offset"], 0)
        elif not im:
            dest = row.get("op_str", "").split(",", 1)[0].strip().lower()
            if _reg_write(row, dest):
                literals.pop(dest, None)
                bases.pop(dest, None)
        if row["mnemonic"].split(".")[0] in {"b", "bl", "blx", "bx", "cbz", "cbnz", "tbb", "tbh"} or is_conditional_branch(row["mnemonic"]):
            literals.clear()
            bases.clear()
        if im:
            base_reg, index_reg = im.group(2).lower(), im.group(3).lower()
            if base_reg in bases and index_reg in literals:
                off = bases[base_reg] + literals[index_reg]
                word = read_u32(image, off)
                out.append({"instruction": address, "base_register": base_reg,
                            "base_file_offset": hex(bases[base_reg]), "index_register": index_reg,
                            "index_value": hex(literals[index_reg]), "effective_file_offset": hex(off),
                            "loaded_word": hex(word) if word is not None else None,
                            "in_image": word is not None})
            dest = im.group(1).lower()
            literals.pop(dest, None)
            bases.pop(dest, None)
    return out


def thumb_tbb_target(table_base: int, entry: int) -> int:
    if not 0 <= entry <= 0xFF:
        raise ValueError("TBB table entry must be an unsigned byte")
    return table_base + 2 * entry


def decode_a7_tbb(md: Any, image: bytes) -> dict[str, Any]:
    at = A7_TBB["tbb"]
    ins = next(iter(md.disasm(image[at:at + 4], at, count=1)), None)
    if ins is None or ins.mnemonic.lower() != "tbb":
        raise ValueError(f"A7 TBB opcode not found at {at:#x}")
    table = (at + 4) & ~3
    count = A7_TBB["entry_count"]
    if table + count > len(image):
        raise ValueError("A7 TBB table outside image")
    pre = list(md.disasm(image[at - 8:at], at - 8))
    bound = (len(pre) >= 2 and pre[-2].mnemonic.lower() == "cmp"
             and pre[-2].op_str.lower().replace(" ", "") == "r3,#6"
             and pre[-1].mnemonic.lower() == "bhi"
             and ins.op_str.lower().replace(" ", "") == "[pc,r3]")
    if not bound:
        raise ValueError("A7 TBB seven-entry index bound/register relationship was not validated")
    entries = []
    for index, value in enumerate(image[table:table + count]):
        target = thumb_tbb_target(table, value)
        decoded = []
        for item in md.disasm(image[target:min(target + 12, len(image))], target, count=5):
            decoded.append({"address": hex(item.address), "size": item.size,
                            "mnemonic": item.mnemonic.lower(), "op_str": item.op_str,
                            "bytes": item.bytes.hex()})
        entries.append({"index": index, "table_byte": hex(value), "target": hex(target), "instructions": decoded})
    return {"instruction": hex(at), "table_base": hex(table), "entry_count": count,
            "index_bound_cmp_6_and_bhi": True, "table_bytes_hex": image[table:table + count].hex(),
            "entries": entries}


def validate_inputs(catalogue: dict[str, Any], codeflow: dict[str, Any], previous: dict[str, Any]) -> dict[str, Any]:
    checked = {}
    for model in ("a7", "a7ii"):
        size, digest, _ = IMAGES[model]
        if catalogue[model]["file_size"] != size or catalogue[model]["sha256"].lower() != digest:
            raise ValueError(f"{model} RTTI catalogue image identity mismatch")
        previous_input = previous[model]["input"]
        if previous_input["size"] != size or previous_input["sha256"].lower() != digest:
            raise ValueError(f"{model} prior helper report image identity mismatch")
        if codeflow[model]["avcam_size"] != size or codeflow[model]["sha256"].lower() != digest:
            raise ValueError(f"{model} codeflow image identity mismatch")
        matched = []
        candidates = []
        for obj in catalogue[model].get("typeinfo_objects_and_vtable_refs", []):
            for ref in obj.get("references", []):
                for method in ref.get("method_pointer_candidates", []):
                    off = method.get("code_offset_hex")
                    slot = method.get("slot_index")
                    if off and slot is not None:
                        candidates.append((obj.get("name", ""), int(slot), int(off, 0)))
        for frag, slot, off in METHODS[model]:
            names = [name for name, sl, addr in candidates if frag in name and sl == slot and addr == off]
            if not names:
                raise ValueError(f"{model} expected RTTI method missing: {frag} slot {slot} {off:#x}")
            matched.append({"class_fragment": frag, "slot": slot, "entry": hex(off), "class_names": names})
        checked[model] = matched
    af2 = previous["a7ii"]
    old_funcs = {f["key"]: f for f in af2.get("functions", [])}
    init = old_funcs.get("state_init_5FEF66")
    caller = old_funcs.get("S1_helper_230CF4")
    if not init or int(init["entry"], 0) != 0x5FEF66 or not caller or int(caller["entry"], 0) != 0x230CF4:
        raise ValueError("previous PhaseAF helper report lacks the expected A7 II seed roots")
    init_rows = flatten_instructions(init)
    if not any(r["mnemonic"] == "bl" and r["op_str"].lower() == "#0x2f3460" for r in init_rows):
        raise ValueError("previous trace does not confirm the 0x5FEF66 -> 0x2F3460 BL")
    if not any(r["mnemonic"] == "b.w" and r["op_str"].lower() == "#0x631114" for r in init_rows):
        raise ValueError("previous trace does not confirm the 0x5FEF66 -> 0x631114 tail branch")
    callees = {int(c["target"], 0) for c in caller.get("direct_calls", []) if c.get("target")}
    required = {0x5DD8EC, 0x23848, 0x230C54, 0x230C98, 0x23784, 0x237A0, 0x23864}
    if not required.issubset(callees):
        raise ValueError("previous trace lacks one or more recorder helper call anchors")
    return {"rtti_methods": checked, "previous_trace_anchors": {
        "state_init_calls": ["0x5FEF66 -> 0x2F3460", "0x5FEF66 -> 0x631114"],
        "recorder_helper_targets": [hex(x) for x in sorted(required)]}}


def main() -> int:
    parser = argparse.ArgumentParser()
    for name in ("a7", "a7ii", "catalogue", "codeflow", "helper-report", "output-prefix"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    try:
        from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB, __version__ as capstone_version
        catalogue_bytes = args.catalogue.read_bytes()
        codeflow_bytes = args.codeflow.read_bytes()
        previous_bytes = args.helper_report.read_bytes()
        catalogue = json.loads(catalogue_bytes.decode("utf-8-sig"))
        codeflow = json.loads(codeflow_bytes.decode("utf-8-sig"))
        previous = json.loads(previous_bytes.decode("utf-8-sig"))
        anchors = validate_inputs(catalogue, codeflow, previous)
        md = Cs(CS_ARCH_ARM, CS_MODE_THUMB)
        md.detail = True
        result: dict[str, Any] = {
            "schema_version": 1,
            "tool": {"name": Path(__file__).name, "version": "1.0.0", "sha256": sha256(Path(__file__).read_bytes()),
                     "capstone": capstone_version},
            "scope": "Read-only bounded Thumb CFG from previously verified call targets; no whole-image scan.",
            "input_report_sha256": {"catalogue": sha256(catalogue_bytes), "codeflow": sha256(codeflow_bytes),
                                    "previous_helper_report": sha256(previous_bytes)},
            "validated_anchors": anchors,
        }
        images = {}
        for model, path in (("a7", args.a7), ("a7ii", args.a7ii)):
            size, digest, relative = IMAGES[model]
            image = path.read_bytes()
            if len(image) != size or sha256(image) != digest:
                raise ValueError(f"{model} AV-CAM size/SHA-256 mismatch")
            images[model] = image
            result[model] = {"label": "A7" if model == "a7" else "A7 II",
                             "input": {"size": size, "sha256": digest, "path": relative, "verified": True},
                             "validated_rtti_methods": anchors["rtti_methods"][model]}
        result["a7"]["s1_tbb_dispatch"] = decode_a7_tbb(md, images["a7"])
        fns = []
        for key, offset in A7II_ROOTS:
            fn = trace_cfg(md, images["a7ii"], offset)
            fn["key"] = key
            fn["pc_add_targets"] = resolve_pc_adds(fn, images["a7ii"])
            fn["indexed_load_candidates"] = resolve_indexed_loads(fn, fn["pc_add_targets"], images["a7ii"])
            fns.append(fn)
        result["a7ii"]["functions"] = fns
        pc_targets = {}
        raw_strings = {}
        for fn in fns:
            for target in fn["pc_add_targets"]:
                if target["file_offset"]:
                    off = int(target["file_offset"], 0)
                    pc_targets[off] = dump_words(images["a7ii"], off, 0x40)
            for lit in fn["literals"]:
                if (lit.get("destination_register") == "r0" and lit["file_offset"]
                        and lit["value_kind"] == "raw_image_offset_candidate"
                        and int(lit["value"], 0) > 0x10000):
                    off = int(lit["file_offset"], 0)
                    raw_strings[off] = printable_c_string(images["a7ii"], off)
        # Explicitly add any indexed cells derived from the helper's base-plus-index load.
        for fn in fns:
            for item in fn["indexed_load_candidates"]:
                if item["in_image"]:
                    off = int(item["effective_file_offset"], 0)
                    pc_targets[off] = dump_words(images["a7ii"], off, 0x20)
        result["a7ii"]["pc_relative_data_targets"] = [pc_targets[x] for x in sorted(pc_targets)]
        result["a7ii"]["raw_offset_string_candidates"] = [raw_strings[x] for x in sorted(raw_strings)]
        result["a7"]["s1_tbb_dispatch"]["note"] = "TBB target arithmetic uses aligned Thumb PC as both table base and branch base; table length is checked against CMP r3,#6 followed by BHI."
        result["limits"] = [
            "Each function trace is bounded to 48 basic blocks, 420 decoded instructions, and 0x20000 bytes from its root.",
            "The root list is grounded in the prior hash-checked helper report; this is not a full call graph or complete function census.",
            "PC-relative ADD targets and raw string offsets are static candidates. Runtime relocation and use semantics are not inferred.",
            "A 12-byte record stride or clock-like return value does not establish a performance-critical AF role.",
            "No firmware bytes are changed; no camera is accessed, flashed, or tested."
        ]
        prefix = args.output_prefix
        prefix.parent.mkdir(parents=True, exist_ok=True)
        jp, mp = prefix.with_suffix(".json"), prefix.with_suffix(".md")
        if jp.exists() or mp.exists():
            raise ValueError("refusing to overwrite an existing report")
        jp.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        lines = ["# PhaseAF state-initialization, recorder-helper, and A7 dispatch trace", "",
                 "Read-only bounded Thumb analysis rooted only at previously verified call targets.", "",
                 f"Tool SHA-256: `{result['tool']['sha256']}`", "",
                 f"Validated A7 RTTI methods: {len(result['a7']['validated_rtti_methods'])}",
                 f"Validated A7 II RTTI methods: {len(result['a7ii']['validated_rtti_methods'])}", "",
                 "## A7 S1 TBB dispatch", "",
                 f"TBB at `{result['a7']['s1_tbb_dispatch']['instruction']}`, table `{result['a7']['s1_tbb_dispatch']['table_base']}`, "
                 f"{result['a7']['s1_tbb_dispatch']['entry_count']} bounded entries: `{result['a7']['s1_tbb_dispatch']['table_bytes_hex']}`.", ""]
        for entry in result["a7"]["s1_tbb_dispatch"]["entries"]:
            decoded = "; ".join(f"{x['address']} {x['mnemonic']} {x['op_str']}" for x in entry["instructions"][:3])
            lines.append(f"- Index {entry['index']}: byte `{entry['table_byte']}` -> `{entry['target']}`; {decoded}")
        lines += ["", "## A7 II helper roots", ""]
        for fn in fns:
            lines.append(f"### `{fn['entry']}` — {fn['key']}")
            lines.append(f"{fn['instruction_count']} instructions, {fn['block_count']} blocks; {len(fn['direct_calls'])} direct calls.")
            if fn["direct_calls"]:
                lines.append("Calls: " + ", ".join(f"`{c['at']} -> {c['target']}`" for c in fn["direct_calls"]))
            if fn["pc_add_targets"]:
                lines.append("Resolved ADD-PC candidates:")
                for x in fn["pc_add_targets"]:
                    lines.append(f"- `{x['add_at']}`: literal `{x['literal_value']}` + Thumb PC `{x['pc_value']}` = `{x['computed_value']}`; file offset `{x['file_offset']}` ({x['value_kind']}).")
            if fn["indexed_load_candidates"]:
                for x in fn["indexed_load_candidates"]:
                    lines.append(f"- Indexed load `{x['instruction']}`: `{x['base_file_offset']} + {x['index_value']} = {x['effective_file_offset']}`; loaded word `{x['loaded_word']}`.")
            lines.append("")
        lines += ["## Data and string candidates", ""]
        for item in result["a7ii"]["pc_relative_data_targets"]:
            lines.append(f"- Data at `{item['offset']}`: {item['length']} bytes captured; first words " + ", ".join(x["value"] for x in item["words_le"][:6]) + ".")
        for item in result["a7ii"]["raw_offset_string_candidates"]:
            lines.append(f"- Raw offset `{item['offset']}` printable={item['printable']}, NUL-terminated={item.get('nul_terminated_within_limit')}: `{item.get('text')}`.")
        lines += ["", "## Limits", ""] + ["- " + x for x in result["limits"]]
        mp.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print("Tool SHA-256:", result["tool"]["sha256"])
        print("A7 TBB entries:", result["a7"]["s1_tbb_dispatch"]["table_bytes_hex"])
        print("A7 II roots:", len(fns), "PC-relative ADD targets:", len(pc_targets),
              "raw string-offset candidates:", len(raw_strings))
        for fn in fns:
            print(fn["entry"], fn["key"], "insns", fn["instruction_count"], "blocks", fn["block_count"],
                  "calls", len(fn["direct_calls"]), "ADD-PC", len(fn["pc_add_targets"]))
        print("JSON:", jp)
        print("Markdown:", mp)
        print("Firmware inputs read-only.")
        return 0
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError, struct.error) as error:
        print("ERROR:", error)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
