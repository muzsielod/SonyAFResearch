# Probe 104 — Type-specific capture operations

Based on Probe 103 commit 3d3443f985c12111e4e2e5a9241f75c2dd598a5e. Firmware is read-only and hash checked. Bounded static traces and branch reachability omit unresolved control flow. Field matches exclude PC/SP-relative loads but receiver identity requires further evidence. A7 matches are heuristic.

## A7S

### Object-relative field inventory
- 0x760: 32
- 0x730: 23
- 0x4d0: 46
- 0x734: 35
- 0x748: 39
- 0x7e8: 8
- 0x78c: 30

### Flag consumer callers
- 0x43823942 [['0x43823934', '039b', 'ldr', 'r3, [sp, #0xc]'], ['0x43823936', 'c4f87435', 'str.w', 'r3, [r4, #0x574]'], ['0x4382393a', '95f8b430', 'ldrb.w', 'r3, [r5, #0xb4]'], ['0x4382393e', '13b9', 'cbnz', 'r3, #0x43823946'], ['0x43823940', '0220', 'movs', 'r0, #2']]
- 0x438b75ae [['0x438b75a2', '6b62', 'str', 'r3, [r5, #0x24]'], ['0x438b75a4', 'd4f84837', 'ldr.w', 'r3, [r4, #0x748]'], ['0x438b75a8', '012b', 'cmp', 'r3, #1'], ['0x438b75aa', '02d1', 'bne', '#0x438b75b2'], ['0x438b75ac', '0220', 'movs', 'r0, #2']]
- 0x438b7dee [['0x438b7dde', 'e9f6f7fe', 'bl', '#0x437a1bd0'], ['0x438b7de2', '04f59643', 'add.w', 'r3, r4, #0x4b00'], ['0x438b7de6', 'd3f8b030', 'ldr.w', 'r3, [r3, #0xb0]'], ['0x438b7dea', '43b9', 'cbnz', 'r3, #0x438b7dfe'], ['0x438b7dec', '0220', 'movs', 'r0, #2']]
- 0x43b1d800 [['0x43b1d7f2', '07d1', 'bne', '#0x43b1d804'], ['0x43b1d7f4', '0220', 'movs', 'r0, #2'], ['0x43b1d7f6', 'caf7b3fb', 'bl', '#0x43ae7f60'], ['0x43b1d7fa', 'cff741fe', 'bl', '#0x43aed480'], ['0x43b1d7fe', '0220', 'movs', 'r0, #2']]
- 0x43b1d824 [['0x43b1d814', '0b20', 'movs', 'r0, #0xb'], ['0x43b1d816', 'c4f8d004', 'str.w', 'r0, [r4, #0x4d0]'], ['0x43b1d81a', 'cef73bfb', 'bl', '#0x43aebe94'], ['0x43b1d81e', 'c4f8cc06', 'str.w', 'r0, [r4, #0x6cc]'], ['0x43b1d822', '0220', 'movs', 'r0, #2']]

### Test 0x4382677a

```
0x4382677a d4f88c37 ldr.w r3, [r4, #0x78c]
0x4382677e 022b cmp r3, #2
0x43826780 03d1 bne #0x4382678a
0x43826782 d4f86037 ldr.w r3, [r4, #0x760]
0x43826786 022b cmp r3, #2
0x43826788 15d0 beq #0x438267b6
0x4382678a 04f58853 add.w r3, r4, #0x1100
0x4382678e 04f59642 add.w r2, r4, #0x4b00
0x43826792 3433 adds r3, #0x34
0x43826794 0093 str r3, [sp]
0x43826796 04f58053 add.w r3, r4, #0x1000
0x4382679a d4f8cc16 ldr.w r1, [r4, #0x6cc]
0x4382679e 4f98 ldr r0, [sp, #0x13c]
0x438267a0 c032 adds r2, #0xc0
0x438267a2 3433 adds r3, #0x34
```
- Taken-only calls/stores: []
- Fallthrough-only calls/stores: []
- Taken-only calls/stores: []
- Fallthrough-only calls/stores: [['0x43826794', '0093', 'str', 'r3, [sp]'], ['0x438267a4', 'c2f2b8fb', 'bl', '#0x43ae8f18'], ['0x438267b0', 'd0f0b0fc', 'bl', '#0x438f7114']]

### Test 0x43826cee

