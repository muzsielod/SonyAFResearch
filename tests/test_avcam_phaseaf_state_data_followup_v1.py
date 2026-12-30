import struct
import unittest

from tools.avcam_phaseaf_state_data_followup_v1 import (
    clipped_window,
    decode_table,
    image_offset,
    member_chain,
    read_u32,
    thumb_literal_address,
    thumb_register_pc,
    classify_pointer,
)


class ThumbAddressTests(unittest.TestCase):
    def test_literal_ldr_word_alignment(self):
        self.assertEqual(thumb_literal_address(0x1002, 0x10), 0x1014)

    def test_register_add_pc_is_instruction_plus_four(self):
        self.assertEqual(thumb_register_pc(0x230D44), 0x230D48)


class ImagePointerTests(unittest.TestCase):
    def test_linked_and_raw_offsets_are_distinguished(self):
        self.assertEqual(image_offset(0x43541120, 0x1000), (0x120, "linked_address"))
        self.assertEqual(image_offset(0x120, 0x1000), (0x120, "raw_image_offset_candidate"))
        self.assertEqual(image_offset(0xF3C30000, 0x1000), (None, "outside_image"))

    def test_code_pointer_preserves_thumb_bit_but_maps_even_address(self):
        result = classify_pointer(0x43541235, 0x1000, code_pointer=True)
        self.assertEqual(result["mapped_file_offset"], "0x234")
        self.assertTrue(result["thumb_bit"])
        self.assertEqual(result["classification"], "thumb_code_pointer_candidate")

    def test_zero_is_not_promoted_to_a_valid_callback(self):
        result = classify_pointer(0, 0x1000, code_pointer=True)
        self.assertIsNone(result["mapped_file_offset"])
        self.assertEqual(result["classification"], "null_pointer")


class DataCellTests(unittest.TestCase):
    def test_reads_adjacent_mapping_table_entries(self):
        data = bytearray(0x400)
        struct.pack_into("<III", data, 0x100, 1, 2, 0x43541121)
        rows = decode_table(bytes(data), 0x100, 3)
        self.assertEqual([x["value"] for x in rows], ["0x1", "0x2", "0x43541121"])
        self.assertEqual(rows[2]["mapped_file_offset"], "0x121")
        self.assertTrue(rows[2]["thumb_bit"])

    def test_member_chain_calculates_the_1dc_cell(self):
        data = bytearray(0x500)
        struct.pack_into("<I", data, 0x14, 0x435410B4)
        struct.pack_into("<I", data, 0xB4 + 0x1DC, 0x43541235)
        chain = member_chain(bytes(data), 0x43541000)
        row = next(x for x in chain["members"] if x["member_offset"] == "0x1dc")
        self.assertEqual(row["cell_file_offset"], "0x290")
        self.assertEqual(row["mapped_file_offset"], "0x234")
        self.assertTrue(row["thumb_bit"])

    def test_null_root_does_not_read_header_as_an_object(self):
        chain = member_chain(bytes(0x400), 0)
        self.assertEqual(chain["root_value_kind"], "null_pointer")
        self.assertEqual(chain["members"], [])

    def test_read_u32_checks_bounds(self):
        self.assertEqual(read_u32(b"\x78\x56\x34\x12", 0), 0x12345678)
        self.assertIsNone(read_u32(b"\x78\x56\x34\x12", 1))

    def test_window_is_clipped_to_image(self):
        data = bytes(range(32))
        window = clipped_window(data, 2, 10, 20)
        self.assertEqual(window["start"], "0x0")
        self.assertEqual(window["end_exclusive"], "0x16")
        self.assertEqual(window["length"], 22)


if __name__ == "__main__":
    unittest.main()
