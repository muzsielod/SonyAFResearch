# A7 / A7S Silent-Shutter Probe 21 — 0x40E3 code-site and record-handler comparison

Generated: `2026-12-30T14:25:26Z`

Read-only analysis. Both exact-hash-matched `libObj.so` files were inspected.

## Purpose

Probe 20 resolved the A7S 0x40E3 TBH entry to a non-null relocated Thumb handler. Probe 21 traces every whole-.text MOVW #0x40E3 candidate in both libraries and expands the A7S handler record writes.

## A7 command-ID construction sites

- SHA-256: `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`

### THUMB mode

- Valid instructions: `5,272,884`
- Skipped bytes: `24,698`
- MOVW #0x40E3 hits: `3`

#### Hit `0x00CBC784`: `r0, #0x40e3`

```text
0x00CBC766 48 46        mov r0, sb
0x00CBC768 75 f7 a7 ff  bl #0xc326ba
0x00CBC76C 06 46        mov r6, r0
0x00CBC76E 00 28        cmp r0, #0
0x00CBC770 40 f0 96 80  bne.w #0xcbc8a0
0x00CBC774 31 46        mov r1, r6
0x00CBC776 09 22        movs r2, #9
0x00CBC778 38 1d        adds r0, r7, #4
0x00CBC77A d6 f4 48 cd  blx #0x19320c
0x00CBC77E a1 69        ldr r1, [r4, #0x18]
0x00CBC780 3a 1d        adds r2, r7, #4
0x00CBC782 23 69        ldr r3, [r4, #0x10]
0x00CBC784 44 f2 e3 00  movw r0, #0x40e3
0x00CBC788 f8 f7 0e fd  bl #0xcb51a8
0x00CBC78C 20 46        mov r0, r4
0x00CBC78E d5 f0 07 fe  bl #0xd923a0
0x00CBC792 39 1d        adds r1, r7, #4
0x00CBC794 09 22        movs r2, #9
0x00CBC796 33 46        mov r3, r6
0x00CBC798 00 96        str r6, [sp]
0x00CBC79A 7e f7 6d fd  bl #0xc3b278
0x00CBC79E c8 b1        cbz r0, #0xcbc7d4
0x00CBC7A0 d7 f4 46 c9  blx #0x193a30
0x00CBC7A4 49 4b        ldr r3, [pc, #0x124]
0x00CBC7A6 01 21        movs r1, #1
0x00CBC7A8 0a 46        mov r2, r1
0x00CBC7AA 7b 44        add r3, pc
0x00CBC7AC 00 90        str r0, [sp]
0x00CBC7AE 02 20        movs r0, #2
0x00CBC7B0 ff f7 68 ff  bl #0xcbc684
0x00CBC7B4 d7 f4 3c c9  blx #0x193a30
0x00CBC7B8 01 46        mov r1, r0
0x00CBC7BA 45 48        ldr r0, [pc, #0x114]
0x00CBC7BC 78 44        add r0, pc
0x00CBC7BE 61 f0 53 fa  bl #0xd1dc68
0x00CBC7C2 20 46        mov r0, r4
0x00CBC7C4 a1 69        ldr r1, [r4, #0x18]
0x00CBC7C6 4f f2 01 02  movw r2, #0xf001
0x00CBC7CA d5 f0 3f fe  bl #0xd9244c
0x00CBC7CE 4f f6 ff 70  movw r0, #0xffff
```

Nearby prologue candidates: `0x00CBC688, 0x00CBC740`

CFG from `0x00CBC688` reaches hit: **False** (65 instructions)
```text
0x00CBC688 push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x00CBC68C sub sp, #0x28
0x00CBC68E add r7, sp, #0
0x00CBC690 add.w r5, r7, #0x4c
0x00CBC694 mov r8, r0
0x00CBC696 mov sb, r1
0x00CBC698 mov sl, r2
0x00CBC69A ldr fp, [r5], #4
0x00CBC69E add.w r1, r7, #0x20
0x00CBC6A2 ldr r0, [pc, #0x94]
0x00CBC6A4 movs r2, #0x9a
0x00CBC6A6 str r5, [r7, #0x24]
0x00CBC6A8 blx #0x1973f8
0x00CBC6AC mov r6, r0
0x00CBC6AE cmp r0, #0
0x00CBC6B0 bne #0xcbc728
0x00CBC6B2 ldr r4, [r7, #0x20]
0x00CBC6B4 movs r3, #0
0x00CBC6B6 movs r2, #1
0x00CBC6B8 mov r1, r6
0x00CBC6BA mov r0, r7
0x00CBC6BC strh.w r8, [r4, #2]
0x00CBC6C0 mov.w r8, #0x20
0x00CBC6C4 strh r2, [r4]
0x00CBC6C6 movs r2, #0
0x00CBC6C8 str.w sb, [r4, #4]
0x00CBC6CC strd r2, r3, [r4, #8]
0x00CBC6D0 mov r2, r8
0x00CBC6D2 strh.w sl, [r4, #0x10]
0x00CBC6D6 blx #0x19320c
0x00CBC6DA mov r1, r7
0x00CBC6DC ldr r0, [pc, #0x5c]
0x00CBC6DE str.w r8, [r7]
0x00CBC6E2 blx #0x194f94
0x00CBC6E6 ldrd r2, r3, [r7, #0x18]
0x00CBC6EA movs r1, #0x81
0x00CBC6EC add.w r0, r4, #0x14
0x00CBC6F0 strd r2, r3, [r4, #8]
0x00CBC6F4 mov r2, fp
0x00CBC6F6 mov r3, r5
0x00CBC6F8 blx #0x196090
0x00CBC6FC cmp r0, #0
0x00CBC6FE bge #0xcbc70a
0x00CBC700 ldr r1, [r7, #0x20]
0x00CBC702 ldr r0, [pc, #0x34]
0x00CBC704 blx #0x198648
0x00CBC708 b #0xcbc728
0x00CBC728 add.w r7, r7, #0x28
0x00CBC72C mov sp, r7
0x00CBC72E pop.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x00CBC732 add sp, #4
0x00CBC734 bx lr
0x00CBC70A cmp r0, #0x80
0x00CBC70C it ge
0x00CBC70E movs r0, #0x80
0x00CBC710 movs r2, #0xa
0x00CBC712 adds r3, r4, r0
0x00CBC714 adds r0, #1
0x00CBC716 strh r0, [r4, #0x12]
0x00CBC718 strb r2, [r3, #0x14]
0x00CBC71A strb r6, [r3, #0x15]
0x00CBC71C ldr r1, [r7, #0x20]
0x00CBC71E ldr r0, [pc, #0x18]
0x00CBC720 str r0, [r1, #-0x4]
0x00CBC724 blx #0x1992a8
```