```
0x43826cee d4f88c37 ldr.w r3, [r4, #0x78c]
0x43826cf2 022b cmp r3, #2
0x43826cf4 26d0 beq #0x43826d44
0x43826cf6 d4f8d034 ldr.w r3, [r4, #0x4d0]
0x43826cfa 4e2b cmp r3, #0x4e
0x43826cfc 0ad0 beq #0x43826d14
0x43826cfe 04dc bgt #0x43826d0a
0x43826d00 0b2b cmp r3, #0xb
0x43826d02 05d0 beq #0x43826d10
0x43826d04 352b cmp r3, #0x35
0x43826d06 1dd1 bne #0x43826d44
0x43826d08 06e0 b #0x43826d18
0x43826d0a 4f2b cmp r3, #0x4f
0x43826d0c 1ad1 bne #0x43826d44
0x43826d0e 05e0 b #0x43826d1c
```
- Taken-only calls/stores: []
- Fallthrough-only calls/stores: [['0x43826d1e', 'c4f8d034', 'str.w', 'r3, [r4, #0x4d0]'], ['0x43826d26', 'c5f2b5f8', 'bl', '#0x43aebe94'], ['0x43826d2c', 'c4f88037', 'str.w', 'r3, [r4, #0x780]'], ['0x43826d30', 'c4f8cc06', 'str.w', 'r0, [r4, #0x6cc]']]

### Test 0x43826dee

```
0x43826dee d4f88c27 ldr.w r2, [r4, #0x78c]
0x43826df2 fff7b1ff bl #0x43826d58
0x43826df6 04e0 b #0x43826e02
0x43826df8 2f20 movs r0, #0x2f
0x43826dfa 02e0 b #0x43826e02
0x43826dfc 0120 movs r0, #1
0x43826dfe 00e0 b #0x43826e02
0x43826e00 0b20 movs r0, #0xb
0x43826e02 194b ldr r3, [pc, #0x64]
0x43826e04 c4f8d004 str.w r0, [r4, #0x4d0]
0x43826e08 eb58 ldr r3, [r5, r3]
0x43826e0a 93f88630 ldrb.w r3, [r3, #0x86]
0x43826e0e 0bb1 cbz r3, #0x43826e14
0x43826e10 c4f8d034 str.w r3, [r4, #0x4d0]
0x43826e14 d4f8d004 ldr.w r0, [r4, #0x4d0]
```

### Test 0x43829188

```
0x43829188 d4f88c37 ldr.w r3, [r4, #0x78c]
0x4382918c 022b cmp r3, #2
0x4382918e 03d1 bne #0x43829198
0x43829190 c6f89400 str.w r0, [r6, #0x94]
0x43829194 bde8f081 pop.w {r4, r5, r6, r7, r8, pc}
0x43829198 d4f8e021 ldr.w r2, [r4, #0x1e0]
0x4382919c 013a subs r2, #1
0x4382919e 1f2a cmp r2, #0x1f
0x438291a0 11d8 bhi #0x438291c6
0x438291a2 0123 movs r3, #1
0x438291a4 13fa02f2 lsls.w r2, r3, r2
0x438291a8 1e4b ldr r3, [pc, #0x78]
0x438291aa 02ea0303 and.w r3, r2, r3
0x438291ae d3b9 cbnz r3, #0x438291e6
0x438291b0 12f4807f tst.w r2, #0x100
```
- Taken-only calls/stores: [['0x438291ba', 'cdf23ffc', 'bl', '#0x43af6a3c'], ['0x438291d8', 'c6f89430', 'str.w', 'r3, [r6, #0x94]'], ['0x438291e2', 'cdf22bfc', 'bl', '#0x43af6a3c'], ['0x438291e6', 'c6f89400', 'str.w', 'r0, [r6, #0x94]'], ['0x4382920a', 'c4f89430', 'str.w', 'r3, [r4, #0x94]'], ['0x4382921c', 'c4f89420', 'str.w', 'r2, [r4, #0x94]']]
- Fallthrough-only calls/stores: [['0x43829190', 'c6f89400', 'str.w', 'r0, [r6, #0x94]']]

### Test 0x438b7108

