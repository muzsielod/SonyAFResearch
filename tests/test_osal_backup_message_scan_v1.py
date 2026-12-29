import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.osal_backup_message_scan_v1 import (
    is_elf_header,
    symbol_is_defined,
    find_all,
    MESSAGE_ID,
    MESSAGE_ID_BYTES,
)


class OsalBackupMessageScanTests(unittest.TestCase):
    def test_elf_header(self):
        self.assertTrue(is_elf_header(b"\x7fELF\x01"))
        self.assertFalse(is_elf_header(b"not ELF"))

    def test_symbol_definition(self):
        self.assertFalse(symbol_is_defined("SHN_UNDEF"))
        self.assertFalse(symbol_is_defined(0))
        self.assertTrue(symbol_is_defined(1))
        self.assertTrue(symbol_is_defined("SHN_ABS"))

    def test_message_id_value_and_endianness(self):
        self.assertEqual(MESSAGE_ID, 0x003E014D)
        self.assertEqual(MESSAGE_ID_BYTES, bytes.fromhex("4d013e00"))

    def test_find_all_multiple_occurrences(self):
        data = b"xABCDyABCDz"
        self.assertEqual(find_all(data, b"ABCD"), [1, 6])

    def test_find_all_overlapping_occurrences(self):
        self.assertEqual(find_all(b"aaaa", b"aa"), [0, 1, 2])

    def test_find_all_limit(self):
        self.assertEqual(find_all(b"aaaaa", b"a", limit=3), [0, 1, 2])

    def test_find_all_no_match(self):
        self.assertEqual(find_all(b"abcdef", b"XYZ"), [])


if __name__ == "__main__":
    unittest.main()
