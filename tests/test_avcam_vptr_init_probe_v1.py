import struct
import unittest

from tools.avcam_vptr_init_probe_v1 import decode_thumb_mov_imm, find_mov_pairs


def encode_thumb_mov(kind, rd, imm16):
    opcode = 0xF240 if kind == "movw" else 0xF2C0
    hw1 = opcode | (((imm16 >> 11) & 1) << 10) | ((imm16 >> 12) & 0xF)
    hw2 = (((imm16 >> 8) & 0x7) << 12) | ((rd & 0xF) << 8) | (imm16 & 0xFF)
    return struct.pack("<HH", hw1, hw2)


class DecodeThumbMovTests(unittest.TestCase):
    def test_decodes_movw_immediate(self):
        raw = encode_thumb_mov("movw", 3, 0x0E90)
        self.assertEqual(
            decode_thumb_mov_imm(raw, 0),
            {"kind": "movw", "rd": 3, "imm16": 0x0E90},
        )

    def test_decodes_movt_immediate(self):
        raw = encode_thumb_mov("movt", 3, 0x4407)
        self.assertEqual(
            decode_thumb_mov_imm(raw, 0),
            {"kind": "movt", "rd": 3, "imm16": 0x4407},
        )

    def test_rejects_non_movw_movt(self):
        self.assertIsNone(decode_thumb_mov_imm(b"\x00\xbf\x00\xbf", 0))

    def test_rejects_bad_offset(self):
        self.assertIsNone(decode_thumb_mov_imm(b"\x00\x00", 0))
        self.assertIsNone(decode_thumb_mov_imm(b"\x00\x00\x00\x00", 1))


class MovPairTests(unittest.TestCase):
    def test_finds_same_register_pair(self):
        target = 0x44070E90
        data = b"\x00\xbf" + encode_thumb_mov("movw", 3, target & 0xFFFF)
        data += b"\x00\xbf\x00\xbf"
        data += encode_thumb_mov("movt", 3, target >> 16)
        found = find_mov_pairs(data, target)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["destination_register"], "r3")
        self.assertEqual(found[0]["order"], "MOVW_then_MOVT")

    def test_does_not_pair_different_registers(self):
        target = 0x44070E90
        data = encode_thumb_mov("movw", 2, target & 0xFFFF)
        data += encode_thumb_mov("movt", 3, target >> 16)
        self.assertEqual(find_mov_pairs(data, target), [])


if __name__ == "__main__":
    unittest.main()
