# Probe 103 — Shutter type propagation

Based on Probe 102 commit ac58fa4db5408c342701691011cb3b39840169db. Read-only static analysis. Caller entry points and displacement matches are candidates. Return scenarios model only a bounded subset of instructions and end at subsequent calls. Unknown branches fork. Field matches do not establish receiver identity.

## A7S

- Diagnostic: 'SET Silent Shutter Type: %d\n'
- Configuration: {'object': '0x43ea3108', 'field': '0x43ea3182', 'cell': '0x4402be04', 'got': '0x44024540', 'lookup': [0, 2], 'pointer_refs': ['0x43ff927c', '0x4402be04']}
- Resolved writer candidates: []
- First direct consumer calls: ['0x4374e22c', '0x43827cec']

### Call 0x437b6f74
- Entry candidates: []

```
0x437b6f54 f5f56efe bl #0x435acc34
0x437b6f58 c14b ldr r3, [pc, #0x304]
0x437b6f5a 0122 movs r2, #1
0x437b6f5c 7b44 add r3, pc
0x437b6f5e 1a70 strb r2, [r3]
0x437b6f60 dff80093 ldr.w sb, [pc, #0x300]
0x437b6f64 0021 movs r1, #0
0x437b6f66 c04f ldr r7, [pc, #0x300]
0x437b6f68 f944 add sb, pc
0x437b6f6a 7f44 add r7, pc
0x437b6f6c d9f80030 ldr.w r3, [sb]
0x437b6f70 d3f85002 ldr.w r0, [r3, #0x250]
```

Return 0 (1 paths)
- ['store', ['0x437b6f7e', 'c7f8e807', 'str.w', 'r0, [r7, #0x7e8]'], 0]
- ['next_call', ['0x437b6f84', '97f752f9', 'bl', '#0x4374e22c'], {}]

Return 2 (1 paths)
- ['store', ['0x437b6f7e', 'c7f8e807', 'str.w', 'r0, [r7, #0x7e8]'], 2]
- ['next_call', ['0x437b6f84', '97f752f9', 'bl', '#0x4374e22c'], {}]

### Call 0x43813e94
- Entry candidates: ['0x43813d90']

```
0x43813e6e 04f13403 add.w r3, r4, #0x34
0x43813e72 2046 mov r0, r4
0x43813e74 0093 str r3, [sp]
0x43813e76 04f12201 add.w r1, r4, #0x22
0x43813e7a 04f13803 add.w r3, r4, #0x38
0x43813e7e 04f12c02 add.w r2, r4, #0x2c
0x43813e82 0193 str r3, [sp, #4]
0x43813e84 04f12803 add.w r3, r4, #0x28
0x43813e88 13f0f6f9 bl #0x43827278
0x43813e8c 2b68 ldr r3, [r5]
0x43813e8e 2146 mov r1, r4
0x43813e90 d3f85002 ldr.w r0, [r3, #0x250]
```

Return 0 (1 paths)
- ['compare', ['0x43813e98', '0228', 'cmp', 'r0, #2'], 0, 2]
- ['store', ['0x43813e9a', 'c4f88c07', 'str.w', 'r0, [r4, #0x78c]'], 0]
- ['branch_taken', ['0x43813e9e', '02d1', 'bne', '#0x43813ea6']]
- ['store', ['0x43813eb0', '84f8d424', 'strb.w', 'r2, [r4, #0x4d4]'], None]
- ['store', ['0x43813eb8', '84f8d534', 'strb.w', 'r3, [r4, #0x4d5]'], None]
- ['next_call', ['0x43813ebc', '13f016ff', 'bl', '#0x43827cec'], {}]

Return 2 (1 paths)
- ['compare', ['0x43813e98', '0228', 'cmp', 'r0, #2'], 2, 2]
- ['store', ['0x43813e9a', 'c4f88c07', 'str.w', 'r0, [r4, #0x78c]'], 2]
- ['store', ['0x43813ea2', 'c4f84837', 'str.w', 'r3, [r4, #0x748]'], 1]
- ['store', ['0x43813eb0', '84f8d424', 'strb.w', 'r2, [r4, #0x4d4]'], None]
- ['store', ['0x43813eb8', '84f8d534', 'strb.w', 'r3, [r4, #0x4d5]'], None]
- ['next_call', ['0x43813ebc', '13f016ff', 'bl', '#0x43827cec'], {}]

