import unittest

from tools.avcam_phaseaf_trace_v1 import (
    selector_byte,
    slot_for_vtable_byte_offset,
    thumb_tbb_table_base,
    thumb_tbb_targets,
)


class SelectorByteTests(unittest.TestCase):
    def test_zero_flag_stays_zero(self):
        self.assertEqual(selector_byte(0, 1, 0x24C), 0)

    def test_non_one_mode_normalizes_nonzero_flag(self):
        self.assertEqual(selector_byte(0x7F, 0, 0x100), 1)

    def test_special_halfwords_preserve_original_nonzero_byte(self):
        self.assertEqual(selector_byte(0x7F, 1, 0x24C), 0x7F)
        self.assertEqual(selector_byte(0x7F, 1, 0x24D), 0x7F)

    def test_other_halfwords_clear_flag_including_unsigned_underflow(self):
        self.assertEqual(selector_byte(0x7F, 1, 0x24E), 0)
        self.assertEqual(selector_byte(0x7F, 1, 0x24B), 0)


class ThumbTableTests(unittest.TestCase):
    def test_thumb_tbb_uses_instruction_address_plus_four(self):
        self.assertEqual(thumb_tbb_table_base(0x618EBA), 0x618EBE)

    def test_tbb_entries_are_unsigned_halfword_displacements(self):
        self.assertEqual(
            thumb_tbb_targets(0x618EBA, bytes.fromhex("10 04 0a 08 0e 06 0c")),
            [0x618EDE, 0x618EC6, 0x618ED2, 0x618ECE, 0x618EDA, 0x618ECA, 0x618ED6],
        )


class VtableSlotTests(unittest.TestCase):
    def test_vtable_byte_offsets_map_to_one_based_catalog_slots(self):
        self.assertEqual(slot_for_vtable_byte_offset(0), 1)
        self.assertEqual(slot_for_vtable_byte_offset(0x10), 5)
        self.assertEqual(slot_for_vtable_byte_offset(0x30), 13)

    def test_rejects_unaligned_or_negative_offsets(self):
        with self.assertRaises(ValueError):
            slot_for_vtable_byte_offset(2)
        with self.assertRaises(ValueError):
            slot_for_vtable_byte_offset(-4)


if __name__ == "__main__":
    unittest.main()
