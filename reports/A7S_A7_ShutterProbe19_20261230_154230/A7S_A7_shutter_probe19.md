# A7 / A7S Silent-Shutter Probe 19 â€” sequence-adjacent CFG and LIRO helper trace

Generated: `2026-12-30T13:42:30Z`

Read-only analysis. Both exact-hash-matched `libObj.so` files were inspected.

## Purpose

Probe 18 recovered the A7 sequence-class vtable and a nearby A7S application routine which loads `0x40E3` before calling `0x9334FC`. Probe 19 follows bounded Thumb control flow from corresponding adjacent routine candidates and disassembles the A7S helper.

## A7 libObj.so

- SHA-256: `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`
- Candidate routine start: `0x00CBC684`
- CFG decoded instructions: `67`
- Basic blocks: `3`
- Direct calls: `6`
- `MOVW #0x40E3` hits in CFG: `0`

### Candidate routine direct calls

- `0x00CBC6A8` `blx` â†’ `0x001973F8` (.plt)
- `0x00CBC6D6` `blx` â†’ `0x0019320C` (.plt)
- `0x00CBC6E2` `blx` â†’ `0x00194F94` (.plt)
- `0x00CBC6F8` `blx` â†’ `0x00196090` (.plt)
- `0x00CBC704` `blx` â†’ `0x00198648` (.plt)
- `0x00CBC724` `blx` â†’ `0x001992A8` (.plt)

### Command-ID immediate candidates


### PC-relative literal references

- `0x00CBC6A2` â†’ `0x00CBC738` string=None section=.text
- `0x00CBC6DC` â†’ `0x00CBC73C` string=None section=.text
- `0x00CBC702` â†’ `0x00CBC738` string=None section=.text
- `0x00CBC71E` â†’ `0x00CBC738` string=None section=.text

### Bounded CFG disassembly

```text
0x00CBC684  08 b4        push {r3}
0x00CBC686  00 23        movs r3, #0
0x00CBC688  2d e9 f0 4f  push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x00CBC68C  8a b0        sub sp, #0x28
0x00CBC68E  00 af        add r7, sp, #0
0x00CBC690  07 f1 4c 05  add.w r5, r7, #0x4c
0x00CBC694  80 46        mov r8, r0
0x00CBC696  89 46        mov sb, r1
0x00CBC698  92 46        mov sl, r2
0x00CBC69A  55 f8 04 bb  ldr fp, [r5], #4
0x00CBC69E  07 f1 20 01  add.w r1, r7, #0x20
0x00CBC6A2  25 48        ldr r0, [pc, #0x94]
0x00CBC6A4  9a 22        movs r2, #0x9a
0x00CBC6A6  7d 62        str r5, [r7, #0x24]
0x00CBC6A8  da f4 a6 ce  blx #0x1973f8
0x00CBC6AC  06 46        mov r6, r0
0x00CBC6AE  00 28        cmp r0, #0
0x00CBC6B0  3a d1        bne #0xcbc728
0x00CBC6B2  3c 6a        ldr r4, [r7, #0x20]
0x00CBC6B4  00 23        movs r3, #0
0x00CBC6B6  01 22        movs r2, #1
0x00CBC6B8  31 46        mov r1, r6
0x00CBC6BA  38 46        mov r0, r7
0x00CBC6BC  a4 f8 02 80  strh.w r8, [r4, #2]
0x00CBC6C0  4f f0 20 08  mov.w r8, #0x20
0x00CBC6C4  22 80        strh r2, [r4]
0x00CBC6C6  00 22        movs r2, #0
0x00CBC6C8  c4 f8 04 90  str.w sb, [r4, #4]
0x00CBC6CC  c4 e9 02 23  strd r2, r3, [r4, #8]
0x00CBC6D0  42 46        mov r2, r8
0x00CBC6D2  a4 f8 10 a0  strh.w sl, [r4, #0x10]
0x00CBC6D6  d6 f4 9a cd  blx #0x19320c
0x00CBC6DA  39 46        mov r1, r7
0x00CBC6DC  17 48        ldr r0, [pc, #0x5c]
0x00CBC6DE  c7 f8 00 80  str.w r8, [r7]
0x00CBC6E2  d8 f4 58 cc  blx #0x194f94
0x00CBC6E6  d7 e9 06 23  ldrd r2, r3, [r7, #0x18]
0x00CBC6EA  81 21        movs r1, #0x81
0x00CBC6EC  04 f1 14 00  add.w r0, r4, #0x14
0x00CBC6F0  c4 e9 02 23  strd r2, r3, [r4, #8]
0x00CBC6F4  5a 46        mov r2, fp
0x00CBC6F6  2b 46        mov r3, r5
0x00CBC6F8  d9 f4 ca cc  blx #0x196090
0x00CBC6FC  00 28        cmp r0, #0
0x00CBC6FE  04 da        bge #0xcbc70a
0x00CBC700  39 6a        ldr r1, [r7, #0x20]
0x00CBC702  0d 48        ldr r0, [pc, #0x34]
0x00CBC704  db f4 a0 cf  blx #0x198648
0x00CBC708  0e e0        b #0xcbc728
0x00CBC728  07 f1 28 07  add.w r7, r7, #0x28
0x00CBC72C  bd 46        mov sp, r7
0x00CBC72E  bd e8 f0 4f  pop.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x00CBC732  01 b0        add sp, #4
0x00CBC734  70 47        bx lr
0x00CBC70A  80 28        cmp r0, #0x80
0x00CBC70C  a8 bf        it ge
0x00CBC70E  80 20        movs r0, #0x80
0x00CBC710  0a 22        movs r2, #0xa
0x00CBC712  23 18        adds r3, r4, r0
0x00CBC714  01 30        adds r0, #1
0x00CBC716  60 82        strh r0, [r4, #0x12]
0x00CBC718  1a 75        strb r2, [r3, #0x14]
0x00CBC71A  5e 75        strb r6, [r3, #0x15]
0x00CBC71C  39 6a        ldr r1, [r7, #0x20]
0x00CBC71E  06 48        ldr r0, [pc, #0x18]
0x00CBC720  41 f8 04 0c  str r0, [r1, #-0x4]
0x00CBC724  dc f4 c0 cd  blx #0x1992a8
```

