#!/usr/bin/env python3
"""Bounded, read-only follow-up for PhaseAF state mapping and indirect data slots."""
from __future__ import annotations

import argparse
import hashlib
import json
import struct
from collections import deque
from pathlib import Path
from typing import Any

BASE = 0x43541000
EXPECTED_SIZE = 12_127_544
EXPECTED_SHA256 = "412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4"
ROOTS = [
    ("state_input_source_1C9EDC", 0x1C9EDC),
    ("external_global_field_getter_1BAC60", 0x1BAC60),
]
TABLES = [
    ("state_mapping_table_2F3444", 0x6DACAC, 4),
    ("state_mapping_table_2F3460", 0x6DACBC, 3),
]
DISPATCH_BASE = 0xB87280
DISPATCH_INDEX = 0x5D9C
DISPATCH_CELL = DISPATCH_BASE + DISPATCH_INDEX
BYTE_POINTER_CELL = 0xB900B8
MEMBER_OFFSETS = (0x1D4, 0x1D8, 0x1DC, 0x1F0, 0x1F4)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_u32(data: bytes, offset: int) -> int | None:
    if 0 <= offset <= len(data) - 4:
        return struct.unpack_from("<I", data, offset)[0]
    return None


def thumb_literal_address(address: int, displacement: int) -> int:
    return ((address + 4) & ~3) + displacement


def thumb_register_pc(address: int) -> int:
    return address + 4


def image_offset(value: int, image_size: int, base: int = BASE) -> tuple[int | None, str]:
    if base <= value < base + image_size:
        return value - base, "linked_address"
    if 0 <= value < image_size:
        return value, "raw_image_offset_candidate"
    return None, "outside_image"


def clipped_window(data: bytes, center: int, before: int, after: int) -> dict[str, Any]:
    start = max(0, center - before)
    end = min(len(data), center + after)
    chunk = data[start:end]
    words = []
    for pos in range(0, len(chunk) - (len(chunk) % 4), 4):
        words.append({"offset": hex(start + pos), "value": hex(struct.unpack_from("<I", chunk, pos)[0])})
    return {"start": hex(start), "end_exclusive": hex(end), "length": len(chunk),
            "bytes_hex": chunk.hex(), "words_le": words}


def decode_table(data: bytes, offset: int, count: int) -> list[dict[str, Any]]:
    if offset < 0 or count < 0 or offset + count * 4 > len(data):
        raise ValueError("table outside verified image")
    out = []
    for index in range(count):
        cell = offset + index * 4
        value = read_u32(data, cell)
        # These are lookup-table outputs, not known pointers. Small values must
        # remain scalar candidates rather than being mislabeled as raw offsets.
        off = value - BASE if BASE <= value < BASE + len(data) else None
        kind = "linked_address_candidate" if off is not None else "scalar_or_unresolved_value"
        out.append({"index": index, "cell": hex(cell), "value": hex(value),
                    "mapped_file_offset": hex(off) if off is not None else None,
                    "value_kind": kind, "thumb_bit": bool(value & 1) if off is not None else None})
    return out


def classify_pointer(value: int, image_size: int, code_pointer: bool = False) -> dict[str, Any]:
    if value == 0:
        return {"value": "0x0", "mapped_file_offset": None, "value_kind": "null_pointer",
                "thumb_bit": False, "classification": "null_pointer"}
    off, kind = image_offset(value & ~1 if code_pointer else value, image_size)
    if off is None:
        classification = "unresolved"
    elif code_pointer and value & 1:
        classification = "thumb_code_pointer_candidate"
    elif code_pointer:
        classification = "mapped_pointer_without_thumb_bit"
    else:
        classification = "data_pointer_candidate"
    return {"value": hex(value), "mapped_file_offset": hex(off) if off is not None else None,
            "value_kind": kind, "thumb_bit": bool(value & 1), "classification": classification}


