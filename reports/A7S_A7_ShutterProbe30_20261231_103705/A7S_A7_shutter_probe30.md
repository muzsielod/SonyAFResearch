# Sony A7 / A7S Silent-Shutter Probe 30

Generated UTC: 2026-12-31T08:37:07+00:00
Read-only static analysis. No firmware or library bytes were changed.

## Verified local inputs

- A7: 21420748 bytes; SHA-256 `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`; identity verified.
- A7S: 16184848 bytes; SHA-256 `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`; identity verified.

## Purpose

Trace the next A7S local helper layer reached by the new 0x697E68 and 0x697D66 paths, plus object-initialization and data-copy leaves. Verify exact A7/A7S library identities before decoding.

## Previously established incoming edges

- `0x697e68` at `0x697e80` -> `0x69703a` (BL).
- `0x697d66` at `0x697d78` -> `0x697d44` (BL).
- `0x697d66` at `0x697d82` -> `0x697d24` (tail B.W).
- `0x69776c` at `0x697782` -> `0x6975f4` (BL).
- `0x69776c` at `0x69778c` -> `0x696c64` (BL).
- `0x697c26` at `0x697c30` -> `0x697ba4` (BL).
- `0x697c26` at `0x697c36` -> `0x697c0e` (BL).
- `0x697c26` at `0x697c3e` -> `0x692140` (BL).
- `0x693528` at `0x69352e` -> `0x68e4e2` (BL).
- `0x6937ec` at `0x6938ac` -> `0x69361a` (BL).
- `0x6937ec` at `0x69385e` -> `0x693528` (BL).
- `0x6937ec` at `0x69387c` -> `0x693536` (BL).

## Expanded A7S function traces

### 0x0069703a

CFG: 42 decoded instructions in 1 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x0069703a** â€” stop: `return_or_indirect_exit`

```text
0x0069703a 06 ee 10 3a  vmov       s12, r3
0x0069703e d1 ed 04 7a  vldr       s15, [r1, #0x10]
0x00697042 06 ee 90 2a  vmov       s13, r2
0x00697046 d1 ed 00 5a  vldr       s11, [r1]
0x0069704a 66 ee 27 7a  vmul.f32   s15, s12, s15
0x0069704e 80 b5        push       {r7, lr}
0x00697050 00 af        add        r7, sp, #0
0x00697052 97 ed 02 7a  vldr       s14, [r7, #8]
0x00697056 46 ee a5 7a  vmla.f32   s15, s13, s11
0x0069705a d1 ed 08 5a  vldr       s11, [r1, #0x20]
0x0069705e 47 ee 25 7a  vmla.f32   s15, s14, s11
0x00697062 d0 ed 0c 5a  vldr       s11, [r0, #0x30]
0x00697066 75 ee a7 7a  vadd.f32   s15, s11, s15
0x0069706a c0 ed 0c 7a  vstr       s15, [r0, #0x30]
0x0069706e d1 ed 05 7a  vldr       s15, [r1, #0x14]
0x00697072 66 ee 27 7a  vmul.f32   s15, s12, s15
0x00697076 d1 ed 01 5a  vldr       s11, [r1, #4]
0x0069707a 46 ee a5 7a  vmla.f32   s15, s13, s11
0x0069707e d1 ed 09 5a  vldr       s11, [r1, #0x24]
0x00697082 47 ee 25 7a  vmla.f32   s15, s14, s11
0x00697086 d0 ed 0d 5a  vldr       s11, [r0, #0x34]
0x0069708a 75 ee a7 7a  vadd.f32   s15, s11, s15
0x0069708e c0 ed 0d 7a  vstr       s15, [r0, #0x34]
0x00697092 d1 ed 06 7a  vldr       s15, [r1, #0x18]
0x00697096 66 ee 27 7a  vmul.f32   s15, s12, s15
0x0069709a d1 ed 02 5a  vldr       s11, [r1, #8]
0x0069709e 46 ee a5 7a  vmla.f32   s15, s13, s11
0x006970a2 d1 ed 0a 5a  vldr       s11, [r1, #0x28]
0x006970a6 47 ee 25 7a  vmla.f32   s15, s14, s11
0x006970aa d0 ed 0e 5a  vldr       s11, [r0, #0x38]
0x006970ae 75 ee a7 7a  vadd.f32   s15, s11, s15
0x006970b2 c0 ed 0e 7a  vstr       s15, [r0, #0x38]
0x006970b6 d1 ed 07 7a  vldr       s15, [r1, #0x1c]
0x006970ba 66 ee 27 7a  vmul.f32   s15, s12, s15
0x006970be d1 ed 03 5a  vldr       s11, [r1, #0xc]
0x006970c2 46 ee a5 7a  vmla.f32   s15, s13, s11
0x006970c6 d1 ed 0b 6a  vldr       s13, [r1, #0x2c]
0x006970ca 47 ee 26 7a  vmla.f32   s15, s14, s13
0x006970ce 90 ed 0f 7a  vldr       s14, [r0, #0x3c]
0x006970d2 77 ee 27 7a  vadd.f32   s15, s14, s15
0x006970d6 c0 ed 0f 7a  vstr       s15, [r0, #0x3c]
0x006970da 80 bd        pop        {r7, pc}
```

Direct calls: `[]`
Branches: `[]`
PC-relative literals: `[]`

### 0x00697d24

CFG: 4 decoded instructions in 1 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00697d24** â€” stop: `return_or_indirect_exit`

```text
0x00697d24 80 b5        push       {r7, lr}
0x00697d26 08 30        adds       r0, #8
0x00697d28 00 af        add        r7, sp, #0
0x00697d2a 80 bd        pop        {r7, pc}
```

Direct calls: `[]`
Branches: `[]`
PC-relative literals: `[]`

### 0x00697d44

CFG: 27 decoded instructions in 4 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00697d44** â€” stop: `unconditional_branch`

