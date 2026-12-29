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
    arm_plt_got_slot,
    arm_modified_immediate,
)


class FakeSection:
    name = ".plt"

    def __init__(self, address, raw):
        self.address = address
        self.raw = raw

    def __getitem__(self, key):
        return {
            "sh_addr": self.address,
            "sh_size": len(self.raw),
            "sh_flags": 0x4,
            "sh_offset": 0,
        }[key]

    def data(self):
        return self.raw


class FakeElf:
    def __init__(self, section):
        self.section = section

    def iter_sections(self):
        return iter([self.section])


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

    def test_arm_modified_immediate_rotation_is_not_added_as_imm(self):
        # E28FC600 encodes imm8=0, rotate_field=12 (ROR 24), yielding zero.
        immediate, rotate_field, rotate_bits = arm_modified_immediate(
            bytes.fromhex("00c68fe2")
        )
        self.assertEqual(immediate, 0)
        self.assertEqual(rotate_field, 12)
        self.assertEqual(rotate_bits, 24)

    def test_arm_plt_got_slot_from_a7_entry(self):
        self.assertEqual(arm_plt_got_slot(0x0DDC, 0, 0x9000, 0x85C), 0xA640)

    def test_arm_plt_got_slot_from_a7ii_entry(self):
        self.assertEqual(arm_plt_got_slot(0x0D50, 0, 0x9000, 0x108), 0x9E60)

    def test_a7_plt_stub_decodes_to_expected_got_slot(self):
        raw = bytes.fromhex("00c68fe209ca8ce25cf8bce5")
        elf = FakeElf(FakeSection(0x0DDC, raw))
        result = resolve_arm_plt_entry(elf, 0x0DDC)
        self.assertEqual(result["status"], "plt_stub_unresolved")
        self.assertEqual(result["got_slot"], "0xa640")

    def test_a7ii_plt_stub_decodes_to_expected_got_slot(self):
        raw = bytes.fromhex("00c68fe209ca8ce208f1bce5")
        elf = FakeElf(FakeSection(0x0D50, raw))
        result = resolve_arm_plt_entry(elf, 0x0D50)
        self.assertEqual(result["status"], "plt_stub_unresolved")
        self.assertEqual(result["got_slot"], "0x9e60")

    def test_return_group_is_recognized(self):
        self.assertTrue(is_return_instruction(FakeInstruction("bx", "lr", True)))

    def test_pop_pc_is_recognized(self):
        self.assertTrue(is_return_instruction(FakeInstruction("pop", "{r4, pc}")))

    def test_non_return_is_not_misclassified(self):
        self.assertFalse(is_return_instruction(FakeInstruction("mov", "r0, r1")))


if __name__ == "__main__":
    unittest.main()
