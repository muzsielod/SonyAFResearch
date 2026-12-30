# A7 / A7S Silent-Shutter Probe 14

Generated: `2026-12-30T10:47:00.349151+00:00` UTC
Python: `3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]`
Capstone: `5.0.7`

Read-only static analysis. Both firmware images passed exact size and SHA-256 checks.

## Primary question

Is the `0x43F9AABE` byte store at `0x439F1418` conditionally reachable from normal entry, and is the separate branch-pattern hit at `0x439F1694` a real code edge?

## Corrected normal-entry control flow

The prologue sets `r5=0`, so `BEQ.W` at `0x439F13C4` branches to `0x439F1620`. That block reads the prior counter value from `0x43EDE784` into `r6`, increments the stored counter, then branches at `0x439F162E` back to `0x439F13F0`. If the prior value in `r6` is zero, `CBZ r6` at `0x439F13F0` reaches `0x439F13FE`, executes the `MOVW/MOVT` construction of `0x43F9AABE`, and stores byte value 1 at `0x439F1418`. Thus this store is conditionally reachable from normal entry; the runtime initial counter value is not yet known. At `0x439F1602`, `CBZ r5` is statically taken because `r5=0`, leading to `0x439F1630`, which increments the counter again before exiting.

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

## Normal-entry CFG edges

- `0x439F13C4`: `beq.w #0x439f1620`; decoded target `0x439F1620`
- `0x439F162E`: `b #0x439f13f0`; decoded target `0x439F13F0`
- `0x439F13F0`: `cbz r6, #0x439f13fe`; decoded target `0x439F13FE`
- `0x439F1602`: `cbz r5, #0x439f1630`; decoded target `0x439F1630`
- `0x439F1636`: `b #0x439f13f2`; decoded target `0x439F13F2`

## Guard/counter at 0x43EDE784

Raw address-reference count: **0**; PC-relative references: **{}**.

```text
43EDE744  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
43EDE754  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
43EDE764  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
43EDE774  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
43EDE784  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
43EDE794  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
43EDE7A4  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
43EDE7B4  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
43EDE7C4  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
43EDE7D4  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
43EDE7E4  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
43EDE7F4  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  ................
```

## External branch-pattern candidate at 0x439F1694

Decoded at exact site: `{'kind': 'B16', 'target_va': '0x439F1440', 'size': 2}`.

```text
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
0x439F1680  e0 00       lsls r0, r4, #3
0x439F1682  f5 43       mvns r5, r6
0x439F1684  e4 82       strh r4, [r4, #0x16]
0x439F1686  b5 43       bics r5, r6
0x439F1688  3c 80       strh r4, [r7]
0x439F168A  b5 43       bics r5, r6
0x439F168C  90 e5       b #0x439f11b0
0x439F168E  ed 43       mvns r5, r5
0x439F1690  28 80       strh r0, [r5]
0x439F1692  b5 43       bics r5, r6
0x439F1694  d4 e6       b #0x439f1440
0x439F1696  ed 43       mvns r5, r5
0x439F1698  20 e6       b #0x439f12dc
0x439F169A  ed 43       mvns r5, r5
0x439F169C  dc e4       b #0x439f1058
0x439F169E  ed 43       mvns r5, r5
0x439F16A0  98 b5       push {r3, r4, r7, lr}
0x439F16A2  40 f2 00 03 movw r3, #0
0x439F16A6  c0 f2 00 03 movt r3, #0
0x439F16AA  00 af       add r7, sp, #0
0x439F16AC  04 46       mov r4, r0
0x439F16AE  6b b3       cbz r3, #0x439f170c
0x439F16B0  4e f2 84 7c movw ip, #0xe784
0x439F16B4  4f f0 ff 32 mov.w r2, #-1
0x439F16B8  c4 f2 ed 3c movt ip, #0x43ed
0x439F16BC  bf f3 5f 8f dmb sy
0x439F16C0  5c e8 00 1f ldrex r1, [ip]
0x439F16C4  01 eb 02 00 add.w r0, r1, r2
0x439F16C8  4c e8 00 01 strex r1, r0, [ip]
0x439F16CC  91 f0 00 0f teq.w r1, #0
0x439F16D0  f6 d1       bne #0x439f16c0
0x439F16D2  a0 eb 02 01 sub.w r1, r0, r2
0x439F16D6  bf f3 5f 8f dmb sy
0x439F16DA  0b 46       mov r3, r1
0x439F16DC  02 2b       cmp r3, #2
0x439F16DE  01 d0       beq #0x439f16e4
0x439F16E0  20 46       mov r0, r4
0x439F16E2  98 bd       pop {r3, r4, r7, pc}
0x439F16E4  4e f2 8c 50 movw r0, #0xe58c
0x439F16E8  c4 f2 ed 30 movt r0, #0x43ed
0x439F16EC  0a f0 6e fe bl #0x439fc3cc
0x439F16F0  4e f2 d8 40 movw r0, #0xe4d8
```