```text
0x00697d44 b0 b5        push       {r4, r5, r7, lr}
0x00697d46 00 af        add        r7, sp, #0
0x00697d48 04 46        mov        r4, r0
0x00697d4a ff f7 85 ff  bl         #0x697c58
0x00697d4e 48 b1        cbz        r0, #0x697d64
0x00697d50 04 f1 08 00  add.w      r0, r4, #8
0x00697d54 fb f7 f5 ff  bl         #0x693d42
0x00697d58 20 46        mov        r0, r4
0x00697d5a 01 21        movs       r1, #1
0x00697d5c bd e8 b0 40  pop.w      {r4, r5, r7, lr}
0x00697d60 fa f7 8a b8  b.w        #0x691e78
```

**Block 0x00691e78** â€” stop: `unconditional_branch`

```text
0x00691e78 b0 b5        push       {r4, r5, r7, lr}
0x00691e7a 00 af        add        r7, sp, #0
0x00691e7c 0d 46        mov        r5, r1
0x00691e7e 04 46        mov        r4, r0
0x00691e80 ff f7 98 ff  bl         #0x691db4
0x00691e84 85 42        cmp        r5, r0
0x00691e86 0a d0        beq        #0x691e9e
0x00691e88 20 1d        adds       r0, r4, #4
0x00691e8a 1d b1        cbz        r5, #0x691e94
0x00691e8c 02 21        movs       r1, #2
0x00691e8e ff f7 80 fe  bl         #0x691b92
0x00691e92 02 e0        b          #0x691e9a
```

**Block 0x00691e9e** â€” stop: `return_or_indirect_exit`

```text
0x00691e9e 00 20        movs       r0, #0
0x00691ea0 b0 bd        pop        {r4, r5, r7, pc}
```

**Block 0x00691e9a** â€” stop: `return_or_indirect_exit`

```text
0x00691e9a 01 20        movs       r0, #1
0x00691e9c b0 bd        pop        {r4, r5, r7, pc}
```

Direct calls: `[{"at": "0x00697d4a", "mnemonic": "bl", "target": "0x00697c58", "direct": true}, {"at": "0x00697d54", "mnemonic": "bl", "target": "0x00693d42", "direct": true}, {"at": "0x00691e80", "mnemonic": "bl", "target": "0x00691db4", "direct": true}, {"at": "0x00691e8e", "mnemonic": "bl", "target": "0x00691b92", "direct": true}]`
Branches: `[{"at": "0x00697d60", "mnemonic": "b.w", "target": "0x00691e78"}, {"at": "0x00691e86", "mnemonic": "beq", "target": "0x00691e9e"}, {"at": "0x00691e92", "mnemonic": "b", "target": "0x00691e9a"}]`
PC-relative literals: `[]`

### 0x006975f4

CFG: 56 decoded instructions in 3 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x006975f4** â€” stop: `unconditional_branch`

```text
0x006975f4 90 b5        push       {r4, r7, lr}
0x006975f6 2d ed 06 8b  vpush      {d8, d9, d10}
0x006975fa 09 ee 10 3a  vmov       s18, r3
0x006975fe 08 ee 90 2a  vmov       s17, r2
0x00697602 83 b0        sub        sp, #0xc
0x00697604 69 ee 09 7a  vmul.f32   s15, s18, s18
0x00697608 00 af        add        r7, sp, #0
0x0069760a d7 ed 0c 9a  vldr       s19, [r7, #0x30]
0x0069760e 04 46        mov        r4, r0
0x00697610 0a ee 10 1a  vmov       s20, r1
0x00697614 48 ee a8 7a  vmla.f32   s15, s17, s17
0x00697618 49 ee a9 7a  vmla.f32   s15, s19, s19
0x0069761c b1 ee e7 8a  vsqrt.f32  s16, s15
0x00697620 b4 ee 48 8a  vcmp.f32   s16, s16
0x00697624 f1 ee 10 fa  vmrs       apsr_nzcv, fpscr
0x00697628 05 d0        beq        #0x697636
0x0069762a 17 ee 90 0a  vmov       r0, s15
0x0069762e 48 f6 24 e7  blx        #0xe0478
0x00697632 08 ee 10 0a  vmov       s16, r0
0x00697636 b5 ee c0 8a  vcmpe.f32  s16, #0
0x0069763a f1 ee 10 fa  vmrs       apsr_nzcv, fpscr
0x0069763e d4 bf        ite        le
0x00697640 00 21        movle      r1, #0
0x00697642 01 21        movgt      r1, #1
0x00697644 81 b9        cbnz       r1, #0x697668
0x00697646 4f f4 f8 73  mov.w      r3, #0x1f0
0x0069764a 46 4a        ldr        r2, [pc, #0x118]
0x0069764c 3b 63        str        r3, [r7, #0x30]
0x0069764e 10 20        movs       r0, #0x10
0x00697650 45 4b        ldr        r3, [pc, #0x114]
0x00697652 7a 44        add        r2, pc
0x00697654 7b 44        add        r3, pc
0x00697656 07 f1 0c 07  add.w      r7, r7, #0xc
0x0069765a bd 46        mov        sp, r7
0x0069765c bd ec 06 8b  vpop       {d8, d9, d10}
0x00697660 bd e8 90 40  pop.w      {r4, r7, lr}
0x00697664 4e f6 9c b3  b.w        #0xe5da0
```

**Block 0x00697636** â€” stop: `unconditional_branch`

```text
0x00697636 b5 ee c0 8a  vcmpe.f32  s16, #0
0x0069763a f1 ee 10 fa  vmrs       apsr_nzcv, fpscr
0x0069763e d4 bf        ite        le
0x00697640 00 21        movle      r1, #0
0x00697642 01 21        movgt      r1, #1
0x00697644 81 b9        cbnz       r1, #0x697668
0x00697646 4f f4 f8 73  mov.w      r3, #0x1f0
0x0069764a 46 4a        ldr        r2, [pc, #0x118]
0x0069764c 3b 63        str        r3, [r7, #0x30]
0x0069764e 10 20        movs       r0, #0x10
0x00697650 45 4b        ldr        r3, [pc, #0x114]
0x00697652 7a 44        add        r2, pc
0x00697654 7b 44        add        r3, pc
0x00697656 07 f1 0c 07  add.w      r7, r7, #0xc
0x0069765a bd 46        mov        sp, r7
0x0069765c bd ec 06 8b  vpop       {d8, d9, d10}
0x00697660 bd e8 90 40  pop.w      {r4, r7, lr}
0x00697664 4e f6 9c b3  b.w        #0xe5da0
```

