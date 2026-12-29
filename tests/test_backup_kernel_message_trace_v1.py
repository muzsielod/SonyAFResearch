#!/usr/bin/env python3
"""Unit tests for backup_kernel_message_trace_v1.py."""
import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "backup_kernel_message_trace_v1.py"
SPEC = importlib.util.spec_from_file_location("backup_kernel_message_trace_v1", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class BackupKernelMessageTraceTests(unittest.TestCase):
    def test_message_id_little_endian(self):
        self.assertEqual(MODULE.MESSAGE_ID, 0x003E014D)
        self.assertEqual(MODULE.MESSAGE_ID_BYTES, bytes.fromhex("4d013e00"))

    def test_find_all_returns_each_non_overlapping_occurrence(self):
        data = bytes.fromhex("4d013e004d013e00")
        self.assertEqual(MODULE.find_all(data, MODULE.MESSAGE_ID_BYTES), [0, 4])

    def test_find_all_finds_overlapping_occurrences(self):
        self.assertEqual(MODULE.find_all(b"aaaa", b"aa"), [0, 1, 2])

    def test_find_all_empty_result(self):
        self.assertEqual(MODULE.find_all(b"\x00" * 8, MODULE.MESSAGE_ID_BYTES), [])

    def test_thumb_mode_is_taken_from_function_symbol_low_bit(self):
        self.assertEqual(MODULE.mode_for_symbol(0x101), "Thumb")
        self.assertEqual(MODULE.mode_for_symbol(0x100), "ARM")

    def test_thumb_literal_pc_alignment(self):
        self.assertEqual(MODULE.literal_address(0x1002, 0x20, "Thumb"), 0x1024)

    def test_arm_literal_pc_base(self):
        self.assertEqual(MODULE.literal_address(0x1000, 0x20, "ARM"), 0x1028)

    def test_containing_functions_selects_smallest_symbol(self):
        symbols = [
            {"name": "outer", "start": 0x100, "size": 0x80},
            {"name": "inner", "start": 0x120, "size": 0x20},
            {"name": "other", "start": 0x200, "size": 0x20},
            {"name": "zero", "start": 0x120, "size": 0},
        ]
        rows = MODULE.containing_functions(symbols, 0x128)
        self.assertEqual([row["name"] for row in rows], ["inner", "outer"])

    def test_symbol_summary_preserves_mode_and_extent(self):
        row = {
            "name": "sample", "value": 0x101, "start": 0x100, "size": 0x24,
            "mode": "Thumb", "section": ".text", "binding": "STB_GLOBAL",
            "table": ".symtab",
        }
        summary = MODULE.symbol_summary(row)
        self.assertEqual(summary["code_offset"], "0x100")
        self.assertEqual(summary["size"], 0x24)
        self.assertEqual(summary["mode"], "Thumb")

    def test_a7_and_a7ii_have_distinct_pinned_module_hashes(self):
        self.assertNotEqual(EXPECTED_HASH("a7", "backup.ko"), EXPECTED_HASH("a7ii", "backup.ko"))
        self.assertNotEqual(EXPECTED_HASH("a7", "osal_uipc.ko"), EXPECTED_HASH("a7ii", "osal_uipc.ko"))


def EXPECTED_HASH(model, filename):
    return MODULE.EXPECTED[model][filename]


if __name__ == "__main__":
    unittest.main()
