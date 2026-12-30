#!/usr/bin/env python3
"""Bounded read-only follow-up for A7 II PhaseAF state and callback paths."""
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
    "a7": (10_884_172, "2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54"),
    "a7ii": (12_127_544, "412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4"),
}
ROOTS = [
    ("state_conversion_helper_2F3444", 0x2F3444),
    ("timestamp_or_clock_helper_1BAC60", 0x1BAC60),
    ("memory_or_copy_helper_4B6940", 0x4B6940),
    ("recorder_secondary_helper_237BC", 0x237BC),
]
CALLBACK_FIELDS = (0x1D4, 0x1D8, 0x1F0, 0x1F4)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def u32(data: bytes, offset: int) -> int | None:
    if 0 <= offset <= len(data) - 4:
        return struct.unpack_from("<I", data, offset)[0]
    return None


def thumb_literal_address(address: int, displacement: int) -> int:
    return ((address + 4) & ~3) + displacement


def thumb_register_pc(address: int) -> int:
    return address + 4


def image_offset(value: int, size: int, base: int = BASE) -> tuple[int | None, str]:
    if base <= value < base + size:
        return value - base, "linked_address"
    if 0 <= value < size:
        return value, "raw_image_offset_candidate"
    return None, "outside_image"


def flatten(function: dict[str, Any]) -> list[dict[str, Any]]:
    rows = {
        int(row["address"], 0): row
        for block in function["blocks"]
        for row in block["instructions"]
    }
    return [rows[key] for key in sorted(rows)]


def is_conditional_branch(mnemonic: str) -> bool:
    return mnemonic.lower().split(".")[0] in {
        "cbz", "cbnz", "beq", "bne", "bcs", "bcc", "bmi", "bpl",
        "bvs", "bvc", "bhi", "bls", "bge", "blt", "bgt", "ble", "bhs", "blo",
    }


def reg_write(row: dict[str, Any], register: str) -> bool:
    mnemonic = row["mnemonic"].lower().split(".")[0]
    if mnemonic in {
        "cmp", "cmn", "tst", "teq", "str", "strb", "strh", "strd",
        "push", "stm", "stmia", "stmdb", "b", "bl", "blx", "bx", "cbz", "cbnz",
        "it", "nop", "tbb", "tbh",
    } or mnemonic.startswith("str"):
        return False
    first = row.get("op_str", "").split(",", 1)[0].strip().lower()
    return first == register.lower()


def resolve_pc_adds(function: dict[str, Any], image: bytes) -> list[dict[str, Any]]:
    """Resolve ADD Rd,PC only when a PC-relative LDR into Rd remains live."""
    out: list[dict[str, Any]] = []
    literals: dict[str, tuple[int, int, int]] = {}
    previous_end: int | None = None
    ldr_re = re.compile(r"\s*(r\d+|ip|sp|lr),\s*\[pc,\s*#(0x[0-9a-f]+|[0-9]+)\]\s*$", re.I)
    add_re = re.compile(r"\s*(r\d+|ip|sp|lr),\s*pc\s*$", re.I)
    for row in flatten(function):
        address = int(row["address"], 0)
        if previous_end is not None and address != previous_end:
            literals.clear()
        previous_end = address + int(row["size"])
        lm = ldr_re.fullmatch(row.get("op_str", "")) if row["mnemonic"].lower().startswith("ldr") else None
        am = add_re.fullmatch(row.get("op_str", "")) if row["mnemonic"].lower().split(".")[0] == "add" else None
        if lm:
            reg = lm.group(1).lower()
            cell = thumb_literal_address(address, int(lm.group(2), 0))
            value = u32(image, cell)
            if value is not None:
                literals[reg] = (value, cell, address)
        elif am:
            reg = am.group(1).lower()
            prior = literals.get(reg)
            if prior:
                value, cell, ldr_at = prior
                computed = thumb_register_pc(address) + value
                off, kind = image_offset(computed, len(image))
                out.append({
                    "literal_load_at": hex(ldr_at), "literal_cell": hex(cell),
                    "literal_value": hex(value), "add_at": hex(address),
                    "pc_value": hex(thumb_register_pc(address)),
                    "computed_value": hex(computed),
                    "file_offset": hex(off) if off is not None else None,
                    "value_kind": kind,
                })
            literals.pop(reg, None)
        else:
            dest = row.get("op_str", "").split(",", 1)[0].strip().lower()
            if reg_write(row, dest):
                literals.pop(dest, None)
        mnemonic = row["mnemonic"].lower().split(".")[0]
        if mnemonic in {"b", "bx", "bxj", "bl", "blx", "tbb", "tbh"} or row["mnemonic"].lower().startswith("pop") and "pc" in row.get("op_str", "").lower():
            literals.clear()
        # Conditional branches retain state on the sequential fall-through path.
    return out


