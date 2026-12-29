#!/usr/bin/env python3
"""Unit tests for backup_osal_callback_trace_v1.py."""
import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "backup_osal_callback_trace_v1.py"
SPEC = importlib.util.spec_from_file_location("backup_osal_callback_trace_v1", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class BackupOsalCallbackTraceTests(unittest.TestCase):
    def test_message_id_and_little_endian_bytes(self):
        self.assertEqual(MODULE.MESSAGE_ID, 0x003E014D)
        self.assertEqual(MODULE.MESSAGE_ID_BYTES, bytes.fromhex("4d013e00"))

    def test_arm_literal_pc_base(self):
        self.assertEqual(MODULE.literal_address(0x5FD0, 0xC0, "ARM"), 0x6098)

    def test_thumb_literal_pc_alignment(self):
        self.assertEqual(MODULE.literal_address(0x1002, 0x20, "Thumb"), 0x1024)

    def test_code_address_clears_thumb_bit(self):
        self.assertEqual(MODULE.code_address(0x1235), 0x1234)
        self.assertEqual(MODULE.code_address(0x1234), 0x1234)

    def test_function_mode_uses_symbol_low_bit(self):
        self.assertEqual(MODULE.mode_for_symbol(0x1235), "Thumb")
        self.assertEqual(MODULE.mode_for_symbol(0x1234), "ARM")

    def test_callback_name_filter(self):
        matching = (
            "backup_msg_callback",
            "osal_reg_sync_msg_queue_cb",
            "backup_receive_msg",
            "backup_dispatch_request",
        )
        non_matching = ("backup_read", "crc32", "kmalloc")
        for name in matching:
            self.assertIsNotNone(MODULE.CALLBACK_NAME.search(name), name)
        for name in non_matching:
            self.assertIsNone(MODULE.CALLBACK_NAME.search(name), name)

    def test_function_summary_preserves_symbol_metadata(self):
        row = {
            "name": "backup_sync_msg",
            "value": 0x29E8,
            "start": 0x29E8,
            "size": 0x204,
            "mode": "ARM",
            "section": ".text",
            "binding": "STB_GLOBAL",
            "table": ".symtab",
        }
        summary = MODULE.symbol_summary(row)
        self.assertEqual(summary["name"], "backup_sync_msg")
        self.assertEqual(summary["code_offset"], "0x29e8")
        self.assertEqual(summary["size"], 0x204)
        self.assertEqual(summary["mode"], "ARM")

    def test_expected_module_hashes_are_pinned_and_distinct(self):
        for filename in ("backup.ko", "osal_uipc.ko"):
            self.assertEqual(len(MODULE.EXPECTED["a7"][filename]), 64)
            self.assertEqual(len(MODULE.EXPECTED["a7ii"][filename]), 64)
            self.assertNotEqual(
                MODULE.EXPECTED["a7"][filename],
                MODULE.EXPECTED["a7ii"][filename],
            )

    def test_trace_function_sets_cover_registration_and_sender_paths(self):
        self.assertIn("backup_osal_init", MODULE.BACKUP_FUNCTIONS)
        self.assertIn("backup_osal_exit", MODULE.BACKUP_FUNCTIONS)
        self.assertIn("backup_sync_msg", MODULE.BACKUP_FUNCTIONS)
        self.assertIn("osal_reg_sync_msg_queue_cb", MODULE.OSAL_FUNCTIONS)
        self.assertIn("osal_reg_msg_queue_cb", MODULE.OSAL_FUNCTIONS)
        self.assertIn("osal_unreg_msg_queue_cb", MODULE.OSAL_FUNCTIONS)
        self.assertIn("__osal_snd_sync_msg", MODULE.OSAL_FUNCTIONS)


if __name__ == "__main__":
    unittest.main()
