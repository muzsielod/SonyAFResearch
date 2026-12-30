# A7 / A7S Silent-Shutter Probe 13

Generated: `2026-12-30T10:30:10.602678+00:00` UTC
Python: `3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]`
Capstone: `5.0.7`

Read-only static analysis. Both firmware images passed exact size and SHA-256 checks.

## Primary question

Is the `0x43F9AABE` byte store at `0x439F1418` reachable from function entry `0x439F13B0`, or is it bypassed by the constant-zero branch? Are there independent branch/call entries into the skipped body?

## Constant-branch check

The decoded prologue writes `r5 = 0` with `MOVW r5,#0` and `MOVT r5,#0`, then executes `CMP r5,#0` and `BEQ.W 0x439F1620`. If entered normally at `0x439F13B0`, the equality branch is taken and skips the linear fallthrough beginning at `0x439F13C8`. The candidate store `MOV r8,#1; STRB r8,[lr]` at `0x439F1410/0x439F1418` is inside that bypassed region.

Direct branch encodings into the candidate body range: **7**; outside the candidate function: **1** (pattern sweep; inspect individual hits in JSON).

Register-indirect BLX candidates inside the function window: **0**.

### Function disassembly

```text
0x439F13B0  2d e9 f0 4f push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x439F13B4  85 b0       sub sp, #0x14
0x439F13B6  40 f2 00 05 movw r5, #0
0x439F13BA  00 af       add r7, sp, #0
0x439F13BC  c0 f2 00 05 movt r5, #0
0x439F13C0  f8 60       str r0, [r7, #0xc]
0x439F13C2  00 2d       cmp r5, #0
0x439F13C4  00 f0 2c 81 beq.w #0x439f1620
0x439F13C8  4e f2 84 74 movw r4, #0xe784
0x439F13CC  01 23       movs r3, #1
0x439F13CE  c4 f2 ed 34 movt r4, #0x43ed
0x439F13D2  bf f3 5f 8f dmb sy
0x439F13D6  54 e8 00 6f ldrex r6, [r4]
0x439F13DA  06 eb 03 01 add.w r1, r6, r3
0x439F13DE  44 e8 00 16 strex r6, r1, [r4]
0x439F13E2  96 f0 00 0f teq.w r6, #0
0x439F13E6  f6 d1       bne #0x439f13d6
0x439F13E8  a1 eb 03 06 sub.w r6, r1, r3
0x439F13EC  bf f3 5f 8f dmb sy
0x439F13F0  2e b1       cbz r6, #0x439f13fe
0x439F13F2  f8 68       ldr r0, [r7, #0xc]
0x439F13F4  07 f1 14 07 add.w r7, r7, #0x14
0x439F13F8  bd 46       mov sp, r7
0x439F13FA  bd e8 f0 8f pop.w {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x439F13FE  9e 49       ldr r1, [pc, #0x278]
0x439F1400  4a f6 be 2e movw lr, #0xaabe
0x439F1404  4e f2 5c 7a movw sl, #0xe75c
0x439F1408  c4 f2 f9 3e movt lr, #0x43f9
0x439F140C  c4 f2 ed 3a movt sl, #0x43ed
0x439F1410  4f f0 01 08 mov.w r8, #1
0x439F1414  4e f2 a8 63 movw r3, #0xe6a8
0x439F1418  8e f8 00 80 strb.w r8, [lr]
0x439F141C  ca f8 00 10 str.w r1, [sl]
0x439F1420  0a f1 1c 00 add.w r0, sl, #0x1c
0x439F1424  ca f8 04 60 str.w r6, [sl, #4]
0x439F1428  c4 f2 ed 33 movt r3, #0x43ed
0x439F142C  ca f8 08 60 str.w r6, [sl, #8]
0x439F1430  4e f2 64 5b movw fp, #0xe564
0x439F1434  ca f8 0c 60 str.w r6, [sl, #0xc]
0x439F1438  c4 f2 ed 3b movt fp, #0x43ed
0x439F143C  ca f8 10 60 str.w r6, [sl, #0x10]
0x439F1440  4e f2 8c 59 movw sb, #0xe58c
0x439F1444  ca f8 14 60 str.w r6, [sl, #0x14]
0x439F1448  c4 f2 ed 39 movt sb, #0x43ed
0x439F144C  ca f8 18 60 str.w r6, [sl, #0x18]
0x439F1450  09 f1 04 08 add.w r8, sb, #4
0x439F1454  b9 60       str r1, [r7, #8]
0x439F1456  7b 60       str r3, [r7, #4]
0x439F1458  01 f0 4a f8 bl #0x439f24f0
0x439F145C  87 4a       ldr r2, [pc, #0x21c]
0x439F145E  7b 68       ldr r3, [r7, #4]
0x439F1460  87 49       ldr r1, [pc, #0x21c]
0x439F1462  ca f8 00 20 str.w r2, [sl]
0x439F1466  4f f0 ff 32 mov.w r2, #-1
0x439F146A  ca f8 24 20 str.w r2, [sl, #0x24]
0x439F146E  03 f1 1c 00 add.w r0, r3, #0x1c
0x439F1472  ba 68       ldr r2, [r7, #8]
0x439F1474  ca f8 20 10 str.w r1, [sl, #0x20]
0x439F1478  9e 60       str r6, [r3, #8]
0x439F147A  83 e8 44 00 stm.w r3, {r2, r6}
0x439F147E  de 60       str r6, [r3, #0xc]
0x439F1480  1e 61       str r6, [r3, #0x10]
0x439F1482  5e 61       str r6, [r3, #0x14]
0x439F1484  9e 61       str r6, [r3, #0x18]
0x439F1486  01 f0 33 f8 bl #0x439f24f0
0x439F148A  7b 68       ldr r3, [r7, #4]
0x439F148C  40 f2 88 02 movw r2, #0x88
0x439F1490  7a 49       ldr r1, [pc, #0x1e8]
0x439F1492  c4 f2 f5 32 movt r2, #0x43f5
0x439F1496  0b f1 1c 00 add.w r0, fp, #0x1c
0x439F149A  1a 62       str r2, [r3, #0x20]
0x439F149C  ba 68       ldr r2, [r7, #8]
0x439F149E  19 60       str r1, [r3]
0x439F14A0  4f f0 ff 31 mov.w r1, #-1
0x439F14A4  cb f8 08 60 str.w r6, [fp, #8]
0x439F14A8  59 62       str r1, [r3, #0x24]
0x439F14AA  8b e8 44 00 stm.w fp, {r2, r6}
0x439F14AE  cb f8 0c 60 str.w r6, [fp, #0xc]
0x439F14B2  cb f8 10 60 str.w r6, [fp, #0x10]
0x439F14B6  cb f8 14 60 str.w r6, [fp, #0x14]
0x439F14BA  cb f8 18 60 str.w r6, [fp, #0x18]
0x439F14BE  01 f0 17 f8 bl #0x439f24f0
0x439F14C2  6e 4a       ldr r2, [pc, #0x1b8]
0x439F14C4  40 f2 88 0c movw ip, #0x88
0x439F14C8  4f f0 ff 33 mov.w r3, #-1
0x439F14CC  c4 f2 f5 3c movt ip, #0x43f5
0x439F14D0  40 46       mov r0, r8
0x439F14D2  0c f1 b0 01 add.w r1, ip, #0xb0
0x439F14D6  cb f8 00 20 str.w r2, [fp]
0x439F14DA  cb f8 20 10 str.w r1, [fp, #0x20]
0x439F14DE  cb f8 24 30 str.w r3, [fp, #0x24]
0x439F14E2  0c f0 d9 fe bl #0x439fe298
0x439F14E6  c8 f8 70 60 str.w r6, [r8, #0x70]
0x439F14EA  88 f8 74 60 strb.w r6, [r8, #0x74]
0x439F14EE  40 46       mov r0, r8
0x439F14F0  88 f8 75 60 strb.w r6, [r8, #0x75]
0x439F14F4  51 46       mov r1, sl
0x439F14F6  c8 f8 78 60 str.w r6, [r8, #0x78]
0x439F14FA  c8 f8 7c 60 str.w r6, [r8, #0x7c]
0x439F14FE  c8 f8 80 60 str.w r6, [r8, #0x80]
0x439F1502  c8 f8 84 60 str.w r6, [r8, #0x84]
0x439F1506  5f 4e       ldr r6, [pc, #0x17c]
0x439F1508  06 f1 14 02 add.w r2, r6, #0x14
0x439F150C  c9 f8 04 20 str.w r2, [sb, #4]
0x439F1510  c9 f8 00 60 str.w r6, [sb]
0x439F1514  01 f0 be f8 bl #0x439f2694
0x439F1518  4e f2 18 68 movw r8, #0xe618
0x439F151C  c4 f2 ed 38 movt r8, #0x43ed
0x439F1520  08 f1 08 06 add.w r6, r8, #8
0x439F1524  c2 46       mov sl, r8
0x439F1526  30 46       mov r0, r6
0x439F1528  0c f0 b6 fe bl #0x439fe298
0x439F152C  56 4a       ldr r2, [pc, #0x158]
0x439F152E  4e f2 a8 61 movw r1, #0xe6a8
0x439F1532  00 23       movs r3, #0
0x439F1534  02 f1 14 0e add.w lr, r2, #0x14
0x439F1538  30 46       mov r0, r6
0x439F153A  c4 f2 ed 31 movt r1, #0x43ed
0x439F153E  33 67       str r3, [r6, #0x70]
0x439F1540  86 f8 74 30 strb.w r3, [r6, #0x74]
0x439F1544  86 f8 75 30 strb.w r3, [r6, #0x75]
0x439F1548  b3 67       str r3, [r6, #0x78]
0x439F154A  f3 67       str r3, [r6, #0x7c]
0x439F154C  c6 f8 80 30 str.w r3, [r6, #0x80]
0x439F1550  c6 f8 84 30 str.w r3, [r6, #0x84]
0x439F1554  88 e8 0c 40 stm.w r8, {r2, r3, lr}
0x439F1558  01 f0 9c f8 bl #0x439f2694
0x439F155C  4e f2 d8 46 movw r6, #0xe4d8
0x439F1560  c4 f2 ed 36 movt r6, #0x43ed
0x439F1564  06 f1 04 0a add.w sl, r6, #4
0x439F1568  b3 46       mov fp, r6
0x439F156A  50 46       mov r0, sl
0x439F156C  0c f0 94 fe bl #0x439fe298
0x439F1570  44 4a       ldr r2, [pc, #0x110]
0x439F1572  4e f2 64 51 movw r1, #0xe564
0x439F1576  00 23       movs r3, #0
0x439F1578  50 46       mov r0, sl
0x439F157A  c4 f2 ed 31 movt r1, #0x43ed
0x439F157E  32 60       str r2, [r6]
0x439F1580  02 f1 14 02 add.w r2, r2, #0x14
0x439F1584  ca f8 70 30 str.w r3, [sl, #0x70]
0x439F1588  8a f8 74 30 strb.w r3, [sl, #0x74]
0x439F158C  8a f8 75 30 strb.w r3, [sl, #0x75]
0x439F1590  ca f8 78 30 str.w r3, [sl, #0x78]
0x439F1594  ca f8 7c 30 str.w r3, [sl, #0x7c]
0x439F1598  ca f8 80 30 str.w r3, [sl, #0x80]
0x439F159C  ca f8 84 30 str.w r3, [sl, #0x84]
0x439F15A0  72 60       str r2, [r6, #4]
0x439F15A2  01 f0 77 f8 bl #0x439f2694
0x439F15A6  4e f2 d0 6a movw sl, #0xe6d0
0x439F15AA  c4 f2 ed 3a movt sl, #0x43ed
0x439F15AE  0a f1 04 0b add.w fp, sl, #4
0x439F15B2  58 46       mov r0, fp
0x439F15B4  0c f0 70 fe bl #0x439fe298
0x439F15B8  32 4a       ldr r2, [pc, #0xc8]
0x439F15BA  4e f2 64 51 movw r1, #0xe564
0x439F15BE  00 23       movs r3, #0
0x439F15C0  58 46       mov r0, fp
0x439F15C2  c4 f2 ed 31 movt r1, #0x43ed
0x439F15C6  ca f8 00 20 str.w r2, [sl]
0x439F15CA  02 f1 14 02 add.w r2, r2, #0x14
0x439F15CE  cb f8 70 30 str.w r3, [fp, #0x70]
0x439F15D2  8b f8 74 30 strb.w r3, [fp, #0x74]
0x439F15D6  8b f8 75 30 strb.w r3, [fp, #0x75]
0x439F15DA  cb f8 78 30 str.w r3, [fp, #0x78]
0x439F15DE  cb f8 7c 30 str.w r3, [fp, #0x7c]
0x439F15E2  cb f8 80 30 str.w r3, [fp, #0x80]
0x439F15E6  cb f8 84 30 str.w r3, [fp, #0x84]
0x439F15EA  ca f8 04 20 str.w r2, [sl, #4]
0x439F15EE  01 f0 51 f8 bl #0x439f2694
0x439F15F2  31 69       ldr r1, [r6, #0x10]
0x439F15F4  c8 f8 78 90 str.w sb, [r8, #0x78]
0x439F15F8  41 f4 00 50 orr r0, r1, #0x2000
0x439F15FC  c6 f8 74 90 str.w sb, [r6, #0x74]
0x439F1600  30 61       str r0, [r6, #0x10]
0x439F1602  ad b1       cbz r5, #0x439f1630
0x439F1604  01 23       movs r3, #1
0x439F1606  bf f3 5f 8f dmb sy
0x439F160A  54 e8 00 2f ldrex r2, [r4]
0x439F160E  1a 44       add r2, r3
0x439F1610  44 e8 00 21 strex r1, r2, [r4]
0x439F1614  91 f0 00 0f teq.w r1, #0
0x439F1618  f7 d1       bne #0x439f160a
0x439F161A  bf f3 5f 8f dmb sy
0x439F161E  e8 e6       b #0x439f13f2
0x439F1620  4e f2 84 74 movw r4, #0xe784
0x439F1624  c4 f2 ed 34 movt r4, #0x43ed
0x439F1628  26 68       ldr r6, [r4]
0x439F162A  70 1c       adds r0, r6, #1
0x439F162C  20 60       str r0, [r4]
0x439F162E  df e6       b #0x439f13f0
0x439F1630  20 68       ldr r0, [r4]
0x439F1632  42 1c       adds r2, r0, #1
0x439F1634  22 60       str r2, [r4]
0x439F1636  dc e6       b #0x439f13f2
0x439F1638  14 48       ldr r0, [pc, #0x50]
0x439F163A  15 4d       ldr r5, [pc, #0x54]
0x439F163C  04 1f       subs r4, r0, #4
0x439F163E  65 60       str r5, [r4, #4]
0x439F1640  0c f0 a4 fe bl #0x439fe38c
0x439F1644  3e f1 48 ff bl #0x43b304d8
0x439F1648  11 4d       ldr r5, [pc, #0x44]
0x439F164A  12 48       ldr r0, [pc, #0x48]
0x439F164C  ca f8 04 50 str.w r5, [sl, #4]
0x439F1650  0c f0 9c fe bl #0x439fe38c
0x439F1654  3e f1 40 ff bl #0x43b304d8
0x439F1658  0d 4e       ldr r6, [pc, #0x34]
0x439F165A  0f 48       ldr r0, [pc, #0x3c]
0x439F165C  ca f8 08 60 str.w r6, [sl, #8]
0x439F1660  0c f0 94 fe bl #0x439fe38c
0x439F1664  3e f1 38 ff bl #0x43b304d8
0x439F1668  09 4c       ldr r4, [pc, #0x24]
0x439F166A  0c 48       ldr r0, [pc, #0x30]
0x439F166C  cb f8 04 40 str.w r4, [fp, #4]
0x439F1670  0c f0 8c fe bl #0x439fe38c
0x439F1674  3e f1 30 ff bl #0x43b304d8
0x439F1678  10 83       strh r0, [r2, #0x18]
0x439F167A  b5 43       bics r5, r6
0x439F167C  a0 82       strh r0, [r4, #0x14]
0x439F167E  b5 43       bics r5, r6
```

