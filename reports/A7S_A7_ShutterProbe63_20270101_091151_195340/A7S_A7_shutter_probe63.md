# Probe 63 — registry-cell initialization and references
Read-only, hash-verified bounded Thumb traces. Candidate registry identity and runtime initialization remain unproven.
## A7
- Input: 21420748 bytes; SHA-256 `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`; verified.
- Candidate cell: `0x1476240`; static file value: `None`.
- Section mapping: `[{'name': '.bss', 'type': 'SHT_NOBITS', 'address': '0x1475568', 'size': 212916}]`; PT_LOAD mapping: `[{'vaddr': '0x1333000', 'filesz': 1320296, 'memsz': 1533212, 'file_backed': False, 'memory_mapped': True}]`.
- PC-relative literal references: 48.
- References with direct cell writes in bounded linear flow: 2.
- Direct call candidates: `{'0x45250c': ['0x494070'], '0x4523b8': ['0x45252a']}`.
### startup
```asm
0x494054 push {r4, r5, r7, lr}
0x494056 mov r4, r0
0x494058 add r7, sp, #0
0x49405a bl #0x466558
0x49405e bl #0x4695cc
0x494062 bl #0x45ebac
0x494066 bl #0x4982e4
0x49406a bl #0x4926d4
0x49406e ldr r0, [r4, #4]
0x494070 bl #0x45250c
0x494074 bl #0x490f38
0x494078 bl #0x495578
0x49407c bl #0x458490
0x494080 bl #0x47b8c8
0x494084 movs r2, #0x64
0x494086 mov r3, r2
0x494088 ldr r0, [r4, #4]
0x49408a movs r1, #0x78
0x49408c bl #0x476ef4
0x494090 movs r1, #0x32
0x494092 movs r0, #0x3c
0x494094 mov r2, r1
0x494096 bl #0x471764
0x49409a bl #0x48daa8
0x49409e pop.w {r4, r5, r7, lr}
0x4940a2 b.w #0x466abc
```
Calls: `[{'site': '0x49405a', 'target': '0x466558'}, {'site': '0x49405e', 'target': '0x4695cc'}, {'site': '0x494062', 'target': '0x45ebac'}, {'site': '0x494066', 'target': '0x4982e4'}, {'site': '0x49406a', 'target': '0x4926d4'}, {'site': '0x494070', 'target': '0x45250c'}, {'site': '0x494074', 'target': '0x490f38'}, {'site': '0x494078', 'target': '0x495578'}, {'site': '0x49407c', 'target': '0x458490'}, {'site': '0x494080', 'target': '0x47b8c8'}, {'site': '0x49408c', 'target': '0x476ef4'}, {'site': '0x494096', 'target': '0x471764'}, {'site': '0x49409a', 'target': '0x48daa8'}]`
PC-relative literals: `[]`
### lazy_initializer
```asm
0x45250c push.w {r4, r5, r6, r7, r8, lr}
0x452510 mov r6, r0
0x452512 ldr r5, [pc, #0x30]
0x452514 add r7, sp, #0
0x452516 movs r0, #0
0x452518 bl #0x44faa8
0x45251c ldr r3, [r5]
0x45251e cbnz r3, #0x452530
0x452520 movs r0, #0xb0
0x452522 blx #0x190454
0x452526 mov r1, r6
0x452528 mov r4, r0
0x45252a bl #0x4523b8
0x45252e str r4, [r5]
0x452530 movs r0, #1
0x452532 pop.w {r4, r5, r6, r7, r8, lr}
0x452536 b.w #0x44faa8
```
Calls: `[{'site': '0x452518', 'target': '0x44faa8'}, {'site': '0x452522', 'target': '0x190454'}, {'site': '0x45252a', 'target': '0x4523b8'}]`
PC-relative literals: `[{'site': '0x452512', 'target': '0x452544', 'value': '0x1476240'}]`
### constructor_candidate
```asm
0x4523b8 push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x4523bc sub sp, #0x2c
0x4523be add r7, sp, #0
0x4523c0 mov r4, r0
0x4523c2 bl #0x44fb78
0x4523c6 ldr r3, [pc, #0x13c]
0x4523c8 mov r5, r4
0x4523ca add.w fp, r4, #0x78
0x4523ce add.w sl, r4, #0x84
0x4523d2 add.w sb, r4, #0x90
0x4523d6 add.w r8, r4, #0x9c
0x4523da str r3, [r5], #0x18
0x4523de mov r0, r5
0x4523e0 bl #0x450c74
0x4523e4 add.w r3, r4, #0x30
0x4523e8 mov r0, r3
0x4523ea str r3, [r7, #0xc]
0x4523ec bl #0x450cc0
0x4523f0 add.w r3, r4, #0x48
0x4523f4 mov r0, r3
0x4523f6 str r3, [r7, #8]
0x4523f8 bl #0x450d0c
0x4523fc add.w r3, r4, #0x60
0x452400 mov r0, r3
0x452402 str r3, [r7, #4]
0x452404 bl #0x450464
0x452408 add.w r3, r4, #0x6c
0x45240c mov r0, r3
0x45240e str r3, [r7]
0x452410 bl #0x45048e
0x452414 mov r0, fp
0x452416 bl #0x45048e
0x45241a mov r0, sl
0x45241c bl #0x4504b8
0x452420 mov r0, sb
0x452422 bl #0x4504e2
0x452426 mov r0, r8
0x452428 bl #0x450510
0x45242c movs r6, #0
0x45242e movs r3, #0xa
0x452430 mov r0, fp
0x452432 str r3, [r4, #0x10]
0x452434 str r6, [r4, #8]
0x452436 bl #0x4500a6
0x45243a mov r0, sl
0x45243c bl #0x4500bc
0x452440 mov r0, r5
0x452442 bl #0x451faa
0x452446 ldr r0, [r7, #0xc]
0x452448 bl #0x452096
0x45244c ldr r0, [r7, #8]
0x45244e bl #0x45223e
0x452452 ldr r0, [r7]
0x452454 bl #0x4500a6
0x452458 ldr r0, [r7, #4]
0x45245a bl #0x4500d2
0x45245e mov r0, sb
0x452460 bl #0x4500e8
0x452464 mov r0, r8
0x452466 bl #0x450dc0
0x45246a str.w r6, [r4, #0xa4]
0x45246e str.w r6, [r4, #0xa8]
0x452472 movs r1, #0x80
0x452474 ldr r0, [r4, #4]
0x452476 mov r2, r4
0x452478 bl #0x4e9d08
0x45247c ldr r3, [pc, #0x88]
0x45247e add.w r6, r7, #0x14
0x452482 ldm r3, {r0, r1, r2, r3}
0x452484 stm.w r6, {r0, r1, r2, r3}
0x452488 movs r6, #0
0x45248a movs r3, #0
0x45248c str r3, [r7, #0x24]
0x45248e add.w r3, r7, #0x14
0x452492 add.w r1, r7, #0x24
0x452496 ldr r0, [r3, r6]
0x452498 blx #0x192014
0x45249c cbnz r0, #0x4524a8
0x45249e ldr r3, [r7, #0x24]
0x4524a0 cmp r3, #2
0x4524a2 bne #0x4524b0
0x4524a4 subs r3, #1
0x4524a6 b #0x4524aa
```
Calls: `[{'site': '0x4523c2', 'target': '0x44fb78'}, {'site': '0x4523e0', 'target': '0x450c74'}, {'site': '0x4523ec', 'target': '0x450cc0'}, {'site': '0x4523f8', 'target': '0x450d0c'}, {'site': '0x452404', 'target': '0x450464'}, {'site': '0x452410', 'target': '0x45048e'}, {'site': '0x452416', 'target': '0x45048e'}, {'site': '0x45241c', 'target': '0x4504b8'}, {'site': '0x452422', 'target': '0x4504e2'}, {'site': '0x452428', 'target': '0x450510'}, {'site': '0x452436', 'target': '0x4500a6'}, {'site': '0x45243c', 'target': '0x4500bc'}, {'site': '0x452442', 'target': '0x451faa'}, {'site': '0x452448', 'target': '0x452096'}, {'site': '0x45244e', 'target': '0x45223e'}, {'site': '0x452454', 'target': '0x4500a6'}, {'site': '0x45245a', 'target': '0x4500d2'}, {'site': '0x452460', 'target': '0x4500e8'}, {'site': '0x452466', 'target': '0x450dc0'}, {'site': '0x452478', 'target': '0x4e9d08'}, {'site': '0x452498', 'target': '0x192014'}]`
PC-relative literals: `[{'site': '0x4523c6', 'target': '0x452504', 'value': '0xf85a60'}, {'site': '0x45247c', 'target': '0x452508', 'value': '0xf88418'}]`
### Literal reference at 0x44fa72 (literal 0x44faa4)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x44fa76', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x44fa72 ldr r3, [pc, #0x30]
0x44fa74 mov r1, r4
0x44fa76 ldr r0, [r3]
0x44fa78 bl #0x4fac84
0x44fa7c movs r0, #0x5d
0x44fa7e mov r1, r5
0x44fa80 mov r2, r6
0x44fa82 movs r3, #0
0x44fa84 b #0x44fa8e
```
### Literal reference at 0x44fcf4 (literal 0x44fd14)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x44fcfc', 'register': 'r0'}, {'kind': 'write', 'address': '0x1476240', 'site': '0x44fd08', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x44fcf4 ldr r4, [pc, #0x1c]
0x44fcf6 add r7, sp, #0
0x44fcf8 bl #0x44faa8
0x44fcfc ldr r0, [r4]
0x44fcfe cbz r0, #0x44fd0a
0x44fd00 ldr r3, [r0]
0x44fd02 ldr r3, [r3, #4]
0x44fd04 blx r3
0x44fd06 movs r3, #0
0x44fd08 str r3, [r4]
0x44fd0a movs r0, #3
0x44fd0c pop.w {r4, r5, r7, lr}
0x44fd10 b.w #0x44faa8
```
### Literal reference at 0x44fd30 (literal 0x44fd64)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x44fd34', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x44fd30 ldr r3, [pc, #0x30]
0x44fd32 mov r1, r4
0x44fd34 ldr r0, [r3]
0x44fd36 pop.w {r4, r5, r7, lr}
0x44fd3a b.w #0x4fac84
```
### Literal reference at 0x44fd70 (literal 0x44fdb4)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x44fd72', 'register': 'r3'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x44fd7c', 'register': 'r3'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x44fd98', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x44fd70 ldr r4, [pc, #0x40]
0x44fd72 ldr r3, [r4]
0x44fd74 ldr r3, [r3, #8]
0x44fd76 cbz r3, #0x44fd7c
0x44fd78 bl #0x44fd18
0x44fd7c ldr r3, [r4]
0x44fd7e movs r2, #0
0x44fd80 movs r0, #0x10
0x44fd82 str r2, [r3, #8]
0x44fd84 str r0, [r3, #0x10]
0x44fd86 blx #0x190454
0x44fd8a ldr r1, [pc, #0x2c]
0x44fd8c movs r2, #2
0x44fd8e movs r3, #1
0x44fd90 mov r5, r0
0x44fd92 blx #0x18f6f4
0x44fd96 mov r1, r5
0x44fd98 ldr r0, [r4]
0x44fd9a bl #0x4fac84
0x44fd9e movs r0, #0x44
0x44fda0 ldr r1, [pc, #0x14]
0x44fda2 pop.w {r4, r5, r7, lr}
0x44fda6 b.w #0x44fad0
```
### Literal reference at 0x44fdc0 (literal 0x44fe08)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x44fdc2', 'register': 'r3'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x44fdcc', 'register': 'r3'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x44fdea', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x44fdc0 ldr r4, [pc, #0x44]
0x44fdc2 ldr r3, [r4]
0x44fdc4 ldr r3, [r3, #8]
0x44fdc6 cbz r3, #0x44fdcc
0x44fdc8 bl #0x44fd18
0x44fdcc ldr r3, [r4]
0x44fdce movs r2, #0
0x44fdd0 movs r0, #0x10
0x44fdd2 str r2, [r3, #8]
0x44fdd4 adds r2, #0x16
0x44fdd6 str r2, [r3, #0x10]
0x44fdd8 blx #0x190454
0x44fddc ldr r1, [pc, #0x2c]
0x44fdde movs r2, #2
0x44fde0 movs r3, #1
0x44fde2 mov r5, r0
0x44fde4 blx #0x18f6f4
0x44fde8 mov r1, r5
0x44fdea ldr r0, [r4]
0x44fdec bl #0x4fac84
0x44fdf0 movs r0, #0x45
0x44fdf2 ldr r1, [pc, #0x18]
0x44fdf4 pop.w {r4, r5, r7, lr}
0x44fdf8 b.w #0x44fad0
```
### Literal reference at 0x44fe38 (literal 0x44fe4c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x44fe3e', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x44fe38 ldr r3, [pc, #0x10]
0x44fe3a push {r7, lr}
0x44fe3c add r7, sp, #0
0x44fe3e ldr r3, [r3]
0x44fe40 ldr r0, [r3, #8]
0x44fe42 rsbs.w r0, r0, #1
0x44fe46 it lo
0x44fe48 movs r0, #0
0x44fe4a pop {r7, pc}
```
### Literal reference at 0x4510fc (literal 0x45114c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x451108', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x451112', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x4510fc ldr r4, [pc, #0x4c]
0x4510fe add r7, sp, #0
0x451100 add.w r1, r7, #0x10
0x451104 str r0, [r1, #-0xc]!
0x451108 ldr r0, [r4]
0x45110a adds r0, #0x30
0x45110c bl #0x4510ec
0x451110 str r0, [r7, #0xc]
0x451112 ldr r0, [r4]
0x451114 adds r0, #0x30
0x451116 bl #0x4508b8
0x45111a add.w r1, r7, #8
0x45111e str r0, [r7, #8]
0x451120 add.w r0, r7, #0xc
0x451124 bl #0x44ffa0
0x451128 mov r4, r0
0x45112a cbz r0, #0x451138
0x45112c add.w r0, r7, #0xc
0x451130 bl #0x44ffb0
0x451134 ldr r0, [r0, #4]
0x451136 b #0x451142
```
### Literal reference at 0x45115e (literal 0x4511a8)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x451164', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x45115e ldr r5, [pc, #0x48]
0x451160 add r7, sp, #0
0x451162 movs r4, #0
0x451164 ldr r0, [r5]
0x451166 adds r0, #0x60
0x451168 bl #0x44feb4
0x45116c mov r8, r0
0x45116e b #0x45119e
```
### Literal reference at 0x4512e4 (literal 0x451334)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x4512f0', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x4512fa', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x4512e4 ldr r4, [pc, #0x4c]
0x4512e6 add r7, sp, #0
0x4512e8 add.w r1, r7, #0x10
0x4512ec str r0, [r1, #-0xc]!
0x4512f0 ldr r0, [r4]
0x4512f2 adds r0, #0x18
0x4512f4 bl #0x4512d6
0x4512f8 str r0, [r7, #0xc]
0x4512fa ldr r0, [r4]
0x4512fc adds r0, #0x18
0x4512fe bl #0x4505c2
0x451302 add.w r1, r7, #8
0x451306 str r0, [r7, #8]
0x451308 add.w r0, r7, #0xc
0x45130c bl #0x44fe5e
0x451310 mov r4, r0
0x451312 cbz r0, #0x451320
0x451314 add.w r0, r7, #0xc
0x451318 bl #0x44fe6e
0x45131c ldr r0, [r0, #4]
0x45131e b #0x45132a
```
### Literal reference at 0x45144a (literal 0x451504)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x451450', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x45144a ldr r6, [pc, #0xb8]
0x45144c add r7, sp, #8
0x45144e movs r4, #0
0x451450 ldr r0, [r6]
0x451452 adds r0, #0x90
0x451454 bl #0x44fe9a
0x451458 str r4, [r7, #0xc]
0x45145a mov r8, r0
0x45145c add.w r0, r7, #8
0x451460 bl #0x45000c
0x451464 b #0x4514f2
```
### Literal reference at 0x451618 (literal 0x45189c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x45161a', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x451624', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x45162e', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x451618 ldr r5, [pc, #0x280]
0x45161a ldr r0, [r5]
0x45161c adds r0, #0x30
0x45161e bl #0x450896
0x451622 str r0, [r7, #0x1c]
0x451624 ldr r0, [r5]
0x451626 adds r0, #0x18
0x451628 bl #0x4505a0
0x45162c str r0, [r7, #0x18]
0x45162e ldr r0, [r5]
0x451630 adds r0, #0x30
0x451632 bl #0x450194
0x451636 movs r1, #0xa
0x451638 movs r2, #0
0x45163a ldr r3, [pc, #0x264]
0x45163c str r0, [sp]
0x45163e movs r0, #1
0x451640 blx #0x1911b8
0x451644 movs r0, #1
0x451646 movs r1, #0xa
0x451648 movs r2, #0
0x45164a ldr r3, [pc, #0x258]
0x45164c blx #0x1911b8
0x451650 b #0x45166a
```
### Literal reference at 0x451bac (literal 0x451c08)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x451bae', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x451bc4', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x451bac ldr r5, [pc, #0x58]
0x451bae ldr r0, [r5]
0x451bb0 adds r0, #0x48
0x451bb2 bl #0x45034a
0x451bb6 movs r1, #0xa
0x451bb8 movs r2, #0
0x451bba ldr r3, [pc, #0x50]
0x451bbc str r0, [sp]
0x451bbe movs r0, #1
0x451bc0 blx #0x1911b8
0x451bc4 ldr r0, [r5]
0x451bc6 adds r0, #0x48
0x451bc8 bl #0x4509a4
0x451bcc str r0, [r7, #0xc]
0x451bce b #0x451c48
```
### Literal reference at 0x451c64 (literal 0x451df0)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x451c66', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x451c64 ldr r3, [pc, #0x188]
0x451c66 ldr r0, [r3]
0x451c68 adds r0, #0x9c
0x451c6a bl #0x4515d2
0x451c6e movs r1, #0xa
0x451c70 mov r2, r4
0x451c72 ldr r3, [pc, #0x180]
0x451c74 str r0, [sp]
0x451c76 movs r0, #1
0x451c78 blx #0x1911b8
0x451c7c ldr r0, [r5]
0x451c7e adds r0, #0x9c
0x451c80 bl #0x45035e
0x451c84 str r0, [r7, #4]
0x451c86 b #0x451d9e
```
### Literal reference at 0x451ed0 (literal 0x451f3c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x451edc', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x451ee6', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x451f22', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x451ed0 ldr r4, [pc, #0x68]
0x451ed2 add r7, sp, #0
0x451ed4 add.w r1, r7, #0x10
0x451ed8 str r0, [r1, #-0xc]!
0x451edc ldr r0, [r4]
0x451ede adds r0, #0x18
0x451ee0 bl #0x4512d6
0x451ee4 str r0, [r7, #0xc]
0x451ee6 ldr r0, [r4]
0x451ee8 adds r0, #0x18
0x451eea bl #0x4505c2
0x451eee add.w r1, r7, #8
0x451ef2 str r0, [r7, #8]
0x451ef4 add.w r0, r7, #0xc
0x451ef8 bl #0x44fe5e
0x451efc cbz r0, #0x451f2e
0x451efe add.w r0, r7, #0xc
0x451f02 bl #0x44fe6e
0x451f06 ldr r5, [r0, #4]
0x451f08 mov r0, r5
0x451f0a bl #0x4607e8
0x451f0e cbnz r0, #0x451f34
0x451f10 mov r0, r5
0x451f12 bl #0x4607f0
0x451f16 cbnz r0, #0x451f34
0x451f18 cbz r5, #0x451f22
0x451f1a ldr r3, [r5]
0x451f1c mov r0, r5
0x451f1e ldr r3, [r3, #4]
0x451f20 blx r3
0x451f22 ldr r0, [r4]
0x451f24 ldr r1, [r7, #0xc]
0x451f26 adds r0, #0x18
0x451f28 bl #0x451ebe
0x451f2c b #0x451f34
```
### Literal reference at 0x45211c (literal 0x4521cc)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x452122', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x45212c', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x45211c ldr r4, [pc, #0xac]
0x45211e add r7, sp, #0
0x452120 str r0, [r7, #4]
0x452122 ldr r0, [r4]
0x452124 adds r0, #0x30
0x452126 bl #0x450896
0x45212a str r0, [r7, #0x14]
0x45212c ldr r0, [r4]
0x45212e adds r0, #0x30
0x452130 bl #0x4508b8
0x452134 str r0, [r7, #0x10]
0x452136 b #0x45215e
```
### Literal reference at 0x452512 (literal 0x452544)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x45251c', 'register': 'r3'}, {'kind': 'write', 'address': '0x1476240', 'site': '0x45252e', 'register': 'r4'}]`.
- Candidate key constants: `[]`.
```asm
0x452512 ldr r5, [pc, #0x30]
0x452514 add r7, sp, #0
0x452516 movs r0, #0
0x452518 bl #0x44faa8
0x45251c ldr r3, [r5]
0x45251e cbnz r3, #0x452530
0x452520 movs r0, #0xb0
0x452522 blx #0x190454
0x452526 mov r1, r6
0x452528 mov r4, r0
0x45252a bl #0x4523b8
0x45252e str r4, [r5]
0x452530 movs r0, #1
0x452532 pop.w {r4, r5, r6, r7, r8, lr}
0x452536 b.w #0x44faa8
```
### Literal reference at 0x452a24 (literal 0x452a88)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x452a2a', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x452a24 ldr r4, [pc, #0x60]
0x452a26 mov r5, r0
0x452a28 add r7, sp, #0
0x452a2a ldr r0, [r4]
0x452a2c adds r0, #0x78
0x452a2e bl #0x45020c
0x452a32 str r0, [r7, #4]
0x452a34 b #0x452a58
```
### Literal reference at 0x452a42 (literal 0x452a88)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x452a46', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x452a42 ldr r3, [pc, #0x44]
0x452a44 ldr r1, [r7, #4]
0x452a46 ldr r0, [r3]
0x452a48 adds r0, #0x78
0x452a4a bl #0x4529c0
0x452a4e b #0x452a6e
```
### Literal reference at 0x452bf4 (literal 0x452c50)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x452bfa', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x452bf4 ldr r4, [pc, #0x58]
0x452bf6 mov r5, r0
0x452bf8 add r7, sp, #0
0x452bfa ldr r0, [r4]
0x452bfc adds r0, #0x84
0x452bfe bl #0x4502ac
0x452c02 str r0, [r7, #4]
0x452c04 b #0x452c28
```
### Literal reference at 0x452c12 (literal 0x452c50)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x452c16', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x452c12 ldr r3, [pc, #0x3c]
0x452c14 ldr r1, [r7, #4]
0x452c16 ldr r0, [r3]
0x452c18 adds r0, #0x84
0x452c1a bl #0x452b90
0x452c1e b #0x452c3e
```
### Literal reference at 0x452dd6 (literal 0x452e28)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x452dd8', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x452dd6 ldr r3, [pc, #0x50]
0x452dd8 ldr r3, [r3]
0x452dda ldrb.w r2, [r3, #0xac]
0x452dde ldr r3, [r5, #-0x4]
0x452de2 cbz r2, #0x452df6
0x452de4 cmp r3, #4
0x452de6 bne #0x452e0a
0x452de8 add.w r1, r7, #0x10
0x452dec adds r3, #0x9d
0x452dee mov r0, r4
0x452df0 str r3, [r1, #-0xc]!
0x452df4 b #0x452e0e
```
### Literal reference at 0x45311c (literal 0x453160)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x453124', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x45311c ldr r4, [pc, #0x40]
0x45311e add r7, sp, #0
0x453120 mov r5, r1
0x453122 mov r1, r3
0x453124 ldr r0, [r4]
0x453126 adds r0, #0x60
0x453128 bl #0x453106
0x45312c mov r6, r0
0x45312e cbz r0, #0x45313a
0x453130 movs r0, #0xf
0x453132 bl #0x44faa8
0x453136 movs r0, #0
0x453138 pop {r3, r4, r5, r6, r7, pc}
```
### Literal reference at 0x4532a2 (literal 0x453318)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x4532b2', 'register': 'sb'}]`.
- Candidate key constants: `[]`.
```asm
0x4532a2 ldr r5, [pc, #0x74]
0x4532a4 movs r4, #0
0x4532a6 add r7, sp, #0
0x4532a8 cmp r0, #1
0x4532aa ite eq
0x4532ac mov.w r6, #-1
0x4532b0 mov r6, r4
0x4532b2 ldr.w sb, [r5]
0x4532b6 str r4, [r7, #4]
0x4532b8 add.w r0, sb, #0x60
0x4532bc bl #0x44feb4
0x4532c0 mov r8, r0
0x4532c2 add.w r0, sb, #0x6c
0x4532c6 bl #0x4500a6
0x4532ca b #0x45330a
```
### Literal reference at 0x4532ea (literal 0x453318)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x4532ee', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x4532ea ldr r3, [pc, #0x2c]
0x4532ec adds r1, r7, #4
0x4532ee ldr r0, [r3]
0x4532f0 adds r0, #0x6c
0x4532f2 bl #0x45326c
0x4532f6 b #0x453308
```
### Literal reference at 0x45370a (literal 0x4537ac)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x45370e', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x453718', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x453744', 'register': 'r4'}]`.
- Candidate key constants: `[]`.
```asm
0x45370a ldr r5, [pc, #0xa0]
0x45370c adds r1, r7, #4
0x45370e ldr r0, [r5]
0x453710 adds r0, #0x18
0x453712 bl #0x4512d6
0x453716 str r0, [r7, #0x28]
0x453718 ldr r0, [r5]
0x45371a adds r0, #0x18
0x45371c bl #0x4505c2
0x453720 add.w r1, r7, #0x24
0x453724 str r0, [r7, #0x24]
0x453726 add.w r0, r7, #0x28
0x45372a bl #0x44ff16
0x45372e cbz r0, #0x45378c
0x453730 movs r0, #0x30
0x453732 blx #0x190454
0x453736 ldr r1, [r7, #4]
0x453738 mov r2, r6
0x45373a mov r4, r0
0x45373c bl #0x460388
0x453740 str r4, [r7, #0x34]
0x453742 cbz r4, #0x453772
0x453744 ldr r4, [r5]
0x453746 add.w r2, r7, #0x34
0x45374a adds r1, r7, #4
0x45374c add.w r0, r7, #0x1c
0x453750 bl #0x44ff28
0x453754 adds r4, #0x18
0x453756 add.w r1, r7, #0x1c
0x45375a add.w r0, r7, #0x14
0x45375e bl #0x44ff36
0x453762 add.w r0, r7, #0xc
0x453766 mov r1, r4
0x453768 add.w r2, r7, #0x14
0x45376c bl #0x4536b8
0x453770 b #0x453798
```
### Literal reference at 0x453998 (literal 0x453a70)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x45399c', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x4539a6', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x4539dc', 'register': 'r4'}]`.
- Candidate key constants: `[{'site': '0x4539c0', 'value': '0x8'}]`.
```asm
0x453998 ldr r5, [pc, #0xd4]
0x45399a adds r1, r7, #4
0x45399c ldr r0, [r5]
0x45399e adds r0, #0x48
0x4539a0 bl #0x451438
0x4539a4 str r0, [r7, #0x30]
0x4539a6 ldr r0, [r5]
0x4539a8 adds r0, #0x48
0x4539aa bl #0x4509c6
0x4539ae add.w r1, r7, #0x2c
0x4539b2 str r0, [r7, #0x2c]
0x4539b4 add.w r0, r7, #0x30
0x4539b8 bl #0x44ff44
0x4539bc cmp r0, #0
0x4539be beq #0x453a4e
0x4539c0 movs r0, #8
0x4539c2 blx #0x190454
0x4539c6 movs r1, #1
0x4539c8 mov r4, r0
0x4539ca blx #0x196ab0
0x4539ce str r4, [r7, #0x34]
0x4539d0 cbz r4, #0x453a0a
0x4539d2 ldr r2, [r7, #4]
0x4539d4 mov r0, r4
0x4539d6 ldr r1, [pc, #0x9c]
0x4539d8 blx #0x1902b0
0x4539dc ldr r4, [r5]
0x4539de add.w r2, r7, #0x34
0x4539e2 adds r1, r7, #4
0x4539e4 add.w r0, r7, #0x24
0x4539e8 adds r4, #0x48
0x4539ea bl #0x44ff5a
0x4539ee add.w r1, r7, #0x24
0x4539f2 add.w r0, r7, #0x1c
0x4539f6 bl #0x44ff68
0x4539fa add.w r0, r7, #0x14
0x4539fe mov r1, r4
0x453a00 add.w r2, r7, #0x1c
0x453a04 bl #0x453978
0x453a08 b #0x453a5a
```
### Literal reference at 0x453a82 (literal 0x453bbc)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x453a92', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x453a82 ldr r4, [pc, #0x138]
0x453a84 mov sl, r0
0x453a86 add r7, sp, #8
0x453a88 movs r0, #0x14
0x453a8a mov.w r8, #0
0x453a8e bl #0x44faa8
0x453a92 ldr r0, [r4]
0x453a94 adds r0, #0x60
0x453a96 bl #0x44feb4
0x453a9a str r0, [r7, #4]
0x453a9c b #0x453b98
```
### Literal reference at 0x453d9e (literal 0x453f20)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x453da2', 'register': 'r5'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x453de2', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x453d9e ldr r4, [pc, #0x180]
0x453da0 add r7, sp, #0
0x453da2 ldr r5, [r4]
0x453da4 add.w r0, r5, #0x30
0x453da8 bl #0x450194
0x453dac mov r6, r0
0x453dae add.w r0, r5, #0x18
0x453db2 bl #0x450108
0x453db6 mov r1, r6
0x453db8 movs r3, #0
0x453dba movs r6, #0
0x453dbc mov r2, r0
0x453dbe movs r0, #0x1b
0x453dc0 bl #0x44fa0a
0x453dc4 add.w r0, r7, #0x34
0x453dc8 bl #0x44ff80
0x453dcc adds r0, r7, #4
0x453dce bl #0x45154a
0x453dd2 add.w r0, r7, #0x30
0x453dd6 bl #0x44ff8a
0x453dda add.w r0, r7, #0x2c
0x453dde bl #0x44ff8a
0x453de2 ldr r0, [r4]
0x453de4 adds r0, #0x6c
0x453de6 bl #0x44fe8c
0x453dea mov r8, r0
0x453dec adds r0, r7, #4
0x453dee bl #0x4528e0
0x453df2 b #0x453e76
```
### Literal reference at 0x45429c (literal 0x4542b0)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x4542a4', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x45429c ldr r3, [pc, #0x10]
0x45429e mov r1, r0
0x4542a0 push {r7, lr}
0x4542a2 add r7, sp, #0
0x4542a4 ldr r0, [r3]
0x4542a6 adds r0, #0x60
0x4542a8 pop.w {r7, lr}
0x4542ac b.w #0x4541da
```
### Literal reference at 0x45440e (literal 0x45447c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x454412', 'register': 'r1'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x45441e', 'register': 'r8'}]`.
- Candidate key constants: `[]`.
```asm
0x45440e ldr r4, [pc, #0x6c]
0x454410 mov r6, r4
0x454412 ldr r1, [r4]
0x454414 add.w r0, r1, #0x78
0x454418 adds r1, #0x6c
0x45441a bl #0x454346
0x45441e ldr.w r8, [r4]
0x454422 add.w r0, r8, #0x6c
0x454426 bl #0x44fe8c
0x45442a mov r5, r0
0x45442c cbz r0, #0x454444
0x45442e ldr.w r3, [r8, #8]
0x454432 cmp r3, #1
0x454434 bne #0x45443a
0x454436 adds r3, #0xe
0x454438 b #0x454440
```
### Literal reference at 0x4544e2 (literal 0x454550)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x4544e6', 'register': 'r1'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x4544f2', 'register': 'r8'}]`.
- Candidate key constants: `[]`.
```asm
0x4544e2 ldr r4, [pc, #0x6c]
0x4544e4 mov r6, r4
0x4544e6 ldr r1, [r4]
0x4544e8 add.w r0, r1, #0x78
0x4544ec adds r1, #0x6c
0x4544ee bl #0x454346
0x4544f2 ldr.w r8, [r4]
0x4544f6 add.w r0, r8, #0x6c
0x4544fa bl #0x44fe8c
0x4544fe mov r5, r0
0x454500 cbz r0, #0x454518
0x454502 ldr.w r3, [r8, #8]
0x454506 cmp r3, #1
0x454508 bne #0x45450e
0x45450a adds r3, #0xc
0x45450c b #0x454514
```
### Literal reference at 0x4545ba (literal 0x454624)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x4545c0', 'register': 'r5'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x4545dc', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x4545e6', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x4545ba ldr r4, [pc, #0x68]
0x4545bc cmp r0, #0
0x4545be beq #0x454614
0x4545c0 ldr r5, [r4]
0x4545c2 add.w r6, r5, #0x6c
0x4545c6 mov r0, r6
0x4545c8 bl #0x44fe8c
0x4545cc cbz r0, #0x45460c
0x4545ce movs r3, #0x12
0x4545d0 mov r1, r6
0x4545d2 str r3, [r5, #0x10]
0x4545d4 add.w r0, r5, #0x78
0x4545d8 bl #0x454346
0x4545dc ldr r0, [r4]
0x4545de movs r5, #0
0x4545e0 adds r0, #0x90
0x4545e2 bl #0x4500e8
0x4545e6 ldr r0, [r4]
0x4545e8 adds r0, #0x6c
0x4545ea bl #0x44fe8c
0x4545ee mov r6, r0
0x4545f0 b #0x454604
```
### Literal reference at 0x454688 (literal 0x4546f8)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x45468e', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x454688 ldr.w r8, [pc, #0x6c]
0x45468c movs r6, #0
0x45468e ldr.w r0, [r8]
0x454692 adds r0, #0x90
0x454694 bl #0x4500e8
0x454698 mov r0, r5
0x45469a bl #0x44fe9a
0x45469e mov sl, r0
0x4546a0 b #0x4546b6
```
### Literal reference at 0x454702 (literal 0x454804)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x454704', 'register': 'r3'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x45470e', 'register': 'r3'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x45471a', 'register': 'r3'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x45472a', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x454732', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x454702 ldr r4, [pc, #0x100]
0x454704 ldr r3, [r4]
0x454706 ldr r3, [r3, #8]
0x454708 cbz r3, #0x45470e
0x45470a bl #0x44fd18
0x45470e ldr r3, [r4]
0x454710 movs r6, #0
0x454712 movs r0, #0x10
0x454714 str r6, [r3, #8]
0x454716 blx #0x190454
0x45471a ldr r3, [r4]
0x45471c movs r2, #2
0x45471e ldr r1, [r3, #0x14]
0x454720 mov r3, r6
0x454722 mov r5, r0
0x454724 blx #0x18f6f4
0x454728 cbz r5, #0x454738
0x45472a ldr r0, [r4]
0x45472c mov r1, r5
0x45472e bl #0x4fac84
0x454732 ldr r3, [r4]
0x454734 movs r0, #0x22
0x454736 b #0x454748
```
### Literal reference at 0x454750 (literal 0x454804)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x45475c', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x454766', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x454750 ldr r5, [pc, #0xb0]
0x454752 adds r0, #0x9c
0x454754 bl #0x4515d2
0x454758 cmp r0, #0
0x45475a beq #0x4547ec
0x45475c ldr r0, [r5]
0x45475e adds r0, #0x9c
0x454760 bl #0x450378
0x454764 ldr r4, [r0]
0x454766 ldr r0, [r5]
0x454768 adds r0, #0x9c
0x45476a bl #0x450d92
0x45476e mov r0, r4
0x454770 bl #0x48d634
0x454774 cmp r0, #1
0x454776 bne #0x4547aa
0x454778 mov r0, r4
0x45477a bl #0x48d63c
0x45477e mov r1, r0
0x454780 movs r0, #0x24
0x454782 bl #0x44fad0
0x454786 mov r0, r4
0x454788 bl #0x48d63c
0x45478c mov r6, r0
0x45478e mov r0, r4
0x454790 bl #0x48d644
0x454794 mov r5, r0
0x454796 mov r0, r4
0x454798 bl #0x48d654
0x45479c mov r1, r5
0x45479e movs r2, #0
0x4547a0 mov r3, r0
0x4547a2 mov r0, r6
0x4547a4 bl #0x454864
0x4547a8 b #0x4547da
```
### Literal reference at 0x454812 (literal 0x454860)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x454814', 'register': 'r4'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x454830', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x454812 ldr r5, [pc, #0x4c]
0x454814 ldr r4, [r5]
0x454816 add.w r6, r4, #0x6c
0x45481a mov r0, r6
0x45481c bl #0x44fe8c
0x454820 cbz r0, #0x454858
0x454822 movs r3, #0xb
0x454824 mov r1, r6
0x454826 str r3, [r4, #0x10]
0x454828 add.w r0, r4, #0x78
0x45482c bl #0x454346
0x454830 ldr r0, [r5]
0x454832 movs r4, #0
0x454834 adds r0, #0x6c
0x454836 bl #0x44fe8c
0x45483a mov r6, r0
0x45483c b #0x454850
```
### Literal reference at 0x454892 (literal 0x4548f0)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x454896', 'register': 'r2'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x4548a0', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x454892 ldr r3, [pc, #0x5c]
0x454894 mov r5, r3
0x454896 ldr r2, [r3]
0x454898 ldr r2, [r2, #8]
0x45489a cbnz r2, #0x4548a0
0x45489c bl #0x44fd18
0x4548a0 ldr r3, [r5]
0x4548a2 movs r5, #1
0x4548a4 ldr r6, [pc, #0x48]
0x4548a6 str r5, [r3, #8]
0x4548a8 str r5, [r3, #0xc]
0x4548aa str r4, [r3, #0x14]
0x4548ac cmp.w r8, #0
0x4548b0 bne #0x4548ba
0x4548b2 pop.w {r4, r5, r6, r7, r8, lr}
0x4548b6 b.w #0x45480c
```
### Literal reference at 0x4548a4 (literal 0x4548f0)
- Direct cell accesses in bounded linear flow: `[]`.
- Candidate key constants: `[]`.
```asm
0x4548a4 ldr r6, [pc, #0x48]
0x4548a6 str r5, [r3, #8]
0x4548a8 str r5, [r3, #0xc]
0x4548aa str r4, [r3, #0x14]
0x4548ac cmp.w r8, #0
0x4548b0 bne #0x4548ba
0x4548b2 pop.w {r4, r5, r6, r7, r8, lr}
0x4548b6 b.w #0x45480c
```
### Literal reference at 0x454918 (literal 0x4549e4)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x45491c', 'register': 'r2'}]`.
- Candidate key constants: `[]`.
```asm
0x454918 ldr r3, [pc, #0xc8]
0x45491a mov r8, r3
0x45491c ldr r2, [r3]
0x45491e ldr r4, [r2, #8]
0x454920 ldr r6, [r2, #0x10]
0x454922 cmp r4, #2
0x454924 bne #0x454934
0x454926 mov r0, r7
0x454928 mov r1, r5
0x45492a bl #0x453118
0x45492e cmp r0, #0
0x454930 bne #0x4549d2
0x454932 b #0x454960
```
### Literal reference at 0x454a76 (literal 0x454b58)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x454a7a', 'register': 'r2'}]`.
- Candidate key constants: `[]`.
```asm
0x454a76 ldr r3, [pc, #0xe0]
0x454a78 mov r8, r3
0x454a7a ldr r2, [r3]
0x454a7c ldr r4, [r2, #8]
0x454a7e ldr r6, [r2, #0x10]
0x454a80 cmp r4, #1
0x454a82 bne #0x454a94
0x454a84 add.w r0, r7, #0x10
0x454a88 mov r1, r5
0x454a8a bl #0x453118
0x454a8e cmp r0, #0
0x454a90 bne #0x454b44
0x454a92 b #0x454ac0
```
### Literal reference at 0x454cf0 (literal 0x454d64)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x454cf6', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x454d00', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x454d0a', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x454cf0 ldr r4, [pc, #0x70]
0x454cf2 movs r3, #0x17
0x454cf4 add r7, sp, #0
0x454cf6 ldr r0, [r4]
0x454cf8 str r3, [r0, #0x10]
0x454cfa adds r0, #0x84
0x454cfc bl #0x4500bc
0x454d00 ldr r0, [r4]
0x454d02 adds r0, #0x18
0x454d04 bl #0x4505a0
0x454d08 str r0, [r7, #0xc]
0x454d0a ldr r0, [r4]
0x454d0c adds r0, #0x18
0x454d0e bl #0x4505c2
0x454d12 str r0, [r7, #8]
0x454d14 b #0x454d4a
```
### Literal reference at 0x454dc0 (literal 0x454e28)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x454dc6', 'register': 'r3'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x454dd0', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x454de4', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x454dc0 ldr r5, [pc, #0x64]
0x454dc2 mov r4, r0
0x454dc4 add r7, sp, #0
0x454dc6 ldr r3, [r5]
0x454dc8 ldr r3, [r3, #8]
0x454dca cbnz r3, #0x454dd0
0x454dcc bl #0x44fd18
0x454dd0 ldr r0, [r5]
0x454dd2 movs r3, #4
0x454dd4 str r3, [r0, #8]
0x454dd6 str r3, [r0, #0xc]
0x454dd8 cbnz r4, #0x454e14
0x454dda adds r0, #0x18
0x454ddc bl #0x4505a0
0x454de0 ldr r3, [pc, #0x44]
0x454de2 str r0, [r7, #4]
0x454de4 ldr r0, [r3]
0x454de6 adds r0, #0x18
0x454de8 bl #0x4505c2
0x454dec str r0, [r7]
0x454dee b #0x454e00
```
### Literal reference at 0x454de0 (literal 0x454e28)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x454de4', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x454de0 ldr r3, [pc, #0x44]
0x454de2 str r0, [r7, #4]
0x454de4 ldr r0, [r3]
0x454de6 adds r0, #0x18
0x454de8 bl #0x4505c2
0x454dec str r0, [r7]
0x454dee b #0x454e00
```
### Literal reference at 0x454e30 (literal 0x454ee0)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x454e3e', 'register': 'r2'}]`.
- Candidate key constants: `[]`.
```asm
0x454e30 ldr r4, [pc, #0xac]
0x454e32 mov r6, r0
0x454e34 add r7, sp, #8
0x454e36 movs r0, #0x3d
0x454e38 mov r5, r4
0x454e3a bl #0x44faa8
0x454e3e ldr r2, [r4]
0x454e40 ldr r3, [r2, #8]
0x454e42 cmp r3, #4
0x454e44 bne #0x454e56
0x454e46 movs r0, #0x3e
0x454e48 add.w r7, r7, #4
0x454e4c mov sp, r7
0x454e4e pop.w {r4, r5, r6, r7, lr}
0x454e52 b.w #0x44faa8
```
### Literal reference at 0x454ef0 (literal 0x454f64)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x454ef6', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x454f00', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x454f0a', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x454ef0 ldr r4, [pc, #0x70]
0x454ef2 movs r3, #0x15
0x454ef4 add r7, sp, #0
0x454ef6 ldr r0, [r4]
0x454ef8 str r3, [r0, #0x10]
0x454efa adds r0, #0x84
0x454efc bl #0x4500bc
0x454f00 ldr r0, [r4]
0x454f02 adds r0, #0x18
0x454f04 bl #0x4505a0
0x454f08 str r0, [r7, #0xc]
0x454f0a ldr r0, [r4]
0x454f0c adds r0, #0x18
0x454f0e bl #0x4505c2
0x454f12 str r0, [r7, #8]
0x454f14 b #0x454f4a
```
### Literal reference at 0x455240 (literal 0x4552a8)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x455246', 'register': 'r3'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x455250', 'register': 'r0'}, {'kind': 'read', 'address': '0x1476240', 'site': '0x455264', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x455240 ldr r5, [pc, #0x64]
0x455242 mov r4, r0
0x455244 add r7, sp, #0
0x455246 ldr r3, [r5]
0x455248 ldr r3, [r3, #8]
0x45524a cbnz r3, #0x455250
0x45524c bl #0x44fd18
0x455250 ldr r0, [r5]
0x455252 movs r3, #3
0x455254 str r3, [r0, #8]
0x455256 str r3, [r0, #0xc]
0x455258 cbnz r4, #0x455294
0x45525a adds r0, #0x18
0x45525c bl #0x4505a0
0x455260 ldr r3, [pc, #0x44]
0x455262 str r0, [r7, #4]
0x455264 ldr r0, [r3]
0x455266 adds r0, #0x18
0x455268 bl #0x4505c2
0x45526c str r0, [r7]
0x45526e b #0x455280
```
### Literal reference at 0x455260 (literal 0x4552a8)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x455264', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x455260 ldr r3, [pc, #0x44]
0x455262 str r0, [r7, #4]
0x455264 ldr r0, [r3]
0x455266 adds r0, #0x18
0x455268 bl #0x4505c2
0x45526c str r0, [r7]
0x45526e b #0x455280
```
### Literal reference at 0x4552b0 (literal 0x455350)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0x1476240', 'site': '0x4552bc', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x4552b0 ldr r5, [pc, #0x9c]
0x4552b2 mov r6, r0
0x4552b4 add r7, sp, #8
0x4552b6 movs r0, #0x38
0x4552b8 bl #0x44faa8
0x4552bc ldr r3, [r5]
0x4552be ldr r4, [r3, #8]
0x4552c0 cmp r4, #3
0x4552c2 bne #0x4552d4
0x4552c4 movs r0, #0x39
0x4552c6 add.w r7, r7, #4
0x4552ca mov sp, r7
0x4552cc pop.w {r4, r5, r6, r7, lr}
0x4552d0 b.w #0x44faa8
```
### Limits
- Stripped function boundaries are not established by linear decoding.
- PC-relative literal references do not prove a registry type or active path.
- Branch predicates, IT execution, indirect calls and runtime relocations are not simulated.
- A .bss cell has no static runtime value in the file image.
## A7S
- Input: 16184848 bytes; SHA-256 `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`; verified.
- Candidate cell: `0xf78bc8`; static file value: `None`.
- Section mapping: `[{'name': '.bss', 'type': 'SHT_NOBITS', 'address': '0xf77080', 'size': 238952}]`; PT_LOAD mapping: `[{'vaddr': '0xe9f310', 'filesz': 884080, 'memsz': 1123032, 'file_backed': False, 'memory_mapped': True}]`.
- PC-relative literal references: 49.
- References with direct cell writes in bounded linear flow: 2.
- Direct call candidates: `{'0x329ef8': ['0x305456'], '0x32be18': ['0x32bf8a']}`.
### startup_candidate
```asm
0x3053f0 push {r4, r5, r7, lr}
0x3053f2 mov r4, r0
0x3053f4 add r7, sp, #0
0x3053f6 bl #0x3295b8
0x3053fa bl #0x3135a4
0x3053fe bl #0x3157f4
0x305402 bl #0x2ff0c4
0x305406 bl #0x328fc8
0x30540a ldr r0, [r4, #4]
0x30540c bl #0x32bf6c
0x305410 bl #0x32ee28
0x305414 bl #0x2f8230
0x305418 bl #0x32f688
0x30541c bl #0x311430
0x305420 movs r2, #0x64
0x305422 mov r3, r2
0x305424 ldr r0, [r4, #4]
0x305426 movs r1, #0x78
0x305428 bl #0x2f3c94
0x30542c movs r1, #0x32
0x30542e movs r0, #0x3c
0x305430 mov r2, r1
0x305432 bl #0x319bc8
0x305436 bl #0x2f98f4
0x30543a bl #0x31f64c
0x30543e pop.w {r4, r5, r7, lr}
0x305442 b.w #0x30560c
```
Calls: `[{'site': '0x3053f6', 'target': '0x3295b8'}, {'site': '0x3053fa', 'target': '0x3135a4'}, {'site': '0x3053fe', 'target': '0x3157f4'}, {'site': '0x305402', 'target': '0x2ff0c4'}, {'site': '0x305406', 'target': '0x328fc8'}, {'site': '0x30540c', 'target': '0x32bf6c'}, {'site': '0x305410', 'target': '0x32ee28'}, {'site': '0x305414', 'target': '0x2f8230'}, {'site': '0x305418', 'target': '0x32f688'}, {'site': '0x30541c', 'target': '0x311430'}, {'site': '0x305428', 'target': '0x2f3c94'}, {'site': '0x305432', 'target': '0x319bc8'}, {'site': '0x305436', 'target': '0x2f98f4'}, {'site': '0x30543a', 'target': '0x31f64c'}]`
PC-relative literals: `[]`
### cell_writer_candidate
```asm
0x329ef8 push {r4, r5, r7, lr}
0x329efa movs r0, #2
0x329efc ldr r4, [pc, #0x1c]
0x329efe add r7, sp, #0
0x329f00 bl #0x329ce8
0x329f04 ldr r0, [r4]
0x329f06 cbz r0, #0x329f12
0x329f08 ldr r3, [r0]
0x329f0a ldr r3, [r3, #4]
0x329f0c blx r3
0x329f0e movs r3, #0
0x329f10 str r3, [r4]
0x329f12 movs r0, #3
0x329f14 pop.w {r4, r5, r7, lr}
0x329f18 b.w #0x329ce8
```
Calls: `[{'site': '0x329f00', 'target': '0x329ce8'}, {'site': '0x329f0c', 'indirect': 'r3'}]`
PC-relative literals: `[{'site': '0x329efc', 'target': '0x329f1c', 'value': '0xf78bc8'}]`
### constructor_candidate
```asm
0x32be18 push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x32be1c sub sp, #0x2c
0x32be1e add r7, sp, #0
0x32be20 mov r4, r0
0x32be22 bl #0x2f1818
0x32be26 ldr r3, [pc, #0x13c]
0x32be28 mov r5, r4
0x32be2a add.w fp, r4, #0x78
0x32be2e add.w sl, r4, #0x84
0x32be32 add.w sb, r4, #0x90
0x32be36 add.w r8, r4, #0x9c
0x32be3a str r3, [r5], #0x18
0x32be3e mov r0, r5
0x32be40 bl #0x32a8e6
0x32be44 add.w r3, r4, #0x30
0x32be48 mov r0, r3
0x32be4a str r3, [r7, #0xc]
0x32be4c bl #0x32a932
0x32be50 add.w r3, r4, #0x48
0x32be54 mov r0, r3
0x32be56 str r3, [r7, #8]
0x32be58 bl #0x32a97e
0x32be5c add.w r3, r4, #0x60
0x32be60 mov r0, r3
0x32be62 str r3, [r7, #4]
0x32be64 bl #0x31b986
0x32be68 add.w r3, r4, #0x6c
0x32be6c mov r0, r3
0x32be6e str r3, [r7]
0x32be70 bl #0x2eb184
0x32be74 mov r0, fp
0x32be76 bl #0x2eb184
0x32be7a mov r0, sl
0x32be7c bl #0x32a460
0x32be80 mov r0, sb
0x32be82 bl #0x31b9b0
0x32be86 mov r0, r8
0x32be88 bl #0x32a48e
0x32be8c movs r6, #0
0x32be8e movs r3, #0xa
0x32be90 mov r0, fp
0x32be92 str r3, [r4, #0x10]
0x32be94 str r6, [r4, #8]
0x32be96 bl #0x2eb0ae
0x32be9a mov r0, sl
0x32be9c bl #0x32a216
0x32bea0 mov r0, r5
0x32bea2 bl #0x32ba0a
0x32bea6 ldr r0, [r7, #0xc]
0x32bea8 bl #0x32baf6
0x32beac ldr r0, [r7, #8]
0x32beae bl #0x32bc9e
0x32beb2 ldr r0, [r7]
0x32beb4 bl #0x2eb0ae
0x32beb8 ldr r0, [r7, #4]
0x32beba bl #0x31b91c
0x32bebe mov r0, sb
0x32bec0 bl #0x31b932
0x32bec4 mov r0, r8
0x32bec6 bl #0x32aa32
0x32beca str.w r6, [r4, #0xa4]
0x32bece str.w r6, [r4, #0xa8]
0x32bed2 movs r1, #0x80
0x32bed4 ldr r0, [r4, #4]
0x32bed6 mov r2, r4
0x32bed8 blx #0xe20c8
0x32bedc ldr r3, [pc, #0x88]
0x32bede add.w r6, r7, #0x14
0x32bee2 ldm r3, {r0, r1, r2, r3}
0x32bee4 stm.w r6, {r0, r1, r2, r3}
0x32bee8 movs r6, #0
0x32beea movs r3, #0
0x32beec str r3, [r7, #0x24]
0x32beee add.w r3, r7, #0x14
0x32bef2 add.w r1, r7, #0x24
0x32bef6 ldr r0, [r3, r6]
0x32bef8 blx #0xe09c8
0x32befc cbnz r0, #0x32bf08
0x32befe ldr r3, [r7, #0x24]
0x32bf00 cmp r3, #2
0x32bf02 bne #0x32bf10
0x32bf04 subs r3, #1
0x32bf06 b #0x32bf0a
```
Calls: `[{'site': '0x32be22', 'target': '0x2f1818'}, {'site': '0x32be40', 'target': '0x32a8e6'}, {'site': '0x32be4c', 'target': '0x32a932'}, {'site': '0x32be58', 'target': '0x32a97e'}, {'site': '0x32be64', 'target': '0x31b986'}, {'site': '0x32be70', 'target': '0x2eb184'}, {'site': '0x32be76', 'target': '0x2eb184'}, {'site': '0x32be7c', 'target': '0x32a460'}, {'site': '0x32be82', 'target': '0x31b9b0'}, {'site': '0x32be88', 'target': '0x32a48e'}, {'site': '0x32be96', 'target': '0x2eb0ae'}, {'site': '0x32be9c', 'target': '0x32a216'}, {'site': '0x32bea2', 'target': '0x32ba0a'}, {'site': '0x32bea8', 'target': '0x32baf6'}, {'site': '0x32beae', 'target': '0x32bc9e'}, {'site': '0x32beb4', 'target': '0x2eb0ae'}, {'site': '0x32beba', 'target': '0x31b91c'}, {'site': '0x32bec0', 'target': '0x31b932'}, {'site': '0x32bec6', 'target': '0x32aa32'}, {'site': '0x32bed8', 'target': '0xe20c8'}, {'site': '0x32bef8', 'target': '0xe09c8'}]`
PC-relative literals: `[{'site': '0x32be26', 'target': '0x32bf64', 'value': '0xba4b40'}, {'site': '0x32bedc', 'target': '0x32bf68', 'value': '0xba7518'}]`
### Literal reference at 0x329cb2 (literal 0x329ce4)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x329cb6', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x329cb2 ldr r3, [pc, #0x30]
0x329cb4 mov r1, r4
0x329cb6 ldr r0, [r3]
0x329cb8 bl #0x3896a4
0x329cbc movs r0, #0x5d
0x329cbe mov r1, r5
0x329cc0 mov r2, r6
0x329cc2 movs r3, #0
0x329cc4 b #0x329cce
```
### Literal reference at 0x329efc (literal 0x329f1c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x329f04', 'register': 'r0'}, {'kind': 'write', 'address': '0xf78bc8', 'site': '0x329f10', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x329efc ldr r4, [pc, #0x1c]
0x329efe add r7, sp, #0
0x329f00 bl #0x329ce8
0x329f04 ldr r0, [r4]
0x329f06 cbz r0, #0x329f12
0x329f08 ldr r3, [r0]
0x329f0a ldr r3, [r3, #4]
0x329f0c blx r3
0x329f0e movs r3, #0
0x329f10 str r3, [r4]
0x329f12 movs r0, #3
0x329f14 pop.w {r4, r5, r7, lr}
0x329f18 b.w #0x329ce8
```
### Literal reference at 0x329f38 (literal 0x329f6c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x329f3c', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x329f38 ldr r3, [pc, #0x30]
0x329f3a mov r1, r4
0x329f3c ldr r0, [r3]
0x329f3e pop.w {r4, r5, r7, lr}
0x329f42 b.w #0x3896a4
```
### Literal reference at 0x329f78 (literal 0x329fbc)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x329f7a', 'register': 'r3'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x329f84', 'register': 'r3'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x329fa0', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x329f78 ldr r4, [pc, #0x40]
0x329f7a ldr r3, [r4]
0x329f7c ldr r3, [r3, #8]
0x329f7e cbz r3, #0x329f84
0x329f80 bl #0x329f20
0x329f84 ldr r3, [r4]
0x329f86 movs r2, #0
0x329f88 movs r0, #0x10
0x329f8a str r2, [r3, #8]
0x329f8c str r0, [r3, #0x10]
0x329f8e blx #0xdf4b8
0x329f92 ldr r1, [pc, #0x2c]
0x329f94 movs r2, #2
0x329f96 movs r3, #1
0x329f98 mov r5, r0
0x329f9a blx #0xdea24
0x329f9e mov r1, r5
0x329fa0 ldr r0, [r4]
0x329fa2 bl #0x3896a4
0x329fa6 movs r0, #0x44
0x329fa8 ldr r1, [pc, #0x14]
0x329faa pop.w {r4, r5, r7, lr}
0x329fae b.w #0x329d10
```
### Literal reference at 0x329fc8 (literal 0x32a010)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x329fca', 'register': 'r3'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x329fd4', 'register': 'r3'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x329ff2', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x329fc8 ldr r4, [pc, #0x44]
0x329fca ldr r3, [r4]
0x329fcc ldr r3, [r3, #8]
0x329fce cbz r3, #0x329fd4
0x329fd0 bl #0x329f20
0x329fd4 ldr r3, [r4]
0x329fd6 movs r2, #0
0x329fd8 movs r0, #0x10
0x329fda str r2, [r3, #8]
0x329fdc adds r2, #0x16
0x329fde str r2, [r3, #0x10]
0x329fe0 blx #0xdf4b8
0x329fe4 ldr r1, [pc, #0x2c]
0x329fe6 movs r2, #2
0x329fe8 movs r3, #1
0x329fea mov r5, r0
0x329fec blx #0xdea24
0x329ff0 mov r1, r5
0x329ff2 ldr r0, [r4]
0x329ff4 bl #0x3896a4
0x329ff8 movs r0, #0x45
0x329ffa ldr r1, [pc, #0x18]
0x329ffc pop.w {r4, r5, r7, lr}
0x32a000 b.w #0x329d10
```
### Literal reference at 0x32a040 (literal 0x32a054)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32a046', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x32a040 ldr r3, [pc, #0x10]
0x32a042 push {r7, lr}
0x32a044 add r7, sp, #0
0x32a046 ldr r3, [r3]
0x32a048 ldr r0, [r3, #8]
0x32a04a rsbs.w r0, r0, #1
0x32a04e it lo
0x32a050 movs r0, #0
0x32a052 pop {r7, pc}
```
### Literal reference at 0x32ac18 (literal 0x32ac68)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32ac24', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32ac2e', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32ac18 ldr r4, [pc, #0x4c]
0x32ac1a add r7, sp, #0
0x32ac1c add.w r1, r7, #0x10
0x32ac20 str r0, [r1, #-0xc]!
0x32ac24 ldr r0, [r4]
0x32ac26 adds r0, #0x30
0x32ac28 bl #0x32ac0a
0x32ac2c str r0, [r7, #0xc]
0x32ac2e ldr r0, [r4]
0x32ac30 adds r0, #0x30
0x32ac32 bl #0x32a69c
0x32ac36 add.w r1, r7, #8
0x32ac3a str r0, [r7, #8]
0x32ac3c add.w r0, r7, #0xc
0x32ac40 bl #0x32a158
0x32ac44 mov r4, r0
0x32ac46 cbz r0, #0x32ac54
0x32ac48 add.w r0, r7, #0xc
0x32ac4c bl #0x32a168
0x32ac50 ldr r0, [r0, #4]
0x32ac52 b #0x32ac5e
```
### Literal reference at 0x32ac7a (literal 0x32acc4)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32ac80', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32ac7a ldr r5, [pc, #0x48]
0x32ac7c add r7, sp, #0
0x32ac7e movs r4, #0
0x32ac80 ldr r0, [r5]
0x32ac82 adds r0, #0x60
0x32ac84 bl #0x2f9460
0x32ac88 mov r8, r0
0x32ac8a b #0x32acba
```
### Literal reference at 0x32adc8 (literal 0x32ae18)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32add4', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32adde', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32adc8 ldr r4, [pc, #0x4c]
0x32adca add r7, sp, #0
0x32adcc add.w r1, r7, #0x10
0x32add0 str r0, [r1, #-0xc]!
0x32add4 ldr r0, [r4]
0x32add6 adds r0, #0x18
0x32add8 bl #0x32adb8
0x32addc str r0, [r7, #0xc]
0x32adde ldr r0, [r4]
0x32ade0 adds r0, #0x18
0x32ade2 bl #0x32a540
0x32ade6 add.w r1, r7, #8
0x32adea str r0, [r7, #8]
0x32adec add.w r0, r7, #0xc
0x32adf0 bl #0x32a066
0x32adf4 mov r4, r0
0x32adf6 cbz r0, #0x32ae04
0x32adf8 add.w r0, r7, #0xc
0x32adfc bl #0x32a076
0x32ae00 ldr r0, [r0, #4]
0x32ae02 b #0x32ae0e
```
### Literal reference at 0x32af2e (literal 0x32afe8)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32af34', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32af2e ldr r6, [pc, #0xb8]
0x32af30 add r7, sp, #8
0x32af32 movs r4, #0
0x32af34 ldr r0, [r6]
0x32af36 adds r0, #0x90
0x32af38 bl #0x31b94e
0x32af3c str r4, [r7, #0xc]
0x32af3e mov r8, r0
0x32af40 add.w r0, r7, #8
0x32af44 bl #0x32a196
0x32af48 b #0x32afd6
```
### Literal reference at 0x32b088 (literal 0x32b30c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32b08a', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32b094', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32b09e', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32b088 ldr r5, [pc, #0x280]
0x32b08a ldr r0, [r5]
0x32b08c adds r0, #0x30
0x32b08e bl #0x32a67a
0x32b092 str r0, [r7, #0x1c]
0x32b094 ldr r0, [r5]
0x32b096 adds r0, #0x18
0x32b098 bl #0x32a51e
0x32b09c str r0, [r7, #0x18]
0x32b09e ldr r0, [r5]
0x32b0a0 adds r0, #0x30
0x32b0a2 bl #0x32a276
0x32b0a6 movs r1, #0xa
0x32b0a8 movs r2, #0
0x32b0aa ldr r3, [pc, #0x264]
0x32b0ac str r0, [sp]
0x32b0ae movs r0, #1
0x32b0b0 blx #0xdfea8
0x32b0b4 movs r0, #1
0x32b0b6 movs r1, #0xa
0x32b0b8 movs r2, #0
0x32b0ba ldr r3, [pc, #0x258]
0x32b0bc blx #0xdfea8
0x32b0c0 b #0x32b0da
```
### Literal reference at 0x32b61c (literal 0x32b678)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32b61e', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32b634', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32b61c ldr r5, [pc, #0x58]
0x32b61e ldr r0, [r5]
0x32b620 adds r0, #0x48
0x32b622 bl #0x32a344
0x32b626 movs r1, #0xa
0x32b628 movs r2, #0
0x32b62a ldr r3, [pc, #0x50]
0x32b62c str r0, [sp]
0x32b62e movs r0, #1
0x32b630 blx #0xdfea8
0x32b634 ldr r0, [r5]
0x32b636 adds r0, #0x48
0x32b638 bl #0x32a72a
0x32b63c str r0, [r7, #0xc]
0x32b63e b #0x32b6b8
```
### Literal reference at 0x32b6d4 (literal 0x32b860)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32b6d6', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32b6d4 ldr r3, [pc, #0x188]
0x32b6d6 ldr r0, [r3]
0x32b6d8 adds r0, #0x9c
0x32b6da bl #0x32b042
0x32b6de movs r1, #0xa
0x32b6e0 mov r2, r4
0x32b6e2 ldr r3, [pc, #0x180]
0x32b6e4 str r0, [sp]
0x32b6e6 movs r0, #1
0x32b6e8 blx #0xdfea8
0x32b6ec ldr r0, [r5]
0x32b6ee adds r0, #0x9c
0x32b6f0 bl #0x32a358
0x32b6f4 str r0, [r7, #4]
0x32b6f6 b #0x32b80e
```
### Literal reference at 0x32b930 (literal 0x32b99c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32b93c', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32b946', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32b982', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32b930 ldr r4, [pc, #0x68]
0x32b932 add r7, sp, #0
0x32b934 add.w r1, r7, #0x10
0x32b938 str r0, [r1, #-0xc]!
0x32b93c ldr r0, [r4]
0x32b93e adds r0, #0x18
0x32b940 bl #0x32adb8
0x32b944 str r0, [r7, #0xc]
0x32b946 ldr r0, [r4]
0x32b948 adds r0, #0x18
0x32b94a bl #0x32a540
0x32b94e add.w r1, r7, #8
0x32b952 str r0, [r7, #8]
0x32b954 add.w r0, r7, #0xc
0x32b958 bl #0x32a066
0x32b95c cbz r0, #0x32b98e
0x32b95e add.w r0, r7, #0xc
0x32b962 bl #0x32a076
0x32b966 ldr r5, [r0, #4]
0x32b968 mov r0, r5
0x32b96a bl #0x3054d0
0x32b96e cbnz r0, #0x32b994
0x32b970 mov r0, r5
0x32b972 bl #0x3054d8
0x32b976 cbnz r0, #0x32b994
0x32b978 cbz r5, #0x32b982
0x32b97a ldr r3, [r5]
0x32b97c mov r0, r5
0x32b97e ldr r3, [r3, #4]
0x32b980 blx r3
0x32b982 ldr r0, [r4]
0x32b984 ldr r1, [r7, #0xc]
0x32b986 adds r0, #0x18
0x32b988 bl #0x32b91e
0x32b98c b #0x32b994
```
### Literal reference at 0x32bb7c (literal 0x32bc2c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32bb82', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32bb8c', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32bb7c ldr r4, [pc, #0xac]
0x32bb7e add r7, sp, #0
0x32bb80 str r0, [r7, #4]
0x32bb82 ldr r0, [r4]
0x32bb84 adds r0, #0x30
0x32bb86 bl #0x32a67a
0x32bb8a str r0, [r7, #0x14]
0x32bb8c ldr r0, [r4]
0x32bb8e adds r0, #0x30
0x32bb90 bl #0x32a69c
0x32bb94 str r0, [r7, #0x10]
0x32bb96 b #0x32bbbe
```
### Literal reference at 0x32bf72 (literal 0x32bfa4)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32bf7c', 'register': 'r3'}, {'kind': 'write', 'address': '0xf78bc8', 'site': '0x32bf8e', 'register': 'r4'}]`.
- Candidate key constants: `[]`.
```asm
0x32bf72 ldr r5, [pc, #0x30]
0x32bf74 add r7, sp, #0
0x32bf76 movs r0, #0
0x32bf78 bl #0x329ce8
0x32bf7c ldr r3, [r5]
0x32bf7e cbnz r3, #0x32bf90
0x32bf80 movs r0, #0xb0
0x32bf82 blx #0xdf4b8
0x32bf86 mov r1, r6
0x32bf88 mov r4, r0
0x32bf8a bl #0x32be18
0x32bf8e str r4, [r5]
0x32bf90 movs r0, #1
0x32bf92 pop.w {r4, r5, r6, r7, r8, lr}
0x32bf96 b.w #0x329ce8
```
### Literal reference at 0x32c14c (literal 0x32c1b0)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32c152', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32c14c ldr r4, [pc, #0x60]
0x32c14e mov r5, r0
0x32c150 add r7, sp, #0
0x32c152 ldr r0, [r4]
0x32c154 adds r0, #0x78
0x32c156 bl #0x2eb0d2
0x32c15a str r0, [r7, #4]
0x32c15c b #0x32c180
```
### Literal reference at 0x32c16a (literal 0x32c1b0)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32c16e', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32c16a ldr r3, [pc, #0x44]
0x32c16c ldr r1, [r7, #4]
0x32c16e ldr r0, [r3]
0x32c170 adds r0, #0x78
0x32c172 bl #0x2eb4c0
0x32c176 b #0x32c196
```
### Literal reference at 0x32c2d4 (literal 0x32c330)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32c2da', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32c2d4 ldr r4, [pc, #0x58]
0x32c2d6 mov r5, r0
0x32c2d8 add r7, sp, #0
0x32c2da ldr r0, [r4]
0x32c2dc adds r0, #0x84
0x32c2de bl #0x32a2a6
0x32c2e2 str r0, [r7, #4]
0x32c2e4 b #0x32c308
```
### Literal reference at 0x32c2f2 (literal 0x32c330)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32c2f6', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32c2f2 ldr r3, [pc, #0x3c]
0x32c2f4 ldr r1, [r7, #4]
0x32c2f6 ldr r0, [r3]
0x32c2f8 adds r0, #0x84
0x32c2fa bl #0x32c270
0x32c2fe b #0x32c31e
```
### Literal reference at 0x32c37e (literal 0x32c3d0)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32c380', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x32c37e ldr r3, [pc, #0x50]
0x32c380 ldr r3, [r3]
0x32c382 ldrb.w r2, [r3, #0xac]
0x32c386 ldr r3, [r5, #-0x4]
0x32c38a cbz r2, #0x32c39e
0x32c38c cmp r3, #4
0x32c38e bne #0x32c3b2
0x32c390 add.w r1, r7, #0x10
0x32c394 adds r3, #0x9d
0x32c396 mov r0, r4
0x32c398 str r3, [r1, #-0xc]!
0x32c39c b #0x32c3b6
```
### Literal reference at 0x32c5ac (literal 0x32c5f0)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32c5b4', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32c5ac ldr r4, [pc, #0x40]
0x32c5ae add r7, sp, #0
0x32c5b0 mov r5, r1
0x32c5b2 mov r1, r3
0x32c5b4 ldr r0, [r4]
0x32c5b6 adds r0, #0x60
0x32c5b8 bl #0x32c596
0x32c5bc mov r6, r0
0x32c5be cbz r0, #0x32c5ca
0x32c5c0 movs r0, #0xf
0x32c5c2 bl #0x329ce8
0x32c5c6 movs r0, #0
0x32c5c8 pop {r3, r4, r5, r6, r7, pc}
```
### Literal reference at 0x32c5fa (literal 0x32c670)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32c60a', 'register': 'sb'}]`.
- Candidate key constants: `[]`.
```asm
0x32c5fa ldr r5, [pc, #0x74]
0x32c5fc movs r4, #0
0x32c5fe add r7, sp, #0
0x32c600 cmp r0, #1
0x32c602 ite eq
0x32c604 mov.w r6, #-1
0x32c608 mov r6, r4
0x32c60a ldr.w sb, [r5]
0x32c60e str r4, [r7, #4]
0x32c610 add.w r0, sb, #0x60
0x32c614 bl #0x2f9460
0x32c618 mov r8, r0
0x32c61a add.w r0, sb, #0x6c
0x32c61e bl #0x2eb0ae
0x32c622 b #0x32c662
```
### Literal reference at 0x32c642 (literal 0x32c670)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32c646', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32c642 ldr r3, [pc, #0x2c]
0x32c644 adds r1, r7, #4
0x32c646 ldr r0, [r3]
0x32c648 adds r0, #0x6c
0x32c64a bl #0x2eb6c8
0x32c64e b #0x32c660
```
### Literal reference at 0x32ca62 (literal 0x32cb04)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32ca66', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32ca70', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32ca9c', 'register': 'r4'}]`.
- Candidate key constants: `[]`.
```asm
0x32ca62 ldr r5, [pc, #0xa0]
0x32ca64 adds r1, r7, #4
0x32ca66 ldr r0, [r5]
0x32ca68 adds r0, #0x18
0x32ca6a bl #0x32adb8
0x32ca6e str r0, [r7, #0x28]
0x32ca70 ldr r0, [r5]
0x32ca72 adds r0, #0x18
0x32ca74 bl #0x32a540
0x32ca78 add.w r1, r7, #0x24
0x32ca7c str r0, [r7, #0x24]
0x32ca7e add.w r0, r7, #0x28
0x32ca82 bl #0x32a0da
0x32ca86 cbz r0, #0x32cae4
0x32ca88 movs r0, #0x30
0x32ca8a blx #0xdf4b8
0x32ca8e ldr r1, [r7, #4]
0x32ca90 mov r2, r6
0x32ca92 mov r4, r0
0x32ca94 bl #0x2eb29c
0x32ca98 str r4, [r7, #0x34]
0x32ca9a cbz r4, #0x32caca
0x32ca9c ldr r4, [r5]
0x32ca9e add.w r2, r7, #0x34
0x32caa2 adds r1, r7, #4
0x32caa4 add.w r0, r7, #0x1c
0x32caa8 bl #0x32a0ec
0x32caac adds r4, #0x18
0x32caae add.w r1, r7, #0x1c
0x32cab2 add.w r0, r7, #0x14
0x32cab6 bl #0x32a0fa
0x32caba add.w r0, r7, #0xc
0x32cabe mov r1, r4
0x32cac0 add.w r2, r7, #0x14
0x32cac4 bl #0x32ca10
0x32cac8 b #0x32caf0
```
### Literal reference at 0x32ccf0 (literal 0x32cdc8)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32ccf4', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32ccfe', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32cd34', 'register': 'r4'}]`.
- Candidate key constants: `[{'site': '0x32cd18', 'value': '0x8'}]`.
```asm
0x32ccf0 ldr r5, [pc, #0xd4]
0x32ccf2 adds r1, r7, #4
0x32ccf4 ldr r0, [r5]
0x32ccf6 adds r0, #0x48
0x32ccf8 bl #0x32af1c
0x32ccfc str r0, [r7, #0x30]
0x32ccfe ldr r0, [r5]
0x32cd00 adds r0, #0x48
0x32cd02 bl #0x32a74c
0x32cd06 add.w r1, r7, #0x2c
0x32cd0a str r0, [r7, #0x2c]
0x32cd0c add.w r0, r7, #0x30
0x32cd10 bl #0x32a108
0x32cd14 cmp r0, #0
0x32cd16 beq #0x32cda6
0x32cd18 movs r0, #8
0x32cd1a blx #0xdf4b8
0x32cd1e movs r1, #1
0x32cd20 mov r4, r0
0x32cd22 blx #0xe4214
0x32cd26 str r4, [r7, #0x34]
0x32cd28 cbz r4, #0x32cd62
0x32cd2a ldr r2, [r7, #4]
0x32cd2c mov r0, r4
0x32cd2e ldr r1, [pc, #0x9c]
0x32cd30 blx #0xdf350
0x32cd34 ldr r4, [r5]
0x32cd36 add.w r2, r7, #0x34
0x32cd3a adds r1, r7, #4
0x32cd3c add.w r0, r7, #0x24
0x32cd40 adds r4, #0x48
0x32cd42 bl #0x32a11e
0x32cd46 add.w r1, r7, #0x24
0x32cd4a add.w r0, r7, #0x1c
0x32cd4e bl #0x32a12c
0x32cd52 add.w r0, r7, #0x14
0x32cd56 mov r1, r4
0x32cd58 add.w r2, r7, #0x1c
0x32cd5c bl #0x32ccd0
0x32cd60 b #0x32cdb2
```
### Literal reference at 0x32cdd6 (literal 0x32d198)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32cdea', 'register': 'r0'}, {'kind': 'write', 'address': '0xf78bcc', 'site': '0x32cdf2', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32cdd6 ldr r7, [pc, #0x3c0]
0x32cdd8 sub sp, #0x3c
0x32cdda ldr r4, [pc, #0x138]
0x32cddc mov sl, r0
0x32cdde add r7, sp, #8
0x32cde0 movs r0, #0x14
0x32cde2 mov.w r8, #0
0x32cde6 bl #0x329ce8
0x32cdea ldr r0, [r4]
0x32cdec adds r0, #0x60
0x32cdee bl #0x2f9460
0x32cdf2 str r0, [r7, #4]
0x32cdf4 b #0x32cef0
```
### Literal reference at 0x32cdda (literal 0x32cf14)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32cdea', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32cdda ldr r4, [pc, #0x138]
0x32cddc mov sl, r0
0x32cdde add r7, sp, #8
0x32cde0 movs r0, #0x14
0x32cde2 mov.w r8, #0
0x32cde6 bl #0x329ce8
0x32cdea ldr r0, [r4]
0x32cdec adds r0, #0x60
0x32cdee bl #0x2f9460
0x32cdf2 str r0, [r7, #4]
0x32cdf4 b #0x32cef0
```
### Literal reference at 0x32cf2a (literal 0x32d0ac)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32cf2e', 'register': 'r5'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32cf6e', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32cf2a ldr r4, [pc, #0x180]
0x32cf2c add r7, sp, #0
0x32cf2e ldr r5, [r4]
0x32cf30 add.w r0, r5, #0x30
0x32cf34 bl #0x32a276
0x32cf38 mov r6, r0
0x32cf3a add.w r0, r5, #0x18
0x32cf3e bl #0x32a236
0x32cf42 mov r1, r6
0x32cf44 movs r3, #0
0x32cf46 movs r6, #0
0x32cf48 mov r2, r0
0x32cf4a movs r0, #0x1b
0x32cf4c bl #0x329c4c
0x32cf50 add.w r0, r7, #0x34
0x32cf54 bl #0x32a144
0x32cf58 adds r0, r7, #4
0x32cf5a bl #0x2f942a
0x32cf5e add.w r0, r7, #0x30
0x32cf62 bl #0x32a14e
0x32cf66 add.w r0, r7, #0x2c
0x32cf6a bl #0x32a14e
0x32cf6e ldr r0, [r4]
0x32cf70 adds r0, #0x6c
0x32cf72 bl #0x2ea3b8
0x32cf76 mov r8, r0
0x32cf78 adds r0, r7, #4
0x32cf7a bl #0x2f95c6
0x32cf7e b #0x32d002
```
### Literal reference at 0x32d184 (literal 0x32d198)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d18c', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32d184 ldr r3, [pc, #0x10]
0x32d186 mov r1, r0
0x32d188 push {r7, lr}
0x32d18a add r7, sp, #0
0x32d18c ldr r0, [r3]
0x32d18e adds r0, #0x60
0x32d190 pop.w {r7, lr}
0x32d194 b.w #0x31bed2
```
### Literal reference at 0x32d2f6 (literal 0x32d364)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d2fa', 'register': 'r1'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d306', 'register': 'r8'}]`.
- Candidate key constants: `[]`.
```asm
0x32d2f6 ldr r4, [pc, #0x6c]
0x32d2f8 mov r6, r4
0x32d2fa ldr r1, [r4]
0x32d2fc add.w r0, r1, #0x78
0x32d300 adds r1, #0x6c
0x32d302 bl #0x32d22e
0x32d306 ldr.w r8, [r4]
0x32d30a add.w r0, r8, #0x6c
0x32d30e bl #0x2ea3b8
0x32d312 mov r5, r0
0x32d314 cbz r0, #0x32d32c
0x32d316 ldr.w r3, [r8, #8]
0x32d31a cmp r3, #1
0x32d31c bne #0x32d322
0x32d31e adds r3, #0xe
0x32d320 b #0x32d328
```
### Literal reference at 0x32d3ca (literal 0x32d438)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d3ce', 'register': 'r1'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d3da', 'register': 'r8'}]`.
- Candidate key constants: `[]`.
```asm
0x32d3ca ldr r4, [pc, #0x6c]
0x32d3cc mov r6, r4
0x32d3ce ldr r1, [r4]
0x32d3d0 add.w r0, r1, #0x78
0x32d3d4 adds r1, #0x6c
0x32d3d6 bl #0x32d22e
0x32d3da ldr.w r8, [r4]
0x32d3de add.w r0, r8, #0x6c
0x32d3e2 bl #0x2ea3b8
0x32d3e6 mov r5, r0
0x32d3e8 cbz r0, #0x32d400
0x32d3ea ldr.w r3, [r8, #8]
0x32d3ee cmp r3, #1
0x32d3f0 bne #0x32d3f6
0x32d3f2 adds r3, #0xc
0x32d3f4 b #0x32d3fc
```
### Literal reference at 0x32d4a2 (literal 0x32d50c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d4a8', 'register': 'r5'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d4c4', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d4ce', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32d4a2 ldr r4, [pc, #0x68]
0x32d4a4 cmp r0, #0
0x32d4a6 beq #0x32d4fc
0x32d4a8 ldr r5, [r4]
0x32d4aa add.w r6, r5, #0x6c
0x32d4ae mov r0, r6
0x32d4b0 bl #0x2ea3b8
0x32d4b4 cbz r0, #0x32d4f4
0x32d4b6 movs r3, #0x12
0x32d4b8 mov r1, r6
0x32d4ba str r3, [r5, #0x10]
0x32d4bc add.w r0, r5, #0x78
0x32d4c0 bl #0x32d22e
0x32d4c4 ldr r0, [r4]
0x32d4c6 movs r5, #0
0x32d4c8 adds r0, #0x90
0x32d4ca bl #0x31b932
0x32d4ce ldr r0, [r4]
0x32d4d0 adds r0, #0x6c
0x32d4d2 bl #0x2ea3b8
0x32d4d6 mov r6, r0
0x32d4d8 b #0x32d4ec
```
### Literal reference at 0x32d570 (literal 0x32d5e0)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d576', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32d570 ldr.w r8, [pc, #0x6c]
0x32d574 movs r6, #0
0x32d576 ldr.w r0, [r8]
0x32d57a adds r0, #0x90
0x32d57c bl #0x31b932
0x32d580 mov r0, r5
0x32d582 bl #0x31b94e
0x32d586 mov sl, r0
0x32d588 b #0x32d59e
```
### Literal reference at 0x32d5ea (literal 0x32d6ec)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d5ec', 'register': 'r3'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d5f6', 'register': 'r3'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d602', 'register': 'r3'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d612', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d61a', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x32d5ea ldr r4, [pc, #0x100]
0x32d5ec ldr r3, [r4]
0x32d5ee ldr r3, [r3, #8]
0x32d5f0 cbz r3, #0x32d5f6
0x32d5f2 bl #0x329f20
0x32d5f6 ldr r3, [r4]
0x32d5f8 movs r6, #0
0x32d5fa movs r0, #0x10
0x32d5fc str r6, [r3, #8]
0x32d5fe blx #0xdf4b8
0x32d602 ldr r3, [r4]
0x32d604 movs r2, #2
0x32d606 ldr r1, [r3, #0x14]
0x32d608 mov r3, r6
0x32d60a mov r5, r0
0x32d60c blx #0xdea24
0x32d610 cbz r5, #0x32d620
0x32d612 ldr r0, [r4]
0x32d614 mov r1, r5
0x32d616 bl #0x3896a4
0x32d61a ldr r3, [r4]
0x32d61c movs r0, #0x22
0x32d61e b #0x32d630
```
### Literal reference at 0x32d638 (literal 0x32d6ec)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d644', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d64e', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32d638 ldr r5, [pc, #0xb0]
0x32d63a adds r0, #0x9c
0x32d63c bl #0x32b042
0x32d640 cmp r0, #0
0x32d642 beq #0x32d6d4
0x32d644 ldr r0, [r5]
0x32d646 adds r0, #0x9c
0x32d648 bl #0x32a372
0x32d64c ldr r4, [r0]
0x32d64e ldr r0, [r5]
0x32d650 adds r0, #0x9c
0x32d652 bl #0x32aa04
0x32d656 mov r0, r4
0x32d658 bl #0x31b8b8
0x32d65c cmp r0, #1
0x32d65e bne #0x32d692
0x32d660 mov r0, r4
0x32d662 bl #0x31b8c0
0x32d666 mov r1, r0
0x32d668 movs r0, #0x24
0x32d66a bl #0x329d10
0x32d66e mov r0, r4
0x32d670 bl #0x31b8c0
0x32d674 mov r6, r0
0x32d676 mov r0, r4
0x32d678 bl #0x31b8c8
0x32d67c mov r5, r0
0x32d67e mov r0, r4
0x32d680 bl #0x31b8d8
0x32d684 mov r1, r5
0x32d686 movs r2, #0
0x32d688 mov r3, r0
0x32d68a mov r0, r6
0x32d68c bl #0x32d74c
0x32d690 b #0x32d6c2
```
### Literal reference at 0x32d6fa (literal 0x32d748)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d6fc', 'register': 'r4'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d718', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32d6fa ldr r5, [pc, #0x4c]
0x32d6fc ldr r4, [r5]
0x32d6fe add.w r6, r4, #0x6c
0x32d702 mov r0, r6
0x32d704 bl #0x2ea3b8
0x32d708 cbz r0, #0x32d740
0x32d70a movs r3, #0xb
0x32d70c mov r1, r6
0x32d70e str r3, [r4, #0x10]
0x32d710 add.w r0, r4, #0x78
0x32d714 bl #0x32d22e
0x32d718 ldr r0, [r5]
0x32d71a movs r4, #0
0x32d71c adds r0, #0x6c
0x32d71e bl #0x2ea3b8
0x32d722 mov r6, r0
0x32d724 b #0x32d738
```
### Literal reference at 0x32d77a (literal 0x32d7d8)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d77e', 'register': 'r2'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d788', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x32d77a ldr r3, [pc, #0x5c]
0x32d77c mov r5, r3
0x32d77e ldr r2, [r3]
0x32d780 ldr r2, [r2, #8]
0x32d782 cbnz r2, #0x32d788
0x32d784 bl #0x329f20
0x32d788 ldr r3, [r5]
0x32d78a movs r5, #1
0x32d78c ldr r6, [pc, #0x48]
0x32d78e str r5, [r3, #8]
0x32d790 str r5, [r3, #0xc]
0x32d792 str r4, [r3, #0x14]
0x32d794 cmp.w r8, #0
0x32d798 bne #0x32d7a2
0x32d79a pop.w {r4, r5, r6, r7, r8, lr}
0x32d79e b.w #0x32d6f4
```
### Literal reference at 0x32d78c (literal 0x32d7d8)
- Direct cell accesses in bounded linear flow: `[]`.
- Candidate key constants: `[]`.
```asm
0x32d78c ldr r6, [pc, #0x48]
0x32d78e str r5, [r3, #8]
0x32d790 str r5, [r3, #0xc]
0x32d792 str r4, [r3, #0x14]
0x32d794 cmp.w r8, #0
0x32d798 bne #0x32d7a2
0x32d79a pop.w {r4, r5, r6, r7, r8, lr}
0x32d79e b.w #0x32d6f4
```
### Literal reference at 0x32d800 (literal 0x32d8cc)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d804', 'register': 'r2'}]`.
- Candidate key constants: `[]`.
```asm
0x32d800 ldr r3, [pc, #0xc8]
0x32d802 mov r8, r3
0x32d804 ldr r2, [r3]
0x32d806 ldr r4, [r2, #8]
0x32d808 ldr r6, [r2, #0x10]
0x32d80a cmp r4, #2
0x32d80c bne #0x32d81c
0x32d80e mov r0, r7
0x32d810 mov r1, r5
0x32d812 bl #0x32c5a8
0x32d816 cmp r0, #0
0x32d818 bne #0x32d8ba
0x32d81a b #0x32d848
```
### Literal reference at 0x32d95e (literal 0x32da40)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32d962', 'register': 'r2'}]`.
- Candidate key constants: `[]`.
```asm
0x32d95e ldr r3, [pc, #0xe0]
0x32d960 mov r8, r3
0x32d962 ldr r2, [r3]
0x32d964 ldr r4, [r2, #8]
0x32d966 ldr r6, [r2, #0x10]
0x32d968 cmp r4, #1
0x32d96a bne #0x32d97c
0x32d96c add.w r0, r7, #0x10
0x32d970 mov r1, r5
0x32d972 bl #0x32c5a8
0x32d976 cmp r0, #0
0x32d978 bne #0x32da2c
0x32d97a b #0x32d9a8
```
### Literal reference at 0x32dbd8 (literal 0x32dc4c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32dbde', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32dbe8', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32dbf2', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32dbd8 ldr r4, [pc, #0x70]
0x32dbda movs r3, #0x17
0x32dbdc add r7, sp, #0
0x32dbde ldr r0, [r4]
0x32dbe0 str r3, [r0, #0x10]
0x32dbe2 adds r0, #0x84
0x32dbe4 bl #0x32a216
0x32dbe8 ldr r0, [r4]
0x32dbea adds r0, #0x18
0x32dbec bl #0x32a51e
0x32dbf0 str r0, [r7, #0xc]
0x32dbf2 ldr r0, [r4]
0x32dbf4 adds r0, #0x18
0x32dbf6 bl #0x32a540
0x32dbfa str r0, [r7, #8]
0x32dbfc b #0x32dc32
```
### Literal reference at 0x32dca8 (literal 0x32dd10)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32dcae', 'register': 'r3'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32dcb8', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32dccc', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32dca8 ldr r5, [pc, #0x64]
0x32dcaa mov r4, r0
0x32dcac add r7, sp, #0
0x32dcae ldr r3, [r5]
0x32dcb0 ldr r3, [r3, #8]
0x32dcb2 cbnz r3, #0x32dcb8
0x32dcb4 bl #0x329f20
0x32dcb8 ldr r0, [r5]
0x32dcba movs r3, #4
0x32dcbc str r3, [r0, #8]
0x32dcbe str r3, [r0, #0xc]
0x32dcc0 cbnz r4, #0x32dcfc
0x32dcc2 adds r0, #0x18
0x32dcc4 bl #0x32a51e
0x32dcc8 ldr r3, [pc, #0x44]
0x32dcca str r0, [r7, #4]
0x32dccc ldr r0, [r3]
0x32dcce adds r0, #0x18
0x32dcd0 bl #0x32a540
0x32dcd4 str r0, [r7]
0x32dcd6 b #0x32dce8
```
### Literal reference at 0x32dcc8 (literal 0x32dd10)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32dccc', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32dcc8 ldr r3, [pc, #0x44]
0x32dcca str r0, [r7, #4]
0x32dccc ldr r0, [r3]
0x32dcce adds r0, #0x18
0x32dcd0 bl #0x32a540
0x32dcd4 str r0, [r7]
0x32dcd6 b #0x32dce8
```
### Literal reference at 0x32dd18 (literal 0x32ddc8)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32dd26', 'register': 'r2'}]`.
- Candidate key constants: `[]`.
```asm
0x32dd18 ldr r4, [pc, #0xac]
0x32dd1a mov r6, r0
0x32dd1c add r7, sp, #8
0x32dd1e movs r0, #0x3d
0x32dd20 mov r5, r4
0x32dd22 bl #0x329ce8
0x32dd26 ldr r2, [r4]
0x32dd28 ldr r3, [r2, #8]
0x32dd2a cmp r3, #4
0x32dd2c bne #0x32dd3e
0x32dd2e movs r0, #0x3e
0x32dd30 add.w r7, r7, #4
0x32dd34 mov sp, r7
0x32dd36 pop.w {r4, r5, r6, r7, lr}
0x32dd3a b.w #0x329ce8
```
### Literal reference at 0x32ddd8 (literal 0x32de4c)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32ddde', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32dde8', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32ddf2', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32ddd8 ldr r4, [pc, #0x70]
0x32ddda movs r3, #0x15
0x32dddc add r7, sp, #0
0x32ddde ldr r0, [r4]
0x32dde0 str r3, [r0, #0x10]
0x32dde2 adds r0, #0x84
0x32dde4 bl #0x32a216
0x32dde8 ldr r0, [r4]
0x32ddea adds r0, #0x18
0x32ddec bl #0x32a51e
0x32ddf0 str r0, [r7, #0xc]
0x32ddf2 ldr r0, [r4]
0x32ddf4 adds r0, #0x18
0x32ddf6 bl #0x32a540
0x32ddfa str r0, [r7, #8]
0x32ddfc b #0x32de32
```
### Literal reference at 0x32e128 (literal 0x32e190)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32e12e', 'register': 'r3'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32e138', 'register': 'r0'}, {'kind': 'read', 'address': '0xf78bc8', 'site': '0x32e14c', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32e128 ldr r5, [pc, #0x64]
0x32e12a mov r4, r0
0x32e12c add r7, sp, #0
0x32e12e ldr r3, [r5]
0x32e130 ldr r3, [r3, #8]
0x32e132 cbnz r3, #0x32e138
0x32e134 bl #0x329f20
0x32e138 ldr r0, [r5]
0x32e13a movs r3, #3
0x32e13c str r3, [r0, #8]
0x32e13e str r3, [r0, #0xc]
0x32e140 cbnz r4, #0x32e17c
0x32e142 adds r0, #0x18
0x32e144 bl #0x32a51e
0x32e148 ldr r3, [pc, #0x44]
0x32e14a str r0, [r7, #4]
0x32e14c ldr r0, [r3]
0x32e14e adds r0, #0x18
0x32e150 bl #0x32a540
0x32e154 str r0, [r7]
0x32e156 b #0x32e168
```
### Literal reference at 0x32e148 (literal 0x32e190)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32e14c', 'register': 'r0'}]`.
- Candidate key constants: `[]`.
```asm
0x32e148 ldr r3, [pc, #0x44]
0x32e14a str r0, [r7, #4]
0x32e14c ldr r0, [r3]
0x32e14e adds r0, #0x18
0x32e150 bl #0x32a540
0x32e154 str r0, [r7]
0x32e156 b #0x32e168
```
### Literal reference at 0x32e198 (literal 0x32e238)
- Direct cell accesses in bounded linear flow: `[{'kind': 'read', 'address': '0xf78bc8', 'site': '0x32e1a4', 'register': 'r3'}]`.
- Candidate key constants: `[]`.
```asm
0x32e198 ldr r5, [pc, #0x9c]
0x32e19a mov r6, r0
0x32e19c add r7, sp, #8
0x32e19e movs r0, #0x38
0x32e1a0 bl #0x329ce8
0x32e1a4 ldr r3, [r5]
0x32e1a6 ldr r4, [r3, #8]
0x32e1a8 cmp r4, #3
0x32e1aa bne #0x32e1bc
0x32e1ac movs r0, #0x39
0x32e1ae add.w r7, r7, #4
0x32e1b2 mov sp, r7
0x32e1b4 pop.w {r4, r5, r6, r7, lr}
0x32e1b8 b.w #0x329ce8
```
### Limits
- Stripped function boundaries are not established by linear decoding.
- PC-relative literal references do not prove a registry type or active path.
- Branch predicates, IT execution, indirect calls and runtime relocations are not simulated.
- A .bss cell has no static runtime value in the file image.
## Interpretation
This probe classifies code references and bounded accesses to the previously named .bss cells. A literal reference or store is not sufficient to identify an interface registry or connect it to a Silent Shutter setting. Treat no-hit results as bounded to the decoded forms and supplied images.
