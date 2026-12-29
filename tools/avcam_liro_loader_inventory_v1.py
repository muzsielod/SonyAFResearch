#!/usr/bin/env python3
"""Read-only inventory of the A7/A7 II LIRO loader and module metadata.

This examines im.elf and liro.ko from the local extracted firmware trees.
It does not load, execute, extract, or modify firmware binaries.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import sys
from collections import Counter
from pathlib import Path
from typing import Any

TOOL_VERSION = "1.0.0"

EXPECTED = {
    "a7": {
        "label": "A7",
        "im.elf": {"relative": "nflasha15_unpacked_unpacked/bin/im.elf", "size": 23_108, "elf_type": 2},
        "liro.ko": {"relative": "nflasha15_unpacked_unpacked/kmod/liro.ko", "size": 65_160, "elf_type": 1},
    },
    "a7ii": {
        "label": "A7 II",
        "im.elf": {"relative": "nflasha15_unpacked_unpacked/bin/im.elf", "size": 23_168, "elf_type": 2},
        "liro.ko": {"relative": "nflasha15_unpacked_unpacked/kmod/liro.ko", "size": 64_632, "elf_type": 1},
    },
}

ELF_HEADER = struct.Struct("<16sHHIIIIIHHHHHH")
ELF32_SECTION = struct.Struct("<IIIIIIIIII")
ELF32_SYMBOL = struct.Struct("<IIIBBH")
ELF32_REL = struct.Struct("<II")
ELF32_RELA = struct.Struct("<IIi")

INTERESTING = re.compile(
    r"liro|av.?cam|bkid|ram_addr|firmware|/proc|module|"
    r"__param_(?:adr|load)|\badr\b|\bload\b|address|reloc|memcpy|memmove|copy|"
    r"liro_addr|imcore|start",
    re.IGNORECASE,
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def c_string(table: bytes, offset: int) -> str:
    if offset < 0 or offset >= len(table):
        return ""
    end = table.find(b"\0", offset)
    if end < 0:
        end = len(table)
    return table[offset:end].decode("utf-8", errors="replace")


def printable_strings(data: bytes, minimum: int = 4) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    start: int | None = None
    for i, value in enumerate(data):
        if 0x20 <= value <= 0x7E:
            if start is None:
                start = i
        else:
            if start is not None and i - start >= minimum:
                value_text = data[start:i].decode("ascii", errors="replace")
                if INTERESTING.search(value_text):
                    rows.append({"offset": f"0x{start:x}", "text": value_text})
            start = None
    if start is not None and len(data) - start >= minimum:
        value_text = data[start:].decode("ascii", errors="replace")
        if INTERESTING.search(value_text):
            rows.append({"offset": f"0x{start:x}", "text": value_text})
    return rows


def parse_elf(data: bytes) -> dict[str, Any]:
    if len(data) < ELF_HEADER.size or data[:4] != b"\x7fELF":
        raise ValueError("not a complete ELF file")
    ident, e_type, machine, version, entry, phoff, shoff, flags, ehsize, phentsize, phnum, shentsize, shnum, shstrndx = ELF_HEADER.unpack_from(data, 0)
    if ident[4] != 1:
        raise ValueError(f"expected ELF32 (EI_CLASS=1), got {ident[4]}")
    if ident[5] != 1:
        raise ValueError(f"expected little-endian ELF (EI_DATA=1), got {ident[5]}")
    if machine != 40:
        raise ValueError(f"expected ARM ELF (e_machine=40), got {machine}")
    if shnum and shentsize < ELF32_SECTION.size:
        raise ValueError(f"invalid ELF32 section-header size: {shentsize}")
    if shoff + shnum * shentsize > len(data):
        raise ValueError("section-header table extends beyond file")

    raw_sections: list[dict[str, int]] = []
    for index in range(shnum):
        off = shoff + index * shentsize
        fields = ELF32_SECTION.unpack_from(data, off)
        raw_sections.append({
            "index": index,
            "name_offset": fields[0],
            "type": fields[1],
            "flags": fields[2],
            "address": fields[3],
            "file_offset": fields[4],
            "size": fields[5],
            "link": fields[6],
            "info": fields[7],
            "alignment": fields[8],
            "entry_size": fields[9],
        })

    if shnum and shstrndx >= len(raw_sections):
        raise ValueError("section-name string-table index is out of range")
    shstr = b""
    if shnum:
        ss = raw_sections[shstrndx]
        begin, end = ss["file_offset"], ss["file_offset"] + ss["size"]
        if end > len(data):
            raise ValueError("section-name string table extends beyond file")
        shstr = data[begin:end]

    sections = []
    for section in raw_sections:
        section["name"] = c_string(shstr, section["name_offset"])
        begin, end = section["file_offset"], section["file_offset"] + section["size"]
        if section["type"] != 8 and end > len(data):
            raise ValueError(f"section {section['name']} extends beyond file")
        sections.append(section)

    section_by_index = {s["index"]: s for s in sections}
    symbol_tables: dict[int, list[dict[str, Any]]] = {}
    symbol_summary = []
    for section in sections:
        if section["type"] not in (2, 11):
            continue
        if section["link"] not in section_by_index:
            continue
        strsec = section_by_index[section["link"]]
        strings = data[strsec["file_offset"]:strsec["file_offset"] + strsec["size"]]
        entsize = section["entry_size"] or ELF32_SYMBOL.size
        if entsize < ELF32_SYMBOL.size or section["size"] % entsize:
            continue
        begin = section["file_offset"]
        entries = []
        count = section["size"] // entsize
        for sym_index in range(count):
            values = ELF32_SYMBOL.unpack_from(data, begin + sym_index * entsize)
            name_off, value, size, info, other, shndx = values
            name = c_string(strings, name_off)
            entries.append({
                "index": sym_index,
                "name": name,
                "value": f"0x{value:x}",
                "size": size,
                "info": info,
                "type": info & 0x0F,
                "bind": info >> 4,
                "section_index": shndx,
            })
        symbol_tables[section["index"]] = entries
        symbol_summary.append({
            "section": section["name"],
            "count": len(entries),
            "defined": sum(1 for x in entries if x["section_index"] != 0),
        })

    relocations = []
    relocation_counts = Counter()
    relocation_type_counts = Counter()
    for section in sections:
        if section["type"] not in (4, 9):
            continue
        symbols = symbol_tables.get(section["link"], [])
        entry_struct = ELF32_RELA if section["type"] == 4 else ELF32_REL
        entsize = section["entry_size"] or entry_struct.size
        if entsize < entry_struct.size or section["size"] % entsize:
            continue
        begin = section["file_offset"]
        count = section["size"] // entsize
        for rel_index in range(count):
            values = entry_struct.unpack_from(data, begin + rel_index * entsize)
            r_offset, r_info = values[0], values[1]
            sym_index = r_info >> 8
            rel_type = r_info & 0xFF
            symbol = symbols[sym_index] if sym_index < len(symbols) else None
            name = symbol["name"] if symbol else ""
            relocation_counts[name or "<no-symbol>"] += 1
            relocation_type_counts[str(rel_type)] += 1
            if name and INTERESTING.search(name):
                relocations.append({
                    "relocation_section": section["name"],
                    "target_section": section_by_index.get(section["info"], {}).get("name", ""),
                    "offset": f"0x{r_offset:x}",
                    "type": rel_type,
                    "symbol": name,
                    "symbol_value": symbol["value"] if symbol else None,
                })

    interesting_symbols = []
    for entries in symbol_tables.values():
        for symbol in entries:
            if symbol["name"] and INTERESTING.search(symbol["name"]):
                interesting_symbols.append(symbol)

    return {
        "header": {
            "class": "ELF32",
            "endianness": "little",
            "type": e_type,
            "machine": machine,
            "entry": f"0x{entry:x}",
            "program_header_offset": f"0x{phoff:x}",
            "program_header_count": phnum,
            "section_header_offset": f"0x{shoff:x}",
            "section_count": shnum,
            "flags": f"0x{flags:x}",
        },
        "sections": [
            {
                "index": s["index"],
                "name": s["name"],
                "type": s["type"],
                "flags": f"0x{s['flags']:x}",
                "address": f"0x{s['address']:x}",
                "file_offset": f"0x{s['file_offset']:x}",
                "size": s["size"],
                "link": s["link"],
                "info": s["info"],
                "entry_size": s["entry_size"],
            }
            for s in sections
        ],
        "symbol_tables": symbol_summary,
        "interesting_symbols": interesting_symbols[:1000],
        "relocation_summary": {
            "total_relocations": sum(relocation_counts.values()),
            "named_symbol_counts": relocation_counts.most_common(100),
            "relocation_type_counts": relocation_type_counts.most_common(),
            "interesting_relocation_count": len(relocations),
            "interesting_relocations": relocations[:1000],
        },
        "interesting_strings": printable_strings(data),
    }


def inspect_file(dev_root: Path, model: str, filename: str) -> dict[str, Any]:
    spec = EXPECTED[model][filename]
    path = dev_root / Path(spec["relative"])
    if not path.is_file():
        raise ValueError(f"{model} {filename} not found: {path}")
    if path.stat().st_size != spec["size"]:
        raise ValueError(
            f"{model} {filename} size mismatch: {path.stat().st_size}; "
            f"expected {spec['size']}"
        )
    raw = path.read_bytes()
    parsed = parse_elf(raw)
    if parsed["header"]["type"] != spec["elf_type"]:
        raise ValueError(
            f"{model} {filename} ELF type mismatch: "
            f"{parsed['header']['type']}; expected {spec['elf_type']}"
        )
    return {
        "filename": filename,
        "relative_path": spec["relative"],
        "size": len(raw),
        "sha256": sha256(raw),
        "elf": parsed,
    }


def analyze(a7_root: Path, a7ii_root: Path, output_prefix: Path) -> dict[str, Any]:
    models = {}
    for model, root in (("a7", a7_root), ("a7ii", a7ii_root)):
        if not root.is_dir():
            raise ValueError(f"{model} dev root not found: {root}")
        models[model] = {
            "label": EXPECTED[model]["label"],
            "files": [
                inspect_file(root, model, "im.elf"),
                inspect_file(root, model, "liro.ko"),
            ],
        }
    result = {
        "schema_version": 1,
        "analysis": "A7/A7 II LIRO loader ELF and relocation inventory",
        "tool": {
            "name": Path(__file__).name,
            "version": TOOL_VERSION,
            "sha256": sha256(Path(__file__).read_bytes()),
        },
        "scope": (
            "Read-only structural inventory of im.elf and liro.ko. "
            "No code execution, relocation application, or firmware modification."
        ),
        **models,
        "interpretation_limits": [
            "ELF relocation entries are inventoried, not applied.",
            "Presence of LIRO/loader strings does not prove a specific runtime load address.",
            "Loader behaviour must be established from control flow and data flow in these exact firmware versions.",
        ],
    }
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    json_path = output_prefix.with_suffix(".json")
    md_path = output_prefix.with_suffix(".md")
    result["outputs"] = {"json": str(json_path), "markdown": str(md_path)}
    json_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# A7 / A7 II LIRO loader inventory",
        "",
        "**Scope:** Read-only ELF, symbol, string, and relocation inventory. Relocations were not applied.",
        "",
        f"Tool: {Path(__file__).name} v{TOOL_VERSION}; SHA-256 {result['tool']['sha256']}.",
        "",
    ]
    for model in ("a7", "a7ii"):
        section = result[model]
        lines += [f"## {section['label']}", ""]
        for item in section["files"]:
            elf = item["elf"]
            header = elf["header"]
            rel = elf["relocation_summary"]
            lines += [
                f"### {item['filename']} ({item['relative_path']})",
                "",
                f"- Size: {item['size']:,} bytes; SHA-256 {item['sha256']}.",
                f"- ELF type: {header['type']}; machine: {header['machine']}; entry: {header['entry']}.",
                f"- Sections: {header['section_count']}; symbol tables: "
                + ", ".join(f"{x['section']}={x['count']}" for x in elf["symbol_tables"]),
                f"- Relocations: {rel['total_relocations']}; interesting named relocations: "
                f"{rel['interesting_relocation_count']}.",
                "",
                "#### Relevant strings",
                "",
            ]
            if elf["interesting_strings"]:
                for s in elf["interesting_strings"][:100]:
                    lines.append(f"- {s['offset']} {s['text'].rstrip()}")
            else:
                lines.append("- None found.")
            lines += ["", "#### Relevant symbols", ""]
            if elf["interesting_symbols"]:
                for s in elf["interesting_symbols"][:100]:
                    lines.append(
                        f"- {s['name']} value {s['value']}, size {s['size']}, "
                        f"type {s['type']}, bind {s['bind']}, section {s['section_index']}"
                    )
            else:
                lines.append("- None found.")
            lines += ["", "#### Relevant relocations", ""]
            if rel["interesting_relocations"]:
                for x in rel["interesting_relocations"][:100]:
                    lines.append(
                        f"- {x['relocation_section']} -> {x['target_section']} "
                        f"offset {x['offset']}, type {x['type']}, symbol {x['symbol']}"
                    )
            else:
                lines.append("- None found.")
            lines.append("")
    lines += [
        "## Interpretation boundary",
        "",
        "- These reports establish file identity, ELF layout, visible symbols/strings, and relocation metadata only.",
        "- They do not prove which loader paths execute or the address at which AV-CAM is placed at runtime.",
        "- The next analysis should disassemble relevant loader functions and follow the address passed to LIRO, plus any relocation/fixup applied to AV-CAM.",
        "",
    ]
    md_path.write_text("\n".join(lines), encoding="utf-8")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a7-dev-root", type=Path, required=True)
    parser.add_argument("--a7ii-dev-root", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = analyze(args.a7_dev_root, args.a7ii_dev_root, args.output_prefix)
    except (OSError, ValueError, struct.error) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print("LIRO loader inventory complete.")
    for model in ("a7", "a7ii"):
        for item in result[model]["files"]:
            print(
                f"{result[model]['label']} {item['filename']}: "
                f"{item['size']} bytes SHA256={item['sha256']}"
            )
    print(f"JSON: {result['outputs']['json']}")
    print(f"Markdown: {result['outputs']['markdown']}")
    print("All firmware inputs were opened read-only.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
