#!/usr/bin/env python3
"""Read-only differential analysis of Sony A7 and A7 II ARM ELF AF code."""
from __future__ import annotations

import argparse
import difflib
import hashlib
import io
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

from capstone import (
    Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB,
    CS_MODE_LITTLE_ENDIAN, CS_MODE_BIG_ENDIAN, CS_OP_IMM, CS_OP_MEM, CS_OP_REG,
)
from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection
from elftools.elf.sections import SymbolTableSection

LIBRARY_PATTERNS = {
    "libObj.so": re.compile(
        r"CmnViewFocus|FocusArea|FocusMode|FocusPosition|FocusMagnification|"
        r"PhaseDetect|AutoFocus|Autofocus|isPhaseDifferenceAutoFocusMode|getAutoFocusSetVal", re.I),
    "libScalarDaemon.so": re.compile(
        r"AutoFocus|Autofocus|FocusArea|FocusMode|FocusPosition|focusStart|focusStop|"
        r"afStart|afStop|bracketAF|PhaseDetect|SystemEventIssuerCamera|"
        r"CameraEventFocus|CameraEventAutoFocus|CommandProcessorCamera", re.I),
    "libInfraLensCommunicator.so": re.compile(r"Lens|Focus|AutoFocus|autofocus|(?:^|_)AF(?:_|$)", re.I),
    "libsencore.so": re.compile(r"Lens|Focus|AutoFocus|autofocus|(?:^|_)AF(?:_|$)", re.I),
}
CORE_LIBRARIES = ("libObj.so", "libScalarDaemon.so")
CONST_OPS = {
    "mov", "movs", "mov.w", "movw", "movt", "cmp", "cmp.w", "cmn",
    "add", "add.w", "adds", "sub", "sub.w", "subs", "and", "orr",
    "eor", "tst", "ubfx", "sbfx", "lsl", "lsls", "lsr", "lsrs", "bfi", "bic",
}
BRANCH_OPS = {"b", "b.w", "b.n", "bl", "blx", "bx", "cbz", "cbnz"}
CONDITIONAL_BRANCHES = re.compile(
    r"^(?:beq|bne|bcs|bhs|bcc|blo|bmi|bpl|bvs|bvc|bhi|bls|bge|blt|bgt|ble|bal|bnv)(?:\.w)?$"
)


def is_direct_branch(mnemonic: str) -> bool:
    return mnemonic in BRANCH_OPS or bool(CONDITIONAL_BRANCHES.fullmatch(mnemonic))


def relocation_symbol(elf: ELFFile, section: RelocationSection, relocation: Any) -> str:
    table = elf.get_section(section["sh_link"])
    index = int(relocation["r_info_sym"])
    if isinstance(table, SymbolTableSection) and index < table.num_symbols():
        return table.get_symbol(index).name
    return ""


def read_symbols(elf: ELFFile):
    rows, addresses, seen = [], {}, set()
    for section in elf.iter_sections():
        if not isinstance(section, SymbolTableSection):
            continue
        for symbol in section.iter_symbols():
            shndx = symbol["st_shndx"]
            defined = shndx not in ("SHN_UNDEF", 0)
            section_name = ""
            if defined and isinstance(shndx, int) and shndx < elf.num_sections():
                section_name = elf.get_section(shndx).name
            value = int(symbol["st_value"])
            row = {
                "name": symbol.name, "value": value, "address": value & ~1,
                "size": int(symbol["st_size"]), "type": symbol["st_info"]["type"],
                "defined": defined, "section": section_name,
            }
            key = tuple(row.items())
            if key not in seen:
                seen.add(key)
                rows.append(row)
            if defined and symbol.name:
                addresses.setdefault(value & ~1, []).append(symbol.name)
    return rows, addresses


def function_index(symbols):
    result = {}
    for symbol in symbols:
        if not symbol["defined"] or symbol["type"] != "STT_FUNC":
            continue
        if not symbol["name"] or not symbol["size"]:
            continue
        previous = result.get(symbol["name"])
        if previous is None or symbol["size"] > previous["size"]:
            result[symbol["name"]] = symbol
    return result