### Field displacement inventory
- 0x250: 131
- 0x748: 54
- 0x7e8: 23
- 0x7a: 458
- 0x78c: 46

## A7

- Ranked A7 caller candidates: 25

### Call 0x43abdb40
- Target: 0x43794b08 | input offset: 0xd8 | heuristic score: 4

```
0x43abdb12 e38b ldrh r3, [r4, #0x1e]
0x43abdb14 42f21d01 movw r1, #0x201d
0x43abdb18 d5f8d800 ldr.w r0, [r5, #0xd8]
0x43abdb1c 43ea0242 orr.w r2, r3, r2, lsl #16
0x43abdb20 d6f4f2ff bl #0x43794b08
0x43abdb24 42f21e01 movw r1, #0x201e
0x43abdb28 94f82220 ldrb.w r2, [r4, #0x22]
0x43abdb2c d5f8d800 ldr.w r0, [r5, #0xd8]
0x43abdb30 d6f4eaff bl #0x43794b08
0x43abdb34 42f22101 movw r1, #0x2021
0x43abdb38 94f82d20 ldrb.w r2, [r4, #0x2d]
0x43abdb3c d5f8d800 ldr.w r0, [r5, #0xd8]
```

Return 0 (1 paths)
- ['next_call', ['0x43abdb44', '78f4e4fe', 'bl', '#0x43736910'], {'r0': 0}]

Return 2 (1 paths)
- ['next_call', ['0x43abdb44', '78f4e4fe', 'bl', '#0x43736910'], {'r0': 2}]

### Call 0x43608b6c
- Target: 0x43a438a6 | input offset: 0xd8 | heuristic score: 4

```
0x43608b42 84f8c033 strb.w r3, [r4, #0x3c0]
0x43608b46 d4f81421 ldr.w r2, [r4, #0x114]
0x43608b4a 84f88554 strb.w r5, [r4, #0x485]
0x43608b4e 3cf093f7 bl #0x43a45a78
0x43608b52 06f15000 add.w r0, r6, #0x50
0x43608b56 3cf0aaf6 bl #0x43a458ae
0x43608b5a 04f5e643 add.w r3, r4, #0x7300
0x43608b5e 7561 str r5, [r6, #0x14]
0x43608b60 b561 str r5, [r6, #0x18]
0x43608b62 f561 str r5, [r6, #0x1c]
0x43608b64 84f8ac53 strb.w r5, [r4, #0x3ac]
0x43608b68 d3f8d800 ldr.w r0, [r3, #0xd8]
```

Return 0 (1 paths)
- ['branch_taken', ['0x43608b70', '60b1', 'cbz', 'r0, #0x43608b8c']]
- ['next_call', ['0x43608b90', '3cf018f3', 'bl', '#0x43a451c4'], {}]

Return 2 (2 paths)
- ['compare', ['0x43608b74', '0228', 'cmp', 'r0, #2'], None, 2]
- ['next_call', ['0x43608b88', '3ef00bf4', 'bl', '#0x43a473a2'], {}]
- ['compare', ['0x43608b74', '0228', 'cmp', 'r0, #2'], None, 2]
- ['next_call', ['0x43608b88', '3ef00bf4', 'bl', '#0x43a473a2'], {}]

### Call 0x43b042a0
- Target: 0x43a0b420 | input offset: 0x3d8 | heuristic score: 3

```
0x43b0427e 0436 adds r6, #4
0x43b04280 062f cmp r7, #6
0x43b04282 f3d1 bne #0x43b0426c
0x43b04284 1221 movs r1, #0x12
0x43b04286 0122 movs r2, #1
0x43b04288 d4f8d403 ldr.w r0, [r4, #0x3d4]
0x43b0428c 04f10c06 add.w r6, r4, #0xc
0x43b04290 07f7c6f8 bl #0x43a0b420
0x43b04294 1221 movs r1, #0x12
0x43b04296 0122 movs r2, #1
0x43b04298 c4f8d403 str.w r0, [r4, #0x3d4]
0x43b0429c d4f8d803 ldr.w r0, [r4, #0x3d8]
```