def resolve_indexed_loads(function: dict[str, Any], pc_adds: list[dict[str, Any]], image: bytes) -> list[dict[str, Any]]:
    """Resolve LDR [base,index] with both values live on the fall-through path."""
    rows = flatten(function)
    pc_by_addr = {x["add_at"]: x for x in pc_adds if x.get("file_offset")}
    literals: dict[str, int] = {}
    bases: dict[str, int] = {}
    ldr_literal = re.compile(r"\s*(r\d+|ip|sp|lr),\s*\[pc,\s*#(0x[0-9a-f]+|[0-9]+)\]\s*$", re.I)
    indexed = re.compile(r"\s*(r\d+|ip|sp|lr),\s*\[(r\d+|ip|sp|lr),\s*(r\d+|ip|sp|lr)\]\s*$", re.I)
    out: list[dict[str, Any]] = []
    previous_end: int | None = None
    for row in rows:
        address = int(row["address"], 0)
        if previous_end is not None and address != previous_end:
            literals.clear()
            bases.clear()
        previous_end = address + int(row["size"])
        mnemonic = row["mnemonic"].lower()
        lm = ldr_literal.fullmatch(row.get("op_str", "")) if mnemonic.startswith("ldr") else None
        im = indexed.fullmatch(row.get("op_str", "")) if mnemonic.startswith("ldr") else None
        if lm:
            dest = lm.group(1).lower()
            value = u32(image, thumb_literal_address(address, int(lm.group(2), 0)))
            if value is None:
                literals.pop(dest, None)
            else:
                literals[dest] = value
                bases.pop(dest, None)
        elif row["address"] in pc_by_addr:
            dest = row.get("op_str", "").split(",", 1)[0].strip().lower()
            literals.pop(dest, None)
            bases[dest] = int(pc_by_addr[row["address"]]["file_offset"], 0)
        elif not im:
            dest = row.get("op_str", "").split(",", 1)[0].strip().lower()
            if reg_write(row, dest):
                literals.pop(dest, None)
                bases.pop(dest, None)
        if im:
            dest, base_reg, index_reg = (x.lower() for x in im.groups())
            if base_reg in bases and index_reg in literals:
                off = bases[base_reg] + literals[index_reg]
                word = u32(image, off)
                out.append({
                    "instruction": row["address"], "base_register": base_reg,
                    "base_file_offset": hex(bases[base_reg]), "index_register": index_reg,
                    "index_value": hex(literals[index_reg]),
                    "effective_file_offset": hex(off),
                    "loaded_word": hex(word) if word is not None else None,
                    "in_image": word is not None,
                })
            literals.pop(dest, None)
            bases.pop(dest, None)
        # Only unconditional control transfers end the linear fall-through state.
        base_mnemonic = mnemonic.split(".")[0]
        if base_mnemonic in {"b", "bx", "bxj", "bl", "blx", "tbb", "tbh"} or (base_mnemonic == "pop" and "pc" in row.get("op_str", "").lower()):
            literals.clear()
            bases.clear()
    return out


