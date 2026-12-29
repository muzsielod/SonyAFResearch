import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.backup_symbol_provider_scan_v1 import is_elf_header, symbol_is_defined


class ElfHeaderTests(unittest.TestCase):
    def test_valid_header(self):
        self.assertTrue(is_elf_header(b"\x7fELF\x01\x01"))

    def test_invalid_header(self):
        self.assertFalse(is_elf_header(b"ELF\x7f"))

    def test_short_header(self):
        self.assertFalse(is_elf_header(b"\x7fEL"))


class SymbolDefinitionTests(unittest.TestCase):
    def test_undefined_string(self):
        self.assertFalse(symbol_is_defined("SHN_UNDEF"))

    def test_undefined_numeric(self):
        self.assertFalse(symbol_is_defined(0))

    def test_defined_section(self):
        self.assertTrue(symbol_is_defined(1))

    def test_absolute_symbol(self):
        self.assertTrue(symbol_is_defined("SHN_ABS"))


if __name__ == "__main__":
    unittest.main()