**Block 0x000e5da0** â€” stop: `return_or_indirect_exit`

```text
0x000e5da0 78 47        bx         pc
```

Direct calls: `[{"at": "0x0069762e", "mnemonic": "blx", "target": "0x000e0478", "direct": true}]`
Branches: `[{"at": "0x00697628", "mnemonic": "beq", "target": "0x00697636"}, {"at": "0x00697664", "mnemonic": "b.w", "target": "0x000e5da0"}, {"at": "0x00697664", "mnemonic": "b.w", "target": "0x000e5da0"}]`
PC-relative literals: `[{"at": "0x0069764a", "target": "0x00697764", "value": "0x005168f4"}, {"at": "0x00697650", "target": "0x00697768", "value": "0x005ac7c4"}, {"at": "0x0069764a", "target": "0x00697764", "value": "0x005168f4"}, {"at": "0x00697650", "target": "0x00697768", "value": "0x005ac7c4"}]`

### 0x00696c64

CFG: 97 decoded instructions in 2 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00696c64** â€” stop: `return_or_indirect_exit`

```text
0x00696c64 b0 b5        push       {r4, r5, r7, lr}
0x00696c66 2d ed 06 8b  vpush      {d8, d9, d10}
0x00696c6a 90 b0        sub        sp, #0x40
0x00696c6c 00 af        add        r7, sp, #0
0x00696c6e 91 ed 00 aa  vldr       s20, [r1]
0x00696c72 d1 ed 04 9a  vldr       s19, [r1, #0x10]
0x00696c76 91 ed 08 9a  vldr       s18, [r1, #0x20]
0x00696c7a d1 ed 0c 8a  vldr       s17, [r1, #0x30]
0x00696c7e 91 ed 01 8a  vldr       s16, [r1, #4]
0x00696c82 91 ed 05 0a  vldr       s0, [r1, #0x14]
0x00696c86 d1 ed 09 0a  vldr       s1, [r1, #0x24]
0x00696c8a 91 ed 0d 1a  vldr       s2, [r1, #0x34]
0x00696c8e d1 ed 02 1a  vldr       s3, [r1, #8]
0x00696c92 91 ed 06 2a  vldr       s4, [r1, #0x18]
0x00696c96 d1 ed 0a 2a  vldr       s5, [r1, #0x28]
0x00696c9a 91 ed 0e 3a  vldr       s6, [r1, #0x38]
0x00696c9e d1 ed 03 3a  vldr       s7, [r1, #0xc]
0x00696ca2 91 ed 07 4a  vldr       s8, [r1, #0x1c]
0x00696ca6 d1 ed 0b 4a  vldr       s9, [r1, #0x2c]
0x00696caa 91 ed 0f 5a  vldr       s10, [r1, #0x3c]
0x00696cae 14 46        mov        r4, r2
0x00696cb0 39 46        mov        r1, r7
0x00696cb2 00 23        movs       r3, #0
0x00696cb4 d4 ed 01 5a  vldr       s11, [r4, #4]
0x00696cb8 69 ee a5 7a  vmul.f32   s15, s19, s11
0x00696cbc d5 18        adds       r5, r2, r3
0x00696cbe 95 ed 00 6a  vldr       s12, [r5]
0x00696cc2 d4 ed 02 6a  vldr       s13, [r4, #8]
0x00696cc6 94 ed 03 7a  vldr       s14, [r4, #0xc]
0x00696cca 10 34        adds       r4, #0x10
0x00696ccc 4a ee 06 7a  vmla.f32   s15, s20, s12
0x00696cd0 49 ee 26 7a  vmla.f32   s15, s18, s13
0x00696cd4 48 ee 87 7a  vmla.f32   s15, s17, s14
0x00696cd8 17 ee 90 5a  vmov       r5, s15
0x00696cdc 60 ee 25 7a  vmul.f32   s15, s0, s11
0x00696ce0 48 ee 06 7a  vmla.f32   s15, s16, s12
0x00696ce4 fd 50        str        r5, [r7, r3]
0x00696ce6 10 33        adds       r3, #0x10
0x00696ce8 40 ee a6 7a  vmla.f32   s15, s1, s13
0x00696cec 41 ee 07 7a  vmla.f32   s15, s2, s14
0x00696cf0 c1 ed 01 7a  vstr       s15, [r1, #4]
0x00696cf4 62 ee 25 7a  vmul.f32   s15, s4, s11
0x00696cf8 41 ee 86 7a  vmla.f32   s15, s3, s12
0x00696cfc 42 ee a6 7a  vmla.f32   s15, s5, s13
0x00696d00 43 ee 07 7a  vmla.f32   s15, s6, s14
0x00696d04 c1 ed 02 7a  vstr       s15, [r1, #8]
0x00696d08 64 ee 25 7a  vmul.f32   s15, s8, s11
0x00696d0c 43 ee 86 7a  vmla.f32   s15, s7, s12
0x00696d10 44 ee a6 7a  vmla.f32   s15, s9, s13
0x00696d14 45 ee 07 7a  vmla.f32   s15, s10, s14
0x00696d18 c1 ed 03 7a  vstr       s15, [r1, #0xc]
0x00696d1c 10 31        adds       r1, #0x10
0x00696d1e 40 2b        cmp        r3, #0x40
0x00696d20 c8 d1        bne        #0x696cb4
0x00696d22 39 46        mov        r1, r7
0x00696d24 ff f7 05 ff  bl         #0x696b32
0x00696d28 07 f1 40 07  add.w      r7, r7, #0x40
0x00696d2c bd 46        mov        sp, r7
0x00696d2e bd ec 06 8b  vpop       {d8, d9, d10}
0x00696d32 b0 bd        pop        {r4, r5, r7, pc}
```

**Block 0x00696cb4** â€” stop: `return_or_indirect_exit`

