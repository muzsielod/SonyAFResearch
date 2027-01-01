# Probe 101 — Exposure selector and callers

Static Thumb analysis of hash-verified images. Only direct branch destinations are exact instruction matches. Virtual slots, nearby diagnostics, GOT loads and linear register tracking need independent validation. No runtime mode is inferred.
The scan covers BL and B.W, plus selected LDR to BLX sequences. It can miss aliases, indirect writers, other instruction sets and paths across calls. JSON includes up to 300 ranked calls and 100 contexts.

## A7

Selector at R1 + 0x7 | configuration source 0x43d4e9b0

| Selector | Target | Same target | Stores in bounded trace |
|---|---|---|---|
| 0 | 0x436c5994 | [] | 17 |
| 1 | 0x436c59a4 | [] | 17 |
| 2 | 0x436c59e4 | [] | 19 |
| 3 | 0x436c5a4e | [] | 17 |
| 4 | 0x436c5a82 | [] | 17 |

### Selector 2 entry

```
0x436c59e4 a378 ldrb r3, [r4, #2]
0x436c59e6 4ff4c661 mov.w r1, #0x630
0x436c59ea 43f00403 orr r3, r3, #4
0x436c59ee a370 strb r3, [r4, #2]
0x436c59f0 a378 ldrb r3, [r4, #2]
0x436c59f2 6ff38613 bfc r3, #6, #1
0x436c59f6 a370 strb r3, [r4, #2]
0x436c59f8 a378 ldrb r3, [r4, #2]
0x436c59fa 43f01003 orr r3, r3, #0x10
0x436c59fe a370 strb r3, [r4, #2]
0x436c5a00 bb78 ldrb r3, [r7, #2]
0x436c5a02 6ff3c303 bfc r3, #3, #1
0x436c5a06 bb70 strb r3, [r7, #2]
0x436c5a08 6c4b ldr r3, [pc, #0x1b0]
0x436c5a0a 99f80620 ldrb.w r2, [sb, #6]
0x436c5a0e f358 ldr r3, [r6, r3]
0x436c5a10 9a70 strb r2, [r3, #2]
0x436c5a12 6b4b ldr r3, [pc, #0x1ac]
0x436c5a14 99f81240 ldrb.w r4, [sb, #0x12]
0x436c5a18 f358 ldr r3, [r6, r3]
0x436c5a1a 9c70 strb r4, [r3, #2]
0x436c5a1c 43f25433 movw r3, #0x3354
```

### Virtual address points
- {'candidate': '0x43f4b858', 'references': ['0x43f9f3bc'], 'offsets': [40]}
- {'candidate': '0x43f4b860', 'references': [], 'offsets': [32]}
- {'candidate': '0x43f4b868', 'references': [], 'offsets': [24]}

### References
- 0x436c57a4 table_delta_0x43f4b858 [['indexed_load', ['0x436c57ac', 'f358', 'ldr', 'r3, [r6, r3]']], ['adjust', ['0x436c57ae', '0833', 'adds', 'r3, #8']], ['pointer_store', ['0x436c57b0', '2360', 'str', 'r3, [r4]']], ['argument', ['0x436c57b2', 'def30dfc', 'bl', '#0x43aa3fd0']]]
- 0x436c58bc config_delta [['indexed_load', ['0x436c58c4', 'f358', 'ldr', 'r3, [r6, r3]']], ['read', ['0x436c58cc', '93f82d20', 'ldrb.w', 'r2, [r3, #0x2d]']], ['read', ['0x436c58d6', '93f82e20', 'ldrb.w', 'r2, [r3, #0x2e]']], ['read', ['0x436c58da', '93f82f30', 'ldrb.w', 'r3, [r3, #0x2f]']]]
- 0x436c5f54 config_delta [['indexed_load', ['0x436c5f58', 'f358', 'ldr', 'r3, [r6, r3]']], ['read', ['0x436c5f5a', '93f84020', 'ldrb.w', 'r2, [r3, #0x40]']], ['read', ['0x436c5f62', '93f84130', 'ldrb.w', 'r3, [r3, #0x41]']]]
- 0x436c637c config_delta [['indexed_load', ['0x436c637e', '5b58', 'ldr', 'r3, [r3, r1]']], ['read', ['0x436c6380', '1b7d', 'ldrb', 'r3, [r3, #0x14]']]]
- 0x436c6662 config_delta [['indexed_load', ['0x436c6668', '9a58', 'ldr', 'r2, [r3, r2]']], ['read', ['0x436c666a', '1478', 'ldrb', 'r4, [r2]']], ['read', ['0x436c667c', '5178', 'ldrb', 'r1, [r2, #1]']], ['read', ['0x436c6688', '9178', 'ldrb', 'r1, [r2, #2]']], ['read', ['0x436c6694', 'd478', 'ldrb', 'r4, [r2, #3]']], ['read', ['0x436c66a6', '1179', 'ldrb', 'r1, [r2, #4]']]]

