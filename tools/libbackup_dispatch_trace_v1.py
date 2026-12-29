#!/usr/bin/env python3
"""Read-only trace of libbackup Backup_read/Backup_write dispatch helpers."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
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
WRAPPER_NAMES = ("Backup_read", "Backup_write")
MAX_FALLBACK_BYTES = 0x100
MAX_INSTRUCTIONS = 96


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def code_address(value: int) -> int:
    return value & ~1


def symbol_mode(value: int) -> str:
    return "Thumb" if value & 1 else "ARM"


def literal_address(address: int, displacement: int, mode: str) -> int:
    if mode == "Thumb":
        return (((address + 4) & ~3) + displacement) & 0xFFFFFFFF
    return (address + 8 + displacement) & 0xFFFFFFFF


def target_mode_for_call(mnemonic: str, caller_mode: str) -> str:
    if mnemonic.lower() == "blx":
        return "ARM" if caller_mode == "Thumb" else "Thumb"
    return caller_mode


def is_return_instruction(ins) -> bool:
    if ins.group(CS_GRP_RET):
        return True
    mnemonic = ins.mnemonic.lower()
    operands = ins.op_str.replace(" ", "").lower()
    if mnemonic == "bx" and operands == "lr":
        return True
    if mnemonic == "mov" and operands == "pc,lr":
        return True
    if mnemonic.startswith("pop") and "pc" in operands:
        return True
    if mnemonic.startswith("ldm") and "pc" in operands:
        return True
    return False


def section_for_address(elf: ELFFile, address: int, size: int = 1):
    for section in elf.iter_sections():
        start = int(section["sh_addr"])
        length = int(section["sh_size"])
        flags = int(section["sh_flags"])
        executable = bool(flags & 0x4)
        if executable and length and start <= address and address + size <= start + length:
            return section
    return None


def get_section_index(elf: ELFFile, wanted):
    wanted_addr = int(wanted["sh_addr"])
    wanted_offset = int(wanted["sh_offset"])
    for index, section in enumerate(elf.iter_sections()):
        if (
            section.name == wanted.name
            and int(section["sh_addr"]) == wanted_addr
            and int(section["sh_offset"]) == wanted_offset
        ):
            return index
    raise ValueError("Could not resolve ELF section index")


def collect_function_symbols(elf: ELFFile):
    symbols = []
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
            start = code_address(value)
            symbols.append({
                "name": sym.name or "",
                "value": value,
                "start": start,
                "size": int(sym["st_size"]),
                "mode": symbol_mode(value),
                "section": section.name,
                "section_index": shndx,
                "table": table.name,
            })
    return sorted(symbols, key=lambda x: (x["section_index"], x["start"], x["name"]))


def find_symbol_for_target(symbols, target: int, section_index: int):
    same_section = [
        s for s in symbols
        if s["section_index"] == section_index
    ]
    exact = [s for s in same_section if s["start"] == target]
    if exact:
        return exact, "exact_start"
    containing = [
        s for s in same_section
        if s["size"] > 0 and s["start"] <= target < s["start"] + s["size"]
    ]
    if containing:
        containing.sort(key=lambda s: s["size"])
        return containing[:1], "containing_symbol"
    return [], "no_symbol_match"


def nearest_symbols(symbols, section_index: int, target: int, radius: int = 0x80):
    nearby = [
        s for s in symbols
        if s["section_index"] == section_index and abs(s["start"] - target) <= radius
    ]
    nearby.sort(key=lambda s: abs(s["start"] - target))
    return nearby[:12]


def arm_modified_immediate(instruction_bytes: bytes):
    """Decode ARM data-processing modified immediate (imm8 ROR (2 * rotate))."""
    if len(instruction_bytes) != 4:
        raise ValueError("ARM instruction must be exactly four bytes")
    word = int.from_bytes(instruction_bytes, "little")
    if ((word >> 25) & 0x7) != 0x1:
        raise ValueError("Instruction does not use ARM modified-immediate encoding")
    imm8 = word & 0xFF
    rotate_field = (word >> 8) & 0xF
    rotate_bits = rotate_field * 2
    if rotate_bits:
        immediate = (
            (imm8 >> rotate_bits) | (imm8 << (32 - rotate_bits))
        ) & 0xFFFFFFFF
    else:
        immediate = imm8
    return immediate, rotate_field, rotate_bits


def arm_plt_got_slot(address: int, add_pc_imm: int, add_ip_imm: int, ldr_disp: int) -> int:
    """Resolve the GOT effective address for this ARM PLT sequence."""
    return (address + 8 + add_pc_imm + add_ip_imm + ldr_disp) & 0xFFFFFFFF


def resolve_arm_plt_entry(elf: ELFFile, address: int):
    section = section_for_address(elf, address)
    if section is None or section.name not in (".plt", ".plt.sec", ".iplt"):
        return None

    section_start = int(section["sh_addr"])
    section_offset = address - section_start
    raw = section.data()[section_offset:section_offset + 12]
    md = Cs(CS_ARCH_ARM, CS_MODE_ARM | CS_MODE_LITTLE_ENDIAN)
    md.detail = True
    instructions = list(md.disasm(raw, address, count=3))
    if len(instructions) != 3:
        return {
            "status": "incomplete_plt_stub",
            "section": section.name,
            "instructions": [
                "0x%08X: %-9s %s [%s]" % (
                    ins.address, ins.mnemonic, ins.op_str, ins.bytes.hex()
                ) for ins in instructions
            ],
        }

    first, second, third = instructions
    try:
        first_ops = first.operands
        second_ops = second.operands
        third_ops = third.operands
        valid = (
            first.mnemonic.lower() == "add"
            and second.mnemonic.lower() == "add"
            and third.mnemonic.lower() == "ldr"
            and len(first_ops) >= 3
            and len(second_ops) >= 3
            and len(third_ops) >= 2
            and first.reg_name(first_ops[0].reg) == "ip"
            and first.reg_name(first_ops[1].reg) == "pc"
            and first_ops[2].type == CS_OP_IMM
            and second.reg_name(second_ops[0].reg) == "ip"
            and second.reg_name(second_ops[1].reg) == "ip"
            and second_ops[2].type == CS_OP_IMM
            and third.reg_name(third_ops[0].reg) == "pc"
            and third_ops[1].type == CS_OP_MEM
            and third.reg_name(third_ops[1].mem.base) == "ip"
        )
    except (AttributeError, IndexError):
        valid = False

    instruction_text = [
        "0x%08X: %-9s %s [%s]" % (
            ins.address, ins.mnemonic, ins.op_str, ins.bytes.hex()
        ) for ins in instructions
    ]
    if not valid:
        return {
            "status": "unrecognized_plt_stub",
            "section": section.name,
            "instructions": instruction_text,
        }

    pc_base = address + 8
    add_pc, rotate_field, rotate_bits = arm_modified_immediate(first.bytes)
    add_ip = int(second_ops[2].imm)
    ldr_disp = int(third_ops[1].mem.disp)
    got_slot = arm_plt_got_slot(address, add_pc, add_ip, ldr_disp)

    relocations = []
    for rel_section in elf.iter_sections():
        if not isinstance(rel_section, RelocationSection):
            continue
        linked_symbols = elf.get_section(int(rel_section["sh_link"]))
        for relocation in rel_section.iter_relocations():
            if int(relocation["r_offset"]) != got_slot:
                continue
            symbol_index = int(relocation["r_info_sym"])
            symbol = linked_symbols.get_symbol(symbol_index) if symbol_index else None
            relocations.append({
                "relocation_section": rel_section.name,
                "relocation_type": int(relocation["r_info_type"]),
                "relocation_offset": "0x%x" % int(relocation["r_offset"]),
                "symbol_index": symbol_index,
                "symbol_name": symbol.name if symbol is not None else "",
                "symbol_value": (
                    "0x%x" % int(symbol["st_value"]) if symbol is not None else None
                ),
                "symbol_section_index": (
                    str(symbol["st_shndx"]) if symbol is not None else None
                ),
                "symbol_type": (
                    symbol["st_info"]["type"] if symbol is not None else None
                ),
                "symbol_binding": (
                    symbol["st_info"]["bind"] if symbol is not None else None
                ),
            })

    return {
        "status": "plt_stub_resolved" if relocations else "plt_stub_unresolved",
        "section": section.name,
        "instructions": instruction_text,
        "got_slot": "0x%x" % got_slot,
        "calculation": {
            "instruction_pc_base": "0x%x" % pc_base,
            "add_pc_immediate": "0x%x" % add_pc,
            "add_pc_rotation_field": rotate_field,
            "add_pc_rotation_bits": rotate_bits,
            "add_ip_immediate": "0x%x" % add_ip,
            "ldr_displacement": "0x%x" % ldr_disp,
        },
        "relocations": relocations,
    }


def disassemble_region(elf: ELFFile, address: int, mode: str, symbols):
    section = section_for_address(elf, address)
    if section is None:
        return {
            "status": "target_not_in_executable_section",
            "instructions": [],
            "calls": [],
            "literal_details": [],
        }

    if section.name in (".plt", ".plt.sec", ".iplt"):
        plt = resolve_arm_plt_entry(elf, address)
        return {
            "status": plt["status"] if plt else "unresolved_plt_entry",
            "section": section.name,
            "address": "0x%x" % address,
            "mode": mode,
            "symbol": None,
            "window_bytes": 12,
            "boundary": "single_plt_stub",
            "instructions": plt.get("instructions", []) if plt else [],
            "instruction_rows": [],
            "calls": [],
            "indirect_calls": [],
            "system_calls": [],
            "literal_details": [],
            "plt_resolution": plt,
        }

    section_start = int(section["sh_addr"])
    section_end = section_start + int(section["sh_size"])
    section_index = get_section_index(elf, section)
    matches, match_kind = find_symbol_for_target(symbols, address, section_index)
    symbol = matches[0] if matches else None

    if symbol and symbol["size"] > 0:
        symbol_end = symbol["start"] + symbol["size"]
        byte_count = min(symbol_end - address, section_end - address)
        boundary = "function_symbol_size"
    else:
        later = [
            s["start"] for s in symbols
            if s["section_index"] == section_index and s["start"] > address
        ]
        next_start = min(later) if later else section_end
        byte_count = min(MAX_FALLBACK_BYTES, next_start - address, section_end - address)
        boundary = "next_symbol_or_0x100_byte_limit"
    if byte_count <= 0:
        return {
            "status": "empty_code_window",
            "instructions": [],
            "calls": [],
            "literal_details": [],
        }

    offset = address - section_start
    raw = section.data()[offset:offset + byte_count]
    mode_flag = CS_MODE_THUMB if mode == "Thumb" else CS_MODE_ARM
    md = Cs(CS_ARCH_ARM, mode_flag | CS_MODE_LITTLE_ENDIAN)
    md.detail = True

    rows = []
    for ins in md.disasm(raw, address, count=MAX_INSTRUCTIONS):
        calls = []
        indirect_call = None
        literals = []
        for op in ins.operands:
            if op.type == CS_OP_IMM and ins.mnemonic.lower() in ("bl", "blx"):
                calls.append(int(op.imm) & 0xFFFFFFFF)
            elif ins.mnemonic.lower() == "blx" and op.type != CS_OP_IMM:
                indirect_call = ins.op_str
            elif op.type == CS_OP_MEM and op.mem.base == ARM_REG_PC:
                literals.append(literal_address(ins.address, int(op.mem.disp), mode))
        rows.append({
            "address": ins.address,
            "size": ins.size,
            "bytes": ins.bytes.hex(),
            "mnemonic": ins.mnemonic,
            "operands": ins.op_str,
            "calls": [
                {
                    "address": "0x%x" % target,
                    "mode": target_mode_for_call(ins.mnemonic, mode),
                }
                for target in calls
            ],
            "indirect_call": indirect_call,
            "system_call": ins.mnemonic.lower() in ("svc", "swi"),
            "literals": ["0x%x" % target for target in literals],
        })
        if is_return_instruction(ins):
            boundary = "return_instruction"
            break

    literal_details = []
    calls_out = []
    indirect_calls_out = []
    system_calls_out = []
    for row in rows:
        for literal in row["literals"]:
            lit_address = int(literal, 16)
            lit_section = None
            lit_word = None
            for candidate in elf.iter_sections():
                start = int(candidate["sh_addr"])
                length = int(candidate["sh_size"])
                if length and start <= lit_address and lit_address + 4 <= start + length:
                    data = candidate.data()
                    off = lit_address - start
                    lit_section = candidate.name
                    lit_word = int.from_bytes(data[off:off + 4], "little")
                    break
            literal_details.append({
                "instruction": "0x%x" % row["address"],
                "address": literal,
                "section": lit_section,
                "word": "0x%x" % lit_word if lit_word is not None else None,
            })
        for call in row["calls"]:
            target = int(call["address"], 16)
            target_section = section_for_address(elf, target)
            calls_out.append({
                "instruction": "0x%x" % row["address"],
                "target": call["address"],
                "target_mode": call["mode"],
                "target_section": target_section.name if target_section else None,
            })
        if row.get("indirect_call"):
            indirect_calls_out.append({
                "instruction": "0x%x" % row["address"],
                "operands": row["indirect_call"],
            })
        if row.get("system_call"):
            system_calls_out.append({
                "instruction": "0x%x" % row["address"],
                "mnemonic": row["mnemonic"],
                "operands": row["operands"],
            })

    symbol_data = None
    if symbol:
        symbol_data = {
            "name": symbol["name"],
            "value": "0x%x" % symbol["value"],
            "start": "0x%x" % symbol["start"],
            "size": symbol["size"],
            "mode": symbol["mode"],
            "section": symbol["section"],
            "table": symbol["table"],
            "match": match_kind,
        }

    return {
        "status": "decoded" if rows else "no_instructions_decoded",
        "section": section.name,
        "address": "0x%x" % address,
        "mode": mode,
        "symbol": symbol_data,
        "nearby_symbols": [
            {
                "name": s["name"],
                "start": "0x%x" % s["start"],
                "size": s["size"],
                "mode": s["mode"],
                "table": s["table"],
            }
            for s in nearest_symbols(symbols, section_index, address)
        ],
        "window_bytes": byte_count,
        "boundary": boundary,
        "instructions": [
            "0x%08X: %-9s %s [%s]" % (
                row["address"], row["mnemonic"], row["operands"], row["bytes"]
            )
            for row in rows
        ],
        "instruction_rows": rows,
        "calls": calls_out,
        "indirect_calls": indirect_calls_out,
        "system_calls": system_calls_out,
        "literal_details": literal_details,
        "plt_resolution": None,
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
        raise ValueError("%s libbackup.so is not ARM ELF32 ET_DYN" % label)

    symbols = collect_function_symbols(elf)
    wrapper_symbols = {}
    for name in WRAPPER_NAMES:
        candidates = [
            s for s in symbols
            if s["name"] == name and s["size"] > 0 and s["section"] == ".text"
        ]
        if len(candidates) != 1:
            raise ValueError("%s expected one defined %s function" % (label, name))
        wrapper_symbols[name] = candidates[0]

    wrappers = {}
    helper_targets = {}
    for name, sym in wrapper_symbols.items():
        wrapper = disassemble_region(
            elf, sym["start"], sym["mode"], symbols
        )
        wrapper["symbol"] = {
            "name": sym["name"],
            "value": "0x%x" % sym["value"],
            "start": "0x%x" % sym["start"],
            "size": sym["size"],
            "mode": sym["mode"],
        }
        wrappers[name] = wrapper
        for call in wrapper["calls"]:
            key_target = (call["target"], call["target_mode"])
            helper_targets[key_target] = True

    helpers = []
    for target_text, mode in sorted(helper_targets, key=lambda x: int(x[0], 16)):
        target = int(target_text, 16)
        helpers.append(disassemble_region(elf, target, mode, symbols))

    needed = []
    dyn = elf.get_section_by_name(".dynamic")
    if dyn:
        for tag in dyn.iter_tags():
            if tag.entry.d_tag == "DT_NEEDED":
                needed.append(tag.needed)

    return {
        "label": label,
        "path": RELATIVE_PATH,
        "size": len(raw),
        "sha256": sha256(raw),
        "needed_libraries": needed,
        "wrappers": wrappers,
        "helpers": helpers,
    }


def make_md(report):
    lines = [
        "# A7 / A7 II libbackup dispatch trace",
        "",
        "Read-only ARM ELF tracing of the internal helper called by Backup_read and Backup_write.",
        "Firmware files are not modified or included in this report.",
        "",
        "Tool SHA-256: %s." % report["tool"]["sha256"],
        "",
    ]
    for key in ("a7", "a7ii"):
        model = report[key]
        lines += [
            "## %s" % model["label"],
            "",
            "- File size: %d bytes; SHA-256: %s." % (model["size"], model["sha256"]),
            "- Dependencies: %s." % ", ".join(model["needed_libraries"]),
            "",
        ]
        for name in WRAPPER_NAMES:
            wrapper = model["wrappers"][name]
            lines += [
                "### %s wrapper" % name,
                "",
                "- Symbol: %s at %s; %d bytes; %s." % (
                    wrapper["symbol"]["name"], wrapper["symbol"]["start"],
                    wrapper["symbol"]["size"], wrapper["symbol"]["mode"]
                ),
                "",
                "~~~asm",
                *wrapper["instructions"],
                "~~~",
                "",
                "Calls:",
            ]
            lines += [
                "- %s -> %s (%s; section %s)." % (
                    call["instruction"], call["target"], call["target_mode"],
                    call["target_section"] or "unmapped"
                )
                for call in wrapper["calls"]
            ] or ["- No direct calls decoded."]
            lines.append("")
        for idx, helper in enumerate(model["helpers"], start=1):
            is_plt = helper.get("section") in (".plt", ".plt.sec", ".iplt")
            heading = "PLT entry" if is_plt else "Internal helper"
            lines += [
                "### %s %d: %s (%s)" % (
                    heading, idx, helper.get("address", "unknown"), helper.get("mode", "unknown")
                ),
                "",
                "- Decode status: %s; section: %s; boundary: %s." % (
                    helper["status"], helper.get("section", "none"), helper.get("boundary", "none")
                ),
            ]
            if is_plt and helper.get("plt_resolution"):
                resolution = helper["plt_resolution"]
                lines.append("- GOT slot: %s." % resolution.get("got_slot", "unresolved"))
                for relocation in resolution.get("relocations", []):
                    lines.append(
                        "- Relocation: %s type %s resolves symbol %s (index %s)." % (
                            relocation["relocation_section"],
                            relocation["relocation_type"],
                            relocation["symbol_name"] or "(unnamed)",
                            relocation["symbol_index"],
                        )
                    )
            if is_plt:
                lines.append("- This is a PLT trampoline, not a standalone function body.")
            elif helper.get("symbol"):
                sym = helper["symbol"]
                lines.append(
                    "- Function symbol: %s at %s; %d bytes; matched by %s." % (
                        sym["name"] or "(unnamed)", sym["start"], sym["size"], sym["match"]
                    )
                )
            else:
                lines.append("- No exact or containing function symbol was identified.")
            lines += ["", "~~~asm", *helper.get("instructions", []), "~~~", "", "Direct calls:"]
            lines += [
                "- %s -> %s (%s; section %s)." % (
                    call["instruction"], call["target"], call["target_mode"],
                    call["target_section"] or "unmapped"
                )
                for call in helper.get("calls", [])
            ] or ["- No direct calls decoded."]
            lines += ["", "Indirect calls:"]
            lines += [
                "- %s: %s" % (call["instruction"], call["operands"])
                for call in helper.get("indirect_calls", [])
            ] or ["- None identified."]
            lines += ["", "Supervisor calls:"]
            lines += [
                "- %s: %s %s" % (
                    call["instruction"], call["mnemonic"], call["operands"]
                )
                for call in helper.get("system_calls", [])
            ] or ["- None identified."]
            lines += ["", "PC-relative literals:"]
            lines += [
                "- %s -> %s (%s), word=%s" % (
                    item["instruction"], item["address"], item["section"], item["word"]
                )
                for item in helper.get("literal_details", [])
            ] or ["- None identified."]
            lines.append("")
    lines += [
        "## Interpretation limits",
        "",
        "- Direct-call targets and function symbols are static ELF evidence; they do not prove runtime invocation.",
        "- A bounded decode without a reliable function symbol is not a complete function boundary.",
        "- Literal words are reported as raw values; they are not assigned semantic names without corroboration.",
        "- No runtime behaviour, kernel action, or autofocus effect is inferred.",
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
            "analysis": "libbackup internal dispatch helper trace",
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
        return 2

    print("libbackup dispatch trace complete.")
    print("Tool SHA256=%s" % report["tool"]["sha256"])
    for key in ("a7", "a7ii"):
        model = report[key]
        print("%s: %s (%d bytes, %s)" % (
            model["label"], model["path"], model["size"], model["sha256"]
        ))
        for name in WRAPPER_NAMES:
            wrapper = model["wrappers"][name]
            print("  %s: %s" % (name, wrapper["symbol"]["start"]))
            for call in wrapper["calls"]:
                print("    calls %s (%s)" % (call["target"], call["target_mode"]))
        for helper in model["helpers"]:
            print("  helper %s (%s): %s" % (
                helper.get("address"), helper.get("mode"), helper.get("status")
            ))
            if helper.get("plt_resolution"):
                resolution = helper["plt_resolution"]
                print("    GOT slot=%s" % resolution.get("got_slot"))
                for relocation in resolution.get("relocations", []):
                    print("    relocation=%s type=%s symbol=%s" % (
                        relocation["relocation_section"],
                        relocation["relocation_type"],
                        relocation["symbol_name"],
                    ))
            if helper.get("symbol"):
                print("    symbol=%s size=%s" % (
                    helper["symbol"]["name"], helper["symbol"]["size"]
                ))
            for line in helper.get("instructions", []):
                print("    " + line)
    print("JSON: %s" % json_path)
    print("Markdown: %s" % md_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
