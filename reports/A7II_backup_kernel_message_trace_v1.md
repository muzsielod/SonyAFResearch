# A7 / A7 II backup kernel message trace

Read-only ARM ELF analysis of backup.ko message-ID references and OSAL UIPC API implementations.
No firmware files are modified or included.

Message ID: 0x003e014d (little-endian bytes 4d013e00).
Tool SHA-256: 0aa12b5b94467ba18eed9e65de3103fd2f812e8c1b59aa21df61843d916bd594.

## A7

### backup.ko

- File: nflasha15_unpacked_unpacked\kmod\backup.ko; 94336 bytes; SHA-256 01250b1f9f651979220fa7ce7ebd8a804f9e754842e608bbca42b5c098cdcf6e.
- .text size: 50988 bytes; exact message-ID occurrences: 3.
- .text+0x2be8 (file 0x2c1c), bytes 4d013e00; containing function(s): backup_sync_msg@0x29e8+516.
- .text+0x6098 (file 0x60cc), bytes 4d013e00; containing function(s): backup_osal_init@0x5fc0+260.
- .text+0x619c (file 0x61d0), bytes 4d013e00; containing function(s): backup_osal_exit@0x60c4+244.

#### Code references to message-ID literal

- Function backup_sync_msg at 0x29e8, size 516, ARM; matching literal load(s): 0x2bbc -> .text+0x2be8.

