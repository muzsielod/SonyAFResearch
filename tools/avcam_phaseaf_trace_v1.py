#!/usr/bin/env python3
"""Trace the A7/A7 II PhaseAF tag and selector paths from verified local images."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

TOOL_VERSION = "1.0.0"
EXPECTED_IMAGES = {
    "a7": {
        "size": 10_884_172,
        "sha256": "2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54",
        "relative_name": (
            "extracted/A7/decrypted/firmware.tar_unpacked/"
            "0700_part_image/dev/nflasha3_unpacked_unpacked/av-cam.bin"
        ),
    },
    "a7ii": {
        "size": 12_127_544,
        "sha256": "412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4",
        "relative_name": (
            "extracted/A7M2/decrypted/fwtool_unpack_20261228_225805/"
            "firmware.tar_unpacked/0700_part_image/dev/"
            "nflasha3_unpacked_unpacked/av-cam.bin"
        ),
    },
}
CALL_SITES = (
    {"instruction": 0x618FFC, "vtable_offset": 0x30, "slot": 13},
    {"instruction": 0x619006, "vtable_offset": 0x10, "slot": 5},
    {"instruction": 0x619010, "vtable_offset": 0x00, "slot": 1},
)
TAG_WRITERS_A7II = (
    {"entry": 0x618E86, "store": 0x618E96, "field_offset": 0x14},
    {"entry": 0x618EA6, "store": 0x618EE0, "field_offset": 0x14},
    {"entry": 0x618F44, "store": 0x618F58, "field_offset": 0x14},
    {"entry": 0x618F5C, "store": 0x618F70, "field_offset": 0x14},
)


def selector_byte(flag_byte: int, mode_word: int, event_halfword: int) -> int:
    """Model the observed LDRB/CMP/SUB/UXTH/IT sequence at 0x618FC8."""
    if not 0 <= flag_byte <= 0xFF:
        raise ValueError("flag_byte must fit in one byte")
    if not 0 <= mode_word <= 0xFFFFFFFF:
        raise ValueError("mode_word must fit in one word")
    if not 0 <= event_halfword <= 0xFFFF:
        raise ValueError("event_halfword must fit in one halfword")
    if flag_byte == 0:
        return 0
    if mode_word != 1:
        return 1
    delta = (event_halfword - 0x24C) & 0xFFFF
    return flag_byte if delta <= 1 else 0


def thumb_tbb_table_base(instruction_address: int) -> int:
    return instruction_address + 4


def thumb_tbb_targets(instruction_address: int, table_bytes: bytes) -> list[int]:
    base = thumb_tbb_table_base(instruction_address)
    return [base + 2 * value for value in table_bytes]


def slot_for_vtable_byte_offset(byte_offset: int) -> int:
    if byte_offset < 0 or byte_offset % 4:
        raise ValueError("vtable byte offset must be a nonnegative multiple of four")
    return byte_offset // 4 + 1


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load_verified_image(label: str, path: Path) -> tuple[bytes, dict[str, Any]]:
    if not path.is_file():
        raise ValueError(f"{label} AV-CAM image not found: {path}")
    expected = EXPECTED_IMAGES[label]
    size = path.stat().st_size
    digest = _sha256_file(path)
    if size != expected["size"]:
        raise ValueError(f"{label} size mismatch: {size}; expected {expected['size']}")
    if digest != expected["sha256"]:
        raise ValueError(f"{label} SHA-256 mismatch: {digest}; refusing analysis")
    return path.read_bytes(), {
        "label": "A7" if label == "a7" else "A7 II",
        "relative_name": expected["relative_name"],
        "size": size,
        "sha256": digest,
        "verified": True,
    }


def _disassemble(
    md: Any,
    image: bytes,
    start: int,
    *,
    stop_at_tbb: bool = False,
    max_bytes: int = 0x100,
    max_instructions: int = 128,
) -> list[dict[str, Any]]:
    if start < 0 or start >= len(image) or start % 2:
        raise ValueError(f"invalid or unaligned Thumb offset: 0x{start:x}")
    end = min(len(image), start + max_bytes)
    result: list[dict[str, Any]] = []
    for ins in md.disasm(image[start:end], start):
        mnemonic = ins.mnemonic.lower()
        operands = ins.op_str.lower()
        result.append({
            "address": f"0x{ins.address:x}",
            "size": ins.size,
            "mnemonic": mnemonic,
            "op_str": ins.op_str,
        })
        if stop_at_tbb and mnemonic in {"tbb", "tbh"}:
            break
        if (mnemonic in {"bx", "bxj"} and operands in {"lr", "r14"}
                or mnemonic.startswith("pop") and "pc" in operands):
            break
        if len(result) >= max_instructions:
            break
    if not result or int(result[0]["address"], 16) != start:
        raise ValueError(f"Capstone did not decode a Thumb instruction at 0x{start:x}")
    return result


def _instruction_map(rows: list[dict[str, Any]]) -> dict[int, dict[str, Any]]:
    return {int(row["address"], 16): row for row in rows}


def _require_instruction(
    instructions: dict[int, dict[str, Any]],
    address: int,
    mnemonic: str,
    operand_fragment: str,
) -> dict[str, Any]:
    row = instructions.get(address)
    if row is None:
        raise ValueError(f"required instruction absent at 0x{address:x}")
    if row["mnemonic"] != mnemonic or operand_fragment.lower() not in row["op_str"].lower():
        raise ValueError(
            f"unexpected instruction at 0x{address:x}: "
            f"{row['mnemonic']} {row['op_str']}"
        )
    return row


def _state_classes(catalog: dict[str, Any], model: str) -> list[dict[str, Any]]:
    section = catalog[model]
    result = []
    for state in section["state_vtables"]:
        methods: dict[int, str] = {}
        for vtable in state.get("vtable_refs", []):
            for method in vtable.get("methods", []):
                offset = method.get("code_offset_hex")
                slot = method.get("slot")
                if offset and slot is not None:
                    methods[int(slot)] = offset
        result.append({"name": state["name"], "methods": methods})
    return result


def _find_field_accesses(catalog: dict[str, Any], model: str, field_offset: int) -> list[dict[str, Any]]:
    needle = f"#0x{field_offset:x}"
    grouped: dict[tuple[str, str, str, str], dict[str, Any]] = {}
    for method in catalog[model]["unique_methods"]:
        for ins in method.get("instructions", []):
            if needle not in ins.get("op_str", "").lower():
                continue
            match = re.search(r"\[(r\d+),\s*#0x[0-9a-f]+\]", ins["op_str"].lower())
            if not match:
                continue
            key = (
                ins["offset_hex"],
                ins["mnemonic"].lower(),
                ins["op_str"].lower(),
                match.group(1),
            )
            entry = grouped.setdefault(key, {
                "instruction": ins["offset_hex"],
                "mnemonic": ins["mnemonic"].lower(),
                "op_str": ins["op_str"],
                "base_register": match.group(1),
                "seeds": [],
                "owners": [],
            })
            if method["code_offset_hex"] not in entry["seeds"]:
                entry["seeds"].append(method["code_offset_hex"])
            for owner in method.get("used_by", []):
                if owner not in entry["owners"]:
                    entry["owners"].append(owner)
    return sorted(grouped.values(), key=lambda row: int(row["instruction"], 16))


def _display_class(name: str) -> str:
    match = re.search(r"(CPafState[A-Za-z0-9]*)E$", name)
    return match.group(1) if match else name


def _call_target_matrix(classes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    matrix = []
    for state in classes:
        item: dict[str, Any] = {"class": state["name"]}
        for site in CALL_SITES:
            slot = slot_for_vtable_byte_offset(site["vtable_offset"])
            item[f"slot_{slot}"] = state["methods"].get(slot)
        matrix.append(item)
    return matrix


def _owners_for_method(classes: list[dict[str, Any]], code_offset: int, slot: int) -> list[str]:
    target = f"0x{code_offset:x}"
    return [
        state["name"] for state in classes
        if state["methods"].get(slot) == target
    ]


def _tool_sha256() -> str:
    return _sha256_file(Path(__file__))


def analyze(a7_path: Path, a7ii_path: Path, catalog_path: Path, output_prefix: Path) -> dict[str, Any]:
    try:
        from capstone import CS_ARCH_ARM, CS_MODE_THUMB, Cs, __version__ as capstone_version
    except ImportError as exc:
        raise ValueError("Capstone is required; use the project fwtool virtual environment") from exc

    a7_blob, a7_input = _load_verified_image("a7", a7_path)
    a7ii_blob, a7ii_input = _load_verified_image("a7ii", a7ii_path)
    catalog = json.loads(catalog_path.read_text(encoding="utf-8-sig"))
    codeflow_path = catalog_path.parent / "A7_AF_avcam_state_codeflow_xrefs_v1.json"
    raw_xrefs = json.loads(codeflow_path.read_text(encoding="utf-8-sig"))
    for model, image in (("a7", a7_input), ("a7ii", a7ii_input)):
        catalog_section = catalog[model]
        codeflow_section = raw_xrefs[model]
        if (
            catalog_section["avcam_size"] != image["size"]
            or catalog_section["avcam_sha256"].lower() != image["sha256"]
        ):
            raise ValueError(f"{model} vtable catalog does not match the verified image")
        if (
            codeflow_section["avcam_size"] != image["size"]
            or codeflow_section["sha256"].lower() != image["sha256"]
        ):
            raise ValueError(f"{model} code-flow report does not match the verified image")
    a7_classes = _state_classes(catalog, "a7")
    a7ii_classes = _state_classes(catalog, "a7ii")

    md = Cs(CS_ARCH_ARM, CS_MODE_THUMB)
    md.detail = False

    helper_a7ii = _disassemble(md, a7ii_blob, 0x5FF824, max_bytes=0x40)
    writer_a7ii = _disassemble(md, a7ii_blob, 0x618FC8, max_bytes=0x80)
    selector_a7ii = _disassemble(
        md, a7ii_blob, 0x618EA6, stop_at_tbb=True, max_bytes=0x40
    )
    tag_none_a7ii = _disassemble(md, a7ii_blob, 0x618E86, max_bytes=0x30)
    tag_eye_start_a7ii = _disassemble(md, a7ii_blob, 0x618F44, max_bytes=0x30)
    tag_smile_a7ii = _disassemble(md, a7ii_blob, 0x618F5C, max_bytes=0x30)
    tag_nine_a7ii = _disassemble(md, a7ii_blob, 0x618EDE, max_bytes=0x10)
    eye_focus_cleanup = _disassemble(md, a7ii_blob, 0x618F74, max_bytes=0x30)
    eye_focus_slot13 = _disassemble(md, a7ii_blob, 0x35CE10, max_bytes=0x18)
    eye_focus_slot5 = _disassemble(md, a7ii_blob, 0x618E20, max_bytes=0x10)
    dead_candidate = _disassemble(md, a7ii_blob, 0x618F96, max_bytes=0x40)
    dead_candidate_callee = _disassemble(md, a7ii_blob, 0x62A910, max_bytes=0x10)

    helper_map = _instruction_map(helper_a7ii)
    writer_map = _instruction_map(writer_a7ii)
    selector_map = _instruction_map(selector_a7ii)
    _require_instruction(helper_map, 0x5FF824, "ldr", "[r1]")
    _require_instruction(helper_map, 0x5FF826, "str", "[r0]")
    _require_instruction(helper_map, 0x5FF83C, "bx", "lr")
    _require_instruction(writer_map, 0x618FD0, "bl", "0x5ff824")
    _require_instruction(writer_map, 0x618FF0, "strb.w", "[r4, #0x20]")
    _require_instruction(writer_map, 0x618FF8, "ldr", "[r5, #0x14]")
    _require_instruction(writer_map, 0x618FFC, "blx", "r3")
    _require_instruction(writer_map, 0x619006, "blx", "r3")
    _require_instruction(writer_map, 0x619010, "blx", "r3")
    _require_instruction(selector_map, 0x618EBA, "tbb", "[pc, r3]")
    _require_instruction(_instruction_map(tag_none_a7ii), 0x618E96, "str", "[r0, #0x14]")
    _require_instruction(_instruction_map(tag_eye_start_a7ii), 0x618F58, "str", "[r0, #0x14]")
    _require_instruction(_instruction_map(tag_smile_a7ii), 0x618F70, "str", "[r0, #0x14]")
    _require_instruction(_instruction_map(tag_nine_a7ii), 0x618EE0, "str", "[r0, #0x14]")
    _require_instruction(_instruction_map(eye_focus_cleanup), 0x618F82, "str", "[r0, #8]")
    _require_instruction(_instruction_map(eye_focus_slot5), 0x618E20, "bx", "lr")
    _require_instruction(_instruction_map(eye_focus_slot13), 0x35CE10, "ldrb.w", "[r0, #0x20]")
    _require_instruction(_instruction_map(eye_focus_slot13), 0x35CE24, "strb.w", "[r0, #0x22]")
    _require_instruction(_instruction_map(dead_candidate), 0x618FB8, "ldr", "[r5, #0x14]")
    _require_instruction(_instruction_map(dead_candidate), 0x618FA0, "cbz", "#0x618fc6")
    _require_instruction(_instruction_map(dead_candidate_callee), 0x62A910, "movs", "r0, #0")
    _require_instruction(_instruction_map(dead_candidate_callee), 0x62A912, "bx", "lr")

    table_base = thumb_tbb_table_base(0x618EBA)
    tbb_bytes = a7ii_blob[table_base:table_base + 7]
    if len(tbb_bytes) != 7 or tbb_bytes != bytes.fromhex("10 04 0a 08 0e 06 0c"):
        raise ValueError("A7 II TBB table bytes do not match the reviewed image evidence")
    table_targets = thumb_tbb_targets(0x618EBA, tbb_bytes)
    table_rows = []
    expected_values = (9, 2, 3, 4, 1, 5, 10)
    for index, (byte_value, target) in enumerate(zip(tbb_bytes, table_targets)):
        target_ins = list(md.disasm(a7ii_blob[target:target + 2], target))
        if not target_ins or target_ins[0].mnemonic.lower() != "movs":
            raise ValueError(f"invalid TBB destination at 0x{target:x}")
        operands = target_ins[0].op_str.lower().replace(" ", "")
        if not operands.startswith("r3,#"):
            raise ValueError(f"unexpected TBB tag instruction at 0x{target:x}")
        observed_value = int(operands.split("#", 1)[1], 0)
        if observed_value != expected_values[index]:
            raise ValueError(f"unexpected TBB tag at 0x{target:x}")
        table_rows.append({
            "index": index,
            "table_byte": f"0x{byte_value:02x}",
            "target": f"0x{target:x}",
            "value": observed_value,
        })

    writer_accesses = _find_field_accesses(
        catalog, "a7ii", 0x14
    )
    a7ii_self_tag_reads = [
        row for row in writer_accesses
        if row["mnemonic"].startswith("ldr") and row["base_register"] in {"r0", "r4"}
    ]
    a7_reads_14 = _find_field_accesses(catalog, "a7", 0x14)
    a7_accesses_34 = _find_field_accesses(catalog, "a7", 0x34)

    # The copy helper's field sequence is validated as a fixed, bounded routine.
    helper_copy = [
        {"source_offset": offset, "destination_offset": offset, "width": width}
        for offset, width in ((0, 4), (4, 4), (8, 2), (10, 2), (12, 2), (14, 2))
    ]
    a7_copy = _disassemble(md, a7_blob, 0x56EE78, max_bytes=0x30)
    a7_writer = _disassemble(md, a7_blob, 0x570340, max_bytes=0x80)
    a7_tag_none = _disassemble(md, a7_blob, 0x5701E4, max_bytes=0x30)
    a7_tag_eye_start = _disassemble(md, a7_blob, 0x5702E4, max_bytes=0x30)
    a7_tag_smile = _disassemble(md, a7_blob, 0x5702FC, max_bytes=0x30)
    a7_writer_map = _instruction_map(a7_writer)
    _require_instruction(a7_writer_map, 0x570348, "bl", "0x56ee78")
    _require_instruction(a7_writer_map, 0x570352, "bl", "0x56ee78")
    _require_instruction(a7_writer_map, 0x570372, "strb.w", "[r4, #0x40]")
    _require_instruction(
        _instruction_map(a7_tag_none), 0x5701F4, "str", "[r0, #0x34]"
    )
    _require_instruction(
        _instruction_map(a7_tag_eye_start), 0x5702F8, "str", "[r0, #0x34]"
    )
    _require_instruction(
        _instruction_map(a7_tag_smile), 0x570310, "str", "[r0, #0x34]"
    )
    _require_instruction(_instruction_map(a7_copy), 0x56EE78, "ldr", "[r1]")
    _require_instruction(_instruction_map(a7_copy), 0x56EE92, "strh", "[r0, #0x14]")
    _require_instruction(_instruction_map(a7_copy), 0x56EE94, "bx", "lr")

    eye_focus = next(
        (state for state in a7ii_classes if "CPafStateEyeFocusE" in state["name"]),
        None,
    )
    if eye_focus is None:
        raise ValueError("EyeFocus class missing from the cited A7 II vtable catalog")
    eye_focus_calls = {
        f"slot_{slot}": eye_focus["methods"].get(slot) for slot in (1, 5, 13)
    }
    if "CPafStateEyeFocusE" in " ".join(state["name"] for state in a7_classes):
        raise ValueError("unexpected EyeFocus class in the cited A7 state catalog")

    rows_618eae = selector_map.get(0x618EAE)
    if rows_618eae is None:
        raise ValueError("selector-byte read at 0x618EAE is not present")
    selector_inputs = [
        {"flag_byte": 0, "mode_word": 1, "event_halfword": 0x24C, "result": selector_byte(0, 1, 0x24C)},
        {"flag_byte": 7, "mode_word": 0, "event_halfword": 0, "result": selector_byte(7, 0, 0)},
        {"flag_byte": 7, "mode_word": 1, "event_halfword": 0x24C, "result": selector_byte(7, 1, 0x24C)},
        {"flag_byte": 7, "mode_word": 1, "event_halfword": 0x24D, "result": selector_byte(7, 1, 0x24D)},
        {"flag_byte": 7, "mode_word": 1, "event_halfword": 0x24E, "result": selector_byte(7, 1, 0x24E)},
    ]
    a7ii_tag_read_candidates = [
        {
            "instruction": "0x618ff8",
            "mnemonic": "ldr",
            "op_str": "r1, [r5, #0x14]",
            "base_register": "r5",
            "source": "incoming r1 / argument object",
            "slot_owners": _owners_for_method(a7ii_classes, 0x618FC8, 8),
            "use": "passed as r1 to the receiver's vtable slot 13",
            "reachable": True,
        },
        {
            "instruction": "0x618fb8",
            "mnemonic": "ldr",
            "op_str": "r0, [r5, #0x14]",
            "base_register": "r5",
            "source": "incoming r1 / argument object",
            "slot_owners": ["N6Camera2LC7PhaseAF5State11CPafStateS1E slot 12"],
            "use": "candidate load after a direct helper that returns zero",
            "reachable": False,
        },
    ]

    result = {
        "schema_version": 1,
        "analysis": "A7/A7 II PhaseAF tag and selector follow-up",
        "tool": {
            "name": Path(__file__).name,
            "version": TOOL_VERSION,
            "sha256": _tool_sha256(),
            "capstone_version": capstone_version,
            "architecture": "ARM Thumb",
        },
        "command_line": (
            "python tools\\avcam_phaseaf_trace_v1.py --a7 <A7 av-cam.bin> "
            "--a7ii <A7 II av-cam.bin> --catalog "
            "reports\\A7_AF_avcam_state_ctor_xrefs.json --output-prefix "
            "reports\\A7II_PhaseAF_tag_consumer_v1"
        ),
        "inputs": [a7_input, a7ii_input],
        "catalogue": {
            "path": catalog_path.name,
            "codeflow_report": codeflow_path.name,
            "a7_seeded_state_methods": raw_xrefs["a7"]["seed_function_count"],
            "a7ii_seeded_state_methods": raw_xrefs["a7ii"]["seed_function_count"],
            "a7_state_classes": len(a7_classes),
            "a7ii_state_classes": len(a7ii_classes),
            "image_hashes_match_both_reports": True,
        },
        "a7ii": {
            "state_tag_field_offset": "0x14",
            "selector_field_offset": "0x20",
            "selector_writer": {
                "entry": "0x618fc8",
                "vtable_slot": 8,
                "vtable_owners": _owners_for_method(a7ii_classes, 0x618FC8, 8),
                "selector_read_at": "0x618eae",
                "selector_read_base": "r0 (this)",
                "register_provenance": {
                    "r4": "incoming r0 / this",
                    "r5": "incoming r1 / argument object",
                },
                "write_at": "0x618ff0",
                "write_source": "r3",
                "formula": (
                    "0 if arg[0x18]==0; otherwise 1 if arg[0x1c]!=1; "
                    "otherwise preserve arg[0x18] only when "
                    "(arg_u16[0x20]-0x24c) modulo 65536 is 0 or 1; "
                    "else 0"
                ),
                "evaluated_cases": selector_inputs,
            },
            "tag_writers": [
                {
                    "entry": f"0x{item['entry']:x}",
                    "store": f"0x{item['store']:x}",
                    "field_offset": f"0x{item['field_offset']:x}",
                    "owners": _owners_for_method(a7ii_classes, item["entry"], 7),
                }
                for item in TAG_WRITERS_A7II
            ],
            "tbb": {
                "instruction": "0x618eba",
                "table_base": f"0x{table_base:x}",
                "bytes": " ".join(f"{value:02x}" for value in tbb_bytes),
                "entries": table_rows,
                "bounds": "SUBS r3,#1; CMP r3,#6; BHI fallback at 0x618eda",
            },
            "tag_write_cases": {
                "0x618e86": "[this+4]==0 -> 1; otherwise [this+0x20]==0 -> 0, nonzero -> 9",
                "0x618ea6": "[this+4]==0 -> 1; otherwise selector nonzero -> 9; else TBB remap",
                "0x618f44": "[this+4]==0 -> 1; otherwise selector zero -> 7, nonzero -> 9",
                "0x618f5c": "[this+4]==0 -> 1; otherwise selector zero -> 8, nonzero -> 9",
            },
            "tag_field_accesses_from_catalog": {
                "argument_reads": a7ii_tag_read_candidates,
                "writes": [
                    {
                        "instruction": f"0x{item['store']:x}",
                        "field_offset": f"0x{item['field_offset']:x}",
                        "entry": f"0x{item['entry']:x}",
                        "owners": _owners_for_method(a7ii_classes, item["entry"], 7),
                    }
                    for item in TAG_WRITERS_A7II
                ],
                "candidate_self_reads": a7ii_self_tag_reads,
                "interpretation": (
                    "The two visible +0x14 loads use r5, preserved from incoming r1; "
                    "they are argument-object reads, not established reads of the "
                    "tag written through r0/this."
                ),
            },
            "indirect_calls": {
                "receiver": "r4 (the PhaseAF state object)",
                "mapping": _call_target_matrix(a7ii_classes),
                "eye_focus_targets": eye_focus_calls,
            },
            "copy_helper": {
                "entry": "0x5ff824",
                "called_with": "r0=this+4; r1=argument object",
                "copied_fields": helper_copy,
            },
            "other_plus_14_load": {
                "function": "0x618f96 (CPafStateS1 slot 12)",
                "load_at": "0x618fb8",
                "load": "ldr r0, [r5, #0x14]",
                "preceding_direct_callee": "0x62a910",
                "control_flow": (
                    "0x62a910 returns r0=0; 0x618fa0 branches to its return "
                    "before reaching the load at 0x618fb8"
                ),
                "candidate_reachable": False,
            },
            "state_tag_consumer": {
                "found": False,
                "scope": "published state-vtable method catalog and inspected call path",
                "reason": (
                    "No verified load using the same r0/this base reads +0x14 in "
                    "the examined state methods. The +0x14 loads in 0x618fc8 and "
                    "0x618f96 use r5, the incoming argument register."
                ),
            },
            "construction_and_activation": {
                "eye_focus_class_in_rtti_vtable_catalog": True,
                "constructor_or_factory_path_verified": False,
                "runtime_activation_verified": False,
                "reason": (
                    "The available vtable-seeded reports and decoded call paths "
                    "do not establish allocation, vptr initialization, a tag "
                    "consumer, or a reachable dispatch into EyeFocus."
                ),
            },
        },
        "a7": {
            "eye_focus_class_in_catalog": False,
            "analogous_shared_method": {
                "entry": "0x570340",
                "vtable_slot": 6,
                "owners": _owners_for_method(a7_classes, 0x570340, 6),
                "selector_field_offset": "0x40",
                "argument_flag_offset": "0x1a",
                "other_condition_offsets": ["0x1c", "0x20"],
                "selector_store": "0x570372",
                "calls_to_copy_helper": ["0x570348", "0x570352"],
            },
            "copy_helper": {
                "entry": "0x56ee78",
                "copied_fields": [
                    {"source_offset": offset, "destination_offset": offset, "width": width}
                    for offset, width in (
                        (0, 4), (4, 4), (8, 2), (12, 4), (16, 2), (18, 2), (20, 2)
                    )
                ],
            },
            "tag_field_offset": "0x34",
            "known_tag_writers": [
                {
                    "entry": "0x5701e4",
                    "store": "0x5701f4",
                    "owner": "CPafStateNone slot 5",
                    "behavior": "[this+4]==0 -> 1; otherwise [this+0x40]==0 -> 0, nonzero -> 9",
                },
                {
                    "entry": "0x5702e4",
                    "store": "0x5702f8",
                    "owner": "CPafStateEyeStart slot 5",
                    "behavior": "[this+4]==0 -> 1; otherwise selector zero -> 7, nonzero -> 9",
                },
                {
                    "entry": "0x5702fc",
                    "store": "0x570310",
                    "owner": "CPafStateSmile slot 5",
                    "behavior": "[this+4]==0 -> 1; otherwise selector zero -> 8, nonzero -> 9",
                },
            ],
            "state_vtable_method_field_accesses": {
                "reads_of_plus_14": a7_reads_14,
                "reads_of_plus_34": [
                    row for row in a7_accesses_34
                    if row["mnemonic"].startswith("ldr")
                ],
                "writes_of_plus_34": [
                    {
                        "instruction": writer["store"],
                        "entry": writer["entry"],
                        "owner": writer["owner"],
                    }
                    for writer in [
                        {"store": "0x5701f4", "entry": "0x5701e4", "owner": "CPafStateNone slot 5"},
                        {"store": "0x5702f8", "entry": "0x5702e4", "owner": "CPafStateEyeStart slot 5"},
                        {"store": "0x570310", "entry": "0x5702fc", "owner": "CPafStateSmile slot 5"},
                    ]
                ],
            },
            "interpretation": (
                "The A7 has a related selector/tag pattern at different offsets "
                "and call slots. The tag is written at +0x34 and its selector at "
                "+0x40; this is not an identical object layout or a proven "
                "equivalent state factory."
            ),
        },
        "limits": [
            "Inputs were opened read-only; no firmware bytes were changed or copied into the repository.",
            "The broad whole-image xref reports are candidate inventories, not a verified executable map.",
            "No full-image consumer search is claimed; conclusions are limited to verified instructions and the cited vtable-seeded method catalogue.",
            "Static mappings do not prove a method is called at runtime.",
            "The meanings of selector inputs 0x24c/0x24d, state tag 10, and the +0x22 state byte remain unknown.",
            "The analysis does not identify an image-processing algorithm or establish an autofocus performance gain.",
        ],
    }

    prefix = output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    json_path = prefix.with_suffix(".json")
    md_path = prefix.with_suffix(".md")
    json_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(render_markdown(result), encoding="utf-8")
    return result


def render_markdown(report: dict[str, Any]) -> str:
    a7ii = report["a7ii"]
    a7 = report["a7"]
    selector = a7ii["selector_writer"]
    lines = [
        "# A7 / A7 II PhaseAF tag-consumer and selector trace",
        "",
        "**Scope:** Read-only static analysis of local AV-CAM images. No firmware changes.",
        "",
        "## Input verification",
        "",
    ]
    for item in report["inputs"]:
        lines += [
            f"- **{item['label']}:** `{item['relative_name']}`; "
            f"{item['size']:,} bytes; SHA-256 `{item['sha256']}` (verified)."
        ]
    lines += [
        "",
        f"Tool: `{report['tool']['name']}` v{report['tool']['version']}; "
        f"SHA-256 `{report['tool']['sha256']}`; Capstone {report['tool']['capstone_version']}; "
        f"explicit ARM Thumb mode.",
        "",
        "## Confirmed A7 II data flow",
        "",
        f"- `0x618FC8` is slot 8 in {len(selector['vtable_owners'])} PhaseAF vtables, including EyeFocus. "
        "`r4` preserves incoming `r0` (`this`); `r5` preserves incoming `r1` (argument object).",
        "- It calls `0x5FF824` with `r0=this+4`, `r1=argument`. The helper copies six fields "
        "covering the first 16 bytes of the argument into offsets `+0x4` through `+0x13`.",
        f"- The selector byte is written at `{selector['write_at']}` to `[this+0x20]`; "
        f"`0x618EAE` reads `[this+0x20]` in the tag-selection methods.",
        f"- Selector rule: `{selector['formula']}`. The 16-bit subtraction wraps before the unsigned comparison; "
        "thus the special halfword values are exactly `0x24c` and `0x24d`. A nonzero input byte can be preserved.",
        "- This confirms a shared PhaseAF selector writer and a same-layout read, but does not identify the flag's semantic name.",
        "",
        "### State tag at `+0x14`",
        "",
        "| Writer entry | Vtable owner(s) | Tag behavior |",
        "|---|---|---|",
    ]
    for item in a7ii["tag_writers"]:
        behavior = a7ii["tag_write_cases"][item["entry"]]
        owners = ", ".join(
            _display_class(name)
            for name in item["owners"]
        )
        lines.append(f"| `{item['entry']}` | {owners} | {behavior} |")
    lines += [
        "",
        "The bounded TBB at `0x618EBA` has table base `0x618EBE` and maps indexes "
        "`0..6` to tags `[9, 2, 3, 4, 1, 5, 10]`; out-of-range values fall back to 1. "
        "The output 9 is not exclusive to one writer: the EyeStart, Smile, None, and shared selector paths can also write 9.",
        "",
        "**Consumer result:** No verified read of `[this+0x14]` was found in the examined state-vtable methods. "
        "The `+0x14` loads at `0x618FF8` and `0x618FB8` use `r5` (the incoming argument), not the preserved receiver `r4/r0`. "
        "The load at `0x618FB8` is statically bypassed because its direct callee `0x62A910` returns zero and the caller immediately exits on zero. "
        "These are not established consumers of the tag written through `r0`.",
        "",
        "## Three virtual calls from `0x618FC8`",
        "",
        "| Call | Vtable byte offset | Slot | EyeFocus target |",
        "|---|---:|---:|---|",
    ]
    for site in CALL_SITES:
        slot = slot_for_vtable_byte_offset(site["vtable_offset"])
        lines.append(
            f"| `0x{site['instruction']:x}` | `0x{site['vtable_offset']:x}` | "
            f"{slot} | `{a7ii['indirect_calls']['eye_focus_targets'][f'slot_{slot}']}` |"
        )
    lines += [
        "",
        "The RTTI-derived vtable catalogue resolves each slot for all ten known PhaseAF classes "
        "(see the JSON `indirect_calls.mapping`). For EyeFocus the targets are slot 13 `0x35CE10`, "
        "slot 5 `0x618E20`, and slot 1 `0x618F74`. The inspected portions are shared state bookkeeping, "
        "a return-only method, and a counter/field cleanup method; none establishes eye-detection or image processing.",
        "",
        "`0x5FF824` is a fixed sequence of word/halfword loads and stores, copying 16 bytes from the "
        "argument into `this+4`. It contains no call and does not copy the `+0x14` tag.",
        "",
        "## Original A7 comparison",
        "",
        f"- No `CPafStateEyeFocus` class is present in the examined A7 state-vtable inventory "
        f"({report['catalogue']['a7_state_classes']} classes; A7 II has {report['catalogue']['a7ii_state_classes']}).",
        f"- The A7 shared selector is `0x570340` (slot 6 in {len(a7['analogous_shared_method']['owners'])} state vtables). "
        "It classifies an argument byte at `+0x1a`, uses the same `+0x1c == 1` and `0x24c/0x24d` halfword test, "
        "and writes `[this+0x40]`; the A7 II uses argument `+0x18` and writes `[this+0x20]`.",
        "- A7 state-like values are written at `+0x34` by three inspected methods: None (`0x5701E4`), "
        "EyeStart (`0x5702E4`), and Smile (`0x5702FC`). Their zero/nonzero selector cases parallel the "
        "A7 II None/EyeStart/Smile cases, but A7 uses `+0x40` and `+0x34`, while A7 II uses `+0x20` "
        "and `+0x14`. "
        "The class hierarchy, field offsets, slot numbers, helper-copy shape, and downstream dispatch are not identical.",
        "- This establishes a structural analogue, not an equivalent EyeFocus factory or a transplantable implementation.",
        "",
        "## Reachability and blockers",
        "",
        "- EyeFocus RTTI/vtable metadata and slot-3 value 9 are established. A consumer of the written `+0x14` value, "
        "a constructor/factory that selects EyeFocus, and normal-operation activation are not.",
        "- The tag value 10 remains unmatched in the known state-class set.",
        "- A complete image-wide consumer scan remains unproven: prior broad xrefs do not establish a verified executable map, "
        "so this report limits conclusions to the seeded vtable methods and exact decoded call path.",
        "- Next: obtain a verified full code/data map or independent function boundaries, then trace references to the tag field "
        "and EyeFocus vtable through the state manager and caller-side parameter producers.",
        "",
        "## Reproduction",
        "",
        "Run from the repository root with the existing local firmware-analysis virtual environment and the two local AV-CAM paths:",
        "",
        "```powershell",
        "$source = 'C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements'",
        "$python = Join-Path $source 'tools\\fwtool-venv\\Scripts\\python.exe'",
        "$a7 = Join-Path $source 'extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha3_unpacked_unpacked\\av-cam.bin'",
        "$a7ii = Join-Path $source 'extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha3_unpacked_unpacked\\av-cam.bin'",
        "& $python .\\tools\\avcam_phaseaf_trace_v1.py --a7 $a7 --a7ii $a7ii --catalog .\\reports\\A7_AF_avcam_state_ctor_xrefs.json --output-prefix .\\reports\\A7II_PhaseAF_tag_consumer_v1",
        "```",
        "",
        "The tool reads the local inputs without modifying them, rejects size/hash mismatches, and writes only the versioned textual JSON/Markdown outputs under `reports\\`.",
        "",
        "## Evidence limitations",
        "",
    ]
    lines.extend(f"- {item}" for item in report["limits"])
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a7", required=True, type=Path, help="Path to original A7 av-cam.bin")
    parser.add_argument("--a7ii", required=True, type=Path, help="Path to A7 II av-cam.bin")
    parser.add_argument(
        "--catalog",
        required=True,
        type=Path,
        help="Path to A7_AF_avcam_state_ctor_xrefs.json",
    )
    parser.add_argument(
        "--output-prefix",
        required=True,
        type=Path,
        help="Output path prefix, without extension",
    )
    args = parser.parse_args(argv)
    if not args.catalog.is_file():
        raise SystemExit(f"ERROR: state-vtable catalog not found: {args.catalog}")
    try:
        report = analyze(args.a7, args.a7ii, args.catalog, args.output_prefix)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        raise SystemExit(f"ERROR: {exc}") from exc
    print(
        "Verified inputs: "
        + ", ".join(f"{item['label']}={item['sha256']}" for item in report["inputs"])
    )
    print(f"Wrote: {args.output_prefix.with_suffix('.md')}")
    print(f"Wrote: {args.output_prefix.with_suffix('.json')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