```text
0x00696cb4 d4 ed 01 5a  vldr       s11, [r4, #4]
0x00696cb8 69 ee a5 7a  vmul.f32   s15, s19, s11
0x00696cbc d5 18        adds       r5, r2, r3
0x00696cbe 95 ed 00 6a  vldr       s12, [r5]
0x00696cc2 d4 ed 02 6a  vldr       s13, [r4, #8]
0x00696cc6 94 ed 03 7a  vldr       s14, [r4, #0xc]
0x00696cca 10 34        adds       r4, #0x10
0x00696ccc 4a ee 06 7a  vmla.f32   s15, s20, s12
0x00696cd0 49 ee 26 7a  vmla.f32   s15, s18, s13
0x00696cd4 48 ee 87 7a  vmla.f32   s15, s17, s14
0x00696cd8 17 ee 90 5a  vmov       r5, s15
0x00696cdc 60 ee 25 7a  vmul.f32   s15, s0, s11
0x00696ce0 48 ee 06 7a  vmla.f32   s15, s16, s12
0x00696ce4 fd 50        str        r5, [r7, r3]
0x00696ce6 10 33        adds       r3, #0x10
0x00696ce8 40 ee a6 7a  vmla.f32   s15, s1, s13
0x00696cec 41 ee 07 7a  vmla.f32   s15, s2, s14
0x00696cf0 c1 ed 01 7a  vstr       s15, [r1, #4]
0x00696cf4 62 ee 25 7a  vmul.f32   s15, s4, s11
0x00696cf8 41 ee 86 7a  vmla.f32   s15, s3, s12
0x00696cfc 42 ee a6 7a  vmla.f32   s15, s5, s13
0x00696d00 43 ee 07 7a  vmla.f32   s15, s6, s14
0x00696d04 c1 ed 02 7a  vstr       s15, [r1, #8]
0x00696d08 64 ee 25 7a  vmul.f32   s15, s8, s11
0x00696d0c 43 ee 86 7a  vmla.f32   s15, s7, s12
0x00696d10 44 ee a6 7a  vmla.f32   s15, s9, s13
0x00696d14 45 ee 07 7a  vmla.f32   s15, s10, s14
0x00696d18 c1 ed 03 7a  vstr       s15, [r1, #0xc]
0x00696d1c 10 31        adds       r1, #0x10
0x00696d1e 40 2b        cmp        r3, #0x40
0x00696d20 c8 d1        bne        #0x696cb4
0x00696d22 39 46        mov        r1, r7
0x00696d24 ff f7 05 ff  bl         #0x696b32
0x00696d28 07 f1 40 07  add.w      r7, r7, #0x40
0x00696d2c bd 46        mov        sp, r7
0x00696d2e bd ec 06 8b  vpop       {d8, d9, d10}
0x00696d32 b0 bd        pop        {r4, r5, r7, pc}
```

Direct calls: `[{"at": "0x00696d24", "mnemonic": "bl", "target": "0x00696b32", "direct": true}, {"at": "0x00696d24", "mnemonic": "bl", "target": "0x00696b32", "direct": true}]`
Branches: `[{"at": "0x00696d20", "mnemonic": "bne", "target": "0x00696cb4"}, {"at": "0x00696d20", "mnemonic": "bne", "target": "0x00696cb4"}]`
PC-relative literals: `[]`

### 0x00697b96

CFG: 6 decoded instructions in 1 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00697b96** â€” stop: `return_or_indirect_exit`

```text
0x00697b96 98 b5        push       {r3, r4, r7, lr}
0x00697b98 04 46        mov        r4, r0
0x00697b9a 00 af        add        r7, sp, #0
0x00697b9c fa f7 ba f8  bl         #0x691d14
0x00697ba0 20 46        mov        r0, r4
0x00697ba2 98 bd        pop        {r3, r4, r7, pc}
```

Direct calls: `[{"at": "0x00697b9c", "mnemonic": "bl", "target": "0x00691d14", "direct": true}]`
Branches: `[]`
PC-relative literals: `[]`

### 0x00691f38

CFG: 18 decoded instructions in 1 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00691f38** â€” stop: `return_or_indirect_exit`

```text
0x00691f38 0a 4b        ldr        r3, [pc, #0x28]
0x00691f3a 01 46        mov        r1, r0
0x00691f3c 90 b5        push       {r4, r7, lr}
0x00691f3e 83 b0        sub        sp, #0xc
0x00691f40 09 4a        ldr        r2, [pc, #0x24]
0x00691f42 7b 44        add        r3, pc
0x00691f44 00 af        add        r7, sp, #0
0x00691f46 07 f1 08 04  add.w      r4, r7, #8
0x00691f4a 04 30        adds       r0, #4
0x00691f4c 9b 58        ldr        r3, [r3, r2]
0x00691f4e 3b 60        str        r3, [r7]
0x00691f50 00 23        movs       r3, #0
0x00691f52 7b 60        str        r3, [r7, #4]
0x00691f54 14 e9 0c 00  ldmdb      r4, {r2, r3}
0x00691f58 ff f7 fb fe  bl         #0x691d52
0x00691f5c 07 f1 0c 07  add.w      r7, r7, #0xc
0x00691f60 bd 46        mov        sp, r7
0x00691f62 90 bd        pop        {r4, r7, pc}
```

Direct calls: `[{"at": "0x00691f58", "mnemonic": "bl", "target": "0x00691d52", "direct": true}]`
Branches: `[]`
PC-relative literals: `[{"at": "0x00691f38", "target": "0x00691f64", "value": "0x008691ca"}, {"at": "0x00691f40", "target": "0x00691f68", "value": "0x000067c4"}]`

### 0x00691e78

CFG: 16 decoded instructions in 3 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00691e78** â€” stop: `unconditional_branch`