Return 0 (1 paths)
- ['store', ['0x43b042a8', 'c4f8d803', 'str.w', 'r0, [r4, #0x3d8]'], 0]
- ['next_call', ['0x43b042ae', '07f7b7f8', 'bl', '#0x43a0b420'], {'r2': 1, 'r1': 18}]

Return 2 (1 paths)
- ['store', ['0x43b042a8', 'c4f8d803', 'str.w', 'r0, [r4, #0x3d8]'], 2]
- ['next_call', ['0x43b042ae', '07f7b7f8', 'bl', '#0x43a0b420'], {'r2': 1, 'r1': 18}]

### Call 0x439b1754
- Target: 0x43a0b420 | input offset: 0xa8 | heuristic score: 3

```
0x439b1730 07f52670 add.w r0, r7, #0x298
0x439b1734 59f074fe bl #0x43a0b420
0x439b1738 d5f8a420 ldr.w r2, [r5, #0xa4]
0x439b173c d5f8a030 ldr.w r3, [r5, #0xa0]
0x439b1740 1021 movs r1, #0x10
0x439b1742 c4f82480 str.w r8, [r4, #0x24]
0x439b1746 d318 adds r3, r2, r3
0x439b1748 3246 mov r2, r6
0x439b174a a362 str r3, [r4, #0x28]
0x439b174c 4646 mov r6, r8
0x439b174e 2062 str r0, [r4, #0x20]
0x439b1750 d5f8a800 ldr.w r0, [r5, #0xa8]
```

Return 0 (2 paths)
- ['store', ['0x439b1758', 'c4f87002', 'str.w', 'r0, [r4, #0x270]'], 0]
- ['compare', ['0x439b1784', '9e42', 'cmp', 'r6, r3'], None, None]
- ['next_call', ['0x439b1794', '59f044fe', 'bl', '#0x43a0b420'], {'r1': 16, 'r2': 1}]
- ['store', ['0x439b1758', 'c4f87002', 'str.w', 'r0, [r4, #0x270]'], 0]
- ['compare', ['0x439b1784', '9e42', 'cmp', 'r6, r3'], None, None]
- ['next_call', ['0x439b176e', '59f057fe', 'bl', '#0x43a0b420'], {'r1': 16, 'r2': 1}]

Return 2 (2 paths)
- ['store', ['0x439b1758', 'c4f87002', 'str.w', 'r0, [r4, #0x270]'], 2]
- ['compare', ['0x439b1784', '9e42', 'cmp', 'r6, r3'], None, None]
- ['next_call', ['0x439b1794', '59f044fe', 'bl', '#0x43a0b420'], {'r1': 16, 'r2': 1}]
- ['store', ['0x439b1758', 'c4f87002', 'str.w', 'r0, [r4, #0x270]'], 2]
- ['compare', ['0x439b1784', '9e42', 'cmp', 'r6, r3'], None, None]
- ['next_call', ['0x439b176e', '59f057fe', 'bl', '#0x43a0b420'], {'r1': 16, 'r2': 1}]

### Call 0x4392dff6
- Target: 0x43b1fecc | input offset: 0xec | heuristic score: 3

```
0x4392dfcc 6a88 ldrh r2, [r5, #2]
0x4392dfce f358 ldr r3, [r6, r3]
0x4392dfd0 0efb023e mla lr, lr, r2, r3
0x4392dfd4 bee80f00 ldm.w lr!, {r0, r1, r2, r3}
0x4392dfd8 ace80f00 stm.w ip!, {r0, r1, r2, r3}
0x4392dfdc 0523 movs r3, #5
0x4392dfde 9ee80700 ldm.w lr, {r0, r1, r2}
0x4392dfe2 c4f8f431 str.w r3, [r4, #0x1f4]
0x4392dfe6 8ce80700 stm.w ip, {r0, r1, r2}
0x4392dfea c4f8fc31 str.w r3, [r4, #0x1fc]
0x4392dfee d5f83411 ldr.w r1, [r5, #0x134]
0x4392dff2 d5f8ec00 ldr.w r0, [r5, #0xec]
```