def member_chain(data: bytes, root_value: int) -> dict[str, Any]:
    if root_value == 0:
        return {"root_value": "0x0", "root_file_offset": None, "root_value_kind": "null_pointer",
                "first_member_offset": "0x14", "first_member_cell": None,
                "first_member_value": None, "first_member_mapped_offset": None, "members": []}
    root_off, root_kind = image_offset(root_value, len(data))
    result: dict[str, Any] = {
        "root_value": hex(root_value),
        "root_file_offset": hex(root_off) if root_off is not None else None,
        "root_value_kind": root_kind,
        "first_member_offset": "0x14",
        "first_member_cell": None,
        "first_member_value": None,
        "first_member_mapped_offset": None,
        "members": [],
    }
    if root_off is None:
        return result
    first_cell = root_off + 0x14
    first_value = read_u32(data, first_cell)
    result["first_member_cell"] = hex(first_cell)
    result["first_member_value"] = hex(first_value) if first_value is not None else None
    if first_value is None:
        return result
    if first_value == 0:
        result["first_member_value_kind"] = "null_pointer"
        return result
    first_off, first_kind = image_offset(first_value, len(data))
    result["first_member_mapped_offset"] = hex(first_off) if first_off is not None else None
    result["first_member_value_kind"] = first_kind
    if first_off is None:
        return result
    for member in MEMBER_OFFSETS:
        cell = first_off + member
        value = read_u32(data, cell)
        item = {"member_offset": hex(member), "cell_file_offset": hex(cell),
                "value": hex(value) if value is not None else None}
        if value is not None:
            item.update(classify_pointer(value, len(data), code_pointer=True))
            item["code_target_preview"] = None
        result["members"].append(item)
    return result


def is_conditional_branch(mnemonic: str) -> bool:
    return mnemonic.lower().split(".")[0] in {
        "cbz", "cbnz", "beq", "bne", "bcs", "bcc", "bmi", "bpl",
        "bvs", "bvc", "bhi", "bls", "bge", "blt", "bgt", "ble", "bhs", "blo",
    }


def trace_cfg(md: Any, image: bytes, start: int, max_blocks: int = 36,
              max_instructions: int = 320, max_span: int = 0x18000) -> dict[str, Any]:
    from capstone.arm_const import ARM_OP_IMM, ARM_OP_MEM, ARM_REG_PC

    queue = deque([start])
    queued = {start}
    seen: set[int] = set()
    blocks: list[dict[str, Any]] = []
    calls: list[dict[str, Any]] = []
    transfers: list[dict[str, Any]] = []
    literals: list[dict[str, Any]] = []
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
            if mnemonic.startswith("ldr") and len(ins.operands) > 1:
                operand = ins.operands[1]
                if operand.type == ARM_OP_MEM and operand.mem.base == ARM_REG_PC:
                    cell = thumb_literal_address(pc, int(operand.mem.disp))
                    value = read_u32(image, cell)
                    literals.append({"instruction": hex(pc), "literal_cell": hex(cell),
                                     "value": hex(value) if value is not None else None})
            nxt = pc + ins.size
            if mnemonic in {"bl", "blx"}:
                target = next((int(op.imm) for op in ins.operands if op.type == ARM_OP_IMM), None)
                calls.append({"at": hex(pc), "mnemonic": mnemonic,
                              "target": hex(target & ~1) if target is not None else None,
                              "kind": "direct" if target is not None else "indirect", "operands": ins.op_str})
                pc = nxt
                continue
            if mnemonic == "bx" and ins.op_str.strip().lower() == "lr" or (mnemonic.startswith("pop") and "pc" in ins.op_str.lower()):
                break
            if mnemonic in {"tbb", "tbh"}:
                transfers.append({"at": hex(pc), "mnemonic": mnemonic, "kind": "table_dispatch", "operands": ins.op_str})
                break
            conditional = is_conditional_branch(mnemonic)
            unconditional = mnemonic.split(".")[0] == "b" and not conditional
            if conditional or unconditional:
                target = next((int(op.imm) for op in ins.operands if op.type == ARM_OP_IMM), None)
                if target is not None:
                    target &= ~1
                    if 0 <= target < len(image) and abs(target - start) <= max_span and target not in queued:
                        queue.append(target)
                        queued.add(target)
                else:
                    transfers.append({"at": hex(pc), "mnemonic": mnemonic, "kind": "indirect_branch", "operands": ins.op_str})
                if conditional:
                    pc = nxt
                    continue
                break
            pc = nxt
        blocks.append({"start": hex(block_start), "instructions": rows})
    return {"entry": hex(start), "block_count": len(blocks), "instruction_count": len(seen),
            "truncated": bool(queue), "blocks": blocks, "direct_calls": calls,
            "other_transfers": transfers, "literals": literals}


