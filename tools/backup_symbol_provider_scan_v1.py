#!/usr/bin/env python3
"""Read-only search for ELF providers/references of Backup_read and Backup_write."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from elftools.common.exceptions import ELFError
from elftools.elf.dynamic import DynamicSection
from elftools.elf.elffile import ELFFile
from elftools.elf.sections import SymbolTableSection

TARGETS = {"Backup_read", "Backup_write"}
ELF_MAGIC = b"\x7fELF"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def is_elf_header(prefix: bytes) -> bool:
    return prefix.startswith(ELF_MAGIC)


def symbol_is_defined(section_index) -> bool:
    return section_index != "SHN_UNDEF" and section_index != 0


def section_name(elf: ELFFile, index):
    if isinstance(index, int) and 0 <= index < elf.num_sections():
        return elf.get_section(index).name
    return str(index)


def scan_file(path: Path, root: Path):
    try:
        with path.open("rb") as stream:
            prefix = stream.read(4)
            if not is_elf_header(prefix):
                return None
            stream.seek(0)
            elf = ELFFile(stream)
            needed = []
            for section in elf.iter_sections():
                if isinstance(section, DynamicSection):
                    for tag in section.iter_tags():
                        if tag.entry.d_tag == "DT_NEEDED":
                            needed.append(tag.needed)

            matches = []
            for table in elf.iter_sections():
                if not isinstance(table, SymbolTableSection):
                    continue
                for symbol in table.iter_symbols():
                    if symbol.name not in TARGETS:
                        continue
                    shndx = symbol["st_shndx"]
                    matches.append({
                        "name": symbol.name,
                        "table": table.name,
                        "defined": symbol_is_defined(shndx),
                        "section_index": str(shndx),
                        "section": section_name(elf, shndx),
                        "value": "0x%x" % int(symbol["st_value"]),
                        "size": int(symbol["st_size"]),
                        "binding": symbol["st_info"]["bind"],
                        "type": symbol["st_info"]["type"],
                        "visibility": symbol["st_other"]["visibility"],
                    })

            if not matches:
                return {"is_elf": True, "matches": []}

            return {
                "is_elf": True,
                "path": str(path.relative_to(root)),
                "size": path.stat().st_size,
                "sha256": sha256_file(path),
                "elf_class": int(elf.elfclass),
                "machine": str(elf["e_machine"]),
                "elf_type": str(elf["e_type"]),
                "needed_libraries": sorted(set(needed)),
                "matches": matches,
            }
    except (OSError, ValueError, KeyError, TypeError, IndexError, ELFError):
        return {"is_elf": False, "path": str(path.relative_to(root))}


def scan_root(root: Path, model: str):
    if not root.is_dir():
        raise ValueError("%s firmware dev root does not exist: %s" % (model, root))
    hits = []
    elf_count = 0
    parse_errors = 0
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        result = scan_file(path, root)
        if result is None:
            continue
        if result.get("is_elf") is False:
            parse_errors += 1
            continue
        elf_count += 1
        if result.get("matches"):
            hits.append(result)
    hits.sort(key=lambda row: row["path"].lower())
    return {
        "label": model,
        "elf_files_scanned": elf_count,
        "parse_errors": parse_errors,
        "matching_files": len(hits),
        "hits": hits,
    }


def make_markdown(report):
    lines = [
        "# A7 / A7 II Backup_read provider scan",
        "",
        "Read-only scan of ELF symbol tables under both extracted firmware dev roots.",
        "No firmware files are changed or copied into this repository; only symbol metadata, paths, and hashes are reported.",
        "",
        "Tool SHA-256: %s." % report["tool"]["sha256"],
        "",
    ]
    for key in ("a7", "a7ii"):
        model = report[key]
        lines += [
            "## %s" % model["label"],
            "",
            "- ELF files scanned: %d." % model["elf_files_scanned"],
            "- Parse errors: %d." % model["parse_errors"],
            "- Files with matching symbols: %d." % model["matching_files"],
            "",
        ]
        for hit in model["hits"]:
            lines += [
                "### %s" % hit["path"],
                "",
                "- Size: %d bytes; SHA-256: %s." % (hit["size"], hit["sha256"]),
                "- ELF: class=%d, machine=%s, type=%s." % (
                    hit["elf_class"], hit["machine"], hit["elf_type"]
                ),
                "- Needed libraries: %s." % (
                    ", ".join(hit["needed_libraries"]) or "(none recorded)"
                ),
            ]
            for symbol in hit["matches"]:
                lines.append(
                    "- %s: table=%s; defined=%s; section=%s; value=%s; size=%d; binding=%s; type=%s; visibility=%s." % (
                        symbol["name"], symbol["table"], symbol["defined"],
                        symbol["section"], symbol["value"], symbol["size"],
                        symbol["binding"], symbol["type"], symbol["visibility"]
                    )
                )
            lines.append("")
    lines += [
        "## Interpretation limits",
        "",
        "- An undefined dynamic symbol identifies an import, not its provider.",
        "- A defined matching symbol is a candidate provider; runtime loader scope and symbol interposition still need consideration.",
        "- Stripped binaries without the relevant symbol name cannot be identified by this symbol-table scan alone.",
        "- Paths, hashes, symbol metadata, and dependency names are inventory evidence, not proof that a particular provider was selected at runtime.",
        "",
    ]
    return "\n".join(line.rstrip() for line in lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a7-dev-root", type=Path, required=True)
    parser.add_argument("--a7ii-dev-root", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    args = parser.parse_args()
    try:
        report = {
            "schema_version": 1,
            "analysis": "read-only ELF symbol scan for Backup_read / Backup_write",
            "tool": {
                "name": Path(__file__).name,
                "version": "1.0.0",
                "sha256": sha256_file(Path(__file__)),
            },
            "a7": scan_root(args.a7_dev_root, "A7"),
            "a7ii": scan_root(args.a7ii_dev_root, "A7 II"),
        }
        prefix = args.output_prefix.expanduser().resolve()
        prefix.parent.mkdir(parents=True, exist_ok=True)
        json_path = prefix.with_suffix(".json")
        markdown_path = prefix.with_suffix(".md")
        json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        markdown_path.write_text(make_markdown(report), encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print("ERROR: %s" % error)
        return 2

    print("Backup_read / Backup_write ELF provider scan complete.")
    print("Tool SHA256=%s" % report["tool"]["sha256"])
    for key in ("a7", "a7ii"):
        item = report[key]
        print("%s: ELF files=%d; parse errors=%d; matching files=%d" % (
            item["label"], item["elf_files_scanned"], item["parse_errors"],
            item["matching_files"]
        ))
        for hit in item["hits"]:
            print("  %s (%s)" % (hit["path"], hit["sha256"]))
            for symbol in hit["matches"]:
                print("    %s defined=%s table=%s section=%s value=%s size=%d" % (
                    symbol["name"], symbol["defined"], symbol["table"],
                    symbol["section"], symbol["value"], symbol["size"]
                ))
    print("JSON: %s" % json_path)
    print("Markdown: %s" % markdown_path)
    print("Only symbol metadata and hashes are reported.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
