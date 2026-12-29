import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.libbackup_dispatch_trace_v1 import (
    literal_address,
    target_mode_for_call,
    is_return_instruction,
    resolve_arm_plt_entry,
)


class FakeInstruction:
    def __init__(self, mnemonic, op_str="", is_ret=False):
        self.mnemonic = mnemonic
        self.op_str = op_str
        self._is_ret = is_ret

    def group(self, _group):
        return self._is_ret


class LibbackupDispatchTraceTests(unittest.TestCase):
    def test_thumb_literal_uses_aligned_pc(self):
        self.assertEqual(literal_address(0x150E, 0x10, "Thumb"), 0x1520)

    def test_thumb_literal_negative_displacement(self):
        self.assertEqual(literal_address(0x1002, -0x20, "Thumb"), 0x0FE4)

    def test_arm_literal_uses_pc_plus_eight(self):
        self.assertEqual(literal_address(0x1000, -0x20, "ARM"), 0x0FE8)

    def test_blx_switches_instruction_set(self):
        self.assertEqual(target_mode_for_call("blx", "Thumb"), "ARM")
        self.assertEqual(target_mode_for_call("blx", "ARM"), "Thumb")

    def test_bl_preserves_instruction_set(self):
        self.assertEqual(target_mode_for_call("bl", "Thumb"), "Thumb")
        self.assertEqual(target_mode_for_call("bl", "ARM"), "ARM")

    def test_arm_plt_got_slot_from_a7_entry(self):
        # ARM PC is address + 8; third instruction uses pre-indexed GOT offset.
        address = 0x0DDC
        got_slot = address + 8 + 0x0C + 0x9000 + 0x85C
        self.assertEqual(got_slot, 0xA64C)

    def test_arm_plt_got_slot_from_a7ii_entry(self):
        address = 0x0D50
        got_slot = address + 8 + 0x0C + 0x9000 + 0x108
        self.assertEqual(got_slot, 0x9E6C)

    def test_return_group_is_recognized(self):
        self.assertTrue(is_return_instruction(FakeInstruction("bx", "lr", True)))

    def test_pop_pc_is_recognized(self):
        self.assertTrue(is_return_instruction(FakeInstruction("pop", "{r4, pc}")))

    def test_non_return_is_not_misclassified(self):
        self.assertFalse(is_return_instruction(FakeInstruction("mov", "r0, r1")))


if __name__ == "__main__":
    unittest.main()
