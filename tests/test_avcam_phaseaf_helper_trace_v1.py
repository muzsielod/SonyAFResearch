import unittest
from tools.avcam_phaseaf_helper_trace_v1 import lit_addr, cond, slots8

class HelperTraceTests(unittest.TestCase):
    def test_thumb_literal_alignment(self):
        self.assertEqual(lit_addr(0x1002,0x10),0x1014)
        self.assertEqual(lit_addr(0x1004,0x0C),0x1014)
    def test_condition_branch_classification(self):
        self.assertTrue(cond("bne"));self.assertTrue(cond("cbz"))
        self.assertFalse(cond("b"));self.assertFalse(cond("bl"));self.assertFalse(cond("bics"))
    def test_slot8_candidate(self):
        rows=[
          {"address":"0x1000","size":2,"mnemonic":"ldr","op_str":"r3, [r0]"},
          {"address":"0x1002","size":2,"mnemonic":"ldr","op_str":"r2, [r3, #0x1c]"},
          {"address":"0x1004","size":2,"mnemonic":"blx","op_str":"r2"}]
        self.assertEqual(len(slots8(rows)),1)
    def test_receiver_can_be_in_another_register(self):
        rows=[
          {"address":"0x2000","size":2,"mnemonic":"ldr","op_str":"r5, [r4]"},
          {"address":"0x2002","size":2,"mnemonic":"ldr","op_str":"r2, [r5, #0x1c]"},
          {"address":"0x2004","size":2,"mnemonic":"blx","op_str":"r2"}]
        self.assertEqual(len(slots8(rows)),1)
    def test_wrong_slot_not_candidate(self):
        rows=[
          {"address":"0x1000","size":2,"mnemonic":"ldr","op_str":"r3, [r0]"},
          {"address":"0x1002","size":2,"mnemonic":"ldr","op_str":"r2, [r3, #0x18]"},
          {"address":"0x1004","size":2,"mnemonic":"blx","op_str":"r2"}]
        self.assertEqual(slots8(rows),[])
    def test_register_mismatch_not_candidate(self):
        rows=[
          {"address":"0x1000","size":2,"mnemonic":"ldr","op_str":"r3, [r0]"},
          {"address":"0x1002","size":2,"mnemonic":"ldr","op_str":"r2, [r3, #0x1c]"},
          {"address":"0x1004","size":2,"mnemonic":"blx","op_str":"r3"}]
        self.assertEqual(slots8(rows),[])

if __name__=="__main__": unittest.main()