def validate_previous(previous: dict[str, Any]) -> dict[str, Any]:
    inp = previous.get("input", {})
    if inp.get("size") != EXPECTED_SIZE or inp.get("sha256", "").lower() != EXPECTED_SHA256 or not inp.get("verified"):
        raise ValueError("previous report does not verify expected A7 II image")
    fn = previous.get("fixed_indexed_load_resolver", {}).get("indexed_load_candidates", [])
    match = next((x for x in fn if x.get("instruction", "").lower() == "0x230d22"), None)
    if not match or match.get("effective_file_offset", "").lower() != "0xb900b8" or match.get("loaded_word", "").lower() != "0x4403575b":
        raise ValueError("previous report lacks corrected S1 indexed-load anchor")
    dispatch = next((x for x in previous.get("functions", []) if x.get("key") == "recorder_secondary_helper_237BC"), None)
    if not dispatch or int(dispatch.get("entry", "0"), 0) != 0x237BC:
        raise ValueError("previous report lacks 0x237BC secondary helper")
    required = {0xB87280}
    bases = {int(x["file_offset"], 0) for x in dispatch.get("pc_add_targets", []) if x.get("file_offset")}
    if not required.issubset(bases):
        raise ValueError("0x237BC no longer resolves to expected shared table base")
    return {"previous_report_sha256": None,
            "corrected_indexed_load": match,
            "secondary_helper_entry": dispatch["entry"],
            "shared_table_base": "0xB87280"}