Return 0 (1 paths)
- ['store', ['0x4392dffe', 'c4f80002', 'str.w', 'r0, [r4, #0x200]'], 0]
- ['next_call', ['0x4392e004', 'f1f135fe', 'bl', '#0x43b1fc72'], {}]

Return 2 (1 paths)
- ['store', ['0x4392dffe', 'c4f80002', 'str.w', 'r0, [r4, #0x200]'], 2]
- ['next_call', ['0x4392e004', 'f1f135fe', 'bl', '#0x43b1fc72'], {}]

### Call 0x4392de80
- Target: 0x43b1fecc | input offset: 0xec | heuristic score: 3

```
0x4392de56 6a88 ldrh r2, [r5, #2]
0x4392de58 fb58 ldr r3, [r7, r3]
0x4392de5a 0cfb023c mla ip, ip, r2, r3
0x4392de5e bce80f00 ldm.w ip!, {r0, r1, r2, r3}
0x4392de62 aee80f00 stm.w lr!, {r0, r1, r2, r3}
0x4392de66 0223 movs r3, #2
0x4392de68 9ce80700 ldm.w ip, {r0, r1, r2}
0x4392de6c c4f8f081 str.w r8, [r4, #0x1f0]
0x4392de70 8ee80700 stm.w lr, {r0, r1, r2}
0x4392de74 c4f8fc31 str.w r3, [r4, #0x1fc]
0x4392de78 d5f83411 ldr.w r1, [r5, #0x134]
0x4392de7c d5f8ec00 ldr.w r0, [r5, #0xec]
```

Return 0 (1 paths)
- ['store', ['0x4392de88', 'c4f80002', 'str.w', 'r0, [r4, #0x200]'], 0]
- ['next_call', ['0x4392de8e', 'f1f1f0fe', 'bl', '#0x43b1fc72'], {}]

Return 2 (1 paths)
- ['store', ['0x4392de88', 'c4f80002', 'str.w', 'r0, [r4, #0x200]'], 2]
- ['next_call', ['0x4392de8e', 'f1f1f0fe', 'bl', '#0x43b1fc72'], {}]

### Call 0x4392dd46
- Target: 0x43b1fecc | input offset: 0xec | heuristic score: 3

```
0x4392dd1c 6a88 ldrh r2, [r5, #2]
0x4392dd1e fb58 ldr r3, [r7, r3]
0x4392dd20 0cfb023c mla ip, ip, r2, r3
0x4392dd24 bce80f00 ldm.w ip!, {r0, r1, r2, r3}
0x4392dd28 aee80f00 stm.w lr!, {r0, r1, r2, r3}
0x4392dd2c 0323 movs r3, #3
0x4392dd2e 9ce80700 ldm.w ip, {r0, r1, r2}
0x4392dd32 c4f8f081 str.w r8, [r4, #0x1f0]
0x4392dd36 8ee80700 stm.w lr, {r0, r1, r2}
0x4392dd3a c4f8fc31 str.w r3, [r4, #0x1fc]
0x4392dd3e d5f83411 ldr.w r1, [r5, #0x134]
0x4392dd42 d5f8ec00 ldr.w r0, [r5, #0xec]
```

Return 0 (1 paths)
- ['store', ['0x4392dd4e', 'c4f80002', 'str.w', 'r0, [r4, #0x200]'], 0]
- ['next_call', ['0x4392dd54', 'f1f18dff', 'bl', '#0x43b1fc72'], {}]

Return 2 (1 paths)
- ['store', ['0x4392dd4e', 'c4f80002', 'str.w', 'r0, [r4, #0x200]'], 2]
- ['next_call', ['0x4392dd54', 'f1f18dff', 'bl', '#0x43b1fc72'], {}]

### Call 0x4392dc08
- Target: 0x43b1fecc | input offset: 0xec | heuristic score: 3

