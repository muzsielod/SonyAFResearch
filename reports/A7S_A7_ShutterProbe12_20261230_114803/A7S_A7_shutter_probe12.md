# A7 / A7S Silent-Shutter Probe 12

Generated: `2026-12-30T09:48:04+00:00` UTC
Python: `3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]`
Capstone: `5.0.7`

Read-only static analysis. Both firmware images passed exact size and SHA-256 checks.

## Question

Probe 11 found a candidate MOVW/MOVT construction of `0x43F9AABE`, a byte store through that address, and a pointer-rich region at `0x43F9AAC0` with a raw pointer slot at `0x43F9F060`. Probe 12 validates surrounding code context, scans references to the slot/base/state field, maps Thumb-tagged table entries, and searches direct BL callers to candidate prologue locations.

## Firmware identity

- A7: `10884172` bytes, SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`
- A7S: `11455416` bytes, SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e`

## Key raw-reference counts

| Target | Address | Raw occurrences |
|---|---:|---:|
| `computed_base_A` | `0x43F9AABE` | 0 |
| `structure_base_B` | `0x43F9AAC0` | 1 |
| `pointer_slot_to_base_B` | `0x43F9F060` | 0 |
| `unaligned_read_A` | `0x43F9AEBE` | 0 |
| `aligned_read_B` | `0x43F9AEC0` | 0 |
| `setter_state_block` | `0x43E2CA2C` | 0 |
| `setter_state_field` | `0x43E2CC4C` | 0 |
| `initializer_candidate` | `0x439F13FE` | 0 |
| `initializer_movw` | `0x439F1400` | 0 |
| `initializer_movt` | `0x439F1408` | 0 |
| `candidate_global_sl` | `0x43EDE75C` | 0 |
| `candidate_global_fp` | `0x43EDE564` | 0 |
| `candidate_global_r3` | `0x43EDE6A8` | 0 |
| `loaded_object_1` | `0x43EEEFB8` | 2 |
| `loaded_object_2` | `0x43DB6BA8` | 1 |
| `loaded_object_3` | `0x43EEC214` | 2 |
| `loaded_value_A` | `0xC21443F1` | 1 |
| `loaded_value_B` | `0x36F843B1` | 1 |
| `loaded_value_C` | `0x355843F4` | 1 |

## Initializer-region inspection

The JSON includes `0x439F13C0..0x439F1540`, candidate PUSH/prologue patterns in the preceding range, and direct BL callsites targeting those candidate starts. A PUSH pattern is not, by itself, a function-boundary proof.