CFG from `0x00CBC740` reaches hit: **True** (126 instructions)
```text
0x00CBC740 push.w {r4, r5, r6, r7, r8, sb, sl, lr}
0x00CBC744 sub sp, #0x28
0x00CBC746 add r7, sp, #8
0x00CBC748 mov r4, r0
0x00CBC74A bl #0xc326ce
0x00CBC74E mov sb, r0
0x00CBC750 bl #0xc32640
0x00CBC754 mov r5, r0
0x00CBC756 ldr r0, [r4, #0x18]
0x00CBC758 blx #0x1966c0
0x00CBC75C mov sl, r0
0x00CBC75E ldr r0, [r4, #0x18]
0x00CBC760 blx #0x1959b4
0x00CBC764 mov r8, r0
0x00CBC766 mov r0, sb
0x00CBC768 bl #0xc326ba
0x00CBC76C mov r6, r0
0x00CBC76E cmp r0, #0
0x00CBC770 bne.w #0xcbc8a0
0x00CBC774 mov r1, r6
0x00CBC776 movs r2, #9
0x00CBC778 adds r0, r7, #4
0x00CBC77A blx #0x19320c
0x00CBC77E ldr r1, [r4, #0x18]
0x00CBC780 adds r2, r7, #4
0x00CBC782 ldr r3, [r4, #0x10]
0x00CBC784 movw r0, #0x40e3
0x00CBC788 bl #0xcb51a8
0x00CBC78C mov r0, r4
0x00CBC78E bl #0xd923a0
0x00CBC792 adds r1, r7, #4
0x00CBC794 movs r2, #9
0x00CBC796 mov r3, r6
0x00CBC798 str r6, [sp]
0x00CBC79A bl #0xc3b278
0x00CBC79E cbz r0, #0xcbc7d4
0x00CBC7A0 blx #0x193a30
0x00CBC7A4 ldr r3, [pc, #0x124]
0x00CBC7A6 movs r1, #1
0x00CBC7A8 mov r2, r1
0x00CBC7AA add r3, pc
0x00CBC7AC str r0, [sp]
0x00CBC7AE movs r0, #2
0x00CBC7B0 bl #0xcbc684
0x00CBC7B4 blx #0x193a30
0x00CBC7B8 mov r1, r0
0x00CBC7BA ldr r0, [pc, #0x114]
0x00CBC7BC add r0, pc
0x00CBC7BE bl #0xd1dc68
0x00CBC7C2 mov r0, r4
0x00CBC7C4 ldr r1, [r4, #0x18]
0x00CBC7C6 movw r2, #0xf001
0x00CBC7CA bl #0xd9244c
0x00CBC7CE movw r0, #0xffff
0x00CBC7D2 b #0xcbc8a2
0x00CBC8A0 movs r0, #1
0x00CBC8A2 add.w r7, r7, #0x20
0x00CBC8A6 mov sp, r7
0x00CBC8A8 pop.w {r4, r5, r6, r7, r8, sb, sl, pc}
0x00CBC684 push {r3}
0x00CBC686 movs r3, #0
0x00CBC688 push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x00CBC68C sub sp, #0x28
0x00CBC68E add r7, sp, #0
0x00CBC690 add.w r5, r7, #0x4c
0x00CBC694 mov r8, r0
0x00CBC696 mov sb, r1
0x00CBC698 mov sl, r2
0x00CBC69A ldr fp, [r5], #4
0x00CBC69E add.w r1, r7, #0x20
0x00CBC6A2 ldr r0, [pc, #0x94]
0x00CBC6A4 movs r2, #0x9a
0x00CBC6A6 str r5, [r7, #0x24]
0x00CBC6A8 blx #0x1973f8
0x00CBC6AC mov r6, r0
0x00CBC6AE cmp r0, #0
0x00CBC6B0 bne #0xcbc728
0x00CBC6B2 ldr r4, [r7, #0x20]
0x00CBC6B4 movs r3, #0
0x00CBC6B6 movs r2, #1
```

Calls within 0x60 bytes after the immediate:
- `0x00CBC788` bl `#0xcb51a8`
- `0x00CBC78E` bl `#0xd923a0`
- `0x00CBC79A` bl `#0xc3b278`
- `0x00CBC7A0` blx `#0x193a30`
- `0x00CBC7B0` bl `#0xcbc684`
- `0x00CBC7B4` blx `#0x193a30`
- `0x00CBC7BE` bl `#0xd1dc68`
- `0x00CBC7CA` bl `#0xd9244c`
- `0x00CBC7E2` bl `#0xd1db90`

#### Hit `0x00D28B90`: `r2, #0x40e3`

