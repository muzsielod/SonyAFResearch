# Probe 100 — Exposure and configuration records

Read-only static comparison. Record strides of 4 and 6 are hypotheses. Literal matches alone cannot establish GOT use, runtime values, hardware identity or silent-shutter support.
Reference scans cover direct Thumb literal loads and nearby indexed loads. Check base registers and conditional paths in JSON. Missing matches are inconclusive. Virtual address points remain candidates.

## A7

GOT 0x43f9aac0 | source 0x43d4e9b0 | references ['0x43f67e84', '0x43f9f6dc']

| GOT offset | Pointer | Helper sites | Exposure sites | Candidate first record |
|---|---|---|---|---|
| 0x20 | 0x43f98658 | [] | ['0x436c58ee'] | [{'header_words': [3], 'value': 0, 'following_byte': 0}] |
| 0x1d4 | 0x43f9857c | [] | ['0x436c593a'] | [{'header_words': [7], 'value': 0, 'following_byte': 0}] |
| 0x268 | 0x43f985b8 | ['0x436c66e0'] | [] | [{'header_words': [12], 'value': 12, 'following_byte': 0}] |
| 0x524 | 0x43f98678 | [] | ['0x436c5948'] | [{'header_words': [6], 'value': 16, 'following_byte': 0}] |
| 0x838 | 0x43f983b4 | ['0x436c6704'] | [] | [{'header_words': [27], 'value': 2, 'following_byte': 0}] |
| 0xa5c | 0x43f98388 | ['0x436c673c'] | [] | [{'header_words': [31], 'value': 12, 'following_byte': 0}] |
| 0xae8 | 0x43e1a3cc | [] | [] | [{'header_words': [0], 'value': 0, 'following_byte': 0}] |
| 0xe30 | 0x43f983b0 | ['0x436c66d2'] | [] | [{'header_words': [11], 'value': 0, 'following_byte': 0}] |
| 0xfac | 0x43f98608 | ['0x436c6788'] | [] | [{'header_words': [126], 'value': 40, 'following_byte': 0}] |
| 0x1630 | 0x43f98698 | ['0x436c675c'] | [] | [{'header_words': [42], 'value': 0, 'following_byte': 0}] |
| 0x1720 | 0x43f98604 | ['0x436c66b2'] | [] | [{'header_words': [8], 'value': 0, 'following_byte': 0}] |
| 0x2098 | 0x43f985d0 | [] | ['0x436c58f8'] | [{'header_words': [2], 'value': 0, 'following_byte': 0}] |
| 0x2518 | 0x43f68084 | [] | ['0x436c5970'] | [{'header_words': [11], 'value': 0, 'following_byte': 0}] |
| 0x25f8 | 0x43f983a8 | ['0x436c66ec'] | [] | [{'header_words': [14], 'value': 2, 'following_byte': 0}] |
| 0x2770 | 0x43f9862c | ['0x436c6774'] | [] | [{'header_words': [23], 'value': 3, 'following_byte': 0}] |
| 0x28a4 | 0x43f98630 | ['0x436c66cc'] | [] | [{'header_words': [10], 'value': 0, 'following_byte': 0}] |
| 0x298c | 0x43f983c4 | ['0x436c668e'] | [] | [{'header_words': [167], 'value': 88, 'following_byte': 0}] |
| 0x2bcc | 0x43f98598 | ['0x436c6716'] | [] | [{'header_words': [28], 'value': 8, 'following_byte': 0}] |
| 0x3544 | 0x43f985a8 | ['0x436c6682'] | [] | [{'header_words': [165], 'value': 153, 'following_byte': 0}] |
| 0x358c | 0x43f98578 | ['0x436c66f8'] | [] | [{'header_words': [26], 'value': 2, 'following_byte': 0}] |
| 0x386c | 0x43f98664 | ['0x436c6750'] | [] | [{'header_words': [95], 'value': 64, 'following_byte': 0}] |
| 0x3b0c | 0x43f98610 | ['0x436c672a'] | [] | [{'header_words': [30], 'value': 66, 'following_byte': 0}] |
| 0x4190 | 0x43f985f0 | [] | ['0x436c5902'] | [{'header_words': [5], 'value': 0, 'following_byte': 0}] |
| 0x4650 | 0x43f9854c | ['0x436c669a'] | ['0x436c5976'] | [{'header_words': [1], 'value': 128, 'following_byte': 0}] |
| 0x564c | 0x43f98560 | [] | ['0x436c590c'] | [{'header_words': [4], 'value': 0, 'following_byte': 0}] |
| 0x5b20 | 0x43f98564 | ['0x436c671c'] | [] | [{'header_words': [29], 'value': 0, 'following_byte': 0}] |
| 0x5d70 | 0x43f9838c | ['0x436c6768'] | [] | [{'header_words': [84], 'value': 44, 'following_byte': 0}] |
| 0x62c4 | 0x43f98644 | [] | ['0x436c596c'] | [{'header_words': [0], 'value': 8, 'following_byte': 0}] |
| 0x6b78 | 0x43f98690 | ['0x436c66b8'] | [] | [{'header_words': [9], 'value': 0, 'following_byte': 0}] |
| 0x6bd4 | 0x43ee23e4 | [] | [] | [{'header_words': [0], 'value': 0, 'following_byte': 0}] |
| 0x6c54 | 0x43f98638 | ['0x436c6742'] | [] | [{'header_words': [32], 'value': 16, 'following_byte': 0}] |
| 0x7370 | 0x43f98398 | ['0x436c6670'] | [] | [{'header_words': [21], 'value': 0, 'following_byte': 0}] |

