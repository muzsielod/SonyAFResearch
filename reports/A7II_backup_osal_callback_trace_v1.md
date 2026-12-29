# A7 / A7 II backup callback registration trace

Read-only ARM ELF trace of backup OSAL callback registration and OSAL UIPC implementations.
No firmware files are modified or included.

Message ID: 0x003e014d (little-endian 4d013e00).
Tool SHA-256: 84850a75bd0485bd5edc5313fae01a2cb7fa660c044e42c7eb0746e9a1fa81a6.

## A7

### backup.ko

- SHA-256: 01250b1f9f651979220fa7ce7ebd8a804f9e754842e608bbca42b5c098cdcf6e; size: 94336 bytes.

#### backup_sync_msg at 0x29e8 (516 bytes, ARM)

Calls:
- 0x2a24 -> 0x2a24 (osal_valloc_msg_wait/type28).
- 0x2a50 -> 0x26d4 (no matching relocation).
- 0x2a6c -> 0x2a6c (backup_logrec/type28).
- 0x2b48 -> 0x2b48 (osal_snd_sync_msg/type28).
- 0x2b74 -> 0x26d4 (no matching relocation).
- 0x2b94 -> 0x2b94 (backup_logrec/type28).
- 0x2bc4 -> 0x2bc4 (osal_free_msg/type28).

PC-relative literal loads:
- 0x2a30 -> 0x2bd4; word=000004a8; (unnamed)/type2.
- 0x2a44 -> 0x2bd8; word=0000015c; (unnamed)/type2.
- 0x2a4c -> 0x2bdc; word=00000509; (unnamed)/type2.
- 0x2a5c -> 0x2be0; word=0000052d; (unnamed)/type2.
- 0x2b54 -> 0x2bd4; word=000004a8; (unnamed)/type2.
- 0x2b68 -> 0x2bd8; word=0000015c; (unnamed)/type2.
- 0x2b70 -> 0x2be4; word=0000053d; (unnamed)/type2.
- 0x2b8c -> 0x2be0; word=0000052d; (unnamed)/type2.
- 0x2bbc -> 0x2be8; word=003e014d; no relocation.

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

#### backup_osal_init at 0x5fc0 (260 bytes, ARM)

Calls:
- 0x5fe0 -> 0x5fe0 (osal_reg_sync_msg_queue_cb/type28).
- 0x600c -> 0x5ca4 (no matching relocation).
- 0x603c -> 0x603c (osal_reg_msg_queue_cb/type28).
- 0x606c -> 0x5ca4 (no matching relocation).
- 0x6088 -> 0x6088 (backup_logrec/type28).

PC-relative literal loads:
- 0x5fd0 -> 0x6098; word=003e014d; no relocation.
- 0x5fd4 -> 0x609c; word=000000c4; (unnamed)/type2.
- 0x5fd8 -> 0x60a0; word=00000000; func_cb_sync/type2.
- 0x5fec -> 0x60a4; word=00000afe; (unnamed)/type2.
- 0x6000 -> 0x60a8; word=000002ea; (unnamed)/type2.
- 0x6008 -> 0x60ac; word=00000b7f; (unnamed)/type2.
- 0x6024 -> 0x60b0; word=00000bae; (unnamed)/type2.
- 0x602c -> 0x60b4; word=003e0150; no relocation.
- 0x6030 -> 0x60b8; word=000000c8; (unnamed)/type2.
- 0x6034 -> 0x60bc; word=00000000; func_cb_async/type2.
- 0x604c -> 0x60a4; word=00000afe; (unnamed)/type2.
- 0x6060 -> 0x60a8; word=000002ea; (unnamed)/type2.
- 0x6068 -> 0x60c0; word=00000bc0; (unnamed)/type2.
- 0x6070 -> 0x60b0; word=00000bae; (unnamed)/type2.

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
- 0x610c -> 0x5ca4 (no matching relocation).
- 0x6128 -> 0x6128 (backup_logrec/type28).
- 0x6138 -> 0x6138 (osal_unreg_msg_queue_cb/type28).
- 0x6168 -> 0x5ca4 (no matching relocation).
- 0x6188 -> 0x6188 (backup_logrec/type28).