def make_plt_map(elf: ELFFile):
    got_names = {}
    for section in elf.iter_sections():
        if isinstance(section, RelocationSection) and ".plt" in section.name:
            for relocation in section.iter_relocations():
                got_names[int(relocation["r_offset"])] = relocation_symbol(elf, section, relocation)
    endian = CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    result = {}
    for section in elf.iter_sections():
        if section.name not in (".plt", ".plt.sec", ".iplt"):
            continue
        decoder = Cs(CS_ARCH_ARM, CS_MODE_ARM | endian)
        decoder.detail = True
        decoded = {ins.address: ins for ins in decoder.disasm(section.data(), int(section["sh_addr"]))}
        for address, first in decoded.items():
            second, third = decoded.get(address + 4), decoded.get(address + 8)
            if not second or not third:
                continue
            if (first.mnemonic, second.mnemonic, third.mnemonic) != ("add", "add", "ldr"):
                continue
            if len(first.operands) < 3 or len(second.operands) < 3 or len(third.operands) < 2:
                continue
            a, b, c = first.operands[:3]
            d, e, f = second.operands[:3]
            g, h = third.operands[:2]
            if not (a.type == b.type == d.type == e.type == g.type == CS_OP_REG):
                continue
            if c.type != CS_OP_IMM or f.type != CS_OP_IMM or h.type != CS_OP_MEM:
                continue
            regs = (
                first.reg_name(a.reg), first.reg_name(b.reg),
                second.reg_name(d.reg), second.reg_name(e.reg),
                third.reg_name(g.reg), third.reg_name(h.mem.base),
            )
            if regs != ("ip", "pc", "ip", "ip", "pc", "ip"):
                continue
            slot = (address + 8 + int(c.imm) + int(f.imm) + int(h.mem.disp)) & 0xFFFFFFFF
            name = got_names.get(slot)
            if name:
                result[address] = {"got": slot, "name": name}
    return result


def executable_section(elf: ELFFile, address: int):
    for section in elf.iter_sections():
        start, size = int(section["sh_addr"]), int(section["sh_size"])
        if start <= address < start + size and int(section["sh_flags"]) & 4:
            return section
    return None


def read_virtual(elf: ELFFile, address: int, size: int):
    for section in elf.iter_sections():
        start, length = int(section["sh_addr"]), int(section["sh_size"])
        if start <= address and address + size <= start + length:
            if section["sh_type"] == "SHT_NOBITS":
                return None
            offset = address - start
            return section.data()[offset:offset + size]
    return None


def relocation_map(elf: ELFFile):
    result = {}
    for section in elf.iter_sections():
        if isinstance(section, RelocationSection):
            for relocation in section.iter_relocations():
                name = relocation_symbol(elf, section, relocation)
                if name:
                    result[int(relocation["r_offset"])] = name
    return result


def target_key(target: int, function, function_addresses, plt_map):
    target &= ~1
    if target in plt_map:
        return "PLT:" + plt_map[target]["name"]
    names = function_addresses.get(target)
    if names:
        return "FUNC:" + sorted(names)[0]
    start, end = function["address"], function["address"] + function["size"]
    if start <= target < end:
        return "LOCAL:+0x%X" % (target - start)
    return "EXTERNAL_TARGET"


def format_operand(operand, ins, function, function_addresses, plt_map):
    if operand.type == CS_OP_REG:
        return ins.reg_name(operand.reg)
    if operand.type == CS_OP_IMM:
        if is_direct_branch(ins.mnemonic):
            return target_key(int(operand.imm), function, function_addresses, plt_map)
        if ins.mnemonic.startswith("adr"):
            return "ADR_TARGET"
        return "#0x%X" % (int(operand.imm) & 0xFFFFFFFF)
    if operand.type == CS_OP_MEM:
        mem = operand.mem
        base = ins.reg_name(mem.base) if mem.base else ""
        if base == "pc":
            return "[PC_LITERAL]"
        index = ins.reg_name(mem.index) if mem.index else ""
        parts = [base]
        if index:
            parts.append(index)
        if mem.disp:
            parts.append("%+#x" % mem.disp)
        return "[" + ",".join(parts) + "]"
    return "?"