```text
0x00691e78 b0 b5        push       {r4, r5, r7, lr}
0x00691e7a 00 af        add        r7, sp, #0
0x00691e7c 0d 46        mov        r5, r1
0x00691e7e 04 46        mov        r4, r0
0x00691e80 ff f7 98 ff  bl         #0x691db4
0x00691e84 85 42        cmp        r5, r0
0x00691e86 0a d0        beq        #0x691e9e
0x00691e88 20 1d        adds       r0, r4, #4
0x00691e8a 1d b1        cbz        r5, #0x691e94
0x00691e8c 02 21        movs       r1, #2
0x00691e8e ff f7 80 fe  bl         #0x691b92
0x00691e92 02 e0        b          #0x691e9a
```

**Block 0x00691e9e** â€” stop: `return_or_indirect_exit`

```text
0x00691e9e 00 20        movs       r0, #0
0x00691ea0 b0 bd        pop        {r4, r5, r7, pc}
```

**Block 0x00691e9a** â€” stop: `return_or_indirect_exit`

```text
0x00691e9a 01 20        movs       r0, #1
0x00691e9c b0 bd        pop        {r4, r5, r7, pc}
```

Direct calls: `[{"at": "0x00691e80", "mnemonic": "bl", "target": "0x00691db4", "direct": true}, {"at": "0x00691e8e", "mnemonic": "bl", "target": "0x00691b92", "direct": true}]`
Branches: `[{"at": "0x00691e86", "mnemonic": "beq", "target": "0x00691e9e"}, {"at": "0x00691e92", "mnemonic": "b", "target": "0x00691e9a"}]`
PC-relative literals: `[]`

### 0x006935d4

CFG: 20 decoded instructions in 1 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x006935d4** â€” stop: `return_or_indirect_exit`

```text
0x006935d4 09 4b        ldr        r3, [pc, #0x24]
0x006935d6 0a 4a        ldr        r2, [pc, #0x28]
0x006935d8 7b 44        add        r3, pc
0x006935da 0a 49        ldr        r1, [pc, #0x28]
0x006935dc 80 b5        push       {r7, lr}
0x006935de 00 af        add        r7, sp, #0
0x006935e0 9a 58        ldr        r2, [r3, r2]
0x006935e2 12 68        ldr        r2, [r2]
0x006935e4 02 60        str        r2, [r0]
0x006935e6 5b 58        ldr        r3, [r3, r1]
0x006935e8 02 61        str        r2, [r0, #0x10]
0x006935ea 1b 68        ldr        r3, [r3]
0x006935ec 43 60        str        r3, [r0, #4]
0x006935ee 83 60        str        r3, [r0, #8]
0x006935f0 c3 60        str        r3, [r0, #0xc]
0x006935f2 43 61        str        r3, [r0, #0x14]
0x006935f4 00 23        movs       r3, #0
0x006935f6 03 76        strb       r3, [r0, #0x18]
0x006935f8 43 83        strh       r3, [r0, #0x1a]
0x006935fa 80 bd        pop        {r7, pc}
```

Direct calls: `[]`
Branches: `[]`
PC-relative literals: `[{"at": "0x006935d4", "target": "0x006935fc", "value": "0x00867b34"}, {"at": "0x006935d6", "target": "0x00693600", "value": "0x000072d4"}, {"at": "0x006935da", "target": "0x00693604", "value": "0x00004e8c"}]`

### 0x00691b60

CFG: 4 decoded instructions in 1 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00691b60** â€” stop: `return_or_indirect_exit`

```text
0x00691b60 80 b5        push       {r7, lr}
0x00691b62 00 af        add        r7, sp, #0
0x00691b64 00 68        ldr        r0, [r0]
0x00691b66 80 bd        pop        {r7, pc}
```

Direct calls: `[]`
Branches: `[]`
PC-relative literals: `[]`

### 0x00691b68

CFG: 7 decoded instructions in 1 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00691b68** â€” stop: `return_or_indirect_exit`

```text
0x00691b68 03 68        ldr        r3, [r0]
0x00691b6a 80 b5        push       {r7, lr}
0x00691b6c 03 f0 03 03  and        r3, r3, #3
0x00691b70 41 ea 03 03  orr.w      r3, r1, r3
0x00691b74 00 af        add        r7, sp, #0
0x00691b76 03 60        str        r3, [r0]
0x00691b78 80 bd        pop        {r7, pc}
```

Direct calls: `[]`
Branches: `[]`
PC-relative literals: `[]`

### 0x00691b84

CFG: 9 decoded instructions in 2 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00691b84** â€” stop: `unconditional_branch`

```text
0x00691b84 80 b5        push       {r7, lr}
0x00691b86 00 af        add        r7, sp, #0
0x00691b88 40 68        ldr        r0, [r0, #4]
0x00691b8a bd e8 80 40  pop.w      {r7, lr}
0x00691b8e ff f7 f4 bf  b.w        #0x691b7a
```

**Block 0x00691b7a** â€” stop: `return_or_indirect_exit`

```text
0x00691b7a 80 b5        push       {r7, lr}
0x00691b7c 20 f0 03 00  bic        r0, r0, #3
0x00691b80 00 af        add        r7, sp, #0
0x00691b82 80 bd        pop        {r7, pc}
```

Direct calls: `[]`
Branches: `[{"at": "0x00691b8e", "mnemonic": "b.w", "target": "0x00691b7a"}]`
PC-relative literals: `[]`

### 0x00691cc4

CFG: 18 decoded instructions in 2 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00691cc4** â€” stop: `unconditional_branch`

```text
0x00691cc4 f0 b5        push       {r4, r5, r6, r7, lr}
0x00691cc6 83 b0        sub        sp, #0xc
0x00691cc8 06 46        mov        r6, r0
0x00691cca 02 af        add        r7, sp, #8
0x00691ccc 0c 46        mov        r4, r1
0x00691cce 49 b9        cbnz       r1, #0x691ce4
0x00691cd0 7b 23        movs       r3, #0x7b
0x00691cd2 0e 4a        ldr        r2, [pc, #0x38]
0x00691cd4 00 93        str        r3, [sp]
0x00691cd6 10 20        movs       r0, #0x10
0x00691cd8 0d 4b        ldr        r3, [pc, #0x34]
0x00691cda 7a 44        add        r2, pc
0x00691cdc 7b 44        add        r3, pc
0x00691cde 54 f6 62 e0  blx        #0xe5da4
0x00691ce2 0e e0        b          #0x691d02
```

