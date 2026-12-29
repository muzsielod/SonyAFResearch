#!/usr/bin/env python3
"""Probe PhaseAF vtable address-point references and Thumb MOVW/MOVT construction.

Read-only analysis of locally supplied A7/A7 II AV-CAM images. This is a
candidate-finding pass, not a complete code/data map or reachability proof.
"""
from __future__ import annotations

import argparse
import bisect
import hashlib
import json
import struct
import sys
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


def decode_thumb_mov_imm(data: bytes, offset: int) -> dict[str, int | str] | None:
    """Decode a Thumb-2 MOVW/MOVT immediate at a halfword-aligned offset."""
    if offset < 0 or offset + 4 > len(data) or offset & 1:
        return None
    hw1, hw2 = struct.unpack_from("<HH", data, offset)
    if hw2 & 0x8000:
        return None
    opcode = hw1 & 0xFBF0
    if opcode == 0xF240:
        kind = "movw"
    elif opcode == 0xF2C0:
        kind = "movt"
    else:
        return None
    imm16 = (
        ((hw1 & 0x000F) << 12)
        | (((hw1 >> 10) & 1) << 11)
        | (((hw2 >> 12) & 0x7) << 8)
        | (hw2 & 0x00FF)
    )
    rd = (hw2 >> 8) & 0xF
    return {"kind": kind, "rd": rd, "imm16": imm16}


def scan_thumb_mov_immediates(data: bytes) -> tuple[list[dict[str, int]], list[dict[str, int]]]:
    """Collect all raw MOVW/MOVT opcode candidates on halfword boundaries."""
    movws: list[dict[str, int]] = []
    movts: list[dict[str, int]] = []
    for offset in range(0, len(data) - 3, 2):
        ins = decode_thumb_mov_imm(data, offset)
        if ins is None:
            continue
        row = {"offset": offset, "rd": int(ins["rd"]), "imm16": int(ins["imm16"])}
        if ins["kind"] == "movw":
            movws.append(row)
        else:
            movts.append(row)
    return movws, movts


def _find_pairs_from_scan(
    movws: list[dict[str, int]],
    movts: list[dict[str, int]],
    target_value: int,
    *,
    max_gap: int = 0x40,
    limit: int = 100,
) -> list[dict[str, Any]]:
    low = target_value & 0xFFFF
    high = (target_value >> 16) & 0xFFFF
    lows = [x for x in movws if x["imm16"] == low]
    highs = [x for x in movts if x["imm16"] == high]
    movw_by_reg: dict[int, list[int]] = {}
    movt_by_reg: dict[int, list[int]] = {}
    for item in lows:
        movw_by_reg.setdefault(item["rd"], []).append(item["offset"])
    for item in highs:
        movt_by_reg.setdefault(item["rd"], []).append(item["offset"])
    for offsets in (*movw_by_reg.values(), *movt_by_reg.values()):
        offsets.sort()

    pairs: list[dict[str, Any]] = []
    # MOVW followed by MOVT.
    for movw in lows:
        offsets = movt_by_reg.get(movw["rd"], [])
        first = bisect.bisect_left(offsets, movw["offset"] + 4)
        last = bisect.bisect_right(offsets, movw["offset"] + max_gap)
        for movt_offset in offsets[first:last]:
            pairs.append({
                "order": "MOVW_then_MOVT",
                "movw_offset": movw["offset"],
                "movt_offset": movt_offset,
                "destination_register": f"r{movw['rd']}",
                "gap_bytes": movt_offset - movw["offset"],
            })
            if len(pairs) >= limit:
                return pairs

    # MOVT followed by MOVW.
    for movt in highs:
        offsets = movw_by_reg.get(movt["rd"], [])
        first = bisect.bisect_left(offsets, movt["offset"] + 4)
        last = bisect.bisect_right(offsets, movt["offset"] + max_gap)
        for movw_offset in offsets[first:last]:
            pairs.append({
                "order": "MOVT_then_MOVW",
                "movw_offset": movw_offset,
                "movt_offset": movt["offset"],
                "destination_register": f"r{movt['rd']}",
                "gap_bytes": movw_offset - movt["offset"],
            })
            if len(pairs) >= limit:
                return pairs
    return sorted(pairs, key=lambda x: min(x["movw_offset"], x["movt_offset"]))


def find_mov_pairs(
    data: bytes,
    target_value: int,
    *,
    max_gap: int = 0x40,
    limit: int = 100,
) -> list[dict[str, Any]]:
    """Find same-register MOVW/MOVT pairs which could materialize target_value."""
    movws, movts = scan_thumb_mov_immediates(data)
    return _find_pairs_from_scan(movws, movts, target_value, max_gap=max_gap, limit=limit)


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _load_verified(label: str, path: Path) -> tuple[bytes, dict[str, Any]]:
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
        "size": size,
        "sha256": digest,
        "verified": True,
    }


