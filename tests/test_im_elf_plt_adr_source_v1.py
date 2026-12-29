import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.im_elf_plt_adr_source_v1 import (
    relocation_candidates,
    thumb_literal_address,
)


class ThumbLiteralAddressTests(unittest.TestCase):
    def test_aligned_instruction(self):
        self.assertEqual(thumb_literal_address(0xB38C, 0x84), 0xB414)

    def test_unaligned_instruction_uses_aligned_pc(self):
        self.assertEqual(thumb_literal_address(0xB38E, 0x84), 0xB414)

    def test_negative_literal_displacement(self):
        self.assertEqual(thumb_literal_address(0x1000, -0x20), 0xFE4)


class PltCandidateTests(unittest.TestCase):
    def test_a7_snprintf_candidate(self):
        candidates = relocation_candidates(0x8E30, 0x909C, 58)
        self.assertIn(
            {"header_size": 0x2C, "entry_stride": 12, "relocation_index": 48},
            candidates,
        )

    def test_a7_first_import_candidate(self):
        candidates = relocation_candidates(0x8E30, 0x8E44, 58)
        self.assertIn(
            {"header_size": 0x14, "entry_stride": 12, "relocation_index": 0},
            candidates,
        )

    def test_reject_target_outside_candidate_relocation_range(self):
        self.assertEqual(relocation_candidates(0x1000, 0x2000, 1), [])


if __name__ == "__main__":
    unittest.main()