def trace_cfg(md: Any, image: bytes, start: int, max_blocks: int = 40, max_instructions: int = 380, max_span: int = 0x20000) -> dict[str, Any]:
    q = deque([start])
    queued = {start}
    seen: set[int] = set()
    blocks: list[dict[str, Any]] = []
    calls: list[dict[str, Any]] = []
    transfers: list[dict[str, Any]] = []
    literals: list[dict[str, Any]] = []
    while q and len(blocks) < max_blocks and len(seen) < max_instructions:
        block_start = q.popleft()
        pc = block_start
        rows = []
        while 0 <= pc <= len(image) - 2 and abs(pc - start) <= max_span and len(seen) < max_instructions and pc not in seen:
            ins = next(iter(md.disasm(image[pc:min(pc + 4, len(image))], pc, count=1)), None)
            if ins is None:
                break
            seen.add(pc)
            mnemonic = ins.mnemonic.lower()
            rows.append({"address": hex(pc), "size": ins.size, "mnemonic": mnemonic, "op_str": ins.op_str, "bytes": ins.bytes.hex()})
            if mnemonic.startswith("ldr") and len(ins.operands) > 1:
                from capstone.arm_const import ARM_OP_MEM, ARM_REG_PC
                op = ins.operands[1]
                if op.type == ARM_OP_MEM and op.mem.base == ARM_REG_PC:
                    cell = thumb_literal_address(pc, int(op.mem.disp))
                    value = u32(image, cell)
                    literals.append({"at": hex(pc), "cell": hex(cell), "value": hex(value) if value is not None else None})
            nxt = pc + ins.size
            if mnemonic in {"bl", "blx"}:
                from capstone.arm_const import ARM_OP_IMM
                imm = next((int(op.imm) for op in ins.operands if op.type == ARM_OP_IMM), None)
                calls.append({"at": hex(pc), "mnemonic": mnemonic, "target": hex(imm & ~1) if imm is not None else None, "kind": "direct" if imm is not None else "indirect", "operands": ins.op_str})
                pc = nxt
                continue
            if mnemonic == "bx" and ins.op_str.strip().lower() == "lr" or (mnemonic.startswith("pop") and "pc" in ins.op_str.lower()):
                break
            if mnemonic in {"tbb", "tbh"}:
                transfers.append({"at": hex(pc), "mnemonic": mnemonic, "kind": "table_dispatch", "operands": ins.op_str})
                break
            is_cond = is_conditional_branch(mnemonic)
            is_uncond_b = mnemonic.split(".")[0] == "b" and not is_cond and mnemonic not in {"bl", "blx"}
            if is_cond or is_uncond_b or mnemonic in {"cbz", "cbnz"}:
                from capstone.arm_const import ARM_OP_IMM
                imm = next((int(op.imm) for op in ins.operands if op.type == ARM_OP_IMM), None)
                if imm is not None:
                    target = imm & ~1
                    if 0 <= target < len(image) and abs(target - start) <= max_span and target not in queued:
                        q.append(target)
                        queued.add(target)
                else:
                    transfers.append({"at": hex(pc), "mnemonic": mnemonic, "kind": "indirect_branch", "operands": ins.op_str})
                if is_cond or mnemonic in {"cbz", "cbnz"}:
                    pc = nxt
                    continue
                break
            pc = nxt
        blocks.append({"start": hex(block_start), "instructions": rows})
    return {"entry": hex(start), "block_count": len(blocks), "instruction_count": len(seen), "truncated": bool(q),
            "blocks": blocks, "direct_calls": calls, "other_transfers": transfers, "literals": literals}


