import struct
import unittest
from types import SimpleNamespace

from tools.avcam_phaseaf_ctor_idiom_trace_v1 import (
    EXPECTED_IMAGES,
    extract_catalogue_classes,
    parse_pc_ldr_operand,
    collect_seed_entries,
    resolve_table_vptr,
    thumb_ldr_literal_address,
    thumb_register_pc_value,
    u32le,
    validate_instruction_sequence,
)


def rows_for_constructor():
    instructions = [
        (0, "ldr", "r3, [pc, #0x14]", 2),
        (2, "ldr", "r2, [pc, #0x18]", 2),
        (4, "add", "r3, pc", 2),
        (6, "push", "{r4, lr}", 2),
        (8, "mov", "r4, r0", 2),
        (10, "ldr", "r3, [r3, r2]", 2),
        (12, "adds", "r3, #8", 2),
        (14, "str", "r3, [r0]", 2),
        (16, "bl", "#0x200", 4),
        (20, "mov", "r0, r4", 2),
        (22, "pop", "{r4, pc}", 2),
    ]
    return [
        SimpleNamespace(
            address=0x100 + offset,
            mnemonic=mnemonic,
            op_str=operands,
            size=size,
            bytes=b"\x00" * size,
        )
        for offset, mnemonic, operands, size in instructions
    ]


class ThumbPcArithmeticTests(unittest.TestCase):
    def test_literal_ldr_uses_word_aligned_pc(self):
        self.assertEqual(thumb_ldr_literal_address(0x1002, 8), 0x100C)
        self.assertEqual(thumb_ldr_literal_address(0x1000, 0x14), 0x1018)

    def test_register_pc_add_uses_instruction_address_plus_four(self):
        self.assertEqual(thumb_register_pc_value(0x1004), 0x1008)
        self.assertEqual(thumb_register_pc_value(0x1006), 0x100A)

    def test_ldr_literal_operand_parser(self):
        self.assertEqual(parse_pc_ldr_operand("r3, [pc, #0x14]", "r3"), 0x14)
        self.assertEqual(parse_pc_ldr_operand("r2, [pc, #24]", "r2"), 24)
        with self.assertRaises(ValueError):
            parse_pc_ldr_operand("r2, [r3, #0x18]", "r2")


class TableLookupResolutionTests(unittest.TestCase):
    def test_resolves_literal_table_word_and_vptr_add_eight(self):
        image = bytearray(0x240)
        instruction_offset = 0x100
        link_base = 0x43541000
        expected_vptr = link_base + 0xB2FE90

        # LDR r3,[PC,#0x14] reads at 0x118; LDR r2,[PC,#0x18] reads at 0x11C.
        struct.pack_into("<I", image, 0x118, 0xF4)
        struct.pack_into("<I", image, 0x11C, 4)

        # ADD r3,PC at 0x104 reads PC=0x108. 0xF4 + 0x108 + 4 = 0x200.
        # LDR r3,[r3,r2] reads the table word at file offset 0x200.
        struct.pack_into("<I", image, 0x200, expected_vptr - 8)

        result = resolve_table_vptr(
            bytes(image), instruction_offset, 0x14, 0x18, link_base
        )

        self.assertEqual(result["table_file_offset"], "0x200")
        self.assertEqual(int(result["table_address"], 0), link_base + 0x200)
        self.assertEqual(int(result["table_word"], 0), expected_vptr - 8)
        self.assertEqual(int(result["vptr_value_after_add_8"], 0), expected_vptr)

    def test_keeps_lookup_unresolved_when_literal_pool_is_outside_image(self):
        result = resolve_table_vptr(b"\x00" * 8, 0, 0x14, 0x18, 0x43541000)
        self.assertIsNone(result["literal1_word"])
        self.assertIsNone(result["literal2_word"])
        self.assertIsNone(result["vptr_value_after_add_8"])


