#!/usr/bin/env python3
"""Unit tests for backup_callback_function_trace_v1.py."""
import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "backup_callback_function_trace_v1.py"
SPEC = importlib.util.spec_from_file_location("backup_callback_function_trace_v1", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class BackupCallbackFunctionTraceTests(unittest.TestCase):
    def test_message_ids(self):
        self.assertEqual(MODULE.MESSAGE_IDS, (0x003E014D, 0x003E0150))

    def test_code_address_clears_thumb_bit(self):
        self.assertEqual(MODULE.code_address(0x1235), 0x1234)
        self.assertEqual(MODULE.code_address(0x1234), 0x1234)

    def test_mode_uses_symbol_low_bit(self):
        self.assertEqual(MODULE.mode_for_symbol(0x1235), "Thumb")
        self.assertEqual(MODULE.mode_for_symbol(0x1234), "ARM")

    def test_arm_literal_pc_base(self):
        self.assertEqual(MODULE.literal_address(0x5FD0, 0xC0, "ARM"), 0x6098)

    def test_thumb_literal_pc_alignment(self):
        self.assertEqual(MODULE.literal_address(0x1002, 0x20, "Thumb"), 0x1024)

    def test_find_symbol_returns_sized_exact_match(self):
        symbols = [
            {"name": "func_cb_sync", "size": 0, "value": 0x100},
            {"name": "func_cb_sync", "size": 0x30, "value": 0x101},
            {"name": "func_cb_async", "size": 0x20, "value": 0x141},
        ]
        result = MODULE.find_symbol(symbols, "func_cb_sync")
        self.assertEqual(result["value"], 0x101)
        self.assertEqual(result["size"], 0x30)

    def test_find_symbol_missing_returns_none(self):
        self.assertIsNone(MODULE.find_symbol([], "absent"))

    def test_containing_function_selects_smallest_symbol(self):
        symbols = [
            {"name": "outer", "start": 0x100, "size": 0x80},
            {"name": "inner", "start": 0x120, "size": 0x20},
            {"name": "other", "start": 0x200, "size": 0x20},
        ]
        rows = MODULE.containing_function(symbols, 0x128)
        self.assertEqual([x["name"] for x in rows], ["inner", "outer"])

    def test_backup_trace_seeds_include_both_registered_callbacks(self):
        self.assertIn("func_cb_sync", MODULE.BACKUP_NAMES)
        self.assertIn("func_cb_async", MODULE.BACKUP_NAMES)
        self.assertIn("backup_async_msg", MODULE.BACKUP_NAMES)
        self.assertIn("Backup_reg_cb", MODULE.BACKUP_NAMES)
        self.assertIn("Backup_unreg_cb", MODULE.BACKUP_NAMES)

    def test_osal_trace_seeds_include_queue_registry(self):
        self.assertIn("osal_reg_sync_msg_queue_cb", MODULE.OSAL_NAMES)
        self.assertIn("osal_reg_msg_queue_cb", MODULE.OSAL_NAMES)
        self.assertIn("osal_unreg_msg_queue_cb", MODULE.OSAL_NAMES)
        self.assertIn("reg_sync_msg_queue_cb", MODULE.OSAL_NAMES)
        self.assertIn("__osal_snd_sync_msg", MODULE.OSAL_NAMES)

    def test_expected_hashes_are_pinned_and_model_specific(self):
        for filename in ("backup.ko", "osal_uipc.ko"):
            self.assertEqual(len(MODULE.EXPECTED["a7"][filename]), 64)
            self.assertEqual(len(MODULE.EXPECTED["a7ii"][filename]), 64)
            self.assertNotEqual(
                MODULE.EXPECTED["a7"][filename],
                MODULE.EXPECTED["a7ii"][filename],
            )

    def test_async_registration_helper_offsets_are_pinned(self):
        self.assertEqual(MODULE.EXPECTED["a7"]["async_helper"], 0x2CAC)
        self.assertEqual(MODULE.EXPECTED["a7ii"]["async_helper"], 0x2D60)


if __name__ == "__main__":
    unittest.main()
