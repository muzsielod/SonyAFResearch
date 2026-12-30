import unittest
from tools.avcam_phaseaf_state_input_followup_v1 import offset, u32, window, conditional
class Tests(unittest.TestCase):
    def test_linked_mapping(self): self.assertEqual(offset(0x43541020,0x1000),(0x20,"linked_address"))
    def test_odd_byte_address_is_just_an_address(self): self.assertEqual(offset(0x43541021,0x1000),(0x21,"linked_address"))
    def test_external(self): self.assertEqual(offset(0xF3C30000,0x1000),(None,"outside_image"))
    def test_u32(self): self.assertEqual(u32(bytes.fromhex("78563412"),0),0x12345678); self.assertIsNone(u32(b"\x00",0))
    def test_window_clip(self): self.assertEqual(window(bytes(range(16)),2,10,20)["length"],16)
    def test_branch_classification(self): self.assertTrue(conditional("bne")); self.assertTrue(conditional("cbz")); self.assertFalse(conditional("b"))
if __name__=="__main__": unittest.main()