439F13C0  F8 60 00 2D 00 F0 2C 81 4E F2 84 74 01 23 C4 F2  .`.-..,.N..t.#..
439F13D0  ED 34 BF F3 5F 8F 54 E8 00 6F 06 EB 03 01 44 E8  .4.._.T..o....D.
439F13E0  00 16 96 F0 00 0F F6 D1 A1 EB 03 06 BF F3 5F 8F  .............._.
439F13F0  2E B1 F8 68 07 F1 14 07 BD 46 BD E8 F0 8F 9E 49  ...h.....F.....I
439F1400  4A F6 BE 2E 4E F2 5C 7A C4 F2 F9 3E C4 F2 ED 3A  J...N.\z...>...:
439F1410  4F F0 01 08 4E F2 A8 63 8E F8 00 80 CA F8 00 10  O...N..c........
439F1420  0A F1 1C 00 CA F8 04 60 C4 F2 ED 33 CA F8 08 60  .......`...3...`
439F1430  4E F2 64 5B CA F8 0C 60 C4 F2 ED 3B CA F8 10 60  N.d[...`...;...`
439F1440  4E F2 8C 59 CA F8 14 60 C4 F2 ED 39 CA F8 18 60  N..Y...`...9...`
439F1450  09 F1 04 08 B9 60 7B 60 01 F0 4A F8 87 4A 7B 68  .....`{`..J..J{h
439F1460  87 49 CA F8 00 20 4F F0 FF 32 CA F8 24 20 03 F1  .I... O..2..$ ..
439F1470  1C 00 BA 68 CA F8 20 10 9E 60 83 E8 44 00 DE 60  ...h.. ..`..D..`
439F1480  1E 61 5E 61 9E 61 01 F0 33 F8 7B 68 40 F2 88 02  .a^a.a..3.{h@...
439F1490  7A 49 C4 F2 F5 32 0B F1 1C 00 1A 62 BA 68 19 60  zI...2.....b.h.`
439F14A0  4F F0 FF 31 CB F8 08 60 59 62 8B E8 44 00 CB F8  O..1...`Yb..D...
439F14B0  0C 60 CB F8 10 60 CB F8 14 60 CB F8 18 60 01 F0  .`...`...`...`..
439F14C0  17 F8 6E 4A 40 F2 88 0C 4F F0 FF 33 C4 F2 F5 3C  ..nJ@...O..3...<
439F14D0  40 46 0C F1 B0 01 CB F8 00 20 CB F8 20 10 CB F8  @F....... .. ...
439F14E0  24 30 0C F0 D9 FE C8 F8 70 60 88 F8 74 60 40 46  $0......p`..t`@F
439F14F0  88 F8 75 60 51 46 C8 F8 78 60 C8 F8 7C 60 C8 F8  ..u`QF..x`..|`..
439F1500  80 60 C8 F8 84 60 5F 4E 06 F1 14 02 C9 F8 04 20  .`...`_N....... 
439F1510  C9 F8 00 60 01 F0 BE F8 4E F2 18 68 C4 F2 ED 38  ...`....N..h...8
439F1520  08 F1 08 06 C2 46 30 46 0C F0 B6 FE 56 4A 4E F2  .....F0F....VJN.
439F1530  A8 61 00 23 02 F1 14 0E 30 46 C4 F2 ED 31 33 67  .a.#....0F...13g

### Decoded instructions

```text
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
```

## Pointer slot and structure

The data window around `0x43F9F060` contains the slot whose raw value is `0x43F9AAC0`. The structure window begins at `0x43F9AAC0`; entries with the Thumb bit set are inspected as candidate code targets only.

### Thumb-tagged entry candidates

| Slot | Word | Normalized target | First instructions |
|---:|---:|---:|---|
| `0x43F9AAC8` | `0x43A20405` | `0x43A20404` | push {r4, lr}; mov r4, r0; cbnz r1, #0x43a20412 |
| `0x43F9AACC` | `0x43A6AEA1` | `0x43A6AEA0` | movs r1, #4; b.w #0x43a6ae4c; movs r1, #3 |
| `0x43F9AAD4` | `0x43A4868B` | `0x43A4868A` | movs r3, #1; strb.w r3, [r2, #0x154]; ldrb r0, [r1, #1] |
| `0x43F9AADC` | `0x437EF2B9` | `0x437EF2B8` | push {r4, r5, r6, r7, lr}; sub sp, #0x64; mov r6, r0 |
| `0x43F9AAEC` | `0x43C9BBE3` | `0x43C9BBE2` | lsls r0, r0, #4; lsls r1, r0, #4; lsls r2, r0, #8 |
| `0x43F9AB04` | `0x43AB91BB` | `0x43AB91BA` | push {r4, lr}; mov r4, r0; add.w r0, r0, #0x28 |
| `0x43F9AB18` | `0x43A12373` | `0x43A12372` | bx lr; movs r2, #0; str r2, [r0] |
| `0x43F9AB2C` | `0x43AE4487` | `0x43AE4486` | push {r4, lr}; mov r4, r0; bl #0x43ac988c |
| `0x43F9AB34` | `0x43A202CF` | `0x43A202CE` | push {r4, lr}; mov r4, r0; cbnz r1, #0x43a202da |
| `0x43F9AB4C` | `0x43F21ECD` | `0x43F21ECC` | movs r0, r0; movs r0, r0; movs r0, r0 |
| `0x43F9AB50` | `0x43A48843` | `0x43A48842` | movs r3, #1; strb.w r3, [r2, #0x1d4]; ldrb r0, [r1, #1] |
| `0x43F9AB88` | `0x4397EBE5` | `0x4397EBE4` | ldr r3, [pc, #0x14]; ldr r2, [pc, #0x18]; add r3, pc |
| `0x43F9ABA8` | `0x4395AF79` | `0x4395AF78` | push {r0, r1, r2, r3, r4, r5, r6, lr}; mov r5, r1; mov r4, r0 |
| `0x43F9ABB0` | `0x43AE8CDB` | `0x43AE8CDA` | bx lr; push {r4, lr}; movs r0, #0x13 |
| `0x43F9ABB8` | `0x4367154D` | `0x4367154C` | ldr r3, [pc, #0x14]; ldr r2, [pc, #0x18]; add r3, pc |

## PC-relative / MOVW-MOVT references

PC-relative candidate counts: `{"adr16": 0, "ldr_literal16": 1, "ldr_literal32_positive": 0}`.
MOVW/MOVT same-register pair candidates: `7`.
Every code-reference candidate must be checked against its containing function; the scanner also traverses data bytes.

## Interpretation limits

- The initializer candidate and PUSH/prologue candidates come from static pattern recognition; function boundaries and runtime execution are not proven.
- MOVW/MOVT and PC-relative scans traverse instruction and data bytes; every hit requires control-flow validation.
- Thumb-tagged words in the structure are candidate code pointers only; an address inside the image is not proof of an executable function entry.
- Raw occurrences are not code xrefs. Missing static xrefs do not exclude computed, relocated, copied, or dynamic references.
- No structure entry or initializer write is linked to the A7 Silent Shutter setter state block 0x43E2CA2C / field 0x43E2CC4C.
- No firmware image is modified, repacked, uploaded, or flashed by this analysis.

No firmware was modified, repacked, or flashed.