```
0x4392dbe2 84f8bb30 strb.w r3, [r4, #0xbb]
0x4392dbe6 2d4b ldr r3, [pc, #0xb4]
0x4392dbe8 6a88 ldrh r2, [r5, #2]
0x4392dbea f358 ldr r3, [r6, r3]
0x4392dbec 0efb023e mla lr, lr, r2, r3
0x4392dbf0 bee80f00 ldm.w lr!, {r0, r1, r2, r3}
0x4392dbf4 0fc7 stm r7!, {r0, r1, r2, r3}
0x4392dbf6 9ee80700 ldm.w lr, {r0, r1, r2}
0x4392dbfa 87e80700 stm.w r7, {r0, r1, r2}
0x4392dbfe 0027 movs r7, #0
0x4392dc00 d5f83411 ldr.w r1, [r5, #0x134]
0x4392dc04 d5f8ec00 ldr.w r0, [r5, #0xec]
```

Return 0 (1 paths)
- ['store', ['0x4392dc10', 'c4f80002', 'str.w', 'r0, [r4, #0x200]'], 0]
- ['next_call', ['0x4392dc16', 'f2f12cf8', 'bl', '#0x43b1fc72'], {}]

Return 2 (1 paths)
- ['store', ['0x4392dc10', 'c4f80002', 'str.w', 'r0, [r4, #0x200]'], 2]
- ['next_call', ['0x4392dc16', 'f2f12cf8', 'bl', '#0x43b1fc72'], {}]

### Call 0x4392d926
- Target: 0x43b1fecc | input offset: 0xec | heuristic score: 3

```
0x4392d8fc 04f5f67e add.w lr, r4, #0x1ec
0x4392d900 84f8b130 strb.w r3, [r4, #0xb1]
0x4392d904 314b ldr r3, [pc, #0xc4]
0x4392d906 6a88 ldrh r2, [r5, #2]
0x4392d908 fb58 ldr r3, [r7, r3]
0x4392d90a 0cfb023c mla ip, ip, r2, r3
0x4392d90e bce80f00 ldm.w ip!, {r0, r1, r2, r3}
0x4392d912 aee80f00 stm.w lr!, {r0, r1, r2, r3}
0x4392d916 9ce80700 ldm.w ip, {r0, r1, r2}
0x4392d91a 8ee80700 stm.w lr, {r0, r1, r2}
0x4392d91e d5f83411 ldr.w r1, [r5, #0x134]
0x4392d922 d5f8ec00 ldr.w r0, [r5, #0xec]
```

Return 0 (1 paths)
- ['store', ['0x4392d92e', 'c4f80002', 'str.w', 'r0, [r4, #0x200]'], 0]
- ['next_call', ['0x4392d934', 'f2f19df9', 'bl', '#0x43b1fc72'], {}]

Return 2 (1 paths)
- ['store', ['0x4392d92e', 'c4f80002', 'str.w', 'r0, [r4, #0x200]'], 2]
- ['next_call', ['0x4392d934', 'f2f19df9', 'bl', '#0x43b1fc72'], {}]

### Call 0x4390aa66
- Target: 0x43b16b1e | input offset: 0x124 | heuristic score: 3

```
0x4390aa46 0293 str r3, [sp, #8]
0x4390aa48 4b46 mov r3, sb
0x4390aa4a 02f0d1fc bl #0x4390d3f0
0x4390aa4e 0ee0 b #0x4390aa6e
0x4390aa50 0622 movs r2, #6
0x4390aa52 d6f81c01 ldr.w r0, [r6, #0x11c]
0x4390aa56 0cf262f8 bl #0x43b16b1e
0x4390aa5a 0121 movs r1, #1
0x4390aa5c 0622 movs r2, #6
0x4390aa5e 0446 mov r4, r0
0x4390aa60 a590 str r0, [sp, #0x294]
0x4390aa62 d6f82401 ldr.w r0, [r6, #0x124]
```

