# Sony A7 / A7S Silent-Shutter Probe 31

Generated UTC: 2026-12-31T09:15:56+00:00
Read-only static analysis. No firmware or library bytes were changed.

## Verified local inputs

- A7: 21420748 bytes; SHA-256 `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`; identity verified.
- A7S: 16184848 bytes; SHA-256 `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`; identity verified.

## Purpose

Trace the remaining A7S local helper leaves exposed by Probe30, increase the budget for the previously truncated 0x69361A path, capture Thumb CBZ/CBNZ branch targets correctly, and decode the ARM-state import/veneer stubs used by validation and diagnostic paths.

## Source edges from Probe30

- `0x697d44` at `0x697d54` -> `0x693d42` (BL).
- `0x697d44` at `0x697d60` -> `0x691e78` (tail B.W).
- `0x697d44` at `0x691e8e` -> `0x691b92` (BL).
- `0x697b96` at `0x697b9c` -> `0x691d14` (BL).
- `0x691f38` at `0x691f58` -> `0x691d52` (BL).
- `0x696c64` at `0x696d24` -> `0x696b32` (BL).
- `0x693536` at `0x69353c` -> `0x68e4fa` (BL).
- `0x69361a` at `0x693812` -> `0x000e5da4` (BLX ARM).
- `0x6975f4` at `0x69762e` -> `0x000e0478` (BLX ARM).
- `0x6937ec` at `0x6938ac` -> `0x69361a` (BL).

## Expanded A7S function traces

### 0x00693d42

CFG: 9 decoded instructions in 1 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00693d42** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x00693d42 98 b5        push       {r3, r4, r7, lr}
0x00693d44 04 46        mov        r4, r0
0x00693d46 00 af        add        r7, sp, #0
0x00693d48 ff f7 67 fc  bl         #0x69361a
0x00693d4c 20 46        mov        r0, r4
0x00693d4e 21 46        mov        r1, r4
0x00693d50 ff f7 be ff  bl         #0x693cd0
0x00693d54 20 46        mov        r0, r4
0x00693d56 98 bd        pop        {r3, r4, r7, pc}
```

Direct calls: `[{"at": "0x00693d48", "mnemonic": "bl", "target": "0x0069361a", "direct": true}, {"at": "0x00693d50", "mnemonic": "bl", "target": "0x00693cd0", "direct": true}]`
Branches: `[]`
PC-relative literals: `[]`

### 0x00691b92

CFG: 14 decoded instructions in 2 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00691b92** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x00691b92 02 68        ldr        r2, [r0]
0x00691b94 01 f0 03 01  and        r1, r1, #3
0x00691b98 03 46        mov        r3, r0
0x00691b9a 02 ea 01 00  and.w      r0, r2, r1
0x00691b9e 08 1a        subs       r0, r1, r0
0x00691ba0 18 bf        it         ne
0x00691ba2 01 20        movne      r0, #1
0x00691ba4 80 b5        push       {r7, lr}
0x00691ba6 00 af        add        r7, sp, #0
0x00691ba8 08 b1        cbz        r0, #0x691bae
0x00691baa 11 43        orrs       r1, r2
0x00691bac 19 60        str        r1, [r3]
0x00691bae 80 bd        pop        {r7, pc}
```

**Block 0x00691bae** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x00691bae 80 bd        pop        {r7, pc}
```

Direct calls: `[]`
Branches: `[{"at": "0x00691ba8", "mnemonic": "cbz", "target": "0x00691bae"}]`
PC-relative literals: `[]`

### 0x00691d14

CFG: 6 decoded instructions in 1 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00691d14** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x00691d14 00 23        movs       r3, #0
0x00691d16 43 60        str        r3, [r0, #4]
0x00691d18 80 b5        push       {r7, lr}
0x00691d1a 00 af        add        r7, sp, #0
0x00691d1c 03 60        str        r3, [r0]
0x00691d1e 80 bd        pop        {r7, pc}
```

Direct calls: `[]`
Branches: `[]`
PC-relative literals: `[]`

### 0x00691d52

