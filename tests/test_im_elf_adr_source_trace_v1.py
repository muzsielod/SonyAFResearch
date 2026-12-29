import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.im_elf_adr_source_trace_v1 import prel31


class Prel31Tests(unittest.TestCase):
    def test_positive_offset(self):
        self.assertEqual(prel31(0x20, 0x1000), 0x1020)

    def test_negative_offset(self):
        self.assertEqual(prel31(0x7FFFFFE0, 0x1000), 0xFE0)

    def test_sign_bit_boundary(self):
        self.assertEqual(prel31(0x40000010, 0x1000), 0xC0001010)


if __name__ == "__main__":
    unittest.main()