**Block 0x00691d02** â€” stop: `return_or_indirect_exit`

```text
0x00691d02 07 f1 04 07  add.w      r7, r7, #4
0x00691d06 bd 46        mov        sp, r7
0x00691d08 f0 bd        pop        {r4, r5, r6, r7, pc}
```

Direct calls: `[{"at": "0x00691cde", "mnemonic": "blx", "target": "0x000e5da4", "direct": true}]`
Branches: `[{"at": "0x00691ce2", "mnemonic": "b", "target": "0x00691d02"}]`
PC-relative literals: `[{"at": "0x00691cd2", "target": "0x00691d0c", "value": "0x0051c26c"}, {"at": "0x00691cd8", "target": "0x00691d10", "value": "0x005b1a88"}]`

### 0x006920d8

CFG: 9 decoded instructions in 2 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x006920d8** â€” stop: `unconditional_branch`

```text
0x006920d8 80 b5        push       {r7, lr}
0x006920da 00 af        add        r7, sp, #0
0x006920dc 40 68        ldr        r0, [r0, #4]
0x006920de bd e8 80 40  pop.w      {r7, lr}
0x006920e2 ff f7 4a bd  b.w        #0x691b7a
```

**Block 0x00691b7a** â€” stop: `return_or_indirect_exit`

```text
0x00691b7a 80 b5        push       {r7, lr}
0x00691b7c 20 f0 03 00  bic        r0, r0, #3
0x00691b80 00 af        add        r7, sp, #0
0x00691b82 80 bd        pop        {r7, pc}
```

Direct calls: `[]`
Branches: `[{"at": "0x006920e2", "mnemonic": "b.w", "target": "0x00691b7a"}]`
PC-relative literals: `[]`

### 0x00693536

CFG: 6 decoded instructions in 1 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00693536** â€” stop: `return_or_indirect_exit`

```text
0x00693536 98 b5        push       {r3, r4, r7, lr}
0x00693538 00 af        add        r7, sp, #0
0x0069353a 04 46        mov        r4, r0
0x0069353c fa f7 dd ff  bl         #0x68e4fa
0x00693540 20 60        str        r0, [r4]
0x00693542 98 bd        pop        {r3, r4, r7, pc}
```

Direct calls: `[{"at": "0x0069353c", "mnemonic": "bl", "target": "0x0068e4fa", "direct": true}]`
Branches: `[]`
PC-relative literals: `[]`

### 0x0069361a

CFG: 180 decoded instructions in 8 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': True, 'instruction_limit_reached': True}`.

**Block 0x0069361a** â€” stop: `unconditional_branch`

```text
0x0069361a 2d e9 f0 41  push.w     {r4, r5, r6, r7, r8, lr}
0x0069361e 92 b0        sub        sp, #0x48
0x00693620 04 46        mov        r4, r0
0x00693622 00 af        add        r7, sp, #0
0x00693624 43 8b        ldrh       r3, [r0, #0x1a]
0x00693626 00 2b        cmp        r3, #0
0x00693628 00 f0 da 80  beq.w      #0x6937e0
0x0069362c 01 26        movs       r6, #1
0x0069362e cf e0        b          #0x6937d0
```

**Block 0x006937e0** â€” stop: `unconditional_branch`

```text
0x006937e0 07 f1 48 07  add.w      r7, r7, #0x48
0x006937e4 bd 46        mov        sp, r7
0x006937e6 bd e8 f0 81  pop.w      {r4, r5, r6, r7, r8, pc}
0x006937ea 00 00        movs       r0, r0
0x006937ec 0f 29        cmp        r1, #0xf
0x006937ee 2d e9 f0 41  push.w     {r4, r5, r6, r7, r8, lr}
0x006937f2 82 b0        sub        sp, #8
0x006937f4 04 46        mov        r4, r0
0x006937f6 02 af        add        r7, sp, #8
0x006937f8 0d 46        mov        r5, r1
0x006937fa 16 46        mov        r6, r2
0x006937fc 98 46        mov        r8, r3
0x006937fe 0a dd        ble        #0x693816
0x00693800 40 f2 3b 13  movw       r3, #0x13b
0x00693804 36 4a        ldr        r2, [pc, #0xd8]
0x00693806 00 93        str        r3, [sp]
0x00693808 10 20        movs       r0, #0x10
0x0069380a 36 4b        ldr        r3, [pc, #0xd8]
0x0069380c 00 21        movs       r1, #0
0x0069380e 7a 44        add        r2, pc
0x00693810 7b 44        add        r3, pc
0x00693812 52 f6 c8 e2  blx        #0xe5da4
0x00693816 63 8b        ldrh       r3, [r4, #0x1a]
0x00693818 00 2b        cmp        r3, #0
0x0069381a 4c d0        beq        #0x6938b6
0x0069381c 4f f2 0f 02  movw       r2, #0xf00f
0x00693820 03 ea 02 02  and.w      r2, r3, r2
0x00693824 42 b9        cbnz       r2, #0x693838
0x00693826 13 f4 70 6f  tst.w      r3, #0xf00
0x0069382a 07 d1        bne        #0x69383c
0x0069382c 13 f0 f0 0f  tst.w      r3, #0xf0
0x00693830 0c bf        ite        eq
0x00693832 00 22        moveq      r2, #0
0x00693834 01 22        movne      r2, #1
0x00693836 02 e0        b          #0x69383e
```

**Block 0x006937d0** â€” stop: `unconditional_branch`