```text
0x00D28B70 28 46        mov r0, r5
0x00D28B72 a1 69        ldr r1, [r4, #0x18]
0x00D28B74 44 f2 e2 02  movw r2, #0x40e2
0x00D28B78 01 93        str r3, [sp, #4]
0x00D28B7A 47 f2 90 63  movw r3, #0x7690
0x00D28B7E fe f7 55 fc  bl #0xd2742c
0x00D28B82 07 f5 92 63  add.w r3, r7, #0x490
0x00D28B86 06 33        adds r3, #6
0x00D28B88 00 93        str r3, [sp]
0x00D28B8A 23 69        ldr r3, [r4, #0x10]
0x00D28B8C 28 46        mov r0, r5
0x00D28B8E a1 69        ldr r1, [r4, #0x18]
0x00D28B90 44 f2 e3 02  movw r2, #0x40e3
0x00D28B94 01 93        str r3, [sp, #4]
0x00D28B96 47 f2 8e 63  movw r3, #0x768e
0x00D28B9A fe f7 47 fc  bl #0xd2742c
0x00D28B9E 07 f5 92 63  add.w r3, r7, #0x490
0x00D28BA2 0f 33        adds r3, #0xf
0x00D28BA4 00 93        str r3, [sp]
0x00D28BA6 23 69        ldr r3, [r4, #0x10]
0x00D28BA8 28 46        mov r0, r5
0x00D28BAA a1 69        ldr r1, [r4, #0x18]
0x00D28BAC 44 f2 e4 02  movw r2, #0x40e4
0x00D28BB0 01 93        str r3, [sp, #4]
0x00D28BB2 47 f2 92 63  movw r3, #0x7692
0x00D28BB6 fe f7 39 fc  bl #0xd2742c
0x00D28BBA 07 f5 95 63  add.w r3, r7, #0x4a8
0x00D28BBE 00 93        str r3, [sp]
0x00D28BC0 28 46        mov r0, r5
0x00D28BC2 23 69        ldr r3, [r4, #0x10]
0x00D28BC4 44 f2 e5 02  movw r2, #0x40e5
0x00D28BC8 a1 69        ldr r1, [r4, #0x18]
0x00D28BCA 01 93        str r3, [sp, #4]
0x00D28BCC 47 f2 94 63  movw r3, #0x7694
0x00D28BD0 fe f7 2c fc  bl #0xd2742c
0x00D28BD4 07 f5 96 63  add.w r3, r7, #0x4b0
0x00D28BD8 01 33        adds r3, #1
0x00D28BDA 00 93        str r3, [sp]
0x00D28BDC 23 69        ldr r3, [r4, #0x10]
0x00D28BDE 28 46        mov r0, r5
```

Nearby prologue candidates: `none`

Calls within 0x60 bytes after the immediate:
- `0x00D28B9A` bl `#0xd2742c`
- `0x00D28BB6` bl `#0xd2742c`
- `0x00D28BD0` bl `#0xd2742c`
- `0x00D28BEC` bl `#0xd2742c`

#### Hit `0x00D5EDB8`: `r0, #0x40e3`

```text
0x00D5ED94 44 f2 e0 00  movw r0, #0x40e0
0x00D5ED98 56 f7 06 fa  bl #0xcb51a8
0x00D5ED9C 07 f5 90 62  add.w r2, r7, #0x480
0x00D5EDA0 01 32        adds r2, #1
0x00D5EDA2 a1 69        ldr r1, [r4, #0x18]
0x00D5EDA4 23 69        ldr r3, [r4, #0x10]
0x00D5EDA6 44 f2 e2 00  movw r0, #0x40e2
0x00D5EDAA 56 f7 fd f9  bl #0xcb51a8
0x00D5EDAE 07 f5 90 62  add.w r2, r7, #0x480
0x00D5EDB2 a1 69        ldr r1, [r4, #0x18]
0x00D5EDB4 0a 32        adds r2, #0xa
0x00D5EDB6 23 69        ldr r3, [r4, #0x10]
0x00D5EDB8 44 f2 e3 00  movw r0, #0x40e3
0x00D5EDBC 56 f7 f4 f9  bl #0xcb51a8
0x00D5EDC0 07 f5 92 62  add.w r2, r7, #0x490
0x00D5EDC4 a1 69        ldr r1, [r4, #0x18]
0x00D5EDC6 03 32        adds r2, #3
0x00D5EDC8 23 69        ldr r3, [r4, #0x10]
0x00D5EDCA 44 f2 e4 00  movw r0, #0x40e4
0x00D5EDCE 56 f7 eb f9  bl #0xcb51a8
0x00D5EDD2 07 f5 92 62  add.w r2, r7, #0x490
0x00D5EDD6 a1 69        ldr r1, [r4, #0x18]
0x00D5EDD8 0c 32        adds r2, #0xc
0x00D5EDDA 23 69        ldr r3, [r4, #0x10]
0x00D5EDDC 44 f2 e5 00  movw r0, #0x40e5
0x00D5EDE0 56 f7 e2 f9  bl #0xcb51a8
0x00D5EDE4 07 f5 94 62  add.w r2, r7, #0x4a0
0x00D5EDE8 a1 69        ldr r1, [r4, #0x18]
0x00D5EDEA 05 32        adds r2, #5
0x00D5EDEC 23 69        ldr r3, [r4, #0x10]
0x00D5EDEE 44 f2 e6 00  movw r0, #0x40e6
0x00D5EDF2 56 f7 d9 f9  bl #0xcb51a8
0x00D5EDF6 07 f5 94 62  add.w r2, r7, #0x4a0
0x00D5EDFA a1 69        ldr r1, [r4, #0x18]
0x00D5EDFC 0e 32        adds r2, #0xe
0x00D5EDFE 23 69        ldr r3, [r4, #0x10]
0x00D5EE00 44 f2 e7 00  movw r0, #0x40e7
0x00D5EE04 56 f7 d0 f9  bl #0xcb51a8
0x00D5EE08 07 f5 96 62  add.w r2, r7, #0x4b0
0x00D5EE0C a1 69        ldr r1, [r4, #0x18]
```

Nearby prologue candidates: `none`