def literal_target_key(elf, value, function_addresses):
    if value is None:
        return "UNRESOLVED"
    address = value & ~1
    names = function_addresses.get(address)
    if names:
        return "FUNC:" + sorted(names)[0]
    for section in elf.iter_sections():
        start, size = int(section["sh_addr"]), int(section["sh_size"])
        if start <= address < start + size:
            return "SECTION:%s+0x%X" % (section.name, address - start)
    return "CONST:0x%08X" % (value & 0xFFFFFFFF)


def analyse_function(elf, function, function_addresses, plt_map, relocations):
    section = executable_section(elf, function["address"])
    if section is None:
        return {
            "name": function["name"], "address": function["address"], "size": function["size"],
            "instruction_count": 0, "normalized": [], "calls": [], "constants": [],
            "literals": [], "decode_error": "No executable section",
        }
    offset = function["address"] - int(section["sh_addr"])
    raw = section.data()[offset:offset + function["size"]]
    mode = CS_MODE_THUMB if function["value"] & 1 else CS_MODE_ARM
    mode |= CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    decoder = Cs(CS_ARCH_ARM, mode)
    decoder.detail = True
    normalized, listing, calls, constants, literals, opcodes = [], [], [], [], [], []

    for ins in decoder.disasm(raw, function["address"]):
        mnemonic = ins.mnemonic.lower()
        opcodes.append(mnemonic)
        operands = [format_operand(op, ins, function, function_addresses, plt_map)
                    for op in ins.operands]
        normalized.append(mnemonic + (" " + ", ".join(operands) if operands else ""))
        listing.append("0x%08X: %-9s %s" % (ins.address, mnemonic, ins.op_str))

        if mnemonic in ("bl", "blx", "b", "b.w") and ins.operands:
            operand = ins.operands[0]
            if operand.type == CS_OP_IMM:
                target = int(operand.imm) & ~1
                key = target_key(target, function, function_addresses, plt_map)
                if mnemonic in ("bl", "blx") or (mnemonic in ("b", "b.w") and key.startswith(("PLT:", "FUNC:"))):
                    calls.append({
                        "site": ins.address,
                        "kind": "call" if mnemonic in ("bl", "blx") else "tail_branch",
                        "target": target, "target_key": key,
                    })

        if mnemonic in CONST_OPS:
            for operand in ins.operands:
                if operand.type == CS_OP_IMM and not mnemonic.startswith("adr"):
                    constants.append({
                        "site": ins.address, "mnemonic": mnemonic,
                        "value": int(operand.imm) & 0xFFFFFFFF,
                    })

        for operand in ins.operands:
            if operand.type != CS_OP_MEM or not operand.mem.base:
                continue
            if ins.reg_name(operand.mem.base) != "pc":
                continue
            pc_base = (ins.address + 4) & ~3
            literal_address = (pc_base + int(operand.mem.disp)) & 0xFFFFFFFF
            data = read_virtual(elf, literal_address, 4)
            literal_value = None if data is None or len(data) != 4 else int.from_bytes(
                data, "little" if elf.little_endian else "big"
            )
            relocation = relocations.get(literal_address)
            literals.append({
                "site": ins.address, "literal_address": literal_address,
                "relocation": relocation, "value": literal_value,
                "target": "RELOC:" + relocation if relocation else literal_target_key(
                    elf, literal_value, function_addresses
                ),
            })

    normalized_text = "\n".join(normalized)
    opcode_text = "\n".join(opcodes)
    return {
        "name": function["name"], "address": function["address"], "size": function["size"],
        "instruction_count": len(opcodes), "normalized": normalized, "listing": listing,
        "normalized_sha256": hashlib.sha256(normalized_text.encode()).hexdigest(),
        "opcode_sha256": hashlib.sha256(opcode_text.encode()).hexdigest(),
        "calls": calls, "constants": constants, "literals": literals,
    }