PC-relative literal loads:
- 0x60d4 -> 0x6198; word=000000c4; (unnamed)/type2.
- 0x60d8 -> 0x619c; word=003e014d; no relocation.
- 0x60ec -> 0x61a0; word=00000afe; (unnamed)/type2.
- 0x6100 -> 0x61a4; word=000002fc; (unnamed)/type2.
- 0x6108 -> 0x61a8; word=00000bea; (unnamed)/type2.
- 0x6118 -> 0x61ac; word=00000c1b; (unnamed)/type2.
- 0x612c -> 0x6198; word=000000c4; (unnamed)/type2.
- 0x6130 -> 0x61b0; word=003e0150; no relocation.
- 0x6148 -> 0x61a0; word=00000afe; (unnamed)/type2.
- 0x615c -> 0x61a4; word=000002fc; (unnamed)/type2.
- 0x6164 -> 0x61b4; word=00000c2f; (unnamed)/type2.
- 0x6180 -> 0x61ac; word=00000c1b; (unnamed)/type2.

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

#### Callback/message-named backup functions

- backup_sync_msg at 0x29e8, size 516.
- backup_async_msg at 0x2bec, size 952.
- backup_sharedcb_send_msg at 0x3610, size 340.
- Backup_reg_cb at 0x3764, size 376.
- Backup_unreg_cb at 0x38dc, size 284.

### osal_uipc.ko

- SHA-256: b754722b81760ec8ace5f337f9df06c634ff0d86422a5b5d3333b61ea954ef2c; size: 37260 bytes.

#### osal_reg_sync_msg_queue_cb at 0x3054 (216 bytes, ARM)

Calls:
- 0x308c -> 0x308c (alloc_fblock/type28).
- 0x30a0 -> 0x30a0 (__memzero/type28).
- 0x30dc -> 0x30dc (free_fblock/type28).
- 0x310c -> 0x310c (reg_sync_msg_queue_cb/type28).

PC-relative literal loads:
- 0x3094 -> 0x311c; word=fffffc01; no relocation.
- 0x30a4 -> 0x3120; word=00000b24; (unnamed)/type2.
- 0x30c0 -> 0x3120; word=00000b24; (unnamed)/type2.
- 0x30e4 -> 0x3124; word=fffffc00; no relocation.
- 0x30f0 -> 0x3128; word=00000000; __default_cb/type2.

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
- 0x2f34 -> 0x217c (no matching relocation).
- 0x2f44 -> 0x2318 (no matching relocation).
- 0x2f5c -> 0x2f5c (alloc_fblock/type28).
- 0x2f6c -> 0x2f6c (__memzero/type28).
- 0x2fb4 -> 0x2fb4 (osal_lock/type28).
- 0x2fc0 -> 0x2cac (no matching relocation).
- 0x2fc8 -> 0x2fc8 (osal_unlock/type28).

PC-relative literal loads:
- 0x2f4c -> 0x2fd4; word=fffffc01; no relocation.
- 0x2f70 -> 0x2fd8; word=00000b24; (unnamed)/type2.
- 0x2f8c -> 0x2fdc; word=fffffc00; no relocation.
- 0x2f94 -> 0x2fd4; word=fffffc01; no relocation.
- 0x2f9c -> 0x2fe0; word=00000000; __default_cb/type2.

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
- 0x3154 -> 0x217c (no matching relocation).
- 0x3164 -> 0x2318 (no matching relocation).
- 0x3178 -> 0x3178 (osal_lock/type28).
- 0x3184 -> 0x29c8 (no matching relocation).
- 0x3190 -> 0x3190 (osal_unlock/type28).

PC-relative literal loads:
- 0x316c -> 0x31a4; word=fffffc01; no relocation.
- 0x3198 -> 0x31a8; word=fffffc00; no relocation.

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

#### __osal_snd_sync_msg at 0x3a18 (424 bytes, ARM)