### Selector 0 at 0x436c5994
- 0x436c599a a370 strb r3, [r4, #2]
- 0x436c5a90 a370 strb r3, [r4, #2]
- 0x436c5a9c a370 strb r3, [r4, #2]
- 0x436c5aa4 bb70 strb r3, [r7, #2]
- 0x436c5abc a5f84033 strh.w r3, [r5, #0x340]
- 0x436c5af0 cdf800b0 str.w fp, [sp]
- 0x436c5af4 0196 str r6, [sp, #4]
- 0x436c5b08 1a80 strh r2, [r3]
- 0x436c5b32 cdf80c80 str.w r8, [sp, #0xc]
- 0x436c5b36 cdf814b0 str.w fp, [sp, #0x14]
- 0x436c5b3a 0493 str r3, [sp, #0x10]
- 0x436c5b56 cdf808a0 str.w sl, [sp, #8]
- 0x436c5b5a 0093 str r3, [sp]
- 0x436c5b5e 0492 str r2, [sp, #0x10]
- 0x436c5b62 cdf80c80 str.w r8, [sp, #0xc]
- 0x436c5b66 0193 str r3, [sp, #4]
- 0x436c5b6a cdf814b0 str.w fp, [sp, #0x14]

### Selector 1 at 0x436c59a4
- 0x436c59ae a370 strb r3, [r4, #2]
- 0x436c59b6 a370 strb r3, [r4, #2]
- 0x436c59be a370 strb r3, [r4, #2]
- 0x436c59c6 bb70 strb r3, [r7, #2]
- 0x436c5a7c a5f84003 strh.w r0, [r5, #0x340]
- 0x436c5af0 cdf800b0 str.w fp, [sp]
- 0x436c5af4 0196 str r6, [sp, #4]
- 0x436c5b08 1a80 strh r2, [r3]
- 0x436c5b32 cdf80c80 str.w r8, [sp, #0xc]
- 0x436c5b36 cdf814b0 str.w fp, [sp, #0x14]
- 0x436c5b3a 0493 str r3, [sp, #0x10]
- 0x436c5b56 cdf808a0 str.w sl, [sp, #8]
- 0x436c5b5a 0093 str r3, [sp]
- 0x436c5b5e 0492 str r2, [sp, #0x10]
- 0x436c5b62 cdf80c80 str.w r8, [sp, #0xc]
- 0x436c5b66 0193 str r3, [sp, #4]
- 0x436c5b6a cdf814b0 str.w fp, [sp, #0x14]

### Selector 3 at 0x436c5a4e
- 0x436c5a54 a370 strb r3, [r4, #2]
- 0x436c5a5c a370 strb r3, [r4, #2]
- 0x436c5a64 a370 strb r3, [r4, #2]
- 0x436c5a6c bb70 strb r3, [r7, #2]
- 0x436c5a7c a5f84003 strh.w r0, [r5, #0x340]
- 0x436c5af0 cdf800b0 str.w fp, [sp]
- 0x436c5af4 0196 str r6, [sp, #4]
- 0x436c5b08 1a80 strh r2, [r3]
- 0x436c5b32 cdf80c80 str.w r8, [sp, #0xc]
- 0x436c5b36 cdf814b0 str.w fp, [sp, #0x14]
- 0x436c5b3a 0493 str r3, [sp, #0x10]
- 0x436c5b56 cdf808a0 str.w sl, [sp, #8]
- 0x436c5b5a 0093 str r3, [sp]
- 0x436c5b5e 0492 str r2, [sp, #0x10]
- 0x436c5b62 cdf80c80 str.w r8, [sp, #0xc]
- 0x436c5b66 0193 str r3, [sp, #4]
- 0x436c5b6a cdf814b0 str.w fp, [sp, #0x14]

### Selector 4 at 0x436c5a82
- 0x436c5a88 a370 strb r3, [r4, #2]
- 0x436c5a90 a370 strb r3, [r4, #2]
- 0x436c5a9c a370 strb r3, [r4, #2]
- 0x436c5aa4 bb70 strb r3, [r7, #2]
- 0x436c5abc a5f84033 strh.w r3, [r5, #0x340]
- 0x436c5af0 cdf800b0 str.w fp, [sp]
- 0x436c5af4 0196 str r6, [sp, #4]
- 0x436c5b08 1a80 strh r2, [r3]
- 0x436c5b32 cdf80c80 str.w r8, [sp, #0xc]
- 0x436c5b36 cdf814b0 str.w fp, [sp, #0x14]
- 0x436c5b3a 0493 str r3, [sp, #0x10]
- 0x436c5b56 cdf808a0 str.w sl, [sp, #8]
- 0x436c5b5a 0093 str r3, [sp]
- 0x436c5b5e 0492 str r2, [sp, #0x10]
- 0x436c5b62 cdf80c80 str.w r8, [sp, #0xc]
- 0x436c5b66 0193 str r3, [sp, #4]
- 0x436c5b6a cdf814b0 str.w fp, [sp, #0x14]

### Reference candidates
- 0x436c58bc source_delta [['possible_read', ['0x436c58cc', '93f82d20', 'ldrb.w', 'r2, [r3, #0x2d]']], ['possible_read', ['0x436c58d6', '93f82e20', 'ldrb.w', 'r2, [r3, #0x2e]']], ['possible_read', ['0x436c58da', '93f82f30', 'ldrb.w', 'r3, [r3, #0x2f]']]]
- 0x436c5f54 source_delta [['possible_read', ['0x436c5f5a', '93f84020', 'ldrb.w', 'r2, [r3, #0x40]']], ['possible_read', ['0x436c5f62', '93f84130', 'ldrb.w', 'r3, [r3, #0x41]']]]
- 0x436c637c source_delta [['possible_read', ['0x436c6380', '1b7d', 'ldrb', 'r3, [r3, #0x14]']]]
- 0x436c6662 source_delta [['possible_read', ['0x436c666a', '1478', 'ldrb', 'r4, [r2]']], ['possible_read', ['0x436c667c', '5178', 'ldrb', 'r1, [r2, #1]']], ['possible_read', ['0x436c6688', '9178', 'ldrb', 'r1, [r2, #2]']]]

### Virtual address point candidates
- {'candidate': '0x43f4b858', 'references': ['0x43f9f3bc'], 'exposure_offsets': ['0x28'], 'targets': {'0x9c': '0x43aa3c63', '0xac': '0x43aa3d73'}}
- {'candidate': '0x43f4b860', 'references': [], 'exposure_offsets': ['0x20'], 'targets': {'0x9c': '0x436c4f6d', '0xac': '0x43aa3c43'}}
- {'candidate': '0x43f4b868', 'references': [], 'exposure_offsets': ['0x18'], 'targets': {'0x9c': '0x43aa3d73', '0xac': '0x0'}}

## A7S

GOT 0x44024540 | source 0x43de4910 | references ['0x43fee310', '0x4402a3c0']

| GOT offset | Pointer | Helper sites | Exposure sites | Candidate first record |
|---|---|---|---|---|
| 0x584 | 0x44022066 | ['0x436f57e0', '0x436f5852', '0x436f58c4', '0x436f593e'] | [] | [{'header_words': [129, 85], 'value': 88, 'following_byte': 0}] |
| 0x5cc | 0x44021eda | ['0x436f56c0'] | [] | [{'header_words': [129, 12], 'value': 12, 'following_byte': 0}] |
| 0xb00 | 0x4402206c | ['0x436f570a'] | [] | [{'header_words': [129, 30], 'value': 129, 'following_byte': 0}] |
| 0xd44 | 0x440220f6 | ['0x436f5760'] | [] | [{'header_words': [129, 23], 'value': 3, 'following_byte': 0}] |
| 0x1104 | 0x44021f1c | ['0x436f56f6'] | [] | [{'header_words': [129, 28], 'value': 8, 'following_byte': 0}] |
| 0x1724 | 0x44021fee | [] | ['0x436f4236'] | [{'header_words': [129, 0], 'value': 4, 'following_byte': 0}] |
| 0x1f7c | 0x44021fb8 | ['0x436f563a'] | [] | [{'header_words': [129, 21], 'value': 0, 'following_byte': 0}] |
| 0x2454 | 0x44021f04 | [] | ['0x436f41f8'] | [{'header_words': [129, 7], 'value': 0, 'following_byte': 0}] |
| 0x25cc | 0x4402200c | [] | ['0x436f41ba'] | [{'header_words': [129, 3], 'value': 0, 'following_byte': 0}] |
| 0x29a0 | 0x4402204e | ['0x436f5730'] | [] | [{'header_words': [129, 95], 'value': 0, 'following_byte': 0}] |
| 0x29a4 | 0x4402203c | ['0x436f56d8'] | [] | [{'header_words': [129, 26], 'value': 2, 'following_byte': 0}] |
| 0x2cac | 0x440220a8 | ['0x436f566a'] | ['0x436f423a'] | [{'header_words': [129, 1], 'value': 0, 'following_byte': 0}] |
| 0x3158 | 0x4402207e | ['0x436f573c'] | [] | [{'header_words': [129, 59], 'value': 49, 'following_byte': 0}] |
| 0x34c8 | 0x44021f64 | ['0x436f5692'] | [] | [{'header_words': [129, 8], 'value': 0, 'following_byte': 0}] |
| 0x37c4 | 0x44021f4c | [] | ['0x436f41d8'] | [{'header_words': [129, 5], 'value': 0, 'following_byte': 0}] |
| 0x3afc | 0x44021f94 | ['0x436f5754'] | [] | [{'header_words': [129, 84], 'value': 28, 'following_byte': 0}] |
| 0x3e64 | 0x440220f0 | ['0x436f5748'] | [] | [{'header_words': [129, 42], 'value': 35, 'following_byte': 0}] |
| 0x43b4 | 0x4402202a | [] | ['0x436f4202'] | [{'header_words': [129, 6], 'value': 16, 'following_byte': 0}] |
| 0x4f34 | 0x440220c0 | [] | ['0x436f41de'] | [{'header_words': [129, 4], 'value': 0, 'following_byte': 0}] |
| 0x510c | 0x44021f58 | ['0x436f56b2'] | [] | [{'header_words': [129, 11], 'value': 0, 'following_byte': 0}] |
| 0x5178 | 0x44021f70 | ['0x436f567a'] | [] | [{'header_words': [129, 1], 'value': 0, 'following_byte': 0}] |
| 0x51d4 | 0x44022042 | ['0x436f5698'] | [] | [{'header_words': [129, 9], 'value': 0, 'following_byte': 0}] |
| 0x53d8 | 0x440220ae | ['0x436f56cc'] | [] | [{'header_words': [129, 14], 'value': 2, 'following_byte': 0}] |
| 0x54cc | 0x44021fd0 | ['0x436f56ac'] | [] | [{'header_words': [129, 10], 'value': 0, 'following_byte': 0}] |
| 0x56e4 | 0x44021ef8 | ['0x436f57e2', '0x436f5854', '0x436f58c6', '0x436f5940'] | [] | [{'header_words': [129, 86], 'value': 1, 'following_byte': 0}] |
| 0x60f8 | 0x4402208a | ['0x436f581e', '0x436f5890', '0x436f5900', '0x436f597a'] | [] | [{'header_words': [129, 80], 'value': 28, 'following_byte': 0}] |
| 0x6fe0 | 0x440220d2 | ['0x436f5722'] | [] | [{'header_words': [129, 32], 'value': 16, 'following_byte': 0}] |
| 0x71bc | 0x44021f40 | ['0x436f571c'] | [] | [{'header_words': [129, 31], 'value': 8, 'following_byte': 0}] |
| 0x7390 | 0x44021f9a | ['0x436f56e4'] | [] | [{'header_words': [129, 27], 'value': 1, 'following_byte': 0}] |
| 0x7bbc | 0x44021f28 | ['0x436f56fc'] | [] | [{'header_words': [129, 29], 'value': 0, 'following_byte': 0}] |
| 0x7f8c | 0x44021f3a | [] | ['0x436f41ce'] | [{'header_words': [129, 2], 'value': 0, 'following_byte': 0}] |
| 0x81e8 | 0x44021f76 | ['0x436f5820', '0x436f5892', '0x436f5902', '0x436f597c'] | [] | [{'header_words': [129, 81], 'value': 2, 'following_byte': 0}] |

### Store context 0x436f58ac

```
0x436f5870 45ea9111 orr.w r1, r5, r1, lsr #6
0x436f5874 04f00304 and r4, r4, #3
0x436f5878 41ea8401 orr.w r1, r1, r4, lsl #2
0x436f587c 0171 strb r1, [r0, #4]
0x436f587e 92f85610 ldrb.w r1, [r2, #0x56]
0x436f5882 ff29 cmp r1, #0xff
0x436f5884 04d1 bne #0x436f5890
0x436f5886 92f85700 ldrb.w r0, [r2, #0x57]
0x436f588a ff28 cmp r0, #0xff
0x436f588c 00f08b80 beq.w #0x436f59a6
0x436f5890 5e4d ldr r5, [pc, #0x178]
0x436f5892 5f48 ldr r0, [pc, #0x17c]
0x436f5894 1858 ldr r0, [r3, r0]
0x436f5896 5b59 ldr r3, [r3, r5]
0x436f5898 0479 ldrb r4, [r0, #4]
0x436f589a 1d79 ldrb r5, [r3, #4]
0x436f589c 04f0f004 and r4, r4, #0xf0
0x436f58a0 05f00305 and r5, r5, #3
0x436f58a4 45ea8105 orr.w r5, r5, r1, lsl #2
0x436f58a8 44ea9111 orr.w r1, r4, r1, lsr #6
0x436f58ac 1d71 strb r5, [r3, #4]
```

### Store context 0x436f58d8

```
0x436f58a0 05f00305 and r5, r5, #3
0x436f58a4 45ea8105 orr.w r5, r5, r1, lsl #2
0x436f58a8 44ea9111 orr.w r1, r4, r1, lsr #6
0x436f58ac 1d71 strb r5, [r3, #4]
0x436f58ae 92f85730 ldrb.w r3, [r2, #0x57]
0x436f58b2 36e0 b #0x436f5922
0x436f58b4 92f85810 ldrb.w r1, [r2, #0x58]
0x436f58b8 ff29 cmp r1, #0xff
0x436f58ba 03d1 bne #0x436f58c4
0x436f58bc 92f85900 ldrb.w r0, [r2, #0x59]
0x436f58c0 ff28 cmp r0, #0xff
0x436f58c2 15d0 beq #0x436f58f0
0x436f58c4 4f4c ldr r4, [pc, #0x13c]
0x436f58c6 5048 ldr r0, [pc, #0x140]
0x436f58c8 1c59 ldr r4, [r3, r4]
0x436f58ca 1858 ldr r0, [r3, r0]
0x436f58cc 2679 ldrb r6, [r4, #4]
0x436f58ce 0579 ldrb r5, [r0, #4]
0x436f58d0 06f00306 and r6, r6, #3
0x436f58d4 46ea8106 orr.w r6, r6, r1, lsl #2
0x436f58d8 2671 strb r6, [r4, #4]
```

### Store context 0x436f58ee

```
0x436f58b4 92f85810 ldrb.w r1, [r2, #0x58]
0x436f58b8 ff29 cmp r1, #0xff
0x436f58ba 03d1 bne #0x436f58c4
0x436f58bc 92f85900 ldrb.w r0, [r2, #0x59]
0x436f58c0 ff28 cmp r0, #0xff
0x436f58c2 15d0 beq #0x436f58f0
0x436f58c4 4f4c ldr r4, [pc, #0x13c]
0x436f58c6 5048 ldr r0, [pc, #0x140]
0x436f58c8 1c59 ldr r4, [r3, r4]
0x436f58ca 1858 ldr r0, [r3, r0]
0x436f58cc 2679 ldrb r6, [r4, #4]
0x436f58ce 0579 ldrb r5, [r0, #4]
0x436f58d0 06f00306 and r6, r6, #3
0x436f58d4 46ea8106 orr.w r6, r6, r1, lsl #2
0x436f58d8 2671 strb r6, [r4, #4]
0x436f58da 92f85940 ldrb.w r4, [r2, #0x59]
0x436f58de 05f0f005 and r5, r5, #0xf0
0x436f58e2 45ea9111 orr.w r1, r5, r1, lsr #6
0x436f58e6 04f00304 and r4, r4, #3
0x436f58ea 41ea8401 orr.w r1, r1, r4, lsl #2
0x436f58ee 0171 strb r1, [r0, #4]
```

### Store context 0x436f5918

```
0x436f58de 05f0f005 and r5, r5, #0xf0
0x436f58e2 45ea9111 orr.w r1, r5, r1, lsr #6
0x436f58e6 04f00304 and r4, r4, #3
0x436f58ea 41ea8401 orr.w r1, r1, r4, lsl #2
0x436f58ee 0171 strb r1, [r0, #4]
0x436f58f0 92f85a10 ldrb.w r1, [r2, #0x5a]
0x436f58f4 ff29 cmp r1, #0xff
0x436f58f6 03d1 bne #0x436f5900
0x436f58f8 92f85b00 ldrb.w r0, [r2, #0x5b]
0x436f58fc ff28 cmp r0, #0xff
0x436f58fe 52d0 beq #0x436f59a6
0x436f5900 424d ldr r5, [pc, #0x108]
0x436f5902 4348 ldr r0, [pc, #0x10c]
0x436f5904 1858 ldr r0, [r3, r0]
0x436f5906 5b59 ldr r3, [r3, r5]
0x436f5908 0479 ldrb r4, [r0, #4]
0x436f590a 1d79 ldrb r5, [r3, #4]
0x436f590c 04f0f004 and r4, r4, #0xf0
0x436f5910 05f00305 and r5, r5, #3
0x436f5914 45ea8105 orr.w r5, r5, r1, lsl #2
0x436f5918 1d71 strb r5, [r3, #4]
```

### Store context 0x436f592a

```
0x436f58f0 92f85a10 ldrb.w r1, [r2, #0x5a]
0x436f58f4 ff29 cmp r1, #0xff
0x436f58f6 03d1 bne #0x436f5900
0x436f58f8 92f85b00 ldrb.w r0, [r2, #0x5b]
0x436f58fc ff28 cmp r0, #0xff
0x436f58fe 52d0 beq #0x436f59a6
0x436f5900 424d ldr r5, [pc, #0x108]
0x436f5902 4348 ldr r0, [pc, #0x10c]
0x436f5904 1858 ldr r0, [r3, r0]
0x436f5906 5b59 ldr r3, [r3, r5]
0x436f5908 0479 ldrb r4, [r0, #4]
0x436f590a 1d79 ldrb r5, [r3, #4]
0x436f590c 04f0f004 and r4, r4, #0xf0
0x436f5910 05f00305 and r5, r5, #3
0x436f5914 45ea8105 orr.w r5, r5, r1, lsl #2
0x436f5918 1d71 strb r5, [r3, #4]
0x436f591a 92f85b30 ldrb.w r3, [r2, #0x5b]
0x436f591e 44ea9111 orr.w r1, r4, r1, lsr #6
0x436f5922 03f00303 and r3, r3, #3
0x436f5926 41ea8301 orr.w r1, r1, r3, lsl #2
0x436f592a 0171 strb r1, [r0, #4]
```

### Selector 0 at 0x436f424c
- 0x436f4252 1971 strb r1, [r3, #4]
- 0x436f42d2 1971 strb r1, [r3, #4]
- 0x436f42da 1971 strb r1, [r3, #4]
- 0x436f42e2 1371 strb r3, [r2, #4]
- 0x436f42f6 a4f8d433 strh.w r3, [r4, #0x3d4]
- 0x436f4312 0193 str r3, [sp, #4]
- 0x436f431a 0096 str r6, [sp]
- 0x436f4326 0093 str r3, [sp]
- 0x436f4352 0296 str r6, [sp, #8]
- 0x436f4374 0296 str r6, [sp, #8]

### Selector 1 at 0x436f425c
- 0x436f4262 1971 strb r1, [r3, #4]
- 0x436f426a 1971 strb r1, [r3, #4]
- 0x436f4272 1971 strb r1, [r3, #4]
- 0x436f427a 1371 strb r3, [r2, #4]
- 0x436f42be a4f8d403 strh.w r0, [r4, #0x3d4]
- 0x436f4312 0193 str r3, [sp, #4]
- 0x436f431a 0096 str r6, [sp]
- 0x436f4326 0093 str r3, [sp]
- 0x436f4352 0296 str r6, [sp, #8]
- 0x436f4374 0296 str r6, [sp, #8]

### Selector 3 at 0x436f4290
- 0x436f4296 1971 strb r1, [r3, #4]
- 0x436f429e 1971 strb r1, [r3, #4]
- 0x436f42a6 1971 strb r1, [r3, #4]
- 0x436f42ae 1371 strb r3, [r2, #4]
- 0x436f42be a4f8d403 strh.w r0, [r4, #0x3d4]
- 0x436f4312 0193 str r3, [sp, #4]
- 0x436f431a 0096 str r6, [sp]
- 0x436f4326 0093 str r3, [sp]
- 0x436f4352 0296 str r6, [sp, #8]
- 0x436f4374 0296 str r6, [sp, #8]

### Selector 4 at 0x436f42c4
- 0x436f42ca 1971 strb r1, [r3, #4]
- 0x436f42d2 1971 strb r1, [r3, #4]
- 0x436f42da 1971 strb r1, [r3, #4]
- 0x436f42e2 1371 strb r3, [r2, #4]
- 0x436f42f6 a4f8d433 strh.w r3, [r4, #0x3d4]
- 0x436f4312 0193 str r3, [sp, #4]
- 0x436f431a 0096 str r6, [sp]
- 0x436f4326 0093 str r3, [sp]
- 0x436f4352 0296 str r6, [sp, #8]
- 0x436f4374 0296 str r6, [sp, #8]

### Reference candidates
- 0x43543f4e source_delta [['possible_read', ['0x43543f56', '97f84080', 'ldrb.w', 'r8, [r7, #0x40]']], ['possible_read', ['0x43543f66', '97f84110', 'ldrb.w', 'r1, [r7, #0x41]']]]
- 0x436f418a source_delta [['possible_read', ['0x436f419c', '93f82d20', 'ldrb.w', 'r2, [r3, #0x2d]']], ['possible_read', ['0x436f41a0', '93f82e70', 'ldrb.w', 'r7, [r3, #0x2e]']], ['possible_read', ['0x436f41a4', '93f82f30', 'ldrb.w', 'r3, [r3, #0x2f]']]]
- 0x436f4740 source_delta [['possible_read', ['0x436f4744', '91f84050', 'ldrb.w', 'r5, [r1, #0x40]']]]
- 0x436f4812 source_delta [['possible_read', ['0x436f4818', '95f84090', 'ldrb.w', 'sb, [r5, #0x40]']], ['possible_read', ['0x436f481c', '95f84110', 'ldrb.w', 'r1, [r5, #0x41]']]]
- 0x436f5144 source_delta [['possible_read', ['0x436f5148', '93f86030', 'ldrb.w', 'r3, [r3, #0x60]']]]
- 0x436f53cc source_delta [['possible_read', ['0x436f53d0', '1b7d', 'ldrb', 'r3, [r3, #0x14]']]]
- 0x436f54d2 source_delta [['possible_read', ['0x436f54d6', '93f83030', 'ldrb.w', 'r3, [r3, #0x30]']]]
- 0x436f5642 source_delta [['possible_read', ['0x436f5646', '1578', 'ldrb', 'r5, [r2]']], ['possible_read', ['0x436f5654', '92f82050', 'ldrb.w', 'r5, [r2, #0x20]']], ['possible_read', ['0x436f5664', 'd578', 'ldrb', 'r5, [r2, #3]']]]

### Virtual address point candidates
- {'candidate': '0x43fce048', 'references': ['0x4402ac80'], 'exposure_offsets': ['0x30'], 'targets': {'0x9c': '0x43ad996b', '0xac': '0x43ad9e07'}}
- {'candidate': '0x43fce050', 'references': [], 'exposure_offsets': ['0x28'], 'targets': {'0x9c': '0x436f3ac1', '0xac': '0x436f3b11'}}
- {'candidate': '0x43fce058', 'references': [], 'exposure_offsets': ['0x20'], 'targets': {'0x9c': '0x43ad9e07', '0xac': '0x0'}}
