#!/usr/bin/env python3
"""Find PC-relative Thumb vptr-construction idioms in verified A7/A7 II AV-CAM images.

This is a constrained candidate scan, not a complete code map or runtime
reachability proof. It decodes only windows that pass a halfword-level
instruction-pattern prefilter, then validates the complete constructor-like
instruction sequence with Capstone.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
from pathlib import Path
from typing import Any

TOOL_VERSION = "1.0.0"
EXPECTED_IMAGES = {
    "a7": {
        "size": 10_884_172,
        "sha256": "2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54",
    },
    "a7ii": {
        "size": 12_127_544,
        "sha256": "412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4",
    },
}
EXPECTED_BASE = 0x43541000

# Stable Thumb-16 encodings from the observed MarioAfcState ctor-like pattern:
# LDR r3,[PC,#imm]; LDR r2,[PC,#imm]; ADD r3,PC; PUSH {r4,lr}.
SEQUENCE = (
    ("ldr", "r3"),
    ("ldr", "r2"),
    ("add", "r3"),
    ("push", "r4"),
    ("mov", "r4"),
    ("ldr", "r3"),
    ("adds", "r3"),
    ("str", "r3"),
    ("bl", ""),
    ("mov", "r0"),
    ("pop", "r4"),
)
SEQUENCE_OFFSETS = (0, 2, 4, 6, 8, 10, 12, 14, 16, 20, 22)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def thumb_ldr_literal_address(instruction_address: int, displacement: int) -> int:
    """Thumb literal LDR uses Align(address + 4, 4) plus its byte displacement."""
    return (((instruction_address + 4) & ~3) + displacement) & 0xFFFFFFFF


def thumb_register_pc_value(instruction_address: int) -> int:
    """A Thumb register read of PC in ADD (register) is instruction address + 4."""
    return (instruction_address + 4) & 0xFFFFFFFF


def u32le(data: bytes, offset: int) -> int | None:
    if offset < 0 or offset + 4 > len(data):
        return None
    return struct.unpack_from("<I", data, offset)[0]


def parse_immediate(text: str) -> int:
    value = text.strip().lower().replace("#", "")
    return int(value, 0)


def parse_pc_ldr_operand(op_str: str, destination: str) -> int:
    match = re.fullmatch(
        rf"\s*{destination}\s*,\s*\[pc\s*,\s*#(0x[0-9a-f]+|[0-9]+)\]\s*",
        op_str.lower(),
    )
    if not match:
        raise ValueError("unexpected PC-relative LDR operands: " + op_str)
    return parse_immediate(match.group(1))


def resolve_table_vptr(
    image: bytes,
    instruction_offset: int,
    ldr_r3_displacement: int,
    ldr_r2_displacement: int,
    link_base: int,
) -> dict[str, Any]:
    """Resolve the observed LDR/LDR/ADD-PC/LDR/ADD-8 lookup without mutating input."""
    literal1_address = thumb_ldr_literal_address(
        instruction_offset, ldr_r3_displacement
    )
    literal2_address = thumb_ldr_literal_address(
        instruction_offset + 2, ldr_r2_displacement
    )
    literal1 = u32le(image, literal1_address)
    literal2 = u32le(image, literal2_address)
    result: dict[str, Any] = {
        "literal1_address": "0x%x" % literal1_address,
        "literal2_address": "0x%x" % literal2_address,
        "literal1_word": ("0x%08x" % literal1) if literal1 is not None else None,
        "literal2_word": ("0x%08x" % literal2) if literal2 is not None else None,
        "add_pc_value": "0x%08x" % (
            link_base + thumb_register_pc_value(instruction_offset + 4)
        ),
        "table_address": None,
        "table_file_offset": None,
        "table_word": None,
        "vptr_value_after_add_8": None,
    }
    if literal1 is None or literal2 is None:
        return result

    table_address = (
        literal1 + link_base + thumb_register_pc_value(instruction_offset + 4) + literal2
    ) & 0xFFFFFFFF
    table_file_offset = (table_address - link_base) & 0xFFFFFFFF
    result["table_address"] = "0x%08x" % table_address
    result["table_file_offset"] = "0x%x" % table_file_offset
    table_word = u32le(image, table_file_offset)
    if table_word is not None:
        result["table_word"] = "0x%08x" % table_word
        result["vptr_value_after_add_8"] = "0x%08x" % ((table_word + 8) & 0xFFFFFFFF)
    return result


def _normalise_operand(op: str) -> str:
    return re.sub(r"\s+", "", op.lower())


def validate_instruction_sequence(rows: list[Any], start: int) -> dict[str, Any] | None:
    """Validate mnemonic, operands, size and contiguous addresses for the idiom."""
    by_address = {int(row.address): row for row in rows}
    expected_addresses = [start + off for off in SEQUENCE_OFFSETS]
    if any(address not in by_address for address in expected_addresses):
        return None

    actual_rows = [by_address[address] for address in expected_addresses]
    if [int(row.size) for row in actual_rows] != [2, 2, 2, 2, 2, 2, 2, 2, 4, 2, 2]:
        return None

    for row, (mnemonic, destination) in zip(actual_rows, SEQUENCE):
        if row.mnemonic.lower() != mnemonic:
            return None
        operand = _normalise_operand(row.op_str)
        if destination and mnemonic not in {"push", "pop"} and not operand.startswith(destination):
            return None

    if parse_pc_ldr_operand(actual_rows[0].op_str, "r3") < 0:
        return None
    if parse_pc_ldr_operand(actual_rows[1].op_str, "r2") < 0:
        return None
    if _normalise_operand(actual_rows[2].op_str) != "r3,pc":
        return None
    if _normalise_operand(actual_rows[3].op_str) != "{r4,lr}":
        return None
    if _normalise_operand(actual_rows[4].op_str) != "r4,r0":
        return None
    if _normalise_operand(actual_rows[5].op_str) != "r3,[r3,r2]":
        return None
    if _normalise_operand(actual_rows[6].op_str) != "r3,#8":
        return None
    if _normalise_operand(actual_rows[7].op_str) != "r3,[r0]":
        return None
    if _normalise_operand(actual_rows[9].op_str) != "r0,r4":
        return None
    if _normalise_operand(actual_rows[10].op_str) != "{r4,pc}":
        return None

    try:
        call_target = parse_immediate(actual_rows[8].op_str)
    except ValueError:
        return None

    return {
        "call_target_offset": call_target & 0xFFFFFFFF,
        "ldr_r3_displacement": parse_pc_ldr_operand(actual_rows[0].op_str, "r3"),
        "ldr_r2_displacement": parse_pc_ldr_operand(actual_rows[1].op_str, "r2"),
        "instruction_count": len(actual_rows),
        "byte_length": 24,
        "instructions": [
            {
                "offset": "0x%x" % int(row.address),
                "size": int(row.size),
                "mnemonic": row.mnemonic.lower(),
                "operands": row.op_str,
                "bytes": bytes(row.bytes).hex(),
            }
            for row in actual_rows
        ],
    }


def extract_catalogue_classes(catalogue: dict[str, Any], model: str, image: dict[str, Any]) -> list[dict[str, Any]]:
    section = catalogue[model]
    if int(section["file_size"]) != image["size"]:
        raise ValueError(model + " RTTI catalogue size does not match the verified AV-CAM")
    if str(section["sha256"]).lower() != image["sha256"]:
        raise ValueError(model + " RTTI catalogue hash does not match the verified AV-CAM")
    link_base = int(section["header_link_base"], 0)
    if link_base != EXPECTED_BASE:
        raise ValueError(model + " unexpected linked base in RTTI catalogue")

    objects = section.get("typeinfo_objects_and_vtable_refs", [])
    by_typeinfo_offset = {
        str(item.get("typeinfo_offset", "")).lower(): item
        for item in objects if item.get("typeinfo_offset")
    }
    result: list[dict[str, Any]] = []
    for item in objects:
        name = str(item.get("name", ""))
        if "CPafState" in name:
            family = "PhaseAF"
        elif "MarioAfcState" in name:
            family = "MarioAfc"
        else:
            continue
        for ref in item.get("references", []):
            if not ref.get("vtable_candidate"):
                continue
            ap_text = ref.get("vtable_address_point_candidate")
            if not ap_text:
                continue
            ap_offset = int(ap_text, 0)
            methods = {}
            method_modes = {}
            for method in ref.get("method_pointer_candidates", []):
                slot = method.get("slot_index")
                code = method.get("code_offset_hex")
                if slot is not None and code:
                    methods[int(slot)] = int(code, 0)
                    method_modes[int(slot)] = bool(method.get("thumb_bit", False))
            base_offset_text = str(item.get("base_typeinfo_offset_candidate") or "").lower()
            base_object = by_typeinfo_offset.get(base_offset_text)
            base_name = base_object.get("name") if base_object else item.get("base_type_name_candidate")
            base_slot1 = None
            if base_object:
                for base_ref in base_object.get("references", []):
                    if base_ref.get("vtable_candidate"):
                        base_slot1 = next(
                            (int(m["code_offset_hex"], 0)
                             for m in base_ref.get("method_pointer_candidates", [])
                             if m.get("slot_index") == 1 and m.get("code_offset_hex")),
                            None,
                        )
                        if base_slot1 is not None:
                            break
            result.append({
                "name": name,
                "family": family,
                "typeinfo_offset": item.get("typeinfo_offset"),
                "vtable_rtti_cell": ref.get("cell_offset_hex"),
                "address_point_offset": ap_text,
                "address_point_absolute": "0x%08x" % (link_base + ap_offset),
                "base_typeinfo_offset": base_offset_text or None,
                "base_type_name": base_name,
                "base_slot1_code_offset": ("0x%x" % base_slot1) if base_slot1 is not None else None,
                "methods": {str(k): "0x%x" % v for k, v in sorted(methods.items())},
                "method_modes": {str(k): method_modes[k] for k in sorted(method_modes)},
            })
    if not result:
        raise ValueError(model + " catalogue yielded no PhaseAF or MarioAfc vtable candidates")
    return result


def collect_seed_entries(
    classes: list[dict[str, Any]],
    codeflow: dict[str, Any],
    image_size: int,
) -> list[dict[str, Any]]:
    """Collect only RTTI vtable method entries and direct BL targets from seeded codeflow."""
    seeds: dict[int, dict[str, Any]] = {}

    def add(offset: int, source: dict[str, Any]) -> None:
        if offset < 0 or offset >= image_size or offset & 1:
            return
        entry = seeds.setdefault(offset, {"offset": offset, "sources": []})
        if source not in entry["sources"]:
            entry["sources"].append(source)

    for cls in classes:
        for slot_text, code_text in cls["methods"].items():
            slot = int(slot_text)
            if not cls.get("method_modes", {}).get(slot_text, False):
                continue
            add(int(code_text, 0), {
                "kind": "rtti_vtable_method",
                "class": cls["name"],
                "family": cls["family"],
                "slot": slot,
            })

    for function in codeflow.get("functions", []):
        if str(function.get("mode", "")).upper() != "THUMB":
            continue
        for call in function.get("direct_calls", []):
            if call.get("call_kind") != "direct" or call.get("mnemonic", "").lower() != "bl":
                continue
            if call.get("target_in_image") is not True or not call.get("target"):
                continue
            try:
                target = int(call["target"], 0)
            except (TypeError, ValueError):
                continue
            add(target, {
                "kind": "seeded_direct_bl_target",
                "caller_seed": function.get("seed"),
                "instruction": call.get("instruction"),
            })

    return [
        {
            "offset": row["offset"],
            "offset_hex": "0x%x" % row["offset"],
            "sources": row["sources"],
            "source_kinds": sorted({x["kind"] for x in row["sources"]}),
        }
        for _, row in sorted(seeds.items())
    ]


def _decode_candidate(md: Any, image: bytes, offset: int, link_base: int,
                      classes: list[dict[str, Any]]) -> dict[str, Any] | None:
    rows = list(md.disasm(image[offset:offset + 32], offset))
    signature = validate_instruction_sequence(rows, offset)
    if signature is None:
        return None

    lookup = resolve_table_vptr(
        image,
        offset,
        signature["ldr_r3_displacement"],
        signature["ldr_r2_displacement"],
        link_base,
    )
    matched_classes: list[dict[str, Any]] = []
    if lookup["vptr_value_after_add_8"] is not None:
        vptr = int(lookup["vptr_value_after_add_8"], 0)
        for cls in classes:
            ap_abs = int(cls["address_point_absolute"], 0)
            ap_off = int(cls["address_point_offset"], 0)
            if vptr in (ap_abs, ap_off):
                matched_classes.append(cls)

    base_target = signature["call_target_offset"]
    for cls in matched_classes:
        cls["base_slot1_call_matches"] = (
            cls["base_slot1_code_offset"] is not None
            and int(cls["base_slot1_code_offset"], 0) == base_target
        )

    target_matches = [
        {
            "class": cls["name"],
            "family": cls["family"],
            "address_point_offset": cls["address_point_offset"],
            "address_point_absolute": cls["address_point_absolute"],
            "base_type_name": cls["base_type_name"],
            "base_slot1_code_offset": cls["base_slot1_code_offset"],
            "base_slot1_call_matches": cls["base_slot1_call_matches"],
        }
        for cls in matched_classes
    ]
    return {
        "candidate_offset": "0x%x" % offset,
        "candidate_mode": "Thumb",
        "function_bounds": None,
        "executable_region_verified": False,
        "pattern_validation": "11-instruction sequence; receiver r0 saved in r4; computed word plus 8 stored to [r0]; direct BL; receiver returned",
        "call_target_offset": "0x%x" % base_target,
        "lookup": lookup,
        "target_matches": target_matches,
        "confidence": (
            "strong_vptr_and_parent_call_match"
            if any(row["base_slot1_call_matches"] for row in target_matches)
            else "pattern_only_or_vptr_match_without_parent_call_confirmation"
        ),
        "instructions": signature["instructions"],
    }


def analyse_model(
    md: Any,
    blob: bytes,
    image: dict[str, Any],
    classes: list[dict[str, Any]],
    codeflow: dict[str, Any],
    model: str,
) -> dict[str, Any]:
    seeds = collect_seed_entries(classes, codeflow, len(blob))
    decoded: list[dict[str, Any]] = []
    for seed in seeds:
        item = _decode_candidate(md, blob, seed["offset"], EXPECTED_BASE, classes)
        if item is not None:
            item["seed_sources"] = seed["sources"]
            item["seed_source_kinds"] = seed["source_kinds"]
            decoded.append(item)

    phase_matches = [
        item for item in decoded
        if any(match["family"] == "PhaseAF" for match in item["target_matches"])
    ]
    mario_matches = [
        item for item in decoded
        if any(match["family"] == "MarioAfc" for match in item["target_matches"])
    ]
    direct_target_seeds = sum(
        1 for seed in seeds if "seeded_direct_bl_target" in seed["source_kinds"]
    )
    rtti_method_seeds = sum(
        1 for seed in seeds if "rtti_vtable_method" in seed["source_kinds"]
    )
    return {
        "label": image["label"],
        "input": image,
        "linked_base": "0x%08x" % EXPECTED_BASE,
        "catalogue_class_count": len(classes),
        "seed_entry_count": len(seeds),
        "rtti_method_seed_count": rtti_method_seeds,
        "direct_bl_target_seed_count": direct_target_seeds,
        "validated_sequence_count": len(decoded),
        "phaseaf_vptr_match_count": len(phase_matches),
        "marioafc_vptr_match_count": len(mario_matches),
        "candidates": decoded,
        "phaseaf_matches": phase_matches,
        "marioafc_calibration_matches": mario_matches,
    }


def make_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# A7 / A7 II PhaseAF PC-relative vptr-construction idiom trace",
        "",
        "**Scope:** Bounded analysis of justified code-entry seeds only. No whole-image byte-pattern scan is performed. This does not claim a complete executable map, caller reachability, runtime object construction, or AF performance change.",
        "",
        "Tool: %s v%s; SHA-256 %s." % (
            report["tool"]["name"], report["tool"]["version"], report["tool"]["sha256"]
        ),
        "RTTI catalogue SHA-256: %s." % report["catalogue"]["sha256"],
        "Seeded code-flow report SHA-256: %s." % report["codeflow"]["sha256"],
        "",
        "## Method",
        "",
        "- Seed only from Thumb method entries identified by the RTTI-derived PhaseAF/MarioAfc vtable catalogue and direct BL targets reached by the existing vtable-seeded code-flow trace.",
        "- Decode a bounded 32-byte window at each seed using Capstone in explicit Thumb mode; do not sweep-disassemble or byte-scan the whole AV-CAM image.",
        "- Require the observed 11-instruction constructor-like sequence: LDR r3,[PC]; LDR r2,[PC]; ADD r3,PC; PUSH; MOV r4,r0; LDR r3,[r3,r2]; ADDS r3,#8; STR r3,[r0]; direct BL; MOV r0,r4; POP.",
        "- Resolve the two literal loads, calculate the table address using the Thumb PC semantics for the 16-bit ADD register form, read the table word, add 8, and compare the result with RTTI-derived vtable address points.",
        "- Compare the direct BL target with the parent class slot-1 method when the RTTI catalogue identifies it. This strengthens the constructor-like interpretation but does not prove execution.",
        "",
    ]
    for key in ("a7", "a7ii"):
        model = report[key]
        lines += [
            "## %s" % model["label"],
            "",
            "- Input: %s bytes; SHA-256 %s (verified)." % (
                model["input"]["size"], model["input"]["sha256"]
            ),
            "- RTTI classes: %d; unique seeded entries: %d (%d RTTI method entries, %d direct BL targets)."
            % (
                model["catalogue_class_count"], model["seed_entry_count"],
                model["rtti_method_seed_count"], model["direct_bl_target_seed_count"]
            ),
            "- Validated constructor-like sequences: %d; PhaseAF vptr matches: %d; MarioAfc calibration matches: %d."
            % (
                model["validated_sequence_count"], model["phaseaf_vptr_match_count"],
                model["marioafc_vptr_match_count"]
            ),
            "",
        ]
        lines += [
            "| Candidate | Seed source(s) | Computed target | Matched class | Family | Parent slot-1 call match | Confidence |",
            "|---:|---|---:|---|---|---|---|",
        ]
        for item in model["candidates"]:
            sources = ", ".join(sorted(set(item["seed_source_kinds"])))
            if not item["target_matches"]:
                lines.append(
                    "| %s | %s | %s | — | — | — | %s |"
                    % (
                        item["candidate_offset"], sources,
                        item["lookup"]["vptr_value_after_add_8"] or "unresolved",
                        item["confidence"]
                    )
                )
                continue
            for match in item["target_matches"]:
                lines.append(
                    "| %s | %s | %s | %s | %s | %s | %s |"
                    % (
                        item["candidate_offset"], sources,
                        item["lookup"]["vptr_value_after_add_8"],
                        match["class"], match["family"],
                        str(match["base_slot1_call_matches"]),
                        item["confidence"],
                    )
                )
        lines.append("")
    lines += [
        "## Interpretation limits",
        "",
        "- The scan is limited to RTTI vtable method entries and direct BL targets reached by the prior seeded code-flow trace. Constructors not present in those seed sets will not be found.",
        "- The catalogue verifies RTTI-derived class names and vtable candidates, not that any candidate reference is executed.",
        "- Candidate addresses are not backed by a complete AV-CAM executable-section/function-boundary map; each bounded decode remains a candidate inspection.",
        "- Computed vptr equality and a matching parent slot-1 call are static constructor-pattern evidence, not proof of callers, allocation, or normal-operation reachability.",
        "- A missing PhaseAF match is bounded by these seeds and this exact idiom. Other compiler idioms, constructor wrappers, relocation/fixup paths, or constructors outside AV-CAM remain possible.",
        "- The scan does not identify image-processing, subject-detection, tracking, motion-prediction, or focus-control algorithms.",
        "- No autofocus performance improvement or backport compatibility is established.",
        "",
    ]
    return "\n".join(line.rstrip() for line in lines)



def analyze(
    a7_path: Path,
    a7ii_path: Path,
    catalogue_path: Path,
    codeflow_path: Path,
    output_prefix: Path,
) -> dict[str, Any]:
    try:
        from capstone import CS_ARCH_ARM, CS_MODE_THUMB, Cs, __version__ as capstone_version
    except ImportError as exc:
        raise ValueError("Capstone is required; use the project fwtool virtual environment") from exc

    catalogue_raw = catalogue_path.read_bytes()
    catalogue = json.loads(catalogue_raw.decode("utf-8-sig"))
    codeflow_raw = codeflow_path.read_bytes()
    codeflow_report = json.loads(codeflow_raw.decode("utf-8-sig"))
    images: dict[str, tuple[bytes, dict[str, Any]]] = {}
    classes_by_model: dict[str, list[dict[str, Any]]] = {}
    codeflow_by_model: dict[str, dict[str, Any]] = {}

    for model, path in (("a7", a7_path), ("a7ii", a7ii_path)):
        if not path.is_file():
            raise ValueError(model + " AV-CAM image not found")
        size = path.stat().st_size
        digest = sha256_file(path)
        expected = EXPECTED_IMAGES[model]
        if size != expected["size"] or digest != expected["sha256"]:
            raise ValueError(
                "%s AV-CAM identity mismatch: %d bytes, SHA-256 %s"
                % (model, size, digest)
            )
        image = {
            "label": "A7" if model == "a7" else "A7 II",
            "size": size,
            "sha256": digest,
            "verified": True,
        }
        blob = path.read_bytes()
        images[model] = (blob, image)
        classes_by_model[model] = extract_catalogue_classes(catalogue, model, image)
        codeflow = codeflow_report[model]
        if int(codeflow["avcam_size"]) != size:
            raise ValueError(model + " seeded code-flow size does not match the verified AV-CAM")
        if str(codeflow["sha256"]).lower() != digest:
            raise ValueError(model + " seeded code-flow hash does not match the verified AV-CAM")
        codeflow_by_model[model] = codeflow

    md = Cs(CS_ARCH_ARM, CS_MODE_THUMB)
    md.detail = False
    result: dict[str, Any] = {
        "schema_version": 1,
        "analysis": "A7/A7 II RTTI- and seeded-control-flow-only PC-relative Thumb vptr-construction trace",
        "tool": {
            "name": Path(__file__).name,
            "version": TOOL_VERSION,
            "sha256": sha256_file(Path(__file__)),
        },
        "catalogue": {
            "name": catalogue_path.name,
            "sha256": sha256_bytes(catalogue_raw),
            "linked_base": "0x%08x" % EXPECTED_BASE,
        },
        "codeflow": {
            "name": codeflow_path.name,
            "sha256": sha256_bytes(codeflow_raw),
        },
        "capstone_version": capstone_version,
        "scope": "Read-only static analysis. No whole-image raw opcode scan is performed; AV-CAM images are verified and never modified.",
        "a7": analyse_model(
            md, images["a7"][0], images["a7"][1], classes_by_model["a7"],
            codeflow_by_model["a7"], "a7"
        ),
        "a7ii": analyse_model(
            md, images["a7ii"][0], images["a7ii"][1], classes_by_model["a7ii"],
            codeflow_by_model["a7ii"], "a7ii"
        ),
        "limitations": [
            "Candidate seeds are limited to RTTI-derived AF/Mario state method entries and direct BL targets reached by the existing vtable-seeded code-flow trace.",
            "No complete AV-CAM executable-section/function-boundary map is available.",
            "Bounded Capstone decoding at a justified seed does not prove that the candidate sequence executes.",
            "A vptr match and parent-slot-1 call match do not prove caller reachability or runtime activation.",
            "Constructors outside the seed set or using another compiler idiom are not searched.",
        ],
    }
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    json_path = output_prefix.with_suffix(".json")
    markdown_path = output_prefix.with_suffix(".md")
    if json_path.exists() or markdown_path.exists():
        raise ValueError("refusing to overwrite an existing report output")
    result["outputs"] = {
        "json": "reports/" + json_path.name,
        "markdown": "reports/" + markdown_path.name,
    }
    json_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    markdown_path.write_text(make_markdown(result) + "\n", encoding="utf-8")
    return result



def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a7", type=Path, required=True)
    parser.add_argument("--a7ii", type=Path, required=True)
    parser.add_argument("--catalogue", type=Path, required=True)
    parser.add_argument("--codeflow", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = analyze(args.a7, args.a7ii, args.catalogue, args.codeflow, args.output_prefix)
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError, struct.error) as exc:
        print("ERROR: " + str(exc))
        return 2
    print("PhaseAF constructor-idiom trace complete.")
    print("Tool SHA-256: " + result["tool"]["sha256"])
    for model in ("a7", "a7ii"):
        item = result[model]
        print(
            "%s: seeds=%d (RTTI=%d, direct BL=%d) validated=%d PhaseAF matches=%d MarioAfc calibrations=%d"
            % (
                item["label"], item["seed_entry_count"], item["rtti_method_seed_count"],
                item["direct_bl_target_seed_count"], item["validated_sequence_count"],
                item["phaseaf_vptr_match_count"], item["marioafc_vptr_match_count"]
            )
        )
    print("JSON: " + str(args.output_prefix.with_suffix(".json")))
    print("Markdown: " + str(args.output_prefix.with_suffix(".md")))
    print("Firmware images were opened read-only; no binaries were modified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