Calls within 0x60 bytes after the immediate:
- `0x00D5EDBC` bl `#0xcb51a8`
- `0x00D5EDCE` bl `#0xcb51a8`
- `0x00D5EDE0` bl `#0xcb51a8`
- `0x00D5EDF2` bl `#0xcb51a8`
- `0x00D5EE04` bl `#0xcb51a8`
- `0x00D5EE16` bl `#0xcb51a8`

### ARM mode

- Valid instructions: `2,486,890`
- Skipped bytes: `3,703,496`
- MOVW #0x40E3 hits: `1`

#### Hit `0x00B81D4C`: `r6, #0x40e3`

```text
0x00B81D14 15 4a 30 46  shadd16mi r4, r0, r5
0x00B81D18 21 46 7b 60  rsbsvs r4, fp, r1, lsr #12
0x00B81D1C 17 4b eb 58  stmpl fp!, {r0, r1, r2, r4, r8, sb, fp, lr} ^
0x00B81D20 7a 61 04 32  andlo r6, r4, #0x8000001e
0x00B81D24 7a 62 77 32  rsbslo r6, r7, #0xa0000007
0x00B81D28 bb 60 bb 61  ldrhvs r6, [fp, fp]!
0x00B81D2C bb 62 7a 63  cmnvs sl, #0xb000000b
0x00B81D34 3b 46 fc 60  rscsvs r4, ip, fp, lsr r6
0x00B81D38 fc 61 fc 62  rscsvs r6, ip, #252, #2
0x00B81D40 16 cb 00 23  movwhs ip, #0xb16
0x00B81D44 23 71 01 3b  bllo #0xbde1d8
0x00B81D48 20 46 a3 60  adcvs r4, r3, r0, lsr #12
0x00B81D4C e3 60 04 33  movwlo r6, #0x40e3
0x00B81D54 44 07 bd 46  ldrtmi r0, [sp], r4, asr #14
0x00B81D58 f0 bd ff e7  udf #0xfbd0
0x00B81D68 0c 00 00 40  andmi r0, r0, ip
0x00B81D6C 0d 00 00 40  andmi r0, r0, sp
0x00B81D70 ce a9 85 00  addeq sl, r5, lr, asr #19
0x00B81D74 a4 97 00 00  andeq sb, r0, r4, lsr #15
0x00B81D78 c8 3e 57 00  subseq r3, r7, r8, asr #29
0x00B81D7C 60 8b 00 00  andeq r8, r0, r0, ror #22
0x00B81D80 b0 b5 82 b0  strhlt fp, [r2], r0
0x00B81D84 0c 46 17 49  ldmdbmi r7, {r2, r3, sb, sl, lr}
0x00B81D88 02 af 05 46  strmi sl, [r5], -r2, lsl #30
0x00B81D8C 80 6a 79 44  ldrbtmi r6, [sb], #-0xa80
0x00B81D90 0f f6 ac c8  stmgt ip!, {r0, r1, r2, r3, sb, sl, ip, sp, lr, pc}
0x00B81D98 46 ce 80 b2  addlt ip, r0, #0x460
0x00B81D9C fc f7 30 fc  ldc2 p7, c15, [r0], #-0x3f0
0x00B81DA0 b3 20 4f f4  vst4.32 {d18, d19, d20, d21}, [pc:0x100], r3
0x00B81DA8 91 fc 21 46  qadd8mi pc, r1, r1
0x00B81DB0 28 cb 01 46  strmi ip, [r1], -r8, lsr #22
0x00B81DB8 45 13 0b 4a  bmi #0xe46ad4
0x00B81DBC 00 93 b3 20  adcshs sb, r3, r0, lsl #6
0x00B81DC0 0a 4b 7a 44  ldrbtmi r4, [sl], #-0xb0a
0x00B81DC8 0b ff 04 46  strmi pc, [r4], -fp, lsl #30
0x00B81DCC 00 e0 04 46  strmi lr, [r4], -r0
0x00B81DD4 40 f2 47 12  subne pc, r7, #64, #4
0x00B81DD8 fc f7 39 fd  ldc2 p7, c15, [sb, #-0x3f0]!
0x00B81DDC 20 46 bd 46  ldrtmi r4, [sp], r0, lsr #12
0x00B81DE0 b0 bd 00 bf  svclt #0xbdb0
```

Nearby prologue candidates: `none`

## A7S command-ID construction sites

- SHA-256: `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`

### THUMB mode

- Valid instructions: `3,965,944`
- Skipped bytes: `13,536`
- MOVW #0x40E3 hits: `3`

#### Hit `0x0093A0BC`: `r0, #0x40e3`

```text
0x0093A09E 48 46        mov r0, sb
0x0093A0A0 3f f7 67 fb  bl #0x879772
0x0093A0A4 06 46        mov r6, r0
0x0093A0A6 00 28        cmp r0, #0
0x0093A0A8 40 f0 8c 80  bne.w #0x93a1c4
0x0093A0AC 31 46        mov r1, r6
0x0093A0AE 09 22        movs r2, #9
0x0093A0B0 38 1d        adds r0, r7, #4
0x0093A0B2 a7 f7 6c cb  blx #0xe178c
0x0093A0B6 a1 69        ldr r1, [r4, #0x18]
0x0093A0B8 3a 1d        adds r2, r7, #4
0x0093A0BA 23 69        ldr r3, [r4, #0x10]
0x0093A0BC 44 f2 e3 00  movw r0, #0x40e3
0x0093A0C0 f9 f7 1c fa  bl #0x9334fc
0x0093A0C4 20 46        mov r0, r4
0x0093A0C6 c8 f0 6d ff  bl #0xa02fa4
0x0093A0CA 39 1d        adds r1, r7, #4
0x0093A0CC 09 22        movs r2, #9
0x0093A0CE 33 46        mov r3, r6
0x0093A0D0 00 96        str r6, [sp]
0x0093A0D2 47 f7 af fd  bl #0x881c34
0x0093A0D6 78 b1        cbz r0, #0x93a0f8
0x0093A0D8 a7 f7 a0 ce  blx #0xe1e1c
0x0093A0DC 01 46        mov r1, r0
0x0093A0DE 44 48        ldr r0, [pc, #0x110]
0x0093A0E0 78 44        add r0, pc
0x0093A0E2 5e f0 55 fd  bl #0x998b90
0x0093A0E6 20 46        mov r0, r4
0x0093A0E8 a1 69        ldr r1, [r4, #0x18]
0x0093A0EA 4f f2 01 02  movw r2, #0xf001
0x0093A0EE c8 f0 af ff  bl #0xa03050
0x0093A0F2 4f f6 ff 70  movw r0, #0xffff
0x0093A0F6 66 e0        b #0x93a1c6
0x0093A0F8 3b 7b        ldrb r3, [r7, #0xc]
0x0093A0FA ff 22        movs r2, #0xff
0x0093A0FC 07 20        movs r0, #7
0x0093A0FE 39 1d        adds r1, r7, #4
0x0093A100 00 92        str r2, [sp]
0x0093A102 01 93        str r3, [sp, #4]
0x0093A104 13 46        mov r3, r2
```