def demangle(names):
    executable = next((shutil.which(x) for x in
                       ("c++filt", "llvm-cxxfilt", "arm-linux-gnueabihf-c++filt")
                       if shutil.which(x)), None)
    if executable:
        try:
            result = subprocess.run(
                [executable], input="\n".join(names) + "\n", text=True,
                capture_output=True, timeout=30, check=False,
            )
            values = result.stdout.splitlines()
            if result.returncode == 0 and len(values) == len(names):
                return dict(zip(names, values)), executable
        except (OSError, subprocess.SubprocessError):
            pass
    try:
        import cxxfilt  # type: ignore
        result = {}
        for name in names:
            try:
                result[name] = cxxfilt.demangle(name)
            except Exception:
                result[name] = name
        return result, "python:cxxfilt"
    except ImportError:
        return {name: name for name in names}, None


def locate_libraries(root: Path):
    candidates, warnings = {}, []
    for path in root.rglob("*.so"):
        if path.name in LIBRARY_PATTERNS:
            candidates.setdefault(path.name, []).append(path)
    found = {}
    for name, paths in candidates.items():
        paths.sort(key=lambda p: (len(p.parts), str(p).lower()))
        found[name] = paths[0]
        if len(paths) > 1:
            warnings.append("%s: %d copies found; selected %s" %
                            (name, len(paths), paths[0].relative_to(root)))
    return found, warnings


def analyse_library(path: Path):
    with path.open("rb") as stream:
        elf = ELFFile(stream)
        if elf.elfclass != 32 or elf["e_machine"] != "EM_ARM":
            raise ValueError("%s is not a 32-bit ARM ELF" % path.name)
        symbols, _symbol_addresses = read_symbols(elf)
        functions = function_index(symbols)
        function_addresses = {}
        for function_name, function in functions.items():
            function_addresses.setdefault(function["address"], []).append(function_name)
        pattern = LIBRARY_PATTERNS[path.name]
        selected = {name: fn for name, fn in functions.items() if pattern.search(name)}
        plt_map, relocs = make_plt_map(elf), relocation_map(elf)
        analyses = {}
        for name, fn in sorted(selected.items(), key=lambda item: (item[1]["address"], item[0])):
            analyses[name] = analyse_function(elf, fn, function_addresses, plt_map, relocs)
        imports = [
            {"plt": address, "got": entry["got"], "name": entry["name"]}
            for address, entry in sorted(plt_map.items()) if pattern.search(entry["name"])
        ]
        return {
            "library": path.name, "function_count": len(functions),
            "selected_count": len(analyses), "functions": analyses, "imports": imports,
        }


def value_counts(values):
    result = {}
    for value in values:
        key = "0x%08X" % value
        result[key] = result.get(key, 0) + 1
    return dict(sorted(result.items()))


