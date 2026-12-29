import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.libbackup_function_trace_v1 import (
    arm_literal_address, is_thumb, norm_addr, thumb_literal_address
)

class AddressTests(unittest.TestCase):
    def test_strip_thumb_bit(self):
        self.assertEqual(norm_addr(0x14F5), 0x14F4)
    def test_mode_bit(self):
        self.assertTrue(is_thumb(0x14F5))
        self.assertFalse(is_thumb(0x14F4))
    def test_thumb_literal(self):
        self.assertEqual(thumb_literal_address(0x1002, 0x20), 0x1024)
    def test_arm_literal(self):
        self.assertEqual(arm_literal_address(0x1000, 0x20), 0x1028)

if __name__ == "__main__":
    unittest.main()
