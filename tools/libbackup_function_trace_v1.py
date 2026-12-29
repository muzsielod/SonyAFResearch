#!/usr/bin/env python3
"""Read-only disassembly of libbackup.so Backup_read and Backup_write."""
from __future__ import annotations
import argparse, hashlib, io, json
from pathlib import Path
from capstone import Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB, CS_MODE_LITTLE_ENDIAN, CS_OP_IMM, CS_OP_MEM
from capstone.arm_const import ARM_REG_PC
from elftools.elf.elffile import ELFFile
from elftools.elf.sections import SymbolTableSection

EXPECTED = {
 "a7": ("A7", 11180, "029f6e15a0716f5bd065c1bd3bc5e742664120a4a367babee1918fe0d9c55f45"),
 "a7ii": ("A7 II", 9160, "f3d6bfb2580ff31780cc5a25d107ce7601ad18354166b9379b33bf49cc848724"),
}
RELATIVE_PATH = "nflasha15_unpacked_unpacked/lib/libbackup.so"
NAMES = ("Backup_read", "Backup_write")

def sha256(data):
 return hashlib.sha256(data).hexdigest()

def norm_addr(value):
 return value & ~1

def is_thumb(value):
 return bool(value & 1)

def thumb_literal_address(address, displacement):
 return (((address + 4) & ~3) + displacement) & 0xffffffff

def arm_literal_address(address, displacement):
 return (address + 8 + displacement) & 0xffffffff

def read_vaddr(elf, address, size):
 for section in elf.iter_sections():
  start = int(section["sh_addr"])
  length = int(section["sh_size"])
  if length and start <= address and address + size <= start + length:
   off = address - start
   return section.data()[off:off+size], section.name
 return None, None

def find_symbols(elf):
 found = {name: [] for name in NAMES}
 imports = set()
 for table in elf.iter_sections():
  if not isinstance(table, SymbolTableSection):
   continue
  for sym in table.iter_symbols():
   if sym.name in found:
    found[sym.name].append({
     "value": int(sym["st_value"]),
     "size": int(sym["st_size"]),
     "section_index": str(sym["st_shndx"]),
     "type": sym["st_info"]["type"],
     "table": table.name,
    })
   if sym.name and str(sym["st_shndx"]) == "SHN_UNDEF":
    imports.add(sym.name)
 return found, sorted(imports)

def disassemble_one(elf, name, sym):
 if not sym["section_index"].isdigit():
  raise ValueError("%s has no concrete section" % name)
 section = elf.get_section(int(sym["section_index"]))
 if section.name != ".text":
  raise ValueError("%s unexpectedly located in %s" % (name, section.name))
 start = norm_addr(sym["value"])
 size = sym["size"]
 offset = start - int(section["sh_addr"])
 raw = section.data()
 if size <= 0 or offset < 0 or offset + size > len(raw):
  raise ValueError("%s symbol bounds exceed .text" % name)
 thumb = is_thumb(sym["value"])
 mode = CS_MODE_THUMB if thumb else CS_MODE_ARM
 md = Cs(CS_ARCH_ARM, mode | CS_MODE_LITTLE_ENDIAN)
 md.detail = True
 rows = []
 for ins in md.disasm(raw[offset:offset+size], start):
  calls, literals = [], []
  for op in ins.operands:
   if op.type == CS_OP_IMM and ins.mnemonic in ("bl", "blx", "b"):
    calls.append(int(op.imm) & 0xffffffff)
   if op.type == CS_OP_MEM and op.mem.base == ARM_REG_PC:
    address = thumb_literal_address(ins.address, int(op.mem.disp)) if thumb else arm_literal_address(ins.address, int(op.mem.disp))
    literals.append(address)
  rows.append({
   "address": ins.address, "size": ins.size, "bytes": ins.bytes.hex(),
   "mnemonic": ins.mnemonic, "operands": ins.op_str,
   "calls": ["0x%x" % x for x in calls],
   "literals": ["0x%x" % x for x in literals],
  })
 details = []
 for row in rows:
  for literal in row["literals"]:
   address = int(literal, 16)
   word_data, section_name = read_vaddr(elf, address, 4)
   word = int.from_bytes(word_data, "little") if word_data else None
   details.append({
    "instruction": "0x%x" % row["address"], "address": literal,
    "section": section_name, "word": "0x%x" % word if word is not None else None,
   })
 return {
  "symbol": {
   "name": name, "value": "0x%x" % sym["value"],
   "code_address": "0x%x" % start, "size": size,
   "mode": "Thumb" if thumb else "ARM", "section": section.name,
  },
  "instructions": [
   "0x%08X: %-9s %s [%s]" % (
    row["address"], row["mnemonic"], row["operands"], row["bytes"]
   ) for row in rows
  ],
  "instruction_rows": rows,
  "literal_details": details,
 }