Nearby prologue candidates: `0x0093A040, 0x0093A064, 0x0093A078`

CFG from `0x0093A040` reaches hit: **False** (12 instructions)
```text
0x0093A040 push {r3, r4, r7, lr}
0x0093A042 mov r4, r0
0x0093A044 ldr r3, [pc, #0x14]
0x0093A046 add r7, sp, #0
0x0093A048 ldr r2, [pc, #0x14]
0x0093A04A add r3, pc
0x0093A04C ldr r3, [r3, r2]
0x0093A04E adds r3, #8
0x0093A050 str r3, [r0]
0x0093A052 bl #0xa032e0
0x0093A056 mov r0, r4
0x0093A058 pop {r3, r4, r7, pc}
```

CFG from `0x0093A064` reaches hit: **False** (20 instructions)
```text
0x0093A064 push {r3, r4, r7, lr}
0x0093A066 mov r4, r0
0x0093A068 add r7, sp, #0
0x0093A06A bl #0x93a040
0x0093A06E mov r0, r4
0x0093A070 blx #0xe09f4
0x0093A074 mov r0, r4
0x0093A076 pop {r3, r4, r7, pc}
0x0093A040 push {r3, r4, r7, lr}
0x0093A042 mov r4, r0
0x0093A044 ldr r3, [pc, #0x14]
0x0093A046 add r7, sp, #0
0x0093A048 ldr r2, [pc, #0x14]
0x0093A04A add r3, pc
0x0093A04C ldr r3, [r3, r2]
0x0093A04E adds r3, #8
0x0093A050 str r3, [r0]
0x0093A052 bl #0xa032e0
0x0093A056 mov r0, r4
0x0093A058 pop {r3, r4, r7, pc}
```

CFG from `0x0093A078` reaches hit: **True** (51 instructions)
```text
0x0093A078 push.w {r4, r5, r6, r7, r8, sb, sl, lr}
0x0093A07C sub sp, #0x28
0x0093A07E add r7, sp, #8
0x0093A080 mov r4, r0
0x0093A082 bl #0x879786
0x0093A086 mov sb, r0
0x0093A088 bl #0x8796f8
0x0093A08C mov r5, r0
0x0093A08E ldr r0, [r4, #0x18]
0x0093A090 blx #0xe3ec8
0x0093A094 mov sl, r0
0x0093A096 ldr r0, [r4, #0x18]
0x0093A098 blx #0xe34f4
0x0093A09C mov r8, r0
0x0093A09E mov r0, sb
0x0093A0A0 bl #0x879772
0x0093A0A4 mov r6, r0
0x0093A0A6 cmp r0, #0
0x0093A0A8 bne.w #0x93a1c4
0x0093A0AC mov r1, r6
0x0093A0AE movs r2, #9
0x0093A0B0 adds r0, r7, #4
0x0093A0B2 blx #0xe178c
0x0093A0B6 ldr r1, [r4, #0x18]
0x0093A0B8 adds r2, r7, #4
0x0093A0BA ldr r3, [r4, #0x10]
0x0093A0BC movw r0, #0x40e3
0x0093A0C0 bl #0x9334fc
0x0093A0C4 mov r0, r4
0x0093A0C6 bl #0xa02fa4
0x0093A0CA adds r1, r7, #4
0x0093A0CC movs r2, #9
0x0093A0CE mov r3, r6
0x0093A0D0 str r6, [sp]
0x0093A0D2 bl #0x881c34
0x0093A0D6 cbz r0, #0x93a0f8
0x0093A0D8 blx #0xe1e1c
0x0093A0DC mov r1, r0
0x0093A0DE ldr r0, [pc, #0x110]
0x0093A0E0 add r0, pc
0x0093A0E2 bl #0x998b90
0x0093A0E6 mov r0, r4
0x0093A0E8 ldr r1, [r4, #0x18]
0x0093A0EA movw r2, #0xf001
0x0093A0EE bl #0xa03050
0x0093A0F2 movw r0, #0xffff
0x0093A0F6 b #0x93a1c6
0x0093A1C4 movs r0, #1
0x0093A1C6 add.w r7, r7, #0x20
0x0093A1CA mov sp, r7
0x0093A1CC pop.w {r4, r5, r6, r7, r8, sb, sl, pc}
```

Calls within 0x60 bytes after the immediate:
- `0x0093A0C0` bl `#0x9334fc`
- `0x0093A0C6` bl `#0xa02fa4`
- `0x0093A0D2` bl `#0x881c34`
- `0x0093A0D8` blx `#0xe1e1c`
- `0x0093A0E2` bl `#0x998b90`
- `0x0093A0EE` bl `#0xa03050`
- `0x0093A106` bl `#0x998ab8`
- `0x0093A110` bl `#0x9e69a4`
- `0x0093A116` bl `#0x9d23d0`