CFG: 49 decoded instructions in 2 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00691d52** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x00691d52 2d e9 f0 43  push.w     {r4, r5, r6, r7, r8, sb, lr}
0x00691d56 83 b0        sub        sp, #0xc
0x00691d58 00 af        add        r7, sp, #0
0x00691d5a 0d 46        mov        r5, r1
0x00691d5c 07 f1 08 01  add.w      r1, r7, #8
0x00691d60 04 46        mov        r4, r0
0x00691d62 01 e9 0c 00  stmdb      r1, {r2, r3}
0x00691d66 00 68        ldr        r0, [r0]
0x00691d68 ff f7 07 ff  bl         #0x691b7a
0x00691d6c 97 e8 00 03  ldm.w      r7, {r8, sb}
0x00691d70 06 46        mov        r6, r0
0x00691d72 c8 b1        cbz        r0, #0x691da8
0x00691d74 19 f0 01 0f  tst.w      sb, #1
0x00691d78 4f ea 69 00  asr.w      r0, sb, #1
0x00691d7c 18 bf        it         ne
0x00691d7e 33 58        ldrne      r3, [r6, r0]
0x00691d80 30 44        add        r0, r6
0x00691d82 18 bf        it         ne
0x00691d84 53 f8 08 80  ldrne.w    r8, [r3, r8]
0x00691d88 c0 47        blx        r8
0x00691d8a 80 46        mov        r8, r0
0x00691d8c 30 46        mov        r0, r6
0x00691d8e ff f7 c7 ff  bl         #0x691d20
0x00691d92 20 46        mov        r0, r4
0x00691d94 41 46        mov        r1, r8
0x00691d96 ff f7 e7 fe  bl         #0x691b68
0x00691d9a b8 f1 00 0f  cmp.w      r8, #0
0x00691d9e 03 d1        bne        #0x691da8
0x00691da0 28 46        mov        r0, r5
0x00691da2 41 46        mov        r1, r8
0x00691da4 ff f7 e0 fe  bl         #0x691b68
0x00691da8 30 46        mov        r0, r6
0x00691daa 07 f1 0c 07  add.w      r7, r7, #0xc
0x00691dae bd 46        mov        sp, r7
0x00691db0 bd e8 f0 83  pop.w      {r4, r5, r6, r7, r8, sb, pc}
0x00691db4 40 68        ldr        r0, [r0, #4]
0x00691db6 80 b5        push       {r7, lr}
0x00691db8 c0 f3 40 00  ubfx       r0, r0, #1, #1
0x00691dbc 00 af        add        r7, sp, #0
0x00691dbe 80 bd        pop        {r7, pc}
```

**Block 0x00691da8** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x00691da8 30 46        mov        r0, r6
0x00691daa 07 f1 0c 07  add.w      r7, r7, #0xc
0x00691dae bd 46        mov        sp, r7
0x00691db0 bd e8 f0 83  pop.w      {r4, r5, r6, r7, r8, sb, pc}
0x00691db4 40 68        ldr        r0, [r0, #4]
0x00691db6 80 b5        push       {r7, lr}
0x00691db8 c0 f3 40 00  ubfx       r0, r0, #1, #1
0x00691dbc 00 af        add        r7, sp, #0
0x00691dbe 80 bd        pop        {r7, pc}
```

Direct calls: `[{"at": "0x00691d68", "mnemonic": "bl", "target": "0x00691b7a", "direct": true}, {"at": "0x00691d88", "mnemonic": "blx", "target": null, "direct": false}, {"at": "0x00691d8e", "mnemonic": "bl", "target": "0x00691d20", "direct": true}, {"at": "0x00691d96", "mnemonic": "bl", "target": "0x00691b68", "direct": true}, {"at": "0x00691da4", "mnemonic": "bl", "target": "0x00691b68", "direct": true}]`
Branches: `[{"at": "0x00691d72", "mnemonic": "cbz", "target": "0x00691da8"}, {"at": "0x00691d9e", "mnemonic": "bne", "target": "0x00691da8"}]`
PC-relative literals: `[]`

### 0x00696b32

CFG: 17 decoded instructions in 2 blocks. Limits: `{'max_blocks': 32, 'max_instructions': 220, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x00696b32** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x00696b32 88 42        cmp        r0, r1
0x00696b34 f0 b5        push       {r4, r5, r6, r7, lr}
0x00696b36 06 46        mov        r6, r0
0x00696b38 00 af        add        r7, sp, #0
0x00696b3a 0b d0        beq        #0x696b54
0x00696b3c 0d 46        mov        r5, r1
0x00696b3e 34 46        mov        r4, r6
0x00696b40 0f cd        ldm        r5!, {r0, r1, r2, r3}
0x00696b42 0f c4        stm        r4!, {r0, r1, r2, r3}
0x00696b44 0f cd        ldm        r5!, {r0, r1, r2, r3}
0x00696b46 0f c4        stm        r4!, {r0, r1, r2, r3}
0x00696b48 0f cd        ldm        r5!, {r0, r1, r2, r3}
0x00696b4a 0f c4        stm        r4!, {r0, r1, r2, r3}
0x00696b4c 95 e8 0f 00  ldm.w      r5, {r0, r1, r2, r3}
0x00696b50 84 e8 0f 00  stm.w      r4, {r0, r1, r2, r3}
0x00696b54 f0 bd        pop        {r4, r5, r6, r7, pc}
```

**Block 0x00696b54** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x00696b54 f0 bd        pop        {r4, r5, r6, r7, pc}
```

Direct calls: `[]`
Branches: `[{"at": "0x00696b3a", "mnemonic": "beq", "target": "0x00696b54"}]`
PC-relative literals: `[]`

### 0x0068e4fa

CFG: 18 decoded instructions in 2 blocks. Limits: `{'max_blocks': 28, 'max_instructions': 180, 'blocks_limit_reached': False, 'instruction_limit_reached': False}`.

**Block 0x0068e4fa** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x0068e4fa 0a 68        ldr        r2, [r1]
0x0068e4fc 03 68        ldr        r3, [r0]
0x0068e4fe 80 b5        push       {r7, lr}
0x0068e500 00 af        add        r7, sp, #0
0x0068e502 82 fb 03 23  smull      r2, r3, r2, r3
0x0068e506 00 2a        cmp        r2, #0
0x0068e508 73 f1 00 01  sbcs       r1, r3, #0
0x0068e50c 05 da        bge        #0x68e51a
0x0068e50e 4f f6 ff 70  movw       r0, #0xffff
0x0068e512 00 21        movs       r1, #0
0x0068e514 12 18        adds       r2, r2, r0
0x0068e516 43 eb 01 03  adc.w      r3, r3, r1
0x0068e51a 10 0c        lsrs       r0, r2, #0x10
0x0068e51c 40 ea 03 40  orr.w      r0, r0, r3, lsl #16
0x0068e520 80 bd        pop        {r7, pc}
```

**Block 0x0068e51a** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x0068e51a 10 0c        lsrs       r0, r2, #0x10
0x0068e51c 40 ea 03 40  orr.w      r0, r0, r3, lsl #16
0x0068e520 80 bd        pop        {r7, pc}
```

Direct calls: `[]`
Branches: `[{"at": "0x0068e50c", "mnemonic": "bge", "target": "0x0068e51a"}]`
PC-relative literals: `[]`

### 0x0069361a

CFG: 420 decoded instructions in 23 blocks. Limits: `{'max_blocks': 40, 'max_instructions': 420, 'blocks_limit_reached': True, 'instruction_limit_reached': True}`.

**Block 0x0069361a** Ã¢â‚¬â€ stop: `unconditional_branch`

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

**Block 0x006937e0** Ã¢â‚¬â€ stop: `unconditional_branch`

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

**Block 0x006937d0** Ã¢â‚¬â€ stop: `unconditional_branch`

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

**Block 0x00693816** Ã¢â‚¬â€ stop: `unconditional_branch`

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

**Block 0x006938b6** Ã¢â‚¬â€ stop: `unconditional_branch`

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

**Block 0x00693838** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x00693838 03 22        movs       r2, #3
0x0069383a 00 e0        b          #0x69383e
```

**Block 0x0069383c** Ã¢â‚¬â€ stop: `unconditional_branch`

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

**Block 0x0069383e** Ã¢â‚¬â€ stop: `unconditional_branch`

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

**Block 0x00693630** Ã¢â‚¬â€ stop: `indirect_branch`

```text
0x00693630 01 3b        subs       r3, #1
0x00693632 03 2b        cmp        r3, #3
0x00693634 00 f2 c8 80  bhi.w      #0x6937c8
0x00693638 df e8 03 f0  tbb        [pc, r3]
```

**Block 0x00693912** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x00693912 30 46        mov        r0, r6
0x00693914 04 21        movs       r1, #4
0x00693916 2a 46        mov        r2, r5
0x00693918 23 46        mov        r3, r4
0x0069391a bd e8 f0 41  pop.w      {r4, r5, r6, r7, r8, lr}
0x0069391e ff f7 65 bf  b.w        #0x6937ec
```

**Block 0x00693922** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x00693922 bd e8 f0 81  pop.w      {r4, r5, r6, r7, r8, pc}
0x00693926 00 bf        nop        
0x00693928 1a 78        ldrb       r2, [r3]
0x0069392a 86 00        lsls       r6, r0, #2
0x0069392c 8c 4e        ldr        r6, [pc, #0x230]
0x0069392e 00 00        movs       r0, r0
0x00693930 0b 4b        ldr        r3, [pc, #0x2c]
0x00693932 0c 4a        ldr        r2, [pc, #0x30]
0x00693934 7b 44        add        r3, pc
0x00693936 2d e9 f0 41  push.w     {r4, r5, r6, r7, r8, lr}
0x0069393a 06 46        mov        r6, r0
0x0069393c 9c 58        ldr        r4, [r3, r2]
0x0069393e 0d 46        mov        r5, r1
0x00693940 08 46        mov        r0, r1
0x00693942 00 af        add        r7, sp, #0
0x00693944 21 46        mov        r1, r4
0x00693946 db f7 97 f8  bl         #0x66ea78
0x0069394a 38 b9        cbnz       r0, #0x69395c
0x0069394c 30 46        mov        r0, r6
0x0069394e 03 21        movs       r1, #3
0x00693950 2a 46        mov        r2, r5
0x00693952 23 46        mov        r3, r4
0x00693954 bd e8 f0 41  pop.w      {r4, r5, r6, r7, r8, lr}
0x00693958 ff f7 48 bf  b.w        #0x6937ec
```

**Block 0x006937ec** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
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

**Block 0x006938a6** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x006938a6 03 2a        cmp        r2, #3
0x006938a8 04 d1        bne        #0x6938b4
0x006938aa 20 46        mov        r0, r4
0x006938ac ff f7 b5 fe  bl         #0x69361a
0x006938b0 00 23        movs       r3, #0
0x006938b2 00 e0        b          #0x6938b6
```

**Block 0x0069386a** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x0069386a 02 2d        cmp        r5, #2
0x0069386c 10 d1        bne        #0x693890
0x0069386e 45 00        lsls       r5, r0, #1
0x00693870 31 46        mov        r1, r6
0x00693872 04 eb 85 00  add.w      r0, r4, r5, lsl #2
0x00693876 04 eb 85 04  add.w      r4, r4, r5, lsl #2
0x0069387a 1c 30        adds       r0, #0x1c
0x0069387c ff f7 5b fe  bl         #0x693536
0x00693880 04 f1 20 00  add.w      r0, r4, #0x20
0x00693884 41 46        mov        r1, r8
0x00693886 bd 46        mov        sp, r7
0x00693888 bd e8 f0 41  pop.w      {r4, r5, r6, r7, r8, lr}
0x0069388c ff f7 53 be  b.w        #0x693536
```

**Block 0x0069389c** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x0069389c bd 46        mov        sp, r7
0x0069389e bd e8 f0 41  pop.w      {r4, r5, r6, r7, r8, lr}
0x006938a2 ff f7 41 be  b.w        #0x693528
```

**Block 0x006937c8** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x006937c8 63 8b        ldrh       r3, [r4, #0x1a]
0x006937ca 02 36        adds       r6, #2
0x006937cc 1b 11        asrs       r3, r3, #4
0x006937ce 63 83        strh       r3, [r4, #0x1a]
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

**Block 0x0069395c** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x0069395c bd e8 f0 81  pop.w      {r4, r5, r6, r7, r8, pc}
0x00693960 d8 77        strb       r0, [r3, #0x1f]
0x00693962 86 00        lsls       r6, r0, #2
0x00693964 8c 4e        ldr        r6, [pc, #0x230]
0x00693966 00 00        movs       r0, r0
0x00693968 1c 4b        ldr        r3, [pc, #0x70]
0x0069396a 2d e9 f0 41  push.w     {r4, r5, r6, r7, r8, lr}
0x0069396e 16 46        mov        r6, r2
0x00693970 1b 4a        ldr        r2, [pc, #0x6c]
0x00693972 7b 44        add        r3, pc
0x00693974 04 46        mov        r4, r0
0x00693976 0d 46        mov        r5, r1
0x00693978 08 46        mov        r0, r1
0x0069397a 00 af        add        r7, sp, #0
0x0069397c 53 f8 02 80  ldr.w      r8, [r3, r2]
0x00693980 41 46        mov        r1, r8
0x00693982 db f7 79 f8  bl         #0x66ea78
0x00693986 00 28        cmp        r0, #0
0x00693988 21 d0        beq        #0x6939ce
0x0069398a 30 46        mov        r0, r6
0x0069398c 41 46        mov        r1, r8
0x0069398e db f7 73 f8  bl         #0x66ea78
0x00693992 00 28        cmp        r0, #0
0x00693994 1f d1        bne        #0x6939d6
0x00693996 1a e0        b          #0x6939ce
```

**Block 0x006938b4** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x006938b4 53 1c        adds       r3, r2, #1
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

**Block 0x00693890** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x00693890 03 2d        cmp        r5, #3
0x00693892 08 d1        bne        #0x6938a6
0x00693894 04 eb c0 00  add.w      r0, r4, r0, lsl #3
0x00693898 31 46        mov        r1, r6
0x0069389a 1c 30        adds       r0, #0x1c
0x0069389c bd 46        mov        sp, r7
0x0069389e bd e8 f0 41  pop.w      {r4, r5, r6, r7, r8, lr}
0x006938a2 ff f7 41 be  b.w        #0x693528
```

**Block 0x00693536** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x00693536 98 b5        push       {r3, r4, r7, lr}
0x00693538 00 af        add        r7, sp, #0
0x0069353a 04 46        mov        r4, r0
0x0069353c fa f7 dd ff  bl         #0x68e4fa
0x00693540 20 60        str        r0, [r4]
0x00693542 98 bd        pop        {r3, r4, r7, pc}
```

**Block 0x00693528** Ã¢â‚¬â€ stop: `return_or_indirect_exit`

```text
0x00693528 98 b5        push       {r3, r4, r7, lr}
0x0069352a 00 af        add        r7, sp, #0
0x0069352c 04 46        mov        r4, r0
0x0069352e fa f7 d8 ff  bl         #0x68e4e2
0x00693532 20 60        str        r0, [r4]
0x00693534 98 bd        pop        {r3, r4, r7, pc}
```

**Block 0x006939ce** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x006939ce 63 8b        ldrh       r3, [r4, #0x1a]
0x006939d0 00 2b        cmp        r3, #0
0x006939d2 e1 d0        beq        #0x693998
0x006939d4 f3 e7        b          #0x6939be
```

**Block 0x006939d6** Ã¢â‚¬â€ stop: `instruction_limit`

```text
0x006939d6 bd e8 f0 81  pop.w      {r4, r5, r6, r7, r8, pc}
0x006939da 00 bf        nop        
0x006939dc 9a 77        strb       r2, [r3, #0x1e]
0x006939de 86 00        lsls       r6, r0, #2
0x006939e0 d4 72        strb       r4, [r2, #0xb]
0x006939e2 00 00        movs       r0, r0
0x006939e4 1c 4b        ldr        r3, [pc, #0x70]
0x006939e6 2d e9 f0 41  push.w     {r4, r5, r6, r7, r8, lr}
0x006939ea 16 46        mov        r6, r2
0x006939ec 1b 4a        ldr        r2, [pc, #0x6c]
0x006939ee 7b 44        add        r3, pc
0x006939f0 04 46        mov        r4, r0
0x006939f2 0d 46        mov        r5, r1
0x006939f4 08 46        mov        r0, r1
0x006939f6 00 af        add        r7, sp, #0
0x006939f8 53 f8 02 80  ldr.w      r8, [r3, r2]
0x006939fc 41 46        mov        r1, r8
```

Direct calls: `[{"at": "0x00693812", "mnemonic": "blx", "target": "0x000e5da4", "direct": true}, {"at": "0x00693812", "mnemonic": "blx", "target": "0x000e5da4", "direct": true}, {"at": "0x00693902", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069390c", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069385e", "mnemonic": "bl", "target": "0x00693528", "direct": true}, {"at": "0x0069385e", "mnemonic": "bl", "target": "0x00693528", "direct": true}, {"at": "0x00693946", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x00693812", "mnemonic": "blx", "target": "0x000e5da4", "direct": true}, {"at": "0x006938ac", "mnemonic": "bl", "target": "0x0069361a", "direct": true}, {"at": "0x0069387c", "mnemonic": "bl", "target": "0x00693536", "direct": true}, {"at": "0x00693812", "mnemonic": "blx", "target": "0x000e5da4", "direct": true}, {"at": "0x00693982", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069398e", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x00693902", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069390c", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069353c", "mnemonic": "bl", "target": "0x0068e4fa", "direct": true}, {"at": "0x0069352e", "mnemonic": "bl", "target": "0x0068e4e2", "direct": true}]`
Branches: `[{"at": "0x00693628", "mnemonic": "beq.w", "target": "0x006937e0"}, {"at": "0x0069362e", "mnemonic": "b", "target": "0x006937d0"}, {"at": "0x006937fe", "mnemonic": "ble", "target": "0x00693816"}, {"at": "0x0069381a", "mnemonic": "beq", "target": "0x006938b6"}, {"at": "0x00693824", "mnemonic": "cbnz", "target": "0x00693838"}, {"at": "0x0069382a", "mnemonic": "bne", "target": "0x0069383c"}, {"at": "0x00693836", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x006937da", "mnemonic": "bne.w", "target": "0x00693630"}, {"at": "0x006937fe", "mnemonic": "ble", "target": "0x00693816"}, {"at": "0x0069381a", "mnemonic": "beq", "target": "0x006938b6"}, {"at": "0x00693824", "mnemonic": "cbnz", "target": "0x00693838"}, {"at": "0x0069382a", "mnemonic": "bne", "target": "0x0069383c"}, {"at": "0x00693836", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x0069381a", "mnemonic": "beq", "target": "0x006938b6"}, {"at": "0x00693824", "mnemonic": "cbnz", "target": "0x00693838"}, {"at": "0x0069382a", "mnemonic": "bne", "target": "0x0069383c"}, {"at": "0x00693836", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x00693906", "mnemonic": "cbz", "target": "0x00693912"}, {"at": "0x00693910", "mnemonic": "cbnz", "target": "0x00693922"}, {"at": "0x0069391e", "mnemonic": "b.w", "target": "0x006937ec"}, {"at": "0x0069383a", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x0069384a", "mnemonic": "bne", "target": "0x006938a6"}, {"at": "0x0069384e", "mnemonic": "bne", "target": "0x0069386a"}, {"at": "0x00693868", "mnemonic": "b", "target": "0x0069389c"}, {"at": "0x0069384a", "mnemonic": "bne", "target": "0x006938a6"}, {"at": "0x0069384e", "mnemonic": "bne", "target": "0x0069386a"}, {"at": "0x00693868", "mnemonic": "b", "target": "0x0069389c"}, {"at": "0x00693634", "mnemonic": "bhi.w", "target": "0x006937c8"}, {"at": "0x0069391e", "mnemonic": "b.w", "target": "0x006937ec"}, {"at": "0x0069394a", "mnemonic": "cbnz", "target": "0x0069395c"}, {"at": "0x00693958", "mnemonic": "b.w", "target": "0x006937ec"}, {"at": "0x006937fe", "mnemonic": "ble", "target": "0x00693816"}, {"at": "0x0069381a", "mnemonic": "beq", "target": "0x006938b6"}, {"at": "0x00693824", "mnemonic": "cbnz", "target": "0x00693838"}, {"at": "0x0069382a", "mnemonic": "bne", "target": "0x0069383c"}, {"at": "0x00693836", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x006938a8", "mnemonic": "bne", "target": "0x006938b4"}, {"at": "0x006938b2", "mnemonic": "b", "target": "0x006938b6"}, {"at": "0x0069386c", "mnemonic": "bne", "target": "0x00693890"}, {"at": "0x0069388c", "mnemonic": "b.w", "target": "0x00693536"}, {"at": "0x006938a2", "mnemonic": "b.w", "target": "0x00693528"}, {"at": "0x006937da", "mnemonic": "bne.w", "target": "0x00693630"}, {"at": "0x006937fe", "mnemonic": "ble", "target": "0x00693816"}, {"at": "0x0069381a", "mnemonic": "beq", "target": "0x006938b6"}, {"at": "0x00693824", "mnemonic": "cbnz", "target": "0x00693838"}, {"at": "0x0069382a", "mnemonic": "bne", "target": "0x0069383c"}, {"at": "0x00693836", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x00693988", "mnemonic": "beq", "target": "0x006939ce"}, {"at": "0x00693994", "mnemonic": "bne", "target": "0x006939d6"}, {"at": "0x00693996", "mnemonic": "b", "target": "0x006939ce"}, {"at": "0x00693906", "mnemonic": "cbz", "target": "0x00693912"}, {"at": "0x00693910", "mnemonic": "cbnz", "target": "0x00693922"}, {"at": "0x0069391e", "mnemonic": "b.w", "target": "0x006937ec"}, {"at": "0x00693892", "mnemonic": "bne", "target": "0x006938a6"}, {"at": "0x006938a2", "mnemonic": "b.w", "target": "0x00693528"}, {"at": "0x006939d2", "mnemonic": "beq", "target": "0x00693998"}, {"at": "0x006939d4", "mnemonic": "b", "target": "0x006939be"}]`
PC-relative literals: `[{"at": "0x00693804", "target": "0x006938e0", "value": "0x0051a738", "relocations_at_target": []}, {"at": "0x0069380a", "target": "0x006938e4", "value": "0x005b010c", "relocations_at_target": []}, {"at": "0x00693804", "target": "0x006938e0", "value": "0x0051a738", "relocations_at_target": []}, {"at": "0x0069380a", "target": "0x006938e4", "value": "0x005b010c", "relocations_at_target": []}, {"at": "0x006938e8", "target": "0x00693928", "value": "0x0086781a", "relocations_at_target": []}, {"at": "0x006938f0", "target": "0x0069392c", "value": "0x00004e8c", "relocations_at_target": []}, {"at": "0x00693638", "target": "0x0069363c", "value": "0xc25c3f02", "relocations_at_target": []}, {"at": "0x0069392c", "target": "0x00693b60", "value": "0x3000f8c9", "relocations_at_target": []}, {"at": "0x00693930", "target": "0x00693960", "value": "0x008677d8", "relocations_at_target": []}, {"at": "0x00693932", "target": "0x00693964", "value": "0x00004e8c", "relocations_at_target": []}, {"at": "0x00693804", "target": "0x006938e0", "value": "0x0051a738", "relocations_at_target": []}, {"at": "0x0069380a", "target": "0x006938e4", "value": "0x005b010c", "relocations_at_target": []}, {"at": "0x00693804", "target": "0x006938e0", "value": "0x0051a738", "relocations_at_target": []}, {"at": "0x0069380a", "target": "0x006938e4", "value": "0x005b010c", "relocations_at_target": []}, {"at": "0x00693964", "target": "0x00693b98", "value": "0x2600461c", "relocations_at_target": []}, {"at": "0x00693968", "target": "0x006939dc", "value": "0x0086779a", "relocations_at_target": []}, {"at": "0x00693970", "target": "0x006939e0", "value": "0x000072d4", "relocations_at_target": []}, {"at": "0x006938e8", "target": "0x00693928", "value": "0x0086781a", "relocations_at_target": []}, {"at": "0x006938f0", "target": "0x0069392c", "value": "0x00004e8c", "relocations_at_target": []}, {"at": "0x006939e4", "target": "0x00693a58", "value": "0x0086771e", "relocations_at_target": []}, {"at": "0x006939ec", "target": "0x00693a5c", "value": "0x00004e8c", "relocations_at_target": []}]`

### 0x006937ec

CFG: 260 decoded instructions in 15 blocks. Limits: `{'max_blocks': 40, 'max_instructions': 260, 'blocks_limit_reached': True, 'instruction_limit_reached': True}`.

**Block 0x006937ec** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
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

**Block 0x00693816** Ã¢â‚¬â€ stop: `unconditional_branch`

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

**Block 0x006938b6** Ã¢â‚¬â€ stop: `unconditional_branch`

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

**Block 0x00693838** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x00693838 03 22        movs       r2, #3
0x0069383a 00 e0        b          #0x69383e
```

**Block 0x0069383c** Ã¢â‚¬â€ stop: `unconditional_branch`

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

**Block 0x0069383e** Ã¢â‚¬â€ stop: `unconditional_branch`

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

**Block 0x00693912** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x00693912 30 46        mov        r0, r6
0x00693914 04 21        movs       r1, #4
0x00693916 2a 46        mov        r2, r5
0x00693918 23 46        mov        r3, r4
0x0069391a bd e8 f0 41  pop.w      {r4, r5, r6, r7, r8, lr}
0x0069391e ff f7 65 bf  b.w        #0x6937ec
```

**Block 0x00693922** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x00693922 bd e8 f0 81  pop.w      {r4, r5, r6, r7, r8, pc}
0x00693926 00 bf        nop        
0x00693928 1a 78        ldrb       r2, [r3]
0x0069392a 86 00        lsls       r6, r0, #2
0x0069392c 8c 4e        ldr        r6, [pc, #0x230]
0x0069392e 00 00        movs       r0, r0
0x00693930 0b 4b        ldr        r3, [pc, #0x2c]
0x00693932 0c 4a        ldr        r2, [pc, #0x30]
0x00693934 7b 44        add        r3, pc
0x00693936 2d e9 f0 41  push.w     {r4, r5, r6, r7, r8, lr}
0x0069393a 06 46        mov        r6, r0
0x0069393c 9c 58        ldr        r4, [r3, r2]
0x0069393e 0d 46        mov        r5, r1
0x00693940 08 46        mov        r0, r1
0x00693942 00 af        add        r7, sp, #0
0x00693944 21 46        mov        r1, r4
0x00693946 db f7 97 f8  bl         #0x66ea78
0x0069394a 38 b9        cbnz       r0, #0x69395c
0x0069394c 30 46        mov        r0, r6
0x0069394e 03 21        movs       r1, #3
0x00693950 2a 46        mov        r2, r5
0x00693952 23 46        mov        r3, r4
0x00693954 bd e8 f0 41  pop.w      {r4, r5, r6, r7, r8, lr}
0x00693958 ff f7 48 bf  b.w        #0x6937ec
```

**Block 0x006938a6** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x006938a6 03 2a        cmp        r2, #3
0x006938a8 04 d1        bne        #0x6938b4
0x006938aa 20 46        mov        r0, r4
0x006938ac ff f7 b5 fe  bl         #0x69361a
0x006938b0 00 23        movs       r3, #0
0x006938b2 00 e0        b          #0x6938b6
```

**Block 0x0069386a** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x0069386a 02 2d        cmp        r5, #2
0x0069386c 10 d1        bne        #0x693890
0x0069386e 45 00        lsls       r5, r0, #1
0x00693870 31 46        mov        r1, r6
0x00693872 04 eb 85 00  add.w      r0, r4, r5, lsl #2
0x00693876 04 eb 85 04  add.w      r4, r4, r5, lsl #2
0x0069387a 1c 30        adds       r0, #0x1c
0x0069387c ff f7 5b fe  bl         #0x693536
0x00693880 04 f1 20 00  add.w      r0, r4, #0x20
0x00693884 41 46        mov        r1, r8
0x00693886 bd 46        mov        sp, r7
0x00693888 bd e8 f0 41  pop.w      {r4, r5, r6, r7, r8, lr}
0x0069388c ff f7 53 be  b.w        #0x693536
```

**Block 0x0069389c** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x0069389c bd 46        mov        sp, r7
0x0069389e bd e8 f0 41  pop.w      {r4, r5, r6, r7, r8, lr}
0x006938a2 ff f7 41 be  b.w        #0x693528
```

**Block 0x0069395c** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x0069395c bd e8 f0 81  pop.w      {r4, r5, r6, r7, r8, pc}
0x00693960 d8 77        strb       r0, [r3, #0x1f]
0x00693962 86 00        lsls       r6, r0, #2
0x00693964 8c 4e        ldr        r6, [pc, #0x230]
0x00693966 00 00        movs       r0, r0
0x00693968 1c 4b        ldr        r3, [pc, #0x70]
0x0069396a 2d e9 f0 41  push.w     {r4, r5, r6, r7, r8, lr}
0x0069396e 16 46        mov        r6, r2
0x00693970 1b 4a        ldr        r2, [pc, #0x6c]
0x00693972 7b 44        add        r3, pc
0x00693974 04 46        mov        r4, r0
0x00693976 0d 46        mov        r5, r1
0x00693978 08 46        mov        r0, r1
0x0069397a 00 af        add        r7, sp, #0
0x0069397c 53 f8 02 80  ldr.w      r8, [r3, r2]
0x00693980 41 46        mov        r1, r8
0x00693982 db f7 79 f8  bl         #0x66ea78
0x00693986 00 28        cmp        r0, #0
0x00693988 21 d0        beq        #0x6939ce
0x0069398a 30 46        mov        r0, r6
0x0069398c 41 46        mov        r1, r8
0x0069398e db f7 73 f8  bl         #0x66ea78
0x00693992 00 28        cmp        r0, #0
0x00693994 1f d1        bne        #0x6939d6
0x00693996 1a e0        b          #0x6939ce
```

**Block 0x006938b4** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x006938b4 53 1c        adds       r3, r2, #1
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

**Block 0x00693890** Ã¢â‚¬â€ stop: `unconditional_branch`

```text
0x00693890 03 2d        cmp        r5, #3
0x00693892 08 d1        bne        #0x6938a6
0x00693894 04 eb c0 00  add.w      r0, r4, r0, lsl #3
0x00693898 31 46        mov        r1, r6
0x0069389a 1c 30        adds       r0, #0x1c
0x0069389c bd 46        mov        sp, r7
0x0069389e bd e8 f0 41  pop.w      {r4, r5, r6, r7, r8, lr}
0x006938a2 ff f7 41 be  b.w        #0x693528
```

**Block 0x00693536** Ã¢â‚¬â€ stop: `instruction_limit`

```text
0x00693536 98 b5        push       {r3, r4, r7, lr}
0x00693538 00 af        add        r7, sp, #0
0x0069353a 04 46        mov        r4, r0
0x0069353c fa f7 dd ff  bl         #0x68e4fa
0x00693540 20 60        str        r0, [r4]
```

Direct calls: `[{"at": "0x00693812", "mnemonic": "blx", "target": "0x000e5da4", "direct": true}, {"at": "0x00693902", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069390c", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069385e", "mnemonic": "bl", "target": "0x00693528", "direct": true}, {"at": "0x0069385e", "mnemonic": "bl", "target": "0x00693528", "direct": true}, {"at": "0x00693946", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x006938ac", "mnemonic": "bl", "target": "0x0069361a", "direct": true}, {"at": "0x0069387c", "mnemonic": "bl", "target": "0x00693536", "direct": true}, {"at": "0x00693982", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069398e", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x00693902", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069390c", "mnemonic": "bl", "target": "0x0066ea78", "direct": true}, {"at": "0x0069353c", "mnemonic": "bl", "target": "0x0068e4fa", "direct": true}]`
Branches: `[{"at": "0x006937fe", "mnemonic": "ble", "target": "0x00693816"}, {"at": "0x0069381a", "mnemonic": "beq", "target": "0x006938b6"}, {"at": "0x00693824", "mnemonic": "cbnz", "target": "0x00693838"}, {"at": "0x0069382a", "mnemonic": "bne", "target": "0x0069383c"}, {"at": "0x00693836", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x0069381a", "mnemonic": "beq", "target": "0x006938b6"}, {"at": "0x00693824", "mnemonic": "cbnz", "target": "0x00693838"}, {"at": "0x0069382a", "mnemonic": "bne", "target": "0x0069383c"}, {"at": "0x00693836", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x00693906", "mnemonic": "cbz", "target": "0x00693912"}, {"at": "0x00693910", "mnemonic": "cbnz", "target": "0x00693922"}, {"at": "0x0069391e", "mnemonic": "b.w", "target": "0x006937ec"}, {"at": "0x0069383a", "mnemonic": "b", "target": "0x0069383e"}, {"at": "0x0069384a", "mnemonic": "bne", "target": "0x006938a6"}, {"at": "0x0069384e", "mnemonic": "bne", "target": "0x0069386a"}, {"at": "0x00693868", "mnemonic": "b", "target": "0x0069389c"}, {"at": "0x0069384a", "mnemonic": "bne", "target": "0x006938a6"}, {"at": "0x0069384e", "mnemonic": "bne", "target": "0x0069386a"}, {"at": "0x00693868", "mnemonic": "b", "target": "0x0069389c"}, {"at": "0x0069391e", "mnemonic": "b.w", "target": "0x006937ec"}, {"at": "0x0069394a", "mnemonic": "cbnz", "target": "0x0069395c"}, {"at": "0x00693958", "mnemonic": "b.w", "target": "0x006937ec"}, {"at": "0x006938a8", "mnemonic": "bne", "target": "0x006938b4"}, {"at": "0x006938b2", "mnemonic": "b", "target": "0x006938b6"}, {"at": "0x0069386c", "mnemonic": "bne", "target": "0x00693890"}, {"at": "0x0069388c", "mnemonic": "b.w", "target": "0x00693536"}, {"at": "0x006938a2", "mnemonic": "b.w", "target": "0x00693528"}, {"at": "0x00693988", "mnemonic": "beq", "target": "0x006939ce"}, {"at": "0x00693994", "mnemonic": "bne", "target": "0x006939d6"}, {"at": "0x00693996", "mnemonic": "b", "target": "0x006939ce"}, {"at": "0x00693906", "mnemonic": "cbz", "target": "0x00693912"}, {"at": "0x00693910", "mnemonic": "cbnz", "target": "0x00693922"}, {"at": "0x0069391e", "mnemonic": "b.w", "target": "0x006937ec"}, {"at": "0x00693892", "mnemonic": "bne", "target": "0x006938a6"}, {"at": "0x006938a2", "mnemonic": "b.w", "target": "0x00693528"}]`
PC-relative literals: `[{"at": "0x00693804", "target": "0x006938e0", "value": "0x0051a738", "relocations_at_target": []}, {"at": "0x0069380a", "target": "0x006938e4", "value": "0x005b010c", "relocations_at_target": []}, {"at": "0x006938e8", "target": "0x00693928", "value": "0x0086781a", "relocations_at_target": []}, {"at": "0x006938f0", "target": "0x0069392c", "value": "0x00004e8c", "relocations_at_target": []}, {"at": "0x0069392c", "target": "0x00693b60", "value": "0x3000f8c9", "relocations_at_target": []}, {"at": "0x00693930", "target": "0x00693960", "value": "0x008677d8", "relocations_at_target": []}, {"at": "0x00693932", "target": "0x00693964", "value": "0x00004e8c", "relocations_at_target": []}, {"at": "0x00693964", "target": "0x00693b98", "value": "0x2600461c", "relocations_at_target": []}, {"at": "0x00693968", "target": "0x006939dc", "value": "0x0086779a", "relocations_at_target": []}, {"at": "0x00693970", "target": "0x006939e0", "value": "0x000072d4", "relocations_at_target": []}, {"at": "0x006938e8", "target": "0x00693928", "value": "0x0086781a", "relocations_at_target": []}, {"at": "0x006938f0", "target": "0x0069392c", "value": "0x00004e8c", "relocations_at_target": []}]`

## ARM-state stub traces

### 0x000e0478

Mapping: `{"file_offset": 918648, "segment": {"type": 1, "offset": 0, "vaddr": 0, "filesz": 15299344, "memsz": 15299344, "flags": 5}}`

```text
0x000e0478 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e047c 1b ca 8c e2  add        ip, ip, #0x1b000
0x000e0480 cc f5 bc e5  ldr        pc, [ip, #0x5cc]!
0x000e0484 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e0488 1b ca 8c e2  add        ip, ip, #0x1b000
0x000e048c c4 f5 bc e5  ldr        pc, [ip, #0x5c4]!
0x000e0490 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e0494 1b ca 8c e2  add        ip, ip, #0x1b000
0x000e0498 bc f5 bc e5  ldr        pc, [ip, #0x5bc]!
0x000e049c 78 47 c0 46  uxtab16mi  r4, r0, r8, ror #8
0x000e04a0 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e04a4 1b ca 8c e2  add        ip, ip, #0x1b000
0x000e04a8 b0 f5 bc e5  ldr        pc, [ip, #0x5b0]!
0x000e04ac 78 47 c0 46  uxtab16mi  r4, r0, r8, ror #8
0x000e04b0 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e04b4 1b ca 8c e2  add        ip, ip, #0x1b000
0x000e04b8 a4 f5 bc e5  ldr        pc, [ip, #0x5a4]!
0x000e04bc 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e04c0 1b ca 8c e2  add        ip, ip, #0x1b000
0x000e04c4 9c f5 bc e5  ldr        pc, [ip, #0x59c]!
```

PC-relative slots: `[]`

### 0x000e5da4

Mapping: `{"file_offset": 941476, "segment": {"type": 1, "offset": 0, "vaddr": 0, "filesz": 15299344, "memsz": 15299344, "flags": 5}}`

```text
0x000e5da4 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e5da8 17 ca 8c e2  add        ip, ip, #0x17000
0x000e5dac c8 f8 bc e5  ldr        pc, [ip, #0x8c8]!
0x000e5db0 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e5db4 17 ca 8c e2  add        ip, ip, #0x17000
0x000e5db8 c0 f8 bc e5  ldr        pc, [ip, #0x8c0]!
0x000e5dbc 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e5dc0 17 ca 8c e2  add        ip, ip, #0x17000
0x000e5dc4 b8 f8 bc e5  ldr        pc, [ip, #0x8b8]!
0x000e5dc8 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e5dcc 17 ca 8c e2  add        ip, ip, #0x17000
0x000e5dd0 b0 f8 bc e5  ldr        pc, [ip, #0x8b0]!
0x000e5dd4 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e5dd8 17 ca 8c e2  add        ip, ip, #0x17000
0x000e5ddc a8 f8 bc e5  ldr        pc, [ip, #0x8a8]!
0x000e5de0 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e5de4 17 ca 8c e2  add        ip, ip, #0x17000
0x000e5de8 a0 f8 bc e5  ldr        pc, [ip, #0x8a0]!
0x000e5dec 0e c6 8f e2  add        ip, pc, #0xe00000
0x000e5df0 17 ca 8c e2  add        ip, ip, #0x17000
```

PC-relative slots: `[]`

## Interpretation limits

- Function entries are supplied local code targets; CFG boundaries remain bounded disassembly results, not recovered source symbols.
- The 0x69361A root is traced with a larger instruction budget; any remaining limit or cross-function tail edge is reported, not silently treated as a complete function.
- CBZ/CBNZ targets are extracted from their second Thumb instruction operand and queued as conditional CFG edges.
- ARM-state stub decoding records PC-relative slot words and exact REL entries when present; a stub's high-level meaning is not assigned unless its dynamic symbol/relocation resolves it.
- Direct-call and tail-branch relationships establish static code edges only; runtime invocation is not observed.
- Offsets, floating-point operations and data movement remain machine-level observations; no parameter/API or class names are assigned.
- No LIRO receiver acceptance, A7 setter invocation, capture-mode selection, sensor readout, or curtain suppression is inferred.
