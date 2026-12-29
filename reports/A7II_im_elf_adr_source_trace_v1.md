# A7 / A7 II AV-CAM address argument and LIRO adr parameter

Read-only ARM ELF/EHABI trace. Relocations were inspected but not applied.

Tool SHA-256: 4205d7aa7aa7d8de52158f7271aa85ff990a31145a6e3b8c56c894f23499ac40.

## A7

### im.elf

- SHA-256: 1878e474c04fea3599657e60e67b12ac529195d74244a50884d7f6a5ff179a7d.
- Format call: 0xb3f0 -> PLT 0x909c
- Exact PLT relocation matches: [{"symbol": "close", "relocation_index": 36, "header_size": 44, "entry_stride": 16, "got_address": "0x151e0"}, {"symbol": "snprintf", "relocation_index": 48, "header_size": 44, "entry_stride": 12, "got_address": "0x15210"}, {"symbol": "strncmp", "relocation_index": 49, "header_size": 32, "entry_stride": 12, "got_address": "0x15214"}, {"symbol": "syscall", "relocation_index": 50, "header_size": 20, "entry_stride": 12, "got_address": "0x15218"}]
- Caller EHABI range: 0xb368..0xb430

#### Instructions accessing r7 + 0x404
~~~asm
0x0000B3A2: ldr.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B3BA: str.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B3D4: ldr.w     r2, [r7, #0x404] ; R7 OFFSETS 0x404
~~~

#### Nearby frame accesses
~~~asm
0x0000B3A2: ldr.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B3BA: str.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B3D4: ldr.w     r2, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B3FC: strb.w    r3, [r7, #0x403] ; R7 OFFSETS 0x403
~~~

#### Complete containing function
~~~asm
0x0000B368: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x0000B36C: sub.w     sp, sp, #0x410
0x0000B370: sub       sp, #0xc
0x0000B372: mov       r5, r0
0x0000B374: add       r7, sp, #0x10
0x0000B376: add.w     r8, r7, #0x408
0x0000B37A: adds      r0, r7, #4
0x0000B37C: mov       r6, r1
0x0000B37E: mov       r4, r2
0x0000B380: movs      r1, #0
0x0000B382: mov.w     r2, #0x400
0x0000B386: blx       #0x8ef8 ; CALL 0x8ef8
0x0000B38A: movs      r3, #0
0x0000B38C: ldr       r0, [pc, #0x84]
0x0000B38E: str       r3, [r8, #-0x4]!
0x0000B392: mov       r1, r8
0x0000B394: blx       #0x8e80 ; CALL 0x8e80
0x0000B398: cmp       r0, #0
0x0000B39A: bge       #0xb3a2
0x0000B39C: mov.w     r3, #-0x40000000
0x0000B3A0: b         #0xb3ba
0x0000B3A2: ldr.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B3A6: cmp.w     r3, #-1
0x0000B3AA: bne       #0xb3be
0x0000B3AC: ldr       r0, [pc, #0x68]
0x0000B3AE: mov       r1, r8
0x0000B3B0: blx       #0x8e80 ; CALL 0x8e80
0x0000B3B4: cmp       r0, #0
0x0000B3B6: bge       #0xb3be
0x0000B3B8: ldr       r3, [pc, #0x60]
0x0000B3BA: str.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B3BE: bl        #0xad50 ; CALL 0xad50
0x0000B3C2: ldr.w     r8, [pc, #0x68]
0x0000B3C6: ldr       r3, [pc, #0x58]
0x0000B3C8: cmp       r0, #0
0x0000B3CA: ite       eq
0x0000B3CC: moveq     sb, r8
0x0000B3CE: movne     sb, r3
0x0000B3D0: bl        #0xad3c ; CALL 0xad3c
0x0000B3D4: ldr.w     r2, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B3D8: mov.w     r1, #0x400
0x0000B3DC: ldr       r3, [pc, #0x44]
0x0000B3DE: stm.w     sp, {r2, sb}
0x0000B3E2: ldr       r2, [pc, #0x44]
0x0000B3E4: cmp       r0, #0
0x0000B3E6: it        eq
0x0000B3E8: moveq     r3, r8
0x0000B3EA: adds      r0, r7, #4
0x0000B3EC: str       r3, [sp, #8]
0x0000B3EE: mov       r3, r6
0x0000B3F0: blx       #0x909c ; CALL 0x909c
0x0000B3F4: mov       r0, r5
0x0000B3F6: adds      r1, r7, #4
0x0000B3F8: mov       r2, r4
0x0000B3FA: movs      r3, #0
0x0000B3FC: strb.w    r3, [r7, #0x403] ; R7 OFFSETS 0x403
0x0000B400: bl        #0xb2d0 ; CALL 0xb2d0
0x0000B404: add.w     r7, r7, #0xc
0x0000B408: add.w     r7, r7, #0x400
0x0000B40C: mov       sp, r7
0x0000B40E: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x0000B412: nop
0x0000B414: lsls      r4, r7, #1
0x0000B416: lsls      r2, r7, #3
0x0000B418: lsls      r6, r6, #1
0x0000B41A: lsls      r2, r7, #3
0x0000B41C: movs      r0, r0
0x0000B41E: stm       r2!, {r4, r5, r6, r7}
0x0000B420: stm       r3!, {r0, r1, r3, r5, r7}
0x0000B422: movs      r0, r0
0x0000B424: stm       r3!, {r0, r1, r4, r5, r7}
0x0000B426: movs      r0, r0
0x0000B428: stm       r3!, {r3, r4, r6, r7}
0x0000B42A: movs      r0, r0
0x0000B42C: stm       r6!, {r3, r4, r5}
0x0000B42E: movs      r0, r0
~~~

- Post-format call: 0xb400 -> 0xb2d0
- Wrapper EHABI range: 0xb2d0..0xb368
#### Wrapper calls
- 0xb2e6 -> 0xadfc; PLT matches: []
- 0xb2f0 -> 0x8e44; PLT matches: [{"symbol": "open", "relocation_index": 0, "header_size": 20, "entry_stride": 12, "got_address": "0x15150"}, {"symbol": "open", "relocation_index": 0, "header_size": 20, "entry_stride": 16, "got_address": "0x15150"}]
- 0xb2fc -> 0xbef4; PLT matches: []
- 0xb310 -> 0x8e50; PLT matches: [{"symbol": "open", "relocation_index": 0, "header_size": 32, "entry_stride": 12, "got_address": "0x15150"}, {"symbol": "open", "relocation_index": 0, "header_size": 32, "entry_stride": 16, "got_address": "0x15150"}, {"symbol": "mmap", "relocation_index": 1, "header_size": 20, "entry_stride": 12, "got_address": "0x15154"}]
- 0xb324 -> 0x90b8; PLT matches: [{"symbol": "syscall", "relocation_index": 50, "header_size": 48, "entry_stride": 12, "got_address": "0x15218"}]
- 0xb32e -> 0x9080; PLT matches: [{"symbol": "osal_create_waitable_thread", "relocation_index": 34, "header_size": 48, "entry_stride": 16, "got_address": "0x151d8"}, {"symbol": "putenv", "relocation_index": 35, "header_size": 32, "entry_stride": 16, "got_address": "0x151dc"}, {"symbol": "osal_dynamic_id", "relocation_index": 45, "header_size": 52, "entry_stride": 12, "got_address": "0x15204"}]
- 0xb340 -> 0x9008; PLT matches: [{"symbol": "putenv", "relocation_index": 35, "header_size": 52, "entry_stride": 12, "got_address": "0x151dc"}]
- 0xb352 -> 0xadfc; PLT matches: []

#### Complete wrapper
~~~asm
0x0000B2D0: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x0000B2D4: mov       r4, r0
0x0000B2D6: sub       sp, #0x60
0x0000B2D8: movs      r0, #0
0x0000B2DA: mov       r3, r4
0x0000B2DC: add       r7, sp, #8
0x0000B2DE: mov       r8, r1
0x0000B2E0: mov       sl, r2
0x0000B2E2: ldr       r1, [pc, #0x80]
0x0000B2E4: mov       r2, r0
0x0000B2E6: bl        #0xadfc ; CALL 0xadfc
0x0000B2EA: movs      r1, #0
0x0000B2EC: mov       r0, r4
0x0000B2EE: mov       r2, r1
0x0000B2F0: blx       #0x8e44 ; CALL 0x8e44
0x0000B2F4: subs.w    sb, r0, #0
0x0000B2F8: blt       #0xb346
0x0000B2FA: mov       r1, r7
0x0000B2FC: bl        #0xbef4 ; CALL 0xbef4
0x0000B300: ldr       r5, [r7, #0x2c] ; R7 OFFSETS 0x2c
0x0000B302: movs      r2, #1
0x0000B304: movs      r0, #0
0x0000B306: mov       r1, r5
0x0000B308: mov       r3, r2
0x0000B30A: str.w     sb, [sp]
0x0000B30E: str       r0, [sp, #4]
0x0000B310: blx       #0x8e50 ; CALL 0x8e50
0x0000B314: cmp.w     r0, #-1
0x0000B318: mov       r6, r0
0x0000B31A: beq       #0xb33a
0x0000B31C: mov       r3, r8
0x0000B31E: mov       r1, r6
0x0000B320: mov       r2, r5
0x0000B322: movs      r0, #0x80
0x0000B324: blx       #0x90b8 ; CALL 0x90b8
0x0000B328: mov       r1, r5
0x0000B32A: mov       r8, r0
0x0000B32C: mov       r0, r6
0x0000B32E: blx       #0x9080 ; CALL 0x9080
0x0000B332: movs      r3, #1
0x0000B334: str.w     r3, [sl]
0x0000B338: b         #0xb33e
0x0000B33A: mvn       r8, #1
0x0000B33E: mov       r0, sb
0x0000B340: blx       #0x9008 ; CALL 0x9008
0x0000B344: b         #0xb34a
0x0000B346: mov.w     r8, #-1
0x0000B34A: movs      r0, #1
0x0000B34C: ldr       r1, [pc, #0x14]
0x0000B34E: movs      r2, #0
0x0000B350: mov       r3, r4
0x0000B352: bl        #0xadfc ; CALL 0xadfc
0x0000B356: mov       r0, r8
0x0000B358: add.w     r7, r7, #0x58
0x0000B35C: mov       sp, r7
0x0000B35E: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x0000B362: nop
0x0000B364: stm       r3!, {r3, r5, r7}
0x0000B366: movs      r0, r0
~~~

### liro.ko

- SHA-256: 7846c11c02d81397284abe6822d00749c45797a3abbb04369004a4b041016a1d.

#### Module parameter descriptors
- liro_resume_async: ops=param_ops_int; arg=.bss+0x0; addend=0x64
- resume_cpu: ops=param_ops_int; arg=.data+0x0; addend=0x0
- alba: ops=param_ops_int; arg=.bss+0x0; addend=0x6c
- debug: ops=param_ops_int; arg=.bss+0x24; addend=0x0
- delay: ops=param_ops_int; arg=.bss+0x0; addend=0x68
- load: ops=param_ops_int; arg=.bss+0x0; addend=0x98
- fn: ops=param_ops_string; arg=.rodata+0x0; addend=0x44
- adr: ops=param_ops_uint; arg=.bss+0x0; addend=0x2c

#### LIRO init references to BSS
- .init.text+0x118 -> .bss+0x0 (R_ARM_2)
- .init.text+0x47c -> .bss+0x0 (R_ARM_2)
- .init.text+0x534 -> .bss+0x0 (R_ARM_2)
- .init.text+0x710 -> .bss+0x130 (R_ARM_2)
- .init.text+0x74c -> .bss+0x140 (R_ARM_2)

#### liro_init
~~~asm
0x00000000: mov       ip, sp
0x00000004: push      {r4, r5, fp, ip, lr, pc}
0x00000008: sub       fp, ip, #4
0x0000000C: sub       sp, sp, #0x30
0x00000010: ldr       r4, [pc, #0x100]
0x00000014: ldr       r0, [pc, #0x100]
0x00000018: bl        #0x18
0x0000001C: ldr       r1, [pc, #0xfc]
0x00000020: ldr       r2, [pc, #0xfc]
0x00000024: ldr       r0, [pc, #0xfc]
0x00000028: bl        #0x28
0x0000002C: ldr       r3, [r4, #0x68]
0x00000030: ldr       r0, [pc, #0xf4]
0x00000034: ldr       r1, [r4, #0x2c]
0x00000038: ldr       r2, [r4, #0x24]
0x0000003C: bl        #0x3c
0x00000040: ldr       r3, [r4, #0x6c]
0x00000044: cmp       r3, #0
0x00000048: beq       #0x54
0x0000004C: ldr       r0, [pc, #0xdc]
0x00000050: bl        #0x50
0x00000054: ldr       r0, [pc, #0xd8]
0x00000058: bl        #0x58
0x0000005C: ldr       r5, [pc, #0xb4]
0x00000060: bl        #0x60
0x00000064: bl        #0x64
0x00000068: ldr       r1, [r4, #0x2c]
0x0000006C: cmp       r1, #0
0x00000070: ldreq     r0, [pc, #0xc0]
0x00000074: beq       #0x108
0x00000078: sub       r4, fp, #0x14
0x0000007C: add       r1, r1, #0xc0000000
0x00000080: ldr       r0, [pc, #0xb4]
0x00000084: str       r1, [r5, #0x2c]
0x00000088: bl        #0x88
0x0000008C: mov       r3, #0
0x00000090: add       r1, r5, #0x64
0x00000094: str       r3, [r4, #-0x28]!
0x00000098: add       r0, r4, #4
0x0000009C: bl        #0x9c
0x000000A0: ldr       r3, [pc, #0x78]
0x000000A4: ldr       r0, [pc, #0x94]
0x000000A8: mov       r1, r4
0x000000AC: mvn       r2, #0
0x000000B0: str       r3, [sp]
0x000000B4: ldr       r3, [pc, #0x88]
0x000000B8: bl        #0xb8
0x000000BC: cmn       r0, #0x1000
0x000000C0: mov       r5, r0
0x000000C4: ldrhi     r0, [pc, #0x7c]
0x000000C8: bhi       #0x108
0x000000CC: mov       r1, #5
0x000000D0: bl        #0xd0
0x000000D4: mov       r0, r5
0x000000D8: bl        #0xd8
0x000000DC: mov       r0, r4
0x000000E0: bl        #0xe0
0x000000E4: ldr       r0, [pc, #0x60]
0x000000E8: bl        #0xe8
0x000000EC: ldr       r0, [pc, #0x5c]
0x000000F0: bl        #0xf0
0x000000F4: cmp       r0, #0
0x000000F8: ldrne     r3, [pc, #0x54]
0x000000FC: strne     r3, [r0, #0x24]
0x00000100: bne       #0x10c
0x00000104: ldr       r0, [pc, #0x4c]
0x00000108: bl        #0x108
0x0000010C: mov       r0, #0
0x00000110: sub       sp, fp, #0x14
0x00000114: ldm       sp, {r4, r5, fp, sp, pc}
0x00000118: andeq     r0, r0, r0
0x0000011C: andeq     r0, r0, r8, lsl #5
0x00000120: andeq     r0, r0, r4, asr #5
0x00000124: andeq     r0, r0, sb, asr #5
0x00000128: strheq    r0, [r0], -r2
0x0000012C: ldrdeq    r0, r1, [r0], -r3
0x00000130: strdeq    r0, r1, [r0], -r8
0x00000134: andeq     r0, r0, r5, lsl #6
0x00000138: andeq     r0, r0, r5, lsl r3
0x0000013C: andeq     r0, r0, r3, asr #6
0x00000140: andeq     r0, r0, r0
0x00000144: andeq     r0, r0, r5, asr r3
0x00000148: andeq     r0, r0, sp, asr r3
0x0000014C: andeq     r0, r0, fp, ror r3
0x00000150: andeq     r0, r0, r1, lsl #5
0x00000154: andeq     r0, r0, r4
0x00000158: andeq     r0, r0, sb, lsl #7
~~~

## A7 II

### im.elf

- SHA-256: 33d629a30d02d5d3cc93ccd7efdabb6e68f39cda494d6f5765d043aa1ef295ff.
- Format call: 0xb520 -> PLT 0x9160
- Exact PLT relocation matches: [{"symbol": "close", "relocation_index": 36, "header_size": 44, "entry_stride": 16, "got_address": "0x151e8"}, {"symbol": "snprintf", "relocation_index": 48, "header_size": 44, "entry_stride": 12, "got_address": "0x15218"}, {"symbol": "strncmp", "relocation_index": 49, "header_size": 32, "entry_stride": 12, "got_address": "0x1521c"}, {"symbol": "jemalloc_show_simple_stat", "relocation_index": 50, "header_size": 20, "entry_stride": 12, "got_address": "0x15220"}]
- Caller EHABI range: 0xb498..0xb560

#### Instructions accessing r7 + 0x404
~~~asm
0x0000B4D2: ldr.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B4EA: str.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B504: ldr.w     r2, [r7, #0x404] ; R7 OFFSETS 0x404
~~~

#### Nearby frame accesses
~~~asm
0x0000B4D2: ldr.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B4EA: str.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B504: ldr.w     r2, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B52C: strb.w    r3, [r7, #0x403] ; R7 OFFSETS 0x403
~~~

#### Complete containing function
~~~asm
0x0000B498: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x0000B49C: sub.w     sp, sp, #0x410
0x0000B4A0: sub       sp, #0xc
0x0000B4A2: mov       r5, r0
0x0000B4A4: add       r7, sp, #0x10
0x0000B4A6: add.w     r8, r7, #0x408
0x0000B4AA: adds      r0, r7, #4
0x0000B4AC: mov       r6, r1
0x0000B4AE: mov       r4, r2
0x0000B4B0: movs      r1, #0
0x0000B4B2: mov.w     r2, #0x400
0x0000B4B6: blx       #0x8fbc ; CALL 0x8fbc
0x0000B4BA: movs      r3, #0
0x0000B4BC: ldr       r0, [pc, #0x84]
0x0000B4BE: str       r3, [r8, #-0x4]!
0x0000B4C2: mov       r1, r8
0x0000B4C4: blx       #0x8f44 ; CALL 0x8f44
0x0000B4C8: cmp       r0, #0
0x0000B4CA: bge       #0xb4d2
0x0000B4CC: mov.w     r3, #-0x40000000
0x0000B4D0: b         #0xb4ea
0x0000B4D2: ldr.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B4D6: cmp.w     r3, #-1
0x0000B4DA: bne       #0xb4ee
0x0000B4DC: ldr       r0, [pc, #0x68]
0x0000B4DE: mov       r1, r8
0x0000B4E0: blx       #0x8f44 ; CALL 0x8f44
0x0000B4E4: cmp       r0, #0
0x0000B4E6: bge       #0xb4ee
0x0000B4E8: ldr       r3, [pc, #0x60]
0x0000B4EA: str.w     r3, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B4EE: bl        #0xae80 ; CALL 0xae80
0x0000B4F2: ldr.w     r8, [pc, #0x68]
0x0000B4F6: ldr       r3, [pc, #0x58]
0x0000B4F8: cmp       r0, #0
0x0000B4FA: ite       eq
0x0000B4FC: moveq     sb, r8
0x0000B4FE: movne     sb, r3
0x0000B500: bl        #0xae6c ; CALL 0xae6c
0x0000B504: ldr.w     r2, [r7, #0x404] ; R7 OFFSETS 0x404
0x0000B508: mov.w     r1, #0x400
0x0000B50C: ldr       r3, [pc, #0x44]
0x0000B50E: stm.w     sp, {r2, sb}
0x0000B512: ldr       r2, [pc, #0x44]
0x0000B514: cmp       r0, #0
0x0000B516: it        eq
0x0000B518: moveq     r3, r8
0x0000B51A: adds      r0, r7, #4
0x0000B51C: str       r3, [sp, #8]
0x0000B51E: mov       r3, r6
0x0000B520: blx       #0x9160 ; CALL 0x9160
0x0000B524: mov       r0, r5
0x0000B526: adds      r1, r7, #4
0x0000B528: mov       r2, r4
0x0000B52A: movs      r3, #0
0x0000B52C: strb.w    r3, [r7, #0x403] ; R7 OFFSETS 0x403
0x0000B530: bl        #0xb400 ; CALL 0xb400
0x0000B534: add.w     r7, r7, #0xc
0x0000B538: add.w     r7, r7, #0x400
0x0000B53C: mov       sp, r7
0x0000B53E: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x0000B542: nop
0x0000B544: lsls      r4, r7, #1
0x0000B546: lsls      r2, r7, #3
0x0000B548: lsls      r6, r6, #1
0x0000B54A: lsls      r2, r7, #3
0x0000B54C: movs      r0, r0
0x0000B54E: stm       r2!, {r4, r5, r6, r7}
0x0000B550: stm       r4!, {r0, r1, r2, r3, r4, r6, r7}
0x0000B552: movs      r0, r0
0x0000B554: stm       r4!, {r0, r1, r2, r5, r6, r7}
0x0000B556: movs      r0, r0
0x0000B558: stm       r5!, {r2, r3}
0x0000B55A: movs      r0, r0
0x0000B55C: stm       r7!, {r2, r3, r5, r6}
0x0000B55E: movs      r0, r0
~~~

- Post-format call: 0xb530 -> 0xb400
- Wrapper EHABI range: 0xb400..0xb498
#### Wrapper calls
- 0xb416 -> 0xaf2c; PLT matches: []
- 0xb420 -> 0x8f08; PLT matches: [{"symbol": "open", "relocation_index": 0, "header_size": 20, "entry_stride": 12, "got_address": "0x15158"}, {"symbol": "open", "relocation_index": 0, "header_size": 20, "entry_stride": 16, "got_address": "0x15158"}]
- 0xb42c -> 0xc024; PLT matches: []
- 0xb440 -> 0x8f14; PLT matches: [{"symbol": "open", "relocation_index": 0, "header_size": 32, "entry_stride": 12, "got_address": "0x15158"}, {"symbol": "open", "relocation_index": 0, "header_size": 32, "entry_stride": 16, "got_address": "0x15158"}, {"symbol": "mmap", "relocation_index": 1, "header_size": 20, "entry_stride": 12, "got_address": "0x1515c"}]
- 0xb454 -> 0x9188; PLT matches: [{"symbol": "osal_wai_sem_tmo", "relocation_index": 38, "header_size": 52, "entry_stride": 16, "got_address": "0x151f0"}, {"symbol": "dlerror", "relocation_index": 40, "header_size": 20, "entry_stride": 16, "got_address": "0x151f8"}, {"symbol": "syscall", "relocation_index": 51, "header_size": 48, "entry_stride": 12, "got_address": "0x15224"}]
- 0xb45e -> 0x9144; PLT matches: [{"symbol": "osal_create_waitable_thread", "relocation_index": 34, "header_size": 48, "entry_stride": 16, "got_address": "0x151e0"}, {"symbol": "putenv", "relocation_index": 35, "header_size": 32, "entry_stride": 16, "got_address": "0x151e4"}, {"symbol": "osal_dynamic_id", "relocation_index": 45, "header_size": 52, "entry_stride": 12, "got_address": "0x1520c"}]
- 0xb470 -> 0x90cc; PLT matches: [{"symbol": "putenv", "relocation_index": 35, "header_size": 52, "entry_stride": 12, "got_address": "0x151e4"}]
- 0xb482 -> 0xaf2c; PLT matches: []

#### Complete wrapper
~~~asm
0x0000B400: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x0000B404: mov       r4, r0
0x0000B406: sub       sp, #0x60
0x0000B408: movs      r0, #0
0x0000B40A: mov       r3, r4
0x0000B40C: add       r7, sp, #8
0x0000B40E: mov       r8, r1
0x0000B410: mov       sl, r2
0x0000B412: ldr       r1, [pc, #0x80]
0x0000B414: mov       r2, r0
0x0000B416: bl        #0xaf2c ; CALL 0xaf2c
0x0000B41A: movs      r1, #0
0x0000B41C: mov       r0, r4
0x0000B41E: mov       r2, r1
0x0000B420: blx       #0x8f08 ; CALL 0x8f08
0x0000B424: subs.w    sb, r0, #0
0x0000B428: blt       #0xb476
0x0000B42A: mov       r1, r7
0x0000B42C: bl        #0xc024 ; CALL 0xc024
0x0000B430: ldr       r5, [r7, #0x2c] ; R7 OFFSETS 0x2c
0x0000B432: movs      r2, #1
0x0000B434: movs      r0, #0
0x0000B436: mov       r1, r5
0x0000B438: mov       r3, r2
0x0000B43A: str.w     sb, [sp]
0x0000B43E: str       r0, [sp, #4]
0x0000B440: blx       #0x8f14 ; CALL 0x8f14
0x0000B444: cmp.w     r0, #-1
0x0000B448: mov       r6, r0
0x0000B44A: beq       #0xb46a
0x0000B44C: mov       r3, r8
0x0000B44E: mov       r1, r6
0x0000B450: mov       r2, r5
0x0000B452: movs      r0, #0x80
0x0000B454: blx       #0x9188 ; CALL 0x9188
0x0000B458: mov       r1, r5
0x0000B45A: mov       r8, r0
0x0000B45C: mov       r0, r6
0x0000B45E: blx       #0x9144 ; CALL 0x9144
0x0000B462: movs      r3, #1
0x0000B464: str.w     r3, [sl]
0x0000B468: b         #0xb46e
0x0000B46A: mvn       r8, #1
0x0000B46E: mov       r0, sb
0x0000B470: blx       #0x90cc ; CALL 0x90cc
0x0000B474: b         #0xb47a
0x0000B476: mov.w     r8, #-1
0x0000B47A: movs      r0, #1
0x0000B47C: ldr       r1, [pc, #0x14]
0x0000B47E: movs      r2, #0
0x0000B480: mov       r3, r4
0x0000B482: bl        #0xaf2c ; CALL 0xaf2c
0x0000B486: mov       r0, r8
0x0000B488: add.w     r7, r7, #0x58
0x0000B48C: mov       sp, r7
0x0000B48E: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x0000B492: nop
0x0000B494: stm       r4!, {r2, r3, r4, r6, r7}
0x0000B496: movs      r0, r0
~~~

### liro.ko

- SHA-256: 901b1e9186680ca3660bb23863de85db073852fd0873b70b4cd4f3e34bb210c6.

#### Module parameter descriptors
- liro_resume_async: ops=param_ops_int; arg=.bss+0x0; addend=0x64
- resume_cpu: ops=param_ops_int; arg=.data+0x0; addend=0x0
- alba: ops=param_ops_int; arg=.bss+0x0; addend=0x6c
- debug: ops=param_ops_int; arg=.bss+0x24; addend=0x0
- delay: ops=param_ops_int; arg=.bss+0x0; addend=0x68
- load: ops=param_ops_int; arg=.bss+0x0; addend=0x98
- fn: ops=param_ops_string; arg=.rodata+0x0; addend=0x44
- adr: ops=param_ops_uint; arg=.bss+0x0; addend=0x2c

#### LIRO init references to BSS
- .init.text+0x118 -> .bss+0x0 (R_ARM_2)
- .init.text+0x47c -> .bss+0x0 (R_ARM_2)
- .init.text+0x534 -> .bss+0x0 (R_ARM_2)
- .init.text+0x5a0 -> .bss+0x130 (R_ARM_2)
- .init.text+0x5dc -> .bss+0x140 (R_ARM_2)

#### liro_init
~~~asm
0x00000000: mov       ip, sp
0x00000004: push      {r4, r5, fp, ip, lr, pc}
0x00000008: sub       fp, ip, #4
0x0000000C: sub       sp, sp, #0x30
0x00000010: ldr       r4, [pc, #0x100]
0x00000014: ldr       r0, [pc, #0x100]
0x00000018: bl        #0x18
0x0000001C: ldr       r1, [pc, #0xfc]
0x00000020: ldr       r2, [pc, #0xfc]
0x00000024: ldr       r0, [pc, #0xfc]
0x00000028: bl        #0x28
0x0000002C: ldr       r3, [r4, #0x68]
0x00000030: ldr       r0, [pc, #0xf4]
0x00000034: ldr       r1, [r4, #0x2c]
0x00000038: ldr       r2, [r4, #0x24]
0x0000003C: bl        #0x3c
0x00000040: ldr       r3, [r4, #0x6c]
0x00000044: cmp       r3, #0
0x00000048: beq       #0x54
0x0000004C: ldr       r0, [pc, #0xdc]
0x00000050: bl        #0x50
0x00000054: ldr       r0, [pc, #0xd8]
0x00000058: bl        #0x58
0x0000005C: ldr       r5, [pc, #0xb4]
0x00000060: bl        #0x60
0x00000064: bl        #0x64
0x00000068: ldr       r1, [r4, #0x2c]
0x0000006C: cmp       r1, #0
0x00000070: ldreq     r0, [pc, #0xc0]
0x00000074: beq       #0x108
0x00000078: sub       r4, fp, #0x14
0x0000007C: add       r1, r1, #0xc0000000
0x00000080: ldr       r0, [pc, #0xb4]
0x00000084: str       r1, [r5, #0x2c]
0x00000088: bl        #0x88
0x0000008C: mov       r3, #0
0x00000090: add       r1, r5, #0x64
0x00000094: str       r3, [r4, #-0x28]!
0x00000098: add       r0, r4, #4
0x0000009C: bl        #0x9c
0x000000A0: ldr       r3, [pc, #0x78]
0x000000A4: ldr       r0, [pc, #0x94]
0x000000A8: mov       r1, r4
0x000000AC: mvn       r2, #0
0x000000B0: str       r3, [sp]
0x000000B4: ldr       r3, [pc, #0x88]
0x000000B8: bl        #0xb8
0x000000BC: cmn       r0, #0x1000
0x000000C0: mov       r5, r0
0x000000C4: ldrhi     r0, [pc, #0x7c]
0x000000C8: bhi       #0x108
0x000000CC: mov       r1, #5
0x000000D0: bl        #0xd0
0x000000D4: mov       r0, r5
0x000000D8: bl        #0xd8
0x000000DC: mov       r0, r4
0x000000E0: bl        #0xe0
0x000000E4: ldr       r0, [pc, #0x60]
0x000000E8: bl        #0xe8
0x000000EC: ldr       r0, [pc, #0x5c]
0x000000F0: bl        #0xf0
0x000000F4: cmp       r0, #0
0x000000F8: ldrne     r3, [pc, #0x54]
0x000000FC: strne     r3, [r0, #0x24]
0x00000100: bne       #0x10c
0x00000104: ldr       r0, [pc, #0x4c]
0x00000108: bl        #0x108
0x0000010C: mov       r0, #0
0x00000110: sub       sp, fp, #0x14
0x00000114: ldm       sp, {r4, r5, fp, sp, pc}
0x00000118: andeq     r0, r0, r0
0x0000011C: andeq     r0, r0, r8, lsl #5
0x00000120: andeq     r0, r0, r4, asr #5
0x00000124: andeq     r0, r0, sb, asr #5
0x00000128: strheq    r0, [r0], -r2
0x0000012C: ldrdeq    r0, r1, [r0], -r3
0x00000130: strdeq    r0, r1, [r0], -r8
0x00000134: andeq     r0, r0, r5, lsl #6
0x00000138: andeq     r0, r0, r5, lsl r3
0x0000013C: andeq     r0, r0, r3, asr #6
0x00000140: andeq     r0, r0, r0
0x00000144: andeq     r0, r0, r5, asr r3
0x00000148: andeq     r0, r0, sp, asr r3
0x0000014C: andeq     r0, r0, fp, ror r3
0x00000150: andeq     r0, r0, r1, lsl #5
0x00000154: andeq     r0, r0, r4
0x00000158: andeq     r0, r0, sb, lsl #7
~~~

## Interpretation limits

- The formatted value is the second variadic argument after the first %s argument only if the call target is confirmed as snprintf.
- PLT mapping hypotheses are based on the .rel.plt entry order and common ARM PLT header/stride layouts; the matching candidate is reported explicitly.
- LIRO's adr pointer is compared with the .bss location referenced by liro_init; no relocation is applied.
- The observed 0xC0000000 addition is reported as an arithmetic transformation only; its virtual/physical mapping semantics are not assumed.
- The producer of the im.elf frame slot must be visible in the complete caller or remains unresolved.