def resolve_callback_chain(image: bytes, indexed_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Inspect pointer chain and callback fields without assuming object semantics."""
    out = []
    for item in indexed_rows:
        word = item.get("loaded_word")
        if not item.get("in_image") or word is None:
            continue
        root_value = int(word, 0)
        root_off, root_kind = image_offset(root_value, len(image))
        record: dict[str, Any] = {
            "source_indexed_load": item["instruction"],
            "global_cell": item["effective_file_offset"],
            "loaded_root_value": word,
            "root_file_offset": hex(root_off) if root_off is not None else None,
            "root_value_kind": root_kind,
            "first_dereference": None,
            "callback_fields": [],
        }
        if root_off is not None:
            first_cell = root_off + 0x14
            ptr = u32(image, first_cell)
            first = {"cell_file_offset": hex(first_cell), "value": hex(ptr) if ptr is not None else None}
            record["first_dereference"] = first
            if ptr is not None:
                ptr_off, ptr_kind = image_offset(ptr, len(image))
                first["value_file_offset"] = hex(ptr_off) if ptr_off is not None else None
                first["value_kind"] = ptr_kind
                if ptr_off is not None:
                    for field in CALLBACK_FIELDS:
                        cell = ptr_off + field
                        fn = u32(image, cell)
                        fn_off = None
                        fn_kind = "unresolved"
                        if fn is not None:
                            fn_off, fn_kind = image_offset(fn & ~1, len(image))
                        record["callback_fields"].append({
                            "field_offset": hex(field), "cell_file_offset": hex(cell),
                            "value": hex(fn) if fn is not None else None,
                            "target_file_offset": hex(fn_off) if fn_off is not None else None,
                            "target_kind": fn_kind,
                            "thumb_bit": bool(fn is not None and fn & 1),
                        })
        out.append(record)
    # De-duplicate records by global cell and keep deterministic output.
    unique = {x["global_cell"]: x for x in out}
    return [unique[key] for key in sorted(unique, key=lambda x: int(x, 0))]


def validate_previous(previous: dict[str, Any]) -> None:
    x = previous["a7ii"]["input"]
    size, digest = IMAGES["a7ii"]
    if x["size"] != size or x["sha256"].lower() != digest or not x["verified"]:
        raise ValueError("previous report does not identify the expected A7 II AV-CAM")
    fn = next((f for f in previous["a7ii"]["functions"] if f.get("key") == "S1_helper_230CF4"), None)
    if fn is None or int(fn["entry"], 0) != 0x230CF4:
        raise ValueError("previous report lacks S1 helper 0x230CF4")
    targets = {int(x["file_offset"], 0) for x in fn.get("pc_add_targets", []) if x.get("file_offset")}
    if not {0x8FE160, 0xB87280}.issubset(targets):
        raise ValueError(f"previous report lacks the confirmed global bases: {sorted(hex(x) for x in targets)}")


def main() -> int:
    p = argparse.ArgumentParser()
    for key in ("a7ii", "previous-report", "output-prefix"):
        p.add_argument("--" + key, type=Path, required=True)
    args = p.parse_args()
    try:
        from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB, __version__ as capstone_version
        image = args.a7ii.read_bytes()
        size, digest = IMAGES["a7ii"]
        if len(image) != size or sha256(image) != digest:
            raise ValueError("A7 II AV-CAM size/SHA-256 mismatch")
        previous_bytes = args.previous_report.read_bytes()
        previous = json.loads(previous_bytes.decode("utf-8-sig"))
        validate_previous(previous)
        md = Cs(CS_ARCH_ARM, CS_MODE_THUMB)
        md.detail = True
        functions = []
        for key, offset in ROOTS:
            fn = trace_cfg(md, image, offset)
            fn["key"] = key
            fn["pc_add_targets"] = resolve_pc_adds(fn, image)
            fn["indexed_load_candidates"] = resolve_indexed_loads(fn, fn["pc_add_targets"], image)
            functions.append(fn)
        old_fn = next(f for f in previous["a7ii"]["functions"] if f.get("key") == "S1_helper_230CF4")
        old_fn = json.loads(json.dumps(old_fn))
        # Re-decode the old function's fall-through dataflow using the fixed resolver.
        old_fn["pc_add_targets"] = [x for x in old_fn.get("pc_add_targets", [])]
        old_fn["indexed_load_candidates"] = resolve_indexed_loads(old_fn, old_fn["pc_add_targets"], image)
        callback = []
        for fn in functions:
            callback.extend(fn["indexed_load_candidates"])
        callback.extend(old_fn["indexed_load_candidates"])
        callback_chain = resolve_callback_chain(image, callback)
        result = {
            "schema_version": 1,
            "tool": {"name": Path(__file__).name, "version": "1.0.0", "sha256": sha256(Path(__file__).read_bytes()), "capstone": capstone_version},
            "input": {"size": size, "sha256": digest, "verified": True},
            "previous_report_sha256": sha256(previous_bytes),
            "scope": "Read-only bounded Thumb CFG at explicit direct-call targets plus register-aware dataflow replay of the prior S1 helper. No whole-image sweep.",
            "fixed_indexed_load_resolver": {
                "rule": "Conditional branches retain register state on sequential fall-through; discontinuities and unconditional transfers invalidate it.",
                "prior_S1_helper_entry": old_fn["entry"],
                "indexed_load_candidates": old_fn["indexed_load_candidates"],
            },
            "functions": functions,
            "callback_pointer_chains": callback_chain,
            "limits": [
                "Each CFG is bounded to 40 basic blocks, 380 instructions, and a 0x20000-byte span from its root.",
                "The explicit roots are direct-call or tail-branch targets from the prior verified report; this is not a full call graph.",
                "Callback pointer chains are emitted only when each dereference maps inside the image; values are not assigned semantic names.",
                "A decoded helper or callback does not prove that the path is activated during normal AF operation.",
                "No firmware bytes are changed; no camera is accessed, flashed, or tested."
            ],
        }
        prefix = args.output_prefix
        prefix.parent.mkdir(parents=True, exist_ok=True)
        jp, mp = prefix.with_suffix(".json"), prefix.with_suffix(".md")
        if jp.exists() or mp.exists():
            raise ValueError("refusing to overwrite an existing report")
        jp.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        lines = ["# PhaseAF state-conversion and callback-path follow-up", "",
                 f"Tool SHA-256: `{result['tool']['sha256']}`", f"A7 II AV-CAM SHA-256: `{digest}`", "",
                 "## Corrected S1 indexed load", "",
                 "The earlier resolver discarded register state at a conditional branch. This version retains values only along sequential fall-through and resets state at code discontinuities and unconditional transfers.", ""]
        for item in old_fn["indexed_load_candidates"]:
            lines.append(f"- `{item['instruction']}`: base `{item['base_file_offset']}` + index `{item['index_value']}` = `{item['effective_file_offset']}`; loaded word `{item['loaded_word']}`.")
        lines += ["", "## Explicit helper roots", ""]
        for fn in functions:
            lines.append(f"### `{fn['entry']}` — {fn['key']}")
            lines.append(f"{fn['instruction_count']} instructions, {fn['block_count']} blocks; {len(fn['direct_calls'])} direct-call instructions.")
            for call in fn["direct_calls"]:
                lines.append(f"- `{call['at']}` {call['mnemonic']} -> `{call['target'] or call['operands']}` ({call['kind']}).")
            for item in fn["pc_add_targets"]:
                lines.append(f"- ADD-PC `{item['add_at']}` computes `{item['computed_value']}`; image offset `{item['file_offset']}`.")
            for item in fn["indexed_load_candidates"]:
                lines.append(f"- Indexed load `{item['instruction']}` -> image offset `{item['effective_file_offset']}`, word `{item['loaded_word']}`.")
            lines.append("")
        lines += ["## Callback pointer-chain candidates", ""]
        for chain in callback_chain:
            lines.append(f"- Global cell `{chain['global_cell']}` contains `{chain['loaded_root_value']}`; root file offset `{chain['root_file_offset']}`.")
            lines.append(f"  - First dereference: `{chain['first_dereference']}`")
            for field in chain["callback_fields"]:
                lines.append(f"  - Field `{field['field_offset']}`: `{field['value']}` -> `{field['target_file_offset']}` ({field['target_kind']}).")
        lines += ["", "## Limits", ""] + ["- " + x for x in result["limits"]]
        mp.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print("Tool SHA-256:", result["tool"]["sha256"])
        print("A7 II roots:", len(functions))
        for item in old_fn["indexed_load_candidates"]:
            print("Prior S1 indexed load:", item["instruction"], item["effective_file_offset"], item["loaded_word"])
        for fn in functions:
            print(fn["entry"], fn["key"], "insns", fn["instruction_count"], "blocks", fn["block_count"], "calls", len(fn["direct_calls"]))
        print("Callback pointer chains:", len(callback_chain))
        print("JSON:", jp)
        print("Markdown:", mp)
        print("Firmware inputs read-only.")
        return 0
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError, struct.error) as error:
        print("ERROR:", error)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