## A7S libObj.so

- SHA-256: `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`
- Candidate routine start: `0x0093A078`
- CFG decoded instructions: `51`
- Basic blocks: `3`
- Direct calls: `12`
- `MOVW #0x40E3` hits in CFG: `1`

### Candidate routine direct calls

- `0x0093A082` `bl` â†’ `0x00879786` (.text)
- `0x0093A088` `bl` â†’ `0x008796F8` (.text)
- `0x0093A090` `blx` â†’ `0x000E3EC8` (.plt)
- `0x0093A098` `blx` â†’ `0x000E34F4` (.plt)
- `0x0093A0A0` `bl` â†’ `0x00879772` (.text)
- `0x0093A0B2` `blx` â†’ `0x000E178C` (.plt)
- `0x0093A0C0` `bl` â†’ `0x009334FC` (.text)
- `0x0093A0C6` `bl` â†’ `0x00A02FA4` (.text)
- `0x0093A0D2` `bl` â†’ `0x00881C34` (.text)
- `0x0093A0D8` `blx` â†’ `0x000E1E1C` (.plt)
- `0x0093A0E2` `bl` â†’ `0x00998B90` (.text)
- `0x0093A0EE` `bl` â†’ `0x00A03050` (.text)

### Command-ID immediate candidates

- `0x0093A0BC` `movw r0, #0x40e3`

### PC-relative literal references

- `0x0093A0DE` â†’ `0x0093A1F0` string=None section=.text

### Bounded CFG disassembly

