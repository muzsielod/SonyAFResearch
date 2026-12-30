# A7 / A7S Silent-Shutter Probe 15

Generated: `2026-12-30T12:42:11.325253+00:00` UTC
Python: `3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]`
Capstone: `5.0.7`

Read-only static analysis. Both firmware images passed exact size and SHA-256 checks.

## Counter / guard storage

Address: `0x43EDE784`; file offset `0x0099D784`.

Static bytes:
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

MOVW/MOVT address-construction candidates:
- `0x43EDE784` via `r4`: MOVW `0x439F13C8` + MOVT `0x439F13CE` (guard_counter).
- `0x43F9AABE` via `lr`: MOVW `0x439F1400` + MOVT `0x439F1408` (init_flag).
- `0x43EDE784` via `r4`: MOVW `0x439F1620` + MOVT `0x439F1624` (guard_counter).
- `0x43EDE784` via `ip`: MOVW `0x439F16B0` + MOVT `0x439F16B8` (guard_counter).
- `0x43EDE784` via `r1`: MOVW `0x439F170C` + MOVT `0x439F1710` (guard_counter).

Raw 32-bit references to counter: **0**; setter block: **0**; setter field: **0**.

## Initialization routine control-flow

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
```

## Adjacent routine / possible cleanup path

```text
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
0x439F16F4  c4 f2 ed 30 movt r0, #0x43ed
0x439F16F8  0a f0 68 fe bl #0x439fc3cc
0x439F16FC  4e f2 d0 60 movw r0, #0xe6d0
0x439F1700  c4 f2 ed 30 movt r0, #0x43ed
0x439F1704  0a f0 62 fe bl #0x439fc3cc
0x439F1708  20 46       mov r0, r4
0x439F170A  98 bd       pop {r3, r4, r7, pc}
0x439F170C  4e f2 84 71 movw r1, #0xe784
0x439F1710  c4 f2 ed 31 movt r1, #0x43ed
0x439F1714  0b 68       ldr r3, [r1]
0x439F1716  58 1e       subs r0, r3, #1
0x439F1718  08 60       str r0, [r1]
0x439F171A  df e7       b #0x439f16dc
0x439F171C  96 f7 38 fe bl #0x43988390
0x439F1720  96 f7 84 fe bl #0x4398842c
0x439F1724  dc e7       b #0x439f16e0
0x439F1726  00 bf       nop 
0x439F1728  03 4b       ldr r3, [pc, #0xc]
0x439F172A  80 b4       push {r7}
0x439F172C  00 af       add r7, sp, #0
0x439F172E  03 60       str r3, [r0]
0x439F1730  bd 46       mov sp, r7
0x439F1732  80 bc       pop {r7}
0x439F1734  70 47       bx lr
0x439F1736  00 bf       nop 
0x439F1738  18 80       strh r0, [r3]
0x439F173A  b5 43       bics r5, r6
0x439F173C  98 b5       push {r3, r4, r7, lr}
0x439F173E  04 46       mov r4, r0
0x439F1740  03 4b       ldr r3, [pc, #0xc]
0x439F1742  00 af       add r7, sp, #0
0x439F1744  03 60       str r3, [r0]
0x439F1746  96 f7 e9 fd bl #0x4398831c
0x439F174A  20 46       mov r0, r4
0x439F174C  98 bd       pop {r3, r4, r7, pc}
0x439F174E  00 bf       nop 
0x439F1750  18 80       strh r0, [r3]
0x439F1752  b5 43       bics r5, r6
0x439F1754  98 b5       push {r3, r4, r7, lr}
0x439F1756  40 f2 00 03 movw r3, #0
0x439F175A  c0 f2 00 03 movt r3, #0
0x439F175E  04 46       mov r4, r0
0x439F1760  00 af       add r7, sp, #0
0x439F1762  00 68       ldr r0, [r0]
0x439F1764  13 b1       cbz r3, #0x439f176c
0x439F1766  a9 f7 77 fb bl #0x4399ae58
0x439F176A  08 b9       cbnz r0, #0x439f1770
0x439F176C  20 46       mov r0, r4
0x439F176E  98 bd       pop {r3, r4, r7, pc}
0x439F1770  04 20       movs r0, #4
0x439F1772  0a 4c       ldr r4, [pc, #0x28]
0x439F1774  96 f7 b6 fb bl #0x43987ee4
0x439F1778  45 f2 8c 21 movw r1, #0x528c
0x439F177C  47 f6 35 62 movw r2, #0x7e35
0x439F1780  c4 f2 f9 31 movt r1, #0x43f9
0x439F1784  c4 f2 98 32 movt r2, #0x4398
0x439F1788  04 60       str r4, [r0]
0x439F178A  96 f7 97 fa bl #0x43987cbc
0x439F178E  b1 f1 ff 3f cmp.w r1, #-1
0x439F1792  01 d0       beq #0x439f1798
0x439F1794  3e f1 a0 fe bl #0x43b304d8
0x439F1798  96 f7 b6 f9 bl #0x43987b08
```

## Candidate data words at 0x439F1694..0x439F16A0

| Address | Word | Normalized value | In-image pointer |
|---|---:|---:|---|
| `0x439F1694` | `0x43EDE6D4` | `0x43EDE6D4` | True |
| `0x439F1698` | `0x43EDE620` | `0x43EDE620` | True |
| `0x439F169C` | `0x43EDE4DC` | `0x43EDE4DC` | True |

## Static byte at the apparent initialization flag

Address `0x43F9AABE`, file offset `0x00A59ABE`, stored byte: **1**.

```text
43F9AA9E  00 00 00 00 00 00 00 00 01 00 00 00 00 00 00 00  ................
43F9AAAE  00 00 00 00 01 01 01 01 01 01 01 01 01 01 01 01  ................
43F9AABE  01 00 01 00 00 00 00 00 00 00 05 04 A2 43 A1 AE  .............C..
43F9AACE  A6 43 98 3D F6 43 8B 86 A4 43 20 20 F1 43 B9 F2  .C.=.C...C  .C..
43F9AADE  7E 43 58 86 F9 43 A0 5D F4 43 5C 48 F1 43 E3 BB  ~CX..C.].C\H.C..
43F9AAEE  C9 43 48 C0 F4 43 40 F1 F4 43 E8 80 F4 43 20 03  .CH..C@..C...C .
```

## Direct callers to the two inspected functions
- `0x439B2CAC` BL -> `0x439F13B0` (3e f0 80 fb).
- `0x439DC068` BL -> `0x439F13B0` (15 f0 a2 f9).

## Helper windows

### `0x439F24F0`

```text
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
0x439F2532  01 22       movs r2, #1
0x439F2534  bf f3 5f 8f dmb sy
0x439F2538  53 e8 00 1f ldrex r1, [r3]
0x439F253C  11 44       add r1, r2
0x439F253E  43 e8 00 10 strex r0, r1, [r3]
0x439F2542  90 f0 00 0f teq.w r0, #0
0x439F2546  f7 d1       bne #0x439f2538
0x439F2548  bf f3 5f 8f dmb sy
0x439F254C  30 46       mov r0, r6
0x439F254E  22 68       ldr r2, [r4]
0x439F2550  2a 60       str r2, [r5]
0x439F2552  a8 f7 81 fc bl #0x4399ae58
0x439F2556  08 b9       cbnz r0, #0x439f255c
0x439F2558  28 46       mov r0, r5
0x439F255A  f8 bd       pop {r3, r4, r5, r6, r7, pc}
0x439F255C  04 20       movs r0, #4
```

### `0x439FE298`

```text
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
0x439FE2CC  63 64       str r3, [r4, #0x44]
0x439FE2CE  a3 64       str r3, [r4, #0x48]
0x439FE2D0  e3 64       str r3, [r4, #0x4c]
0x439FE2D2  23 65       str r3, [r4, #0x50]
0x439FE2D4  63 65       str r3, [r4, #0x54]
0x439FE2D6  a3 65       str r3, [r4, #0x58]
0x439FE2D8  e3 65       str r3, [r4, #0x5c]
0x439FE2DA  23 66       str r3, [r4, #0x60]
0x439FE2DC  08 23       movs r3, #8
0x439FE2DE  a2 66       str r2, [r4, #0x68]
0x439FE2E0  63 66       str r3, [r4, #0x64]
0x439FE2E2  f4 f7 05 f9 bl #0x439f24f0
0x439FE2E6  20 46       mov r0, r4
0x439FE2E8  98 bd       pop {r3, r4, r7, pc}
0x439FE2EA  00 bf       nop 
0x439FE2EC  e0 83       strh r0, [r4, #0x1e]
```

### `0x439F2694`

```text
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
0x439F26D0  05 4b       ldr r3, [pc, #0x14]
0x439F26D2  00 af       add r7, sp, #0
0x439F26D4  62 60       str r2, [r4, #4]
0x439F26D6  40 f8 08 1b str r1, [r0], #8
0x439F26DA  a3 60       str r3, [r4, #8]
0x439F26DC  0b f0 56 fe bl #0x439fe38c
0x439F26E0  20 46       mov r0, r4
0x439F26E2  98 bd       pop {r3, r4, r7, pc}
0x439F26E4  3c 80       strh r4, [r7]
0x439F26E6  b5 43       bics r5, r6
0x439F26E8  28 80       strh r0, [r5]
0x439F26EA  b5 43       bics r5, r6
0x439F26EC  01 68       ldr r1, [r0]
0x439F26EE  80 b4       push {r7}
0x439F26F0  00 af       add r7, sp, #0
0x439F26F2  51 f8 0c 3c ldr r3, [r1, #-0xc]
```

### `0x439FE38C`

```text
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
0x439FE3C8  98 b5       push {r3, r4, r7, lr}
0x439FE3CA  04 46       mov r4, r0
0x439FE3CC  00 af       add r7, sp, #0
0x439FE3CE  ff f7 dd ff bl #0x439fe38c
0x439FE3D2  20 46       mov r0, r4
0x439FE3D4  89 f7 a2 ff bl #0x4398831c
0x439FE3D8  20 46       mov r0, r4
0x439FE3DA  98 bd       pop {r3, r4, r7, pc}
0x439FE3DC  80 b4       push {r7}
0x439FE3DE  00 af       add r7, sp, #0
0x439FE3E0  40 68       ldr r0, [r0, #4]
0x439FE3E2  bd 46       mov sp, r7
0x439FE3E4  80 bc       pop {r7}
0x439FE3E6  70 47       bx lr
0x439FE3E8  b0 b5       push {r4, r5, r7, lr}
0x439FE3EA  82 b0       sub sp, #8
```

### `0x43B304D8`

```text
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
0x43B30516  70 b5       push {r4, r5, r6, lr}
0x43B30518  00 f1 14 05 add.w r5, r0, #0x14
0x43B3051C  0e 46       mov r6, r1
0x43B3051E  0f cd       ldm r5!, {r0, r1, r2, r3}
0x43B30520  34 46       mov r4, r6
0x43B30522  0f c4       stm r4!, {r0, r1, r2, r3}
0x43B30524  0f cd       ldm r5!, {r0, r1, r2, r3}
0x43B30526  0f c4       stm r4!, {r0, r1, r2, r3}
0x43B30528  0f cd       ldm r5!, {r0, r1, r2, r3}
0x43B3052A  0f c4       stm r4!, {r0, r1, r2, r3}
0x43B3052C  95 e8 0f 00 ldm.w r5, {r0, r1, r2, r3}
0x43B30530  84 e8 0f 00 stm.w r4, {r0, r1, r2, r3}
0x43B30534  70 bd       pop {r4, r5, r6, pc}
0x43B30536  10 b5       push {r4, lr}
0x43B30538  04 46       mov r4, r0
0x43B3053A  70 f6 d9 f8 bl #0x439a06f0
```

## Current interpretation

Probe 15 is a bounded cross-check of the guard-counter and neighboring function hypotheses. A zero-filled counter location or MOVW/MOVT construction does not by itself identify a synchronization primitive or object lifetime model. The pointer-like words surrounding 0x439F1694 and the static initial byte at 0x43F9AABE are recorded explicitly to prevent instruction-pattern or semantic over-interpretation. No A7 Silent Shutter setter-field consumer is established.

## Limits

- The counter address bytes are shown as they appear in the raw image. Zero bytes do not alone prove startup/runtime initialization or section semantics.
- MOVW/MOVT scans are halfword-aligned pattern scans and can decode instruction-shaped data; validate each pair in coherent code context.
- The 0x439F1694 halfword pattern must be interpreted in the four-byte-aligned data-word context recorded here; a branch-shaped halfword inside a literal pool is not a CFG edge.
- The byte at 0x43F9AABE is reported as stored in the static image; its semantic identity remains unknown.
- Helper function names and roles remain unknown unless independently established from data flow and callers.
- No Silent Shutter setter-field consumer is claimed from address proximity or initialization alone.
- No firmware image is modified, repacked, uploaded, or flashed.