#### Hit `0x009A2FAE`: `r2, #0x40e3`

```text
0x009A2F8E 28 46        mov r0, r5
0x009A2F90 a1 69        ldr r1, [r4, #0x18]
0x009A2F92 44 f2 e2 02  movw r2, #0x40e2
0x009A2F96 01 93        str r3, [sp, #4]
0x009A2F98 47 f2 90 63  movw r3, #0x7690
0x009A2F9C fe f7 70 fc  bl #0x9a1880
0x009A2FA0 07 f5 94 63  add.w r3, r7, #0x4a0
0x009A2FA4 06 33        adds r3, #6
0x009A2FA6 00 93        str r3, [sp]
0x009A2FA8 23 69        ldr r3, [r4, #0x10]
0x009A2FAA 28 46        mov r0, r5
0x009A2FAC a1 69        ldr r1, [r4, #0x18]
0x009A2FAE 44 f2 e3 02  movw r2, #0x40e3
0x009A2FB2 01 93        str r3, [sp, #4]
0x009A2FB4 47 f2 8e 63  movw r3, #0x768e
0x009A2FB8 fe f7 62 fc  bl #0x9a1880
0x009A2FBC 07 f5 94 63  add.w r3, r7, #0x4a0
0x009A2FC0 0f 33        adds r3, #0xf
0x009A2FC2 00 93        str r3, [sp]
0x009A2FC4 23 69        ldr r3, [r4, #0x10]
0x009A2FC6 28 46        mov r0, r5
0x009A2FC8 a1 69        ldr r1, [r4, #0x18]
0x009A2FCA 44 f2 e4 02  movw r2, #0x40e4
0x009A2FCE 01 93        str r3, [sp, #4]
0x009A2FD0 47 f2 92 63  movw r3, #0x7692
0x009A2FD4 fe f7 54 fc  bl #0x9a1880
0x009A2FD8 07 f5 97 63  add.w r3, r7, #0x4b8
0x009A2FDC 00 93        str r3, [sp]
0x009A2FDE 28 46        mov r0, r5
0x009A2FE0 23 69        ldr r3, [r4, #0x10]
0x009A2FE2 44 f2 e5 02  movw r2, #0x40e5
0x009A2FE6 a1 69        ldr r1, [r4, #0x18]
0x009A2FE8 01 93        str r3, [sp, #4]
0x009A2FEA 47 f2 94 63  movw r3, #0x7694
0x009A2FEE fe f7 47 fc  bl #0x9a1880
0x009A2FF2 07 f5 98 63  add.w r3, r7, #0x4c0
0x009A2FF6 01 33        adds r3, #1
0x009A2FF8 00 93        str r3, [sp]
0x009A2FFA 23 69        ldr r3, [r4, #0x10]
0x009A2FFC 28 46        mov r0, r5
```

Nearby prologue candidates: `none`

Calls within 0x60 bytes after the immediate:
- `0x009A2FB8` bl `#0x9a1880`
- `0x009A2FD4` bl `#0x9a1880`
- `0x009A2FEE` bl `#0x9a1880`
- `0x009A300A` bl `#0x9a1880`

#### Hit `0x009D4100`: `r0, #0x40e3`

```text
0x009D40DC 44 f2 e0 00  movw r0, #0x40e0
0x009D40E0 5f f7 0c fa  bl #0x9334fc
0x009D40E4 07 f5 92 62  add.w r2, r7, #0x490
0x009D40E8 01 32        adds r2, #1
0x009D40EA a1 69        ldr r1, [r4, #0x18]
0x009D40EC 23 69        ldr r3, [r4, #0x10]
0x009D40EE 44 f2 e2 00  movw r0, #0x40e2
0x009D40F2 5f f7 03 fa  bl #0x9334fc
0x009D40F6 07 f5 92 62  add.w r2, r7, #0x490
0x009D40FA a1 69        ldr r1, [r4, #0x18]
0x009D40FC 0a 32        adds r2, #0xa
0x009D40FE 23 69        ldr r3, [r4, #0x10]
0x009D4100 44 f2 e3 00  movw r0, #0x40e3
0x009D4104 5f f7 fa f9  bl #0x9334fc
0x009D4108 07 f5 94 62  add.w r2, r7, #0x4a0
0x009D410C a1 69        ldr r1, [r4, #0x18]
0x009D410E 03 32        adds r2, #3
0x009D4110 23 69        ldr r3, [r4, #0x10]
0x009D4112 44 f2 e4 00  movw r0, #0x40e4
0x009D4116 5f f7 f1 f9  bl #0x9334fc
0x009D411A 07 f5 94 62  add.w r2, r7, #0x4a0
0x009D411E a1 69        ldr r1, [r4, #0x18]
0x009D4120 0c 32        adds r2, #0xc
0x009D4122 23 69        ldr r3, [r4, #0x10]
0x009D4124 44 f2 e5 00  movw r0, #0x40e5
0x009D4128 5f f7 e8 f9  bl #0x9334fc
0x009D412C 07 f5 96 62  add.w r2, r7, #0x4b0
0x009D4130 a1 69        ldr r1, [r4, #0x18]
0x009D4132 05 32        adds r2, #5
0x009D4134 23 69        ldr r3, [r4, #0x10]
0x009D4136 44 f2 e6 00  movw r0, #0x40e6
0x009D413A 5f f7 df f9  bl #0x9334fc
0x009D413E 07 f5 96 62  add.w r2, r7, #0x4b0
0x009D4142 a1 69        ldr r1, [r4, #0x18]
0x009D4144 0e 32        adds r2, #0xe
0x009D4146 23 69        ldr r3, [r4, #0x10]
0x009D4148 44 f2 e7 00  movw r0, #0x40e7
0x009D414C 5f f7 d6 f9  bl #0x9334fc
0x009D4150 07 f5 98 62  add.w r2, r7, #0x4c0
0x009D4154 a1 69        ldr r1, [r4, #0x18]
```