```text
0x0093A078  2d e9 f0 47  push.w {r4, r5, r6, r7, r8, sb, sl, lr}
0x0093A07C  8a b0        sub sp, #0x28
0x0093A07E  02 af        add r7, sp, #8
0x0093A080  04 46        mov r4, r0
0x0093A082  3f f7 80 fb  bl #0x879786
0x0093A086  81 46        mov sb, r0
0x0093A088  3f f7 36 fb  bl #0x8796f8
0x0093A08C  05 46        mov r5, r0
0x0093A08E  a0 69        ldr r0, [r4, #0x18]
0x0093A090  a9 f7 1a cf  blx #0xe3ec8
0x0093A094  82 46        mov sl, r0
0x0093A096  a0 69        ldr r0, [r4, #0x18]
0x0093A098  a9 f7 2c ca  blx #0xe34f4
0x0093A09C  80 46        mov r8, r0
0x0093A09E  48 46        mov r0, sb
0x0093A0A0  3f f7 67 fb  bl #0x879772
0x0093A0A4  06 46        mov r6, r0
0x0093A0A6  00 28        cmp r0, #0
0x0093A0A8  40 f0 8c 80  bne.w #0x93a1c4
0x0093A0AC  31 46        mov r1, r6
0x0093A0AE  09 22        movs r2, #9
0x0093A0B0  38 1d        adds r0, r7, #4
0x0093A0B2  a7 f7 6c cb  blx #0xe178c
0x0093A0B6  a1 69        ldr r1, [r4, #0x18]
0x0093A0B8  3a 1d        adds r2, r7, #4
0x0093A0BA  23 69        ldr r3, [r4, #0x10]
0x0093A0BC  44 f2 e3 00  movw r0, #0x40e3
0x0093A0C0  f9 f7 1c fa  bl #0x9334fc
0x0093A0C4  20 46        mov r0, r4
0x0093A0C6  c8 f0 6d ff  bl #0xa02fa4
0x0093A0CA  39 1d        adds r1, r7, #4
0x0093A0CC  09 22        movs r2, #9
0x0093A0CE  33 46        mov r3, r6
0x0093A0D0  00 96        str r6, [sp]
0x0093A0D2  47 f7 af fd  bl #0x881c34
0x0093A0D6  78 b1        cbz r0, #0x93a0f8
0x0093A0D8  a7 f7 a0 ce  blx #0xe1e1c
0x0093A0DC  01 46        mov r1, r0
0x0093A0DE  44 48        ldr r0, [pc, #0x110]
0x0093A0E0  78 44        add r0, pc
0x0093A0E2  5e f0 55 fd  bl #0x998b90
0x0093A0E6  20 46        mov r0, r4
0x0093A0E8  a1 69        ldr r1, [r4, #0x18]
0x0093A0EA  4f f2 01 02  movw r2, #0xf001
0x0093A0EE  c8 f0 af ff  bl #0xa03050
0x0093A0F2  4f f6 ff 70  movw r0, #0xffff
0x0093A0F6  66 e0        b #0x93a1c6
0x0093A1C4  01 20        movs r0, #1
0x0093A1C6  07 f1 20 07  add.w r7, r7, #0x20
0x0093A1CA  bd 46        mov sp, r7
0x0093A1CC  bd e8 f0 87  pop.w {r4, r5, r6, r7, r8, sb, sl, pc}
```

### Helper trace: A7S_LIRO_or_message_helper_0x9334FC (`0x009334FC`)

- Instructions: `99`; blocks: `20`; direct calls: `1`

#### Direct calls

- `0x00934282` `blx` â†’ `None` (unmapped)

#### Disassembly