Calls:
- 0x3a4c -> 0x217c (no matching relocation).
- 0x3a5c -> 0x2318 (no matching relocation).
- 0x3ab0 -> 0x39a0 (no matching relocation).
- 0x3ab8 -> 0x3ab8 (osal_lock/type28).
- 0x3b88 -> 0x26b8 (no matching relocation).
- 0x3ba0 -> 0x3ba0 (osal_unlock/type28).

PC-relative literal loads:
- 0x3a64 -> 0x3bb4; word=fffffc04; no relocation.
- 0x3a6c -> 0x3bb8; word=00000000; uipc_opt/type2.
- 0x3ac4 -> 0x3bb4; word=fffffc04; no relocation.
- 0x3ba8 -> 0x3bbc; word=fffffc00; no relocation.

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

### Interpretation limits

- Function names and relocations identify static code and symbol references, not runtime execution.
- Message-ID callback registration is distinct from the user-space backup_sync_msg sender.
- No autofocus algorithm or performance effect is inferred.

## A7 II

### backup.ko

- SHA-256: 6b55b55bf9de5e47c9cc2fc0ba9bfa340c9f7775817c1c2837ea6dbd71136a7c; size: 73156 bytes.

#### backup_sync_msg at 0x2240 (420 bytes, ARM)

Calls:
- 0x227c -> 0x227c (osal_valloc_msg_wait/type28).
- 0x229c -> 0x229c (backup_logrec/type28).
- 0x2378 -> 0x2378 (osal_snd_sync_msg/type28).
- 0x239c -> 0x239c (backup_logrec/type28).
- 0x23cc -> 0x23cc (osal_free_msg/type28).

PC-relative literal loads:
- 0x2290 -> 0x23dc; word=00000313; (unnamed)/type2.
- 0x2398 -> 0x23dc; word=00000313; (unnamed)/type2.
- 0x23c4 -> 0x23e0; word=003e014d; no relocation.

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

#### backup_osal_init at 0x4f74 (168 bytes, ARM)

Calls:
- 0x4f94 -> 0x4f94 (osal_reg_sync_msg_queue_cb/type28).
- 0x4fcc -> 0x4fcc (osal_reg_msg_queue_cb/type28).
- 0x4ff0 -> 0x4ff0 (backup_logrec/type28).

PC-relative literal loads:
- 0x4f84 -> 0x5000; word=003e014d; no relocation.
- 0x4f88 -> 0x5004; word=000000c8; (unnamed)/type2.
- 0x4f8c -> 0x5008; word=00000000; func_cb_sync/type2.
- 0x4fb4 -> 0x500c; word=00000571; (unnamed)/type2.
- 0x4fbc -> 0x5010; word=003e0150; no relocation.
- 0x4fc0 -> 0x5014; word=000000cc; (unnamed)/type2.
- 0x4fc8 -> 0x5018; word=00000000; func_cb_async/type2.
- 0x4fdc -> 0x500c; word=00000571; (unnamed)/type2.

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

PC-relative literal loads:
- 0x502c -> 0x50a0; word=000000c8; (unnamed)/type2.
- 0x5030 -> 0x50a4; word=003e014d; no relocation.
- 0x504c -> 0x50a8; word=00000583; (unnamed)/type2.
- 0x505c -> 0x50a0; word=000000c8; (unnamed)/type2.
- 0x5060 -> 0x50ac; word=003e0150; no relocation.
- 0x508c -> 0x50a8; word=00000583; (unnamed)/type2.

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

#### Callback/message-named backup functions

- backup_sync_msg at 0x2240, size 420.
- backup_async_msg at 0x23e4, size 656.
- backup_sharedcb_send_msg at 0x2b48, size 232.
- Backup_reg_cb at 0x2c30, size 280.
- Backup_unreg_cb at 0x2d48, size 180.

### osal_uipc.ko

- SHA-256: 9705e06f4a97bde56a93d27ae34a739d531f3020ed90cc8dcddcfb48ca9da3b9; size: 38236 bytes.

#### osal_reg_sync_msg_queue_cb at 0x3020 (216 bytes, ARM)

Calls:
- 0x3058 -> 0x3058 (alloc_fblock/type28).
- 0x306c -> 0x306c (__memzero/type28).
- 0x30a8 -> 0x30a8 (free_fblock/type28).
- 0x30d8 -> 0x30d8 (reg_sync_msg_queue_cb/type28).