def analyze(root, key):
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
 found, imports = find_symbols(elf)
 functions = {}
 for name in NAMES:
  defined = [x for x in found[name] if x["section_index"] not in ("SHN_UNDEF", "0") and x["type"] == "STT_FUNC"]
  if len(defined) != 1:
   raise ValueError("%s expected one defined %s, found %d" % (label, name, len(defined)))
  functions[name] = disassemble_one(elf, name, defined[0])
 needed = []
 dyn = elf.get_section_by_name(".dynamic")
 if dyn:
  for tag in dyn.iter_tags():
   if tag.entry.d_tag == "DT_NEEDED":
    needed.append(tag.needed)
 return {
  "label": label, "path": RELATIVE_PATH, "size": len(raw), "sha256": sha256(raw),
  "needed_libraries": needed,
  "selected_imports": [x for x in ("ioctl", "syscall", "open", "open64", "mmap", "munmap", "read", "write", "close", "memcpy", "memset") if x in imports],
  "functions": functions,
 }

def make_md(report):
 lines = ["# A7 / A7 II libbackup function trace", "",
          "Read-only ARM ELF disassembly; firmware files are not modified.", "",
          "Tool SHA-256: %s." % report["tool"]["sha256"], ""]
 for key in ("a7", "a7ii"):
  model = report[key]
  lines += ["## %s" % model["label"], "",
   "- File size: %d bytes; SHA-256: %s." % (model["size"], model["sha256"]),
   "- Dependencies: %s." % ", ".join(model["needed_libraries"]),
   "- Selected imports: %s." % ", ".join(model["selected_imports"]), ""]
  for name in NAMES:
   fn = model["functions"][name]
   info = fn["symbol"]
   lines += ["### %s" % name, "",
    "- Value %s; code address %s; size %d; mode %s." % (
     info["value"], info["code_address"], info["size"], info["mode"]),
    "", "~~~asm", *fn["instructions"], "~~~", "", "PC-relative literals:"]
   lines += ["- %s -> %s (%s), word=%s" % (
    item["instruction"], item["address"], item["section"], item["word"]
   ) for item in fn["literal_details"]]
   lines.append("")
 lines += ["## Interpretation limits", "",
  "- Function disassembly describes the visible wrapper only; selector semantics and indirect kernel interfaces require separate tracing.",
  "- No relocated runtime address or runtime behavior is inferred.", ""]
 return "\n".join(x.rstrip() for x in lines)

def main():
 parser = argparse.ArgumentParser(description=__doc__)
 parser.add_argument("--a7-dev-root", type=Path, required=True)
 parser.add_argument("--a7ii-dev-root", type=Path, required=True)
 parser.add_argument("--output-prefix", type=Path, required=True)
 args = parser.parse_args()
 try:
  report = {
   "schema_version": 1,
   "analysis": "libbackup Backup_read / Backup_write wrappers",
   "tool": {"name": Path(__file__).name, "version": "1.0.0", "sha256": sha256(Path(__file__).read_bytes())},
   "a7": analyze(args.a7_dev_root, "a7"),
   "a7ii": analyze(args.a7ii_dev_root, "a7ii"),
  }
  prefix = args.output_prefix.expanduser().resolve()
  prefix.parent.mkdir(parents=True, exist_ok=True)
  jp, mp = prefix.with_suffix(".json"), prefix.with_suffix(".md")
  jp.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
  mp.write_text(make_md(report), encoding="utf-8")
 except (OSError, ValueError, KeyError, TypeError) as error:
  print("ERROR: %s" % error)
  return 2
 print("libbackup function trace complete.")
 print("Tool SHA256=%s" % report["tool"]["sha256"])
 for key in ("a7", "a7ii"):
  model = report[key]
  print("%s: %s (%d bytes, %s)" % (model["label"], model["path"], model["size"], model["sha256"]))
  for name in NAMES:
   fn = model["functions"][name]
   print("  %s at %s: %s, %d bytes" % (name, fn["symbol"]["code_address"], fn["symbol"]["mode"], fn["symbol"]["size"]))
   for line in fn["instructions"]:
    print("    " + line)
 print("JSON: %s" % jp)
 print("Markdown: %s" % mp)
 return 0

if __name__ == "__main__":
 raise SystemExit(main())
