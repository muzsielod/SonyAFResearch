#!/usr/bin/env python3
"""Resolve one Thumb TBB dispatch in Sony A7 II av-cam.bin (read-only).

This tool verifies the known AV-CAM image hash, validates the TBB instruction,
extracts the bounded byte table, computes Thumb branch destinations, and emits
short disassembly previews for each destination. It never modifies firmware.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

EXPECTED_SIZE = 12_127_544
EXPECTED_SHA256 = "412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac261a4"
DEFAULT_TBB_OFFSET = 0x618EBA
DEFAULT_ENTRY_COUNT = 7
DEFAULT_CONTEXT_START = 0x618EA6
DEFAULT_CONTEXT_END = 0x618EE4


def parse_int(value: str) -> int:
    return int(value, 0)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def disassemble_preview(md, blob: bytes, start: int, max_insns: int):
    out = []
    if start < 0 or start >= len(blob):
        return out
    for ins in md.disasm(blob[start:min(len(blob), start + 0x60)], start):
        out.append({
            "address": f"0x{ins.address:x}",
            "size": ins.size,
            "mnemonic": ins.mnemonic,
            "op_str": ins.op_str,
        })
        m = ins.mnemonic.lower()
        op = ins.op_str.lower().replace(" ", "")
        if m in {"tbb", "tbh"}:
            break
        if m in {"bx", "bxj"} and op in {"lr", "r14"}:
            break
        if m.startswith("pop") and "pc" in op:
            break
        # A plain unconditional branch terminates this case's linear block.
        if m in {"b", "b.w"}:
            break
        if len(out) >= max_insns:
            break
    return out


def render_markdown(report: dict) -> str:
    lines = [
        "# A7 II PhaseAF TBB dispatch resolution",
        "",
        "Static, read-only analysis of `av-cam.bin`. No firmware changes are made.",
        "",
        "## Image verification",
        f"- File: `{report['input_file']}`",
        f"- Size: `{report['image_size']:,}` bytes",
        f"- SHA-256: `{report['sha256']}`",
        f"- Expected SHA-256: `{report['expected_sha256']}`",
        "- Hash verification: **passed**",
        "",
        "## TBB instruction and table",
        f"- TBB instruction offset: `{report['tbb_offset']}`",
        f"- Instruction: `{report['tbb_instruction']}`",
        f"- Thumb PC/table base: `{report['table_base']}` (instruction offset + 4)",
        f"- Number of entries: {report['entry_count']}",
        f"- Table bytes: `{report['table_bytes_hex']}`",
        "",
        "The preceding compare is `CMP r3, #6` followed by unsigned `BHI` to the fallback block. "
        "Therefore the table is indexed only for `r3 = 0..6`; this is the static upper bound "
        "for the seven entries extracted here.",
        "",
        "| Index | Table byte | Halfword displacement | Target offset |",
        "|---:|---:|---:|---:|",
    ]
    for e in report["entries"]:
        lines.append(
            f"| {e['index']} | `0x{e['table_byte']:02x}` | `0x{e['table_byte'] * 2:x}` | `{e['target_offset']}` |"
        )
    lines += ["", "## Per-case disassembly", ""]
    for e in report["entries"]:
        lines.append(f"### Index {e['index']} → `{e['target_offset']}`")
        lines.append("")
        if not e["disassembly"]:
            lines.append("No instruction could be decoded at this target.")
        else:
            lines.append("```asm")
            for ins in e["disassembly"]:
                lines.append(
                    f"{ins['address']}: {ins['mnemonic']:<8} {ins['op_str']}"
                )
            lines.append("```")
        lines.append("")
    lines += [
        "## Interpretation limits",
        "- These are branch destinations in the AV-CAM file's linked-offset coordinate system.",
        "- The table index bound is derived from the observed `CMP #6` / unsigned `BHI` sequence; "
        "the index's runtime value still depends on the state object's field at offset `+4`.",
        "- The case previews are bounded linear disassemblies. They do not prove which case executes "
        "at runtime or the semantic meaning of each state value.",
        "- Runtime reachability and state-object construction remain separate questions.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    ap = argpars.ArgumentParser(description=__doc__)
    ap.add_argument("--avcam", required=True, help="Path to A7 II av-cam.bin")
    ap.add_argument("--tbb-offset", type=parse_int, default=DEFAULT_TBB_OFFSET)
    ap.add_argument("--entry-count", type=int, default=DEFAULT_ENTRY_COUNT)
    ap.add_argument("--context-start", type=parse_int, default=DEFAULT_CONTEXT_START)
    ap.add_argument("--context-end", type=parse_int, default=DEFAULT_CONTEXT_END)
    ap.add_argument("--output-prefix", required=True, help="Output path prefix, without extension")
    args = ap.parse_args()

    avcam = Path(args.avcam)
    if not avcam.is_file():
        raise SystemExit(f"ERROR: AV-CAM file not found: {avcam}")
    if args.entry_count < 1 or args.entry_count > 32:
        raise SystemExit("ERROR: entry-count must be between 1 and 32")

    size = avcam.stat().st_size
    if size != EXPECTED_SIZE:
        raise SystemExit(
            f"ERROR: unexpected AV-CAM size {size:,}; expected {EXPECTED_SIZE:,}. "
            "Refusing to analyze a different image."
        )
    digest = sha256_file(avcam)
    if digest.lower() != EXPECTED_SHA256:
        raise SystemExit(
            f"ERROR: AV-CAM SHA-256 mismatch: {digest}; expected {EXPECTED_SHA256}. "
            "Refusing to analyze a different image."
        )

    try:
        from capstone import Cs, CS_ARCH_ARM, CS_MODE_THUMB
    except Exception as exc:
        raise SystemExit(f"ERROR: Capstone is required in the project venv: {exc}")

    blob = avcam.read_bytes()
    md = Cs(CS_ARCH_ARM, CS_MODE_THUMB)
    md.detail = True

    tbb = list(md.disasm(blob[args.tbb_offset:args.tbb_offset + 4], args.tbb_offset))
    if not tbb or tbb[0].address != args.tbb_offset or tbb[0].size != 4 or tbb[0].mnemonic.lower() != "tbb":
        decoded = "; ".join(f"{i.mnemonic} {i.op_str}" for i in tbb) or "<no decode>"
        raise SystemExit(
            f"ERROR: expected a 4-byte TBB instruction at 0x{args.tbb_offset:x}; decoded: {decoded}"
        )
    if "pc" not in tbb[0].op_str.lower() or "r3" not in tbb[0].op_str.lower():
        raise SystemExit(
            f"ERROR: TBB operands differ from expected [pc, r3]: {tbb[0].op_str}"
        )

    # For Thumb TBB with Rn=PC, the branch-table base is the address of the
    # TBB instruction plus four bytes. Entries are unsigned bytes; target is
    # base + (2 * entry), in the linked-image offset coordinate system.

    table_base = args.tbb_offset + 4
    table_end = table_base + args.entry_count
    if table_base < 0 or table_end > len(blob):
        raise SystemExit("ERROR: branch table extends beyond the AV-CAM image")
    raw = blob[table_base:table_end]

    entries = []
    for idx, value in enumerate(raw):
        target = table_base + (2 * value)
        if target < 0 or target >= len(blob):
            raise SystemExit(
                f"ERROR: entry {idx} resolves outside image: 0x{target:x}"
            )
        entries.append({
            "index": idx,
            "table_byte": value,
            "halfword_displacement": value * 2,
            "target_offset": f"0x{target:x}",
            "disassembly": disassemble_preview(md, blob, target, 16),
        })

    report = {
        "analysis": "Thumb TBB dispatch table extraction and bounded destination disassembly",
        "input_file": str(avcam),
        "image_size": size,
        "sha256": digest,
        "expected_sha256": EXPECTED_SHA256,
        "hash_verified": True,
        "tbb_offset": f"0x{args.tbb_offset:x}",
        "tbb_instruction": f"{tbb[0].mnemonic} {tbb[0].op_str}",
        "table_base": f"0x{table_base:x}",
        "entry_count": args.entry_count,
        "table_bytes_hex": " ".join(f"{x:02x}" for x in raw),
        "index_bound_basis": "preceding CMP r3,#6 / unsigned BHI fallback in the published seeded disassembly",
        "entries": entries,
        "interpretation_limits": [
            "Static linked-offset calculation only; runtime case execution is not established.",
            "Case previews are bounded linear disassemblies and are not full CFG recovery.",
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
    for e in entries:
        print(f"[{e['index']}] 0x{e['table_byte']:02x} -> {e['target_offset']}")
        for ins in e["disassembly"]:
            print(f"    {ins['address']}: {ins['mnemonic']:<8} {ins['op_str']}")
    print(f"\nWrote: {md_path")
    print(f"Wrote: {json_path}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        raise SystemExit("Interrupted.")