Nearby prologue candidates: `none`

Calls within 0x60 bytes after the immediate:
- `0x009D4104` bl `#0x9334fc`
- `0x009D4116` bl `#0x9334fc`
- `0x009D4128` bl `#0x9334fc`
- `0x009D413A` bl `#0x9334fc`
- `0x009D414C` bl `#0x9334fc`
- `0x009D415E` bl `#0x9334fc`

### ARM mode

- Valid instructions: `1,866,852`
- Skipped bytes: `2,947,776`
- MOVW #0x40E3 hits: `1`

#### Hit `0x005369A0`: `r8, #0x40e3`

```text
0x00536960 6b 4b 9e 42  addsmi r4, lr, #0x1ac00
0x00536964 c0 f0 dd 83  bicshi pc, sp, #0xc0
0x00536968 01 33 9e 42  addsmi r3, lr, #0x4000000
0x0053696C 40 f2 fc 80  rscshi pc, ip, r0, asr #4
0x00536970 68 4b 88 e0  add r4, r8, r8, ror #22
0x00536974 68 4b 9e 42  addsmi r4, lr, #104, #22
0x00536978 47 d8 02 3b  bllo #0x5eca9c
0x00536980 f3 80 66 4b  blmi #0x1ed6d54
0x00536988 ef 80 1b d8  ldmdale fp, {r0, r1, r2, r3, r5, r6, r7, pc}
0x0053698C 58 3b 9e 42  addsmi r3, lr, #88, #22
0x00536990 0d d8 01 3b  bllo #0x5ac9cc
0x00536998 e7 80 1a 3b  bllo #0xbd6d3c
0x005369A0 e3 80 04 33  movwlo r8, #0x40e3
0x005369A8 df 80 21 3b  bllo #0xd96d2c
0x005369AC 5f e0 5c 4b  blmi #0x1c6eb30
0x005369B0 9e 42 05 d8  stmdale r5, {r1, r2, r3, r4, r7, sb, lr}
0x005369B4 02 3b 9e 42  addsmi r3, lr, #0x800
0x005369B8 80 f0 d6 80  sbcshi pc, r6, r0, lsl #1
0x005369BC 18 3b 56 e0  subs r3, r6, r8, lsl fp
0x005369C0 58 4b 54 e0  subs r4, r4, r8, asr fp
0x005369C4 58 4b 9e 42  addsmi r4, lr, #88, #22
0x005369C8 00 f0 ce 80  sbchi pc, lr, r0
0x005369CC 0e d8 57 4b  blmi #0x1b2ca0c
0x005369D4 c9 80 01 d8  stmdale r1, {r0, r3, r6, r7, pc}
0x005369D8 55 4b 48 e0  sub r4, r8, r5, asr fp
0x005369DC 55 4b 9e 42  addsmi r4, lr, #0x15400
0x005369E0 69 d0 02 33  movwlo sp, #0x2069
0x005369E8 9c 83 6b e0  mls fp, ip, r3, r8
0x005369EC 52 4b 9e 42  addsmi r4, lr, #0x14800
0x005369F0 05 d8 01 3b  bllo #0x5aca0c
0x005369F8 b7 80 03 3b  bllo #0x616cdc
0x005369FC 37 e0 4f 4b  blmi #0x192eae0
0x00536A04 b1 80 4e 4b  blmi #0x18d6cd0
0x00536A08 31 e0 4e 4b  blmi #0x18eead4
0x00536A10 ab 80 1d d8  ldmdale sp, {r0, r1, r3, r5, r7, pc}
0x00536A14 4c 4b 9e 42  addsmi r4, lr, #76, #22
0x00536A18 0d d8 01 3b  bllo #0x5aca54
0x00536A20 a3 80 4a 4b  blmi #0x17d6cb4
0x00536A28 7c 83 01 33  movwlo r8, #0x137c
0x00536A2C 9e 42 40 f2  vqsub.s8 d20, d16, d14
```

Nearby prologue candidates: `none`

## A7S selected 0x40E3 handler

- Handler pointer slot: `0x00F0042C` (.text)
- Static pointer: `0x00918951` → `0x00918950` (Thumb)
- Relocations at pointer slot: `[{"section": ".rel.dyn", "type": 23, "symbol_index": 0, "symbol_name": null, "symbol_value": null, "raw_word": "0x00918951"}]`

### Conditional record-write interpretation

