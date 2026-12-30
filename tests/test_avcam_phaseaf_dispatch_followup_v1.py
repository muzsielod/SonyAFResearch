import struct
import unittest
from tools.avcam_phaseaf_dispatch_followup_v1 import (
    image_offset, resolve_indexed_loads, resolve_pc_adds,
    thumb_literal_address, thumb_register_pc,
)


def ins(address, mnemonic, op_str, size=2):
    return {"address": hex(address), "size": size, "mnemonic": mnemonic, "op_str": op_str, "bytes": "00" * size}


def function(rows):
    return {"blocks": [{"start": rows[0]["address"], "instructions": rows}]}


class ThumbAddressTests(unittest.TestCase):
    def test_literal_ldr_word_alignment(self):
        self.assertEqual(thumb_literal_address(0x1002, 0x10), 0x1014)

    def test_add_pc_is_instruction_plus_four(self):
        self.assertEqual(thumb_register_pc(0x230D08), 0x230D0C)

    def test_linked_and_raw_offsets_are_distinguished(self):
        self.assertEqual(image_offset(0x43541020, 0x1000), (0x20, "linked_address"))
        self.assertEqual(image_offset(0x200, 0x1000), (0x200, "raw_image_offset_candidate"))
        self.assertIsNone(image_offset(0x99999999, 0x1000)[0])


class IndexedLoadFlowTests(unittest.TestCase):
    def test_conditional_branch_keeps_sequential_fallthrough_values(self):
        image = bytearray(0x1000)
        # LDR r3,[pc,#0x20] at 0x100 -> literal cell 0x124 contains base 0x400.
        struct.pack_into("<I", image, 0x124, 0x400)
        # LDR r2,[pc,#0x20] at 0x104 -> literal cell 0x128 contains index 0x80.
        struct.pack_into("<I", image, 0x128, 0x80)
        # ADD r3,pc at 0x108 computes base 0x400 + 0x10c = 0x508.
        rows = [
            ins(0x100, "ldr", "r3, [pc, #0x20]"),
            ins(0x102, "ldr", "r2, [pc, #0x24]"),
            ins(0x104, "add", "r3, pc"),
            ins(0x106, "cmp", "r0, #0"),
            ins(0x108, "bne", "#0x180"),
            ins(0x10A, "ldr", "r1, [r3, r2]"),
        ]
        # Keep the ADD-PC mapping tied to the exact ADD instruction.
        pc_adds = [{"add_at": "0x104", "file_offset": "0x508", "computed_value": "0x508"}]
        # Put a known word at base + index.
        struct.pack_into("<I", image, 0x588, 0x12345678)
        found = resolve_indexed_loads(function(rows), pc_adds, bytes(image))
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["effective_file_offset"], "0x588")
        self.assertEqual(found[0]["loaded_word"], "0x12345678")

    def test_discontinuity_clears_live_registers(self):
        image = bytearray(0x400)
        struct.pack_into("<I", image, 0x124, 0x100)
        struct.pack_into("<I", image, 0x128, 0x20)
        rows = [
            ins(0x100, "ldr", "r3, [pc, #0x20]"),
            ins(0x102, "ldr", "r2, [pc, #0x20]"),
            ins(0x104, "add", "r3, pc"),
            ins(0x108, "ldr", "r1, [r3, r2]"),  # gap at 0x106
        ]
        pc_adds = [{"add_at": "0x104", "file_offset": "0x200"}]
        self.assertEqual(resolve_indexed_loads(function(rows), pc_adds, bytes(image)), [])

    def test_unconditional_branch_invalidates_live_registers(self):
        image = bytearray(0x400)
        struct.pack_into("<I", image, 0x124, 0x100)
        struct.pack_into("<I", image, 0x128, 0x20)
        rows = [
            ins(0x100, "ldr", "r3, [pc, #0x20]"),
            ins(0x102, "ldr", "r2, [pc, #0x20]"),
            ins(0x104, "add", "r3, pc"),
            ins(0x106, "b", "#0x180"),
            ins(0x108, "ldr", "r1, [r3, r2]"),
        ]
        pc_adds = [{"add_at": "0x104", "file_offset": "0x200"}]
        self.assertEqual(resolve_indexed_loads(function(rows), pc_adds, bytes(image)), [])


class PcAddResolverTests(unittest.TestCase):
    def test_resolves_live_literal_and_add_pc_pair(self):
        image = bytearray(0x400)
        struct.pack_into("<I", image, 0x124, 0x200)
        fn = function([
            ins(0x100, "ldr", "r3, [pc, #0x20]"),
            ins(0x102, "add", "r3, pc"),
        ])
        out = resolve_pc_adds(fn, bytes(image))
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]["computed_value"], "0x306")

    def test_rejects_overwritten_literal_register(self):
        image = bytearray(0x400)
        struct.pack_into("<I", image, 0x124, 0x200)
        fn = function([
            ins(0x100, "ldr", "r3, [pc, #0x20]"),
            ins(0x102, "movs", "r3, #1"),
            ins(0x104, "add", "r3, pc"),
        ])
        self.assertEqual(resolve_pc_adds(fn, bytes(image)), [])


if __name__ == "__main__":
    unittest.main()
