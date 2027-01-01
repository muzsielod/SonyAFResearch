# Probe 81 — Switch branch and controller state comparison

Exact SHA-256 verified inputs. Static analysis only. No firmware changes.
Candidate switch entries are not proof of reachability; IT predicates and indirect calls are unresolved. Call contexts are address ordered, not proven dataflow.

## A7
Mode call sites: 12
Switch: ['0x436c598a', 'tbb', '[pc, fp]']
- Selector 0: 0x436c5994 (candidate)
- Selector 1: 0x436c59a4 (candidate)
- Selector 2: 0x436c59e4 (candidate)
- Selector 3: 0x436c5a4e (candidate)
- Selector 4: 0x436c5a82 (candidate)

## A7S
Mode call sites: 12
Switch: ['0x436f4242', 'tbb', '[pc, r6]']
- Selector 0: 0x436f424c (candidate)
- Selector 1: 0x436f425c (candidate)
- Selector 2: 0x436f42fc (candidate)
- Selector 3: 0x436f4290 (candidate)
- Selector 4: 0x436f42c4 (candidate)

## Branch comparison

| Selector | A7 instructions / calls | A7S instructions / calls |
|---|---|---|
| 0 | 85 / 6 | 65 / 7 |
| 1 | 89 / 7 | 68 / 8 |
| 2 | 102 / 7 | 8 / 1 |
| 3 | 78 / 7 | 62 / 7 |
| 4 | 84 / 6 | 64 / 7 |