```json
{
  "handler_start": "0x00918950",
  "input_register_mapping": [
    {
      "register": "r0",
      "origin_at_dispatch_call": "original caller r1; A7S sequence call loads [r4,#0x18] into r1 before entering dispatcher"
    },
    {
      "register": "r1",
      "origin_at_dispatch_call": "original caller r2; pointer to a stack-local argument/descriptor at [r7,#4]"
    },
    {
      "register": "r2",
      "origin_at_dispatch_call": "original caller r3; A7S sequence call loads [r4,#0x10] into r3"
    }
  ],
  "conditional_record_write_path": {
    "conditions": "The return value from helper 0x000E3EC8 for input r0 equals 0x768E OR, on the next check, helper return for saved input r5 equals 0x75E6. These are type/metadata checks; names are not resolved.",
    "writes": [
      {
        "address": "0x009189C4",
        "operation": "movs r3,#5",
        "result": "r3=0x05"
      },
      {
        "address": "0x009189C6",
        "operation": "strb r3,[r4]",
        "record_offset": 0,
        "byte": "0x05"
      },
      {
        "address": "0x009189C8",
        "operation": "subs r3,#0x22",
        "result_low_byte": "0xE3"
      },
      {
        "address": "0x009189CE",
        "operation": "strb r3,[r4,#2]",
        "record_offset": 2,
        "byte": "0xE3"
      },
      {
        "address": "0x009189D2",
        "operation": "adds r3,#0x5D",
        "result_low_byte": "0x40"
      },
      {
        "address": "0x009189D8",
        "operation": "strb r3,[r4,#3]",
        "record_offset": 3,
        "byte": "0x40"
      },
      {
        "address": "0x009189CA",
        "operation": "strb.w r8,[r4,#4]",
        "record_offset": 4,
        "value": "low byte of caller r3"
      },
      {
        "address": "0x009189DE",
        "operation": "lsr.w r3,r8,#8; strb r3,[r4,#5]",
        "record_offset": 5,
        "value": "caller r3 bits 8..15"
      },
      {
        "address": "0x009189E0",
        "operation": "lsr.w r3,r8,#0x10; strb r3,[r4,#6]",
        "record_offset": 6,
        "value": "caller r3 bits 16..23"
      },
      {
        "address": "0x009189E4",
        "operation": "lsr.w r8,r8,#0x18; strb.w r8,[r4,#7]",
        "record_offset": 7,
        "value": "caller r3 bits 24..31"
      }
    ],
    "byte_pattern": "05 ?? E3 40 <four payload bytes> ...",
    "interpretation": "On this checked branch, the selected 0x40E3 handler writes the command identifier as little-endian bytes E3 40 into the supplied record, followed by the four bytes of the caller third argument. This is strong evidence of a registered message-record/serialization handler, not proof of capture hardware action."
  }
}
```

### Handler CFG

```text
0x00918950 2d e9 f0 41  push.w {r4, r5, r6, r7, r8, lr}
0x00918954 00 af        add r7, sp, #0
0x00918956 05 46        mov r5, r0
0x00918958 0c 46        mov r4, r1
0x0091895A 90 46        mov r8, r2
0x0091895C cb f7 b4 ca  blx #0xe3ec8
0x00918960 47 f2 8e 63  movw r3, #0x768e
0x00918964 98 42        cmp r0, r3
0x00918966 2d d0        beq #0x9189c4
0x00918968 28 46        mov r0, r5
0x0091896A cb f7 ae ca  blx #0xe3ec8
0x0091896E 47 f2 e6 53  movw r3, #0x75e6
0x00918972 98 42        cmp r0, r3
0x00918974 26 d0        beq #0x9189c4
0x00918976 28 46        mov r0, r5
0x00918978 cb f7 a6 ca  blx #0xe3ec8
0x0091897C 01 46        mov r1, r0
0x0091897E 1f 48        ldr r0, [pc, #0x7c]
0x00918980 78 44        add r0, pc
0x00918982 13 e0        b #0x9189ac
0x009189C4 05 23        movs r3, #5
0x009189C6 23 70        strb r3, [r4]
0x009189C8 22 3b        subs r3, #0x22
0x009189CA 84 f8 04 80  strb.w r8, [r4, #4]
0x009189CE a3 70        strb r3, [r4, #2]
0x009189D0 28 46        mov r0, r5
0x009189D2 5d 33        adds r3, #0x5d
0x009189D4 49 f6 83 11  movw r1, #0x9983
0x009189D8 e3 70        strb r3, [r4, #3]
0x009189DA 4f ea 18 23  lsr.w r3, r8, #8
0x009189DE 63 71        strb r3, [r4, #5]
0x009189E0 4f ea 18 43  lsr.w r3, r8, #0x10
0x009189E4 4f ea 18 68  lsr.w r8, r8, #0x18
0x009189E8 a3 71        strb r3, [r4, #6]
0x009189EA 84 f8 07 80  strb.w r8, [r4, #7]
0x009189EE 00 26        movs r6, #0
0x009189F0 cb f7 6a cb  blx #0xe40c8
0x009189F4 00 28        cmp r0, #0
0x009189F6 c5 d1        bne #0x918984
0x009189F8 dd e7        b #0x9189b6
0x009189AC 80 f0 f0 f8  bl #0x998b90
0x009189B0 04 20        movs r0, #4
0x009189B2 bd e8 f0 81  pop.w {r4, r5, r6, r7, r8, pc}
0x00918984 c8 f7 f4 ce  blx #0xe1770
0x00918988 b0 f5 8a 6f  cmp.w r0, #0x450
0x0091898C 01 46        mov r1, r0
0x0091898E 04 d0        beq #0x91899a
0x00918990 40 f2 51 43  movw r3, #0x451
0x00918994 98 42        cmp r0, r3
0x00918996 07 d1        bne #0x9189a8
0x00918998 01 e0        b #0x91899e
0x009189B6 13 48        ldr r0, [pc, #0x4c]
0x009189B8 78 44        add r0, pc
0x009189BA 80 f0 e9 f8  bl #0x998b90
0x009189BE 04 20        movs r0, #4
0x009189C0 bd e8 f0 81  pop.w {r4, r5, r6, r7, r8, pc}
0x0091899A 26 72        strb r6, [r4, #8]
0x0091899C 01 e0        b #0x9189a2
0x009189A8 15 48        ldr r0, [pc, #0x54]
0x009189AA 78 44        add r0, pc
0x0091899E 01 23        movs r3, #1
0x009189A0 23 72        strb r3, [r4, #8]
0x009189A2 30 46        mov r0, r6
0x009189A4 bd e8 f0 81  pop.w {r4, r5, r6, r7, r8, pc}
```

## Limits

- Whole-section MOVW hits are candidates until the local instruction context and CFG establish their role.
- Candidate entry prologues are heuristic because these stripped shared objects have no recovered symbol/debug boundaries for these routines.
- A7S static GOT value has an R_ARM_RELATIVE-style relocation (type 23); the loader may rebase it at runtime. The reported static target is the linked-image target.
- The handler record bytes strongly match 0x40E3 serialization on a conditional type-check path; this does not prove command acceptance by the next layer or any capture/sensor effect.
- No firmware or library bytes are modified.
