#!/usr/bin/env python3
"""Read-only trace of backup message callback registration and OSAL dispatch APIs."""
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
BACKUP_FUNCTIONS = ("backup_sync_msg", "backup_osal_init", "backup_osal_exit")
OSAL_FUNCTIONS = (
    "osal_reg_sync_msg_queue_cb",
    "osal_reg_msg_queue_cb",
    "osal_unreg_msg_queue_cb",
    "__osal_snd_sync_msg",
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
CALLBACK_NAME = re.compile(r"(callback|_cb$|recv|receive|handle|dispatch|queue|message|msg)", re.I)
MAX_INSTRUCTIONS = 260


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


def collect_function_symbols(elf: ELFFile, wanted_section: str):
    rows = {}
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
            row = {
                "name": symbol.name or "",
                "value": value,
                "start": code_address(value),
                "size": int(symbol["st_size"]),
                "mode": mode_for_symbol(value),
                "section_index": index,
                "section": section.name,
                "binding": symbol["st_info"]["bind"],
                "table": table.name,
            }
            key = (row["name"], row["value"], row["size"], row["section_index"])
            rows.setdefault(key, row)
    return sorted(rows.values(), key=lambda x: (x["start"], x["size"], x["name"]))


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
    if size <= 0 or start < 0 or start + size > len(data):
        raise ValueError("Invalid function extent for %s" % symbol["name"])

    mode_flag = CS_MODE_THUMB if symbol["mode"] == "Thumb" else CS_MODE_ARM
    md = Cs(CS_ARCH_ARM, mode_flag | CS_MODE_LITTLE_ENDIAN)
    md.detail = True
    instructions = []
    calls = []
    literals = []
    for ins in md.disasm(data[start:start + size], section_address + start, count=max_instructions):
        offset = ins.address - section_address
        ins_relocs = relocations.get(offset, [])
        row = {
            "address": "0x%x" % ins.address,
            "offset": "0x%x" % offset,
            "mnemonic": ins.mnemonic,
            "operands": ins.op_str,
            "bytes": ins.bytes.hex(),
            "relocations": ins_relocs,
        }
        if ins.mnemonic.lower() in ("bl", "blx"):
            for operand in ins.operands:
                if operand.type == CS_OP_IMM:
                    calls.append({
                        "instruction": row["address"],
                        "target": "0x%x" % (int(operand.imm) & 0xFFFFFFFF),
                        "mnemonic": ins.mnemonic,
                        "relocations": ins_relocs,
                    })
        for operand in ins.operands:
            if operand.type != CS_OP_MEM or operand.mem.base != ARM_REG_PC:
                continue
            target = literal_address(ins.address, int(operand.mem.disp), symbol["mode"])
            target_offset = target - section_address
            value = None
            if 0 <= target_offset <= len(data) - 4:
                value = int.from_bytes(data[target_offset:target_offset + 4], "little")
            literals.append({
                "instruction": row["address"],
                "target_offset": "0x%x" % target_offset,
                "target_address": "0x%x" % target,
                "word_hex": ("%08x" % value) if value is not None else None,
                "word_value": ("0x%08x" % value) if value is not None else None,
                "relocations": relocations.get(target_offset, []),
            })
        instructions.append(row)

    formatted = []
    for row in instructions:
        suffix = ""
        if row["relocations"]:
            suffix += " ; reloc=" + ",".join(
                (r["symbol"] or "(unnamed)") + "/type" + str(r["type"])
                for r in row["relocations"]
            )
        formatted.append(
            "%s: %-9s %s [%s]%s" % (
                row["address"], row["mnemonic"], row["operands"], row["bytes"], suffix
            )
        )
    return {
        "symbol": symbol_summary(symbol),
        "instructions": formatted,
        "instruction_rows": instructions,
        "calls": calls,
        "literal_refs": literals,
        "decoded_instruction_count": len(instructions),
        "boundary": "STT_FUNC symbol size",
    }


def exact_function_map(elf, wanted_names):
    symbols = collect_function_symbols(elf, ".text")
    result = {}
    for name in wanted_names:
        matches = [s for s in symbols if s["name"] == name and s["size"] > 0]
        if len(matches) != 1:
            raise ValueError("Expected one .text function named %s, found %d" % (name, len(matches)))
        result[name] = matches[0]
    return symbols, result


def analyze_backup(path: Path, key: str):
    expected = EXPECTED[key]
    raw = path.read_bytes()
    actual_hash = sha256(raw)
    if actual_hash != expected["backup.ko"]:
        raise ValueError("%s backup.ko identity mismatch: %s" % (expected["label"], actual_hash))
    elf = ELFFile(io.BytesIO(raw))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM" or elf["e_type"] != "ET_REL":
        raise ValueError("%s backup.ko is not ARM ELF32 ET_REL" % expected["label"])

    symbols, selected = exact_function_map(elf, BACKUP_FUNCTIONS)
    relocations = collect_relocations(elf, ".text")
    traces = {
        name: disassemble_symbol(elf, symbol, relocations)
        for name, symbol in selected.items()
    }

    callback_symbols = []
    for symbol in symbols:
        if symbol["size"] > 0 and CALLBACK_NAME.search(symbol["name"]):
            callback_symbols.append(symbol_summary(symbol))

    return {
        "path": str(RELATIVE_DIR / "backup.ko"),
        "size": len(raw),
        "sha256": actual_hash,
        "functions": traces,
        "callback_named_functions": callback_symbols,
        "interpretation_note": (
            "PC-relative literal values and relocations are shown separately. "
            "An R_ARM relocation at a literal slot identifies the referenced symbol, "
            "but registration semantics and runtime reachability require call-path analysis."
        ),
    }


def analyze_osal(path: Path, key: str):
    expected = EXPECTED[key]
    raw = path.read_bytes()
    actual_hash = sha256(raw)
    if actual_hash != expected["osal_uipc.ko"]:
        raise ValueError("%s osal_uipc.ko identity mismatch: %s" % (expected["label"], actual_hash))
    elf = ELFFile(io.BytesIO(raw))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM" or elf["e_type"] != "ET_REL":
        raise ValueError("%s osal_uipc.ko is not ARM ELF32 ET_REL" % expected["label"])

    _, selected = exact_function_map(elf, OSAL_FUNCTIONS)
    relocations = collect_relocations(elf, ".text")
    traces = {
        name: disassemble_symbol(elf, symbol, relocations)
        for name, symbol in selected.items()
    }
    return {
        "path": str(RELATIVE_DIR / "osal_uipc.ko"),
        "size": len(raw),
        "sha256": actual_hash,
        "functions": traces,
        "interpretation_note": (
            "The registration API bodies and their direct relocation targets are static evidence. "
            "They do not alone prove that the registered callback is invoked at runtime."
        ),
    }


def make_markdown(report):
    lines = [
        "# A7 / A7 II backup callback registration trace",
        "",
        "Read-only ARM ELF trace of backup OSAL callback registration and OSAL UIPC implementations.",
        "No firmware files are modified or included.",
        "",
        "Message ID: 0x%08x (little-endian %s)." % (MESSAGE_ID, MESSAGE_ID_BYTES.hex()),
        "Tool SHA-256: %s." % report["tool"]["sha256"],
        "",
    ]
    for key in ("a7", "a7ii"):
        model = report[key]
        lines += ["## %s" % model["label"], ""]
        for module_key in ("backup_module", "osal_module"):
            module = model[module_key]
            lines += [
                "### %s" % ("backup.ko" if module_key == "backup_module" else "osal_uipc.ko"),
                "",
                "- SHA-256: %s; size: %d bytes." % (module["sha256"], module["size"]),
                "",
            ]
            if module_key == "backup_module":
                names = BACKUP_FUNCTIONS
            else:
                names = OSAL_FUNCTIONS
            for name in names:
                trace = module["functions"][name]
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
                    relocation_names = ", ".join(
                        "%s/type%s" % (r["symbol"] or "(unnamed)", r["type"])
                        for r in call["relocations"]
                    ) or "no matching relocation"
                    lines.append("- %s -> %s (%s)." % (
                        call["instruction"], call["target"], relocation_names
                    ))
                lines += ["", "PC-relative literal loads:"]
                if not trace["literal_refs"]:
                    lines.append("- None decoded.")
                for literal in trace["literal_refs"]:
                    rels = ", ".join(
                        "%s/type%s" % (r["symbol"] or "(unnamed)", r["type"])
                        for r in literal["relocations"]
                    ) or "no relocation"
                    lines.append("- %s -> %s; word=%s; %s." % (
                        literal["instruction"], literal["target_offset"],
                        literal["word_hex"] or "unavailable", rels
                    ))
                lines += ["", "~~~asm", *trace["instructions"], "~~~", ""]
            if module_key == "backup_module":
                lines += ["#### Callback/message-named backup functions", ""]
                lines += [
                    "- %s at %s, size %d." % (
                        item["name"], item["code_offset"], item["size"]
                    )
                    for item in module["callback_named_functions"]
                ] or ["- No matching function names."]
                lines.append("")
        lines += [
            "### Interpretation limits",
            "",
            "- Function names and relocations identify static code and symbol references, not runtime execution.",
            "- Message-ID callback registration is distinct from the user-space backup_sync_msg sender.",
            "- No autofocus algorithm or performance effect is inferred.",
            "",
        ]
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
        "backup_module": analyze_backup(backup_path, key),
        "osal_module": analyze_osal(osal_path, key),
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
            "analysis": "backup OSAL callback registration and UIPC dispatcher function trace",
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

    print("Backup OSAL callback trace complete.")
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
            for name, trace in module["functions"].items():
                sym = trace["symbol"]
                print("    %s %s size=%d calls=%d literals=%d" % (
                    name, sym["code_offset"], sym["size"],
                    len(trace["calls"]), len(trace["literal_refs"])
                ))
                for literal in trace["literal_refs"]:
                    rels = ",".join(r["symbol"] for r in literal["relocations"]) or "-"
                    print("      literal %s -> %s word=%s reloc=%s" % (
                        literal["instruction"], literal["target_offset"],
                        literal["word_hex"], rels
                    ))
                for call in trace["calls"]:
                    rels = ",".join(r["symbol"] for r in call["relocations"]) or "-"
                    print("      call %s -> %s reloc=%s" % (
                        call["instruction"], call["target"], rels
                    ))
        print("  Callback-named backup functions:")
        for symbol in model["backup_module"]["callback_named_functions"]:
            print("    %s %s size=%d" % (
                symbol["name"], symbol["code_offset"], symbol["size"]
            ))
    print("JSON: %s" % json_path)
    print("Markdown: %s" % md_path)
    print("Read-only analysis only; no firmware data is copied into the reports.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
