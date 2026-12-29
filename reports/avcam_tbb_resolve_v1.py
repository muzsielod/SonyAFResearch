#!/usr/bin/env python3
"""Resolve the A7 II PhaseAF Thumb TBB at 0x618EBA (read-only)."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

EXPECTED_SIZE = 12_127_544
EXPECTED_SHA256 = "412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4"
DEFAULT_TBB_OFFSET = 0x618EBA
DEFAULT_ENTRY_COUNT = 7


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def disassemble_preview(md, blob: bytes, start: int, limit: int = 18) -> list[dict]:
    rows = []
    end = min(len(blob), start + 0x60)
    for ins in md.disasm(blob[start:end], start):
        rows.append({
            "address": f"0x{ins.address:x}",
            "size": ins.size,
            "mnemonic": ins.mnemonic,
            "op_str": ins.op_str,
        })
        m = ins.mnemonic.lower()
        operands = ins.op_str.lower().replace(" ", "")
        if m in {"tbb", "tbh"}:
            break
        if m in {"bx", "bxj"} and operands in {"lr", "r14"}:
            break
        if m.startswith("pop") and "pc" in operands:
            break
        if m in {"b", "b.w"}:
            break
        if len(rows) >= limit:
            break
    return rows


def render_markdown(report: dict) -> str:
    lines = [
        "# A7 II PhaseAF TBB dispatch resolution",
        "",
        "Static, read-only analysis of the AV-CAM image. No firmware changes are made.",
        "",
        "## Image verification",
        f"- File: `{report['input_file']}`",
        f"- Size: `{report['image_size']:,}` bytes",
        f"- SHA-256: `{report['sha256']}`",
        f"- Expected SHA-256: `{report['expected_sha256']}`",
        "- Verification: **passed**",
        "",
        "## TBB and table",
        f"- Instruction: `{report['tbb_instruction']}` at `{report['tbb_offset']}`",
        f"- Table base: `{report['table_base']}` (Thumb PC = instruction address + 4)",
        f"- Table bytes: `{report['table_bytes_hex']}`",
        f"- Entry count: {report['entry_count']}",
        f"- Index bound evidence: `{report['bounds_instructions']}`",
        "",
        "For TBB, each unsigned table byte is doubled and added to the table base.",
        "The preceding `SUBS r3,#1; CMP r3,#6; BHI fallback` bounds the index to 0..6.",
        "",
        "| Index | Byte | Displacement (byte × 2) | Target offset |",
        "|---:|---:|---:|---:|",
    ]
    for entry in report["entries"]:
        lines.append(
            f"| {entry['index']} | `0x{entry['table_byte']:02x}` | "
            f"`0x{entry['displacement']:x}` | `{entry['target_offset']}` |"
        )
    lines += ["", "## Destination previews", ""]
    for entry in report["entries"]:
        lines += [f"### Index {entry['index']} → `{entry['target_offset']}`", ""]
        if entry["disassembly"]:
            lines.append("```asm")
            for ins in entry["disassembly"]:
                lines.append(
                    f"{ins['address']}: {ins['mnemonic']:<8} {ins['op_str']}"
                )
            lines.append("```")
        else:
            lines.append("No instruction decoded at this offset.")
        lines.append("")
    lines += [
        "## Interpretation limits",
        "- Targets are file offsets in the AV-CAM linked-image coordinate system.",
        "- These are bounded linear previews, not full control-flow graphs.",
        "- The table does not by itself establish which case executes at runtime or the semantic meaning of each state value.",
        "- Runtime reachability and state-object construction remain separate questions.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--avcam", required=True, help="Path to A7 II av-cam.bin")
    parser.add_argument("--tbb-offset", type=lambda x: int(x, 0), default=DEFAULT_TBB_OFFSET)
    parser.add_argument("--entry-count", type=int, default=DEFAULT_ENTRY_COUNT)
    parser.add_argument("--output-prefix", required=True, help="Output path prefix, without extension")
    args = parser.parse_args()

    avcam = Path(args.avcam)
    if not avcam.is_file():
        raise SystemExit(f"ERROR: AV-CAM image not found: {avcam}")
    if args.entry_count != DEFAULT_ENTRY_COUNT:
        raise SystemExit(f"ERROR: expected exactly {DEFAULT_ENTRY_COUNT} entries for the verified index range")
    size = avcam.stat().st_size
    if size != EXPECTED_SIZE:
        raise SystemExit(f"ERROR: AV-CAM size mismatch: {size}; expected {EXPECTED_SIZE}")
    digest = sha256_file(avcam)
    if digest.lower() != EXPECTED_SHA256:
        raise SystemExit(f"ERROR: AV-CAM SHA-256 mismatch: {digest}; refusing to analyze")

    try:
        from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB
    except Exception as exc:
        raise SystemExit(f"ERROR: Capstone is required in the project venv: {exc}")

    blob = avcam.read_bytes()
    md = Cs(CS_ARCH_ARM, CS_MODE_THUMB)
    md.detail = False

    offset = args.tbb_offset
    if offset < 0 or offset + 4 > len(blob):
        raise SystemExit("ERROR: TBB offset is outside the AV-CAM image")
    tbb_insns = list(md.disasm(blob[offset:offset + 4], offset))
    if (not tbb_insns or tbb_insns[0].address != offset or tbb_insns[0].size != 4
            or tbb_insns[0].mnemonic.lower() != "tbb"
            or "pc" not in tbb_insns[0].op_str.lower()
            or "r3" not in tbb_insns[0].op_str.lower()):
        decoded = "; ".join(f"{i.mnemonic} {i.op_str}" for i in tbb_insns) or "<no decode>"
        raise SystemExit(f"ERROR: expected TBB [pc, r3] at 0x{offset:x}; decoded: {decoded}")

    # Confirm the index guard seen in the independently published seeded disassembly.
    guard_start = 0x618EB4
    guard_expected = [
        (0x618EB4, "subs", "r3, #1"),
        (0x618EB6, "cmp", "r3, #6"),
        (0x618EB8, "bhi", "#0x618eda"),
    ]
    guard = list(md.disasm(blob[guard_start:offset], guard_start))
    observed = [(i.address, i.mnemonic.lower(), i.op_str.lower()) for i in guard]
    for addr, mnemonic, operands in guard_expected:
        match = next((x for x in observed if x[0] == addr), None)
        if match is None or match[1] != mnemonic or match[2] != operands:
            raise SystemExit(
                f"ERROR: expected index guard {mnemonic} {operands} at 0x{addr:x}; found {match}"
            )

    # ARM TBB with Rn=PC uses the current instruction address + 4 as table base.
    table_base = offset + 4
    table_end = table_base + args.entry_count
    if table_end > len(blob):
        raise SystemExit("ERROR: branch table extends beyond the AV-CAM image")
    table_bytes = blob[table_base:table_end]

    entries = []
    for index, value in enumerate(table_bytes):
        target = table_base + (2 * value)
        if target >= len(blob):
            raise SystemExit(f"ERROR: entry {index} target 0x{target:x} is outside the image")
        entries.append({
            "index": index,
            "table_byte": value,
            "displacement": 2 * value,
            "target_offset": f"0x{target:x}",
            "disassembly": disassemble_preview(md, blob, target),
        })

    report = {
        "analysis": "Thumb TBB table extraction and bounded destination disassembly",
        "input_file": str(avcam),
        "image_size": size,
        "sha256": digest,
        "expected_sha256": EXPECTED_SHA256,
        "hash_verified": True,
        "tbb_offset": f"0x{offset:x}",
        "tbb_instruction": f"{tbb_insns[0].mnemonic} {tbb_insns[0].op_str}",
        "table_base": f"0x{table_base:x}",
        "table_bytes_hex": " ".join(f"{value:02x}" for value in table_bytes),
        "entry_count": args.entry_count,
        "bounds_instructions": [
            {"address": f"0x{a:x}", "mnemonic": m, "op_str": o}
            for a, m, o in guard_expected
        ],
        "entries": entries,
        "interpretation_limits": [
            "Static linked-offset calculation only; runtime case execution is not established.",
            "Destination previews are bounded linear disassemblies, not full CFG recovery.",
            "State-object construction and runtime reachability remain unresolved.",
        ],
    }

    prefix = Path(args.output_prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    json_path = prefix.with_suffix(".json")
    md_path = prefix.with_suffix(".md")
    json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    md_path.write_text(render_markdown(report), encoding="utf-8")

    print(f"TBB: {report['tbb_instruction']} at {report['tbb_offset']}")
    print(f"Table base: {report['table_base']}")
    print(f"Table bytes: {report['table_bytes_hex']}")
    for entry in entries:
        print(f"[{entry['index']}] 0x{entry['table_byte']:02x} -> {entry['target_offset']}")
        for ins in entry["disassembly"]:
            print(f"    {ins['address']}: {ins['mnemonic']:<8} {ins['op_str']}")
    print(f"\nWrote: {md_path}")
    print(f"Wrote: {json_path}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        raise SystemExit("Interrupted.")