```text
0x006937d0 63 8b        ldrh       r3, [r4, #0x1a]
0x006937d2 06 f1 ff 38  add.w      r8, r6, #-1
0x006937d6 13 f0 0f 03  ands       r3, r3, #0xf
0x006937da 7f f4 29 af  bne.w      #0x693630
0x006937de 63 83        strh       r3, [r4, #0x1a]
0x006937e0 07 f1 48 07  add.w      r7, r7, #0x48
0x006937e4 bd 46        mov        sp, r7
0x006937e6 bd e8 f0 81  pop.w      {r4, r5, r6, r7, r8, pc}
0x006937ea 00 00        movs       r0, r0
0x006937ec 0f 29        cmp        r1, #0xf
0x006937ee 2d e9 f0 41  push.w     {r4, r5, r6, r7, r8, lr}
0x006937f2 82 b0        sub        sp, #8
0x006937f4 04 46        mov        r4, r0
0x006937f6 02 af        add        r7, sp, #8
0x006937f8 0d 46        mov        r5, r1
0x006937fa 16 46        mov        r6, r2
0x006937fc 98 46        mov        r8, r3
0x006937fe 0a dd        ble        #0x693816
0x00693800 40 f2 3b 13  movw       r3, #0x13b
0x00693804 36 4a        ldr        r2, [pc, #0xd8]
0x00693806 00 93        str        r3, [sp]
0x00693808 10 20        movs       r0, #0x10
0x0069380a 36 4b        ldr        r3, [pc, #0xd8]
0x0069380c 00 21        movs       r1, #0
0x0069380e 7a 44        add        r2, pc
0x00693810 7b 44        add        r3, pc
0x00693812 52 f6 c8 e2  blx        #0xe5da4
0x00693816 63 8b        ldrh       r3, [r4, #0x1a]
0x00693818 00 2b        cmp        r3, #0
0x0069381a 4c d0        beq        #0x6938b6
0x0069381c 4f f2 0f 02  movw       r2, #0xf00f
0x00693820 03 ea 02 02  and.w      r2, r3, r2
0x00693824 42 b9        cbnz       r2, #0x693838
0x00693826 13 f4 70 6f  tst.w      r3, #0xf00
0x0069382a 07 d1        bne        #0x69383c
0x0069382c 13 f0 f0 0f  tst.w      r3, #0xf0
0x00693830 0c bf        ite        eq
0x00693832 00 22        moveq      r2, #0
0x00693834 01 22        movne      r2, #1
0x00693836 02 e0        b          #0x69383e
```

**Block 0x00693816** â€” stop: `unconditional_branch`

```text
0x00693816 63 8b        ldrh       r3, [r4, #0x1a]
0x00693818 00 2b        cmp        r3, #0
0x0069381a 4c d0        beq        #0x6938b6
0x0069381c 4f f2 0f 02  movw       r2, #0xf00f
0x00693820 03 ea 02 02  and.w      r2, r3, r2
0x00693824 42 b9        cbnz       r2, #0x693838
0x00693826 13 f4 70 6f  tst.w      r3, #0xf00
0x0069382a 07 d1        bne        #0x69383c
0x0069382c 13 f0 f0 0f  tst.w      r3, #0xf0
0x00693830 0c bf        ite        eq
0x00693832 00 22        moveq      r2, #0
0x00693834 01 22        movne      r2, #1
0x00693836 02 e0        b          #0x69383e
```

**Block 0x006938b6** â€” stop: `unconditional_branch`

```text
0x006938b6 1b b2        sxth       r3, r3
0x006938b8 05 f0 0f 05  and        r5, r5, #0xf
0x006938bc 31 68        ldr        r1, [r6]
0x006938be 9a 00        lsls       r2, r3, #2
0x006938c0 5b 00        lsls       r3, r3, #1
0x006938c2 95 40        lsls       r5, r2
0x006938c4 62 8b        ldrh       r2, [r4, #0x1a]
0x006938c6 15 43        orrs       r5, r2
0x006938c8 04 eb 83 02  add.w      r2, r4, r3, lsl #2
0x006938cc 13 46        mov        r3, r2
0x006938ce 65 83        strh       r5, [r4, #0x1a]
0x006938d0 d1 61        str        r1, [r2, #0x1c]
0x006938d2 d8 f8 00 20  ldr.w      r2, [r8]
0x006938d6 1a 62        str        r2, [r3, #0x20]
0x006938d8 bd 46        mov        sp, r7
0x006938da bd e8 f0 81  pop.w      {r4, r5, r6, r7, r8, pc}
0x006938de 00 bf        nop        
0x006938e0 38 a7        adr        r7, #0xe0
0x006938e2 51 00        lsls       r1, r2, #1
0x006938e4 0c 01        lsls       r4, r1, #4
0x006938e6 5b 00        lsls       r3, r3, #1
0x006938e8 0f 4b        ldr        r3, [pc, #0x3c]
0x006938ea 2d e9 f0 41  push.w     {r4, r5, r6, r7, r8, lr}
0x006938ee 14 46        mov        r4, r2
0x006938f0 0e 4a        ldr        r2, [pc, #0x38]
0x006938f2 7b 44        add        r3, pc
0x006938f4 06 46        mov        r6, r0
0x006938f6 0d 46        mov        r5, r1
0x006938f8 08 46        mov        r0, r1
0x006938fa 00 af        add        r7, sp, #0
0x006938fc 53 f8 02 80  ldr.w      r8, [r3, r2]
0x00693900 41 46        mov        r1, r8
0x00693902 db f7 b9 f8  bl         #0x66ea78
0x00693906 20 b1        cbz        r0, #0x693912
0x00693908 20 46        mov        r0, r4
0x0069390a 41 46        mov        r1, r8
0x0069390c db f7 b4 f8  bl         #0x66ea78
0x00693910 38 b9        cbnz       r0, #0x693922
0x00693912 30 46        mov        r0, r6
0x00693914 04 21        movs       r1, #4
0x00693916 2a 46        mov        r2, r5
0x00693918 23 46        mov        r3, r4
0x0069391a bd e8 f0 41  pop.w      {r4, r5, r6, r7, r8, lr}
0x0069391e ff f7 65 bf  b.w        #0x6937ec
```

**Block 0x0069383c** â€” stop: `unconditional_branch`

