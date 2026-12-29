#!/usr/bin/env python3
"""Read-only trace of backup message callbacks and OSAL queue registration internals."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
from pathlib import Path

from capstone import Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB, CS_MODE_LITTLE_ENDIAN, CS_OP_IMM, CS_OP_MEM
from capstone.arm_const import ARM_REG_PC
from elftools.elf.elffile import ELFFile
from elftools.elf.sections import SymbolTableSection
from elftools.elf.relocation import RelocationSection

RELATIVE_DIR = Path("nflasha15_unpacked_unpacked") / "kmod"
MESSAGE_IDS = (0x003E014D, 0x003E0150)
BACKUP_NAMES = (
    "func_cb_sync", "func_cb_async", "backup_async_msg",
    "backup_sharedcb_send_msg", "Backup_reg_cb", "Backup_unreg_cb",
)
OSAL_NAMES = (
    "osal_reg_sync_msg_queue_cb", "osal_reg_msg_queue_cb",
    "osal_unreg_msg_queue_cb", "reg_sync_msg_queue_cb",
    "__osal_snd_sync_msg",
)
EXPECTED = {
    "a7": {
        "label": "A7",
        "backup.ko": "01250b1f9f651979220fa7ce7ebd8a804f9e754842e608bbca42b5c098cdcf6e",
        "osal_uipc.ko": "b754722b81760ec8ace5f337f9df06c634ff0d86422a5b5d3333b61ea954ef2c",
        "async_helper": 0x2CAC,
    },
    "a7ii": {
        "label": "A7 II",
        "backup.ko": "6b55b55bf9de5e47c9cc2fc0ba9bfa340c9f7775817c1c2837ea6dbd71136a7c",
        "osal_uipc.ko": "9705e06f4a97bde56a93d27ae34a739d531f3020ed90cc8dcddcfb48ca9da3b9",
        "async_helper": 0x2D60,
    },
}
MAX_INSTRUCTIONS = 320
RELATED_NAME = re.compile(r"(backup|callback|(^|_)cb$|msg.*(recv|send|queue|dispatch|handle)|queue.*cb)", re.I)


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


def collect_symbols(elf: ELFFile, wanted_section: str = ".text"):
    rows = {}
    all_rows = []
    for table in elf.iter_sections():
        if not isinstance(table, SymbolTableSection):
            continue
        for symbol in table.iter_symbols():
            index = symbol["st_shndx"]
            section_name = (
                elf.get_section(index).name
                if isinstance(index, int) and index < elf.num_sections()
                else str(index)
            )
            row = {
                "name": symbol.name or "",
                "value": int(symbol["st_value"]),
                "start": code_address(int(symbol["st_value"])),
                "size": int(symbol["st_size"]),
                "mode": mode_for_symbol(int(symbol["st_value"])),
                "section_index": index if isinstance(index, int) else None,
                "section": section_name,
                "type": symbol["st_info"]["type"],
                "binding": symbol["st_info"]["bind"],
                "table": table.name,
            }
            if row["name"]:
                all_rows.append(row)
            if (
                row["section"] == wanted_section
                and row["type"] == "STT_FUNC"
                and row["size"] > 0
            ):
                key = (row["name"], row["value"], row["size"])
                rows.setdefault(key, row)
    return sorted(rows.values(), key=lambda x: (x["start"], x["size"], x["name"])), all_rows


def find_symbol(symbols, name: str):
    matches = [
        item for item in symbols
        if item["name"] == name and item["size"] > 0
    ]
    if len(matches) > 1:
        # Keep distinct symbol-table aliases only once by section/value/extent.
        unique = {(m["section_index"], m["value"], m["size"]): m for m in matches}
        matches = list(unique.values())
    if not matches:
        return None
    if len(matches) != 1:
        raise ValueError("Ambiguous function symbol %s: %d matches" % (name, len(matches)))
    return matches[0]


def containing_function(symbols, offset: int):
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
        "type": row["type"],
        "binding": row["binding"],
        "table": row["table"],
    }


def disassemble_symbol(elf, symbol, relocations):
    section = elf.get_section(symbol["section_index"])
    data = section.data()
    section_address = int(section["sh_addr"])
    start = symbol["start"]
    size = symbol["size"]
    if size <= 0 or start + size > len(data):
        raise ValueError("Invalid function extent for %s" % symbol["name"])
    md = Cs(CS_ARCH_ARM, (CS_MODE_ARM if symbol["mode"] == "ARM" else CS_MODE_THUMB) | CS_MODE_LITTLE_ENDIAN)
    md.detail = True
    instructions = []
    calls = []
    literals = []
    for ins in md.disasm(data[start:start + size], section_address + start, count=MAX_INSTRUCTIONS):
        offset = ins.address - section_address
        row_relocs = relocations.get(offset, [])
        row = {
            "address": "0x%x" % ins.address,
            "mnemonic": ins.mnemonic,
            "operands": ins.op_str,
            "bytes": ins.bytes.hex(),
            "relocations": row_relocs,
        }
        if ins.mnemonic.lower() in ("bl", "blx"):
            for op in ins.operands:
                if op.type == CS_OP_IMM:
                    calls.append({
                        "instruction": row["address"],
                        "target": "0x%x" % (int(op.imm) & 0xFFFFFFFF),
                        "relocations": row_relocs,
                    })
        for op in ins.operands:
            if op.type == CS_OP_MEM and op.mem.base == ARM_REG_PC:
                target = literal_address(ins.address, int(op.mem.disp), symbol["mode"])
                target_offset = target - section_address
                value = None
                if 0 <= target_offset <= len(data) - 4:
                    value = int.from_bytes(data[target_offset:target_offset + 4], "little")
                literals.append({
                    "instruction": row["address"],
                    "target_offset": "0x%x" % target_offset,
                    "word_hex": "%08x" % value if value is not None else None,
                    "word_value": "0x%08x" % value if value is not None else None,
                    "relocations": relocations.get(target_offset, []),
                })
        instructions.append(row)

    lines = []
    for row in instructions:
        suffix = ""
        if row["relocations"]:
            suffix = " ; reloc=" + ",".join(
                (rel["symbol"] or "(unnamed)") + "/type" + str(rel["type"])
                for rel in row["relocations"]
            )
        lines.append(
            "%s: %-9s %s [%s]%s" % (
                row["address"], row["mnemonic"], row["operands"], row["bytes"], suffix
            )
        )
    return {
        "symbol": symbol_summary(symbol),
        "instructions": lines,
        "calls": calls,
        "literal_refs": literals,
        "decoded_instruction_count": len(instructions),
        "boundary": "STT_FUNC symbol size",
    }


def analyze_module(path: Path, key: str, module_name: str, requested_names):
    expected = EXPECTED[key]
    raw = path.read_bytes()
    actual_hash = sha256(raw)
    if actual_hash != expected[module_name]:
        raise ValueError("%s %s identity mismatch: %s" % (
            expected["label"], module_name, actual_hash
        ))
    elf = ELFFile(io.BytesIO(raw))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM" or elf["e_type"] != "ET_REL":
        raise ValueError("%s %s is not ARM ELF32 ET_REL" % (expected["label"], module_name))

    symbols, all_rows = collect_symbols(elf)
    relocations = collect_relocations(elf, ".text")
    functions = {}
    missing = []
    for name in requested_names:
        symbol = find_symbol(symbols, name)
        if symbol is None:
            missing.append(name)
            continue
        functions[name] = disassemble_symbol(elf, symbol, relocations)

    if module_name == "backup.ko":
        # Include all backup-module callback/message-named sized functions, not just known seeds.
        for symbol in symbols:
            if RELATED_NAME.search(symbol["name"]) and symbol["name"] not in functions:
                functions[symbol["name"]] = disassemble_symbol(elf, symbol, relocations)

    related_symbols = []
    seen = set()
    for row in all_rows:
        if RELATED_NAME.search(row["name"]) and row["section"] == ".text":
            key_tuple = (row["name"], row["value"], row["size"], row["table"])
            if key_tuple not in seen:
                seen.add(key_tuple)
                related_symbols.append({
                    "name": row["name"],
                    "value": "0x%x" % row["value"],
                    "size": row["size"],
                    "type": row["type"],
                    "section": row["section"],
                    "table": row["table"],
                })

    return {
        "path": str(RELATIVE_DIR / module_name),
        "size": len(raw),
        "sha256": actual_hash,
        "functions": functions,
        "missing_requested_functions": missing,
        "related_symbols": sorted(related_symbols, key=lambda x: (x["value"], x["name"], x["table"])),
        "interpretation_note": (
            "Function names, direct-call relocations and literal-pool relocations are static evidence. "
            "They do not alone prove runtime callback execution or queue delivery."
        ),
    }


def make_markdown(report):
    lines = [
        "# A7 / A7 II backup callback function trace",
        "",
        "Read-only trace of callback implementations, backup message helpers, and OSAL registration/dispatch routines.",
        "No firmware files are modified or included.",
        "",
        "Message IDs: " + ", ".join("0x%08x" % x for x in MESSAGE_IDS) + ".",
        "Tool SHA-256: %s." % report["tool"]["sha256"],
        "",
    ]
    for key in ("a7", "a7ii"):
        model = report[key]
        lines += ["## %s" % model["label"], ""]
        for module_key in ("backup_module", "osal_module"):
            module = model[module_key]
            module_title = "backup.ko" if module_key == "backup_module" else "osal_uipc.ko"
            lines += [
                "### %s" % module_title,
                "",
                "- SHA-256: %s; size: %d bytes." % (module["sha256"], module["size"]),
                "- Requested functions not found: %s." % (
                    ", ".join(module["missing_requested_functions"]) or "none"
                ),
                "",
            ]
            for name, trace in module["functions"].items():
                sym = trace["symbol"]
                lines += [
                    "#### %s at %s (%d bytes, %s)" % (
                        name, sym["code_offset"], sym["size"], sym["mode"]
                    ),
                    "",
                    "Calls:",
                ]
                if not trace["calls"]:
                    lines.append("- None decoded.")
                for call in trace["calls"]:
                    refs = ", ".join(
                        "%s/type%s" % (r["symbol"] or "(unnamed)", r["type"])
                        for r in call["relocations"]
                    ) or "no relocation"
                    lines.append("- %s -> %s (%s)." % (
                        call["instruction"], call["target"], refs
                    ))
                lines += ["", "Literal references:"]
                if not trace["literal_refs"]:
                    lines.append("- None decoded.")
                for literal in trace["literal_refs"]:
                    refs = ", ".join(
                        "%s/type%s" % (r["symbol"] or "(unnamed)", r["type"])
                        for r in literal["relocations"]
                    ) or "no relocation"
                    lines.append("- %s -> %s; word %s; %s." % (
                        literal["instruction"], literal["target_offset"],
                        literal["word_hex"] or "unavailable", refs
                    ))
                lines += ["", "~~~asm", *trace["instructions"], "~~~", ""]
            lines += ["#### Related symbols", ""]
            lines += [
                "- %s at %s, size %d, type %s, table %s." % (
                    symbol["name"], symbol["value"], symbol["size"],
                    symbol["type"], symbol["table"]
                )
                for symbol in module["related_symbols"]
            ] or ["- No matching names."]
            lines.append("")
        lines += [
            "### Interpretation limits",
            "",
            "- Callback pointer relocations identify callback function symbols in the module.",
            "- Static call paths do not demonstrate that a message was actually delivered at runtime.",
            "- No autofocus algorithm or performance effect is inferred.",
            "",
        ]
    return "\n".join(line.rstrip() for line in lines)


def analyze(root: Path, key: str):
    backup = root / RELATIVE_DIR / "backup.ko"
    osal = root / RELATIVE_DIR / "osal_uipc.ko"
    if not backup.is_file() or not osal.is_file():
        raise ValueError("%s is missing backup.ko or osal_uipc.ko" % EXPECTED[key]["label"])
    backup_module = analyze_module(backup, key, "backup.ko", BACKUP_NAMES)
    # Include the async registration core helper by finding the containing function of its known call target.
    osal_module = analyze_module(osal, key, "osal_uipc.ko", OSAL_NAMES)
    elf = ELFFile(io.BytesIO(osal.read_bytes()))
    symbols, _ = collect_symbols(elf)
    helper = containing_function(symbols, EXPECTED[key]["async_helper"])
    osal_module["async_registration_helper_target"] = "0x%x" % EXPECTED[key]["async_helper"]
    osal_module["async_registration_helper_containing_functions"] = [
        symbol_summary(item) for item in helper
    ]
    for item in helper:
        name = item["name"]
        if name not in osal_module["functions"]:
            osal_module["functions"][name] = disassemble_symbol(
                elf, item, collect_relocations(elf, ".text")
            )
    return {
        "label": EXPECTED[key]["label"],
        "backup_module": backup_module,
        "osal_module": osal_module,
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
            "analysis": "backup callback implementations and OSAL queue registration internals",
            "tool": {
                "name": Path(__file__).name,
                "version": "1.0.0",
                "sha256": sha256(Path(__file__).read_bytes()),
            },
            "message_ids": ["0x%08x" % x for x in MESSAGE_IDS],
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

    print("Backup callback function trace complete.")
    print("Tool SHA256=%s" % report["tool"]["sha256"])
    for key in ("a7", "a7ii"):
        model = report[key]
        print("\n%s" % model["label"])
        for module_key in ("backup_module", "osal_module"):
            module = model[module_key]
            print("  %s SHA256=%s" % (
                "backup.ko" if module_key == "backup_module" else "osal_uipc.ko",
                module["sha256"]
            ))
            if module["missing_requested_functions"]:
                print("    MISSING:", ", ".join(module["missing_requested_functions"]))
            for name, trace in module["functions"].items():
                symbol = trace["symbol"]
                print("    %s %s size=%d calls=%d literals=%d" % (
                    name, symbol["code_offset"], symbol["size"],
                    len(trace["calls"]), len(trace["literal_refs"])
                ))
                for call in trace["calls"]:
                    refs = ",".join(r["symbol"] for r in call["relocations"]) or "-"
                    print("      call %s -> %s reloc=%s" % (
                        call["instruction"], call["target"], refs
                    ))
                for literal in trace["literal_refs"]:
                    refs = ",".join(r["symbol"] for r in literal["relocations"]) or "-"
                    print("      literal %s -> %s word=%s reloc=%s" % (
                        literal["instruction"], literal["target_offset"],
                        literal["word_hex"], refs
                    ))
        print("  Async registration helper:", model["osal_module"]["async_registration_helper_containing_functions"])
    print("JSON: %s" % json_path)
    print("Markdown: %s" % md_path)
    print("Read-only analysis only; no firmware data is copied into the reports.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