def _find_all(data: bytes, needle: bytes, limit: int) -> list[int]:
    offsets: list[int] = []
    pos = 0
    while len(offsets) < limit:
        found = data.find(needle, pos)
        if found < 0:
            break
        offsets.append(found)
        pos = found + 1
    return offsets


def _probe_model(
    label: str,
    blob: bytes,
    xref_model: dict[str, Any],
    max_hits: int,
) -> dict[str, Any]:
    points = xref_model.get("vtable_address_points", [])
    link_base = int(xref_model.get("linked_base_candidate", "0"), 0)
    if not points or not link_base:
        raise ValueError(f"{label}: missing vtable address points or linked base in xref report")

    movws, movts = scan_thumb_mov_immediates(blob)
    results = []
    for point in points:
        offset = int(point["address_point_offset"], 0)
        absolute = int(point["address_point_absolute"], 0)
        if absolute != link_base + offset:
            raise ValueError(
                f"{label}: inconsistent address point for {point.get('name')}: "
                f"{absolute:#x} != {link_base:#x}+{offset:#x}"
            )
        raw_abs = struct.pack("<I", absolute)
        raw_off = struct.pack("<I", offset)
        abs_hits = _find_all(blob, raw_abs, max_hits)
        off_hits = _find_all(blob, raw_off, max_hits) if offset != absolute else []
        absolute_pairs = _find_pairs_from_scan(movws, movts, absolute, limit=max_hits)
        offset_pairs = (
            _find_pairs_from_scan(movws, movts, offset, limit=max_hits)
            if offset != absolute else []
        )
        results.append({
            "class": point["name"],
            "address_point_offset": f"0x{offset:x}",
            "address_point_absolute": f"0x{absolute:08x}",
            "rtti_cell": point.get("rtti_cell"),
            "raw_absolute_pointer_hits": {
                "count_returned": len(abs_hits),
                "offsets": [f"0x{x:x}" for x in abs_hits],
                "possibly_truncated_at_limit": len(abs_hits) == max_hits,
                "word_aligned_offsets": [f"0x{x:x}" for x in abs_hits if x % 4 == 0],
            },
            "raw_offset_value_hits": {
                "count_returned": len(off_hits),
                "offsets": [f"0x{x:x}" for x in off_hits],
                "possibly_truncated_at_limit": len(off_hits) == max_hits,
            },
            "movw_movt_absolute_candidates": [
                {
                    **pair,
                    "movw_offset": f"0x{pair['movw_offset']:x}",
                    "movt_offset": f"0x{pair['movt_offset']:x}",
                }
                for pair in absolute_pairs
            ],
            "movw_movt_offset_candidates": [
                {
                    **pair,
                    "movw_offset": f"0x{pair['movw_offset']:x}",
                    "movt_offset": f"0x{pair['movt_offset']:x}",
                }
                for pair in offset_pairs
            ],
        })
    return {
        "label": "A7" if label == "a7" else "A7 II",
        "linked_base": f"0x{link_base:08x}",
        "address_point_count": len(points),
        "raw_movw_candidate_count": len(movws),
        "raw_movt_candidate_count": len(movts),
        "address_points": results,
    }


def _tool_sha256() -> str:
    return _sha256_file(Path(__file__))