```
0x438b7108 d4f88c37 ldr.w r3, [r4, #0x78c]
0x438b710c 022b cmp r3, #2
0x438b710e 10d0 beq #0x438b7132
0x438b7110 04f12000 add.w r0, r4, #0x20
0x438b7114 04f59b61 add.w r1, r4, #0x4d8
0x438b7118 39f27bfd bl #0x43af0c12
0x438b711c 09e0 b #0x438b7132
0x438b711e cf48 ldr r0, [pc, #0x33c]
0x438b7120 7844 add r0, pc
0x438b7122 3ff0f7ff bl #0x438f7114
0x438b7126 04f12000 add.w r0, r4, #0x20
0x438b712a 04f59b61 add.w r1, r4, #0x4d8
0x438b712e 39f297fd bl #0x43af0c60
0x438b7132 3268 ldr r2, [r6]
0x438b7134 2046 mov r0, r4
```
- Taken-only calls/stores: []
- Fallthrough-only calls/stores: [['0x438b7118', '39f27bfd', 'bl', '#0x43af0c12']]

### Test 0x438b7382

```
0x438b7382 d4f88c37 ldr.w r3, [r4, #0x78c]
0x438b7386 022b cmp r3, #2
0x438b7388 03d1 bne #0x438b7392
0x438b738a d4f86037 ldr.w r3, [r4, #0x760]
0x438b738e 022b cmp r3, #2
0x438b7390 07d0 beq #0x438b73a2
0x438b7392 04f59643 add.w r3, r4, #0x4b00
0x438b7396 04a8 add r0, sp, #0x10
0x438b7398 0721 movs r1, #7
0x438b739a d3f8c020 ldr.w r2, [r3, #0xc0]
0x438b739e eaf6b1fa bl #0x437a1904
0x438b73a2 3368 ldr r3, [r6]
0x438b73a4 13f0200f tst.w r3, #0x20
0x438b73a8 17d0 beq #0x438b73da
0x438b73aa 04f5a043 add.w r3, r4, #0x5000
```
- Taken-only calls/stores: []
- Fallthrough-only calls/stores: []
- Taken-only calls/stores: []
- Fallthrough-only calls/stores: [['0x438b739e', 'eaf6b1fa', 'bl', '#0x437a1904']]

### Test 0x438b80e4

```
0x438b80e4 d0f88c37 ldr.w r3, [r0, #0x78c]
0x438b80e8 0446 mov r4, r0
0x438b80ea 022b cmp r3, #2
0x438b80ec 65d1 bne #0x438b81ba
0x438b80ee d0f86037 ldr.w r3, [r0, #0x760]
0x438b80f2 022b cmp r3, #2
0x438b80f4 61d1 bne #0x438b81ba
0x438b80f6 4ff40371 mov.w r1, #0x20c
0x438b80fa 30f2b8f8 bl #0x43ae826e
0x438b80fe 03a8 add r0, sp, #0xc
0x438b8100 30f286fe bl #0x43ae8e10
0x438b8104 04f58853 add.w r3, r4, #0x1100
0x438b8108 3433 adds r3, #0x34
0x438b810a 04f59642 add.w r2, r4, #0x4b00
0x438b810e 0093 str r3, [sp]
```
- Taken-only calls/stores: []
- Fallthrough-only calls/stores: [['0x438b80fa', '30f2b8f8', 'bl', '#0x43ae826e'], ['0x438b8100', '30f286fe', 'bl', '#0x43ae8e10'], ['0x438b810e', '0093', 'str', 'r3, [sp]'], ['0x438b811e', '30f2fbfe', 'bl', '#0x43ae8f18'], ['0x438b812a', '3ef0f3ff', 'bl', '#0x438f7114'], ['0x438b8134', 'e9f62afe', 'bl', '#0x437a1d8c'], ['0x438b814e', '3ef0e1ff', 'bl', '#0x438f7114'], ['0x438b8158', '7ef7c6fd', 'bl', '#0x43836ce8'], ['0x438b8160', '01f78cfa', 'bl', '#0x437b967c'], ['0x438b816e', '43f28ef9', 'bl', '#0x43afb48e'], ['0x438b8182', '43f259f9', 'bl', '#0x43afb438'], ['0x438b818a', '64f247fc', 'bl', '#0x43b1ca1c'], ['0x438b8190', '4af278f8', 'bl', '#0x43b02284'], ['0x438b8198', 'e9f648fc', 'bl', '#0x437a1a2c'], ['0x438b81a8', 'e9f6acfb', 'bl', '#0x437a1904'], ['0x438b81b4', 'e9f644fd', 'bl', '#0x437a1c40']]
- Taken-only calls/stores: []
- Fallthrough-only calls/stores: [['0x438b80fa', '30f2b8f8', 'bl', '#0x43ae826e'], ['0x438b8100', '30f286fe', 'bl', '#0x43ae8e10'], ['0x438b810e', '0093', 'str', 'r3, [sp]'], ['0x438b811e', '30f2fbfe', 'bl', '#0x43ae8f18'], ['0x438b812a', '3ef0f3ff', 'bl', '#0x438f7114'], ['0x438b8134', 'e9f62afe', 'bl', '#0x437a1d8c'], ['0x438b814e', '3ef0e1ff', 'bl', '#0x438f7114'], ['0x438b8158', '7ef7c6fd', 'bl', '#0x43836ce8'], ['0x438b8160', '01f78cfa', 'bl', '#0x437b967c'], ['0x438b816e', '43f28ef9', 'bl', '#0x43afb48e'], ['0x438b8182', '43f259f9', 'bl', '#0x43afb438'], ['0x438b818a', '64f247fc', 'bl', '#0x43b1ca1c'], ['0x438b8190', '4af278f8', 'bl', '#0x43b02284'], ['0x438b8198', 'e9f648fc', 'bl', '#0x437a1a2c'], ['0x438b81a8', 'e9f6acfb', 'bl', '#0x437a1904'], ['0x438b81b4', 'e9f644fd', 'bl', '#0x437a1c40']]