Return 0 (2 paths)
- ['store', ['0x4390aa6c', 'a590', 'str', 'r0, [sp, #0x294]'], None]
- ['compare', ['0x4390aa70', '002c', 'cmp', 'r4, #0'], None, 0]
- ['next_call', ['0x4390aa78', 'fef706fd', 'bl', '#0x43909488'], {}]
- ['store', ['0x4390aa6c', 'a590', 'str', 'r0, [sp, #0x294]'], None]
- ['compare', ['0x4390aa70', '002c', 'cmp', 'r4, #0'], None, 0]

Return 2 (2 paths)
- ['store', ['0x4390aa6c', 'a590', 'str', 'r0, [sp, #0x294]'], None]
- ['compare', ['0x4390aa70', '002c', 'cmp', 'r4, #0'], None, 0]
- ['next_call', ['0x4390aa78', 'fef706fd', 'bl', '#0x43909488'], {}]
- ['store', ['0x4390aa6c', 'a590', 'str', 'r0, [sp, #0x294]'], None]
- ['compare', ['0x4390aa70', '002c', 'cmp', 'r4, #0'], None, 0]

### Call 0x4390aa56
- Target: 0x43b16b1e | input offset: 0x11c | heuristic score: 3

```
0x4390aa34 549b ldr r3, [sp, #0x150]
0x4390aa36 c020 movs r0, #0xc0
0x4390aa38 2146 mov r1, r4
0x4390aa3a 4ff4a062 mov.w r2, #0x500
0x4390aa3e 8de81800 stm.w sp, {r3, r4}
0x4390aa42 40f24b13 movw r3, #0x14b
0x4390aa46 0293 str r3, [sp, #8]
0x4390aa48 4b46 mov r3, sb
0x4390aa4a 02f0d1fc bl #0x4390d3f0
0x4390aa4e 0ee0 b #0x4390aa6e
0x4390aa50 0622 movs r2, #6
0x4390aa52 d6f81c01 ldr.w r0, [r6, #0x11c]
```

Return 0 (1 paths)
- ['store', ['0x4390aa60', 'a590', 'str', 'r0, [sp, #0x294]'], 0]
- ['next_call', ['0x4390aa66', '0cf25af8', 'bl', '#0x43b16b1e'], {'r1': 1, 'r2': 6}]

Return 2 (1 paths)
- ['store', ['0x4390aa60', 'a590', 'str', 'r0, [sp, #0x294]'], 2]
- ['next_call', ['0x4390aa66', '0cf25af8', 'bl', '#0x43b16b1e'], {'r1': 1, 'r2': 6}]

### Call 0x4389ddc2
- Target: 0x43ab81b8 | input offset: 0x398 | heuristic score: 3

```
0x4389dda0 244d ldr r5, [pc, #0x90]
0x4389dda2 7d44 add r5, pc
0x4389dda4 0446 mov r4, r0
0x4389dda6 16f2d1fc bl #0x43ab474c
0x4389ddaa 04f59a43 add.w r3, r4, #0x4d00
0x4389ddae d86e ldr r0, [r3, #0x6c]
0x4389ddb0 10b1 cbz r0, #0x4389ddb8
0x4389ddb2 0121 movs r1, #1
0x4389ddb4 16f270fb bl #0x43ab4498
0x4389ddb8 2046 mov r0, r4
0x4389ddba 66f7bbff bl #0x43804d34
0x4389ddbe d4f89803 ldr.w r0, [r4, #0x398]
```

Return 0 (1 paths)
- ['store', ['0x4389ddca', 'c4f87c05', 'str.w', 'r0, [r4, #0x57c]'], 0]
- ['next_call', ['0x4389ddd0', '28f2a8f9', 'bl', '#0x43ac6124'], {'r1': 4, 'r2': 2}]

Return 2 (1 paths)
- ['store', ['0x4389ddca', 'c4f87c05', 'str.w', 'r0, [r4, #0x57c]'], 2]
- ['next_call', ['0x4389ddd0', '28f2a8f9', 'bl', '#0x43ac6124'], {'r1': 4, 'r2': 2}]

### Field displacement inventory
- 0x250: 124
- 0x748: 26
- 0x7e8: 25
- 0x7a: 540
- 0x78c: 37
