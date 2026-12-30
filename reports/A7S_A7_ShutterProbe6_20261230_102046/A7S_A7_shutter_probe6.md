# A7 / A7S Silent-Shutter Probe 6

Generated: `2026-12-30T08:20:49+00:00` UTC
Python: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\tools\fwtool-repackaged-pr57\.venv\Scripts\python.exe`
Capstone: `5.0.7`

Read-only static analysis. Firmware images are hash-verified and not modified.

The report concentrates on base-register provenance and wider function context for selected Probe 5 candidates. PUSH-based function entry recovery and register tracing are heuristic; the report deliberately does not equate an offset match with a Silent Shutter consumer.

## A7

Firmware SHA-256: `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`

### Byte-read candidates

| VA | Base register | Calls in local window | Tests in local window |
|---|---|---:|---:|
| `0x435F5DF8` | `r4` | 3 | 0 |
| `0x436FBA26` | `r2` | 0 | 0 |
| `0x437078D2` | `r0` | 4 | 0 |
| `0x437A445E` | `r5` | 0 | 0 |
| `0x437A873C` | `r4` | 0 | 0 |
| `0x437AB48A` | `r4` | 0 | 1 |
| `0x437CA9D4` | `r3` | 0 | 0 |
| `0x43834744` | `r2` | 1 | 1 |
| `0x43838C7C` | `r3` | 0 | 0 |
| `0x43862A78` | `r3` | 0 | 0 |
| `0x43867C38` | `r3` | 0 | 0 |
| `0x43A474A2` | `r0` | 0 | 1 |
| `0x43AAA76A` | `r0` | 4 | 0 |
| `0x43AD796E` | `r5` | 0 | 1 |
| `0x43ADD27A` | `r4` | 0 | 0 |
| `0x43ADD4DA` | `r4` | 0 | 0 |

### highest_score_byte_compare — `0x43834744`

- Candidate: `ldrb.w r0, [r2, #0x220]`
- Base register: `r2`
- Recovered function entry: `0x43834728`
- Backward base-register trace:
  - `r2`: `mov r2, r4` at `0x43834736`
  - `r4`: `ldr r4, [sp, #0x20]` at `0x4383472E`
  - `sp`: `push.w {r4, r5, r6, r7, r8, lr}` at `0x43834728`

```text
0x43834728  2d e9 f0 41  push.w     {r4, r5, r6, r7, r8, lr}
0x4383472C  00 23        movs       r3, #0
0x4383472E  08 9c        ldr        r4, [sp, #0x20]
0x43834730  88 46        mov        r8, r1
0x43834732  40 4d        ldr        r5, [pc, #0x100]
0x43834734  06 46        mov        r6, r0
0x43834736  22 46        mov        r2, r4
0x43834738  a4 f8 8a 32  strh.w     r3, [r4, #0x28a]
0x4383473C  00 23        movs       r3, #0
0x4383473E  90 f8 34 16  ldrb.w     r1, [r0, #0x634]
0x43834742  7d 44        add        r5, pc
0x43834744  92 f8 20 02  ldrb.w     r0, [r2, #0x220]
0x43834748  88 42        cmp        r0, r1
0x4383474A  17 d1        bne        #0x4383477c
0x4383474C  18 27        movs       r7, #0x18
0x4383474E  5f 43        muls       r7, r3, r7
0x43834750  e0 19        adds       r0, r4, r7
0x43834752  e7 19        adds       r7, r4, r7
0x43834754  00 f5 03 70  add.w      r0, r0, #0x20c
0x43834758  9f f2 f7 fd  bl         #0x43ad434a
0x4383475C  b7 f8 14 32  ldrh.w     r3, [r7, #0x214]
0x43834760  a4 f8 9c 32  strh.w     r3, [r4, #0x29c]
0x43834764  b7 f8 16 32  ldrh.w     r3, [r7, #0x216]
0x43834768  63 87        strh       r3, [r4, #0x3a]
0x4383476A  b7 f8 18 32  ldrh.w     r3, [r7, #0x218]
0x4383476E  a3 87        strh       r3, [r4, #0x3c]
0x43834770  d7 f8 1c 32  ldr.w      r3, [r7, #0x21c]
0x43834774  23 64        str        r3, [r4, #0x40]
0x43834776  a4 f8 8a 02  strh.w     r0, [r4, #0x28a]
0x4383477A  03 e0        b          #0x43834784
0x4383477C  01 33        adds       r3, #1
0x4383477E  18 32        adds       r2, #0x18
0x43834780  05 2b        cmp        r3, #5
0x43834782  df d1        bne        #0x43834744
0x43834784  b4 f8 8a 32  ldrh.w     r3, [r4, #0x28a]
0x43834788  23 b9        cbnz       r3, #0x43834794
0x4383478A  b4 f8 8c 32  ldrh.w     r3, [r4, #0x28c]
0x4383478E  a4 f8 8a 32  strh.w     r3, [r4, #0x28a]
0x43834792  01 e0        b          #0x43834798
0x43834794  a4 f8 8c 32  strh.w     r3, [r4, #0x28c]
0x43834798  b4 f8 88 22  ldrh.w     r2, [r4, #0x288]
0x4383479C  b4 f8 8a 32  ldrh.w     r3, [r4, #0x28a]
0x438347A0  b4 f8 1c 11  ldrh.w     r1, [r4, #0x11c]
```

> Function boundaries and backward register origins are heuristic static reconstructions; a plausible PUSH prologue does not prove runtime reachability or object identity.

### byte_value_copied_to_other_object — `0x437AB48A`

- Candidate: `ldrb.w r3, [r4, #0x220]`
- Base register: `r4`
- Recovered function entry: `not recovered`
- Backward base-register trace:
  - No reliable definition chain recovered.

```text
0x437AB38A  1a 8c        ldrh       r2, [r3, #0x20]
0x437AB38C  a8 f8 88 22  strh.w     r2, [r8, #0x288]
0x437AB390  93 f8 b0 30  ldrb.w     r3, [r3, #0xb0]
0x437AB394  84 f8 27 36  strb.w     r3, [r4, #0x627]
0x437AB398  eb 6a        ldr        r3, [r5, #0x2c]
0x437AB39A  d3 f8 a8 20  ldr.w      r2, [r3, #0xa8]
0x437AB39E  58 8c        ldrh       r0, [r3, #0x22]
0x437AB3A0  c4 f8 2c 26  str.w      r2, [r4, #0x62c]
0x437AB3A4  d3 f8 ac 20  ldr.w      r2, [r3, #0xac]
0x437AB3A8  c4 f8 30 26  str.w      r2, [r4, #0x630]
0x437AB3AC  39 f7 a2 f9  bl         #0x436e46f4
0x437AB3B0  df f8 00 39  ldr.w      r3, [pc, #0x900]
0x437AB3B4  f3 58        ldr        r3, [r6, r3]
0x437AB3B6  93 f8 0a 01  ldrb.w     r0, [r3, #0x10a]
0x437AB3BA  3a f7 d1 f9  bl         #0x436e5760
0x437AB3BE  df f8 f8 38  ldr.w      r3, [pc, #0x8f8]
0x437AB3C2  f3 58        ldr        r3, [r6, r3]
0x437AB3C4  9a 46        mov        sl, r3
0x437AB3C6  1a 78        ldrb       r2, [r3]
0x437AB3C8  00 2a        cmp        r2, #0
0x437AB3CA  00 f0 91 80  beq.w      #0x437ab4f0
0x437AB3CE  08 f5 d1 71  add.w      r1, r8, #0x1a2
0x437AB3D2  20 22        movs       r2, #0x20
0x437AB3D4  04 f1 f2 00  add.w      r0, r4, #0xf2
0x437AB3D8  b1 46        mov        sb, r6
0x437AB3DA  ed f1 9e ef  blx        #0x43999318
0x437AB3DE  04 f1 e2 01  add.w      r1, r4, #0xe2
0x437AB3E2  08 22        movs       r2, #8
0x437AB3E4  04 f1 ea 00  add.w      r0, r4, #0xea
0x437AB3E8  ed f1 96 ef  blx        #0x43999318
0x437AB3EC  dd f8 24 c0  ldr.w      ip, [sp, #0x24]
0x437AB3F0  04 f5 8c 73  add.w      r3, r4, #0x118
0x437AB3F4  0c f1 f0 02  add.w      r2, ip, #0xf0
0x437AB3F8  04 f5 90 7c  add.w      ip, r4, #0x120
0x437AB3FC  92 e8 03 00  ldm.w      r2, {r0, r1}
0x437AB400  83 e8 03 00  stm.w      r3, {r0, r1}
0x437AB404  09 98        ldr        r0, [sp, #0x24]
0x437AB406  00 f1 78 0e  add.w      lr, r0, #0x78
0x437AB40A  be e8 0f 00  ldm.w      lr!, {r0, r1, r2, r3}
0x437AB40E  ac e8 0f 00  stm.w      ip!, {r0, r1, r2, r3}
0x437AB412  9e e8 0f 00  ldm.w      lr, {r0, r1, r2, r3}
0x437AB416  8c e8 0f 00  stm.w      ip, {r0, r1, r2, r3}
0x437AB41A  04 f5 a0 7c  add.w      ip, r4, #0x140
0x437AB41E  09 99        ldr        r1, [sp, #0x24]
0x437AB420  01 f1 f8 0e  add.w      lr, r1, #0xf8
0x437AB424  be e8 0f 00  ldm.w      lr!, {r0, r1, r2, r3}
0x437AB428  ac e8 0f 00  stm.w      ip!, {r0, r1, r2, r3}
0x437AB42C  09 9a        ldr        r2, [sp, #0x24]
0x437AB42E  de f8 00 30  ldr.w      r3, [lr]
0x437AB432  02 f1 a0 0e  add.w      lr, r2, #0xa0
0x437AB436  cc f8 00 30  str.w      r3, [ip]
0x437AB43A  04 f5 aa 7c  add.w      ip, r4, #0x154
0x437AB43E  be e8 0f 00  ldm.w      lr!, {r0, r1, r2, r3}
0x437AB442  ac e8 0f 00  stm.w      ip!, {r0, r1, r2, r3}
0x437AB446  be e8 0f 00  ldm.w      lr!, {r0, r1, r2, r3}
0x437AB44A  ac e8 0f 00  stm.w      ip!, {r0, r1, r2, r3}
0x437AB44E  be e8 0f 00  ldm.w      lr!, {r0, r1, r2, r3}
0x437AB452  ac e8 0f 00  stm.w      ip!, {r0, r1, r2, r3}
0x437AB456  9e e8 07 00  ldm.w      lr, {r0, r1, r2}
0x437AB45A  ae 46        mov        lr, r5
0x437AB45C  8c e8 07 00  stm.w      ip, {r0, r1, r2}
0x437AB460  4f f0 00 0c  mov.w      ip, #0
0x437AB464  04 eb 0c 06  add.w      r6, r4, ip
0x437AB468  0b eb 0c 05  add.w      r5, fp, ip
0x437AB46C  06 f5 d4 76  add.w      r6, r6, #0x1a8
0x437AB470  05 f5 a0 75  add.w      r5, r5, #0x140
0x437AB474  0c f1 18 0c  add.w      ip, ip, #0x18
0x437AB478  0f ce        ldm        r6!, {r0, r1, r2, r3}
0x437AB47A  bc f1 78 0f  cmp.w      ip, #0x78
0x437AB47E  0f c5        stm        r5!, {r0, r1, r2, r3}
0x437AB480  96 e8 03 00  ldm.w      r6, {r0, r1}
0x437AB484  85 e8 03 00  stm.w      r5, {r0, r1}
0x437AB488  ec d1        bne        #0x437ab464
0x437AB48A  94 f8 20 32  ldrb.w     r3, [r4, #0x220]
0x437AB48E  4e 46        mov        r6, sb
0x437AB490  75 46        mov        r5, lr
0x437AB492  8b f8 b8 31  strb.w     r3, [fp, #0x1b8]
0x437AB496  df f8 24 38  ldr.w      r3, [pc, #0x824]
0x437AB49A  59 f8 03 30  ldr.w      r3, [sb, r3]
0x437AB49E  93 f8 ca 30  ldrb.w     r3, [r3, #0xca]
0x437AB4A2  01 2b        cmp        r3, #1
0x437AB4A4  24 d1        bne        #0x437ab4f0
0x437AB4A6  04 f5 ec 62  add.w      r2, r4, #0x760
0x437AB4AA  ac f1 78 0c  sub.w      ip, ip, #0x78
0x437AB4AE  02 f1 0c 03  add.w      r3, r2, #0xc
0x437AB4B2  04 32        adds       r2, #4
0x437AB4B4  92 e8 03 00  ldm.w      r2, {r0, r1}
0x437AB4B8  83 e8 03 00  stm.w      r3, {r0, r1}
0x437AB4BC  04 eb 0c 05  add.w      r5, r4, ip
0x437AB4C0  0b eb 0c 06  add.w      r6, fp, ip
0x437AB4C4  05 f5 ee 65  add.w      r5, r5, #0x770
0x437AB4C8  06 f5 03 76  add.w      r6, r6, #0x20c
0x437AB4CC  04 35        adds       r5, #4
0x437AB4CE  0c f1 18 0c  add.w      ip, ip, #0x18
0x437AB4D2  bc f1 78 0f  cmp.w      ip, #0x78
0x437AB4D6  0f cd        ldm        r5!, {r0, r1, r2, r3}
0x437AB4D8  0f c6        stm        r6!, {r0, r1, r2, r3}
0x437AB4DA  95 e8 03 00  ldm.w      r5, {r0, r1}
0x437AB4DE  86 e8 03 00  stm.w      r6, {r0, r1}
0x437AB4E2  eb d1        bne        #0x437ab4bc
0x437AB4E4  94 f8 ec 37  ldrb.w     r3, [r4, #0x7ec]
0x437AB4E8  4e 46        mov        r6, sb
0x437AB4EA  75 46        mov        r5, lr
0x437AB4EC  8b f8 a4 32  strb.w     r3, [fp, #0x2a4]
0x437AB4F0  01 23        movs       r3, #1
0x437AB4F2  00 21        movs       r1, #0
0x437AB4F4  8a f8 00 30  strb.w     r3, [sl]
0x437AB4F8  88 f8 1b 10  strb.w     r1, [r8, #0x1b]
0x437AB4FC  bb f8 c0 21  ldrh.w     r2, [fp, #0x1c0]
0x437AB500  10 b2        sxth       r0, r2
0x437AB502  88 42        cmp        r0, r1
0x437AB504  17 dd        ble        #0x437ab536
0x437AB506  df f8 b8 37  ldr.w      r3, [pc, #0x7b8]
0x437AB50A  bb f8 50 e0  ldrh.w     lr, [fp, #0x50]
0x437AB50E  56 f8 03 c0  ldr.w      ip, [r6, r3]
0x437AB512  bc f8 e8 30  ldrh.w     r3, [ip, #0xe8]
0x437AB516  9e 45        cmp        lr, r3
0x437AB518  0c d3        blo        #0x437ab534
0x437AB51A  bc f8 ea 10  ldrh.w     r1, [ip, #0xea]
0x437AB51E  8e 45        cmp        lr, r1
0x437AB520  09 d2        bhs        #0x437ab536
0x437AB522  c3 eb 0e 0e  rsb        lr, r3, lr
0x437AB526  c9 1a        subs       r1, r1, r3
0x437AB528  00 fb 0e f0  mul        r0, r0, lr
0x437AB52C  b1 f5 30 ff  bl         #0x4355d390
0x437AB530  82 b2        uxth       r2, r0
0x437AB532  00 e0        b          #0x437ab536
0x437AB534  0a 46        mov        r2, r1
0x437AB536  bb f8 bc 31  ldrh.w     r3, [fp, #0x1bc]
0x437AB53A  ab f8 c2 21  strh.w     r2, [fp, #0x1c2]
0x437AB53E  b4 f8 ea 90  ldrh.w     sb, [r4, #0xea]
0x437AB542  ab f8 c0 31  strh.w     r3, [fp, #0x1c0]
0x437AB546  39 f7 ed fb  bl         #0x436e4d24
0x437AB54A  df f8 70 37  ldr.w      r3, [pc, #0x770]
0x437AB54E  f3 58        ldr        r3, [r6, r3]
0x437AB550  1b 8f        ldrh       r3, [r3, #0x38]
0x437AB552  c3 18        adds       r3, r0, r3
0x437AB554  99 45        cmp        sb, r3
0x437AB556  40 f3 3a 87  ble.w      #0x437ac3ce
0x437AB55A  d4 f8 f8 34  ldr.w      r3, [r4, #0x4f8]
0x437AB55E  00 2b        cmp        r3, #0
0x437AB560  40 f0 35 87  bne.w      #0x437ac3ce
0x437AB564  01 33        adds       r3, #1
0x437AB566  84 f8 26 30  strb.w     r3, [r4, #0x26]
0x437AB56A  28 46        mov        r0, r5
0x437AB56C  00 23        movs       r3, #0
0x437AB56E  21 46        mov        r1, r4
0x437AB570  88 f8 1a 30  strb.w     r3, [r8, #0x1a]
0x437AB574  0c f0 ae ff  bl         #0x437b84d4
0x437AB578  2e 9b        ldr        r3, [sp, #0xb8]
0x437AB57A  d4 f8 3c 26  ldr.w      r2, [r4, #0x63c]
0x437AB57E  1a 70        strb       r2, [r3]
0x437AB580  df f8 40 37  ldr.w      r3, [pc, #0x740]
0x437AB584  f3 58        ldr        r3, [r6, r3]
0x437AB586  1b 78        ldrb       r3, [r3]
0x437AB588  2b b1        cbz        r3, #0x437ab596
```

> Function boundaries and backward register origins are heuristic static reconstructions; a plausible PUSH prologue does not prove runtime reachability or object identity.

### byte_field_in_adjacent_field_copy — `0x437078D2`

- Candidate: `ldrb.w r3, [r0, #0x220]`
- Base register: `r0`
- Recovered function entry: `not recovered`
- Backward base-register trace:
  - No reliable definition chain recovered.

```text
0x437077D2  fe f7 0f fc  bl         #0x43705ff4
0x437077D6  90 f8 0b 32  ldrb.w     r3, [r0, #0x20b]
0x437077DA  ab 71        strb       r3, [r5, #6]
0x437077DC  fe f7 0a fc  bl         #0x43705ff4
0x437077E0  90 f8 0a 32  ldrb.w     r3, [r0, #0x20a]
0x437077E4  eb 71        strb       r3, [r5, #7]
0x437077E6  fe f7 05 fc  bl         #0x43705ff4
0x437077EA  90 f8 0d 32  ldrb.w     r3, [r0, #0x20d]
0x437077EE  2b 70        strb       r3, [r5]
0x437077F0  fe f7 00 fc  bl         #0x43705ff4
0x437077F4  90 f8 0c 32  ldrb.w     r3, [r0, #0x20c]
0x437077F8  6b 70        strb       r3, [r5, #1]
0x437077FA  fe f7 fb fb  bl         #0x43705ff4
0x437077FE  90 f8 0f 32  ldrb.w     r3, [r0, #0x20f]
0x43707802  ab 70        strb       r3, [r5, #2]
0x43707804  fe f7 f6 fb  bl         #0x43705ff4
0x43707808  90 f8 0e 32  ldrb.w     r3, [r0, #0x20e]
0x4370780C  00 f0 1f bc  b.w        #0x4370804e
0x43707810  fe f7 f0 fb  bl         #0x43705ff4
0x43707814  90 f8 11 32  ldrb.w     r3, [r0, #0x211]
0x43707818  2b 71        strb       r3, [r5, #4]
0x4370781A  fe f7 eb fb  bl         #0x43705ff4
0x4370781E  90 f8 10 32  ldrb.w     r3, [r0, #0x210]
0x43707822  6b 71        strb       r3, [r5, #5]
0x43707824  fe f7 e6 fb  bl         #0x43705ff4
0x43707828  90 f8 13 32  ldrb.w     r3, [r0, #0x213]
0x4370782C  ab 71        strb       r3, [r5, #6]
0x4370782E  fe f7 e1 fb  bl         #0x43705ff4
0x43707832  90 f8 12 32  ldrb.w     r3, [r0, #0x212]
0x43707836  eb 71        strb       r3, [r5, #7]
0x43707838  fe f7 dc fb  bl         #0x43705ff4
0x4370783C  90 f8 15 32  ldrb.w     r3, [r0, #0x215]
0x43707840  2b 70        strb       r3, [r5]
0x43707842  fe f7 d7 fb  bl         #0x43705ff4
0x43707846  90 f8 14 32  ldrb.w     r3, [r0, #0x214]
0x4370784A  6b 70        strb       r3, [r5, #1]
0x4370784C  fe f7 d2 fb  bl         #0x43705ff4
0x43707850  90 f8 17 32  ldrb.w     r3, [r0, #0x217]
0x43707854  ab 70        strb       r3, [r5, #2]
0x43707856  fe f7 cd fb  bl         #0x43705ff4
0x4370785A  90 f8 16 32  ldrb.w     r3, [r0, #0x216]
0x4370785E  f6 e3        b          #0x4370804e
0x43707860  fe f7 c8 fb  bl         #0x43705ff4
0x43707864  90 f8 19 32  ldrb.w     r3, [r0, #0x219]
0x43707868  2b 71        strb       r3, [r5, #4]
0x4370786A  fe f7 c3 fb  bl         #0x43705ff4
0x4370786E  90 f8 18 32  ldrb.w     r3, [r0, #0x218]
0x43707872  6b 71        strb       r3, [r5, #5]
0x43707874  fe f7 be fb  bl         #0x43705ff4
0x43707878  90 f8 1b 32  ldrb.w     r3, [r0, #0x21b]
0x4370787C  ab 71        strb       r3, [r5, #6]
0x4370787E  fe f7 b9 fb  bl         #0x43705ff4
0x43707882  90 f8 1a 32  ldrb.w     r3, [r0, #0x21a]
0x43707886  eb 71        strb       r3, [r5, #7]
0x43707888  fe f7 b4 fb  bl         #0x43705ff4
0x4370788C  90 f8 1d 32  ldrb.w     r3, [r0, #0x21d]
0x43707890  2b 70        strb       r3, [r5]
0x43707892  fe f7 af fb  bl         #0x43705ff4
0x43707896  90 f8 1c 32  ldrb.w     r3, [r0, #0x21c]
0x4370789A  6b 70        strb       r3, [r5, #1]
0x4370789C  fe f7 aa fb  bl         #0x43705ff4
0x437078A0  90 f8 09 32  ldrb.w     r3, [r0, #0x209]
0x437078A4  ab 70        strb       r3, [r5, #2]
0x437078A6  fe f7 a5 fb  bl         #0x43705ff4
0x437078AA  90 f8 08 32  ldrb.w     r3, [r0, #0x208]
0x437078AE  ce e3        b          #0x4370804e
0x437078B0  fe f7 a0 fb  bl         #0x43705ff4
0x437078B4  90 f8 1f 32  ldrb.w     r3, [r0, #0x21f]
0x437078B8  2b 71        strb       r3, [r5, #4]
0x437078BA  fe f7 9b fb  bl         #0x43705ff4
0x437078BE  90 f8 1e 32  ldrb.w     r3, [r0, #0x21e]
0x437078C2  6b 71        strb       r3, [r5, #5]
0x437078C4  fe f7 96 fb  bl         #0x43705ff4
0x437078C8  90 f8 21 32  ldrb.w     r3, [r0, #0x221]
0x437078CC  ab 71        strb       r3, [r5, #6]
0x437078CE  fe f7 91 fb  bl         #0x43705ff4
0x437078D2  90 f8 20 32  ldrb.w     r3, [r0, #0x220]
0x437078D6  eb 71        strb       r3, [r5, #7]
0x437078D8  fe f7 8c fb  bl         #0x43705ff4
0x437078DC  90 f8 23 32  ldrb.w     r3, [r0, #0x223]
0x437078E0  2b 70        strb       r3, [r5]
0x437078E2  fe f7 87 fb  bl         #0x43705ff4
0x437078E6  90 f8 22 32  ldrb.w     r3, [r0, #0x222]
0x437078EA  6b 70        strb       r3, [r5, #1]
0x437078EC  fe f7 82 fb  bl         #0x43705ff4
0x437078F0  90 f8 25 32  ldrb.w     r3, [r0, #0x225]
0x437078F4  ab 70        strb       r3, [r5, #2]
0x437078F6  fe f7 7d fb  bl         #0x43705ff4
0x437078FA  90 f8 24 32  ldrb.w     r3, [r0, #0x224]
0x437078FE  a6 e3        b          #0x4370804e
0x43707900  fe f7 78 fb  bl         #0x43705ff4
0x43707904  90 f8 27 32  ldrb.w     r3, [r0, #0x227]
0x43707908  2b 71        strb       r3, [r5, #4]
0x4370790A  fe f7 73 fb  bl         #0x43705ff4
0x4370790E  90 f8 26 32  ldrb.w     r3, [r0, #0x226]
0x43707912  6b 71        strb       r3, [r5, #5]
0x43707914  fe f7 6e fb  bl         #0x43705ff4
0x43707918  90 f8 29 32  ldrb.w     r3, [r0, #0x229]
0x4370791C  ab 71        strb       r3, [r5, #6]
0x4370791E  fe f7 69 fb  bl         #0x43705ff4
0x43707922  90 f8 28 32  ldrb.w     r3, [r0, #0x228]
0x43707926  eb 71        strb       r3, [r5, #7]
0x43707928  fe f7 64 fb  bl         #0x43705ff4
0x4370792C  90 f8 2b 32  ldrb.w     r3, [r0, #0x22b]
0x43707930  2b 70        strb       r3, [r5]
0x43707932  fe f7 5f fb  bl         #0x43705ff4
0x43707936  90 f8 2a 32  ldrb.w     r3, [r0, #0x22a]
0x4370793A  6b 70        strb       r3, [r5, #1]
0x4370793C  fe f7 5a fb  bl         #0x43705ff4
0x43707940  90 f8 2d 32  ldrb.w     r3, [r0, #0x22d]
0x43707944  ab 70        strb       r3, [r5, #2]
0x43707946  fe f7 55 fb  bl         #0x43705ff4
0x4370794A  90 f8 2c 32  ldrb.w     r3, [r0, #0x22c]
0x4370794E  7e e3        b          #0x4370804e
0x43707950  fe f7 50 fb  bl         #0x43705ff4
0x43707954  90 f8 2f 32  ldrb.w     r3, [r0, #0x22f]
0x43707958  2b 71        strb       r3, [r5, #4]
0x4370795A  fe f7 4b fb  bl         #0x43705ff4
0x4370795E  90 f8 2e 32  ldrb.w     r3, [r0, #0x22e]
0x43707962  6b 71        strb       r3, [r5, #5]
0x43707964  fe f7 46 fb  bl         #0x43705ff4
0x43707968  90 f8 31 32  ldrb.w     r3, [r0, #0x231]
0x4370796C  ab 71        strb       r3, [r5, #6]
0x4370796E  fe f7 41 fb  bl         #0x43705ff4
0x43707972  90 f8 30 32  ldrb.w     r3, [r0, #0x230]
0x43707976  eb 71        strb       r3, [r5, #7]
0x43707978  fe f7 3c fb  bl         #0x43705ff4
0x4370797C  90 f8 33 32  ldrb.w     r3, [r0, #0x233]
0x43707980  2b 70        strb       r3, [r5]
0x43707982  fe f7 37 fb  bl         #0x43705ff4
0x43707986  90 f8 32 32  ldrb.w     r3, [r0, #0x232]
0x4370798A  6b 70        strb       r3, [r5, #1]
0x4370798C  fe f7 32 fb  bl         #0x43705ff4
0x43707990  90 f8 1f 32  ldrb.w     r3, [r0, #0x21f]
0x43707994  ab 70        strb       r3, [r5, #2]
0x43707996  fe f7 2d fb  bl         #0x43705ff4
0x4370799A  90 f8 1e 32  ldrb.w     r3, [r0, #0x21e]
0x4370799E  56 e3        b          #0x4370804e
0x437079A0  fe f7 28 fb  bl         #0x43705ff4
0x437079A4  90 f8 35 32  ldrb.w     r3, [r0, #0x235]
0x437079A8  2b 71        strb       r3, [r5, #4]
0x437079AA  fe f7 23 fb  bl         #0x43705ff4
0x437079AE  90 f8 34 32  ldrb.w     r3, [r0, #0x234]
0x437079B2  6b 71        strb       r3, [r5, #5]
0x437079B4  fe f7 1e fb  bl         #0x43705ff4
0x437079B8  90 f8 37 32  ldrb.w     r3, [r0, #0x237]
0x437079BC  ab 71        strb       r3, [r5, #6]
0x437079BE  fe f7 19 fb  bl         #0x43705ff4
0x437079C2  90 f8 36 32  ldrb.w     r3, [r0, #0x236]
0x437079C6  eb 71        strb       r3, [r5, #7]
0x437079C8  fe f7 14 fb  bl         #0x43705ff4
0x437079CC  90 f8 39 32  ldrb.w     r3, [r0, #0x239]
0x437079D0  2b 70        strb       r3, [r5]
```

> Function boundaries and backward register origins are heuristic static reconstructions; a plausible PUSH prologue does not prove runtime reachability or object identity.

### byte_field_in_adjacent_field_compare — `0x435F5DF8`

- Candidate: `ldrb.w r1, [r4, #0x220]`
- Base register: `r4`
- Recovered function entry: `0x435F5D34`
- Backward base-register trace:
  - `r4`: `ldr r4, [r0, #0x2c]` at `0x435F5D44`
  - `r0`: `ldr r0, [r0, #4]` at `0x435F5D38`

```text
0x435F5D8C  d4 f8 fc 11  ldr.w      r1, [r4, #0x1fc]
0x435F5D90  78 44        add        r0, pc
0x435F5D92  b8 f7 25 f8  bl         #0x435adde0
0x435F5D96  4a 48        ldr        r0, [pc, #0x128]
0x435F5D98  94 f8 00 12  ldrb.w     r1, [r4, #0x200]
0x435F5D9C  78 44        add        r0, pc
0x435F5D9E  b8 f7 1f f8  bl         #0x435adde0
0x435F5DA2  48 48        ldr        r0, [pc, #0x120]
0x435F5DA4  d4 f8 04 12  ldr.w      r1, [r4, #0x204]
0x435F5DA8  78 44        add        r0, pc
0x435F5DAA  b8 f7 19 f8  bl         #0x435adde0
0x435F5DAE  46 48        ldr        r0, [pc, #0x118]
0x435F5DB0  94 f8 08 12  ldrb.w     r1, [r4, #0x208]
0x435F5DB4  78 44        add        r0, pc
0x435F5DB6  b8 f7 13 f8  bl         #0x435adde0
0x435F5DBA  44 48        ldr        r0, [pc, #0x110]
0x435F5DBC  d4 f8 0c 12  ldr.w      r1, [r4, #0x20c]
0x435F5DC0  78 44        add        r0, pc
0x435F5DC2  b8 f7 0d f8  bl         #0x435adde0
0x435F5DC6  42 48        ldr        r0, [pc, #0x108]
0x435F5DC8  94 f8 10 12  ldrb.w     r1, [r4, #0x210]
0x435F5DCC  78 44        add        r0, pc
0x435F5DCE  b8 f7 07 f8  bl         #0x435adde0
0x435F5DD2  40 48        ldr        r0, [pc, #0x100]
0x435F5DD4  d4 f8 14 12  ldr.w      r1, [r4, #0x214]
0x435F5DD8  78 44        add        r0, pc
0x435F5DDA  b8 f7 01 f8  bl         #0x435adde0
0x435F5DDE  3e 48        ldr        r0, [pc, #0xf8]
0x435F5DE0  94 f8 18 12  ldrb.w     r1, [r4, #0x218]
0x435F5DE4  78 44        add        r0, pc
0x435F5DE6  b7 f7 fb ff  bl         #0x435adde0
0x435F5DEA  3c 48        ldr        r0, [pc, #0xf0]
0x435F5DEC  d4 f8 1c 12  ldr.w      r1, [r4, #0x21c]
0x435F5DF0  78 44        add        r0, pc
0x435F5DF2  b7 f7 f5 ff  bl         #0x435adde0
0x435F5DF6  3a 48        ldr        r0, [pc, #0xe8]
0x435F5DF8  94 f8 20 12  ldrb.w     r1, [r4, #0x220]
0x435F5DFC  78 44        add        r0, pc
0x435F5DFE  b7 f7 ef ff  bl         #0x435adde0
0x435F5E02  38 48        ldr        r0, [pc, #0xe0]
0x435F5E04  d4 f8 24 12  ldr.w      r1, [r4, #0x224]
0x435F5E08  78 44        add        r0, pc
0x435F5E0A  b7 f7 e9 ff  bl         #0x435adde0
0x435F5E0E  36 48        ldr        r0, [pc, #0xd8]
0x435F5E10  94 f8 28 12  ldrb.w     r1, [r4, #0x228]
0x435F5E14  78 44        add        r0, pc
0x435F5E16  b7 f7 e3 ff  bl         #0x435adde0
0x435F5E1A  34 48        ldr        r0, [pc, #0xd0]
0x435F5E1C  d4 f8 2c 12  ldr.w      r1, [r4, #0x22c]
0x435F5E20  78 44        add        r0, pc
0x435F5E22  b7 f7 dd ff  bl         #0x435adde0
0x435F5E26  32 48        ldr        r0, [pc, #0xc8]
0x435F5E28  94 f8 30 12  ldrb.w     r1, [r4, #0x230]
0x435F5E2C  78 44        add        r0, pc
0x435F5E2E  b7 f7 d7 ff  bl         #0x435adde0
0x435F5E32  30 48        ldr        r0, [pc, #0xc0]
0x435F5E34  d4 f8 34 12  ldr.w      r1, [r4, #0x234]
0x435F5E38  78 44        add        r0, pc
0x435F5E3A  b7 f7 d1 ff  bl         #0x435adde0
0x435F5E3E  2e 48        ldr        r0, [pc, #0xb8]
0x435F5E40  94 f8 38 12  ldrb.w     r1, [r4, #0x238]
0x435F5E44  78 44        add        r0, pc
0x435F5E46  b7 f7 cb ff  bl         #0x435adde0
0x435F5E4A  2c 48        ldr        r0, [pc, #0xb0]
0x435F5E4C  d4 f8 3c 12  ldr.w      r1, [r4, #0x23c]
0x435F5E50  78 44        add        r0, pc
0x435F5E52  b7 f7 c5 ff  bl         #0x435adde0
0x435F5E56  2a 48        ldr        r0, [pc, #0xa8]
```

> Function boundaries and backward register origins are heuristic static reconstructions; a plausible PUSH prologue does not prove runtime reachability or object identity.

### representative_vtable_dispatch_false_positive — `0x4368CD60`

- Candidate: `ldr.w r3, [r3, #0x220]`
- Base register: `r3`
- Recovered function entry: `0x4368CD5A`
- Backward base-register trace:
  - `r3`: incoming argument register

```text
0x4368CD5A  2d e9 f7 43  push.w     {r0, r1, r2, r4, r5, r6, r7, r8, sb, lr}
0x4368CD5E  08 46        mov        r0, r1
0x4368CD60  d3 f8 20 32  ldr.w      r3, [r3, #0x220]
0x4368CD64  0c 46        mov        r4, r1
0x4368CD66  98 47        blx        r3
0x4368CD68  93 4f        ldr        r7, [pc, #0x24c]
0x4368CD6A  7f 44        add        r7, pc
0x4368CD6C  43 78        ldrb       r3, [r0, #1]
0x4368CD6E  81 46        mov        sb, r0
0x4368CD70  01 2b        cmp        r3, #1
0x4368CD72  06 d0        beq        #0x4368cd82
0x4368CD74  20 46        mov        r0, r4
0x4368CD76  00 21        movs       r1, #0
0x4368CD78  ef f7 ac fa  bl         #0x4367c2d4
0x4368CD7C  20 46        mov        r0, r4
0x4368CD7E  ef f7 c1 fb  bl         #0x4367c504
0x4368CD82  99 f8 05 30  ldrb.w     r3, [sb, #5]
0x4368CD86  01 2b        cmp        r3, #1
0x4368CD88  23 68        ldr        r3, [r4]
0x4368CD8A  3a d0        beq        #0x4368ce02
0x4368CD8C  d3 f8 d4 33  ldr.w      r3, [r3, #0x3d4]
0x4368CD90  20 46        mov        r0, r4
0x4368CD92  98 47        blx        r3
0x4368CD94  f2 f3 ff fc  bl         #0x43a7f796
0x4368CD98  23 68        ldr        r3, [r4]
0x4368CD9A  30 b1        cbz        r0, #0x4368cdaa
0x4368CD9C  87 4d        ldr        r5, [pc, #0x21c]
0x4368CD9E  20 46        mov        r0, r4
0x4368CDA0  d3 f8 60 36  ldr.w      r3, [r3, #0x660]
0x4368CDA4  98 47        blx        r3
0x4368CDA6  7d 44        add        r5, pc
0x4368CDA8  05 e0        b          #0x4368cdb6
0x4368CDAA  d3 f8 64 36  ldr.w      r3, [r3, #0x664]
0x4368CDAE  20 46        mov        r0, r4
```

> Function boundaries and backward register origins are heuristic static reconstructions; a plausible PUSH prologue does not prove runtime reachability or object identity.

### second_vtable_dispatch_false_positive — `0x4368D318`

- Candidate: `ldr.w r3, [r3, #0x220]`
- Base register: `r3`
- Recovered function entry: `0x4368D268`
- Backward base-register trace:
  - `r3`: `ldr r3, [r6]` at `0x4368D314`
  - `r6`: `mov r6, r2` at `0x4368D270`
  - `r2`: incoming argument register

```text
0x4368D2BC  98 47        blx        r3
0x4368D2BE  f2 f3 6a fa  bl         #0x43a7f796
0x4368D2C2  d8 b1        cbz        r0, #0x4368d2fc
0x4368D2C4  33 68        ldr        r3, [r6]
0x4368D2C6  30 46        mov        r0, r6
0x4368D2C8  d3 f8 34 34  ldr.w      r3, [r3, #0x434]
0x4368D2CC  98 47        blx        r3
0x4368D2CE  f2 f3 62 fa  bl         #0x43a7f796
0x4368D2D2  98 b1        cbz        r0, #0x4368d2fc
0x4368D2D4  33 68        ldr        r3, [r6]
0x4368D2D6  30 46        mov        r0, r6
0x4368D2D8  d3 f8 e4 34  ldr.w      r3, [r3, #0x4e4]
0x4368D2DC  98 47        blx        r3
0x4368D2DE  18 4b        ldr        r3, [pc, #0x60]
0x4368D2E0  01 97        str        r7, [sp, #4]
0x4368D2E2  7b 44        add        r3, pc
0x4368D2E4  53 f8 20 30  ldr.w      r3, [r3, r0, lsl #2]
0x4368D2E8  30 46        mov        r0, r6
0x4368D2EA  02 93        str        r3, [sp, #8]
0x4368D2EC  33 68        ldr        r3, [r6]
0x4368D2EE  d3 f8 b8 35  ldr.w      r3, [r3, #0x5b8]
0x4368D2F2  98 47        blx        r3
0x4368D2F4  03 90        str        r0, [sp, #0xc]
0x4368D2F6  01 a8        add        r0, sp, #4
0x4368D2F8  dd f7 c0 f8  bl         #0x4366a47c
0x4368D2FC  20 46        mov        r0, r4
0x4368D2FE  31 46        mov        r1, r6
0x4368D300  ff f7 22 ff  bl         #0x4368d148
0x4368D304  31 46        mov        r1, r6
0x4368D306  20 46        mov        r0, r4
0x4368D308  fd f3 60 ff  bl         #0x43a8b1cc
0x4368D30C  31 46        mov        r1, r6
0x4368D30E  20 46        mov        r0, r4
0x4368D310  ff f7 22 fd  bl         #0x4368cd58
0x4368D314  33 68        ldr        r3, [r6]
0x4368D316  30 46        mov        r0, r6
0x4368D318  d3 f8 20 32  ldr.w      r3, [r3, #0x220]
0x4368D31C  98 47        blx        r3
0x4368D31E  03 7b        ldrb       r3, [r0, #0xc]
0x4368D320  02 3b        subs       r3, #2
0x4368D322  01 2b        cmp        r3, #1
0x4368D324  04 d8        bhi        #0x4368d330
0x4368D326  20 46        mov        r0, r4
0x4368D328  29 46        mov        r1, r5
0x4368D32A  32 46        mov        r2, r6
0x4368D32C  ff f7 64 fe  bl         #0x4368cff8
0x4368D330  20 46        mov        r0, r4
0x4368D332  ff f7 99 fe  bl         #0x4368d068
0x4368D336  01 20        movs       r0, #1
0x4368D338  07 b0        add        sp, #0x1c
0x4368D33A  f0 bd        pop        {r4, r5, r6, r7, pc}
0x4368D33C  6c 06        lsls       r4, r5, #0x19
0x4368D33E  78 00        lsls       r0, r7, #1
0x4368D340  72 0a        lsrs       r2, r6, #9
0x4368D342  4d 00        lsls       r5, r1, #1
0x4368D344  03 78        ldrb       r3, [r0]
0x4368D346  70 b5        push       {r4, r5, r6, lr}
0x4368D348  06 46        mov        r6, r0
0x4368D34A  86 b0        sub        sp, #0x18
0x4368D34C  0d 46        mov        r5, r1
0x4368D34E  23 b1        cbz        r3, #0x4368d35a
0x4368D350  d6 f7 ce fc  bl         #0x43663cf0
0x4368D354  29 46        mov        r1, r5
0x4368D356  fc f3 78 fa  bl         #0x43a8984a
0x4368D35A  00 23        movs       r3, #0
0x4368D35C  95 f8 d7 10  ldrb.w     r1, [r5, #0xd7]
0x4368D360  2a 46        mov        r2, r5
0x4368D362  1c 46        mov        r4, r3
```

> Function boundaries and backward register origins are heuristic static reconstructions; a plausible PUSH prologue does not prove runtime reachability or object identity.

## A7S

Firmware SHA-256: `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e`

### Byte-read candidates

| VA | Base register | Calls in local window | Tests in local window |
|---|---|---:|---:|
| `0x435FBDC0` | `r4` | 1 | 0 |
| `0x4361537E` | `r5` | 1 | 0 |
| `0x43625D10` | `r4` | 0 | 1 |
| `0x43649E6C` | `r4` | 1 | 0 |
| `0x4372FE68` | `r3` | 0 | 0 |
| `0x4372FFDA` | `r3` | 0 | 0 |
| `0x437300E2` | `r3` | 0 | 0 |
| `0x4373A6D4` | `r0` | 4 | 0 |
| `0x4377FE36` | `r7` | 0 | 0 |
| `0x437C60BE` | `r5` | 0 | 0 |
| `0x437EA614` | `r3` | 0 | 0 |
| `0x43849788` | `r4` | 0 | 0 |
| `0x438897B4` | `r3` | 0 | 0 |
| `0x438A666E` | `r4` | 3 | 0 |
| `0x438E9D0C` | `r3` | 0 | 0 |
| `0x43A69E42` | `r6` | 2 | 0 |
| `0x43AF4FEA` | `r0` | 0 | 0 |
| `0x43B0A1E8` | `r3` | 0 | 0 |

### capture_path_converter_call — `0x43813E90`

- Candidate: `ldr.w r0, [r3, #0x250]`
- Base register: `r3`
- Recovered function entry: `0x43813D90`
- Backward base-register trace:
  - `r3`: `ldr r3, [r5]` at `0x43813E8C`
  - `r5`: `mov r5, r0` at `0x43813DE4`
  - `r0`: `ldr r0, [r3, #0x78]` at `0x43813DD4`
  - `r3`: `add.w r3, r4, #0x4b00` at `0x43813DD0`
  - `r4`: `mov r4, r0` at `0x43813D94`
  - `r0`: incoming argument register

```text
0x43813E20  04 f5 90 46  add.w      r6, r4, #0x4800
0x43813E24  29 46        mov        r1, r5
0x43813E26  fc f7 25 f9  bl         #0x43810074
0x43813E2A  06 f1 7c 00  add.w      r0, r6, #0x7c
0x43813E2E  29 46        mov        r1, r5
0x43813E30  e1 f2 26 fe  bl         #0x43af5a80
0x43813E34  06 f1 4c 00  add.w      r0, r6, #0x4c
0x43813E38  29 46        mov        r1, r5
0x43813E3A  01 f3 59 f8  bl         #0x43b14ef0
0x43813E3E  04 f5 8c 50  add.w      r0, r4, #0x1180
0x43813E42  10 aa        add        r2, sp, #0x40
0x43813E44  3b 46        mov        r3, r7
0x43813E46  28 30        adds       r0, #0x28
0x43813E48  29 46        mov        r1, r5
0x43813E4A  4f f0 2f ff  bl         #0x43863cac
0x43813E4E  29 46        mov        r1, r5
0x43813E50  06 f1 e8 00  add.w      r0, r6, #0xe8
0x43813E54  f9 f2 43 fe  bl         #0x43b0dade
0x43813E58  04 f5 5e 50  add.w      r0, r4, #0x3780
0x43813E5C  54 30        adds       r0, #0x54
0x43813E5E  59 f3 11 ff  bl         #0x43b6dc84
0x43813E62  04 f5 92 40  add.w      r0, r4, #0x4900
0x43813E66  d4 30        adds       r0, #0xd4
0x43813E68  29 46        mov        r1, r5
0x43813E6A  e2 f2 5e fb  bl         #0x43af652a
0x43813E6E  04 f1 34 03  add.w      r3, r4, #0x34
0x43813E72  20 46        mov        r0, r4
0x43813E74  00 93        str        r3, [sp]
0x43813E76  04 f1 22 01  add.w      r1, r4, #0x22
0x43813E7A  04 f1 38 03  add.w      r3, r4, #0x38
0x43813E7E  04 f1 2c 02  add.w      r2, r4, #0x2c
0x43813E82  01 93        str        r3, [sp, #4]
0x43813E84  04 f1 28 03  add.w      r3, r4, #0x28
0x43813E88  13 f0 f6 f9  bl         #0x43827278
0x43813E8C  2b 68        ldr        r3, [r5]
0x43813E8E  21 46        mov        r1, r4
0x43813E90  d3 f8 50 02  ldr.w      r0, [r3, #0x250]
0x43813E94  8a f7 b6 fe  bl         #0x4379ec04
0x43813E98  02 28        cmp        r0, #2
0x43813E9A  c4 f8 8c 07  str.w      r0, [r4, #0x78c]
0x43813E9E  02 d1        bne        #0x43813ea6
0x43813EA0  01 23        movs       r3, #1
0x43813EA2  c4 f8 48 37  str.w      r3, [r4, #0x748]
0x43813EA6  ab 68        ldr        r3, [r5, #8]
0x43813EA8  20 46        mov        r0, r4
0x43813EAA  00 26        movs       r6, #0
0x43813EAC  93 f8 c4 21  ldrb.w     r2, [r3, #0x1c4]
0x43813EB0  84 f8 d4 24  strb.w     r2, [r4, #0x4d4]
0x43813EB4  93 f8 c5 31  ldrb.w     r3, [r3, #0x1c5]
0x43813EB8  84 f8 d5 34  strb.w     r3, [r4, #0x4d5]
0x43813EBC  13 f0 16 ff  bl         #0x43827cec
0x43813EC0  04 f5 9e 43  add.w      r3, r4, #0x4f00
0x43813EC4  04 f5 96 40  add.w      r0, r4, #0x4b00
0x43813EC8  d4 f8 04 11  ldr.w      r1, [r4, #0x104]
0x43813ECC  83 f8 f6 60  strb.w     r6, [r3, #0xf6]
0x43813ED0  c4 30        adds       r0, #0xc4
0x43813ED2  e2 6b        ldr        r2, [r4, #0x3c]
0x43813ED4  11 f0 1e fd  bl         #0x43825914
0x43813ED8  a3 19        adds       r3, r4, r6
0x43813EDA  02 36        adds       r6, #2
0x43813EDC  03 f5 94 43  add.w      r3, r3, #0x4a00
0x43813EE0  6a 2e        cmp        r6, #0x6a
0x43813EE2  4f f0 ff 32  mov.w      r2, #-1
0x43813EE6  a3 f8 fc 20  strh.w     r2, [r3, #0xfc]
0x43813EEA  f5 d1        bne        #0x43813ed8
0x43813EEC  04 f5 9c 43  add.w      r3, r4, #0x4e00
0x43813EF0  6a 3e        subs       r6, #0x6a
0x43813EF2  83 f8 64 60  strb.w     r6, [r3, #0x64]
```

> Function boundaries and backward register origins are heuristic static reconstructions; a plausible PUSH prologue does not prove runtime reachability or object identity.

### converter_call_probe4_anchor — `0x437B6F70`

- Candidate: `ldr.w r0, [r3, #0x250]`
- Base register: `r3`
- Recovered function entry: `not recovered`
- Backward base-register trace:
  - No reliable definition chain recovered.

```text
0x437B6E70  e4 37        adds       r7, #0xe4
0x437B6E72  04 20        movs       r0, #4
0x437B6E74  42 f2 3c 01  movw       r1, #0x203c
0x437B6E78  3f f1 f4 fc  bl         #0x438f6864
0x437B6E7C  ef 4b        ldr        r3, [pc, #0x3bc]
0x437B6E7E  d7 f8 dc 27  ldr.w      r2, [r7, #0x7dc]
0x437B6E82  7b 44        add        r3, pc
0x437B6E84  1a 60        str        r2, [r3]
0x437B6E86  ee 4b        ldr        r3, [pc, #0x3b8]
0x437B6E88  d7 f8 e4 27  ldr.w      r2, [r7, #0x7e4]
0x437B6E8C  7b 44        add        r3, pc
0x437B6E8E  1a 60        str        r2, [r3]
0x437B6E90  ec 4b        ldr        r3, [pc, #0x3b0]
0x437B6E92  7b 44        add        r3, pc
0x437B6E94  1b 78        ldrb       r3, [r3]
0x437B6E96  00 2b        cmp        r3, #0
0x437B6E98  62 d1        bne        #0x437b6f60
0x437B6E9A  eb 4b        ldr        r3, [pc, #0x3ac]
0x437B6E9C  7b 44        add        r3, pc
0x437B6E9E  1b 88        ldrh       r3, [r3]
0x437B6EA0  b3 f5 8d 7f  cmp.w      r3, #0x11a
0x437B6EA4  0f d0        beq        #0x437b6ec6
0x437B6EA6  b3 f5 8c 7f  cmp.w      r3, #0x118
0x437B6EAA  0c d0        beq        #0x437b6ec6
0x437B6EAC  b3 f5 81 7f  cmp.w      r3, #0x102
0x437B6EB0  09 d0        beq        #0x437b6ec6
0x437B6EB2  40 f2 1b 12  movw       r2, #0x11b
0x437B6EB6  93 42        cmp        r3, r2
0x437B6EB8  05 d0        beq        #0x437b6ec6
0x437B6EBA  02 3a        subs       r2, #2
0x437B6EBC  93 42        cmp        r3, r2
0x437B6EBE  02 d0        beq        #0x437b6ec6
0x437B6EC0  12 3a        subs       r2, #0x12
0x437B6EC2  93 42        cmp        r3, r2
0x437B6EC4  4c d1        bne        #0x437b6f60
0x437B6EC6  e1 4b        ldr        r3, [pc, #0x384]
0x437B6EC8  7b 44        add        r3, pc
0x437B6ECA  1b 68        ldr        r3, [r3]
0x437B6ECC  d3 f8 8c 31  ldr.w      r3, [r3, #0x18c]
0x437B6ED0  01 2b        cmp        r3, #1
0x437B6ED2  41 d1        bne        #0x437b6f58
0x437B6ED4  00 21        movs       r1, #0
0x437B6ED6  09 22        movs       r2, #9
0x437B6ED8  ff a8        add        r0, sp, #0x3fc
0x437B6EDA  fd f1 90 e8  blx        #0x439b3ffc
0x437B6EDE  dc 4b        ldr        r3, [pc, #0x370]
0x437B6EE0  0d f5 84 60  add.w      r0, sp, #0x420
0x437B6EE4  44 f2 d4 02  movw       r2, #0x40d4
0x437B6EE8  7b 44        add        r3, pc
0x437B6EEA  04 30        adds       r0, #4
0x437B6EEC  ad f8 fe 23  strh.w     r2, [sp, #0x3fe]
0x437B6EF0  d3 f8 e0 37  ldr.w      r3, [r3, #0x7e0]
0x437B6EF4  8d f8 04 34  strb.w     r3, [sp, #0x404]
0x437B6EF8  05 23        movs       r3, #5
0x437B6EFA  8d f8 fc 33  strb.w     r3, [sp, #0x3fc]
0x437B6EFE  f5 f5 a5 fe  bl         #0x435acc4c
0x437B6F02  8e a8        add        r0, sp, #0x238
0x437B6F04  f5 f5 54 f9  bl         #0x435ac1b0
0x437B6F08  8e a8        add        r0, sp, #0x238
0x437B6F0A  89 49        ldr        r1, [pc, #0x224]
0x437B6F0C  78 f2 6a f9  bl         #0x43a2f1e4
0x437B6F10  01 46        mov        r1, r0
0x437B6F12  10 b1        cbz        r0, #0x437b6f1a
0x437B6F14  cf 48        ldr        r0, [pc, #0x33c]
0x437B6F16  78 44        add        r0, pc
0x437B6F18  14 e0        b          #0x437b6f44
0x437B6F1A  8e a8        add        r0, sp, #0x238
0x437B6F1C  ff a9        add        r1, sp, #0x3fc
0x437B6F1E  09 22        movs       r2, #9
0x437B6F20  f5 f5 58 f9  bl         #0x435ac1d4
0x437B6F24  01 46        mov        r1, r0
0x437B6F26  10 b1        cbz        r0, #0x437b6f2e
0x437B6F28  cb 48        ldr        r0, [pc, #0x32c]
0x437B6F2A  78 44        add        r0, pc
0x437B6F2C  0a e0        b          #0x437b6f44
0x437B6F2E  0d f5 84 60  add.w      r0, sp, #0x420
0x437B6F32  7f 49        ldr        r1, [pc, #0x1fc]
0x437B6F34  04 30        adds       r0, #4
0x437B6F36  8e aa        add        r2, sp, #0x238
0x437B6F38  f5 f5 78 ff  bl         #0x435ace2c
0x437B6F3C  01 46        mov        r1, r0
0x437B6F3E  18 b1        cbz        r0, #0x437b6f48
0x437B6F40  c6 48        ldr        r0, [pc, #0x318]
0x437B6F42  78 44        add        r0, pc
0x437B6F44  40 f1 e6 f8  bl         #0x438f7114
0x437B6F48  8e a8        add        r0, sp, #0x238
0x437B6F4A  f5 f5 25 f9  bl         #0x435ac198
0x437B6F4E  0d f5 84 60  add.w      r0, sp, #0x420
0x437B6F52  04 30        adds       r0, #4
0x437B6F54  f5 f5 6e fe  bl         #0x435acc34
0x437B6F58  c1 4b        ldr        r3, [pc, #0x304]
0x437B6F5A  01 22        movs       r2, #1
0x437B6F5C  7b 44        add        r3, pc
0x437B6F5E  1a 70        strb       r2, [r3]
0x437B6F60  df f8 00 93  ldr.w      sb, [pc, #0x300]
0x437B6F64  00 21        movs       r1, #0
0x437B6F66  c0 4f        ldr        r7, [pc, #0x300]
0x437B6F68  f9 44        add        sb, pc
0x437B6F6A  7f 44        add        r7, pc
0x437B6F6C  d9 f8 00 30  ldr.w      r3, [sb]
0x437B6F70  d3 f8 50 02  ldr.w      r0, [r3, #0x250]
0x437B6F74  e7 f7 46 fe  bl         #0x4379ec04
0x437B6F78  07 f5 ba 51  add.w      r1, r7, #0x1740
0x437B6F7C  2c 31        adds       r1, #0x2c
0x437B6F7E  c7 f8 e8 07  str.w      r0, [r7, #0x7e8]
0x437B6F82  48 46        mov        r0, sb
0x437B6F84  97 f7 52 f9  bl         #0x4374e22c
0x437B6F88  97 f8 38 38  ldrb.w     r3, [r7, #0x838]
0x437B6F8C  c3 f3 01 13  ubfx       r3, r3, #4, #2
0x437B6F90  01 2b        cmp        r3, #1
0x437B6F92  00 f0 83 80  beq.w      #0x437b709c
0x437B6F96  02 2b        cmp        r3, #2
0x437B6F98  3c d1        bne        #0x437b7014
0x437B6F9A  d9 f8 04 20  ldr.w      r2, [sb, #4]
0x437B6F9E  d9 f8 00 30  ldr.w      r3, [sb]
0x437B6FA2  11 69        ldr        r1, [r2, #0x10]
0x437B6FA4  1a 6a        ldr        r2, [r3, #0x20]
0x437B6FA6  91 42        cmp        r1, r2
0x437B6FA8  2f d1        bne        #0x437b700a
0x437B6FAA  da 69        ldr        r2, [r3, #0x1c]
0x437B6FAC  59 6a        ldr        r1, [r3, #0x24]
0x437B6FAE  c7 f8 e4 25  str.w      r2, [r7, #0x5e4]
0x437B6FB2  9a 6a        ldr        r2, [r3, #0x28]
0x437B6FB4  c7 f8 f0 15  str.w      r1, [r7, #0x5f0]
0x437B6FB8  d9 6a        ldr        r1, [r3, #0x2c]
0x437B6FBA  c7 f8 e8 25  str.w      r2, [r7, #0x5e8]
0x437B6FBE  c7 f8 f4 15  str.w      r1, [r7, #0x5f4]
0x437B6FC2  19 6b        ldr        r1, [r3, #0x30]
0x437B6FC4  c7 f8 f8 15  str.w      r1, [r7, #0x5f8]
0x437B6FC8  59 6b        ldr        r1, [r3, #0x34]
0x437B6FCA  c7 f8 fc 15  str.w      r1, [r7, #0x5fc]
0x437B6FCE  b7 f8 38 18  ldrh.w     r1, [r7, #0x838]
0x437B6FD2  11 f4 e0 7f  tst.w      r1, #0x1c0
0x437B6FD6  c1 f3 82 10  ubfx       r0, r1, #6, #3
0x437B6FDA  13 d1        bne        #0x437b7004
0x437B6FDC  01 2a        cmp        r2, #1
0x437B6FDE  87 f8 ec 05  strb.w     r0, [r7, #0x5ec]
0x437B6FE2  12 d1        bne        #0x437b700a
0x437B6FE4  d3 f8 5c 35  ldr.w      r3, [r3, #0x55c]
0x437B6FE8  01 2b        cmp        r3, #1
0x437B6FEA  02 d1        bne        #0x437b6ff2
0x437B6FEC  d7 f8 a4 37  ldr.w      r3, [r7, #0x7a4]
0x437B6FF0  5b b1        cbz        r3, #0x437b700a
0x437B6FF2  9e 4b        ldr        r3, [pc, #0x278]
0x437B6FF4  7b 44        add        r3, pc
0x437B6FF6  93 f8 19 28  ldrb.w     r2, [r3, #0x819]
0x437B6FFA  32 b9        cbnz       r2, #0x437b700a
0x437B6FFC  01 32        adds       r2, #1
0x437B6FFE  83 f8 ec 25  strb.w     r2, [r3, #0x5ec]
0x437B7002  02 e0        b          #0x437b700a
0x437B7004  00 23        movs       r3, #0
0x437B7006  87 f8 ec 35  strb.w     r3, [r7, #0x5ec]
0x437B700A  99 4b        ldr        r3, [pc, #0x264]
0x437B700C  7b 44        add        r3, pc
0x437B700E  d3 f8 90 24  ldr.w      r2, [r3, #0x490]
0x437B7012  40 e0        b          #0x437b7096
0x437B7014  fb 69        ldr        r3, [r7, #0x1c]
0x437B7016  48 46        mov        r0, sb
0x437B7018  c7 f8 e4 35  str.w      r3, [r7, #0x5e4]
0x437B701C  bb 6a        ldr        r3, [r7, #0x28]
0x437B701E  c7 f8 e8 35  str.w      r3, [r7, #0x5e8]
0x437B7022  00 23        movs       r3, #0
0x437B7024  87 f8 ec 35  strb.w     r3, [r7, #0x5ec]
0x437B7028  c7 f8 f4 35  str.w      r3, [r7, #0x5f4]
0x437B702C  d9 f8 00 30  ldr.w      r3, [sb]
0x437B7030  1a 6b        ldr        r2, [r3, #0x30]
0x437B7032  5b 6b        ldr        r3, [r3, #0x34]
0x437B7034  c7 f8 f8 25  str.w      r2, [r7, #0x5f8]
0x437B7038  c7 f8 fc 35  str.w      r3, [r7, #0x5fc]
0x437B703C  01 f0 8c f9  bl         #0x437b8358
0x437B7040  10 b1        cbz        r0, #0x437b7048
0x437B7042  d7 f8 78 34  ldr.w      r3, [r7, #0x478]
0x437B7046  00 e0        b          #0x437b704a
0x437B7048  3b 6d        ldr        r3, [r7, #0x50]
0x437B704A  03 2b        cmp        r3, #3
0x437B704C  12 d8        bhi        #0x437b7074
0x437B704E  df e8 03 f0  tbb        [pc, r3]
0x437B7052  02 0a        lsrs       r2, r0, #8
0x437B7054  06 0d        lsrs       r6, r0, #0x14
0x437B7056  87 4b        ldr        r3, [pc, #0x21c]
0x437B7058  00 22        movs       r2, #0
0x437B705A  7b 44        add        r3, pc
0x437B705C  15 e0        b          #0x437b708a
0x437B705E  86 4b        ldr        r3, [pc, #0x218]
0x437B7060  02 22        movs       r2, #2
0x437B7062  7b 44        add        r3, pc
0x437B7064  11 e0        b          #0x437b708a
0x437B7066  85 4b        ldr        r3, [pc, #0x214]
0x437B7068  7b 44        add        r3, pc
0x437B706A  0d e0        b          #0x437b7088
0x437B706C  84 4b        ldr        r3, [pc, #0x210]
0x437B706E  04 22        movs       r2, #4
```

> Function boundaries and backward register origins are heuristic static reconstructions; a plausible PUSH prologue does not prove runtime reachability or object identity.

### other_high_score_field_candidate — `0x437CB526`

- Candidate: `ldr.w r0, [r4, #0x250]`
- Base register: `r4`
- Recovered function entry: `not recovered`
- Backward base-register trace:
  - No reliable definition chain recovered.

```text
0x437CB426  4f f0 ff 31  mov.w      r1, #-1
0x437CB42A  7b 44        add        r3, pc
0x437CB42C  18 70        strb       r0, [r3]
0x437CB42E  4c 4b        ldr        r3, [pc, #0x130]
0x437CB430  7b 44        add        r3, pc
0x437CB432  19 80        strh       r1, [r3]
0x437CB434  84 f8 9a 75  strb.w     r7, [r4, #0x59a]
0x437CB438  03 9b        ldr        r3, [sp, #0xc]
0x437CB43A  1a 78        ldrb       r2, [r3]
0x437CB43C  12 b3        cbz        r2, #0x437cb484
0x437CB43E  20 46        mov        r0, r4
0x437CB440  22 f3 74 fb  bl         #0x43aedb2c
0x437CB444  38 b9        cbnz       r0, #0x437cb456
0x437CB446  b3 68        ldr        r3, [r6, #8]
0x437CB448  d3 f8 dc 01  ldr.w      r0, [r3, #0x1dc]
0x437CB44C  22 f3 a6 fa  bl         #0x43aed99c
0x437CB450  07 46        mov        r7, r0
0x437CB452  00 28        cmp        r0, #0
0x437CB454  67 d0        beq        #0x437cb526
0x437CB456  43 4b        ldr        r3, [pc, #0x10c]
0x437CB458  01 22        movs       r2, #1
0x437CB45A  7b 44        add        r3, pc
0x437CB45C  14 e0        b          #0x437cb488
0x437CB45E  73 68        ldr        r3, [r6, #4]
0x437CB460  db 6b        ldr        r3, [r3, #0x3c]
0x437CB462  01 2b        cmp        r3, #1
0x437CB464  11 d1        bne        #0x437cb48a
0x437CB466  40 4b        ldr        r3, [pc, #0x100]
0x437CB468  7b 44        add        r3, pc
0x437CB46A  1f 70        strb       r7, [r3]
0x437CB46C  0d e0        b          #0x437cb48a
0x437CB46E  23 88        ldrh       r3, [r4]
0x437CB470  a3 f5 48 73  sub.w      r3, r3, #0x320
0x437CB474  05 3b        subs       r3, #5
0x437CB476  9b b2        uxth       r3, r3
0x437CB478  01 2b        cmp        r3, #1
0x437CB47A  06 d9        bls        #0x437cb48a
0x437CB47C  3b 4b        ldr        r3, [pc, #0xec]
0x437CB47E  7b 44        add        r3, pc
0x437CB480  18 70        strb       r0, [r3]
0x437CB482  02 e0        b          #0x437cb48a
0x437CB484  3a 4b        ldr        r3, [pc, #0xe8]
0x437CB486  7b 44        add        r3, pc
0x437CB488  1a 70        strb       r2, [r3]
0x437CB48A  3a 4b        ldr        r3, [pc, #0xe8]
0x437CB48C  7b 44        add        r3, pc
0x437CB48E  18 78        ldrb       r0, [r3]
0x437CB490  40 f7 92 fc  bl         #0x4370bdb8
0x437CB494  03 98        ldr        r0, [sp, #0xc]
0x437CB496  b5 f8 d8 70  ldrh.w     r7, [r5, #0xd8]
0x437CB49A  43 79        ldrb       r3, [r0, #5]
0x437CB49C  02 2b        cmp        r3, #2
0x437CB49E  30 d1        bne        #0x437cb502
0x437CB4A0  33 68        ldr        r3, [r6]
0x437CB4A2  d3 f8 80 32  ldr.w      r3, [r3, #0x280]
0x437CB4A6  02 2b        cmp        r3, #2
0x437CB4A8  16 d1        bne        #0x437cb4d8
0x437CB4AA  23 7a        ldrb       r3, [r4, #8]
0x437CB4AC  03 2b        cmp        r3, #3
0x437CB4AE  01 d0        beq        #0x437cb4b4
0x437CB4B0  07 2b        cmp        r3, #7
0x437CB4B2  11 d1        bne        #0x437cb4d8
0x437CB4B4  30 4b        ldr        r3, [pc, #0xc0]
0x437CB4B6  7b 44        add        r3, pc
0x437CB4B8  1b 78        ldrb       r3, [r3]
0x437CB4BA  02 2b        cmp        r3, #2
0x437CB4BC  03 d1        bne        #0x437cb4c6
0x437CB4BE  67 b1        cbz        r7, #0x437cb4da
0x437CB4C0  1e 2f        cmp        r7, #0x1e
0x437CB4C2  04 d8        bhi        #0x437cb4ce
0x437CB4C4  00 e0        b          #0x437cb4c8
0x437CB4C6  01 27        movs       r7, #1
0x437CB4C8  01 37        adds       r7, #1
0x437CB4CA  bf b2        uxth       r7, r7
0x437CB4CC  07 e0        b          #0x437cb4de
0x437CB4CE  1f 2f        cmp        r7, #0x1f
0x437CB4D0  05 d1        bne        #0x437cb4de
0x437CB4D2  01 37        adds       r7, #1
0x437CB4D4  01 24        movs       r4, #1
0x437CB4D6  03 e0        b          #0x437cb4e0
0x437CB4D8  00 27        movs       r7, #0
0x437CB4DA  3c 46        mov        r4, r7
0x437CB4DC  00 e0        b          #0x437cb4e0
0x437CB4DE  00 24        movs       r4, #0
0x437CB4E0  26 4b        ldr        r3, [pc, #0x98]
0x437CB4E2  5b f8 03 30  ldr.w      r3, [fp, r3]
0x437CB4E6  1a 78        ldrb       r2, [r3]
0x437CB4E8  1a b1        cbz        r2, #0x437cb4f2
0x437CB4EA  54 1e        subs       r4, r2, #1
0x437CB4EC  00 22        movs       r2, #0
0x437CB4EE  1a 70        strb       r2, [r3]
0x437CB4F0  e4 b2        uxtb       r4, r4
0x437CB4F2  44 b1        cbz        r4, #0x437cb506
0x437CB4F4  95 f8 c2 30  ldrb.w     r3, [r5, #0xc2]
0x437CB4F8  01 2b        cmp        r3, #1
0x437CB4FA  04 d0        beq        #0x437cb506
0x437CB4FC  d7 f7 1e fb  bl         #0x437a2b3c
0x437CB500  01 e0        b          #0x437cb506
0x437CB502  00 27        movs       r7, #0
0x437CB504  3c 46        mov        r4, r7
0x437CB506  32 68        ldr        r2, [r6]
0x437CB508  1d 4b        ldr        r3, [pc, #0x74]
0x437CB50A  d2 f8 80 22  ldr.w      r2, [r2, #0x280]
0x437CB50E  7b 44        add        r3, pc
0x437CB510  a5 f8 d8 70  strh.w     r7, [r5, #0xd8]
0x437CB514  85 f8 da 40  strb.w     r4, [r5, #0xda]
0x437CB518  1a 70        strb       r2, [r3]
0x437CB51A  0d f5 35 7d  add.w      sp, sp, #0x2d4
0x437CB51E  bd e8 f0 8f  pop.w      {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x437CB522  a3 7a        ldrb       r3, [r4, #0xa]
0x437CB524  24 e7        b          #0x437cb370
0x437CB526  d4 f8 50 02  ldr.w      r0, [r4, #0x250]
0x437CB52A  22 f3 37 fa  bl         #0x43aed99c
0x437CB52E  00 28        cmp        r0, #0
0x437CB530  95 d1        bne        #0x437cb45e
0x437CB532  9c e7        b          #0x437cb46e
0x437CB534  74 7f        ldrb       r4, [r6, #0x1d]
0x437CB536  00 00        movs       r0, r0
0x437CB538  ec ad        add        r5, sp, #0x3b0
0x437CB53A  6f 00        lsls       r7, r5, #1
0x437CB53C  bc ad        add        r5, sp, #0x2f0
0x437CB53E  6f 00        lsls       r7, r5, #1
0x437CB540  a2 ad        add        r5, sp, #0x288
0x437CB542  6f 00        lsls       r7, r5, #1
0x437CB544  ad b0        sub        sp, #0xb4
0x437CB546  7d 00        lsls       r5, r7, #1
0x437CB548  93 b0        sub        sp, #0x4c
0x437CB54A  7d 00        lsls       r5, r7, #1
0x437CB54C  8b b0        sub        sp, #0x2c
0x437CB54E  7d 00        lsls       r5, r7, #1
0x437CB550  28 76        strb       r0, [r5, #0x18]
0x437CB552  85 00        lsls       r5, r0, #2
0x437CB554  63 b0        add        sp, #0x18c
0x437CB556  7d 00        lsls       r5, r7, #1
0x437CB558  0e 76        strb       r6, [r1, #0x18]
0x437CB55A  85 00        lsls       r5, r0, #2
0x437CB55C  4f b0        add        sp, #0x13c
0x437CB55E  7d 00        lsls       r5, r7, #1
0x437CB560  fa 75        strb       r2, [r7, #0x17]
0x437CB562  85 00        lsls       r5, r0, #2
0x437CB564  23 b0        add        sp, #0x8c
0x437CB566  7d 00        lsls       r5, r7, #1
0x437CB568  15 b0        add        sp, #0x54
0x437CB56A  7d 00        lsls       r5, r7, #1
0x437CB56C  ff af        add        r7, sp, #0x3fc
0x437CB56E  7d 00        lsls       r5, r7, #1
0x437CB570  f7 af        add        r7, sp, #0x3dc
0x437CB572  7d 00        lsls       r5, r7, #1
0x437CB574  f1 af        add        r7, sp, #0x3c4
0x437CB576  7d 00        lsls       r5, r7, #1
0x437CB578  c8 af        add        r7, sp, #0x320
0x437CB57A  7d 00        lsls       r5, r7, #1
0x437CB57C  ac 90        str        r0, [sp, #0x2b0]
0x437CB57E  00 00        movs       r0, r0
0x437CB580  70 af        add        r7, sp, #0x1c0
0x437CB582  7d 00        lsls       r5, r7, #1
0x437CB584  a0 f5 42 72  sub.w      r2, r0, #0x308
0x437CB588  0b 4b        ldr        r3, [pc, #0x2c]
0x437CB58A  92 b2        uxth       r2, r2
0x437CB58C  7b 44        add        r3, pc
0x437CB58E  02 2a        cmp        r2, #2
0x437CB590  09 d9        bls        #0x437cb5a6
0x437CB592  40 f2 12 32  movw       r2, #0x312
0x437CB596  90 42        cmp        r0, r2
0x437CB598  05 d0        beq        #0x437cb5a6
0x437CB59A  03 32        adds       r2, #3
0x437CB59C  82 1a        subs       r2, r0, r2
0x437CB59E  50 42        rsbs       r0, r2, #0
0x437CB5A0  40 eb 02 00  adc.w      r0, r0, r2
0x437CB5A4  00 e0        b          #0x437cb5a8
0x437CB5A6  01 20        movs       r0, #1
0x437CB5A8  04 4a        ldr        r2, [pc, #0x10]
0x437CB5AA  9b 58        ldr        r3, [r3, r2]
0x437CB5AC  93 f8 7a 30  ldrb.w     r3, [r3, #0x7a]
0x437CB5B0  01 2b        cmp        r3, #1
0x437CB5B2  08 bf        it         eq
0x437CB5B4  00 20        moveq      r0, #0
0x437CB5B6  70 47        bx         lr
0x437CB5B8  b0 8f        ldrh       r0, [r6, #0x3c]
0x437CB5BA  85 00        lsls       r5, r0, #2
0x437CB5BC  e0 04        lsls       r0, r4, #0x13
0x437CB5BE  00 00        movs       r0, r0
0x437CB5C0  f8 b5        push       {r3, r4, r5, r6, r7, lr}
0x437CB5C2  00 23        movs       r3, #0
0x437CB5C4  07 46        mov        r7, r0
0x437CB5C6  a2 f8 ba 36  strh.w     r3, [r2, #0x6ba]
0x437CB5CA  93 86        strh       r3, [r2, #0x34]
0x437CB5CC  0e 46        mov        r6, r1
0x437CB5CE  d3 86        strh       r3, [r2, #0x36]
0x437CB5D0  14 46        mov        r4, r2
0x437CB5D2  b2 f8 98 00  ldrh.w     r0, [r2, #0x98]
0x437CB5D6  7f f0 31 fe  bl         #0x4384b23c
0x437CB5DA  19 4d        ldr        r5, [pc, #0x64]
0x437CB5DC  7d 44        add        r5, pc
0x437CB5DE  01 28        cmp        r0, #1
0x437CB5E0  25 d0        beq        #0x437cb62e
0x437CB5E2  23 6b        ldr        r3, [r4, #0x30]
0x437CB5E4  33 b9        cbnz       r3, #0x437cb5f4
0x437CB5E6  d4 f8 94 32  ldr.w      r3, [r4, #0x294]
0x437CB5EA  17 2b        cmp        r3, #0x17
0x437CB5EC  1f d1        bne        #0x437cb62e
0x437CB5EE  15 4b        ldr        r3, [pc, #0x54]
0x437CB5F0  7b 44        add        r3, pc
0x437CB5F2  06 e0        b          #0x437cb602
0x437CB5F4  03 2b        cmp        r3, #3
0x437CB5F6  13 d1        bne        #0x437cb620
0x437CB5F8  94 f8 70 35  ldrb.w     r3, [r4, #0x570]
0x437CB5FC  5b b9        cbnz       r3, #0x437cb616
0x437CB5FE  12 4b        ldr        r3, [pc, #0x48]
0x437CB600  7b 44        add        r3, pc
0x437CB602  18 78        ldrb       r0, [r3]
0x437CB604  21 46        mov        r1, r4
0x437CB606  3a 46        mov        r2, r7
0x437CB608  33 46        mov        r3, r6
0x437CB60A  21 f3 b7 ff  bl         #0x43aed57c
0x437CB60E  a0 86        strh       r0, [r4, #0x34]
0x437CB610  a4 f8 ba 06  strh.w     r0, [r4, #0x6ba]
0x437CB614  0b e0        b          #0x437cb62e
0x437CB616  00 23        movs       r3, #0
0x437CB618  a3 86        strh       r3, [r4, #0x34]
0x437CB61A  a4 f8 ba 36  strh.w     r3, [r4, #0x6ba]
0x437CB61E  06 e0        b          #0x437cb62e
0x437CB620  0a 4b        ldr        r3, [pc, #0x28]
0x437CB622  21 46        mov        r1, r4
0x437CB624  7b 44        add        r3, pc
```

> Function boundaries and backward register origins are heuristic static reconstructions; a plausible PUSH prologue does not prove runtime reachability or object identity.

## Interpretation constraints

- Byte-load matches at the target displacement remain candidates until their base object is tied to the LIRO setter's state block.
- PUSH-based function-entry recovery and backward register slicing are heuristic; alternative prologues are retained for review.
- The A7S capture-path caller is a structural donor comparison; r3 is loaded indirectly from [r5], so setter-block identity must not be assumed without provenance.
- This probe does not establish that the A7 supports electronic capture or that mechanical curtains can be suppressed.

Full register provenance attempts, alternative prologue candidates, raw instruction contexts, and all byte-read sites are in the JSON report.