### Test 0x438b69f4

```
0x438b69f4 d4f84837 ldr.w r3, [r4, #0x748]
0x438b69f8 3bb9 cbnz r3, #0x438b6a0a
0x438b69fa 484b ldr r3, [pc, #0x120]
0x438b69fc 4ff47a76 mov.w r6, #0x3e8
0x438b6a00 fb58 ldr r3, [r7, r3]
0x438b6a02 b3f86630 ldrh.w r3, [r3, #0x66]
0x438b6a06 5e43 muls r6, r3, r6
0x438b6a08 06e0 b #0x438b6a18
0x438b6a0a 04f12000 add.w r0, r4, #0x20
0x438b6a0e 4ff47a76 mov.w r6, #0x3e8
0x438b6a12 40f211f8 bl #0x43af6a38
0x438b6a16 4643 muls r6, r0, r6
0x438b6a18 94f83c37 ldrb.w r3, [r4, #0x73c]
0x438b6a1c 3bb1 cbz r3, #0x438b6a2e
0x438b6a1e 4ff47a73 mov.w r3, #0x3e8
```
- Taken-only calls/stores: [['0x438b6a12', '40f211f8', 'bl', '#0x43af6a38']]
- Fallthrough-only calls/stores: []

### Test 0x438b6a6e

```
0x438b6a6e d4f84837 ldr.w r3, [r4, #0x748]
0x438b6a72 8b42 cmp r3, r1
0x438b6a74 3ad1 bne #0x438b6aec
0x438b6a76 2b4a ldr r2, [pc, #0xac]
0x438b6a78 c4f83057 str.w r5, [r4, #0x730]
0x438b6a7c 7a44 add r2, pc
0x438b6a7e 37e0 b #0x438b6af0
0x438b6a80 294a ldr r2, [pc, #0xa4]
0x438b6a82 6b01 lsls r3, r5, #5
0x438b6a84 5d1b subs r5, r3, r5
0x438b6a86 7a44 add r2, pc
0x438b6a88 32e0 b #0x438b6af0
0x438b6a8a 284a ldr r2, [pc, #0xa0]
0x438b6a8c 6b01 lsls r3, r5, #5
0x438b6a8e 5d1b subs r5, r3, r5
```

### Test 0x438b6a94

```
0x438b6a94 d4f84827 ldr.w r2, [r4, #0x748]
0x438b6a98 012a cmp r2, #1
0x438b6a9a 13d1 bne #0x438b6ac4
0x438b6a9c d4f83437 ldr.w r3, [r4, #0x734]
0x438b6aa0 591c adds r1, r3, #1
0x438b6aa2 4801 lsls r0, r1, #5
0x438b6aa4 411a subs r1, r0, r1
0x438b6aa6 1a48 ldr r0, [pc, #0x68]
0x438b6aa8 6943 muls r1, r5, r1
0x438b6aaa 8142 cmp r1, r0
0x438b6aac 0ad9 bls #0x438b6ac4
0x438b6aae 5901 lsls r1, r3, #5
0x438b6ab0 cb1a subs r3, r1, r3
0x438b6ab2 05fb03f1 mul r1, r5, r3
0x438b6ab6 174b ldr r3, [pc, #0x5c]
```
- Taken-only calls/stores: []
- Fallthrough-only calls/stores: [['0x438b6aac', '0ad9', 'bls', '#0x438b6ac4'], ['0x438b6aba', 'c4f83037', 'str.w', 'r3, [r4, #0x730]'], ['0x438b6ac2', '1a76', 'strb', 'r2, [r3, #0x18]']]