PC-relative literal loads:
- 0x3060 -> 0x30e8; word=fffffc01; no relocation.
- 0x3070 -> 0x30ec; word=00000b40; (unnamed)/type2.
- 0x308c -> 0x30ec; word=00000b40; (unnamed)/type2.
- 0x30b0 -> 0x30f0; word=fffffc00; no relocation.
- 0x30bc -> 0x30f4; word=00000000; __default_cb/type2.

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
- 0x3d94 -> 0x2234 (no matching relocation).
- 0x3da4 -> 0x23cc (no matching relocation).
- 0x3db8 -> 0x3db8 (alloc_fblock/type28).
- 0x3dc8 -> 0x3dc8 (__memzero/type28).
- 0x3e00 -> 0x3e00 (print_task_info/type28).
- 0x3e10 -> 0x3e10 (printk/type28).
- 0x3e28 -> 0x3e28 (osal_valloc_msg_wait/type28).
- 0x3e60 -> 0x3e60 (snprintf/type28).
- 0x3e70 -> 0x3e70 (osal_snd_sync_msg/type28).
- 0x3e7c -> 0x3e7c (osal_free_msg/type28).
- 0x3e88 -> 0x2d60 (no matching relocation).
- 0x3e90 -> 0x3e90 (osal_unlock/type28).
- 0x3ec8 -> 0x3ec8 (osal_lock/type28).

PC-relative literal loads:
- 0x3dcc -> 0x3ee0; word=00000b40; (unnamed)/type2.
- 0x3e04 -> 0x3ee4; word=000003c2; (unnamed)/type2.
- 0x3e0c -> 0x3ee8; word=00000411; (unnamed)/type2.
- 0x3e18 -> 0x3eec; word=008f013a; no relocation.
- 0x3e40 -> 0x3ef0; word=0000044b; (unnamed)/type2.
- 0x3e4c -> 0x3ef4; word=00000455; (unnamed)/type2.
- 0x3e54 -> 0x3ef8; word=00000458; (unnamed)/type2.
- 0x3e6c -> 0x3eec; word=008f013a; no relocation.
- 0x3e74 -> 0x3eec; word=008f013a; no relocation.
- 0x3e9c -> 0x3efc; word=fffffc00; no relocation.
- 0x3ea4 -> 0x3f00; word=fffffc01; no relocation.
- 0x3eb0 -> 0x3f04; word=00000000; __default_cb/type2.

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
- 0x3120 -> 0x2234 (no matching relocation).
- 0x3130 -> 0x23cc (no matching relocation).
- 0x3144 -> 0x3144 (osal_lock/type28).
- 0x3150 -> 0x2a7c (no matching relocation).
- 0x315c -> 0x315c (osal_unlock/type28).

PC-relative literal loads:
- 0x3138 -> 0x3170; word=fffffc01; no relocation.
- 0x3164 -> 0x3174; word=fffffc00; no relocation.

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

#### __osal_snd_sync_msg at 0x39e4 (424 bytes, ARM)

Calls:
- 0x3a18 -> 0x2234 (no matching relocation).
- 0x3a28 -> 0x23cc (no matching relocation).
- 0x3a7c -> 0x396c (no matching relocation).
- 0x3a84 -> 0x3a84 (osal_lock/type28).
- 0x3b54 -> 0x276c (no matching relocation).
- 0x3b6c -> 0x3b6c (osal_unlock/type28).

PC-relative literal loads:
- 0x3a30 -> 0x3b80; word=fffffc04; no relocation.
- 0x3a38 -> 0x3b84; word=00000000; uipc_opt/type2.
- 0x3a90 -> 0x3b80; word=fffffc04; no relocation.
- 0x3b74 -> 0x3b88; word=fffffc00; no relocation.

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

### Interpretation limits

- Function names and relocations identify static code and symbol references, not runtime execution.
- Message-ID callback registration is distinct from the user-space backup_sync_msg sender.
- No autofocus algorithm or performance effect is inferred.