~~~asm
0x000029E8: mov       ip, sp [0dc0a0e1]
0x000029EC: str       r3, [sp, #-4]! [04302de5]
0x000029F0: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x000029F4: sub       fp, ip, #8 [08b04ce2]
0x000029F8: sub       sp, sp, #0x1c [1cd04de2]
0x000029FC: add       r3, fp, #8 [08308be2]
0x00002A00: mov       r8, r0 [0080a0e1]
0x00002A04: str       r3, [fp, #-0x2c] [2c300be5]
0x00002A08: mov       r0, r1 [0100a0e1]
0x00002A0C: mov       r5, r1 [0150a0e1]
0x00002A10: mov       r6, r2 [0260a0e1]
0x00002A14: sub       r1, fp, #0x30 [30104be2]
0x00002A18: mov       r2, #0x40 [4020a0e3]
0x00002A1C: mov       r3, #1 [0130a0e3]
0x00002A20: ldr       r7, [fp, #4] [04709be5]
0x00002A24: bl        #0x2a24 [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x00002A28: subs      r4, r0, #0 [004050e2]
0x00002A2C: beq       #0x2a74 [1000000a]
0x00002A30: ldr       r3, [pc, #0x19c] [9c319fe5]
0x00002A34: mov       r0, #0x3e [3e00a0e3]
0x00002A38: mov       r1, #0 [0010a0e3]
0x00002A3C: mov       r2, #1 [0120a0e3]
0x00002A40: str       r3, [sp] [00308de5]
0x00002A44: ldr       r3, [pc, #0x18c] [8c319fe5]
0x00002A48: stmib     sp, {r3, r4} [18008de9]
0x00002A4C: ldr       r3, [pc, #0x188] [88319fe5]
0x00002A50: bl        #0x26d4 [1fffffeb]
0x00002A54: mov       r2, #0 [0020a0e3]
0x00002A58: mov       r0, #0x81 [8100a0e3]
0x00002A5C: ldr       r1, [pc, #0x17c] [7c119fe5]
0x00002A60: mov       r3, r4 [0430a0e1]
0x00002A64: str       r2, [sp] [00208de5]
0x00002A68: str       r2, [sp, #4] [04208de5]
0x00002A6C: bl        #0x2a6c [feffffeb] ; reloc=backup_logrec/type28
0x00002A70: b         #0x2bc8 [540000ea]
0x00002A74: ldr       sl, [fp, #-0x30] [30a01be5]
0x00002A78: ubfx      r3, r6, #8, #8 [5634e7e7]
0x00002A7C: strb      r6, [sl] [0060cae5]
0x00002A80: strb      r3, [sl, #1] [0130cae5]
0x00002A84: ubfx      r3, r6, #0x10, #8 [5638e7e7]
0x00002A88: strb      r4, [sl, #4] [0440cae5]
0x00002A8C: lsr       r6, r6, #0x18 [266ca0e1]
0x00002A90: strb      r3, [sl, #2] [0230cae5]
0x00002A94: ubfx      r3, r7, #8, #8 [5734e7e7]
0x00002A98: strb      r6, [sl, #3] [0360cae5]
0x00002A9C: strb      r3, [sl, #9] [0930cae5]
0x00002AA0: ubfx      r3, r7, #0x10, #8 [5738e7e7]
0x00002AA4: strb      r4, [sl, #5] [0540cae5]
0x00002AA8: strb      r3, [sl, #0xa] [0a30cae5]
0x00002AAC: lsr       r3, r7, #0x18 [273ca0e1]
0x00002AB0: strb      r4, [sl, #6] [0640cae5]
0x00002AB4: strb      r3, [sl, #0xb] [0b30cae5]
0x00002AB8: ubfx      r3, r5, #8, #8 [5534e7e7]
0x00002ABC: strb      r4, [sl, #7] [0740cae5]
0x00002AC0: strb      r3, [sl, #0xd] [0d30cae5]
0x00002AC4: ubfx      r3, r5, #0x10, #8 [5538e7e7]
0x00002AC8: strb      r7, [sl, #8] [0870cae5]
0x00002ACC: strb      r3, [sl, #0xe] [0e30cae5]
0x00002AD0: lsr       r3, r5, #0x18 [253ca0e1]
0x00002AD4: strb      r5, [sl, #0xc] [0c50cae5]
0x00002AD8: strb      r3, [sl, #0xf] [0f30cae5]
0x00002ADC: strb      r4, [sl, #0x10] [1040cae5]
0x00002AE0: strb      r4, [sl, #0x11] [1140cae5]
0x00002AE4: strb      r4, [sl, #0x12] [1240cae5]
0x00002AE8: strb      r4, [sl, #0x13] [1340cae5]
0x00002AEC: strb      r4, [sl, #0x14] [1440cae5]
0x00002AF0: strb      r4, [sl, #0x15] [1540cae5]
0x00002AF4: strb      r4, [sl, #0x16] [1640cae5]
0x00002AF8: strb      r4, [sl, #0x17] [1740cae5]
0x00002AFC: b         #0x2b38 [0d0000ea]
0x00002B00: ldr       r3, [fp, #-0x2c] [2c301be5]
0x00002B04: add       r2, r3, #4 [042083e2]
0x00002B08: str       r2, [fp, #-0x2c] [2c200be5]
0x00002B0C: ldrb      r1, [r3] [0010d3e5]
0x00002B10: add       r2, r4, #6 [062084e2]
0x00002B14: add       r4, r4, #1 [014084e2]
0x00002B18: strb      r1, [sl, r2, lsl #2] [0211cae7]
0x00002B1C: add       r2, sl, r2, lsl #2 [02218ae0]
0x00002B20: ldrb      r1, [r3, #1] [0110d3e5]
0x00002B24: strb      r1, [r2, #1] [0110c2e5]
0x00002B28: ldrb      r1, [r3, #2] [0210d3e5]
0x00002B2C: strb      r1, [r2, #2] [0210c2e5]
0x00002B30: ldrb      r3, [r3, #3] [0330d3e5]
0x00002B34: strb      r3, [r2, #3] [0330c2e5]
0x00002B38: cmp       r4, r7 [070054e1]
0x00002B3C: blt       #0x2b00 [efffffba]
0x00002B40: mov       r0, r5 [0500a0e1]
0x00002B44: ldr       r1, [fp, #-0x30] [30101be5]
0x00002B48: bl        #0x2b48 [feffffeb] ; reloc=osal_snd_sync_msg/type28
0x00002B4C: subs      r4, r0, #0 [004050e2]
0x00002B50: beq       #0x2b9c [1100000a]
0x00002B54: ldr       r3, [pc, #0x78] [78309fe5]
0x00002B58: mov       r0, #0x3e [3e00a0e3]
0x00002B5C: mov       r1, #0 [0010a0e3]
0x00002B60: mov       r2, #1 [0120a0e3]
0x00002B64: str       r3, [sp] [00308de5]
0x00002B68: ldr       r3, [pc, #0x68] [68309fe5]
0x00002B6C: stmib     sp, {r3, r4} [18008de9]
0x00002B70: ldr       r3, [pc, #0x6c] [6c309fe5]
0x00002B74: bl        #0x26d4 [d6feffeb]
0x00002B78: mov       r3, #0 [0030a0e3]
0x00002B7C: mov       r0, #0x81 [8100a0e3]
0x00002B80: str       r3, [sp] [00308de5]
0x00002B84: str       r3, [sp, #4] [04308de5]
0x00002B88: mov       r2, #1 [0120a0e3]
0x00002B8C: ldr       r1, [pc, #0x4c] [4c109fe5]
0x00002B90: mov       r3, r4 [0430a0e1]
0x00002B94: bl        #0x2b94 [feffffeb] ; reloc=backup_logrec/type28
0x00002B98: b         #0x2bbc [070000ea]
0x00002B9C: ldrb      r2, [sl, #5] [0520dae5]
0x00002BA0: ldrb      r3, [sl, #4] [0430dae5]
0x00002BA4: orr       r3, r3, r2, lsl #8 [023483e1]
0x00002BA8: ldrb      r2, [sl, #6] [0620dae5]
0x00002BAC: orr       r3, r3, r2, lsl #16 [023883e1]
0x00002BB0: ldrb      r2, [sl, #7] [0720dae5]
0x00002BB4: orr       r3, r3, r2, lsl #24 [023c83e1]
0x00002BB8: str       r3, [r8] [003088e5]
0x00002BBC: ldr       r0, [pc, #0x24] [24009fe5]
0x00002BC0: ldr       r1, [fp, #-0x30] [30101be5]
0x00002BC4: bl        #0x2bc4 [feffffeb] ; reloc=osal_free_msg/type28
0x00002BC8: mov       r0, #0 [0000a0e3]
0x00002BCC: sub       sp, fp, #0x24 [24d04be2]
0x00002BD0: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
0x00002BD4: andeq     r0, r0, r8, lsr #9 [a8040000] ; reloc=(unnamed)/type2
0x00002BD8: andeq     r0, r0, ip, asr r1 [5c010000] ; reloc=(unnamed)/type2
0x00002BDC: andeq     r0, r0, sb, lsl #10 [09050000] ; reloc=(unnamed)/type2
0x00002BE0: andeq     r0, r0, sp, lsr #10 [2d050000] ; reloc=(unnamed)/type2
0x00002BE4: andeq     r0, r0, sp, lsr r5 [3d050000] ; reloc=(unnamed)/type2
0x00002BE8: eorseq    r0, lr, sp, asr #2 [4d013e00]
~~~

- Function backup_osal_init at 0x5fc0, size 260, ARM; matching literal load(s): 0x5fd0 -> .text+0x6098.

~~~asm
0x00005FC0: mov       ip, sp [0dc0a0e1]
0x00005FC4: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x00005FC8: sub       fp, ip, #4 [04b04ce2]
0x00005FCC: sub       sp, sp, #0x10 [10d04de2]
0x00005FD0: ldr       r0, [pc, #0xc0] [c0009fe5]
0x00005FD4: ldr       r1, [pc, #0xc0] [c0109fe5]
0x00005FD8: ldr       r2, [pc, #0xc0] [c0209fe5]
0x00005FDC: mov       r3, r0 [0030a0e1]
0x00005FE0: bl        #0x5fe0 [feffffeb] ; reloc=osal_reg_sync_msg_queue_cb/type28
0x00005FE4: subs      r4, r0, #0 [004050e2]
0x00005FE8: beq       #0x602c [0f00000a]
0x00005FEC: ldr       r3, [pc, #0xb0] [b0309fe5]
0x00005FF0: mov       r0, #0x3e [3e00a0e3]
0x00005FF4: mov       r1, #0 [0010a0e3]
0x00005FF8: mov       r2, #1 [0120a0e3]
0x00005FFC: str       r3, [sp] [00308de5]
0x00006000: ldr       r3, [pc, #0xa0] [a0309fe5]
0x00006004: stmib     sp, {r3, r4} [18008de9]
0x00006008: ldr       r3, [pc, #0x9c] [9c309fe5]
0x0000600C: bl        #0x5ca4 [24ffffeb]
0x00006010: mov       r2, #0 [0020a0e3]
0x00006014: mov       r0, #0x81 [8100a0e3]
0x00006018: str       r2, [sp] [00208de5]
0x0000601C: str       r2, [sp, #4] [04208de5]
0x00006020: mov       r3, r4 [0430a0e1]
0x00006024: ldr       r1, [pc, #0x84] [84109fe5]
0x00006028: b         #0x6088 [160000ea]
0x0000602C: ldr       r0, [pc, #0x80] [80009fe5]
0x00006030: ldr       r1, [pc, #0x80] [80109fe5]
0x00006034: ldr       r2, [pc, #0x80] [80209fe5]
0x00006038: mov       r3, r0 [0030a0e1]
0x0000603C: bl        #0x603c [feffffeb] ; reloc=osal_reg_msg_queue_cb/type28
0x00006040: subs      r5, r0, #0 [005050e2]
0x00006044: moveq     r0, r5 [0500a001]
0x00006048: beq       #0x6090 [1000000a]
0x0000604C: ldr       r3, [pc, #0x50] [50309fe5]
0x00006050: mov       r0, #0x3e [3e00a0e3]
0x00006054: mov       r1, r4 [0410a0e1]
0x00006058: mov       r2, #1 [0120a0e3]
0x0000605C: str       r3, [sp] [00308de5]
0x00006060: ldr       r3, [pc, #0x40] [40309fe5]
0x00006064: stmib     sp, {r3, r5} [28008de9]
0x00006068: ldr       r3, [pc, #0x50] [50309fe5]
0x0000606C: bl        #0x5ca4 [0cffffeb]
0x00006070: ldr       r1, [pc, #0x38] [38109fe5]
0x00006074: mov       r0, #0x81 [8100a0e3]
0x00006078: mov       r2, #1 [0120a0e3]
0x0000607C: mov       r3, r5 [0530a0e1]
0x00006080: str       r4, [sp] [00408de5]
0x00006084: str       r4, [sp, #4] [04408de5]
0x00006088: bl        #0x6088 [feffffeb] ; reloc=backup_logrec/type28
0x0000608C: mvn       r0, #0xf [0f00e0e3]
0x00006090: sub       sp, fp, #0x14 [14d04be2]
0x00006094: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x00006098: eorseq    r0, lr, sp, asr #2 [4d013e00]
0x0000609C: andeq     r0, r0, r4, asr #1 [c4000000] ; reloc=(unnamed)/type2
0x000060A0: andeq     r0, r0, r0 [00000000] ; reloc=func_cb_sync/type2
0x000060A4: strdeq    r0, r1, [r0], -lr [fe0a0000] ; reloc=(unnamed)/type2
0x000060A8: andeq     r0, r0, sl, ror #5 [ea020000] ; reloc=(unnamed)/type2
0x000060AC: andeq     r0, r0, pc, ror fp [7f0b0000] ; reloc=(unnamed)/type2
0x000060B0: andeq     r0, r0, lr, lsr #23 [ae0b0000] ; reloc=(unnamed)/type2
0x000060B4: eorseq    r0, lr, r0, asr r1 [50013e00]
0x000060B8: andeq     r0, r0, r8, asr #1 [c8000000] ; reloc=(unnamed)/type2
0x000060BC: andeq     r0, r0, r0 [00000000] ; reloc=func_cb_async/type2
0x000060C0: andeq     r0, r0, r0, asr #23 [c00b0000] ; reloc=(unnamed)/type2
~~~

- Function backup_osal_exit at 0x60c4, size 244, ARM; matching literal load(s): 0x60d8 -> .text+0x619c.

~~~asm
0x000060C4: mov       ip, sp [0dc0a0e1]
0x000060C8: push      {r4, fp, ip, lr, pc} [10d82de9]
0x000060CC: sub       fp, ip, #4 [04b04ce2]
0x000060D0: sub       sp, sp, #0x14 [14d04de2]
0x000060D4: ldr       r3, [pc, #0xbc] [bc309fe5]
0x000060D8: ldr       r0, [pc, #0xbc] [bc009fe5]
0x000060DC: ldr       r1, [r3] [001093e5]
0x000060E0: bl        #0x60e0 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x000060E4: subs      r4, r0, #0 [004050e2]
0x000060E8: beq       #0x612c [0f00000a]
0x000060EC: ldr       r3, [pc, #0xac] [ac309fe5]
0x000060F0: mov       r0, #0x3e [3e00a0e3]
0x000060F4: mov       r1, #0 [0010a0e3]
0x000060F8: mov       r2, #1 [0120a0e3]
0x000060FC: str       r3, [sp] [00308de5]
0x00006100: ldr       r3, [pc, #0x9c] [9c309fe5]
0x00006104: stmib     sp, {r3, r4} [18008de9]
0x00006108: ldr       r3, [pc, #0x98] [98309fe5]
0x0000610C: bl        #0x5ca4 [e4feffeb]
0x00006110: mov       r2, #0 [0020a0e3]
0x00006114: mov       r0, #0x81 [8100a0e3]
0x00006118: ldr       r1, [pc, #0x8c] [8c109fe5]
0x0000611C: mov       r3, r4 [0430a0e1]
0x00006120: str       r2, [sp] [00208de5]
0x00006124: str       r2, [sp, #4] [04208de5]
0x00006128: bl        #0x6128 [feffffeb] ; reloc=backup_logrec/type28
0x0000612C: ldr       r3, [pc, #0x64] [64309fe5]
0x00006130: ldr       r0, [pc, #0x78] [78009fe5]
0x00006134: ldr       r1, [r3, #4] [041093e5]
0x00006138: bl        #0x6138 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x0000613C: subs      r4, r0, #0 [004050e2]
0x00006140: moveq     r0, r4 [0400a001]
0x00006144: beq       #0x6190 [1100000a]
0x00006148: ldr       r3, [pc, #0x50] [50309fe5]
0x0000614C: mov       r0, #0x3e [3e00a0e3]
0x00006150: mov       r1, #0 [0010a0e3]
0x00006154: mov       r2, #1 [0120a0e3]
0x00006158: str       r3, [sp] [00308de5]
0x0000615C: ldr       r3, [pc, #0x40] [40309fe5]
0x00006160: stmib     sp, {r3, r4} [18008de9]
0x00006164: ldr       r3, [pc, #0x48] [48309fe5]
0x00006168: bl        #0x5ca4 [cdfeffeb]
0x0000616C: mov       r3, #0 [0030a0e3]
0x00006170: mov       r0, #0x81 [8100a0e3]
0x00006174: str       r3, [sp] [00308de5]
0x00006178: str       r3, [sp, #4] [04308de5]
0x0000617C: mov       r2, #1 [0120a0e3]
0x00006180: ldr       r1, [pc, #0x24] [24109fe5]
0x00006184: mov       r3, r4 [0430a0e1]
0x00006188: bl        #0x6188 [feffffeb] ; reloc=backup_logrec/type28
0x0000618C: mvn       r0, #0xf [0f00e0e3]
0x00006190: sub       sp, fp, #0x10 [10d04be2]
0x00006194: ldm       sp, {r4, fp, sp, pc} [10a89de8]
0x00006198: andeq     r0, r0, r4, asr #1 [c4000000] ; reloc=(unnamed)/type2
0x0000619C: eorseq    r0, lr, sp, asr #2 [4d013e00]
0x000061A0: strdeq    r0, r1, [r0], -lr [fe0a0000] ; reloc=(unnamed)/type2
0x000061A4: strdeq    r0, r1, [r0], -ip [fc020000] ; reloc=(unnamed)/type2
0x000061A8: andeq     r0, r0, sl, ror #23 [ea0b0000] ; reloc=(unnamed)/type2
0x000061AC: andeq     r0, r0, fp, lsl ip [1b0c0000] ; reloc=(unnamed)/type2
0x000061B0: eorseq    r0, lr, r0, asr r1 [50013e00]
0x000061B4: andeq     r0, r0, pc, lsr #24 [2f0c0000] ; reloc=(unnamed)/type2
~~~

#### Relevant symbols

- Backup_bin_size: 0x8, size 4, section .bss, table .symtab.
- Backup_bin_start: 0x4, size 4, section .bss, table .symtab.
- Backup_debug: 0x10, size 4, section .bss, table .symtab.
- Backup_load: 0xc, size 4, section .bss, table .symtab.
- Backup_test: 0x14, size 4, section .bss, table .symtab.
- Backup_pri_file: 0xec, size 64, section .data, table .symtab.
- Backup_save: 0x16c, size 4, section .data, table .symtab.
- Backup_sec_file: 0x12c, size 64, section .data, table .symtab.
- udif_backup: 0x4c, size 100, section .data, table .symtab.
- backup_rwlock: 0x0, size 7168, section .data..cacheline_aligned, table .symtab.
- backup_exit: 0x0, size 72, section .exit.text, table .symtab.
- backup_init: 0x0, size 632, section .init.text, table .symtab.
- Backup_check: 0x21c0, size 20, section .text, table .symtab.
- Backup_get_attribute: 0x11a0, size 88, section .text, table .symtab.
- Backup_get_datasize: 0x1064, size 72, section .text, table .symtab.
- Backup_get_datasize_multi: 0x10ac, size 244, section .text, table .symtab.
- Backup_nread: 0x1250, size 92, section .text, table .symtab.
- Backup_nread_async: 0x31b8, size 76, section .text, table .symtab.
- Backup_nread_multi: 0x1874, size 300, section .text, table .symtab.
- Backup_nread_multi_async: 0x3258, size 76, section .text, table .symtab.
- Backup_nread_setting_attr: 0x1534, size 572, section .text, table .symtab.
- Backup_nread_setting_attr_async: 0x3204, size 84, section .text, table .symtab.
- Backup_preserve: 0x225c, size 440, section .text, table .symtab.
- Backup_protect: 0x21d4, size 136, section .text, table .symtab.
- Backup_read: 0x11f8, size 88, section .text, table .symtab.
- Backup_read_4Byte: 0x12ac, size 104, section .text, table .symtab.
- Backup_read_async: 0x2fa4, size 68, section .text, table .symtab.
- Backup_read_multi: 0x1770, size 260, section .text, table .symtab.
- Backup_read_multi_async: 0x3034, size 68, section .text, table .symtab.
- Backup_read_setting_attr: 0x1314, size 544, section .text, table .symtab.
- Backup_read_setting_attr_async: 0x2fe8, size 76, section .text, table .symtab.
- Backup_reg_cb: 0x3764, size 376, section .text, table .symtab.
- Backup_reset: 0x2004, size 184, section .text, table .symtab.
- Backup_reset_all: 0x210c, size 180, section .text, table .symtab.
- Backup_reset_subsystem: 0x20bc, size 80, section .text, table .symtab.
- Backup_restore: 0x2414, size 304, section .text, table .symtab.
- Backup_rewrite: 0x2544, size 400, section .text, table .symtab.
- Backup_sync_all: 0x1fac, size 88, section .text, table .symtab.
- Backup_sync_subsystem: 0x1db0, size 508, section .text, table .symtab.
- Backup_unreg_cb: 0x38dc, size 284, section .text, table .symtab.
- Backup_write: 0x19a0, size 24, section .text, table .symtab.
- Backup_write_async: 0x3078, size 76, section .text, table .symtab.
- Backup_write_multi: 0x1cb4, size 252, section .text, table .symtab.
- Backup_write_multi_async: 0x316c, size 76, section .text, table .symtab.
- Backup_write_setting_attr: 0x19cc, size 744, section .text, table .symtab.
- Backup_write_setting_attr_async: 0x3118, size 84, section .text, table .symtab.
- Backup_write_vsize: 0x19b8, size 20, section .text, table .symtab.
- Backup_write_vsize_async: 0x30c4, size 84, section .text, table .symtab.
- Data_GetBackupDataInfo: 0x47f0, size 28, section .text, table .symtab.
- ListBackupData: 0x46b0, size 152, section .text, table .symtab.
- backup_async_helper: 0x27e4, size 516, section .text, table .symtab.
- backup_async_msg: 0x2bec, size 952, section .text, table .symtab.
- backup_check_file_existence: 0x4d64, size 164, section .text, table .symtab.
- backup_close: 0x14, size 20, section .text, table .symtab.
- backup_ioctl: 0x28, size 20, section .text, table .symtab.
- backup_logrec: 0xb50c, size 760, section .text, table .symtab.
- backup_lseek: 0x64, size 24, section .text, table .symtab.
- backup_mmap: 0x7c, size 20, section .text, table .symtab.
- backup_open: 0x0, size 20, section .text, table .symtab.
- backup_osal_call_func: 0x62c8, size 1984, section .text, table .symtab.
- backup_osal_exit: 0x60c4, size 244, section .text, table .symtab.
- backup_osal_init: 0x5fc0, size 260, section .text, table .symtab.
- backup_probe: 0x90, size 20, section .text, table .symtab.
- backup_read: 0x3c, size 20, section .text, table .symtab.
- backup_resume: 0xcc, size 40, section .text, table .symtab.
- backup_senser_atonx: 0x7250, size 132, section .text, table .symtab.
- backup_senser_cmd_read: 0x7fa8, size 700, section .text, table .symtab.
- backup_senser_cmd_write: 0x8374, size 936, section .text, table .symtab.
- backup_senser_dump_req_packet: 0x72d4, size 428, section .text, table .symtab.
- backup_senser_dump_res_packet: 0x7480, size 348, section .text, table .symtab.
- backup_senser_exit: 0x70b0, size 144, section .text, table .symtab.
- backup_senser_free: 0x7afc, size 924, section .text, table .symtab.
- backup_senser_init: 0x6fe4, size 204, section .text, table .symtab.
- backup_senser_malloc: 0x76a8, size 1108, section .text, table .symtab.
- backup_senser_set_error: 0x75dc, size 48, section .text, table .symtab.
- backup_senser_set_finish_delete_data: 0x7674, size 52, section .text, table .symtab.
- backup_senser_set_notify_address: 0x760c, size 52, section .text, table .symtab.
- backup_senser_set_process_end: 0x7640, size 52, section .text, table .symtab.
- backup_sharedcb_helper: 0x33b4, size 604, section .text, table .symtab.
- backup_sharedcb_send_msg: 0x3610, size 340, section .text, table .symtab.
- backup_shutdown: 0xa4, size 40, section .text, table .symtab.
- backup_suspend: 0x204, size 352, section .text, table .symtab.
- backup_sync_msg: 0x29e8, size 516, section .text, table .symtab.
- backup_write: 0x50, size 20, section .text, table .symtab.
- backupfile_create_preserve_fileneme: 0x4cac, size 184, section .text, table .symtab.
- backupfile_get_file_datasize: 0x52f8, size 172, section .text, table .symtab.
- backupfile_get_filename: 0x4fcc, size 84, section .text, table .symtab.
- backupfile_init: 0x53a4, size 224, section .text, table .symtab.
- backupfile_load: 0x5534, size 76, section .text, table .symtab.
- backupfile_load_file: 0x5020, size 708, section .text, table .symtab.
- backupfile_release_load_mem: 0x52e4, size 20, section .text, table .symtab.
- backupfile_save: 0x570c, size 424, section .text, table .symtab.
- backupfile_save_ID1: 0x55d4, size 312, section .text, table .symtab.
- backupfile_save_file: 0x58b4, size 1008, section .text, table .symtab.
- backupfile_select_path: 0x4f3c, size 144, section .text, table .symtab.
- backupfile_writeCmp_check: 0x5580, size 84, section .text, table .symtab.
- osal_printf_pro: 0xf4, size 272, section .text, table .symtab.
- senser_cmd_backup_offset_access: 0xa320, size 1236, section .text, table .symtab.
- osal_dynamic_id: 0x0, size 0, section SHN_UNDEF, table .symtab.
- osal_free_msg: 0x0, size 0, section SHN_UNDEF, table .symtab.

#### Undefined message/OSAL-related symbols

- osal_dynamic_id (table .symtab, type STT_NOTYPE).
- osal_free_msg (table .symtab, type STT_NOTYPE).
- osal_rcv_msg_tmo (table .symtab, type STT_NOTYPE).
- osal_reg_msg_queue_cb (table .symtab, type STT_NOTYPE).
- osal_reg_sync_msg_queue_cb (table .symtab, type STT_NOTYPE).
- osal_snd_msg (table .symtab, type STT_NOTYPE).
- osal_snd_sync_direct (table .symtab, type STT_NOTYPE).
- osal_snd_sync_msg (table .symtab, type STT_NOTYPE).
- osal_unreg_msg_queue_cb (table .symtab, type STT_NOTYPE).
- osal_valloc_msg_wait (table .symtab, type STT_NOTYPE).

### osal_uipc.ko

- File: nflasha15_unpacked_unpacked\kmod\osal_uipc.ko; 37260 bytes; SHA-256 b754722b81760ec8ace5f337f9df06c634ff0d86422a5b5d3333b61ea954ef2c.

#### osal_valloc_msg_wait at 0x3440 (252 bytes, ARM)

~~~asm
0x00003440: mov       ip, sp [0dc0a0e1]
0x00003444: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x00003448: sub       fp, ip, #4 [04b04ce2]
0x0000344C: mov       r8, r3 [0380a0e1]
0x00003450: ands      r3, r0, #0x8000 [023910e2]
0x00003454: mov       r5, r0 [0050a0e1]
0x00003458: mov       sl, r1 [01a0a0e1]
0x0000345C: mov       r7, r2 [0270a0e1]
0x00003460: uxth      r6, r0 [7060ffe6]
0x00003464: bne       #0x3528 [2f00001a]
0x00003468: cmp       r2, #0x800 [020b52e3]
0x0000346C: bgt       #0x3528 [2d0000ca]
0x00003470: mov       r0, r6 [0600a0e1]
0x00003474: bl        #0x2cfc [20feffeb]
0x00003478: ldr       r3, [pc, #0xb4] [b4309fe5]
0x0000347C: cmp       r0, r3 [030050e1]
0x00003480: mov       r4, r0 [0040a0e1]
0x00003484: bne       #0x352c [2800001a]
0x00003488: mov       r0, r6 [0600a0e1]
0x0000348C: bl        #0x217c [3afbffeb]
0x00003490: cmp       r0, #0 [000050e3]
0x00003494: bne       #0x34a8 [0300001a]
0x00003498: mov       r0, r6 [0600a0e1]
0x0000349C: bl        #0x2318 [9dfbffeb]
0x000034A0: cmp       r0, #0 [000050e3]
0x000034A4: beq       #0x34d0 [0900000a]
0x000034A8: ldrb      r3, [r0, #4] [0430d0e5]
0x000034AC: tst       r3, #8 [080013e3]
0x000034B0: bne       #0x34d0 [0600001a]
0x000034B4: ldr       r3, [r0, #0x1c] [1c3090e5]
0x000034B8: cmp       r3, #0 [000053e3]
0x000034BC: beq       #0x34d0 [0300000a]
0x000034C0: ubfx      r3, r5, #0x10, #0xf [5538eee7]
0x000034C4: cmp       r3, #0x3e [3e0053e3]
0x000034C8: cmpne     r3, #0x8f [8f005313]
0x000034CC: beq       #0x34d8 [0100000a]
0x000034D0: mov       r0, r5 [0500a0e1]
0x000034D4: bl        #0x34d4 [feffffeb] ; reloc=uipc_oom/type28
0x000034D8: cmp       r8, #0 [000058e3]
0x000034DC: beq       #0x3504 [0800000a]
0x000034E0: mov       r3, r8 [0830a0e1]
0x000034E4: mov       r0, r6 [0600a0e1]
0x000034E8: mov       r1, sl [0a10a0e1]
0x000034EC: mov       r2, r7 [0720a0e1]
0x000034F0: bl        #0x2cfc [01feffeb]
0x000034F4: ldr       r3, [pc, #0x38] [38309fe5]
0x000034F8: cmp       r0, r3 [030050e1]
0x000034FC: movne     r4, r0 [0040a011]
0x00003500: bne       #0x352c [0900001a]
0x00003504: mov       r2, sp [0d20a0e1]
0x00003508: bic       r3, r2, #0x1fc0 [7f3dc2e3]
0x0000350C: bic       r3, r3, #0x3f [3f30c3e3]
0x00003510: ldr       r3, [r3, #0xc] [0c3093e5]
0x00003514: ldr       r3, [r3, #8] [083093e5]
0x00003518: ldr       r3, [r3] [003093e5]
0x0000351C: tst       r3, #1 [010013e3]
0x00003520: mvnne     r4, #0x3fc [ff4fe013]
0x00003524: b         #0x352c [000000ea]
0x00003528: ldr       r4, [pc, #8] [08409fe5]
0x0000352C: mov       r0, r4 [0400a0e1]
0x00003530: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
~~~

Calls:
- 0x3474 -> 0x2cfc (no matching relocation).
- 0x348c -> 0x217c (no matching relocation).
- 0x349c -> 0x2318 (no matching relocation).
- 0x34d4 -> 0x34d4 (uipc_oom/type28).
- 0x34f0 -> 0x2cfc (no matching relocation).

#### osal_snd_sync_msg at 0x3bc0 (28 bytes, ARM)

~~~asm
0x00003BC0: mov       ip, sp [0dc0a0e1]
0x00003BC4: push      {fp, ip, lr, pc} [00d82de9]
0x00003BC8: sub       fp, ip, #4 [04b04ce2]
0x00003BCC: mov       r2, #0 [0020a0e3]
0x00003BD0: mov       r3, r2 [0230a0e1]
0x00003BD4: bl        #0x3bd4 [feffffeb] ; reloc=__osal_snd_sync_msg/type28
0x00003BD8: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

Calls:
- 0x3bd4 -> 0x3bd4 (__osal_snd_sync_msg/type28).

#### osal_free_msg at 0x353c (240 bytes, ARM)

~~~asm
0x0000353C: mov       ip, sp [0dc0a0e1]
0x00003540: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x00003544: sub       fp, ip, #4 [04b04ce2]
0x00003548: mov       r3, r0 [0030a0e1]
0x0000354C: mov       r5, r1 [0150a0e1]
0x00003550: tst       r3, #0x8000 [020913e3]
0x00003554: uxth      r0, r0 [7000ffe6]
0x00003558: bne       #0x3614 [2d00001a]
0x0000355C: cmp       r1, #0 [000051e3]
0x00003560: beq       #0x3614 [2b00000a]
0x00003564: bl        #0x217c [04fbffeb]
0x00003568: subs      r3, r0, #0 [003050e2]
0x0000356C: beq       #0x3614 [2800000a]
0x00003570: sub       r1, r5, #0xc [0c1045e2]
0x00003574: add       ip, r1, #6 [06c081e2]
0x00003578: ldrexh    r2, [ip] [9f2ffce1]
0x0000357C: sub       r2, r2, #1 [012042e2]
0x00003580: uxth      r2, r2 [7220ffe6]
0x00003584: strexh    r0, r2, [ip] [920fece1]
0x00003588: cmp       r0, #0 [000050e3]
0x0000358C: bne       #0x3574 [f8ffff1a]
0x00003590: cmp       r2, #0 [000052e3]
0x00003594: ldmne     sp, {r4, r5, fp, sp, pc} [30a89d18]
0x00003598: cmp       r1, #0 [000051e3]
0x0000359C: beq       #0x361c [1e00000a]
0x000035A0: add       r2, r3, #6 [062083e2]
0x000035A4: ldrexh    ip, [r2] [9fcff2e1]
0x000035A8: sxth      ip, ip [7cc0bfe6]
0x000035AC: sub       ip, ip, #1 [01c04ce2]
0x000035B0: strexh    r0, ip, [r2] [9c0fe2e1]
0x000035B4: cmp       r0, #0 [000050e3]
0x000035B8: bne       #0x35a0 [f8ffff1a]
0x000035BC: ldrb      r2, [r3, #4] [0420d3e5]
0x000035C0: ldrb      r4, [r5, #-8] [084055e5]
0x000035C4: tst       r2, #8 [080012e3]
0x000035C8: bne       #0x35e8 [0600001a]
0x000035CC: ldr       r0, [r3, #0x1c] [1c0093e5]
0x000035D0: cmp       r0, #0 [000050e3]
0x000035D4: beq       #0x35e8 [0300000a]
0x000035D8: cmp       r4, #0 [000054e3]
0x000035DC: moveq     r2, #0x20 [2020a003]
0x000035E0: bne       #0x35f4 [0300001a]
0x000035E4: b         #0x35f8 [030000ea]
0x000035E8: cmp       r4, #0 [000054e3]
0x000035EC: beq       #0x3604 [0400000a]
0x000035F0: ldr       r0, [pc, #0x2c] [2c009fe5]
0x000035F4: lsl       r2, r4, #5 [8422a0e1]
0x000035F8: bl        #0x35f8 [feffffeb] ; reloc=vpool_free/type28
0x000035FC: mov       r0, #0 [0000a0e3]
0x00003600: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x00003604: mov       r0, r1 [0100a0e1]
0x00003608: bl        #0x3608 [feffffeb] ; reloc=free_fblock/type28
0x0000360C: mov       r0, r4 [0400a0e1]
0x00003610: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x00003614: ldr       r0, [pc, #0xc] [0c009fe5]
0x00003618: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x0000361C: mov       r0, r1 [0100a0e1]
0x00003620: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x00003624: andeq     r0, r0, r0 [00000000] ; reloc=vpool/type2
~~~

Calls:
- 0x3564 -> 0x217c (no matching relocation).
- 0x35f8 -> 0x35f8 (vpool_free/type28).
- 0x3608 -> 0x3608 (free_fblock/type28).

### Interpretation limits

- A raw byte hit in .text may be a literal-pool word rather than an instruction.
- A decoded PC-relative load to the hit confirms a code reference, not a live message dispatch.
- Function symbols and relocation records are static evidence; dynamic module registration and runtime call reachability remain unproven.
- No autofocus algorithm or performance effect is inferred.

## A7 II

### backup.ko

- File: nflasha15_unpacked_unpacked\kmod\backup.ko; 73156 bytes; SHA-256 6b55b55bf9de5e47c9cc2fc0ba9bfa340c9f7775817c1c2837ea6dbd71136a7c.
- .text size: 38752 bytes; exact message-ID occurrences: 3.
- .text+0x23e0 (file 0x2414), bytes 4d013e00; containing function(s): backup_sync_msg@0x2240+420.
- .text+0x5000 (file 0x5034), bytes 4d013e00; containing function(s): backup_osal_init@0x4f74+168.
- .text+0x50a4 (file 0x50d8), bytes 4d013e00; containing function(s): backup_osal_exit@0x501c+148.

#### Code references to message-ID literal

- Function backup_sync_msg at 0x2240, size 420, ARM; matching literal load(s): 0x23c4 -> .text+0x23e0.

~~~asm
0x00002240: mov       ip, sp [0dc0a0e1]
0x00002244: str       r3, [sp, #-4]! [04302de5]
0x00002248: push      {r4, r5, r6, r7, r8, fp, ip, lr, pc} [f0d92de9]
0x0000224C: sub       fp, ip, #8 [08b04ce2]
0x00002250: sub       sp, sp, #0x10 [10d04de2]
0x00002254: add       r3, fp, #8 [08308be2]
0x00002258: mov       r7, r0 [0070a0e1]
0x0000225C: str       r3, [fp, #-0x24] [24300be5]
0x00002260: mov       r0, r1 [0100a0e1]
0x00002264: mov       r3, #1 [0130a0e3]
0x00002268: mov       r4, r1 [0140a0e1]
0x0000226C: mov       r6, r2 [0260a0e1]
0x00002270: sub       r1, fp, #0x28 [28104be2]
0x00002274: mov       r2, #0x40 [4020a0e3]
0x00002278: ldr       r5, [fp, #4] [04509be5]
0x0000227C: bl        #0x227c [feffffeb] ; reloc=osal_valloc_msg_wait/type28
0x00002280: subs      r3, r0, #0 [003050e2]
0x00002284: beq       #0x22a4 [0600000a]
0x00002288: mov       r2, #0 [0020a0e3]
0x0000228C: mov       r0, #0x81 [8100a0e3]
0x00002290: ldr       r1, [pc, #0x144] [44119fe5]
0x00002294: str       r2, [sp] [00208de5]
0x00002298: str       r2, [sp, #4] [04208de5]
0x0000229C: bl        #0x229c [feffffeb] ; reloc=backup_logrec/type28
0x000022A0: b         #0x23d0 [4a0000ea]
0x000022A4: ldr       r8, [fp, #-0x28] [28801be5]
0x000022A8: ubfx      r2, r6, #8, #8 [5624e7e7]
0x000022AC: strb      r6, [r8] [0060c8e5]
0x000022B0: strb      r2, [r8, #1] [0120c8e5]
0x000022B4: ubfx      r2, r6, #0x10, #8 [5628e7e7]
0x000022B8: strb      r3, [r8, #4] [0430c8e5]
0x000022BC: lsr       r6, r6, #0x18 [266ca0e1]
0x000022C0: strb      r2, [r8, #2] [0220c8e5]
0x000022C4: ubfx      r2, r5, #8, #8 [5524e7e7]
0x000022C8: strb      r6, [r8, #3] [0360c8e5]
0x000022CC: strb      r2, [r8, #9] [0920c8e5]
0x000022D0: ubfx      r2, r5, #0x10, #8 [5528e7e7]
0x000022D4: strb      r3, [r8, #5] [0530c8e5]
0x000022D8: strb      r2, [r8, #0xa] [0a20c8e5]
0x000022DC: lsr       r2, r5, #0x18 [252ca0e1]
0x000022E0: strb      r3, [r8, #6] [0630c8e5]
0x000022E4: strb      r2, [r8, #0xb] [0b20c8e5]
0x000022E8: ubfx      r2, r4, #8, #8 [5424e7e7]
0x000022EC: strb      r3, [r8, #7] [0730c8e5]
0x000022F0: strb      r2, [r8, #0xd] [0d20c8e5]
0x000022F4: ubfx      r2, r4, #0x10, #8 [5428e7e7]
0x000022F8: strb      r5, [r8, #8] [0850c8e5]
0x000022FC: strb      r2, [r8, #0xe] [0e20c8e5]
0x00002300: lsr       r2, r4, #0x18 [242ca0e1]
0x00002304: strb      r4, [r8, #0xc] [0c40c8e5]
0x00002308: strb      r2, [r8, #0xf] [0f20c8e5]
0x0000230C: strb      r3, [r8, #0x10] [1030c8e5]
0x00002310: strb      r3, [r8, #0x11] [1130c8e5]
0x00002314: strb      r3, [r8, #0x12] [1230c8e5]
0x00002318: strb      r3, [r8, #0x13] [1330c8e5]
0x0000231C: strb      r3, [r8, #0x14] [1430c8e5]
0x00002320: strb      r3, [r8, #0x15] [1530c8e5]
0x00002324: strb      r3, [r8, #0x16] [1630c8e5]
0x00002328: strb      r3, [r8, #0x17] [1730c8e5]
0x0000232C: b         #0x2368 [0d0000ea]
0x00002330: ldr       r2, [fp, #-0x24] [24201be5]
0x00002334: add       r1, r2, #4 [041082e2]
0x00002338: str       r1, [fp, #-0x24] [24100be5]
0x0000233C: ldrb      r0, [r2] [0000d2e5]
0x00002340: add       r1, r3, #6 [061083e2]
0x00002344: add       r3, r3, #1 [013083e2]
0x00002348: strb      r0, [r8, r1, lsl #2] [0101c8e7]
0x0000234C: add       r1, r8, r1, lsl #2 [011188e0]
0x00002350: ldrb      r0, [r2, #1] [0100d2e5]
0x00002354: strb      r0, [r1, #1] [0100c1e5]
0x00002358: ldrb      r0, [r2, #2] [0200d2e5]
0x0000235C: strb      r0, [r1, #2] [0200c1e5]
0x00002360: ldrb      r2, [r2, #3] [0320d2e5]
0x00002364: strb      r2, [r1, #3] [0320c1e5]
0x00002368: cmp       r3, r5 [050053e1]
0x0000236C: blt       #0x2330 [efffffba]
0x00002370: mov       r0, r4 [0400a0e1]
0x00002374: ldr       r1, [fp, #-0x28] [28101be5]
0x00002378: bl        #0x2378 [feffffeb] ; reloc=osal_snd_sync_msg/type28
0x0000237C: subs      r3, r0, #0 [003050e2]
0x00002380: beq       #0x23a4 [0700000a]
0x00002384: mov       r2, #0 [0020a0e3]
0x00002388: mov       r0, #0x81 [8100a0e3]
0x0000238C: str       r2, [sp] [00208de5]
0x00002390: str       r2, [sp, #4] [04208de5]
0x00002394: add       r2, r2, #1 [012082e2]
0x00002398: ldr       r1, [pc, #0x3c] [3c109fe5]
0x0000239C: bl        #0x239c [feffffeb] ; reloc=backup_logrec/type28
0x000023A0: b         #0x23c4 [070000ea]
0x000023A4: ldrb      r2, [r8, #5] [0520d8e5]
0x000023A8: ldrb      r3, [r8, #4] [0430d8e5]
0x000023AC: orr       r3, r3, r2, lsl #8 [023483e1]
0x000023B0: ldrb      r2, [r8, #6] [0620d8e5]
0x000023B4: orr       r3, r3, r2, lsl #16 [023883e1]
0x000023B8: ldrb      r2, [r8, #7] [0720d8e5]
0x000023BC: orr       r3, r3, r2, lsl #24 [023c83e1]
0x000023C0: str       r3, [r7] [003087e5]
0x000023C4: ldr       r0, [pc, #0x14] [14009fe5]
0x000023C8: ldr       r1, [fp, #-0x28] [28101be5]
0x000023CC: bl        #0x23cc [feffffeb] ; reloc=osal_free_msg/type28
0x000023D0: mov       r0, #0 [0000a0e3]
0x000023D4: sub       sp, fp, #0x20 [20d04be2]
0x000023D8: ldm       sp, {r4, r5, r6, r7, r8, fp, sp, pc} [f0a99de8]
0x000023DC: andeq     r0, r0, r3, lsl r3 [13030000] ; reloc=(unnamed)/type2
0x000023E0: eorseq    r0, lr, sp, asr #2 [4d013e00]
~~~

- Function backup_osal_init at 0x4f74, size 168, ARM; matching literal load(s): 0x4f84 -> .text+0x5000.

~~~asm
0x00004F74: mov       ip, sp [0dc0a0e1]
0x00004F78: push      {r4, fp, ip, lr, pc} [10d82de9]
0x00004F7C: sub       fp, ip, #4 [04b04ce2]
0x00004F80: sub       sp, sp, #0xc [0cd04de2]
0x00004F84: ldr       r0, [pc, #0x74] [74009fe5]
0x00004F88: ldr       r1, [pc, #0x74] [74109fe5]
0x00004F8C: ldr       r2, [pc, #0x74] [74209fe5]
0x00004F90: mov       r3, r0 [0030a0e1]
0x00004F94: bl        #0x4f94 [feffffeb] ; reloc=osal_reg_sync_msg_queue_cb/type28
0x00004F98: subs      r4, r0, #0 [004050e2]
0x00004F9C: beq       #0x4fbc [0600000a]
0x00004FA0: mov       r2, #0 [0020a0e3]
0x00004FA4: mov       r0, #0x81 [8100a0e3]
0x00004FA8: str       r2, [sp] [00208de5]
0x00004FAC: mov       r3, r4 [0430a0e1]
0x00004FB0: str       r2, [sp, #4] [04208de5]
0x00004FB4: ldr       r1, [pc, #0x50] [50109fe5]
0x00004FB8: b         #0x4ff0 [0c0000ea]
0x00004FBC: ldr       r0, [pc, #0x4c] [4c009fe5]
0x00004FC0: ldr       r1, [pc, #0x4c] [4c109fe5]
0x00004FC4: mov       r3, r0 [0030a0e1]
0x00004FC8: ldr       r2, [pc, #0x48] [48209fe5]
0x00004FCC: bl        #0x4fcc [feffffeb] ; reloc=osal_reg_msg_queue_cb/type28
0x00004FD0: subs      r3, r0, #0 [003050e2]
0x00004FD4: moveq     r0, r3 [0300a001]
0x00004FD8: beq       #0x4ff8 [0600000a]
0x00004FDC: ldr       r1, [pc, #0x28] [28109fe5]
0x00004FE0: mov       r0, #0x81 [8100a0e3]
0x00004FE4: mov       r2, #1 [0120a0e3]
0x00004FE8: str       r4, [sp] [00408de5]
0x00004FEC: str       r4, [sp, #4] [04408de5]
0x00004FF0: bl        #0x4ff0 [feffffeb] ; reloc=backup_logrec/type28
0x00004FF4: mvn       r0, #0xf [0f00e0e3]
0x00004FF8: sub       sp, fp, #0x10 [10d04be2]
0x00004FFC: ldm       sp, {r4, fp, sp, pc} [10a89de8]
0x00005000: eorseq    r0, lr, sp, asr #2 [4d013e00]
0x00005004: andeq     r0, r0, r8, asr #1 [c8000000] ; reloc=(unnamed)/type2
0x00005008: andeq     r0, r0, r0 [00000000] ; reloc=func_cb_sync/type2
0x0000500C: andeq     r0, r0, r1, ror r5 [71050000] ; reloc=(unnamed)/type2
0x00005010: eorseq    r0, lr, r0, asr r1 [50013e00]
0x00005014: andeq     r0, r0, ip, asr #1 [cc000000] ; reloc=(unnamed)/type2
0x00005018: andeq     r0, r0, r0 [00000000] ; reloc=func_cb_async/type2
~~~

- Function backup_osal_exit at 0x501c, size 148, ARM; matching literal load(s): 0x5030 -> .text+0x50a4.

~~~asm
0x0000501C: mov       ip, sp [0dc0a0e1]
0x00005020: push      {fp, ip, lr, pc} [00d82de9]
0x00005024: sub       fp, ip, #4 [04b04ce2]
0x00005028: sub       sp, sp, #8 [08d04de2]
0x0000502C: ldr       r3, [pc, #0x6c] [6c309fe5]
0x00005030: ldr       r0, [pc, #0x6c] [6c009fe5]
0x00005034: ldr       r1, [r3] [001093e5]
0x00005038: bl        #0x5038 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x0000503C: subs      r3, r0, #0 [003050e2]
0x00005040: beq       #0x505c [0500000a]
0x00005044: mov       r2, #0 [0020a0e3]
0x00005048: mov       r0, #0x81 [8100a0e3]
0x0000504C: ldr       r1, [pc, #0x54] [54109fe5]
0x00005050: str       r2, [sp] [00208de5]
0x00005054: str       r2, [sp, #4] [04208de5]
0x00005058: bl        #0x5058 [feffffeb] ; reloc=backup_logrec/type28
0x0000505C: ldr       r3, [pc, #0x3c] [3c309fe5]
0x00005060: ldr       r0, [pc, #0x44] [44009fe5]
0x00005064: ldr       r1, [r3, #4] [041093e5]
0x00005068: bl        #0x5068 [feffffeb] ; reloc=osal_unreg_msg_queue_cb/type28
0x0000506C: subs      r3, r0, #0 [003050e2]
0x00005070: moveq     r0, r3 [0300a001]
0x00005074: beq       #0x5098 [0700000a]
0x00005078: mov       r2, #0 [0020a0e3]
0x0000507C: mov       r0, #0x81 [8100a0e3]
0x00005080: str       r2, [sp] [00208de5]
0x00005084: str       r2, [sp, #4] [04208de5]
0x00005088: add       r2, r2, #1 [012082e2]
0x0000508C: ldr       r1, [pc, #0x14] [14109fe5]
0x00005090: bl        #0x5090 [feffffeb] ; reloc=backup_logrec/type28
0x00005094: mvn       r0, #0xf [0f00e0e3]
0x00005098: sub       sp, fp, #0xc [0cd04be2]
0x0000509C: ldm       sp, {fp, sp, pc} [00a89de8]
0x000050A0: andeq     r0, r0, r8, asr #1 [c8000000] ; reloc=(unnamed)/type2
0x000050A4: eorseq    r0, lr, sp, asr #2 [4d013e00]
0x000050A8: andeq     r0, r0, r3, lsl #11 [83050000] ; reloc=(unnamed)/type2
0x000050AC: eorseq    r0, lr, r0, asr r1 [50013e00]
~~~

#### Relevant symbols

- Backup_bin_size: 0x8, size 4, section .bss, table .symtab.
- Backup_bin_start: 0x4, size 4, section .bss, table .symtab.
- Backup_debug: 0x10, size 4, section .bss, table .symtab.
- Backup_load: 0xc, size 4, section .bss, table .symtab.
- Backup_test: 0x14, size 4, section .bss, table .symtab.
- Backup_pri_file: 0xec, size 64, section .data, table .symtab.
- Backup_save: 0x16c, size 4, section .data, table .symtab.
- Backup_sec_file: 0x12c, size 64, section .data, table .symtab.
- udif_backup: 0x4c, size 100, section .data, table .symtab.
- backup_rwlock: 0x0, size 7168, section .data..cacheline_aligned, table .symtab.
- backup_exit: 0x0, size 72, section .exit.text, table .symtab.
- backup_init: 0x0, size 496, section .init.text, table .symtab.
- Backup_check: 0x1d30, size 20, section .text, table .symtab.
- Backup_get_attribute: 0xe70, size 88, section .text, table .symtab.
- Backup_get_datasize: 0xd20, size 72, section .text, table .symtab.
- Backup_get_datasize_multi: 0xd68, size 264, section .text, table .symtab.
- Backup_nread: 0xf20, size 92, section .text, table .symtab.
- Backup_nread_async: 0x2888, size 76, section .text, table .symtab.
- Backup_nread_multi: 0x1494, size 300, section .text, table .symtab.
- Backup_nread_multi_async: 0x2928, size 76, section .text, table .symtab.
- Backup_nread_setting_attr: 0x11ac, size 484, section .text, table .symtab.
- Backup_nread_setting_attr_async: 0x28d4, size 84, section .text, table .symtab.
- Backup_preserve: 0x1dcc, size 304, section .text, table .symtab.
- Backup_protect: 0x1d44, size 136, section .text, table .symtab.
- Backup_read: 0xec8, size 88, section .text, table .symtab.
- Backup_read_4Byte: 0xf7c, size 104, section .text, table .symtab.
- Backup_read_async: 0x2674, size 68, section .text, table .symtab.
- Backup_read_multi: 0x1390, size 260, section .text, table .symtab.
- Backup_read_multi_async: 0x2704, size 68, section .text, table .symtab.
- Backup_read_setting_attr: 0xfe4, size 456, section .text, table .symtab.
- Backup_read_setting_attr_async: 0x26b8, size 76, section .text, table .symtab.
- Backup_reg_cb: 0x2c30, size 280, section .text, table .symtab.
- Backup_reset: 0x1b74, size 184, section .text, table .symtab.
- Backup_reset_all: 0x1c7c, size 180, section .text, table .symtab.
- Backup_reset_subsystem: 0x1c2c, size 80, section .text, table .symtab.
- Backup_restore: 0x1efc, size 208, section .text, table .symtab.
- Backup_rewrite: 0x1fcc, size 252, section .text, table .symtab.
- Backup_sync_all: 0x1b1c, size 88, section .text, table .symtab.
- Backup_sync_subsystem: 0x1980, size 412, section .text, table .symtab.
- Backup_unreg_cb: 0x2d48, size 180, section .text, table .symtab.
- Backup_write: 0x15c0, size 24, section .text, table .symtab.
- Backup_write_async: 0x2748, size 76, section .text, table .symtab.
- Backup_write_multi: 0x1884, size 252, section .text, table .symtab.
- Backup_write_multi_async: 0x283c, size 76, section .text, table .symtab.
- Backup_write_setting_attr: 0x15ec, size 664, section .text, table .symtab.
- Backup_write_setting_attr_async: 0x27e8, size 84, section .text, table .symtab.
- Backup_write_vsize: 0x15d8, size 20, section .text, table .symtab.
- Backup_write_vsize_async: 0x2794, size 84, section .text, table .symtab.
- Data_GetBackupDataInfo: 0x3a30, size 28, section .text, table .symtab.
- ListBackupData: 0x38f0, size 152, section .text, table .symtab.
- backup_async_helper: 0x20c8, size 376, section .text, table .symtab.
- backup_async_msg: 0x23e4, size 656, section .text, table .symtab.
- backup_check_file_existence: 0x403c, size 116, section .text, table .symtab.
- backup_close: 0x14, size 20, section .text, table .symtab.
- backup_ioctl: 0x28, size 20, section .text, table .symtab.
- backup_logrec: 0x8994, size 656, section .text, table .symtab.
- backup_lseek: 0x64, size 24, section .text, table .symtab.
- backup_mmap: 0x7c, size 20, section .text, table .symtab.
- backup_open: 0x0, size 20, section .text, table .symtab.
- backup_osal_call_func: 0x50b0, size 1912, section .text, table .symtab.
- backup_osal_exit: 0x501c, size 148, section .text, table .symtab.
- backup_osal_init: 0x4f74, size 168, section .text, table .symtab.
- backup_probe: 0x90, size 20, section .text, table .symtab.
- backup_read: 0x3c, size 20, section .text, table .symtab.
- backup_resume: 0xcc, size 40, section .text, table .symtab.
- backup_senser_atonx: 0x5c98, size 132, section .text, table .symtab.
- backup_senser_cmd_read: 0x65b0, size 588, section .text, table .symtab.
- backup_senser_cmd_write: 0x67fc, size 684, section .text, table .symtab.
- backup_senser_dump_req_packet: 0x5d1c, size 428, section .text, table .symtab.
- backup_senser_dump_res_packet: 0x5ec8, size 348, section .text, table .symtab.
- backup_senser_exit: 0x5c3c, size 92, section .text, table .symtab.
- backup_senser_free: 0x6390, size 544, section .text, table .symtab.
- backup_senser_init: 0x5ba0, size 156, section .text, table .symtab.
- backup_senser_malloc: 0x60f0, size 672, section .text, table .symtab.
- backup_senser_set_error: 0x6024, size 48, section .text, table .symtab.
- backup_senser_set_finish_delete_data: 0x60bc, size 52, section .text, table .symtab.
- backup_senser_set_notify_address: 0x6054, size 52, section .text, table .symtab.
- backup_senser_set_process_end: 0x6088, size 52, section .text, table .symtab.
- backup_sharedcb_helper: 0x2974, size 468, section .text, table .symtab.
- backup_sharedcb_send_msg: 0x2b48, size 232, section .text, table .symtab.
- backup_shutdown: 0xa4, size 40, section .text, table .symtab.
- backup_suspend: 0xf4, size 304, section .text, table .symtab.
- backup_sync_msg: 0x2240, size 420, section .text, table .symtab.
- backup_write: 0x50, size 20, section .text, table .symtab.
- backupfile_create_preserve_fileneme: 0x3fb8, size 132, section .text, table .symtab.
- backupfile_get_file_datasize: 0x4440, size 120, section .text, table .symtab.
- backupfile_get_filename: 0x420c, size 84, section .text, table .symtab.
- backupfile_init: 0x44b8, size 224, section .text, table .symtab.
- backupfile_load: 0x4614, size 248, section .text, table .symtab.
- backupfile_load_file: 0x4260, size 460, section .text, table .symtab.
- backupfile_release_load_mem: 0x442c, size 20, section .text, table .symtab.
- backupfile_save: 0x4760, size 368, section .text, table .symtab.
- backupfile_save_ID1: 0x4bf8, size 544, section .text, table .symtab.
- backupfile_save_file: 0x48d0, size 808, section .text, table .symtab.
- backupfile_select_path: 0x41b0, size 92, section .text, table .symtab.
- backupfile_writeCmp_check: 0x470c, size 84, section .text, table .symtab.
- senser_cmd_backup_offset_access: 0x7d8c, size 884, section .text, table .symtab.
- osal_dynamic_id: 0x0, size 0, section SHN_UNDEF, table .symtab.
- osal_free_msg: 0x0, size 0, section SHN_UNDEF, table .symtab.
- osal_rcv_msg_tmo: 0x0, size 0, section SHN_UNDEF, table .symtab.

#### Undefined message/OSAL-related symbols

- osal_dynamic_id (table .symtab, type STT_NOTYPE).
- osal_free_msg (table .symtab, type STT_NOTYPE).
- osal_rcv_msg_tmo (table .symtab, type STT_NOTYPE).
- osal_reg_msg_queue_cb (table .symtab, type STT_NOTYPE).
- osal_reg_sync_msg_queue_cb (table .symtab, type STT_NOTYPE).
- osal_snd_msg (table .symtab, type STT_NOTYPE).
- osal_snd_sync_direct (table .symtab, type STT_NOTYPE).
- osal_snd_sync_msg (table .symtab, type STT_NOTYPE).
- osal_unreg_msg_queue_cb (table .symtab, type STT_NOTYPE).
- osal_valloc_msg_wait (table .symtab, type STT_NOTYPE).

### osal_uipc.ko

- File: nflasha15_unpacked_unpacked\kmod\osal_uipc.ko; 38236 bytes; SHA-256 9705e06f4a97bde56a93d27ae34a739d531f3020ed90cc8dcddcfb48ca9da3b9.

#### osal_valloc_msg_wait at 0x340c (252 bytes, ARM)

~~~asm
0x0000340C: mov       ip, sp [0dc0a0e1]
0x00003410: push      {r4, r5, r6, r7, r8, sl, fp, ip, lr, pc} [f0dd2de9]
0x00003414: sub       fp, ip, #4 [04b04ce2]
0x00003418: mov       r8, r3 [0380a0e1]
0x0000341C: ands      r3, r0, #0x8000 [023910e2]
0x00003420: mov       r5, r0 [0050a0e1]
0x00003424: mov       sl, r1 [01a0a0e1]
0x00003428: mov       r7, r2 [0270a0e1]
0x0000342C: uxth      r6, r0 [7060ffe6]
0x00003430: bne       #0x34f4 [2f00001a]
0x00003434: cmp       r2, #0x800 [020b52e3]
0x00003438: bgt       #0x34f4 [2d0000ca]
0x0000343C: mov       r0, r6 [0600a0e1]
0x00003440: bl        #0x2db0 [5afeffeb]
0x00003444: ldr       r3, [pc, #0xb4] [b4309fe5]
0x00003448: cmp       r0, r3 [030050e1]
0x0000344C: mov       r4, r0 [0040a0e1]
0x00003450: bne       #0x34f8 [2800001a]
0x00003454: mov       r0, r6 [0600a0e1]
0x00003458: bl        #0x2234 [75fbffeb]
0x0000345C: cmp       r0, #0 [000050e3]
0x00003460: bne       #0x3474 [0300001a]
0x00003464: mov       r0, r6 [0600a0e1]
0x00003468: bl        #0x23cc [d7fbffeb]
0x0000346C: cmp       r0, #0 [000050e3]
0x00003470: beq       #0x349c [0900000a]
0x00003474: ldrb      r3, [r0, #4] [0430d0e5]
0x00003478: tst       r3, #8 [080013e3]
0x0000347C: bne       #0x349c [0600001a]
0x00003480: ldr       r3, [r0, #0x1c] [1c3090e5]
0x00003484: cmp       r3, #0 [000053e3]
0x00003488: beq       #0x349c [0300000a]
0x0000348C: ubfx      r3, r5, #0x10, #0xf [5538eee7]
0x00003490: cmp       r3, #0x3e [3e0053e3]
0x00003494: cmpne     r3, #0x8f [8f005313]
0x00003498: beq       #0x34a4 [0100000a]
0x0000349C: mov       r0, r5 [0500a0e1]
0x000034A0: bl        #0x34a0 [feffffeb] ; reloc=uipc_oom/type28
0x000034A4: cmp       r8, #0 [000058e3]
0x000034A8: beq       #0x34d0 [0800000a]
0x000034AC: mov       r3, r8 [0830a0e1]
0x000034B0: mov       r0, r6 [0600a0e1]
0x000034B4: mov       r1, sl [0a10a0e1]
0x000034B8: mov       r2, r7 [0720a0e1]
0x000034BC: bl        #0x2db0 [3bfeffeb]
0x000034C0: ldr       r3, [pc, #0x38] [38309fe5]
0x000034C4: cmp       r0, r3 [030050e1]
0x000034C8: movne     r4, r0 [0040a011]
0x000034CC: bne       #0x34f8 [0900001a]
0x000034D0: mov       r2, sp [0d20a0e1]
0x000034D4: bic       r3, r2, #0x1fc0 [7f3dc2e3]
0x000034D8: bic       r3, r3, #0x3f [3f30c3e3]
0x000034DC: ldr       r3, [r3, #0xc] [0c3093e5]
0x000034E0: ldr       r3, [r3, #8] [083093e5]
0x000034E4: ldr       r3, [r3] [003093e5]
0x000034E8: tst       r3, #1 [010013e3]
0x000034EC: mvnne     r4, #0x3fc [ff4fe013]
0x000034F0: b         #0x34f8 [000000ea]
0x000034F4: ldr       r4, [pc, #8] [08409fe5]
0x000034F8: mov       r0, r4 [0400a0e1]
0x000034FC: ldm       sp, {r4, r5, r6, r7, r8, sl, fp, sp, pc} [f0ad9de8]
~~~

Calls:
- 0x3440 -> 0x2db0 (no matching relocation).
- 0x3458 -> 0x2234 (no matching relocation).
- 0x3468 -> 0x23cc (no matching relocation).
- 0x34a0 -> 0x34a0 (uipc_oom/type28).
- 0x34bc -> 0x2db0 (no matching relocation).

#### osal_snd_sync_msg at 0x3b8c (28 bytes, ARM)

~~~asm
0x00003B8C: mov       ip, sp [0dc0a0e1]
0x00003B90: push      {fp, ip, lr, pc} [00d82de9]
0x00003B94: sub       fp, ip, #4 [04b04ce2]
0x00003B98: mov       r2, #0 [0020a0e3]
0x00003B9C: mov       r3, r2 [0230a0e1]
0x00003BA0: bl        #0x3ba0 [feffffeb] ; reloc=__osal_snd_sync_msg/type28
0x00003BA4: ldm       sp, {fp, sp, pc} [00a89de8]
~~~

Calls:
- 0x3ba0 -> 0x3ba0 (__osal_snd_sync_msg/type28).

#### osal_free_msg at 0x3508 (240 bytes, ARM)

~~~asm
0x00003508: mov       ip, sp [0dc0a0e1]
0x0000350C: push      {r4, r5, fp, ip, lr, pc} [30d82de9]
0x00003510: sub       fp, ip, #4 [04b04ce2]
0x00003514: mov       r3, r0 [0030a0e1]
0x00003518: mov       r5, r1 [0150a0e1]
0x0000351C: tst       r3, #0x8000 [020913e3]
0x00003520: uxth      r0, r0 [7000ffe6]
0x00003524: bne       #0x35e0 [2d00001a]
0x00003528: cmp       r1, #0 [000051e3]
0x0000352C: beq       #0x35e0 [2b00000a]
0x00003530: bl        #0x2234 [3ffbffeb]
0x00003534: subs      r3, r0, #0 [003050e2]
0x00003538: beq       #0x35e0 [2800000a]
0x0000353C: sub       r1, r5, #0xc [0c1045e2]
0x00003540: add       ip, r1, #6 [06c081e2]
0x00003544: ldrexh    r2, [ip] [9f2ffce1]
0x00003548: sub       r2, r2, #1 [012042e2]
0x0000354C: uxth      r2, r2 [7220ffe6]
0x00003550: strexh    r0, r2, [ip] [920fece1]
0x00003554: cmp       r0, #0 [000050e3]
0x00003558: bne       #0x3540 [f8ffff1a]
0x0000355C: cmp       r2, #0 [000052e3]
0x00003560: ldmne     sp, {r4, r5, fp, sp, pc} [30a89d18]
0x00003564: cmp       r1, #0 [000051e3]
0x00003568: beq       #0x35e8 [1e00000a]
0x0000356C: add       r2, r3, #6 [062083e2]
0x00003570: ldrexh    ip, [r2] [9fcff2e1]
0x00003574: sxth      ip, ip [7cc0bfe6]
0x00003578: sub       ip, ip, #1 [01c04ce2]
0x0000357C: strexh    r0, ip, [r2] [9c0fe2e1]
0x00003580: cmp       r0, #0 [000050e3]
0x00003584: bne       #0x356c [f8ffff1a]
0x00003588: ldrb      r2, [r3, #4] [0420d3e5]
0x0000358C: ldrb      r4, [r5, #-8] [084055e5]
0x00003590: tst       r2, #8 [080012e3]
0x00003594: bne       #0x35b4 [0600001a]
0x00003598: ldr       r0, [r3, #0x1c] [1c0093e5]
0x0000359C: cmp       r0, #0 [000050e3]
0x000035A0: beq       #0x35b4 [0300000a]
0x000035A4: cmp       r4, #0 [000054e3]
0x000035A8: moveq     r2, #0x20 [2020a003]
0x000035AC: bne       #0x35c0 [0300001a]
0x000035B0: b         #0x35c4 [030000ea]
0x000035B4: cmp       r4, #0 [000054e3]
0x000035B8: beq       #0x35d0 [0400000a]
0x000035BC: ldr       r0, [pc, #0x2c] [2c009fe5]
0x000035C0: lsl       r2, r4, #5 [8422a0e1]
0x000035C4: bl        #0x35c4 [feffffeb] ; reloc=vpool_free/type28
0x000035C8: mov       r0, #0 [0000a0e3]
0x000035CC: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x000035D0: mov       r0, r1 [0100a0e1]
0x000035D4: bl        #0x35d4 [feffffeb] ; reloc=free_fblock/type28
0x000035D8: mov       r0, r4 [0400a0e1]
0x000035DC: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x000035E0: ldr       r0, [pc, #0xc] [0c009fe5]
0x000035E4: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x000035E8: mov       r0, r1 [0100a0e1]
0x000035EC: ldm       sp, {r4, r5, fp, sp, pc} [30a89de8]
0x000035F0: andeq     r0, r0, r0 [00000000] ; reloc=vpool/type2
~~~

Calls:
- 0x3530 -> 0x2234 (no matching relocation).
- 0x35c4 -> 0x35c4 (vpool_free/type28).
- 0x35d4 -> 0x35d4 (free_fblock/type28).

### Interpretation limits

- A raw byte hit in .text may be a literal-pool word rather than an instruction.
- A decoded PC-relative load to the hit confirms a code reference, not a live message dispatch.
- Function symbols and relocation records are static evidence; dynamic module registration and runtime call reachability remain unproven.
- No autofocus algorithm or performance effect is inferred.