```text
0x0069383c 02 22        movs       r2, #2
0x0069383e 10 b2        sxth       r0, r2
0x00693840 81 00        lsls       r1, r0, #2
0x00693842 0b 41        asrs       r3, r1
0x00693844 03 f0 0f 03  and        r3, r3, #0xf
0x00693848 ab 42        cmp        r3, r5
0x0069384a 2c d1        bne        #0x6938a6
0x0069384c 01 2d        cmp        r5, #1
0x0069384e 0c d1        bne        #0x69386a
0x00693850 45 00        lsls       r5, r0, #1
0x00693852 31 46        mov        r1, r6
0x00693854 04 eb 85 00  add.w      r0, r4, r5, lsl #2
0x00693858 04 eb 85 04  add.w      r4, r4, r5, lsl #2
0x0069385c 1c 30        adds       r0, #0x1c
0x0069385e ff f7 63 fe  bl         #0x693528
0x00693862 04 f1 20 00  add.w      r0, r4, #0x20
0x00693866 41 46        mov        r1, r8
0x00693868 18 e0        b          #0x69389c
```

**Block 0x0069383e** â€” stop: `unconditional_branch`

```text
0x0069383e 10 b2        sxth       r0, r2
0x00693840 81 00        lsls       r1, r0, #2
0x00693842 0b 41        asrs       r3, r1
0x00693844 03 f0 0f 03  and        r3, r3, #0xf
0x00693848 ab 42        cmp        r3, r5
0x0069384a 2c d1        bne        #0x6938a6
0x0069384c 01 2d        cmp        r5, #1
0x0069384e 0c d1        bne        #0x69386a
0x00693850 45 00        lsls       r5, r0, #1
0x00693852 31 46        mov        r1, r6
0x00693854 04 eb 85 00  add.w      r0, r4, r5, lsl #2
0x00693858 04 eb 85 04  add.w      r4, r4, r5, lsl #2
0x0069385c 1c 30        adds       r0, #0x1c
0x0069385e ff f7 63 fe  bl         #0x693528
0x00693862 04 f1 20 00  add.w      r0, r4, #0x20
0x00693866 41 46        mov        r1, r8
0x00693868 18 e0        b          #0x69389c
```

**Block 0x00693630** â€” stop: `indirect_branch`

```text
0x00693630 01 3b        subs       r3, #1
0x00693632 03 2b        cmp        r3, #3
0x00693634 00 f2 c8 80  bhi.w      #0x6937c8
0x00693638 df e8 03 f0  tbb        [pc, r3]
```

Direct calls: `[{"at": "0x00693812", "mnemonic": "blx", "target": "0x000e5da4", "direct": true}, {"at": "0x00693812", "mnemonic": "blx", "target": "0x000e5da4", "direct": true}, {"at": "0x00693902", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069390c", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069385e", "mnemonic": "bl", "target": "0x00693528", "direct": true}, {"at": "0x0069385e", "mnemonic": "bl", "target": "0x00693528", "direct": true}]`
Branches: `[{"at": "0x00693628", "mnemonic": "beq.w", "target": "0x006937e0"}, {"at": "0x0069362e", "mnemonic": "b", "target": "0x006937d0"}, {"at": "0x006937fe", "mnemonic": "ble", "target": "0x00693816"}, {"at": "0x0069381a", "mnemonic": "beq", "target": "0x006938b6"}, {"at": "0x0069382a", "mnemonic": "bne", "target": "0x0069383c"}, {"at": "0x00693836", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x006937da", "mnemonic": "bne.w", "target": "0x00693630"}, {"at": "0x006937fe", "mnemonic": "ble", "target": "0x00693816"}, {"at": "0x0069381a", "mnemonic": "beq", "target": "0x006938b6"}, {"at": "0x0069382a", "mnemonic": "bne", "target": "0x0069383c"}, {"at": "0x00693836", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x0069381a", "mnemonic": "beq", "target": "0x006938b6"}, {"at": "0x0069382a", "mnemonic": "bne", "target": "0x0069383c"}, {"at": "0x00693836", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x0069391e", "mnemonic": "b.w", "target": "0x006937ec"}, {"at": "0x0069384a", "mnemonic": "bne", "target": "0x006938a6"}, {"at": "0x0069384e", "mnemonic": "bne", "target": "0x0069386a"}, {"at": "0x00693868", "mnemonic": "b", "target": "0x0069389c"}, {"at": "0x0069384a", "mnemonic": "bne", "target": "0x006938a6"}, {"at": "0x0069384e", "mnemonic": "bne", "target": "0x0069386a"}, {"at": "0x00693868", "mnemonic": "b", "target": "0x0069389c"}, {"at": "0x00693634", "mnemonic": "bhi.w", "target": "0x006937c8"}]`
PC-relative literals: `[{"at": "0x00693804", "target": "0x006938e0", "value": "0x0051a738"}, {"at": "0x0069380a", "target": "0x006938e4", "value": "0x005b010c"}, {"at": "0x00693804", "target": "0x006938e0", "value": "0x0051a738"}, {"at": "0x0069380a", "target": "0x006938e4", "value": "0x005b010c"}, {"at": "0x006938e8", "target": "0x00693928", "value": "0x0086781a"}, {"at": "0x006938f0", "target": "0x0069392c", "value": "0x00004e8c"}, {"at": "0x00693638", "target": "0x0069363c", "value": "0xc25c3f02"}]`

### 0x0068e4e2

CFG: 6 decoded instructions in 1 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x0068e4e2** â€” stop: `return_or_indirect_exit`

```text
0x0068e4e2 0b 68        ldr        r3, [r1]
0x0068e4e4 00 68        ldr        r0, [r0]
0x0068e4e6 80 b5        push       {r7, lr}
0x0068e4e8 18 18        adds       r0, r3, r0
0x0068e4ea 00 af        add        r7, sp, #0
0x0068e4ec 80 bd        pop        {r7, pc}
```

Direct calls: `[]`
Branches: `[]`
PC-relative literals: `[]`

## Interpretation limits

- Function entries are supplied local code targets; CFG boundaries remain bounded disassembly results, not recovered source symbols.
- Direct-call and tail-branch relationships establish static code edges only; runtime invocation is not observed.
- Offsets and data movement remain machine-level observations; no parameter/API or class names are assigned.
- No LIRO receiver acceptance, A7 setter invocation, capture-mode selection, sensor readout, or curtain suppression is inferred.
