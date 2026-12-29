#!/usr/bin/env python3
"""Read-only trace of the backup message ID in backup.ko and OSAL UIPC module code."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
from pathlib import Path

from capstone import (
    Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB, CS_MODE_LITTLE_ENDIAN,
    CS_OP_IMM, CS_OP_MEM,
)
from capstone.arm_const import ARM_REG_PC
from elftools.elf.elffile import ELFFile
from elftools.elf.sections import SymbolTableSection
from elftools.elf.relocation import RelocationSection

RELATIVE_DIR = Path("nflasha15_unpacked_unpacked") / "kmod"
MESSAGE_ID = 0x003E014D
MESSAGE_ID_BYTES = MESSAGE_ID.to_bytes(4, "little")
API_NAMES = (
    "osal_valloc_msg_wait",
    "osal_snd_sync_msg",
    "osal_free_msg",
)
EXPECTED = {
    "a7": {
        "label": "A7",
        "backup.ko": "01250b1f9f651979220fa7ce7ebd8a804f9e754842e608bbca42b5c098cdcf6e",
        "osal_uipc.ko": "b754722b81760ec8ace5f337f9df06c634ff0d86422a5b5d3333b61ea954ef2c",
    },
    "a7ii": {
        "label": "A7 II",
        "backup.ko": "6b55b55bf9de5e47c9cc2fc0ba9bfa340c9f7775817c1c2837ea6dbd71136a7c",
        "osal_uipc.ko": "9705e06f4a97bde56a93d27ae34a739d531f3020ed90cc8dcddcfb48ca9da3b9",
    },
}
MAX_INSTRUCTIONS = 220
MAX_RELEVANT_SYMBOLS = 100
RELEVANT_NAME = re.compile(r"(backup|msg|message|osal|uipc|queue|recv|send|wait)", re.I)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def code_address(value: int) -> int:
    return value & ~1


def mode_for_symbol(value: int) -> str:
    return "Thumb" if value & 1 else "ARM"


def literal_address(address: int, displacement: int, mode: str) -> int:
    if mode == "Thumb":
        return (((address + 4) & ~3) + displacement) & 0xFFFFFFFF
    return (address + 8 + displacement) & 0xFFFFFFFF


def find_all(data: bytes, needle: bytes):
    positions = []
    start = 0
    while True:
        found = data.find(needle, start)
        if found < 0:
            return positions
        positions.append(found)
        start = found + 1


def collect_function_symbols(elf: ELFFile, wanted_section: str):
    rows = []
    for table in elf.iter_sections():
        if not isinstance(table, SymbolTableSection):
            continue
        for symbol in table.iter_symbols():
            if symbol["st_info"]["type"] != "STT_FUNC":
                continue
            index = symbol["st_shndx"]
            if not isinstance(index, int) or index >= elf.num_sections():
                continue
            section = elf.get_section(index)
            if section.name != wanted_section:
                continue
            value = int(symbol["st_value"])
            rows.append({
                "name": symbol.name or "",
                "value": value,
                "start": code_address(value),
                "size": int(symbol["st_size"]),
                "mode": mode_for_symbol(value),
                "section_index": index,
                "section": section.name,
                "binding": symbol["st_info"]["bind"],
                "type": symbol["st_info"]["type"],
                "table": table.name,
            })
    # Keep one canonical row per symbol table entry, retaining aliases from different tables.
    unique = {}
    for row in rows:
        key = (row["name"], row["value"], row["size"], row["section_index"], row["table"])
        unique[key] = row
    return sorted(unique.values(), key=lambda x: (x["start"], x["size"], x["name"], x["table"]))


def containing_functions(symbols, offset: int):
    matches = [
        item for item in symbols
        if item["size"] > 0 and item["start"] <= offset < item["start"] + item["size"]
    ]
    return sorted(matches, key=lambda x: (x["size"], x["name"]))


def collect_relocations(elf: ELFFile, target_section_name: str):
    rows = {}
    for section in elf.iter_sections():
        if not isinstance(section, RelocationSection):
            continue
        target_index = int(section["sh_info"])
        if target_index >= elf.num_sections():
            continue
        target_section = elf.get_section(target_index)
        if target_section.name != target_section_name:
            continue
        symtab = elf.get_section(int(section["sh_link"]))
        for relocation in section.iter_relocations():
            symbol_index = int(relocation["r_info_sym"])
            symbol = symtab.get_symbol(symbol_index) if symbol_index else None
            offset = int(relocation["r_offset"])
            rows.setdefault(offset, []).append({
                "relocation_section": section.name,
                "type": int(relocation["r_info_type"]),
                "symbol": symbol.name if symbol is not None else "",
                "symbol_value": "0x%x" % int(symbol["st_value"]) if symbol is not None else None,
                "symbol_section": str(symbol["st_shndx"]) if symbol is not None else None,
            })
    return rows


def symbol_summary(row):
    return {
        "name": row["name"],
        "value": "0x%x" % row["value"],
        "code_offset": "0x%x" % row["start"],
        "size": row["size"],
        "mode": row["mode"],
        "section": row["section"],
        "binding": row["binding"],
        "table": row["table"],
    }


def disassemble_symbol(elf: ELFFile, symbol, relocations, max_instructions=MAX_INSTRUCTIONS):
    section = elf.get_section(symbol["section_index"])
    data = section.data()
    section_address = int(section["sh_addr"])
    start = symbol["start"]
    size = symbol["size"]
    offset = start
    if size <= 0 or offset < 0 or offset + size > len(data):
        return {"status": "invalid_symbol_range", "instructions": [], "literal_refs": [], "calls": []}

    mode_flag = CS_MODE_THUMB if symbol["mode"] == "Thumb" else CS_MODE_ARM
    md = Cs(CS_ARCH_ARM, mode_flag | CS_MODE_LITTLE_ENDIAN)
    md.detail = True
    instructions = []
    literal_refs = []
    calls = []
    code = data[offset:offset + size]
    for ins in md.disasm(code, section_address + start, count=max_instructions):
        row = {
            "address": ins.address,
            "size": ins.size,
            "bytes": ins.bytes.hex(),
            "mnemonic": ins.mnemonic,
            "operands": ins.op_str,
            "relocations": relocations.get(ins.address - section_address, []),
        }
        for operand in ins.operands:
            if operand.type == CS_OP_MEM and operand.mem.base == ARM_REG_PC:
                target = literal_address(ins.address, int(operand.mem.disp), symbol["mode"])
                literal_refs.append({
                    "instruction": "0x%x" % ins.address,
                    "target_offset": "0x%x" % (target - section_address),
                    "target_address": "0x%x" % target,
                })
            elif operand.type == CS_OP_IMM and ins.mnemonic.lower() in ("bl", "blx"):
                calls.append({
                    "instruction": "0x%x" % ins.address,
                    "target": "0x%x" % (int(operand.imm) & 0xFFFFFFFF),
                    "mnemonic": ins.mnemonic,
                    "relocations": row["relocations"],
                })
        instructions.append(row)

    return {
        "status": "decoded" if instructions else "no_instructions_decoded",
        "symbol": symbol_summary(symbol),
        "instructions": [
            "0x%08X: %-9s %s [%s]%s" % (
                item["address"], item["mnemonic"], item["operands"], item["bytes"],
                (" ; reloc=" + ",".join(
                    (r["symbol"] or "(unnamed)") + "/type" + str(r["type"])
                    for r in item["relocations"]
                )) if item["relocations"] else ""
            )
            for item in instructions
        ],
        "instruction_rows": instructions,
        "literal_refs": literal_refs,
        "calls": calls,
        "decoded_instruction_count": len(instructions),
        "boundary": "STT_FUNC symbol size",
    }


def relevant_symbols(elf: ELFFile, symbols):
    output = []
    seen = set()
    for table in elf.iter_sections():
        if not isinstance(table, SymbolTableSection):
            continue
        for symbol in table.iter_symbols():
            name = symbol.name or ""
            if not name or not RELEVANT_NAME.search(name):
                continue
            section_index = symbol["st_shndx"]
            section_name = (
                elf.get_section(section_index).name
                if isinstance(section_index, int) and section_index < elf.num_sections()
                else str(section_index)
            )
            key = (name, int(symbol["st_value"]), str(section_index), table.name)
            if key in seen:
                continue
            seen.add(key)
            output.append({
                "name": name,
                "value": "0x%x" % int(symbol["st_value"]),
                "size": int(symbol["st_size"]),
                "type": symbol["st_info"]["type"],
                "binding": symbol["st_info"]["bind"],
                "section": section_name,
                "table": table.name,
            })
    output.sort(key=lambda x: (x["section"], x["name"], x["value"], x["table"]))
    return output[:MAX_RELEVANT_SYMBOLS]


def analyze_backup_module(path: Path, key: str):
    expected = EXPECTED[key]
    raw = path.read_bytes()
    actual_hash = sha256(raw)
    if actual_hash != expected["backup.ko"]:
        raise ValueError("%s backup.ko identity mismatch: %s" % (expected["label"], actual_hash))
    elf = ELFFile(io.BytesIO(raw))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM" or elf["e_type"] != "ET_REL":
        raise ValueError("%s backup.ko is not ARM ELF32 ET_REL" % expected["label"])

    text_section = elf.get_section_by_name(".text")
    if text_section is None:
        raise ValueError("%s backup.ko has no .text section" % expected["label"])
    text_data = text_section.data()
    text_addr = int(text_section["sh_addr"])
    hit_offsets = find_all(text_data, MESSAGE_ID_BYTES)
    symbols = collect_function_symbols(elf, ".text")
    relocations = collect_relocations(elf, ".text")

    hits = []
    for offset in hit_offsets:
        hits.append({
            "section": ".text",
            "section_offset": "0x%x" % offset,
            "file_offset": "0x%x" % (int(text_section["sh_offset"]) + offset),
            "bytes": text_data[offset:offset + 4].hex(),
            "context_before": text_data[max(0, offset - 12):offset].hex(),
            "context_after": text_data[offset + 4:offset + 16].hex(),
            "containing_symbols": [
                symbol_summary(item) for item in containing_functions(symbols, offset)
            ],
            "relocations_at_offset": relocations.get(offset, []),
        })

    literal_xrefs = []
    traced = set()
    for symbol in symbols:
        if symbol["size"] <= 0:
            continue
        trace = disassemble_symbol(elf, symbol, relocations)
        matches = [
            item for item in trace["literal_refs"]
            if int(item["target_offset"], 16) in hit_offsets
        ]
        if not matches:
            continue
        key_symbol = (
            symbol["name"], symbol["value"], symbol["size"], symbol["table"]
        )
        if key_symbol in traced:
            continue
        traced.add(key_symbol)
        literal_xrefs.append({
            "symbol": trace["symbol"],
            "matching_literal_refs": matches,
            "instructions": trace["instructions"],
            "calls": trace["calls"],
            "boundary": trace["boundary"],
        })

    undefined = []
    for table in elf.iter_sections():
        if not isinstance(table, SymbolTableSection):
            continue
        for symbol in table.iter_symbols():
            if symbol.name and str(symbol["st_shndx"]) == "SHN_UNDEF":
                undefined.append({
                    "name": symbol.name,
                    "table": table.name,
                    "type": symbol["st_info"]["type"],
                    "binding": symbol["st_info"]["bind"],
                })
    unique_undefined = {
        (item["name"], item["table"]): item for item in undefined
    }
    return {
        "path": str(RELATIVE_DIR / "backup.ko"),
        "size": len(raw),
        "sha256": actual_hash,
        "elf_type": str(elf["e_type"]),
        "machine": str(elf["e_machine"]),
        "text_section_size": len(text_data),
        "message_id": "0x%08x" % MESSAGE_ID,
        "message_id_hits": hits,
        "literal_xrefs": literal_xrefs,
        "relevant_symbols": relevant_symbols(elf, symbols),
        "undefined_relevant_symbols": [
            item for item in sorted(unique_undefined.values(), key=lambda x: x["name"])
            if RELEVANT_NAME.search(item["name"])
        ],
        "interpretation_note": (
            "Raw .text byte hits are not automatically instructions or handlers. "
            "A PC-relative literal xref establishes a code reference to the matching bytes, "
            "but runtime registration/reachability still requires a separate trace."
        ),
    }


def analyze_osal_module(path: Path, key: str):
    expected = EXPECTED[key]
    raw = path.read_bytes()
    actual_hash = sha256(raw)
    if actual_hash != expected["osal_uipc.ko"]:
        raise ValueError("%s osal_uipc.ko identity mismatch: %s" % (expected["label"], actual_hash))
    elf = ELFFile(io.BytesIO(raw))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM" or elf["e_type"] != "ET_REL":
        raise ValueError("%s osal_uipc.ko is not ARM ELF32 ET_REL" % expected["label"])

    symbols = collect_function_symbols(elf, ".text")
    relocations = collect_relocations(elf, ".text")
    functions = {}
    for name in API_NAMES:
        matches = [item for item in symbols if item["name"] == name and item["size"] > 0]
        if len(matches) != 1:
            raise ValueError("%s expected one .text function for %s, found %d" % (
                expected["label"], name, len(matches)
            ))
        functions[name] = disassemble_symbol(elf, matches[0], relocations)

    return {
        "path": str(RELATIVE_DIR / "osal_uipc.ko"),
        "size": len(raw),
        "sha256": actual_hash,
        "elf_type": str(elf["e_type"]),
        "machine": str(elf["e_machine"]),
        "api_functions": functions,
        "relevant_symbols": relevant_symbols(elf, symbols),
        "undefined_relevant_symbols": [
            item for item in relevant_symbols(elf, symbols)
            if item["section"] == "SHN_UNDEF"
        ],
        "interpretation_note": (
            "These are module-local function bodies and relocation records. "
            "Their presence does not establish which task or module receives a given message."
        ),
    }


def make_markdown(report):
    lines = [
        "# A7 / A7 II backup kernel message trace",
        "",
        "Read-only ARM ELF analysis of backup.ko message-ID references and OSAL UIPC API implementations.",
        "No firmware files are modified or included.",
        "",
        "Message ID: 0x%08x (little-endian bytes %s)." % (MESSAGE_ID, MESSAGE_ID_BYTES.hex()),
        "Tool SHA-256: %s." % report["tool"]["sha256"],
        "",
    ]
    for key in ("a7", "a7ii"):
        model = report[key]
        backup = model["backup_module"]
        osal = model["osal_module"]
        lines += [
            "## %s" % model["label"],
            "",
            "### backup.ko",
            "",
            "- File: %s; %d bytes; SHA-256 %s." % (
                backup["path"], backup["size"], backup["sha256"]
            ),
            "- .text size: %d bytes; exact message-ID occurrences: %d." % (
                backup["text_section_size"], len(backup["message_id_hits"])
            ),
        ]
        for hit in backup["message_id_hits"]:
            lines.append(
                "- .text+%s (file %s), bytes %s; containing function(s): %s." % (
                    hit["section_offset"], hit["file_offset"], hit["bytes"],
                    ", ".join(
                        "%s@%s+%d" % (s["name"] or "(unnamed)", s["code_offset"], s["size"])
                        for s in hit["containing_symbols"]
                    ) or "none identified"
                )
            )
        lines += ["", "#### Code references to message-ID literal", ""]
        if not backup["literal_xrefs"]:
            lines.append("- No PC-relative literal-load reference to the exact message-ID bytes was identified inside a sized .text function symbol.")
        for item in backup["literal_xrefs"]:
            symbol = item["symbol"]
            lines += [
                "- Function %s at %s, size %d, %s; matching literal load(s): %s." % (
                    symbol["name"], symbol["code_offset"], symbol["size"], symbol["mode"],
                    ", ".join(
                        "%s -> .text+%s" % (x["instruction"], x["target_offset"])
                        for x in item["matching_literal_refs"]
                    )
                ),
                "",
                "~~~asm",
                *item["instructions"],
                "~~~",
                "",
            ]
        lines += [
            "#### Relevant symbols",
            "",
        ]
        lines += [
            "- %s: %s, size %d, section %s, table %s." % (
                item["name"], item["value"], item["size"], item["section"], item["table"]
            )
            for item in backup["relevant_symbols"]
        ] or ["- No matching names in sized .text function symbols."]
        lines += [
            "",
            "#### Undefined message/OSAL-related symbols",
            "",
        ]
        lines += [
            "- %s (table %s, type %s)." % (
                item["name"], item["table"], item["type"]
            )
            for item in backup["undefined_relevant_symbols"]
        ] or ["- None identified."]
        lines += [
            "",
            "### osal_uipc.ko",
            "",
            "- File: %s; %d bytes; SHA-256 %s." % (
                osal["path"], osal["size"], osal["sha256"]
            ),
        ]
        for name in API_NAMES:
            function = osal["api_functions"][name]
            sym = function["symbol"]
            lines += [
                "",
                "#### %s at %s (%d bytes, %s)" % (
                    name, sym["code_offset"], sym["size"], sym["mode"]
                ),
                "",
                "~~~asm",
                *function["instructions"],
                "~~~",
            ]
            if function["calls"]:
                lines += ["", "Calls:"]
                lines += [
                    "- %s -> %s (%s)." % (
                        call["instruction"], call["target"],
                        ", ".join(
                            "%s/type%s" % (rel["symbol"] or "(unnamed)", rel["type"])
                            for rel in call["relocations"]
                        ) or "no matching relocation"
                    )
                    for call in function["calls"]
                ]
        lines += ["", "### Interpretation limits", "", "- A raw byte hit in .text may be a literal-pool word rather than an instruction.", "- A decoded PC-relative load to the hit confirms a code reference, not a live message dispatch.", "- Function symbols and relocation records are static evidence; dynamic module registration and runtime call reachability remain unproven.", "- No autofocus algorithm or performance effect is inferred.", ""]
    return "\n".join(line.rstrip() for line in lines)


def analyze(root: Path, key: str):
    backup_path = root / RELATIVE_DIR / "backup.ko"
    osal_path = root / RELATIVE_DIR / "osal_uipc.ko"
    if not backup_path.is_file():
        raise ValueError("%s missing: %s" % (EXPECTED[key]["label"], backup_path))
    if not osal_path.is_file():
        raise ValueError("%s missing: %s" % (EXPECTED[key]["label"], osal_path))
    return {
        "label": EXPECTED[key]["label"],
        "backup_module": analyze_backup_module(backup_path, key),
        "osal_module": analyze_osal_module(osal_path, key),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a7-dev-root", type=Path, required=True)
    parser.add_argument("--a7ii-dev-root", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    args = parser.parse_args()
    try:
        report = {
            "schema_version": 1,
            "analysis": "backup kernel message-ID code-reference and OSAL UIPC implementation trace",
            "tool": {
                "name": Path(__file__).name,
                "version": "1.0.0",
                "sha256": sha256(Path(__file__).read_bytes()),
            },
            "message_id": "0x%08x" % MESSAGE_ID,
            "message_id_bytes_le": MESSAGE_ID_BYTES.hex(),
            "a7": analyze(args.a7_dev_root, "a7"),
            "a7ii": analyze(args.a7ii_dev_root, "a7ii"),
        }
        prefix = args.output_prefix.expanduser().resolve()
        prefix.parent.mkdir(parents=True, exist_ok=True)
        json_path = prefix.with_suffix(".json")
        md_path = prefix.with_suffix(".md")
        json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        md_path.write_text(make_markdown(report), encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError, IndexError) as error:
        print("ERROR: %s" % error)
        return 2

    print("Backup kernel message trace complete.")
    print("Tool SHA256=%s" % report["tool"]["sha256"])
    for key in ("a7", "a7ii"):
        model = report[key]
        backup = model["backup_module"]
        osal = model["osal_module"]
        print("%s" % model["label"])
        print("  backup.ko SHA256=%s; message ID hits=%d; literal xrefs=%d" % (
            backup["sha256"], len(backup["message_id_hits"]), len(backup["literal_xrefs"])
        ))
        for hit in backup["message_id_hits"]:
            print("    .text+%s containing=%s" % (
                hit["section_offset"],
                ",".join(s["name"] for s in hit["containing_symbols"]) or "(no sized function symbol)"
            ))
        for item in backup["literal_xrefs"]:
            print("    xref function=%s at %s" % (
                item["symbol"]["name"], item["symbol"]["code_offset"]
            ))
            for match in item["matching_literal_refs"]:
                print("      %s -> %s" % (match["instruction"], match["target_offset"]))
        print("  osal_uipc.ko SHA256=%s" % osal["sha256"])
        for name in API_NAMES:
            function = osal["api_functions"][name]
            print("    %s %s size=%d calls=%d literals=%d" % (
                name, function["symbol"]["code_offset"], function["symbol"]["size"],
                len(function["calls"]), len(function["literal_refs"])
            ))
    print("JSON: %s" % json_path)
    print("Markdown: %s" % md_path)
    print("Read-only analysis only; no firmware data is copied into the reports.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
