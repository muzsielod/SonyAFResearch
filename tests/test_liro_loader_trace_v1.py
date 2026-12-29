import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.liro_loader_trace_v1 import find_strings, pc_address, read_c_string


class PcAddressTests(unittest.TestCase):
    def test_thumb_pc_is_word_aligned(self):
        self.assertEqual(pc_address(0x1002, 8, True), 0x100C)

    def test_arm_pc_uses_plus_eight(self):
        self.assertEqual(pc_address(0x2000, 4, False), 0x200C)

    def test_address_wraps_to_32_bits(self):
        self.assertEqual(pc_address(0xFFFFFFFC, 8, False), 0xC)


class StringTests(unittest.TestCase):
    def test_reads_null_terminated_string(self):
        self.assertEqual(read_c_string(b"abc\0def", 0), "abc")

    def test_rejects_out_of_range_offset(self):
        self.assertEqual(read_c_string(b"abc", 3), "")

    def test_finds_loader_needles(self):
        rows = find_strings(
            b"noise\0fn=/system/av-cam.bin load=1\0adr=0x%x\0",
            (b"fn=/system/av-cam.bin", b"adr=0x%x"),
        )
        self.assertEqual(
            [x["text"] for x in rows],
            ["fn=/system/av-cam.bin load=1", "adr=0x%x"],
        )


if __name__ == "__main__":
    unittest.main()
