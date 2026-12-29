# A7 / A7 II backup callback function trace

Read-only trace of callback implementations, backup message helpers, and OSAL registration/dispatch routines.
No firmware files are modified or included.

Message IDs: 0x003e014d, 0x003e0150.
Tool SHA-256: 4e27569d7dbbc603085a0d02307752956e74ae73c83ee60ad6e63cd84b3242e2.

## A7

### backup.ko

- SHA-256: 01250b1f9f651979220fa7ce7ebd8a804f9e754842e608bbca42b5c098cdcf6e; size: 94336 bytes.
- Requested functions not found: none.

#### func_cb_sync at 0x5fac (20 bytes, ARM)

Calls:
- 0x5fb8 -> 0x5fb8 (backup_osal_call_func/type28).

Literal references:
- None decoded.

~~~asm
0x5fac: mov       ip, sp [0dc0a0e1]
0x5fb0: push      {fp, ip, lr, pc} [00d82de9]
0x5fb4: sub       fp, ip, #4 [04b04ce2]
0x5fb8: bl        #0x5fb8 [feffffeb] ; reloc=backup_osal_call_func/type28
0x5fbc: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### func_cb_async at 0x5db4 (504 bytes, ARM)

Calls:
- 0x5dcc -> 0x5dcc (backup_osal_call_func/type28).
- 0x5df8 -> 0x5ca4 (no relocation).
- 0x5e40 -> 0x5e40 (osal_valloc_msg_wait/type28).
- 0x5e6c -> 0x5ca4 (no relocation).
- 0x5e88 -> 0x5e88 (backup_logrec/type28).
- 0x5e9c -> 0x5e9c (memcpy/type28).
- 0x5ec0 -> 0x5ec0 (osal_snd_msg/type28).
- 0x5eec -> 0x5ca4 (no relocation).
- 0x5f08 -> 0x5f08 (backup_logrec/type28).
- 0x5f2c -> 0x5f2c (osal_free_msg/type28).
- 0x5f38 -> 0x5f38 (osal_free_msg/type28).
- 0x5f64 -> 0x5ca4 (no relocation).
- 0x5f84 -> 0x5f84 (backup_logrec/type28).

Literal references:
- 0x5dd8 -> 0x5f90; word 00000afe; (unnamed)/type2.
- 0x5dec -> 0x5f94; word 000002dc; (unnamed)/type2.
- 0x5df4 -> 0x5f98; word 00000ad0; (unnamed)/type2.
- 0x5e10 -> 0x5f9c; word 00000b03; (unnamed)/type2.
- 0x5e4c -> 0x5f90; word 00000afe; (unnamed)/type2.
- 0x5e60 -> 0x5f94; word 000002dc; (unnamed)/type2.
- 0x5e68 -> 0x5fa0; word 00000b11; (unnamed)/type2.
- 0x5e70 -> 0x5f9c; word 00000b03; (unnamed)/type2.
- 0x5ecc -> 0x5f90; word 00000afe; (unnamed)/type2.
- 0x5ee0 -> 0x5f94; word 000002dc; (unnamed)/type2.
- 0x5ee8 -> 0x5fa4; word 00000b35; (unnamed)/type2.
- 0x5ef4 -> 0x5f9c; word 00000b03; (unnamed)/type2.
- 0x5f44 -> 0x5f90; word 00000afe; (unnamed)/type2.
- 0x5f58 -> 0x5f94; word 000002dc; (unnamed)/type2.
- 0x5f60 -> 0x5fa8; word 00000b56; (unnamed)/type2.
- 0x5f74 -> 0x5f9c; word 00000b03; (unnamed)/type2.

~~~asm
0x5db4: mov       ip, sp [0dc0a0e1]
0x5db8: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x5dbc: sub       fp, ip, #4 [04b04ce2]
0x5dc0: sub       sp, sp, #0x18 [18d04de2]
0x5dc4: mov       r4, r0 [0040a0e1]
0x5dc8: mov       r5, r1 [0150a0e1]
0x5dcc: bl        #0x5dcc [feffffeb] ; reloc=backup_osal_call_func/type28
0x5dd0: subs      r7, r0, #0 [007050e2]
0x5dd4: beq       #0x5e18 [0f00000a]
0x5dd8: ldr       r3, [pc, #0x1b0] [b0319fe5]
0x5ddc: mov       r0, #0x3e [3e00a0e3]
0x5de0: mov       r1, #0 [0010a0e3]
0x5de4: mov       r2, #1 [0120a0e3]
0x5de8: str       r3, [sp] [00308de5]
0x5dec: ldr       r3, [pc, #0x1a0] [a0319fe5]
0x5df0: stmib     sp, {r3, r5} [28008de9]
0x5df4: ldr       r3, [pc, #0x19c] [9c319fe5]
0x5df8: bl        #0x5ca4 [a9ffffeb]
0x5dfc: mov       r2, #0 [0020a0e3]
0x5e00: mov       r0, #0x81 [8100a0e3]
0x5e04: str       r2, [sp] [00208de5]
0x5e08: str       r2, [sp, #4] [04208de5]
0x5e0c: mov       r3, r5 [0530a0e1]
0x5e10: ldr       r1, [pc, #0x184] [84119fe5]
0x5e14: b         #0x5e88 [1b0000ea]
0x5e18: ldrb      r2, [r4, #0x11] [1120d4e5]
0x5e1c: sub       r1, fp, #0x20 [20104be2]
0x5e20: ldrb      r3, [r4, #0x10] [1030d4e5]
0x5e24: ldrb      r0, [r4, #0x13] [1300d4e5]
0x5e28: orr       r3, r3, r2, lsl #8 [023483e1]
0x5e2c: ldrb      r2, [r4, #0x12] [1220d4e5]
0x5e30: orr       r3, r3, r2, lsl #16 [023883e1]
0x5e34: mov       r2, #0x40 [4020a0e3]
0x5e38: orr       r0, r3, r0, lsl #24 [000c83e1]
0x5e3c: mov       r3, #1 [0130a0e3]
0x5e40: bl        #0x5e40 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x5e44: subs      r6, r0, #0 [006050e2]
0x5e48: beq       #0x5e90 [1000000a]
0x5e4c: ldr       r3, [pc, #0x13c] [3c319fe5]
0x5e50: mov       r0, #0x3e [3e00a0e3]
0x5e54: mov       r1, r7 [0710a0e1]
0x5e58: mov       r2, #1 [0120a0e3]
0x5e5c: str       r3, [sp] [00308de5]
0x5e60: ldr       r3, [pc, #0x12c] [2c319fe5]
0x5e64: stmib     sp, {r3, r6} [48008de9]
0x5e68: ldr       r3, [pc, #0x130] [30319fe5]
0x5e6c: bl        #0x5ca4 [8cffffeb]
0x5e70: ldr       r1, [pc, #0x124] [24119fe5]
0x5e74: mov       r0, #0x81 [8100a0e3]
0x5e78: mov       r2, #1 [0120a0e3]
0x5e7c: mov       r3, r6 [0630a0e1]
0x5e80: str       r7, [sp] [00708de5]
0x5e84: str       r7, [sp, #4] [04708de5]
0x5e88: bl        #0x5e88 [feffffeb] ; reloc=backup_logrec/type28
0x5e8c: b         #0x5f30 [270000ea]
0x5e90: mov       r1, r4 [0410a0e1]
0x5e94: mov       r2, #0x40 [4020a0e3]
0x5e98: ldr       r0, [fp, #-0x20] [20001be5]
0x5e9c: bl        #0x5e9c [feffffeb] ; reloc=memcpy/type28
0x5ea0: ldrb      r2, [r4, #0x11] [1120d4e5]
0x5ea4: ldrb      r3, [r4, #0x10] [1030d4e5]
0x5ea8: ldrb      r0, [r4, #0x13] [1300d4e5]
0x5eac: orr       r3, r3, r2, lsl #8 [023483e1]
0x5eb0: ldrb      r2, [r4, #0x12] [1220d4e5]
0x5eb4: ldr       r1, [fp, #-0x20] [20101be5]
0x5eb8: orr       r3, r3, r2, lsl #16 [023883e1]
0x5ebc: orr       r0, r3, r0, lsl #24 [000c83e1]
0x5ec0: bl        #0x5ec0 [feffffeb] ; reloc=osal_snd_msg/type28
0x5ec4: subs      r7, r0, #0 [007050e2]
0x5ec8: beq       #0x5f30 [1800000a]
0x5ecc: ldr       r3, [pc, #0xbc] [bc309fe5]
0x5ed0: mov       r0, #0x3e [3e00a0e3]
0x5ed4: mov       r1, r6 [0610a0e1]
0x5ed8: mov       r2, #1 [0120a0e3]
0x5edc: str       r3, [sp] [00308de5]
0x5ee0: ldr       r3, [pc, #0xac] [ac309fe5]
0x5ee4: stmib     sp, {r3, r7} [88008de9]
0x5ee8: ldr       r3, [pc, #0xb4] [b4309fe5]
0x5eec: bl        #0x5ca4 [6cffffeb]
0x5ef0: mov       r0, #0x81 [8100a0e3]
0x5ef4: ldr       r1, [pc, #0xa0] [a0109fe5]
0x5ef8: mov       r2, #2 [0220a0e3]
0x5efc: mov       r3, r7 [0730a0e1]
0x5f00: str       r6, [sp] [00608de5]
0x5f04: str       r6, [sp, #4] [04608de5]
0x5f08: bl        #0x5f08 [feffffeb] ; reloc=backup_logrec/type28
0x5f0c: ldrb      r2, [r4, #0x11] [1120d4e5]
0x5f10: ldrb      r3, [r4, #0x10] [1030d4e5]
0x5f14: ldrb      r0, [r4, #0x13] [1300d4e5]
0x5f18: orr       r3, r3, r2, lsl #8 [023483e1]
0x5f1c: ldrb      r2, [r4, #0x12] [1220d4e5]
0x5f20: ldr       r1, [fp, #-0x20] [20101be5]
0x5f24: orr       r3, r3, r2, lsl #16 [023883e1]
0x5f28: orr       r0, r3, r0, lsl #24 [000c83e1]
0x5f2c: bl        #0x5f2c [feffffeb] ; reloc=osal_free_msg/type28
0x5f30: mov       r1, r4 [0410a0e1]
0x5f34: mov       r0, r5 [0500a0e1]
0x5f38: bl        #0x5f38 [feffffeb] ; reloc=osal_free_msg/type28
0x5f3c: subs      r4, r0, #0 [004050e2]
0x5f40: beq       #0x5f88 [1000000a]
0x5f44: ldr       r3, [pc, #0x44] [44309fe5]
0x5f48: mov       r0, #0x3e [3e00a0e3]
0x5f4c: mov       r1, #0 [0010a0e3]
0x5f50: mov       r2, #1 [0120a0e3]
0x5f54: str       r3, [sp] [00308de5]
0x5f58: ldr       r3, [pc, #0x34] [34309fe5]
0x5f5c: stmib     sp, {r3, r4, r5} [38008de9]
0x5f60: ldr       r3, [pc, #0x40] [40309fe5]
0x5f64: bl        #0x5ca4 [4effffeb]
0x5f68: mov       r3, #0 [0030a0e3]
0x5f6c: mov       r0, #0x81 [8100a0e3]
0x5f70: str       r3, [sp, #4] [04308de5]
0x5f74: ldr       r1, [pc, #0x20] [20109fe5]
0x5f78: mov       r2, #3 [0320a0e3]
0x5f7c: mov       r3, r4 [0430a0e1]
0x5f80: str       r5, [sp] [00508de5]
0x5f84: bl        #0x5f84 [feffffeb] ; reloc=backup_logrec/type28
0x5f88: sub       sp, fp, #0x1c [1cd04be2]
0x5f8c: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x5f90: strdeq    r0, r1, [r0], -lr [fe0a0000] ; reloc=(unnamed)/type2
0x5f94: ldrdeq    r0, r1, [r0], -ip [dc020000] ; reloc=(unnamed)/type2
0x5f98: ldrdeq    r0, r1, [r0], -r0 [d00a0000] ; reloc=(unnamed)/type2
0x5f9c: andeq     r0, r0, r3, lsl #22 [030b0000] ; reloc=(unnamed)/type2
0x5fa0: andeq     r0, r0, r1, lsl fp [110b0000] ; reloc=(unnamed)/type2
0x5fa4: andeq     r0, r0, r5, lsr fp [350b0000] ; reloc=(unnamed)/type2
0x5fa8: andeq     r0, r0, r6, asr fp [560b0000] ; reloc=(unnamed)/type2
~~~

#### backup_async_msg at 0x2bec (952 bytes, ARM)

Calls:
- 0x2c24 -> 0x2c24 (osal_dynamic_id/type28).
- 0x2c50 -> 0x26d4 (no relocation).
- 0x2c7c -> 0x2c7c (osal_valloc_msg_wait/type28).
- 0x2ca8 -> 0x26d4 (no relocation).
- 0x2da0 -> 0x2da0 (osal_reg_msg_queue_cb/type28).
- 0x2dcc -> 0x26d4 (no relocation).
- 0x2df8 -> 0x2df8 (osal_snd_msg/type28).
- 0x2e2c -> 0x26d4 (no relocation).
- 0x2e48 -> 0x2e48 (backup_logrec/type28).
- 0x2e6c -> 0x2e6c (osal_unreg_msg_queue_cb/type28).
- 0x2e90 -> 0x26d4 (no relocation).
- 0x2eac -> 0x2eac (backup_logrec/type28).
- 0x2eb8 -> 0x2eb8 (osal_free_msg/type28).
- 0x2ee4 -> 0x26d4 (no relocation).
- 0x2f04 -> 0x2f04 (backup_logrec/type28).
- 0x2f14 -> 0x2f14 (osal_dynamic_id/type28).
- 0x2f40 -> 0x26d4 (no relocation).
- 0x2f60 -> 0x2f60 (backup_logrec/type28).

Literal references:
- 0x2c30 -> 0x2f78; word 000004a8; (unnamed)/type2.
- 0x2c44 -> 0x2f7c; word 0000016c; (unnamed)/type2.
- 0x2c4c -> 0x2f80; word 00000563; (unnamed)/type2.
- 0x2c64 -> 0x2f84; word 0000058a; (unnamed)/type2.
- 0x2c88 -> 0x2f78; word 000004a8; (unnamed)/type2.
- 0x2c9c -> 0x2f7c; word 0000016c; (unnamed)/type2.
- 0x2ca4 -> 0x2f88; word 00000509; (unnamed)/type2.
- 0x2cb8 -> 0x2f84; word 0000058a; (unnamed)/type2.
- 0x2d98 -> 0x2f8c; word 00000000; backup_async_helper/type2.
- 0x2dac -> 0x2f78; word 000004a8; (unnamed)/type2.
- 0x2dc0 -> 0x2f7c; word 0000016c; (unnamed)/type2.
- 0x2dc8 -> 0x2f90; word 0000059b; (unnamed)/type2.
- 0x2de4 -> 0x2f84; word 0000058a; (unnamed)/type2.
- 0x2e08 -> 0x2f78; word 000004a8; (unnamed)/type2.
- 0x2e10 -> 0x2f7c; word 0000016c; (unnamed)/type2.
- 0x2e1c -> 0x2f94; word 000005c5; (unnamed)/type2.
- 0x2e34 -> 0x2f84; word 0000058a; (unnamed)/type2.
- 0x2e84 -> 0x2f98; word 0000047c; (unnamed)/type2.
- 0x2e94 -> 0x2f84; word 0000058a; (unnamed)/type2.
- 0x2ec4 -> 0x2f78; word 000004a8; (unnamed)/type2.
- 0x2ed8 -> 0x2f7c; word 0000016c; (unnamed)/type2.
- 0x2ee0 -> 0x2f9c; word 000004c1; (unnamed)/type2.
- 0x2ee8 -> 0x2f84; word 0000058a; (unnamed)/type2.
- 0x2f20 -> 0x2f78; word 000004a8; (unnamed)/type2.
- 0x2f34 -> 0x2f7c; word 0000016c; (unnamed)/type2.
- 0x2f3c -> 0x2fa0; word 000004e3; (unnamed)/type2.
- 0x2f44 -> 0x2f84; word 0000058a; (unnamed)/type2.

~~~asm
0x2bec: mov       ip, sp [0dc0a0e1]
0x2bf0: str       r3, [sp, #-4]! [04302de5]
0x2bf4: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x2bf8: sub       fp, ip, #8 [08b04ce2]
0x2bfc: sub       sp, sp, #0x20 [20d04de2]
0x2c00: mov       sb, r0 [0090a0e1]
0x2c04: mov       r7, r1 [0170a0e1]
0x2c08: mov       r8, r2 [0280a0e1]
0x2c0c: mov       r0, #0x2a [2a00a0e3]
0x2c10: mov       r1, #0x3e [3e10a0e3]
0x2c14: sub       r2, fp, #0x30 [30204be2]
0x2c18: add       r3, fp, #8 [08308be2]
0x2c1c: ldr       sl, [fp, #4] [04a09be5]
0x2c20: str       r3, [fp, #-0x2c] [2c300be5]
0x2c24: bl        #0x2c24 [feffffeb] ; reloc=osal_dynamic_id/type28
0x2c28: subs      r5, r0, #0 [005050e2]
0x2c2c: beq       #0x2c6c [0e00000a]
0x2c30: ldr       r3, [pc, #0x340] [40339fe5]
0x2c34: mov       r0, #0x3e [3e00a0e3]
0x2c38: mov       r1, #0 [0010a0e3]
0x2c3c: mov       r2, #1 [0120a0e3]
0x2c40: str       r3, [sp] [00308de5]
0x2c44: ldr       r3, [pc, #0x330] [30339fe5]
0x2c48: stmib     sp, {r3, r5} [28008de9]
0x2c4c: ldr       r3, [pc, #0x32c] [2c339fe5]
0x2c50: bl        #0x26d4 [9ffeffeb]
0x2c54: mov       r2, #0 [0020a0e3]
0x2c58: mov       r0, #0x81 [8100a0e3]
0x2c5c: str       r2, [sp] [00208de5]
0x2c60: str       r2, [sp, #4] [04208de5]
0x2c64: ldr       r1, [pc, #0x318] [18139fe5]
0x2c68: b         #0x2f5c [bb0000ea]
0x2c6c: mov       r0, r7 [0700a0e1]
0x2c70: sub       r1, fp, #0x34 [34104be2]
0x2c74: mov       r2, #0x40 [4020a0e3]
0x2c78: mov       r3, #1 [0130a0e3]
0x2c7c: bl        #0x2c7c [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x2c80: subs      r6, r0, #0 [006050e2]
0x2c84: beq       #0x2cc8 [0f00000a]
0x2c88: ldr       r3, [pc, #0x2e8] [e8329fe5]
0x2c8c: mov       r0, #0x3e [3e00a0e3]
0x2c90: mov       r1, r5 [0510a0e1]
0x2c94: mov       r2, #1 [0120a0e3]
0x2c98: str       r3, [sp] [00308de5]
0x2c9c: ldr       r3, [pc, #0x2d8] [d8329fe5]
0x2ca0: stmib     sp, {r3, r6} [48008de9]
0x2ca4: ldr       r3, [pc, #0x2dc] [dc329fe5]
0x2ca8: bl        #0x26d4 [89feffeb]
0x2cac: str       r5, [sp] [00508de5]
0x2cb0: str       r5, [sp, #4] [04508de5]
0x2cb4: mov       r0, #0x81 [8100a0e3]
0x2cb8: ldr       r1, [pc, #0x2c4] [c4129fe5]
0x2cbc: mov       r2, #1 [0120a0e3]
0x2cc0: mov       r3, r6 [0630a0e1]
0x2cc4: b         #0x2f04 [8e0000ea]
0x2cc8: ldr       r4, [fp, #-0x34] [34401be5]
0x2ccc: ubfx      r3, r8, #8, #8 [5834e7e7]
0x2cd0: strb      r8, [r4] [0080c4e5]
0x2cd4: strb      r3, [r4, #1] [0130c4e5]
0x2cd8: ubfx      r3, r8, #0x10, #8 [5838e7e7]
0x2cdc: strb      r6, [r4, #4] [0460c4e5]
0x2ce0: lsr       r8, r8, #0x18 [288ca0e1]
0x2ce4: strb      r3, [r4, #2] [0230c4e5]
0x2ce8: ubfx      r3, sl, #8, #8 [5a34e7e7]
0x2cec: strb      r8, [r4, #3] [0380c4e5]
0x2cf0: strb      r3, [r4, #9] [0930c4e5]
0x2cf4: ubfx      r3, sl, #0x10, #8 [5a38e7e7]
0x2cf8: strb      r6, [r4, #5] [0560c4e5]
0x2cfc: strb      r3, [r4, #0xa] [0a30c4e5]
0x2d00: lsr       r3, sl, #0x18 [2a3ca0e1]
0x2d04: strb      r6, [r4, #6] [0660c4e5]
0x2d08: strb      r3, [r4, #0xb] [0b30c4e5]
0x2d0c: ubfx      r3, r7, #8, #8 [5734e7e7]
0x2d10: strb      r6, [r4, #7] [0760c4e5]
0x2d14: strb      r3, [r4, #0xd] [0d30c4e5]
0x2d18: ubfx      r3, r7, #0x10, #8 [5738e7e7]
0x2d1c: strb      sl, [r4, #8] [08a0c4e5]
0x2d20: strb      r3, [r4, #0xe] [0e30c4e5]
0x2d24: lsr       r3, r7, #0x18 [273ca0e1]
0x2d28: strb      r7, [r4, #0xc] [0c70c4e5]
0x2d2c: strb      r3, [r4, #0xf] [0f30c4e5]
0x2d30: ldr       r0, [fp, #-0x30] [30001be5]
0x2d34: ubfx      r3, r0, #8, #8 [5034e7e7]
0x2d38: strb      r3, [r4, #0x11] [1130c4e5]
0x2d3c: strb      r0, [r4, #0x10] [1000c4e5]
0x2d40: ubfx      r3, r0, #0x10, #8 [5038e7e7]
0x2d44: strb      r3, [r4, #0x12] [1230c4e5]
0x2d48: lsr       r3, r0, #0x18 [203ca0e1]
0x2d4c: strb      r3, [r4, #0x13] [1330c4e5]
0x2d50: b         #0x2d8c [0d0000ea]
0x2d54: ldr       r3, [fp, #-0x2c] [2c301be5]
0x2d58: add       r2, r3, #4 [042083e2]
0x2d5c: str       r2, [fp, #-0x2c] [2c200be5]
0x2d60: ldrb      r1, [r3] [0010d3e5]
0x2d64: add       r2, r6, #6 [062086e2]
0x2d68: add       r6, r6, #1 [016086e2]
0x2d6c: strb      r1, [r4, r2, lsl #2] [0211c4e7]
0x2d70: add       r2, r4, r2, lsl #2 [022184e0]
0x2d74: ldrb      r1, [r3, #1] [0110d3e5]
0x2d78: strb      r1, [r2, #1] [0110c2e5]
0x2d7c: ldrb      r1, [r3, #2] [0210d3e5]
0x2d80: strb      r1, [r2, #2] [0210c2e5]
0x2d84: ldrb      r3, [r3, #3] [0330d3e5]
0x2d88: strb      r3, [r2, #3] [0330c2e5]
0x2d8c: cmp       r6, sl [0a0056e1]
0x2d90: blt       #0x2d54 [efffffba]
0x2d94: add       r1, r4, #0x14 [141084e2]
0x2d98: ldr       r2, [pc, #0x1ec] [ec219fe5]
0x2d9c: mov       r3, #0 [0030a0e3]
0x2da0: bl        #0x2da0 [feffffeb] ; reloc=osal_reg_msg_queue_cb/type28
0x2da4: subs      r6, r0, #0 [006050e2]
0x2da8: beq       #0x2df0 [1000000a]
0x2dac: ldr       r3, [pc, #0x1c4] [c4319fe5]
0x2db0: mov       r0, #0x3e [3e00a0e3]
0x2db4: mov       r1, #0 [0010a0e3]
0x2db8: mov       r2, #1 [0120a0e3]
0x2dbc: str       r3, [sp] [00308de5]
0x2dc0: ldr       r3, [pc, #0x1b4] [b4319fe5]
0x2dc4: stmib     sp, {r3, r6} [48008de9]
0x2dc8: ldr       r3, [pc, #0x1c0] [c0319fe5]
0x2dcc: bl        #0x26d4 [40feffeb]
0x2dd0: mov       r3, #0 [0030a0e3]
0x2dd4: mov       r0, #0x81 [8100a0e3]
0x2dd8: str       r3, [sp] [00308de5]
0x2ddc: str       r3, [sp, #4] [04308de5]
0x2de0: mov       r2, #2 [0220a0e3]
0x2de4: ldr       r1, [pc, #0x198] [98119fe5]
0x2de8: mov       r3, r6 [0630a0e1]
0x2dec: b         #0x2eac [2e0000ea]
0x2df0: mov       r0, r7 [0700a0e1]
0x2df4: ldr       r1, [fp, #-0x34] [34101be5]
0x2df8: bl        #0x2df8 [feffffeb] ; reloc=osal_snd_msg/type28
0x2dfc: subs      r5, r0, #0 [005050e2]
0x2e00: streq     r5, [sb] [00508905]
0x2e04: beq       #0x2f6c [5800000a]
0x2e08: ldr       r8, [pc, #0x168] [68819fe5]
0x2e0c: mov       r0, #0x3e [3e00a0e3]
0x2e10: ldr       sl, [pc, #0x164] [64a19fe5]
0x2e14: mov       r1, r6 [0610a0e1]
0x2e18: mov       r2, #1 [0120a0e3]
0x2e1c: ldr       r3, [pc, #0x170] [70319fe5]
0x2e20: str       r8, [sp] [00808de5]
0x2e24: str       sl, [sp, #4] [04a08de5]
0x2e28: str       r5, [sp, #8] [08508de5]
0x2e2c: bl        #0x26d4 [28feffeb]
0x2e30: mov       r0, #0x81 [8100a0e3]
0x2e34: ldr       r1, [pc, #0x148] [48119fe5]
0x2e38: mov       r2, #3 [0320a0e3]
0x2e3c: mov       r3, r5 [0530a0e1]
0x2e40: str       r6, [sp] [00608de5]
0x2e44: str       r6, [sp, #4] [04608de5]
0x2e48: bl        #0x2e48 [feffffeb] ; reloc=backup_logrec/type28
0x2e4c: ldrb      r2, [r4, #0x15] [1520d4e5]
0x2e50: ldrb      r3, [r4, #0x14] [1430d4e5]
0x2e54: ldrb      r1, [r4, #0x17] [1710d4e5]
0x2e58: orr       r3, r3, r2, lsl #8 [023483e1]
0x2e5c: ldrb      r2, [r4, #0x16] [1620d4e5]
0x2e60: ldr       r0, [fp, #-0x30] [30001be5]
0x2e64: orr       r3, r3, r2, lsl #16 [023883e1]
0x2e68: orr       r1, r3, r1, lsl #24 [011c83e1]
0x2e6c: bl        #0x2e6c [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x2e70: subs      r4, r0, #0 [004050e2]
0x2e74: beq       #0x2eb0 [0d00000a]
0x2e78: mov       r0, #0x3e [3e00a0e3]
0x2e7c: mov       r1, r6 [0610a0e1]
0x2e80: mov       r2, #1 [0120a0e3]
0x2e84: ldr       r3, [pc, #0x10c] [0c319fe5]
0x2e88: stm       sp, {r8, sl} [00058de8]
0x2e8c: str       r4, [sp, #8] [08408de5]
0x2e90: bl        #0x26d4 [0ffeffeb]
0x2e94: ldr       r1, [pc, #0xe8] [e8109fe5]
0x2e98: mov       r0, #0x81 [8100a0e3]
0x2e9c: mov       r2, #4 [0420a0e3]
0x2ea0: mov       r3, r4 [0430a0e1]
0x2ea4: str       r6, [sp] [00608de5]
0x2ea8: str       r6, [sp, #4] [04608de5]
0x2eac: bl        #0x2eac [feffffeb] ; reloc=backup_logrec/type28
0x2eb0: mov       r0, r7 [0700a0e1]
0x2eb4: ldr       r1, [fp, #-0x34] [34101be5]
0x2eb8: bl        #0x2eb8 [feffffeb] ; reloc=osal_free_msg/type28
0x2ebc: subs      r4, r0, #0 [004050e2]
0x2ec0: beq       #0x2f08 [1000000a]
0x2ec4: ldr       r3, [pc, #0xac] [ac309fe5]
0x2ec8: mov       r0, #0x3e [3e00a0e3]
0x2ecc: mov       r1, #0 [0010a0e3]
0x2ed0: mov       r2, #1 [0120a0e3]
0x2ed4: str       r3, [sp] [00308de5]
0x2ed8: ldr       r3, [pc, #0x9c] [9c309fe5]
0x2edc: stmib     sp, {r3, r4} [18008de9]
0x2ee0: ldr       r3, [pc, #0xb4] [b4309fe5]
0x2ee4: bl        #0x26d4 [fafdffeb]
0x2ee8: ldr       r1, [pc, #0x94] [94109fe5]
0x2eec: mov       r3, #0 [0030a0e3]
0x2ef0: mov       r0, #0x81 [8100a0e3]
0x2ef4: str       r3, [sp] [00308de5]
0x2ef8: mov       r2, #5 [0520a0e3]
0x2efc: str       r3, [sp, #4] [04308de5]
0x2f00: mov       r3, r4 [0430a0e1]
0x2f04: bl        #0x2f04 [feffffeb] ; reloc=backup_logrec/type28
0x2f08: mov       r0, #0x4a [4a00a0e3]
0x2f0c: mov       r1, #0 [0010a0e3]
0x2f10: ldr       r2, [fp, #-0x30] [30201be5]
0x2f14: bl        #0x2f14 [feffffeb] ; reloc=osal_dynamic_id/type28
0x2f18: subs      r5, r0, #0 [005050e2]
0x2f1c: beq       #0x2f64 [1000000a]
0x2f20: ldr       r3, [pc, #0x50] [50309fe5]
0x2f24: mov       r0, #0x3e [3e00a0e3]
0x2f28: mov       r1, #0 [0010a0e3]
0x2f2c: mov       r2, #1 [0120a0e3]
0x2f30: str       r3, [sp] [00308de5]
0x2f34: ldr       r3, [pc, #0x40] [40309fe5]
0x2f38: stmib     sp, {r3, r5} [28008de9]
0x2f3c: ldr       r3, [pc, #0x5c] [5c309fe5]
0x2f40: bl        #0x26d4 [e3fdffeb]
0x2f44: ldr       r1, [pc, #0x38] [38109fe5]
0x2f48: mov       r0, #0x81 [8100a0e3]
0x2f4c: mov       r2, #6 [0620a0e3]
0x2f50: mov       r3, #0 [0030a0e3]
0x2f54: str       r3, [sp] [00308de5]
0x2f58: str       r3, [sp, #4] [04308de5]
0x2f5c: mov       r3, r5 [0530a0e1]
0x2f60: bl        #0x2f60 [feffffeb] ; reloc=backup_logrec/type28
0x2f64: mvn       r3, #1 [0130e0e3]
0x2f68: str       r3, [sb] [003089e5]
0x2f6c: mov       r0, r5 [0500a0e1]
0x2f70: sub       sp, fp, #0x28 [28d04be2]
0x2f74: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x2f78: andeq     r0, r0, r8, lsr #9 [a8040000] ; reloc=(unnamed)/type2
0x2f7c: andeq     r0, r0, ip, ror #2 [6c010000] ; reloc=(unnamed)/type2
0x2f80: andeq     r0, r0, r3, ror #10 [63050000] ; reloc=(unnamed)/type2
0x2f84: andeq     r0, r0, sl, lsl #11 [8a050000] ; reloc=(unnamed)/type2
0x2f88: andeq     r0, r0, sb, lsl #10 [09050000] ; reloc=(unnamed)/type2
0x2f8c: andeq     r0, r0, r0 [00000000] ; reloc=backup_async_helper/type2
0x2f90: muleq     r0, fp, r5 [9b050000] ; reloc=(unnamed)/type2
0x2f94: andeq     r0, r0, r5, asr #11 [c5050000] ; reloc=(unnamed)/type2
0x2f98: andeq     r0, r0, ip, ror r4 [7c040000] ; reloc=(unnamed)/type2
0x2f9c: andeq     r0, r0, r1, asr #9 [c1040000] ; reloc=(unnamed)/type2
0x2fa0: andeq     r0, r0, r3, ror #9 [e3040000] ; reloc=(unnamed)/type2
~~~

#### backup_sharedcb_send_msg at 0x3610 (340 bytes, ARM)

Calls:
- 0x3650 -> 0x3650 (osal_valloc_msg_wait/type28).
- 0x3684 -> 0x32a4 (no relocation).
- 0x36f8 -> 0x36f8 (memcpy/type28).
- 0x3704 -> 0x3704 (osal_snd_msg/type28).
- 0x3734 -> 0x32a4 (no relocation).
- 0x3740 -> 0x3740 (osal_free_msg/type28).

Literal references:
- 0x3638 -> 0x3750; word 003e414e; no relocation.
- 0x365c -> 0x3754; word 00000605; (unnamed)/type2.
- 0x3678 -> 0x3758; word 00000194; (unnamed)/type2.
- 0x3680 -> 0x375c; word 0000062f; (unnamed)/type2.
- 0x36fc -> 0x3750; word 003e414e; no relocation.
- 0x3710 -> 0x3754; word 00000605; (unnamed)/type2.
- 0x3728 -> 0x3758; word 00000194; (unnamed)/type2.
- 0x3730 -> 0x3760; word 0000065d; (unnamed)/type2.
- 0x3738 -> 0x3750; word 003e414e; no relocation.

~~~asm
0x3610: mov       ip, sp [0dc0a0e1]
0x3614: push      {r4, r5, r6, r7, r8, fp, ip, lr, pc} [f0d92de9]
0x3618: sub       fp, ip, #4 [04b04ce2]
0x361c: sub       sp, sp, #0x1c [1cd04de2]
0x3620: add       r6, r1, #0xd [0d6081e2]
0x3624: mov       r5, r0 [0050a0e1]
0x3628: cmp       r6, #0x800 [020b56e3]
0x362c: mov       r4, r1 [0140a0e1]
0x3630: movge     r6, #0xd [0d60a0a3]
0x3634: mov       r8, r2 [0280a0e1]
0x3638: ldr       r0, [pc, #0x110] [10019fe5]
0x363c: sub       r1, fp, #0x28 [28104be2]
0x3640: mov       r2, r6 [0620a0e1]
0x3644: mov       r3, #1 [0130a0e3]
0x3648: movlt     r7, #1 [0170a0b3]
0x364c: movge     r7, #0 [0070a0a3]
0x3650: bl        #0x3650 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x3654: cmp       r0, #0 [000050e3]
0x3658: beq       #0x3690 [0c00000a]
0x365c: ldr       r3, [pc, #0xf0] [f0309fe5]
0x3660: mov       r1, #0 [0010a0e3]
0x3664: str       r0, [sp, #8] [08008de5]
0x3668: mov       r2, #1 [0120a0e3]
0x366c: mov       r0, #0x3e [3e00a0e3]
0x3670: str       r6, [sp, #0xc] [0c608de5]
0x3674: str       r3, [sp] [00308de5]
0x3678: ldr       r3, [pc, #0xd8] [d8309fe5]
0x367c: str       r3, [sp, #4] [04308de5]
0x3680: ldr       r3, [pc, #0xd4] [d4309fe5]
0x3684: bl        #0x32a4 [06ffffeb]
0x3688: mvn       r0, #0x7e [7e00e0e3]
0x368c: b         #0x3748 [2d0000ea]
0x3690: ldr       r0, [fp, #-0x28] [28001be5]
0x3694: cmp       r7, #0 [000057e3]
0x3698: ubfx      r3, r5, #8, #8 [5534e7e7]
0x369c: strb      r5, [r0] [0050c0e5]
0x36a0: strb      r3, [r0, #1] [0130c0e5]
0x36a4: ubfx      r3, r5, #0x10, #8 [5538e7e7]
0x36a8: strb      r4, [r0, #4] [0440c0e5]
0x36ac: lsr       r5, r5, #0x18 [255ca0e1]
0x36b0: strb      r3, [r0, #2] [0230c0e5]
0x36b4: ubfx      r3, r4, #8, #8 [5434e7e7]
0x36b8: strb      r5, [r0, #3] [0350c0e5]
0x36bc: strb      r3, [r0, #5] [0530c0e5]
0x36c0: ubfx      r3, r4, #0x10, #8 [5438e7e7]
0x36c4: strb      r7, [r0, #8] [0870c0e5]
0x36c8: strb      r3, [r0, #6] [0630c0e5]
0x36cc: lsr       r3, r4, #0x18 [243ca0e1]
0x36d0: strb      r3, [r0, #7] [0730c0e5]
0x36d4: mov       r3, #0 [0030a0e3]
0x36d8: strb      r3, [r0, #9] [0930c0e5]
0x36dc: strb      r3, [r0, #0xa] [0a30c0e5]
0x36e0: lsr       r3, r7, #0x18 [273ca0e1]
0x36e4: strb      r3, [r0, #0xb] [0b30c0e5]
0x36e8: beq       #0x36fc [0300000a]
0x36ec: add       r0, r0, #0xc [0c0080e2]
0x36f0: mov       r1, r8 [0810a0e1]
0x36f4: mov       r2, r4 [0420a0e1]
0x36f8: bl        #0x36f8 [feffffeb] ; reloc=memcpy/type28
0x36fc: ldr       r0, [pc, #0x4c] [4c009fe5]
0x3700: ldr       r1, [fp, #-0x28] [28101be5]
0x3704: bl        #0x3704 [feffffeb] ; reloc=osal_snd_msg/type28
0x3708: cmp       r0, #0 [000050e3]
0x370c: beq       #0x3748 [0d00000a]
0x3710: ldr       r3, [pc, #0x3c] [3c309fe5]
0x3714: mov       r1, #0 [0010a0e3]
0x3718: str       r0, [sp, #8] [08008de5]
0x371c: mov       r2, #1 [0120a0e3]
0x3720: mov       r0, #0x3e [3e00a0e3]
0x3724: str       r3, [sp] [00308de5]
0x3728: ldr       r3, [pc, #0x28] [28309fe5]
0x372c: str       r3, [sp, #4] [04308de5]
0x3730: ldr       r3, [pc, #0x28] [28309fe5]
0x3734: bl        #0x32a4 [dafeffeb]
0x3738: ldr       r0, [pc, #0x10] [10009fe5]
0x373c: ldr       r1, [fp, #-0x28] [28101be5]
0x3740: bl        #0x3740 [feffffeb] ; reloc=osal_free_msg/type28
0x3744: mov       r0, #0 [0000a0e3]
0x3748: sub       sp, fp, #0x20 [20d04be2]
0x374c: ldm       sp, {r4, r5, r6, r7, r8, fp, sp, pc} [f0a99de8]
0x3750: eorseq    r4, lr, lr, asr #2 [4e413e00]
0x3754: andeq     r0, r0, r5, lsl #12 [05060000] ; reloc=(unnamed)/type2
0x3758: muleq     r0, r4, r1 [94010000] ; reloc=(unnamed)/type2
0x375c: andeq     r0, r0, pc, lsr #12 [2f060000] ; reloc=(unnamed)/type2
0x3760: andeq     r0, r0, sp, asr r6 [5d060000] ; reloc=(unnamed)/type2
~~~

#### Backup_reg_cb at 0x3764 (376 bytes, ARM)

Calls:
- 0x37b8 -> 0x37b8 (__udif_kmalloc/type28).
- 0x37d0 -> 0x37d0 (kmem_cache_alloc/type28).
- 0x37e0 -> 0x37e0 (kmalloc_add_trace/type28).
- 0x380c -> 0x32a4 (no relocation).
- 0x383c -> 0x383c (memcpy/type28).
- 0x3850 -> 0x3850 (osal_reg_msg_queue_cb/type28).
- 0x3878 -> 0x3878 (__udif_kfree/type28).
- 0x3884 -> 0x3884 (kfree/type28).
- 0x38a8 -> 0x32a4 (no relocation).

Literal references:
- 0x379c -> 0x38b8; word 00000000; udif_km_debug/type2.
- 0x37ac -> 0x38bc; word 000005e6; (unnamed)/type2.
- 0x37c4 -> 0x38c0; word 00000000; malloc_sizes/type2.
- 0x37ec -> 0x38c4; word 00000605; (unnamed)/type2.
- 0x3800 -> 0x38c8; word 000001ad; (unnamed)/type2.
- 0x3808 -> 0x38cc; word 000005ef; (unnamed)/type2.
- 0x3840 -> 0x38d0; word 003e414e; no relocation.
- 0x3848 -> 0x38d4; word 00000000; backup_sharedcb_helper/type2.
- 0x3864 -> 0x38b8; word 00000000; udif_km_debug/type2.
- 0x3888 -> 0x38c4; word 00000605; (unnamed)/type2.
- 0x389c -> 0x38c8; word 000001ad; (unnamed)/type2.
- 0x38a4 -> 0x38d8; word 0000067e; (unnamed)/type2.

~~~asm
0x3764: mov       ip, sp [0dc0a0e1]
0x3768: push      {r4, r5, r6, fp, ip, lr, pc} [70d82de9]
0x376c: sub       fp, ip, #4 [04b04ce2]
0x3770: sub       sp, sp, #0x14 [14d04de2]
0x3774: ldrb      r2, [r1, #5] [0520d1e5]
0x3778: mov       r5, r0 [0050a0e1]
0x377c: ldrb      r3, [r1, #4] [0430d1e5]
0x3780: mov       r6, r1 [0160a0e1]
0x3784: orr       r3, r3, r2, lsl #8 [023483e1]
0x3788: ldrb      r2, [r1, #6] [0620d1e5]
0x378c: orr       r3, r3, r2, lsl #16 [023883e1]
0x3790: ldrb      r2, [r1, #7] [0720d1e5]
0x3794: orrs      r2, r3, r2, lsl #24 [022c93e1]
0x3798: beq       #0x38ac [4300000a]
0x379c: ldr       r3, [pc, #0x114] [14319fe5]
0x37a0: ldr       r3, [r3] [003093e5]
0x37a4: cmp       r3, #0 [000053e3]
0x37a8: beq       #0x37c4 [0500000a]
0x37ac: ldr       r0, [pc, #0x108] [08019fe5]
0x37b0: mov       r1, #0x14 [1410a0e3]
0x37b4: mov       r2, #0xd0 [d020a0e3]
0x37b8: bl        #0x37b8 [feffffeb] ; reloc=__udif_kmalloc/type28
0x37bc: mov       r4, r0 [0040a0e1]
0x37c0: b         #0x37e4 [070000ea]
0x37c4: ldr       r3, [pc, #0xf4] [f4309fe5]
0x37c8: mov       r1, #0xd0 [d010a0e3]
0x37cc: ldr       r0, [r3, #4] [040093e5]
0x37d0: bl        #0x37d0 [feffffeb] ; reloc=kmem_cache_alloc/type28
0x37d4: mov       r1, #0x14 [1410a0e3]
0x37d8: mov       r2, #0xd0 [d020a0e3]
0x37dc: mov       r4, r0 [0040a0e1]
0x37e0: bl        #0x37e0 [feffffeb] ; reloc=kmalloc_add_trace/type28
0x37e4: cmp       r4, #0 [000054e3]
0x37e8: bne       #0x3814 [0900001a]
0x37ec: ldr       r3, [pc, #0xd0] [d0309fe5]
0x37f0: mov       r0, #0x3e [3e00a0e3]
0x37f4: mov       r1, r4 [0410a0e1]
0x37f8: mov       r2, #1 [0120a0e3]
0x37fc: str       r3, [sp] [00308de5]
0x3800: ldr       r3, [pc, #0xc0] [c0309fe5]
0x3804: str       r3, [sp, #4] [04308de5]
0x3808: ldr       r3, [pc, #0xbc] [bc309fe5]
0x380c: bl        #0x32a4 [a4feffeb]
0x3810: b         #0x38ac [250000ea]
0x3814: mov       r1, r6 [0610a0e1]
0x3818: ubfx      r3, r4, #8, #8 [5434e7e7]
0x381c: mov       r2, #0xc [0c20a0e3]
0x3820: strb      r3, [r4, #1] [0130c4e5]
0x3824: strb      r4, [r4] [0040c4e5]
0x3828: ubfx      r3, r4, #0x10, #8 [5438e7e7]
0x382c: add       r0, r4, #8 [080084e2]
0x3830: strb      r3, [r4, #2] [0230c4e5]
0x3834: lsr       r3, r4, #0x18 [243ca0e1]
0x3838: strb      r3, [r4, #3] [0330c4e5]
0x383c: bl        #0x383c [feffffeb] ; reloc=memcpy/type28
0x3840: ldr       r0, [pc, #0x88] [88009fe5]
0x3844: add       r1, r4, #4 [041084e2]
0x3848: ldr       r2, [pc, #0x84] [84209fe5]
0x384c: mov       r3, r4 [0430a0e1]
0x3850: bl        #0x3850 [feffffeb] ; reloc=osal_reg_msg_queue_cb/type28
0x3854: subs      r6, r0, #0 [006050e2]
0x3858: streq     r4, [r5] [00408505]
0x385c: moveq     r0, r6 [0600a001]
0x3860: beq       #0x38b0 [1200000a]
0x3864: ldr       r3, [pc, #0x4c] [4c309fe5]
0x3868: ldr       r3, [r3] [003093e5]
0x386c: cmp       r3, #0 [000053e3]
0x3870: beq       #0x3880 [0200000a]
0x3874: mov       r0, r4 [0400a0e1]
0x3878: bl        #0x3878 [feffffeb] ; reloc=__udif_kfree/type28
0x387c: b         #0x3888 [010000ea]
0x3880: mov       r0, r4 [0400a0e1]
0x3884: bl        #0x3884 [feffffeb] ; reloc=kfree/type28
0x3888: ldr       r3, [pc, #0x34] [34309fe5]
0x388c: mov       r0, #0x3e [3e00a0e3]
0x3890: mov       r1, #0 [0010a0e3]
0x3894: mov       r2, #1 [0120a0e3]
0x3898: str       r3, [sp] [00308de5]
0x389c: ldr       r3, [pc, #0x24] [24309fe5]
0x38a0: stmib     sp, {r3, r6} [48008de9]
0x38a4: ldr       r3, [pc, #0x2c] [2c309fe5]
0x38a8: bl        #0x32a4 [7dfeffeb]
0x38ac: mvn       r0, #1 [0100e0e3]
0x38b0: sub       sp, fp, #0x18 [18d04be2]
0x38b4: ldm       sp, {r4, r5, r6, fp, sp, pc} [70a89de8]
0x38b8: andeq     r0, r0, r0 [00000000] ; reloc=udif_km_debug/type2
0x38bc: andeq     r0, r0, r6, ror #11 [e6050000] ; reloc=(unnamed)/type2
0x38c0: andeq     r0, r0, r0 [00000000] ; reloc=malloc_sizes/type2
0x38c4: andeq     r0, r0, r5, lsl #12 [05060000] ; reloc=(unnamed)/type2
0x38c8: andeq     r0, r0, sp, lsr #3 [ad010000] ; reloc=(unnamed)/type2
0x38cc: andeq     r0, r0, pc, ror #11 [ef050000] ; reloc=(unnamed)/type2
0x38d0: eorseq    r4, lr, lr, asr #2 [4e413e00]
0x38d4: andeq     r0, r0, r0 [00000000] ; reloc=backup_sharedcb_helper/type2
0x38d8: andeq     r0, r0, lr, ror r6 [7e060000] ; reloc=(unnamed)/type2
~~~

#### Backup_unreg_cb at 0x38dc (284 bytes, ARM)

Calls:
- 0x3938 -> 0x32a4 (no relocation).
- 0x3964 -> 0x3964 (osal_unreg_msg_queue_cb/type28).
- 0x3990 -> 0x32a4 (no relocation).
- 0x39c0 -> 0x39c0 (__udif_kfree/type28).
- 0x39d0 -> 0x39d0 (kfree/type28).

Literal references:
- 0x3914 -> 0x39e0; word 00000605; (unnamed)/type2.
- 0x3924 -> 0x39e4; word 000006a8; (unnamed)/type2.
- 0x392c -> 0x39e8; word 000001bb; (unnamed)/type2.
- 0x3958 -> 0x39ec; word 003e414e; no relocation.
- 0x3970 -> 0x39e0; word 00000605; (unnamed)/type2.
- 0x3984 -> 0x39e8; word 000001bb; (unnamed)/type2.
- 0x398c -> 0x39f0; word 000006d5; (unnamed)/type2.
- 0x399c -> 0x39f4; word 00000000; udif_km_debug/type2.

~~~asm
0x38dc: mov       ip, sp [0dc0a0e1]
0x38e0: push      {r4, r5, r6, fp, ip, lr, pc} [70d82de9]
0x38e4: sub       fp, ip, #4 [04b04ce2]
0x38e8: sub       sp, sp, #0x14 [14d04de2]
0x38ec: ldrb      r2, [r0, #1] [0120d0e5]
0x38f0: mov       r4, r0 [0040a0e1]
0x38f4: ldrb      r3, [r0] [0030d0e5]
0x38f8: orr       r3, r3, r2, lsl #8 [023483e1]
0x38fc: ldrb      r2, [r0, #2] [0220d0e5]
0x3900: orr       r3, r3, r2, lsl #16 [023883e1]
0x3904: ldrb      r2, [r0, #3] [0320d0e5]
0x3908: orr       r3, r3, r2, lsl #24 [023c83e1]
0x390c: cmp       r0, r3 [030050e1]
0x3910: beq       #0x3944 [0b00000a]
0x3914: ldr       r2, [pc, #0xc4] [c4209fe5]
0x3918: mov       r0, #0x3e [3e00a0e3]
0x391c: str       r3, [sp, #0xc] [0c308de5]
0x3920: mov       r1, #0 [0010a0e3]
0x3924: ldr       r3, [pc, #0xb8] [b8309fe5]
0x3928: str       r2, [sp] [00208de5]
0x392c: ldr       r2, [pc, #0xb4] [b4209fe5]
0x3930: stmib     sp, {r2, r4} [14008de9]
0x3934: mov       r2, #1 [0120a0e3]
0x3938: bl        #0x32a4 [59feffeb]
0x393c: mvn       r0, #1 [0100e0e3]
0x3940: b         #0x39d8 [240000ea]
0x3944: ldrb      r2, [r0, #5] [0520d0e5]
0x3948: ldrb      r3, [r0, #4] [0430d0e5]
0x394c: ldrb      r1, [r0, #7] [0710d0e5]
0x3950: orr       r3, r3, r2, lsl #8 [023483e1]
0x3954: ldrb      r2, [r0, #6] [0620d0e5]
0x3958: ldr       r0, [pc, #0x8c] [8c009fe5]
0x395c: orr       r3, r3, r2, lsl #16 [023883e1]
0x3960: orr       r1, r3, r1, lsl #24 [011c83e1]
0x3964: bl        #0x3964 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x3968: subs      r5, r0, #0 [005050e2]
0x396c: beq       #0x399c [0a00000a]
0x3970: ldr       r3, [pc, #0x68] [68309fe5]
0x3974: mov       r0, #0x3e [3e00a0e3]
0x3978: mov       r1, #0 [0010a0e3]
0x397c: mov       r2, #1 [0120a0e3]
0x3980: str       r3, [sp] [00308de5]
0x3984: ldr       r3, [pc, #0x5c] [5c309fe5]
0x3988: stmib     sp, {r3, r5} [28008de9]
0x398c: ldr       r3, [pc, #0x5c] [5c309fe5]
0x3990: bl        #0x32a4 [43feffeb]
0x3994: mvn       r0, #0x7e [7e00e0e3]
0x3998: b         #0x39d8 [0e0000ea]
0x399c: ldr       r3, [pc, #0x50] [50309fe5]
0x39a0: strb      r5, [r4] [0050c4e5]
0x39a4: strb      r5, [r4, #1] [0150c4e5]
0x39a8: strb      r5, [r4, #2] [0250c4e5]
0x39ac: strb      r5, [r4, #3] [0350c4e5]
0x39b0: ldr       r6, [r3] [006093e5]
0x39b4: cmp       r6, #0 [000056e3]
0x39b8: beq       #0x39cc [0300000a]
0x39bc: mov       r0, r4 [0400a0e1]
0x39c0: bl        #0x39c0 [feffffeb] ; reloc=__udif_kfree/type28
0x39c4: mov       r0, r5 [0500a0e1]
0x39c8: b         #0x39d8 [020000ea]
0x39cc: mov       r0, r4 [0400a0e1]
0x39d0: bl        #0x39d0 [feffffeb] ; reloc=kfree/type28
0x39d4: mov       r0, r6 [0600a0e1]
0x39d8: sub       sp, fp, #0x18 [18d04be2]
0x39dc: ldm       sp, {r4, r5, r6, fp, sp, pc} [70a89de8]
0x39e0: andeq     r0, r0, r5, lsl #12 [05060000] ; reloc=(unnamed)/type2
0x39e4: andeq     r0, r0, r8, lsr #13 [a8060000] ; reloc=(unnamed)/type2
0x39e8: strheq    r0, [r0], -fp [bb010000] ; reloc=(unnamed)/type2
0x39ec: eorseq    r4, lr, lr, asr #2 [4e413e00]
0x39f0: ldrdeq    r0, r1, [r0], -r5 [d5060000] ; reloc=(unnamed)/type2
0x39f4: andeq     r0, r0, r0 [00000000] ; reloc=udif_km_debug/type2
~~~

#### backup_open at 0x0 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x0: mov       ip, sp [0dc0a0e1]
0x4: push      {fp, ip, lr, pc} [00d82de9]
0x8: sub       fp, ip, #4 [04b04ce2]
0xc: mov       r0, #0 [0000a0e3]
0x10: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_close at 0x14 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x14: mov       ip, sp [0dc0a0e1]
0x18: push      {fp, ip, lr, pc} [00d82de9]
0x1c: sub       fp, ip, #4 [04b04ce2]
0x20: mov       r0, #0 [0000a0e3]
0x24: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_ioctl at 0x28 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x28: mov       ip, sp [0dc0a0e1]
0x2c: push      {fp, ip, lr, pc} [00d82de9]
0x30: sub       fp, ip, #4 [04b04ce2]
0x34: mov       r0, #0 [0000a0e3]
0x38: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_read at 0x3c (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x3c: mov       ip, sp [0dc0a0e1]
0x40: push      {fp, ip, lr, pc} [00d82de9]
0x44: sub       fp, ip, #4 [04b04ce2]
0x48: mov       r0, #0 [0000a0e3]
0x4c: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_write at 0x50 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x50: mov       ip, sp [0dc0a0e1]
0x54: push      {fp, ip, lr, pc} [00d82de9]
0x58: sub       fp, ip, #4 [04b04ce2]
0x5c: mov       r0, #0 [0000a0e3]
0x60: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_lseek at 0x64 (24 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x64: mov       ip, sp [0dc0a0e1]
0x68: push      {fp, ip, lr, pc} [00d82de9]
0x6c: sub       fp, ip, #4 [04b04ce2]
0x70: mov       r0, #0 [0000a0e3]
0x74: mov       r1, #0 [0010a0e3]
0x78: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_mmap at 0x7c (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x7c: mov       ip, sp [0dc0a0e1]
0x80: push      {fp, ip, lr, pc} [00d82de9]
0x84: sub       fp, ip, #4 [04b04ce2]
0x88: mov       r0, #0 [0000a0e3]
0x8c: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_probe at 0x90 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x90: mov       ip, sp [0dc0a0e1]
0x94: push      {fp, ip, lr, pc} [00d82de9]
0x98: sub       fp, ip, #4 [04b04ce2]
0x9c: mov       r0, #0 [0000a0e3]
0xa0: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_shutdown at 0xa4 (40 bytes, ARM)

Calls:
- 0xc0 -> 0xc0 (backupfile_save/type28).

Literal references:
- 0xb0 -> 0xc8; word 00000000; Backup_bin_start/type2.

~~~asm
0xa4: mov       ip, sp [0dc0a0e1]
0xa8: push      {fp, ip, lr, pc} [00d82de9]
0xac: sub       fp, ip, #4 [04b04ce2]
0xb0: ldr       r3, [pc, #0x10] [10309fe5]
0xb4: ldr       r0, [r3] [000093e5]
0xb8: cmp       r0, #0 [000050e3]
0xbc: ldmeq     sp, {fp, sp, pc} [00a89d08]
0xc0: bl        #0xc0 [feffffeb] ; reloc=backupfile_save/type28
0xc4: ldm       sp, {fp, sp, pc} [00a89de8]
0xc8: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_start/type2
~~~

#### backup_resume at 0xcc (40 bytes, ARM)

Calls:
- 0xe0 -> 0xe0 (backupfile_load/type28).

Literal references:
- 0xd8 -> 0xf0; word 00000000; Backup_load/type2.

~~~asm
0xcc: mov       ip, sp [0dc0a0e1]
0xd0: push      {fp, ip, lr, pc} [00d82de9]
0xd4: sub       fp, ip, #4 [04b04ce2]
0xd8: ldr       r3, [pc, #0x10] [10309fe5]
0xdc: ldr       r0, [r3] [000093e5]
0xe0: bl        #0xe0 [feffffeb] ; reloc=backupfile_load/type28
0xe4: cmp       r0, #0 [000050e3]
0xe8: mvnne     r0, #4 [0400e013]
0xec: ldm       sp, {fp, sp, pc} [00a89de8]
0xf0: andeq     r0, r0, r0 [00000000] ; reloc=Backup_load/type2
~~~

#### backup_suspend at 0x204 (352 bytes, ARM)

Calls:
- 0x224 -> 0x224 (osal_valloc_msg_wait/type28).
- 0x244 -> 0x244 (osal_snd_sync_msg/type28).
- 0x258 -> 0x258 (osal_free_msg/type28).
- 0x26c -> 0x26c (osal_free_msg/type28).
- 0x294 -> 0x294 (printk/type28).
- 0x2ac -> 0x2ac (printk/type28).
- 0x2c8 -> 0x2c8 (backup_logrec/type28).
- 0x2d4 -> 0x2d4 (backupfile_save/type28).
- 0x2e8 -> 0x2e8 (printk/type28).
- 0x30c -> 0xf4 (no relocation).
- 0x32c -> 0x32c (backup_logrec/type28).

Literal references:
- 0x214 -> 0x334; word 00924127; no relocation.
- 0x230 -> 0x338; word 00920111; no relocation.
- 0x238 -> 0x334; word 00924127; no relocation.
- 0x254 -> 0x334; word 00924127; no relocation.
- 0x264 -> 0x334; word 00924127; no relocation.
- 0x270 -> 0x33c; word 00000000; Backup_bin_start/type2.
- 0x280 -> 0x340; word 00000000; Backup_save/type2.
- 0x290 -> 0x344; word 00000000; (unnamed)/type2.
- 0x2a8 -> 0x348; word 00000028; (unnamed)/type2.
- 0x2b4 -> 0x34c; word 00000044; (unnamed)/type2.
- 0x2e0 -> 0x350; word 0000004c; (unnamed)/type2.
- 0x2ec -> 0x354; word 000000ab; (unnamed)/type2.
- 0x300 -> 0x358; word 00000000; (unnamed)/type2.
- 0x308 -> 0x35c; word 00000076; (unnamed)/type2.
- 0x324 -> 0x360; word 000000b0; (unnamed)/type2.

~~~asm
0x204: mov       ip, sp [0dc0a0e1]
0x208: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x20c: sub       fp, ip, #4 [04b04ce2]
0x210: sub       sp, sp, #0x18 [18d04de2]
0x214: ldr       r0, [pc, #0x118] [18019fe5]
0x218: sub       r1, fp, #0x18 [18104be2]
0x21c: mov       r2, #0x1c [1c20a0e3]
0x220: mov       r3, #1 [0130a0e3]
0x224: bl        #0x224 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x228: subs      r4, r0, #0 [004050e2]
0x22c: bne       #0x2e0 [2b00001a]
0x230: ldr       r2, [pc, #0x100] [00219fe5]
0x234: ldr       r3, [fp, #-0x18] [18301be5]
0x238: ldr       r0, [pc, #0xf4] [f4009fe5]
0x23c: str       r2, [r3] [002083e5]
0x240: ldr       r1, [fp, #-0x18] [18101be5]
0x244: bl        #0x244 [feffffeb] ; reloc=osal_snd_sync_msg/type28
0x248: subs      r4, r0, #0 [004050e2]
0x24c: beq       #0x260 [0300000a]
0x250: ldr       r1, [fp, #-0x18] [18101be5]
0x254: ldr       r0, [pc, #0xd8] [d8009fe5]
0x258: bl        #0x258 [feffffeb] ; reloc=osal_free_msg/type28
0x25c: b         #0x2e0 [1f0000ea]
0x260: ldr       r1, [fp, #-0x18] [18101be5]
0x264: ldr       r0, [pc, #0xc8] [c8009fe5]
0x268: ldr       r5, [r1, #0x14] [145091e5]
0x26c: bl        #0x26c [feffffeb] ; reloc=osal_free_msg/type28
0x270: ldr       r3, [pc, #0xc4] [c4309fe5]
0x274: ldr       r0, [r3] [000093e5]
0x278: cmp       r0, #0 [000050e3]
0x27c: beq       #0x2d8 [1500000a]
0x280: ldr       r3, [pc, #0xb8] [b8309fe5]
0x284: ldr       r4, [r3] [004093e5]
0x288: cmp       r4, #0 [000054e3]
0x28c: bne       #0x29c [0200001a]
0x290: ldr       r0, [pc, #0xac] [ac009fe5]
0x294: bl        #0x294 [feffffeb] ; reloc=printk/type28
0x298: b         #0x2cc [0b0000ea]
0x29c: cmp       r5, #2 [020055e3]
0x2a0: bne       #0x2d4 [0b00001a]
0x2a4: mov       r4, #0 [0040a0e3]
0x2a8: ldr       r0, [pc, #0x98] [98009fe5]
0x2ac: bl        #0x2ac [feffffeb] ; reloc=printk/type28
0x2b0: mov       r0, #0x83 [8300a0e3]
0x2b4: ldr       r1, [pc, #0x90] [90109fe5]
0x2b8: mov       r2, r5 [0520a0e1]
0x2bc: mov       r3, r4 [0430a0e1]
0x2c0: str       r4, [sp] [00408de5]
0x2c4: str       r4, [sp, #4] [04408de5]
0x2c8: bl        #0x2c8 [feffffeb] ; reloc=backup_logrec/type28
0x2cc: mov       r0, r4 [0400a0e1]
0x2d0: b         #0x2d8 [000000ea]
0x2d4: bl        #0x2d4 [feffffeb] ; reloc=backupfile_save/type28
0x2d8: sub       sp, fp, #0x14 [14d04be2]
0x2dc: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x2e0: ldr       r0, [pc, #0x68] [68009fe5]
0x2e4: mov       r5, #1 [0150a0e3]
0x2e8: bl        #0x2e8 [feffffeb] ; reloc=printk/type28
0x2ec: ldr       r3, [pc, #0x60] [60309fe5]
0x2f0: mov       r0, #0x3e [3e00a0e3]
0x2f4: mov       r1, #0 [0010a0e3]
0x2f8: mov       r2, #1 [0120a0e3]
0x2fc: str       r3, [sp] [00308de5]
0x300: ldr       r3, [pc, #0x50] [50309fe5]
0x304: stmib     sp, {r3, r4} [18008de9]
0x308: ldr       r3, [pc, #0x4c] [4c309fe5]
0x30c: bl        #0xf4 [78ffffeb]
0x310: mov       r3, #0 [0030a0e3]
0x314: mov       r0, #0x81 [8100a0e3]
0x318: str       r3, [sp] [00308de5]
0x31c: str       r3, [sp, #4] [04308de5]
0x320: mov       r2, #6 [0620a0e3]
0x324: ldr       r1, [pc, #0x34] [34109fe5]
0x328: mov       r3, r4 [0430a0e1]
0x32c: bl        #0x32c [feffffeb] ; reloc=backup_logrec/type28
0x330: b         #0x270 [ceffffea]
0x334: addseq    r4, r2, r7, lsr #2 [27419200]
0x338: addseq    r0, r2, r1, lsl r1 [11019200]
0x33c: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_start/type2
0x340: andeq     r0, r0, r0 [00000000] ; reloc=Backup_save/type2
0x344: andeq     r0, r0, r0 [00000000] ; reloc=(unnamed)/type2
0x348: andeq     r0, r0, r8, lsr #32 [28000000] ; reloc=(unnamed)/type2
0x34c: andeq     r0, r0, r4, asr #32 [44000000] ; reloc=(unnamed)/type2
0x350: andeq     r0, r0, ip, asr #32 [4c000000] ; reloc=(unnamed)/type2
0x354: andeq     r0, r0, fp, lsr #1 [ab000000] ; reloc=(unnamed)/type2
0x358: andeq     r0, r0, r0 [00000000] ; reloc=(unnamed)/type2
0x35c: andeq     r0, r0, r6, ror r0 [76000000] ; reloc=(unnamed)/type2
0x360: strheq    r0, [r0], -r0 [b0000000] ; reloc=(unnamed)/type2
~~~

#### Backup_get_datasize at 0x1064 (72 bytes, ARM)

Calls:
- 0x1088 -> 0x1088 (rt_down_read/type28).
- 0x1090 -> 0x474 (no relocation).
- 0x109c -> 0x109c (rt_up_read/type28).

Literal references:
- 0x1070 -> 0x10a8; word 00000000; backup_rwlock/type2.

~~~asm
0x1064: mov       ip, sp [0dc0a0e1]
0x1068: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x106c: sub       fp, ip, #4 [04b04ce2]
0x1070: ldr       r3, [pc, #0x30] [30309fe5]
0x1074: ubfx      r2, r0, #0x10, #8 [5028e7e7]
0x1078: mov       r4, #0x1c [1c40a0e3]
0x107c: mov       r5, r0 [0050a0e1]
0x1080: mla       r4, r4, r2, r3 [943224e0]
0x1084: mov       r0, r4 [0400a0e1]
0x1088: bl        #0x1088 [feffffeb] ; reloc=rt_down_read/type28
0x108c: mov       r0, r5 [0500a0e1]
0x1090: bl        #0x474 [f7fcffeb]
0x1094: mov       r5, r0 [0050a0e1]
0x1098: mov       r0, r4 [0400a0e1]
0x109c: bl        #0x109c [feffffeb] ; reloc=rt_up_read/type28
0x10a0: mov       r0, r5 [0500a0e1]
0x10a4: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x10a8: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_get_datasize_multi at 0x10ac (244 bytes, ARM)

Calls:
- 0x10d8 -> 0x10d8 (rt_down_read/type28).
- 0x10ec -> 0x10ec (Data_SearchId/type28).
- 0x1108 -> 0x474 (no relocation).
- 0x1124 -> 0x1124 (__put_user_4/type28).
- 0x1148 -> 0x474 (no relocation).
- 0x1178 -> 0x1178 (rt_up_read/type28).

Literal references:
- 0x10c8 -> 0x119c; word 00000000; backup_rwlock/type2.
- 0x1168 -> 0x119c; word 00000000; backup_rwlock/type2.

~~~asm
0x10ac: mov       ip, sp [0dc0a0e1]
0x10b0: push      {r3, r4, r5, r6, r7, r8, fp, ip, lr, pc} [f8d92de9]
0x10b4: sub       fp, ip, #4 [04b04ce2]
0x10b8: mov       r4, #0 [0040a0e3]
0x10bc: mov       r6, r0 [0060a0e1]
0x10c0: mov       r5, r1 [0150a0e1]
0x10c4: mov       r7, r1 [0170a0e1]
0x10c8: ldr       r3, [pc, #0xcc] [cc309fe5]
0x10cc: mov       r0, #0x1c [1c00a0e3]
0x10d0: mla       r0, r0, r4, r3 [903420e0]
0x10d4: add       r4, r4, #1 [014084e2]
0x10d8: bl        #0x10d8 [feffffeb] ; reloc=rt_down_read/type28
0x10dc: cmp       r4, #0x100 [010c54e3]
0x10e0: bne       #0x10c8 [f8ffff1a]
0x10e4: mov       r8, r6 [0680a0e1]
0x10e8: b         #0x10f8 [020000ea]
0x10ec: bl        #0x10ec [feffffeb] ; reloc=Data_SearchId/type28
0x10f0: cmp       r0, #0 [000050e3]
0x10f4: beq       #0x1160 [1900000a]
0x10f8: ldr       r0, [r8], #4 [040098e4]
0x10fc: cmp       r0, #0 [000050e3]
0x1100: bne       #0x10ec [f9ffff1a]
0x1104: b         #0x118c [200000ea]
0x1108: bl        #0x474 [d9fcffeb]
0x110c: cmp       r7, #0x3f000000 [3f0457e3]
0x1110: mov       r3, r0 [0030a0e1]
0x1114: strhs     r0, [r5] [00008525]
0x1118: bhs       #0x1128 [0200002a]
0x111c: mov       r2, r0 [0020a0e1]
0x1120: mov       r0, r5 [0500a0e1]
0x1124: bl        #0x1124 [feffffeb] ; reloc=__put_user_4/type28
0x1128: add       r5, r5, #4 [045085e2]
0x112c: add       r4, r4, r3 [034084e0]
0x1130: b         #0x1138 [000000ea]
0x1134: mov       r4, r0 [0040a0e1]
0x1138: ldr       r0, [r6], #4 [040096e4]
0x113c: cmp       r0, #0 [000050e3]
0x1140: bne       #0x1108 [f0ffff1a]
0x1144: b         #0x1164 [060000ea]
0x1148: bl        #0x474 [c9fcffeb]
0x114c: add       r4, r4, r0 [004084e0]
0x1150: ldr       r0, [r6], #4 [040096e4]
0x1154: cmp       r0, #0 [000050e3]
0x1158: bne       #0x1148 [faffff1a]
0x115c: b         #0x1164 [000000ea]
0x1160: mvn       r4, #0 [0040e0e3]
0x1164: mov       r5, #0 [0050a0e3]
0x1168: ldr       r3, [pc, #0x2c] [2c309fe5]
0x116c: mov       r0, #0x1c [1c00a0e3]
0x1170: mla       r0, r0, r5, r3 [903520e0]
0x1174: add       r5, r5, #1 [015085e2]
0x1178: bl        #0x1178 [feffffeb] ; reloc=rt_up_read/type28
0x117c: cmp       r5, #0x100 [010c55e3]
0x1180: bne       #0x1168 [f8ffff1a]
0x1184: mov       r0, r4 [0400a0e1]
0x1188: ldm       sp, {r3, r4, r5, r6, r7, r8, fp, sp, pc} [f8a99de8]
0x118c: cmp       r5, #0 [000055e3]
0x1190: moveq     r4, r5 [0540a001]
0x1194: bne       #0x1134 [e6ffff1a]
0x1198: b         #0x1150 [ecffffea]
0x119c: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_get_attribute at 0x11a0 (88 bytes, ARM)

Calls:
- 0x11c4 -> 0x11c4 (rt_down_read/type28).
- 0x11cc -> 0x11cc (Data_SearchId/type28).
- 0x11dc -> 0x11dc (Data_GetAttr/type28).
- 0x11e8 -> 0x11e8 (rt_up_read/type28).

Literal references:
- 0x11ac -> 0x11f4; word 00000000; backup_rwlock/type2.

~~~asm
0x11a0: mov       ip, sp [0dc0a0e1]
0x11a4: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x11a8: sub       fp, ip, #4 [04b04ce2]
0x11ac: ldr       r3, [pc, #0x40] [40309fe5]
0x11b0: ubfx      r2, r0, #0x10, #8 [5028e7e7]
0x11b4: mov       r5, #0x1c [1c50a0e3]
0x11b8: mov       r4, r0 [0040a0e1]
0x11bc: mla       r5, r5, r2, r3 [953225e0]
0x11c0: mov       r0, r5 [0500a0e1]
0x11c4: bl        #0x11c4 [feffffeb] ; reloc=rt_down_read/type28
0x11c8: mov       r0, r4 [0400a0e1]
0x11cc: bl        #0x11cc [feffffeb] ; reloc=Data_SearchId/type28
0x11d0: cmp       r0, #0 [000050e3]
0x11d4: mvneq     r4, #0 [0040e003]
0x11d8: beq       #0x11e4 [0100000a]
0x11dc: bl        #0x11dc [feffffeb] ; reloc=Data_GetAttr/type28
0x11e0: mov       r4, r0 [0040a0e1]
0x11e4: mov       r0, r5 [0500a0e1]
0x11e8: bl        #0x11e8 [feffffeb] ; reloc=rt_up_read/type28
0x11ec: mov       r0, r4 [0400a0e1]
0x11f0: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x11f4: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_read at 0x11f8 (88 bytes, ARM)

Calls:
- 0x1220 -> 0x1220 (rt_down_read/type28).
- 0x1234 -> 0xc20 (no relocation).
- 0x1240 -> 0x1240 (rt_up_read/type28).

Literal references:
- 0x1204 -> 0x124c; word 00000000; backup_rwlock/type2.

~~~asm
0x11f8: mov       ip, sp [0dc0a0e1]
0x11fc: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x1200: sub       fp, ip, #4 [04b04ce2]
0x1204: ldr       r3, [pc, #0x40] [40309fe5]
0x1208: ubfx      r2, r0, #0x10, #8 [5028e7e7]
0x120c: mov       r4, #0x1c [1c40a0e3]
0x1210: mov       r5, r0 [0050a0e1]
0x1214: mov       r6, r1 [0160a0e1]
0x1218: mla       r4, r4, r2, r3 [943224e0]
0x121c: mov       r0, r4 [0400a0e1]
0x1220: bl        #0x1220 [feffffeb] ; reloc=rt_down_read/type28
0x1224: mov       r2, #0 [0020a0e3]
0x1228: mov       r1, r6 [0610a0e1]
0x122c: mov       r3, r2 [0230a0e1]
0x1230: mov       r0, r5 [0500a0e1]
0x1234: bl        #0xc20 [79feffeb]
0x1238: mov       r5, r0 [0050a0e1]
0x123c: mov       r0, r4 [0400a0e1]
0x1240: bl        #0x1240 [feffffeb] ; reloc=rt_up_read/type28
0x1244: mov       r0, r5 [0500a0e1]
0x1248: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x124c: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_nread at 0x1250 (92 bytes, ARM)

Calls:
- 0x127c -> 0x127c (rt_down_read/type28).
- 0x1290 -> 0xc20 (no relocation).
- 0x129c -> 0x129c (rt_up_read/type28).

Literal references:
- 0x125c -> 0x12a8; word 00000000; backup_rwlock/type2.

~~~asm
0x1250: mov       ip, sp [0dc0a0e1]
0x1254: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x1258: sub       fp, ip, #4 [04b04ce2]
0x125c: ldr       r3, [pc, #0x44] [44309fe5]
0x1260: mov       r6, r2 [0260a0e1]
0x1264: mov       r4, #0x1c [1c40a0e3]
0x1268: ubfx      r2, r0, #0x10, #8 [5028e7e7]
0x126c: mov       r5, r0 [0050a0e1]
0x1270: mov       r7, r1 [0170a0e1]
0x1274: mla       r4, r4, r2, r3 [943224e0]
0x1278: mov       r0, r4 [0400a0e1]
0x127c: bl        #0x127c [feffffeb] ; reloc=rt_down_read/type28
0x1280: mov       r1, r7 [0710a0e1]
0x1284: mov       r2, r6 [0620a0e1]
0x1288: mov       r3, #1 [0130a0e3]
0x128c: mov       r0, r5 [0500a0e1]
0x1290: bl        #0xc20 [62feffeb]
0x1294: mov       r5, r0 [0050a0e1]
0x1298: mov       r0, r4 [0400a0e1]
0x129c: bl        #0x129c [feffffeb] ; reloc=rt_up_read/type28
0x12a0: mov       r0, r5 [0500a0e1]
0x12a4: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x12a8: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_read_4Byte at 0x12ac (104 bytes, ARM)

Calls:
- 0x12d0 -> 0x12d0 (rt_down_read/type28).
- 0x12d8 -> 0x12d8 (Data_SearchId/type28).
- 0x12e4 -> 0x12e4 (Data_GetSize/type28).
- 0x12f8 -> 0x12f8 (Data_GetDataPt/type28).
- 0x1304 -> 0x1304 (rt_up_read/type28).

Literal references:
- 0x12b8 -> 0x1310; word 00000000; backup_rwlock/type2.

~~~asm
0x12ac: mov       ip, sp [0dc0a0e1]
0x12b0: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x12b4: sub       fp, ip, #4 [04b04ce2]
0x12b8: ldr       r3, [pc, #0x50] [50309fe5]
0x12bc: ubfx      r2, r0, #0x10, #8 [5028e7e7]
0x12c0: mov       r5, #0x1c [1c50a0e3]
0x12c4: mov       r4, r0 [0040a0e1]
0x12c8: mla       r5, r5, r2, r3 [953225e0]
0x12cc: mov       r0, r5 [0500a0e1]
0x12d0: bl        #0x12d0 [feffffeb] ; reloc=rt_down_read/type28
0x12d4: mov       r0, r4 [0400a0e1]
0x12d8: bl        #0x12d8 [feffffeb] ; reloc=Data_SearchId/type28
0x12dc: subs      r4, r0, #0 [004050e2]
0x12e0: beq       #0x1300 [0600000a]
0x12e4: bl        #0x12e4 [feffffeb] ; reloc=Data_GetSize/type28
0x12e8: cmp       r0, #4 [040050e3]
0x12ec: movne     r4, #0 [0040a013]
0x12f0: bne       #0x1300 [0200001a]
0x12f4: mov       r0, r4 [0400a0e1]
0x12f8: bl        #0x12f8 [feffffeb] ; reloc=Data_GetDataPt/type28
0x12fc: ldr       r4, [r0] [004090e5]
0x1300: mov       r0, r5 [0500a0e1]
0x1304: bl        #0x1304 [feffffeb] ; reloc=rt_up_read/type28
0x1308: mov       r0, r4 [0400a0e1]
0x130c: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x1310: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_read_setting_attr at 0x1314 (544 bytes, ARM)

Calls:
- 0x1344 -> 0x1344 (Backup_nread/type28).
- 0x136c -> 0x136c (backup_logrec/type28).
- 0x1398 -> 0x1398 (backup_logrec/type28).
- 0x13bc -> 0x13bc (rt_down_read/type28).
- 0x13c4 -> 0x13c4 (Data_SearchId/type28).
- 0x13d0 -> 0x13d0 (Data_GetAttr/type28).
- 0x13f4 -> 0x13f4 (backup_logrec/type28).
- 0x1400 -> 0x1400 (Data_GetSize/type28).
- 0x1418 -> 0x1418 (__aeabi_uidivmod/type28).
- 0x1440 -> 0x1440 (backup_logrec/type28).
- 0x1450 -> 0x1450 (__aeabi_uidiv/type28).
- 0x1468 -> 0x1468 (Data_GetDataPt/type28).
- 0x14a4 -> 0x14a4 (__copy_to_user/type28).
- 0x14b8 -> 0x14b8 (Data_GetDataPt/type28).
- 0x14e8 -> 0x364 (no relocation).
- 0x14f4 -> 0x14f4 (Data_GetDataPt/type28).
- 0x1504 -> 0x1504 (memcpy/type28).
- 0x150c -> 0x150c (rt_up_read/type28).

Literal references:
- 0x1338 -> 0x151c; word 003e000c; no relocation.
- 0x1358 -> 0x1520; word 00000339; (unnamed)/type2.
- 0x1388 -> 0x1520; word 00000339; (unnamed)/type2.
- 0x13a8 -> 0x1524; word 00000000; backup_rwlock/type2.
- 0x13e8 -> 0x1520; word 00000339; (unnamed)/type2.
- 0x1428 -> 0x1520; word 00000339; (unnamed)/type2.
- 0x14bc -> 0x1528; word 0000025c; (unnamed)/type2.
- 0x14d0 -> 0x152c; word 000000b7; (unnamed)/type2.
- 0x14d8 -> 0x1530; word 000002e3; (unnamed)/type2.

~~~asm
0x1314: mov       ip, sp [0dc0a0e1]
0x1318: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x131c: sub       fp, ip, #4 [04b04ce2]
0x1320: sub       sp, sp, #0x24 [24d04de2]
0x1324: mov       r7, r1 [0170a0e1]
0x1328: sub       r1, fp, #0x2c [2c104be2]
0x132c: mov       r8, r0 [0080a0e1]
0x1330: mov       r5, r2 [0250a0e1]
0x1334: mov       r6, #0 [0060a0e3]
0x1338: ldr       r0, [pc, #0x1dc] [dc019fe5]
0x133c: str       r6, [r1, #-4]! [046021e5]
0x1340: mov       r2, #4 [0420a0e3]
0x1344: bl        #0x1344 [feffffeb] ; reloc=Backup_nread/type28
0x1348: subs      r4, r0, #0 [004050e2]
0x134c: bgt       #0x1374 [080000ca]
0x1350: mov       r3, r4 [0430a0e1]
0x1354: mov       r0, #0x81 [8100a0e3]
0x1358: ldr       r1, [pc, #0x1c0] [c0119fe5]
0x135c: mov       r2, r6 [0620a0e1]
0x1360: str       r6, [sp] [00608de5]
0x1364: mvn       r4, #0x7e [7e40e0e3]
0x1368: str       r6, [sp, #4] [04608de5]
0x136c: bl        #0x136c [feffffeb] ; reloc=backup_logrec/type28
0x1370: b         #0x1510 [660000ea]
0x1374: ldr       r3, [fp, #-0x30] [30301be5]
0x1378: cmp       r8, r3 [030058e1]
0x137c: bls       #0x13a0 [0700009a]
0x1380: stm       sp, {r3, r6} [48008de8]
0x1384: mov       r0, #0x81 [8100a0e3]
0x1388: ldr       r1, [pc, #0x190] [90119fe5]
0x138c: mov       r2, #1 [0120a0e3]
0x1390: mov       r3, r8 [0830a0e1]
0x1394: mvn       r4, #6 [0640e0e3]
0x1398: bl        #0x1398 [feffffeb] ; reloc=backup_logrec/type28
0x139c: b         #0x1510 [5b0000ea]
0x13a0: add       r3, r3, #1 [013083e2]
0x13a4: str       r3, [fp, #-0x30] [30300be5]
0x13a8: ldr       r3, [pc, #0x174] [74319fe5]
0x13ac: ubfx      r2, r7, #0x10, #8 [5728e7e7]
0x13b0: mov       sl, #0x1c [1ca0a0e3]
0x13b4: mla       sl, sl, r2, r3 [9a322ae0]
0x13b8: mov       r0, sl [0a00a0e1]
0x13bc: bl        #0x13bc [feffffeb] ; reloc=rt_down_read/type28
0x13c0: mov       r0, r7 [0700a0e1]
0x13c4: bl        #0x13c4 [feffffeb] ; reloc=Data_SearchId/type28
0x13c8: subs      r6, r0, #0 [006050e2]
0x13cc: beq       #0x1508 [4d00000a]
0x13d0: bl        #0x13d0 [feffffeb] ; reloc=Data_GetAttr/type28
0x13d4: ands      r3, r0, #0x80 [803010e2]
0x13d8: bne       #0x13fc [0700001a]
0x13dc: stm       sp, {r0, r3} [09008de8]
0x13e0: mov       r2, #2 [0220a0e3]
0x13e4: mov       r0, #0x81 [8100a0e3]
0x13e8: ldr       r1, [pc, #0x130] [30119fe5]
0x13ec: mov       r3, r7 [0730a0e1]
0x13f0: mvn       r4, #2 [0240e0e3]
0x13f4: bl        #0x13f4 [feffffeb] ; reloc=backup_logrec/type28
0x13f8: b         #0x1508 [420000ea]
0x13fc: mov       r0, r6 [0600a0e1]
0x1400: bl        #0x1400 [feffffeb] ; reloc=Data_GetSize/type28
0x1404: ldr       r4, [fp, #-0x30] [30401be5]
0x1408: cmp       r0, r4 [040050e1]
0x140c: mov       sb, r0 [0090a0e1]
0x1410: blo       #0x1424 [0300003a]
0x1414: mov       r1, r4 [0410a0e1]
0x1418: bl        #0x1418 [feffffeb] ; reloc=__aeabi_uidivmod/type28
0x141c: cmp       r1, #0 [000051e3]
0x1420: beq       #0x1448 [0800000a]
0x1424: mov       r0, #0x81 [8100a0e3]
0x1428: ldr       r1, [pc, #0xf0] [f0109fe5]
0x142c: mov       r2, #3 [0320a0e3]
0x1430: mov       r3, r7 [0730a0e1]
0x1434: str       r4, [sp, #4] [04408de5]
0x1438: mvn       r4, #0 [0040e0e3]
0x143c: str       sb, [sp] [00908de5]
0x1440: bl        #0x1440 [feffffeb] ; reloc=backup_logrec/type28
0x1444: b         #0x1508 [2f0000ea]
0x1448: mov       r1, r4 [0410a0e1]
0x144c: mov       r0, sb [0900a0e1]
0x1450: bl        #0x1450 [feffffeb] ; reloc=__aeabi_uidiv/type28
0x1454: cmp       r5, #0x3f000000 [3f0455e3]
0x1458: mov       r4, r0 [0040a0e1]
0x145c: mul       r8, r8, r0 [980008e0]
0x1460: bhs       #0x14f0 [2200002a]
0x1464: mov       r0, r6 [0600a0e1]
0x1468: bl        #0x1468 [feffffeb] ; reloc=Data_GetDataPt/type28
0x146c: mov       r2, sp [0d20a0e1]
0x1470: bic       r3, r2, #0x1fc0 [7f3dc2e3]
0x1474: bic       r3, r3, #0x3f [3f30c3e3]
0x1478: ldr       r3, [r3, #8] [083093e5]
0x147c: adds      r2, r5, r4 [042095e0]
0x1480: sbcslo    r2, r2, r3 [0320d230]
0x1484: movlo     r3, #0 [0030a033]
0x1488: cmp       r3, #0 [000053e3]
0x148c: movne     r7, r4 [0470a011]
0x1490: mov       r1, r0 [0010a0e1]
0x1494: bne       #0x14ac [0400001a]
0x1498: mov       r0, r5 [0500a0e1]
0x149c: add       r1, r1, r8 [081081e0]
0x14a0: mov       r2, r4 [0420a0e1]
0x14a4: bl        #0x14a4 [feffffeb] ; reloc=__copy_to_user/type28
0x14a8: mov       r7, r0 [0070a0e1]
0x14ac: cmp       r7, #0 [000057e3]
0x14b0: beq       #0x1508 [1400000a]
0x14b4: mov       r0, r6 [0600a0e1]
0x14b8: bl        #0x14b8 [feffffeb] ; reloc=Data_GetDataPt/type28
0x14bc: ldr       r3, [pc, #0x64] [64309fe5]
0x14c0: mov       r1, #0 [0010a0e3]
0x14c4: mov       r2, #1 [0120a0e3]
0x14c8: str       r5, [sp, #0x10] [10508de5]
0x14cc: str       r3, [sp] [00308de5]
0x14d0: ldr       r3, [pc, #0x54] [54309fe5]
0x14d4: stmib     sp, {r3, r7} [88008de9]
0x14d8: ldr       r3, [pc, #0x50] [50309fe5]
0x14dc: add       r8, r0, r8 [088080e0]
0x14e0: mov       r0, #0x3e [3e00a0e3]
0x14e4: str       r8, [sp, #0xc] [0c808de5]
0x14e8: bl        #0x364 [9dfbffeb]
0x14ec: b         #0x1508 [050000ea]
0x14f0: mov       r0, r6 [0600a0e1]
0x14f4: bl        #0x14f4 [feffffeb] ; reloc=Data_GetDataPt/type28
0x14f8: mov       r2, r4 [0420a0e1]
0x14fc: add       r1, r0, r8 [081080e0]
0x1500: mov       r0, r5 [0500a0e1]
0x1504: bl        #0x1504 [feffffeb] ; reloc=memcpy/type28
0x1508: mov       r0, sl [0a00a0e1]
0x150c: bl        #0x150c [feffffeb] ; reloc=rt_up_read/type28
0x1510: mov       r0, r4 [0400a0e1]
0x1514: sub       sp, fp, #0x28 [28d04be2]
0x1518: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x151c: eorseq    r0, lr, ip [0c003e00]
0x1520: andeq     r0, r0, sb, lsr r3 [39030000] ; reloc=(unnamed)/type2
0x1524: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
0x1528: andeq     r0, r0, ip, asr r2 [5c020000] ; reloc=(unnamed)/type2
0x152c: strheq    r0, [r0], -r7 [b7000000] ; reloc=(unnamed)/type2
0x1530: andeq     r0, r0, r3, ror #5 [e3020000] ; reloc=(unnamed)/type2
~~~

#### Backup_nread_setting_attr at 0x1534 (572 bytes, ARM)

Calls:
- 0x1568 -> 0x1568 (Backup_nread/type28).
- 0x1590 -> 0x1590 (backup_logrec/type28).
- 0x15bc -> 0x15bc (backup_logrec/type28).
- 0x15e0 -> 0x15e0 (rt_down_read/type28).
- 0x15e8 -> 0x15e8 (Data_SearchId/type28).
- 0x15f4 -> 0x15f4 (Data_GetAttr/type28).
- 0x1618 -> 0x1618 (backup_logrec/type28).
- 0x1624 -> 0x1624 (Data_GetSize/type28).
- 0x163c -> 0xb7c (no relocation).
- 0x1640 -> 0xba0 (no relocation).
- 0x1658 -> 0x1658 (__aeabi_uidivmod/type28).
- 0x1678 -> 0x1678 (backup_logrec/type28).
- 0x168c -> 0x168c (__aeabi_uidiv/type28).
- 0x16a4 -> 0x16a4 (Data_GetDataPt/type28).
- 0x16e0 -> 0x16e0 (__copy_to_user/type28).
- 0x16f4 -> 0x16f4 (Data_GetDataPt/type28).
- 0x1724 -> 0x364 (no relocation).
- 0x1730 -> 0x1730 (Data_GetDataPt/type28).
- 0x1740 -> 0x1740 (memcpy/type28).
- 0x1748 -> 0x1748 (rt_up_read/type28).

Literal references:
- 0x1558 -> 0x1758; word 003e000c; no relocation.
- 0x157c -> 0x175c; word 00000352; (unnamed)/type2.
- 0x15ac -> 0x175c; word 00000352; (unnamed)/type2.
- 0x15cc -> 0x1760; word 00000000; backup_rwlock/type2.
- 0x160c -> 0x175c; word 00000352; (unnamed)/type2.
- 0x1668 -> 0x175c; word 00000352; (unnamed)/type2.
- 0x16f8 -> 0x1764; word 0000025c; (unnamed)/type2.
- 0x170c -> 0x1768; word 000000d0; (unnamed)/type2.
- 0x1714 -> 0x176c; word 000002e3; (unnamed)/type2.

~~~asm
0x1534: mov       ip, sp [0dc0a0e1]
0x1538: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x153c: sub       fp, ip, #4 [04b04ce2]
0x1540: sub       sp, sp, #0x64 [64d04de2]
0x1544: mov       r6, r1 [0160a0e1]
0x1548: sub       r1, fp, #0x2c [2c104be2]
0x154c: mov       r7, r0 [0070a0e1]
0x1550: mov       r5, r2 [0250a0e1]
0x1554: mov       r8, #0 [0080a0e3]
0x1558: ldr       r0, [pc, #0x1f8] [f8019fe5]
0x155c: str       r8, [r1, #-4]! [048021e5]
0x1560: mov       r2, #4 [0420a0e3]
0x1564: mov       sb, r3 [0390a0e1]
0x1568: bl        #0x1568 [feffffeb] ; reloc=Backup_nread/type28
0x156c: subs      r4, r0, #0 [004050e2]
0x1570: bgt       #0x1598 [080000ca]
0x1574: mov       r3, r4 [0430a0e1]
0x1578: mov       r0, #0x81 [8100a0e3]
0x157c: ldr       r1, [pc, #0x1d8] [d8119fe5]
0x1580: mov       r2, r8 [0820a0e1]
0x1584: str       r8, [sp] [00808de5]
0x1588: mvn       r4, #0x7e [7e40e0e3]
0x158c: str       r8, [sp, #4] [04808de5]
0x1590: bl        #0x1590 [feffffeb] ; reloc=backup_logrec/type28
0x1594: b         #0x174c [6c0000ea]
0x1598: ldr       r3, [fp, #-0x30] [30301be5]
0x159c: cmp       r7, r3 [030057e1]
0x15a0: bls       #0x15c4 [0700009a]
0x15a4: stm       sp, {r3, r8} [08018de8]
0x15a8: mov       r0, #0x81 [8100a0e3]
0x15ac: ldr       r1, [pc, #0x1a8] [a8119fe5]
0x15b0: mov       r2, #1 [0120a0e3]
0x15b4: mov       r3, r7 [0730a0e1]
0x15b8: mvn       r4, #6 [0640e0e3]
0x15bc: bl        #0x15bc [feffffeb] ; reloc=backup_logrec/type28
0x15c0: b         #0x174c [610000ea]
0x15c4: add       r3, r3, #1 [013083e2]
0x15c8: str       r3, [fp, #-0x30] [30300be5]
0x15cc: ldr       r3, [pc, #0x18c] [8c319fe5]
0x15d0: ubfx      r2, r6, #0x10, #8 [5628e7e7]
0x15d4: mov       sl, #0x1c [1ca0a0e3]
0x15d8: mla       sl, sl, r2, r3 [9a322ae0]
0x15dc: mov       r0, sl [0a00a0e1]
0x15e0: bl        #0x15e0 [feffffeb] ; reloc=rt_down_read/type28
0x15e4: mov       r0, r6 [0600a0e1]
0x15e8: bl        #0x15e8 [feffffeb] ; reloc=Data_SearchId/type28
0x15ec: subs      r8, r0, #0 [008050e2]
0x15f0: beq       #0x1744 [5300000a]
0x15f4: bl        #0x15f4 [feffffeb] ; reloc=Data_GetAttr/type28
0x15f8: ands      r3, r0, #0x80 [803010e2]
0x15fc: bne       #0x1620 [0700001a]
0x1600: stm       sp, {r0, r3} [09008de8]
0x1604: mov       r2, #2 [0220a0e3]
0x1608: mov       r0, #0x81 [8100a0e3]
0x160c: ldr       r1, [pc, #0x148] [48119fe5]
0x1610: mov       r3, r6 [0630a0e1]
0x1614: mvn       r4, #2 [0240e0e3]
0x1618: bl        #0x1618 [feffffeb] ; reloc=backup_logrec/type28
0x161c: b         #0x1744 [480000ea]
0x1620: mov       r0, r8 [0800a0e1]
0x1624: bl        #0x1624 [feffffeb] ; reloc=Data_GetSize/type28
0x1628: cmp       r0, sb [090050e1]
0x162c: mov       r4, r0 [0040a0e1]
0x1630: ble       #0x1644 [030000da]
0x1634: mov       r1, r6 [0610a0e1]
0x1638: sub       r0, fp, #0x70 [70004be2]
0x163c: bl        #0xb7c [4efdffeb]
0x1640: bl        #0xba0 [56fdffeb]
0x1644: ldr       sb, [fp, #-0x30] [30901be5]
0x1648: cmp       r4, sb [090054e1]
0x164c: blo       #0x1664 [0400003a]
0x1650: mov       r0, r4 [0400a0e1]
0x1654: mov       r1, sb [0910a0e1]
0x1658: bl        #0x1658 [feffffeb] ; reloc=__aeabi_uidivmod/type28
0x165c: cmp       r1, #0 [000051e3]
0x1660: beq       #0x1684 [0700000a]
0x1664: mov       r0, #0x81 [8100a0e3]
0x1668: ldr       r1, [pc, #0xec] [ec109fe5]
0x166c: mov       r2, #3 [0320a0e3]
0x1670: mov       r3, r6 [0630a0e1]
0x1674: stm       sp, {r4, sb} [10028de8]
0x1678: bl        #0x1678 [feffffeb] ; reloc=backup_logrec/type28
0x167c: mvn       r4, #0 [0040e0e3]
0x1680: b         #0x1744 [2f0000ea]
0x1684: mov       r0, r4 [0400a0e1]
0x1688: mov       r1, sb [0910a0e1]
0x168c: bl        #0x168c [feffffeb] ; reloc=__aeabi_uidiv/type28
0x1690: cmp       r5, #0x3f000000 [3f0455e3]
0x1694: mov       r4, r0 [0040a0e1]
0x1698: mul       r7, r7, r0 [970007e0]
0x169c: bhs       #0x172c [2200002a]
0x16a0: mov       r0, r8 [0800a0e1]
0x16a4: bl        #0x16a4 [feffffeb] ; reloc=Data_GetDataPt/type28
0x16a8: mov       r2, sp [0d20a0e1]
0x16ac: bic       r3, r2, #0x1fc0 [7f3dc2e3]
0x16b0: bic       r3, r3, #0x3f [3f30c3e3]
0x16b4: ldr       r3, [r3, #8] [083093e5]
0x16b8: adds      r2, r5, r4 [042095e0]
0x16bc: sbcslo    r2, r2, r3 [0320d230]
0x16c0: movlo     r3, #0 [0030a033]
0x16c4: cmp       r3, #0 [000053e3]
0x16c8: movne     r6, r4 [0460a011]
0x16cc: mov       r1, r0 [0010a0e1]
0x16d0: bne       #0x16e8 [0400001a]
0x16d4: mov       r0, r5 [0500a0e1]
0x16d8: add       r1, r1, r7 [071081e0]
0x16dc: mov       r2, r4 [0420a0e1]
0x16e0: bl        #0x16e0 [feffffeb] ; reloc=__copy_to_user/type28
0x16e4: mov       r6, r0 [0060a0e1]
0x16e8: cmp       r6, #0 [000056e3]
0x16ec: beq       #0x1744 [1400000a]
0x16f0: mov       r0, r8 [0800a0e1]
0x16f4: bl        #0x16f4 [feffffeb] ; reloc=Data_GetDataPt/type28
0x16f8: ldr       r3, [pc, #0x64] [64309fe5]
0x16fc: mov       r1, #0 [0010a0e3]
0x1700: mov       r2, #1 [0120a0e3]
0x1704: str       r5, [sp, #0x10] [10508de5]
0x1708: str       r3, [sp] [00308de5]
0x170c: ldr       r3, [pc, #0x54] [54309fe5]
0x1710: stmib     sp, {r3, r6} [48008de9]
0x1714: ldr       r3, [pc, #0x50] [50309fe5]
0x1718: add       r7, r0, r7 [077080e0]
0x171c: mov       r0, #0x3e [3e00a0e3]
0x1720: str       r7, [sp, #0xc] [0c708de5]
0x1724: bl        #0x364 [0efbffeb]
0x1728: b         #0x1744 [050000ea]
0x172c: mov       r0, r8 [0800a0e1]
0x1730: bl        #0x1730 [feffffeb] ; reloc=Data_GetDataPt/type28
0x1734: mov       r2, r4 [0420a0e1]
0x1738: add       r1, r0, r7 [071080e0]
0x173c: mov       r0, r5 [0500a0e1]
0x1740: bl        #0x1740 [feffffeb] ; reloc=memcpy/type28
0x1744: mov       r0, sl [0a00a0e1]
0x1748: bl        #0x1748 [feffffeb] ; reloc=rt_up_read/type28
0x174c: mov       r0, r4 [0400a0e1]
0x1750: sub       sp, fp, #0x28 [28d04be2]
0x1754: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x1758: eorseq    r0, lr, ip [0c003e00]
0x175c: andeq     r0, r0, r2, asr r3 [52030000] ; reloc=(unnamed)/type2
0x1760: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
0x1764: andeq     r0, r0, ip, asr r2 [5c020000] ; reloc=(unnamed)/type2
0x1768: ldrdeq    r0, r1, [r0], -r0 [d0000000] ; reloc=(unnamed)/type2
0x176c: andeq     r0, r0, r3, ror #5 [e3020000] ; reloc=(unnamed)/type2
~~~

#### Backup_read_multi at 0x1770 (260 bytes, ARM)

Calls:
- 0x17b4 -> 0x17b4 (rt_down_read/type28).
- 0x17d8 -> 0x17d8 (rt_up_read/type28).
- 0x17f4 -> 0x17f4 (rt_down_read/type28).
- 0x1808 -> 0xc20 (no relocation).
- 0x1830 -> 0x1830 (backup_logrec/type28).
- 0x185c -> 0x185c (rt_up_read/type28).

Literal references:
- 0x179c -> 0x186c; word 00000000; backup_rwlock/type2.
- 0x17c4 -> 0x186c; word 00000000; backup_rwlock/type2.
- 0x1828 -> 0x1870; word 0000036c; (unnamed)/type2.
- 0x184c -> 0x186c; word 00000000; backup_rwlock/type2.

~~~asm
0x1770: mov       ip, sp [0dc0a0e1]
0x1774: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x1778: sub       fp, ip, #4 [04b04ce2]
0x177c: sub       sp, sp, #0x14 [14d04de2]
0x1780: ldr       r4, [r0] [004090e5]
0x1784: mov       r5, r0 [0050a0e1]
0x1788: mov       r8, r1 [0180a0e1]
0x178c: cmp       r4, #0 [000054e3]
0x1790: moveq     r0, r4 [0400a001]
0x1794: beq       #0x1864 [3200000a]
0x1798: lsr       r0, r4, #0x10 [2408a0e1]
0x179c: ldr       r3, [pc, #0xc8] [c8309fe5]
0x17a0: mov       r2, #0x1c [1c20a0e3]
0x17a4: mov       r6, #0 [0060a0e3]
0x17a8: uxth      r7, r0 [7070ffe6]
0x17ac: and       r0, r0, #0xff [ff0000e2]
0x17b0: mla       r0, r2, r0, r3 [923020e0]
0x17b4: bl        #0x17b4 [feffffeb] ; reloc=rt_down_read/type28
0x17b8: b         #0x183c [1f0000ea]
0x17bc: cmp       r7, r3, lsr #16 [230857e1]
0x17c0: beq       #0x17f8 [0c00000a]
0x17c4: ldr       sb, [pc, #0xa0] [a0909fe5]
0x17c8: mov       r3, #0x1c [1c30a0e3]
0x17cc: ubfx      r0, r4, #0x10, #8 [5408e7e7]
0x17d0: str       r3, [fp, #-0x30] [30300be5]
0x17d4: mla       r0, r3, r0, sb [939020e0]
0x17d8: bl        #0x17d8 [feffffeb] ; reloc=rt_up_read/type28
0x17dc: ldr       r4, [r5, #-4] [044015e5]
0x17e0: ldr       r3, [fp, #-0x30] [30301be5]
0x17e4: lsr       r0, r4, #0x10 [2408a0e1]
0x17e8: uxth      r7, r0 [7070ffe6]
0x17ec: and       r0, r0, #0xff [ff0000e2]
0x17f0: mla       r0, r3, r0, sb [939020e0]
0x17f4: bl        #0x17f4 [feffffeb] ; reloc=rt_down_read/type28
0x17f8: mov       r2, #0 [0020a0e3]
0x17fc: ldr       r0, [r5, #-4] [040015e5]
0x1800: ldr       r1, [r8], #4 [041098e4]
0x1804: mov       r3, r2 [0230a0e1]
0x1808: bl        #0xc20 [04fdffeb]
0x180c: cmp       r0, #0 [000050e3]
0x1810: bgt       #0x1838 [080000ca]
0x1814: mov       r2, #0 [0020a0e3]
0x1818: mov       r0, #0x81 [8100a0e3]
0x181c: str       r2, [sp] [00208de5]
0x1820: mvn       r6, #0 [0060e0e3]
0x1824: str       r2, [sp, #4] [04208de5]
0x1828: ldr       r1, [pc, #0x40] [40109fe5]
0x182c: ldr       r3, [sl] [00309ae5]
0x1830: bl        #0x1830 [feffffeb] ; reloc=backup_logrec/type28
0x1834: b         #0x184c [040000ea]
0x1838: add       r6, r6, #1 [016086e2]
0x183c: mov       sl, r5 [05a0a0e1]
0x1840: ldr       r3, [r5], #4 [043095e4]
0x1844: cmp       r3, #0 [000053e3]
0x1848: bne       #0x17bc [dbffff1a]
0x184c: ldr       r3, [pc, #0x18] [18309fe5]
0x1850: ubfx      r4, r4, #0x10, #8 [5448e7e7]
0x1854: mov       r0, #0x1c [1c00a0e3]
0x1858: mla       r0, r0, r4, r3 [903420e0]
0x185c: bl        #0x185c [feffffeb] ; reloc=rt_up_read/type28
0x1860: mov       r0, r6 [0600a0e1]
0x1864: sub       sp, fp, #0x28 [28d04be2]
0x1868: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x186c: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
0x1870: andeq     r0, r0, ip, ror #6 [6c030000] ; reloc=(unnamed)/type2
~~~

#### Backup_nread_multi at 0x1874 (300 bytes, ARM)

Calls:
- 0x18c0 -> 0x18c0 (rt_down_read/type28).
- 0x18e8 -> 0x18e8 (rt_up_read/type28).
- 0x1908 -> 0x1908 (rt_down_read/type28).
- 0x1920 -> 0xc20 (no relocation).
- 0x194c -> 0x194c (backup_logrec/type28).
- 0x1988 -> 0x1988 (rt_up_read/type28).

Literal references:
- 0x18a4 -> 0x1998; word 00000000; backup_rwlock/type2.
- 0x18d0 -> 0x1998; word 00000000; backup_rwlock/type2.
- 0x1944 -> 0x199c; word 0000037e; (unnamed)/type2.
- 0x1978 -> 0x1998; word 00000000; backup_rwlock/type2.

~~~asm
0x1874: mov       ip, sp [0dc0a0e1]
0x1878: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x187c: sub       fp, ip, #4 [04b04ce2]
0x1880: sub       sp, sp, #0x1c [1cd04de2]
0x1884: ldr       r5, [r0] [005090e5]
0x1888: mov       r6, r0 [0060a0e1]
0x188c: mov       sb, r1 [0190a0e1]
0x1890: mov       r8, r2 [0280a0e1]
0x1894: cmp       r5, #0 [000055e3]
0x1898: moveq     r0, r5 [0500a001]
0x189c: beq       #0x1990 [3b00000a]
0x18a0: lsr       r0, r5, #0x10 [2508a0e1]
0x18a4: ldr       r3, [pc, #0xec] [ec309fe5]
0x18a8: mov       r2, #0x1c [1c20a0e3]
0x18ac: mov       r4, #0 [0040a0e3]
0x18b0: uxth      sl, r0 [70a0ffe6]
0x18b4: and       r0, r0, #0xff [ff0000e2]
0x18b8: mov       r7, r4 [0470a0e1]
0x18bc: mla       r0, r2, r0, r3 [923020e0]
0x18c0: bl        #0x18c0 [feffffeb] ; reloc=rt_down_read/type28
0x18c4: b         #0x1958 [230000ea]
0x18c8: cmp       sl, r3, lsr #16 [23085ae1]
0x18cc: beq       #0x190c [0e00000a]
0x18d0: ldr       r3, [pc, #0xc0] [c0309fe5]
0x18d4: mov       r2, #0x1c [1c20a0e3]
0x18d8: ubfx      r0, r5, #0x10, #8 [5508e7e7]
0x18dc: str       r2, [fp, #-0x34] [34200be5]
0x18e0: mla       r0, r2, r0, r3 [923020e0]
0x18e4: str       r3, [fp, #-0x38] [38300be5]
0x18e8: bl        #0x18e8 [feffffeb] ; reloc=rt_up_read/type28
0x18ec: ldr       r5, [r6, r4] [045096e7]
0x18f0: ldr       r2, [fp, #-0x34] [34201be5]
0x18f4: ldr       r3, [fp, #-0x38] [38301be5]
0x18f8: lsr       r0, r5, #0x10 [2508a0e1]
0x18fc: uxth      sl, r0 [70a0ffe6]
0x1900: and       r0, r0, #0xff [ff0000e2]
0x1904: mla       r0, r2, r0, r3 [923020e0]
0x1908: bl        #0x1908 [feffffeb] ; reloc=rt_down_read/type28
0x190c: ldr       r0, [r6, r4] [040096e7]
0x1910: mov       r3, #1 [0130a0e3]
0x1914: ldr       r1, [sb, r4] [041099e7]
0x1918: ldr       r2, [r8, r4] [042098e7]
0x191c: add       r4, r4, #4 [044084e2]
0x1920: bl        #0xc20 [befcffeb]
0x1924: cmp       r0, #0 [000050e3]
0x1928: bgt       #0x1954 [090000ca]
0x192c: ldr       ip, [fp, #-0x30] [30c01be5]
0x1930: mov       r2, #0 [0020a0e3]
0x1934: mov       r0, #0x81 [8100a0e3]
0x1938: str       r2, [sp] [00208de5]
0x193c: str       r2, [sp, #4] [04208de5]
0x1940: mvn       r7, #0 [0070e0e3]
0x1944: ldr       r1, [pc, #0x50] [50109fe5]
0x1948: ldr       r3, [ip] [00309ce5]
0x194c: bl        #0x194c [feffffeb] ; reloc=backup_logrec/type28
0x1950: b         #0x1978 [080000ea]
0x1954: add       r7, r7, #1 [017087e2]
0x1958: add       r3, r6, r4 [043086e0]
0x195c: str       r3, [fp, #-0x30] [30300be5]
0x1960: ldr       r3, [r6, r4] [043096e7]
0x1964: cmp       r3, #0 [000053e3]
0x1968: beq       #0x1978 [0200000a]
0x196c: ldr       r2, [r8, r4] [042098e7]
0x1970: cmp       r2, #0 [000052e3]
0x1974: bne       #0x18c8 [d3ffff1a]
0x1978: ldr       r3, [pc, #0x18] [18309fe5]
0x197c: ubfx      r5, r5, #0x10, #8 [5558e7e7]
0x1980: mov       r0, #0x1c [1c00a0e3]
0x1984: mla       r0, r0, r5, r3 [903520e0]
0x1988: bl        #0x1988 [feffffeb] ; reloc=rt_up_read/type28
0x198c: mov       r0, r7 [0700a0e1]
0x1990: sub       sp, fp, #0x28 [28d04be2]
0x1994: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x1998: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
0x199c: andeq     r0, r0, lr, ror r3 [7e030000] ; reloc=(unnamed)/type2
~~~

#### Backup_write at 0x19a0 (24 bytes, ARM)

Calls:
- 0x19b0 -> 0x894 (no relocation).

Literal references:
- None decoded.

~~~asm
0x19a0: mov       ip, sp [0dc0a0e1]
0x19a4: push      {fp, ip, lr, pc} [00d82de9]
0x19a8: sub       fp, ip, #4 [04b04ce2]
0x19ac: mov       r3, #0 [0030a0e3]
0x19b0: bl        #0x894 [b7fbffeb]
0x19b4: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### Backup_write_vsize at 0x19b8 (20 bytes, ARM)

Calls:
- 0x19c4 -> 0x894 (no relocation).

Literal references:
- None decoded.

~~~asm
0x19b8: mov       ip, sp [0dc0a0e1]
0x19bc: push      {fp, ip, lr, pc} [00d82de9]
0x19c0: sub       fp, ip, #4 [04b04ce2]
0x19c4: bl        #0x894 [b2fbffeb]
0x19c8: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### Backup_write_setting_attr at 0x19cc (744 bytes, ARM)

Calls:
- 0x19f8 -> 0x19f8 (Data_GetHeader/type28).
- 0x1a08 -> 0x1a08 (Backup_read/type28).
- 0x1a30 -> 0x1a30 (backup_logrec/type28).
- 0x1a5c -> 0x1a5c (backup_logrec/type28).
- 0x1a8c -> 0x1a8c (backup_logrec/type28).
- 0x1aa8 -> 0x1aa8 (rt_down_write/type28).
- 0x1ab0 -> 0x1ab0 (Data_SearchId/type28).
- 0x1abc -> 0x1abc (Data_GetAttr/type28).
- 0x1adc -> 0x1adc (Data_GetID1/type28).
- 0x1aec -> 0x1aec (rt_up_write/type28).
- 0x1af4 -> 0x1af4 (Data_GetID1/type28).
- 0x1b14 -> 0x1b14 (backup_logrec/type28).
- 0x1b20 -> 0x1b20 (Data_GetVmaxSize/type28).
- 0x1b30 -> 0x1b30 (rt_up_write/type28).
- 0x1b44 -> 0x1b44 (Data_GetSize/type28).
- 0x1b5c -> 0x1b5c (__aeabi_uidivmod/type28).
- 0x1b6c -> 0x1b6c (rt_up_write/type28).
- 0x1b90 -> 0x1b90 (backup_logrec/type28).
- 0x1ba0 -> 0x1ba0 (__aeabi_uidiv/type28).
- 0x1bb8 -> 0x1bb8 (Data_GetDataPt/type28).
- 0x1bec -> 0x1bec (__copy_from_user/type28).
- 0x1c0c -> 0x1c0c (__memzero/type28).
- 0x1c14 -> 0x1c14 (Data_GetDataPt/type28).
- 0x1c44 -> 0x364 (no relocation).
- 0x1c50 -> 0x1c50 (Data_GetDataPt/type28).
- 0x1c60 -> 0x1c60 (memcpy/type28).
- 0x1c70 -> 0x1c70 (rt_up_write/type28).
- 0x1c8c -> 0x1c8c (backup_sharedcb_send_msg/type28).

Literal references:
- 0x1a04 -> 0x1c9c; word 003e000c; no relocation.
- 0x1a1c -> 0x1ca0; word 00000391; (unnamed)/type2.
- 0x1a4c -> 0x1ca0; word 00000391; (unnamed)/type2.
- 0x1a78 -> 0x1ca0; word 00000391; (unnamed)/type2.
- 0x1a94 -> 0x1ca4; word 00000000; backup_rwlock/type2.
- 0x1af8 -> 0x1ca0; word 00000391; (unnamed)/type2.
- 0x1b80 -> 0x1ca0; word 00000391; (unnamed)/type2.
- 0x1c18 -> 0x1ca8; word 0000025c; (unnamed)/type2.
- 0x1c2c -> 0x1cac; word 000000ea; (unnamed)/type2.
- 0x1c34 -> 0x1cb0; word 0000029b; (unnamed)/type2.

~~~asm
0x19cc: mov       ip, sp [0dc0a0e1]
0x19d0: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x19d4: sub       fp, ip, #4 [04b04ce2]
0x19d8: sub       sp, sp, #0x2c [2cd04de2]
0x19dc: sub       r4, fp, #0x2c [2c404be2]
0x19e0: mov       r8, #0 [0080a0e3]
0x19e4: mov       r7, r1 [0170a0e1]
0x19e8: mov       r6, r2 [0260a0e1]
0x19ec: str       r8, [r4, #-4]! [048024e5]
0x19f0: mov       r5, r3 [0350a0e1]
0x19f4: mov       sl, r0 [00a0a0e1]
0x19f8: bl        #0x19f8 [feffffeb] ; reloc=Data_GetHeader/type28
0x19fc: mov       r1, r4 [0410a0e1]
0x1a00: mov       sb, r0 [0090a0e1]
0x1a04: ldr       r0, [pc, #0x290] [90029fe5]
0x1a08: bl        #0x1a08 [feffffeb] ; reloc=Backup_read/type28
0x1a0c: subs      r4, r0, #0 [004050e2]
0x1a10: bgt       #0x1a38 [080000ca]
0x1a14: mov       r3, r4 [0430a0e1]
0x1a18: mov       r0, #0x81 [8100a0e3]
0x1a1c: ldr       r1, [pc, #0x27c] [7c129fe5]
0x1a20: mov       r2, r8 [0820a0e1]
0x1a24: str       r8, [sp] [00808de5]
0x1a28: mvn       r4, #0x7e [7e40e0e3]
0x1a2c: str       r8, [sp, #4] [04808de5]
0x1a30: bl        #0x1a30 [feffffeb] ; reloc=backup_logrec/type28
0x1a34: b         #0x1c90 [950000ea]
0x1a38: ldr       r3, [fp, #-0x30] [30301be5]
0x1a3c: cmp       sl, r3 [03005ae1]
0x1a40: bls       #0x1a64 [0700009a]
0x1a44: stm       sp, {r3, r8} [08018de8]
0x1a48: mov       r0, #0x81 [8100a0e3]
0x1a4c: ldr       r1, [pc, #0x24c] [4c129fe5]
0x1a50: mov       r2, #1 [0120a0e3]
0x1a54: mov       r3, sl [0a30a0e1]
0x1a58: mvn       r4, #6 [0640e0e3]
0x1a5c: bl        #0x1a5c [feffffeb] ; reloc=backup_logrec/type28
0x1a60: b         #0x1c90 [8a0000ea]
0x1a64: cmp       r7, r6, lsr #16 [260857e1]
0x1a68: add       r3, r3, #1 [013083e2]
0x1a6c: str       r3, [fp, #-0x30] [30300be5]
0x1a70: beq       #0x1a94 [0700000a]
0x1a74: mov       r0, #0x81 [8100a0e3]
0x1a78: ldr       r1, [pc, #0x220] [20129fe5]
0x1a7c: mov       r2, #2 [0220a0e3]
0x1a80: mov       r3, r7 [0730a0e1]
0x1a84: stm       sp, {r6, r8} [40018de8]
0x1a88: mvn       r4, #3 [0340e0e3]
0x1a8c: bl        #0x1a8c [feffffeb] ; reloc=backup_logrec/type28
0x1a90: b         #0x1c90 [7e0000ea]
0x1a94: ldr       r3, [pc, #0x208] [08329fe5]
0x1a98: mov       r2, #0x1c [1c20a0e3]
0x1a9c: and       r7, r7, #0xff [ff7007e2]
0x1aa0: mla       r7, r2, r7, r3 [923727e0]
0x1aa4: mov       r0, r7 [0700a0e1]
0x1aa8: bl        #0x1aa8 [feffffeb] ; reloc=rt_down_write/type28
0x1aac: mov       r0, r6 [0600a0e1]
0x1ab0: bl        #0x1ab0 [feffffeb] ; reloc=Data_SearchId/type28
0x1ab4: subs      r8, r0, #0 [008050e2]
0x1ab8: beq       #0x1c68 [6a00000a]
0x1abc: bl        #0x1abc [feffffeb] ; reloc=Data_GetAttr/type28
0x1ac0: tst       r0, #0x80 [800010e3]
0x1ac4: mov       r4, r0 [0040a0e1]
0x1ac8: str       r0, [fp, #-0x38] [38000be5]
0x1acc: beq       #0x1ae8 [0500000a]
0x1ad0: tst       r0, #1 [010010e3]
0x1ad4: beq       #0x1b1c [1000000a]
0x1ad8: mov       r0, sb [0900a0e1]
0x1adc: bl        #0x1adc [feffffeb] ; reloc=Data_GetID1/type28
0x1ae0: cmp       r0, #1 [010050e3]
0x1ae4: bne       #0x1b1c [0c00001a]
0x1ae8: mov       r0, r7 [0700a0e1]
0x1aec: bl        #0x1aec [feffffeb] ; reloc=rt_up_write/type28
0x1af0: mov       r0, sb [0900a0e1]
0x1af4: bl        #0x1af4 [feffffeb] ; reloc=Data_GetID1/type28
0x1af8: ldr       r1, [pc, #0x1a0] [a0119fe5]
0x1afc: mov       r2, #3 [0320a0e3]
0x1b00: mov       r3, r6 [0630a0e1]
0x1b04: str       r4, [sp] [00408de5]
0x1b08: mvn       r4, #2 [0240e0e3]
0x1b0c: str       r0, [sp, #4] [04008de5]
0x1b10: mov       r0, #0x81 [8100a0e3]
0x1b14: bl        #0x1b14 [feffffeb] ; reloc=backup_logrec/type28
0x1b18: b         #0x1c90 [5c0000ea]
0x1b1c: mov       r0, r8 [0800a0e1]
0x1b20: bl        #0x1b20 [feffffeb] ; reloc=Data_GetVmaxSize/type28
0x1b24: subs      r4, r0, #0 [004050e2]
0x1b28: beq       #0x1b40 [0400000a]
0x1b2c: mov       r0, r7 [0700a0e1]
0x1b30: bl        #0x1b30 [feffffeb] ; reloc=rt_up_write/type28
0x1b34: str       r4, [sp] [00408de5]
0x1b38: mov       r3, #0 [0030a0e3]
0x1b3c: b         #0x1b78 [0d0000ea]
0x1b40: mov       r0, r8 [0800a0e1]
0x1b44: bl        #0x1b44 [feffffeb] ; reloc=Data_GetSize/type28
0x1b48: ldr       r4, [fp, #-0x30] [30401be5]
0x1b4c: cmp       r0, r4 [040050e1]
0x1b50: mov       sb, r0 [0090a0e1]
0x1b54: blo       #0x1b68 [0300003a]
0x1b58: mov       r1, r4 [0410a0e1]
0x1b5c: bl        #0x1b5c [feffffeb] ; reloc=__aeabi_uidivmod/type28
0x1b60: cmp       r1, #0 [000051e3]
0x1b64: beq       #0x1b98 [0b00000a]
0x1b68: mov       r0, r7 [0700a0e1]
0x1b6c: bl        #0x1b6c [feffffeb] ; reloc=rt_up_write/type28
0x1b70: ldr       r3, [fp, #-0x30] [30301be5]
0x1b74: str       sb, [sp] [00908de5]
0x1b78: str       r3, [sp, #4] [04308de5]
0x1b7c: mov       r0, #0x81 [8100a0e3]
0x1b80: ldr       r1, [pc, #0x118] [18119fe5]
0x1b84: mov       r2, #4 [0420a0e3]
0x1b88: mov       r3, r6 [0630a0e1]
0x1b8c: mvn       r4, #0 [0040e0e3]
0x1b90: bl        #0x1b90 [feffffeb] ; reloc=backup_logrec/type28
0x1b94: b         #0x1c90 [3d0000ea]
0x1b98: mov       r1, r4 [0410a0e1]
0x1b9c: mov       r0, sb [0900a0e1]
0x1ba0: bl        #0x1ba0 [feffffeb] ; reloc=__aeabi_uidiv/type28
0x1ba4: cmp       r5, #0x3f000000 [3f0455e3]
0x1ba8: mov       r4, r0 [0040a0e1]
0x1bac: mul       sl, sl, r0 [9a000ae0]
0x1bb0: bhs       #0x1c4c [2500002a]
0x1bb4: mov       r0, r8 [0800a0e1]
0x1bb8: bl        #0x1bb8 [feffffeb] ; reloc=Data_GetDataPt/type28
0x1bbc: mov       r2, sp [0d20a0e1]
0x1bc0: bic       r3, r2, #0x1fc0 [7f3dc2e3]
0x1bc4: bic       r3, r3, #0x3f [3f30c3e3]
0x1bc8: ldr       r3, [r3, #8] [083093e5]
0x1bcc: adds      r2, r5, r4 [042095e0]
0x1bd0: sbcslo    r2, r2, r3 [0320d230]
0x1bd4: movlo     r3, #0 [0030a033]
0x1bd8: cmp       r3, #0 [000053e3]
0x1bdc: add       r0, r0, sl [0a0080e0]
0x1be0: bne       #0x1bfc [0500001a]
0x1be4: mov       r1, r5 [0510a0e1]
0x1be8: mov       r2, r4 [0420a0e1]
0x1bec: bl        #0x1bec [feffffeb] ; reloc=__copy_from_user/type28
0x1bf0: subs      sb, r0, #0 [009050e2]
0x1bf4: beq       #0x1c6c [1c00000a]
0x1bf8: b         #0x1c10 [040000ea]
0x1bfc: cmp       r4, #0 [000054e3]
0x1c00: beq       #0x1c6c [1900000a]
0x1c04: mov       r1, r4 [0410a0e1]
0x1c08: mov       sb, r4 [0490a0e1]
0x1c0c: bl        #0x1c0c [feffffeb] ; reloc=__memzero/type28
0x1c10: mov       r0, r8 [0800a0e1]
0x1c14: bl        #0x1c14 [feffffeb] ; reloc=Data_GetDataPt/type28
0x1c18: ldr       r3, [pc, #0x88] [88309fe5]
0x1c1c: mov       r1, #0 [0010a0e3]
0x1c20: mov       r2, #1 [0120a0e3]
0x1c24: str       r5, [sp, #0xc] [0c508de5]
0x1c28: str       r3, [sp] [00308de5]
0x1c2c: ldr       r3, [pc, #0x78] [78309fe5]
0x1c30: stmib     sp, {r3, sb} [08028de9]
0x1c34: ldr       r3, [pc, #0x74] [74309fe5]
0x1c38: add       r0, r0, sl [0a0080e0]
0x1c3c: str       r0, [sp, #0x10] [10008de5]
0x1c40: mov       r0, #0x3e [3e00a0e3]
0x1c44: bl        #0x364 [c6f9ffeb]
0x1c48: b         #0x1c6c [070000ea]
0x1c4c: mov       r0, r8 [0800a0e1]
0x1c50: bl        #0x1c50 [feffffeb] ; reloc=Data_GetDataPt/type28
0x1c54: mov       r1, r5 [0510a0e1]
0x1c58: mov       r2, r4 [0420a0e1]
0x1c5c: add       r0, r0, sl [0a0080e0]
0x1c60: bl        #0x1c60 [feffffeb] ; reloc=memcpy/type28
0x1c64: b         #0x1c6c [000000ea]
0x1c68: str       r8, [fp, #-0x38] [38800be5]
0x1c6c: mov       r0, r7 [0700a0e1]
0x1c70: bl        #0x1c70 [feffffeb] ; reloc=rt_up_write/type28
0x1c74: ldr       r3, [fp, #-0x38] [38301be5]
0x1c78: tst       r3, #8 [080013e3]
0x1c7c: beq       #0x1c90 [0300000a]
0x1c80: mov       r0, r6 [0600a0e1]
0x1c84: mov       r1, r4 [0410a0e1]
0x1c88: mov       r2, r5 [0520a0e1]
0x1c8c: bl        #0x1c8c [feffffeb] ; reloc=backup_sharedcb_send_msg/type28
0x1c90: mov       r0, r4 [0400a0e1]
0x1c94: sub       sp, fp, #0x28 [28d04be2]
0x1c98: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x1c9c: eorseq    r0, lr, ip [0c003e00]
0x1ca0: muleq     r0, r1, r3 [91030000] ; reloc=(unnamed)/type2
0x1ca4: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
0x1ca8: andeq     r0, r0, ip, asr r2 [5c020000] ; reloc=(unnamed)/type2
0x1cac: andeq     r0, r0, sl, ror #1 [ea000000] ; reloc=(unnamed)/type2
0x1cb0: muleq     r0, fp, r2 [9b020000] ; reloc=(unnamed)/type2
~~~

#### Backup_write_multi at 0x1cb4 (252 bytes, ARM)

Calls:
- 0x1ce8 -> 0x1ce8 (rt_down_write/type28).
- 0x1d14 -> 0x1d14 (backup_logrec/type28).
- 0x1d1c -> 0x474 (no relocation).
- 0x1d48 -> 0x1d48 (backup_logrec/type28).
- 0x1d68 -> 0x1d68 (rt_up_write/type28).
- 0x1d8c -> 0x894 (no relocation).

Literal references:
- 0x1cc4 -> 0x1da8; word 00000000; backup_rwlock/type2.
- 0x1d04 -> 0x1dac; word 000003ab; (unnamed)/type2.
- 0x1d40 -> 0x1dac; word 000003ab; (unnamed)/type2.

~~~asm
0x1cb4: mov       ip, sp [0dc0a0e1]
0x1cb8: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x1cbc: sub       fp, ip, #4 [04b04ce2]
0x1cc0: sub       sp, sp, #0xc [0cd04de2]
0x1cc4: ldr       r3, [pc, #0xdc] [dc309fe5]
0x1cc8: mov       r8, r2 [0280a0e1]
0x1ccc: mov       r7, #0x1c [1c70a0e3]
0x1cd0: uxtb      r2, r0 [7020efe6]
0x1cd4: mov       r6, r1 [0160a0e1]
0x1cd8: mov       r4, r0 [0040a0e1]
0x1cdc: mla       r7, r7, r2, r3 [973227e0]
0x1ce0: mov       sb, r6 [0690a0e1]
0x1ce4: mov       r0, r7 [0700a0e1]
0x1ce8: bl        #0x1ce8 [feffffeb] ; reloc=rt_down_write/type28
0x1cec: b         #0x1d50 [170000ea]
0x1cf0: cmp       r4, r0, lsr #16 [200854e1]
0x1cf4: beq       #0x1d1c [0800000a]
0x1cf8: str       r0, [sp] [00008de5]
0x1cfc: mov       r2, #0 [0020a0e3]
0x1d00: mov       r0, #0x81 [8100a0e3]
0x1d04: ldr       r1, [pc, #0xa0] [a0109fe5]
0x1d08: mov       r3, r4 [0430a0e1]
0x1d0c: str       r2, [sp, #4] [04208de5]
0x1d10: mvn       r5, #3 [0350e0e3]
0x1d14: bl        #0x1d14 [feffffeb] ; reloc=backup_logrec/type28
0x1d18: b         #0x1d64 [110000ea]
0x1d1c: bl        #0x474 [d4f9ffeb]
0x1d20: cmp       r0, #0 [000050e3]
0x1d24: bgt       #0x1d50 [090000ca]
0x1d28: mov       r3, #0 [0030a0e3]
0x1d2c: mov       r0, #0x81 [8100a0e3]
0x1d30: str       r3, [sp] [00308de5]
0x1d34: mov       r2, #1 [0120a0e3]
0x1d38: str       r3, [sp, #4] [04308de5]
0x1d3c: mvn       r5, #0 [0050e0e3]
0x1d40: ldr       r1, [pc, #0x64] [64109fe5]
0x1d44: ldr       r3, [sl] [00309ae5]
0x1d48: bl        #0x1d48 [feffffeb] ; reloc=backup_logrec/type28
0x1d4c: b         #0x1d64 [040000ea]
0x1d50: mov       sl, sb [09a0a0e1]
0x1d54: ldr       r0, [sb], #4 [040099e4]
0x1d58: cmp       r0, #0 [000050e3]
0x1d5c: bne       #0x1cf0 [e3ffff1a]
0x1d60: mov       r5, r0 [0050a0e1]
0x1d64: mov       r0, r7 [0700a0e1]
0x1d68: bl        #0x1d68 [feffffeb] ; reloc=rt_up_write/type28
0x1d6c: cmp       r5, #0 [000055e3]
0x1d70: moveq     r7, r8 [0870a001]
0x1d74: beq       #0x1d90 [0500000a]
0x1d78: b         #0x1d9c [070000ea]
0x1d7c: mov       r0, r4 [0400a0e1]
0x1d80: ldr       r2, [r7], #4 [042097e4]
0x1d84: mov       r3, #0 [0030a0e3]
0x1d88: add       r5, r5, #1 [015085e2]
0x1d8c: bl        #0x894 [c0faffeb]
0x1d90: ldr       r1, [r6], #4 [041096e4]
0x1d94: cmp       r1, #0 [000051e3]
0x1d98: bne       #0x1d7c [f7ffff1a]
0x1d9c: mov       r0, r5 [0500a0e1]
0x1da0: sub       sp, fp, #0x28 [28d04be2]
0x1da4: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x1da8: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
0x1dac: andeq     r0, r0, fp, lsr #7 [ab030000] ; reloc=(unnamed)/type2
~~~

#### Backup_sync_subsystem at 0x1db0 (508 bytes, ARM)

Calls:
- 0x1ddc -> 0x1ddc (backup_senser_malloc/type28).
- 0x1e08 -> 0x364 (no relocation).
- 0x1e24 -> 0x1e24 (backup_logrec/type28).
- 0x1e2c -> 0x1e2c (arch_phys_to_cache/type28).
- 0x1e38 -> 0x1e38 (backupfile_get_filename/type28).
- 0x1e44 -> 0x1e44 (backupfile_load_file/type28).
- 0x1e70 -> 0x364 (no relocation).
- 0x1e8c -> 0x1e8c (backup_logrec/type28).
- 0x1e9c -> 0x1e9c (Overwrite_Data_init/type28).
- 0x1ea4 -> 0x1ea4 (Overwrite_Data_GetSidTable/type28).
- 0x1ebc -> 0x1ebc (rt_down_read/type28).
- 0x1ed8 -> 0x1ed8 (Overwrite_Data_SearchId/type28).
- 0x1ee8 -> 0x1ee8 (Data_SearchId/type28).
- 0x1f04 -> 0x1f04 (Overwrite_Data_GetSize/type28).
- 0x1f10 -> 0x1f10 (Data_GetSize/type28).
- 0x1f24 -> 0x1f24 (Overwrite_Data_GetDataPt/type28).
- 0x1f34 -> 0x1f34 (Data_GetDataPt/type28).
- 0x1f48 -> 0x1f48 (memcpy/type28).
- 0x1f68 -> 0x1f68 (rt_up_read/type28).
- 0x1f7c -> 0x1f7c (backupfile_save_file/type28).
- 0x1f84 -> 0x1f84 (backup_senser_free/type28).

Literal references:
- 0x1de8 -> 0x1f90; word 0000025c; (unnamed)/type2.
- 0x1dfc -> 0x1f94; word 00000104; (unnamed)/type2.
- 0x1e04 -> 0x1f98; word 000003be; (unnamed)/type2.
- 0x1e10 -> 0x1f9c; word 000003d4; (unnamed)/type2.
- 0x1e50 -> 0x1f90; word 0000025c; (unnamed)/type2.
- 0x1e64 -> 0x1f94; word 00000104; (unnamed)/type2.
- 0x1e6c -> 0x1fa0; word 000003ea; (unnamed)/type2.
- 0x1e78 -> 0x1f9c; word 000003d4; (unnamed)/type2.
- 0x1ea8 -> 0x1fa4; word 00000000; backup_rwlock/type2.
- 0x1f6c -> 0x1fa8; word 00000000; Backup_bin_size/type2.

~~~asm
0x1db0: mov       ip, sp [0dc0a0e1]
0x1db4: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x1db8: sub       fp, ip, #4 [04b04ce2]
0x1dbc: sub       sp, sp, #0x2c [2cd04de2]
0x1dc0: mov       r1, #0x100000 [0116a0e3]
0x1dc4: mov       r7, r0 [0070a0e1]
0x1dc8: sub       r0, fp, #0x40 [40004be2]
0x1dcc: mov       r5, #0 [0050a0e3]
0x1dd0: str       r5, [fp, #-0x30] [30500be5]
0x1dd4: str       r5, [fp, #-0x40] [40500be5]
0x1dd8: str       r5, [fp, #-0x34] [34500be5]
0x1ddc: bl        #0x1ddc [feffffeb] ; reloc=backup_senser_malloc/type28
0x1de0: subs      r4, r0, #0 [004050e2]
0x1de4: bne       #0x1e2c [1000001a]
0x1de8: ldr       r3, [pc, #0x1a0] [a0319fe5]
0x1dec: mov       r1, r4 [0410a0e1]
0x1df0: add       r0, r0, #0x3e [3e0080e2]
0x1df4: mov       r2, #1 [0120a0e3]
0x1df8: str       r3, [sp] [00308de5]
0x1dfc: ldr       r3, [pc, #0x190] [90319fe5]
0x1e00: str       r3, [sp, #4] [04308de5]
0x1e04: ldr       r3, [pc, #0x18c] [8c319fe5]
0x1e08: bl        #0x364 [55f9ffeb]
0x1e0c: mov       r0, #0x81 [8100a0e3]
0x1e10: ldr       r1, [pc, #0x184] [84119fe5]
0x1e14: mov       r2, r4 [0420a0e1]
0x1e18: mov       r3, r4 [0430a0e1]
0x1e1c: str       r4, [sp] [00408de5]
0x1e20: str       r4, [sp, #4] [04408de5]
0x1e24: bl        #0x1e24 [feffffeb] ; reloc=backup_logrec/type28
0x1e28: b         #0x1f88 [560000ea]
0x1e2c: bl        #0x1e2c [feffffeb] ; reloc=arch_phys_to_cache/type28
0x1e30: mov       r6, r0 [0060a0e1]
0x1e34: mov       r0, r5 [0500a0e1]
0x1e38: bl        #0x1e38 [feffffeb] ; reloc=backupfile_get_filename/type28
0x1e3c: sub       r1, fp, #0x30 [30104be2]
0x1e40: mov       r2, r6 [0620a0e1]
0x1e44: bl        #0x1e44 [feffffeb] ; reloc=backupfile_load_file/type28
0x1e48: subs      r4, r0, #0 [004050e2]
0x1e4c: bne       #0x1e94 [1000001a]
0x1e50: ldr       r3, [pc, #0x138] [38319fe5]
0x1e54: mov       r1, r4 [0410a0e1]
0x1e58: add       r0, r0, #0x3e [3e0080e2]
0x1e5c: mov       r2, #1 [0120a0e3]
0x1e60: str       r3, [sp] [00308de5]
0x1e64: ldr       r3, [pc, #0x128] [28319fe5]
0x1e68: str       r3, [sp, #4] [04308de5]
0x1e6c: ldr       r3, [pc, #0x12c] [2c319fe5]
0x1e70: bl        #0x364 [3bf9ffeb]
0x1e74: mov       r0, #0x81 [8100a0e3]
0x1e78: ldr       r1, [pc, #0x11c] [1c119fe5]
0x1e7c: mov       r2, #1 [0120a0e3]
0x1e80: mov       r3, r4 [0430a0e1]
0x1e84: str       r4, [sp] [00408de5]
0x1e88: str       r4, [sp, #4] [04408de5]
0x1e8c: bl        #0x1e8c [feffffeb] ; reloc=backup_logrec/type28
0x1e90: b         #0x1f80 [3a0000ea]
0x1e94: mov       r0, r6 [0600a0e1]
0x1e98: lsl       r8, r7, #0x10 [0788a0e1]
0x1e9c: bl        #0x1e9c [feffffeb] ; reloc=Overwrite_Data_init/type28
0x1ea0: mov       r4, #0x1c [1c40a0e3]
0x1ea4: bl        #0x1ea4 [feffffeb] ; reloc=Overwrite_Data_GetSidTable/type28
0x1ea8: ldr       r3, [pc, #0xf4] [f4309fe5]
0x1eac: ubfx      r2, r8, #0x10, #8 [5828e7e7]
0x1eb0: mla       r4, r4, r2, r3 [943224e0]
0x1eb4: mov       sl, r0 [00a0a0e1]
0x1eb8: mov       r0, r4 [0400a0e1]
0x1ebc: bl        #0x1ebc [feffffeb] ; reloc=rt_down_read/type28
0x1ec0: mov       r3, #6 [0630a0e3]
0x1ec4: mla       r7, r3, r7, sl [93a727e0]
0x1ec8: b         #0x1f50 [200000ea]
0x1ecc: uxth      sl, r5 [75a0ffe6]
0x1ed0: orr       sl, sl, r8 [08a08ae1]
0x1ed4: mov       r0, sl [0a00a0e1]
0x1ed8: bl        #0x1ed8 [feffffeb] ; reloc=Overwrite_Data_SearchId/type28
0x1edc: mov       r3, r0 [0030a0e1]
0x1ee0: mov       r0, sl [0a00a0e1]
0x1ee4: str       r3, [fp, #-0x48] [48300be5]
0x1ee8: bl        #0x1ee8 [feffffeb] ; reloc=Data_SearchId/type28
0x1eec: ldr       r3, [fp, #-0x48] [48301be5]
0x1ef0: cmp       r0, #0 [000050e3]
0x1ef4: cmpne     r3, #0 [00005313]
0x1ef8: mov       sb, r0 [0090a0e1]
0x1efc: beq       #0x1f4c [1200000a]
0x1f00: mov       r0, r3 [0300a0e1]
0x1f04: bl        #0x1f04 [feffffeb] ; reloc=Overwrite_Data_GetSize/type28
0x1f08: mov       sl, r0 [00a0a0e1]
0x1f0c: mov       r0, sb [0900a0e1]
0x1f10: bl        #0x1f10 [feffffeb] ; reloc=Data_GetSize/type28
0x1f14: ldr       r3, [fp, #-0x48] [48301be5]
0x1f18: cmp       sl, r0 [00005ae1]
0x1f1c: bne       #0x1f4c [0a00001a]
0x1f20: mov       r0, r3 [0300a0e1]
0x1f24: bl        #0x1f24 [feffffeb] ; reloc=Overwrite_Data_GetDataPt/type28
0x1f28: mov       r3, r0 [0030a0e1]
0x1f2c: mov       r0, sb [0900a0e1]
0x1f30: str       r3, [fp, #-0x48] [48300be5]
0x1f34: bl        #0x1f34 [feffffeb] ; reloc=Data_GetDataPt/type28
0x1f38: ldr       r3, [fp, #-0x48] [48301be5]
0x1f3c: mov       r2, sl [0a20a0e1]
0x1f40: mov       r1, r0 [0010a0e1]
0x1f44: mov       r0, r3 [0300a0e1]
0x1f48: bl        #0x1f48 [feffffeb] ; reloc=memcpy/type28
0x1f4c: add       r5, r5, #1 [015085e2]
0x1f50: ldrb      r2, [r7, #1] [0120d7e5]
0x1f54: ldrb      r3, [r7] [0030d7e5]
0x1f58: orr       r3, r3, r2, lsl #8 [023483e1]
0x1f5c: cmp       r5, r3 [030055e1]
0x1f60: blt       #0x1ecc [d9ffffba]
0x1f64: mov       r0, r4 [0400a0e1]
0x1f68: bl        #0x1f68 [feffffeb] ; reloc=rt_up_read/type28
0x1f6c: ldr       r3, [pc, #0x34] [34309fe5]
0x1f70: mov       r0, #0x80 [8000a0e3]
0x1f74: mov       r1, r6 [0610a0e1]
0x1f78: ldr       r2, [r3] [002093e5]
0x1f7c: bl        #0x1f7c [feffffeb] ; reloc=backupfile_save_file/type28
0x1f80: sub       r0, fp, #0x40 [40004be2]
0x1f84: bl        #0x1f84 [feffffeb] ; reloc=backup_senser_free/type28
0x1f88: sub       sp, fp, #0x28 [28d04be2]
0x1f8c: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x1f90: andeq     r0, r0, ip, asr r2 [5c020000] ; reloc=(unnamed)/type2
0x1f94: andeq     r0, r0, r4, lsl #2 [04010000] ; reloc=(unnamed)/type2
0x1f98: strheq    r0, [r0], -lr [be030000] ; reloc=(unnamed)/type2
0x1f9c: ldrdeq    r0, r1, [r0], -r4 [d4030000] ; reloc=(unnamed)/type2
0x1fa0: andeq     r0, r0, sl, ror #7 [ea030000] ; reloc=(unnamed)/type2
0x1fa4: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
0x1fa8: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_size/type2
~~~

#### Backup_sync_all at 0x1fac (88 bytes, ARM)

Calls:
- 0x1fcc -> 0x1fcc (rt_down_read/type28).
- 0x1fd8 -> 0x1fd8 (backupfile_save/type28).
- 0x1ff0 -> 0x1ff0 (rt_up_read/type28).

Literal references:
- 0x1fbc -> 0x2000; word 00000000; backup_rwlock/type2.
- 0x1fe0 -> 0x2000; word 00000000; backup_rwlock/type2.

~~~asm
0x1fac: mov       ip, sp [0dc0a0e1]
0x1fb0: push      {r3, r4, fp, ip, lr, pc} [18d82de9]
0x1fb4: sub       fp, ip, #4 [04b04ce2]
0x1fb8: mov       r4, #0 [0040a0e3]
0x1fbc: ldr       r3, [pc, #0x3c] [3c309fe5]
0x1fc0: mov       r0, #0x1c [1c00a0e3]
0x1fc4: mla       r0, r0, r4, r3 [903420e0]
0x1fc8: add       r4, r4, #1 [014084e2]
0x1fcc: bl        #0x1fcc [feffffeb] ; reloc=rt_down_read/type28
0x1fd0: cmp       r4, #0x100 [010c54e3]
0x1fd4: bne       #0x1fbc [f8ffff1a]
0x1fd8: bl        #0x1fd8 [feffffeb] ; reloc=backupfile_save/type28
0x1fdc: mov       r4, #0 [0040a0e3]
0x1fe0: ldr       r3, [pc, #0x18] [18309fe5]
0x1fe4: mov       r0, #0x1c [1c00a0e3]
0x1fe8: mla       r0, r0, r4, r3 [903420e0]
0x1fec: add       r4, r4, #1 [014084e2]
0x1ff0: bl        #0x1ff0 [feffffeb] ; reloc=rt_up_read/type28
0x1ff4: cmp       r4, #0x100 [010c54e3]
0x1ff8: bne       #0x1fe0 [f8ffff1a]
0x1ffc: ldm       sp, {r3, r4, fp, sp, pc} [18a89de8]
0x2000: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_reset at 0x2004 (184 bytes, ARM)

Calls:
- 0x203c -> 0x203c (backup_logrec/type28).
- 0x2058 -> 0x2058 (rt_down_write/type28).
- 0x2060 -> 0x2060 (Data_SearchId/type28).
- 0x2074 -> 0xd38 (no relocation).
- 0x209c -> 0x209c (backup_logrec/type28).
- 0x20a4 -> 0x20a4 (rt_up_write/type28).

Literal references:
- 0x2030 -> 0x20b4; word 00000403; (unnamed)/type2.
- 0x2044 -> 0x20b8; word 00000000; backup_rwlock/type2.
- 0x2090 -> 0x20b4; word 00000403; (unnamed)/type2.

~~~asm
0x2004: mov       ip, sp [0dc0a0e1]
0x2008: push      {r4, r5, r6, fp, ip, lr, pc} [70d82de9]
0x200c: sub       fp, ip, #4 [04b04ce2]
0x2010: sub       sp, sp, #0xc [0cd04de2]
0x2014: cmp       r0, r1, lsr #16 [210850e1]
0x2018: mov       r3, r0 [0030a0e1]
0x201c: mov       r6, r1 [0160a0e1]
0x2020: beq       #0x2044 [0700000a]
0x2024: str       r1, [sp] [00108de5]
0x2028: mov       r2, #0 [0020a0e3]
0x202c: mov       r0, #0x81 [8100a0e3]
0x2030: ldr       r1, [pc, #0x7c] [7c109fe5]
0x2034: str       r2, [sp, #4] [04208de5]
0x2038: mvn       r4, #3 [0340e0e3]
0x203c: bl        #0x203c [feffffeb] ; reloc=backup_logrec/type28
0x2040: b         #0x20a8 [180000ea]
0x2044: ldr       r2, [pc, #0x6c] [6c209fe5]
0x2048: and       r3, r0, #0xff [ff3000e2]
0x204c: mov       r5, #0x1c [1c50a0e3]
0x2050: mla       r5, r5, r3, r2 [952325e0]
0x2054: mov       r0, r5 [0500a0e1]
0x2058: bl        #0x2058 [feffffeb] ; reloc=rt_down_write/type28
0x205c: mov       r0, r6 [0600a0e1]
0x2060: bl        #0x2060 [feffffeb] ; reloc=Data_SearchId/type28
0x2064: subs      r1, r0, #0 [001050e2]
0x2068: mvneq     r4, #0 [0040e003]
0x206c: beq       #0x20a0 [0b00000a]
0x2070: mov       r0, #1 [0100a0e3]
0x2074: bl        #0xd38 [2ffbffeb]
0x2078: subs      r4, r0, #0 [004050e2]
0x207c: bge       #0x20a0 [070000aa]
0x2080: mov       r3, #0 [0030a0e3]
0x2084: mov       r0, #0x81 [8100a0e3]
0x2088: str       r3, [sp, #4] [04308de5]
0x208c: mov       r2, #1 [0120a0e3]
0x2090: ldr       r1, [pc, #0x1c] [1c109fe5]
0x2094: mov       r3, r4 [0430a0e1]
0x2098: str       r6, [sp] [00608de5]
0x209c: bl        #0x209c [feffffeb] ; reloc=backup_logrec/type28
0x20a0: mov       r0, r5 [0500a0e1]
0x20a4: bl        #0x20a4 [feffffeb] ; reloc=rt_up_write/type28
0x20a8: mov       r0, r4 [0400a0e1]
0x20ac: sub       sp, fp, #0x18 [18d04be2]
0x20b0: ldm       sp, {r4, r5, r6, fp, sp, pc} [70a89de8]
0x20b4: andeq     r0, r0, r3, lsl #8 [03040000] ; reloc=(unnamed)/type2
0x20b8: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_reset_subsystem at 0x20bc (80 bytes, ARM)

Calls:
- 0x20e4 -> 0x20e4 (rt_down_write/type28).
- 0x20f0 -> 0xef8 (no relocation).
- 0x20fc -> 0x20fc (rt_up_write/type28).

Literal references:
- 0x20c8 -> 0x2108; word 00000000; backup_rwlock/type2.

~~~asm
0x20bc: mov       ip, sp [0dc0a0e1]
0x20c0: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x20c4: sub       fp, ip, #4 [04b04ce2]
0x20c8: ldr       r3, [pc, #0x38] [38309fe5]
0x20cc: uxtb      r2, r0 [7020efe6]
0x20d0: mov       r4, #0x1c [1c40a0e3]
0x20d4: mov       r5, r0 [0050a0e1]
0x20d8: mov       r6, r1 [0160a0e1]
0x20dc: mla       r4, r4, r2, r3 [943224e0]
0x20e0: mov       r0, r4 [0400a0e1]
0x20e4: bl        #0x20e4 [feffffeb] ; reloc=rt_down_write/type28
0x20e8: mov       r1, r6 [0610a0e1]
0x20ec: mov       r0, r5 [0500a0e1]
0x20f0: bl        #0xef8 [80fbffeb]
0x20f4: mov       r5, r0 [0050a0e1]
0x20f8: mov       r0, r4 [0400a0e1]
0x20fc: bl        #0x20fc [feffffeb] ; reloc=rt_up_write/type28
0x2100: mov       r0, r5 [0500a0e1]
0x2104: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x2108: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_reset_all at 0x210c (180 bytes, ARM)

Calls:
- 0x211c -> 0x211c (Data_GetHeader/type28).
- 0x2138 -> 0x2138 (rt_down_write/type28).
- 0x2154 -> 0xef8 (no relocation).
- 0x21a8 -> 0x21a8 (rt_up_write/type28).

Literal references:
- 0x2128 -> 0x21bc; word 00000000; backup_rwlock/type2.
- 0x2198 -> 0x21bc; word 00000000; backup_rwlock/type2.

~~~asm
0x210c: mov       ip, sp [0dc0a0e1]
0x2110: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x2114: sub       fp, ip, #4 [04b04ce2]
0x2118: mov       r6, r0 [0060a0e1]
0x211c: bl        #0x211c [feffffeb] ; reloc=Data_GetHeader/type28
0x2120: mov       r4, #0 [0040a0e3]
0x2124: mov       r5, r0 [0050a0e1]
0x2128: ldr       r3, [pc, #0x8c] [8c309fe5]
0x212c: mov       r0, #0x1c [1c00a0e3]
0x2130: mla       r0, r0, r4, r3 [903420e0]
0x2134: add       r4, r4, #1 [014084e2]
0x2138: bl        #0x2138 [feffffeb] ; reloc=rt_down_write/type28
0x213c: cmp       r4, #0x100 [010c54e3]
0x2140: bne       #0x2128 [f8ffff1a]
0x2144: mov       r4, #0 [0040a0e3]
0x2148: b         #0x2164 [050000ea]
0x214c: uxth      r0, r4 [7400ffe6]
0x2150: mov       r1, r6 [0610a0e1]
0x2154: bl        #0xef8 [67fbffeb]
0x2158: cmp       r0, #0 [000050e3]
0x215c: bne       #0x2190 [0b00001a]
0x2160: add       r4, r4, #1 [014084e2]
0x2164: ldrb      r2, [r5, #0x11] [1120d5e5]
0x2168: ldrb      r3, [r5, #0x10] [1030d5e5]
0x216c: orr       r3, r3, r2, lsl #8 [023483e1]
0x2170: ldrb      r2, [r5, #0x12] [1220d5e5]
0x2174: orr       r3, r3, r2, lsl #16 [023883e1]
0x2178: ldrb      r2, [r5, #0x13] [1320d5e5]
0x217c: orr       r3, r3, r2, lsl #24 [023c83e1]
0x2180: cmp       r4, r3 [030054e1]
0x2184: blo       #0x214c [f0ffff3a]
0x2188: mov       r5, #0 [0050a0e3]
0x218c: b         #0x2194 [000000ea]
0x2190: mvn       r5, #6 [0650e0e3]
0x2194: mov       r4, #0 [0040a0e3]
0x2198: ldr       r3, [pc, #0x1c] [1c309fe5]
0x219c: mov       r0, #0x1c [1c00a0e3]
0x21a0: mla       r0, r0, r4, r3 [903420e0]
0x21a4: add       r4, r4, #1 [014084e2]
0x21a8: bl        #0x21a8 [feffffeb] ; reloc=rt_up_write/type28
0x21ac: cmp       r4, #0x100 [010c54e3]
0x21b0: bne       #0x2198 [f8ffff1a]
0x21b4: mov       r0, r5 [0500a0e1]
0x21b8: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x21bc: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_check at 0x21c0 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x21c0: mov       ip, sp [0dc0a0e1]
0x21c4: push      {fp, ip, lr, pc} [00d82de9]
0x21c8: sub       fp, ip, #4 [04b04ce2]
0x21cc: mvn       r0, #0x7d [7d00e0e3]
0x21d0: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### Backup_protect at 0x21d4 (136 bytes, ARM)

Calls:
- 0x21e4 -> 0x49c (no relocation).
- 0x2218 -> 0x2218 (rt_down_write/type28).
- 0x222c -> 0x222c (backupfile_load/type28).
- 0x2244 -> 0x2244 (rt_up_write/type28).

Literal references:
- 0x2208 -> 0x2258; word 00000000; backup_rwlock/type2.
- 0x2234 -> 0x2258; word 00000000; backup_rwlock/type2.

~~~asm
0x21d4: mov       ip, sp [0dc0a0e1]
0x21d8: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x21dc: sub       fp, ip, #4 [04b04ce2]
0x21e0: mov       r4, r0 [0040a0e1]
0x21e4: bl        #0x49c [acf8ffeb]
0x21e8: rsbs      r3, r0, #1 [013070e2]
0x21ec: mov       r5, r0 [0050a0e1]
0x21f0: movlo     r3, #0 [0030a033]
0x21f4: cmp       r4, #3 [030054e3]
0x21f8: moveq     r3, #0 [0030a003]
0x21fc: cmp       r3, #0 [000053e3]
0x2200: beq       #0x2250 [1200000a]
0x2204: mov       r4, #0 [0040a0e3]
0x2208: ldr       r3, [pc, #0x48] [48309fe5]
0x220c: mov       r0, #0x1c [1c00a0e3]
0x2210: mla       r0, r0, r4, r3 [903420e0]
0x2214: add       r4, r4, #1 [014084e2]
0x2218: bl        #0x2218 [feffffeb] ; reloc=rt_down_write/type28
0x221c: cmp       r4, #0x100 [010c54e3]
0x2220: bne       #0x2208 [f8ffff1a]
0x2224: mov       r0, #1 [0100a0e3]
0x2228: mov       r4, #0 [0040a0e3]
0x222c: bl        #0x222c [feffffeb] ; reloc=backupfile_load/type28
0x2230: mov       r5, r0 [0050a0e1]
0x2234: ldr       r3, [pc, #0x1c] [1c309fe5]
0x2238: mov       r0, #0x1c [1c00a0e3]
0x223c: mla       r0, r0, r4, r3 [903420e0]
0x2240: add       r4, r4, #1 [014084e2]
0x2244: bl        #0x2244 [feffffeb] ; reloc=rt_up_write/type28
0x2248: cmp       r4, #0x100 [010c54e3]
0x224c: bne       #0x2234 [f8ffff1a]
0x2250: mov       r0, r5 [0500a0e1]
0x2254: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x2258: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_preserve at 0x225c (440 bytes, ARM)

Calls:
- 0x2274 -> 0x2274 (backupfile_create_preserve_fileneme/type28).
- 0x22a0 -> 0x364 (no relocation).
- 0x22d0 -> 0x22d0 (backup_senser_malloc/type28).
- 0x22fc -> 0x364 (no relocation).
- 0x2318 -> 0x2318 (backup_logrec/type28).
- 0x2324 -> 0x2324 (arch_phys_to_cache/type28).
- 0x2330 -> 0x2330 (backupfile_get_filename/type28).
- 0x2338 -> 0x2338 (backupfile_writeCmp_check/type28).
- 0x2348 -> 0x2348 (backupfile_get_filename/type28).
- 0x2350 -> 0x2350 (backupfile_writeCmp_check/type28).
- 0x2360 -> 0x2360 (backupfile_get_filename/type28).
- 0x2374 -> 0x2374 (backupfile_load_file/type28).
- 0x23a0 -> 0x364 (no relocation).
- 0x23bc -> 0x23bc (backup_logrec/type28).
- 0x23c4 -> 0x23c4 (backup_senser_free/type28).
- 0x23dc -> 0x23dc (backupfile_save_file/type28).
- 0x23e8 -> 0x23e8 (backup_senser_free/type28).

Literal references:
- 0x2280 -> 0x23f8; word 0000025c; (unnamed)/type2.
- 0x2294 -> 0x23fc; word 0000011a; (unnamed)/type2.
- 0x229c -> 0x2400; word 00000410; (unnamed)/type2.
- 0x22b0 -> 0x2404; word 0000042f; (unnamed)/type2.
- 0x22dc -> 0x23f8; word 0000025c; (unnamed)/type2.
- 0x22f0 -> 0x23fc; word 0000011a; (unnamed)/type2.
- 0x22f8 -> 0x2408; word 000003be; (unnamed)/type2.
- 0x2300 -> 0x2404; word 0000042f; (unnamed)/type2.
- 0x2380 -> 0x23f8; word 0000025c; (unnamed)/type2.
- 0x2394 -> 0x23fc; word 0000011a; (unnamed)/type2.
- 0x239c -> 0x240c; word 000003ea; (unnamed)/type2.
- 0x23a8 -> 0x2404; word 0000042f; (unnamed)/type2.
- 0x23cc -> 0x2410; word 00000000; Backup_bin_size/type2.

~~~asm
0x225c: mov       ip, sp [0dc0a0e1]
0x2260: push      {r4, r5, r6, fp, ip, lr, pc} [70d82de9]
0x2264: sub       fp, ip, #4 [04b04ce2]
0x2268: sub       sp, sp, #0x24 [24d04de2]
0x226c: mov       r4, #0 [0040a0e3]
0x2270: str       r4, [fp, #-0x20] [20400be5]
0x2274: bl        #0x2274 [feffffeb] ; reloc=backupfile_create_preserve_fileneme/type28
0x2278: cmp       r0, r4 [040050e1]
0x227c: bge       #0x22c0 [0f0000aa]
0x2280: ldr       r3, [pc, #0x170] [70319fe5]
0x2284: mov       r0, #0x3e [3e00a0e3]
0x2288: mov       r1, r4 [0410a0e1]
0x228c: mov       r2, #1 [0120a0e3]
0x2290: str       r3, [sp] [00308de5]
0x2294: ldr       r3, [pc, #0x160] [60319fe5]
0x2298: str       r3, [sp, #4] [04308de5]
0x229c: ldr       r3, [pc, #0x15c] [5c319fe5]
0x22a0: bl        #0x364 [2ff8ffeb]
0x22a4: str       r4, [sp] [00408de5]
0x22a8: str       r4, [sp, #4] [04408de5]
0x22ac: mov       r0, #0x81 [8100a0e3]
0x22b0: ldr       r1, [pc, #0x14c] [4c119fe5]
0x22b4: mov       r2, r4 [0420a0e1]
0x22b8: mov       r3, r4 [0430a0e1]
0x22bc: b         #0x2318 [150000ea]
0x22c0: sub       r0, fp, #0x30 [30004be2]
0x22c4: mov       r1, #0x100000 [0116a0e3]
0x22c8: str       r4, [fp, #-0x30] [30400be5]
0x22cc: str       r4, [fp, #-0x24] [24400be5]
0x22d0: bl        #0x22d0 [feffffeb] ; reloc=backup_senser_malloc/type28
0x22d4: subs      r5, r0, #0 [005050e2]
0x22d8: bne       #0x2324 [1100001a]
0x22dc: ldr       r3, [pc, #0x114] [14319fe5]
0x22e0: add       r0, r0, #0x3e [3e0080e2]
0x22e4: mov       r1, r5 [0510a0e1]
0x22e8: mov       r2, #1 [0120a0e3]
0x22ec: str       r3, [sp] [00308de5]
0x22f0: ldr       r3, [pc, #0x104] [04319fe5]
0x22f4: str       r3, [sp, #4] [04308de5]
0x22f8: ldr       r3, [pc, #0x108] [08319fe5]
0x22fc: bl        #0x364 [18f8ffeb]
0x2300: ldr       r1, [pc, #0xfc] [fc109fe5]
0x2304: mov       r0, #0x81 [8100a0e3]
0x2308: mov       r2, #1 [0120a0e3]
0x230c: mov       r3, r5 [0530a0e1]
0x2310: str       r5, [sp] [00508de5]
0x2314: str       r5, [sp, #4] [04508de5]
0x2318: bl        #0x2318 [feffffeb] ; reloc=backup_logrec/type28
0x231c: mvn       r4, #0x7e [7e40e0e3]
0x2320: b         #0x23ec [310000ea]
0x2324: bl        #0x2324 [feffffeb] ; reloc=arch_phys_to_cache/type28
0x2328: mov       r5, r0 [0050a0e1]
0x232c: mov       r0, r4 [0400a0e1]
0x2330: bl        #0x2330 [feffffeb] ; reloc=backupfile_get_filename/type28
0x2334: mov       r6, r0 [0060a0e1]
0x2338: bl        #0x2338 [feffffeb] ; reloc=backupfile_writeCmp_check/type28
0x233c: cmp       r0, #0 [000050e3]
0x2340: beq       #0x2368 [0800000a]
0x2344: mov       r0, #3 [0300a0e3]
0x2348: bl        #0x2348 [feffffeb] ; reloc=backupfile_get_filename/type28
0x234c: mov       r6, r0 [0060a0e1]
0x2350: bl        #0x2350 [feffffeb] ; reloc=backupfile_writeCmp_check/type28
0x2354: cmp       r0, #0 [000050e3]
0x2358: beq       #0x2368 [0200000a]
0x235c: mov       r0, r4 [0400a0e1]
0x2360: bl        #0x2360 [feffffeb] ; reloc=backupfile_get_filename/type28
0x2364: mov       r6, r0 [0060a0e1]
0x2368: mov       r0, r6 [0600a0e1]
0x236c: sub       r1, fp, #0x20 [20104be2]
0x2370: mov       r2, r5 [0520a0e1]
0x2374: bl        #0x2374 [feffffeb] ; reloc=backupfile_load_file/type28
0x2378: subs      r4, r0, #0 [004050e2]
0x237c: bne       #0x23cc [1200001a]
0x2380: ldr       r3, [pc, #0x70] [70309fe5]
0x2384: mov       r1, r4 [0410a0e1]
0x2388: add       r0, r0, #0x3e [3e0080e2]
0x238c: mov       r2, #1 [0120a0e3]
0x2390: str       r3, [sp] [00308de5]
0x2394: ldr       r3, [pc, #0x60] [60309fe5]
0x2398: str       r3, [sp, #4] [04308de5]
0x239c: ldr       r3, [pc, #0x68] [68309fe5]
0x23a0: bl        #0x364 [eff7ffeb]
0x23a4: mov       r0, #0x81 [8100a0e3]
0x23a8: ldr       r1, [pc, #0x54] [54109fe5]
0x23ac: mov       r2, #2 [0220a0e3]
0x23b0: mov       r3, r4 [0430a0e1]
0x23b4: str       r4, [sp] [00408de5]
0x23b8: str       r4, [sp, #4] [04408de5]
0x23bc: bl        #0x23bc [feffffeb] ; reloc=backup_logrec/type28
0x23c0: sub       r0, fp, #0x30 [30004be2]
0x23c4: bl        #0x23c4 [feffffeb] ; reloc=backup_senser_free/type28
0x23c8: b         #0x231c [d3ffffea]
0x23cc: ldr       r3, [pc, #0x3c] [3c309fe5]
0x23d0: mov       r0, #1 [0100a0e3]
0x23d4: mov       r1, r5 [0510a0e1]
0x23d8: ldr       r2, [r3] [002093e5]
0x23dc: bl        #0x23dc [feffffeb] ; reloc=backupfile_save_file/type28
0x23e0: mov       r4, r0 [0040a0e1]
0x23e4: sub       r0, fp, #0x30 [30004be2]
0x23e8: bl        #0x23e8 [feffffeb] ; reloc=backup_senser_free/type28
0x23ec: mov       r0, r4 [0400a0e1]
0x23f0: sub       sp, fp, #0x18 [18d04be2]
0x23f4: ldm       sp, {r4, r5, r6, fp, sp, pc} [70a89de8]
0x23f8: andeq     r0, r0, ip, asr r2 [5c020000] ; reloc=(unnamed)/type2
0x23fc: andeq     r0, r0, sl, lsl r1 [1a010000] ; reloc=(unnamed)/type2
0x2400: andeq     r0, r0, r0, lsl r4 [10040000] ; reloc=(unnamed)/type2
0x2404: andeq     r0, r0, pc, lsr #8 [2f040000] ; reloc=(unnamed)/type2
0x2408: strheq    r0, [r0], -lr [be030000] ; reloc=(unnamed)/type2
0x240c: andeq     r0, r0, sl, ror #7 [ea030000] ; reloc=(unnamed)/type2
0x2410: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_size/type2
~~~

#### Backup_restore at 0x2414 (304 bytes, ARM)

Calls:
- 0x243c -> 0x243c (backup_senser_malloc/type28).
- 0x2468 -> 0x364 (no relocation).
- 0x2484 -> 0x2484 (backup_logrec/type28).
- 0x248c -> 0x248c (arch_phys_to_cache/type28).
- 0x2498 -> 0x2498 (backupfile_get_filename/type28).
- 0x24a4 -> 0x24a4 (backupfile_load_file/type28).
- 0x24d0 -> 0x364 (no relocation).
- 0x24ec -> 0x24ec (backup_logrec/type28).
- 0x24f4 -> 0x24f4 (backup_senser_free/type28).
- 0x2510 -> 0x2510 (backupfile_save_file/type28).
- 0x251c -> 0x251c (backup_senser_free/type28).

Literal references:
- 0x2448 -> 0x252c; word 0000025c; (unnamed)/type2.
- 0x245c -> 0x2530; word 0000012a; (unnamed)/type2.
- 0x2464 -> 0x2534; word 000003be; (unnamed)/type2.
- 0x2470 -> 0x2538; word 0000043f; (unnamed)/type2.
- 0x24b0 -> 0x252c; word 0000025c; (unnamed)/type2.
- 0x24c4 -> 0x2530; word 0000012a; (unnamed)/type2.
- 0x24cc -> 0x253c; word 000003ea; (unnamed)/type2.
- 0x24d8 -> 0x2538; word 0000043f; (unnamed)/type2.
- 0x2500 -> 0x2540; word 00000000; Backup_bin_size/type2.

~~~asm
0x2414: mov       ip, sp [0dc0a0e1]
0x2418: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x241c: sub       fp, ip, #4 [04b04ce2]
0x2420: sub       sp, sp, #0x20 [20d04de2]
0x2424: mov       r1, #0x100000 [0116a0e3]
0x2428: sub       r0, fp, #0x28 [28004be2]
0x242c: mov       r3, #0 [0030a0e3]
0x2430: str       r3, [fp, #-0x18] [18300be5]
0x2434: str       r3, [fp, #-0x28] [28300be5]
0x2438: str       r3, [fp, #-0x1c] [1c300be5]
0x243c: bl        #0x243c [feffffeb] ; reloc=backup_senser_malloc/type28
0x2440: subs      r4, r0, #0 [004050e2]
0x2444: bne       #0x248c [1000001a]
0x2448: ldr       r3, [pc, #0xdc] [dc309fe5]
0x244c: mov       r1, r4 [0410a0e1]
0x2450: add       r0, r0, #0x3e [3e0080e2]
0x2454: mov       r2, #1 [0120a0e3]
0x2458: str       r3, [sp] [00308de5]
0x245c: ldr       r3, [pc, #0xcc] [cc309fe5]
0x2460: str       r3, [sp, #4] [04308de5]
0x2464: ldr       r3, [pc, #0xc8] [c8309fe5]
0x2468: bl        #0x364 [bdf7ffeb]
0x246c: mov       r0, #0x81 [8100a0e3]
0x2470: ldr       r1, [pc, #0xc0] [c0109fe5]
0x2474: mov       r2, r4 [0420a0e1]
0x2478: mov       r3, r4 [0430a0e1]
0x247c: str       r4, [sp] [00408de5]
0x2480: str       r4, [sp, #4] [04408de5]
0x2484: bl        #0x2484 [feffffeb] ; reloc=backup_logrec/type28
0x2488: b         #0x24f8 [1a0000ea]
0x248c: bl        #0x248c [feffffeb] ; reloc=arch_phys_to_cache/type28
0x2490: mov       r5, r0 [0050a0e1]
0x2494: mov       r0, #1 [0100a0e3]
0x2498: bl        #0x2498 [feffffeb] ; reloc=backupfile_get_filename/type28
0x249c: sub       r1, fp, #0x18 [18104be2]
0x24a0: mov       r2, r5 [0520a0e1]
0x24a4: bl        #0x24a4 [feffffeb] ; reloc=backupfile_load_file/type28
0x24a8: subs      r4, r0, #0 [004050e2]
0x24ac: bne       #0x2500 [1300001a]
0x24b0: ldr       r3, [pc, #0x74] [74309fe5]
0x24b4: add       r0, r0, #0x3e [3e0080e2]
0x24b8: mov       r1, r4 [0410a0e1]
0x24bc: mov       r2, #1 [0120a0e3]
0x24c0: str       r3, [sp] [00308de5]
0x24c4: ldr       r3, [pc, #0x64] [64309fe5]
0x24c8: str       r3, [sp, #4] [04308de5]
0x24cc: ldr       r3, [pc, #0x68] [68309fe5]
0x24d0: bl        #0x364 [a3f7ffeb]
0x24d4: mov       r0, #0x81 [8100a0e3]
0x24d8: ldr       r1, [pc, #0x58] [58109fe5]
0x24dc: mov       r2, #1 [0120a0e3]
0x24e0: mov       r3, r4 [0430a0e1]
0x24e4: str       r4, [sp] [00408de5]
0x24e8: str       r4, [sp, #4] [04408de5]
0x24ec: bl        #0x24ec [feffffeb] ; reloc=backup_logrec/type28
0x24f0: sub       r0, fp, #0x28 [28004be2]
0x24f4: bl        #0x24f4 [feffffeb] ; reloc=backup_senser_free/type28
0x24f8: mvn       r4, #0x7e [7e40e0e3]
0x24fc: b         #0x2520 [070000ea]
0x2500: ldr       r3, [pc, #0x38] [38309fe5]
0x2504: mov       r0, #3 [0300a0e3]
0x2508: mov       r1, r5 [0510a0e1]
0x250c: ldr       r2, [r3] [002093e5]
0x2510: bl        #0x2510 [feffffeb] ; reloc=backupfile_save_file/type28
0x2514: mov       r4, r0 [0040a0e1]
0x2518: sub       r0, fp, #0x28 [28004be2]
0x251c: bl        #0x251c [feffffeb] ; reloc=backup_senser_free/type28
0x2520: mov       r0, r4 [0400a0e1]
0x2524: sub       sp, fp, #0x14 [14d04be2]
0x2528: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x252c: andeq     r0, r0, ip, asr r2 [5c020000] ; reloc=(unnamed)/type2
0x2530: andeq     r0, r0, sl, lsr #2 [2a010000] ; reloc=(unnamed)/type2
0x2534: strheq    r0, [r0], -lr [be030000] ; reloc=(unnamed)/type2
0x2538: andeq     r0, r0, pc, lsr r4 [3f040000] ; reloc=(unnamed)/type2
0x253c: andeq     r0, r0, sl, ror #7 [ea030000] ; reloc=(unnamed)/type2
0x2540: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_size/type2
~~~

#### Backup_rewrite at 0x2544 (400 bytes, ARM)

Calls:
- 0x2570 -> 0x2570 (backup_senser_malloc/type28).
- 0x259c -> 0x364 (no relocation).
- 0x25b8 -> 0x25b8 (backup_logrec/type28).
- 0x25c0 -> 0x25c0 (arch_phys_to_cache/type28).
- 0x25cc -> 0x25cc (backupfile_get_filename/type28).
- 0x25d8 -> 0x25d8 (backupfile_load_file/type28).
- 0x2604 -> 0x364 (no relocation).
- 0x2620 -> 0x2620 (backup_logrec/type28).
- 0x2628 -> 0x2628 (backup_senser_free/type28).
- 0x263c -> 0x263c (Data_CalChecksum/type28).
- 0x2674 -> 0x364 (no relocation).
- 0x2690 -> 0x2690 (backup_logrec/type28).
- 0x26a0 -> 0x49c (no relocation).
- 0x26ac -> 0x26ac (backup_senser_free/type28).

Literal references:
- 0x257c -> 0x26bc; word 0000025c; (unnamed)/type2.
- 0x2590 -> 0x26c0; word 00000139; (unnamed)/type2.
- 0x2598 -> 0x26c4; word 000003be; (unnamed)/type2.
- 0x25a4 -> 0x26c8; word 0000044e; (unnamed)/type2.
- 0x25e4 -> 0x26bc; word 0000025c; (unnamed)/type2.
- 0x25f8 -> 0x26c0; word 00000139; (unnamed)/type2.
- 0x2600 -> 0x26cc; word 000003ea; (unnamed)/type2.
- 0x260c -> 0x26c8; word 0000044e; (unnamed)/type2.
- 0x2650 -> 0x26bc; word 0000025c; (unnamed)/type2.
- 0x2660 -> 0x26d0; word 0000045d; (unnamed)/type2.
- 0x2668 -> 0x26c0; word 00000139; (unnamed)/type2.
- 0x2684 -> 0x26c8; word 0000044e; (unnamed)/type2.

~~~asm
0x2544: mov       ip, sp [0dc0a0e1]
0x2548: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x254c: sub       fp, ip, #4 [04b04ce2]
0x2550: sub       sp, sp, #0x28 [28d04de2]
0x2554: mov       r1, #0x100000 [0116a0e3]
0x2558: mov       r7, r0 [0070a0e1]
0x255c: sub       r0, fp, #0x30 [30004be2]
0x2560: mov       r4, #0 [0040a0e3]
0x2564: str       r4, [fp, #-0x20] [20400be5]
0x2568: str       r4, [fp, #-0x30] [30400be5]
0x256c: str       r4, [fp, #-0x24] [24400be5]
0x2570: bl        #0x2570 [feffffeb] ; reloc=backup_senser_malloc/type28
0x2574: subs      r5, r0, #0 [005050e2]
0x2578: bne       #0x25c0 [1000001a]
0x257c: ldr       r3, [pc, #0x138] [38319fe5]
0x2580: mov       r1, r5 [0510a0e1]
0x2584: add       r0, r0, #0x3e [3e0080e2]
0x2588: mov       r2, #1 [0120a0e3]
0x258c: str       r3, [sp] [00308de5]
0x2590: ldr       r3, [pc, #0x128] [28319fe5]
0x2594: str       r3, [sp, #4] [04308de5]
0x2598: ldr       r3, [pc, #0x124] [24319fe5]
0x259c: bl        #0x364 [70f7ffeb]
0x25a0: mov       r0, #0x81 [8100a0e3]
0x25a4: ldr       r1, [pc, #0x11c] [1c119fe5]
0x25a8: mov       r2, r5 [0520a0e1]
0x25ac: mov       r3, r5 [0530a0e1]
0x25b0: str       r5, [sp] [00508de5]
0x25b4: str       r5, [sp, #4] [04508de5]
0x25b8: bl        #0x25b8 [feffffeb] ; reloc=backup_logrec/type28
0x25bc: b         #0x262c [1a0000ea]
0x25c0: bl        #0x25c0 [feffffeb] ; reloc=arch_phys_to_cache/type28
0x25c4: mov       r5, r0 [0050a0e1]
0x25c8: mov       r0, #2 [0200a0e3]
0x25cc: bl        #0x25cc [feffffeb] ; reloc=backupfile_get_filename/type28
0x25d0: sub       r1, fp, #0x20 [20104be2]
0x25d4: mov       r2, r5 [0520a0e1]
0x25d8: bl        #0x25d8 [feffffeb] ; reloc=backupfile_load_file/type28
0x25dc: subs      r6, r0, #0 [006050e2]
0x25e0: bne       #0x2634 [1300001a]
0x25e4: ldr       r3, [pc, #0xd0] [d0309fe5]
0x25e8: add       r0, r0, #0x3e [3e0080e2]
0x25ec: mov       r1, r6 [0610a0e1]
0x25f0: mov       r2, #1 [0120a0e3]
0x25f4: str       r3, [sp] [00308de5]
0x25f8: ldr       r3, [pc, #0xc0] [c0309fe5]
0x25fc: str       r3, [sp, #4] [04308de5]
0x2600: ldr       r3, [pc, #0xc4] [c4309fe5]
0x2604: bl        #0x364 [56f7ffeb]
0x2608: mov       r0, #0x81 [8100a0e3]
0x260c: ldr       r1, [pc, #0xb4] [b4109fe5]
0x2610: mov       r2, #1 [0120a0e3]
0x2614: mov       r3, r6 [0630a0e1]
0x2618: str       r6, [sp] [00608de5]
0x261c: str       r6, [sp, #4] [04608de5]
0x2620: bl        #0x2620 [feffffeb] ; reloc=backup_logrec/type28
0x2624: sub       r0, fp, #0x30 [30004be2]
0x2628: bl        #0x2628 [feffffeb] ; reloc=backup_senser_free/type28
0x262c: mvn       r4, #0x7e [7e40e0e3]
0x2630: b         #0x26b0 [1e0000ea]
0x2634: mov       r0, r5 [0500a0e1]
0x2638: ldr       r1, [fp, #-0x20] [20101be5]
0x263c: bl        #0x263c [feffffeb] ; reloc=Data_CalChecksum/type28
0x2640: ldr       r3, [r5, #0x20] [203095e5]
0x2644: cmp       r0, r3 [030050e1]
0x2648: mov       r6, r0 [0060a0e1]
0x264c: beq       #0x2694 [1000000a]
0x2650: ldr       r2, [pc, #0x64] [64209fe5]
0x2654: mov       r0, #0x3e [3e00a0e3]
0x2658: str       r3, [sp, #0xc] [0c308de5]
0x265c: mov       r1, r4 [0410a0e1]
0x2660: ldr       r3, [pc, #0x68] [68309fe5]
0x2664: str       r2, [sp] [00208de5]
0x2668: ldr       r2, [pc, #0x50] [50209fe5]
0x266c: stmib     sp, {r2, r6} [44008de9]
0x2670: mov       r2, #2 [0220a0e3]
0x2674: bl        #0x364 [3af7ffeb]
0x2678: str       r4, [sp] [00408de5]
0x267c: str       r4, [sp, #4] [04408de5]
0x2680: mov       r0, #0x82 [8200a0e3]
0x2684: ldr       r1, [pc, #0x3c] [3c109fe5]
0x2688: mov       r2, r6 [0620a0e1]
0x268c: ldr       r3, [r5, #0x20] [203095e5]
0x2690: bl        #0x2690 [feffffeb] ; reloc=backup_logrec/type28
0x2694: mov       r0, r7 [0700a0e1]
0x2698: mov       r1, r5 [0510a0e1]
0x269c: ldr       r2, [fp, #-0x20] [20201be5]
0x26a0: bl        #0x49c [7df7ffeb]
0x26a4: mov       r4, r0 [0040a0e1]
0x26a8: sub       r0, fp, #0x30 [30004be2]
0x26ac: bl        #0x26ac [feffffeb] ; reloc=backup_senser_free/type28
0x26b0: mov       r0, r4 [0400a0e1]
0x26b4: sub       sp, fp, #0x1c [1cd04be2]
0x26b8: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x26bc: andeq     r0, r0, ip, asr r2 [5c020000] ; reloc=(unnamed)/type2
0x26c0: andeq     r0, r0, sb, lsr r1 [39010000] ; reloc=(unnamed)/type2
0x26c4: strheq    r0, [r0], -lr [be030000] ; reloc=(unnamed)/type2
0x26c8: andeq     r0, r0, lr, asr #8 [4e040000] ; reloc=(unnamed)/type2
0x26cc: andeq     r0, r0, sl, ror #7 [ea030000] ; reloc=(unnamed)/type2
0x26d0: andeq     r0, r0, sp, asr r4 [5d040000] ; reloc=(unnamed)/type2
~~~

#### backup_async_helper at 0x27e4 (516 bytes, ARM)

Calls:
- 0x28b4 -> 0x28b4 (osal_unreg_msg_queue_cb/type28).
- 0x28e0 -> 0x26d4 (no relocation).
- 0x28fc -> 0x28fc (backup_logrec/type28).
- 0x2908 -> 0x2908 (osal_free_msg/type28).
- 0x2934 -> 0x26d4 (no relocation).
- 0x2954 -> 0x2954 (backup_logrec/type28).
- 0x2964 -> 0x2964 (osal_dynamic_id/type28).
- 0x2990 -> 0x26d4 (no relocation).
- 0x29b0 -> 0x29b0 (backup_logrec/type28).

Literal references:
- 0x28c0 -> 0x29d0; word 000004a8; (unnamed)/type2.
- 0x28d4 -> 0x29d4; word 00000148; (unnamed)/type2.
- 0x28dc -> 0x29d8; word 0000047c; (unnamed)/type2.
- 0x28ec -> 0x29dc; word 000004ad; (unnamed)/type2.
- 0x2914 -> 0x29d0; word 000004a8; (unnamed)/type2.
- 0x2928 -> 0x29d4; word 00000148; (unnamed)/type2.
- 0x2930 -> 0x29e0; word 000004c1; (unnamed)/type2.
- 0x294c -> 0x29dc; word 000004ad; (unnamed)/type2.
- 0x2970 -> 0x29d0; word 000004a8; (unnamed)/type2.
- 0x2984 -> 0x29d4; word 00000148; (unnamed)/type2.
- 0x298c -> 0x29e4; word 000004e3; (unnamed)/type2.
- 0x29a8 -> 0x29dc; word 000004ad; (unnamed)/type2.

~~~asm
0x27e4: mov       ip, sp [0dc0a0e1]
0x27e8: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x27ec: sub       fp, ip, #4 [04b04ce2]
0x27f0: sub       sp, sp, #0x10 [10d04de2]
0x27f4: ldrb      r5, [r0, #0x11] [1150d0e5]
0x27f8: mov       r4, r0 [0040a0e1]
0x27fc: ldrb      r3, [r0, #0x10] [1030d0e5]
0x2800: ldrb      r2, [r0, #9] [0920d0e5]
0x2804: orr       r5, r3, r5, lsl #8 [055483e1]
0x2808: ldrb      r3, [r0, #0x12] [1230d0e5]
0x280c: ldrb      r8, [r0, #5] [0580d0e5]
0x2810: orr       r5, r5, r3, lsl #16 [035885e1]
0x2814: ldrb      r3, [r0, #0x13] [1330d0e5]
0x2818: orr       r5, r5, r3, lsl #24 [035c85e1]
0x281c: ldrb      r3, [r0, #8] [0830d0e5]
0x2820: orr       r3, r3, r2, lsl #8 [023483e1]
0x2824: ldrb      r2, [r0, #0xa] [0a20d0e5]
0x2828: orr       r3, r3, r2, lsl #16 [023883e1]
0x282c: ldrb      r2, [r0, #0xb] [0b20d0e5]
0x2830: orr       r3, r3, r2, lsl #24 [023c83e1]
0x2834: add       r2, r3, #5 [052083e2]
0x2838: add       r3, r3, #4 [043083e2]
0x283c: ldrb      r1, [r0, r2, lsl #2] [0211d0e7]
0x2840: add       r2, r0, r2, lsl #2 [022180e0]
0x2844: ldrb      sl, [r2, #1] [01a0d2e5]
0x2848: orr       sl, r1, sl, lsl #8 [0aa481e1]
0x284c: ldrb      r1, [r2, #2] [0210d2e5]
0x2850: ldrb      r2, [r2, #3] [0320d2e5]
0x2854: orr       sl, sl, r1, lsl #16 [01a88ae1]
0x2858: ldrb      r1, [r0, #0x17] [1710d0e5]
0x285c: orr       sl, sl, r2, lsl #24 [02ac8ae1]
0x2860: ldrb      r2, [r0, r3, lsl #2] [0321d0e7]
0x2864: add       r3, r0, r3, lsl #2 [033180e0]
0x2868: ldrb      r7, [r3, #1] [0170d3e5]
0x286c: orr       r7, r2, r7, lsl #8 [077482e1]
0x2870: ldrb      r2, [r3, #2] [0220d3e5]
0x2874: ldrb      r3, [r3, #3] [0330d3e5]
0x2878: orr       r7, r7, r2, lsl #16 [027887e1]
0x287c: ldrb      r2, [r0, #0x15] [1520d0e5]
0x2880: orr       r7, r7, r3, lsl #24 [037c87e1]
0x2884: ldrb      r3, [r0, #4] [0430d0e5]
0x2888: orr       r8, r3, r8, lsl #8 [088483e1]
0x288c: ldrb      r3, [r0, #6] [0630d0e5]
0x2890: orr       r8, r8, r3, lsl #16 [038888e1]
0x2894: ldrb      r3, [r0, #7] [0730d0e5]
0x2898: orr       r8, r8, r3, lsl #24 [038c88e1]
0x289c: ldrb      r3, [r0, #0x14] [1430d0e5]
0x28a0: orr       r3, r3, r2, lsl #8 [023483e1]
0x28a4: ldrb      r2, [r0, #0x16] [1620d0e5]
0x28a8: mov       r0, r5 [0500a0e1]
0x28ac: orr       r3, r3, r2, lsl #16 [023883e1]
0x28b0: orr       r1, r3, r1, lsl #24 [011c83e1]
0x28b4: bl        #0x28b4 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x28b8: subs      r6, r0, #0 [006050e2]
0x28bc: beq       #0x2900 [0f00000a]
0x28c0: ldr       r3, [pc, #0x108] [08319fe5]
0x28c4: mov       r0, #0x3e [3e00a0e3]
0x28c8: mov       r1, #0 [0010a0e3]
0x28cc: mov       r2, #1 [0120a0e3]
0x28d0: str       r3, [sp] [00308de5]
0x28d4: ldr       r3, [pc, #0xf8] [f8309fe5]
0x28d8: stmib     sp, {r3, r6} [48008de9]
0x28dc: ldr       r3, [pc, #0xf4] [f4309fe5]
0x28e0: bl        #0x26d4 [7bffffeb]
0x28e4: mov       r2, #0 [0020a0e3]
0x28e8: mov       r0, #0x81 [8100a0e3]
0x28ec: ldr       r1, [pc, #0xe8] [e8109fe5]
0x28f0: mov       r3, r6 [0630a0e1]
0x28f4: str       r2, [sp] [00208de5]
0x28f8: str       r2, [sp, #4] [04208de5]
0x28fc: bl        #0x28fc [feffffeb] ; reloc=backup_logrec/type28
0x2900: mov       r1, r4 [0410a0e1]
0x2904: mov       r0, r5 [0500a0e1]
0x2908: bl        #0x2908 [feffffeb] ; reloc=osal_free_msg/type28
0x290c: subs      r4, r0, #0 [004050e2]
0x2910: beq       #0x2958 [1000000a]
0x2914: ldr       r3, [pc, #0xb4] [b4309fe5]
0x2918: mov       r0, #0x3e [3e00a0e3]
0x291c: mov       r1, #0 [0010a0e3]
0x2920: mov       r2, #1 [0120a0e3]
0x2924: str       r3, [sp] [00308de5]
0x2928: ldr       r3, [pc, #0xa4] [a4309fe5]
0x292c: stmib     sp, {r3, r4} [18008de9]
0x2930: ldr       r3, [pc, #0xa8] [a8309fe5]
0x2934: bl        #0x26d4 [66ffffeb]
0x2938: mov       r3, #0 [0030a0e3]
0x293c: mov       r0, #0x81 [8100a0e3]
0x2940: str       r3, [sp] [00308de5]
0x2944: str       r3, [sp, #4] [04308de5]
0x2948: mov       r2, #1 [0120a0e3]
0x294c: ldr       r1, [pc, #0x88] [88109fe5]
0x2950: mov       r3, r4 [0430a0e1]
0x2954: bl        #0x2954 [feffffeb] ; reloc=backup_logrec/type28
0x2958: mov       r0, #0x4a [4a00a0e3]
0x295c: mov       r1, #0 [0010a0e3]
0x2960: mov       r2, r5 [0520a0e1]
0x2964: bl        #0x2964 [feffffeb] ; reloc=osal_dynamic_id/type28
0x2968: subs      r4, r0, #0 [004050e2]
0x296c: beq       #0x29b4 [1000000a]
0x2970: ldr       r3, [pc, #0x58] [58309fe5]
0x2974: mov       r0, #0x3e [3e00a0e3]
0x2978: mov       r1, #0 [0010a0e3]
0x297c: mov       r2, #1 [0120a0e3]
0x2980: str       r3, [sp] [00308de5]
0x2984: ldr       r3, [pc, #0x48] [48309fe5]
0x2988: stmib     sp, {r3, r4} [18008de9]
0x298c: ldr       r3, [pc, #0x50] [50309fe5]
0x2990: bl        #0x26d4 [4fffffeb]
0x2994: mov       r3, #0 [0030a0e3]
0x2998: mov       r0, #0x81 [8100a0e3]
0x299c: str       r3, [sp] [00308de5]
0x29a0: str       r3, [sp, #4] [04308de5]
0x29a4: mov       r2, #2 [0220a0e3]
0x29a8: ldr       r1, [pc, #0x2c] [2c109fe5]
0x29ac: mov       r3, r4 [0430a0e1]
0x29b0: bl        #0x29b0 [feffffeb] ; reloc=backup_logrec/type28
0x29b4: cmp       r7, #0 [000057e3]
0x29b8: beq       #0x29c8 [0200000a]
0x29bc: mov       r0, r8 [0800a0e1]
0x29c0: mov       r1, sl [0a10a0e1]
0x29c4: blx       r7 [37ff2fe1]
0x29c8: sub       sp, fp, #0x24 [24d04be2]
0x29cc: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x29d0: andeq     r0, r0, r8, lsr #9 [a8040000] ; reloc=(unnamed)/type2
0x29d4: andeq     r0, r0, r8, asr #2 [48010000] ; reloc=(unnamed)/type2
0x29d8: andeq     r0, r0, ip, ror r4 [7c040000] ; reloc=(unnamed)/type2
0x29dc: andeq     r0, r0, sp, lsr #9 [ad040000] ; reloc=(unnamed)/type2
0x29e0: andeq     r0, r0, r1, asr #9 [c1040000] ; reloc=(unnamed)/type2
0x29e4: andeq     r0, r0, r3, ror #9 [e3040000] ; reloc=(unnamed)/type2
~~~

#### backup_sync_msg at 0x29e8 (516 bytes, ARM)

Calls:
- 0x2a24 -> 0x2a24 (osal_valloc_msg_wait/type28).
- 0x2a50 -> 0x26d4 (no relocation).
- 0x2a6c -> 0x2a6c (backup_logrec/type28).
- 0x2b48 -> 0x2b48 (osal_snd_sync_msg/type28).
- 0x2b74 -> 0x26d4 (no relocation).
- 0x2b94 -> 0x2b94 (backup_logrec/type28).
- 0x2bc4 -> 0x2bc4 (osal_free_msg/type28).

Literal references:
- 0x2a30 -> 0x2bd4; word 000004a8; (unnamed)/type2.
- 0x2a44 -> 0x2bd8; word 0000015c; (unnamed)/type2.
- 0x2a4c -> 0x2bdc; word 00000509; (unnamed)/type2.
- 0x2a5c -> 0x2be0; word 0000052d; (unnamed)/type2.
- 0x2b54 -> 0x2bd4; word 000004a8; (unnamed)/type2.
- 0x2b68 -> 0x2bd8; word 0000015c; (unnamed)/type2.
- 0x2b70 -> 0x2be4; word 0000053d; (unnamed)/type2.
- 0x2b8c -> 0x2be0; word 0000052d; (unnamed)/type2.
- 0x2bbc -> 0x2be8; word 003e014d; no relocation.

~~~asm
0x29e8: mov       ip, sp [0dc0a0e1]
0x29ec: str       r3, [sp, #-4]! [04302de5]
0x29f0: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x29f4: sub       fp, ip, #8 [08b04ce2]
0x29f8: sub       sp, sp, #0x1c [1cd04de2]
0x29fc: add       r3, fp, #8 [08308be2]
0x2a00: mov       r8, r0 [0080a0e1]
0x2a04: str       r3, [fp, #-0x2c] [2c300be5]
0x2a08: mov       r0, r1 [0100a0e1]
0x2a0c: mov       r5, r1 [0150a0e1]
0x2a10: mov       r6, r2 [0260a0e1]
0x2a14: sub       r1, fp, #0x30 [30104be2]
0x2a18: mov       r2, #0x40 [4020a0e3]
0x2a1c: mov       r3, #1 [0130a0e3]
0x2a20: ldr       r7, [fp, #4] [04709be5]
0x2a24: bl        #0x2a24 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x2a28: subs      r4, r0, #0 [004050e2]
0x2a2c: beq       #0x2a74 [1000000a]
0x2a30: ldr       r3, [pc, #0x19c] [9c319fe5]
0x2a34: mov       r0, #0x3e [3e00a0e3]
0x2a38: mov       r1, #0 [0010a0e3]
0x2a3c: mov       r2, #1 [0120a0e3]
0x2a40: str       r3, [sp] [00308de5]
0x2a44: ldr       r3, [pc, #0x18c] [8c319fe5]
0x2a48: stmib     sp, {r3, r4} [18008de9]
0x2a4c: ldr       r3, [pc, #0x188] [88319fe5]
0x2a50: bl        #0x26d4 [1fffffeb]
0x2a54: mov       r2, #0 [0020a0e3]
0x2a58: mov       r0, #0x81 [8100a0e3]
0x2a5c: ldr       r1, [pc, #0x17c] [7c119fe5]
0x2a60: mov       r3, r4 [0430a0e1]
0x2a64: str       r2, [sp] [00208de5]
0x2a68: str       r2, [sp, #4] [04208de5]
0x2a6c: bl        #0x2a6c [feffffeb] ; reloc=backup_logrec/type28
0x2a70: b         #0x2bc8 [540000ea]
0x2a74: ldr       sl, [fp, #-0x30] [30a01be5]
0x2a78: ubfx      r3, r6, #8, #8 [5634e7e7]
0x2a7c: strb      r6, [sl] [0060cae5]
0x2a80: strb      r3, [sl, #1] [0130cae5]
0x2a84: ubfx      r3, r6, #0x10, #8 [5638e7e7]
0x2a88: strb      r4, [sl, #4] [0440cae5]
0x2a8c: lsr       r6, r6, #0x18 [266ca0e1]
0x2a90: strb      r3, [sl, #2] [0230cae5]
0x2a94: ubfx      r3, r7, #8, #8 [5734e7e7]
0x2a98: strb      r6, [sl, #3] [0360cae5]
0x2a9c: strb      r3, [sl, #9] [0930cae5]
0x2aa0: ubfx      r3, r7, #0x10, #8 [5738e7e7]
0x2aa4: strb      r4, [sl, #5] [0540cae5]
0x2aa8: strb      r3, [sl, #0xa] [0a30cae5]
0x2aac: lsr       r3, r7, #0x18 [273ca0e1]
0x2ab0: strb      r4, [sl, #6] [0640cae5]
0x2ab4: strb      r3, [sl, #0xb] [0b30cae5]
0x2ab8: ubfx      r3, r5, #8, #8 [5534e7e7]
0x2abc: strb      r4, [sl, #7] [0740cae5]
0x2ac0: strb      r3, [sl, #0xd] [0d30cae5]
0x2ac4: ubfx      r3, r5, #0x10, #8 [5538e7e7]
0x2ac8: strb      r7, [sl, #8] [0870cae5]
0x2acc: strb      r3, [sl, #0xe] [0e30cae5]
0x2ad0: lsr       r3, r5, #0x18 [253ca0e1]
0x2ad4: strb      r5, [sl, #0xc] [0c50cae5]
0x2ad8: strb      r3, [sl, #0xf] [0f30cae5]
0x2adc: strb      r4, [sl, #0x10] [1040cae5]
0x2ae0: strb      r4, [sl, #0x11] [1140cae5]
0x2ae4: strb      r4, [sl, #0x12] [1240cae5]
0x2ae8: strb      r4, [sl, #0x13] [1340cae5]
0x2aec: strb      r4, [sl, #0x14] [1440cae5]
0x2af0: strb      r4, [sl, #0x15] [1540cae5]
0x2af4: strb      r4, [sl, #0x16] [1640cae5]
0x2af8: strb      r4, [sl, #0x17] [1740cae5]
0x2afc: b         #0x2b38 [0d0000ea]
0x2b00: ldr       r3, [fp, #-0x2c] [2c301be5]
0x2b04: add       r2, r3, #4 [042083e2]
0x2b08: str       r2, [fp, #-0x2c] [2c200be5]
0x2b0c: ldrb      r1, [r3] [0010d3e5]
0x2b10: add       r2, r4, #6 [062084e2]
0x2b14: add       r4, r4, #1 [014084e2]
0x2b18: strb      r1, [sl, r2, lsl #2] [0211cae7]
0x2b1c: add       r2, sl, r2, lsl #2 [02218ae0]
0x2b20: ldrb      r1, [r3, #1] [0110d3e5]
0x2b24: strb      r1, [r2, #1] [0110c2e5]
0x2b28: ldrb      r1, [r3, #2] [0210d3e5]
0x2b2c: strb      r1, [r2, #2] [0210c2e5]
0x2b30: ldrb      r3, [r3, #3] [0330d3e5]
0x2b34: strb      r3, [r2, #3] [0330c2e5]
0x2b38: cmp       r4, r7 [070054e1]
0x2b3c: blt       #0x2b00 [efffffba]
0x2b40: mov       r0, r5 [0500a0e1]
0x2b44: ldr       r1, [fp, #-0x30] [30101be5]
0x2b48: bl        #0x2b48 [feffffeb] ; reloc=osal_snd_sync_msg/type28
0x2b4c: subs      r4, r0, #0 [004050e2]
0x2b50: beq       #0x2b9c [1100000a]
0x2b54: ldr       r3, [pc, #0x78] [78309fe5]
0x2b58: mov       r0, #0x3e [3e00a0e3]
0x2b5c: mov       r1, #0 [0010a0e3]
0x2b60: mov       r2, #1 [0120a0e3]
0x2b64: str       r3, [sp] [00308de5]
0x2b68: ldr       r3, [pc, #0x68] [68309fe5]
0x2b6c: stmib     sp, {r3, r4} [18008de9]
0x2b70: ldr       r3, [pc, #0x6c] [6c309fe5]
0x2b74: bl        #0x26d4 [d6feffeb]
0x2b78: mov       r3, #0 [0030a0e3]
0x2b7c: mov       r0, #0x81 [8100a0e3]
0x2b80: str       r3, [sp] [00308de5]
0x2b84: str       r3, [sp, #4] [04308de5]
0x2b88: mov       r2, #1 [0120a0e3]
0x2b8c: ldr       r1, [pc, #0x4c] [4c109fe5]
0x2b90: mov       r3, r4 [0430a0e1]
0x2b94: bl        #0x2b94 [feffffeb] ; reloc=backup_logrec/type28
0x2b98: b         #0x2bbc [070000ea]
0x2b9c: ldrb      r2, [sl, #5] [0520dae5]
0x2ba0: ldrb      r3, [sl, #4] [0430dae5]
0x2ba4: orr       r3, r3, r2, lsl #8 [023483e1]
0x2ba8: ldrb      r2, [sl, #6] [0620dae5]
0x2bac: orr       r3, r3, r2, lsl #16 [023883e1]
0x2bb0: ldrb      r2, [sl, #7] [0720dae5]
0x2bb4: orr       r3, r3, r2, lsl #24 [023c83e1]
0x2bb8: str       r3, [r8] [003088e5]
0x2bbc: ldr       r0, [pc, #0x24] [24009fe5]
0x2bc0: ldr       r1, [fp, #-0x30] [30101be5]
0x2bc4: bl        #0x2bc4 [feffffeb] ; reloc=osal_free_msg/type28
0x2bc8: mov       r0, #0 [0000a0e3]
0x2bcc: sub       sp, fp, #0x24 [24d04be2]
0x2bd0: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x2bd4: andeq     r0, r0, r8, lsr #9 [a8040000] ; reloc=(unnamed)/type2
0x2bd8: andeq     r0, r0, ip, asr r1 [5c010000] ; reloc=(unnamed)/type2
0x2bdc: andeq     r0, r0, sb, lsl #10 [09050000] ; reloc=(unnamed)/type2
0x2be0: andeq     r0, r0, sp, lsr #10 [2d050000] ; reloc=(unnamed)/type2
0x2be4: andeq     r0, r0, sp, lsr r5 [3d050000] ; reloc=(unnamed)/type2
0x2be8: eorseq    r0, lr, sp, asr #2 [4d013e00]
~~~

#### Backup_read_async at 0x2fa4 (68 bytes, ARM)

Calls:
- 0x2fd4 -> 0x2fd4 (backup_async_msg/type28).

Literal references:
- 0x2fd0 -> 0x2fe4; word 003e0150; no relocation.

~~~asm
0x2fa4: mov       ip, sp [0dc0a0e1]
0x2fa8: push      {fp, ip, lr, pc} [00d82de9]
0x2fac: sub       fp, ip, #4 [04b04ce2]
0x2fb0: sub       sp, sp, #0x18 [18d04de2]
0x2fb4: sub       ip, fp, #0xc [0cc04be2]
0x2fb8: mvn       lr, #0 [00e0e0e3]
0x2fbc: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x2fc0: mov       r2, #3 [0320a0e3]
0x2fc4: str       lr, [ip, #-4]! [04e02ce5]
0x2fc8: mov       r3, #4 [0430a0e3]
0x2fcc: mov       r0, ip [0c00a0e1]
0x2fd0: ldr       r1, [pc, #0xc] [0c109fe5]
0x2fd4: bl        #0x2fd4 [feffffeb] ; reloc=backup_async_msg/type28
0x2fd8: ldr       r0, [fp, #-0x10] [10001be5]
0x2fdc: sub       sp, fp, #0xc [0cd04be2]
0x2fe0: ldm       sp, {fp, sp, pc} [00a89de8]
0x2fe4: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_read_setting_attr_async at 0x2fe8 (76 bytes, ARM)

Calls:
- 0x3020 -> 0x3020 (backup_async_msg/type28).

Literal references:
- 0x3008 -> 0x3030; word 003e0150; no relocation.

~~~asm
0x2fe8: mov       ip, sp [0dc0a0e1]
0x2fec: push      {fp, ip, lr, pc} [00d82de9]
0x2ff0: sub       fp, ip, #4 [04b04ce2]
0x2ff4: sub       sp, sp, #0x20 [20d04de2]
0x2ff8: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x2ffc: sub       ip, fp, #0xc [0cc04be2]
0x3000: ldr       r3, [fp, #4] [04309be5]
0x3004: mvn       lr, #0 [00e0e0e3]
0x3008: ldr       r1, [pc, #0x20] [20109fe5]
0x300c: mov       r2, #0x1a [1a20a0e3]
0x3010: str       lr, [ip, #-4]! [04e02ce5]
0x3014: mov       r0, ip [0c00a0e1]
0x3018: str       r3, [sp, #0x10] [10308de5]
0x301c: mov       r3, #5 [0530a0e3]
0x3020: bl        #0x3020 [feffffeb] ; reloc=backup_async_msg/type28
0x3024: ldr       r0, [fp, #-0x10] [10001be5]
0x3028: sub       sp, fp, #0xc [0cd04be2]
0x302c: ldm       sp, {fp, sp, pc} [00a89de8]
0x3030: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_read_multi_async at 0x3034 (68 bytes, ARM)

Calls:
- 0x3064 -> 0x3064 (backup_async_msg/type28).

Literal references:
- 0x3060 -> 0x3074; word 003e0150; no relocation.

~~~asm
0x3034: mov       ip, sp [0dc0a0e1]
0x3038: push      {fp, ip, lr, pc} [00d82de9]
0x303c: sub       fp, ip, #4 [04b04ce2]
0x3040: sub       sp, sp, #0x18 [18d04de2]
0x3044: sub       ip, fp, #0xc [0cc04be2]
0x3048: mvn       lr, #0 [00e0e0e3]
0x304c: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x3050: mov       r2, #5 [0520a0e3]
0x3054: str       lr, [ip, #-4]! [04e02ce5]
0x3058: mov       r3, #4 [0430a0e3]
0x305c: mov       r0, ip [0c00a0e1]
0x3060: ldr       r1, [pc, #0xc] [0c109fe5]
0x3064: bl        #0x3064 [feffffeb] ; reloc=backup_async_msg/type28
0x3068: ldr       r0, [fp, #-0x10] [10001be5]
0x306c: sub       sp, fp, #0xc [0cd04be2]
0x3070: ldm       sp, {fp, sp, pc} [00a89de8]
0x3074: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_write_async at 0x3078 (76 bytes, ARM)

Calls:
- 0x30b0 -> 0x30b0 (backup_async_msg/type28).

Literal references:
- 0x3098 -> 0x30c0; word 003e0150; no relocation.

~~~asm
0x3078: mov       ip, sp [0dc0a0e1]
0x307c: push      {fp, ip, lr, pc} [00d82de9]
0x3080: sub       fp, ip, #4 [04b04ce2]
0x3084: sub       sp, sp, #0x20 [20d04de2]
0x3088: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x308c: sub       ip, fp, #0xc [0cc04be2]
0x3090: ldr       r3, [fp, #4] [04309be5]
0x3094: mvn       lr, #0 [00e0e0e3]
0x3098: ldr       r1, [pc, #0x20] [20109fe5]
0x309c: mov       r2, #8 [0820a0e3]
0x30a0: str       lr, [ip, #-4]! [04e02ce5]
0x30a4: mov       r0, ip [0c00a0e1]
0x30a8: str       r3, [sp, #0x10] [10308de5]
0x30ac: mov       r3, #5 [0530a0e3]
0x30b0: bl        #0x30b0 [feffffeb] ; reloc=backup_async_msg/type28
0x30b4: ldr       r0, [fp, #-0x10] [10001be5]
0x30b8: sub       sp, fp, #0xc [0cd04be2]
0x30bc: ldm       sp, {fp, sp, pc} [00a89de8]
0x30c0: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_write_vsize_async at 0x30c4 (84 bytes, ARM)

Calls:
- 0x3104 -> 0x3104 (backup_async_msg/type28).

Literal references:
- 0x30e4 -> 0x3114; word 003e0150; no relocation.

~~~asm
0x30c4: mov       ip, sp [0dc0a0e1]
0x30c8: push      {fp, ip, lr, pc} [00d82de9]
0x30cc: sub       fp, ip, #4 [04b04ce2]
0x30d0: sub       sp, sp, #0x20 [20d04de2]
0x30d4: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x30d8: sub       ip, fp, #0xc [0cc04be2]
0x30dc: ldr       r3, [fp, #4] [04309be5]
0x30e0: mvn       lr, #0 [00e0e0e3]
0x30e4: ldr       r1, [pc, #0x28] [28109fe5]
0x30e8: mov       r2, #9 [0920a0e3]
0x30ec: str       lr, [ip, #-4]! [04e02ce5]
0x30f0: mov       r0, ip [0c00a0e1]
0x30f4: str       r3, [sp, #0x10] [10308de5]
0x30f8: ldr       r3, [fp, #8] [08309be5]
0x30fc: str       r3, [sp, #0x14] [14308de5]
0x3100: mov       r3, #6 [0630a0e3]
0x3104: bl        #0x3104 [feffffeb] ; reloc=backup_async_msg/type28
0x3108: ldr       r0, [fp, #-0x10] [10001be5]
0x310c: sub       sp, fp, #0xc [0cd04be2]
0x3110: ldm       sp, {fp, sp, pc} [00a89de8]
0x3114: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_write_setting_attr_async at 0x3118 (84 bytes, ARM)

Calls:
- 0x3158 -> 0x3158 (backup_async_msg/type28).

Literal references:
- 0x3138 -> 0x3168; word 003e0150; no relocation.

~~~asm
0x3118: mov       ip, sp [0dc0a0e1]
0x311c: push      {fp, ip, lr, pc} [00d82de9]
0x3120: sub       fp, ip, #4 [04b04ce2]
0x3124: sub       sp, sp, #0x20 [20d04de2]
0x3128: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x312c: sub       ip, fp, #0xc [0cc04be2]
0x3130: ldr       r3, [fp, #4] [04309be5]
0x3134: mvn       lr, #0 [00e0e0e3]
0x3138: ldr       r1, [pc, #0x28] [28109fe5]
0x313c: mov       r2, #0x1c [1c20a0e3]
0x3140: str       lr, [ip, #-4]! [04e02ce5]
0x3144: mov       r0, ip [0c00a0e1]
0x3148: str       r3, [sp, #0x10] [10308de5]
0x314c: ldr       r3, [fp, #8] [08309be5]
0x3150: str       r3, [sp, #0x14] [14308de5]
0x3154: mov       r3, #6 [0630a0e3]
0x3158: bl        #0x3158 [feffffeb] ; reloc=backup_async_msg/type28
0x315c: ldr       r0, [fp, #-0x10] [10001be5]
0x3160: sub       sp, fp, #0xc [0cd04be2]
0x3164: ldm       sp, {fp, sp, pc} [00a89de8]
0x3168: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_write_multi_async at 0x316c (76 bytes, ARM)

Calls:
- 0x31a4 -> 0x31a4 (backup_async_msg/type28).

Literal references:
- 0x318c -> 0x31b4; word 003e0150; no relocation.

~~~asm
0x316c: mov       ip, sp [0dc0a0e1]
0x3170: push      {fp, ip, lr, pc} [00d82de9]
0x3174: sub       fp, ip, #4 [04b04ce2]
0x3178: sub       sp, sp, #0x20 [20d04de2]
0x317c: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x3180: sub       ip, fp, #0xc [0cc04be2]
0x3184: ldr       r3, [fp, #4] [04309be5]
0x3188: mvn       lr, #0 [00e0e0e3]
0x318c: ldr       r1, [pc, #0x20] [20109fe5]
0x3190: mov       r2, #0xa [0a20a0e3]
0x3194: str       lr, [ip, #-4]! [04e02ce5]
0x3198: mov       r0, ip [0c00a0e1]
0x319c: str       r3, [sp, #0x10] [10308de5]
0x31a0: mov       r3, #5 [0530a0e3]
0x31a4: bl        #0x31a4 [feffffeb] ; reloc=backup_async_msg/type28
0x31a8: ldr       r0, [fp, #-0x10] [10001be5]
0x31ac: sub       sp, fp, #0xc [0cd04be2]
0x31b0: ldm       sp, {fp, sp, pc} [00a89de8]
0x31b4: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_nread_async at 0x31b8 (76 bytes, ARM)

Calls:
- 0x31f0 -> 0x31f0 (backup_async_msg/type28).

Literal references:
- 0x31d8 -> 0x3200; word 003e0150; no relocation.

~~~asm
0x31b8: mov       ip, sp [0dc0a0e1]
0x31bc: push      {fp, ip, lr, pc} [00d82de9]
0x31c0: sub       fp, ip, #4 [04b04ce2]
0x31c4: sub       sp, sp, #0x20 [20d04de2]
0x31c8: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x31cc: sub       ip, fp, #0xc [0cc04be2]
0x31d0: ldr       r3, [fp, #4] [04309be5]
0x31d4: mvn       lr, #0 [00e0e0e3]
0x31d8: ldr       r1, [pc, #0x20] [20109fe5]
0x31dc: mov       r2, #0x1e [1e20a0e3]
0x31e0: str       lr, [ip, #-4]! [04e02ce5]
0x31e4: mov       r0, ip [0c00a0e1]
0x31e8: str       r3, [sp, #0x10] [10308de5]
0x31ec: mov       r3, #5 [0530a0e3]
0x31f0: bl        #0x31f0 [feffffeb] ; reloc=backup_async_msg/type28
0x31f4: ldr       r0, [fp, #-0x10] [10001be5]
0x31f8: sub       sp, fp, #0xc [0cd04be2]
0x31fc: ldm       sp, {fp, sp, pc} [00a89de8]
0x3200: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_nread_setting_attr_async at 0x3204 (84 bytes, ARM)

Calls:
- 0x3244 -> 0x3244 (backup_async_msg/type28).

Literal references:
- 0x3224 -> 0x3254; word 003e0150; no relocation.

~~~asm
0x3204: mov       ip, sp [0dc0a0e1]
0x3208: push      {fp, ip, lr, pc} [00d82de9]
0x320c: sub       fp, ip, #4 [04b04ce2]
0x3210: sub       sp, sp, #0x20 [20d04de2]
0x3214: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x3218: sub       ip, fp, #0xc [0cc04be2]
0x321c: ldr       r3, [fp, #4] [04309be5]
0x3220: mvn       lr, #0 [00e0e0e3]
0x3224: ldr       r1, [pc, #0x28] [28109fe5]
0x3228: mov       r2, #0x22 [2220a0e3]
0x322c: str       lr, [ip, #-4]! [04e02ce5]
0x3230: mov       r0, ip [0c00a0e1]
0x3234: str       r3, [sp, #0x10] [10308de5]
0x3238: ldr       r3, [fp, #8] [08309be5]
0x323c: str       r3, [sp, #0x14] [14308de5]
0x3240: mov       r3, #6 [0630a0e3]
0x3244: bl        #0x3244 [feffffeb] ; reloc=backup_async_msg/type28
0x3248: ldr       r0, [fp, #-0x10] [10001be5]
0x324c: sub       sp, fp, #0xc [0cd04be2]
0x3250: ldm       sp, {fp, sp, pc} [00a89de8]
0x3254: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_nread_multi_async at 0x3258 (76 bytes, ARM)

Calls:
- 0x3290 -> 0x3290 (backup_async_msg/type28).

Literal references:
- 0x3278 -> 0x32a0; word 003e0150; no relocation.

~~~asm
0x3258: mov       ip, sp [0dc0a0e1]
0x325c: push      {fp, ip, lr, pc} [00d82de9]
0x3260: sub       fp, ip, #4 [04b04ce2]
0x3264: sub       sp, sp, #0x20 [20d04de2]
0x3268: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x326c: sub       ip, fp, #0xc [0cc04be2]
0x3270: ldr       r3, [fp, #4] [04309be5]
0x3274: mvn       lr, #0 [00e0e0e3]
0x3278: ldr       r1, [pc, #0x20] [20109fe5]
0x327c: mov       r2, #0x1f [1f20a0e3]
0x3280: str       lr, [ip, #-4]! [04e02ce5]
0x3284: mov       r0, ip [0c00a0e1]
0x3288: str       r3, [sp, #0x10] [10308de5]
0x328c: mov       r3, #5 [0530a0e3]
0x3290: bl        #0x3290 [feffffeb] ; reloc=backup_async_msg/type28
0x3294: ldr       r0, [fp, #-0x10] [10001be5]
0x3298: sub       sp, fp, #0xc [0cd04be2]
0x329c: ldm       sp, {fp, sp, pc} [00a89de8]
0x32a0: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### backup_sharedcb_helper at 0x33b4 (604 bytes, ARM)

Calls:
- 0x3464 -> 0x3464 (__udif_kmalloc/type28).
- 0x3474 -> 0x3474 (__kmalloc/type28).
- 0x34a4 -> 0x32a4 (no relocation).
- 0x34cc -> 0x34cc (Backup_read/type28).
- 0x3518 -> 0x32a4 (no relocation).
- 0x35d0 -> 0x35d0 (__udif_kfree/type28).
- 0x35dc -> 0x35dc (kfree/type28).
- 0x35e8 -> 0x35e8 (osal_free_msg/type28).

Literal references:
- 0x344c -> 0x35f4; word 00000000; udif_km_debug/type2.
- 0x3460 -> 0x35f8; word 000005e6; (unnamed)/type2.
- 0x3484 -> 0x35fc; word 00000605; (unnamed)/type2.
- 0x3498 -> 0x3600; word 0000017d; (unnamed)/type2.
- 0x34a0 -> 0x3604; word 000005ef; (unnamed)/type2.
- 0x34d8 -> 0x35fc; word 00000605; (unnamed)/type2.
- 0x34ec -> 0x3600; word 0000017d; (unnamed)/type2.
- 0x3514 -> 0x3608; word 0000060a; (unnamed)/type2.
- 0x35bc -> 0x35f4; word 00000000; udif_km_debug/type2.
- 0x35e4 -> 0x360c; word 003e414e; no relocation.

~~~asm
0x33b4: mov       ip, sp [0dc0a0e1]
0x33b8: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x33bc: sub       fp, ip, #4 [04b04ce2]
0x33c0: sub       sp, sp, #0x10 [10d04de2]
0x33c4: ldrb      r2, [r0, #1] [0120d0e5]
0x33c8: mov       r6, r1 [0160a0e1]
0x33cc: ldrb      r3, [r0] [0030d0e5]
0x33d0: mov       r4, r0 [0040a0e1]
0x33d4: orr       r2, r3, r2, lsl #8 [022483e1]
0x33d8: ldrb      r3, [r0, #2] [0230d0e5]
0x33dc: orr       r2, r2, r3, lsl #16 [032882e1]
0x33e0: ldrb      r3, [r0, #3] [0330d0e5]
0x33e4: orr       r2, r2, r3, lsl #24 [032c82e1]
0x33e8: ldrb      r3, [r1, #8] [0830d1e5]
0x33ec: ldrb      r1, [r1, #9] [0910d1e5]
0x33f0: orr       r3, r3, r1, lsl #8 [013483e1]
0x33f4: ldrb      r1, [r6, #0xa] [0a10d6e5]
0x33f8: orr       r3, r3, r1, lsl #16 [013883e1]
0x33fc: ldrb      r1, [r6, #0xb] [0b10d6e5]
0x3400: orr       r3, r3, r1, lsl #24 [013c83e1]
0x3404: cmp       r2, r3 [030052e1]
0x3408: bne       #0x35e0 [7400001a]
0x340c: ldrb      r2, [r0, #9] [0920d0e5]
0x3410: ldrb      r3, [r0, #8] [0830d0e5]
0x3414: orr       r3, r3, r2, lsl #8 [023483e1]
0x3418: ldrb      r2, [r0, #0xa] [0a20d0e5]
0x341c: orr       r3, r3, r2, lsl #16 [023883e1]
0x3420: ldrb      r2, [r0, #0xb] [0b20d0e5]
0x3424: orrs      r2, r3, r2, lsl #24 [022c93e1]
0x3428: addne     r5, r0, #0xc [0c508012]
0x342c: bne       #0x3520 [3b00001a]
0x3430: ldrb      r1, [r0, #5] [0510d0e5]
0x3434: ldrb      r3, [r0, #4] [0430d0e5]
0x3438: orr       r1, r3, r1, lsl #8 [011483e1]
0x343c: ldrb      r3, [r0, #6] [0630d0e5]
0x3440: orr       r1, r1, r3, lsl #16 [031881e1]
0x3444: ldrb      r3, [r0, #7] [0730d0e5]
0x3448: orr       r1, r1, r3, lsl #24 [031c81e1]
0x344c: ldr       r3, [pc, #0x1a0] [a0319fe5]
0x3450: ldr       r3, [r3] [003093e5]
0x3454: cmp       r3, #0 [000053e3]
0x3458: beq       #0x346c [0300000a]
0x345c: mov       r2, #0xd0 [d020a0e3]
0x3460: ldr       r0, [pc, #0x190] [90019fe5]
0x3464: bl        #0x3464 [feffffeb] ; reloc=__udif_kmalloc/type28
0x3468: b         #0x3478 [020000ea]
0x346c: mov       r0, r1 [0100a0e1]
0x3470: mov       r1, #0xd0 [d010a0e3]
0x3474: bl        #0x3474 [feffffeb] ; reloc=__kmalloc/type28
0x3478: cmp       r0, #0 [000050e3]
0x347c: mov       r5, r0 [0050a0e1]
0x3480: bne       #0x34ac [0900001a]
0x3484: ldr       r3, [pc, #0x170] [70319fe5]
0x3488: mov       r0, #0x3e [3e00a0e3]
0x348c: mov       r1, r5 [0510a0e1]
0x3490: mov       r2, #1 [0120a0e3]
0x3494: str       r3, [sp] [00308de5]
0x3498: ldr       r3, [pc, #0x160] [60319fe5]
0x349c: str       r3, [sp, #4] [04308de5]
0x34a0: ldr       r3, [pc, #0x15c] [5c319fe5]
0x34a4: bl        #0x32a4 [7effffeb]
0x34a8: b         #0x35e0 [4c0000ea]
0x34ac: ldrb      r2, [r4, #1] [0120d4e5]
0x34b0: mov       r1, r5 [0510a0e1]
0x34b4: ldrb      r3, [r4] [0030d4e5]
0x34b8: ldrb      r0, [r4, #3] [0300d4e5]
0x34bc: orr       r3, r3, r2, lsl #8 [023483e1]
0x34c0: ldrb      r2, [r4, #2] [0220d4e5]
0x34c4: orr       r3, r3, r2, lsl #16 [023883e1]
0x34c8: orr       r0, r3, r0, lsl #24 [000c83e1]
0x34cc: bl        #0x34cc [feffffeb] ; reloc=Backup_read/type28
0x34d0: cmp       r0, #0 [000050e3]
0x34d4: bge       #0x3520 [110000aa]
0x34d8: ldr       r3, [pc, #0x11c] [1c319fe5]
0x34dc: mov       r0, #0x3e [3e00a0e3]
0x34e0: ldrb      r2, [r4, #1] [0120d4e5]
0x34e4: mov       r1, #0 [0010a0e3]
0x34e8: str       r3, [sp] [00308de5]
0x34ec: ldr       r3, [pc, #0x10c] [0c319fe5]
0x34f0: str       r3, [sp, #4] [04308de5]
0x34f4: ldrb      r3, [r4] [0030d4e5]
0x34f8: orr       r3, r3, r2, lsl #8 [023483e1]
0x34fc: ldrb      r2, [r4, #2] [0220d4e5]
0x3500: orr       r3, r3, r2, lsl #16 [023883e1]
0x3504: ldrb      r2, [r4, #3] [0320d4e5]
0x3508: orr       r3, r3, r2, lsl #24 [023c83e1]
0x350c: mov       r2, #1 [0120a0e3]
0x3510: str       r3, [sp, #8] [08308de5]
0x3514: ldr       r3, [pc, #0xec] [ec309fe5]
0x3518: bl        #0x32a4 [61ffffeb]
0x351c: b         #0x35bc [260000ea]
0x3520: ldrb      ip, [r6, #0xd] [0dc0d6e5]
0x3524: ldrb      r3, [r6, #0xc] [0c30d6e5]
0x3528: orr       ip, r3, ip, lsl #8 [0cc483e1]
0x352c: ldrb      r3, [r6, #0xe] [0e30d6e5]
0x3530: orr       ip, ip, r3, lsl #16 [03c88ce1]
0x3534: ldrb      r3, [r6, #0xf] [0f30d6e5]
0x3538: orrs      ip, ip, r3, lsl #24 [03cc9ce1]
0x353c: beq       #0x359c [1600000a]
0x3540: ldrb      r0, [r4, #1] [0100d4e5]
0x3544: ldrb      r3, [r4] [0030d4e5]
0x3548: ldrb      r2, [r4, #5] [0520d4e5]
0x354c: orr       r0, r3, r0, lsl #8 [000483e1]
0x3550: ldrb      r3, [r4, #2] [0230d4e5]
0x3554: ldrb      lr, [r6, #0x11] [11e0d6e5]
0x3558: ldrb      r7, [r4, #3] [0370d4e5]
0x355c: orr       r0, r0, r3, lsl #16 [030880e1]
0x3560: ldrb      r3, [r4, #4] [0430d4e5]
0x3564: ldrb      r1, [r4, #7] [0710d4e5]
0x3568: orr       r2, r3, r2, lsl #8 [022483e1]
0x356c: ldrb      r3, [r4, #6] [0630d4e5]
0x3570: orr       r0, r0, r7, lsl #24 [070c80e1]
0x3574: orr       r2, r2, r3, lsl #16 [032882e1]
0x3578: ldrb      r3, [r6, #0x10] [1030d6e5]
0x357c: orr       r1, r2, r1, lsl #24 [011c82e1]
0x3580: mov       r2, r5 [0520a0e1]
0x3584: orr       r3, r3, lr, lsl #8 [0e3483e1]
0x3588: ldrb      lr, [r6, #0x12] [12e0d6e5]
0x358c: orr       r3, r3, lr, lsl #16 [0e3883e1]
0x3590: ldrb      lr, [r6, #0x13] [13e0d6e5]
0x3594: orr       r3, r3, lr, lsl #24 [0e3c83e1]
0x3598: blx       ip [3cff2fe1]
0x359c: ldrb      r2, [r4, #9] [0920d4e5]
0x35a0: ldrb      r3, [r4, #8] [0830d4e5]
0x35a4: orr       r3, r3, r2, lsl #8 [023483e1]
0x35a8: ldrb      r2, [r4, #0xa] [0a20d4e5]
0x35ac: orr       r3, r3, r2, lsl #16 [023883e1]
0x35b0: ldrb      r2, [r4, #0xb] [0b20d4e5]
0x35b4: orrs      r2, r3, r2, lsl #24 [022c93e1]
0x35b8: bne       #0x35e0 [0800001a]
0x35bc: ldr       r3, [pc, #0x30] [30309fe5]
0x35c0: ldr       r3, [r3] [003093e5]
0x35c4: cmp       r3, #0 [000053e3]
0x35c8: beq       #0x35d8 [0200000a]
0x35cc: mov       r0, r5 [0500a0e1]
0x35d0: bl        #0x35d0 [feffffeb] ; reloc=__udif_kfree/type28
0x35d4: b         #0x35e0 [010000ea]
0x35d8: mov       r0, r5 [0500a0e1]
0x35dc: bl        #0x35dc [feffffeb] ; reloc=kfree/type28
0x35e0: mov       r1, r4 [0410a0e1]
0x35e4: ldr       r0, [pc, #0x20] [20009fe5]
0x35e8: bl        #0x35e8 [feffffeb] ; reloc=osal_free_msg/type28
0x35ec: sub       sp, fp, #0x1c [1cd04be2]
0x35f0: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x35f4: andeq     r0, r0, r0 [00000000] ; reloc=udif_km_debug/type2
0x35f8: andeq     r0, r0, r6, ror #11 [e6050000] ; reloc=(unnamed)/type2
0x35fc: andeq     r0, r0, r5, lsl #12 [05060000] ; reloc=(unnamed)/type2
0x3600: andeq     r0, r0, sp, ror r1 [7d010000] ; reloc=(unnamed)/type2
0x3604: andeq     r0, r0, pc, ror #11 [ef050000] ; reloc=(unnamed)/type2
0x3608: andeq     r0, r0, sl, lsl #12 [0a060000] ; reloc=(unnamed)/type2
0x360c: eorseq    r4, lr, lr, asr #2 [4e413e00]
~~~

#### ListBackupData at 0x46b0 (152 bytes, ARM)

Calls:
- 0x46dc -> 0x46dc (Data_PrintID/type28).

Literal references:
- 0x46e4 -> 0x4744; word 00000018; (unnamed)/type2.
- 0x4708 -> 0x4744; word 00000018; (unnamed)/type2.

~~~asm
0x46b0: mov       ip, sp [0dc0a0e1]
0x46b4: push      {r3, r4, r5, r6, r7, r8, fp, ip, lr, pc} [f8d92de9]
0x46b8: sub       fp, ip, #4 [04b04ce2]
0x46bc: mov       r6, #0 [0060a0e3]
0x46c0: mov       r7, r0 [0070a0e1]
0x46c4: mov       r4, r6 [0640a0e1]
0x46c8: b         #0x4708 [0e0000ea]
0x46cc: cmp       r7, #2 [020057e3]
0x46d0: bne       #0x46e0 [0200001a]
0x46d4: uxth      r0, r5 [7500ffe6]
0x46d8: orr       r0, r0, r8 [080080e1]
0x46dc: bl        #0x46dc [feffffeb] ; reloc=Data_PrintID/type28
0x46e0: add       r5, r5, #1 [015085e2]
0x46e4: ldr       r3, [pc, #0x58] [58309fe5]
0x46e8: ldr       r3, [r3, #4] [043093e5]
0x46ec: ldrb      r2, [r3, r6]! [0620f3e7]
0x46f0: ldrb      r3, [r3, #1] [0130d3e5]
0x46f4: orr       r3, r2, r3, lsl #8 [033482e1]
0x46f8: cmp       r5, r3 [030055e1]
0x46fc: blt       #0x46cc [f2ffffba]
0x4700: add       r4, r4, #1 [014084e2]
0x4704: add       r6, r6, #6 [066086e2]
0x4708: ldr       r3, [pc, #0x34] [34309fe5]
0x470c: ldr       r3, [r3] [003093e5]
0x4710: ldrb      r1, [r3, #0x11] [1110d3e5]
0x4714: ldrb      r2, [r3, #0x10] [1020d3e5]
0x4718: orr       r2, r2, r1, lsl #8 [012482e1]
0x471c: ldrb      r1, [r3, #0x12] [1210d3e5]
0x4720: ldrb      r3, [r3, #0x13] [1330d3e5]
0x4724: orr       r2, r2, r1, lsl #16 [012882e1]
0x4728: orr       r3, r2, r3, lsl #24 [033c82e1]
0x472c: cmp       r4, r3 [030054e1]
0x4730: lsllo     r8, r4, #0x10 [0488a031]
0x4734: movlo     r5, #0 [0050a033]
0x4738: blo       #0x46e4 [e9ffff3a]
0x473c: mov       r0, #0 [0000a0e3]
0x4740: ldm       sp, {r3, r4, r5, r6, r7, r8, fp, sp, pc} [f8a99de8]
0x4744: andeq     r0, r0, r8, lsl r0 [18000000] ; reloc=(unnamed)/type2
~~~

#### Data_GetBackupDataInfo at 0x47f0 (28 bytes, ARM)

Calls:
- None decoded.

Literal references:
- 0x47fc -> 0x4808; word 00000018; (unnamed)/type2.

~~~asm
0x47f0: mov       ip, sp [0dc0a0e1]
0x47f4: push      {fp, ip, lr, pc} [00d82de9]
0x47f8: sub       fp, ip, #4 [04b04ce2]
0x47fc: ldr       r3, [pc, #4] [04309fe5]
0x4800: ldr       r0, [r3, #8] [080093e5]
0x4804: ldm       sp, {fp, sp, pc} [00a89de8]
0x4808: andeq     r0, r0, r8, lsl r0 [18000000] ; reloc=(unnamed)/type2
~~~

#### backupfile_create_preserve_fileneme at 0x4cac (184 bytes, ARM)

Calls:
- 0x4cc0 -> 0x4cc0 (strlen/type28).
- 0x4cf0 -> 0x4a50 (no relocation).
- 0x4d0c -> 0x4d0c (backup_logrec/type28).
- 0x4d2c -> 0x4d2c (strncpy/type28).
- 0x4d3c -> 0x4d3c (strcat/type28).

Literal references:
- 0x4cd0 -> 0x4d4c; word 000007dd; (unnamed)/type2.
- 0x4ce4 -> 0x4d50; word 0000020e; (unnamed)/type2.
- 0x4cec -> 0x4d54; word 00000830; (unnamed)/type2.
- 0x4cfc -> 0x4d58; word 0000084a; (unnamed)/type2.
- 0x4d18 -> 0x4d5c; word 0000003c; (unnamed)/type2.
- 0x4d38 -> 0x4d60; word 0000085f; (unnamed)/type2.

~~~asm
0x4cac: mov       ip, sp [0dc0a0e1]
0x4cb0: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x4cb4: sub       fp, ip, #4 [04b04ce2]
0x4cb8: sub       sp, sp, #0x10 [10d04de2]
0x4cbc: mov       r5, r0 [0050a0e1]
0x4cc0: bl        #0x4cc0 [feffffeb] ; reloc=strlen/type28
0x4cc4: cmp       r0, #0x33 [330050e3]
0x4cc8: mov       r4, r0 [0040a0e1]
0x4ccc: bls       #0x4d18 [1100009a]
0x4cd0: ldr       r3, [pc, #0x74] [74309fe5]
0x4cd4: mov       r0, #0x3e [3e00a0e3]
0x4cd8: mov       r1, #0 [0010a0e3]
0x4cdc: mov       r2, #1 [0120a0e3]
0x4ce0: str       r3, [sp] [00308de5]
0x4ce4: ldr       r3, [pc, #0x64] [64309fe5]
0x4ce8: stmib     sp, {r3, r5} [28008de9]
0x4cec: ldr       r3, [pc, #0x60] [60309fe5]
0x4cf0: bl        #0x4a50 [56ffffeb]
0x4cf4: mov       r2, #0 [0020a0e3]
0x4cf8: mov       r0, #0x81 [8100a0e3]
0x4cfc: ldr       r1, [pc, #0x54] [54109fe5]
0x4d00: mov       r3, r4 [0430a0e1]
0x4d04: str       r2, [sp] [00208de5]
0x4d08: str       r2, [sp, #4] [04208de5]
0x4d0c: bl        #0x4d0c [feffffeb] ; reloc=backup_logrec/type28
0x4d10: mvn       r0, #0 [0000e0e3]
0x4d14: b         #0x4d44 [0a0000ea]
0x4d18: ldr       r4, [pc, #0x3c] [3c409fe5]
0x4d1c: mov       r1, r5 [0510a0e1]
0x4d20: mov       r2, #0x40 [4020a0e3]
0x4d24: mov       r5, #0 [0050a0e3]
0x4d28: mov       r0, r4 [0400a0e1]
0x4d2c: bl        #0x4d2c [feffffeb] ; reloc=strncpy/type28
0x4d30: strb      r5, [r4, #0x3f] [3f50c4e5]
0x4d34: mov       r0, r4 [0400a0e1]
0x4d38: ldr       r1, [pc, #0x20] [20109fe5]
0x4d3c: bl        #0x4d3c [feffffeb] ; reloc=strcat/type28
0x4d40: mov       r0, r5 [0500a0e1]
0x4d44: sub       sp, fp, #0x14 [14d04be2]
0x4d48: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x4d4c: ldrdeq    r0, r1, [r0], -sp [dd070000] ; reloc=(unnamed)/type2
0x4d50: andeq     r0, r0, lr, lsl #4 [0e020000] ; reloc=(unnamed)/type2
0x4d54: andeq     r0, r0, r0, lsr r8 [30080000] ; reloc=(unnamed)/type2
0x4d58: andeq     r0, r0, sl, asr #16 [4a080000] ; reloc=(unnamed)/type2
0x4d5c: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
0x4d60: andeq     r0, r0, pc, asr r8 [5f080000] ; reloc=(unnamed)/type2
~~~

#### backup_check_file_existence at 0x4d64 (164 bytes, ARM)

Calls:
- 0x4d78 -> 0x4d78 (strlen/type28).
- 0x4da8 -> 0x4a50 (no relocation).
- 0x4dc4 -> 0x4dc4 (backup_logrec/type28).
- 0x4dd8 -> 0x4dd8 (kern_path/type28).
- 0x4de8 -> 0x4de8 (path_put/type28).

Literal references:
- 0x4d84 -> 0x4df8; word 000007dd; (unnamed)/type2.
- 0x4d98 -> 0x4dfc; word 00000232; (unnamed)/type2.
- 0x4da4 -> 0x4e00; word 00000830; (unnamed)/type2.
- 0x4db4 -> 0x4e04; word 0000086b; (unnamed)/type2.

~~~asm
0x4d64: mov       ip, sp [0dc0a0e1]
0x4d68: push      {r4, fp, ip, lr, pc} [10d82de9]
0x4d6c: sub       fp, ip, #4 [04b04ce2]
0x4d70: sub       sp, sp, #0x1c [1cd04de2]
0x4d74: mov       r4, r0 [0040a0e1]
0x4d78: bl        #0x4d78 [feffffeb] ; reloc=strlen/type28
0x4d7c: cmp       r0, #0x3f [3f0050e3]
0x4d80: bls       #0x4dcc [1100009a]
0x4d84: ldr       r3, [pc, #0x6c] [6c309fe5]
0x4d88: mov       r0, #0x3e [3e00a0e3]
0x4d8c: mov       r1, #0 [0010a0e3]
0x4d90: mov       r2, #1 [0120a0e3]
0x4d94: str       r3, [sp] [00308de5]
0x4d98: ldr       r3, [pc, #0x5c] [5c309fe5]
0x4d9c: stmib     sp, {r3, r4} [18008de9]
0x4da0: mvn       r4, #0 [0040e0e3]
0x4da4: ldr       r3, [pc, #0x54] [54309fe5]
0x4da8: bl        #0x4a50 [28ffffeb]
0x4dac: mov       r2, #0 [0020a0e3]
0x4db0: mov       r0, #0x81 [8100a0e3]
0x4db4: ldr       r1, [pc, #0x48] [48109fe5]
0x4db8: mov       r3, r2 [0230a0e1]
0x4dbc: str       r2, [sp] [00208de5]
0x4dc0: str       r2, [sp, #4] [04208de5]
0x4dc4: bl        #0x4dc4 [feffffeb] ; reloc=backup_logrec/type28
0x4dc8: b         #0x4dec [070000ea]
0x4dcc: mov       r0, r4 [0400a0e1]
0x4dd0: movw      r1, #0x101 [011100e3]
0x4dd4: sub       r2, fp, #0x1c [1c204be2]
0x4dd8: bl        #0x4dd8 [feffffeb] ; reloc=kern_path/type28
0x4ddc: subs      r4, r0, #0 [004050e2]
0x4de0: bne       #0x4dec [0100001a]
0x4de4: sub       r0, fp, #0x1c [1c004be2]
0x4de8: bl        #0x4de8 [feffffeb] ; reloc=path_put/type28
0x4dec: mov       r0, r4 [0400a0e1]
0x4df0: sub       sp, fp, #0x10 [10d04be2]
0x4df4: ldm       sp, {r4, fp, sp, pc} [10a89de8]
0x4df8: ldrdeq    r0, r1, [r0], -sp [dd070000] ; reloc=(unnamed)/type2
0x4dfc: andeq     r0, r0, r2, lsr r2 [32020000] ; reloc=(unnamed)/type2
0x4e00: andeq     r0, r0, r0, lsr r8 [30080000] ; reloc=(unnamed)/type2
0x4e04: andeq     r0, r0, fp, ror #16 [6b080000] ; reloc=(unnamed)/type2
~~~

#### backupfile_select_path at 0x4f3c (144 bytes, ARM)

Calls:
- 0x4f54 -> 0x4e08 (no relocation).
- 0x4f64 -> 0x4e08 (no relocation).
- 0x4f90 -> 0x4a50 (no relocation).
- 0x4fac -> 0x4fac (backup_logrec/type28).

Literal references:
- 0x4f70 -> 0x4fbc; word 000007dd; (unnamed)/type2.
- 0x4f84 -> 0x4fc0; word 00000263; (unnamed)/type2.
- 0x4f8c -> 0x4fc4; word 000008a3; (unnamed)/type2.
- 0x4f9c -> 0x4fc8; word 000008c9; (unnamed)/type2.

~~~asm
0x4f3c: mov       ip, sp [0dc0a0e1]
0x4f40: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x4f44: sub       fp, ip, #4 [04b04ce2]
0x4f48: sub       sp, sp, #0x10 [10d04de2]
0x4f4c: mov       r4, r0 [0040a0e1]
0x4f50: mov       r5, r1 [0150a0e1]
0x4f54: bl        #0x4e08 [abffffeb]
0x4f58: cmp       r0, #0 [000050e3]
0x4f5c: beq       #0x4fb4 [1400000a]
0x4f60: mov       r0, r5 [0500a0e1]
0x4f64: bl        #0x4e08 [a7ffffeb]
0x4f68: cmp       r0, #0 [000050e3]
0x4f6c: beq       #0x4fb4 [1000000a]
0x4f70: ldr       r3, [pc, #0x44] [44309fe5]
0x4f74: mov       r0, #0x3e [3e00a0e3]
0x4f78: mov       r1, #0 [0010a0e3]
0x4f7c: mov       r2, #1 [0120a0e3]
0x4f80: str       r3, [sp] [00308de5]
0x4f84: ldr       r3, [pc, #0x34] [34309fe5]
0x4f88: stmib     sp, {r3, r4, r5} [38008de9]
0x4f8c: ldr       r3, [pc, #0x30] [30309fe5]
0x4f90: bl        #0x4a50 [aefeffeb]
0x4f94: mov       r2, #0 [0020a0e3]
0x4f98: mov       r0, #0x81 [8100a0e3]
0x4f9c: ldr       r1, [pc, #0x24] [24109fe5]
0x4fa0: mov       r3, r2 [0230a0e1]
0x4fa4: str       r2, [sp] [00208de5]
0x4fa8: str       r2, [sp, #4] [04208de5]
0x4fac: bl        #0x4fac [feffffeb] ; reloc=backup_logrec/type28
0x4fb0: mvn       r0, #4 [0400e0e3]
0x4fb4: sub       sp, fp, #0x14 [14d04be2]
0x4fb8: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x4fbc: ldrdeq    r0, r1, [r0], -sp [dd070000] ; reloc=(unnamed)/type2
0x4fc0: andeq     r0, r0, r3, ror #4 [63020000] ; reloc=(unnamed)/type2
0x4fc4: andeq     r0, r0, r3, lsr #17 [a3080000] ; reloc=(unnamed)/type2
0x4fc8: andeq     r0, r0, sb, asr #17 [c9080000] ; reloc=(unnamed)/type2
~~~

#### backupfile_get_filename at 0x4fcc (84 bytes, ARM)

Calls:
- None decoded.

Literal references:
- 0x4fdc -> 0x5018; word 0000003c; (unnamed)/type2.
- 0x4fe8 -> 0x5018; word 0000003c; (unnamed)/type2.
- 0x4ff8 -> 0x501c; word 0000007c; (unnamed)/type2.
- 0x5000 -> 0x5018; word 0000003c; (unnamed)/type2.

~~~asm
0x4fcc: mov       ip, sp [0dc0a0e1]
0x4fd0: push      {fp, ip, lr, pc} [00d82de9]
0x4fd4: sub       fp, ip, #4 [04b04ce2]
0x4fd8: cmp       r0, #1 [010050e3]
0x4fdc: ldreq     r0, [pc, #0x34] [34009f05]
0x4fe0: ldmeq     sp, {fp, sp, pc} [00a89d08]
0x4fe4: cmp       r0, #2 [020050e3]
0x4fe8: ldreq     r3, [pc, #0x28] [28309f05]
0x4fec: ldreq     r0, [r3, #0x80] [80009305]
0x4ff0: ldmeq     sp, {fp, sp, pc} [00a89d08]
0x4ff4: cmp       r0, #3 [030050e3]
0x4ff8: ldreq     r0, [pc, #0x1c] [1c009f05]
0x4ffc: ldmeq     sp, {fp, sp, pc} [00a89d08]
0x5000: ldr       r0, [pc, #0x10] [10009fe5]
0x5004: ldr       r3, [r0, #0x84] [843090e5]
0x5008: cmp       r3, #0 [000053e3]
0x500c: addne     r0, r0, #0x40 [40008012]
0x5010: ldreq     r0, [r0, #0x80] [80009005]
0x5014: ldm       sp, {fp, sp, pc} [00a89de8]
0x5018: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
0x501c: andeq     r0, r0, ip, ror r0 [7c000000] ; reloc=(unnamed)/type2
~~~

#### backupfile_load_file at 0x5020 (708 bytes, ARM)

Calls:
- 0x5064 -> 0x5064 (vfs_stat/type28).
- 0x5090 -> 0x4a50 (no relocation).
- 0x50f4 -> 0x4a50 (no relocation).
- 0x5110 -> 0x5110 (backup_logrec/type28).
- 0x5128 -> 0x5128 (vmalloc/type28).
- 0x5154 -> 0x4a50 (no relocation).
- 0x5180 -> 0x5180 (filp_open/type28).
- 0x51b0 -> 0x4a50 (no relocation).
- 0x51dc -> 0x51dc (vfs_read/type28).
- 0x51ec -> 0x51ec (filp_close/type28).
- 0x5230 -> 0x4a50 (no relocation).
- 0x5254 -> 0x5254 (backup_logrec/type28).
- 0x5288 -> 0x4a50 (no relocation).
- 0x5294 -> 0x5294 (vfree/type28).

Literal references:
- 0x5068 -> 0x52bc; word 000007dd; (unnamed)/type2.
- 0x5074 -> 0x52c0; word 0000027a; (unnamed)/type2.
- 0x508c -> 0x52c4; word 000008e0; (unnamed)/type2.
- 0x50a0 -> 0x52c8; word 000008fe; (unnamed)/type2.
- 0x50d8 -> 0x52c0; word 0000027a; (unnamed)/type2.
- 0x50f0 -> 0x52cc; word 00000913; (unnamed)/type2.
- 0x50fc -> 0x52c8; word 000008fe; (unnamed)/type2.
- 0x5134 -> 0x52bc; word 000007dd; (unnamed)/type2.
- 0x5148 -> 0x52c0; word 0000027a; (unnamed)/type2.
- 0x5150 -> 0x52d0; word 0000092c; (unnamed)/type2.
- 0x5164 -> 0x52c8; word 000008fe; (unnamed)/type2.
- 0x5178 -> 0x52d4; word 00101000; no relocation.
- 0x5190 -> 0x52bc; word 000007dd; (unnamed)/type2.
- 0x51a4 -> 0x52c0; word 0000027a; (unnamed)/type2.
- 0x51ac -> 0x52d8; word 000007c5; (unnamed)/type2.
- 0x51c8 -> 0x52c8; word 000008fe; (unnamed)/type2.
- 0x5208 -> 0x52bc; word 000007dd; (unnamed)/type2.
- 0x520c -> 0x52c0; word 0000027a; (unnamed)/type2.
- 0x522c -> 0x52dc; word 00000942; (unnamed)/type2.
- 0x5238 -> 0x52c8; word 000008fe; (unnamed)/type2.
- 0x5284 -> 0x52e0; word 00000966; (unnamed)/type2.

~~~asm
0x5020: mov       ip, sp [0dc0a0e1]
0x5024: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x5028: sub       fp, ip, #4 [04b04ce2]
0x502c: sub       sp, sp, #0x74 [74d04de2]
0x5030: mov       r5, r2 [0250a0e1]
0x5034: mov       r2, sp [0d20a0e1]
0x5038: mov       r4, r1 [0140a0e1]
0x503c: bic       r1, r2, #0x1fc0 [7f1dc2e3]
0x5040: bic       r1, r1, #0x3f [3f10c1e3]
0x5044: mov       r6, #0 [0060a0e3]
0x5048: mov       r2, #0 [0020a0e3]
0x504c: mov       r3, #0 [0030a0e3]
0x5050: ldr       sb, [r1, #8] [089091e5]
0x5054: mov       r7, r0 [0070a0e1]
0x5058: str       r6, [r1, #8] [086081e5]
0x505c: sub       r1, fp, #0x84 [84104be2]
0x5060: strd      r2, r3, [fp, #-0x34] [f4234be1]
0x5064: bl        #0x5064 [feffffeb] ; reloc=vfs_stat/type28
0x5068: ldr       ip, [pc, #0x24c] [4cc29fe5]
0x506c: subs      r8, r0, #0 [008050e2]
0x5070: beq       #0x50b0 [0e00000a]
0x5074: ldr       r3, [pc, #0x244] [44329fe5]
0x5078: mov       r0, #0x3e [3e00a0e3]
0x507c: mov       r1, r6 [0610a0e1]
0x5080: mov       r2, #1 [0120a0e3]
0x5084: str       ip, [sp] [00c08de5]
0x5088: stmib     sp, {r3, r7} [88008de9]
0x508c: ldr       r3, [pc, #0x230] [30329fe5]
0x5090: bl        #0x4a50 [6efeffeb]
0x5094: str       r6, [sp] [00608de5]
0x5098: str       r6, [sp, #4] [04608de5]
0x509c: mov       r0, #0x81 [8100a0e3]
0x50a0: ldr       r1, [pc, #0x220] [20129fe5]
0x50a4: mov       r2, r6 [0620a0e1]
0x50a8: mov       r3, r6 [0630a0e1]
0x50ac: b         #0x5110 [170000ea]
0x50b0: ldr       r0, [r4] [000094e5]
0x50b4: cmp       r0, #0 [000050e3]
0x50b8: ldreq     r3, [fp, #-0x64] [64301b05]
0x50bc: streq     r3, [r4] [00308405]
0x50c0: beq       #0x5118 [1400000a]
0x50c4: ldrd      r2, r3, [fp, #-0x64] [d4264be1]
0x50c8: mov       r1, #0 [0010a0e3]
0x50cc: cmp       r2, r0 [000052e1]
0x50d0: sbcs      lr, r3, r1 [01e0d3e0]
0x50d4: bge       #0x5118 [0f0000aa]
0x50d8: ldr       r3, [pc, #0x1e0] [e0319fe5]
0x50dc: mov       r0, #0x3e [3e00a0e3]
0x50e0: mov       r1, r8 [0810a0e1]
0x50e4: mov       r2, #1 [0120a0e3]
0x50e8: str       ip, [sp] [00c08de5]
0x50ec: str       r3, [sp, #4] [04308de5]
0x50f0: ldr       r3, [pc, #0x1d4] [d4319fe5]
0x50f4: bl        #0x4a50 [55feffeb]
0x50f8: ldr       r3, [fp, #-0x64] [64301be5]
0x50fc: ldr       r1, [pc, #0x1c4] [c4119fe5]
0x5100: mov       r0, #0x81 [8100a0e3]
0x5104: mov       r2, #1 [0120a0e3]
0x5108: stm       sp, {r3, r8} [08018de8]
0x510c: ldr       r3, [r4] [003094e5]
0x5110: bl        #0x5110 [feffffeb] ; reloc=backup_logrec/type28
0x5114: b         #0x5298 [5f0000ea]
0x5118: cmp       r5, #0 [000055e3]
0x511c: movne     r6, r5 [0560a011]
0x5120: bne       #0x5174 [1300001a]
0x5124: ldr       r0, [r4] [000094e5]
0x5128: bl        #0x5128 [feffffeb] ; reloc=vmalloc/type28
0x512c: subs      r6, r0, #0 [006050e2]
0x5130: bne       #0x5174 [0f00001a]
0x5134: ldr       r3, [pc, #0x180] [80319fe5]
0x5138: add       r0, r0, #0x3e [3e0080e2]
0x513c: mov       r1, r5 [0510a0e1]
0x5140: mov       r2, #1 [0120a0e3]
0x5144: str       r3, [sp] [00308de5]
0x5148: ldr       r3, [pc, #0x170] [70319fe5]
0x514c: str       r3, [sp, #4] [04308de5]
0x5150: ldr       r3, [pc, #0x178] [78319fe5]
0x5154: bl        #0x4a50 [3dfeffeb]
0x5158: str       r5, [sp] [00508de5]
0x515c: str       r5, [sp, #4] [04508de5]
0x5160: mov       r0, #0x81 [8100a0e3]
0x5164: ldr       r1, [pc, #0x15c] [5c119fe5]
0x5168: mov       r2, #2 [0220a0e3]
0x516c: mov       r3, r5 [0530a0e1]
0x5170: b         #0x5110 [e6ffffea]
0x5174: mov       r0, r7 [0700a0e1]
0x5178: ldr       r1, [pc, #0x154] [54119fe5]
0x517c: mov       r2, #0x1a4 [692fa0e3]
0x5180: bl        #0x5180 [feffffeb] ; reloc=filp_open/type28
0x5184: cmn       r0, #0x1000 [010a70e3]
0x5188: mov       sl, r0 [00a0a0e1]
0x518c: bls       #0x51d0 [0f00009a]
0x5190: ldr       r3, [pc, #0x124] [24319fe5]
0x5194: mov       r0, #0x3e [3e00a0e3]
0x5198: mov       r1, #0 [0010a0e3]
0x519c: mov       r2, #1 [0120a0e3]
0x51a0: str       r3, [sp] [00308de5]
0x51a4: ldr       r3, [pc, #0x114] [14319fe5]
0x51a8: stmib     sp, {r3, r7} [88008de9]
0x51ac: ldr       r3, [pc, #0x124] [24319fe5]
0x51b0: bl        #0x4a50 [26feffeb]
0x51b4: mov       r3, #0 [0030a0e3]
0x51b8: mov       r0, #0x81 [8100a0e3]
0x51bc: str       r3, [sp] [00308de5]
0x51c0: str       r3, [sp, #4] [04308de5]
0x51c4: mov       r2, #3 [0320a0e3]
0x51c8: ldr       r1, [pc, #0xf8] [f8109fe5]
0x51cc: b         #0x5254 [200000ea]
0x51d0: ldr       r2, [r4] [002094e5]
0x51d4: sub       r3, fp, #0x34 [34304be2]
0x51d8: mov       r1, r6 [0610a0e1]
0x51dc: bl        #0x51dc [feffffeb] ; reloc=vfs_read/type28
0x51e0: mov       r1, #0 [0010a0e3]
0x51e4: mov       r8, r0 [0080a0e1]
0x51e8: mov       r0, sl [0a00a0e1]
0x51ec: bl        #0x51ec [feffffeb] ; reloc=filp_close/type28
0x51f0: ldr       r2, [r4] [002094e5]
0x51f4: mov       r0, r8 [0800a0e1]
0x51f8: asr       r1, r0, #0x1f [c01fa0e1]
0x51fc: mov       r3, #0 [0030a0e3]
0x5200: cmp       r1, r3 [030051e1]
0x5204: cmpeq     r0, r2 [02005001]
0x5208: ldr       r1, [pc, #0xac] [ac109fe5]
0x520c: ldr       r2, [pc, #0xac] [ac209fe5]
0x5210: beq       #0x5264 [1300000a]
0x5214: ldr       r3, [fp, #-0x64] [64301be5]
0x5218: mov       r0, #0x3e [3e00a0e3]
0x521c: stm       sp, {r1, r2, r7, r8} [86018de8]
0x5220: mov       r1, #0 [0010a0e3]
0x5224: str       r3, [sp, #0x10] [10308de5]
0x5228: mov       r2, #1 [0120a0e3]
0x522c: ldr       r3, [pc, #0xa8] [a8309fe5]
0x5230: bl        #0x4a50 [06feffeb]
0x5234: ldr       r3, [fp, #-0x64] [64301be5]
0x5238: ldr       r1, [pc, #0x88] [88109fe5]
0x523c: mov       r0, #0x81 [8100a0e3]
0x5240: mov       r2, #4 [0420a0e3]
0x5244: str       r3, [sp] [00308de5]
0x5248: mov       r3, #0 [0030a0e3]
0x524c: str       r3, [sp, #4] [04308de5]
0x5250: mov       r3, r8 [0830a0e1]
0x5254: bl        #0x5254 [feffffeb] ; reloc=backup_logrec/type28
0x5258: cmp       r5, #0 [000055e3]
0x525c: bne       #0x5298 [0d00001a]
0x5260: b         #0x5290 [0a0000ea]
0x5264: mov       r0, sp [0d00a0e1]
0x5268: bic       r3, r0, #0x1fc0 [7f3dc0e3]
0x526c: mov       r0, #0x3e [3e00a0e3]
0x5270: bic       r3, r3, #0x3f [3f30c3e3]
0x5274: str       sb, [r3, #8] [089083e5]
0x5278: stm       sp, {r1, r2, r7} [86008de8]
0x527c: mov       r1, #0 [0010a0e3]
0x5280: mov       r2, #4 [0420a0e3]
0x5284: ldr       r3, [pc, #0x54] [54309fe5]
0x5288: bl        #0x4a50 [f0fdffeb]
0x528c: b         #0x52b0 [070000ea]
0x5290: mov       r0, r6 [0600a0e1]
0x5294: bl        #0x5294 [feffffeb] ; reloc=vfree/type28
0x5298: mov       r2, sp [0d20a0e1]
0x529c: mov       r6, #0 [0060a0e3]
0x52a0: bic       r3, r2, #0x1fc0 [7f3dc2e3]
0x52a4: str       r6, [r4] [006084e5]
0x52a8: bic       r3, r3, #0x3f [3f30c3e3]
0x52ac: str       sb, [r3, #8] [089083e5]
0x52b0: mov       r0, r6 [0600a0e1]
0x52b4: sub       sp, fp, #0x28 [28d04be2]
0x52b8: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x52bc: ldrdeq    r0, r1, [r0], -sp [dd070000] ; reloc=(unnamed)/type2
0x52c0: andeq     r0, r0, sl, ror r2 [7a020000] ; reloc=(unnamed)/type2
0x52c4: andeq     r0, r0, r0, ror #17 [e0080000] ; reloc=(unnamed)/type2
0x52c8: strdeq    r0, r1, [r0], -lr [fe080000] ; reloc=(unnamed)/type2
0x52cc: andeq     r0, r0, r3, lsl sb [13090000] ; reloc=(unnamed)/type2
0x52d0: andeq     r0, r0, ip, lsr #18 [2c090000] ; reloc=(unnamed)/type2
0x52d4: andseq    r1, r0, r0 [00101000]
0x52d8: andeq     r0, r0, r5, asr #15 [c5070000] ; reloc=(unnamed)/type2
0x52dc: andeq     r0, r0, r2, asr #18 [42090000] ; reloc=(unnamed)/type2
0x52e0: andeq     r0, r0, r6, ror #18 [66090000] ; reloc=(unnamed)/type2
~~~

#### backupfile_release_load_mem at 0x52e4 (20 bytes, ARM)

Calls:
- 0x52f0 -> 0x52f0 (vfree/type28).

Literal references:
- None decoded.

~~~asm
0x52e4: mov       ip, sp [0dc0a0e1]
0x52e8: push      {fp, ip, lr, pc} [00d82de9]
0x52ec: sub       fp, ip, #4 [04b04ce2]
0x52f0: bl        #0x52f0 [feffffeb] ; reloc=vfree/type28
0x52f4: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backupfile_get_file_datasize at 0x52f8 (172 bytes, ARM)

Calls:
- 0x532c -> 0x532c (vfs_stat/type28).
- 0x5364 -> 0x4a50 (no relocation).
- 0x5380 -> 0x5380 (backup_logrec/type28).

Literal references:
- 0x5344 -> 0x5394; word 000007dd; (unnamed)/type2.
- 0x5358 -> 0x5398; word 0000028f; (unnamed)/type2.
- 0x5360 -> 0x539c; word 000008e0; (unnamed)/type2.
- 0x536c -> 0x53a0; word 0000097b; (unnamed)/type2.

~~~asm
0x52f8: mov       ip, sp [0dc0a0e1]
0x52fc: push      {r4, r5, r6, r7, r8, fp, ip, lr, pc} [f0d92de9]
0x5300: sub       fp, ip, #4 [04b04ce2]
0x5304: sub       sp, sp, #0x64 [64d04de2]
0x5308: mov       r3, sp [0d30a0e1]
0x530c: mov       r5, r1 [0150a0e1]
0x5310: bic       r6, r3, #0x1fc0 [7f6dc3e3]
0x5314: mov       r4, #0 [0040a0e3]
0x5318: bic       r6, r6, #0x3f [3f60c6e3]
0x531c: sub       r1, fp, #0x74 [74104be2]
0x5320: mov       r8, r0 [0080a0e1]
0x5324: ldr       r7, [r6, #8] [087096e5]
0x5328: str       r4, [r6, #8] [084086e5]
0x532c: bl        #0x532c [feffffeb] ; reloc=vfs_stat/type28
0x5330: cmp       r0, #0 [000050e3]
0x5334: ldreq     r3, [fp, #-0x54] [54301b05]
0x5338: streq     r3, [r5] [00308505]
0x533c: streq     r7, [r6, #8] [08708605]
0x5340: beq       #0x538c [1100000a]
0x5344: ldr       r3, [pc, #0x48] [48309fe5]
0x5348: mov       r0, #0x3e [3e00a0e3]
0x534c: mov       r1, r4 [0410a0e1]
0x5350: mov       r2, #1 [0120a0e3]
0x5354: str       r3, [sp] [00308de5]
0x5358: ldr       r3, [pc, #0x38] [38309fe5]
0x535c: stmib     sp, {r3, r8} [08018de9]
0x5360: ldr       r3, [pc, #0x34] [34309fe5]
0x5364: bl        #0x4a50 [b9fdffeb]
0x5368: mov       r0, #0x81 [8100a0e3]
0x536c: ldr       r1, [pc, #0x2c] [2c109fe5]
0x5370: mov       r2, r4 [0420a0e1]
0x5374: mov       r3, r4 [0430a0e1]
0x5378: str       r4, [sp] [00408de5]
0x537c: str       r4, [sp, #4] [04408de5]
0x5380: bl        #0x5380 [feffffeb] ; reloc=backup_logrec/type28
0x5384: mvn       r0, #0 [0000e0e3]
0x5388: str       r4, [r5] [004085e5]
0x538c: sub       sp, fp, #0x20 [20d04be2]
0x5390: ldm       sp, {r4, r5, r6, r7, r8, fp, sp, pc} [f0a99de8]
0x5394: ldrdeq    r0, r1, [r0], -sp [dd070000] ; reloc=(unnamed)/type2
0x5398: andeq     r0, r0, pc, lsl #5 [8f020000] ; reloc=(unnamed)/type2
0x539c: andeq     r0, r0, r0, ror #17 [e0080000] ; reloc=(unnamed)/type2
0x53a0: andeq     r0, r0, fp, ror sb [7b090000] ; reloc=(unnamed)/type2
~~~

#### backupfile_init at 0x53a4 (224 bytes, ARM)

Calls:
- 0x53d4 -> 0x53d4 (backupfile_load_file/type28).
- 0x53e4 -> 0x53e4 (Data_GetCookie/type28).
- 0x5410 -> 0x5410 (arch_phys_to_cache/type28).
- 0x541c -> 0x541c (backupfile_release_load_mem/type28).
- 0x543c -> 0x543c (backupfile_load_file/type28).
- 0x5450 -> 0x5450 (Data_init/type28).
- 0x5464 -> 0x5464 (Data_GetCookie/type28).

Literal references:
- 0x53e8 -> 0x5480; word aaaaaaaa; no relocation.
- 0x5468 -> 0x5480; word aaaaaaaa; no relocation.

~~~asm
0x53a4: mov       ip, sp [0dc0a0e1]
0x53a8: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x53ac: sub       fp, ip, #4 [04b04ce2]
0x53b0: sub       sp, sp, #8 [08d04de2]
0x53b4: mov       r6, r1 [0160a0e1]
0x53b8: sub       r1, fp, #0x1c [1c104be2]
0x53bc: mov       r4, #0 [0040a0e3]
0x53c0: mov       r3, #0x100 [013ca0e3]
0x53c4: mov       r2, r4 [0420a0e1]
0x53c8: str       r3, [r1, #-8]! [083021e5]
0x53cc: str       r4, [fp, #-0x20] [20400be5]
0x53d0: mov       r5, r0 [0050a0e1]
0x53d4: bl        #0x53d4 [feffffeb] ; reloc=backupfile_load_file/type28
0x53d8: subs      r7, r0, #0 [007050e2]
0x53dc: moveq     r4, r7 [0740a001]
0x53e0: beq       #0x5474 [2300000a]
0x53e4: bl        #0x53e4 [feffffeb] ; reloc=Data_GetCookie/type28
0x53e8: ldr       r3, [pc, #0x90] [90309fe5]
0x53ec: cmp       r0, r3 [030050e1]
0x53f0: bne       #0x5474 [1f00001a]
0x53f4: ldrb      r2, [r7, #1] [0120d7e5]
0x53f8: ldrb      r3, [r7] [0030d7e5]
0x53fc: ldrb      r0, [r7, #3] [0300d7e5]
0x5400: orr       r3, r3, r2, lsl #8 [023483e1]
0x5404: ldrb      r2, [r7, #2] [0220d7e5]
0x5408: orr       r3, r3, r2, lsl #16 [023883e1]
0x540c: orr       r0, r3, r0, lsl #24 [000c83e1]
0x5410: bl        #0x5410 [feffffeb] ; reloc=arch_phys_to_cache/type28
0x5414: mov       r4, r0 [0040a0e1]
0x5418: mov       r0, r7 [0700a0e1]
0x541c: bl        #0x541c [feffffeb] ; reloc=backupfile_release_load_mem/type28
0x5420: cmp       r4, #0 [000054e3]
0x5424: beq       #0x5474 [1200000a]
0x5428: cmp       r6, #1 [010056e3]
0x542c: bne       #0x544c [0600001a]
0x5430: mov       r2, r4 [0420a0e1]
0x5434: mov       r0, r5 [0500a0e1]
0x5438: sub       r1, fp, #0x20 [20104be2]
0x543c: bl        #0x543c [feffffeb] ; reloc=backupfile_load_file/type28
0x5440: cmp       r0, #0 [000050e3]
0x5444: moveq     r4, r0 [0040a001]
0x5448: beq       #0x5474 [0900000a]
0x544c: mov       r0, r4 [0400a0e1]
0x5450: bl        #0x5450 [feffffeb] ; reloc=Data_init/type28
0x5454: cmp       r0, #0 [000050e3]
0x5458: movne     r4, #0 [0040a013]
0x545c: bne       #0x5474 [0400001a]
0x5460: mov       r0, r4 [0400a0e1]
0x5464: bl        #0x5464 [feffffeb] ; reloc=Data_GetCookie/type28
0x5468: ldr       r3, [pc, #0x10] [10309fe5]
0x546c: cmp       r0, r3 [030050e1]
0x5470: movne     r4, #0 [0040a013]
0x5474: mov       r0, r4 [0400a0e1]
0x5478: sub       sp, fp, #0x1c [1cd04be2]
0x547c: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x5480: bge       #0xfeaaff30 [aaaaaaaa]
~~~

#### backupfile_load at 0x5534 (76 bytes, ARM)

Calls:
- 0x5550 -> 0x5484 (no relocation).
- 0x5564 -> 0x5484 (no relocation).

Literal references:
- 0x5540 -> 0x557c; word 0000003c; (unnamed)/type2.

~~~asm
0x5534: mov       ip, sp [0dc0a0e1]
0x5538: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x553c: sub       fp, ip, #4 [04b04ce2]
0x5540: ldr       r4, [pc, #0x34] [34409fe5]
0x5544: mov       r5, r0 [0050a0e1]
0x5548: mov       r1, r5 [0510a0e1]
0x554c: ldr       r0, [r4, #0x80] [800094e5]
0x5550: bl        #0x5484 [cbffffeb]
0x5554: cmp       r0, #0 [000050e3]
0x5558: ldmeq     sp, {r4, r5, fp, sp, pc} [30a89d08]
0x555c: add       r0, r4, #0x40 [400084e2]
0x5560: mov       r1, r5 [0510a0e1]
0x5564: bl        #0x5484 [c6ffffeb]
0x5568: cmp       r0, #0 [000050e3]
0x556c: moveq     r3, #1 [0130a003]
0x5570: mvnne     r0, #4 [0400e013]
0x5574: streq     r3, [r4, #0x84] [84308405]
0x5578: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x557c: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
~~~

#### backupfile_writeCmp_check at 0x5580 (84 bytes, ARM)

Calls:
- 0x55a0 -> 0x55a0 (backupfile_load_file/type28).
- 0x55b0 -> 0x55b0 (Data_GetWriteComp/type28).
- 0x55c4 -> 0x55c4 (backupfile_release_load_mem/type28).

Literal references:
- None decoded.

~~~asm
0x5580: mov       ip, sp [0dc0a0e1]
0x5584: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x5588: sub       fp, ip, #4 [04b04ce2]
0x558c: sub       sp, sp, #8 [08d04de2]
0x5590: sub       r1, fp, #0x14 [14104be2]
0x5594: mov       r3, #0x100 [013ca0e3]
0x5598: mov       r2, #0 [0020a0e3]
0x559c: str       r3, [r1, #-4]! [043021e5]
0x55a0: bl        #0x55a0 [feffffeb] ; reloc=backupfile_load_file/type28
0x55a4: subs      r5, r0, #0 [005050e2]
0x55a8: mvneq     r4, #4 [0440e003]
0x55ac: beq       #0x55c8 [0500000a]
0x55b0: bl        #0x55b0 [feffffeb] ; reloc=Data_GetWriteComp/type28
0x55b4: cmp       r0, #1 [010050e3]
0x55b8: mov       r0, r5 [0500a0e1]
0x55bc: mvnne     r4, #4 [0440e013]
0x55c0: moveq     r4, #0 [0040a003]
0x55c4: bl        #0x55c4 [feffffeb] ; reloc=backupfile_release_load_mem/type28
0x55c8: mov       r0, r4 [0400a0e1]
0x55cc: sub       sp, fp, #0x14 [14d04be2]
0x55d0: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
~~~

#### backupfile_save_ID1 at 0x55d4 (312 bytes, ARM)

Calls:
- 0x55e8 -> 0x55e8 (Data_GetHeader/type28).
- 0x5614 -> 0x5614 (backupfile_load_file/type28).
- 0x563c -> 0x563c (backup_logrec/type28).
- 0x5644 -> 0x5644 (Data_GetChecksum/type28).
- 0x5650 -> 0x5650 (Data_GetID1/type28).
- 0x5664 -> 0x5664 (Data_ClearID1/type28).
- 0x566c -> 0x566c (Data_ClearID1/type28).
- 0x5684 -> 0x5684 (Data_SetID1/type28).
- 0x568c -> 0x568c (Data_SetID1/type28).
- 0x56a0 -> 0x56a0 (Data_SetChecksum/type28).
- 0x56c4 -> 0x4b60 (no relocation).
- 0x56e4 -> 0x4b60 (no relocation).
- 0x56f0 -> 0x56f0 (backupfile_release_load_mem/type28).

Literal references:
- 0x5600 -> 0x5700; word 0000003c; (unnamed)/type2.
- 0x5624 -> 0x5704; word 000009cb; (unnamed)/type2.
- 0x56a4 -> 0x5700; word 0000003c; (unnamed)/type2.
- 0x56b8 -> 0x5708; word 00101041; no relocation.
- 0x56d0 -> 0x5700; word 0000003c; (unnamed)/type2.
- 0x56d8 -> 0x5708; word 00101041; no relocation.

~~~asm
0x55d4: mov       ip, sp [0dc0a0e1]
0x55d8: push      {r4, r5, r6, r7, r8, fp, ip, lr, pc} [f0d92de9]
0x55dc: sub       fp, ip, #4 [04b04ce2]
0x55e0: sub       sp, sp, #0x14 [14d04de2]
0x55e4: mov       r6, r0 [0060a0e1]
0x55e8: bl        #0x55e8 [feffffeb] ; reloc=Data_GetHeader/type28
0x55ec: mov       r3, #0x100 [013ca0e3]
0x55f0: str       r3, [fp, #-0x28] [28300be5]
0x55f4: sub       r1, fp, #0x28 [28104be2]
0x55f8: mov       r2, #0 [0020a0e3]
0x55fc: mov       r5, r0 [0050a0e1]
0x5600: ldr       r0, [pc, #0xf8] [f8009fe5]
0x5604: ldr       r3, [r0, #0x84] [843090e5]
0x5608: cmp       r3, #0 [000053e3]
0x560c: addne     r0, r0, #0x40 [40008012]
0x5610: ldreq     r0, [r0, #0x80] [80009005]
0x5614: bl        #0x5614 [feffffeb] ; reloc=backupfile_load_file/type28
0x5618: subs      r4, r0, #0 [004050e2]
0x561c: bne       #0x5644 [0800001a]
0x5620: add       r0, r0, #0x81 [810080e2]
0x5624: ldr       r1, [pc, #0xd8] [d8109fe5]
0x5628: mov       r2, r4 [0420a0e1]
0x562c: mov       r3, r4 [0430a0e1]
0x5630: str       r4, [sp] [00408de5]
0x5634: mvn       r5, #4 [0450e0e3]
0x5638: str       r4, [sp, #4] [04408de5]
0x563c: bl        #0x563c [feffffeb] ; reloc=backup_logrec/type28
0x5640: b         #0x56f4 [2b0000ea]
0x5644: bl        #0x5644 [feffffeb] ; reloc=Data_GetChecksum/type28
0x5648: mov       r8, r0 [0080a0e1]
0x564c: mov       r0, r4 [0400a0e1]
0x5650: bl        #0x5650 [feffffeb] ; reloc=Data_GetID1/type28
0x5654: cmp       r6, #0 [000056e3]
0x5658: mov       r7, r0 [0070a0e1]
0x565c: bne       #0x5674 [0400001a]
0x5660: mov       r0, r5 [0500a0e1]
0x5664: bl        #0x5664 [feffffeb] ; reloc=Data_ClearID1/type28
0x5668: mov       r0, r4 [0400a0e1]
0x566c: bl        #0x566c [feffffeb] ; reloc=Data_ClearID1/type28
0x5670: b         #0x5690 [060000ea]
0x5674: cmp       r6, #1 [010056e3]
0x5678: movne     r3, r0 [0030a011]
0x567c: bne       #0x5694 [0400001a]
0x5680: mov       r0, r5 [0500a0e1]
0x5684: bl        #0x5684 [feffffeb] ; reloc=Data_SetID1/type28
0x5688: mov       r0, r4 [0400a0e1]
0x568c: bl        #0x568c [feffffeb] ; reloc=Data_SetID1/type28
0x5690: mov       r3, r0 [0030a0e1]
0x5694: rsb       r7, r7, r8 [087067e0]
0x5698: mov       r0, r4 [0400a0e1]
0x569c: add       r1, r7, r3 [031087e0]
0x56a0: bl        #0x56a0 [feffffeb] ; reloc=Data_SetChecksum/type28
0x56a4: ldr       r0, [pc, #0x54] [54009fe5]
0x56a8: ldr       r3, [r0, #0x84] [843090e5]
0x56ac: cmp       r3, #0 [000053e3]
0x56b0: bne       #0x56d0 [0600001a]
0x56b4: add       r0, r0, #0x40 [400080e2]
0x56b8: ldr       r1, [pc, #0x48] [48109fe5]
0x56bc: mov       r2, r4 [0420a0e1]
0x56c0: ldr       r3, [fp, #-0x28] [28301be5]
0x56c4: bl        #0x4b60 [25fdffeb]
0x56c8: subs      r5, r0, #0 [005050e2]
0x56cc: bne       #0x56ec [0600001a]
0x56d0: ldr       r3, [pc, #0x28] [28309fe5]
0x56d4: mov       r2, r4 [0420a0e1]
0x56d8: ldr       r1, [pc, #0x28] [28109fe5]
0x56dc: ldr       r0, [r3, #0x80] [800093e5]
0x56e0: ldr       r3, [fp, #-0x28] [28301be5]
0x56e4: bl        #0x4b60 [1dfdffeb]
0x56e8: mov       r5, r0 [0050a0e1]
0x56ec: mov       r0, r4 [0400a0e1]
0x56f0: bl        #0x56f0 [feffffeb] ; reloc=backupfile_release_load_mem/type28
0x56f4: mov       r0, r5 [0500a0e1]
0x56f8: sub       sp, fp, #0x20 [20d04be2]
0x56fc: ldm       sp, {r4, r5, r6, r7, r8, fp, sp, pc} [f0a99de8]
0x5700: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
0x5704: andeq     r0, r0, fp, asr #19 [cb090000] ; reloc=(unnamed)/type2
0x5708: andseq    r1, r0, r1, asr #32 [41101000]
~~~

#### backupfile_save at 0x570c (424 bytes, ARM)

Calls:
- 0x571c -> 0x571c (Data_GetHeader/type28).
- 0x5724 -> 0x5724 (Data_GetHeaderSize/type28).
- 0x572c -> 0x572c (wbi_drop/type28).
- 0x573c -> 0x573c (printk/type28).
- 0x5748 -> 0x5748 (__bug/type28).
- 0x5774 -> 0x5774 (Data_CheckOut/type28).
- 0x5788 -> 0x4b60 (no relocation).
- 0x5798 -> 0x5798 (Data_CheckIn/type28).
- 0x57a4 -> 0x57a4 (Data_CalChecksum/type28).
- 0x57b0 -> 0x57b0 (Data_SetChecksum/type28).
- 0x57c4 -> 0x4b60 (no relocation).
- 0x57d8 -> 0x57d8 (Data_CheckOut/type28).
- 0x57f4 -> 0x4b60 (no relocation).
- 0x5804 -> 0x5804 (Data_CheckIn/type28).
- 0x5810 -> 0x5810 (Data_CalChecksum/type28).
- 0x581c -> 0x581c (Data_SetChecksum/type28).
- 0x5830 -> 0x4b60 (no relocation).
- 0x5850 -> 0x5850 (backupfile_load_file/type28).
- 0x5860 -> 0x5860 (Data_GetCookie/type28).
- 0x5874 -> 0x5874 (backupfile_release_load_mem/type28).

Literal references:
- 0x5738 -> 0x589c; word 000009df; (unnamed)/type2.
- 0x5740 -> 0x58a0; word 000009f1; (unnamed)/type2.
- 0x574c -> 0x58a4; word 00000000; Backup_bin_start/type2.
- 0x575c -> 0x58a8; word 0000003c; (unnamed)/type2.
- 0x576c -> 0x58ac; word 00000000; Backup_bin_size/type2.
- 0x577c -> 0x58b0; word 00101041; no relocation.
- 0x57b8 -> 0x58b0; word 00101041; no relocation.
- 0x57d4 -> 0x58a8; word 0000003c; (unnamed)/type2.
- 0x57dc -> 0x58ac; word 00000000; Backup_bin_size/type2.
- 0x57e0 -> 0x58a4; word 00000000; Backup_bin_start/type2.
- 0x57e8 -> 0x58b0; word 00101041; no relocation.
- 0x582c -> 0x58b0; word 00101041; no relocation.

~~~asm
0x570c: mov       ip, sp [0dc0a0e1]
0x5710: push      {r4, r5, r6, r7, r8, fp, ip, lr, pc} [f0d92de9]
0x5714: sub       fp, ip, #4 [04b04ce2]
0x5718: sub       sp, sp, #0xc [0cd04de2]
0x571c: bl        #0x571c [feffffeb] ; reloc=Data_GetHeader/type28
0x5720: mov       r4, r0 [0040a0e1]
0x5724: bl        #0x5724 [feffffeb] ; reloc=Data_GetHeaderSize/type28
0x5728: mov       r7, r0 [0070a0e1]
0x572c: bl        #0x572c [feffffeb] ; reloc=wbi_drop/type28
0x5730: cmp       r0, #0 [000050e3]
0x5734: beq       #0x574c [0400000a]
0x5738: ldr       r0, [pc, #0x15c] [5c019fe5]
0x573c: bl        #0x573c [feffffeb] ; reloc=printk/type28
0x5740: ldr       r0, [pc, #0x158] [58019fe5]
0x5744: movw      r1, #0x229 [291200e3]
0x5748: bl        #0x5748 [feffffeb] ; reloc=__bug/type28
0x574c: ldr       r8, [pc, #0x150] [50819fe5]
0x5750: ldr       r6, [r8] [006098e5]
0x5754: cmp       r6, #0 [000056e3]
0x5758: beq       #0x5884 [4900000a]
0x575c: ldr       r5, [pc, #0x144] [44519fe5]
0x5760: ldr       r3, [r5, #0x84] [843095e5]
0x5764: cmp       r3, #0 [000053e3]
0x5768: bne       #0x57d0 [1800001a]
0x576c: ldr       r6, [pc, #0x138] [38619fe5]
0x5770: mov       r0, r4 [0400a0e1]
0x5774: bl        #0x5774 [feffffeb] ; reloc=Data_CheckOut/type28
0x5778: add       r0, r5, #0x40 [400085e2]
0x577c: ldr       r1, [pc, #0x12c] [2c119fe5]
0x5780: ldr       r2, [r8] [002098e5]
0x5784: ldr       r3, [r6] [003096e5]
0x5788: bl        #0x4b60 [f4fcffeb]
0x578c: cmp       r0, #0 [000050e3]
0x5790: bne       #0x588c [3d00001a]
0x5794: mov       r0, r4 [0400a0e1]
0x5798: bl        #0x5798 [feffffeb] ; reloc=Data_CheckIn/type28
0x579c: ldr       r1, [r6] [001096e5]
0x57a0: mov       r0, r4 [0400a0e1]
0x57a4: bl        #0x57a4 [feffffeb] ; reloc=Data_CalChecksum/type28
0x57a8: mov       r1, r0 [0010a0e1]
0x57ac: mov       r0, r4 [0400a0e1]
0x57b0: bl        #0x57b0 [feffffeb] ; reloc=Data_SetChecksum/type28
0x57b4: add       r0, r5, #0x40 [400085e2]
0x57b8: ldr       r1, [pc, #0xf0] [f0109fe5]
0x57bc: mov       r2, r4 [0420a0e1]
0x57c0: mov       r3, r7 [0730a0e1]
0x57c4: bl        #0x4b60 [e5fcffeb]
0x57c8: subs      r6, r0, #0 [006050e2]
0x57cc: bne       #0x5884 [2c00001a]
0x57d0: mov       r0, r4 [0400a0e1]
0x57d4: ldr       r5, [pc, #0xcc] [cc509fe5]
0x57d8: bl        #0x57d8 [feffffeb] ; reloc=Data_CheckOut/type28
0x57dc: ldr       r6, [pc, #0xc8] [c8609fe5]
0x57e0: ldr       r3, [pc, #0xbc] [bc309fe5]
0x57e4: ldr       r0, [r5, #0x80] [800095e5]
0x57e8: ldr       r1, [pc, #0xc0] [c0109fe5]
0x57ec: ldr       r2, [r3] [002093e5]
0x57f0: ldr       r3, [r6] [003096e5]
0x57f4: bl        #0x4b60 [d9fcffeb]
0x57f8: cmp       r0, #0 [000050e3]
0x57fc: bne       #0x588c [2200001a]
0x5800: mov       r0, r4 [0400a0e1]
0x5804: bl        #0x5804 [feffffeb] ; reloc=Data_CheckIn/type28
0x5808: mov       r0, r4 [0400a0e1]
0x580c: ldr       r1, [r6] [001096e5]
0x5810: bl        #0x5810 [feffffeb] ; reloc=Data_CalChecksum/type28
0x5814: mov       r1, r0 [0010a0e1]
0x5818: mov       r0, r4 [0400a0e1]
0x581c: bl        #0x581c [feffffeb] ; reloc=Data_SetChecksum/type28
0x5820: mov       r2, r4 [0420a0e1]
0x5824: ldr       r0, [r5, #0x80] [800095e5]
0x5828: mov       r3, r7 [0730a0e1]
0x582c: ldr       r1, [pc, #0x7c] [7c109fe5]
0x5830: bl        #0x4b60 [cafcffeb]
0x5834: subs      r4, r0, #0 [004050e2]
0x5838: bne       #0x5890 [1400001a]
0x583c: sub       r1, fp, #0x24 [24104be2]
0x5840: mov       r3, #0x100 [013ca0e3]
0x5844: mov       r2, r4 [0420a0e1]
0x5848: ldr       r0, [r5, #0x80] [800095e5]
0x584c: str       r3, [r1, #-4]! [043021e5]
0x5850: bl        #0x5850 [feffffeb] ; reloc=backupfile_load_file/type28
0x5854: subs      r7, r0, #0 [007050e2]
0x5858: moveq     r4, r7 [0740a001]
0x585c: beq       #0x5890 [0b00000a]
0x5860: bl        #0x5860 [feffffeb] ; reloc=Data_GetCookie/type28
0x5864: cmp       r0, #0 [000050e3]
0x5868: mov       r0, r7 [0700a0e1]
0x586c: mvneq     r6, #4 [0460e003]
0x5870: movne     r6, #0 [0060a013]
0x5874: bl        #0x5874 [feffffeb] ; reloc=backupfile_release_load_mem/type28
0x5878: cmp       r6, #0 [000056e3]
0x587c: bne       #0x5890 [0300001a]
0x5880: str       r6, [r5, #0x84] [846085e5]
0x5884: mov       r4, r6 [0640a0e1]
0x5888: b         #0x5890 [000000ea]
0x588c: mov       r4, r0 [0040a0e1]
0x5890: mov       r0, r4 [0400a0e1]
0x5894: sub       sp, fp, #0x20 [20d04be2]
0x5898: ldm       sp, {r4, r5, r6, r7, r8, fp, sp, pc} [f0a99de8]
0x589c: ldrdeq    r0, r1, [r0], -pc [df090000] ; reloc=(unnamed)/type2
0x58a0: strdeq    r0, r1, [r0], -r1 [f1090000] ; reloc=(unnamed)/type2
0x58a4: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_start/type2
0x58a8: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
0x58ac: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_size/type2
0x58b0: andseq    r1, r0, r1, asr #32 [41101000]
~~~

#### backupfile_save_file at 0x58b4 (1008 bytes, ARM)

Calls:
- 0x58d0 -> 0x58d0 (Data_GetHeader/type28).
- 0x58d8 -> 0x58d8 (Data_GetHeaderSize/type28).
- 0x58e4 -> 0x58e4 (Data_GetID1/type28).
- 0x58ec -> 0x58ec (wbi_drop/type28).
- 0x58fc -> 0x58fc (printk/type28).
- 0x5910 -> 0x5910 (__bug/type28).
- 0x5968 -> 0x4a50 (no relocation).
- 0x5980 -> 0x5980 (backup_logrec/type28).
- 0x59b4 -> 0x59b4 (Data_CheckOut/type28).
- 0x59d8 -> 0x4b60 (no relocation).
- 0x5a08 -> 0x4a50 (no relocation).
- 0x5a2c -> 0x5a2c (Data_CheckIn/type28).
- 0x5a34 -> 0x5a34 (Data_SetWriteComp/type28).
- 0x5a44 -> 0x5a44 (Data_SetID1/type28).
- 0x5a50 -> 0x5a50 (Data_CalChecksum/type28).
- 0x5a5c -> 0x5a5c (Data_SetChecksum/type28).
- 0x5a70 -> 0x4b60 (no relocation).
- 0x5a9c -> 0x4a50 (no relocation).
- 0x5ac0 -> 0x5ac0 (backup_logrec/type28).
- 0x5b10 -> 0x4a50 (no relocation).
- 0x5b44 -> 0x5b44 (Data_CheckOut/type28).
- 0x5b68 -> 0x4b60 (no relocation).
- 0x5b98 -> 0x4a50 (no relocation).
- 0x5bbc -> 0x5bbc (Data_CheckIn/type28).
- 0x5bc4 -> 0x5bc4 (Data_SetWriteComp/type28).
- 0x5bd4 -> 0x5bd4 (Data_SetID1/type28).
- 0x5be0 -> 0x5be0 (Data_CalChecksum/type28).
- 0x5bec -> 0x5bec (Data_SetChecksum/type28).
- 0x5c00 -> 0x4b60 (no relocation).
- 0x5c2c -> 0x4a50 (no relocation).
- 0x5c4c -> 0x5c4c (backup_logrec/type28).

Literal references:
- 0x58f8 -> 0x5c70; word 000009df; (unnamed)/type2.
- 0x5908 -> 0x5c74; word 000009f1; (unnamed)/type2.
- 0x5928 -> 0x5c78; word 00000a60; (unnamed)/type2.
- 0x5948 -> 0x5c7c; word 000007dd; (unnamed)/type2.
- 0x595c -> 0x5c80; word 000002c7; (unnamed)/type2.
- 0x5964 -> 0x5c84; word 00000a75; (unnamed)/type2.
- 0x596c -> 0x5c78; word 00000a60; (unnamed)/type2.
- 0x5994 -> 0x5c88; word 0000003c; (unnamed)/type2.
- 0x59b8 -> 0x5c8c; word 00000000; Backup_bin_size/type2.
- 0x59d0 -> 0x5c90; word 00101041; no relocation.
- 0x59d4 -> 0x5c94; word 00101241; no relocation.
- 0x59e8 -> 0x5c7c; word 000007dd; (unnamed)/type2.
- 0x59fc -> 0x5c80; word 000002c7; (unnamed)/type2.
- 0x5a04 -> 0x5c98; word 00000a95; (unnamed)/type2.
- 0x5a20 -> 0x5c78; word 00000a60; (unnamed)/type2.
- 0x5a64 -> 0x5c90; word 00101041; no relocation.
- 0x5a7c -> 0x5c7c; word 000007dd; (unnamed)/type2.
- 0x5a90 -> 0x5c80; word 000002c7; (unnamed)/type2.
- 0x5a98 -> 0x5c98; word 00000a95; (unnamed)/type2.
- 0x5aa0 -> 0x5c78; word 00000a60; (unnamed)/type2.
- 0x5ae4 -> 0x5c88; word 0000003c; (unnamed)/type2.
- 0x5af0 -> 0x5c7c; word 000007dd; (unnamed)/type2.
- 0x5b04 -> 0x5c80; word 000002c7; (unnamed)/type2.
- 0x5b0c -> 0x5c9c; word 00000ab9; (unnamed)/type2.
- 0x5b14 -> 0x5c78; word 00000a60; (unnamed)/type2.
- 0x5b34 -> 0x5c88; word 0000003c; (unnamed)/type2.
- 0x5b3c -> 0x5ca0; word 0000007c; (unnamed)/type2.
- 0x5b48 -> 0x5c8c; word 00000000; Backup_bin_size/type2.
- 0x5b60 -> 0x5c90; word 00101041; no relocation.
- 0x5b64 -> 0x5c94; word 00101241; no relocation.
- 0x5b78 -> 0x5c7c; word 000007dd; (unnamed)/type2.
- 0x5b8c -> 0x5c80; word 000002c7; (unnamed)/type2.
- 0x5b94 -> 0x5c98; word 00000a95; (unnamed)/type2.
- 0x5bb0 -> 0x5c78; word 00000a60; (unnamed)/type2.
- 0x5bf4 -> 0x5c90; word 00101041; no relocation.
- 0x5c0c -> 0x5c7c; word 000007dd; (unnamed)/type2.
- 0x5c20 -> 0x5c80; word 000002c7; (unnamed)/type2.
- 0x5c28 -> 0x5c98; word 00000a95; (unnamed)/type2.
- 0x5c3c -> 0x5c78; word 00000a60; (unnamed)/type2.
- 0x5c5c -> 0x5c88; word 0000003c; (unnamed)/type2.

~~~asm
0x58b4: mov       ip, sp [0dc0a0e1]
0x58b8: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x58bc: sub       fp, ip, #4 [04b04ce2]
0x58c0: sub       sp, sp, #0x14 [14d04de2]
0x58c4: mov       r4, r1 [0140a0e1]
0x58c8: mov       r5, r2 [0250a0e1]
0x58cc: mov       r6, r0 [0060a0e1]
0x58d0: bl        #0x58d0 [feffffeb] ; reloc=Data_GetHeader/type28
0x58d4: mov       r8, r0 [0080a0e1]
0x58d8: bl        #0x58d8 [feffffeb] ; reloc=Data_GetHeaderSize/type28
0x58dc: mov       r7, r0 [0070a0e1]
0x58e0: mov       r0, r8 [0800a0e1]
0x58e4: bl        #0x58e4 [feffffeb] ; reloc=Data_GetID1/type28
0x58e8: mov       sb, r0 [0090a0e1]
0x58ec: bl        #0x58ec [feffffeb] ; reloc=wbi_drop/type28
0x58f0: subs      r8, r0, #0 [008050e2]
0x58f4: beq       #0x5930 [0d00000a]
0x58f8: ldr       r0, [pc, #0x370] [70039fe5]
0x58fc: bl        #0x58fc [feffffeb] ; reloc=printk/type28
0x5900: tst       r6, #0x80 [800016e3]
0x5904: beq       #0x5914 [0200000a]
0x5908: ldr       r0, [pc, #0x364] [64039fe5]
0x590c: movw      r1, #0x266 [661200e3]
0x5910: bl        #0x5910 [feffffeb] ; reloc=__bug/type28
0x5914: mov       r3, #0 [0030a0e3]
0x5918: mov       r0, #0x81 [8100a0e3]
0x591c: str       r3, [sp] [00308de5]
0x5920: mov       r2, #0xff [ff20a0e3]
0x5924: str       r3, [sp, #4] [04308de5]
0x5928: ldr       r1, [pc, #0x348] [48139fe5]
0x592c: b         #0x5b2c [7e0000ea]
0x5930: rsbs      r3, r4, #1 [013074e2]
0x5934: movlo     r3, #0 [0030a033]
0x5938: cmp       r5, r7 [070055e1]
0x593c: orrlo     r3, r3, #1 [01308333]
0x5940: cmp       r3, #0 [000053e3]
0x5944: beq       #0x598c [1000000a]
0x5948: ldr       r3, [pc, #0x32c] [2c339fe5]
0x594c: mov       r0, #0x3e [3e00a0e3]
0x5950: mov       r1, r8 [0810a0e1]
0x5954: mov       r2, #1 [0120a0e3]
0x5958: str       r3, [sp] [00308de5]
0x595c: ldr       r3, [pc, #0x31c] [1c339fe5]
0x5960: stmib     sp, {r3, r5, r7} [a8008de9]
0x5964: ldr       r3, [pc, #0x318] [18339fe5]
0x5968: bl        #0x4a50 [38fcffeb]
0x596c: ldr       r1, [pc, #0x304] [04139fe5]
0x5970: mov       r0, #0x81 [8100a0e3]
0x5974: mov       r2, #1 [0120a0e3]
0x5978: mov       r3, r5 [0530a0e1]
0x597c: stm       sp, {r7, r8} [80018de8]
0x5980: bl        #0x5980 [feffffeb] ; reloc=backup_logrec/type28
0x5984: mvn       r8, #4 [0480e0e3]
0x5988: b         #0x5c64 [b50000ea]
0x598c: ands      r6, r6, #0x7f [7f6016e2]
0x5990: bne       #0x5ac8 [4c00001a]
0x5994: ldr       r8, [pc, #0x2ec] [ec829fe5]
0x5998: mov       r0, r4 [0400a0e1]
0x599c: ldr       r3, [r8, #0x84] [843098e5]
0x59a0: cmp       r3, #0 [000053e3]
0x59a4: addeq     r8, r8, #0x40 [40808802]
0x59a8: movne     r6, #3 [0360a013]
0x59ac: ldrne     r8, [r8, #0x80] [80809815]
0x59b0: moveq     r6, #2 [0260a003]
0x59b4: bl        #0x59b4 [feffffeb] ; reloc=Data_CheckOut/type28
0x59b8: ldr       r3, [pc, #0x2cc] [cc329fe5]
0x59bc: mov       r0, r8 [0800a0e1]
0x59c0: mov       r2, r4 [0420a0e1]
0x59c4: ldr       r3, [r3] [003093e5]
0x59c8: cmp       r5, r3 [030055e1]
0x59cc: mov       r3, r5 [0530a0e1]
0x59d0: ldreq     r1, [pc, #0x2b8] [b8129f05]
0x59d4: ldrne     r1, [pc, #0x2b8] [b8129f15]
0x59d8: bl        #0x4b60 [60fcffeb]
0x59dc: cmp       r0, #0 [000050e3]
0x59e0: mov       sl, r0 [00a0a0e1]
0x59e4: beq       #0x5a28 [0f00000a]
0x59e8: ldr       r3, [pc, #0x28c] [8c329fe5]
0x59ec: mov       r0, #0x3e [3e00a0e3]
0x59f0: mov       r1, #0 [0010a0e3]
0x59f4: mov       r2, #1 [0120a0e3]
0x59f8: str       r3, [sp] [00308de5]
0x59fc: ldr       r3, [pc, #0x27c] [7c329fe5]
0x5a00: stmib     sp, {r3, r4, r5} [38008de9]
0x5a04: ldr       r3, [pc, #0x28c] [8c329fe5]
0x5a08: bl        #0x4a50 [10fcffeb]
0x5a0c: mov       r3, #0 [0030a0e3]
0x5a10: mov       r0, #0x81 [8100a0e3]
0x5a14: str       r3, [sp] [00308de5]
0x5a18: str       r3, [sp, #4] [04308de5]
0x5a1c: mov       r2, #2 [0220a0e3]
0x5a20: ldr       r1, [pc, #0x250] [50129fe5]
0x5a24: b         #0x5ab8 [230000ea]
0x5a28: mov       r0, r4 [0400a0e1]
0x5a2c: bl        #0x5a2c [feffffeb] ; reloc=Data_CheckIn/type28
0x5a30: mov       r0, r4 [0400a0e1]
0x5a34: bl        #0x5a34 [feffffeb] ; reloc=Data_SetWriteComp/type28
0x5a38: cmp       sb, #1 [010059e3]
0x5a3c: bne       #0x5a48 [0100001a]
0x5a40: mov       r0, r4 [0400a0e1]
0x5a44: bl        #0x5a44 [feffffeb] ; reloc=Data_SetID1/type28
0x5a48: mov       r1, r5 [0510a0e1]
0x5a4c: mov       r0, r4 [0400a0e1]
0x5a50: bl        #0x5a50 [feffffeb] ; reloc=Data_CalChecksum/type28
0x5a54: mov       r1, r0 [0010a0e1]
0x5a58: mov       r0, r4 [0400a0e1]
0x5a5c: bl        #0x5a5c [feffffeb] ; reloc=Data_SetChecksum/type28
0x5a60: mov       r0, r8 [0800a0e1]
0x5a64: ldr       r1, [pc, #0x224] [24129fe5]
0x5a68: mov       r2, r4 [0420a0e1]
0x5a6c: mov       r3, r7 [0730a0e1]
0x5a70: bl        #0x4b60 [3afcffeb]
0x5a74: subs      sl, r0, #0 [00a050e2]
0x5a78: beq       #0x5ac8 [1200000a]
0x5a7c: ldr       r3, [pc, #0x1f8] [f8319fe5]
0x5a80: mov       r0, #0x3e [3e00a0e3]
0x5a84: mov       r1, #0 [0010a0e3]
0x5a88: mov       r2, #1 [0120a0e3]
0x5a8c: str       r3, [sp] [00308de5]
0x5a90: ldr       r3, [pc, #0x1e8] [e8319fe5]
0x5a94: stmib     sp, {r3, r4, r5} [38008de9]
0x5a98: ldr       r3, [pc, #0x1f8] [f8319fe5]
0x5a9c: bl        #0x4a50 [ebfbffeb]
0x5aa0: ldr       r1, [pc, #0x1d0] [d0119fe5]
0x5aa4: mov       r0, #0x81 [8100a0e3]
0x5aa8: mov       r2, #3 [0320a0e3]
0x5aac: mov       r3, #0 [0030a0e3]
0x5ab0: str       r7, [sp] [00708de5]
0x5ab4: str       r3, [sp, #4] [04308de5]
0x5ab8: mov       r3, r5 [0530a0e1]
0x5abc: mov       r8, sl [0a80a0e1]
0x5ac0: bl        #0x5ac0 [feffffeb] ; reloc=backup_logrec/type28
0x5ac4: b         #0x5c64 [660000ea]
0x5ac8: cmp       r6, #2 [020056e3]
0x5acc: beq       #0x5ae4 [0400000a]
0x5ad0: cmp       r6, #3 [030056e3]
0x5ad4: beq       #0x5b3c [1800000a]
0x5ad8: cmp       r6, #1 [010056e3]
0x5adc: bne       #0x5af0 [0300001a]
0x5ae0: b         #0x5b34 [130000ea]
0x5ae4: ldr       r3, [pc, #0x19c] [9c319fe5]
0x5ae8: ldr       r8, [r3, #0x80] [808093e5]
0x5aec: b         #0x5b40 [130000ea]
0x5af0: ldr       r3, [pc, #0x184] [84319fe5]
0x5af4: mov       r0, #0x3e [3e00a0e3]
0x5af8: mov       r1, #0 [0010a0e3]
0x5afc: mov       r2, #1 [0120a0e3]
0x5b00: str       r3, [sp] [00308de5]
0x5b04: ldr       r3, [pc, #0x174] [74319fe5]
0x5b08: stmib     sp, {r3, r6} [48008de9]
0x5b0c: ldr       r3, [pc, #0x188] [88319fe5]
0x5b10: bl        #0x4a50 [cefbffeb]
0x5b14: ldr       r1, [pc, #0x15c] [5c119fe5]
0x5b18: mov       r0, #0x81 [8100a0e3]
0x5b1c: mov       r2, #4 [0420a0e3]
0x5b20: mov       r3, #0 [0030a0e3]
0x5b24: str       r3, [sp] [00308de5]
0x5b28: str       r3, [sp, #4] [04308de5]
0x5b2c: mov       r3, r6 [0630a0e1]
0x5b30: b         #0x5980 [92ffffea]
0x5b34: ldr       r8, [pc, #0x14c] [4c819fe5]
0x5b38: b         #0x5b40 [000000ea]
0x5b3c: ldr       r8, [pc, #0x15c] [5c819fe5]
0x5b40: mov       r0, r4 [0400a0e1]
0x5b44: bl        #0x5b44 [feffffeb] ; reloc=Data_CheckOut/type28
0x5b48: ldr       r3, [pc, #0x13c] [3c319fe5]
0x5b4c: mov       r0, r8 [0800a0e1]
0x5b50: mov       r2, r4 [0420a0e1]
0x5b54: ldr       r3, [r3] [003093e5]
0x5b58: cmp       r5, r3 [030055e1]
0x5b5c: mov       r3, r5 [0530a0e1]
0x5b60: ldreq     r1, [pc, #0x128] [28119f05]
0x5b64: ldrne     r1, [pc, #0x128] [28119f15]
0x5b68: bl        #0x4b60 [fcfbffeb]
0x5b6c: cmp       r0, #0 [000050e3]
0x5b70: mov       sl, r0 [00a0a0e1]
0x5b74: beq       #0x5bb8 [0f00000a]
0x5b78: ldr       r3, [pc, #0xfc] [fc309fe5]
0x5b7c: mov       r0, #0x3e [3e00a0e3]
0x5b80: mov       r1, #0 [0010a0e3]
0x5b84: mov       r2, #1 [0120a0e3]
0x5b88: str       r3, [sp] [00308de5]
0x5b8c: ldr       r3, [pc, #0xec] [ec309fe5]
0x5b90: stmib     sp, {r3, r4, r5} [38008de9]
0x5b94: ldr       r3, [pc, #0xfc] [fc309fe5]
0x5b98: bl        #0x4a50 [acfbffeb]
0x5b9c: mov       r3, #0 [0030a0e3]
0x5ba0: mov       r0, #0x81 [8100a0e3]
0x5ba4: str       r3, [sp] [00308de5]
0x5ba8: str       r3, [sp, #4] [04308de5]
0x5bac: mov       r2, #5 [0520a0e3]
0x5bb0: ldr       r1, [pc, #0xc0] [c0109fe5]
0x5bb4: b         #0x5ab8 [bfffffea]
0x5bb8: mov       r0, r4 [0400a0e1]
0x5bbc: bl        #0x5bbc [feffffeb] ; reloc=Data_CheckIn/type28
0x5bc0: mov       r0, r4 [0400a0e1]
0x5bc4: bl        #0x5bc4 [feffffeb] ; reloc=Data_SetWriteComp/type28
0x5bc8: cmp       sb, #1 [010059e3]
0x5bcc: bne       #0x5bd8 [0100001a]
0x5bd0: mov       r0, r4 [0400a0e1]
0x5bd4: bl        #0x5bd4 [feffffeb] ; reloc=Data_SetID1/type28
0x5bd8: mov       r1, r5 [0510a0e1]
0x5bdc: mov       r0, r4 [0400a0e1]
0x5be0: bl        #0x5be0 [feffffeb] ; reloc=Data_CalChecksum/type28
0x5be4: mov       r1, r0 [0010a0e1]
0x5be8: mov       r0, r4 [0400a0e1]
0x5bec: bl        #0x5bec [feffffeb] ; reloc=Data_SetChecksum/type28
0x5bf0: mov       r0, r8 [0800a0e1]
0x5bf4: ldr       r1, [pc, #0x94] [94109fe5]
0x5bf8: mov       r2, r4 [0420a0e1]
0x5bfc: mov       r3, r7 [0730a0e1]
0x5c00: bl        #0x4b60 [d6fbffeb]
0x5c04: subs      r8, r0, #0 [008050e2]
0x5c08: beq       #0x5c54 [1100000a]
0x5c0c: ldr       r3, [pc, #0x68] [68309fe5]
0x5c10: mov       r0, #0x3e [3e00a0e3]
0x5c14: mov       r1, #0 [0010a0e3]
0x5c18: mov       r2, #1 [0120a0e3]
0x5c1c: str       r3, [sp] [00308de5]
0x5c20: ldr       r3, [pc, #0x58] [58309fe5]
0x5c24: stmib     sp, {r3, r4, r5} [38008de9]
0x5c28: ldr       r3, [pc, #0x68] [68309fe5]
0x5c2c: bl        #0x4a50 [87fbffeb]
0x5c30: mov       r3, #0 [0030a0e3]
0x5c34: mov       r0, #0x81 [8100a0e3]
0x5c38: str       r3, [sp, #4] [04308de5]
0x5c3c: ldr       r1, [pc, #0x34] [34109fe5]
0x5c40: mov       r2, #6 [0620a0e3]
0x5c44: mov       r3, r5 [0530a0e1]
0x5c48: str       r7, [sp] [00708de5]
0x5c4c: bl        #0x5c4c [feffffeb] ; reloc=backup_logrec/type28
0x5c50: b         #0x5c64 [030000ea]
0x5c54: cmp       r6, #3 [030056e3]
0x5c58: moveq     r2, #1 [0120a003]
0x5c5c: ldreq     r3, [pc, #0x24] [24309f05]
0x5c60: streq     r2, [r3, #0x84] [84208305]
0x5c64: mov       r0, r8 [0800a0e1]
0x5c68: sub       sp, fp, #0x28 [28d04be2]
0x5c6c: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x5c70: ldrdeq    r0, r1, [r0], -pc [df090000] ; reloc=(unnamed)/type2
0x5c74: strdeq    r0, r1, [r0], -r1 [f1090000] ; reloc=(unnamed)/type2
0x5c78: andeq     r0, r0, r0, ror #20 [600a0000] ; reloc=(unnamed)/type2
0x5c7c: ldrdeq    r0, r1, [r0], -sp [dd070000] ; reloc=(unnamed)/type2
0x5c80: andeq     r0, r0, r7, asr #5 [c7020000] ; reloc=(unnamed)/type2
0x5c84: andeq     r0, r0, r5, ror sl [750a0000] ; reloc=(unnamed)/type2
0x5c88: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
0x5c8c: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_size/type2
0x5c90: andseq    r1, r0, r1, asr #32 [41101000]
0x5c94: andseq    r1, r0, r1, asr #4 [41121000]
0x5c98: muleq     r0, r5, sl [950a0000] ; reloc=(unnamed)/type2
0x5c9c: strheq    r0, [r0], -sb [b90a0000] ; reloc=(unnamed)/type2
0x5ca0: andeq     r0, r0, ip, ror r0 [7c000000] ; reloc=(unnamed)/type2
~~~

#### backup_osal_init at 0x5fc0 (260 bytes, ARM)

Calls:
- 0x5fe0 -> 0x5fe0 (osal_reg_sync_msg_queue_cb/type28).
- 0x600c -> 0x5ca4 (no relocation).
- 0x603c -> 0x603c (osal_reg_msg_queue_cb/type28).
- 0x606c -> 0x5ca4 (no relocation).
- 0x6088 -> 0x6088 (backup_logrec/type28).

Literal references:
- 0x5fd0 -> 0x6098; word 003e014d; no relocation.
- 0x5fd4 -> 0x609c; word 000000c4; (unnamed)/type2.
- 0x5fd8 -> 0x60a0; word 00000000; func_cb_sync/type2.
- 0x5fec -> 0x60a4; word 00000afe; (unnamed)/type2.
- 0x6000 -> 0x60a8; word 000002ea; (unnamed)/type2.
- 0x6008 -> 0x60ac; word 00000b7f; (unnamed)/type2.
- 0x6024 -> 0x60b0; word 00000bae; (unnamed)/type2.
- 0x602c -> 0x60b4; word 003e0150; no relocation.
- 0x6030 -> 0x60b8; word 000000c8; (unnamed)/type2.
- 0x6034 -> 0x60bc; word 00000000; func_cb_async/type2.
- 0x604c -> 0x60a4; word 00000afe; (unnamed)/type2.
- 0x6060 -> 0x60a8; word 000002ea; (unnamed)/type2.
- 0x6068 -> 0x60c0; word 00000bc0; (unnamed)/type2.
- 0x6070 -> 0x60b0; word 00000bae; (unnamed)/type2.

~~~asm
0x5fc0: mov       ip, sp [0dc0a0e1]
0x5fc4: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x5fc8: sub       fp, ip, #4 [04b04ce2]
0x5fcc: sub       sp, sp, #0x10 [10d04de2]
0x5fd0: ldr       r0, [pc, #0xc0] [c0009fe5]
0x5fd4: ldr       r1, [pc, #0xc0] [c0109fe5]
0x5fd8: ldr       r2, [pc, #0xc0] [c0209fe5]
0x5fdc: mov       r3, r0 [0030a0e1]
0x5fe0: bl        #0x5fe0 [feffffeb] ; reloc=osal_reg_sync_msg_queue_cb/type28
0x5fe4: subs      r4, r0, #0 [004050e2]
0x5fe8: beq       #0x602c [0f00000a]
0x5fec: ldr       r3, [pc, #0xb0] [b0309fe5]
0x5ff0: mov       r0, #0x3e [3e00a0e3]
0x5ff4: mov       r1, #0 [0010a0e3]
0x5ff8: mov       r2, #1 [0120a0e3]
0x5ffc: str       r3, [sp] [00308de5]
0x6000: ldr       r3, [pc, #0xa0] [a0309fe5]
0x6004: stmib     sp, {r3, r4} [18008de9]
0x6008: ldr       r3, [pc, #0x9c] [9c309fe5]
0x600c: bl        #0x5ca4 [24ffffeb]
0x6010: mov       r2, #0 [0020a0e3]
0x6014: mov       r0, #0x81 [8100a0e3]
0x6018: str       r2, [sp] [00208de5]
0x601c: str       r2, [sp, #4] [04208de5]
0x6020: mov       r3, r4 [0430a0e1]
0x6024: ldr       r1, [pc, #0x84] [84109fe5]
0x6028: b         #0x6088 [160000ea]
0x602c: ldr       r0, [pc, #0x80] [80009fe5]
0x6030: ldr       r1, [pc, #0x80] [80109fe5]
0x6034: ldr       r2, [pc, #0x80] [80209fe5]
0x6038: mov       r3, r0 [0030a0e1]
0x603c: bl        #0x603c [feffffeb] ; reloc=osal_reg_msg_queue_cb/type28
0x6040: subs      r5, r0, #0 [005050e2]
0x6044: moveq     r0, r5 [0500a001]
0x6048: beq       #0x6090 [1000000a]
0x604c: ldr       r3, [pc, #0x50] [50309fe5]
0x6050: mov       r0, #0x3e [3e00a0e3]
0x6054: mov       r1, r4 [0410a0e1]
0x6058: mov       r2, #1 [0120a0e3]
0x605c: str       r3, [sp] [00308de5]
0x6060: ldr       r3, [pc, #0x40] [40309fe5]
0x6064: stmib     sp, {r3, r5} [28008de9]
0x6068: ldr       r3, [pc, #0x50] [50309fe5]
0x606c: bl        #0x5ca4 [0cffffeb]
0x6070: ldr       r1, [pc, #0x38] [38109fe5]
0x6074: mov       r0, #0x81 [8100a0e3]
0x6078: mov       r2, #1 [0120a0e3]
0x607c: mov       r3, r5 [0530a0e1]
0x6080: str       r4, [sp] [00408de5]
0x6084: str       r4, [sp, #4] [04408de5]
0x6088: bl        #0x6088 [feffffeb] ; reloc=backup_logrec/type28
0x608c: mvn       r0, #0xf [0f00e0e3]
0x6090: sub       sp, fp, #0x14 [14d04be2]
0x6094: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x6098: eorseq    r0, lr, sp, asr #2 [4d013e00]
0x609c: andeq     r0, r0, r4, asr #1 [c4000000] ; reloc=(unnamed)/type2
0x60a0: andeq     r0, r0, r0 [00000000] ; reloc=func_cb_sync/type2
0x60a4: strdeq    r0, r1, [r0], -lr [fe0a0000] ; reloc=(unnamed)/type2
0x60a8: andeq     r0, r0, sl, ror #5 [ea020000] ; reloc=(unnamed)/type2
0x60ac: andeq     r0, r0, pc, ror fp [7f0b0000] ; reloc=(unnamed)/type2
0x60b0: andeq     r0, r0, lr, lsr #23 [ae0b0000] ; reloc=(unnamed)/type2
0x60b4: eorseq    r0, lr, r0, asr r1 [50013e00]
0x60b8: andeq     r0, r0, r8, asr #1 [c8000000] ; reloc=(unnamed)/type2
0x60bc: andeq     r0, r0, r0 [00000000] ; reloc=func_cb_async/type2
0x60c0: andeq     r0, r0, r0, asr #23 [c00b0000] ; reloc=(unnamed)/type2
~~~

#### backup_osal_exit at 0x60c4 (244 bytes, ARM)

Calls:
- 0x60e0 -> 0x60e0 (osal_unreg_msg_queue_cb/type28).
- 0x610c -> 0x5ca4 (no relocation).
- 0x6128 -> 0x6128 (backup_logrec/type28).
- 0x6138 -> 0x6138 (osal_unreg_msg_queue_cb/type28).
- 0x6168 -> 0x5ca4 (no relocation).
- 0x6188 -> 0x6188 (backup_logrec/type28).

Literal references:
- 0x60d4 -> 0x6198; word 000000c4; (unnamed)/type2.
- 0x60d8 -> 0x619c; word 003e014d; no relocation.
- 0x60ec -> 0x61a0; word 00000afe; (unnamed)/type2.
- 0x6100 -> 0x61a4; word 000002fc; (unnamed)/type2.
- 0x6108 -> 0x61a8; word 00000bea; (unnamed)/type2.
- 0x6118 -> 0x61ac; word 00000c1b; (unnamed)/type2.
- 0x612c -> 0x6198; word 000000c4; (unnamed)/type2.
- 0x6130 -> 0x61b0; word 003e0150; no relocation.
- 0x6148 -> 0x61a0; word 00000afe; (unnamed)/type2.
- 0x615c -> 0x61a4; word 000002fc; (unnamed)/type2.
- 0x6164 -> 0x61b4; word 00000c2f; (unnamed)/type2.
- 0x6180 -> 0x61ac; word 00000c1b; (unnamed)/type2.

~~~asm
0x60c4: mov       ip, sp [0dc0a0e1]
0x60c8: push      {r4, fp, ip, lr, pc} [10d82de9]
0x60cc: sub       fp, ip, #4 [04b04ce2]
0x60d0: sub       sp, sp, #0x14 [14d04de2]
0x60d4: ldr       r3, [pc, #0xbc] [bc309fe5]
0x60d8: ldr       r0, [pc, #0xbc] [bc009fe5]
0x60dc: ldr       r1, [r3] [001093e5]
0x60e0: bl        #0x60e0 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x60e4: subs      r4, r0, #0 [004050e2]
0x60e8: beq       #0x612c [0f00000a]
0x60ec: ldr       r3, [pc, #0xac] [ac309fe5]
0x60f0: mov       r0, #0x3e [3e00a0e3]
0x60f4: mov       r1, #0 [0010a0e3]
0x60f8: mov       r2, #1 [0120a0e3]
0x60fc: str       r3, [sp] [00308de5]
0x6100: ldr       r3, [pc, #0x9c] [9c309fe5]
0x6104: stmib     sp, {r3, r4} [18008de9]
0x6108: ldr       r3, [pc, #0x98] [98309fe5]
0x610c: bl        #0x5ca4 [e4feffeb]
0x6110: mov       r2, #0 [0020a0e3]
0x6114: mov       r0, #0x81 [8100a0e3]
0x6118: ldr       r1, [pc, #0x8c] [8c109fe5]
0x611c: mov       r3, r4 [0430a0e1]
0x6120: str       r2, [sp] [00208de5]
0x6124: str       r2, [sp, #4] [04208de5]
0x6128: bl        #0x6128 [feffffeb] ; reloc=backup_logrec/type28
0x612c: ldr       r3, [pc, #0x64] [64309fe5]
0x6130: ldr       r0, [pc, #0x78] [78009fe5]
0x6134: ldr       r1, [r3, #4] [041093e5]
0x6138: bl        #0x6138 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x613c: subs      r4, r0, #0 [004050e2]
0x6140: moveq     r0, r4 [0400a001]
0x6144: beq       #0x6190 [1100000a]
0x6148: ldr       r3, [pc, #0x50] [50309fe5]
0x614c: mov       r0, #0x3e [3e00a0e3]
0x6150: mov       r1, #0 [0010a0e3]
0x6154: mov       r2, #1 [0120a0e3]
0x6158: str       r3, [sp] [00308de5]
0x615c: ldr       r3, [pc, #0x40] [40309fe5]
0x6160: stmib     sp, {r3, r4} [18008de9]
0x6164: ldr       r3, [pc, #0x48] [48309fe5]
0x6168: bl        #0x5ca4 [cdfeffeb]
0x616c: mov       r3, #0 [0030a0e3]
0x6170: mov       r0, #0x81 [8100a0e3]
0x6174: str       r3, [sp] [00308de5]
0x6178: str       r3, [sp, #4] [04308de5]
0x617c: mov       r2, #1 [0120a0e3]
0x6180: ldr       r1, [pc, #0x24] [24109fe5]
0x6184: mov       r3, r4 [0430a0e1]
0x6188: bl        #0x6188 [feffffeb] ; reloc=backup_logrec/type28
0x618c: mvn       r0, #0xf [0f00e0e3]
0x6190: sub       sp, fp, #0x10 [10d04be2]
0x6194: ldm       sp, {r4, fp, sp, pc} [10a89de8]
0x6198: andeq     r0, r0, r4, asr #1 [c4000000] ; reloc=(unnamed)/type2
0x619c: eorseq    r0, lr, sp, asr #2 [4d013e00]
0x61a0: strdeq    r0, r1, [r0], -lr [fe0a0000] ; reloc=(unnamed)/type2
0x61a4: strdeq    r0, r1, [r0], -ip [fc020000] ; reloc=(unnamed)/type2
0x61a8: andeq     r0, r0, sl, ror #23 [ea0b0000] ; reloc=(unnamed)/type2
0x61ac: andeq     r0, r0, fp, lsl ip [1b0c0000] ; reloc=(unnamed)/type2
0x61b0: eorseq    r0, lr, r0, asr r1 [50013e00]
0x61b4: andeq     r0, r0, pc, lsr #24 [2f0c0000] ; reloc=(unnamed)/type2
~~~

#### backup_osal_call_func at 0x62c8 (1984 bytes, ARM)

Calls:
- 0x63b8 -> 0x63b8 (Backup_get_datasize/type28).
- 0x63f8 -> 0x63f8 (Backup_get_datasize_multi/type28).
- 0x641c -> 0x641c (Backup_get_attribute/type28).
- 0x645c -> 0x645c (Backup_read/type28).
- 0x64b8 -> 0x64b8 (Backup_nread/type28).
- 0x64dc -> 0x64dc (Backup_read_4Byte/type28).
- 0x6538 -> 0x6538 (Backup_read_setting_attr/type28).
- 0x65b0 -> 0x65b0 (Backup_nread_setting_attr/type28).
- 0x65f0 -> 0x65f0 (Backup_read_multi/type28).
- 0x664c -> 0x664c (Backup_nread_multi/type28).
- 0x6698 -> 0x6698 (Backup_write/type28).
- 0x6700 -> 0x6700 (Backup_write_vsize/type28).
- 0x6768 -> 0x6768 (Backup_write_setting_attr/type28).
- 0x67b4 -> 0x67b4 (Backup_write_multi/type28).

Literal references:
- 0x6304 -> 0x630c; word 00006a60; (unnamed)/type2.

~~~asm
0x62c8: mov       ip, sp [0dc0a0e1]
0x62cc: push      {r4, r5, r6, fp, ip, lr, pc} [70d82de9]
0x62d0: sub       fp, ip, #4 [04b04ce2]
0x62d4: sub       sp, sp, #0x14 [14d04de2]
0x62d8: ldrb      r2, [r0, #1] [0120d0e5]
0x62dc: mov       r4, r0 [0040a0e1]
0x62e0: ldrb      r3, [r0] [0030d0e5]
0x62e4: mov       r6, r1 [0160a0e1]
0x62e8: orr       r3, r3, r2, lsl #8 [023483e1]
0x62ec: ldrb      r2, [r0, #2] [0220d0e5]
0x62f0: orr       r3, r3, r2, lsl #16 [023883e1]
0x62f4: ldrb      r2, [r0, #3] [0320d0e5]
0x62f8: orr       r3, r3, r2, lsl #24 [023c83e1]
0x62fc: add       r2, r3, #1 [012083e2]
0x6300: cmp       r2, #0x23 [230052e3]
0x6304: ldrls     pc, [pc, r2, lsl #2] [02f19f97]
0x6308: b         #0x6a00 [bc0100ea]
0x630c: andeq     r6, r0, r0, ror #20 [606a0000] ; reloc=(unnamed)/type2
0x6310: muleq     r0, ip, r3 [9c630000] ; reloc=(unnamed)/type2
0x6314: andeq     r6, r0, r0, asr #7 [c0630000] ; reloc=(unnamed)/type2
0x6318: andeq     r6, r0, r0, lsl #8 [00640000] ; reloc=(unnamed)/type2
0x631c: andeq     r6, r0, r4, lsr #8 [24640000] ; reloc=(unnamed)/type2
0x6320: andeq     r6, r0, r0, asr #9 [c0640000] ; reloc=(unnamed)/type2
0x6324: strheq    r6, [r0], -r8 [b8650000] ; reloc=(unnamed)/type2
0x6328: andeq     r6, r0, r0, lsl #20 [006a0000] ; reloc=(unnamed)/type2
0x632c: andeq     r6, r0, r0, lsl #20 [006a0000] ; reloc=(unnamed)/type2
0x6330: andeq     r6, r0, r4, asr r6 [54660000] ; reloc=(unnamed)/type2
0x6334: andeq     r6, r0, r0, lsr #13 [a0660000] ; reloc=(unnamed)/type2
0x6338: andeq     r6, r0, r0, ror r7 [70670000] ; reloc=(unnamed)/type2
0x633c: andeq     r6, r0, r0, lsl #20 [006a0000] ; reloc=(unnamed)/type2
0x6340: andeq     r6, r0, r0, lsl #20 [006a0000] ; reloc=(unnamed)/type2
0x6344: andeq     r6, r0, r0, lsl #20 [006a0000] ; reloc=(unnamed)/type2
0x6348: strheq    r6, [r0], -ip [bc670000] ; reloc=(unnamed)/type2
0x634c: andeq     r6, r0, r0, lsl r8 [10680000] ; reloc=(unnamed)/type2
0x6350: andeq     r6, r0, r4, asr #16 [44680000] ; reloc=(unnamed)/type2
0x6354: andeq     r6, r0, r4, lsl #17 [84680000] ; reloc=(unnamed)/type2
0x6358: andeq     r6, r0, r8, lsr #17 [a8680000] ; reloc=(unnamed)/type2
0x635c: ldrdeq    r6, r7, [r0], -r8 [d8680000] ; reloc=(unnamed)/type2
0x6360: andeq     r6, r0, r8, lsl #18 [08690000] ; reloc=(unnamed)/type2
0x6364: andeq     r6, r0, ip, lsr #18 [2c690000] ; reloc=(unnamed)/type2
0x6368: andeq     r6, r0, r4, lsr sb [34690000] ; reloc=(unnamed)/type2
0x636c: andeq     r6, r0, r8, asr sb [58690000] ; reloc=(unnamed)/type2
0x6370: andeq     r6, r0, r0, ror #18 [60690000] ; reloc=(unnamed)/type2
0x6374: andeq     r6, r0, r4, lsl #19 [84690000] ; reloc=(unnamed)/type2
0x6378: andeq     r6, r0, r4, ror #9 [e4640000] ; reloc=(unnamed)/type2
0x637c: andeq     r6, r0, r0, lsl #20 [006a0000] ; reloc=(unnamed)/type2
0x6380: andeq     r6, r0, r8, lsl #14 [08670000] ; reloc=(unnamed)/type2
0x6384: andeq     r6, r0, r0, lsl #20 [006a0000] ; reloc=(unnamed)/type2
0x6388: andeq     r6, r0, r4, ror #8 [64640000] ; reloc=(unnamed)/type2
0x638c: strdeq    r6, r7, [r0], -r8 [f8650000] ; reloc=(unnamed)/type2
0x6390: andeq     r6, r0, r0, lsl #20 [006a0000] ; reloc=(unnamed)/type2
0x6394: andeq     r6, r0, r0, lsl #20 [006a0000] ; reloc=(unnamed)/type2
0x6398: andeq     r6, r0, r0, asr #10 [40650000] ; reloc=(unnamed)/type2
0x639c: ldrb      r2, [r0, #0x19] [1920d0e5]
0x63a0: ldrb      r3, [r0, #0x18] [1830d0e5]
0x63a4: orr       r3, r3, r2, lsl #8 [023483e1]
0x63a8: ldrb      r2, [r0, #0x1a] [1a20d0e5]
0x63ac: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x63b0: orr       r3, r3, r2, lsl #16 [023883e1]
0x63b4: orr       r0, r3, r0, lsl #24 [000c83e1]
0x63b8: bl        #0x63b8 [feffffeb] ; reloc=Backup_get_datasize/type28
0x63bc: b         #0x69dc [860100ea]
0x63c0: ldrb      r2, [r0, #0x19] [1920d0e5]
0x63c4: ldrb      r3, [r0, #0x18] [1830d0e5]
0x63c8: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x63cc: orr       r2, r3, r2, lsl #8 [022483e1]
0x63d0: ldrb      r3, [r0, #0x1a] [1a30d0e5]
0x63d4: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x63d8: orr       r2, r2, r3, lsl #16 [032882e1]
0x63dc: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x63e0: orr       r0, r2, r0, lsl #24 [000c82e1]
0x63e4: orr       r3, r3, r1, lsl #8 [013483e1]
0x63e8: ldrb      r1, [r4, #0x1e] [1e10d4e5]
0x63ec: orr       r3, r3, r1, lsl #16 [013883e1]
0x63f0: ldrb      r1, [r4, #0x1f] [1f10d4e5]
0x63f4: orr       r1, r3, r1, lsl #24 [011c83e1]
0x63f8: bl        #0x63f8 [feffffeb] ; reloc=Backup_get_datasize_multi/type28
0x63fc: b         #0x69dc [760100ea]
0x6400: ldrb      r2, [r0, #0x19] [1920d0e5]
0x6404: ldrb      r3, [r0, #0x18] [1830d0e5]
0x6408: orr       r3, r3, r2, lsl #8 [023483e1]
0x640c: ldrb      r2, [r0, #0x1a] [1a20d0e5]
0x6410: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x6414: orr       r3, r3, r2, lsl #16 [023883e1]
0x6418: orr       r0, r3, r0, lsl #24 [000c83e1]
0x641c: bl        #0x641c [feffffeb] ; reloc=Backup_get_attribute/type28
0x6420: b         #0x69dc [6d0100ea]
0x6424: ldrb      r2, [r0, #0x19] [1920d0e5]
0x6428: ldrb      r3, [r0, #0x18] [1830d0e5]
0x642c: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x6430: orr       r2, r3, r2, lsl #8 [022483e1]
0x6434: ldrb      r3, [r0, #0x1a] [1a30d0e5]
0x6438: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x643c: orr       r2, r2, r3, lsl #16 [032882e1]
0x6440: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x6444: orr       r0, r2, r0, lsl #24 [000c82e1]
0x6448: orr       r3, r3, r1, lsl #8 [013483e1]
0x644c: ldrb      r1, [r4, #0x1e] [1e10d4e5]
0x6450: orr       r3, r3, r1, lsl #16 [013883e1]
0x6454: ldrb      r1, [r4, #0x1f] [1f10d4e5]
0x6458: orr       r1, r3, r1, lsl #24 [011c83e1]
0x645c: bl        #0x645c [feffffeb] ; reloc=Backup_read/type28
0x6460: b         #0x69dc [5d0100ea]
0x6464: ldrb      r3, [r0, #0x18] [1830d0e5]
0x6468: ldrb      r0, [r0, #0x19] [1900d0e5]
0x646c: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x6470: ldrb      r2, [r4, #0x21] [2120d4e5]
0x6474: orr       r0, r3, r0, lsl #8 [000483e1]
0x6478: ldrb      r3, [r4, #0x1a] [1a30d4e5]
0x647c: ldrb      lr, [r4, #0x1b] [1be0d4e5]
0x6480: ldrb      ip, [r4, #0x1f] [1fc0d4e5]
0x6484: orr       r0, r0, r3, lsl #16 [030880e1]
0x6488: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x648c: orr       r0, r0, lr, lsl #24 [0e0c80e1]
0x6490: orr       r1, r3, r1, lsl #8 [011483e1]
0x6494: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x6498: orr       r1, r1, r3, lsl #16 [031881e1]
0x649c: ldrb      r3, [r4, #0x20] [2030d4e5]
0x64a0: orr       r1, r1, ip, lsl #24 [0c1c81e1]
0x64a4: orr       r3, r3, r2, lsl #8 [023483e1]
0x64a8: ldrb      r2, [r4, #0x22] [2220d4e5]
0x64ac: orr       r3, r3, r2, lsl #16 [023883e1]
0x64b0: ldrb      r2, [r4, #0x23] [2320d4e5]
0x64b4: orr       r2, r3, r2, lsl #24 [022c83e1]
0x64b8: bl        #0x64b8 [feffffeb] ; reloc=Backup_nread/type28
0x64bc: b         #0x69dc [460100ea]
0x64c0: ldrb      r2, [r0, #0x19] [1920d0e5]
0x64c4: ldrb      r3, [r0, #0x18] [1830d0e5]
0x64c8: orr       r3, r3, r2, lsl #8 [023483e1]
0x64cc: ldrb      r2, [r0, #0x1a] [1a20d0e5]
0x64d0: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x64d4: orr       r3, r3, r2, lsl #16 [023883e1]
0x64d8: orr       r0, r3, r0, lsl #24 [000c83e1]
0x64dc: bl        #0x64dc [feffffeb] ; reloc=Backup_read_4Byte/type28
0x64e0: b         #0x69dc [3d0100ea]
0x64e4: ldrb      r3, [r0, #0x18] [1830d0e5]
0x64e8: ldrb      r0, [r0, #0x19] [1900d0e5]
0x64ec: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x64f0: ldrb      r2, [r4, #0x21] [2120d4e5]
0x64f4: orr       r0, r3, r0, lsl #8 [000483e1]
0x64f8: ldrb      r3, [r4, #0x1a] [1a30d4e5]
0x64fc: ldrb      lr, [r4, #0x1b] [1be0d4e5]
0x6500: ldrb      ip, [r4, #0x1f] [1fc0d4e5]
0x6504: orr       r0, r0, r3, lsl #16 [030880e1]
0x6508: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x650c: orr       r0, r0, lr, lsl #24 [0e0c80e1]
0x6510: orr       r1, r3, r1, lsl #8 [011483e1]
0x6514: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x6518: orr       r1, r1, r3, lsl #16 [031881e1]
0x651c: ldrb      r3, [r4, #0x20] [2030d4e5]
0x6520: orr       r1, r1, ip, lsl #24 [0c1c81e1]
0x6524: orr       r3, r3, r2, lsl #8 [023483e1]
0x6528: ldrb      r2, [r4, #0x22] [2220d4e5]
0x652c: orr       r3, r3, r2, lsl #16 [023883e1]
0x6530: ldrb      r2, [r4, #0x23] [2320d4e5]
0x6534: orr       r2, r3, r2, lsl #24 [022c83e1]
0x6538: bl        #0x6538 [feffffeb] ; reloc=Backup_read_setting_attr/type28
0x653c: b         #0x69dc [260100ea]
0x6540: ldrb      r3, [r0, #0x18] [1830d0e5]
0x6544: ldrb      r0, [r0, #0x19] [1900d0e5]
0x6548: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x654c: ldrb      r2, [r4, #0x21] [2120d4e5]
0x6550: orr       r0, r3, r0, lsl #8 [000483e1]
0x6554: ldrb      r3, [r4, #0x1a] [1a30d4e5]
0x6558: ldrb      ip, [r4, #0x25] [25c0d4e5]
0x655c: ldrb      r6, [r4, #0x1b] [1b60d4e5]
0x6560: orr       r0, r0, r3, lsl #16 [030880e1]
0x6564: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x6568: ldrb      r5, [r4, #0x1f] [1f50d4e5]
0x656c: orr       r1, r3, r1, lsl #8 [011483e1]
0x6570: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x6574: ldrb      lr, [r4, #0x23] [23e0d4e5]
0x6578: orr       r0, r0, r6, lsl #24 [060c80e1]
0x657c: orr       r1, r1, r3, lsl #16 [031881e1]
0x6580: ldrb      r3, [r4, #0x20] [2030d4e5]
0x6584: orr       r1, r1, r5, lsl #24 [051c81e1]
0x6588: orr       r2, r3, r2, lsl #8 [022483e1]
0x658c: ldrb      r3, [r4, #0x22] [2230d4e5]
0x6590: orr       r2, r2, r3, lsl #16 [032882e1]
0x6594: ldrb      r3, [r4, #0x24] [2430d4e5]
0x6598: orr       r2, r2, lr, lsl #24 [0e2c82e1]
0x659c: orr       r3, r3, ip, lsl #8 [0c3483e1]
0x65a0: ldrb      ip, [r4, #0x26] [26c0d4e5]
0x65a4: orr       r3, r3, ip, lsl #16 [0c3883e1]
0x65a8: ldrb      ip, [r4, #0x27] [27c0d4e5]
0x65ac: orr       r3, r3, ip, lsl #24 [0c3c83e1]
0x65b0: bl        #0x65b0 [feffffeb] ; reloc=Backup_nread_setting_attr/type28
0x65b4: b         #0x69dc [080100ea]
0x65b8: ldrb      r2, [r0, #0x19] [1920d0e5]
0x65bc: ldrb      r3, [r0, #0x18] [1830d0e5]
0x65c0: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x65c4: orr       r2, r3, r2, lsl #8 [022483e1]
0x65c8: ldrb      r3, [r0, #0x1a] [1a30d0e5]
0x65cc: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x65d0: orr       r2, r2, r3, lsl #16 [032882e1]
0x65d4: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x65d8: orr       r0, r2, r0, lsl #24 [000c82e1]
0x65dc: orr       r3, r3, r1, lsl #8 [013483e1]
0x65e0: ldrb      r1, [r4, #0x1e] [1e10d4e5]
0x65e4: orr       r3, r3, r1, lsl #16 [013883e1]
0x65e8: ldrb      r1, [r4, #0x1f] [1f10d4e5]
0x65ec: orr       r1, r3, r1, lsl #24 [011c83e1]
0x65f0: bl        #0x65f0 [feffffeb] ; reloc=Backup_read_multi/type28
0x65f4: b         #0x69dc [f80000ea]
0x65f8: ldrb      r3, [r0, #0x18] [1830d0e5]
0x65fc: ldrb      r0, [r0, #0x19] [1900d0e5]
0x6600: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x6604: ldrb      r2, [r4, #0x21] [2120d4e5]
0x6608: orr       r0, r3, r0, lsl #8 [000483e1]
0x660c: ldrb      r3, [r4, #0x1a] [1a30d4e5]
0x6610: ldrb      lr, [r4, #0x1b] [1be0d4e5]
0x6614: ldrb      ip, [r4, #0x1f] [1fc0d4e5]
0x6618: orr       r0, r0, r3, lsl #16 [030880e1]
0x661c: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x6620: orr       r0, r0, lr, lsl #24 [0e0c80e1]
0x6624: orr       r1, r3, r1, lsl #8 [011483e1]
0x6628: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x662c: orr       r1, r1, r3, lsl #16 [031881e1]
0x6630: ldrb      r3, [r4, #0x20] [2030d4e5]
0x6634: orr       r1, r1, ip, lsl #24 [0c1c81e1]
0x6638: orr       r3, r3, r2, lsl #8 [023483e1]
0x663c: ldrb      r2, [r4, #0x22] [2220d4e5]
0x6640: orr       r3, r3, r2, lsl #16 [023883e1]
0x6644: ldrb      r2, [r4, #0x23] [2320d4e5]
0x6648: orr       r2, r3, r2, lsl #24 [022c83e1]
0x664c: bl        #0x664c [feffffeb] ; reloc=Backup_nread_multi/type28
0x6650: b         #0x69dc [e10000ea]
0x6654: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x6658: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x665c: ldrb      r2, [r4, #0x21] [2120d4e5]
0x6660: orr       r1, r3, r1, lsl #8 [011483e1]
0x6664: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x6668: ldrb      lr, [r4, #0x19] [19e0d4e5]
0x666c: ldrb      ip, [r4, #0x1f] [1fc0d4e5]
0x6670: orr       r1, r1, r3, lsl #16 [031881e1]
0x6674: ldrb      r3, [r4, #0x20] [2030d4e5]
0x6678: ldrb      r0, [r0, #0x18] [1800d0e5]
0x667c: orr       r3, r3, r2, lsl #8 [023483e1]
0x6680: ldrb      r2, [r4, #0x22] [2220d4e5]
0x6684: orr       r0, r0, lr, lsl #8 [0e0480e1]
0x6688: orr       r1, r1, ip, lsl #24 [0c1c81e1]
0x668c: orr       r3, r3, r2, lsl #16 [023883e1]
0x6690: ldrb      r2, [r4, #0x23] [2320d4e5]
0x6694: orr       r2, r3, r2, lsl #24 [022c83e1]
0x6698: bl        #0x6698 [feffffeb] ; reloc=Backup_write/type28
0x669c: b         #0x69dc [ce0000ea]
0x66a0: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x66a4: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x66a8: ldrb      r2, [r4, #0x21] [2120d4e5]
0x66ac: orr       r1, r3, r1, lsl #8 [011483e1]
0x66b0: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x66b4: ldrb      ip, [r4, #0x25] [25c0d4e5]
0x66b8: ldrb      r6, [r4, #0x19] [1960d4e5]
0x66bc: orr       r1, r1, r3, lsl #16 [031881e1]
0x66c0: ldrb      r3, [r4, #0x20] [2030d4e5]
0x66c4: ldrb      r5, [r4, #0x1f] [1f50d4e5]
0x66c8: orr       r2, r3, r2, lsl #8 [022483e1]
0x66cc: ldrb      r3, [r4, #0x22] [2230d4e5]
0x66d0: ldrb      lr, [r4, #0x23] [23e0d4e5]
0x66d4: ldrb      r0, [r0, #0x18] [1800d0e5]
0x66d8: orr       r1, r1, r5, lsl #24 [051c81e1]
0x66dc: orr       r2, r2, r3, lsl #16 [032882e1]
0x66e0: ldrb      r3, [r4, #0x24] [2430d4e5]
0x66e4: orr       r0, r0, r6, lsl #8 [060480e1]
0x66e8: orr       r2, r2, lr, lsl #24 [0e2c82e1]
0x66ec: orr       r3, r3, ip, lsl #8 [0c3483e1]
0x66f0: ldrb      ip, [r4, #0x26] [26c0d4e5]
0x66f4: orr       r3, r3, ip, lsl #16 [0c3883e1]
0x66f8: ldrb      ip, [r4, #0x27] [27c0d4e5]
0x66fc: orr       r3, r3, ip, lsl #24 [0c3c83e1]
0x6700: bl        #0x6700 [feffffeb] ; reloc=Backup_write_vsize/type28
0x6704: b         #0x69dc [b40000ea]
0x6708: ldrb      r3, [r0, #0x18] [1830d0e5]
0x670c: ldrb      r0, [r0, #0x19] [1900d0e5]
0x6710: ldrb      r2, [r4, #0x21] [2120d4e5]
0x6714: ldrb      ip, [r4, #0x25] [25c0d4e5]
0x6718: orr       r0, r3, r0, lsl #8 [000483e1]
0x671c: ldrb      r3, [r4, #0x1a] [1a30d4e5]
0x6720: ldrb      r6, [r4, #0x1b] [1b60d4e5]
0x6724: ldrb      r5, [r4, #0x1d] [1d50d4e5]
0x6728: orr       r0, r0, r3, lsl #16 [030880e1]
0x672c: ldrb      r3, [r4, #0x20] [2030d4e5]
0x6730: ldrb      lr, [r4, #0x23] [23e0d4e5]
0x6734: orr       r0, r0, r6, lsl #24 [060c80e1]
0x6738: orr       r2, r3, r2, lsl #8 [022483e1]
0x673c: ldrb      r3, [r4, #0x22] [2230d4e5]
0x6740: ldrb      r1, [r4, #0x1c] [1c10d4e5]
0x6744: orr       r2, r2, r3, lsl #16 [032882e1]
0x6748: ldrb      r3, [r4, #0x24] [2430d4e5]
0x674c: orr       r1, r1, r5, lsl #8 [051481e1]
0x6750: orr       r2, r2, lr, lsl #24 [0e2c82e1]
0x6754: orr       r3, r3, ip, lsl #8 [0c3483e1]
0x6758: ldrb      ip, [r4, #0x26] [26c0d4e5]
0x675c: orr       r3, r3, ip, lsl #16 [0c3883e1]
0x6760: ldrb      ip, [r4, #0x27] [27c0d4e5]
0x6764: orr       r3, r3, ip, lsl #24 [0c3c83e1]
0x6768: bl        #0x6768 [feffffeb] ; reloc=Backup_write_setting_attr/type28
0x676c: b         #0x69dc [9a0000ea]
0x6770: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x6774: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x6778: ldrb      r2, [r4, #0x21] [2120d4e5]
0x677c: orr       r1, r3, r1, lsl #8 [011483e1]
0x6780: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x6784: ldrb      lr, [r4, #0x19] [19e0d4e5]
0x6788: ldrb      ip, [r4, #0x1f] [1fc0d4e5]
0x678c: orr       r1, r1, r3, lsl #16 [031881e1]
0x6790: ldrb      r3, [r4, #0x20] [2030d4e5]
0x6794: ldrb      r0, [r0, #0x18] [1800d0e5]
0x6798: orr       r3, r3, r2, lsl #8 [023483e1]
0x679c: ldrb      r2, [r4, #0x22] [2220d4e5]
0x67a0: orr       r0, r0, lr, lsl #8 [0e0480e1]
0x67a4: orr       r1, r1, ip, lsl #24 [0c1c81e1]
0x67a8: orr       r3, r3, r2, lsl #16 [023883e1]
0x67ac: ldrb      r2, [r4, #0x23] [2320d4e5]
0x67b0: orr       r2, r3, r2, lsl #24 [022c83e1]
0x67b4: bl        #0x67b4 [feffffeb] ; reloc=Backup_write_multi/type28
0x67b8: b         #0x69dc [870000ea]
0x67bc: mov       r5, #0 [0050a0e3]
0x67c0: ldrb      r3, [r0, #0x18] [1830d0e5]
0x67c4: strb      r5, [r0, #4] [0450c0e5]
~~~

#### backup_senser_init at 0x6fe4 (204 bytes, ARM)

Calls:
- 0x7008 -> 0x7008 (osal_reg_sync_msg_queue_cb/type28).
- 0x7034 -> 0x6a88 (no relocation).
- 0x7050 -> 0x7050 (backup_logrec/type28).
- 0x706c -> 0x706c (__rt_mutex_init/type28).
- 0x707c -> 0x707c (__mutex_do_init/type28).

Literal references:
- 0x6ff4 -> 0x708c; word 003e0166; no relocation.
- 0x6ff8 -> 0x7090; word 000000cc; (unnamed)/type2.
- 0x6ffc -> 0x7094; word 00000000; func_cb_senser/type2.
- 0x7014 -> 0x7098; word 00000ce0; (unnamed)/type2.
- 0x7028 -> 0x709c; word 00000355; (unnamed)/type2.
- 0x7030 -> 0x70a0; word 00000d5b; (unnamed)/type2.
- 0x7040 -> 0x70a4; word 00000d84; (unnamed)/type2.
- 0x7060 -> 0x70a8; word 00000d96; (unnamed)/type2.
- 0x7074 -> 0x70ac; word 00000dae; (unnamed)/type2.

~~~asm
0x6fe4: mov       ip, sp [0dc0a0e1]
0x6fe8: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x6fec: sub       fp, ip, #4 [04b04ce2]
0x6ff0: sub       sp, sp, #0x10 [10d04de2]
0x6ff4: ldr       r0, [pc, #0x90] [90009fe5]
0x6ff8: ldr       r5, [pc, #0x90] [90509fe5]
0x6ffc: ldr       r2, [pc, #0x90] [90209fe5]
0x7000: mov       r3, r0 [0030a0e1]
0x7004: add       r1, r5, #0x18 [181085e2]
0x7008: bl        #0x7008 [feffffeb] ; reloc=osal_reg_sync_msg_queue_cb/type28
0x700c: subs      r4, r0, #0 [004050e2]
0x7010: beq       #0x705c [1100000a]
0x7014: ldr       r3, [pc, #0x7c] [7c309fe5]
0x7018: mov       r0, #0x3e [3e00a0e3]
0x701c: mov       r1, #0 [0010a0e3]
0x7020: mov       r2, #1 [0120a0e3]
0x7024: str       r3, [sp] [00308de5]
0x7028: ldr       r3, [pc, #0x6c] [6c309fe5]
0x702c: stmib     sp, {r3, r4} [18008de9]
0x7030: ldr       r3, [pc, #0x68] [68309fe5]
0x7034: bl        #0x6a88 [93feffeb]
0x7038: mov       r2, #0 [0020a0e3]
0x703c: mov       r0, #0x81 [8100a0e3]
0x7040: ldr       r1, [pc, #0x5c] [5c109fe5]
0x7044: mov       r3, r4 [0430a0e1]
0x7048: str       r2, [sp] [00208de5]
0x704c: str       r2, [sp, #4] [04208de5]
0x7050: bl        #0x7050 [feffffeb] ; reloc=backup_logrec/type28
0x7054: mvn       r0, #0xf [0f00e0e3]
0x7058: b         #0x7084 [090000ea]
0x705c: mov       r0, r5 [0500a0e1]
0x7060: ldr       r1, [pc, #0x40] [40109fe5]
0x7064: str       r4, [r5] [004085e5]
0x7068: str       r4, [r5, #4] [044085e5]
0x706c: bl        #0x706c [feffffeb] ; reloc=__rt_mutex_init/type28
0x7070: mov       r0, r5 [0500a0e1]
0x7074: ldr       r1, [pc, #0x30] [30109fe5]
0x7078: add       r2, r5, #0x1c [1c2085e2]
0x707c: bl        #0x707c [feffffeb] ; reloc=__mutex_do_init/type28
0x7080: mov       r0, r4 [0400a0e1]
0x7084: sub       sp, fp, #0x14 [14d04be2]
0x7088: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x708c: eorseq    r0, lr, r6, ror #2 [66013e00]
0x7090: andeq     r0, r0, ip, asr #1 [cc000000] ; reloc=(unnamed)/type2
0x7094: andeq     r0, r0, r0 [00000000] ; reloc=func_cb_senser/type2
0x7098: andeq     r0, r0, r0, ror #25 [e00c0000] ; reloc=(unnamed)/type2
0x709c: andeq     r0, r0, r5, asr r3 [55030000] ; reloc=(unnamed)/type2
0x70a0: andeq     r0, r0, fp, asr sp [5b0d0000] ; reloc=(unnamed)/type2
0x70a4: andeq     r0, r0, r4, lsl #27 [840d0000] ; reloc=(unnamed)/type2
0x70a8: muleq     r0, r6, sp [960d0000] ; reloc=(unnamed)/type2
0x70ac: andeq     r0, r0, lr, lsr #27 [ae0d0000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_exit at 0x70b0 (144 bytes, ARM)

Calls:
- 0x70cc -> 0x70cc (osal_unreg_msg_queue_cb/type28).
- 0x70fc -> 0x6a88 (no relocation).
- 0x7118 -> 0x7118 (backup_logrec/type28).

Literal references:
- 0x70c0 -> 0x7128; word 000000cc; (unnamed)/type2.
- 0x70c4 -> 0x712c; word 003e0166; no relocation.
- 0x70dc -> 0x7130; word 00000ce0; (unnamed)/type2.
- 0x70f0 -> 0x7134; word 00000367; (unnamed)/type2.
- 0x70f8 -> 0x7138; word 00000dbd; (unnamed)/type2.
- 0x7108 -> 0x713c; word 00000de8; (unnamed)/type2.

~~~asm
0x70b0: mov       ip, sp [0dc0a0e1]
0x70b4: push      {r4, fp, ip, lr, pc} [10d82de9]
0x70b8: sub       fp, ip, #4 [04b04ce2]
0x70bc: sub       sp, sp, #0x14 [14d04de2]
0x70c0: ldr       r3, [pc, #0x60] [60309fe5]
0x70c4: ldr       r0, [pc, #0x60] [60009fe5]
0x70c8: ldr       r1, [r3, #0x18] [181093e5]
0x70cc: bl        #0x70cc [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x70d0: subs      r4, r0, #0 [004050e2]
0x70d4: moveq     r0, r4 [0400a001]
0x70d8: beq       #0x7120 [1000000a]
0x70dc: ldr       r3, [pc, #0x4c] [4c309fe5]
0x70e0: mov       r0, #0x3e [3e00a0e3]
0x70e4: mov       r1, #0 [0010a0e3]
0x70e8: mov       r2, #1 [0120a0e3]
0x70ec: str       r3, [sp] [00308de5]
0x70f0: ldr       r3, [pc, #0x3c] [3c309fe5]
0x70f4: stmib     sp, {r3, r4} [18008de9]
0x70f8: ldr       r3, [pc, #0x38] [38309fe5]
0x70fc: bl        #0x6a88 [61feffeb]
0x7100: mov       r2, #0 [0020a0e3]
0x7104: mov       r0, #0x81 [8100a0e3]
0x7108: ldr       r1, [pc, #0x2c] [2c109fe5]
0x710c: mov       r3, r4 [0430a0e1]
0x7110: str       r2, [sp] [00208de5]
0x7114: str       r2, [sp, #4] [04208de5]
0x7118: bl        #0x7118 [feffffeb] ; reloc=backup_logrec/type28
0x711c: mvn       r0, #0xf [0f00e0e3]
0x7120: sub       sp, fp, #0x10 [10d04be2]
0x7124: ldm       sp, {r4, fp, sp, pc} [10a89de8]
0x7128: andeq     r0, r0, ip, asr #1 [cc000000] ; reloc=(unnamed)/type2
0x712c: eorseq    r0, lr, r6, ror #2 [66013e00]
0x7130: andeq     r0, r0, r0, ror #25 [e00c0000] ; reloc=(unnamed)/type2
0x7134: andeq     r0, r0, r7, ror #6 [67030000] ; reloc=(unnamed)/type2
0x7138: strheq    r0, [r0], -sp [bd0d0000] ; reloc=(unnamed)/type2
0x713c: andeq     r0, r0, r8, ror #27 [e80d0000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_atonx at 0x7250 (132 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x7250: mov       ip, sp [0dc0a0e1]
0x7254: push      {fp, ip, lr, pc} [00d82de9]
0x7258: sub       fp, ip, #4 [04b04ce2]
0x725c: mov       r3, r0 [0030a0e1]
0x7260: mov       r0, #0 [0000a0e3]
0x7264: b         #0x72c8 [170000ea]
0x7268: ldrb      r2, [r3] [0020d3e5]
0x726c: sub       r1, r1, #1 [011041e2]
0x7270: cmp       r2, #0 [000052e3]
0x7274: beq       #0x72c8 [1300000a]
0x7278: sub       ip, r2, #0x30 [30c042e2]
0x727c: lsl       r0, r0, #4 [0002a0e1]
0x7280: uxtb      ip, ip [7cc0efe6]
0x7284: cmp       ip, #9 [09005ce3]
0x7288: movls     r2, ip [0c20a091]
0x728c: bls       #0x72c0 [0b00009a]
0x7290: sub       ip, r2, #0x61 [61c042e2]
0x7294: uxtb      ip, ip [7cc0efe6]
0x7298: cmp       ip, #5 [05005ce3]
0x729c: subls     r2, r2, #0x57 [57204292]
0x72a0: bls       #0x72bc [0500009a]
0x72a4: sub       ip, r2, #0x41 [41c042e2]
0x72a8: uxtb      ip, ip [7cc0efe6]
0x72ac: cmp       ip, #5 [05005ce3]
0x72b0: movhi     r2, #0 [0020a083]
0x72b4: bhi       #0x72c0 [0100008a]
0x72b8: sub       r2, r2, #0x37 [372042e2]
0x72bc: uxtb      r2, r2 [7220efe6]
0x72c0: orr       r0, r2, r0 [000082e1]
0x72c4: add       r3, r3, #1 [013083e2]
0x72c8: cmp       r1, #0 [000051e3]
0x72cc: bne       #0x7268 [e5ffff1a]
0x72d0: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_senser_dump_req_packet at 0x72d4 (428 bytes, ARM)

Calls:
- 0x72e8 -> 0x72e8 (printk/type28).
- 0x72f0 -> 0x72f0 (printk/type28).
- 0x72fc -> 0x72fc (printk/type28).
- 0x7308 -> 0x7308 (printk/type28).
- 0x7314 -> 0x7314 (printk/type28).
- 0x7320 -> 0x7320 (printk/type28).
- 0x732c -> 0x732c (printk/type28).
- 0x7338 -> 0x7338 (printk/type28).
- 0x7344 -> 0x7344 (printk/type28).
- 0x7350 -> 0x7350 (printk/type28).
- 0x735c -> 0x735c (printk/type28).
- 0x7368 -> 0x7368 (printk/type28).
- 0x7374 -> 0x7374 (printk/type28).
- 0x7380 -> 0x7380 (printk/type28).
- 0x738c -> 0x738c (printk/type28).
- 0x73a0 -> 0x73a0 (printk/type28).
- 0x73b8 -> 0x73b8 (arch_phys_to_noncache/type28).
- 0x73c4 -> 0x73c4 (printk/type28).
- 0x73e0 -> 0x73e0 (printk/type28).
- 0x73ec -> 0x73ec (printk/type28).
- 0x7400 -> 0x7400 (printk/type28).
- 0x7424 -> 0x7424 (printk/type28).

Literal references:
- 0x72e4 -> 0x742c; word 00000dfc; (unnamed)/type2.
- 0x72ec -> 0x7430; word 00000e2c; (unnamed)/type2.
- 0x72f8 -> 0x7434; word 00000e56; (unnamed)/type2.
- 0x7304 -> 0x7438; word 00000e6a; (unnamed)/type2.
- 0x7310 -> 0x743c; word 00000e7e; (unnamed)/type2.
- 0x731c -> 0x7440; word 00000e92; (unnamed)/type2.
- 0x7328 -> 0x7444; word 00000ea6; (unnamed)/type2.
- 0x7334 -> 0x7448; word 00000eba; (unnamed)/type2.
- 0x7340 -> 0x744c; word 00000ece; (unnamed)/type2.
- 0x734c -> 0x7450; word 00000ee2; (unnamed)/type2.
- 0x7358 -> 0x7454; word 00000ef6; (unnamed)/type2.
- 0x7364 -> 0x7458; word 00000f0a; (unnamed)/type2.
- 0x7370 -> 0x745c; word 00000f1e; (unnamed)/type2.
- 0x737c -> 0x7460; word 00000f32; (unnamed)/type2.
- 0x7384 -> 0x7464; word 00000f46; (unnamed)/type2.
- 0x739c -> 0x7468; word 00000f5a; (unnamed)/type2.
- 0x73b0 -> 0x746c; word 00000f79; (unnamed)/type2.
- 0x73c0 -> 0x7470; word 00000f60; (unnamed)/type2.
- 0x73d8 -> 0x7474; word 00000f89; (unnamed)/type2.
- 0x73e4 -> 0x7478; word 00000f8f; (unnamed)/type2.
- 0x73fc -> 0x747c; word 00000f95; (unnamed)/type2.
- 0x7420 -> 0x747c; word 00000f95; (unnamed)/type2.

~~~asm
0x72d4: mov       ip, sp [0dc0a0e1]
0x72d8: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x72dc: sub       fp, ip, #4 [04b04ce2]
0x72e0: mov       r4, r0 [0040a0e1]
0x72e4: ldr       r0, [pc, #0x140] [40019fe5]
0x72e8: bl        #0x72e8 [feffffeb] ; reloc=printk/type28
0x72ec: ldr       r0, [pc, #0x13c] [3c019fe5]
0x72f0: bl        #0x72f0 [feffffeb] ; reloc=printk/type28
0x72f4: ldrb      r1, [r4] [0010d4e5]
0x72f8: ldr       r0, [pc, #0x134] [34019fe5]
0x72fc: bl        #0x72fc [feffffeb] ; reloc=printk/type28
0x7300: ldrb      r1, [r4, #1] [0110d4e5]
0x7304: ldr       r0, [pc, #0x12c] [2c019fe5]
0x7308: bl        #0x7308 [feffffeb] ; reloc=printk/type28
0x730c: ldrh      r1, [r4, #2] [b210d4e1]
0x7310: ldr       r0, [pc, #0x124] [24019fe5]
0x7314: bl        #0x7314 [feffffeb] ; reloc=printk/type28
0x7318: ldr       r1, [r4, #4] [041094e5]
0x731c: ldr       r0, [pc, #0x11c] [1c019fe5]
0x7320: bl        #0x7320 [feffffeb] ; reloc=printk/type28
0x7324: ldrh      r1, [r4, #8] [b810d4e1]
0x7328: ldr       r0, [pc, #0x114] [14019fe5]
0x732c: bl        #0x732c [feffffeb] ; reloc=printk/type28
0x7330: ldrh      r1, [r4, #0xa] [ba10d4e1]
0x7334: ldr       r0, [pc, #0x10c] [0c019fe5]
0x7338: bl        #0x7338 [feffffeb] ; reloc=printk/type28
0x733c: ldrb      r1, [r4, #0xc] [0c10d4e5]
0x7340: ldr       r0, [pc, #0x104] [04019fe5]
0x7344: bl        #0x7344 [feffffeb] ; reloc=printk/type28
0x7348: ldrb      r1, [r4, #0xd] [0d10d4e5]
0x734c: ldr       r0, [pc, #0xfc] [fc009fe5]
0x7350: bl        #0x7350 [feffffeb] ; reloc=printk/type28
0x7354: ldrh      r1, [r4, #0xe] [be10d4e1]
0x7358: ldr       r0, [pc, #0xf4] [f4009fe5]
0x735c: bl        #0x735c [feffffeb] ; reloc=printk/type28
0x7360: ldr       r1, [r4, #0x10] [101094e5]
0x7364: ldr       r0, [pc, #0xec] [ec009fe5]
0x7368: bl        #0x7368 [feffffeb] ; reloc=printk/type28
0x736c: ldr       r1, [r4, #0x14] [141094e5]
0x7370: ldr       r0, [pc, #0xe4] [e4009fe5]
0x7374: bl        #0x7374 [feffffeb] ; reloc=printk/type28
0x7378: ldrh      r1, [r4, #0x18] [b811d4e1]
0x737c: ldr       r0, [pc, #0xdc] [dc009fe5]
0x7380: bl        #0x7380 [feffffeb] ; reloc=printk/type28
0x7384: ldr       r0, [pc, #0xd8] [d8009fe5]
0x7388: ldrh      r1, [r4, #0x1a] [ba11d4e1]
0x738c: bl        #0x738c [feffffeb] ; reloc=printk/type28
0x7390: ldrb      r3, [r4, #0xc] [0c30d4e5]
0x7394: cmp       r3, #0 [000053e3]
0x7398: bne       #0x7420 [2000001a]
0x739c: ldr       r0, [pc, #0xc4] [c4009fe5]
0x73a0: bl        #0x73a0 [feffffeb] ; reloc=printk/type28
0x73a4: ldr       r0, [r4, #0x10] [100094e5]
0x73a8: cmp       r0, #0 [000050e3]
0x73ac: addeq     r6, r4, #0x1c [1c608402]
0x73b0: ldreq     r0, [pc, #0xb4] [b4009f05]
0x73b4: beq       #0x73c4 [0200000a]
0x73b8: bl        #0x73b8 [feffffeb] ; reloc=arch_phys_to_noncache/type28
0x73bc: mov       r6, r0 [0060a0e1]
0x73c0: ldr       r0, [pc, #0xa8] [a8009fe5]
0x73c4: bl        #0x73c4 [feffffeb] ; reloc=printk/type28
0x73c8: mov       r5, #0 [0050a0e3]
0x73cc: b         #0x7414 [100000ea]
0x73d0: tst       r5, #0xf [0f0015e3]
0x73d4: bne       #0x73e4 [0200001a]
0x73d8: ldr       r0, [pc, #0x94] [94009fe5]
0x73dc: mov       r1, r5 [0510a0e1]
0x73e0: bl        #0x73e0 [feffffeb] ; reloc=printk/type28
0x73e4: ldr       r0, [pc, #0x8c] [8c009fe5]
0x73e8: ldrb      r1, [r6, r5] [0510d6e7]
0x73ec: bl        #0x73ec [feffffeb] ; reloc=printk/type28
0x73f0: and       r3, r5, #0xf [0f3005e2]
0x73f4: cmp       r3, #0xf [0f0053e3]
0x73f8: bne       #0x7404 [0100001a]
0x73fc: ldr       r0, [pc, #0x78] [78009fe5]
0x7400: bl        #0x7400 [feffffeb] ; reloc=printk/type28
0x7404: movw      r3, #0x401 [013400e3]
0x7408: cmp       r5, r3 [030055e1]
0x740c: beq       #0x7420 [0300000a]
0x7410: add       r5, r5, #1 [015085e2]
0x7414: ldr       r3, [r4, #0x14] [143094e5]
0x7418: cmp       r5, r3 [030055e1]
0x741c: blo       #0x73d0 [ebffff3a]
0x7420: ldr       r0, [pc, #0x54] [54009fe5]
0x7424: bl        #0x7424 [feffffeb] ; reloc=printk/type28
0x7428: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x742c: strdeq    r0, r1, [r0], -ip [fc0d0000] ; reloc=(unnamed)/type2
0x7430: andeq     r0, r0, ip, lsr #28 [2c0e0000] ; reloc=(unnamed)/type2
0x7434: andeq     r0, r0, r6, asr lr [560e0000] ; reloc=(unnamed)/type2
0x7438: andeq     r0, r0, sl, ror #28 [6a0e0000] ; reloc=(unnamed)/type2
0x743c: andeq     r0, r0, lr, ror lr [7e0e0000] ; reloc=(unnamed)/type2
0x7440: muleq     r0, r2, lr [920e0000] ; reloc=(unnamed)/type2
0x7444: andeq     r0, r0, r6, lsr #29 [a60e0000] ; reloc=(unnamed)/type2
0x7448: strheq    r0, [r0], -sl [ba0e0000] ; reloc=(unnamed)/type2
0x744c: andeq     r0, r0, lr, asr #29 [ce0e0000] ; reloc=(unnamed)/type2
0x7450: andeq     r0, r0, r2, ror #29 [e20e0000] ; reloc=(unnamed)/type2
0x7454: strdeq    r0, r1, [r0], -r6 [f60e0000] ; reloc=(unnamed)/type2
0x7458: andeq     r0, r0, sl, lsl #30 [0a0f0000] ; reloc=(unnamed)/type2
0x745c: andeq     r0, r0, lr, lsl pc [1e0f0000] ; reloc=(unnamed)/type2
0x7460: andeq     r0, r0, r2, lsr pc [320f0000] ; reloc=(unnamed)/type2
0x7464: andeq     r0, r0, r6, asr #30 [460f0000] ; reloc=(unnamed)/type2
0x7468: andeq     r0, r0, sl, asr pc [5a0f0000] ; reloc=(unnamed)/type2
0x746c: andeq     r0, r0, sb, ror pc [790f0000] ; reloc=(unnamed)/type2
0x7470: andeq     r0, r0, r0, ror #30 [600f0000] ; reloc=(unnamed)/type2
0x7474: andeq     r0, r0, sb, lsl #31 [890f0000] ; reloc=(unnamed)/type2
0x7478: andeq     r0, r0, pc, lsl #31 [8f0f0000] ; reloc=(unnamed)/type2
0x747c: muleq     r0, r5, pc [950f0000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_dump_res_packet at 0x7480 (348 bytes, ARM)

Calls:
- 0x7494 -> 0x7494 (printk/type28).
- 0x749c -> 0x749c (printk/type28).
- 0x74a8 -> 0x74a8 (printk/type28).
- 0x74b4 -> 0x74b4 (printk/type28).
- 0x74c0 -> 0x74c0 (printk/type28).
- 0x74cc -> 0x74cc (printk/type28).
- 0x74d8 -> 0x74d8 (printk/type28).
- 0x74e4 -> 0x74e4 (printk/type28).
- 0x74f0 -> 0x74f0 (printk/type28).
- 0x74fc -> 0x74fc (printk/type28).
- 0x7510 -> 0x7510 (printk/type28).
- 0x7528 -> 0x7528 (arch_phys_to_noncache/type28).
- 0x7534 -> 0x7534 (printk/type28).
- 0x7550 -> 0x7550 (printk/type28).
- 0x755c -> 0x755c (printk/type28).
- 0x7570 -> 0x7570 (printk/type28).
- 0x7594 -> 0x7594 (printk/type28).

Literal references:
- 0x7490 -> 0x759c; word 00000f97; (unnamed)/type2.
- 0x7498 -> 0x75a0; word 00000e2c; (unnamed)/type2.
- 0x74a4 -> 0x75a4; word 00000e56; (unnamed)/type2.
- 0x74b0 -> 0x75a8; word 00000e6a; (unnamed)/type2.
- 0x74bc -> 0x75ac; word 00000e7e; (unnamed)/type2.
- 0x74c8 -> 0x75b0; word 00000ece; (unnamed)/type2.
- 0x74d4 -> 0x75b4; word 00000fc8; (unnamed)/type2.
- 0x74e0 -> 0x75b8; word 00000ef6; (unnamed)/type2.
- 0x74ec -> 0x75bc; word 00000f0a; (unnamed)/type2.
- 0x74f4 -> 0x75c0; word 00000f1e; (unnamed)/type2.
- 0x750c -> 0x75c4; word 00000f5a; (unnamed)/type2.
- 0x7520 -> 0x75c8; word 00000f79; (unnamed)/type2.
- 0x7530 -> 0x75cc; word 00000f60; (unnamed)/type2.
- 0x7548 -> 0x75d0; word 00000f89; (unnamed)/type2.
- 0x7554 -> 0x75d4; word 00000f8f; (unnamed)/type2.
- 0x756c -> 0x75d8; word 00000f95; (unnamed)/type2.
- 0x7590 -> 0x75d8; word 00000f95; (unnamed)/type2.

~~~asm
0x7480: mov       ip, sp [0dc0a0e1]
0x7484: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x7488: sub       fp, ip, #4 [04b04ce2]
0x748c: mov       r4, r0 [0040a0e1]
0x7490: ldr       r0, [pc, #0x104] [04019fe5]
0x7494: bl        #0x7494 [feffffeb] ; reloc=printk/type28
0x7498: ldr       r0, [pc, #0x100] [00019fe5]
0x749c: bl        #0x749c [feffffeb] ; reloc=printk/type28
0x74a0: ldrb      r1, [r4] [0010d4e5]
0x74a4: ldr       r0, [pc, #0xf8] [f8009fe5]
0x74a8: bl        #0x74a8 [feffffeb] ; reloc=printk/type28
0x74ac: ldrb      r1, [r4, #1] [0110d4e5]
0x74b0: ldr       r0, [pc, #0xf0] [f0009fe5]
0x74b4: bl        #0x74b4 [feffffeb] ; reloc=printk/type28
0x74b8: ldrh      r1, [r4, #2] [b210d4e1]
0x74bc: ldr       r0, [pc, #0xe8] [e8009fe5]
0x74c0: bl        #0x74c0 [feffffeb] ; reloc=printk/type28
0x74c4: ldrb      r1, [r4, #4] [0410d4e5]
0x74c8: ldr       r0, [pc, #0xe0] [e0009fe5]
0x74cc: bl        #0x74cc [feffffeb] ; reloc=printk/type28
0x74d0: ldrb      r1, [r4, #5] [0510d4e5]
0x74d4: ldr       r0, [pc, #0xd8] [d8009fe5]
0x74d8: bl        #0x74d8 [feffffeb] ; reloc=printk/type28
0x74dc: ldrh      r1, [r4, #6] [b610d4e1]
0x74e0: ldr       r0, [pc, #0xd0] [d0009fe5]
0x74e4: bl        #0x74e4 [feffffeb] ; reloc=printk/type28
0x74e8: ldr       r1, [r4, #8] [081094e5]
0x74ec: ldr       r0, [pc, #0xc8] [c8009fe5]
0x74f0: bl        #0x74f0 [feffffeb] ; reloc=printk/type28
0x74f4: ldr       r0, [pc, #0xc4] [c4009fe5]
0x74f8: ldr       r1, [r4, #0xc] [0c1094e5]
0x74fc: bl        #0x74fc [feffffeb] ; reloc=printk/type28
0x7500: ldrb      r3, [r4, #0xc] [0c30d4e5]
0x7504: cmp       r3, #0 [000053e3]
0x7508: bne       #0x7590 [2000001a]
0x750c: ldr       r0, [pc, #0xb0] [b0009fe5]
0x7510: bl        #0x7510 [feffffeb] ; reloc=printk/type28
0x7514: ldr       r0, [r4, #8] [080094e5]
0x7518: cmp       r0, #0 [000050e3]
0x751c: addeq     r6, r4, #0x10 [10608402]
0x7520: ldreq     r0, [pc, #0xa0] [a0009f05]
0x7524: beq       #0x7534 [0200000a]
0x7528: bl        #0x7528 [feffffeb] ; reloc=arch_phys_to_noncache/type28
0x752c: mov       r6, r0 [0060a0e1]
0x7530: ldr       r0, [pc, #0x94] [94009fe5]
0x7534: bl        #0x7534 [feffffeb] ; reloc=printk/type28
0x7538: mov       r5, #0 [0050a0e3]
0x753c: b         #0x7584 [100000ea]
0x7540: tst       r5, #0xf [0f0015e3]
0x7544: bne       #0x7554 [0200001a]
0x7548: ldr       r0, [pc, #0x80] [80009fe5]
0x754c: mov       r1, r5 [0510a0e1]
0x7550: bl        #0x7550 [feffffeb] ; reloc=printk/type28
0x7554: ldr       r0, [pc, #0x78] [78009fe5]
0x7558: ldrb      r1, [r6, r5] [0510d6e7]
0x755c: bl        #0x755c [feffffeb] ; reloc=printk/type28
0x7560: and       r3, r5, #0xf [0f3005e2]
0x7564: cmp       r3, #0xf [0f0053e3]
0x7568: bne       #0x7574 [0100001a]
0x756c: ldr       r0, [pc, #0x64] [64009fe5]
0x7570: bl        #0x7570 [feffffeb] ; reloc=printk/type28
0x7574: movw      r3, #0x401 [013400e3]
0x7578: cmp       r5, r3 [030055e1]
0x757c: beq       #0x7590 [0300000a]
0x7580: add       r5, r5, #1 [015085e2]
0x7584: ldr       r3, [r4, #0xc] [0c3094e5]
0x7588: cmp       r5, r3 [030055e1]
0x758c: blo       #0x7540 [ebffff3a]
0x7590: ldr       r0, [pc, #0x40] [40009fe5]
0x7594: bl        #0x7594 [feffffeb] ; reloc=printk/type28
0x7598: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x759c: muleq     r0, r7, pc [970f0000] ; reloc=(unnamed)/type2
0x75a0: andeq     r0, r0, ip, lsr #28 [2c0e0000] ; reloc=(unnamed)/type2
0x75a4: andeq     r0, r0, r6, asr lr [560e0000] ; reloc=(unnamed)/type2
0x75a8: andeq     r0, r0, sl, ror #28 [6a0e0000] ; reloc=(unnamed)/type2
0x75ac: andeq     r0, r0, lr, ror lr [7e0e0000] ; reloc=(unnamed)/type2
0x75b0: andeq     r0, r0, lr, asr #29 [ce0e0000] ; reloc=(unnamed)/type2
0x75b4: andeq     r0, r0, r8, asr #31 [c80f0000] ; reloc=(unnamed)/type2
0x75b8: strdeq    r0, r1, [r0], -r6 [f60e0000] ; reloc=(unnamed)/type2
0x75bc: andeq     r0, r0, sl, lsl #30 [0a0f0000] ; reloc=(unnamed)/type2
0x75c0: andeq     r0, r0, lr, lsl pc [1e0f0000] ; reloc=(unnamed)/type2
0x75c4: andeq     r0, r0, sl, asr pc [5a0f0000] ; reloc=(unnamed)/type2
0x75c8: andeq     r0, r0, sb, ror pc [790f0000] ; reloc=(unnamed)/type2
0x75cc: andeq     r0, r0, r0, ror #30 [600f0000] ; reloc=(unnamed)/type2
0x75d0: andeq     r0, r0, sb, lsl #31 [890f0000] ; reloc=(unnamed)/type2
0x75d4: andeq     r0, r0, pc, lsl #31 [8f0f0000] ; reloc=(unnamed)/type2
0x75d8: muleq     r0, r5, pc [950f0000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_set_error at 0x75dc (48 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x75dc: mov       ip, sp [0dc0a0e1]
0x75e0: push      {fp, ip, lr, pc} [00d82de9]
0x75e4: sub       fp, ip, #4 [04b04ce2]
0x75e8: mov       r3, #0 [0030a0e3]
0x75ec: strb      r1, [r0, #1] [0110c0e5]
0x75f0: strb      r3, [r0] [0030c0e5]
0x75f4: strb      r3, [r0, #4] [0430c0e5]
0x75f8: strb      r3, [r0, #5] [0530c0e5]
0x75fc: strh      r3, [r0, #6] [b630c0e1]
0x7600: str       r3, [r0, #8] [083080e5]
0x7604: str       r3, [r0, #0xc] [0c3080e5]
0x7608: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_senser_set_notify_address at 0x760c (52 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x760c: mov       ip, sp [0dc0a0e1]
0x7610: push      {fp, ip, lr, pc} [00d82de9]
0x7614: sub       fp, ip, #4 [04b04ce2]
0x7618: mov       ip, #2 [02c0a0e3]
0x761c: strb      r1, [r0, #1] [0110c0e5]
0x7620: strb      ip, [r0] [00c0c0e5]
0x7624: mov       r1, #0 [0010a0e3]
0x7628: str       r2, [r0, #8] [082080e5]
0x762c: strb      r1, [r0, #4] [0410c0e5]
0x7630: strb      r1, [r0, #5] [0510c0e5]
0x7634: strh      r1, [r0, #6] [b610c0e1]
0x7638: str       r3, [r0, #0xc] [0c3080e5]
0x763c: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_senser_set_process_end at 0x7640 (52 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x7640: mov       ip, sp [0dc0a0e1]
0x7644: push      {fp, ip, lr, pc} [00d82de9]
0x7648: sub       fp, ip, #4 [04b04ce2]
0x764c: mov       ip, #8 [08c0a0e3]
0x7650: strb      r1, [r0, #1] [0110c0e5]
0x7654: strb      ip, [r0] [00c0c0e5]
0x7658: mov       r1, #0 [0010a0e3]
0x765c: str       r2, [r0, #8] [082080e5]
0x7660: strb      r1, [r0, #4] [0410c0e5]
0x7664: strb      r1, [r0, #5] [0510c0e5]
0x7668: strh      r1, [r0, #6] [b610c0e1]
0x766c: str       r3, [r0, #0xc] [0c3080e5]
0x7670: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_senser_set_finish_delete_data at 0x7674 (52 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x7674: mov       ip, sp [0dc0a0e1]
0x7678: push      {fp, ip, lr, pc} [00d82de9]
0x767c: sub       fp, ip, #4 [04b04ce2]
0x7680: mov       r3, #0x20 [2030a0e3]
0x7684: strb      r1, [r0, #1] [0110c0e5]
0x7688: strb      r3, [r0] [0030c0e5]
0x768c: mov       r3, #0 [0030a0e3]
0x7690: strb      r3, [r0, #4] [0430c0e5]
0x7694: strb      r3, [r0, #5] [0530c0e5]
0x7698: strh      r3, [r0, #6] [b630c0e1]
0x769c: str       r3, [r0, #8] [083080e5]
0x76a0: str       r3, [r0, #0xc] [0c3080e5]
0x76a4: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_senser_malloc at 0x76a8 (1108 bytes, ARM)

Calls:
- 0x76fc -> 0x7140 (no relocation).
- 0x7728 -> 0x7728 (osal_dynamic_id/type28).
- 0x7754 -> 0x7140 (no relocation).
- 0x7774 -> 0x7774 (backup_logrec/type28).
- 0x778c -> 0x778c (osal_valloc_msg_wait/type28).
- 0x77b8 -> 0x7140 (no relocation).
- 0x7818 -> 0x7818 (osal_snd_msg/type28).
- 0x7848 -> 0x7140 (no relocation).
- 0x7864 -> 0x7864 (backup_logrec/type28).
- 0x7870 -> 0x7870 (osal_free_msg/type28).
- 0x7894 -> 0x7140 (no relocation).
- 0x78b4 -> 0x78b4 (backup_logrec/type28).
- 0x78c8 -> 0x78c8 (osal_rcv_msg_tmo/type28).
- 0x78f4 -> 0x7140 (no relocation).
- 0x7950 -> 0x7140 (no relocation).
- 0x796c -> 0x796c (backup_logrec/type28).
- 0x79a0 -> 0x7140 (no relocation).
- 0x79bc -> 0x79bc (backup_logrec/type28).
- 0x79cc -> 0x79cc (arch_phys_to_cache/type28).
- 0x79e0 -> 0x79e0 (___dma_single_cpu_to_dev/type28).
- 0x7a08 -> 0x7a08 (osal_free_msg/type28).
- 0x7a34 -> 0x7140 (no relocation).
- 0x7a54 -> 0x7a54 (backup_logrec/type28).
- 0x7a64 -> 0x7a64 (osal_dynamic_id/type28).
- 0x7a90 -> 0x7140 (no relocation).
- 0x7ab0 -> 0x7ab0 (backup_logrec/type28).

Literal references:
- 0x76d8 -> 0x7ac0; word 00000ffb; (unnamed)/type2.
- 0x76f0 -> 0x7ac4; word 0000037b; (unnamed)/type2.
- 0x76f8 -> 0x7ac8; word 00000fdc; (unnamed)/type2.
- 0x770c -> 0x7acc; word 00001000; (unnamed)/type2.
- 0x7734 -> 0x7ac0; word 00000ffb; (unnamed)/type2.
- 0x7748 -> 0x7ac4; word 0000037b; (unnamed)/type2.
- 0x7750 -> 0x7ad0; word 00001015; (unnamed)/type2.
- 0x7760 -> 0x7acc; word 00001000; (unnamed)/type2.
- 0x777c -> 0x7ad4; word 0061003c; no relocation.
- 0x7798 -> 0x7ac0; word 00000ffb; (unnamed)/type2.
- 0x77ac -> 0x7ac4; word 0000037b; (unnamed)/type2.
- 0x77b4 -> 0x7ad8; word 00001042; (unnamed)/type2.
- 0x77c8 -> 0x7acc; word 00001000; (unnamed)/type2.
- 0x77e0 -> 0x7ad4; word 0061003c; no relocation.
- 0x77f4 -> 0x7adc; word 001a3917; no relocation.
- 0x7824 -> 0x7ac0; word 00000ffb; (unnamed)/type2.
- 0x782c -> 0x7ac4; word 0000037b; (unnamed)/type2.
- 0x7838 -> 0x7ae0; word 0000106c; (unnamed)/type2.
- 0x7854 -> 0x7acc; word 00001000; (unnamed)/type2.
- 0x7868 -> 0x7ad4; word 0061003c; no relocation.
- 0x7888 -> 0x7ae4; word 00001093; (unnamed)/type2.
- 0x78a0 -> 0x7acc; word 00001000; (unnamed)/type2.
- 0x78d4 -> 0x7ac0; word 00000ffb; (unnamed)/type2.
- 0x78e8 -> 0x7ac4; word 0000037b; (unnamed)/type2.
- 0x78f0 -> 0x7ae8; word 000010bb; (unnamed)/type2.
- 0x7904 -> 0x7acc; word 00001000; (unnamed)/type2.
- 0x7924 -> 0x7ac0; word 00000ffb; (unnamed)/type2.
- 0x7944 -> 0x7ac4; word 0000037b; (unnamed)/type2.
- 0x794c -> 0x7aec; word 000010e6; (unnamed)/type2.
- 0x795c -> 0x7acc; word 00001000; (unnamed)/type2.
- 0x7980 -> 0x7ac0; word 00000ffb; (unnamed)/type2.
- 0x7990 -> 0x7ac4; word 0000037b; (unnamed)/type2.
- 0x799c -> 0x7af0; word 00001109; (unnamed)/type2.
- 0x79b0 -> 0x7acc; word 00001000; (unnamed)/type2.
- 0x79e4 -> 0x7adc; word 001a3917; no relocation.
- 0x7a14 -> 0x7ac0; word 00000ffb; (unnamed)/type2.
- 0x7a28 -> 0x7ac4; word 0000037b; (unnamed)/type2.
- 0x7a30 -> 0x7af4; word 00001136; (unnamed)/type2.
- 0x7a38 -> 0x7acc; word 00001000; (unnamed)/type2.
- 0x7a70 -> 0x7ac0; word 00000ffb; (unnamed)/type2.
- 0x7a84 -> 0x7ac4; word 0000037b; (unnamed)/type2.
- 0x7a8c -> 0x7af8; word 0000115e; (unnamed)/type2.
- 0x7a94 -> 0x7acc; word 00001000; (unnamed)/type2.

~~~asm
0x76a8: mov       ip, sp [0dc0a0e1]
0x76ac: push      {r4, r5, r6, r7, r8, fp, ip, lr, pc} [f0d92de9]
0x76b0: sub       fp, ip, #4 [04b04ce2]
0x76b4: sub       sp, sp, #0x24 [24d04de2]
0x76b8: ldr       r3, [r0, #0xc] [0c3090e5]
0x76bc: mov       r4, r0 [0040a0e1]
0x76c0: mov       r8, r1 [0180a0e1]
0x76c4: cmp       r3, #0 [000053e3]
0x76c8: bne       #0x76d8 [0200001a]
0x76cc: ldr       r6, [r0] [006090e5]
0x76d0: cmp       r6, #0 [000056e3]
0x76d4: beq       #0x771c [1000000a]
0x76d8: ldr       r3, [pc, #0x3e0] [e0339fe5]
0x76dc: mov       r5, #0 [0050a0e3]
0x76e0: mov       r0, #0x3e [3e00a0e3]
0x76e4: mov       r1, #0 [0010a0e3]
0x76e8: mov       r2, #1 [0120a0e3]
0x76ec: str       r3, [sp] [00308de5]
0x76f0: ldr       r3, [pc, #0x3cc] [cc339fe5]
0x76f4: str       r3, [sp, #4] [04308de5]
0x76f8: ldr       r3, [pc, #0x3c8] [c8339fe5]
0x76fc: bl        #0x7140 [8ffeffeb]
0x7700: str       r5, [sp] [00508de5]
0x7704: str       r5, [sp, #4] [04508de5]
0x7708: mov       r0, #0x81 [8100a0e3]
0x770c: ldr       r1, [pc, #0x3b8] [b8139fe5]
0x7710: mov       r2, r5 [0520a0e1]
0x7714: mov       r3, r5 [0530a0e1]
0x7718: b         #0x7ab0 [e40000ea]
0x771c: mov       r0, #0x2a [2a00a0e3]
0x7720: mov       r1, #0x3e [3e10a0e3]
0x7724: sub       r2, fp, #0x28 [28204be2]
0x7728: bl        #0x7728 [feffffeb] ; reloc=osal_dynamic_id/type28
0x772c: subs      r5, r0, #0 [005050e2]
0x7730: beq       #0x777c [1100000a]
0x7734: ldr       r3, [pc, #0x384] [84339fe5]
0x7738: mov       r0, #0x3e [3e00a0e3]
0x773c: mov       r1, r6 [0610a0e1]
0x7740: mov       r2, #1 [0120a0e3]
0x7744: str       r3, [sp] [00308de5]
0x7748: ldr       r3, [pc, #0x374] [74339fe5]
0x774c: stmib     sp, {r3, r5} [28008de9]
0x7750: ldr       r3, [pc, #0x378] [78339fe5]
0x7754: bl        #0x7140 [79feffeb]
0x7758: mov       r3, r5 [0530a0e1]
0x775c: mov       r0, #0x81 [8100a0e3]
0x7760: ldr       r1, [pc, #0x364] [64139fe5]
0x7764: mov       r2, #1 [0120a0e3]
0x7768: str       r6, [sp] [00608de5]
0x776c: str       r6, [sp, #4] [04608de5]
0x7770: mov       r5, r6 [0650a0e1]
0x7774: bl        #0x7774 [feffffeb] ; reloc=backup_logrec/type28
0x7778: b         #0x7ab4 [cd0000ea]
0x777c: ldr       r0, [pc, #0x350] [50039fe5]
0x7780: sub       r1, fp, #0x2c [2c104be2]
0x7784: mov       r2, #0x18 [1820a0e3]
0x7788: mov       r3, #1 [0130a0e3]
0x778c: bl        #0x778c [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x7790: subs      r7, r0, #0 [007050e2]
0x7794: beq       #0x77d8 [0f00000a]
0x7798: ldr       r3, [pc, #0x320] [20339fe5]
0x779c: mov       r0, #0x3e [3e00a0e3]
0x77a0: mov       r1, r5 [0510a0e1]
0x77a4: mov       r2, #1 [0120a0e3]
0x77a8: str       r3, [sp] [00308de5]
0x77ac: ldr       r3, [pc, #0x310] [10339fe5]
0x77b0: stmib     sp, {r3, r7} [88008de9]
0x77b4: ldr       r3, [pc, #0x31c] [1c339fe5]
0x77b8: bl        #0x7140 [60feffeb]
0x77bc: str       r5, [sp] [00508de5]
0x77c0: str       r5, [sp, #4] [04508de5]
0x77c4: mov       r0, #0x81 [8100a0e3]
0x77c8: ldr       r1, [pc, #0x2fc] [fc129fe5]
0x77cc: mov       r2, #2 [0220a0e3]
0x77d0: mov       r3, r7 [0730a0e1]
0x77d4: b         #0x7a54 [9e0000ea]
0x77d8: ldr       r2, [fp, #-0x28] [28201be5]
0x77dc: ldr       r3, [fp, #-0x2c] [2c301be5]
0x77e0: ldr       r0, [pc, #0x2ec] [ec029fe5]
0x77e4: str       r2, [r3, #-4] [042003e5]
0x77e8: mov       r2, #1 [0120a0e3]
0x77ec: ldr       r3, [fp, #-0x2c] [2c301be5]
0x77f0: strh      r2, [r3] [b020c3e1]
0x77f4: ldr       r2, [pc, #0x2e0] [e0229fe5]
0x77f8: str       r7, [r3, #8] [087083e5]
0x77fc: strh      r8, [r3, #0x14] [b481c3e1]
0x7800: str       r2, [r3, #4] [042083e5]
0x7804: movw      r2, #0xe678 [78260ee3]
0x7808: ldr       r1, [fp, #-0x2c] [2c101be5]
0x780c: str       r2, [r3, #0xc] [0c2083e5]
0x7810: mov       r2, #1 [0120a0e3]
0x7814: strh      r2, [r3, #0x16] [b621c3e1]
0x7818: bl        #0x7818 [feffffeb] ; reloc=osal_snd_msg/type28
0x781c: subs      r5, r0, #0 [005050e2]
0x7820: beq       #0x78bc [2500000a]
0x7824: ldr       r4, [pc, #0x294] [94429fe5]
0x7828: mov       r0, #0x3e [3e00a0e3]
0x782c: ldr       r6, [pc, #0x290] [90629fe5]
0x7830: mov       r1, r7 [0710a0e1]
0x7834: mov       r2, #1 [0120a0e3]
0x7838: ldr       r3, [pc, #0x2a0] [a0329fe5]
0x783c: str       r5, [sp, #8] [08508de5]
0x7840: str       r4, [sp] [00408de5]
0x7844: str       r6, [sp, #4] [04608de5]
0x7848: bl        #0x7140 [3cfeffeb]
0x784c: mov       r3, r5 [0530a0e1]
0x7850: mov       r0, #0x81 [8100a0e3]
0x7854: ldr       r1, [pc, #0x270] [70129fe5]
0x7858: mov       r2, #3 [0320a0e3]
0x785c: str       r7, [sp] [00708de5]
0x7860: str       r7, [sp, #4] [04708de5]
0x7864: bl        #0x7864 [feffffeb] ; reloc=backup_logrec/type28
0x7868: ldr       r0, [pc, #0x264] [64029fe5]
0x786c: ldr       r1, [fp, #-0x2c] [2c101be5]
0x7870: bl        #0x7870 [feffffeb] ; reloc=osal_free_msg/type28
0x7874: subs      r5, r0, #0 [005050e2]
0x7878: beq       #0x7a58 [7600000a]
0x787c: mov       r0, #0x3e [3e00a0e3]
0x7880: mov       r1, r7 [0710a0e1]
0x7884: mov       r2, #1 [0120a0e3]
0x7888: ldr       r3, [pc, #0x254] [54329fe5]
0x788c: str       r5, [sp, #8] [08508de5]
0x7890: stm       sp, {r4, r6} [50008de8]
0x7894: bl        #0x7140 [29feffeb]
0x7898: mov       r3, r5 [0530a0e1]
0x789c: mov       r0, #0x81 [8100a0e3]
0x78a0: ldr       r1, [pc, #0x224] [24129fe5]
0x78a4: mov       r2, #4 [0420a0e3]
0x78a8: str       r7, [sp] [00708de5]
0x78ac: mov       r5, r7 [0750a0e1]
0x78b0: str       r7, [sp, #4] [04708de5]
0x78b4: bl        #0x78b4 [feffffeb] ; reloc=backup_logrec/type28
0x78b8: b         #0x7a58 [660000ea]
0x78bc: ldr       r0, [fp, #-0x28] [28001be5]
0x78c0: sub       r1, fp, #0x30 [30104be2]
0x78c4: movw      r2, #0xea60 [602a0ee3]
0x78c8: bl        #0x78c8 [feffffeb] ; reloc=osal_rcv_msg_tmo/type28
0x78cc: subs      r6, r0, #0 [006050e2]
0x78d0: beq       #0x7914 [0f00000a]
0x78d4: ldr       r3, [pc, #0x1e4] [e4319fe5]
0x78d8: mov       r0, #0x3e [3e00a0e3]
0x78dc: mov       r1, r5 [0510a0e1]
0x78e0: mov       r2, #1 [0120a0e3]
0x78e4: str       r3, [sp] [00308de5]
0x78e8: ldr       r3, [pc, #0x1d4] [d4319fe5]
0x78ec: stmib     sp, {r3, r6} [48008de9]
0x78f0: ldr       r3, [pc, #0x1f0] [f0319fe5]
0x78f4: bl        #0x7140 [11feffeb]
0x78f8: str       r5, [sp] [00508de5]
0x78fc: str       r5, [sp, #4] [04508de5]
0x7900: mov       r0, #0x81 [8100a0e3]
0x7904: ldr       r1, [pc, #0x1c0] [c0119fe5]
0x7908: mov       r2, #5 [0520a0e3]
0x790c: mov       r3, r6 [0630a0e1]
0x7910: b         #0x7a54 [4f0000ea]
0x7914: ldr       r7, [fp, #-0x30] [30701be5]
0x7918: ldrh      r5, [r7, #2] [b250d7e1]
0x791c: cmp       r5, #0 [000055e3]
0x7920: beq       #0x7974 [1300000a]
0x7924: ldr       r3, [pc, #0x194] [94319fe5]
0x7928: mov       r0, #0x3e [3e00a0e3]
0x792c: mov       r1, r6 [0610a0e1]
0x7930: mov       r2, #1 [0120a0e3]
0x7934: sxth      r5, r5 [7550bfe6]
0x7938: str       r5, [sp, #8] [08508de5]
0x793c: str       r3, [sp] [00308de5]
0x7940: mov       r5, r6 [0650a0e1]
0x7944: ldr       r3, [pc, #0x178] [78319fe5]
0x7948: str       r3, [sp, #4] [04308de5]
0x794c: ldr       r3, [pc, #0x198] [98319fe5]
0x7950: bl        #0x7140 [fafdffeb]
0x7954: ldrsh     r3, [r7, #2] [f230d7e1]
0x7958: mov       r0, #0x81 [8100a0e3]
0x795c: ldr       r1, [pc, #0x168] [68119fe5]
0x7960: mov       r2, #6 [0620a0e3]
0x7964: str       r6, [sp] [00608de5]
0x7968: str       r6, [sp, #4] [04608de5]
0x796c: bl        #0x796c [feffffeb] ; reloc=backup_logrec/type28
0x7970: b         #0x7a00 [220000ea]
0x7974: ldr       r3, [r7, #0x14] [143097e5]
0x7978: cmp       r8, r3 [030058e1]
0x797c: bls       #0x79c4 [1000009a]
0x7980: ldr       r2, [pc, #0x138] [38219fe5]
0x7984: mov       r1, r5 [0510a0e1]
0x7988: mov       r0, #0x3e [3e00a0e3]
0x798c: str       r2, [sp] [00208de5]
0x7990: ldr       r2, [pc, #0x12c] [2c219fe5]
0x7994: stmib     sp, {r2, r3} [0c008de9]
0x7998: mov       r2, #1 [0120a0e3]
0x799c: ldr       r3, [pc, #0x14c] [4c319fe5]
0x79a0: bl        #0x7140 [e6fdffeb]
0x79a4: str       r5, [sp] [00508de5]
0x79a8: str       r5, [sp, #4] [04508de5]
0x79ac: mov       r0, #0x81 [8100a0e3]
0x79b0: ldr       r1, [pc, #0x114] [14119fe5]
0x79b4: mov       r2, #7 [0720a0e3]
0x79b8: ldr       r3, [r7, #0x14] [143097e5]
0x79bc: bl        #0x79bc [feffffeb] ; reloc=backup_logrec/type28
0x79c0: b         #0x7a00 [0e0000ea]
0x79c4: ldr       r5, [r7, #0x10] [105097e5]
0x79c8: mov       r0, r5 [0500a0e1]
0x79cc: bl        #0x79cc [feffffeb] ; reloc=arch_phys_to_cache/type28
0x79d0: cmp       r0, #0 [000050e3]
0x79d4: beq       #0x79e4 [0200000a]
0x79d8: mov       r1, #0x100000 [0116a0e3]
0x79dc: mov       r2, #2 [0220a0e3]
0x79e0: bl        #0x79e0 [feffffeb] ; reloc=___dma_single_cpu_to_dev/type28
0x79e4: ldr       r3, [pc, #0xf0] [f0309fe5]
0x79e8: str       r5, [r4] [005084e5]
0x79ec: str       r3, [r4, #4] [043084e5]
0x79f0: ldrh      r3, [r7, #4] [b430d7e1]
0x79f4: str       r3, [r4, #8] [083084e5]
0x79f8: mov       r3, #1 [0130a0e3]
0x79fc: str       r3, [r4, #0xc] [0c3084e5]
0x7a00: ldr       r0, [fp, #-0x28] [28001be5]
0x7a04: ldr       r1, [fp, #-0x30] [30101be5]
0x7a08: bl        #0x7a08 [feffffeb] ; reloc=osal_free_msg/type28
0x7a0c: subs      r4, r0, #0 [004050e2]
0x7a10: beq       #0x7a58 [1000000a]
0x7a14: ldr       r3, [pc, #0xa4] [a4309fe5]
0x7a18: mov       r0, #0x3e [3e00a0e3]
0x7a1c: mov       r1, #0 [0010a0e3]
0x7a20: mov       r2, #1 [0120a0e3]
0x7a24: str       r3, [sp] [00308de5]
0x7a28: ldr       r3, [pc, #0x94] [94309fe5]
0x7a2c: stmib     sp, {r3, r4} [18008de9]
0x7a30: ldr       r3, [pc, #0xbc] [bc309fe5]
0x7a34: bl        #0x7140 [c1fdffeb]
0x7a38: ldr       r1, [pc, #0x8c] [8c109fe5]
0x7a3c: mov       r3, #0 [0030a0e3]
0x7a40: mov       r0, #0x81 [8100a0e3]
0x7a44: str       r3, [sp] [00308de5]
0x7a48: mov       r2, #8 [0820a0e3]
0x7a4c: str       r3, [sp, #4] [04308de5]
0x7a50: mov       r3, r4 [0430a0e1]
0x7a54: bl        #0x7a54 [feffffeb] ; reloc=backup_logrec/type28
0x7a58: mov       r0, #0x4a [4a00a0e3]
0x7a5c: mov       r1, #0 [0010a0e3]
0x7a60: ldr       r2, [fp, #-0x28] [28201be5]
0x7a64: bl        #0x7a64 [feffffeb] ; reloc=osal_dynamic_id/type28
0x7a68: subs      r4, r0, #0 [004050e2]
0x7a6c: beq       #0x7ab4 [1000000a]
0x7a70: ldr       r3, [pc, #0x48] [48309fe5]
0x7a74: mov       r0, #0x3e [3e00a0e3]
0x7a78: mov       r1, #0 [0010a0e3]
0x7a7c: mov       r2, #1 [0120a0e3]
0x7a80: str       r3, [sp] [00308de5]
0x7a84: ldr       r3, [pc, #0x38] [38309fe5]
0x7a88: stmib     sp, {r3, r4} [18008de9]
0x7a8c: ldr       r3, [pc, #0x64] [64309fe5]
0x7a90: bl        #0x7140 [aafdffeb]
0x7a94: ldr       r1, [pc, #0x30] [30109fe5]
0x7a98: mov       r3, #0 [0030a0e3]
0x7a9c: mov       r0, #0x81 [8100a0e3]
0x7aa0: str       r3, [sp] [00308de5]
0x7aa4: mov       r2, #9 [0920a0e3]
0x7aa8: str       r3, [sp, #4] [04308de5]
0x7aac: mov       r3, r4 [0430a0e1]
0x7ab0: bl        #0x7ab0 [feffffeb] ; reloc=backup_logrec/type28
0x7ab4: mov       r0, r5 [0500a0e1]
0x7ab8: sub       sp, fp, #0x20 [20d04be2]
0x7abc: ldm       sp, {r4, r5, r6, r7, r8, fp, sp, pc} [f0a99de8]
0x7ac0: strdeq    r0, r1, [r0], -fp [fb0f0000] ; reloc=(unnamed)/type2
0x7ac4: andeq     r0, r0, fp, ror r3 [7b030000] ; reloc=(unnamed)/type2
0x7ac8: ldrdeq    r0, r1, [r0], -ip [dc0f0000] ; reloc=(unnamed)/type2
0x7acc: andeq     r1, r0, r0 [00100000] ; reloc=(unnamed)/type2
0x7ad0: andeq     r1, r0, r5, lsl r0 [15100000] ; reloc=(unnamed)/type2
0x7ad4: rsbeq     r0, r1, ip, lsr r0 [3c006100]
0x7ad8: andeq     r1, r0, r2, asr #32 [42100000] ; reloc=(unnamed)/type2
0x7adc: andseq    r3, sl, r7, lsl sb [17391a00]
0x7ae0: andeq     r1, r0, ip, rrx [6c100000] ; reloc=(unnamed)/type2
0x7ae4: muleq     r0, r3, r0 [93100000] ; reloc=(unnamed)/type2
0x7ae8: strheq    r1, [r0], -fp [bb100000] ; reloc=(unnamed)/type2
0x7aec: andeq     r1, r0, r6, ror #1 [e6100000] ; reloc=(unnamed)/type2
0x7af0: andeq     r1, r0, sb, lsl #2 [09110000] ; reloc=(unnamed)/type2
0x7af4: andeq     r1, r0, r6, lsr r1 [36110000] ; reloc=(unnamed)/type2
0x7af8: andeq     r1, r0, lr, asr r1 [5e110000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_free at 0x7afc (924 bytes, ARM)

Calls:
- 0x7b48 -> 0x7140 (no relocation).
- 0x7b74 -> 0x7b74 (osal_dynamic_id/type28).
- 0x7ba0 -> 0x7140 (no relocation).
- 0x7bd4 -> 0x7bd4 (osal_valloc_msg_wait/type28).
- 0x7c00 -> 0x7140 (no relocation).
- 0x7c4c -> 0x7c4c (osal_snd_msg/type28).
- 0x7c7c -> 0x7140 (no relocation).
- 0x7c98 -> 0x7c98 (backup_logrec/type28).
- 0x7ca4 -> 0x7ca4 (osal_free_msg/type28).
- 0x7cc8 -> 0x7140 (no relocation).
- 0x7cf4 -> 0x7cf4 (osal_rcv_msg_tmo/type28).
- 0x7d20 -> 0x7140 (no relocation).
- 0x7d74 -> 0x7140 (no relocation).
- 0x7d90 -> 0x7d90 (backup_logrec/type28).
- 0x7db0 -> 0x7db0 (osal_free_msg/type28).
- 0x7ddc -> 0x7140 (no relocation).
- 0x7dfc -> 0x7dfc (backup_logrec/type28).
- 0x7e0c -> 0x7e0c (osal_dynamic_id/type28).
- 0x7e38 -> 0x7140 (no relocation).
- 0x7e58 -> 0x7e58 (backup_logrec/type28).

Literal references:
- 0x7b28 -> 0x7e64; word 00000ffb; (unnamed)/type2.
- 0x7b3c -> 0x7e68; word 00000390; (unnamed)/type2.
- 0x7b44 -> 0x7e6c; word 0000118a; (unnamed)/type2.
- 0x7b60 -> 0x7e70; word 000011a8; (unnamed)/type2.
- 0x7b80 -> 0x7e64; word 00000ffb; (unnamed)/type2.
- 0x7b94 -> 0x7e68; word 00000390; (unnamed)/type2.
- 0x7b9c -> 0x7e74; word 00001015; (unnamed)/type2.
- 0x7bb8 -> 0x7e70; word 000011a8; (unnamed)/type2.
- 0x7bc4 -> 0x7e78; word 0061003c; no relocation.
- 0x7be0 -> 0x7e64; word 00000ffb; (unnamed)/type2.
- 0x7bf4 -> 0x7e68; word 00000390; (unnamed)/type2.
- 0x7bfc -> 0x7e7c; word 00001042; (unnamed)/type2.
- 0x7c10 -> 0x7e70; word 000011a8; (unnamed)/type2.
- 0x7c24 -> 0x7e78; word 0061003c; no relocation.
- 0x7c58 -> 0x7e64; word 00000ffb; (unnamed)/type2.
- 0x7c60 -> 0x7e68; word 00000390; (unnamed)/type2.
- 0x7c6c -> 0x7e80; word 0000106c; (unnamed)/type2.
- 0x7c88 -> 0x7e70; word 000011a8; (unnamed)/type2.
- 0x7c9c -> 0x7e78; word 0061003c; no relocation.
- 0x7cbc -> 0x7e84; word 00001093; (unnamed)/type2.
- 0x7cdc -> 0x7e70; word 000011a8; (unnamed)/type2.
- 0x7d00 -> 0x7e64; word 00000ffb; (unnamed)/type2.
- 0x7d14 -> 0x7e68; word 00000390; (unnamed)/type2.
- 0x7d1c -> 0x7e88; word 000010bb; (unnamed)/type2.
- 0x7d30 -> 0x7e70; word 000011a8; (unnamed)/type2.
- 0x7d4c -> 0x7e64; word 00000ffb; (unnamed)/type2.
- 0x7d64 -> 0x7e68; word 00000390; (unnamed)/type2.
- 0x7d68 -> 0x7e8c; word 000010e6; (unnamed)/type2.
- 0x7d80 -> 0x7e70; word 000011a8; (unnamed)/type2.
- 0x7dbc -> 0x7e64; word 00000ffb; (unnamed)/type2.
- 0x7dd0 -> 0x7e68; word 00000390; (unnamed)/type2.
- 0x7dd8 -> 0x7e90; word 00001136; (unnamed)/type2.
- 0x7de0 -> 0x7e70; word 000011a8; (unnamed)/type2.
- 0x7e18 -> 0x7e64; word 00000ffb; (unnamed)/type2.
- 0x7e2c -> 0x7e68; word 00000390; (unnamed)/type2.
- 0x7e34 -> 0x7e94; word 0000115e; (unnamed)/type2.
- 0x7e3c -> 0x7e70; word 000011a8; (unnamed)/type2.

~~~asm
0x7afc: mov       ip, sp [0dc0a0e1]
0x7b00: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x7b04: sub       fp, ip, #4 [04b04ce2]
0x7b08: sub       sp, sp, #0x20 [20d04de2]
0x7b0c: ldr       r3, [r0, #0xc] [0c3090e5]
0x7b10: mov       r6, r0 [0060a0e1]
0x7b14: cmp       r3, #0 [000053e3]
0x7b18: beq       #0x7b28 [0200000a]
0x7b1c: ldr       r3, [r0] [003090e5]
0x7b20: cmp       r3, #0 [000053e3]
0x7b24: bne       #0x7b68 [0f00001a]
0x7b28: ldr       r3, [pc, #0x334] [34339fe5]
0x7b2c: mov       r0, #0x3e [3e00a0e3]
0x7b30: mov       r1, #0 [0010a0e3]
0x7b34: mov       r2, #1 [0120a0e3]
0x7b38: str       r3, [sp] [00308de5]
0x7b3c: ldr       r3, [pc, #0x324] [24339fe5]
0x7b40: str       r3, [sp, #4] [04308de5]
0x7b44: ldr       r3, [pc, #0x320] [20339fe5]
0x7b48: bl        #0x7140 [7cfdffeb]
0x7b4c: mov       r2, #0 [0020a0e3]
0x7b50: mov       r0, #0x81 [8100a0e3]
0x7b54: str       r2, [sp] [00208de5]
0x7b58: str       r2, [sp, #4] [04208de5]
0x7b5c: mov       r3, r2 [0230a0e1]
0x7b60: ldr       r1, [pc, #0x308] [08139fe5]
0x7b64: b         #0x7e58 [bb0000ea]
0x7b68: mov       r0, #0x2a [2a00a0e3]
0x7b6c: mov       r1, #0x3e [3e10a0e3]
0x7b70: sub       r2, fp, #0x20 [20204be2]
0x7b74: bl        #0x7b74 [feffffeb] ; reloc=osal_dynamic_id/type28
0x7b78: subs      r5, r0, #0 [005050e2]
0x7b7c: beq       #0x7bc4 [1000000a]
0x7b80: ldr       r3, [pc, #0x2dc] [dc329fe5]
0x7b84: mov       r0, #0x3e [3e00a0e3]
0x7b88: mov       r1, #0 [0010a0e3]
0x7b8c: mov       r2, #1 [0120a0e3]
0x7b90: str       r3, [sp] [00308de5]
0x7b94: ldr       r3, [pc, #0x2cc] [cc329fe5]
0x7b98: stmib     sp, {r3, r5} [28008de9]
0x7b9c: ldr       r3, [pc, #0x2d0] [d0329fe5]
0x7ba0: bl        #0x7140 [66fdffeb]
0x7ba4: mov       r3, #0 [0030a0e3]
0x7ba8: mov       r0, #0x81 [8100a0e3]
0x7bac: str       r3, [sp] [00308de5]
0x7bb0: str       r3, [sp, #4] [04308de5]
0x7bb4: mov       r2, #1 [0120a0e3]
0x7bb8: ldr       r1, [pc, #0x2b0] [b0129fe5]
0x7bbc: mov       r3, r5 [0530a0e1]
0x7bc0: b         #0x7e58 [a40000ea]
0x7bc4: ldr       r0, [pc, #0x2ac] [ac029fe5]
0x7bc8: sub       r1, fp, #0x24 [24104be2]
0x7bcc: mov       r2, #0x18 [1820a0e3]
0x7bd0: mov       r3, #1 [0130a0e3]
0x7bd4: bl        #0x7bd4 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x7bd8: subs      r4, r0, #0 [004050e2]
0x7bdc: beq       #0x7c1c [0e00000a]
0x7be0: ldr       r3, [pc, #0x27c] [7c329fe5]
0x7be4: mov       r0, #0x3e [3e00a0e3]
0x7be8: mov       r1, r5 [0510a0e1]
0x7bec: mov       r2, #1 [0120a0e3]
0x7bf0: str       r3, [sp] [00308de5]
0x7bf4: ldr       r3, [pc, #0x26c] [6c329fe5]
0x7bf8: stmib     sp, {r3, r4} [18008de9]
0x7bfc: ldr       r3, [pc, #0x278] [78329fe5]
0x7c00: bl        #0x7140 [4efdffeb]
0x7c04: str       r5, [sp] [00508de5]
0x7c08: str       r5, [sp, #4] [04508de5]
0x7c0c: mov       r0, #0x81 [8100a0e3]
0x7c10: ldr       r1, [pc, #0x258] [58129fe5]
0x7c14: mov       r2, #2 [0220a0e3]
0x7c18: b         #0x7df8 [760000ea]
0x7c1c: ldr       r2, [fp, #-0x20] [20201be5]
0x7c20: ldr       r3, [fp, #-0x24] [24301be5]
0x7c24: ldr       r0, [pc, #0x24c] [4c029fe5]
0x7c28: str       r2, [r3, #-4] [042003e5]
0x7c2c: mov       r2, #4 [0420a0e3]
0x7c30: ldr       r3, [fp, #-0x24] [24301be5]
0x7c34: strh      r2, [r3] [b020c3e1]
0x7c38: ldrh      r2, [r6, #8] [b820d6e1]
0x7c3c: strh      r2, [r3, #2] [b220c3e1]
0x7c40: mov       r2, #2 [0220a0e3]
0x7c44: ldr       r1, [fp, #-0x24] [24101be5]
0x7c48: strh      r2, [r3, #0x16] [b621c3e1]
0x7c4c: bl        #0x7c4c [feffffeb] ; reloc=osal_snd_msg/type28
0x7c50: subs      r5, r0, #0 [005050e2]
0x7c54: beq       #0x7ce8 [2300000a]
0x7c58: ldr       r6, [pc, #0x204] [04629fe5]
0x7c5c: mov       r0, #0x3e [3e00a0e3]
0x7c60: ldr       r7, [pc, #0x200] [00729fe5]
0x7c64: mov       r1, r4 [0410a0e1]
0x7c68: mov       r2, #1 [0120a0e3]
0x7c6c: ldr       r3, [pc, #0x20c] [0c329fe5]
0x7c70: str       r5, [sp, #8] [08508de5]
0x7c74: str       r6, [sp] [00608de5]
0x7c78: str       r7, [sp, #4] [04708de5]
0x7c7c: bl        #0x7140 [2ffdffeb]
0x7c80: mov       r3, r5 [0530a0e1]
0x7c84: mov       r0, #0x81 [8100a0e3]
0x7c88: ldr       r1, [pc, #0x1e0] [e0119fe5]
0x7c8c: mov       r2, #3 [0320a0e3]
0x7c90: str       r4, [sp] [00408de5]
0x7c94: str       r4, [sp, #4] [04408de5]
0x7c98: bl        #0x7c98 [feffffeb] ; reloc=backup_logrec/type28
0x7c9c: ldr       r0, [pc, #0x1d4] [d4019fe5]
0x7ca0: ldr       r1, [fp, #-0x24] [24101be5]
0x7ca4: bl        #0x7ca4 [feffffeb] ; reloc=osal_free_msg/type28
0x7ca8: subs      r5, r0, #0 [005050e2]
0x7cac: beq       #0x7e00 [5300000a]
0x7cb0: mov       r0, #0x3e [3e00a0e3]
0x7cb4: mov       r1, r4 [0410a0e1]
0x7cb8: mov       r2, #1 [0120a0e3]
0x7cbc: ldr       r3, [pc, #0x1c0] [c0319fe5]
0x7cc0: stm       sp, {r6, r7} [c0008de8]
0x7cc4: str       r5, [sp, #8] [08508de5]
0x7cc8: bl        #0x7140 [1cfdffeb]
0x7ccc: str       r4, [sp] [00408de5]
0x7cd0: mov       r0, #0x81 [8100a0e3]
0x7cd4: str       r4, [sp, #4] [04408de5]
0x7cd8: mov       r2, #4 [0420a0e3]
0x7cdc: ldr       r1, [pc, #0x18c] [8c119fe5]
0x7ce0: mov       r3, r5 [0530a0e1]
0x7ce4: b         #0x7dfc [440000ea]
0x7ce8: ldr       r0, [fp, #-0x20] [20001be5]
0x7cec: sub       r1, fp, #0x28 [28104be2]
0x7cf0: movw      r2, #0xea60 [602a0ee3]
0x7cf4: bl        #0x7cf4 [feffffeb] ; reloc=osal_rcv_msg_tmo/type28
0x7cf8: subs      r4, r0, #0 [004050e2]
0x7cfc: beq       #0x7d3c [0e00000a]
0x7d00: ldr       r3, [pc, #0x15c] [5c319fe5]
0x7d04: mov       r0, #0x3e [3e00a0e3]
0x7d08: mov       r1, r5 [0510a0e1]
0x7d0c: mov       r2, #1 [0120a0e3]
0x7d10: str       r3, [sp] [00308de5]
0x7d14: ldr       r3, [pc, #0x14c] [4c319fe5]
0x7d18: stmib     sp, {r3, r4} [18008de9]
0x7d1c: ldr       r3, [pc, #0x164] [64319fe5]
0x7d20: bl        #0x7140 [06fdffeb]
0x7d24: str       r5, [sp] [00508de5]
0x7d28: str       r5, [sp, #4] [04508de5]
0x7d2c: mov       r0, #0x81 [8100a0e3]
0x7d30: ldr       r1, [pc, #0x138] [38119fe5]
0x7d34: mov       r2, #5 [0520a0e3]
0x7d38: b         #0x7df8 [2e0000ea]
0x7d3c: ldr       r5, [fp, #-0x28] [28501be5]
0x7d40: ldrh      r3, [r5, #2] [b230d5e1]
0x7d44: cmp       r3, #0 [000053e3]
0x7d48: beq       #0x7d98 [1200000a]
0x7d4c: ldr       r2, [pc, #0x110] [10219fe5]
0x7d50: mov       r1, r4 [0410a0e1]
0x7d54: sxth      r3, r3 [7330bfe6]
0x7d58: mov       r0, #0x3e [3e00a0e3]
0x7d5c: str       r3, [sp, #8] [08308de5]
0x7d60: str       r2, [sp] [00208de5]
0x7d64: ldr       r2, [pc, #0xfc] [fc209fe5]
0x7d68: ldr       r3, [pc, #0x11c] [1c319fe5]
0x7d6c: str       r2, [sp, #4] [04208de5]
0x7d70: mov       r2, #1 [0120a0e3]
0x7d74: bl        #0x7140 [f1fcffeb]
0x7d78: ldrsh     r3, [r5, #2] [f230d5e1]
0x7d7c: mov       r0, #0x81 [8100a0e3]
0x7d80: ldr       r1, [pc, #0xe8] [e8109fe5]
0x7d84: mov       r2, #6 [0620a0e3]
0x7d88: str       r4, [sp] [00408de5]
0x7d8c: str       r4, [sp, #4] [04408de5]
0x7d90: bl        #0x7d90 [feffffeb] ; reloc=backup_logrec/type28
0x7d94: b         #0x7da8 [030000ea]
0x7d98: str       r3, [r6] [003086e5]
0x7d9c: str       r3, [r6, #4] [043086e5]
0x7da0: str       r3, [r6, #8] [083086e5]
0x7da4: str       r3, [r6, #0xc] [0c3086e5]
0x7da8: ldr       r0, [fp, #-0x20] [20001be5]
0x7dac: ldr       r1, [fp, #-0x28] [28101be5]
0x7db0: bl        #0x7db0 [feffffeb] ; reloc=osal_free_msg/type28
0x7db4: subs      r4, r0, #0 [004050e2]
0x7db8: beq       #0x7e00 [1000000a]
0x7dbc: ldr       r3, [pc, #0xa0] [a0309fe5]
0x7dc0: mov       r0, #0x3e [3e00a0e3]
0x7dc4: mov       r1, #0 [0010a0e3]
0x7dc8: mov       r2, #1 [0120a0e3]
0x7dcc: str       r3, [sp] [00308de5]
0x7dd0: ldr       r3, [pc, #0x90] [90309fe5]
0x7dd4: stmib     sp, {r3, r4} [18008de9]
0x7dd8: ldr       r3, [pc, #0xb0] [b0309fe5]
0x7ddc: bl        #0x7140 [d7fcffeb]
0x7de0: ldr       r1, [pc, #0x88] [88109fe5]
0x7de4: mov       r0, #0x81 [8100a0e3]
0x7de8: mov       r2, #7 [0720a0e3]
0x7dec: mov       r3, #0 [0030a0e3]
0x7df0: str       r3, [sp] [00308de5]
0x7df4: str       r3, [sp, #4] [04308de5]
0x7df8: mov       r3, r4 [0430a0e1]
0x7dfc: bl        #0x7dfc [feffffeb] ; reloc=backup_logrec/type28
0x7e00: mov       r0, #0x4a [4a00a0e3]
0x7e04: mov       r1, #0 [0010a0e3]
0x7e08: ldr       r2, [fp, #-0x20] [20201be5]
0x7e0c: bl        #0x7e0c [feffffeb] ; reloc=osal_dynamic_id/type28
0x7e10: subs      r4, r0, #0 [004050e2]
0x7e14: beq       #0x7e5c [1000000a]
0x7e18: ldr       r3, [pc, #0x44] [44309fe5]
0x7e1c: mov       r0, #0x3e [3e00a0e3]
0x7e20: mov       r1, #0 [0010a0e3]
0x7e24: mov       r2, #1 [0120a0e3]
0x7e28: str       r3, [sp] [00308de5]
0x7e2c: ldr       r3, [pc, #0x34] [34309fe5]
0x7e30: stmib     sp, {r3, r4} [18008de9]
0x7e34: ldr       r3, [pc, #0x58] [58309fe5]
0x7e38: bl        #0x7140 [c0fcffeb]
0x7e3c: ldr       r1, [pc, #0x2c] [2c109fe5]
0x7e40: mov       r3, #0 [0030a0e3]
0x7e44: mov       r0, #0x81 [8100a0e3]
0x7e48: str       r3, [sp] [00308de5]
0x7e4c: mov       r2, #8 [0820a0e3]
0x7e50: str       r3, [sp, #4] [04308de5]
0x7e54: mov       r3, r4 [0430a0e1]
0x7e58: bl        #0x7e58 [feffffeb] ; reloc=backup_logrec/type28
0x7e5c: sub       sp, fp, #0x1c [1cd04be2]
0x7e60: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x7e64: strdeq    r0, r1, [r0], -fp [fb0f0000] ; reloc=(unnamed)/type2
0x7e68: muleq     r0, r0, r3 [90030000] ; reloc=(unnamed)/type2
0x7e6c: andeq     r1, r0, sl, lsl #3 [8a110000] ; reloc=(unnamed)/type2
0x7e70: andeq     r1, r0, r8, lsr #3 [a8110000] ; reloc=(unnamed)/type2
0x7e74: andeq     r1, r0, r5, lsl r0 [15100000] ; reloc=(unnamed)/type2
0x7e78: rsbeq     r0, r1, ip, lsr r0 [3c006100]
0x7e7c: andeq     r1, r0, r2, asr #32 [42100000] ; reloc=(unnamed)/type2
0x7e80: andeq     r1, r0, ip, rrx [6c100000] ; reloc=(unnamed)/type2
0x7e84: muleq     r0, r3, r0 [93100000] ; reloc=(unnamed)/type2
0x7e88: strheq    r1, [r0], -fp [bb100000] ; reloc=(unnamed)/type2
0x7e8c: andeq     r1, r0, r6, ror #1 [e6100000] ; reloc=(unnamed)/type2
0x7e90: andeq     r1, r0, r6, lsr r1 [36110000] ; reloc=(unnamed)/type2
0x7e94: andeq     r1, r0, lr, asr r1 [5e110000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_cmd_read at 0x7fa8 (700 bytes, ARM)

Calls:
- 0x7fec -> 0x7fec (backup_senser_free/type28).
- 0x8010 -> 0x8010 (__memzero/type28).
- 0x8030 -> 0x8030 (backup_logrec/type28).
- 0x8060 -> 0x7e98 (no relocation).
- 0x8080 -> 0x8080 (Backup_get_datasize/type28).
- 0x80ac -> 0x7e98 (no relocation).
- 0x80e8 -> 0x80e8 (memcpy/type28).
- 0x80fc -> 0x80fc (backup_senser_malloc/type28).
- 0x8128 -> 0x7e98 (no relocation).
- 0x8144 -> 0x8144 (backup_logrec/type28).
- 0x814c -> 0x814c (arch_phys_to_noncache/type28).
- 0x8158 -> 0x8158 (Backup_read/type28).
- 0x816c -> 0x816c (backup_senser_set_process_end/type28).
- 0x8178 -> 0x8178 (backup_senser_free/type28).
- 0x81a8 -> 0x7e98 (no relocation).
- 0x81d0 -> 0x81d0 (backup_senser_set_finish_delete_data/type28).
- 0x81f4 -> 0x81f4 (backup_senser_free/type28).
- 0x8214 -> 0x8214 (__memzero/type28).
- 0x8220 -> 0x8220 (backup_senser_set_error/type28).

Literal references:
- 0x7fc0 -> 0x8238; word 000000e8; (unnamed)/type2.
- 0x7ff0 -> 0x8238; word 000000e8; (unnamed)/type2.
- 0x801c -> 0x823c; word 000011bb; (unnamed)/type2.
- 0x8040 -> 0x8240; word 000011da; (unnamed)/type2.
- 0x8054 -> 0x8244; word 000003a3; (unnamed)/type2.
- 0x805c -> 0x8248; word 000011c0; (unnamed)/type2.
- 0x8070 -> 0x824c; word 000011df; (unnamed)/type2.
- 0x808c -> 0x8240; word 000011da; (unnamed)/type2.
- 0x80a0 -> 0x8244; word 000003a3; (unnamed)/type2.
- 0x80a8 -> 0x8250; word 000011f1; (unnamed)/type2.
- 0x80bc -> 0x824c; word 000011df; (unnamed)/type2.
- 0x8108 -> 0x8240; word 000011da; (unnamed)/type2.
- 0x811c -> 0x8244; word 000003a3; (unnamed)/type2.
- 0x8124 -> 0x8254; word 0000122a; (unnamed)/type2.
- 0x812c -> 0x824c; word 000011df; (unnamed)/type2.
- 0x8188 -> 0x8240; word 000011da; (unnamed)/type2.
- 0x819c -> 0x8258; word 000003b5; (unnamed)/type2.
- 0x81a4 -> 0x8248; word 000011c0; (unnamed)/type2.
- 0x81ac -> 0x825c; word 00001240; (unnamed)/type2.
- 0x81d8 -> 0x8238; word 000000e8; (unnamed)/type2.
- 0x81fc -> 0x8260; word 000000fc; (unnamed)/type2.

~~~asm
0x7fa8: mov       ip, sp [0dc0a0e1]
0x7fac: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x7fb0: sub       fp, ip, #4 [04b04ce2]
0x7fb4: sub       sp, sp, #0x10 [10d04de2]
0x7fb8: ldrb      r3, [r0] [0030d0e5]
0x7fbc: mov       r6, r0 [0060a0e1]
0x7fc0: ldr       r5, [pc, #0x270] [70529fe5]
0x7fc4: cmp       r3, #1 [010053e3]
0x7fc8: beq       #0x7fd8 [0200000a]
0x7fcc: cmp       r3, #0x10 [100053e3]
0x7fd0: bne       #0x81d8 [8000001a]
0x7fd4: b         #0x8174 [660000ea]
0x7fd8: str       r3, [r5] [003085e5]
0x7fdc: ldr       r3, [r5, #0x10] [103095e5]
0x7fe0: cmp       r3, #0 [000053e3]
0x7fe4: beq       #0x7ff0 [0100000a]
0x7fe8: add       r0, r5, #4 [040085e2]
0x7fec: bl        #0x7fec [feffffeb] ; reloc=backup_senser_free/type28
0x7ff0: ldr       sl, [pc, #0x240] [40a29fe5]
0x7ff4: mov       r4, #0 [0040a0e3]
0x7ff8: mov       r1, #0x140 [051da0e3]
0x7ffc: str       r4, [r5, #4] [044085e5]
0x8000: str       r4, [r5, #8] [084085e5]
0x8004: add       r0, sl, #0x14 [14008ae2]
0x8008: str       r4, [r5, #0xc] [0c4085e5]
0x800c: str       r4, [r5, #0x10] [104085e5]
0x8010: bl        #0x8010 [feffffeb] ; reloc=__memzero/type28
0x8014: ldr       r7, [r6, #0x1c] [1c7096e5]
0x8018: mov       r0, #3 [0300a0e3]
0x801c: ldr       r1, [pc, #0x218] [18129fe5]
0x8020: mov       r2, r7 [0720a0e1]
0x8024: mov       r3, r4 [0430a0e1]
0x8028: str       r4, [sp] [00408de5]
0x802c: str       r4, [sp, #4] [04408de5]
0x8030: bl        #0x8030 [feffffeb] ; reloc=backup_logrec/type28
0x8034: ldr       r5, [r5] [005095e5]
0x8038: cmp       r5, #1 [010055e3]
0x803c: beq       #0x807c [0e00000a]
0x8040: ldr       r3, [pc, #0x1f8] [f8319fe5]
0x8044: mov       r0, #0x3e [3e00a0e3]
0x8048: mov       r1, r4 [0410a0e1]
0x804c: mov       r2, #1 [0120a0e3]
0x8050: str       r3, [sp] [00308de5]
0x8054: ldr       r3, [pc, #0x1e8] [e8319fe5]
0x8058: str       r3, [sp, #4] [04308de5]
0x805c: ldr       r3, [pc, #0x1e4] [e4319fe5]
0x8060: bl        #0x7e98 [8cffffeb]
0x8064: str       r4, [sp] [00408de5]
0x8068: str       r4, [sp, #4] [04408de5]
0x806c: mov       r0, #0x81 [8100a0e3]
0x8070: ldr       r1, [pc, #0x1d4] [d4119fe5]
0x8074: mov       r2, r4 [0420a0e1]
0x8078: b         #0x81c0 [500000ea]
0x807c: mov       r0, r7 [0700a0e1]
0x8080: bl        #0x8080 [feffffeb] ; reloc=Backup_get_datasize/type28
0x8084: subs      r8, r0, #0 [008050e2]
0x8088: bge       #0x80cc [0f0000aa]
0x808c: ldr       r3, [pc, #0x1ac] [ac319fe5]
0x8090: mov       r0, #0x3e [3e00a0e3]
0x8094: mov       r1, r4 [0410a0e1]
0x8098: mov       r2, r5 [0520a0e1]
0x809c: str       r3, [sp] [00308de5]
0x80a0: ldr       r3, [pc, #0x19c] [9c319fe5]
0x80a4: stmib     sp, {r3, r7, r8} [88018de9]
0x80a8: ldr       r3, [pc, #0x1a0] [a0319fe5]
0x80ac: bl        #0x7e98 [79ffffeb]
0x80b0: str       r8, [sp] [00808de5]
0x80b4: str       r4, [sp, #4] [04408de5]
0x80b8: mov       r0, #0x81 [8100a0e3]
0x80bc: ldr       r1, [pc, #0x188] [88119fe5]
0x80c0: mov       r2, r5 [0520a0e1]
0x80c4: mov       r3, r7 [0730a0e1]
0x80c8: b         #0x8144 [1d0000ea]
0x80cc: cmp       r8, #0x130 [130e58e3]
0x80d0: movle     r0, r7 [0700a0d1]
0x80d4: addle     r1, r6, #0x10 [101086d2]
0x80d8: ble       #0x8158 [1e0000da]
0x80dc: mov       r1, r6 [0610a0e1]
0x80e0: mov       r2, #0x140 [052da0e3]
0x80e4: add       r0, sl, #0x14 [14008ae2]
0x80e8: bl        #0x80e8 [feffffeb] ; reloc=memcpy/type28
0x80ec: mov       r0, sl [0a00a0e1]
0x80f0: mov       r3, #0x10 [1030a0e3]
0x80f4: mov       r1, r8 [0810a0e1]
0x80f8: str       r3, [r0], #4 [043080e4]
0x80fc: bl        #0x80fc [feffffeb] ; reloc=backup_senser_malloc/type28
0x8100: subs      r4, r0, #0 [004050e2]
0x8104: bne       #0x814c [1000001a]
0x8108: ldr       r3, [pc, #0x130] [30319fe5]
0x810c: add       r0, r0, #0x3e [3e0080e2]
0x8110: mov       r1, r4 [0410a0e1]
0x8114: mov       r2, r5 [0520a0e1]
0x8118: str       r3, [sp] [00308de5]
0x811c: ldr       r3, [pc, #0x120] [20319fe5]
0x8120: str       r3, [sp, #4] [04308de5]
0x8124: ldr       r3, [pc, #0x128] [28319fe5]
0x8128: bl        #0x7e98 [5affffeb]
0x812c: ldr       r1, [pc, #0x118] [18119fe5]
0x8130: mov       r0, #0x81 [8100a0e3]
0x8134: mov       r2, #2 [0220a0e3]
0x8138: mov       r3, r4 [0430a0e1]
0x813c: str       r4, [sp] [00408de5]
0x8140: str       r4, [sp, #4] [04408de5]
0x8144: bl        #0x8144 [feffffeb] ; reloc=backup_logrec/type28
0x8148: b         #0x81d8 [220000ea]
0x814c: bl        #0x814c [feffffeb] ; reloc=arch_phys_to_noncache/type28
0x8150: mov       r1, r0 [0010a0e1]
0x8154: mov       r0, r7 [0700a0e1]
0x8158: bl        #0x8158 [feffffeb] ; reloc=Backup_read/type28
0x815c: mov       r1, r5 [0510a0e1]
0x8160: mov       r2, r4 [0420a0e1]
0x8164: mov       r3, r0 [0030a0e1]
0x8168: mov       r0, r6 [0600a0e1]
0x816c: bl        #0x816c [feffffeb] ; reloc=backup_senser_set_process_end/type28
0x8170: b         #0x822c [2d0000ea]
0x8174: add       r0, r5, #4 [040085e2]
0x8178: bl        #0x8178 [feffffeb] ; reloc=backup_senser_free/type28
0x817c: ldr       r3, [r5] [003095e5]
0x8180: cmp       r3, #0x10 [100053e3]
0x8184: beq       #0x81c8 [0f00000a]
0x8188: ldr       r3, [pc, #0xb0] [b0309fe5]
0x818c: mov       r0, #0x3e [3e00a0e3]
0x8190: mov       r1, #0 [0010a0e3]
0x8194: mov       r2, #1 [0120a0e3]
0x8198: str       r3, [sp] [00308de5]
0x819c: ldr       r3, [pc, #0xb4] [b4309fe5]
0x81a0: str       r3, [sp, #4] [04308de5]
0x81a4: ldr       r3, [pc, #0x9c] [9c309fe5]
0x81a8: bl        #0x7e98 [3affffeb]
0x81ac: ldr       r1, [pc, #0xa8] [a8109fe5]
0x81b0: mov       r0, #0x81 [8100a0e3]
0x81b4: mov       r2, #0 [0020a0e3]
0x81b8: str       r2, [sp] [00208de5]
0x81bc: str       r2, [sp, #4] [04208de5]
0x81c0: mov       r3, r2 [0230a0e1]
0x81c4: b         #0x8144 [deffffea]
0x81c8: mov       r0, r6 [0600a0e1]
0x81cc: mov       r1, #1 [0110a0e3]
0x81d0: bl        #0x81d0 [feffffeb] ; reloc=backup_senser_set_finish_delete_data/type28
0x81d4: b         #0x822c [140000ea]
0x81d8: ldr       r4, [pc, #0x58] [58409fe5]
0x81dc: mov       r3, #1 [0130a0e3]
0x81e0: str       r3, [r4] [003084e5]
0x81e4: ldr       r3, [r4, #0x10] [103094e5]
0x81e8: cmp       r3, #0 [000053e3]
0x81ec: beq       #0x81f8 [0100000a]
0x81f0: add       r0, r4, #4 [040084e2]
0x81f4: bl        #0x81f4 [feffffeb] ; reloc=backup_senser_free/type28
0x81f8: mov       r3, #0 [0030a0e3]
0x81fc: ldr       r0, [pc, #0x5c] [5c009fe5]
0x8200: str       r3, [r4, #4] [043084e5]
0x8204: mov       r1, #0x140 [051da0e3]
0x8208: str       r3, [r4, #8] [083084e5]
0x820c: str       r3, [r4, #0xc] [0c3084e5]
0x8210: str       r3, [r4, #0x10] [103084e5]
0x8214: bl        #0x8214 [feffffeb] ; reloc=__memzero/type28
0x8218: mov       r0, r6 [0600a0e1]
0x821c: mov       r1, #0x81 [8110a0e3]
0x8220: bl        #0x8220 [feffffeb] ; reloc=backup_senser_set_error/type28
0x8224: mvn       r0, #0 [0000e0e3]
0x8228: b         #0x8230 [000000ea]
0x822c: mov       r0, #0 [0000a0e3]
0x8230: sub       sp, fp, #0x24 [24d04be2]
0x8234: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x8238: andeq     r0, r0, r8, ror #1 [e8000000] ; reloc=(unnamed)/type2
0x823c: strheq    r1, [r0], -fp [bb110000] ; reloc=(unnamed)/type2
0x8240: ldrdeq    r1, r2, [r0], -sl [da110000] ; reloc=(unnamed)/type2
0x8244: andeq     r0, r0, r3, lsr #7 [a3030000] ; reloc=(unnamed)/type2
0x8248: andeq     r1, r0, r0, asr #3 [c0110000] ; reloc=(unnamed)/type2
0x824c: ldrdeq    r1, r2, [r0], -pc [df110000] ; reloc=(unnamed)/type2
0x8250: strdeq    r1, r2, [r0], -r1 [f1110000] ; reloc=(unnamed)/type2
0x8254: andeq     r1, r0, sl, lsr #4 [2a120000] ; reloc=(unnamed)/type2
0x8258: strheq    r0, [r0], -r5 [b5030000] ; reloc=(unnamed)/type2
0x825c: andeq     r1, r0, r0, asr #4 [40120000] ; reloc=(unnamed)/type2
0x8260: strdeq    r0, r1, [r0], -ip [fc000000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_cmd_write at 0x8374 (936 bytes, ARM)

Calls:
- 0x83b8 -> 0x83b8 (backup_senser_free/type28).
- 0x83dc -> 0x83dc (__memzero/type28).
- 0x8404 -> 0x8404 (backup_logrec/type28).
- 0x8434 -> 0x8264 (no relocation).
- 0x8480 -> 0x8264 (no relocation).
- 0x84b4 -> 0x84b4 (Backup_write_vsize/type28).
- 0x84e0 -> 0x8264 (no relocation).
- 0x850c -> 0x850c (backup_senser_set_process_end/type28).
- 0x8520 -> 0x8520 (memcpy/type28).
- 0x8534 -> 0x8534 (backup_senser_malloc/type28).
- 0x8560 -> 0x8264 (no relocation).
- 0x857c -> 0x857c (backup_logrec/type28).
- 0x8594 -> 0x8594 (backup_senser_set_notify_address/type28).
- 0x85d8 -> 0x8264 (no relocation).
- 0x85f4 -> 0x85f4 (backup_logrec/type28).
- 0x85fc -> 0x85fc (backup_senser_free/type28).
- 0x8604 -> 0x8604 (arch_phys_to_noncache/type28).
- 0x8618 -> 0x8618 (Backup_write_vsize/type28).
- 0x8624 -> 0x8624 (backup_senser_free/type28).
- 0x8654 -> 0x8264 (no relocation).
- 0x8688 -> 0x8688 (backup_senser_set_process_end/type28).
- 0x86b0 -> 0x86b0 (backup_senser_free/type28).
- 0x86d0 -> 0x86d0 (__memzero/type28).
- 0x86dc -> 0x86dc (backup_senser_set_error/type28).

Literal references:
- 0x838c -> 0x86ec; word 0000023c; (unnamed)/type2.
- 0x83bc -> 0x86ec; word 0000023c; (unnamed)/type2.
- 0x83f0 -> 0x86f0; word 00001251; (unnamed)/type2.
- 0x8414 -> 0x86f4; word 00001271; (unnamed)/type2.
- 0x8428 -> 0x86f8; word 000003c6; (unnamed)/type2.
- 0x8430 -> 0x86fc; word 00001257; (unnamed)/type2.
- 0x8444 -> 0x8700; word 00001276; (unnamed)/type2.
- 0x845c -> 0x86f4; word 00001271; (unnamed)/type2.
- 0x8474 -> 0x86f8; word 000003c6; (unnamed)/type2.
- 0x847c -> 0x8704; word 00001289; (unnamed)/type2.
- 0x8490 -> 0x8700; word 00001276; (unnamed)/type2.
- 0x84c0 -> 0x86f4; word 00001271; (unnamed)/type2.
- 0x84d4 -> 0x86f8; word 000003c6; (unnamed)/type2.
- 0x84dc -> 0x8708; word 000012b6; (unnamed)/type2.
- 0x84f0 -> 0x8700; word 00001276; (unnamed)/type2.
- 0x8540 -> 0x86f4; word 00001271; (unnamed)/type2.
- 0x8554 -> 0x86f8; word 000003c6; (unnamed)/type2.
- 0x855c -> 0x870c; word 000012e7; (unnamed)/type2.
- 0x8564 -> 0x8700; word 00001276; (unnamed)/type2.
- 0x85b8 -> 0x86f4; word 00001271; (unnamed)/type2.
- 0x85cc -> 0x8710; word 000003d9; (unnamed)/type2.
- 0x85d4 -> 0x86fc; word 00001257; (unnamed)/type2.
- 0x85e4 -> 0x8714; word 000012fd; (unnamed)/type2.
- 0x8630 -> 0x86f4; word 00001271; (unnamed)/type2.
- 0x8648 -> 0x8710; word 000003d9; (unnamed)/type2.
- 0x8650 -> 0x8708; word 000012b6; (unnamed)/type2.
- 0x8658 -> 0x8714; word 000012fd; (unnamed)/type2.
- 0x8694 -> 0x86ec; word 0000023c; (unnamed)/type2.
- 0x86b8 -> 0x8718; word 00000250; (unnamed)/type2.

~~~asm
0x8374: mov       ip, sp [0dc0a0e1]
0x8378: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x837c: sub       fp, ip, #4 [04b04ce2]
0x8380: sub       sp, sp, #0x10 [10d04de2]
0x8384: ldrb      r3, [r0] [0030d0e5]
0x8388: mov       r6, r0 [0060a0e1]
0x838c: ldr       r5, [pc, #0x358] [58539fe5]
0x8390: cmp       r3, #1 [010053e3]
0x8394: beq       #0x83a4 [0200000a]
0x8398: cmp       r3, #4 [040053e3]
0x839c: bne       #0x8694 [bc00001a]
0x83a0: b         #0x85a0 [7e0000ea]
0x83a4: str       r3, [r5] [003085e5]
0x83a8: ldr       r3, [r5, #0x10] [103095e5]
0x83ac: cmp       r3, #0 [000053e3]
0x83b0: beq       #0x83bc [0100000a]
0x83b4: add       r0, r5, #4 [040085e2]
0x83b8: bl        #0x83b8 [feffffeb] ; reloc=backup_senser_free/type28
0x83bc: ldr       sl, [pc, #0x328] [28a39fe5]
0x83c0: mov       r4, #0 [0040a0e3]
0x83c4: mov       r1, #0x140 [051da0e3]
0x83c8: str       r4, [r5, #4] [044085e5]
0x83cc: str       r4, [r5, #8] [084085e5]
0x83d0: add       r0, sl, #0x14 [14008ae2]
0x83d4: str       r4, [r5, #0xc] [0c4085e5]
0x83d8: str       r4, [r5, #0x10] [104085e5]
0x83dc: bl        #0x83dc [feffffeb] ; reloc=__memzero/type28
0x83e0: ldr       r7, [r6, #4] [047096e5]
0x83e4: ldr       r8, [r6, #0x1c] [1c8096e5]
0x83e8: mov       r0, #3 [0300a0e3]
0x83ec: sub       r7, r7, #8 [087047e2]
0x83f0: ldr       r1, [pc, #0x2f8] [f8129fe5]
0x83f4: mov       r2, r8 [0820a0e1]
0x83f8: mov       r3, r7 [0730a0e1]
0x83fc: str       r4, [sp] [00408de5]
0x8400: str       r4, [sp, #4] [04408de5]
0x8404: bl        #0x8404 [feffffeb] ; reloc=backup_logrec/type28
0x8408: ldr       r5, [r5] [005095e5]
0x840c: cmp       r5, #1 [010055e3]
0x8410: beq       #0x8454 [0f00000a]
0x8414: ldr       r3, [pc, #0x2d8] [d8329fe5]
0x8418: mov       r0, #0x3e [3e00a0e3]
0x841c: mov       r1, r4 [0410a0e1]
0x8420: mov       r2, #1 [0120a0e3]
0x8424: str       r3, [sp] [00308de5]
0x8428: ldr       r3, [pc, #0x2c8] [c8329fe5]
0x842c: str       r3, [sp, #4] [04308de5]
0x8430: ldr       r3, [pc, #0x2c4] [c4329fe5]
0x8434: bl        #0x8264 [8affffeb]
0x8438: str       r4, [sp] [00408de5]
0x843c: str       r4, [sp, #4] [04408de5]
0x8440: mov       r0, #0x81 [8100a0e3]
0x8444: ldr       r1, [pc, #0x2b4] [b4129fe5]
0x8448: mov       r2, r4 [0420a0e1]
0x844c: mov       r3, r4 [0430a0e1]
0x8450: b         #0x857c [490000ea]
0x8454: cmp       r7, #0 [000057e3]
0x8458: bgt       #0x849c [0f0000ca]
0x845c: ldr       r3, [pc, #0x290] [90329fe5]
0x8460: mov       r0, #0x3e [3e00a0e3]
0x8464: mov       r1, r4 [0410a0e1]
0x8468: mov       r2, r5 [0520a0e1]
0x846c: str       r7, [sp, #0xc] [0c708de5]
0x8470: str       r3, [sp] [00308de5]
0x8474: ldr       r3, [pc, #0x27c] [7c329fe5]
0x8478: stmib     sp, {r3, r8} [08018de9]
0x847c: ldr       r3, [pc, #0x280] [80329fe5]
0x8480: bl        #0x8264 [77ffffeb]
0x8484: str       r7, [sp] [00708de5]
0x8488: str       r4, [sp, #4] [04408de5]
0x848c: mov       r0, #0x81 [8100a0e3]
0x8490: ldr       r1, [pc, #0x268] [68129fe5]
0x8494: mov       r2, r5 [0520a0e1]
0x8498: b         #0x8578 [360000ea]
0x849c: cmp       r7, #0x130 [130e57e3]
0x84a0: bgt       #0x8514 [1b0000ca]
0x84a4: mov       r3, r7 [0730a0e1]
0x84a8: lsr       r0, r8, #0x10 [2808a0e1]
0x84ac: mov       r1, r8 [0810a0e1]
0x84b0: add       r2, r6, #0x20 [202086e2]
0x84b4: bl        #0x84b4 [feffffeb] ; reloc=Backup_write_vsize/type28
0x84b8: subs      r7, r0, #0 [007050e2]
0x84bc: bge       #0x84fc [0e0000aa]
0x84c0: ldr       r3, [pc, #0x22c] [2c329fe5]
0x84c4: mov       r0, #0x3e [3e00a0e3]
0x84c8: mov       r1, r4 [0410a0e1]
0x84cc: mov       r2, r5 [0520a0e1]
0x84d0: str       r3, [sp] [00308de5]
0x84d4: ldr       r3, [pc, #0x21c] [1c329fe5]
0x84d8: stmib     sp, {r3, r7, r8} [88018de9]
0x84dc: ldr       r3, [pc, #0x224] [24329fe5]
0x84e0: bl        #0x8264 [5fffffeb]
0x84e4: str       r8, [sp] [00808de5]
0x84e8: str       r4, [sp, #4] [04408de5]
0x84ec: mov       r0, #0x81 [8100a0e3]
0x84f0: ldr       r1, [pc, #0x208] [08129fe5]
0x84f4: mov       r2, #2 [0220a0e3]
0x84f8: b         #0x8670 [5c0000ea]
0x84fc: mov       r0, r6 [0600a0e1]
0x8500: mov       r1, r5 [0510a0e1]
0x8504: mov       r2, r4 [0420a0e1]
0x8508: mov       r3, r4 [0430a0e1]
0x850c: bl        #0x850c [feffffeb] ; reloc=backup_senser_set_process_end/type28
0x8510: b         #0x8598 [200000ea]
0x8514: mov       r1, r6 [0610a0e1]
0x8518: mov       r2, #0x140 [052da0e3]
0x851c: add       r0, sl, #0x14 [14008ae2]
0x8520: bl        #0x8520 [feffffeb] ; reloc=memcpy/type28
0x8524: mov       r0, sl [0a00a0e1]
0x8528: mov       r3, #4 [0430a0e3]
0x852c: mov       r1, r7 [0710a0e1]
0x8530: str       r3, [r0], #4 [043080e4]
0x8534: bl        #0x8534 [feffffeb] ; reloc=backup_senser_malloc/type28
0x8538: subs      r8, r0, #0 [008050e2]
0x853c: bne       #0x8584 [1000001a]
0x8540: ldr       r3, [pc, #0x1ac] [ac319fe5]
0x8544: add       r0, r0, #0x3e [3e0080e2]
0x8548: mov       r1, r8 [0810a0e1]
0x854c: mov       r2, r5 [0520a0e1]
0x8550: str       r3, [sp] [00308de5]
0x8554: ldr       r3, [pc, #0x19c] [9c319fe5]
0x8558: str       r3, [sp, #4] [04308de5]
0x855c: ldr       r3, [pc, #0x1a8] [a8319fe5]
0x8560: bl        #0x8264 [3fffffeb]
0x8564: ldr       r1, [pc, #0x194] [94119fe5]
0x8568: mov       r0, #0x81 [8100a0e3]
0x856c: mov       r2, #3 [0320a0e3]
0x8570: str       r8, [sp] [00808de5]
0x8574: str       r8, [sp, #4] [04808de5]
0x8578: mov       r3, r8 [0830a0e1]
0x857c: bl        #0x857c [feffffeb] ; reloc=backup_logrec/type28
0x8580: b         #0x8694 [430000ea]
0x8584: mov       r0, r6 [0600a0e1]
0x8588: mov       r1, r5 [0510a0e1]
0x858c: mov       r2, r8 [0820a0e1]
0x8590: mov       r3, r7 [0730a0e1]
0x8594: bl        #0x8594 [feffffeb] ; reloc=backup_senser_set_notify_address/type28
0x8598: mov       r0, r4 [0400a0e1]
0x859c: b         #0x86e4 [500000ea]
0x85a0: ldr       r3, [r5] [003095e5]
0x85a4: ldr       r7, [r0, #0x14] [147090e5]
0x85a8: cmp       r3, #4 [040053e3]
0x85ac: ldr       r4, [r5, #0x30] [304095e5]
0x85b0: ldr       r0, [r0, #0x10] [100090e5]
0x85b4: beq       #0x8604 [1200000a]
0x85b8: ldr       r3, [pc, #0x134] [34319fe5]
0x85bc: mov       r0, #0x3e [3e00a0e3]
0x85c0: mov       r1, #0 [0010a0e3]
0x85c4: mov       r2, #1 [0120a0e3]
0x85c8: str       r3, [sp] [00308de5]
0x85cc: ldr       r3, [pc, #0x13c] [3c319fe5]
0x85d0: str       r3, [sp, #4] [04308de5]
0x85d4: ldr       r3, [pc, #0x120] [20319fe5]
0x85d8: bl        #0x8264 [21ffffeb]
0x85dc: mov       r2, #0 [0020a0e3]
0x85e0: mov       r0, #0x81 [8100a0e3]
0x85e4: ldr       r1, [pc, #0x128] [28119fe5]
0x85e8: mov       r3, r2 [0230a0e1]
0x85ec: str       r2, [sp] [00208de5]
0x85f0: str       r2, [sp, #4] [04208de5]
0x85f4: bl        #0x85f4 [feffffeb] ; reloc=backup_logrec/type28
0x85f8: add       r0, r5, #4 [040085e2]
0x85fc: bl        #0x85fc [feffffeb] ; reloc=backup_senser_free/type28
0x8600: b         #0x8694 [230000ea]
0x8604: bl        #0x8604 [feffffeb] ; reloc=arch_phys_to_noncache/type28
0x8608: mov       r3, r7 [0730a0e1]
0x860c: mov       r1, r4 [0410a0e1]
0x8610: mov       r2, r0 [0020a0e1]
0x8614: lsr       r0, r4, #0x10 [2408a0e1]
0x8618: bl        #0x8618 [feffffeb] ; reloc=Backup_write_vsize/type28
0x861c: mov       r7, r0 [0070a0e1]
0x8620: add       r0, r5, #4 [040085e2]
0x8624: bl        #0x8624 [feffffeb] ; reloc=backup_senser_free/type28
0x8628: cmp       r7, #0 [000057e3]
0x862c: bge       #0x8678 [110000aa]
0x8630: ldr       r3, [pc, #0xbc] [bc309fe5]
0x8634: mov       r0, #0x3e [3e00a0e3]
0x8638: mov       r1, #0 [0010a0e3]
0x863c: mov       r2, #1 [0120a0e3]
0x8640: str       r4, [sp, #0xc] [0c408de5]
0x8644: str       r3, [sp] [00308de5]
0x8648: ldr       r3, [pc, #0xc0] [c0309fe5]
0x864c: stmib     sp, {r3, r7} [88008de9]
0x8650: ldr       r3, [pc, #0xb0] [b0309fe5]
0x8654: bl        #0x8264 [02ffffeb]
0x8658: ldr       r1, [pc, #0xb4] [b4109fe5]
0x865c: mov       r0, #0x81 [8100a0e3]
0x8660: mov       r2, #1 [0120a0e3]
0x8664: mov       r3, #0 [0030a0e3]
0x8668: str       r4, [sp] [00408de5]
0x866c: str       r3, [sp, #4] [04308de5]
0x8670: mov       r3, r7 [0730a0e1]
0x8674: b         #0x857c [c0ffffea]
0x8678: mov       r2, #0 [0020a0e3]
0x867c: mov       r0, r6 [0600a0e1]
0x8680: mov       r1, #1 [0110a0e3]
0x8684: mov       r3, r2 [0230a0e1]
0x8688: bl        #0x8688 [feffffeb] ; reloc=backup_senser_set_process_end/type28
0x868c: mov       r0, #0 [0000a0e3]
0x8690: b         #0x86e4 [130000ea]
0x8694: ldr       r4, [pc, #0x50] [50409fe5]
0x8698: mov       r3, #1 [0130a0e3]
0x869c: str       r3, [r4] [003084e5]
0x86a0: ldr       r3, [r4, #0x10] [103094e5]
0x86a4: cmp       r3, #0 [000053e3]
0x86a8: beq       #0x86b4 [0100000a]
0x86ac: add       r0, r4, #4 [040084e2]
0x86b0: bl        #0x86b0 [feffffeb] ; reloc=backup_senser_free/type28
0x86b4: mov       r3, #0 [0030a0e3]
0x86b8: ldr       r0, [pc, #0x58] [58009fe5]
0x86bc: str       r3, [r4, #4] [043084e5]
0x86c0: mov       r1, #0x140 [051da0e3]
0x86c4: str       r3, [r4, #8] [083084e5]
0x86c8: str       r3, [r4, #0xc] [0c3084e5]
0x86cc: str       r3, [r4, #0x10] [103084e5]
0x86d0: bl        #0x86d0 [feffffeb] ; reloc=__memzero/type28
0x86d4: mov       r0, r6 [0600a0e1]
0x86d8: mov       r1, #0x81 [8110a0e3]
0x86dc: bl        #0x86dc [feffffeb] ; reloc=backup_senser_set_error/type28
0x86e0: mvn       r0, #0 [0000e0e3]
0x86e4: sub       sp, fp, #0x24 [24d04be2]
0x86e8: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x86ec: andeq     r0, r0, ip, lsr r2 [3c020000] ; reloc=(unnamed)/type2
0x86f0: andeq     r1, r0, r1, asr r2 [51120000] ; reloc=(unnamed)/type2
0x86f4: andeq     r1, r0, r1, ror r2 [71120000] ; reloc=(unnamed)/type2
0x86f8: andeq     r0, r0, r6, asr #7 [c6030000] ; reloc=(unnamed)/type2
0x86fc: andeq     r1, r0, r7, asr r2 [57120000] ; reloc=(unnamed)/type2
0x8700: andeq     r1, r0, r6, ror r2 [76120000] ; reloc=(unnamed)/type2
0x8704: andeq     r1, r0, sb, lsl #5 [89120000] ; reloc=(unnamed)/type2
0x8708: strheq    r1, [r0], -r6 [b6120000] ; reloc=(unnamed)/type2
0x870c: andeq     r1, r0, r7, ror #5 [e7120000] ; reloc=(unnamed)/type2
0x8710: ldrdeq    r0, r1, [r0], -sb [d9030000] ; reloc=(unnamed)/type2
0x8714: strdeq    r1, r2, [r0], -sp [fd120000] ; reloc=(unnamed)/type2
0x8718: andeq     r0, r0, r0, asr r2 [50020000] ; reloc=(unnamed)/type2
~~~

#### senser_cmd_backup_offset_access at 0xa320 (1236 bytes, ARM)

Calls:
- 0xa368 -> 0xa368 (backup_senser_free/type28).
- 0xa38c -> 0xa38c (__memzero/type28).
- 0xa3bc -> 0xa3bc (backup_logrec/type28).
- 0xa3f0 -> 0x99d8 (no relocation).
- 0xa410 -> 0xa410 (Backup_get_datasize/type28).
- 0xa478 -> 0x99d8 (no relocation).
- 0xa4a4 -> 0xa4a4 (memcpy/type28).
- 0xa4b0 -> 0xa4b0 (backup_senser_malloc/type28).
- 0xa4dc -> 0x99d8 (no relocation).
- 0xa4fc -> 0xa4fc (arch_phys_to_noncache/type28).
- 0xa508 -> 0xa508 (Backup_read/type28).
- 0xa52c -> 0xa52c (backup_senser_set_process_end/type28).
- 0xa56c -> 0x99d8 (no relocation).
- 0xa58c -> 0xa58c (backup_logrec/type28).
- 0xa5b0 -> 0xa5b0 (backup_senser_set_notify_address/type28).
- 0xa5e4 -> 0x99d8 (no relocation).
- 0xa628 -> 0x99d8 (no relocation).
- 0xa644 -> 0xa644 (backup_logrec/type28).
- 0xa64c -> 0xa64c (backup_senser_free/type28).
- 0xa658 -> 0xa658 (Backup_get_datasize/type28).
- 0xa664 -> 0xa664 (arch_phys_to_noncache/type28).
- 0xa678 -> 0xa678 (Backup_write_vsize/type28).
- 0xa684 -> 0xa684 (backup_senser_free/type28).
- 0xa6b0 -> 0x99d8 (no relocation).
- 0xa6d0 -> 0xa6d0 (backup_logrec/type28).
- 0xa6e8 -> 0xa6e8 (backup_senser_set_process_end/type28).
- 0xa6f4 -> 0xa6f4 (backup_senser_free/type28).
- 0xa724 -> 0x99d8 (no relocation).
- 0xa74c -> 0xa74c (backup_senser_set_finish_delete_data/type28).
- 0xa770 -> 0xa770 (backup_senser_free/type28).
- 0xa790 -> 0xa790 (__memzero/type28).
- 0xa79c -> 0xa79c (backup_senser_set_error/type28).

Literal references:
- 0xa338 -> 0xa7b4; word 0000078c; (unnamed)/type2.
- 0xa36c -> 0xa7b4; word 0000078c; (unnamed)/type2.
- 0xa3ac -> 0xa7b8; word 0000174b; (unnamed)/type2.
- 0xa3d0 -> 0xa7bc; word 000015e3; (unnamed)/type2.
- 0xa3e4 -> 0xa7c0; word 000004dd; (unnamed)/type2.
- 0xa3ec -> 0xa7c4; word 00001614; (unnamed)/type2.
- 0xa400 -> 0xa7c8; word 00001759; (unnamed)/type2.
- 0xa444 -> 0xa7bc; word 000015e3; (unnamed)/type2.
- 0xa460 -> 0xa7c0; word 000004dd; (unnamed)/type2.
- 0xa474 -> 0xa7cc; word 00001774; (unnamed)/type2.
- 0xa488 -> 0xa7c8; word 00001759; (unnamed)/type2.
- 0xa4bc -> 0xa7bc; word 000015e3; (unnamed)/type2.
- 0xa4d0 -> 0xa7c0; word 000004dd; (unnamed)/type2.
- 0xa4d8 -> 0xa7d0; word 0000165b; (unnamed)/type2.
- 0xa4ec -> 0xa7c8; word 00001759; (unnamed)/type2.
- 0xa544 -> 0xa7bc; word 000015e3; (unnamed)/type2.
- 0xa558 -> 0xa7c0; word 000004dd; (unnamed)/type2.
- 0xa55c -> 0xa7d4; word 000017af; (unnamed)/type2.
- 0xa578 -> 0xa7c8; word 00001759; (unnamed)/type2.
- 0xa5b4 -> 0xa7bc; word 000015e3; (unnamed)/type2.
- 0xa5cc -> 0xa7c0; word 000004dd; (unnamed)/type2.
- 0xa5e0 -> 0xa7d8; word 000016ee; (unnamed)/type2.
- 0xa608 -> 0xa7bc; word 000015e3; (unnamed)/type2.
- 0xa61c -> 0xa7dc; word 000004f8; (unnamed)/type2.
- 0xa624 -> 0xa7c4; word 00001614; (unnamed)/type2.
- 0xa634 -> 0xa7e0; word 000017f0; (unnamed)/type2.
- 0xa690 -> 0xa7bc; word 000015e3; (unnamed)/type2.
- 0xa6a4 -> 0xa7dc; word 000004f8; (unnamed)/type2.
- 0xa6ac -> 0xa7e4; word 000016b2; (unnamed)/type2.
- 0xa6b4 -> 0xa7e0; word 000017f0; (unnamed)/type2.
- 0xa704 -> 0xa7bc; word 000015e3; (unnamed)/type2.
- 0xa718 -> 0xa7e8; word 00000512; (unnamed)/type2.
- 0xa720 -> 0xa7c4; word 00001614; (unnamed)/type2.
- 0xa728 -> 0xa7ec; word 0000180a; (unnamed)/type2.
- 0xa754 -> 0xa7b4; word 0000078c; (unnamed)/type2.
- 0xa778 -> 0xa7f0; word 00000a48; (unnamed)/type2.

~~~asm
0xa320: mov       ip, sp [0dc0a0e1]
0xa324: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0xa328: sub       fp, ip, #4 [04b04ce2]
0xa32c: sub       sp, sp, #0x34 [34d04de2]
0xa330: ldrb      r3, [r0] [0030d0e5]
0xa334: mov       r4, r0 [0040a0e1]
0xa338: ldr       r5, [pc, #0x474] [74549fe5]
0xa33c: cmp       r3, #4 [040053e3]
0xa340: beq       #0xa5ec [a900000a]
0xa344: cmp       r3, #0x10 [100053e3]
0xa348: beq       #0xa6f0 [e800000a]
0xa34c: cmp       r3, #1 [010053e3]
0xa350: bne       #0xa754 [ff00001a]
0xa354: str       r3, [r5, #0x2a8] [a83285e5]
0xa358: ldr       r3, [r5, #0x2b8] [b83295e5]
0xa35c: cmp       r3, #0 [000053e3]
0xa360: beq       #0xa36c [0100000a]
0xa364: add       r0, r5, #0x2ac [ab0f85e2]
0xa368: bl        #0xa368 [feffffeb] ; reloc=backup_senser_free/type28
0xa36c: ldr       r6, [pc, #0x440] [40649fe5]
0xa370: mov       r7, #0 [0070a0e3]
0xa374: mov       r1, #0x140 [051da0e3]
0xa378: add       r0, r6, #0x2bc [af0f86e2]
0xa37c: str       r7, [r6, #0x2ac] [ac7286e5]
0xa380: str       r7, [r6, #0x2b0] [b07286e5]
0xa384: str       r7, [r6, #0x2b4] [b47286e5]
0xa388: str       r7, [r6, #0x2b8] [b87286e5]
0xa38c: bl        #0xa38c [feffffeb] ; reloc=__memzero/type28
0xa390: add       r3, r4, #0x1c [1c3084e2]
0xa394: ldr       sl, [r4, #0x1c] [1ca094e5]
0xa398: mov       r0, #4 [0400a0e3]
0xa39c: ldr       r8, [r3, #4] [048093e5]
0xa3a0: ldr       sb, [r3, #8] [089093e5]
0xa3a4: ldr       r5, [r3, #0xc] [0c5093e5]
0xa3a8: mov       r2, r8 [0820a0e1]
0xa3ac: ldr       r1, [pc, #0x404] [04149fe5]
0xa3b0: mov       r3, sl [0a30a0e1]
0xa3b4: str       sb, [sp] [00908de5]
0xa3b8: str       r5, [sp, #4] [04508de5]
0xa3bc: bl        #0xa3bc [feffffeb] ; reloc=backup_logrec/type28
0xa3c0: ldr       r2, [r6, #0x2a8] [a82296e5]
0xa3c4: cmp       r2, #1 [010052e3]
0xa3c8: str       r2, [fp, #-0x34] [34200be5]
0xa3cc: beq       #0xa40c [0e00000a]
0xa3d0: ldr       r3, [pc, #0x3e4] [e4339fe5]
0xa3d4: mov       r0, #0x3e [3e00a0e3]
0xa3d8: mov       r1, r7 [0710a0e1]
0xa3dc: mov       r2, #1 [0120a0e3]
0xa3e0: str       r3, [sp] [00308de5]
0xa3e4: ldr       r3, [pc, #0x3d4] [d4339fe5]
0xa3e8: str       r3, [sp, #4] [04308de5]
0xa3ec: ldr       r3, [pc, #0x3d0] [d0339fe5]
0xa3f0: bl        #0x99d8 [78fdffeb]
0xa3f4: str       r7, [sp] [00708de5]
0xa3f8: str       r7, [sp, #4] [04708de5]
0xa3fc: mov       r0, #0x81 [8100a0e3]
0xa400: ldr       r1, [pc, #0x3c0] [c0139fe5]
0xa404: mov       r2, r7 [0720a0e1]
0xa408: b         #0xa73c [cb0000ea]
0xa40c: mov       r0, r8 [0800a0e1]
0xa410: bl        #0xa410 [feffffeb] ; reloc=Backup_get_datasize/type28
0xa414: cmp       sl, #1 [01005ae3]
0xa418: movls     r3, #0 [0030a093]
0xa41c: movhi     r3, #1 [0130a083]
0xa420: cmp       r5, #0 [000055e3]
0xa424: orreq     r3, r3, #1 [01308303]
0xa428: str       r0, [fp, #-0x30] [30000be5]
0xa42c: cmp       r3, #0 [000053e3]
0xa430: str       r3, [fp, #-0x38] [38300be5]
0xa434: bne       #0xa444 [0200001a]
0xa438: add       r3, r5, sb [093085e0]
0xa43c: cmp       r0, r3 [030050e1]
0xa440: bge       #0xa498 [140000aa]
0xa444: ldr       r3, [pc, #0x370] [70339fe5]
0xa448: mov       r0, #0x3e [3e00a0e3]
0xa44c: mov       r1, #0 [0010a0e3]
0xa450: mov       r2, #1 [0120a0e3]
0xa454: str       r5, [sp, #0x14] [14508de5]
0xa458: add       r5, r5, sb [095085e0]
0xa45c: str       r3, [sp] [00308de5]
0xa460: ldr       r3, [pc, #0x358] [58339fe5]
0xa464: str       sb, [sp, #0x10] [10908de5]
0xa468: stmib     sp, {r3, r8, sl} [08058de9]
0xa46c: ldr       r3, [fp, #-0x30] [30301be5]
0xa470: str       r3, [sp, #0x18] [18308de5]
0xa474: ldr       r3, [pc, #0x350] [50339fe5]
0xa478: bl        #0x99d8 [56fdffeb]
0xa47c: str       sl, [sp] [00a08de5]
0xa480: str       r5, [sp, #4] [04508de5]
0xa484: mov       r0, #0x81 [8100a0e3]
0xa488: ldr       r1, [pc, #0x338] [38139fe5]
0xa48c: mov       r2, #1 [0120a0e3]
0xa490: mov       r3, r8 [0830a0e1]
0xa494: b         #0xa6d0 [8d0000ea]
0xa498: mov       r1, r4 [0410a0e1]
0xa49c: mov       r2, #0x140 [052da0e3]
0xa4a0: add       r0, r6, #0x2bc [af0f86e2]
0xa4a4: bl        #0xa4a4 [feffffeb] ; reloc=memcpy/type28
0xa4a8: add       r0, r6, #0x2ac [ab0f86e2]
0xa4ac: ldr       r1, [fp, #-0x30] [30101be5]
0xa4b0: bl        #0xa4b0 [feffffeb] ; reloc=backup_senser_malloc/type28
0xa4b4: subs      r7, r0, #0 [007050e2]
0xa4b8: bne       #0xa4fc [0f00001a]
0xa4bc: ldr       r3, [pc, #0x2f8] [f8329fe5]
0xa4c0: add       r0, r0, #0x3e [3e0080e2]
0xa4c4: mov       r1, r7 [0710a0e1]
0xa4c8: ldr       r2, [fp, #-0x34] [34201be5]
0xa4cc: str       r3, [sp] [00308de5]
0xa4d0: ldr       r3, [pc, #0x2e8] [e8329fe5]
0xa4d4: str       r3, [sp, #4] [04308de5]
0xa4d8: ldr       r3, [pc, #0x2f0] [f0329fe5]
0xa4dc: bl        #0x99d8 [3dfdffeb]
0xa4e0: str       r7, [sp] [00708de5]
0xa4e4: str       r7, [sp, #4] [04708de5]
0xa4e8: mov       r0, #0x81 [8100a0e3]
0xa4ec: ldr       r1, [pc, #0x2d4] [d4129fe5]
0xa4f0: mov       r2, #2 [0220a0e3]
0xa4f4: mov       r3, r7 [0730a0e1]
0xa4f8: b         #0xa6d0 [740000ea]
0xa4fc: bl        #0xa4fc [feffffeb] ; reloc=arch_phys_to_noncache/type28
0xa500: mov       r1, r0 [0010a0e1]
0xa504: mov       r0, r8 [0800a0e1]
0xa508: bl        #0xa508 [feffffeb] ; reloc=Backup_read/type28
0xa50c: cmp       sl, #1 [01005ae3]
0xa510: beq       #0xa534 [0700000a]
0xa514: mov       r3, #0x10 [1030a0e3]
0xa518: mov       r0, r4 [0400a0e1]
0xa51c: str       r3, [r6, #0x2a8] [a83286e5]
0xa520: add       r2, r7, sb [092087e0]
0xa524: ldr       r1, [fp, #-0x34] [34101be5]
0xa528: mov       r3, r5 [0530a0e1]
0xa52c: bl        #0xa52c [feffffeb] ; reloc=backup_senser_set_process_end/type28
0xa530: b         #0xa5b4 [1f0000ea]
0xa534: ldr       r3, [r4, #4] [043094e5]
0xa538: sub       r2, r3, #0x14 [142043e2]
0xa53c: cmp       r5, r2 [020055e1]
0xa540: bls       #0xa598 [1400009a]
0xa544: ldr       r2, [pc, #0x270] [70229fe5]
0xa548: mov       r0, #0x3e [3e00a0e3]
0xa54c: str       r3, [sp, #0x10] [10308de5]
0xa550: ldr       r1, [fp, #-0x38] [38101be5]
0xa554: str       r2, [sp] [00208de5]
0xa558: ldr       r2, [pc, #0x260] [60229fe5]
0xa55c: ldr       r3, [pc, #0x270] [70329fe5]
0xa560: str       r5, [sp, #0xc] [0c508de5]
0xa564: stmib     sp, {r2, r8} [04018de9]
0xa568: mov       r2, sl [0a20a0e1]
0xa56c: bl        #0x99d8 [19fdffeb]
0xa570: ldr       r3, [r4, #4] [043094e5]
0xa574: mov       r0, #0x81 [8100a0e3]
0xa578: ldr       r1, [pc, #0x248] [48129fe5]
0xa57c: mov       r2, #3 [0320a0e3]
0xa580: str       r5, [sp] [00508de5]
0xa584: str       r3, [sp, #4] [04308de5]
0xa588: mov       r3, r8 [0830a0e1]
0xa58c: bl        #0xa58c [feffffeb] ; reloc=backup_logrec/type28
0xa590: add       r0, r6, #0x2ac [ab0f86e2]
0xa594: b         #0xa64c [2c0000ea]
0xa598: mov       r3, #4 [0430a0e3]
0xa59c: mov       r0, r4 [0400a0e1]
0xa5a0: str       r3, [r6, #0x2a8] [a83286e5]
0xa5a4: mov       r1, sl [0a10a0e1]
0xa5a8: add       r2, r7, sb [092087e0]
0xa5ac: mov       r3, r5 [0530a0e1]
0xa5b0: bl        #0xa5b0 [feffffeb] ; reloc=backup_senser_set_notify_address/type28
0xa5b4: ldr       r3, [pc, #0x200] [00329fe5]
0xa5b8: mov       r0, #0x3e [3e00a0e3]
0xa5bc: ldr       r2, [fp, #-0x30] [30201be5]
0xa5c0: mov       r1, #0 [0010a0e3]
0xa5c4: str       sb, [sp, #0x10] [10908de5]
0xa5c8: str       r3, [sp] [00308de5]
0xa5cc: ldr       r3, [pc, #0x1ec] [ec319fe5]
0xa5d0: str       r2, [sp, #0x18] [18208de5]
0xa5d4: mov       r2, #3 [0320a0e3]
0xa5d8: str       r5, [sp, #0x14] [14508de5]
0xa5dc: stmib     sp, {r3, r8, sl} [08058de9]
0xa5e0: ldr       r3, [pc, #0x1f0] [f0319fe5]
0xa5e4: bl        #0x99d8 [fbfcffeb]
0xa5e8: b         #0xa7a8 [6e0000ea]
0xa5ec: add       r3, r0, #0x1c [1c3080e2]
0xa5f0: ldr       sl, [r0, #0x10] [10a090e5]
0xa5f4: ldr       r8, [r3, #8] [088093e5]
0xa5f8: ldr       r6, [r3, #4] [046093e5]
0xa5fc: ldr       r3, [r5, #0x2a8] [a83295e5]
0xa600: cmp       r3, #4 [040053e3]
0xa604: beq       #0xa654 [1200000a]
0xa608: ldr       r3, [pc, #0x1ac] [ac319fe5]
0xa60c: mov       r0, #0x3e [3e00a0e3]
0xa610: mov       r1, #0 [0010a0e3]
0xa614: mov       r2, #1 [0120a0e3]
0xa618: str       r3, [sp] [00308de5]
0xa61c: ldr       r3, [pc, #0x1b8] [b8319fe5]
0xa620: str       r3, [sp, #4] [04308de5]
0xa624: ldr       r3, [pc, #0x198] [98319fe5]
0xa628: bl        #0x99d8 [eafcffeb]
0xa62c: mov       r2, #0 [0020a0e3]
0xa630: mov       r0, #0x81 [8100a0e3]
0xa634: ldr       r1, [pc, #0x1a4] [a4119fe5]
0xa638: mov       r3, r2 [0230a0e1]
0xa63c: str       r2, [sp] [00208de5]
0xa640: str       r2, [sp, #4] [04208de5]
0xa644: bl        #0xa644 [feffffeb] ; reloc=backup_logrec/type28
0xa648: add       r0, r5, #0x2ac [ab0f85e2]
0xa64c: bl        #0xa64c [feffffeb] ; reloc=backup_senser_free/type28
0xa650: b         #0xa754 [3f0000ea]
0xa654: mov       r0, r6 [0600a0e1]
0xa658: bl        #0xa658 [feffffeb] ; reloc=Backup_get_datasize/type28
0xa65c: mov       r7, r0 [0070a0e1]
0xa660: rsb       r0, r8, sl [0a0068e0]
0xa664: bl        #0xa664 [feffffeb] ; reloc=arch_phys_to_noncache/type28
0xa668: mov       r3, r7 [0730a0e1]
0xa66c: mov       r1, r6 [0610a0e1]
0xa670: mov       r2, r0 [0020a0e1]
0xa674: lsr       r0, r6, #0x10 [2608a0e1]
0xa678: bl        #0xa678 [feffffeb] ; reloc=Backup_write_vsize/type28
0xa67c: mov       r7, r0 [0070a0e1]
0xa680: add       r0, r5, #0x2ac [ab0f85e2]
0xa684: bl        #0xa684 [feffffeb] ; reloc=backup_senser_free/type28
0xa688: cmp       r7, #0 [000057e3]
0xa68c: bge       #0xa6d8 [110000aa]
0xa690: ldr       r3, [pc, #0x124] [24319fe5]
0xa694: mov       r0, #0x3e [3e00a0e3]
0xa698: mov       r1, #0 [0010a0e3]
0xa69c: mov       r2, #1 [0120a0e3]
0xa6a0: str       r3, [sp] [00308de5]
0xa6a4: ldr       r3, [pc, #0x130] [30319fe5]
0xa6a8: stmib     sp, {r3, r6, r7} [c8008de9]
0xa6ac: ldr       r3, [pc, #0x130] [30319fe5]
0xa6b0: bl        #0x99d8 [c8fcffeb]
0xa6b4: ldr       r1, [pc, #0x124] [24119fe5]
0xa6b8: mov       r3, #0 [0030a0e3]
0xa6bc: mov       r0, #0x81 [8100a0e3]
0xa6c0: str       r3, [sp, #4] [04308de5]
0xa6c4: mov       r2, #1 [0120a0e3]
0xa6c8: mov       r3, r6 [0630a0e1]
0xa6cc: str       r7, [sp] [00708de5]
0xa6d0: bl        #0xa6d0 [feffffeb] ; reloc=backup_logrec/type28
0xa6d4: b         #0xa754 [1e0000ea]
0xa6d8: mov       r2, #0 [0020a0e3]
0xa6dc: mov       r0, r4 [0400a0e1]
0xa6e0: mov       r1, #1 [0110a0e3]
0xa6e4: mov       r3, r2 [0230a0e1]
0xa6e8: bl        #0xa6e8 [feffffeb] ; reloc=backup_senser_set_process_end/type28
0xa6ec: b         #0xa7a8 [2d0000ea]
0xa6f0: add       r0, r5, #0x2ac [ab0f85e2]
0xa6f4: bl        #0xa6f4 [feffffeb] ; reloc=backup_senser_free/type28
0xa6f8: ldr       r3, [r5, #0x2a8] [a83295e5]
0xa6fc: cmp       r3, #0x10 [100053e3]
0xa700: beq       #0xa744 [0f00000a]
0xa704: ldr       r3, [pc, #0xb0] [b0309fe5]
0xa708: mov       r0, #0x3e [3e00a0e3]
0xa70c: mov       r1, #0 [0010a0e3]
0xa710: mov       r2, #1 [0120a0e3]
0xa714: str       r3, [sp] [00308de5]
0xa718: ldr       r3, [pc, #0xc8] [c8309fe5]
0xa71c: str       r3, [sp, #4] [04308de5]
0xa720: ldr       r3, [pc, #0x9c] [9c309fe5]
0xa724: bl        #0x99d8 [abfcffeb]
0xa728: ldr       r1, [pc, #0xbc] [bc109fe5]
0xa72c: mov       r0, #0x81 [8100a0e3]
0xa730: mov       r2, #0 [0020a0e3]
0xa734: str       r2, [sp] [00208de5]
0xa738: str       r2, [sp, #4] [04208de5]
0xa73c: mov       r3, r2 [0230a0e1]
0xa740: b         #0xa6d0 [e2ffffea]
0xa744: mov       r0, r4 [0400a0e1]
0xa748: mov       r1, #1 [0110a0e3]
0xa74c: bl        #0xa74c [feffffeb] ; reloc=backup_senser_set_finish_delete_data/type28
0xa750: b         #0xa7a8 [140000ea]
0xa754: ldr       r5, [pc, #0x58] [58509fe5]
0xa758: mov       r3, #1 [0130a0e3]
0xa75c: str       r3, [r5, #0x2a8] [a83285e5]
0xa760: ldr       r3, [r5, #0x2b8] [b83295e5]
0xa764: cmp       r3, #0 [000053e3]
0xa768: beq       #0xa774 [0100000a]
0xa76c: add       r0, r5, #0x2ac [ab0f85e2]
0xa770: bl        #0xa770 [feffffeb] ; reloc=backup_senser_free/type28
0xa774: mov       r3, #0 [0030a0e3]
0xa778: ldr       r0, [pc, #0x70] [70009fe5]
0xa77c: str       r3, [r5, #0x2ac] [ac3285e5]
0xa780: mov       r1, #0x140 [051da0e3]
0xa784: str       r3, [r5, #0x2b0] [b03285e5]
0xa788: str       r3, [r5, #0x2b4] [b43285e5]
0xa78c: str       r3, [r5, #0x2b8] [b83285e5]
0xa790: bl        #0xa790 [feffffeb] ; reloc=__memzero/type28
0xa794: mov       r0, r4 [0400a0e1]
0xa798: mov       r1, #0x81 [8110a0e3]
0xa79c: bl        #0xa79c [feffffeb] ; reloc=backup_senser_set_error/type28
0xa7a0: mvn       r0, #0 [0000e0e3]
0xa7a4: b         #0xa7ac [000000ea]
0xa7a8: mov       r0, #0 [0000a0e3]
0xa7ac: sub       sp, fp, #0x28 [28d04be2]
0xa7b0: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0xa7b4: andeq     r0, r0, ip, lsl #15 [8c070000] ; reloc=(unnamed)/type2
0xa7b8: andeq     r1, r0, fp, asr #14 [4b170000] ; reloc=(unnamed)/type2
0xa7bc: andeq     r1, r0, r3, ror #11 [e3150000] ; reloc=(unnamed)/type2
0xa7c0: ldrdeq    r0, r1, [r0], -sp [dd040000] ; reloc=(unnamed)/type2
0xa7c4: andeq     r1, r0, r4, lsl r6 [14160000] ; reloc=(unnamed)/type2
0xa7c8: andeq     r1, r0, sb, asr r7 [59170000] ; reloc=(unnamed)/type2
0xa7cc: andeq     r1, r0, r4, ror r7 [74170000] ; reloc=(unnamed)/type2
0xa7d0: andeq     r1, r0, fp, asr r6 [5b160000] ; reloc=(unnamed)/type2
0xa7d4: andeq     r1, r0, pc, lsr #15 [af170000] ; reloc=(unnamed)/type2
0xa7d8: andeq     r1, r0, lr, ror #13 [ee160000] ; reloc=(unnamed)/type2
0xa7dc: strdeq    r0, r1, [r0], -r8 [f8040000] ; reloc=(unnamed)/type2
0xa7e0: strdeq    r1, r2, [r0], -r0 [f0170000] ; reloc=(unnamed)/type2
0xa7e4: strheq    r1, [r0], -r2 [b2160000] ; reloc=(unnamed)/type2
0xa7e8: andeq     r0, r0, r2, lsl r5 [12050000] ; reloc=(unnamed)/type2
0xa7ec: andeq     r1, r0, sl, lsl #16 [0a180000] ; reloc=(unnamed)/type2
0xa7f0: andeq     r0, r0, r8, asr #20 [480a0000] ; reloc=(unnamed)/type2
~~~

#### backup_logrec at 0xb50c (760 bytes, ARM)

Calls:
- 0xb540 -> 0xb540 (strlen/type28).
- 0xb578 -> 0xb578 (__udif_kmalloc/type28).
- 0xb588 -> 0xb588 (__kmalloc/type28).
- 0xb5b8 -> 0xb3fc (no relocation).
- 0xb5cc -> 0xb5cc (__memzero/type28).
- 0xb5e4 -> 0xb5e4 (strlen/type28).
- 0xb5f4 -> 0xb5f4 (memcpy/type28).
- 0xb5fc -> 0xb5fc (strlen/type28).
- 0xb614 -> 0xb614 (memcpy/type28).
- 0xb61c -> 0xb61c (strlen/type28).
- 0xb65c -> 0xb65c (osal_valloc_msg_wait/type28).
- 0xb6a8 -> 0xb6a8 (memset/type28).
- 0xb6b8 -> 0xb6b8 (osal_snd_sync_direct/type28).
- 0xb6d0 -> 0xb6d0 (memcpy/type28).
- 0xb6e4 -> 0xb6e4 (osal_snd_msg/type28).
- 0xb700 -> 0xb700 (osal_valloc_msg_wait/type28).
- 0xb74c -> 0xb74c (memset/type28).
- 0xb75c -> 0xb75c (osal_snd_sync_direct/type28).
- 0xb77c -> 0xb77c (osal_snd_sync_msg/type28).
- 0xb788 -> 0xb788 (osal_free_msg/type28).
- 0xb7ac -> 0xb3fc (no relocation).
- 0xb7c4 -> 0xb7c4 (__udif_kfree/type28).
- 0xb7d0 -> 0xb7d0 (kfree/type28).

Literal references:
- 0xb544 -> 0xb7dc; word 00000000; udif_km_debug/type2.
- 0xb574 -> 0xb7e0; word 00001a12; (unnamed)/type2.
- 0xb598 -> 0xb7e4; word 00001a31; (unnamed)/type2.
- 0xb5ac -> 0xb7e8; word 0000057c; (unnamed)/type2.
- 0xb5b4 -> 0xb7ec; word 00001a1b; (unnamed)/type2.
- 0xb644 -> 0xb7f0; word fffffc00; no relocation.
- 0xb64c -> 0xb7f4; word 008f013a; no relocation.
- 0xb6ac -> 0xb7f8; word 00910042; no relocation.
- 0xb6d4 -> 0xb7f4; word 008f013a; no relocation.
- 0xb6f4 -> 0xb7fc; word 008f0313; no relocation.
- 0xb750 -> 0xb7f8; word 00910042; no relocation.
- 0xb768 -> 0xb7f4; word 008f013a; no relocation.
- 0xb770 -> 0xb7fc; word 008f0313; no relocation.
- 0xb780 -> 0xb7fc; word 008f0313; no relocation.
- 0xb78c -> 0xb7e4; word 00001a31; (unnamed)/type2.
- 0xb7a0 -> 0xb7e8; word 0000057c; (unnamed)/type2.
- 0xb7a8 -> 0xb800; word 00001a36; (unnamed)/type2.
- 0xb7b0 -> 0xb7dc; word 00000000; udif_km_debug/type2.

~~~asm
0xb50c: mov       ip, sp [0dc0a0e1]
0xb510: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0xb514: sub       fp, ip, #4 [04b04ce2]
0xb518: sub       sp, sp, #0x48 [48d04de2]
0xb51c: str       r3, [fp, #-0x34] [34300be5]
0xb520: mov       r7, r0 [0070a0e1]
0xb524: ldr       r3, [fp, #4] [04309be5]
0xb528: mov       r0, r1 [0100a0e1]
0xb52c: mov       r6, r1 [0160a0e1]
0xb530: str       r2, [fp, #-0x38] [38200be5]
0xb534: str       r3, [fp, #-0x30] [30300be5]
0xb538: ldr       r3, [fp, #8] [08309be5]
0xb53c: str       r3, [fp, #-0x2c] [2c300be5]
0xb540: bl        #0xb540 [feffffeb] ; reloc=strlen/type28
0xb544: ldr       r3, [pc, #0x290] [90329fe5]
0xb548: ldr       r3, [r3] [003093e5]
0xb54c: add       r5, r0, #0x14 [145080e2]
0xb550: cmp       r5, #0x4000 [010955e3]
0xb554: rsbhi     r5, r5, #0x4000 [01596582]
0xb558: movls     r8, #0x10 [1080a093]
0xb55c: addhi     r8, r5, #0x10 [10808582]
0xb560: movhi     r5, #0x4000 [0159a083]
0xb564: cmp       r3, #0 [000053e3]
0xb568: beq       #0xb580 [0400000a]
0xb56c: mov       r1, r5 [0510a0e1]
0xb570: mov       r2, #0xd0 [d020a0e3]
0xb574: ldr       r0, [pc, #0x264] [64029fe5]
0xb578: bl        #0xb578 [feffffeb] ; reloc=__udif_kmalloc/type28
0xb57c: b         #0xb58c [020000ea]
0xb580: mov       r0, r5 [0500a0e1]
0xb584: mov       r1, #0xd0 [d010a0e3]
0xb588: bl        #0xb588 [feffffeb] ; reloc=__kmalloc/type28
0xb58c: cmp       r0, #0 [000050e3]
0xb590: mov       r4, r0 [0040a0e1]
0xb594: bne       #0xb5c0 [0900001a]
0xb598: ldr       r3, [pc, #0x244] [44329fe5]
0xb59c: mov       r0, #0x3e [3e00a0e3]
0xb5a0: mov       r1, r4 [0410a0e1]
0xb5a4: mov       r2, #1 [0120a0e3]
0xb5a8: str       r3, [sp] [00308de5]
0xb5ac: ldr       r3, [pc, #0x234] [34329fe5]
0xb5b0: str       r3, [sp, #4] [04308de5]
0xb5b4: ldr       r3, [pc, #0x230] [30329fe5]
0xb5b8: bl        #0xb3fc [8fffffeb]
0xb5bc: b         #0xb7d4 [840000ea]
0xb5c0: cmp       r5, #0 [000055e3]
0xb5c4: beq       #0xb5d0 [0100000a]
0xb5c8: mov       r1, r5 [0510a0e1]
0xb5cc: bl        #0xb5cc [feffffeb] ; reloc=__memzero/type28
0xb5d0: mov       sl, r4 [04a0a0e1]
0xb5d4: and       r3, r7, #0x7f [7f3007e2]
0xb5d8: orr       r3, r3, #0x10 [103083e3]
0xb5dc: mov       r0, r6 [0600a0e1]
0xb5e0: strb      r3, [sl], #1 [0130cae4]
0xb5e4: bl        #0xb5e4 [feffffeb] ; reloc=strlen/type28
0xb5e8: mov       r1, r6 [0610a0e1]
0xb5ec: mov       r2, r0 [0020a0e1]
0xb5f0: mov       r0, sl [0a00a0e1]
0xb5f4: bl        #0xb5f4 [feffffeb] ; reloc=memcpy/type28
0xb5f8: mov       r0, r6 [0600a0e1]
0xb5fc: bl        #0xb5fc [feffffeb] ; reloc=strlen/type28
0xb600: mov       r2, r8 [0820a0e1]
0xb604: sub       r1, fp, #0x38 [38104be2]
0xb608: add       r8, r8, #2 [028088e2]
0xb60c: add       r0, r0, #2 [020080e2]
0xb610: add       r0, r4, r0 [000084e0]
0xb614: bl        #0xb614 [feffffeb] ; reloc=memcpy/type28
0xb618: mov       r0, r6 [0600a0e1]
0xb61c: bl        #0xb61c [feffffeb] ; reloc=strlen/type28
0xb620: tst       r7, #0x80 [800017e3]
0xb624: mov       r2, #0xd [0d20a0e3]
0xb628: add       r8, r8, r0 [008088e0]
0xb62c: add       r3, r4, r8 [083084e0]
0xb630: strb      r2, [r4, r8] [0820c4e7]
0xb634: mov       r2, #0xa [0a20a0e3]
0xb638: strb      r2, [r3, #1] [0120c3e5]
0xb63c: beq       #0xb7b0 [5b00000a]
0xb640: cmp       r5, #0 [000055e3]
0xb644: ldreq     r6, [pc, #0x1a4] [a4619f05]
0xb648: beq       #0xb78c [4f00000a]
0xb64c: ldr       r0, [pc, #0x1a0] [a0019fe5]
0xb650: sub       r1, fp, #0x28 [28104be2]
0xb654: add       r2, r5, #0x20 [202085e2]
0xb658: mov       r3, #0 [0030a0e3]
0xb65c: bl        #0xb65c [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0xb660: subs      r6, r0, #0 [006050e2]
0xb664: bne       #0xb6f0 [2100001a]
0xb668: ldr       r7, [fp, #-0x28] [28701be5]
0xb66c: mov       r3, #2 [0230a0e3]
0xb670: cmn       r7, #0x10 [100077e3]
0xb674: strh      r3, [r7] [b030c7e1]
0xb678: mov       r3, #0x3e [3e30a0e3]
0xb67c: strh      r3, [r7, #2] [b230c7e1]
0xb680: mov       r3, #1 [0130a0e3]
0xb684: stmib     r7, {r3, r5} [280087e9]
0xb688: beq       #0xb6c4 [0d00000a]
0xb68c: mov       r8, #0x20 [2080a0e3]
0xb690: mov       r3, #0 [0030a0e3]
0xb694: mov       r2, #0 [0020a0e3]
0xb698: mov       r1, r6 [0610a0e1]
0xb69c: strd      r2, r3, [r7, #0x10] [f021c7e1]
0xb6a0: sub       r0, fp, #0x5c [5c004be2]
0xb6a4: mov       r2, r8 [0820a0e1]
0xb6a8: bl        #0xb6a8 [feffffeb] ; reloc=memset/type28
0xb6ac: ldr       r0, [pc, #0x144] [44019fe5]
0xb6b0: sub       r1, fp, #0x5c [5c104be2]
0xb6b4: str       r8, [fp, #-0x5c] [5c800be5]
0xb6b8: bl        #0xb6b8 [feffffeb] ; reloc=osal_snd_sync_direct/type28
0xb6bc: ldrd      r2, r3, [fp, #-0x44] [d4244be1]
0xb6c0: strd      r2, r3, [r7, #0x10] [f021c7e1]
0xb6c4: mov       r1, r4 [0410a0e1]
0xb6c8: mov       r2, r5 [0520a0e1]
0xb6cc: add       r0, r7, #0x18 [180087e2]
0xb6d0: bl        #0xb6d0 [feffffeb] ; reloc=memcpy/type28
0xb6d4: ldr       r0, [pc, #0x118] [18019fe5]
0xb6d8: ldr       r3, [fp, #-0x28] [28301be5]
0xb6dc: str       r0, [r3, #-4] [040003e5]
0xb6e0: ldr       r1, [fp, #-0x28] [28101be5]
0xb6e4: bl        #0xb6e4 [feffffeb] ; reloc=osal_snd_msg/type28
0xb6e8: subs      r6, r0, #0 [006050e2]
0xb6ec: beq       #0xb7b0 [2f00000a]
0xb6f0: sub       r1, fp, #0x28 [28104be2]
0xb6f4: ldr       r0, [pc, #0x100] [00019fe5]
0xb6f8: mov       r2, #0x20 [2020a0e3]
0xb6fc: mov       r3, #0 [0030a0e3]
0xb700: bl        #0xb700 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0xb704: subs      r1, r0, #0 [001050e2]
0xb708: bne       #0xb78c [1f00001a]
0xb70c: ldr       r5, [fp, #-0x28] [28501be5]
0xb710: mov       r3, #0xf [0f30a0e3]
0xb714: cmn       r5, #0x10 [100075e3]
0xb718: strh      r3, [r5] [b030c5e1]
0xb71c: mov       r3, #0x3e [3e30a0e3]
0xb720: str       r1, [r5, #8] [081085e5]
0xb724: strh      r3, [r5, #2] [b230c5e1]
0xb728: mov       r3, #1 [0130a0e3]
0xb72c: str       r3, [r5, #4] [043085e5]
0xb730: beq       #0xb768 [0c00000a]
0xb734: mov       r7, #0x20 [2070a0e3]
0xb738: mov       r3, #0 [0030a0e3]
0xb73c: mov       r2, #0 [0020a0e3]
0xb740: sub       r0, fp, #0x5c [5c004be2]
0xb744: strd      r2, r3, [r5, #0x10] [f021c5e1]
0xb748: mov       r2, r7 [0720a0e1]
0xb74c: bl        #0xb74c [feffffeb] ; reloc=memset/type28
0xb750: ldr       r0, [pc, #0xa0] [a0009fe5]
0xb754: sub       r1, fp, #0x5c [5c104be2]
0xb758: str       r7, [fp, #-0x5c] [5c700be5]
0xb75c: bl        #0xb75c [feffffeb] ; reloc=osal_snd_sync_direct/type28
0xb760: ldrd      r2, r3, [fp, #-0x44] [d4244be1]
0xb764: strd      r2, r3, [r5, #0x10] [f021c5e1]
0xb768: ldr       r2, [pc, #0x84] [84209fe5]
0xb76c: ldr       r3, [fp, #-0x28] [28301be5]
0xb770: ldr       r0, [pc, #0x84] [84009fe5]
0xb774: str       r2, [r3, #-4] [042003e5]
0xb778: ldr       r1, [fp, #-0x28] [28101be5]
0xb77c: bl        #0xb77c [feffffeb] ; reloc=osal_snd_sync_msg/type28
0xb780: ldr       r0, [pc, #0x74] [74009fe5]
0xb784: ldr       r1, [fp, #-0x28] [28101be5]
0xb788: bl        #0xb788 [feffffeb] ; reloc=osal_free_msg/type28
0xb78c: ldr       r3, [pc, #0x50] [50309fe5]
0xb790: mov       r0, #0x3e [3e00a0e3]
0xb794: mov       r1, #0 [0010a0e3]
0xb798: mov       r2, #1 [0120a0e3]
0xb79c: str       r3, [sp] [00308de5]
0xb7a0: ldr       r3, [pc, #0x40] [40309fe5]
0xb7a4: stmib     sp, {r3, r6} [48008de9]
0xb7a8: ldr       r3, [pc, #0x50] [50309fe5]
0xb7ac: bl        #0xb3fc [12ffffeb]
0xb7b0: ldr       r3, [pc, #0x24] [24309fe5]
0xb7b4: ldr       r3, [r3] [003093e5]
0xb7b8: cmp       r3, #0 [000053e3]
0xb7bc: beq       #0xb7cc [0200000a]
0xb7c0: mov       r0, r4 [0400a0e1]
0xb7c4: bl        #0xb7c4 [feffffeb] ; reloc=__udif_kfree/type28
0xb7c8: b         #0xb7d4 [010000ea]
0xb7cc: mov       r0, r4 [0400a0e1]
0xb7d0: bl        #0xb7d0 [feffffeb] ; reloc=kfree/type28
0xb7d4: sub       sp, fp, #0x24 [24d04be2]
0xb7d8: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0xb7dc: andeq     r0, r0, r0 [00000000] ; reloc=udif_km_debug/type2
0xb7e0: andeq     r1, r0, r2, lsl sl [121a0000] ; reloc=(unnamed)/type2
0xb7e4: andeq     r1, r0, r1, lsr sl [311a0000] ; reloc=(unnamed)/type2
0xb7e8: andeq     r0, r0, ip, ror r5 [7c050000] ; reloc=(unnamed)/type2
0xb7ec: andeq     r1, r0, fp, lsl sl [1b1a0000] ; reloc=(unnamed)/type2
~~~

#### Related symbols

- backup_open at 0x0, size 20, type STT_FUNC, table .symtab.
- Backup_get_datasize at 0x1064, size 72, type STT_FUNC, table .symtab.
- Backup_get_datasize_multi at 0x10ac, size 244, type STT_FUNC, table .symtab.
- Backup_get_attribute at 0x11a0, size 88, type STT_FUNC, table .symtab.
- Backup_read at 0x11f8, size 88, type STT_FUNC, table .symtab.
- Backup_nread at 0x1250, size 92, type STT_FUNC, table .symtab.
- Backup_read_4Byte at 0x12ac, size 104, type STT_FUNC, table .symtab.
- Backup_read_setting_attr at 0x1314, size 544, type STT_FUNC, table .symtab.
- backup_close at 0x14, size 20, type STT_FUNC, table .symtab.
- Backup_nread_setting_attr at 0x1534, size 572, type STT_FUNC, table .symtab.
- Backup_read_multi at 0x1770, size 260, type STT_FUNC, table .symtab.
- Backup_nread_multi at 0x1874, size 300, type STT_FUNC, table .symtab.
- Backup_write at 0x19a0, size 24, type STT_FUNC, table .symtab.
- Backup_write_vsize at 0x19b8, size 20, type STT_FUNC, table .symtab.
- Backup_write_setting_attr at 0x19cc, size 744, type STT_FUNC, table .symtab.
- Backup_write_multi at 0x1cb4, size 252, type STT_FUNC, table .symtab.
- Backup_sync_subsystem at 0x1db0, size 508, type STT_FUNC, table .symtab.
- Backup_sync_all at 0x1fac, size 88, type STT_FUNC, table .symtab.
- Backup_reset at 0x2004, size 184, type STT_FUNC, table .symtab.
- backup_suspend at 0x204, size 352, type STT_FUNC, table .symtab.
- Backup_reset_subsystem at 0x20bc, size 80, type STT_FUNC, table .symtab.
- Backup_reset_all at 0x210c, size 180, type STT_FUNC, table .symtab.
- Backup_check at 0x21c0, size 20, type STT_FUNC, table .symtab.
- Backup_protect at 0x21d4, size 136, type STT_FUNC, table .symtab.
- Backup_preserve at 0x225c, size 440, type STT_FUNC, table .symtab.
- Backup_restore at 0x2414, size 304, type STT_FUNC, table .symtab.
- Backup_rewrite at 0x2544, size 400, type STT_FUNC, table .symtab.
- backup_async_helper at 0x27e4, size 516, type STT_FUNC, table .symtab.
- backup_ioctl at 0x28, size 20, type STT_FUNC, table .symtab.
- backup_sync_msg at 0x29e8, size 516, type STT_FUNC, table .symtab.
- backup_async_msg at 0x2bec, size 952, type STT_FUNC, table .symtab.
- Backup_read_async at 0x2fa4, size 68, type STT_FUNC, table .symtab.
- Backup_read_setting_attr_async at 0x2fe8, size 76, type STT_FUNC, table .symtab.
- Backup_read_multi_async at 0x3034, size 68, type STT_FUNC, table .symtab.
- Backup_write_async at 0x3078, size 76, type STT_FUNC, table .symtab.
- Backup_write_vsize_async at 0x30c4, size 84, type STT_FUNC, table .symtab.
- Backup_write_setting_attr_async at 0x3118, size 84, type STT_FUNC, table .symtab.
- Backup_write_multi_async at 0x316c, size 76, type STT_FUNC, table .symtab.
- Backup_nread_async at 0x31b8, size 76, type STT_FUNC, table .symtab.
- Backup_nread_setting_attr_async at 0x3204, size 84, type STT_FUNC, table .symtab.
- Backup_nread_multi_async at 0x3258, size 76, type STT_FUNC, table .symtab.
- backup_sharedcb_helper at 0x33b4, size 604, type STT_FUNC, table .symtab.
- backup_sharedcb_send_msg at 0x3610, size 340, type STT_FUNC, table .symtab.
- Backup_reg_cb at 0x3764, size 376, type STT_FUNC, table .symtab.
- Backup_unreg_cb at 0x38dc, size 284, type STT_FUNC, table .symtab.
- backup_read at 0x3c, size 20, type STT_FUNC, table .symtab.
- ListBackupData at 0x46b0, size 152, type STT_FUNC, table .symtab.
- Data_GetBackupDataInfo at 0x47f0, size 28, type STT_FUNC, table .symtab.
- backupfile_create_preserve_fileneme at 0x4cac, size 184, type STT_FUNC, table .symtab.
- backup_check_file_existence at 0x4d64, size 164, type STT_FUNC, table .symtab.
- backupfile_select_path at 0x4f3c, size 144, type STT_FUNC, table .symtab.
- backupfile_get_filename at 0x4fcc, size 84, type STT_FUNC, table .symtab.
- backup_write at 0x50, size 20, type STT_FUNC, table .symtab.
- backupfile_load_file at 0x5020, size 708, type STT_FUNC, table .symtab.
- backupfile_release_load_mem at 0x52e4, size 20, type STT_FUNC, table .symtab.
- backupfile_get_file_datasize at 0x52f8, size 172, type STT_FUNC, table .symtab.
- backupfile_init at 0x53a4, size 224, type STT_FUNC, table .symtab.
- backupfile_load at 0x5534, size 76, type STT_FUNC, table .symtab.
- backupfile_writeCmp_check at 0x5580, size 84, type STT_FUNC, table .symtab.
- backupfile_save_ID1 at 0x55d4, size 312, type STT_FUNC, table .symtab.
- backupfile_save at 0x570c, size 424, type STT_FUNC, table .symtab.
- backupfile_save_file at 0x58b4, size 1008, type STT_FUNC, table .symtab.
- backup_osal_init at 0x5fc0, size 260, type STT_FUNC, table .symtab.
- backup_osal_exit at 0x60c4, size 244, type STT_FUNC, table .symtab.
- backup_osal_call_func at 0x62c8, size 1984, type STT_FUNC, table .symtab.
- backup_lseek at 0x64, size 24, type STT_FUNC, table .symtab.
- backup_senser_init at 0x6fe4, size 204, type STT_FUNC, table .symtab.
- backup_senser_exit at 0x70b0, size 144, type STT_FUNC, table .symtab.
- backup_senser_atonx at 0x7250, size 132, type STT_FUNC, table .symtab.
- backup_senser_dump_req_packet at 0x72d4, size 428, type STT_FUNC, table .symtab.
- backup_senser_dump_res_packet at 0x7480, size 348, type STT_FUNC, table .symtab.
- backup_senser_set_error at 0x75dc, size 48, type STT_FUNC, table .symtab.
- backup_senser_set_notify_address at 0x760c, size 52, type STT_FUNC, table .symtab.
- backup_senser_set_process_end at 0x7640, size 52, type STT_FUNC, table .symtab.
- backup_senser_set_finish_delete_data at 0x7674, size 52, type STT_FUNC, table .symtab.
- backup_senser_malloc at 0x76a8, size 1108, type STT_FUNC, table .symtab.
- backup_senser_free at 0x7afc, size 924, type STT_FUNC, table .symtab.
- backup_mmap at 0x7c, size 20, type STT_FUNC, table .symtab.
- backup_senser_cmd_read at 0x7fa8, size 700, type STT_FUNC, table .symtab.
- backup_senser_cmd_write at 0x8374, size 936, type STT_FUNC, table .symtab.
- backup_probe at 0x90, size 20, type STT_FUNC, table .symtab.
- senser_cmd_backup_offset_access at 0xa320, size 1236, type STT_FUNC, table .symtab.
- backup_shutdown at 0xa4, size 40, type STT_FUNC, table .symtab.
- backup_logrec at 0xb50c, size 760, type STT_FUNC, table .symtab.
- backup_resume at 0xcc, size 40, type STT_FUNC, table .symtab.

### osal_uipc.ko

- SHA-256: b754722b81760ec8ace5f337f9df06c634ff0d86422a5b5d3333b61ea954ef2c; size: 37260 bytes.
- Requested functions not found: none.

#### osal_reg_sync_msg_queue_cb at 0x3054 (216 bytes, ARM)

Calls:
- 0x308c -> 0x308c (alloc_fblock/type28).
- 0x30a0 -> 0x30a0 (__memzero/type28).
- 0x30dc -> 0x30dc (free_fblock/type28).
- 0x310c -> 0x310c (reg_sync_msg_queue_cb/type28).

Literal references:
- 0x3094 -> 0x311c; word fffffc01; no relocation.
- 0x30a4 -> 0x3120; word 00000b24; (unnamed)/type2.
- 0x30c0 -> 0x3120; word 00000b24; (unnamed)/type2.
- 0x30e4 -> 0x3124; word fffffc00; no relocation.
- 0x30f0 -> 0x3128; word 00000000; __default_cb/type2.

~~~asm
0x3054: mov       ip, sp [0dc0a0e1]
0x3058: push      {r3, r4, r5, r6, r7, r8, fp, ip, lr, pc} [f8d92de9]
0x305c: sub       fp, ip, #4 [04b04ce2]
0x3060: cmp       r0, #0 [000050e3]
0x3064: mov       r4, r1 [0140a0e1]
0x3068: mov       r5, r2 [0250a0e1]
0x306c: mov       r8, r3 [0380a0e1]
0x3070: blt       #0x30e4 [1b0000ba]
0x3074: uxth      r7, r0 [7070ffe6]
0x3078: ands      r0, r0, #0x8000 [020910e2]
0x307c: bne       #0x30e4 [1800001a]
0x3080: cmp       r2, #0 [000052e3]
0x3084: beq       #0x30e4 [1600000a]
0x3088: mov       r1, r0 [0010a0e1]
0x308c: bl        #0x308c [feffffeb] ; reloc=alloc_fblock/type28
0x3090: subs      r6, r0, #0 [006050e2]
0x3094: ldreq     r4, [pc, #0x80] [80409f05]
0x3098: beq       #0x30e8 [1200000a]
0x309c: mov       r1, #0x20 [2010a0e3]
0x30a0: bl        #0x30a0 [feffffeb] ; reloc=__memzero/type28
0x30a4: ldr       r3, [pc, #0x74] [74309fe5]
0x30a8: ldrex     r1, [r3] [9f1f93e1]
0x30ac: add       r1, r1, #1 [011081e2]
0x30b0: strex     r2, r1, [r3] [912f83e1]
0x30b4: cmp       r2, #0 [000052e3]
0x30b8: bne       #0x30a4 [f9ffff1a]
0x30bc: b         #0x30f0 [0b0000ea]
0x30c0: ldr       r3, [pc, #0x58] [58309fe5]
0x30c4: ldrex     r1, [r3] [9f1f93e1]
0x30c8: sub       r1, r1, #1 [011041e2]
0x30cc: strex     r2, r1, [r3] [912f83e1]
0x30d0: cmp       r2, #0 [000052e3]
0x30d4: bne       #0x30c0 [f9ffff1a]
0x30d8: mov       r0, r6 [0600a0e1]
0x30dc: bl        #0x30dc [feffffeb] ; reloc=free_fblock/type28
0x30e0: b         #0x30e8 [000000ea]
0x30e4: ldr       r4, [pc, #0x38] [38409fe5]
0x30e8: mov       r0, r4 [0400a0e1]
0x30ec: ldm       sp, {r3, r4, r5, r6, r7, r8, fp, sp, pc} [f8a99de8]
0x30f0: ldr       r3, [pc, #0x30] [30309fe5]
0x30f4: mov       r0, r7 [0700a0e1]
0x30f8: str       r5, [r6, #0x14] [145086e5]
0x30fc: mov       r1, r6 [0610a0e1]
0x3100: str       r8, [r6, #0x18] [188086e5]
0x3104: str       r3, [r6, #8] [083086e5]
0x3108: str       r6, [r4] [006084e5]
0x310c: bl        #0x310c [feffffeb] ; reloc=reg_sync_msg_queue_cb/type28
0x3110: subs      r4, r0, #0 [004050e2]
0x3114: beq       #0x30e8 [f3ffff0a]
0x3118: b         #0x30c0 [e8ffffea]
~~~

#### osal_reg_msg_queue_cb at 0x2efc (232 bytes, ARM)

Calls:
- 0x2f34 -> 0x217c (no relocation).
- 0x2f44 -> 0x2318 (no relocation).
- 0x2f5c -> 0x2f5c (alloc_fblock/type28).
- 0x2f6c -> 0x2f6c (__memzero/type28).
- 0x2fb4 -> 0x2fb4 (osal_lock/type28).
- 0x2fc0 -> 0x2cac (no relocation).
- 0x2fc8 -> 0x2fc8 (osal_unlock/type28).

Literal references:
- 0x2f4c -> 0x2fd4; word fffffc01; no relocation.
- 0x2f70 -> 0x2fd8; word 00000b24; (unnamed)/type2.
- 0x2f8c -> 0x2fdc; word fffffc00; no relocation.
- 0x2f94 -> 0x2fd4; word fffffc01; no relocation.
- 0x2f9c -> 0x2fe0; word 00000000; __default_cb/type2.

~~~asm
0x2efc: mov       ip, sp [0dc0a0e1]
0x2f00: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x2f04: sub       fp, ip, #4 [04b04ce2]
0x2f08: cmp       r0, #0 [000050e3]
0x2f0c: mov       r4, r1 [0140a0e1]
0x2f10: mov       r5, r2 [0250a0e1]
0x2f14: mov       sl, r3 [03a0a0e1]
0x2f18: blt       #0x2f8c [1b0000ba]
0x2f1c: tst       r0, #0x8000 [020910e3]
0x2f20: uxth      r6, r0 [7060ffe6]
0x2f24: bne       #0x2f8c [1800001a]
0x2f28: cmp       r2, #0 [000052e3]
0x2f2c: beq       #0x2f8c [1600000a]
0x2f30: mov       r0, r6 [0600a0e1]
0x2f34: bl        #0x217c [90fcffeb]
0x2f38: subs      r7, r0, #0 [007050e2]
0x2f3c: bne       #0x2f54 [0400001a]
0x2f40: mov       r0, r6 [0600a0e1]
0x2f44: bl        #0x2318 [f3fcffeb]
0x2f48: subs      r7, r0, #0 [007050e2]
0x2f4c: ldreq     r0, [pc, #0x80] [80009f05]
0x2f50: ldmeq     sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9d08]
0x2f54: mov       r0, #0 [0000a0e3]
0x2f58: mov       r1, r0 [0010a0e1]
0x2f5c: bl        #0x2f5c [feffffeb] ; reloc=alloc_fblock/type28
0x2f60: subs      r6, r0, #0 [006050e2]
0x2f64: beq       #0x2f94 [0a00000a]
0x2f68: mov       r1, #0x20 [2010a0e3]
0x2f6c: bl        #0x2f6c [feffffeb] ; reloc=__memzero/type28
0x2f70: ldr       r3, [pc, #0x60] [60309fe5]
0x2f74: ldrex     r2, [r3] [9f2f93e1]
0x2f78: add       r2, r2, #1 [012082e2]
0x2f7c: strex     r8, r2, [r3] [928f83e1]
0x2f80: cmp       r8, #0 [000058e3]
0x2f84: bne       #0x2f70 [f9ffff1a]
0x2f88: b         #0x2f9c [030000ea]
0x2f8c: ldr       r0, [pc, #0x48] [48009fe5]
0x2f90: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x2f94: ldr       r0, [pc, #0x38] [38009fe5]
0x2f98: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x2f9c: ldr       r3, [pc, #0x3c] [3c309fe5]
0x2fa0: mov       r0, r7 [0700a0e1]
0x2fa4: str       r5, [r6, #0x14] [145086e5]
0x2fa8: str       sl, [r6, #0x18] [18a086e5]
0x2fac: str       r3, [r6, #8] [083086e5]
0x2fb0: str       r6, [r4] [006084e5]
0x2fb4: bl        #0x2fb4 [feffffeb] ; reloc=osal_lock/type28
0x2fb8: mov       r0, r7 [0700a0e1]
0x2fbc: mov       r1, r6 [0610a0e1]
0x2fc0: bl        #0x2cac [39ffffeb]
0x2fc4: mov       r0, r7 [0700a0e1]
0x2fc8: bl        #0x2fc8 [feffffeb] ; reloc=osal_unlock/type28
0x2fcc: mov       r0, r8 [0800a0e1]
0x2fd0: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
~~~

#### osal_unreg_msg_queue_cb at 0x312c (128 bytes, ARM)

Calls:
- 0x3154 -> 0x217c (no relocation).
- 0x3164 -> 0x2318 (no relocation).
- 0x3178 -> 0x3178 (osal_lock/type28).
- 0x3184 -> 0x29c8 (no relocation).
- 0x3190 -> 0x3190 (osal_unlock/type28).

Literal references:
- 0x316c -> 0x31a4; word fffffc01; no relocation.
- 0x3198 -> 0x31a8; word fffffc00; no relocation.

~~~asm
0x312c: mov       ip, sp [0dc0a0e1]
0x3130: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x3134: sub       fp, ip, #4 [04b04ce2]
0x3138: cmp       r0, #0 [000050e3]
0x313c: mov       r6, r1 [0160a0e1]
0x3140: blt       #0x3198 [140000ba]
0x3144: tst       r0, #0x8000 [020910e3]
0x3148: uxth      r5, r0 [7050ffe6]
0x314c: bne       #0x3198 [1100001a]
0x3150: mov       r0, r5 [0500a0e1]
0x3154: bl        #0x217c [08fcffeb]
0x3158: subs      r4, r0, #0 [004050e2]
0x315c: bne       #0x3174 [0400001a]
0x3160: mov       r0, r5 [0500a0e1]
0x3164: bl        #0x2318 [6bfcffeb]
0x3168: subs      r4, r0, #0 [004050e2]
0x316c: ldreq     r5, [pc, #0x30] [30509f05]
0x3170: beq       #0x319c [0900000a]
0x3174: mov       r0, r4 [0400a0e1]
0x3178: bl        #0x3178 [feffffeb] ; reloc=osal_lock/type28
0x317c: mov       r0, r4 [0400a0e1]
0x3180: mov       r1, r6 [0610a0e1]
0x3184: bl        #0x29c8 [0ffeffeb]
0x3188: mov       r5, r0 [0050a0e1]
0x318c: mov       r0, r4 [0400a0e1]
0x3190: bl        #0x3190 [feffffeb] ; reloc=osal_unlock/type28
0x3194: b         #0x319c [000000ea]
0x3198: ldr       r5, [pc, #8] [08509fe5]
0x319c: mov       r0, r5 [0500a0e1]
0x31a0: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
~~~

#### reg_sync_msg_queue_cb at 0x2fe4 (112 bytes, ARM)

Calls:
- 0x2ff8 -> 0x217c (no relocation).
- 0x3008 -> 0x2318 (no relocation).
- 0x301c -> 0x301c (osal_lock/type28).
- 0x3040 -> 0x3040 (osal_unlock/type28).

Literal references:
- 0x3010 -> 0x304c; word fffffc01; no relocation.
- 0x3030 -> 0x3050; word fffffc00; no relocation.

~~~asm
0x2fe4: mov       ip, sp [0dc0a0e1]
0x2fe8: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x2fec: sub       fp, ip, #4 [04b04ce2]
0x2ff0: mov       r4, r0 [0040a0e1]
0x2ff4: mov       r6, r1 [0160a0e1]
0x2ff8: bl        #0x217c [5ffcffeb]
0x2ffc: subs      r5, r0, #0 [005050e2]
0x3000: bne       #0x3018 [0400001a]
0x3004: mov       r0, r4 [0400a0e1]
0x3008: bl        #0x2318 [c2fcffeb]
0x300c: subs      r5, r0, #0 [005050e2]
0x3010: ldreq     r4, [pc, #0x34] [34409f05]
0x3014: beq       #0x3044 [0a00000a]
0x3018: mov       r0, r5 [0500a0e1]
0x301c: bl        #0x301c [feffffeb] ; reloc=osal_lock/type28
0x3020: ldr       r4, [r5, #0x18] [184095e5]
0x3024: mov       r0, r5 [0500a0e1]
0x3028: cmp       r4, #0 [000054e3]
0x302c: ldrbeq    r3, [r6, #0xd] [0d30d605]
0x3030: ldrne     r4, [pc, #0x18] [18409f15]
0x3034: orreq     r3, r3, #1 [01308303]
0x3038: strbeq    r3, [r6, #0xd] [0d30c605]
0x303c: streq     r6, [r5, #0x18] [18608505]
0x3040: bl        #0x3040 [feffffeb] ; reloc=osal_unlock/type28
0x3044: mov       r0, r4 [0400a0e1]
0x3048: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
~~~

#### __osal_snd_sync_msg at 0x3a18 (424 bytes, ARM)

Calls:
- 0x3a4c -> 0x217c (no relocation).
- 0x3a5c -> 0x2318 (no relocation).
- 0x3ab0 -> 0x39a0 (no relocation).
- 0x3ab8 -> 0x3ab8 (osal_lock/type28).
- 0x3b88 -> 0x26b8 (no relocation).
- 0x3ba0 -> 0x3ba0 (osal_unlock/type28).

Literal references:
- 0x3a64 -> 0x3bb4; word fffffc04; no relocation.
- 0x3a6c -> 0x3bb8; word 00000000; uipc_opt/type2.
- 0x3ac4 -> 0x3bb4; word fffffc04; no relocation.
- 0x3ba8 -> 0x3bbc; word fffffc00; no relocation.

~~~asm
0x3a18: mov       ip, sp [0dc0a0e1]
0x3a1c: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x3a20: sub       fp, ip, #4 [04b04ce2]
0x3a24: tst       r0, #0x8000 [020910e3]
0x3a28: mov       r6, r0 [0060a0e1]
0x3a2c: mov       r4, r1 [0140a0e1]
0x3a30: mov       r7, r2 [0270a0e1]
0x3a34: mov       sl, r3 [03a0a0e1]
0x3a38: uxth      r8, r0 [7080ffe6]
0x3a3c: bne       #0x3ba8 [5900001a]
0x3a40: cmp       r1, #0 [000051e3]
0x3a44: beq       #0x3ba8 [5700000a]
0x3a48: mov       r0, r8 [0800a0e1]
0x3a4c: bl        #0x217c [caf9ffeb]
0x3a50: subs      r5, r0, #0 [005050e2]
0x3a54: bne       #0x3a6c [0400001a]
0x3a58: mov       r0, r8 [0800a0e1]
0x3a5c: bl        #0x2318 [2dfaffeb]
0x3a60: subs      r5, r0, #0 [005050e2]
0x3a64: ldreq     r4, [pc, #0x148] [48419f05]
0x3a68: beq       #0x3bac [4f00000a]
0x3a6c: ldr       r3, [pc, #0x144] [44319fe5]
0x3a70: sub       r8, r4, #0xc [0c8044e2]
0x3a74: ldr       r3, [r3] [003093e5]
0x3a78: ldrb      r3, [r3, #0x16] [1630d3e5]
0x3a7c: cmp       r3, #0 [000053e3]
0x3a80: beq       #0x3ab4 [0b00000a]
0x3a84: ldrb      r3, [r5, #4] [0430d5e5]
0x3a88: tst       r3, #4 [040013e3]
0x3a8c: bne       #0x3ab4 [0800001a]
0x3a90: ubfx      r3, r6, #0x10, #0xf [5638eee7]
0x3a94: cmp       r3, #0x91 [910053e3]
0x3a98: cmpne     r3, #0x8f [8f005313]
0x3a9c: beq       #0x3ab4 [0400000a]
0x3aa0: mov       r0, r6 [0600a0e1]
0x3aa4: mov       r1, r8 [0810a0e1]
0x3aa8: mov       r2, #1 [0120a0e3]
0x3aac: ldrsh     r3, [r5, #6] [f630d5e1]
0x3ab0: bl        #0x39a0 [baffffeb]
0x3ab4: mov       r0, r5 [0500a0e1]
0x3ab8: bl        #0x3ab8 [feffffeb] ; reloc=osal_lock/type28
0x3abc: ldr       r6, [r5, #0x18] [186095e5]
0x3ac0: cmp       r6, #0 [000056e3]
0x3ac4: ldreq     r4, [pc, #0xe8] [e8409f05]
0x3ac8: beq       #0x3b9c [3300000a]
0x3acc: ldrb      r3, [r6, #0xd] [0d30d6e5]
0x3ad0: ubfx      r3, r3, #3, #1 [d331e0e7]
0x3ad4: cmp       r7, #0 [000057e3]
0x3ad8: moveq     r3, #0 [0030a003]
0x3adc: andne     r3, r3, #1 [01300312]
0x3ae0: cmp       r3, #0 [000053e3]
0x3ae4: beq       #0x3b14 [0a00000a]
0x3ae8: mov       r0, r6 [0600a0e1]
0x3aec: mov       r1, sl [0a10a0e1]
0x3af0: blx       r7 [37ff2fe1]
0x3af4: cmp       r0, #0 [000050e3]
0x3af8: beq       #0x3b14 [0500000a]
0x3afc: ldrb      r3, [r6, #0xc] [0c30d6e5]
0x3b00: add       r3, r3, #1 [013083e2]
0x3b04: strb      r3, [r6, #0xc] [0c30c6e5]
0x3b08: ldrb      r3, [r4, #-7] [073054e5]
0x3b0c: orr       r3, r3, #0x80 [803083e3]
0x3b10: b         #0x3b94 [1f0000ea]
0x3b14: ldrb      r3, [r4, #-7] [073054e5]
0x3b18: orr       r3, r3, #0x80 [803083e3]
0x3b1c: strb      r3, [r4, #-7] [073044e5]
0x3b20: ldrb      r7, [r6, #0xd] [0d70d6e5]
0x3b24: ands      r7, r7, #4 [047017e2]
0x3b28: bne       #0x3b50 [0800001a]
0x3b2c: ldrb      r3, [r6, #0xc] [0c30d6e5]
0x3b30: mov       r2, sp [0d20a0e1]
0x3b34: add       r3, r3, #1 [013083e2]
0x3b38: strb      r3, [r6, #0xc] [0c30c6e5]
0x3b3c: bic       r3, r2, #0x1fc0 [7f3dc2e3]
0x3b40: bic       r3, r3, #0x3f [3f30c3e3]
0x3b44: ldr       r3, [r3, #0xc] [0c3093e5]
0x3b48: ldr       r3, [r3, #0x104] [043193e5]
0x3b4c: str       r3, [r6, #0x10] [103086e5]
0x3b50: ldr       r3, [r6, #8] [083096e5]
0x3b54: mov       r0, r8 [0800a0e1]
0x3b58: mov       r1, r6 [0610a0e1]
0x3b5c: mov       r2, r5 [0520a0e1]
0x3b60: blx       r3 [33ff2fe1]
0x3b64: orrs      r7, r0, r7 [077090e1]
0x3b68: bne       #0x3b8c [0700001a]
0x3b6c: ldrb      r3, [r6, #0xc] [0c30d6e5]
0x3b70: sub       r3, r3, #1 [013043e2]
0x3b74: strb      r3, [r6, #0xc] [0c30c6e5]
0x3b78: ldrb      r3, [r6, #0xd] [0d30d6e5]
0x3b7c: tst       r3, #2 [020013e3]
0x3b80: beq       #0x3b8c [0100000a]
0x3b84: mov       r0, r6 [0600a0e1]
0x3b88: bl        #0x26b8 [cafaffeb]
0x3b8c: ldrb      r3, [r4, #-7] [073054e5]
0x3b90: bfc       r3, #7, #1 [9f33c7e7]
0x3b94: strb      r3, [r4, #-7] [073044e5]
0x3b98: mov       r4, #0 [0040a0e3]
0x3b9c: mov       r0, r5 [0500a0e1]
0x3ba0: bl        #0x3ba0 [feffffeb] ; reloc=osal_unlock/type28
0x3ba4: b         #0x3bac [000000ea]
0x3ba8: ldr       r4, [pc, #0xc] [0c409fe5]
0x3bac: mov       r0, r4 [0400a0e1]
0x3bb0: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
~~~

#### Related symbols

- __k_is_user_sync_cb at 0x10c, size 48, type STT_FUNC, table .symtab.
- __k_is_user_cb at 0x13c, size 60, type STT_FUNC, table .symtab.
- __k_4u_wait_cb at 0x16b0, size 604, type STT_FUNC, table .symtab.
- __k_user_msg_cb at 0x1d60, size 360, type STT_FUNC, table .symtab.
- __default_cb at 0x2284, size 64, type STT_FUNC, table .symtab.
- __rcv_msg_cb at 0x2860, size 40, type STT_FUNC, table .symtab.
- alloc_cb at 0x2e78, size 76, type STT_FUNC, table .symtab.
- free_cb at 0x2ec4, size 56, type STT_FUNC, table .symtab.
- osal_reg_msg_queue_cb at 0x2efc, size 232, type STT_FUNC, table .symtab.
- reg_sync_msg_queue_cb at 0x2fe4, size 112, type STT_FUNC, table .symtab.
- osal_reg_sync_msg_queue_cb at 0x3054, size 216, type STT_FUNC, table .symtab.
- osal_unreg_msg_queue_cb at 0x312c, size 128, type STT_FUNC, table .symtab.
- __osal_finish_sync_cb at 0x31ac, size 152, type STT_FUNC, table .symtab.
- reg_msg_queue_cb at 0x4158, size 96, type STT_FUNC, table .symtab.
- unreg_msg_queue_cb at 0x41b8, size 100, type STT_FUNC, table .symtab.
- finish_callback at 0x421c, size 376, type STT_FUNC, table .symtab.
- __k_4u_unreg_msg_queue_cb at 0x590, size 20, type STT_FUNC, table .symtab.
- __k_4u_reg_msg_queue_cb at 0x780, size 324, type STT_FUNC, table .symtab.

### Interpretation limits

- Callback pointer relocations identify callback function symbols in the module.
- Static call paths do not demonstrate that a message was actually delivered at runtime.
- No autofocus algorithm or performance effect is inferred.

## A7 II

### backup.ko

- SHA-256: 6b55b55bf9de5e47c9cc2fc0ba9bfa340c9f7775817c1c2837ea6dbd71136a7c; size: 73156 bytes.
- Requested functions not found: none.

#### func_cb_sync at 0x4e18 (20 bytes, ARM)

Calls:
- 0x4e24 -> 0x4e24 (backup_osal_call_func/type28).

Literal references:
- None decoded.

~~~asm
0x4e18: mov       ip, sp [0dc0a0e1]
0x4e1c: push      {fp, ip, lr, pc} [00d82de9]
0x4e20: sub       fp, ip, #4 [04b04ce2]
0x4e24: bl        #0x4e24 [feffffeb] ; reloc=backup_osal_call_func/type28
0x4e28: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### func_cb_async at 0x4e2c (328 bytes, ARM)

Calls:
- 0x4e44 -> 0x4e44 (backup_osal_call_func/type28).
- 0x4e94 -> 0x4e94 (osal_valloc_msg_wait/type28).
- 0x4eb8 -> 0x4eb8 (backup_logrec/type28).
- 0x4ecc -> 0x4ecc (memcpy/type28).
- 0x4ef0 -> 0x4ef0 (osal_snd_msg/type28).
- 0x4f10 -> 0x4f10 (backup_logrec/type28).
- 0x4f34 -> 0x4f34 (osal_free_msg/type28).
- 0x4f40 -> 0x4f40 (osal_free_msg/type28).
- 0x4f64 -> 0x4f64 (backup_logrec/type28).

Literal references:
- 0x4e64 -> 0x4f70; word 00000563; (unnamed)/type2.
- 0x4ea0 -> 0x4f70; word 00000563; (unnamed)/type2.
- 0x4f00 -> 0x4f70; word 00000563; (unnamed)/type2.
- 0x4f5c -> 0x4f70; word 00000563; (unnamed)/type2.

~~~asm
0x4e2c: mov       ip, sp [0dc0a0e1]
0x4e30: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x4e34: sub       fp, ip, #4 [04b04ce2]
0x4e38: sub       sp, sp, #0x10 [10d04de2]
0x4e3c: mov       r4, r0 [0040a0e1]
0x4e40: mov       r5, r1 [0150a0e1]
0x4e44: bl        #0x4e44 [feffffeb] ; reloc=backup_osal_call_func/type28
0x4e48: subs      r6, r0, #0 [006050e2]
0x4e4c: beq       #0x4e6c [0600000a]
0x4e50: mov       r2, #0 [0020a0e3]
0x4e54: mov       r0, #0x81 [8100a0e3]
0x4e58: str       r2, [sp] [00208de5]
0x4e5c: mov       r3, r5 [0530a0e1]
0x4e60: str       r2, [sp, #4] [04208de5]
0x4e64: ldr       r1, [pc, #0x104] [04119fe5]
0x4e68: b         #0x4eb8 [120000ea]
0x4e6c: ldrb      r2, [r4, #0x11] [1120d4e5]
0x4e70: sub       r1, fp, #0x20 [20104be2]
0x4e74: ldrb      r3, [r4, #0x10] [1030d4e5]
0x4e78: ldrb      r0, [r4, #0x13] [1300d4e5]
0x4e7c: orr       r3, r3, r2, lsl #8 [023483e1]
0x4e80: ldrb      r2, [r4, #0x12] [1220d4e5]
0x4e84: orr       r3, r3, r2, lsl #16 [023883e1]
0x4e88: mov       r2, #0x40 [4020a0e3]
0x4e8c: orr       r0, r3, r0, lsl #24 [000c83e1]
0x4e90: mov       r3, #1 [0130a0e3]
0x4e94: bl        #0x4e94 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x4e98: subs      r7, r0, #0 [007050e2]
0x4e9c: beq       #0x4ec0 [0700000a]
0x4ea0: ldr       r1, [pc, #0xc8] [c8109fe5]
0x4ea4: mov       r0, #0x81 [8100a0e3]
0x4ea8: mov       r2, #1 [0120a0e3]
0x4eac: mov       r3, r7 [0730a0e1]
0x4eb0: str       r6, [sp] [00608de5]
0x4eb4: str       r6, [sp, #4] [04608de5]
0x4eb8: bl        #0x4eb8 [feffffeb] ; reloc=backup_logrec/type28
0x4ebc: b         #0x4f38 [1d0000ea]
0x4ec0: mov       r1, r4 [0410a0e1]
0x4ec4: mov       r2, #0x40 [4020a0e3]
0x4ec8: ldr       r0, [fp, #-0x20] [20001be5]
0x4ecc: bl        #0x4ecc [feffffeb] ; reloc=memcpy/type28
0x4ed0: ldrb      r2, [r4, #0x11] [1120d4e5]
0x4ed4: ldrb      r3, [r4, #0x10] [1030d4e5]
0x4ed8: ldrb      r0, [r4, #0x13] [1300d4e5]
0x4edc: orr       r3, r3, r2, lsl #8 [023483e1]
0x4ee0: ldrb      r2, [r4, #0x12] [1220d4e5]
0x4ee4: ldr       r1, [fp, #-0x20] [20101be5]
0x4ee8: orr       r3, r3, r2, lsl #16 [023883e1]
0x4eec: orr       r0, r3, r0, lsl #24 [000c83e1]
0x4ef0: bl        #0x4ef0 [feffffeb] ; reloc=osal_snd_msg/type28
0x4ef4: subs      r3, r0, #0 [003050e2]
0x4ef8: beq       #0x4f38 [0e00000a]
0x4efc: mov       r0, #0x81 [8100a0e3]
0x4f00: ldr       r1, [pc, #0x68] [68109fe5]
0x4f04: mov       r2, #2 [0220a0e3]
0x4f08: str       r7, [sp] [00708de5]
0x4f0c: str       r7, [sp, #4] [04708de5]
0x4f10: bl        #0x4f10 [feffffeb] ; reloc=backup_logrec/type28
0x4f14: ldrb      r2, [r4, #0x11] [1120d4e5]
0x4f18: ldrb      r3, [r4, #0x10] [1030d4e5]
0x4f1c: ldrb      r0, [r4, #0x13] [1300d4e5]
0x4f20: orr       r3, r3, r2, lsl #8 [023483e1]
0x4f24: ldrb      r2, [r4, #0x12] [1220d4e5]
0x4f28: ldr       r1, [fp, #-0x20] [20101be5]
0x4f2c: orr       r3, r3, r2, lsl #16 [023883e1]
0x4f30: orr       r0, r3, r0, lsl #24 [000c83e1]
0x4f34: bl        #0x4f34 [feffffeb] ; reloc=osal_free_msg/type28
0x4f38: mov       r0, r5 [0500a0e1]
0x4f3c: mov       r1, r4 [0410a0e1]
0x4f40: bl        #0x4f40 [feffffeb] ; reloc=osal_free_msg/type28
0x4f44: subs      r3, r0, #0 [003050e2]
0x4f48: beq       #0x4f68 [0600000a]
0x4f4c: mov       r2, #0 [0020a0e3]
0x4f50: mov       r0, #0x81 [8100a0e3]
0x4f54: str       r2, [sp, #4] [04208de5]
0x4f58: add       r2, r2, #3 [032082e2]
0x4f5c: ldr       r1, [pc, #0xc] [0c109fe5]
0x4f60: str       r5, [sp] [00508de5]
0x4f64: bl        #0x4f64 [feffffeb] ; reloc=backup_logrec/type28
0x4f68: sub       sp, fp, #0x1c [1cd04be2]
0x4f6c: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x4f70: andeq     r0, r0, r3, ror #10 [63050000] ; reloc=(unnamed)/type2
~~~

#### backup_async_msg at 0x23e4 (656 bytes, ARM)

Calls:
- 0x241c -> 0x241c (osal_dynamic_id/type28).
- 0x2450 -> 0x2450 (osal_valloc_msg_wait/type28).
- 0x254c -> 0x254c (osal_reg_msg_queue_cb/type28).
- 0x2580 -> 0x2580 (osal_snd_msg/type28).
- 0x25a8 -> 0x25a8 (backup_logrec/type28).
- 0x25cc -> 0x25cc (osal_unreg_msg_queue_cb/type28).
- 0x25ec -> 0x25ec (backup_logrec/type28).
- 0x25f8 -> 0x25f8 (osal_free_msg/type28).
- 0x261c -> 0x261c (backup_logrec/type28).
- 0x262c -> 0x262c (osal_dynamic_id/type28).
- 0x2654 -> 0x2654 (backup_logrec/type28).

Literal references:
- 0x2438 -> 0x266c; word 00000323; (unnamed)/type2.
- 0x246c -> 0x266c; word 00000323; (unnamed)/type2.
- 0x2544 -> 0x2670; word 00000000; backup_async_helper/type2.
- 0x2570 -> 0x266c; word 00000323; (unnamed)/type2.
- 0x2594 -> 0x266c; word 00000323; (unnamed)/type2.
- 0x25d8 -> 0x266c; word 00000323; (unnamed)/type2.
- 0x2608 -> 0x266c; word 00000323; (unnamed)/type2.
- 0x2638 -> 0x266c; word 00000323; (unnamed)/type2.

~~~asm
0x23e4: mov       ip, sp [0dc0a0e1]
0x23e8: str       r3, [sp, #-4]! [04302de5]
0x23ec: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x23f0: sub       fp, ip, #8 [08b04ce2]
0x23f4: sub       sp, sp, #0x1c [1cd04de2]
0x23f8: mov       sl, r0 [00a0a0e1]
0x23fc: mov       r6, r1 [0160a0e1]
0x2400: mov       r7, r2 [0270a0e1]
0x2404: mov       r0, #0x2a [2a00a0e3]
0x2408: mov       r1, #0x3e [3e10a0e3]
0x240c: sub       r2, fp, #0x30 [30204be2]
0x2410: add       r3, fp, #8 [08308be2]
0x2414: ldr       r8, [fp, #4] [04809be5]
0x2418: str       r3, [fp, #-0x2c] [2c300be5]
0x241c: bl        #0x241c [feffffeb] ; reloc=osal_dynamic_id/type28
0x2420: subs      r5, r0, #0 [005050e2]
0x2424: beq       #0x2440 [0500000a]
0x2428: mov       r2, #0 [0020a0e3]
0x242c: mov       r0, #0x81 [8100a0e3]
0x2430: str       r2, [sp] [00208de5]
0x2434: str       r2, [sp, #4] [04208de5]
0x2438: ldr       r1, [pc, #0x22c] [2c129fe5]
0x243c: b         #0x2650 [830000ea]
0x2440: mov       r3, #1 [0130a0e3]
0x2444: mov       r0, r6 [0600a0e1]
0x2448: sub       r1, fp, #0x34 [34104be2]
0x244c: mov       r2, #0x40 [4020a0e3]
0x2450: bl        #0x2450 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x2454: subs      r3, r0, #0 [003050e2]
0x2458: beq       #0x2474 [0500000a]
0x245c: str       r5, [sp] [00508de5]
0x2460: mov       r0, #0x81 [8100a0e3]
0x2464: str       r5, [sp, #4] [04508de5]
0x2468: mov       r2, #1 [0120a0e3]
0x246c: ldr       r1, [pc, #0x1f8] [f8119fe5]
0x2470: b         #0x261c [690000ea]
0x2474: ldr       r4, [fp, #-0x34] [34401be5]
0x2478: ubfx      r2, r7, #8, #8 [5724e7e7]
0x247c: strb      r7, [r4] [0070c4e5]
0x2480: strb      r2, [r4, #1] [0120c4e5]
0x2484: ubfx      r2, r7, #0x10, #8 [5728e7e7]
0x2488: strb      r3, [r4, #4] [0430c4e5]
0x248c: lsr       r7, r7, #0x18 [277ca0e1]
0x2490: strb      r2, [r4, #2] [0220c4e5]
0x2494: ubfx      r2, r8, #8, #8 [5824e7e7]
0x2498: strb      r7, [r4, #3] [0370c4e5]
0x249c: strb      r2, [r4, #9] [0920c4e5]
0x24a0: ubfx      r2, r8, #0x10, #8 [5828e7e7]
0x24a4: strb      r3, [r4, #5] [0530c4e5]
0x24a8: strb      r2, [r4, #0xa] [0a20c4e5]
0x24ac: lsr       r2, r8, #0x18 [282ca0e1]
0x24b0: strb      r3, [r4, #6] [0630c4e5]
0x24b4: strb      r2, [r4, #0xb] [0b20c4e5]
0x24b8: ubfx      r2, r6, #8, #8 [5624e7e7]
0x24bc: strb      r3, [r4, #7] [0730c4e5]
0x24c0: strb      r2, [r4, #0xd] [0d20c4e5]
0x24c4: ubfx      r2, r6, #0x10, #8 [5628e7e7]
0x24c8: strb      r8, [r4, #8] [0880c4e5]
0x24cc: strb      r2, [r4, #0xe] [0e20c4e5]
0x24d0: lsr       r2, r6, #0x18 [262ca0e1]
0x24d4: strb      r6, [r4, #0xc] [0c60c4e5]
0x24d8: strb      r2, [r4, #0xf] [0f20c4e5]
0x24dc: ldr       r0, [fp, #-0x30] [30001be5]
0x24e0: ubfx      r2, r0, #8, #8 [5024e7e7]
0x24e4: strb      r2, [r4, #0x11] [1120c4e5]
0x24e8: strb      r0, [r4, #0x10] [1000c4e5]
0x24ec: ubfx      r2, r0, #0x10, #8 [5028e7e7]
0x24f0: strb      r2, [r4, #0x12] [1220c4e5]
0x24f4: lsr       r2, r0, #0x18 [202ca0e1]
0x24f8: strb      r2, [r4, #0x13] [1320c4e5]
0x24fc: b         #0x2538 [0d0000ea]
0x2500: ldr       r2, [fp, #-0x2c] [2c201be5]
0x2504: add       r1, r2, #4 [041082e2]
0x2508: str       r1, [fp, #-0x2c] [2c100be5]
0x250c: ldrb      ip, [r2] [00c0d2e5]
0x2510: add       r1, r3, #6 [061083e2]
0x2514: add       r3, r3, #1 [013083e2]
0x2518: strb      ip, [r4, r1, lsl #2] [01c1c4e7]
0x251c: add       r1, r4, r1, lsl #2 [011184e0]
0x2520: ldrb      ip, [r2, #1] [01c0d2e5]
0x2524: strb      ip, [r1, #1] [01c0c1e5]
0x2528: ldrb      ip, [r2, #2] [02c0d2e5]
0x252c: strb      ip, [r1, #2] [02c0c1e5]
0x2530: ldrb      r2, [r2, #3] [0320d2e5]
0x2534: strb      r2, [r1, #3] [0320c1e5]
0x2538: cmp       r3, r8 [080053e1]
0x253c: blt       #0x2500 [efffffba]
0x2540: add       r1, r4, #0x14 [141084e2]
0x2544: ldr       r2, [pc, #0x124] [24219fe5]
0x2548: mov       r3, #0 [0030a0e3]
0x254c: bl        #0x254c [feffffeb] ; reloc=osal_reg_msg_queue_cb/type28
0x2550: subs      r7, r0, #0 [007050e2]
0x2554: beq       #0x2578 [0700000a]
0x2558: mov       r3, #0 [0030a0e3]
0x255c: mov       r0, #0x81 [8100a0e3]
0x2560: str       r3, [sp] [00308de5]
0x2564: mov       r2, #2 [0220a0e3]
0x2568: str       r3, [sp, #4] [04308de5]
0x256c: mov       r3, r7 [0730a0e1]
0x2570: ldr       r1, [pc, #0xf4] [f4109fe5]
0x2574: b         #0x25ec [1c0000ea]
0x2578: mov       r0, r6 [0600a0e1]
0x257c: ldr       r1, [fp, #-0x34] [34101be5]
0x2580: bl        #0x2580 [feffffeb] ; reloc=osal_snd_msg/type28
0x2584: subs      r5, r0, #0 [005050e2]
0x2588: streq     r5, [sl] [00508a05]
0x258c: beq       #0x2660 [3300000a]
0x2590: mov       r0, #0x81 [8100a0e3]
0x2594: ldr       r1, [pc, #0xd0] [d0109fe5]
0x2598: mov       r2, #3 [0320a0e3]
0x259c: mov       r3, r5 [0530a0e1]
0x25a0: str       r7, [sp] [00708de5]
0x25a4: str       r7, [sp, #4] [04708de5]
0x25a8: bl        #0x25a8 [feffffeb] ; reloc=backup_logrec/type28
0x25ac: ldrb      r2, [r4, #0x15] [1520d4e5]
0x25b0: ldrb      r3, [r4, #0x14] [1430d4e5]
0x25b4: ldrb      r1, [r4, #0x17] [1710d4e5]
0x25b8: orr       r3, r3, r2, lsl #8 [023483e1]
0x25bc: ldrb      r2, [r4, #0x16] [1620d4e5]
0x25c0: ldr       r0, [fp, #-0x30] [30001be5]
0x25c4: orr       r3, r3, r2, lsl #16 [023883e1]
0x25c8: orr       r1, r3, r1, lsl #24 [011c83e1]
0x25cc: bl        #0x25cc [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x25d0: subs      r3, r0, #0 [003050e2]
0x25d4: beq       #0x25f0 [0500000a]
0x25d8: ldr       r1, [pc, #0x8c] [8c109fe5]
0x25dc: mov       r0, #0x81 [8100a0e3]
0x25e0: mov       r2, #4 [0420a0e3]
0x25e4: str       r7, [sp] [00708de5]
0x25e8: str       r7, [sp, #4] [04708de5]
0x25ec: bl        #0x25ec [feffffeb] ; reloc=backup_logrec/type28
0x25f0: mov       r0, r6 [0600a0e1]
0x25f4: ldr       r1, [fp, #-0x34] [34101be5]
0x25f8: bl        #0x25f8 [feffffeb] ; reloc=osal_free_msg/type28
0x25fc: subs      r3, r0, #0 [003050e2]
0x2600: beq       #0x2620 [0600000a]
0x2604: mov       r2, #0 [0020a0e3]
0x2608: ldr       r1, [pc, #0x5c] [5c109fe5]
0x260c: str       r2, [sp] [00208de5]
0x2610: mov       r0, #0x81 [8100a0e3]
0x2614: str       r2, [sp, #4] [04208de5]
0x2618: add       r2, r2, #5 [052082e2]
0x261c: bl        #0x261c [feffffeb] ; reloc=backup_logrec/type28
0x2620: mov       r0, #0x4a [4a00a0e3]
0x2624: mov       r1, #0 [0010a0e3]
0x2628: ldr       r2, [fp, #-0x30] [30201be5]
0x262c: bl        #0x262c [feffffeb] ; reloc=osal_dynamic_id/type28
0x2630: subs      r5, r0, #0 [005050e2]
0x2634: beq       #0x2658 [0700000a]
0x2638: ldr       r1, [pc, #0x2c] [2c109fe5]
0x263c: mov       r0, #0x81 [8100a0e3]
0x2640: mov       r2, #6 [0620a0e3]
0x2644: mov       r3, #0 [0030a0e3]
0x2648: str       r3, [sp] [00308de5]
0x264c: str       r3, [sp, #4] [04308de5]
0x2650: mov       r3, r5 [0530a0e1]
0x2654: bl        #0x2654 [feffffeb] ; reloc=backup_logrec/type28
0x2658: mvn       r3, #1 [0130e0e3]
0x265c: str       r3, [sl] [00308ae5]
0x2660: mov       r0, r5 [0500a0e1]
0x2664: sub       sp, fp, #0x24 [24d04be2]
0x2668: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x266c: andeq     r0, r0, r3, lsr #6 [23030000] ; reloc=(unnamed)/type2
0x2670: andeq     r0, r0, r0 [00000000] ; reloc=backup_async_helper/type2
~~~

#### backup_sharedcb_send_msg at 0x2b48 (232 bytes, ARM)

Calls:
- 0x2b84 -> 0x2b84 (osal_valloc_msg_wait/type28).
- 0x2bfc -> 0x2bfc (memcpy/type28).
- 0x2c08 -> 0x2c08 (osal_snd_msg/type28).
- 0x2c1c -> 0x2c1c (osal_free_msg/type28).

Literal references:
- 0x2b70 -> 0x2c2c; word 003e414e; no relocation.
- 0x2c00 -> 0x2c2c; word 003e414e; no relocation.
- 0x2c14 -> 0x2c2c; word 003e414e; no relocation.

~~~asm
0x2b48: mov       ip, sp [0dc0a0e1]
0x2b4c: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x2b50: sub       fp, ip, #4 [04b04ce2]
0x2b54: sub       sp, sp, #8 [08d04de2]
0x2b58: mov       r7, r2 [0270a0e1]
0x2b5c: add       r2, r1, #0xd [0d2081e2]
0x2b60: cmp       r2, #0x800 [020b52e3]
0x2b64: mov       r6, r0 [0060a0e1]
0x2b68: movge     r2, #0xd [0d20a0a3]
0x2b6c: mov       r4, r1 [0140a0e1]
0x2b70: ldr       r0, [pc, #0xb4] [b4009fe5]
0x2b74: sub       r1, fp, #0x20 [20104be2]
0x2b78: mov       r3, #1 [0130a0e3]
0x2b7c: movlt     r5, #1 [0150a0b3]
0x2b80: movge     r5, #0 [0050a0a3]
0x2b84: bl        #0x2b84 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x2b88: cmp       r0, #0 [000050e3]
0x2b8c: mvnne     r0, #0x7e [7e00e013]
0x2b90: bne       #0x2c24 [2300001a]
0x2b94: ldr       r0, [fp, #-0x20] [20001be5]
0x2b98: cmp       r5, #0 [000055e3]
0x2b9c: ubfx      r3, r6, #8, #8 [5634e7e7]
0x2ba0: strb      r6, [r0] [0060c0e5]
0x2ba4: strb      r3, [r0, #1] [0130c0e5]
0x2ba8: ubfx      r3, r6, #0x10, #8 [5638e7e7]
0x2bac: strb      r4, [r0, #4] [0440c0e5]
0x2bb0: lsr       r6, r6, #0x18 [266ca0e1]
0x2bb4: strb      r3, [r0, #2] [0230c0e5]
0x2bb8: ubfx      r3, r4, #8, #8 [5434e7e7]
0x2bbc: strb      r6, [r0, #3] [0360c0e5]
0x2bc0: strb      r3, [r0, #5] [0530c0e5]
0x2bc4: ubfx      r3, r4, #0x10, #8 [5438e7e7]
0x2bc8: strb      r5, [r0, #8] [0850c0e5]
0x2bcc: strb      r3, [r0, #6] [0630c0e5]
0x2bd0: lsr       r3, r4, #0x18 [243ca0e1]
0x2bd4: strb      r3, [r0, #7] [0730c0e5]
0x2bd8: mov       r3, #0 [0030a0e3]
0x2bdc: strb      r3, [r0, #9] [0930c0e5]
0x2be0: strb      r3, [r0, #0xa] [0a30c0e5]
0x2be4: lsr       r3, r5, #0x18 [253ca0e1]
0x2be8: strb      r3, [r0, #0xb] [0b30c0e5]
0x2bec: beq       #0x2c00 [0300000a]
0x2bf0: add       r0, r0, #0xc [0c0080e2]
0x2bf4: mov       r1, r7 [0710a0e1]
0x2bf8: mov       r2, r4 [0420a0e1]
0x2bfc: bl        #0x2bfc [feffffeb] ; reloc=memcpy/type28
0x2c00: ldr       r0, [pc, #0x24] [24009fe5]
0x2c04: ldr       r1, [fp, #-0x20] [20101be5]
0x2c08: bl        #0x2c08 [feffffeb] ; reloc=osal_snd_msg/type28
0x2c0c: cmp       r0, #0 [000050e3]
0x2c10: beq       #0x2c24 [0300000a]
0x2c14: ldr       r0, [pc, #0x10] [10009fe5]
0x2c18: ldr       r1, [fp, #-0x20] [20101be5]
0x2c1c: bl        #0x2c1c [feffffeb] ; reloc=osal_free_msg/type28
0x2c20: mov       r0, #0 [0000a0e3]
0x2c24: sub       sp, fp, #0x1c [1cd04be2]
0x2c28: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x2c2c: eorseq    r4, lr, lr, asr #2 [4e413e00]
~~~

#### Backup_reg_cb at 0x2c30 (280 bytes, ARM)

Calls:
- 0x2c80 -> 0x2c80 (__udif_kmalloc/type28).
- 0x2c98 -> 0x2c98 (kmem_cache_alloc/type28).
- 0x2ca8 -> 0x2ca8 (kmalloc_add_trace/type28).
- 0x2cdc -> 0x2cdc (memcpy/type28).
- 0x2cf0 -> 0x2cf0 (osal_reg_msg_queue_cb/type28).
- 0x2d14 -> 0x2d14 (__udif_kfree/type28).
- 0x2d20 -> 0x2d20 (kfree/type28).

Literal references:
- 0x2c64 -> 0x2d34; word 00000000; udif_km_debug/type2.
- 0x2c74 -> 0x2d38; word 00000334; (unnamed)/type2.
- 0x2c8c -> 0x2d3c; word 00000000; malloc_sizes/type2.
- 0x2ce0 -> 0x2d40; word 003e414e; no relocation.
- 0x2ce8 -> 0x2d44; word 00000000; backup_sharedcb_helper/type2.
- 0x2d00 -> 0x2d34; word 00000000; udif_km_debug/type2.

~~~asm
0x2c30: mov       ip, sp [0dc0a0e1]
0x2c34: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x2c38: sub       fp, ip, #4 [04b04ce2]
0x2c3c: ldrb      r2, [r1, #5] [0520d1e5]
0x2c40: mov       r5, r0 [0050a0e1]
0x2c44: ldrb      r3, [r1, #4] [0430d1e5]
0x2c48: mov       r6, r1 [0160a0e1]
0x2c4c: orr       r3, r3, r2, lsl #8 [023483e1]
0x2c50: ldrb      r2, [r1, #6] [0620d1e5]
0x2c54: orr       r3, r3, r2, lsl #16 [023883e1]
0x2c58: ldrb      r2, [r1, #7] [0720d1e5]
0x2c5c: orrs      r2, r3, r2, lsl #24 [022c93e1]
0x2c60: beq       #0x2d24 [2f00000a]
0x2c64: ldr       r3, [pc, #0xc8] [c8309fe5]
0x2c68: ldr       r3, [r3] [003093e5]
0x2c6c: cmp       r3, #0 [000053e3]
0x2c70: beq       #0x2c8c [0500000a]
0x2c74: ldr       r0, [pc, #0xbc] [bc009fe5]
0x2c78: mov       r1, #0x14 [1410a0e3]
0x2c7c: mov       r2, #0xd0 [d020a0e3]
0x2c80: bl        #0x2c80 [feffffeb] ; reloc=__udif_kmalloc/type28
0x2c84: mov       r4, r0 [0040a0e1]
0x2c88: b         #0x2cac [070000ea]
0x2c8c: ldr       r3, [pc, #0xa8] [a8309fe5]
0x2c90: mov       r1, #0xd0 [d010a0e3]
0x2c94: ldr       r0, [r3, #4] [040093e5]
0x2c98: bl        #0x2c98 [feffffeb] ; reloc=kmem_cache_alloc/type28
0x2c9c: mov       r1, #0x14 [1410a0e3]
0x2ca0: mov       r2, #0xd0 [d020a0e3]
0x2ca4: mov       r4, r0 [0040a0e1]
0x2ca8: bl        #0x2ca8 [feffffeb] ; reloc=kmalloc_add_trace/type28
0x2cac: cmp       r4, #0 [000054e3]
0x2cb0: beq       #0x2d2c [1d00000a]
0x2cb4: ubfx      r3, r4, #8, #8 [5434e7e7]
0x2cb8: mov       r1, r6 [0610a0e1]
0x2cbc: strb      r3, [r4, #1] [0130c4e5]
0x2cc0: mov       r2, #0xc [0c20a0e3]
0x2cc4: ubfx      r3, r4, #0x10, #8 [5438e7e7]
0x2cc8: strb      r4, [r4] [0040c4e5]
0x2ccc: strb      r3, [r4, #2] [0230c4e5]
0x2cd0: add       r0, r4, #8 [080084e2]
0x2cd4: lsr       r3, r4, #0x18 [243ca0e1]
0x2cd8: strb      r3, [r4, #3] [0330c4e5]
0x2cdc: bl        #0x2cdc [feffffeb] ; reloc=memcpy/type28
0x2ce0: ldr       r0, [pc, #0x58] [58009fe5]
0x2ce4: add       r1, r4, #4 [041084e2]
0x2ce8: ldr       r2, [pc, #0x54] [54209fe5]
0x2cec: mov       r3, r4 [0430a0e1]
0x2cf0: bl        #0x2cf0 [feffffeb] ; reloc=osal_reg_msg_queue_cb/type28
0x2cf4: cmp       r0, #0 [000050e3]
0x2cf8: streq     r4, [r5] [00408505]
0x2cfc: ldmeq     sp, {r3, r4, r5, r6, fp, sp, pc} [78a89d08]
0x2d00: ldr       r3, [pc, #0x2c] [2c309fe5]
0x2d04: ldr       r3, [r3] [003093e5]
0x2d08: cmp       r3, #0 [000053e3]
0x2d0c: beq       #0x2d1c [0200000a]
0x2d10: mov       r0, r4 [0400a0e1]
0x2d14: bl        #0x2d14 [feffffeb] ; reloc=__udif_kfree/type28
0x2d18: b         #0x2d24 [010000ea]
0x2d1c: mov       r0, r4 [0400a0e1]
0x2d20: bl        #0x2d20 [feffffeb] ; reloc=kfree/type28
0x2d24: mvn       r0, #1 [0100e0e3]
0x2d28: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x2d2c: mvn       r0, #1 [0100e0e3]
0x2d30: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x2d34: andeq     r0, r0, r0 [00000000] ; reloc=udif_km_debug/type2
0x2d38: andeq     r0, r0, r4, lsr r3 [34030000] ; reloc=(unnamed)/type2
0x2d3c: andeq     r0, r0, r0 [00000000] ; reloc=malloc_sizes/type2
0x2d40: eorseq    r4, lr, lr, asr #2 [4e413e00]
0x2d44: andeq     r0, r0, r0 [00000000] ; reloc=backup_sharedcb_helper/type2
~~~

#### Backup_unreg_cb at 0x2d48 (180 bytes, ARM)

Calls:
- 0x2da0 -> 0x2da0 (osal_unreg_msg_queue_cb/type28).
- 0x2dd0 -> 0x2dd0 (__udif_kfree/type28).
- 0x2de0 -> 0x2de0 (kfree/type28).

Literal references:
- 0x2d94 -> 0x2df4; word 003e414e; no relocation.
- 0x2dac -> 0x2df8; word 00000000; udif_km_debug/type2.

~~~asm
0x2d48: mov       ip, sp [0dc0a0e1]
0x2d4c: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x2d50: sub       fp, ip, #4 [04b04ce2]
0x2d54: ldrb      r2, [r0, #1] [0120d0e5]
0x2d58: mov       r4, r0 [0040a0e1]
0x2d5c: ldrb      r3, [r0] [0030d0e5]
0x2d60: orr       r3, r3, r2, lsl #8 [023483e1]
0x2d64: ldrb      r2, [r0, #2] [0220d0e5]
0x2d68: orr       r3, r3, r2, lsl #16 [023883e1]
0x2d6c: ldrb      r2, [r0, #3] [0320d0e5]
0x2d70: orr       r3, r3, r2, lsl #24 [023c83e1]
0x2d74: cmp       r0, r3 [030050e1]
0x2d78: mvnne     r0, #1 [0100e013]
0x2d7c: ldmne     sp, {r3, r4, r5, r6, fp, sp, pc} [78a89d18]
0x2d80: ldrb      r2, [r4, #5] [0520d4e5]
0x2d84: ldrb      r3, [r4, #4] [0430d4e5]
0x2d88: ldrb      r1, [r4, #7] [0710d4e5]
0x2d8c: orr       r3, r3, r2, lsl #8 [023483e1]
0x2d90: ldrb      r2, [r4, #6] [0620d4e5]
0x2d94: ldr       r0, [pc, #0x58] [58009fe5]
0x2d98: orr       r3, r3, r2, lsl #16 [023883e1]
0x2d9c: orr       r1, r3, r1, lsl #24 [011c83e1]
0x2da0: bl        #0x2da0 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x2da4: subs      r5, r0, #0 [005050e2]
0x2da8: bne       #0x2dec [0f00001a]
0x2dac: ldr       r3, [pc, #0x44] [44309fe5]
0x2db0: strb      r5, [r4] [0050c4e5]
0x2db4: strb      r5, [r4, #1] [0150c4e5]
0x2db8: strb      r5, [r4, #2] [0250c4e5]
0x2dbc: strb      r5, [r4, #3] [0350c4e5]
0x2dc0: ldr       r6, [r3] [006093e5]
0x2dc4: cmp       r6, #0 [000056e3]
0x2dc8: beq       #0x2ddc [0300000a]
0x2dcc: mov       r0, r4 [0400a0e1]
0x2dd0: bl        #0x2dd0 [feffffeb] ; reloc=__udif_kfree/type28
0x2dd4: mov       r0, r5 [0500a0e1]
0x2dd8: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x2ddc: mov       r0, r4 [0400a0e1]
0x2de0: bl        #0x2de0 [feffffeb] ; reloc=kfree/type28
0x2de4: mov       r0, r6 [0600a0e1]
0x2de8: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x2dec: mvn       r0, #0x7e [7e00e0e3]
0x2df0: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x2df4: eorseq    r4, lr, lr, asr #2 [4e413e00]
0x2df8: andeq     r0, r0, r0 [00000000] ; reloc=udif_km_debug/type2
~~~

#### backup_open at 0x0 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x0: mov       ip, sp [0dc0a0e1]
0x4: push      {fp, ip, lr, pc} [00d82de9]
0x8: sub       fp, ip, #4 [04b04ce2]
0xc: mov       r0, #0 [0000a0e3]
0x10: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_close at 0x14 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x14: mov       ip, sp [0dc0a0e1]
0x18: push      {fp, ip, lr, pc} [00d82de9]
0x1c: sub       fp, ip, #4 [04b04ce2]
0x20: mov       r0, #0 [0000a0e3]
0x24: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_ioctl at 0x28 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x28: mov       ip, sp [0dc0a0e1]
0x2c: push      {fp, ip, lr, pc} [00d82de9]
0x30: sub       fp, ip, #4 [04b04ce2]
0x34: mov       r0, #0 [0000a0e3]
0x38: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_read at 0x3c (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x3c: mov       ip, sp [0dc0a0e1]
0x40: push      {fp, ip, lr, pc} [00d82de9]
0x44: sub       fp, ip, #4 [04b04ce2]
0x48: mov       r0, #0 [0000a0e3]
0x4c: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_write at 0x50 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x50: mov       ip, sp [0dc0a0e1]
0x54: push      {fp, ip, lr, pc} [00d82de9]
0x58: sub       fp, ip, #4 [04b04ce2]
0x5c: mov       r0, #0 [0000a0e3]
0x60: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_lseek at 0x64 (24 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x64: mov       ip, sp [0dc0a0e1]
0x68: push      {fp, ip, lr, pc} [00d82de9]
0x6c: sub       fp, ip, #4 [04b04ce2]
0x70: mov       r0, #0 [0000a0e3]
0x74: mov       r1, #0 [0010a0e3]
0x78: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_mmap at 0x7c (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x7c: mov       ip, sp [0dc0a0e1]
0x80: push      {fp, ip, lr, pc} [00d82de9]
0x84: sub       fp, ip, #4 [04b04ce2]
0x88: mov       r0, #0 [0000a0e3]
0x8c: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_probe at 0x90 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x90: mov       ip, sp [0dc0a0e1]
0x94: push      {fp, ip, lr, pc} [00d82de9]
0x98: sub       fp, ip, #4 [04b04ce2]
0x9c: mov       r0, #0 [0000a0e3]
0xa0: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_shutdown at 0xa4 (40 bytes, ARM)

Calls:
- 0xc0 -> 0xc0 (backupfile_save/type28).

Literal references:
- 0xb0 -> 0xc8; word 00000000; Backup_bin_start/type2.

~~~asm
0xa4: mov       ip, sp [0dc0a0e1]
0xa8: push      {fp, ip, lr, pc} [00d82de9]
0xac: sub       fp, ip, #4 [04b04ce2]
0xb0: ldr       r3, [pc, #0x10] [10309fe5]
0xb4: ldr       r0, [r3] [000093e5]
0xb8: cmp       r0, #0 [000050e3]
0xbc: ldmeq     sp, {fp, sp, pc} [00a89d08]
0xc0: bl        #0xc0 [feffffeb] ; reloc=backupfile_save/type28
0xc4: ldm       sp, {fp, sp, pc} [00a89de8]
0xc8: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_start/type2
~~~

#### backup_resume at 0xcc (40 bytes, ARM)

Calls:
- 0xe0 -> 0xe0 (backupfile_load/type28).

Literal references:
- 0xd8 -> 0xf0; word 00000000; Backup_load/type2.

~~~asm
0xcc: mov       ip, sp [0dc0a0e1]
0xd0: push      {fp, ip, lr, pc} [00d82de9]
0xd4: sub       fp, ip, #4 [04b04ce2]
0xd8: ldr       r3, [pc, #0x10] [10309fe5]
0xdc: ldr       r0, [r3] [000093e5]
0xe0: bl        #0xe0 [feffffeb] ; reloc=backupfile_load/type28
0xe4: cmp       r0, #0 [000050e3]
0xe8: mvnne     r0, #4 [0400e013]
0xec: ldm       sp, {fp, sp, pc} [00a89de8]
0xf0: andeq     r0, r0, r0 [00000000] ; reloc=Backup_load/type2
~~~

#### backup_suspend at 0xf4 (304 bytes, ARM)

Calls:
- 0x114 -> 0x114 (osal_valloc_msg_wait/type28).
- 0x134 -> 0x134 (osal_snd_sync_msg/type28).
- 0x148 -> 0x148 (osal_free_msg/type28).
- 0x15c -> 0x15c (osal_free_msg/type28).
- 0x184 -> 0x184 (printk/type28).
- 0x19c -> 0x19c (printk/type28).
- 0x1b8 -> 0x1b8 (backup_logrec/type28).
- 0x1c4 -> 0x1c4 (backupfile_save/type28).
- 0x1d8 -> 0x1d8 (printk/type28).
- 0x1f8 -> 0x1f8 (backup_logrec/type28).

Literal references:
- 0x104 -> 0x200; word 00924127; no relocation.
- 0x120 -> 0x204; word 00920111; no relocation.
- 0x128 -> 0x200; word 00924127; no relocation.
- 0x144 -> 0x200; word 00924127; no relocation.
- 0x154 -> 0x200; word 00924127; no relocation.
- 0x160 -> 0x208; word 00000000; Backup_bin_start/type2.
- 0x170 -> 0x20c; word 00000000; Backup_save/type2.
- 0x180 -> 0x210; word 00000000; (unnamed)/type2.
- 0x198 -> 0x214; word 00000028; (unnamed)/type2.
- 0x1a4 -> 0x218; word 00000044; (unnamed)/type2.
- 0x1d0 -> 0x21c; word 0000004c; (unnamed)/type2.
- 0x1f0 -> 0x220; word 00000076; (unnamed)/type2.

~~~asm
0xf4: mov       ip, sp [0dc0a0e1]
0xf8: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0xfc: sub       fp, ip, #4 [04b04ce2]
0x100: sub       sp, sp, #0x10 [10d04de2]
0x104: ldr       r0, [pc, #0xf4] [f4009fe5]
0x108: sub       r1, fp, #0x18 [18104be2]
0x10c: mov       r2, #0x1c [1c20a0e3]
0x110: mov       r3, #1 [0130a0e3]
0x114: bl        #0x114 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x118: subs      r4, r0, #0 [004050e2]
0x11c: bne       #0x1d0 [2b00001a]
0x120: ldr       r2, [pc, #0xdc] [dc209fe5]
0x124: ldr       r3, [fp, #-0x18] [18301be5]
0x128: ldr       r0, [pc, #0xd0] [d0009fe5]
0x12c: str       r2, [r3] [002083e5]
0x130: ldr       r1, [fp, #-0x18] [18101be5]
0x134: bl        #0x134 [feffffeb] ; reloc=osal_snd_sync_msg/type28
0x138: subs      r4, r0, #0 [004050e2]
0x13c: beq       #0x150 [0300000a]
0x140: ldr       r1, [fp, #-0x18] [18101be5]
0x144: ldr       r0, [pc, #0xb4] [b4009fe5]
0x148: bl        #0x148 [feffffeb] ; reloc=osal_free_msg/type28
0x14c: b         #0x1d0 [1f0000ea]
0x150: ldr       r1, [fp, #-0x18] [18101be5]
0x154: ldr       r0, [pc, #0xa4] [a4009fe5]
0x158: ldr       r5, [r1, #0x14] [145091e5]
0x15c: bl        #0x15c [feffffeb] ; reloc=osal_free_msg/type28
0x160: ldr       r3, [pc, #0xa0] [a0309fe5]
0x164: ldr       r0, [r3] [000093e5]
0x168: cmp       r0, #0 [000050e3]
0x16c: beq       #0x1c8 [1500000a]
0x170: ldr       r3, [pc, #0x94] [94309fe5]
0x174: ldr       r4, [r3] [004093e5]
0x178: cmp       r4, #0 [000054e3]
0x17c: bne       #0x18c [0200001a]
0x180: ldr       r0, [pc, #0x88] [88009fe5]
0x184: bl        #0x184 [feffffeb] ; reloc=printk/type28
0x188: b         #0x1bc [0b0000ea]
0x18c: cmp       r5, #2 [020055e3]
0x190: bne       #0x1c4 [0b00001a]
0x194: mov       r4, #0 [0040a0e3]
0x198: ldr       r0, [pc, #0x74] [74009fe5]
0x19c: bl        #0x19c [feffffeb] ; reloc=printk/type28
0x1a0: mov       r0, #0x83 [8300a0e3]
0x1a4: ldr       r1, [pc, #0x6c] [6c109fe5]
0x1a8: mov       r2, r5 [0520a0e1]
0x1ac: mov       r3, r4 [0430a0e1]
0x1b0: str       r4, [sp] [00408de5]
0x1b4: str       r4, [sp, #4] [04408de5]
0x1b8: bl        #0x1b8 [feffffeb] ; reloc=backup_logrec/type28
0x1bc: mov       r0, r4 [0400a0e1]
0x1c0: b         #0x1c8 [000000ea]
0x1c4: bl        #0x1c4 [feffffeb] ; reloc=backupfile_save/type28
0x1c8: sub       sp, fp, #0x14 [14d04be2]
0x1cc: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x1d0: ldr       r0, [pc, #0x44] [44009fe5]
0x1d4: mov       r5, #1 [0150a0e3]
0x1d8: bl        #0x1d8 [feffffeb] ; reloc=printk/type28
0x1dc: mov       r3, #0 [0030a0e3]
0x1e0: mov       r0, #0x81 [8100a0e3]
0x1e4: str       r3, [sp] [00308de5]
0x1e8: str       r3, [sp, #4] [04308de5]
0x1ec: mov       r2, #6 [0620a0e3]
0x1f0: ldr       r1, [pc, #0x28] [28109fe5]
0x1f4: mov       r3, r4 [0430a0e1]
0x1f8: bl        #0x1f8 [feffffeb] ; reloc=backup_logrec/type28
0x1fc: b         #0x160 [d7ffffea]
0x200: addseq    r4, r2, r7, lsr #2 [27419200]
0x204: addseq    r0, r2, r1, lsl r1 [11019200]
0x208: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_start/type2
0x20c: andeq     r0, r0, r0 [00000000] ; reloc=Backup_save/type2
0x210: andeq     r0, r0, r0 [00000000] ; reloc=(unnamed)/type2
0x214: andeq     r0, r0, r8, lsr #32 [28000000] ; reloc=(unnamed)/type2
0x218: andeq     r0, r0, r4, asr #32 [44000000] ; reloc=(unnamed)/type2
0x21c: andeq     r0, r0, ip, asr #32 [4c000000] ; reloc=(unnamed)/type2
0x220: andeq     r0, r0, r6, ror r0 [76000000] ; reloc=(unnamed)/type2
~~~

#### Backup_get_datasize at 0xd20 (72 bytes, ARM)

Calls:
- 0xd44 -> 0xd44 (rt_down_read/type28).
- 0xd4c -> 0x224 (no relocation).
- 0xd58 -> 0xd58 (rt_up_read/type28).

Literal references:
- 0xd2c -> 0xd64; word 00000000; backup_rwlock/type2.

~~~asm
0xd20: mov       ip, sp [0dc0a0e1]
0xd24: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0xd28: sub       fp, ip, #4 [04b04ce2]
0xd2c: ldr       r3, [pc, #0x30] [30309fe5]
0xd30: ubfx      r2, r0, #0x10, #8 [5028e7e7]
0xd34: mov       r4, #0x1c [1c40a0e3]
0xd38: mov       r5, r0 [0050a0e1]
0xd3c: mla       r4, r4, r2, r3 [943224e0]
0xd40: mov       r0, r4 [0400a0e1]
0xd44: bl        #0xd44 [feffffeb] ; reloc=rt_down_read/type28
0xd48: mov       r0, r5 [0500a0e1]
0xd4c: bl        #0x224 [34fdffeb]
0xd50: mov       r5, r0 [0050a0e1]
0xd54: mov       r0, r4 [0400a0e1]
0xd58: bl        #0xd58 [feffffeb] ; reloc=rt_up_read/type28
0xd5c: mov       r0, r5 [0500a0e1]
0xd60: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0xd64: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_get_datasize_multi at 0xd68 (264 bytes, ARM)

Calls:
- 0xd94 -> 0xd94 (rt_down_read/type28).
- 0xda8 -> 0xda8 (Data_SearchId/type28).
- 0xdc4 -> 0x224 (no relocation).
- 0xdf4 -> 0xdf4 (__put_user_4/type28).
- 0xe18 -> 0x224 (no relocation).
- 0xe48 -> 0xe48 (rt_up_read/type28).

Literal references:
- 0xd84 -> 0xe6c; word 00000000; backup_rwlock/type2.
- 0xe38 -> 0xe6c; word 00000000; backup_rwlock/type2.

~~~asm
0xd68: mov       ip, sp [0dc0a0e1]
0xd6c: push      {r3, r4, r5, r6, r7, r8, fp, ip, lr, pc} [f8d92de9]
0xd70: sub       fp, ip, #4 [04b04ce2]
0xd74: mov       r4, #0 [0040a0e3]
0xd78: mov       r6, r0 [0060a0e1]
0xd7c: mov       r5, r1 [0150a0e1]
0xd80: mov       r7, r1 [0170a0e1]
0xd84: ldr       r3, [pc, #0xe0] [e0309fe5]
0xd88: mov       r0, #0x1c [1c00a0e3]
0xd8c: mla       r0, r0, r4, r3 [903420e0]
0xd90: add       r4, r4, #1 [014084e2]
0xd94: bl        #0xd94 [feffffeb] ; reloc=rt_down_read/type28
0xd98: cmp       r4, #0x100 [010c54e3]
0xd9c: bne       #0xd84 [f8ffff1a]
0xda0: mov       r8, r6 [0680a0e1]
0xda4: b         #0xdb4 [020000ea]
0xda8: bl        #0xda8 [feffffeb] ; reloc=Data_SearchId/type28
0xdac: cmp       r0, #0 [000050e3]
0xdb0: beq       #0xe30 [1e00000a]
0xdb4: ldr       r0, [r8], #4 [040098e4]
0xdb8: cmp       r0, #0 [000050e3]
0xdbc: bne       #0xda8 [f9ffff1a]
0xdc0: b         #0xe5c [250000ea]
0xdc4: bl        #0x224 [16fdffeb]
0xdc8: cmp       r7, #0x3f000000 [3f0457e3]
0xdcc: mov       r3, r0 [0030a0e1]
0xdd0: strhs     r0, [r5] [00008525]
0xdd4: bhs       #0xdf8 [0700002a]
0xdd8: mov       r1, sp [0d10a0e1]
0xddc: bic       r2, r1, #0x1fc0 [7f2dc1e3]
0xde0: bic       r2, r2, #0x3f [3f20c2e3]
0xde4: ldr       r1, [r2, #8] [081092e5]
0xde8: mov       r2, r0 [0020a0e1]
0xdec: mov       r0, r5 [0500a0e1]
0xdf0: sub       r1, r1, #1 [011041e2]
0xdf4: bl        #0xdf4 [feffffeb] ; reloc=__put_user_4/type28
0xdf8: add       r5, r5, #4 [045085e2]
0xdfc: add       r4, r4, r3 [034084e0]
0xe00: b         #0xe08 [000000ea]
0xe04: mov       r4, r0 [0040a0e1]
0xe08: ldr       r0, [r6], #4 [040096e4]
0xe0c: cmp       r0, #0 [000050e3]
0xe10: bne       #0xdc4 [ebffff1a]
0xe14: b         #0xe34 [060000ea]
0xe18: bl        #0x224 [01fdffeb]
0xe1c: add       r4, r4, r0 [004084e0]
0xe20: ldr       r0, [r6], #4 [040096e4]
0xe24: cmp       r0, #0 [000050e3]
0xe28: bne       #0xe18 [faffff1a]
0xe2c: b         #0xe34 [000000ea]
0xe30: mvn       r4, #0 [0040e0e3]
0xe34: mov       r5, #0 [0050a0e3]
0xe38: ldr       r3, [pc, #0x2c] [2c309fe5]
0xe3c: mov       r0, #0x1c [1c00a0e3]
0xe40: mla       r0, r0, r5, r3 [903520e0]
0xe44: add       r5, r5, #1 [015085e2]
0xe48: bl        #0xe48 [feffffeb] ; reloc=rt_up_read/type28
0xe4c: cmp       r5, #0x100 [010c55e3]
0xe50: bne       #0xe38 [f8ffff1a]
0xe54: mov       r0, r4 [0400a0e1]
0xe58: ldm       sp, {r3, r4, r5, r6, r7, r8, fp, sp, pc} [f8a99de8]
0xe5c: cmp       r5, #0 [000055e3]
0xe60: moveq     r4, r5 [0540a001]
0xe64: bne       #0xe04 [e6ffff1a]
0xe68: b         #0xe20 [ecffffea]
0xe6c: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_get_attribute at 0xe70 (88 bytes, ARM)

Calls:
- 0xe94 -> 0xe94 (rt_down_read/type28).
- 0xe9c -> 0xe9c (Data_SearchId/type28).
- 0xeac -> 0xeac (Data_GetAttr/type28).
- 0xeb8 -> 0xeb8 (rt_up_read/type28).

Literal references:
- 0xe7c -> 0xec4; word 00000000; backup_rwlock/type2.

~~~asm
0xe70: mov       ip, sp [0dc0a0e1]
0xe74: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0xe78: sub       fp, ip, #4 [04b04ce2]
0xe7c: ldr       r3, [pc, #0x40] [40309fe5]
0xe80: ubfx      r2, r0, #0x10, #8 [5028e7e7]
0xe84: mov       r5, #0x1c [1c50a0e3]
0xe88: mov       r4, r0 [0040a0e1]
0xe8c: mla       r5, r5, r2, r3 [953225e0]
0xe90: mov       r0, r5 [0500a0e1]
0xe94: bl        #0xe94 [feffffeb] ; reloc=rt_down_read/type28
0xe98: mov       r0, r4 [0400a0e1]
0xe9c: bl        #0xe9c [feffffeb] ; reloc=Data_SearchId/type28
0xea0: cmp       r0, #0 [000050e3]
0xea4: mvneq     r4, #0 [0040e003]
0xea8: beq       #0xeb4 [0100000a]
0xeac: bl        #0xeac [feffffeb] ; reloc=Data_GetAttr/type28
0xeb0: mov       r4, r0 [0040a0e1]
0xeb4: mov       r0, r5 [0500a0e1]
0xeb8: bl        #0xeb8 [feffffeb] ; reloc=rt_up_read/type28
0xebc: mov       r0, r4 [0400a0e1]
0xec0: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0xec4: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_read at 0xec8 (88 bytes, ARM)

Calls:
- 0xef0 -> 0xef0 (rt_down_read/type28).
- 0xf04 -> 0x92c (no relocation).
- 0xf10 -> 0xf10 (rt_up_read/type28).

Literal references:
- 0xed4 -> 0xf1c; word 00000000; backup_rwlock/type2.

~~~asm
0xec8: mov       ip, sp [0dc0a0e1]
0xecc: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0xed0: sub       fp, ip, #4 [04b04ce2]
0xed4: ldr       r3, [pc, #0x40] [40309fe5]
0xed8: ubfx      r2, r0, #0x10, #8 [5028e7e7]
0xedc: mov       r4, #0x1c [1c40a0e3]
0xee0: mov       r5, r0 [0050a0e1]
0xee4: mov       r6, r1 [0160a0e1]
0xee8: mla       r4, r4, r2, r3 [943224e0]
0xeec: mov       r0, r4 [0400a0e1]
0xef0: bl        #0xef0 [feffffeb] ; reloc=rt_down_read/type28
0xef4: mov       r2, #0 [0020a0e3]
0xef8: mov       r1, r6 [0610a0e1]
0xefc: mov       r3, r2 [0230a0e1]
0xf00: mov       r0, r5 [0500a0e1]
0xf04: bl        #0x92c [88feffeb]
0xf08: mov       r5, r0 [0050a0e1]
0xf0c: mov       r0, r4 [0400a0e1]
0xf10: bl        #0xf10 [feffffeb] ; reloc=rt_up_read/type28
0xf14: mov       r0, r5 [0500a0e1]
0xf18: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0xf1c: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_nread at 0xf20 (92 bytes, ARM)

Calls:
- 0xf4c -> 0xf4c (rt_down_read/type28).
- 0xf60 -> 0x92c (no relocation).
- 0xf6c -> 0xf6c (rt_up_read/type28).

Literal references:
- 0xf2c -> 0xf78; word 00000000; backup_rwlock/type2.

~~~asm
0xf20: mov       ip, sp [0dc0a0e1]
0xf24: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0xf28: sub       fp, ip, #4 [04b04ce2]
0xf2c: ldr       r3, [pc, #0x44] [44309fe5]
0xf30: mov       r6, r2 [0260a0e1]
0xf34: mov       r4, #0x1c [1c40a0e3]
0xf38: ubfx      r2, r0, #0x10, #8 [5028e7e7]
0xf3c: mov       r5, r0 [0050a0e1]
0xf40: mov       r7, r1 [0170a0e1]
0xf44: mla       r4, r4, r2, r3 [943224e0]
0xf48: mov       r0, r4 [0400a0e1]
0xf4c: bl        #0xf4c [feffffeb] ; reloc=rt_down_read/type28
0xf50: mov       r1, r7 [0710a0e1]
0xf54: mov       r2, r6 [0620a0e1]
0xf58: mov       r3, #1 [0130a0e3]
0xf5c: mov       r0, r5 [0500a0e1]
0xf60: bl        #0x92c [71feffeb]
0xf64: mov       r5, r0 [0050a0e1]
0xf68: mov       r0, r4 [0400a0e1]
0xf6c: bl        #0xf6c [feffffeb] ; reloc=rt_up_read/type28
0xf70: mov       r0, r5 [0500a0e1]
0xf74: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0xf78: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_read_4Byte at 0xf7c (104 bytes, ARM)

Calls:
- 0xfa0 -> 0xfa0 (rt_down_read/type28).
- 0xfa8 -> 0xfa8 (Data_SearchId/type28).
- 0xfb4 -> 0xfb4 (Data_GetSize/type28).
- 0xfc8 -> 0xfc8 (Data_GetDataPt/type28).
- 0xfd4 -> 0xfd4 (rt_up_read/type28).

Literal references:
- 0xf88 -> 0xfe0; word 00000000; backup_rwlock/type2.

~~~asm
0xf7c: mov       ip, sp [0dc0a0e1]
0xf80: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0xf84: sub       fp, ip, #4 [04b04ce2]
0xf88: ldr       r3, [pc, #0x50] [50309fe5]
0xf8c: ubfx      r2, r0, #0x10, #8 [5028e7e7]
0xf90: mov       r5, #0x1c [1c50a0e3]
0xf94: mov       r4, r0 [0040a0e1]
0xf98: mla       r5, r5, r2, r3 [953225e0]
0xf9c: mov       r0, r5 [0500a0e1]
0xfa0: bl        #0xfa0 [feffffeb] ; reloc=rt_down_read/type28
0xfa4: mov       r0, r4 [0400a0e1]
0xfa8: bl        #0xfa8 [feffffeb] ; reloc=Data_SearchId/type28
0xfac: subs      r4, r0, #0 [004050e2]
0xfb0: beq       #0xfd0 [0600000a]
0xfb4: bl        #0xfb4 [feffffeb] ; reloc=Data_GetSize/type28
0xfb8: cmp       r0, #4 [040050e3]
0xfbc: movne     r4, #0 [0040a013]
0xfc0: bne       #0xfd0 [0200001a]
0xfc4: mov       r0, r4 [0400a0e1]
0xfc8: bl        #0xfc8 [feffffeb] ; reloc=Data_GetDataPt/type28
0xfcc: ldr       r4, [r0] [004090e5]
0xfd0: mov       r0, r5 [0500a0e1]
0xfd4: bl        #0xfd4 [feffffeb] ; reloc=rt_up_read/type28
0xfd8: mov       r0, r4 [0400a0e1]
0xfdc: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0xfe0: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_read_setting_attr at 0xfe4 (456 bytes, ARM)

Calls:
- 0x1014 -> 0x1014 (Backup_nread/type28).
- 0x103c -> 0x103c (backup_logrec/type28).
- 0x1068 -> 0x1068 (backup_logrec/type28).
- 0x108c -> 0x108c (rt_down_read/type28).
- 0x1094 -> 0x1094 (Data_SearchId/type28).
- 0x10a0 -> 0x10a0 (Data_GetAttr/type28).
- 0x10c4 -> 0x10c4 (backup_logrec/type28).
- 0x10d0 -> 0x10d0 (Data_GetSize/type28).
- 0x10e8 -> 0x10e8 (__aeabi_uidivmod/type28).
- 0x1110 -> 0x1110 (backup_logrec/type28).
- 0x1120 -> 0x1120 (__aeabi_uidiv/type28).
- 0x1134 -> 0x1134 (Data_GetDataPt/type28).
- 0x116c -> 0x116c (__copy_to_user/type28).
- 0x1178 -> 0x1178 (Data_GetDataPt/type28).
- 0x1188 -> 0x1188 (memcpy/type28).
- 0x1190 -> 0x1190 (rt_up_read/type28).

Literal references:
- 0x1008 -> 0x11a0; word 003e000c; no relocation.
- 0x1028 -> 0x11a4; word 00000229; (unnamed)/type2.
- 0x1058 -> 0x11a4; word 00000229; (unnamed)/type2.
- 0x1078 -> 0x11a8; word 00000000; backup_rwlock/type2.
- 0x10b8 -> 0x11a4; word 00000229; (unnamed)/type2.
- 0x10f8 -> 0x11a4; word 00000229; (unnamed)/type2.

~~~asm
0xfe4: mov       ip, sp [0dc0a0e1]
0xfe8: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0xfec: sub       fp, ip, #4 [04b04ce2]
0xff0: sub       sp, sp, #0x14 [14d04de2]
0xff4: mov       r8, r1 [0180a0e1]
0xff8: sub       r1, fp, #0x2c [2c104be2]
0xffc: mov       r7, r0 [0070a0e1]
0x1000: mov       r6, r2 [0260a0e1]
0x1004: mov       r4, #0 [0040a0e3]
0x1008: ldr       r0, [pc, #0x190] [90019fe5]
0x100c: str       r4, [r1, #-4]! [044021e5]
0x1010: mov       r2, #4 [0420a0e3]
0x1014: bl        #0x1014 [feffffeb] ; reloc=Backup_nread/type28
0x1018: subs      r5, r0, #0 [005050e2]
0x101c: bgt       #0x1044 [080000ca]
0x1020: mov       r3, r5 [0530a0e1]
0x1024: mov       r0, #0x81 [8100a0e3]
0x1028: ldr       r1, [pc, #0x174] [74119fe5]
0x102c: mov       r2, r4 [0420a0e1]
0x1030: str       r4, [sp] [00408de5]
0x1034: mvn       r5, #0x7e [7e50e0e3]
0x1038: str       r4, [sp, #4] [04408de5]
0x103c: bl        #0x103c [feffffeb] ; reloc=backup_logrec/type28
0x1040: b         #0x1194 [530000ea]
0x1044: ldr       r3, [fp, #-0x30] [30301be5]
0x1048: cmp       r7, r3 [030057e1]
0x104c: bls       #0x1070 [0700009a]
0x1050: stm       sp, {r3, r4} [18008de8]
0x1054: mov       r0, #0x81 [8100a0e3]
0x1058: ldr       r1, [pc, #0x144] [44119fe5]
0x105c: mov       r2, #1 [0120a0e3]
0x1060: mov       r3, r7 [0730a0e1]
0x1064: mvn       r5, #6 [0650e0e3]
0x1068: bl        #0x1068 [feffffeb] ; reloc=backup_logrec/type28
0x106c: b         #0x1194 [480000ea]
0x1070: add       r3, r3, #1 [013083e2]
0x1074: str       r3, [fp, #-0x30] [30300be5]
0x1078: ldr       r3, [pc, #0x128] [28319fe5]
0x107c: ubfx      r2, r8, #0x10, #8 [5828e7e7]
0x1080: mov       r4, #0x1c [1c40a0e3]
0x1084: mla       r4, r4, r2, r3 [943224e0]
0x1088: mov       r0, r4 [0400a0e1]
0x108c: bl        #0x108c [feffffeb] ; reloc=rt_down_read/type28
0x1090: mov       r0, r8 [0800a0e1]
0x1094: bl        #0x1094 [feffffeb] ; reloc=Data_SearchId/type28
0x1098: subs      sl, r0, #0 [00a050e2]
0x109c: beq       #0x118c [3a00000a]
0x10a0: bl        #0x10a0 [feffffeb] ; reloc=Data_GetAttr/type28
0x10a4: ands      r3, r0, #0x80 [803010e2]
0x10a8: bne       #0x10cc [0700001a]
0x10ac: stm       sp, {r0, r3} [09008de8]
0x10b0: mov       r2, #2 [0220a0e3]
0x10b4: mov       r0, #0x81 [8100a0e3]
0x10b8: ldr       r1, [pc, #0xe4] [e4109fe5]
0x10bc: mov       r3, r8 [0830a0e1]
0x10c0: mvn       r5, #2 [0250e0e3]
0x10c4: bl        #0x10c4 [feffffeb] ; reloc=backup_logrec/type28
0x10c8: b         #0x118c [2f0000ea]
0x10cc: mov       r0, sl [0a00a0e1]
0x10d0: bl        #0x10d0 [feffffeb] ; reloc=Data_GetSize/type28
0x10d4: ldr       r5, [fp, #-0x30] [30501be5]
0x10d8: cmp       r0, r5 [050050e1]
0x10dc: mov       sb, r0 [0090a0e1]
0x10e0: blo       #0x10f4 [0300003a]
0x10e4: mov       r1, r5 [0510a0e1]
0x10e8: bl        #0x10e8 [feffffeb] ; reloc=__aeabi_uidivmod/type28
0x10ec: cmp       r1, #0 [000051e3]
0x10f0: beq       #0x1118 [0800000a]
0x10f4: mov       r0, #0x81 [8100a0e3]
0x10f8: ldr       r1, [pc, #0xa4] [a4109fe5]
0x10fc: mov       r2, #3 [0320a0e3]
0x1100: mov       r3, r8 [0830a0e1]
0x1104: str       r5, [sp, #4] [04508de5]
0x1108: mvn       r5, #0 [0050e0e3]
0x110c: str       sb, [sp] [00908de5]
0x1110: bl        #0x1110 [feffffeb] ; reloc=backup_logrec/type28
0x1114: b         #0x118c [1c0000ea]
0x1118: mov       r1, r5 [0510a0e1]
0x111c: mov       r0, sb [0900a0e1]
0x1120: bl        #0x1120 [feffffeb] ; reloc=__aeabi_uidiv/type28
0x1124: cmp       r6, #0x3f000000 [3f0456e3]
0x1128: mov       r5, r0 [0050a0e1]
0x112c: bhs       #0x1174 [1000002a]
0x1130: mov       r0, sl [0a00a0e1]
0x1134: bl        #0x1134 [feffffeb] ; reloc=Data_GetDataPt/type28
0x1138: mov       r2, sp [0d20a0e1]
0x113c: bic       r3, r2, #0x1fc0 [7f3dc2e3]
0x1140: bic       r3, r3, #0x3f [3f30c3e3]
0x1144: ldr       r3, [r3, #8] [083093e5]
0x1148: adds      r2, r6, r5 [052096e0]
0x114c: sbcslo    r2, r2, r3 [0320d230]
0x1150: movlo     r3, #0 [0030a033]
0x1154: cmp       r3, #0 [000053e3]
0x1158: mov       r1, r0 [0010a0e1]
0x115c: bne       #0x118c [0a00001a]
0x1160: mov       r0, r6 [0600a0e1]
0x1164: mov       r2, r5 [0520a0e1]
0x1168: mla       r1, r7, r5, r1 [971521e0]
0x116c: bl        #0x116c [feffffeb] ; reloc=__copy_to_user/type28
0x1170: b         #0x118c [050000ea]
0x1174: mov       r0, sl [0a00a0e1]
0x1178: bl        #0x1178 [feffffeb] ; reloc=Data_GetDataPt/type28
0x117c: mov       r2, r5 [0520a0e1]
0x1180: mla       r1, r7, r5, r0 [970521e0]
0x1184: mov       r0, r6 [0600a0e1]
0x1188: bl        #0x1188 [feffffeb] ; reloc=memcpy/type28
0x118c: mov       r0, r4 [0400a0e1]
0x1190: bl        #0x1190 [feffffeb] ; reloc=rt_up_read/type28
0x1194: mov       r0, r5 [0500a0e1]
0x1198: sub       sp, fp, #0x28 [28d04be2]
0x119c: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x11a0: eorseq    r0, lr, ip [0c003e00]
0x11a4: andeq     r0, r0, sb, lsr #4 [29020000] ; reloc=(unnamed)/type2
0x11a8: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_nread_setting_attr at 0x11ac (484 bytes, ARM)

Calls:
- 0x11e0 -> 0x11e0 (Backup_nread/type28).
- 0x1208 -> 0x1208 (backup_logrec/type28).
- 0x1234 -> 0x1234 (backup_logrec/type28).
- 0x1258 -> 0x1258 (rt_down_read/type28).
- 0x1260 -> 0x1260 (Data_SearchId/type28).
- 0x126c -> 0x126c (Data_GetAttr/type28).
- 0x1290 -> 0x1290 (backup_logrec/type28).
- 0x129c -> 0x129c (Data_GetSize/type28).
- 0x12b4 -> 0x888 (no relocation).
- 0x12b8 -> 0x8ac (no relocation).
- 0x12d0 -> 0x12d0 (__aeabi_uidivmod/type28).
- 0x12f0 -> 0x12f0 (backup_logrec/type28).
- 0x1304 -> 0x1304 (__aeabi_uidiv/type28).
- 0x1318 -> 0x1318 (Data_GetDataPt/type28).
- 0x1350 -> 0x1350 (__copy_to_user/type28).
- 0x135c -> 0x135c (Data_GetDataPt/type28).
- 0x136c -> 0x136c (memcpy/type28).
- 0x1374 -> 0x1374 (rt_up_read/type28).

Literal references:
- 0x11d0 -> 0x1384; word 003e000c; no relocation.
- 0x11f4 -> 0x1388; word 00000242; (unnamed)/type2.
- 0x1224 -> 0x1388; word 00000242; (unnamed)/type2.
- 0x1244 -> 0x138c; word 00000000; backup_rwlock/type2.
- 0x1284 -> 0x1388; word 00000242; (unnamed)/type2.
- 0x12e0 -> 0x1388; word 00000242; (unnamed)/type2.

~~~asm
0x11ac: mov       ip, sp [0dc0a0e1]
0x11b0: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x11b4: sub       fp, ip, #4 [04b04ce2]
0x11b8: sub       sp, sp, #0x54 [54d04de2]
0x11bc: mov       r5, r1 [0150a0e1]
0x11c0: sub       r1, fp, #0x2c [2c104be2]
0x11c4: mov       r6, r0 [0060a0e1]
0x11c8: mov       r4, r2 [0240a0e1]
0x11cc: mov       r7, #0 [0070a0e3]
0x11d0: ldr       r0, [pc, #0x1ac] [ac019fe5]
0x11d4: str       r7, [r1, #-4]! [047021e5]
0x11d8: mov       r2, #4 [0420a0e3]
0x11dc: mov       sl, r3 [03a0a0e1]
0x11e0: bl        #0x11e0 [feffffeb] ; reloc=Backup_nread/type28
0x11e4: subs      r8, r0, #0 [008050e2]
0x11e8: bgt       #0x1210 [080000ca]
0x11ec: mov       r3, r8 [0830a0e1]
0x11f0: mov       r0, #0x81 [8100a0e3]
0x11f4: ldr       r1, [pc, #0x18c] [8c119fe5]
0x11f8: mov       r2, r7 [0720a0e1]
0x11fc: str       r7, [sp] [00708de5]
0x1200: mvn       r8, #0x7e [7e80e0e3]
0x1204: str       r7, [sp, #4] [04708de5]
0x1208: bl        #0x1208 [feffffeb] ; reloc=backup_logrec/type28
0x120c: b         #0x1378 [590000ea]
0x1210: ldr       r3, [fp, #-0x30] [30301be5]
0x1214: cmp       r6, r3 [030056e1]
0x1218: bls       #0x123c [0700009a]
0x121c: stm       sp, {r3, r7} [88008de8]
0x1220: mov       r0, #0x81 [8100a0e3]
0x1224: ldr       r1, [pc, #0x15c] [5c119fe5]
0x1228: mov       r2, #1 [0120a0e3]
0x122c: mov       r3, r6 [0630a0e1]
0x1230: mvn       r8, #6 [0680e0e3]
0x1234: bl        #0x1234 [feffffeb] ; reloc=backup_logrec/type28
0x1238: b         #0x1378 [4e0000ea]
0x123c: add       r3, r3, #1 [013083e2]
0x1240: str       r3, [fp, #-0x30] [30300be5]
0x1244: ldr       r3, [pc, #0x140] [40319fe5]
0x1248: ubfx      r2, r5, #0x10, #8 [5528e7e7]
0x124c: mov       r7, #0x1c [1c70a0e3]
0x1250: mla       r7, r7, r2, r3 [973227e0]
0x1254: mov       r0, r7 [0700a0e1]
0x1258: bl        #0x1258 [feffffeb] ; reloc=rt_down_read/type28
0x125c: mov       r0, r5 [0500a0e1]
0x1260: bl        #0x1260 [feffffeb] ; reloc=Data_SearchId/type28
0x1264: subs      sb, r0, #0 [009050e2]
0x1268: beq       #0x1370 [4000000a]
0x126c: bl        #0x126c [feffffeb] ; reloc=Data_GetAttr/type28
0x1270: ands      r3, r0, #0x80 [803010e2]
0x1274: bne       #0x1298 [0700001a]
0x1278: stm       sp, {r0, r3} [09008de8]
0x127c: mov       r2, #2 [0220a0e3]
0x1280: mov       r0, #0x81 [8100a0e3]
0x1284: ldr       r1, [pc, #0xfc] [fc109fe5]
0x1288: mov       r3, r5 [0530a0e1]
0x128c: mvn       r8, #2 [0280e0e3]
0x1290: bl        #0x1290 [feffffeb] ; reloc=backup_logrec/type28
0x1294: b         #0x1370 [350000ea]
0x1298: mov       r0, sb [0900a0e1]
0x129c: bl        #0x129c [feffffeb] ; reloc=Data_GetSize/type28
0x12a0: cmp       r0, sl [0a0050e1]
0x12a4: mov       r8, r0 [0080a0e1]
0x12a8: ble       #0x12bc [030000da]
0x12ac: mov       r1, r5 [0510a0e1]
0x12b0: sub       r0, fp, #0x70 [70004be2]
0x12b4: bl        #0x888 [73fdffeb]
0x12b8: bl        #0x8ac [7bfdffeb]
0x12bc: ldr       sl, [fp, #-0x30] [30a01be5]
0x12c0: cmp       r8, sl [0a0058e1]
0x12c4: blo       #0x12dc [0400003a]
0x12c8: mov       r0, r8 [0800a0e1]
0x12cc: mov       r1, sl [0a10a0e1]
0x12d0: bl        #0x12d0 [feffffeb] ; reloc=__aeabi_uidivmod/type28
0x12d4: cmp       r1, #0 [000051e3]
0x12d8: beq       #0x12fc [0700000a]
0x12dc: mov       r0, #0x81 [8100a0e3]
0x12e0: ldr       r1, [pc, #0xa0] [a0109fe5]
0x12e4: mov       r2, #3 [0320a0e3]
0x12e8: mov       r3, r5 [0530a0e1]
0x12ec: stm       sp, {r8, sl} [00058de8]
0x12f0: bl        #0x12f0 [feffffeb] ; reloc=backup_logrec/type28
0x12f4: mvn       r8, #0 [0080e0e3]
0x12f8: b         #0x1370 [1c0000ea]
0x12fc: mov       r0, r8 [0800a0e1]
0x1300: mov       r1, sl [0a10a0e1]
0x1304: bl        #0x1304 [feffffeb] ; reloc=__aeabi_uidiv/type28
0x1308: cmp       r4, #0x3f000000 [3f0454e3]
0x130c: mov       r8, r0 [0080a0e1]
0x1310: bhs       #0x1358 [1000002a]
0x1314: mov       r0, sb [0900a0e1]
0x1318: bl        #0x1318 [feffffeb] ; reloc=Data_GetDataPt/type28
0x131c: mov       r2, sp [0d20a0e1]
0x1320: bic       r3, r2, #0x1fc0 [7f3dc2e3]
0x1324: bic       r3, r3, #0x3f [3f30c3e3]
0x1328: ldr       r3, [r3, #8] [083093e5]
0x132c: adds      r2, r4, r8 [082094e0]
0x1330: sbcslo    r2, r2, r3 [0320d230]
0x1334: movlo     r3, #0 [0030a033]
0x1338: cmp       r3, #0 [000053e3]
0x133c: mov       r1, r0 [0010a0e1]
0x1340: bne       #0x1370 [0a00001a]
0x1344: mov       r0, r4 [0400a0e1]
0x1348: mov       r2, r8 [0820a0e1]
0x134c: mla       r1, r6, r8, r1 [961821e0]
0x1350: bl        #0x1350 [feffffeb] ; reloc=__copy_to_user/type28
0x1354: b         #0x1370 [050000ea]
0x1358: mov       r0, sb [0900a0e1]
0x135c: bl        #0x135c [feffffeb] ; reloc=Data_GetDataPt/type28
0x1360: mov       r2, r8 [0820a0e1]
0x1364: mla       r1, r6, r8, r0 [960821e0]
0x1368: mov       r0, r4 [0400a0e1]
0x136c: bl        #0x136c [feffffeb] ; reloc=memcpy/type28
0x1370: mov       r0, r7 [0700a0e1]
0x1374: bl        #0x1374 [feffffeb] ; reloc=rt_up_read/type28
0x1378: mov       r0, r8 [0800a0e1]
0x137c: sub       sp, fp, #0x28 [28d04be2]
0x1380: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x1384: eorseq    r0, lr, ip [0c003e00]
0x1388: andeq     r0, r0, r2, asr #4 [42020000] ; reloc=(unnamed)/type2
0x138c: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_read_multi at 0x1390 (260 bytes, ARM)

Calls:
- 0x13d4 -> 0x13d4 (rt_down_read/type28).
- 0x13f8 -> 0x13f8 (rt_up_read/type28).
- 0x1414 -> 0x1414 (rt_down_read/type28).
- 0x1428 -> 0x92c (no relocation).
- 0x1450 -> 0x1450 (backup_logrec/type28).
- 0x147c -> 0x147c (rt_up_read/type28).

Literal references:
- 0x13bc -> 0x148c; word 00000000; backup_rwlock/type2.
- 0x13e4 -> 0x148c; word 00000000; backup_rwlock/type2.
- 0x1448 -> 0x1490; word 0000025c; (unnamed)/type2.
- 0x146c -> 0x148c; word 00000000; backup_rwlock/type2.

~~~asm
0x1390: mov       ip, sp [0dc0a0e1]
0x1394: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x1398: sub       fp, ip, #4 [04b04ce2]
0x139c: sub       sp, sp, #0x14 [14d04de2]
0x13a0: ldr       r4, [r0] [004090e5]
0x13a4: mov       r5, r0 [0050a0e1]
0x13a8: mov       r8, r1 [0180a0e1]
0x13ac: cmp       r4, #0 [000054e3]
0x13b0: moveq     r0, r4 [0400a001]
0x13b4: beq       #0x1484 [3200000a]
0x13b8: lsr       r0, r4, #0x10 [2408a0e1]
0x13bc: ldr       r3, [pc, #0xc8] [c8309fe5]
0x13c0: mov       r2, #0x1c [1c20a0e3]
0x13c4: mov       r6, #0 [0060a0e3]
0x13c8: uxth      r7, r0 [7070ffe6]
0x13cc: and       r0, r0, #0xff [ff0000e2]
0x13d0: mla       r0, r2, r0, r3 [923020e0]
0x13d4: bl        #0x13d4 [feffffeb] ; reloc=rt_down_read/type28
0x13d8: b         #0x145c [1f0000ea]
0x13dc: cmp       r7, r3, lsr #16 [230857e1]
0x13e0: beq       #0x1418 [0c00000a]
0x13e4: ldr       sb, [pc, #0xa0] [a0909fe5]
0x13e8: mov       r3, #0x1c [1c30a0e3]
0x13ec: ubfx      r0, r4, #0x10, #8 [5408e7e7]
0x13f0: str       r3, [fp, #-0x30] [30300be5]
0x13f4: mla       r0, r3, r0, sb [939020e0]
0x13f8: bl        #0x13f8 [feffffeb] ; reloc=rt_up_read/type28
0x13fc: ldr       r4, [r5, #-4] [044015e5]
0x1400: ldr       r3, [fp, #-0x30] [30301be5]
0x1404: lsr       r0, r4, #0x10 [2408a0e1]
0x1408: uxth      r7, r0 [7070ffe6]
0x140c: and       r0, r0, #0xff [ff0000e2]
0x1410: mla       r0, r3, r0, sb [939020e0]
0x1414: bl        #0x1414 [feffffeb] ; reloc=rt_down_read/type28
0x1418: mov       r2, #0 [0020a0e3]
0x141c: ldr       r0, [r5, #-4] [040015e5]
0x1420: ldr       r1, [r8], #4 [041098e4]
0x1424: mov       r3, r2 [0230a0e1]
0x1428: bl        #0x92c [3ffdffeb]
0x142c: cmp       r0, #0 [000050e3]
0x1430: bgt       #0x1458 [080000ca]
0x1434: mov       r2, #0 [0020a0e3]
0x1438: mov       r0, #0x81 [8100a0e3]
0x143c: str       r2, [sp] [00208de5]
0x1440: mvn       r6, #0 [0060e0e3]
0x1444: str       r2, [sp, #4] [04208de5]
0x1448: ldr       r1, [pc, #0x40] [40109fe5]
0x144c: ldr       r3, [sl] [00309ae5]
0x1450: bl        #0x1450 [feffffeb] ; reloc=backup_logrec/type28
0x1454: b         #0x146c [040000ea]
0x1458: add       r6, r6, #1 [016086e2]
0x145c: mov       sl, r5 [05a0a0e1]
0x1460: ldr       r3, [r5], #4 [043095e4]
0x1464: cmp       r3, #0 [000053e3]
0x1468: bne       #0x13dc [dbffff1a]
0x146c: ldr       r3, [pc, #0x18] [18309fe5]
0x1470: ubfx      r4, r4, #0x10, #8 [5448e7e7]
0x1474: mov       r0, #0x1c [1c00a0e3]
0x1478: mla       r0, r0, r4, r3 [903420e0]
0x147c: bl        #0x147c [feffffeb] ; reloc=rt_up_read/type28
0x1480: mov       r0, r6 [0600a0e1]
0x1484: sub       sp, fp, #0x28 [28d04be2]
0x1488: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x148c: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
0x1490: andeq     r0, r0, ip, asr r2 [5c020000] ; reloc=(unnamed)/type2
~~~

#### Backup_nread_multi at 0x1494 (300 bytes, ARM)

Calls:
- 0x14e0 -> 0x14e0 (rt_down_read/type28).
- 0x1508 -> 0x1508 (rt_up_read/type28).
- 0x1528 -> 0x1528 (rt_down_read/type28).
- 0x1540 -> 0x92c (no relocation).
- 0x156c -> 0x156c (backup_logrec/type28).
- 0x15a8 -> 0x15a8 (rt_up_read/type28).

Literal references:
- 0x14c4 -> 0x15b8; word 00000000; backup_rwlock/type2.
- 0x14f0 -> 0x15b8; word 00000000; backup_rwlock/type2.
- 0x1564 -> 0x15bc; word 0000026e; (unnamed)/type2.
- 0x1598 -> 0x15b8; word 00000000; backup_rwlock/type2.

~~~asm
0x1494: mov       ip, sp [0dc0a0e1]
0x1498: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x149c: sub       fp, ip, #4 [04b04ce2]
0x14a0: sub       sp, sp, #0x1c [1cd04de2]
0x14a4: ldr       r5, [r0] [005090e5]
0x14a8: mov       r6, r0 [0060a0e1]
0x14ac: mov       sb, r1 [0190a0e1]
0x14b0: mov       r8, r2 [0280a0e1]
0x14b4: cmp       r5, #0 [000055e3]
0x14b8: moveq     r0, r5 [0500a001]
0x14bc: beq       #0x15b0 [3b00000a]
0x14c0: lsr       r0, r5, #0x10 [2508a0e1]
0x14c4: ldr       r3, [pc, #0xec] [ec309fe5]
0x14c8: mov       r2, #0x1c [1c20a0e3]
0x14cc: mov       r4, #0 [0040a0e3]
0x14d0: uxth      sl, r0 [70a0ffe6]
0x14d4: and       r0, r0, #0xff [ff0000e2]
0x14d8: mov       r7, r4 [0470a0e1]
0x14dc: mla       r0, r2, r0, r3 [923020e0]
0x14e0: bl        #0x14e0 [feffffeb] ; reloc=rt_down_read/type28
0x14e4: b         #0x1578 [230000ea]
0x14e8: cmp       sl, r3, lsr #16 [23085ae1]
0x14ec: beq       #0x152c [0e00000a]
0x14f0: ldr       r3, [pc, #0xc0] [c0309fe5]
0x14f4: mov       r2, #0x1c [1c20a0e3]
0x14f8: ubfx      r0, r5, #0x10, #8 [5508e7e7]
0x14fc: str       r2, [fp, #-0x34] [34200be5]
0x1500: mla       r0, r2, r0, r3 [923020e0]
0x1504: str       r3, [fp, #-0x38] [38300be5]
0x1508: bl        #0x1508 [feffffeb] ; reloc=rt_up_read/type28
0x150c: ldr       r5, [r6, r4] [045096e7]
0x1510: ldr       r2, [fp, #-0x34] [34201be5]
0x1514: ldr       r3, [fp, #-0x38] [38301be5]
0x1518: lsr       r0, r5, #0x10 [2508a0e1]
0x151c: uxth      sl, r0 [70a0ffe6]
0x1520: and       r0, r0, #0xff [ff0000e2]
0x1524: mla       r0, r2, r0, r3 [923020e0]
0x1528: bl        #0x1528 [feffffeb] ; reloc=rt_down_read/type28
0x152c: ldr       r0, [r6, r4] [040096e7]
0x1530: mov       r3, #1 [0130a0e3]
0x1534: ldr       r1, [sb, r4] [041099e7]
0x1538: ldr       r2, [r8, r4] [042098e7]
0x153c: add       r4, r4, #4 [044084e2]
0x1540: bl        #0x92c [f9fcffeb]
0x1544: cmp       r0, #0 [000050e3]
0x1548: bgt       #0x1574 [090000ca]
0x154c: ldr       ip, [fp, #-0x30] [30c01be5]
0x1550: mov       r2, #0 [0020a0e3]
0x1554: mov       r0, #0x81 [8100a0e3]
0x1558: str       r2, [sp] [00208de5]
0x155c: str       r2, [sp, #4] [04208de5]
0x1560: mvn       r7, #0 [0070e0e3]
0x1564: ldr       r1, [pc, #0x50] [50109fe5]
0x1568: ldr       r3, [ip] [00309ce5]
0x156c: bl        #0x156c [feffffeb] ; reloc=backup_logrec/type28
0x1570: b         #0x1598 [080000ea]
0x1574: add       r7, r7, #1 [017087e2]
0x1578: add       r3, r6, r4 [043086e0]
0x157c: str       r3, [fp, #-0x30] [30300be5]
0x1580: ldr       r3, [r6, r4] [043096e7]
0x1584: cmp       r3, #0 [000053e3]
0x1588: beq       #0x1598 [0200000a]
0x158c: ldr       r2, [r8, r4] [042098e7]
0x1590: cmp       r2, #0 [000052e3]
0x1594: bne       #0x14e8 [d3ffff1a]
0x1598: ldr       r3, [pc, #0x18] [18309fe5]
0x159c: ubfx      r5, r5, #0x10, #8 [5558e7e7]
0x15a0: mov       r0, #0x1c [1c00a0e3]
0x15a4: mla       r0, r0, r5, r3 [903520e0]
0x15a8: bl        #0x15a8 [feffffeb] ; reloc=rt_up_read/type28
0x15ac: mov       r0, r7 [0700a0e1]
0x15b0: sub       sp, fp, #0x28 [28d04be2]
0x15b4: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x15b8: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
0x15bc: andeq     r0, r0, lr, ror #4 [6e020000] ; reloc=(unnamed)/type2
~~~

#### Backup_write at 0x15c0 (24 bytes, ARM)

Calls:
- 0x15d0 -> 0x5ec (no relocation).

Literal references:
- None decoded.

~~~asm
0x15c0: mov       ip, sp [0dc0a0e1]
0x15c4: push      {fp, ip, lr, pc} [00d82de9]
0x15c8: sub       fp, ip, #4 [04b04ce2]
0x15cc: mov       r3, #0 [0030a0e3]
0x15d0: bl        #0x5ec [05fcffeb]
0x15d4: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### Backup_write_vsize at 0x15d8 (20 bytes, ARM)

Calls:
- 0x15e4 -> 0x5ec (no relocation).

Literal references:
- None decoded.

~~~asm
0x15d8: mov       ip, sp [0dc0a0e1]
0x15dc: push      {fp, ip, lr, pc} [00d82de9]
0x15e0: sub       fp, ip, #4 [04b04ce2]
0x15e4: bl        #0x5ec [00fcffeb]
0x15e8: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### Backup_write_setting_attr at 0x15ec (664 bytes, ARM)

Calls:
- 0x1618 -> 0x1618 (Data_GetHeader/type28).
- 0x1628 -> 0x1628 (Backup_read/type28).
- 0x1650 -> 0x1650 (backup_logrec/type28).
- 0x167c -> 0x167c (backup_logrec/type28).
- 0x16ac -> 0x16ac (backup_logrec/type28).
- 0x16c8 -> 0x16c8 (rt_down_write/type28).
- 0x16d0 -> 0x16d0 (Data_SearchId/type28).
- 0x16dc -> 0x16dc (Data_GetAttr/type28).
- 0x16fc -> 0x16fc (Data_GetID1/type28).
- 0x170c -> 0x170c (rt_up_write/type28).
- 0x1714 -> 0x1714 (Data_GetID1/type28).
- 0x1734 -> 0x1734 (backup_logrec/type28).
- 0x1740 -> 0x1740 (Data_GetVmaxSize/type28).
- 0x1750 -> 0x1750 (rt_up_write/type28).
- 0x1764 -> 0x1764 (Data_GetSize/type28).
- 0x177c -> 0x177c (__aeabi_uidivmod/type28).
- 0x178c -> 0x178c (rt_up_write/type28).
- 0x17b0 -> 0x17b0 (backup_logrec/type28).
- 0x17c0 -> 0x17c0 (__aeabi_uidiv/type28).
- 0x17d8 -> 0x17d8 (Data_GetDataPt/type28).
- 0x180c -> 0x180c (__copy_from_user/type28).
- 0x1820 -> 0x1820 (__memzero/type28).
- 0x182c -> 0x182c (Data_GetDataPt/type28).
- 0x183c -> 0x183c (memcpy/type28).
- 0x184c -> 0x184c (rt_up_write/type28).
- 0x1868 -> 0x1868 (backup_sharedcb_send_msg/type28).

Literal references:
- 0x1624 -> 0x1878; word 003e000c; no relocation.
- 0x163c -> 0x187c; word 00000281; (unnamed)/type2.
- 0x166c -> 0x187c; word 00000281; (unnamed)/type2.
- 0x1698 -> 0x187c; word 00000281; (unnamed)/type2.
- 0x16b4 -> 0x1880; word 00000000; backup_rwlock/type2.
- 0x1718 -> 0x187c; word 00000281; (unnamed)/type2.
- 0x17a0 -> 0x187c; word 00000281; (unnamed)/type2.

~~~asm
0x15ec: mov       ip, sp [0dc0a0e1]
0x15f0: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x15f4: sub       fp, ip, #4 [04b04ce2]
0x15f8: sub       sp, sp, #0x1c [1cd04de2]
0x15fc: sub       r7, fp, #0x2c [2c704be2]
0x1600: mov       sb, #0 [0090a0e3]
0x1604: mov       r6, r1 [0160a0e1]
0x1608: mov       r4, r2 [0240a0e1]
0x160c: str       sb, [r7, #-4]! [049027e5]
0x1610: mov       r8, r3 [0380a0e1]
0x1614: mov       r5, r0 [0050a0e1]
0x1618: bl        #0x1618 [feffffeb] ; reloc=Data_GetHeader/type28
0x161c: mov       r1, r7 [0710a0e1]
0x1620: mov       sl, r0 [00a0a0e1]
0x1624: ldr       r0, [pc, #0x24c] [4c029fe5]
0x1628: bl        #0x1628 [feffffeb] ; reloc=Backup_read/type28
0x162c: subs      r7, r0, #0 [007050e2]
0x1630: bgt       #0x1658 [080000ca]
0x1634: mov       r3, r7 [0730a0e1]
0x1638: mov       r0, #0x81 [8100a0e3]
0x163c: ldr       r1, [pc, #0x238] [38129fe5]
0x1640: mov       r2, sb [0920a0e1]
0x1644: str       sb, [sp] [00908de5]
0x1648: mvn       r7, #0x7e [7e70e0e3]
0x164c: str       sb, [sp, #4] [04908de5]
0x1650: bl        #0x1650 [feffffeb] ; reloc=backup_logrec/type28
0x1654: b         #0x186c [840000ea]
0x1658: ldr       r3, [fp, #-0x30] [30301be5]
0x165c: cmp       r5, r3 [030055e1]
0x1660: bls       #0x1684 [0700009a]
0x1664: stm       sp, {r3, sb} [08028de8]
0x1668: mov       r0, #0x81 [8100a0e3]
0x166c: ldr       r1, [pc, #0x208] [08129fe5]
0x1670: mov       r2, #1 [0120a0e3]
0x1674: mov       r3, r5 [0530a0e1]
0x1678: mvn       r7, #6 [0670e0e3]
0x167c: bl        #0x167c [feffffeb] ; reloc=backup_logrec/type28
0x1680: b         #0x186c [790000ea]
0x1684: cmp       r6, r4, lsr #16 [240856e1]
0x1688: add       r3, r3, #1 [013083e2]
0x168c: str       r3, [fp, #-0x30] [30300be5]
0x1690: beq       #0x16b4 [0700000a]
0x1694: mov       r0, #0x81 [8100a0e3]
0x1698: ldr       r1, [pc, #0x1dc] [dc119fe5]
0x169c: mov       r2, #2 [0220a0e3]
0x16a0: mov       r3, r6 [0630a0e1]
0x16a4: stm       sp, {r4, sb} [10028de8]
0x16a8: mvn       r7, #3 [0370e0e3]
0x16ac: bl        #0x16ac [feffffeb] ; reloc=backup_logrec/type28
0x16b0: b         #0x186c [6d0000ea]
0x16b4: ldr       r3, [pc, #0x1c4] [c4319fe5]
0x16b8: mov       r2, #0x1c [1c20a0e3]
0x16bc: and       r6, r6, #0xff [ff6006e2]
0x16c0: mla       r6, r2, r6, r3 [923626e0]
0x16c4: mov       r0, r6 [0600a0e1]
0x16c8: bl        #0x16c8 [feffffeb] ; reloc=rt_down_write/type28
0x16cc: mov       r0, r4 [0400a0e1]
0x16d0: bl        #0x16d0 [feffffeb] ; reloc=Data_SearchId/type28
0x16d4: subs      sb, r0, #0 [009050e2]
0x16d8: beq       #0x1844 [5900000a]
0x16dc: bl        #0x16dc [feffffeb] ; reloc=Data_GetAttr/type28
0x16e0: tst       r0, #0x80 [800010e3]
0x16e4: mov       r7, r0 [0070a0e1]
0x16e8: str       r0, [fp, #-0x38] [38000be5]
0x16ec: beq       #0x1708 [0500000a]
0x16f0: tst       r0, #1 [010010e3]
0x16f4: beq       #0x173c [1000000a]
0x16f8: mov       r0, sl [0a00a0e1]
0x16fc: bl        #0x16fc [feffffeb] ; reloc=Data_GetID1/type28
0x1700: cmp       r0, #1 [010050e3]
0x1704: bne       #0x173c [0c00001a]
0x1708: mov       r0, r6 [0600a0e1]
0x170c: bl        #0x170c [feffffeb] ; reloc=rt_up_write/type28
0x1710: mov       r0, sl [0a00a0e1]
0x1714: bl        #0x1714 [feffffeb] ; reloc=Data_GetID1/type28
0x1718: ldr       r1, [pc, #0x15c] [5c119fe5]
0x171c: mov       r2, #3 [0320a0e3]
0x1720: mov       r3, r4 [0430a0e1]
0x1724: str       r7, [sp] [00708de5]
0x1728: mvn       r7, #2 [0270e0e3]
0x172c: str       r0, [sp, #4] [04008de5]
0x1730: mov       r0, #0x81 [8100a0e3]
0x1734: bl        #0x1734 [feffffeb] ; reloc=backup_logrec/type28
0x1738: b         #0x186c [4b0000ea]
0x173c: mov       r0, sb [0900a0e1]
0x1740: bl        #0x1740 [feffffeb] ; reloc=Data_GetVmaxSize/type28
0x1744: subs      r7, r0, #0 [007050e2]
0x1748: beq       #0x1760 [0400000a]
0x174c: mov       r0, r6 [0600a0e1]
0x1750: bl        #0x1750 [feffffeb] ; reloc=rt_up_write/type28
0x1754: str       r7, [sp] [00708de5]
0x1758: mov       r3, #0 [0030a0e3]
0x175c: b         #0x1798 [0d0000ea]
0x1760: mov       r0, sb [0900a0e1]
0x1764: bl        #0x1764 [feffffeb] ; reloc=Data_GetSize/type28
0x1768: ldr       r7, [fp, #-0x30] [30701be5]
0x176c: cmp       r0, r7 [070050e1]
0x1770: mov       sl, r0 [00a0a0e1]
0x1774: blo       #0x1788 [0300003a]
0x1778: mov       r1, r7 [0710a0e1]
0x177c: bl        #0x177c [feffffeb] ; reloc=__aeabi_uidivmod/type28
0x1780: cmp       r1, #0 [000051e3]
0x1784: beq       #0x17b8 [0b00000a]
0x1788: mov       r0, r6 [0600a0e1]
0x178c: bl        #0x178c [feffffeb] ; reloc=rt_up_write/type28
0x1790: ldr       r3, [fp, #-0x30] [30301be5]
0x1794: str       sl, [sp] [00a08de5]
0x1798: str       r3, [sp, #4] [04308de5]
0x179c: mov       r0, #0x81 [8100a0e3]
0x17a0: ldr       r1, [pc, #0xd4] [d4109fe5]
0x17a4: mov       r2, #4 [0420a0e3]
0x17a8: mov       r3, r4 [0430a0e1]
0x17ac: mvn       r7, #0 [0070e0e3]
0x17b0: bl        #0x17b0 [feffffeb] ; reloc=backup_logrec/type28
0x17b4: b         #0x186c [2c0000ea]
0x17b8: mov       r1, r7 [0710a0e1]
0x17bc: mov       r0, sl [0a00a0e1]
0x17c0: bl        #0x17c0 [feffffeb] ; reloc=__aeabi_uidiv/type28
0x17c4: cmp       r8, #0x3f000000 [3f0458e3]
0x17c8: mov       r7, r0 [0070a0e1]
0x17cc: mul       r5, r5, r0 [950005e0]
0x17d0: bhs       #0x1828 [1400002a]
0x17d4: mov       r0, sb [0900a0e1]
0x17d8: bl        #0x17d8 [feffffeb] ; reloc=Data_GetDataPt/type28
0x17dc: mov       r2, sp [0d20a0e1]
0x17e0: bic       r3, r2, #0x1fc0 [7f3dc2e3]
0x17e4: bic       r3, r3, #0x3f [3f30c3e3]
0x17e8: ldr       r3, [r3, #8] [083093e5]
0x17ec: adds      r2, r8, r7 [072098e0]
0x17f0: sbcslo    r2, r2, r3 [0320d230]
0x17f4: movlo     r3, #0 [0030a033]
0x17f8: cmp       r3, #0 [000053e3]
0x17fc: add       r0, r0, r5 [050080e0]
0x1800: bne       #0x1814 [0300001a]
0x1804: mov       r1, r8 [0810a0e1]
0x1808: mov       r2, r7 [0720a0e1]
0x180c: bl        #0x180c [feffffeb] ; reloc=__copy_from_user/type28
0x1810: b         #0x1848 [0c0000ea]
0x1814: cmp       r7, #0 [000057e3]
0x1818: beq       #0x1848 [0a00000a]
0x181c: mov       r1, r7 [0710a0e1]
0x1820: bl        #0x1820 [feffffeb] ; reloc=__memzero/type28
0x1824: b         #0x1848 [070000ea]
0x1828: mov       r0, sb [0900a0e1]
0x182c: bl        #0x182c [feffffeb] ; reloc=Data_GetDataPt/type28
0x1830: mov       r1, r8 [0810a0e1]
0x1834: mov       r2, r7 [0720a0e1]
0x1838: add       r0, r0, r5 [050080e0]
0x183c: bl        #0x183c [feffffeb] ; reloc=memcpy/type28
0x1840: b         #0x1848 [000000ea]
0x1844: str       sb, [fp, #-0x38] [38900be5]
0x1848: mov       r0, r6 [0600a0e1]
0x184c: bl        #0x184c [feffffeb] ; reloc=rt_up_write/type28
0x1850: ldr       r3, [fp, #-0x38] [38301be5]
0x1854: tst       r3, #8 [080013e3]
0x1858: beq       #0x186c [0300000a]
0x185c: mov       r0, r4 [0400a0e1]
0x1860: mov       r1, r7 [0710a0e1]
0x1864: mov       r2, r8 [0820a0e1]
0x1868: bl        #0x1868 [feffffeb] ; reloc=backup_sharedcb_send_msg/type28
0x186c: mov       r0, r7 [0700a0e1]
0x1870: sub       sp, fp, #0x28 [28d04be2]
0x1874: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x1878: eorseq    r0, lr, ip [0c003e00]
0x187c: andeq     r0, r0, r1, lsl #5 [81020000] ; reloc=(unnamed)/type2
0x1880: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_write_multi at 0x1884 (252 bytes, ARM)

Calls:
- 0x18b8 -> 0x18b8 (rt_down_write/type28).
- 0x18e4 -> 0x18e4 (backup_logrec/type28).
- 0x18ec -> 0x224 (no relocation).
- 0x1918 -> 0x1918 (backup_logrec/type28).
- 0x1938 -> 0x1938 (rt_up_write/type28).
- 0x195c -> 0x5ec (no relocation).

Literal references:
- 0x1894 -> 0x1978; word 00000000; backup_rwlock/type2.
- 0x18d4 -> 0x197c; word 0000029b; (unnamed)/type2.
- 0x1910 -> 0x197c; word 0000029b; (unnamed)/type2.

~~~asm
0x1884: mov       ip, sp [0dc0a0e1]
0x1888: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x188c: sub       fp, ip, #4 [04b04ce2]
0x1890: sub       sp, sp, #0xc [0cd04de2]
0x1894: ldr       r3, [pc, #0xdc] [dc309fe5]
0x1898: mov       r8, r2 [0280a0e1]
0x189c: mov       r7, #0x1c [1c70a0e3]
0x18a0: uxtb      r2, r0 [7020efe6]
0x18a4: mov       r6, r1 [0160a0e1]
0x18a8: mov       r4, r0 [0040a0e1]
0x18ac: mla       r7, r7, r2, r3 [973227e0]
0x18b0: mov       sb, r6 [0690a0e1]
0x18b4: mov       r0, r7 [0700a0e1]
0x18b8: bl        #0x18b8 [feffffeb] ; reloc=rt_down_write/type28
0x18bc: b         #0x1920 [170000ea]
0x18c0: cmp       r4, r0, lsr #16 [200854e1]
0x18c4: beq       #0x18ec [0800000a]
0x18c8: str       r0, [sp] [00008de5]
0x18cc: mov       r2, #0 [0020a0e3]
0x18d0: mov       r0, #0x81 [8100a0e3]
0x18d4: ldr       r1, [pc, #0xa0] [a0109fe5]
0x18d8: mov       r3, r4 [0430a0e1]
0x18dc: str       r2, [sp, #4] [04208de5]
0x18e0: mvn       r5, #3 [0350e0e3]
0x18e4: bl        #0x18e4 [feffffeb] ; reloc=backup_logrec/type28
0x18e8: b         #0x1934 [110000ea]
0x18ec: bl        #0x224 [4cfaffeb]
0x18f0: cmp       r0, #0 [000050e3]
0x18f4: bgt       #0x1920 [090000ca]
0x18f8: mov       r3, #0 [0030a0e3]
0x18fc: mov       r0, #0x81 [8100a0e3]
0x1900: str       r3, [sp] [00308de5]
0x1904: mov       r2, #1 [0120a0e3]
0x1908: str       r3, [sp, #4] [04308de5]
0x190c: mvn       r5, #0 [0050e0e3]
0x1910: ldr       r1, [pc, #0x64] [64109fe5]
0x1914: ldr       r3, [sl] [00309ae5]
0x1918: bl        #0x1918 [feffffeb] ; reloc=backup_logrec/type28
0x191c: b         #0x1934 [040000ea]
0x1920: mov       sl, sb [09a0a0e1]
0x1924: ldr       r0, [sb], #4 [040099e4]
0x1928: cmp       r0, #0 [000050e3]
0x192c: bne       #0x18c0 [e3ffff1a]
0x1930: mov       r5, r0 [0050a0e1]
0x1934: mov       r0, r7 [0700a0e1]
0x1938: bl        #0x1938 [feffffeb] ; reloc=rt_up_write/type28
0x193c: cmp       r5, #0 [000055e3]
0x1940: moveq     r7, r8 [0870a001]
0x1944: beq       #0x1960 [0500000a]
0x1948: b         #0x196c [070000ea]
0x194c: mov       r0, r4 [0400a0e1]
0x1950: ldr       r2, [r7], #4 [042097e4]
0x1954: mov       r3, #0 [0030a0e3]
0x1958: add       r5, r5, #1 [015085e2]
0x195c: bl        #0x5ec [22fbffeb]
0x1960: ldr       r1, [r6], #4 [041096e4]
0x1964: cmp       r1, #0 [000051e3]
0x1968: bne       #0x194c [f7ffff1a]
0x196c: mov       r0, r5 [0500a0e1]
0x1970: sub       sp, fp, #0x28 [28d04be2]
0x1974: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x1978: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
0x197c: muleq     r0, fp, r2 [9b020000] ; reloc=(unnamed)/type2
~~~

#### Backup_sync_subsystem at 0x1980 (412 bytes, ARM)

Calls:
- 0x19ac -> 0x19ac (backup_senser_malloc/type28).
- 0x19cc -> 0x19cc (backup_logrec/type28).
- 0x19d4 -> 0x19d4 (arch_phys_to_cache/type28).
- 0x19e0 -> 0x19e0 (backupfile_get_filename/type28).
- 0x19ec -> 0x19ec (backupfile_load_file/type28).
- 0x1a0c -> 0x1a0c (backup_logrec/type28).
- 0x1a1c -> 0x1a1c (Overwrite_Data_init/type28).
- 0x1a24 -> 0x1a24 (Overwrite_Data_GetSidTable/type28).
- 0x1a3c -> 0x1a3c (rt_down_read/type28).
- 0x1a58 -> 0x1a58 (Overwrite_Data_SearchId/type28).
- 0x1a68 -> 0x1a68 (Data_SearchId/type28).
- 0x1a84 -> 0x1a84 (Overwrite_Data_GetSize/type28).
- 0x1a90 -> 0x1a90 (Data_GetSize/type28).
- 0x1aa4 -> 0x1aa4 (Overwrite_Data_GetDataPt/type28).
- 0x1ab4 -> 0x1ab4 (Data_GetDataPt/type28).
- 0x1ac8 -> 0x1ac8 (memcpy/type28).
- 0x1ae8 -> 0x1ae8 (rt_up_read/type28).
- 0x1afc -> 0x1afc (backupfile_save_file/type28).
- 0x1b04 -> 0x1b04 (backup_senser_free/type28).

Literal references:
- 0x19bc -> 0x1b10; word 000002ae; (unnamed)/type2.
- 0x19fc -> 0x1b10; word 000002ae; (unnamed)/type2.
- 0x1a28 -> 0x1b14; word 00000000; backup_rwlock/type2.
- 0x1aec -> 0x1b18; word 00000000; Backup_bin_size/type2.

~~~asm
0x1980: mov       ip, sp [0dc0a0e1]
0x1984: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x1988: sub       fp, ip, #4 [04b04ce2]
0x198c: sub       sp, sp, #0x2c [2cd04de2]
0x1990: mov       r1, #0x100000 [0116a0e3]
0x1994: mov       sl, r0 [00a0a0e1]
0x1998: sub       r0, fp, #0x40 [40004be2]
0x199c: mov       r4, #0 [0040a0e3]
0x19a0: str       r4, [fp, #-0x30] [30400be5]
0x19a4: str       r4, [fp, #-0x40] [40400be5]
0x19a8: str       r4, [fp, #-0x34] [34400be5]
0x19ac: bl        #0x19ac [feffffeb] ; reloc=backup_senser_malloc/type28
0x19b0: subs      r2, r0, #0 [002050e2]
0x19b4: bne       #0x19d4 [0600001a]
0x19b8: add       r0, r0, #0x81 [810080e2]
0x19bc: ldr       r1, [pc, #0x14c] [4c119fe5]
0x19c0: mov       r3, r2 [0230a0e1]
0x19c4: str       r2, [sp] [00208de5]
0x19c8: str       r2, [sp, #4] [04208de5]
0x19cc: bl        #0x19cc [feffffeb] ; reloc=backup_logrec/type28
0x19d0: b         #0x1b08 [4c0000ea]
0x19d4: bl        #0x19d4 [feffffeb] ; reloc=arch_phys_to_cache/type28
0x19d8: mov       r5, r0 [0050a0e1]
0x19dc: mov       r0, r4 [0400a0e1]
0x19e0: bl        #0x19e0 [feffffeb] ; reloc=backupfile_get_filename/type28
0x19e4: sub       r1, fp, #0x30 [30104be2]
0x19e8: mov       r2, r5 [0520a0e1]
0x19ec: bl        #0x19ec [feffffeb] ; reloc=backupfile_load_file/type28
0x19f0: subs      r3, r0, #0 [003050e2]
0x19f4: bne       #0x1a14 [0600001a]
0x19f8: add       r0, r0, #0x81 [810080e2]
0x19fc: ldr       r1, [pc, #0x10c] [0c119fe5]
0x1a00: mov       r2, #1 [0120a0e3]
0x1a04: str       r3, [sp] [00308de5]
0x1a08: str       r3, [sp, #4] [04308de5]
0x1a0c: bl        #0x1a0c [feffffeb] ; reloc=backup_logrec/type28
0x1a10: b         #0x1b00 [3a0000ea]
0x1a14: mov       r0, r5 [0500a0e1]
0x1a18: lsl       r8, sl, #0x10 [0a88a0e1]
0x1a1c: bl        #0x1a1c [feffffeb] ; reloc=Overwrite_Data_init/type28
0x1a20: mov       r6, #0x1c [1c60a0e3]
0x1a24: bl        #0x1a24 [feffffeb] ; reloc=Overwrite_Data_GetSidTable/type28
0x1a28: ldr       r3, [pc, #0xe4] [e4309fe5]
0x1a2c: ubfx      r2, r8, #0x10, #8 [5828e7e7]
0x1a30: mla       r6, r6, r2, r3 [963226e0]
0x1a34: mov       r7, r0 [0070a0e1]
0x1a38: mov       r0, r6 [0600a0e1]
0x1a3c: bl        #0x1a3c [feffffeb] ; reloc=rt_down_read/type28
0x1a40: mov       r3, #6 [0630a0e3]
0x1a44: mla       r7, r3, sl, r7 [937a27e0]
0x1a48: b         #0x1ad0 [200000ea]
0x1a4c: uxth      sl, r4 [74a0ffe6]
0x1a50: orr       sl, sl, r8 [08a08ae1]
0x1a54: mov       r0, sl [0a00a0e1]
0x1a58: bl        #0x1a58 [feffffeb] ; reloc=Overwrite_Data_SearchId/type28
0x1a5c: mov       r3, r0 [0030a0e1]
0x1a60: mov       r0, sl [0a00a0e1]
0x1a64: str       r3, [fp, #-0x48] [48300be5]
0x1a68: bl        #0x1a68 [feffffeb] ; reloc=Data_SearchId/type28
0x1a6c: ldr       r3, [fp, #-0x48] [48301be5]
0x1a70: cmp       r0, #0 [000050e3]
0x1a74: cmpne     r3, #0 [00005313]
0x1a78: mov       sb, r0 [0090a0e1]
0x1a7c: beq       #0x1acc [1200000a]
0x1a80: mov       r0, r3 [0300a0e1]
0x1a84: bl        #0x1a84 [feffffeb] ; reloc=Overwrite_Data_GetSize/type28
0x1a88: mov       sl, r0 [00a0a0e1]
0x1a8c: mov       r0, sb [0900a0e1]
0x1a90: bl        #0x1a90 [feffffeb] ; reloc=Data_GetSize/type28
0x1a94: ldr       r3, [fp, #-0x48] [48301be5]
0x1a98: cmp       sl, r0 [00005ae1]
0x1a9c: bne       #0x1acc [0a00001a]
0x1aa0: mov       r0, r3 [0300a0e1]
0x1aa4: bl        #0x1aa4 [feffffeb] ; reloc=Overwrite_Data_GetDataPt/type28
0x1aa8: mov       r3, r0 [0030a0e1]
0x1aac: mov       r0, sb [0900a0e1]
0x1ab0: str       r3, [fp, #-0x48] [48300be5]
0x1ab4: bl        #0x1ab4 [feffffeb] ; reloc=Data_GetDataPt/type28
0x1ab8: ldr       r3, [fp, #-0x48] [48301be5]
0x1abc: mov       r2, sl [0a20a0e1]
0x1ac0: mov       r1, r0 [0010a0e1]
0x1ac4: mov       r0, r3 [0300a0e1]
0x1ac8: bl        #0x1ac8 [feffffeb] ; reloc=memcpy/type28
0x1acc: add       r4, r4, #1 [014084e2]
0x1ad0: ldrb      r2, [r7, #1] [0120d7e5]
0x1ad4: ldrb      r3, [r7] [0030d7e5]
0x1ad8: orr       r3, r3, r2, lsl #8 [023483e1]
0x1adc: cmp       r4, r3 [030054e1]
0x1ae0: blt       #0x1a4c [d9ffffba]
0x1ae4: mov       r0, r6 [0600a0e1]
0x1ae8: bl        #0x1ae8 [feffffeb] ; reloc=rt_up_read/type28
0x1aec: ldr       r3, [pc, #0x24] [24309fe5]
0x1af0: mov       r0, #0x80 [8000a0e3]
0x1af4: mov       r1, r5 [0510a0e1]
0x1af8: ldr       r2, [r3] [002093e5]
0x1afc: bl        #0x1afc [feffffeb] ; reloc=backupfile_save_file/type28
0x1b00: sub       r0, fp, #0x40 [40004be2]
0x1b04: bl        #0x1b04 [feffffeb] ; reloc=backup_senser_free/type28
0x1b08: sub       sp, fp, #0x28 [28d04be2]
0x1b0c: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x1b10: andeq     r0, r0, lr, lsr #5 [ae020000] ; reloc=(unnamed)/type2
0x1b14: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
0x1b18: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_size/type2
~~~

#### Backup_sync_all at 0x1b1c (88 bytes, ARM)

Calls:
- 0x1b3c -> 0x1b3c (rt_down_read/type28).
- 0x1b48 -> 0x1b48 (backupfile_save/type28).
- 0x1b60 -> 0x1b60 (rt_up_read/type28).

Literal references:
- 0x1b2c -> 0x1b70; word 00000000; backup_rwlock/type2.
- 0x1b50 -> 0x1b70; word 00000000; backup_rwlock/type2.

~~~asm
0x1b1c: mov       ip, sp [0dc0a0e1]
0x1b20: push      {r3, r4, fp, ip, lr, pc} [18d82de9]
0x1b24: sub       fp, ip, #4 [04b04ce2]
0x1b28: mov       r4, #0 [0040a0e3]
0x1b2c: ldr       r3, [pc, #0x3c] [3c309fe5]
0x1b30: mov       r0, #0x1c [1c00a0e3]
0x1b34: mla       r0, r0, r4, r3 [903420e0]
0x1b38: add       r4, r4, #1 [014084e2]
0x1b3c: bl        #0x1b3c [feffffeb] ; reloc=rt_down_read/type28
0x1b40: cmp       r4, #0x100 [010c54e3]
0x1b44: bne       #0x1b2c [f8ffff1a]
0x1b48: bl        #0x1b48 [feffffeb] ; reloc=backupfile_save/type28
0x1b4c: mov       r4, #0 [0040a0e3]
0x1b50: ldr       r3, [pc, #0x18] [18309fe5]
0x1b54: mov       r0, #0x1c [1c00a0e3]
0x1b58: mla       r0, r0, r4, r3 [903420e0]
0x1b5c: add       r4, r4, #1 [014084e2]
0x1b60: bl        #0x1b60 [feffffeb] ; reloc=rt_up_read/type28
0x1b64: cmp       r4, #0x100 [010c54e3]
0x1b68: bne       #0x1b50 [f8ffff1a]
0x1b6c: ldm       sp, {r3, r4, fp, sp, pc} [18a89de8]
0x1b70: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_reset at 0x1b74 (184 bytes, ARM)

Calls:
- 0x1bac -> 0x1bac (backup_logrec/type28).
- 0x1bc8 -> 0x1bc8 (rt_down_write/type28).
- 0x1bd0 -> 0x1bd0 (Data_SearchId/type28).
- 0x1be4 -> 0x9f4 (no relocation).
- 0x1c0c -> 0x1c0c (backup_logrec/type28).
- 0x1c14 -> 0x1c14 (rt_up_write/type28).

Literal references:
- 0x1ba0 -> 0x1c24; word 000002c4; (unnamed)/type2.
- 0x1bb4 -> 0x1c28; word 00000000; backup_rwlock/type2.
- 0x1c00 -> 0x1c24; word 000002c4; (unnamed)/type2.

~~~asm
0x1b74: mov       ip, sp [0dc0a0e1]
0x1b78: push      {r4, r5, r6, fp, ip, lr, pc} [70d82de9]
0x1b7c: sub       fp, ip, #4 [04b04ce2]
0x1b80: sub       sp, sp, #0xc [0cd04de2]
0x1b84: cmp       r0, r1, lsr #16 [210850e1]
0x1b88: mov       r3, r0 [0030a0e1]
0x1b8c: mov       r6, r1 [0160a0e1]
0x1b90: beq       #0x1bb4 [0700000a]
0x1b94: str       r1, [sp] [00108de5]
0x1b98: mov       r2, #0 [0020a0e3]
0x1b9c: mov       r0, #0x81 [8100a0e3]
0x1ba0: ldr       r1, [pc, #0x7c] [7c109fe5]
0x1ba4: str       r2, [sp, #4] [04208de5]
0x1ba8: mvn       r4, #3 [0340e0e3]
0x1bac: bl        #0x1bac [feffffeb] ; reloc=backup_logrec/type28
0x1bb0: b         #0x1c18 [180000ea]
0x1bb4: ldr       r2, [pc, #0x6c] [6c209fe5]
0x1bb8: and       r3, r0, #0xff [ff3000e2]
0x1bbc: mov       r5, #0x1c [1c50a0e3]
0x1bc0: mla       r5, r5, r3, r2 [952325e0]
0x1bc4: mov       r0, r5 [0500a0e1]
0x1bc8: bl        #0x1bc8 [feffffeb] ; reloc=rt_down_write/type28
0x1bcc: mov       r0, r6 [0600a0e1]
0x1bd0: bl        #0x1bd0 [feffffeb] ; reloc=Data_SearchId/type28
0x1bd4: subs      r1, r0, #0 [001050e2]
0x1bd8: mvneq     r4, #0 [0040e003]
0x1bdc: beq       #0x1c10 [0b00000a]
0x1be0: mov       r0, #1 [0100a0e3]
0x1be4: bl        #0x9f4 [82fbffeb]
0x1be8: subs      r4, r0, #0 [004050e2]
0x1bec: bge       #0x1c10 [070000aa]
0x1bf0: mov       r3, #0 [0030a0e3]
0x1bf4: mov       r0, #0x81 [8100a0e3]
0x1bf8: str       r3, [sp, #4] [04308de5]
0x1bfc: mov       r2, #1 [0120a0e3]
0x1c00: ldr       r1, [pc, #0x1c] [1c109fe5]
0x1c04: mov       r3, r4 [0430a0e1]
0x1c08: str       r6, [sp] [00608de5]
0x1c0c: bl        #0x1c0c [feffffeb] ; reloc=backup_logrec/type28
0x1c10: mov       r0, r5 [0500a0e1]
0x1c14: bl        #0x1c14 [feffffeb] ; reloc=rt_up_write/type28
0x1c18: mov       r0, r4 [0400a0e1]
0x1c1c: sub       sp, fp, #0x18 [18d04be2]
0x1c20: ldm       sp, {r4, r5, r6, fp, sp, pc} [70a89de8]
0x1c24: andeq     r0, r0, r4, asr #5 [c4020000] ; reloc=(unnamed)/type2
0x1c28: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_reset_subsystem at 0x1c2c (80 bytes, ARM)

Calls:
- 0x1c54 -> 0x1c54 (rt_down_write/type28).
- 0x1c60 -> 0xbb4 (no relocation).
- 0x1c6c -> 0x1c6c (rt_up_write/type28).

Literal references:
- 0x1c38 -> 0x1c78; word 00000000; backup_rwlock/type2.

~~~asm
0x1c2c: mov       ip, sp [0dc0a0e1]
0x1c30: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x1c34: sub       fp, ip, #4 [04b04ce2]
0x1c38: ldr       r3, [pc, #0x38] [38309fe5]
0x1c3c: uxtb      r2, r0 [7020efe6]
0x1c40: mov       r4, #0x1c [1c40a0e3]
0x1c44: mov       r5, r0 [0050a0e1]
0x1c48: mov       r6, r1 [0160a0e1]
0x1c4c: mla       r4, r4, r2, r3 [943224e0]
0x1c50: mov       r0, r4 [0400a0e1]
0x1c54: bl        #0x1c54 [feffffeb] ; reloc=rt_down_write/type28
0x1c58: mov       r1, r6 [0610a0e1]
0x1c5c: mov       r0, r5 [0500a0e1]
0x1c60: bl        #0xbb4 [d3fbffeb]
0x1c64: mov       r5, r0 [0050a0e1]
0x1c68: mov       r0, r4 [0400a0e1]
0x1c6c: bl        #0x1c6c [feffffeb] ; reloc=rt_up_write/type28
0x1c70: mov       r0, r5 [0500a0e1]
0x1c74: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x1c78: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_reset_all at 0x1c7c (180 bytes, ARM)

Calls:
- 0x1c8c -> 0x1c8c (Data_GetHeader/type28).
- 0x1ca8 -> 0x1ca8 (rt_down_write/type28).
- 0x1cc4 -> 0xbb4 (no relocation).
- 0x1d18 -> 0x1d18 (rt_up_write/type28).

Literal references:
- 0x1c98 -> 0x1d2c; word 00000000; backup_rwlock/type2.
- 0x1d08 -> 0x1d2c; word 00000000; backup_rwlock/type2.

~~~asm
0x1c7c: mov       ip, sp [0dc0a0e1]
0x1c80: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x1c84: sub       fp, ip, #4 [04b04ce2]
0x1c88: mov       r6, r0 [0060a0e1]
0x1c8c: bl        #0x1c8c [feffffeb] ; reloc=Data_GetHeader/type28
0x1c90: mov       r4, #0 [0040a0e3]
0x1c94: mov       r5, r0 [0050a0e1]
0x1c98: ldr       r3, [pc, #0x8c] [8c309fe5]
0x1c9c: mov       r0, #0x1c [1c00a0e3]
0x1ca0: mla       r0, r0, r4, r3 [903420e0]
0x1ca4: add       r4, r4, #1 [014084e2]
0x1ca8: bl        #0x1ca8 [feffffeb] ; reloc=rt_down_write/type28
0x1cac: cmp       r4, #0x100 [010c54e3]
0x1cb0: bne       #0x1c98 [f8ffff1a]
0x1cb4: mov       r4, #0 [0040a0e3]
0x1cb8: b         #0x1cd4 [050000ea]
0x1cbc: uxth      r0, r4 [7400ffe6]
0x1cc0: mov       r1, r6 [0610a0e1]
0x1cc4: bl        #0xbb4 [bafbffeb]
0x1cc8: cmp       r0, #0 [000050e3]
0x1ccc: bne       #0x1d00 [0b00001a]
0x1cd0: add       r4, r4, #1 [014084e2]
0x1cd4: ldrb      r2, [r5, #0x11] [1120d5e5]
0x1cd8: ldrb      r3, [r5, #0x10] [1030d5e5]
0x1cdc: orr       r3, r3, r2, lsl #8 [023483e1]
0x1ce0: ldrb      r2, [r5, #0x12] [1220d5e5]
0x1ce4: orr       r3, r3, r2, lsl #16 [023883e1]
0x1ce8: ldrb      r2, [r5, #0x13] [1320d5e5]
0x1cec: orr       r3, r3, r2, lsl #24 [023c83e1]
0x1cf0: cmp       r4, r3 [030054e1]
0x1cf4: blo       #0x1cbc [f0ffff3a]
0x1cf8: mov       r5, #0 [0050a0e3]
0x1cfc: b         #0x1d04 [000000ea]
0x1d00: mvn       r5, #6 [0650e0e3]
0x1d04: mov       r4, #0 [0040a0e3]
0x1d08: ldr       r3, [pc, #0x1c] [1c309fe5]
0x1d0c: mov       r0, #0x1c [1c00a0e3]
0x1d10: mla       r0, r0, r4, r3 [903420e0]
0x1d14: add       r4, r4, #1 [014084e2]
0x1d18: bl        #0x1d18 [feffffeb] ; reloc=rt_up_write/type28
0x1d1c: cmp       r4, #0x100 [010c54e3]
0x1d20: bne       #0x1d08 [f8ffff1a]
0x1d24: mov       r0, r5 [0500a0e1]
0x1d28: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x1d2c: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_check at 0x1d30 (20 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x1d30: mov       ip, sp [0dc0a0e1]
0x1d34: push      {fp, ip, lr, pc} [00d82de9]
0x1d38: sub       fp, ip, #4 [04b04ce2]
0x1d3c: mvn       r0, #0x7d [7d00e0e3]
0x1d40: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### Backup_protect at 0x1d44 (136 bytes, ARM)

Calls:
- 0x1d54 -> 0x24c (no relocation).
- 0x1d88 -> 0x1d88 (rt_down_write/type28).
- 0x1d9c -> 0x1d9c (backupfile_load/type28).
- 0x1db4 -> 0x1db4 (rt_up_write/type28).

Literal references:
- 0x1d78 -> 0x1dc8; word 00000000; backup_rwlock/type2.
- 0x1da4 -> 0x1dc8; word 00000000; backup_rwlock/type2.

~~~asm
0x1d44: mov       ip, sp [0dc0a0e1]
0x1d48: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x1d4c: sub       fp, ip, #4 [04b04ce2]
0x1d50: mov       r4, r0 [0040a0e1]
0x1d54: bl        #0x24c [3cf9ffeb]
0x1d58: rsbs      r3, r0, #1 [013070e2]
0x1d5c: mov       r5, r0 [0050a0e1]
0x1d60: movlo     r3, #0 [0030a033]
0x1d64: cmp       r4, #3 [030054e3]
0x1d68: moveq     r3, #0 [0030a003]
0x1d6c: cmp       r3, #0 [000053e3]
0x1d70: beq       #0x1dc0 [1200000a]
0x1d74: mov       r4, #0 [0040a0e3]
0x1d78: ldr       r3, [pc, #0x48] [48309fe5]
0x1d7c: mov       r0, #0x1c [1c00a0e3]
0x1d80: mla       r0, r0, r4, r3 [903420e0]
0x1d84: add       r4, r4, #1 [014084e2]
0x1d88: bl        #0x1d88 [feffffeb] ; reloc=rt_down_write/type28
0x1d8c: cmp       r4, #0x100 [010c54e3]
0x1d90: bne       #0x1d78 [f8ffff1a]
0x1d94: mov       r0, #1 [0100a0e3]
0x1d98: mov       r4, #0 [0040a0e3]
0x1d9c: bl        #0x1d9c [feffffeb] ; reloc=backupfile_load/type28
0x1da0: mov       r5, r0 [0050a0e1]
0x1da4: ldr       r3, [pc, #0x1c] [1c309fe5]
0x1da8: mov       r0, #0x1c [1c00a0e3]
0x1dac: mla       r0, r0, r4, r3 [903420e0]
0x1db0: add       r4, r4, #1 [014084e2]
0x1db4: bl        #0x1db4 [feffffeb] ; reloc=rt_up_write/type28
0x1db8: cmp       r4, #0x100 [010c54e3]
0x1dbc: bne       #0x1da4 [f8ffff1a]
0x1dc0: mov       r0, r5 [0500a0e1]
0x1dc4: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x1dc8: andeq     r0, r0, r0 [00000000] ; reloc=backup_rwlock/type2
~~~

#### Backup_preserve at 0x1dcc (304 bytes, ARM)

Calls:
- 0x1de4 -> 0x1de4 (backupfile_create_preserve_fileneme/type28).
- 0x1e1c -> 0x1e1c (backup_senser_malloc/type28).
- 0x1e3c -> 0x1e3c (backup_logrec/type28).
- 0x1e48 -> 0x1e48 (arch_phys_to_cache/type28).
- 0x1e54 -> 0x1e54 (backupfile_get_filename/type28).
- 0x1e5c -> 0x1e5c (backupfile_writeCmp_check/type28).
- 0x1e6c -> 0x1e6c (backupfile_get_filename/type28).
- 0x1e74 -> 0x1e74 (backupfile_writeCmp_check/type28).
- 0x1e84 -> 0x1e84 (backupfile_get_filename/type28).
- 0x1e98 -> 0x1e98 (backupfile_load_file/type28).
- 0x1eb8 -> 0x1eb8 (backup_logrec/type28).
- 0x1ec0 -> 0x1ec0 (backup_senser_free/type28).
- 0x1ed8 -> 0x1ed8 (backupfile_save_file/type28).
- 0x1ee4 -> 0x1ee4 (backup_senser_free/type28).

Literal references:
- 0x1e00 -> 0x1ef4; word 000002d1; (unnamed)/type2.
- 0x1e28 -> 0x1ef4; word 000002d1; (unnamed)/type2.
- 0x1ea8 -> 0x1ef4; word 000002d1; (unnamed)/type2.
- 0x1ec8 -> 0x1ef8; word 00000000; Backup_bin_size/type2.

~~~asm
0x1dcc: mov       ip, sp [0dc0a0e1]
0x1dd0: push      {r4, r5, r6, fp, ip, lr, pc} [70d82de9]
0x1dd4: sub       fp, ip, #4 [04b04ce2]
0x1dd8: sub       sp, sp, #0x24 [24d04de2]
0x1ddc: mov       r5, #0 [0050a0e3]
0x1de0: str       r5, [fp, #-0x20] [20500be5]
0x1de4: bl        #0x1de4 [feffffeb] ; reloc=backupfile_create_preserve_fileneme/type28
0x1de8: cmp       r0, r5 [050050e1]
0x1dec: bge       #0x1e0c [060000aa]
0x1df0: str       r5, [sp] [00508de5]
0x1df4: mov       r0, #0x81 [8100a0e3]
0x1df8: str       r5, [sp, #4] [04508de5]
0x1dfc: mov       r2, r5 [0520a0e1]
0x1e00: ldr       r1, [pc, #0xec] [ec109fe5]
0x1e04: mov       r3, r5 [0530a0e1]
0x1e08: b         #0x1e3c [0b0000ea]
0x1e0c: sub       r0, fp, #0x30 [30004be2]
0x1e10: mov       r1, #0x100000 [0116a0e3]
0x1e14: str       r5, [fp, #-0x30] [30500be5]
0x1e18: str       r5, [fp, #-0x24] [24500be5]
0x1e1c: bl        #0x1e1c [feffffeb] ; reloc=backup_senser_malloc/type28
0x1e20: subs      r3, r0, #0 [003050e2]
0x1e24: bne       #0x1e48 [0700001a]
0x1e28: ldr       r1, [pc, #0xc4] [c4109fe5]
0x1e2c: add       r0, r0, #0x81 [810080e2]
0x1e30: mov       r2, #1 [0120a0e3]
0x1e34: str       r3, [sp] [00308de5]
0x1e38: str       r3, [sp, #4] [04308de5]
0x1e3c: bl        #0x1e3c [feffffeb] ; reloc=backup_logrec/type28
0x1e40: mvn       r4, #0x7e [7e40e0e3]
0x1e44: b         #0x1ee8 [270000ea]
0x1e48: bl        #0x1e48 [feffffeb] ; reloc=arch_phys_to_cache/type28
0x1e4c: mov       r4, r0 [0040a0e1]
0x1e50: mov       r0, r5 [0500a0e1]
0x1e54: bl        #0x1e54 [feffffeb] ; reloc=backupfile_get_filename/type28
0x1e58: mov       r6, r0 [0060a0e1]
0x1e5c: bl        #0x1e5c [feffffeb] ; reloc=backupfile_writeCmp_check/type28
0x1e60: cmp       r0, #0 [000050e3]
0x1e64: beq       #0x1e8c [0800000a]
0x1e68: mov       r0, #3 [0300a0e3]
0x1e6c: bl        #0x1e6c [feffffeb] ; reloc=backupfile_get_filename/type28
0x1e70: mov       r6, r0 [0060a0e1]
0x1e74: bl        #0x1e74 [feffffeb] ; reloc=backupfile_writeCmp_check/type28
0x1e78: cmp       r0, #0 [000050e3]
0x1e7c: beq       #0x1e8c [0200000a]
0x1e80: mov       r0, r5 [0500a0e1]
0x1e84: bl        #0x1e84 [feffffeb] ; reloc=backupfile_get_filename/type28
0x1e88: mov       r6, r0 [0060a0e1]
0x1e8c: mov       r0, r6 [0600a0e1]
0x1e90: sub       r1, fp, #0x20 [20104be2]
0x1e94: mov       r2, r4 [0420a0e1]
0x1e98: bl        #0x1e98 [feffffeb] ; reloc=backupfile_load_file/type28
0x1e9c: subs      r3, r0, #0 [003050e2]
0x1ea0: bne       #0x1ec8 [0800001a]
0x1ea4: add       r0, r0, #0x81 [810080e2]
0x1ea8: ldr       r1, [pc, #0x44] [44109fe5]
0x1eac: mov       r2, #2 [0220a0e3]
0x1eb0: str       r3, [sp] [00308de5]
0x1eb4: str       r3, [sp, #4] [04308de5]
0x1eb8: bl        #0x1eb8 [feffffeb] ; reloc=backup_logrec/type28
0x1ebc: sub       r0, fp, #0x30 [30004be2]
0x1ec0: bl        #0x1ec0 [feffffeb] ; reloc=backup_senser_free/type28
0x1ec4: b         #0x1e40 [ddffffea]
0x1ec8: ldr       r3, [pc, #0x28] [28309fe5]
0x1ecc: mov       r1, r4 [0410a0e1]
0x1ed0: mov       r0, #1 [0100a0e3]
0x1ed4: ldr       r2, [r3] [002093e5]
0x1ed8: bl        #0x1ed8 [feffffeb] ; reloc=backupfile_save_file/type28
0x1edc: mov       r4, r0 [0040a0e1]
0x1ee0: sub       r0, fp, #0x30 [30004be2]
0x1ee4: bl        #0x1ee4 [feffffeb] ; reloc=backup_senser_free/type28
0x1ee8: mov       r0, r4 [0400a0e1]
0x1eec: sub       sp, fp, #0x18 [18d04be2]
0x1ef0: ldm       sp, {r4, r5, r6, fp, sp, pc} [70a89de8]
0x1ef4: ldrdeq    r0, r1, [r0], -r1 [d1020000] ; reloc=(unnamed)/type2
0x1ef8: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_size/type2
~~~

#### Backup_restore at 0x1efc (208 bytes, ARM)

Calls:
- 0x1f24 -> 0x1f24 (backup_senser_malloc/type28).
- 0x1f44 -> 0x1f44 (backup_logrec/type28).
- 0x1f4c -> 0x1f4c (arch_phys_to_cache/type28).
- 0x1f58 -> 0x1f58 (backupfile_get_filename/type28).
- 0x1f64 -> 0x1f64 (backupfile_load_file/type28).
- 0x1f84 -> 0x1f84 (backup_logrec/type28).
- 0x1f8c -> 0x1f8c (backup_senser_free/type28).
- 0x1fa8 -> 0x1fa8 (backupfile_save_file/type28).
- 0x1fb4 -> 0x1fb4 (backup_senser_free/type28).

Literal references:
- 0x1f34 -> 0x1fc4; word 000002e1; (unnamed)/type2.
- 0x1f74 -> 0x1fc4; word 000002e1; (unnamed)/type2.
- 0x1f98 -> 0x1fc8; word 00000000; Backup_bin_size/type2.

~~~asm
0x1efc: mov       ip, sp [0dc0a0e1]
0x1f00: push      {r4, fp, ip, lr, pc} [10d82de9]
0x1f04: sub       fp, ip, #4 [04b04ce2]
0x1f08: sub       sp, sp, #0x24 [24d04de2]
0x1f0c: mov       r1, #0x100000 [0116a0e3]
0x1f10: sub       r0, fp, #0x28 [28004be2]
0x1f14: mov       r3, #0 [0030a0e3]
0x1f18: str       r3, [fp, #-0x18] [18300be5]
0x1f1c: str       r3, [fp, #-0x28] [28300be5]
0x1f20: str       r3, [fp, #-0x1c] [1c300be5]
0x1f24: bl        #0x1f24 [feffffeb] ; reloc=backup_senser_malloc/type28
0x1f28: subs      r2, r0, #0 [002050e2]
0x1f2c: bne       #0x1f4c [0600001a]
0x1f30: add       r0, r0, #0x81 [810080e2]
0x1f34: ldr       r1, [pc, #0x88] [88109fe5]
0x1f38: mov       r3, r2 [0230a0e1]
0x1f3c: str       r2, [sp] [00208de5]
0x1f40: str       r2, [sp, #4] [04208de5]
0x1f44: bl        #0x1f44 [feffffeb] ; reloc=backup_logrec/type28
0x1f48: b         #0x1f90 [100000ea]
0x1f4c: bl        #0x1f4c [feffffeb] ; reloc=arch_phys_to_cache/type28
0x1f50: mov       r4, r0 [0040a0e1]
0x1f54: mov       r0, #1 [0100a0e3]
0x1f58: bl        #0x1f58 [feffffeb] ; reloc=backupfile_get_filename/type28
0x1f5c: sub       r1, fp, #0x18 [18104be2]
0x1f60: mov       r2, r4 [0420a0e1]
0x1f64: bl        #0x1f64 [feffffeb] ; reloc=backupfile_load_file/type28
0x1f68: subs      r3, r0, #0 [003050e2]
0x1f6c: bne       #0x1f98 [0900001a]
0x1f70: add       r0, r0, #0x81 [810080e2]
0x1f74: ldr       r1, [pc, #0x48] [48109fe5]
0x1f78: mov       r2, #1 [0120a0e3]
0x1f7c: str       r3, [sp] [00308de5]
0x1f80: str       r3, [sp, #4] [04308de5]
0x1f84: bl        #0x1f84 [feffffeb] ; reloc=backup_logrec/type28
0x1f88: sub       r0, fp, #0x28 [28004be2]
0x1f8c: bl        #0x1f8c [feffffeb] ; reloc=backup_senser_free/type28
0x1f90: mvn       r4, #0x7e [7e40e0e3]
0x1f94: b         #0x1fb8 [070000ea]
0x1f98: ldr       r3, [pc, #0x28] [28309fe5]
0x1f9c: mov       r1, r4 [0410a0e1]
0x1fa0: mov       r0, #3 [0300a0e3]
0x1fa4: ldr       r2, [r3] [002093e5]
0x1fa8: bl        #0x1fa8 [feffffeb] ; reloc=backupfile_save_file/type28
0x1fac: mov       r4, r0 [0040a0e1]
0x1fb0: sub       r0, fp, #0x28 [28004be2]
0x1fb4: bl        #0x1fb4 [feffffeb] ; reloc=backup_senser_free/type28
0x1fb8: mov       r0, r4 [0400a0e1]
0x1fbc: sub       sp, fp, #0x10 [10d04be2]
0x1fc0: ldm       sp, {r4, fp, sp, pc} [10a89de8]
0x1fc4: andeq     r0, r0, r1, ror #5 [e1020000] ; reloc=(unnamed)/type2
0x1fc8: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_size/type2
~~~

#### Backup_rewrite at 0x1fcc (252 bytes, ARM)

Calls:
- 0x1ff8 -> 0x1ff8 (backup_senser_malloc/type28).
- 0x2018 -> 0x2018 (backup_logrec/type28).
- 0x2020 -> 0x2020 (arch_phys_to_cache/type28).
- 0x202c -> 0x202c (backupfile_get_filename/type28).
- 0x2038 -> 0x2038 (backupfile_load_file/type28).
- 0x2058 -> 0x2058 (backup_logrec/type28).
- 0x2060 -> 0x2060 (backup_senser_free/type28).
- 0x2074 -> 0x2074 (Data_CalChecksum/type28).
- 0x2098 -> 0x2098 (backup_logrec/type28).
- 0x20a8 -> 0x24c (no relocation).
- 0x20b4 -> 0x20b4 (backup_senser_free/type28).

Literal references:
- 0x2008 -> 0x20c4; word 000002f0; (unnamed)/type2.
- 0x2048 -> 0x20c4; word 000002f0; (unnamed)/type2.
- 0x208c -> 0x20c4; word 000002f0; (unnamed)/type2.

~~~asm
0x1fcc: mov       ip, sp [0dc0a0e1]
0x1fd0: push      {r4, r5, r6, fp, ip, lr, pc} [70d82de9]
0x1fd4: sub       fp, ip, #4 [04b04ce2]
0x1fd8: sub       sp, sp, #0x24 [24d04de2]
0x1fdc: mov       r1, #0x100000 [0116a0e3]
0x1fe0: mov       r5, r0 [0050a0e1]
0x1fe4: sub       r0, fp, #0x30 [30004be2]
0x1fe8: mov       r6, #0 [0060a0e3]
0x1fec: str       r6, [fp, #-0x20] [20600be5]
0x1ff0: str       r6, [fp, #-0x30] [30600be5]
0x1ff4: str       r6, [fp, #-0x24] [24600be5]
0x1ff8: bl        #0x1ff8 [feffffeb] ; reloc=backup_senser_malloc/type28
0x1ffc: subs      r2, r0, #0 [002050e2]
0x2000: bne       #0x2020 [0600001a]
0x2004: add       r0, r0, #0x81 [810080e2]
0x2008: ldr       r1, [pc, #0xb4] [b4109fe5]
0x200c: mov       r3, r2 [0230a0e1]
0x2010: str       r2, [sp] [00208de5]
0x2014: str       r2, [sp, #4] [04208de5]
0x2018: bl        #0x2018 [feffffeb] ; reloc=backup_logrec/type28
0x201c: b         #0x2064 [100000ea]
0x2020: bl        #0x2020 [feffffeb] ; reloc=arch_phys_to_cache/type28
0x2024: mov       r4, r0 [0040a0e1]
0x2028: mov       r0, #2 [0200a0e3]
0x202c: bl        #0x202c [feffffeb] ; reloc=backupfile_get_filename/type28
0x2030: sub       r1, fp, #0x20 [20104be2]
0x2034: mov       r2, r4 [0420a0e1]
0x2038: bl        #0x2038 [feffffeb] ; reloc=backupfile_load_file/type28
0x203c: subs      r3, r0, #0 [003050e2]
0x2040: bne       #0x206c [0900001a]
0x2044: add       r0, r0, #0x81 [810080e2]
0x2048: ldr       r1, [pc, #0x74] [74109fe5]
0x204c: mov       r2, #1 [0120a0e3]
0x2050: str       r3, [sp] [00308de5]
0x2054: str       r3, [sp, #4] [04308de5]
0x2058: bl        #0x2058 [feffffeb] ; reloc=backup_logrec/type28
0x205c: sub       r0, fp, #0x30 [30004be2]
0x2060: bl        #0x2060 [feffffeb] ; reloc=backup_senser_free/type28
0x2064: mvn       r4, #0x7e [7e40e0e3]
0x2068: b         #0x20b8 [120000ea]
0x206c: mov       r0, r4 [0400a0e1]
0x2070: ldr       r1, [fp, #-0x20] [20101be5]
0x2074: bl        #0x2074 [feffffeb] ; reloc=Data_CalChecksum/type28
0x2078: ldr       r3, [r4, #0x20] [203094e5]
0x207c: cmp       r0, r3 [030050e1]
0x2080: mov       r2, r0 [0020a0e1]
0x2084: beq       #0x209c [0400000a]
0x2088: mov       r0, #0x82 [8200a0e3]
0x208c: ldr       r1, [pc, #0x30] [30109fe5]
0x2090: str       r6, [sp] [00608de5]
0x2094: str       r6, [sp, #4] [04608de5]
0x2098: bl        #0x2098 [feffffeb] ; reloc=backup_logrec/type28
0x209c: mov       r1, r4 [0410a0e1]
0x20a0: mov       r0, r5 [0500a0e1]
0x20a4: ldr       r2, [fp, #-0x20] [20201be5]
0x20a8: bl        #0x24c [67f8ffeb]
0x20ac: mov       r4, r0 [0040a0e1]
0x20b0: sub       r0, fp, #0x30 [30004be2]
0x20b4: bl        #0x20b4 [feffffeb] ; reloc=backup_senser_free/type28
0x20b8: mov       r0, r4 [0400a0e1]
0x20bc: sub       sp, fp, #0x18 [18d04be2]
0x20c0: ldm       sp, {r4, r5, r6, fp, sp, pc} [70a89de8]
0x20c4: strdeq    r0, r1, [r0], -r0 [f0020000] ; reloc=(unnamed)/type2
~~~

#### backup_async_helper at 0x20c8 (376 bytes, ARM)

Calls:
- 0x2198 -> 0x2198 (osal_unreg_msg_queue_cb/type28).
- 0x21b8 -> 0x21b8 (backup_logrec/type28).
- 0x21c4 -> 0x21c4 (osal_free_msg/type28).
- 0x21e8 -> 0x21e8 (backup_logrec/type28).
- 0x21f8 -> 0x21f8 (osal_dynamic_id/type28).
- 0x221c -> 0x221c (backup_logrec/type28).

Literal references:
- 0x21ac -> 0x223c; word 000002ff; (unnamed)/type2.
- 0x21e4 -> 0x223c; word 000002ff; (unnamed)/type2.
- 0x2218 -> 0x223c; word 000002ff; (unnamed)/type2.

~~~asm
0x20c8: mov       ip, sp [0dc0a0e1]
0x20cc: push      {r4, r5, r6, r7, r8, fp, ip, lr, pc} [f0d92de9]
0x20d0: sub       fp, ip, #4 [04b04ce2]
0x20d4: sub       sp, sp, #0xc [0cd04de2]
0x20d8: ldrb      r5, [r0, #0x11] [1150d0e5]
0x20dc: mov       r4, r0 [0040a0e1]
0x20e0: ldrb      r3, [r0, #0x10] [1030d0e5]
0x20e4: ldrb      r2, [r0, #9] [0920d0e5]
0x20e8: orr       r5, r3, r5, lsl #8 [055483e1]
0x20ec: ldrb      r3, [r0, #0x12] [1230d0e5]
0x20f0: ldrb      r7, [r0, #5] [0570d0e5]
0x20f4: orr       r5, r5, r3, lsl #16 [035885e1]
0x20f8: ldrb      r3, [r0, #0x13] [1330d0e5]
0x20fc: orr       r5, r5, r3, lsl #24 [035c85e1]
0x2100: ldrb      r3, [r0, #8] [0830d0e5]
0x2104: orr       r3, r3, r2, lsl #8 [023483e1]
0x2108: ldrb      r2, [r0, #0xa] [0a20d0e5]
0x210c: orr       r3, r3, r2, lsl #16 [023883e1]
0x2110: ldrb      r2, [r0, #0xb] [0b20d0e5]
0x2114: orr       r3, r3, r2, lsl #24 [023c83e1]
0x2118: add       r2, r3, #5 [052083e2]
0x211c: add       r3, r3, #4 [043083e2]
0x2120: ldrb      r1, [r0, r2, lsl #2] [0211d0e7]
0x2124: add       r2, r0, r2, lsl #2 [022180e0]
0x2128: ldrb      r8, [r2, #1] [0180d2e5]
0x212c: orr       r8, r1, r8, lsl #8 [088481e1]
0x2130: ldrb      r1, [r2, #2] [0210d2e5]
0x2134: ldrb      r2, [r2, #3] [0320d2e5]
0x2138: orr       r8, r8, r1, lsl #16 [018888e1]
0x213c: ldrb      r1, [r0, #0x17] [1710d0e5]
0x2140: orr       r8, r8, r2, lsl #24 [028c88e1]
0x2144: ldrb      r2, [r0, r3, lsl #2] [0321d0e7]
0x2148: add       r3, r0, r3, lsl #2 [033180e0]
0x214c: ldrb      r6, [r3, #1] [0160d3e5]
0x2150: orr       r6, r2, r6, lsl #8 [066482e1]
0x2154: ldrb      r2, [r3, #2] [0220d3e5]
0x2158: ldrb      r3, [r3, #3] [0330d3e5]
0x215c: orr       r6, r6, r2, lsl #16 [026886e1]
0x2160: ldrb      r2, [r0, #0x15] [1520d0e5]
0x2164: orr       r6, r6, r3, lsl #24 [036c86e1]
0x2168: ldrb      r3, [r0, #4] [0430d0e5]
0x216c: orr       r7, r3, r7, lsl #8 [077483e1]
0x2170: ldrb      r3, [r0, #6] [0630d0e5]
0x2174: orr       r7, r7, r3, lsl #16 [037887e1]
0x2178: ldrb      r3, [r0, #7] [0730d0e5]
0x217c: orr       r7, r7, r3, lsl #24 [037c87e1]
0x2180: ldrb      r3, [r0, #0x14] [1430d0e5]
0x2184: orr       r3, r3, r2, lsl #8 [023483e1]
0x2188: ldrb      r2, [r0, #0x16] [1620d0e5]
0x218c: mov       r0, r5 [0500a0e1]
0x2190: orr       r3, r3, r2, lsl #16 [023883e1]
0x2194: orr       r1, r3, r1, lsl #24 [011c83e1]
0x2198: bl        #0x2198 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x219c: subs      r3, r0, #0 [003050e2]
0x21a0: beq       #0x21bc [0500000a]
0x21a4: mov       r2, #0 [0020a0e3]
0x21a8: mov       r0, #0x81 [8100a0e3]
0x21ac: ldr       r1, [pc, #0x88] [88109fe5]
0x21b0: str       r2, [sp] [00208de5]
0x21b4: str       r2, [sp, #4] [04208de5]
0x21b8: bl        #0x21b8 [feffffeb] ; reloc=backup_logrec/type28
0x21bc: mov       r0, r5 [0500a0e1]
0x21c0: mov       r1, r4 [0410a0e1]
0x21c4: bl        #0x21c4 [feffffeb] ; reloc=osal_free_msg/type28
0x21c8: subs      r3, r0, #0 [003050e2]
0x21cc: beq       #0x21ec [0600000a]
0x21d0: mov       r2, #0 [0020a0e3]
0x21d4: mov       r0, #0x81 [8100a0e3]
0x21d8: str       r2, [sp] [00208de5]
0x21dc: str       r2, [sp, #4] [04208de5]
0x21e0: add       r2, r2, #1 [012082e2]
0x21e4: ldr       r1, [pc, #0x50] [50109fe5]
0x21e8: bl        #0x21e8 [feffffeb] ; reloc=backup_logrec/type28
0x21ec: mov       r0, #0x4a [4a00a0e3]
0x21f0: mov       r1, #0 [0010a0e3]
0x21f4: mov       r2, r5 [0520a0e1]
0x21f8: bl        #0x21f8 [feffffeb] ; reloc=osal_dynamic_id/type28
0x21fc: subs      r3, r0, #0 [003050e2]
0x2200: beq       #0x2220 [0600000a]
0x2204: mov       r2, #0 [0020a0e3]
0x2208: mov       r0, #0x81 [8100a0e3]
0x220c: str       r2, [sp] [00208de5]
0x2210: str       r2, [sp, #4] [04208de5]
0x2214: add       r2, r2, #2 [022082e2]
0x2218: ldr       r1, [pc, #0x1c] [1c109fe5]
0x221c: bl        #0x221c [feffffeb] ; reloc=backup_logrec/type28
0x2220: cmp       r6, #0 [000056e3]
0x2224: beq       #0x2234 [0200000a]
0x2228: mov       r0, r7 [0700a0e1]
0x222c: mov       r1, r8 [0810a0e1]
0x2230: blx       r6 [36ff2fe1]
0x2234: sub       sp, fp, #0x20 [20d04be2]
0x2238: ldm       sp, {r4, r5, r6, r7, r8, fp, sp, pc} [f0a99de8]
0x223c: strdeq    r0, r1, [r0], -pc [ff020000] ; reloc=(unnamed)/type2
~~~

#### backup_sync_msg at 0x2240 (420 bytes, ARM)

Calls:
- 0x227c -> 0x227c (osal_valloc_msg_wait/type28).
- 0x229c -> 0x229c (backup_logrec/type28).
- 0x2378 -> 0x2378 (osal_snd_sync_msg/type28).
- 0x239c -> 0x239c (backup_logrec/type28).
- 0x23cc -> 0x23cc (osal_free_msg/type28).

Literal references:
- 0x2290 -> 0x23dc; word 00000313; (unnamed)/type2.
- 0x2398 -> 0x23dc; word 00000313; (unnamed)/type2.
- 0x23c4 -> 0x23e0; word 003e014d; no relocation.

~~~asm
0x2240: mov       ip, sp [0dc0a0e1]
0x2244: str       r3, [sp, #-4]! [04302de5]
0x2248: push      {r4, r5, r6, r7, r8, fp, ip, lr, pc} [f0d92de9]
0x224c: sub       fp, ip, #8 [08b04ce2]
0x2250: sub       sp, sp, #0x10 [10d04de2]
0x2254: add       r3, fp, #8 [08308be2]
0x2258: mov       r7, r0 [0070a0e1]
0x225c: str       r3, [fp, #-0x24] [24300be5]
0x2260: mov       r0, r1 [0100a0e1]
0x2264: mov       r3, #1 [0130a0e3]
0x2268: mov       r4, r1 [0140a0e1]
0x226c: mov       r6, r2 [0260a0e1]
0x2270: sub       r1, fp, #0x28 [28104be2]
0x2274: mov       r2, #0x40 [4020a0e3]
0x2278: ldr       r5, [fp, #4] [04509be5]
0x227c: bl        #0x227c [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x2280: subs      r3, r0, #0 [003050e2]
0x2284: beq       #0x22a4 [0600000a]
0x2288: mov       r2, #0 [0020a0e3]
0x228c: mov       r0, #0x81 [8100a0e3]
0x2290: ldr       r1, [pc, #0x144] [44119fe5]
0x2294: str       r2, [sp] [00208de5]
0x2298: str       r2, [sp, #4] [04208de5]
0x229c: bl        #0x229c [feffffeb] ; reloc=backup_logrec/type28
0x22a0: b         #0x23d0 [4a0000ea]
0x22a4: ldr       r8, [fp, #-0x28] [28801be5]
0x22a8: ubfx      r2, r6, #8, #8 [5624e7e7]
0x22ac: strb      r6, [r8] [0060c8e5]
0x22b0: strb      r2, [r8, #1] [0120c8e5]
0x22b4: ubfx      r2, r6, #0x10, #8 [5628e7e7]
0x22b8: strb      r3, [r8, #4] [0430c8e5]
0x22bc: lsr       r6, r6, #0x18 [266ca0e1]
0x22c0: strb      r2, [r8, #2] [0220c8e5]
0x22c4: ubfx      r2, r5, #8, #8 [5524e7e7]
0x22c8: strb      r6, [r8, #3] [0360c8e5]
0x22cc: strb      r2, [r8, #9] [0920c8e5]
0x22d0: ubfx      r2, r5, #0x10, #8 [5528e7e7]
0x22d4: strb      r3, [r8, #5] [0530c8e5]
0x22d8: strb      r2, [r8, #0xa] [0a20c8e5]
0x22dc: lsr       r2, r5, #0x18 [252ca0e1]
0x22e0: strb      r3, [r8, #6] [0630c8e5]
0x22e4: strb      r2, [r8, #0xb] [0b20c8e5]
0x22e8: ubfx      r2, r4, #8, #8 [5424e7e7]
0x22ec: strb      r3, [r8, #7] [0730c8e5]
0x22f0: strb      r2, [r8, #0xd] [0d20c8e5]
0x22f4: ubfx      r2, r4, #0x10, #8 [5428e7e7]
0x22f8: strb      r5, [r8, #8] [0850c8e5]
0x22fc: strb      r2, [r8, #0xe] [0e20c8e5]
0x2300: lsr       r2, r4, #0x18 [242ca0e1]
0x2304: strb      r4, [r8, #0xc] [0c40c8e5]
0x2308: strb      r2, [r8, #0xf] [0f20c8e5]
0x230c: strb      r3, [r8, #0x10] [1030c8e5]
0x2310: strb      r3, [r8, #0x11] [1130c8e5]
0x2314: strb      r3, [r8, #0x12] [1230c8e5]
0x2318: strb      r3, [r8, #0x13] [1330c8e5]
0x231c: strb      r3, [r8, #0x14] [1430c8e5]
0x2320: strb      r3, [r8, #0x15] [1530c8e5]
0x2324: strb      r3, [r8, #0x16] [1630c8e5]
0x2328: strb      r3, [r8, #0x17] [1730c8e5]
0x232c: b         #0x2368 [0d0000ea]
0x2330: ldr       r2, [fp, #-0x24] [24201be5]
0x2334: add       r1, r2, #4 [041082e2]
0x2338: str       r1, [fp, #-0x24] [24100be5]
0x233c: ldrb      r0, [r2] [0000d2e5]
0x2340: add       r1, r3, #6 [061083e2]
0x2344: add       r3, r3, #1 [013083e2]
0x2348: strb      r0, [r8, r1, lsl #2] [0101c8e7]
0x234c: add       r1, r8, r1, lsl #2 [011188e0]
0x2350: ldrb      r0, [r2, #1] [0100d2e5]
0x2354: strb      r0, [r1, #1] [0100c1e5]
0x2358: ldrb      r0, [r2, #2] [0200d2e5]
0x235c: strb      r0, [r1, #2] [0200c1e5]
0x2360: ldrb      r2, [r2, #3] [0320d2e5]
0x2364: strb      r2, [r1, #3] [0320c1e5]
0x2368: cmp       r3, r5 [050053e1]
0x236c: blt       #0x2330 [efffffba]
0x2370: mov       r0, r4 [0400a0e1]
0x2374: ldr       r1, [fp, #-0x28] [28101be5]
0x2378: bl        #0x2378 [feffffeb] ; reloc=osal_snd_sync_msg/type28
0x237c: subs      r3, r0, #0 [003050e2]
0x2380: beq       #0x23a4 [0700000a]
0x2384: mov       r2, #0 [0020a0e3]
0x2388: mov       r0, #0x81 [8100a0e3]
0x238c: str       r2, [sp] [00208de5]
0x2390: str       r2, [sp, #4] [04208de5]
0x2394: add       r2, r2, #1 [012082e2]
0x2398: ldr       r1, [pc, #0x3c] [3c109fe5]
0x239c: bl        #0x239c [feffffeb] ; reloc=backup_logrec/type28
0x23a0: b         #0x23c4 [070000ea]
0x23a4: ldrb      r2, [r8, #5] [0520d8e5]
0x23a8: ldrb      r3, [r8, #4] [0430d8e5]
0x23ac: orr       r3, r3, r2, lsl #8 [023483e1]
0x23b0: ldrb      r2, [r8, #6] [0620d8e5]
0x23b4: orr       r3, r3, r2, lsl #16 [023883e1]
0x23b8: ldrb      r2, [r8, #7] [0720d8e5]
0x23bc: orr       r3, r3, r2, lsl #24 [023c83e1]
0x23c0: str       r3, [r7] [003087e5]
0x23c4: ldr       r0, [pc, #0x14] [14009fe5]
0x23c8: ldr       r1, [fp, #-0x28] [28101be5]
0x23cc: bl        #0x23cc [feffffeb] ; reloc=osal_free_msg/type28
0x23d0: mov       r0, #0 [0000a0e3]
0x23d4: sub       sp, fp, #0x20 [20d04be2]
0x23d8: ldm       sp, {r4, r5, r6, r7, r8, fp, sp, pc} [f0a99de8]
0x23dc: andeq     r0, r0, r3, lsl r3 [13030000] ; reloc=(unnamed)/type2
0x23e0: eorseq    r0, lr, sp, asr #2 [4d013e00]
~~~

#### Backup_read_async at 0x2674 (68 bytes, ARM)

Calls:
- 0x26a4 -> 0x26a4 (backup_async_msg/type28).

Literal references:
- 0x26a0 -> 0x26b4; word 003e0150; no relocation.

~~~asm
0x2674: mov       ip, sp [0dc0a0e1]
0x2678: push      {fp, ip, lr, pc} [00d82de9]
0x267c: sub       fp, ip, #4 [04b04ce2]
0x2680: sub       sp, sp, #0x18 [18d04de2]
0x2684: sub       ip, fp, #0xc [0cc04be2]
0x2688: mvn       lr, #0 [00e0e0e3]
0x268c: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x2690: mov       r2, #3 [0320a0e3]
0x2694: str       lr, [ip, #-4]! [04e02ce5]
0x2698: mov       r3, #4 [0430a0e3]
0x269c: mov       r0, ip [0c00a0e1]
0x26a0: ldr       r1, [pc, #0xc] [0c109fe5]
0x26a4: bl        #0x26a4 [feffffeb] ; reloc=backup_async_msg/type28
0x26a8: ldr       r0, [fp, #-0x10] [10001be5]
0x26ac: sub       sp, fp, #0xc [0cd04be2]
0x26b0: ldm       sp, {fp, sp, pc} [00a89de8]
0x26b4: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_read_setting_attr_async at 0x26b8 (76 bytes, ARM)

Calls:
- 0x26f0 -> 0x26f0 (backup_async_msg/type28).

Literal references:
- 0x26d8 -> 0x2700; word 003e0150; no relocation.

~~~asm
0x26b8: mov       ip, sp [0dc0a0e1]
0x26bc: push      {fp, ip, lr, pc} [00d82de9]
0x26c0: sub       fp, ip, #4 [04b04ce2]
0x26c4: sub       sp, sp, #0x20 [20d04de2]
0x26c8: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x26cc: sub       ip, fp, #0xc [0cc04be2]
0x26d0: ldr       r3, [fp, #4] [04309be5]
0x26d4: mvn       lr, #0 [00e0e0e3]
0x26d8: ldr       r1, [pc, #0x20] [20109fe5]
0x26dc: mov       r2, #0x1a [1a20a0e3]
0x26e0: str       lr, [ip, #-4]! [04e02ce5]
0x26e4: mov       r0, ip [0c00a0e1]
0x26e8: str       r3, [sp, #0x10] [10308de5]
0x26ec: mov       r3, #5 [0530a0e3]
0x26f0: bl        #0x26f0 [feffffeb] ; reloc=backup_async_msg/type28
0x26f4: ldr       r0, [fp, #-0x10] [10001be5]
0x26f8: sub       sp, fp, #0xc [0cd04be2]
0x26fc: ldm       sp, {fp, sp, pc} [00a89de8]
0x2700: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_read_multi_async at 0x2704 (68 bytes, ARM)

Calls:
- 0x2734 -> 0x2734 (backup_async_msg/type28).

Literal references:
- 0x2730 -> 0x2744; word 003e0150; no relocation.

~~~asm
0x2704: mov       ip, sp [0dc0a0e1]
0x2708: push      {fp, ip, lr, pc} [00d82de9]
0x270c: sub       fp, ip, #4 [04b04ce2]
0x2710: sub       sp, sp, #0x18 [18d04de2]
0x2714: sub       ip, fp, #0xc [0cc04be2]
0x2718: mvn       lr, #0 [00e0e0e3]
0x271c: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x2720: mov       r2, #5 [0520a0e3]
0x2724: str       lr, [ip, #-4]! [04e02ce5]
0x2728: mov       r3, #4 [0430a0e3]
0x272c: mov       r0, ip [0c00a0e1]
0x2730: ldr       r1, [pc, #0xc] [0c109fe5]
0x2734: bl        #0x2734 [feffffeb] ; reloc=backup_async_msg/type28
0x2738: ldr       r0, [fp, #-0x10] [10001be5]
0x273c: sub       sp, fp, #0xc [0cd04be2]
0x2740: ldm       sp, {fp, sp, pc} [00a89de8]
0x2744: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_write_async at 0x2748 (76 bytes, ARM)

Calls:
- 0x2780 -> 0x2780 (backup_async_msg/type28).

Literal references:
- 0x2768 -> 0x2790; word 003e0150; no relocation.

~~~asm
0x2748: mov       ip, sp [0dc0a0e1]
0x274c: push      {fp, ip, lr, pc} [00d82de9]
0x2750: sub       fp, ip, #4 [04b04ce2]
0x2754: sub       sp, sp, #0x20 [20d04de2]
0x2758: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x275c: sub       ip, fp, #0xc [0cc04be2]
0x2760: ldr       r3, [fp, #4] [04309be5]
0x2764: mvn       lr, #0 [00e0e0e3]
0x2768: ldr       r1, [pc, #0x20] [20109fe5]
0x276c: mov       r2, #8 [0820a0e3]
0x2770: str       lr, [ip, #-4]! [04e02ce5]
0x2774: mov       r0, ip [0c00a0e1]
0x2778: str       r3, [sp, #0x10] [10308de5]
0x277c: mov       r3, #5 [0530a0e3]
0x2780: bl        #0x2780 [feffffeb] ; reloc=backup_async_msg/type28
0x2784: ldr       r0, [fp, #-0x10] [10001be5]
0x2788: sub       sp, fp, #0xc [0cd04be2]
0x278c: ldm       sp, {fp, sp, pc} [00a89de8]
0x2790: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_write_vsize_async at 0x2794 (84 bytes, ARM)

Calls:
- 0x27d4 -> 0x27d4 (backup_async_msg/type28).

Literal references:
- 0x27b4 -> 0x27e4; word 003e0150; no relocation.

~~~asm
0x2794: mov       ip, sp [0dc0a0e1]
0x2798: push      {fp, ip, lr, pc} [00d82de9]
0x279c: sub       fp, ip, #4 [04b04ce2]
0x27a0: sub       sp, sp, #0x20 [20d04de2]
0x27a4: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x27a8: sub       ip, fp, #0xc [0cc04be2]
0x27ac: ldr       r3, [fp, #4] [04309be5]
0x27b0: mvn       lr, #0 [00e0e0e3]
0x27b4: ldr       r1, [pc, #0x28] [28109fe5]
0x27b8: mov       r2, #9 [0920a0e3]
0x27bc: str       lr, [ip, #-4]! [04e02ce5]
0x27c0: mov       r0, ip [0c00a0e1]
0x27c4: str       r3, [sp, #0x10] [10308de5]
0x27c8: ldr       r3, [fp, #8] [08309be5]
0x27cc: str       r3, [sp, #0x14] [14308de5]
0x27d0: mov       r3, #6 [0630a0e3]
0x27d4: bl        #0x27d4 [feffffeb] ; reloc=backup_async_msg/type28
0x27d8: ldr       r0, [fp, #-0x10] [10001be5]
0x27dc: sub       sp, fp, #0xc [0cd04be2]
0x27e0: ldm       sp, {fp, sp, pc} [00a89de8]
0x27e4: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_write_setting_attr_async at 0x27e8 (84 bytes, ARM)

Calls:
- 0x2828 -> 0x2828 (backup_async_msg/type28).

Literal references:
- 0x2808 -> 0x2838; word 003e0150; no relocation.

~~~asm
0x27e8: mov       ip, sp [0dc0a0e1]
0x27ec: push      {fp, ip, lr, pc} [00d82de9]
0x27f0: sub       fp, ip, #4 [04b04ce2]
0x27f4: sub       sp, sp, #0x20 [20d04de2]
0x27f8: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x27fc: sub       ip, fp, #0xc [0cc04be2]
0x2800: ldr       r3, [fp, #4] [04309be5]
0x2804: mvn       lr, #0 [00e0e0e3]
0x2808: ldr       r1, [pc, #0x28] [28109fe5]
0x280c: mov       r2, #0x1c [1c20a0e3]
0x2810: str       lr, [ip, #-4]! [04e02ce5]
0x2814: mov       r0, ip [0c00a0e1]
0x2818: str       r3, [sp, #0x10] [10308de5]
0x281c: ldr       r3, [fp, #8] [08309be5]
0x2820: str       r3, [sp, #0x14] [14308de5]
0x2824: mov       r3, #6 [0630a0e3]
0x2828: bl        #0x2828 [feffffeb] ; reloc=backup_async_msg/type28
0x282c: ldr       r0, [fp, #-0x10] [10001be5]
0x2830: sub       sp, fp, #0xc [0cd04be2]
0x2834: ldm       sp, {fp, sp, pc} [00a89de8]
0x2838: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_write_multi_async at 0x283c (76 bytes, ARM)

Calls:
- 0x2874 -> 0x2874 (backup_async_msg/type28).

Literal references:
- 0x285c -> 0x2884; word 003e0150; no relocation.

~~~asm
0x283c: mov       ip, sp [0dc0a0e1]
0x2840: push      {fp, ip, lr, pc} [00d82de9]
0x2844: sub       fp, ip, #4 [04b04ce2]
0x2848: sub       sp, sp, #0x20 [20d04de2]
0x284c: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x2850: sub       ip, fp, #0xc [0cc04be2]
0x2854: ldr       r3, [fp, #4] [04309be5]
0x2858: mvn       lr, #0 [00e0e0e3]
0x285c: ldr       r1, [pc, #0x20] [20109fe5]
0x2860: mov       r2, #0xa [0a20a0e3]
0x2864: str       lr, [ip, #-4]! [04e02ce5]
0x2868: mov       r0, ip [0c00a0e1]
0x286c: str       r3, [sp, #0x10] [10308de5]
0x2870: mov       r3, #5 [0530a0e3]
0x2874: bl        #0x2874 [feffffeb] ; reloc=backup_async_msg/type28
0x2878: ldr       r0, [fp, #-0x10] [10001be5]
0x287c: sub       sp, fp, #0xc [0cd04be2]
0x2880: ldm       sp, {fp, sp, pc} [00a89de8]
0x2884: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_nread_async at 0x2888 (76 bytes, ARM)

Calls:
- 0x28c0 -> 0x28c0 (backup_async_msg/type28).

Literal references:
- 0x28a8 -> 0x28d0; word 003e0150; no relocation.

~~~asm
0x2888: mov       ip, sp [0dc0a0e1]
0x288c: push      {fp, ip, lr, pc} [00d82de9]
0x2890: sub       fp, ip, #4 [04b04ce2]
0x2894: sub       sp, sp, #0x20 [20d04de2]
0x2898: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x289c: sub       ip, fp, #0xc [0cc04be2]
0x28a0: ldr       r3, [fp, #4] [04309be5]
0x28a4: mvn       lr, #0 [00e0e0e3]
0x28a8: ldr       r1, [pc, #0x20] [20109fe5]
0x28ac: mov       r2, #0x1e [1e20a0e3]
0x28b0: str       lr, [ip, #-4]! [04e02ce5]
0x28b4: mov       r0, ip [0c00a0e1]
0x28b8: str       r3, [sp, #0x10] [10308de5]
0x28bc: mov       r3, #5 [0530a0e3]
0x28c0: bl        #0x28c0 [feffffeb] ; reloc=backup_async_msg/type28
0x28c4: ldr       r0, [fp, #-0x10] [10001be5]
0x28c8: sub       sp, fp, #0xc [0cd04be2]
0x28cc: ldm       sp, {fp, sp, pc} [00a89de8]
0x28d0: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_nread_setting_attr_async at 0x28d4 (84 bytes, ARM)

Calls:
- 0x2914 -> 0x2914 (backup_async_msg/type28).

Literal references:
- 0x28f4 -> 0x2924; word 003e0150; no relocation.

~~~asm
0x28d4: mov       ip, sp [0dc0a0e1]
0x28d8: push      {fp, ip, lr, pc} [00d82de9]
0x28dc: sub       fp, ip, #4 [04b04ce2]
0x28e0: sub       sp, sp, #0x20 [20d04de2]
0x28e4: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x28e8: sub       ip, fp, #0xc [0cc04be2]
0x28ec: ldr       r3, [fp, #4] [04309be5]
0x28f0: mvn       lr, #0 [00e0e0e3]
0x28f4: ldr       r1, [pc, #0x28] [28109fe5]
0x28f8: mov       r2, #0x22 [2220a0e3]
0x28fc: str       lr, [ip, #-4]! [04e02ce5]
0x2900: mov       r0, ip [0c00a0e1]
0x2904: str       r3, [sp, #0x10] [10308de5]
0x2908: ldr       r3, [fp, #8] [08309be5]
0x290c: str       r3, [sp, #0x14] [14308de5]
0x2910: mov       r3, #6 [0630a0e3]
0x2914: bl        #0x2914 [feffffeb] ; reloc=backup_async_msg/type28
0x2918: ldr       r0, [fp, #-0x10] [10001be5]
0x291c: sub       sp, fp, #0xc [0cd04be2]
0x2920: ldm       sp, {fp, sp, pc} [00a89de8]
0x2924: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Backup_nread_multi_async at 0x2928 (76 bytes, ARM)

Calls:
- 0x2960 -> 0x2960 (backup_async_msg/type28).

Literal references:
- 0x2948 -> 0x2970; word 003e0150; no relocation.

~~~asm
0x2928: mov       ip, sp [0dc0a0e1]
0x292c: push      {fp, ip, lr, pc} [00d82de9]
0x2930: sub       fp, ip, #4 [04b04ce2]
0x2934: sub       sp, sp, #0x20 [20d04de2]
0x2938: stm       sp, {r0, r1, r2, r3} [0f008de8]
0x293c: sub       ip, fp, #0xc [0cc04be2]
0x2940: ldr       r3, [fp, #4] [04309be5]
0x2944: mvn       lr, #0 [00e0e0e3]
0x2948: ldr       r1, [pc, #0x20] [20109fe5]
0x294c: mov       r2, #0x1f [1f20a0e3]
0x2950: str       lr, [ip, #-4]! [04e02ce5]
0x2954: mov       r0, ip [0c00a0e1]
0x2958: str       r3, [sp, #0x10] [10308de5]
0x295c: mov       r3, #5 [0530a0e3]
0x2960: bl        #0x2960 [feffffeb] ; reloc=backup_async_msg/type28
0x2964: ldr       r0, [fp, #-0x10] [10001be5]
0x2968: sub       sp, fp, #0xc [0cd04be2]
0x296c: ldm       sp, {fp, sp, pc} [00a89de8]
0x2970: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### backup_sharedcb_helper at 0x2974 (468 bytes, ARM)

Calls:
- 0x2a20 -> 0x2a20 (__udif_kmalloc/type28).
- 0x2a30 -> 0x2a30 (__kmalloc/type28).
- 0x2a60 -> 0x2a60 (Backup_read/type28).
- 0x2b1c -> 0x2b1c (__udif_kfree/type28).
- 0x2b28 -> 0x2b28 (kfree/type28).
- 0x2b34 -> 0x2b34 (osal_free_msg/type28).

Literal references:
- 0x2a08 -> 0x2b3c; word 00000000; udif_km_debug/type2.
- 0x2a1c -> 0x2b40; word 00000334; (unnamed)/type2.
- 0x2b08 -> 0x2b3c; word 00000000; udif_km_debug/type2.
- 0x2b30 -> 0x2b44; word 003e414e; no relocation.

~~~asm
0x2974: mov       ip, sp [0dc0a0e1]
0x2978: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x297c: sub       fp, ip, #4 [04b04ce2]
0x2980: ldrb      r2, [r0, #1] [0120d0e5]
0x2984: mov       r6, r1 [0160a0e1]
0x2988: ldrb      r3, [r0] [0030d0e5]
0x298c: mov       r4, r0 [0040a0e1]
0x2990: orr       r2, r3, r2, lsl #8 [022483e1]
0x2994: ldrb      r3, [r0, #2] [0230d0e5]
0x2998: orr       r2, r2, r3, lsl #16 [032882e1]
0x299c: ldrb      r3, [r0, #3] [0330d0e5]
0x29a0: orr       r2, r2, r3, lsl #24 [032c82e1]
0x29a4: ldrb      r3, [r1, #8] [0830d1e5]
0x29a8: ldrb      r1, [r1, #9] [0910d1e5]
0x29ac: orr       r3, r3, r1, lsl #8 [013483e1]
0x29b0: ldrb      r1, [r6, #0xa] [0a10d6e5]
0x29b4: orr       r3, r3, r1, lsl #16 [013883e1]
0x29b8: ldrb      r1, [r6, #0xb] [0b10d6e5]
0x29bc: orr       r3, r3, r1, lsl #24 [013c83e1]
0x29c0: cmp       r2, r3 [030052e1]
0x29c4: bne       #0x2b2c [5800001a]
0x29c8: ldrb      r2, [r0, #9] [0920d0e5]
0x29cc: ldrb      r3, [r0, #8] [0830d0e5]
0x29d0: orr       r3, r3, r2, lsl #8 [023483e1]
0x29d4: ldrb      r2, [r0, #0xa] [0a20d0e5]
0x29d8: orr       r3, r3, r2, lsl #16 [023883e1]
0x29dc: ldrb      r2, [r0, #0xb] [0b20d0e5]
0x29e0: orrs      r2, r3, r2, lsl #24 [022c93e1]
0x29e4: addne     r5, r0, #0xc [0c508012]
0x29e8: bne       #0x2a6c [1f00001a]
0x29ec: ldrb      r1, [r0, #5] [0510d0e5]
0x29f0: ldrb      r3, [r0, #4] [0430d0e5]
0x29f4: orr       r1, r3, r1, lsl #8 [011483e1]
0x29f8: ldrb      r3, [r0, #6] [0630d0e5]
0x29fc: orr       r1, r1, r3, lsl #16 [031881e1]
0x2a00: ldrb      r3, [r0, #7] [0730d0e5]
0x2a04: orr       r1, r1, r3, lsl #24 [031c81e1]
0x2a08: ldr       r3, [pc, #0x12c] [2c319fe5]
0x2a0c: ldr       r3, [r3] [003093e5]
0x2a10: cmp       r3, #0 [000053e3]
0x2a14: beq       #0x2a28 [0300000a]
0x2a18: mov       r2, #0xd0 [d020a0e3]
0x2a1c: ldr       r0, [pc, #0x11c] [1c019fe5]
0x2a20: bl        #0x2a20 [feffffeb] ; reloc=__udif_kmalloc/type28
0x2a24: b         #0x2a34 [020000ea]
0x2a28: mov       r0, r1 [0100a0e1]
0x2a2c: mov       r1, #0xd0 [d010a0e3]
0x2a30: bl        #0x2a30 [feffffeb] ; reloc=__kmalloc/type28
0x2a34: cmp       r0, #0 [000050e3]
0x2a38: mov       r5, r0 [0050a0e1]
0x2a3c: beq       #0x2b2c [3a00000a]
0x2a40: ldrb      r2, [r4, #1] [0120d4e5]
0x2a44: mov       r1, r5 [0510a0e1]
0x2a48: ldrb      r3, [r4] [0030d4e5]
0x2a4c: ldrb      r0, [r4, #3] [0300d4e5]
0x2a50: orr       r3, r3, r2, lsl #8 [023483e1]
0x2a54: ldrb      r2, [r4, #2] [0220d4e5]
0x2a58: orr       r3, r3, r2, lsl #16 [023883e1]
0x2a5c: orr       r0, r3, r0, lsl #24 [000c83e1]
0x2a60: bl        #0x2a60 [feffffeb] ; reloc=Backup_read/type28
0x2a64: cmp       r0, #0 [000050e3]
0x2a68: blt       #0x2b08 [260000ba]
0x2a6c: ldrb      ip, [r6, #0xd] [0dc0d6e5]
0x2a70: ldrb      r3, [r6, #0xc] [0c30d6e5]
0x2a74: orr       ip, r3, ip, lsl #8 [0cc483e1]
0x2a78: ldrb      r3, [r6, #0xe] [0e30d6e5]
0x2a7c: orr       ip, ip, r3, lsl #16 [03c88ce1]
0x2a80: ldrb      r3, [r6, #0xf] [0f30d6e5]
0x2a84: orrs      ip, ip, r3, lsl #24 [03cc9ce1]
0x2a88: beq       #0x2ae8 [1600000a]
0x2a8c: ldrb      r0, [r4, #1] [0100d4e5]
0x2a90: ldrb      r3, [r4] [0030d4e5]
0x2a94: ldrb      r2, [r4, #5] [0520d4e5]
0x2a98: orr       r0, r3, r0, lsl #8 [000483e1]
0x2a9c: ldrb      r3, [r4, #2] [0230d4e5]
0x2aa0: ldrb      lr, [r6, #0x11] [11e0d6e5]
0x2aa4: ldrb      r7, [r4, #3] [0370d4e5]
0x2aa8: orr       r0, r0, r3, lsl #16 [030880e1]
0x2aac: ldrb      r3, [r4, #4] [0430d4e5]
0x2ab0: ldrb      r1, [r4, #7] [0710d4e5]
0x2ab4: orr       r2, r3, r2, lsl #8 [022483e1]
0x2ab8: ldrb      r3, [r4, #6] [0630d4e5]
0x2abc: orr       r0, r0, r7, lsl #24 [070c80e1]
0x2ac0: orr       r2, r2, r3, lsl #16 [032882e1]
0x2ac4: ldrb      r3, [r6, #0x10] [1030d6e5]
0x2ac8: orr       r1, r2, r1, lsl #24 [011c82e1]
0x2acc: mov       r2, r5 [0520a0e1]
0x2ad0: orr       r3, r3, lr, lsl #8 [0e3483e1]
0x2ad4: ldrb      lr, [r6, #0x12] [12e0d6e5]
0x2ad8: orr       r3, r3, lr, lsl #16 [0e3883e1]
0x2adc: ldrb      lr, [r6, #0x13] [13e0d6e5]
0x2ae0: orr       r3, r3, lr, lsl #24 [0e3c83e1]
0x2ae4: blx       ip [3cff2fe1]
0x2ae8: ldrb      r2, [r4, #9] [0920d4e5]
0x2aec: ldrb      r3, [r4, #8] [0830d4e5]
0x2af0: orr       r3, r3, r2, lsl #8 [023483e1]
0x2af4: ldrb      r2, [r4, #0xa] [0a20d4e5]
0x2af8: orr       r3, r3, r2, lsl #16 [023883e1]
0x2afc: ldrb      r2, [r4, #0xb] [0b20d4e5]
0x2b00: orrs      r2, r3, r2, lsl #24 [022c93e1]
0x2b04: bne       #0x2b2c [0800001a]
0x2b08: ldr       r3, [pc, #0x2c] [2c309fe5]
0x2b0c: ldr       r3, [r3] [003093e5]
0x2b10: cmp       r3, #0 [000053e3]
0x2b14: beq       #0x2b24 [0200000a]
0x2b18: mov       r0, r5 [0500a0e1]
0x2b1c: bl        #0x2b1c [feffffeb] ; reloc=__udif_kfree/type28
0x2b20: b         #0x2b2c [010000ea]
0x2b24: mov       r0, r5 [0500a0e1]
0x2b28: bl        #0x2b28 [feffffeb] ; reloc=kfree/type28
0x2b2c: mov       r1, r4 [0410a0e1]
0x2b30: ldr       r0, [pc, #0xc] [0c009fe5]
0x2b34: bl        #0x2b34 [feffffeb] ; reloc=osal_free_msg/type28
0x2b38: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x2b3c: andeq     r0, r0, r0 [00000000] ; reloc=udif_km_debug/type2
0x2b40: andeq     r0, r0, r4, lsr r3 [34030000] ; reloc=(unnamed)/type2
0x2b44: eorseq    r4, lr, lr, asr #2 [4e413e00]
~~~

#### ListBackupData at 0x38f0 (152 bytes, ARM)

Calls:
- 0x391c -> 0x391c (Data_PrintID/type28).

Literal references:
- 0x3924 -> 0x3984; word 00000018; (unnamed)/type2.
- 0x3948 -> 0x3984; word 00000018; (unnamed)/type2.

~~~asm
0x38f0: mov       ip, sp [0dc0a0e1]
0x38f4: push      {r3, r4, r5, r6, r7, r8, fp, ip, lr, pc} [f8d92de9]
0x38f8: sub       fp, ip, #4 [04b04ce2]
0x38fc: mov       r6, #0 [0060a0e3]
0x3900: mov       r7, r0 [0070a0e1]
0x3904: mov       r4, r6 [0640a0e1]
0x3908: b         #0x3948 [0e0000ea]
0x390c: cmp       r7, #2 [020057e3]
0x3910: bne       #0x3920 [0200001a]
0x3914: uxth      r0, r5 [7500ffe6]
0x3918: orr       r0, r0, r8 [080080e1]
0x391c: bl        #0x391c [feffffeb] ; reloc=Data_PrintID/type28
0x3920: add       r5, r5, #1 [015085e2]
0x3924: ldr       r3, [pc, #0x58] [58309fe5]
0x3928: ldr       r3, [r3, #4] [043093e5]
0x392c: ldrb      r2, [r3, r6]! [0620f3e7]
0x3930: ldrb      r3, [r3, #1] [0130d3e5]
0x3934: orr       r3, r2, r3, lsl #8 [033482e1]
0x3938: cmp       r5, r3 [030055e1]
0x393c: blt       #0x390c [f2ffffba]
0x3940: add       r4, r4, #1 [014084e2]
0x3944: add       r6, r6, #6 [066086e2]
0x3948: ldr       r3, [pc, #0x34] [34309fe5]
0x394c: ldr       r3, [r3] [003093e5]
0x3950: ldrb      r1, [r3, #0x11] [1110d3e5]
0x3954: ldrb      r2, [r3, #0x10] [1020d3e5]
0x3958: orr       r2, r2, r1, lsl #8 [012482e1]
0x395c: ldrb      r1, [r3, #0x12] [1210d3e5]
0x3960: ldrb      r3, [r3, #0x13] [1330d3e5]
0x3964: orr       r2, r2, r1, lsl #16 [012882e1]
0x3968: orr       r3, r2, r3, lsl #24 [033c82e1]
0x396c: cmp       r4, r3 [030054e1]
0x3970: lsllo     r8, r4, #0x10 [0488a031]
0x3974: movlo     r5, #0 [0050a033]
0x3978: blo       #0x3924 [e9ffff3a]
0x397c: mov       r0, #0 [0000a0e3]
0x3980: ldm       sp, {r3, r4, r5, r6, r7, r8, fp, sp, pc} [f8a99de8]
0x3984: andeq     r0, r0, r8, lsl r0 [18000000] ; reloc=(unnamed)/type2
~~~

#### Data_GetBackupDataInfo at 0x3a30 (28 bytes, ARM)

Calls:
- None decoded.

Literal references:
- 0x3a3c -> 0x3a48; word 00000018; (unnamed)/type2.

~~~asm
0x3a30: mov       ip, sp [0dc0a0e1]
0x3a34: push      {fp, ip, lr, pc} [00d82de9]
0x3a38: sub       fp, ip, #4 [04b04ce2]
0x3a3c: ldr       r3, [pc, #4] [04309fe5]
0x3a40: ldr       r0, [r3, #8] [080093e5]
0x3a44: ldm       sp, {fp, sp, pc} [00a89de8]
0x3a48: andeq     r0, r0, r8, lsl r0 [18000000] ; reloc=(unnamed)/type2
~~~

#### backupfile_create_preserve_fileneme at 0x3fb8 (132 bytes, ARM)

Calls:
- 0x3fcc -> 0x3fcc (strlen/type28).
- 0x3ff0 -> 0x3ff0 (backup_logrec/type28).
- 0x4010 -> 0x4010 (strncpy/type28).
- 0x4020 -> 0x4020 (strcat/type28).

Literal references:
- 0x3fe4 -> 0x4030; word 0000041e; (unnamed)/type2.
- 0x3ffc -> 0x4034; word 0000003c; (unnamed)/type2.
- 0x4018 -> 0x4038; word 00000433; (unnamed)/type2.

~~~asm
0x3fb8: mov       ip, sp [0dc0a0e1]
0x3fbc: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x3fc0: sub       fp, ip, #4 [04b04ce2]
0x3fc4: sub       sp, sp, #8 [08d04de2]
0x3fc8: mov       r5, r0 [0050a0e1]
0x3fcc: bl        #0x3fcc [feffffeb] ; reloc=strlen/type28
0x3fd0: cmp       r0, #0x33 [330050e3]
0x3fd4: mov       r3, r0 [0030a0e1]
0x3fd8: bls       #0x3ffc [0700009a]
0x3fdc: mov       r2, #0 [0020a0e3]
0x3fe0: mov       r0, #0x81 [8100a0e3]
0x3fe4: ldr       r1, [pc, #0x44] [44109fe5]
0x3fe8: str       r2, [sp] [00208de5]
0x3fec: str       r2, [sp, #4] [04208de5]
0x3ff0: bl        #0x3ff0 [feffffeb] ; reloc=backup_logrec/type28
0x3ff4: mvn       r0, #0 [0000e0e3]
0x3ff8: b         #0x4028 [0a0000ea]
0x3ffc: ldr       r4, [pc, #0x30] [30409fe5]
0x4000: mov       r1, r5 [0510a0e1]
0x4004: mov       r2, #0x40 [4020a0e3]
0x4008: mov       r5, #0 [0050a0e3]
0x400c: mov       r0, r4 [0400a0e1]
0x4010: bl        #0x4010 [feffffeb] ; reloc=strncpy/type28
0x4014: mov       r0, r4 [0400a0e1]
0x4018: ldr       r1, [pc, #0x18] [18109fe5]
0x401c: strb      r5, [r4, #0x3f] [3f50c4e5]
0x4020: bl        #0x4020 [feffffeb] ; reloc=strcat/type28
0x4024: mov       r0, r5 [0500a0e1]
0x4028: sub       sp, fp, #0x14 [14d04be2]
0x402c: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x4030: andeq     r0, r0, lr, lsl r4 [1e040000] ; reloc=(unnamed)/type2
0x4034: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
0x4038: andeq     r0, r0, r3, lsr r4 [33040000] ; reloc=(unnamed)/type2
~~~

#### backup_check_file_existence at 0x403c (116 bytes, ARM)

Calls:
- 0x4050 -> 0x4050 (strlen/type28).
- 0x4078 -> 0x4078 (backup_logrec/type28).
- 0x408c -> 0x408c (kern_path/type28).
- 0x409c -> 0x409c (path_put/type28).

Literal references:
- 0x4064 -> 0x40ac; word 0000043f; (unnamed)/type2.

~~~asm
0x403c: mov       ip, sp [0dc0a0e1]
0x4040: push      {r4, fp, ip, lr, pc} [10d82de9]
0x4044: sub       fp, ip, #4 [04b04ce2]
0x4048: sub       sp, sp, #0x14 [14d04de2]
0x404c: mov       r4, r0 [0040a0e1]
0x4050: bl        #0x4050 [feffffeb] ; reloc=strlen/type28
0x4054: cmp       r0, #0x3f [3f0050e3]
0x4058: bls       #0x4080 [0800009a]
0x405c: mov       r2, #0 [0020a0e3]
0x4060: mov       r0, #0x81 [8100a0e3]
0x4064: ldr       r1, [pc, #0x40] [40109fe5]
0x4068: mov       r3, r2 [0230a0e1]
0x406c: str       r2, [sp] [00208de5]
0x4070: mvn       r4, #0 [0040e0e3]
0x4074: str       r2, [sp, #4] [04208de5]
0x4078: bl        #0x4078 [feffffeb] ; reloc=backup_logrec/type28
0x407c: b         #0x40a0 [070000ea]
0x4080: mov       r0, r4 [0400a0e1]
0x4084: movw      r1, #0x101 [011100e3]
0x4088: sub       r2, fp, #0x1c [1c204be2]
0x408c: bl        #0x408c [feffffeb] ; reloc=kern_path/type28
0x4090: subs      r4, r0, #0 [004050e2]
0x4094: bne       #0x40a0 [0100001a]
0x4098: sub       r0, fp, #0x1c [1c004be2]
0x409c: bl        #0x409c [feffffeb] ; reloc=path_put/type28
0x40a0: mov       r0, r4 [0400a0e1]
0x40a4: sub       sp, fp, #0x10 [10d04be2]
0x40a8: ldm       sp, {r4, fp, sp, pc} [10a89de8]
0x40ac: andeq     r0, r0, pc, lsr r4 [3f040000] ; reloc=(unnamed)/type2
~~~

#### backupfile_select_path at 0x41b0 (92 bytes, ARM)

Calls:
- 0x41c4 -> 0x40b0 (no relocation).
- 0x41d4 -> 0x40b0 (no relocation).
- 0x41f8 -> 0x41f8 (backup_logrec/type28).

Literal references:
- 0x41e8 -> 0x4208; word 00000459; (unnamed)/type2.

~~~asm
0x41b0: mov       ip, sp [0dc0a0e1]
0x41b4: push      {r4, fp, ip, lr, pc} [10d82de9]
0x41b8: sub       fp, ip, #4 [04b04ce2]
0x41bc: sub       sp, sp, #0xc [0cd04de2]
0x41c0: mov       r4, r1 [0140a0e1]
0x41c4: bl        #0x40b0 [b9ffffeb]
0x41c8: cmp       r0, #0 [000050e3]
0x41cc: beq       #0x4200 [0b00000a]
0x41d0: mov       r0, r4 [0400a0e1]
0x41d4: bl        #0x40b0 [b5ffffeb]
0x41d8: cmp       r0, #0 [000050e3]
0x41dc: beq       #0x4200 [0700000a]
0x41e0: mov       r2, #0 [0020a0e3]
0x41e4: mov       r0, #0x81 [8100a0e3]
0x41e8: ldr       r1, [pc, #0x18] [18109fe5]
0x41ec: mov       r3, r2 [0230a0e1]
0x41f0: str       r2, [sp] [00208de5]
0x41f4: str       r2, [sp, #4] [04208de5]
0x41f8: bl        #0x41f8 [feffffeb] ; reloc=backup_logrec/type28
0x41fc: mvn       r0, #4 [0400e0e3]
0x4200: sub       sp, fp, #0x10 [10d04be2]
0x4204: ldm       sp, {r4, fp, sp, pc} [10a89de8]
0x4208: andeq     r0, r0, sb, asr r4 [59040000] ; reloc=(unnamed)/type2
~~~

#### backupfile_get_filename at 0x420c (84 bytes, ARM)

Calls:
- None decoded.

Literal references:
- 0x421c -> 0x4258; word 0000003c; (unnamed)/type2.
- 0x4228 -> 0x4258; word 0000003c; (unnamed)/type2.
- 0x4238 -> 0x425c; word 0000007c; (unnamed)/type2.
- 0x4240 -> 0x4258; word 0000003c; (unnamed)/type2.

~~~asm
0x420c: mov       ip, sp [0dc0a0e1]
0x4210: push      {fp, ip, lr, pc} [00d82de9]
0x4214: sub       fp, ip, #4 [04b04ce2]
0x4218: cmp       r0, #1 [010050e3]
0x421c: ldreq     r0, [pc, #0x34] [34009f05]
0x4220: ldmeq     sp, {fp, sp, pc} [00a89d08]
0x4224: cmp       r0, #2 [020050e3]
0x4228: ldreq     r3, [pc, #0x28] [28309f05]
0x422c: ldreq     r0, [r3, #0x80] [80009305]
0x4230: ldmeq     sp, {fp, sp, pc} [00a89d08]
0x4234: cmp       r0, #3 [030050e3]
0x4238: ldreq     r0, [pc, #0x1c] [1c009f05]
0x423c: ldmeq     sp, {fp, sp, pc} [00a89d08]
0x4240: ldr       r0, [pc, #0x10] [10009fe5]
0x4244: ldr       r3, [r0, #0x84] [843090e5]
0x4248: cmp       r3, #0 [000053e3]
0x424c: addne     r0, r0, #0x40 [40008012]
0x4250: ldreq     r0, [r0, #0x80] [80009005]
0x4254: ldm       sp, {fp, sp, pc} [00a89de8]
0x4258: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
0x425c: andeq     r0, r0, ip, ror r0 [7c000000] ; reloc=(unnamed)/type2
~~~

#### backupfile_load_file at 0x4260 (460 bytes, ARM)

Calls:
- 0x42a4 -> 0x42a4 (vfs_stat/type28).
- 0x4310 -> 0x4310 (backup_logrec/type28).
- 0x4328 -> 0x4328 (vmalloc/type28).
- 0x435c -> 0x435c (filp_open/type28).
- 0x4394 -> 0x4394 (vfs_read/type28).
- 0x43a4 -> 0x43a4 (filp_close/type28).
- 0x43ec -> 0x43ec (backup_logrec/type28).
- 0x43fc -> 0x43fc (vfree/type28).

Literal references:
- 0x42c0 -> 0x4424; word 00000470; (unnamed)/type2.
- 0x42f8 -> 0x4424; word 00000470; (unnamed)/type2.
- 0x4344 -> 0x4424; word 00000470; (unnamed)/type2.
- 0x4354 -> 0x4428; word 00101000; no relocation.
- 0x4380 -> 0x4424; word 00000470; (unnamed)/type2.
- 0x43d4 -> 0x4424; word 00000470; (unnamed)/type2.

~~~asm
0x4260: mov       ip, sp [0dc0a0e1]
0x4264: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x4268: sub       fp, ip, #4 [04b04ce2]
0x426c: sub       sp, sp, #0x60 [60d04de2]
0x4270: mov       r5, r2 [0250a0e1]
0x4274: mov       r2, sp [0d20a0e1]
0x4278: mov       r4, r1 [0140a0e1]
0x427c: bic       r1, r2, #0x1fc0 [7f1dc2e3]
0x4280: bic       r1, r1, #0x3f [3f10c1e3]
0x4284: mov       r6, #0 [0060a0e3]
0x4288: mov       r2, #0 [0020a0e3]
0x428c: mov       r3, #0 [0030a0e3]
0x4290: ldr       sl, [r1, #8] [08a091e5]
0x4294: mov       r8, r0 [0080a0e1]
0x4298: str       r6, [r1, #8] [086081e5]
0x429c: sub       r1, fp, #0x7c [7c104be2]
0x42a0: strd      r2, r3, [fp, #-0x2c] [fc224be1]
0x42a4: bl        #0x42a4 [feffffeb] ; reloc=vfs_stat/type28
0x42a8: cmp       r0, #0 [000050e3]
0x42ac: beq       #0x42cc [0600000a]
0x42b0: str       r6, [sp] [00608de5]
0x42b4: mov       r0, #0x81 [8100a0e3]
0x42b8: str       r6, [sp, #4] [04608de5]
0x42bc: mov       r2, r6 [0620a0e1]
0x42c0: ldr       r1, [pc, #0x15c] [5c119fe5]
0x42c4: mov       r3, r6 [0630a0e1]
0x42c8: b         #0x4310 [100000ea]
0x42cc: ldr       ip, [r4] [00c094e5]
0x42d0: cmp       ip, #0 [00005ce3]
0x42d4: ldreq     r3, [fp, #-0x5c] [5c301b05]
0x42d8: streq     r3, [r4] [00308405]
0x42dc: beq       #0x4318 [0d00000a]
0x42e0: ldrd      r2, r3, [fp, #-0x5c] [dc254be1]
0x42e4: mov       r6, ip [0c60a0e1]
0x42e8: mov       r7, #0 [0070a0e3]
0x42ec: cmp       r2, r6 [060052e1]
0x42f0: sbcs      r1, r3, r7 [0710d3e0]
0x42f4: bge       #0x4318 [070000aa]
0x42f8: ldr       r1, [pc, #0x124] [24119fe5]
0x42fc: mov       r3, ip [0c30a0e1]
0x4300: str       r2, [sp] [00208de5]
0x4304: mov       r2, #1 [0120a0e3]
0x4308: str       r0, [sp, #4] [04008de5]
0x430c: mov       r0, #0x81 [8100a0e3]
0x4310: bl        #0x4310 [feffffeb] ; reloc=backup_logrec/type28
0x4314: b         #0x4400 [390000ea]
0x4318: cmp       r5, #0 [000055e3]
0x431c: movne     r6, r5 [0560a011]
0x4320: bne       #0x4350 [0a00001a]
0x4324: ldr       r0, [r4] [000094e5]
0x4328: bl        #0x4328 [feffffeb] ; reloc=vmalloc/type28
0x432c: subs      r6, r0, #0 [006050e2]
0x4330: bne       #0x4350 [0600001a]
0x4334: str       r5, [sp] [00508de5]
0x4338: add       r0, r0, #0x81 [810080e2]
0x433c: str       r5, [sp, #4] [04508de5]
0x4340: mov       r2, #2 [0220a0e3]
0x4344: ldr       r1, [pc, #0xd8] [d8109fe5]
0x4348: mov       r3, r5 [0530a0e1]
0x434c: b         #0x4310 [efffffea]
0x4350: mov       r0, r8 [0800a0e1]
0x4354: ldr       r1, [pc, #0xcc] [cc109fe5]
0x4358: mov       r2, #0x1a4 [692fa0e3]
0x435c: bl        #0x435c [feffffeb] ; reloc=filp_open/type28
0x4360: cmn       r0, #0x1000 [010a70e3]
0x4364: mov       r7, r0 [0070a0e1]
0x4368: bls       #0x4388 [0600009a]
0x436c: mov       r3, #0 [0030a0e3]
0x4370: mov       r0, #0x81 [8100a0e3]
0x4374: str       r3, [sp] [00308de5]
0x4378: mov       r2, #3 [0320a0e3]
0x437c: str       r3, [sp, #4] [04308de5]
0x4380: ldr       r1, [pc, #0x9c] [9c109fe5]
0x4384: b         #0x43ec [180000ea]
0x4388: ldr       r2, [r4] [002094e5]
0x438c: sub       r3, fp, #0x2c [2c304be2]
0x4390: mov       r1, r6 [0610a0e1]
0x4394: bl        #0x4394 [feffffeb] ; reloc=vfs_read/type28
0x4398: mov       r1, #0 [0010a0e3]
0x439c: mov       r8, r0 [0080a0e1]
0x43a0: mov       r0, r7 [0700a0e1]
0x43a4: bl        #0x43a4 [feffffeb] ; reloc=filp_close/type28
0x43a8: ldr       r2, [r4] [002094e5]
0x43ac: mov       r0, r8 [0800a0e1]
0x43b0: asr       r1, r0, #0x1f [c01fa0e1]
0x43b4: mov       r3, #0 [0030a0e3]
0x43b8: cmp       r1, r3 [030051e1]
0x43bc: cmpeq     r0, r2 [02005001]
0x43c0: moveq     r2, sp [0d20a001]
0x43c4: biceq     r3, r2, #0x1fc0 [7f3dc203]
0x43c8: beq       #0x4410 [1000000a]
0x43cc: ldr       r3, [fp, #-0x5c] [5c301be5]
0x43d0: mov       r0, #0x81 [8100a0e3]
0x43d4: ldr       r1, [pc, #0x48] [48109fe5]
0x43d8: mov       r2, #4 [0420a0e3]
0x43dc: str       r3, [sp] [00308de5]
0x43e0: mov       r3, #0 [0030a0e3]
0x43e4: str       r3, [sp, #4] [04308de5]
0x43e8: mov       r3, r8 [0830a0e1]
0x43ec: bl        #0x43ec [feffffeb] ; reloc=backup_logrec/type28
0x43f0: cmp       r5, #0 [000055e3]
0x43f4: bne       #0x4400 [0100001a]
0x43f8: mov       r0, r6 [0600a0e1]
0x43fc: bl        #0x43fc [feffffeb] ; reloc=vfree/type28
0x4400: mov       r1, sp [0d10a0e1]
0x4404: mov       r6, #0 [0060a0e3]
0x4408: bic       r3, r1, #0x1fc0 [7f3dc1e3]
0x440c: str       r6, [r4] [006084e5]
0x4410: bic       r3, r3, #0x3f [3f30c3e3]
0x4414: mov       r0, r6 [0600a0e1]
0x4418: str       sl, [r3, #8] [08a083e5]
0x441c: sub       sp, fp, #0x24 [24d04be2]
0x4420: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x4424: andeq     r0, r0, r0, ror r4 [70040000] ; reloc=(unnamed)/type2
0x4428: andseq    r1, r0, r0 [00101000]
~~~

#### backupfile_release_load_mem at 0x442c (20 bytes, ARM)

Calls:
- 0x4438 -> 0x4438 (vfree/type28).

Literal references:
- None decoded.

~~~asm
0x442c: mov       ip, sp [0dc0a0e1]
0x4430: push      {fp, ip, lr, pc} [00d82de9]
0x4434: sub       fp, ip, #4 [04b04ce2]
0x4438: bl        #0x4438 [feffffeb] ; reloc=vfree/type28
0x443c: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backupfile_get_file_datasize at 0x4440 (120 bytes, ARM)

Calls:
- 0x4470 -> 0x4470 (vfs_stat/type28).
- 0x44a0 -> 0x44a0 (backup_logrec/type28).

Literal references:
- 0x448c -> 0x44b4; word 00000485; (unnamed)/type2.

~~~asm
0x4440: mov       ip, sp [0dc0a0e1]
0x4444: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x4448: sub       fp, ip, #4 [04b04ce2]
0x444c: sub       sp, sp, #0x58 [58d04de2]
0x4450: mov       r3, sp [0d30a0e1]
0x4454: mov       r5, r1 [0150a0e1]
0x4458: bic       r6, r3, #0x1fc0 [7f6dc3e3]
0x445c: mov       r4, #0 [0040a0e3]
0x4460: bic       r6, r6, #0x3f [3f60c6e3]
0x4464: sub       r1, fp, #0x6c [6c104be2]
0x4468: ldr       r7, [r6, #8] [087096e5]
0x446c: str       r4, [r6, #8] [084086e5]
0x4470: bl        #0x4470 [feffffeb] ; reloc=vfs_stat/type28
0x4474: cmp       r0, #0 [000050e3]
0x4478: ldreq     r3, [fp, #-0x4c] [4c301b05]
0x447c: streq     r3, [r5] [00308505]
0x4480: streq     r7, [r6, #8] [08708605]
0x4484: beq       #0x44ac [0800000a]
0x4488: mov       r0, #0x81 [8100a0e3]
0x448c: ldr       r1, [pc, #0x20] [20109fe5]
0x4490: mov       r2, r4 [0420a0e1]
0x4494: mov       r3, r4 [0430a0e1]
0x4498: str       r4, [sp] [00408de5]
0x449c: str       r4, [sp, #4] [04408de5]
0x44a0: bl        #0x44a0 [feffffeb] ; reloc=backup_logrec/type28
0x44a4: mvn       r0, #0 [0000e0e3]
0x44a8: str       r4, [r5] [004085e5]
0x44ac: sub       sp, fp, #0x1c [1cd04be2]
0x44b0: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x44b4: andeq     r0, r0, r5, lsl #9 [85040000] ; reloc=(unnamed)/type2
~~~

#### backupfile_init at 0x44b8 (224 bytes, ARM)

Calls:
- 0x44e8 -> 0x44e8 (backupfile_load_file/type28).
- 0x44f8 -> 0x44f8 (Data_GetCookie/type28).
- 0x4524 -> 0x4524 (arch_phys_to_cache/type28).
- 0x4530 -> 0x4530 (backupfile_release_load_mem/type28).
- 0x4550 -> 0x4550 (backupfile_load_file/type28).
- 0x4564 -> 0x4564 (Data_init/type28).
- 0x4578 -> 0x4578 (Data_GetCookie/type28).

Literal references:
- 0x44fc -> 0x4594; word aaaaaaaa; no relocation.
- 0x457c -> 0x4594; word aaaaaaaa; no relocation.

~~~asm
0x44b8: mov       ip, sp [0dc0a0e1]
0x44bc: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x44c0: sub       fp, ip, #4 [04b04ce2]
0x44c4: sub       sp, sp, #8 [08d04de2]
0x44c8: mov       r6, r1 [0160a0e1]
0x44cc: sub       r1, fp, #0x1c [1c104be2]
0x44d0: mov       r4, #0 [0040a0e3]
0x44d4: mov       r3, #0x100 [013ca0e3]
0x44d8: mov       r2, r4 [0420a0e1]
0x44dc: str       r3, [r1, #-8]! [083021e5]
0x44e0: str       r4, [fp, #-0x20] [20400be5]
0x44e4: mov       r5, r0 [0050a0e1]
0x44e8: bl        #0x44e8 [feffffeb] ; reloc=backupfile_load_file/type28
0x44ec: subs      r7, r0, #0 [007050e2]
0x44f0: moveq     r4, r7 [0740a001]
0x44f4: beq       #0x4588 [2300000a]
0x44f8: bl        #0x44f8 [feffffeb] ; reloc=Data_GetCookie/type28
0x44fc: ldr       r3, [pc, #0x90] [90309fe5]
0x4500: cmp       r0, r3 [030050e1]
0x4504: bne       #0x4588 [1f00001a]
0x4508: ldrb      r2, [r7, #1] [0120d7e5]
0x450c: ldrb      r3, [r7] [0030d7e5]
0x4510: ldrb      r0, [r7, #3] [0300d7e5]
0x4514: orr       r3, r3, r2, lsl #8 [023483e1]
0x4518: ldrb      r2, [r7, #2] [0220d7e5]
0x451c: orr       r3, r3, r2, lsl #16 [023883e1]
0x4520: orr       r0, r3, r0, lsl #24 [000c83e1]
0x4524: bl        #0x4524 [feffffeb] ; reloc=arch_phys_to_cache/type28
0x4528: mov       r4, r0 [0040a0e1]
0x452c: mov       r0, r7 [0700a0e1]
0x4530: bl        #0x4530 [feffffeb] ; reloc=backupfile_release_load_mem/type28
0x4534: cmp       r4, #0 [000054e3]
0x4538: beq       #0x4588 [1200000a]
0x453c: cmp       r6, #1 [010056e3]
0x4540: bne       #0x4560 [0600001a]
0x4544: mov       r2, r4 [0420a0e1]
0x4548: mov       r0, r5 [0500a0e1]
0x454c: sub       r1, fp, #0x20 [20104be2]
0x4550: bl        #0x4550 [feffffeb] ; reloc=backupfile_load_file/type28
0x4554: cmp       r0, #0 [000050e3]
0x4558: moveq     r4, r0 [0040a001]
0x455c: beq       #0x4588 [0900000a]
0x4560: mov       r0, r4 [0400a0e1]
0x4564: bl        #0x4564 [feffffeb] ; reloc=Data_init/type28
0x4568: cmp       r0, #0 [000050e3]
0x456c: movne     r4, #0 [0040a013]
0x4570: bne       #0x4588 [0400001a]
0x4574: mov       r0, r4 [0400a0e1]
0x4578: bl        #0x4578 [feffffeb] ; reloc=Data_GetCookie/type28
0x457c: ldr       r3, [pc, #0x10] [10309fe5]
0x4580: cmp       r0, r3 [030050e1]
0x4584: movne     r4, #0 [0040a013]
0x4588: mov       r0, r4 [0400a0e1]
0x458c: sub       sp, fp, #0x1c [1cd04be2]
0x4590: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x4594: bge       #0xfeaaf044 [aaaaaaaa]
~~~

#### backupfile_load at 0x4614 (248 bytes, ARM)

Calls:
- 0x4644 -> 0x4644 (backupfile_load_file/type28).
- 0x4658 -> 0x4658 (backupfile_load_file/type28).
- 0x466c -> 0x466c (Data_check/type28).
- 0x4680 -> 0x4598 (no relocation).
- 0x4690 -> 0x4690 (Data_GetCount/type28).
- 0x46b0 -> 0x4598 (no relocation).
- 0x46c0 -> 0x46c0 (Data_GetCount/type28).
- 0x46e8 -> 0x46e8 (backupfile_release_load_mem/type28).
- 0x46f8 -> 0x46f8 (backupfile_release_load_mem/type28).

Literal references:
- 0x4624 -> 0x4708; word 0000003c; (unnamed)/type2.

~~~asm
0x4614: mov       ip, sp [0dc0a0e1]
0x4618: push      {r4, r5, r6, r7, fp, ip, lr, pc} [f0d82de9]
0x461c: sub       fp, ip, #4 [04b04ce2]
0x4620: sub       sp, sp, #8 [08d04de2]
0x4624: ldr       r4, [pc, #0xdc] [dc409fe5]
0x4628: sub       r5, fp, #0x1c [1c504be2]
0x462c: mov       r3, #0x100 [013ca0e3]
0x4630: mov       r2, #0 [0020a0e3]
0x4634: str       r3, [r5, #-4]! [043025e5]
0x4638: mov       r7, r0 [0070a0e1]
0x463c: mov       r1, r5 [0510a0e1]
0x4640: ldr       r0, [r4, #0x80] [800094e5]
0x4644: bl        #0x4644 [feffffeb] ; reloc=backupfile_load_file/type28
0x4648: mov       r1, r5 [0510a0e1]
0x464c: mov       r2, #0 [0020a0e3]
0x4650: mov       r6, r0 [0060a0e1]
0x4654: add       r0, r4, #0x40 [400084e2]
0x4658: bl        #0x4658 [feffffeb] ; reloc=backupfile_load_file/type28
0x465c: mov       r2, #0 [0020a0e3]
0x4660: mov       r5, r0 [0050a0e1]
0x4664: mov       r0, r6 [0600a0e1]
0x4668: mov       r1, r5 [0510a0e1]
0x466c: bl        #0x466c [feffffeb] ; reloc=Data_check/type28
0x4670: cmp       r0, #1 [010050e3]
0x4674: bne       #0x46a0 [0900001a]
0x4678: mov       r1, r7 [0710a0e1]
0x467c: ldr       r0, [r4, #0x80] [800094e5]
0x4680: bl        #0x4598 [c4ffffeb]
0x4684: subs      r7, r0, #0 [007050e2]
0x4688: bne       #0x46d8 [1200001a]
0x468c: mov       r0, r6 [0600a0e1]
0x4690: bl        #0x4690 [feffffeb] ; reloc=Data_GetCount/type28
0x4694: str       r7, [r4, #0x84] [847084e5]
0x4698: str       r0, [r4, #0x88] [880084e5]
0x469c: b         #0x46d0 [0b0000ea]
0x46a0: cmp       r0, #2 [020050e3]
0x46a4: bne       #0x46d8 [0b00001a]
0x46a8: mov       r1, r7 [0710a0e1]
0x46ac: add       r0, r4, #0x40 [400084e2]
0x46b0: bl        #0x4598 [b8ffffeb]
0x46b4: subs      r7, r0, #0 [007050e2]
0x46b8: bne       #0x46d8 [0600001a]
0x46bc: mov       r0, r5 [0500a0e1]
0x46c0: bl        #0x46c0 [feffffeb] ; reloc=Data_GetCount/type28
0x46c4: mov       r3, #1 [0130a0e3]
0x46c8: str       r3, [r4, #0x84] [843084e5]
0x46cc: str       r0, [r4, #0x88] [880084e5]
0x46d0: mov       r4, r7 [0740a0e1]
0x46d4: b         #0x46dc [000000ea]
0x46d8: mvn       r4, #4 [0440e0e3]
0x46dc: cmp       r6, #0 [000056e3]
0x46e0: beq       #0x46ec [0100000a]
0x46e4: mov       r0, r6 [0600a0e1]
0x46e8: bl        #0x46e8 [feffffeb] ; reloc=backupfile_release_load_mem/type28
0x46ec: cmp       r5, #0 [000055e3]
0x46f0: beq       #0x46fc [0100000a]
0x46f4: mov       r0, r5 [0500a0e1]
0x46f8: bl        #0x46f8 [feffffeb] ; reloc=backupfile_release_load_mem/type28
0x46fc: mov       r0, r4 [0400a0e1]
0x4700: sub       sp, fp, #0x1c [1cd04be2]
0x4704: ldm       sp, {r4, r5, r6, r7, fp, sp, pc} [f0a89de8]
0x4708: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
~~~

#### backupfile_writeCmp_check at 0x470c (84 bytes, ARM)

Calls:
- 0x472c -> 0x472c (backupfile_load_file/type28).
- 0x473c -> 0x473c (Data_GetWriteComp/type28).
- 0x4750 -> 0x4750 (backupfile_release_load_mem/type28).

Literal references:
- None decoded.

~~~asm
0x470c: mov       ip, sp [0dc0a0e1]
0x4710: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x4714: sub       fp, ip, #4 [04b04ce2]
0x4718: sub       sp, sp, #8 [08d04de2]
0x471c: sub       r1, fp, #0x14 [14104be2]
0x4720: mov       r3, #0x100 [013ca0e3]
0x4724: mov       r2, #0 [0020a0e3]
0x4728: str       r3, [r1, #-4]! [043021e5]
0x472c: bl        #0x472c [feffffeb] ; reloc=backupfile_load_file/type28
0x4730: subs      r5, r0, #0 [005050e2]
0x4734: mvneq     r4, #4 [0440e003]
0x4738: beq       #0x4754 [0500000a]
0x473c: bl        #0x473c [feffffeb] ; reloc=Data_GetWriteComp/type28
0x4740: cmp       r0, #1 [010050e3]
0x4744: mov       r0, r5 [0500a0e1]
0x4748: mvnne     r4, #4 [0440e013]
0x474c: moveq     r4, #0 [0040a003]
0x4750: bl        #0x4750 [feffffeb] ; reloc=backupfile_release_load_mem/type28
0x4754: mov       r0, r4 [0400a0e1]
0x4758: sub       sp, fp, #0x14 [14d04be2]
0x475c: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
~~~

#### backupfile_save at 0x4760 (368 bytes, ARM)

Calls:
- 0x476c -> 0x476c (Data_GetHeader/type28).
- 0x4774 -> 0x4774 (Data_GetHeaderSize/type28).
- 0x477c -> 0x477c (wbi_drop/type28).
- 0x478c -> 0x478c (printk/type28).
- 0x479c -> 0x479c (__bug/type28).
- 0x47c8 -> 0x47c8 (Data_CheckOut/type28).
- 0x47dc -> 0x3e7c (no relocation).
- 0x47f4 -> 0x47f4 (Data_SetCount/type28).
- 0x47fc -> 0x47fc (Data_CheckIn/type28).
- 0x4808 -> 0x4808 (Data_CalChecksum/type28).
- 0x4814 -> 0x4814 (Data_SetChecksum/type28).
- 0x4828 -> 0x3e7c (no relocation).
- 0x483c -> 0x483c (Data_CheckOut/type28).
- 0x4850 -> 0x3e7c (no relocation).
- 0x4868 -> 0x4868 (Data_SetCount/type28).
- 0x4870 -> 0x4870 (Data_CheckIn/type28).
- 0x487c -> 0x487c (Data_CalChecksum/type28).
- 0x4888 -> 0x4888 (Data_SetChecksum/type28).
- 0x489c -> 0x3e7c (no relocation).
- 0x48ac -> 0x48ac (backupfile_load/type28).

Literal references:
- 0x4788 -> 0x48b8; word 000004bd; (unnamed)/type2.
- 0x4794 -> 0x48bc; word 000004cf; (unnamed)/type2.
- 0x47a0 -> 0x48c0; word 00000000; Backup_bin_start/type2.
- 0x47b0 -> 0x48c4; word 0000003c; (unnamed)/type2.
- 0x47b4 -> 0x48c8; word 00000000; Backup_bin_size/type2.
- 0x47d0 -> 0x48cc; word 00101041; no relocation.
- 0x481c -> 0x48cc; word 00101041; no relocation.
- 0x4844 -> 0x48cc; word 00101041; no relocation.
- 0x4890 -> 0x48cc; word 00101041; no relocation.

~~~asm
0x4760: mov       ip, sp [0dc0a0e1]
0x4764: push      {r3, r4, r5, r6, r7, r8, fp, ip, lr, pc} [f8d92de9]
0x4768: sub       fp, ip, #4 [04b04ce2]
0x476c: bl        #0x476c [feffffeb] ; reloc=Data_GetHeader/type28
0x4770: mov       r4, r0 [0040a0e1]
0x4774: bl        #0x4774 [feffffeb] ; reloc=Data_GetHeaderSize/type28
0x4778: mov       r7, r0 [0070a0e1]
0x477c: bl        #0x477c [feffffeb] ; reloc=wbi_drop/type28
0x4780: cmp       r0, #0 [000050e3]
0x4784: beq       #0x47a0 [0500000a]
0x4788: ldr       r0, [pc, #0x128] [28019fe5]
0x478c: bl        #0x478c [feffffeb] ; reloc=printk/type28
0x4790: push      {r0, r1, r2, r3} [0f002de9]
0x4794: ldr       r0, [pc, #0x120] [20019fe5]
0x4798: movw      r1, #0x249 [491200e3]
0x479c: bl        #0x479c [feffffeb] ; reloc=__bug/type28
0x47a0: ldr       r8, [pc, #0x118] [18819fe5]
0x47a4: ldr       r3, [r8] [003098e5]
0x47a8: cmp       r3, #0 [000053e3]
0x47ac: beq       #0x48a8 [3d00000a]
0x47b0: ldr       r5, [pc, #0x10c] [0c519fe5]
0x47b4: ldr       r6, [pc, #0x10c] [0c619fe5]
0x47b8: ldr       r3, [r5, #0x84] [843095e5]
0x47bc: cmp       r3, #0 [000053e3]
0x47c0: bne       #0x4838 [1c00001a]
0x47c4: mov       r0, r4 [0400a0e1]
0x47c8: bl        #0x47c8 [feffffeb] ; reloc=Data_CheckOut/type28
0x47cc: add       r0, r5, #0x40 [400085e2]
0x47d0: ldr       r1, [pc, #0xf4] [f4109fe5]
0x47d4: ldr       r2, [r8] [002098e5]
0x47d8: ldr       r3, [r6] [003096e5]
0x47dc: bl        #0x3e7c [a6fdffeb]
0x47e0: cmp       r0, #0 [000050e3]
0x47e4: ldmne     sp, {r3, r4, r5, r6, r7, r8, fp, sp, pc} [f8a99d18]
0x47e8: ldr       r1, [r5, #0x88] [881095e5]
0x47ec: mov       r0, r4 [0400a0e1]
0x47f0: add       r1, r1, #1 [011081e2]
0x47f4: bl        #0x47f4 [feffffeb] ; reloc=Data_SetCount/type28
0x47f8: mov       r0, r4 [0400a0e1]
0x47fc: bl        #0x47fc [feffffeb] ; reloc=Data_CheckIn/type28
0x4800: ldr       r1, [r6] [001096e5]
0x4804: mov       r0, r4 [0400a0e1]
0x4808: bl        #0x4808 [feffffeb] ; reloc=Data_CalChecksum/type28
0x480c: mov       r1, r0 [0010a0e1]
0x4810: mov       r0, r4 [0400a0e1]
0x4814: bl        #0x4814 [feffffeb] ; reloc=Data_SetChecksum/type28
0x4818: add       r0, r5, #0x40 [400085e2]
0x481c: ldr       r1, [pc, #0xa8] [a8109fe5]
0x4820: mov       r2, r4 [0420a0e1]
0x4824: mov       r3, r7 [0730a0e1]
0x4828: bl        #0x3e7c [93fdffeb]
0x482c: cmp       r0, #0 [000050e3]
0x4830: beq       #0x48a8 [1c00000a]
0x4834: ldm       sp, {r3, r4, r5, r6, r7, r8, fp, sp, pc} [f8a99de8]
0x4838: mov       r0, r4 [0400a0e1]
0x483c: bl        #0x483c [feffffeb] ; reloc=Data_CheckOut/type28
0x4840: ldr       r0, [r5, #0x80] [800095e5]
0x4844: ldr       r1, [pc, #0x80] [80109fe5]
0x4848: ldr       r2, [r8] [002098e5]
0x484c: ldr       r3, [r6] [003096e5]
0x4850: bl        #0x3e7c [89fdffeb]
0x4854: cmp       r0, #0 [000050e3]
0x4858: ldmne     sp, {r3, r4, r5, r6, r7, r8, fp, sp, pc} [f8a99d18]
0x485c: ldr       r1, [r5, #0x88] [881095e5]
0x4860: mov       r0, r4 [0400a0e1]
0x4864: add       r1, r1, #1 [011081e2]
0x4868: bl        #0x4868 [feffffeb] ; reloc=Data_SetCount/type28
0x486c: mov       r0, r4 [0400a0e1]
0x4870: bl        #0x4870 [feffffeb] ; reloc=Data_CheckIn/type28
0x4874: ldr       r1, [r6] [001096e5]
0x4878: mov       r0, r4 [0400a0e1]
0x487c: bl        #0x487c [feffffeb] ; reloc=Data_CalChecksum/type28
0x4880: mov       r1, r0 [0010a0e1]
0x4884: mov       r0, r4 [0400a0e1]
0x4888: bl        #0x4888 [feffffeb] ; reloc=Data_SetChecksum/type28
0x488c: ldr       r0, [r5, #0x80] [800095e5]
0x4890: ldr       r1, [pc, #0x34] [34109fe5]
0x4894: mov       r2, r4 [0420a0e1]
0x4898: mov       r3, r7 [0730a0e1]
0x489c: bl        #0x3e7c [76fdffeb]
0x48a0: cmp       r0, #0 [000050e3]
0x48a4: ldmne     sp, {r3, r4, r5, r6, r7, r8, fp, sp, pc} [f8a99d18]
0x48a8: mov       r0, #0 [0000a0e3]
0x48ac: bl        #0x48ac [feffffeb] ; reloc=backupfile_load/type28
0x48b0: mov       r0, #0 [0000a0e3]
0x48b4: ldm       sp, {r3, r4, r5, r6, r7, r8, fp, sp, pc} [f8a99de8]
0x48b8: strheq    r0, [r0], -sp [bd040000] ; reloc=(unnamed)/type2
0x48bc: andeq     r0, r0, pc, asr #9 [cf040000] ; reloc=(unnamed)/type2
0x48c0: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_start/type2
0x48c4: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
0x48c8: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_size/type2
0x48cc: andseq    r1, r0, r1, asr #32 [41101000]
~~~

#### backupfile_save_file at 0x48d0 (808 bytes, ARM)

Calls:
- 0x48ec -> 0x48ec (Data_GetHeader/type28).
- 0x48f4 -> 0x48f4 (Data_GetHeaderSize/type28).
- 0x4900 -> 0x4900 (Data_GetID1/type28).
- 0x4908 -> 0x4908 (wbi_drop/type28).
- 0x4918 -> 0x4918 (printk/type28).
- 0x4930 -> 0x4930 (__bug/type28).
- 0x4980 -> 0x4980 (backup_logrec/type28).
- 0x49b4 -> 0x49b4 (Data_CheckOut/type28).
- 0x49d8 -> 0x3e7c (no relocation).
- 0x4a08 -> 0x4a08 (backup_logrec/type28).
- 0x4a20 -> 0x4a20 (Data_SetCount/type28).
- 0x4a28 -> 0x4a28 (Data_CheckIn/type28).
- 0x4a30 -> 0x4a30 (Data_SetWriteComp/type28).
- 0x4a40 -> 0x4a40 (Data_SetID1/type28).
- 0x4a4c -> 0x4a4c (Data_CalChecksum/type28).
- 0x4a58 -> 0x4a58 (Data_SetChecksum/type28).
- 0x4a6c -> 0x3e7c (no relocation).
- 0x4aec -> 0x4aec (Data_CheckOut/type28).
- 0x4b10 -> 0x3e7c (no relocation).
- 0x4b4c -> 0x4b4c (Data_SetCount/type28).
- 0x4b54 -> 0x4b54 (Data_CheckIn/type28).
- 0x4b5c -> 0x4b5c (Data_SetWriteComp/type28).
- 0x4b6c -> 0x4b6c (Data_SetID1/type28).
- 0x4b78 -> 0x4b78 (Data_CalChecksum/type28).
- 0x4b84 -> 0x4b84 (Data_SetChecksum/type28).
- 0x4b98 -> 0x3e7c (no relocation).
- 0x4bc0 -> 0x4bc0 (backup_logrec/type28).
- 0x4bc8 -> 0x4bc8 (backupfile_load/type28).

Literal references:
- 0x4914 -> 0x4bd8; word 000004bd; (unnamed)/type2.
- 0x4928 -> 0x4bdc; word 000004cf; (unnamed)/type2.
- 0x4948 -> 0x4be0; word 0000053a; (unnamed)/type2.
- 0x4968 -> 0x4be0; word 0000053a; (unnamed)/type2.
- 0x4994 -> 0x4be4; word 0000003c; (unnamed)/type2.
- 0x49b8 -> 0x4be8; word 00000000; Backup_bin_size/type2.
- 0x49d0 -> 0x4bec; word 00101041; no relocation.
- 0x49d4 -> 0x4bf0; word 00101241; no relocation.
- 0x4a00 -> 0x4be0; word 0000053a; (unnamed)/type2.
- 0x4a10 -> 0x4be4; word 0000003c; (unnamed)/type2.
- 0x4a60 -> 0x4bec; word 00101041; no relocation.
- 0x4a88 -> 0x4be0; word 0000053a; (unnamed)/type2.
- 0x4ab0 -> 0x4be4; word 0000003c; (unnamed)/type2.
- 0x4abc -> 0x4be0; word 0000053a; (unnamed)/type2.
- 0x4adc -> 0x4be4; word 0000003c; (unnamed)/type2.
- 0x4ae4 -> 0x4bf4; word 0000007c; (unnamed)/type2.
- 0x4af0 -> 0x4be8; word 00000000; Backup_bin_size/type2.
- 0x4b08 -> 0x4bec; word 00101041; no relocation.
- 0x4b0c -> 0x4bf0; word 00101241; no relocation.
- 0x4b34 -> 0x4be0; word 0000053a; (unnamed)/type2.
- 0x4b3c -> 0x4be4; word 0000003c; (unnamed)/type2.
- 0x4b8c -> 0x4bec; word 00101041; no relocation.
- 0x4ba4 -> 0x4be0; word 0000053a; (unnamed)/type2.

~~~asm
0x48d0: mov       ip, sp [0dc0a0e1]
0x48d4: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x48d8: sub       fp, ip, #4 [04b04ce2]
0x48dc: sub       sp, sp, #0xc [0cd04de2]
0x48e0: mov       r4, r1 [0140a0e1]
0x48e4: mov       r5, r2 [0250a0e1]
0x48e8: mov       r6, r0 [0060a0e1]
0x48ec: bl        #0x48ec [feffffeb] ; reloc=Data_GetHeader/type28
0x48f0: mov       r8, r0 [0080a0e1]
0x48f4: bl        #0x48f4 [feffffeb] ; reloc=Data_GetHeaderSize/type28
0x48f8: mov       r7, r0 [0070a0e1]
0x48fc: mov       r0, r8 [0800a0e1]
0x4900: bl        #0x4900 [feffffeb] ; reloc=Data_GetID1/type28
0x4904: mov       sb, r0 [0090a0e1]
0x4908: bl        #0x4908 [feffffeb] ; reloc=wbi_drop/type28
0x490c: cmp       r0, #0 [000050e3]
0x4910: beq       #0x4950 [0e00000a]
0x4914: ldr       r0, [pc, #0x2bc] [bc029fe5]
0x4918: bl        #0x4918 [feffffeb] ; reloc=printk/type28
0x491c: tst       r6, #0x80 [800016e3]
0x4920: beq       #0x4934 [0300000a]
0x4924: push      {r0, r1, r2, r3} [0f002de9]
0x4928: ldr       r0, [pc, #0x2ac] [ac029fe5]
0x492c: movw      r1, #0x285 [851200e3]
0x4930: bl        #0x4930 [feffffeb] ; reloc=__bug/type28
0x4934: mov       r3, #0 [0030a0e3]
0x4938: mov       r0, #0x81 [8100a0e3]
0x493c: str       r3, [sp] [00308de5]
0x4940: mov       r2, #0xff [ff20a0e3]
0x4944: str       r3, [sp, #4] [04308de5]
0x4948: ldr       r1, [pc, #0x290] [90129fe5]
0x494c: b         #0x4ad4 [600000ea]
0x4950: rsbs      r3, r4, #1 [013074e2]
0x4954: movlo     r3, #0 [0030a033]
0x4958: cmp       r5, r7 [070055e1]
0x495c: orrlo     r3, r3, #1 [01308333]
0x4960: cmp       r3, #0 [000053e3]
0x4964: beq       #0x498c [0800000a]
0x4968: ldr       r1, [pc, #0x270] [70129fe5]
0x496c: mov       r2, #1 [0120a0e3]
0x4970: str       r0, [sp, #4] [04008de5]
0x4974: mov       r3, r5 [0530a0e1]
0x4978: mov       r0, #0x81 [8100a0e3]
0x497c: str       r7, [sp] [00708de5]
0x4980: bl        #0x4980 [feffffeb] ; reloc=backup_logrec/type28
0x4984: mvn       r8, #4 [0480e0e3]
0x4988: b         #0x4bcc [8f0000ea]
0x498c: ands      r6, r6, #0x7f [7f6016e2]
0x4990: bne       #0x4a94 [3f00001a]
0x4994: ldr       r8, [pc, #0x248] [48829fe5]
0x4998: mov       r0, r4 [0400a0e1]
0x499c: ldr       r3, [r8, #0x84] [843098e5]
0x49a0: cmp       r3, #0 [000053e3]
0x49a4: addeq     r8, r8, #0x40 [40808802]
0x49a8: movne     r6, #3 [0360a013]
0x49ac: ldrne     r8, [r8, #0x80] [80809815]
0x49b0: moveq     r6, #2 [0260a003]
0x49b4: bl        #0x49b4 [feffffeb] ; reloc=Data_CheckOut/type28
0x49b8: ldr       r3, [pc, #0x228] [28329fe5]
0x49bc: mov       r0, r8 [0800a0e1]
0x49c0: mov       r2, r4 [0420a0e1]
0x49c4: ldr       r3, [r3] [003093e5]
0x49c8: cmp       r5, r3 [030055e1]
0x49cc: mov       r3, r5 [0530a0e1]
0x49d0: ldreq     r1, [pc, #0x214] [14129f05]
0x49d4: ldrne     r1, [pc, #0x214] [14129f15]
0x49d8: bl        #0x3e7c [27fdffeb]
0x49dc: cmp       r0, #0 [000050e3]
0x49e0: mov       sl, r0 [00a0a0e1]
0x49e4: beq       #0x4a10 [0900000a]
0x49e8: mov       r3, #0 [0030a0e3]
0x49ec: mov       r0, #0x81 [8100a0e3]
0x49f0: str       r3, [sp] [00308de5]
0x49f4: mov       r2, #2 [0220a0e3]
0x49f8: str       r3, [sp, #4] [04308de5]
0x49fc: mov       r3, r5 [0530a0e1]
0x4a00: ldr       r1, [pc, #0x1d8] [d8119fe5]
0x4a04: mov       r8, sl [0a80a0e1]
0x4a08: bl        #0x4a08 [feffffeb] ; reloc=backup_logrec/type28
0x4a0c: b         #0x4bcc [6e0000ea]
0x4a10: ldr       r3, [pc, #0x1cc] [cc319fe5]
0x4a14: mov       r0, r4 [0400a0e1]
0x4a18: ldr       r1, [r3, #0x88] [881093e5]
0x4a1c: add       r1, r1, #1 [011081e2]
0x4a20: bl        #0x4a20 [feffffeb] ; reloc=Data_SetCount/type28
0x4a24: mov       r0, r4 [0400a0e1]
0x4a28: bl        #0x4a28 [feffffeb] ; reloc=Data_CheckIn/type28
0x4a2c: mov       r0, r4 [0400a0e1]
0x4a30: bl        #0x4a30 [feffffeb] ; reloc=Data_SetWriteComp/type28
0x4a34: cmp       sb, #1 [010059e3]
0x4a38: bne       #0x4a44 [0100001a]
0x4a3c: mov       r0, r4 [0400a0e1]
0x4a40: bl        #0x4a40 [feffffeb] ; reloc=Data_SetID1/type28
0x4a44: mov       r1, r5 [0510a0e1]
0x4a48: mov       r0, r4 [0400a0e1]
0x4a4c: bl        #0x4a4c [feffffeb] ; reloc=Data_CalChecksum/type28
0x4a50: mov       r1, r0 [0010a0e1]
0x4a54: mov       r0, r4 [0400a0e1]
0x4a58: bl        #0x4a58 [feffffeb] ; reloc=Data_SetChecksum/type28
0x4a5c: mov       r0, r8 [0800a0e1]
0x4a60: ldr       r1, [pc, #0x184] [84119fe5]
0x4a64: mov       r2, r4 [0420a0e1]
0x4a68: mov       r3, r7 [0730a0e1]
0x4a6c: bl        #0x3e7c [02fdffeb]
0x4a70: subs      r8, r0, #0 [008050e2]
0x4a74: beq       #0x4a94 [0600000a]
0x4a78: mov       r3, #0 [0030a0e3]
0x4a7c: str       r7, [sp] [00708de5]
0x4a80: str       r3, [sp, #4] [04308de5]
0x4a84: mov       r0, #0x81 [8100a0e3]
0x4a88: ldr       r1, [pc, #0x150] [50119fe5]
0x4a8c: mov       r2, #3 [0320a0e3]
0x4a90: b         #0x4bbc [490000ea]
0x4a94: cmp       r6, #2 [020056e3]
0x4a98: beq       #0x4ab0 [0400000a]
0x4a9c: cmp       r6, #3 [030056e3]
0x4aa0: beq       #0x4ae4 [0f00000a]
0x4aa4: cmp       r6, #1 [010056e3]
0x4aa8: bne       #0x4abc [0300001a]
0x4aac: b         #0x4adc [0a0000ea]
0x4ab0: ldr       r3, [pc, #0x12c] [2c319fe5]
0x4ab4: ldr       r6, [r3, #0x80] [806093e5]
0x4ab8: b         #0x4ae8 [0a0000ea]
0x4abc: ldr       r1, [pc, #0x11c] [1c119fe5]
0x4ac0: mov       r0, #0x81 [8100a0e3]
0x4ac4: mov       r2, #4 [0420a0e3]
0x4ac8: mov       r3, #0 [0030a0e3]
0x4acc: str       r3, [sp] [00308de5]
0x4ad0: str       r3, [sp, #4] [04308de5]
0x4ad4: mov       r3, r6 [0630a0e1]
0x4ad8: b         #0x4980 [a8ffffea]
0x4adc: ldr       r6, [pc, #0x100] [00619fe5]
0x4ae0: b         #0x4ae8 [000000ea]
0x4ae4: ldr       r6, [pc, #0x108] [08619fe5]
0x4ae8: mov       r0, r4 [0400a0e1]
0x4aec: bl        #0x4aec [feffffeb] ; reloc=Data_CheckOut/type28
0x4af0: ldr       r3, [pc, #0xf0] [f0309fe5]
0x4af4: mov       r0, r6 [0600a0e1]
0x4af8: mov       r2, r4 [0420a0e1]
0x4afc: ldr       r3, [r3] [003093e5]
0x4b00: cmp       r5, r3 [030055e1]
0x4b04: mov       r3, r5 [0530a0e1]
0x4b08: ldreq     r1, [pc, #0xdc] [dc109f05]
0x4b0c: ldrne     r1, [pc, #0xdc] [dc109f15]
0x4b10: bl        #0x3e7c [d9fcffeb]
0x4b14: cmp       r0, #0 [000050e3]
0x4b18: mov       r8, r0 [0080a0e1]
0x4b1c: beq       #0x4b3c [0600000a]
0x4b20: mov       r3, #0 [0030a0e3]
0x4b24: mov       r0, #0x81 [8100a0e3]
0x4b28: str       r3, [sp] [00308de5]
0x4b2c: mov       r2, #5 [0520a0e3]
0x4b30: str       r3, [sp, #4] [04308de5]
0x4b34: ldr       r1, [pc, #0xa4] [a4109fe5]
0x4b38: b         #0x4bbc [1f0000ea]
0x4b3c: ldr       r3, [pc, #0xa0] [a0309fe5]
0x4b40: mov       r0, r4 [0400a0e1]
0x4b44: ldr       r1, [r3, #0x88] [881093e5]
0x4b48: add       r1, r1, #2 [021081e2]
0x4b4c: bl        #0x4b4c [feffffeb] ; reloc=Data_SetCount/type28
0x4b50: mov       r0, r4 [0400a0e1]
0x4b54: bl        #0x4b54 [feffffeb] ; reloc=Data_CheckIn/type28
0x4b58: mov       r0, r4 [0400a0e1]
0x4b5c: bl        #0x4b5c [feffffeb] ; reloc=Data_SetWriteComp/type28
0x4b60: cmp       sb, #1 [010059e3]
0x4b64: bne       #0x4b70 [0100001a]
0x4b68: mov       r0, r4 [0400a0e1]
0x4b6c: bl        #0x4b6c [feffffeb] ; reloc=Data_SetID1/type28
0x4b70: mov       r1, r5 [0510a0e1]
0x4b74: mov       r0, r4 [0400a0e1]
0x4b78: bl        #0x4b78 [feffffeb] ; reloc=Data_CalChecksum/type28
0x4b7c: mov       r1, r0 [0010a0e1]
0x4b80: mov       r0, r4 [0400a0e1]
0x4b84: bl        #0x4b84 [feffffeb] ; reloc=Data_SetChecksum/type28
0x4b88: mov       r0, r6 [0600a0e1]
0x4b8c: ldr       r1, [pc, #0x58] [58109fe5]
0x4b90: mov       r2, r4 [0420a0e1]
0x4b94: mov       r3, r7 [0730a0e1]
0x4b98: bl        #0x3e7c [b7fcffeb]
0x4b9c: subs      r8, r0, #0 [008050e2]
0x4ba0: beq       #0x4bc8 [0800000a]
0x4ba4: ldr       r1, [pc, #0x34] [34109fe5]
0x4ba8: mov       r0, #0x81 [8100a0e3]
0x4bac: mov       r2, #6 [0620a0e3]
0x4bb0: mov       r3, #0 [0030a0e3]
0x4bb4: str       r7, [sp] [00708de5]
0x4bb8: str       r3, [sp, #4] [04308de5]
0x4bbc: mov       r3, r5 [0530a0e1]
0x4bc0: bl        #0x4bc0 [feffffeb] ; reloc=backup_logrec/type28
0x4bc4: b         #0x4bcc [000000ea]
0x4bc8: bl        #0x4bc8 [feffffeb] ; reloc=backupfile_load/type28
0x4bcc: mov       r0, r8 [0800a0e1]
0x4bd0: sub       sp, fp, #0x28 [28d04be2]
0x4bd4: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x4bd8: strheq    r0, [r0], -sp [bd040000] ; reloc=(unnamed)/type2
0x4bdc: andeq     r0, r0, pc, asr #9 [cf040000] ; reloc=(unnamed)/type2
0x4be0: andeq     r0, r0, sl, lsr r5 [3a050000] ; reloc=(unnamed)/type2
0x4be4: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
0x4be8: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_size/type2
0x4bec: andseq    r1, r0, r1, asr #32 [41101000]
0x4bf0: andseq    r1, r0, r1, asr #4 [41121000]
0x4bf4: andeq     r0, r0, ip, ror r0 [7c000000] ; reloc=(unnamed)/type2
~~~

#### backupfile_save_ID1 at 0x4bf8 (544 bytes, ARM)

Calls:
- 0x4c10 -> 0x4c10 (Data_GetHeader/type28).
- 0x4c20 -> 0x3f50 (no relocation).
- 0x4c34 -> 0x4c34 (backupfile_load_file/type28).
- 0x4c60 -> 0x4c60 (backup_logrec/type28).
- 0x4c68 -> 0x4c68 (Data_GetCookie/type28).
- 0x4c74 -> 0x4c74 (Data_GetWriteComp/type28).
- 0x4c84 -> 0x3f50 (no relocation).
- 0x4c94 -> 0x4c94 (backupfile_load_file/type28).
- 0x4cc0 -> 0x4cc0 (backup_logrec/type28).
- 0x4cc8 -> 0x4cc8 (Data_GetCookie/type28).
- 0x4cd4 -> 0x4cd4 (Data_GetWriteComp/type28).
- 0x4ce4 -> 0x3f50 (no relocation).
- 0x4d18 -> 0x3e7c (no relocation).
- 0x4d34 -> 0x4d34 (backupfile_save_file/type28).
- 0x4d7c -> 0x3e7c (no relocation).
- 0x4d98 -> 0x4d98 (backupfile_save_file/type28).
- 0x4dc0 -> 0x3e7c (no relocation).
- 0x4dd8 -> 0x4dd8 (backupfile_save_file/type28).
- 0x4de4 -> 0x4de4 (backupfile_release_load_mem/type28).
- 0x4dec -> 0x4dec (backupfile_release_load_mem/type28).

Literal references:
- 0x4c24 -> 0x4dfc; word 0000003c; (unnamed)/type2.
- 0x4c44 -> 0x4e00; word 0000054f; (unnamed)/type2.
- 0x4c88 -> 0x4e04; word 0000007c; (unnamed)/type2.
- 0x4ca4 -> 0x4e00; word 0000054f; (unnamed)/type2.
- 0x4ce8 -> 0x4dfc; word 0000003c; (unnamed)/type2.
- 0x4cf4 -> 0x4e08; word aaaaaaaa; no relocation.
- 0x4d08 -> 0x4e0c; word 00101001; no relocation.
- 0x4d20 -> 0x4e10; word 00000000; Backup_bin_start/type2.
- 0x4d2c -> 0x4e14; word 00000000; Backup_bin_size/type2.
- 0x4d38 -> 0x4e08; word aaaaaaaa; no relocation.
- 0x4d4c -> 0x4dfc; word 0000003c; (unnamed)/type2.
- 0x4d54 -> 0x4e0c; word 00101001; no relocation.
- 0x4d6c -> 0x4e0c; word 00101001; no relocation.
- 0x4d84 -> 0x4e10; word 00000000; Backup_bin_start/type2.
- 0x4d90 -> 0x4e14; word 00000000; Backup_bin_size/type2.
- 0x4d9c -> 0x4e08; word aaaaaaaa; no relocation.
- 0x4db0 -> 0x4e04; word 0000007c; (unnamed)/type2.
- 0x4db8 -> 0x4e0c; word 00101001; no relocation.
- 0x4dc8 -> 0x4e10; word 00000000; Backup_bin_start/type2.
- 0x4dd0 -> 0x4e14; word 00000000; Backup_bin_size/type2.

~~~asm
0x4bf8: mov       ip, sp [0dc0a0e1]
0x4bfc: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x4c00: sub       fp, ip, #4 [04b04ce2]
0x4c04: sub       sp, sp, #0x14 [14d04de2]
0x4c08: sub       r4, fp, #0x2c [2c404be2]
0x4c0c: mov       r6, r0 [0060a0e1]
0x4c10: bl        #0x4c10 [feffffeb] ; reloc=Data_GetHeader/type28
0x4c14: mov       r3, #0x100 [013ca0e3]
0x4c18: mov       r1, r6 [0610a0e1]
0x4c1c: str       r3, [r4, #-4]! [043024e5]
0x4c20: bl        #0x3f50 [cafcffeb]
0x4c24: ldr       r3, [pc, #0x1d0] [d0319fe5]
0x4c28: mov       r1, r4 [0410a0e1]
0x4c2c: mov       r2, #0 [0020a0e3]
0x4c30: ldr       r0, [r3, #0x80] [800093e5]
0x4c34: bl        #0x4c34 [feffffeb] ; reloc=backupfile_load_file/type28
0x4c38: subs      r4, r0, #0 [004050e2]
0x4c3c: bne       #0x4c68 [0900001a]
0x4c40: add       r0, r0, #0x81 [810080e2]
0x4c44: ldr       r1, [pc, #0x1b4] [b4119fe5]
0x4c48: mov       r2, r4 [0420a0e1]
0x4c4c: mov       r3, r4 [0430a0e1]
0x4c50: str       r4, [sp] [00408de5]
0x4c54: mov       r7, r4 [0470a0e1]
0x4c58: str       r4, [sp, #4] [04408de5]
0x4c5c: mov       r8, r4 [0480a0e1]
0x4c60: bl        #0x4c60 [feffffeb] ; reloc=backup_logrec/type28
0x4c64: b         #0x4c88 [070000ea]
0x4c68: bl        #0x4c68 [feffffeb] ; reloc=Data_GetCookie/type28
0x4c6c: mov       r8, r0 [0080a0e1]
0x4c70: mov       r0, r4 [0400a0e1]
0x4c74: bl        #0x4c74 [feffffeb] ; reloc=Data_GetWriteComp/type28
0x4c78: mov       r1, r6 [0610a0e1]
0x4c7c: mov       r7, r0 [0070a0e1]
0x4c80: mov       r0, r4 [0400a0e1]
0x4c84: bl        #0x3f50 [b1fcffeb]
0x4c88: ldr       r0, [pc, #0x174] [74019fe5]
0x4c8c: sub       r1, fp, #0x30 [30104be2]
0x4c90: mov       r2, #0 [0020a0e3]
0x4c94: bl        #0x4c94 [feffffeb] ; reloc=backupfile_load_file/type28
0x4c98: subs      r5, r0, #0 [005050e2]
0x4c9c: bne       #0x4cc8 [0900001a]
0x4ca0: add       r0, r0, #0x81 [810080e2]
0x4ca4: ldr       r1, [pc, #0x154] [54119fe5]
0x4ca8: mov       r2, #1 [0120a0e3]
0x4cac: mov       r3, r5 [0530a0e1]
0x4cb0: str       r5, [sp] [00508de5]
0x4cb4: mov       sl, r5 [05a0a0e1]
0x4cb8: str       r5, [sp, #4] [04508de5]
0x4cbc: mov       sb, r5 [0590a0e1]
0x4cc0: bl        #0x4cc0 [feffffeb] ; reloc=backup_logrec/type28
0x4cc4: b         #0x4ce8 [070000ea]
0x4cc8: bl        #0x4cc8 [feffffeb] ; reloc=Data_GetCookie/type28
0x4ccc: mov       sb, r0 [0090a0e1]
0x4cd0: mov       r0, r5 [0500a0e1]
0x4cd4: bl        #0x4cd4 [feffffeb] ; reloc=Data_GetWriteComp/type28
0x4cd8: mov       r1, r6 [0610a0e1]
0x4cdc: mov       sl, r0 [00a0a0e1]
0x4ce0: mov       r0, r5 [0500a0e1]
0x4ce4: bl        #0x3f50 [99fcffeb]
0x4ce8: ldr       r0, [pc, #0x10c] [0c019fe5]
0x4cec: ldr       r3, [r0, #0x84] [843090e5]
0x4cf0: cmp       r3, #0 [000053e3]
0x4cf4: ldr       r3, [pc, #0x10c] [0c319fe5]
0x4cf8: bne       #0x4d60 [1800001a]
0x4cfc: cmp       sl, #1 [01005ae3]
0x4d00: cmpeq     sb, r3 [03005901]
0x4d04: bne       #0x4d20 [0500001a]
0x4d08: ldr       r1, [pc, #0xfc] [fc109fe5]
0x4d0c: mov       r2, r5 [0520a0e1]
0x4d10: ldr       r3, [fp, #-0x30] [30301be5]
0x4d14: add       r0, r0, #0x40 [400080e2]
0x4d18: bl        #0x3e7c [57fcffeb]
0x4d1c: b         #0x4d38 [050000ea]
0x4d20: ldr       r3, [pc, #0xe8] [e8309fe5]
0x4d24: mov       r0, #3 [0300a0e3]
0x4d28: ldr       r1, [r3] [001093e5]
0x4d2c: ldr       r3, [pc, #0xe0] [e0309fe5]
0x4d30: ldr       r2, [r3] [002093e5]
0x4d34: bl        #0x4d34 [feffffeb] ; reloc=backupfile_save_file/type28
0x4d38: ldr       r3, [pc, #0xc8] [c8309fe5]
0x4d3c: cmp       r7, #1 [010057e3]
0x4d40: cmpeq     r8, r3 [03005801]
0x4d44: movne     r0, #2 [0200a013]
0x4d48: bne       #0x4dc8 [1e00001a]
0x4d4c: ldr       r3, [pc, #0xa8] [a8309fe5]
0x4d50: mov       r2, r4 [0420a0e1]
0x4d54: ldr       r1, [pc, #0xb0] [b0109fe5]
0x4d58: ldr       r0, [r3, #0x80] [800093e5]
0x4d5c: b         #0x4dbc [160000ea]
0x4d60: cmp       r7, #1 [010057e3]
0x4d64: cmpeq     r8, r3 [03005801]
0x4d68: bne       #0x4d84 [0500001a]
0x4d6c: ldr       r1, [pc, #0x98] [98109fe5]
0x4d70: mov       r2, r4 [0420a0e1]
0x4d74: ldr       r3, [fp, #-0x30] [30301be5]
0x4d78: ldr       r0, [r0, #0x80] [800090e5]
0x4d7c: bl        #0x3e7c [3efcffeb]
0x4d80: b         #0x4d9c [050000ea]
0x4d84: ldr       r3, [pc, #0x84] [84309fe5]
0x4d88: mov       r0, #2 [0200a0e3]
0x4d8c: ldr       r1, [r3] [001093e5]
0x4d90: ldr       r3, [pc, #0x7c] [7c309fe5]
0x4d94: ldr       r2, [r3] [002093e5]
0x4d98: bl        #0x4d98 [feffffeb] ; reloc=backupfile_save_file/type28
0x4d9c: ldr       r3, [pc, #0x64] [64309fe5]
0x4da0: cmp       sl, #1 [01005ae3]
0x4da4: cmpeq     sb, r3 [03005901]
0x4da8: movne     r0, #3 [0300a013]
0x4dac: bne       #0x4dc8 [0500001a]
0x4db0: ldr       r0, [pc, #0x4c] [4c009fe5]
0x4db4: mov       r2, r5 [0520a0e1]
0x4db8: ldr       r1, [pc, #0x4c] [4c109fe5]
0x4dbc: ldr       r3, [fp, #-0x30] [30301be5]
0x4dc0: bl        #0x3e7c [2dfcffeb]
0x4dc4: b         #0x4ddc [040000ea]
0x4dc8: ldr       r3, [pc, #0x40] [40309fe5]
0x4dcc: ldr       r1, [r3] [001093e5]
0x4dd0: ldr       r3, [pc, #0x3c] [3c309fe5]
0x4dd4: ldr       r2, [r3] [002093e5]
0x4dd8: bl        #0x4dd8 [feffffeb] ; reloc=backupfile_save_file/type28
0x4ddc: mov       r6, r0 [0060a0e1]
0x4de0: mov       r0, r4 [0400a0e1]
0x4de4: bl        #0x4de4 [feffffeb] ; reloc=backupfile_release_load_mem/type28
0x4de8: mov       r0, r5 [0500a0e1]
0x4dec: bl        #0x4dec [feffffeb] ; reloc=backupfile_release_load_mem/type28
0x4df0: mov       r0, r6 [0600a0e1]
0x4df4: sub       sp, fp, #0x28 [28d04be2]
0x4df8: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x4dfc: andeq     r0, r0, ip, lsr r0 [3c000000] ; reloc=(unnamed)/type2
0x4e00: andeq     r0, r0, pc, asr #10 [4f050000] ; reloc=(unnamed)/type2
0x4e04: andeq     r0, r0, ip, ror r0 [7c000000] ; reloc=(unnamed)/type2
0x4e08: bge       #0xfeaaf8b8 [aaaaaaaa]
0x4e0c: andseq    r1, r0, r1 [01101000]
0x4e10: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_start/type2
0x4e14: andeq     r0, r0, r0 [00000000] ; reloc=Backup_bin_size/type2
~~~

#### backup_osal_init at 0x4f74 (168 bytes, ARM)

Calls:
- 0x4f94 -> 0x4f94 (osal_reg_sync_msg_queue_cb/type28).
- 0x4fcc -> 0x4fcc (osal_reg_msg_queue_cb/type28).
- 0x4ff0 -> 0x4ff0 (backup_logrec/type28).

Literal references:
- 0x4f84 -> 0x5000; word 003e014d; no relocation.
- 0x4f88 -> 0x5004; word 000000c8; (unnamed)/type2.
- 0x4f8c -> 0x5008; word 00000000; func_cb_sync/type2.
- 0x4fb4 -> 0x500c; word 00000571; (unnamed)/type2.
- 0x4fbc -> 0x5010; word 003e0150; no relocation.
- 0x4fc0 -> 0x5014; word 000000cc; (unnamed)/type2.
- 0x4fc8 -> 0x5018; word 00000000; func_cb_async/type2.
- 0x4fdc -> 0x500c; word 00000571; (unnamed)/type2.

~~~asm
0x4f74: mov       ip, sp [0dc0a0e1]
0x4f78: push      {r4, fp, ip, lr, pc} [10d82de9]
0x4f7c: sub       fp, ip, #4 [04b04ce2]
0x4f80: sub       sp, sp, #0xc [0cd04de2]
0x4f84: ldr       r0, [pc, #0x74] [74009fe5]
0x4f88: ldr       r1, [pc, #0x74] [74109fe5]
0x4f8c: ldr       r2, [pc, #0x74] [74209fe5]
0x4f90: mov       r3, r0 [0030a0e1]
0x4f94: bl        #0x4f94 [feffffeb] ; reloc=osal_reg_sync_msg_queue_cb/type28
0x4f98: subs      r4, r0, #0 [004050e2]
0x4f9c: beq       #0x4fbc [0600000a]
0x4fa0: mov       r2, #0 [0020a0e3]
0x4fa4: mov       r0, #0x81 [8100a0e3]
0x4fa8: str       r2, [sp] [00208de5]
0x4fac: mov       r3, r4 [0430a0e1]
0x4fb0: str       r2, [sp, #4] [04208de5]
0x4fb4: ldr       r1, [pc, #0x50] [50109fe5]
0x4fb8: b         #0x4ff0 [0c0000ea]
0x4fbc: ldr       r0, [pc, #0x4c] [4c009fe5]
0x4fc0: ldr       r1, [pc, #0x4c] [4c109fe5]
0x4fc4: mov       r3, r0 [0030a0e1]
0x4fc8: ldr       r2, [pc, #0x48] [48209fe5]
0x4fcc: bl        #0x4fcc [feffffeb] ; reloc=osal_reg_msg_queue_cb/type28
0x4fd0: subs      r3, r0, #0 [003050e2]
0x4fd4: moveq     r0, r3 [0300a001]
0x4fd8: beq       #0x4ff8 [0600000a]
0x4fdc: ldr       r1, [pc, #0x28] [28109fe5]
0x4fe0: mov       r0, #0x81 [8100a0e3]
0x4fe4: mov       r2, #1 [0120a0e3]
0x4fe8: str       r4, [sp] [00408de5]
0x4fec: str       r4, [sp, #4] [04408de5]
0x4ff0: bl        #0x4ff0 [feffffeb] ; reloc=backup_logrec/type28
0x4ff4: mvn       r0, #0xf [0f00e0e3]
0x4ff8: sub       sp, fp, #0x10 [10d04be2]
0x4ffc: ldm       sp, {r4, fp, sp, pc} [10a89de8]
0x5000: eorseq    r0, lr, sp, asr #2 [4d013e00]
0x5004: andeq     r0, r0, r8, asr #1 [c8000000] ; reloc=(unnamed)/type2
0x5008: andeq     r0, r0, r0 [00000000] ; reloc=func_cb_sync/type2
0x500c: andeq     r0, r0, r1, ror r5 [71050000] ; reloc=(unnamed)/type2
0x5010: eorseq    r0, lr, r0, asr r1 [50013e00]
0x5014: andeq     r0, r0, ip, asr #1 [cc000000] ; reloc=(unnamed)/type2
0x5018: andeq     r0, r0, r0 [00000000] ; reloc=func_cb_async/type2
~~~

#### backup_osal_exit at 0x501c (148 bytes, ARM)

Calls:
- 0x5038 -> 0x5038 (osal_unreg_msg_queue_cb/type28).
- 0x5058 -> 0x5058 (backup_logrec/type28).
- 0x5068 -> 0x5068 (osal_unreg_msg_queue_cb/type28).
- 0x5090 -> 0x5090 (backup_logrec/type28).

Literal references:
- 0x502c -> 0x50a0; word 000000c8; (unnamed)/type2.
- 0x5030 -> 0x50a4; word 003e014d; no relocation.
- 0x504c -> 0x50a8; word 00000583; (unnamed)/type2.
- 0x505c -> 0x50a0; word 000000c8; (unnamed)/type2.
- 0x5060 -> 0x50ac; word 003e0150; no relocation.
- 0x508c -> 0x50a8; word 00000583; (unnamed)/type2.

~~~asm
0x501c: mov       ip, sp [0dc0a0e1]
0x5020: push      {fp, ip, lr, pc} [00d82de9]
0x5024: sub       fp, ip, #4 [04b04ce2]
0x5028: sub       sp, sp, #8 [08d04de2]
0x502c: ldr       r3, [pc, #0x6c] [6c309fe5]
0x5030: ldr       r0, [pc, #0x6c] [6c009fe5]
0x5034: ldr       r1, [r3] [001093e5]
0x5038: bl        #0x5038 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x503c: subs      r3, r0, #0 [003050e2]
0x5040: beq       #0x505c [0500000a]
0x5044: mov       r2, #0 [0020a0e3]
0x5048: mov       r0, #0x81 [8100a0e3]
0x504c: ldr       r1, [pc, #0x54] [54109fe5]
0x5050: str       r2, [sp] [00208de5]
0x5054: str       r2, [sp, #4] [04208de5]
0x5058: bl        #0x5058 [feffffeb] ; reloc=backup_logrec/type28
0x505c: ldr       r3, [pc, #0x3c] [3c309fe5]
0x5060: ldr       r0, [pc, #0x44] [44009fe5]
0x5064: ldr       r1, [r3, #4] [041093e5]
0x5068: bl        #0x5068 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x506c: subs      r3, r0, #0 [003050e2]
0x5070: moveq     r0, r3 [0300a001]
0x5074: beq       #0x5098 [0700000a]
0x5078: mov       r2, #0 [0020a0e3]
0x507c: mov       r0, #0x81 [8100a0e3]
0x5080: str       r2, [sp] [00208de5]
0x5084: str       r2, [sp, #4] [04208de5]
0x5088: add       r2, r2, #1 [012082e2]
0x508c: ldr       r1, [pc, #0x14] [14109fe5]
0x5090: bl        #0x5090 [feffffeb] ; reloc=backup_logrec/type28
0x5094: mvn       r0, #0xf [0f00e0e3]
0x5098: sub       sp, fp, #0xc [0cd04be2]
0x509c: ldm       sp, {fp, sp, pc} [00a89de8]
0x50a0: andeq     r0, r0, r8, asr #1 [c8000000] ; reloc=(unnamed)/type2
0x50a4: eorseq    r0, lr, sp, asr #2 [4d013e00]
0x50a8: andeq     r0, r0, r3, lsl #11 [83050000] ; reloc=(unnamed)/type2
0x50ac: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### backup_osal_call_func at 0x50b0 (1912 bytes, ARM)

Calls:
- 0x51a0 -> 0x51a0 (Backup_get_datasize/type28).
- 0x51e0 -> 0x51e0 (Backup_get_datasize_multi/type28).
- 0x5204 -> 0x5204 (Backup_get_attribute/type28).
- 0x5244 -> 0x5244 (Backup_read/type28).
- 0x52a0 -> 0x52a0 (Backup_nread/type28).
- 0x52c4 -> 0x52c4 (Backup_read_4Byte/type28).
- 0x5320 -> 0x5320 (Backup_read_setting_attr/type28).
- 0x5398 -> 0x5398 (Backup_nread_setting_attr/type28).
- 0x53d8 -> 0x53d8 (Backup_read_multi/type28).
- 0x5434 -> 0x5434 (Backup_nread_multi/type28).
- 0x5480 -> 0x5480 (Backup_write/type28).
- 0x54e8 -> 0x54e8 (Backup_write_vsize/type28).
- 0x5550 -> 0x5550 (Backup_write_setting_attr/type28).
- 0x559c -> 0x559c (Backup_write_multi/type28).

Literal references:
- 0x50ec -> 0x50f4; word 0000580c; (unnamed)/type2.

~~~asm
0x50b0: mov       ip, sp [0dc0a0e1]
0x50b4: push      {r4, r5, r6, fp, ip, lr, pc} [70d82de9]
0x50b8: sub       fp, ip, #4 [04b04ce2]
0x50bc: sub       sp, sp, #0xc [0cd04de2]
0x50c0: ldrb      r2, [r0, #1] [0120d0e5]
0x50c4: mov       r4, r0 [0040a0e1]
0x50c8: ldrb      r3, [r0] [0030d0e5]
0x50cc: mov       r6, r1 [0160a0e1]
0x50d0: orr       r3, r3, r2, lsl #8 [023483e1]
0x50d4: ldrb      r2, [r0, #2] [0220d0e5]
0x50d8: orr       r3, r3, r2, lsl #16 [023883e1]
0x50dc: ldrb      r2, [r0, #3] [0320d0e5]
0x50e0: orr       r3, r3, r2, lsl #24 [023c83e1]
0x50e4: add       r2, r3, #1 [012083e2]
0x50e8: cmp       r2, #0x23 [230052e3]
0x50ec: ldrls     pc, [pc, r2, lsl #2] [02f19f97]
0x50f0: b         #0x57ec [bd0100ea]
0x50f4: andeq     r5, r0, ip, lsl #16 [0c580000] ; reloc=(unnamed)/type2
0x50f8: andeq     r5, r0, r4, lsl #3 [84510000] ; reloc=(unnamed)/type2
0x50fc: andeq     r5, r0, r8, lsr #3 [a8510000] ; reloc=(unnamed)/type2
0x5100: andeq     r5, r0, r8, ror #3 [e8510000] ; reloc=(unnamed)/type2
0x5104: andeq     r5, r0, ip, lsl #4 [0c520000] ; reloc=(unnamed)/type2
0x5108: andeq     r5, r0, r8, lsr #5 [a8520000] ; reloc=(unnamed)/type2
0x510c: andeq     r5, r0, r0, lsr #7 [a0530000] ; reloc=(unnamed)/type2
0x5110: andeq     r5, r0, ip, ror #15 [ec570000] ; reloc=(unnamed)/type2
0x5114: andeq     r5, r0, ip, ror #15 [ec570000] ; reloc=(unnamed)/type2
0x5118: andeq     r5, r0, ip, lsr r4 [3c540000] ; reloc=(unnamed)/type2
0x511c: andeq     r5, r0, r8, lsl #9 [88540000] ; reloc=(unnamed)/type2
0x5120: andeq     r5, r0, r8, asr r5 [58550000] ; reloc=(unnamed)/type2
0x5124: andeq     r5, r0, ip, ror #15 [ec570000] ; reloc=(unnamed)/type2
0x5128: andeq     r5, r0, ip, ror #15 [ec570000] ; reloc=(unnamed)/type2
0x512c: andeq     r5, r0, ip, ror #15 [ec570000] ; reloc=(unnamed)/type2
0x5130: andeq     r5, r0, r4, lsr #11 [a4550000] ; reloc=(unnamed)/type2
0x5134: strdeq    r5, r6, [r0], -ip [fc550000] ; reloc=(unnamed)/type2
0x5138: andeq     r5, r0, r0, lsr r6 [30560000] ; reloc=(unnamed)/type2
0x513c: andeq     r5, r0, r0, ror r6 [70560000] ; reloc=(unnamed)/type2
0x5140: muleq     r0, r4, r6 [94560000] ; reloc=(unnamed)/type2
0x5144: andeq     r5, r0, r4, asr #13 [c4560000] ; reloc=(unnamed)/type2
0x5148: strdeq    r5, r6, [r0], -r4 [f4560000] ; reloc=(unnamed)/type2
0x514c: andeq     r5, r0, r8, lsl r7 [18570000] ; reloc=(unnamed)/type2
0x5150: andeq     r5, r0, r0, lsr #14 [20570000] ; reloc=(unnamed)/type2
0x5154: andeq     r5, r0, r4, asr #14 [44570000] ; reloc=(unnamed)/type2
0x5158: andeq     r5, r0, ip, asr #14 [4c570000] ; reloc=(unnamed)/type2
0x515c: andeq     r5, r0, r0, ror r7 [70570000] ; reloc=(unnamed)/type2
0x5160: andeq     r5, r0, ip, asr #5 [cc520000] ; reloc=(unnamed)/type2
0x5164: andeq     r5, r0, ip, ror #15 [ec570000] ; reloc=(unnamed)/type2
0x5168: strdeq    r5, r6, [r0], -r0 [f0540000] ; reloc=(unnamed)/type2
0x516c: andeq     r5, r0, ip, ror #15 [ec570000] ; reloc=(unnamed)/type2
0x5170: andeq     r5, r0, ip, asr #4 [4c520000] ; reloc=(unnamed)/type2
0x5174: andeq     r5, r0, r0, ror #7 [e0530000] ; reloc=(unnamed)/type2
0x5178: andeq     r5, r0, ip, ror #15 [ec570000] ; reloc=(unnamed)/type2
0x517c: andeq     r5, r0, ip, ror #15 [ec570000] ; reloc=(unnamed)/type2
0x5180: andeq     r5, r0, r8, lsr #6 [28530000] ; reloc=(unnamed)/type2
0x5184: ldrb      r2, [r0, #0x19] [1920d0e5]
0x5188: ldrb      r3, [r0, #0x18] [1830d0e5]
0x518c: orr       r3, r3, r2, lsl #8 [023483e1]
0x5190: ldrb      r2, [r0, #0x1a] [1a20d0e5]
0x5194: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x5198: orr       r3, r3, r2, lsl #16 [023883e1]
0x519c: orr       r0, r3, r0, lsl #24 [000c83e1]
0x51a0: bl        #0x51a0 [feffffeb] ; reloc=Backup_get_datasize/type28
0x51a4: b         #0x57c8 [870100ea]
0x51a8: ldrb      r2, [r0, #0x19] [1920d0e5]
0x51ac: ldrb      r3, [r0, #0x18] [1830d0e5]
0x51b0: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x51b4: orr       r2, r3, r2, lsl #8 [022483e1]
0x51b8: ldrb      r3, [r0, #0x1a] [1a30d0e5]
0x51bc: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x51c0: orr       r2, r2, r3, lsl #16 [032882e1]
0x51c4: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x51c8: orr       r0, r2, r0, lsl #24 [000c82e1]
0x51cc: orr       r3, r3, r1, lsl #8 [013483e1]
0x51d0: ldrb      r1, [r4, #0x1e] [1e10d4e5]
0x51d4: orr       r3, r3, r1, lsl #16 [013883e1]
0x51d8: ldrb      r1, [r4, #0x1f] [1f10d4e5]
0x51dc: orr       r1, r3, r1, lsl #24 [011c83e1]
0x51e0: bl        #0x51e0 [feffffeb] ; reloc=Backup_get_datasize_multi/type28
0x51e4: b         #0x57c8 [770100ea]
0x51e8: ldrb      r2, [r0, #0x19] [1920d0e5]
0x51ec: ldrb      r3, [r0, #0x18] [1830d0e5]
0x51f0: orr       r3, r3, r2, lsl #8 [023483e1]
0x51f4: ldrb      r2, [r0, #0x1a] [1a20d0e5]
0x51f8: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x51fc: orr       r3, r3, r2, lsl #16 [023883e1]
0x5200: orr       r0, r3, r0, lsl #24 [000c83e1]
0x5204: bl        #0x5204 [feffffeb] ; reloc=Backup_get_attribute/type28
0x5208: b         #0x57c8 [6e0100ea]
0x520c: ldrb      r2, [r0, #0x19] [1920d0e5]
0x5210: ldrb      r3, [r0, #0x18] [1830d0e5]
0x5214: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x5218: orr       r2, r3, r2, lsl #8 [022483e1]
0x521c: ldrb      r3, [r0, #0x1a] [1a30d0e5]
0x5220: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x5224: orr       r2, r2, r3, lsl #16 [032882e1]
0x5228: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x522c: orr       r0, r2, r0, lsl #24 [000c82e1]
0x5230: orr       r3, r3, r1, lsl #8 [013483e1]
0x5234: ldrb      r1, [r4, #0x1e] [1e10d4e5]
0x5238: orr       r3, r3, r1, lsl #16 [013883e1]
0x523c: ldrb      r1, [r4, #0x1f] [1f10d4e5]
0x5240: orr       r1, r3, r1, lsl #24 [011c83e1]
0x5244: bl        #0x5244 [feffffeb] ; reloc=Backup_read/type28
0x5248: b         #0x57c8 [5e0100ea]
0x524c: ldrb      r3, [r0, #0x18] [1830d0e5]
0x5250: ldrb      r0, [r0, #0x19] [1900d0e5]
0x5254: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x5258: ldrb      r2, [r4, #0x21] [2120d4e5]
0x525c: orr       r0, r3, r0, lsl #8 [000483e1]
0x5260: ldrb      r3, [r4, #0x1a] [1a30d4e5]
0x5264: ldrb      lr, [r4, #0x1b] [1be0d4e5]
0x5268: ldrb      ip, [r4, #0x1f] [1fc0d4e5]
0x526c: orr       r0, r0, r3, lsl #16 [030880e1]
0x5270: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x5274: orr       r0, r0, lr, lsl #24 [0e0c80e1]
0x5278: orr       r1, r3, r1, lsl #8 [011483e1]
0x527c: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x5280: orr       r1, r1, r3, lsl #16 [031881e1]
0x5284: ldrb      r3, [r4, #0x20] [2030d4e5]
0x5288: orr       r1, r1, ip, lsl #24 [0c1c81e1]
0x528c: orr       r3, r3, r2, lsl #8 [023483e1]
0x5290: ldrb      r2, [r4, #0x22] [2220d4e5]
0x5294: orr       r3, r3, r2, lsl #16 [023883e1]
0x5298: ldrb      r2, [r4, #0x23] [2320d4e5]
0x529c: orr       r2, r3, r2, lsl #24 [022c83e1]
0x52a0: bl        #0x52a0 [feffffeb] ; reloc=Backup_nread/type28
0x52a4: b         #0x57c8 [470100ea]
0x52a8: ldrb      r2, [r0, #0x19] [1920d0e5]
0x52ac: ldrb      r3, [r0, #0x18] [1830d0e5]
0x52b0: orr       r3, r3, r2, lsl #8 [023483e1]
0x52b4: ldrb      r2, [r0, #0x1a] [1a20d0e5]
0x52b8: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x52bc: orr       r3, r3, r2, lsl #16 [023883e1]
0x52c0: orr       r0, r3, r0, lsl #24 [000c83e1]
0x52c4: bl        #0x52c4 [feffffeb] ; reloc=Backup_read_4Byte/type28
0x52c8: b         #0x57c8 [3e0100ea]
0x52cc: ldrb      r3, [r0, #0x18] [1830d0e5]
0x52d0: ldrb      r0, [r0, #0x19] [1900d0e5]
0x52d4: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x52d8: ldrb      r2, [r4, #0x21] [2120d4e5]
0x52dc: orr       r0, r3, r0, lsl #8 [000483e1]
0x52e0: ldrb      r3, [r4, #0x1a] [1a30d4e5]
0x52e4: ldrb      lr, [r4, #0x1b] [1be0d4e5]
0x52e8: ldrb      ip, [r4, #0x1f] [1fc0d4e5]
0x52ec: orr       r0, r0, r3, lsl #16 [030880e1]
0x52f0: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x52f4: orr       r0, r0, lr, lsl #24 [0e0c80e1]
0x52f8: orr       r1, r3, r1, lsl #8 [011483e1]
0x52fc: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x5300: orr       r1, r1, r3, lsl #16 [031881e1]
0x5304: ldrb      r3, [r4, #0x20] [2030d4e5]
0x5308: orr       r1, r1, ip, lsl #24 [0c1c81e1]
0x530c: orr       r3, r3, r2, lsl #8 [023483e1]
0x5310: ldrb      r2, [r4, #0x22] [2220d4e5]
0x5314: orr       r3, r3, r2, lsl #16 [023883e1]
0x5318: ldrb      r2, [r4, #0x23] [2320d4e5]
0x531c: orr       r2, r3, r2, lsl #24 [022c83e1]
0x5320: bl        #0x5320 [feffffeb] ; reloc=Backup_read_setting_attr/type28
0x5324: b         #0x57c8 [270100ea]
0x5328: ldrb      r3, [r0, #0x18] [1830d0e5]
0x532c: ldrb      r0, [r0, #0x19] [1900d0e5]
0x5330: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x5334: ldrb      r2, [r4, #0x21] [2120d4e5]
0x5338: orr       r0, r3, r0, lsl #8 [000483e1]
0x533c: ldrb      r3, [r4, #0x1a] [1a30d4e5]
0x5340: ldrb      ip, [r4, #0x25] [25c0d4e5]
0x5344: ldrb      r6, [r4, #0x1b] [1b60d4e5]
0x5348: orr       r0, r0, r3, lsl #16 [030880e1]
0x534c: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x5350: ldrb      r5, [r4, #0x1f] [1f50d4e5]
0x5354: orr       r1, r3, r1, lsl #8 [011483e1]
0x5358: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x535c: ldrb      lr, [r4, #0x23] [23e0d4e5]
0x5360: orr       r0, r0, r6, lsl #24 [060c80e1]
0x5364: orr       r1, r1, r3, lsl #16 [031881e1]
0x5368: ldrb      r3, [r4, #0x20] [2030d4e5]
0x536c: orr       r1, r1, r5, lsl #24 [051c81e1]
0x5370: orr       r2, r3, r2, lsl #8 [022483e1]
0x5374: ldrb      r3, [r4, #0x22] [2230d4e5]
0x5378: orr       r2, r2, r3, lsl #16 [032882e1]
0x537c: ldrb      r3, [r4, #0x24] [2430d4e5]
0x5380: orr       r2, r2, lr, lsl #24 [0e2c82e1]
0x5384: orr       r3, r3, ip, lsl #8 [0c3483e1]
0x5388: ldrb      ip, [r4, #0x26] [26c0d4e5]
0x538c: orr       r3, r3, ip, lsl #16 [0c3883e1]
0x5390: ldrb      ip, [r4, #0x27] [27c0d4e5]
0x5394: orr       r3, r3, ip, lsl #24 [0c3c83e1]
0x5398: bl        #0x5398 [feffffeb] ; reloc=Backup_nread_setting_attr/type28
0x539c: b         #0x57c8 [090100ea]
0x53a0: ldrb      r2, [r0, #0x19] [1920d0e5]
0x53a4: ldrb      r3, [r0, #0x18] [1830d0e5]
0x53a8: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x53ac: orr       r2, r3, r2, lsl #8 [022483e1]
0x53b0: ldrb      r3, [r0, #0x1a] [1a30d0e5]
0x53b4: ldrb      r0, [r0, #0x1b] [1b00d0e5]
0x53b8: orr       r2, r2, r3, lsl #16 [032882e1]
0x53bc: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x53c0: orr       r0, r2, r0, lsl #24 [000c82e1]
0x53c4: orr       r3, r3, r1, lsl #8 [013483e1]
0x53c8: ldrb      r1, [r4, #0x1e] [1e10d4e5]
0x53cc: orr       r3, r3, r1, lsl #16 [013883e1]
0x53d0: ldrb      r1, [r4, #0x1f] [1f10d4e5]
0x53d4: orr       r1, r3, r1, lsl #24 [011c83e1]
0x53d8: bl        #0x53d8 [feffffeb] ; reloc=Backup_read_multi/type28
0x53dc: b         #0x57c8 [f90000ea]
0x53e0: ldrb      r3, [r0, #0x18] [1830d0e5]
0x53e4: ldrb      r0, [r0, #0x19] [1900d0e5]
0x53e8: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x53ec: ldrb      r2, [r4, #0x21] [2120d4e5]
0x53f0: orr       r0, r3, r0, lsl #8 [000483e1]
0x53f4: ldrb      r3, [r4, #0x1a] [1a30d4e5]
0x53f8: ldrb      lr, [r4, #0x1b] [1be0d4e5]
0x53fc: ldrb      ip, [r4, #0x1f] [1fc0d4e5]
0x5400: orr       r0, r0, r3, lsl #16 [030880e1]
0x5404: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x5408: orr       r0, r0, lr, lsl #24 [0e0c80e1]
0x540c: orr       r1, r3, r1, lsl #8 [011483e1]
0x5410: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x5414: orr       r1, r1, r3, lsl #16 [031881e1]
0x5418: ldrb      r3, [r4, #0x20] [2030d4e5]
0x541c: orr       r1, r1, ip, lsl #24 [0c1c81e1]
0x5420: orr       r3, r3, r2, lsl #8 [023483e1]
0x5424: ldrb      r2, [r4, #0x22] [2220d4e5]
0x5428: orr       r3, r3, r2, lsl #16 [023883e1]
0x542c: ldrb      r2, [r4, #0x23] [2320d4e5]
0x5430: orr       r2, r3, r2, lsl #24 [022c83e1]
0x5434: bl        #0x5434 [feffffeb] ; reloc=Backup_nread_multi/type28
0x5438: b         #0x57c8 [e20000ea]
0x543c: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x5440: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x5444: ldrb      r2, [r4, #0x21] [2120d4e5]
0x5448: orr       r1, r3, r1, lsl #8 [011483e1]
0x544c: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x5450: ldrb      lr, [r4, #0x19] [19e0d4e5]
0x5454: ldrb      ip, [r4, #0x1f] [1fc0d4e5]
0x5458: orr       r1, r1, r3, lsl #16 [031881e1]
0x545c: ldrb      r3, [r4, #0x20] [2030d4e5]
0x5460: ldrb      r0, [r0, #0x18] [1800d0e5]
0x5464: orr       r3, r3, r2, lsl #8 [023483e1]
0x5468: ldrb      r2, [r4, #0x22] [2220d4e5]
0x546c: orr       r0, r0, lr, lsl #8 [0e0480e1]
0x5470: orr       r1, r1, ip, lsl #24 [0c1c81e1]
0x5474: orr       r3, r3, r2, lsl #16 [023883e1]
0x5478: ldrb      r2, [r4, #0x23] [2320d4e5]
0x547c: orr       r2, r3, r2, lsl #24 [022c83e1]
0x5480: bl        #0x5480 [feffffeb] ; reloc=Backup_write/type28
0x5484: b         #0x57c8 [cf0000ea]
0x5488: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x548c: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x5490: ldrb      r2, [r4, #0x21] [2120d4e5]
0x5494: orr       r1, r3, r1, lsl #8 [011483e1]
0x5498: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x549c: ldrb      ip, [r4, #0x25] [25c0d4e5]
0x54a0: ldrb      r6, [r4, #0x19] [1960d4e5]
0x54a4: orr       r1, r1, r3, lsl #16 [031881e1]
0x54a8: ldrb      r3, [r4, #0x20] [2030d4e5]
0x54ac: ldrb      r5, [r4, #0x1f] [1f50d4e5]
0x54b0: orr       r2, r3, r2, lsl #8 [022483e1]
0x54b4: ldrb      r3, [r4, #0x22] [2230d4e5]
0x54b8: ldrb      lr, [r4, #0x23] [23e0d4e5]
0x54bc: ldrb      r0, [r0, #0x18] [1800d0e5]
0x54c0: orr       r1, r1, r5, lsl #24 [051c81e1]
0x54c4: orr       r2, r2, r3, lsl #16 [032882e1]
0x54c8: ldrb      r3, [r4, #0x24] [2430d4e5]
0x54cc: orr       r0, r0, r6, lsl #8 [060480e1]
0x54d0: orr       r2, r2, lr, lsl #24 [0e2c82e1]
0x54d4: orr       r3, r3, ip, lsl #8 [0c3483e1]
0x54d8: ldrb      ip, [r4, #0x26] [26c0d4e5]
0x54dc: orr       r3, r3, ip, lsl #16 [0c3883e1]
0x54e0: ldrb      ip, [r4, #0x27] [27c0d4e5]
0x54e4: orr       r3, r3, ip, lsl #24 [0c3c83e1]
0x54e8: bl        #0x54e8 [feffffeb] ; reloc=Backup_write_vsize/type28
0x54ec: b         #0x57c8 [b50000ea]
0x54f0: ldrb      r3, [r0, #0x18] [1830d0e5]
0x54f4: ldrb      r0, [r0, #0x19] [1900d0e5]
0x54f8: ldrb      r2, [r4, #0x21] [2120d4e5]
0x54fc: ldrb      ip, [r4, #0x25] [25c0d4e5]
0x5500: orr       r0, r3, r0, lsl #8 [000483e1]
0x5504: ldrb      r3, [r4, #0x1a] [1a30d4e5]
0x5508: ldrb      r6, [r4, #0x1b] [1b60d4e5]
0x550c: ldrb      r5, [r4, #0x1d] [1d50d4e5]
0x5510: orr       r0, r0, r3, lsl #16 [030880e1]
0x5514: ldrb      r3, [r4, #0x20] [2030d4e5]
0x5518: ldrb      lr, [r4, #0x23] [23e0d4e5]
0x551c: orr       r0, r0, r6, lsl #24 [060c80e1]
0x5520: orr       r2, r3, r2, lsl #8 [022483e1]
0x5524: ldrb      r3, [r4, #0x22] [2230d4e5]
0x5528: ldrb      r1, [r4, #0x1c] [1c10d4e5]
0x552c: orr       r2, r2, r3, lsl #16 [032882e1]
0x5530: ldrb      r3, [r4, #0x24] [2430d4e5]
0x5534: orr       r1, r1, r5, lsl #8 [051481e1]
0x5538: orr       r2, r2, lr, lsl #24 [0e2c82e1]
0x553c: orr       r3, r3, ip, lsl #8 [0c3483e1]
0x5540: ldrb      ip, [r4, #0x26] [26c0d4e5]
0x5544: orr       r3, r3, ip, lsl #16 [0c3883e1]
0x5548: ldrb      ip, [r4, #0x27] [27c0d4e5]
0x554c: orr       r3, r3, ip, lsl #24 [0c3c83e1]
0x5550: bl        #0x5550 [feffffeb] ; reloc=Backup_write_setting_attr/type28
0x5554: b         #0x57c8 [9b0000ea]
0x5558: ldrb      r1, [r4, #0x1d] [1d10d4e5]
0x555c: ldrb      r3, [r4, #0x1c] [1c30d4e5]
0x5560: ldrb      r2, [r4, #0x21] [2120d4e5]
0x5564: orr       r1, r3, r1, lsl #8 [011483e1]
0x5568: ldrb      r3, [r4, #0x1e] [1e30d4e5]
0x556c: ldrb      lr, [r4, #0x19] [19e0d4e5]
0x5570: ldrb      ip, [r4, #0x1f] [1fc0d4e5]
0x5574: orr       r1, r1, r3, lsl #16 [031881e1]
0x5578: ldrb      r3, [r4, #0x20] [2030d4e5]
0x557c: ldrb      r0, [r0, #0x18] [1800d0e5]
0x5580: orr       r3, r3, r2, lsl #8 [023483e1]
0x5584: ldrb      r2, [r4, #0x22] [2220d4e5]
0x5588: orr       r0, r0, lr, lsl #8 [0e0480e1]
0x558c: orr       r1, r1, ip, lsl #24 [0c1c81e1]
0x5590: orr       r3, r3, r2, lsl #16 [023883e1]
0x5594: ldrb      r2, [r4, #0x23] [2320d4e5]
0x5598: orr       r2, r3, r2, lsl #24 [022c83e1]
0x559c: bl        #0x559c [feffffeb] ; reloc=Backup_write_multi/type28
0x55a0: b         #0x57c8 [880000ea]
0x55a4: mov       r5, #0 [0050a0e3]
0x55a8: ldrb      r3, [r0, #0x18] [1830d0e5]
0x55ac: strb      r5, [r0, #4] [0450c0e5]
~~~

#### backup_senser_init at 0x5ba0 (156 bytes, ARM)

Calls:
- 0x5bc4 -> 0x5bc4 (osal_reg_sync_msg_queue_cb/type28).
- 0x5be8 -> 0x5be8 (backup_logrec/type28).
- 0x5c04 -> 0x5c04 (__rt_mutex_init/type28).
- 0x5c14 -> 0x5c14 (__mutex_do_init/type28).

Literal references:
- 0x5bb0 -> 0x5c24; word 003e0166; no relocation.
- 0x5bb4 -> 0x5c28; word 000000d0; (unnamed)/type2.
- 0x5bb8 -> 0x5c2c; word 00000000; func_cb_senser/type2.
- 0x5bd8 -> 0x5c30; word 0000060c; (unnamed)/type2.
- 0x5bf8 -> 0x5c34; word 0000061e; (unnamed)/type2.
- 0x5c0c -> 0x5c38; word 00000636; (unnamed)/type2.

~~~asm
0x5ba0: mov       ip, sp [0dc0a0e1]
0x5ba4: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x5ba8: sub       fp, ip, #4 [04b04ce2]
0x5bac: sub       sp, sp, #8 [08d04de2]
0x5bb0: ldr       r0, [pc, #0x6c] [6c009fe5]
0x5bb4: ldr       r4, [pc, #0x6c] [6c409fe5]
0x5bb8: ldr       r2, [pc, #0x6c] [6c209fe5]
0x5bbc: mov       r3, r0 [0030a0e1]
0x5bc0: add       r1, r4, #0x18 [181084e2]
0x5bc4: bl        #0x5bc4 [feffffeb] ; reloc=osal_reg_sync_msg_queue_cb/type28
0x5bc8: subs      r5, r0, #0 [005050e2]
0x5bcc: beq       #0x5bf4 [0800000a]
0x5bd0: mov       r2, #0 [0020a0e3]
0x5bd4: mov       r0, #0x81 [8100a0e3]
0x5bd8: ldr       r1, [pc, #0x50] [50109fe5]
0x5bdc: mov       r3, r5 [0530a0e1]
0x5be0: str       r2, [sp] [00208de5]
0x5be4: str       r2, [sp, #4] [04208de5]
0x5be8: bl        #0x5be8 [feffffeb] ; reloc=backup_logrec/type28
0x5bec: mvn       r0, #0xf [0f00e0e3]
0x5bf0: b         #0x5c1c [090000ea]
0x5bf4: mov       r0, r4 [0400a0e1]
0x5bf8: ldr       r1, [pc, #0x34] [34109fe5]
0x5bfc: str       r5, [r4] [005084e5]
0x5c00: str       r5, [r4, #4] [045084e5]
0x5c04: bl        #0x5c04 [feffffeb] ; reloc=__rt_mutex_init/type28
0x5c08: mov       r0, r4 [0400a0e1]
0x5c0c: ldr       r1, [pc, #0x24] [24109fe5]
0x5c10: add       r2, r4, #0x1c [1c2084e2]
0x5c14: bl        #0x5c14 [feffffeb] ; reloc=__mutex_do_init/type28
0x5c18: mov       r0, r5 [0500a0e1]
0x5c1c: sub       sp, fp, #0x14 [14d04be2]
0x5c20: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x5c24: eorseq    r0, lr, r6, ror #2 [66013e00]
0x5c28: ldrdeq    r0, r1, [r0], -r0 [d0000000] ; reloc=(unnamed)/type2
0x5c2c: andeq     r0, r0, r0 [00000000] ; reloc=func_cb_senser/type2
0x5c30: andeq     r0, r0, ip, lsl #12 [0c060000] ; reloc=(unnamed)/type2
0x5c34: andeq     r0, r0, lr, lsl r6 [1e060000] ; reloc=(unnamed)/type2
0x5c38: andeq     r0, r0, r6, lsr r6 [36060000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_exit at 0x5c3c (92 bytes, ARM)

Calls:
- 0x5c58 -> 0x5c58 (osal_unreg_msg_queue_cb/type28).
- 0x5c7c -> 0x5c7c (backup_logrec/type28).

Literal references:
- 0x5c4c -> 0x5c8c; word 000000d0; (unnamed)/type2.
- 0x5c50 -> 0x5c90; word 003e0166; no relocation.
- 0x5c70 -> 0x5c94; word 00000645; (unnamed)/type2.

~~~asm
0x5c3c: mov       ip, sp [0dc0a0e1]
0x5c40: push      {fp, ip, lr, pc} [00d82de9]
0x5c44: sub       fp, ip, #4 [04b04ce2]
0x5c48: sub       sp, sp, #8 [08d04de2]
0x5c4c: ldr       r3, [pc, #0x38] [38309fe5]
0x5c50: ldr       r0, [pc, #0x38] [38009fe5]
0x5c54: ldr       r1, [r3, #0x18] [181093e5]
0x5c58: bl        #0x5c58 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x5c5c: subs      r3, r0, #0 [003050e2]
0x5c60: moveq     r0, r3 [0300a001]
0x5c64: beq       #0x5c84 [0600000a]
0x5c68: mov       r2, #0 [0020a0e3]
0x5c6c: mov       r0, #0x81 [8100a0e3]
0x5c70: ldr       r1, [pc, #0x1c] [1c109fe5]
0x5c74: str       r2, [sp] [00208de5]
0x5c78: str       r2, [sp, #4] [04208de5]
0x5c7c: bl        #0x5c7c [feffffeb] ; reloc=backup_logrec/type28
0x5c80: mvn       r0, #0xf [0f00e0e3]
0x5c84: sub       sp, fp, #0xc [0cd04be2]
0x5c88: ldm       sp, {fp, sp, pc} [00a89de8]
0x5c8c: ldrdeq    r0, r1, [r0], -r0 [d0000000] ; reloc=(unnamed)/type2
0x5c90: eorseq    r0, lr, r6, ror #2 [66013e00]
0x5c94: andeq     r0, r0, r5, asr #12 [45060000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_atonx at 0x5c98 (132 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x5c98: mov       ip, sp [0dc0a0e1]
0x5c9c: push      {fp, ip, lr, pc} [00d82de9]
0x5ca0: sub       fp, ip, #4 [04b04ce2]
0x5ca4: mov       r3, r0 [0030a0e1]
0x5ca8: mov       r0, #0 [0000a0e3]
0x5cac: b         #0x5d10 [170000ea]
0x5cb0: ldrb      r2, [r3] [0020d3e5]
0x5cb4: sub       r1, r1, #1 [011041e2]
0x5cb8: cmp       r2, #0 [000052e3]
0x5cbc: beq       #0x5d10 [1300000a]
0x5cc0: sub       ip, r2, #0x30 [30c042e2]
0x5cc4: lsl       r0, r0, #4 [0002a0e1]
0x5cc8: uxtb      ip, ip [7cc0efe6]
0x5ccc: cmp       ip, #9 [09005ce3]
0x5cd0: movls     r2, ip [0c20a091]
0x5cd4: bls       #0x5d08 [0b00009a]
0x5cd8: sub       ip, r2, #0x61 [61c042e2]
0x5cdc: uxtb      ip, ip [7cc0efe6]
0x5ce0: cmp       ip, #5 [05005ce3]
0x5ce4: subls     r2, r2, #0x57 [57204292]
0x5ce8: bls       #0x5d04 [0500009a]
0x5cec: sub       ip, r2, #0x41 [41c042e2]
0x5cf0: uxtb      ip, ip [7cc0efe6]
0x5cf4: cmp       ip, #5 [05005ce3]
0x5cf8: movhi     r2, #0 [0020a083]
0x5cfc: bhi       #0x5d08 [0100008a]
0x5d00: sub       r2, r2, #0x37 [372042e2]
0x5d04: uxtb      r2, r2 [7220efe6]
0x5d08: orr       r0, r2, r0 [000082e1]
0x5d0c: add       r3, r3, #1 [013083e2]
0x5d10: cmp       r1, #0 [000051e3]
0x5d14: bne       #0x5cb0 [e5ffff1a]
0x5d18: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_senser_dump_req_packet at 0x5d1c (428 bytes, ARM)

Calls:
- 0x5d30 -> 0x5d30 (printk/type28).
- 0x5d38 -> 0x5d38 (printk/type28).
- 0x5d44 -> 0x5d44 (printk/type28).
- 0x5d50 -> 0x5d50 (printk/type28).
- 0x5d5c -> 0x5d5c (printk/type28).
- 0x5d68 -> 0x5d68 (printk/type28).
- 0x5d74 -> 0x5d74 (printk/type28).
- 0x5d80 -> 0x5d80 (printk/type28).
- 0x5d8c -> 0x5d8c (printk/type28).
- 0x5d98 -> 0x5d98 (printk/type28).
- 0x5da4 -> 0x5da4 (printk/type28).
- 0x5db0 -> 0x5db0 (printk/type28).
- 0x5dbc -> 0x5dbc (printk/type28).
- 0x5dc8 -> 0x5dc8 (printk/type28).
- 0x5dd4 -> 0x5dd4 (printk/type28).
- 0x5de8 -> 0x5de8 (printk/type28).
- 0x5e00 -> 0x5e00 (arch_phys_to_noncache/type28).
- 0x5e0c -> 0x5e0c (printk/type28).
- 0x5e28 -> 0x5e28 (printk/type28).
- 0x5e34 -> 0x5e34 (printk/type28).
- 0x5e48 -> 0x5e48 (printk/type28).
- 0x5e6c -> 0x5e6c (printk/type28).

Literal references:
- 0x5d2c -> 0x5e74; word 00000659; (unnamed)/type2.
- 0x5d34 -> 0x5e78; word 00000689; (unnamed)/type2.
- 0x5d40 -> 0x5e7c; word 000006b3; (unnamed)/type2.
- 0x5d4c -> 0x5e80; word 000006c7; (unnamed)/type2.
- 0x5d58 -> 0x5e84; word 000006db; (unnamed)/type2.
- 0x5d64 -> 0x5e88; word 000006ef; (unnamed)/type2.
- 0x5d70 -> 0x5e8c; word 00000703; (unnamed)/type2.
- 0x5d7c -> 0x5e90; word 00000717; (unnamed)/type2.
- 0x5d88 -> 0x5e94; word 0000072b; (unnamed)/type2.
- 0x5d94 -> 0x5e98; word 0000073f; (unnamed)/type2.
- 0x5da0 -> 0x5e9c; word 00000753; (unnamed)/type2.
- 0x5dac -> 0x5ea0; word 00000767; (unnamed)/type2.
- 0x5db8 -> 0x5ea4; word 0000077b; (unnamed)/type2.
- 0x5dc4 -> 0x5ea8; word 0000078f; (unnamed)/type2.
- 0x5dcc -> 0x5eac; word 000007a3; (unnamed)/type2.
- 0x5de4 -> 0x5eb0; word 000007b7; (unnamed)/type2.
- 0x5df8 -> 0x5eb4; word 000007d6; (unnamed)/type2.
- 0x5e08 -> 0x5eb8; word 000007bd; (unnamed)/type2.
- 0x5e20 -> 0x5ebc; word 000007e6; (unnamed)/type2.
- 0x5e2c -> 0x5ec0; word 000007ec; (unnamed)/type2.
- 0x5e44 -> 0x5ec4; word 000007f2; (unnamed)/type2.
- 0x5e68 -> 0x5ec4; word 000007f2; (unnamed)/type2.

~~~asm
0x5d1c: mov       ip, sp [0dc0a0e1]
0x5d20: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x5d24: sub       fp, ip, #4 [04b04ce2]
0x5d28: mov       r4, r0 [0040a0e1]
0x5d2c: ldr       r0, [pc, #0x140] [40019fe5]
0x5d30: bl        #0x5d30 [feffffeb] ; reloc=printk/type28
0x5d34: ldr       r0, [pc, #0x13c] [3c019fe5]
0x5d38: bl        #0x5d38 [feffffeb] ; reloc=printk/type28
0x5d3c: ldrb      r1, [r4] [0010d4e5]
0x5d40: ldr       r0, [pc, #0x134] [34019fe5]
0x5d44: bl        #0x5d44 [feffffeb] ; reloc=printk/type28
0x5d48: ldrb      r1, [r4, #1] [0110d4e5]
0x5d4c: ldr       r0, [pc, #0x12c] [2c019fe5]
0x5d50: bl        #0x5d50 [feffffeb] ; reloc=printk/type28
0x5d54: ldrh      r1, [r4, #2] [b210d4e1]
0x5d58: ldr       r0, [pc, #0x124] [24019fe5]
0x5d5c: bl        #0x5d5c [feffffeb] ; reloc=printk/type28
0x5d60: ldr       r1, [r4, #4] [041094e5]
0x5d64: ldr       r0, [pc, #0x11c] [1c019fe5]
0x5d68: bl        #0x5d68 [feffffeb] ; reloc=printk/type28
0x5d6c: ldrh      r1, [r4, #8] [b810d4e1]
0x5d70: ldr       r0, [pc, #0x114] [14019fe5]
0x5d74: bl        #0x5d74 [feffffeb] ; reloc=printk/type28
0x5d78: ldrh      r1, [r4, #0xa] [ba10d4e1]
0x5d7c: ldr       r0, [pc, #0x10c] [0c019fe5]
0x5d80: bl        #0x5d80 [feffffeb] ; reloc=printk/type28
0x5d84: ldrb      r1, [r4, #0xc] [0c10d4e5]
0x5d88: ldr       r0, [pc, #0x104] [04019fe5]
0x5d8c: bl        #0x5d8c [feffffeb] ; reloc=printk/type28
0x5d90: ldrb      r1, [r4, #0xd] [0d10d4e5]
0x5d94: ldr       r0, [pc, #0xfc] [fc009fe5]
0x5d98: bl        #0x5d98 [feffffeb] ; reloc=printk/type28
0x5d9c: ldrh      r1, [r4, #0xe] [be10d4e1]
0x5da0: ldr       r0, [pc, #0xf4] [f4009fe5]
0x5da4: bl        #0x5da4 [feffffeb] ; reloc=printk/type28
0x5da8: ldr       r1, [r4, #0x10] [101094e5]
0x5dac: ldr       r0, [pc, #0xec] [ec009fe5]
0x5db0: bl        #0x5db0 [feffffeb] ; reloc=printk/type28
0x5db4: ldr       r1, [r4, #0x14] [141094e5]
0x5db8: ldr       r0, [pc, #0xe4] [e4009fe5]
0x5dbc: bl        #0x5dbc [feffffeb] ; reloc=printk/type28
0x5dc0: ldrh      r1, [r4, #0x18] [b811d4e1]
0x5dc4: ldr       r0, [pc, #0xdc] [dc009fe5]
0x5dc8: bl        #0x5dc8 [feffffeb] ; reloc=printk/type28
0x5dcc: ldr       r0, [pc, #0xd8] [d8009fe5]
0x5dd0: ldrh      r1, [r4, #0x1a] [ba11d4e1]
0x5dd4: bl        #0x5dd4 [feffffeb] ; reloc=printk/type28
0x5dd8: ldrb      r3, [r4, #0xc] [0c30d4e5]
0x5ddc: cmp       r3, #0 [000053e3]
0x5de0: bne       #0x5e68 [2000001a]
0x5de4: ldr       r0, [pc, #0xc4] [c4009fe5]
0x5de8: bl        #0x5de8 [feffffeb] ; reloc=printk/type28
0x5dec: ldr       r0, [r4, #0x10] [100094e5]
0x5df0: cmp       r0, #0 [000050e3]
0x5df4: addeq     r6, r4, #0x1c [1c608402]
0x5df8: ldreq     r0, [pc, #0xb4] [b4009f05]
0x5dfc: beq       #0x5e0c [0200000a]
0x5e00: bl        #0x5e00 [feffffeb] ; reloc=arch_phys_to_noncache/type28
0x5e04: mov       r6, r0 [0060a0e1]
0x5e08: ldr       r0, [pc, #0xa8] [a8009fe5]
0x5e0c: bl        #0x5e0c [feffffeb] ; reloc=printk/type28
0x5e10: mov       r5, #0 [0050a0e3]
0x5e14: b         #0x5e5c [100000ea]
0x5e18: tst       r5, #0xf [0f0015e3]
0x5e1c: bne       #0x5e2c [0200001a]
0x5e20: ldr       r0, [pc, #0x94] [94009fe5]
0x5e24: mov       r1, r5 [0510a0e1]
0x5e28: bl        #0x5e28 [feffffeb] ; reloc=printk/type28
0x5e2c: ldr       r0, [pc, #0x8c] [8c009fe5]
0x5e30: ldrb      r1, [r6, r5] [0510d6e7]
0x5e34: bl        #0x5e34 [feffffeb] ; reloc=printk/type28
0x5e38: and       r3, r5, #0xf [0f3005e2]
0x5e3c: cmp       r3, #0xf [0f0053e3]
0x5e40: bne       #0x5e4c [0100001a]
0x5e44: ldr       r0, [pc, #0x78] [78009fe5]
0x5e48: bl        #0x5e48 [feffffeb] ; reloc=printk/type28
0x5e4c: movw      r3, #0x401 [013400e3]
0x5e50: cmp       r5, r3 [030055e1]
0x5e54: beq       #0x5e68 [0300000a]
0x5e58: add       r5, r5, #1 [015085e2]
0x5e5c: ldr       r3, [r4, #0x14] [143094e5]
0x5e60: cmp       r5, r3 [030055e1]
0x5e64: blo       #0x5e18 [ebffff3a]
0x5e68: ldr       r0, [pc, #0x54] [54009fe5]
0x5e6c: bl        #0x5e6c [feffffeb] ; reloc=printk/type28
0x5e70: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x5e74: andeq     r0, r0, sb, asr r6 [59060000] ; reloc=(unnamed)/type2
0x5e78: andeq     r0, r0, sb, lsl #13 [89060000] ; reloc=(unnamed)/type2
0x5e7c: strheq    r0, [r0], -r3 [b3060000] ; reloc=(unnamed)/type2
0x5e80: andeq     r0, r0, r7, asr #13 [c7060000] ; reloc=(unnamed)/type2
0x5e84: ldrdeq    r0, r1, [r0], -fp [db060000] ; reloc=(unnamed)/type2
0x5e88: andeq     r0, r0, pc, ror #13 [ef060000] ; reloc=(unnamed)/type2
0x5e8c: andeq     r0, r0, r3, lsl #14 [03070000] ; reloc=(unnamed)/type2
0x5e90: andeq     r0, r0, r7, lsl r7 [17070000] ; reloc=(unnamed)/type2
0x5e94: andeq     r0, r0, fp, lsr #14 [2b070000] ; reloc=(unnamed)/type2
0x5e98: andeq     r0, r0, pc, lsr r7 [3f070000] ; reloc=(unnamed)/type2
0x5e9c: andeq     r0, r0, r3, asr r7 [53070000] ; reloc=(unnamed)/type2
0x5ea0: andeq     r0, r0, r7, ror #14 [67070000] ; reloc=(unnamed)/type2
0x5ea4: andeq     r0, r0, fp, ror r7 [7b070000] ; reloc=(unnamed)/type2
0x5ea8: andeq     r0, r0, pc, lsl #15 [8f070000] ; reloc=(unnamed)/type2
0x5eac: andeq     r0, r0, r3, lsr #15 [a3070000] ; reloc=(unnamed)/type2
0x5eb0: strheq    r0, [r0], -r7 [b7070000] ; reloc=(unnamed)/type2
0x5eb4: ldrdeq    r0, r1, [r0], -r6 [d6070000] ; reloc=(unnamed)/type2
0x5eb8: strheq    r0, [r0], -sp [bd070000] ; reloc=(unnamed)/type2
0x5ebc: andeq     r0, r0, r6, ror #15 [e6070000] ; reloc=(unnamed)/type2
0x5ec0: andeq     r0, r0, ip, ror #15 [ec070000] ; reloc=(unnamed)/type2
0x5ec4: strdeq    r0, r1, [r0], -r2 [f2070000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_dump_res_packet at 0x5ec8 (348 bytes, ARM)

Calls:
- 0x5edc -> 0x5edc (printk/type28).
- 0x5ee4 -> 0x5ee4 (printk/type28).
- 0x5ef0 -> 0x5ef0 (printk/type28).
- 0x5efc -> 0x5efc (printk/type28).
- 0x5f08 -> 0x5f08 (printk/type28).
- 0x5f14 -> 0x5f14 (printk/type28).
- 0x5f20 -> 0x5f20 (printk/type28).
- 0x5f2c -> 0x5f2c (printk/type28).
- 0x5f38 -> 0x5f38 (printk/type28).
- 0x5f44 -> 0x5f44 (printk/type28).
- 0x5f58 -> 0x5f58 (printk/type28).
- 0x5f70 -> 0x5f70 (arch_phys_to_noncache/type28).
- 0x5f7c -> 0x5f7c (printk/type28).
- 0x5f98 -> 0x5f98 (printk/type28).
- 0x5fa4 -> 0x5fa4 (printk/type28).
- 0x5fb8 -> 0x5fb8 (printk/type28).
- 0x5fdc -> 0x5fdc (printk/type28).

Literal references:
- 0x5ed8 -> 0x5fe4; word 000007f4; (unnamed)/type2.
- 0x5ee0 -> 0x5fe8; word 00000689; (unnamed)/type2.
- 0x5eec -> 0x5fec; word 000006b3; (unnamed)/type2.
- 0x5ef8 -> 0x5ff0; word 000006c7; (unnamed)/type2.
- 0x5f04 -> 0x5ff4; word 000006db; (unnamed)/type2.
- 0x5f10 -> 0x5ff8; word 0000072b; (unnamed)/type2.
- 0x5f1c -> 0x5ffc; word 00000825; (unnamed)/type2.
- 0x5f28 -> 0x6000; word 00000753; (unnamed)/type2.
- 0x5f34 -> 0x6004; word 00000767; (unnamed)/type2.
- 0x5f3c -> 0x6008; word 0000077b; (unnamed)/type2.
- 0x5f54 -> 0x600c; word 000007b7; (unnamed)/type2.
- 0x5f68 -> 0x6010; word 000007d6; (unnamed)/type2.
- 0x5f78 -> 0x6014; word 000007bd; (unnamed)/type2.
- 0x5f90 -> 0x6018; word 000007e6; (unnamed)/type2.
- 0x5f9c -> 0x601c; word 000007ec; (unnamed)/type2.
- 0x5fb4 -> 0x6020; word 000007f2; (unnamed)/type2.
- 0x5fd8 -> 0x6020; word 000007f2; (unnamed)/type2.

~~~asm
0x5ec8: mov       ip, sp [0dc0a0e1]
0x5ecc: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x5ed0: sub       fp, ip, #4 [04b04ce2]
0x5ed4: mov       r4, r0 [0040a0e1]
0x5ed8: ldr       r0, [pc, #0x104] [04019fe5]
0x5edc: bl        #0x5edc [feffffeb] ; reloc=printk/type28
0x5ee0: ldr       r0, [pc, #0x100] [00019fe5]
0x5ee4: bl        #0x5ee4 [feffffeb] ; reloc=printk/type28
0x5ee8: ldrb      r1, [r4] [0010d4e5]
0x5eec: ldr       r0, [pc, #0xf8] [f8009fe5]
0x5ef0: bl        #0x5ef0 [feffffeb] ; reloc=printk/type28
0x5ef4: ldrb      r1, [r4, #1] [0110d4e5]
0x5ef8: ldr       r0, [pc, #0xf0] [f0009fe5]
0x5efc: bl        #0x5efc [feffffeb] ; reloc=printk/type28
0x5f00: ldrh      r1, [r4, #2] [b210d4e1]
0x5f04: ldr       r0, [pc, #0xe8] [e8009fe5]
0x5f08: bl        #0x5f08 [feffffeb] ; reloc=printk/type28
0x5f0c: ldrb      r1, [r4, #4] [0410d4e5]
0x5f10: ldr       r0, [pc, #0xe0] [e0009fe5]
0x5f14: bl        #0x5f14 [feffffeb] ; reloc=printk/type28
0x5f18: ldrb      r1, [r4, #5] [0510d4e5]
0x5f1c: ldr       r0, [pc, #0xd8] [d8009fe5]
0x5f20: bl        #0x5f20 [feffffeb] ; reloc=printk/type28
0x5f24: ldrh      r1, [r4, #6] [b610d4e1]
0x5f28: ldr       r0, [pc, #0xd0] [d0009fe5]
0x5f2c: bl        #0x5f2c [feffffeb] ; reloc=printk/type28
0x5f30: ldr       r1, [r4, #8] [081094e5]
0x5f34: ldr       r0, [pc, #0xc8] [c8009fe5]
0x5f38: bl        #0x5f38 [feffffeb] ; reloc=printk/type28
0x5f3c: ldr       r0, [pc, #0xc4] [c4009fe5]
0x5f40: ldr       r1, [r4, #0xc] [0c1094e5]
0x5f44: bl        #0x5f44 [feffffeb] ; reloc=printk/type28
0x5f48: ldrb      r3, [r4, #0xc] [0c30d4e5]
0x5f4c: cmp       r3, #0 [000053e3]
0x5f50: bne       #0x5fd8 [2000001a]
0x5f54: ldr       r0, [pc, #0xb0] [b0009fe5]
0x5f58: bl        #0x5f58 [feffffeb] ; reloc=printk/type28
0x5f5c: ldr       r0, [r4, #8] [080094e5]
0x5f60: cmp       r0, #0 [000050e3]
0x5f64: addeq     r6, r4, #0x10 [10608402]
0x5f68: ldreq     r0, [pc, #0xa0] [a0009f05]
0x5f6c: beq       #0x5f7c [0200000a]
0x5f70: bl        #0x5f70 [feffffeb] ; reloc=arch_phys_to_noncache/type28
0x5f74: mov       r6, r0 [0060a0e1]
0x5f78: ldr       r0, [pc, #0x94] [94009fe5]
0x5f7c: bl        #0x5f7c [feffffeb] ; reloc=printk/type28
0x5f80: mov       r5, #0 [0050a0e3]
0x5f84: b         #0x5fcc [100000ea]
0x5f88: tst       r5, #0xf [0f0015e3]
0x5f8c: bne       #0x5f9c [0200001a]
0x5f90: ldr       r0, [pc, #0x80] [80009fe5]
0x5f94: mov       r1, r5 [0510a0e1]
0x5f98: bl        #0x5f98 [feffffeb] ; reloc=printk/type28
0x5f9c: ldr       r0, [pc, #0x78] [78009fe5]
0x5fa0: ldrb      r1, [r6, r5] [0510d6e7]
0x5fa4: bl        #0x5fa4 [feffffeb] ; reloc=printk/type28
0x5fa8: and       r3, r5, #0xf [0f3005e2]
0x5fac: cmp       r3, #0xf [0f0053e3]
0x5fb0: bne       #0x5fbc [0100001a]
0x5fb4: ldr       r0, [pc, #0x64] [64009fe5]
0x5fb8: bl        #0x5fb8 [feffffeb] ; reloc=printk/type28
0x5fbc: movw      r3, #0x401 [013400e3]
0x5fc0: cmp       r5, r3 [030055e1]
0x5fc4: beq       #0x5fd8 [0300000a]
0x5fc8: add       r5, r5, #1 [015085e2]
0x5fcc: ldr       r3, [r4, #0xc] [0c3094e5]
0x5fd0: cmp       r5, r3 [030055e1]
0x5fd4: blo       #0x5f88 [ebffff3a]
0x5fd8: ldr       r0, [pc, #0x40] [40009fe5]
0x5fdc: bl        #0x5fdc [feffffeb] ; reloc=printk/type28
0x5fe0: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
0x5fe4: strdeq    r0, r1, [r0], -r4 [f4070000] ; reloc=(unnamed)/type2
0x5fe8: andeq     r0, r0, sb, lsl #13 [89060000] ; reloc=(unnamed)/type2
0x5fec: strheq    r0, [r0], -r3 [b3060000] ; reloc=(unnamed)/type2
0x5ff0: andeq     r0, r0, r7, asr #13 [c7060000] ; reloc=(unnamed)/type2
0x5ff4: ldrdeq    r0, r1, [r0], -fp [db060000] ; reloc=(unnamed)/type2
0x5ff8: andeq     r0, r0, fp, lsr #14 [2b070000] ; reloc=(unnamed)/type2
0x5ffc: andeq     r0, r0, r5, lsr #16 [25080000] ; reloc=(unnamed)/type2
0x6000: andeq     r0, r0, r3, asr r7 [53070000] ; reloc=(unnamed)/type2
0x6004: andeq     r0, r0, r7, ror #14 [67070000] ; reloc=(unnamed)/type2
0x6008: andeq     r0, r0, fp, ror r7 [7b070000] ; reloc=(unnamed)/type2
0x600c: strheq    r0, [r0], -r7 [b7070000] ; reloc=(unnamed)/type2
0x6010: ldrdeq    r0, r1, [r0], -r6 [d6070000] ; reloc=(unnamed)/type2
0x6014: strheq    r0, [r0], -sp [bd070000] ; reloc=(unnamed)/type2
0x6018: andeq     r0, r0, r6, ror #15 [e6070000] ; reloc=(unnamed)/type2
0x601c: andeq     r0, r0, ip, ror #15 [ec070000] ; reloc=(unnamed)/type2
0x6020: strdeq    r0, r1, [r0], -r2 [f2070000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_set_error at 0x6024 (48 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x6024: mov       ip, sp [0dc0a0e1]
0x6028: push      {fp, ip, lr, pc} [00d82de9]
0x602c: sub       fp, ip, #4 [04b04ce2]
0x6030: mov       r3, #0 [0030a0e3]
0x6034: strb      r1, [r0, #1] [0110c0e5]
0x6038: strb      r3, [r0] [0030c0e5]
0x603c: strb      r3, [r0, #4] [0430c0e5]
0x6040: strb      r3, [r0, #5] [0530c0e5]
0x6044: strh      r3, [r0, #6] [b630c0e1]
0x6048: str       r3, [r0, #8] [083080e5]
0x604c: str       r3, [r0, #0xc] [0c3080e5]
0x6050: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_senser_set_notify_address at 0x6054 (52 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x6054: mov       ip, sp [0dc0a0e1]
0x6058: push      {fp, ip, lr, pc} [00d82de9]
0x605c: sub       fp, ip, #4 [04b04ce2]
0x6060: mov       ip, #2 [02c0a0e3]
0x6064: strb      r1, [r0, #1] [0110c0e5]
0x6068: strb      ip, [r0] [00c0c0e5]
0x606c: mov       r1, #0 [0010a0e3]
0x6070: str       r2, [r0, #8] [082080e5]
0x6074: strb      r1, [r0, #4] [0410c0e5]
0x6078: strb      r1, [r0, #5] [0510c0e5]
0x607c: strh      r1, [r0, #6] [b610c0e1]
0x6080: str       r3, [r0, #0xc] [0c3080e5]
0x6084: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_senser_set_process_end at 0x6088 (52 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x6088: mov       ip, sp [0dc0a0e1]
0x608c: push      {fp, ip, lr, pc} [00d82de9]
0x6090: sub       fp, ip, #4 [04b04ce2]
0x6094: mov       ip, #8 [08c0a0e3]
0x6098: strb      r1, [r0, #1] [0110c0e5]
0x609c: strb      ip, [r0] [00c0c0e5]
0x60a0: mov       r1, #0 [0010a0e3]
0x60a4: str       r2, [r0, #8] [082080e5]
0x60a8: strb      r1, [r0, #4] [0410c0e5]
0x60ac: strb      r1, [r0, #5] [0510c0e5]
0x60b0: strh      r1, [r0, #6] [b610c0e1]
0x60b4: str       r3, [r0, #0xc] [0c3080e5]
0x60b8: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_senser_set_finish_delete_data at 0x60bc (52 bytes, ARM)

Calls:
- None decoded.

Literal references:
- None decoded.

~~~asm
0x60bc: mov       ip, sp [0dc0a0e1]
0x60c0: push      {fp, ip, lr, pc} [00d82de9]
0x60c4: sub       fp, ip, #4 [04b04ce2]
0x60c8: mov       r3, #0x20 [2030a0e3]
0x60cc: strb      r1, [r0, #1] [0110c0e5]
0x60d0: strb      r3, [r0] [0030c0e5]
0x60d4: mov       r3, #0 [0030a0e3]
0x60d8: strb      r3, [r0, #4] [0430c0e5]
0x60dc: strb      r3, [r0, #5] [0530c0e5]
0x60e0: strh      r3, [r0, #6] [b630c0e1]
0x60e4: str       r3, [r0, #8] [083080e5]
0x60e8: str       r3, [r0, #0xc] [0c3080e5]
0x60ec: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

#### backup_senser_malloc at 0x60f0 (672 bytes, ARM)

Calls:
- 0x614c -> 0x614c (osal_dynamic_id/type28).
- 0x6184 -> 0x6184 (osal_valloc_msg_wait/type28).
- 0x61e8 -> 0x61e8 (osal_snd_msg/type28).
- 0x620c -> 0x620c (backup_logrec/type28).
- 0x6218 -> 0x6218 (osal_free_msg/type28).
- 0x624c -> 0x624c (osal_rcv_msg_tmo/type28).
- 0x6274 -> 0x6274 (backup_logrec/type28).
- 0x62a4 -> 0x62a4 (backup_logrec/type28).
- 0x62d0 -> 0x62d0 (backup_logrec/type28).
- 0x62e0 -> 0x62e0 (arch_phys_to_cache/type28).
- 0x62f4 -> 0x62f4 (___dma_single_cpu_to_dev/type28).
- 0x631c -> 0x631c (osal_free_msg/type28).
- 0x6340 -> 0x6340 (backup_logrec/type28).
- 0x6350 -> 0x6350 (osal_dynamic_id/type28).
- 0x6374 -> 0x6374 (backup_logrec/type28).

Literal references:
- 0x6138 -> 0x6384; word 00000839; (unnamed)/type2.
- 0x6168 -> 0x6384; word 00000839; (unnamed)/type2.
- 0x6174 -> 0x6388; word 0061003c; no relocation.
- 0x61a0 -> 0x6384; word 00000839; (unnamed)/type2.
- 0x61b0 -> 0x6388; word 0061003c; no relocation.
- 0x61c4 -> 0x638c; word 001a3917; no relocation.
- 0x61fc -> 0x6384; word 00000839; (unnamed)/type2.
- 0x6210 -> 0x6388; word 0061003c; no relocation.
- 0x6238 -> 0x6384; word 00000839; (unnamed)/type2.
- 0x6258 -> 0x6384; word 00000839; (unnamed)/type2.
- 0x6290 -> 0x6384; word 00000839; (unnamed)/type2.
- 0x62bc -> 0x6384; word 00000839; (unnamed)/type2.
- 0x62f8 -> 0x638c; word 001a3917; no relocation.
- 0x632c -> 0x6384; word 00000839; (unnamed)/type2.
- 0x6360 -> 0x6384; word 00000839; (unnamed)/type2.

~~~asm
0x60f0: mov       ip, sp [0dc0a0e1]
0x60f4: push      {r4, r5, r6, r7, r8, fp, ip, lr, pc} [f0d92de9]
0x60f8: sub       fp, ip, #4 [04b04ce2]
0x60fc: sub       sp, sp, #0x1c [1cd04de2]
0x6100: ldr       r3, [r0, #0xc] [0c3090e5]
0x6104: mov       r5, r0 [0050a0e1]
0x6108: mov       r7, r1 [0170a0e1]
0x610c: cmp       r3, #0 [000053e3]
0x6110: bne       #0x6120 [0200001a]
0x6114: ldr       r4, [r0] [004090e5]
0x6118: cmp       r4, #0 [000054e3]
0x611c: beq       #0x6140 [0700000a]
0x6120: mov       r4, #0 [0040a0e3]
0x6124: mov       r0, #0x81 [8100a0e3]
0x6128: str       r4, [sp] [00408de5]
0x612c: mov       r2, r4 [0420a0e1]
0x6130: str       r4, [sp, #4] [04408de5]
0x6134: mov       r3, r4 [0430a0e1]
0x6138: ldr       r1, [pc, #0x244] [44129fe5]
0x613c: b         #0x6374 [8c0000ea]
0x6140: mov       r0, #0x2a [2a00a0e3]
0x6144: mov       r1, #0x3e [3e10a0e3]
0x6148: sub       r2, fp, #0x28 [28204be2]
0x614c: bl        #0x614c [feffffeb] ; reloc=osal_dynamic_id/type28
0x6150: subs      r6, r0, #0 [006050e2]
0x6154: beq       #0x6174 [0600000a]
0x6158: str       r4, [sp] [00408de5]
0x615c: mov       r0, #0x81 [8100a0e3]
0x6160: str       r4, [sp, #4] [04408de5]
0x6164: mov       r2, #1 [0120a0e3]
0x6168: ldr       r1, [pc, #0x214] [14129fe5]
0x616c: mov       r3, r6 [0630a0e1]
0x6170: b         #0x6374 [7f0000ea]
0x6174: ldr       r0, [pc, #0x20c] [0c029fe5]
0x6178: sub       r1, fp, #0x2c [2c104be2]
0x617c: mov       r2, #0x18 [1820a0e3]
0x6180: mov       r3, #1 [0130a0e3]
0x6184: bl        #0x6184 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x6188: subs      r4, r0, #0 [004050e2]
0x618c: beq       #0x61a8 [0500000a]
0x6190: str       r6, [sp] [00608de5]
0x6194: mov       r0, #0x81 [8100a0e3]
0x6198: str       r6, [sp, #4] [04608de5]
0x619c: mov       r2, #2 [0220a0e3]
0x61a0: ldr       r1, [pc, #0x1dc] [dc119fe5]
0x61a4: b         #0x626c [300000ea]
0x61a8: ldr       r2, [fp, #-0x28] [28201be5]
0x61ac: ldr       r3, [fp, #-0x2c] [2c301be5]
0x61b0: ldr       r0, [pc, #0x1d0] [d0019fe5]
0x61b4: str       r2, [r3, #-4] [042003e5]
0x61b8: mov       r2, #1 [0120a0e3]
0x61bc: ldr       r3, [fp, #-0x2c] [2c301be5]
0x61c0: strh      r2, [r3] [b020c3e1]
0x61c4: ldr       r2, [pc, #0x1c0] [c0219fe5]
0x61c8: str       r4, [r3, #8] [084083e5]
0x61cc: strh      r7, [r3, #0x14] [b471c3e1]
0x61d0: str       r2, [r3, #4] [042083e5]
0x61d4: movw      r2, #0xe678 [78260ee3]
0x61d8: ldr       r1, [fp, #-0x2c] [2c101be5]
0x61dc: str       r2, [r3, #0xc] [0c2083e5]
0x61e0: mov       r2, #1 [0120a0e3]
0x61e4: strh      r2, [r3, #0x16] [b621c3e1]
0x61e8: bl        #0x61e8 [feffffeb] ; reloc=osal_snd_msg/type28
0x61ec: subs      r6, r0, #0 [006050e2]
0x61f0: beq       #0x6240 [1200000a]
0x61f4: mov       r3, r6 [0630a0e1]
0x61f8: mov       r0, #0x81 [8100a0e3]
0x61fc: ldr       r1, [pc, #0x180] [80119fe5]
0x6200: mov       r2, #3 [0320a0e3]
0x6204: str       r4, [sp] [00408de5]
0x6208: str       r4, [sp, #4] [04408de5]
0x620c: bl        #0x620c [feffffeb] ; reloc=backup_logrec/type28
0x6210: ldr       r0, [pc, #0x170] [70019fe5]
0x6214: ldr       r1, [fp, #-0x2c] [2c101be5]
0x6218: bl        #0x6218 [feffffeb] ; reloc=osal_free_msg/type28
0x621c: subs      r3, r0, #0 [003050e2]
0x6220: moveq     r4, r3 [0340a001]
0x6224: beq       #0x6344 [4600000a]
0x6228: str       r4, [sp] [00408de5]
0x622c: mov       r0, #0x81 [8100a0e3]
0x6230: str       r4, [sp, #4] [04408de5]
0x6234: mov       r2, #4 [0420a0e3]
0x6238: ldr       r1, [pc, #0x144] [44119fe5]
0x623c: b         #0x6340 [3f0000ea]
0x6240: ldr       r0, [fp, #-0x28] [28001be5]
0x6244: sub       r1, fp, #0x30 [30104be2]
0x6248: movw      r2, #0xea60 [602a0ee3]
0x624c: bl        #0x624c [feffffeb] ; reloc=osal_rcv_msg_tmo/type28
0x6250: subs      r4, r0, #0 [004050e2]
0x6254: beq       #0x627c [0800000a]
0x6258: ldr       r1, [pc, #0x124] [24119fe5]
0x625c: mov       r0, #0x81 [8100a0e3]
0x6260: mov       r2, #5 [0520a0e3]
0x6264: str       r6, [sp] [00608de5]
0x6268: str       r6, [sp, #4] [04608de5]
0x626c: mov       r3, r4 [0430a0e1]
0x6270: mov       r4, r6 [0640a0e1]
0x6274: bl        #0x6274 [feffffeb] ; reloc=backup_logrec/type28
0x6278: b         #0x6344 [310000ea]
0x627c: ldr       r8, [fp, #-0x30] [30801be5]
0x6280: ldrh      r6, [r8, #2] [b260d8e1]
0x6284: cmp       r6, #0 [000056e3]
0x6288: beq       #0x62ac [0700000a]
0x628c: mov       r0, #0x81 [8100a0e3]
0x6290: ldr       r1, [pc, #0xec] [ec109fe5]
0x6294: mov       r2, #6 [0620a0e3]
0x6298: sxth      r3, r6 [7630bfe6]
0x629c: str       r4, [sp] [00408de5]
0x62a0: str       r4, [sp, #4] [04408de5]
0x62a4: bl        #0x62a4 [feffffeb] ; reloc=backup_logrec/type28
0x62a8: b         #0x6314 [190000ea]
0x62ac: ldr       r3, [r8, #0x14] [143098e5]
0x62b0: cmp       r7, r3 [030057e1]
0x62b4: bls       #0x62d8 [0700009a]
0x62b8: mov       r0, #0x81 [8100a0e3]
0x62bc: ldr       r1, [pc, #0xc0] [c0109fe5]
0x62c0: mov       r2, #7 [0720a0e3]
0x62c4: str       r6, [sp] [00608de5]
0x62c8: str       r6, [sp, #4] [04608de5]
0x62cc: mov       r4, r6 [0640a0e1]
0x62d0: bl        #0x62d0 [feffffeb] ; reloc=backup_logrec/type28
0x62d4: b         #0x6314 [0e0000ea]
0x62d8: ldr       r4, [r8, #0x10] [104098e5]
0x62dc: mov       r0, r4 [0400a0e1]
0x62e0: bl        #0x62e0 [feffffeb] ; reloc=arch_phys_to_cache/type28
0x62e4: cmp       r0, #0 [000050e3]
0x62e8: beq       #0x62f8 [0200000a]
0x62ec: mov       r1, #0x100000 [0116a0e3]
0x62f0: mov       r2, #2 [0220a0e3]
0x62f4: bl        #0x62f4 [feffffeb] ; reloc=___dma_single_cpu_to_dev/type28
0x62f8: ldr       r3, [pc, #0x8c] [8c309fe5]
0x62fc: str       r4, [r5] [004085e5]
0x6300: str       r3, [r5, #4] [043085e5]
0x6304: ldrh      r3, [r8, #4] [b430d8e1]
0x6308: str       r3, [r5, #8] [083085e5]
0x630c: mov       r3, #1 [0130a0e3]
0x6310: str       r3, [r5, #0xc] [0c3085e5]
0x6314: ldr       r0, [fp, #-0x28] [28001be5]
0x6318: ldr       r1, [fp, #-0x30] [30101be5]
0x631c: bl        #0x631c [feffffeb] ; reloc=osal_free_msg/type28
0x6320: subs      r3, r0, #0 [003050e2]
0x6324: beq       #0x6344 [0600000a]
0x6328: mov       r2, #0 [0020a0e3]
0x632c: ldr       r1, [pc, #0x50] [50109fe5]
0x6330: str       r2, [sp] [00208de5]
0x6334: mov       r0, #0x81 [8100a0e3]
0x6338: str       r2, [sp, #4] [04208de5]
0x633c: add       r2, r2, #8 [082082e2]
0x6340: bl        #0x6340 [feffffeb] ; reloc=backup_logrec/type28
0x6344: mov       r0, #0x4a [4a00a0e3]
0x6348: mov       r1, #0 [0010a0e3]
0x634c: ldr       r2, [fp, #-0x28] [28201be5]
0x6350: bl        #0x6350 [feffffeb] ; reloc=osal_dynamic_id/type28
0x6354: subs      r3, r0, #0 [003050e2]
0x6358: beq       #0x6378 [0600000a]
0x635c: mov       r2, #0 [0020a0e3]
0x6360: ldr       r1, [pc, #0x1c] [1c109fe5]
0x6364: str       r2, [sp] [00208de5]
0x6368: mov       r0, #0x81 [8100a0e3]
0x636c: str       r2, [sp, #4] [04208de5]
0x6370: add       r2, r2, #9 [092082e2]
0x6374: bl        #0x6374 [feffffeb] ; reloc=backup_logrec/type28
0x6378: mov       r0, r4 [0400a0e1]
0x637c: sub       sp, fp, #0x20 [20d04be2]
0x6380: ldm       sp, {r4, r5, r6, r7, r8, fp, sp, pc} [f0a99de8]
0x6384: andeq     r0, r0, sb, lsr r8 [39080000] ; reloc=(unnamed)/type2
0x6388: rsbeq     r0, r1, ip, lsr r0 [3c006100]
0x638c: andseq    r3, sl, r7, lsl sb [17391a00]
~~~

#### backup_senser_free at 0x6390 (544 bytes, ARM)

Calls:
- 0x63e4 -> 0x63e4 (osal_dynamic_id/type28).
- 0x6420 -> 0x6420 (osal_valloc_msg_wait/type28).
- 0x6478 -> 0x6478 (osal_snd_msg/type28).
- 0x649c -> 0x649c (backup_logrec/type28).
- 0x64a8 -> 0x64a8 (osal_free_msg/type28).
- 0x64d8 -> 0x64d8 (osal_rcv_msg_tmo/type28).
- 0x6524 -> 0x6524 (backup_logrec/type28).
- 0x6544 -> 0x6544 (osal_free_msg/type28).
- 0x6568 -> 0x6568 (backup_logrec/type28).
- 0x6578 -> 0x6578 (osal_dynamic_id/type28).
- 0x659c -> 0x659c (backup_logrec/type28).

Literal references:
- 0x63d0 -> 0x65a8; word 0000084e; (unnamed)/type2.
- 0x6408 -> 0x65a8; word 0000084e; (unnamed)/type2.
- 0x6410 -> 0x65ac; word 0061003c; no relocation.
- 0x643c -> 0x65a8; word 0000084e; (unnamed)/type2.
- 0x6450 -> 0x65ac; word 0061003c; no relocation.
- 0x648c -> 0x65a8; word 0000084e; (unnamed)/type2.
- 0x64a0 -> 0x65ac; word 0061003c; no relocation.
- 0x64c4 -> 0x65a8; word 0000084e; (unnamed)/type2.
- 0x64f4 -> 0x65a8; word 0000084e; (unnamed)/type2.
- 0x651c -> 0x65a8; word 0000084e; (unnamed)/type2.
- 0x6554 -> 0x65a8; word 0000084e; (unnamed)/type2.
- 0x6588 -> 0x65a8; word 0000084e; (unnamed)/type2.

~~~asm
0x6390: mov       ip, sp [0dc0a0e1]
0x6394: push      {r4, r5, r6, fp, ip, lr, pc} [70d82de9]
0x6398: sub       fp, ip, #4 [04b04ce2]
0x639c: sub       sp, sp, #0x1c [1cd04de2]
0x63a0: ldr       r3, [r0, #0xc] [0c3090e5]
0x63a4: mov       r4, r0 [0040a0e1]
0x63a8: cmp       r3, #0 [000053e3]
0x63ac: beq       #0x63bc [0200000a]
0x63b0: ldr       r3, [r0] [003090e5]
0x63b4: cmp       r3, #0 [000053e3]
0x63b8: bne       #0x63d8 [0600001a]
0x63bc: mov       r2, #0 [0020a0e3]
0x63c0: mov       r0, #0x81 [8100a0e3]
0x63c4: str       r2, [sp] [00208de5]
0x63c8: mov       r3, r2 [0230a0e1]
0x63cc: str       r2, [sp, #4] [04208de5]
0x63d0: ldr       r1, [pc, #0x1d0] [d0119fe5]
0x63d4: b         #0x659c [700000ea]
0x63d8: mov       r0, #0x2a [2a00a0e3]
0x63dc: mov       r1, #0x3e [3e10a0e3]
0x63e0: sub       r2, fp, #0x20 [20204be2]
0x63e4: bl        #0x63e4 [feffffeb] ; reloc=osal_dynamic_id/type28
0x63e8: subs      r6, r0, #0 [006050e2]
0x63ec: beq       #0x6410 [0700000a]
0x63f0: mov       r3, #0 [0030a0e3]
0x63f4: mov       r0, #0x81 [8100a0e3]
0x63f8: str       r3, [sp] [00308de5]
0x63fc: mov       r2, #1 [0120a0e3]
0x6400: str       r3, [sp, #4] [04308de5]
0x6404: mov       r3, r6 [0630a0e1]
0x6408: ldr       r1, [pc, #0x198] [98119fe5]
0x640c: b         #0x659c [620000ea]
0x6410: ldr       r0, [pc, #0x194] [94019fe5]
0x6414: sub       r1, fp, #0x24 [24104be2]
0x6418: mov       r2, #0x18 [1820a0e3]
0x641c: mov       r3, #1 [0130a0e3]
0x6420: bl        #0x6420 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x6424: subs      r5, r0, #0 [005050e2]
0x6428: beq       #0x6448 [0600000a]
0x642c: str       r6, [sp] [00608de5]
0x6430: mov       r0, #0x81 [8100a0e3]
0x6434: str       r6, [sp, #4] [04608de5]
0x6438: mov       r2, #2 [0220a0e3]
0x643c: ldr       r1, [pc, #0x164] [64119fe5]
0x6440: mov       r3, r5 [0530a0e1]
0x6444: b         #0x6568 [470000ea]
0x6448: ldr       r2, [fp, #-0x20] [20201be5]
0x644c: ldr       r3, [fp, #-0x24] [24301be5]
0x6450: ldr       r0, [pc, #0x154] [54019fe5]
0x6454: str       r2, [r3, #-4] [042003e5]
0x6458: mov       r2, #4 [0420a0e3]
0x645c: ldr       r3, [fp, #-0x24] [24301be5]
0x6460: strh      r2, [r3] [b020c3e1]
0x6464: ldrh      r2, [r4, #8] [b820d4e1]
0x6468: strh      r2, [r3, #2] [b220c3e1]
0x646c: mov       r2, #2 [0220a0e3]
0x6470: ldr       r1, [fp, #-0x24] [24101be5]
0x6474: strh      r2, [r3, #0x16] [b621c3e1]
0x6478: bl        #0x6478 [feffffeb] ; reloc=osal_snd_msg/type28
0x647c: subs      r6, r0, #0 [006050e2]
0x6480: beq       #0x64cc [1100000a]
0x6484: mov       r3, r6 [0630a0e1]
0x6488: mov       r0, #0x81 [8100a0e3]
0x648c: ldr       r1, [pc, #0x114] [14119fe5]
0x6490: mov       r2, #3 [0320a0e3]
0x6494: str       r5, [sp] [00508de5]
0x6498: str       r5, [sp, #4] [04508de5]
0x649c: bl        #0x649c [feffffeb] ; reloc=backup_logrec/type28
0x64a0: ldr       r0, [pc, #0x104] [04019fe5]
0x64a4: ldr       r1, [fp, #-0x24] [24101be5]
0x64a8: bl        #0x64a8 [feffffeb] ; reloc=osal_free_msg/type28
0x64ac: subs      r3, r0, #0 [003050e2]
0x64b0: beq       #0x656c [2d00000a]
0x64b4: str       r5, [sp] [00508de5]
0x64b8: mov       r0, #0x81 [8100a0e3]
0x64bc: str       r5, [sp, #4] [04508de5]
0x64c0: mov       r2, #4 [0420a0e3]
0x64c4: ldr       r1, [pc, #0xdc] [dc109fe5]
0x64c8: b         #0x6568 [260000ea]
0x64cc: ldr       r0, [fp, #-0x20] [20001be5]
0x64d0: sub       r1, fp, #0x28 [28104be2]
0x64d4: movw      r2, #0xea60 [602a0ee3]
0x64d8: bl        #0x64d8 [feffffeb] ; reloc=osal_rcv_msg_tmo/type28
0x64dc: subs      r3, r0, #0 [003050e2]
0x64e0: beq       #0x64fc [0500000a]
0x64e4: str       r6, [sp] [00608de5]
0x64e8: mov       r0, #0x81 [8100a0e3]
0x64ec: str       r6, [sp, #4] [04608de5]
0x64f0: mov       r2, #5 [0520a0e3]
0x64f4: ldr       r1, [pc, #0xac] [ac109fe5]
0x64f8: b         #0x6568 [1a0000ea]
0x64fc: ldr       r2, [fp, #-0x28] [28201be5]
0x6500: ldrh      ip, [r2, #2] [b2c0d2e1]
0x6504: cmp       ip, #0 [00005ce3]
0x6508: beq       #0x652c [0700000a]
0x650c: str       r3, [sp] [00308de5]
0x6510: mov       r0, #0x81 [8100a0e3]
0x6514: str       r3, [sp, #4] [04308de5]
0x6518: mov       r2, #6 [0620a0e3]
0x651c: ldr       r1, [pc, #0x84] [84109fe5]
0x6520: sxth      r3, ip [7c30bfe6]
0x6524: bl        #0x6524 [feffffeb] ; reloc=backup_logrec/type28
0x6528: b         #0x653c [030000ea]
0x652c: str       ip, [r4] [00c084e5]
0x6530: str       ip, [r4, #4] [04c084e5]
0x6534: str       ip, [r4, #8] [08c084e5]
0x6538: str       ip, [r4, #0xc] [0cc084e5]
0x653c: ldr       r0, [fp, #-0x20] [20001be5]
0x6540: ldr       r1, [fp, #-0x28] [28101be5]
0x6544: bl        #0x6544 [feffffeb] ; reloc=osal_free_msg/type28
0x6548: subs      r3, r0, #0 [003050e2]
0x654c: beq       #0x656c [0600000a]
0x6550: mov       r2, #0 [0020a0e3]
0x6554: ldr       r1, [pc, #0x4c] [4c109fe5]
0x6558: str       r2, [sp] [00208de5]
0x655c: mov       r0, #0x81 [8100a0e3]
0x6560: str       r2, [sp, #4] [04208de5]
0x6564: add       r2, r2, #7 [072082e2]
0x6568: bl        #0x6568 [feffffeb] ; reloc=backup_logrec/type28
0x656c: mov       r0, #0x4a [4a00a0e3]
0x6570: mov       r1, #0 [0010a0e3]
0x6574: ldr       r2, [fp, #-0x20] [20201be5]
0x6578: bl        #0x6578 [feffffeb] ; reloc=osal_dynamic_id/type28
0x657c: subs      r3, r0, #0 [003050e2]
0x6580: beq       #0x65a0 [0600000a]
0x6584: mov       r2, #0 [0020a0e3]
0x6588: ldr       r1, [pc, #0x18] [18109fe5]
0x658c: str       r2, [sp] [00208de5]
0x6590: mov       r0, #0x81 [8100a0e3]
0x6594: str       r2, [sp, #4] [04208de5]
0x6598: add       r2, r2, #8 [082082e2]
0x659c: bl        #0x659c [feffffeb] ; reloc=backup_logrec/type28
0x65a0: sub       sp, fp, #0x18 [18d04be2]
0x65a4: ldm       sp, {r4, r5, r6, fp, sp, pc} [70a89de8]
0x65a8: andeq     r0, r0, lr, asr #16 [4e080000] ; reloc=(unnamed)/type2
0x65ac: rsbeq     r0, r1, ip, lsr r0 [3c006100]
~~~

#### backup_senser_cmd_read at 0x65b0 (588 bytes, ARM)

Calls:
- 0x65f4 -> 0x65f4 (backup_senser_free/type28).
- 0x6618 -> 0x6618 (__memzero/type28).
- 0x6638 -> 0x6638 (backup_logrec/type28).
- 0x6664 -> 0x6664 (Backup_get_datasize/type28).
- 0x669c -> 0x669c (Backup_read/type28).
- 0x66c0 -> 0x66c0 (memcpy/type28).
- 0x66d4 -> 0x66d4 (backup_senser_malloc/type28).
- 0x66f8 -> 0x66f8 (backup_logrec/type28).
- 0x6700 -> 0x6700 (arch_phys_to_noncache/type28).
- 0x670c -> 0x670c (Backup_read/type28).
- 0x6718 -> 0x6718 (arch_phys_to_cache/type28).
- 0x672c -> 0x672c (___dma_single_cpu_to_dev/type28).
- 0x6740 -> 0x6740 (backup_senser_set_process_end/type28).
- 0x674c -> 0x674c (backup_senser_free/type28).
- 0x6780 -> 0x6780 (backup_senser_set_finish_delete_data/type28).
- 0x67a4 -> 0x67a4 (backup_senser_free/type28).
- 0x67c4 -> 0x67c4 (__memzero/type28).
- 0x67d0 -> 0x67d0 (backup_senser_set_error/type28).

Literal references:
- 0x65c8 -> 0x67e8; word 000000ec; (unnamed)/type2.
- 0x65f8 -> 0x67e8; word 000000ec; (unnamed)/type2.
- 0x6624 -> 0x67ec; word 00000861; (unnamed)/type2.
- 0x6658 -> 0x67f0; word 00000866; (unnamed)/type2.
- 0x6680 -> 0x67f0; word 00000866; (unnamed)/type2.
- 0x66e0 -> 0x67f0; word 00000866; (unnamed)/type2.
- 0x6760 -> 0x67f4; word 00000878; (unnamed)/type2.
- 0x6788 -> 0x67e8; word 000000ec; (unnamed)/type2.
- 0x67ac -> 0x67f8; word 00000100; (unnamed)/type2.

~~~asm
0x65b0: mov       ip, sp [0dc0a0e1]
0x65b4: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x65b8: sub       fp, ip, #4 [04b04ce2]
0x65bc: sub       sp, sp, #8 [08d04de2]
0x65c0: ldrb      r3, [r0] [0030d0e5]
0x65c4: mov       r6, r0 [0060a0e1]
0x65c8: ldr       r5, [pc, #0x218] [18529fe5]
0x65cc: cmp       r3, #1 [010053e3]
0x65d0: beq       #0x65e0 [0200000a]
0x65d4: cmp       r3, #0x10 [100053e3]
0x65d8: bne       #0x6788 [6a00001a]
0x65dc: b         #0x6748 [590000ea]
0x65e0: str       r3, [r5] [003085e5]
0x65e4: ldr       r3, [r5, #0x10] [103095e5]
0x65e8: cmp       r3, #0 [000053e3]
0x65ec: beq       #0x65f8 [0100000a]
0x65f0: add       r0, r5, #4 [040085e2]
0x65f4: bl        #0x65f4 [feffffeb] ; reloc=backup_senser_free/type28
0x65f8: ldr       r8, [pc, #0x1e8] [e8819fe5]
0x65fc: mov       r4, #0 [0040a0e3]
0x6600: mov       r1, #0x140 [051da0e3]
0x6604: str       r4, [r5, #4] [044085e5]
0x6608: add       r0, r8, #0x14 [140088e2]
0x660c: str       r4, [r5, #8] [084085e5]
0x6610: str       r4, [r5, #0xc] [0c4085e5]
0x6614: str       r4, [r5, #0x10] [104085e5]
0x6618: bl        #0x6618 [feffffeb] ; reloc=__memzero/type28
0x661c: ldr       r7, [r6, #0x1c] [1c7096e5]
0x6620: mov       r0, #3 [0300a0e3]
0x6624: ldr       r1, [pc, #0x1c0] [c0119fe5]
0x6628: mov       r2, r7 [0720a0e1]
0x662c: mov       r3, r4 [0430a0e1]
0x6630: str       r4, [sp] [00408de5]
0x6634: str       r4, [sp, #4] [04408de5]
0x6638: bl        #0x6638 [feffffeb] ; reloc=backup_logrec/type28
0x663c: ldr       sl, [r5] [00a095e5]
0x6640: cmp       sl, #1 [01005ae3]
0x6644: beq       #0x6660 [0500000a]
0x6648: str       r4, [sp] [00408de5]
0x664c: mov       r0, #0x81 [8100a0e3]
0x6650: str       r4, [sp, #4] [04408de5]
0x6654: mov       r2, r4 [0420a0e1]
0x6658: ldr       r1, [pc, #0x190] [90119fe5]
0x665c: b         #0x6770 [430000ea]
0x6660: mov       r0, r7 [0700a0e1]
0x6664: bl        #0x6664 [feffffeb] ; reloc=Backup_get_datasize/type28
0x6668: subs      r5, r0, #0 [005050e2]
0x666c: bge       #0x668c [060000aa]
0x6670: str       r5, [sp] [00508de5]
0x6674: mov       r0, #0x81 [8100a0e3]
0x6678: str       r4, [sp, #4] [04408de5]
0x667c: mov       r2, sl [0a20a0e1]
0x6680: ldr       r1, [pc, #0x168] [68119fe5]
0x6684: mov       r3, r7 [0730a0e1]
0x6688: b         #0x66f8 [1a0000ea]
0x668c: cmp       r5, #0x130 [130e55e3]
0x6690: bgt       #0x66b4 [070000ca]
0x6694: add       r1, r6, #0x10 [101086e2]
0x6698: mov       r0, r7 [0700a0e1]
0x669c: bl        #0x669c [feffffeb] ; reloc=Backup_read/type28
0x66a0: mov       r1, sl [0a10a0e1]
0x66a4: mov       r2, r4 [0420a0e1]
0x66a8: mov       r3, r0 [0030a0e1]
0x66ac: mov       r0, r6 [0600a0e1]
0x66b0: b         #0x6740 [220000ea]
0x66b4: mov       r1, r6 [0610a0e1]
0x66b8: mov       r2, #0x140 [052da0e3]
0x66bc: add       r0, r8, #0x14 [140088e2]
0x66c0: bl        #0x66c0 [feffffeb] ; reloc=memcpy/type28
0x66c4: mov       r0, r8 [0800a0e1]
0x66c8: mov       r3, #0x10 [1030a0e3]
0x66cc: mov       r1, r5 [0510a0e1]
0x66d0: str       r3, [r0], #4 [043080e4]
0x66d4: bl        #0x66d4 [feffffeb] ; reloc=backup_senser_malloc/type28
0x66d8: subs      r4, r0, #0 [004050e2]
0x66dc: bne       #0x6700 [0700001a]
0x66e0: ldr       r1, [pc, #0x108] [08119fe5]
0x66e4: add       r0, r0, #0x81 [810080e2]
0x66e8: mov       r2, #2 [0220a0e3]
0x66ec: mov       r3, r4 [0430a0e1]
0x66f0: str       r4, [sp] [00408de5]
0x66f4: str       r4, [sp, #4] [04408de5]
0x66f8: bl        #0x66f8 [feffffeb] ; reloc=backup_logrec/type28
0x66fc: b         #0x6788 [210000ea]
0x6700: bl        #0x6700 [feffffeb] ; reloc=arch_phys_to_noncache/type28
0x6704: mov       r1, r0 [0010a0e1]
0x6708: mov       r0, r7 [0700a0e1]
0x670c: bl        #0x670c [feffffeb] ; reloc=Backup_read/type28
0x6710: mov       r7, r0 [0070a0e1]
0x6714: mov       r0, r4 [0400a0e1]
0x6718: bl        #0x6718 [feffffeb] ; reloc=arch_phys_to_cache/type28
0x671c: cmp       r0, #0 [000050e3]
0x6720: beq       #0x6730 [0200000a]
0x6724: mov       r1, r5 [0510a0e1]
0x6728: mov       r2, #2 [0220a0e3]
0x672c: bl        #0x672c [feffffeb] ; reloc=___dma_single_cpu_to_dev/type28
0x6730: mov       r0, r6 [0600a0e1]
0x6734: mov       r1, #1 [0110a0e3]
0x6738: mov       r2, r4 [0420a0e1]
0x673c: mov       r3, r7 [0730a0e1]
0x6740: bl        #0x6740 [feffffeb] ; reloc=backup_senser_set_process_end/type28
0x6744: b         #0x67dc [240000ea]
0x6748: add       r0, r5, #4 [040085e2]
0x674c: bl        #0x674c [feffffeb] ; reloc=backup_senser_free/type28
0x6750: ldr       r3, [r5] [003095e5]
0x6754: mov       r2, #0 [0020a0e3]
0x6758: cmp       r3, #0x10 [100053e3]
0x675c: beq       #0x6778 [0500000a]
0x6760: ldr       r1, [pc, #0x8c] [8c109fe5]
0x6764: mov       r0, #0x81 [8100a0e3]
0x6768: str       r2, [sp] [00208de5]
0x676c: str       r2, [sp, #4] [04208de5]
0x6770: mov       r3, r2 [0230a0e1]
0x6774: b         #0x66f8 [dfffffea]
0x6778: mov       r0, r6 [0600a0e1]
0x677c: mov       r1, #1 [0110a0e3]
0x6780: bl        #0x6780 [feffffeb] ; reloc=backup_senser_set_finish_delete_data/type28
0x6784: b         #0x67dc [140000ea]
0x6788: ldr       r4, [pc, #0x58] [58409fe5]
0x678c: mov       r3, #1 [0130a0e3]
0x6790: str       r3, [r4] [003084e5]
0x6794: ldr       r3, [r4, #0x10] [103094e5]
0x6798: cmp       r3, #0 [000053e3]
0x679c: beq       #0x67a8 [0100000a]
0x67a0: add       r0, r4, #4 [040084e2]
0x67a4: bl        #0x67a4 [feffffeb] ; reloc=backup_senser_free/type28
0x67a8: mov       r3, #0 [0030a0e3]
0x67ac: ldr       r0, [pc, #0x44] [44009fe5]
0x67b0: str       r3, [r4, #4] [043084e5]
0x67b4: mov       r1, #0x140 [051da0e3]
0x67b8: str       r3, [r4, #8] [083084e5]
0x67bc: str       r3, [r4, #0xc] [0c3084e5]
0x67c0: str       r3, [r4, #0x10] [103084e5]
0x67c4: bl        #0x67c4 [feffffeb] ; reloc=__memzero/type28
0x67c8: mov       r0, r6 [0600a0e1]
0x67cc: mov       r1, #0x81 [8110a0e3]
0x67d0: bl        #0x67d0 [feffffeb] ; reloc=backup_senser_set_error/type28
0x67d4: mvn       r0, #0 [0000e0e3]
0x67d8: b         #0x67e0 [000000ea]
0x67dc: mov       r0, #0 [0000a0e3]
0x67e0: sub       sp, fp, #0x24 [24d04be2]
0x67e4: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x67e8: andeq     r0, r0, ip, ror #1 [ec000000] ; reloc=(unnamed)/type2
0x67ec: andeq     r0, r0, r1, ror #16 [61080000] ; reloc=(unnamed)/type2
0x67f0: andeq     r0, r0, r6, ror #16 [66080000] ; reloc=(unnamed)/type2
0x67f4: andeq     r0, r0, r8, ror r8 [78080000] ; reloc=(unnamed)/type2
0x67f8: andeq     r0, r0, r0, lsl #2 [00010000] ; reloc=(unnamed)/type2
~~~

#### backup_senser_cmd_write at 0x67fc (684 bytes, ARM)

Calls:
- 0x6840 -> 0x6840 (backup_senser_free/type28).
- 0x6864 -> 0x6864 (__memzero/type28).
- 0x688c -> 0x688c (backup_logrec/type28).
- 0x68f4 -> 0x68f4 (Backup_write_vsize/type28).
- 0x6928 -> 0x6928 (backup_senser_set_process_end/type28).
- 0x693c -> 0x693c (memcpy/type28).
- 0x6950 -> 0x6950 (backup_senser_malloc/type28).
- 0x6970 -> 0x6970 (backup_logrec/type28).
- 0x6988 -> 0x6988 (backup_senser_set_notify_address/type28).
- 0x69c4 -> 0x69c4 (backup_logrec/type28).
- 0x69cc -> 0x69cc (backup_senser_free/type28).
- 0x69d4 -> 0x69d4 (arch_phys_to_noncache/type28).
- 0x69e8 -> 0x69e8 (Backup_write_vsize/type28).
- 0x69f4 -> 0x69f4 (backup_senser_free/type28).
- 0x6a30 -> 0x6a30 (backup_senser_set_process_end/type28).
- 0x6a58 -> 0x6a58 (backup_senser_free/type28).
- 0x6a78 -> 0x6a78 (__memzero/type28).
- 0x6a84 -> 0x6a84 (backup_senser_set_error/type28).

Literal references:
- 0x6814 -> 0x6a94; word 00000240; (unnamed)/type2.
- 0x6844 -> 0x6a94; word 00000240; (unnamed)/type2.
- 0x6878 -> 0x6a98; word 00000889; (unnamed)/type2.
- 0x68ac -> 0x6a9c; word 0000088f; (unnamed)/type2.
- 0x68d0 -> 0x6a9c; word 0000088f; (unnamed)/type2.
- 0x6910 -> 0x6a9c; word 0000088f; (unnamed)/type2.
- 0x695c -> 0x6a9c; word 0000088f; (unnamed)/type2.
- 0x69b4 -> 0x6aa0; word 000008a2; (unnamed)/type2.
- 0x6a10 -> 0x6aa0; word 000008a2; (unnamed)/type2.
- 0x6a3c -> 0x6a94; word 00000240; (unnamed)/type2.
- 0x6a60 -> 0x6aa4; word 00000254; (unnamed)/type2.

~~~asm
0x67fc: mov       ip, sp [0dc0a0e1]
0x6800: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x6804: sub       fp, ip, #4 [04b04ce2]
0x6808: sub       sp, sp, #8 [08d04de2]
0x680c: ldrb      r3, [r0] [0030d0e5]
0x6810: mov       r6, r0 [0060a0e1]
0x6814: ldr       r5, [pc, #0x278] [78529fe5]
0x6818: cmp       r3, #1 [010053e3]
0x681c: beq       #0x682c [0200000a]
0x6820: cmp       r3, #4 [040053e3]
0x6824: bne       #0x6a3c [8400001a]
0x6828: b         #0x6994 [590000ea]
0x682c: str       r3, [r5] [003085e5]
0x6830: ldr       r3, [r5, #0x10] [103095e5]
0x6834: cmp       r3, #0 [000053e3]
0x6838: beq       #0x6844 [0100000a]
0x683c: add       r0, r5, #4 [040085e2]
0x6840: bl        #0x6840 [feffffeb] ; reloc=backup_senser_free/type28
0x6844: ldr       sl, [pc, #0x248] [48a29fe5]
0x6848: mov       r4, #0 [0040a0e3]
0x684c: mov       r1, #0x140 [051da0e3]
0x6850: str       r4, [r5, #4] [044085e5]
0x6854: str       r4, [r5, #8] [084085e5]
0x6858: add       r0, sl, #0x14 [14008ae2]
0x685c: str       r4, [r5, #0xc] [0c4085e5]
0x6860: str       r4, [r5, #0x10] [104085e5]
0x6864: bl        #0x6864 [feffffeb] ; reloc=__memzero/type28
0x6868: ldr       r7, [r6, #4] [047096e5]
0x686c: ldr       r8, [r6, #0x1c] [1c8096e5]
0x6870: mov       r0, #3 [0300a0e3]
0x6874: sub       r7, r7, #8 [087047e2]
0x6878: ldr       r1, [pc, #0x218] [18129fe5]
0x687c: mov       r2, r8 [0820a0e1]
0x6880: mov       r3, r7 [0730a0e1]
0x6884: str       r4, [sp] [00408de5]
0x6888: str       r4, [sp, #4] [04408de5]
0x688c: bl        #0x688c [feffffeb] ; reloc=backup_logrec/type28
0x6890: ldr       r5, [r5] [005095e5]
0x6894: cmp       r5, #1 [010055e3]
0x6898: beq       #0x68b8 [0600000a]
0x689c: str       r4, [sp] [00408de5]
0x68a0: mov       r0, #0x81 [8100a0e3]
0x68a4: str       r4, [sp, #4] [04408de5]
0x68a8: mov       r2, r4 [0420a0e1]
0x68ac: ldr       r1, [pc, #0x1e8] [e8119fe5]
0x68b0: mov       r3, r4 [0430a0e1]
0x68b4: b         #0x6970 [2d0000ea]
0x68b8: cmp       r7, #0 [000057e3]
0x68bc: bgt       #0x68dc [060000ca]
0x68c0: str       r7, [sp] [00708de5]
0x68c4: mov       r0, #0x81 [8100a0e3]
0x68c8: str       r4, [sp, #4] [04408de5]
0x68cc: mov       r2, r5 [0520a0e1]
0x68d0: ldr       r1, [pc, #0x1c4] [c4119fe5]
0x68d4: mov       r3, r8 [0830a0e1]
0x68d8: b         #0x6970 [240000ea]
0x68dc: cmp       r7, #0x130 [130e57e3]
0x68e0: bgt       #0x6930 [120000ca]
0x68e4: mov       r3, r7 [0730a0e1]
0x68e8: lsr       r0, r8, #0x10 [2808a0e1]
0x68ec: mov       r1, r8 [0810a0e1]
0x68f0: add       r2, r6, #0x20 [202086e2]
0x68f4: bl        #0x68f4 [feffffeb] ; reloc=Backup_write_vsize/type28
0x68f8: subs      r3, r0, #0 [003050e2]
0x68fc: bge       #0x6918 [050000aa]
0x6900: str       r8, [sp] [00808de5]
0x6904: mov       r0, #0x81 [8100a0e3]
0x6908: str       r4, [sp, #4] [04408de5]
0x690c: mov       r2, #2 [0220a0e3]
0x6910: ldr       r1, [pc, #0x184] [84119fe5]
0x6914: b         #0x6970 [150000ea]
0x6918: mov       r0, r6 [0600a0e1]
0x691c: mov       r1, r5 [0510a0e1]
0x6920: mov       r2, r4 [0420a0e1]
0x6924: mov       r3, r4 [0430a0e1]
0x6928: bl        #0x6928 [feffffeb] ; reloc=backup_senser_set_process_end/type28
0x692c: b         #0x698c [160000ea]
0x6930: mov       r1, r6 [0610a0e1]
0x6934: mov       r2, #0x140 [052da0e3]
0x6938: add       r0, sl, #0x14 [14008ae2]
0x693c: bl        #0x693c [feffffeb] ; reloc=memcpy/type28
0x6940: mov       r0, sl [0a00a0e1]
0x6944: mov       r3, #4 [0430a0e3]
0x6948: mov       r1, r7 [0710a0e1]
0x694c: str       r3, [r0], #4 [043080e4]
0x6950: bl        #0x6950 [feffffeb] ; reloc=backup_senser_malloc/type28
0x6954: subs      r3, r0, #0 [003050e2]
0x6958: bne       #0x6978 [0600001a]
0x695c: ldr       r1, [pc, #0x138] [38119fe5]
0x6960: add       r0, r0, #0x81 [810080e2]
0x6964: mov       r2, #3 [0320a0e3]
0x6968: str       r3, [sp] [00308de5]
0x696c: str       r3, [sp, #4] [04308de5]
0x6970: bl        #0x6970 [feffffeb] ; reloc=backup_logrec/type28
0x6974: b         #0x6a3c [300000ea]
0x6978: mov       r2, r3 [0320a0e1]
0x697c: mov       r0, r6 [0600a0e1]
0x6980: mov       r1, r5 [0510a0e1]
0x6984: mov       r3, r7 [0730a0e1]
0x6988: bl        #0x6988 [feffffeb] ; reloc=backup_senser_set_notify_address/type28
0x698c: mov       r0, r4 [0400a0e1]
0x6990: b         #0x6a8c [3d0000ea]
0x6994: ldr       r3, [r5] [003095e5]
0x6998: ldr       r7, [r0, #0x14] [147090e5]
0x699c: cmp       r3, #4 [040053e3]
0x69a0: ldr       r4, [r5, #0x30] [304095e5]
0x69a4: ldr       r0, [r0, #0x10] [100090e5]
0x69a8: beq       #0x69d4 [0900000a]
0x69ac: mov       r2, #0 [0020a0e3]
0x69b0: mov       r0, #0x81 [8100a0e3]
0x69b4: ldr       r1, [pc, #0xe4] [e4109fe5]
0x69b8: mov       r3, r2 [0230a0e1]
0x69bc: str       r2, [sp] [00208de5]
0x69c0: str       r2, [sp, #4] [04208de5]
0x69c4: bl        #0x69c4 [feffffeb] ; reloc=backup_logrec/type28
0x69c8: add       r0, r5, #4 [040085e2]
0x69cc: bl        #0x69cc [feffffeb] ; reloc=backup_senser_free/type28
0x69d0: b         #0x6a3c [190000ea]
0x69d4: bl        #0x69d4 [feffffeb] ; reloc=arch_phys_to_noncache/type28
0x69d8: mov       r3, r7 [0730a0e1]
0x69dc: mov       r1, r4 [0410a0e1]
0x69e0: mov       r2, r0 [0020a0e1]
0x69e4: lsr       r0, r4, #0x10 [2408a0e1]
0x69e8: bl        #0x69e8 [feffffeb] ; reloc=Backup_write_vsize/type28
0x69ec: mov       r7, r0 [0070a0e1]
0x69f0: add       r0, r5, #4 [040085e2]
0x69f4: bl        #0x69f4 [feffffeb] ; reloc=backup_senser_free/type28
0x69f8: cmp       r7, #0 [000057e3]
0x69fc: bge       #0x6a20 [070000aa]
0x6a00: mov       r3, #0 [0030a0e3]
0x6a04: str       r4, [sp] [00408de5]
0x6a08: str       r3, [sp, #4] [04308de5]
0x6a0c: mov       r0, #0x81 [8100a0e3]
0x6a10: ldr       r1, [pc, #0x88] [88109fe5]
0x6a14: mov       r2, #1 [0120a0e3]
0x6a18: mov       r3, r7 [0730a0e1]
0x6a1c: b         #0x6970 [d3ffffea]
0x6a20: mov       r2, #0 [0020a0e3]
0x6a24: mov       r0, r6 [0600a0e1]
0x6a28: mov       r1, #1 [0110a0e3]
0x6a2c: mov       r3, r2 [0230a0e1]
0x6a30: bl        #0x6a30 [feffffeb] ; reloc=backup_senser_set_process_end/type28
0x6a34: mov       r0, #0 [0000a0e3]
0x6a38: b         #0x6a8c [130000ea]
0x6a3c: ldr       r4, [pc, #0x50] [50409fe5]
0x6a40: mov       r3, #1 [0130a0e3]
0x6a44: str       r3, [r4] [003084e5]
0x6a48: ldr       r3, [r4, #0x10] [103094e5]
0x6a4c: cmp       r3, #0 [000053e3]
0x6a50: beq       #0x6a5c [0100000a]
0x6a54: add       r0, r4, #4 [040084e2]
0x6a58: bl        #0x6a58 [feffffeb] ; reloc=backup_senser_free/type28
0x6a5c: mov       r3, #0 [0030a0e3]
0x6a60: ldr       r0, [pc, #0x3c] [3c009fe5]
0x6a64: str       r3, [r4, #4] [043084e5]
0x6a68: mov       r1, #0x140 [051da0e3]
0x6a6c: str       r3, [r4, #8] [083084e5]
0x6a70: str       r3, [r4, #0xc] [0c3084e5]
0x6a74: str       r3, [r4, #0x10] [103084e5]
0x6a78: bl        #0x6a78 [feffffeb] ; reloc=__memzero/type28
0x6a7c: mov       r0, r6 [0600a0e1]
0x6a80: mov       r1, #0x81 [8110a0e3]
0x6a84: bl        #0x6a84 [feffffeb] ; reloc=backup_senser_set_error/type28
0x6a88: mvn       r0, #0 [0000e0e3]
0x6a8c: sub       sp, fp, #0x24 [24d04be2]
0x6a90: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x6a94: andeq     r0, r0, r0, asr #4 [40020000] ; reloc=(unnamed)/type2
0x6a98: andeq     r0, r0, sb, lsl #17 [89080000] ; reloc=(unnamed)/type2
0x6a9c: andeq     r0, r0, pc, lsl #17 [8f080000] ; reloc=(unnamed)/type2
0x6aa0: andeq     r0, r0, r2, lsr #17 [a2080000] ; reloc=(unnamed)/type2
0x6aa4: andeq     r0, r0, r4, asr r2 [54020000] ; reloc=(unnamed)/type2
~~~

#### senser_cmd_backup_offset_access at 0x7d8c (884 bytes, ARM)

Calls:
- 0x7dd4 -> 0x7dd4 (backup_senser_free/type28).
- 0x7df8 -> 0x7df8 (__memzero/type28).
- 0x7e28 -> 0x7e28 (backup_logrec/type28).
- 0x7e54 -> 0x7e54 (Backup_get_datasize/type28).
- 0x7eb0 -> 0x7eb0 (memcpy/type28).
- 0x7ebc -> 0x7ebc (backup_senser_malloc/type28).
- 0x7ee0 -> 0x7ee0 (arch_phys_to_noncache/type28).
- 0x7eec -> 0x7eec (Backup_read/type28).
- 0x7ef4 -> 0x7ef4 (arch_phys_to_cache/type28).
- 0x7f0c -> 0x7f0c (___dma_single_cpu_to_dev/type28).
- 0x7f60 -> 0x7f60 (backup_logrec/type28).
- 0x7f84 -> 0x7f84 (backup_senser_set_notify_address/type28).
- 0x7fc0 -> 0x7fc0 (backup_logrec/type28).
- 0x7fc8 -> 0x7fc8 (backup_senser_free/type28).
- 0x7fd4 -> 0x7fd4 (Backup_get_datasize/type28).
- 0x7fe0 -> 0x7fe0 (arch_phys_to_noncache/type28).
- 0x7ff4 -> 0x7ff4 (Backup_write_vsize/type28).
- 0x8000 -> 0x8000 (backup_senser_free/type28).
- 0x8028 -> 0x8028 (backup_logrec/type28).
- 0x8040 -> 0x8040 (backup_senser_set_process_end/type28).
- 0x804c -> 0x804c (backup_senser_free/type28).
- 0x8080 -> 0x8080 (backup_senser_set_finish_delete_data/type28).
- 0x80a4 -> 0x80a4 (backup_senser_free/type28).
- 0x80c4 -> 0x80c4 (__memzero/type28).
- 0x80d0 -> 0x80d0 (backup_senser_set_error/type28).

Literal references:
- 0x7da4 -> 0x80e8; word 00000790; (unnamed)/type2.
- 0x7dd8 -> 0x80e8; word 00000790; (unnamed)/type2.
- 0x7e1c -> 0x80ec; word 000009dd; (unnamed)/type2.
- 0x7e48 -> 0x80f0; word 000009eb; (unnamed)/type2.
- 0x7e94 -> 0x80f0; word 000009eb; (unnamed)/type2.
- 0x7ed8 -> 0x80f0; word 000009eb; (unnamed)/type2.
- 0x7f14 -> 0x80e8; word 00000790; (unnamed)/type2.
- 0x7f50 -> 0x80f0; word 000009eb; (unnamed)/type2.
- 0x7fb0 -> 0x80f4; word 00000a06; (unnamed)/type2.
- 0x800c -> 0x80f4; word 00000a06; (unnamed)/type2.
- 0x8060 -> 0x80f8; word 00000a20; (unnamed)/type2.
- 0x8088 -> 0x80e8; word 00000790; (unnamed)/type2.
- 0x80ac -> 0x80fc; word 00000a4c; (unnamed)/type2.

~~~asm
0x7d8c: mov       ip, sp [0dc0a0e1]
0x7d90: push      {r4, r5, r6, r7, r8, sb, sl, fp, ip, lr, pc} [f0df2de9]
0x7d94: sub       fp, ip, #4 [04b04ce2]
0x7d98: sub       sp, sp, #0xc [0cd04de2]
0x7d9c: ldrb      r3, [r0] [0030d0e5]
0x7da0: mov       r4, r0 [0040a0e1]
0x7da4: ldr       r5, [pc, #0x33c] [3c539fe5]
0x7da8: cmp       r3, #4 [040053e3]
0x7dac: beq       #0x7f8c [7600000a]
0x7db0: cmp       r3, #0x10 [100053e3]
0x7db4: beq       #0x8048 [a300000a]
0x7db8: cmp       r3, #1 [010053e3]
0x7dbc: bne       #0x8088 [b100001a]
0x7dc0: str       r3, [r5, #0x2a8] [a83285e5]
0x7dc4: ldr       r3, [r5, #0x2b8] [b83295e5]
0x7dc8: cmp       r3, #0 [000053e3]
0x7dcc: beq       #0x7dd8 [0100000a]
0x7dd0: add       r0, r5, #0x2ac [ab0f85e2]
0x7dd4: bl        #0x7dd4 [feffffeb] ; reloc=backup_senser_free/type28
0x7dd8: ldr       r6, [pc, #0x308] [08639fe5]
0x7ddc: mov       r7, #0 [0070a0e3]
0x7de0: mov       r1, #0x140 [051da0e3]
0x7de4: add       r0, r6, #0x2bc [af0f86e2]
0x7de8: str       r7, [r6, #0x2ac] [ac7286e5]
0x7dec: str       r7, [r6, #0x2b0] [b07286e5]
0x7df0: str       r7, [r6, #0x2b4] [b47286e5]
0x7df4: str       r7, [r6, #0x2b8] [b87286e5]
0x7df8: bl        #0x7df8 [feffffeb] ; reloc=__memzero/type28
0x7dfc: add       r3, r4, #0x1c [1c3084e2]
0x7e00: ldr       sl, [r4, #0x1c] [1ca094e5]
0x7e04: mov       r0, #4 [0400a0e3]
0x7e08: ldr       r8, [r3, #4] [048093e5]
0x7e0c: ldr       sb, [r3, #8] [089093e5]
0x7e10: ldr       r5, [r3, #0xc] [0c5093e5]
0x7e14: mov       r2, r8 [0820a0e1]
0x7e18: mov       r3, sl [0a30a0e1]
0x7e1c: ldr       r1, [pc, #0x2c8] [c8129fe5]
0x7e20: str       sb, [sp] [00908de5]
0x7e24: str       r5, [sp, #4] [04508de5]
0x7e28: bl        #0x7e28 [feffffeb] ; reloc=backup_logrec/type28
0x7e2c: ldr       r3, [r6, #0x2a8] [a83296e5]
0x7e30: cmp       r3, #1 [010053e3]
0x7e34: beq       #0x7e50 [0500000a]
0x7e38: str       r7, [sp] [00708de5]
0x7e3c: mov       r0, #0x81 [8100a0e3]
0x7e40: str       r7, [sp, #4] [04708de5]
0x7e44: mov       r2, r7 [0720a0e1]
0x7e48: ldr       r1, [pc, #0x2a0] [a0129fe5]
0x7e4c: b         #0x8070 [870000ea]
0x7e50: mov       r0, r8 [0800a0e1]
0x7e54: bl        #0x7e54 [feffffeb] ; reloc=Backup_get_datasize/type28
0x7e58: cmp       sl, #1 [01005ae3]
0x7e5c: movls     r3, #0 [0030a093]
0x7e60: movhi     r3, #1 [0130a083]
0x7e64: cmp       r5, #0 [000055e3]
0x7e68: orreq     r3, r3, #1 [01308303]
0x7e6c: mov       r7, r0 [0070a0e1]
0x7e70: cmp       r3, #0 [000053e3]
0x7e74: bne       #0x7e84 [0200001a]
0x7e78: add       r3, r5, sb [093085e0]
0x7e7c: cmp       r0, r3 [030050e1]
0x7e80: bge       #0x7ea4 [070000aa]
0x7e84: add       r5, r5, sb [095085e0]
0x7e88: str       sl, [sp] [00a08de5]
0x7e8c: str       r5, [sp, #4] [04508de5]
0x7e90: mov       r0, #0x81 [8100a0e3]
0x7e94: ldr       r1, [pc, #0x254] [54129fe5]
0x7e98: mov       r2, #1 [0120a0e3]
0x7e9c: mov       r3, r8 [0830a0e1]
0x7ea0: b         #0x8028 [600000ea]
0x7ea4: add       r0, r6, #0x2bc [af0f86e2]
0x7ea8: mov       r1, r4 [0410a0e1]
0x7eac: mov       r2, #0x140 [052da0e3]
0x7eb0: bl        #0x7eb0 [feffffeb] ; reloc=memcpy/type28
0x7eb4: add       r0, r6, #0x2ac [ab0f86e2]
0x7eb8: mov       r1, r7 [0710a0e1]
0x7ebc: bl        #0x7ebc [feffffeb] ; reloc=backup_senser_malloc/type28
0x7ec0: subs      r6, r0, #0 [006050e2]
0x7ec4: bne       #0x7ee0 [0500001a]
0x7ec8: str       r6, [sp] [00608de5]
0x7ecc: add       r0, r0, #0x81 [810080e2]
0x7ed0: str       r6, [sp, #4] [04608de5]
0x7ed4: mov       r2, #2 [0220a0e3]
0x7ed8: ldr       r1, [pc, #0x210] [10129fe5]
0x7edc: b         #0x8024 [500000ea]
0x7ee0: bl        #0x7ee0 [feffffeb] ; reloc=arch_phys_to_noncache/type28
0x7ee4: mov       r1, r0 [0010a0e1]
0x7ee8: mov       r0, r8 [0800a0e1]
0x7eec: bl        #0x7eec [feffffeb] ; reloc=Backup_read/type28
0x7ef0: mov       r0, r6 [0600a0e1]
0x7ef4: bl        #0x7ef4 [feffffeb] ; reloc=arch_phys_to_cache/type28
0x7ef8: cmp       r7, #0 [000057e3]
0x7efc: cmpne     r0, #0 [00005013]
0x7f00: beq       #0x7f10 [0200000a]
0x7f04: mov       r1, r7 [0710a0e1]
0x7f08: mov       r2, #2 [0220a0e3]
0x7f0c: bl        #0x7f0c [feffffeb] ; reloc=___dma_single_cpu_to_dev/type28
0x7f10: cmp       sl, #1 [01005ae3]
0x7f14: ldr       r7, [pc, #0x1cc] [cc719fe5]
0x7f18: beq       #0x7f38 [0600000a]
0x7f1c: mov       r3, #0x10 [1030a0e3]
0x7f20: mov       r0, r4 [0400a0e1]
0x7f24: str       r3, [r7, #0x2a8] [a83287e5]
0x7f28: mov       r1, #1 [0110a0e3]
0x7f2c: add       r2, r6, sb [092086e0]
0x7f30: mov       r3, r5 [0530a0e1]
0x7f34: b         #0x8040 [410000ea]
0x7f38: ldr       r3, [r4, #4] [043094e5]
0x7f3c: sub       r2, r3, #0x14 [142043e2]
0x7f40: cmp       r5, r2 [020055e1]
0x7f44: bls       #0x7f6c [0800009a]
0x7f48: str       r3, [sp, #4] [04308de5]
0x7f4c: mov       r0, #0x81 [8100a0e3]
0x7f50: ldr       r1, [pc, #0x198] [98119fe5]
0x7f54: mov       r2, #3 [0320a0e3]
0x7f58: mov       r3, r8 [0830a0e1]
0x7f5c: str       r5, [sp] [00508de5]
0x7f60: bl        #0x7f60 [feffffeb] ; reloc=backup_logrec/type28
0x7f64: add       r0, r7, #0x2ac [ab0f87e2]
0x7f68: b         #0x7fc8 [160000ea]
0x7f6c: mov       r3, #4 [0430a0e3]
0x7f70: mov       r0, r4 [0400a0e1]
0x7f74: str       r3, [r7, #0x2a8] [a83287e5]
0x7f78: mov       r1, sl [0a10a0e1]
0x7f7c: add       r2, r6, sb [092086e0]
0x7f80: mov       r3, r5 [0530a0e1]
0x7f84: bl        #0x7f84 [feffffeb] ; reloc=backup_senser_set_notify_address/type28
0x7f88: b         #0x80dc [530000ea]
0x7f8c: add       r3, r0, #0x1c [1c3080e2]
0x7f90: ldr       sl, [r0, #0x10] [10a090e5]
0x7f94: ldr       r8, [r3, #8] [088093e5]
0x7f98: ldr       r6, [r3, #4] [046093e5]
0x7f9c: ldr       r3, [r5, #0x2a8] [a83295e5]
0x7fa0: cmp       r3, #4 [040053e3]
0x7fa4: beq       #0x7fd0 [0900000a]
0x7fa8: mov       r2, #0 [0020a0e3]
0x7fac: mov       r0, #0x81 [8100a0e3]
0x7fb0: ldr       r1, [pc, #0x13c] [3c119fe5]
0x7fb4: mov       r3, r2 [0230a0e1]
0x7fb8: str       r2, [sp] [00208de5]
0x7fbc: str       r2, [sp, #4] [04208de5]
0x7fc0: bl        #0x7fc0 [feffffeb] ; reloc=backup_logrec/type28
0x7fc4: add       r0, r5, #0x2ac [ab0f85e2]
0x7fc8: bl        #0x7fc8 [feffffeb] ; reloc=backup_senser_free/type28
0x7fcc: b         #0x8088 [2d0000ea]
0x7fd0: mov       r0, r6 [0600a0e1]
0x7fd4: bl        #0x7fd4 [feffffeb] ; reloc=Backup_get_datasize/type28
0x7fd8: mov       r7, r0 [0070a0e1]
0x7fdc: rsb       r0, r8, sl [0a0068e0]
0x7fe0: bl        #0x7fe0 [feffffeb] ; reloc=arch_phys_to_noncache/type28
0x7fe4: mov       r3, r7 [0730a0e1]
0x7fe8: mov       r1, r6 [0610a0e1]
0x7fec: mov       r2, r0 [0020a0e1]
0x7ff0: lsr       r0, r6, #0x10 [2608a0e1]
0x7ff4: bl        #0x7ff4 [feffffeb] ; reloc=Backup_write_vsize/type28
0x7ff8: mov       r7, r0 [0070a0e1]
0x7ffc: add       r0, r5, #0x2ac [ab0f85e2]
0x8000: bl        #0x8000 [feffffeb] ; reloc=backup_senser_free/type28
0x8004: cmp       r7, #0 [000057e3]
0x8008: bge       #0x8030 [080000aa]
0x800c: ldr       r1, [pc, #0xe0] [e0109fe5]
0x8010: mov       r0, #0x81 [8100a0e3]
0x8014: mov       r2, #1 [0120a0e3]
0x8018: mov       r3, #0 [0030a0e3]
0x801c: str       r7, [sp] [00708de5]
0x8020: str       r3, [sp, #4] [04308de5]
0x8024: mov       r3, r6 [0630a0e1]
0x8028: bl        #0x8028 [feffffeb] ; reloc=backup_logrec/type28
0x802c: b         #0x8088 [150000ea]
0x8030: mov       r2, #0 [0020a0e3]
0x8034: mov       r0, r4 [0400a0e1]
0x8038: mov       r1, #1 [0110a0e3]
0x803c: mov       r3, r2 [0230a0e1]
0x8040: bl        #0x8040 [feffffeb] ; reloc=backup_senser_set_process_end/type28
0x8044: b         #0x80dc [240000ea]
0x8048: add       r0, r5, #0x2ac [ab0f85e2]
0x804c: bl        #0x804c [feffffeb] ; reloc=backup_senser_free/type28
0x8050: ldr       r3, [r5, #0x2a8] [a83295e5]
0x8054: mov       r2, #0 [0020a0e3]
0x8058: cmp       r3, #0x10 [100053e3]
0x805c: beq       #0x8078 [0500000a]
0x8060: ldr       r1, [pc, #0x90] [90109fe5]
0x8064: mov       r0, #0x81 [8100a0e3]
0x8068: str       r2, [sp] [00208de5]
0x806c: str       r2, [sp, #4] [04208de5]
0x8070: mov       r3, r2 [0230a0e1]
0x8074: b         #0x8028 [ebffffea]
0x8078: mov       r0, r4 [0400a0e1]
0x807c: mov       r1, #1 [0110a0e3]
0x8080: bl        #0x8080 [feffffeb] ; reloc=backup_senser_set_finish_delete_data/type28
0x8084: b         #0x80dc [140000ea]
0x8088: ldr       r5, [pc, #0x58] [58509fe5]
0x808c: mov       r3, #1 [0130a0e3]
0x8090: str       r3, [r5, #0x2a8] [a83285e5]
0x8094: ldr       r3, [r5, #0x2b8] [b83295e5]
0x8098: cmp       r3, #0 [000053e3]
0x809c: beq       #0x80a8 [0100000a]
0x80a0: add       r0, r5, #0x2ac [ab0f85e2]
0x80a4: bl        #0x80a4 [feffffeb] ; reloc=backup_senser_free/type28
0x80a8: mov       r3, #0 [0030a0e3]
0x80ac: ldr       r0, [pc, #0x48] [48009fe5]
0x80b0: str       r3, [r5, #0x2ac] [ac3285e5]
0x80b4: mov       r1, #0x140 [051da0e3]
0x80b8: str       r3, [r5, #0x2b0] [b03285e5]
0x80bc: str       r3, [r5, #0x2b4] [b43285e5]
0x80c0: str       r3, [r5, #0x2b8] [b83285e5]
0x80c4: bl        #0x80c4 [feffffeb] ; reloc=__memzero/type28
0x80c8: mov       r0, r4 [0400a0e1]
0x80cc: mov       r1, #0x81 [8110a0e3]
0x80d0: bl        #0x80d0 [feffffeb] ; reloc=backup_senser_set_error/type28
0x80d4: mvn       r0, #0 [0000e0e3]
0x80d8: b         #0x80e0 [000000ea]
0x80dc: mov       r0, #0 [0000a0e3]
0x80e0: sub       sp, fp, #0x28 [28d04be2]
0x80e4: ldm       sp, {r4, r5, r6, r7, r8, sb, sl, fp, sp, pc} [f0af9de8]
0x80e8: muleq     r0, r0, r7 [90070000] ; reloc=(unnamed)/type2
0x80ec: ldrdeq    r0, r1, [r0], -sp [dd090000] ; reloc=(unnamed)/type2
0x80f0: andeq     r0, r0, fp, ror #19 [eb090000] ; reloc=(unnamed)/type2
0x80f4: andeq     r0, r0, r6, lsl #20 [060a0000] ; reloc=(unnamed)/type2
0x80f8: andeq     r0, r0, r0, lsr #20 [200a0000] ; reloc=(unnamed)/type2
0x80fc: andeq     r0, r0, ip, asr #20 [4c0a0000] ; reloc=(unnamed)/type2
~~~

#### backup_logrec at 0x8994 (656 bytes, ARM)

Calls:
- 0x89c8 -> 0x89c8 (strlen/type28).
- 0x8a00 -> 0x8a00 (__udif_kmalloc/type28).
- 0x8a10 -> 0x8a10 (__kmalloc/type28).
- 0x8a2c -> 0x8a2c (__memzero/type28).
- 0x8a44 -> 0x8a44 (strlen/type28).
- 0x8a54 -> 0x8a54 (memcpy/type28).
- 0x8a5c -> 0x8a5c (strlen/type28).
- 0x8a74 -> 0x8a74 (memcpy/type28).
- 0x8a7c -> 0x8a7c (strlen/type28).
- 0x8ab8 -> 0x8ab8 (osal_valloc_msg_wait/type28).
- 0x8b00 -> 0x8b00 (memset/type28).
- 0x8b10 -> 0x8b10 (osal_snd_sync_direct/type28).
- 0x8b28 -> 0x8b28 (memcpy/type28).
- 0x8b3c -> 0x8b3c (osal_snd_msg/type28).
- 0x8b58 -> 0x8b58 (osal_valloc_msg_wait/type28).
- 0x8ba4 -> 0x8ba4 (memset/type28).
- 0x8bb4 -> 0x8bb4 (osal_snd_sync_direct/type28).
- 0x8bd4 -> 0x8bd4 (osal_snd_sync_msg/type28).
- 0x8be0 -> 0x8be0 (osal_free_msg/type28).
- 0x8bf8 -> 0x8bf8 (__udif_kfree/type28).
- 0x8c04 -> 0x8c04 (kfree/type28).

Literal references:
- 0x89cc -> 0x8c10; word 00000000; udif_km_debug/type2.
- 0x89fc -> 0x8c14; word 00000a93; (unnamed)/type2.
- 0x8aac -> 0x8c18; word 008f013a; no relocation.
- 0x8b04 -> 0x8c1c; word 00910042; no relocation.
- 0x8b2c -> 0x8c18; word 008f013a; no relocation.
- 0x8b4c -> 0x8c20; word 008f0313; no relocation.
- 0x8ba8 -> 0x8c1c; word 00910042; no relocation.
- 0x8bc0 -> 0x8c18; word 008f013a; no relocation.
- 0x8bc8 -> 0x8c20; word 008f0313; no relocation.
- 0x8bd8 -> 0x8c20; word 008f0313; no relocation.
- 0x8be4 -> 0x8c10; word 00000000; udif_km_debug/type2.

~~~asm
0x8994: mov       ip, sp [0dc0a0e1]
0x8998: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x899c: sub       fp, ip, #4 [04b04ce2]
0x89a0: sub       sp, sp, #0x38 [38d04de2]
0x89a4: str       r3, [fp, #-0x34] [34300be5]
0x89a8: mov       r7, r0 [0070a0e1]
0x89ac: ldr       r3, [fp, #4] [04309be5]
0x89b0: mov       r0, r1 [0100a0e1]
0x89b4: mov       r6, r1 [0160a0e1]
0x89b8: str       r2, [fp, #-0x38] [38200be5]
0x89bc: str       r3, [fp, #-0x30] [30300be5]
0x89c0: ldr       r3, [fp, #8] [08309be5]
0x89c4: str       r3, [fp, #-0x2c] [2c300be5]
0x89c8: bl        #0x89c8 [feffffeb] ; reloc=strlen/type28
0x89cc: ldr       r3, [pc, #0x23c] [3c329fe5]
0x89d0: ldr       r3, [r3] [003093e5]
0x89d4: add       r4, r0, #0x14 [144080e2]
0x89d8: cmp       r4, #0x4000 [010954e3]
0x89dc: rsbhi     r4, r4, #0x4000 [01496482]
0x89e0: movls     r8, #0x10 [1080a093]
0x89e4: addhi     r8, r4, #0x10 [10808482]
0x89e8: movhi     r4, #0x4000 [0149a083]
0x89ec: cmp       r3, #0 [000053e3]
0x89f0: beq       #0x8a08 [0400000a]
0x89f4: mov       r1, r4 [0410a0e1]
0x89f8: mov       r2, #0xd0 [d020a0e3]
0x89fc: ldr       r0, [pc, #0x210] [10029fe5]
0x8a00: bl        #0x8a00 [feffffeb] ; reloc=__udif_kmalloc/type28
0x8a04: b         #0x8a14 [020000ea]
0x8a08: mov       r0, r4 [0400a0e1]
0x8a0c: mov       r1, #0xd0 [d010a0e3]
0x8a10: bl        #0x8a10 [feffffeb] ; reloc=__kmalloc/type28
0x8a14: cmp       r0, #0 [000050e3]
0x8a18: mov       r5, r0 [0050a0e1]
0x8a1c: beq       #0x8c08 [7900000a]
0x8a20: cmp       r4, #0 [000054e3]
0x8a24: beq       #0x8a30 [0100000a]
0x8a28: mov       r1, r4 [0410a0e1]
0x8a2c: bl        #0x8a2c [feffffeb] ; reloc=__memzero/type28
0x8a30: mov       sl, r5 [05a0a0e1]
0x8a34: and       r3, r7, #0x7f [7f3007e2]
0x8a38: orr       r3, r3, #0x10 [103083e3]
0x8a3c: mov       r0, r6 [0600a0e1]
0x8a40: strb      r3, [sl], #1 [0130cae4]
0x8a44: bl        #0x8a44 [feffffeb] ; reloc=strlen/type28
0x8a48: mov       r1, r6 [0610a0e1]
0x8a4c: mov       r2, r0 [0020a0e1]
0x8a50: mov       r0, sl [0a00a0e1]
0x8a54: bl        #0x8a54 [feffffeb] ; reloc=memcpy/type28
0x8a58: mov       r0, r6 [0600a0e1]
0x8a5c: bl        #0x8a5c [feffffeb] ; reloc=strlen/type28
0x8a60: mov       r2, r8 [0820a0e1]
0x8a64: sub       r1, fp, #0x38 [38104be2]
0x8a68: add       r8, r8, #2 [028088e2]
0x8a6c: add       r0, r0, #2 [020080e2]
0x8a70: add       r0, r5, r0 [000085e0]
0x8a74: bl        #0x8a74 [feffffeb] ; reloc=memcpy/type28
0x8a78: mov       r0, r6 [0600a0e1]
0x8a7c: bl        #0x8a7c [feffffeb] ; reloc=strlen/type28
0x8a80: tst       r7, #0x80 [800017e3]
0x8a84: mov       r2, #0xd [0d20a0e3]
0x8a88: add       r8, r8, r0 [008088e0]
0x8a8c: add       r3, r5, r8 [083085e0]
0x8a90: strb      r2, [r5, r8] [0820c5e7]
0x8a94: mov       r2, #0xa [0a20a0e3]
0x8a98: strb      r2, [r3, #1] [0120c3e5]
0x8a9c: beq       #0x8be4 [5000000a]
0x8aa0: cmp       r4, #0 [000054e3]
0x8aa4: beq       #0x8be4 [4e00000a]
0x8aa8: sub       r1, fp, #0x28 [28104be2]
0x8aac: ldr       r0, [pc, #0x164] [64019fe5]
0x8ab0: add       r2, r4, #0x20 [202084e2]
0x8ab4: mov       r3, #0 [0030a0e3]
0x8ab8: bl        #0x8ab8 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x8abc: subs      r1, r0, #0 [001050e2]
0x8ac0: bne       #0x8b48 [2000001a]
0x8ac4: ldr       r6, [fp, #-0x28] [28601be5]
0x8ac8: mov       r3, #2 [0230a0e3]
0x8acc: cmn       r6, #0x10 [100076e3]
0x8ad0: strh      r3, [r6] [b030c6e1]
0x8ad4: mov       r3, #0x3e [3e30a0e3]
0x8ad8: strh      r3, [r6, #2] [b230c6e1]
0x8adc: mov       r3, #1 [0130a0e3]
0x8ae0: stmib     r6, {r3, r4} [180086e9]
0x8ae4: beq       #0x8b1c [0c00000a]
0x8ae8: mov       r7, #0x20 [2070a0e3]
0x8aec: mov       r3, #0 [0030a0e3]
0x8af0: mov       r2, #0 [0020a0e3]
0x8af4: sub       r0, fp, #0x5c [5c004be2]
0x8af8: strd      r2, r3, [r6, #0x10] [f021c6e1]
0x8afc: mov       r2, r7 [0720a0e1]
0x8b00: bl        #0x8b00 [feffffeb] ; reloc=memset/type28
0x8b04: ldr       r0, [pc, #0x110] [10019fe5]
0x8b08: sub       r1, fp, #0x5c [5c104be2]
0x8b0c: str       r7, [fp, #-0x5c] [5c700be5]
0x8b10: bl        #0x8b10 [feffffeb] ; reloc=osal_snd_sync_direct/type28
0x8b14: ldrd      r2, r3, [fp, #-0x44] [d4244be1]
0x8b18: strd      r2, r3, [r6, #0x10] [f021c6e1]
0x8b1c: mov       r1, r5 [0510a0e1]
0x8b20: mov       r2, r4 [0420a0e1]
0x8b24: add       r0, r6, #0x18 [180086e2]
0x8b28: bl        #0x8b28 [feffffeb] ; reloc=memcpy/type28
0x8b2c: ldr       r0, [pc, #0xe4] [e4009fe5]
0x8b30: ldr       r3, [fp, #-0x28] [28301be5]
0x8b34: str       r0, [r3, #-4] [040003e5]
0x8b38: ldr       r1, [fp, #-0x28] [28101be5]
0x8b3c: bl        #0x8b3c [feffffeb] ; reloc=osal_snd_msg/type28
0x8b40: cmp       r0, #0 [000050e3]
0x8b44: beq       #0x8be4 [2600000a]
0x8b48: sub       r1, fp, #0x28 [28104be2]
0x8b4c: ldr       r0, [pc, #0xcc] [cc009fe5]
0x8b50: mov       r2, #0x20 [2020a0e3]
0x8b54: mov       r3, #0 [0030a0e3]
0x8b58: bl        #0x8b58 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x8b5c: subs      r1, r0, #0 [001050e2]
0x8b60: bne       #0x8be4 [1f00001a]
0x8b64: ldr       r4, [fp, #-0x28] [28401be5]
0x8b68: mov       r3, #0xf [0f30a0e3]
0x8b6c: cmn       r4, #0x10 [100074e3]
0x8b70: strh      r3, [r4] [b030c4e1]
0x8b74: mov       r3, #0x3e [3e30a0e3]
0x8b78: str       r1, [r4, #8] [081084e5]
0x8b7c: strh      r3, [r4, #2] [b230c4e1]
0x8b80: mov       r3, #1 [0130a0e3]
0x8b84: str       r3, [r4, #4] [043084e5]
0x8b88: beq       #0x8bc0 [0c00000a]
0x8b8c: mov       r6, #0x20 [2060a0e3]
0x8b90: mov       r3, #0 [0030a0e3]
0x8b94: mov       r2, #0 [0020a0e3]
0x8b98: sub       r0, fp, #0x5c [5c004be2]
0x8b9c: strd      r2, r3, [r4, #0x10] [f021c4e1]
0x8ba0: mov       r2, r6 [0620a0e1]
0x8ba4: bl        #0x8ba4 [feffffeb] ; reloc=memset/type28
0x8ba8: ldr       r0, [pc, #0x6c] [6c009fe5]
0x8bac: sub       r1, fp, #0x5c [5c104be2]
0x8bb0: str       r6, [fp, #-0x5c] [5c600be5]
0x8bb4: bl        #0x8bb4 [feffffeb] ; reloc=osal_snd_sync_direct/type28
0x8bb8: ldrd      r2, r3, [fp, #-0x44] [d4244be1]
0x8bbc: strd      r2, r3, [r4, #0x10] [f021c4e1]
0x8bc0: ldr       r2, [pc, #0x50] [50209fe5]
0x8bc4: ldr       r3, [fp, #-0x28] [28301be5]
0x8bc8: ldr       r0, [pc, #0x50] [50009fe5]
0x8bcc: str       r2, [r3, #-4] [042003e5]
0x8bd0: ldr       r1, [fp, #-0x28] [28101be5]
0x8bd4: bl        #0x8bd4 [feffffeb] ; reloc=osal_snd_sync_msg/type28
0x8bd8: ldr       r0, [pc, #0x40] [40009fe5]
0x8bdc: ldr       r1, [fp, #-0x28] [28101be5]
0x8be0: bl        #0x8be0 [feffffeb] ; reloc=osal_free_msg/type28
0x8be4: ldr       r3, [pc, #0x24] [24309fe5]
0x8be8: ldr       r3, [r3] [003093e5]
0x8bec: cmp       r3, #0 [000053e3]
0x8bf0: beq       #0x8c00 [0200000a]
0x8bf4: mov       r0, r5 [0500a0e1]
0x8bf8: bl        #0x8bf8 [feffffeb] ; reloc=__udif_kfree/type28
0x8bfc: b         #0x8c08 [010000ea]
0x8c00: mov       r0, r5 [0500a0e1]
0x8c04: bl        #0x8c04 [feffffeb] ; reloc=kfree/type28
0x8c08: sub       sp, fp, #0x24 [24d04be2]
0x8c0c: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x8c10: andeq     r0, r0, r0 [00000000] ; reloc=udif_km_debug/type2
0x8c14: muleq     r0, r3, sl [930a0000] ; reloc=(unnamed)/type2
0x8c18: addeq     r0, pc, sl, lsr r1 [3a018f00]
0x8c1c: addseq    r0, r1, r2, asr #32 [42009100]
0x8c20: addeq     r0, pc, r3, lsl r3 [13038f00]
~~~

#### Related symbols

- backup_open at 0x0, size 20, type STT_FUNC, table .symtab.
- Backup_nread_setting_attr at 0x11ac, size 484, type STT_FUNC, table .symtab.
- Backup_read_multi at 0x1390, size 260, type STT_FUNC, table .symtab.
- backup_close at 0x14, size 20, type STT_FUNC, table .symtab.
- Backup_nread_multi at 0x1494, size 300, type STT_FUNC, table .symtab.
- Backup_write at 0x15c0, size 24, type STT_FUNC, table .symtab.
- Backup_write_vsize at 0x15d8, size 20, type STT_FUNC, table .symtab.
- Backup_write_setting_attr at 0x15ec, size 664, type STT_FUNC, table .symtab.
- Backup_write_multi at 0x1884, size 252, type STT_FUNC, table .symtab.
- Backup_sync_subsystem at 0x1980, size 412, type STT_FUNC, table .symtab.
- Backup_sync_all at 0x1b1c, size 88, type STT_FUNC, table .symtab.
- Backup_reset at 0x1b74, size 184, type STT_FUNC, table .symtab.
- Backup_reset_subsystem at 0x1c2c, size 80, type STT_FUNC, table .symtab.
- Backup_reset_all at 0x1c7c, size 180, type STT_FUNC, table .symtab.
- Backup_check at 0x1d30, size 20, type STT_FUNC, table .symtab.
- Backup_protect at 0x1d44, size 136, type STT_FUNC, table .symtab.
- Backup_preserve at 0x1dcc, size 304, type STT_FUNC, table .symtab.
- Backup_restore at 0x1efc, size 208, type STT_FUNC, table .symtab.
- Backup_rewrite at 0x1fcc, size 252, type STT_FUNC, table .symtab.
- backup_async_helper at 0x20c8, size 376, type STT_FUNC, table .symtab.
- backup_sync_msg at 0x2240, size 420, type STT_FUNC, table .symtab.
- backup_async_msg at 0x23e4, size 656, type STT_FUNC, table .symtab.
- Backup_read_async at 0x2674, size 68, type STT_FUNC, table .symtab.
- Backup_read_setting_attr_async at 0x26b8, size 76, type STT_FUNC, table .symtab.
- Backup_read_multi_async at 0x2704, size 68, type STT_FUNC, table .symtab.
- Backup_write_async at 0x2748, size 76, type STT_FUNC, table .symtab.
- Backup_write_vsize_async at 0x2794, size 84, type STT_FUNC, table .symtab.
- Backup_write_setting_attr_async at 0x27e8, size 84, type STT_FUNC, table .symtab.
- backup_ioctl at 0x28, size 20, type STT_FUNC, table .symtab.
- Backup_write_multi_async at 0x283c, size 76, type STT_FUNC, table .symtab.
- Backup_nread_async at 0x2888, size 76, type STT_FUNC, table .symtab.
- Backup_nread_setting_attr_async at 0x28d4, size 84, type STT_FUNC, table .symtab.
- Backup_nread_multi_async at 0x2928, size 76, type STT_FUNC, table .symtab.
- backup_sharedcb_helper at 0x2974, size 468, type STT_FUNC, table .symtab.
- backup_sharedcb_send_msg at 0x2b48, size 232, type STT_FUNC, table .symtab.
- Backup_reg_cb at 0x2c30, size 280, type STT_FUNC, table .symtab.
- Backup_unreg_cb at 0x2d48, size 180, type STT_FUNC, table .symtab.
- ListBackupData at 0x38f0, size 152, type STT_FUNC, table .symtab.
- Data_GetBackupDataInfo at 0x3a30, size 28, type STT_FUNC, table .symtab.
- backup_read at 0x3c, size 20, type STT_FUNC, table .symtab.
- backupfile_create_preserve_fileneme at 0x3fb8, size 132, type STT_FUNC, table .symtab.
- backup_check_file_existence at 0x403c, size 116, type STT_FUNC, table .symtab.
- backupfile_select_path at 0x41b0, size 92, type STT_FUNC, table .symtab.
- backupfile_get_filename at 0x420c, size 84, type STT_FUNC, table .symtab.
- backupfile_load_file at 0x4260, size 460, type STT_FUNC, table .symtab.
- backupfile_release_load_mem at 0x442c, size 20, type STT_FUNC, table .symtab.
- backupfile_get_file_datasize at 0x4440, size 120, type STT_FUNC, table .symtab.
- backupfile_init at 0x44b8, size 224, type STT_FUNC, table .symtab.
- backupfile_load at 0x4614, size 248, type STT_FUNC, table .symtab.
- backupfile_writeCmp_check at 0x470c, size 84, type STT_FUNC, table .symtab.
- backupfile_save at 0x4760, size 368, type STT_FUNC, table .symtab.
- backupfile_save_file at 0x48d0, size 808, type STT_FUNC, table .symtab.
- backupfile_save_ID1 at 0x4bf8, size 544, type STT_FUNC, table .symtab.
- backup_osal_init at 0x4f74, size 168, type STT_FUNC, table .symtab.
- backup_write at 0x50, size 20, type STT_FUNC, table .symtab.
- backup_osal_exit at 0x501c, size 148, type STT_FUNC, table .symtab.
- backup_osal_call_func at 0x50b0, size 1912, type STT_FUNC, table .symtab.
- backup_senser_init at 0x5ba0, size 156, type STT_FUNC, table .symtab.
- backup_senser_exit at 0x5c3c, size 92, type STT_FUNC, table .symtab.
- backup_senser_atonx at 0x5c98, size 132, type STT_FUNC, table .symtab.
- backup_senser_dump_req_packet at 0x5d1c, size 428, type STT_FUNC, table .symtab.
- backup_senser_dump_res_packet at 0x5ec8, size 348, type STT_FUNC, table .symtab.
- backup_senser_set_error at 0x6024, size 48, type STT_FUNC, table .symtab.
- backup_senser_set_notify_address at 0x6054, size 52, type STT_FUNC, table .symtab.
- backup_senser_set_process_end at 0x6088, size 52, type STT_FUNC, table .symtab.
- backup_senser_set_finish_delete_data at 0x60bc, size 52, type STT_FUNC, table .symtab.
- backup_senser_malloc at 0x60f0, size 672, type STT_FUNC, table .symtab.
- backup_senser_free at 0x6390, size 544, type STT_FUNC, table .symtab.
- backup_lseek at 0x64, size 24, type STT_FUNC, table .symtab.
- backup_senser_cmd_read at 0x65b0, size 588, type STT_FUNC, table .symtab.
- backup_senser_cmd_write at 0x67fc, size 684, type STT_FUNC, table .symtab.
- backup_mmap at 0x7c, size 20, type STT_FUNC, table .symtab.
- senser_cmd_backup_offset_access at 0x7d8c, size 884, type STT_FUNC, table .symtab.
- backup_logrec at 0x8994, size 656, type STT_FUNC, table .symtab.
- backup_probe at 0x90, size 20, type STT_FUNC, table .symtab.
- backup_shutdown at 0xa4, size 40, type STT_FUNC, table .symtab.
- backup_resume at 0xcc, size 40, type STT_FUNC, table .symtab.
- Backup_get_datasize at 0xd20, size 72, type STT_FUNC, table .symtab.
- Backup_get_datasize_multi at 0xd68, size 264, type STT_FUNC, table .symtab.
- Backup_get_attribute at 0xe70, size 88, type STT_FUNC, table .symtab.
- Backup_read at 0xec8, size 88, type STT_FUNC, table .symtab.
- Backup_nread at 0xf20, size 92, type STT_FUNC, table .symtab.
- backup_suspend at 0xf4, size 304, type STT_FUNC, table .symtab.
- Backup_read_4Byte at 0xf7c, size 104, type STT_FUNC, table .symtab.
- Backup_read_setting_attr at 0xfe4, size 456, type STT_FUNC, table .symtab.

### osal_uipc.ko

- SHA-256: 9705e06f4a97bde56a93d27ae34a739d531f3020ed90cc8dcddcfb48ca9da3b9; size: 38236 bytes.
- Requested functions not found: none.

#### osal_reg_sync_msg_queue_cb at 0x3020 (216 bytes, ARM)

Calls:
- 0x3058 -> 0x3058 (alloc_fblock/type28).
- 0x306c -> 0x306c (__memzero/type28).
- 0x30a8 -> 0x30a8 (free_fblock/type28).
- 0x30d8 -> 0x30d8 (reg_sync_msg_queue_cb/type28).

Literal references:
- 0x3060 -> 0x30e8; word fffffc01; no relocation.
- 0x3070 -> 0x30ec; word 00000b40; (unnamed)/type2.
- 0x308c -> 0x30ec; word 00000b40; (unnamed)/type2.
- 0x30b0 -> 0x30f0; word fffffc00; no relocation.
- 0x30bc -> 0x30f4; word 00000000; __default_cb/type2.

~~~asm
0x3020: mov       ip, sp [0dc0a0e1]
0x3024: push      {r3, r4, r5, r6, r7, r8, fp, ip, lr, pc} [f8d92de9]
0x3028: sub       fp, ip, #4 [04b04ce2]
0x302c: cmp       r0, #0 [000050e3]
0x3030: mov       r4, r1 [0140a0e1]
0x3034: mov       r5, r2 [0250a0e1]
0x3038: mov       r8, r3 [0380a0e1]
0x303c: blt       #0x30b0 [1b0000ba]
0x3040: uxth      r7, r0 [7070ffe6]
0x3044: ands      r0, r0, #0x8000 [020910e2]
0x3048: bne       #0x30b0 [1800001a]
0x304c: cmp       r2, #0 [000052e3]
0x3050: beq       #0x30b0 [1600000a]
0x3054: mov       r1, r0 [0010a0e1]
0x3058: bl        #0x3058 [feffffeb] ; reloc=alloc_fblock/type28
0x305c: subs      r6, r0, #0 [006050e2]
0x3060: ldreq     r4, [pc, #0x80] [80409f05]
0x3064: beq       #0x30b4 [1200000a]
0x3068: mov       r1, #0x20 [2010a0e3]
0x306c: bl        #0x306c [feffffeb] ; reloc=__memzero/type28
0x3070: ldr       r3, [pc, #0x74] [74309fe5]
0x3074: ldrex     r1, [r3] [9f1f93e1]
0x3078: add       r1, r1, #1 [011081e2]
0x307c: strex     r2, r1, [r3] [912f83e1]
0x3080: cmp       r2, #0 [000052e3]
0x3084: bne       #0x3070 [f9ffff1a]
0x3088: b         #0x30bc [0b0000ea]
0x308c: ldr       r3, [pc, #0x58] [58309fe5]
0x3090: ldrex     r1, [r3] [9f1f93e1]
0x3094: sub       r1, r1, #1 [011041e2]
0x3098: strex     r2, r1, [r3] [912f83e1]
0x309c: cmp       r2, #0 [000052e3]
0x30a0: bne       #0x308c [f9ffff1a]
0x30a4: mov       r0, r6 [0600a0e1]
0x30a8: bl        #0x30a8 [feffffeb] ; reloc=free_fblock/type28
0x30ac: b         #0x30b4 [000000ea]
0x30b0: ldr       r4, [pc, #0x38] [38409fe5]
0x30b4: mov       r0, r4 [0400a0e1]
0x30b8: ldm       sp, {r3, r4, r5, r6, r7, r8, fp, sp, pc} [f8a99de8]
0x30bc: ldr       r3, [pc, #0x30] [30309fe5]
0x30c0: mov       r0, r7 [0700a0e1]
0x30c4: str       r5, [r6, #0x14] [145086e5]
0x30c8: mov       r1, r6 [0610a0e1]
0x30cc: str       r8, [r6, #0x18] [188086e5]
0x30d0: str       r3, [r6, #8] [083086e5]
0x30d4: str       r6, [r4] [006084e5]
0x30d8: bl        #0x30d8 [feffffeb] ; reloc=reg_sync_msg_queue_cb/type28
0x30dc: subs      r4, r0, #0 [004050e2]
0x30e0: beq       #0x30b4 [f3ffff0a]
0x30e4: b         #0x308c [e8ffffea]
~~~

#### osal_reg_msg_queue_cb at 0x3d58 (432 bytes, ARM)

Calls:
- 0x3d94 -> 0x2234 (no relocation).
- 0x3da4 -> 0x23cc (no relocation).
- 0x3db8 -> 0x3db8 (alloc_fblock/type28).
- 0x3dc8 -> 0x3dc8 (__memzero/type28).
- 0x3e00 -> 0x3e00 (print_task_info/type28).
- 0x3e10 -> 0x3e10 (printk/type28).
- 0x3e28 -> 0x3e28 (osal_valloc_msg_wait/type28).
- 0x3e60 -> 0x3e60 (snprintf/type28).
- 0x3e70 -> 0x3e70 (osal_snd_sync_msg/type28).
- 0x3e7c -> 0x3e7c (osal_free_msg/type28).
- 0x3e88 -> 0x2d60 (no relocation).
- 0x3e90 -> 0x3e90 (osal_unlock/type28).
- 0x3ec8 -> 0x3ec8 (osal_lock/type28).

Literal references:
- 0x3dcc -> 0x3ee0; word 00000b40; (unnamed)/type2.
- 0x3e04 -> 0x3ee4; word 000003c2; (unnamed)/type2.
- 0x3e0c -> 0x3ee8; word 00000411; (unnamed)/type2.
- 0x3e18 -> 0x3eec; word 008f013a; no relocation.
- 0x3e40 -> 0x3ef0; word 0000044b; (unnamed)/type2.
- 0x3e4c -> 0x3ef4; word 00000455; (unnamed)/type2.
- 0x3e54 -> 0x3ef8; word 00000458; (unnamed)/type2.
- 0x3e6c -> 0x3eec; word 008f013a; no relocation.
- 0x3e74 -> 0x3eec; word 008f013a; no relocation.
- 0x3e9c -> 0x3efc; word fffffc00; no relocation.
- 0x3ea4 -> 0x3f00; word fffffc01; no relocation.
- 0x3eb0 -> 0x3f04; word 00000000; __default_cb/type2.

~~~asm
0x3d58: mov       ip, sp [0dc0a0e1]
0x3d5c: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x3d60: sub       fp, ip, #4 [04b04ce2]
0x3d64: sub       sp, sp, #0x10 [10d04de2]
0x3d68: subs      r6, r0, #0 [006050e2]
0x3d6c: mov       r7, r1 [0170a0e1]
0x3d70: mov       r8, r2 [0280a0e1]
0x3d74: mov       sl, r3 [03a0a0e1]
0x3d78: blt       #0x3e9c [470000ba]
0x3d7c: tst       r6, #0x8000 [020916e3]
0x3d80: uxth      r5, r6 [7650ffe6]
0x3d84: bne       #0x3e9c [4400001a]
0x3d88: cmp       r2, #0 [000052e3]
0x3d8c: beq       #0x3e9c [4200000a]
0x3d90: mov       r0, r5 [0500a0e1]
0x3d94: bl        #0x2234 [26f9ffeb]
0x3d98: subs      r4, r0, #0 [004050e2]
0x3d9c: bne       #0x3db0 [0300001a]
0x3da0: mov       r0, r5 [0500a0e1]
0x3da4: bl        #0x23cc [88f9ffeb]
0x3da8: subs      r4, r0, #0 [004050e2]
0x3dac: beq       #0x3ea4 [3c00000a]
0x3db0: mov       r0, #0 [0000a0e3]
0x3db4: mov       r1, r0 [0010a0e1]
0x3db8: bl        #0x3db8 [feffffeb] ; reloc=alloc_fblock/type28
0x3dbc: subs      r5, r0, #0 [005050e2]
0x3dc0: beq       #0x3ea4 [3700000a]
0x3dc4: mov       r1, #0x20 [2010a0e3]
0x3dc8: bl        #0x3dc8 [feffffeb] ; reloc=__memzero/type28
0x3dcc: ldr       r3, [pc, #0x10c] [0c319fe5]
0x3dd0: ldrex     r1, [r3] [9f1f93e1]
0x3dd4: add       r1, r1, #1 [011081e2]
0x3dd8: strex     r2, r1, [r3] [912f83e1]
0x3ddc: cmp       r2, #0 [000052e3]
0x3de0: bne       #0x3dcc [f9ffff1a]
0x3de4: b         #0x3eb0 [310000ea]
0x3de8: ldr       r3, [r4, #8] [083094e5]
0x3dec: cmp       r3, #0 [000053e3]
0x3df0: beq       #0x3e80 [2200000a]
0x3df4: ldrb      r7, [r3, #0xd] [0d70d3e5]
0x3df8: ands      r7, r7, #2 [027017e2]
0x3dfc: bne       #0x3e80 [1f00001a]
0x3e00: bl        #0x3e00 [feffffeb] ; reloc=print_task_info/type28
0x3e04: ldr       r1, [pc, #0xd8] [d8109fe5]
0x3e08: mov       r2, r6 [0620a0e1]
0x3e0c: ldr       r0, [pc, #0xd4] [d4009fe5]
0x3e10: bl        #0x3e10 [feffffeb] ; reloc=printk/type28
0x3e14: sub       r1, fp, #0x24 [24104be2]
0x3e18: ldr       r0, [pc, #0xcc] [cc009fe5]
0x3e1c: mov       r2, #0x34 [3420a0e3]
0x3e20: str       r7, [r1, #-4]! [047021e5]
0x3e24: mov       r3, #1 [0130a0e3]
0x3e28: bl        #0x3e28 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x3e2c: subs      r8, r0, #0 [008050e2]
0x3e30: bne       #0x3e80 [1200001a]
0x3e34: ldr       r7, [fp, #-0x28] [28701be5]
0x3e38: mov       r3, #9 [0930a0e3]
0x3e3c: mov       r1, #0x32 [3210a0e3]
0x3e40: ldr       r2, [pc, #0xa8] [a8209fe5]
0x3e44: mov       r0, r7 [0700a0e1]
0x3e48: strh      r3, [r0], #2 [b230c0e0]
0x3e4c: ldr       r3, [pc, #0xa0] [a0309fe5]
0x3e50: str       r3, [sp] [00308de5]
0x3e54: ldr       r3, [pc, #0x9c] [9c309fe5]
0x3e58: str       r3, [sp, #4] [04308de5]
0x3e5c: ubfx      r3, r6, #0x10, #0xf [5638eee7]
0x3e60: bl        #0x3e60 [feffffeb] ; reloc=snprintf/type28
0x3e64: strb      r8, [r7, #0x33] [3380c7e5]
0x3e68: ldr       r1, [fp, #-0x28] [28101be5]
0x3e6c: ldr       r0, [pc, #0x78] [78009fe5]
0x3e70: bl        #0x3e70 [feffffeb] ; reloc=osal_snd_sync_msg/type28
0x3e74: ldr       r0, [pc, #0x70] [70009fe5]
0x3e78: ldr       r1, [fp, #-0x28] [28101be5]
0x3e7c: bl        #0x3e7c [feffffeb] ; reloc=osal_free_msg/type28
0x3e80: mov       r0, r4 [0400a0e1]
0x3e84: mov       r1, r5 [0510a0e1]
0x3e88: bl        #0x2d60 [b4fbffeb]
0x3e8c: mov       r0, r4 [0400a0e1]
0x3e90: bl        #0x3e90 [feffffeb] ; reloc=osal_unlock/type28
0x3e94: mov       r0, #0 [0000a0e3]
0x3e98: b         #0x3ea8 [020000ea]
0x3e9c: ldr       r0, [pc, #0x58] [58009fe5]
0x3ea0: b         #0x3ea8 [000000ea]
0x3ea4: ldr       r0, [pc, #0x54] [54009fe5]
0x3ea8: sub       sp, fp, #0x24 [24d04be2]
0x3eac: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x3eb0: ldr       r3, [pc, #0x4c] [4c309fe5]
0x3eb4: mov       r0, r4 [0400a0e1]
0x3eb8: str       r8, [r5, #0x14] [148085e5]
0x3ebc: str       sl, [r5, #0x18] [18a085e5]
0x3ec0: str       r3, [r5, #8] [083085e5]
0x3ec4: str       r5, [r7] [005087e5]
0x3ec8: bl        #0x3ec8 [feffffeb] ; reloc=osal_lock/type28
0x3ecc: ldrb      r3, [r4, #4] [0430d4e5]
0x3ed0: and       r3, r3, #9 [093003e2]
0x3ed4: cmp       r3, #8 [080053e3]
0x3ed8: bne       #0x3e80 [e8ffff1a]
0x3edc: b         #0x3de8 [c1ffffea]
0x3ee0: andeq     r0, r0, r0, asr #22 [400b0000] ; reloc=(unnamed)/type2
0x3ee4: andeq     r0, r0, r2, asr #7 [c2030000] ; reloc=(unnamed)/type2
0x3ee8: andeq     r0, r0, r1, lsl r4 [11040000] ; reloc=(unnamed)/type2
0x3eec: addeq     r0, pc, sl, lsr r1 [3a018f00]
0x3ef0: andeq     r0, r0, fp, asr #8 [4b040000] ; reloc=(unnamed)/type2
0x3ef4: andeq     r0, r0, r5, asr r4 [55040000] ; reloc=(unnamed)/type2
0x3ef8: andeq     r0, r0, r8, asr r4 [58040000] ; reloc=(unnamed)/type2
~~~

#### osal_unreg_msg_queue_cb at 0x30f8 (128 bytes, ARM)

Calls:
- 0x3120 -> 0x2234 (no relocation).
- 0x3130 -> 0x23cc (no relocation).
- 0x3144 -> 0x3144 (osal_lock/type28).
- 0x3150 -> 0x2a7c (no relocation).
- 0x315c -> 0x315c (osal_unlock/type28).

Literal references:
- 0x3138 -> 0x3170; word fffffc01; no relocation.
- 0x3164 -> 0x3174; word fffffc00; no relocation.

~~~asm
0x30f8: mov       ip, sp [0dc0a0e1]
0x30fc: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x3100: sub       fp, ip, #4 [04b04ce2]
0x3104: cmp       r0, #0 [000050e3]
0x3108: mov       r6, r1 [0160a0e1]
0x310c: blt       #0x3164 [140000ba]
0x3110: tst       r0, #0x8000 [020910e3]
0x3114: uxth      r5, r0 [7050ffe6]
0x3118: bne       #0x3164 [1100001a]
0x311c: mov       r0, r5 [0500a0e1]
0x3120: bl        #0x2234 [43fcffeb]
0x3124: subs      r4, r0, #0 [004050e2]
0x3128: bne       #0x3140 [0400001a]
0x312c: mov       r0, r5 [0500a0e1]
0x3130: bl        #0x23cc [a5fcffeb]
0x3134: subs      r4, r0, #0 [004050e2]
0x3138: ldreq     r5, [pc, #0x30] [30509f05]
0x313c: beq       #0x3168 [0900000a]
0x3140: mov       r0, r4 [0400a0e1]
0x3144: bl        #0x3144 [feffffeb] ; reloc=osal_lock/type28
0x3148: mov       r0, r4 [0400a0e1]
0x314c: mov       r1, r6 [0610a0e1]
0x3150: bl        #0x2a7c [49feffeb]
0x3154: mov       r5, r0 [0050a0e1]
0x3158: mov       r0, r4 [0400a0e1]
0x315c: bl        #0x315c [feffffeb] ; reloc=osal_unlock/type28
0x3160: b         #0x3168 [000000ea]
0x3164: ldr       r5, [pc, #8] [08509fe5]
0x3168: mov       r0, r5 [0500a0e1]
0x316c: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
~~~

#### reg_sync_msg_queue_cb at 0x2fb0 (112 bytes, ARM)

Calls:
- 0x2fc4 -> 0x2234 (no relocation).
- 0x2fd4 -> 0x23cc (no relocation).
- 0x2fe8 -> 0x2fe8 (osal_lock/type28).
- 0x300c -> 0x300c (osal_unlock/type28).

Literal references:
- 0x2fdc -> 0x3018; word fffffc01; no relocation.
- 0x2ffc -> 0x301c; word fffffc00; no relocation.

~~~asm
0x2fb0: mov       ip, sp [0dc0a0e1]
0x2fb4: push      {r3, r4, r5, r6, fp, ip, lr, pc} [78d82de9]
0x2fb8: sub       fp, ip, #4 [04b04ce2]
0x2fbc: mov       r4, r0 [0040a0e1]
0x2fc0: mov       r6, r1 [0160a0e1]
0x2fc4: bl        #0x2234 [9afcffeb]
0x2fc8: subs      r5, r0, #0 [005050e2]
0x2fcc: bne       #0x2fe4 [0400001a]
0x2fd0: mov       r0, r4 [0400a0e1]
0x2fd4: bl        #0x23cc [fcfcffeb]
0x2fd8: subs      r5, r0, #0 [005050e2]
0x2fdc: ldreq     r4, [pc, #0x34] [34409f05]
0x2fe0: beq       #0x3010 [0a00000a]
0x2fe4: mov       r0, r5 [0500a0e1]
0x2fe8: bl        #0x2fe8 [feffffeb] ; reloc=osal_lock/type28
0x2fec: ldr       r4, [r5, #0x18] [184095e5]
0x2ff0: mov       r0, r5 [0500a0e1]
0x2ff4: cmp       r4, #0 [000054e3]
0x2ff8: ldrbeq    r3, [r6, #0xd] [0d30d605]
0x2ffc: ldrne     r4, [pc, #0x18] [18409f15]
0x3000: orreq     r3, r3, #1 [01308303]
0x3004: strbeq    r3, [r6, #0xd] [0d30c605]
0x3008: streq     r6, [r5, #0x18] [18608505]
0x300c: bl        #0x300c [feffffeb] ; reloc=osal_unlock/type28
0x3010: mov       r0, r4 [0400a0e1]
0x3014: ldm       sp, {r3, r4, r5, r6, fp, sp, pc} [78a89de8]
~~~

#### __osal_snd_sync_msg at 0x39e4 (424 bytes, ARM)

Calls:
- 0x3a18 -> 0x2234 (no relocation).
- 0x3a28 -> 0x23cc (no relocation).
- 0x3a7c -> 0x396c (no relocation).
- 0x3a84 -> 0x3a84 (osal_lock/type28).
- 0x3b54 -> 0x276c (no relocation).
- 0x3b6c -> 0x3b6c (osal_unlock/type28).

Literal references:
- 0x3a30 -> 0x3b80; word fffffc04; no relocation.
- 0x3a38 -> 0x3b84; word 00000000; uipc_opt/type2.
- 0x3a90 -> 0x3b80; word fffffc04; no relocation.
- 0x3b74 -> 0x3b88; word fffffc00; no relocation.

~~~asm
0x39e4: mov       ip, sp [0dc0a0e1]
0x39e8: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x39ec: sub       fp, ip, #4 [04b04ce2]
0x39f0: tst       r0, #0x8000 [020910e3]
0x39f4: mov       r6, r0 [0060a0e1]
0x39f8: mov       r4, r1 [0140a0e1]
0x39fc: mov       r7, r2 [0270a0e1]
0x3a00: mov       sl, r3 [03a0a0e1]
0x3a04: uxth      r8, r0 [7080ffe6]
0x3a08: bne       #0x3b74 [5900001a]
0x3a0c: cmp       r1, #0 [000051e3]
0x3a10: beq       #0x3b74 [5700000a]
0x3a14: mov       r0, r8 [0800a0e1]
0x3a18: bl        #0x2234 [05faffeb]
0x3a1c: subs      r5, r0, #0 [005050e2]
0x3a20: bne       #0x3a38 [0400001a]
0x3a24: mov       r0, r8 [0800a0e1]
0x3a28: bl        #0x23cc [67faffeb]
0x3a2c: subs      r5, r0, #0 [005050e2]
0x3a30: ldreq     r4, [pc, #0x148] [48419f05]
0x3a34: beq       #0x3b78 [4f00000a]
0x3a38: ldr       r3, [pc, #0x144] [44319fe5]
0x3a3c: sub       r8, r4, #0xc [0c8044e2]
0x3a40: ldr       r3, [r3] [003093e5]
0x3a44: ldrb      r3, [r3, #0x16] [1630d3e5]
0x3a48: cmp       r3, #0 [000053e3]
0x3a4c: beq       #0x3a80 [0b00000a]
0x3a50: ldrb      r3, [r5, #4] [0430d5e5]
0x3a54: tst       r3, #4 [040013e3]
0x3a58: bne       #0x3a80 [0800001a]
0x3a5c: ubfx      r3, r6, #0x10, #0xf [5638eee7]
0x3a60: cmp       r3, #0x91 [910053e3]
0x3a64: cmpne     r3, #0x8f [8f005313]
0x3a68: beq       #0x3a80 [0400000a]
0x3a6c: mov       r0, r6 [0600a0e1]
0x3a70: mov       r1, r8 [0810a0e1]
0x3a74: mov       r2, #1 [0120a0e3]
0x3a78: ldrsh     r3, [r5, #6] [f630d5e1]
0x3a7c: bl        #0x396c [baffffeb]
0x3a80: mov       r0, r5 [0500a0e1]
0x3a84: bl        #0x3a84 [feffffeb] ; reloc=osal_lock/type28
0x3a88: ldr       r6, [r5, #0x18] [186095e5]
0x3a8c: cmp       r6, #0 [000056e3]
0x3a90: ldreq     r4, [pc, #0xe8] [e8409f05]
0x3a94: beq       #0x3b68 [3300000a]
0x3a98: ldrb      r3, [r6, #0xd] [0d30d6e5]
0x3a9c: ubfx      r3, r3, #3, #1 [d331e0e7]
0x3aa0: cmp       r7, #0 [000057e3]
0x3aa4: moveq     r3, #0 [0030a003]
0x3aa8: andne     r3, r3, #1 [01300312]
0x3aac: cmp       r3, #0 [000053e3]
0x3ab0: beq       #0x3ae0 [0a00000a]
0x3ab4: mov       r0, r6 [0600a0e1]
0x3ab8: mov       r1, sl [0a10a0e1]
0x3abc: blx       r7 [37ff2fe1]
0x3ac0: cmp       r0, #0 [000050e3]
0x3ac4: beq       #0x3ae0 [0500000a]
0x3ac8: ldrb      r3, [r6, #0xc] [0c30d6e5]
0x3acc: add       r3, r3, #1 [013083e2]
0x3ad0: strb      r3, [r6, #0xc] [0c30c6e5]
0x3ad4: ldrb      r3, [r4, #-7] [073054e5]
0x3ad8: orr       r3, r3, #0x80 [803083e3]
0x3adc: b         #0x3b60 [1f0000ea]
0x3ae0: ldrb      r3, [r4, #-7] [073054e5]
0x3ae4: orr       r3, r3, #0x80 [803083e3]
0x3ae8: strb      r3, [r4, #-7] [073044e5]
0x3aec: ldrb      r7, [r6, #0xd] [0d70d6e5]
0x3af0: ands      r7, r7, #4 [047017e2]
0x3af4: bne       #0x3b1c [0800001a]
0x3af8: ldrb      r3, [r6, #0xc] [0c30d6e5]
0x3afc: mov       r2, sp [0d20a0e1]
0x3b00: add       r3, r3, #1 [013083e2]
0x3b04: strb      r3, [r6, #0xc] [0c30c6e5]
0x3b08: bic       r3, r2, #0x1fc0 [7f3dc2e3]
0x3b0c: bic       r3, r3, #0x3f [3f30c3e3]
0x3b10: ldr       r3, [r3, #0xc] [0c3093e5]
0x3b14: ldr       r3, [r3, #0x104] [043193e5]
0x3b18: str       r3, [r6, #0x10] [103086e5]
0x3b1c: ldr       r3, [r6, #8] [083096e5]
0x3b20: mov       r0, r8 [0800a0e1]
0x3b24: mov       r1, r6 [0610a0e1]
0x3b28: mov       r2, r5 [0520a0e1]
0x3b2c: blx       r3 [33ff2fe1]
0x3b30: orrs      r7, r0, r7 [077090e1]
0x3b34: bne       #0x3b58 [0700001a]
0x3b38: ldrb      r3, [r6, #0xc] [0c30d6e5]
0x3b3c: sub       r3, r3, #1 [013043e2]
0x3b40: strb      r3, [r6, #0xc] [0c30c6e5]
0x3b44: ldrb      r3, [r6, #0xd] [0d30d6e5]
0x3b48: tst       r3, #2 [020013e3]
0x3b4c: beq       #0x3b58 [0100000a]
0x3b50: mov       r0, r6 [0600a0e1]
0x3b54: bl        #0x276c [04fbffeb]
0x3b58: ldrb      r3, [r4, #-7] [073054e5]
0x3b5c: bfc       r3, #7, #1 [9f33c7e7]
0x3b60: strb      r3, [r4, #-7] [073044e5]
0x3b64: mov       r4, #0 [0040a0e3]
0x3b68: mov       r0, r5 [0500a0e1]
0x3b6c: bl        #0x3b6c [feffffeb] ; reloc=osal_unlock/type28
0x3b70: b         #0x3b78 [000000ea]
0x3b74: ldr       r4, [pc, #0xc] [0c409fe5]
0x3b78: mov       r0, r4 [0400a0e1]
0x3b7c: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
~~~

#### Related symbols

- __k_is_user_sync_cb at 0x10c, size 48, type STT_FUNC, table .symtab.
- __k_is_user_cb at 0x13c, size 60, type STT_FUNC, table .symtab.
- __k_4u_wait_cb at 0x14ec, size 604, type STT_FUNC, table .symtab.
- __k_user_msg_cb at 0x1b9c, size 360, type STT_FUNC, table .symtab.
- __default_cb at 0x233c, size 64, type STT_FUNC, table .symtab.
- __rcv_msg_cb at 0x2914, size 40, type STT_FUNC, table .symtab.
- alloc_cb at 0x2f2c, size 76, type STT_FUNC, table .symtab.
- free_cb at 0x2f78, size 56, type STT_FUNC, table .symtab.
- reg_sync_msg_queue_cb at 0x2fb0, size 112, type STT_FUNC, table .symtab.
- osal_reg_sync_msg_queue_cb at 0x3020, size 216, type STT_FUNC, table .symtab.
- osal_unreg_msg_queue_cb at 0x30f8, size 128, type STT_FUNC, table .symtab.
- __osal_finish_sync_cb at 0x3178, size 152, type STT_FUNC, table .symtab.
- osal_reg_msg_queue_cb at 0x3d58, size 432, type STT_FUNC, table .symtab.
- reg_msg_queue_cb at 0x42d8, size 96, type STT_FUNC, table .symtab.
- unreg_msg_queue_cb at 0x4338, size 100, type STT_FUNC, table .symtab.
- finish_callback at 0x439c, size 388, type STT_FUNC, table .symtab.
- __k_4u_unreg_msg_queue_cb at 0x58c, size 20, type STT_FUNC, table .symtab.
- __k_4u_reg_msg_queue_cb at 0x77c, size 324, type STT_FUNC, table .symtab.

### Interpretation limits

- Callback pointer relocations identify callback function symbols in the module.
- Static call paths do not demonstrate that a message was actually delivered at runtime.
- No autofocus algorithm or performance effect is inferred.