```text
0x009334FC  f8 b5        push {r3, r4, r5, r6, r7, lr}
0x009334FE  06 46        mov r6, r0
0x00933500  df f8 30 49  ldr.w r4, [pc, #0x930]
0x00933504  08 46        mov r0, r1
0x00933506  11 46        mov r1, r2
0x00933508  a6 f5 40 52  sub.w r2, r6, #0x3000
0x0093350C  7c 44        add r4, pc
0x0093350E  00 af        add r7, sp, #0
0x00933510  2a 2a        cmp r2, #0x2a
0x00933512  00 f2 8d 80  bhi.w #0x933630
0x00933516  df e8 12 f0  tbh [pc, r2, lsl #1]
0x00933630  44 f2 4a 02  movw r2, #0x404a
0x00933634  96 42        cmp r6, r2
0x00933636  3b d0        beq #0x9336b0
0x00933638  14 d8        bhi #0x933664
0x0093363A  06 3a        subs r2, #6
0x0093363C  96 42        cmp r6, r2
0x0093363E  00 f0 32 86  beq.w #0x9342a6
0x00933642  07 d8        bhi #0x933654
0x00933644  02 3a        subs r2, #2
0x00933646  96 42        cmp r6, r2
0x00933648  00 f0 2a 86  beq.w #0x9342a0
0x0093364C  01 32        adds r2, #1
0x0093364E  96 42        cmp r6, r2
0x00933650  51 d1        bne #0x9336f6
0x00933652  1e e0        b #0x933692
0x009336B0  df f8 f0 27  ldr.w r2, [pc, #0x7f0]
0x009336B4  a5 58        ldr r5, [r4, r2]
0x009336B6  00 f0 e3 bd  b.w #0x934280
0x00933664  44 f2 81 02  movw r2, #0x4081
0x00933668  96 42        cmp r6, r2
0x0093366A  30 d0        beq #0x9336ce
0x0093366C  06 d8        bhi #0x93367c
0x0093366E  36 3a        subs r2, #0x36
0x00933670  96 42        cmp r6, r2
0x00933672  22 d0        beq #0x9336ba
0x00933674  01 32        adds r2, #1
0x00933676  96 42        cmp r6, r2
0x00933678  3d d1        bne #0x9336f6
0x0093367A  23 e0        b #0x9336c4
0x009342A6  2e 4a        ldr r2, [pc, #0xb8]
0x009342A8  a5 58        ldr r5, [r4, r2]
0x009342AA  e9 e7        b #0x934280
0x00933654  44 f2 45 02  movw r2, #0x4045
0x00933658  96 42        cmp r6, r2
0x0093365A  1f d0        beq #0x93369c
0x0093365C  04 32        adds r2, #4
0x0093365E  96 42        cmp r6, r2
0x00933660  49 d1        bne #0x9336f6
0x00933662  20 e0        b #0x9336a6
0x009342A0  2e 4a        ldr r2, [pc, #0xb8]
0x009342A2  a5 58        ldr r5, [r4, r2]
0x009342A4  ec e7        b #0x934280
0x009336F6  00 25        movs r5, #0
0x009336F8  a6 f5 80 42  sub.w r2, r6, #0x4000
0x009336FC  ff 2a        cmp r2, #0xff
0x009336FE  00 f2 be 85  bhi.w #0x93427e
0x00933702  df e8 12 f0  tbh [pc, r2, lsl #1]
0x00933692  df f8 04 28  ldr.w r2, [pc, #0x804]
0x00933696  a5 58        ldr r5, [r4, r2]
0x00933698  00 f0 f2 bd  b.w #0x934280
0x00934280  1a 46        mov r2, r3
0x00934282  a8 47        blx r5
0x00934284  f8 bd        pop {r3, r4, r5, r6, r7, pc}
0x009336CE  df f8 e0 27  ldr.w r2, [pc, #0x7e0]
0x009336D2  a5 58        ldr r5, [r4, r2]
0x009336D4  00 f0 d4 bd  b.w #0x934280
0x0093367C  44 f2 d3 02  movw r2, #0x40d3
0x00933680  96 42        cmp r6, r2
0x00933682  2e d0        beq #0x9336e2
0x00933684  03 32        adds r2, #3
0x00933686  96 42        cmp r6, r2
0x00933688  30 d0        beq #0x9336ec
0x0093368A  44 3a        subs r2, #0x44
0x0093368C  96 42        cmp r6, r2
0x0093368E  32 d1        bne #0x9336f6
0x00933690  22 e0        b #0x9336d8
0x009336BA  df f8 ec 27  ldr.w r2, [pc, #0x7ec]
0x009336BE  a5 58        ldr r5, [r4, r2]
0x009336C0  00 f0 de bd  b.w #0x934280
0x009336C4  df f8 e4 27  ldr.w r2, [pc, #0x7e4]
0x009336C8  a5 58        ldr r5, [r4, r2]
0x009336CA  00 f0 d9 bd  b.w #0x934280
0x0093369C  df f8 fc 27  ldr.w r2, [pc, #0x7fc]
0x009336A0  a5 58        ldr r5, [r4, r2]
0x009336A2  00 f0 ed bd  b.w #0x934280
0x009336A6  df f8 f8 27  ldr.w r2, [pc, #0x7f8]
0x009336AA  a5 58        ldr r5, [r4, r2]
0x009336AC  00 f0 e8 bd  b.w #0x934280
0x0093427E  15 b1        cbz r5, #0x934286
0x009336E2  df f8 d4 27  ldr.w r2, [pc, #0x7d4]
0x009336E6  a5 58        ldr r5, [r4, r2]
0x009336E8  00 f0 ca bd  b.w #0x934280
0x009336EC  df f8 cc 27  ldr.w r2, [pc, #0x7cc]
0x009336F0  a5 58        ldr r5, [r4, r2]
0x009336F2  00 f0 c5 bd  b.w #0x934280
0x009336D8  df f8 d8 27  ldr.w r2, [pc, #0x7d8]
0x009336DC  a5 58        ldr r5, [r4, r2]
0x009336DE  00 f0 cf bd  b.w #0x934280
```

## Limits

- The chosen adjacent routine addresses are not backed by symbols or debug data. Their boundaries remain heuristic until return/control-flow behavior is established.
- Conditional branches are followed as static possibilities; register/state conditions are not dynamically evaluated.
- The analysis traces direct branches and records direct calls, but does not resolve indirect calls, runtime relocations, or Qt/LIRO state.
- A `0x40E3` immediate near the sequence-class code is not by itself proof of a Silent Shutter request; its use as a command argument must be confirmed.
- No firmware or library bytes are modified; only addresses and bounded instruction listings are reported.