class SeedCollectionTests(unittest.TestCase):
    def test_uses_only_thumb_vtable_methods_and_seeded_direct_bl_targets(self):
        model = {
            "file_size": EXPECTED_IMAGES["a7"]["size"],
            "sha256": EXPECTED_IMAGES["a7"]["sha256"],
            "header_link_base": "0x43541000",
            "typeinfo_objects_and_vtable_refs": [{
                "name": "N6Camera2LC20CPafStateTrackingE",
                "typeinfo_offset": "0x120",
                "base_typeinfo_offset_candidate": None,
                "references": [{
                    "vtable_candidate": True,
                    "cell_offset_hex": "0x3fc",
                    "vtable_address_point_candidate": "0x400",
                    "method_pointer_candidates": [
                        {"slot_index": 1, "code_offset_hex": "0x500", "thumb_bit": True},
                        {"slot_index": 2, "code_offset_hex": "0x600", "thumb_bit": False},
                    ],
                }],
            }],
        }
        classes = extract_catalogue_classes({"a7": model}, "a7", {
            "size": EXPECTED_IMAGES["a7"]["size"],
            "sha256": EXPECTED_IMAGES["a7"]["sha256"],
        })
        codeflow = {
            "functions": [{
                "seed": "0x700",
                "mode": "THUMB",
                "direct_calls": [
                    {
                        "call_kind": "direct", "mnemonic": "bl",
                        "target": "0x800", "target_in_image": True,
                        "instruction": "0x704",
                    },
                    {
                        "call_kind": "indirect", "mnemonic": "blx",
                        "target": "0x900", "target_in_image": True,
                        "instruction": "0x708",
                    },
                ],
            }],
        }

        seeds = collect_seed_entries(classes, codeflow, 0x1000)
        by_offset = {x["offset_hex"]: x for x in seeds}

        self.assertIn("0x500", by_offset)
        self.assertIn("0x800", by_offset)
        self.assertNotIn("0x600", by_offset)
        self.assertNotIn("0x900", by_offset)
        self.assertEqual(by_offset["0x500"]["source_kinds"], ["rtti_vtable_method"])
        self.assertEqual(by_offset["0x800"]["source_kinds"], ["seeded_direct_bl_target"])


class ConstructorSequenceTests(unittest.TestCase):
    def test_validates_receiver_vptr_store_and_parent_call_sequence(self):
        result = validate_instruction_sequence(rows_for_constructor(), 0x100)
        self.assertIsNotNone(result)
        self.assertEqual(result["call_target_offset"], 0x200)
        self.assertEqual(result["instruction_count"], 11)
        self.assertEqual(result["byte_length"], 24)

    def test_rejects_sequence_that_stores_to_wrong_receiver_offset(self):
        rows = rows_for_constructor()
        rows[7] = SimpleNamespace(
            address=0x10E, mnemonic="str", op_str="r3, [r0, #4]",
            size=2, bytes=b"\x00\x00",
        )
        self.assertIsNone(validate_instruction_sequence(rows, 0x100))

    def test_rejects_sequence_without_direct_parent_call(self):
        rows = rows_for_constructor()
        rows[8] = SimpleNamespace(
            address=0x110, mnemonic="blx", op_str="r3",
            size=2, bytes=b"\x00\x00",
        )
        self.assertIsNone(validate_instruction_sequence(rows, 0x100))


class CatalogueExtractionTests(unittest.TestCase):
    def test_matches_parent_slot_one_from_typeinfo_offset(self):
        model = {
            "file_size": EXPECTED_IMAGES["a7"]["size"],
            "sha256": EXPECTED_IMAGES["a7"]["sha256"],
            "header_link_base": "0x43541000",
            "typeinfo_objects_and_vtable_refs": [
                {
                    "name": "BaseState",
                    "typeinfo_offset": "0x100",
                    "references": [{
                        "vtable_candidate": True,
                        "vtable_address_point_candidate": "0x200",
                        "method_pointer_candidates": [{
                            "slot_index": 1,
                            "code_offset_hex": "0x300",
                        }],
                    }],
                },
                {
                    "name": "N6Camera2LC20CPafStateTrackingE",
                    "typeinfo_offset": "0x120",
                    "base_typeinfo_offset_candidate": "0x100",
                    "references": [{
                        "vtable_candidate": True,
                        "cell_offset_hex": "0x3fc",
                        "vtable_address_point_candidate": "0x400",
                        "method_pointer_candidates": [{
                            "slot_index": 1,
                            "code_offset_hex": "0x500",
                            "thumb_bit": True,
                        }],
                    }],
                },
            ],
        }
        classes = extract_catalogue_classes({"a7": model}, "a7", {
            "size": EXPECTED_IMAGES["a7"]["size"],
            "sha256": EXPECTED_IMAGES["a7"]["sha256"],
        })
        derived = next(x for x in classes if x["name"].endswith("CPafStateTrackingE"))
        self.assertEqual(derived["family"], "PhaseAF")
        self.assertEqual(derived["address_point_absolute"], "0x43541400")
        self.assertEqual(derived["base_slot1_code_offset"], "0x300")
        self.assertEqual(derived["methods"]["1"], "0x500")

    def test_rejects_catalogue_hash_mismatch(self):
        model = {
            "file_size": EXPECTED_IMAGES["a7"]["size"],
            "sha256": "bad",
            "header_link_base": "0x43541000",
            "typeinfo_objects_and_vtable_refs": [],
        }
        with self.assertRaises(ValueError):
            extract_catalogue_classes({"a7": model}, "a7", {
                "size": EXPECTED_IMAGES["a7"]["size"],
                "sha256": EXPECTED_IMAGES["a7"]["sha256"],
            })


if __name__ == "__main__":
    unittest.main()