def compare_library(a7, a7ii):
    left, right = a7["functions"], a7ii["functions"]
    common = sorted(set(left) & set(right))
    matched = []
    for name in common:
        old, new = left[name], right[name]
        old_constants = value_counts([x["value"] for x in old["constants"]])
        new_constants = value_counts([x["value"] for x in new["constants"]])
        old_calls = sorted({x["target_key"] for x in old["calls"]})
        new_calls = sorted({x["target_key"] for x in new["calls"]})
        old_literals = sorted({x["target"] for x in old["literals"]})
        new_literals = sorted({x["target"] for x in new["literals"]})
        changed = old["normalized"] != new["normalized"]
        diff = list(difflib.unified_diff(
            old["normalized"], new["normalized"],
            fromfile="A7 " + name, tofile="A7II " + name, lineterm="", n=2,
        ))[:80] if changed else []
        matched.append({
            "name": name,
            "a7": {"address": old["address"], "size": old["size"],
                   "instruction_count": old["instruction_count"],
                   "normalized_sha256": old.get("normalized_sha256"),
                   "opcode_sha256": old.get("opcode_sha256")},
            "a7ii": {"address": new["address"], "size": new["size"],
                     "instruction_count": new["instruction_count"],
                     "normalized_sha256": new.get("normalized_sha256"),
                     "opcode_sha256": new.get("opcode_sha256")},
            "size_delta": new["size"] - old["size"],
            "instruction_delta": new["instruction_count"] - old["instruction_count"],
            "normalized_equal": not changed,
            "other_differences": bool(
                new["size"] != old["size"]
                or old_constants != new_constants
                or old_calls != new_calls
                or old_literals != new_literals
            ),
            "opcode_shape_equal": old.get("opcode_sha256") == new.get("opcode_sha256"),
            "constants_added": {k: v for k, v in new_constants.items() if k not in old_constants},
            "constants_removed": {k: v for k, v in old_constants.items() if k not in new_constants},
            "calls_added": sorted(set(new_calls) - set(old_calls)),
            "calls_removed": sorted(set(old_calls) - set(new_calls)),
            "literal_refs_added": sorted(set(new_literals) - set(old_literals)),
            "literal_refs_removed": sorted(set(old_literals) - set(new_literals)),
            "normalized_diff": diff,
            "a7_normalized": old["normalized"], "a7ii_normalized": new["normalized"],
            "a7_listing": old["listing"], "a7ii_listing": new["listing"],
            "a7_calls": old["calls"], "a7ii_calls": new["calls"],
            "a7_constants": old["constants"], "a7ii_constants": new["constants"],
            "a7_literals": old["literals"], "a7ii_literals": new["literals"],
        })
    imports_left = {x["name"] for x in a7["imports"]}
    imports_right = {x["name"] for x in a7ii["imports"]}
    return {
        "library": a7["library"],
        "a7_selected_count": len(left), "a7ii_selected_count": len(right),
        "matched_count": len(common),
        "a7_only": sorted(set(left) - set(right)),
        "a7ii_only": sorted(set(right) - set(left)),
        "a7_only_details": [
            {"name": name, "address": left[name]["address"], "size": left[name]["size"]}
            for name in sorted(set(left) - set(right))
        ],
        "a7ii_only_details": [
            {"name": name, "address": right[name]["address"], "size": right[name]["size"]}
            for name in sorted(set(right) - set(left))
        ],
        "matched": matched,
        "a7_imports": a7["imports"],
        "a7ii_imports": a7ii["imports"],
        "imports_added_in_a7ii": sorted(imports_right - imports_left),
        "imports_only_in_a7": sorted(imports_left - imports_right),
    }


