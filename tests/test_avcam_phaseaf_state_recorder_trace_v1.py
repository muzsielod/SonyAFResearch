import struct
import unittest

from tools.avcam_phaseaf_state_recorder_trace_v1 import (
    dump_words,
    printable_c_string,
    read_u32,
    resolve_indexed_loads,
    resolve_pc_adds,
    thumb_ldr_literal_address,
    thumb_register_pc_value,
    thumb_tbb_target,
    value_to_file_offset,
)


def row(address, mnemonic, op_str, size=2):
    return {"address": hex(address), "size": size, "mnemonic": mnemonic,
            "op_str": op_str, "bytes": "00" * size}


class ThumbAddressTests(unittest.TestCase):
    def test_literal_ldr_word_alignment(self):
        self.assertEqual(thumb_ldr_literal_address(0x1002, 0x10), 0x1014)
        self.assertEqual(thumb_ldr_literal_address(0x1004, 0x0C), 0x1014)

    def test_register_add_pc_is_instruction_plus_four(self):
        self.assertEqual(thumb_register_pc_value(0x230D08), 0x230D0C)

    def test_tbb_branch_targets_are_twice_table_byte_from_aligned_pc(self):
        self.assertEqual(thumb_tbb_target(0x57021C, 0x10), 0x57023C)
        self.assertEqual(thumb_tbb_target(0x57021C, 0x04), 0x570224)
        with self.assertRaises(ValueError):
            thumb_tbb_target(0x1000, -1)

    def test_maps_linked_and_raw_image_offsets_without_confusing_them(self):
        self.assertEqual(value_to_file_offset(0x43541120, 0x400)[0], 0x120)
        self.assertEqual(value_to_file_offset(0x120, 0x400)[0], 0x120)
        self.assertIsNone(value_to_file_offset(0x900, 0x400)[0])
        self.assertEqual(value_to_file_offset(0x120, 0x400)[1], "raw_image_offset_candidate")


class DataInspectionTests(unittest.TestCase):
    def test_read_u32_bounds(self):
        self.assertEqual(read_u32(b"\x78\x56\x34\x12", 0), 0x12345678)
        self.assertIsNone(read_u32(b"1234", 1))

    def test_word_dump_is_clamped_to_image(self):
        self.assertEqual(dump_words(b"\x01\x00\x00\x00abc", 0, 0x30)["length"], 7)
        self.assertFalse(dump_words(b"abcd", 9)["in_image"])

    def test_printable_string_requires_minimum_content(self):
        data = b"\x00hello world\x00\xff"
        parsed = printable_c_string(data, 1)
        self.assertTrue(parsed["printable"])
        self.assertEqual(parsed["text"], "hello world")
        self.assertFalse(printable_c_string(data, 12)["printable"])
        self.assertFalse(printable_c_string(data, 50)["in_image"])


class PcAddResolverTests(unittest.TestCase):
    def test_resolves_literal_plus_register_pc(self):
        image = bytearray(0x400)
        # LDR r3,[PC,#0x20] at 0x100; aligned literal cell 0x124.
        struct.pack_into("<I", image, 0x124, 0x200)
        fn = {"blocks": [{"instructions": [
            row(0x100, "ldr", "r3, [pc, #0x20]"),
            row(0x102, "mov", "r4, r0"),
            row(0x104, "add", "r3, pc"),
        ]}]}
        resolved = resolve_pc_adds(fn, bytes(image))
        self.assertEqual(len(resolved), 1)
        self.assertEqual(resolved[0]["computed_value"], hex(0x108 + 0x200))
        self.assertEqual(resolved[0]["file_offset"], hex(0x308))

    def test_does_not_resolve_if_destination_was_overwritten(self):
        image = bytearray(0x400)
        struct.pack_into("<I", image, 0x124, 0x200)
        fn = {"blocks": [{"instructions": [
            row(0x100, "ldr", "r3, [pc, #0x20]"),
            row(0x102, "movs", "r3, #1"),
            row(0x104, "add", "r3, pc"),
        ]}]}
        self.assertEqual(resolve_pc_adds(fn, bytes(image)), [])

    def test_resolves_indexed_load_cell_from_pc_base_and_literal_index(self):
        image = bytearray(0x1000)
        struct.pack_into("<I", image, 0x124, 0x400)  # base literal
        struct.pack_into("<I", image, 0x128, 0x80)   # index literal
        struct.pack_into("<I", image, 0x588, 0xCAFEBABE)
        fn = {"blocks": [{"instructions": [
            row(0x100, "ldr", "r3, [pc, #0x20]"),
            row(0x102, "mov", "r4, r0"),
            row(0x104, "add", "r3, pc"),
            row(0x106, "ldr", "r2, [pc, #0x20]"),
            row(0x108, "ldr", "r3, [r3, r2]"),
        ]}]}
        pc_adds = resolve_pc_adds(fn, bytes(image))
        items = resolve_indexed_loads(fn, pc_adds, bytes(image))
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["effective_file_offset"], hex(0x508 + 0x80))
        self.assertEqual(items[0]["loaded_word"], hex(0xCAFEBABE))


if __name__ == "__main__":
    unittest.main()