def analyze(
    a7_path: Path,
    a7ii_path: Path,
    xref_path: Path,
    output_prefix: Path,
    max_hits: int = 100,
) -> dict[str, Any]:
    a7_blob, a7_input = _load_verified("a7", a7_path)
    a7ii_blob, a7ii_input = _load_verified("a7ii", a7ii_path)
    xref = json.loads(xref_path.read_text(encoding="utf-8-sig"))
    for label, image in (("a7", a7_input), ("a7ii", a7ii_input)):
        section = xref[label]
        if section.get("avcam_size") != image["size"]:
            raise ValueError(f"{label} vtable-xref report size does not match verified image")
        if str(section.get("sha256", "")).lower() != image["sha256"]:
            raise ValueError(f"{label} vtable-xref report hash does not match verified image")

    result = {
        "schema_version": 1,
        "analysis": "A7/A7 II PhaseAF vtable address-point initialization probe",
        "tool": {
            "name": Path(__file__).name,
            "version": TOOL_VERSION,
            "sha256": _tool_sha256(),
            "scan_mode": "raw Thumb-2 MOVW/MOVT opcode candidate scan plus exact raw pointer search",
        },
        "inputs": [a7_input, a7ii_input],
        "xref_catalogue": {
            "path": xref_path.name,
            "hashes_match_both_images": True,
        },
        "limits": {
            "raw_pointer_search": "Exact 32-bit absolute address and file-offset values, searched bytewise.",
            "movw_movt_search": (
                "Halfword-aligned raw Thumb-2 encodings; same destination register; "
                "MOVW/MOVT pair within 0x40 bytes in either order."
            ),
            "not_proven": [
                "Executable code/data boundaries",
                "That any candidate pair is executed",
                "That a reference initializes a live C++ object",
                "Constructor/factory reachability or runtime activation",
            ],
            "not_scanned": [
                "Other address-construction idioms such as ADR/add chains or runtime relocation",
                "Register values assembled from more than one non-MOVW/MOVT instruction",
            ],
        },
        "a7": _probe_model("a7", a7_blob, xref["a7"], max_hits),
        "a7ii": _probe_model("a7ii", a7ii_blob, xref["a7ii"], max_hits),
    }

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    json_path = output_prefix.with_suffix(".json")
    md_path = output_prefix.with_suffix(".md")
    result["outputs"] = {"json": str(json_path), "markdown": str(md_path)}
    json_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# A7 / A7 II PhaseAF vtable address-point initialization probe",
        "",
        "**Scope:** Read-only candidate scan. This is not a verified executable map or a reachability proof.",
        "",
        "## Input verification",
        "",
    ]
    for item in result["inputs"]:
        lines.append(
            f"- **{item['label']}:** {item['size']:,} bytes; "
            f"SHA-256 {item['sha256']} (verified)."
        )
    lines += ["", f"Tool: {Path(__file__).name} v{TOOL_VERSION}; SHA-256 {result['tool']['sha256']}.", ""]
    for model_key in ("a7", "a7ii"):
        model = result[model_key]
        lines += [f"## {model['label']}", ""]
        lines.append(f"- Linked base: {model['linked_base']}; address points scanned: {model['address_point_count']}.")
        lines.append(f"- Raw Thumb opcode candidates: MOVW={model['raw_movw_candidate_count']}, MOVT={model['raw_movt_candidate_count']}.")
        lines.append("")
        lines.append("| Class | AP absolute | Raw absolute hits | Raw offset hits | MOVW/MOVT absolute | MOVW/MOVT offset |")
        lines.append("|---|---:|---:|---:|---:|---:|")
        for point in model["address_points"]:
            lines.append(
                f"| {point['class']} | {point['address_point_absolute']} | "
                f"{point['raw_absolute_pointer_hits']['count_returned']} | "
                f"{point['raw_offset_value_hits']['count_returned']} | "
                f"{len(point['movw_movt_absolute_candidates'])} | "
                f"{len(point['movw_movt_offset_candidates'])} |"
            )
        lines.append("")
        for point in model["address_points"]:
            has_candidates = (
                point["raw_absolute_pointer_hits"]["count_returned"]
                or point["raw_offset_value_hits"]["count_returned"]
                or point["movw_movt_absolute_candidates"]
                or point["movw_movt_offset_candidates"]
            )
            if not has_candidates:
                continue
            lines += [f"### Candidate details: {point['class']}", ""]
            lines.append(f"- Address point: {point['address_point_absolute']} (file offset {point['address_point_offset']}).")
            lines.append(f"- Absolute pointer occurrences: {', '.join(point['raw_absolute_pointer_hits']['offsets']) or 'none'}.")
            lines.append(f"- File-offset value occurrences: {', '.join(point['raw_offset_value_hits']['offsets']) or 'none'}.")
            for title, key in (
                ("MOVW/MOVT absolute candidates", "movw_movt_absolute_candidates"),
                ("MOVW/MOVT offset candidates", "movw_movt_offset_candidates"),
            ):
                lines.append(f"- {title}:")
                if point[key]:
                    for pair in point[key]:
                        lines.append(
                            f"  - {pair['order']} {pair['destination_register']} at "
                            f"{pair['movw_offset']} / {pair['movt_offset']}."
                        )
                else:
                    lines.append("  - None.")
            lines.append("")
    lines += [
        "## Interpretation boundary",
        "",
        "- Exact pointer hits and MOVW/MOVT pairs are leads, not proof of executable references.",
        "- A candidate becomes materially stronger only after its location is shown to be executable code and its control/data flow demonstrates that the resulting address is used as an object vptr.",
        "- A negative result does not prove that the class is unused: constructors may use other address-construction idioms, relocation tables, or code outside the examined pattern.",
        "- Do not infer EyeFocus activation or an autofocus performance gain from a candidate reference.",
        "",
    ]
    md_path.write_text("\n".join(lines), encoding="utf-8")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a7", type=Path, required=True)
    parser.add_argument("--a7ii", type=Path, required=True)
    parser.add_argument("--xref-catalog", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--max-hits", type=int, default=100)
    args = parser.parse_args()
    if args.max_hits < 1 or args.max_hits > 1000:
        parser.error("--max-hits must be between 1 and 1000")
    try:
        result = analyze(args.a7, args.a7ii, args.xref_catalog, args.output_prefix, args.max_hits)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print("PhaseAF vtable address-point probe complete.")
    print(f"A7 points: {result['a7']['address_point_count']}")
    print(f"A7 II points: {result['a7ii']['address_point_count']}")
    print(f"JSON: {result['outputs']['json']}")
    print(f"Markdown: {result['outputs']['markdown']}")
    print("All firmware inputs were opened read-only.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