def render_markdown(comparisons, display_names, labels, warnings, demangler):
    lines = [
        "# Sony A7 vs A7 II autofocus differential", "",
        "- Baseline: **%s**" % labels[0],
        "- Comparison: **%s**" % labels[1],
        "- Method: local, read-only ARM ELF symbol and disassembly comparison.",
        "- No firmware payloads or raw binary sections are included.",
        "- C++ demangler: %s" % (demangler or "unavailable; mangled names retained"),
        "", "## Interpretation", "",
        "- Only exact mangled-name matches are treated as direct function matches.",
        "- Instruction normalization removes address-layout differences from direct branch targets and PC-relative literal addressing, while retaining immediate constants.",
        "- A changed instruction sequence establishes a code difference, not its behavioural significance.",
        "- Unmatched functions may have been renamed, inlined, stripped, or moved to another library.",
        "- The scan does not establish where sensor image-analysis AF is implemented.", "",
    ]
    if warnings:
        lines += ["## Warnings", ""] + ["- " + item for item in warnings] + [""]
    for item in comparisons:
        lines += [
            "## " + item["library"], "",
            "- Selected A7 functions: %d" % item["a7_selected_count"],
            "- Selected A7 II functions: %d" % item["a7ii_selected_count"],
            "- Exact-name matches: %d" % item["matched_count"],
            "- A7-only names: %d" % len(item["a7_only"]),
            "- A7 II-only names: %d" % len(item["a7ii_only"]),
            "- Relevant imports added in A7 II: %d" % len(item["imports_added_in_a7ii"]),
            "", "### Matched functions with instruction or referenced-data differences", "",
            "| Function | A7 address | A7 II address | A7 bytes | A7 II bytes | Instruction delta | Opcode shape |",
            "|---|---:|---:|---:|---:|---:|---|",
        ]
        changed = [x for x in item["matched"] if
                   not x["normalized_equal"] or x["other_differences"]]
        identical = [x for x in item["matched"] if
                     x["normalized_equal"] and not x["other_differences"]]
        for row in changed[:100]:
            name = display_names.get(row["name"], row["name"])
            lines.append(
                "| %s | 0x%08X | 0x%08X | %d | %d | %+d | %s |" %
                (name, row["a7"]["address"], row["a7ii"]["address"],
                 row["a7"]["size"], row["a7ii"]["size"], row["instruction_delta"],
                 "same" if row["opcode_shape_equal"] else "different")
            )
        if not changed:
            lines.append("| None | — | — | — | — | — | — |")
        lines += ["", "### Identical normalized implementations", ""]
        lines += ["- " + display_names.get(x["name"], x["name"]) for x in identical[:60]]
        if len(identical) > 60:
            lines.append("- Plus %d more" % (len(identical) - 60))
        lines.append("")
        for row in changed[:20]:
            details = any((row["constants_added"], row["constants_removed"],
                           row["calls_added"], row["calls_removed"],
                           row["literal_refs_added"], row["literal_refs_removed"]))
            if not details:
                continue
            lines += ["### Difference details: " + display_names.get(row["name"], row["name"]), ""]
            lines.append("- A7: 0x%08X, %d bytes" % (row["a7"]["address"], row["a7"]["size"]))
            lines.append("- A7 II: 0x%08X, %d bytes" % (row["a7ii"]["address"], row["a7ii"]["size"]))
            for label, key in (
                ("Constants only in A7 II", "constants_added"),
                ("Constants only in A7", "constants_removed"),
                ("Calls only in A7 II", "calls_added"),
                ("Calls only in A7", "calls_removed"),
                ("Literal references only in A7 II", "literal_refs_added"),
                ("Literal references only in A7", "literal_refs_removed"),
            ):
                if row[key]:
                    lines.append("- %s: %s" % (label, row[key]))
            if row["normalized_diff"]:
                lines += ["", "Instruction diff:"] + ["    " + x for x in row["normalized_diff"]]
            lines.append("")
        for title, key in (("Names selected only in A7", "a7_only"),
                           ("Names selected only in A7 II", "a7ii_only")):
            if item[key]:
                lines += ["### " + title, ""]
                lines += ["- " + display_names.get(name, name) for name in item[key][:80]]
                if len(item[key]) > 80:
                    lines.append("- Plus %d more" % (len(item[key]) - 80))
                lines.append("")
        for title, key in (("Relevant imports added in A7 II", "imports_added_in_a7ii"),
                           ("Relevant imports found only in A7", "imports_only_in_a7")):
            if item[key]:
                lines += ["### " + title, ""] + ["- " + name for name in item[key]] + [""]
    return "\n".join(lines).rstrip() + "\n"


