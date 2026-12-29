import struct
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.avcam_liro_loader_inventory_v1 import (
    ELF_HEADER,
    c_string,
    parse_elf,
    printable_strings,
)


def make_minimal_elf32():
    shstr = b"\x00.shstrtab\x00"
    shoff = ELF_HEADER.size
    shentsize = 40
    shnum = 2
    shstrndx = 1
    data_offset = shoff + shentsize * shnum
    ident = b"\x7fELF" + bytes([1, 1, 1]) + bytes(9)
    header = ELF_HEADER.pack(
        ident, 2, 40, 1, 0x1000, 0, shoff, 0,
        ELF_HEADER.size, 0, 0, shentsize, shnum, shstrndx
    )
    null_section = struct.pack("<IIIIIIIIII", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    string_section = struct.pack(
        "<IIIIIIIIII", 1, 3, 0, 0, data_offset, len(shstr), 0, 0, 1, 0
    )
    return header + null_section + string_section + shstr


class StringTests(unittest.TestCase):
    def test_reads_null_terminated_string(self):
        self.assertEqual(c_string(b"\x00abc\x00tail", 1), "abc")

    def test_filters_relevant_strings(self):
        data = b"padding\x00BKID_RAM_ADDR_GP_LIRO\x00ignore-me\x00"
        rows = printable_strings(data)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["text"], "BKID_RAM_ADDR_GP_LIRO")


class ElfHeaderTests(unittest.TestCase):
    def test_parses_minimal_arm_elf32(self):
        result = parse_elf(make_minimal_elf32())
        self.assertEqual(result["header"]["class"], "ELF32")
        self.assertEqual(result["header"]["machine"], 40)
        self.assertEqual(result["sections"][1]["name"], ".shstrtab")

    def test_rejects_non_elf(self):
        with self.assertRaises(ValueError):
            parse_elf(b"not an elf")

    def test_rejects_big_endian_elf(self):
        data = bytearray(make_minimal_elf32())
        data[5] = 2
        with self.assertRaises(ValueError):
            parse_elf(bytes(data))


if __name__ == "__main__":
    unittest.main()