## A7 mode stores
- 0x436c5194 c361 str r3, [r0, #0x1c]
- 0x436c519a 80f80c31 strb.w r3, [r0, #0x10c]
- 0x436c51a0 0093 str r3, [sp]
- 0x436c51be 84f80c31 strb.w r3, [r4, #0x10c]
- 0x436c51d8 84f82800 strb.w r0, [r4, #0x28]
- 0x436c5202 a372 strb r3, [r4, #0xa]
- 0x436c5206 e372 strb r3, [r4, #0xb]
- 0x436c521c adf81630 strh.w r3, [sp, #0x16]
- 0x436c5224 a380 strh r3, [r4, #4]
- 0x436c524a 0293 str r3, [sp, #8]
- 0x436c5266 0093 str r3, [sp]
- 0x436c526a 0193 str r3, [sp, #4]
- 0x436c5270 0293 str r3, [sp, #8]

### Selector 0
Calls:
- 0x436c5af6 def319fa bl #0x43aa3f2c
- 0x436c5b10 def3cdf9 bl #0x43aa3eae
- 0x436c5b18 01f07af8 bl #0x436c6c10
- 0x436c5b40 fff730f9 bl #0x436c4da4
- 0x436c5b48 01f062f8 bl #0x436c6c10
- 0x436c5b70 fff718f9 bl #0x436c4da4
Stores:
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

### Selector 1
Calls:
- 0x436c5a76 97f64ffb bl #0x4355d118
- 0x436c5af6 def319fa bl #0x43aa3f2c
- 0x436c5b10 def3cdf9 bl #0x43aa3eae
- 0x436c5b18 01f07af8 bl #0x436c6c10
- 0x436c5b40 fff730f9 bl #0x436c4da4
- 0x436c5b48 01f062f8 bl #0x436c6c10
- 0x436c5b70 fff718f9 bl #0x436c4da4
Stores:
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

### Selector 2
Calls:
- 0x436c5a46 97f667fb bl #0x4355d118
- 0x436c5af6 def319fa bl #0x43aa3f2c
- 0x436c5b10 def3cdf9 bl #0x43aa3eae
- 0x436c5b18 01f07af8 bl #0x436c6c10
- 0x436c5b40 fff730f9 bl #0x436c4da4
- 0x436c5b48 01f062f8 bl #0x436c6c10
- 0x436c5b70 fff718f9 bl #0x436c4da4
Stores:
- 0x436c59ee a370 strb r3, [r4, #2]
- 0x436c59f6 a370 strb r3, [r4, #2]
- 0x436c59fe a370 strb r3, [r4, #2]
- 0x436c5a06 bb70 strb r3, [r7, #2]
- 0x436c5a10 9a70 strb r2, [r3, #2]
- 0x436c5a1a 9c70 strb r4, [r3, #2]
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

### Selector 3
Calls:
- 0x436c5a76 97f64ffb bl #0x4355d118
- 0x436c5af6 def319fa bl #0x43aa3f2c
- 0x436c5b10 def3cdf9 bl #0x43aa3eae
- 0x436c5b18 01f07af8 bl #0x436c6c10
- 0x436c5b40 fff730f9 bl #0x436c4da4
- 0x436c5b48 01f062f8 bl #0x436c6c10
- 0x436c5b70 fff718f9 bl #0x436c4da4
Stores:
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

### Selector 4
Calls:
- 0x436c5af6 def319fa bl #0x43aa3f2c
- 0x436c5b10 def3cdf9 bl #0x43aa3eae
- 0x436c5b18 01f07af8 bl #0x436c6c10
- 0x436c5b40 fff730f9 bl #0x436c4da4
- 0x436c5b48 01f062f8 bl #0x436c6c10
- 0x436c5b70 fff718f9 bl #0x436c4da4
Stores:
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

## A7S mode stores
- 0x436f3b5a c0f8ac31 str.w r3, [r0, #0x1ac]
- 0x436f3b62 80f8b012 strb.w r1, [r0, #0x2b0]
- 0x436f3b72 84f8b032 strb.w r3, [r4, #0x2b0]
- 0x436f3b86 84f8f233 strb.w r3, [r4, #0x3f2]
- 0x436f3b8a 84f8e433 strb.w r3, [r4, #0x3e4]
- 0x436f3b8e 84f8ea33 strb.w r3, [r4, #0x3ea]
- 0x436f3b92 84f8f033 strb.w r3, [r4, #0x3f0]
- 0x436f3b96 84f80034 strb.w r3, [r4, #0x400]
- 0x436f3b9a 84f80134 strb.w r3, [r4, #0x401]
- 0x436f3b9e c4f8f833 str.w r3, [r4, #0x3f8]
- 0x436f3bb0 c4f8f433 str.w r3, [r4, #0x3f4]
- 0x436f3bc8 84f8b801 strb.w r0, [r4, #0x1b8]
- 0x436f3c04 a372 strb r3, [r4, #0xa]
- 0x436f3c0a e372 strb r3, [r4, #0xb]
- 0x436f3c1e adf80630 strh.w r3, [sp, #6]
- 0x436f3c26 a380 strh r3, [r4, #4]
- 0x436f3c2a 2376 strb r3, [r4, #0x18]

### Selector 0
Calls:
- 0x436f42ec fef710fd bl #0x436f2d10
- 0x436f431c e5f391fe bl #0x43ada042
- 0x436f432e e5f352fe bl #0x43ad9fd6
- 0x436f4336 01f03ffd bl #0x436f5db8
- 0x436f4354 02f2defe bl #0x438f7114
- 0x436f435c 01f02cfd bl #0x436f5db8
- 0x436f4376 02f2cdfe bl #0x438f7114
Stores:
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

### Selector 1
Calls:
- 0x436f4284 fef736fd bl #0x436f2cf4
- 0x436f42b8 69f6eefd bl #0x4355de98
- 0x436f431c e5f391fe bl #0x43ada042
- 0x436f432e e5f352fe bl #0x43ad9fd6
- 0x436f4336 01f03ffd bl #0x436f5db8
- 0x436f4354 02f2defe bl #0x438f7114
- 0x436f435c 01f02cfd bl #0x436f5db8
- 0x436f4376 02f2cdfe bl #0x438f7114
Stores:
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

### Selector 2
Calls:
- 0x436f4302 02f207ff bl #0x438f7114
Stores:

### Selector 3
Calls:
- 0x436f42b8 69f6eefd bl #0x4355de98
- 0x436f431c e5f391fe bl #0x43ada042
- 0x436f432e e5f352fe bl #0x43ad9fd6
- 0x436f4336 01f03ffd bl #0x436f5db8
- 0x436f4354 02f2defe bl #0x438f7114
- 0x436f435c 01f02cfd bl #0x436f5db8
- 0x436f4376 02f2cdfe bl #0x438f7114
Stores:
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

### Selector 4
Calls:
- 0x436f42ec fef710fd bl #0x436f2d10
- 0x436f431c e5f391fe bl #0x43ada042
- 0x436f432e e5f352fe bl #0x43ad9fd6
- 0x436f4336 01f03ffd bl #0x436f5db8
- 0x436f4354 02f2defe bl #0x438f7114
- 0x436f435c 01f02cfd bl #0x436f5db8
- 0x436f4376 02f2cdfe bl #0x438f7114
Stores:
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

Branch traces include shared tails and may overlap. Counts are not semantic equivalence. Register aliases and IT conditions are not resolved. No hardware operation is identified solely from a call address.