def self_test():
    assert value_counts([1, 1, 2]) == {"0x00000001": 2, "0x00000002": 1}
    assert is_direct_branch("bne")
    assert is_direct_branch("bne.w")
    assert is_direct_branch("cbnz")
    assert is_direct_branch("bl")
    assert not is_direct_branch("bic")
    sample_function = {"address": 0x1000, "size": 0x40}
    sample_functions = {0x1008: ["AF_handler"]}
    assert target_key(0x1009, sample_function, sample_functions, {}) == "FUNC:AF_handler"
    sample_plt = {0x2000: {"name": "focusStart"}}
    assert target_key(0x2001, sample_function, sample_functions, sample_plt) == "PLT:focusStart"
    before = ["mov r0, #0x1", "bl PLT:focusStart", "bx lr"]
    after = ["mov r0, #0x2", "bl PLT:focusStart", "bx lr"]
    assert before != after
    diff = list(difflib.unified_diff(before, after, fromfile="A7", tofile="A7II", lineterm=""))
    assert any("0x1" in line for line in diff) and any("0x2" in line for line in diff)
    print("Self-test passed.")
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Compare Sony A7 and A7 II AF-related ARM ELF functions; read-only."
    )
    parser.add_argument("--a7-dev", help="Extracted ILCE-7 A15 dev directory")
    parser.add_argument("--a7ii-dev", help="Extracted ILCE-7M2 A15 dev directory")
    parser.add_argument("--a7-label", default="ILCE-7 firmware 3.20")
    parser.add_argument("--a7ii-label", default="ILCE-7M2 firmware 4.01")
    parser.add_argument("--output", help="Markdown report path")
    parser.add_argument("--json-output", help="JSON report path")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        return self_test()
    if not all((args.a7_dev, args.a7ii_dev, args.output, args.json_output)):
        parser.error("--a7-dev, --a7ii-dev, --output and --json-output are required")

    roots = {
        "a7": Path(args.a7_dev).expanduser().resolve(),
        "a7ii": Path(args.a7ii_dev).expanduser().resolve(),
    }
    for label, root in roots.items():
        if not root.is_dir():
            parser.error("%s dev directory does not exist: %s" % (label.upper(), root))

    libraries, warnings = {}, []
    for label, root in roots.items():
        libraries[label], found_warnings = locate_libraries(root)
        warnings.extend(label.upper() + ": " + x for x in found_warnings)
        missing = [name for name in CORE_LIBRARIES if name not in libraries[label]]
        if missing:
            parser.error("%s: required libraries missing: %s" %
                         (label.upper(), ", ".join(missing)))

    common_libraries = [
        name for name in LIBRARY_PATTERNS
        if name in libraries["a7"] and name in libraries["a7ii"]
    ]
    for name in LIBRARY_PATTERNS:
        if name not in common_libraries:
            warnings.append("%s not found in both trees; skipped" % name)

    results = {"a7": {}, "a7ii": {}}
    for library in common_libraries:
        print("Analysing %s ..." % library)
        for label in ("a7", "a7ii"):
            results[label][library] = analyse_library(libraries[label][library])
    comparisons = [
        compare_library(results["a7"][name], results["a7ii"][name])
        for name in common_libraries
    ]

    all_names = sorted({
        name for side in results.values()
        for library in side.values()
        for name in library["functions"]
    })
    display_names, demangler = demangle(all_names)
    payload = {
        "schema_version": 1, "method": "symbol-guided ARM ELF differential; read-only",
        "labels": {"a7": args.a7_label, "a7ii": args.a7ii_label},
        "demangler": demangler, "libraries": comparisons, "warnings": warnings,
        "interpretation": [
            "Only exact mangled-name matches are directly compared.",
            "Direct branch targets and PC-relative literal addressing are normalized; immediate constants are retained.",
            "A code difference is not by itself evidence of a behavioural improvement.",
            "Unmatched symbols may be renamed, inlined, stripped, or implemented elsewhere.",
            "The report does not claim to identify sensor image-analysis AF.",
        ],
    }
    md_path = Path(args.output).expanduser().resolve()
    js_path = Path(args.json_output).expanduser().resolve()
    md_path.parent.mkdir(parents=True, exist_ok=True)
    js_path.parent.mkdir(parents=True, exist_ok=True)
    md_path.write_text(render_markdown(
        comparisons, display_names, (args.a7_label, args.a7ii_label), warnings, demangler
    ), encoding="utf-8")
    js_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("")
    print("Libraries compared: %d" % len(comparisons))
    for item in comparisons:
        changed = sum(
            not row["normalized_equal"] or row["other_differences"]
            for row in item["matched"]
        )
        print("- %s: %d matches, %d changed, %d identical, %d A7-only, %d A7 II-only" %
              (item["library"], item["matched_count"], changed,
               item["matched_count"] - changed, len(item["a7_only"]), len(item["a7ii_only"])))
    print("Markdown: %s (%s bytes)" % (md_path, format(md_path.stat().st_size, ",")))
    print("JSON: %s (%s bytes)" % (js_path, format(js_path.stat().st_size, ",")))
    print("Firmware files were not modified.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError) as error:
        print("ERROR: %s" % error, file=sys.stderr)
        raise SystemExit(2)