def main() -> int:
    parser = argparse.ArgumentParser()
    for key in ("a7ii", "previous-report", "output-prefix"):
        parser.add_argument("--" + key, type=Path, required=True)
    args = parser.parse_args()
    try:
        from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB, __version__ as capstone_version
        image = args.a7ii.read_bytes()
        if len(image) != EXPECTED_SIZE or sha256(image) != EXPECTED_SHA256:
            raise ValueError("A7 II AV-CAM size/SHA-256 mismatch")
        previous_bytes = args.previous_report.read_bytes()
        previous = json.loads(previous_bytes.decode("utf-8-sig"))
        anchors = validate_previous(previous)
        anchors["previous_report_sha256"] = sha256(previous_bytes)

        tables = []
        for name, offset, count in TABLES:
            entries = decode_table(image, offset, count)
            tables.append({"name": name, "offset": hex(offset), "entry_count": count, "entries": entries})

        table_root = read_u32(image, DISPATCH_CELL)
        if table_root is None:
            raise ValueError("shared dispatch root cell is outside image")
        chain = member_chain(image, table_root)

        byte_pointer = read_u32(image, BYTE_POINTER_CELL)
        if byte_pointer is None:
            raise ValueError("S1 byte-pointer cell is outside image")
        byte_off, byte_kind = image_offset(byte_pointer, len(image))
        byte_window = clipped_window(image, byte_off, 0x20, 0x40) if byte_off is not None else None

        md = Cs(CS_ARCH_ARM, CS_MODE_THUMB)
        md.detail = True
        functions = []
        for key, offset in ROOTS:
            fn = trace_cfg(md, image, offset)
            fn["key"] = key
            functions.append(fn)

        result = {
            "schema_version": 1,
            "tool": {"name": Path(__file__).name, "version": "1.0.0", "sha256": sha256(Path(__file__).read_bytes()), "capstone": capstone_version},
            "input": {"size": len(image), "sha256": EXPECTED_SHA256, "verified": True},
            "previous_report_anchors": anchors,
            "scope": "Read-only bounded Thumb CFG plus exact data-cell inspection in the verified A7 II AV-CAM. No whole-image sweep.",
            "state_mapping_tables": tables,
            "shared_dispatch": {"base": hex(DISPATCH_BASE), "index": hex(DISPATCH_INDEX),
                                "cell": hex(DISPATCH_CELL), "root_value": hex(table_root),
                                "member_chain": chain},
            "s1_byte_store_target": {"source_cell": hex(BYTE_POINTER_CELL), "value": hex(byte_pointer),
                                      "mapped_file_offset": hex(byte_off) if byte_off is not None else None,
                                      "value_kind": byte_kind, "low_bit_set": bool(byte_pointer & 1),
                                      "window": byte_window,
                                      "consumer_instruction": "0x230D26: STRB r1,[r3]"},
            "functions": functions,
            "limits": [
                "The image identity and prior-report anchors are checked before analysis.",
                "Function traces are bounded to 36 blocks, 320 instructions, and 0x18000 bytes per root.",
                "The data-cell reads describe the static AV-CAM file image; runtime initialization may change these cells.",
                "A member value is only a code-pointer candidate when its address maps into the image and its low bit is consistent with Thumb; actual invocation is not proven.",
                "The byte-store target is reported as an address used by STRB, not assumed to be a function pointer.",
                "No firmware bytes are changed; no camera is accessed, flashed, or tested."
            ],
        }
        prefix = args.output_prefix
        prefix.parent.mkdir(parents=True, exist_ok=True)
        jp, mp = prefix.with_suffix(".json"), prefix.with_suffix(".md")
        if jp.exists() or mp.exists():
            raise ValueError("refusing to overwrite existing report")
        jp.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

        lines = ["# PhaseAF state-table and indirect-member data follow-up", "",
                 f"Tool SHA-256: `{result['tool']['sha256']}`",
                 f"A7 II AV-CAM SHA-256: `{EXPECTED_SHA256}`", "",
                 "## State mapping tables", ""]
        for table in tables:
            lines.append(f"### `{table['name']}` at `{table['offset']}`")
            for item in table["entries"]:
                lines.append(f"- Index {item['index']}: `{item['value']}` ({item['value_kind']}; Thumb bit={item['thumb_bit']}).")
            lines.append("")
        lines += ["## Shared indirect member chain", "",
                  f"Lookup cell `{hex(DISPATCH_CELL)}` contains `{hex(table_root)}`.",
                  f"The helper dereferences `[root+0x14]`; the resulting member base and the sampled member slots are in JSON.", ""]
        for item in chain["members"]:
            lines.append(f"- Member `{item['member_offset']}` at cell `{item['cell_file_offset']}`: `{item['value']}`; {item.get('classification')} ({item.get('value_kind')}).")
        lines += ["", "## S1 byte-store destination", "",
                  f"Cell `{hex(BYTE_POINTER_CELL)}` contains `{hex(byte_pointer)}` -> file offset `{hex(byte_off) if byte_off is not None else 'unmapped'}` ({byte_kind}).",
                  "The earlier S1 helper uses this value as the base of a byte store. The window is a data inspection only; it is not decoded as code.", "",
                  "## Additional bounded function traces", ""]
        for fn in functions:
            lines.append(f"### `{fn['entry']}` — {fn['key']}")
            lines.append(f"{fn['instruction_count']} instructions, {fn['block_count']} blocks; truncated={fn['truncated']}.")
            if fn["direct_calls"]:
                lines.append("Calls: " + ", ".join(f"`{x['at']} -> {x['target'] or x['operands']}`" for x in fn["direct_calls"]))
            for block in fn["blocks"]:
                for row in block["instructions"]:
                    lines.append(f"- `{row['address']}` `{row['mnemonic']} {row['op_str']}`")
            lines.append("")
        lines += ["## Limits", ""] + ["- " + x for x in result["limits"]]
        mp.write_text("\n".join(lines) + "\n", encoding="utf-8")

        print("Tool SHA-256:", result["tool"]["sha256"])
        print("Verified A7 II AV-CAM:", len(image), EXPECTED_SHA256)
        for table in tables:
            print(table["name"], table["offset"], "entries", ",".join(x["value"] for x in table["entries"]))
        print("Dispatch cell:", hex(DISPATCH_CELL), "root", hex(table_root))
        print("Member cells:", len(chain["members"]), "first pointer", chain["first_member_value"])
        for item in chain["members"]:
            print(" member", item["member_offset"], "cell", item["cell_file_offset"], "value", item["value"], item.get("classification"))
        print("S1 byte-store target:", hex(byte_pointer), "file offset", hex(byte_off) if byte_off is not None else None)
        for fn in functions:
            print(fn["entry"], fn["key"], "instructions", fn["instruction_count"], "blocks", fn["block_count"], "calls", len(fn["direct_calls"]))
        print("JSON:", jp)
        print("Markdown:", mp)
        print("Firmware inputs read-only.")
        return 0
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError, struct.error) as error:
        print("ERROR:", error)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