### Test 0x438b726c

```
0x438b726c d4f84837 ldr.w r3, [r4, #0x748]
0x438b7270 23b9 cbnz r3, #0x438b727c
0x438b7272 7379 ldrb r3, [r6, #5]
0x438b7274 13b9 cbnz r3, #0x438b727c
0x438b7276 2046 mov r0, r4
0x438b7278 07f078fa bl #0x438be76c
0x438b727c 04f59643 add.w r3, r4, #0x4b00
0x438b7280 d3f8bc00 ldr.w r0, [r3, #0xbc]
0x438b7284 15f237fb bl #0x43acc8f6
0x438b7288 0146 mov r1, r0
0x438b728a 10b1 cbz r0, #0x438b7292
0x438b728c 7948 ldr r0, [pc, #0x1e4]
0x438b728e 7844 add r0, pc
0x438b7290 14e0 b #0x438b72bc
0x438b7292 3368 ldr r3, [r6]
```

### Test 0x438b75a4

```
0x438b75a4 d4f84837 ldr.w r3, [r4, #0x748]
0x438b75a8 012b cmp r3, #1
0x438b75aa 02d1 bne #0x438b75b2
0x438b75ac 0220 movs r0, #2
0x438b75ae 30f2f0fc bl #0x43ae7f92
0x438b75b2 2046 mov r0, r4
0x438b75b4 66f213f8 bl #0x43b1d5de
0x438b75b8 04f54450 add.w r0, r4, #0x3100
0x438b75bc 0830 adds r0, #8
0x438b75be 04f12001 add.w r1, r4, #0x20
0x438b75c2 3ff29bf9 bl #0x43af68fc
0x438b75c6 2046 mov r0, r4
0x438b75c8 6ef7c4fc bl #0x43825f54
0x438b75cc 0020 movs r0, #0
0x438b75ce 06b0 add sp, #0x18
```
- Taken-only calls/stores: []
- Fallthrough-only calls/stores: [['0x438b75ae', '30f2f0fc', 'bl', '#0x43ae7f92']]

### Consumer traces
- 0x43ae7f92 thumb type_flag_consumer | calls ['0x438f6864', '0x4355f068'] | resolved indirect candidates []
- 0x43826d58 thumb type_argument_consumer | calls ['0x438f7114', '0x438f7114'] | resolved indirect candidates []
- 0x438be76c thumb zero_flag_consumer | calls ['0x438f7114', '0x4355f0a0', '0x4355f084'] | resolved indirect candidates []
- 0x43ae826e thumb paired_type_consumer | calls ['0x438f6864'] | resolved indirect candidates []
- 0x438f6864 thumb direct | calls ['0x438f6840', '0x4355f590', '0x438f67f0', '0x438f6834', '0x4355f4cc', '0x4355f590', '0x438f67f0', '0x438f6834', '0x4355f4e8', '0x4355f5ac'] | resolved indirect candidates []
- 0x4355f068 thumb candidate | calls [] | resolved indirect candidates []
- 0x438f7114 thumb direct | calls ['0x439b3ffc', '0x439b35fc', '0x438f7050', '0x438f7050'] | resolved indirect candidates []
- 0x4355f0a0 thumb direct | calls [] | resolved indirect candidates []
- 0x4355f084 thumb direct | calls [] | resolved indirect candidates []
- 0x438f6840 thumb direct | calls [] | resolved indirect candidates []
- 0x4355f590 thumb direct | calls [] | resolved indirect candidates []
- 0x438f67f0 thumb direct | calls ['0x439b3ffc', '0x4355f504'] | resolved indirect candidates []
- 0x438f6834 thumb direct | calls [] | resolved indirect candidates []
- 0x4355f4cc thumb direct | calls [] | resolved indirect candidates []
- 0x4355f4e8 thumb direct | calls [] | resolved indirect candidates []
- 0x4355f5ac thumb direct | calls [] | resolved indirect candidates []
- 0x439b3ffc arm direct | calls [] | resolved indirect candidates []
- 0x439b35fc thumb direct | calls ['0x439b544c', '0x439b5464', '0x439b04c8', '0x439aea58'] | resolved indirect candidates []
- 0x438f7050 thumb direct | calls ['0x4355f590', '0x438f7000', '0x439b3918', '0x438f7044', '0x4355f4cc', '0x4355f590', '0x438f7000', '0x438f7044', '0x4355f4e8', '0x4355f5ac'] | resolved indirect candidates []

