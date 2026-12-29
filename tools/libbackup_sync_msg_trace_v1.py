#!/usr/bin/env python3
"""Read-only disassembly of libbackup.so backup_sync_msg and its call dependencies."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import traceback
from pathlib import Path

from capstone import (
    Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB, CS_MODE_LITTLE_ENDIAN,
    CS_OP_IMM, CS_OP_MEM, CS_GRP_RET,
)
from capstone.arm_const import ARM_REG_PC
from elftools.elf.elffile import ELFFile
from elftools.elf.sections import SymbolTableSection
from elftools.elf.relocation import RelocationSection

EXPECTED = {
    "a7": ("A7", 11180, "029f6e15a0716f5bd065c1bd3bc5e742664120a4a367babee1918fe0d9c55f45"),
    "a7ii": ("A7 II", 9160, "f3d6bfb2580ff31780cc5a25d107ce7601ad18354166b9379b33bf49cc848724"),
}
RELATIVE_PATH = "nflasha15_unpacked_unpacked/lib/libbackup.so"
TARGET_NAME = "backup_sync_msg"
MAX_STRING_LENGTH = 160
RELOCATION_NAMES = {
    2: "R_ARM_ABS32",
    21: "R_ARM_GLOB_DAT",
    22: "R_ARM_JUMP_SLOT",
}


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def code_address(value: int) -> int:
    return value & ~1


def mode_for_symbol(value: int) -> str:
    return "Thumb" if value & 1 else "ARM"


def mode_for_call(mnemonic: str, caller_mode: str) -> str:
    if mnemonic.lower() == "blx":
        return "ARM" if caller_mode == "Thumb" else "Thumb"
    return caller_mode


def literal_address(address: int, displacement: int, mode: str) -> int:
    if mode == "Thumb":
        return (((address + 4) & ~3) + displacement) & 0xFFFFFFFF
    return (address + 8 + displacement) & 0xFFFFFFFF


def arm_modified_immediate(instruction_bytes: bytes) -> int:
    if len(instruction_bytes) != 4:
        raise ValueError("ARM instruction must be exactly four bytes")
    word = int.from_bytes(instruction_bytes, "little")
    if ((word >> 25) & 0x7) != 0x1:
        raise ValueError("Instruction does not use modified-immediate encoding")
    imm8 = word & 0xFF
    rotate = ((word >> 8) & 0xF) * 2
    if rotate:
        return ((imm8 >> rotate) | (imm8 << (32 - rotate))) & 0xFFFFFFFF
    return imm8


def is_return(ins) -> bool:
    if ins.group(CS_GRP_RET):
        return True
    mnemonic = ins.mnemonic.lower()
    operands = ins.op_str.replace(" ", "").lower()
    return (
        (mnemonic == "bx" and operands == "lr")
        or (mnemonic == "mov" and operands == "pc,lr")
        or (mnemonic.startswith("pop") and "pc" in operands)
        or (mnemonic.startswith("ldm") and "pc" in operands)
    )


def all_function_symbols(elf: ELFFile):
    out = []
    for table in elf.iter_sections():
        if not isinstance(table, SymbolTableSection):
            continue
        for sym in table.iter_symbols():
            if sym["st_info"]["type"] != "STT_FUNC":
                continue
            shndx = sym["st_shndx"]
            if not isinstance(shndx, int):
                continue
            section = elf.get_section(shndx)
            value = int(sym["st_value"])
            out.append({
                "name": sym.name or "",
                "value": value,
                "start": code_address(value),
                "size": int(sym["st_size"]),
                "mode": mode_for_symbol(value),
                "section_index": shndx,
                "section": section.name,
                "binding": sym["st_info"]["bind"],
                "visibility": sym["st_other"]["visibility"],
                "table": table.name,
            })
    return sorted(out, key=lambda x: (x["section_index"], x["start"], x["name"]))


def find_defined_symbol(elf: ELFFile, name: str):
    matches = [
        item for item in all_function_symbols(elf)
        if item["name"] == name and item["size"] > 0
    ]
    if len(matches) != 1:
        raise ValueError("Expected exactly one defined %s function, found %d" % (name, len(matches)))
    return matches[0]


def section_for_address(elf: ELFFile, address: int):
    for section in elf.iter_sections():
        start = int(section["sh_addr"])
        size = int(section["sh_size"])
        flags = int(section["sh_flags"])
        if size and flags & 0x4 and start <= address < start + size:
            return section
    return None


def resolve_arm_plt_entry(elf: ELFFile, address: int):
    section = section_for_address(elf, address)
    if section is None or section.name not in (".plt", ".plt.sec", ".iplt"):
        return None

    offset = address - int(section["sh_addr"])
    raw = section.data()[offset:offset + 12]
    md = Cs(CS_ARCH_ARM, CS_MODE_ARM | CS_MODE_LITTLE_ENDIAN)
    md.detail = True
    insns = list(md.disasm(raw, address, count=3))
    if len(insns) != 3:
        return {"status": "incomplete_plt_stub"}

    first, second, third = insns
    try:
        a, b, c = first.operands, second.operands, third.operands
        valid = (
            first.mnemonic.lower() == "add"
            and second.mnemonic.lower() == "add"
            and third.mnemonic.lower() == "ldr"
            and len(a) >= 3 and len(b) >= 3 and len(c) >= 2
            and first.reg_name(a[0].reg) == "ip"
            and first.reg_name(a[1].reg) == "pc"
            and second.reg_name(b[0].reg) == "ip"
            and second.reg_name(b[1].reg) == "ip"
            and third.reg_name(c[0].reg) == "pc"
            and c[1].type == CS_OP_MEM
            and third.reg_name(c[1].mem.base) == "ip"
        )
    except (AttributeError, IndexError):
        valid = False
    if not valid:
        return {"status": "unrecognized_plt_stub"}

    got = (
        address + 8
        + arm_modified_immediate(first.bytes)
        + arm_modified_immediate(second.bytes)
        + int(c[1].mem.disp)
    ) & 0xFFFFFFFF

    relocations = []
    for relsec in elf.iter_sections():
        if not isinstance(relsec, RelocationSection):
            continue
        symtab = elf.get_section(int(relsec["sh_link"]))
        for rel in relsec.iter_relocations():
            if int(rel["r_offset"]) != got:
                continue
            symidx = int(rel["r_info_sym"])
            sym = symtab.get_symbol(symidx) if symidx else None
            reltype = int(rel["r_info_type"])
            relocations.append({
                "section": relsec.name,
                "offset": "0x%x" % got,
                "type": reltype,
                "type_name": RELOCATION_NAMES.get(reltype, "R_ARM_%d" % reltype),
                "symbol_index": symidx,
                "symbol_name": sym.name if sym is not None else "",
                "symbol_value": "0x%x" % int(sym["st_value"]) if sym is not None else None,
                "symbol_section": str(sym["st_shndx"]) if sym is not None else None,
                "symbol_type": sym["st_info"]["type"] if sym is not None else None,
                "symbol_binding": sym["st_info"]["bind"] if sym is not None else None,
            })
    return {
        "status": "resolved" if len(relocations) == 1 else "unresolved_or_ambiguous",
        "section": section.name,
        "got_slot": "0x%x" % got,
        "instructions": [
            "0x%08X: %-9s %s [%s]" % (
                ins.address, ins.mnemonic, ins.op_str, ins.bytes.hex()
            ) for ins in insns
        ],
        "relocations": relocations,
    }


def read_word_or_string(elf: ELFFile, address: int):
    for section in elf.iter_sections():
        start = int(section["sh_addr"])
        size = int(section["sh_size"])
        if size and start <= address and address + 4 <= start + size:
            data = section.data()
            offset = address - start
            word = int.from_bytes(data[offset:offset + 4], "little")
            result = {
                "section": section.name,
                "word": "0x%x" % word,
                "pointed_section": None,
                "pointed_string": None,
            }
            for target_section in elf.iter_sections():
                tstart = int(target_section["sh_addr"])
                tsize = int(target_section["sh_size"])
                if not tsize or not (tstart <= word < tstart + tsize):
                    continue
                target_data = target_section.data()
                toff = word - tstart
                chunk = target_data[toff:toff + MAX_STRING_LENGTH + 1]
                end = chunk.find(b"\x00")
                if end >= 0:
                    candidate = chunk[:end]
                    if candidate and all(0x20 <= byte < 0x7f for byte in candidate):
                        result["pointed_section"] = target_section.name
                        result["pointed_string"] = candidate.decode("ascii", "replace")
                break
            return result
    return {
        "section": None,
        "word": None,
        "pointed_section": None,
        "pointed_string": None,
    }


def call_targets_symbol(call, name: str) -> bool:
    if call.get("symbol") == name:
        return True
    plt = call.get("plt")
    if not plt or plt.get("status") != "resolved":
        return False
    return any(
        relocation.get("symbol_name") == name
        for relocation in plt.get("relocations", [])
    )


def resolve_target_symbol(symbols, target, mode):
    target = code_address(target)
    exact = [s for s in symbols if s["start"] == target and s["mode"] == mode]
    if exact:
        exact.sort(key=lambda s: (s["size"] == 0, s["name"]))
        return exact[0]
    containing = [
        s for s in symbols
        if s["mode"] == mode and s["size"] > 0
        and s["start"] <= target < s["start"] + s["size"]
    ]
    if containing:
        containing.sort(key=lambda s: s["size"])
        return containing[0]
    return None


def serialize_function_symbol(symbol_info):
    """Serialize the normalized symbol dictionary without depending on ELF objects."""
    return {
        "name": symbol_info["name"],
        "value": "0x%x" % symbol_info["value"],
        "code_address": "0x%x" % symbol_info["start"],
        "size": symbol_info["size"],
        "mode": symbol_info["mode"],
        "section": symbol_info["section"],
        "binding": symbol_info["binding"],
        "visibility": symbol_info["visibility"],
        "table": symbol_info["table"],
    }


def disassemble_function(elf: ELFFile, sym, symbols):
    section = elf.get_section(sym["section_index"])
    if section.name != ".text":
        raise ValueError("%s is unexpectedly in %s" % (sym["name"], section.name))
    start = sym["start"]
    size = sym["size"]
    offset = start - int(section["sh_addr"])
    data = section.data()
    if size <= 0 or offset < 0 or offset + size > len(data):
        raise ValueError("%s symbol range is invalid" % sym["name"])

    mode_flag = CS_MODE_THUMB if sym["mode"] == "Thumb" else CS_MODE_ARM
    md = Cs(CS_ARCH_ARM, mode_flag | CS_MODE_LITTLE_ENDIAN)
    md.detail = True
    rows = []
    for ins in md.disasm(data[offset:offset + size], start):
        direct_calls = []
        indirect_call = None
        literals = []
        for op in ins.operands:
            if op.type == CS_OP_IMM and ins.mnemonic.lower() in ("bl", "blx"):
                direct_calls.append(int(op.imm) & 0xFFFFFFFF)
            elif ins.mnemonic.lower() == "blx" and op.type != CS_OP_IMM:
                indirect_call = ins.op_str
            elif op.type == CS_OP_MEM and op.mem.base == ARM_REG_PC:
                literals.append(literal_address(ins.address, int(op.mem.disp), sym["mode"]))
        rows.append({
            "address": ins.address,
            "size": ins.size,
            "bytes": ins.bytes.hex(),
            "mnemonic": ins.mnemonic,
            "operands": ins.op_str,
            "direct_calls": [
                {
                    "target": "0x%x" % target,
                    "mode": mode_for_call(ins.mnemonic, sym["mode"]),
                } for target in direct_calls
            ],
            "indirect_call": indirect_call,
            "supervisor_call": ins.mnemonic.lower() in ("svc", "swi"),
            "literals": ["0x%x" % address for address in literals],
        })
    calls = []
    for row in rows:
        for call in row["direct_calls"]:
            target = int(call["target"], 16)
            target_mode = call["mode"]
            target_section = section_for_address(elf, code_address(target))
            target_symbol = resolve_target_symbol(symbols, target, target_mode)
            plt = resolve_arm_plt_entry(elf, code_address(target)) if target_section and target_section.name.startswith(".plt") else None
            calls.append({
                "instruction": "0x%x" % row["address"],
                "target": call["target"],
                "mode": target_mode,
                "target_section": target_section.name if target_section else None,
                "symbol": target_symbol["name"] if target_symbol else None,
                "plt": plt,
            })

    literal_rows = []
    for row in rows:
        for address_text in row["literals"]:
            address = int(address_text, 16)
            literal_rows.append({
                "instruction": "0x%x" % row["address"],
                "address": address_text,
                **read_word_or_string(elf, address),
            })

    imported = []
    dynsym = elf.get_section_by_name(".dynsym")
    if dynsym:
        for dyn_symbol in dynsym.iter_symbols():
            if dyn_symbol.name and str(dyn_symbol["st_shndx"]) == "SHN_UNDEF":
                imported.append(dyn_symbol.name)

    return {
        "symbol": serialize_function_symbol(sym),
        "instructions": [
            "0x%08X: %-9s %s [%s]" % (
                row["address"], row["mnemonic"], row["operands"], row["bytes"]
            ) for row in rows
        ],
        "instruction_rows": rows,
        "calls": calls,
        "indirect_calls": [
            {"instruction": "0x%x" % row["address"], "operands": row["indirect_call"]}
            for row in rows if row["indirect_call"]
        ],
        "supervisor_calls": [
            {"instruction": "0x%x" % row["address"], "mnemonic": row["mnemonic"], "operands": row["operands"]}
            for row in rows if row["supervisor_call"]
        ],
        "literal_references": literal_rows,
        "undefined_dynamic_symbols": sorted(set(imported)),
        "decoded_instruction_count": len(rows),
        "boundary": "complete_symbol_size",
    }


def analyze(root: Path, key: str):
    label, expected_size, expected_hash = EXPECTED[key]
    path = root / Path(RELATIVE_PATH)
    if not path.is_file():
        raise ValueError("%s missing: %s" % (label, path))
    raw = path.read_bytes()
    if len(raw) != expected_size or sha256(raw) != expected_hash:
        raise ValueError("%s libbackup.so identity mismatch" % label)
    elf = ELFFile(io.BytesIO(raw))
    if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM" or elf["e_type"] != "ET_DYN":
        raise ValueError("%s library is not ARM ELF32 ET_DYN" % label)

    symbols = all_function_symbols(elf)
    target = find_defined_symbol(elf, TARGET_NAME)
    function = disassemble_function(elf, target, symbols)

    wrappers = {}
    for name in ("Backup_read", "Backup_write"):
        wrapper = find_defined_symbol(elf, name)
        wrapper_trace = disassemble_function(elf, wrapper, symbols)
        wrappers[name] = {
            "symbol": {
                "name": wrapper["name"],
                "value": "0x%x" % wrapper["value"],
                "code_address": "0x%x" % wrapper["start"],
                "size": wrapper["size"],
                "mode": wrapper["mode"],
            },
            "calls": [
                call for call in wrapper_trace["calls"]
                if call_targets_symbol(call, TARGET_NAME)
            ],
        }

    needed = []
    dynamic = elf.get_section_by_name(".dynamic")
    if dynamic:
        for tag in dynamic.iter_tags():
            if tag.entry.d_tag == "DT_NEEDED":
                needed.append(tag.needed)

    return {
        "label": label,
        "path": RELATIVE_PATH,
        "size": len(raw),
        "sha256": sha256(raw),
        "needed_libraries": needed,
        "target_function": function,
        "wrappers": wrappers,
    }


def make_md(report):
    lines = [
        "# A7 / A7 II backup_sync_msg implementation trace",
        "",
        "Read-only ARM ELF function disassembly. No firmware files are modified or included.",
        "",
        "Tool SHA-256: %s." % report["tool"]["sha256"],
        "",
    ]
    for key in ("a7", "a7ii"):
        model = report[key]
        function = model["target_function"]
        symbol = function["symbol"]
        lines += [
            "## %s" % model["label"],
            "",
            "- Library: %s; %d bytes; SHA-256 %s." % (
                model["path"], model["size"], model["sha256"]
            ),
            "- Dependencies: %s." % ", ".join(model["needed_libraries"]),
            "- Function: %s at %s, %d bytes, %s, section %s." % (
                symbol["name"], symbol["code_address"], symbol["size"],
                symbol["mode"], symbol["section"]
            ),
            "",
            "### backup_sync_msg disassembly",
            "",
            "~~~asm",
            *function["instructions"],
            "~~~",
            "",
            "### Direct calls",
            "",
        ]
        for call in function["calls"]:
            lines.append(
                "- %s -> %s (%s, section %s, symbol %s)." % (
                    call["instruction"], call["target"], call["mode"],
                    call["target_section"] or "unmapped", call["symbol"] or "unresolved"
                )
            )
            if call["plt"]:
                plt = call["plt"]
                lines.append(
                    "  - PLT: %s; GOT %s; relocations: %s." % (
                        plt["status"], plt.get("got_slot", "unknown"),
                        ", ".join(
                            "%s:%s" % (r["type_name"], r["symbol_name"])
                            for r in plt.get("relocations", [])
                        ) or "none"
                    )
                )
        if not function["calls"]:
            lines.append("- No direct calls decoded.")
        lines += ["", "### Indirect calls", ""]
        lines += [
            "- %s: %s." % (item["instruction"], item["operands"])
            for item in function["indirect_calls"]
        ] or ["- None identified."]
        lines += ["", "### Supervisor calls", ""]
        lines += [
            "- %s: %s %s." % (item["instruction"], item["mnemonic"], item["operands"])
            for item in function["supervisor_calls"]
        ] or ["- None identified."]
        lines += ["", "### PC-relative literal references", ""]
        lines += [
            "- %s -> %s: word %s, section %s, pointed string %s." % (
                item["instruction"], item["address"], item["word"] or "unavailable",
                item["section"] or "unmapped", item["pointed_string"] or "none"
            )
            for item in function["literal_references"]
        ] or ["- None identified."]
        lines += ["", "### Wrapper linkage", ""]
        for name, wrapper in model["wrappers"].items():
            lines.append(
                "- %s at %s calls %s via %d matching direct call(s)." % (
                    name, wrapper["symbol"]["code_address"], TARGET_NAME, len(wrapper["calls"])
                )
            )
        lines += [
            "",
            "### Undefined dynamic symbols",
            "",
            ", ".join(function["undefined_dynamic_symbols"]) or "None listed.",
            "",
        ]
    lines += [
        "## Interpretation limits",
        "",
        "- Function disassembly establishes the static body and direct references, not runtime reachability.",
        "- Indirect calls require separate vtable/register provenance before assigning a destination.",
        "- Register constants and message fields are reported as observed values; protocol semantics are not inferred without corroborating callers or receivers.",
        "- No autofocus algorithm, kernel effect, or camera runtime behaviour is inferred.",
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
            "analysis": "backup_sync_msg implementation trace",
            "tool": {
                "name": Path(__file__).name,
                "version": "1.0.0",
                "sha256": sha256(Path(__file__).read_bytes()),
            },
            "a7": analyze(args.a7_dev_root, "a7"),
            "a7ii": analyze(args.a7ii_dev_root, "a7ii"),
        }
        prefix = args.output_prefix.expanduser().resolve()
        prefix.parent.mkdir(parents=True, exist_ok=True)
        json_path = prefix.with_suffix(".json")
        md_path = prefix.with_suffix(".md")
        json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        md_path.write_text(make_md(report), encoding="utf-8")
    except (OSError, ValueError, KeyError, TypeError) as error:
        print("ERROR: %s" % error)
        print("TRACEBACK:")
        traceback.print_exc()
        return 2

    print("backup_sync_msg trace complete.")
    print("Tool SHA256=%s" % report["tool"]["sha256"])
    for key in ("a7", "a7ii"):
        model = report[key]
        function = model["target_function"]
        symbol = function["symbol"]
        print("%s: %s at %s (%d bytes, %s)" % (
            model["label"], symbol["name"], symbol["code_address"],
            symbol["size"], symbol["mode"]
        ))
        for line in function["instructions"]:
            print("  " + line)
        print("  direct calls:")
        for call in function["calls"]:
            print("    %s -> %s (%s; %s; %s)" % (
                call["instruction"], call["target"], call["mode"],
                call["target_section"], call["symbol"]
            ))
            if call["plt"]:
                print("      GOT=%s; relocations=%s" % (
                    call["plt"].get("got_slot"),
                    ", ".join(
                        "%s:%s" % (r["type_name"], r["symbol_name"])
                        for r in call["plt"].get("relocations", [])
                    )
                ))
        print("  indirect calls: %s" % len(function["indirect_calls"]))
        print("  supervisor calls: %s" % len(function["supervisor_calls"]))
        print("  literals: %s" % len(function["literal_references"]))
    print("JSON: %s" % json_path)
    print("Markdown: %s" % md_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
