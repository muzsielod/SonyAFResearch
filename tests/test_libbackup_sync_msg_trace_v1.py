import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.libbackup_sync_msg_trace_v1 import (
    code_address,
    mode_for_symbol,
    mode_for_call,
    literal_address,
    arm_modified_immediate,
    is_return,
    call_targets_symbol,
    serialize_function_symbol,
)


class FakeInstruction:
    def __init__(self, mnemonic, operands="", ret=False):
        self.mnemonic = mnemonic
        self.op_str = operands
        self.ret = ret

    def group(self, _group):
        return self.ret


class BackupSyncMessageTraceTests(unittest.TestCase):
    def test_thumb_symbol_value_clears_mode_bit_for_code(self):
        self.assertEqual(code_address(0x10DD), 0x10DC)
        self.assertEqual(mode_for_symbol(0x10DD), "Thumb")

    def test_arm_symbol_mode(self):
        self.assertEqual(mode_for_symbol(0x10DC), "ARM")

    def test_blx_mode_switch_from_thumb(self):
        self.assertEqual(mode_for_call("blx", "Thumb"), "ARM")

    def test_blx_mode_switch_from_arm(self):
        self.assertEqual(mode_for_call("blx", "ARM"), "Thumb")

    def test_bl_preserves_caller_mode(self):
        self.assertEqual(mode_for_call("bl", "Thumb"), "Thumb")

    def test_thumb_literal_alignment(self):
        self.assertEqual(literal_address(0x150E, 0x10, "Thumb"), 0x1520)

    def test_arm_literal_pc_plus_eight(self):
        self.assertEqual(literal_address(0x1000, -0x20, "ARM"), 0xFE8)

    def test_arm_modified_immediate_rotation(self):
        self.assertEqual(arm_modified_immediate(bytes.fromhex("00c68fe2")), 0)

    def test_call_matches_target_from_direct_symbol(self):
        self.assertTrue(call_targets_symbol({"symbol": "backup_sync_msg"}, "backup_sync_msg"))

    def test_call_matches_target_through_plt_relocation(self):
        call = {
            "symbol": None,
            "plt": {
                "status": "resolved",
                "relocations": [{"symbol_name": "backup_sync_msg"}],
            },
        }
        self.assertTrue(call_targets_symbol(call, "backup_sync_msg"))

    def test_unrelated_or_unresolved_call_does_not_match(self):
        self.assertFalse(call_targets_symbol({"symbol": "memcpy"}, "backup_sync_msg"))
        self.assertFalse(call_targets_symbol({"symbol": None, "plt": {"status": "unresolved", "relocations": []}}, "backup_sync_msg"))

    def test_function_symbol_serialization_preserves_normalized_metadata(self):
        symbol = {
            "name": "backup_sync_msg",
            "value": 0x10DD,
            "start": 0x10DC,
            "size": 196,
            "mode": "Thumb",
            "section": ".text",
            "binding": "STB_GLOBAL",
            "visibility": "STV_DEFAULT",
            "table": ".dynsym",
        }
        result = serialize_function_symbol(symbol)
        self.assertEqual(result["name"], "backup_sync_msg")
        self.assertEqual(result["value"], "0x10dd")
        self.assertEqual(result["code_address"], "0x10dc")
        self.assertEqual(result["size"], 196)
        self.assertEqual(result["table"], ".dynsym")

    def test_return_recognition(self):
        self.assertTrue(is_return(FakeInstruction("bx", "lr", True)))
        self.assertTrue(is_return(FakeInstruction("pop", "{r4, pc}")))
        self.assertFalse(is_return(FakeInstruction("mov", "r0, r1")))


if __name__ == "__main__":
    unittest.main()
