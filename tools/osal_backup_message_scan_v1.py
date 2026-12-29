#!/usr/bin/env python3
"""Read-only inventory of OSAL message API providers and backup message-ID references."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from elftools.common.exceptions import ELFError
from elftools.elf.dynamic import DynamicSection
from elftools.elf.elffile import ELFFile
from elftools.elf.sections import SymbolTableSection

TARGET_SYMBOLS = {
    "osal_valloc_msg_wait",
    "osal_snd_sync_msg",
    "osal_free_msg",
}
MESSAGE_ID = 0x003E014D
MESSAGE_ID_BYTES = MESSAGE_ID.to_bytes(4, "little")
ELF_MAGIC = b"\x7fELF"
MAX_OCCURRENCES_PER_FILE = 64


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


def find_all(data: bytes, needle: bytes, limit: int = MAX_OCCURRENCES_PER_FILE):
    positions = []
    start = 0
    while len(positions) < limit:
        found = data.find(needle, start)
        if found < 0:
            break
        positions.append(found)
        start = found + 1
    return positions


def scan_sections_for_message_id(elf: ELFFile):
    occurrences = []
    for section in elf.iter_sections():
        if section["sh_type"] == "SHT_NOBITS":
            continue
        size = int(section["sh_size"])
        if size < len(MESSAGE_ID_BYTES):
            continue
        data = section.data()
        for offset in find_all(data, MESSAGE_ID_BYTES):
            flags = int(section["sh_flags"])
            address = int(section["sh_addr"])
            file_offset = int(section["sh_offset"]) + offset
            occurrences.append({
                "section": section.name,
                "section_offset": "0x%x" % offset,
                "file_offset": "0x%x" % file_offset,
                "virtual_address": "0x%x" % (address + offset) if address else None,
                "executable_section": bool(flags & 0x4),
                "alloc_section": bool(flags & 0x2),
            })
            if len(occurrences) >= MAX_OCCURRENCES_PER_FILE:
                return occurrences
    return occurrences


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
                    if symbol.name not in TARGET_SYMBOLS:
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

            message_refs = scan_sections_for_message_id(elf)
            if not matches and not message_refs:
                return {"is_elf": True, "matches": [], "message_refs": []}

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
                "message_id": "0x%08x" % MESSAGE_ID,
                "message_id_bytes_le": MESSAGE_ID_BYTES.hex(),
                "message_refs": message_refs,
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
        if result.get("matches") or result.get("message_refs"):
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
        "# A7 / A7 II OSAL backup-message provider/reference scan",
        "",
        "Read-only scan of ELF symbols and exact little-endian message-ID bytes.",
        "No firmware files are modified, copied, or included; only metadata, hashes, paths, and offsets are reported.",
        "",
        "Message ID: 0x%08x (little-endian bytes %s)." % (
            MESSAGE_ID, MESSAGE_ID_BYTES.hex()
        ),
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
            "- Files with matching symbols or message-ID bytes: %d." % model["matching_files"],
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
                "- DT_NEEDED: %s." % (
                    ", ".join(hit["needed_libraries"]) or "(none recorded)"
                ),
            ]
            for symbol in hit["matches"]:
                lines.append(
                    "- Symbol %s: table=%s; defined=%s; section=%s; value=%s; size=%d; binding=%s; type=%s." % (
                        symbol["name"], symbol["table"], symbol["defined"],
                        symbol["section"], symbol["value"], symbol["size"],
                        symbol["binding"], symbol["type"]
                    )
                )
            if hit["message_refs"]:
                lines.append("- Exact message-ID byte occurrences:")
                for occurrence in hit["message_refs"]:
                    lines.append(
                        "  - section %s, section offset %s, file offset %s, virtual address %s, executable=%s." % (
                            occurrence["section"], occurrence["section_offset"],
                            occurrence["file_offset"], occurrence["virtual_address"] or "n/a",
                            occurrence["executable_section"]
                        )
                    )
            lines.append("")
    lines += [
        "## Interpretation limits",
        "",
        "- Defined symbols are candidate providers; runtime loader scope and symbol interposition still need consideration.",
        "- Exact byte occurrences locate the encoded message ID but do not alone prove executable use or receiver logic.",
        "- Stripped files may contain the message ID without useful function symbols; code/data context needs a separate trace.",
        "- This scan does not identify a runtime task, queue, message consumer, or autofocus effect.",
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
            "analysis": "OSAL backup-message providers and message-ID byte references",
            "tool": {
                "name": Path(__file__).name,
                "version": "1.0.0",
                "sha256": sha256_file(Path(__file__)),
            },
            "target_symbols": sorted(TARGET_SYMBOLS),
            "message_id": "0x%08x" % MESSAGE_ID,
            "message_id_bytes_le": MESSAGE_ID_BYTES.hex(),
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

    print("OSAL backup-message provider/reference scan complete.")
    print("Tool SHA256=%s" % report["tool"]["sha256"])
    for key in ("a7", "a7ii"):
        model = report[key]
        print("%s: ELF files=%d; parse errors=%d; matching files=%d" % (
            model["label"], model["elf_files_scanned"],
            model["parse_errors"], model["matching_files"]
        ))
        for hit in model["hits"]:
            print("  %s (%s)" % (hit["path"], hit["sha256"]))
            for symbol in hit["matches"]:
                print("    %s defined=%s table=%s section=%s value=%s size=%d" % (
                    symbol["name"], symbol["defined"], symbol["table"],
                    symbol["section"], symbol["value"], symbol["size"]
                ))
            for occurrence in hit["message_refs"]:
                print("    MESSAGE_ID %s %s offset=%s address=%s executable=%s" % (
                    occurrence["section"], occurrence["section_offset"],
                    occurrence["file_offset"], occurrence["virtual_address"],
                    occurrence["executable_section"]
                ))
    print("JSON: %s" % json_path)
    print("Markdown: %s" % markdown_path)
    print("Only ELF metadata, hashes, and exact byte offsets are reported.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