## A7

### Object-relative field inventory
- 0x760: 19
- 0x730: 52
- 0x4d0: 31
- 0x734: 13
- 0x748: 15
- 0x7e8: 5
- 0x78c: 18

### Ranked candidates (537)
- 0x437b88dc score 6.8333 offsets ['0x63c', '0x644']
- 0x4382e6b2 score 6.0 offsets ['0x414', '0x300']
- 0x4382e5de score 6.0 offsets ['0x414', '0x300']
- 0x43b1cf40 score 5.8333 offsets ['0x104', '0xf4']
- 0x43ae7956 score 5.8333 offsets ['0x230', '0x610']
- 0x43ab9f36 score 5.8333 offsets ['0x3f0', '0x3f4']
- 0x439560fe score 5.8333 offsets ['0x980', '0x984']
- 0x437b1138 score 5.8333 offsets ['0x4f8', '0x22c']
- 0x437b110e score 5.8333 offsets ['0x4f8', '0x500']
- 0x437b10e6 score 5.8333 offsets ['0x4f8', '0x4fc']
- 0x43a6c90c score 5.5 offsets ['0x46c', '0x49c']
- 0x438aedc6 score 5.5 offsets ['0x2fc', '0x300']
- 0x438317d6 score 5.5 offsets ['0x2fc', '0x300']
- 0x438316ba score 5.5 offsets ['0x24c', '0x248']
- 0x4382eda0 score 5.5 offsets ['0x64c', '0x2ac']
- 0x4382a6f8 score 5.5 offsets ['0x2fc', '0x300']
- 0x437a7860 score 5.5 offsets ['0x2fc', '0x300']
- 0x43899348 score 4.5 offsets ['0x5f8', None]
- 0x43ad4e98 score 2.0 offsets ['0x294', None]
- 0x43ab990c score 2.0 offsets ['0x294', None]
- 0x438af9b6 score 2.0 offsets ['0x294', None]
- 0x438af73c score 2.0 offsets ['0x294', None]
- 0x438ae864 score 2.0 offsets ['0x294', None]
- 0x4382ed98 score 2.0 offsets ['0x294', None]
- 0x4382b9d8 score 2.0 offsets ['0x5ac', None]
- 0x43abc9e8 score 1.8333 offsets ['0x120', None]
- 0x437b85d4 score 1.8333 offsets ['0x4f8', None]
- 0x437ac242 score 1.8333 offsets ['0x4f8', None]
- 0x437ac082 score 1.8333 offsets ['0x4f8', None]
- 0x437aa53a score 1.8333 offsets ['0x4f8', None]
- 0x437aa4e0 score 1.8333 offsets ['0x48c', None]
- 0x437a9482 score 1.8333 offsets ['0x244', None]
- 0x437a92cc score 1.8333 offsets ['0x3f0', None]
- 0x437a3c3c score 1.8333 offsets ['0x4fc', None]
- 0x43787544 score 1.8333 offsets ['0xe48', None]
- 0x43591890 score 1.8333 offsets ['0x588', None]
- 0x43abb39a score 1.6667 offsets ['0x348', None]
- 0x43aba06c score 1.6667 offsets ['0x384', None]
- 0x439248be score 1.6667 offsets ['0x114', None]
- 0x43924758 score 1.6667 offsets ['0x114', None]
- 0x43921172 score 1.6667 offsets ['0x114', None]
- 0x4391fd16 score 1.6667 offsets ['0x114', None]
- 0x4391fad2 score 1.6667 offsets ['0x114', None]
- 0x4391d812 score 1.6667 offsets ['0x114', None]
- 0x4391d30e score 1.6667 offsets ['0x114', None]
- 0x4391d15e score 1.6667 offsets ['0x114', None]
- 0x4391cfb0 score 1.6667 offsets ['0x114', None]
- 0x438f68cc score 1.6667 offsets ['0x304', None]
- 0x43894b1a score 1.6667 offsets ['0x230', None]
- 0x43831dd0 score 1.6667 offsets ['0x4f8', None]