## Direct branches/calls to function and key interior addresses

- `0x439B2CAC` BL -> `0x439F13B0` (`3e f0 80 fb`)
- `0x439DC068` BL -> `0x439F13B0` (`15 f0 a2 f9`)
- `0x439F13C4` B_COND_W -> `0x439F1620` (`00 f0 2c 81`)
- `0x439F13F0` CBZ_CBNZ -> `0x439F13FE` (`2e b1`)
- `0x43A81644` BL -> `0x4367154C` (`ef f7 82 f7`)
- `0x43B26AD8` BL -> `0x4395AF78` (`34 f6 4e fa`)
- `0x43B2ED2A` BL -> `0x4397EBE4` (`4f f6 5b ff`)

## Direct callers of the function entry

### `0x439B2CAC` -> `0x439F13B0`
0x439B2C8A  39 46       mov r1, r7
0x439B2C8C  90 47       blx r2
0x439B2C8E  01 20       movs r0, #1
0x439B2C90  05 21       movs r1, #5
0x439B2C92  e2 b2       uxtb r2, r4
0x439B2C94  bd e8 f0 41 pop.w {r4, r5, r6, r7, r8, lr}
0x439B2C98  fb f7 8e bd b.w #0x439ae7b8
0x439B2C9C  58 33       adds r3, #0x58
0x439B2C9E  5e 00       lsls r6, r3, #1
0x439B2CA0  70 b5       push {r4, r5, r6, lr}
0x439B2CA2  08 4d       ldr r5, [pc, #0x20]
0x439B2CA4  08 4c       ldr r4, [pc, #0x20]
0x439B2CA6  7d 44       add r5, pc
0x439B2CA8  28 46       mov r0, r5
0x439B2CAA  7c 44       add r4, pc
0x439B2CAC  3e f0 80 fb bl #0x439f13b0
0x439B2CB0  06 4b       ldr r3, [pc, #0x18]
0x439B2CB2  28 46       mov r0, r5
0x439B2CB4  e1 58       ldr r1, [r4, r3]
0x439B2CB6  06 4b       ldr r3, [pc, #0x18]
0x439B2CB8  e2 58       ldr r2, [r4, r3]
0x439B2CBA  bd e8 70 40 pop.w {r4, r5, r6, lr}
0x439B2CBE  d5 f7 37 bb b.w #0x43988330
0x439B2CC2  00 bf       nop 
0x439B2CC4  69 21       movs r1, #0x69
0x439B2CC6  57 00       lsls r7, r2, #1
0x439B2CC8  12 7e       ldrb r2, [r2, #0x18]
0x439B2CCA  5e 00       lsls r6, r3, #1

### `0x439DC068` -> `0x439F13B0`
0x439DC044  ad f8 08 30 strh.w r3, [sp, #8]
0x439DC048  01 23       movs r3, #1
0x439DC04A  8d f8 0a 30 strb.w r3, [sp, #0xa]
0x439DC04E  5d f1 77 ff bl #0x43b39f40
0x439DC052  1f bd       pop {r0, r1, r2, r3, r4, pc}
0x439DC054  7b 8e       ldrh r3, [r7, #0x32]
0x439DC056  2d 00       movs r5, r5
0x439DC058  5b 8e       ldrh r3, [r3, #0x32]
0x439DC05A  2d 00       movs r5, r5
0x439DC05C  70 b5       push {r4, r5, r6, lr}
0x439DC05E  08 4d       ldr r5, [pc, #0x20]
0x439DC060  08 4c       ldr r4, [pc, #0x20]
0x439DC062  7d 44       add r5, pc
0x439DC064  28 46       mov r0, r5
0x439DC066  7c 44       add r4, pc
0x439DC068  15 f0 a2 f9 bl #0x439f13b0
0x439DC06C  06 4b       ldr r3, [pc, #0x18]
0x439DC06E  28 46       mov r0, r5
0x439DC070  e1 58       ldr r1, [r4, r3]
0x439DC072  06 4b       ldr r3, [pc, #0x18]
0x439DC074  e2 58       ldr r2, [r4, r3]
0x439DC076  bd e8 70 40 pop.w {r4, r5, r6, lr}
0x439DC07A  ac f7 59 b9 b.w #0x43988330
0x439DC07E  00 bf       nop 
0x439DC080  3f 8e       ldrh r7, [r7, #0x30]
0x439DC082  54 00       lsls r4, r2, #1
0x439DC084  56 ea 5b 00 orrs.w r0, r6, fp, lsr #1
0x439DC088  5c 4c       ldr r4, [pc, #0x170]

## Helper call targets (identity unresolved)

### `0x439F24F0`
0x439F24F0  f8 b5       push {r3, r4, r5, r6, r7, lr}
0x439F24F2  00 23       movs r3, #0
0x439F24F4  00 af       add r7, sp, #0
0x439F24F6  03 60       str r3, [r0]
0x439F24F8  05 46       mov r5, r0
0x439F24FA  ff f7 dd ff bl #0x439f24b8
0x439F24FE  4d f6 b4 64 movw r4, #0xdeb4
0x439F2502  4d f6 b8 61 movw r1, #0xdeb8
0x439F2506  c4 f2 ed 34 movt r4, #0x43ed
0x439F250A  c4 f2 ed 31 movt r1, #0x43ed
0x439F250E  22 68       ldr r2, [r4]
0x439F2510  08 68       ldr r0, [r1]
0x439F2512  82 42       cmp r2, r0
0x439F2514  2a 60       str r2, [r5]
0x439F2516  3f d0       beq #0x439f2598
0x439F2518  ff f7 e4 fc bl #0x439f1ee4
0x439F251C  40 f2 00 02 movw r2, #0
0x439F2520  c0 f2 00 02 movt r2, #0
0x439F2524  06 46       mov r6, r0
0x439F2526  00 2a       cmp r2, #0
0x439F2528  50 d0       beq #0x439f25cc
0x439F252A  a8 f7 95 fc bl #0x4399ae58
0x439F252E  20 bb       cbnz r0, #0x439f257a
0x439F2530  23 68       ldr r3, [r4]

### `0x439FE298`
0x439FE298  14 49       ldr r1, [pc, #0x50]
0x439FE29A  00 f1 24 02 add.w r2, r0, #0x24
0x439FE29E  98 b5       push {r3, r4, r7, lr}
0x439FE2A0  04 46       mov r4, r0
0x439FE2A2  00 23       movs r3, #0
0x439FE2A4  01 60       str r1, [r0]
0x439FE2A6  43 60       str r3, [r0, #4]
0x439FE2A8  00 af       add r7, sp, #0
0x439FE2AA  a3 60       str r3, [r4, #8]
0x439FE2AC  00 f1 6c 00 add.w r0, r0, #0x6c
0x439FE2B0  e3 60       str r3, [r4, #0xc]
0x439FE2B2  23 61       str r3, [r4, #0x10]
0x439FE2B4  63 61       str r3, [r4, #0x14]
0x439FE2B6  a3 61       str r3, [r4, #0x18]
0x439FE2B8  e3 61       str r3, [r4, #0x1c]
0x439FE2BA  23 62       str r3, [r4, #0x20]
0x439FE2BC  63 62       str r3, [r4, #0x24]
0x439FE2BE  a3 62       str r3, [r4, #0x28]
0x439FE2C0  e3 62       str r3, [r4, #0x2c]
0x439FE2C2  23 63       str r3, [r4, #0x30]
0x439FE2C4  63 63       str r3, [r4, #0x34]
0x439FE2C6  a3 63       str r3, [r4, #0x38]
0x439FE2C8  e3 63       str r3, [r4, #0x3c]
0x439FE2CA  23 64       str r3, [r4, #0x40]

### `0x439F2694`
0x439F2694  b0 b5       push {r4, r5, r7, lr}
0x439F2696  04 46       mov r4, r0
0x439F2698  00 af       add r7, sp, #0
0x439F269A  0d 46       mov r5, r1
0x439F269C  0b f0 02 ff bl #0x439fe4a4
0x439F26A0  20 46       mov r0, r4
0x439F26A2  04 f1 6c 01 add.w r1, r4, #0x6c
0x439F26A6  ff f7 cd ff bl #0x439f2644
0x439F26AA  00 23       movs r3, #0
0x439F26AC  e9 1a       subs r1, r5, r3
0x439F26AE  84 f8 74 30 strb.w r3, [r4, #0x74]
0x439F26B2  48 42       rsbs r0, r1, #0
0x439F26B4  84 f8 75 30 strb.w r3, [r4, #0x75]
0x439F26B8  40 eb 01 02 adc.w r2, r0, r1
0x439F26BC  23 67       str r3, [r4, #0x70]
0x439F26BE  23 61       str r3, [r4, #0x10]
0x439F26C0  a5 67       str r5, [r4, #0x78]
0x439F26C2  62 61       str r2, [r4, #0x14]
0x439F26C4  b0 bd       pop {r4, r5, r7, pc}
0x439F26C6  00 bf       nop 
0x439F26C8  98 b5       push {r3, r4, r7, lr}
0x439F26CA  04 46       mov r4, r0
0x439F26CC  05 49       ldr r1, [pc, #0x14]
0x439F26CE  00 22       movs r2, #0

### `0x439FE38C`
0x439FE38C  0d 4a       ldr r2, [pc, #0x34]
0x439FE38E  00 21       movs r1, #0
0x439FE390  98 b5       push {r3, r4, r7, lr}
0x439FE392  04 46       mov r4, r0
0x439FE394  02 60       str r2, [r0]
0x439FE396  00 af       add r7, sp, #0
0x439FE398  ff f7 aa ff bl #0x439fe2f0
0x439FE39C  20 46       mov r0, r4
0x439FE39E  ff f7 c3 ff bl #0x439fe328
0x439FE3A2  a0 6e       ldr r0, [r4, #0x68]
0x439FE3A4  04 f1 24 03 add.w r3, r4, #0x24
0x439FE3A8  98 42       cmp r0, r3
0x439FE3AA  04 d0       beq #0x439fe3b6
0x439FE3AC  08 b1       cbz r0, #0x439fe3b2
0x439FE3AE  8a f7 2b fb bl #0x43988a08
0x439FE3B2  00 20       movs r0, #0
0x439FE3B4  a0 66       str r0, [r4, #0x68]
0x439FE3B6  04 f1 6c 00 add.w r0, r4, #0x6c
0x439FE3BA  f3 f7 e3 fa bl #0x439f1984
0x439FE3BE  20 46       mov r0, r4
0x439FE3C0  98 bd       pop {r3, r4, r7, pc}
0x439FE3C2  00 bf       nop 
0x439FE3C4  e0 83       strh r0, [r4, #0x1e]
0x439FE3C6  b5 43       bics r5, r6

### `0x43B304D8`
0x43B304D8  1e b4       push {r1, r2, r3, r4}
0x43B304DA  58 f6 4f f9 bl #0x4398877c
0x43B304DE  1e bc       pop {r1, r2, r3, r4}
0x43B304E0  63 f6 12 fd bl #0x43993f08
0x43B304E4  10 b5       push {r4, lr}
0x43B304E6  04 46       mov r4, r0
0x43B304E8  70 f6 d4 f8 bl #0x439a0694
0x43B304EC  20 46       mov r0, r4
0x43B304EE  57 f6 15 ff bl #0x4398831c
0x43B304F2  20 46       mov r0, r4
0x43B304F4  10 bd       pop {r4, pc}
0x43B304F6  70 b5       push {r4, r5, r6, lr}
0x43B304F8  0d 46       mov r5, r1
0x43B304FA  00 f1 14 06 add.w r6, r0, #0x14
0x43B304FE  0f cd       ldm r5!, {r0, r1, r2, r3}
0x43B30500  34 46       mov r4, r6
0x43B30502  0f c4       stm r4!, {r0, r1, r2, r3}
0x43B30504  0f cd       ldm r5!, {r0, r1, r2, r3}
0x43B30506  0f c4       stm r4!, {r0, r1, r2, r3}
0x43B30508  0f cd       ldm r5!, {r0, r1, r2, r3}
0x43B3050A  0f c4       stm r4!, {r0, r1, r2, r3}
0x43B3050C  95 e8 0f 00 ldm.w r5, {r0, r1, r2, r3}
0x43B30510  84 e8 0f 00 stm.w r4, {r0, r1, r2, r3}
0x43B30514  70 bd       pop {r4, r5, r6, pc}

## Flag-adjacent data window

```text
43F9AA80  0A 77 24 5D 6D 2E 6B 7B 27 7F 6F 3F 7A 53 7C 5B  .w$]m.k{'.o?zS|[
43F9AA90  1B 00 18 78 01 FF 02 01 01 01 01 00 00 00 00 00  ...x............
43F9AAA0  00 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00  ................
43F9AAB0  00 00 01 01 01 01 01 01 01 01 01 01 01 01 01 00  ................
43F9AAC0  01 00 00 00 00 00 00 00 05 04 A2 43 A1 AE A6 43  ...........C...C
43F9AAD0  98 3D F6 43 8B 86 A4 43 20 20 F1 43 B9 F2 7E 43  .=.C...C  .C..~C
43F9AAE0  58 86 F9 43 A0 5D F4 43 5C 48 F1 43 E3 BB C9 43  X..C.].C\H.C...C
43F9AAF0  48 C0 F4 43 40 F1 F4 43 E8 80 F4 43 20 03 E0 43  H..C@..C...C ..C
43F9AB00  30 8D F4 43 BB 91 AB 43 88 06 F4 43 10 93 D6 43  0..C...C...C...C
43F9AB10  80 BF F3 43 6A 48 F1 43 73 23 A1 43 E4 3B E4 43  ...CjH.Cs#.C.;.C
43F9AB20  90 94 E1 43 24 BF EF 43 70 94 D6 43 87 44 AE 43  ...C$..Cp..C.D.C
43F9AB30  68 5E F4 43 CF 02 A2 43 00 A8 F4 43 20 B4 F4 43  h^.C...C...C ..C
43F9AB40  9A 4A F2 43 24 D9 F5 43 68 97 F4 43 CD 1E F2 43  .J.C$..Ch..C...C
43F9AB50  43 88 A4 43 84 F3 F7 43 30 C0 BE 43 48 98 F8 43  C..C...C0..CH..C
43F9AB60  4C 7D F8 43 00 00 00 00 B8 2B F4 43 20 92 F4 43  L}.C.....+.C ..C
43F9AB70  00 84 EE 43 A4 F3 DD 43 B0 2E DE 43 30 88 F4 43  ...C...C...C0..C
```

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

The byte store at `0x439F1418` is conditionally reachable from the normal function entry through the internal counter path, provided the prior value at `0x43EDE784` is zero. This does not yet prove that the branch condition occurs at runtime or that the flag controls Silent Shutter. The external branch pattern at `0x439F1694` is separately recorded and must not be treated as an executable edge until its surrounding code/predecessors are validated. The pointer-rich structure remains unattributed; no Silent Shutter setter-field consumer has been identified.

## Limits

- The 0x439F13B0 prologue and its two direct BL callers establish a callable function candidate, but static branch scans still include instruction-shaped data false positives.
- MOVW/MOVT set r5 to zero, so BEQ at 0x439F13C4 reaches 0x439F1620. That path increments the counter at 0x43EDE784 and branches back to 0x439F13F0; CBZ r6 then reaches 0x439F13FE if the prior counter value was zero.
- The 0x439F1418 byte store is statically conditionally reachable from the normal function entry when the prior counter value at 0x43EDE784 is zero. Its initial runtime value and actual execution are not established.
- The external 0x439F1694 -> 0x439F1440 halfword-pattern edge requires source-code and predecessor validation; the full-image scan can decode instruction-shaped data.
- The region at 0x43F9AAC0 contains mixed data and Thumb-tagged pointer-like words. It is not proven to be a vtable or active dispatch table.
- The lone LDR-literal pattern to pointer slot 0x43F9F060 may be instruction-shaped data; no code owner is assumed.
- No link to A7 Silent Shutter setter state block 0x43E2CA2C or field 0x43E2CC4C is inferred from proximity or table membership.
- No firmware image is modified, repacked, uploaded, or flashed.