### Caller candidates

Direct branches 1 | virtual candidates 920

- 0x436c68d6 target 0x436c6660 | stores [] | nearby silent references []
- 0x43569390 slot 0x20 | stores [['0x4356934e', '0193', 'str', 'r3, [sp, #4]']] | nearby silent references []
- 0x4356deda slot 0x20 | stores [['0x4356de7e', '0295', 'str', 'r5, [sp, #8]']] | nearby silent references []
- 0x4357489c slot 0x20 | stores [['0x4357488c', '0490', 'str', 'r0, [sp, #0x10]']] | nearby silent references []
- 0x43574a34 slot 0x20 | stores [['0x43574a24', '0490', 'str', 'r0, [sp, #0x10]']] | nearby silent references []
- 0x43574bc8 slot 0x20 | stores [['0x43574bb8', '0490', 'str', 'r0, [sp, #0x10]']] | nearby silent references []
- 0x43575878 slot 0x20 | stores [['0x43575868', '0490', 'str', 'r0, [sp, #0x10]']] | nearby silent references []
- 0x43575a46 slot 0x20 | stores [['0x43575a3a', '4693', 'str', 'r3, [sp, #0x118]']] | nearby silent references []
- 0x4357766a slot 0x20 | stores [['0x4357765a', '4693', 'str', 'r3, [sp, #0x118]']] | nearby silent references []
- 0x435796e6 slot 0x20 | stores [['0x435796da', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x4357971e slot 0x20 | stores [['0x43579712', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43588792 slot 0x20 | stores [['0x43588786', '2893', 'str', 'r3, [sp, #0xa0]']] | nearby silent references []
- 0x43588a8e slot 0x20 | stores [['0x43588a82', '2893', 'str', 'r3, [sp, #0xa0]']] | nearby silent references []
- 0x435890b4 slot 0x20 | stores [['0x43589072', '0193', 'str', 'r3, [sp, #4]']] | nearby silent references []
- 0x4358948c slot 0x20 | stores [['0x43589478', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43589778 slot 0x20 | stores [['0x43589764', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x4358c1f6 slot 0x20 | stores [['0x4358c1ea', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x4358c992 slot 0x20 | stores [['0x4358c986', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43667f28 slot 0x18 | stores [['0x43667ee2', '0894', 'str', 'r4, [sp, #0x20]']] | nearby silent references []
- 0x43898c92 slot 0x20 | stores [['0x43898c74', '84f81335', 'strb.w', 'r3, [r4, #0x513]']] | nearby silent references []
- 0x4389958a slot 0x20 | stores [['0x43899540', '84f81335', 'strb.w', 'r3, [r4, #0x513]']] | nearby silent references []
- 0x438fde7e slot 0x20 | stores [['0x438fde60', '0495', 'str', 'r5, [sp, #0x10]']] | nearby silent references []
- 0x438fdf5e slot 0x20 | stores [['0x438fdf4c', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x438fdfca slot 0x20 | stores [['0x438fdfb8', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x438fe036 slot 0x20 | stores [['0x438fe024', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x438fe0a2 slot 0x20 | stores [['0x438fe090', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43a0e214 slot 0x20 | stores [['0x43a0e206', '0290', 'str', 'r0, [sp, #8]']] | nearby silent references []
- 0x43a0e278 slot 0x20 | stores [['0x43a0e26a', '0295', 'str', 'r5, [sp, #8]']] | nearby silent references []
- 0x43a0e3d6 slot 0x20 | stores [['0x43a0e3ca', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43a138a8 slot 0x20 | stores [['0x43a1389c', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43a13ab4 slot 0x20 | stores [['0x43a13a9c', '0294', 'str', 'r4, [sp, #8]']] | nearby silent references []
- 0x43a14736 slot 0x20 | stores [['0x43a1472a', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43a15578 slot 0x20 | stores [['0x43a1556c', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43a15656 slot 0x20 | stores [['0x43a1564a', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43a15884 slot 0x20 | stores [['0x43a15878', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43a15a84 slot 0x20 | stores [['0x43a15a78', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43a15b7c slot 0x20 | stores [['0x43a15b70', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43a15dfa slot 0x20 | stores [['0x43a15dee', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43a15e4e slot 0x20 | stores [['0x43a15e42', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43a16170 slot 0x20 | stores [['0x43a16164', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []

## A7S

Selector at R1 + 0x9 | configuration source 0x43de4910

| Selector | Target | Same target | Stores in bounded trace |
|---|---|---|---|
| 0 | 0x436f424c | [] | 10 |
| 1 | 0x436f425c | [] | 10 |
| 2 | 0x436f42fc | [] | 0 |
| 3 | 0x436f4290 | [] | 10 |
| 4 | 0x436f42c4 | [] | 10 |

### Selector 2 entry

```
0x436f42fc 2d48 ldr r0, [pc, #0xb4]
0x436f42fe 3146 mov r1, r6
0x436f4300 7844 add r0, pc
0x436f4302 02f207ff bl #0x438f7114
0x436f4306 0120 movs r0, #1
0x436f4308 38e0 b #0x436f437c
0x436f437c 04b0 add sp, #0x10
0x436f437e bde8f087 pop.w {r4, r5, r6, r7, r8, sb, sl, pc}
```

### Virtual address points
- {'candidate': '0x43fce048', 'references': ['0x4402ac80'], 'offsets': [48]}
- {'candidate': '0x43fce050', 'references': [], 'offsets': [40]}
- {'candidate': '0x43fce058', 'references': [], 'offsets': [32]}

### References
- 0x43543f4e config_delta [['indexed_load', ['0x43543f50', 'ef58', 'ldr', 'r7, [r5, r3]']], ['read', ['0x43543f56', '97f84080', 'ldrb.w', 'r8, [r7, #0x40]']], ['read', ['0x43543f66', '97f84110', 'ldrb.w', 'r1, [r7, #0x41]']]]
- 0x436f27b6 table_delta_0x43fce048 [['indexed_load', ['0x436f27be', '9b58', 'ldr', 'r3, [r3, r2]']], ['adjust', ['0x436f27c0', '0833', 'adds', 'r3, #8']], ['pointer_store', ['0x436f27c2', '0360', 'str', 'r3, [r0]']], ['argument', ['0x436f27c8', '00f03cff', 'bl', '#0x436f3644']]]
- 0x436f3fce table_delta_0x43fce048 [['indexed_load', ['0x436f3fda', 'eb58', 'ldr', 'r3, [r5, r3]']], ['adjust', ['0x436f3fdc', '0833', 'adds', 'r3, #8']], ['pointer_store', ['0x436f3fde', '2360', 'str', 'r3, [r4]']]]
- 0x436f418a config_delta [['indexed_load', ['0x436f4192', 'eb58', 'ldr', 'r3, [r5, r3]']], ['read', ['0x436f419c', '93f82d20', 'ldrb.w', 'r2, [r3, #0x2d]']], ['read', ['0x436f41a0', '93f82e70', 'ldrb.w', 'r7, [r3, #0x2e]']], ['read', ['0x436f41a4', '93f82f30', 'ldrb.w', 'r3, [r3, #0x2f]']]]
- 0x436f4740 config_delta [['indexed_load', ['0x436f4742', '6158', 'ldr', 'r1, [r4, r1]']], ['read', ['0x436f4744', '91f84050', 'ldrb.w', 'r5, [r1, #0x40]']]]
- 0x436f4812 config_delta [['indexed_load', ['0x436f4814', 'f558', 'ldr', 'r5, [r6, r3]']], ['read', ['0x436f4818', '95f84090', 'ldrb.w', 'sb, [r5, #0x40]']], ['read', ['0x436f481c', '95f84110', 'ldrb.w', 'r1, [r5, #0x41]']]]
- 0x436f5144 config_delta [['indexed_load', ['0x436f5146', 'eb58', 'ldr', 'r3, [r5, r3]']], ['read', ['0x436f5148', '93f86030', 'ldrb.w', 'r3, [r3, #0x60]']]]
- 0x436f53cc config_delta [['indexed_load', ['0x436f53ce', '5b58', 'ldr', 'r3, [r3, r1]']], ['read', ['0x436f53d0', '1b7d', 'ldrb', 'r3, [r3, #0x14]']]]
- 0x436f54d2 config_delta [['indexed_load', ['0x436f54d4', '5b58', 'ldr', 'r3, [r3, r1]']], ['read', ['0x436f54d6', '93f83030', 'ldrb.w', 'r3, [r3, #0x30]']]]
- 0x436f5642 config_delta [['indexed_load', ['0x436f5644', '9a58', 'ldr', 'r2, [r3, r2]']], ['read', ['0x436f5646', '1578', 'ldrb', 'r5, [r2]']], ['read', ['0x436f5654', '92f82050', 'ldrb.w', 'r5, [r2, #0x20]']], ['read', ['0x436f5664', 'd578', 'ldrb', 'r5, [r2, #3]']], ['read', ['0x436f5686', '1179', 'ldrb', 'r1, [r2, #4]']], ['read', ['0x436f568c', '5479', 'ldrb', 'r4, [r2, #5]']]]
- 0x4379ec3e silent_pc [['string', '0x43ca4b6b']]

### Caller candidates

Direct branches 1 | virtual candidates 946

- 0x436f5adc target 0x436f5638 | stores [] | nearby silent references []
- 0x43569b30 slot 0x20 | stores [['0x43569af2', '0290', 'str', 'r0, [sp, #8]']] | nearby silent references []
- 0x4356e67a slot 0x20 | stores [['0x4356e622', '0393', 'str', 'r3, [sp, #0xc]']] | nearby silent references []
- 0x4358ab20 slot 0x20 | stores [['0x4358ab08', '0290', 'str', 'r0, [sp, #8]']] | nearby silent references []
- 0x4358ac96 slot 0x20 | stores [['0x4358ac7e', '0290', 'str', 'r0, [sp, #8]']] | nearby silent references []
- 0x4358adf8 slot 0x20 | stores [['0x4358adba', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x4369f702 slot 0x20 | stores [['0x4369f6ec', '0493', 'str', 'r3, [sp, #0x10]']] | nearby silent references []
- 0x43916d2a slot 0x20 | stores [['0x43916d0e', '0594', 'str', 'r4, [sp, #0x14]']] | nearby silent references []
- 0x43a22494 slot 0x20 | stores [['0x43a22486', '0394', 'str', 'r4, [sp, #0xc]']] | nearby silent references []
- 0x43a28d24 slot 0x20 | stores [['0x43a28d12', '0393', 'str', 'r3, [sp, #0xc]']] | nearby silent references []
- 0x43a2b74e slot 0x20 | stores [['0x43a2b740', '0393', 'str', 'r3, [sp, #0xc]']] | nearby silent references []
- 0x43a2b912 slot 0x20 | stores [['0x43a2b8f8', '0390', 'str', 'r0, [sp, #0xc]']] | nearby silent references []
- 0x43a7c1f0 slot 0x20 | stores [['0x43a7c1c2', '0293', 'str', 'r3, [sp, #8]']] | nearby silent references []
- 0x43ae957e slot 0x20 | stores [['0x43ae9570', '0393', 'str', 'r3, [sp, #0xc]']] | nearby silent references []
- 0x43a9a0c6 slot 0x20 | stores [['0x43a9a0c2', '4a72', 'strb', 'r2, [r1, #9]']] | nearby silent references []
- 0x435421de slot 0x30 | stores [] | nearby silent references []
- 0x435424f6 slot 0x30 | stores [] | nearby silent references []
- 0x43560e28 slot 0x20 | stores [] | nearby silent references []
- 0x43562fc6 slot 0x28 | stores [] | nearby silent references []
- 0x435669ee slot 0x20 | stores [] | nearby silent references []
- 0x435694b6 slot 0x20 | stores [] | nearby silent references []
- 0x43569d88 slot 0x20 | stores [] | nearby silent references []
- 0x4356a976 slot 0x20 | stores [] | nearby silent references []
- 0x435735dc slot 0x20 | stores [] | nearby silent references []
- 0x435738a2 slot 0x20 | stores [] | nearby silent references []
- 0x43573c0c slot 0x20 | stores [] | nearby silent references []
- 0x43575514 slot 0x20 | stores [] | nearby silent references []
- 0x435756ac slot 0x20 | stores [] | nearby silent references []
- 0x43575840 slot 0x20 | stores [] | nearby silent references []
- 0x43575954 slot 0x20 | stores [] | nearby silent references []
- 0x43576172 slot 0x20 | stores [] | nearby silent references []
- 0x435764f0 slot 0x20 | stores [] | nearby silent references []
- 0x435766be slot 0x20 | stores [] | nearby silent references []
- 0x4357833e slot 0x20 | stores [] | nearby silent references []
- 0x43578b10 slot 0x20 | stores [] | nearby silent references []
- 0x43579468 slot 0x20 | stores [] | nearby silent references []
- 0x4357a046 slot 0x20 | stores [] | nearby silent references []
- 0x4357a0a6 slot 0x20 | stores [] | nearby silent references []
- 0x4357a1b6 slot 0x20 | stores [] | nearby silent references []
- 0x4357a926 slot 0x20 | stores [] | nearby silent references []