## Direct branches/calls to function and key interior addresses

- `0x439B2CAC` BL -> `0x439F13B0` (`3e f0 80 fb`)
- `0x439DC068` BL -> `0x439F13B0` (`15 f0 a2 f9`)
- `0x439F13C4` B_COND_W -> `0x439F1620` (`00 f0 2c 81`)
- `0x439F13F0` CBZ_CBNZ -> `0x439F13FE` (`2e b1`)
- `0x43A81644` BL -> `0x4367154C` (`ef f7 82 f7`)
- `0x43B26AD8` BL -> `0x4395AF78` (`34 f6 4e fa`)
- `0x43B2ED2A` BL -> `0x4397EBE4` (`4f f6 5b ff`)

## Adjacent pointer-rich structure

Base: `0x43F9AAC0`. Thumb-tagged targets inspected: **15**.

| Slot | Word | Normalized candidate target | First instructions |
|---|---:|---:|---|
| `0x43F9AAC8` | `0x43A20405` | `0x43A20404` | push {r4, lr}; mov r4, r0; cbnz r1, #0x43a20412; ldr r0, [r0, #4] |
| `0x43F9AACC` | `0x43A6AEA1` | `0x43A6AEA0` | movs r1, #4; b.w #0x43a6ae4c; movs r1, #3; b.w #0x43a6ae4c |
| `0x43F9AAD4` | `0x43A4868B` | `0x43A4868A` | movs r3, #1; strb.w r3, [r2, #0x154]; ldrb r0, [r1, #1]; ldrb r3, [r1] |
| `0x43F9AADC` | `0x437EF2B9` | `0x437EF2B8` | push {r4, r5, r6, r7, lr}; sub sp, #0x64; mov r6, r0; bl #0x43ab447e |
| `0x43F9AAEC` | `0x43C9BBE3` | `0x43C9BBE2` | lsls r0, r0, #4; lsls r1, r0, #4; lsls r2, r0, #8; lsls r3, r0, #0xc |
| `0x43F9AB04` | `0x43AB91BB` | `0x43AB91BA` | push {r4, lr}; mov r4, r0; add.w r0, r0, #0x28; bl #0x43ab4136 |
| `0x43F9AB18` | `0x43A12373` | `0x43A12372` | bx lr; movs r2, #0; str r2, [r0]; str r2, [r0, #4] |
| `0x43F9AB2C` | `0x43AE4487` | `0x43AE4486` | push {r4, lr}; mov r4, r0; bl #0x43ac988c; cmp r0, #1 |
| `0x43F9AB34` | `0x43A202CF` | `0x43A202CE` | push {r4, lr}; mov r4, r0; cbnz r1, #0x43a202da; ldr r0, [r0, #4] |
| `0x43F9AB4C` | `0x43F21ECD` | `0x43F21ECC` | movs r0, r0; movs r0, r0; movs r0, r0; movs r0, r0 |
| `0x43F9AB50` | `0x43A48843` | `0x43A48842` | movs r3, #1; strb.w r3, [r2, #0x1d4]; ldrb r0, [r1, #1]; ldrb r3, [r1] |
| `0x43F9AB88` | `0x4397EBE5` | `0x4397EBE4` | ldr r3, [pc, #0x14]; ldr r2, [pc, #0x18]; add r3, pc; push {r4, lr} |
| `0x43F9ABA8` | `0x4395AF79` | `0x4395AF78` | push {r0, r1, r2, r3, r4, r5, r6, lr}; mov r5, r1; mov r4, r0; mov r0, sp |
| `0x43F9ABB0` | `0x43AE8CDB` | `0x43AE8CDA` | bx lr; push {r4, lr}; movs r0, #0x13; mov.w r1, #0x400000 |
| `0x43F9ABB8` | `0x4367154D` | `0x4367154C` | ldr r3, [pc, #0x14]; ldr r2, [pc, #0x18]; add r3, pc; push {r4, lr} |

## Pointer slot xref candidate

Pointer slot `0x43f9f060` contains a raw pointer-like word to `0x43f9aac0`. Probe 12 found one halfword-pattern LDR-literal candidate targeting the slot; this probe records its preceding bytes and prologue candidates. It is not classified as executable code without a coherent owner.

- Candidate LDR at `0x43F9EF30` -> literal slot `0x43F9F060`
  - Preceding PUSH candidates: none found

## Current interpretation

The former 'initializer' interpretation is not established. The constant-zero compare/branch is a strong reason to treat the byte store as unreachable from the normal function entry. Only a verified alternate entry into the interior could change that conclusion. The pointer-rich structure remains unattributed, and no Silent Shutter setter-field consumer has been identified.

## Limits

- The 0x439F13B0 prologue and its two direct BL callers establish a callable function candidate, but static branch scans still include instruction-shaped data false positives.
- MOVW/MOVT set r5 to zero before CMP r5,#0 and BEQ 0x439F1620. That makes the fallthrough initializer path at 0x439F13C8 unreachable from the normal function entry unless another branch/call enters the interior.
- Any raw branch hit into the function body needs local code and predecessor validation; a raw encoding in data is not a real CFG edge.
- The byte store at 0x439F1418 is therefore not treated as an active write unless an independent entry into that block is demonstrated.
- The region at 0x43F9AAC0 contains mixed data and Thumb-tagged pointer-like words. It is not proven to be a vtable or active dispatch table.
- The lone LDR-literal pattern to pointer slot 0x43F9F060 may be instruction-shaped data; no code owner is assumed.
- No link to A7 Silent Shutter setter state block 0x43E2CA2C or field 0x43E2CC4C is inferred from proximity or table membership.
- No firmware image is modified, repacked, uploaded, or flashed.
