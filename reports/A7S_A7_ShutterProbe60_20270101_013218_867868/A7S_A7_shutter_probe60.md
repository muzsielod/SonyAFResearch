# Probe 60 — Interface container insertion candidates
Read-only hash-verified bounded Thumb traces. Stores and literal pointer tables are candidates, not proven object fields or vtables. Selector immediates are not proof of registration. IT and indirect execution remain unresolved.
## A7
- Registry global: {'address': '0x1476240', 'value': None, 'relocation_symbol': None, 'has_relocation': False}
- Startup entry candidates: ['0x494054']
### container_ctor
- Calls: [{'site': '0x450c7a', 'target': '0x450c66', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450c80', 'pop']]
```asm
0x450c74 push {r3, r4, r7, lr}
0x450c76 mov r4, r0
0x450c78 add r7, sp, #0
0x450c7a bl #0x450c66
0x450c7e mov r0, r4
0x450c80 pop {r3, r4, r7, pc}
```
### container_init
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x451f70', 'outside bound']]
```asm
0x451faa push {r7, lr}
0x451fac add r7, sp, #0
0x451fae pop.w {r7, lr}
0x451fb2 b.w #0x451f70
```
### init_body
- Calls: [{'site': '0x451f76', 'target': '0x45006e', 'plt': None, 'kind': 'bl'}, {'site': '0x451f7e', 'target': '0x451f40', 'plt': None, 'kind': 'bl'}, {'site': '0x451f84', 'target': '0x450526', 'plt': None, 'kind': 'bl'}, {'site': '0x451f8c', 'target': '0x45051e', 'plt': None, 'kind': 'bl'}, {'site': '0x451f98', 'target': '0x45052e', 'plt': None, 'kind': 'bl'}, {'site': '0x451fa0', 'target': '0x450536', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x451f90', 'str', 'r0, [r5]'], ['0x451f9c', 'str', 'r5, [r0]'], ['0x451fa4', 'str', 'r6, [r0]'], ['0x451fa6', 'str', 'r5, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x451fa8', 'pop']]
```asm
0x451f70 push {r3, r4, r5, r6, r7, lr}
0x451f72 add r7, sp, #0
0x451f74 mov r4, r0
0x451f76 bl #0x45006e
0x451f7a mov r1, r0
0x451f7c mov r0, r4
0x451f7e bl #0x451f40
0x451f82 mov r0, r4
0x451f84 bl #0x450526
0x451f88 mov r5, r0
0x451f8a mov r0, r4
0x451f8c bl #0x45051e
0x451f90 str r0, [r5]
0x451f92 mov r6, r0
0x451f94 mov r0, r4
0x451f96 movs r5, #0
0x451f98 bl #0x45052e
0x451f9c str r5, [r0]
0x451f9e mov r0, r4
0x451fa0 bl #0x450536
0x451fa4 str r6, [r0]
0x451fa6 str r5, [r4, #0x14]
0x451fa8 pop {r3, r4, r5, r6, r7, pc}
```
### search
- Calls: [{'site': '0x451286', 'target': '0x45006e', 'plt': None, 'kind': 'bl'}, {'site': '0x45128e', 'target': '0x45051e', 'plt': None, 'kind': 'bl'}, {'site': '0x45129a', 'target': '0x45122e', 'plt': None, 'kind': 'bl'}, {'site': '0x4512a2', 'target': '0x4505aa', 'plt': None, 'kind': 'bl'}, {'site': '0x4512ac', 'target': '0x44ff16', 'plt': None, 'kind': 'bl'}, {'site': '0x4512b4', 'target': '0x4511f2', 'plt': None, 'kind': 'bl'}, {'site': '0x4512be', 'target': '0x4508fa', 'plt': None, 'kind': 'bl'}, {'site': '0x4512c6', 'target': '0x4505aa', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x45129e', 'str', 'r0, [r7, #4]'], ['0x4512a8', 'str', 'r0, [r7]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4512d4', 'pop']]
```asm
0x45127c push {r4, r5, r6, r7, lr}
0x45127e sub sp, #0xc
0x451280 add r7, sp, #0
0x451282 mov r4, r0
0x451284 mov r5, r1
0x451286 bl #0x45006e
0x45128a mov r6, r0
0x45128c mov r0, r4
0x45128e bl #0x45051e
0x451292 mov r1, r6
0x451294 mov r3, r5
0x451296 mov r2, r0
0x451298 mov r0, r4
0x45129a bl #0x45122e
0x45129e str r0, [r7, #4]
0x4512a0 mov r0, r4
0x4512a2 bl #0x4505aa
0x4512a6 mov r1, r7
0x4512a8 str r0, [r7]
0x4512aa adds r0, r7, #4
0x4512ac bl #0x44ff16
0x4512b0 cbnz r0, #0x4512c4
0x4512b2 ldr r0, [r7, #4]
0x4512b4 bl #0x4511f2
0x4512b8 mov r1, r5
0x4512ba mov r2, r0
0x4512bc mov r0, r4
0x4512be bl #0x4508fa
0x4512c2 cbz r0, #0x4512cc
0x4512c4 mov r0, r4
0x4512c6 bl #0x4505aa
0x4512ca b #0x4512ce
0x4512cc ldr r0, [r7, #4]
0x4512ce add.w r7, r7, #0xc
0x4512d2 mov sp, r7
0x4512d4 pop {r4, r5, r6, r7, pc}
```
### lookup
- Calls: [{'site': '0x4512f4', 'target': '0x4512d6', 'plt': None, 'kind': 'bl'}, {'site': '0x4512fe', 'target': '0x4505c2', 'plt': None, 'kind': 'bl'}, {'site': '0x45130c', 'target': '0x44fe5e', 'plt': None, 'kind': 'bl'}, {'site': '0x451318', 'target': '0x44fe6e', 'plt': None, 'kind': 'bl'}, {'site': '0x451324', 'target': '0x44fb3e', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x4512ec', 'str', 'r0, [r1, #-0xc]!'], ['0x4512f8', 'str', 'r0, [r7, #0xc]'], ['0x451306', 'str', 'r0, [r7, #8]']]
- Selector 8 immediates: [['0x451302', 'add.w', 'r1, r7, #8']]
- Literal candidates: [{'instruction': ['0x4512e4', 'ldr', 'r4, [pc, #0x4c]'], 'literal': {'address': '0x451334', 'value': '0x1476240', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x451330', 'pop']]
```asm
0x4512e0 push {r4, r7, lr}
0x4512e2 sub sp, #0x14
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
0x451320 movs r0, #0x20
0x451322 ldr r1, [r7, #4]
0x451324 bl #0x44fb3e
0x451328 mov r0, r4
0x45132a add.w r7, r7, #0x14
0x45132e mov sp, r7
0x451330 pop {r4, r7, pc}
```
### startup
- Calls: [{'site': '0x49405a', 'target': '0x466558', 'plt': None, 'kind': 'bl'}, {'site': '0x49405e', 'target': '0x4695cc', 'plt': None, 'kind': 'bl'}, {'site': '0x494062', 'target': '0x45ebac', 'plt': None, 'kind': 'bl'}, {'site': '0x494066', 'target': '0x4982e4', 'plt': None, 'kind': 'bl'}, {'site': '0x49406a', 'target': '0x4926d4', 'plt': None, 'kind': 'bl'}, {'site': '0x494070', 'target': '0x45250c', 'plt': None, 'kind': 'bl'}, {'site': '0x494074', 'target': '0x490f38', 'plt': None, 'kind': 'bl'}, {'site': '0x494078', 'target': '0x495578', 'plt': None, 'kind': 'bl'}, {'site': '0x49407c', 'target': '0x458490', 'plt': None, 'kind': 'bl'}, {'site': '0x494080', 'target': '0x47b8c8', 'plt': None, 'kind': 'bl'}, {'site': '0x49408c', 'target': '0x476ef4', 'plt': None, 'kind': 'bl'}, {'site': '0x494096', 'target': '0x471764', 'plt': None, 'kind': 'bl'}, {'site': '0x49409a', 'target': '0x48daa8', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x466abc', 'outside bound']]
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
### callee_0x450c74
- Calls: [{'site': '0x450c7a', 'target': '0x450c66', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450c80', 'pop']]
```asm
0x450c74 push {r3, r4, r7, lr}
0x450c76 mov r4, r0
0x450c78 add r7, sp, #0
0x450c7a bl #0x450c66
0x450c7e mov r0, r4
0x450c80 pop {r3, r4, r7, pc}
```
### callee_0x451faa
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x451f70', 'outside bound']]
```asm
0x451faa push {r7, lr}
0x451fac add r7, sp, #0
0x451fae pop.w {r7, lr}
0x451fb2 b.w #0x451f70
```
### callee_0x451f70
- Calls: [{'site': '0x451f76', 'target': '0x45006e', 'plt': None, 'kind': 'bl'}, {'site': '0x451f7e', 'target': '0x451f40', 'plt': None, 'kind': 'bl'}, {'site': '0x451f84', 'target': '0x450526', 'plt': None, 'kind': 'bl'}, {'site': '0x451f8c', 'target': '0x45051e', 'plt': None, 'kind': 'bl'}, {'site': '0x451f98', 'target': '0x45052e', 'plt': None, 'kind': 'bl'}, {'site': '0x451fa0', 'target': '0x450536', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x451f90', 'str', 'r0, [r5]'], ['0x451f9c', 'str', 'r5, [r0]'], ['0x451fa4', 'str', 'r6, [r0]'], ['0x451fa6', 'str', 'r5, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x451fa8', 'pop']]
```asm
0x451f70 push {r3, r4, r5, r6, r7, lr}
0x451f72 add r7, sp, #0
0x451f74 mov r4, r0
0x451f76 bl #0x45006e
0x451f7a mov r1, r0
0x451f7c mov r0, r4
0x451f7e bl #0x451f40
0x451f82 mov r0, r4
0x451f84 bl #0x450526
0x451f88 mov r5, r0
0x451f8a mov r0, r4
0x451f8c bl #0x45051e
0x451f90 str r0, [r5]
0x451f92 mov r6, r0
0x451f94 mov r0, r4
0x451f96 movs r5, #0
0x451f98 bl #0x45052e
0x451f9c str r5, [r0]
0x451f9e mov r0, r4
0x451fa0 bl #0x450536
0x451fa4 str r6, [r0]
0x451fa6 str r5, [r4, #0x14]
0x451fa8 pop {r3, r4, r5, r6, r7, pc}
```
### callee_0x45127c
- Calls: [{'site': '0x451286', 'target': '0x45006e', 'plt': None, 'kind': 'bl'}, {'site': '0x45128e', 'target': '0x45051e', 'plt': None, 'kind': 'bl'}, {'site': '0x45129a', 'target': '0x45122e', 'plt': None, 'kind': 'bl'}, {'site': '0x4512a2', 'target': '0x4505aa', 'plt': None, 'kind': 'bl'}, {'site': '0x4512ac', 'target': '0x44ff16', 'plt': None, 'kind': 'bl'}, {'site': '0x4512b4', 'target': '0x4511f2', 'plt': None, 'kind': 'bl'}, {'site': '0x4512be', 'target': '0x4508fa', 'plt': None, 'kind': 'bl'}, {'site': '0x4512c6', 'target': '0x4505aa', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x45129e', 'str', 'r0, [r7, #4]'], ['0x4512a8', 'str', 'r0, [r7]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4512d4', 'pop']]
```asm
0x45127c push {r4, r5, r6, r7, lr}
0x45127e sub sp, #0xc
0x451280 add r7, sp, #0
0x451282 mov r4, r0
0x451284 mov r5, r1
0x451286 bl #0x45006e
0x45128a mov r6, r0
0x45128c mov r0, r4
0x45128e bl #0x45051e
0x451292 mov r1, r6
0x451294 mov r3, r5
0x451296 mov r2, r0
0x451298 mov r0, r4
0x45129a bl #0x45122e
0x45129e str r0, [r7, #4]
0x4512a0 mov r0, r4
0x4512a2 bl #0x4505aa
0x4512a6 mov r1, r7
0x4512a8 str r0, [r7]
0x4512aa adds r0, r7, #4
0x4512ac bl #0x44ff16
0x4512b0 cbnz r0, #0x4512c4
0x4512b2 ldr r0, [r7, #4]
0x4512b4 bl #0x4511f2
0x4512b8 mov r1, r5
0x4512ba mov r2, r0
0x4512bc mov r0, r4
0x4512be bl #0x4508fa
0x4512c2 cbz r0, #0x4512cc
0x4512c4 mov r0, r4
0x4512c6 bl #0x4505aa
0x4512ca b #0x4512ce
0x4512cc ldr r0, [r7, #4]
0x4512ce add.w r7, r7, #0xc
0x4512d2 mov sp, r7
0x4512d4 pop {r4, r5, r6, r7, pc}
```
### callee_0x4512e0
- Calls: [{'site': '0x4512f4', 'target': '0x4512d6', 'plt': None, 'kind': 'bl'}, {'site': '0x4512fe', 'target': '0x4505c2', 'plt': None, 'kind': 'bl'}, {'site': '0x45130c', 'target': '0x44fe5e', 'plt': None, 'kind': 'bl'}, {'site': '0x451318', 'target': '0x44fe6e', 'plt': None, 'kind': 'bl'}, {'site': '0x451324', 'target': '0x44fb3e', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x4512ec', 'str', 'r0, [r1, #-0xc]!'], ['0x4512f8', 'str', 'r0, [r7, #0xc]'], ['0x451306', 'str', 'r0, [r7, #8]']]
- Selector 8 immediates: [['0x451302', 'add.w', 'r1, r7, #8']]
- Literal candidates: [{'instruction': ['0x4512e4', 'ldr', 'r4, [pc, #0x4c]'], 'literal': {'address': '0x451334', 'value': '0x1476240', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x451330', 'pop']]
```asm
0x4512e0 push {r4, r7, lr}
0x4512e2 sub sp, #0x14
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
0x451320 movs r0, #0x20
0x451322 ldr r1, [r7, #4]
0x451324 bl #0x44fb3e
0x451328 mov r0, r4
0x45132a add.w r7, r7, #0x14
0x45132e mov sp, r7
0x451330 pop {r4, r7, pc}
```
### callee_0x494054
- Calls: [{'site': '0x49405a', 'target': '0x466558', 'plt': None, 'kind': 'bl'}, {'site': '0x49405e', 'target': '0x4695cc', 'plt': None, 'kind': 'bl'}, {'site': '0x494062', 'target': '0x45ebac', 'plt': None, 'kind': 'bl'}, {'site': '0x494066', 'target': '0x4982e4', 'plt': None, 'kind': 'bl'}, {'site': '0x49406a', 'target': '0x4926d4', 'plt': None, 'kind': 'bl'}, {'site': '0x494070', 'target': '0x45250c', 'plt': None, 'kind': 'bl'}, {'site': '0x494074', 'target': '0x490f38', 'plt': None, 'kind': 'bl'}, {'site': '0x494078', 'target': '0x495578', 'plt': None, 'kind': 'bl'}, {'site': '0x49407c', 'target': '0x458490', 'plt': None, 'kind': 'bl'}, {'site': '0x494080', 'target': '0x47b8c8', 'plt': None, 'kind': 'bl'}, {'site': '0x49408c', 'target': '0x476ef4', 'plt': None, 'kind': 'bl'}, {'site': '0x494096', 'target': '0x471764', 'plt': None, 'kind': 'bl'}, {'site': '0x49409a', 'target': '0x48daa8', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x466abc', 'outside bound']]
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
### callee_0x450c66
- Calls: [{'site': '0x450c6c', 'target': '0x450c48', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450c72', 'pop']]
```asm
0x450c66 push {r3, r4, r7, lr}
0x450c68 mov r4, r0
0x450c6a add r7, sp, #0
0x450c6c bl #0x450c48
0x450c70 mov r0, r4
0x450c72 pop {r3, r4, r7, pc}
```
### callee_0x45006e
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450074', 'pop']]
```asm
0x45006e push {r7, lr}
0x450070 add r7, sp, #0
0x450072 ldr r0, [r0, #8]
0x450074 pop {r7, pc}
```
### callee_0x451f40
- Calls: [{'site': '0x451f4c', 'target': '0x450418', 'plt': None, 'kind': 'bl'}, {'site': '0x451f54', 'target': '0x451f40', 'plt': None, 'kind': 'bl'}, {'site': '0x451f5a', 'target': '0x450420', 'plt': None, 'kind': 'bl'}, {'site': '0x451f64', 'target': '0x451e94', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x451f6e', 'pop']]
```asm
0x451f40 push {r3, r4, r5, r6, r7, lr}
0x451f42 mov r5, r0
0x451f44 add r7, sp, #0
0x451f46 mov r4, r1
0x451f48 b #0x451f6a
0x451f4a mov r0, r4
0x451f4c bl #0x450418
0x451f50 mov r1, r0
0x451f52 mov r0, r5
0x451f54 bl #0x451f40
0x451f58 mov r0, r4
0x451f5a bl #0x450420
0x451f5e mov r1, r4
0x451f60 mov r6, r0
0x451f62 mov r0, r5
0x451f64 bl #0x451e94
0x451f68 mov r4, r6
0x451f6a cmp r4, #0
0x451f6c bne #0x451f4a
0x451f6e pop {r3, r4, r5, r6, r7, pc}
```
### callee_0x450526
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x45052c', 'pop']]
```asm
0x450526 push {r7, lr}
0x450528 adds r0, #0xc
0x45052a add r7, sp, #0
0x45052c pop {r7, pc}
```
### callee_0x45051e
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450524', 'pop']]
```asm
0x45051e push {r7, lr}
0x450520 adds r0, #4
0x450522 add r7, sp, #0
0x450524 pop {r7, pc}
```
### callee_0x45052e
- Calls: []
- Stores: []
- Selector 8 immediates: [['0x450530', 'adds', 'r0, #8']]
- Literal candidates: []
- Stops: [['0x450534', 'pop']]
```asm
0x45052e push {r7, lr}
0x450530 adds r0, #8
0x450532 add r7, sp, #0
0x450534 pop {r7, pc}
```
### callee_0x450536
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x45053c', 'pop']]
```asm
0x450536 push {r7, lr}
0x450538 adds r0, #0x10
0x45053a add r7, sp, #0
0x45053c pop {r7, pc}
```
### callee_0x45122e
- Calls: [{'site': '0x45126c', 'target': '0x45057e', 'plt': None, 'kind': 'bl'}, {'site': '0x451242', 'target': '0x451214', 'plt': None, 'kind': 'bl'}, {'site': '0x45124c', 'target': '0x4508fa', 'plt': None, 'kind': 'bl'}, {'site': '0x451256', 'target': '0x450420', 'plt': None, 'kind': 'bl'}, {'site': '0x45125e', 'target': '0x450418', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: [['0x451232', 'sub', 'sp, #8'], ['0x451272', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x451278', 'pop.w']]
```asm
0x45122e push.w {r4, r5, r6, r7, r8, lr}
0x451232 sub sp, #8
0x451234 mov r6, r0
0x451236 add r7, sp, #0
0x451238 mov r4, r1
0x45123a mov r5, r2
0x45123c mov r8, r3
0x45123e b #0x451264
0x451240 mov r0, r4
0x451242 bl #0x451214
0x451246 mov r2, r8
0x451248 mov r1, r0
0x45124a mov r0, r6
0x45124c bl #0x4508fa
0x451250 cbnz r0, #0x45125c
0x451252 mov r0, r4
0x451254 mov r5, r4
0x451256 bl #0x450420
0x45125a b #0x451262
0x45125c mov r0, r4
0x45125e bl #0x450418
0x451262 mov r4, r0
0x451264 cmp r4, #0
0x451266 bne #0x451240
0x451268 adds r0, r7, #4
0x45126a mov r1, r5
0x45126c bl #0x45057e
0x451270 ldr r0, [r7, #4]
0x451272 add.w r7, r7, #8
0x451276 mov sp, r7
0x451278 pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x4505aa
- Calls: [{'site': '0x4505b4', 'target': '0x45057e', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: [['0x4505ac', 'sub', 'sp, #8'], ['0x4505ba', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x4505c0', 'pop']]
```asm
0x4505aa push {r7, lr}
0x4505ac sub sp, #8
0x4505ae add r7, sp, #0
0x4505b0 adds r1, r0, #4
0x4505b2 adds r0, r7, #4
0x4505b4 bl #0x45057e
0x4505b8 ldr r0, [r7, #4]
0x4505ba add.w r7, r7, #8
0x4505be mov sp, r7
0x4505c0 pop {r7, pc}
```
### callee_0x44ff16
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x44ff26', 'pop']]
```asm
0x44ff16 ldr r3, [r0]
0x44ff18 ldr r0, [r1]
0x44ff1a push {r7, lr}
0x44ff1c subs r1, r3, r0
0x44ff1e rsbs r0, r1, #0
0x44ff20 add r7, sp, #0
0x44ff22 adc.w r0, r0, r1
0x44ff26 pop {r7, pc}
```
### callee_0x4511f2
- Calls: [{'site': '0x4511f8', 'target': '0x4511ea', 'plt': None, 'kind': 'bl'}, {'site': '0x451200', 'target': '0x450948', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: [['0x4511f4', 'sub', 'sp, #8'], ['0x451204', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x45120a', 'pop']]
```asm
0x4511f2 push {r7, lr}
0x4511f4 sub sp, #8
0x4511f6 add r7, sp, #0
0x4511f8 bl #0x4511ea
0x4511fc mov r1, r0
0x4511fe adds r0, r7, #4
0x451200 bl #0x450948
0x451204 add.w r7, r7, #8
0x451208 mov sp, r7
0x45120a pop {r7, pc}
```
### callee_0x4508fa
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x45090a', 'pop']]
```asm
0x4508fa ldr r0, [r2]
0x4508fc ldr r3, [r1]
0x4508fe push {r7, lr}
0x450900 cmp r3, r0
0x450902 add r7, sp, #0
0x450904 ite ge
0x450906 movs r0, #0
0x450908 movs r0, #1
0x45090a pop {r7, pc}
```
### callee_0x4512d6
- Calls: [{'site': '0x4512da', 'target': '0x45127c', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4512de', 'pop']]
```asm
0x4512d6 push {r7, lr}
0x4512d8 add r7, sp, #0
0x4512da bl #0x45127c
0x4512de pop {r7, pc}
```
### callee_0x4505c2
- Calls: [{'site': '0x4505c6', 'target': '0x4505aa', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4505ca', 'pop']]
```asm
0x4505c2 push {r7, lr}
0x4505c4 add r7, sp, #0
0x4505c6 bl #0x4505aa
0x4505ca pop {r7, pc}
```
### callee_0x44fe5e
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x44fe6c', 'pop']]
```asm
0x44fe5e ldr r3, [r0]
0x44fe60 ldr r0, [r1]
0x44fe62 push {r7, lr}
0x44fe64 subs r0, r3, r0
0x44fe66 add r7, sp, #0
0x44fe68 it ne
0x44fe6a movs r0, #1
0x44fe6c pop {r7, pc}
```
### callee_0x44fe6e
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x44fe76', 'pop']]
```asm
0x44fe6e ldr r0, [r0]
0x44fe70 push {r7, lr}
0x44fe72 adds r0, #0x10
0x44fe74 add r7, sp, #0
0x44fe76 pop {r7, pc}
```
### callee_0x44fb3e
- Calls: [{'site': '0x44fb62', 'target': '0x44f9d8', 'plt': None, 'kind': 'bl'}, {'site': '0x44fb6a', 'target': '0x193358', 'plt': {'slot': '0x13dda2c', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x44fb48', 'str', 'r3, [r7, #4]'], ['0x44fb4a', 'str', 'r3, [r7]'], ['0x44fb52', 'strh', 'r3, [r7, #4]'], ['0x44fb58', 'strb', 'r3, [r7, #4]'], ['0x44fb60', 'strh', 'r3, [r7, #2]']]
- Selector 8 immediates: [['0x44fb40', 'sub', 'sp, #8'], ['0x44fb6e', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x44fb74', 'pop']]
```asm
0x44fb3e push {r7, lr}
0x44fb40 sub sp, #8
0x44fb42 add r7, sp, #0
0x44fb44 movs r3, #0
0x44fb46 movs r2, #4
0x44fb48 str r3, [r7, #4]
0x44fb4a str r3, [r7]
0x44fb4c bfi r3, r0, #4, #0xc
0x44fb50 mov r0, r7
0x44fb52 strh r3, [r7, #4]
0x44fb54 bfi r3, r2, #0, #4
0x44fb58 strb r3, [r7, #4]
0x44fb5a movs r3, #0
0x44fb5c bfi r3, r1, #4, #0xc
0x44fb60 strh r3, [r7, #2]
0x44fb62 bl #0x44f9d8
0x44fb66 movs r0, #7
0x44fb68 mov r1, r7
0x44fb6a blx #0x193358
0x44fb6e add.w r7, r7, #8
0x44fb72 mov sp, r7
0x44fb74 pop {r7, pc}
```
### callee_0x466558
- Calls: [{'site': '0x46657e', 'target': '0x466300', 'plt': None, 'kind': 'bl'}, {'site': '0x466592', 'target': '0x4662c0', 'plt': None, 'kind': 'bl'}, {'site': '0x4665a0', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x466560', 'str', 'r4, [r3]'], ['0x466568', 'strb', 'r4, [r3]'], ['0x46656c', 'strb', 'r4, [r3]'], ['0x466570', 'strb', 'r5, [r3]'], ['0x466574', 'strb', 'r5, [r3]'], ['0x466578', 'str', 'r4, [r3]'], ['0x46657c', 'str', 'r4, [r3]'], ['0x466586', 'str', 'r0, [sp]'], ['0x466590', 'str', 'r4, [sp, #4]'], ['0x46659e', 'str', 'r6, [sp]']]
- Selector 8 immediates: [['0x466566', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x466558', 'ldr', 'r3, [pc, #0x50]'], 'literal': {'address': '0x4665ac', 'value': '0x14766e4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x466564', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x4665b0', 'value': '0x14766e1', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x46656a', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x4665b4', 'value': '0x14766e0', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x46656e', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x4665b8', 'value': '0x13f1990', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x13f1990', 'value': '0x101', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1994', 'value': '0x18b04dc', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1998', 'value': '0x8704dd', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f199c', 'value': '0xffffffff', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19a0', 'value': '0xcf016d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19a4', 'value': '0x87017b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19a8', 'value': '0x1428403', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19ac', 'value': '0x878404', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x466572', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x4665bc', 'value': '0x13f1991', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x13f1990', 'value': '0x101', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1994', 'value': '0x18b04dc', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1998', 'value': '0x8704dd', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f199c', 'value': '0xffffffff', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19a0', 'value': '0xcf016d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19a4', 'value': '0x87017b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19a8', 'value': '0x1428403', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19ac', 'value': '0x878404', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x466576', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x4665c0', 'value': '0x14766dc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x46657a', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x4665c4', 'value': '0x14766d8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x46659c', 'ldr', 'r3, [pc, #0x28]'], 'literal': {'address': '0x4665c8', 'value': '0xf8d14d', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8d14c', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d150', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d154', 'value': '0x54414455', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d158', 'value': '0x69205d45', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d15c', 'value': '0x6974696e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d160', 'value': '0x7a696c61', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d164', 'value': '0x20292865', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d168', 'value': '0x6f727245', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x4665aa', 'pop']]
```asm
0x466558 ldr r3, [pc, #0x50]
0x46655a push {r4, r5, r6, r7, lr}
0x46655c sub sp, #0xc
0x46655e movs r4, #0
0x466560 str r4, [r3]
0x466562 movs r5, #1
0x466564 ldr r3, [pc, #0x48]
0x466566 add r7, sp, #8
0x466568 strb r4, [r3]
0x46656a ldr r3, [pc, #0x48]
0x46656c strb r4, [r3]
0x46656e ldr r3, [pc, #0x48]
0x466570 strb r5, [r3]
0x466572 ldr r3, [pc, #0x48]
0x466574 strb r5, [r3]
0x466576 ldr r3, [pc, #0x48]
0x466578 str r4, [r3]
0x46657a ldr r3, [pc, #0x48]
0x46657c str r4, [r3]
0x46657e bl #0x466300
0x466582 mov r6, r0
0x466584 cbz r0, #0x4665a4
0x466586 str r0, [sp]
0x466588 movs r1, #0x25
0x46658a mov r0, r5
0x46658c movs r2, #7
0x46658e mov r3, r4
0x466590 str r4, [sp, #4]
0x466592 bl #0x4662c0
0x466596 mov r0, r5
0x466598 movs r1, #0xa
0x46659a mov r2, r4
0x46659c ldr r3, [pc, #0x28]
0x46659e str r6, [sp]
0x4665a0 blx #0x1911b8
0x4665a4 add.w r7, r7, #4
0x4665a8 mov sp, r7
0x4665aa pop {r4, r5, r6, r7, pc}
```
### callee_0x4695cc
- Calls: [{'site': '0x4695da', 'target': '0x4691a8', 'plt': None, 'kind': 'bl'}, {'site': '0x4695e8', 'target': '0x191494', 'plt': {'slot': '0x13dd0b4', 'symbol': 'osal_reg_sync_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x4695fa', 'target': '0x467d40', 'plt': None, 'kind': 'bl'}, {'site': '0x469608', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x46960e', 'target': '0x46941c', 'plt': None, 'kind': 'bl'}, {'site': '0x469612', 'target': '0x468488', 'plt': None, 'kind': 'bl'}, {'site': '0x469616', 'target': '0x4687a4', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x4695d8', 'str', 'r4, [r5]'], ['0x4695f8', 'str', 'r4, [sp]'], ['0x469606', 'str', 'r5, [sp]']]
- Selector 8 immediates: [['0x4695ce', 'sub', 'sp, #8'], ['0x4695d4', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x4695d0', 'ldr', 'r5, [pc, #0x50]'], 'literal': {'address': '0x469624', 'value': '0x14766fc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x4695d6', 'ldr', 'r0, [pc, #0x50]'], 'literal': {'address': '0x469628', 'value': '0x1476700', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x4695de', 'ldr', 'r3, [pc, #0x4c]'], 'literal': {'address': '0x46962c', 'value': '0x13f19a4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x13f19a4', 'value': '0x87017b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19a8', 'value': '0x1428403', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19ac', 'value': '0x878404', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19b0', 'value': '0xffffffff', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19b4', 'value': '0x4f00634f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19b8', 'value': '0x674f0064', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19bc', 'value': '0x664f00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19c0', 'value': '0x50006350', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4695e2', 'ldr', 'r2, [pc, #0x4c]'], 'literal': {'address': '0x469630', 'value': '0x467d7b', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x467d7a', 'value': '0x2000b580', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x467d7e', 'value': '0xf240b082', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x467d82', 'value': '0x4602513b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x467d86', 'value': '0x4603af02', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x467d8a', 'value': '0xf7ff9000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x467d8e', 'value': '0x46bdffd8', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x467d92', 'value': '0x2200bd80', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x467d96', 'value': '0x31fff04f', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x469604', 'ldr', 'r3, [pc, #0x2c]'], 'literal': {'address': '0x469634', 'value': '0xf8ec6e', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8ec6e', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec72', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec76', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec7a', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec7e', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec82', 'value': '0x696e6920', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec86', 'value': '0x6c616974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec8a', 'value': '0x28657a69', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x468e68', 'outside bound']]
```asm
0x4695cc push {r4, r5, r7, lr}
0x4695ce sub sp, #8
0x4695d0 ldr r5, [pc, #0x50]
0x4695d2 movs r4, #0
0x4695d4 add r7, sp, #8
0x4695d6 ldr r0, [pc, #0x50]
0x4695d8 str r4, [r5]
0x4695da bl #0x4691a8
0x4695de ldr r3, [pc, #0x4c]
0x4695e0 mov r1, r5
0x4695e2 ldr r2, [pc, #0x4c]
0x4695e4 ldr r0, [r3]
0x4695e6 mov r3, r4
0x4695e8 blx #0x191494
0x4695ec mov r5, r0
0x4695ee cbz r0, #0x46960e
0x4695f0 movs r0, #1
0x4695f2 movs r1, #0x26
0x4695f4 mov r2, r5
0x4695f6 mov r3, r4
0x4695f8 str r4, [sp]
0x4695fa bl #0x467d40
0x4695fe movs r0, #1
0x469600 movs r1, #0xa
0x469602 mov r2, r4
0x469604 ldr r3, [pc, #0x2c]
0x469606 str r5, [sp]
0x469608 blx #0x1911b8
0x46960c b #0x46961a
0x46960e bl #0x46941c
0x469612 bl #0x468488
0x469616 bl #0x4687a4
0x46961a mov sp, r7
0x46961c pop.w {r4, r5, r7, lr}
0x469620 b.w #0x468e68
```
### callee_0x45ebac
- Calls: [{'site': '0x45ebb6', 'target': '0x199360', 'plt': {'slot': '0x13df7c4', 'symbol': 'pthread_mutex_init'}, 'kind': 'blx'}, {'site': '0x45ebc0', 'target': '0x45e9fc', 'plt': None, 'kind': 'bl'}, {'site': '0x45ebce', 'target': '0x191494', 'plt': {'slot': '0x13dd0b4', 'symbol': 'osal_reg_sync_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x45ebe2', 'target': '0x45e3ec', 'plt': None, 'kind': 'bl'}, {'site': '0x45ebf0', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x45ebbe', 'str', 'r4, [r3]'], ['0x45ebde', 'str', 'r4, [sp]'], ['0x45ebe0', 'str', 'r4, [sp, #4]'], ['0x45ebee', 'str', 'r5, [sp]']]
- Selector 8 immediates: [['0x45ebae', 'sub', 'sp, #8'], ['0x45ebb4', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x45ebb2', 'ldr', 'r0, [pc, #0x44]'], 'literal': {'address': '0x45ebf8', 'value': '0x14766b4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x45ebba', 'ldr', 'r3, [pc, #0x40]'], 'literal': {'address': '0x45ebfc', 'value': '0x14766b0', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x45ebc4', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x45ec00', 'value': '0x13f1984', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x13f1984', 'value': '0x870136', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1988', 'value': '0x12282f6', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f198c', 'value': '0x8702f3', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1990', 'value': '0x101', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1994', 'value': '0x18b04dc', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1998', 'value': '0x8704dd', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f199c', 'value': '0xffffffff', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19a0', 'value': '0xcf016d', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x45ebc6', 'ldr', 'r1, [pc, #0x3c]'], 'literal': {'address': '0x45ec04', 'value': '0x14766ac', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x45ebc8', 'ldr', 'r2, [pc, #0x3c]'], 'literal': {'address': '0x45ec08', 'value': '0x45eddd', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x45eddc', 'value': '0x4ff0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x45ede0', 'value': '0x4604b087', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x45ede4', 'value': '0xf7ffaf02', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x45ede8', 'value': '0xf7fffb81', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x45edec', 'value': '0x2c00fe07', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x45edf0', 'value': '0x80e8f000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x45edf4', 'value': '0xf5312014', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x45edf8', 'value': '0x4621eb2e', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x45ebec', 'ldr', 'r3, [pc, #0x1c]'], 'literal': {'address': '0x45ec0c', 'value': '0xf8b425', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8b424', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8b428', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8b42c', 'value': '0x47564c53', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8b430', 'value': '0x4154535f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8b434', 'value': '0x5d535554', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8b438', 'value': '0x696e6920', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8b43c', 'value': '0x6c616974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8b440', 'value': '0x28657a69', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x45ebf6', 'pop']]
```asm
0x45ebac push {r4, r5, r7, lr}
0x45ebae sub sp, #8
0x45ebb0 movs r1, #0
0x45ebb2 ldr r0, [pc, #0x44]
0x45ebb4 add r7, sp, #8
0x45ebb6 blx #0x199360
0x45ebba ldr r3, [pc, #0x40]
0x45ebbc movs r4, #0
0x45ebbe str r4, [r3]
0x45ebc0 bl #0x45e9fc
0x45ebc4 ldr r3, [pc, #0x38]
0x45ebc6 ldr r1, [pc, #0x3c]
0x45ebc8 ldr r2, [pc, #0x3c]
0x45ebca ldr r0, [r3]
0x45ebcc mov r3, r4
0x45ebce blx #0x191494
0x45ebd2 mov r5, r0
0x45ebd4 cbz r0, #0x45ebf4
0x45ebd6 movs r0, #1
0x45ebd8 movs r1, #0x24
0x45ebda mov r2, r5
0x45ebdc mov r3, r4
0x45ebde str r4, [sp]
0x45ebe0 str r4, [sp, #4]
0x45ebe2 bl #0x45e3ec
0x45ebe6 movs r0, #1
0x45ebe8 movs r1, #0xa
0x45ebea mov r2, r4
0x45ebec ldr r3, [pc, #0x1c]
0x45ebee str r5, [sp]
0x45ebf0 blx #0x1911b8
0x45ebf4 mov sp, r7
0x45ebf6 pop {r4, r5, r7, pc}
```
### callee_0x4982e4
- Calls: [{'site': '0x4982ea', 'target': '0x498004', 'plt': None, 'kind': 'bl'}, {'site': '0x4982fa', 'target': '0x497fcc', 'plt': None, 'kind': 'bl'}, {'site': '0x498308', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x49830c', 'target': '0x498024', 'plt': None, 'kind': 'bl'}, {'site': '0x49831c', 'target': '0x497fcc', 'plt': None, 'kind': 'bl'}, {'site': '0x49832a', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x49832e', 'target': '0x497fac', 'plt': None, 'kind': 'bl'}, {'site': '0x49833e', 'target': '0x497fcc', 'plt': None, 'kind': 'bl'}, {'site': '0x49834c', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x498306', 'str', 'r4, [sp]'], ['0x498328', 'str', 'r4, [sp]'], ['0x49834a', 'str', 'r4, [sp]']]
- Selector 8 immediates: [['0x4982e8', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x498304', 'ldr', 'r3, [pc, #0x50]'], 'literal': {'address': '0x498358', 'value': '0xf9d786', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9d786', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d78a', 'value': '0x505f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d78e', 'value': '0x495f5257', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d792', 'value': '0x5d4f464e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d796', 'value': '0x696e6920', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d79a', 'value': '0x6c616974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d79e', 'value': '0x28657a69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d7a2', 'value': '0x65522029', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x498326', 'ldr', 'r3, [pc, #0x34]'], 'literal': {'address': '0x49835c', 'value': '0xf9d7c1', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9d7c0', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d7c4', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d7c8', 'value': '0x5f525750', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d7cc', 'value': '0x4f464e49', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d7d0', 'value': '0x6e69205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d7d4', 'value': '0x61697469', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d7d8', 'value': '0x657a696c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d7dc', 'value': '0x52202928', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x498348', 'ldr', 'r3, [pc, #0x14]'], 'literal': {'address': '0x498360', 'value': '0xf9d7fd', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9d7fc', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d800', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d804', 'value': '0x5f525750', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d808', 'value': '0x4f464e49', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d80c', 'value': '0x6e69205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d810', 'value': '0x61697469', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d814', 'value': '0x657a696c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d818', 'value': '0x52202928', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x498356', 'pop']]
```asm
0x4982e4 push {r4, r7, lr}
0x4982e6 sub sp, #0xc
0x4982e8 add r7, sp, #8
0x4982ea bl #0x498004
0x4982ee mov r4, r0
0x4982f0 cbz r0, #0x49830c
0x4982f2 movs r0, #1
0x4982f4 movs r1, #0x22
0x4982f6 mov r2, r4
0x4982f8 movs r3, #0
0x4982fa bl #0x497fcc
0x4982fe movs r0, #1
0x498300 movs r1, #0xa
0x498302 movs r2, #0
0x498304 ldr r3, [pc, #0x50]
0x498306 str r4, [sp]
0x498308 blx #0x1911b8
0x49830c bl #0x498024
0x498310 mov r4, r0
0x498312 cbz r0, #0x49832e
0x498314 movs r0, #1
0x498316 movs r1, #0x29
0x498318 mov r2, r4
0x49831a movs r3, #0
0x49831c bl #0x497fcc
0x498320 movs r0, #1
0x498322 movs r1, #0xa
0x498324 movs r2, #0
0x498326 ldr r3, [pc, #0x34]
0x498328 str r4, [sp]
0x49832a blx #0x1911b8
0x49832e bl #0x497fac
0x498332 mov r4, r0
0x498334 cbz r0, #0x498350
0x498336 movs r0, #1
0x498338 movs r1, #0x30
0x49833a mov r2, r4
0x49833c movs r3, #0
0x49833e bl #0x497fcc
0x498342 movs r0, #1
0x498344 movs r1, #0xa
0x498346 movs r2, #0
0x498348 ldr r3, [pc, #0x14]
0x49834a str r4, [sp]
0x49834c blx #0x1911b8
0x498350 add.w r7, r7, #4
0x498354 mov sp, r7
0x498356 pop {r4, r7, pc}
```
### callee_0x4926d4
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x4926da', 'ldr', 'r1, [pc, #8]'], 'literal': {'address': '0x4926e4', 'value': '0x4926a9', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x4926a8', 'value': '0x22014b08', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4926ac', 'value': '0xaf00b580', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4926b0', 'value': '0x49076818', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4926b4', 'value': '0xf17df25c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4926b8', 'value': '0x2102b938', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4926bc', 'value': '0xf0394804', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4926c0', 'value': '0xe8bdfd2d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4926c4', 'value': '0xf0394080', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x190208', 'outside bound']]
```asm
0x4926d4 push {r7, lr}
0x4926d6 movs r0, #0
0x4926d8 add r7, sp, #0
0x4926da ldr r1, [pc, #8]
0x4926dc pop.w {r7, lr}
0x4926e0 b.w #0x190208
```
### callee_0x45250c
- Calls: [{'site': '0x452518', 'target': '0x44faa8', 'plt': None, 'kind': 'bl'}, {'site': '0x452522', 'target': '0x190454', 'plt': {'slot': '0x13dcba8', 'symbol': '_Znwj'}, 'kind': 'blx'}, {'site': '0x45252a', 'target': '0x4523b8', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x45252e', 'str', 'r4, [r5]']]
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x452512', 'ldr', 'r5, [pc, #0x30]'], 'literal': {'address': '0x452544', 'value': '0x1476240', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x44faa8', 'outside bound']]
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
### callee_0x490f38
- Calls: [{'site': '0x490f48', 'target': '0x191494', 'plt': {'slot': '0x13dd0b4', 'symbol': 'osal_reg_sync_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x490f58', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x490f4e', 'str', 'r0, [sp]']]
- Selector 8 immediates: [['0x490f3a', 'sub', 'sp, #8'], ['0x490f40', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x490f3c', 'ldr', 'r3, [pc, #0x20]'], 'literal': {'address': '0x490f60', 'value': '0x13f1a7c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x13f1a7c', 'value': '0x870134', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1a80', 'value': '0x104823f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1a84', 'value': '0x1048240', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1a88', 'value': '0x164845a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1a8c', 'value': '0x8701d8', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1a90', 'value': '0xc881bb', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1a94', 'value': '0x9c015b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1a98', 'value': '0x87018a', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x490f3e', 'ldr', 'r1, [pc, #0x24]'], 'literal': {'address': '0x490f64', 'value': '0x1476764', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x490f42', 'ldr', 'r2, [pc, #0x24]'], 'literal': {'address': '0x490f68', 'value': '0x490cfd', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x490cfc', 'value': '0xb083b5f0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x490d00', 'value': '0xaf024602', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x490d04', 'value': '0xf0002800', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x490d08', 'value': '0x680680a5', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x490d0c', 'value': '0xf0002e00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x490d10', 'value': '0x4630809c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x490d14', 'value': '0xecd4f505', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x490d18', 'value': '0x42984b67', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x490f56', 'ldr', 'r3, [pc, #0x14]'], 'literal': {'address': '0x490f6c', 'value': '0xf9a2a9', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9a2a8', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9a2ac', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9a2b0', 'value': '0x205d4244', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9a2b4', 'value': '0x74696e69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9a2b8', 'value': '0x696c6169', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9a2bc', 'value': '0x6520657a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9a2c0', 'value': '0x726f7272', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9a2c4', 'value': '0x655f6c20', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x490f5e', 'pop']]
```asm
0x490f38 push {r7, lr}
0x490f3a sub sp, #8
0x490f3c ldr r3, [pc, #0x20]
0x490f3e ldr r1, [pc, #0x24]
0x490f40 add r7, sp, #8
0x490f42 ldr r2, [pc, #0x24]
0x490f44 ldr r0, [r3]
0x490f46 movs r3, #0
0x490f48 blx #0x191494
0x490f4c cbz r0, #0x490f5c
0x490f4e str r0, [sp]
0x490f50 movs r1, #0xa
0x490f52 movs r0, #1
0x490f54 movs r2, #0
0x490f56 ldr r3, [pc, #0x14]
0x490f58 blx #0x1911b8
0x490f5c mov sp, r7
0x490f5e pop {r7, pc}
```
### callee_0x495578
- Calls: [{'site': '0x495586', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x495594', 'target': '0x191938', 'plt': {'slot': '0x13dd224', 'symbol': 'osal_reg_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x4955a4', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x4955a8', 'target': '0x4954ac', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x49559a', 'str', 'r0, [sp]']]
- Selector 8 immediates: [['0x49557a', 'sub', 'sp, #8'], ['0x495584', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x495582', 'ldr', 'r3, [pc, #0x3c]'], 'literal': {'address': '0x4955c0', 'value': '0xf9d165', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9d164', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d168', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d16c', 'value': '0x5d434543', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d170', 'value': '0x696e6920', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d174', 'value': '0x6c616974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d178', 'value': '0x20657a69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d17c', 'value': '0x5b006e69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d180', 'value': '0x50505257', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x49558a', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x4955c4', 'value': '0x13f1a98', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x13f1a98', 'value': '0x87018a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1a9c', 'value': '0x870235', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aa0', 'value': '0x870236', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aa4', 'value': '0x870237', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aa8', 'value': '0x1001', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aac', 'value': '0x9', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1ab0', 'value': '0x2c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1ab4', 'value': '0x1002', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x49558c', 'ldr', 'r1, [pc, #0x38]'], 'literal': {'address': '0x4955c8', 'value': '0x14767a0', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x49558e', 'ldr', 'r2, [pc, #0x3c]'], 'literal': {'address': '0x4955cc', 'value': '0x494d9d', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x494d9c', 'value': '0x41f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x494da0', 'value': '0x4604b082', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x494da4', 'value': '0xaf022003', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x494da8', 'value': '0x2200210a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x494dac', 'value': '0xf4fc4b5b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x494db0', 'value': '0x2c00ea04', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x494db4', 'value': '0x809af000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x494db8', 'value': '0xf2488863', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4955a2', 'ldr', 'r3, [pc, #0x2c]'], 'literal': {'address': '0x4955d0', 'value': '0xf9cc62', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9cc62', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9cc66', 'value': '0x435f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9cc6a', 'value': '0x205d4345', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9cc6e', 'value': '0x74696e69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9cc72', 'value': '0x696c6169', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9cc76', 'value': '0x2928657a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9cc7a', 'value': '0x72726520', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9cc7e', 'value': '0x253a726f', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4955b2', 'ldr', 'r3, [pc, #0x20]'], 'literal': {'address': '0x4955d4', 'value': '0xf9d17f', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9d17e', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d182', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d186', 'value': '0x5d434543', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d18a', 'value': '0x696e6920', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d18e', 'value': '0x6c616974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d192', 'value': '0x20657a69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d196', 'value': '0x74756f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d19a', 'value': '0x0', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x1911b4', 'outside bound']]
```asm
0x495578 push {r7, lr}
0x49557a sub sp, #8
0x49557c movs r0, #4
0x49557e movs r1, #0xa
0x495580 movs r2, #0
0x495582 ldr r3, [pc, #0x3c]
0x495584 add r7, sp, #8
0x495586 blx #0x1911b8
0x49558a ldr r3, [pc, #0x38]
0x49558c ldr r1, [pc, #0x38]
0x49558e ldr r2, [pc, #0x3c]
0x495590 ldr r0, [r3]
0x495592 movs r3, #0
0x495594 blx #0x191938
0x495598 cbz r0, #0x4955a8
0x49559a str r0, [sp]
0x49559c movs r1, #0xa
0x49559e movs r0, #1
0x4955a0 movs r2, #0
0x4955a2 ldr r3, [pc, #0x2c]
0x4955a4 blx #0x1911b8
0x4955a8 bl #0x4954ac
0x4955ac movs r0, #4
0x4955ae movs r1, #0xa
0x4955b0 movs r2, #0
0x4955b2 ldr r3, [pc, #0x20]
0x4955b4 mov sp, r7
0x4955b6 pop.w {r7, lr}
0x4955ba b.w #0x1911b4
```
### callee_0x458490
- Calls: [{'site': '0x4584a0', 'target': '0x191494', 'plt': {'slot': '0x13dd0b4', 'symbol': 'osal_reg_sync_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x4584b2', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x4584bc', 'target': '0x45827c', 'plt': None, 'kind': 'bl'}, {'site': '0x4584ca', 'target': '0x191494', 'plt': {'slot': '0x13dd0b4', 'symbol': 'osal_reg_sync_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x4584dc', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x4584a8', 'str', 'r0, [sp]'], ['0x4584d2', 'str', 'r0, [sp]']]
- Selector 8 immediates: [['0x458498', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x458494', 'ldr', 'r3, [pc, #0x64]'], 'literal': {'address': '0x4584fc', 'value': '0x13f195c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x13f195c', 'value': '0xa00210', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1960', 'value': '0xa00420', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1964', 'value': '0xa00214', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1968', 'value': '0xa00212', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f196c', 'value': '0x87020d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1970', 'value': '0xa00215', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1974', 'value': '0x870426', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1978', 'value': '0xa00211', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x458496', 'ldr', 'r1, [pc, #0x68]'], 'literal': {'address': '0x458500', 'value': '0x14766a0', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x45849a', 'ldr', 'r2, [pc, #0x68]'], 'literal': {'address': '0x458504', 'value': '0x45832d', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x45832c', 'value': '0x41f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458330', 'value': '0xaf004604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458334', 'value': '0x6803b318', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458338', 'value': '0x203f242', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x45833c', 'value': '0xd01c4293', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458340', 'value': '0x3a02dc08', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458344', 'value': '0xd0144293', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458348', 'value': '0xf5b3dc15', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4584b0', 'ldr', 'r3, [pc, #0x54]'], 'literal': {'address': '0x458508', 'value': '0xf8894c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8894c', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88950', 'value': '0x475f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88954', 'value': '0x205d4f45', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88958', 'value': '0x20535047', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8895c', 'value': '0x69746f4e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88960', 'value': '0x6d207966', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88964', 'value': '0x715f6773', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88968', 'value': '0x65756575', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4584c0', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x45850c', 'value': '0x13f1978', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x13f1978', 'value': '0xa00211', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f197c', 'value': '0xa00213', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1980', 'value': '0xae8114', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1984', 'value': '0x870136', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1988', 'value': '0x12282f6', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f198c', 'value': '0x8702f3', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1990', 'value': '0x101', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1994', 'value': '0x18b04dc', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4584c2', 'ldr', 'r1, [pc, #0x4c]'], 'literal': {'address': '0x458510', 'value': '0x14766a4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x4584c4', 'ldr', 'r2, [pc, #0x3c]'], 'literal': {'address': '0x458504', 'value': '0x45832d', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x45832c', 'value': '0x41f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458330', 'value': '0xaf004604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458334', 'value': '0x6803b318', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458338', 'value': '0x203f242', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x45833c', 'value': '0xd01c4293', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458340', 'value': '0x3a02dc08', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458344', 'value': '0xd0144293', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x458348', 'value': '0xf5b3dc15', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4584da', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x458514', 'value': '0xf88980', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf88980', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88984', 'value': '0x475f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88988', 'value': '0x205d4f45', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8898c', 'value': '0x53504d43', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88990', 'value': '0x746f4e20', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88994', 'value': '0x20796669', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88998', 'value': '0x5f67736d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8899c', 'value': '0x75657571', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x45827c', 'outside bound'], ['0x4584fa', 'pop']]
```asm
0x458490 push {r4, r7, lr}
0x458492 sub sp, #0xc
0x458494 ldr r3, [pc, #0x64]
0x458496 ldr r1, [pc, #0x68]
0x458498 add r7, sp, #8
0x45849a ldr r2, [pc, #0x68]
0x45849c ldr r0, [r3]
0x45849e movs r3, #0
0x4584a0 blx #0x191494
0x4584a4 mov r4, r0
0x4584a6 cbz r0, #0x4584c0
0x4584a8 str r0, [sp]
0x4584aa movs r1, #0xa
0x4584ac movs r0, #1
0x4584ae movs r2, #0
0x4584b0 ldr r3, [pc, #0x54]
0x4584b2 blx #0x1911b8
0x4584b6 movs r0, #1
0x4584b8 movs r1, #0x27
0x4584ba mov r2, r4
0x4584bc bl #0x45827c
0x4584c0 ldr r3, [pc, #0x48]
0x4584c2 ldr r1, [pc, #0x4c]
0x4584c4 ldr r2, [pc, #0x3c]
0x4584c6 ldr r0, [r3]
0x4584c8 movs r3, #0
0x4584ca blx #0x191494
0x4584ce mov r4, r0
0x4584d0 cbz r0, #0x4584f4
0x4584d2 str r0, [sp]
0x4584d4 movs r1, #0xa
0x4584d6 movs r0, #1
0x4584d8 movs r2, #0
0x4584da ldr r3, [pc, #0x38]
0x4584dc blx #0x1911b8
0x4584e0 movs r0, #1
0x4584e2 movs r1, #0x2d
0x4584e4 mov r2, r4
0x4584e6 add.w r7, r7, #4
0x4584ea mov sp, r7
0x4584ec pop.w {r4, r7, lr}
0x4584f0 b.w #0x45827c
0x4584f4 add.w r7, r7, #4
0x4584f8 mov sp, r7
0x4584fa pop {r4, r7, pc}
```
### callee_0x47b8c8
- Calls: [{'site': '0x47b8da', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x47b8de', 'target': '0x47b7dc', 'plt': None, 'kind': 'bl'}, {'site': '0x47b8e2', 'target': '0x47b734', 'plt': None, 'kind': 'bl'}, {'site': '0x47b8f0', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x47b8d8', 'str', 'r4, [sp]'], ['0x47b8ee', 'str', 'r4, [sp]']]
- Selector 8 immediates: [['0x47b8d4', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x47b8cc', 'ldr', 'r4, [pc, #0x2c]'], 'literal': {'address': '0x47b8fc', 'value': '0xf90ce7', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf90ce6', 'value': '0x696e6900', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90cea', 'value': '0x6c616974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90cee', 'value': '0x657a69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90cf2', 'value': '0x53746567', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90cf6', 'value': '0x64657661', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90cfa', 'value': '0x754e7041', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90cfe', 'value': '0x6572006d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90d02', 'value': '0x64616f6c', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x47b8d2', 'ldr', 'r3, [pc, #0x2c]'], 'literal': {'address': '0x47b900', 'value': '0xf90ed6', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf90ed6', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90eda', 'value': '0x4e5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90ede', 'value': '0x535f5445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90ee2', 'value': '0x205d4356', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90ee6', 'value': '0x69207325', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90eea', 'value': '0x575b006e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90eee', 'value': '0x52505052', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90ef2', 'value': '0x54454e5f', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x47b8ec', 'ldr', 'r3, [pc, #0x14]'], 'literal': {'address': '0x47b904', 'value': '0xf90f67', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf90f66', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90f6a', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90f6e', 'value': '0x5f54454e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90f72', 'value': '0x5d435653', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90f76', 'value': '0x20732520', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90f7a', 'value': '0x74756f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90f7e', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf90f82', 'value': '0x4e5f5250', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x47b8fa', 'pop']]
```asm
0x47b8c8 push {r4, r7, lr}
0x47b8ca sub sp, #0xc
0x47b8cc ldr r4, [pc, #0x2c]
0x47b8ce movs r1, #0xa
0x47b8d0 movs r2, #0
0x47b8d2 ldr r3, [pc, #0x2c]
0x47b8d4 add r7, sp, #8
0x47b8d6 movs r0, #4
0x47b8d8 str r4, [sp]
0x47b8da blx #0x1911b8
0x47b8de bl #0x47b7dc
0x47b8e2 bl #0x47b734
0x47b8e6 movs r0, #4
0x47b8e8 movs r1, #0xa
0x47b8ea movs r2, #0
0x47b8ec ldr r3, [pc, #0x14]
0x47b8ee str r4, [sp]
0x47b8f0 blx #0x1911b8
0x47b8f4 add.w r7, r7, #4
0x47b8f8 mov sp, r7
0x47b8fa pop {r4, r7, pc}
```
### callee_0x476ef4
- Calls: [{'site': '0x476f0c', 'target': '0x493ec4', 'plt': None, 'kind': 'bl'}, {'site': '0x476f1c', 'target': '0x190454', 'plt': {'slot': '0x13dcba8', 'symbol': '_Znwj'}, 'kind': 'blx'}, {'site': '0x476f2a', 'target': '0x476dc0', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x476f26', 'str', 'r6, [sp]'], ['0x476f2e', 'str.w', 'r4, [sl]']]
- Selector 8 immediates: [['0x476efa', 'sub', 'sp, #8'], ['0x476f00', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x476f10', 'ldr', 'r3, [pc, #0x3c]'], 'literal': {'address': '0x476f50', 'value': '0x1476724', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x456364', 'outside bound'], ['0x476f4a', 'pop.w']]
```asm
0x476ef4 push.w {r4, r5, r6, r7, r8, sb, sl, lr}
0x476ef8 mov r8, r1
0x476efa sub sp, #8
0x476efc movs r1, #0
0x476efe mov r5, r0
0x476f00 add r7, sp, #8
0x476f02 mov sb, r2
0x476f04 mov r6, r3
0x476f06 mov r2, r1
0x476f08 mov r3, r1
0x476f0a movs r0, #2
0x476f0c bl #0x493ec4
0x476f10 ldr r3, [pc, #0x3c]
0x476f12 mov sl, r3
0x476f14 ldr r2, [r3]
0x476f16 cbnz r2, #0x476f48
0x476f18 mov.w r0, #0x590
0x476f1c blx #0x190454
0x476f20 mov r1, r5
0x476f22 mov r2, r8
0x476f24 mov r3, sb
0x476f26 str r6, [sp]
0x476f28 mov r4, r0
0x476f2a bl #0x476dc0
0x476f2e str.w r4, [sl]
0x476f32 mov r0, r4
0x476f34 mov sp, r7
0x476f36 pop.w {r4, r5, r6, r7, r8, sb, sl, lr}
0x476f3a b.w #0x456364
0x476f48 mov sp, r7
0x476f4a pop.w {r4, r5, r6, r7, r8, sb, sl, pc}
```
### callee_0x471764
- Calls: [{'site': '0x47177e', 'target': '0x470844', 'plt': None, 'kind': 'bl'}, {'site': '0x47178c', 'target': '0x190454', 'plt': {'slot': '0x13dcba8', 'symbol': '_Znwj'}, 'kind': 'blx'}, {'site': '0x471798', 'target': '0x4716a0', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x47177a', 'str', 'r0, [sp]'], ['0x47177c', 'str', 'r0, [sp, #4]'], ['0x47179c', 'str.w', 'r4, [sb]']]
- Selector 8 immediates: [['0x471770', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x471782', 'ldr', 'r3, [pc, #0x40]'], 'literal': {'address': '0x4717c4', 'value': '0x1476720', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x460544', 'outside bound'], ['0x4717c0', 'pop.w']]
```asm
0x471764 push.w {r4, r5, r6, r7, r8, sb, lr}
0x471768 mov r6, r0
0x47176a sub sp, #0xc
0x47176c movs r0, #0
0x47176e mov r3, r0
0x471770 add r7, sp, #8
0x471772 mov r5, r1
0x471774 mov r8, r2
0x471776 movs r1, #0x1d
0x471778 mov r2, r0
0x47177a str r0, [sp]
0x47177c str r0, [sp, #4]
0x47177e bl #0x470844
0x471782 ldr r3, [pc, #0x40]
0x471784 mov sb, r3
0x471786 ldr r2, [r3]
0x471788 cbnz r2, #0x4717ba
0x47178a movs r0, #0x5c
0x47178c blx #0x190454
0x471790 mov r1, r6
0x471792 mov r2, r5
0x471794 mov r3, r8
0x471796 mov r4, r0
0x471798 bl #0x4716a0
0x47179c str.w r4, [sb]
0x4717a0 mov r0, r4
0x4717a2 add.w r7, r7, #4
0x4717a6 mov sp, r7
0x4717a8 pop.w {r4, r5, r6, r7, r8, sb, lr}
0x4717ac b.w #0x460544
0x4717ba add.w r7, r7, #4
0x4717be mov sp, r7
0x4717c0 pop.w {r4, r5, r6, r7, r8, sb, pc}
```
### callee_0x48daa8
- Calls: [{'site': '0x48daae', 'target': '0x4528e0', 'plt': None, 'kind': 'bl'}, {'site': '0x48dab4', 'target': '0x4528e0', 'plt': None, 'kind': 'bl'}, {'site': '0x48dab8', 'target': '0x48da08', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x48daac', 'ldr', 'r0, [pc, #0x14]'], 'literal': {'address': '0x48dac4', 'value': '0x147674c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x48dab2', 'ldr', 'r0, [pc, #0x14]'], 'literal': {'address': '0x48dac8', 'value': '0x1476734', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x48d990', 'outside bound']]
```asm
0x48daa8 push {r7, lr}
0x48daaa add r7, sp, #0
0x48daac ldr r0, [pc, #0x14]
0x48daae bl #0x4528e0
0x48dab2 ldr r0, [pc, #0x14]
0x48dab4 bl #0x4528e0
0x48dab8 bl #0x48da08
0x48dabc pop.w {r7, lr}
0x48dac0 b.w #0x48d990
```
### callee_0x466abc
- Calls: [{'site': '0x466acc', 'target': '0x191938', 'plt': {'slot': '0x13dd224', 'symbol': 'osal_reg_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x466ae2', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x466af0', 'target': '0x466a80', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x466aee', 'str', 'r3, [sp]']]
- Selector 8 immediates: [['0x466ac4', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x466ac0', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x466afc', 'value': '0x13f1998', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x13f1998', 'value': '0x8704dd', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f199c', 'value': '0xffffffff', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19a0', 'value': '0xcf016d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19a4', 'value': '0x87017b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19a8', 'value': '0x1428403', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19ac', 'value': '0x878404', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19b0', 'value': '0xffffffff', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f19b4', 'value': '0x4f00634f', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x466ac2', 'ldr', 'r1, [pc, #0x3c]'], 'literal': {'address': '0x466b00', 'value': '0x14766e8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x466ac6', 'ldr', 'r2, [pc, #0x3c]'], 'literal': {'address': '0x466b04', 'value': '0x466d21', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x466d20', 'value': '0x41f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x466d24', 'value': '0x4c76b086', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x466d28', 'value': '0xaf044605', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x466d2c', 'value': '0x210a2004', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x466d30', 'value': '0x4b742200', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x466d34', 'value': '0xf52a9400', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x466d38', 'value': '0x2d00ea40', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x466d3c', 'value': '0x80d3f000', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x466ad4', 'ldr', 'r3, [pc, #0x30]'], 'literal': {'address': '0x466b08', 'value': '0xf8db28', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8db28', 'value': '0x74696e69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8db2c', 'value': '0x696c6169', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8db30', 'value': '0x5b00657a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8db34', 'value': '0x50505257', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8db38', 'value': '0x57505f52', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8db3c', 'value': '0x474d5f52', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8db40', 'value': '0x6d205d52', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8db44', 'value': '0x62437373', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x466ae0', 'ldr', 'r3, [pc, #0x28]'], 'literal': {'address': '0x466b0c', 'value': '0xf8d6ae', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8d6ae', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d6b2', 'value': '0x445f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d6b6', 'value': '0x48545045', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d6ba', 'value': '0x5541475f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d6be', 'value': '0x205d4547', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d6c2', 'value': '0x203a7325', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d6c6', 'value': '0x6c61734f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8d6ca', 'value': '0x20727245', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x466afa', 'pop']]
```asm
0x466abc push {r4, r7, lr}
0x466abe sub sp, #0xc
0x466ac0 ldr r3, [pc, #0x38]
0x466ac2 ldr r1, [pc, #0x3c]
0x466ac4 add r7, sp, #8
0x466ac6 ldr r2, [pc, #0x3c]
0x466ac8 ldr r0, [r3]
0x466aca movs r3, #0
0x466acc blx #0x191938
0x466ad0 mov r4, r0
0x466ad2 cbz r0, #0x466af4
0x466ad4 ldr r3, [pc, #0x30]
0x466ad6 movs r0, #1
0x466ad8 movs r1, #0xa
0x466ada movs r2, #0
0x466adc stm.w sp, {r3, r4}
0x466ae0 ldr r3, [pc, #0x28]
0x466ae2 blx #0x1911b8
0x466ae6 movs r3, #0
0x466ae8 movs r0, #1
0x466aea movs r1, #0x1b
0x466aec mov r2, r4
0x466aee str r3, [sp]
0x466af0 bl #0x466a80
0x466af4 add.w r7, r7, #4
0x466af8 mov sp, r7
0x466afa pop {r4, r7, pc}
```
### callee_0x450c48
- Calls: [{'site': '0x450c54', 'target': '0x19320c', 'plt': {'slot': '0x13dd9c4', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x450c5e', 'target': '0x450c36', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x450c5c', 'str', 'r3, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450c64', 'pop']]
```asm
0x450c48 push {r3, r4, r7, lr}
0x450c4a mov r4, r0
0x450c4c add r7, sp, #0
0x450c4e movs r1, #0
0x450c50 movs r2, #0x10
0x450c52 adds r0, #4
0x450c54 blx #0x19320c
0x450c58 movs r3, #0
0x450c5a mov r0, r4
0x450c5c str r3, [r4, #0x14]
0x450c5e bl #0x450c36
0x450c62 mov r0, r4
0x450c64 pop {r3, r4, r7, pc}
```
### callee_0x450418
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x45041e', 'pop']]
```asm
0x450418 push {r7, lr}
0x45041a add r7, sp, #0
0x45041c ldr r0, [r0, #0xc]
0x45041e pop {r7, pc}
```
### callee_0x450420
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450426', 'pop']]
```asm
0x450420 push {r7, lr}
0x450422 add r7, sp, #0
0x450424 ldr r0, [r0, #8]
0x450426 pop {r7, pc}
```
### callee_0x451e94
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x19203c', 'outside bound']]
```asm
0x451e78 push {r7, lr}
0x451e7a mov r0, r1
0x451e7c add r7, sp, #0
0x451e7e pop.w {r7, lr}
0x451e82 b.w #0x19203c
0x451e86 push {r7, lr}
0x451e88 movs r2, #1
0x451e8a add r7, sp, #0
0x451e8c pop.w {r7, lr}
0x451e90 b.w #0x451e78
0x451e94 push {r7, lr}
0x451e96 add r7, sp, #0
0x451e98 pop.w {r7, lr}
0x451e9c b.w #0x451e86
```
### callee_0x45057e
- Calls: []
- Stores: [['0x450582', 'str', 'r1, [r0]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450584', 'pop']]
```asm
0x45057e push {r7, lr}
0x450580 add r7, sp, #0
0x450582 str r1, [r0]
0x450584 pop {r7, pc}
```
### callee_0x451214
- Calls: [{'site': '0x45121a', 'target': '0x45120c', 'plt': None, 'kind': 'bl'}, {'site': '0x451222', 'target': '0x450948', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: [['0x451216', 'sub', 'sp, #8'], ['0x451226', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x45122c', 'pop']]
```asm
0x451214 push {r7, lr}
0x451216 sub sp, #8
0x451218 add r7, sp, #0
0x45121a bl #0x45120c
0x45121e mov r1, r0
0x451220 adds r0, r7, #4
0x451222 bl #0x450948
0x451226 add.w r7, r7, #8
0x45122a mov sp, r7
0x45122c pop {r7, pc}
```
### callee_0x4511ea
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4511f0', 'pop']]
```asm
0x4511ea push {r7, lr}
0x4511ec adds r0, #0x10
0x4511ee add r7, sp, #0
0x4511f0 pop {r7, pc}
```
### callee_0x450948
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x45094e', 'pop']]
```asm
0x450948 push {r7, lr}
0x45094a mov r0, r1
0x45094c add r7, sp, #0
0x45094e pop {r7, pc}
```
### callee_0x44f9d8
- Calls: [{'site': '0x44f9fe', 'target': '0x1964f8', 'plt': {'slot': '0x13de978', 'symbol': 'memcpy'}, 'kind': 'blx'}]
- Stores: [['0x44f9e2', 'str', 'r2, [r7, #4]'], ['0x44f9e6', 'strb', 'r2, [r7]'], ['0x44f9ea', 'strb', 'r2, [r7, #1]'], ['0x44f9f0', 'strb', 'r2, [r7, #2]'], ['0x44f9f4', 'strb', 'r2, [r7, #3]'], ['0x44f9f8', 'strb', 'r2, [r7, #4]'], ['0x44f9fc', 'strb', 'r3, [r7, #5]']]
- Selector 8 immediates: [['0x44f9da', 'sub', 'sp, #8'], ['0x44f9f6', 'asrs', 'r2, r3, #8'], ['0x44fa02', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x44fa08', 'pop']]
```asm
0x44f9d8 push {r7, lr}
0x44f9da sub sp, #8
0x44f9dc add r7, sp, #0
0x44f9de movs r2, #0
0x44f9e0 mov r1, r7
0x44f9e2 str r2, [r7, #4]
0x44f9e4 ldrb r2, [r0, #5]
0x44f9e6 strb r2, [r7]
0x44f9e8 ldrb r2, [r0, #4]
0x44f9ea strb r2, [r7, #1]
0x44f9ec ldr r3, [r0]
0x44f9ee asrs r2, r3, #0x18
0x44f9f0 strb r2, [r7, #2]
0x44f9f2 asrs r2, r3, #0x10
0x44f9f4 strb r2, [r7, #3]
0x44f9f6 asrs r2, r3, #8
0x44f9f8 strb r2, [r7, #4]
0x44f9fa movs r2, #6
0x44f9fc strb r3, [r7, #5]
0x44f9fe blx #0x1964f8
0x44fa02 add.w r7, r7, #8
0x44fa06 mov sp, r7
0x44fa08 pop {r7, pc}
```
### callee_0x466300
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x466304', 'ldr', 'r0, [pc, #0xc]'], 'literal': {'address': '0x466314', 'value': '0x904142', 'relocation_symbol': None, 'has_relocation': False}, 'pointed_words': [{'address': '0x904142', 'value': '0x2cf107', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x904146', 'value': '0xe4caf48e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x90414a', 'value': '0xe6c6f48d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x90414e', 'value': '0x8dcbf00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x904152', 'value': '0x8dd0107', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x904156', 'value': '0x3b40107', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x90415a', 'value': '0x3b20107', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x90415e', 'value': '0x21480107', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x466306', 'ldr', 'r1, [pc, #0x10]'], 'literal': {'address': '0x466318', 'value': '0x14766e4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x466308', 'ldr', 'r2, [pc, #0x10]'], 'literal': {'address': '0x46631c', 'value': '0x4662a9', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x4662a8', 'value': '0xaf00b5b0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4662ac', 'value': '0x47884604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4662b0', 'value': '0x46214802', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4662b4', 'value': '0x40b0e8bd', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4662b8', 'value': '0xb9c4f532', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4662bc', 'value': '0x904142', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4662c0', 'value': '0x41f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4662c4', 'value': '0xaf00b086', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x46630a', 'ldr', 'r3, [pc, #0x14]'], 'literal': {'address': '0x466320', 'value': '0x4663b1', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x4663b0', 'value': '0x4ff0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4663b4', 'value': '0x4605b093', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4663b8', 'value': '0x2800af02', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4663bc', 'value': '0x80b9f000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4663c0', 'value': '0x21024861', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4663c4', 'value': '0xfeaaf065', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4663c8', 'value': '0x28004604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x4663cc', 'value': '0x80acf000', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x191934', 'outside bound']]
```asm
0x466300 push {r7, lr}
0x466302 add r7, sp, #0
0x466304 ldr r0, [pc, #0xc]
0x466306 ldr r1, [pc, #0x10]
0x466308 ldr r2, [pc, #0x10]
0x46630a ldr r3, [pc, #0x14]
0x46630c pop.w {r7, lr}
0x466310 b.w #0x191934
```
### callee_0x4662c0
- Calls: [{'site': '0x4662d6', 'target': '0x19320c', 'plt': {'slot': '0x13dd9c4', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x4662f2', 'target': '0x193358', 'plt': {'slot': '0x13dda2c', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x4662dc', 'strb', 'r3, [r7, #0x13]'], ['0x4662e4', 'strb', 'r6, [r7, #0x12]'], ['0x4662e6', 'strh', 'r5, [r7, #0x10]'], ['0x4662e8', 'str', 'r3, [r7, #8]'], ['0x4662f0', 'str', 'r3, [r7, #0xc]']]
- Selector 8 immediates: [['0x4662e0', 'movs', 'r0, #8']]
- Literal candidates: []
- Stops: [['0x4662fc', 'pop.w']]
```asm
0x4662c0 push.w {r4, r5, r6, r7, r8, lr}
0x4662c4 sub sp, #0x18
0x4662c6 add r7, sp, #0
0x4662c8 mov r6, r0
0x4662ca mov r5, r1
0x4662cc mov r4, r2
0x4662ce movs r1, #0
0x4662d0 mov r0, r7
0x4662d2 movs r2, #0x18
0x4662d4 mov r8, r3
0x4662d6 blx #0x19320c
0x4662da movs r3, #7
0x4662dc strb r3, [r7, #0x13]
0x4662de ldr r3, [r7, #0x30]
0x4662e0 movs r0, #8
0x4662e2 mov r1, r7
0x4662e4 strb r6, [r7, #0x12]
0x4662e6 strh r5, [r7, #0x10]
0x4662e8 str r3, [r7, #8]
0x4662ea ldr r3, [r7, #0x34]
0x4662ec stm.w r7, {r4, r8}
0x4662f0 str r3, [r7, #0xc]
0x4662f2 blx #0x193358
0x4662f6 add.w r7, r7, #0x18
0x4662fa mov sp, r7
0x4662fc pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x4691a8
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x46916e', 'outside bound']]
```asm
0x4691a8 push {r7, lr}
0x4691aa add r7, sp, #0
0x4691ac pop.w {r7, lr}
0x4691b0 b.w #0x46916e
```
### callee_0x467d40
- Calls: [{'site': '0x467d56', 'target': '0x19320c', 'plt': {'slot': '0x13dd9c4', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x467d6c', 'target': '0x193358', 'plt': {'slot': '0x13dda2c', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x467d60', 'strb', 'r6, [r7, #0x12]'], ['0x467d62', 'strb', 'r0, [r7, #0x13]'], ['0x467d64', 'strh', 'r5, [r7, #0x10]'], ['0x467d6a', 'str', 'r3, [r7, #8]']]
- Selector 8 immediates: [['0x467d5c', 'movs', 'r0, #8']]
- Literal candidates: []
- Stops: [['0x467d76', 'pop.w']]
```asm
0x467d40 push.w {r4, r5, r6, r7, r8, lr}
0x467d44 sub sp, #0x18
0x467d46 add r7, sp, #0
0x467d48 mov r6, r0
0x467d4a mov r5, r1
0x467d4c mov r4, r2
0x467d4e movs r1, #0
0x467d50 mov r0, r7
0x467d52 movs r2, #0x18
0x467d54 mov r8, r3
0x467d56 blx #0x19320c
0x467d5a ldr r3, [r7, #0x30]
0x467d5c movs r0, #8
0x467d5e mov r1, r7
0x467d60 strb r6, [r7, #0x12]
0x467d62 strb r0, [r7, #0x13]
0x467d64 strh r5, [r7, #0x10]
0x467d66 stm.w r7, {r4, r8}
0x467d6a str r3, [r7, #8]
0x467d6c blx #0x193358
0x467d70 add.w r7, r7, #0x18
0x467d74 mov sp, r7
0x467d76 pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x46941c
- Calls: [{'site': '0x469436', 'target': '0x4681d8', 'plt': None, 'kind': 'bl'}, {'site': '0x469442', 'target': '0x459e1c', 'plt': None, 'kind': 'bl'}, {'site': '0x46946e', 'target': '0x50fcdc', 'plt': None, 'kind': 'bl'}, {'site': '0x469574', 'indirect': 'r3'}, {'site': '0x469486', 'target': '0x4690ac', 'plt': None, 'kind': 'bl'}, {'site': '0x469494', 'target': '0x190454', 'plt': {'slot': '0x13dcba8', 'symbol': '_Znwj'}, 'kind': 'blx'}, {'site': '0x46949a', 'target': '0x467d94', 'plt': None, 'kind': 'bl'}, {'site': '0x4694a4', 'target': '0x4683e2', 'plt': None, 'kind': 'bl'}, {'site': '0x4694b6', 'target': '0x468390', 'plt': None, 'kind': 'bl'}, {'site': '0x4694c2', 'target': '0x46839e', 'plt': None, 'kind': 'bl'}, {'site': '0x4694d0', 'target': '0x46940c', 'plt': None, 'kind': 'bl'}, {'site': '0x4694d6', 'target': '0x4683e2', 'plt': None, 'kind': 'bl'}, {'site': '0x4694ea', 'target': '0x467d40', 'plt': None, 'kind': 'bl'}, {'site': '0x4694fa', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x469500', 'target': '0x192040', 'plt': {'slot': '0x13dd450', 'symbol': '_ZdlPv'}, 'kind': 'blx'}, {'site': '0x469510', 'target': '0x467d40', 'plt': None, 'kind': 'bl'}, {'site': '0x46951c', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x46953e', 'target': '0x467d40', 'plt': None, 'kind': 'bl'}, {'site': '0x46954e', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x46955e', 'target': '0x467d40', 'plt': None, 'kind': 'bl'}, {'site': '0x46956a', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x469582', 'target': '0x467d40', 'plt': None, 'kind': 'bl'}, {'site': '0x46958e', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x46942a', 'str', 'r3, [r7, #0x2c]'], ['0x46942c', 'str', 'r3, [r7, #0x20]'], ['0x46942e', 'str', 'r3, [r7, #0x24]'], ['0x469468', 'str', 'r3, [r7, #0x20]'], ['0x46946c', 'str', 'r3, [r7, #0x24]'], ['0x46947c', 'str', 'r2, [r7, #4]'], ['0x469484', 'str', 'r0, [r7, #0x28]'], ['0x469490', 'str', 'r0, [r7, #0x2c]'], ['0x46949e', 'str', 'r6, [r7, #0x2c]'], ['0x4694e6', 'str.w', 'r8, [sp]'], ['0x4694f6', 'str', 'r3, [sp]'], ['0x46950e', 'str', 'r6, [sp]'], ['0x469528', 'str', 'r3, [r7, #4]'], ['0x46953c', 'str', 'r6, [sp]'], ['0x46954a', 'str', 'r3, [sp]'], ['0x469554', 'str', 'r0, [sp]'], ['0x469578', 'str', 'r0, [sp]']]
- Selector 8 immediates: [['0x469428', 'add', 'r7, sp, #8'], ['0x4694c6', 'add.w', 'r0, r7, #8']]
- Literal candidates: [{'instruction': ['0x469430', 'ldr', 'r3, [pc, #0x178]'], 'literal': {'address': '0x4695ac', 'value': '0xf8ecf0', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8ecf0', 'value': '0x0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ecf4', 'value': '0x4', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ecf8', 'value': '0x8', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ecfc', 'value': '0x5', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ed00', 'value': '0x3', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ed04', 'value': '0x1', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ed08', 'value': '0x2', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ed0c', 'value': '0x6', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x46945e', 'ldr', 'r3, [pc, #0x150]'], 'literal': {'address': '0x4695b0', 'value': '0xf8df68', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8df68', 'value': '0x0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8df6c', 'value': '0x1', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8df70', 'value': '0x2', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8df74', 'value': '0x3', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8df78', 'value': '0x4', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8df7c', 'value': '0x5', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8df80', 'value': '0x6', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8df84', 'value': '0x8', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4694a2', 'ldr', 'r0, [pc, #0x110]'], 'literal': {'address': '0x4695b4', 'value': '0x1476700', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x4694ca', 'ldr', 'r1, [pc, #0xe8]'], 'literal': {'address': '0x4695b4', 'value': '0x1476700', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x4694d4', 'ldr', 'r0, [pc, #0xdc]'], 'literal': {'address': '0x4695b4', 'value': '0x1476700', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x4694f8', 'ldr', 'r3, [pc, #0xbc]'], 'literal': {'address': '0x4695b8', 'value': '0xf8eb43', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8eb42', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb46', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb4a', 'value': '0x4944454d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb4e', 'value': '0x4f435f41', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb52', 'value': '0x4749464e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb56', 'value': '0x7263205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb5a', 'value': '0x65746165', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb5e', 'value': '0x6964654d', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x46951a', 'ldr', 'r3, [pc, #0xa0]'], 'literal': {'address': '0x4695bc', 'value': '0xf8eb7c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8eb7c', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb80', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb84', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb88', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb8c', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb90', 'value': '0x65726320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb94', 'value': '0x4d657461', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8eb98', 'value': '0x61696465', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x46954c', 'ldr', 'r3, [pc, #0x70]'], 'literal': {'address': '0x4695c0', 'value': '0xf8ebb4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8ebb4', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ebb8', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ebbc', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ebc0', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ebc4', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ebc8', 'value': '0x65726320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ebcc', 'value': '0x4d657461', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ebd0', 'value': '0x61696465', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x469568', 'ldr', 'r3, [pc, #0x58]'], 'literal': {'address': '0x4695c4', 'value': '0xf8ebfc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8ebfc', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec00', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec04', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec08', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec0c', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec10', 'value': '0x65726320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec14', 'value': '0x4d657461', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec18', 'value': '0x61696465', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x46958c', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x4695c8', 'value': '0xf8ec34', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8ec34', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec38', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec3c', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec40', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec44', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec48', 'value': '0x65726320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec4c', 'value': '0x4d657461', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ec50', 'value': '0x61696465', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x4695a8', 'pop.w']]
```asm
0x46941c push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x469420 movs r3, #0
0x469422 sub sp, #0x3c
0x469424 mov sb, r3
0x469426 mov fp, r3
0x469428 add r7, sp, #8
0x46942a str r3, [r7, #0x2c]
0x46942c str r3, [r7, #0x20]
0x46942e str r3, [r7, #0x24]
0x469430 ldr r3, [pc, #0x178]
0x469432 ldr.w r0, [r3, sb]
0x469436 bl #0x4681d8
0x46943a mov r5, r0
0x46943c cmp r0, #0
0x46943e beq.w #0x469578
0x469442 bl #0x459e1c
0x469446 mov r4, r0
0x469448 cmp r0, #0
0x46944a beq.w #0x469554
0x46944e ldr r2, [r0, #0x14]
0x469450 cmp r2, #0
0x469452 bne #0x469534
0x469454 cmp.w fp, #6
0x469458 add.w r1, r7, #0x20
0x46945c itte ls
0x46945e ldr r3, [pc, #0x150]
0x469460 ldr.w r0, [r3, sb]
0x469464 movs r0, #7
0x469466 ldr r3, [r4, #0x18]
0x469468 str r3, [r7, #0x20]
0x46946a ldr r3, [r4, #0x1c]
0x46946c str r3, [r7, #0x24]
0x46946e bl #0x50fcdc
0x469472 ldr r3, [r4, #0x1c]
0x469474 cmp r3, #0
0x469476 beq #0x46956e
0x469478 movs r2, #0
0x46947a mov sl, r4
0x46947c str r2, [r7, #4]
0x46947e b #0x46952a
0x469480 ldr.w r0, [sl, #0x20]
0x469484 str r0, [r7, #0x28]
0x469486 bl #0x4690ac
0x46948a mov r8, r0
0x46948c cmp r0, #0
0x46948e bne #0x469520
0x469490 str r0, [r7, #0x2c]
0x469492 movs r0, #0x18
0x469494 blx #0x190454
0x469498 mov r6, r0
0x46949a bl #0x467d94
0x46949e str r6, [r7, #0x2c]
0x4694a0 cbz r6, #0x469506
0x4694a2 ldr r0, [pc, #0x110]
0x4694a4 bl #0x4683e2
0x4694a8 add.w r2, r7, #0x2c
0x4694ac add.w r1, r7, #0x28
0x4694b0 mov r6, r0
0x4694b2 add.w r0, r7, #0x18
0x4694b6 bl #0x468390
0x4694ba add.w r1, r7, #0x18
0x4694be add.w r0, r7, #0x10
0x4694c2 bl #0x46839e
0x4694c6 add.w r0, r7, #8
0x4694ca ldr r1, [pc, #0xe8]
0x4694cc add.w r2, r7, #0x10
0x4694d0 bl #0x46940c
0x4694d4 ldr r0, [pc, #0xdc]
0x4694d6 bl #0x4683e2
0x4694da cmp r6, r0
0x4694dc bne #0x469520
0x4694de movs r0, #1
0x4694e0 movs r1, #0x79
0x4694e2 ldr r2, [r7, #0x28]
0x4694e4 mov r3, r8
0x4694e6 str.w r8, [sp]
0x4694ea bl #0x467d40
0x4694ee ldr r3, [r7, #0x28]
0x4694f0 movs r0, #1
0x4694f2 movs r1, #0xa
0x4694f4 mov r2, r8
0x4694f6 str r3, [sp]
0x4694f8 ldr r3, [pc, #0xbc]
0x4694fa blx #0x1911b8
0x4694fe ldr r0, [r7, #0x2c]
0x469500 blx #0x192040
0x469504 b #0x469520
0x469506 movs r0, #1
0x469508 movs r1, #0x80
0x46950a mov r2, r6
0x46950c mov r3, r6
0x46950e str r6, [sp]
0x469510 bl #0x467d40
0x469514 movs r0, #1
0x469516 movs r1, #0xa
0x469518 mov r2, r6
0x46951a ldr r3, [pc, #0xa0]
0x46951c blx #0x1911b8
0x469520 ldr r3, [r7, #4]
0x469522 add.w sl, sl, #4
0x469526 adds r3, #1
0x469528 str r3, [r7, #4]
0x46952a ldr r3, [r4, #0x1c]
0x46952c ldr r2, [r7, #4]
0x46952e cmp r2, r3
0x469530 blo #0x469480
0x469532 b #0x46956e
0x469534 movs r6, #0
0x469536 movs r0, #1
0x469538 movs r1, #0x89
0x46953a mov r3, r6
0x46953c str r6, [sp]
0x46953e bl #0x467d40
0x469542 ldr r3, [r4, #0x14]
0x469544 movs r0, #1
0x469546 movs r1, #0xa
0x469548 mov r2, r6
0x46954a str r3, [sp]
0x46954c ldr r3, [pc, #0x70]
0x46954e blx #0x1911b8
0x469552 b #0x46956e
0x469554 str r0, [sp]
0x469556 movs r1, #0x8f
0x469558 movs r0, #1
0x46955a mov r2, r4
0x46955c mov r3, r4
0x46955e bl #0x467d40
0x469562 movs r0, #1
0x469564 movs r1, #0xa
0x469566 mov r2, r4
0x469568 ldr r3, [pc, #0x58]
0x46956a blx #0x1911b8
0x46956e ldr r3, [r5]
0x469570 mov r0, r5
0x469572 ldr r3, [r3, #8]
0x469574 blx r3
0x469576 b #0x469592
0x469578 str r0, [sp]
0x46957a movs r1, #0x96
0x46957c movs r0, #1
0x46957e mov r2, r5
0x469580 mov r3, r5
0x469582 bl #0x467d40
0x469586 movs r0, #1
0x469588 movs r1, #0xa
0x46958a mov r2, r5
0x46958c ldr r3, [pc, #0x38]
0x46958e blx #0x1911b8
0x469592 add.w fp, fp, #1
0x469596 add.w sb, sb, #4
0x46959a cmp.w fp, #0xc
0x46959e bne.w #0x469430
0x4695a2 add.w r7, r7, #0x34
0x4695a6 mov sp, r7
0x4695a8 pop.w {r4, r5, r6, r7, r8, sb, sl, fp, pc}
```
### callee_0x468488
- Calls: [{'site': '0x468490', 'target': '0x468450', 'plt': None, 'kind': 'bl'}, {'site': '0x4685e4', 'target': '0x468478', 'plt': None, 'kind': 'bl'}, {'site': '0x4685ee', 'target': '0x4683ac', 'plt': None, 'kind': 'bl'}, {'site': '0x46849a', 'target': '0x4683bc', 'plt': None, 'kind': 'bl'}, {'site': '0x4684a8', 'target': '0x467dcc', 'plt': None, 'kind': 'bl'}, {'site': '0x4684b2', 'target': '0x459e1c', 'plt': None, 'kind': 'bl'}, {'site': '0x4684c4', 'target': '0x4683bc', 'plt': None, 'kind': 'bl'}, {'site': '0x4684ca', 'target': '0x467ef4', 'plt': None, 'kind': 'bl'}, {'site': '0x4684d4', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x4684e0', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x4684ea', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x4684f4', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x4684fe', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x468508', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x468512', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x46851c', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x468526', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x468530', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x46853a', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x468544', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x46854e', 'target': '0x467dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x4685a6', 'indirect': 'r3'}, {'site': '0x4685e0', 'target': '0x4683c6', 'plt': None, 'kind': 'bl'}, {'site': '0x468570', 'target': '0x467d40', 'plt': None, 'kind': 'bl'}, {'site': '0x468580', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x468590', 'target': '0x467d40', 'plt': None, 'kind': 'bl'}, {'site': '0x46859c', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x4685b4', 'target': '0x467d40', 'plt': None, 'kind': 'bl'}, {'site': '0x4685d8', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x4685cc', 'target': '0x467d40', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x468494', 'str', 'r0, [r7, #4]'], ['0x4684ce', 'str', 'r0, [r4, #4]'], ['0x4684d8', 'strb', 'r0, [r4, #8]'], ['0x4684e4', 'strb', 'r0, [r4, #9]'], ['0x4684ee', 'strb', 'r0, [r4, #0xa]'], ['0x4684f8', 'strb', 'r0, [r4, #0xb]'], ['0x468502', 'strb', 'r0, [r4, #0xc]'], ['0x46850c', 'strb', 'r0, [r4, #0xd]'], ['0x468516', 'strb', 'r0, [r4, #0xe]'], ['0x468520', 'strb', 'r0, [r4, #0xf]'], ['0x46852a', 'strb', 'r0, [r4, #0x10]'], ['0x468534', 'strb', 'r0, [r4, #0x11]'], ['0x46853e', 'strb', 'r0, [r4, #0x12]'], ['0x468548', 'strb', 'r0, [r4, #0x13]'], ['0x468552', 'strb', 'r0, [r4, #0x14]'], ['0x468562', 'strb', 'r3, [r4, #0x15]'], ['0x46856e', 'str', 'r4, [sp]'], ['0x46857c', 'str', 'r3, [sp]'], ['0x468586', 'str', 'r0, [sp]'], ['0x4685aa', 'str', 'r0, [sp]'], ['0x4685ca', 'str', 'r4, [sp]'], ['0x4685ea', 'str', 'r0, [r7]']]
- Selector 8 immediates: [['0x46848e', 'add', 'r7, sp, #8'], ['0x4685f8', 'add.w', 'r7, r7, #8']]
- Literal candidates: [{'instruction': ['0x46857e', 'ldr', 'r3, [pc, #0x84]'], 'literal': {'address': '0x468604', 'value': '0xf8e524', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8e524', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e528', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e52c', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e530', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e534', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e538', 'value': '0x74657320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e53c', 'value': '0x6964654d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e540', 'value': '0x666e4961', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x46859a', 'ldr', 'r3, [pc, #0x6c]'], 'literal': {'address': '0x468608', 'value': '0xf8e569', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8e568', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e56c', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e570', 'value': '0x4944454d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e574', 'value': '0x4f435f41', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e578', 'value': '0x4749464e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e57c', 'value': '0x6573205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e580', 'value': '0x64654d74', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e584', 'value': '0x6e496169', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4685be', 'ldr', 'r3, [pc, #0x4c]'], 'literal': {'address': '0x46860c', 'value': '0xf8e5a1', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8e5a0', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5a4', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5a8', 'value': '0x4944454d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5ac', 'value': '0x4f435f41', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5b0', 'value': '0x4749464e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5b4', 'value': '0x6573205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5b8', 'value': '0x64654d74', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5bc', 'value': '0x6e496169', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4685d0', 'ldr', 'r3, [pc, #0x3c]'], 'literal': {'address': '0x468610', 'value': '0xf8e5d8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8e5d8', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5dc', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5e0', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5e4', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5e8', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5ec', 'value': '0x74657320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5f0', 'value': '0x6964654d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e5f4', 'value': '0x666e4961', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x4685fe', 'pop.w']]
```asm
0x468488 push.w {r4, r5, r6, r7, r8, lr}
0x46848c sub sp, #0x10
0x46848e add r7, sp, #8
0x468490 bl #0x468450
0x468494 str r0, [r7, #4]
0x468496 b #0x4685e4
0x468498 adds r0, r7, #4
0x46849a bl #0x4683bc
0x46849e ldr r4, [r0, #4]
0x4684a0 cmp r4, #0
0x4684a2 beq.w #0x4685c2
0x4684a6 ldr r0, [r0]
0x4684a8 bl #0x467dcc
0x4684ac mov r6, r0
0x4684ae cmp r0, #0
0x4684b0 beq #0x4685aa
0x4684b2 bl #0x459e1c
0x4684b6 mov r5, r0
0x4684b8 cmp r0, #0
0x4684ba beq #0x468586
0x4684bc ldr r2, [r0, #0x14]
0x4684be cmp r2, #0
0x4684c0 bne #0x468566
0x4684c2 adds r0, r7, #4
0x4684c4 bl #0x4683bc
0x4684c8 ldr r0, [r0]
0x4684ca bl #0x467ef4
0x4684ce str r0, [r4, #4]
0x4684d0 ldrb.w r0, [r5, #0x61]
0x4684d4 bl #0x467dc0
0x4684d8 strb r0, [r4, #8]
0x4684da mov r8, r0
0x4684dc ldrb.w r0, [r5, #0xa0]
0x4684e0 bl #0x467dc0
0x4684e4 strb r0, [r4, #9]
0x4684e6 ldrb.w r0, [r5, #0x82]
0x4684ea bl #0x467dc0
0x4684ee strb r0, [r4, #0xa]
0x4684f0 ldrb.w r0, [r5, #0x88]
0x4684f4 bl #0x467dc0
0x4684f8 strb r0, [r4, #0xb]
0x4684fa ldrb.w r0, [r5, #0x81]
0x4684fe bl #0x467dc0
0x468502 strb r0, [r4, #0xc]
0x468504 ldrb.w r0, [r5, #0x83]
0x468508 bl #0x467dc0
0x46850c strb r0, [r4, #0xd]
0x46850e ldrb.w r0, [r5, #0x62]
0x468512 bl #0x467dc0
0x468516 strb r0, [r4, #0xe]
0x468518 ldrb.w r0, [r5, #0x63]
0x46851c bl #0x467dc0
0x468520 strb r0, [r4, #0xf]
0x468522 ldrb.w r0, [r5, #0x85]
0x468526 bl #0x467dc0
0x46852a strb r0, [r4, #0x10]
0x46852c ldrb.w r0, [r5, #0x89]
0x468530 bl #0x467dc0
0x468534 strb r0, [r4, #0x11]
0x468536 ldrb.w r0, [r5, #0x87]
0x46853a bl #0x467dc0
0x46853e strb r0, [r4, #0x12]
0x468540 ldrb.w r0, [r5, #0x8a]
0x468544 bl #0x467dc0
0x468548 strb r0, [r4, #0x13]
0x46854a ldrb.w r0, [r5, #0x8b]
0x46854e bl #0x467dc0
0x468552 strb r0, [r4, #0x14]
0x468554 cmp.w r8, #0
0x468558 beq #0x468560
0x46855a ldrb.w r3, [r5, #0xe1]
0x46855e b #0x468562
0x468560 movs r3, #0xff
0x468562 strb r3, [r4, #0x15]
0x468564 b #0x4685a0
0x468566 movs r4, #0
0x468568 movs r0, #1
0x46856a movs r1, #0xd2
0x46856c mov r3, r4
0x46856e str r4, [sp]
0x468570 bl #0x467d40
0x468574 ldr r3, [r5, #0x14]
0x468576 movs r0, #1
0x468578 movs r1, #0xa
0x46857a mov r2, r4
0x46857c str r3, [sp]
0x46857e ldr r3, [pc, #0x84]
0x468580 blx #0x1911b8
0x468584 b #0x4685a0
0x468586 str r0, [sp]
0x468588 movs r1, #0xd8
0x46858a movs r0, #1
0x46858c mov r2, r5
0x46858e mov r3, r5
0x468590 bl #0x467d40
0x468594 movs r0, #1
0x468596 movs r1, #0xa
0x468598 mov r2, r5
0x46859a ldr r3, [pc, #0x6c]
0x46859c blx #0x1911b8
0x4685a0 ldr r3, [r6]
0x4685a2 mov r0, r6
0x4685a4 ldr r3, [r3, #8]
0x4685a6 blx r3
0x4685a8 b #0x4685dc
0x4685aa str r0, [sp]
0x4685ac movs r1, #0xdf
0x4685ae movs r0, #1
0x4685b0 mov r2, r6
0x4685b2 mov r3, r6
0x4685b4 bl #0x467d40
0x4685b8 movs r0, #1
0x4685ba movs r1, #0xa
0x4685bc mov r2, r6
0x4685be ldr r3, [pc, #0x4c]
0x4685c0 b #0x4685d8
0x4685c2 movs r0, #1
0x4685c4 movs r1, #0xe5
0x4685c6 mov r2, r4
0x4685c8 mov r3, r4
0x4685ca str r4, [sp]
0x4685cc bl #0x467d40
0x4685d0 ldr r3, [pc, #0x3c]
0x4685d2 movs r0, #1
0x4685d4 movs r1, #0xa
0x4685d6 mov r2, r4
0x4685d8 blx #0x1911b8
0x4685dc adds r0, r7, #4
0x4685de movs r1, #0
0x4685e0 bl #0x4683c6
0x4685e4 bl #0x468478
0x4685e8 mov r1, r7
0x4685ea str r0, [r7]
0x4685ec adds r0, r7, #4
0x4685ee bl #0x4683ac
0x4685f2 cmp r0, #0
0x4685f4 bne.w #0x468498
0x4685f8 add.w r7, r7, #8
0x4685fc mov sp, r7
0x4685fe pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x4687a4
- Calls: [{'site': '0x4687aa', 'target': '0x468450', 'plt': None, 'kind': 'bl'}, {'site': '0x468846', 'target': '0x468478', 'plt': None, 'kind': 'bl'}, {'site': '0x468850', 'target': '0x4683ac', 'plt': None, 'kind': 'bl'}, {'site': '0x4687b4', 'target': '0x4683bc', 'plt': None, 'kind': 'bl'}, {'site': '0x4687c8', 'target': '0x468614', 'plt': None, 'kind': 'bl'}, {'site': '0x468842', 'target': '0x4683c6', 'plt': None, 'kind': 'bl'}, {'site': '0x4687d0', 'target': '0x4686dc', 'plt': None, 'kind': 'bl'}, {'site': '0x46882e', 'target': '0x467d40', 'plt': None, 'kind': 'bl'}, {'site': '0x46883a', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x4687ae', 'str', 'r0, [r7, #4]'], ['0x4687d4', 'str', 'r0, [r4]'], ['0x46881e', 'str', 'r3, [r4]'], ['0x46882c', 'str', 'r4, [sp]'], ['0x46884c', 'str', 'r0, [r7]']]
- Selector 8 immediates: [['0x4687a8', 'add', 'r7, sp, #8'], ['0x4687fc', 'movs', 'r3, #8']]
- Literal candidates: [{'instruction': ['0x468838', 'ldr', 'r3, [pc, #0x24]'], 'literal': {'address': '0x468860', 'value': '0xf8e80c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8e80c', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e810', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e814', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e818', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e81c', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e820', 'value': '0x74657320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e824', 'value': '0x6964654d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8e828', 'value': '0x70795461', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x46885e', 'pop']]
```asm
0x4687a4 push {r4, r7, lr}
0x4687a6 sub sp, #0x14
0x4687a8 add r7, sp, #8
0x4687aa bl #0x468450
0x4687ae str r0, [r7, #4]
0x4687b0 b #0x468846
0x4687b2 adds r0, r7, #4
0x4687b4 bl #0x4683bc
0x4687b8 ldr r4, [r0, #4]
0x4687ba cmp r4, #0
0x4687bc beq #0x468822
0x4687be ldrb r3, [r4, #8]
0x4687c0 cbz r3, #0x4687d8
0x4687c2 ldrb r3, [r4, #9]
0x4687c4 cbnz r3, #0x4687ce
0x4687c6 mov r0, r4
0x4687c8 bl #0x468614
0x4687cc b #0x4687d4
0x4687ce mov r0, r4
0x4687d0 bl #0x4686dc
0x4687d4 str r0, [r4]
0x4687d6 b #0x46883e
0x4687d8 ldrb r3, [r4, #0xa]
0x4687da cbz r3, #0x4687e0
0x4687dc movs r3, #9
0x4687de b #0x46881e
0x4687e0 ldrb r3, [r4, #0xb]
0x4687e2 cbz r3, #0x4687e8
0x4687e4 movs r3, #0xd
0x4687e6 b #0x46881e
0x4687e8 ldrb r3, [r4, #0xc]
0x4687ea cbz r3, #0x4687f0
0x4687ec movs r3, #0xa
0x4687ee b #0x46881e
0x4687f0 ldrb r3, [r4, #0xd]
0x4687f2 cbz r3, #0x4687f8
0x4687f4 movs r3, #0xc
0x4687f6 b #0x46881e
0x4687f8 ldrb r3, [r4, #0xe]
0x4687fa cbz r3, #0x468800
0x4687fc movs r3, #8
0x4687fe b #0x46881e
0x468800 ldrb r3, [r4, #0xf]
0x468802 cbz r3, #0x468808
0x468804 movs r3, #7
0x468806 b #0x46881e
0x468808 ldrb r3, [r4, #0x10]
0x46880a cbz r3, #0x468810
0x46880c movs r3, #0xb
0x46880e b #0x46881e
0x468810 ldrb r3, [r4, #0x11]
0x468812 cbz r3, #0x468818
0x468814 movs r3, #0xe
0x468816 b #0x46881e
0x468818 ldrb r3, [r4, #0x13]
0x46881a cbz r3, #0x46881e
0x46881c movs r3, #0xf
0x46881e str r3, [r4]
0x468820 b #0x46883e
0x468822 movs r0, #1
0x468824 movw r1, #0x131
0x468828 mov r2, r4
0x46882a mov r3, r4
0x46882c str r4, [sp]
0x46882e bl #0x467d40
0x468832 movs r0, #1
0x468834 movs r1, #0xa
0x468836 mov r2, r4
0x468838 ldr r3, [pc, #0x24]
0x46883a blx #0x1911b8
0x46883e adds r0, r7, #4
0x468840 movs r1, #0
0x468842 bl #0x4683c6
0x468846 bl #0x468478
0x46884a mov r1, r7
0x46884c str r0, [r7]
0x46884e adds r0, r7, #4
0x468850 bl #0x4683ac
0x468854 cmp r0, #0
0x468856 bne #0x4687b2
0x468858 add.w r7, r7, #0xc
0x46885c mov sp, r7
0x46885e pop {r4, r7, pc}
```
### callee_0x468e68
- Calls: [{'site': '0x468e6e', 'target': '0x468450', 'plt': None, 'kind': 'bl'}, {'site': '0x468f14', 'target': '0x468478', 'plt': None, 'kind': 'bl'}, {'site': '0x468f22', 'target': '0x4683ac', 'plt': None, 'kind': 'bl'}, {'site': '0x468e7c', 'target': '0x4683bc', 'plt': None, 'kind': 'bl'}, {'site': '0x468e88', 'target': '0x19320c', 'plt': {'slot': '0x13dd9c4', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x468e98', 'target': '0x4683bc', 'plt': None, 'kind': 'bl'}, {'site': '0x468f04', 'target': '0x50fe18', 'plt': None, 'kind': 'bl'}, {'site': '0x468f10', 'target': '0x4683c6', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x468e74', 'str', 'r0, [r7, #0x24]'], ['0x468e96', 'str', 'r3, [r7]'], ['0x468ea2', 'str', 'r3, [r7, #4]'], ['0x468ea6', 'str', 'r3, [r7, #8]'], ['0x468ef4', 'str', 'r3, [r7, #0xc]'], ['0x468ef8', 'str', 'r3, [r7, #0x10]'], ['0x468f1c', 'str', 'r0, [r7, #0x20]']]
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x468efc', 'ldr', 'r3, [pc, #0x34]'], 'literal': {'address': '0x468f34', 'value': '0xf8ed20', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf8ed20', 'value': '0x6', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ed24', 'value': '0x7', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ed28', 'value': '0x8', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ed2c', 'value': '0x9', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ed30', 'value': '0xa', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ed34', 'value': '0xb', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ed38', 'value': '0xc', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8ed3c', 'value': '0x0', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x468f30', 'pop']]
```asm
0x468e68 push {r4, r5, r7, lr}
0x468e6a sub sp, #0x28
0x468e6c add r7, sp, #0
0x468e6e bl #0x468450
0x468e72 movs r5, #0
0x468e74 str r0, [r7, #0x24]
0x468e76 b #0x468f14
0x468e78 add.w r0, r7, #0x24
0x468e7c bl #0x4683bc
0x468e80 movs r1, #0
0x468e82 movs r2, #0x20
0x468e84 ldr r4, [r0, #4]
0x468e86 mov r0, r7
0x468e88 blx #0x19320c
0x468e8c add.w r0, r7, #0x24
0x468e90 ldr r3, [r4, #4]
0x468e92 orr.w r3, r3, r5, lsl #16
0x468e96 str r3, [r7]
0x468e98 bl #0x4683bc
0x468e9c ldrb r2, [r4, #9]
0x468e9e mov r1, r7
0x468ea0 ldr r3, [r0]
0x468ea2 str r3, [r7, #4]
0x468ea4 ldr r3, [r4]
0x468ea6 str r3, [r7, #8]
0x468ea8 ldrb r3, [r4, #8]
0x468eaa lsls r3, r3, #0x1f
0x468eac cmp r5, #6
0x468eae orr.w r3, r3, r2, lsl #30
0x468eb2 ldrb r2, [r4, #0xa]
0x468eb4 orr.w r3, r3, r2, lsl #29
0x468eb8 ldrb r2, [r4, #0xb]
0x468eba orr.w r3, r3, r2, lsl #28
0x468ebe ldrb r2, [r4, #0xc]
0x468ec0 orr.w r3, r3, r2, lsl #27
0x468ec4 ldrb r2, [r4, #0xd]
0x468ec6 orr.w r3, r3, r2, lsl #26
0x468eca ldrb r2, [r4, #0xe]
0x468ecc orr.w r3, r3, r2, lsl #25
0x468ed0 ldrb r2, [r4, #0xf]
0x468ed2 orr.w r3, r3, r2, lsl #24
0x468ed6 ldrb r2, [r4, #0x10]
0x468ed8 orr.w r3, r3, r2, lsl #23
0x468edc ldrb r2, [r4, #0x11]
0x468ede orr.w r3, r3, r2, lsl #22
0x468ee2 ldrb r2, [r4, #0x12]
0x468ee4 orr.w r3, r3, r2, lsl #21
0x468ee8 ldrb r2, [r4, #0x13]
0x468eea orr.w r3, r3, r2, lsl #20
0x468eee ldrb r2, [r4, #0x14]
0x468ef0 orr.w r3, r3, r2, lsl #19
0x468ef4 str r3, [r7, #0xc]
0x468ef6 ldrb r3, [r4, #0x15]
0x468ef8 str r3, [r7, #0x10]
0x468efa itte ls
0x468efc ldr r3, [pc, #0x34]
0x468efe ldr.w r0, [r3, r5, lsl #2]
0x468f02 movs r0, #0xd
0x468f04 bl #0x50fe18
0x468f08 add.w r0, r7, #0x24
0x468f0c movs r1, #0
0x468f0e adds r5, #1
0x468f10 bl #0x4683c6
0x468f14 bl #0x468478
0x468f18 add.w r1, r7, #0x20
0x468f1c str r0, [r7, #0x20]
0x468f1e add.w r0, r7, #0x24
0x468f22 bl #0x4683ac
0x468f26 cmp r0, #0
0x468f28 bne #0x468e78
0x468f2a add.w r7, r7, #0x28
0x468f2e mov sp, r7
0x468f30 pop {r4, r5, r7, pc}
```
### callee_0x45e9fc
- Calls: [{'site': '0x45ea14', 'target': '0x45e3ec', 'plt': None, 'kind': 'bl'}, {'site': '0x45ea30', 'target': '0x45e9ee', 'plt': None, 'kind': 'bl'}, {'site': '0x45ea3a', 'target': '0x1943e4', 'plt': {'slot': '0x13ddf48', 'symbol': '_ZdaPv'}, 'kind': 'blx'}]
- Stores: [['0x45ea10', 'str', 'r0, [sp]'], ['0x45ea12', 'str', 'r0, [sp, #4]'], ['0x45ea40', 'str', 'r3, [r4]'], ['0x45ea46', 'str', 'r2, [r3]']]
- Selector 8 immediates: [['0x45e9fe', 'sub', 'sp, #8'], ['0x45ea02', 'add', 'r7, sp, #8'], ['0x45ea2c', 'add.w', 'r0, r5, #8'], ['0x45ea36', 'sub.w', 'r0, r5, #8']]
- Literal candidates: [{'instruction': ['0x45ea00', 'ldr', 'r4, [pc, #0x48]'], 'literal': {'address': '0x45ea4c', 'value': '0x14766a8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x45ea42', 'ldr', 'r3, [pc, #0xc]'], 'literal': {'address': '0x45ea50', 'value': '0x14766cc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x45ea4a', 'pop']]
```asm
0x45e9fc push {r4, r5, r7, lr}
0x45e9fe sub sp, #8
0x45ea00 ldr r4, [pc, #0x48]
0x45ea02 add r7, sp, #8
0x45ea04 ldr r3, [r4]
0x45ea06 cbz r3, #0x45ea42
0x45ea08 movs r0, #0
0x45ea0a movs r1, #0xec
0x45ea0c mov r3, r0
0x45ea0e mov r2, r0
0x45ea10 str r0, [sp]
0x45ea12 str r0, [sp, #4]
0x45ea14 bl #0x45e3ec
0x45ea18 ldr r3, [r4]
0x45ea1a cbz r3, #0x45ea3e
0x45ea1c ldr r5, [r3, #-0x4]
0x45ea20 lsls r5, r5, #5
0x45ea22 adds r5, r3, r5
0x45ea24 ldr r3, [r4]
0x45ea26 cmp r5, r3
0x45ea28 beq #0x45ea36
0x45ea2a subs r5, #0x20
0x45ea2c add.w r0, r5, #8
0x45ea30 bl #0x45e9ee
0x45ea34 b #0x45ea24
0x45ea36 sub.w r0, r5, #8
0x45ea3a blx #0x1943e4
0x45ea3e movs r3, #0
0x45ea40 str r3, [r4]
0x45ea42 ldr r3, [pc, #0xc]
0x45ea44 movs r2, #0
0x45ea46 str r2, [r3]
0x45ea48 mov sp, r7
0x45ea4a pop {r4, r5, r7, pc}
```
### callee_0x45e3ec
- Calls: [{'site': '0x45e402', 'target': '0x19320c', 'plt': {'slot': '0x13dd9c4', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x45e41e', 'target': '0x193358', 'plt': {'slot': '0x13dda2c', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x45e408', 'strb', 'r3, [r7, #0x13]'], ['0x45e410', 'strb', 'r6, [r7, #0x12]'], ['0x45e412', 'strh', 'r5, [r7, #0x10]'], ['0x45e414', 'str', 'r3, [r7, #8]'], ['0x45e41c', 'str', 'r3, [r7, #0xc]']]
- Selector 8 immediates: [['0x45e40c', 'movs', 'r0, #8']]
- Literal candidates: []
- Stops: [['0x45e428', 'pop.w']]
```asm
0x45e3ec push.w {r4, r5, r6, r7, r8, lr}
0x45e3f0 sub sp, #0x18
0x45e3f2 add r7, sp, #0
0x45e3f4 mov r6, r0
0x45e3f6 mov r5, r1
0x45e3f8 mov r4, r2
0x45e3fa movs r1, #0
0x45e3fc mov r0, r7
0x45e3fe movs r2, #0x18
0x45e400 mov r8, r3
0x45e402 blx #0x19320c
0x45e406 movs r3, #5
0x45e408 strb r3, [r7, #0x13]
0x45e40a ldr r3, [r7, #0x30]
0x45e40c movs r0, #8
0x45e40e mov r1, r7
0x45e410 strb r6, [r7, #0x12]
0x45e412 strh r5, [r7, #0x10]
0x45e414 str r3, [r7, #8]
0x45e416 ldr r3, [r7, #0x34]
0x45e418 stm.w r7, {r4, r8}
0x45e41c str r3, [r7, #0xc]
0x45e41e blx #0x193358
0x45e422 add.w r7, r7, #0x18
0x45e426 mov sp, r7
0x45e428 pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x498004
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x49800a', 'ldr', 'r0, [pc, #0xc]'], 'literal': {'address': '0x498018', 'value': '0x924126', 'relocation_symbol': None, 'has_relocation': False}, 'pointed_words': [{'address': '0x924126', 'value': '0x49184620', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92412a', 'value': '0xf4714632', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92412e', 'value': '0x4917e23e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924132', 'value': '0x224b4628', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924136', 'value': '0x4479463b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92413a', 'value': '0xf7109400', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92413e', 'value': '0xb168fa02', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924142', 'value': '0x214f4638', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x49800c', 'ldr', 'r1, [pc, #0xc]'], 'literal': {'address': '0x49801c', 'value': '0x1476f28', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x49800e', 'ldr', 'r2, [pc, #0x10]'], 'literal': {'address': '0x498020', 'value': '0x498229', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x498228', 'value': '0x4604b5b0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x49822c', 'value': '0xb170af00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498230', 'value': '0xf4f82014', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498234', 'value': '0x4621e910', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498238', 'value': '0x46052210', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x49823c', 'value': '0xf850f7c0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498240', 'value': '0x21d32000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498244', 'value': '0x68a36862', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x191934', 'outside bound']]
```asm
0x498004 push {r7, lr}
0x498006 movs r3, #0
0x498008 add r7, sp, #0
0x49800a ldr r0, [pc, #0xc]
0x49800c ldr r1, [pc, #0xc]
0x49800e ldr r2, [pc, #0x10]
0x498010 pop.w {r7, lr}
0x498014 b.w #0x191934
```
### callee_0x497fcc
- Calls: [{'site': '0x497fe2', 'target': '0x19320c', 'plt': {'slot': '0x13dd9c4', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x497ff6', 'target': '0x193358', 'plt': {'slot': '0x13dda2c', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x497fec', 'strb', 'r6, [r7, #0x12]'], ['0x497fee', 'strb', 'r3, [r7, #0x13]'], ['0x497ff0', 'strh', 'r5, [r7, #0x10]']]
- Selector 8 immediates: [['0x497fe6', 'movs', 'r0, #8']]
- Literal candidates: []
- Stops: [['0x498000', 'pop.w']]
```asm
0x497fcc push.w {r4, r5, r6, r7, r8, lr}
0x497fd0 sub sp, #0x18
0x497fd2 add r7, sp, #0
0x497fd4 mov r6, r0
0x497fd6 mov r5, r1
0x497fd8 mov r4, r2
0x497fda movs r1, #0
0x497fdc mov r0, r7
0x497fde movs r2, #0x18
0x497fe0 mov r8, r3
0x497fe2 blx #0x19320c
0x497fe6 movs r0, #8
0x497fe8 mov r1, r7
0x497fea movs r3, #4
0x497fec strb r6, [r7, #0x12]
0x497fee strb r3, [r7, #0x13]
0x497ff0 strh r5, [r7, #0x10]
0x497ff2 stm.w r7, {r4, r8}
0x497ff6 blx #0x193358
0x497ffa add.w r7, r7, #0x18
0x497ffe mov sp, r7
0x498000 pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x498024
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x49802a', 'ldr', 'r0, [pc, #0xc]'], 'literal': {'address': '0x498038', 'value': '0x9243d8', 'relocation_symbol': None, 'has_relocation': False}, 'pointed_words': [{'address': '0x9243d8', 'value': '0xe7ffe2d4', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243dc', 'value': '0x8f107', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243e0', 'value': '0xe2cef471', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243e4', 'value': '0xe578f46d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243e8', 'value': '0x12000001', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243ec', 'value': '0x6710fd', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243f0', 'value': '0x460db5b0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243f4', 'value': '0x4953af00', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x49802c', 'ldr', 'r1, [pc, #0xc]'], 'literal': {'address': '0x49803c', 'value': '0x1476f30', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x49802e', 'ldr', 'r2, [pc, #0x10]'], 'literal': {'address': '0x498040', 'value': '0x498109', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x498108', 'value': '0xb089b5f0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x49810c', 'value': '0xaf004604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498110', 'value': '0xd0382800', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498114', 'value': '0x4e3e2014', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498118', 'value': '0xe99cf4f8', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x49811c', 'value': '0x22204621', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498120', 'value': '0xf7c04605', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498124', 'value': '0x2220f8dd', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x191934', 'outside bound']]
```asm
0x498024 push {r7, lr}
0x498026 movs r3, #0
0x498028 add r7, sp, #0
0x49802a ldr r0, [pc, #0xc]
0x49802c ldr r1, [pc, #0xc]
0x49802e ldr r2, [pc, #0x10]
0x498030 pop.w {r7, lr}
0x498034 b.w #0x191934
```
### callee_0x497fac
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x497fb2', 'ldr', 'r0, [pc, #0xc]'], 'literal': {'address': '0x497fc0', 'value': '0x924223', 'relocation_symbol': None, 'has_relocation': False}, 'pointed_words': [{'address': '0x924222', 'value': '0xdbf14284', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924226', 'value': '0xe0042501', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92422a', 'value': '0xe0024605', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92422e', 'value': '0xe0004625', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924232', 'value': '0x46382500', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924236', 'value': '0xe3a4f471', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92423a', 'value': '0x8f107', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92423e', 'value': '0xe3a0f471', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x497fb4', 'ldr', 'r1, [pc, #0xc]'], 'literal': {'address': '0x497fc4', 'value': '0x1476f24', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x497fb6', 'ldr', 'r2, [pc, #0x10]'], 'literal': {'address': '0x497fc8', 'value': '0x498045', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x498044', 'value': '0x4604b5b0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498048', 'value': '0xb178af00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x49804c', 'value': '0xf4f82014', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498050', 'value': '0x4621ea02', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498054', 'value': '0x46052210', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498058', 'value': '0xf942f7c0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x49805c', 'value': '0xf2402000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x498060', 'value': '0x68621157', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x191934', 'outside bound']]
```asm
0x497fac push {r7, lr}
0x497fae movs r3, #0
0x497fb0 add r7, sp, #0
0x497fb2 ldr r0, [pc, #0xc]
0x497fb4 ldr r1, [pc, #0xc]
0x497fb6 ldr r2, [pc, #0x10]
0x497fb8 pop.w {r7, lr}
0x497fbc b.w #0x191934
```
### callee_0x190208
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x190208', 'bx']]
```asm
0x190208 bx pc
```
### callee_0x44faa8
- Calls: [{'site': '0x44fabc', 'target': '0x44f9d8', 'plt': None, 'kind': 'bl'}, {'site': '0x44fac4', 'target': '0x193358', 'plt': {'slot': '0x13dda2c', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x44fab0', 'str', 'r3, [r7, #4]'], ['0x44fab2', 'str', 'r3, [r7]'], ['0x44faba', 'strh', 'r3, [r7, #4]']]
- Selector 8 immediates: [['0x44faaa', 'sub', 'sp, #8'], ['0x44fac8', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x44face', 'pop']]
```asm
0x44faa8 push {r7, lr}
0x44faaa sub sp, #8
0x44faac add r7, sp, #0
0x44faae movs r3, #0
0x44fab0 str r3, [r7, #4]
0x44fab2 str r3, [r7]
0x44fab4 bfi r3, r0, #4, #0xc
0x44fab8 mov r0, r7
0x44faba strh r3, [r7, #4]
0x44fabc bl #0x44f9d8
0x44fac0 movs r0, #7
0x44fac2 mov r1, r7
0x44fac4 blx #0x193358
0x44fac8 add.w r7, r7, #8
0x44facc mov sp, r7
0x44face pop {r7, pc}
```
### callee_0x4523b8
- Calls: [{'site': '0x4523c2', 'target': '0x44fb78', 'plt': None, 'kind': 'bl'}, {'site': '0x4523e0', 'target': '0x450c74', 'plt': None, 'kind': 'bl'}, {'site': '0x4523ec', 'target': '0x450cc0', 'plt': None, 'kind': 'bl'}, {'site': '0x4523f8', 'target': '0x450d0c', 'plt': None, 'kind': 'bl'}, {'site': '0x452404', 'target': '0x450464', 'plt': None, 'kind': 'bl'}, {'site': '0x452410', 'target': '0x45048e', 'plt': None, 'kind': 'bl'}, {'site': '0x452416', 'target': '0x45048e', 'plt': None, 'kind': 'bl'}, {'site': '0x45241c', 'target': '0x4504b8', 'plt': None, 'kind': 'bl'}, {'site': '0x452422', 'target': '0x4504e2', 'plt': None, 'kind': 'bl'}, {'site': '0x452428', 'target': '0x450510', 'plt': None, 'kind': 'bl'}, {'site': '0x452436', 'target': '0x4500a6', 'plt': None, 'kind': 'bl'}, {'site': '0x45243c', 'target': '0x4500bc', 'plt': None, 'kind': 'bl'}, {'site': '0x452442', 'target': '0x451faa', 'plt': None, 'kind': 'bl'}, {'site': '0x452448', 'target': '0x452096', 'plt': None, 'kind': 'bl'}, {'site': '0x45244e', 'target': '0x45223e', 'plt': None, 'kind': 'bl'}, {'site': '0x452454', 'target': '0x4500a6', 'plt': None, 'kind': 'bl'}, {'site': '0x45245a', 'target': '0x4500d2', 'plt': None, 'kind': 'bl'}, {'site': '0x452460', 'target': '0x4500e8', 'plt': None, 'kind': 'bl'}, {'site': '0x452466', 'target': '0x450dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x452478', 'target': '0x4e9d08', 'plt': None, 'kind': 'bl'}, {'site': '0x452498', 'target': '0x192014', 'plt': {'slot': '0x13dd444', 'symbol': '_ZN13BackupManager9Bkup_ReadEiPv'}, 'kind': 'blx'}]
- Stores: [['0x4523da', 'str', 'r3, [r5], #0x18'], ['0x4523ea', 'str', 'r3, [r7, #0xc]'], ['0x4523f6', 'str', 'r3, [r7, #8]'], ['0x452402', 'str', 'r3, [r7, #4]'], ['0x45240e', 'str', 'r3, [r7]'], ['0x452432', 'str', 'r3, [r4, #0x10]'], ['0x452434', 'str', 'r6, [r4, #8]'], ['0x45246a', 'str.w', 'r6, [r4, #0xa4]'], ['0x45246e', 'str.w', 'r6, [r4, #0xa8]'], ['0x45248c', 'str', 'r3, [r7, #0x24]'], ['0x4524aa', 'strb.w', 'r3, [r4, #0xac]']]
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x4523c6', 'ldr', 'r3, [pc, #0x13c]'], 'literal': {'address': '0x452504', 'value': '0xf85a60', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf85a60', 'value': '0x452271', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a64', 'value': '0x4523a5', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a68', 'value': '0x454fbd', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a6c', 'value': '0x44f9bf', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a70', 'value': '0x6f543531', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf85a74', 'value': '0x6f6c6f70', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf85a78', 'value': '0x614d7967', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf85a7c', 'value': '0x6567616e', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x45247c', 'ldr', 'r3, [pc, #0x88]'], 'literal': {'address': '0x452508', 'value': '0xf88418', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf88418', 'value': '0x87000d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8841c', 'value': '0x87000b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88420', 'value': '0x87000c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88424', 'value': '0x87000a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88428', 'value': '0x0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8842c', 'value': '0xf88458', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf88430', 'value': '0x4553f1', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf88434', 'value': '0x45536d', 'relocation_symbol': '', 'has_relocation': True}]}]
- Stops: [['0x4524be', 'pop.w']]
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
0x4524a8 movs r3, #0
0x4524aa strb.w r3, [r4, #0xac]
0x4524ae b #0x4524b6
0x4524b0 adds r6, #4
0x4524b2 cmp r6, #0x10
0x4524b4 bne #0x45248a
0x4524b6 mov r0, r4
0x4524b8 add.w r7, r7, #0x2c
0x4524bc mov sp, r7
0x4524be pop.w {r4, r5, r6, r7, r8, sb, sl, fp, pc}
```
### callee_0x4954ac
- Calls: [{'site': '0x4954c0', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x4954c6', 'target': '0x495494', 'plt': None, 'kind': 'bl'}, {'site': '0x4954d4', 'target': '0x1973f8', 'plt': {'slot': '0x13dee14', 'symbol': 'osal_valloc_msg_wait'}, 'kind': 'blx'}, {'site': '0x4954e8', 'target': '0x494d0e', 'plt': None, 'kind': 'bl'}, {'site': '0x4954fc', 'target': '0x1964f8', 'plt': {'slot': '0x13de978', 'symbol': 'memcpy'}, 'kind': 'blx'}, {'site': '0x495504', 'target': '0x1992a8', 'plt': {'slot': '0x13df788', 'symbol': 'osal_snd_msg'}, 'kind': 'blx'}, {'site': '0x495514', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x495530', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x49553a', 'target': '0x198648', 'plt': {'slot': '0x13df3bc', 'symbol': 'osal_free_msg'}, 'kind': 'blx'}, {'site': '0x49554a', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x4954fa', 'str', 'r3, [r7, #0x10]'], ['0x49551c', 'str', 'r0, [sp]'], ['0x49552e', 'str', 'r2, [sp]'], ['0x495540', 'str', 'r0, [sp]']]
- Selector 8 immediates: [['0x4954bc', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x4954b2', 'ldr', 'r4, [pc, #0xa8]'], 'literal': {'address': '0x49555c', 'value': '0x13f1a94', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x13f1a94', 'value': '0x9c015b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1a98', 'value': '0x87018a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1a9c', 'value': '0x870235', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aa0', 'value': '0x870236', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aa4', 'value': '0x870237', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aa8', 'value': '0x1001', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aac', 'value': '0x9', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1ab0', 'value': '0x2c', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4954b8', 'ldr', 'r3, [pc, #0xa4]'], 'literal': {'address': '0x495560', 'value': '0xf9d043', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9d042', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d046', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d04a', 'value': '0x5d434543', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d04e', 'value': '0x74657320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d052', 'value': '0x69746341', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d056', 'value': '0x72536576', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d05a', 'value': '0x73694c63', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d05e', 'value': '0x656e6574', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x4954de', 'ldr.w', 'r8, [pc, #0x94]'], 'literal': {'address': '0x495574', 'value': '0x13f1a98', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x13f1a98', 'value': '0x87018a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1a9c', 'value': '0x870235', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aa0', 'value': '0x870236', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aa4', 'value': '0x870237', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aa8', 'value': '0x1001', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1aac', 'value': '0x9', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1ab0', 'value': '0x2c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x13f1ab4', 'value': '0x1002', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x495512', 'ldr', 'r3, [pc, #0x50]'], 'literal': {'address': '0x495564', 'value': '0xf9d069', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9d068', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d06c', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d070', 'value': '0x5d434543', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d074', 'value': '0x47534d20', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d078', 'value': '0x535f4449', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d07c', 'value': '0x415f5445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d080', 'value': '0x56495443', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d084', 'value': '0x52535f45', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x495524', 'ldr', 'r3, [pc, #0x40]'], 'literal': {'address': '0x495568', 'value': '0xf9d09b', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9d09a', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d09e', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0a2', 'value': '0x5d434543', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0a6', 'value': '0x47534d20', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0aa', 'value': '0x535f4449', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0ae', 'value': '0x415f5445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0b2', 'value': '0x56495443', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0b6', 'value': '0x52535f45', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x495528', 'ldr', 'r3, [pc, #0x40]'], 'literal': {'address': '0x49556c', 'value': '0xf9d0db', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9d0da', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0de', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0e2', 'value': '0x5d434543', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0e6', 'value': '0x47534d20', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0ea', 'value': '0x535f4449', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0ee', 'value': '0x415f5445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0f2', 'value': '0x56495443', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d0f6', 'value': '0x52535f45', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x495548', 'ldr', 'r3, [pc, #0x24]'], 'literal': {'address': '0x495570', 'value': '0xf9d11e', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf9d11e', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d122', 'value': '0x435f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d126', 'value': '0x205d4345', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d12a', 'value': '0x5f47534d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d12e', 'value': '0x41524150', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d132', 'value': '0x45535f4d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d136', 'value': '0x43415f54', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf9d13a', 'value': '0x45564954', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x495558', 'pop.w']]
```asm
0x4954ac push.w {r4, r5, r6, r7, r8, lr}
0x4954b0 sub sp, #0x20
0x4954b2 ldr r4, [pc, #0xa8]
0x4954b4 movs r1, #0xa
0x4954b6 movs r2, #0
0x4954b8 ldr r3, [pc, #0xa4]
0x4954ba movs r0, #4
0x4954bc add r7, sp, #8
0x4954be mov r5, r4
0x4954c0 blx #0x1911b8
0x4954c4 adds r0, r7, #4
0x4954c6 bl #0x495494
0x4954ca ldr r0, [r4]
0x4954cc add.w r1, r7, #0x14
0x4954d0 movs r2, #0x10
0x4954d2 movs r3, #1
0x4954d4 blx #0x1973f8
0x4954d8 mov r6, r0
0x4954da cmp r0, #0
0x4954dc bne #0x495540
0x4954de ldr.w r8, [pc, #0x94]
0x4954e2 ldr r0, [r7, #0x14]
0x4954e4 ldr.w r1, [r8]
0x4954e8 bl #0x494d0e
0x4954ec ldr r2, [r7, #0x14]
0x4954ee cbz r2, #0x495528
0x4954f0 ldr.w r3, [r8]
0x4954f4 mov r0, r2
0x4954f6 adds r1, r7, #4
0x4954f8 movs r2, #0x10
0x4954fa str r3, [r7, #0x10]
0x4954fc blx #0x1964f8
0x495500 ldr r0, [r4]
0x495502 ldr r1, [r7, #0x14]
0x495504 blx #0x1992a8
0x495508 mov r4, r0
0x49550a cbnz r0, #0x49551c
0x49550c movs r0, #4
0x49550e movs r1, #0xa
0x495510 mov r2, r4
0x495512 ldr r3, [pc, #0x50]
0x495514 blx #0x1911b8
0x495518 mov r0, r4
0x49551a b #0x495552
0x49551c str r0, [sp]
0x49551e movs r1, #0xa
0x495520 movs r0, #1
0x495522 mov r2, r6
0x495524 ldr r3, [pc, #0x40]
0x495526 b #0x495530
0x495528 ldr r3, [pc, #0x40]
0x49552a movs r0, #1
0x49552c movs r1, #0xa
0x49552e str r2, [sp]
0x495530 blx #0x1911b8
0x495534 ldr r1, [r7, #0x14]
0x495536 cbz r1, #0x49554e
0x495538 ldr r0, [r5]
0x49553a blx #0x198648
0x49553e b #0x49554e
0x495540 str r0, [sp]
0x495542 movs r1, #0xa
0x495544 movs r0, #1
0x495546 movs r2, #0
0x495548 ldr r3, [pc, #0x24]
0x49554a blx #0x1911b8
0x49554e mov.w r0, #-1
0x495552 add.w r7, r7, #0x18
0x495556 mov sp, r7
0x495558 pop.w {r4, r5, r6, r7, r8, pc}
```
### Incoming direct BL candidates
- Count: 286
- {'site': '0x44fa3e', 'target': '0x44f9d8', 'contexts': [[['0x44fa1e', 'bfi', 'r4, r0, #0, #4'], ['0x44fa22', 'movs', 'r0, #0'], ['0x44fa24', 'bfi', 'r0, r1, #4, #0xc'], ['0x44fa28', 'strh', 'r0, [r7, #2]'], ['0x44fa2a', 'ldr', 'r1, [r7]'], ['0x44fa2c', 'mov', 'r0, r7'], ['0x44fa2e', 'strb', 'r4, [r7, #4]'], ['0x44fa30', 'add.w', 'r4, r7, #8'], ['0x44fa34', 'bfi', 'r1, r2, #8, #0xc'], ['0x44fa38', 'str', 'r1, [r7]'], ['0x44fa3a', 'strb', 'r3, [r4, #-0x8]!'], ['0x44fa3e', 'bl', '#0x44f9d8']], [['0x44fa1c', 'strh', 'r4, [r7, #4]'], ['0x44fa1e', 'bfi', 'r4, r0, #0, #4'], ['0x44fa22', 'movs', 'r0, #0'], ['0x44fa24', 'bfi', 'r0, r1, #4, #0xc'], ['0x44fa28', 'strh', 'r0, [r7, #2]'], ['0x44fa2a', 'ldr', 'r1, [r7]'], ['0x44fa2c', 'mov', 'r0, r7'], ['0x44fa2e', 'strb', 'r4, [r7, #4]'], ['0x44fa30', 'add.w', 'r4, r7, #8'], ['0x44fa34', 'bfi', 'r1, r2, #8, #0xc'], ['0x44fa38', 'str', 'r1, [r7]'], ['0x44fa3a', 'strb', 'r3, [r4, #-0x8]!'], ['0x44fa3e', 'bl', '#0x44f9d8']]]}
- {'site': '0x44fabc', 'target': '0x44f9d8', 'contexts': [[['0x44fa9c', 'blx', '#0x191ed8'], ['0x44faa0', 'movs', 'r1, r2'], ['0x44faa2', 'asrs', 'r6, r0, #0x18'], ['0x44faa4', 'str', 'r0, [r0, #0x24]'], ['0x44faa6', 'lsls', 'r7, r0, #5'], ['0x44faa8', 'push', '{r7, lr}'], ['0x44faaa', 'sub', 'sp, #8'], ['0x44faac', 'add', 'r7, sp, #0'], ['0x44faae', 'movs', 'r3, #0'], ['0x44fab0', 'str', 'r3, [r7, #4]'], ['0x44fab2', 'str', 'r3, [r7]'], ['0x44fab4', 'bfi', 'r3, r0, #4, #0xc'], ['0x44fab8', 'mov', 'r0, r7'], ['0x44faba', 'strh', 'r3, [r7, #4]'], ['0x44fabc', 'bl', '#0x44f9d8']], []]}
- {'site': '0x44faf2', 'target': '0x44f9d8', 'contexts': [[['0x44fad2', 'sub', 'sp, #0xc'], ['0x44fad4', 'add', 'r7, sp, #0'], ['0x44fad6', 'movs', 'r3, #0'], ['0x44fad8', 'add.w', 'r4, r7, #8'], ['0x44fadc', 'str', 'r3, [r7, #4]'], ['0x44fade', 'movs', 'r2, #1'], ['0x44fae0', 'bfi', 'r3, r0, #4, #0xc'], ['0x44fae4', 'mov', 'r0, r7'], ['0x44fae6', 'strh', 'r3, [r7, #4]'], ['0x44fae8', 'bfi', 'r3, r2, #0, #4'], ['0x44faec', 'strb', 'r3, [r7, #4]'], ['0x44faee', 'str', 'r1, [r4, #-0x8]!'], ['0x44faf2', 'bl', '#0x44f9d8']], [['0x44fad0', 'push', '{r4, r7, lr}'], ['0x44fad2', 'sub', 'sp, #0xc'], ['0x44fad4', 'add', 'r7, sp, #0'], ['0x44fad6', 'movs', 'r3, #0'], ['0x44fad8', 'add.w', 'r4, r7, #8'], ['0x44fadc', 'str', 'r3, [r7, #4]'], ['0x44fade', 'movs', 'r2, #1'], ['0x44fae0', 'bfi', 'r3, r0, #4, #0xc'], ['0x44fae4', 'mov', 'r0, r7'], ['0x44fae6', 'strh', 'r3, [r7, #4]'], ['0x44fae8', 'bfi', 'r3, r2, #0, #4'], ['0x44faec', 'strb', 'r3, [r7, #4]'], ['0x44faee', 'str', 'r1, [r4, #-0x8]!'], ['0x44faf2', 'bl', '#0x44f9d8']]]}
- {'site': '0x44fb2a', 'target': '0x44f9d8', 'contexts': [[['0x44fb0a', 'add', 'r7, sp, #0'], ['0x44fb0c', 'movs', 'r3, #0'], ['0x44fb0e', 'movs', 'r2, #3'], ['0x44fb10', 'str', 'r3, [r7, #4]'], ['0x44fb12', 'str', 'r3, [r7]'], ['0x44fb14', 'bfi', 'r3, r0, #4, #0xc'], ['0x44fb18', 'mov', 'r0, r7'], ['0x44fb1a', 'strh', 'r3, [r7, #4]'], ['0x44fb1c', 'bfi', 'r3, r2, #0, #4'], ['0x44fb20', 'strb', 'r3, [r7, #4]'], ['0x44fb22', 'movs', 'r3, #0'], ['0x44fb24', 'bfi', 'r3, r1, #4, #0xc'], ['0x44fb28', 'strh', 'r3, [r7, #2]'], ['0x44fb2a', 'bl', '#0x44f9d8']], [['0x44fb08', 'sub', 'sp, #8'], ['0x44fb0a', 'add', 'r7, sp, #0'], ['0x44fb0c', 'movs', 'r3, #0'], ['0x44fb0e', 'movs', 'r2, #3'], ['0x44fb10', 'str', 'r3, [r7, #4]'], ['0x44fb12', 'str', 'r3, [r7]'], ['0x44fb14', 'bfi', 'r3, r0, #4, #0xc'], ['0x44fb18', 'mov', 'r0, r7'], ['0x44fb1a', 'strh', 'r3, [r7, #4]'], ['0x44fb1c', 'bfi', 'r3, r2, #0, #4'], ['0x44fb20', 'strb', 'r3, [r7, #4]'], ['0x44fb22', 'movs', 'r3, #0'], ['0x44fb24', 'bfi', 'r3, r1, #4, #0xc'], ['0x44fb28', 'strh', 'r3, [r7, #2]'], ['0x44fb2a', 'bl', '#0x44f9d8']]]}
- {'site': '0x44fb62', 'target': '0x44f9d8', 'contexts': [[['0x44fb42', 'add', 'r7, sp, #0'], ['0x44fb44', 'movs', 'r3, #0'], ['0x44fb46', 'movs', 'r2, #4'], ['0x44fb48', 'str', 'r3, [r7, #4]'], ['0x44fb4a', 'str', 'r3, [r7]'], ['0x44fb4c', 'bfi', 'r3, r0, #4, #0xc'], ['0x44fb50', 'mov', 'r0, r7'], ['0x44fb52', 'strh', 'r3, [r7, #4]'], ['0x44fb54', 'bfi', 'r3, r2, #0, #4'], ['0x44fb58', 'strb', 'r3, [r7, #4]'], ['0x44fb5a', 'movs', 'r3, #0'], ['0x44fb5c', 'bfi', 'r3, r1, #4, #0xc'], ['0x44fb60', 'strh', 'r3, [r7, #2]'], ['0x44fb62', 'bl', '#0x44f9d8']], [['0x44fb40', 'sub', 'sp, #8'], ['0x44fb42', 'add', 'r7, sp, #0'], ['0x44fb44', 'movs', 'r3, #0'], ['0x44fb46', 'movs', 'r2, #4'], ['0x44fb48', 'str', 'r3, [r7, #4]'], ['0x44fb4a', 'str', 'r3, [r7]'], ['0x44fb4c', 'bfi', 'r3, r0, #4, #0xc'], ['0x44fb50', 'mov', 'r0, r7'], ['0x44fb52', 'strh', 'r3, [r7, #4]'], ['0x44fb54', 'bfi', 'r3, r2, #0, #4'], ['0x44fb58', 'strb', 'r3, [r7, #4]'], ['0x44fb5a', 'movs', 'r3, #0'], ['0x44fb5c', 'bfi', 'r3, r1, #4, #0xc'], ['0x44fb60', 'strh', 'r3, [r7, #2]'], ['0x44fb62', 'bl', '#0x44f9d8']]]}
- {'site': '0x44fc6a', 'target': '0x44faa8', 'contexts': [[['0x44fc4a', 'b', '#0x44fc6a'], ['0x44fc4c', 'movs', 'r0, #1'], ['0x44fc4e', 'movs', 'r1, #0xa'], ['0x44fc50', 'mov', 'r2, r4'], ['0x44fc52', 'ldr', 'r3, [pc, #0x28]'], ['0x44fc54', 'blx', '#0x1911b8'], ['0x44fc58', 'movs', 'r0, #0x58'], ['0x44fc5a', 'b', '#0x44fc6a'], ['0x44fc5c', 'movs', 'r0, #1'], ['0x44fc5e', 'movs', 'r1, #0xa'], ['0x44fc60', 'mov', 'r2, r4'], ['0x44fc62', 'ldr', 'r3, [pc, #0x1c]'], ['0x44fc64', 'blx', '#0x1911b8'], ['0x44fc68', 'movs', 'r0, #0x59'], ['0x44fc6a', 'bl', '#0x44faa8']], [['0x44fc48', 'movs', 'r0, #0x57'], ['0x44fc4a', 'b', '#0x44fc6a'], ['0x44fc4c', 'movs', 'r0, #1'], ['0x44fc4e', 'movs', 'r1, #0xa'], ['0x44fc50', 'mov', 'r2, r4'], ['0x44fc52', 'ldr', 'r3, [pc, #0x28]'], ['0x44fc54', 'blx', '#0x1911b8'], ['0x44fc58', 'movs', 'r0, #0x58'], ['0x44fc5a', 'b', '#0x44fc6a'], ['0x44fc5c', 'movs', 'r0, #1'], ['0x44fc5e', 'movs', 'r1, #0xa'], ['0x44fc60', 'mov', 'r2, r4'], ['0x44fc62', 'ldr', 'r3, [pc, #0x1c]'], ['0x44fc64', 'blx', '#0x1911b8'], ['0x44fc68', 'movs', 'r0, #0x59'], ['0x44fc6a', 'bl', '#0x44faa8']]]}
- {'site': '0x44fcd6', 'target': '0x44faa8', 'contexts': [[['0x44fcb6', 'b', '#0x44fcd6'], ['0x44fcb8', 'movs', 'r0, #1'], ['0x44fcba', 'movs', 'r1, #0xa'], ['0x44fcbc', 'mov', 'r2, r4'], ['0x44fcbe', 'ldr', 'r3, [pc, #0x28]'], ['0x44fcc0', 'blx', '#0x1911b8'], ['0x44fcc4', 'movs', 'r0, #0x5b'], ['0x44fcc6', 'b', '#0x44fcd6'], ['0x44fcc8', 'movs', 'r0, #1'], ['0x44fcca', 'movs', 'r1, #0xa'], ['0x44fccc', 'mov', 'r2, r4'], ['0x44fcce', 'ldr', 'r3, [pc, #0x1c]'], ['0x44fcd0', 'blx', '#0x1911b8'], ['0x44fcd4', 'movs', 'r0, #0x5c'], ['0x44fcd6', 'bl', '#0x44faa8']], [['0x44fcb4', 'movs', 'r0, #0x5a'], ['0x44fcb6', 'b', '#0x44fcd6'], ['0x44fcb8', 'movs', 'r0, #1'], ['0x44fcba', 'movs', 'r1, #0xa'], ['0x44fcbc', 'mov', 'r2, r4'], ['0x44fcbe', 'ldr', 'r3, [pc, #0x28]'], ['0x44fcc0', 'blx', '#0x1911b8'], ['0x44fcc4', 'movs', 'r0, #0x5b'], ['0x44fcc6', 'b', '#0x44fcd6'], ['0x44fcc8', 'movs', 'r0, #1'], ['0x44fcca', 'movs', 'r1, #0xa'], ['0x44fccc', 'mov', 'r2, r4'], ['0x44fcce', 'ldr', 'r3, [pc, #0x1c]'], ['0x44fcd0', 'blx', '#0x1911b8'], ['0x44fcd4', 'movs', 'r0, #0x5c'], ['0x44fcd6', 'bl', '#0x44faa8']]]}
- {'site': '0x44fcf8', 'target': '0x44faa8', 'contexts': [[['0x44fcd8', 'cdp2', 'p6, #0xe, c4, c7, c0, #1'], ['0x44fcdc', 'pop', '{r4, r5, r7, pc}'], ['0x44fcde', 'nop', ''], ['0x44fce0', 'movs', 'r5, r0'], ['0x44fce2', 'asrs', 'r6, r0, #0x18'], ['0x44fce4', 'ldrh', 'r7, [r0, r5]'], ['0x44fce6', 'lsls', 'r0, r7, #3'], ['0x44fce8', 'ldrh', 'r2, [r1, r6]'], ['0x44fcea', 'lsls', 'r0, r7, #3'], ['0x44fcec', 'ldrh', 'r5, [r1, r7]'], ['0x44fcee', 'lsls', 'r0, r7, #3'], ['0x44fcf0', 'push', '{r4, r5, r7, lr}'], ['0x44fcf2', 'movs', 'r0, #2'], ['0x44fcf4', 'ldr', 'r4, [pc, #0x1c]'], ['0x44fcf6', 'add', 'r7, sp, #0'], ['0x44fcf8', 'bl', '#0x44faa8']], [['0x44fcd6', 'bl', '#0x44faa8'], ['0x44fcda', 'mov', 'r0, r4'], ['0x44fcdc', 'pop', '{r4, r5, r7, pc}'], ['0x44fcde', 'nop', ''], ['0x44fce0', 'movs', 'r5, r0'], ['0x44fce2', 'asrs', 'r6, r0, #0x18'], ['0x44fce4', 'ldrh', 'r7, [r0, r5]'], ['0x44fce6', 'lsls', 'r0, r7, #3'], ['0x44fce8', 'ldrh', 'r2, [r1, r6]'], ['0x44fcea', 'lsls', 'r0, r7, #3'], ['0x44fcec', 'ldrh', 'r5, [r1, r7]'], ['0x44fcee', 'lsls', 'r0, r7, #3'], ['0x44fcf0', 'push', '{r4, r5, r7, lr}'], ['0x44fcf2', 'movs', 'r0, #2'], ['0x44fcf4', 'ldr', 'r4, [pc, #0x1c]'], ['0x44fcf6', 'add', 'r7, sp, #0'], ['0x44fcf8', 'bl', '#0x44faa8']]]}
- {'site': '0x450592', 'target': '0x45057e', 'contexts': [[['0x450572', 'add', 'r7, sp, #0'], ['0x450574', 'pop', '{r7, pc}'], ['0x450576', 'push', '{r7, lr}'], ['0x450578', 'adds', 'r0, #0x10'], ['0x45057a', 'add', 'r7, sp, #0'], ['0x45057c', 'pop', '{r7, pc}'], ['0x45057e', 'push', '{r7, lr}'], ['0x450580', 'add', 'r7, sp, #0'], ['0x450582', 'str', 'r1, [r0]'], ['0x450584', 'pop', '{r7, pc}'], ['0x450586', 'push', '{r7, lr}'], ['0x450588', 'sub', 'sp, #8'], ['0x45058a', 'mov', 'r3, r0'], ['0x45058c', 'add', 'r7, sp, #0'], ['0x45058e', 'adds', 'r0, r7, #4'], ['0x450590', 'ldr', 'r1, [r3, #0xc]'], ['0x450592', 'bl', '#0x45057e']], [['0x450570', 'adds', 'r0, #8'], ['0x450572', 'add', 'r7, sp, #0'], ['0x450574', 'pop', '{r7, pc}'], ['0x450576', 'push', '{r7, lr}'], ['0x450578', 'adds', 'r0, #0x10'], ['0x45057a', 'add', 'r7, sp, #0'], ['0x45057c', 'pop', '{r7, pc}'], ['0x45057e', 'push', '{r7, lr}'], ['0x450580', 'add', 'r7, sp, #0'], ['0x450582', 'str', 'r1, [r0]'], ['0x450584', 'pop', '{r7, pc}'], ['0x450586', 'push', '{r7, lr}'], ['0x450588', 'sub', 'sp, #8'], ['0x45058a', 'mov', 'r3, r0'], ['0x45058c', 'add', 'r7, sp, #0'], ['0x45058e', 'adds', 'r0, r7, #4'], ['0x450590', 'ldr', 'r1, [r3, #0xc]'], ['0x450592', 'bl', '#0x45057e']]]}
- {'site': '0x4505b4', 'target': '0x45057e', 'contexts': [[['0x450594', 'vqrshrun.s64', 'd22, q12, #0xc'], ['0x450598', 'add.w', 'r7, r7, #8'], ['0x45059c', 'mov', 'sp, r7'], ['0x45059e', 'pop', '{r7, pc}'], ['0x4505a0', 'push', '{r7, lr}'], ['0x4505a2', 'add', 'r7, sp, #0'], ['0x4505a4', 'bl', '#0x450586'], ['0x4505a8', 'pop', '{r7, pc}'], ['0x4505aa', 'push', '{r7, lr}'], ['0x4505ac', 'sub', 'sp, #8'], ['0x4505ae', 'add', 'r7, sp, #0'], ['0x4505b0', 'adds', 'r1, r0, #4'], ['0x4505b2', 'adds', 'r0, r7, #4'], ['0x4505b4', 'bl', '#0x45057e']], [['0x450592', 'bl', '#0x45057e'], ['0x450596', 'ldr', 'r0, [r7, #4]'], ['0x450598', 'add.w', 'r7, r7, #8'], ['0x45059c', 'mov', 'sp, r7'], ['0x45059e', 'pop', '{r7, pc}'], ['0x4505a0', 'push', '{r7, lr}'], ['0x4505a2', 'add', 'r7, sp, #0'], ['0x4505a4', 'bl', '#0x450586'], ['0x4505a8', 'pop', '{r7, pc}'], ['0x4505aa', 'push', '{r7, lr}'], ['0x4505ac', 'sub', 'sp, #8'], ['0x4505ae', 'add', 'r7, sp, #0'], ['0x4505b0', 'adds', 'r1, r0, #4'], ['0x4505b2', 'adds', 'r0, r7, #4'], ['0x4505b4', 'bl', '#0x45057e']]]}
- {'site': '0x4505c6', 'target': '0x4505aa', 'contexts': [[], [['0x4505a4', 'bl', '#0x450586'], ['0x4505a8', 'pop', '{r7, pc}'], ['0x4505aa', 'push', '{r7, lr}'], ['0x4505ac', 'sub', 'sp, #8'], ['0x4505ae', 'add', 'r7, sp, #0'], ['0x4505b0', 'adds', 'r1, r0, #4'], ['0x4505b2', 'adds', 'r0, r7, #4'], ['0x4505b4', 'bl', '#0x45057e'], ['0x4505b8', 'ldr', 'r0, [r7, #4]'], ['0x4505ba', 'add.w', 'r7, r7, #8'], ['0x4505be', 'mov', 'sp, r7'], ['0x4505c0', 'pop', '{r7, pc}'], ['0x4505c2', 'push', '{r7, lr}'], ['0x4505c4', 'add', 'r7, sp, #0'], ['0x4505c6', 'bl', '#0x4505aa']]]}
- {'site': '0x450c6c', 'target': '0x450c48', 'contexts': [[['0x450c4c', 'add', 'r7, sp, #0'], ['0x450c4e', 'movs', 'r1, #0'], ['0x450c50', 'movs', 'r2, #0x10'], ['0x450c52', 'adds', 'r0, #4'], ['0x450c54', 'blx', '#0x19320c'], ['0x450c58', 'movs', 'r3, #0'], ['0x450c5a', 'mov', 'r0, r4'], ['0x450c5c', 'str', 'r3, [r4, #0x14]'], ['0x450c5e', 'bl', '#0x450c36'], ['0x450c62', 'mov', 'r0, r4'], ['0x450c64', 'pop', '{r3, r4, r7, pc}'], ['0x450c66', 'push', '{r3, r4, r7, lr}'], ['0x450c68', 'mov', 'r4, r0'], ['0x450c6a', 'add', 'r7, sp, #0'], ['0x450c6c', 'bl', '#0x450c48']], [['0x450c4a', 'mov', 'r4, r0'], ['0x450c4c', 'add', 'r7, sp, #0'], ['0x450c4e', 'movs', 'r1, #0'], ['0x450c50', 'movs', 'r2, #0x10'], ['0x450c52', 'adds', 'r0, #4'], ['0x450c54', 'blx', '#0x19320c'], ['0x450c58', 'movs', 'r3, #0'], ['0x450c5a', 'mov', 'r0, r4'], ['0x450c5c', 'str', 'r3, [r4, #0x14]'], ['0x450c5e', 'bl', '#0x450c36'], ['0x450c62', 'mov', 'r0, r4'], ['0x450c64', 'pop', '{r3, r4, r7, pc}'], ['0x450c66', 'push', '{r3, r4, r7, lr}'], ['0x450c68', 'mov', 'r4, r0'], ['0x450c6a', 'add', 'r7, sp, #0'], ['0x450c6c', 'bl', '#0x450c48']]]}
- {'site': '0x450c7a', 'target': '0x450c66', 'contexts': [[['0x450c5a', 'mov', 'r0, r4'], ['0x450c5c', 'str', 'r3, [r4, #0x14]'], ['0x450c5e', 'bl', '#0x450c36'], ['0x450c62', 'mov', 'r0, r4'], ['0x450c64', 'pop', '{r3, r4, r7, pc}'], ['0x450c66', 'push', '{r3, r4, r7, lr}'], ['0x450c68', 'mov', 'r4, r0'], ['0x450c6a', 'add', 'r7, sp, #0'], ['0x450c6c', 'bl', '#0x450c48'], ['0x450c70', 'mov', 'r0, r4'], ['0x450c72', 'pop', '{r3, r4, r7, pc}'], ['0x450c74', 'push', '{r3, r4, r7, lr}'], ['0x450c76', 'mov', 'r4, r0'], ['0x450c78', 'add', 'r7, sp, #0'], ['0x450c7a', 'bl', '#0x450c66']], [['0x450c58', 'movs', 'r3, #0'], ['0x450c5a', 'mov', 'r0, r4'], ['0x450c5c', 'str', 'r3, [r4, #0x14]'], ['0x450c5e', 'bl', '#0x450c36'], ['0x450c62', 'mov', 'r0, r4'], ['0x450c64', 'pop', '{r3, r4, r7, pc}'], ['0x450c66', 'push', '{r3, r4, r7, lr}'], ['0x450c68', 'mov', 'r4, r0'], ['0x450c6a', 'add', 'r7, sp, #0'], ['0x450c6c', 'bl', '#0x450c48'], ['0x450c70', 'mov', 'r0, r4'], ['0x450c72', 'pop', '{r3, r4, r7, pc}'], ['0x450c74', 'push', '{r3, r4, r7, lr}'], ['0x450c76', 'mov', 'r4, r0'], ['0x450c78', 'add', 'r7, sp, #0'], ['0x450c7a', 'bl', '#0x450c66']]]}
- {'site': '0x451198', 'target': '0x44faa8', 'contexts': [[['0x451178', 'cdp2', 'p8, #0xa, c6, c4, c0, #0'], ['0x45117c', 'bl', '#0x4510f8'], ['0x451180', 'mov', 'r2, r0'], ['0x451182', 'cbz', 'r0, #0x45118c'], ['0x451184', 'mov', 'r1, r6'], ['0x451186', 'bl', '#0x49302c'], ['0x45118a', 'b', '#0x45119c'], ['0x45118c', 'movs', 'r0, #1'], ['0x45118e', 'movs', 'r1, #0xa'], ['0x451190', 'ldr', 'r3, [pc, #0x18]'], ['0x451192', 'blx', '#0x1911b8'], ['0x451196', 'movs', 'r0, #0x12'], ['0x451198', 'bl', '#0x44faa8']], [['0x451176', 'bl', '#0x44fec2'], ['0x45117a', 'ldr', 'r0, [r0]'], ['0x45117c', 'bl', '#0x4510f8'], ['0x451180', 'mov', 'r2, r0'], ['0x451182', 'cbz', 'r0, #0x45118c'], ['0x451184', 'mov', 'r1, r6'], ['0x451186', 'bl', '#0x49302c'], ['0x45118a', 'b', '#0x45119c'], ['0x45118c', 'movs', 'r0, #1'], ['0x45118e', 'movs', 'r1, #0xa'], ['0x451190', 'ldr', 'r3, [pc, #0x18]'], ['0x451192', 'blx', '#0x1911b8'], ['0x451196', 'movs', 'r0, #0x12'], ['0x451198', 'bl', '#0x44faa8']]]}
- {'site': '0x4511f8', 'target': '0x4511ea', 'contexts': [[], [['0x4511d6', 'bl', '#0x4511c0'], ['0x4511da', 'mov', 'r1, r0'], ['0x4511dc', 'adds', 'r0, r7, #4'], ['0x4511de', 'bl', '#0x4511c8'], ['0x4511e2', 'add.w', 'r7, r7, #8'], ['0x4511e6', 'mov', 'sp, r7'], ['0x4511e8', 'pop', '{r7, pc}'], ['0x4511ea', 'push', '{r7, lr}'], ['0x4511ec', 'adds', 'r0, #0x10'], ['0x4511ee', 'add', 'r7, sp, #0'], ['0x4511f0', 'pop', '{r7, pc}'], ['0x4511f2', 'push', '{r7, lr}'], ['0x4511f4', 'sub', 'sp, #8'], ['0x4511f6', 'add', 'r7, sp, #0'], ['0x4511f8', 'bl', '#0x4511ea']]]}
- {'site': '0x451200', 'target': '0x450948', 'contexts': [[], [['0x4511de', 'bl', '#0x4511c8'], ['0x4511e2', 'add.w', 'r7, r7, #8'], ['0x4511e6', 'mov', 'sp, r7'], ['0x4511e8', 'pop', '{r7, pc}'], ['0x4511ea', 'push', '{r7, lr}'], ['0x4511ec', 'adds', 'r0, #0x10'], ['0x4511ee', 'add', 'r7, sp, #0'], ['0x4511f0', 'pop', '{r7, pc}'], ['0x4511f2', 'push', '{r7, lr}'], ['0x4511f4', 'sub', 'sp, #8'], ['0x4511f6', 'add', 'r7, sp, #0'], ['0x4511f8', 'bl', '#0x4511ea'], ['0x4511fc', 'mov', 'r1, r0'], ['0x4511fe', 'adds', 'r0, r7, #4'], ['0x451200', 'bl', '#0x450948']]]}
- {'site': '0x451222', 'target': '0x450948', 'contexts': [[['0x451202', 'umull', 'pc, r1, r2, r7'], ['0x451206', 'lsls', 'r0, r1, #0x1c'], ['0x451208', 'mov', 'sp, r7'], ['0x45120a', 'pop', '{r7, pc}'], ['0x45120c', 'push', '{r7, lr}'], ['0x45120e', 'adds', 'r0, #0x10'], ['0x451210', 'add', 'r7, sp, #0'], ['0x451212', 'pop', '{r7, pc}'], ['0x451214', 'push', '{r7, lr}'], ['0x451216', 'sub', 'sp, #8'], ['0x451218', 'add', 'r7, sp, #0'], ['0x45121a', 'bl', '#0x45120c'], ['0x45121e', 'mov', 'r1, r0'], ['0x451220', 'adds', 'r0, r7, #4'], ['0x451222', 'bl', '#0x450948']], [['0x451200', 'bl', '#0x450948'], ['0x451204', 'add.w', 'r7, r7, #8'], ['0x451208', 'mov', 'sp, r7'], ['0x45120a', 'pop', '{r7, pc}'], ['0x45120c', 'push', '{r7, lr}'], ['0x45120e', 'adds', 'r0, #0x10'], ['0x451210', 'add', 'r7, sp, #0'], ['0x451212', 'pop', '{r7, pc}'], ['0x451214', 'push', '{r7, lr}'], ['0x451216', 'sub', 'sp, #8'], ['0x451218', 'add', 'r7, sp, #0'], ['0x45121a', 'bl', '#0x45120c'], ['0x45121e', 'mov', 'r1, r0'], ['0x451220', 'adds', 'r0, r7, #4'], ['0x451222', 'bl', '#0x450948']]]}
- {'site': '0x451242', 'target': '0x451214', 'contexts': [[['0x451222', 'bl', '#0x450948'], ['0x451226', 'add.w', 'r7, r7, #8'], ['0x45122a', 'mov', 'sp, r7'], ['0x45122c', 'pop', '{r7, pc}'], ['0x45122e', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x451232', 'sub', 'sp, #8'], ['0x451234', 'mov', 'r6, r0'], ['0x451236', 'add', 'r7, sp, #0'], ['0x451238', 'mov', 'r4, r1'], ['0x45123a', 'mov', 'r5, r2'], ['0x45123c', 'mov', 'r8, r3'], ['0x45123e', 'b', '#0x451264'], ['0x451240', 'mov', 'r0, r4'], ['0x451242', 'bl', '#0x451214']], [['0x451220', 'adds', 'r0, r7, #4'], ['0x451222', 'bl', '#0x450948'], ['0x451226', 'add.w', 'r7, r7, #8'], ['0x45122a', 'mov', 'sp, r7'], ['0x45122c', 'pop', '{r7, pc}'], ['0x45122e', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x451232', 'sub', 'sp, #8'], ['0x451234', 'mov', 'r6, r0'], ['0x451236', 'add', 'r7, sp, #0'], ['0x451238', 'mov', 'r4, r1'], ['0x45123a', 'mov', 'r5, r2'], ['0x45123c', 'mov', 'r8, r3'], ['0x45123e', 'b', '#0x451264'], ['0x451240', 'mov', 'r0, r4'], ['0x451242', 'bl', '#0x451214']]]}
- {'site': '0x45124c', 'target': '0x4508fa', 'contexts': [[['0x45122c', 'pop', '{r7, pc}'], ['0x45122e', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x451232', 'sub', 'sp, #8'], ['0x451234', 'mov', 'r6, r0'], ['0x451236', 'add', 'r7, sp, #0'], ['0x451238', 'mov', 'r4, r1'], ['0x45123a', 'mov', 'r5, r2'], ['0x45123c', 'mov', 'r8, r3'], ['0x45123e', 'b', '#0x451264'], ['0x451240', 'mov', 'r0, r4'], ['0x451242', 'bl', '#0x451214'], ['0x451246', 'mov', 'r2, r8'], ['0x451248', 'mov', 'r1, r0'], ['0x45124a', 'mov', 'r0, r6'], ['0x45124c', 'bl', '#0x4508fa']], [['0x45122a', 'mov', 'sp, r7'], ['0x45122c', 'pop', '{r7, pc}'], ['0x45122e', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x451232', 'sub', 'sp, #8'], ['0x451234', 'mov', 'r6, r0'], ['0x451236', 'add', 'r7, sp, #0'], ['0x451238', 'mov', 'r4, r1'], ['0x45123a', 'mov', 'r5, r2'], ['0x45123c', 'mov', 'r8, r3'], ['0x45123e', 'b', '#0x451264'], ['0x451240', 'mov', 'r0, r4'], ['0x451242', 'bl', '#0x451214'], ['0x451246', 'mov', 'r2, r8'], ['0x451248', 'mov', 'r1, r0'], ['0x45124a', 'mov', 'r0, r6'], ['0x45124c', 'bl', '#0x4508fa']]]}
- {'site': '0x451256', 'target': '0x450420', 'contexts': [[['0x451236', 'add', 'r7, sp, #0'], ['0x451238', 'mov', 'r4, r1'], ['0x45123a', 'mov', 'r5, r2'], ['0x45123c', 'mov', 'r8, r3'], ['0x45123e', 'b', '#0x451264'], ['0x451240', 'mov', 'r0, r4'], ['0x451242', 'bl', '#0x451214'], ['0x451246', 'mov', 'r2, r8'], ['0x451248', 'mov', 'r1, r0'], ['0x45124a', 'mov', 'r0, r6'], ['0x45124c', 'bl', '#0x4508fa'], ['0x451250', 'cbnz', 'r0, #0x45125c'], ['0x451252', 'mov', 'r0, r4'], ['0x451254', 'mov', 'r5, r4'], ['0x451256', 'bl', '#0x450420']], [['0x451234', 'mov', 'r6, r0'], ['0x451236', 'add', 'r7, sp, #0'], ['0x451238', 'mov', 'r4, r1'], ['0x45123a', 'mov', 'r5, r2'], ['0x45123c', 'mov', 'r8, r3'], ['0x45123e', 'b', '#0x451264'], ['0x451240', 'mov', 'r0, r4'], ['0x451242', 'bl', '#0x451214'], ['0x451246', 'mov', 'r2, r8'], ['0x451248', 'mov', 'r1, r0'], ['0x45124a', 'mov', 'r0, r6'], ['0x45124c', 'bl', '#0x4508fa'], ['0x451250', 'cbnz', 'r0, #0x45125c'], ['0x451252', 'mov', 'r0, r4'], ['0x451254', 'mov', 'r5, r4'], ['0x451256', 'bl', '#0x450420']]]}
- {'site': '0x45125e', 'target': '0x450418', 'contexts': [[['0x45123e', 'b', '#0x451264'], ['0x451240', 'mov', 'r0, r4'], ['0x451242', 'bl', '#0x451214'], ['0x451246', 'mov', 'r2, r8'], ['0x451248', 'mov', 'r1, r0'], ['0x45124a', 'mov', 'r0, r6'], ['0x45124c', 'bl', '#0x4508fa'], ['0x451250', 'cbnz', 'r0, #0x45125c'], ['0x451252', 'mov', 'r0, r4'], ['0x451254', 'mov', 'r5, r4'], ['0x451256', 'bl', '#0x450420'], ['0x45125a', 'b', '#0x451262'], ['0x45125c', 'mov', 'r0, r4'], ['0x45125e', 'bl', '#0x450418']], [['0x45123c', 'mov', 'r8, r3'], ['0x45123e', 'b', '#0x451264'], ['0x451240', 'mov', 'r0, r4'], ['0x451242', 'bl', '#0x451214'], ['0x451246', 'mov', 'r2, r8'], ['0x451248', 'mov', 'r1, r0'], ['0x45124a', 'mov', 'r0, r6'], ['0x45124c', 'bl', '#0x4508fa'], ['0x451250', 'cbnz', 'r0, #0x45125c'], ['0x451252', 'mov', 'r0, r4'], ['0x451254', 'mov', 'r5, r4'], ['0x451256', 'bl', '#0x450420'], ['0x45125a', 'b', '#0x451262'], ['0x45125c', 'mov', 'r0, r4'], ['0x45125e', 'bl', '#0x450418']]]}
- {'site': '0x45126c', 'target': '0x45057e', 'contexts': [[['0x45124c', 'bl', '#0x4508fa'], ['0x451250', 'cbnz', 'r0, #0x45125c'], ['0x451252', 'mov', 'r0, r4'], ['0x451254', 'mov', 'r5, r4'], ['0x451256', 'bl', '#0x450420'], ['0x45125a', 'b', '#0x451262'], ['0x45125c', 'mov', 'r0, r4'], ['0x45125e', 'bl', '#0x450418'], ['0x451262', 'mov', 'r4, r0'], ['0x451264', 'cmp', 'r4, #0'], ['0x451266', 'bne', '#0x451240'], ['0x451268', 'adds', 'r0, r7, #4'], ['0x45126a', 'mov', 'r1, r5'], ['0x45126c', 'bl', '#0x45057e']], [['0x45124a', 'mov', 'r0, r6'], ['0x45124c', 'bl', '#0x4508fa'], ['0x451250', 'cbnz', 'r0, #0x45125c'], ['0x451252', 'mov', 'r0, r4'], ['0x451254', 'mov', 'r5, r4'], ['0x451256', 'bl', '#0x450420'], ['0x45125a', 'b', '#0x451262'], ['0x45125c', 'mov', 'r0, r4'], ['0x45125e', 'bl', '#0x450418'], ['0x451262', 'mov', 'r4, r0'], ['0x451264', 'cmp', 'r4, #0'], ['0x451266', 'bne', '#0x451240'], ['0x451268', 'adds', 'r0, r7, #4'], ['0x45126a', 'mov', 'r1, r5'], ['0x45126c', 'bl', '#0x45057e']]]}
- {'site': '0x451286', 'target': '0x45006e', 'contexts': [[['0x451266', 'bne', '#0x451240'], ['0x451268', 'adds', 'r0, r7, #4'], ['0x45126a', 'mov', 'r1, r5'], ['0x45126c', 'bl', '#0x45057e'], ['0x451270', 'ldr', 'r0, [r7, #4]'], ['0x451272', 'add.w', 'r7, r7, #8'], ['0x451276', 'mov', 'sp, r7'], ['0x451278', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x45127c', 'push', '{r4, r5, r6, r7, lr}'], ['0x45127e', 'sub', 'sp, #0xc'], ['0x451280', 'add', 'r7, sp, #0'], ['0x451282', 'mov', 'r4, r0'], ['0x451284', 'mov', 'r5, r1'], ['0x451286', 'bl', '#0x45006e']], [['0x451264', 'cmp', 'r4, #0'], ['0x451266', 'bne', '#0x451240'], ['0x451268', 'adds', 'r0, r7, #4'], ['0x45126a', 'mov', 'r1, r5'], ['0x45126c', 'bl', '#0x45057e'], ['0x451270', 'ldr', 'r0, [r7, #4]'], ['0x451272', 'add.w', 'r7, r7, #8'], ['0x451276', 'mov', 'sp, r7'], ['0x451278', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x45127c', 'push', '{r4, r5, r6, r7, lr}'], ['0x45127e', 'sub', 'sp, #0xc'], ['0x451280', 'add', 'r7, sp, #0'], ['0x451282', 'mov', 'r4, r0'], ['0x451284', 'mov', 'r5, r1'], ['0x451286', 'bl', '#0x45006e']]]}
- {'site': '0x45128e', 'target': '0x45051e', 'contexts': [[], [['0x45126c', 'bl', '#0x45057e'], ['0x451270', 'ldr', 'r0, [r7, #4]'], ['0x451272', 'add.w', 'r7, r7, #8'], ['0x451276', 'mov', 'sp, r7'], ['0x451278', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x45127c', 'push', '{r4, r5, r6, r7, lr}'], ['0x45127e', 'sub', 'sp, #0xc'], ['0x451280', 'add', 'r7, sp, #0'], ['0x451282', 'mov', 'r4, r0'], ['0x451284', 'mov', 'r5, r1'], ['0x451286', 'bl', '#0x45006e'], ['0x45128a', 'mov', 'r6, r0'], ['0x45128c', 'mov', 'r0, r4'], ['0x45128e', 'bl', '#0x45051e']]]}
- {'site': '0x45129a', 'target': '0x45122e', 'contexts': [[['0x45127a', 'strh', 'r0, [r6, #0xe]'], ['0x45127c', 'push', '{r4, r5, r6, r7, lr}'], ['0x45127e', 'sub', 'sp, #0xc'], ['0x451280', 'add', 'r7, sp, #0'], ['0x451282', 'mov', 'r4, r0'], ['0x451284', 'mov', 'r5, r1'], ['0x451286', 'bl', '#0x45006e'], ['0x45128a', 'mov', 'r6, r0'], ['0x45128c', 'mov', 'r0, r4'], ['0x45128e', 'bl', '#0x45051e'], ['0x451292', 'mov', 'r1, r6'], ['0x451294', 'mov', 'r3, r5'], ['0x451296', 'mov', 'r2, r0'], ['0x451298', 'mov', 'r0, r4'], ['0x45129a', 'bl', '#0x45122e']], [['0x451278', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x45127c', 'push', '{r4, r5, r6, r7, lr}'], ['0x45127e', 'sub', 'sp, #0xc'], ['0x451280', 'add', 'r7, sp, #0'], ['0x451282', 'mov', 'r4, r0'], ['0x451284', 'mov', 'r5, r1'], ['0x451286', 'bl', '#0x45006e'], ['0x45128a', 'mov', 'r6, r0'], ['0x45128c', 'mov', 'r0, r4'], ['0x45128e', 'bl', '#0x45051e'], ['0x451292', 'mov', 'r1, r6'], ['0x451294', 'mov', 'r3, r5'], ['0x451296', 'mov', 'r2, r0'], ['0x451298', 'mov', 'r0, r4'], ['0x45129a', 'bl', '#0x45122e']]]}
- {'site': '0x4512a2', 'target': '0x4505aa', 'contexts': [[['0x451282', 'mov', 'r4, r0'], ['0x451284', 'mov', 'r5, r1'], ['0x451286', 'bl', '#0x45006e'], ['0x45128a', 'mov', 'r6, r0'], ['0x45128c', 'mov', 'r0, r4'], ['0x45128e', 'bl', '#0x45051e'], ['0x451292', 'mov', 'r1, r6'], ['0x451294', 'mov', 'r3, r5'], ['0x451296', 'mov', 'r2, r0'], ['0x451298', 'mov', 'r0, r4'], ['0x45129a', 'bl', '#0x45122e'], ['0x45129e', 'str', 'r0, [r7, #4]'], ['0x4512a0', 'mov', 'r0, r4'], ['0x4512a2', 'bl', '#0x4505aa']], [['0x451280', 'add', 'r7, sp, #0'], ['0x451282', 'mov', 'r4, r0'], ['0x451284', 'mov', 'r5, r1'], ['0x451286', 'bl', '#0x45006e'], ['0x45128a', 'mov', 'r6, r0'], ['0x45128c', 'mov', 'r0, r4'], ['0x45128e', 'bl', '#0x45051e'], ['0x451292', 'mov', 'r1, r6'], ['0x451294', 'mov', 'r3, r5'], ['0x451296', 'mov', 'r2, r0'], ['0x451298', 'mov', 'r0, r4'], ['0x45129a', 'bl', '#0x45122e'], ['0x45129e', 'str', 'r0, [r7, #4]'], ['0x4512a0', 'mov', 'r0, r4'], ['0x4512a2', 'bl', '#0x4505aa']]]}
- {'site': '0x4512ac', 'target': '0x44ff16', 'contexts': [[['0x45128c', 'mov', 'r0, r4'], ['0x45128e', 'bl', '#0x45051e'], ['0x451292', 'mov', 'r1, r6'], ['0x451294', 'mov', 'r3, r5'], ['0x451296', 'mov', 'r2, r0'], ['0x451298', 'mov', 'r0, r4'], ['0x45129a', 'bl', '#0x45122e'], ['0x45129e', 'str', 'r0, [r7, #4]'], ['0x4512a0', 'mov', 'r0, r4'], ['0x4512a2', 'bl', '#0x4505aa'], ['0x4512a6', 'mov', 'r1, r7'], ['0x4512a8', 'str', 'r0, [r7]'], ['0x4512aa', 'adds', 'r0, r7, #4'], ['0x4512ac', 'bl', '#0x44ff16']], [['0x45128a', 'mov', 'r6, r0'], ['0x45128c', 'mov', 'r0, r4'], ['0x45128e', 'bl', '#0x45051e'], ['0x451292', 'mov', 'r1, r6'], ['0x451294', 'mov', 'r3, r5'], ['0x451296', 'mov', 'r2, r0'], ['0x451298', 'mov', 'r0, r4'], ['0x45129a', 'bl', '#0x45122e'], ['0x45129e', 'str', 'r0, [r7, #4]'], ['0x4512a0', 'mov', 'r0, r4'], ['0x4512a2', 'bl', '#0x4505aa'], ['0x4512a6', 'mov', 'r1, r7'], ['0x4512a8', 'str', 'r0, [r7]'], ['0x4512aa', 'adds', 'r0, r7, #4'], ['0x4512ac', 'bl', '#0x44ff16']]]}
- {'site': '0x4512b4', 'target': '0x4511f2', 'contexts': [[['0x451294', 'mov', 'r3, r5'], ['0x451296', 'mov', 'r2, r0'], ['0x451298', 'mov', 'r0, r4'], ['0x45129a', 'bl', '#0x45122e'], ['0x45129e', 'str', 'r0, [r7, #4]'], ['0x4512a0', 'mov', 'r0, r4'], ['0x4512a2', 'bl', '#0x4505aa'], ['0x4512a6', 'mov', 'r1, r7'], ['0x4512a8', 'str', 'r0, [r7]'], ['0x4512aa', 'adds', 'r0, r7, #4'], ['0x4512ac', 'bl', '#0x44ff16'], ['0x4512b0', 'cbnz', 'r0, #0x4512c4'], ['0x4512b2', 'ldr', 'r0, [r7, #4]'], ['0x4512b4', 'bl', '#0x4511f2']], [['0x451292', 'mov', 'r1, r6'], ['0x451294', 'mov', 'r3, r5'], ['0x451296', 'mov', 'r2, r0'], ['0x451298', 'mov', 'r0, r4'], ['0x45129a', 'bl', '#0x45122e'], ['0x45129e', 'str', 'r0, [r7, #4]'], ['0x4512a0', 'mov', 'r0, r4'], ['0x4512a2', 'bl', '#0x4505aa'], ['0x4512a6', 'mov', 'r1, r7'], ['0x4512a8', 'str', 'r0, [r7]'], ['0x4512aa', 'adds', 'r0, r7, #4'], ['0x4512ac', 'bl', '#0x44ff16'], ['0x4512b0', 'cbnz', 'r0, #0x4512c4'], ['0x4512b2', 'ldr', 'r0, [r7, #4]'], ['0x4512b4', 'bl', '#0x4511f2']]]}
- {'site': '0x4512be', 'target': '0x4508fa', 'contexts': [[['0x45129e', 'str', 'r0, [r7, #4]'], ['0x4512a0', 'mov', 'r0, r4'], ['0x4512a2', 'bl', '#0x4505aa'], ['0x4512a6', 'mov', 'r1, r7'], ['0x4512a8', 'str', 'r0, [r7]'], ['0x4512aa', 'adds', 'r0, r7, #4'], ['0x4512ac', 'bl', '#0x44ff16'], ['0x4512b0', 'cbnz', 'r0, #0x4512c4'], ['0x4512b2', 'ldr', 'r0, [r7, #4]'], ['0x4512b4', 'bl', '#0x4511f2'], ['0x4512b8', 'mov', 'r1, r5'], ['0x4512ba', 'mov', 'r2, r0'], ['0x4512bc', 'mov', 'r0, r4'], ['0x4512be', 'bl', '#0x4508fa']], [['0x45129c', 'vshr.u8', 'q11, q12, #8'], ['0x4512a0', 'mov', 'r0, r4'], ['0x4512a2', 'bl', '#0x4505aa'], ['0x4512a6', 'mov', 'r1, r7'], ['0x4512a8', 'str', 'r0, [r7]'], ['0x4512aa', 'adds', 'r0, r7, #4'], ['0x4512ac', 'bl', '#0x44ff16'], ['0x4512b0', 'cbnz', 'r0, #0x4512c4'], ['0x4512b2', 'ldr', 'r0, [r7, #4]'], ['0x4512b4', 'bl', '#0x4511f2'], ['0x4512b8', 'mov', 'r1, r5'], ['0x4512ba', 'mov', 'r2, r0'], ['0x4512bc', 'mov', 'r0, r4'], ['0x4512be', 'bl', '#0x4508fa']]]}
- {'site': '0x4512c6', 'target': '0x4505aa', 'contexts': [[['0x4512a6', 'mov', 'r1, r7'], ['0x4512a8', 'str', 'r0, [r7]'], ['0x4512aa', 'adds', 'r0, r7, #4'], ['0x4512ac', 'bl', '#0x44ff16'], ['0x4512b0', 'cbnz', 'r0, #0x4512c4'], ['0x4512b2', 'ldr', 'r0, [r7, #4]'], ['0x4512b4', 'bl', '#0x4511f2'], ['0x4512b8', 'mov', 'r1, r5'], ['0x4512ba', 'mov', 'r2, r0'], ['0x4512bc', 'mov', 'r0, r4'], ['0x4512be', 'bl', '#0x4508fa'], ['0x4512c2', 'cbz', 'r0, #0x4512cc'], ['0x4512c4', 'mov', 'r0, r4'], ['0x4512c6', 'bl', '#0x4505aa']], []]}
- {'site': '0x4512da', 'target': '0x45127c', 'contexts': [[['0x4512ba', 'mov', 'r2, r0'], ['0x4512bc', 'mov', 'r0, r4'], ['0x4512be', 'bl', '#0x4508fa'], ['0x4512c2', 'cbz', 'r0, #0x4512cc'], ['0x4512c4', 'mov', 'r0, r4'], ['0x4512c6', 'bl', '#0x4505aa'], ['0x4512ca', 'b', '#0x4512ce'], ['0x4512cc', 'ldr', 'r0, [r7, #4]'], ['0x4512ce', 'add.w', 'r7, r7, #0xc'], ['0x4512d2', 'mov', 'sp, r7'], ['0x4512d4', 'pop', '{r4, r5, r6, r7, pc}'], ['0x4512d6', 'push', '{r7, lr}'], ['0x4512d8', 'add', 'r7, sp, #0'], ['0x4512da', 'bl', '#0x45127c']], [['0x4512b8', 'mov', 'r1, r5'], ['0x4512ba', 'mov', 'r2, r0'], ['0x4512bc', 'mov', 'r0, r4'], ['0x4512be', 'bl', '#0x4508fa'], ['0x4512c2', 'cbz', 'r0, #0x4512cc'], ['0x4512c4', 'mov', 'r0, r4'], ['0x4512c6', 'bl', '#0x4505aa'], ['0x4512ca', 'b', '#0x4512ce'], ['0x4512cc', 'ldr', 'r0, [r7, #4]'], ['0x4512ce', 'add.w', 'r7, r7, #0xc'], ['0x4512d2', 'mov', 'sp, r7'], ['0x4512d4', 'pop', '{r4, r5, r6, r7, pc}'], ['0x4512d6', 'push', '{r7, lr}'], ['0x4512d8', 'add', 'r7, sp, #0'], ['0x4512da', 'bl', '#0x45127c']]]}
- {'site': '0x4512f4', 'target': '0x4512d6', 'contexts': [[['0x4512d4', 'pop', '{r4, r5, r6, r7, pc}'], ['0x4512d6', 'push', '{r7, lr}'], ['0x4512d8', 'add', 'r7, sp, #0'], ['0x4512da', 'bl', '#0x45127c'], ['0x4512de', 'pop', '{r7, pc}'], ['0x4512e0', 'push', '{r4, r7, lr}'], ['0x4512e2', 'sub', 'sp, #0x14'], ['0x4512e4', 'ldr', 'r4, [pc, #0x4c]'], ['0x4512e6', 'add', 'r7, sp, #0'], ['0x4512e8', 'add.w', 'r1, r7, #0x10'], ['0x4512ec', 'str', 'r0, [r1, #-0xc]!'], ['0x4512f0', 'ldr', 'r0, [r4]'], ['0x4512f2', 'adds', 'r0, #0x18'], ['0x4512f4', 'bl', '#0x4512d6']], [['0x4512d2', 'mov', 'sp, r7'], ['0x4512d4', 'pop', '{r4, r5, r6, r7, pc}'], ['0x4512d6', 'push', '{r7, lr}'], ['0x4512d8', 'add', 'r7, sp, #0'], ['0x4512da', 'bl', '#0x45127c'], ['0x4512de', 'pop', '{r7, pc}'], ['0x4512e0', 'push', '{r4, r7, lr}'], ['0x4512e2', 'sub', 'sp, #0x14'], ['0x4512e4', 'ldr', 'r4, [pc, #0x4c]'], ['0x4512e6', 'add', 'r7, sp, #0'], ['0x4512e8', 'add.w', 'r1, r7, #0x10'], ['0x4512ec', 'str', 'r0, [r1, #-0xc]!'], ['0x4512f0', 'ldr', 'r0, [r4]'], ['0x4512f2', 'adds', 'r0, #0x18'], ['0x4512f4', 'bl', '#0x4512d6']]]}
- {'site': '0x4512fe', 'target': '0x4505c2', 'contexts': [[['0x4512de', 'pop', '{r7, pc}'], ['0x4512e0', 'push', '{r4, r7, lr}'], ['0x4512e2', 'sub', 'sp, #0x14'], ['0x4512e4', 'ldr', 'r4, [pc, #0x4c]'], ['0x4512e6', 'add', 'r7, sp, #0'], ['0x4512e8', 'add.w', 'r1, r7, #0x10'], ['0x4512ec', 'str', 'r0, [r1, #-0xc]!'], ['0x4512f0', 'ldr', 'r0, [r4]'], ['0x4512f2', 'adds', 'r0, #0x18'], ['0x4512f4', 'bl', '#0x4512d6'], ['0x4512f8', 'str', 'r0, [r7, #0xc]'], ['0x4512fa', 'ldr', 'r0, [r4]'], ['0x4512fc', 'adds', 'r0, #0x18'], ['0x4512fe', 'bl', '#0x4505c2']], []]}
- {'site': '0x45130c', 'target': '0x44fe5e', 'contexts': [[['0x4512ec', 'str', 'r0, [r1, #-0xc]!'], ['0x4512f0', 'ldr', 'r0, [r4]'], ['0x4512f2', 'adds', 'r0, #0x18'], ['0x4512f4', 'bl', '#0x4512d6'], ['0x4512f8', 'str', 'r0, [r7, #0xc]'], ['0x4512fa', 'ldr', 'r0, [r4]'], ['0x4512fc', 'adds', 'r0, #0x18'], ['0x4512fe', 'bl', '#0x4505c2'], ['0x451302', 'add.w', 'r1, r7, #8'], ['0x451306', 'str', 'r0, [r7, #8]'], ['0x451308', 'add.w', 'r0, r7, #0xc'], ['0x45130c', 'bl', '#0x44fe5e']], [['0x4512ea', 'lsls', 'r0, r2, #4'], ['0x4512ec', 'str', 'r0, [r1, #-0xc]!'], ['0x4512f0', 'ldr', 'r0, [r4]'], ['0x4512f2', 'adds', 'r0, #0x18'], ['0x4512f4', 'bl', '#0x4512d6'], ['0x4512f8', 'str', 'r0, [r7, #0xc]'], ['0x4512fa', 'ldr', 'r0, [r4]'], ['0x4512fc', 'adds', 'r0, #0x18'], ['0x4512fe', 'bl', '#0x4505c2'], ['0x451302', 'add.w', 'r1, r7, #8'], ['0x451306', 'str', 'r0, [r7, #8]'], ['0x451308', 'add.w', 'r0, r7, #0xc'], ['0x45130c', 'bl', '#0x44fe5e']]]}
- {'site': '0x451318', 'target': '0x44fe6e', 'contexts': [[['0x4512f8', 'str', 'r0, [r7, #0xc]'], ['0x4512fa', 'ldr', 'r0, [r4]'], ['0x4512fc', 'adds', 'r0, #0x18'], ['0x4512fe', 'bl', '#0x4505c2'], ['0x451302', 'add.w', 'r1, r7, #8'], ['0x451306', 'str', 'r0, [r7, #8]'], ['0x451308', 'add.w', 'r0, r7, #0xc'], ['0x45130c', 'bl', '#0x44fe5e'], ['0x451310', 'mov', 'r4, r0'], ['0x451312', 'cbz', 'r0, #0x451320'], ['0x451314', 'add.w', 'r0, r7, #0xc'], ['0x451318', 'bl', '#0x44fe6e']], [['0x4512f6', 'vshr.u64', 'q11, q12, #0x11'], ['0x4512fa', 'ldr', 'r0, [r4]'], ['0x4512fc', 'adds', 'r0, #0x18'], ['0x4512fe', 'bl', '#0x4505c2'], ['0x451302', 'add.w', 'r1, r7, #8'], ['0x451306', 'str', 'r0, [r7, #8]'], ['0x451308', 'add.w', 'r0, r7, #0xc'], ['0x45130c', 'bl', '#0x44fe5e'], ['0x451310', 'mov', 'r4, r0'], ['0x451312', 'cbz', 'r0, #0x451320'], ['0x451314', 'add.w', 'r0, r7, #0xc'], ['0x451318', 'bl', '#0x44fe6e']]]}
- {'site': '0x451324', 'target': '0x44fb3e', 'contexts': [[['0x451304', 'lsls', 'r0, r1, #4'], ['0x451306', 'str', 'r0, [r7, #8]'], ['0x451308', 'add.w', 'r0, r7, #0xc'], ['0x45130c', 'bl', '#0x44fe5e'], ['0x451310', 'mov', 'r4, r0'], ['0x451312', 'cbz', 'r0, #0x451320'], ['0x451314', 'add.w', 'r0, r7, #0xc'], ['0x451318', 'bl', '#0x44fe6e'], ['0x45131c', 'ldr', 'r0, [r0, #4]'], ['0x45131e', 'b', '#0x45132a'], ['0x451320', 'movs', 'r0, #0x20'], ['0x451322', 'ldr', 'r1, [r7, #4]'], ['0x451324', 'bl', '#0x44fb3e']], [['0x451302', 'add.w', 'r1, r7, #8'], ['0x451306', 'str', 'r0, [r7, #8]'], ['0x451308', 'add.w', 'r0, r7, #0xc'], ['0x45130c', 'bl', '#0x44fe5e'], ['0x451310', 'mov', 'r4, r0'], ['0x451312', 'cbz', 'r0, #0x451320'], ['0x451314', 'add.w', 'r0, r7, #0xc'], ['0x451318', 'bl', '#0x44fe6e'], ['0x45131c', 'ldr', 'r0, [r0, #4]'], ['0x45131e', 'b', '#0x45132a'], ['0x451320', 'movs', 'r0, #0x20'], ['0x451322', 'ldr', 'r1, [r7, #4]'], ['0x451324', 'bl', '#0x44fb3e']]]}
- {'site': '0x45133c', 'target': '0x4512e0', 'contexts': [[['0x45131c', 'ldr', 'r0, [r0, #4]'], ['0x45131e', 'b', '#0x45132a'], ['0x451320', 'movs', 'r0, #0x20'], ['0x451322', 'ldr', 'r1, [r7, #4]'], ['0x451324', 'bl', '#0x44fb3e'], ['0x451328', 'mov', 'r0, r4'], ['0x45132a', 'add.w', 'r7, r7, #0x14'], ['0x45132e', 'mov', 'sp, r7'], ['0x451330', 'pop', '{r4, r7, pc}'], ['0x451332', 'nop', ''], ['0x451334', 'str', 'r0, [r0, #0x24]'], ['0x451336', 'lsls', 'r7, r0, #5'], ['0x451338', 'push', '{r7, lr}'], ['0x45133a', 'add', 'r7, sp, #0'], ['0x45133c', 'bl', '#0x4512e0']], [['0x45131a', 'stc2', 'p8, c6, [sb, #0x100]!'], ['0x45131e', 'b', '#0x45132a'], ['0x451320', 'movs', 'r0, #0x20'], ['0x451322', 'ldr', 'r1, [r7, #4]'], ['0x451324', 'bl', '#0x44fb3e'], ['0x451328', 'mov', 'r0, r4'], ['0x45132a', 'add.w', 'r7, r7, #0x14'], ['0x45132e', 'mov', 'sp, r7'], ['0x451330', 'pop', '{r4, r7, pc}'], ['0x451332', 'nop', ''], ['0x451334', 'str', 'r0, [r0, #0x24]'], ['0x451336', 'lsls', 'r7, r0, #5'], ['0x451338', 'push', '{r7, lr}'], ['0x45133a', 'add', 'r7, sp, #0'], ['0x45133c', 'bl', '#0x4512e0']]]}
- {'site': '0x4516d0', 'target': '0x44fe6e', 'contexts': [[['0x4516b0', 'movs', 'r1, #0xa'], ['0x4516b2', 'movs', 'r2, #0'], ['0x4516b4', 'ldr', 'r3, [pc, #0x1f4]'], ['0x4516b6', 'str', 'r0, [sp]'], ['0x4516b8', 'movs', 'r0, #1'], ['0x4516ba', 'blx', '#0x1911b8'], ['0x4516be', 'movs', 'r0, #1'], ['0x4516c0', 'movs', 'r1, #0xa'], ['0x4516c2', 'movs', 'r2, #0'], ['0x4516c4', 'ldr', 'r3, [pc, #0x1e8]'], ['0x4516c6', 'blx', '#0x1911b8'], ['0x4516ca', 'b', '#0x4516e4'], ['0x4516cc', 'add.w', 'r0, r7, #0x18'], ['0x4516d0', 'bl', '#0x44fe6e']], [['0x4516ae', 'stc2', 'p1, c2, [ip, #-0x28]!'], ['0x4516b2', 'movs', 'r2, #0'], ['0x4516b4', 'ldr', 'r3, [pc, #0x1f4]'], ['0x4516b6', 'str', 'r0, [sp]'], ['0x4516b8', 'movs', 'r0, #1'], ['0x4516ba', 'blx', '#0x1911b8'], ['0x4516be', 'movs', 'r0, #1'], ['0x4516c0', 'movs', 'r1, #0xa'], ['0x4516c2', 'movs', 'r2, #0'], ['0x4516c4', 'ldr', 'r3, [pc, #0x1e8]'], ['0x4516c6', 'blx', '#0x1911b8'], ['0x4516ca', 'b', '#0x4516e4'], ['0x4516cc', 'add.w', 'r0, r7, #0x18'], ['0x4516d0', 'bl', '#0x44fe6e']]]}
- {'site': '0x4516e8', 'target': '0x4505c2', 'contexts': [[['0x4516c8', 'ldcl', 'p0, c14, [r8, #-0x2c]!'], ['0x4516cc', 'add.w', 'r0, r7, #0x18'], ['0x4516d0', 'bl', '#0x44fe6e'], ['0x4516d4', 'ldr', 'r0, [r0, #4]'], ['0x4516d6', 'bl', '#0x45f618'], ['0x4516da', 'add.w', 'r0, r7, #0x18'], ['0x4516de', 'movs', 'r1, #0'], ['0x4516e0', 'bl', '#0x44fe78'], ['0x4516e4', 'ldr', 'r0, [r5]'], ['0x4516e6', 'adds', 'r0, #0x18'], ['0x4516e8', 'bl', '#0x4505c2']], [['0x4516c6', 'blx', '#0x1911b8'], ['0x4516ca', 'b', '#0x4516e4'], ['0x4516cc', 'add.w', 'r0, r7, #0x18'], ['0x4516d0', 'bl', '#0x44fe6e'], ['0x4516d4', 'ldr', 'r0, [r0, #4]'], ['0x4516d6', 'bl', '#0x45f618'], ['0x4516da', 'add.w', 'r0, r7, #0x18'], ['0x4516de', 'movs', 'r1, #0'], ['0x4516e0', 'bl', '#0x44fe78'], ['0x4516e4', 'ldr', 'r0, [r5]'], ['0x4516e6', 'adds', 'r0, #0x18'], ['0x4516e8', 'bl', '#0x4505c2']]]}
- {'site': '0x4516f6', 'target': '0x44fe5e', 'contexts': [[['0x4516d6', 'bl', '#0x45f618'], ['0x4516da', 'add.w', 'r0, r7, #0x18'], ['0x4516de', 'movs', 'r1, #0'], ['0x4516e0', 'bl', '#0x44fe78'], ['0x4516e4', 'ldr', 'r0, [r5]'], ['0x4516e6', 'adds', 'r0, #0x18'], ['0x4516e8', 'bl', '#0x4505c2'], ['0x4516ec', 'add.w', 'r1, r7, #0x10'], ['0x4516f0', 'str', 'r0, [r7, #0x10]'], ['0x4516f2', 'add.w', 'r0, r7, #0x18'], ['0x4516f6', 'bl', '#0x44fe5e']], [['0x4516d4', 'ldr', 'r0, [r0, #4]'], ['0x4516d6', 'bl', '#0x45f618'], ['0x4516da', 'add.w', 'r0, r7, #0x18'], ['0x4516de', 'movs', 'r1, #0'], ['0x4516e0', 'bl', '#0x44fe78'], ['0x4516e4', 'ldr', 'r0, [r5]'], ['0x4516e6', 'adds', 'r0, #0x18'], ['0x4516e8', 'bl', '#0x4505c2'], ['0x4516ec', 'add.w', 'r1, r7, #0x10'], ['0x4516f0', 'str', 'r0, [r7, #0x10]'], ['0x4516f2', 'add.w', 'r0, r7, #0x18'], ['0x4516f6', 'bl', '#0x44fe5e']]]}
- {'site': '0x451eb2', 'target': '0x451e94', 'contexts': [[['0x451e92', 'ittt', 'al'], ['0x451e94', 'push', '{r7, lr}'], ['0x451e96', 'add', 'r7, sp, #0'], ['0x451e98', 'pop.w', '{r7, lr}'], ['0x451e9c', 'b.w', '#0x451e86'], ['0x451ea0', 'push', '{r3, r4, r7, lr}'], ['0x451ea2', 'mov', 'r4, r0'], ['0x451ea4', 'add', 'r7, sp, #0'], ['0x451ea6', 'mov', 'r0, r1'], ['0x451ea8', 'adds', 'r1, r4, #4'], ['0x451eaa', 'blx', '#0x191a68'], ['0x451eae', 'mov', 'r1, r0'], ['0x451eb0', 'mov', 'r0, r4'], ['0x451eb2', 'bl', '#0x451e94']], [['0x451e90', 'b.w', '#0x451e78'], ['0x451e94', 'push', '{r7, lr}'], ['0x451e96', 'add', 'r7, sp, #0'], ['0x451e98', 'pop.w', '{r7, lr}'], ['0x451e9c', 'b.w', '#0x451e86'], ['0x451ea0', 'push', '{r3, r4, r7, lr}'], ['0x451ea2', 'mov', 'r4, r0'], ['0x451ea4', 'add', 'r7, sp, #0'], ['0x451ea6', 'mov', 'r0, r1'], ['0x451ea8', 'adds', 'r1, r4, #4'], ['0x451eaa', 'blx', '#0x191a68'], ['0x451eae', 'mov', 'r1, r0'], ['0x451eb0', 'mov', 'r0, r4'], ['0x451eb2', 'bl', '#0x451e94']]]}
- {'site': '0x451ee0', 'target': '0x4512d6', 'contexts': [[['0x451ec0', 'add', 'r7, sp, #0'], ['0x451ec2', 'pop.w', '{r7, lr}'], ['0x451ec6', 'b.w', '#0x451ea0'], ['0x451eca', 'movs', 'r0, r0'], ['0x451ecc', 'push', '{r4, r5, r7, lr}'], ['0x451ece', 'sub', 'sp, #0x10'], ['0x451ed0', 'ldr', 'r4, [pc, #0x68]'], ['0x451ed2', 'add', 'r7, sp, #0'], ['0x451ed4', 'add.w', 'r1, r7, #0x10'], ['0x451ed8', 'str', 'r0, [r1, #-0xc]!'], ['0x451edc', 'ldr', 'r0, [r4]'], ['0x451ede', 'adds', 'r0, #0x18'], ['0x451ee0', 'bl', '#0x4512d6']], [['0x451ebe', 'push', '{r7, lr}'], ['0x451ec0', 'add', 'r7, sp, #0'], ['0x451ec2', 'pop.w', '{r7, lr}'], ['0x451ec6', 'b.w', '#0x451ea0'], ['0x451eca', 'movs', 'r0, r0'], ['0x451ecc', 'push', '{r4, r5, r7, lr}'], ['0x451ece', 'sub', 'sp, #0x10'], ['0x451ed0', 'ldr', 'r4, [pc, #0x68]'], ['0x451ed2', 'add', 'r7, sp, #0'], ['0x451ed4', 'add.w', 'r1, r7, #0x10'], ['0x451ed8', 'str', 'r0, [r1, #-0xc]!'], ['0x451edc', 'ldr', 'r0, [r4]'], ['0x451ede', 'adds', 'r0, #0x18'], ['0x451ee0', 'bl', '#0x4512d6']]]}
- {'site': '0x451eea', 'target': '0x4505c2', 'contexts': [[['0x451eca', 'movs', 'r0, r0'], ['0x451ecc', 'push', '{r4, r5, r7, lr}'], ['0x451ece', 'sub', 'sp, #0x10'], ['0x451ed0', 'ldr', 'r4, [pc, #0x68]'], ['0x451ed2', 'add', 'r7, sp, #0'], ['0x451ed4', 'add.w', 'r1, r7, #0x10'], ['0x451ed8', 'str', 'r0, [r1, #-0xc]!'], ['0x451edc', 'ldr', 'r0, [r4]'], ['0x451ede', 'adds', 'r0, #0x18'], ['0x451ee0', 'bl', '#0x4512d6'], ['0x451ee4', 'str', 'r0, [r7, #0xc]'], ['0x451ee6', 'ldr', 'r0, [r4]'], ['0x451ee8', 'adds', 'r0, #0x18'], ['0x451eea', 'bl', '#0x4505c2']], [['0x451ec8', 'itete', 'al'], ['0x451eca', 'movs', 'r0, r0'], ['0x451ecc', 'push', '{r4, r5, r7, lr}'], ['0x451ece', 'sub', 'sp, #0x10'], ['0x451ed0', 'ldr', 'r4, [pc, #0x68]'], ['0x451ed2', 'add', 'r7, sp, #0'], ['0x451ed4', 'add.w', 'r1, r7, #0x10'], ['0x451ed8', 'str', 'r0, [r1, #-0xc]!'], ['0x451edc', 'ldr', 'r0, [r4]'], ['0x451ede', 'adds', 'r0, #0x18'], ['0x451ee0', 'bl', '#0x4512d6'], ['0x451ee4', 'str', 'r0, [r7, #0xc]'], ['0x451ee6', 'ldr', 'r0, [r4]'], ['0x451ee8', 'adds', 'r0, #0x18'], ['0x451eea', 'bl', '#0x4505c2']]]}
- {'site': '0x451ef8', 'target': '0x44fe5e', 'contexts': [[['0x451ed8', 'str', 'r0, [r1, #-0xc]!'], ['0x451edc', 'ldr', 'r0, [r4]'], ['0x451ede', 'adds', 'r0, #0x18'], ['0x451ee0', 'bl', '#0x4512d6'], ['0x451ee4', 'str', 'r0, [r7, #0xc]'], ['0x451ee6', 'ldr', 'r0, [r4]'], ['0x451ee8', 'adds', 'r0, #0x18'], ['0x451eea', 'bl', '#0x4505c2'], ['0x451eee', 'add.w', 'r1, r7, #8'], ['0x451ef2', 'str', 'r0, [r7, #8]'], ['0x451ef4', 'add.w', 'r0, r7, #0xc'], ['0x451ef8', 'bl', '#0x44fe5e']], [['0x451ed6', 'lsls', 'r0, r2, #4'], ['0x451ed8', 'str', 'r0, [r1, #-0xc]!'], ['0x451edc', 'ldr', 'r0, [r4]'], ['0x451ede', 'adds', 'r0, #0x18'], ['0x451ee0', 'bl', '#0x4512d6'], ['0x451ee4', 'str', 'r0, [r7, #0xc]'], ['0x451ee6', 'ldr', 'r0, [r4]'], ['0x451ee8', 'adds', 'r0, #0x18'], ['0x451eea', 'bl', '#0x4505c2'], ['0x451eee', 'add.w', 'r1, r7, #8'], ['0x451ef2', 'str', 'r0, [r7, #8]'], ['0x451ef4', 'add.w', 'r0, r7, #0xc'], ['0x451ef8', 'bl', '#0x44fe5e']]]}
- {'site': '0x451f02', 'target': '0x44fe6e', 'contexts': [[], [['0x451ee0', 'bl', '#0x4512d6'], ['0x451ee4', 'str', 'r0, [r7, #0xc]'], ['0x451ee6', 'ldr', 'r0, [r4]'], ['0x451ee8', 'adds', 'r0, #0x18'], ['0x451eea', 'bl', '#0x4505c2'], ['0x451eee', 'add.w', 'r1, r7, #8'], ['0x451ef2', 'str', 'r0, [r7, #8]'], ['0x451ef4', 'add.w', 'r0, r7, #0xc'], ['0x451ef8', 'bl', '#0x44fe5e'], ['0x451efc', 'cbz', 'r0, #0x451f2e'], ['0x451efe', 'add.w', 'r0, r7, #0xc'], ['0x451f02', 'bl', '#0x44fe6e']]]}
- {'site': '0x451f30', 'target': '0x44faa8', 'contexts': [[['0x451f10', 'mov', 'r0, r5'], ['0x451f12', 'bl', '#0x4607f0'], ['0x451f16', 'cbnz', 'r0, #0x451f34'], ['0x451f18', 'cbz', 'r5, #0x451f22'], ['0x451f1a', 'ldr', 'r3, [r5]'], ['0x451f1c', 'mov', 'r0, r5'], ['0x451f1e', 'ldr', 'r3, [r3, #4]'], ['0x451f20', 'blx', 'r3'], ['0x451f22', 'ldr', 'r0, [r4]'], ['0x451f24', 'ldr', 'r1, [r7, #0xc]'], ['0x451f26', 'adds', 'r0, #0x18'], ['0x451f28', 'bl', '#0x451ebe'], ['0x451f2c', 'b', '#0x451f34'], ['0x451f2e', 'movs', 'r0, #0x1e'], ['0x451f30', 'bl', '#0x44faa8']], [['0x451f0e', 'cbnz', 'r0, #0x451f34'], ['0x451f10', 'mov', 'r0, r5'], ['0x451f12', 'bl', '#0x4607f0'], ['0x451f16', 'cbnz', 'r0, #0x451f34'], ['0x451f18', 'cbz', 'r5, #0x451f22'], ['0x451f1a', 'ldr', 'r3, [r5]'], ['0x451f1c', 'mov', 'r0, r5'], ['0x451f1e', 'ldr', 'r3, [r3, #4]'], ['0x451f20', 'blx', 'r3'], ['0x451f22', 'ldr', 'r0, [r4]'], ['0x451f24', 'ldr', 'r1, [r7, #0xc]'], ['0x451f26', 'adds', 'r0, #0x18'], ['0x451f28', 'bl', '#0x451ebe'], ['0x451f2c', 'b', '#0x451f34'], ['0x451f2e', 'movs', 'r0, #0x1e'], ['0x451f30', 'bl', '#0x44faa8']]]}
- {'site': '0x451f4c', 'target': '0x450418', 'contexts': [[['0x451f2c', 'b', '#0x451f34'], ['0x451f2e', 'movs', 'r0, #0x1e'], ['0x451f30', 'bl', '#0x44faa8'], ['0x451f34', 'add.w', 'r7, r7, #0x10'], ['0x451f38', 'mov', 'sp, r7'], ['0x451f3a', 'pop', '{r4, r5, r7, pc}'], ['0x451f3c', 'str', 'r0, [r0, #0x24]'], ['0x451f3e', 'lsls', 'r7, r0, #5'], ['0x451f40', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f42', 'mov', 'r5, r0'], ['0x451f44', 'add', 'r7, sp, #0'], ['0x451f46', 'mov', 'r4, r1'], ['0x451f48', 'b', '#0x451f6a'], ['0x451f4a', 'mov', 'r0, r4'], ['0x451f4c', 'bl', '#0x450418']], [['0x451f2a', 'vaddl.u8', 'q15, d9, d2'], ['0x451f2e', 'movs', 'r0, #0x1e'], ['0x451f30', 'bl', '#0x44faa8'], ['0x451f34', 'add.w', 'r7, r7, #0x10'], ['0x451f38', 'mov', 'sp, r7'], ['0x451f3a', 'pop', '{r4, r5, r7, pc}'], ['0x451f3c', 'str', 'r0, [r0, #0x24]'], ['0x451f3e', 'lsls', 'r7, r0, #5'], ['0x451f40', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f42', 'mov', 'r5, r0'], ['0x451f44', 'add', 'r7, sp, #0'], ['0x451f46', 'mov', 'r4, r1'], ['0x451f48', 'b', '#0x451f6a'], ['0x451f4a', 'mov', 'r0, r4'], ['0x451f4c', 'bl', '#0x450418']]]}
- {'site': '0x451f54', 'target': '0x451f40', 'contexts': [[['0x451f34', 'add.w', 'r7, r7, #0x10'], ['0x451f38', 'mov', 'sp, r7'], ['0x451f3a', 'pop', '{r4, r5, r7, pc}'], ['0x451f3c', 'str', 'r0, [r0, #0x24]'], ['0x451f3e', 'lsls', 'r7, r0, #5'], ['0x451f40', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f42', 'mov', 'r5, r0'], ['0x451f44', 'add', 'r7, sp, #0'], ['0x451f46', 'mov', 'r4, r1'], ['0x451f48', 'b', '#0x451f6a'], ['0x451f4a', 'mov', 'r0, r4'], ['0x451f4c', 'bl', '#0x450418'], ['0x451f50', 'mov', 'r1, r0'], ['0x451f52', 'mov', 'r0, r5'], ['0x451f54', 'bl', '#0x451f40']], [['0x451f32', 'ldc2', 'p1, c15, [sl, #0x1c]!'], ['0x451f36', 'lsls', 'r0, r2, #0x1c'], ['0x451f38', 'mov', 'sp, r7'], ['0x451f3a', 'pop', '{r4, r5, r7, pc}'], ['0x451f3c', 'str', 'r0, [r0, #0x24]'], ['0x451f3e', 'lsls', 'r7, r0, #5'], ['0x451f40', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f42', 'mov', 'r5, r0'], ['0x451f44', 'add', 'r7, sp, #0'], ['0x451f46', 'mov', 'r4, r1'], ['0x451f48', 'b', '#0x451f6a'], ['0x451f4a', 'mov', 'r0, r4'], ['0x451f4c', 'bl', '#0x450418'], ['0x451f50', 'mov', 'r1, r0'], ['0x451f52', 'mov', 'r0, r5'], ['0x451f54', 'bl', '#0x451f40']]]}
- {'site': '0x451f5a', 'target': '0x450420', 'contexts': [[['0x451f3a', 'pop', '{r4, r5, r7, pc}'], ['0x451f3c', 'str', 'r0, [r0, #0x24]'], ['0x451f3e', 'lsls', 'r7, r0, #5'], ['0x451f40', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f42', 'mov', 'r5, r0'], ['0x451f44', 'add', 'r7, sp, #0'], ['0x451f46', 'mov', 'r4, r1'], ['0x451f48', 'b', '#0x451f6a'], ['0x451f4a', 'mov', 'r0, r4'], ['0x451f4c', 'bl', '#0x450418'], ['0x451f50', 'mov', 'r1, r0'], ['0x451f52', 'mov', 'r0, r5'], ['0x451f54', 'bl', '#0x451f40'], ['0x451f58', 'mov', 'r0, r4'], ['0x451f5a', 'bl', '#0x450420']], [['0x451f38', 'mov', 'sp, r7'], ['0x451f3a', 'pop', '{r4, r5, r7, pc}'], ['0x451f3c', 'str', 'r0, [r0, #0x24]'], ['0x451f3e', 'lsls', 'r7, r0, #5'], ['0x451f40', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f42', 'mov', 'r5, r0'], ['0x451f44', 'add', 'r7, sp, #0'], ['0x451f46', 'mov', 'r4, r1'], ['0x451f48', 'b', '#0x451f6a'], ['0x451f4a', 'mov', 'r0, r4'], ['0x451f4c', 'bl', '#0x450418'], ['0x451f50', 'mov', 'r1, r0'], ['0x451f52', 'mov', 'r0, r5'], ['0x451f54', 'bl', '#0x451f40'], ['0x451f58', 'mov', 'r0, r4'], ['0x451f5a', 'bl', '#0x450420']]]}
- {'site': '0x451f64', 'target': '0x451e94', 'contexts': [[['0x451f44', 'add', 'r7, sp, #0'], ['0x451f46', 'mov', 'r4, r1'], ['0x451f48', 'b', '#0x451f6a'], ['0x451f4a', 'mov', 'r0, r4'], ['0x451f4c', 'bl', '#0x450418'], ['0x451f50', 'mov', 'r1, r0'], ['0x451f52', 'mov', 'r0, r5'], ['0x451f54', 'bl', '#0x451f40'], ['0x451f58', 'mov', 'r0, r4'], ['0x451f5a', 'bl', '#0x450420'], ['0x451f5e', 'mov', 'r1, r4'], ['0x451f60', 'mov', 'r6, r0'], ['0x451f62', 'mov', 'r0, r5'], ['0x451f64', 'bl', '#0x451e94']], [['0x451f42', 'mov', 'r5, r0'], ['0x451f44', 'add', 'r7, sp, #0'], ['0x451f46', 'mov', 'r4, r1'], ['0x451f48', 'b', '#0x451f6a'], ['0x451f4a', 'mov', 'r0, r4'], ['0x451f4c', 'bl', '#0x450418'], ['0x451f50', 'mov', 'r1, r0'], ['0x451f52', 'mov', 'r0, r5'], ['0x451f54', 'bl', '#0x451f40'], ['0x451f58', 'mov', 'r0, r4'], ['0x451f5a', 'bl', '#0x450420'], ['0x451f5e', 'mov', 'r1, r4'], ['0x451f60', 'mov', 'r6, r0'], ['0x451f62', 'mov', 'r0, r5'], ['0x451f64', 'bl', '#0x451e94']]]}
- {'site': '0x451f76', 'target': '0x45006e', 'contexts': [[['0x451f56', 'vpadal.s16', 'd20, d16'], ['0x451f5a', 'bl', '#0x450420'], ['0x451f5e', 'mov', 'r1, r4'], ['0x451f60', 'mov', 'r6, r0'], ['0x451f62', 'mov', 'r0, r5'], ['0x451f64', 'bl', '#0x451e94'], ['0x451f68', 'mov', 'r4, r6'], ['0x451f6a', 'cmp', 'r4, #0'], ['0x451f6c', 'bne', '#0x451f4a'], ['0x451f6e', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x451f70', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f72', 'add', 'r7, sp, #0'], ['0x451f74', 'mov', 'r4, r0'], ['0x451f76', 'bl', '#0x45006e']], [['0x451f54', 'bl', '#0x451f40'], ['0x451f58', 'mov', 'r0, r4'], ['0x451f5a', 'bl', '#0x450420'], ['0x451f5e', 'mov', 'r1, r4'], ['0x451f60', 'mov', 'r6, r0'], ['0x451f62', 'mov', 'r0, r5'], ['0x451f64', 'bl', '#0x451e94'], ['0x451f68', 'mov', 'r4, r6'], ['0x451f6a', 'cmp', 'r4, #0'], ['0x451f6c', 'bne', '#0x451f4a'], ['0x451f6e', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x451f70', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f72', 'add', 'r7, sp, #0'], ['0x451f74', 'mov', 'r4, r0'], ['0x451f76', 'bl', '#0x45006e']]]}
- {'site': '0x451f7e', 'target': '0x451f40', 'contexts': [[['0x451f5e', 'mov', 'r1, r4'], ['0x451f60', 'mov', 'r6, r0'], ['0x451f62', 'mov', 'r0, r5'], ['0x451f64', 'bl', '#0x451e94'], ['0x451f68', 'mov', 'r4, r6'], ['0x451f6a', 'cmp', 'r4, #0'], ['0x451f6c', 'bne', '#0x451f4a'], ['0x451f6e', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x451f70', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f72', 'add', 'r7, sp, #0'], ['0x451f74', 'mov', 'r4, r0'], ['0x451f76', 'bl', '#0x45006e'], ['0x451f7a', 'mov', 'r1, r0'], ['0x451f7c', 'mov', 'r0, r4'], ['0x451f7e', 'bl', '#0x451f40']], []]}
- {'site': '0x451f84', 'target': '0x450526', 'contexts': [[['0x451f64', 'bl', '#0x451e94'], ['0x451f68', 'mov', 'r4, r6'], ['0x451f6a', 'cmp', 'r4, #0'], ['0x451f6c', 'bne', '#0x451f4a'], ['0x451f6e', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x451f70', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f72', 'add', 'r7, sp, #0'], ['0x451f74', 'mov', 'r4, r0'], ['0x451f76', 'bl', '#0x45006e'], ['0x451f7a', 'mov', 'r1, r0'], ['0x451f7c', 'mov', 'r0, r4'], ['0x451f7e', 'bl', '#0x451f40'], ['0x451f82', 'mov', 'r0, r4'], ['0x451f84', 'bl', '#0x450526']], [['0x451f62', 'mov', 'r0, r5'], ['0x451f64', 'bl', '#0x451e94'], ['0x451f68', 'mov', 'r4, r6'], ['0x451f6a', 'cmp', 'r4, #0'], ['0x451f6c', 'bne', '#0x451f4a'], ['0x451f6e', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x451f70', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f72', 'add', 'r7, sp, #0'], ['0x451f74', 'mov', 'r4, r0'], ['0x451f76', 'bl', '#0x45006e'], ['0x451f7a', 'mov', 'r1, r0'], ['0x451f7c', 'mov', 'r0, r4'], ['0x451f7e', 'bl', '#0x451f40'], ['0x451f82', 'mov', 'r0, r4'], ['0x451f84', 'bl', '#0x450526']]]}
- {'site': '0x451f8c', 'target': '0x45051e', 'contexts': [[['0x451f6c', 'bne', '#0x451f4a'], ['0x451f6e', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x451f70', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f72', 'add', 'r7, sp, #0'], ['0x451f74', 'mov', 'r4, r0'], ['0x451f76', 'bl', '#0x45006e'], ['0x451f7a', 'mov', 'r1, r0'], ['0x451f7c', 'mov', 'r0, r4'], ['0x451f7e', 'bl', '#0x451f40'], ['0x451f82', 'mov', 'r0, r4'], ['0x451f84', 'bl', '#0x450526'], ['0x451f88', 'mov', 'r5, r0'], ['0x451f8a', 'mov', 'r0, r4'], ['0x451f8c', 'bl', '#0x45051e']], [['0x451f6a', 'cmp', 'r4, #0'], ['0x451f6c', 'bne', '#0x451f4a'], ['0x451f6e', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x451f70', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x451f72', 'add', 'r7, sp, #0'], ['0x451f74', 'mov', 'r4, r0'], ['0x451f76', 'bl', '#0x45006e'], ['0x451f7a', 'mov', 'r1, r0'], ['0x451f7c', 'mov', 'r0, r4'], ['0x451f7e', 'bl', '#0x451f40'], ['0x451f82', 'mov', 'r0, r4'], ['0x451f84', 'bl', '#0x450526'], ['0x451f88', 'mov', 'r5, r0'], ['0x451f8a', 'mov', 'r0, r4'], ['0x451f8c', 'bl', '#0x45051e']]]}
- {'site': '0x451f98', 'target': '0x45052e', 'contexts': [[], [['0x451f76', 'bl', '#0x45006e'], ['0x451f7a', 'mov', 'r1, r0'], ['0x451f7c', 'mov', 'r0, r4'], ['0x451f7e', 'bl', '#0x451f40'], ['0x451f82', 'mov', 'r0, r4'], ['0x451f84', 'bl', '#0x450526'], ['0x451f88', 'mov', 'r5, r0'], ['0x451f8a', 'mov', 'r0, r4'], ['0x451f8c', 'bl', '#0x45051e'], ['0x451f90', 'str', 'r0, [r5]'], ['0x451f92', 'mov', 'r6, r0'], ['0x451f94', 'mov', 'r0, r4'], ['0x451f96', 'movs', 'r5, #0'], ['0x451f98', 'bl', '#0x45052e']]]}
- {'site': '0x451fa0', 'target': '0x450536', 'contexts': [[], [['0x451f7e', 'bl', '#0x451f40'], ['0x451f82', 'mov', 'r0, r4'], ['0x451f84', 'bl', '#0x450526'], ['0x451f88', 'mov', 'r5, r0'], ['0x451f8a', 'mov', 'r0, r4'], ['0x451f8c', 'bl', '#0x45051e'], ['0x451f90', 'str', 'r0, [r5]'], ['0x451f92', 'mov', 'r6, r0'], ['0x451f94', 'mov', 'r0, r4'], ['0x451f96', 'movs', 'r5, #0'], ['0x451f98', 'bl', '#0x45052e'], ['0x451f9c', 'str', 'r5, [r0]'], ['0x451f9e', 'mov', 'r0, r4'], ['0x451fa0', 'bl', '#0x450536']]]}
- {'site': '0x451fbc', 'target': '0x45006e', 'contexts': [[['0x451f9c', 'str', 'r5, [r0]'], ['0x451f9e', 'mov', 'r0, r4'], ['0x451fa0', 'bl', '#0x450536'], ['0x451fa4', 'str', 'r6, [r0]'], ['0x451fa6', 'str', 'r5, [r4, #0x14]'], ['0x451fa8', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x451faa', 'push', '{r7, lr}'], ['0x451fac', 'add', 'r7, sp, #0'], ['0x451fae', 'pop.w', '{r7, lr}'], ['0x451fb2', 'b.w', '#0x451f70'], ['0x451fb6', 'push', '{r3, r4, r7, lr}'], ['0x451fb8', 'add', 'r7, sp, #0'], ['0x451fba', 'mov', 'r4, r0'], ['0x451fbc', 'bl', '#0x45006e']], []]}
- {'site': '0x451fc4', 'target': '0x451f40', 'contexts': [[['0x451fa4', 'str', 'r6, [r0]'], ['0x451fa6', 'str', 'r5, [r4, #0x14]'], ['0x451fa8', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x451faa', 'push', '{r7, lr}'], ['0x451fac', 'add', 'r7, sp, #0'], ['0x451fae', 'pop.w', '{r7, lr}'], ['0x451fb2', 'b.w', '#0x451f70'], ['0x451fb6', 'push', '{r3, r4, r7, lr}'], ['0x451fb8', 'add', 'r7, sp, #0'], ['0x451fba', 'mov', 'r4, r0'], ['0x451fbc', 'bl', '#0x45006e'], ['0x451fc0', 'mov', 'r1, r0'], ['0x451fc2', 'mov', 'r0, r4'], ['0x451fc4', 'bl', '#0x451f40']], []]}
- {'site': '0x4522b0', 'target': '0x451faa', 'contexts': [[['0x452290', 'mov', 'r0, sl'], ['0x452292', 'add.w', 'fp, r4, #0x84'], ['0x452296', 'str', 'r5, [r4, #8]'], ['0x452298', 'add.w', 'r6, r4, #0x48'], ['0x45229c', 'bl', '#0x4500a6'], ['0x4522a0', 'mov', 'r0, fp'], ['0x4522a2', 'bl', '#0x4500bc'], ['0x4522a6', 'add.w', 'ip, r4, #0x18'], ['0x4522aa', 'mov', 'r0, ip'], ['0x4522ac', 'str.w', 'ip, [r7, #0xc]'], ['0x4522b0', 'bl', '#0x451faa']], [['0x45228e', 'str', 'r3, [r4, #0x10]'], ['0x452290', 'mov', 'r0, sl'], ['0x452292', 'add.w', 'fp, r4, #0x84'], ['0x452296', 'str', 'r5, [r4, #8]'], ['0x452298', 'add.w', 'r6, r4, #0x48'], ['0x45229c', 'bl', '#0x4500a6'], ['0x4522a0', 'mov', 'r0, fp'], ['0x4522a2', 'bl', '#0x4500bc'], ['0x4522a6', 'add.w', 'ip, r4, #0x18'], ['0x4522aa', 'mov', 'r0, ip'], ['0x4522ac', 'str.w', 'ip, [r7, #0xc]'], ['0x4522b0', 'bl', '#0x451faa']]]}
- {'site': '0x4523e0', 'target': '0x450c74', 'contexts': [[['0x4523c0', 'mov', 'r4, r0'], ['0x4523c2', 'bl', '#0x44fb78'], ['0x4523c6', 'ldr', 'r3, [pc, #0x13c]'], ['0x4523c8', 'mov', 'r5, r4'], ['0x4523ca', 'add.w', 'fp, r4, #0x78'], ['0x4523ce', 'add.w', 'sl, r4, #0x84'], ['0x4523d2', 'add.w', 'sb, r4, #0x90'], ['0x4523d6', 'add.w', 'r8, r4, #0x9c'], ['0x4523da', 'str', 'r3, [r5], #0x18'], ['0x4523de', 'mov', 'r0, r5'], ['0x4523e0', 'bl', '#0x450c74']], [['0x4523be', 'add', 'r7, sp, #0'], ['0x4523c0', 'mov', 'r4, r0'], ['0x4523c2', 'bl', '#0x44fb78'], ['0x4523c6', 'ldr', 'r3, [pc, #0x13c]'], ['0x4523c8', 'mov', 'r5, r4'], ['0x4523ca', 'add.w', 'fp, r4, #0x78'], ['0x4523ce', 'add.w', 'sl, r4, #0x84'], ['0x4523d2', 'add.w', 'sb, r4, #0x90'], ['0x4523d6', 'add.w', 'r8, r4, #0x9c'], ['0x4523da', 'str', 'r3, [r5], #0x18'], ['0x4523de', 'mov', 'r0, r5'], ['0x4523e0', 'bl', '#0x450c74']]]}
- {'site': '0x452442', 'target': '0x451faa', 'contexts': [[['0x452422', 'bl', '#0x4504e2'], ['0x452426', 'mov', 'r0, r8'], ['0x452428', 'bl', '#0x450510'], ['0x45242c', 'movs', 'r6, #0'], ['0x45242e', 'movs', 'r3, #0xa'], ['0x452430', 'mov', 'r0, fp'], ['0x452432', 'str', 'r3, [r4, #0x10]'], ['0x452434', 'str', 'r6, [r4, #8]'], ['0x452436', 'bl', '#0x4500a6'], ['0x45243a', 'mov', 'r0, sl'], ['0x45243c', 'bl', '#0x4500bc'], ['0x452440', 'mov', 'r0, r5'], ['0x452442', 'bl', '#0x451faa']], [['0x452420', 'mov', 'r0, sb'], ['0x452422', 'bl', '#0x4504e2'], ['0x452426', 'mov', 'r0, r8'], ['0x452428', 'bl', '#0x450510'], ['0x45242c', 'movs', 'r6, #0'], ['0x45242e', 'movs', 'r3, #0xa'], ['0x452430', 'mov', 'r0, fp'], ['0x452432', 'str', 'r3, [r4, #0x10]'], ['0x452434', 'str', 'r6, [r4, #8]'], ['0x452436', 'bl', '#0x4500a6'], ['0x45243a', 'mov', 'r0, sl'], ['0x45243c', 'bl', '#0x4500bc'], ['0x452440', 'mov', 'r0, r5'], ['0x452442', 'bl', '#0x451faa']]]}
- {'site': '0x452518', 'target': '0x44faa8', 'contexts': [[['0x4524f8', 'mov', 'r0, r4'], ['0x4524fa', 'bl', '#0x44f9a8'], ['0x4524fe', 'blx', '#0x191ed8'], ['0x452502', 'nop', ''], ['0x452504', 'ldrh', 'r0, [r4, r1]'], ['0x452506', 'lsls', 'r0, r7, #3'], ['0x452508', 'strh', 'r0, [r3, #0x20]'], ['0x45250a', 'lsls', 'r0, r7, #3'], ['0x45250c', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x452510', 'mov', 'r6, r0'], ['0x452512', 'ldr', 'r5, [pc, #0x30]'], ['0x452514', 'add', 'r7, sp, #0'], ['0x452516', 'movs', 'r0, #0'], ['0x452518', 'bl', '#0x44faa8']], [['0x4524f6', 'stc2l', 'p6, c4, [sl, #-0x80]!'], ['0x4524fa', 'bl', '#0x44f9a8'], ['0x4524fe', 'blx', '#0x191ed8'], ['0x452502', 'nop', ''], ['0x452504', 'ldrh', 'r0, [r4, r1]'], ['0x452506', 'lsls', 'r0, r7, #3'], ['0x452508', 'strh', 'r0, [r3, #0x20]'], ['0x45250a', 'lsls', 'r0, r7, #3'], ['0x45250c', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x452510', 'mov', 'r6, r0'], ['0x452512', 'ldr', 'r5, [pc, #0x30]'], ['0x452514', 'add', 'r7, sp, #0'], ['0x452516', 'movs', 'r0, #0'], ['0x452518', 'bl', '#0x44faa8']]]}
- {'site': '0x45252a', 'target': '0x4523b8', 'contexts': [[['0x45250a', 'lsls', 'r0, r7, #3'], ['0x45250c', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x452510', 'mov', 'r6, r0'], ['0x452512', 'ldr', 'r5, [pc, #0x30]'], ['0x452514', 'add', 'r7, sp, #0'], ['0x452516', 'movs', 'r0, #0'], ['0x452518', 'bl', '#0x44faa8'], ['0x45251c', 'ldr', 'r3, [r5]'], ['0x45251e', 'cbnz', 'r3, #0x452530'], ['0x452520', 'movs', 'r0, #0xb0'], ['0x452522', 'blx', '#0x190454'], ['0x452526', 'mov', 'r1, r6'], ['0x452528', 'mov', 'r4, r0'], ['0x45252a', 'bl', '#0x4523b8']], [['0x452508', 'strh', 'r0, [r3, #0x20]'], ['0x45250a', 'lsls', 'r0, r7, #3'], ['0x45250c', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x452510', 'mov', 'r6, r0'], ['0x452512', 'ldr', 'r5, [pc, #0x30]'], ['0x452514', 'add', 'r7, sp, #0'], ['0x452516', 'movs', 'r0, #0'], ['0x452518', 'bl', '#0x44faa8'], ['0x45251c', 'ldr', 'r3, [r5]'], ['0x45251e', 'cbnz', 'r3, #0x452530'], ['0x452520', 'movs', 'r0, #0xb0'], ['0x452522', 'blx', '#0x190454'], ['0x452526', 'mov', 'r1, r6'], ['0x452528', 'mov', 'r4, r0'], ['0x45252a', 'bl', '#0x4523b8']]]}
- {'site': '0x452796', 'target': '0x4508fa', 'contexts': [[['0x452776', 'pop', '{r7, pc}'], ['0x452778', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x45277c', 'sub', 'sp, #8'], ['0x45277e', 'mov', 'r6, r0'], ['0x452780', 'add', 'r7, sp, #0'], ['0x452782', 'mov', 'r4, r1'], ['0x452784', 'mov', 'r5, r2'], ['0x452786', 'mov', 'r8, r3'], ['0x452788', 'b', '#0x4527ae'], ['0x45278a', 'mov', 'r0, r4'], ['0x45278c', 'bl', '#0x45275e'], ['0x452790', 'mov', 'r2, r8'], ['0x452792', 'mov', 'r1, r0'], ['0x452794', 'mov', 'r0, r6'], ['0x452796', 'bl', '#0x4508fa']], [['0x452774', 'mov', 'sp, r7'], ['0x452776', 'pop', '{r7, pc}'], ['0x452778', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x45277c', 'sub', 'sp, #8'], ['0x45277e', 'mov', 'r6, r0'], ['0x452780', 'add', 'r7, sp, #0'], ['0x452782', 'mov', 'r4, r1'], ['0x452784', 'mov', 'r5, r2'], ['0x452786', 'mov', 'r8, r3'], ['0x452788', 'b', '#0x4527ae'], ['0x45278a', 'mov', 'r0, r4'], ['0x45278c', 'bl', '#0x45275e'], ['0x452790', 'mov', 'r2, r8'], ['0x452792', 'mov', 'r1, r0'], ['0x452794', 'mov', 'r0, r6'], ['0x452796', 'bl', '#0x4508fa']]]}
- {'site': '0x452808', 'target': '0x4508fa', 'contexts': [[['0x4527e8', 'str', 'r0, [r7, #4]'], ['0x4527ea', 'mov', 'r0, r4'], ['0x4527ec', 'bl', '#0x450926'], ['0x4527f0', 'mov', 'r1, r7'], ['0x4527f2', 'str', 'r0, [r7]'], ['0x4527f4', 'adds', 'r0, r7, #4'], ['0x4527f6', 'bl', '#0x45090c'], ['0x4527fa', 'cbnz', 'r0, #0x45280e'], ['0x4527fc', 'ldr', 'r0, [r7, #4]'], ['0x4527fe', 'bl', '#0x4511d0'], ['0x452802', 'mov', 'r1, r5'], ['0x452804', 'mov', 'r2, r0'], ['0x452806', 'mov', 'r0, r4'], ['0x452808', 'bl', '#0x4508fa']], [['0x4527e6', 'vshr.u8', 'q11, q12, #8'], ['0x4527ea', 'mov', 'r0, r4'], ['0x4527ec', 'bl', '#0x450926'], ['0x4527f0', 'mov', 'r1, r7'], ['0x4527f2', 'str', 'r0, [r7]'], ['0x4527f4', 'adds', 'r0, r7, #4'], ['0x4527f6', 'bl', '#0x45090c'], ['0x4527fa', 'cbnz', 'r0, #0x45280e'], ['0x4527fc', 'ldr', 'r0, [r7, #4]'], ['0x4527fe', 'bl', '#0x4511d0'], ['0x452802', 'mov', 'r1, r5'], ['0x452804', 'mov', 'r2, r0'], ['0x452806', 'mov', 'r0, r4'], ['0x452808', 'bl', '#0x4508fa']]]}
- {'site': '0x453132', 'target': '0x44faa8', 'contexts': [[['0x453112', 'uxtb', 'r0, r0'], ['0x453114', 'pop', '{r7, pc}'], ['0x453116', 'movs', 'r0, r0'], ['0x453118', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x45311a', 'mov', 'r3, r0'], ['0x45311c', 'ldr', 'r4, [pc, #0x40]'], ['0x45311e', 'add', 'r7, sp, #0'], ['0x453120', 'mov', 'r5, r1'], ['0x453122', 'mov', 'r1, r3'], ['0x453124', 'ldr', 'r0, [r4]'], ['0x453126', 'adds', 'r0, #0x60'], ['0x453128', 'bl', '#0x453106'], ['0x45312c', 'mov', 'r6, r0'], ['0x45312e', 'cbz', 'r0, #0x45313a'], ['0x453130', 'movs', 'r0, #0xf'], ['0x453132', 'bl', '#0x44faa8']], [['0x453110', 'movs', 'r1, r0'], ['0x453112', 'uxtb', 'r0, r0'], ['0x453114', 'pop', '{r7, pc}'], ['0x453116', 'movs', 'r0, r0'], ['0x453118', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x45311a', 'mov', 'r3, r0'], ['0x45311c', 'ldr', 'r4, [pc, #0x40]'], ['0x45311e', 'add', 'r7, sp, #0'], ['0x453120', 'mov', 'r5, r1'], ['0x453122', 'mov', 'r1, r3'], ['0x453124', 'ldr', 'r0, [r4]'], ['0x453126', 'adds', 'r0, #0x60'], ['0x453128', 'bl', '#0x453106'], ['0x45312c', 'mov', 'r6, r0'], ['0x45312e', 'cbz', 'r0, #0x45313a'], ['0x453130', 'movs', 'r0, #0xf'], ['0x453132', 'bl', '#0x44faa8']]]}
- {'site': '0x45314c', 'target': '0x44faa8', 'contexts': [[['0x45312c', 'mov', 'r6, r0'], ['0x45312e', 'cbz', 'r0, #0x45313a'], ['0x453130', 'movs', 'r0, #0xf'], ['0x453132', 'bl', '#0x44faa8'], ['0x453136', 'movs', 'r0, #0'], ['0x453138', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x45313a', 'ldr', 'r3, [r4]'], ['0x45313c', 'ldr', 'r3, [r3, #0x14]'], ['0x45313e', 'eors', 'r5, r3'], ['0x453140', 'bic', 'r5, r5, #0xfe0'], ['0x453144', 'bic', 'r5, r5, #0x1f'], ['0x453148', 'cbz', 'r5, #0x453154'], ['0x45314a', 'movs', 'r0, #0x10'], ['0x45314c', 'bl', '#0x44faa8']], []]}
- {'site': '0x453156', 'target': '0x44faa8', 'contexts': [[['0x453136', 'movs', 'r0, #0'], ['0x453138', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x45313a', 'ldr', 'r3, [r4]'], ['0x45313c', 'ldr', 'r3, [r3, #0x14]'], ['0x45313e', 'eors', 'r5, r3'], ['0x453140', 'bic', 'r5, r5, #0xfe0'], ['0x453144', 'bic', 'r5, r5, #0x1f'], ['0x453148', 'cbz', 'r5, #0x453154'], ['0x45314a', 'movs', 'r0, #0x10'], ['0x45314c', 'bl', '#0x44faa8'], ['0x453150', 'mov', 'r0, r6'], ['0x453152', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x453154', 'movs', 'r0, #0x11'], ['0x453156', 'bl', '#0x44faa8']], [['0x453134', 'ldc2', 'p0, c2, [sb], #0'], ['0x453138', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x45313a', 'ldr', 'r3, [r4]'], ['0x45313c', 'ldr', 'r3, [r3, #0x14]'], ['0x45313e', 'eors', 'r5, r3'], ['0x453140', 'bic', 'r5, r5, #0xfe0'], ['0x453144', 'bic', 'r5, r5, #0x1f'], ['0x453148', 'cbz', 'r5, #0x453154'], ['0x45314a', 'movs', 'r0, #0x10'], ['0x45314c', 'bl', '#0x44faa8'], ['0x453150', 'mov', 'r0, r6'], ['0x453152', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x453154', 'movs', 'r0, #0x11'], ['0x453156', 'bl', '#0x44faa8']]]}
- {'site': '0x453304', 'target': '0x44faa8', 'contexts': [[], [['0x4532e2', 'bl', '#0x4607e8'], ['0x4532e6', 'adds', 'r0, r0, r6'], ['0x4532e8', 'cbnz', 'r0, #0x453308'], ['0x4532ea', 'ldr', 'r3, [pc, #0x2c]'], ['0x4532ec', 'adds', 'r1, r7, #4'], ['0x4532ee', 'ldr', 'r0, [r3]'], ['0x4532f0', 'adds', 'r0, #0x6c'], ['0x4532f2', 'bl', '#0x45326c'], ['0x4532f6', 'b', '#0x453308'], ['0x4532f8', 'movs', 'r0, #1'], ['0x4532fa', 'movs', 'r1, #0xa'], ['0x4532fc', 'ldr', 'r3, [pc, #0x1c]'], ['0x4532fe', 'blx', '#0x1911b8'], ['0x453302', 'movs', 'r0, #0x13'], ['0x453304', 'bl', '#0x44faa8']]]}
- {'site': '0x453558', 'target': '0x45051e', 'contexts': [[['0x453538', 'lsls', 'r0, r2, #4'], ['0x45353a', 'bl', '#0x45282a'], ['0x45353e', 'mov', 'r0, r4'], ['0x453540', 'add.w', 'r7, r7, #8'], ['0x453544', 'mov', 'sp, r7'], ['0x453546', 'pop', '{r4, r5, r7, pc}'], ['0x453548', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x45354c', 'sub', 'sp, #8'], ['0x45354e', 'mov', 'r4, r0'], ['0x453550', 'add', 'r7, sp, #0'], ['0x453552', 'mov', 'r5, r2'], ['0x453554', 'mov', 'r6, r3'], ['0x453556', 'cbnz', 'r1, #0x453586'], ['0x453558', 'bl', '#0x45051e']], [['0x453536', 'add.w', 'r1, r4, #0x10'], ['0x45353a', 'bl', '#0x45282a'], ['0x45353e', 'mov', 'r0, r4'], ['0x453540', 'add.w', 'r7, r7, #8'], ['0x453544', 'mov', 'sp, r7'], ['0x453546', 'pop', '{r4, r5, r7, pc}'], ['0x453548', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x45354c', 'sub', 'sp, #8'], ['0x45354e', 'mov', 'r4, r0'], ['0x453550', 'add', 'r7, sp, #0'], ['0x453552', 'mov', 'r5, r2'], ['0x453554', 'mov', 'r6, r3'], ['0x453556', 'cbnz', 'r1, #0x453586'], ['0x453558', 'bl', '#0x45051e']]]}
- {'site': '0x453564', 'target': '0x450948', 'contexts': [[['0x453544', 'mov', 'sp, r7'], ['0x453546', 'pop', '{r4, r5, r7, pc}'], ['0x453548', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x45354c', 'sub', 'sp, #8'], ['0x45354e', 'mov', 'r4, r0'], ['0x453550', 'add', 'r7, sp, #0'], ['0x453552', 'mov', 'r5, r2'], ['0x453554', 'mov', 'r6, r3'], ['0x453556', 'cbnz', 'r1, #0x453586'], ['0x453558', 'bl', '#0x45051e'], ['0x45355c', 'cmp', 'r5, r0'], ['0x45355e', 'beq', '#0x453586'], ['0x453560', 'mov', 'r1, r6'], ['0x453562', 'adds', 'r0, r7, #4'], ['0x453564', 'bl', '#0x450948']], [['0x453542', 'lsls', 'r0, r1, #0x1c'], ['0x453544', 'mov', 'sp, r7'], ['0x453546', 'pop', '{r4, r5, r7, pc}'], ['0x453548', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x45354c', 'sub', 'sp, #8'], ['0x45354e', 'mov', 'r4, r0'], ['0x453550', 'add', 'r7, sp, #0'], ['0x453552', 'mov', 'r5, r2'], ['0x453554', 'mov', 'r6, r3'], ['0x453556', 'cbnz', 'r1, #0x453586'], ['0x453558', 'bl', '#0x45051e'], ['0x45355c', 'cmp', 'r5, r0'], ['0x45355e', 'beq', '#0x453586'], ['0x453560', 'mov', 'r1, r6'], ['0x453562', 'adds', 'r0, r7, #4'], ['0x453564', 'bl', '#0x450948']]]}
- {'site': '0x45356c', 'target': '0x4511f2', 'contexts': [[['0x45354c', 'sub', 'sp, #8'], ['0x45354e', 'mov', 'r4, r0'], ['0x453550', 'add', 'r7, sp, #0'], ['0x453552', 'mov', 'r5, r2'], ['0x453554', 'mov', 'r6, r3'], ['0x453556', 'cbnz', 'r1, #0x453586'], ['0x453558', 'bl', '#0x45051e'], ['0x45355c', 'cmp', 'r5, r0'], ['0x45355e', 'beq', '#0x453586'], ['0x453560', 'mov', 'r1, r6'], ['0x453562', 'adds', 'r0, r7, #4'], ['0x453564', 'bl', '#0x450948'], ['0x453568', 'mov', 'r8, r0'], ['0x45356a', 'mov', 'r0, r5'], ['0x45356c', 'bl', '#0x4511f2']], [['0x45354a', 'rors', 'r0, r6'], ['0x45354c', 'sub', 'sp, #8'], ['0x45354e', 'mov', 'r4, r0'], ['0x453550', 'add', 'r7, sp, #0'], ['0x453552', 'mov', 'r5, r2'], ['0x453554', 'mov', 'r6, r3'], ['0x453556', 'cbnz', 'r1, #0x453586'], ['0x453558', 'bl', '#0x45051e'], ['0x45355c', 'cmp', 'r5, r0'], ['0x45355e', 'beq', '#0x453586'], ['0x453560', 'mov', 'r1, r6'], ['0x453562', 'adds', 'r0, r7, #4'], ['0x453564', 'bl', '#0x450948'], ['0x453568', 'mov', 'r8, r0'], ['0x45356a', 'mov', 'r0, r5'], ['0x45356c', 'bl', '#0x4511f2']]]}
- {'site': '0x453576', 'target': '0x4508fa', 'contexts': [[['0x453556', 'cbnz', 'r1, #0x453586'], ['0x453558', 'bl', '#0x45051e'], ['0x45355c', 'cmp', 'r5, r0'], ['0x45355e', 'beq', '#0x453586'], ['0x453560', 'mov', 'r1, r6'], ['0x453562', 'adds', 'r0, r7, #4'], ['0x453564', 'bl', '#0x450948'], ['0x453568', 'mov', 'r8, r0'], ['0x45356a', 'mov', 'r0, r5'], ['0x45356c', 'bl', '#0x4511f2'], ['0x453570', 'mov', 'r1, r8'], ['0x453572', 'mov', 'r2, r0'], ['0x453574', 'mov', 'r0, r4'], ['0x453576', 'bl', '#0x4508fa']], [['0x453554', 'mov', 'r6, r3'], ['0x453556', 'cbnz', 'r1, #0x453586'], ['0x453558', 'bl', '#0x45051e'], ['0x45355c', 'cmp', 'r5, r0'], ['0x45355e', 'beq', '#0x453586'], ['0x453560', 'mov', 'r1, r6'], ['0x453562', 'adds', 'r0, r7, #4'], ['0x453564', 'bl', '#0x450948'], ['0x453568', 'mov', 'r8, r0'], ['0x45356a', 'mov', 'r0, r5'], ['0x45356c', 'bl', '#0x4511f2'], ['0x453570', 'mov', 'r1, r8'], ['0x453572', 'mov', 'r2, r0'], ['0x453574', 'mov', 'r0, r4'], ['0x453576', 'bl', '#0x4508fa']]]}
- {'site': '0x4535aa', 'target': '0x45057e', 'contexts': [[['0x45358a', 'mov', 'r1, r6'], ['0x45358c', 'mov', 'r0, r4'], ['0x45358e', 'bl', '#0x453524'], ['0x453592', 'mov', 'r2, r5'], ['0x453594', 'adds', 'r3, r4, #4'], ['0x453596', 'mov', 'r6, r0'], ['0x453598', 'mov', 'r0, r8'], ['0x45359a', 'mov', 'r1, r6'], ['0x45359c', 'blx', '#0x190b10'], ['0x4535a0', 'ldr', 'r3, [r4, #0x14]'], ['0x4535a2', 'mov', 'r0, r7'], ['0x4535a4', 'mov', 'r1, r6'], ['0x4535a6', 'adds', 'r3, #1'], ['0x4535a8', 'str', 'r3, [r4, #0x14]'], ['0x4535aa', 'bl', '#0x45057e']], [['0x453588', 'lsrs', 'r1, r0, #0x20'], ['0x45358a', 'mov', 'r1, r6'], ['0x45358c', 'mov', 'r0, r4'], ['0x45358e', 'bl', '#0x453524'], ['0x453592', 'mov', 'r2, r5'], ['0x453594', 'adds', 'r3, r4, #4'], ['0x453596', 'mov', 'r6, r0'], ['0x453598', 'mov', 'r0, r8'], ['0x45359a', 'mov', 'r1, r6'], ['0x45359c', 'blx', '#0x190b10'], ['0x4535a0', 'ldr', 'r3, [r4, #0x14]'], ['0x4535a2', 'mov', 'r0, r7'], ['0x4535a4', 'mov', 'r1, r6'], ['0x4535a6', 'adds', 'r3, #1'], ['0x4535a8', 'str', 'r3, [r4, #0x14]'], ['0x4535aa', 'bl', '#0x45057e']]]}
- {'site': '0x4535ca', 'target': '0x45006e', 'contexts': [[['0x4535aa', 'bl', '#0x45057e'], ['0x4535ae', 'ldr', 'r0, [r7]'], ['0x4535b0', 'add.w', 'r7, r7, #8'], ['0x4535b4', 'mov', 'sp, r7'], ['0x4535b6', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x4535ba', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, lr}'], ['0x4535be', 'sub', 'sp, #0x20'], ['0x4535c0', 'mov', 'r4, r0'], ['0x4535c2', 'add', 'r7, sp, #0'], ['0x4535c4', 'mov', 'r0, r1'], ['0x4535c6', 'mov', 'r5, r1'], ['0x4535c8', 'mov', 'r8, r2'], ['0x4535ca', 'bl', '#0x45006e']], [['0x4535a8', 'str', 'r3, [r4, #0x14]'], ['0x4535aa', 'bl', '#0x45057e'], ['0x4535ae', 'ldr', 'r0, [r7]'], ['0x4535b0', 'add.w', 'r7, r7, #8'], ['0x4535b4', 'mov', 'sp, r7'], ['0x4535b6', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x4535ba', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, lr}'], ['0x4535be', 'sub', 'sp, #0x20'], ['0x4535c0', 'mov', 'r4, r0'], ['0x4535c2', 'add', 'r7, sp, #0'], ['0x4535c4', 'mov', 'r0, r1'], ['0x4535c6', 'mov', 'r5, r1'], ['0x4535c8', 'mov', 'r8, r2'], ['0x4535ca', 'bl', '#0x45006e']]]}
- {'site': '0x4535d6', 'target': '0x45051e', 'contexts': [[['0x4535b6', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x4535ba', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, lr}'], ['0x4535be', 'sub', 'sp, #0x20'], ['0x4535c0', 'mov', 'r4, r0'], ['0x4535c2', 'add', 'r7, sp, #0'], ['0x4535c4', 'mov', 'r0, r1'], ['0x4535c6', 'mov', 'r5, r1'], ['0x4535c8', 'mov', 'r8, r2'], ['0x4535ca', 'bl', '#0x45006e'], ['0x4535ce', 'mov.w', 'sl, #1'], ['0x4535d2', 'mov', 'r6, r0'], ['0x4535d4', 'mov', 'r0, r5'], ['0x4535d6', 'bl', '#0x45051e']], [['0x4535b4', 'mov', 'sp, r7'], ['0x4535b6', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x4535ba', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, lr}'], ['0x4535be', 'sub', 'sp, #0x20'], ['0x4535c0', 'mov', 'r4, r0'], ['0x4535c2', 'add', 'r7, sp, #0'], ['0x4535c4', 'mov', 'r0, r1'], ['0x4535c6', 'mov', 'r5, r1'], ['0x4535c8', 'mov', 'r8, r2'], ['0x4535ca', 'bl', '#0x45006e'], ['0x4535ce', 'mov.w', 'sl, #1'], ['0x4535d2', 'mov', 'r6, r0'], ['0x4535d4', 'mov', 'r0, r5'], ['0x4535d6', 'bl', '#0x45051e']]]}
- {'site': '0x4535e4', 'target': '0x450948', 'contexts': [[['0x4535c4', 'mov', 'r0, r1'], ['0x4535c6', 'mov', 'r5, r1'], ['0x4535c8', 'mov', 'r8, r2'], ['0x4535ca', 'bl', '#0x45006e'], ['0x4535ce', 'mov.w', 'sl, #1'], ['0x4535d2', 'mov', 'r6, r0'], ['0x4535d4', 'mov', 'r0, r5'], ['0x4535d6', 'bl', '#0x45051e'], ['0x4535da', 'mov', 'sb, r0'], ['0x4535dc', 'b', '#0x453610'], ['0x4535de', 'mov', 'r1, r8'], ['0x4535e0', 'add.w', 'r0, r7, #0x1c'], ['0x4535e4', 'bl', '#0x450948']], [['0x4535c2', 'add', 'r7, sp, #0'], ['0x4535c4', 'mov', 'r0, r1'], ['0x4535c6', 'mov', 'r5, r1'], ['0x4535c8', 'mov', 'r8, r2'], ['0x4535ca', 'bl', '#0x45006e'], ['0x4535ce', 'mov.w', 'sl, #1'], ['0x4535d2', 'mov', 'r6, r0'], ['0x4535d4', 'mov', 'r0, r5'], ['0x4535d6', 'bl', '#0x45051e'], ['0x4535da', 'mov', 'sb, r0'], ['0x4535dc', 'b', '#0x453610'], ['0x4535de', 'mov', 'r1, r8'], ['0x4535e0', 'add.w', 'r0, r7, #0x1c'], ['0x4535e4', 'bl', '#0x450948']]]}
- {'site': '0x4535ec', 'target': '0x451214', 'contexts': [[['0x4535cc', 'ldc2l', 'p0, c15, [r0, #-0x13c]'], ['0x4535d0', 'lsrs', 'r1, r0, #8'], ['0x4535d2', 'mov', 'r6, r0'], ['0x4535d4', 'mov', 'r0, r5'], ['0x4535d6', 'bl', '#0x45051e'], ['0x4535da', 'mov', 'sb, r0'], ['0x4535dc', 'b', '#0x453610'], ['0x4535de', 'mov', 'r1, r8'], ['0x4535e0', 'add.w', 'r0, r7, #0x1c'], ['0x4535e4', 'bl', '#0x450948'], ['0x4535e8', 'mov', 'sb, r0'], ['0x4535ea', 'mov', 'r0, r6'], ['0x4535ec', 'bl', '#0x451214']], [['0x4535ca', 'bl', '#0x45006e'], ['0x4535ce', 'mov.w', 'sl, #1'], ['0x4535d2', 'mov', 'r6, r0'], ['0x4535d4', 'mov', 'r0, r5'], ['0x4535d6', 'bl', '#0x45051e'], ['0x4535da', 'mov', 'sb, r0'], ['0x4535dc', 'b', '#0x453610'], ['0x4535de', 'mov', 'r1, r8'], ['0x4535e0', 'add.w', 'r0, r7, #0x1c'], ['0x4535e4', 'bl', '#0x450948'], ['0x4535e8', 'mov', 'sb, r0'], ['0x4535ea', 'mov', 'r0, r6'], ['0x4535ec', 'bl', '#0x451214']]]}
- {'site': '0x4535f6', 'target': '0x4508fa', 'contexts': [[['0x4535d6', 'bl', '#0x45051e'], ['0x4535da', 'mov', 'sb, r0'], ['0x4535dc', 'b', '#0x453610'], ['0x4535de', 'mov', 'r1, r8'], ['0x4535e0', 'add.w', 'r0, r7, #0x1c'], ['0x4535e4', 'bl', '#0x450948'], ['0x4535e8', 'mov', 'sb, r0'], ['0x4535ea', 'mov', 'r0, r6'], ['0x4535ec', 'bl', '#0x451214'], ['0x4535f0', 'mov', 'r1, sb'], ['0x4535f2', 'mov', 'r2, r0'], ['0x4535f4', 'mov', 'r0, r5'], ['0x4535f6', 'bl', '#0x4508fa']], [['0x4535d4', 'mov', 'r0, r5'], ['0x4535d6', 'bl', '#0x45051e'], ['0x4535da', 'mov', 'sb, r0'], ['0x4535dc', 'b', '#0x453610'], ['0x4535de', 'mov', 'r1, r8'], ['0x4535e0', 'add.w', 'r0, r7, #0x1c'], ['0x4535e4', 'bl', '#0x450948'], ['0x4535e8', 'mov', 'sb, r0'], ['0x4535ea', 'mov', 'r0, r6'], ['0x4535ec', 'bl', '#0x451214'], ['0x4535f0', 'mov', 'r1, sb'], ['0x4535f2', 'mov', 'r2, r0'], ['0x4535f4', 'mov', 'r0, r5'], ['0x4535f6', 'bl', '#0x4508fa']]]}
- {'site': '0x453600', 'target': '0x450420', 'contexts': [[['0x4535e0', 'add.w', 'r0, r7, #0x1c'], ['0x4535e4', 'bl', '#0x450948'], ['0x4535e8', 'mov', 'sb, r0'], ['0x4535ea', 'mov', 'r0, r6'], ['0x4535ec', 'bl', '#0x451214'], ['0x4535f0', 'mov', 'r1, sb'], ['0x4535f2', 'mov', 'r2, r0'], ['0x4535f4', 'mov', 'r0, r5'], ['0x4535f6', 'bl', '#0x4508fa'], ['0x4535fa', 'mov', 'sl, r0'], ['0x4535fc', 'cbz', 'r0, #0x453606'], ['0x4535fe', 'mov', 'r0, r6'], ['0x453600', 'bl', '#0x450420']], [['0x4535de', 'mov', 'r1, r8'], ['0x4535e0', 'add.w', 'r0, r7, #0x1c'], ['0x4535e4', 'bl', '#0x450948'], ['0x4535e8', 'mov', 'sb, r0'], ['0x4535ea', 'mov', 'r0, r6'], ['0x4535ec', 'bl', '#0x451214'], ['0x4535f0', 'mov', 'r1, sb'], ['0x4535f2', 'mov', 'r2, r0'], ['0x4535f4', 'mov', 'r0, r5'], ['0x4535f6', 'bl', '#0x4508fa'], ['0x4535fa', 'mov', 'sl, r0'], ['0x4535fc', 'cbz', 'r0, #0x453606'], ['0x4535fe', 'mov', 'r0, r6'], ['0x453600', 'bl', '#0x450420']]]}
- {'site': '0x453608', 'target': '0x450418', 'contexts': [[['0x4535e8', 'mov', 'sb, r0'], ['0x4535ea', 'mov', 'r0, r6'], ['0x4535ec', 'bl', '#0x451214'], ['0x4535f0', 'mov', 'r1, sb'], ['0x4535f2', 'mov', 'r2, r0'], ['0x4535f4', 'mov', 'r0, r5'], ['0x4535f6', 'bl', '#0x4508fa'], ['0x4535fa', 'mov', 'sl, r0'], ['0x4535fc', 'cbz', 'r0, #0x453606'], ['0x4535fe', 'mov', 'r0, r6'], ['0x453600', 'bl', '#0x450420'], ['0x453604', 'b', '#0x45360c'], ['0x453606', 'mov', 'r0, r6'], ['0x453608', 'bl', '#0x450418']], [['0x4535e6', 'ldrsh.w', 'r4, [r0, #0x681]'], ['0x4535ea', 'mov', 'r0, r6'], ['0x4535ec', 'bl', '#0x451214'], ['0x4535f0', 'mov', 'r1, sb'], ['0x4535f2', 'mov', 'r2, r0'], ['0x4535f4', 'mov', 'r0, r5'], ['0x4535f6', 'bl', '#0x4508fa'], ['0x4535fa', 'mov', 'sl, r0'], ['0x4535fc', 'cbz', 'r0, #0x453606'], ['0x4535fe', 'mov', 'r0, r6'], ['0x453600', 'bl', '#0x450420'], ['0x453604', 'b', '#0x45360c'], ['0x453606', 'mov', 'r0, r6'], ['0x453608', 'bl', '#0x450418']]]}
- {'site': '0x45361a', 'target': '0x45057e', 'contexts': [[['0x4535fa', 'mov', 'sl, r0'], ['0x4535fc', 'cbz', 'r0, #0x453606'], ['0x4535fe', 'mov', 'r0, r6'], ['0x453600', 'bl', '#0x450420'], ['0x453604', 'b', '#0x45360c'], ['0x453606', 'mov', 'r0, r6'], ['0x453608', 'bl', '#0x450418'], ['0x45360c', 'mov', 'sb, r6'], ['0x45360e', 'mov', 'r6, r0'], ['0x453610', 'cmp', 'r6, #0'], ['0x453612', 'bne', '#0x4535de'], ['0x453614', 'add.w', 'r0, r7, #0x10'], ['0x453618', 'mov', 'r1, sb'], ['0x45361a', 'bl', '#0x45057e']], [['0x4535f8', 'vst3.16', '{d4[2], d5[2], d6[2]}, [r0], r2'], ['0x4535fc', 'cbz', 'r0, #0x453606'], ['0x4535fe', 'mov', 'r0, r6'], ['0x453600', 'bl', '#0x450420'], ['0x453604', 'b', '#0x45360c'], ['0x453606', 'mov', 'r0, r6'], ['0x453608', 'bl', '#0x450418'], ['0x45360c', 'mov', 'sb, r6'], ['0x45360e', 'mov', 'r6, r0'], ['0x453610', 'cmp', 'r6, #0'], ['0x453612', 'bne', '#0x4535de'], ['0x453614', 'add.w', 'r0, r7, #0x10'], ['0x453618', 'mov', 'r1, sb'], ['0x45361a', 'bl', '#0x45057e']]]}
- {'site': '0x453636', 'target': '0x44ff16', 'contexts': [[['0x453616', 'movs', 'r0, r2'], ['0x453618', 'mov', 'r1, sb'], ['0x45361a', 'bl', '#0x45057e'], ['0x45361e', 'cmp.w', 'sl, #0'], ['0x453622', 'beq', '#0x453662'], ['0x453624', 'mov', 'r0, r5'], ['0x453626', 'bl', '#0x450586'], ['0x45362a', 'add.w', 'r1, r7, #0x20'], ['0x45362e', 'str', 'r0, [r1, #-0x14]!'], ['0x453632', 'add.w', 'r0, r7, #0x10'], ['0x453636', 'bl', '#0x44ff16']], [['0x453614', 'add.w', 'r0, r7, #0x10'], ['0x453618', 'mov', 'r1, sb'], ['0x45361a', 'bl', '#0x45057e'], ['0x45361e', 'cmp.w', 'sl, #0'], ['0x453622', 'beq', '#0x453662'], ['0x453624', 'mov', 'r0, r5'], ['0x453626', 'bl', '#0x450586'], ['0x45362a', 'add.w', 'r1, r7, #0x20'], ['0x45362e', 'str', 'r0, [r1, #-0x14]!'], ['0x453632', 'add.w', 'r0, r7, #0x10'], ['0x453636', 'bl', '#0x44ff16']]]}
- {'site': '0x453664', 'target': '0x4511f2', 'contexts': [[['0x453644', 'bl', '#0x453548'], ['0x453648', 'movs', 'r3, #1'], ['0x45364a', 'add.w', 'r1, r7, #8'], ['0x45364e', 'strb', 'r3, [r7, #0x1b]'], ['0x453650', 'add.w', 'r2, r7, #0x1b'], ['0x453654', 'str', 'r0, [r7, #8]'], ['0x453656', 'mov', 'r0, r4'], ['0x453658', 'b', '#0x4536a8'], ['0x45365a', 'add.w', 'r0, r7, #0x10'], ['0x45365e', 'bl', '#0x45095e'], ['0x453662', 'ldr', 'r0, [r7, #0x10]'], ['0x453664', 'bl', '#0x4511f2']], [['0x453642', 'mov', 'r0, r5'], ['0x453644', 'bl', '#0x453548'], ['0x453648', 'movs', 'r3, #1'], ['0x45364a', 'add.w', 'r1, r7, #8'], ['0x45364e', 'strb', 'r3, [r7, #0x1b]'], ['0x453650', 'add.w', 'r2, r7, #0x1b'], ['0x453654', 'str', 'r0, [r7, #8]'], ['0x453656', 'mov', 'r0, r4'], ['0x453658', 'b', '#0x4536a8'], ['0x45365a', 'add.w', 'r0, r7, #0x10'], ['0x45365e', 'bl', '#0x45095e'], ['0x453662', 'ldr', 'r0, [r7, #0x10]'], ['0x453664', 'bl', '#0x4511f2']]]}
- {'site': '0x453670', 'target': '0x450948', 'contexts': [[['0x453650', 'add.w', 'r2, r7, #0x1b'], ['0x453654', 'str', 'r0, [r7, #8]'], ['0x453656', 'mov', 'r0, r4'], ['0x453658', 'b', '#0x4536a8'], ['0x45365a', 'add.w', 'r0, r7, #0x10'], ['0x45365e', 'bl', '#0x45095e'], ['0x453662', 'ldr', 'r0, [r7, #0x10]'], ['0x453664', 'bl', '#0x4511f2'], ['0x453668', 'mov', 'r1, r8'], ['0x45366a', 'mov', 'r6, r0'], ['0x45366c', 'add.w', 'r0, r7, #0x18'], ['0x453670', 'bl', '#0x450948']], [['0x45364e', 'strb', 'r3, [r7, #0x1b]'], ['0x453650', 'add.w', 'r2, r7, #0x1b'], ['0x453654', 'str', 'r0, [r7, #8]'], ['0x453656', 'mov', 'r0, r4'], ['0x453658', 'b', '#0x4536a8'], ['0x45365a', 'add.w', 'r0, r7, #0x10'], ['0x45365e', 'bl', '#0x45095e'], ['0x453662', 'ldr', 'r0, [r7, #0x10]'], ['0x453664', 'bl', '#0x4511f2'], ['0x453668', 'mov', 'r1, r8'], ['0x45366a', 'mov', 'r6, r0'], ['0x45366c', 'add.w', 'r0, r7, #0x18'], ['0x453670', 'bl', '#0x450948']]]}
- {'site': '0x45367a', 'target': '0x4508fa', 'contexts': [[['0x45365a', 'add.w', 'r0, r7, #0x10'], ['0x45365e', 'bl', '#0x45095e'], ['0x453662', 'ldr', 'r0, [r7, #0x10]'], ['0x453664', 'bl', '#0x4511f2'], ['0x453668', 'mov', 'r1, r8'], ['0x45366a', 'mov', 'r6, r0'], ['0x45366c', 'add.w', 'r0, r7, #0x18'], ['0x453670', 'bl', '#0x450948'], ['0x453674', 'mov', 'r1, r6'], ['0x453676', 'mov', 'r2, r0'], ['0x453678', 'mov', 'r0, r5'], ['0x45367a', 'bl', '#0x4508fa']], [['0x453658', 'b', '#0x4536a8'], ['0x45365a', 'add.w', 'r0, r7, #0x10'], ['0x45365e', 'bl', '#0x45095e'], ['0x453662', 'ldr', 'r0, [r7, #0x10]'], ['0x453664', 'bl', '#0x4511f2'], ['0x453668', 'mov', 'r1, r8'], ['0x45366a', 'mov', 'r6, r0'], ['0x45366c', 'add.w', 'r0, r7, #0x18'], ['0x453670', 'bl', '#0x450948'], ['0x453674', 'mov', 'r1, r6'], ['0x453676', 'mov', 'r2, r0'], ['0x453678', 'mov', 'r0, r5'], ['0x45367a', 'bl', '#0x4508fa']]]}
- {'site': '0x453712', 'target': '0x4512d6', 'contexts': [[['0x4536f2', 'bl', '#0x44fefc'], ['0x4536f6', 'cbz', 'r0, #0x453708'], ['0x4536f8', 'add.w', 'r0, r7, #0x30'], ['0x4536fc', 'bl', '#0x44ff0c'], ['0x453700', 'ldr', 'r6, [r0, #4]'], ['0x453702', 'b', '#0x45370a'], ['0x453704', 'mov', 'r6, r1'], ['0x453706', 'b', '#0x45370a'], ['0x453708', 'mov', 'r6, r0'], ['0x45370a', 'ldr', 'r5, [pc, #0xa0]'], ['0x45370c', 'adds', 'r1, r7, #4'], ['0x45370e', 'ldr', 'r0, [r5]'], ['0x453710', 'adds', 'r0, #0x18'], ['0x453712', 'bl', '#0x4512d6']], [['0x4536f0', 'movs', 'r0, r6'], ['0x4536f2', 'bl', '#0x44fefc'], ['0x4536f6', 'cbz', 'r0, #0x453708'], ['0x4536f8', 'add.w', 'r0, r7, #0x30'], ['0x4536fc', 'bl', '#0x44ff0c'], ['0x453700', 'ldr', 'r6, [r0, #4]'], ['0x453702', 'b', '#0x45370a'], ['0x453704', 'mov', 'r6, r1'], ['0x453706', 'b', '#0x45370a'], ['0x453708', 'mov', 'r6, r0'], ['0x45370a', 'ldr', 'r5, [pc, #0xa0]'], ['0x45370c', 'adds', 'r1, r7, #4'], ['0x45370e', 'ldr', 'r0, [r5]'], ['0x453710', 'adds', 'r0, #0x18'], ['0x453712', 'bl', '#0x4512d6']]]}
- {'site': '0x45371c', 'target': '0x4505c2', 'contexts': [[['0x4536fc', 'bl', '#0x44ff0c'], ['0x453700', 'ldr', 'r6, [r0, #4]'], ['0x453702', 'b', '#0x45370a'], ['0x453704', 'mov', 'r6, r1'], ['0x453706', 'b', '#0x45370a'], ['0x453708', 'mov', 'r6, r0'], ['0x45370a', 'ldr', 'r5, [pc, #0xa0]'], ['0x45370c', 'adds', 'r1, r7, #4'], ['0x45370e', 'ldr', 'r0, [r5]'], ['0x453710', 'adds', 'r0, #0x18'], ['0x453712', 'bl', '#0x4512d6'], ['0x453716', 'str', 'r0, [r7, #0x28]'], ['0x453718', 'ldr', 'r0, [r5]'], ['0x45371a', 'adds', 'r0, #0x18'], ['0x45371c', 'bl', '#0x4505c2']], [['0x4536fa', 'movs', 'r0, r6'], ['0x4536fc', 'bl', '#0x44ff0c'], ['0x453700', 'ldr', 'r6, [r0, #4]'], ['0x453702', 'b', '#0x45370a'], ['0x453704', 'mov', 'r6, r1'], ['0x453706', 'b', '#0x45370a'], ['0x453708', 'mov', 'r6, r0'], ['0x45370a', 'ldr', 'r5, [pc, #0xa0]'], ['0x45370c', 'adds', 'r1, r7, #4'], ['0x45370e', 'ldr', 'r0, [r5]'], ['0x453710', 'adds', 'r0, #0x18'], ['0x453712', 'bl', '#0x4512d6'], ['0x453716', 'str', 'r0, [r7, #0x28]'], ['0x453718', 'ldr', 'r0, [r5]'], ['0x45371a', 'adds', 'r0, #0x18'], ['0x45371c', 'bl', '#0x4505c2']]]}
- {'site': '0x45372a', 'target': '0x44ff16', 'contexts': [[['0x45370a', 'ldr', 'r5, [pc, #0xa0]'], ['0x45370c', 'adds', 'r1, r7, #4'], ['0x45370e', 'ldr', 'r0, [r5]'], ['0x453710', 'adds', 'r0, #0x18'], ['0x453712', 'bl', '#0x4512d6'], ['0x453716', 'str', 'r0, [r7, #0x28]'], ['0x453718', 'ldr', 'r0, [r5]'], ['0x45371a', 'adds', 'r0, #0x18'], ['0x45371c', 'bl', '#0x4505c2'], ['0x453720', 'add.w', 'r1, r7, #0x24'], ['0x453724', 'str', 'r0, [r7, #0x24]'], ['0x453726', 'add.w', 'r0, r7, #0x28'], ['0x45372a', 'bl', '#0x44ff16']], [['0x453708', 'mov', 'r6, r0'], ['0x45370a', 'ldr', 'r5, [pc, #0xa0]'], ['0x45370c', 'adds', 'r1, r7, #4'], ['0x45370e', 'ldr', 'r0, [r5]'], ['0x453710', 'adds', 'r0, #0x18'], ['0x453712', 'bl', '#0x4512d6'], ['0x453716', 'str', 'r0, [r7, #0x28]'], ['0x453718', 'ldr', 'r0, [r5]'], ['0x45371a', 'adds', 'r0, #0x18'], ['0x45371c', 'bl', '#0x4505c2'], ['0x453720', 'add.w', 'r1, r7, #0x24'], ['0x453724', 'str', 'r0, [r7, #0x24]'], ['0x453726', 'add.w', 'r0, r7, #0x28'], ['0x45372a', 'bl', '#0x44ff16']]]}
- {'site': '0x453786', 'target': '0x44fb3e', 'contexts': [[['0x453766', 'mov', 'r1, r4'], ['0x453768', 'add.w', 'r2, r7, #0x14'], ['0x45376c', 'bl', '#0x4536b8'], ['0x453770', 'b', '#0x453798'], ['0x453772', 'ldr', 'r3, [r7, #4]'], ['0x453774', 'movs', 'r0, #1'], ['0x453776', 'movs', 'r1, #0xa'], ['0x453778', 'mov', 'r2, r4'], ['0x45377a', 'str', 'r3, [sp]'], ['0x45377c', 'ldr', 'r3, [pc, #0x30]'], ['0x45377e', 'blx', '#0x1911b8'], ['0x453782', 'movs', 'r0, #0x19'], ['0x453784', 'ldr', 'r1, [r7, #4]'], ['0x453786', 'bl', '#0x44fb3e']], [['0x453764', 'movs', 'r4, r1'], ['0x453766', 'mov', 'r1, r4'], ['0x453768', 'add.w', 'r2, r7, #0x14'], ['0x45376c', 'bl', '#0x4536b8'], ['0x453770', 'b', '#0x453798'], ['0x453772', 'ldr', 'r3, [r7, #4]'], ['0x453774', 'movs', 'r0, #1'], ['0x453776', 'movs', 'r1, #0xa'], ['0x453778', 'mov', 'r2, r4'], ['0x45377a', 'str', 'r3, [sp]'], ['0x45377c', 'ldr', 'r3, [pc, #0x30]'], ['0x45377e', 'blx', '#0x1911b8'], ['0x453782', 'movs', 'r0, #0x19'], ['0x453784', 'ldr', 'r1, [r7, #4]'], ['0x453786', 'bl', '#0x44fb3e']]]}
- {'site': '0x453790', 'target': '0x44fe6e', 'contexts': [[['0x453770', 'b', '#0x453798'], ['0x453772', 'ldr', 'r3, [r7, #4]'], ['0x453774', 'movs', 'r0, #1'], ['0x453776', 'movs', 'r1, #0xa'], ['0x453778', 'mov', 'r2, r4'], ['0x45377a', 'str', 'r3, [sp]'], ['0x45377c', 'ldr', 'r3, [pc, #0x30]'], ['0x45377e', 'blx', '#0x1911b8'], ['0x453782', 'movs', 'r0, #0x19'], ['0x453784', 'ldr', 'r1, [r7, #4]'], ['0x453786', 'bl', '#0x44fb3e'], ['0x45378a', 'b', '#0x453798'], ['0x45378c', 'add.w', 'r0, r7, #0x28'], ['0x453790', 'bl', '#0x44fe6e']], [['0x45376e', 'vshr.u32', 'd14, d2, #0x1c'], ['0x453772', 'ldr', 'r3, [r7, #4]'], ['0x453774', 'movs', 'r0, #1'], ['0x453776', 'movs', 'r1, #0xa'], ['0x453778', 'mov', 'r2, r4'], ['0x45377a', 'str', 'r3, [sp]'], ['0x45377c', 'ldr', 'r3, [pc, #0x30]'], ['0x45377e', 'blx', '#0x1911b8'], ['0x453782', 'movs', 'r0, #0x19'], ['0x453784', 'ldr', 'r1, [r7, #4]'], ['0x453786', 'bl', '#0x44fb3e'], ['0x45378a', 'b', '#0x453798'], ['0x45378c', 'add.w', 'r0, r7, #0x28'], ['0x453790', 'bl', '#0x44fe6e']]]}
- {'site': '0x453a3e', 'target': '0x44f9d8', 'contexts': [[['0x453a1e', 'str', 'r4, [r7, #0x10]'], ['0x453a20', 'bfi', 'r3, r2, #4, #0xc'], ['0x453a24', 'subs', 'r2, #0x18'], ['0x453a26', 'strh', 'r3, [r7, #0x10]'], ['0x453a28', 'bfi', 'r3, r2, #0, #4'], ['0x453a2c', 'strb', 'r3, [r7, #0x10]'], ['0x453a2e', 'add.w', 'r0, r7, #0xc'], ['0x453a32', 'ldr', 'r3, [r7, #4]'], ['0x453a34', 'str', 'r4, [r7, #0xc]'], ['0x453a36', 'lsrs', 'r4, r4, #0x10'], ['0x453a38', 'bfi', 'r4, r3, #4, #0xc'], ['0x453a3c', 'strh', 'r4, [r7, #0xe]'], ['0x453a3e', 'bl', '#0x44f9d8']], [['0x453a1c', 'mov', 'r3, r4'], ['0x453a1e', 'str', 'r4, [r7, #0x10]'], ['0x453a20', 'bfi', 'r3, r2, #4, #0xc'], ['0x453a24', 'subs', 'r2, #0x18'], ['0x453a26', 'strh', 'r3, [r7, #0x10]'], ['0x453a28', 'bfi', 'r3, r2, #0, #4'], ['0x453a2c', 'strb', 'r3, [r7, #0x10]'], ['0x453a2e', 'add.w', 'r0, r7, #0xc'], ['0x453a32', 'ldr', 'r3, [r7, #4]'], ['0x453a34', 'str', 'r4, [r7, #0xc]'], ['0x453a36', 'lsrs', 'r4, r4, #0x10'], ['0x453a38', 'bfi', 'r4, r3, #4, #0xc'], ['0x453a3c', 'strh', 'r4, [r7, #0xe]'], ['0x453a3e', 'bl', '#0x44f9d8']]]}
- {'site': '0x453a8e', 'target': '0x44faa8', 'contexts': [[['0x453a6e', 'nop', ''], ['0x453a70', 'str', 'r0, [r0, #0x24]'], ['0x453a72', 'lsls', 'r7, r0, #5']], [['0x453a6c', 'bics.w', 'pc, r6, r0, lsl #12'], ['0x453a70', 'str', 'r0, [r0, #0x24]'], ['0x453a72', 'lsls', 'r7, r0, #5']]]}
- {'site': '0x453ba2', 'target': '0x44faa8', 'contexts': [[['0x453b82', 'adds.w', 'r0, sl, r7, lsr #8'], ['0x453b86', 'mov', 'r1, r6'], ['0x453b88', 'bl', '#0x44fad0'], ['0x453b8c', 'movs', 'r0, #0x18'], ['0x453b8e', 'mov', 'r1, r5'], ['0x453b90', 'bl', '#0x44fad0'], ['0x453b94', 'add.w', 'r8, r8, #1'], ['0x453b98', 'ldr', 'r3, [r7, #4]'], ['0x453b9a', 'cmp', 'r8, r3'], ['0x453b9c', 'blt.w', '#0x453a9e'], ['0x453ba0', 'movs', 'r0, #0x15'], ['0x453ba2', 'bl', '#0x44faa8']], [['0x453b80', 'blx', '#0x1911b8'], ['0x453b84', 'movs', 'r0, #0x17'], ['0x453b86', 'mov', 'r1, r6'], ['0x453b88', 'bl', '#0x44fad0'], ['0x453b8c', 'movs', 'r0, #0x18'], ['0x453b8e', 'mov', 'r1, r5'], ['0x453b90', 'bl', '#0x44fad0'], ['0x453b94', 'add.w', 'r8, r8, #1'], ['0x453b98', 'ldr', 'r3, [r7, #4]'], ['0x453b9a', 'cmp', 'r8, r3'], ['0x453b9c', 'blt.w', '#0x453a9e'], ['0x453ba0', 'movs', 'r0, #0x15'], ['0x453ba2', 'bl', '#0x44faa8']]]}
- {'site': '0x453e70', 'target': '0x44faa8', 'contexts': [[['0x453e50', 'ldr', 'r3, [r3, #4]'], ['0x453e52', 'blx', 'r3'], ['0x453e54', 'add.w', 'r0, r7, #0x1c'], ['0x453e58', 'adds', 'r1, r7, #4'], ['0x453e5a', 'add.w', 'r2, r7, #0x28'], ['0x453e5e', 'bl', '#0x453d66'], ['0x453e62', 'ldr', 'r0, [r4]'], ['0x453e64', 'ldr', 'r1, [r7, #0x34]'], ['0x453e66', 'adds', 'r0, #0x30'], ['0x453e68', 'bl', '#0x452020'], ['0x453e6c', 'b', '#0x453e74'], ['0x453e6e', 'movs', 'r0, #0x1c'], ['0x453e70', 'bl', '#0x44faa8']], [['0x453e4e', 'mov', 'r0, r5'], ['0x453e50', 'ldr', 'r3, [r3, #4]'], ['0x453e52', 'blx', 'r3'], ['0x453e54', 'add.w', 'r0, r7, #0x1c'], ['0x453e58', 'adds', 'r1, r7, #4'], ['0x453e5a', 'add.w', 'r2, r7, #0x28'], ['0x453e5e', 'bl', '#0x453d66'], ['0x453e62', 'ldr', 'r0, [r4]'], ['0x453e64', 'ldr', 'r1, [r7, #0x34]'], ['0x453e66', 'adds', 'r0, #0x30'], ['0x453e68', 'bl', '#0x452020'], ['0x453e6c', 'b', '#0x453e74'], ['0x453e6e', 'movs', 'r0, #0x1c'], ['0x453e70', 'bl', '#0x44faa8']]]}
- {'site': '0x454616', 'target': '0x44faa8', 'contexts': [[['0x4545f6', 'adds', 'r5, #1'], ['0x4545f8', 'adds', 'r0, #0x6c'], ['0x4545fa', 'bl', '#0x44ff94'], ['0x4545fe', 'ldr', 'r0, [r0]'], ['0x454600', 'bl', '#0x4939e8'], ['0x454604', 'cmp', 'r5, r6'], ['0x454606', 'blt', '#0x4545f2'], ['0x454608', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x45460c', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x454610', 'b.w', '#0x4546fc'], ['0x454614', 'movs', 'r0, #0x34'], ['0x454616', 'bl', '#0x44faa8']], [['0x4545f4', 'mov', 'r1, r5'], ['0x4545f6', 'adds', 'r5, #1'], ['0x4545f8', 'adds', 'r0, #0x6c'], ['0x4545fa', 'bl', '#0x44ff94'], ['0x4545fe', 'ldr', 'r0, [r0]'], ['0x454600', 'bl', '#0x4939e8'], ['0x454604', 'cmp', 'r5, r6'], ['0x454606', 'blt', '#0x4545f2'], ['0x454608', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x45460c', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x454610', 'b.w', '#0x4546fc'], ['0x454614', 'movs', 'r0, #0x34'], ['0x454616', 'bl', '#0x44faa8']]]}
- {'site': '0x454648', 'target': '0x44faa8', 'contexts': [[['0x454628', 'ldr', 'r3, [r0, #0x10]'], ['0x45462a', 'push', '{r4, r5, r7, lr}'], ['0x45462c', 'cmp', 'r3, #0x11'], ['0x45462e', 'add', 'r7, sp, #0'], ['0x454630', 'mov', 'r4, r0'], ['0x454632', 'bne', '#0x45465e'], ['0x454634', 'movs', 'r1, #1'], ['0x454636', 'movs', 'r0, #8'], ['0x454638', 'subs', 'r3, #0x11'], ['0x45463a', 'ldr', 'r2, [r4, #8]'], ['0x45463c', 'bl', '#0x48d1ec'], ['0x454640', 'ldr', 'r1, [r4, #8]'], ['0x454642', 'cmp', 'r1, #2'], ['0x454644', 'bne', '#0x454654'], ['0x454646', 'movs', 'r0, #0x33'], ['0x454648', 'bl', '#0x44faa8']], [['0x454626', 'lsls', 'r7, r0, #5'], ['0x454628', 'ldr', 'r3, [r0, #0x10]'], ['0x45462a', 'push', '{r4, r5, r7, lr}'], ['0x45462c', 'cmp', 'r3, #0x11'], ['0x45462e', 'add', 'r7, sp, #0'], ['0x454630', 'mov', 'r4, r0'], ['0x454632', 'bne', '#0x45465e'], ['0x454634', 'movs', 'r1, #1'], ['0x454636', 'movs', 'r0, #8'], ['0x454638', 'subs', 'r3, #0x11'], ['0x45463a', 'ldr', 'r2, [r4, #8]'], ['0x45463c', 'bl', '#0x48d1ec'], ['0x454640', 'ldr', 'r1, [r4, #8]'], ['0x454642', 'cmp', 'r1, #2'], ['0x454644', 'bne', '#0x454654'], ['0x454646', 'movs', 'r0, #0x33'], ['0x454648', 'bl', '#0x44faa8']]]}
- {'site': '0x4548bc', 'target': '0x44faa8', 'contexts': [[['0x45489c', 'bl', '#0x44fd18'], ['0x4548a0', 'ldr', 'r3, [r5]'], ['0x4548a2', 'movs', 'r5, #1'], ['0x4548a4', 'ldr', 'r6, [pc, #0x48]'], ['0x4548a6', 'str', 'r5, [r3, #8]'], ['0x4548a8', 'str', 'r5, [r3, #0xc]'], ['0x4548aa', 'str', 'r4, [r3, #0x14]'], ['0x4548ac', 'cmp.w', 'r8, #0'], ['0x4548b0', 'bne', '#0x4548ba'], ['0x4548b2', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x4548b6', 'b.w', '#0x45480c'], ['0x4548ba', 'movs', 'r0, #7'], ['0x4548bc', 'bl', '#0x44faa8']], [['0x45489a', 'cbnz', 'r2, #0x4548a0'], ['0x45489c', 'bl', '#0x44fd18'], ['0x4548a0', 'ldr', 'r3, [r5]'], ['0x4548a2', 'movs', 'r5, #1'], ['0x4548a4', 'ldr', 'r6, [pc, #0x48]'], ['0x4548a6', 'str', 'r5, [r3, #8]'], ['0x4548a8', 'str', 'r5, [r3, #0xc]'], ['0x4548aa', 'str', 'r4, [r3, #0x14]'], ['0x4548ac', 'cmp.w', 'r8, #0'], ['0x4548b0', 'bne', '#0x4548ba'], ['0x4548b2', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x4548b6', 'b.w', '#0x45480c'], ['0x4548ba', 'movs', 'r0, #7'], ['0x4548bc', 'bl', '#0x44faa8']]]}
- {'site': '0x4548ca', 'target': '0x44faa8', 'contexts': [[['0x4548aa', 'str', 'r4, [r3, #0x14]'], ['0x4548ac', 'cmp.w', 'r8, #0'], ['0x4548b0', 'bne', '#0x4548ba'], ['0x4548b2', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x4548b6', 'b.w', '#0x45480c'], ['0x4548ba', 'movs', 'r0, #7'], ['0x4548bc', 'bl', '#0x44faa8'], ['0x4548c0', 'ldr', 'r3, [r6]'], ['0x4548c2', 'ldr', 'r3, [r3, #0x10]'], ['0x4548c4', 'cmp', 'r3, #0x11'], ['0x4548c6', 'bne', '#0x4548ea'], ['0x4548c8', 'movs', 'r0, #0x32'], ['0x4548ca', 'bl', '#0x44faa8']], [['0x4548a8', 'str', 'r5, [r3, #0xc]'], ['0x4548aa', 'str', 'r4, [r3, #0x14]'], ['0x4548ac', 'cmp.w', 'r8, #0'], ['0x4548b0', 'bne', '#0x4548ba'], ['0x4548b2', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x4548b6', 'b.w', '#0x45480c'], ['0x4548ba', 'movs', 'r0, #7'], ['0x4548bc', 'bl', '#0x44faa8'], ['0x4548c0', 'ldr', 'r3, [r6]'], ['0x4548c2', 'ldr', 'r3, [r3, #0x10]'], ['0x4548c4', 'cmp', 'r3, #0x11'], ['0x4548c6', 'bne', '#0x4548ea'], ['0x4548c8', 'movs', 'r0, #0x32'], ['0x4548ca', 'bl', '#0x44faa8']]]}
- {'site': '0x45493a', 'target': '0x44faa8', 'contexts': [[['0x45491a', 'mov', 'r8, r3'], ['0x45491c', 'ldr', 'r2, [r3]'], ['0x45491e', 'ldr', 'r4, [r2, #8]'], ['0x454920', 'ldr', 'r6, [r2, #0x10]'], ['0x454922', 'cmp', 'r4, #2'], ['0x454924', 'bne', '#0x454934'], ['0x454926', 'mov', 'r0, r7'], ['0x454928', 'mov', 'r1, r5'], ['0x45492a', 'bl', '#0x453118'], ['0x45492e', 'cmp', 'r0, #0'], ['0x454930', 'bne', '#0x4549d2'], ['0x454932', 'b', '#0x454960'], ['0x454934', 'cmp', 'r4, #1'], ['0x454936', 'bne', '#0x454940'], ['0x454938', 'movs', 'r0, #5'], ['0x45493a', 'bl', '#0x44faa8']], [['0x454918', 'ldr', 'r3, [pc, #0xc8]'], ['0x45491a', 'mov', 'r8, r3'], ['0x45491c', 'ldr', 'r2, [r3]'], ['0x45491e', 'ldr', 'r4, [r2, #8]'], ['0x454920', 'ldr', 'r6, [r2, #0x10]'], ['0x454922', 'cmp', 'r4, #2'], ['0x454924', 'bne', '#0x454934'], ['0x454926', 'mov', 'r0, r7'], ['0x454928', 'mov', 'r1, r5'], ['0x45492a', 'bl', '#0x453118'], ['0x45492e', 'cmp', 'r0, #0'], ['0x454930', 'bne', '#0x4549d2'], ['0x454932', 'b', '#0x454960'], ['0x454934', 'cmp', 'r4, #1'], ['0x454936', 'bne', '#0x454940'], ['0x454938', 'movs', 'r0, #5'], ['0x45493a', 'bl', '#0x44faa8']]]}
- {'site': '0x454a08', 'target': '0x44faa8', 'contexts': [[['0x4549e8', 'str', 'r6, [r3, #0x5c]'], ['0x4549ea', 'lsls', 'r0, r7, #3'], ['0x4549ec', 'push', '{r4, r5, r7, lr}'], ['0x4549ee', 'mov', 'r4, r0'], ['0x4549f0', 'add', 'r7, sp, #0'], ['0x4549f2', 'mov', 'r0, r1'], ['0x4549f4', 'bl', '#0x452a20'], ['0x4549f8', 'cmp', 'r0, #0'], ['0x4549fa', 'beq', '#0x454a2a'], ['0x4549fc', 'movs', 'r3, #0xa'], ['0x4549fe', 'str', 'r3, [r4, #0x10]'], ['0x454a00', 'ldr', 'r3, [r4, #8]'], ['0x454a02', 'cmp', 'r3, #2'], ['0x454a04', 'bne', '#0x454a18'], ['0x454a06', 'movs', 'r0, #0x2b'], ['0x454a08', 'bl', '#0x44faa8']], [['0x4549e6', 'lsls', 'r7, r0, #5'], ['0x4549e8', 'str', 'r6, [r3, #0x5c]'], ['0x4549ea', 'lsls', 'r0, r7, #3'], ['0x4549ec', 'push', '{r4, r5, r7, lr}'], ['0x4549ee', 'mov', 'r4, r0'], ['0x4549f0', 'add', 'r7, sp, #0'], ['0x4549f2', 'mov', 'r0, r1'], ['0x4549f4', 'bl', '#0x452a20'], ['0x4549f8', 'cmp', 'r0, #0'], ['0x4549fa', 'beq', '#0x454a2a'], ['0x4549fc', 'movs', 'r3, #0xa'], ['0x4549fe', 'str', 'r3, [r4, #0x10]'], ['0x454a00', 'ldr', 'r3, [r4, #8]'], ['0x454a02', 'cmp', 'r3, #2'], ['0x454a04', 'bne', '#0x454a18'], ['0x454a06', 'movs', 'r0, #0x2b'], ['0x454a08', 'bl', '#0x44faa8']]]}
- {'site': '0x454a1e', 'target': '0x44faa8', 'contexts': [[['0x4549fe', 'str', 'r3, [r4, #0x10]'], ['0x454a00', 'ldr', 'r3, [r4, #8]'], ['0x454a02', 'cmp', 'r3, #2'], ['0x454a04', 'bne', '#0x454a18'], ['0x454a06', 'movs', 'r0, #0x2b'], ['0x454a08', 'bl', '#0x44faa8'], ['0x454a0c', 'bl', '#0x453d98'], ['0x454a10', 'pop.w', '{r4, r5, r7, lr}'], ['0x454a14', 'b.w', '#0x4546fc'], ['0x454a18', 'cmp', 'r3, #1'], ['0x454a1a', 'bne', '#0x454a3e'], ['0x454a1c', 'movs', 'r0, #0x2c'], ['0x454a1e', 'bl', '#0x44faa8']], [['0x4549fc', 'movs', 'r3, #0xa'], ['0x4549fe', 'str', 'r3, [r4, #0x10]'], ['0x454a00', 'ldr', 'r3, [r4, #8]'], ['0x454a02', 'cmp', 'r3, #2'], ['0x454a04', 'bne', '#0x454a18'], ['0x454a06', 'movs', 'r0, #0x2b'], ['0x454a08', 'bl', '#0x44faa8'], ['0x454a0c', 'bl', '#0x453d98'], ['0x454a10', 'pop.w', '{r4, r5, r7, lr}'], ['0x454a14', 'b.w', '#0x4546fc'], ['0x454a18', 'cmp', 'r3, #1'], ['0x454a1a', 'bne', '#0x454a3e'], ['0x454a1c', 'movs', 'r0, #0x2c'], ['0x454a1e', 'bl', '#0x44faa8']]]}
- {'site': '0x454a9a', 'target': '0x44faa8', 'contexts': [[['0x454a7a', 'ldr', 'r2, [r3]'], ['0x454a7c', 'ldr', 'r4, [r2, #8]'], ['0x454a7e', 'ldr', 'r6, [r2, #0x10]'], ['0x454a80', 'cmp', 'r4, #1'], ['0x454a82', 'bne', '#0x454a94'], ['0x454a84', 'add.w', 'r0, r7, #0x10'], ['0x454a88', 'mov', 'r1, r5'], ['0x454a8a', 'bl', '#0x453118'], ['0x454a8e', 'cmp', 'r0, #0'], ['0x454a90', 'bne', '#0x454b44'], ['0x454a92', 'b', '#0x454ac0'], ['0x454a94', 'cmp', 'r4, #2'], ['0x454a96', 'bne', '#0x454aa0'], ['0x454a98', 'movs', 'r0, #9'], ['0x454a9a', 'bl', '#0x44faa8']], [['0x454a78', 'mov', 'r8, r3'], ['0x454a7a', 'ldr', 'r2, [r3]'], ['0x454a7c', 'ldr', 'r4, [r2, #8]'], ['0x454a7e', 'ldr', 'r6, [r2, #0x10]'], ['0x454a80', 'cmp', 'r4, #1'], ['0x454a82', 'bne', '#0x454a94'], ['0x454a84', 'add.w', 'r0, r7, #0x10'], ['0x454a88', 'mov', 'r1, r5'], ['0x454a8a', 'bl', '#0x453118'], ['0x454a8e', 'cmp', 'r0, #0'], ['0x454a90', 'bne', '#0x454b44'], ['0x454a92', 'b', '#0x454ac0'], ['0x454a94', 'cmp', 'r4, #2'], ['0x454a96', 'bne', '#0x454aa0'], ['0x454a98', 'movs', 'r0, #9'], ['0x454a9a', 'bl', '#0x44faa8']]]}
- {'site': '0x454b7c', 'target': '0x44faa8', 'contexts': [[['0x454b5c', 'str', 'r0, [r5, #0x60]'], ['0x454b5e', 'lsls', 'r0, r7, #3'], ['0x454b60', 'push', '{r4, r5, r7, lr}'], ['0x454b62', 'mov', 'r4, r0'], ['0x454b64', 'add', 'r7, sp, #0'], ['0x454b66', 'mov', 'r0, r1'], ['0x454b68', 'bl', '#0x452a20'], ['0x454b6c', 'cmp', 'r0, #0'], ['0x454b6e', 'beq', '#0x454b9a'], ['0x454b70', 'movs', 'r3, #0x10'], ['0x454b72', 'str', 'r3, [r4, #0x10]'], ['0x454b74', 'ldr', 'r3, [r4, #8]'], ['0x454b76', 'cmp', 'r3, #1'], ['0x454b78', 'bne', '#0x454b88'], ['0x454b7a', 'movs', 'r0, #0x2d'], ['0x454b7c', 'bl', '#0x44faa8']], [['0x454b5a', 'lsls', 'r7, r0, #5'], ['0x454b5c', 'str', 'r0, [r5, #0x60]'], ['0x454b5e', 'lsls', 'r0, r7, #3'], ['0x454b60', 'push', '{r4, r5, r7, lr}'], ['0x454b62', 'mov', 'r4, r0'], ['0x454b64', 'add', 'r7, sp, #0'], ['0x454b66', 'mov', 'r0, r1'], ['0x454b68', 'bl', '#0x452a20'], ['0x454b6c', 'cmp', 'r0, #0'], ['0x454b6e', 'beq', '#0x454b9a'], ['0x454b70', 'movs', 'r3, #0x10'], ['0x454b72', 'str', 'r3, [r4, #0x10]'], ['0x454b74', 'ldr', 'r3, [r4, #8]'], ['0x454b76', 'cmp', 'r3, #1'], ['0x454b78', 'bne', '#0x454b88'], ['0x454b7a', 'movs', 'r0, #0x2d'], ['0x454b7c', 'bl', '#0x44faa8']]]}
- {'site': '0x454b8e', 'target': '0x44faa8', 'contexts': [[['0x454b6e', 'beq', '#0x454b9a'], ['0x454b70', 'movs', 'r3, #0x10'], ['0x454b72', 'str', 'r3, [r4, #0x10]'], ['0x454b74', 'ldr', 'r3, [r4, #8]'], ['0x454b76', 'cmp', 'r3, #1'], ['0x454b78', 'bne', '#0x454b88'], ['0x454b7a', 'movs', 'r0, #0x2d'], ['0x454b7c', 'bl', '#0x44faa8'], ['0x454b80', 'pop.w', '{r4, r5, r7, lr}'], ['0x454b84', 'b.w', '#0x4546fc'], ['0x454b88', 'cmp', 'r3, #2'], ['0x454b8a', 'bne', '#0x454bae'], ['0x454b8c', 'movs', 'r0, #0x2e'], ['0x454b8e', 'bl', '#0x44faa8']], [['0x454b6c', 'cmp', 'r0, #0'], ['0x454b6e', 'beq', '#0x454b9a'], ['0x454b70', 'movs', 'r3, #0x10'], ['0x454b72', 'str', 'r3, [r4, #0x10]'], ['0x454b74', 'ldr', 'r3, [r4, #8]'], ['0x454b76', 'cmp', 'r3, #1'], ['0x454b78', 'bne', '#0x454b88'], ['0x454b7a', 'movs', 'r0, #0x2d'], ['0x454b7c', 'bl', '#0x44faa8'], ['0x454b80', 'pop.w', '{r4, r5, r7, lr}'], ['0x454b84', 'b.w', '#0x4546fc'], ['0x454b88', 'cmp', 'r3, #2'], ['0x454b8a', 'bne', '#0x454bae'], ['0x454b8c', 'movs', 'r0, #0x2e'], ['0x454b8e', 'bl', '#0x44faa8']]]}
- {'site': '0x454d0e', 'target': '0x4505c2', 'contexts': [[['0x454cee', 'sub', 'sp, #0x14'], ['0x454cf0', 'ldr', 'r4, [pc, #0x70]'], ['0x454cf2', 'movs', 'r3, #0x17'], ['0x454cf4', 'add', 'r7, sp, #0'], ['0x454cf6', 'ldr', 'r0, [r4]'], ['0x454cf8', 'str', 'r3, [r0, #0x10]'], ['0x454cfa', 'adds', 'r0, #0x84'], ['0x454cfc', 'bl', '#0x4500bc'], ['0x454d00', 'ldr', 'r0, [r4]'], ['0x454d02', 'adds', 'r0, #0x18'], ['0x454d04', 'bl', '#0x4505a0'], ['0x454d08', 'str', 'r0, [r7, #0xc]'], ['0x454d0a', 'ldr', 'r0, [r4]'], ['0x454d0c', 'adds', 'r0, #0x18'], ['0x454d0e', 'bl', '#0x4505c2']], [['0x454cec', 'push', '{r4, r7, lr}'], ['0x454cee', 'sub', 'sp, #0x14'], ['0x454cf0', 'ldr', 'r4, [pc, #0x70]'], ['0x454cf2', 'movs', 'r3, #0x17'], ['0x454cf4', 'add', 'r7, sp, #0'], ['0x454cf6', 'ldr', 'r0, [r4]'], ['0x454cf8', 'str', 'r3, [r0, #0x10]'], ['0x454cfa', 'adds', 'r0, #0x84'], ['0x454cfc', 'bl', '#0x4500bc'], ['0x454d00', 'ldr', 'r0, [r4]'], ['0x454d02', 'adds', 'r0, #0x18'], ['0x454d04', 'bl', '#0x4505a0'], ['0x454d08', 'str', 'r0, [r7, #0xc]'], ['0x454d0a', 'ldr', 'r0, [r4]'], ['0x454d0c', 'adds', 'r0, #0x18'], ['0x454d0e', 'bl', '#0x4505c2']]]}
- {'site': '0x454d1a', 'target': '0x44fe6e', 'contexts': [[['0x454cfa', 'adds', 'r0, #0x84'], ['0x454cfc', 'bl', '#0x4500bc'], ['0x454d00', 'ldr', 'r0, [r4]'], ['0x454d02', 'adds', 'r0, #0x18'], ['0x454d04', 'bl', '#0x4505a0'], ['0x454d08', 'str', 'r0, [r7, #0xc]'], ['0x454d0a', 'ldr', 'r0, [r4]'], ['0x454d0c', 'adds', 'r0, #0x18'], ['0x454d0e', 'bl', '#0x4505c2'], ['0x454d12', 'str', 'r0, [r7, #8]'], ['0x454d14', 'b', '#0x454d4a'], ['0x454d16', 'add.w', 'r0, r7, #0xc'], ['0x454d1a', 'bl', '#0x44fe6e']], [['0x454cf8', 'str', 'r3, [r0, #0x10]'], ['0x454cfa', 'adds', 'r0, #0x84'], ['0x454cfc', 'bl', '#0x4500bc'], ['0x454d00', 'ldr', 'r0, [r4]'], ['0x454d02', 'adds', 'r0, #0x18'], ['0x454d04', 'bl', '#0x4505a0'], ['0x454d08', 'str', 'r0, [r7, #0xc]'], ['0x454d0a', 'ldr', 'r0, [r4]'], ['0x454d0c', 'adds', 'r0, #0x18'], ['0x454d0e', 'bl', '#0x4505c2'], ['0x454d12', 'str', 'r0, [r7, #8]'], ['0x454d14', 'b', '#0x454d4a'], ['0x454d16', 'add.w', 'r0, r7, #0xc'], ['0x454d1a', 'bl', '#0x44fe6e']]]}
- {'site': '0x454d52', 'target': '0x44fe5e', 'contexts': [[['0x454d32', 'vmlal.u8', 'q11, d4, d19'], ['0x454d36', 'ldr', 'r0, [r7, #4]'], ['0x454d38', 'ldr.w', 'r1, [r3, #0xa8]'], ['0x454d3c', 'bl', '#0x45fc64'], ['0x454d40', 'add.w', 'r0, r7, #0xc'], ['0x454d44', 'movs', 'r1, #0'], ['0x454d46', 'bl', '#0x44fe78'], ['0x454d4a', 'add.w', 'r0, r7, #0xc'], ['0x454d4e', 'add.w', 'r1, r7, #8'], ['0x454d52', 'bl', '#0x44fe5e']], [['0x454d30', 'bl', '#0x454cbc'], ['0x454d34', 'ldr', 'r3, [r4]'], ['0x454d36', 'ldr', 'r0, [r7, #4]'], ['0x454d38', 'ldr.w', 'r1, [r3, #0xa8]'], ['0x454d3c', 'bl', '#0x45fc64'], ['0x454d40', 'add.w', 'r0, r7, #0xc'], ['0x454d44', 'movs', 'r1, #0'], ['0x454d46', 'bl', '#0x44fe78'], ['0x454d4a', 'add.w', 'r0, r7, #0xc'], ['0x454d4e', 'add.w', 'r1, r7, #8'], ['0x454d52', 'bl', '#0x44fe5e']]]}
- {'site': '0x454d86', 'target': '0x44faa8', 'contexts': [[['0x454d66', 'lsls', 'r7, r0, #5'], ['0x454d68', 'push', '{r4, r5, r7, lr}'], ['0x454d6a', 'mov', 'r4, r0'], ['0x454d6c', 'add', 'r7, sp, #0'], ['0x454d6e', 'mov', 'r0, r1'], ['0x454d70', 'bl', '#0x452bf0'], ['0x454d74', 'cmp', 'r0, #0'], ['0x454d76', 'beq', '#0x454da4'], ['0x454d78', 'movs', 'r3, #0'], ['0x454d7a', 'str.w', 'r3, [r4, #0xa4]'], ['0x454d7e', 'ldr', 'r3, [r4, #8]'], ['0x454d80', 'cmp', 'r3, #3'], ['0x454d82', 'bne', '#0x454d92'], ['0x454d84', 'movs', 'r0, #0x46'], ['0x454d86', 'bl', '#0x44faa8']], [['0x454d64', 'str', 'r0, [r0, #0x24]'], ['0x454d66', 'lsls', 'r7, r0, #5'], ['0x454d68', 'push', '{r4, r5, r7, lr}'], ['0x454d6a', 'mov', 'r4, r0'], ['0x454d6c', 'add', 'r7, sp, #0'], ['0x454d6e', 'mov', 'r0, r1'], ['0x454d70', 'bl', '#0x452bf0'], ['0x454d74', 'cmp', 'r0, #0'], ['0x454d76', 'beq', '#0x454da4'], ['0x454d78', 'movs', 'r3, #0'], ['0x454d7a', 'str.w', 'r3, [r4, #0xa4]'], ['0x454d7e', 'ldr', 'r3, [r4, #8]'], ['0x454d80', 'cmp', 'r3, #3'], ['0x454d82', 'bne', '#0x454d92'], ['0x454d84', 'movs', 'r0, #0x46'], ['0x454d86', 'bl', '#0x44faa8']]]}
- {'site': '0x454d98', 'target': '0x44faa8', 'contexts': [[['0x454d78', 'movs', 'r3, #0'], ['0x454d7a', 'str.w', 'r3, [r4, #0xa4]'], ['0x454d7e', 'ldr', 'r3, [r4, #8]'], ['0x454d80', 'cmp', 'r3, #3'], ['0x454d82', 'bne', '#0x454d92'], ['0x454d84', 'movs', 'r0, #0x46'], ['0x454d86', 'bl', '#0x44faa8'], ['0x454d8a', 'pop.w', '{r4, r5, r7, lr}'], ['0x454d8e', 'b.w', '#0x44fdbc'], ['0x454d92', 'cmp', 'r3, #4'], ['0x454d94', 'bne', '#0x454db8'], ['0x454d96', 'movs', 'r0, #0x47'], ['0x454d98', 'bl', '#0x44faa8']], [['0x454d76', 'beq', '#0x454da4'], ['0x454d78', 'movs', 'r3, #0'], ['0x454d7a', 'str.w', 'r3, [r4, #0xa4]'], ['0x454d7e', 'ldr', 'r3, [r4, #8]'], ['0x454d80', 'cmp', 'r3, #3'], ['0x454d82', 'bne', '#0x454d92'], ['0x454d84', 'movs', 'r0, #0x46'], ['0x454d86', 'bl', '#0x44faa8'], ['0x454d8a', 'pop.w', '{r4, r5, r7, lr}'], ['0x454d8e', 'b.w', '#0x44fdbc'], ['0x454d92', 'cmp', 'r3, #4'], ['0x454d94', 'bne', '#0x454db8'], ['0x454d96', 'movs', 'r0, #0x47'], ['0x454d98', 'bl', '#0x44faa8']]]}
- {'site': '0x454de8', 'target': '0x4505c2', 'contexts': [[['0x454dc8', 'ldr', 'r3, [r3, #8]'], ['0x454dca', 'cbnz', 'r3, #0x454dd0'], ['0x454dcc', 'bl', '#0x44fd18'], ['0x454dd0', 'ldr', 'r0, [r5]'], ['0x454dd2', 'movs', 'r3, #4'], ['0x454dd4', 'str', 'r3, [r0, #8]'], ['0x454dd6', 'str', 'r3, [r0, #0xc]'], ['0x454dd8', 'cbnz', 'r4, #0x454e14'], ['0x454dda', 'adds', 'r0, #0x18'], ['0x454ddc', 'bl', '#0x4505a0'], ['0x454de0', 'ldr', 'r3, [pc, #0x44]'], ['0x454de2', 'str', 'r0, [r7, #4]'], ['0x454de4', 'ldr', 'r0, [r3]'], ['0x454de6', 'adds', 'r0, #0x18'], ['0x454de8', 'bl', '#0x4505c2']], [['0x454dc6', 'ldr', 'r3, [r5]'], ['0x454dc8', 'ldr', 'r3, [r3, #8]'], ['0x454dca', 'cbnz', 'r3, #0x454dd0'], ['0x454dcc', 'bl', '#0x44fd18'], ['0x454dd0', 'ldr', 'r0, [r5]'], ['0x454dd2', 'movs', 'r3, #4'], ['0x454dd4', 'str', 'r3, [r0, #8]'], ['0x454dd6', 'str', 'r3, [r0, #0xc]'], ['0x454dd8', 'cbnz', 'r4, #0x454e14'], ['0x454dda', 'adds', 'r0, #0x18'], ['0x454ddc', 'bl', '#0x4505a0'], ['0x454de0', 'ldr', 'r3, [pc, #0x44]'], ['0x454de2', 'str', 'r0, [r7, #4]'], ['0x454de4', 'ldr', 'r0, [r3]'], ['0x454de6', 'adds', 'r0, #0x18'], ['0x454de8', 'bl', '#0x4505c2']]]}
- {'site': '0x454df2', 'target': '0x44fe6e', 'contexts': [[['0x454dd2', 'movs', 'r3, #4'], ['0x454dd4', 'str', 'r3, [r0, #8]'], ['0x454dd6', 'str', 'r3, [r0, #0xc]'], ['0x454dd8', 'cbnz', 'r4, #0x454e14'], ['0x454dda', 'adds', 'r0, #0x18'], ['0x454ddc', 'bl', '#0x4505a0'], ['0x454de0', 'ldr', 'r3, [pc, #0x44]'], ['0x454de2', 'str', 'r0, [r7, #4]'], ['0x454de4', 'ldr', 'r0, [r3]'], ['0x454de6', 'adds', 'r0, #0x18'], ['0x454de8', 'bl', '#0x4505c2'], ['0x454dec', 'str', 'r0, [r7]'], ['0x454dee', 'b', '#0x454e00'], ['0x454df0', 'adds', 'r0, r7, #4'], ['0x454df2', 'bl', '#0x44fe6e']], [['0x454dd0', 'ldr', 'r0, [r5]'], ['0x454dd2', 'movs', 'r3, #4'], ['0x454dd4', 'str', 'r3, [r0, #8]'], ['0x454dd6', 'str', 'r3, [r0, #0xc]'], ['0x454dd8', 'cbnz', 'r4, #0x454e14'], ['0x454dda', 'adds', 'r0, #0x18'], ['0x454ddc', 'bl', '#0x4505a0'], ['0x454de0', 'ldr', 'r3, [pc, #0x44]'], ['0x454de2', 'str', 'r0, [r7, #4]'], ['0x454de4', 'ldr', 'r0, [r3]'], ['0x454de6', 'adds', 'r0, #0x18'], ['0x454de8', 'bl', '#0x4505c2'], ['0x454dec', 'str', 'r0, [r7]'], ['0x454dee', 'b', '#0x454e00'], ['0x454df0', 'adds', 'r0, r7, #4'], ['0x454df2', 'bl', '#0x44fe6e']]]}
- {'site': '0x454e04', 'target': '0x44fe5e', 'contexts': [[['0x454de4', 'ldr', 'r0, [r3]'], ['0x454de6', 'adds', 'r0, #0x18'], ['0x454de8', 'bl', '#0x4505c2'], ['0x454dec', 'str', 'r0, [r7]'], ['0x454dee', 'b', '#0x454e00'], ['0x454df0', 'adds', 'r0, r7, #4'], ['0x454df2', 'bl', '#0x44fe6e'], ['0x454df6', 'ldr', 'r1, [r0]'], ['0x454df8', 'cbnz', 'r1, #0x454e0e'], ['0x454dfa', 'adds', 'r0, r7, #4'], ['0x454dfc', 'bl', '#0x44fe78'], ['0x454e00', 'adds', 'r0, r7, #4'], ['0x454e02', 'mov', 'r1, r7'], ['0x454e04', 'bl', '#0x44fe5e']], [['0x454de2', 'str', 'r0, [r7, #4]'], ['0x454de4', 'ldr', 'r0, [r3]'], ['0x454de6', 'adds', 'r0, #0x18'], ['0x454de8', 'bl', '#0x4505c2'], ['0x454dec', 'str', 'r0, [r7]'], ['0x454dee', 'b', '#0x454e00'], ['0x454df0', 'adds', 'r0, r7, #4'], ['0x454df2', 'bl', '#0x44fe6e'], ['0x454df6', 'ldr', 'r1, [r0]'], ['0x454df8', 'cbnz', 'r1, #0x454e0e'], ['0x454dfa', 'adds', 'r0, r7, #4'], ['0x454dfc', 'bl', '#0x44fe78'], ['0x454e00', 'adds', 'r0, r7, #4'], ['0x454e02', 'mov', 'r1, r7'], ['0x454e04', 'bl', '#0x44fe5e']]]}
- {'site': '0x454e16', 'target': '0x44faa8', 'contexts': [[['0x454df6', 'ldr', 'r1, [r0]'], ['0x454df8', 'cbnz', 'r1, #0x454e0e'], ['0x454dfa', 'adds', 'r0, r7, #4'], ['0x454dfc', 'bl', '#0x44fe78'], ['0x454e00', 'adds', 'r0, r7, #4'], ['0x454e02', 'mov', 'r1, r7'], ['0x454e04', 'bl', '#0x44fe5e'], ['0x454e08', 'cmp', 'r0, #0'], ['0x454e0a', 'bne', '#0x454df0'], ['0x454e0c', 'b', '#0x454e1c'], ['0x454e0e', 'bl', '#0x454cec'], ['0x454e12', 'b', '#0x454e20'], ['0x454e14', 'movs', 'r0, #0x41'], ['0x454e16', 'bl', '#0x44faa8']], []]}
- {'site': '0x454e3a', 'target': '0x44faa8', 'contexts': [[['0x454e1a', 'b', '#0x454e20'], ['0x454e1c', 'bl', '#0x44fd6c'], ['0x454e20', 'add.w', 'r7, r7, #8'], ['0x454e24', 'mov', 'sp, r7'], ['0x454e26', 'pop', '{r4, r5, r7, pc}'], ['0x454e28', 'str', 'r0, [r0, #0x24]'], ['0x454e2a', 'lsls', 'r7, r0, #5'], ['0x454e2c', 'push', '{r4, r5, r6, r7, lr}'], ['0x454e2e', 'sub', 'sp, #0xc'], ['0x454e30', 'ldr', 'r4, [pc, #0xac]'], ['0x454e32', 'mov', 'r6, r0'], ['0x454e34', 'add', 'r7, sp, #8'], ['0x454e36', 'movs', 'r0, #0x3d'], ['0x454e38', 'mov', 'r5, r4'], ['0x454e3a', 'bl', '#0x44faa8']], [['0x454e18', 'cdp2', 'p0, #4, c14, c7, c1, #0'], ['0x454e1c', 'bl', '#0x44fd6c'], ['0x454e20', 'add.w', 'r7, r7, #8'], ['0x454e24', 'mov', 'sp, r7'], ['0x454e26', 'pop', '{r4, r5, r7, pc}'], ['0x454e28', 'str', 'r0, [r0, #0x24]'], ['0x454e2a', 'lsls', 'r7, r0, #5'], ['0x454e2c', 'push', '{r4, r5, r6, r7, lr}'], ['0x454e2e', 'sub', 'sp, #0xc'], ['0x454e30', 'ldr', 'r4, [pc, #0xac]'], ['0x454e32', 'mov', 'r6, r0'], ['0x454e34', 'add', 'r7, sp, #8'], ['0x454e36', 'movs', 'r0, #0x3d'], ['0x454e38', 'mov', 'r5, r4'], ['0x454e3a', 'bl', '#0x44faa8']]]}
- {'site': '0x454f0e', 'target': '0x4505c2', 'contexts': [[['0x454eee', 'sub', 'sp, #0x14'], ['0x454ef0', 'ldr', 'r4, [pc, #0x70]'], ['0x454ef2', 'movs', 'r3, #0x15'], ['0x454ef4', 'add', 'r7, sp, #0'], ['0x454ef6', 'ldr', 'r0, [r4]'], ['0x454ef8', 'str', 'r3, [r0, #0x10]'], ['0x454efa', 'adds', 'r0, #0x84'], ['0x454efc', 'bl', '#0x4500bc'], ['0x454f00', 'ldr', 'r0, [r4]'], ['0x454f02', 'adds', 'r0, #0x18'], ['0x454f04', 'bl', '#0x4505a0'], ['0x454f08', 'str', 'r0, [r7, #0xc]'], ['0x454f0a', 'ldr', 'r0, [r4]'], ['0x454f0c', 'adds', 'r0, #0x18'], ['0x454f0e', 'bl', '#0x4505c2']], [['0x454eec', 'push', '{r4, r7, lr}'], ['0x454eee', 'sub', 'sp, #0x14'], ['0x454ef0', 'ldr', 'r4, [pc, #0x70]'], ['0x454ef2', 'movs', 'r3, #0x15'], ['0x454ef4', 'add', 'r7, sp, #0'], ['0x454ef6', 'ldr', 'r0, [r4]'], ['0x454ef8', 'str', 'r3, [r0, #0x10]'], ['0x454efa', 'adds', 'r0, #0x84'], ['0x454efc', 'bl', '#0x4500bc'], ['0x454f00', 'ldr', 'r0, [r4]'], ['0x454f02', 'adds', 'r0, #0x18'], ['0x454f04', 'bl', '#0x4505a0'], ['0x454f08', 'str', 'r0, [r7, #0xc]'], ['0x454f0a', 'ldr', 'r0, [r4]'], ['0x454f0c', 'adds', 'r0, #0x18'], ['0x454f0e', 'bl', '#0x4505c2']]]}
- {'site': '0x454f1a', 'target': '0x44fe6e', 'contexts': [[['0x454efa', 'adds', 'r0, #0x84'], ['0x454efc', 'bl', '#0x4500bc'], ['0x454f00', 'ldr', 'r0, [r4]'], ['0x454f02', 'adds', 'r0, #0x18'], ['0x454f04', 'bl', '#0x4505a0'], ['0x454f08', 'str', 'r0, [r7, #0xc]'], ['0x454f0a', 'ldr', 'r0, [r4]'], ['0x454f0c', 'adds', 'r0, #0x18'], ['0x454f0e', 'bl', '#0x4505c2'], ['0x454f12', 'str', 'r0, [r7, #8]'], ['0x454f14', 'b', '#0x454f4a'], ['0x454f16', 'add.w', 'r0, r7, #0xc'], ['0x454f1a', 'bl', '#0x44fe6e']], [['0x454ef8', 'str', 'r3, [r0, #0x10]'], ['0x454efa', 'adds', 'r0, #0x84'], ['0x454efc', 'bl', '#0x4500bc'], ['0x454f00', 'ldr', 'r0, [r4]'], ['0x454f02', 'adds', 'r0, #0x18'], ['0x454f04', 'bl', '#0x4505a0'], ['0x454f08', 'str', 'r0, [r7, #0xc]'], ['0x454f0a', 'ldr', 'r0, [r4]'], ['0x454f0c', 'adds', 'r0, #0x18'], ['0x454f0e', 'bl', '#0x4505c2'], ['0x454f12', 'str', 'r0, [r7, #8]'], ['0x454f14', 'b', '#0x454f4a'], ['0x454f16', 'add.w', 'r0, r7, #0xc'], ['0x454f1a', 'bl', '#0x44fe6e']]]}
- {'site': '0x454f52', 'target': '0x44fe5e', 'contexts': [[['0x454f32', 'cdp2', 'p8, #0xc, c6, c4, c3, #1'], ['0x454f36', 'ldr', 'r0, [r7, #4]'], ['0x454f38', 'ldr.w', 'r1, [r3, #0xa4]'], ['0x454f3c', 'bl', '#0x45fcb8'], ['0x454f40', 'add.w', 'r0, r7, #0xc'], ['0x454f44', 'movs', 'r1, #0'], ['0x454f46', 'bl', '#0x44fe78'], ['0x454f4a', 'add.w', 'r0, r7, #0xc'], ['0x454f4e', 'add.w', 'r1, r7, #8'], ['0x454f52', 'bl', '#0x44fe5e']], [['0x454f30', 'bl', '#0x454cbc'], ['0x454f34', 'ldr', 'r3, [r4]'], ['0x454f36', 'ldr', 'r0, [r7, #4]'], ['0x454f38', 'ldr.w', 'r1, [r3, #0xa4]'], ['0x454f3c', 'bl', '#0x45fcb8'], ['0x454f40', 'add.w', 'r0, r7, #0xc'], ['0x454f44', 'movs', 'r1, #0'], ['0x454f46', 'bl', '#0x44fe78'], ['0x454f4a', 'add.w', 'r0, r7, #0xc'], ['0x454f4e', 'add.w', 'r1, r7, #8'], ['0x454f52', 'bl', '#0x44fe5e']]]}
- {'site': '0x454f86', 'target': '0x44faa8', 'contexts': [[['0x454f66', 'lsls', 'r7, r0, #5'], ['0x454f68', 'push', '{r4, r5, r7, lr}'], ['0x454f6a', 'mov', 'r4, r0'], ['0x454f6c', 'add', 'r7, sp, #0'], ['0x454f6e', 'mov', 'r0, r1'], ['0x454f70', 'bl', '#0x452bf0'], ['0x454f74', 'cmp', 'r0, #0'], ['0x454f76', 'beq', '#0x454fa4'], ['0x454f78', 'movs', 'r3, #0'], ['0x454f7a', 'str.w', 'r3, [r4, #0xa8]'], ['0x454f7e', 'ldr', 'r3, [r4, #8]'], ['0x454f80', 'cmp', 'r3, #4'], ['0x454f82', 'bne', '#0x454f92'], ['0x454f84', 'movs', 'r0, #0x49'], ['0x454f86', 'bl', '#0x44faa8']], [['0x454f64', 'str', 'r0, [r0, #0x24]'], ['0x454f66', 'lsls', 'r7, r0, #5'], ['0x454f68', 'push', '{r4, r5, r7, lr}'], ['0x454f6a', 'mov', 'r4, r0'], ['0x454f6c', 'add', 'r7, sp, #0'], ['0x454f6e', 'mov', 'r0, r1'], ['0x454f70', 'bl', '#0x452bf0'], ['0x454f74', 'cmp', 'r0, #0'], ['0x454f76', 'beq', '#0x454fa4'], ['0x454f78', 'movs', 'r3, #0'], ['0x454f7a', 'str.w', 'r3, [r4, #0xa8]'], ['0x454f7e', 'ldr', 'r3, [r4, #8]'], ['0x454f80', 'cmp', 'r3, #4'], ['0x454f82', 'bne', '#0x454f92'], ['0x454f84', 'movs', 'r0, #0x49'], ['0x454f86', 'bl', '#0x44faa8']]]}
- {'site': '0x454f98', 'target': '0x44faa8', 'contexts': [[['0x454f78', 'movs', 'r3, #0'], ['0x454f7a', 'str.w', 'r3, [r4, #0xa8]'], ['0x454f7e', 'ldr', 'r3, [r4, #8]'], ['0x454f80', 'cmp', 'r3, #4'], ['0x454f82', 'bne', '#0x454f92'], ['0x454f84', 'movs', 'r0, #0x49'], ['0x454f86', 'bl', '#0x44faa8'], ['0x454f8a', 'pop.w', '{r4, r5, r7, lr}'], ['0x454f8e', 'b.w', '#0x44fd6c'], ['0x454f92', 'cmp', 'r3, #3'], ['0x454f94', 'bne', '#0x454fb8'], ['0x454f96', 'movs', 'r0, #0x4a'], ['0x454f98', 'bl', '#0x44faa8']], [['0x454f76', 'beq', '#0x454fa4'], ['0x454f78', 'movs', 'r3, #0'], ['0x454f7a', 'str.w', 'r3, [r4, #0xa8]'], ['0x454f7e', 'ldr', 'r3, [r4, #8]'], ['0x454f80', 'cmp', 'r3, #4'], ['0x454f82', 'bne', '#0x454f92'], ['0x454f84', 'movs', 'r0, #0x49'], ['0x454f86', 'bl', '#0x44faa8'], ['0x454f8a', 'pop.w', '{r4, r5, r7, lr}'], ['0x454f8e', 'b.w', '#0x44fd6c'], ['0x454f92', 'cmp', 'r3, #3'], ['0x454f94', 'bne', '#0x454fb8'], ['0x454f96', 'movs', 'r0, #0x4a'], ['0x454f98', 'bl', '#0x44faa8']]]}
- {'site': '0x455268', 'target': '0x4505c2', 'contexts': [[['0x455248', 'ldr', 'r3, [r3, #8]'], ['0x45524a', 'cbnz', 'r3, #0x455250'], ['0x45524c', 'bl', '#0x44fd18'], ['0x455250', 'ldr', 'r0, [r5]'], ['0x455252', 'movs', 'r3, #3'], ['0x455254', 'str', 'r3, [r0, #8]'], ['0x455256', 'str', 'r3, [r0, #0xc]'], ['0x455258', 'cbnz', 'r4, #0x455294'], ['0x45525a', 'adds', 'r0, #0x18'], ['0x45525c', 'bl', '#0x4505a0'], ['0x455260', 'ldr', 'r3, [pc, #0x44]'], ['0x455262', 'str', 'r0, [r7, #4]'], ['0x455264', 'ldr', 'r0, [r3]'], ['0x455266', 'adds', 'r0, #0x18'], ['0x455268', 'bl', '#0x4505c2']], [['0x455246', 'ldr', 'r3, [r5]'], ['0x455248', 'ldr', 'r3, [r3, #8]'], ['0x45524a', 'cbnz', 'r3, #0x455250'], ['0x45524c', 'bl', '#0x44fd18'], ['0x455250', 'ldr', 'r0, [r5]'], ['0x455252', 'movs', 'r3, #3'], ['0x455254', 'str', 'r3, [r0, #8]'], ['0x455256', 'str', 'r3, [r0, #0xc]'], ['0x455258', 'cbnz', 'r4, #0x455294'], ['0x45525a', 'adds', 'r0, #0x18'], ['0x45525c', 'bl', '#0x4505a0'], ['0x455260', 'ldr', 'r3, [pc, #0x44]'], ['0x455262', 'str', 'r0, [r7, #4]'], ['0x455264', 'ldr', 'r0, [r3]'], ['0x455266', 'adds', 'r0, #0x18'], ['0x455268', 'bl', '#0x4505c2']]]}
- {'site': '0x455272', 'target': '0x44fe6e', 'contexts': [[['0x455252', 'movs', 'r3, #3'], ['0x455254', 'str', 'r3, [r0, #8]'], ['0x455256', 'str', 'r3, [r0, #0xc]'], ['0x455258', 'cbnz', 'r4, #0x455294'], ['0x45525a', 'adds', 'r0, #0x18'], ['0x45525c', 'bl', '#0x4505a0'], ['0x455260', 'ldr', 'r3, [pc, #0x44]'], ['0x455262', 'str', 'r0, [r7, #4]'], ['0x455264', 'ldr', 'r0, [r3]'], ['0x455266', 'adds', 'r0, #0x18'], ['0x455268', 'bl', '#0x4505c2'], ['0x45526c', 'str', 'r0, [r7]'], ['0x45526e', 'b', '#0x455280'], ['0x455270', 'adds', 'r0, r7, #4'], ['0x455272', 'bl', '#0x44fe6e']], [['0x455250', 'ldr', 'r0, [r5]'], ['0x455252', 'movs', 'r3, #3'], ['0x455254', 'str', 'r3, [r0, #8]'], ['0x455256', 'str', 'r3, [r0, #0xc]'], ['0x455258', 'cbnz', 'r4, #0x455294'], ['0x45525a', 'adds', 'r0, #0x18'], ['0x45525c', 'bl', '#0x4505a0'], ['0x455260', 'ldr', 'r3, [pc, #0x44]'], ['0x455262', 'str', 'r0, [r7, #4]'], ['0x455264', 'ldr', 'r0, [r3]'], ['0x455266', 'adds', 'r0, #0x18'], ['0x455268', 'bl', '#0x4505c2'], ['0x45526c', 'str', 'r0, [r7]'], ['0x45526e', 'b', '#0x455280'], ['0x455270', 'adds', 'r0, r7, #4'], ['0x455272', 'bl', '#0x44fe6e']]]}
- {'site': '0x455284', 'target': '0x44fe5e', 'contexts': [[['0x455264', 'ldr', 'r0, [r3]'], ['0x455266', 'adds', 'r0, #0x18'], ['0x455268', 'bl', '#0x4505c2'], ['0x45526c', 'str', 'r0, [r7]'], ['0x45526e', 'b', '#0x455280'], ['0x455270', 'adds', 'r0, r7, #4'], ['0x455272', 'bl', '#0x44fe6e'], ['0x455276', 'ldr', 'r1, [r0]'], ['0x455278', 'cbnz', 'r1, #0x45528e'], ['0x45527a', 'adds', 'r0, r7, #4'], ['0x45527c', 'bl', '#0x44fe78'], ['0x455280', 'adds', 'r0, r7, #4'], ['0x455282', 'mov', 'r1, r7'], ['0x455284', 'bl', '#0x44fe5e']], [['0x455262', 'str', 'r0, [r7, #4]'], ['0x455264', 'ldr', 'r0, [r3]'], ['0x455266', 'adds', 'r0, #0x18'], ['0x455268', 'bl', '#0x4505c2'], ['0x45526c', 'str', 'r0, [r7]'], ['0x45526e', 'b', '#0x455280'], ['0x455270', 'adds', 'r0, r7, #4'], ['0x455272', 'bl', '#0x44fe6e'], ['0x455276', 'ldr', 'r1, [r0]'], ['0x455278', 'cbnz', 'r1, #0x45528e'], ['0x45527a', 'adds', 'r0, r7, #4'], ['0x45527c', 'bl', '#0x44fe78'], ['0x455280', 'adds', 'r0, r7, #4'], ['0x455282', 'mov', 'r1, r7'], ['0x455284', 'bl', '#0x44fe5e']]]}
- {'site': '0x455296', 'target': '0x44faa8', 'contexts': [[['0x455276', 'ldr', 'r1, [r0]'], ['0x455278', 'cbnz', 'r1, #0x45528e'], ['0x45527a', 'adds', 'r0, r7, #4'], ['0x45527c', 'bl', '#0x44fe78'], ['0x455280', 'adds', 'r0, r7, #4'], ['0x455282', 'mov', 'r1, r7'], ['0x455284', 'bl', '#0x44fe5e'], ['0x455288', 'cmp', 'r0, #0'], ['0x45528a', 'bne', '#0x455270'], ['0x45528c', 'b', '#0x45529c'], ['0x45528e', 'bl', '#0x454eec'], ['0x455292', 'b', '#0x4552a0'], ['0x455294', 'movs', 'r0, #0x3c'], ['0x455296', 'bl', '#0x44faa8']], [['0x455274', 'ldc2l', 'p8, c6, [ip, #4]!'], ['0x455278', 'cbnz', 'r1, #0x45528e'], ['0x45527a', 'adds', 'r0, r7, #4'], ['0x45527c', 'bl', '#0x44fe78'], ['0x455280', 'adds', 'r0, r7, #4'], ['0x455282', 'mov', 'r1, r7'], ['0x455284', 'bl', '#0x44fe5e'], ['0x455288', 'cmp', 'r0, #0'], ['0x45528a', 'bne', '#0x455270'], ['0x45528c', 'b', '#0x45529c'], ['0x45528e', 'bl', '#0x454eec'], ['0x455292', 'b', '#0x4552a0'], ['0x455294', 'movs', 'r0, #0x3c'], ['0x455296', 'bl', '#0x44faa8']]]}
- {'site': '0x4552b8', 'target': '0x44faa8', 'contexts': [[], [['0x455296', 'bl', '#0x44faa8'], ['0x45529a', 'b', '#0x4552a0'], ['0x45529c', 'bl', '#0x44fdbc'], ['0x4552a0', 'add.w', 'r7, r7, #8'], ['0x4552a4', 'mov', 'sp, r7'], ['0x4552a6', 'pop', '{r4, r5, r7, pc}'], ['0x4552a8', 'str', 'r0, [r0, #0x24]'], ['0x4552aa', 'lsls', 'r7, r0, #5'], ['0x4552ac', 'push', '{r4, r5, r6, r7, lr}'], ['0x4552ae', 'sub', 'sp, #0xc'], ['0x4552b0', 'ldr', 'r5, [pc, #0x9c]'], ['0x4552b2', 'mov', 'r6, r0'], ['0x4552b4', 'add', 'r7, sp, #8'], ['0x4552b6', 'movs', 'r0, #0x38'], ['0x4552b8', 'bl', '#0x44faa8']]]}
- {'site': '0x45e93c', 'target': '0x45e3ec', 'contexts': [[['0x45e91c', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x45e920', 'sub', 'sp, #8'], ['0x45e922', 'mov', 'r5, r0'], ['0x45e924', 'add', 'r7, sp, #8'], ['0x45e926', 'ldr', 'r4, [pc, #0xa0]'], ['0x45e928', 'cmp', 'r0, #0'], ['0x45e92a', 'beq', '#0x45e9be'], ['0x45e92c', 'movs', 'r0, #0'], ['0x45e92e', 'movs', 'r1, #0xfa'], ['0x45e930', 'mov', 'r3, r0'], ['0x45e932', 'mov', 'r2, r5'], ['0x45e934', 'str', 'r0, [sp]'], ['0x45e936', 'add.w', 'r8, r5, #-1'], ['0x45e93a', 'str', 'r0, [sp, #4]'], ['0x45e93c', 'bl', '#0x45e3ec']], [['0x45e91a', 'movs', 'r0, r0'], ['0x45e91c', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x45e920', 'sub', 'sp, #8'], ['0x45e922', 'mov', 'r5, r0'], ['0x45e924', 'add', 'r7, sp, #8'], ['0x45e926', 'ldr', 'r4, [pc, #0xa0]'], ['0x45e928', 'cmp', 'r0, #0'], ['0x45e92a', 'beq', '#0x45e9be'], ['0x45e92c', 'movs', 'r0, #0'], ['0x45e92e', 'movs', 'r1, #0xfa'], ['0x45e930', 'mov', 'r3, r0'], ['0x45e932', 'mov', 'r2, r5'], ['0x45e934', 'str', 'r0, [sp]'], ['0x45e936', 'add.w', 'r8, r5, #-1'], ['0x45e93a', 'str', 'r0, [sp, #4]'], ['0x45e93c', 'bl', '#0x45e3ec']]]}
- {'site': '0x45e9aa', 'target': '0x45e3ec', 'contexts': [[['0x45e98a', 'str', 'r3, [r0, #4]'], ['0x45e98c', 'adds', 'r0, #8'], ['0x45e98e', 'bl', '#0x45e90e'], ['0x45e992', 'ldr', 'r3, [r5]'], ['0x45e994', 'cmp', 'r4, r3'], ['0x45e996', 'blo', '#0x45e97e'], ['0x45e998', 'movs', 'r0, #1'], ['0x45e99a', 'b', '#0x45e9c2'], ['0x45e99c', 'movs', 'r0, #1'], ['0x45e99e', 'movw', 'r1, #0x10b'], ['0x45e9a2', 'mov', 'r2, r4'], ['0x45e9a4', 'mov', 'r3, r4'], ['0x45e9a6', 'str', 'r4, [sp]'], ['0x45e9a8', 'str', 'r4, [sp, #4]'], ['0x45e9aa', 'bl', '#0x45e3ec']], [['0x45e988', 'str', 'r3, [r1, r2]'], ['0x45e98a', 'str', 'r3, [r0, #4]'], ['0x45e98c', 'adds', 'r0, #8'], ['0x45e98e', 'bl', '#0x45e90e'], ['0x45e992', 'ldr', 'r3, [r5]'], ['0x45e994', 'cmp', 'r4, r3'], ['0x45e996', 'blo', '#0x45e97e'], ['0x45e998', 'movs', 'r0, #1'], ['0x45e99a', 'b', '#0x45e9c2'], ['0x45e99c', 'movs', 'r0, #1'], ['0x45e99e', 'movw', 'r1, #0x10b'], ['0x45e9a2', 'mov', 'r2, r4'], ['0x45e9a4', 'mov', 'r3, r4'], ['0x45e9a6', 'str', 'r4, [sp]'], ['0x45e9a8', 'str', 'r4, [sp, #4]'], ['0x45e9aa', 'bl', '#0x45e3ec']]]}
- {'site': '0x45ea14', 'target': '0x45e3ec', 'contexts': [[['0x45e9f4', 'bl', '#0x45e9d8'], ['0x45e9f8', 'mov', 'r0, r4'], ['0x45e9fa', 'pop', '{r3, r4, r7, pc}'], ['0x45e9fc', 'push', '{r4, r5, r7, lr}'], ['0x45e9fe', 'sub', 'sp, #8'], ['0x45ea00', 'ldr', 'r4, [pc, #0x48]'], ['0x45ea02', 'add', 'r7, sp, #8'], ['0x45ea04', 'ldr', 'r3, [r4]'], ['0x45ea06', 'cbz', 'r3, #0x45ea42'], ['0x45ea08', 'movs', 'r0, #0'], ['0x45ea0a', 'movs', 'r1, #0xec'], ['0x45ea0c', 'mov', 'r3, r0'], ['0x45ea0e', 'mov', 'r2, r0'], ['0x45ea10', 'str', 'r0, [sp]'], ['0x45ea12', 'str', 'r0, [sp, #4]'], ['0x45ea14', 'bl', '#0x45e3ec']], [['0x45e9f2', 'add', 'r7, sp, #0'], ['0x45e9f4', 'bl', '#0x45e9d8'], ['0x45e9f8', 'mov', 'r0, r4'], ['0x45e9fa', 'pop', '{r3, r4, r7, pc}'], ['0x45e9fc', 'push', '{r4, r5, r7, lr}'], ['0x45e9fe', 'sub', 'sp, #8'], ['0x45ea00', 'ldr', 'r4, [pc, #0x48]'], ['0x45ea02', 'add', 'r7, sp, #8'], ['0x45ea04', 'ldr', 'r3, [r4]'], ['0x45ea06', 'cbz', 'r3, #0x45ea42'], ['0x45ea08', 'movs', 'r0, #0'], ['0x45ea0a', 'movs', 'r1, #0xec'], ['0x45ea0c', 'mov', 'r3, r0'], ['0x45ea0e', 'mov', 'r2, r0'], ['0x45ea10', 'str', 'r0, [sp]'], ['0x45ea12', 'str', 'r0, [sp, #4]'], ['0x45ea14', 'bl', '#0x45e3ec']]]}
- {'site': '0x45ea72', 'target': '0x45e9fc', 'contexts': [[['0x45ea52', 'lsls', 'r7, r0, #5'], ['0x45ea54', 'push', '{r4, r5, r6, r7, lr}'], ['0x45ea56', 'sub', 'sp, #0x24'], ['0x45ea58', 'add', 'r7, sp, #8'], ['0x45ea5a', 'bl', '#0x45e4ec'], ['0x45ea5e', 'ldr', 'r3, [pc, #0xd4]'], ['0x45ea60', 'ldr', 'r6, [pc, #0xd4]'], ['0x45ea62', 'movs', 'r4, #0'], ['0x45ea64', 'mov', 'r1, r4'], ['0x45ea66', 'movs', 'r2, #0x14'], ['0x45ea68', 'str', 'r4, [r3]'], ['0x45ea6a', 'mov', 'r0, r7'], ['0x45ea6c', 'str', 'r4, [r7, #0x14]'], ['0x45ea6e', 'blx', '#0x19320c'], ['0x45ea72', 'bl', '#0x45e9fc']], [['0x45ea50', 'str', 'r4, [r1, #0x6c]'], ['0x45ea52', 'lsls', 'r7, r0, #5'], ['0x45ea54', 'push', '{r4, r5, r6, r7, lr}'], ['0x45ea56', 'sub', 'sp, #0x24'], ['0x45ea58', 'add', 'r7, sp, #8'], ['0x45ea5a', 'bl', '#0x45e4ec'], ['0x45ea5e', 'ldr', 'r3, [pc, #0xd4]'], ['0x45ea60', 'ldr', 'r6, [pc, #0xd4]'], ['0x45ea62', 'movs', 'r4, #0'], ['0x45ea64', 'mov', 'r1, r4'], ['0x45ea66', 'movs', 'r2, #0x14'], ['0x45ea68', 'str', 'r4, [r3]'], ['0x45ea6a', 'mov', 'r0, r7'], ['0x45ea6c', 'str', 'r4, [r7, #0x14]'], ['0x45ea6e', 'blx', '#0x19320c'], ['0x45ea72', 'bl', '#0x45e9fc']]]}
- {'site': '0x45eac0', 'target': '0x45e3ec', 'contexts': [[['0x45eaa0', 'mov', 'r0, r4'], ['0x45eaa2', 'mov', 'r1, r7'], ['0x45eaa4', 'movs', 'r2, #0x14'], ['0x45eaa6', 'blx', '#0x1964f8'], ['0x45eaaa', 'ldr', 'r0, [r6]'], ['0x45eaac', 'ldr', 'r1, [r7, #0x14]'], ['0x45eaae', 'blx', '#0x195878'], ['0x45eab2', 'mov', 'r4, r0'], ['0x45eab4', 'cbnz', 'r0, #0x45eac6'], ['0x45eab6', 'movs', 'r1, #0x5a'], ['0x45eab8', 'ldr', 'r2, [r7]'], ['0x45eaba', 'movs', 'r3, #1'], ['0x45eabc', 'str', 'r0, [sp]'], ['0x45eabe', 'str', 'r0, [sp, #4]'], ['0x45eac0', 'bl', '#0x45e3ec']], [['0x45ea9e', 'cbz', 'r4, #0x45eae2'], ['0x45eaa0', 'mov', 'r0, r4'], ['0x45eaa2', 'mov', 'r1, r7'], ['0x45eaa4', 'movs', 'r2, #0x14'], ['0x45eaa6', 'blx', '#0x1964f8'], ['0x45eaaa', 'ldr', 'r0, [r6]'], ['0x45eaac', 'ldr', 'r1, [r7, #0x14]'], ['0x45eaae', 'blx', '#0x195878'], ['0x45eab2', 'mov', 'r4, r0'], ['0x45eab4', 'cbnz', 'r0, #0x45eac6'], ['0x45eab6', 'movs', 'r1, #0x5a'], ['0x45eab8', 'ldr', 'r2, [r7]'], ['0x45eaba', 'movs', 'r3, #1'], ['0x45eabc', 'str', 'r0, [sp]'], ['0x45eabe', 'str', 'r0, [sp, #4]'], ['0x45eac0', 'bl', '#0x45e3ec']]]}
- {'site': '0x45ead2', 'target': '0x45e3ec', 'contexts': [[['0x45eab2', 'mov', 'r4, r0'], ['0x45eab4', 'cbnz', 'r0, #0x45eac6'], ['0x45eab6', 'movs', 'r1, #0x5a'], ['0x45eab8', 'ldr', 'r2, [r7]'], ['0x45eaba', 'movs', 'r3, #1'], ['0x45eabc', 'str', 'r0, [sp]'], ['0x45eabe', 'str', 'r0, [sp, #4]'], ['0x45eac0', 'bl', '#0x45e3ec'], ['0x45eac4', 'b', '#0x45eb1e'], ['0x45eac6', 'movs', 'r0, #1'], ['0x45eac8', 'movs', 'r1, #0x5f'], ['0x45eaca', 'mov', 'r2, r4'], ['0x45eacc', 'mov', 'r3, r5'], ['0x45eace', 'str', 'r5, [sp]'], ['0x45ead0', 'str', 'r5, [sp, #4]'], ['0x45ead2', 'bl', '#0x45e3ec']], [['0x45eab0', 'cdp', 'p6, #0xe, c4, c4, c4, #0'], ['0x45eab4', 'cbnz', 'r0, #0x45eac6'], ['0x45eab6', 'movs', 'r1, #0x5a'], ['0x45eab8', 'ldr', 'r2, [r7]'], ['0x45eaba', 'movs', 'r3, #1'], ['0x45eabc', 'str', 'r0, [sp]'], ['0x45eabe', 'str', 'r0, [sp, #4]'], ['0x45eac0', 'bl', '#0x45e3ec'], ['0x45eac4', 'b', '#0x45eb1e'], ['0x45eac6', 'movs', 'r0, #1'], ['0x45eac8', 'movs', 'r1, #0x5f'], ['0x45eaca', 'mov', 'r2, r4'], ['0x45eacc', 'mov', 'r3, r5'], ['0x45eace', 'str', 'r5, [sp]'], ['0x45ead0', 'str', 'r5, [sp, #4]'], ['0x45ead2', 'bl', '#0x45e3ec']]]}
- {'site': '0x45eaee', 'target': '0x45e3ec', 'contexts': [[['0x45eace', 'str', 'r5, [sp]'], ['0x45ead0', 'str', 'r5, [sp, #4]'], ['0x45ead2', 'bl', '#0x45e3ec'], ['0x45ead6', 'str', 'r4, [sp]'], ['0x45ead8', 'movs', 'r0, #1'], ['0x45eada', 'movs', 'r1, #0xa'], ['0x45eadc', 'mov', 'r2, r5'], ['0x45eade', 'ldr', 'r3, [pc, #0x60]'], ['0x45eae0', 'b', '#0x45eb1a'], ['0x45eae2', 'movs', 'r0, #1'], ['0x45eae4', 'movs', 'r1, #0x65'], ['0x45eae6', 'mov', 'r2, r4'], ['0x45eae8', 'mov', 'r3, r4'], ['0x45eaea', 'str', 'r4, [sp]'], ['0x45eaec', 'str', 'r4, [sp, #4]'], ['0x45eaee', 'bl', '#0x45e3ec']], [['0x45eacc', 'mov', 'r3, r5'], ['0x45eace', 'str', 'r5, [sp]'], ['0x45ead0', 'str', 'r5, [sp, #4]'], ['0x45ead2', 'bl', '#0x45e3ec'], ['0x45ead6', 'str', 'r4, [sp]'], ['0x45ead8', 'movs', 'r0, #1'], ['0x45eada', 'movs', 'r1, #0xa'], ['0x45eadc', 'mov', 'r2, r5'], ['0x45eade', 'ldr', 'r3, [pc, #0x60]'], ['0x45eae0', 'b', '#0x45eb1a'], ['0x45eae2', 'movs', 'r0, #1'], ['0x45eae4', 'movs', 'r1, #0x65'], ['0x45eae6', 'mov', 'r2, r4'], ['0x45eae8', 'mov', 'r3, r4'], ['0x45eaea', 'str', 'r4, [sp]'], ['0x45eaec', 'str', 'r4, [sp, #4]'], ['0x45eaee', 'bl', '#0x45e3ec']]]}
- {'site': '0x45eb0c', 'target': '0x45e3ec', 'contexts': [[['0x45eaec', 'str', 'r4, [sp, #4]'], ['0x45eaee', 'bl', '#0x45e3ec'], ['0x45eaf2', 'movs', 'r0, #1'], ['0x45eaf4', 'movs', 'r1, #0xa'], ['0x45eaf6', 'mov', 'r2, r4'], ['0x45eaf8', 'ldr', 'r3, [pc, #0x48]'], ['0x45eafa', 'blx', '#0x1911b8'], ['0x45eafe', 'b', '#0x45eb1e'], ['0x45eb00', 'movs', 'r0, #1'], ['0x45eb02', 'movs', 'r1, #0x6b'], ['0x45eb04', 'mov', 'r2, r5'], ['0x45eb06', 'mov', 'r3, r4'], ['0x45eb08', 'str', 'r4, [sp]'], ['0x45eb0a', 'str', 'r4, [sp, #4]'], ['0x45eb0c', 'bl', '#0x45e3ec']], [['0x45eaea', 'str', 'r4, [sp]'], ['0x45eaec', 'str', 'r4, [sp, #4]'], ['0x45eaee', 'bl', '#0x45e3ec'], ['0x45eaf2', 'movs', 'r0, #1'], ['0x45eaf4', 'movs', 'r1, #0xa'], ['0x45eaf6', 'mov', 'r2, r4'], ['0x45eaf8', 'ldr', 'r3, [pc, #0x48]'], ['0x45eafa', 'blx', '#0x1911b8'], ['0x45eafe', 'b', '#0x45eb1e'], ['0x45eb00', 'movs', 'r0, #1'], ['0x45eb02', 'movs', 'r1, #0x6b'], ['0x45eb04', 'mov', 'r2, r5'], ['0x45eb06', 'mov', 'r3, r4'], ['0x45eb08', 'str', 'r4, [sp]'], ['0x45eb0a', 'str', 'r4, [sp, #4]'], ['0x45eb0c', 'bl', '#0x45e3ec']]]}
- {'site': '0x45eb58', 'target': '0x45e9fc', 'contexts': [[['0x45eb38', 'adds', 'r0, r0, r6'], ['0x45eb3a', 'lsls', 'r7, r7, #4'], ['0x45eb3c', 'adds', 'r4, r0, r6'], ['0x45eb3e', 'lsls', 'r7, r7, #4'], ['0x45eb40', 'cbz', 'r6, #0x45eb8c'], ['0x45eb42', 'lsls', 'r0, r7, #3'], ['0x45eb44', 'cbz', 'r6, #0x45eba4'], ['0x45eb46', 'lsls', 'r0, r7, #3'], ['0x45eb48', 'cbz', 'r6, #0x45ebb6'], ['0x45eb4a', 'lsls', 'r0, r7, #3'], ['0x45eb4c', 'ldr', 'r3, [pc, #0x48]'], ['0x45eb4e', 'push', '{r4, r5, r7, lr}'], ['0x45eb50', 'sub', 'sp, #8'], ['0x45eb52', 'movs', 'r4, #0'], ['0x45eb54', 'add', 'r7, sp, #8'], ['0x45eb56', 'str', 'r4, [r3]'], ['0x45eb58', 'bl', '#0x45e9fc']], [['0x45eb36', 'lsls', 'r7, r0, #5'], ['0x45eb38', 'adds', 'r0, r0, r6'], ['0x45eb3a', 'lsls', 'r7, r7, #4'], ['0x45eb3c', 'adds', 'r4, r0, r6'], ['0x45eb3e', 'lsls', 'r7, r7, #4'], ['0x45eb40', 'cbz', 'r6, #0x45eb8c'], ['0x45eb42', 'lsls', 'r0, r7, #3'], ['0x45eb44', 'cbz', 'r6, #0x45eba4'], ['0x45eb46', 'lsls', 'r0, r7, #3'], ['0x45eb48', 'cbz', 'r6, #0x45ebb6'], ['0x45eb4a', 'lsls', 'r0, r7, #3'], ['0x45eb4c', 'ldr', 'r3, [pc, #0x48]'], ['0x45eb4e', 'push', '{r4, r5, r7, lr}'], ['0x45eb50', 'sub', 'sp, #8'], ['0x45eb52', 'movs', 'r4, #0'], ['0x45eb54', 'add', 'r7, sp, #8'], ['0x45eb56', 'str', 'r4, [r3]'], ['0x45eb58', 'bl', '#0x45e9fc']]]}
- {'site': '0x45eb78', 'target': '0x45e3ec', 'contexts': [[['0x45eb58', 'bl', '#0x45e9fc'], ['0x45eb5c', 'ldr', 'r3, [pc, #0x3c]'], ['0x45eb5e', 'ldr', 'r0, [r3]'], ['0x45eb60', 'ldr', 'r3, [pc, #0x3c]'], ['0x45eb62', 'ldr', 'r1, [r3]'], ['0x45eb64', 'blx', '#0x19881c'], ['0x45eb68', 'mov', 'r5, r0'], ['0x45eb6a', 'cbz', 'r0, #0x45eb8a'], ['0x45eb6c', 'movs', 'r0, #1'], ['0x45eb6e', 'movs', 'r1, #0x34'], ['0x45eb70', 'mov', 'r2, r5'], ['0x45eb72', 'mov', 'r3, r4'], ['0x45eb74', 'str', 'r4, [sp]'], ['0x45eb76', 'str', 'r4, [sp, #4]'], ['0x45eb78', 'bl', '#0x45e3ec']], [['0x45eb56', 'str', 'r4, [r3]'], ['0x45eb58', 'bl', '#0x45e9fc'], ['0x45eb5c', 'ldr', 'r3, [pc, #0x3c]'], ['0x45eb5e', 'ldr', 'r0, [r3]'], ['0x45eb60', 'ldr', 'r3, [pc, #0x3c]'], ['0x45eb62', 'ldr', 'r1, [r3]'], ['0x45eb64', 'blx', '#0x19881c'], ['0x45eb68', 'mov', 'r5, r0'], ['0x45eb6a', 'cbz', 'r0, #0x45eb8a'], ['0x45eb6c', 'movs', 'r0, #1'], ['0x45eb6e', 'movs', 'r1, #0x34'], ['0x45eb70', 'mov', 'r2, r5'], ['0x45eb72', 'mov', 'r3, r4'], ['0x45eb74', 'str', 'r4, [sp]'], ['0x45eb76', 'str', 'r4, [sp, #4]'], ['0x45eb78', 'bl', '#0x45e3ec']]]}
- {'site': '0x45ebc0', 'target': '0x45e9fc', 'contexts': [[['0x45eba0', 'str', 'r4, [r5, #0x68]'], ['0x45eba2', 'lsls', 'r7, r0, #5'], ['0x45eba4', 'cbz', 'r1, #0x45ec26'], ['0x45eba6', 'lsls', 'r0, r7, #3'], ['0x45eba8', 'str', 'r4, [r6, #0x68]'], ['0x45ebaa', 'lsls', 'r7, r0, #5'], ['0x45ebac', 'push', '{r4, r5, r7, lr}'], ['0x45ebae', 'sub', 'sp, #8'], ['0x45ebb0', 'movs', 'r1, #0'], ['0x45ebb2', 'ldr', 'r0, [pc, #0x44]'], ['0x45ebb4', 'add', 'r7, sp, #8'], ['0x45ebb6', 'blx', '#0x199360'], ['0x45ebba', 'ldr', 'r3, [pc, #0x40]'], ['0x45ebbc', 'movs', 'r4, #0'], ['0x45ebbe', 'str', 'r4, [r3]'], ['0x45ebc0', 'bl', '#0x45e9fc']], [['0x45eb9e', 'lsls', 'r7, r7, #4'], ['0x45eba0', 'str', 'r4, [r5, #0x68]'], ['0x45eba2', 'lsls', 'r7, r0, #5'], ['0x45eba4', 'cbz', 'r1, #0x45ec26'], ['0x45eba6', 'lsls', 'r0, r7, #3'], ['0x45eba8', 'str', 'r4, [r6, #0x68]'], ['0x45ebaa', 'lsls', 'r7, r0, #5'], ['0x45ebac', 'push', '{r4, r5, r7, lr}'], ['0x45ebae', 'sub', 'sp, #8'], ['0x45ebb0', 'movs', 'r1, #0'], ['0x45ebb2', 'ldr', 'r0, [pc, #0x44]'], ['0x45ebb4', 'add', 'r7, sp, #8'], ['0x45ebb6', 'blx', '#0x199360'], ['0x45ebba', 'ldr', 'r3, [pc, #0x40]'], ['0x45ebbc', 'movs', 'r4, #0'], ['0x45ebbe', 'str', 'r4, [r3]'], ['0x45ebc0', 'bl', '#0x45e9fc']]]}
- {'site': '0x45ebe2', 'target': '0x45e3ec', 'contexts': [[['0x45ebc2', 'vqrdmulh.s16', 'd4, d12, d14'], ['0x45ebc6', 'ldr', 'r1, [pc, #0x3c]'], ['0x45ebc8', 'ldr', 'r2, [pc, #0x3c]'], ['0x45ebca', 'ldr', 'r0, [r3]'], ['0x45ebcc', 'mov', 'r3, r4'], ['0x45ebce', 'blx', '#0x191494'], ['0x45ebd2', 'mov', 'r5, r0'], ['0x45ebd4', 'cbz', 'r0, #0x45ebf4'], ['0x45ebd6', 'movs', 'r0, #1'], ['0x45ebd8', 'movs', 'r1, #0x24'], ['0x45ebda', 'mov', 'r2, r5'], ['0x45ebdc', 'mov', 'r3, r4'], ['0x45ebde', 'str', 'r4, [sp]'], ['0x45ebe0', 'str', 'r4, [sp, #4]'], ['0x45ebe2', 'bl', '#0x45e3ec']], [['0x45ebc0', 'bl', '#0x45e9fc'], ['0x45ebc4', 'ldr', 'r3, [pc, #0x38]'], ['0x45ebc6', 'ldr', 'r1, [pc, #0x3c]'], ['0x45ebc8', 'ldr', 'r2, [pc, #0x3c]'], ['0x45ebca', 'ldr', 'r0, [r3]'], ['0x45ebcc', 'mov', 'r3, r4'], ['0x45ebce', 'blx', '#0x191494'], ['0x45ebd2', 'mov', 'r5, r0'], ['0x45ebd4', 'cbz', 'r0, #0x45ebf4'], ['0x45ebd6', 'movs', 'r0, #1'], ['0x45ebd8', 'movs', 'r1, #0x24'], ['0x45ebda', 'mov', 'r2, r5'], ['0x45ebdc', 'mov', 'r3, r4'], ['0x45ebde', 'str', 'r4, [sp]'], ['0x45ebe0', 'str', 'r4, [sp, #4]'], ['0x45ebe2', 'bl', '#0x45e3ec']]]}
- {'site': '0x45edea', 'target': '0x45e9fc', 'contexts': [[['0x45edca', 'lsls', 'r0, r1, #8'], ['0x45edcc', 'bl', '#0x45e54c'], ['0x45edd0', 'mov', 'r0, r4'], ['0x45edd2', 'add.w', 'r7, r7, #0x14'], ['0x45edd6', 'mov', 'sp, r7'], ['0x45edd8', 'pop', '{r4, r7, pc}'], ['0x45edda', 'movs', 'r0, r0'], ['0x45eddc', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, fp, lr}'], ['0x45ede0', 'sub', 'sp, #0x1c'], ['0x45ede2', 'mov', 'r4, r0'], ['0x45ede4', 'add', 'r7, sp, #8'], ['0x45ede6', 'bl', '#0x45e4ec'], ['0x45edea', 'bl', '#0x45e9fc']], [['0x45edc8', 'add.w', 'r2, r7, #8'], ['0x45edcc', 'bl', '#0x45e54c'], ['0x45edd0', 'mov', 'r0, r4'], ['0x45edd2', 'add.w', 'r7, r7, #0x14'], ['0x45edd6', 'mov', 'sp, r7'], ['0x45edd8', 'pop', '{r4, r7, pc}'], ['0x45edda', 'movs', 'r0, r0'], ['0x45eddc', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, fp, lr}'], ['0x45ede0', 'sub', 'sp, #0x1c'], ['0x45ede2', 'mov', 'r4, r0'], ['0x45ede4', 'add', 'r7, sp, #8'], ['0x45ede6', 'bl', '#0x45e4ec'], ['0x45edea', 'bl', '#0x45e9fc']]]}
- {'site': '0x45ee34', 'target': '0x45e3ec', 'contexts': [[['0x45ee14', 'cmp', 'r0, #0'], ['0x45ee16', 'beq.w', '#0x45ef4c'], ['0x45ee1a', 'ldr', 'r2, [r0]'], ['0x45ee1c', 'movw', 'r3, #0x1004'], ['0x45ee20', 'cmp', 'r2, r3'], ['0x45ee22', 'bne.w', '#0x45ef2a'], ['0x45ee26', 'ldrh', 'r1, [r0, #6]'], ['0x45ee28', 'ldrh', 'r3, [r0, #4]'], ['0x45ee2a', 'str', 'r1, [sp]'], ['0x45ee2c', 'ldr', 'r1, [r0, #0x14]'], ['0x45ee2e', 'movs', 'r0, #0'], ['0x45ee30', 'str', 'r1, [sp, #4]'], ['0x45ee32', 'movs', 'r1, #0x9b'], ['0x45ee34', 'bl', '#0x45e3ec']], [['0x45ee12', 'mov', 'r4, r0'], ['0x45ee14', 'cmp', 'r0, #0'], ['0x45ee16', 'beq.w', '#0x45ef4c'], ['0x45ee1a', 'ldr', 'r2, [r0]'], ['0x45ee1c', 'movw', 'r3, #0x1004'], ['0x45ee20', 'cmp', 'r2, r3'], ['0x45ee22', 'bne.w', '#0x45ef2a'], ['0x45ee26', 'ldrh', 'r1, [r0, #6]'], ['0x45ee28', 'ldrh', 'r3, [r0, #4]'], ['0x45ee2a', 'str', 'r1, [sp]'], ['0x45ee2c', 'ldr', 'r1, [r0, #0x14]'], ['0x45ee2e', 'movs', 'r0, #0'], ['0x45ee30', 'str', 'r1, [sp, #4]'], ['0x45ee32', 'movs', 'r1, #0x9b'], ['0x45ee34', 'bl', '#0x45e3ec']]]}
- {'site': '0x45ee88', 'target': '0x45e3ec', 'contexts': [[['0x45ee68', 'beq', '#0x45ee76'], ['0x45ee6a', 'cmp.w', 'r8, #1'], ['0x45ee6e', 'mov.w', 'r4, #0'], ['0x45ee72', 'bne', '#0x45eec6'], ['0x45ee74', 'b', '#0x45eea4'], ['0x45ee76', 'movs', 'r4, #1'], ['0x45ee78', 'mov', 'r0, r8'], ['0x45ee7a', 'str', 'r4, [r1, #4]'], ['0x45ee7c', 'mov', 'r3, r4'], ['0x45ee7e', 'movs', 'r1, #0xa7'], ['0x45ee80', 'str.w', 'r8, [sp]'], ['0x45ee84', 'str.w', 'r8, [sp, #4]'], ['0x45ee88', 'bl', '#0x45e3ec']], [['0x45ee66', 'lsrs', 'r0, r0, #0x1c'], ['0x45ee68', 'beq', '#0x45ee76'], ['0x45ee6a', 'cmp.w', 'r8, #1'], ['0x45ee6e', 'mov.w', 'r4, #0'], ['0x45ee72', 'bne', '#0x45eec6'], ['0x45ee74', 'b', '#0x45eea4'], ['0x45ee76', 'movs', 'r4, #1'], ['0x45ee78', 'mov', 'r0, r8'], ['0x45ee7a', 'str', 'r4, [r1, #4]'], ['0x45ee7c', 'mov', 'r3, r4'], ['0x45ee7e', 'movs', 'r1, #0xa7'], ['0x45ee80', 'str.w', 'r8, [sp]'], ['0x45ee84', 'str.w', 'r8, [sp, #4]'], ['0x45ee88', 'bl', '#0x45e3ec']]]}
- {'site': '0x45eeb0', 'target': '0x45e3ec', 'contexts': [[['0x45ee90', 'mov', 'r0, r4'], ['0x45ee92', 'movs', 'r1, #0xa'], ['0x45ee94', 'mov', 'r2, r8'], ['0x45ee96', 'ldr', 'r3, [r3, r5]'], ['0x45ee98', 'str', 'r3, [sp]'], ['0x45ee9a', 'ldr', 'r3, [pc, #0x154]'], ['0x45ee9c', 'blx', '#0x1911b8'], ['0x45eea0', 'movs', 'r4, #0'], ['0x45eea2', 'b', '#0x45eeec'], ['0x45eea4', 'movs', 'r3, #2'], ['0x45eea6', 'mov', 'r0, r4'], ['0x45eea8', 'str', 'r3, [r1, #4]'], ['0x45eeaa', 'movs', 'r1, #0xac'], ['0x45eeac', 'str', 'r4, [sp]'], ['0x45eeae', 'str', 'r4, [sp, #4]'], ['0x45eeb0', 'bl', '#0x45e3ec']], [['0x45ee8e', 'adds', 'r0, #0'], ['0x45ee90', 'mov', 'r0, r4'], ['0x45ee92', 'movs', 'r1, #0xa'], ['0x45ee94', 'mov', 'r2, r8'], ['0x45ee96', 'ldr', 'r3, [r3, r5]'], ['0x45ee98', 'str', 'r3, [sp]'], ['0x45ee9a', 'ldr', 'r3, [pc, #0x154]'], ['0x45ee9c', 'blx', '#0x1911b8'], ['0x45eea0', 'movs', 'r4, #0'], ['0x45eea2', 'b', '#0x45eeec'], ['0x45eea4', 'movs', 'r3, #2'], ['0x45eea6', 'mov', 'r0, r4'], ['0x45eea8', 'str', 'r3, [r1, #4]'], ['0x45eeaa', 'movs', 'r1, #0xac'], ['0x45eeac', 'str', 'r4, [sp]'], ['0x45eeae', 'str', 'r4, [sp, #4]'], ['0x45eeb0', 'bl', '#0x45e3ec']]]}
- {'site': '0x45eed2', 'target': '0x45e3ec', 'contexts': [[], [['0x45eeb0', 'bl', '#0x45e3ec'], ['0x45eeb4', 'ldr.w', 'r3, [sb]'], ['0x45eeb8', 'mov', 'r0, r8'], ['0x45eeba', 'movs', 'r1, #0xa'], ['0x45eebc', 'mov', 'r2, r4'], ['0x45eebe', 'ldr', 'r3, [r3, r5]'], ['0x45eec0', 'str', 'r3, [sp]'], ['0x45eec2', 'ldr', 'r3, [pc, #0x130]'], ['0x45eec4', 'b', '#0x45ee9c'], ['0x45eec6', 'str', 'r4, [r1, #4]'], ['0x45eec8', 'mov', 'r0, r4'], ['0x45eeca', 'movs', 'r1, #0xb1'], ['0x45eecc', 'mov', 'r3, r8'], ['0x45eece', 'str', 'r4, [sp]'], ['0x45eed0', 'str', 'r4, [sp, #4]'], ['0x45eed2', 'bl', '#0x45e3ec']]]}
- {'site': '0x45ef36', 'target': '0x45e3ec', 'contexts': [[['0x45ef16', 'str', 'r2, [r7, #4]'], ['0x45ef18', 'ldr', 'r3, [pc, #0xe4]'], ['0x45ef1a', 'ldr', 'r2, [r7, #4]'], ['0x45ef1c', 'ldr', 'r3, [r3]'], ['0x45ef1e', 'cmp', 'r2, r3'], ['0x45ef20', 'blo', '#0x45ee4e'], ['0x45ef22', 'mov', 'r5, fp'], ['0x45ef24', 'bl', '#0x45e65c'], ['0x45ef28', 'b', '#0x45ef68'], ['0x45ef2a', 'movs', 'r6, #0'], ['0x45ef2c', 'movs', 'r0, #1'], ['0x45ef2e', 'movs', 'r1, #0xc0'], ['0x45ef30', 'mov', 'r3, r6'], ['0x45ef32', 'str', 'r6, [sp]'], ['0x45ef34', 'str', 'r6, [sp, #4]'], ['0x45ef36', 'bl', '#0x45e3ec']], [['0x45ef14', 'adds', 'r2, #1'], ['0x45ef16', 'str', 'r2, [r7, #4]'], ['0x45ef18', 'ldr', 'r3, [pc, #0xe4]'], ['0x45ef1a', 'ldr', 'r2, [r7, #4]'], ['0x45ef1c', 'ldr', 'r3, [r3]'], ['0x45ef1e', 'cmp', 'r2, r3'], ['0x45ef20', 'blo', '#0x45ee4e'], ['0x45ef22', 'mov', 'r5, fp'], ['0x45ef24', 'bl', '#0x45e65c'], ['0x45ef28', 'b', '#0x45ef68'], ['0x45ef2a', 'movs', 'r6, #0'], ['0x45ef2c', 'movs', 'r0, #1'], ['0x45ef2e', 'movs', 'r1, #0xc0'], ['0x45ef30', 'mov', 'r3, r6'], ['0x45ef32', 'str', 'r6, [sp]'], ['0x45ef34', 'str', 'r6, [sp, #4]'], ['0x45ef36', 'bl', '#0x45e3ec']]]}
- {'site': '0x45ef58', 'target': '0x45e3ec', 'contexts': [[], [['0x45ef36', 'bl', '#0x45e3ec'], ['0x45ef3a', 'ldr', 'r3, [r4]'], ['0x45ef3c', 'movs', 'r0, #1'], ['0x45ef3e', 'movs', 'r1, #0xa'], ['0x45ef40', 'mov', 'r2, r6'], ['0x45ef42', 'str', 'r3, [sp]'], ['0x45ef44', 'ldr', 'r3, [pc, #0xbc]'], ['0x45ef46', 'blx', '#0x1911b8'], ['0x45ef4a', 'b', '#0x45ef68'], ['0x45ef4c', 'str', 'r0, [sp]'], ['0x45ef4e', 'movs', 'r1, #0xc6'], ['0x45ef50', 'str', 'r0, [sp, #4]'], ['0x45ef52', 'mov', 'r2, r4'], ['0x45ef54', 'movs', 'r0, #1'], ['0x45ef56', 'mov', 'r3, r4'], ['0x45ef58', 'bl', '#0x45e3ec']]]}
- {'site': '0x45ef90', 'target': '0x45e3ec', 'contexts': [[['0x45ef70', 'mov', 'r4, r0'], ['0x45ef72', 'cbz', 'r0, #0x45ef84'], ['0x45ef74', 'ldr', 'r1, [pc, #0x94]'], ['0x45ef76', 'mov', 'r2, r5'], ['0x45ef78', 'blx', '#0x191a80'], ['0x45ef7c', 'mov', 'r0, r4'], ['0x45ef7e', 'bl', '#0x4cc0f8'], ['0x45ef82', 'b', '#0x45efe0'], ['0x45ef84', 'str', 'r0, [sp]'], ['0x45ef86', 'movs', 'r1, #0xd3'], ['0x45ef88', 'str', 'r0, [sp, #4]'], ['0x45ef8a', 'mov', 'r2, r4'], ['0x45ef8c', 'movs', 'r0, #1'], ['0x45ef8e', 'mov', 'r3, r4'], ['0x45ef90', 'bl', '#0x45e3ec']], [['0x45ef6e', 'ldr.w', 'r4, [r6, #0x604]'], ['0x45ef72', 'cbz', 'r0, #0x45ef84'], ['0x45ef74', 'ldr', 'r1, [pc, #0x94]'], ['0x45ef76', 'mov', 'r2, r5'], ['0x45ef78', 'blx', '#0x191a80'], ['0x45ef7c', 'mov', 'r0, r4'], ['0x45ef7e', 'bl', '#0x4cc0f8'], ['0x45ef82', 'b', '#0x45efe0'], ['0x45ef84', 'str', 'r0, [sp]'], ['0x45ef86', 'movs', 'r1, #0xd3'], ['0x45ef88', 'str', 'r0, [sp, #4]'], ['0x45ef8a', 'mov', 'r2, r4'], ['0x45ef8c', 'movs', 'r0, #1'], ['0x45ef8e', 'mov', 'r3, r4'], ['0x45ef90', 'bl', '#0x45e3ec']]]}
- {'site': '0x45efb6', 'target': '0x45e3ec', 'contexts': [[['0x45ef96', 'movs', 'r1, #0xa'], ['0x45ef98', 'mov', 'r2, r4'], ['0x45ef9a', 'ldr', 'r3, [pc, #0x74]'], ['0x45ef9c', 'blx', '#0x1911b8'], ['0x45efa0', 'ldr', 'r3, [r5]'], ['0x45efa2', 'mov', 'r0, r5'], ['0x45efa4', 'ldr', 'r3, [r3, #8]'], ['0x45efa6', 'blx', 'r3'], ['0x45efa8', 'b', '#0x45efe0'], ['0x45efaa', 'movs', 'r0, #1'], ['0x45efac', 'movs', 'r1, #0xda'], ['0x45efae', 'mov', 'r2, r5'], ['0x45efb0', 'mov', 'r3, r5'], ['0x45efb2', 'str', 'r5, [sp]'], ['0x45efb4', 'str', 'r5, [sp, #4]'], ['0x45efb6', 'bl', '#0x45e3ec']], [['0x45ef94', 'movs', 'r0, #1'], ['0x45ef96', 'movs', 'r1, #0xa'], ['0x45ef98', 'mov', 'r2, r4'], ['0x45ef9a', 'ldr', 'r3, [pc, #0x74]'], ['0x45ef9c', 'blx', '#0x1911b8'], ['0x45efa0', 'ldr', 'r3, [r5]'], ['0x45efa2', 'mov', 'r0, r5'], ['0x45efa4', 'ldr', 'r3, [r3, #8]'], ['0x45efa6', 'blx', 'r3'], ['0x45efa8', 'b', '#0x45efe0'], ['0x45efaa', 'movs', 'r0, #1'], ['0x45efac', 'movs', 'r1, #0xda'], ['0x45efae', 'mov', 'r2, r5'], ['0x45efb0', 'mov', 'r3, r5'], ['0x45efb2', 'str', 'r5, [sp]'], ['0x45efb4', 'str', 'r5, [sp, #4]'], ['0x45efb6', 'bl', '#0x45e3ec']]]}
- {'site': '0x45efd0', 'target': '0x45e3ec', 'contexts': [[['0x45efb0', 'mov', 'r3, r5'], ['0x45efb2', 'str', 'r5, [sp]'], ['0x45efb4', 'str', 'r5, [sp, #4]'], ['0x45efb6', 'bl', '#0x45e3ec'], ['0x45efba', 'movs', 'r0, #1'], ['0x45efbc', 'movs', 'r1, #0xa'], ['0x45efbe', 'mov', 'r2, r5'], ['0x45efc0', 'ldr', 'r3, [pc, #0x50]'], ['0x45efc2', 'b', '#0x45efdc'], ['0x45efc4', 'movs', 'r0, #1'], ['0x45efc6', 'movs', 'r1, #0xe0'], ['0x45efc8', 'mov', 'r2, r4'], ['0x45efca', 'mov', 'r3, r4'], ['0x45efcc', 'str', 'r4, [sp]'], ['0x45efce', 'str', 'r4, [sp, #4]'], ['0x45efd0', 'bl', '#0x45e3ec']], [['0x45efae', 'mov', 'r2, r5'], ['0x45efb0', 'mov', 'r3, r5'], ['0x45efb2', 'str', 'r5, [sp]'], ['0x45efb4', 'str', 'r5, [sp, #4]'], ['0x45efb6', 'bl', '#0x45e3ec'], ['0x45efba', 'movs', 'r0, #1'], ['0x45efbc', 'movs', 'r1, #0xa'], ['0x45efbe', 'mov', 'r2, r5'], ['0x45efc0', 'ldr', 'r3, [pc, #0x50]'], ['0x45efc2', 'b', '#0x45efdc'], ['0x45efc4', 'movs', 'r0, #1'], ['0x45efc6', 'movs', 'r1, #0xe0'], ['0x45efc8', 'mov', 'r2, r4'], ['0x45efca', 'mov', 'r3, r4'], ['0x45efcc', 'str', 'r4, [sp]'], ['0x45efce', 'str', 'r4, [sp, #4]'], ['0x45efd0', 'bl', '#0x45e3ec']]]}
- {'site': '0x466466', 'target': '0x4662c0', 'contexts': [[['0x466446', 'cmp', 'r2, #0xa'], ['0x466448', 'str', 'r3, [r7, #0x28]'], ['0x46644a', 'orr.w', 'sb, r8, sb, lsl #16'], ['0x46644e', 'str.w', 'lr, [r7, #0x24]'], ['0x466452', 'orr.w', 'fp, sl, fp, lsl #16'], ['0x466456', 'ldrh', 'r2, [r5]'], ['0x466458', 'ldrh', 'r3, [r5, #2]'], ['0x46645a', 'movs', 'r5, #0'], ['0x46645c', 'mov', 'r0, r5'], ['0x46645e', 'str', 'r5, [sp]'], ['0x466460', 'str', 'r5, [sp, #4]'], ['0x466462', 'str.w', 'ip, [r7]'], ['0x466466', 'bl', '#0x4662c0']], [['0x466444', 'lsl.w', 'sl, sl, #8'], ['0x466448', 'str', 'r3, [r7, #0x28]'], ['0x46644a', 'orr.w', 'sb, r8, sb, lsl #16'], ['0x46644e', 'str.w', 'lr, [r7, #0x24]'], ['0x466452', 'orr.w', 'fp, sl, fp, lsl #16'], ['0x466456', 'ldrh', 'r2, [r5]'], ['0x466458', 'ldrh', 'r3, [r5, #2]'], ['0x46645a', 'movs', 'r5, #0'], ['0x46645c', 'mov', 'r0, r5'], ['0x46645e', 'str', 'r5, [sp]'], ['0x466460', 'str', 'r5, [sp, #4]'], ['0x466462', 'str.w', 'ip, [r7]'], ['0x466466', 'bl', '#0x4662c0']]]}
- {'site': '0x46649a', 'target': '0x4662c0', 'contexts': [[['0x46647a', 'orrs', 'r0, r0'], ['0x46647c', 'str', 'r3, [sp]'], ['0x46647e', 'sxth', 'r3, r1'], ['0x466480', 'ldr.w', 'lr, [r7, #0x1c]'], ['0x466484', 'orr.w', 'r3, r3, r2, lsl #16'], ['0x466488', 'str', 'r3, [sp, #4]'], ['0x46648a', 'ldr', 'r3, [r7, #0x20]'], ['0x46648c', 'mov', 'r0, r5'], ['0x46648e', 'mov.w', 'r1, #0x198'], ['0x466492', 'orr.w', 'r2, sb, r3'], ['0x466496', 'orr.w', 'r3, fp, lr'], ['0x46649a', 'bl', '#0x4662c0']], [['0x466478', 'orr.w', 'r3, ip, r0, lsl #16'], ['0x46647c', 'str', 'r3, [sp]'], ['0x46647e', 'sxth', 'r3, r1'], ['0x466480', 'ldr.w', 'lr, [r7, #0x1c]'], ['0x466484', 'orr.w', 'r3, r3, r2, lsl #16'], ['0x466488', 'str', 'r3, [sp, #4]'], ['0x46648a', 'ldr', 'r3, [r7, #0x20]'], ['0x46648c', 'mov', 'r0, r5'], ['0x46648e', 'mov.w', 'r1, #0x198'], ['0x466492', 'orr.w', 'r2, sb, r3'], ['0x466496', 'orr.w', 'r3, fp, lr'], ['0x46649a', 'bl', '#0x4662c0']]]}
- {'site': '0x4664e8', 'target': '0x4662c0', 'contexts': [[['0x4664c8', 'ldr', 'r0, [r7, #0x24]'], ['0x4664ca', 'str', 'r1, [sp]'], ['0x4664cc', 'sxth.w', 'r1, lr'], ['0x4664d0', 'ldr.w', 'lr, [r7, #4]'], ['0x4664d4', 'orr.w', 'r1, r1, r0, lsl #16'], ['0x4664d8', 'mov', 'r0, r5'], ['0x4664da', 'ldr', 'r5, [r7, #0x10]'], ['0x4664dc', 'orr.w', 'r3, r3, lr'], ['0x4664e0', 'str', 'r1, [sp, #4]'], ['0x4664e2', 'mov.w', 'r1, #0x19e'], ['0x4664e6', 'orrs', 'r2, r5'], ['0x4664e8', 'bl', '#0x4662c0']], [['0x4664c6', 'asrs', 'r0, r0'], ['0x4664c8', 'ldr', 'r0, [r7, #0x24]'], ['0x4664ca', 'str', 'r1, [sp]'], ['0x4664cc', 'sxth.w', 'r1, lr'], ['0x4664d0', 'ldr.w', 'lr, [r7, #4]'], ['0x4664d4', 'orr.w', 'r1, r1, r0, lsl #16'], ['0x4664d8', 'mov', 'r0, r5'], ['0x4664da', 'ldr', 'r5, [r7, #0x10]'], ['0x4664dc', 'orr.w', 'r3, r3, lr'], ['0x4664e0', 'str', 'r1, [sp, #4]'], ['0x4664e2', 'mov.w', 'r1, #0x19e'], ['0x4664e6', 'orrs', 'r2, r5'], ['0x4664e8', 'bl', '#0x4662c0']]]}
- {'site': '0x46657e', 'target': '0x466300', 'contexts': [[['0x46655e', 'movs', 'r4, #0'], ['0x466560', 'str', 'r4, [r3]'], ['0x466562', 'movs', 'r5, #1'], ['0x466564', 'ldr', 'r3, [pc, #0x48]'], ['0x466566', 'add', 'r7, sp, #8'], ['0x466568', 'strb', 'r4, [r3]'], ['0x46656a', 'ldr', 'r3, [pc, #0x48]'], ['0x46656c', 'strb', 'r4, [r3]'], ['0x46656e', 'ldr', 'r3, [pc, #0x48]'], ['0x466570', 'strb', 'r5, [r3]'], ['0x466572', 'ldr', 'r3, [pc, #0x48]'], ['0x466574', 'strb', 'r5, [r3]'], ['0x466576', 'ldr', 'r3, [pc, #0x48]'], ['0x466578', 'str', 'r4, [r3]'], ['0x46657a', 'ldr', 'r3, [pc, #0x48]'], ['0x46657c', 'str', 'r4, [r3]'], ['0x46657e', 'bl', '#0x466300']], [['0x46655c', 'sub', 'sp, #0xc'], ['0x46655e', 'movs', 'r4, #0'], ['0x466560', 'str', 'r4, [r3]'], ['0x466562', 'movs', 'r5, #1'], ['0x466564', 'ldr', 'r3, [pc, #0x48]'], ['0x466566', 'add', 'r7, sp, #8'], ['0x466568', 'strb', 'r4, [r3]'], ['0x46656a', 'ldr', 'r3, [pc, #0x48]'], ['0x46656c', 'strb', 'r4, [r3]'], ['0x46656e', 'ldr', 'r3, [pc, #0x48]'], ['0x466570', 'strb', 'r5, [r3]'], ['0x466572', 'ldr', 'r3, [pc, #0x48]'], ['0x466574', 'strb', 'r5, [r3]'], ['0x466576', 'ldr', 'r3, [pc, #0x48]'], ['0x466578', 'str', 'r4, [r3]'], ['0x46657a', 'ldr', 'r3, [pc, #0x48]'], ['0x46657c', 'str', 'r4, [r3]'], ['0x46657e', 'bl', '#0x466300']]]}
- {'site': '0x466592', 'target': '0x4662c0', 'contexts': [[['0x466572', 'ldr', 'r3, [pc, #0x48]'], ['0x466574', 'strb', 'r5, [r3]'], ['0x466576', 'ldr', 'r3, [pc, #0x48]'], ['0x466578', 'str', 'r4, [r3]'], ['0x46657a', 'ldr', 'r3, [pc, #0x48]'], ['0x46657c', 'str', 'r4, [r3]'], ['0x46657e', 'bl', '#0x466300'], ['0x466582', 'mov', 'r6, r0'], ['0x466584', 'cbz', 'r0, #0x4665a4'], ['0x466586', 'str', 'r0, [sp]'], ['0x466588', 'movs', 'r1, #0x25'], ['0x46658a', 'mov', 'r0, r5'], ['0x46658c', 'movs', 'r2, #7'], ['0x46658e', 'mov', 'r3, r4'], ['0x466590', 'str', 'r4, [sp, #4]'], ['0x466592', 'bl', '#0x4662c0']], [['0x466570', 'strb', 'r5, [r3]'], ['0x466572', 'ldr', 'r3, [pc, #0x48]'], ['0x466574', 'strb', 'r5, [r3]'], ['0x466576', 'ldr', 'r3, [pc, #0x48]'], ['0x466578', 'str', 'r4, [r3]'], ['0x46657a', 'ldr', 'r3, [pc, #0x48]'], ['0x46657c', 'str', 'r4, [r3]'], ['0x46657e', 'bl', '#0x466300'], ['0x466582', 'mov', 'r6, r0'], ['0x466584', 'cbz', 'r0, #0x4665a4'], ['0x466586', 'str', 'r0, [sp]'], ['0x466588', 'movs', 'r1, #0x25'], ['0x46658a', 'mov', 'r0, r5'], ['0x46658c', 'movs', 'r2, #7'], ['0x46658e', 'mov', 'r3, r4'], ['0x466590', 'str', 'r4, [sp, #4]'], ['0x466592', 'bl', '#0x4662c0']]]}
- {'site': '0x4665ec', 'target': '0x4662c0', 'contexts': [[['0x4665cc', 'push', '{r4, r5, r7, lr}'], ['0x4665ce', 'sub', 'sp, #8'], ['0x4665d0', 'ldr', 'r3, [pc, #0x30]'], ['0x4665d2', 'add', 'r7, sp, #8'], ['0x4665d4', 'ldr', 'r0, [r3]'], ['0x4665d6', 'bl', '#0x466294'], ['0x4665da', 'mov', 'r5, r0'], ['0x4665dc', 'cbz', 'r0, #0x4665fe'], ['0x4665de', 'movs', 'r4, #0'], ['0x4665e0', 'movs', 'r0, #1'], ['0x4665e2', 'movs', 'r1, #0x33'], ['0x4665e4', 'mov', 'r2, r5'], ['0x4665e6', 'mov', 'r3, r4'], ['0x4665e8', 'str', 'r4, [sp]'], ['0x4665ea', 'str', 'r4, [sp, #4]'], ['0x4665ec', 'bl', '#0x4662c0']], [['0x4665ca', 'lsls', 'r0, r7, #3'], ['0x4665cc', 'push', '{r4, r5, r7, lr}'], ['0x4665ce', 'sub', 'sp, #8'], ['0x4665d0', 'ldr', 'r3, [pc, #0x30]'], ['0x4665d2', 'add', 'r7, sp, #8'], ['0x4665d4', 'ldr', 'r0, [r3]'], ['0x4665d6', 'bl', '#0x466294'], ['0x4665da', 'mov', 'r5, r0'], ['0x4665dc', 'cbz', 'r0, #0x4665fe'], ['0x4665de', 'movs', 'r4, #0'], ['0x4665e0', 'movs', 'r0, #1'], ['0x4665e2', 'movs', 'r1, #0x33'], ['0x4665e4', 'mov', 'r2, r5'], ['0x4665e6', 'mov', 'r3, r4'], ['0x4665e8', 'str', 'r4, [sp]'], ['0x4665ea', 'str', 'r4, [sp, #4]'], ['0x4665ec', 'bl', '#0x4662c0']]]}
- {'site': '0x466620', 'target': '0x4662c0', 'contexts': [[['0x466600', 'pop', '{r4, r5, r7, pc}'], ['0x466602', 'nop', ''], ['0x466604', 'str', 'r4, [r4, #0x6c]'], ['0x466606', 'lsls', 'r7, r0, #5'], ['0x466608', 'bne', '#0x466538'], ['0x46660a', 'lsls', 'r0, r7, #3'], ['0x46660c', 'push', '{r4, r5, r7, lr}'], ['0x46660e', 'movs', 'r4, #0'], ['0x466610', 'sub', 'sp, #8'], ['0x466612', 'mov', 'r0, r4'], ['0x466614', 'movs', 'r1, #0x3b'], ['0x466616', 'add', 'r7, sp, #8'], ['0x466618', 'movs', 'r2, #7'], ['0x46661a', 'mov', 'r3, r4'], ['0x46661c', 'str', 'r4, [sp]'], ['0x46661e', 'str', 'r4, [sp, #4]'], ['0x466620', 'bl', '#0x4662c0']], [['0x4665fe', 'mov', 'sp, r7'], ['0x466600', 'pop', '{r4, r5, r7, pc}'], ['0x466602', 'nop', ''], ['0x466604', 'str', 'r4, [r4, #0x6c]'], ['0x466606', 'lsls', 'r7, r0, #5'], ['0x466608', 'bne', '#0x466538'], ['0x46660a', 'lsls', 'r0, r7, #3'], ['0x46660c', 'push', '{r4, r5, r7, lr}'], ['0x46660e', 'movs', 'r4, #0'], ['0x466610', 'sub', 'sp, #8'], ['0x466612', 'mov', 'r0, r4'], ['0x466614', 'movs', 'r1, #0x3b'], ['0x466616', 'add', 'r7, sp, #8'], ['0x466618', 'movs', 'r2, #7'], ['0x46661a', 'mov', 'r3, r4'], ['0x46661c', 'str', 'r4, [sp]'], ['0x46661e', 'str', 'r4, [sp, #4]'], ['0x466620', 'bl', '#0x4662c0']]]}
- {'site': '0x466656', 'target': '0x4662c0', 'contexts': [[['0x466636', 'str', 'r4, [sp, #4]'], ['0x466638', 'mov', 'r0, r4'], ['0x46663a', 'movs', 'r1, #0x44'], ['0x46663c', 'b', '#0x466652'], ['0x46663e', 'movs', 'r0, #1'], ['0x466640', 'movs', 'r1, #0xa'], ['0x466642', 'mov', 'r2, r5'], ['0x466644', 'ldr', 'r3, [pc, #0x54]'], ['0x466646', 'blx', '#0x1911b8'], ['0x46664a', 'mov', 'r0, r5'], ['0x46664c', 'movs', 'r1, #0x49'], ['0x46664e', 'str', 'r5, [sp]'], ['0x466650', 'str', 'r5, [sp, #4]'], ['0x466652', 'movs', 'r2, #7'], ['0x466654', 'mov', 'r3, r0'], ['0x466656', 'bl', '#0x4662c0']], [['0x466634', 'str', 'r4, [sp]'], ['0x466636', 'str', 'r4, [sp, #4]'], ['0x466638', 'mov', 'r0, r4'], ['0x46663a', 'movs', 'r1, #0x44'], ['0x46663c', 'b', '#0x466652'], ['0x46663e', 'movs', 'r0, #1'], ['0x466640', 'movs', 'r1, #0xa'], ['0x466642', 'mov', 'r2, r5'], ['0x466644', 'ldr', 'r3, [pc, #0x54]'], ['0x466646', 'blx', '#0x1911b8'], ['0x46664a', 'mov', 'r0, r5'], ['0x46664c', 'movs', 'r1, #0x49'], ['0x46664e', 'str', 'r5, [sp]'], ['0x466650', 'str', 'r5, [sp, #4]'], ['0x466652', 'movs', 'r2, #7'], ['0x466654', 'mov', 'r3, r0'], ['0x466656', 'bl', '#0x4662c0']]]}
- {'site': '0x46665a', 'target': '0x466300', 'contexts': [[['0x46663a', 'movs', 'r1, #0x44'], ['0x46663c', 'b', '#0x466652'], ['0x46663e', 'movs', 'r0, #1'], ['0x466640', 'movs', 'r1, #0xa'], ['0x466642', 'mov', 'r2, r5'], ['0x466644', 'ldr', 'r3, [pc, #0x54]'], ['0x466646', 'blx', '#0x1911b8'], ['0x46664a', 'mov', 'r0, r5'], ['0x46664c', 'movs', 'r1, #0x49'], ['0x46664e', 'str', 'r5, [sp]'], ['0x466650', 'str', 'r5, [sp, #4]'], ['0x466652', 'movs', 'r2, #7'], ['0x466654', 'mov', 'r3, r0'], ['0x466656', 'bl', '#0x4662c0'], ['0x46665a', 'bl', '#0x466300']], [['0x466638', 'mov', 'r0, r4'], ['0x46663a', 'movs', 'r1, #0x44'], ['0x46663c', 'b', '#0x466652'], ['0x46663e', 'movs', 'r0, #1'], ['0x466640', 'movs', 'r1, #0xa'], ['0x466642', 'mov', 'r2, r5'], ['0x466644', 'ldr', 'r3, [pc, #0x54]'], ['0x466646', 'blx', '#0x1911b8'], ['0x46664a', 'mov', 'r0, r5'], ['0x46664c', 'movs', 'r1, #0x49'], ['0x46664e', 'str', 'r5, [sp]'], ['0x466650', 'str', 'r5, [sp, #4]'], ['0x466652', 'movs', 'r2, #7'], ['0x466654', 'mov', 'r3, r0'], ['0x466656', 'bl', '#0x4662c0'], ['0x46665a', 'bl', '#0x466300']]]}
- {'site': '0x466670', 'target': '0x4662c0', 'contexts': [[['0x466650', 'str', 'r5, [sp, #4]'], ['0x466652', 'movs', 'r2, #7'], ['0x466654', 'mov', 'r3, r0'], ['0x466656', 'bl', '#0x4662c0'], ['0x46665a', 'bl', '#0x466300'], ['0x46665e', 'mov', 'r4, r0'], ['0x466660', 'cbz', 'r0, #0x466682'], ['0x466662', 'movs', 'r5, #0'], ['0x466664', 'str', 'r0, [sp]'], ['0x466666', 'movs', 'r1, #0x4f'], ['0x466668', 'movs', 'r0, #1'], ['0x46666a', 'movs', 'r2, #7'], ['0x46666c', 'mov', 'r3, r5'], ['0x46666e', 'str', 'r5, [sp, #4]'], ['0x466670', 'bl', '#0x4662c0']], [['0x46664e', 'str', 'r5, [sp]'], ['0x466650', 'str', 'r5, [sp, #4]'], ['0x466652', 'movs', 'r2, #7'], ['0x466654', 'mov', 'r3, r0'], ['0x466656', 'bl', '#0x4662c0'], ['0x46665a', 'bl', '#0x466300'], ['0x46665e', 'mov', 'r4, r0'], ['0x466660', 'cbz', 'r0, #0x466682'], ['0x466662', 'movs', 'r5, #0'], ['0x466664', 'str', 'r0, [sp]'], ['0x466666', 'movs', 'r1, #0x4f'], ['0x466668', 'movs', 'r0, #1'], ['0x46666a', 'movs', 'r2, #7'], ['0x46666c', 'mov', 'r3, r5'], ['0x46666e', 'str', 'r5, [sp, #4]'], ['0x466670', 'bl', '#0x4662c0']]]}
- {'site': '0x46668e', 'target': '0x4662c0', 'contexts': [[['0x46666e', 'str', 'r5, [sp, #4]'], ['0x466670', 'bl', '#0x4662c0'], ['0x466674', 'movs', 'r0, #1'], ['0x466676', 'movs', 'r1, #0xa'], ['0x466678', 'mov', 'r2, r5'], ['0x46667a', 'ldr', 'r3, [pc, #0x24]'], ['0x46667c', 'str', 'r4, [sp]'], ['0x46667e', 'blx', '#0x1911b8'], ['0x466682', 'movs', 'r0, #0'], ['0x466684', 'movs', 'r1, #0x54'], ['0x466686', 'movs', 'r2, #7'], ['0x466688', 'mov', 'r3, r0'], ['0x46668a', 'str', 'r4, [sp]'], ['0x46668c', 'str', 'r0, [sp, #4]'], ['0x46668e', 'bl', '#0x4662c0']], [['0x46666c', 'mov', 'r3, r5'], ['0x46666e', 'str', 'r5, [sp, #4]'], ['0x466670', 'bl', '#0x4662c0'], ['0x466674', 'movs', 'r0, #1'], ['0x466676', 'movs', 'r1, #0xa'], ['0x466678', 'mov', 'r2, r5'], ['0x46667a', 'ldr', 'r3, [pc, #0x24]'], ['0x46667c', 'str', 'r4, [sp]'], ['0x46667e', 'blx', '#0x1911b8'], ['0x466682', 'movs', 'r0, #0'], ['0x466684', 'movs', 'r1, #0x54'], ['0x466686', 'movs', 'r2, #7'], ['0x466688', 'mov', 'r3, r0'], ['0x46668a', 'str', 'r4, [sp]'], ['0x46668c', 'str', 'r0, [sp, #4]'], ['0x46668e', 'bl', '#0x4662c0']]]}
- {'site': '0x4666b8', 'target': '0x4662c0', 'contexts': [[['0x466698', 'movs', 'r2, r0'], ['0x46669a', 'asrs', 'r7, r0, #0x18'], ['0x46669c', 'bne', '#0x46665e'], ['0x46669e', 'lsls', 'r0, r7, #3'], ['0x4666a0', 'bhs', '#0x4666ae'], ['0x4666a2', 'lsls', 'r0, r7, #3'], ['0x4666a4', 'push', '{r4, r5, r7, lr}'], ['0x4666a6', 'movs', 'r4, #0'], ['0x4666a8', 'sub', 'sp, #8'], ['0x4666aa', 'mov', 'r0, r4'], ['0x4666ac', 'movs', 'r1, #0x59'], ['0x4666ae', 'add', 'r7, sp, #8'], ['0x4666b0', 'movs', 'r2, #7'], ['0x4666b2', 'mov', 'r3, r4'], ['0x4666b4', 'str', 'r4, [sp]'], ['0x4666b6', 'str', 'r4, [sp, #4]'], ['0x4666b8', 'bl', '#0x4662c0']], [['0x466696', 'nop', ''], ['0x466698', 'movs', 'r2, r0'], ['0x46669a', 'asrs', 'r7, r0, #0x18'], ['0x46669c', 'bne', '#0x46665e'], ['0x46669e', 'lsls', 'r0, r7, #3'], ['0x4666a0', 'bhs', '#0x4666ae'], ['0x4666a2', 'lsls', 'r0, r7, #3'], ['0x4666a4', 'push', '{r4, r5, r7, lr}'], ['0x4666a6', 'movs', 'r4, #0'], ['0x4666a8', 'sub', 'sp, #8'], ['0x4666aa', 'mov', 'r0, r4'], ['0x4666ac', 'movs', 'r1, #0x59'], ['0x4666ae', 'add', 'r7, sp, #8'], ['0x4666b0', 'movs', 'r2, #7'], ['0x4666b2', 'mov', 'r3, r4'], ['0x4666b4', 'str', 'r4, [sp]'], ['0x4666b6', 'str', 'r4, [sp, #4]'], ['0x4666b8', 'bl', '#0x4662c0']]]}
- {'site': '0x4666ee', 'target': '0x4662c0', 'contexts': [[['0x4666ce', 'str', 'r4, [sp, #4]'], ['0x4666d0', 'mov', 'r0, r4'], ['0x4666d2', 'movs', 'r1, #0x62'], ['0x4666d4', 'b', '#0x4666ea'], ['0x4666d6', 'movs', 'r0, #1'], ['0x4666d8', 'movs', 'r1, #0xa'], ['0x4666da', 'mov', 'r2, r5'], ['0x4666dc', 'ldr', 'r3, [pc, #0x58]'], ['0x4666de', 'blx', '#0x1911b8'], ['0x4666e2', 'mov', 'r0, r5'], ['0x4666e4', 'movs', 'r1, #0x67'], ['0x4666e6', 'str', 'r5, [sp]'], ['0x4666e8', 'str', 'r5, [sp, #4]'], ['0x4666ea', 'mov', 'r3, r0'], ['0x4666ec', 'movs', 'r2, #7'], ['0x4666ee', 'bl', '#0x4662c0']], [['0x4666cc', 'str', 'r4, [sp]'], ['0x4666ce', 'str', 'r4, [sp, #4]'], ['0x4666d0', 'mov', 'r0, r4'], ['0x4666d2', 'movs', 'r1, #0x62'], ['0x4666d4', 'b', '#0x4666ea'], ['0x4666d6', 'movs', 'r0, #1'], ['0x4666d8', 'movs', 'r1, #0xa'], ['0x4666da', 'mov', 'r2, r5'], ['0x4666dc', 'ldr', 'r3, [pc, #0x58]'], ['0x4666de', 'blx', '#0x1911b8'], ['0x4666e2', 'mov', 'r0, r5'], ['0x4666e4', 'movs', 'r1, #0x67'], ['0x4666e6', 'str', 'r5, [sp]'], ['0x4666e8', 'str', 'r5, [sp, #4]'], ['0x4666ea', 'mov', 'r3, r0'], ['0x4666ec', 'movs', 'r2, #7'], ['0x4666ee', 'bl', '#0x4662c0']]]}
- {'site': '0x46670c', 'target': '0x4662c0', 'contexts': [[['0x4666ec', 'movs', 'r2, #7'], ['0x4666ee', 'bl', '#0x4662c0'], ['0x4666f2', 'ldr', 'r3, [pc, #0x48]'], ['0x4666f4', 'ldr', 'r0, [r3]'], ['0x4666f6', 'bl', '#0x466294'], ['0x4666fa', 'mov', 'r4, r0'], ['0x4666fc', 'cbz', 'r0, #0x46671e'], ['0x4666fe', 'movs', 'r5, #0'], ['0x466700', 'movs', 'r0, #1'], ['0x466702', 'movs', 'r1, #0x6d'], ['0x466704', 'mov', 'r2, r4'], ['0x466706', 'mov', 'r3, r5'], ['0x466708', 'str', 'r5, [sp]'], ['0x46670a', 'str', 'r5, [sp, #4]'], ['0x46670c', 'bl', '#0x4662c0']], [['0x4666ea', 'mov', 'r3, r0'], ['0x4666ec', 'movs', 'r2, #7'], ['0x4666ee', 'bl', '#0x4662c0'], ['0x4666f2', 'ldr', 'r3, [pc, #0x48]'], ['0x4666f4', 'ldr', 'r0, [r3]'], ['0x4666f6', 'bl', '#0x466294'], ['0x4666fa', 'mov', 'r4, r0'], ['0x4666fc', 'cbz', 'r0, #0x46671e'], ['0x4666fe', 'movs', 'r5, #0'], ['0x466700', 'movs', 'r0, #1'], ['0x466702', 'movs', 'r1, #0x6d'], ['0x466704', 'mov', 'r2, r4'], ['0x466706', 'mov', 'r3, r5'], ['0x466708', 'str', 'r5, [sp]'], ['0x46670a', 'str', 'r5, [sp, #4]'], ['0x46670c', 'bl', '#0x4662c0']]]}
- {'site': '0x46672a', 'target': '0x4662c0', 'contexts': [[['0x46670a', 'str', 'r5, [sp, #4]'], ['0x46670c', 'bl', '#0x4662c0'], ['0x466710', 'movs', 'r0, #1'], ['0x466712', 'movs', 'r1, #0xa'], ['0x466714', 'mov', 'r2, r5'], ['0x466716', 'ldr', 'r3, [pc, #0x28]'], ['0x466718', 'str', 'r4, [sp]'], ['0x46671a', 'blx', '#0x1911b8'], ['0x46671e', 'movs', 'r0, #0'], ['0x466720', 'movs', 'r1, #0x72'], ['0x466722', 'movs', 'r2, #7'], ['0x466724', 'mov', 'r3, r0'], ['0x466726', 'str', 'r4, [sp]'], ['0x466728', 'str', 'r0, [sp, #4]'], ['0x46672a', 'bl', '#0x4662c0']], [['0x466708', 'str', 'r5, [sp]'], ['0x46670a', 'str', 'r5, [sp, #4]'], ['0x46670c', 'bl', '#0x4662c0'], ['0x466710', 'movs', 'r0, #1'], ['0x466712', 'movs', 'r1, #0xa'], ['0x466714', 'mov', 'r2, r5'], ['0x466716', 'ldr', 'r3, [pc, #0x28]'], ['0x466718', 'str', 'r4, [sp]'], ['0x46671a', 'blx', '#0x1911b8'], ['0x46671e', 'movs', 'r0, #0'], ['0x466720', 'movs', 'r1, #0x72'], ['0x466722', 'movs', 'r2, #7'], ['0x466724', 'mov', 'r3, r0'], ['0x466726', 'str', 'r4, [sp]'], ['0x466728', 'str', 'r0, [sp, #4]'], ['0x46672a', 'bl', '#0x4662c0']]]}
- {'site': '0x466780', 'target': '0x4662c0', 'contexts': [[['0x466760', 'bne', '#0x4667cc'], ['0x466762', 'movs', 'r0, #1'], ['0x466764', 'movs', 'r6, #1'], ['0x466766', 'bl', '#0x466324'], ['0x46676a', 'strb', 'r6, [r5]'], ['0x46676c', 'mov', 'r4, r0'], ['0x46676e', 'cmp', 'r0, #0'], ['0x466770', 'beq', '#0x4667cc'], ['0x466772', 'movs', 'r5, #0'], ['0x466774', 'mov', 'r0, r6'], ['0x466776', 'movs', 'r1, #0xcc'], ['0x466778', 'mov', 'r2, r4'], ['0x46677a', 'mov', 'r3, r5'], ['0x46677c', 'str', 'r5, [sp]'], ['0x46677e', 'str', 'r5, [sp, #4]'], ['0x466780', 'bl', '#0x4662c0']], [['0x46675e', 'cmp', 'r3, #0'], ['0x466760', 'bne', '#0x4667cc'], ['0x466762', 'movs', 'r0, #1'], ['0x466764', 'movs', 'r6, #1'], ['0x466766', 'bl', '#0x466324'], ['0x46676a', 'strb', 'r6, [r5]'], ['0x46676c', 'mov', 'r4, r0'], ['0x46676e', 'cmp', 'r0, #0'], ['0x466770', 'beq', '#0x4667cc'], ['0x466772', 'movs', 'r5, #0'], ['0x466774', 'mov', 'r0, r6'], ['0x466776', 'movs', 'r1, #0xcc'], ['0x466778', 'mov', 'r2, r4'], ['0x46677a', 'mov', 'r3, r5'], ['0x46677c', 'str', 'r5, [sp]'], ['0x46677e', 'str', 'r5, [sp, #4]'], ['0x466780', 'bl', '#0x4662c0']]]}
- {'site': '0x4667b6', 'target': '0x4662c0', 'contexts': [[['0x466796', 'ldr', 'r3, [pc, #0x48]'], ['0x466798', 'ldrb', 'r4, [r3]'], ['0x46679a', 'cbz', 'r4, #0x4667cc'], ['0x46679c', 'movs', 'r0, #1'], ['0x46679e', 'movs', 'r5, #0'], ['0x4667a0', 'bl', '#0x46636c'], ['0x4667a4', 'strb', 'r5, [r6]'], ['0x4667a6', 'mov', 'r4, r0'], ['0x4667a8', 'cbz', 'r0, #0x4667cc'], ['0x4667aa', 'movs', 'r0, #1'], ['0x4667ac', 'movs', 'r1, #0xe3'], ['0x4667ae', 'mov', 'r2, r4'], ['0x4667b0', 'mov', 'r3, r5'], ['0x4667b2', 'str', 'r5, [sp]'], ['0x4667b4', 'str', 'r5, [sp, #4]'], ['0x4667b6', 'bl', '#0x4662c0']], [['0x466794', 'bgt', '#0x4667ca'], ['0x466796', 'ldr', 'r3, [pc, #0x48]'], ['0x466798', 'ldrb', 'r4, [r3]'], ['0x46679a', 'cbz', 'r4, #0x4667cc'], ['0x46679c', 'movs', 'r0, #1'], ['0x46679e', 'movs', 'r5, #0'], ['0x4667a0', 'bl', '#0x46636c'], ['0x4667a4', 'strb', 'r5, [r6]'], ['0x4667a6', 'mov', 'r4, r0'], ['0x4667a8', 'cbz', 'r0, #0x4667cc'], ['0x4667aa', 'movs', 'r0, #1'], ['0x4667ac', 'movs', 'r1, #0xe3'], ['0x4667ae', 'mov', 'r2, r4'], ['0x4667b0', 'mov', 'r3, r5'], ['0x4667b2', 'str', 'r5, [sp]'], ['0x4667b4', 'str', 'r5, [sp, #4]'], ['0x4667b6', 'bl', '#0x4662c0']]]}
- {'site': '0x46680c', 'target': '0x4662c0', 'contexts': [[['0x4667ec', 'ldr', 'r3, [pc, #0x34]'], ['0x4667ee', 'push', '{r4, r5, r7, lr}'], ['0x4667f0', 'sub', 'sp, #8'], ['0x4667f2', 'add', 'r7, sp, #8'], ['0x4667f4', 'strb', 'r0, [r3]'], ['0x4667f6', 'bl', '#0x466744'], ['0x4667fa', 'mov', 'r4, r0'], ['0x4667fc', 'cbz', 'r0, #0x46681e'], ['0x4667fe', 'movs', 'r5, #0'], ['0x466800', 'movs', 'r0, #1'], ['0x466802', 'movs', 'r1, #0xa3'], ['0x466804', 'mov', 'r2, r4'], ['0x466806', 'mov', 'r3, r5'], ['0x466808', 'str', 'r5, [sp]'], ['0x46680a', 'str', 'r5, [sp, #4]'], ['0x46680c', 'bl', '#0x4662c0']], [['0x4667ea', 'lsls', 'r0, r7, #3'], ['0x4667ec', 'ldr', 'r3, [pc, #0x34]'], ['0x4667ee', 'push', '{r4, r5, r7, lr}'], ['0x4667f0', 'sub', 'sp, #8'], ['0x4667f2', 'add', 'r7, sp, #8'], ['0x4667f4', 'strb', 'r0, [r3]'], ['0x4667f6', 'bl', '#0x466744'], ['0x4667fa', 'mov', 'r4, r0'], ['0x4667fc', 'cbz', 'r0, #0x46681e'], ['0x4667fe', 'movs', 'r5, #0'], ['0x466800', 'movs', 'r0, #1'], ['0x466802', 'movs', 'r1, #0xa3'], ['0x466804', 'mov', 'r2, r4'], ['0x466806', 'mov', 'r3, r5'], ['0x466808', 'str', 'r5, [sp]'], ['0x46680a', 'str', 'r5, [sp, #4]'], ['0x46680c', 'bl', '#0x4662c0']]]}
- {'site': '0x46685a', 'target': '0x4662c0', 'contexts': [[['0x46683a', 'movs', 'r0, #1'], ['0x46683c', 'add', 'r7, sp, #8'], ['0x46683e', 'ldr', 'r2, [r3]'], ['0x466840', 'adds', 'r2, r0, r2'], ['0x466842', 'str', 'r2, [r3]'], ['0x466844', 'bl', '#0x466744'], ['0x466848', 'mov', 'r4, r0'], ['0x46684a', 'cbz', 'r0, #0x46686c'], ['0x46684c', 'movs', 'r5, #0'], ['0x46684e', 'movs', 'r0, #1'], ['0x466850', 'movs', 'r1, #0x7f'], ['0x466852', 'mov', 'r2, r4'], ['0x466854', 'mov', 'r3, r5'], ['0x466856', 'str', 'r5, [sp]'], ['0x466858', 'str', 'r5, [sp, #4]'], ['0x46685a', 'bl', '#0x4662c0']], [['0x466838', 'adds', 'r0, #0xff'], ['0x46683a', 'movs', 'r0, #1'], ['0x46683c', 'add', 'r7, sp, #8'], ['0x46683e', 'ldr', 'r2, [r3]'], ['0x466840', 'adds', 'r2, r0, r2'], ['0x466842', 'str', 'r2, [r3]'], ['0x466844', 'bl', '#0x466744'], ['0x466848', 'mov', 'r4, r0'], ['0x46684a', 'cbz', 'r0, #0x46686c'], ['0x46684c', 'movs', 'r5, #0'], ['0x46684e', 'movs', 'r0, #1'], ['0x466850', 'movs', 'r1, #0x7f'], ['0x466852', 'mov', 'r2, r4'], ['0x466854', 'mov', 'r3, r5'], ['0x466856', 'str', 'r5, [sp]'], ['0x466858', 'str', 'r5, [sp, #4]'], ['0x46685a', 'bl', '#0x4662c0']]]}
- {'site': '0x4668ba', 'target': '0x4662c0', 'contexts': [[['0x46689a', 'movs', 'r0, #2'], ['0x46689c', 'movs', 'r6, #1'], ['0x46689e', 'bl', '#0x466324'], ['0x4668a2', 'strb', 'r6, [r5]'], ['0x4668a4', 'mov', 'r4, r0'], ['0x4668a6', 'cmp', 'r0, #0'], ['0x4668a8', 'beq', '#0x466908'], ['0x4668aa', 'movs', 'r5, #0'], ['0x4668ac', 'mov', 'r0, r6'], ['0x4668ae', 'movw', 'r1, #0x105'], ['0x4668b2', 'mov', 'r2, r4'], ['0x4668b4', 'mov', 'r3, r5'], ['0x4668b6', 'str', 'r5, [sp]'], ['0x4668b8', 'str', 'r5, [sp, #4]'], ['0x4668ba', 'bl', '#0x4662c0']], [['0x466898', 'bne', '#0x466908'], ['0x46689a', 'movs', 'r0, #2'], ['0x46689c', 'movs', 'r6, #1'], ['0x46689e', 'bl', '#0x466324'], ['0x4668a2', 'strb', 'r6, [r5]'], ['0x4668a4', 'mov', 'r4, r0'], ['0x4668a6', 'cmp', 'r0, #0'], ['0x4668a8', 'beq', '#0x466908'], ['0x4668aa', 'movs', 'r5, #0'], ['0x4668ac', 'mov', 'r0, r6'], ['0x4668ae', 'movw', 'r1, #0x105'], ['0x4668b2', 'mov', 'r2, r4'], ['0x4668b4', 'mov', 'r3, r5'], ['0x4668b6', 'str', 'r5, [sp]'], ['0x4668b8', 'str', 'r5, [sp, #4]'], ['0x4668ba', 'bl', '#0x4662c0']]]}
- {'site': '0x4668f2', 'target': '0x4662c0', 'contexts': [[['0x4668d2', 'ldrb', 'r4, [r3]'], ['0x4668d4', 'cbz', 'r4, #0x466908'], ['0x4668d6', 'movs', 'r0, #2'], ['0x4668d8', 'movs', 'r5, #0'], ['0x4668da', 'bl', '#0x46636c'], ['0x4668de', 'strb', 'r5, [r6]'], ['0x4668e0', 'mov', 'r4, r0'], ['0x4668e2', 'cbz', 'r0, #0x466908'], ['0x4668e4', 'movs', 'r0, #1'], ['0x4668e6', 'mov.w', 'r1, #0x11c'], ['0x4668ea', 'mov', 'r2, r4'], ['0x4668ec', 'mov', 'r3, r5'], ['0x4668ee', 'str', 'r5, [sp]'], ['0x4668f0', 'str', 'r5, [sp, #4]'], ['0x4668f2', 'bl', '#0x4662c0']], [['0x4668d0', 'ldr', 'r3, [pc, #0x48]'], ['0x4668d2', 'ldrb', 'r4, [r3]'], ['0x4668d4', 'cbz', 'r4, #0x466908'], ['0x4668d6', 'movs', 'r0, #2'], ['0x4668d8', 'movs', 'r5, #0'], ['0x4668da', 'bl', '#0x46636c'], ['0x4668de', 'strb', 'r5, [r6]'], ['0x4668e0', 'mov', 'r4, r0'], ['0x4668e2', 'cbz', 'r0, #0x466908'], ['0x4668e4', 'movs', 'r0, #1'], ['0x4668e6', 'mov.w', 'r1, #0x11c'], ['0x4668ea', 'mov', 'r2, r4'], ['0x4668ec', 'mov', 'r3, r5'], ['0x4668ee', 'str', 'r5, [sp]'], ['0x4668f0', 'str', 'r5, [sp, #4]'], ['0x4668f2', 'bl', '#0x4662c0']]]}
- {'site': '0x466948', 'target': '0x4662c0', 'contexts': [[['0x466928', 'ldr', 'r3, [pc, #0x34]'], ['0x46692a', 'push', '{r4, r5, r7, lr}'], ['0x46692c', 'sub', 'sp, #8'], ['0x46692e', 'add', 'r7, sp, #8'], ['0x466930', 'strb', 'r0, [r3]'], ['0x466932', 'bl', '#0x46687c'], ['0x466936', 'mov', 'r4, r0'], ['0x466938', 'cbz', 'r0, #0x46695a'], ['0x46693a', 'movs', 'r5, #0'], ['0x46693c', 'movs', 'r0, #1'], ['0x46693e', 'movs', 'r1, #0xb5'], ['0x466940', 'mov', 'r2, r4'], ['0x466942', 'mov', 'r3, r5'], ['0x466944', 'str', 'r5, [sp]'], ['0x466946', 'str', 'r5, [sp, #4]'], ['0x466948', 'bl', '#0x4662c0']], [['0x466926', 'lsls', 'r0, r7, #3'], ['0x466928', 'ldr', 'r3, [pc, #0x34]'], ['0x46692a', 'push', '{r4, r5, r7, lr}'], ['0x46692c', 'sub', 'sp, #8'], ['0x46692e', 'add', 'r7, sp, #8'], ['0x466930', 'strb', 'r0, [r3]'], ['0x466932', 'bl', '#0x46687c'], ['0x466936', 'mov', 'r4, r0'], ['0x466938', 'cbz', 'r0, #0x46695a'], ['0x46693a', 'movs', 'r5, #0'], ['0x46693c', 'movs', 'r0, #1'], ['0x46693e', 'movs', 'r1, #0xb5'], ['0x466940', 'mov', 'r2, r4'], ['0x466942', 'mov', 'r3, r5'], ['0x466944', 'str', 'r5, [sp]'], ['0x466946', 'str', 'r5, [sp, #4]'], ['0x466948', 'bl', '#0x4662c0']]]}
- {'site': '0x466996', 'target': '0x4662c0', 'contexts': [[['0x466976', 'movs', 'r0, #1'], ['0x466978', 'add', 'r7, sp, #8'], ['0x46697a', 'ldr', 'r2, [r3]'], ['0x46697c', 'adds', 'r2, r0, r2'], ['0x46697e', 'str', 'r2, [r3]'], ['0x466980', 'bl', '#0x46687c'], ['0x466984', 'mov', 'r4, r0'], ['0x466986', 'cbz', 'r0, #0x4669a8'], ['0x466988', 'movs', 'r5, #0'], ['0x46698a', 'movs', 'r0, #1'], ['0x46698c', 'movs', 'r1, #0x91'], ['0x46698e', 'mov', 'r2, r4'], ['0x466990', 'mov', 'r3, r5'], ['0x466992', 'str', 'r5, [sp]'], ['0x466994', 'str', 'r5, [sp, #4]'], ['0x466996', 'bl', '#0x4662c0']], [['0x466974', 'adds', 'r0, #0xff'], ['0x466976', 'movs', 'r0, #1'], ['0x466978', 'add', 'r7, sp, #8'], ['0x46697a', 'ldr', 'r2, [r3]'], ['0x46697c', 'adds', 'r2, r0, r2'], ['0x46697e', 'str', 'r2, [r3]'], ['0x466980', 'bl', '#0x46687c'], ['0x466984', 'mov', 'r4, r0'], ['0x466986', 'cbz', 'r0, #0x4669a8'], ['0x466988', 'movs', 'r5, #0'], ['0x46698a', 'movs', 'r0, #1'], ['0x46698c', 'movs', 'r1, #0x91'], ['0x46698e', 'mov', 'r2, r4'], ['0x466990', 'mov', 'r3, r5'], ['0x466992', 'str', 'r5, [sp]'], ['0x466994', 'str', 'r5, [sp, #4]'], ['0x466996', 'bl', '#0x4662c0']]]}
- {'site': '0x467d8c', 'target': '0x467d40', 'contexts': [[['0x467d6c', 'blx', '#0x193358'], ['0x467d70', 'add.w', 'r7, r7, #0x18'], ['0x467d74', 'mov', 'sp, r7'], ['0x467d76', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x467d7a', 'push', '{r7, lr}'], ['0x467d7c', 'movs', 'r0, #0'], ['0x467d7e', 'sub', 'sp, #8'], ['0x467d80', 'movw', 'r1, #0x53b'], ['0x467d84', 'mov', 'r2, r0'], ['0x467d86', 'add', 'r7, sp, #8'], ['0x467d88', 'mov', 'r3, r0'], ['0x467d8a', 'str', 'r0, [sp]'], ['0x467d8c', 'bl', '#0x467d40']], [['0x467d6a', 'str', 'r3, [r7, #8]'], ['0x467d6c', 'blx', '#0x193358'], ['0x467d70', 'add.w', 'r7, r7, #0x18'], ['0x467d74', 'mov', 'sp, r7'], ['0x467d76', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x467d7a', 'push', '{r7, lr}'], ['0x467d7c', 'movs', 'r0, #0'], ['0x467d7e', 'sub', 'sp, #8'], ['0x467d80', 'movw', 'r1, #0x53b'], ['0x467d84', 'mov', 'r2, r0'], ['0x467d86', 'add', 'r7, sp, #8'], ['0x467d88', 'mov', 'r3, r0'], ['0x467d8a', 'str', 'r0, [sp]'], ['0x467d8c', 'bl', '#0x467d40']]]}
- {'site': '0x467e5a', 'target': '0x467d40', 'contexts': [[['0x467e3a', 'cbz', 'r5, #0x467e4e'], ['0x467e3c', 'movs', 'r0, #0x14'], ['0x467e3e', 'blx', '#0x190454'], ['0x467e42', 'mov', 'r1, r5'], ['0x467e44', 'movs', 'r2, #0xe4'], ['0x467e46', 'mov', 'r4, r0'], ['0x467e48', 'bl', '#0x4582e0'], ['0x467e4c', 'b', '#0x467ec6'], ['0x467e4e', 'movs', 'r0, #1'], ['0x467e50', 'movw', 'r1, #0x231'], ['0x467e54', 'mov', 'r2, r5'], ['0x467e56', 'mov', 'r3, r5'], ['0x467e58', 'str', 'r5, [sp]'], ['0x467e5a', 'bl', '#0x467d40']], [['0x467e38', 'str', 'r4, [r4, r3]'], ['0x467e3a', 'cbz', 'r5, #0x467e4e'], ['0x467e3c', 'movs', 'r0, #0x14'], ['0x467e3e', 'blx', '#0x190454'], ['0x467e42', 'mov', 'r1, r5'], ['0x467e44', 'movs', 'r2, #0xe4'], ['0x467e46', 'mov', 'r4, r0'], ['0x467e48', 'bl', '#0x4582e0'], ['0x467e4c', 'b', '#0x467ec6'], ['0x467e4e', 'movs', 'r0, #1'], ['0x467e50', 'movw', 'r1, #0x231'], ['0x467e54', 'mov', 'r2, r5'], ['0x467e56', 'mov', 'r3, r5'], ['0x467e58', 'str', 'r5, [sp]'], ['0x467e5a', 'bl', '#0x467d40']]]}
- {'site': '0x467e74', 'target': '0x467d40', 'contexts': [[['0x467e54', 'mov', 'r2, r5'], ['0x467e56', 'mov', 'r3, r5'], ['0x467e58', 'str', 'r5, [sp]'], ['0x467e5a', 'bl', '#0x467d40'], ['0x467e5e', 'movs', 'r0, #1'], ['0x467e60', 'movs', 'r1, #0xa'], ['0x467e62', 'mov', 'r2, r5'], ['0x467e64', 'ldr', 'r3, [pc, #0x7c]'], ['0x467e66', 'b', '#0x467ea0'], ['0x467e68', 'movs', 'r0, #1'], ['0x467e6a', 'mov', 'r2, r5'], ['0x467e6c', 'mov', 'r3, r4'], ['0x467e6e', 'movw', 'r1, #0x237'], ['0x467e72', 'str', 'r4, [sp]'], ['0x467e74', 'bl', '#0x467d40']], [['0x467e52', 'movs', 'r1, #0x31'], ['0x467e54', 'mov', 'r2, r5'], ['0x467e56', 'mov', 'r3, r5'], ['0x467e58', 'str', 'r5, [sp]'], ['0x467e5a', 'bl', '#0x467d40'], ['0x467e5e', 'movs', 'r0, #1'], ['0x467e60', 'movs', 'r1, #0xa'], ['0x467e62', 'mov', 'r2, r5'], ['0x467e64', 'ldr', 'r3, [pc, #0x7c]'], ['0x467e66', 'b', '#0x467ea0'], ['0x467e68', 'movs', 'r0, #1'], ['0x467e6a', 'mov', 'r2, r5'], ['0x467e6c', 'mov', 'r3, r4'], ['0x467e6e', 'movw', 'r1, #0x237'], ['0x467e72', 'str', 'r4, [sp]'], ['0x467e74', 'bl', '#0x467d40']]]}
- {'site': '0x467e94', 'target': '0x467d40', 'contexts': [[['0x467e74', 'bl', '#0x467d40'], ['0x467e78', 'movs', 'r0, #1'], ['0x467e7a', 'movs', 'r1, #0xa'], ['0x467e7c', 'mov', 'r2, r4'], ['0x467e7e', 'ldr', 'r3, [pc, #0x68]'], ['0x467e80', 'str', 'r5, [sp]'], ['0x467e82', 'blx', '#0x1911b8'], ['0x467e86', 'b', '#0x467ec6'], ['0x467e88', 'movs', 'r0, #1'], ['0x467e8a', 'movw', 'r1, #0x23d'], ['0x467e8e', 'mov', 'r2, r5'], ['0x467e90', 'mov', 'r3, r5'], ['0x467e92', 'str', 'r5, [sp]'], ['0x467e94', 'bl', '#0x467d40']], [['0x467e72', 'str', 'r4, [sp]'], ['0x467e74', 'bl', '#0x467d40'], ['0x467e78', 'movs', 'r0, #1'], ['0x467e7a', 'movs', 'r1, #0xa'], ['0x467e7c', 'mov', 'r2, r4'], ['0x467e7e', 'ldr', 'r3, [pc, #0x68]'], ['0x467e80', 'str', 'r5, [sp]'], ['0x467e82', 'blx', '#0x1911b8'], ['0x467e86', 'b', '#0x467ec6'], ['0x467e88', 'movs', 'r0, #1'], ['0x467e8a', 'movw', 'r1, #0x23d'], ['0x467e8e', 'mov', 'r2, r5'], ['0x467e90', 'mov', 'r3, r5'], ['0x467e92', 'str', 'r5, [sp]'], ['0x467e94', 'bl', '#0x467d40']]]}
- {'site': '0x467eb2', 'target': '0x467d40', 'contexts': [[['0x467e92', 'str', 'r5, [sp]'], ['0x467e94', 'bl', '#0x467d40'], ['0x467e98', 'ldr', 'r3, [pc, #0x50]'], ['0x467e9a', 'movs', 'r0, #1'], ['0x467e9c', 'movs', 'r1, #0xa'], ['0x467e9e', 'mov', 'r2, r5'], ['0x467ea0', 'blx', '#0x1911b8'], ['0x467ea4', 'b', '#0x467ec4'], ['0x467ea6', 'movs', 'r0, #1'], ['0x467ea8', 'movw', 'r1, #0x243'], ['0x467eac', 'mov', 'r2, r4'], ['0x467eae', 'mov', 'r3, r5'], ['0x467eb0', 'str', 'r5, [sp]'], ['0x467eb2', 'bl', '#0x467d40']], [['0x467e90', 'mov', 'r3, r5'], ['0x467e92', 'str', 'r5, [sp]'], ['0x467e94', 'bl', '#0x467d40'], ['0x467e98', 'ldr', 'r3, [pc, #0x50]'], ['0x467e9a', 'movs', 'r0, #1'], ['0x467e9c', 'movs', 'r1, #0xa'], ['0x467e9e', 'mov', 'r2, r5'], ['0x467ea0', 'blx', '#0x1911b8'], ['0x467ea4', 'b', '#0x467ec4'], ['0x467ea6', 'movs', 'r0, #1'], ['0x467ea8', 'movw', 'r1, #0x243'], ['0x467eac', 'mov', 'r2, r4'], ['0x467eae', 'mov', 'r3, r5'], ['0x467eb0', 'str', 'r5, [sp]'], ['0x467eb2', 'bl', '#0x467d40']]]}
- {'site': '0x467f76', 'target': '0x467d40', 'contexts': [[['0x467f56', 'ldr', 'r4, [r7, #0x24]'], ['0x467f58', 'cbz', 'r4, #0x467f6a'], ['0x467f5a', 'mov', 'r1, r4'], ['0x467f5c', 'adds', 'r0, r7, #4'], ['0x467f5e', 'movs', 'r2, #0x20'], ['0x467f60', 'blx', '#0x1964f8'], ['0x467f64', 'ldrb.w', 'r4, [r7, #0x20]'], ['0x467f68', 'b', '#0x467fe0'], ['0x467f6a', 'movs', 'r0, #1'], ['0x467f6c', 'movw', 'r1, #0x2c3'], ['0x467f70', 'mov', 'r2, r4'], ['0x467f72', 'mov', 'r3, r4'], ['0x467f74', 'str', 'r4, [sp]'], ['0x467f76', 'bl', '#0x467d40']], [['0x467f54', 'cbnz', 'r0, #0x467f84'], ['0x467f56', 'ldr', 'r4, [r7, #0x24]'], ['0x467f58', 'cbz', 'r4, #0x467f6a'], ['0x467f5a', 'mov', 'r1, r4'], ['0x467f5c', 'adds', 'r0, r7, #4'], ['0x467f5e', 'movs', 'r2, #0x20'], ['0x467f60', 'blx', '#0x1964f8'], ['0x467f64', 'ldrb.w', 'r4, [r7, #0x20]'], ['0x467f68', 'b', '#0x467fe0'], ['0x467f6a', 'movs', 'r0, #1'], ['0x467f6c', 'movw', 'r1, #0x2c3'], ['0x467f70', 'mov', 'r2, r4'], ['0x467f72', 'mov', 'r3, r4'], ['0x467f74', 'str', 'r4, [sp]'], ['0x467f76', 'bl', '#0x467d40']]]}
- {'site': '0x467f90', 'target': '0x467d40', 'contexts': [[['0x467f70', 'mov', 'r2, r4'], ['0x467f72', 'mov', 'r3, r4'], ['0x467f74', 'str', 'r4, [sp]'], ['0x467f76', 'bl', '#0x467d40'], ['0x467f7a', 'movs', 'r0, #1'], ['0x467f7c', 'movs', 'r1, #0xa'], ['0x467f7e', 'mov', 'r2, r4'], ['0x467f80', 'ldr', 'r3, [pc, #0x78]'], ['0x467f82', 'b', '#0x467fb8'], ['0x467f84', 'movs', 'r0, #1'], ['0x467f86', 'movw', 'r1, #0x2c9'], ['0x467f8a', 'mov', 'r2, r5'], ['0x467f8c', 'mov', 'r3, r4'], ['0x467f8e', 'str', 'r4, [sp]'], ['0x467f90', 'bl', '#0x467d40']], [['0x467f6e', 'movs', 'r1, #0xc3'], ['0x467f70', 'mov', 'r2, r4'], ['0x467f72', 'mov', 'r3, r4'], ['0x467f74', 'str', 'r4, [sp]'], ['0x467f76', 'bl', '#0x467d40'], ['0x467f7a', 'movs', 'r0, #1'], ['0x467f7c', 'movs', 'r1, #0xa'], ['0x467f7e', 'mov', 'r2, r4'], ['0x467f80', 'ldr', 'r3, [pc, #0x78]'], ['0x467f82', 'b', '#0x467fb8'], ['0x467f84', 'movs', 'r0, #1'], ['0x467f86', 'movw', 'r1, #0x2c9'], ['0x467f8a', 'mov', 'r2, r5'], ['0x467f8c', 'mov', 'r3, r4'], ['0x467f8e', 'str', 'r4, [sp]'], ['0x467f90', 'bl', '#0x467d40']]]}
- {'site': '0x467fac', 'target': '0x467d40', 'contexts': [[['0x467f8c', 'mov', 'r3, r4'], ['0x467f8e', 'str', 'r4, [sp]'], ['0x467f90', 'bl', '#0x467d40'], ['0x467f94', 'str', 'r5, [sp]'], ['0x467f96', 'movs', 'r0, #1'], ['0x467f98', 'movs', 'r1, #0xa'], ['0x467f9a', 'mov', 'r2, r4'], ['0x467f9c', 'ldr', 'r3, [pc, #0x60]'], ['0x467f9e', 'b', '#0x467fd8'], ['0x467fa0', 'movs', 'r0, #1'], ['0x467fa2', 'movw', 'r1, #0x2cf'], ['0x467fa6', 'mov', 'r2, r5'], ['0x467fa8', 'mov', 'r3, r5'], ['0x467faa', 'str', 'r5, [sp]'], ['0x467fac', 'bl', '#0x467d40']], [['0x467f8a', 'mov', 'r2, r5'], ['0x467f8c', 'mov', 'r3, r4'], ['0x467f8e', 'str', 'r4, [sp]'], ['0x467f90', 'bl', '#0x467d40'], ['0x467f94', 'str', 'r5, [sp]'], ['0x467f96', 'movs', 'r0, #1'], ['0x467f98', 'movs', 'r1, #0xa'], ['0x467f9a', 'mov', 'r2, r4'], ['0x467f9c', 'ldr', 'r3, [pc, #0x60]'], ['0x467f9e', 'b', '#0x467fd8'], ['0x467fa0', 'movs', 'r0, #1'], ['0x467fa2', 'movw', 'r1, #0x2cf'], ['0x467fa6', 'mov', 'r2, r5'], ['0x467fa8', 'mov', 'r3, r5'], ['0x467faa', 'str', 'r5, [sp]'], ['0x467fac', 'bl', '#0x467d40']]]}
- {'site': '0x467fca', 'target': '0x467d40', 'contexts': [[['0x467faa', 'str', 'r5, [sp]'], ['0x467fac', 'bl', '#0x467d40'], ['0x467fb0', 'ldr', 'r3, [pc, #0x50]'], ['0x467fb2', 'movs', 'r0, #1'], ['0x467fb4', 'movs', 'r1, #0xa'], ['0x467fb6', 'mov', 'r2, r5'], ['0x467fb8', 'blx', '#0x1911b8'], ['0x467fbc', 'b', '#0x467fdc'], ['0x467fbe', 'movs', 'r0, #1'], ['0x467fc0', 'movw', 'r1, #0x2d5'], ['0x467fc4', 'mov', 'r2, r4'], ['0x467fc6', 'mov', 'r3, r5'], ['0x467fc8', 'str', 'r5, [sp]'], ['0x467fca', 'bl', '#0x467d40']], [['0x467fa8', 'mov', 'r3, r5'], ['0x467faa', 'str', 'r5, [sp]'], ['0x467fac', 'bl', '#0x467d40'], ['0x467fb0', 'ldr', 'r3, [pc, #0x50]'], ['0x467fb2', 'movs', 'r0, #1'], ['0x467fb4', 'movs', 'r1, #0xa'], ['0x467fb6', 'mov', 'r2, r5'], ['0x467fb8', 'blx', '#0x1911b8'], ['0x467fbc', 'b', '#0x467fdc'], ['0x467fbe', 'movs', 'r0, #1'], ['0x467fc0', 'movw', 'r1, #0x2d5'], ['0x467fc4', 'mov', 'r2, r4'], ['0x467fc6', 'mov', 'r3, r5'], ['0x467fc8', 'str', 'r5, [sp]'], ['0x467fca', 'bl', '#0x467d40']]]}
- {'site': '0x46808c', 'target': '0x467d40', 'contexts': [[['0x46806c', 'cbnz', 'r0, #0x46809a'], ['0x46806e', 'ldr', 'r4, [r7, #0x24]'], ['0x468070', 'cbz', 'r4, #0x468080'], ['0x468072', 'mov', 'r1, r4'], ['0x468074', 'adds', 'r0, r7, #4'], ['0x468076', 'movs', 'r2, #0x20'], ['0x468078', 'blx', '#0x1964f8'], ['0x46807c', 'ldr', 'r4, [r7, #0x20]'], ['0x46807e', 'b', '#0x4680f6'], ['0x468080', 'movs', 'r0, #1'], ['0x468082', 'mov.w', 'r1, #0x308'], ['0x468086', 'mov', 'r2, r4'], ['0x468088', 'mov', 'r3, r4'], ['0x46808a', 'str', 'r4, [sp]'], ['0x46808c', 'bl', '#0x467d40']], [['0x46806a', 'mov', 'r5, r0'], ['0x46806c', 'cbnz', 'r0, #0x46809a'], ['0x46806e', 'ldr', 'r4, [r7, #0x24]'], ['0x468070', 'cbz', 'r4, #0x468080'], ['0x468072', 'mov', 'r1, r4'], ['0x468074', 'adds', 'r0, r7, #4'], ['0x468076', 'movs', 'r2, #0x20'], ['0x468078', 'blx', '#0x1964f8'], ['0x46807c', 'ldr', 'r4, [r7, #0x20]'], ['0x46807e', 'b', '#0x4680f6'], ['0x468080', 'movs', 'r0, #1'], ['0x468082', 'mov.w', 'r1, #0x308'], ['0x468086', 'mov', 'r2, r4'], ['0x468088', 'mov', 'r3, r4'], ['0x46808a', 'str', 'r4, [sp]'], ['0x46808c', 'bl', '#0x467d40']]]}
- {'site': '0x4680a6', 'target': '0x467d40', 'contexts': [[['0x468086', 'mov', 'r2, r4'], ['0x468088', 'mov', 'r3, r4'], ['0x46808a', 'str', 'r4, [sp]'], ['0x46808c', 'bl', '#0x467d40'], ['0x468090', 'movs', 'r0, #1'], ['0x468092', 'movs', 'r1, #0xa'], ['0x468094', 'mov', 'r2, r4'], ['0x468096', 'ldr', 'r3, [pc, #0x7c]'], ['0x468098', 'b', '#0x4680ce'], ['0x46809a', 'movs', 'r0, #1'], ['0x46809c', 'movw', 'r1, #0x30e'], ['0x4680a0', 'mov', 'r2, r5'], ['0x4680a2', 'mov', 'r3, r4'], ['0x4680a4', 'str', 'r4, [sp]'], ['0x4680a6', 'bl', '#0x467d40']], [['0x468084', 'strb', 'r2, [r0, #5]'], ['0x468086', 'mov', 'r2, r4'], ['0x468088', 'mov', 'r3, r4'], ['0x46808a', 'str', 'r4, [sp]'], ['0x46808c', 'bl', '#0x467d40'], ['0x468090', 'movs', 'r0, #1'], ['0x468092', 'movs', 'r1, #0xa'], ['0x468094', 'mov', 'r2, r4'], ['0x468096', 'ldr', 'r3, [pc, #0x7c]'], ['0x468098', 'b', '#0x4680ce'], ['0x46809a', 'movs', 'r0, #1'], ['0x46809c', 'movw', 'r1, #0x30e'], ['0x4680a0', 'mov', 'r2, r5'], ['0x4680a2', 'mov', 'r3, r4'], ['0x4680a4', 'str', 'r4, [sp]'], ['0x4680a6', 'bl', '#0x467d40']]]}
- {'site': '0x4680c2', 'target': '0x467d40', 'contexts': [[['0x4680a2', 'mov', 'r3, r4'], ['0x4680a4', 'str', 'r4, [sp]'], ['0x4680a6', 'bl', '#0x467d40'], ['0x4680aa', 'str', 'r5, [sp]'], ['0x4680ac', 'movs', 'r0, #1'], ['0x4680ae', 'movs', 'r1, #0xa'], ['0x4680b0', 'mov', 'r2, r4'], ['0x4680b2', 'ldr', 'r3, [pc, #0x64]'], ['0x4680b4', 'b', '#0x4680ee'], ['0x4680b6', 'movs', 'r0, #1'], ['0x4680b8', 'mov.w', 'r1, #0x314'], ['0x4680bc', 'mov', 'r2, r5'], ['0x4680be', 'mov', 'r3, r5'], ['0x4680c0', 'str', 'r5, [sp]'], ['0x4680c2', 'bl', '#0x467d40']], [['0x4680a0', 'mov', 'r2, r5'], ['0x4680a2', 'mov', 'r3, r4'], ['0x4680a4', 'str', 'r4, [sp]'], ['0x4680a6', 'bl', '#0x467d40'], ['0x4680aa', 'str', 'r5, [sp]'], ['0x4680ac', 'movs', 'r0, #1'], ['0x4680ae', 'movs', 'r1, #0xa'], ['0x4680b0', 'mov', 'r2, r4'], ['0x4680b2', 'ldr', 'r3, [pc, #0x64]'], ['0x4680b4', 'b', '#0x4680ee'], ['0x4680b6', 'movs', 'r0, #1'], ['0x4680b8', 'mov.w', 'r1, #0x314'], ['0x4680bc', 'mov', 'r2, r5'], ['0x4680be', 'mov', 'r3, r5'], ['0x4680c0', 'str', 'r5, [sp]'], ['0x4680c2', 'bl', '#0x467d40']]]}
- {'site': '0x4680e0', 'target': '0x467d40', 'contexts': [[['0x4680c0', 'str', 'r5, [sp]'], ['0x4680c2', 'bl', '#0x467d40'], ['0x4680c6', 'ldr', 'r3, [pc, #0x54]'], ['0x4680c8', 'movs', 'r0, #1'], ['0x4680ca', 'movs', 'r1, #0xa'], ['0x4680cc', 'mov', 'r2, r5'], ['0x4680ce', 'blx', '#0x1911b8'], ['0x4680d2', 'b', '#0x4680f2'], ['0x4680d4', 'movs', 'r0, #1'], ['0x4680d6', 'movw', 'r1, #0x31a'], ['0x4680da', 'mov', 'r2, r4'], ['0x4680dc', 'mov', 'r3, r5'], ['0x4680de', 'str', 'r5, [sp]'], ['0x4680e0', 'bl', '#0x467d40']], [['0x4680be', 'mov', 'r3, r5'], ['0x4680c0', 'str', 'r5, [sp]'], ['0x4680c2', 'bl', '#0x467d40'], ['0x4680c6', 'ldr', 'r3, [pc, #0x54]'], ['0x4680c8', 'movs', 'r0, #1'], ['0x4680ca', 'movs', 'r1, #0xa'], ['0x4680cc', 'mov', 'r2, r5'], ['0x4680ce', 'blx', '#0x1911b8'], ['0x4680d2', 'b', '#0x4680f2'], ['0x4680d4', 'movs', 'r0, #1'], ['0x4680d6', 'movw', 'r1, #0x31a'], ['0x4680da', 'mov', 'r2, r4'], ['0x4680dc', 'mov', 'r3, r5'], ['0x4680de', 'str', 'r5, [sp]'], ['0x4680e0', 'bl', '#0x467d40']]]}
- {'site': '0x4681ac', 'target': '0x467d40', 'contexts': [[['0x46818c', 'str', 'r3, [r6, r0]'], ['0x46818e', 'cmp', 'r5, r0'], ['0x468190', 'bne', '#0x4681c2'], ['0x468192', 'adds', 'r3, r2, r1'], ['0x468194', 'cbz', 'r4, #0x46819e'], ['0x468196', 'ldr', 'r3, [r3, #4]'], ['0x468198', 'movs', 'r0, #1'], ['0x46819a', 'strb', 'r3, [r4]'], ['0x46819c', 'b', '#0x4681ca'], ['0x46819e', 'ldr', 'r5, [r3, #4]'], ['0x4681a0', 'movs', 'r0, #1'], ['0x4681a2', 'movw', 'r1, #0x4b4'], ['0x4681a6', 'mov', 'r3, r4'], ['0x4681a8', 'mov', 'r2, r5'], ['0x4681aa', 'str', 'r4, [sp]'], ['0x4681ac', 'bl', '#0x467d40']], [['0x46818a', 'ldr.w', 'r5, [r2, r3, lsl #3]'], ['0x46818e', 'cmp', 'r5, r0'], ['0x468190', 'bne', '#0x4681c2'], ['0x468192', 'adds', 'r3, r2, r1'], ['0x468194', 'cbz', 'r4, #0x46819e'], ['0x468196', 'ldr', 'r3, [r3, #4]'], ['0x468198', 'movs', 'r0, #1'], ['0x46819a', 'strb', 'r3, [r4]'], ['0x46819c', 'b', '#0x4681ca'], ['0x46819e', 'ldr', 'r5, [r3, #4]'], ['0x4681a0', 'movs', 'r0, #1'], ['0x4681a2', 'movw', 'r1, #0x4b4'], ['0x4681a6', 'mov', 'r3, r4'], ['0x4681a8', 'mov', 'r2, r5'], ['0x4681aa', 'str', 'r4, [sp]'], ['0x4681ac', 'bl', '#0x467d40']]]}
- {'site': '0x468276', 'target': '0x467d40', 'contexts': [[['0x468256', 'cbz', 'r5, #0x46826a'], ['0x468258', 'movs', 'r0, #0x14'], ['0x46825a', 'blx', '#0x190454'], ['0x46825e', 'mov', 'r1, r5'], ['0x468260', 'movs', 'r2, #0x60'], ['0x468262', 'mov', 'r4, r0'], ['0x468264', 'bl', '#0x4582e0'], ['0x468268', 'b', '#0x4682e2'], ['0x46826a', 'movs', 'r0, #1'], ['0x46826c', 'mov.w', 'r1, #0x278'], ['0x468270', 'mov', 'r2, r5'], ['0x468272', 'mov', 'r3, r5'], ['0x468274', 'str', 'r5, [sp]'], ['0x468276', 'bl', '#0x467d40']], [['0x468254', 'ldr', 'r5, [r7, #0x60]'], ['0x468256', 'cbz', 'r5, #0x46826a'], ['0x468258', 'movs', 'r0, #0x14'], ['0x46825a', 'blx', '#0x190454'], ['0x46825e', 'mov', 'r1, r5'], ['0x468260', 'movs', 'r2, #0x60'], ['0x468262', 'mov', 'r4, r0'], ['0x468264', 'bl', '#0x4582e0'], ['0x468268', 'b', '#0x4682e2'], ['0x46826a', 'movs', 'r0, #1'], ['0x46826c', 'mov.w', 'r1, #0x278'], ['0x468270', 'mov', 'r2, r5'], ['0x468272', 'mov', 'r3, r5'], ['0x468274', 'str', 'r5, [sp]'], ['0x468276', 'bl', '#0x467d40']]]}
- {'site': '0x468290', 'target': '0x467d40', 'contexts': [[['0x468270', 'mov', 'r2, r5'], ['0x468272', 'mov', 'r3, r5'], ['0x468274', 'str', 'r5, [sp]'], ['0x468276', 'bl', '#0x467d40'], ['0x46827a', 'movs', 'r0, #1'], ['0x46827c', 'movs', 'r1, #0xa'], ['0x46827e', 'mov', 'r2, r5'], ['0x468280', 'ldr', 'r3, [pc, #0x9c]'], ['0x468282', 'b', '#0x4682bc'], ['0x468284', 'movs', 'r0, #1'], ['0x468286', 'mov', 'r2, r5'], ['0x468288', 'mov', 'r3, r4'], ['0x46828a', 'movw', 'r1, #0x27e'], ['0x46828e', 'str', 'r4, [sp]'], ['0x468290', 'bl', '#0x467d40']], [['0x46826e', 'strb', 'r6, [r3, #4]'], ['0x468270', 'mov', 'r2, r5'], ['0x468272', 'mov', 'r3, r5'], ['0x468274', 'str', 'r5, [sp]'], ['0x468276', 'bl', '#0x467d40'], ['0x46827a', 'movs', 'r0, #1'], ['0x46827c', 'movs', 'r1, #0xa'], ['0x46827e', 'mov', 'r2, r5'], ['0x468280', 'ldr', 'r3, [pc, #0x9c]'], ['0x468282', 'b', '#0x4682bc'], ['0x468284', 'movs', 'r0, #1'], ['0x468286', 'mov', 'r2, r5'], ['0x468288', 'mov', 'r3, r4'], ['0x46828a', 'movw', 'r1, #0x27e'], ['0x46828e', 'str', 'r4, [sp]'], ['0x468290', 'bl', '#0x467d40']]]}
- {'site': '0x4682b0', 'target': '0x467d40', 'contexts': [[['0x468290', 'bl', '#0x467d40'], ['0x468294', 'movs', 'r0, #1'], ['0x468296', 'movs', 'r1, #0xa'], ['0x468298', 'mov', 'r2, r4'], ['0x46829a', 'ldr', 'r3, [pc, #0x88]'], ['0x46829c', 'str', 'r5, [sp]'], ['0x46829e', 'blx', '#0x1911b8'], ['0x4682a2', 'b', '#0x4682e2'], ['0x4682a4', 'movs', 'r0, #1'], ['0x4682a6', 'mov.w', 'r1, #0x284'], ['0x4682aa', 'mov', 'r2, r5'], ['0x4682ac', 'mov', 'r3, r5'], ['0x4682ae', 'str', 'r5, [sp]'], ['0x4682b0', 'bl', '#0x467d40']], [['0x46828e', 'str', 'r4, [sp]'], ['0x468290', 'bl', '#0x467d40'], ['0x468294', 'movs', 'r0, #1'], ['0x468296', 'movs', 'r1, #0xa'], ['0x468298', 'mov', 'r2, r4'], ['0x46829a', 'ldr', 'r3, [pc, #0x88]'], ['0x46829c', 'str', 'r5, [sp]'], ['0x46829e', 'blx', '#0x1911b8'], ['0x4682a2', 'b', '#0x4682e2'], ['0x4682a4', 'movs', 'r0, #1'], ['0x4682a6', 'mov.w', 'r1, #0x284'], ['0x4682aa', 'mov', 'r2, r5'], ['0x4682ac', 'mov', 'r3, r5'], ['0x4682ae', 'str', 'r5, [sp]'], ['0x4682b0', 'bl', '#0x467d40']]]}
- {'site': '0x4682ce', 'target': '0x467d40', 'contexts': [[['0x4682ae', 'str', 'r5, [sp]'], ['0x4682b0', 'bl', '#0x467d40'], ['0x4682b4', 'ldr', 'r3, [pc, #0x70]'], ['0x4682b6', 'movs', 'r0, #1'], ['0x4682b8', 'movs', 'r1, #0xa'], ['0x4682ba', 'mov', 'r2, r5'], ['0x4682bc', 'blx', '#0x1911b8'], ['0x4682c0', 'b', '#0x4682e0'], ['0x4682c2', 'movs', 'r0, #1'], ['0x4682c4', 'movw', 'r1, #0x28a'], ['0x4682c8', 'mov', 'r2, r4'], ['0x4682ca', 'mov', 'r3, r5'], ['0x4682cc', 'str', 'r5, [sp]'], ['0x4682ce', 'bl', '#0x467d40']], [['0x4682ac', 'mov', 'r3, r5'], ['0x4682ae', 'str', 'r5, [sp]'], ['0x4682b0', 'bl', '#0x467d40'], ['0x4682b4', 'ldr', 'r3, [pc, #0x70]'], ['0x4682b6', 'movs', 'r0, #1'], ['0x4682b8', 'movs', 'r1, #0xa'], ['0x4682ba', 'mov', 'r2, r5'], ['0x4682bc', 'blx', '#0x1911b8'], ['0x4682c0', 'b', '#0x4682e0'], ['0x4682c2', 'movs', 'r0, #1'], ['0x4682c4', 'movw', 'r1, #0x28a'], ['0x4682c8', 'mov', 'r2, r4'], ['0x4682ca', 'mov', 'r3, r5'], ['0x4682cc', 'str', 'r5, [sp]'], ['0x4682ce', 'bl', '#0x467d40']]]}
- {'site': '0x4682fa', 'target': '0x467d40', 'contexts': [[['0x4682da', 'str', 'r4, [sp]'], ['0x4682dc', 'blx', '#0x1911b8'], ['0x4682e0', 'mov', 'r4, r5'], ['0x4682e2', 'ldr', 'r1, [r7, #0x60]'], ['0x4682e4', 'cbz', 'r1, #0x46830c'], ['0x4682e6', 'ldr', 'r0, [r6]'], ['0x4682e8', 'blx', '#0x198648'], ['0x4682ec', 'b', '#0x46830c'], ['0x4682ee', 'str', 'r0, [sp]'], ['0x4682f0', 'movw', 'r1, #0x295'], ['0x4682f4', 'movs', 'r0, #1'], ['0x4682f6', 'mov', 'r2, r6'], ['0x4682f8', 'mov', 'r3, r4'], ['0x4682fa', 'bl', '#0x467d40']], [['0x4682d8', 'ldr', 'r3, [pc, #0x50]'], ['0x4682da', 'str', 'r4, [sp]'], ['0x4682dc', 'blx', '#0x1911b8'], ['0x4682e0', 'mov', 'r4, r5'], ['0x4682e2', 'ldr', 'r1, [r7, #0x60]'], ['0x4682e4', 'cbz', 'r1, #0x46830c'], ['0x4682e6', 'ldr', 'r0, [r6]'], ['0x4682e8', 'blx', '#0x198648'], ['0x4682ec', 'b', '#0x46830c'], ['0x4682ee', 'str', 'r0, [sp]'], ['0x4682f0', 'movw', 'r1, #0x295'], ['0x4682f4', 'movs', 'r0, #1'], ['0x4682f6', 'mov', 'r2, r6'], ['0x4682f8', 'mov', 'r3, r4'], ['0x4682fa', 'bl', '#0x467d40']]]}
- {'site': '0x468364', 'target': '0x467d40', 'contexts': [[['0x468344', 'str', 'r3, [r6, r0]'], ['0x468346', 'cmp', 'r5, r0'], ['0x468348', 'bne', '#0x46837a'], ['0x46834a', 'adds', 'r3, r2, r1'], ['0x46834c', 'cbz', 'r4, #0x468356'], ['0x46834e', 'ldr', 'r3, [r3, #4]'], ['0x468350', 'movs', 'r0, #1'], ['0x468352', 'str', 'r3, [r4]'], ['0x468354', 'b', '#0x468382'], ['0x468356', 'ldr', 'r5, [r3, #4]'], ['0x468358', 'movs', 'r0, #1'], ['0x46835a', 'movw', 'r1, #0x4ce'], ['0x46835e', 'mov', 'r3, r4'], ['0x468360', 'mov', 'r2, r5'], ['0x468362', 'str', 'r4, [sp]'], ['0x468364', 'bl', '#0x467d40']], [['0x468342', 'ldr.w', 'r5, [r2, r3, lsl #3]'], ['0x468346', 'cmp', 'r5, r0'], ['0x468348', 'bne', '#0x46837a'], ['0x46834a', 'adds', 'r3, r2, r1'], ['0x46834c', 'cbz', 'r4, #0x468356'], ['0x46834e', 'ldr', 'r3, [r3, #4]'], ['0x468350', 'movs', 'r0, #1'], ['0x468352', 'str', 'r3, [r4]'], ['0x468354', 'b', '#0x468382'], ['0x468356', 'ldr', 'r5, [r3, #4]'], ['0x468358', 'movs', 'r0, #1'], ['0x46835a', 'movw', 'r1, #0x4ce'], ['0x46835e', 'mov', 'r3, r4'], ['0x468360', 'mov', 'r2, r5'], ['0x468362', 'str', 'r4, [sp]'], ['0x468364', 'bl', '#0x467d40']]]}
- {'site': '0x468570', 'target': '0x467d40', 'contexts': [[['0x468550', 'ldc2', 'p5, c7, [r7], #-0x80'], ['0x468554', 'cmp.w', 'r8, #0'], ['0x468558', 'beq', '#0x468560'], ['0x46855a', 'ldrb.w', 'r3, [r5, #0xe1]'], ['0x46855e', 'b', '#0x468562'], ['0x468560', 'movs', 'r3, #0xff'], ['0x468562', 'strb', 'r3, [r4, #0x15]'], ['0x468564', 'b', '#0x4685a0'], ['0x468566', 'movs', 'r4, #0'], ['0x468568', 'movs', 'r0, #1'], ['0x46856a', 'movs', 'r1, #0xd2'], ['0x46856c', 'mov', 'r3, r4'], ['0x46856e', 'str', 'r4, [sp]'], ['0x468570', 'bl', '#0x467d40']], [['0x46854e', 'bl', '#0x467dc0'], ['0x468552', 'strb', 'r0, [r4, #0x14]'], ['0x468554', 'cmp.w', 'r8, #0'], ['0x468558', 'beq', '#0x468560'], ['0x46855a', 'ldrb.w', 'r3, [r5, #0xe1]'], ['0x46855e', 'b', '#0x468562'], ['0x468560', 'movs', 'r3, #0xff'], ['0x468562', 'strb', 'r3, [r4, #0x15]'], ['0x468564', 'b', '#0x4685a0'], ['0x468566', 'movs', 'r4, #0'], ['0x468568', 'movs', 'r0, #1'], ['0x46856a', 'movs', 'r1, #0xd2'], ['0x46856c', 'mov', 'r3, r4'], ['0x46856e', 'str', 'r4, [sp]'], ['0x468570', 'bl', '#0x467d40']]]}
- {'site': '0x468590', 'target': '0x467d40', 'contexts': [[['0x468570', 'bl', '#0x467d40'], ['0x468574', 'ldr', 'r3, [r5, #0x14]'], ['0x468576', 'movs', 'r0, #1'], ['0x468578', 'movs', 'r1, #0xa'], ['0x46857a', 'mov', 'r2, r4'], ['0x46857c', 'str', 'r3, [sp]'], ['0x46857e', 'ldr', 'r3, [pc, #0x84]'], ['0x468580', 'blx', '#0x1911b8'], ['0x468584', 'b', '#0x4685a0'], ['0x468586', 'str', 'r0, [sp]'], ['0x468588', 'movs', 'r1, #0xd8'], ['0x46858a', 'movs', 'r0, #1'], ['0x46858c', 'mov', 'r2, r5'], ['0x46858e', 'mov', 'r3, r5'], ['0x468590', 'bl', '#0x467d40']], [['0x46856e', 'str', 'r4, [sp]'], ['0x468570', 'bl', '#0x467d40'], ['0x468574', 'ldr', 'r3, [r5, #0x14]'], ['0x468576', 'movs', 'r0, #1'], ['0x468578', 'movs', 'r1, #0xa'], ['0x46857a', 'mov', 'r2, r4'], ['0x46857c', 'str', 'r3, [sp]'], ['0x46857e', 'ldr', 'r3, [pc, #0x84]'], ['0x468580', 'blx', '#0x1911b8'], ['0x468584', 'b', '#0x4685a0'], ['0x468586', 'str', 'r0, [sp]'], ['0x468588', 'movs', 'r1, #0xd8'], ['0x46858a', 'movs', 'r0, #1'], ['0x46858c', 'mov', 'r2, r5'], ['0x46858e', 'mov', 'r3, r5'], ['0x468590', 'bl', '#0x467d40']]]}
- {'site': '0x4685b4', 'target': '0x467d40', 'contexts': [[['0x468594', 'movs', 'r0, #1'], ['0x468596', 'movs', 'r1, #0xa'], ['0x468598', 'mov', 'r2, r5'], ['0x46859a', 'ldr', 'r3, [pc, #0x6c]'], ['0x46859c', 'blx', '#0x1911b8'], ['0x4685a0', 'ldr', 'r3, [r6]'], ['0x4685a2', 'mov', 'r0, r6'], ['0x4685a4', 'ldr', 'r3, [r3, #8]'], ['0x4685a6', 'blx', 'r3'], ['0x4685a8', 'b', '#0x4685dc'], ['0x4685aa', 'str', 'r0, [sp]'], ['0x4685ac', 'movs', 'r1, #0xdf'], ['0x4685ae', 'movs', 'r0, #1'], ['0x4685b0', 'mov', 'r2, r6'], ['0x4685b2', 'mov', 'r3, r6'], ['0x4685b4', 'bl', '#0x467d40']], []]}
- {'site': '0x4685cc', 'target': '0x467d40', 'contexts': [[['0x4685ac', 'movs', 'r1, #0xdf'], ['0x4685ae', 'movs', 'r0, #1'], ['0x4685b0', 'mov', 'r2, r6'], ['0x4685b2', 'mov', 'r3, r6'], ['0x4685b4', 'bl', '#0x467d40'], ['0x4685b8', 'movs', 'r0, #1'], ['0x4685ba', 'movs', 'r1, #0xa'], ['0x4685bc', 'mov', 'r2, r6'], ['0x4685be', 'ldr', 'r3, [pc, #0x4c]'], ['0x4685c0', 'b', '#0x4685d8'], ['0x4685c2', 'movs', 'r0, #1'], ['0x4685c4', 'movs', 'r1, #0xe5'], ['0x4685c6', 'mov', 'r2, r4'], ['0x4685c8', 'mov', 'r3, r4'], ['0x4685ca', 'str', 'r4, [sp]'], ['0x4685cc', 'bl', '#0x467d40']], [['0x4685aa', 'str', 'r0, [sp]'], ['0x4685ac', 'movs', 'r1, #0xdf'], ['0x4685ae', 'movs', 'r0, #1'], ['0x4685b0', 'mov', 'r2, r6'], ['0x4685b2', 'mov', 'r3, r6'], ['0x4685b4', 'bl', '#0x467d40'], ['0x4685b8', 'movs', 'r0, #1'], ['0x4685ba', 'movs', 'r1, #0xa'], ['0x4685bc', 'mov', 'r2, r6'], ['0x4685be', 'ldr', 'r3, [pc, #0x4c]'], ['0x4685c0', 'b', '#0x4685d8'], ['0x4685c2', 'movs', 'r0, #1'], ['0x4685c4', 'movs', 'r1, #0xe5'], ['0x4685c6', 'mov', 'r2, r4'], ['0x4685c8', 'mov', 'r3, r4'], ['0x4685ca', 'str', 'r4, [sp]'], ['0x4685cc', 'bl', '#0x467d40']]]}
- {'site': '0x468664', 'target': '0x467d40', 'contexts': [[['0x468644', 'b', '#0x468674'], ['0x468646', 'bne', '#0x468674'], ['0x468648', 'ldr', 'r3, [r0]'], ['0x46864a', 'movs', 'r1, #0xa'], ['0x46864c', 'movs', 'r0, #1'], ['0x46864e', 'str', 'r3, [sp]'], ['0x468650', 'ldr', 'r3, [pc, #0x7c]'], ['0x468652', 'blx', '#0x1911b8'], ['0x468656', 'b', '#0x4686a2'], ['0x468658', 'movs', 'r0, #1'], ['0x46865a', 'mov.w', 'r1, #0x186'], ['0x46865e', 'mov', 'r2, r4'], ['0x468660', 'mov', 'r3, r4'], ['0x468662', 'str', 'r4, [sp]'], ['0x468664', 'bl', '#0x467d40']], [['0x468642', 'uxtb', 'r5, r5'], ['0x468644', 'b', '#0x468674'], ['0x468646', 'bne', '#0x468674'], ['0x468648', 'ldr', 'r3, [r0]'], ['0x46864a', 'movs', 'r1, #0xa'], ['0x46864c', 'movs', 'r0, #1'], ['0x46864e', 'str', 'r3, [sp]'], ['0x468650', 'ldr', 'r3, [pc, #0x7c]'], ['0x468652', 'blx', '#0x1911b8'], ['0x468656', 'b', '#0x4686a2'], ['0x468658', 'movs', 'r0, #1'], ['0x46865a', 'mov.w', 'r1, #0x186'], ['0x46865e', 'mov', 'r2, r4'], ['0x468660', 'mov', 'r3, r4'], ['0x468662', 'str', 'r4, [sp]'], ['0x468664', 'bl', '#0x467d40']]]}
- {'site': '0x4686b0', 'target': '0x467d40', 'contexts': [[['0x468690', 'beq', '#0x4686c4'], ['0x468692', 'blo', '#0x46869a'], ['0x468694', 'cmp', 'r5, #2'], ['0x468696', 'bne', '#0x4686a2'], ['0x468698', 'b', '#0x46869e'], ['0x46869a', 'movs', 'r0, #1'], ['0x46869c', 'b', '#0x4686c6'], ['0x46869e', 'movs', 'r0, #3'], ['0x4686a0', 'b', '#0x4686c6'], ['0x4686a2', 'movs', 'r4, #0'], ['0x4686a4', 'movs', 'r0, #1'], ['0x4686a6', 'movw', 'r1, #0x199'], ['0x4686aa', 'mov', 'r2, r4'], ['0x4686ac', 'mov', 'r3, r4'], ['0x4686ae', 'str', 'r4, [sp]'], ['0x4686b0', 'bl', '#0x467d40']], [['0x46868e', 'cmp', 'r5, #1'], ['0x468690', 'beq', '#0x4686c4'], ['0x468692', 'blo', '#0x46869a'], ['0x468694', 'cmp', 'r5, #2'], ['0x468696', 'bne', '#0x4686a2'], ['0x468698', 'b', '#0x46869e'], ['0x46869a', 'movs', 'r0, #1'], ['0x46869c', 'b', '#0x4686c6'], ['0x46869e', 'movs', 'r0, #3'], ['0x4686a0', 'b', '#0x4686c6'], ['0x4686a2', 'movs', 'r4, #0'], ['0x4686a4', 'movs', 'r0, #1'], ['0x4686a6', 'movw', 'r1, #0x199'], ['0x4686aa', 'mov', 'r2, r4'], ['0x4686ac', 'mov', 'r3, r4'], ['0x4686ae', 'str', 'r4, [sp]'], ['0x4686b0', 'bl', '#0x467d40']]]}
- {'site': '0x46872e', 'target': '0x467d40', 'contexts': [[['0x46870e', 'bne', '#0x46873e'], ['0x468710', 'ldr', 'r3, [r0]'], ['0x468712', 'movs', 'r1, #0xa'], ['0x468714', 'movs', 'r0, #1'], ['0x468716', 'movs', 'r2, #0'], ['0x468718', 'str', 'r3, [sp]'], ['0x46871a', 'ldr', 'r3, [pc, #0x7c]'], ['0x46871c', 'blx', '#0x1911b8'], ['0x468720', 'b', '#0x46876c'], ['0x468722', 'movs', 'r0, #1'], ['0x468724', 'mov.w', 'r1, #0x1c0'], ['0x468728', 'mov', 'r2, r4'], ['0x46872a', 'mov', 'r3, r4'], ['0x46872c', 'str', 'r4, [sp]'], ['0x46872e', 'bl', '#0x467d40']], [['0x46870c', 'b', '#0x46873e'], ['0x46870e', 'bne', '#0x46873e'], ['0x468710', 'ldr', 'r3, [r0]'], ['0x468712', 'movs', 'r1, #0xa'], ['0x468714', 'movs', 'r0, #1'], ['0x468716', 'movs', 'r2, #0'], ['0x468718', 'str', 'r3, [sp]'], ['0x46871a', 'ldr', 'r3, [pc, #0x7c]'], ['0x46871c', 'blx', '#0x1911b8'], ['0x468720', 'b', '#0x46876c'], ['0x468722', 'movs', 'r0, #1'], ['0x468724', 'mov.w', 'r1, #0x1c0'], ['0x468728', 'mov', 'r2, r4'], ['0x46872a', 'mov', 'r3, r4'], ['0x46872c', 'str', 'r4, [sp]'], ['0x46872e', 'bl', '#0x467d40']]]}
- {'site': '0x46877a', 'target': '0x467d40', 'contexts': [[['0x46875a', 'beq', '#0x46878e'], ['0x46875c', 'blo', '#0x468764'], ['0x46875e', 'cmp', 'r5, #2'], ['0x468760', 'bne', '#0x46876c'], ['0x468762', 'b', '#0x468768'], ['0x468764', 'movs', 'r0, #4'], ['0x468766', 'b', '#0x468790'], ['0x468768', 'movs', 'r0, #6'], ['0x46876a', 'b', '#0x468790'], ['0x46876c', 'movs', 'r4, #0'], ['0x46876e', 'movs', 'r0, #1'], ['0x468770', 'movw', 'r1, #0x1d3'], ['0x468774', 'mov', 'r2, r4'], ['0x468776', 'mov', 'r3, r4'], ['0x468778', 'str', 'r4, [sp]'], ['0x46877a', 'bl', '#0x467d40']], [['0x468758', 'cmp', 'r5, #1'], ['0x46875a', 'beq', '#0x46878e'], ['0x46875c', 'blo', '#0x468764'], ['0x46875e', 'cmp', 'r5, #2'], ['0x468760', 'bne', '#0x46876c'], ['0x468762', 'b', '#0x468768'], ['0x468764', 'movs', 'r0, #4'], ['0x468766', 'b', '#0x468790'], ['0x468768', 'movs', 'r0, #6'], ['0x46876a', 'b', '#0x468790'], ['0x46876c', 'movs', 'r4, #0'], ['0x46876e', 'movs', 'r0, #1'], ['0x468770', 'movw', 'r1, #0x1d3'], ['0x468774', 'mov', 'r2, r4'], ['0x468776', 'mov', 'r3, r4'], ['0x468778', 'str', 'r4, [sp]'], ['0x46877a', 'bl', '#0x467d40']]]}
- {'site': '0x46882e', 'target': '0x467d40', 'contexts': [[['0x46880e', 'b', '#0x46881e'], ['0x468810', 'ldrb', 'r3, [r4, #0x11]'], ['0x468812', 'cbz', 'r3, #0x468818'], ['0x468814', 'movs', 'r3, #0xe'], ['0x468816', 'b', '#0x46881e'], ['0x468818', 'ldrb', 'r3, [r4, #0x13]'], ['0x46881a', 'cbz', 'r3, #0x46881e'], ['0x46881c', 'movs', 'r3, #0xf'], ['0x46881e', 'str', 'r3, [r4]'], ['0x468820', 'b', '#0x46883e'], ['0x468822', 'movs', 'r0, #1'], ['0x468824', 'movw', 'r1, #0x131'], ['0x468828', 'mov', 'r2, r4'], ['0x46882a', 'mov', 'r3, r4'], ['0x46882c', 'str', 'r4, [sp]'], ['0x46882e', 'bl', '#0x467d40']], [['0x46880c', 'movs', 'r3, #0xb'], ['0x46880e', 'b', '#0x46881e'], ['0x468810', 'ldrb', 'r3, [r4, #0x11]'], ['0x468812', 'cbz', 'r3, #0x468818'], ['0x468814', 'movs', 'r3, #0xe'], ['0x468816', 'b', '#0x46881e'], ['0x468818', 'ldrb', 'r3, [r4, #0x13]'], ['0x46881a', 'cbz', 'r3, #0x46881e'], ['0x46881c', 'movs', 'r3, #0xf'], ['0x46881e', 'str', 'r3, [r4]'], ['0x468820', 'b', '#0x46883e'], ['0x468822', 'movs', 'r0, #1'], ['0x468824', 'movw', 'r1, #0x131'], ['0x468828', 'mov', 'r2, r4'], ['0x46882a', 'mov', 'r3, r4'], ['0x46882c', 'str', 'r4, [sp]'], ['0x46882e', 'bl', '#0x467d40']]]}
- {'site': '0x4688f2', 'target': '0x467d40', 'contexts': [[['0x4688d2', 'ldrb', 'r2, [r4, #0x11]'], ['0x4688d4', 'b', '#0x4688e4'], ['0x4688d6', 'cmp', 'r5, #0xb'], ['0x4688d8', 'bne', '#0x4688de'], ['0x4688da', 'ldrb', 'r2, [r4, #0x13]'], ['0x4688dc', 'b', '#0x4688e4'], ['0x4688de', 'cmp', 'r5, #0xc'], ['0x4688e0', 'bne', '#0x468924'], ['0x4688e2', 'ldrb', 'r2, [r4, #0x14]'], ['0x4688e4', 'cbz', 'r2, #0x468924'], ['0x4688e6', 'movs', 'r0, #0'], ['0x4688e8', 'movw', 'r1, #0x1f7'], ['0x4688ec', 'str', 'r0, [sp]'], ['0x4688ee', 'ldr', 'r2, [r3]'], ['0x4688f0', 'mov', 'r3, r0'], ['0x4688f2', 'bl', '#0x467d40']], [['0x4688d0', 'bne', '#0x4688d6'], ['0x4688d2', 'ldrb', 'r2, [r4, #0x11]'], ['0x4688d4', 'b', '#0x4688e4'], ['0x4688d6', 'cmp', 'r5, #0xb'], ['0x4688d8', 'bne', '#0x4688de'], ['0x4688da', 'ldrb', 'r2, [r4, #0x13]'], ['0x4688dc', 'b', '#0x4688e4'], ['0x4688de', 'cmp', 'r5, #0xc'], ['0x4688e0', 'bne', '#0x468924'], ['0x4688e2', 'ldrb', 'r2, [r4, #0x14]'], ['0x4688e4', 'cbz', 'r2, #0x468924'], ['0x4688e6', 'movs', 'r0, #0'], ['0x4688e8', 'movw', 'r1, #0x1f7'], ['0x4688ec', 'str', 'r0, [sp]'], ['0x4688ee', 'ldr', 'r2, [r3]'], ['0x4688f0', 'mov', 'r3, r0'], ['0x4688f2', 'bl', '#0x467d40']]]}
- {'site': '0x468914', 'target': '0x467d40', 'contexts': [[], [['0x4688f2', 'bl', '#0x467d40'], ['0x4688f6', 'adds', 'r0, r7, #4'], ['0x4688f8', 'bl', '#0x4683bc'], ['0x4688fc', 'mov', 'r3, r0'], ['0x4688fe', 'mov', 'r0, r6'], ['0x468900', 'ldr', 'r1, [r3]'], ['0x468902', 'blx', '#0x1907c8'], ['0x468906', 'b', '#0x468924'], ['0x468908', 'movs', 'r0, #1'], ['0x46890a', 'mov.w', 'r1, #0x1fe'], ['0x46890e', 'mov', 'r2, r4'], ['0x468910', 'mov', 'r3, r4'], ['0x468912', 'str', 'r4, [sp]'], ['0x468914', 'bl', '#0x467d40']]]}
- {'site': '0x46894c', 'target': '0x467d40', 'contexts': [[['0x46892c', 'bl', '#0x468478'], ['0x468930', 'mov', 'r1, r7'], ['0x468932', 'str', 'r0, [r7]'], ['0x468934', 'adds', 'r0, r7, #4'], ['0x468936', 'bl', '#0x4683ac'], ['0x46893a', 'cmp', 'r0, #0'], ['0x46893c', 'bne', '#0x46887a'], ['0x46893e', 'b', '#0x46895c'], ['0x468940', 'str', 'r1, [sp]'], ['0x468942', 'movs', 'r0, #1'], ['0x468944', 'movw', 'r1, #0x206'], ['0x468948', 'mov', 'r2, r6'], ['0x46894a', 'mov', 'r3, r6'], ['0x46894c', 'bl', '#0x467d40']], [['0x46892a', 'stc2l', 'p7, c15, [sp, #-0x3fc]'], ['0x46892e', 'stc2', 'p6, c4, [r4, #0xe4]!'], ['0x468932', 'str', 'r0, [r7]'], ['0x468934', 'adds', 'r0, r7, #4'], ['0x468936', 'bl', '#0x4683ac'], ['0x46893a', 'cmp', 'r0, #0'], ['0x46893c', 'bne', '#0x46887a'], ['0x46893e', 'b', '#0x46895c'], ['0x468940', 'str', 'r1, [sp]'], ['0x468942', 'movs', 'r0, #1'], ['0x468944', 'movw', 'r1, #0x206'], ['0x468948', 'mov', 'r2, r6'], ['0x46894a', 'mov', 'r3, r6'], ['0x46894c', 'bl', '#0x467d40']]]}
- {'site': '0x46899e', 'target': '0x467d40', 'contexts': [[['0x46897e', 'adds', 'r0, r7, #4'], ['0x468980', 'bl', '#0x4683bc'], ['0x468984', 'ldr', 'r2, [r0, #4]'], ['0x468986', 'mov', 'r3, r0'], ['0x468988', 'ldr', 'r2, [r2]'], ['0x46898a', 'cmp', 'r2, r6'], ['0x46898c', 'bne', '#0x4689ba'], ['0x46898e', 'cbz', 'r4, #0x4689a6'], ['0x468990', 'ldr', 'r3, [r0]'], ['0x468992', 'movw', 'r1, #0x331'], ['0x468996', 'movs', 'r0, #0'], ['0x468998', 'mov', 'r2, r6'], ['0x46899a', 'str', 'r0, [sp]'], ['0x46899c', 'str', 'r3, [r4]'], ['0x46899e', 'bl', '#0x467d40']], [['0x46897c', 'b', '#0x4689c2'], ['0x46897e', 'adds', 'r0, r7, #4'], ['0x468980', 'bl', '#0x4683bc'], ['0x468984', 'ldr', 'r2, [r0, #4]'], ['0x468986', 'mov', 'r3, r0'], ['0x468988', 'ldr', 'r2, [r2]'], ['0x46898a', 'cmp', 'r2, r6'], ['0x46898c', 'bne', '#0x4689ba'], ['0x46898e', 'cbz', 'r4, #0x4689a6'], ['0x468990', 'ldr', 'r3, [r0]'], ['0x468992', 'movw', 'r1, #0x331'], ['0x468996', 'movs', 'r0, #0'], ['0x468998', 'mov', 'r2, r6'], ['0x46899a', 'str', 'r0, [sp]'], ['0x46899c', 'str', 'r3, [r4]'], ['0x46899e', 'bl', '#0x467d40']]]}
- {'site': '0x4689b2', 'target': '0x467d40', 'contexts': [[['0x468992', 'movw', 'r1, #0x331'], ['0x468996', 'movs', 'r0, #0'], ['0x468998', 'mov', 'r2, r6'], ['0x46899a', 'str', 'r0, [sp]'], ['0x46899c', 'str', 'r3, [r4]'], ['0x46899e', 'bl', '#0x467d40'], ['0x4689a2', 'movs', 'r0, #1'], ['0x4689a4', 'b', '#0x4689e8'], ['0x4689a6', 'str', 'r4, [sp]'], ['0x4689a8', 'movs', 'r0, #1'], ['0x4689aa', 'ldr', 'r2, [r3]'], ['0x4689ac', 'movw', 'r1, #0x337'], ['0x4689b0', 'mov', 'r3, r4'], ['0x4689b2', 'bl', '#0x467d40']], [['0x468990', 'ldr', 'r3, [r0]'], ['0x468992', 'movw', 'r1, #0x331'], ['0x468996', 'movs', 'r0, #0'], ['0x468998', 'mov', 'r2, r6'], ['0x46899a', 'str', 'r0, [sp]'], ['0x46899c', 'str', 'r3, [r4]'], ['0x46899e', 'bl', '#0x467d40'], ['0x4689a2', 'movs', 'r0, #1'], ['0x4689a4', 'b', '#0x4689e8'], ['0x4689a6', 'str', 'r4, [sp]'], ['0x4689a8', 'movs', 'r0, #1'], ['0x4689aa', 'ldr', 'r2, [r3]'], ['0x4689ac', 'movw', 'r1, #0x337'], ['0x4689b0', 'mov', 'r3, r4'], ['0x4689b2', 'bl', '#0x467d40']]]}
- {'site': '0x4689e2', 'target': '0x467d40', 'contexts': [[['0x4689c2', 'bl', '#0x468478'], ['0x4689c6', 'mov', 'r1, r7'], ['0x4689c8', 'str', 'r0, [r7]'], ['0x4689ca', 'adds', 'r0, r7, #4'], ['0x4689cc', 'bl', '#0x4683ac'], ['0x4689d0', 'mov', 'r5, r0'], ['0x4689d2', 'cmp', 'r0, #0'], ['0x4689d4', 'bne', '#0x46897e'], ['0x4689d6', 'str', 'r0, [sp]'], ['0x4689d8', 'movw', 'r1, #0x33f'], ['0x4689dc', 'movs', 'r0, #1'], ['0x4689de', 'mov', 'r2, r6'], ['0x4689e0', 'mov', 'r3, r5'], ['0x4689e2', 'bl', '#0x467d40']], [['0x4689c0', 'stc2', 'p7, c15, [r2, #-0x3fc]'], ['0x4689c4', 'ldc2l', 'p6, c4, [sb, #-0xe4]'], ['0x4689c8', 'str', 'r0, [r7]'], ['0x4689ca', 'adds', 'r0, r7, #4'], ['0x4689cc', 'bl', '#0x4683ac'], ['0x4689d0', 'mov', 'r5, r0'], ['0x4689d2', 'cmp', 'r0, #0'], ['0x4689d4', 'bne', '#0x46897e'], ['0x4689d6', 'str', 'r0, [sp]'], ['0x4689d8', 'movw', 'r1, #0x33f'], ['0x4689dc', 'movs', 'r0, #1'], ['0x4689de', 'mov', 'r2, r6'], ['0x4689e0', 'mov', 'r3, r5'], ['0x4689e2', 'bl', '#0x467d40']]]}
- {'site': '0x468a2a', 'target': '0x467d40', 'contexts': [[['0x468a0a', 'ldr', 'r2, [r3]'], ['0x468a0c', 'cmp', 'r2, r5'], ['0x468a0e', 'bne', '#0x468a68'], ['0x468a10', 'ldr', 'r2, [r3, #4]'], ['0x468a12', 'cmp.w', 'r2, #-1'], ['0x468a16', 'beq', '#0x468a48'], ['0x468a18', 'cbz', 'r4, #0x468a20'], ['0x468a1a', 'str', 'r2, [r4]'], ['0x468a1c', 'movs', 'r4, #1'], ['0x468a1e', 'b', '#0x468a84'], ['0x468a20', 'mov', 'r3, r4'], ['0x468a22', 'movs', 'r0, #1'], ['0x468a24', 'movw', 'r1, #0x35a'], ['0x468a28', 'str', 'r4, [sp]'], ['0x468a2a', 'bl', '#0x467d40']], [['0x468a08', 'ldr', 'r3, [r0, #4]'], ['0x468a0a', 'ldr', 'r2, [r3]'], ['0x468a0c', 'cmp', 'r2, r5'], ['0x468a0e', 'bne', '#0x468a68'], ['0x468a10', 'ldr', 'r2, [r3, #4]'], ['0x468a12', 'cmp.w', 'r2, #-1'], ['0x468a16', 'beq', '#0x468a48'], ['0x468a18', 'cbz', 'r4, #0x468a20'], ['0x468a1a', 'str', 'r2, [r4]'], ['0x468a1c', 'movs', 'r4, #1'], ['0x468a1e', 'b', '#0x468a84'], ['0x468a20', 'mov', 'r3, r4'], ['0x468a22', 'movs', 'r0, #1'], ['0x468a24', 'movw', 'r1, #0x35a'], ['0x468a28', 'str', 'r4, [sp]'], ['0x468a2a', 'bl', '#0x467d40']]]}
- {'site': '0x468a56', 'target': '0x467d40', 'contexts': [[['0x468a36', 'mov', 'r2, r4'], ['0x468a38', 'ldr', 'r3, [r0, #4]'], ['0x468a3a', 'movs', 'r0, #1'], ['0x468a3c', 'ldr', 'r3, [r3, #4]'], ['0x468a3e', 'str', 'r3, [sp]'], ['0x468a40', 'ldr', 'r3, [pc, #0x4c]'], ['0x468a42', 'blx', '#0x1911b8'], ['0x468a46', 'b', '#0x468a84'], ['0x468a48', 'movs', 'r4, #0'], ['0x468a4a', 'movs', 'r0, #1'], ['0x468a4c', 'mov', 'r2, r4'], ['0x468a4e', 'mov', 'r3, r4'], ['0x468a50', 'movw', 'r1, #0x361'], ['0x468a54', 'str', 'r4, [sp]'], ['0x468a56', 'bl', '#0x467d40']], [['0x468a34', 'movs', 'r1, #0xa'], ['0x468a36', 'mov', 'r2, r4'], ['0x468a38', 'ldr', 'r3, [r0, #4]'], ['0x468a3a', 'movs', 'r0, #1'], ['0x468a3c', 'ldr', 'r3, [r3, #4]'], ['0x468a3e', 'str', 'r3, [sp]'], ['0x468a40', 'ldr', 'r3, [pc, #0x4c]'], ['0x468a42', 'blx', '#0x1911b8'], ['0x468a46', 'b', '#0x468a84'], ['0x468a48', 'movs', 'r4, #0'], ['0x468a4a', 'movs', 'r0, #1'], ['0x468a4c', 'mov', 'r2, r4'], ['0x468a4e', 'mov', 'r3, r4'], ['0x468a50', 'movw', 'r1, #0x361'], ['0x468a54', 'str', 'r4, [sp]'], ['0x468a56', 'bl', '#0x467d40']]]}
- {'site': '0x468b30', 'target': '0x467d40', 'contexts': [[['0x468b10', 'bl', '#0x4683ac'], ['0x468b14', 'mov', 'r4, r0'], ['0x468b16', 'cmp', 'r0, #0'], ['0x468b18', 'bne', '#0x468aec'], ['0x468b1a', 'b', '#0x468b24'], ['0x468b1c', 'add.w', 'r7, r7, #8'], ['0x468b20', 'mov', 'sp, r7'], ['0x468b22', 'pop', '{r4, r5, r7, pc}'], ['0x468b24', 'str', 'r0, [sp]'], ['0x468b26', 'movw', 'r1, #0x3a7'], ['0x468b2a', 'movs', 'r0, #1'], ['0x468b2c', 'mov', 'r2, r5'], ['0x468b2e', 'mov', 'r3, r4'], ['0x468b30', 'bl', '#0x467d40']], [['0x468b0e', 'adds', 'r0, r7, #4'], ['0x468b10', 'bl', '#0x4683ac'], ['0x468b14', 'mov', 'r4, r0'], ['0x468b16', 'cmp', 'r0, #0'], ['0x468b18', 'bne', '#0x468aec'], ['0x468b1a', 'b', '#0x468b24'], ['0x468b1c', 'add.w', 'r7, r7, #8'], ['0x468b20', 'mov', 'sp, r7'], ['0x468b22', 'pop', '{r4, r5, r7, pc}'], ['0x468b24', 'str', 'r0, [sp]'], ['0x468b26', 'movw', 'r1, #0x3a7'], ['0x468b2a', 'movs', 'r0, #1'], ['0x468b2c', 'mov', 'r2, r5'], ['0x468b2e', 'mov', 'r3, r4'], ['0x468b30', 'bl', '#0x467d40']]]}
- {'site': '0x468b82', 'target': '0x467d40', 'contexts': [[['0x468b62', 'bl', '#0x468478'], ['0x468b66', 'mov', 'r1, r7'], ['0x468b68', 'str', 'r0, [r7]'], ['0x468b6a', 'adds', 'r0, r7, #4'], ['0x468b6c', 'bl', '#0x4683ac'], ['0x468b70', 'mov', 'r4, r0'], ['0x468b72', 'cmp', 'r0, #0'], ['0x468b74', 'bne', '#0x468b48'], ['0x468b76', 'str', 'r0, [sp]'], ['0x468b78', 'movw', 'r1, #0x41a'], ['0x468b7c', 'movs', 'r0, #1'], ['0x468b7e', 'mov', 'r2, r5'], ['0x468b80', 'mov', 'r3, r4'], ['0x468b82', 'bl', '#0x467d40']], [['0x468b60', 'ldc2', 'p7, c15, [r2], #-0x3fc'], ['0x468b64', 'stc2', 'p6, c4, [sb], {0x39}'], ['0x468b68', 'str', 'r0, [r7]'], ['0x468b6a', 'adds', 'r0, r7, #4'], ['0x468b6c', 'bl', '#0x4683ac'], ['0x468b70', 'mov', 'r4, r0'], ['0x468b72', 'cmp', 'r0, #0'], ['0x468b74', 'bne', '#0x468b48'], ['0x468b76', 'str', 'r0, [sp]'], ['0x468b78', 'movw', 'r1, #0x41a'], ['0x468b7c', 'movs', 'r0, #1'], ['0x468b7e', 'mov', 'r2, r5'], ['0x468b80', 'mov', 'r3, r4'], ['0x468b82', 'bl', '#0x467d40']]]}
- {'site': '0x468bca', 'target': '0x467d40', 'contexts': [[['0x468baa', 'cbz', 'r4, #0x468bd2'], ['0x468bac', 'ldr', 'r2, [r4]'], ['0x468bae', 'cmp', 'r2, r5'], ['0x468bb0', 'bne', '#0x468bee'], ['0x468bb2', 'ldrb', 'r2, [r4, #8]'], ['0x468bb4', 'cbz', 'r2, #0x468bee'], ['0x468bb6', 'ldrb', 'r2, [r4, #9]'], ['0x468bb8', 'cbz', 'r2, #0x468bee'], ['0x468bba', 'ldrb', 'r2, [r4, #0x12]'], ['0x468bbc', 'cbz', 'r2, #0x468bee'], ['0x468bbe', 'movs', 'r0, #0'], ['0x468bc0', 'movw', 'r1, #0x42f'], ['0x468bc4', 'str', 'r0, [sp]'], ['0x468bc6', 'mov', 'r2, r5'], ['0x468bc8', 'ldr', 'r3, [r3]'], ['0x468bca', 'bl', '#0x467d40']], [['0x468ba8', 'mov', 'r3, r0'], ['0x468baa', 'cbz', 'r4, #0x468bd2'], ['0x468bac', 'ldr', 'r2, [r4]'], ['0x468bae', 'cmp', 'r2, r5'], ['0x468bb0', 'bne', '#0x468bee'], ['0x468bb2', 'ldrb', 'r2, [r4, #8]'], ['0x468bb4', 'cbz', 'r2, #0x468bee'], ['0x468bb6', 'ldrb', 'r2, [r4, #9]'], ['0x468bb8', 'cbz', 'r2, #0x468bee'], ['0x468bba', 'ldrb', 'r2, [r4, #0x12]'], ['0x468bbc', 'cbz', 'r2, #0x468bee'], ['0x468bbe', 'movs', 'r0, #0'], ['0x468bc0', 'movw', 'r1, #0x42f'], ['0x468bc4', 'str', 'r0, [sp]'], ['0x468bc6', 'mov', 'r2, r5'], ['0x468bc8', 'ldr', 'r3, [r3]'], ['0x468bca', 'bl', '#0x467d40']]]}
- {'site': '0x468bde', 'target': '0x467d40', 'contexts': [[['0x468bbe', 'movs', 'r0, #0'], ['0x468bc0', 'movw', 'r1, #0x42f'], ['0x468bc4', 'str', 'r0, [sp]'], ['0x468bc6', 'mov', 'r2, r5'], ['0x468bc8', 'ldr', 'r3, [r3]'], ['0x468bca', 'bl', '#0x467d40'], ['0x468bce', 'movs', 'r0, #1'], ['0x468bd0', 'b', '#0x468c08'], ['0x468bd2', 'movs', 'r0, #1'], ['0x468bd4', 'movw', 'r1, #0x437'], ['0x468bd8', 'mov', 'r2, r4'], ['0x468bda', 'mov', 'r3, r4'], ['0x468bdc', 'str', 'r4, [sp]'], ['0x468bde', 'bl', '#0x467d40']], [['0x468bbc', 'cbz', 'r2, #0x468bee'], ['0x468bbe', 'movs', 'r0, #0'], ['0x468bc0', 'movw', 'r1, #0x42f'], ['0x468bc4', 'str', 'r0, [sp]'], ['0x468bc6', 'mov', 'r2, r5'], ['0x468bc8', 'ldr', 'r3, [r3]'], ['0x468bca', 'bl', '#0x467d40'], ['0x468bce', 'movs', 'r0, #1'], ['0x468bd0', 'b', '#0x468c08'], ['0x468bd2', 'movs', 'r0, #1'], ['0x468bd4', 'movw', 'r1, #0x437'], ['0x468bd8', 'mov', 'r2, r4'], ['0x468bda', 'mov', 'r3, r4'], ['0x468bdc', 'str', 'r4, [sp]'], ['0x468bde', 'bl', '#0x467d40']]]}
- {'site': '0x468c4e', 'target': '0x467d40', 'contexts': [[['0x468c2e', 'bne', '#0x468c72'], ['0x468c30', 'ldr', 'r4, [r0, #4]'], ['0x468c32', 'cbz', 'r4, #0x468c56'], ['0x468c34', 'ldrb', 'r3, [r4, #8]'], ['0x468c36', 'cbz', 'r3, #0x468c72'], ['0x468c38', 'ldrb', 'r3, [r4, #9]'], ['0x468c3a', 'cbz', 'r3, #0x468c72'], ['0x468c3c', 'ldrb', 'r3, [r4, #0x12]'], ['0x468c3e', 'cbz', 'r3, #0x468c72'], ['0x468c40', 'ldr', 'r3, [r4]'], ['0x468c42', 'movs', 'r0, #0'], ['0x468c44', 'mov.w', 'r1, #0x450'], ['0x468c48', 'mov', 'r2, r5'], ['0x468c4a', 'str', 'r3, [sp]'], ['0x468c4c', 'mov', 'r3, r5'], ['0x468c4e', 'bl', '#0x467d40']], [['0x468c2c', 'cmp', 'r3, r5'], ['0x468c2e', 'bne', '#0x468c72'], ['0x468c30', 'ldr', 'r4, [r0, #4]'], ['0x468c32', 'cbz', 'r4, #0x468c56'], ['0x468c34', 'ldrb', 'r3, [r4, #8]'], ['0x468c36', 'cbz', 'r3, #0x468c72'], ['0x468c38', 'ldrb', 'r3, [r4, #9]'], ['0x468c3a', 'cbz', 'r3, #0x468c72'], ['0x468c3c', 'ldrb', 'r3, [r4, #0x12]'], ['0x468c3e', 'cbz', 'r3, #0x468c72'], ['0x468c40', 'ldr', 'r3, [r4]'], ['0x468c42', 'movs', 'r0, #0'], ['0x468c44', 'mov.w', 'r1, #0x450'], ['0x468c48', 'mov', 'r2, r5'], ['0x468c4a', 'str', 'r3, [sp]'], ['0x468c4c', 'mov', 'r3, r5'], ['0x468c4e', 'bl', '#0x467d40']]]}
- {'site': '0x468c62', 'target': '0x467d40', 'contexts': [[['0x468c42', 'movs', 'r0, #0'], ['0x468c44', 'mov.w', 'r1, #0x450'], ['0x468c48', 'mov', 'r2, r5'], ['0x468c4a', 'str', 'r3, [sp]'], ['0x468c4c', 'mov', 'r3, r5'], ['0x468c4e', 'bl', '#0x467d40'], ['0x468c52', 'movs', 'r0, #1'], ['0x468c54', 'b', '#0x468c8c'], ['0x468c56', 'movs', 'r0, #1'], ['0x468c58', 'mov.w', 'r1, #0x458'], ['0x468c5c', 'mov', 'r2, r4'], ['0x468c5e', 'mov', 'r3, r4'], ['0x468c60', 'str', 'r4, [sp]'], ['0x468c62', 'bl', '#0x467d40']], [['0x468c40', 'ldr', 'r3, [r4]'], ['0x468c42', 'movs', 'r0, #0'], ['0x468c44', 'mov.w', 'r1, #0x450'], ['0x468c48', 'mov', 'r2, r5'], ['0x468c4a', 'str', 'r3, [sp]'], ['0x468c4c', 'mov', 'r3, r5'], ['0x468c4e', 'bl', '#0x467d40'], ['0x468c52', 'movs', 'r0, #1'], ['0x468c54', 'b', '#0x468c8c'], ['0x468c56', 'movs', 'r0, #1'], ['0x468c58', 'mov.w', 'r1, #0x458'], ['0x468c5c', 'mov', 'r2, r4'], ['0x468c5e', 'mov', 'r3, r4'], ['0x468c60', 'str', 'r4, [sp]'], ['0x468c62', 'bl', '#0x467d40']]]}
- {'site': '0x468cca', 'target': '0x467d40', 'contexts': [[['0x468caa', 'bl', '#0x4683bc'], ['0x468cae', 'ldr', 'r4, [r0, #4]'], ['0x468cb0', 'mov', 'r3, r0'], ['0x468cb2', 'cbz', 'r4, #0x468cd2'], ['0x468cb4', 'ldr', 'r2, [r4]'], ['0x468cb6', 'cmp', 'r2, r5'], ['0x468cb8', 'bne', '#0x468cee'], ['0x468cba', 'ldrb', 'r2, [r4, #0x14]'], ['0x468cbc', 'cbz', 'r2, #0x468cee'], ['0x468cbe', 'movs', 'r0, #0'], ['0x468cc0', 'movw', 'r1, #0x471'], ['0x468cc4', 'str', 'r0, [sp]'], ['0x468cc6', 'mov', 'r2, r5'], ['0x468cc8', 'ldr', 'r3, [r3]'], ['0x468cca', 'bl', '#0x467d40']], [['0x468ca8', 'adds', 'r0, r7, #4'], ['0x468caa', 'bl', '#0x4683bc'], ['0x468cae', 'ldr', 'r4, [r0, #4]'], ['0x468cb0', 'mov', 'r3, r0'], ['0x468cb2', 'cbz', 'r4, #0x468cd2'], ['0x468cb4', 'ldr', 'r2, [r4]'], ['0x468cb6', 'cmp', 'r2, r5'], ['0x468cb8', 'bne', '#0x468cee'], ['0x468cba', 'ldrb', 'r2, [r4, #0x14]'], ['0x468cbc', 'cbz', 'r2, #0x468cee'], ['0x468cbe', 'movs', 'r0, #0'], ['0x468cc0', 'movw', 'r1, #0x471'], ['0x468cc4', 'str', 'r0, [sp]'], ['0x468cc6', 'mov', 'r2, r5'], ['0x468cc8', 'ldr', 'r3, [r3]'], ['0x468cca', 'bl', '#0x467d40']]]}
- {'site': '0x468cde', 'target': '0x467d40', 'contexts': [[['0x468cbe', 'movs', 'r0, #0'], ['0x468cc0', 'movw', 'r1, #0x471'], ['0x468cc4', 'str', 'r0, [sp]'], ['0x468cc6', 'mov', 'r2, r5'], ['0x468cc8', 'ldr', 'r3, [r3]'], ['0x468cca', 'bl', '#0x467d40'], ['0x468cce', 'movs', 'r0, #1'], ['0x468cd0', 'b', '#0x468d08'], ['0x468cd2', 'movs', 'r0, #1'], ['0x468cd4', 'movw', 'r1, #0x479'], ['0x468cd8', 'mov', 'r2, r4'], ['0x468cda', 'mov', 'r3, r4'], ['0x468cdc', 'str', 'r4, [sp]'], ['0x468cde', 'bl', '#0x467d40']], [['0x468cbc', 'cbz', 'r2, #0x468cee'], ['0x468cbe', 'movs', 'r0, #0'], ['0x468cc0', 'movw', 'r1, #0x471'], ['0x468cc4', 'str', 'r0, [sp]'], ['0x468cc6', 'mov', 'r2, r5'], ['0x468cc8', 'ldr', 'r3, [r3]'], ['0x468cca', 'bl', '#0x467d40'], ['0x468cce', 'movs', 'r0, #1'], ['0x468cd0', 'b', '#0x468d08'], ['0x468cd2', 'movs', 'r0, #1'], ['0x468cd4', 'movw', 'r1, #0x479'], ['0x468cd8', 'mov', 'r2, r4'], ['0x468cda', 'mov', 'r3, r4'], ['0x468cdc', 'str', 'r4, [sp]'], ['0x468cde', 'bl', '#0x467d40']]]}
- {'site': '0x468d46', 'target': '0x467d40', 'contexts': [[['0x468d26', 'bl', '#0x4683bc'], ['0x468d2a', 'ldr', 'r3, [r0]'], ['0x468d2c', 'cmp', 'r3, r5'], ['0x468d2e', 'bne', '#0x468d6a'], ['0x468d30', 'ldr', 'r4, [r0, #4]'], ['0x468d32', 'cbz', 'r4, #0x468d4e'], ['0x468d34', 'ldrb', 'r3, [r4, #0x14]'], ['0x468d36', 'cbz', 'r3, #0x468d6a'], ['0x468d38', 'ldr', 'r3, [r4]'], ['0x468d3a', 'movs', 'r0, #0'], ['0x468d3c', 'movw', 'r1, #0x492'], ['0x468d40', 'mov', 'r2, r5'], ['0x468d42', 'str', 'r3, [sp]'], ['0x468d44', 'mov', 'r3, r5'], ['0x468d46', 'bl', '#0x467d40']], [['0x468d24', 'adds', 'r0, r7, #4'], ['0x468d26', 'bl', '#0x4683bc'], ['0x468d2a', 'ldr', 'r3, [r0]'], ['0x468d2c', 'cmp', 'r3, r5'], ['0x468d2e', 'bne', '#0x468d6a'], ['0x468d30', 'ldr', 'r4, [r0, #4]'], ['0x468d32', 'cbz', 'r4, #0x468d4e'], ['0x468d34', 'ldrb', 'r3, [r4, #0x14]'], ['0x468d36', 'cbz', 'r3, #0x468d6a'], ['0x468d38', 'ldr', 'r3, [r4]'], ['0x468d3a', 'movs', 'r0, #0'], ['0x468d3c', 'movw', 'r1, #0x492'], ['0x468d40', 'mov', 'r2, r5'], ['0x468d42', 'str', 'r3, [sp]'], ['0x468d44', 'mov', 'r3, r5'], ['0x468d46', 'bl', '#0x467d40']]]}
- {'site': '0x468d5a', 'target': '0x467d40', 'contexts': [[['0x468d3a', 'movs', 'r0, #0'], ['0x468d3c', 'movw', 'r1, #0x492'], ['0x468d40', 'mov', 'r2, r5'], ['0x468d42', 'str', 'r3, [sp]'], ['0x468d44', 'mov', 'r3, r5'], ['0x468d46', 'bl', '#0x467d40'], ['0x468d4a', 'movs', 'r0, #1'], ['0x468d4c', 'b', '#0x468d84'], ['0x468d4e', 'movs', 'r0, #1'], ['0x468d50', 'movw', 'r1, #0x49a'], ['0x468d54', 'mov', 'r2, r4'], ['0x468d56', 'mov', 'r3, r4'], ['0x468d58', 'str', 'r4, [sp]'], ['0x468d5a', 'bl', '#0x467d40']], [['0x468d38', 'ldr', 'r3, [r4]'], ['0x468d3a', 'movs', 'r0, #0'], ['0x468d3c', 'movw', 'r1, #0x492'], ['0x468d40', 'mov', 'r2, r5'], ['0x468d42', 'str', 'r3, [sp]'], ['0x468d44', 'mov', 'r3, r5'], ['0x468d46', 'bl', '#0x467d40'], ['0x468d4a', 'movs', 'r0, #1'], ['0x468d4c', 'b', '#0x468d84'], ['0x468d4e', 'movs', 'r0, #1'], ['0x468d50', 'movw', 'r1, #0x49a'], ['0x468d54', 'mov', 'r2, r4'], ['0x468d56', 'mov', 'r3, r4'], ['0x468d58', 'str', 'r4, [sp]'], ['0x468d5a', 'bl', '#0x467d40']]]}
- {'site': '0x468dee', 'target': '0x467d40', 'contexts': [[['0x468dce', 'mov', 'r0, r6'], ['0x468dd0', 'bl', '#0x468d14'], ['0x468dd4', 'cbz', 'r0, #0x468e24'], ['0x468dd6', 'b', '#0x468e26'], ['0x468dd8', 'adds', 'r2, #1'], ['0x468dda', 'cmp', 'r2, #7'], ['0x468ddc', 'bne', '#0x468db2'], ['0x468dde', 'movs', 'r4, #0'], ['0x468de0', 'b', '#0x468e26'], ['0x468de2', 'movs', 'r6, #0'], ['0x468de4', 'movs', 'r0, #1'], ['0x468de6', 'movw', 'r1, #0x3d7'], ['0x468dea', 'mov', 'r3, r6'], ['0x468dec', 'str', 'r6, [sp]'], ['0x468dee', 'bl', '#0x467d40']], [['0x468dcc', 'cbnz', 'r0, #0x468e26'], ['0x468dce', 'mov', 'r0, r6'], ['0x468dd0', 'bl', '#0x468d14'], ['0x468dd4', 'cbz', 'r0, #0x468e24'], ['0x468dd6', 'b', '#0x468e26'], ['0x468dd8', 'adds', 'r2, #1'], ['0x468dda', 'cmp', 'r2, #7'], ['0x468ddc', 'bne', '#0x468db2'], ['0x468dde', 'movs', 'r4, #0'], ['0x468de0', 'b', '#0x468e26'], ['0x468de2', 'movs', 'r6, #0'], ['0x468de4', 'movs', 'r0, #1'], ['0x468de6', 'movw', 'r1, #0x3d7'], ['0x468dea', 'mov', 'r3, r6'], ['0x468dec', 'str', 'r6, [sp]'], ['0x468dee', 'bl', '#0x467d40']]]}
- {'site': '0x468e12', 'target': '0x467d40', 'contexts': [[['0x468df2', 'ldr', 'r3, [r4, #0x14]'], ['0x468df4', 'movs', 'r0, #1'], ['0x468df6', 'movs', 'r1, #0xa'], ['0x468df8', 'mov', 'r2, r6'], ['0x468dfa', 'mov', 'r4, r6'], ['0x468dfc', 'str', 'r3, [sp]'], ['0x468dfe', 'ldr', 'r3, [pc, #0x5c]'], ['0x468e00', 'blx', '#0x1911b8'], ['0x468e04', 'b', '#0x468e26'], ['0x468e06', 'str', 'r0, [sp]'], ['0x468e08', 'mov', 'r2, r4'], ['0x468e0a', 'movs', 'r0, #1'], ['0x468e0c', 'mov', 'r3, r4'], ['0x468e0e', 'movw', 'r1, #0x3dd'], ['0x468e12', 'bl', '#0x467d40']], []]}
- {'site': '0x468e3e', 'target': '0x467d40', 'contexts': [[['0x468e1e', 'blx', '#0x1911b8'], ['0x468e22', 'b', '#0x468e26'], ['0x468e24', 'mov', 'r4, r0'], ['0x468e26', 'ldr', 'r3, [r5]'], ['0x468e28', 'mov', 'r0, r5'], ['0x468e2a', 'ldr', 'r3, [r3, #8]'], ['0x468e2c', 'blx', 'r3'], ['0x468e2e', 'b', '#0x468e4e'], ['0x468e30', 'str', 'r0, [sp]'], ['0x468e32', 'mov.w', 'r1, #0x3e4'], ['0x468e36', 'movs', 'r0, #1'], ['0x468e38', 'mov', 'r2, r5'], ['0x468e3a', 'mov', 'r3, r5'], ['0x468e3c', 'mov', 'r4, r5'], ['0x468e3e', 'bl', '#0x467d40']], [['0x468e1c', 'ldr', 'r3, [pc, #0x40]'], ['0x468e1e', 'blx', '#0x1911b8'], ['0x468e22', 'b', '#0x468e26'], ['0x468e24', 'mov', 'r4, r0'], ['0x468e26', 'ldr', 'r3, [r5]'], ['0x468e28', 'mov', 'r0, r5'], ['0x468e2a', 'ldr', 'r3, [r3, #8]'], ['0x468e2c', 'blx', 'r3'], ['0x468e2e', 'b', '#0x468e4e'], ['0x468e30', 'str', 'r0, [sp]'], ['0x468e32', 'mov.w', 'r1, #0x3e4'], ['0x468e36', 'movs', 'r0, #1'], ['0x468e38', 'mov', 'r2, r5'], ['0x468e3a', 'mov', 'r3, r5'], ['0x468e3c', 'mov', 'r4, r5'], ['0x468e3e', 'bl', '#0x467d40']]]}
- {'site': '0x4691ec', 'target': '0x4691a8', 'contexts': [[['0x4691cc', 'blx', '#0x192040'], ['0x4691d0', 'adds', 'r0, r7, #4'], ['0x4691d2', 'movs', 'r1, #0'], ['0x4691d4', 'bl', '#0x4683c6'], ['0x4691d8', 'bl', '#0x468478'], ['0x4691dc', 'mov', 'r1, r7'], ['0x4691de', 'str', 'r0, [r7]'], ['0x4691e0', 'adds', 'r0, r7, #4'], ['0x4691e2', 'bl', '#0x4683ac'], ['0x4691e6', 'cmp', 'r0, #0'], ['0x4691e8', 'bne', '#0x4691c2'], ['0x4691ea', 'ldr', 'r0, [pc, #0xc]'], ['0x4691ec', 'bl', '#0x4691a8']], [['0x4691ca', 'cbz', 'r0, #0x4691d0'], ['0x4691cc', 'blx', '#0x192040'], ['0x4691d0', 'adds', 'r0, r7, #4'], ['0x4691d2', 'movs', 'r1, #0'], ['0x4691d4', 'bl', '#0x4683c6'], ['0x4691d8', 'bl', '#0x468478'], ['0x4691dc', 'mov', 'r1, r7'], ['0x4691de', 'str', 'r0, [r7]'], ['0x4691e0', 'adds', 'r0, r7, #4'], ['0x4691e2', 'bl', '#0x4683ac'], ['0x4691e6', 'cmp', 'r0, #0'], ['0x4691e8', 'bne', '#0x4691c2'], ['0x4691ea', 'ldr', 'r0, [pc, #0xc]'], ['0x4691ec', 'bl', '#0x4691a8']]]}
- {'site': '0x469220', 'target': '0x467d40', 'contexts': [[['0x469200', 'ldr', 'r3, [pc, #0x38]'], ['0x469202', 'add', 'r7, sp, #8'], ['0x469204', 'ldr', 'r0, [r3]'], ['0x469206', 'ldr', 'r3, [pc, #0x38]'], ['0x469208', 'ldr', 'r1, [r3]'], ['0x46920a', 'blx', '#0x19881c'], ['0x46920e', 'mov', 'r5, r0'], ['0x469210', 'cbz', 'r0, #0x469232'], ['0x469212', 'movs', 'r4, #0'], ['0x469214', 'movs', 'r0, #1'], ['0x469216', 'mov.w', 'r1, #0x15a'], ['0x46921a', 'mov', 'r2, r5'], ['0x46921c', 'mov', 'r3, r4'], ['0x46921e', 'str', 'r4, [sp]'], ['0x469220', 'bl', '#0x467d40']], [['0x4691fe', 'sub', 'sp, #8'], ['0x469200', 'ldr', 'r3, [pc, #0x38]'], ['0x469202', 'add', 'r7, sp, #8'], ['0x469204', 'ldr', 'r0, [r3]'], ['0x469206', 'ldr', 'r3, [pc, #0x38]'], ['0x469208', 'ldr', 'r1, [r3]'], ['0x46920a', 'blx', '#0x19881c'], ['0x46920e', 'mov', 'r5, r0'], ['0x469210', 'cbz', 'r0, #0x469232'], ['0x469212', 'movs', 'r4, #0'], ['0x469214', 'movs', 'r0, #1'], ['0x469216', 'mov.w', 'r1, #0x15a'], ['0x46921a', 'mov', 'r2, r5'], ['0x46921c', 'mov', 'r3, r4'], ['0x46921e', 'str', 'r4, [sp]'], ['0x469220', 'bl', '#0x467d40']]]}
- {'site': '0x4694ea', 'target': '0x467d40', 'contexts': [[['0x4694ca', 'ldr', 'r1, [pc, #0xe8]'], ['0x4694cc', 'add.w', 'r2, r7, #0x10'], ['0x4694d0', 'bl', '#0x46940c'], ['0x4694d4', 'ldr', 'r0, [pc, #0xdc]'], ['0x4694d6', 'bl', '#0x4683e2'], ['0x4694da', 'cmp', 'r6, r0'], ['0x4694dc', 'bne', '#0x469520'], ['0x4694de', 'movs', 'r0, #1'], ['0x4694e0', 'movs', 'r1, #0x79'], ['0x4694e2', 'ldr', 'r2, [r7, #0x28]'], ['0x4694e4', 'mov', 'r3, r8'], ['0x4694e6', 'str.w', 'r8, [sp]'], ['0x4694ea', 'bl', '#0x467d40']], [['0x4694c8', 'movs', 'r0, r1'], ['0x4694ca', 'ldr', 'r1, [pc, #0xe8]'], ['0x4694cc', 'add.w', 'r2, r7, #0x10'], ['0x4694d0', 'bl', '#0x46940c'], ['0x4694d4', 'ldr', 'r0, [pc, #0xdc]'], ['0x4694d6', 'bl', '#0x4683e2'], ['0x4694da', 'cmp', 'r6, r0'], ['0x4694dc', 'bne', '#0x469520'], ['0x4694de', 'movs', 'r0, #1'], ['0x4694e0', 'movs', 'r1, #0x79'], ['0x4694e2', 'ldr', 'r2, [r7, #0x28]'], ['0x4694e4', 'mov', 'r3, r8'], ['0x4694e6', 'str.w', 'r8, [sp]'], ['0x4694ea', 'bl', '#0x467d40']]]}
- {'site': '0x469510', 'target': '0x467d40', 'contexts': [[['0x4694f0', 'movs', 'r0, #1'], ['0x4694f2', 'movs', 'r1, #0xa'], ['0x4694f4', 'mov', 'r2, r8'], ['0x4694f6', 'str', 'r3, [sp]'], ['0x4694f8', 'ldr', 'r3, [pc, #0xbc]'], ['0x4694fa', 'blx', '#0x1911b8'], ['0x4694fe', 'ldr', 'r0, [r7, #0x2c]'], ['0x469500', 'blx', '#0x192040'], ['0x469504', 'b', '#0x469520'], ['0x469506', 'movs', 'r0, #1'], ['0x469508', 'movs', 'r1, #0x80'], ['0x46950a', 'mov', 'r2, r6'], ['0x46950c', 'mov', 'r3, r6'], ['0x46950e', 'str', 'r6, [sp]'], ['0x469510', 'bl', '#0x467d40']], [['0x4694ee', 'ldr', 'r3, [r7, #0x28]'], ['0x4694f0', 'movs', 'r0, #1'], ['0x4694f2', 'movs', 'r1, #0xa'], ['0x4694f4', 'mov', 'r2, r8'], ['0x4694f6', 'str', 'r3, [sp]'], ['0x4694f8', 'ldr', 'r3, [pc, #0xbc]'], ['0x4694fa', 'blx', '#0x1911b8'], ['0x4694fe', 'ldr', 'r0, [r7, #0x2c]'], ['0x469500', 'blx', '#0x192040'], ['0x469504', 'b', '#0x469520'], ['0x469506', 'movs', 'r0, #1'], ['0x469508', 'movs', 'r1, #0x80'], ['0x46950a', 'mov', 'r2, r6'], ['0x46950c', 'mov', 'r3, r6'], ['0x46950e', 'str', 'r6, [sp]'], ['0x469510', 'bl', '#0x467d40']]]}
- {'site': '0x46953e', 'target': '0x467d40', 'contexts': [[['0x46951e', 'mcr', 'p8, #2, r6, c12, c11, #3'], ['0x469522', 'add.w', 'sl, sl, #4'], ['0x469526', 'adds', 'r3, #1'], ['0x469528', 'str', 'r3, [r7, #4]'], ['0x46952a', 'ldr', 'r3, [r4, #0x1c]'], ['0x46952c', 'ldr', 'r2, [r7, #4]'], ['0x46952e', 'cmp', 'r2, r3'], ['0x469530', 'blo', '#0x469480'], ['0x469532', 'b', '#0x46956e'], ['0x469534', 'movs', 'r6, #0'], ['0x469536', 'movs', 'r0, #1'], ['0x469538', 'movs', 'r1, #0x89'], ['0x46953a', 'mov', 'r3, r6'], ['0x46953c', 'str', 'r6, [sp]'], ['0x46953e', 'bl', '#0x467d40']], [['0x46951c', 'blx', '#0x1911b8'], ['0x469520', 'ldr', 'r3, [r7, #4]'], ['0x469522', 'add.w', 'sl, sl, #4'], ['0x469526', 'adds', 'r3, #1'], ['0x469528', 'str', 'r3, [r7, #4]'], ['0x46952a', 'ldr', 'r3, [r4, #0x1c]'], ['0x46952c', 'ldr', 'r2, [r7, #4]'], ['0x46952e', 'cmp', 'r2, r3'], ['0x469530', 'blo', '#0x469480'], ['0x469532', 'b', '#0x46956e'], ['0x469534', 'movs', 'r6, #0'], ['0x469536', 'movs', 'r0, #1'], ['0x469538', 'movs', 'r1, #0x89'], ['0x46953a', 'mov', 'r3, r6'], ['0x46953c', 'str', 'r6, [sp]'], ['0x46953e', 'bl', '#0x467d40']]]}
- {'site': '0x46955e', 'target': '0x467d40', 'contexts': [[['0x46953e', 'bl', '#0x467d40'], ['0x469542', 'ldr', 'r3, [r4, #0x14]'], ['0x469544', 'movs', 'r0, #1'], ['0x469546', 'movs', 'r1, #0xa'], ['0x469548', 'mov', 'r2, r6'], ['0x46954a', 'str', 'r3, [sp]'], ['0x46954c', 'ldr', 'r3, [pc, #0x70]'], ['0x46954e', 'blx', '#0x1911b8'], ['0x469552', 'b', '#0x46956e'], ['0x469554', 'str', 'r0, [sp]'], ['0x469556', 'movs', 'r1, #0x8f'], ['0x469558', 'movs', 'r0, #1'], ['0x46955a', 'mov', 'r2, r4'], ['0x46955c', 'mov', 'r3, r4'], ['0x46955e', 'bl', '#0x467d40']], [['0x46953c', 'str', 'r6, [sp]'], ['0x46953e', 'bl', '#0x467d40'], ['0x469542', 'ldr', 'r3, [r4, #0x14]'], ['0x469544', 'movs', 'r0, #1'], ['0x469546', 'movs', 'r1, #0xa'], ['0x469548', 'mov', 'r2, r6'], ['0x46954a', 'str', 'r3, [sp]'], ['0x46954c', 'ldr', 'r3, [pc, #0x70]'], ['0x46954e', 'blx', '#0x1911b8'], ['0x469552', 'b', '#0x46956e'], ['0x469554', 'str', 'r0, [sp]'], ['0x469556', 'movs', 'r1, #0x8f'], ['0x469558', 'movs', 'r0, #1'], ['0x46955a', 'mov', 'r2, r4'], ['0x46955c', 'mov', 'r3, r4'], ['0x46955e', 'bl', '#0x467d40']]]}
- {'site': '0x469582', 'target': '0x467d40', 'contexts': [[['0x469562', 'movs', 'r0, #1'], ['0x469564', 'movs', 'r1, #0xa'], ['0x469566', 'mov', 'r2, r4'], ['0x469568', 'ldr', 'r3, [pc, #0x58]'], ['0x46956a', 'blx', '#0x1911b8'], ['0x46956e', 'ldr', 'r3, [r5]'], ['0x469570', 'mov', 'r0, r5'], ['0x469572', 'ldr', 'r3, [r3, #8]'], ['0x469574', 'blx', 'r3'], ['0x469576', 'b', '#0x469592'], ['0x469578', 'str', 'r0, [sp]'], ['0x46957a', 'movs', 'r1, #0x96'], ['0x46957c', 'movs', 'r0, #1'], ['0x46957e', 'mov', 'r2, r5'], ['0x469580', 'mov', 'r3, r5'], ['0x469582', 'bl', '#0x467d40']], [['0x469560', 'umlal', 'r2, r0, pc, r1'], ['0x469564', 'movs', 'r1, #0xa'], ['0x469566', 'mov', 'r2, r4'], ['0x469568', 'ldr', 'r3, [pc, #0x58]'], ['0x46956a', 'blx', '#0x1911b8'], ['0x46956e', 'ldr', 'r3, [r5]'], ['0x469570', 'mov', 'r0, r5'], ['0x469572', 'ldr', 'r3, [r3, #8]'], ['0x469574', 'blx', 'r3'], ['0x469576', 'b', '#0x469592'], ['0x469578', 'str', 'r0, [sp]'], ['0x46957a', 'movs', 'r1, #0x96'], ['0x46957c', 'movs', 'r0, #1'], ['0x46957e', 'mov', 'r2, r5'], ['0x469580', 'mov', 'r3, r5'], ['0x469582', 'bl', '#0x467d40']]]}
- {'site': '0x4695da', 'target': '0x4691a8', 'contexts': [[['0x4695ba', 'lsls', 'r0, r7, #3'], ['0x4695bc', 'sbcs.w', 'r0, ip, r8, ror #3'], ['0x4695c0', 'subs.w', 'r0, r4, r8, ror #3']], [['0x4695b8', 'adc.w', 'r0, r3, r8, ror #3'], ['0x4695bc', 'sbcs.w', 'r0, ip, r8, ror #3'], ['0x4695c0', 'subs.w', 'r0, r4, r8, ror #3']]]}
- {'site': '0x4695fa', 'target': '0x467d40', 'contexts': [[['0x4695da', 'bl', '#0x4691a8'], ['0x4695de', 'ldr', 'r3, [pc, #0x4c]'], ['0x4695e0', 'mov', 'r1, r5'], ['0x4695e2', 'ldr', 'r2, [pc, #0x4c]'], ['0x4695e4', 'ldr', 'r0, [r3]'], ['0x4695e6', 'mov', 'r3, r4'], ['0x4695e8', 'blx', '#0x191494'], ['0x4695ec', 'mov', 'r5, r0'], ['0x4695ee', 'cbz', 'r0, #0x46960e'], ['0x4695f0', 'movs', 'r0, #1'], ['0x4695f2', 'movs', 'r1, #0x26'], ['0x4695f4', 'mov', 'r2, r5'], ['0x4695f6', 'mov', 'r3, r4'], ['0x4695f8', 'str', 'r4, [sp]'], ['0x4695fa', 'bl', '#0x467d40']], [['0x4695d8', 'str', 'r4, [r5]'], ['0x4695da', 'bl', '#0x4691a8'], ['0x4695de', 'ldr', 'r3, [pc, #0x4c]'], ['0x4695e0', 'mov', 'r1, r5'], ['0x4695e2', 'ldr', 'r2, [pc, #0x4c]'], ['0x4695e4', 'ldr', 'r0, [r3]'], ['0x4695e6', 'mov', 'r3, r4'], ['0x4695e8', 'blx', '#0x191494'], ['0x4695ec', 'mov', 'r5, r0'], ['0x4695ee', 'cbz', 'r0, #0x46960e'], ['0x4695f0', 'movs', 'r0, #1'], ['0x4695f2', 'movs', 'r1, #0x26'], ['0x4695f4', 'mov', 'r2, r5'], ['0x4695f6', 'mov', 'r3, r4'], ['0x4695f8', 'str', 'r4, [sp]'], ['0x4695fa', 'bl', '#0x467d40']]]}
- {'site': '0x46960e', 'target': '0x46941c', 'contexts': [[['0x4695ee', 'cbz', 'r0, #0x46960e'], ['0x4695f0', 'movs', 'r0, #1'], ['0x4695f2', 'movs', 'r1, #0x26'], ['0x4695f4', 'mov', 'r2, r5'], ['0x4695f6', 'mov', 'r3, r4'], ['0x4695f8', 'str', 'r4, [sp]'], ['0x4695fa', 'bl', '#0x467d40'], ['0x4695fe', 'movs', 'r0, #1'], ['0x469600', 'movs', 'r1, #0xa'], ['0x469602', 'mov', 'r2, r4'], ['0x469604', 'ldr', 'r3, [pc, #0x2c]'], ['0x469606', 'str', 'r5, [sp]'], ['0x469608', 'blx', '#0x1911b8'], ['0x46960c', 'b', '#0x46961a'], ['0x46960e', 'bl', '#0x46941c']], [['0x4695ec', 'mov', 'r5, r0'], ['0x4695ee', 'cbz', 'r0, #0x46960e'], ['0x4695f0', 'movs', 'r0, #1'], ['0x4695f2', 'movs', 'r1, #0x26'], ['0x4695f4', 'mov', 'r2, r5'], ['0x4695f6', 'mov', 'r3, r4'], ['0x4695f8', 'str', 'r4, [sp]'], ['0x4695fa', 'bl', '#0x467d40'], ['0x4695fe', 'movs', 'r0, #1'], ['0x469600', 'movs', 'r1, #0xa'], ['0x469602', 'mov', 'r2, r4'], ['0x469604', 'ldr', 'r3, [pc, #0x2c]'], ['0x469606', 'str', 'r5, [sp]'], ['0x469608', 'blx', '#0x1911b8'], ['0x46960c', 'b', '#0x46961a'], ['0x46960e', 'bl', '#0x46941c']]]}
- {'site': '0x469612', 'target': '0x468488', 'contexts': [[['0x4695f2', 'movs', 'r1, #0x26'], ['0x4695f4', 'mov', 'r2, r5'], ['0x4695f6', 'mov', 'r3, r4'], ['0x4695f8', 'str', 'r4, [sp]'], ['0x4695fa', 'bl', '#0x467d40'], ['0x4695fe', 'movs', 'r0, #1'], ['0x469600', 'movs', 'r1, #0xa'], ['0x469602', 'mov', 'r2, r4'], ['0x469604', 'ldr', 'r3, [pc, #0x2c]'], ['0x469606', 'str', 'r5, [sp]'], ['0x469608', 'blx', '#0x1911b8'], ['0x46960c', 'b', '#0x46961a'], ['0x46960e', 'bl', '#0x46941c'], ['0x469612', 'bl', '#0x468488']], [['0x4695f0', 'movs', 'r0, #1'], ['0x4695f2', 'movs', 'r1, #0x26'], ['0x4695f4', 'mov', 'r2, r5'], ['0x4695f6', 'mov', 'r3, r4'], ['0x4695f8', 'str', 'r4, [sp]'], ['0x4695fa', 'bl', '#0x467d40'], ['0x4695fe', 'movs', 'r0, #1'], ['0x469600', 'movs', 'r1, #0xa'], ['0x469602', 'mov', 'r2, r4'], ['0x469604', 'ldr', 'r3, [pc, #0x2c]'], ['0x469606', 'str', 'r5, [sp]'], ['0x469608', 'blx', '#0x1911b8'], ['0x46960c', 'b', '#0x46961a'], ['0x46960e', 'bl', '#0x46941c'], ['0x469612', 'bl', '#0x468488']]]}
- {'site': '0x469616', 'target': '0x4687a4', 'contexts': [[['0x4695f6', 'mov', 'r3, r4'], ['0x4695f8', 'str', 'r4, [sp]'], ['0x4695fa', 'bl', '#0x467d40'], ['0x4695fe', 'movs', 'r0, #1'], ['0x469600', 'movs', 'r1, #0xa'], ['0x469602', 'mov', 'r2, r4'], ['0x469604', 'ldr', 'r3, [pc, #0x2c]'], ['0x469606', 'str', 'r5, [sp]'], ['0x469608', 'blx', '#0x1911b8'], ['0x46960c', 'b', '#0x46961a'], ['0x46960e', 'bl', '#0x46941c'], ['0x469612', 'bl', '#0x468488'], ['0x469616', 'bl', '#0x4687a4']], [['0x4695f4', 'mov', 'r2, r5'], ['0x4695f6', 'mov', 'r3, r4'], ['0x4695f8', 'str', 'r4, [sp]'], ['0x4695fa', 'bl', '#0x467d40'], ['0x4695fe', 'movs', 'r0, #1'], ['0x469600', 'movs', 'r1, #0xa'], ['0x469602', 'mov', 'r2, r4'], ['0x469604', 'ldr', 'r3, [pc, #0x2c]'], ['0x469606', 'str', 'r5, [sp]'], ['0x469608', 'blx', '#0x1911b8'], ['0x46960c', 'b', '#0x46961a'], ['0x46960e', 'bl', '#0x46941c'], ['0x469612', 'bl', '#0x468488'], ['0x469616', 'bl', '#0x4687a4']]]}
- {'site': '0x481512', 'target': '0x4508fa', 'contexts': [[['0x4814f2', 'cbnz', 'r1, #0x481522'], ['0x4814f4', 'bl', '#0x4508f2'], ['0x4814f8', 'cmp', 'r5, r0'], ['0x4814fa', 'beq', '#0x481522'], ['0x4814fc', 'mov', 'r1, r6'], ['0x4814fe', 'adds', 'r0, r7, #4'], ['0x481500', 'bl', '#0x4511c8'], ['0x481504', 'mov', 'r8, r0'], ['0x481506', 'mov', 'r0, r5'], ['0x481508', 'bl', '#0x4511d0'], ['0x48150c', 'mov', 'r1, r8'], ['0x48150e', 'mov', 'r2, r0'], ['0x481510', 'mov', 'r0, r4'], ['0x481512', 'bl', '#0x4508fa']], [['0x4814f0', 'mov', 'r6, r3'], ['0x4814f2', 'cbnz', 'r1, #0x481522'], ['0x4814f4', 'bl', '#0x4508f2'], ['0x4814f8', 'cmp', 'r5, r0'], ['0x4814fa', 'beq', '#0x481522'], ['0x4814fc', 'mov', 'r1, r6'], ['0x4814fe', 'adds', 'r0, r7, #4'], ['0x481500', 'bl', '#0x4511c8'], ['0x481504', 'mov', 'r8, r0'], ['0x481506', 'mov', 'r0, r5'], ['0x481508', 'bl', '#0x4511d0'], ['0x48150c', 'mov', 'r1, r8'], ['0x48150e', 'mov', 'r2, r0'], ['0x481510', 'mov', 'r0, r4'], ['0x481512', 'bl', '#0x4508fa']]]}
- {'site': '0x481592', 'target': '0x4508fa', 'contexts': [[['0x481572', 'bl', '#0x4508f2'], ['0x481576', 'mov', 'sb, r0'], ['0x481578', 'b', '#0x4815ac'], ['0x48157a', 'mov', 'r1, r8'], ['0x48157c', 'add.w', 'r0, r7, #0x1c'], ['0x481580', 'bl', '#0x4511c8'], ['0x481584', 'mov', 'sb, r0'], ['0x481586', 'mov', 'r0, r6'], ['0x481588', 'bl', '#0x45275e'], ['0x48158c', 'mov', 'r1, sb'], ['0x48158e', 'mov', 'r2, r0'], ['0x481590', 'mov', 'r0, r5'], ['0x481592', 'bl', '#0x4508fa']], [['0x481570', 'mov', 'r0, r5'], ['0x481572', 'bl', '#0x4508f2'], ['0x481576', 'mov', 'sb, r0'], ['0x481578', 'b', '#0x4815ac'], ['0x48157a', 'mov', 'r1, r8'], ['0x48157c', 'add.w', 'r0, r7, #0x1c'], ['0x481580', 'bl', '#0x4511c8'], ['0x481584', 'mov', 'sb, r0'], ['0x481586', 'mov', 'r0, r6'], ['0x481588', 'bl', '#0x45275e'], ['0x48158c', 'mov', 'r1, sb'], ['0x48158e', 'mov', 'r2, r0'], ['0x481590', 'mov', 'r0, r5'], ['0x481592', 'bl', '#0x4508fa']]]}
- {'site': '0x481616', 'target': '0x4508fa', 'contexts': [[['0x4815f6', 'add.w', 'r0, r7, #0x10'], ['0x4815fa', 'bl', '#0x47f810'], ['0x4815fe', 'ldr', 'r0, [r7, #0x10]'], ['0x481600', 'bl', '#0x4511d0'], ['0x481604', 'mov', 'r1, r8'], ['0x481606', 'mov', 'r6, r0'], ['0x481608', 'add.w', 'r0, r7, #0x18'], ['0x48160c', 'bl', '#0x4511c8'], ['0x481610', 'mov', 'r1, r6'], ['0x481612', 'mov', 'r2, r0'], ['0x481614', 'mov', 'r0, r5'], ['0x481616', 'bl', '#0x4508fa']], [['0x4815f4', 'b', '#0x481644'], ['0x4815f6', 'add.w', 'r0, r7, #0x10'], ['0x4815fa', 'bl', '#0x47f810'], ['0x4815fe', 'ldr', 'r0, [r7, #0x10]'], ['0x481600', 'bl', '#0x4511d0'], ['0x481604', 'mov', 'r1, r8'], ['0x481606', 'mov', 'r6, r0'], ['0x481608', 'add.w', 'r0, r7, #0x18'], ['0x48160c', 'bl', '#0x4511c8'], ['0x481610', 'mov', 'r1, r6'], ['0x481612', 'mov', 'r2, r0'], ['0x481614', 'mov', 'r0, r5'], ['0x481616', 'bl', '#0x4508fa']]]}
- {'site': '0x49405a', 'target': '0x466558', 'contexts': [[], [['0x494038', 'blx', '#0x194068'], ['0x49403c', 'add.w', 'r7, r7, #8'], ['0x494040', 'mov', 'sp, r7'], ['0x494042', 'pop', '{r7, pc}'], ['0x494044', 'mov', 'r0, r7'], ['0x494046', 'blx', '#0x194068'], ['0x49404a', 'blx', '#0x191ed8'], ['0x49404e', 'nop', ''], ['0x494050', 'ldr', 'r3, [r6, #0x2c]'], ['0x494052', 'lsls', 'r7, r1, #3'], ['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558']]]}
- {'site': '0x49405e', 'target': '0x4695cc', 'contexts': [[['0x49403e', 'lsls', 'r0, r1, #0x1c'], ['0x494040', 'mov', 'sp, r7'], ['0x494042', 'pop', '{r7, pc}'], ['0x494044', 'mov', 'r0, r7'], ['0x494046', 'blx', '#0x194068'], ['0x49404a', 'blx', '#0x191ed8'], ['0x49404e', 'nop', ''], ['0x494050', 'ldr', 'r3, [r6, #0x2c]'], ['0x494052', 'lsls', 'r7, r1, #3'], ['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc']], [['0x49403c', 'add.w', 'r7, r7, #8'], ['0x494040', 'mov', 'sp, r7'], ['0x494042', 'pop', '{r7, pc}'], ['0x494044', 'mov', 'r0, r7'], ['0x494046', 'blx', '#0x194068'], ['0x49404a', 'blx', '#0x191ed8'], ['0x49404e', 'nop', ''], ['0x494050', 'ldr', 'r3, [r6, #0x2c]'], ['0x494052', 'lsls', 'r7, r1, #3'], ['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc']]]}
- {'site': '0x494062', 'target': '0x45ebac', 'contexts': [[['0x494042', 'pop', '{r7, pc}'], ['0x494044', 'mov', 'r0, r7'], ['0x494046', 'blx', '#0x194068'], ['0x49404a', 'blx', '#0x191ed8'], ['0x49404e', 'nop', ''], ['0x494050', 'ldr', 'r3, [r6, #0x2c]'], ['0x494052', 'lsls', 'r7, r1, #3'], ['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac']], [['0x494040', 'mov', 'sp, r7'], ['0x494042', 'pop', '{r7, pc}'], ['0x494044', 'mov', 'r0, r7'], ['0x494046', 'blx', '#0x194068'], ['0x49404a', 'blx', '#0x191ed8'], ['0x49404e', 'nop', ''], ['0x494050', 'ldr', 'r3, [r6, #0x2c]'], ['0x494052', 'lsls', 'r7, r1, #3'], ['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac']]]}
- {'site': '0x494066', 'target': '0x4982e4', 'contexts': [[['0x494046', 'blx', '#0x194068'], ['0x49404a', 'blx', '#0x191ed8'], ['0x49404e', 'nop', ''], ['0x494050', 'ldr', 'r3, [r6, #0x2c]'], ['0x494052', 'lsls', 'r7, r1, #3'], ['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac'], ['0x494066', 'bl', '#0x4982e4']], [['0x494044', 'mov', 'r0, r7'], ['0x494046', 'blx', '#0x194068'], ['0x49404a', 'blx', '#0x191ed8'], ['0x49404e', 'nop', ''], ['0x494050', 'ldr', 'r3, [r6, #0x2c]'], ['0x494052', 'lsls', 'r7, r1, #3'], ['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac'], ['0x494066', 'bl', '#0x4982e4']]]}
- {'site': '0x49406a', 'target': '0x4926d4', 'contexts': [[['0x49404a', 'blx', '#0x191ed8'], ['0x49404e', 'nop', ''], ['0x494050', 'ldr', 'r3, [r6, #0x2c]'], ['0x494052', 'lsls', 'r7, r1, #3'], ['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac'], ['0x494066', 'bl', '#0x4982e4'], ['0x49406a', 'bl', '#0x4926d4']], []]}
- {'site': '0x494070', 'target': '0x45250c', 'contexts': [[['0x494050', 'ldr', 'r3, [r6, #0x2c]'], ['0x494052', 'lsls', 'r7, r1, #3'], ['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac'], ['0x494066', 'bl', '#0x4982e4'], ['0x49406a', 'bl', '#0x4926d4'], ['0x49406e', 'ldr', 'r0, [r4, #4]'], ['0x494070', 'bl', '#0x45250c']], [['0x49404e', 'nop', ''], ['0x494050', 'ldr', 'r3, [r6, #0x2c]'], ['0x494052', 'lsls', 'r7, r1, #3'], ['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac'], ['0x494066', 'bl', '#0x4982e4'], ['0x49406a', 'bl', '#0x4926d4'], ['0x49406e', 'ldr', 'r0, [r4, #4]'], ['0x494070', 'bl', '#0x45250c']]]}
- {'site': '0x494074', 'target': '0x490f38', 'contexts': [[['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac'], ['0x494066', 'bl', '#0x4982e4'], ['0x49406a', 'bl', '#0x4926d4'], ['0x49406e', 'ldr', 'r0, [r4, #4]'], ['0x494070', 'bl', '#0x45250c'], ['0x494074', 'bl', '#0x490f38']], [['0x494052', 'lsls', 'r7, r1, #3'], ['0x494054', 'push', '{r4, r5, r7, lr}'], ['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac'], ['0x494066', 'bl', '#0x4982e4'], ['0x49406a', 'bl', '#0x4926d4'], ['0x49406e', 'ldr', 'r0, [r4, #4]'], ['0x494070', 'bl', '#0x45250c'], ['0x494074', 'bl', '#0x490f38']]]}
- {'site': '0x494078', 'target': '0x495578', 'contexts': [[['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac'], ['0x494066', 'bl', '#0x4982e4'], ['0x49406a', 'bl', '#0x4926d4'], ['0x49406e', 'ldr', 'r0, [r4, #4]'], ['0x494070', 'bl', '#0x45250c'], ['0x494074', 'bl', '#0x490f38'], ['0x494078', 'bl', '#0x495578']], [['0x494056', 'mov', 'r4, r0'], ['0x494058', 'add', 'r7, sp, #0'], ['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac'], ['0x494066', 'bl', '#0x4982e4'], ['0x49406a', 'bl', '#0x4926d4'], ['0x49406e', 'ldr', 'r0, [r4, #4]'], ['0x494070', 'bl', '#0x45250c'], ['0x494074', 'bl', '#0x490f38'], ['0x494078', 'bl', '#0x495578']]]}
- {'site': '0x49407c', 'target': '0x458490', 'contexts': [[], [['0x49405a', 'bl', '#0x466558'], ['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac'], ['0x494066', 'bl', '#0x4982e4'], ['0x49406a', 'bl', '#0x4926d4'], ['0x49406e', 'ldr', 'r0, [r4, #4]'], ['0x494070', 'bl', '#0x45250c'], ['0x494074', 'bl', '#0x490f38'], ['0x494078', 'bl', '#0x495578'], ['0x49407c', 'bl', '#0x458490']]]}
- {'site': '0x494080', 'target': '0x47b8c8', 'contexts': [[], [['0x49405e', 'bl', '#0x4695cc'], ['0x494062', 'bl', '#0x45ebac'], ['0x494066', 'bl', '#0x4982e4'], ['0x49406a', 'bl', '#0x4926d4'], ['0x49406e', 'ldr', 'r0, [r4, #4]'], ['0x494070', 'bl', '#0x45250c'], ['0x494074', 'bl', '#0x490f38'], ['0x494078', 'bl', '#0x495578'], ['0x49407c', 'bl', '#0x458490'], ['0x494080', 'bl', '#0x47b8c8']]]}
- {'site': '0x49408c', 'target': '0x476ef4', 'contexts': [[], [['0x49406a', 'bl', '#0x4926d4'], ['0x49406e', 'ldr', 'r0, [r4, #4]'], ['0x494070', 'bl', '#0x45250c'], ['0x494074', 'bl', '#0x490f38'], ['0x494078', 'bl', '#0x495578'], ['0x49407c', 'bl', '#0x458490'], ['0x494080', 'bl', '#0x47b8c8'], ['0x494084', 'movs', 'r2, #0x64'], ['0x494086', 'mov', 'r3, r2'], ['0x494088', 'ldr', 'r0, [r4, #4]'], ['0x49408a', 'movs', 'r1, #0x78'], ['0x49408c', 'bl', '#0x476ef4']]]}
- {'site': '0x494096', 'target': '0x471764', 'contexts': [[['0x494076', 'vhadd.u32', 'd31, d0, d1']], [['0x494074', 'bl', '#0x490f38'], ['0x494078', 'bl', '#0x495578'], ['0x49407c', 'bl', '#0x458490'], ['0x494080', 'bl', '#0x47b8c8'], ['0x494084', 'movs', 'r2, #0x64'], ['0x494086', 'mov', 'r3, r2'], ['0x494088', 'ldr', 'r0, [r4, #4]'], ['0x49408a', 'movs', 'r1, #0x78'], ['0x49408c', 'bl', '#0x476ef4'], ['0x494090', 'movs', 'r1, #0x32'], ['0x494092', 'movs', 'r0, #0x3c'], ['0x494094', 'mov', 'r2, r1'], ['0x494096', 'bl', '#0x471764']]]}
- {'site': '0x49409a', 'target': '0x48daa8', 'contexts': [[], [['0x494078', 'bl', '#0x495578'], ['0x49407c', 'bl', '#0x458490'], ['0x494080', 'bl', '#0x47b8c8'], ['0x494084', 'movs', 'r2, #0x64'], ['0x494086', 'mov', 'r3, r2'], ['0x494088', 'ldr', 'r0, [r4, #4]'], ['0x49408a', 'movs', 'r1, #0x78'], ['0x49408c', 'bl', '#0x476ef4'], ['0x494090', 'movs', 'r1, #0x32'], ['0x494092', 'movs', 'r0, #0x3c'], ['0x494094', 'mov', 'r2, r1'], ['0x494096', 'bl', '#0x471764'], ['0x49409a', 'bl', '#0x48daa8']]]}
- {'site': '0x4955a8', 'target': '0x4954ac', 'contexts': [[['0x495588', 'vnmls.f64', 'd4, d8, d14'], ['0x49558c', 'ldr', 'r1, [pc, #0x38]'], ['0x49558e', 'ldr', 'r2, [pc, #0x3c]'], ['0x495590', 'ldr', 'r0, [r3]'], ['0x495592', 'movs', 'r3, #0'], ['0x495594', 'blx', '#0x191938'], ['0x495598', 'cbz', 'r0, #0x4955a8'], ['0x49559a', 'str', 'r0, [sp]'], ['0x49559c', 'movs', 'r1, #0xa'], ['0x49559e', 'movs', 'r0, #1'], ['0x4955a0', 'movs', 'r2, #0'], ['0x4955a2', 'ldr', 'r3, [pc, #0x2c]'], ['0x4955a4', 'blx', '#0x1911b8'], ['0x4955a8', 'bl', '#0x4954ac']], [['0x495586', 'blx', '#0x1911b8'], ['0x49558a', 'ldr', 'r3, [pc, #0x38]'], ['0x49558c', 'ldr', 'r1, [pc, #0x38]'], ['0x49558e', 'ldr', 'r2, [pc, #0x3c]'], ['0x495590', 'ldr', 'r0, [r3]'], ['0x495592', 'movs', 'r3, #0'], ['0x495594', 'blx', '#0x191938'], ['0x495598', 'cbz', 'r0, #0x4955a8'], ['0x49559a', 'str', 'r0, [sp]'], ['0x49559c', 'movs', 'r1, #0xa'], ['0x49559e', 'movs', 'r0, #1'], ['0x4955a0', 'movs', 'r2, #0'], ['0x4955a2', 'ldr', 'r3, [pc, #0x2c]'], ['0x4955a4', 'blx', '#0x1911b8'], ['0x4955a8', 'bl', '#0x4954ac']]]}
- {'site': '0x498066', 'target': '0x497fcc', 'contexts': [[['0x498046', 'mov', 'r4, r0'], ['0x498048', 'add', 'r7, sp, #0'], ['0x49804a', 'cbz', 'r0, #0x49806c'], ['0x49804c', 'movs', 'r0, #0x14'], ['0x49804e', 'blx', '#0x190454'], ['0x498052', 'mov', 'r1, r4'], ['0x498054', 'movs', 'r2, #0x10'], ['0x498056', 'mov', 'r5, r0'], ['0x498058', 'bl', '#0x4582e0'], ['0x49805c', 'movs', 'r0, #0'], ['0x49805e', 'movw', 'r1, #0x157'], ['0x498062', 'ldr', 'r2, [r4, #4]'], ['0x498064', 'ldr', 'r3, [r4, #8]'], ['0x498066', 'bl', '#0x497fcc']], [['0x498044', 'push', '{r4, r5, r7, lr}'], ['0x498046', 'mov', 'r4, r0'], ['0x498048', 'add', 'r7, sp, #0'], ['0x49804a', 'cbz', 'r0, #0x49806c'], ['0x49804c', 'movs', 'r0, #0x14'], ['0x49804e', 'blx', '#0x190454'], ['0x498052', 'mov', 'r1, r4'], ['0x498054', 'movs', 'r2, #0x10'], ['0x498056', 'mov', 'r5, r0'], ['0x498058', 'bl', '#0x4582e0'], ['0x49805c', 'movs', 'r0, #0'], ['0x49805e', 'movw', 'r1, #0x157'], ['0x498062', 'ldr', 'r2, [r4, #4]'], ['0x498064', 'ldr', 'r3, [r4, #8]'], ['0x498066', 'bl', '#0x497fcc']]]}
- {'site': '0x498076', 'target': '0x497fcc', 'contexts': [[['0x498056', 'mov', 'r5, r0'], ['0x498058', 'bl', '#0x4582e0'], ['0x49805c', 'movs', 'r0, #0'], ['0x49805e', 'movw', 'r1, #0x157'], ['0x498062', 'ldr', 'r2, [r4, #4]'], ['0x498064', 'ldr', 'r3, [r4, #8]'], ['0x498066', 'bl', '#0x497fcc'], ['0x49806a', 'b', '#0x498088'], ['0x49806c', 'movs', 'r0, #1'], ['0x49806e', 'movw', 'r1, #0x161'], ['0x498072', 'mov', 'r2, r4'], ['0x498074', 'mov', 'r3, r4'], ['0x498076', 'bl', '#0x497fcc']], [['0x498054', 'movs', 'r2, #0x10'], ['0x498056', 'mov', 'r5, r0'], ['0x498058', 'bl', '#0x4582e0'], ['0x49805c', 'movs', 'r0, #0'], ['0x49805e', 'movw', 'r1, #0x157'], ['0x498062', 'ldr', 'r2, [r4, #4]'], ['0x498064', 'ldr', 'r3, [r4, #8]'], ['0x498066', 'bl', '#0x497fcc'], ['0x49806a', 'b', '#0x498088'], ['0x49806c', 'movs', 'r0, #1'], ['0x49806e', 'movw', 'r1, #0x161'], ['0x498072', 'mov', 'r2, r4'], ['0x498074', 'mov', 'r3, r4'], ['0x498076', 'bl', '#0x497fcc']]]}
- {'site': '0x4980bc', 'target': '0x497fcc', 'contexts': [[['0x49809c', 'mov', 'r4, r0'], ['0x49809e', 'cbz', 'r0, #0x4980b2'], ['0x4980a0', 'ldr', 'r1, [pc, #0x58]'], ['0x4980a2', 'mov', 'r2, r5'], ['0x4980a4', 'blx', '#0x191a80'], ['0x4980a8', 'mov', 'r0, r4'], ['0x4980aa', 'pop.w', '{r4, r5, r7, lr}'], ['0x4980ae', 'b.w', '#0x4cc0f8'], ['0x4980b2', 'movs', 'r0, #1'], ['0x4980b4', 'mov', 'r2, r4'], ['0x4980b6', 'mov', 'r3, r4'], ['0x4980b8', 'movw', 'r1, #0x171'], ['0x4980bc', 'bl', '#0x497fcc']], []]}
- {'site': '0x4980e0', 'target': '0x497fcc', 'contexts': [[['0x4980c0', 'movs', 'r0, #1'], ['0x4980c2', 'movs', 'r1, #0xa'], ['0x4980c4', 'mov', 'r2, r4'], ['0x4980c6', 'ldr', 'r3, [pc, #0x38]'], ['0x4980c8', 'blx', '#0x1911b8'], ['0x4980cc', 'ldr', 'r3, [r5]'], ['0x4980ce', 'mov', 'r0, r5'], ['0x4980d0', 'ldr', 'r3, [r3, #8]'], ['0x4980d2', 'blx', 'r3'], ['0x4980d4', 'pop', '{r4, r5, r7, pc}'], ['0x4980d6', 'movs', 'r0, #1'], ['0x4980d8', 'mov', 'r2, r5'], ['0x4980da', 'mov', 'r3, r5'], ['0x4980dc', 'mov.w', 'r1, #0x178'], ['0x4980e0', 'bl', '#0x497fcc']], [['0x4980be', 'vaddl.u8', 'q1, d6, d1'], ['0x4980c2', 'movs', 'r1, #0xa'], ['0x4980c4', 'mov', 'r2, r4'], ['0x4980c6', 'ldr', 'r3, [pc, #0x38]'], ['0x4980c8', 'blx', '#0x1911b8'], ['0x4980cc', 'ldr', 'r3, [r5]'], ['0x4980ce', 'mov', 'r0, r5'], ['0x4980d0', 'ldr', 'r3, [r3, #8]'], ['0x4980d2', 'blx', 'r3'], ['0x4980d4', 'pop', '{r4, r5, r7, pc}'], ['0x4980d6', 'movs', 'r0, #1'], ['0x4980d8', 'mov', 'r2, r5'], ['0x4980da', 'mov', 'r3, r5'], ['0x4980dc', 'mov.w', 'r1, #0x178'], ['0x4980e0', 'bl', '#0x497fcc']]]}
- {'site': '0x498190', 'target': '0x497fcc', 'contexts': [[['0x498170', 'bl', '#0x50fe18'], ['0x498174', 'movs', 'r3, #1'], ['0x498176', 'b', '#0x498182'], ['0x498178', 'movs', 'r0, #5'], ['0x49817a', 'mov', 'r1, r7'], ['0x49817c', 'bl', '#0x50fe18'], ['0x498180', 'movs', 'r3, #0'], ['0x498182', 'strb', 'r3, [r6]'], ['0x498184', 'b', '#0x4981a2'], ['0x498186', 'movs', 'r0, #1'], ['0x498188', 'movw', 'r1, #0x129'], ['0x49818c', 'mov', 'r2, r4'], ['0x49818e', 'mov', 'r3, r4'], ['0x498190', 'bl', '#0x497fcc']], [['0x49816e', 'mov', 'r1, r7'], ['0x498170', 'bl', '#0x50fe18'], ['0x498174', 'movs', 'r3, #1'], ['0x498176', 'b', '#0x498182'], ['0x498178', 'movs', 'r0, #5'], ['0x49817a', 'mov', 'r1, r7'], ['0x49817c', 'bl', '#0x50fe18'], ['0x498180', 'movs', 'r3, #0'], ['0x498182', 'strb', 'r3, [r6]'], ['0x498184', 'b', '#0x4981a2'], ['0x498186', 'movs', 'r0, #1'], ['0x498188', 'movw', 'r1, #0x129'], ['0x49818c', 'mov', 'r2, r4'], ['0x49818e', 'mov', 'r3, r4'], ['0x498190', 'bl', '#0x497fcc']]]}
- {'site': '0x4981d2', 'target': '0x497fcc', 'contexts': [[['0x4981b2', 'vpadal.s16', 'd4, d4'], ['0x4981b6', 'cbz', 'r0, #0x4981c8'], ['0x4981b8', 'ldr', 'r1, [pc, #0x60]'], ['0x4981ba', 'mov', 'r2, r5'], ['0x4981bc', 'blx', '#0x191a80'], ['0x4981c0', 'mov', 'r0, r4'], ['0x4981c2', 'bl', '#0x4cc0f8'], ['0x4981c6', 'b', '#0x498206'], ['0x4981c8', 'movs', 'r0, #1'], ['0x4981ca', 'mov', 'r2, r4'], ['0x4981cc', 'mov', 'r3, r4'], ['0x4981ce', 'movw', 'r1, #0x139'], ['0x4981d2', 'bl', '#0x497fcc']], [['0x4981b0', 'bl', '#0x4cc11c'], ['0x4981b4', 'mov', 'r4, r0'], ['0x4981b6', 'cbz', 'r0, #0x4981c8'], ['0x4981b8', 'ldr', 'r1, [pc, #0x60]'], ['0x4981ba', 'mov', 'r2, r5'], ['0x4981bc', 'blx', '#0x191a80'], ['0x4981c0', 'mov', 'r0, r4'], ['0x4981c2', 'bl', '#0x4cc0f8'], ['0x4981c6', 'b', '#0x498206'], ['0x4981c8', 'movs', 'r0, #1'], ['0x4981ca', 'mov', 'r2, r4'], ['0x4981cc', 'mov', 'r3, r4'], ['0x4981ce', 'movw', 'r1, #0x139'], ['0x4981d2', 'bl', '#0x497fcc']]]}
- {'site': '0x4981f6', 'target': '0x497fcc', 'contexts': [[['0x4981d6', 'movs', 'r0, #1'], ['0x4981d8', 'movs', 'r1, #0xa'], ['0x4981da', 'mov', 'r2, r4'], ['0x4981dc', 'ldr', 'r3, [pc, #0x40]'], ['0x4981de', 'blx', '#0x1911b8'], ['0x4981e2', 'ldr', 'r3, [r5]'], ['0x4981e4', 'mov', 'r0, r5'], ['0x4981e6', 'ldr', 'r3, [r3, #8]'], ['0x4981e8', 'blx', 'r3'], ['0x4981ea', 'b', '#0x498206'], ['0x4981ec', 'movs', 'r0, #1'], ['0x4981ee', 'mov.w', 'r1, #0x140'], ['0x4981f2', 'mov', 'r2, r5'], ['0x4981f4', 'mov', 'r3, r5'], ['0x4981f6', 'bl', '#0x497fcc']], [['0x4981d4', 'cdp2', 'p0, #0xf, c2, c11, c1, #0'], ['0x4981d8', 'movs', 'r1, #0xa'], ['0x4981da', 'mov', 'r2, r4'], ['0x4981dc', 'ldr', 'r3, [pc, #0x40]'], ['0x4981de', 'blx', '#0x1911b8'], ['0x4981e2', 'ldr', 'r3, [r5]'], ['0x4981e4', 'mov', 'r0, r5'], ['0x4981e6', 'ldr', 'r3, [r3, #8]'], ['0x4981e8', 'blx', 'r3'], ['0x4981ea', 'b', '#0x498206'], ['0x4981ec', 'movs', 'r0, #1'], ['0x4981ee', 'mov.w', 'r1, #0x140'], ['0x4981f2', 'mov', 'r2, r5'], ['0x4981f4', 'mov', 'r3, r5'], ['0x4981f6', 'bl', '#0x497fcc']]]}
- {'site': '0x498248', 'target': '0x497fcc', 'contexts': [[['0x498228', 'push', '{r4, r5, r7, lr}'], ['0x49822a', 'mov', 'r4, r0'], ['0x49822c', 'add', 'r7, sp, #0'], ['0x49822e', 'cbz', 'r0, #0x49824e'], ['0x498230', 'movs', 'r0, #0x14'], ['0x498232', 'blx', '#0x190454'], ['0x498236', 'mov', 'r1, r4'], ['0x498238', 'movs', 'r2, #0x10'], ['0x49823a', 'mov', 'r5, r0'], ['0x49823c', 'bl', '#0x4582e0'], ['0x498240', 'movs', 'r0, #0'], ['0x498242', 'movs', 'r1, #0xd3'], ['0x498244', 'ldr', 'r2, [r4, #4]'], ['0x498246', 'ldr', 'r3, [r4, #8]'], ['0x498248', 'bl', '#0x497fcc']], [['0x498226', 'lsls', 'r1, r7, #3'], ['0x498228', 'push', '{r4, r5, r7, lr}'], ['0x49822a', 'mov', 'r4, r0'], ['0x49822c', 'add', 'r7, sp, #0'], ['0x49822e', 'cbz', 'r0, #0x49824e'], ['0x498230', 'movs', 'r0, #0x14'], ['0x498232', 'blx', '#0x190454'], ['0x498236', 'mov', 'r1, r4'], ['0x498238', 'movs', 'r2, #0x10'], ['0x49823a', 'mov', 'r5, r0'], ['0x49823c', 'bl', '#0x4582e0'], ['0x498240', 'movs', 'r0, #0'], ['0x498242', 'movs', 'r1, #0xd3'], ['0x498244', 'ldr', 'r2, [r4, #4]'], ['0x498246', 'ldr', 'r3, [r4, #8]'], ['0x498248', 'bl', '#0x497fcc']]]}
- {'site': '0x498256', 'target': '0x497fcc', 'contexts': [[['0x498236', 'mov', 'r1, r4'], ['0x498238', 'movs', 'r2, #0x10'], ['0x49823a', 'mov', 'r5, r0'], ['0x49823c', 'bl', '#0x4582e0'], ['0x498240', 'movs', 'r0, #0'], ['0x498242', 'movs', 'r1, #0xd3'], ['0x498244', 'ldr', 'r2, [r4, #4]'], ['0x498246', 'ldr', 'r3, [r4, #8]'], ['0x498248', 'bl', '#0x497fcc'], ['0x49824c', 'b', '#0x498268'], ['0x49824e', 'movs', 'r0, #1'], ['0x498250', 'movs', 'r1, #0xdd'], ['0x498252', 'mov', 'r2, r4'], ['0x498254', 'mov', 'r3, r4'], ['0x498256', 'bl', '#0x497fcc']], [['0x498234', 'ldmdb', 'r0, {r0, r5, sb, sl, lr}'], ['0x498238', 'movs', 'r2, #0x10'], ['0x49823a', 'mov', 'r5, r0'], ['0x49823c', 'bl', '#0x4582e0'], ['0x498240', 'movs', 'r0, #0'], ['0x498242', 'movs', 'r1, #0xd3'], ['0x498244', 'ldr', 'r2, [r4, #4]'], ['0x498246', 'ldr', 'r3, [r4, #8]'], ['0x498248', 'bl', '#0x497fcc'], ['0x49824c', 'b', '#0x498268'], ['0x49824e', 'movs', 'r0, #1'], ['0x498250', 'movs', 'r1, #0xdd'], ['0x498252', 'mov', 'r2, r4'], ['0x498254', 'mov', 'r3, r4'], ['0x498256', 'bl', '#0x497fcc']]]}
- {'site': '0x49829a', 'target': '0x497fcc', 'contexts': [[['0x49827a', 'vmax.u16', 'd20, d0, d4'], ['0x49827e', 'cbz', 'r0, #0x498292'], ['0x498280', 'ldr', 'r1, [pc, #0x54]'], ['0x498282', 'mov', 'r2, r5'], ['0x498284', 'blx', '#0x191a80'], ['0x498288', 'mov', 'r0, r4'], ['0x49828a', 'pop.w', '{r4, r5, r7, lr}'], ['0x49828e', 'b.w', '#0x4cc0f8'], ['0x498292', 'movs', 'r0, #1'], ['0x498294', 'movs', 'r1, #0xed'], ['0x498296', 'mov', 'r2, r4'], ['0x498298', 'mov', 'r3, r4'], ['0x49829a', 'bl', '#0x497fcc']], [['0x498278', 'bl', '#0x4cc11c'], ['0x49827c', 'mov', 'r4, r0'], ['0x49827e', 'cbz', 'r0, #0x498292'], ['0x498280', 'ldr', 'r1, [pc, #0x54]'], ['0x498282', 'mov', 'r2, r5'], ['0x498284', 'blx', '#0x191a80'], ['0x498288', 'mov', 'r0, r4'], ['0x49828a', 'pop.w', '{r4, r5, r7, lr}'], ['0x49828e', 'b.w', '#0x4cc0f8'], ['0x498292', 'movs', 'r0, #1'], ['0x498294', 'movs', 'r1, #0xed'], ['0x498296', 'mov', 'r2, r4'], ['0x498298', 'mov', 'r3, r4'], ['0x49829a', 'bl', '#0x497fcc']]]}
- {'site': '0x4982bc', 'target': '0x497fcc', 'contexts': [[['0x49829c', 'cdp2', 'p0, #9, c2, c7, c1, #0'], ['0x4982a0', 'movs', 'r1, #0xa'], ['0x4982a2', 'mov', 'r2, r4'], ['0x4982a4', 'ldr', 'r3, [pc, #0x34]'], ['0x4982a6', 'blx', '#0x1911b8'], ['0x4982aa', 'ldr', 'r3, [r5]'], ['0x4982ac', 'mov', 'r0, r5'], ['0x4982ae', 'ldr', 'r3, [r3, #8]'], ['0x4982b0', 'blx', 'r3'], ['0x4982b2', 'pop', '{r4, r5, r7, pc}'], ['0x4982b4', 'movs', 'r0, #1'], ['0x4982b6', 'movs', 'r1, #0xf4'], ['0x4982b8', 'mov', 'r2, r5'], ['0x4982ba', 'mov', 'r3, r5'], ['0x4982bc', 'bl', '#0x497fcc']], [['0x49829a', 'bl', '#0x497fcc'], ['0x49829e', 'movs', 'r0, #1'], ['0x4982a0', 'movs', 'r1, #0xa'], ['0x4982a2', 'mov', 'r2, r4'], ['0x4982a4', 'ldr', 'r3, [pc, #0x34]'], ['0x4982a6', 'blx', '#0x1911b8'], ['0x4982aa', 'ldr', 'r3, [r5]'], ['0x4982ac', 'mov', 'r0, r5'], ['0x4982ae', 'ldr', 'r3, [r3, #8]'], ['0x4982b0', 'blx', 'r3'], ['0x4982b2', 'pop', '{r4, r5, r7, pc}'], ['0x4982b4', 'movs', 'r0, #1'], ['0x4982b6', 'movs', 'r1, #0xf4'], ['0x4982b8', 'mov', 'r2, r5'], ['0x4982ba', 'mov', 'r3, r5'], ['0x4982bc', 'bl', '#0x497fcc']]]}
- {'site': '0x4982ea', 'target': '0x498004', 'contexts': [[['0x4982ca', 'lsls', 'r0, r6'], ['0x4982cc', 'b.w', '#0x1911b4'], ['0x4982d0', 'bvs', '#0x49828c'], ['0x4982d2', 'lsls', 'r1, r7, #3'], ['0x4982d4', 'asrs', 'r6, r4'], ['0x4982d6', 'lsls', 'r2, r2, #2'], ['0x4982d8', 'movs', 'r1, r0'], ['0x4982da', 'asrs', 'r4, r0, #0x18'], ['0x4982dc', 'bvc', '#0x49830c'], ['0x4982de', 'lsls', 'r1, r7, #3'], ['0x4982e0', 'bvc', '#0x49837c'], ['0x4982e2', 'lsls', 'r1, r7, #3'], ['0x4982e4', 'push', '{r4, r7, lr}'], ['0x4982e6', 'sub', 'sp, #0xc'], ['0x4982e8', 'add', 'r7, sp, #8'], ['0x4982ea', 'bl', '#0x498004']], [['0x4982c8', 'pop.w', '{r4, r5, r7, lr}'], ['0x4982cc', 'b.w', '#0x1911b4'], ['0x4982d0', 'bvs', '#0x49828c'], ['0x4982d2', 'lsls', 'r1, r7, #3'], ['0x4982d4', 'asrs', 'r6, r4'], ['0x4982d6', 'lsls', 'r2, r2, #2'], ['0x4982d8', 'movs', 'r1, r0'], ['0x4982da', 'asrs', 'r4, r0, #0x18'], ['0x4982dc', 'bvc', '#0x49830c'], ['0x4982de', 'lsls', 'r1, r7, #3'], ['0x4982e0', 'bvc', '#0x49837c'], ['0x4982e2', 'lsls', 'r1, r7, #3'], ['0x4982e4', 'push', '{r4, r7, lr}'], ['0x4982e6', 'sub', 'sp, #0xc'], ['0x4982e8', 'add', 'r7, sp, #8'], ['0x4982ea', 'bl', '#0x498004']]]}
- {'site': '0x4982fa', 'target': '0x497fcc', 'contexts': [[['0x4982da', 'asrs', 'r4, r0, #0x18'], ['0x4982dc', 'bvc', '#0x49830c'], ['0x4982de', 'lsls', 'r1, r7, #3'], ['0x4982e0', 'bvc', '#0x49837c'], ['0x4982e2', 'lsls', 'r1, r7, #3'], ['0x4982e4', 'push', '{r4, r7, lr}'], ['0x4982e6', 'sub', 'sp, #0xc'], ['0x4982e8', 'add', 'r7, sp, #8'], ['0x4982ea', 'bl', '#0x498004'], ['0x4982ee', 'mov', 'r4, r0'], ['0x4982f0', 'cbz', 'r0, #0x49830c'], ['0x4982f2', 'movs', 'r0, #1'], ['0x4982f4', 'movs', 'r1, #0x22'], ['0x4982f6', 'mov', 'r2, r4'], ['0x4982f8', 'movs', 'r3, #0'], ['0x4982fa', 'bl', '#0x497fcc']], [['0x4982d8', 'movs', 'r1, r0'], ['0x4982da', 'asrs', 'r4, r0, #0x18'], ['0x4982dc', 'bvc', '#0x49830c'], ['0x4982de', 'lsls', 'r1, r7, #3'], ['0x4982e0', 'bvc', '#0x49837c'], ['0x4982e2', 'lsls', 'r1, r7, #3'], ['0x4982e4', 'push', '{r4, r7, lr}'], ['0x4982e6', 'sub', 'sp, #0xc'], ['0x4982e8', 'add', 'r7, sp, #8'], ['0x4982ea', 'bl', '#0x498004'], ['0x4982ee', 'mov', 'r4, r0'], ['0x4982f0', 'cbz', 'r0, #0x49830c'], ['0x4982f2', 'movs', 'r0, #1'], ['0x4982f4', 'movs', 'r1, #0x22'], ['0x4982f6', 'mov', 'r2, r4'], ['0x4982f8', 'movs', 'r3, #0'], ['0x4982fa', 'bl', '#0x497fcc']]]}
- {'site': '0x49830c', 'target': '0x498024', 'contexts': [[['0x4982ec', 'cdp2', 'p6, #8, c4, c11, c4, #0'], ['0x4982f0', 'cbz', 'r0, #0x49830c'], ['0x4982f2', 'movs', 'r0, #1'], ['0x4982f4', 'movs', 'r1, #0x22'], ['0x4982f6', 'mov', 'r2, r4'], ['0x4982f8', 'movs', 'r3, #0'], ['0x4982fa', 'bl', '#0x497fcc'], ['0x4982fe', 'movs', 'r0, #1'], ['0x498300', 'movs', 'r1, #0xa'], ['0x498302', 'movs', 'r2, #0'], ['0x498304', 'ldr', 'r3, [pc, #0x50]'], ['0x498306', 'str', 'r4, [sp]'], ['0x498308', 'blx', '#0x1911b8'], ['0x49830c', 'bl', '#0x498024']], [['0x4982ea', 'bl', '#0x498004'], ['0x4982ee', 'mov', 'r4, r0'], ['0x4982f0', 'cbz', 'r0, #0x49830c'], ['0x4982f2', 'movs', 'r0, #1'], ['0x4982f4', 'movs', 'r1, #0x22'], ['0x4982f6', 'mov', 'r2, r4'], ['0x4982f8', 'movs', 'r3, #0'], ['0x4982fa', 'bl', '#0x497fcc'], ['0x4982fe', 'movs', 'r0, #1'], ['0x498300', 'movs', 'r1, #0xa'], ['0x498302', 'movs', 'r2, #0'], ['0x498304', 'ldr', 'r3, [pc, #0x50]'], ['0x498306', 'str', 'r4, [sp]'], ['0x498308', 'blx', '#0x1911b8'], ['0x49830c', 'bl', '#0x498024']]]}
- {'site': '0x49831c', 'target': '0x497fcc', 'contexts': [[['0x4982fc', 'cdp2', 'p0, #6, c2, c7, c1, #0'], ['0x498300', 'movs', 'r1, #0xa'], ['0x498302', 'movs', 'r2, #0'], ['0x498304', 'ldr', 'r3, [pc, #0x50]'], ['0x498306', 'str', 'r4, [sp]'], ['0x498308', 'blx', '#0x1911b8'], ['0x49830c', 'bl', '#0x498024'], ['0x498310', 'mov', 'r4, r0'], ['0x498312', 'cbz', 'r0, #0x49832e'], ['0x498314', 'movs', 'r0, #1'], ['0x498316', 'movs', 'r1, #0x29'], ['0x498318', 'mov', 'r2, r4'], ['0x49831a', 'movs', 'r3, #0'], ['0x49831c', 'bl', '#0x497fcc']], [['0x4982fa', 'bl', '#0x497fcc'], ['0x4982fe', 'movs', 'r0, #1'], ['0x498300', 'movs', 'r1, #0xa'], ['0x498302', 'movs', 'r2, #0'], ['0x498304', 'ldr', 'r3, [pc, #0x50]'], ['0x498306', 'str', 'r4, [sp]'], ['0x498308', 'blx', '#0x1911b8'], ['0x49830c', 'bl', '#0x498024'], ['0x498310', 'mov', 'r4, r0'], ['0x498312', 'cbz', 'r0, #0x49832e'], ['0x498314', 'movs', 'r0, #1'], ['0x498316', 'movs', 'r1, #0x29'], ['0x498318', 'mov', 'r2, r4'], ['0x49831a', 'movs', 'r3, #0'], ['0x49831c', 'bl', '#0x497fcc']]]}
- {'site': '0x49832e', 'target': '0x497fac', 'contexts': [[['0x49830e', 'cdp2', 'p6, #8, c4, c10, c4, #0'], ['0x498312', 'cbz', 'r0, #0x49832e'], ['0x498314', 'movs', 'r0, #1'], ['0x498316', 'movs', 'r1, #0x29'], ['0x498318', 'mov', 'r2, r4'], ['0x49831a', 'movs', 'r3, #0'], ['0x49831c', 'bl', '#0x497fcc'], ['0x498320', 'movs', 'r0, #1'], ['0x498322', 'movs', 'r1, #0xa'], ['0x498324', 'movs', 'r2, #0'], ['0x498326', 'ldr', 'r3, [pc, #0x34]'], ['0x498328', 'str', 'r4, [sp]'], ['0x49832a', 'blx', '#0x1911b8'], ['0x49832e', 'bl', '#0x497fac']], [['0x49830c', 'bl', '#0x498024'], ['0x498310', 'mov', 'r4, r0'], ['0x498312', 'cbz', 'r0, #0x49832e'], ['0x498314', 'movs', 'r0, #1'], ['0x498316', 'movs', 'r1, #0x29'], ['0x498318', 'mov', 'r2, r4'], ['0x49831a', 'movs', 'r3, #0'], ['0x49831c', 'bl', '#0x497fcc'], ['0x498320', 'movs', 'r0, #1'], ['0x498322', 'movs', 'r1, #0xa'], ['0x498324', 'movs', 'r2, #0'], ['0x498326', 'ldr', 'r3, [pc, #0x34]'], ['0x498328', 'str', 'r4, [sp]'], ['0x49832a', 'blx', '#0x1911b8'], ['0x49832e', 'bl', '#0x497fac']]]}
- {'site': '0x49833e', 'target': '0x497fcc', 'contexts': [[['0x49831e', 'cdp2', 'p0, #5, c2, c6, c1, #0'], ['0x498322', 'movs', 'r1, #0xa'], ['0x498324', 'movs', 'r2, #0'], ['0x498326', 'ldr', 'r3, [pc, #0x34]'], ['0x498328', 'str', 'r4, [sp]'], ['0x49832a', 'blx', '#0x1911b8'], ['0x49832e', 'bl', '#0x497fac'], ['0x498332', 'mov', 'r4, r0'], ['0x498334', 'cbz', 'r0, #0x498350'], ['0x498336', 'movs', 'r0, #1'], ['0x498338', 'movs', 'r1, #0x30'], ['0x49833a', 'mov', 'r2, r4'], ['0x49833c', 'movs', 'r3, #0'], ['0x49833e', 'bl', '#0x497fcc']], [['0x49831c', 'bl', '#0x497fcc'], ['0x498320', 'movs', 'r0, #1'], ['0x498322', 'movs', 'r1, #0xa'], ['0x498324', 'movs', 'r2, #0'], ['0x498326', 'ldr', 'r3, [pc, #0x34]'], ['0x498328', 'str', 'r4, [sp]'], ['0x49832a', 'blx', '#0x1911b8'], ['0x49832e', 'bl', '#0x497fac'], ['0x498332', 'mov', 'r4, r0'], ['0x498334', 'cbz', 'r0, #0x498350'], ['0x498336', 'movs', 'r0, #1'], ['0x498338', 'movs', 'r1, #0x30'], ['0x49833a', 'mov', 'r2, r4'], ['0x49833c', 'movs', 'r3, #0'], ['0x49833e', 'bl', '#0x497fcc']]]}
- {'site': '0x49837e', 'target': '0x497fcc', 'contexts': [[['0x49835e', 'lsls', 'r1, r7, #3'], ['0x498360', 'bvc', '#0x49835e'], ['0x498362', 'lsls', 'r1, r7, #3'], ['0x498364', 'push', '{r4, r7, lr}'], ['0x498366', 'sub', 'sp, #0xc'], ['0x498368', 'ldr', 'r3, [pc, #0x78]'], ['0x49836a', 'add', 'r7, sp, #8'], ['0x49836c', 'ldr', 'r0, [r3]'], ['0x49836e', 'bl', '#0x497f70'], ['0x498372', 'mov', 'r4, r0'], ['0x498374', 'cbz', 'r0, #0x498390'], ['0x498376', 'movs', 'r0, #1'], ['0x498378', 'movs', 'r1, #0x3f'], ['0x49837a', 'mov', 'r2, r4'], ['0x49837c', 'movs', 'r3, #0'], ['0x49837e', 'bl', '#0x497fcc']], [['0x49835c', 'bvc', '#0x4982e2'], ['0x49835e', 'lsls', 'r1, r7, #3'], ['0x498360', 'bvc', '#0x49835e'], ['0x498362', 'lsls', 'r1, r7, #3'], ['0x498364', 'push', '{r4, r7, lr}'], ['0x498366', 'sub', 'sp, #0xc'], ['0x498368', 'ldr', 'r3, [pc, #0x78]'], ['0x49836a', 'add', 'r7, sp, #8'], ['0x49836c', 'ldr', 'r0, [r3]'], ['0x49836e', 'bl', '#0x497f70'], ['0x498372', 'mov', 'r4, r0'], ['0x498374', 'cbz', 'r0, #0x498390'], ['0x498376', 'movs', 'r0, #1'], ['0x498378', 'movs', 'r1, #0x3f'], ['0x49837a', 'mov', 'r2, r4'], ['0x49837c', 'movs', 'r3, #0'], ['0x49837e', 'bl', '#0x497fcc']]]}
- {'site': '0x4983a4', 'target': '0x497fcc', 'contexts': [[['0x498384', 'movs', 'r1, #0xa'], ['0x498386', 'movs', 'r2, #0'], ['0x498388', 'ldr', 'r3, [pc, #0x5c]'], ['0x49838a', 'str', 'r4, [sp]'], ['0x49838c', 'blx', '#0x1911b8'], ['0x498390', 'ldr', 'r3, [pc, #0x58]'], ['0x498392', 'ldr', 'r0, [r3]'], ['0x498394', 'bl', '#0x497f84'], ['0x498398', 'mov', 'r4, r0'], ['0x49839a', 'cbz', 'r0, #0x4983b6'], ['0x49839c', 'movs', 'r0, #1'], ['0x49839e', 'movs', 'r1, #0x46'], ['0x4983a0', 'mov', 'r2, r4'], ['0x4983a2', 'movs', 'r3, #0'], ['0x4983a4', 'bl', '#0x497fcc']], [['0x498382', 'movs', 'r0, #1'], ['0x498384', 'movs', 'r1, #0xa'], ['0x498386', 'movs', 'r2, #0'], ['0x498388', 'ldr', 'r3, [pc, #0x5c]'], ['0x49838a', 'str', 'r4, [sp]'], ['0x49838c', 'blx', '#0x1911b8'], ['0x498390', 'ldr', 'r3, [pc, #0x58]'], ['0x498392', 'ldr', 'r0, [r3]'], ['0x498394', 'bl', '#0x497f84'], ['0x498398', 'mov', 'r4, r0'], ['0x49839a', 'cbz', 'r0, #0x4983b6'], ['0x49839c', 'movs', 'r0, #1'], ['0x49839e', 'movs', 'r1, #0x46'], ['0x4983a0', 'mov', 'r2, r4'], ['0x4983a2', 'movs', 'r3, #0'], ['0x4983a4', 'bl', '#0x497fcc']]]}
- {'site': '0x4983ca', 'target': '0x497fcc', 'contexts': [[['0x4983aa', 'movs', 'r1, #0xa'], ['0x4983ac', 'movs', 'r2, #0'], ['0x4983ae', 'ldr', 'r3, [pc, #0x40]'], ['0x4983b0', 'str', 'r4, [sp]'], ['0x4983b2', 'blx', '#0x1911b8'], ['0x4983b6', 'ldr', 'r3, [pc, #0x3c]'], ['0x4983b8', 'ldr', 'r0, [r3]'], ['0x4983ba', 'bl', '#0x497f98'], ['0x4983be', 'mov', 'r4, r0'], ['0x4983c0', 'cbz', 'r0, #0x4983dc'], ['0x4983c2', 'movs', 'r0, #1'], ['0x4983c4', 'movs', 'r1, #0x4d'], ['0x4983c6', 'mov', 'r2, r4'], ['0x4983c8', 'movs', 'r3, #0'], ['0x4983ca', 'bl', '#0x497fcc']], [['0x4983a8', 'movs', 'r0, #1'], ['0x4983aa', 'movs', 'r1, #0xa'], ['0x4983ac', 'movs', 'r2, #0'], ['0x4983ae', 'ldr', 'r3, [pc, #0x40]'], ['0x4983b0', 'str', 'r4, [sp]'], ['0x4983b2', 'blx', '#0x1911b8'], ['0x4983b6', 'ldr', 'r3, [pc, #0x3c]'], ['0x4983b8', 'ldr', 'r0, [r3]'], ['0x4983ba', 'bl', '#0x497f98'], ['0x4983be', 'mov', 'r4, r0'], ['0x4983c0', 'cbz', 'r0, #0x4983dc'], ['0x4983c2', 'movs', 'r0, #1'], ['0x4983c4', 'movs', 'r1, #0x4d'], ['0x4983c6', 'mov', 'r2, r4'], ['0x4983c8', 'movs', 'r3, #0'], ['0x4983ca', 'bl', '#0x497fcc']]]}
- {'site': '0x49841c', 'target': '0x497fcc', 'contexts': [[['0x4983fc', 'push', '{r4, r7, lr}'], ['0x4983fe', 'sub', 'sp, #0xc'], ['0x498400', 'ldr', 'r0, [pc, #0x98]'], ['0x498402', 'add', 'r7, sp, #8'], ['0x498404', 'movs', 'r1, #2'], ['0x498406', 'bl', '#0x4cc11c'], ['0x49840a', 'mov', 'r4, r0'], ['0x49840c', 'cbz', 'r0, #0x498414'], ['0x49840e', 'bl', '#0x4cc0f8'], ['0x498412', 'b', '#0x49842c'], ['0x498414', 'movs', 'r0, #1'], ['0x498416', 'movs', 'r1, #0x62'], ['0x498418', 'mov', 'r2, r4'], ['0x49841a', 'mov', 'r3, r4'], ['0x49841c', 'bl', '#0x497fcc']], [['0x4983fa', 'lsls', 'r1, r7, #3'], ['0x4983fc', 'push', '{r4, r7, lr}'], ['0x4983fe', 'sub', 'sp, #0xc'], ['0x498400', 'ldr', 'r0, [pc, #0x98]'], ['0x498402', 'add', 'r7, sp, #8'], ['0x498404', 'movs', 'r1, #2'], ['0x498406', 'bl', '#0x4cc11c'], ['0x49840a', 'mov', 'r4, r0'], ['0x49840c', 'cbz', 'r0, #0x498414'], ['0x49840e', 'bl', '#0x4cc0f8'], ['0x498412', 'b', '#0x49842c'], ['0x498414', 'movs', 'r0, #1'], ['0x498416', 'movs', 'r1, #0x62'], ['0x498418', 'mov', 'r2, r4'], ['0x49841a', 'mov', 'r3, r4'], ['0x49841c', 'bl', '#0x497fcc']]]}
- {'site': '0x49842c', 'target': '0x498004', 'contexts': [[['0x49840c', 'cbz', 'r0, #0x498414'], ['0x49840e', 'bl', '#0x4cc0f8'], ['0x498412', 'b', '#0x49842c'], ['0x498414', 'movs', 'r0, #1'], ['0x498416', 'movs', 'r1, #0x62'], ['0x498418', 'mov', 'r2, r4'], ['0x49841a', 'mov', 'r3, r4'], ['0x49841c', 'bl', '#0x497fcc'], ['0x498420', 'movs', 'r0, #1'], ['0x498422', 'movs', 'r1, #0xa'], ['0x498424', 'mov', 'r2, r4'], ['0x498426', 'ldr', 'r3, [pc, #0x78]'], ['0x498428', 'blx', '#0x1911b8'], ['0x49842c', 'bl', '#0x498004']], [['0x49840a', 'mov', 'r4, r0'], ['0x49840c', 'cbz', 'r0, #0x498414'], ['0x49840e', 'bl', '#0x4cc0f8'], ['0x498412', 'b', '#0x49842c'], ['0x498414', 'movs', 'r0, #1'], ['0x498416', 'movs', 'r1, #0x62'], ['0x498418', 'mov', 'r2, r4'], ['0x49841a', 'mov', 'r3, r4'], ['0x49841c', 'bl', '#0x497fcc'], ['0x498420', 'movs', 'r0, #1'], ['0x498422', 'movs', 'r1, #0xa'], ['0x498424', 'mov', 'r2, r4'], ['0x498426', 'ldr', 'r3, [pc, #0x78]'], ['0x498428', 'blx', '#0x1911b8'], ['0x49842c', 'bl', '#0x498004']]]}
- {'site': '0x49843c', 'target': '0x497fcc', 'contexts': [[['0x49841c', 'bl', '#0x497fcc'], ['0x498420', 'movs', 'r0, #1'], ['0x498422', 'movs', 'r1, #0xa'], ['0x498424', 'mov', 'r2, r4'], ['0x498426', 'ldr', 'r3, [pc, #0x78]'], ['0x498428', 'blx', '#0x1911b8'], ['0x49842c', 'bl', '#0x498004'], ['0x498430', 'mov', 'r4, r0'], ['0x498432', 'cbz', 'r0, #0x49844e'], ['0x498434', 'movs', 'r0, #1'], ['0x498436', 'movs', 'r1, #0x69'], ['0x498438', 'mov', 'r2, r4'], ['0x49843a', 'movs', 'r3, #0'], ['0x49843c', 'bl', '#0x497fcc']], [['0x49841a', 'mov', 'r3, r4'], ['0x49841c', 'bl', '#0x497fcc'], ['0x498420', 'movs', 'r0, #1'], ['0x498422', 'movs', 'r1, #0xa'], ['0x498424', 'mov', 'r2, r4'], ['0x498426', 'ldr', 'r3, [pc, #0x78]'], ['0x498428', 'blx', '#0x1911b8'], ['0x49842c', 'bl', '#0x498004'], ['0x498430', 'mov', 'r4, r0'], ['0x498432', 'cbz', 'r0, #0x49844e'], ['0x498434', 'movs', 'r0, #1'], ['0x498436', 'movs', 'r1, #0x69'], ['0x498438', 'mov', 'r2, r4'], ['0x49843a', 'movs', 'r3, #0'], ['0x49843c', 'bl', '#0x497fcc']]]}
- {'site': '0x49844e', 'target': '0x498024', 'contexts': [[['0x49842e', 'stc2l', 'p6, c4, [sl, #0x10]!'], ['0x498432', 'cbz', 'r0, #0x49844e'], ['0x498434', 'movs', 'r0, #1'], ['0x498436', 'movs', 'r1, #0x69'], ['0x498438', 'mov', 'r2, r4'], ['0x49843a', 'movs', 'r3, #0'], ['0x49843c', 'bl', '#0x497fcc'], ['0x498440', 'movs', 'r0, #1'], ['0x498442', 'movs', 'r1, #0xa'], ['0x498444', 'movs', 'r2, #0'], ['0x498446', 'ldr', 'r3, [pc, #0x5c]'], ['0x498448', 'str', 'r4, [sp]'], ['0x49844a', 'blx', '#0x1911b8'], ['0x49844e', 'bl', '#0x498024']], [['0x49842c', 'bl', '#0x498004'], ['0x498430', 'mov', 'r4, r0'], ['0x498432', 'cbz', 'r0, #0x49844e'], ['0x498434', 'movs', 'r0, #1'], ['0x498436', 'movs', 'r1, #0x69'], ['0x498438', 'mov', 'r2, r4'], ['0x49843a', 'movs', 'r3, #0'], ['0x49843c', 'bl', '#0x497fcc'], ['0x498440', 'movs', 'r0, #1'], ['0x498442', 'movs', 'r1, #0xa'], ['0x498444', 'movs', 'r2, #0'], ['0x498446', 'ldr', 'r3, [pc, #0x5c]'], ['0x498448', 'str', 'r4, [sp]'], ['0x49844a', 'blx', '#0x1911b8'], ['0x49844e', 'bl', '#0x498024']]]}
- {'site': '0x49845e', 'target': '0x497fcc', 'contexts': [[['0x49843e', 'stc2l', 'p0, c2, [r6, #4]'], ['0x498442', 'movs', 'r1, #0xa'], ['0x498444', 'movs', 'r2, #0'], ['0x498446', 'ldr', 'r3, [pc, #0x5c]'], ['0x498448', 'str', 'r4, [sp]'], ['0x49844a', 'blx', '#0x1911b8'], ['0x49844e', 'bl', '#0x498024'], ['0x498452', 'mov', 'r4, r0'], ['0x498454', 'cbz', 'r0, #0x498470'], ['0x498456', 'movs', 'r0, #1'], ['0x498458', 'movs', 'r1, #0x70'], ['0x49845a', 'mov', 'r2, r4'], ['0x49845c', 'movs', 'r3, #0'], ['0x49845e', 'bl', '#0x497fcc']], [['0x49843c', 'bl', '#0x497fcc'], ['0x498440', 'movs', 'r0, #1'], ['0x498442', 'movs', 'r1, #0xa'], ['0x498444', 'movs', 'r2, #0'], ['0x498446', 'ldr', 'r3, [pc, #0x5c]'], ['0x498448', 'str', 'r4, [sp]'], ['0x49844a', 'blx', '#0x1911b8'], ['0x49844e', 'bl', '#0x498024'], ['0x498452', 'mov', 'r4, r0'], ['0x498454', 'cbz', 'r0, #0x498470'], ['0x498456', 'movs', 'r0, #1'], ['0x498458', 'movs', 'r1, #0x70'], ['0x49845a', 'mov', 'r2, r4'], ['0x49845c', 'movs', 'r3, #0'], ['0x49845e', 'bl', '#0x497fcc']]]}
- {'site': '0x498470', 'target': '0x497fac', 'contexts': [[['0x498450', 'stc2l', 'p6, c4, [sb, #0x10]!'], ['0x498454', 'cbz', 'r0, #0x498470'], ['0x498456', 'movs', 'r0, #1'], ['0x498458', 'movs', 'r1, #0x70'], ['0x49845a', 'mov', 'r2, r4'], ['0x49845c', 'movs', 'r3, #0'], ['0x49845e', 'bl', '#0x497fcc'], ['0x498462', 'movs', 'r0, #1'], ['0x498464', 'movs', 'r1, #0xa'], ['0x498466', 'movs', 'r2, #0'], ['0x498468', 'ldr', 'r3, [pc, #0x3c]'], ['0x49846a', 'str', 'r4, [sp]'], ['0x49846c', 'blx', '#0x1911b8'], ['0x498470', 'bl', '#0x497fac']], [['0x49844e', 'bl', '#0x498024'], ['0x498452', 'mov', 'r4, r0'], ['0x498454', 'cbz', 'r0, #0x498470'], ['0x498456', 'movs', 'r0, #1'], ['0x498458', 'movs', 'r1, #0x70'], ['0x49845a', 'mov', 'r2, r4'], ['0x49845c', 'movs', 'r3, #0'], ['0x49845e', 'bl', '#0x497fcc'], ['0x498462', 'movs', 'r0, #1'], ['0x498464', 'movs', 'r1, #0xa'], ['0x498466', 'movs', 'r2, #0'], ['0x498468', 'ldr', 'r3, [pc, #0x3c]'], ['0x49846a', 'str', 'r4, [sp]'], ['0x49846c', 'blx', '#0x1911b8'], ['0x498470', 'bl', '#0x497fac']]]}
- {'site': '0x498480', 'target': '0x497fcc', 'contexts': [[['0x498460', 'ldc2', 'p0, c2, [r5, #4]!'], ['0x498464', 'movs', 'r1, #0xa'], ['0x498466', 'movs', 'r2, #0'], ['0x498468', 'ldr', 'r3, [pc, #0x3c]'], ['0x49846a', 'str', 'r4, [sp]'], ['0x49846c', 'blx', '#0x1911b8'], ['0x498470', 'bl', '#0x497fac'], ['0x498474', 'mov', 'r4, r0'], ['0x498476', 'cbz', 'r0, #0x498492'], ['0x498478', 'movs', 'r0, #1'], ['0x49847a', 'movs', 'r1, #0x77'], ['0x49847c', 'mov', 'r2, r4'], ['0x49847e', 'movs', 'r3, #0'], ['0x498480', 'bl', '#0x497fcc']], [['0x49845e', 'bl', '#0x497fcc'], ['0x498462', 'movs', 'r0, #1'], ['0x498464', 'movs', 'r1, #0xa'], ['0x498466', 'movs', 'r2, #0'], ['0x498468', 'ldr', 'r3, [pc, #0x3c]'], ['0x49846a', 'str', 'r4, [sp]'], ['0x49846c', 'blx', '#0x1911b8'], ['0x498470', 'bl', '#0x497fac'], ['0x498474', 'mov', 'r4, r0'], ['0x498476', 'cbz', 'r0, #0x498492'], ['0x498478', 'movs', 'r0, #1'], ['0x49847a', 'movs', 'r1, #0x77'], ['0x49847c', 'mov', 'r2, r4'], ['0x49847e', 'movs', 'r3, #0'], ['0x498480', 'bl', '#0x497fcc']]]}
- {'site': '0x4984ca', 'target': '0x497fcc', 'contexts': [[['0x4984aa', 'lsls', 'r1, r7, #3'], ['0x4984ac', 'bls', '#0x49854c'], ['0x4984ae', 'lsls', 'r1, r7, #3'], ['0x4984b0', 'push', '{r4, r7, lr}'], ['0x4984b2', 'sub', 'sp, #0xc'], ['0x4984b4', 'ldr', 'r3, [pc, #0x78]'], ['0x4984b6', 'add', 'r7, sp, #8'], ['0x4984b8', 'ldr', 'r0, [r3]'], ['0x4984ba', 'bl', '#0x497f70'], ['0x4984be', 'mov', 'r4, r0'], ['0x4984c0', 'cbz', 'r0, #0x4984dc'], ['0x4984c2', 'movs', 'r0, #1'], ['0x4984c4', 'movs', 'r1, #0x86'], ['0x4984c6', 'mov', 'r2, r4'], ['0x4984c8', 'movs', 'r3, #0'], ['0x4984ca', 'bl', '#0x497fcc']], [['0x4984a8', 'bls', '#0x4984d8'], ['0x4984aa', 'lsls', 'r1, r7, #3'], ['0x4984ac', 'bls', '#0x49854c'], ['0x4984ae', 'lsls', 'r1, r7, #3'], ['0x4984b0', 'push', '{r4, r7, lr}'], ['0x4984b2', 'sub', 'sp, #0xc'], ['0x4984b4', 'ldr', 'r3, [pc, #0x78]'], ['0x4984b6', 'add', 'r7, sp, #8'], ['0x4984b8', 'ldr', 'r0, [r3]'], ['0x4984ba', 'bl', '#0x497f70'], ['0x4984be', 'mov', 'r4, r0'], ['0x4984c0', 'cbz', 'r0, #0x4984dc'], ['0x4984c2', 'movs', 'r0, #1'], ['0x4984c4', 'movs', 'r1, #0x86'], ['0x4984c6', 'mov', 'r2, r4'], ['0x4984c8', 'movs', 'r3, #0'], ['0x4984ca', 'bl', '#0x497fcc']]]}
- {'site': '0x4984f0', 'target': '0x497fcc', 'contexts': [[['0x4984d0', 'movs', 'r1, #0xa'], ['0x4984d2', 'movs', 'r2, #0'], ['0x4984d4', 'ldr', 'r3, [pc, #0x5c]'], ['0x4984d6', 'str', 'r4, [sp]'], ['0x4984d8', 'blx', '#0x1911b8'], ['0x4984dc', 'ldr', 'r3, [pc, #0x58]'], ['0x4984de', 'ldr', 'r0, [r3]'], ['0x4984e0', 'bl', '#0x497f84'], ['0x4984e4', 'mov', 'r4, r0'], ['0x4984e6', 'cbz', 'r0, #0x498502'], ['0x4984e8', 'movs', 'r0, #1'], ['0x4984ea', 'movs', 'r1, #0x8d'], ['0x4984ec', 'mov', 'r2, r4'], ['0x4984ee', 'movs', 'r3, #0'], ['0x4984f0', 'bl', '#0x497fcc']], [['0x4984ce', 'movs', 'r0, #1'], ['0x4984d0', 'movs', 'r1, #0xa'], ['0x4984d2', 'movs', 'r2, #0'], ['0x4984d4', 'ldr', 'r3, [pc, #0x5c]'], ['0x4984d6', 'str', 'r4, [sp]'], ['0x4984d8', 'blx', '#0x1911b8'], ['0x4984dc', 'ldr', 'r3, [pc, #0x58]'], ['0x4984de', 'ldr', 'r0, [r3]'], ['0x4984e0', 'bl', '#0x497f84'], ['0x4984e4', 'mov', 'r4, r0'], ['0x4984e6', 'cbz', 'r0, #0x498502'], ['0x4984e8', 'movs', 'r0, #1'], ['0x4984ea', 'movs', 'r1, #0x8d'], ['0x4984ec', 'mov', 'r2, r4'], ['0x4984ee', 'movs', 'r3, #0'], ['0x4984f0', 'bl', '#0x497fcc']]]}
- {'site': '0x498516', 'target': '0x497fcc', 'contexts': [[['0x4984f6', 'movs', 'r1, #0xa'], ['0x4984f8', 'movs', 'r2, #0'], ['0x4984fa', 'ldr', 'r3, [pc, #0x40]'], ['0x4984fc', 'str', 'r4, [sp]'], ['0x4984fe', 'blx', '#0x1911b8'], ['0x498502', 'ldr', 'r3, [pc, #0x3c]'], ['0x498504', 'ldr', 'r0, [r3]'], ['0x498506', 'bl', '#0x497f98'], ['0x49850a', 'mov', 'r4, r0'], ['0x49850c', 'cbz', 'r0, #0x498528'], ['0x49850e', 'movs', 'r0, #1'], ['0x498510', 'movs', 'r1, #0x94'], ['0x498512', 'mov', 'r2, r4'], ['0x498514', 'movs', 'r3, #0'], ['0x498516', 'bl', '#0x497fcc']], [['0x4984f4', 'movs', 'r0, #1'], ['0x4984f6', 'movs', 'r1, #0xa'], ['0x4984f8', 'movs', 'r2, #0'], ['0x4984fa', 'ldr', 'r3, [pc, #0x40]'], ['0x4984fc', 'str', 'r4, [sp]'], ['0x4984fe', 'blx', '#0x1911b8'], ['0x498502', 'ldr', 'r3, [pc, #0x3c]'], ['0x498504', 'ldr', 'r0, [r3]'], ['0x498506', 'bl', '#0x497f98'], ['0x49850a', 'mov', 'r4, r0'], ['0x49850c', 'cbz', 'r0, #0x498528'], ['0x49850e', 'movs', 'r0, #1'], ['0x498510', 'movs', 'r1, #0x94'], ['0x498512', 'mov', 'r2, r4'], ['0x498514', 'movs', 'r3, #0'], ['0x498516', 'bl', '#0x497fcc']]]}
- {'site': '0x498564', 'target': '0x497fcc', 'contexts': [[['0x498544', 'bls', '#0x498536'], ['0x498546', 'lsls', 'r1, r7, #3'], ['0x498548', 'cmp', 'r0, #1'], ['0x49854a', 'push', '{r4, r7, lr}'], ['0x49854c', 'sub', 'sp, #0x14'], ['0x49854e', 'mov', 'r4, r0'], ['0x498550', 'add', 'r7, sp, #8'], ['0x498552', 'beq', '#0x49858e'], ['0x498554', 'blo', '#0x49855c'], ['0x498556', 'cmp', 'r0, #2'], ['0x498558', 'bne', '#0x4985f8'], ['0x49855a', 'b', '#0x4985c0'], ['0x49855c', 'movs', 'r0, #0'], ['0x49855e', 'movs', 'r1, #0xa3'], ['0x498560', 'mov', 'r2, r0'], ['0x498562', 'mov', 'r3, r0'], ['0x498564', 'bl', '#0x497fcc']], [['0x498542', 'lsls', 'r7, r0, #5'], ['0x498544', 'bls', '#0x498536'], ['0x498546', 'lsls', 'r1, r7, #3'], ['0x498548', 'cmp', 'r0, #1'], ['0x49854a', 'push', '{r4, r7, lr}'], ['0x49854c', 'sub', 'sp, #0x14'], ['0x49854e', 'mov', 'r4, r0'], ['0x498550', 'add', 'r7, sp, #8'], ['0x498552', 'beq', '#0x49858e'], ['0x498554', 'blo', '#0x49855c'], ['0x498556', 'cmp', 'r0, #2'], ['0x498558', 'bne', '#0x4985f8'], ['0x49855a', 'b', '#0x4985c0'], ['0x49855c', 'movs', 'r0, #0'], ['0x49855e', 'movs', 'r1, #0xa3'], ['0x498560', 'mov', 'r2, r0'], ['0x498562', 'mov', 'r3, r0'], ['0x498564', 'bl', '#0x497fcc']]]}
- {'site': '0x498596', 'target': '0x497fcc', 'contexts': [[['0x498576', 'cmp', 'r0, #0'], ['0x498578', 'bne', '#0x498610'], ['0x49857a', 'ldr', 'r1, [r7, #4]'], ['0x49857c', 'ldr', 'r3, [pc, #0xb8]'], ['0x49857e', 'ldr', 'r0, [pc, #0xb4]'], ['0x498580', 'stm.w', 'r1, {r3, r4}'], ['0x498584', 'blx', '#0x195878'], ['0x498588', 'mov', 'r4, r0'], ['0x49858a', 'ldr', 'r0, [pc, #0xa8]'], ['0x49858c', 'b', '#0x4985ee'], ['0x49858e', 'movs', 'r0, #0'], ['0x498590', 'movs', 'r1, #0xad'], ['0x498592', 'mov', 'r2, r0'], ['0x498594', 'mov', 'r3, r0'], ['0x498596', 'bl', '#0x497fcc']], [['0x498574', 'mov', 'r4, r0'], ['0x498576', 'cmp', 'r0, #0'], ['0x498578', 'bne', '#0x498610'], ['0x49857a', 'ldr', 'r1, [r7, #4]'], ['0x49857c', 'ldr', 'r3, [pc, #0xb8]'], ['0x49857e', 'ldr', 'r0, [pc, #0xb4]'], ['0x498580', 'stm.w', 'r1, {r3, r4}'], ['0x498584', 'blx', '#0x195878'], ['0x498588', 'mov', 'r4, r0'], ['0x49858a', 'ldr', 'r0, [pc, #0xa8]'], ['0x49858c', 'b', '#0x4985ee'], ['0x49858e', 'movs', 'r0, #0'], ['0x498590', 'movs', 'r1, #0xad'], ['0x498592', 'mov', 'r2, r0'], ['0x498594', 'mov', 'r3, r0'], ['0x498596', 'bl', '#0x497fcc']]]}
- {'site': '0x4985c8', 'target': '0x497fcc', 'contexts': [[['0x4985a8', 'cmp', 'r0, #0'], ['0x4985aa', 'bne', '#0x498610'], ['0x4985ac', 'ldr', 'r1, [r7, #4]'], ['0x4985ae', 'ldr', 'r3, [pc, #0x88]'], ['0x4985b0', 'ldr', 'r0, [pc, #0x88]'], ['0x4985b2', 'stm.w', 'r1, {r3, r4}'], ['0x4985b6', 'blx', '#0x195878'], ['0x4985ba', 'mov', 'r4, r0'], ['0x4985bc', 'ldr', 'r0, [pc, #0x7c]'], ['0x4985be', 'b', '#0x4985ee'], ['0x4985c0', 'movs', 'r0, #0'], ['0x4985c2', 'movs', 'r1, #0xb2'], ['0x4985c4', 'mov', 'r2, r0'], ['0x4985c6', 'mov', 'r3, r0'], ['0x4985c8', 'bl', '#0x497fcc']], [['0x4985a6', 'mov', 'r4, r0'], ['0x4985a8', 'cmp', 'r0, #0'], ['0x4985aa', 'bne', '#0x498610'], ['0x4985ac', 'ldr', 'r1, [r7, #4]'], ['0x4985ae', 'ldr', 'r3, [pc, #0x88]'], ['0x4985b0', 'ldr', 'r0, [pc, #0x88]'], ['0x4985b2', 'stm.w', 'r1, {r3, r4}'], ['0x4985b6', 'blx', '#0x195878'], ['0x4985ba', 'mov', 'r4, r0'], ['0x4985bc', 'ldr', 'r0, [pc, #0x7c]'], ['0x4985be', 'b', '#0x4985ee'], ['0x4985c0', 'movs', 'r0, #0'], ['0x4985c2', 'movs', 'r1, #0xb2'], ['0x4985c4', 'mov', 'r2, r0'], ['0x4985c6', 'mov', 'r3, r0'], ['0x4985c8', 'bl', '#0x497fcc']]]}
- {'site': '0x498600', 'target': '0x497fcc', 'contexts': [[['0x4985e0', 'ldr', 'r0, [pc, #0x5c]'], ['0x4985e2', 'stm.w', 'r1, {r3, r4}'], ['0x4985e6', 'blx', '#0x195878'], ['0x4985ea', 'mov', 'r4, r0'], ['0x4985ec', 'ldr', 'r0, [pc, #0x50]'], ['0x4985ee', 'ldr', 'r1, [r7, #4]'], ['0x4985f0', 'blx', '#0x198648'], ['0x4985f4', 'cbz', 'r4, #0x49862a'], ['0x4985f6', 'b', '#0x498610'], ['0x4985f8', 'movs', 'r0, #1'], ['0x4985fa', 'movs', 'r1, #0xb6'], ['0x4985fc', 'mov', 'r2, r4'], ['0x4985fe', 'movs', 'r3, #0'], ['0x498600', 'bl', '#0x497fcc']], [['0x4985de', 'ldr', 'r3, [pc, #0x58]'], ['0x4985e0', 'ldr', 'r0, [pc, #0x5c]'], ['0x4985e2', 'stm.w', 'r1, {r3, r4}'], ['0x4985e6', 'blx', '#0x195878'], ['0x4985ea', 'mov', 'r4, r0'], ['0x4985ec', 'ldr', 'r0, [pc, #0x50]'], ['0x4985ee', 'ldr', 'r1, [r7, #4]'], ['0x4985f0', 'blx', '#0x198648'], ['0x4985f4', 'cbz', 'r4, #0x49862a'], ['0x4985f6', 'b', '#0x498610'], ['0x4985f8', 'movs', 'r0, #1'], ['0x4985fa', 'movs', 'r1, #0xb6'], ['0x4985fc', 'mov', 'r2, r4'], ['0x4985fe', 'movs', 'r3, #0'], ['0x498600', 'bl', '#0x497fcc']]]}
- {'site': '0x498618', 'target': '0x497fcc', 'contexts': [[['0x4985f8', 'movs', 'r0, #1'], ['0x4985fa', 'movs', 'r1, #0xb6'], ['0x4985fc', 'mov', 'r2, r4'], ['0x4985fe', 'movs', 'r3, #0'], ['0x498600', 'bl', '#0x497fcc'], ['0x498604', 'str', 'r4, [sp]'], ['0x498606', 'movs', 'r0, #1'], ['0x498608', 'movs', 'r1, #0xa'], ['0x49860a', 'movs', 'r2, #0'], ['0x49860c', 'ldr', 'r3, [pc, #0x34]'], ['0x49860e', 'b', '#0x498626'], ['0x498610', 'movs', 'r0, #1'], ['0x498612', 'movs', 'r1, #0xbd'], ['0x498614', 'mov', 'r2, r4'], ['0x498616', 'movs', 'r3, #0'], ['0x498618', 'bl', '#0x497fcc']], [['0x4985f6', 'b', '#0x498610'], ['0x4985f8', 'movs', 'r0, #1'], ['0x4985fa', 'movs', 'r1, #0xb6'], ['0x4985fc', 'mov', 'r2, r4'], ['0x4985fe', 'movs', 'r3, #0'], ['0x498600', 'bl', '#0x497fcc'], ['0x498604', 'str', 'r4, [sp]'], ['0x498606', 'movs', 'r0, #1'], ['0x498608', 'movs', 'r1, #0xa'], ['0x49860a', 'movs', 'r2, #0'], ['0x49860c', 'ldr', 'r3, [pc, #0x34]'], ['0x49860e', 'b', '#0x498626'], ['0x498610', 'movs', 'r0, #1'], ['0x498612', 'movs', 'r1, #0xbd'], ['0x498614', 'mov', 'r2, r4'], ['0x498616', 'movs', 'r3, #0'], ['0x498618', 'bl', '#0x497fcc']]]}
- {'site': '0x606c62', 'target': '0x458490', 'contexts': [[['0x606c42', 'ldrb', 'r6, [r3, r2]'], ['0x606c44', 'mov', 'r0, r6'], ['0x606c46', 'bl', '#0x458e20'], ['0x606c4a', 'movs', 'r3, #0'], ['0x606c4c', 'str', 'r3, [sp, #8]'], ['0x606c4e', 'movs', 'r1, #0xe'], ['0x606c50', 'ldr', 'r3, [pc, #0x54]'], ['0x606c52', 'movw', 'r2, #0x581'], ['0x606c56', 'str', 'r6, [sp]'], ['0x606c58', 'add', 'r3, pc'], ['0x606c5a', 'str', 'r0, [sp, #4]'], ['0x606c5c', 'mov', 'r0, r4'], ['0x606c5e', 'bl', '#0x4c4770'], ['0x606c62', 'bl', '#0x458490']], [['0x606c40', 'add', 'r3, pc'], ['0x606c42', 'ldrb', 'r6, [r3, r2]'], ['0x606c44', 'mov', 'r0, r6'], ['0x606c46', 'bl', '#0x458e20'], ['0x606c4a', 'movs', 'r3, #0'], ['0x606c4c', 'str', 'r3, [sp, #8]'], ['0x606c4e', 'movs', 'r1, #0xe'], ['0x606c50', 'ldr', 'r3, [pc, #0x54]'], ['0x606c52', 'movw', 'r2, #0x581'], ['0x606c56', 'str', 'r6, [sp]'], ['0x606c58', 'add', 'r3, pc'], ['0x606c5a', 'str', 'r0, [sp, #4]'], ['0x606c5c', 'mov', 'r0, r4'], ['0x606c5e', 'bl', '#0x4c4770'], ['0x606c62', 'bl', '#0x458490']]]}
- {'site': '0x6e3020', 'target': '0x468e68', 'contexts': [[['0x6e3000', 'str', 'r2, [r2, r4]'], ['0x6e3002', 'str', 'r5, [r2, r4]'], ['0x6e3004', 'str', 'r1, [r2, r5]'], ['0x6e3006', 'str', 'r1, [r2, r5]'], ['0x6e3008', 'adds', 'r0, r3, #0'], ['0x6e300a', 'str', 'r1, [r2, r5]'], ['0x6e300c', 'str', 'r1, [r2, r5]'], ['0x6e300e', 'subs', 'r2, #0x51'], ['0x6e3010', 'tst', 'r6, r7'], ['0x6e3012', 'lsls', 'r3, r1, #1'], ['0x6e3014', 'bl', '#0x492d7c'], ['0x6e3018', 'b', '#0x6e30bc'], ['0x6e301a', 'bl', '#0x492720'], ['0x6e301e', 'b', '#0x6e30bc'], ['0x6e3020', 'bl', '#0x468e68']], [['0x6e2ffe', 'str', 'r7, [r1, r4]'], ['0x6e3000', 'str', 'r2, [r2, r4]'], ['0x6e3002', 'str', 'r5, [r2, r4]'], ['0x6e3004', 'str', 'r1, [r2, r5]'], ['0x6e3006', 'str', 'r1, [r2, r5]'], ['0x6e3008', 'adds', 'r0, r3, #0'], ['0x6e300a', 'str', 'r1, [r2, r5]'], ['0x6e300c', 'str', 'r1, [r2, r5]'], ['0x6e300e', 'subs', 'r2, #0x51'], ['0x6e3010', 'tst', 'r6, r7'], ['0x6e3012', 'lsls', 'r3, r1, #1'], ['0x6e3014', 'bl', '#0x492d7c'], ['0x6e3018', 'b', '#0x6e30bc'], ['0x6e301a', 'bl', '#0x492720'], ['0x6e301e', 'b', '#0x6e30bc'], ['0x6e3020', 'bl', '#0x468e68']]]}
## A7S
- Registry global: {'address': '0xf78bc8', 'value': None, 'relocation_symbol': None, 'has_relocation': False}
- Startup entry candidates: ['0x3053f0']
### container_ctor
- Calls: [{'site': '0x32a8ec', 'target': '0x32a8d8', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a8f2', 'pop']]
```asm
0x32a8e6 push {r3, r4, r7, lr}
0x32a8e8 mov r4, r0
0x32a8ea add r7, sp, #0
0x32a8ec bl #0x32a8d8
0x32a8f0 mov r0, r4
0x32a8f2 pop {r3, r4, r7, pc}
```
### container_init
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32b9d0', 'outside bound']]
```asm
0x32ba0a push {r7, lr}
0x32ba0c add r7, sp, #0
0x32ba0e pop.w {r7, lr}
0x32ba12 b.w #0x32b9d0
```
### init_body_candidate
- Calls: [{'site': '0x32b9d6', 'target': '0x32a1f0', 'plt': None, 'kind': 'bl'}, {'site': '0x32b9de', 'target': '0x32b9a0', 'plt': None, 'kind': 'bl'}, {'site': '0x32b9e4', 'target': '0x32a4a4', 'plt': None, 'kind': 'bl'}, {'site': '0x32b9ec', 'target': '0x32a49c', 'plt': None, 'kind': 'bl'}, {'site': '0x32b9f8', 'target': '0x32a4ac', 'plt': None, 'kind': 'bl'}, {'site': '0x32ba00', 'target': '0x32a4b4', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x32b9f0', 'str', 'r0, [r5]'], ['0x32b9fc', 'str', 'r5, [r0]'], ['0x32ba04', 'str', 'r6, [r0]'], ['0x32ba06', 'str', 'r5, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32ba08', 'pop']]
```asm
0x32b9d0 push {r3, r4, r5, r6, r7, lr}
0x32b9d2 add r7, sp, #0
0x32b9d4 mov r4, r0
0x32b9d6 bl #0x32a1f0
0x32b9da mov r1, r0
0x32b9dc mov r0, r4
0x32b9de bl #0x32b9a0
0x32b9e2 mov r0, r4
0x32b9e4 bl #0x32a4a4
0x32b9e8 mov r5, r0
0x32b9ea mov r0, r4
0x32b9ec bl #0x32a49c
0x32b9f0 str r0, [r5]
0x32b9f2 mov r6, r0
0x32b9f4 mov r0, r4
0x32b9f6 movs r5, #0
0x32b9f8 bl #0x32a4ac
0x32b9fc str r5, [r0]
0x32b9fe mov r0, r4
0x32ba00 bl #0x32a4b4
0x32ba04 str r6, [r0]
0x32ba06 str r5, [r4, #0x14]
0x32ba08 pop {r3, r4, r5, r6, r7, pc}
```
### search
- Calls: [{'site': '0x32ad68', 'target': '0x32a1f0', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad70', 'target': '0x32a49c', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad7c', 'target': '0x32ad10', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad84', 'target': '0x32a528', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad8e', 'target': '0x32a0da', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad96', 'target': '0x32acd4', 'plt': None, 'kind': 'bl'}, {'site': '0x32ada0', 'target': '0x30eab2', 'plt': None, 'kind': 'bl'}, {'site': '0x32ada8', 'target': '0x32a528', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x32ad80', 'str', 'r0, [r7, #4]'], ['0x32ad8a', 'str', 'r0, [r7]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32adb6', 'pop']]
```asm
0x32ad5e push {r4, r5, r6, r7, lr}
0x32ad60 sub sp, #0xc
0x32ad62 add r7, sp, #0
0x32ad64 mov r4, r0
0x32ad66 mov r5, r1
0x32ad68 bl #0x32a1f0
0x32ad6c mov r6, r0
0x32ad6e mov r0, r4
0x32ad70 bl #0x32a49c
0x32ad74 mov r1, r6
0x32ad76 mov r3, r5
0x32ad78 mov r2, r0
0x32ad7a mov r0, r4
0x32ad7c bl #0x32ad10
0x32ad80 str r0, [r7, #4]
0x32ad82 mov r0, r4
0x32ad84 bl #0x32a528
0x32ad88 mov r1, r7
0x32ad8a str r0, [r7]
0x32ad8c adds r0, r7, #4
0x32ad8e bl #0x32a0da
0x32ad92 cbnz r0, #0x32ada6
0x32ad94 ldr r0, [r7, #4]
0x32ad96 bl #0x32acd4
0x32ad9a mov r1, r5
0x32ad9c mov r2, r0
0x32ad9e mov r0, r4
0x32ada0 bl #0x30eab2
0x32ada4 cbz r0, #0x32adae
0x32ada6 mov r0, r4
0x32ada8 bl #0x32a528
0x32adac b #0x32adb0
0x32adae ldr r0, [r7, #4]
0x32adb0 add.w r7, r7, #0xc
0x32adb4 mov sp, r7
0x32adb6 pop {r4, r5, r6, r7, pc}
```
### lookup
- Calls: [{'site': '0x32add8', 'target': '0x32adb8', 'plt': None, 'kind': 'bl'}, {'site': '0x32ade2', 'target': '0x32a540', 'plt': None, 'kind': 'bl'}, {'site': '0x32adf0', 'target': '0x32a066', 'plt': None, 'kind': 'bl'}, {'site': '0x32adfc', 'target': '0x32a076', 'plt': None, 'kind': 'bl'}, {'site': '0x32ae08', 'target': '0x329d7e', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x32add0', 'str', 'r0, [r1, #-0xc]!'], ['0x32addc', 'str', 'r0, [r7, #0xc]'], ['0x32adea', 'str', 'r0, [r7, #8]']]
- Selector 8 immediates: [['0x32ade6', 'add.w', 'r1, r7, #8']]
- Literal candidates: [{'instruction': ['0x32adc8', 'ldr', 'r4, [pc, #0x4c]'], 'literal': {'address': '0x32ae18', 'value': '0xf78bc8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x32ae14', 'pop']]
```asm
0x32adc4 push {r4, r7, lr}
0x32adc6 sub sp, #0x14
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
0x32ae04 movs r0, #0x20
0x32ae06 ldr r1, [r7, #4]
0x32ae08 bl #0x329d7e
0x32ae0c mov r0, r4
0x32ae0e add.w r7, r7, #0x14
0x32ae12 mov sp, r7
0x32ae14 pop {r4, r7, pc}
```
### startup
- Calls: [{'site': '0x3053f6', 'target': '0x3295b8', 'plt': None, 'kind': 'bl'}, {'site': '0x3053fa', 'target': '0x3135a4', 'plt': None, 'kind': 'bl'}, {'site': '0x3053fe', 'target': '0x3157f4', 'plt': None, 'kind': 'bl'}, {'site': '0x305402', 'target': '0x2ff0c4', 'plt': None, 'kind': 'bl'}, {'site': '0x305406', 'target': '0x328fc8', 'plt': None, 'kind': 'bl'}, {'site': '0x30540c', 'target': '0x32bf6c', 'plt': None, 'kind': 'bl'}, {'site': '0x305410', 'target': '0x32ee28', 'plt': None, 'kind': 'bl'}, {'site': '0x305414', 'target': '0x2f8230', 'plt': None, 'kind': 'bl'}, {'site': '0x305418', 'target': '0x32f688', 'plt': None, 'kind': 'bl'}, {'site': '0x30541c', 'target': '0x311430', 'plt': None, 'kind': 'bl'}, {'site': '0x305428', 'target': '0x2f3c94', 'plt': None, 'kind': 'bl'}, {'site': '0x305432', 'target': '0x319bc8', 'plt': None, 'kind': 'bl'}, {'site': '0x305436', 'target': '0x2f98f4', 'plt': None, 'kind': 'bl'}, {'site': '0x30543a', 'target': '0x31f64c', 'plt': None, 'kind': 'bl'}, {'site': '0x30561c', 'target': '0xe043c', 'plt': {'slot': '0xefba38', 'symbol': 'osal_reg_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x30562e', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x30563e', 'target': '0x3055cc', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x305624', 'str', 'r0, [sp]'], ['0x30563a', 'str', 'r3, [sp]'], ['0x30563c', 'str', 'r3, [sp, #4]']]
- Selector 8 immediates: [['0x305614', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x305610', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x30564c', 'value': '0xf0c0dc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c0dc', 'value': '0x8704ed', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0e0', 'value': '0xffffffff', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0e4', 'value': '0xcf016d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0e8', 'value': '0x87017b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0ec', 'value': '0xae8114', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f0', 'value': '0x870136', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f4', 'value': '0x18b04dc', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f8', 'value': '0x8704dd', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x305612', 'ldr', 'r1, [pc, #0x3c]'], 'literal': {'address': '0x305650', 'value': '0xf77efc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x305616', 'ldr', 'r2, [pc, #0x3c]'], 'literal': {'address': '0x305654', 'value': '0x3057f5', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x3057f4', 'value': '0x47f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x3057f8', 'value': '0x4d97b084', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x3057fc', 'value': '0xaf024604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305800', 'value': '0x210a2004', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305804', 'value': '0x4b952200', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305808', 'value': '0x46aa9500', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x30580c', 'value': '0xeb4cf5da', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305810', 'value': '0xf0002c00', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x30562c', 'ldr', 'r3, [pc, #0x28]'], 'literal': {'address': '0x305658', 'value': '0xb9eb21', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xb9eb20', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb24', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb28', 'value': '0x59434341', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb2c', 'value': '0x734f205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb30', 'value': '0x72456c61', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb34', 'value': '0x203d2072', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb38', 'value': '0x30257830', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb3c', 'value': '0x5b007838', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x305648', 'pop']]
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
0x30560c push {r4, r7, lr}
0x30560e sub sp, #0xc
0x305610 ldr r3, [pc, #0x38]
0x305612 ldr r1, [pc, #0x3c]
0x305614 add r7, sp, #8
0x305616 ldr r2, [pc, #0x3c]
0x305618 ldr r0, [r3]
0x30561a movs r3, #0
0x30561c blx #0xe043c
0x305620 mov r4, r0
0x305622 cbz r0, #0x305642
0x305624 str r0, [sp]
0x305626 movs r1, #0xa
0x305628 movs r0, #1
0x30562a movs r2, #0
0x30562c ldr r3, [pc, #0x28]
0x30562e blx #0xdfea8
0x305632 movs r3, #0
0x305634 movs r0, #1
0x305636 movs r1, #0x87
0x305638 mov r2, r4
0x30563a str r3, [sp]
0x30563c str r3, [sp, #4]
0x30563e bl #0x3055cc
0x305642 add.w r7, r7, #4
0x305646 mov sp, r7
0x305648 pop {r4, r7, pc}
```
### callee_0x32a8e6
- Calls: [{'site': '0x32a8ec', 'target': '0x32a8d8', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a8f2', 'pop']]
```asm
0x32a8e6 push {r3, r4, r7, lr}
0x32a8e8 mov r4, r0
0x32a8ea add r7, sp, #0
0x32a8ec bl #0x32a8d8
0x32a8f0 mov r0, r4
0x32a8f2 pop {r3, r4, r7, pc}
```
### callee_0x32ba0a
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32b9d0', 'outside bound']]
```asm
0x32ba0a push {r7, lr}
0x32ba0c add r7, sp, #0
0x32ba0e pop.w {r7, lr}
0x32ba12 b.w #0x32b9d0
```
### callee_0x32b9d0
- Calls: [{'site': '0x32b9d6', 'target': '0x32a1f0', 'plt': None, 'kind': 'bl'}, {'site': '0x32b9de', 'target': '0x32b9a0', 'plt': None, 'kind': 'bl'}, {'site': '0x32b9e4', 'target': '0x32a4a4', 'plt': None, 'kind': 'bl'}, {'site': '0x32b9ec', 'target': '0x32a49c', 'plt': None, 'kind': 'bl'}, {'site': '0x32b9f8', 'target': '0x32a4ac', 'plt': None, 'kind': 'bl'}, {'site': '0x32ba00', 'target': '0x32a4b4', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x32b9f0', 'str', 'r0, [r5]'], ['0x32b9fc', 'str', 'r5, [r0]'], ['0x32ba04', 'str', 'r6, [r0]'], ['0x32ba06', 'str', 'r5, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32ba08', 'pop']]
```asm
0x32b9d0 push {r3, r4, r5, r6, r7, lr}
0x32b9d2 add r7, sp, #0
0x32b9d4 mov r4, r0
0x32b9d6 bl #0x32a1f0
0x32b9da mov r1, r0
0x32b9dc mov r0, r4
0x32b9de bl #0x32b9a0
0x32b9e2 mov r0, r4
0x32b9e4 bl #0x32a4a4
0x32b9e8 mov r5, r0
0x32b9ea mov r0, r4
0x32b9ec bl #0x32a49c
0x32b9f0 str r0, [r5]
0x32b9f2 mov r6, r0
0x32b9f4 mov r0, r4
0x32b9f6 movs r5, #0
0x32b9f8 bl #0x32a4ac
0x32b9fc str r5, [r0]
0x32b9fe mov r0, r4
0x32ba00 bl #0x32a4b4
0x32ba04 str r6, [r0]
0x32ba06 str r5, [r4, #0x14]
0x32ba08 pop {r3, r4, r5, r6, r7, pc}
```
### callee_0x32ad5e
- Calls: [{'site': '0x32ad68', 'target': '0x32a1f0', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad70', 'target': '0x32a49c', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad7c', 'target': '0x32ad10', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad84', 'target': '0x32a528', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad8e', 'target': '0x32a0da', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad96', 'target': '0x32acd4', 'plt': None, 'kind': 'bl'}, {'site': '0x32ada0', 'target': '0x30eab2', 'plt': None, 'kind': 'bl'}, {'site': '0x32ada8', 'target': '0x32a528', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x32ad80', 'str', 'r0, [r7, #4]'], ['0x32ad8a', 'str', 'r0, [r7]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32adb6', 'pop']]
```asm
0x32ad5e push {r4, r5, r6, r7, lr}
0x32ad60 sub sp, #0xc
0x32ad62 add r7, sp, #0
0x32ad64 mov r4, r0
0x32ad66 mov r5, r1
0x32ad68 bl #0x32a1f0
0x32ad6c mov r6, r0
0x32ad6e mov r0, r4
0x32ad70 bl #0x32a49c
0x32ad74 mov r1, r6
0x32ad76 mov r3, r5
0x32ad78 mov r2, r0
0x32ad7a mov r0, r4
0x32ad7c bl #0x32ad10
0x32ad80 str r0, [r7, #4]
0x32ad82 mov r0, r4
0x32ad84 bl #0x32a528
0x32ad88 mov r1, r7
0x32ad8a str r0, [r7]
0x32ad8c adds r0, r7, #4
0x32ad8e bl #0x32a0da
0x32ad92 cbnz r0, #0x32ada6
0x32ad94 ldr r0, [r7, #4]
0x32ad96 bl #0x32acd4
0x32ad9a mov r1, r5
0x32ad9c mov r2, r0
0x32ad9e mov r0, r4
0x32ada0 bl #0x30eab2
0x32ada4 cbz r0, #0x32adae
0x32ada6 mov r0, r4
0x32ada8 bl #0x32a528
0x32adac b #0x32adb0
0x32adae ldr r0, [r7, #4]
0x32adb0 add.w r7, r7, #0xc
0x32adb4 mov sp, r7
0x32adb6 pop {r4, r5, r6, r7, pc}
```
### callee_0x32adc4
- Calls: [{'site': '0x32add8', 'target': '0x32adb8', 'plt': None, 'kind': 'bl'}, {'site': '0x32ade2', 'target': '0x32a540', 'plt': None, 'kind': 'bl'}, {'site': '0x32adf0', 'target': '0x32a066', 'plt': None, 'kind': 'bl'}, {'site': '0x32adfc', 'target': '0x32a076', 'plt': None, 'kind': 'bl'}, {'site': '0x32ae08', 'target': '0x329d7e', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x32add0', 'str', 'r0, [r1, #-0xc]!'], ['0x32addc', 'str', 'r0, [r7, #0xc]'], ['0x32adea', 'str', 'r0, [r7, #8]']]
- Selector 8 immediates: [['0x32ade6', 'add.w', 'r1, r7, #8']]
- Literal candidates: [{'instruction': ['0x32adc8', 'ldr', 'r4, [pc, #0x4c]'], 'literal': {'address': '0x32ae18', 'value': '0xf78bc8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x32ae14', 'pop']]
```asm
0x32adc4 push {r4, r7, lr}
0x32adc6 sub sp, #0x14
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
0x32ae04 movs r0, #0x20
0x32ae06 ldr r1, [r7, #4]
0x32ae08 bl #0x329d7e
0x32ae0c mov r0, r4
0x32ae0e add.w r7, r7, #0x14
0x32ae12 mov sp, r7
0x32ae14 pop {r4, r7, pc}
```
### callee_0x3053f0
- Calls: [{'site': '0x3053f6', 'target': '0x3295b8', 'plt': None, 'kind': 'bl'}, {'site': '0x3053fa', 'target': '0x3135a4', 'plt': None, 'kind': 'bl'}, {'site': '0x3053fe', 'target': '0x3157f4', 'plt': None, 'kind': 'bl'}, {'site': '0x305402', 'target': '0x2ff0c4', 'plt': None, 'kind': 'bl'}, {'site': '0x305406', 'target': '0x328fc8', 'plt': None, 'kind': 'bl'}, {'site': '0x30540c', 'target': '0x32bf6c', 'plt': None, 'kind': 'bl'}, {'site': '0x305410', 'target': '0x32ee28', 'plt': None, 'kind': 'bl'}, {'site': '0x305414', 'target': '0x2f8230', 'plt': None, 'kind': 'bl'}, {'site': '0x305418', 'target': '0x32f688', 'plt': None, 'kind': 'bl'}, {'site': '0x30541c', 'target': '0x311430', 'plt': None, 'kind': 'bl'}, {'site': '0x305428', 'target': '0x2f3c94', 'plt': None, 'kind': 'bl'}, {'site': '0x305432', 'target': '0x319bc8', 'plt': None, 'kind': 'bl'}, {'site': '0x305436', 'target': '0x2f98f4', 'plt': None, 'kind': 'bl'}, {'site': '0x30543a', 'target': '0x31f64c', 'plt': None, 'kind': 'bl'}, {'site': '0x30561c', 'target': '0xe043c', 'plt': {'slot': '0xefba38', 'symbol': 'osal_reg_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x30562e', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x30563e', 'target': '0x3055cc', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x305624', 'str', 'r0, [sp]'], ['0x30563a', 'str', 'r3, [sp]'], ['0x30563c', 'str', 'r3, [sp, #4]']]
- Selector 8 immediates: [['0x305614', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x305610', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x30564c', 'value': '0xf0c0dc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c0dc', 'value': '0x8704ed', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0e0', 'value': '0xffffffff', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0e4', 'value': '0xcf016d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0e8', 'value': '0x87017b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0ec', 'value': '0xae8114', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f0', 'value': '0x870136', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f4', 'value': '0x18b04dc', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f8', 'value': '0x8704dd', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x305612', 'ldr', 'r1, [pc, #0x3c]'], 'literal': {'address': '0x305650', 'value': '0xf77efc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x305616', 'ldr', 'r2, [pc, #0x3c]'], 'literal': {'address': '0x305654', 'value': '0x3057f5', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x3057f4', 'value': '0x47f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x3057f8', 'value': '0x4d97b084', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x3057fc', 'value': '0xaf024604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305800', 'value': '0x210a2004', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305804', 'value': '0x4b952200', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305808', 'value': '0x46aa9500', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x30580c', 'value': '0xeb4cf5da', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305810', 'value': '0xf0002c00', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x30562c', 'ldr', 'r3, [pc, #0x28]'], 'literal': {'address': '0x305658', 'value': '0xb9eb21', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xb9eb20', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb24', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb28', 'value': '0x59434341', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb2c', 'value': '0x734f205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb30', 'value': '0x72456c61', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb34', 'value': '0x203d2072', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb38', 'value': '0x30257830', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb3c', 'value': '0x5b007838', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x305648', 'pop']]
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
0x30560c push {r4, r7, lr}
0x30560e sub sp, #0xc
0x305610 ldr r3, [pc, #0x38]
0x305612 ldr r1, [pc, #0x3c]
0x305614 add r7, sp, #8
0x305616 ldr r2, [pc, #0x3c]
0x305618 ldr r0, [r3]
0x30561a movs r3, #0
0x30561c blx #0xe043c
0x305620 mov r4, r0
0x305622 cbz r0, #0x305642
0x305624 str r0, [sp]
0x305626 movs r1, #0xa
0x305628 movs r0, #1
0x30562a movs r2, #0
0x30562c ldr r3, [pc, #0x28]
0x30562e blx #0xdfea8
0x305632 movs r3, #0
0x305634 movs r0, #1
0x305636 movs r1, #0x87
0x305638 mov r2, r4
0x30563a str r3, [sp]
0x30563c str r3, [sp, #4]
0x30563e bl #0x3055cc
0x305642 add.w r7, r7, #4
0x305646 mov sp, r7
0x305648 pop {r4, r7, pc}
```
### callee_0x32a8d8
- Calls: [{'site': '0x32a8de', 'target': '0x32a8ba', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a8e4', 'pop']]
```asm
0x32a8d8 push {r3, r4, r7, lr}
0x32a8da mov r4, r0
0x32a8dc add r7, sp, #0
0x32a8de bl #0x32a8ba
0x32a8e2 mov r0, r4
0x32a8e4 pop {r3, r4, r7, pc}
```
### callee_0x32a1f0
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a1f6', 'pop']]
```asm
0x32a1f0 push {r7, lr}
0x32a1f2 add r7, sp, #0
0x32a1f4 ldr r0, [r0, #8]
0x32a1f6 pop {r7, pc}
```
### callee_0x32b9a0
- Calls: [{'site': '0x32b9ac', 'target': '0x32a414', 'plt': None, 'kind': 'bl'}, {'site': '0x32b9b4', 'target': '0x32b9a0', 'plt': None, 'kind': 'bl'}, {'site': '0x32b9ba', 'target': '0x32a41c', 'plt': None, 'kind': 'bl'}, {'site': '0x32b9c4', 'target': '0x32b8f4', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32b9ce', 'pop']]
```asm
0x32b9a0 push {r3, r4, r5, r6, r7, lr}
0x32b9a2 mov r5, r0
0x32b9a4 add r7, sp, #0
0x32b9a6 mov r4, r1
0x32b9a8 b #0x32b9ca
0x32b9aa mov r0, r4
0x32b9ac bl #0x32a414
0x32b9b0 mov r1, r0
0x32b9b2 mov r0, r5
0x32b9b4 bl #0x32b9a0
0x32b9b8 mov r0, r4
0x32b9ba bl #0x32a41c
0x32b9be mov r1, r4
0x32b9c0 mov r6, r0
0x32b9c2 mov r0, r5
0x32b9c4 bl #0x32b8f4
0x32b9c8 mov r4, r6
0x32b9ca cmp r4, #0
0x32b9cc bne #0x32b9aa
0x32b9ce pop {r3, r4, r5, r6, r7, pc}
```
### callee_0x32a4a4
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a4aa', 'pop']]
```asm
0x32a4a4 push {r7, lr}
0x32a4a6 adds r0, #0xc
0x32a4a8 add r7, sp, #0
0x32a4aa pop {r7, pc}
```
### callee_0x32a49c
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a4a2', 'pop']]
```asm
0x32a49c push {r7, lr}
0x32a49e adds r0, #4
0x32a4a0 add r7, sp, #0
0x32a4a2 pop {r7, pc}
```
### callee_0x32a4ac
- Calls: []
- Stores: []
- Selector 8 immediates: [['0x32a4ae', 'adds', 'r0, #8']]
- Literal candidates: []
- Stops: [['0x32a4b2', 'pop']]
```asm
0x32a4ac push {r7, lr}
0x32a4ae adds r0, #8
0x32a4b0 add r7, sp, #0
0x32a4b2 pop {r7, pc}
```
### callee_0x32a4b4
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a4ba', 'pop']]
```asm
0x32a4b4 push {r7, lr}
0x32a4b6 adds r0, #0x10
0x32a4b8 add r7, sp, #0
0x32a4ba pop {r7, pc}
```
### callee_0x32ad10
- Calls: [{'site': '0x32ad4e', 'target': '0x32a4fc', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad24', 'target': '0x32acf6', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad2e', 'target': '0x30eab2', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad38', 'target': '0x32a41c', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad40', 'target': '0x32a414', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: [['0x32ad14', 'sub', 'sp, #8'], ['0x32ad54', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x32ad5a', 'pop.w']]
```asm
0x32ad10 push.w {r4, r5, r6, r7, r8, lr}
0x32ad14 sub sp, #8
0x32ad16 mov r6, r0
0x32ad18 add r7, sp, #0
0x32ad1a mov r4, r1
0x32ad1c mov r5, r2
0x32ad1e mov r8, r3
0x32ad20 b #0x32ad46
0x32ad22 mov r0, r4
0x32ad24 bl #0x32acf6
0x32ad28 mov r2, r8
0x32ad2a mov r1, r0
0x32ad2c mov r0, r6
0x32ad2e bl #0x30eab2
0x32ad32 cbnz r0, #0x32ad3e
0x32ad34 mov r0, r4
0x32ad36 mov r5, r4
0x32ad38 bl #0x32a41c
0x32ad3c b #0x32ad44
0x32ad3e mov r0, r4
0x32ad40 bl #0x32a414
0x32ad44 mov r4, r0
0x32ad46 cmp r4, #0
0x32ad48 bne #0x32ad22
0x32ad4a adds r0, r7, #4
0x32ad4c mov r1, r5
0x32ad4e bl #0x32a4fc
0x32ad52 ldr r0, [r7, #4]
0x32ad54 add.w r7, r7, #8
0x32ad58 mov sp, r7
0x32ad5a pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x32a528
- Calls: [{'site': '0x32a532', 'target': '0x32a4fc', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: [['0x32a52a', 'sub', 'sp, #8'], ['0x32a538', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x32a53e', 'pop']]
```asm
0x32a528 push {r7, lr}
0x32a52a sub sp, #8
0x32a52c add r7, sp, #0
0x32a52e adds r1, r0, #4
0x32a530 adds r0, r7, #4
0x32a532 bl #0x32a4fc
0x32a536 ldr r0, [r7, #4]
0x32a538 add.w r7, r7, #8
0x32a53c mov sp, r7
0x32a53e pop {r7, pc}
```
### callee_0x32a0da
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a0ea', 'pop']]
```asm
0x32a0da ldr r3, [r0]
0x32a0dc ldr r0, [r1]
0x32a0de push {r7, lr}
0x32a0e0 subs r1, r3, r0
0x32a0e2 rsbs r0, r1, #0
0x32a0e4 add r7, sp, #0
0x32a0e6 adc.w r0, r0, r1
0x32a0ea pop {r7, pc}
```
### callee_0x32acd4
- Calls: [{'site': '0x32acda', 'target': '0x32accc', 'plt': None, 'kind': 'bl'}, {'site': '0x32ace2', 'target': '0x32a6ce', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: [['0x32acd6', 'sub', 'sp, #8'], ['0x32ace6', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x32acec', 'pop']]
```asm
0x32acd4 push {r7, lr}
0x32acd6 sub sp, #8
0x32acd8 add r7, sp, #0
0x32acda bl #0x32accc
0x32acde mov r1, r0
0x32ace0 adds r0, r7, #4
0x32ace2 bl #0x32a6ce
0x32ace6 add.w r7, r7, #8
0x32acea mov sp, r7
0x32acec pop {r7, pc}
```
### callee_0x30eab2
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x30eac2', 'pop']]
```asm
0x30eab2 ldr r0, [r2]
0x30eab4 ldr r3, [r1]
0x30eab6 push {r7, lr}
0x30eab8 cmp r3, r0
0x30eaba add r7, sp, #0
0x30eabc ite ge
0x30eabe movs r0, #0
0x30eac0 movs r0, #1
0x30eac2 pop {r7, pc}
```
### callee_0x32adb8
- Calls: [{'site': '0x32adbc', 'target': '0x32ad5e', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32adc0', 'pop']]
```asm
0x32adb8 push {r7, lr}
0x32adba add r7, sp, #0
0x32adbc bl #0x32ad5e
0x32adc0 pop {r7, pc}
```
### callee_0x32a540
- Calls: [{'site': '0x32a544', 'target': '0x32a528', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a548', 'pop']]
```asm
0x32a540 push {r7, lr}
0x32a542 add r7, sp, #0
0x32a544 bl #0x32a528
0x32a548 pop {r7, pc}
```
### callee_0x32a066
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a074', 'pop']]
```asm
0x32a066 ldr r3, [r0]
0x32a068 ldr r0, [r1]
0x32a06a push {r7, lr}
0x32a06c subs r0, r3, r0
0x32a06e add r7, sp, #0
0x32a070 it ne
0x32a072 movs r0, #1
0x32a074 pop {r7, pc}
```
### callee_0x32a076
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a07e', 'pop']]
```asm
0x32a076 ldr r0, [r0]
0x32a078 push {r7, lr}
0x32a07a adds r0, #0x10
0x32a07c add r7, sp, #0
0x32a07e pop {r7, pc}
```
### callee_0x329d7e
- Calls: [{'site': '0x329da2', 'target': '0x329c1a', 'plt': None, 'kind': 'bl'}, {'site': '0x329daa', 'target': '0xe1888', 'plt': {'slot': '0xefc094', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x329d88', 'str', 'r3, [r7, #4]'], ['0x329d8a', 'str', 'r3, [r7]'], ['0x329d92', 'strh', 'r3, [r7, #4]'], ['0x329d98', 'strb', 'r3, [r7, #4]'], ['0x329da0', 'strh', 'r3, [r7, #2]']]
- Selector 8 immediates: [['0x329d80', 'sub', 'sp, #8'], ['0x329dae', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x329db4', 'pop']]
```asm
0x329d7e push {r7, lr}
0x329d80 sub sp, #8
0x329d82 add r7, sp, #0
0x329d84 movs r3, #0
0x329d86 movs r2, #4
0x329d88 str r3, [r7, #4]
0x329d8a str r3, [r7]
0x329d8c bfi r3, r0, #4, #0xc
0x329d90 mov r0, r7
0x329d92 strh r3, [r7, #4]
0x329d94 bfi r3, r2, #0, #4
0x329d98 strb r3, [r7, #4]
0x329d9a movs r3, #0
0x329d9c bfi r3, r1, #4, #0xc
0x329da0 strh r3, [r7, #2]
0x329da2 bl #0x329c1a
0x329da6 movs r0, #7
0x329da8 mov r1, r7
0x329daa blx #0xe1888
0x329dae add.w r7, r7, #8
0x329db2 mov sp, r7
0x329db4 pop {r7, pc}
```
### callee_0x3295b8
- Calls: [{'site': '0x3295de', 'target': '0x329360', 'plt': None, 'kind': 'bl'}, {'site': '0x3295f2', 'target': '0x329320', 'plt': None, 'kind': 'bl'}, {'site': '0x329600', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x3295c0', 'str', 'r4, [r3]'], ['0x3295c8', 'strb', 'r4, [r3]'], ['0x3295cc', 'strb', 'r4, [r3]'], ['0x3295d0', 'strb', 'r5, [r3]'], ['0x3295d4', 'strb', 'r5, [r3]'], ['0x3295d8', 'str', 'r4, [r3]'], ['0x3295dc', 'str', 'r4, [r3]'], ['0x3295e6', 'str', 'r0, [sp]'], ['0x3295f0', 'str', 'r4, [sp, #4]'], ['0x3295fe', 'str', 'r6, [sp]']]
- Selector 8 immediates: [['0x3295c6', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x3295b8', 'ldr', 'r3, [pc, #0x50]'], 'literal': {'address': '0x32960c', 'value': '0xf78bc4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x3295c4', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x329610', 'value': '0xf78bc1', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x3295ca', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x329614', 'value': '0xf78bc0', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x3295ce', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x329618', 'value': '0xf0c0fc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c0fc', 'value': '0x634f0101', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c100', 'value': '0x644f00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c104', 'value': '0x4f00674f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c108', 'value': '0x63500066', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c10c', 'value': '0x645000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c110', 'value': '0x4f00734f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c114', 'value': '0x76530072', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c118', 'value': '0x3f3f00', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x3295d2', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x32961c', 'value': '0xf0c0fd', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c0fc', 'value': '0x634f0101', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c100', 'value': '0x644f00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c104', 'value': '0x4f00674f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c108', 'value': '0x63500066', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c10c', 'value': '0x645000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c110', 'value': '0x4f00734f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c114', 'value': '0x76530072', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c118', 'value': '0x3f3f00', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x3295d6', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x329620', 'value': '0xf78bbc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x3295da', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x329624', 'value': '0xf78bb8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x3295fc', 'ldr', 'r3, [pc, #0x28]'], 'literal': {'address': '0x329628', 'value': '0xba444c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba444c', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4450', 'value': '0x555f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4454', 'value': '0x45544144', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4458', 'value': '0x6e69205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba445c', 'value': '0x61697469', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4460', 'value': '0x657a696c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4464', 'value': '0x45202928', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4468', 'value': '0x726f7272', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x32960a', 'pop']]
```asm
0x3295b8 ldr r3, [pc, #0x50]
0x3295ba push {r4, r5, r6, r7, lr}
0x3295bc sub sp, #0xc
0x3295be movs r4, #0
0x3295c0 str r4, [r3]
0x3295c2 movs r5, #1
0x3295c4 ldr r3, [pc, #0x48]
0x3295c6 add r7, sp, #8
0x3295c8 strb r4, [r3]
0x3295ca ldr r3, [pc, #0x48]
0x3295cc strb r4, [r3]
0x3295ce ldr r3, [pc, #0x48]
0x3295d0 strb r5, [r3]
0x3295d2 ldr r3, [pc, #0x48]
0x3295d4 strb r5, [r3]
0x3295d6 ldr r3, [pc, #0x48]
0x3295d8 str r4, [r3]
0x3295da ldr r3, [pc, #0x48]
0x3295dc str r4, [r3]
0x3295de bl #0x329360
0x3295e2 mov r6, r0
0x3295e4 cbz r0, #0x329604
0x3295e6 str r0, [sp]
0x3295e8 movs r1, #0x25
0x3295ea mov r0, r5
0x3295ec movs r2, #7
0x3295ee mov r3, r4
0x3295f0 str r4, [sp, #4]
0x3295f2 bl #0x329320
0x3295f6 mov r0, r5
0x3295f8 movs r1, #0xa
0x3295fa mov r2, r4
0x3295fc ldr r3, [pc, #0x28]
0x3295fe str r6, [sp]
0x329600 blx #0xdfea8
0x329604 add.w r7, r7, #4
0x329608 mov sp, r7
0x32960a pop {r4, r5, r6, r7, pc}
```
### callee_0x3135a4
- Calls: [{'site': '0x3135b2', 'target': '0x313180', 'plt': None, 'kind': 'bl'}, {'site': '0x3135c0', 'target': '0xe00c8', 'plt': {'slot': '0xefb920', 'symbol': 'osal_reg_sync_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x3135d2', 'target': '0x311d16', 'plt': None, 'kind': 'bl'}, {'site': '0x3135e0', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x3135e6', 'target': '0x3133f4', 'plt': None, 'kind': 'bl'}, {'site': '0x3135ea', 'target': '0x312460', 'plt': None, 'kind': 'bl'}, {'site': '0x3135ee', 'target': '0x31277c', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x3135b0', 'str', 'r4, [r5]'], ['0x3135d0', 'str', 'r4, [sp]'], ['0x3135de', 'str', 'r5, [sp]']]
- Selector 8 immediates: [['0x3135a6', 'sub', 'sp, #8'], ['0x3135ac', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x3135a8', 'ldr', 'r5, [pc, #0x50]'], 'literal': {'address': '0x3135fc', 'value': '0xf77f18', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x3135ae', 'ldr', 'r0, [pc, #0x50]'], 'literal': {'address': '0x313600', 'value': '0xf77f1c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x3135b6', 'ldr', 'r3, [pc, #0x4c]'], 'literal': {'address': '0x313604', 'value': '0xf0c0e8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c0e8', 'value': '0x87017b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0ec', 'value': '0xae8114', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f0', 'value': '0x870136', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f4', 'value': '0x18b04dc', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f8', 'value': '0x8704dd', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0fc', 'value': '0x634f0101', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c100', 'value': '0x644f00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c104', 'value': '0x4f00674f', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x3135ba', 'ldr', 'r2, [pc, #0x4c]'], 'literal': {'address': '0x313608', 'value': '0x311d51', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x311d50', 'value': '0x2000b580', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x311d54', 'value': '0xf240b082', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x311d58', 'value': '0x4602513b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x311d5c', 'value': '0x4603af02', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x311d60', 'value': '0xf7ff9000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x311d64', 'value': '0x46bdffd8', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x311d68', 'value': '0x2200bd80', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x311d6c', 'value': '0x31fff04f', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x3135dc', 'ldr', 'r3, [pc, #0x2c]'], 'literal': {'address': '0x31360c', 'value': '0xba13fe', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba13fe', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1402', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1406', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba140a', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba140e', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1412', 'value': '0x696e6920', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1416', 'value': '0x6c616974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba141a', 'value': '0x28657a69', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x312e40', 'outside bound']]
```asm
0x3135a4 push {r4, r5, r7, lr}
0x3135a6 sub sp, #8
0x3135a8 ldr r5, [pc, #0x50]
0x3135aa movs r4, #0
0x3135ac add r7, sp, #8
0x3135ae ldr r0, [pc, #0x50]
0x3135b0 str r4, [r5]
0x3135b2 bl #0x313180
0x3135b6 ldr r3, [pc, #0x4c]
0x3135b8 mov r1, r5
0x3135ba ldr r2, [pc, #0x4c]
0x3135bc ldr r0, [r3]
0x3135be mov r3, r4
0x3135c0 blx #0xe00c8
0x3135c4 mov r5, r0
0x3135c6 cbz r0, #0x3135e6
0x3135c8 movs r0, #1
0x3135ca movs r1, #0x26
0x3135cc mov r2, r5
0x3135ce mov r3, r4
0x3135d0 str r4, [sp]
0x3135d2 bl #0x311d16
0x3135d6 movs r0, #1
0x3135d8 movs r1, #0xa
0x3135da mov r2, r4
0x3135dc ldr r3, [pc, #0x2c]
0x3135de str r5, [sp]
0x3135e0 blx #0xdfea8
0x3135e4 b #0x3135f2
0x3135e6 bl #0x3133f4
0x3135ea bl #0x312460
0x3135ee bl #0x31277c
0x3135f2 mov sp, r7
0x3135f4 pop.w {r4, r5, r7, lr}
0x3135f8 b.w #0x312e40
```
### callee_0x3157f4
- Calls: [{'site': '0x3157fe', 'target': '0xe5f28', 'plt': {'slot': '0xefd6f0', 'symbol': 'pthread_mutex_init'}, 'kind': 'blx'}, {'site': '0x315808', 'target': '0x315644', 'plt': None, 'kind': 'bl'}, {'site': '0x315816', 'target': '0xe00c8', 'plt': {'slot': '0xefb920', 'symbol': 'osal_reg_sync_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x31582a', 'target': '0x315034', 'plt': None, 'kind': 'bl'}, {'site': '0x315838', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x315806', 'str', 'r4, [r3]'], ['0x315826', 'str', 'r4, [sp]'], ['0x315828', 'str', 'r4, [sp, #4]'], ['0x315836', 'str', 'r5, [sp]']]
- Selector 8 immediates: [['0x3157f6', 'sub', 'sp, #8'], ['0x3157fc', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x3157fa', 'ldr', 'r0, [pc, #0x44]'], 'literal': {'address': '0x315840', 'value': '0xf786c0', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x315802', 'ldr', 'r3, [pc, #0x40]'], 'literal': {'address': '0x315844', 'value': '0xf786bc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x31580c', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x315848', 'value': '0xf0c0f0', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c0f0', 'value': '0x870136', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f4', 'value': '0x18b04dc', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f8', 'value': '0x8704dd', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0fc', 'value': '0x634f0101', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c100', 'value': '0x644f00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c104', 'value': '0x4f00674f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c108', 'value': '0x63500066', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c10c', 'value': '0x645000', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x31580e', 'ldr', 'r1, [pc, #0x3c]'], 'literal': {'address': '0x31584c', 'value': '0xf786b8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x315810', 'ldr', 'r2, [pc, #0x3c]'], 'literal': {'address': '0x315850', 'value': '0x315a25', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x315a24', 'value': '0x4ff0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x315a28', 'value': '0x4604b087', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x315a2c', 'value': '0xf7ffaf02', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x315a30', 'value': '0xf7fffb81', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x315a34', 'value': '0x2c00fe07', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x315a38', 'value': '0x80e7f000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x315a3c', 'value': '0xf5c92014', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x315a40', 'value': '0x4621ed3c', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x315834', 'ldr', 'r3, [pc, #0x1c]'], 'literal': {'address': '0x315854', 'value': '0xba1c41', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba1c40', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1c44', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1c48', 'value': '0x47564c53', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1c4c', 'value': '0x4154535f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1c50', 'value': '0x5d535554', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1c54', 'value': '0x696e6920', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1c58', 'value': '0x6c616974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1c5c', 'value': '0x28657a69', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x31583e', 'pop']]
```asm
0x3157f4 push {r4, r5, r7, lr}
0x3157f6 sub sp, #8
0x3157f8 movs r1, #0
0x3157fa ldr r0, [pc, #0x44]
0x3157fc add r7, sp, #8
0x3157fe blx #0xe5f28
0x315802 ldr r3, [pc, #0x40]
0x315804 movs r4, #0
0x315806 str r4, [r3]
0x315808 bl #0x315644
0x31580c ldr r3, [pc, #0x38]
0x31580e ldr r1, [pc, #0x3c]
0x315810 ldr r2, [pc, #0x3c]
0x315812 ldr r0, [r3]
0x315814 mov r3, r4
0x315816 blx #0xe00c8
0x31581a mov r5, r0
0x31581c cbz r0, #0x31583c
0x31581e movs r0, #1
0x315820 movs r1, #0x24
0x315822 mov r2, r5
0x315824 mov r3, r4
0x315826 str r4, [sp]
0x315828 str r4, [sp, #4]
0x31582a bl #0x315034
0x31582e movs r0, #1
0x315830 movs r1, #0xa
0x315832 mov r2, r4
0x315834 ldr r3, [pc, #0x1c]
0x315836 str r5, [sp]
0x315838 blx #0xdfea8
0x31583c mov sp, r7
0x31583e pop {r4, r5, r7, pc}
```
### callee_0x2ff0c4
- Calls: [{'site': '0x2ff0ca', 'target': '0x2fede4', 'plt': None, 'kind': 'bl'}, {'site': '0x2ff0da', 'target': '0x2fedac', 'plt': None, 'kind': 'bl'}, {'site': '0x2ff0e8', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x2ff0ec', 'target': '0x2fee04', 'plt': None, 'kind': 'bl'}, {'site': '0x2ff0fc', 'target': '0x2fedac', 'plt': None, 'kind': 'bl'}, {'site': '0x2ff10a', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x2ff10e', 'target': '0x2fed8c', 'plt': None, 'kind': 'bl'}, {'site': '0x2ff11e', 'target': '0x2fedac', 'plt': None, 'kind': 'bl'}, {'site': '0x2ff12c', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x2ff0e6', 'str', 'r4, [sp]'], ['0x2ff108', 'str', 'r4, [sp]'], ['0x2ff12a', 'str', 'r4, [sp]']]
- Selector 8 immediates: [['0x2ff0c8', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x2ff0e4', 'ldr', 'r3, [pc, #0x50]'], 'literal': {'address': '0x2ff138', 'value': '0xb9c0d2', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xb9c0d2', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c0d6', 'value': '0x505f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c0da', 'value': '0x495f5257', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c0de', 'value': '0x5d4f464e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c0e2', 'value': '0x696e6920', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c0e6', 'value': '0x6c616974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c0ea', 'value': '0x28657a69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c0ee', 'value': '0x65522029', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x2ff106', 'ldr', 'r3, [pc, #0x34]'], 'literal': {'address': '0x2ff13c', 'value': '0xb9c10d', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xb9c10c', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c110', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c114', 'value': '0x5f525750', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c118', 'value': '0x4f464e49', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c11c', 'value': '0x6e69205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c120', 'value': '0x61697469', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c124', 'value': '0x657a696c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c128', 'value': '0x52202928', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x2ff128', 'ldr', 'r3, [pc, #0x14]'], 'literal': {'address': '0x2ff140', 'value': '0xb9c149', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xb9c148', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c14c', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c150', 'value': '0x5f525750', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c154', 'value': '0x4f464e49', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c158', 'value': '0x6e69205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c15c', 'value': '0x61697469', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c160', 'value': '0x657a696c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9c164', 'value': '0x52202928', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x2ff136', 'pop']]
```asm
0x2ff0c4 push {r4, r7, lr}
0x2ff0c6 sub sp, #0xc
0x2ff0c8 add r7, sp, #8
0x2ff0ca bl #0x2fede4
0x2ff0ce mov r4, r0
0x2ff0d0 cbz r0, #0x2ff0ec
0x2ff0d2 movs r0, #1
0x2ff0d4 movs r1, #0x22
0x2ff0d6 mov r2, r4
0x2ff0d8 movs r3, #0
0x2ff0da bl #0x2fedac
0x2ff0de movs r0, #1
0x2ff0e0 movs r1, #0xa
0x2ff0e2 movs r2, #0
0x2ff0e4 ldr r3, [pc, #0x50]
0x2ff0e6 str r4, [sp]
0x2ff0e8 blx #0xdfea8
0x2ff0ec bl #0x2fee04
0x2ff0f0 mov r4, r0
0x2ff0f2 cbz r0, #0x2ff10e
0x2ff0f4 movs r0, #1
0x2ff0f6 movs r1, #0x29
0x2ff0f8 mov r2, r4
0x2ff0fa movs r3, #0
0x2ff0fc bl #0x2fedac
0x2ff100 movs r0, #1
0x2ff102 movs r1, #0xa
0x2ff104 movs r2, #0
0x2ff106 ldr r3, [pc, #0x34]
0x2ff108 str r4, [sp]
0x2ff10a blx #0xdfea8
0x2ff10e bl #0x2fed8c
0x2ff112 mov r4, r0
0x2ff114 cbz r0, #0x2ff130
0x2ff116 movs r0, #1
0x2ff118 movs r1, #0x30
0x2ff11a mov r2, r4
0x2ff11c movs r3, #0
0x2ff11e bl #0x2fedac
0x2ff122 movs r0, #1
0x2ff124 movs r1, #0xa
0x2ff126 movs r2, #0
0x2ff128 ldr r3, [pc, #0x14]
0x2ff12a str r4, [sp]
0x2ff12c blx #0xdfea8
0x2ff130 add.w r7, r7, #4
0x2ff134 mov sp, r7
0x2ff136 pop {r4, r7, pc}
```
### callee_0x328fc8
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x328fce', 'ldr', 'r1, [pc, #8]'], 'literal': {'address': '0x328fd8', 'value': '0x328f9d', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x328f9c', 'value': '0x22014b08', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x328fa0', 'value': '0xaf00b580', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x328fa4', 'value': '0x49076818', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x328fa8', 'value': '0xfbf8f3ff', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x328fac', 'value': '0x2102b938', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x328fb0', 'value': '0xf0314804', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x328fb4', 'value': '0xe8bdfb09', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x328fb8', 'value': '0xf0314080', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0xdf2dc', 'outside bound']]
```asm
0x328fc8 push {r7, lr}
0x328fca movs r0, #0
0x328fcc add r7, sp, #0
0x328fce ldr r1, [pc, #8]
0x328fd0 pop.w {r7, lr}
0x328fd4 b.w #0xdf2dc
```
### callee_0x32bf6c
- Calls: [{'site': '0x32bf78', 'target': '0x329ce8', 'plt': None, 'kind': 'bl'}, {'site': '0x32bf82', 'target': '0xdf4b8', 'plt': {'slot': '0xefb540', 'symbol': '_Znwj'}, 'kind': 'blx'}, {'site': '0x32bf8a', 'target': '0x32be18', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x32bf8e', 'str', 'r4, [r5]']]
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x32bf72', 'ldr', 'r5, [pc, #0x30]'], 'literal': {'address': '0x32bfa4', 'value': '0xf78bc8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x329ce8', 'outside bound']]
```asm
0x32bf6c push.w {r4, r5, r6, r7, r8, lr}
0x32bf70 mov r6, r0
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
### callee_0x32ee28
- Calls: [{'site': '0x32ee38', 'target': '0xe00c8', 'plt': {'slot': '0xefb920', 'symbol': 'osal_reg_sync_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x32ee48', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x32ee3e', 'str', 'r0, [sp]']]
- Selector 8 immediates: [['0x32ee2a', 'sub', 'sp, #8'], ['0x32ee30', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x32ee2c', 'ldr', 'r3, [pc, #0x20]'], 'literal': {'address': '0x32ee50', 'value': '0xf0c120', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c120', 'value': '0x870134', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c124', 'value': '0xa00210', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c128', 'value': '0xa00420', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c12c', 'value': '0xa00214', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c130', 'value': '0xa00212', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c134', 'value': '0x87020d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c138', 'value': '0x10804f4', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c13c', 'value': '0xa00215', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x32ee2e', 'ldr', 'r1, [pc, #0x24]'], 'literal': {'address': '0x32ee54', 'value': '0xf78bcc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x32ee32', 'ldr', 'r2, [pc, #0x24]'], 'literal': {'address': '0x32ee58', 'value': '0x32ebed', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x32ebec', 'value': '0xb083b5f0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32ebf0', 'value': '0xaf024602', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32ebf4', 'value': '0xf0002800', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32ebf8', 'value': '0x680680a5', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32ebfc', 'value': '0xf0002e00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32ec00', 'value': '0x4630809c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32ec04', 'value': '0xe960f5b5', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32ec08', 'value': '0x42984b67', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x32ee46', 'ldr', 'r3, [pc, #0x14]'], 'literal': {'address': '0x32ee5c', 'value': '0xba78fd', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba78fc', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7900', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7904', 'value': '0x205d4244', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7908', 'value': '0x74696e69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba790c', 'value': '0x696c6169', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7910', 'value': '0x6520657a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7914', 'value': '0x726f7272', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7918', 'value': '0x655f6c20', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x32ee4e', 'pop']]
```asm
0x32ee28 push {r7, lr}
0x32ee2a sub sp, #8
0x32ee2c ldr r3, [pc, #0x20]
0x32ee2e ldr r1, [pc, #0x24]
0x32ee30 add r7, sp, #8
0x32ee32 ldr r2, [pc, #0x24]
0x32ee34 ldr r0, [r3]
0x32ee36 movs r3, #0
0x32ee38 blx #0xe00c8
0x32ee3c cbz r0, #0x32ee4c
0x32ee3e str r0, [sp]
0x32ee40 movs r1, #0xa
0x32ee42 movs r0, #1
0x32ee44 movs r2, #0
0x32ee46 ldr r3, [pc, #0x14]
0x32ee48 blx #0xdfea8
0x32ee4c mov sp, r7
0x32ee4e pop {r7, pc}
```
### callee_0x2f8230
- Calls: [{'site': '0x2f823e', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x2f824c', 'target': '0xe043c', 'plt': {'slot': '0xefba38', 'symbol': 'osal_reg_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x2f825c', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x2f8260', 'target': '0x2f8164', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x2f8252', 'str', 'r0, [sp]']]
- Selector 8 immediates: [['0x2f8232', 'sub', 'sp, #8'], ['0x2f823c', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x2f823a', 'ldr', 'r3, [pc, #0x3c]'], 'literal': {'address': '0x2f8278', 'value': '0xb99b4a', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xb99b4a', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b4e', 'value': '0x435f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b52', 'value': '0x205d4345', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b56', 'value': '0x74696e69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b5a', 'value': '0x696c6169', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b5e', 'value': '0x6920657a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b62', 'value': '0x575b006e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b66', 'value': '0x52505052', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x2f8242', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x2f827c', 'value': '0xf0c008', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c008', 'value': '0x87018a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c00c', 'value': '0x1428403', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c010', 'value': '0x878404', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c014', 'value': '0xffffffff', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c018', 'value': '0xa', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c01c', 'value': '0x9', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c020', 'value': '0x10', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c024', 'value': '0x8', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x2f8244', 'ldr', 'r1, [pc, #0x38]'], 'literal': {'address': '0x2f8280', 'value': '0xf77ea0', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x2f8246', 'ldr', 'r2, [pc, #0x3c]'], 'literal': {'address': '0x2f8284', 'value': '0x2f7a55', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x2f7a54', 'value': '0x41f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2f7a58', 'value': '0x4604b082', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2f7a5c', 'value': '0xaf022003', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2f7a60', 'value': '0x2200210a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2f7a64', 'value': '0xf5e84b5b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2f7a68', 'value': '0x2c00ea20', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2f7a6c', 'value': '0x809af000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2f7a70', 'value': '0xf2488863', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x2f825a', 'ldr', 'r3, [pc, #0x2c]'], 'literal': {'address': '0x2f8288', 'value': '0xb99647', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xb99646', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9964a', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9964e', 'value': '0x5d434543', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99652', 'value': '0x696e6920', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99656', 'value': '0x6c616974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9965a', 'value': '0x28657a69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9965e', 'value': '0x72652029', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99662', 'value': '0x3a726f72', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x2f826a', 'ldr', 'r3, [pc, #0x20]'], 'literal': {'address': '0x2f828c', 'value': '0xb99b64', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xb99b64', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b68', 'value': '0x435f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b6c', 'value': '0x205d4345', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b70', 'value': '0x74696e69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b74', 'value': '0x696c6169', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b78', 'value': '0x6f20657a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b7c', 'value': '0x7475', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb99b80', 'value': '0x8', 'relocation_symbol': '_ZTVN10__cxxabiv117__class_type_infoE', 'has_relocation': True}]}]
- Stops: [['0xdfea4', 'outside bound']]
```asm
0x2f8230 push {r7, lr}
0x2f8232 sub sp, #8
0x2f8234 movs r0, #4
0x2f8236 movs r1, #0xa
0x2f8238 movs r2, #0
0x2f823a ldr r3, [pc, #0x3c]
0x2f823c add r7, sp, #8
0x2f823e blx #0xdfea8
0x2f8242 ldr r3, [pc, #0x38]
0x2f8244 ldr r1, [pc, #0x38]
0x2f8246 ldr r2, [pc, #0x3c]
0x2f8248 ldr r0, [r3]
0x2f824a movs r3, #0
0x2f824c blx #0xe043c
0x2f8250 cbz r0, #0x2f8260
0x2f8252 str r0, [sp]
0x2f8254 movs r1, #0xa
0x2f8256 movs r0, #1
0x2f8258 movs r2, #0
0x2f825a ldr r3, [pc, #0x2c]
0x2f825c blx #0xdfea8
0x2f8260 bl #0x2f8164
0x2f8264 movs r0, #4
0x2f8266 movs r1, #0xa
0x2f8268 movs r2, #0
0x2f826a ldr r3, [pc, #0x20]
0x2f826c mov sp, r7
0x2f826e pop.w {r7, lr}
0x2f8272 b.w #0xdfea4
```
### callee_0x32f688
- Calls: [{'site': '0x32f698', 'target': '0xe00c8', 'plt': {'slot': '0xefb920', 'symbol': 'osal_reg_sync_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x32f6aa', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x32f6b4', 'target': '0x32f4f4', 'plt': None, 'kind': 'bl'}, {'site': '0x32f6c2', 'target': '0xe00c8', 'plt': {'slot': '0xefb920', 'symbol': 'osal_reg_sync_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x32f6d4', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x32f6a0', 'str', 'r0, [sp]'], ['0x32f6ca', 'str', 'r0, [sp]']]
- Selector 8 immediates: [['0x32f690', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x32f68c', 'ldr', 'r3, [pc, #0x64]'], 'literal': {'address': '0x32f6f4', 'value': '0xf0c124', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c124', 'value': '0xa00210', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c128', 'value': '0xa00420', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c12c', 'value': '0xa00214', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c130', 'value': '0xa00212', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c134', 'value': '0x87020d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c138', 'value': '0x10804f4', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c13c', 'value': '0xa00215', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c140', 'value': '0x870426', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x32f68e', 'ldr', 'r1, [pc, #0x68]'], 'literal': {'address': '0x32f6f8', 'value': '0xf78bd4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x32f692', 'ldr', 'r2, [pc, #0x68]'], 'literal': {'address': '0x32f6fc', 'value': '0x32f525', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x32f524', 'value': '0x41f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f528', 'value': '0xaf004604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f52c', 'value': '0x6803b318', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f530', 'value': '0x203f242', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f534', 'value': '0xd01c4293', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f538', 'value': '0x3a02dc08', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f53c', 'value': '0xd0144293', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f540', 'value': '0xf5b3dc15', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x32f6a8', 'ldr', 'r3, [pc, #0x54]'], 'literal': {'address': '0x32f700', 'value': '0xba7a8f', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba7a8e', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7a92', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7a96', 'value': '0x5d4f4547', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7a9a', 'value': '0x53504720', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7a9e', 'value': '0x746f4e20', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7aa2', 'value': '0x20796669', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7aa6', 'value': '0x5f67736d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7aaa', 'value': '0x75657571', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x32f6b8', 'ldr', 'r3, [pc, #0x48]'], 'literal': {'address': '0x32f704', 'value': '0xf0c144', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c144', 'value': '0xa00211', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c148', 'value': '0xa00213', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c14c', 'value': '0x1001', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c150', 'value': '0x9', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c154', 'value': '0x2c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c158', 'value': '0x1002', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c15c', 'value': '0x9', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c160', 'value': '0x2c', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x32f6ba', 'ldr', 'r1, [pc, #0x4c]'], 'literal': {'address': '0x32f708', 'value': '0xf78bd8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x32f6bc', 'ldr', 'r2, [pc, #0x3c]'], 'literal': {'address': '0x32f6fc', 'value': '0x32f525', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x32f524', 'value': '0x41f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f528', 'value': '0xaf004604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f52c', 'value': '0x6803b318', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f530', 'value': '0x203f242', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f534', 'value': '0xd01c4293', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f538', 'value': '0x3a02dc08', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f53c', 'value': '0xd0144293', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32f540', 'value': '0xf5b3dc15', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x32f6d2', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x32f70c', 'value': '0xba7ac3', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba7ac2', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7ac6', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7aca', 'value': '0x5d4f4547', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7ace', 'value': '0x504d4320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7ad2', 'value': '0x6f4e2053', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7ad6', 'value': '0x79666974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7ada', 'value': '0x67736d20', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7ade', 'value': '0x6575715f', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x32f4f4', 'outside bound'], ['0x32f6f2', 'pop']]
```asm
0x32f688 push {r4, r7, lr}
0x32f68a sub sp, #0xc
0x32f68c ldr r3, [pc, #0x64]
0x32f68e ldr r1, [pc, #0x68]
0x32f690 add r7, sp, #8
0x32f692 ldr r2, [pc, #0x68]
0x32f694 ldr r0, [r3]
0x32f696 movs r3, #0
0x32f698 blx #0xe00c8
0x32f69c mov r4, r0
0x32f69e cbz r0, #0x32f6b8
0x32f6a0 str r0, [sp]
0x32f6a2 movs r1, #0xa
0x32f6a4 movs r0, #1
0x32f6a6 movs r2, #0
0x32f6a8 ldr r3, [pc, #0x54]
0x32f6aa blx #0xdfea8
0x32f6ae movs r0, #1
0x32f6b0 movs r1, #0x28
0x32f6b2 mov r2, r4
0x32f6b4 bl #0x32f4f4
0x32f6b8 ldr r3, [pc, #0x48]
0x32f6ba ldr r1, [pc, #0x4c]
0x32f6bc ldr r2, [pc, #0x3c]
0x32f6be ldr r0, [r3]
0x32f6c0 movs r3, #0
0x32f6c2 blx #0xe00c8
0x32f6c6 mov r4, r0
0x32f6c8 cbz r0, #0x32f6ec
0x32f6ca str r0, [sp]
0x32f6cc movs r1, #0xa
0x32f6ce movs r0, #1
0x32f6d0 movs r2, #0
0x32f6d2 ldr r3, [pc, #0x38]
0x32f6d4 blx #0xdfea8
0x32f6d8 movs r0, #1
0x32f6da movs r1, #0x2e
0x32f6dc mov r2, r4
0x32f6de add.w r7, r7, #4
0x32f6e2 mov sp, r7
0x32f6e4 pop.w {r4, r7, lr}
0x32f6e8 b.w #0x32f4f4
0x32f6ec add.w r7, r7, #4
0x32f6f0 mov sp, r7
0x32f6f2 pop {r4, r7, pc}
```
### callee_0x311430
- Calls: [{'site': '0x311442', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x311446', 'target': '0x311344', 'plt': None, 'kind': 'bl'}, {'site': '0x31144a', 'target': '0x31129c', 'plt': None, 'kind': 'bl'}, {'site': '0x311458', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x311440', 'str', 'r4, [sp]'], ['0x311456', 'str', 'r4, [sp]']]
- Selector 8 immediates: [['0x31143c', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x311434', 'ldr', 'r4, [pc, #0x2c]'], 'literal': {'address': '0x311464', 'value': '0xba0253', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba0252', 'value': '0x696e6900', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0256', 'value': '0x6c616974', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba025a', 'value': '0x657a69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba025e', 'value': '0x53746567', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0262', 'value': '0x64657661', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0266', 'value': '0x754e7041', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba026a', 'value': '0x6572006d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba026e', 'value': '0x64616f6c', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x31143a', 'ldr', 'r3, [pc, #0x2c]'], 'literal': {'address': '0x311468', 'value': '0xba0442', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba0442', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0446', 'value': '0x4e5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba044a', 'value': '0x535f5445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba044e', 'value': '0x205d4356', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0452', 'value': '0x69207325', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0456', 'value': '0x575b006e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba045a', 'value': '0x52505052', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba045e', 'value': '0x54454e5f', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x311454', 'ldr', 'r3, [pc, #0x14]'], 'literal': {'address': '0x31146c', 'value': '0xba04d3', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba04d2', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba04d6', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba04da', 'value': '0x5f54454e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba04de', 'value': '0x5d435653', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba04e2', 'value': '0x20732520', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba04e6', 'value': '0x74756f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba04ea', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba04ee', 'value': '0x4e5f5250', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x311462', 'pop']]
```asm
0x311430 push {r4, r7, lr}
0x311432 sub sp, #0xc
0x311434 ldr r4, [pc, #0x2c]
0x311436 movs r1, #0xa
0x311438 movs r2, #0
0x31143a ldr r3, [pc, #0x2c]
0x31143c add r7, sp, #8
0x31143e movs r0, #4
0x311440 str r4, [sp]
0x311442 blx #0xdfea8
0x311446 bl #0x311344
0x31144a bl #0x31129c
0x31144e movs r0, #4
0x311450 movs r1, #0xa
0x311452 movs r2, #0
0x311454 ldr r3, [pc, #0x14]
0x311456 str r4, [sp]
0x311458 blx #0xdfea8
0x31145c add.w r7, r7, #4
0x311460 mov sp, r7
0x311462 pop {r4, r7, pc}
```
### callee_0x2f3c94
- Calls: [{'site': '0x2f3cac', 'target': '0x32270c', 'plt': None, 'kind': 'bl'}, {'site': '0x2f3cbc', 'target': '0xdf4b8', 'plt': {'slot': '0xefb540', 'symbol': '_Znwj'}, 'kind': 'blx'}, {'site': '0x2f3cca', 'target': '0x2f3b60', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x2f3cc6', 'str', 'r6, [sp]'], ['0x2f3cce', 'str.w', 'r4, [sl]']]
- Selector 8 immediates: [['0x2f3c9a', 'sub', 'sp, #8'], ['0x2f3ca0', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x2f3cb0', 'ldr', 'r3, [pc, #0x3c]'], 'literal': {'address': '0x2f3cf0', 'value': '0xf77e9c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x328140', 'outside bound'], ['0x2f3cea', 'pop.w']]
```asm
0x2f3c94 push.w {r4, r5, r6, r7, r8, sb, sl, lr}
0x2f3c98 mov r8, r1
0x2f3c9a sub sp, #8
0x2f3c9c movs r1, #0
0x2f3c9e mov r5, r0
0x2f3ca0 add r7, sp, #8
0x2f3ca2 mov sb, r2
0x2f3ca4 mov r6, r3
0x2f3ca6 mov r2, r1
0x2f3ca8 mov r3, r1
0x2f3caa movs r0, #2
0x2f3cac bl #0x32270c
0x2f3cb0 ldr r3, [pc, #0x3c]
0x2f3cb2 mov sl, r3
0x2f3cb4 ldr r2, [r3]
0x2f3cb6 cbnz r2, #0x2f3ce8
0x2f3cb8 movw r0, #0x59c
0x2f3cbc blx #0xdf4b8
0x2f3cc0 mov r1, r5
0x2f3cc2 mov r2, r8
0x2f3cc4 mov r3, sb
0x2f3cc6 str r6, [sp]
0x2f3cc8 mov r4, r0
0x2f3cca bl #0x2f3b60
0x2f3cce str.w r4, [sl]
0x2f3cd2 mov r0, r4
0x2f3cd4 mov sp, r7
0x2f3cd6 pop.w {r4, r5, r6, r7, r8, sb, sl, lr}
0x2f3cda b.w #0x328140
0x2f3ce8 mov sp, r7
0x2f3cea pop.w {r4, r5, r6, r7, r8, sb, sl, pc}
```
### callee_0x319bc8
- Calls: [{'site': '0x319be2', 'target': '0x31912a', 'plt': None, 'kind': 'bl'}, {'site': '0x319bf0', 'target': '0xdf4b8', 'plt': {'slot': '0xefb540', 'symbol': '_Znwj'}, 'kind': 'blx'}, {'site': '0x319bfc', 'target': '0x319b04', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x319bde', 'str', 'r0, [sp]'], ['0x319be0', 'str', 'r0, [sp, #4]'], ['0x319c00', 'str.w', 'r4, [sb]']]
- Selector 8 immediates: [['0x319bd4', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x319be6', 'ldr', 'r3, [pc, #0x40]'], 'literal': {'address': '0x319c28', 'value': '0xf78704', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x321f90', 'outside bound'], ['0x319c24', 'pop.w']]
```asm
0x319bc8 push.w {r4, r5, r6, r7, r8, sb, lr}
0x319bcc mov r6, r0
0x319bce sub sp, #0xc
0x319bd0 movs r0, #0
0x319bd2 mov r3, r0
0x319bd4 add r7, sp, #8
0x319bd6 mov r5, r1
0x319bd8 mov r8, r2
0x319bda movs r1, #0x1d
0x319bdc mov r2, r0
0x319bde str r0, [sp]
0x319be0 str r0, [sp, #4]
0x319be2 bl #0x31912a
0x319be6 ldr r3, [pc, #0x40]
0x319be8 mov sb, r3
0x319bea ldr r2, [r3]
0x319bec cbnz r2, #0x319c1e
0x319bee movs r0, #0x5c
0x319bf0 blx #0xdf4b8
0x319bf4 mov r1, r6
0x319bf6 mov r2, r5
0x319bf8 mov r3, r8
0x319bfa mov r4, r0
0x319bfc bl #0x319b04
0x319c00 str.w r4, [sb]
0x319c04 mov r0, r4
0x319c06 add.w r7, r7, #4
0x319c0a mov sp, r7
0x319c0c pop.w {r4, r5, r6, r7, r8, sb, lr}
0x319c10 b.w #0x321f90
0x319c1e add.w r7, r7, #4
0x319c22 mov sp, r7
0x319c24 pop.w {r4, r5, r6, r7, r8, sb, pc}
```
### callee_0x2f98f4
- Calls: [{'site': '0x2f98fa', 'target': '0x2f95c6', 'plt': None, 'kind': 'bl'}, {'site': '0x2f9900', 'target': '0x2f95c6', 'plt': None, 'kind': 'bl'}, {'site': '0x2f9904', 'target': '0x2f9854', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x2f98f8', 'ldr', 'r0, [pc, #0x14]'], 'literal': {'address': '0x2f9910', 'value': '0xf77ec4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x2f98fe', 'ldr', 'r0, [pc, #0x14]'], 'literal': {'address': '0x2f9914', 'value': '0xf77eac', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x2f97dc', 'outside bound']]
```asm
0x2f98f4 push {r7, lr}
0x2f98f6 add r7, sp, #0
0x2f98f8 ldr r0, [pc, #0x14]
0x2f98fa bl #0x2f95c6
0x2f98fe ldr r0, [pc, #0x14]
0x2f9900 bl #0x2f95c6
0x2f9904 bl #0x2f9854
0x2f9908 pop.w {r7, lr}
0x2f990c b.w #0x2f97dc
```
### callee_0x31f64c
- Calls: [{'site': '0x31f65c', 'target': '0xe043c', 'plt': {'slot': '0xefba38', 'symbol': 'osal_reg_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x31f672', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x31f680', 'target': '0x31f610', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x31f67e', 'str', 'r3, [sp]']]
- Selector 8 immediates: [['0x31f654', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x31f650', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x31f68c', 'value': '0xf0c0f8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c0f8', 'value': '0x8704dd', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0fc', 'value': '0x634f0101', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c100', 'value': '0x644f00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c104', 'value': '0x4f00674f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c108', 'value': '0x63500066', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c10c', 'value': '0x645000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c110', 'value': '0x4f00734f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c114', 'value': '0x76530072', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x31f652', 'ldr', 'r1, [pc, #0x3c]'], 'literal': {'address': '0x31f690', 'value': '0xf78b80', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x31f656', 'ldr', 'r2, [pc, #0x3c]'], 'literal': {'address': '0x31f694', 'value': '0x31f8b1', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x31f8b0', 'value': '0x41f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x31f8b4', 'value': '0x4c76b086', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x31f8b8', 'value': '0xaf044605', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x31f8bc', 'value': '0x210a2004', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x31f8c0', 'value': '0x4b742200', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x31f8c4', 'value': '0xf5c09400', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x31f8c8', 'value': '0x2d00eaf0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x31f8cc', 'value': '0x80d3f000', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x31f664', 'ldr', 'r3, [pc, #0x30]'], 'literal': {'address': '0x31f698', 'value': '0xba2fb6', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba2fb6', 'value': '0x74696e69', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2fba', 'value': '0x696c6169', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2fbe', 'value': '0x5b00657a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2fc2', 'value': '0x50505257', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2fc6', 'value': '0x4f545f52', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2fca', 'value': '0x4f4c4f50', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2fce', 'value': '0x205d5947', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2fd2', 'value': '0x3a3a544c', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x31f670', 'ldr', 'r3, [pc, #0x28]'], 'literal': {'address': '0x31f69c', 'value': '0xba2b3c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba2b3c', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2b40', 'value': '0x445f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2b44', 'value': '0x48545045', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2b48', 'value': '0x5541475f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2b4c', 'value': '0x205d4547', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2b50', 'value': '0x203a7325', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2b54', 'value': '0x6c61734f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba2b58', 'value': '0x20727245', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x31f68a', 'pop']]
```asm
0x31f64c push {r4, r7, lr}
0x31f64e sub sp, #0xc
0x31f650 ldr r3, [pc, #0x38]
0x31f652 ldr r1, [pc, #0x3c]
0x31f654 add r7, sp, #8
0x31f656 ldr r2, [pc, #0x3c]
0x31f658 ldr r0, [r3]
0x31f65a movs r3, #0
0x31f65c blx #0xe043c
0x31f660 mov r4, r0
0x31f662 cbz r0, #0x31f684
0x31f664 ldr r3, [pc, #0x30]
0x31f666 movs r0, #1
0x31f668 movs r1, #0xa
0x31f66a movs r2, #0
0x31f66c stm.w sp, {r3, r4}
0x31f670 ldr r3, [pc, #0x28]
0x31f672 blx #0xdfea8
0x31f676 movs r3, #0
0x31f678 movs r0, #1
0x31f67a movs r1, #0x1b
0x31f67c mov r2, r4
0x31f67e str r3, [sp]
0x31f680 bl #0x31f610
0x31f684 add.w r7, r7, #4
0x31f688 mov sp, r7
0x31f68a pop {r4, r7, pc}
```
### callee_0x3055cc
- Calls: [{'site': '0x3055e2', 'target': '0xe178c', 'plt': {'slot': '0xefc044', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x3055fe', 'target': '0xe1888', 'plt': {'slot': '0xefc094', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x3055e8', 'strb', 'r3, [r7, #0x13]'], ['0x3055f0', 'strb', 'r6, [r7, #0x12]'], ['0x3055f2', 'strh', 'r5, [r7, #0x10]'], ['0x3055f4', 'str', 'r3, [r7, #8]'], ['0x3055fc', 'str', 'r3, [r7, #0xc]']]
- Selector 8 immediates: [['0x3055ec', 'movs', 'r0, #8']]
- Literal candidates: []
- Stops: [['0x305608', 'pop.w']]
```asm
0x3055cc push.w {r4, r5, r6, r7, r8, lr}
0x3055d0 sub sp, #0x18
0x3055d2 add r7, sp, #0
0x3055d4 mov r6, r0
0x3055d6 mov r5, r1
0x3055d8 mov r4, r2
0x3055da movs r1, #0
0x3055dc mov r0, r7
0x3055de movs r2, #0x18
0x3055e0 mov r8, r3
0x3055e2 blx #0xe178c
0x3055e6 movs r3, #0x1a
0x3055e8 strb r3, [r7, #0x13]
0x3055ea ldr r3, [r7, #0x30]
0x3055ec movs r0, #8
0x3055ee mov r1, r7
0x3055f0 strb r6, [r7, #0x12]
0x3055f2 strh r5, [r7, #0x10]
0x3055f4 str r3, [r7, #8]
0x3055f6 ldr r3, [r7, #0x34]
0x3055f8 stm.w r7, {r4, r8}
0x3055fc str r3, [r7, #0xc]
0x3055fe blx #0xe1888
0x305602 add.w r7, r7, #0x18
0x305606 mov sp, r7
0x305608 pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x32a8ba
- Calls: [{'site': '0x32a8c6', 'target': '0xe178c', 'plt': {'slot': '0xefc044', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x32a8d0', 'target': '0x32a8a8', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x32a8ce', 'str', 'r3, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a8d6', 'pop']]
```asm
0x32a8ba push {r3, r4, r7, lr}
0x32a8bc mov r4, r0
0x32a8be add r7, sp, #0
0x32a8c0 movs r1, #0
0x32a8c2 movs r2, #0x10
0x32a8c4 adds r0, #4
0x32a8c6 blx #0xe178c
0x32a8ca movs r3, #0
0x32a8cc mov r0, r4
0x32a8ce str r3, [r4, #0x14]
0x32a8d0 bl #0x32a8a8
0x32a8d4 mov r0, r4
0x32a8d6 pop {r3, r4, r7, pc}
```
### callee_0x32a414
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a41a', 'pop']]
```asm
0x32a414 push {r7, lr}
0x32a416 add r7, sp, #0
0x32a418 ldr r0, [r0, #0xc]
0x32a41a pop {r7, pc}
```
### callee_0x32a41c
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a422', 'pop']]
```asm
0x32a41c push {r7, lr}
0x32a41e add r7, sp, #0
0x32a420 ldr r0, [r0, #8]
0x32a422 pop {r7, pc}
```
### callee_0x32b8f4
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0xe09f0', 'outside bound']]
```asm
0x32b8d8 push {r7, lr}
0x32b8da mov r0, r1
0x32b8dc add r7, sp, #0
0x32b8de pop.w {r7, lr}
0x32b8e2 b.w #0xe09f0
0x32b8e6 push {r7, lr}
0x32b8e8 movs r2, #1
0x32b8ea add r7, sp, #0
0x32b8ec pop.w {r7, lr}
0x32b8f0 b.w #0x32b8d8
0x32b8f4 push {r7, lr}
0x32b8f6 add r7, sp, #0
0x32b8f8 pop.w {r7, lr}
0x32b8fc b.w #0x32b8e6
```
### callee_0x32a4fc
- Calls: []
- Stores: [['0x32a500', 'str', 'r1, [r0]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a502', 'pop']]
```asm
0x32a4fc push {r7, lr}
0x32a4fe add r7, sp, #0
0x32a500 str r1, [r0]
0x32a502 pop {r7, pc}
```
### callee_0x32acf6
- Calls: [{'site': '0x32acfc', 'target': '0x32acee', 'plt': None, 'kind': 'bl'}, {'site': '0x32ad04', 'target': '0x32a6ce', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: [['0x32acf8', 'sub', 'sp, #8'], ['0x32ad08', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x32ad0e', 'pop']]
```asm
0x32acf6 push {r7, lr}
0x32acf8 sub sp, #8
0x32acfa add r7, sp, #0
0x32acfc bl #0x32acee
0x32ad00 mov r1, r0
0x32ad02 adds r0, r7, #4
0x32ad04 bl #0x32a6ce
0x32ad08 add.w r7, r7, #8
0x32ad0c mov sp, r7
0x32ad0e pop {r7, pc}
```
### callee_0x32accc
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32acd2', 'pop']]
```asm
0x32accc push {r7, lr}
0x32acce adds r0, #0x10
0x32acd0 add r7, sp, #0
0x32acd2 pop {r7, pc}
```
### callee_0x32a6ce
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a6d4', 'pop']]
```asm
0x32a6ce push {r7, lr}
0x32a6d0 mov r0, r1
0x32a6d2 add r7, sp, #0
0x32a6d4 pop {r7, pc}
```
### callee_0x329c1a
- Calls: [{'site': '0x329c40', 'target': '0xe3dc4', 'plt': {'slot': '0xefcc68', 'symbol': 'memcpy'}, 'kind': 'blx'}]
- Stores: [['0x329c24', 'str', 'r2, [r7, #4]'], ['0x329c28', 'strb', 'r2, [r7]'], ['0x329c2c', 'strb', 'r2, [r7, #1]'], ['0x329c32', 'strb', 'r2, [r7, #2]'], ['0x329c36', 'strb', 'r2, [r7, #3]'], ['0x329c3a', 'strb', 'r2, [r7, #4]'], ['0x329c3e', 'strb', 'r3, [r7, #5]']]
- Selector 8 immediates: [['0x329c1c', 'sub', 'sp, #8'], ['0x329c38', 'asrs', 'r2, r3, #8'], ['0x329c44', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x329c4a', 'pop']]
```asm
0x329c1a push {r7, lr}
0x329c1c sub sp, #8
0x329c1e add r7, sp, #0
0x329c20 movs r2, #0
0x329c22 mov r1, r7
0x329c24 str r2, [r7, #4]
0x329c26 ldrb r2, [r0, #5]
0x329c28 strb r2, [r7]
0x329c2a ldrb r2, [r0, #4]
0x329c2c strb r2, [r7, #1]
0x329c2e ldr r3, [r0]
0x329c30 asrs r2, r3, #0x18
0x329c32 strb r2, [r7, #2]
0x329c34 asrs r2, r3, #0x10
0x329c36 strb r2, [r7, #3]
0x329c38 asrs r2, r3, #8
0x329c3a strb r2, [r7, #4]
0x329c3c movs r2, #6
0x329c3e strb r3, [r7, #5]
0x329c40 blx #0xe3dc4
0x329c44 add.w r7, r7, #8
0x329c48 mov sp, r7
0x329c4a pop {r7, pc}
```
### callee_0x329360
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x329364', 'ldr', 'r0, [pc, #0xc]'], 'literal': {'address': '0x329374', 'value': '0x904142', 'relocation_symbol': None, 'has_relocation': False}, 'pointed_words': [{'address': '0x904142', 'value': '0x8287f000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x904146', 'value': '0x4293322d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x90414a', 'value': '0x83f7f040', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x90414e', 'value': '0xf649e24d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x904152', 'value': '0x42931263', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x904156', 'value': '0x829bf000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x90415a', 'value': '0x3a2bdc08', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x90415e', 'value': '0xf0004293', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x329366', 'ldr', 'r1, [pc, #0x10]'], 'literal': {'address': '0x329378', 'value': '0xf78bc4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x329368', 'ldr', 'r2, [pc, #0x10]'], 'literal': {'address': '0x32937c', 'value': '0x329309', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x329308', 'value': '0xaf00b5b0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32930c', 'value': '0x47884604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x329310', 'value': '0x46214802', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x329314', 'value': '0x40b0e8bd', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x329318', 'value': '0xb920f5bc', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32931c', 'value': '0x904142', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x329320', 'value': '0x41f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x329324', 'value': '0xaf00b086', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x32936a', 'ldr', 'r3, [pc, #0x14]'], 'literal': {'address': '0x329380', 'value': '0x329411', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x329410', 'value': '0x4ff0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x329414', 'value': '0x4605b093', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x329418', 'value': '0x2800af02', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32941c', 'value': '0x80b9f000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x329420', 'value': '0x21024861', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x329424', 'value': '0xf8d0f031', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x329428', 'value': '0x28004604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x32942c', 'value': '0x80acf000', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0xe0438', 'outside bound']]
```asm
0x329360 push {r7, lr}
0x329362 add r7, sp, #0
0x329364 ldr r0, [pc, #0xc]
0x329366 ldr r1, [pc, #0x10]
0x329368 ldr r2, [pc, #0x10]
0x32936a ldr r3, [pc, #0x14]
0x32936c pop.w {r7, lr}
0x329370 b.w #0xe0438
```
### callee_0x329320
- Calls: [{'site': '0x329336', 'target': '0xe178c', 'plt': {'slot': '0xefc044', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x329352', 'target': '0xe1888', 'plt': {'slot': '0xefc094', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x32933c', 'strb', 'r3, [r7, #0x13]'], ['0x329344', 'strb', 'r6, [r7, #0x12]'], ['0x329346', 'strh', 'r5, [r7, #0x10]'], ['0x329348', 'str', 'r3, [r7, #8]'], ['0x329350', 'str', 'r3, [r7, #0xc]']]
- Selector 8 immediates: [['0x329340', 'movs', 'r0, #8']]
- Literal candidates: []
- Stops: [['0x32935c', 'pop.w']]
```asm
0x329320 push.w {r4, r5, r6, r7, r8, lr}
0x329324 sub sp, #0x18
0x329326 add r7, sp, #0
0x329328 mov r6, r0
0x32932a mov r5, r1
0x32932c mov r4, r2
0x32932e movs r1, #0
0x329330 mov r0, r7
0x329332 movs r2, #0x18
0x329334 mov r8, r3
0x329336 blx #0xe178c
0x32933a movs r3, #7
0x32933c strb r3, [r7, #0x13]
0x32933e ldr r3, [r7, #0x30]
0x329340 movs r0, #8
0x329342 mov r1, r7
0x329344 strb r6, [r7, #0x12]
0x329346 strh r5, [r7, #0x10]
0x329348 str r3, [r7, #8]
0x32934a ldr r3, [r7, #0x34]
0x32934c stm.w r7, {r4, r8}
0x329350 str r3, [r7, #0xc]
0x329352 blx #0xe1888
0x329356 add.w r7, r7, #0x18
0x32935a mov sp, r7
0x32935c pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x313180
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x313146', 'outside bound']]
```asm
0x313180 push {r7, lr}
0x313182 add r7, sp, #0
0x313184 pop.w {r7, lr}
0x313188 b.w #0x313146
```
### callee_0x311d16
- Calls: [{'site': '0x311d2c', 'target': '0xe178c', 'plt': {'slot': '0xefc044', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x311d42', 'target': '0xe1888', 'plt': {'slot': '0xefc094', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x311d36', 'strb', 'r6, [r7, #0x12]'], ['0x311d38', 'strb', 'r0, [r7, #0x13]'], ['0x311d3a', 'strh', 'r5, [r7, #0x10]'], ['0x311d40', 'str', 'r3, [r7, #8]']]
- Selector 8 immediates: [['0x311d32', 'movs', 'r0, #8']]
- Literal candidates: []
- Stops: [['0x311d4c', 'pop.w']]
```asm
0x311d16 push.w {r4, r5, r6, r7, r8, lr}
0x311d1a sub sp, #0x18
0x311d1c add r7, sp, #0
0x311d1e mov r6, r0
0x311d20 mov r5, r1
0x311d22 mov r4, r2
0x311d24 movs r1, #0
0x311d26 mov r0, r7
0x311d28 movs r2, #0x18
0x311d2a mov r8, r3
0x311d2c blx #0xe178c
0x311d30 ldr r3, [r7, #0x30]
0x311d32 movs r0, #8
0x311d34 mov r1, r7
0x311d36 strb r6, [r7, #0x12]
0x311d38 strb r0, [r7, #0x13]
0x311d3a strh r5, [r7, #0x10]
0x311d3c stm.w r7, {r4, r8}
0x311d40 str r3, [r7, #8]
0x311d42 blx #0xe1888
0x311d46 add.w r7, r7, #0x18
0x311d4a mov sp, r7
0x311d4c pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x3133f4
- Calls: [{'site': '0x31340e', 'target': '0x3121b0', 'plt': None, 'kind': 'bl'}, {'site': '0x31341a', 'target': '0x2ec1a4', 'plt': None, 'kind': 'bl'}, {'site': '0x313446', 'target': '0x39e894', 'plt': None, 'kind': 'bl'}, {'site': '0x31354c', 'indirect': 'r3'}, {'site': '0x31345e', 'target': '0x313084', 'plt': None, 'kind': 'bl'}, {'site': '0x31346c', 'target': '0xdf4b8', 'plt': {'slot': '0xefb540', 'symbol': '_Znwj'}, 'kind': 'blx'}, {'site': '0x313472', 'target': '0x311d6a', 'plt': None, 'kind': 'bl'}, {'site': '0x31347c', 'target': '0x3123ba', 'plt': None, 'kind': 'bl'}, {'site': '0x31348e', 'target': '0x312368', 'plt': None, 'kind': 'bl'}, {'site': '0x31349a', 'target': '0x312376', 'plt': None, 'kind': 'bl'}, {'site': '0x3134a8', 'target': '0x3133e4', 'plt': None, 'kind': 'bl'}, {'site': '0x3134ae', 'target': '0x3123ba', 'plt': None, 'kind': 'bl'}, {'site': '0x3134c2', 'target': '0x311d16', 'plt': None, 'kind': 'bl'}, {'site': '0x3134d2', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x3134d8', 'target': '0xe09f4', 'plt': {'slot': '0xefbc08', 'symbol': '_ZdlPv'}, 'kind': 'blx'}, {'site': '0x3134e8', 'target': '0x311d16', 'plt': None, 'kind': 'bl'}, {'site': '0x3134f4', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x313516', 'target': '0x311d16', 'plt': None, 'kind': 'bl'}, {'site': '0x313526', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x313536', 'target': '0x311d16', 'plt': None, 'kind': 'bl'}, {'site': '0x313542', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x31355a', 'target': '0x311d16', 'plt': None, 'kind': 'bl'}, {'site': '0x313566', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x313402', 'str', 'r3, [r7, #0x2c]'], ['0x313404', 'str', 'r3, [r7, #0x20]'], ['0x313406', 'str', 'r3, [r7, #0x24]'], ['0x313440', 'str', 'r3, [r7, #0x20]'], ['0x313444', 'str', 'r3, [r7, #0x24]'], ['0x313454', 'str', 'r2, [r7, #4]'], ['0x31345c', 'str', 'r0, [r7, #0x28]'], ['0x313468', 'str', 'r0, [r7, #0x2c]'], ['0x313476', 'str', 'r6, [r7, #0x2c]'], ['0x3134be', 'str.w', 'r8, [sp]'], ['0x3134ce', 'str', 'r3, [sp]'], ['0x3134e6', 'str', 'r6, [sp]'], ['0x313500', 'str', 'r3, [r7, #4]'], ['0x313514', 'str', 'r6, [sp]'], ['0x313522', 'str', 'r3, [sp]'], ['0x31352c', 'str', 'r0, [sp]'], ['0x313550', 'str', 'r0, [sp]']]
- Selector 8 immediates: [['0x313400', 'add', 'r7, sp, #8'], ['0x31349e', 'add.w', 'r0, r7, #8']]
- Literal candidates: [{'instruction': ['0x313408', 'ldr', 'r3, [pc, #0x178]'], 'literal': {'address': '0x313584', 'value': '0xba1480', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba1480', 'value': '0x0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1484', 'value': '0x4', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1488', 'value': '0x8', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba148c', 'value': '0x5', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1490', 'value': '0x3', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1494', 'value': '0x1', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1498', 'value': '0x2', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba149c', 'value': '0x6', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x313436', 'ldr', 'r3, [pc, #0x150]'], 'literal': {'address': '0x313588', 'value': '0xba06f8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba06f8', 'value': '0x0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba06fc', 'value': '0x1', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0700', 'value': '0x2', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0704', 'value': '0x3', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0708', 'value': '0x4', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba070c', 'value': '0x5', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0710', 'value': '0x6', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0714', 'value': '0x8', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x31347a', 'ldr', 'r0, [pc, #0x110]'], 'literal': {'address': '0x31358c', 'value': '0xf77f1c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x3134a2', 'ldr', 'r1, [pc, #0xe8]'], 'literal': {'address': '0x31358c', 'value': '0xf77f1c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x3134ac', 'ldr', 'r0, [pc, #0xdc]'], 'literal': {'address': '0x31358c', 'value': '0xf77f1c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x3134d0', 'ldr', 'r3, [pc, #0xbc]'], 'literal': {'address': '0x313590', 'value': '0xba12d3', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba12d2', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba12d6', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba12da', 'value': '0x4944454d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba12de', 'value': '0x4f435f41', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba12e2', 'value': '0x4749464e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba12e6', 'value': '0x7263205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba12ea', 'value': '0x65746165', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba12ee', 'value': '0x6964654d', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x3134f2', 'ldr', 'r3, [pc, #0xa0]'], 'literal': {'address': '0x313594', 'value': '0xba130c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba130c', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1310', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1314', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1318', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba131c', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1320', 'value': '0x65726320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1324', 'value': '0x4d657461', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1328', 'value': '0x61696465', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x313524', 'ldr', 'r3, [pc, #0x70]'], 'literal': {'address': '0x313598', 'value': '0xba1344', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba1344', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1348', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba134c', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1350', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1354', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1358', 'value': '0x65726320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba135c', 'value': '0x4d657461', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1360', 'value': '0x61696465', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x313540', 'ldr', 'r3, [pc, #0x58]'], 'literal': {'address': '0x31359c', 'value': '0xba138c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba138c', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1390', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1394', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba1398', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba139c', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba13a0', 'value': '0x65726320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba13a4', 'value': '0x4d657461', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba13a8', 'value': '0x61696465', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x313564', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x3135a0', 'value': '0xba13c4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba13c4', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba13c8', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba13cc', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba13d0', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba13d4', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba13d8', 'value': '0x65726320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba13dc', 'value': '0x4d657461', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba13e0', 'value': '0x61696465', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x313580', 'pop.w']]
```asm
0x3133f4 push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x3133f8 movs r3, #0
0x3133fa sub sp, #0x3c
0x3133fc mov sb, r3
0x3133fe mov fp, r3
0x313400 add r7, sp, #8
0x313402 str r3, [r7, #0x2c]
0x313404 str r3, [r7, #0x20]
0x313406 str r3, [r7, #0x24]
0x313408 ldr r3, [pc, #0x178]
0x31340a ldr.w r0, [r3, sb]
0x31340e bl #0x3121b0
0x313412 mov r5, r0
0x313414 cmp r0, #0
0x313416 beq.w #0x313550
0x31341a bl #0x2ec1a4
0x31341e mov r4, r0
0x313420 cmp r0, #0
0x313422 beq.w #0x31352c
0x313426 ldr r2, [r0, #0x14]
0x313428 cmp r2, #0
0x31342a bne #0x31350c
0x31342c cmp.w fp, #6
0x313430 add.w r1, r7, #0x20
0x313434 itte ls
0x313436 ldr r3, [pc, #0x150]
0x313438 ldr.w r0, [r3, sb]
0x31343c movs r0, #7
0x31343e ldr r3, [r4, #0x18]
0x313440 str r3, [r7, #0x20]
0x313442 ldr r3, [r4, #0x1c]
0x313444 str r3, [r7, #0x24]
0x313446 bl #0x39e894
0x31344a ldr r3, [r4, #0x1c]
0x31344c cmp r3, #0
0x31344e beq #0x313546
0x313450 movs r2, #0
0x313452 mov sl, r4
0x313454 str r2, [r7, #4]
0x313456 b #0x313502
0x313458 ldr.w r0, [sl, #0x20]
0x31345c str r0, [r7, #0x28]
0x31345e bl #0x313084
0x313462 mov r8, r0
0x313464 cmp r0, #0
0x313466 bne #0x3134f8
0x313468 str r0, [r7, #0x2c]
0x31346a movs r0, #0x18
0x31346c blx #0xdf4b8
0x313470 mov r6, r0
0x313472 bl #0x311d6a
0x313476 str r6, [r7, #0x2c]
0x313478 cbz r6, #0x3134de
0x31347a ldr r0, [pc, #0x110]
0x31347c bl #0x3123ba
0x313480 add.w r2, r7, #0x2c
0x313484 add.w r1, r7, #0x28
0x313488 mov r6, r0
0x31348a add.w r0, r7, #0x18
0x31348e bl #0x312368
0x313492 add.w r1, r7, #0x18
0x313496 add.w r0, r7, #0x10
0x31349a bl #0x312376
0x31349e add.w r0, r7, #8
0x3134a2 ldr r1, [pc, #0xe8]
0x3134a4 add.w r2, r7, #0x10
0x3134a8 bl #0x3133e4
0x3134ac ldr r0, [pc, #0xdc]
0x3134ae bl #0x3123ba
0x3134b2 cmp r6, r0
0x3134b4 bne #0x3134f8
0x3134b6 movs r0, #1
0x3134b8 movs r1, #0x79
0x3134ba ldr r2, [r7, #0x28]
0x3134bc mov r3, r8
0x3134be str.w r8, [sp]
0x3134c2 bl #0x311d16
0x3134c6 ldr r3, [r7, #0x28]
0x3134c8 movs r0, #1
0x3134ca movs r1, #0xa
0x3134cc mov r2, r8
0x3134ce str r3, [sp]
0x3134d0 ldr r3, [pc, #0xbc]
0x3134d2 blx #0xdfea8
0x3134d6 ldr r0, [r7, #0x2c]
0x3134d8 blx #0xe09f4
0x3134dc b #0x3134f8
0x3134de movs r0, #1
0x3134e0 movs r1, #0x80
0x3134e2 mov r2, r6
0x3134e4 mov r3, r6
0x3134e6 str r6, [sp]
0x3134e8 bl #0x311d16
0x3134ec movs r0, #1
0x3134ee movs r1, #0xa
0x3134f0 mov r2, r6
0x3134f2 ldr r3, [pc, #0xa0]
0x3134f4 blx #0xdfea8
0x3134f8 ldr r3, [r7, #4]
0x3134fa add.w sl, sl, #4
0x3134fe adds r3, #1
0x313500 str r3, [r7, #4]
0x313502 ldr r3, [r4, #0x1c]
0x313504 ldr r2, [r7, #4]
0x313506 cmp r2, r3
0x313508 blo #0x313458
0x31350a b #0x313546
0x31350c movs r6, #0
0x31350e movs r0, #1
0x313510 movs r1, #0x89
0x313512 mov r3, r6
0x313514 str r6, [sp]
0x313516 bl #0x311d16
0x31351a ldr r3, [r4, #0x14]
0x31351c movs r0, #1
0x31351e movs r1, #0xa
0x313520 mov r2, r6
0x313522 str r3, [sp]
0x313524 ldr r3, [pc, #0x70]
0x313526 blx #0xdfea8
0x31352a b #0x313546
0x31352c str r0, [sp]
0x31352e movs r1, #0x8f
0x313530 movs r0, #1
0x313532 mov r2, r4
0x313534 mov r3, r4
0x313536 bl #0x311d16
0x31353a movs r0, #1
0x31353c movs r1, #0xa
0x31353e mov r2, r4
0x313540 ldr r3, [pc, #0x58]
0x313542 blx #0xdfea8
0x313546 ldr r3, [r5]
0x313548 mov r0, r5
0x31354a ldr r3, [r3, #8]
0x31354c blx r3
0x31354e b #0x31356a
0x313550 str r0, [sp]
0x313552 movs r1, #0x96
0x313554 movs r0, #1
0x313556 mov r2, r5
0x313558 mov r3, r5
0x31355a bl #0x311d16
0x31355e movs r0, #1
0x313560 movs r1, #0xa
0x313562 mov r2, r5
0x313564 ldr r3, [pc, #0x38]
0x313566 blx #0xdfea8
0x31356a add.w fp, fp, #1
0x31356e add.w sb, sb, #4
0x313572 cmp.w fp, #0xc
0x313576 bne.w #0x313408
0x31357a add.w r7, r7, #0x34
0x31357e mov sp, r7
0x313580 pop.w {r4, r5, r6, r7, r8, sb, sl, fp, pc}
```
### callee_0x312460
- Calls: [{'site': '0x312468', 'target': '0x312428', 'plt': None, 'kind': 'bl'}, {'site': '0x3125bc', 'target': '0x312450', 'plt': None, 'kind': 'bl'}, {'site': '0x3125c6', 'target': '0x312384', 'plt': None, 'kind': 'bl'}, {'site': '0x312472', 'target': '0x312394', 'plt': None, 'kind': 'bl'}, {'site': '0x312480', 'target': '0x311da4', 'plt': None, 'kind': 'bl'}, {'site': '0x31248a', 'target': '0x2ec1a4', 'plt': None, 'kind': 'bl'}, {'site': '0x31249c', 'target': '0x312394', 'plt': None, 'kind': 'bl'}, {'site': '0x3124a2', 'target': '0x311ecc', 'plt': None, 'kind': 'bl'}, {'site': '0x3124ac', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x3124b8', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x3124c2', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x3124cc', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x3124d6', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x3124e0', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x3124ea', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x3124f4', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x3124fe', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x312508', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x312512', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x31251c', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x312526', 'target': '0x311d96', 'plt': None, 'kind': 'bl'}, {'site': '0x31257e', 'indirect': 'r3'}, {'site': '0x3125b8', 'target': '0x31239e', 'plt': None, 'kind': 'bl'}, {'site': '0x312548', 'target': '0x311d16', 'plt': None, 'kind': 'bl'}, {'site': '0x312558', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x312568', 'target': '0x311d16', 'plt': None, 'kind': 'bl'}, {'site': '0x312574', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x31258c', 'target': '0x311d16', 'plt': None, 'kind': 'bl'}, {'site': '0x3125b0', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x3125a4', 'target': '0x311d16', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x31246c', 'str', 'r0, [r7, #4]'], ['0x3124a6', 'str', 'r0, [r4, #4]'], ['0x3124b0', 'strb', 'r0, [r4, #8]'], ['0x3124bc', 'strb', 'r0, [r4, #9]'], ['0x3124c6', 'strb', 'r0, [r4, #0xa]'], ['0x3124d0', 'strb', 'r0, [r4, #0xb]'], ['0x3124da', 'strb', 'r0, [r4, #0xc]'], ['0x3124e4', 'strb', 'r0, [r4, #0xd]'], ['0x3124ee', 'strb', 'r0, [r4, #0xe]'], ['0x3124f8', 'strb', 'r0, [r4, #0xf]'], ['0x312502', 'strb', 'r0, [r4, #0x10]'], ['0x31250c', 'strb', 'r0, [r4, #0x11]'], ['0x312516', 'strb', 'r0, [r4, #0x12]'], ['0x312520', 'strb', 'r0, [r4, #0x13]'], ['0x31252a', 'strb', 'r0, [r4, #0x14]'], ['0x31253a', 'strb', 'r3, [r4, #0x15]'], ['0x312546', 'str', 'r4, [sp]'], ['0x312554', 'str', 'r3, [sp]'], ['0x31255e', 'str', 'r0, [sp]'], ['0x312582', 'str', 'r0, [sp]'], ['0x3125a2', 'str', 'r4, [sp]'], ['0x3125c2', 'str', 'r0, [r7]']]
- Selector 8 immediates: [['0x312466', 'add', 'r7, sp, #8'], ['0x3125d0', 'add.w', 'r7, r7, #8']]
- Literal candidates: [{'instruction': ['0x312556', 'ldr', 'r3, [pc, #0x84]'], 'literal': {'address': '0x3125dc', 'value': '0xba0cb4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba0cb4', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0cb8', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0cbc', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0cc0', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0cc4', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0cc8', 'value': '0x74657320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0ccc', 'value': '0x6964654d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0cd0', 'value': '0x666e4961', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x312572', 'ldr', 'r3, [pc, #0x6c]'], 'literal': {'address': '0x3125e0', 'value': '0xba0cf9', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba0cf8', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0cfc', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d00', 'value': '0x4944454d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d04', 'value': '0x4f435f41', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d08', 'value': '0x4749464e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d0c', 'value': '0x6573205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d10', 'value': '0x64654d74', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d14', 'value': '0x6e496169', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x312596', 'ldr', 'r3, [pc, #0x4c]'], 'literal': {'address': '0x3125e4', 'value': '0xba0d31', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba0d30', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d34', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d38', 'value': '0x4944454d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d3c', 'value': '0x4f435f41', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d40', 'value': '0x4749464e', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d44', 'value': '0x6573205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d48', 'value': '0x64654d74', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d4c', 'value': '0x6e496169', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x3125a8', 'ldr', 'r3, [pc, #0x3c]'], 'literal': {'address': '0x3125e8', 'value': '0xba0d68', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba0d68', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d6c', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d70', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d74', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d78', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d7c', 'value': '0x74657320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d80', 'value': '0x6964654d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0d84', 'value': '0x666e4961', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x3125d6', 'pop.w']]
```asm
0x312460 push.w {r4, r5, r6, r7, r8, lr}
0x312464 sub sp, #0x10
0x312466 add r7, sp, #8
0x312468 bl #0x312428
0x31246c str r0, [r7, #4]
0x31246e b #0x3125bc
0x312470 adds r0, r7, #4
0x312472 bl #0x312394
0x312476 ldr r4, [r0, #4]
0x312478 cmp r4, #0
0x31247a beq.w #0x31259a
0x31247e ldr r0, [r0]
0x312480 bl #0x311da4
0x312484 mov r6, r0
0x312486 cmp r0, #0
0x312488 beq #0x312582
0x31248a bl #0x2ec1a4
0x31248e mov r5, r0
0x312490 cmp r0, #0
0x312492 beq #0x31255e
0x312494 ldr r2, [r0, #0x14]
0x312496 cmp r2, #0
0x312498 bne #0x31253e
0x31249a adds r0, r7, #4
0x31249c bl #0x312394
0x3124a0 ldr r0, [r0]
0x3124a2 bl #0x311ecc
0x3124a6 str r0, [r4, #4]
0x3124a8 ldrb.w r0, [r5, #0x61]
0x3124ac bl #0x311d96
0x3124b0 strb r0, [r4, #8]
0x3124b2 mov r8, r0
0x3124b4 ldrb.w r0, [r5, #0xa0]
0x3124b8 bl #0x311d96
0x3124bc strb r0, [r4, #9]
0x3124be ldrb.w r0, [r5, #0x82]
0x3124c2 bl #0x311d96
0x3124c6 strb r0, [r4, #0xa]
0x3124c8 ldrb.w r0, [r5, #0x88]
0x3124cc bl #0x311d96
0x3124d0 strb r0, [r4, #0xb]
0x3124d2 ldrb.w r0, [r5, #0x81]
0x3124d6 bl #0x311d96
0x3124da strb r0, [r4, #0xc]
0x3124dc ldrb.w r0, [r5, #0x83]
0x3124e0 bl #0x311d96
0x3124e4 strb r0, [r4, #0xd]
0x3124e6 ldrb.w r0, [r5, #0x62]
0x3124ea bl #0x311d96
0x3124ee strb r0, [r4, #0xe]
0x3124f0 ldrb.w r0, [r5, #0x63]
0x3124f4 bl #0x311d96
0x3124f8 strb r0, [r4, #0xf]
0x3124fa ldrb.w r0, [r5, #0x85]
0x3124fe bl #0x311d96
0x312502 strb r0, [r4, #0x10]
0x312504 ldrb.w r0, [r5, #0x89]
0x312508 bl #0x311d96
0x31250c strb r0, [r4, #0x11]
0x31250e ldrb.w r0, [r5, #0x87]
0x312512 bl #0x311d96
0x312516 strb r0, [r4, #0x12]
0x312518 ldrb.w r0, [r5, #0x8a]
0x31251c bl #0x311d96
0x312520 strb r0, [r4, #0x13]
0x312522 ldrb.w r0, [r5, #0x8b]
0x312526 bl #0x311d96
0x31252a strb r0, [r4, #0x14]
0x31252c cmp.w r8, #0
0x312530 beq #0x312538
0x312532 ldrb.w r3, [r5, #0xe1]
0x312536 b #0x31253a
0x312538 movs r3, #0xff
0x31253a strb r3, [r4, #0x15]
0x31253c b #0x312578
0x31253e movs r4, #0
0x312540 movs r0, #1
0x312542 movs r1, #0xd2
0x312544 mov r3, r4
0x312546 str r4, [sp]
0x312548 bl #0x311d16
0x31254c ldr r3, [r5, #0x14]
0x31254e movs r0, #1
0x312550 movs r1, #0xa
0x312552 mov r2, r4
0x312554 str r3, [sp]
0x312556 ldr r3, [pc, #0x84]
0x312558 blx #0xdfea8
0x31255c b #0x312578
0x31255e str r0, [sp]
0x312560 movs r1, #0xd8
0x312562 movs r0, #1
0x312564 mov r2, r5
0x312566 mov r3, r5
0x312568 bl #0x311d16
0x31256c movs r0, #1
0x31256e movs r1, #0xa
0x312570 mov r2, r5
0x312572 ldr r3, [pc, #0x6c]
0x312574 blx #0xdfea8
0x312578 ldr r3, [r6]
0x31257a mov r0, r6
0x31257c ldr r3, [r3, #8]
0x31257e blx r3
0x312580 b #0x3125b4
0x312582 str r0, [sp]
0x312584 movs r1, #0xdf
0x312586 movs r0, #1
0x312588 mov r2, r6
0x31258a mov r3, r6
0x31258c bl #0x311d16
0x312590 movs r0, #1
0x312592 movs r1, #0xa
0x312594 mov r2, r6
0x312596 ldr r3, [pc, #0x4c]
0x312598 b #0x3125b0
0x31259a movs r0, #1
0x31259c movs r1, #0xe5
0x31259e mov r2, r4
0x3125a0 mov r3, r4
0x3125a2 str r4, [sp]
0x3125a4 bl #0x311d16
0x3125a8 ldr r3, [pc, #0x3c]
0x3125aa movs r0, #1
0x3125ac movs r1, #0xa
0x3125ae mov r2, r4
0x3125b0 blx #0xdfea8
0x3125b4 adds r0, r7, #4
0x3125b6 movs r1, #0
0x3125b8 bl #0x31239e
0x3125bc bl #0x312450
0x3125c0 mov r1, r7
0x3125c2 str r0, [r7]
0x3125c4 adds r0, r7, #4
0x3125c6 bl #0x312384
0x3125ca cmp r0, #0
0x3125cc bne.w #0x312470
0x3125d0 add.w r7, r7, #8
0x3125d4 mov sp, r7
0x3125d6 pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x31277c
- Calls: [{'site': '0x312782', 'target': '0x312428', 'plt': None, 'kind': 'bl'}, {'site': '0x31281e', 'target': '0x312450', 'plt': None, 'kind': 'bl'}, {'site': '0x312828', 'target': '0x312384', 'plt': None, 'kind': 'bl'}, {'site': '0x31278c', 'target': '0x312394', 'plt': None, 'kind': 'bl'}, {'site': '0x3127a0', 'target': '0x3125ec', 'plt': None, 'kind': 'bl'}, {'site': '0x31281a', 'target': '0x31239e', 'plt': None, 'kind': 'bl'}, {'site': '0x3127a8', 'target': '0x3126b4', 'plt': None, 'kind': 'bl'}, {'site': '0x312806', 'target': '0x311d16', 'plt': None, 'kind': 'bl'}, {'site': '0x312812', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x312786', 'str', 'r0, [r7, #4]'], ['0x3127ac', 'str', 'r0, [r4]'], ['0x3127f6', 'str', 'r3, [r4]'], ['0x312804', 'str', 'r4, [sp]'], ['0x312824', 'str', 'r0, [r7]']]
- Selector 8 immediates: [['0x312780', 'add', 'r7, sp, #8'], ['0x3127d4', 'movs', 'r3, #8']]
- Literal candidates: [{'instruction': ['0x312810', 'ldr', 'r3, [pc, #0x24]'], 'literal': {'address': '0x312838', 'value': '0xba0f9c', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba0f9c', 'value': '0x5052575b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0fa0', 'value': '0x4d5f5250', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0fa4', 'value': '0x41494445', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0fa8', 'value': '0x4e4f435f', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0fac', 'value': '0x5d474946', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0fb0', 'value': '0x74657320', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0fb4', 'value': '0x6964654d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba0fb8', 'value': '0x70795461', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x312836', 'pop']]
```asm
0x31277c push {r4, r7, lr}
0x31277e sub sp, #0x14
0x312780 add r7, sp, #8
0x312782 bl #0x312428
0x312786 str r0, [r7, #4]
0x312788 b #0x31281e
0x31278a adds r0, r7, #4
0x31278c bl #0x312394
0x312790 ldr r4, [r0, #4]
0x312792 cmp r4, #0
0x312794 beq #0x3127fa
0x312796 ldrb r3, [r4, #8]
0x312798 cbz r3, #0x3127b0
0x31279a ldrb r3, [r4, #9]
0x31279c cbnz r3, #0x3127a6
0x31279e mov r0, r4
0x3127a0 bl #0x3125ec
0x3127a4 b #0x3127ac
0x3127a6 mov r0, r4
0x3127a8 bl #0x3126b4
0x3127ac str r0, [r4]
0x3127ae b #0x312816
0x3127b0 ldrb r3, [r4, #0xa]
0x3127b2 cbz r3, #0x3127b8
0x3127b4 movs r3, #9
0x3127b6 b #0x3127f6
0x3127b8 ldrb r3, [r4, #0xb]
0x3127ba cbz r3, #0x3127c0
0x3127bc movs r3, #0xd
0x3127be b #0x3127f6
0x3127c0 ldrb r3, [r4, #0xc]
0x3127c2 cbz r3, #0x3127c8
0x3127c4 movs r3, #0xa
0x3127c6 b #0x3127f6
0x3127c8 ldrb r3, [r4, #0xd]
0x3127ca cbz r3, #0x3127d0
0x3127cc movs r3, #0xc
0x3127ce b #0x3127f6
0x3127d0 ldrb r3, [r4, #0xe]
0x3127d2 cbz r3, #0x3127d8
0x3127d4 movs r3, #8
0x3127d6 b #0x3127f6
0x3127d8 ldrb r3, [r4, #0xf]
0x3127da cbz r3, #0x3127e0
0x3127dc movs r3, #7
0x3127de b #0x3127f6
0x3127e0 ldrb r3, [r4, #0x10]
0x3127e2 cbz r3, #0x3127e8
0x3127e4 movs r3, #0xb
0x3127e6 b #0x3127f6
0x3127e8 ldrb r3, [r4, #0x11]
0x3127ea cbz r3, #0x3127f0
0x3127ec movs r3, #0xe
0x3127ee b #0x3127f6
0x3127f0 ldrb r3, [r4, #0x13]
0x3127f2 cbz r3, #0x3127f6
0x3127f4 movs r3, #0xf
0x3127f6 str r3, [r4]
0x3127f8 b #0x312816
0x3127fa movs r0, #1
0x3127fc movw r1, #0x131
0x312800 mov r2, r4
0x312802 mov r3, r4
0x312804 str r4, [sp]
0x312806 bl #0x311d16
0x31280a movs r0, #1
0x31280c movs r1, #0xa
0x31280e mov r2, r4
0x312810 ldr r3, [pc, #0x24]
0x312812 blx #0xdfea8
0x312816 adds r0, r7, #4
0x312818 movs r1, #0
0x31281a bl #0x31239e
0x31281e bl #0x312450
0x312822 mov r1, r7
0x312824 str r0, [r7]
0x312826 adds r0, r7, #4
0x312828 bl #0x312384
0x31282c cmp r0, #0
0x31282e bne #0x31278a
0x312830 add.w r7, r7, #0xc
0x312834 mov sp, r7
0x312836 pop {r4, r7, pc}
```
### callee_0x312e40
- Calls: [{'site': '0x312e46', 'target': '0x312428', 'plt': None, 'kind': 'bl'}, {'site': '0x312eec', 'target': '0x312450', 'plt': None, 'kind': 'bl'}, {'site': '0x312efa', 'target': '0x312384', 'plt': None, 'kind': 'bl'}, {'site': '0x312e54', 'target': '0x312394', 'plt': None, 'kind': 'bl'}, {'site': '0x312e60', 'target': '0xe178c', 'plt': {'slot': '0xefc044', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x312e70', 'target': '0x312394', 'plt': None, 'kind': 'bl'}, {'site': '0x312edc', 'target': '0x39e9d0', 'plt': None, 'kind': 'bl'}, {'site': '0x312ee8', 'target': '0x31239e', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x312e4c', 'str', 'r0, [r7, #0x24]'], ['0x312e6e', 'str', 'r3, [r7]'], ['0x312e7a', 'str', 'r3, [r7, #4]'], ['0x312e7e', 'str', 'r3, [r7, #8]'], ['0x312ecc', 'str', 'r3, [r7, #0xc]'], ['0x312ed0', 'str', 'r3, [r7, #0x10]'], ['0x312ef4', 'str', 'r0, [r7, #0x20]']]
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x312ed4', 'ldr', 'r3, [pc, #0x34]'], 'literal': {'address': '0x312f0c', 'value': '0xba14b0', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba14b0', 'value': '0x6', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba14b4', 'value': '0x7', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba14b8', 'value': '0x8', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba14bc', 'value': '0x9', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba14c0', 'value': '0xa', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba14c4', 'value': '0xb', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba14c8', 'value': '0xc', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba14cc', 'value': '0x0', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x312f08', 'pop']]
```asm
0x312e40 push {r4, r5, r7, lr}
0x312e42 sub sp, #0x28
0x312e44 add r7, sp, #0
0x312e46 bl #0x312428
0x312e4a movs r5, #0
0x312e4c str r0, [r7, #0x24]
0x312e4e b #0x312eec
0x312e50 add.w r0, r7, #0x24
0x312e54 bl #0x312394
0x312e58 movs r1, #0
0x312e5a movs r2, #0x20
0x312e5c ldr r4, [r0, #4]
0x312e5e mov r0, r7
0x312e60 blx #0xe178c
0x312e64 add.w r0, r7, #0x24
0x312e68 ldr r3, [r4, #4]
0x312e6a orr.w r3, r3, r5, lsl #16
0x312e6e str r3, [r7]
0x312e70 bl #0x312394
0x312e74 ldrb r2, [r4, #9]
0x312e76 mov r1, r7
0x312e78 ldr r3, [r0]
0x312e7a str r3, [r7, #4]
0x312e7c ldr r3, [r4]
0x312e7e str r3, [r7, #8]
0x312e80 ldrb r3, [r4, #8]
0x312e82 lsls r3, r3, #0x1f
0x312e84 cmp r5, #6
0x312e86 orr.w r3, r3, r2, lsl #30
0x312e8a ldrb r2, [r4, #0xa]
0x312e8c orr.w r3, r3, r2, lsl #29
0x312e90 ldrb r2, [r4, #0xb]
0x312e92 orr.w r3, r3, r2, lsl #28
0x312e96 ldrb r2, [r4, #0xc]
0x312e98 orr.w r3, r3, r2, lsl #27
0x312e9c ldrb r2, [r4, #0xd]
0x312e9e orr.w r3, r3, r2, lsl #26
0x312ea2 ldrb r2, [r4, #0xe]
0x312ea4 orr.w r3, r3, r2, lsl #25
0x312ea8 ldrb r2, [r4, #0xf]
0x312eaa orr.w r3, r3, r2, lsl #24
0x312eae ldrb r2, [r4, #0x10]
0x312eb0 orr.w r3, r3, r2, lsl #23
0x312eb4 ldrb r2, [r4, #0x11]
0x312eb6 orr.w r3, r3, r2, lsl #22
0x312eba ldrb r2, [r4, #0x12]
0x312ebc orr.w r3, r3, r2, lsl #21
0x312ec0 ldrb r2, [r4, #0x13]
0x312ec2 orr.w r3, r3, r2, lsl #20
0x312ec6 ldrb r2, [r4, #0x14]
0x312ec8 orr.w r3, r3, r2, lsl #19
0x312ecc str r3, [r7, #0xc]
0x312ece ldrb r3, [r4, #0x15]
0x312ed0 str r3, [r7, #0x10]
0x312ed2 itte ls
0x312ed4 ldr r3, [pc, #0x34]
0x312ed6 ldr.w r0, [r3, r5, lsl #2]
0x312eda movs r0, #0xd
0x312edc bl #0x39e9d0
0x312ee0 add.w r0, r7, #0x24
0x312ee4 movs r1, #0
0x312ee6 adds r5, #1
0x312ee8 bl #0x31239e
0x312eec bl #0x312450
0x312ef0 add.w r1, r7, #0x20
0x312ef4 str r0, [r7, #0x20]
0x312ef6 add.w r0, r7, #0x24
0x312efa bl #0x312384
0x312efe cmp r0, #0
0x312f00 bne #0x312e50
0x312f02 add.w r7, r7, #0x28
0x312f06 mov sp, r7
0x312f08 pop {r4, r5, r7, pc}
```
### callee_0x315644
- Calls: [{'site': '0x31565c', 'target': '0x315034', 'plt': None, 'kind': 'bl'}, {'site': '0x315678', 'target': '0x315636', 'plt': None, 'kind': 'bl'}, {'site': '0x315682', 'target': '0xe24a8', 'plt': {'slot': '0xefc470', 'symbol': '_ZdaPv'}, 'kind': 'blx'}]
- Stores: [['0x315658', 'str', 'r0, [sp]'], ['0x31565a', 'str', 'r0, [sp, #4]'], ['0x315688', 'str', 'r3, [r4]'], ['0x31568e', 'str', 'r2, [r3]']]
- Selector 8 immediates: [['0x315646', 'sub', 'sp, #8'], ['0x31564a', 'add', 'r7, sp, #8'], ['0x315674', 'add.w', 'r0, r5, #8'], ['0x31567e', 'sub.w', 'r0, r5, #8']]
- Literal candidates: [{'instruction': ['0x315648', 'ldr', 'r4, [pc, #0x48]'], 'literal': {'address': '0x315694', 'value': '0xf786b4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x31568a', 'ldr', 'r3, [pc, #0xc]'], 'literal': {'address': '0x315698', 'value': '0xf786d8', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}]
- Stops: [['0x315692', 'pop']]
```asm
0x315644 push {r4, r5, r7, lr}
0x315646 sub sp, #8
0x315648 ldr r4, [pc, #0x48]
0x31564a add r7, sp, #8
0x31564c ldr r3, [r4]
0x31564e cbz r3, #0x31568a
0x315650 movs r0, #0
0x315652 movs r1, #0xec
0x315654 mov r3, r0
0x315656 mov r2, r0
0x315658 str r0, [sp]
0x31565a str r0, [sp, #4]
0x31565c bl #0x315034
0x315660 ldr r3, [r4]
0x315662 cbz r3, #0x315686
0x315664 ldr r5, [r3, #-0x4]
0x315668 lsls r5, r5, #5
0x31566a adds r5, r3, r5
0x31566c ldr r3, [r4]
0x31566e cmp r5, r3
0x315670 beq #0x31567e
0x315672 subs r5, #0x20
0x315674 add.w r0, r5, #8
0x315678 bl #0x315636
0x31567c b #0x31566c
0x31567e sub.w r0, r5, #8
0x315682 blx #0xe24a8
0x315686 movs r3, #0
0x315688 str r3, [r4]
0x31568a ldr r3, [pc, #0xc]
0x31568c movs r2, #0
0x31568e str r2, [r3]
0x315690 mov sp, r7
0x315692 pop {r4, r5, r7, pc}
```
### callee_0x315034
- Calls: [{'site': '0x31504a', 'target': '0xe178c', 'plt': {'slot': '0xefc044', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x315066', 'target': '0xe1888', 'plt': {'slot': '0xefc094', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x315050', 'strb', 'r3, [r7, #0x13]'], ['0x315058', 'strb', 'r6, [r7, #0x12]'], ['0x31505a', 'strh', 'r5, [r7, #0x10]'], ['0x31505c', 'str', 'r3, [r7, #8]'], ['0x315064', 'str', 'r3, [r7, #0xc]']]
- Selector 8 immediates: [['0x315054', 'movs', 'r0, #8']]
- Literal candidates: []
- Stops: [['0x315070', 'pop.w']]
```asm
0x315034 push.w {r4, r5, r6, r7, r8, lr}
0x315038 sub sp, #0x18
0x31503a add r7, sp, #0
0x31503c mov r6, r0
0x31503e mov r5, r1
0x315040 mov r4, r2
0x315042 movs r1, #0
0x315044 mov r0, r7
0x315046 movs r2, #0x18
0x315048 mov r8, r3
0x31504a blx #0xe178c
0x31504e movs r3, #5
0x315050 strb r3, [r7, #0x13]
0x315052 ldr r3, [r7, #0x30]
0x315054 movs r0, #8
0x315056 mov r1, r7
0x315058 strb r6, [r7, #0x12]
0x31505a strh r5, [r7, #0x10]
0x31505c str r3, [r7, #8]
0x31505e ldr r3, [r7, #0x34]
0x315060 stm.w r7, {r4, r8}
0x315064 str r3, [r7, #0xc]
0x315066 blx #0xe1888
0x31506a add.w r7, r7, #0x18
0x31506e mov sp, r7
0x315070 pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x2fede4
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x2fedea', 'ldr', 'r0, [pc, #0xc]'], 'literal': {'address': '0x2fedf8', 'value': '0x924126', 'relocation_symbol': None, 'has_relocation': False}, 'pointed_words': [{'address': '0x924126', 'value': '0x1830174', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92412a', 'value': '0x1a10192', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92412e', 'value': '0x1bf01b0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924132', 'value': '0x1dd01ce', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924136', 'value': '0x1fb01ec', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92413a', 'value': '0x219020a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92413e', 'value': '0x2380228', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924142', 'value': '0x2560247', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x2fedec', 'ldr', 'r1, [pc, #0xc]'], 'literal': {'address': '0x2fedfc', 'value': '0xf77ee4', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x2fedee', 'ldr', 'r2, [pc, #0x10]'], 'literal': {'address': '0x2fee00', 'value': '0x2ff009', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x2ff008', 'value': '0x4604b5b0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2ff00c', 'value': '0xb170af00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2ff010', 'value': '0xf5e02014', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2ff014', 'value': '0x4621ea52', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2ff018', 'value': '0x46052214', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2ff01c', 'value': '0xf8d4f7e9', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2ff020', 'value': '0x21d32000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2ff024', 'value': '0x68a36862', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0xe0438', 'outside bound']]
```asm
0x2fede4 push {r7, lr}
0x2fede6 movs r3, #0
0x2fede8 add r7, sp, #0
0x2fedea ldr r0, [pc, #0xc]
0x2fedec ldr r1, [pc, #0xc]
0x2fedee ldr r2, [pc, #0x10]
0x2fedf0 pop.w {r7, lr}
0x2fedf4 b.w #0xe0438
```
### callee_0x2fedac
- Calls: [{'site': '0x2fedc2', 'target': '0xe178c', 'plt': {'slot': '0xefc044', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x2fedd6', 'target': '0xe1888', 'plt': {'slot': '0xefc094', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x2fedcc', 'strb', 'r6, [r7, #0x12]'], ['0x2fedce', 'strb', 'r3, [r7, #0x13]'], ['0x2fedd0', 'strh', 'r5, [r7, #0x10]']]
- Selector 8 immediates: [['0x2fedc6', 'movs', 'r0, #8']]
- Literal candidates: []
- Stops: [['0x2fede0', 'pop.w']]
```asm
0x2fedac push.w {r4, r5, r6, r7, r8, lr}
0x2fedb0 sub sp, #0x18
0x2fedb2 add r7, sp, #0
0x2fedb4 mov r6, r0
0x2fedb6 mov r5, r1
0x2fedb8 mov r4, r2
0x2fedba movs r1, #0
0x2fedbc mov r0, r7
0x2fedbe movs r2, #0x18
0x2fedc0 mov r8, r3
0x2fedc2 blx #0xe178c
0x2fedc6 movs r0, #8
0x2fedc8 mov r1, r7
0x2fedca movs r3, #4
0x2fedcc strb r6, [r7, #0x12]
0x2fedce strb r3, [r7, #0x13]
0x2fedd0 strh r5, [r7, #0x10]
0x2fedd2 stm.w r7, {r4, r8}
0x2fedd6 blx #0xe1888
0x2fedda add.w r7, r7, #0x18
0x2fedde mov sp, r7
0x2fede0 pop.w {r4, r5, r6, r7, r8, pc}
```
### callee_0x2fee04
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x2fee0a', 'ldr', 'r0, [pc, #0xc]'], 'literal': {'address': '0x2fee18', 'value': '0x9243d8', 'relocation_symbol': None, 'has_relocation': False}, 'pointed_words': [{'address': '0x9243d8', 'value': '0x72d8f507', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243dc', 'value': '0xc912f7bf', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243e0', 'value': '0x70d8f507', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243e4', 'value': '0x2135e6ea', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243e8', 'value': '0x70d4f507', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243ec', 'value': '0xc816f7be', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243f0', 'value': '0xf2494620', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x9243f4', 'value': '0xf507511e', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x2fee0c', 'ldr', 'r1, [pc, #0xc]'], 'literal': {'address': '0x2fee1c', 'value': '0xf77eec', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x2fee0e', 'ldr', 'r2, [pc, #0x10]'], 'literal': {'address': '0x2fee20', 'value': '0x2feee9', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x2feee8', 'value': '0xb089b5f0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2feeec', 'value': '0xaf004604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2feef0', 'value': '0xd0382800', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2feef4', 'value': '0x4e3e2014', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2feef8', 'value': '0xeadef5e0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2feefc', 'value': '0x22204621', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2fef00', 'value': '0xf7e94605', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2fef04', 'value': '0x2220f961', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0xe0438', 'outside bound']]
```asm
0x2fee04 push {r7, lr}
0x2fee06 movs r3, #0
0x2fee08 add r7, sp, #0
0x2fee0a ldr r0, [pc, #0xc]
0x2fee0c ldr r1, [pc, #0xc]
0x2fee0e ldr r2, [pc, #0x10]
0x2fee10 pop.w {r7, lr}
0x2fee14 b.w #0xe0438
```
### callee_0x2fed8c
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x2fed92', 'ldr', 'r0, [pc, #0xc]'], 'literal': {'address': '0x2feda0', 'value': '0x924223', 'relocation_symbol': None, 'has_relocation': False}, 'pointed_words': [{'address': '0x924222', 'value': '0xf7be7008', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924226', 'value': '0x4620c8fa', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92422a', 'value': '0x511ef249', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92422e', 'value': '0x7208f507', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924232', 'value': '0xc9e8f7bf', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x924236', 'value': '0x7008f507', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92423a', 'value': '0x2127e7bf', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x92423e', 'value': '0x7006f507', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x2fed94', 'ldr', 'r1, [pc, #0xc]'], 'literal': {'address': '0x2feda4', 'value': '0xf77ee0', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x2fed96', 'ldr', 'r2, [pc, #0x10]'], 'literal': {'address': '0x2feda8', 'value': '0x2fee25', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x2fee24', 'value': '0x4604b5b0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2fee28', 'value': '0xb178af00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2fee2c', 'value': '0xf5e02014', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2fee30', 'value': '0x4621eb44', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2fee34', 'value': '0x46052210', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2fee38', 'value': '0xf9c6f7e9', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2fee3c', 'value': '0xf2402000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x2fee40', 'value': '0x68621157', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0xe0438', 'outside bound']]
```asm
0x2fed8c push {r7, lr}
0x2fed8e movs r3, #0
0x2fed90 add r7, sp, #0
0x2fed92 ldr r0, [pc, #0xc]
0x2fed94 ldr r1, [pc, #0xc]
0x2fed96 ldr r2, [pc, #0x10]
0x2fed98 pop.w {r7, lr}
0x2fed9c b.w #0xe0438
```
### callee_0xdf2dc
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0xdf2dc', 'bx']]
```asm
0xdf2dc bx pc
```
### callee_0x329ce8
- Calls: [{'site': '0x329cfc', 'target': '0x329c1a', 'plt': None, 'kind': 'bl'}, {'site': '0x329d04', 'target': '0xe1888', 'plt': {'slot': '0xefc094', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x329cf0', 'str', 'r3, [r7, #4]'], ['0x329cf2', 'str', 'r3, [r7]'], ['0x329cfa', 'strh', 'r3, [r7, #4]']]
- Selector 8 immediates: [['0x329cea', 'sub', 'sp, #8'], ['0x329d08', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x329d0e', 'pop']]
```asm
0x329ce8 push {r7, lr}
0x329cea sub sp, #8
0x329cec add r7, sp, #0
0x329cee movs r3, #0
0x329cf0 str r3, [r7, #4]
0x329cf2 str r3, [r7]
0x329cf4 bfi r3, r0, #4, #0xc
0x329cf8 mov r0, r7
0x329cfa strh r3, [r7, #4]
0x329cfc bl #0x329c1a
0x329d00 movs r0, #7
0x329d02 mov r1, r7
0x329d04 blx #0xe1888
0x329d08 add.w r7, r7, #8
0x329d0c mov sp, r7
0x329d0e pop {r7, pc}
```
### callee_0x32be18
- Calls: [{'site': '0x32be22', 'target': '0x2f1818', 'plt': None, 'kind': 'bl'}, {'site': '0x32be40', 'target': '0x32a8e6', 'plt': None, 'kind': 'bl'}, {'site': '0x32be4c', 'target': '0x32a932', 'plt': None, 'kind': 'bl'}, {'site': '0x32be58', 'target': '0x32a97e', 'plt': None, 'kind': 'bl'}, {'site': '0x32be64', 'target': '0x31b986', 'plt': None, 'kind': 'bl'}, {'site': '0x32be70', 'target': '0x2eb184', 'plt': None, 'kind': 'bl'}, {'site': '0x32be76', 'target': '0x2eb184', 'plt': None, 'kind': 'bl'}, {'site': '0x32be7c', 'target': '0x32a460', 'plt': None, 'kind': 'bl'}, {'site': '0x32be82', 'target': '0x31b9b0', 'plt': None, 'kind': 'bl'}, {'site': '0x32be88', 'target': '0x32a48e', 'plt': None, 'kind': 'bl'}, {'site': '0x32be96', 'target': '0x2eb0ae', 'plt': None, 'kind': 'bl'}, {'site': '0x32be9c', 'target': '0x32a216', 'plt': None, 'kind': 'bl'}, {'site': '0x32bea2', 'target': '0x32ba0a', 'plt': None, 'kind': 'bl'}, {'site': '0x32bea8', 'target': '0x32baf6', 'plt': None, 'kind': 'bl'}, {'site': '0x32beae', 'target': '0x32bc9e', 'plt': None, 'kind': 'bl'}, {'site': '0x32beb4', 'target': '0x2eb0ae', 'plt': None, 'kind': 'bl'}, {'site': '0x32beba', 'target': '0x31b91c', 'plt': None, 'kind': 'bl'}, {'site': '0x32bec0', 'target': '0x31b932', 'plt': None, 'kind': 'bl'}, {'site': '0x32bec6', 'target': '0x32aa32', 'plt': None, 'kind': 'bl'}, {'site': '0x32bed8', 'target': '0xe20c8', 'plt': {'slot': '0xefc334', 'symbol': '_ZN14UtilityManager6registEiP11UtilityBase'}, 'kind': 'blx'}, {'site': '0x32bef8', 'target': '0xe09c8', 'plt': {'slot': '0xefbbfc', 'symbol': '_ZN13BackupManager9Bkup_ReadEiPv'}, 'kind': 'blx'}]
- Stores: [['0x32be3a', 'str', 'r3, [r5], #0x18'], ['0x32be4a', 'str', 'r3, [r7, #0xc]'], ['0x32be56', 'str', 'r3, [r7, #8]'], ['0x32be62', 'str', 'r3, [r7, #4]'], ['0x32be6e', 'str', 'r3, [r7]'], ['0x32be92', 'str', 'r3, [r4, #0x10]'], ['0x32be94', 'str', 'r6, [r4, #8]'], ['0x32beca', 'str.w', 'r6, [r4, #0xa4]'], ['0x32bece', 'str.w', 'r6, [r4, #0xa8]'], ['0x32beec', 'str', 'r3, [r7, #0x24]'], ['0x32bf0a', 'strb.w', 'r3, [r4, #0xac]']]
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x32be26', 'ldr', 'r3, [pc, #0x13c]'], 'literal': {'address': '0x32bf64', 'value': '0xba4b40', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba4b40', 'value': '0x32bcd1', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xba4b44', 'value': '0x32be05', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xba4b48', 'value': '0x32dea5', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xba4b4c', 'value': '0x329c15', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xba4b50', 'value': '0x6f543531', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4b54', 'value': '0x6f6c6f70', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4b58', 'value': '0x614d7967', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4b5c', 'value': '0x6567616e', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x32bedc', 'ldr', 'r3, [pc, #0x88]'], 'literal': {'address': '0x32bf68', 'value': '0xba7518', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba7518', 'value': '0x87000d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba751c', 'value': '0x87000b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7520', 'value': '0x87000c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7524', 'value': '0x87000a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7528', 'value': '0x8', 'relocation_symbol': '_ZTVN10__cxxabiv117__class_type_infoE', 'has_relocation': True}, {'address': '0xba752c', 'value': '0xba7548', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xba7530', 'value': '0x0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7534', 'value': '0xba7528', 'relocation_symbol': '', 'has_relocation': True}]}]
- Stops: [['0x32bf1e', 'pop.w']]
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
0x32bf08 movs r3, #0
0x32bf0a strb.w r3, [r4, #0xac]
0x32bf0e b #0x32bf16
0x32bf10 adds r6, #4
0x32bf12 cmp r6, #0x10
0x32bf14 bne #0x32beea
0x32bf16 mov r0, r4
0x32bf18 add.w r7, r7, #0x2c
0x32bf1c mov sp, r7
0x32bf1e pop.w {r4, r5, r6, r7, r8, sb, sl, fp, pc}
```
### Incoming direct BL candidates
- Count: 295
- {'site': '0x2fee46', 'target': '0x2fedac', 'contexts': [[['0x2fee26', 'mov', 'r4, r0'], ['0x2fee28', 'add', 'r7, sp, #0'], ['0x2fee2a', 'cbz', 'r0, #0x2fee4c'], ['0x2fee2c', 'movs', 'r0, #0x14'], ['0x2fee2e', 'blx', '#0xdf4b8'], ['0x2fee32', 'mov', 'r1, r4'], ['0x2fee34', 'movs', 'r2, #0x10'], ['0x2fee36', 'mov', 'r5, r0'], ['0x2fee38', 'bl', '#0x2e81c8'], ['0x2fee3c', 'movs', 'r0, #0'], ['0x2fee3e', 'movw', 'r1, #0x157'], ['0x2fee42', 'ldr', 'r2, [r4, #4]'], ['0x2fee44', 'ldr', 'r3, [r4, #8]'], ['0x2fee46', 'bl', '#0x2fedac']], [['0x2fee24', 'push', '{r4, r5, r7, lr}'], ['0x2fee26', 'mov', 'r4, r0'], ['0x2fee28', 'add', 'r7, sp, #0'], ['0x2fee2a', 'cbz', 'r0, #0x2fee4c'], ['0x2fee2c', 'movs', 'r0, #0x14'], ['0x2fee2e', 'blx', '#0xdf4b8'], ['0x2fee32', 'mov', 'r1, r4'], ['0x2fee34', 'movs', 'r2, #0x10'], ['0x2fee36', 'mov', 'r5, r0'], ['0x2fee38', 'bl', '#0x2e81c8'], ['0x2fee3c', 'movs', 'r0, #0'], ['0x2fee3e', 'movw', 'r1, #0x157'], ['0x2fee42', 'ldr', 'r2, [r4, #4]'], ['0x2fee44', 'ldr', 'r3, [r4, #8]'], ['0x2fee46', 'bl', '#0x2fedac']]]}
- {'site': '0x2fee56', 'target': '0x2fedac', 'contexts': [[['0x2fee36', 'mov', 'r5, r0'], ['0x2fee38', 'bl', '#0x2e81c8'], ['0x2fee3c', 'movs', 'r0, #0'], ['0x2fee3e', 'movw', 'r1, #0x157'], ['0x2fee42', 'ldr', 'r2, [r4, #4]'], ['0x2fee44', 'ldr', 'r3, [r4, #8]'], ['0x2fee46', 'bl', '#0x2fedac'], ['0x2fee4a', 'b', '#0x2fee68'], ['0x2fee4c', 'movs', 'r0, #1'], ['0x2fee4e', 'movw', 'r1, #0x161'], ['0x2fee52', 'mov', 'r2, r4'], ['0x2fee54', 'mov', 'r3, r4'], ['0x2fee56', 'bl', '#0x2fedac']], [['0x2fee34', 'movs', 'r2, #0x10'], ['0x2fee36', 'mov', 'r5, r0'], ['0x2fee38', 'bl', '#0x2e81c8'], ['0x2fee3c', 'movs', 'r0, #0'], ['0x2fee3e', 'movw', 'r1, #0x157'], ['0x2fee42', 'ldr', 'r2, [r4, #4]'], ['0x2fee44', 'ldr', 'r3, [r4, #8]'], ['0x2fee46', 'bl', '#0x2fedac'], ['0x2fee4a', 'b', '#0x2fee68'], ['0x2fee4c', 'movs', 'r0, #1'], ['0x2fee4e', 'movw', 'r1, #0x161'], ['0x2fee52', 'mov', 'r2, r4'], ['0x2fee54', 'mov', 'r3, r4'], ['0x2fee56', 'bl', '#0x2fedac']]]}
- {'site': '0x2fee9c', 'target': '0x2fedac', 'contexts': [[['0x2fee7c', 'mov', 'r4, r0'], ['0x2fee7e', 'cbz', 'r0, #0x2fee92'], ['0x2fee80', 'ldr', 'r1, [pc, #0x58]'], ['0x2fee82', 'mov', 'r2, r5'], ['0x2fee84', 'blx', '#0xe0568'], ['0x2fee88', 'mov', 'r0, r4'], ['0x2fee8a', 'pop.w', '{r4, r5, r7, lr}'], ['0x2fee8e', 'b.w', '#0x35a5a4'], ['0x2fee92', 'movs', 'r0, #1'], ['0x2fee94', 'mov', 'r2, r4'], ['0x2fee96', 'mov', 'r3, r4'], ['0x2fee98', 'movw', 'r1, #0x171'], ['0x2fee9c', 'bl', '#0x2fedac']], [['0x2fee7a', 'umull', 'r4, r6, r6, r4'], ['0x2fee7e', 'cbz', 'r0, #0x2fee92'], ['0x2fee80', 'ldr', 'r1, [pc, #0x58]'], ['0x2fee82', 'mov', 'r2, r5'], ['0x2fee84', 'blx', '#0xe0568'], ['0x2fee88', 'mov', 'r0, r4'], ['0x2fee8a', 'pop.w', '{r4, r5, r7, lr}'], ['0x2fee8e', 'b.w', '#0x35a5a4'], ['0x2fee92', 'movs', 'r0, #1'], ['0x2fee94', 'mov', 'r2, r4'], ['0x2fee96', 'mov', 'r3, r4'], ['0x2fee98', 'movw', 'r1, #0x171'], ['0x2fee9c', 'bl', '#0x2fedac']]]}
- {'site': '0x2feec0', 'target': '0x2fedac', 'contexts': [[['0x2feea0', 'movs', 'r0, #1'], ['0x2feea2', 'movs', 'r1, #0xa'], ['0x2feea4', 'mov', 'r2, r4'], ['0x2feea6', 'ldr', 'r3, [pc, #0x38]'], ['0x2feea8', 'blx', '#0xdfea8'], ['0x2feeac', 'ldr', 'r3, [r5]'], ['0x2feeae', 'mov', 'r0, r5'], ['0x2feeb0', 'ldr', 'r3, [r3, #8]'], ['0x2feeb2', 'blx', 'r3'], ['0x2feeb4', 'pop', '{r4, r5, r7, pc}'], ['0x2feeb6', 'movs', 'r0, #1'], ['0x2feeb8', 'mov', 'r2, r5'], ['0x2feeba', 'mov', 'r3, r5'], ['0x2feebc', 'mov.w', 'r1, #0x178'], ['0x2feec0', 'bl', '#0x2fedac']], [['0x2fee9e', 'vaddl.u8', 'q1, d6, d1'], ['0x2feea2', 'movs', 'r1, #0xa'], ['0x2feea4', 'mov', 'r2, r4'], ['0x2feea6', 'ldr', 'r3, [pc, #0x38]'], ['0x2feea8', 'blx', '#0xdfea8'], ['0x2feeac', 'ldr', 'r3, [r5]'], ['0x2feeae', 'mov', 'r0, r5'], ['0x2feeb0', 'ldr', 'r3, [r3, #8]'], ['0x2feeb2', 'blx', 'r3'], ['0x2feeb4', 'pop', '{r4, r5, r7, pc}'], ['0x2feeb6', 'movs', 'r0, #1'], ['0x2feeb8', 'mov', 'r2, r5'], ['0x2feeba', 'mov', 'r3, r5'], ['0x2feebc', 'mov.w', 'r1, #0x178'], ['0x2feec0', 'bl', '#0x2fedac']]]}
- {'site': '0x2fef70', 'target': '0x2fedac', 'contexts': [[['0x2fef50', 'bl', '#0x39e9d0'], ['0x2fef54', 'movs', 'r3, #1'], ['0x2fef56', 'b', '#0x2fef62'], ['0x2fef58', 'movs', 'r0, #5'], ['0x2fef5a', 'mov', 'r1, r7'], ['0x2fef5c', 'bl', '#0x39e9d0'], ['0x2fef60', 'movs', 'r3, #0'], ['0x2fef62', 'strb', 'r3, [r6]'], ['0x2fef64', 'b', '#0x2fef82'], ['0x2fef66', 'movs', 'r0, #1'], ['0x2fef68', 'movw', 'r1, #0x129'], ['0x2fef6c', 'mov', 'r2, r4'], ['0x2fef6e', 'mov', 'r3, r4'], ['0x2fef70', 'bl', '#0x2fedac']], [['0x2fef4e', 'mov', 'r1, r7'], ['0x2fef50', 'bl', '#0x39e9d0'], ['0x2fef54', 'movs', 'r3, #1'], ['0x2fef56', 'b', '#0x2fef62'], ['0x2fef58', 'movs', 'r0, #5'], ['0x2fef5a', 'mov', 'r1, r7'], ['0x2fef5c', 'bl', '#0x39e9d0'], ['0x2fef60', 'movs', 'r3, #0'], ['0x2fef62', 'strb', 'r3, [r6]'], ['0x2fef64', 'b', '#0x2fef82'], ['0x2fef66', 'movs', 'r0, #1'], ['0x2fef68', 'movw', 'r1, #0x129'], ['0x2fef6c', 'mov', 'r2, r4'], ['0x2fef6e', 'mov', 'r3, r4'], ['0x2fef70', 'bl', '#0x2fedac']]]}
- {'site': '0x2fefb2', 'target': '0x2fedac', 'contexts': [[['0x2fef92', 'smlabb', 'r6, sl, r4, r4'], ['0x2fef96', 'cbz', 'r0, #0x2fefa8'], ['0x2fef98', 'ldr', 'r1, [pc, #0x60]'], ['0x2fef9a', 'mov', 'r2, r5'], ['0x2fef9c', 'blx', '#0xe0568'], ['0x2fefa0', 'mov', 'r0, r4'], ['0x2fefa2', 'bl', '#0x35a5a4'], ['0x2fefa6', 'b', '#0x2fefe6'], ['0x2fefa8', 'movs', 'r0, #1'], ['0x2fefaa', 'mov', 'r2, r4'], ['0x2fefac', 'mov', 'r3, r4'], ['0x2fefae', 'movw', 'r1, #0x139'], ['0x2fefb2', 'bl', '#0x2fedac']], [['0x2fef90', 'bl', '#0x35a5c8'], ['0x2fef94', 'mov', 'r4, r0'], ['0x2fef96', 'cbz', 'r0, #0x2fefa8'], ['0x2fef98', 'ldr', 'r1, [pc, #0x60]'], ['0x2fef9a', 'mov', 'r2, r5'], ['0x2fef9c', 'blx', '#0xe0568'], ['0x2fefa0', 'mov', 'r0, r4'], ['0x2fefa2', 'bl', '#0x35a5a4'], ['0x2fefa6', 'b', '#0x2fefe6'], ['0x2fefa8', 'movs', 'r0, #1'], ['0x2fefaa', 'mov', 'r2, r4'], ['0x2fefac', 'mov', 'r3, r4'], ['0x2fefae', 'movw', 'r1, #0x139'], ['0x2fefb2', 'bl', '#0x2fedac']]]}
- {'site': '0x2fefd6', 'target': '0x2fedac', 'contexts': [[['0x2fefb6', 'movs', 'r0, #1'], ['0x2fefb8', 'movs', 'r1, #0xa'], ['0x2fefba', 'mov', 'r2, r4'], ['0x2fefbc', 'ldr', 'r3, [pc, #0x40]'], ['0x2fefbe', 'blx', '#0xdfea8'], ['0x2fefc2', 'ldr', 'r3, [r5]'], ['0x2fefc4', 'mov', 'r0, r5'], ['0x2fefc6', 'ldr', 'r3, [r3, #8]'], ['0x2fefc8', 'blx', 'r3'], ['0x2fefca', 'b', '#0x2fefe6'], ['0x2fefcc', 'movs', 'r0, #1'], ['0x2fefce', 'mov.w', 'r1, #0x140'], ['0x2fefd2', 'mov', 'r2, r5'], ['0x2fefd4', 'mov', 'r3, r5'], ['0x2fefd6', 'bl', '#0x2fedac']], [['0x2fefb4', 'cdp2', 'p0, #0xf, c2, c11, c1, #0'], ['0x2fefb8', 'movs', 'r1, #0xa'], ['0x2fefba', 'mov', 'r2, r4'], ['0x2fefbc', 'ldr', 'r3, [pc, #0x40]'], ['0x2fefbe', 'blx', '#0xdfea8'], ['0x2fefc2', 'ldr', 'r3, [r5]'], ['0x2fefc4', 'mov', 'r0, r5'], ['0x2fefc6', 'ldr', 'r3, [r3, #8]'], ['0x2fefc8', 'blx', 'r3'], ['0x2fefca', 'b', '#0x2fefe6'], ['0x2fefcc', 'movs', 'r0, #1'], ['0x2fefce', 'mov.w', 'r1, #0x140'], ['0x2fefd2', 'mov', 'r2, r5'], ['0x2fefd4', 'mov', 'r3, r5'], ['0x2fefd6', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff028', 'target': '0x2fedac', 'contexts': [[['0x2ff008', 'push', '{r4, r5, r7, lr}'], ['0x2ff00a', 'mov', 'r4, r0'], ['0x2ff00c', 'add', 'r7, sp, #0'], ['0x2ff00e', 'cbz', 'r0, #0x2ff02e'], ['0x2ff010', 'movs', 'r0, #0x14'], ['0x2ff012', 'blx', '#0xdf4b8'], ['0x2ff016', 'mov', 'r1, r4'], ['0x2ff018', 'movs', 'r2, #0x14'], ['0x2ff01a', 'mov', 'r5, r0'], ['0x2ff01c', 'bl', '#0x2e81c8'], ['0x2ff020', 'movs', 'r0, #0'], ['0x2ff022', 'movs', 'r1, #0xd3'], ['0x2ff024', 'ldr', 'r2, [r4, #4]'], ['0x2ff026', 'ldr', 'r3, [r4, #8]'], ['0x2ff028', 'bl', '#0x2fedac']], [['0x2ff006', 'lsls', 'r1, r7, #2'], ['0x2ff008', 'push', '{r4, r5, r7, lr}'], ['0x2ff00a', 'mov', 'r4, r0'], ['0x2ff00c', 'add', 'r7, sp, #0'], ['0x2ff00e', 'cbz', 'r0, #0x2ff02e'], ['0x2ff010', 'movs', 'r0, #0x14'], ['0x2ff012', 'blx', '#0xdf4b8'], ['0x2ff016', 'mov', 'r1, r4'], ['0x2ff018', 'movs', 'r2, #0x14'], ['0x2ff01a', 'mov', 'r5, r0'], ['0x2ff01c', 'bl', '#0x2e81c8'], ['0x2ff020', 'movs', 'r0, #0'], ['0x2ff022', 'movs', 'r1, #0xd3'], ['0x2ff024', 'ldr', 'r2, [r4, #4]'], ['0x2ff026', 'ldr', 'r3, [r4, #8]'], ['0x2ff028', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff036', 'target': '0x2fedac', 'contexts': [[['0x2ff016', 'mov', 'r1, r4'], ['0x2ff018', 'movs', 'r2, #0x14'], ['0x2ff01a', 'mov', 'r5, r0'], ['0x2ff01c', 'bl', '#0x2e81c8'], ['0x2ff020', 'movs', 'r0, #0'], ['0x2ff022', 'movs', 'r1, #0xd3'], ['0x2ff024', 'ldr', 'r2, [r4, #4]'], ['0x2ff026', 'ldr', 'r3, [r4, #8]'], ['0x2ff028', 'bl', '#0x2fedac'], ['0x2ff02c', 'b', '#0x2ff048'], ['0x2ff02e', 'movs', 'r0, #1'], ['0x2ff030', 'movs', 'r1, #0xdd'], ['0x2ff032', 'mov', 'r2, r4'], ['0x2ff034', 'mov', 'r3, r4'], ['0x2ff036', 'bl', '#0x2fedac']], [['0x2ff014', 'orrs.w', 'r6, r2, r1, asr #16'], ['0x2ff018', 'movs', 'r2, #0x14'], ['0x2ff01a', 'mov', 'r5, r0'], ['0x2ff01c', 'bl', '#0x2e81c8'], ['0x2ff020', 'movs', 'r0, #0'], ['0x2ff022', 'movs', 'r1, #0xd3'], ['0x2ff024', 'ldr', 'r2, [r4, #4]'], ['0x2ff026', 'ldr', 'r3, [r4, #8]'], ['0x2ff028', 'bl', '#0x2fedac'], ['0x2ff02c', 'b', '#0x2ff048'], ['0x2ff02e', 'movs', 'r0, #1'], ['0x2ff030', 'movs', 'r1, #0xdd'], ['0x2ff032', 'mov', 'r2, r4'], ['0x2ff034', 'mov', 'r3, r4'], ['0x2ff036', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff07a', 'target': '0x2fedac', 'contexts': [[], [['0x2ff058', 'bl', '#0x35a5c8'], ['0x2ff05c', 'mov', 'r4, r0'], ['0x2ff05e', 'cbz', 'r0, #0x2ff072'], ['0x2ff060', 'ldr', 'r1, [pc, #0x54]'], ['0x2ff062', 'mov', 'r2, r5'], ['0x2ff064', 'blx', '#0xe0568'], ['0x2ff068', 'mov', 'r0, r4'], ['0x2ff06a', 'pop.w', '{r4, r5, r7, lr}'], ['0x2ff06e', 'b.w', '#0x35a5a4'], ['0x2ff072', 'movs', 'r0, #1'], ['0x2ff074', 'movs', 'r1, #0xed'], ['0x2ff076', 'mov', 'r2, r4'], ['0x2ff078', 'mov', 'r3, r4'], ['0x2ff07a', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff09c', 'target': '0x2fedac', 'contexts': [[['0x2ff07c', 'cdp2', 'p0, #9, c2, c7, c1, #0'], ['0x2ff080', 'movs', 'r1, #0xa'], ['0x2ff082', 'mov', 'r2, r4'], ['0x2ff084', 'ldr', 'r3, [pc, #0x34]'], ['0x2ff086', 'blx', '#0xdfea8'], ['0x2ff08a', 'ldr', 'r3, [r5]'], ['0x2ff08c', 'mov', 'r0, r5'], ['0x2ff08e', 'ldr', 'r3, [r3, #8]'], ['0x2ff090', 'blx', 'r3'], ['0x2ff092', 'pop', '{r4, r5, r7, pc}'], ['0x2ff094', 'movs', 'r0, #1'], ['0x2ff096', 'movs', 'r1, #0xf4'], ['0x2ff098', 'mov', 'r2, r5'], ['0x2ff09a', 'mov', 'r3, r5'], ['0x2ff09c', 'bl', '#0x2fedac']], [['0x2ff07a', 'bl', '#0x2fedac'], ['0x2ff07e', 'movs', 'r0, #1'], ['0x2ff080', 'movs', 'r1, #0xa'], ['0x2ff082', 'mov', 'r2, r4'], ['0x2ff084', 'ldr', 'r3, [pc, #0x34]'], ['0x2ff086', 'blx', '#0xdfea8'], ['0x2ff08a', 'ldr', 'r3, [r5]'], ['0x2ff08c', 'mov', 'r0, r5'], ['0x2ff08e', 'ldr', 'r3, [r3, #8]'], ['0x2ff090', 'blx', 'r3'], ['0x2ff092', 'pop', '{r4, r5, r7, pc}'], ['0x2ff094', 'movs', 'r0, #1'], ['0x2ff096', 'movs', 'r1, #0xf4'], ['0x2ff098', 'mov', 'r2, r5'], ['0x2ff09a', 'mov', 'r3, r5'], ['0x2ff09c', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff0ca', 'target': '0x2fede4', 'contexts': [[['0x2ff0aa', 'lsls', 'r0, r6'], ['0x2ff0ac', 'b.w', '#0xdfea4'], ['0x2ff0b0', 'stm', 'r0!, {r3, r5}'], ['0x2ff0b2', 'lsls', 'r1, r7, #2'], ['0x2ff0b4', 'asrs', 'r6, r4'], ['0x2ff0b6', 'lsls', 'r2, r2, #2'], ['0x2ff0b8', 'movs', 'r1, r0'], ['0x2ff0ba', 'asrs', 'r4, r0, #0x18'], ['0x2ff0bc', 'stm', 'r0!, {r1, r5, r6}'], ['0x2ff0be', 'lsls', 'r1, r7, #2'], ['0x2ff0c0', 'stm', 'r0!, {r3, r4, r7}'], ['0x2ff0c2', 'lsls', 'r1, r7, #2'], ['0x2ff0c4', 'push', '{r4, r7, lr}'], ['0x2ff0c6', 'sub', 'sp, #0xc'], ['0x2ff0c8', 'add', 'r7, sp, #8'], ['0x2ff0ca', 'bl', '#0x2fede4']], [['0x2ff0a8', 'pop.w', '{r4, r5, r7, lr}'], ['0x2ff0ac', 'b.w', '#0xdfea4'], ['0x2ff0b0', 'stm', 'r0!, {r3, r5}'], ['0x2ff0b2', 'lsls', 'r1, r7, #2'], ['0x2ff0b4', 'asrs', 'r6, r4'], ['0x2ff0b6', 'lsls', 'r2, r2, #2'], ['0x2ff0b8', 'movs', 'r1, r0'], ['0x2ff0ba', 'asrs', 'r4, r0, #0x18'], ['0x2ff0bc', 'stm', 'r0!, {r1, r5, r6}'], ['0x2ff0be', 'lsls', 'r1, r7, #2'], ['0x2ff0c0', 'stm', 'r0!, {r3, r4, r7}'], ['0x2ff0c2', 'lsls', 'r1, r7, #2'], ['0x2ff0c4', 'push', '{r4, r7, lr}'], ['0x2ff0c6', 'sub', 'sp, #0xc'], ['0x2ff0c8', 'add', 'r7, sp, #8'], ['0x2ff0ca', 'bl', '#0x2fede4']]]}
- {'site': '0x2ff0da', 'target': '0x2fedac', 'contexts': [[['0x2ff0ba', 'asrs', 'r4, r0, #0x18'], ['0x2ff0bc', 'stm', 'r0!, {r1, r5, r6}'], ['0x2ff0be', 'lsls', 'r1, r7, #2'], ['0x2ff0c0', 'stm', 'r0!, {r3, r4, r7}'], ['0x2ff0c2', 'lsls', 'r1, r7, #2'], ['0x2ff0c4', 'push', '{r4, r7, lr}'], ['0x2ff0c6', 'sub', 'sp, #0xc'], ['0x2ff0c8', 'add', 'r7, sp, #8'], ['0x2ff0ca', 'bl', '#0x2fede4'], ['0x2ff0ce', 'mov', 'r4, r0'], ['0x2ff0d0', 'cbz', 'r0, #0x2ff0ec'], ['0x2ff0d2', 'movs', 'r0, #1'], ['0x2ff0d4', 'movs', 'r1, #0x22'], ['0x2ff0d6', 'mov', 'r2, r4'], ['0x2ff0d8', 'movs', 'r3, #0'], ['0x2ff0da', 'bl', '#0x2fedac']], [['0x2ff0b8', 'movs', 'r1, r0'], ['0x2ff0ba', 'asrs', 'r4, r0, #0x18'], ['0x2ff0bc', 'stm', 'r0!, {r1, r5, r6}'], ['0x2ff0be', 'lsls', 'r1, r7, #2'], ['0x2ff0c0', 'stm', 'r0!, {r3, r4, r7}'], ['0x2ff0c2', 'lsls', 'r1, r7, #2'], ['0x2ff0c4', 'push', '{r4, r7, lr}'], ['0x2ff0c6', 'sub', 'sp, #0xc'], ['0x2ff0c8', 'add', 'r7, sp, #8'], ['0x2ff0ca', 'bl', '#0x2fede4'], ['0x2ff0ce', 'mov', 'r4, r0'], ['0x2ff0d0', 'cbz', 'r0, #0x2ff0ec'], ['0x2ff0d2', 'movs', 'r0, #1'], ['0x2ff0d4', 'movs', 'r1, #0x22'], ['0x2ff0d6', 'mov', 'r2, r4'], ['0x2ff0d8', 'movs', 'r3, #0'], ['0x2ff0da', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff0ec', 'target': '0x2fee04', 'contexts': [[['0x2ff0cc', 'cdp2', 'p6, #8, c4, c11, c4, #0'], ['0x2ff0d0', 'cbz', 'r0, #0x2ff0ec'], ['0x2ff0d2', 'movs', 'r0, #1'], ['0x2ff0d4', 'movs', 'r1, #0x22'], ['0x2ff0d6', 'mov', 'r2, r4'], ['0x2ff0d8', 'movs', 'r3, #0'], ['0x2ff0da', 'bl', '#0x2fedac'], ['0x2ff0de', 'movs', 'r0, #1'], ['0x2ff0e0', 'movs', 'r1, #0xa'], ['0x2ff0e2', 'movs', 'r2, #0'], ['0x2ff0e4', 'ldr', 'r3, [pc, #0x50]'], ['0x2ff0e6', 'str', 'r4, [sp]'], ['0x2ff0e8', 'blx', '#0xdfea8'], ['0x2ff0ec', 'bl', '#0x2fee04']], [['0x2ff0ca', 'bl', '#0x2fede4'], ['0x2ff0ce', 'mov', 'r4, r0'], ['0x2ff0d0', 'cbz', 'r0, #0x2ff0ec'], ['0x2ff0d2', 'movs', 'r0, #1'], ['0x2ff0d4', 'movs', 'r1, #0x22'], ['0x2ff0d6', 'mov', 'r2, r4'], ['0x2ff0d8', 'movs', 'r3, #0'], ['0x2ff0da', 'bl', '#0x2fedac'], ['0x2ff0de', 'movs', 'r0, #1'], ['0x2ff0e0', 'movs', 'r1, #0xa'], ['0x2ff0e2', 'movs', 'r2, #0'], ['0x2ff0e4', 'ldr', 'r3, [pc, #0x50]'], ['0x2ff0e6', 'str', 'r4, [sp]'], ['0x2ff0e8', 'blx', '#0xdfea8'], ['0x2ff0ec', 'bl', '#0x2fee04']]]}
- {'site': '0x2ff0fc', 'target': '0x2fedac', 'contexts': [[['0x2ff0dc', 'cdp2', 'p0, #6, c2, c7, c1, #0'], ['0x2ff0e0', 'movs', 'r1, #0xa'], ['0x2ff0e2', 'movs', 'r2, #0'], ['0x2ff0e4', 'ldr', 'r3, [pc, #0x50]'], ['0x2ff0e6', 'str', 'r4, [sp]'], ['0x2ff0e8', 'blx', '#0xdfea8'], ['0x2ff0ec', 'bl', '#0x2fee04'], ['0x2ff0f0', 'mov', 'r4, r0'], ['0x2ff0f2', 'cbz', 'r0, #0x2ff10e'], ['0x2ff0f4', 'movs', 'r0, #1'], ['0x2ff0f6', 'movs', 'r1, #0x29'], ['0x2ff0f8', 'mov', 'r2, r4'], ['0x2ff0fa', 'movs', 'r3, #0'], ['0x2ff0fc', 'bl', '#0x2fedac']], [['0x2ff0da', 'bl', '#0x2fedac'], ['0x2ff0de', 'movs', 'r0, #1'], ['0x2ff0e0', 'movs', 'r1, #0xa'], ['0x2ff0e2', 'movs', 'r2, #0'], ['0x2ff0e4', 'ldr', 'r3, [pc, #0x50]'], ['0x2ff0e6', 'str', 'r4, [sp]'], ['0x2ff0e8', 'blx', '#0xdfea8'], ['0x2ff0ec', 'bl', '#0x2fee04'], ['0x2ff0f0', 'mov', 'r4, r0'], ['0x2ff0f2', 'cbz', 'r0, #0x2ff10e'], ['0x2ff0f4', 'movs', 'r0, #1'], ['0x2ff0f6', 'movs', 'r1, #0x29'], ['0x2ff0f8', 'mov', 'r2, r4'], ['0x2ff0fa', 'movs', 'r3, #0'], ['0x2ff0fc', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff10e', 'target': '0x2fed8c', 'contexts': [[['0x2ff0ee', 'cdp2', 'p6, #8, c4, c10, c4, #0'], ['0x2ff0f2', 'cbz', 'r0, #0x2ff10e'], ['0x2ff0f4', 'movs', 'r0, #1'], ['0x2ff0f6', 'movs', 'r1, #0x29'], ['0x2ff0f8', 'mov', 'r2, r4'], ['0x2ff0fa', 'movs', 'r3, #0'], ['0x2ff0fc', 'bl', '#0x2fedac'], ['0x2ff100', 'movs', 'r0, #1'], ['0x2ff102', 'movs', 'r1, #0xa'], ['0x2ff104', 'movs', 'r2, #0'], ['0x2ff106', 'ldr', 'r3, [pc, #0x34]'], ['0x2ff108', 'str', 'r4, [sp]'], ['0x2ff10a', 'blx', '#0xdfea8'], ['0x2ff10e', 'bl', '#0x2fed8c']], [['0x2ff0ec', 'bl', '#0x2fee04'], ['0x2ff0f0', 'mov', 'r4, r0'], ['0x2ff0f2', 'cbz', 'r0, #0x2ff10e'], ['0x2ff0f4', 'movs', 'r0, #1'], ['0x2ff0f6', 'movs', 'r1, #0x29'], ['0x2ff0f8', 'mov', 'r2, r4'], ['0x2ff0fa', 'movs', 'r3, #0'], ['0x2ff0fc', 'bl', '#0x2fedac'], ['0x2ff100', 'movs', 'r0, #1'], ['0x2ff102', 'movs', 'r1, #0xa'], ['0x2ff104', 'movs', 'r2, #0'], ['0x2ff106', 'ldr', 'r3, [pc, #0x34]'], ['0x2ff108', 'str', 'r4, [sp]'], ['0x2ff10a', 'blx', '#0xdfea8'], ['0x2ff10e', 'bl', '#0x2fed8c']]]}
- {'site': '0x2ff11e', 'target': '0x2fedac', 'contexts': [[['0x2ff0fe', 'cdp2', 'p0, #5, c2, c6, c1, #0'], ['0x2ff102', 'movs', 'r1, #0xa'], ['0x2ff104', 'movs', 'r2, #0'], ['0x2ff106', 'ldr', 'r3, [pc, #0x34]'], ['0x2ff108', 'str', 'r4, [sp]'], ['0x2ff10a', 'blx', '#0xdfea8'], ['0x2ff10e', 'bl', '#0x2fed8c'], ['0x2ff112', 'mov', 'r4, r0'], ['0x2ff114', 'cbz', 'r0, #0x2ff130'], ['0x2ff116', 'movs', 'r0, #1'], ['0x2ff118', 'movs', 'r1, #0x30'], ['0x2ff11a', 'mov', 'r2, r4'], ['0x2ff11c', 'movs', 'r3, #0'], ['0x2ff11e', 'bl', '#0x2fedac']], [['0x2ff0fc', 'bl', '#0x2fedac'], ['0x2ff100', 'movs', 'r0, #1'], ['0x2ff102', 'movs', 'r1, #0xa'], ['0x2ff104', 'movs', 'r2, #0'], ['0x2ff106', 'ldr', 'r3, [pc, #0x34]'], ['0x2ff108', 'str', 'r4, [sp]'], ['0x2ff10a', 'blx', '#0xdfea8'], ['0x2ff10e', 'bl', '#0x2fed8c'], ['0x2ff112', 'mov', 'r4, r0'], ['0x2ff114', 'cbz', 'r0, #0x2ff130'], ['0x2ff116', 'movs', 'r0, #1'], ['0x2ff118', 'movs', 'r1, #0x30'], ['0x2ff11a', 'mov', 'r2, r4'], ['0x2ff11c', 'movs', 'r3, #0'], ['0x2ff11e', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff15e', 'target': '0x2fedac', 'contexts': [[['0x2ff13e', 'lsls', 'r1, r7, #2'], ['0x2ff140', 'stm', 'r1!, {r0, r3, r6}'], ['0x2ff142', 'lsls', 'r1, r7, #2'], ['0x2ff144', 'push', '{r4, r7, lr}'], ['0x2ff146', 'sub', 'sp, #0xc'], ['0x2ff148', 'ldr', 'r3, [pc, #0x78]'], ['0x2ff14a', 'add', 'r7, sp, #8'], ['0x2ff14c', 'ldr', 'r0, [r3]'], ['0x2ff14e', 'bl', '#0x2fed50'], ['0x2ff152', 'mov', 'r4, r0'], ['0x2ff154', 'cbz', 'r0, #0x2ff170'], ['0x2ff156', 'movs', 'r0, #1'], ['0x2ff158', 'movs', 'r1, #0x3f'], ['0x2ff15a', 'mov', 'r2, r4'], ['0x2ff15c', 'movs', 'r3, #0'], ['0x2ff15e', 'bl', '#0x2fedac']], [['0x2ff13c', 'stm', 'r1!, {r0, r2, r3}'], ['0x2ff13e', 'lsls', 'r1, r7, #2'], ['0x2ff140', 'stm', 'r1!, {r0, r3, r6}'], ['0x2ff142', 'lsls', 'r1, r7, #2'], ['0x2ff144', 'push', '{r4, r7, lr}'], ['0x2ff146', 'sub', 'sp, #0xc'], ['0x2ff148', 'ldr', 'r3, [pc, #0x78]'], ['0x2ff14a', 'add', 'r7, sp, #8'], ['0x2ff14c', 'ldr', 'r0, [r3]'], ['0x2ff14e', 'bl', '#0x2fed50'], ['0x2ff152', 'mov', 'r4, r0'], ['0x2ff154', 'cbz', 'r0, #0x2ff170'], ['0x2ff156', 'movs', 'r0, #1'], ['0x2ff158', 'movs', 'r1, #0x3f'], ['0x2ff15a', 'mov', 'r2, r4'], ['0x2ff15c', 'movs', 'r3, #0'], ['0x2ff15e', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff184', 'target': '0x2fedac', 'contexts': [[['0x2ff164', 'movs', 'r1, #0xa'], ['0x2ff166', 'movs', 'r2, #0'], ['0x2ff168', 'ldr', 'r3, [pc, #0x5c]'], ['0x2ff16a', 'str', 'r4, [sp]'], ['0x2ff16c', 'blx', '#0xdfea8'], ['0x2ff170', 'ldr', 'r3, [pc, #0x58]'], ['0x2ff172', 'ldr', 'r0, [r3]'], ['0x2ff174', 'bl', '#0x2fed64'], ['0x2ff178', 'mov', 'r4, r0'], ['0x2ff17a', 'cbz', 'r0, #0x2ff196'], ['0x2ff17c', 'movs', 'r0, #1'], ['0x2ff17e', 'movs', 'r1, #0x46'], ['0x2ff180', 'mov', 'r2, r4'], ['0x2ff182', 'movs', 'r3, #0'], ['0x2ff184', 'bl', '#0x2fedac']], [['0x2ff162', 'movs', 'r0, #1'], ['0x2ff164', 'movs', 'r1, #0xa'], ['0x2ff166', 'movs', 'r2, #0'], ['0x2ff168', 'ldr', 'r3, [pc, #0x5c]'], ['0x2ff16a', 'str', 'r4, [sp]'], ['0x2ff16c', 'blx', '#0xdfea8'], ['0x2ff170', 'ldr', 'r3, [pc, #0x58]'], ['0x2ff172', 'ldr', 'r0, [r3]'], ['0x2ff174', 'bl', '#0x2fed64'], ['0x2ff178', 'mov', 'r4, r0'], ['0x2ff17a', 'cbz', 'r0, #0x2ff196'], ['0x2ff17c', 'movs', 'r0, #1'], ['0x2ff17e', 'movs', 'r1, #0x46'], ['0x2ff180', 'mov', 'r2, r4'], ['0x2ff182', 'movs', 'r3, #0'], ['0x2ff184', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff1aa', 'target': '0x2fedac', 'contexts': [[['0x2ff18a', 'movs', 'r1, #0xa'], ['0x2ff18c', 'movs', 'r2, #0'], ['0x2ff18e', 'ldr', 'r3, [pc, #0x40]'], ['0x2ff190', 'str', 'r4, [sp]'], ['0x2ff192', 'blx', '#0xdfea8'], ['0x2ff196', 'ldr', 'r3, [pc, #0x3c]'], ['0x2ff198', 'ldr', 'r0, [r3]'], ['0x2ff19a', 'bl', '#0x2fed78'], ['0x2ff19e', 'mov', 'r4, r0'], ['0x2ff1a0', 'cbz', 'r0, #0x2ff1bc'], ['0x2ff1a2', 'movs', 'r0, #1'], ['0x2ff1a4', 'movs', 'r1, #0x4d'], ['0x2ff1a6', 'mov', 'r2, r4'], ['0x2ff1a8', 'movs', 'r3, #0'], ['0x2ff1aa', 'bl', '#0x2fedac']], [['0x2ff188', 'movs', 'r0, #1'], ['0x2ff18a', 'movs', 'r1, #0xa'], ['0x2ff18c', 'movs', 'r2, #0'], ['0x2ff18e', 'ldr', 'r3, [pc, #0x40]'], ['0x2ff190', 'str', 'r4, [sp]'], ['0x2ff192', 'blx', '#0xdfea8'], ['0x2ff196', 'ldr', 'r3, [pc, #0x3c]'], ['0x2ff198', 'ldr', 'r0, [r3]'], ['0x2ff19a', 'bl', '#0x2fed78'], ['0x2ff19e', 'mov', 'r4, r0'], ['0x2ff1a0', 'cbz', 'r0, #0x2ff1bc'], ['0x2ff1a2', 'movs', 'r0, #1'], ['0x2ff1a4', 'movs', 'r1, #0x4d'], ['0x2ff1a6', 'mov', 'r2, r4'], ['0x2ff1a8', 'movs', 'r3, #0'], ['0x2ff1aa', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff1fc', 'target': '0x2fedac', 'contexts': [[['0x2ff1dc', 'push', '{r4, r7, lr}'], ['0x2ff1de', 'sub', 'sp, #0xc'], ['0x2ff1e0', 'ldr', 'r0, [pc, #0x98]'], ['0x2ff1e2', 'add', 'r7, sp, #8'], ['0x2ff1e4', 'movs', 'r1, #2'], ['0x2ff1e6', 'bl', '#0x35a5c8'], ['0x2ff1ea', 'mov', 'r4, r0'], ['0x2ff1ec', 'cbz', 'r0, #0x2ff1f4'], ['0x2ff1ee', 'bl', '#0x35a5a4'], ['0x2ff1f2', 'b', '#0x2ff20c'], ['0x2ff1f4', 'movs', 'r0, #1'], ['0x2ff1f6', 'movs', 'r1, #0x62'], ['0x2ff1f8', 'mov', 'r2, r4'], ['0x2ff1fa', 'mov', 'r3, r4'], ['0x2ff1fc', 'bl', '#0x2fedac']], [['0x2ff1da', 'lsls', 'r1, r7, #2'], ['0x2ff1dc', 'push', '{r4, r7, lr}'], ['0x2ff1de', 'sub', 'sp, #0xc'], ['0x2ff1e0', 'ldr', 'r0, [pc, #0x98]'], ['0x2ff1e2', 'add', 'r7, sp, #8'], ['0x2ff1e4', 'movs', 'r1, #2'], ['0x2ff1e6', 'bl', '#0x35a5c8'], ['0x2ff1ea', 'mov', 'r4, r0'], ['0x2ff1ec', 'cbz', 'r0, #0x2ff1f4'], ['0x2ff1ee', 'bl', '#0x35a5a4'], ['0x2ff1f2', 'b', '#0x2ff20c'], ['0x2ff1f4', 'movs', 'r0, #1'], ['0x2ff1f6', 'movs', 'r1, #0x62'], ['0x2ff1f8', 'mov', 'r2, r4'], ['0x2ff1fa', 'mov', 'r3, r4'], ['0x2ff1fc', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff20c', 'target': '0x2fede4', 'contexts': [[['0x2ff1ec', 'cbz', 'r0, #0x2ff1f4'], ['0x2ff1ee', 'bl', '#0x35a5a4'], ['0x2ff1f2', 'b', '#0x2ff20c'], ['0x2ff1f4', 'movs', 'r0, #1'], ['0x2ff1f6', 'movs', 'r1, #0x62'], ['0x2ff1f8', 'mov', 'r2, r4'], ['0x2ff1fa', 'mov', 'r3, r4'], ['0x2ff1fc', 'bl', '#0x2fedac'], ['0x2ff200', 'movs', 'r0, #1'], ['0x2ff202', 'movs', 'r1, #0xa'], ['0x2ff204', 'mov', 'r2, r4'], ['0x2ff206', 'ldr', 'r3, [pc, #0x78]'], ['0x2ff208', 'blx', '#0xdfea8'], ['0x2ff20c', 'bl', '#0x2fede4']], [['0x2ff1ea', 'mov', 'r4, r0'], ['0x2ff1ec', 'cbz', 'r0, #0x2ff1f4'], ['0x2ff1ee', 'bl', '#0x35a5a4'], ['0x2ff1f2', 'b', '#0x2ff20c'], ['0x2ff1f4', 'movs', 'r0, #1'], ['0x2ff1f6', 'movs', 'r1, #0x62'], ['0x2ff1f8', 'mov', 'r2, r4'], ['0x2ff1fa', 'mov', 'r3, r4'], ['0x2ff1fc', 'bl', '#0x2fedac'], ['0x2ff200', 'movs', 'r0, #1'], ['0x2ff202', 'movs', 'r1, #0xa'], ['0x2ff204', 'mov', 'r2, r4'], ['0x2ff206', 'ldr', 'r3, [pc, #0x78]'], ['0x2ff208', 'blx', '#0xdfea8'], ['0x2ff20c', 'bl', '#0x2fede4']]]}
- {'site': '0x2ff21c', 'target': '0x2fedac', 'contexts': [[['0x2ff1fc', 'bl', '#0x2fedac'], ['0x2ff200', 'movs', 'r0, #1'], ['0x2ff202', 'movs', 'r1, #0xa'], ['0x2ff204', 'mov', 'r2, r4'], ['0x2ff206', 'ldr', 'r3, [pc, #0x78]'], ['0x2ff208', 'blx', '#0xdfea8'], ['0x2ff20c', 'bl', '#0x2fede4'], ['0x2ff210', 'mov', 'r4, r0'], ['0x2ff212', 'cbz', 'r0, #0x2ff22e'], ['0x2ff214', 'movs', 'r0, #1'], ['0x2ff216', 'movs', 'r1, #0x69'], ['0x2ff218', 'mov', 'r2, r4'], ['0x2ff21a', 'movs', 'r3, #0'], ['0x2ff21c', 'bl', '#0x2fedac']], [['0x2ff1fa', 'mov', 'r3, r4'], ['0x2ff1fc', 'bl', '#0x2fedac'], ['0x2ff200', 'movs', 'r0, #1'], ['0x2ff202', 'movs', 'r1, #0xa'], ['0x2ff204', 'mov', 'r2, r4'], ['0x2ff206', 'ldr', 'r3, [pc, #0x78]'], ['0x2ff208', 'blx', '#0xdfea8'], ['0x2ff20c', 'bl', '#0x2fede4'], ['0x2ff210', 'mov', 'r4, r0'], ['0x2ff212', 'cbz', 'r0, #0x2ff22e'], ['0x2ff214', 'movs', 'r0, #1'], ['0x2ff216', 'movs', 'r1, #0x69'], ['0x2ff218', 'mov', 'r2, r4'], ['0x2ff21a', 'movs', 'r3, #0'], ['0x2ff21c', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff22e', 'target': '0x2fee04', 'contexts': [[['0x2ff20e', 'stc2l', 'p6, c4, [sl, #0x10]!'], ['0x2ff212', 'cbz', 'r0, #0x2ff22e'], ['0x2ff214', 'movs', 'r0, #1'], ['0x2ff216', 'movs', 'r1, #0x69'], ['0x2ff218', 'mov', 'r2, r4'], ['0x2ff21a', 'movs', 'r3, #0'], ['0x2ff21c', 'bl', '#0x2fedac'], ['0x2ff220', 'movs', 'r0, #1'], ['0x2ff222', 'movs', 'r1, #0xa'], ['0x2ff224', 'movs', 'r2, #0'], ['0x2ff226', 'ldr', 'r3, [pc, #0x5c]'], ['0x2ff228', 'str', 'r4, [sp]'], ['0x2ff22a', 'blx', '#0xdfea8'], ['0x2ff22e', 'bl', '#0x2fee04']], [['0x2ff20c', 'bl', '#0x2fede4'], ['0x2ff210', 'mov', 'r4, r0'], ['0x2ff212', 'cbz', 'r0, #0x2ff22e'], ['0x2ff214', 'movs', 'r0, #1'], ['0x2ff216', 'movs', 'r1, #0x69'], ['0x2ff218', 'mov', 'r2, r4'], ['0x2ff21a', 'movs', 'r3, #0'], ['0x2ff21c', 'bl', '#0x2fedac'], ['0x2ff220', 'movs', 'r0, #1'], ['0x2ff222', 'movs', 'r1, #0xa'], ['0x2ff224', 'movs', 'r2, #0'], ['0x2ff226', 'ldr', 'r3, [pc, #0x5c]'], ['0x2ff228', 'str', 'r4, [sp]'], ['0x2ff22a', 'blx', '#0xdfea8'], ['0x2ff22e', 'bl', '#0x2fee04']]]}
- {'site': '0x2ff23e', 'target': '0x2fedac', 'contexts': [[['0x2ff21e', 'stc2l', 'p0, c2, [r6, #4]'], ['0x2ff222', 'movs', 'r1, #0xa'], ['0x2ff224', 'movs', 'r2, #0'], ['0x2ff226', 'ldr', 'r3, [pc, #0x5c]'], ['0x2ff228', 'str', 'r4, [sp]'], ['0x2ff22a', 'blx', '#0xdfea8'], ['0x2ff22e', 'bl', '#0x2fee04'], ['0x2ff232', 'mov', 'r4, r0'], ['0x2ff234', 'cbz', 'r0, #0x2ff250'], ['0x2ff236', 'movs', 'r0, #1'], ['0x2ff238', 'movs', 'r1, #0x70'], ['0x2ff23a', 'mov', 'r2, r4'], ['0x2ff23c', 'movs', 'r3, #0'], ['0x2ff23e', 'bl', '#0x2fedac']], [['0x2ff21c', 'bl', '#0x2fedac'], ['0x2ff220', 'movs', 'r0, #1'], ['0x2ff222', 'movs', 'r1, #0xa'], ['0x2ff224', 'movs', 'r2, #0'], ['0x2ff226', 'ldr', 'r3, [pc, #0x5c]'], ['0x2ff228', 'str', 'r4, [sp]'], ['0x2ff22a', 'blx', '#0xdfea8'], ['0x2ff22e', 'bl', '#0x2fee04'], ['0x2ff232', 'mov', 'r4, r0'], ['0x2ff234', 'cbz', 'r0, #0x2ff250'], ['0x2ff236', 'movs', 'r0, #1'], ['0x2ff238', 'movs', 'r1, #0x70'], ['0x2ff23a', 'mov', 'r2, r4'], ['0x2ff23c', 'movs', 'r3, #0'], ['0x2ff23e', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff250', 'target': '0x2fed8c', 'contexts': [[['0x2ff230', 'stc2l', 'p6, c4, [sb, #0x10]!'], ['0x2ff234', 'cbz', 'r0, #0x2ff250'], ['0x2ff236', 'movs', 'r0, #1'], ['0x2ff238', 'movs', 'r1, #0x70'], ['0x2ff23a', 'mov', 'r2, r4'], ['0x2ff23c', 'movs', 'r3, #0'], ['0x2ff23e', 'bl', '#0x2fedac'], ['0x2ff242', 'movs', 'r0, #1'], ['0x2ff244', 'movs', 'r1, #0xa'], ['0x2ff246', 'movs', 'r2, #0'], ['0x2ff248', 'ldr', 'r3, [pc, #0x3c]'], ['0x2ff24a', 'str', 'r4, [sp]'], ['0x2ff24c', 'blx', '#0xdfea8'], ['0x2ff250', 'bl', '#0x2fed8c']], [['0x2ff22e', 'bl', '#0x2fee04'], ['0x2ff232', 'mov', 'r4, r0'], ['0x2ff234', 'cbz', 'r0, #0x2ff250'], ['0x2ff236', 'movs', 'r0, #1'], ['0x2ff238', 'movs', 'r1, #0x70'], ['0x2ff23a', 'mov', 'r2, r4'], ['0x2ff23c', 'movs', 'r3, #0'], ['0x2ff23e', 'bl', '#0x2fedac'], ['0x2ff242', 'movs', 'r0, #1'], ['0x2ff244', 'movs', 'r1, #0xa'], ['0x2ff246', 'movs', 'r2, #0'], ['0x2ff248', 'ldr', 'r3, [pc, #0x3c]'], ['0x2ff24a', 'str', 'r4, [sp]'], ['0x2ff24c', 'blx', '#0xdfea8'], ['0x2ff250', 'bl', '#0x2fed8c']]]}
- {'site': '0x2ff260', 'target': '0x2fedac', 'contexts': [[['0x2ff240', 'ldc2', 'p0, c2, [r5, #4]!'], ['0x2ff244', 'movs', 'r1, #0xa'], ['0x2ff246', 'movs', 'r2, #0'], ['0x2ff248', 'ldr', 'r3, [pc, #0x3c]'], ['0x2ff24a', 'str', 'r4, [sp]'], ['0x2ff24c', 'blx', '#0xdfea8'], ['0x2ff250', 'bl', '#0x2fed8c'], ['0x2ff254', 'mov', 'r4, r0'], ['0x2ff256', 'cbz', 'r0, #0x2ff272'], ['0x2ff258', 'movs', 'r0, #1'], ['0x2ff25a', 'movs', 'r1, #0x77'], ['0x2ff25c', 'mov', 'r2, r4'], ['0x2ff25e', 'movs', 'r3, #0'], ['0x2ff260', 'bl', '#0x2fedac']], [['0x2ff23e', 'bl', '#0x2fedac'], ['0x2ff242', 'movs', 'r0, #1'], ['0x2ff244', 'movs', 'r1, #0xa'], ['0x2ff246', 'movs', 'r2, #0'], ['0x2ff248', 'ldr', 'r3, [pc, #0x3c]'], ['0x2ff24a', 'str', 'r4, [sp]'], ['0x2ff24c', 'blx', '#0xdfea8'], ['0x2ff250', 'bl', '#0x2fed8c'], ['0x2ff254', 'mov', 'r4, r0'], ['0x2ff256', 'cbz', 'r0, #0x2ff272'], ['0x2ff258', 'movs', 'r0, #1'], ['0x2ff25a', 'movs', 'r1, #0x77'], ['0x2ff25c', 'mov', 'r2, r4'], ['0x2ff25e', 'movs', 'r3, #0'], ['0x2ff260', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff2aa', 'target': '0x2fedac', 'contexts': [[['0x2ff28a', 'lsls', 'r1, r7, #2'], ['0x2ff28c', 'stm', 'r2!, {r1, r3, r4, r7}'], ['0x2ff28e', 'lsls', 'r1, r7, #2'], ['0x2ff290', 'push', '{r4, r7, lr}'], ['0x2ff292', 'sub', 'sp, #0xc'], ['0x2ff294', 'ldr', 'r3, [pc, #0x78]'], ['0x2ff296', 'add', 'r7, sp, #8'], ['0x2ff298', 'ldr', 'r0, [r3]'], ['0x2ff29a', 'bl', '#0x2fed50'], ['0x2ff29e', 'mov', 'r4, r0'], ['0x2ff2a0', 'cbz', 'r0, #0x2ff2bc'], ['0x2ff2a2', 'movs', 'r0, #1'], ['0x2ff2a4', 'movs', 'r1, #0x86'], ['0x2ff2a6', 'mov', 'r2, r4'], ['0x2ff2a8', 'movs', 'r3, #0'], ['0x2ff2aa', 'bl', '#0x2fedac']], [['0x2ff288', 'stm', 'r2!, {r1, r5, r6}'], ['0x2ff28a', 'lsls', 'r1, r7, #2'], ['0x2ff28c', 'stm', 'r2!, {r1, r3, r4, r7}'], ['0x2ff28e', 'lsls', 'r1, r7, #2'], ['0x2ff290', 'push', '{r4, r7, lr}'], ['0x2ff292', 'sub', 'sp, #0xc'], ['0x2ff294', 'ldr', 'r3, [pc, #0x78]'], ['0x2ff296', 'add', 'r7, sp, #8'], ['0x2ff298', 'ldr', 'r0, [r3]'], ['0x2ff29a', 'bl', '#0x2fed50'], ['0x2ff29e', 'mov', 'r4, r0'], ['0x2ff2a0', 'cbz', 'r0, #0x2ff2bc'], ['0x2ff2a2', 'movs', 'r0, #1'], ['0x2ff2a4', 'movs', 'r1, #0x86'], ['0x2ff2a6', 'mov', 'r2, r4'], ['0x2ff2a8', 'movs', 'r3, #0'], ['0x2ff2aa', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff2d0', 'target': '0x2fedac', 'contexts': [[['0x2ff2b0', 'movs', 'r1, #0xa'], ['0x2ff2b2', 'movs', 'r2, #0'], ['0x2ff2b4', 'ldr', 'r3, [pc, #0x5c]'], ['0x2ff2b6', 'str', 'r4, [sp]'], ['0x2ff2b8', 'blx', '#0xdfea8'], ['0x2ff2bc', 'ldr', 'r3, [pc, #0x58]'], ['0x2ff2be', 'ldr', 'r0, [r3]'], ['0x2ff2c0', 'bl', '#0x2fed64'], ['0x2ff2c4', 'mov', 'r4, r0'], ['0x2ff2c6', 'cbz', 'r0, #0x2ff2e2'], ['0x2ff2c8', 'movs', 'r0, #1'], ['0x2ff2ca', 'movs', 'r1, #0x8d'], ['0x2ff2cc', 'mov', 'r2, r4'], ['0x2ff2ce', 'movs', 'r3, #0'], ['0x2ff2d0', 'bl', '#0x2fedac']], [['0x2ff2ae', 'movs', 'r0, #1'], ['0x2ff2b0', 'movs', 'r1, #0xa'], ['0x2ff2b2', 'movs', 'r2, #0'], ['0x2ff2b4', 'ldr', 'r3, [pc, #0x5c]'], ['0x2ff2b6', 'str', 'r4, [sp]'], ['0x2ff2b8', 'blx', '#0xdfea8'], ['0x2ff2bc', 'ldr', 'r3, [pc, #0x58]'], ['0x2ff2be', 'ldr', 'r0, [r3]'], ['0x2ff2c0', 'bl', '#0x2fed64'], ['0x2ff2c4', 'mov', 'r4, r0'], ['0x2ff2c6', 'cbz', 'r0, #0x2ff2e2'], ['0x2ff2c8', 'movs', 'r0, #1'], ['0x2ff2ca', 'movs', 'r1, #0x8d'], ['0x2ff2cc', 'mov', 'r2, r4'], ['0x2ff2ce', 'movs', 'r3, #0'], ['0x2ff2d0', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff2f6', 'target': '0x2fedac', 'contexts': [[['0x2ff2d6', 'movs', 'r1, #0xa'], ['0x2ff2d8', 'movs', 'r2, #0'], ['0x2ff2da', 'ldr', 'r3, [pc, #0x40]'], ['0x2ff2dc', 'str', 'r4, [sp]'], ['0x2ff2de', 'blx', '#0xdfea8'], ['0x2ff2e2', 'ldr', 'r3, [pc, #0x3c]'], ['0x2ff2e4', 'ldr', 'r0, [r3]'], ['0x2ff2e6', 'bl', '#0x2fed78'], ['0x2ff2ea', 'mov', 'r4, r0'], ['0x2ff2ec', 'cbz', 'r0, #0x2ff308'], ['0x2ff2ee', 'movs', 'r0, #1'], ['0x2ff2f0', 'movs', 'r1, #0x94'], ['0x2ff2f2', 'mov', 'r2, r4'], ['0x2ff2f4', 'movs', 'r3, #0'], ['0x2ff2f6', 'bl', '#0x2fedac']], [['0x2ff2d4', 'movs', 'r0, #1'], ['0x2ff2d6', 'movs', 'r1, #0xa'], ['0x2ff2d8', 'movs', 'r2, #0'], ['0x2ff2da', 'ldr', 'r3, [pc, #0x40]'], ['0x2ff2dc', 'str', 'r4, [sp]'], ['0x2ff2de', 'blx', '#0xdfea8'], ['0x2ff2e2', 'ldr', 'r3, [pc, #0x3c]'], ['0x2ff2e4', 'ldr', 'r0, [r3]'], ['0x2ff2e6', 'bl', '#0x2fed78'], ['0x2ff2ea', 'mov', 'r4, r0'], ['0x2ff2ec', 'cbz', 'r0, #0x2ff308'], ['0x2ff2ee', 'movs', 'r0, #1'], ['0x2ff2f0', 'movs', 'r1, #0x94'], ['0x2ff2f2', 'mov', 'r2, r4'], ['0x2ff2f4', 'movs', 'r3, #0'], ['0x2ff2f6', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff344', 'target': '0x2fedac', 'contexts': [[['0x2ff324', 'stm', 'r3!, {r0, r1, r6}'], ['0x2ff326', 'lsls', 'r1, r7, #2'], ['0x2ff328', 'cmp', 'r0, #1'], ['0x2ff32a', 'push', '{r4, r7, lr}'], ['0x2ff32c', 'sub', 'sp, #0x14'], ['0x2ff32e', 'mov', 'r4, r0'], ['0x2ff330', 'add', 'r7, sp, #8'], ['0x2ff332', 'beq', '#0x2ff36e'], ['0x2ff334', 'blo', '#0x2ff33c'], ['0x2ff336', 'cmp', 'r0, #2'], ['0x2ff338', 'bne', '#0x2ff3d8'], ['0x2ff33a', 'b', '#0x2ff3a0'], ['0x2ff33c', 'movs', 'r0, #0'], ['0x2ff33e', 'movs', 'r1, #0xa3'], ['0x2ff340', 'mov', 'r2, r0'], ['0x2ff342', 'mov', 'r3, r0'], ['0x2ff344', 'bl', '#0x2fedac']], [['0x2ff322', 'lsls', 'r7, r6, #3'], ['0x2ff324', 'stm', 'r3!, {r0, r1, r6}'], ['0x2ff326', 'lsls', 'r1, r7, #2'], ['0x2ff328', 'cmp', 'r0, #1'], ['0x2ff32a', 'push', '{r4, r7, lr}'], ['0x2ff32c', 'sub', 'sp, #0x14'], ['0x2ff32e', 'mov', 'r4, r0'], ['0x2ff330', 'add', 'r7, sp, #8'], ['0x2ff332', 'beq', '#0x2ff36e'], ['0x2ff334', 'blo', '#0x2ff33c'], ['0x2ff336', 'cmp', 'r0, #2'], ['0x2ff338', 'bne', '#0x2ff3d8'], ['0x2ff33a', 'b', '#0x2ff3a0'], ['0x2ff33c', 'movs', 'r0, #0'], ['0x2ff33e', 'movs', 'r1, #0xa3'], ['0x2ff340', 'mov', 'r2, r0'], ['0x2ff342', 'mov', 'r3, r0'], ['0x2ff344', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff376', 'target': '0x2fedac', 'contexts': [[['0x2ff356', 'cmp', 'r0, #0'], ['0x2ff358', 'bne', '#0x2ff3f0'], ['0x2ff35a', 'ldr', 'r1, [r7, #4]'], ['0x2ff35c', 'ldr', 'r3, [pc, #0xb8]'], ['0x2ff35e', 'ldr', 'r0, [pc, #0xb4]'], ['0x2ff360', 'stm.w', 'r1, {r3, r4}'], ['0x2ff364', 'blx', '#0xe33d4'], ['0x2ff368', 'mov', 'r4, r0'], ['0x2ff36a', 'ldr', 'r0, [pc, #0xa8]'], ['0x2ff36c', 'b', '#0x2ff3ce'], ['0x2ff36e', 'movs', 'r0, #0'], ['0x2ff370', 'movs', 'r1, #0xad'], ['0x2ff372', 'mov', 'r2, r0'], ['0x2ff374', 'mov', 'r3, r0'], ['0x2ff376', 'bl', '#0x2fedac']], [['0x2ff354', 'mov', 'r4, r0'], ['0x2ff356', 'cmp', 'r0, #0'], ['0x2ff358', 'bne', '#0x2ff3f0'], ['0x2ff35a', 'ldr', 'r1, [r7, #4]'], ['0x2ff35c', 'ldr', 'r3, [pc, #0xb8]'], ['0x2ff35e', 'ldr', 'r0, [pc, #0xb4]'], ['0x2ff360', 'stm.w', 'r1, {r3, r4}'], ['0x2ff364', 'blx', '#0xe33d4'], ['0x2ff368', 'mov', 'r4, r0'], ['0x2ff36a', 'ldr', 'r0, [pc, #0xa8]'], ['0x2ff36c', 'b', '#0x2ff3ce'], ['0x2ff36e', 'movs', 'r0, #0'], ['0x2ff370', 'movs', 'r1, #0xad'], ['0x2ff372', 'mov', 'r2, r0'], ['0x2ff374', 'mov', 'r3, r0'], ['0x2ff376', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff3a8', 'target': '0x2fedac', 'contexts': [[['0x2ff388', 'cmp', 'r0, #0'], ['0x2ff38a', 'bne', '#0x2ff3f0'], ['0x2ff38c', 'ldr', 'r1, [r7, #4]'], ['0x2ff38e', 'ldr', 'r3, [pc, #0x88]'], ['0x2ff390', 'ldr', 'r0, [pc, #0x88]'], ['0x2ff392', 'stm.w', 'r1, {r3, r4}'], ['0x2ff396', 'blx', '#0xe33d4'], ['0x2ff39a', 'mov', 'r4, r0'], ['0x2ff39c', 'ldr', 'r0, [pc, #0x7c]'], ['0x2ff39e', 'b', '#0x2ff3ce'], ['0x2ff3a0', 'movs', 'r0, #0'], ['0x2ff3a2', 'movs', 'r1, #0xb2'], ['0x2ff3a4', 'mov', 'r2, r0'], ['0x2ff3a6', 'mov', 'r3, r0'], ['0x2ff3a8', 'bl', '#0x2fedac']], [['0x2ff386', 'mov', 'r4, r0'], ['0x2ff388', 'cmp', 'r0, #0'], ['0x2ff38a', 'bne', '#0x2ff3f0'], ['0x2ff38c', 'ldr', 'r1, [r7, #4]'], ['0x2ff38e', 'ldr', 'r3, [pc, #0x88]'], ['0x2ff390', 'ldr', 'r0, [pc, #0x88]'], ['0x2ff392', 'stm.w', 'r1, {r3, r4}'], ['0x2ff396', 'blx', '#0xe33d4'], ['0x2ff39a', 'mov', 'r4, r0'], ['0x2ff39c', 'ldr', 'r0, [pc, #0x7c]'], ['0x2ff39e', 'b', '#0x2ff3ce'], ['0x2ff3a0', 'movs', 'r0, #0'], ['0x2ff3a2', 'movs', 'r1, #0xb2'], ['0x2ff3a4', 'mov', 'r2, r0'], ['0x2ff3a6', 'mov', 'r3, r0'], ['0x2ff3a8', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff3e0', 'target': '0x2fedac', 'contexts': [[['0x2ff3c0', 'ldr', 'r0, [pc, #0x5c]'], ['0x2ff3c2', 'stm.w', 'r1, {r3, r4}'], ['0x2ff3c6', 'blx', '#0xe33d4'], ['0x2ff3ca', 'mov', 'r4, r0'], ['0x2ff3cc', 'ldr', 'r0, [pc, #0x50]'], ['0x2ff3ce', 'ldr', 'r1, [r7, #4]'], ['0x2ff3d0', 'blx', '#0xe5560'], ['0x2ff3d4', 'cbz', 'r4, #0x2ff40a'], ['0x2ff3d6', 'b', '#0x2ff3f0'], ['0x2ff3d8', 'movs', 'r0, #1'], ['0x2ff3da', 'movs', 'r1, #0xb6'], ['0x2ff3dc', 'mov', 'r2, r4'], ['0x2ff3de', 'movs', 'r3, #0'], ['0x2ff3e0', 'bl', '#0x2fedac']], [['0x2ff3be', 'ldr', 'r3, [pc, #0x58]'], ['0x2ff3c0', 'ldr', 'r0, [pc, #0x5c]'], ['0x2ff3c2', 'stm.w', 'r1, {r3, r4}'], ['0x2ff3c6', 'blx', '#0xe33d4'], ['0x2ff3ca', 'mov', 'r4, r0'], ['0x2ff3cc', 'ldr', 'r0, [pc, #0x50]'], ['0x2ff3ce', 'ldr', 'r1, [r7, #4]'], ['0x2ff3d0', 'blx', '#0xe5560'], ['0x2ff3d4', 'cbz', 'r4, #0x2ff40a'], ['0x2ff3d6', 'b', '#0x2ff3f0'], ['0x2ff3d8', 'movs', 'r0, #1'], ['0x2ff3da', 'movs', 'r1, #0xb6'], ['0x2ff3dc', 'mov', 'r2, r4'], ['0x2ff3de', 'movs', 'r3, #0'], ['0x2ff3e0', 'bl', '#0x2fedac']]]}
- {'site': '0x2ff3f8', 'target': '0x2fedac', 'contexts': [[['0x2ff3d8', 'movs', 'r0, #1'], ['0x2ff3da', 'movs', 'r1, #0xb6'], ['0x2ff3dc', 'mov', 'r2, r4'], ['0x2ff3de', 'movs', 'r3, #0'], ['0x2ff3e0', 'bl', '#0x2fedac'], ['0x2ff3e4', 'str', 'r4, [sp]'], ['0x2ff3e6', 'movs', 'r0, #1'], ['0x2ff3e8', 'movs', 'r1, #0xa'], ['0x2ff3ea', 'movs', 'r2, #0'], ['0x2ff3ec', 'ldr', 'r3, [pc, #0x34]'], ['0x2ff3ee', 'b', '#0x2ff406'], ['0x2ff3f0', 'movs', 'r0, #1'], ['0x2ff3f2', 'movs', 'r1, #0xbd'], ['0x2ff3f4', 'mov', 'r2, r4'], ['0x2ff3f6', 'movs', 'r3, #0'], ['0x2ff3f8', 'bl', '#0x2fedac']], [['0x2ff3d6', 'b', '#0x2ff3f0'], ['0x2ff3d8', 'movs', 'r0, #1'], ['0x2ff3da', 'movs', 'r1, #0xb6'], ['0x2ff3dc', 'mov', 'r2, r4'], ['0x2ff3de', 'movs', 'r3, #0'], ['0x2ff3e0', 'bl', '#0x2fedac'], ['0x2ff3e4', 'str', 'r4, [sp]'], ['0x2ff3e6', 'movs', 'r0, #1'], ['0x2ff3e8', 'movs', 'r1, #0xa'], ['0x2ff3ea', 'movs', 'r2, #0'], ['0x2ff3ec', 'ldr', 'r3, [pc, #0x34]'], ['0x2ff3ee', 'b', '#0x2ff406'], ['0x2ff3f0', 'movs', 'r0, #1'], ['0x2ff3f2', 'movs', 'r1, #0xbd'], ['0x2ff3f4', 'mov', 'r2, r4'], ['0x2ff3f6', 'movs', 'r3, #0'], ['0x2ff3f8', 'bl', '#0x2fedac']]]}
- {'site': '0x3053f6', 'target': '0x3295b8', 'contexts': [[['0x3053d6', 'vrhadd.s8', 'd31, d8, d7'], ['0x3053da', 'lsls', 'r0, r1, #0x1c'], ['0x3053dc', 'mov', 'sp, r7'], ['0x3053de', 'pop', '{r7, pc}'], ['0x3053e0', 'mov', 'r0, r7'], ['0x3053e2', 'blx', '#0xe2268'], ['0x3053e6', 'blx', '#0xe08cc'], ['0x3053ea', 'nop', ''], ['0x3053ec', 'adds', 'r2, #0xe4'], ['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8']], [['0x3053d4', 'blx', '#0xe2268'], ['0x3053d8', 'add.w', 'r7, r7, #8'], ['0x3053dc', 'mov', 'sp, r7'], ['0x3053de', 'pop', '{r7, pc}'], ['0x3053e0', 'mov', 'r0, r7'], ['0x3053e2', 'blx', '#0xe2268'], ['0x3053e6', 'blx', '#0xe08cc'], ['0x3053ea', 'nop', ''], ['0x3053ec', 'adds', 'r2, #0xe4'], ['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8']]]}
- {'site': '0x3053fa', 'target': '0x3135a4', 'contexts': [[['0x3053da', 'lsls', 'r0, r1, #0x1c'], ['0x3053dc', 'mov', 'sp, r7'], ['0x3053de', 'pop', '{r7, pc}'], ['0x3053e0', 'mov', 'r0, r7'], ['0x3053e2', 'blx', '#0xe2268'], ['0x3053e6', 'blx', '#0xe08cc'], ['0x3053ea', 'nop', ''], ['0x3053ec', 'adds', 'r2, #0xe4'], ['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4']], [['0x3053d8', 'add.w', 'r7, r7, #8'], ['0x3053dc', 'mov', 'sp, r7'], ['0x3053de', 'pop', '{r7, pc}'], ['0x3053e0', 'mov', 'r0, r7'], ['0x3053e2', 'blx', '#0xe2268'], ['0x3053e6', 'blx', '#0xe08cc'], ['0x3053ea', 'nop', ''], ['0x3053ec', 'adds', 'r2, #0xe4'], ['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4']]]}
- {'site': '0x3053fe', 'target': '0x3157f4', 'contexts': [[['0x3053de', 'pop', '{r7, pc}'], ['0x3053e0', 'mov', 'r0, r7'], ['0x3053e2', 'blx', '#0xe2268'], ['0x3053e6', 'blx', '#0xe08cc'], ['0x3053ea', 'nop', ''], ['0x3053ec', 'adds', 'r2, #0xe4'], ['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4']], [['0x3053dc', 'mov', 'sp, r7'], ['0x3053de', 'pop', '{r7, pc}'], ['0x3053e0', 'mov', 'r0, r7'], ['0x3053e2', 'blx', '#0xe2268'], ['0x3053e6', 'blx', '#0xe08cc'], ['0x3053ea', 'nop', ''], ['0x3053ec', 'adds', 'r2, #0xe4'], ['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4']]]}
- {'site': '0x305402', 'target': '0x2ff0c4', 'contexts': [[['0x3053e2', 'blx', '#0xe2268'], ['0x3053e6', 'blx', '#0xe08cc'], ['0x3053ea', 'nop', ''], ['0x3053ec', 'adds', 'r2, #0xe4'], ['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4'], ['0x305402', 'bl', '#0x2ff0c4']], [['0x3053e0', 'mov', 'r0, r7'], ['0x3053e2', 'blx', '#0xe2268'], ['0x3053e6', 'blx', '#0xe08cc'], ['0x3053ea', 'nop', ''], ['0x3053ec', 'adds', 'r2, #0xe4'], ['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4'], ['0x305402', 'bl', '#0x2ff0c4']]]}
- {'site': '0x305406', 'target': '0x328fc8', 'contexts': [[['0x3053e6', 'blx', '#0xe08cc'], ['0x3053ea', 'nop', ''], ['0x3053ec', 'adds', 'r2, #0xe4'], ['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4'], ['0x305402', 'bl', '#0x2ff0c4'], ['0x305406', 'bl', '#0x328fc8']], []]}
- {'site': '0x30540c', 'target': '0x32bf6c', 'contexts': [[['0x3053ec', 'adds', 'r2, #0xe4'], ['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4'], ['0x305402', 'bl', '#0x2ff0c4'], ['0x305406', 'bl', '#0x328fc8'], ['0x30540a', 'ldr', 'r0, [r4, #4]'], ['0x30540c', 'bl', '#0x32bf6c']], [['0x3053ea', 'nop', ''], ['0x3053ec', 'adds', 'r2, #0xe4'], ['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4'], ['0x305402', 'bl', '#0x2ff0c4'], ['0x305406', 'bl', '#0x328fc8'], ['0x30540a', 'ldr', 'r0, [r4, #4]'], ['0x30540c', 'bl', '#0x32bf6c']]]}
- {'site': '0x305410', 'target': '0x32ee28', 'contexts': [[['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4'], ['0x305402', 'bl', '#0x2ff0c4'], ['0x305406', 'bl', '#0x328fc8'], ['0x30540a', 'ldr', 'r0, [r4, #4]'], ['0x30540c', 'bl', '#0x32bf6c'], ['0x305410', 'bl', '#0x32ee28']], [['0x3053ee', 'lsls', 'r4, r4, #2'], ['0x3053f0', 'push', '{r4, r5, r7, lr}'], ['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4'], ['0x305402', 'bl', '#0x2ff0c4'], ['0x305406', 'bl', '#0x328fc8'], ['0x30540a', 'ldr', 'r0, [r4, #4]'], ['0x30540c', 'bl', '#0x32bf6c'], ['0x305410', 'bl', '#0x32ee28']]]}
- {'site': '0x305414', 'target': '0x2f8230', 'contexts': [[['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4'], ['0x305402', 'bl', '#0x2ff0c4'], ['0x305406', 'bl', '#0x328fc8'], ['0x30540a', 'ldr', 'r0, [r4, #4]'], ['0x30540c', 'bl', '#0x32bf6c'], ['0x305410', 'bl', '#0x32ee28'], ['0x305414', 'bl', '#0x2f8230']], [['0x3053f2', 'mov', 'r4, r0'], ['0x3053f4', 'add', 'r7, sp, #0'], ['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4'], ['0x305402', 'bl', '#0x2ff0c4'], ['0x305406', 'bl', '#0x328fc8'], ['0x30540a', 'ldr', 'r0, [r4, #4]'], ['0x30540c', 'bl', '#0x32bf6c'], ['0x305410', 'bl', '#0x32ee28'], ['0x305414', 'bl', '#0x2f8230']]]}
- {'site': '0x305418', 'target': '0x32f688', 'contexts': [[['0x3053f8', 'ldr.w', 'pc, [pc, #0xe]'], ['0x3053fc', 'ldr.w', 'pc, [r3, #0x10]']], [['0x3053f6', 'bl', '#0x3295b8'], ['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4'], ['0x305402', 'bl', '#0x2ff0c4'], ['0x305406', 'bl', '#0x328fc8'], ['0x30540a', 'ldr', 'r0, [r4, #4]'], ['0x30540c', 'bl', '#0x32bf6c'], ['0x305410', 'bl', '#0x32ee28'], ['0x305414', 'bl', '#0x2f8230'], ['0x305418', 'bl', '#0x32f688']]]}
- {'site': '0x30541c', 'target': '0x311430', 'contexts': [[['0x3053fc', 'ldr.w', 'pc, [r3, #0x10]']], [['0x3053fa', 'bl', '#0x3135a4'], ['0x3053fe', 'bl', '#0x3157f4'], ['0x305402', 'bl', '#0x2ff0c4'], ['0x305406', 'bl', '#0x328fc8'], ['0x30540a', 'ldr', 'r0, [r4, #4]'], ['0x30540c', 'bl', '#0x32bf6c'], ['0x305410', 'bl', '#0x32ee28'], ['0x305414', 'bl', '#0x2f8230'], ['0x305418', 'bl', '#0x32f688'], ['0x30541c', 'bl', '#0x311430']]]}
- {'site': '0x305428', 'target': '0x2f3c94', 'contexts': [[['0x305408', 'ldc2l', 'p8, c6, [pc, #0x180]'], ['0x30540c', 'bl', '#0x32bf6c'], ['0x305410', 'bl', '#0x32ee28'], ['0x305414', 'bl', '#0x2f8230'], ['0x305418', 'bl', '#0x32f688'], ['0x30541c', 'bl', '#0x311430'], ['0x305420', 'movs', 'r2, #0x64'], ['0x305422', 'mov', 'r3, r2'], ['0x305424', 'ldr', 'r0, [r4, #4]'], ['0x305426', 'movs', 'r1, #0x78'], ['0x305428', 'bl', '#0x2f3c94']], [['0x305406', 'bl', '#0x328fc8'], ['0x30540a', 'ldr', 'r0, [r4, #4]'], ['0x30540c', 'bl', '#0x32bf6c'], ['0x305410', 'bl', '#0x32ee28'], ['0x305414', 'bl', '#0x2f8230'], ['0x305418', 'bl', '#0x32f688'], ['0x30541c', 'bl', '#0x311430'], ['0x305420', 'movs', 'r2, #0x64'], ['0x305422', 'mov', 'r3, r2'], ['0x305424', 'ldr', 'r0, [r4, #4]'], ['0x305426', 'movs', 'r1, #0x78'], ['0x305428', 'bl', '#0x2f3c94']]]}
- {'site': '0x305432', 'target': '0x319bc8', 'contexts': [[['0x305412', 'stc2', 'p7, c15, [sl, #-0x3c8]'], ['0x305416', 'vhadd.u8', 'd15, d12, d26']], [['0x305410', 'bl', '#0x32ee28'], ['0x305414', 'bl', '#0x2f8230'], ['0x305418', 'bl', '#0x32f688'], ['0x30541c', 'bl', '#0x311430'], ['0x305420', 'movs', 'r2, #0x64'], ['0x305422', 'mov', 'r3, r2'], ['0x305424', 'ldr', 'r0, [r4, #4]'], ['0x305426', 'movs', 'r1, #0x78'], ['0x305428', 'bl', '#0x2f3c94'], ['0x30542c', 'movs', 'r1, #0x32'], ['0x30542e', 'movs', 'r0, #0x3c'], ['0x305430', 'mov', 'r2, r1'], ['0x305432', 'bl', '#0x319bc8']]]}
- {'site': '0x305436', 'target': '0x2f98f4', 'contexts': [[['0x305416', 'vhadd.u8', 'd15, d12, d26']], [['0x305414', 'bl', '#0x2f8230'], ['0x305418', 'bl', '#0x32f688'], ['0x30541c', 'bl', '#0x311430'], ['0x305420', 'movs', 'r2, #0x64'], ['0x305422', 'mov', 'r3, r2'], ['0x305424', 'ldr', 'r0, [r4, #4]'], ['0x305426', 'movs', 'r1, #0x78'], ['0x305428', 'bl', '#0x2f3c94'], ['0x30542c', 'movs', 'r1, #0x32'], ['0x30542e', 'movs', 'r0, #0x3c'], ['0x305430', 'mov', 'r2, r1'], ['0x305432', 'bl', '#0x319bc8'], ['0x305436', 'bl', '#0x2f98f4']]]}
- {'site': '0x30543a', 'target': '0x31f64c', 'contexts': [[], [['0x305418', 'bl', '#0x32f688'], ['0x30541c', 'bl', '#0x311430'], ['0x305420', 'movs', 'r2, #0x64'], ['0x305422', 'mov', 'r3, r2'], ['0x305424', 'ldr', 'r0, [r4, #4]'], ['0x305426', 'movs', 'r1, #0x78'], ['0x305428', 'bl', '#0x2f3c94'], ['0x30542c', 'movs', 'r1, #0x32'], ['0x30542e', 'movs', 'r0, #0x3c'], ['0x305430', 'mov', 'r2, r1'], ['0x305432', 'bl', '#0x319bc8'], ['0x305436', 'bl', '#0x2f98f4'], ['0x30543a', 'bl', '#0x31f64c']]]}
- {'site': '0x30563e', 'target': '0x3055cc', 'contexts': [[['0x30561e', 'vmax.s8', 'd4, d14, d4'], ['0x305622', 'cbz', 'r0, #0x305642'], ['0x305624', 'str', 'r0, [sp]'], ['0x305626', 'movs', 'r1, #0xa'], ['0x305628', 'movs', 'r0, #1'], ['0x30562a', 'movs', 'r2, #0'], ['0x30562c', 'ldr', 'r3, [pc, #0x28]'], ['0x30562e', 'blx', '#0xdfea8'], ['0x305632', 'movs', 'r3, #0'], ['0x305634', 'movs', 'r0, #1'], ['0x305636', 'movs', 'r1, #0x87'], ['0x305638', 'mov', 'r2, r4'], ['0x30563a', 'str', 'r3, [sp]'], ['0x30563c', 'str', 'r3, [sp, #4]'], ['0x30563e', 'bl', '#0x3055cc']], [['0x30561c', 'blx', '#0xe043c'], ['0x305620', 'mov', 'r4, r0'], ['0x305622', 'cbz', 'r0, #0x305642'], ['0x305624', 'str', 'r0, [sp]'], ['0x305626', 'movs', 'r1, #0xa'], ['0x305628', 'movs', 'r0, #1'], ['0x30562a', 'movs', 'r2, #0'], ['0x30562c', 'ldr', 'r3, [pc, #0x28]'], ['0x30562e', 'blx', '#0xdfea8'], ['0x305632', 'movs', 'r3, #0'], ['0x305634', 'movs', 'r0, #1'], ['0x305636', 'movs', 'r1, #0x87'], ['0x305638', 'mov', 'r2, r4'], ['0x30563a', 'str', 'r3, [sp]'], ['0x30563c', 'str', 'r3, [sp, #4]'], ['0x30563e', 'bl', '#0x3055cc']]]}
- {'site': '0x305690', 'target': '0x3055cc', 'contexts': [[['0x305670', 'cbz', 'r0, #0x305694'], ['0x305672', 'ldr', 'r3, [pc, #0x30]'], ['0x305674', 'movs', 'r0, #1'], ['0x305676', 'movs', 'r1, #0xa'], ['0x305678', 'movs', 'r2, #0'], ['0x30567a', 'stm.w', 'sp, {r3, r4}'], ['0x30567e', 'ldr', 'r3, [pc, #0x28]'], ['0x305680', 'blx', '#0xdfea8'], ['0x305684', 'movs', 'r3, #0'], ['0x305686', 'movs', 'r0, #1'], ['0x305688', 'movs', 'r1, #0x9d'], ['0x30568a', 'mov', 'r2, r4'], ['0x30568c', 'str', 'r3, [sp]'], ['0x30568e', 'str', 'r3, [sp, #4]'], ['0x305690', 'bl', '#0x3055cc']], [['0x30566e', 'mov', 'r4, r0'], ['0x305670', 'cbz', 'r0, #0x305694'], ['0x305672', 'ldr', 'r3, [pc, #0x30]'], ['0x305674', 'movs', 'r0, #1'], ['0x305676', 'movs', 'r1, #0xa'], ['0x305678', 'movs', 'r2, #0'], ['0x30567a', 'stm.w', 'sp, {r3, r4}'], ['0x30567e', 'ldr', 'r3, [pc, #0x28]'], ['0x305680', 'blx', '#0xdfea8'], ['0x305684', 'movs', 'r3, #0'], ['0x305686', 'movs', 'r0, #1'], ['0x305688', 'movs', 'r1, #0x9d'], ['0x30568a', 'mov', 'r2, r4'], ['0x30568c', 'str', 'r3, [sp]'], ['0x30568e', 'str', 'r3, [sp, #4]'], ['0x305690', 'bl', '#0x3055cc']]]}
- {'site': '0x305720', 'target': '0x3055cc', 'contexts': [[['0x305700', 'movs', 'r2, #0'], ['0x305702', 'str', 'r6, [sp]'], ['0x305704', 'str', 'r3, [sp, #8]'], ['0x305706', 'ldr', 'r3, [pc, #0x50]'], ['0x305708', 'str', 'r4, [sp, #4]'], ['0x30570a', 'blx', '#0xdfea8'], ['0x30570e', 'ldr', 'r3, [r5]'], ['0x305710', 'movs', 'r0, #1'], ['0x305712', 'movw', 'r1, #0x15f'], ['0x305716', 'mov', 'r2, r6'], ['0x305718', 'str', 'r3, [sp]'], ['0x30571a', 'movs', 'r3, #0'], ['0x30571c', 'str', 'r3, [sp, #4]'], ['0x30571e', 'mov', 'r3, r4'], ['0x305720', 'bl', '#0x3055cc']], [['0x3056fe', 'movs', 'r1, #0xa'], ['0x305700', 'movs', 'r2, #0'], ['0x305702', 'str', 'r6, [sp]'], ['0x305704', 'str', 'r3, [sp, #8]'], ['0x305706', 'ldr', 'r3, [pc, #0x50]'], ['0x305708', 'str', 'r4, [sp, #4]'], ['0x30570a', 'blx', '#0xdfea8'], ['0x30570e', 'ldr', 'r3, [r5]'], ['0x305710', 'movs', 'r0, #1'], ['0x305712', 'movw', 'r1, #0x15f'], ['0x305716', 'mov', 'r2, r6'], ['0x305718', 'str', 'r3, [sp]'], ['0x30571a', 'movs', 'r3, #0'], ['0x30571c', 'str', 'r3, [sp, #4]'], ['0x30571e', 'mov', 'r3, r4'], ['0x305720', 'bl', '#0x3055cc']]]}
- {'site': '0x3057c6', 'target': '0x3055cc', 'contexts': [[['0x3057a6', 'str', 'r3, [r4]'], ['0x3057a8', 'movs', 'r1, #0xa'], ['0x3057aa', 'str', 'r3, [sp, #4]'], ['0x3057ac', 'movs', 'r2, #0'], ['0x3057ae', 'ldr', 'r3, [pc, #0x3c]'], ['0x3057b0', 'movs', 'r6, #0'], ['0x3057b2', 'str', 'r5, [sp]'], ['0x3057b4', 'blx', '#0xdfea8'], ['0x3057b8', 'movs', 'r0, #1'], ['0x3057ba', 'mov.w', 'r1, #0x18a'], ['0x3057be', 'mov', 'r2, r5'], ['0x3057c0', 'ldr', 'r3, [r4]'], ['0x3057c2', 'str', 'r6, [sp]'], ['0x3057c4', 'str', 'r6, [sp, #4]'], ['0x3057c6', 'bl', '#0x3055cc']], [['0x3057a4', 'movs', 'r0, #1'], ['0x3057a6', 'str', 'r3, [r4]'], ['0x3057a8', 'movs', 'r1, #0xa'], ['0x3057aa', 'str', 'r3, [sp, #4]'], ['0x3057ac', 'movs', 'r2, #0'], ['0x3057ae', 'ldr', 'r3, [pc, #0x3c]'], ['0x3057b0', 'movs', 'r6, #0'], ['0x3057b2', 'str', 'r5, [sp]'], ['0x3057b4', 'blx', '#0xdfea8'], ['0x3057b8', 'movs', 'r0, #1'], ['0x3057ba', 'mov.w', 'r1, #0x18a'], ['0x3057be', 'mov', 'r2, r5'], ['0x3057c0', 'ldr', 'r3, [r4]'], ['0x3057c2', 'str', 'r6, [sp]'], ['0x3057c4', 'str', 'r6, [sp, #4]'], ['0x3057c6', 'bl', '#0x3055cc']]]}
- {'site': '0x305a02', 'target': '0x3055cc', 'contexts': [[['0x3059e2', 'mov', 'r2, r5'], ['0x3059e4', 'b', '#0x305a02'], ['0x3059e6', 'str', 'r1, [sp]'], ['0x3059e8', 'movs', 'r0, #1'], ['0x3059ea', 'movs', 'r1, #0xa'], ['0x3059ec', 'movs', 'r2, #0'], ['0x3059ee', 'ldr', 'r3, [pc, #0xa8]'], ['0x3059f0', 'blx', '#0xdfea8'], ['0x3059f4', 'ldrb', 'r2, [r4]'], ['0x3059f6', 'movs', 'r0, #1'], ['0x3059f8', 'mov.w', 'r1, #0x122'], ['0x3059fc', 'movs', 'r3, #0'], ['0x3059fe', 'str', 'r3, [sp]'], ['0x305a00', 'str', 'r3, [sp, #4]'], ['0x305a02', 'bl', '#0x3055cc']], [['0x3059e0', 'str', 'r3, [sp, #4]'], ['0x3059e2', 'mov', 'r2, r5'], ['0x3059e4', 'b', '#0x305a02'], ['0x3059e6', 'str', 'r1, [sp]'], ['0x3059e8', 'movs', 'r0, #1'], ['0x3059ea', 'movs', 'r1, #0xa'], ['0x3059ec', 'movs', 'r2, #0'], ['0x3059ee', 'ldr', 'r3, [pc, #0xa8]'], ['0x3059f0', 'blx', '#0xdfea8'], ['0x3059f4', 'ldrb', 'r2, [r4]'], ['0x3059f6', 'movs', 'r0, #1'], ['0x3059f8', 'mov.w', 'r1, #0x122'], ['0x3059fc', 'movs', 'r3, #0'], ['0x3059fe', 'str', 'r3, [sp]'], ['0x305a00', 'str', 'r3, [sp, #4]'], ['0x305a02', 'bl', '#0x3055cc']]]}
- {'site': '0x305a38', 'target': '0x3055cc', 'contexts': [[['0x305a18', 'blx', '#0xdfea8'], ['0x305a1c', 'b', '#0x305a3c'], ['0x305a1e', 'movs', 'r0, #1'], ['0x305a20', 'movs', 'r1, #0xa'], ['0x305a22', 'mov', 'r2, r4'], ['0x305a24', 'ldr', 'r3, [pc, #0x7c]'], ['0x305a26', 'blx', '#0xdfea8'], ['0x305a2a', 'movs', 'r0, #1'], ['0x305a2c', 'mov.w', 'r1, #0x132'], ['0x305a30', 'mov', 'r2, r4'], ['0x305a32', 'mov', 'r3, r4'], ['0x305a34', 'str', 'r4, [sp]'], ['0x305a36', 'str', 'r4, [sp, #4]'], ['0x305a38', 'bl', '#0x3055cc']], [['0x305a16', 'ldr', 'r3, [pc, #0x88]'], ['0x305a18', 'blx', '#0xdfea8'], ['0x305a1c', 'b', '#0x305a3c'], ['0x305a1e', 'movs', 'r0, #1'], ['0x305a20', 'movs', 'r1, #0xa'], ['0x305a22', 'mov', 'r2, r4'], ['0x305a24', 'ldr', 'r3, [pc, #0x7c]'], ['0x305a26', 'blx', '#0xdfea8'], ['0x305a2a', 'movs', 'r0, #1'], ['0x305a2c', 'mov.w', 'r1, #0x132'], ['0x305a30', 'mov', 'r2, r4'], ['0x305a32', 'mov', 'r3, r4'], ['0x305a34', 'str', 'r4, [sp]'], ['0x305a36', 'str', 'r4, [sp, #4]'], ['0x305a38', 'bl', '#0x3055cc']]]}
- {'site': '0x305af8', 'target': '0x3055cc', 'contexts': [[['0x305ad8', 'movs', 'r0, #1'], ['0x305ada', 'movs', 'r1, #0xa'], ['0x305adc', 'mov', 'r2, r4'], ['0x305ade', 'ldr', 'r3, [pc, #0x40]'], ['0x305ae0', 'str', 'r4, [r6]'], ['0x305ae2', 'stm.w', 'sp, {r4, r5}'], ['0x305ae6', 'blx', '#0xdfea8'], ['0x305aea', 'movs', 'r0, #1'], ['0x305aec', 'mov.w', 'r1, #0x1b0'], ['0x305af0', 'ldr', 'r2, [r6]'], ['0x305af2', 'mov', 'r3, r5'], ['0x305af4', 'str', 'r4, [sp]'], ['0x305af6', 'str', 'r4, [sp, #4]'], ['0x305af8', 'bl', '#0x3055cc']], [['0x305ad6', 'movs', 'r4, #0'], ['0x305ad8', 'movs', 'r0, #1'], ['0x305ada', 'movs', 'r1, #0xa'], ['0x305adc', 'mov', 'r2, r4'], ['0x305ade', 'ldr', 'r3, [pc, #0x40]'], ['0x305ae0', 'str', 'r4, [r6]'], ['0x305ae2', 'stm.w', 'sp, {r4, r5}'], ['0x305ae6', 'blx', '#0xdfea8'], ['0x305aea', 'movs', 'r0, #1'], ['0x305aec', 'mov.w', 'r1, #0x1b0'], ['0x305af0', 'ldr', 'r2, [r6]'], ['0x305af2', 'mov', 'r3, r5'], ['0x305af4', 'str', 'r4, [sp]'], ['0x305af6', 'str', 'r4, [sp, #4]'], ['0x305af8', 'bl', '#0x3055cc']]]}
- {'site': '0x305bc0', 'target': '0x3055cc', 'contexts': [[['0x305ba0', 'str', 'r3, [sp, #4]'], ['0x305ba2', 'ldr', 'r3, [r4, #8]'], ['0x305ba4', 'str', 'r3, [sp, #8]'], ['0x305ba6', 'ldr', 'r3, [r4, #0xc]'], ['0x305ba8', 'str', 'r3, [sp, #0xc]'], ['0x305baa', 'ldr', 'r3, [pc, #0xc4]'], ['0x305bac', 'blx', '#0xdfea8'], ['0x305bb0', 'ldr', 'r3, [r4, #8]'], ['0x305bb2', 'ldrb', 'r2, [r4]'], ['0x305bb4', 'mov', 'r0, r6'], ['0x305bb6', 'movs', 'r1, #0x45'], ['0x305bb8', 'str', 'r3, [sp]'], ['0x305bba', 'ldr', 'r3, [r4, #0xc]'], ['0x305bbc', 'str', 'r3, [sp, #4]'], ['0x305bbe', 'ldr', 'r3, [r4, #4]'], ['0x305bc0', 'bl', '#0x3055cc']], [['0x305b9e', 'ldr', 'r3, [r4, #4]'], ['0x305ba0', 'str', 'r3, [sp, #4]'], ['0x305ba2', 'ldr', 'r3, [r4, #8]'], ['0x305ba4', 'str', 'r3, [sp, #8]'], ['0x305ba6', 'ldr', 'r3, [r4, #0xc]'], ['0x305ba8', 'str', 'r3, [sp, #0xc]'], ['0x305baa', 'ldr', 'r3, [pc, #0xc4]'], ['0x305bac', 'blx', '#0xdfea8'], ['0x305bb0', 'ldr', 'r3, [r4, #8]'], ['0x305bb2', 'ldrb', 'r2, [r4]'], ['0x305bb4', 'mov', 'r0, r6'], ['0x305bb6', 'movs', 'r1, #0x45'], ['0x305bb8', 'str', 'r3, [sp]'], ['0x305bba', 'ldr', 'r3, [r4, #0xc]'], ['0x305bbc', 'str', 'r3, [sp, #4]'], ['0x305bbe', 'ldr', 'r3, [r4, #4]'], ['0x305bc0', 'bl', '#0x3055cc']]]}
- {'site': '0x305c30', 'target': '0x3055cc', 'contexts': [[['0x305c10', 'str', 'r6, [sp]'], ['0x305c12', 'str', 'r6, [sp, #4]'], ['0x305c14', 'mov', 'r3, r6'], ['0x305c16', 'b', '#0x305c30'], ['0x305c18', 'movs', 'r0, #1'], ['0x305c1a', 'movs', 'r1, #0xa'], ['0x305c1c', 'mov', 'r2, r4'], ['0x305c1e', 'ldr', 'r3, [pc, #0x64]'], ['0x305c20', 'blx', '#0xdfea8'], ['0x305c24', 'movs', 'r0, #1'], ['0x305c26', 'movs', 'r1, #0x65'], ['0x305c28', 'mov', 'r2, r4'], ['0x305c2a', 'str', 'r4, [sp]'], ['0x305c2c', 'str', 'r4, [sp, #4]'], ['0x305c2e', 'mov', 'r3, r2'], ['0x305c30', 'bl', '#0x3055cc']], [['0x305c0e', 'mov', 'r2, r5'], ['0x305c10', 'str', 'r6, [sp]'], ['0x305c12', 'str', 'r6, [sp, #4]'], ['0x305c14', 'mov', 'r3, r6'], ['0x305c16', 'b', '#0x305c30'], ['0x305c18', 'movs', 'r0, #1'], ['0x305c1a', 'movs', 'r1, #0xa'], ['0x305c1c', 'mov', 'r2, r4'], ['0x305c1e', 'ldr', 'r3, [pc, #0x64]'], ['0x305c20', 'blx', '#0xdfea8'], ['0x305c24', 'movs', 'r0, #1'], ['0x305c26', 'movs', 'r1, #0x65'], ['0x305c28', 'mov', 'r2, r4'], ['0x305c2a', 'str', 'r4, [sp]'], ['0x305c2c', 'str', 'r4, [sp, #4]'], ['0x305c2e', 'mov', 'r3, r2'], ['0x305c30', 'bl', '#0x3055cc']]]}
- {'site': '0x310176', 'target': '0x30eab2', 'contexts': [[['0x310156', 'cbnz', 'r1, #0x310186'], ['0x310158', 'bl', '#0x30eaa2'], ['0x31015c', 'cmp', 'r5, r0'], ['0x31015e', 'beq', '#0x310186'], ['0x310160', 'mov', 'r1, r6'], ['0x310162', 'adds', 'r0, r7, #4'], ['0x310164', 'bl', '#0x30eaaa'], ['0x310168', 'mov', 'r8, r0'], ['0x31016a', 'mov', 'r0, r5'], ['0x31016c', 'bl', '#0x30ec4c'], ['0x310170', 'mov', 'r1, r8'], ['0x310172', 'mov', 'r2, r0'], ['0x310174', 'mov', 'r0, r4'], ['0x310176', 'bl', '#0x30eab2']], [['0x310154', 'mov', 'r6, r3'], ['0x310156', 'cbnz', 'r1, #0x310186'], ['0x310158', 'bl', '#0x30eaa2'], ['0x31015c', 'cmp', 'r5, r0'], ['0x31015e', 'beq', '#0x310186'], ['0x310160', 'mov', 'r1, r6'], ['0x310162', 'adds', 'r0, r7, #4'], ['0x310164', 'bl', '#0x30eaaa'], ['0x310168', 'mov', 'r8, r0'], ['0x31016a', 'mov', 'r0, r5'], ['0x31016c', 'bl', '#0x30ec4c'], ['0x310170', 'mov', 'r1, r8'], ['0x310172', 'mov', 'r2, r0'], ['0x310174', 'mov', 'r0, r4'], ['0x310176', 'bl', '#0x30eab2']]]}
- {'site': '0x3101f6', 'target': '0x30eab2', 'contexts': [[['0x3101d6', 'bl', '#0x30eaa2'], ['0x3101da', 'mov', 'sb, r0'], ['0x3101dc', 'b', '#0x310210'], ['0x3101de', 'mov', 'r1, r8'], ['0x3101e0', 'add.w', 'r0, r7, #0x1c'], ['0x3101e4', 'bl', '#0x30eaaa'], ['0x3101e8', 'mov', 'sb, r0'], ['0x3101ea', 'mov', 'r0, r6'], ['0x3101ec', 'bl', '#0x30ec2a'], ['0x3101f0', 'mov', 'r1, sb'], ['0x3101f2', 'mov', 'r2, r0'], ['0x3101f4', 'mov', 'r0, r5'], ['0x3101f6', 'bl', '#0x30eab2']], [['0x3101d4', 'mov', 'r0, r5'], ['0x3101d6', 'bl', '#0x30eaa2'], ['0x3101da', 'mov', 'sb, r0'], ['0x3101dc', 'b', '#0x310210'], ['0x3101de', 'mov', 'r1, r8'], ['0x3101e0', 'add.w', 'r0, r7, #0x1c'], ['0x3101e4', 'bl', '#0x30eaaa'], ['0x3101e8', 'mov', 'sb, r0'], ['0x3101ea', 'mov', 'r0, r6'], ['0x3101ec', 'bl', '#0x30ec2a'], ['0x3101f0', 'mov', 'r1, sb'], ['0x3101f2', 'mov', 'r2, r0'], ['0x3101f4', 'mov', 'r0, r5'], ['0x3101f6', 'bl', '#0x30eab2']]]}
- {'site': '0x31027a', 'target': '0x30eab2', 'contexts': [[['0x31025a', 'add.w', 'r0, r7, #0x10'], ['0x31025e', 'bl', '#0x30eb06'], ['0x310262', 'ldr', 'r0, [r7, #0x10]'], ['0x310264', 'bl', '#0x30ec4c'], ['0x310268', 'mov', 'r1, r8'], ['0x31026a', 'mov', 'r6, r0'], ['0x31026c', 'add.w', 'r0, r7, #0x18'], ['0x310270', 'bl', '#0x30eaaa'], ['0x310274', 'mov', 'r1, r6'], ['0x310276', 'mov', 'r2, r0'], ['0x310278', 'mov', 'r0, r5'], ['0x31027a', 'bl', '#0x30eab2']], [['0x310258', 'b', '#0x3102a8'], ['0x31025a', 'add.w', 'r0, r7, #0x10'], ['0x31025e', 'bl', '#0x30eb06'], ['0x310262', 'ldr', 'r0, [r7, #0x10]'], ['0x310264', 'bl', '#0x30ec4c'], ['0x310268', 'mov', 'r1, r8'], ['0x31026a', 'mov', 'r6, r0'], ['0x31026c', 'add.w', 'r0, r7, #0x18'], ['0x310270', 'bl', '#0x30eaaa'], ['0x310274', 'mov', 'r1, r6'], ['0x310276', 'mov', 'r2, r0'], ['0x310278', 'mov', 'r0, r5'], ['0x31027a', 'bl', '#0x30eab2']]]}
- {'site': '0x311d62', 'target': '0x311d16', 'contexts': [[['0x311d42', 'blx', '#0xe1888'], ['0x311d46', 'add.w', 'r7, r7, #0x18'], ['0x311d4a', 'mov', 'sp, r7'], ['0x311d4c', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x311d50', 'push', '{r7, lr}'], ['0x311d52', 'movs', 'r0, #0'], ['0x311d54', 'sub', 'sp, #8'], ['0x311d56', 'movw', 'r1, #0x53b'], ['0x311d5a', 'mov', 'r2, r0'], ['0x311d5c', 'add', 'r7, sp, #8'], ['0x311d5e', 'mov', 'r3, r0'], ['0x311d60', 'str', 'r0, [sp]'], ['0x311d62', 'bl', '#0x311d16']], [['0x311d40', 'str', 'r3, [r7, #8]'], ['0x311d42', 'blx', '#0xe1888'], ['0x311d46', 'add.w', 'r7, r7, #0x18'], ['0x311d4a', 'mov', 'sp, r7'], ['0x311d4c', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x311d50', 'push', '{r7, lr}'], ['0x311d52', 'movs', 'r0, #0'], ['0x311d54', 'sub', 'sp, #8'], ['0x311d56', 'movw', 'r1, #0x53b'], ['0x311d5a', 'mov', 'r2, r0'], ['0x311d5c', 'add', 'r7, sp, #8'], ['0x311d5e', 'mov', 'r3, r0'], ['0x311d60', 'str', 'r0, [sp]'], ['0x311d62', 'bl', '#0x311d16']]]}
- {'site': '0x311e32', 'target': '0x311d16', 'contexts': [[['0x311e12', 'cbz', 'r5, #0x311e26'], ['0x311e14', 'movs', 'r0, #0x14'], ['0x311e16', 'blx', '#0xdf4b8'], ['0x311e1a', 'mov', 'r1, r5'], ['0x311e1c', 'movs', 'r2, #0xe4'], ['0x311e1e', 'mov', 'r4, r0'], ['0x311e20', 'bl', '#0x2e81c8'], ['0x311e24', 'b', '#0x311e9e'], ['0x311e26', 'movs', 'r0, #1'], ['0x311e28', 'movw', 'r1, #0x231'], ['0x311e2c', 'mov', 'r2, r5'], ['0x311e2e', 'mov', 'r3, r5'], ['0x311e30', 'str', 'r5, [sp]'], ['0x311e32', 'bl', '#0x311d16']], [['0x311e10', 'str', 'r4, [r4, r3]'], ['0x311e12', 'cbz', 'r5, #0x311e26'], ['0x311e14', 'movs', 'r0, #0x14'], ['0x311e16', 'blx', '#0xdf4b8'], ['0x311e1a', 'mov', 'r1, r5'], ['0x311e1c', 'movs', 'r2, #0xe4'], ['0x311e1e', 'mov', 'r4, r0'], ['0x311e20', 'bl', '#0x2e81c8'], ['0x311e24', 'b', '#0x311e9e'], ['0x311e26', 'movs', 'r0, #1'], ['0x311e28', 'movw', 'r1, #0x231'], ['0x311e2c', 'mov', 'r2, r5'], ['0x311e2e', 'mov', 'r3, r5'], ['0x311e30', 'str', 'r5, [sp]'], ['0x311e32', 'bl', '#0x311d16']]]}
- {'site': '0x311e4c', 'target': '0x311d16', 'contexts': [[['0x311e2c', 'mov', 'r2, r5'], ['0x311e2e', 'mov', 'r3, r5'], ['0x311e30', 'str', 'r5, [sp]'], ['0x311e32', 'bl', '#0x311d16'], ['0x311e36', 'movs', 'r0, #1'], ['0x311e38', 'movs', 'r1, #0xa'], ['0x311e3a', 'mov', 'r2, r5'], ['0x311e3c', 'ldr', 'r3, [pc, #0x7c]'], ['0x311e3e', 'b', '#0x311e78'], ['0x311e40', 'movs', 'r0, #1'], ['0x311e42', 'mov', 'r2, r5'], ['0x311e44', 'mov', 'r3, r4'], ['0x311e46', 'movw', 'r1, #0x237'], ['0x311e4a', 'str', 'r4, [sp]'], ['0x311e4c', 'bl', '#0x311d16']], [['0x311e2a', 'movs', 'r1, #0x31'], ['0x311e2c', 'mov', 'r2, r5'], ['0x311e2e', 'mov', 'r3, r5'], ['0x311e30', 'str', 'r5, [sp]'], ['0x311e32', 'bl', '#0x311d16'], ['0x311e36', 'movs', 'r0, #1'], ['0x311e38', 'movs', 'r1, #0xa'], ['0x311e3a', 'mov', 'r2, r5'], ['0x311e3c', 'ldr', 'r3, [pc, #0x7c]'], ['0x311e3e', 'b', '#0x311e78'], ['0x311e40', 'movs', 'r0, #1'], ['0x311e42', 'mov', 'r2, r5'], ['0x311e44', 'mov', 'r3, r4'], ['0x311e46', 'movw', 'r1, #0x237'], ['0x311e4a', 'str', 'r4, [sp]'], ['0x311e4c', 'bl', '#0x311d16']]]}
- {'site': '0x311e6c', 'target': '0x311d16', 'contexts': [[['0x311e4c', 'bl', '#0x311d16'], ['0x311e50', 'movs', 'r0, #1'], ['0x311e52', 'movs', 'r1, #0xa'], ['0x311e54', 'mov', 'r2, r4'], ['0x311e56', 'ldr', 'r3, [pc, #0x68]'], ['0x311e58', 'str', 'r5, [sp]'], ['0x311e5a', 'blx', '#0xdfea8'], ['0x311e5e', 'b', '#0x311e9e'], ['0x311e60', 'movs', 'r0, #1'], ['0x311e62', 'movw', 'r1, #0x23d'], ['0x311e66', 'mov', 'r2, r5'], ['0x311e68', 'mov', 'r3, r5'], ['0x311e6a', 'str', 'r5, [sp]'], ['0x311e6c', 'bl', '#0x311d16']], [['0x311e4a', 'str', 'r4, [sp]'], ['0x311e4c', 'bl', '#0x311d16'], ['0x311e50', 'movs', 'r0, #1'], ['0x311e52', 'movs', 'r1, #0xa'], ['0x311e54', 'mov', 'r2, r4'], ['0x311e56', 'ldr', 'r3, [pc, #0x68]'], ['0x311e58', 'str', 'r5, [sp]'], ['0x311e5a', 'blx', '#0xdfea8'], ['0x311e5e', 'b', '#0x311e9e'], ['0x311e60', 'movs', 'r0, #1'], ['0x311e62', 'movw', 'r1, #0x23d'], ['0x311e66', 'mov', 'r2, r5'], ['0x311e68', 'mov', 'r3, r5'], ['0x311e6a', 'str', 'r5, [sp]'], ['0x311e6c', 'bl', '#0x311d16']]]}
- {'site': '0x311e8a', 'target': '0x311d16', 'contexts': [[['0x311e6a', 'str', 'r5, [sp]'], ['0x311e6c', 'bl', '#0x311d16'], ['0x311e70', 'ldr', 'r3, [pc, #0x50]'], ['0x311e72', 'movs', 'r0, #1'], ['0x311e74', 'movs', 'r1, #0xa'], ['0x311e76', 'mov', 'r2, r5'], ['0x311e78', 'blx', '#0xdfea8'], ['0x311e7c', 'b', '#0x311e9c'], ['0x311e7e', 'movs', 'r0, #1'], ['0x311e80', 'movw', 'r1, #0x243'], ['0x311e84', 'mov', 'r2, r4'], ['0x311e86', 'mov', 'r3, r5'], ['0x311e88', 'str', 'r5, [sp]'], ['0x311e8a', 'bl', '#0x311d16']], [['0x311e68', 'mov', 'r3, r5'], ['0x311e6a', 'str', 'r5, [sp]'], ['0x311e6c', 'bl', '#0x311d16'], ['0x311e70', 'ldr', 'r3, [pc, #0x50]'], ['0x311e72', 'movs', 'r0, #1'], ['0x311e74', 'movs', 'r1, #0xa'], ['0x311e76', 'mov', 'r2, r5'], ['0x311e78', 'blx', '#0xdfea8'], ['0x311e7c', 'b', '#0x311e9c'], ['0x311e7e', 'movs', 'r0, #1'], ['0x311e80', 'movw', 'r1, #0x243'], ['0x311e84', 'mov', 'r2, r4'], ['0x311e86', 'mov', 'r3, r5'], ['0x311e88', 'str', 'r5, [sp]'], ['0x311e8a', 'bl', '#0x311d16']]]}
- {'site': '0x311f4e', 'target': '0x311d16', 'contexts': [[['0x311f2e', 'ldr', 'r4, [r7, #0x24]'], ['0x311f30', 'cbz', 'r4, #0x311f42'], ['0x311f32', 'mov', 'r1, r4'], ['0x311f34', 'adds', 'r0, r7, #4'], ['0x311f36', 'movs', 'r2, #0x20'], ['0x311f38', 'blx', '#0xe3dc4'], ['0x311f3c', 'ldrb.w', 'r4, [r7, #0x20]'], ['0x311f40', 'b', '#0x311fb8'], ['0x311f42', 'movs', 'r0, #1'], ['0x311f44', 'movw', 'r1, #0x2c3'], ['0x311f48', 'mov', 'r2, r4'], ['0x311f4a', 'mov', 'r3, r4'], ['0x311f4c', 'str', 'r4, [sp]'], ['0x311f4e', 'bl', '#0x311d16']], [['0x311f2c', 'cbnz', 'r0, #0x311f5c'], ['0x311f2e', 'ldr', 'r4, [r7, #0x24]'], ['0x311f30', 'cbz', 'r4, #0x311f42'], ['0x311f32', 'mov', 'r1, r4'], ['0x311f34', 'adds', 'r0, r7, #4'], ['0x311f36', 'movs', 'r2, #0x20'], ['0x311f38', 'blx', '#0xe3dc4'], ['0x311f3c', 'ldrb.w', 'r4, [r7, #0x20]'], ['0x311f40', 'b', '#0x311fb8'], ['0x311f42', 'movs', 'r0, #1'], ['0x311f44', 'movw', 'r1, #0x2c3'], ['0x311f48', 'mov', 'r2, r4'], ['0x311f4a', 'mov', 'r3, r4'], ['0x311f4c', 'str', 'r4, [sp]'], ['0x311f4e', 'bl', '#0x311d16']]]}
- {'site': '0x311f68', 'target': '0x311d16', 'contexts': [[['0x311f48', 'mov', 'r2, r4'], ['0x311f4a', 'mov', 'r3, r4'], ['0x311f4c', 'str', 'r4, [sp]'], ['0x311f4e', 'bl', '#0x311d16'], ['0x311f52', 'movs', 'r0, #1'], ['0x311f54', 'movs', 'r1, #0xa'], ['0x311f56', 'mov', 'r2, r4'], ['0x311f58', 'ldr', 'r3, [pc, #0x78]'], ['0x311f5a', 'b', '#0x311f90'], ['0x311f5c', 'movs', 'r0, #1'], ['0x311f5e', 'movw', 'r1, #0x2c9'], ['0x311f62', 'mov', 'r2, r5'], ['0x311f64', 'mov', 'r3, r4'], ['0x311f66', 'str', 'r4, [sp]'], ['0x311f68', 'bl', '#0x311d16']], [['0x311f46', 'movs', 'r1, #0xc3'], ['0x311f48', 'mov', 'r2, r4'], ['0x311f4a', 'mov', 'r3, r4'], ['0x311f4c', 'str', 'r4, [sp]'], ['0x311f4e', 'bl', '#0x311d16'], ['0x311f52', 'movs', 'r0, #1'], ['0x311f54', 'movs', 'r1, #0xa'], ['0x311f56', 'mov', 'r2, r4'], ['0x311f58', 'ldr', 'r3, [pc, #0x78]'], ['0x311f5a', 'b', '#0x311f90'], ['0x311f5c', 'movs', 'r0, #1'], ['0x311f5e', 'movw', 'r1, #0x2c9'], ['0x311f62', 'mov', 'r2, r5'], ['0x311f64', 'mov', 'r3, r4'], ['0x311f66', 'str', 'r4, [sp]'], ['0x311f68', 'bl', '#0x311d16']]]}
- {'site': '0x311f84', 'target': '0x311d16', 'contexts': [[['0x311f64', 'mov', 'r3, r4'], ['0x311f66', 'str', 'r4, [sp]'], ['0x311f68', 'bl', '#0x311d16'], ['0x311f6c', 'str', 'r5, [sp]'], ['0x311f6e', 'movs', 'r0, #1'], ['0x311f70', 'movs', 'r1, #0xa'], ['0x311f72', 'mov', 'r2, r4'], ['0x311f74', 'ldr', 'r3, [pc, #0x60]'], ['0x311f76', 'b', '#0x311fb0'], ['0x311f78', 'movs', 'r0, #1'], ['0x311f7a', 'movw', 'r1, #0x2cf'], ['0x311f7e', 'mov', 'r2, r5'], ['0x311f80', 'mov', 'r3, r5'], ['0x311f82', 'str', 'r5, [sp]'], ['0x311f84', 'bl', '#0x311d16']], [['0x311f62', 'mov', 'r2, r5'], ['0x311f64', 'mov', 'r3, r4'], ['0x311f66', 'str', 'r4, [sp]'], ['0x311f68', 'bl', '#0x311d16'], ['0x311f6c', 'str', 'r5, [sp]'], ['0x311f6e', 'movs', 'r0, #1'], ['0x311f70', 'movs', 'r1, #0xa'], ['0x311f72', 'mov', 'r2, r4'], ['0x311f74', 'ldr', 'r3, [pc, #0x60]'], ['0x311f76', 'b', '#0x311fb0'], ['0x311f78', 'movs', 'r0, #1'], ['0x311f7a', 'movw', 'r1, #0x2cf'], ['0x311f7e', 'mov', 'r2, r5'], ['0x311f80', 'mov', 'r3, r5'], ['0x311f82', 'str', 'r5, [sp]'], ['0x311f84', 'bl', '#0x311d16']]]}
- {'site': '0x311fa2', 'target': '0x311d16', 'contexts': [[['0x311f82', 'str', 'r5, [sp]'], ['0x311f84', 'bl', '#0x311d16'], ['0x311f88', 'ldr', 'r3, [pc, #0x50]'], ['0x311f8a', 'movs', 'r0, #1'], ['0x311f8c', 'movs', 'r1, #0xa'], ['0x311f8e', 'mov', 'r2, r5'], ['0x311f90', 'blx', '#0xdfea8'], ['0x311f94', 'b', '#0x311fb4'], ['0x311f96', 'movs', 'r0, #1'], ['0x311f98', 'movw', 'r1, #0x2d5'], ['0x311f9c', 'mov', 'r2, r4'], ['0x311f9e', 'mov', 'r3, r5'], ['0x311fa0', 'str', 'r5, [sp]'], ['0x311fa2', 'bl', '#0x311d16']], [['0x311f80', 'mov', 'r3, r5'], ['0x311f82', 'str', 'r5, [sp]'], ['0x311f84', 'bl', '#0x311d16'], ['0x311f88', 'ldr', 'r3, [pc, #0x50]'], ['0x311f8a', 'movs', 'r0, #1'], ['0x311f8c', 'movs', 'r1, #0xa'], ['0x311f8e', 'mov', 'r2, r5'], ['0x311f90', 'blx', '#0xdfea8'], ['0x311f94', 'b', '#0x311fb4'], ['0x311f96', 'movs', 'r0, #1'], ['0x311f98', 'movw', 'r1, #0x2d5'], ['0x311f9c', 'mov', 'r2, r4'], ['0x311f9e', 'mov', 'r3, r5'], ['0x311fa0', 'str', 'r5, [sp]'], ['0x311fa2', 'bl', '#0x311d16']]]}
- {'site': '0x312064', 'target': '0x311d16', 'contexts': [[['0x312044', 'cbnz', 'r0, #0x312072'], ['0x312046', 'ldr', 'r4, [r7, #0x24]'], ['0x312048', 'cbz', 'r4, #0x312058'], ['0x31204a', 'mov', 'r1, r4'], ['0x31204c', 'adds', 'r0, r7, #4'], ['0x31204e', 'movs', 'r2, #0x20'], ['0x312050', 'blx', '#0xe3dc4'], ['0x312054', 'ldr', 'r4, [r7, #0x20]'], ['0x312056', 'b', '#0x3120ce'], ['0x312058', 'movs', 'r0, #1'], ['0x31205a', 'mov.w', 'r1, #0x308'], ['0x31205e', 'mov', 'r2, r4'], ['0x312060', 'mov', 'r3, r4'], ['0x312062', 'str', 'r4, [sp]'], ['0x312064', 'bl', '#0x311d16']], [['0x312042', 'mov', 'r5, r0'], ['0x312044', 'cbnz', 'r0, #0x312072'], ['0x312046', 'ldr', 'r4, [r7, #0x24]'], ['0x312048', 'cbz', 'r4, #0x312058'], ['0x31204a', 'mov', 'r1, r4'], ['0x31204c', 'adds', 'r0, r7, #4'], ['0x31204e', 'movs', 'r2, #0x20'], ['0x312050', 'blx', '#0xe3dc4'], ['0x312054', 'ldr', 'r4, [r7, #0x20]'], ['0x312056', 'b', '#0x3120ce'], ['0x312058', 'movs', 'r0, #1'], ['0x31205a', 'mov.w', 'r1, #0x308'], ['0x31205e', 'mov', 'r2, r4'], ['0x312060', 'mov', 'r3, r4'], ['0x312062', 'str', 'r4, [sp]'], ['0x312064', 'bl', '#0x311d16']]]}
- {'site': '0x31207e', 'target': '0x311d16', 'contexts': [[['0x31205e', 'mov', 'r2, r4'], ['0x312060', 'mov', 'r3, r4'], ['0x312062', 'str', 'r4, [sp]'], ['0x312064', 'bl', '#0x311d16'], ['0x312068', 'movs', 'r0, #1'], ['0x31206a', 'movs', 'r1, #0xa'], ['0x31206c', 'mov', 'r2, r4'], ['0x31206e', 'ldr', 'r3, [pc, #0x7c]'], ['0x312070', 'b', '#0x3120a6'], ['0x312072', 'movs', 'r0, #1'], ['0x312074', 'movw', 'r1, #0x30e'], ['0x312078', 'mov', 'r2, r5'], ['0x31207a', 'mov', 'r3, r4'], ['0x31207c', 'str', 'r4, [sp]'], ['0x31207e', 'bl', '#0x311d16']], [['0x31205c', 'strb', 'r2, [r0, #5]'], ['0x31205e', 'mov', 'r2, r4'], ['0x312060', 'mov', 'r3, r4'], ['0x312062', 'str', 'r4, [sp]'], ['0x312064', 'bl', '#0x311d16'], ['0x312068', 'movs', 'r0, #1'], ['0x31206a', 'movs', 'r1, #0xa'], ['0x31206c', 'mov', 'r2, r4'], ['0x31206e', 'ldr', 'r3, [pc, #0x7c]'], ['0x312070', 'b', '#0x3120a6'], ['0x312072', 'movs', 'r0, #1'], ['0x312074', 'movw', 'r1, #0x30e'], ['0x312078', 'mov', 'r2, r5'], ['0x31207a', 'mov', 'r3, r4'], ['0x31207c', 'str', 'r4, [sp]'], ['0x31207e', 'bl', '#0x311d16']]]}
- {'site': '0x31209a', 'target': '0x311d16', 'contexts': [[['0x31207a', 'mov', 'r3, r4'], ['0x31207c', 'str', 'r4, [sp]'], ['0x31207e', 'bl', '#0x311d16'], ['0x312082', 'str', 'r5, [sp]'], ['0x312084', 'movs', 'r0, #1'], ['0x312086', 'movs', 'r1, #0xa'], ['0x312088', 'mov', 'r2, r4'], ['0x31208a', 'ldr', 'r3, [pc, #0x64]'], ['0x31208c', 'b', '#0x3120c6'], ['0x31208e', 'movs', 'r0, #1'], ['0x312090', 'mov.w', 'r1, #0x314'], ['0x312094', 'mov', 'r2, r5'], ['0x312096', 'mov', 'r3, r5'], ['0x312098', 'str', 'r5, [sp]'], ['0x31209a', 'bl', '#0x311d16']], [['0x312078', 'mov', 'r2, r5'], ['0x31207a', 'mov', 'r3, r4'], ['0x31207c', 'str', 'r4, [sp]'], ['0x31207e', 'bl', '#0x311d16'], ['0x312082', 'str', 'r5, [sp]'], ['0x312084', 'movs', 'r0, #1'], ['0x312086', 'movs', 'r1, #0xa'], ['0x312088', 'mov', 'r2, r4'], ['0x31208a', 'ldr', 'r3, [pc, #0x64]'], ['0x31208c', 'b', '#0x3120c6'], ['0x31208e', 'movs', 'r0, #1'], ['0x312090', 'mov.w', 'r1, #0x314'], ['0x312094', 'mov', 'r2, r5'], ['0x312096', 'mov', 'r3, r5'], ['0x312098', 'str', 'r5, [sp]'], ['0x31209a', 'bl', '#0x311d16']]]}
- {'site': '0x3120b8', 'target': '0x311d16', 'contexts': [[['0x312098', 'str', 'r5, [sp]'], ['0x31209a', 'bl', '#0x311d16'], ['0x31209e', 'ldr', 'r3, [pc, #0x54]'], ['0x3120a0', 'movs', 'r0, #1'], ['0x3120a2', 'movs', 'r1, #0xa'], ['0x3120a4', 'mov', 'r2, r5'], ['0x3120a6', 'blx', '#0xdfea8'], ['0x3120aa', 'b', '#0x3120ca'], ['0x3120ac', 'movs', 'r0, #1'], ['0x3120ae', 'movw', 'r1, #0x31a'], ['0x3120b2', 'mov', 'r2, r4'], ['0x3120b4', 'mov', 'r3, r5'], ['0x3120b6', 'str', 'r5, [sp]'], ['0x3120b8', 'bl', '#0x311d16']], [['0x312096', 'mov', 'r3, r5'], ['0x312098', 'str', 'r5, [sp]'], ['0x31209a', 'bl', '#0x311d16'], ['0x31209e', 'ldr', 'r3, [pc, #0x54]'], ['0x3120a0', 'movs', 'r0, #1'], ['0x3120a2', 'movs', 'r1, #0xa'], ['0x3120a4', 'mov', 'r2, r5'], ['0x3120a6', 'blx', '#0xdfea8'], ['0x3120aa', 'b', '#0x3120ca'], ['0x3120ac', 'movs', 'r0, #1'], ['0x3120ae', 'movw', 'r1, #0x31a'], ['0x3120b2', 'mov', 'r2, r4'], ['0x3120b4', 'mov', 'r3, r5'], ['0x3120b6', 'str', 'r5, [sp]'], ['0x3120b8', 'bl', '#0x311d16']]]}
- {'site': '0x312184', 'target': '0x311d16', 'contexts': [[['0x312164', 'str', 'r3, [r6, r0]'], ['0x312166', 'cmp', 'r5, r0'], ['0x312168', 'bne', '#0x31219a'], ['0x31216a', 'adds', 'r3, r2, r1'], ['0x31216c', 'cbz', 'r4, #0x312176'], ['0x31216e', 'ldr', 'r3, [r3, #4]'], ['0x312170', 'movs', 'r0, #1'], ['0x312172', 'strb', 'r3, [r4]'], ['0x312174', 'b', '#0x3121a2'], ['0x312176', 'ldr', 'r5, [r3, #4]'], ['0x312178', 'movs', 'r0, #1'], ['0x31217a', 'movw', 'r1, #0x4b4'], ['0x31217e', 'mov', 'r3, r4'], ['0x312180', 'mov', 'r2, r5'], ['0x312182', 'str', 'r4, [sp]'], ['0x312184', 'bl', '#0x311d16']], [['0x312162', 'ldr.w', 'r5, [r2, r3, lsl #3]'], ['0x312166', 'cmp', 'r5, r0'], ['0x312168', 'bne', '#0x31219a'], ['0x31216a', 'adds', 'r3, r2, r1'], ['0x31216c', 'cbz', 'r4, #0x312176'], ['0x31216e', 'ldr', 'r3, [r3, #4]'], ['0x312170', 'movs', 'r0, #1'], ['0x312172', 'strb', 'r3, [r4]'], ['0x312174', 'b', '#0x3121a2'], ['0x312176', 'ldr', 'r5, [r3, #4]'], ['0x312178', 'movs', 'r0, #1'], ['0x31217a', 'movw', 'r1, #0x4b4'], ['0x31217e', 'mov', 'r3, r4'], ['0x312180', 'mov', 'r2, r5'], ['0x312182', 'str', 'r4, [sp]'], ['0x312184', 'bl', '#0x311d16']]]}
- {'site': '0x31224e', 'target': '0x311d16', 'contexts': [[['0x31222e', 'cbz', 'r5, #0x312242'], ['0x312230', 'movs', 'r0, #0x14'], ['0x312232', 'blx', '#0xdf4b8'], ['0x312236', 'mov', 'r1, r5'], ['0x312238', 'movs', 'r2, #0x60'], ['0x31223a', 'mov', 'r4, r0'], ['0x31223c', 'bl', '#0x2e81c8'], ['0x312240', 'b', '#0x3122ba'], ['0x312242', 'movs', 'r0, #1'], ['0x312244', 'mov.w', 'r1, #0x278'], ['0x312248', 'mov', 'r2, r5'], ['0x31224a', 'mov', 'r3, r5'], ['0x31224c', 'str', 'r5, [sp]'], ['0x31224e', 'bl', '#0x311d16']], [['0x31222c', 'ldr', 'r5, [r7, #0x60]'], ['0x31222e', 'cbz', 'r5, #0x312242'], ['0x312230', 'movs', 'r0, #0x14'], ['0x312232', 'blx', '#0xdf4b8'], ['0x312236', 'mov', 'r1, r5'], ['0x312238', 'movs', 'r2, #0x60'], ['0x31223a', 'mov', 'r4, r0'], ['0x31223c', 'bl', '#0x2e81c8'], ['0x312240', 'b', '#0x3122ba'], ['0x312242', 'movs', 'r0, #1'], ['0x312244', 'mov.w', 'r1, #0x278'], ['0x312248', 'mov', 'r2, r5'], ['0x31224a', 'mov', 'r3, r5'], ['0x31224c', 'str', 'r5, [sp]'], ['0x31224e', 'bl', '#0x311d16']]]}
- {'site': '0x312268', 'target': '0x311d16', 'contexts': [[['0x312248', 'mov', 'r2, r5'], ['0x31224a', 'mov', 'r3, r5'], ['0x31224c', 'str', 'r5, [sp]'], ['0x31224e', 'bl', '#0x311d16'], ['0x312252', 'movs', 'r0, #1'], ['0x312254', 'movs', 'r1, #0xa'], ['0x312256', 'mov', 'r2, r5'], ['0x312258', 'ldr', 'r3, [pc, #0x9c]'], ['0x31225a', 'b', '#0x312294'], ['0x31225c', 'movs', 'r0, #1'], ['0x31225e', 'mov', 'r2, r5'], ['0x312260', 'mov', 'r3, r4'], ['0x312262', 'movw', 'r1, #0x27e'], ['0x312266', 'str', 'r4, [sp]'], ['0x312268', 'bl', '#0x311d16']], [['0x312246', 'strb', 'r6, [r3, #4]'], ['0x312248', 'mov', 'r2, r5'], ['0x31224a', 'mov', 'r3, r5'], ['0x31224c', 'str', 'r5, [sp]'], ['0x31224e', 'bl', '#0x311d16'], ['0x312252', 'movs', 'r0, #1'], ['0x312254', 'movs', 'r1, #0xa'], ['0x312256', 'mov', 'r2, r5'], ['0x312258', 'ldr', 'r3, [pc, #0x9c]'], ['0x31225a', 'b', '#0x312294'], ['0x31225c', 'movs', 'r0, #1'], ['0x31225e', 'mov', 'r2, r5'], ['0x312260', 'mov', 'r3, r4'], ['0x312262', 'movw', 'r1, #0x27e'], ['0x312266', 'str', 'r4, [sp]'], ['0x312268', 'bl', '#0x311d16']]]}
- {'site': '0x312288', 'target': '0x311d16', 'contexts': [[['0x312268', 'bl', '#0x311d16'], ['0x31226c', 'movs', 'r0, #1'], ['0x31226e', 'movs', 'r1, #0xa'], ['0x312270', 'mov', 'r2, r4'], ['0x312272', 'ldr', 'r3, [pc, #0x88]'], ['0x312274', 'str', 'r5, [sp]'], ['0x312276', 'blx', '#0xdfea8'], ['0x31227a', 'b', '#0x3122ba'], ['0x31227c', 'movs', 'r0, #1'], ['0x31227e', 'mov.w', 'r1, #0x284'], ['0x312282', 'mov', 'r2, r5'], ['0x312284', 'mov', 'r3, r5'], ['0x312286', 'str', 'r5, [sp]'], ['0x312288', 'bl', '#0x311d16']], [['0x312266', 'str', 'r4, [sp]'], ['0x312268', 'bl', '#0x311d16'], ['0x31226c', 'movs', 'r0, #1'], ['0x31226e', 'movs', 'r1, #0xa'], ['0x312270', 'mov', 'r2, r4'], ['0x312272', 'ldr', 'r3, [pc, #0x88]'], ['0x312274', 'str', 'r5, [sp]'], ['0x312276', 'blx', '#0xdfea8'], ['0x31227a', 'b', '#0x3122ba'], ['0x31227c', 'movs', 'r0, #1'], ['0x31227e', 'mov.w', 'r1, #0x284'], ['0x312282', 'mov', 'r2, r5'], ['0x312284', 'mov', 'r3, r5'], ['0x312286', 'str', 'r5, [sp]'], ['0x312288', 'bl', '#0x311d16']]]}
- {'site': '0x3122a6', 'target': '0x311d16', 'contexts': [[['0x312286', 'str', 'r5, [sp]'], ['0x312288', 'bl', '#0x311d16'], ['0x31228c', 'ldr', 'r3, [pc, #0x70]'], ['0x31228e', 'movs', 'r0, #1'], ['0x312290', 'movs', 'r1, #0xa'], ['0x312292', 'mov', 'r2, r5'], ['0x312294', 'blx', '#0xdfea8'], ['0x312298', 'b', '#0x3122b8'], ['0x31229a', 'movs', 'r0, #1'], ['0x31229c', 'movw', 'r1, #0x28a'], ['0x3122a0', 'mov', 'r2, r4'], ['0x3122a2', 'mov', 'r3, r5'], ['0x3122a4', 'str', 'r5, [sp]'], ['0x3122a6', 'bl', '#0x311d16']], [['0x312284', 'mov', 'r3, r5'], ['0x312286', 'str', 'r5, [sp]'], ['0x312288', 'bl', '#0x311d16'], ['0x31228c', 'ldr', 'r3, [pc, #0x70]'], ['0x31228e', 'movs', 'r0, #1'], ['0x312290', 'movs', 'r1, #0xa'], ['0x312292', 'mov', 'r2, r5'], ['0x312294', 'blx', '#0xdfea8'], ['0x312298', 'b', '#0x3122b8'], ['0x31229a', 'movs', 'r0, #1'], ['0x31229c', 'movw', 'r1, #0x28a'], ['0x3122a0', 'mov', 'r2, r4'], ['0x3122a2', 'mov', 'r3, r5'], ['0x3122a4', 'str', 'r5, [sp]'], ['0x3122a6', 'bl', '#0x311d16']]]}
- {'site': '0x3122d2', 'target': '0x311d16', 'contexts': [[['0x3122b2', 'str', 'r4, [sp]'], ['0x3122b4', 'blx', '#0xdfea8'], ['0x3122b8', 'mov', 'r4, r5'], ['0x3122ba', 'ldr', 'r1, [r7, #0x60]'], ['0x3122bc', 'cbz', 'r1, #0x3122e4'], ['0x3122be', 'ldr', 'r0, [r6]'], ['0x3122c0', 'blx', '#0xe5560'], ['0x3122c4', 'b', '#0x3122e4'], ['0x3122c6', 'str', 'r0, [sp]'], ['0x3122c8', 'movw', 'r1, #0x295'], ['0x3122cc', 'movs', 'r0, #1'], ['0x3122ce', 'mov', 'r2, r6'], ['0x3122d0', 'mov', 'r3, r4'], ['0x3122d2', 'bl', '#0x311d16']], [['0x3122b0', 'ldr', 'r3, [pc, #0x50]'], ['0x3122b2', 'str', 'r4, [sp]'], ['0x3122b4', 'blx', '#0xdfea8'], ['0x3122b8', 'mov', 'r4, r5'], ['0x3122ba', 'ldr', 'r1, [r7, #0x60]'], ['0x3122bc', 'cbz', 'r1, #0x3122e4'], ['0x3122be', 'ldr', 'r0, [r6]'], ['0x3122c0', 'blx', '#0xe5560'], ['0x3122c4', 'b', '#0x3122e4'], ['0x3122c6', 'str', 'r0, [sp]'], ['0x3122c8', 'movw', 'r1, #0x295'], ['0x3122cc', 'movs', 'r0, #1'], ['0x3122ce', 'mov', 'r2, r6'], ['0x3122d0', 'mov', 'r3, r4'], ['0x3122d2', 'bl', '#0x311d16']]]}
- {'site': '0x31233c', 'target': '0x311d16', 'contexts': [[['0x31231c', 'str', 'r3, [r6, r0]'], ['0x31231e', 'cmp', 'r5, r0'], ['0x312320', 'bne', '#0x312352'], ['0x312322', 'adds', 'r3, r2, r1'], ['0x312324', 'cbz', 'r4, #0x31232e'], ['0x312326', 'ldr', 'r3, [r3, #4]'], ['0x312328', 'movs', 'r0, #1'], ['0x31232a', 'str', 'r3, [r4]'], ['0x31232c', 'b', '#0x31235a'], ['0x31232e', 'ldr', 'r5, [r3, #4]'], ['0x312330', 'movs', 'r0, #1'], ['0x312332', 'movw', 'r1, #0x4ce'], ['0x312336', 'mov', 'r3, r4'], ['0x312338', 'mov', 'r2, r5'], ['0x31233a', 'str', 'r4, [sp]'], ['0x31233c', 'bl', '#0x311d16']], [['0x31231a', 'ldr.w', 'r5, [r2, r3, lsl #3]'], ['0x31231e', 'cmp', 'r5, r0'], ['0x312320', 'bne', '#0x312352'], ['0x312322', 'adds', 'r3, r2, r1'], ['0x312324', 'cbz', 'r4, #0x31232e'], ['0x312326', 'ldr', 'r3, [r3, #4]'], ['0x312328', 'movs', 'r0, #1'], ['0x31232a', 'str', 'r3, [r4]'], ['0x31232c', 'b', '#0x31235a'], ['0x31232e', 'ldr', 'r5, [r3, #4]'], ['0x312330', 'movs', 'r0, #1'], ['0x312332', 'movw', 'r1, #0x4ce'], ['0x312336', 'mov', 'r3, r4'], ['0x312338', 'mov', 'r2, r5'], ['0x31233a', 'str', 'r4, [sp]'], ['0x31233c', 'bl', '#0x311d16']]]}
- {'site': '0x312548', 'target': '0x311d16', 'contexts': [[['0x312528', 'ldc2', 'p5, c7, [r6], #-0x80'], ['0x31252c', 'cmp.w', 'r8, #0'], ['0x312530', 'beq', '#0x312538'], ['0x312532', 'ldrb.w', 'r3, [r5, #0xe1]'], ['0x312536', 'b', '#0x31253a'], ['0x312538', 'movs', 'r3, #0xff'], ['0x31253a', 'strb', 'r3, [r4, #0x15]'], ['0x31253c', 'b', '#0x312578'], ['0x31253e', 'movs', 'r4, #0'], ['0x312540', 'movs', 'r0, #1'], ['0x312542', 'movs', 'r1, #0xd2'], ['0x312544', 'mov', 'r3, r4'], ['0x312546', 'str', 'r4, [sp]'], ['0x312548', 'bl', '#0x311d16']], [['0x312526', 'bl', '#0x311d96'], ['0x31252a', 'strb', 'r0, [r4, #0x14]'], ['0x31252c', 'cmp.w', 'r8, #0'], ['0x312530', 'beq', '#0x312538'], ['0x312532', 'ldrb.w', 'r3, [r5, #0xe1]'], ['0x312536', 'b', '#0x31253a'], ['0x312538', 'movs', 'r3, #0xff'], ['0x31253a', 'strb', 'r3, [r4, #0x15]'], ['0x31253c', 'b', '#0x312578'], ['0x31253e', 'movs', 'r4, #0'], ['0x312540', 'movs', 'r0, #1'], ['0x312542', 'movs', 'r1, #0xd2'], ['0x312544', 'mov', 'r3, r4'], ['0x312546', 'str', 'r4, [sp]'], ['0x312548', 'bl', '#0x311d16']]]}
- {'site': '0x312568', 'target': '0x311d16', 'contexts': [[['0x312548', 'bl', '#0x311d16'], ['0x31254c', 'ldr', 'r3, [r5, #0x14]'], ['0x31254e', 'movs', 'r0, #1'], ['0x312550', 'movs', 'r1, #0xa'], ['0x312552', 'mov', 'r2, r4'], ['0x312554', 'str', 'r3, [sp]'], ['0x312556', 'ldr', 'r3, [pc, #0x84]'], ['0x312558', 'blx', '#0xdfea8'], ['0x31255c', 'b', '#0x312578'], ['0x31255e', 'str', 'r0, [sp]'], ['0x312560', 'movs', 'r1, #0xd8'], ['0x312562', 'movs', 'r0, #1'], ['0x312564', 'mov', 'r2, r5'], ['0x312566', 'mov', 'r3, r5'], ['0x312568', 'bl', '#0x311d16']], [['0x312546', 'str', 'r4, [sp]'], ['0x312548', 'bl', '#0x311d16'], ['0x31254c', 'ldr', 'r3, [r5, #0x14]'], ['0x31254e', 'movs', 'r0, #1'], ['0x312550', 'movs', 'r1, #0xa'], ['0x312552', 'mov', 'r2, r4'], ['0x312554', 'str', 'r3, [sp]'], ['0x312556', 'ldr', 'r3, [pc, #0x84]'], ['0x312558', 'blx', '#0xdfea8'], ['0x31255c', 'b', '#0x312578'], ['0x31255e', 'str', 'r0, [sp]'], ['0x312560', 'movs', 'r1, #0xd8'], ['0x312562', 'movs', 'r0, #1'], ['0x312564', 'mov', 'r2, r5'], ['0x312566', 'mov', 'r3, r5'], ['0x312568', 'bl', '#0x311d16']]]}
- {'site': '0x31258c', 'target': '0x311d16', 'contexts': [[['0x31256c', 'movs', 'r0, #1'], ['0x31256e', 'movs', 'r1, #0xa'], ['0x312570', 'mov', 'r2, r5'], ['0x312572', 'ldr', 'r3, [pc, #0x6c]'], ['0x312574', 'blx', '#0xdfea8'], ['0x312578', 'ldr', 'r3, [r6]'], ['0x31257a', 'mov', 'r0, r6'], ['0x31257c', 'ldr', 'r3, [r3, #8]'], ['0x31257e', 'blx', 'r3'], ['0x312580', 'b', '#0x3125b4'], ['0x312582', 'str', 'r0, [sp]'], ['0x312584', 'movs', 'r1, #0xdf'], ['0x312586', 'movs', 'r0, #1'], ['0x312588', 'mov', 'r2, r6'], ['0x31258a', 'mov', 'r3, r6'], ['0x31258c', 'bl', '#0x311d16']], []]}
- {'site': '0x3125a4', 'target': '0x311d16', 'contexts': [[['0x312584', 'movs', 'r1, #0xdf'], ['0x312586', 'movs', 'r0, #1'], ['0x312588', 'mov', 'r2, r6'], ['0x31258a', 'mov', 'r3, r6'], ['0x31258c', 'bl', '#0x311d16'], ['0x312590', 'movs', 'r0, #1'], ['0x312592', 'movs', 'r1, #0xa'], ['0x312594', 'mov', 'r2, r6'], ['0x312596', 'ldr', 'r3, [pc, #0x4c]'], ['0x312598', 'b', '#0x3125b0'], ['0x31259a', 'movs', 'r0, #1'], ['0x31259c', 'movs', 'r1, #0xe5'], ['0x31259e', 'mov', 'r2, r4'], ['0x3125a0', 'mov', 'r3, r4'], ['0x3125a2', 'str', 'r4, [sp]'], ['0x3125a4', 'bl', '#0x311d16']], [['0x312582', 'str', 'r0, [sp]'], ['0x312584', 'movs', 'r1, #0xdf'], ['0x312586', 'movs', 'r0, #1'], ['0x312588', 'mov', 'r2, r6'], ['0x31258a', 'mov', 'r3, r6'], ['0x31258c', 'bl', '#0x311d16'], ['0x312590', 'movs', 'r0, #1'], ['0x312592', 'movs', 'r1, #0xa'], ['0x312594', 'mov', 'r2, r6'], ['0x312596', 'ldr', 'r3, [pc, #0x4c]'], ['0x312598', 'b', '#0x3125b0'], ['0x31259a', 'movs', 'r0, #1'], ['0x31259c', 'movs', 'r1, #0xe5'], ['0x31259e', 'mov', 'r2, r4'], ['0x3125a0', 'mov', 'r3, r4'], ['0x3125a2', 'str', 'r4, [sp]'], ['0x3125a4', 'bl', '#0x311d16']]]}
- {'site': '0x31263c', 'target': '0x311d16', 'contexts': [[['0x31261c', 'b', '#0x31264c'], ['0x31261e', 'bne', '#0x31264c'], ['0x312620', 'ldr', 'r3, [r0]'], ['0x312622', 'movs', 'r1, #0xa'], ['0x312624', 'movs', 'r0, #1'], ['0x312626', 'str', 'r3, [sp]'], ['0x312628', 'ldr', 'r3, [pc, #0x7c]'], ['0x31262a', 'blx', '#0xdfea8'], ['0x31262e', 'b', '#0x31267a'], ['0x312630', 'movs', 'r0, #1'], ['0x312632', 'mov.w', 'r1, #0x186'], ['0x312636', 'mov', 'r2, r4'], ['0x312638', 'mov', 'r3, r4'], ['0x31263a', 'str', 'r4, [sp]'], ['0x31263c', 'bl', '#0x311d16']], [['0x31261a', 'uxtb', 'r5, r5'], ['0x31261c', 'b', '#0x31264c'], ['0x31261e', 'bne', '#0x31264c'], ['0x312620', 'ldr', 'r3, [r0]'], ['0x312622', 'movs', 'r1, #0xa'], ['0x312624', 'movs', 'r0, #1'], ['0x312626', 'str', 'r3, [sp]'], ['0x312628', 'ldr', 'r3, [pc, #0x7c]'], ['0x31262a', 'blx', '#0xdfea8'], ['0x31262e', 'b', '#0x31267a'], ['0x312630', 'movs', 'r0, #1'], ['0x312632', 'mov.w', 'r1, #0x186'], ['0x312636', 'mov', 'r2, r4'], ['0x312638', 'mov', 'r3, r4'], ['0x31263a', 'str', 'r4, [sp]'], ['0x31263c', 'bl', '#0x311d16']]]}
- {'site': '0x312688', 'target': '0x311d16', 'contexts': [[['0x312668', 'beq', '#0x31269c'], ['0x31266a', 'blo', '#0x312672'], ['0x31266c', 'cmp', 'r5, #2'], ['0x31266e', 'bne', '#0x31267a'], ['0x312670', 'b', '#0x312676'], ['0x312672', 'movs', 'r0, #1'], ['0x312674', 'b', '#0x31269e'], ['0x312676', 'movs', 'r0, #3'], ['0x312678', 'b', '#0x31269e'], ['0x31267a', 'movs', 'r4, #0'], ['0x31267c', 'movs', 'r0, #1'], ['0x31267e', 'movw', 'r1, #0x199'], ['0x312682', 'mov', 'r2, r4'], ['0x312684', 'mov', 'r3, r4'], ['0x312686', 'str', 'r4, [sp]'], ['0x312688', 'bl', '#0x311d16']], [['0x312666', 'cmp', 'r5, #1'], ['0x312668', 'beq', '#0x31269c'], ['0x31266a', 'blo', '#0x312672'], ['0x31266c', 'cmp', 'r5, #2'], ['0x31266e', 'bne', '#0x31267a'], ['0x312670', 'b', '#0x312676'], ['0x312672', 'movs', 'r0, #1'], ['0x312674', 'b', '#0x31269e'], ['0x312676', 'movs', 'r0, #3'], ['0x312678', 'b', '#0x31269e'], ['0x31267a', 'movs', 'r4, #0'], ['0x31267c', 'movs', 'r0, #1'], ['0x31267e', 'movw', 'r1, #0x199'], ['0x312682', 'mov', 'r2, r4'], ['0x312684', 'mov', 'r3, r4'], ['0x312686', 'str', 'r4, [sp]'], ['0x312688', 'bl', '#0x311d16']]]}
- {'site': '0x312706', 'target': '0x311d16', 'contexts': [[['0x3126e6', 'bne', '#0x312716'], ['0x3126e8', 'ldr', 'r3, [r0]'], ['0x3126ea', 'movs', 'r1, #0xa'], ['0x3126ec', 'movs', 'r0, #1'], ['0x3126ee', 'movs', 'r2, #0'], ['0x3126f0', 'str', 'r3, [sp]'], ['0x3126f2', 'ldr', 'r3, [pc, #0x7c]'], ['0x3126f4', 'blx', '#0xdfea8'], ['0x3126f8', 'b', '#0x312744'], ['0x3126fa', 'movs', 'r0, #1'], ['0x3126fc', 'mov.w', 'r1, #0x1c0'], ['0x312700', 'mov', 'r2, r4'], ['0x312702', 'mov', 'r3, r4'], ['0x312704', 'str', 'r4, [sp]'], ['0x312706', 'bl', '#0x311d16']], [['0x3126e4', 'b', '#0x312716'], ['0x3126e6', 'bne', '#0x312716'], ['0x3126e8', 'ldr', 'r3, [r0]'], ['0x3126ea', 'movs', 'r1, #0xa'], ['0x3126ec', 'movs', 'r0, #1'], ['0x3126ee', 'movs', 'r2, #0'], ['0x3126f0', 'str', 'r3, [sp]'], ['0x3126f2', 'ldr', 'r3, [pc, #0x7c]'], ['0x3126f4', 'blx', '#0xdfea8'], ['0x3126f8', 'b', '#0x312744'], ['0x3126fa', 'movs', 'r0, #1'], ['0x3126fc', 'mov.w', 'r1, #0x1c0'], ['0x312700', 'mov', 'r2, r4'], ['0x312702', 'mov', 'r3, r4'], ['0x312704', 'str', 'r4, [sp]'], ['0x312706', 'bl', '#0x311d16']]]}
- {'site': '0x312752', 'target': '0x311d16', 'contexts': [[['0x312732', 'beq', '#0x312766'], ['0x312734', 'blo', '#0x31273c'], ['0x312736', 'cmp', 'r5, #2'], ['0x312738', 'bne', '#0x312744'], ['0x31273a', 'b', '#0x312740'], ['0x31273c', 'movs', 'r0, #4'], ['0x31273e', 'b', '#0x312768'], ['0x312740', 'movs', 'r0, #6'], ['0x312742', 'b', '#0x312768'], ['0x312744', 'movs', 'r4, #0'], ['0x312746', 'movs', 'r0, #1'], ['0x312748', 'movw', 'r1, #0x1d3'], ['0x31274c', 'mov', 'r2, r4'], ['0x31274e', 'mov', 'r3, r4'], ['0x312750', 'str', 'r4, [sp]'], ['0x312752', 'bl', '#0x311d16']], [['0x312730', 'cmp', 'r5, #1'], ['0x312732', 'beq', '#0x312766'], ['0x312734', 'blo', '#0x31273c'], ['0x312736', 'cmp', 'r5, #2'], ['0x312738', 'bne', '#0x312744'], ['0x31273a', 'b', '#0x312740'], ['0x31273c', 'movs', 'r0, #4'], ['0x31273e', 'b', '#0x312768'], ['0x312740', 'movs', 'r0, #6'], ['0x312742', 'b', '#0x312768'], ['0x312744', 'movs', 'r4, #0'], ['0x312746', 'movs', 'r0, #1'], ['0x312748', 'movw', 'r1, #0x1d3'], ['0x31274c', 'mov', 'r2, r4'], ['0x31274e', 'mov', 'r3, r4'], ['0x312750', 'str', 'r4, [sp]'], ['0x312752', 'bl', '#0x311d16']]]}
- {'site': '0x312806', 'target': '0x311d16', 'contexts': [[['0x3127e6', 'b', '#0x3127f6'], ['0x3127e8', 'ldrb', 'r3, [r4, #0x11]'], ['0x3127ea', 'cbz', 'r3, #0x3127f0'], ['0x3127ec', 'movs', 'r3, #0xe'], ['0x3127ee', 'b', '#0x3127f6'], ['0x3127f0', 'ldrb', 'r3, [r4, #0x13]'], ['0x3127f2', 'cbz', 'r3, #0x3127f6'], ['0x3127f4', 'movs', 'r3, #0xf'], ['0x3127f6', 'str', 'r3, [r4]'], ['0x3127f8', 'b', '#0x312816'], ['0x3127fa', 'movs', 'r0, #1'], ['0x3127fc', 'movw', 'r1, #0x131'], ['0x312800', 'mov', 'r2, r4'], ['0x312802', 'mov', 'r3, r4'], ['0x312804', 'str', 'r4, [sp]'], ['0x312806', 'bl', '#0x311d16']], [['0x3127e4', 'movs', 'r3, #0xb'], ['0x3127e6', 'b', '#0x3127f6'], ['0x3127e8', 'ldrb', 'r3, [r4, #0x11]'], ['0x3127ea', 'cbz', 'r3, #0x3127f0'], ['0x3127ec', 'movs', 'r3, #0xe'], ['0x3127ee', 'b', '#0x3127f6'], ['0x3127f0', 'ldrb', 'r3, [r4, #0x13]'], ['0x3127f2', 'cbz', 'r3, #0x3127f6'], ['0x3127f4', 'movs', 'r3, #0xf'], ['0x3127f6', 'str', 'r3, [r4]'], ['0x3127f8', 'b', '#0x312816'], ['0x3127fa', 'movs', 'r0, #1'], ['0x3127fc', 'movw', 'r1, #0x131'], ['0x312800', 'mov', 'r2, r4'], ['0x312802', 'mov', 'r3, r4'], ['0x312804', 'str', 'r4, [sp]'], ['0x312806', 'bl', '#0x311d16']]]}
- {'site': '0x3128ca', 'target': '0x311d16', 'contexts': [[['0x3128aa', 'ldrb', 'r2, [r4, #0x11]'], ['0x3128ac', 'b', '#0x3128bc'], ['0x3128ae', 'cmp', 'r5, #0xb'], ['0x3128b0', 'bne', '#0x3128b6'], ['0x3128b2', 'ldrb', 'r2, [r4, #0x13]'], ['0x3128b4', 'b', '#0x3128bc'], ['0x3128b6', 'cmp', 'r5, #0xc'], ['0x3128b8', 'bne', '#0x3128fc'], ['0x3128ba', 'ldrb', 'r2, [r4, #0x14]'], ['0x3128bc', 'cbz', 'r2, #0x3128fc'], ['0x3128be', 'movs', 'r0, #0'], ['0x3128c0', 'movw', 'r1, #0x1f7'], ['0x3128c4', 'str', 'r0, [sp]'], ['0x3128c6', 'ldr', 'r2, [r3]'], ['0x3128c8', 'mov', 'r3, r0'], ['0x3128ca', 'bl', '#0x311d16']], [['0x3128a8', 'bne', '#0x3128ae'], ['0x3128aa', 'ldrb', 'r2, [r4, #0x11]'], ['0x3128ac', 'b', '#0x3128bc'], ['0x3128ae', 'cmp', 'r5, #0xb'], ['0x3128b0', 'bne', '#0x3128b6'], ['0x3128b2', 'ldrb', 'r2, [r4, #0x13]'], ['0x3128b4', 'b', '#0x3128bc'], ['0x3128b6', 'cmp', 'r5, #0xc'], ['0x3128b8', 'bne', '#0x3128fc'], ['0x3128ba', 'ldrb', 'r2, [r4, #0x14]'], ['0x3128bc', 'cbz', 'r2, #0x3128fc'], ['0x3128be', 'movs', 'r0, #0'], ['0x3128c0', 'movw', 'r1, #0x1f7'], ['0x3128c4', 'str', 'r0, [sp]'], ['0x3128c6', 'ldr', 'r2, [r3]'], ['0x3128c8', 'mov', 'r3, r0'], ['0x3128ca', 'bl', '#0x311d16']]]}
- {'site': '0x3128ec', 'target': '0x311d16', 'contexts': [[], [['0x3128ca', 'bl', '#0x311d16'], ['0x3128ce', 'adds', 'r0, r7, #4'], ['0x3128d0', 'bl', '#0x312394'], ['0x3128d4', 'mov', 'r3, r0'], ['0x3128d6', 'mov', 'r0, r6'], ['0x3128d8', 'ldr', 'r1, [r3]'], ['0x3128da', 'blx', '#0xdf79c'], ['0x3128de', 'b', '#0x3128fc'], ['0x3128e0', 'movs', 'r0, #1'], ['0x3128e2', 'mov.w', 'r1, #0x1fe'], ['0x3128e6', 'mov', 'r2, r4'], ['0x3128e8', 'mov', 'r3, r4'], ['0x3128ea', 'str', 'r4, [sp]'], ['0x3128ec', 'bl', '#0x311d16']]]}
- {'site': '0x312924', 'target': '0x311d16', 'contexts': [[['0x312904', 'bl', '#0x312450'], ['0x312908', 'mov', 'r1, r7'], ['0x31290a', 'str', 'r0, [r7]'], ['0x31290c', 'adds', 'r0, r7, #4'], ['0x31290e', 'bl', '#0x312384'], ['0x312912', 'cmp', 'r0, #0'], ['0x312914', 'bne', '#0x312852'], ['0x312916', 'b', '#0x312934'], ['0x312918', 'str', 'r1, [sp]'], ['0x31291a', 'movs', 'r0, #1'], ['0x31291c', 'movw', 'r1, #0x206'], ['0x312920', 'mov', 'r2, r6'], ['0x312922', 'mov', 'r3, r6'], ['0x312924', 'bl', '#0x311d16']], [['0x312902', 'stc2l', 'p7, c15, [sp, #-0x3fc]'], ['0x312906', 'stc2', 'p6, c4, [r4, #0xe4]!'], ['0x31290a', 'str', 'r0, [r7]'], ['0x31290c', 'adds', 'r0, r7, #4'], ['0x31290e', 'bl', '#0x312384'], ['0x312912', 'cmp', 'r0, #0'], ['0x312914', 'bne', '#0x312852'], ['0x312916', 'b', '#0x312934'], ['0x312918', 'str', 'r1, [sp]'], ['0x31291a', 'movs', 'r0, #1'], ['0x31291c', 'movw', 'r1, #0x206'], ['0x312920', 'mov', 'r2, r6'], ['0x312922', 'mov', 'r3, r6'], ['0x312924', 'bl', '#0x311d16']]]}
- {'site': '0x312976', 'target': '0x311d16', 'contexts': [[['0x312956', 'adds', 'r0, r7, #4'], ['0x312958', 'bl', '#0x312394'], ['0x31295c', 'ldr', 'r2, [r0, #4]'], ['0x31295e', 'mov', 'r3, r0'], ['0x312960', 'ldr', 'r2, [r2]'], ['0x312962', 'cmp', 'r2, r6'], ['0x312964', 'bne', '#0x312992'], ['0x312966', 'cbz', 'r4, #0x31297e'], ['0x312968', 'ldr', 'r3, [r0]'], ['0x31296a', 'movw', 'r1, #0x331'], ['0x31296e', 'movs', 'r0, #0'], ['0x312970', 'mov', 'r2, r6'], ['0x312972', 'str', 'r0, [sp]'], ['0x312974', 'str', 'r3, [r4]'], ['0x312976', 'bl', '#0x311d16']], [['0x312954', 'b', '#0x31299a'], ['0x312956', 'adds', 'r0, r7, #4'], ['0x312958', 'bl', '#0x312394'], ['0x31295c', 'ldr', 'r2, [r0, #4]'], ['0x31295e', 'mov', 'r3, r0'], ['0x312960', 'ldr', 'r2, [r2]'], ['0x312962', 'cmp', 'r2, r6'], ['0x312964', 'bne', '#0x312992'], ['0x312966', 'cbz', 'r4, #0x31297e'], ['0x312968', 'ldr', 'r3, [r0]'], ['0x31296a', 'movw', 'r1, #0x331'], ['0x31296e', 'movs', 'r0, #0'], ['0x312970', 'mov', 'r2, r6'], ['0x312972', 'str', 'r0, [sp]'], ['0x312974', 'str', 'r3, [r4]'], ['0x312976', 'bl', '#0x311d16']]]}
- {'site': '0x31298a', 'target': '0x311d16', 'contexts': [[['0x31296a', 'movw', 'r1, #0x331'], ['0x31296e', 'movs', 'r0, #0'], ['0x312970', 'mov', 'r2, r6'], ['0x312972', 'str', 'r0, [sp]'], ['0x312974', 'str', 'r3, [r4]'], ['0x312976', 'bl', '#0x311d16'], ['0x31297a', 'movs', 'r0, #1'], ['0x31297c', 'b', '#0x3129c0'], ['0x31297e', 'str', 'r4, [sp]'], ['0x312980', 'movs', 'r0, #1'], ['0x312982', 'ldr', 'r2, [r3]'], ['0x312984', 'movw', 'r1, #0x337'], ['0x312988', 'mov', 'r3, r4'], ['0x31298a', 'bl', '#0x311d16']], [['0x312968', 'ldr', 'r3, [r0]'], ['0x31296a', 'movw', 'r1, #0x331'], ['0x31296e', 'movs', 'r0, #0'], ['0x312970', 'mov', 'r2, r6'], ['0x312972', 'str', 'r0, [sp]'], ['0x312974', 'str', 'r3, [r4]'], ['0x312976', 'bl', '#0x311d16'], ['0x31297a', 'movs', 'r0, #1'], ['0x31297c', 'b', '#0x3129c0'], ['0x31297e', 'str', 'r4, [sp]'], ['0x312980', 'movs', 'r0, #1'], ['0x312982', 'ldr', 'r2, [r3]'], ['0x312984', 'movw', 'r1, #0x337'], ['0x312988', 'mov', 'r3, r4'], ['0x31298a', 'bl', '#0x311d16']]]}
- {'site': '0x3129ba', 'target': '0x311d16', 'contexts': [[['0x31299a', 'bl', '#0x312450'], ['0x31299e', 'mov', 'r1, r7'], ['0x3129a0', 'str', 'r0, [r7]'], ['0x3129a2', 'adds', 'r0, r7, #4'], ['0x3129a4', 'bl', '#0x312384'], ['0x3129a8', 'mov', 'r5, r0'], ['0x3129aa', 'cmp', 'r0, #0'], ['0x3129ac', 'bne', '#0x312956'], ['0x3129ae', 'str', 'r0, [sp]'], ['0x3129b0', 'movw', 'r1, #0x33f'], ['0x3129b4', 'movs', 'r0, #1'], ['0x3129b6', 'mov', 'r2, r6'], ['0x3129b8', 'mov', 'r3, r5'], ['0x3129ba', 'bl', '#0x311d16']], [['0x312998', 'stc2', 'p7, c15, [r2, #-0x3fc]'], ['0x31299c', 'ldc2l', 'p6, c4, [sb, #-0xe4]'], ['0x3129a0', 'str', 'r0, [r7]'], ['0x3129a2', 'adds', 'r0, r7, #4'], ['0x3129a4', 'bl', '#0x312384'], ['0x3129a8', 'mov', 'r5, r0'], ['0x3129aa', 'cmp', 'r0, #0'], ['0x3129ac', 'bne', '#0x312956'], ['0x3129ae', 'str', 'r0, [sp]'], ['0x3129b0', 'movw', 'r1, #0x33f'], ['0x3129b4', 'movs', 'r0, #1'], ['0x3129b6', 'mov', 'r2, r6'], ['0x3129b8', 'mov', 'r3, r5'], ['0x3129ba', 'bl', '#0x311d16']]]}
- {'site': '0x312a02', 'target': '0x311d16', 'contexts': [[['0x3129e2', 'ldr', 'r2, [r3]'], ['0x3129e4', 'cmp', 'r2, r5'], ['0x3129e6', 'bne', '#0x312a40'], ['0x3129e8', 'ldr', 'r2, [r3, #4]'], ['0x3129ea', 'cmp.w', 'r2, #-1'], ['0x3129ee', 'beq', '#0x312a20'], ['0x3129f0', 'cbz', 'r4, #0x3129f8'], ['0x3129f2', 'str', 'r2, [r4]'], ['0x3129f4', 'movs', 'r4, #1'], ['0x3129f6', 'b', '#0x312a5c'], ['0x3129f8', 'mov', 'r3, r4'], ['0x3129fa', 'movs', 'r0, #1'], ['0x3129fc', 'movw', 'r1, #0x35a'], ['0x312a00', 'str', 'r4, [sp]'], ['0x312a02', 'bl', '#0x311d16']], [['0x3129e0', 'ldr', 'r3, [r0, #4]'], ['0x3129e2', 'ldr', 'r2, [r3]'], ['0x3129e4', 'cmp', 'r2, r5'], ['0x3129e6', 'bne', '#0x312a40'], ['0x3129e8', 'ldr', 'r2, [r3, #4]'], ['0x3129ea', 'cmp.w', 'r2, #-1'], ['0x3129ee', 'beq', '#0x312a20'], ['0x3129f0', 'cbz', 'r4, #0x3129f8'], ['0x3129f2', 'str', 'r2, [r4]'], ['0x3129f4', 'movs', 'r4, #1'], ['0x3129f6', 'b', '#0x312a5c'], ['0x3129f8', 'mov', 'r3, r4'], ['0x3129fa', 'movs', 'r0, #1'], ['0x3129fc', 'movw', 'r1, #0x35a'], ['0x312a00', 'str', 'r4, [sp]'], ['0x312a02', 'bl', '#0x311d16']]]}
- {'site': '0x312a2e', 'target': '0x311d16', 'contexts': [[['0x312a0e', 'mov', 'r2, r4'], ['0x312a10', 'ldr', 'r3, [r0, #4]'], ['0x312a12', 'movs', 'r0, #1'], ['0x312a14', 'ldr', 'r3, [r3, #4]'], ['0x312a16', 'str', 'r3, [sp]'], ['0x312a18', 'ldr', 'r3, [pc, #0x4c]'], ['0x312a1a', 'blx', '#0xdfea8'], ['0x312a1e', 'b', '#0x312a5c'], ['0x312a20', 'movs', 'r4, #0'], ['0x312a22', 'movs', 'r0, #1'], ['0x312a24', 'mov', 'r2, r4'], ['0x312a26', 'mov', 'r3, r4'], ['0x312a28', 'movw', 'r1, #0x361'], ['0x312a2c', 'str', 'r4, [sp]'], ['0x312a2e', 'bl', '#0x311d16']], [['0x312a0c', 'movs', 'r1, #0xa'], ['0x312a0e', 'mov', 'r2, r4'], ['0x312a10', 'ldr', 'r3, [r0, #4]'], ['0x312a12', 'movs', 'r0, #1'], ['0x312a14', 'ldr', 'r3, [r3, #4]'], ['0x312a16', 'str', 'r3, [sp]'], ['0x312a18', 'ldr', 'r3, [pc, #0x4c]'], ['0x312a1a', 'blx', '#0xdfea8'], ['0x312a1e', 'b', '#0x312a5c'], ['0x312a20', 'movs', 'r4, #0'], ['0x312a22', 'movs', 'r0, #1'], ['0x312a24', 'mov', 'r2, r4'], ['0x312a26', 'mov', 'r3, r4'], ['0x312a28', 'movw', 'r1, #0x361'], ['0x312a2c', 'str', 'r4, [sp]'], ['0x312a2e', 'bl', '#0x311d16']]]}
- {'site': '0x312b08', 'target': '0x311d16', 'contexts': [[['0x312ae8', 'bl', '#0x312384'], ['0x312aec', 'mov', 'r4, r0'], ['0x312aee', 'cmp', 'r0, #0'], ['0x312af0', 'bne', '#0x312ac4'], ['0x312af2', 'b', '#0x312afc'], ['0x312af4', 'add.w', 'r7, r7, #8'], ['0x312af8', 'mov', 'sp, r7'], ['0x312afa', 'pop', '{r4, r5, r7, pc}'], ['0x312afc', 'str', 'r0, [sp]'], ['0x312afe', 'movw', 'r1, #0x3a7'], ['0x312b02', 'movs', 'r0, #1'], ['0x312b04', 'mov', 'r2, r5'], ['0x312b06', 'mov', 'r3, r4'], ['0x312b08', 'bl', '#0x311d16']], [['0x312ae6', 'adds', 'r0, r7, #4'], ['0x312ae8', 'bl', '#0x312384'], ['0x312aec', 'mov', 'r4, r0'], ['0x312aee', 'cmp', 'r0, #0'], ['0x312af0', 'bne', '#0x312ac4'], ['0x312af2', 'b', '#0x312afc'], ['0x312af4', 'add.w', 'r7, r7, #8'], ['0x312af8', 'mov', 'sp, r7'], ['0x312afa', 'pop', '{r4, r5, r7, pc}'], ['0x312afc', 'str', 'r0, [sp]'], ['0x312afe', 'movw', 'r1, #0x3a7'], ['0x312b02', 'movs', 'r0, #1'], ['0x312b04', 'mov', 'r2, r5'], ['0x312b06', 'mov', 'r3, r4'], ['0x312b08', 'bl', '#0x311d16']]]}
- {'site': '0x312b5a', 'target': '0x311d16', 'contexts': [[['0x312b3a', 'bl', '#0x312450'], ['0x312b3e', 'mov', 'r1, r7'], ['0x312b40', 'str', 'r0, [r7]'], ['0x312b42', 'adds', 'r0, r7, #4'], ['0x312b44', 'bl', '#0x312384'], ['0x312b48', 'mov', 'r4, r0'], ['0x312b4a', 'cmp', 'r0, #0'], ['0x312b4c', 'bne', '#0x312b20'], ['0x312b4e', 'str', 'r0, [sp]'], ['0x312b50', 'movw', 'r1, #0x41a'], ['0x312b54', 'movs', 'r0, #1'], ['0x312b56', 'mov', 'r2, r5'], ['0x312b58', 'mov', 'r3, r4'], ['0x312b5a', 'bl', '#0x311d16']], [['0x312b38', 'ldc2', 'p7, c15, [r2], #-0x3fc'], ['0x312b3c', 'stc2', 'p6, c4, [sb], {0x39}'], ['0x312b40', 'str', 'r0, [r7]'], ['0x312b42', 'adds', 'r0, r7, #4'], ['0x312b44', 'bl', '#0x312384'], ['0x312b48', 'mov', 'r4, r0'], ['0x312b4a', 'cmp', 'r0, #0'], ['0x312b4c', 'bne', '#0x312b20'], ['0x312b4e', 'str', 'r0, [sp]'], ['0x312b50', 'movw', 'r1, #0x41a'], ['0x312b54', 'movs', 'r0, #1'], ['0x312b56', 'mov', 'r2, r5'], ['0x312b58', 'mov', 'r3, r4'], ['0x312b5a', 'bl', '#0x311d16']]]}
- {'site': '0x312ba2', 'target': '0x311d16', 'contexts': [[['0x312b82', 'cbz', 'r4, #0x312baa'], ['0x312b84', 'ldr', 'r2, [r4]'], ['0x312b86', 'cmp', 'r2, r5'], ['0x312b88', 'bne', '#0x312bc6'], ['0x312b8a', 'ldrb', 'r2, [r4, #8]'], ['0x312b8c', 'cbz', 'r2, #0x312bc6'], ['0x312b8e', 'ldrb', 'r2, [r4, #9]'], ['0x312b90', 'cbz', 'r2, #0x312bc6'], ['0x312b92', 'ldrb', 'r2, [r4, #0x12]'], ['0x312b94', 'cbz', 'r2, #0x312bc6'], ['0x312b96', 'movs', 'r0, #0'], ['0x312b98', 'movw', 'r1, #0x42f'], ['0x312b9c', 'str', 'r0, [sp]'], ['0x312b9e', 'mov', 'r2, r5'], ['0x312ba0', 'ldr', 'r3, [r3]'], ['0x312ba2', 'bl', '#0x311d16']], [['0x312b80', 'mov', 'r3, r0'], ['0x312b82', 'cbz', 'r4, #0x312baa'], ['0x312b84', 'ldr', 'r2, [r4]'], ['0x312b86', 'cmp', 'r2, r5'], ['0x312b88', 'bne', '#0x312bc6'], ['0x312b8a', 'ldrb', 'r2, [r4, #8]'], ['0x312b8c', 'cbz', 'r2, #0x312bc6'], ['0x312b8e', 'ldrb', 'r2, [r4, #9]'], ['0x312b90', 'cbz', 'r2, #0x312bc6'], ['0x312b92', 'ldrb', 'r2, [r4, #0x12]'], ['0x312b94', 'cbz', 'r2, #0x312bc6'], ['0x312b96', 'movs', 'r0, #0'], ['0x312b98', 'movw', 'r1, #0x42f'], ['0x312b9c', 'str', 'r0, [sp]'], ['0x312b9e', 'mov', 'r2, r5'], ['0x312ba0', 'ldr', 'r3, [r3]'], ['0x312ba2', 'bl', '#0x311d16']]]}
- {'site': '0x312bb6', 'target': '0x311d16', 'contexts': [[['0x312b96', 'movs', 'r0, #0'], ['0x312b98', 'movw', 'r1, #0x42f'], ['0x312b9c', 'str', 'r0, [sp]'], ['0x312b9e', 'mov', 'r2, r5'], ['0x312ba0', 'ldr', 'r3, [r3]'], ['0x312ba2', 'bl', '#0x311d16'], ['0x312ba6', 'movs', 'r0, #1'], ['0x312ba8', 'b', '#0x312be0'], ['0x312baa', 'movs', 'r0, #1'], ['0x312bac', 'movw', 'r1, #0x437'], ['0x312bb0', 'mov', 'r2, r4'], ['0x312bb2', 'mov', 'r3, r4'], ['0x312bb4', 'str', 'r4, [sp]'], ['0x312bb6', 'bl', '#0x311d16']], [['0x312b94', 'cbz', 'r2, #0x312bc6'], ['0x312b96', 'movs', 'r0, #0'], ['0x312b98', 'movw', 'r1, #0x42f'], ['0x312b9c', 'str', 'r0, [sp]'], ['0x312b9e', 'mov', 'r2, r5'], ['0x312ba0', 'ldr', 'r3, [r3]'], ['0x312ba2', 'bl', '#0x311d16'], ['0x312ba6', 'movs', 'r0, #1'], ['0x312ba8', 'b', '#0x312be0'], ['0x312baa', 'movs', 'r0, #1'], ['0x312bac', 'movw', 'r1, #0x437'], ['0x312bb0', 'mov', 'r2, r4'], ['0x312bb2', 'mov', 'r3, r4'], ['0x312bb4', 'str', 'r4, [sp]'], ['0x312bb6', 'bl', '#0x311d16']]]}
- {'site': '0x312c26', 'target': '0x311d16', 'contexts': [[['0x312c06', 'bne', '#0x312c4a'], ['0x312c08', 'ldr', 'r4, [r0, #4]'], ['0x312c0a', 'cbz', 'r4, #0x312c2e'], ['0x312c0c', 'ldrb', 'r3, [r4, #8]'], ['0x312c0e', 'cbz', 'r3, #0x312c4a'], ['0x312c10', 'ldrb', 'r3, [r4, #9]'], ['0x312c12', 'cbz', 'r3, #0x312c4a'], ['0x312c14', 'ldrb', 'r3, [r4, #0x12]'], ['0x312c16', 'cbz', 'r3, #0x312c4a'], ['0x312c18', 'ldr', 'r3, [r4]'], ['0x312c1a', 'movs', 'r0, #0'], ['0x312c1c', 'mov.w', 'r1, #0x450'], ['0x312c20', 'mov', 'r2, r5'], ['0x312c22', 'str', 'r3, [sp]'], ['0x312c24', 'mov', 'r3, r5'], ['0x312c26', 'bl', '#0x311d16']], [['0x312c04', 'cmp', 'r3, r5'], ['0x312c06', 'bne', '#0x312c4a'], ['0x312c08', 'ldr', 'r4, [r0, #4]'], ['0x312c0a', 'cbz', 'r4, #0x312c2e'], ['0x312c0c', 'ldrb', 'r3, [r4, #8]'], ['0x312c0e', 'cbz', 'r3, #0x312c4a'], ['0x312c10', 'ldrb', 'r3, [r4, #9]'], ['0x312c12', 'cbz', 'r3, #0x312c4a'], ['0x312c14', 'ldrb', 'r3, [r4, #0x12]'], ['0x312c16', 'cbz', 'r3, #0x312c4a'], ['0x312c18', 'ldr', 'r3, [r4]'], ['0x312c1a', 'movs', 'r0, #0'], ['0x312c1c', 'mov.w', 'r1, #0x450'], ['0x312c20', 'mov', 'r2, r5'], ['0x312c22', 'str', 'r3, [sp]'], ['0x312c24', 'mov', 'r3, r5'], ['0x312c26', 'bl', '#0x311d16']]]}
- {'site': '0x312c3a', 'target': '0x311d16', 'contexts': [[['0x312c1a', 'movs', 'r0, #0'], ['0x312c1c', 'mov.w', 'r1, #0x450'], ['0x312c20', 'mov', 'r2, r5'], ['0x312c22', 'str', 'r3, [sp]'], ['0x312c24', 'mov', 'r3, r5'], ['0x312c26', 'bl', '#0x311d16'], ['0x312c2a', 'movs', 'r0, #1'], ['0x312c2c', 'b', '#0x312c64'], ['0x312c2e', 'movs', 'r0, #1'], ['0x312c30', 'mov.w', 'r1, #0x458'], ['0x312c34', 'mov', 'r2, r4'], ['0x312c36', 'mov', 'r3, r4'], ['0x312c38', 'str', 'r4, [sp]'], ['0x312c3a', 'bl', '#0x311d16']], [['0x312c18', 'ldr', 'r3, [r4]'], ['0x312c1a', 'movs', 'r0, #0'], ['0x312c1c', 'mov.w', 'r1, #0x450'], ['0x312c20', 'mov', 'r2, r5'], ['0x312c22', 'str', 'r3, [sp]'], ['0x312c24', 'mov', 'r3, r5'], ['0x312c26', 'bl', '#0x311d16'], ['0x312c2a', 'movs', 'r0, #1'], ['0x312c2c', 'b', '#0x312c64'], ['0x312c2e', 'movs', 'r0, #1'], ['0x312c30', 'mov.w', 'r1, #0x458'], ['0x312c34', 'mov', 'r2, r4'], ['0x312c36', 'mov', 'r3, r4'], ['0x312c38', 'str', 'r4, [sp]'], ['0x312c3a', 'bl', '#0x311d16']]]}
- {'site': '0x312ca2', 'target': '0x311d16', 'contexts': [[['0x312c82', 'bl', '#0x312394'], ['0x312c86', 'ldr', 'r4, [r0, #4]'], ['0x312c88', 'mov', 'r3, r0'], ['0x312c8a', 'cbz', 'r4, #0x312caa'], ['0x312c8c', 'ldr', 'r2, [r4]'], ['0x312c8e', 'cmp', 'r2, r5'], ['0x312c90', 'bne', '#0x312cc6'], ['0x312c92', 'ldrb', 'r2, [r4, #0x14]'], ['0x312c94', 'cbz', 'r2, #0x312cc6'], ['0x312c96', 'movs', 'r0, #0'], ['0x312c98', 'movw', 'r1, #0x471'], ['0x312c9c', 'str', 'r0, [sp]'], ['0x312c9e', 'mov', 'r2, r5'], ['0x312ca0', 'ldr', 'r3, [r3]'], ['0x312ca2', 'bl', '#0x311d16']], [['0x312c80', 'adds', 'r0, r7, #4'], ['0x312c82', 'bl', '#0x312394'], ['0x312c86', 'ldr', 'r4, [r0, #4]'], ['0x312c88', 'mov', 'r3, r0'], ['0x312c8a', 'cbz', 'r4, #0x312caa'], ['0x312c8c', 'ldr', 'r2, [r4]'], ['0x312c8e', 'cmp', 'r2, r5'], ['0x312c90', 'bne', '#0x312cc6'], ['0x312c92', 'ldrb', 'r2, [r4, #0x14]'], ['0x312c94', 'cbz', 'r2, #0x312cc6'], ['0x312c96', 'movs', 'r0, #0'], ['0x312c98', 'movw', 'r1, #0x471'], ['0x312c9c', 'str', 'r0, [sp]'], ['0x312c9e', 'mov', 'r2, r5'], ['0x312ca0', 'ldr', 'r3, [r3]'], ['0x312ca2', 'bl', '#0x311d16']]]}
- {'site': '0x312cb6', 'target': '0x311d16', 'contexts': [[['0x312c96', 'movs', 'r0, #0'], ['0x312c98', 'movw', 'r1, #0x471'], ['0x312c9c', 'str', 'r0, [sp]'], ['0x312c9e', 'mov', 'r2, r5'], ['0x312ca0', 'ldr', 'r3, [r3]'], ['0x312ca2', 'bl', '#0x311d16'], ['0x312ca6', 'movs', 'r0, #1'], ['0x312ca8', 'b', '#0x312ce0'], ['0x312caa', 'movs', 'r0, #1'], ['0x312cac', 'movw', 'r1, #0x479'], ['0x312cb0', 'mov', 'r2, r4'], ['0x312cb2', 'mov', 'r3, r4'], ['0x312cb4', 'str', 'r4, [sp]'], ['0x312cb6', 'bl', '#0x311d16']], [['0x312c94', 'cbz', 'r2, #0x312cc6'], ['0x312c96', 'movs', 'r0, #0'], ['0x312c98', 'movw', 'r1, #0x471'], ['0x312c9c', 'str', 'r0, [sp]'], ['0x312c9e', 'mov', 'r2, r5'], ['0x312ca0', 'ldr', 'r3, [r3]'], ['0x312ca2', 'bl', '#0x311d16'], ['0x312ca6', 'movs', 'r0, #1'], ['0x312ca8', 'b', '#0x312ce0'], ['0x312caa', 'movs', 'r0, #1'], ['0x312cac', 'movw', 'r1, #0x479'], ['0x312cb0', 'mov', 'r2, r4'], ['0x312cb2', 'mov', 'r3, r4'], ['0x312cb4', 'str', 'r4, [sp]'], ['0x312cb6', 'bl', '#0x311d16']]]}
- {'site': '0x312d1e', 'target': '0x311d16', 'contexts': [[['0x312cfe', 'bl', '#0x312394'], ['0x312d02', 'ldr', 'r3, [r0]'], ['0x312d04', 'cmp', 'r3, r5'], ['0x312d06', 'bne', '#0x312d42'], ['0x312d08', 'ldr', 'r4, [r0, #4]'], ['0x312d0a', 'cbz', 'r4, #0x312d26'], ['0x312d0c', 'ldrb', 'r3, [r4, #0x14]'], ['0x312d0e', 'cbz', 'r3, #0x312d42'], ['0x312d10', 'ldr', 'r3, [r4]'], ['0x312d12', 'movs', 'r0, #0'], ['0x312d14', 'movw', 'r1, #0x492'], ['0x312d18', 'mov', 'r2, r5'], ['0x312d1a', 'str', 'r3, [sp]'], ['0x312d1c', 'mov', 'r3, r5'], ['0x312d1e', 'bl', '#0x311d16']], [['0x312cfc', 'adds', 'r0, r7, #4'], ['0x312cfe', 'bl', '#0x312394'], ['0x312d02', 'ldr', 'r3, [r0]'], ['0x312d04', 'cmp', 'r3, r5'], ['0x312d06', 'bne', '#0x312d42'], ['0x312d08', 'ldr', 'r4, [r0, #4]'], ['0x312d0a', 'cbz', 'r4, #0x312d26'], ['0x312d0c', 'ldrb', 'r3, [r4, #0x14]'], ['0x312d0e', 'cbz', 'r3, #0x312d42'], ['0x312d10', 'ldr', 'r3, [r4]'], ['0x312d12', 'movs', 'r0, #0'], ['0x312d14', 'movw', 'r1, #0x492'], ['0x312d18', 'mov', 'r2, r5'], ['0x312d1a', 'str', 'r3, [sp]'], ['0x312d1c', 'mov', 'r3, r5'], ['0x312d1e', 'bl', '#0x311d16']]]}
- {'site': '0x312d32', 'target': '0x311d16', 'contexts': [[['0x312d12', 'movs', 'r0, #0'], ['0x312d14', 'movw', 'r1, #0x492'], ['0x312d18', 'mov', 'r2, r5'], ['0x312d1a', 'str', 'r3, [sp]'], ['0x312d1c', 'mov', 'r3, r5'], ['0x312d1e', 'bl', '#0x311d16'], ['0x312d22', 'movs', 'r0, #1'], ['0x312d24', 'b', '#0x312d5c'], ['0x312d26', 'movs', 'r0, #1'], ['0x312d28', 'movw', 'r1, #0x49a'], ['0x312d2c', 'mov', 'r2, r4'], ['0x312d2e', 'mov', 'r3, r4'], ['0x312d30', 'str', 'r4, [sp]'], ['0x312d32', 'bl', '#0x311d16']], [['0x312d10', 'ldr', 'r3, [r4]'], ['0x312d12', 'movs', 'r0, #0'], ['0x312d14', 'movw', 'r1, #0x492'], ['0x312d18', 'mov', 'r2, r5'], ['0x312d1a', 'str', 'r3, [sp]'], ['0x312d1c', 'mov', 'r3, r5'], ['0x312d1e', 'bl', '#0x311d16'], ['0x312d22', 'movs', 'r0, #1'], ['0x312d24', 'b', '#0x312d5c'], ['0x312d26', 'movs', 'r0, #1'], ['0x312d28', 'movw', 'r1, #0x49a'], ['0x312d2c', 'mov', 'r2, r4'], ['0x312d2e', 'mov', 'r3, r4'], ['0x312d30', 'str', 'r4, [sp]'], ['0x312d32', 'bl', '#0x311d16']]]}
- {'site': '0x312dc6', 'target': '0x311d16', 'contexts': [[['0x312da6', 'mov', 'r0, r6'], ['0x312da8', 'bl', '#0x312cec'], ['0x312dac', 'cbz', 'r0, #0x312dfc'], ['0x312dae', 'b', '#0x312dfe'], ['0x312db0', 'adds', 'r2, #1'], ['0x312db2', 'cmp', 'r2, #7'], ['0x312db4', 'bne', '#0x312d8a'], ['0x312db6', 'movs', 'r4, #0'], ['0x312db8', 'b', '#0x312dfe'], ['0x312dba', 'movs', 'r6, #0'], ['0x312dbc', 'movs', 'r0, #1'], ['0x312dbe', 'movw', 'r1, #0x3d7'], ['0x312dc2', 'mov', 'r3, r6'], ['0x312dc4', 'str', 'r6, [sp]'], ['0x312dc6', 'bl', '#0x311d16']], [['0x312da4', 'cbnz', 'r0, #0x312dfe'], ['0x312da6', 'mov', 'r0, r6'], ['0x312da8', 'bl', '#0x312cec'], ['0x312dac', 'cbz', 'r0, #0x312dfc'], ['0x312dae', 'b', '#0x312dfe'], ['0x312db0', 'adds', 'r2, #1'], ['0x312db2', 'cmp', 'r2, #7'], ['0x312db4', 'bne', '#0x312d8a'], ['0x312db6', 'movs', 'r4, #0'], ['0x312db8', 'b', '#0x312dfe'], ['0x312dba', 'movs', 'r6, #0'], ['0x312dbc', 'movs', 'r0, #1'], ['0x312dbe', 'movw', 'r1, #0x3d7'], ['0x312dc2', 'mov', 'r3, r6'], ['0x312dc4', 'str', 'r6, [sp]'], ['0x312dc6', 'bl', '#0x311d16']]]}
- {'site': '0x312dea', 'target': '0x311d16', 'contexts': [[['0x312dca', 'ldr', 'r3, [r4, #0x14]'], ['0x312dcc', 'movs', 'r0, #1'], ['0x312dce', 'movs', 'r1, #0xa'], ['0x312dd0', 'mov', 'r2, r6'], ['0x312dd2', 'mov', 'r4, r6'], ['0x312dd4', 'str', 'r3, [sp]'], ['0x312dd6', 'ldr', 'r3, [pc, #0x5c]'], ['0x312dd8', 'blx', '#0xdfea8'], ['0x312ddc', 'b', '#0x312dfe'], ['0x312dde', 'str', 'r0, [sp]'], ['0x312de0', 'mov', 'r2, r4'], ['0x312de2', 'movs', 'r0, #1'], ['0x312de4', 'mov', 'r3, r4'], ['0x312de6', 'movw', 'r1, #0x3dd'], ['0x312dea', 'bl', '#0x311d16']], [['0x312dc8', 'vmul.f32', 'q3, q3, d3[1]'], ['0x312dcc', 'movs', 'r0, #1'], ['0x312dce', 'movs', 'r1, #0xa'], ['0x312dd0', 'mov', 'r2, r6'], ['0x312dd2', 'mov', 'r4, r6'], ['0x312dd4', 'str', 'r3, [sp]'], ['0x312dd6', 'ldr', 'r3, [pc, #0x5c]'], ['0x312dd8', 'blx', '#0xdfea8'], ['0x312ddc', 'b', '#0x312dfe'], ['0x312dde', 'str', 'r0, [sp]'], ['0x312de0', 'mov', 'r2, r4'], ['0x312de2', 'movs', 'r0, #1'], ['0x312de4', 'mov', 'r3, r4'], ['0x312de6', 'movw', 'r1, #0x3dd'], ['0x312dea', 'bl', '#0x311d16']]]}
- {'site': '0x312e16', 'target': '0x311d16', 'contexts': [[['0x312df6', 'blx', '#0xdfea8'], ['0x312dfa', 'b', '#0x312dfe'], ['0x312dfc', 'mov', 'r4, r0'], ['0x312dfe', 'ldr', 'r3, [r5]'], ['0x312e00', 'mov', 'r0, r5'], ['0x312e02', 'ldr', 'r3, [r3, #8]'], ['0x312e04', 'blx', 'r3'], ['0x312e06', 'b', '#0x312e26'], ['0x312e08', 'str', 'r0, [sp]'], ['0x312e0a', 'mov.w', 'r1, #0x3e4'], ['0x312e0e', 'movs', 'r0, #1'], ['0x312e10', 'mov', 'r2, r5'], ['0x312e12', 'mov', 'r3, r5'], ['0x312e14', 'mov', 'r4, r5'], ['0x312e16', 'bl', '#0x311d16']], [['0x312df4', 'ldr', 'r3, [pc, #0x40]'], ['0x312df6', 'blx', '#0xdfea8'], ['0x312dfa', 'b', '#0x312dfe'], ['0x312dfc', 'mov', 'r4, r0'], ['0x312dfe', 'ldr', 'r3, [r5]'], ['0x312e00', 'mov', 'r0, r5'], ['0x312e02', 'ldr', 'r3, [r3, #8]'], ['0x312e04', 'blx', 'r3'], ['0x312e06', 'b', '#0x312e26'], ['0x312e08', 'str', 'r0, [sp]'], ['0x312e0a', 'mov.w', 'r1, #0x3e4'], ['0x312e0e', 'movs', 'r0, #1'], ['0x312e10', 'mov', 'r2, r5'], ['0x312e12', 'mov', 'r3, r5'], ['0x312e14', 'mov', 'r4, r5'], ['0x312e16', 'bl', '#0x311d16']]]}
- {'site': '0x3131c4', 'target': '0x313180', 'contexts': [[['0x3131a4', 'blx', '#0xe09f4'], ['0x3131a8', 'adds', 'r0, r7, #4'], ['0x3131aa', 'movs', 'r1, #0'], ['0x3131ac', 'bl', '#0x31239e'], ['0x3131b0', 'bl', '#0x312450'], ['0x3131b4', 'mov', 'r1, r7'], ['0x3131b6', 'str', 'r0, [r7]'], ['0x3131b8', 'adds', 'r0, r7, #4'], ['0x3131ba', 'bl', '#0x312384'], ['0x3131be', 'cmp', 'r0, #0'], ['0x3131c0', 'bne', '#0x31319a'], ['0x3131c2', 'ldr', 'r0, [pc, #0xc]'], ['0x3131c4', 'bl', '#0x313180']], [['0x3131a2', 'cbz', 'r0, #0x3131a8'], ['0x3131a4', 'blx', '#0xe09f4'], ['0x3131a8', 'adds', 'r0, r7, #4'], ['0x3131aa', 'movs', 'r1, #0'], ['0x3131ac', 'bl', '#0x31239e'], ['0x3131b0', 'bl', '#0x312450'], ['0x3131b4', 'mov', 'r1, r7'], ['0x3131b6', 'str', 'r0, [r7]'], ['0x3131b8', 'adds', 'r0, r7, #4'], ['0x3131ba', 'bl', '#0x312384'], ['0x3131be', 'cmp', 'r0, #0'], ['0x3131c0', 'bne', '#0x31319a'], ['0x3131c2', 'ldr', 'r0, [pc, #0xc]'], ['0x3131c4', 'bl', '#0x313180']]]}
- {'site': '0x3131f8', 'target': '0x311d16', 'contexts': [[['0x3131d8', 'ldr', 'r3, [pc, #0x38]'], ['0x3131da', 'add', 'r7, sp, #8'], ['0x3131dc', 'ldr', 'r0, [r3]'], ['0x3131de', 'ldr', 'r3, [pc, #0x38]'], ['0x3131e0', 'ldr', 'r1, [r3]'], ['0x3131e2', 'blx', '#0xe56c4'], ['0x3131e6', 'mov', 'r5, r0'], ['0x3131e8', 'cbz', 'r0, #0x31320a'], ['0x3131ea', 'movs', 'r4, #0'], ['0x3131ec', 'movs', 'r0, #1'], ['0x3131ee', 'mov.w', 'r1, #0x15a'], ['0x3131f2', 'mov', 'r2, r5'], ['0x3131f4', 'mov', 'r3, r4'], ['0x3131f6', 'str', 'r4, [sp]'], ['0x3131f8', 'bl', '#0x311d16']], [['0x3131d6', 'sub', 'sp, #8'], ['0x3131d8', 'ldr', 'r3, [pc, #0x38]'], ['0x3131da', 'add', 'r7, sp, #8'], ['0x3131dc', 'ldr', 'r0, [r3]'], ['0x3131de', 'ldr', 'r3, [pc, #0x38]'], ['0x3131e0', 'ldr', 'r1, [r3]'], ['0x3131e2', 'blx', '#0xe56c4'], ['0x3131e6', 'mov', 'r5, r0'], ['0x3131e8', 'cbz', 'r0, #0x31320a'], ['0x3131ea', 'movs', 'r4, #0'], ['0x3131ec', 'movs', 'r0, #1'], ['0x3131ee', 'mov.w', 'r1, #0x15a'], ['0x3131f2', 'mov', 'r2, r5'], ['0x3131f4', 'mov', 'r3, r4'], ['0x3131f6', 'str', 'r4, [sp]'], ['0x3131f8', 'bl', '#0x311d16']]]}
- {'site': '0x3134c2', 'target': '0x311d16', 'contexts': [[['0x3134a2', 'ldr', 'r1, [pc, #0xe8]'], ['0x3134a4', 'add.w', 'r2, r7, #0x10'], ['0x3134a8', 'bl', '#0x3133e4'], ['0x3134ac', 'ldr', 'r0, [pc, #0xdc]'], ['0x3134ae', 'bl', '#0x3123ba'], ['0x3134b2', 'cmp', 'r6, r0'], ['0x3134b4', 'bne', '#0x3134f8'], ['0x3134b6', 'movs', 'r0, #1'], ['0x3134b8', 'movs', 'r1, #0x79'], ['0x3134ba', 'ldr', 'r2, [r7, #0x28]'], ['0x3134bc', 'mov', 'r3, r8'], ['0x3134be', 'str.w', 'r8, [sp]'], ['0x3134c2', 'bl', '#0x311d16']], [['0x3134a0', 'movs', 'r0, r1'], ['0x3134a2', 'ldr', 'r1, [pc, #0xe8]'], ['0x3134a4', 'add.w', 'r2, r7, #0x10'], ['0x3134a8', 'bl', '#0x3133e4'], ['0x3134ac', 'ldr', 'r0, [pc, #0xdc]'], ['0x3134ae', 'bl', '#0x3123ba'], ['0x3134b2', 'cmp', 'r6, r0'], ['0x3134b4', 'bne', '#0x3134f8'], ['0x3134b6', 'movs', 'r0, #1'], ['0x3134b8', 'movs', 'r1, #0x79'], ['0x3134ba', 'ldr', 'r2, [r7, #0x28]'], ['0x3134bc', 'mov', 'r3, r8'], ['0x3134be', 'str.w', 'r8, [sp]'], ['0x3134c2', 'bl', '#0x311d16']]]}
- {'site': '0x3134e8', 'target': '0x311d16', 'contexts': [[['0x3134c8', 'movs', 'r0, #1'], ['0x3134ca', 'movs', 'r1, #0xa'], ['0x3134cc', 'mov', 'r2, r8'], ['0x3134ce', 'str', 'r3, [sp]'], ['0x3134d0', 'ldr', 'r3, [pc, #0xbc]'], ['0x3134d2', 'blx', '#0xdfea8'], ['0x3134d6', 'ldr', 'r0, [r7, #0x2c]'], ['0x3134d8', 'blx', '#0xe09f4'], ['0x3134dc', 'b', '#0x3134f8'], ['0x3134de', 'movs', 'r0, #1'], ['0x3134e0', 'movs', 'r1, #0x80'], ['0x3134e2', 'mov', 'r2, r6'], ['0x3134e4', 'mov', 'r3, r6'], ['0x3134e6', 'str', 'r6, [sp]'], ['0x3134e8', 'bl', '#0x311d16']], [['0x3134c6', 'ldr', 'r3, [r7, #0x28]'], ['0x3134c8', 'movs', 'r0, #1'], ['0x3134ca', 'movs', 'r1, #0xa'], ['0x3134cc', 'mov', 'r2, r8'], ['0x3134ce', 'str', 'r3, [sp]'], ['0x3134d0', 'ldr', 'r3, [pc, #0xbc]'], ['0x3134d2', 'blx', '#0xdfea8'], ['0x3134d6', 'ldr', 'r0, [r7, #0x2c]'], ['0x3134d8', 'blx', '#0xe09f4'], ['0x3134dc', 'b', '#0x3134f8'], ['0x3134de', 'movs', 'r0, #1'], ['0x3134e0', 'movs', 'r1, #0x80'], ['0x3134e2', 'mov', 'r2, r6'], ['0x3134e4', 'mov', 'r3, r6'], ['0x3134e6', 'str', 'r6, [sp]'], ['0x3134e8', 'bl', '#0x311d16']]]}
- {'site': '0x313516', 'target': '0x311d16', 'contexts': [[['0x3134f6', 'ldcl', 'p8, c6, [r8], {0x7b}'], ['0x3134fa', 'add.w', 'sl, sl, #4'], ['0x3134fe', 'adds', 'r3, #1'], ['0x313500', 'str', 'r3, [r7, #4]'], ['0x313502', 'ldr', 'r3, [r4, #0x1c]'], ['0x313504', 'ldr', 'r2, [r7, #4]'], ['0x313506', 'cmp', 'r2, r3'], ['0x313508', 'blo', '#0x313458'], ['0x31350a', 'b', '#0x313546'], ['0x31350c', 'movs', 'r6, #0'], ['0x31350e', 'movs', 'r0, #1'], ['0x313510', 'movs', 'r1, #0x89'], ['0x313512', 'mov', 'r3, r6'], ['0x313514', 'str', 'r6, [sp]'], ['0x313516', 'bl', '#0x311d16']], [['0x3134f4', 'blx', '#0xdfea8'], ['0x3134f8', 'ldr', 'r3, [r7, #4]'], ['0x3134fa', 'add.w', 'sl, sl, #4'], ['0x3134fe', 'adds', 'r3, #1'], ['0x313500', 'str', 'r3, [r7, #4]'], ['0x313502', 'ldr', 'r3, [r4, #0x1c]'], ['0x313504', 'ldr', 'r2, [r7, #4]'], ['0x313506', 'cmp', 'r2, r3'], ['0x313508', 'blo', '#0x313458'], ['0x31350a', 'b', '#0x313546'], ['0x31350c', 'movs', 'r6, #0'], ['0x31350e', 'movs', 'r0, #1'], ['0x313510', 'movs', 'r1, #0x89'], ['0x313512', 'mov', 'r3, r6'], ['0x313514', 'str', 'r6, [sp]'], ['0x313516', 'bl', '#0x311d16']]]}
- {'site': '0x313536', 'target': '0x311d16', 'contexts': [[['0x313516', 'bl', '#0x311d16'], ['0x31351a', 'ldr', 'r3, [r4, #0x14]'], ['0x31351c', 'movs', 'r0, #1'], ['0x31351e', 'movs', 'r1, #0xa'], ['0x313520', 'mov', 'r2, r6'], ['0x313522', 'str', 'r3, [sp]'], ['0x313524', 'ldr', 'r3, [pc, #0x70]'], ['0x313526', 'blx', '#0xdfea8'], ['0x31352a', 'b', '#0x313546'], ['0x31352c', 'str', 'r0, [sp]'], ['0x31352e', 'movs', 'r1, #0x8f'], ['0x313530', 'movs', 'r0, #1'], ['0x313532', 'mov', 'r2, r4'], ['0x313534', 'mov', 'r3, r4'], ['0x313536', 'bl', '#0x311d16']], [['0x313514', 'str', 'r6, [sp]'], ['0x313516', 'bl', '#0x311d16'], ['0x31351a', 'ldr', 'r3, [r4, #0x14]'], ['0x31351c', 'movs', 'r0, #1'], ['0x31351e', 'movs', 'r1, #0xa'], ['0x313520', 'mov', 'r2, r6'], ['0x313522', 'str', 'r3, [sp]'], ['0x313524', 'ldr', 'r3, [pc, #0x70]'], ['0x313526', 'blx', '#0xdfea8'], ['0x31352a', 'b', '#0x313546'], ['0x31352c', 'str', 'r0, [sp]'], ['0x31352e', 'movs', 'r1, #0x8f'], ['0x313530', 'movs', 'r0, #1'], ['0x313532', 'mov', 'r2, r4'], ['0x313534', 'mov', 'r3, r4'], ['0x313536', 'bl', '#0x311d16']]]}
- {'site': '0x31355a', 'target': '0x311d16', 'contexts': [[['0x31353a', 'movs', 'r0, #1'], ['0x31353c', 'movs', 'r1, #0xa'], ['0x31353e', 'mov', 'r2, r4'], ['0x313540', 'ldr', 'r3, [pc, #0x58]'], ['0x313542', 'blx', '#0xdfea8'], ['0x313546', 'ldr', 'r3, [r5]'], ['0x313548', 'mov', 'r0, r5'], ['0x31354a', 'ldr', 'r3, [r3, #8]'], ['0x31354c', 'blx', 'r3'], ['0x31354e', 'b', '#0x31356a'], ['0x313550', 'str', 'r0, [sp]'], ['0x313552', 'movs', 'r1, #0x96'], ['0x313554', 'movs', 'r0, #1'], ['0x313556', 'mov', 'r2, r5'], ['0x313558', 'mov', 'r3, r5'], ['0x31355a', 'bl', '#0x311d16']], [['0x313538', 'umlal', 'r2, r0, lr, r1'], ['0x31353c', 'movs', 'r1, #0xa'], ['0x31353e', 'mov', 'r2, r4'], ['0x313540', 'ldr', 'r3, [pc, #0x58]'], ['0x313542', 'blx', '#0xdfea8'], ['0x313546', 'ldr', 'r3, [r5]'], ['0x313548', 'mov', 'r0, r5'], ['0x31354a', 'ldr', 'r3, [r3, #8]'], ['0x31354c', 'blx', 'r3'], ['0x31354e', 'b', '#0x31356a'], ['0x313550', 'str', 'r0, [sp]'], ['0x313552', 'movs', 'r1, #0x96'], ['0x313554', 'movs', 'r0, #1'], ['0x313556', 'mov', 'r2, r5'], ['0x313558', 'mov', 'r3, r5'], ['0x31355a', 'bl', '#0x311d16']]]}
- {'site': '0x3135b2', 'target': '0x313180', 'contexts': [[['0x313592', 'lsls', 'r2, r7, #2'], ['0x313594', 'asrs', 'r4, r1, #0xc'], ['0x313596', 'lsls', 'r2, r7, #2'], ['0x313598', 'asrs', 'r4, r0, #0xd'], ['0x31359a', 'lsls', 'r2, r7, #2'], ['0x31359c', 'asrs', 'r4, r1, #0xe'], ['0x31359e', 'lsls', 'r2, r7, #2'], ['0x3135a0', 'asrs', 'r4, r0, #0xf'], ['0x3135a2', 'lsls', 'r2, r7, #2'], ['0x3135a4', 'push', '{r4, r5, r7, lr}'], ['0x3135a6', 'sub', 'sp, #8'], ['0x3135a8', 'ldr', 'r5, [pc, #0x50]'], ['0x3135aa', 'movs', 'r4, #0'], ['0x3135ac', 'add', 'r7, sp, #8'], ['0x3135ae', 'ldr', 'r0, [pc, #0x50]'], ['0x3135b0', 'str', 'r4, [r5]'], ['0x3135b2', 'bl', '#0x313180']], [['0x313590', 'asrs', 'r3, r2, #0xb'], ['0x313592', 'lsls', 'r2, r7, #2'], ['0x313594', 'asrs', 'r4, r1, #0xc'], ['0x313596', 'lsls', 'r2, r7, #2'], ['0x313598', 'asrs', 'r4, r0, #0xd'], ['0x31359a', 'lsls', 'r2, r7, #2'], ['0x31359c', 'asrs', 'r4, r1, #0xe'], ['0x31359e', 'lsls', 'r2, r7, #2'], ['0x3135a0', 'asrs', 'r4, r0, #0xf'], ['0x3135a2', 'lsls', 'r2, r7, #2'], ['0x3135a4', 'push', '{r4, r5, r7, lr}'], ['0x3135a6', 'sub', 'sp, #8'], ['0x3135a8', 'ldr', 'r5, [pc, #0x50]'], ['0x3135aa', 'movs', 'r4, #0'], ['0x3135ac', 'add', 'r7, sp, #8'], ['0x3135ae', 'ldr', 'r0, [pc, #0x50]'], ['0x3135b0', 'str', 'r4, [r5]'], ['0x3135b2', 'bl', '#0x313180']]]}
- {'site': '0x3135d2', 'target': '0x311d16', 'contexts': [[['0x3135b2', 'bl', '#0x313180'], ['0x3135b6', 'ldr', 'r3, [pc, #0x4c]'], ['0x3135b8', 'mov', 'r1, r5'], ['0x3135ba', 'ldr', 'r2, [pc, #0x4c]'], ['0x3135bc', 'ldr', 'r0, [r3]'], ['0x3135be', 'mov', 'r3, r4'], ['0x3135c0', 'blx', '#0xe00c8'], ['0x3135c4', 'mov', 'r5, r0'], ['0x3135c6', 'cbz', 'r0, #0x3135e6'], ['0x3135c8', 'movs', 'r0, #1'], ['0x3135ca', 'movs', 'r1, #0x26'], ['0x3135cc', 'mov', 'r2, r5'], ['0x3135ce', 'mov', 'r3, r4'], ['0x3135d0', 'str', 'r4, [sp]'], ['0x3135d2', 'bl', '#0x311d16']], [['0x3135b0', 'str', 'r4, [r5]'], ['0x3135b2', 'bl', '#0x313180'], ['0x3135b6', 'ldr', 'r3, [pc, #0x4c]'], ['0x3135b8', 'mov', 'r1, r5'], ['0x3135ba', 'ldr', 'r2, [pc, #0x4c]'], ['0x3135bc', 'ldr', 'r0, [r3]'], ['0x3135be', 'mov', 'r3, r4'], ['0x3135c0', 'blx', '#0xe00c8'], ['0x3135c4', 'mov', 'r5, r0'], ['0x3135c6', 'cbz', 'r0, #0x3135e6'], ['0x3135c8', 'movs', 'r0, #1'], ['0x3135ca', 'movs', 'r1, #0x26'], ['0x3135cc', 'mov', 'r2, r5'], ['0x3135ce', 'mov', 'r3, r4'], ['0x3135d0', 'str', 'r4, [sp]'], ['0x3135d2', 'bl', '#0x311d16']]]}
- {'site': '0x3135e6', 'target': '0x3133f4', 'contexts': [[['0x3135c6', 'cbz', 'r0, #0x3135e6'], ['0x3135c8', 'movs', 'r0, #1'], ['0x3135ca', 'movs', 'r1, #0x26'], ['0x3135cc', 'mov', 'r2, r5'], ['0x3135ce', 'mov', 'r3, r4'], ['0x3135d0', 'str', 'r4, [sp]'], ['0x3135d2', 'bl', '#0x311d16'], ['0x3135d6', 'movs', 'r0, #1'], ['0x3135d8', 'movs', 'r1, #0xa'], ['0x3135da', 'mov', 'r2, r4'], ['0x3135dc', 'ldr', 'r3, [pc, #0x2c]'], ['0x3135de', 'str', 'r5, [sp]'], ['0x3135e0', 'blx', '#0xdfea8'], ['0x3135e4', 'b', '#0x3135f2'], ['0x3135e6', 'bl', '#0x3133f4']], [['0x3135c4', 'mov', 'r5, r0'], ['0x3135c6', 'cbz', 'r0, #0x3135e6'], ['0x3135c8', 'movs', 'r0, #1'], ['0x3135ca', 'movs', 'r1, #0x26'], ['0x3135cc', 'mov', 'r2, r5'], ['0x3135ce', 'mov', 'r3, r4'], ['0x3135d0', 'str', 'r4, [sp]'], ['0x3135d2', 'bl', '#0x311d16'], ['0x3135d6', 'movs', 'r0, #1'], ['0x3135d8', 'movs', 'r1, #0xa'], ['0x3135da', 'mov', 'r2, r4'], ['0x3135dc', 'ldr', 'r3, [pc, #0x2c]'], ['0x3135de', 'str', 'r5, [sp]'], ['0x3135e0', 'blx', '#0xdfea8'], ['0x3135e4', 'b', '#0x3135f2'], ['0x3135e6', 'bl', '#0x3133f4']]]}
- {'site': '0x3135ea', 'target': '0x312460', 'contexts': [[['0x3135ca', 'movs', 'r1, #0x26'], ['0x3135cc', 'mov', 'r2, r5'], ['0x3135ce', 'mov', 'r3, r4'], ['0x3135d0', 'str', 'r4, [sp]'], ['0x3135d2', 'bl', '#0x311d16'], ['0x3135d6', 'movs', 'r0, #1'], ['0x3135d8', 'movs', 'r1, #0xa'], ['0x3135da', 'mov', 'r2, r4'], ['0x3135dc', 'ldr', 'r3, [pc, #0x2c]'], ['0x3135de', 'str', 'r5, [sp]'], ['0x3135e0', 'blx', '#0xdfea8'], ['0x3135e4', 'b', '#0x3135f2'], ['0x3135e6', 'bl', '#0x3133f4'], ['0x3135ea', 'bl', '#0x312460']], [['0x3135c8', 'movs', 'r0, #1'], ['0x3135ca', 'movs', 'r1, #0x26'], ['0x3135cc', 'mov', 'r2, r5'], ['0x3135ce', 'mov', 'r3, r4'], ['0x3135d0', 'str', 'r4, [sp]'], ['0x3135d2', 'bl', '#0x311d16'], ['0x3135d6', 'movs', 'r0, #1'], ['0x3135d8', 'movs', 'r1, #0xa'], ['0x3135da', 'mov', 'r2, r4'], ['0x3135dc', 'ldr', 'r3, [pc, #0x2c]'], ['0x3135de', 'str', 'r5, [sp]'], ['0x3135e0', 'blx', '#0xdfea8'], ['0x3135e4', 'b', '#0x3135f2'], ['0x3135e6', 'bl', '#0x3133f4'], ['0x3135ea', 'bl', '#0x312460']]]}
- {'site': '0x3135ee', 'target': '0x31277c', 'contexts': [[['0x3135ce', 'mov', 'r3, r4'], ['0x3135d0', 'str', 'r4, [sp]'], ['0x3135d2', 'bl', '#0x311d16'], ['0x3135d6', 'movs', 'r0, #1'], ['0x3135d8', 'movs', 'r1, #0xa'], ['0x3135da', 'mov', 'r2, r4'], ['0x3135dc', 'ldr', 'r3, [pc, #0x2c]'], ['0x3135de', 'str', 'r5, [sp]'], ['0x3135e0', 'blx', '#0xdfea8'], ['0x3135e4', 'b', '#0x3135f2'], ['0x3135e6', 'bl', '#0x3133f4'], ['0x3135ea', 'bl', '#0x312460'], ['0x3135ee', 'bl', '#0x31277c']], [['0x3135cc', 'mov', 'r2, r5'], ['0x3135ce', 'mov', 'r3, r4'], ['0x3135d0', 'str', 'r4, [sp]'], ['0x3135d2', 'bl', '#0x311d16'], ['0x3135d6', 'movs', 'r0, #1'], ['0x3135d8', 'movs', 'r1, #0xa'], ['0x3135da', 'mov', 'r2, r4'], ['0x3135dc', 'ldr', 'r3, [pc, #0x2c]'], ['0x3135de', 'str', 'r5, [sp]'], ['0x3135e0', 'blx', '#0xdfea8'], ['0x3135e4', 'b', '#0x3135f2'], ['0x3135e6', 'bl', '#0x3133f4'], ['0x3135ea', 'bl', '#0x312460'], ['0x3135ee', 'bl', '#0x31277c']]]}
- {'site': '0x315584', 'target': '0x315034', 'contexts': [[['0x315564', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x315568', 'sub', 'sp, #8'], ['0x31556a', 'mov', 'r5, r0'], ['0x31556c', 'add', 'r7, sp, #8'], ['0x31556e', 'ldr', 'r4, [pc, #0xa0]'], ['0x315570', 'cmp', 'r0, #0'], ['0x315572', 'beq', '#0x315606'], ['0x315574', 'movs', 'r0, #0'], ['0x315576', 'movs', 'r1, #0xfa'], ['0x315578', 'mov', 'r3, r0'], ['0x31557a', 'mov', 'r2, r5'], ['0x31557c', 'str', 'r0, [sp]'], ['0x31557e', 'add.w', 'r8, r5, #-1'], ['0x315582', 'str', 'r0, [sp, #4]'], ['0x315584', 'bl', '#0x315034']], [['0x315562', 'movs', 'r0, r0'], ['0x315564', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x315568', 'sub', 'sp, #8'], ['0x31556a', 'mov', 'r5, r0'], ['0x31556c', 'add', 'r7, sp, #8'], ['0x31556e', 'ldr', 'r4, [pc, #0xa0]'], ['0x315570', 'cmp', 'r0, #0'], ['0x315572', 'beq', '#0x315606'], ['0x315574', 'movs', 'r0, #0'], ['0x315576', 'movs', 'r1, #0xfa'], ['0x315578', 'mov', 'r3, r0'], ['0x31557a', 'mov', 'r2, r5'], ['0x31557c', 'str', 'r0, [sp]'], ['0x31557e', 'add.w', 'r8, r5, #-1'], ['0x315582', 'str', 'r0, [sp, #4]'], ['0x315584', 'bl', '#0x315034']]]}
- {'site': '0x3155f2', 'target': '0x315034', 'contexts': [[['0x3155d2', 'str', 'r3, [r0, #4]'], ['0x3155d4', 'adds', 'r0, #8'], ['0x3155d6', 'bl', '#0x315556'], ['0x3155da', 'ldr', 'r3, [r5]'], ['0x3155dc', 'cmp', 'r4, r3'], ['0x3155de', 'blo', '#0x3155c6'], ['0x3155e0', 'movs', 'r0, #1'], ['0x3155e2', 'b', '#0x31560a'], ['0x3155e4', 'movs', 'r0, #1'], ['0x3155e6', 'movw', 'r1, #0x10b'], ['0x3155ea', 'mov', 'r2, r4'], ['0x3155ec', 'mov', 'r3, r4'], ['0x3155ee', 'str', 'r4, [sp]'], ['0x3155f0', 'str', 'r4, [sp, #4]'], ['0x3155f2', 'bl', '#0x315034']], [['0x3155d0', 'str', 'r3, [r1, r2]'], ['0x3155d2', 'str', 'r3, [r0, #4]'], ['0x3155d4', 'adds', 'r0, #8'], ['0x3155d6', 'bl', '#0x315556'], ['0x3155da', 'ldr', 'r3, [r5]'], ['0x3155dc', 'cmp', 'r4, r3'], ['0x3155de', 'blo', '#0x3155c6'], ['0x3155e0', 'movs', 'r0, #1'], ['0x3155e2', 'b', '#0x31560a'], ['0x3155e4', 'movs', 'r0, #1'], ['0x3155e6', 'movw', 'r1, #0x10b'], ['0x3155ea', 'mov', 'r2, r4'], ['0x3155ec', 'mov', 'r3, r4'], ['0x3155ee', 'str', 'r4, [sp]'], ['0x3155f0', 'str', 'r4, [sp, #4]'], ['0x3155f2', 'bl', '#0x315034']]]}
- {'site': '0x31565c', 'target': '0x315034', 'contexts': [[['0x31563c', 'bl', '#0x315620'], ['0x315640', 'mov', 'r0, r4'], ['0x315642', 'pop', '{r3, r4, r7, pc}'], ['0x315644', 'push', '{r4, r5, r7, lr}'], ['0x315646', 'sub', 'sp, #8'], ['0x315648', 'ldr', 'r4, [pc, #0x48]'], ['0x31564a', 'add', 'r7, sp, #8'], ['0x31564c', 'ldr', 'r3, [r4]'], ['0x31564e', 'cbz', 'r3, #0x31568a'], ['0x315650', 'movs', 'r0, #0'], ['0x315652', 'movs', 'r1, #0xec'], ['0x315654', 'mov', 'r3, r0'], ['0x315656', 'mov', 'r2, r0'], ['0x315658', 'str', 'r0, [sp]'], ['0x31565a', 'str', 'r0, [sp, #4]'], ['0x31565c', 'bl', '#0x315034']], [['0x31563a', 'add', 'r7, sp, #0'], ['0x31563c', 'bl', '#0x315620'], ['0x315640', 'mov', 'r0, r4'], ['0x315642', 'pop', '{r3, r4, r7, pc}'], ['0x315644', 'push', '{r4, r5, r7, lr}'], ['0x315646', 'sub', 'sp, #8'], ['0x315648', 'ldr', 'r4, [pc, #0x48]'], ['0x31564a', 'add', 'r7, sp, #8'], ['0x31564c', 'ldr', 'r3, [r4]'], ['0x31564e', 'cbz', 'r3, #0x31568a'], ['0x315650', 'movs', 'r0, #0'], ['0x315652', 'movs', 'r1, #0xec'], ['0x315654', 'mov', 'r3, r0'], ['0x315656', 'mov', 'r2, r0'], ['0x315658', 'str', 'r0, [sp]'], ['0x31565a', 'str', 'r0, [sp, #4]'], ['0x31565c', 'bl', '#0x315034']]]}
- {'site': '0x3156ba', 'target': '0x315644', 'contexts': [[['0x31569a', 'lsls', 'r7, r6, #3'], ['0x31569c', 'push', '{r4, r5, r6, r7, lr}'], ['0x31569e', 'sub', 'sp, #0x24'], ['0x3156a0', 'add', 'r7, sp, #8'], ['0x3156a2', 'bl', '#0x315134'], ['0x3156a6', 'ldr', 'r3, [pc, #0xd4]'], ['0x3156a8', 'ldr', 'r6, [pc, #0xd4]'], ['0x3156aa', 'movs', 'r4, #0'], ['0x3156ac', 'mov', 'r1, r4'], ['0x3156ae', 'movs', 'r2, #0x14'], ['0x3156b0', 'str', 'r4, [r3]'], ['0x3156b2', 'mov', 'r0, r7'], ['0x3156b4', 'str', 'r4, [r7, #0x14]'], ['0x3156b6', 'blx', '#0xe178c'], ['0x3156ba', 'bl', '#0x315644']], [['0x315698', 'strh', 'r0, [r3, #0x36]'], ['0x31569a', 'lsls', 'r7, r6, #3'], ['0x31569c', 'push', '{r4, r5, r6, r7, lr}'], ['0x31569e', 'sub', 'sp, #0x24'], ['0x3156a0', 'add', 'r7, sp, #8'], ['0x3156a2', 'bl', '#0x315134'], ['0x3156a6', 'ldr', 'r3, [pc, #0xd4]'], ['0x3156a8', 'ldr', 'r6, [pc, #0xd4]'], ['0x3156aa', 'movs', 'r4, #0'], ['0x3156ac', 'mov', 'r1, r4'], ['0x3156ae', 'movs', 'r2, #0x14'], ['0x3156b0', 'str', 'r4, [r3]'], ['0x3156b2', 'mov', 'r0, r7'], ['0x3156b4', 'str', 'r4, [r7, #0x14]'], ['0x3156b6', 'blx', '#0xe178c'], ['0x3156ba', 'bl', '#0x315644']]]}
- {'site': '0x315708', 'target': '0x315034', 'contexts': [[['0x3156e8', 'mov', 'r0, r4'], ['0x3156ea', 'mov', 'r1, r7'], ['0x3156ec', 'movs', 'r2, #0x14'], ['0x3156ee', 'blx', '#0xe3dc4'], ['0x3156f2', 'ldr', 'r0, [r6]'], ['0x3156f4', 'ldr', 'r1, [r7, #0x14]'], ['0x3156f6', 'blx', '#0xe33d4'], ['0x3156fa', 'mov', 'r4, r0'], ['0x3156fc', 'cbnz', 'r0, #0x31570e'], ['0x3156fe', 'movs', 'r1, #0x5a'], ['0x315700', 'ldr', 'r2, [r7]'], ['0x315702', 'movs', 'r3, #1'], ['0x315704', 'str', 'r0, [sp]'], ['0x315706', 'str', 'r0, [sp, #4]'], ['0x315708', 'bl', '#0x315034']], [['0x3156e6', 'cbz', 'r4, #0x31572a'], ['0x3156e8', 'mov', 'r0, r4'], ['0x3156ea', 'mov', 'r1, r7'], ['0x3156ec', 'movs', 'r2, #0x14'], ['0x3156ee', 'blx', '#0xe3dc4'], ['0x3156f2', 'ldr', 'r0, [r6]'], ['0x3156f4', 'ldr', 'r1, [r7, #0x14]'], ['0x3156f6', 'blx', '#0xe33d4'], ['0x3156fa', 'mov', 'r4, r0'], ['0x3156fc', 'cbnz', 'r0, #0x31570e'], ['0x3156fe', 'movs', 'r1, #0x5a'], ['0x315700', 'ldr', 'r2, [r7]'], ['0x315702', 'movs', 'r3, #1'], ['0x315704', 'str', 'r0, [sp]'], ['0x315706', 'str', 'r0, [sp, #4]'], ['0x315708', 'bl', '#0x315034']]]}
- {'site': '0x31571a', 'target': '0x315034', 'contexts': [[['0x3156fa', 'mov', 'r4, r0'], ['0x3156fc', 'cbnz', 'r0, #0x31570e'], ['0x3156fe', 'movs', 'r1, #0x5a'], ['0x315700', 'ldr', 'r2, [r7]'], ['0x315702', 'movs', 'r3, #1'], ['0x315704', 'str', 'r0, [sp]'], ['0x315706', 'str', 'r0, [sp, #4]'], ['0x315708', 'bl', '#0x315034'], ['0x31570c', 'b', '#0x315766'], ['0x31570e', 'movs', 'r0, #1'], ['0x315710', 'movs', 'r1, #0x5f'], ['0x315712', 'mov', 'r2, r4'], ['0x315714', 'mov', 'r3, r5'], ['0x315716', 'str', 'r5, [sp]'], ['0x315718', 'str', 'r5, [sp, #4]'], ['0x31571a', 'bl', '#0x315034']], [['0x3156f8', 'cdp', 'p6, #6, c4, c14, c4, #0'], ['0x3156fc', 'cbnz', 'r0, #0x31570e'], ['0x3156fe', 'movs', 'r1, #0x5a'], ['0x315700', 'ldr', 'r2, [r7]'], ['0x315702', 'movs', 'r3, #1'], ['0x315704', 'str', 'r0, [sp]'], ['0x315706', 'str', 'r0, [sp, #4]'], ['0x315708', 'bl', '#0x315034'], ['0x31570c', 'b', '#0x315766'], ['0x31570e', 'movs', 'r0, #1'], ['0x315710', 'movs', 'r1, #0x5f'], ['0x315712', 'mov', 'r2, r4'], ['0x315714', 'mov', 'r3, r5'], ['0x315716', 'str', 'r5, [sp]'], ['0x315718', 'str', 'r5, [sp, #4]'], ['0x31571a', 'bl', '#0x315034']]]}
- {'site': '0x315736', 'target': '0x315034', 'contexts': [[['0x315716', 'str', 'r5, [sp]'], ['0x315718', 'str', 'r5, [sp, #4]'], ['0x31571a', 'bl', '#0x315034'], ['0x31571e', 'str', 'r4, [sp]'], ['0x315720', 'movs', 'r0, #1'], ['0x315722', 'movs', 'r1, #0xa'], ['0x315724', 'mov', 'r2, r5'], ['0x315726', 'ldr', 'r3, [pc, #0x60]'], ['0x315728', 'b', '#0x315762'], ['0x31572a', 'movs', 'r0, #1'], ['0x31572c', 'movs', 'r1, #0x65'], ['0x31572e', 'mov', 'r2, r4'], ['0x315730', 'mov', 'r3, r4'], ['0x315732', 'str', 'r4, [sp]'], ['0x315734', 'str', 'r4, [sp, #4]'], ['0x315736', 'bl', '#0x315034']], [['0x315714', 'mov', 'r3, r5'], ['0x315716', 'str', 'r5, [sp]'], ['0x315718', 'str', 'r5, [sp, #4]'], ['0x31571a', 'bl', '#0x315034'], ['0x31571e', 'str', 'r4, [sp]'], ['0x315720', 'movs', 'r0, #1'], ['0x315722', 'movs', 'r1, #0xa'], ['0x315724', 'mov', 'r2, r5'], ['0x315726', 'ldr', 'r3, [pc, #0x60]'], ['0x315728', 'b', '#0x315762'], ['0x31572a', 'movs', 'r0, #1'], ['0x31572c', 'movs', 'r1, #0x65'], ['0x31572e', 'mov', 'r2, r4'], ['0x315730', 'mov', 'r3, r4'], ['0x315732', 'str', 'r4, [sp]'], ['0x315734', 'str', 'r4, [sp, #4]'], ['0x315736', 'bl', '#0x315034']]]}
- {'site': '0x315754', 'target': '0x315034', 'contexts': [[['0x315734', 'str', 'r4, [sp, #4]'], ['0x315736', 'bl', '#0x315034'], ['0x31573a', 'movs', 'r0, #1'], ['0x31573c', 'movs', 'r1, #0xa'], ['0x31573e', 'mov', 'r2, r4'], ['0x315740', 'ldr', 'r3, [pc, #0x48]'], ['0x315742', 'blx', '#0xdfea8'], ['0x315746', 'b', '#0x315766'], ['0x315748', 'movs', 'r0, #1'], ['0x31574a', 'movs', 'r1, #0x6b'], ['0x31574c', 'mov', 'r2, r5'], ['0x31574e', 'mov', 'r3, r4'], ['0x315750', 'str', 'r4, [sp]'], ['0x315752', 'str', 'r4, [sp, #4]'], ['0x315754', 'bl', '#0x315034']], [['0x315732', 'str', 'r4, [sp]'], ['0x315734', 'str', 'r4, [sp, #4]'], ['0x315736', 'bl', '#0x315034'], ['0x31573a', 'movs', 'r0, #1'], ['0x31573c', 'movs', 'r1, #0xa'], ['0x31573e', 'mov', 'r2, r4'], ['0x315740', 'ldr', 'r3, [pc, #0x48]'], ['0x315742', 'blx', '#0xdfea8'], ['0x315746', 'b', '#0x315766'], ['0x315748', 'movs', 'r0, #1'], ['0x31574a', 'movs', 'r1, #0x6b'], ['0x31574c', 'mov', 'r2, r5'], ['0x31574e', 'mov', 'r3, r4'], ['0x315750', 'str', 'r4, [sp]'], ['0x315752', 'str', 'r4, [sp, #4]'], ['0x315754', 'bl', '#0x315034']]]}
- {'site': '0x3157a0', 'target': '0x315644', 'contexts': [[['0x315780', 'stm', 'r0!, {r2, r3, r5, r6, r7}'], ['0x315782', 'lsls', 'r0, r6, #3'], ['0x315784', 'stm', 'r0!, {r4, r5, r6, r7}'], ['0x315786', 'lsls', 'r0, r6, #3'], ['0x315788', 'subs', 'r2, r0, r5'], ['0x31578a', 'lsls', 'r2, r7, #2'], ['0x31578c', 'subs', 'r2, r2, r6'], ['0x31578e', 'lsls', 'r2, r7, #2'], ['0x315790', 'subs', 'r2, r1, r7'], ['0x315792', 'lsls', 'r2, r7, #2'], ['0x315794', 'ldr', 'r3, [pc, #0x48]'], ['0x315796', 'push', '{r4, r5, r7, lr}'], ['0x315798', 'sub', 'sp, #8'], ['0x31579a', 'movs', 'r4, #0'], ['0x31579c', 'add', 'r7, sp, #8'], ['0x31579e', 'str', 'r4, [r3]'], ['0x3157a0', 'bl', '#0x315644']], [['0x31577e', 'lsls', 'r7, r6, #3'], ['0x315780', 'stm', 'r0!, {r2, r3, r5, r6, r7}'], ['0x315782', 'lsls', 'r0, r6, #3'], ['0x315784', 'stm', 'r0!, {r4, r5, r6, r7}'], ['0x315786', 'lsls', 'r0, r6, #3'], ['0x315788', 'subs', 'r2, r0, r5'], ['0x31578a', 'lsls', 'r2, r7, #2'], ['0x31578c', 'subs', 'r2, r2, r6'], ['0x31578e', 'lsls', 'r2, r7, #2'], ['0x315790', 'subs', 'r2, r1, r7'], ['0x315792', 'lsls', 'r2, r7, #2'], ['0x315794', 'ldr', 'r3, [pc, #0x48]'], ['0x315796', 'push', '{r4, r5, r7, lr}'], ['0x315798', 'sub', 'sp, #8'], ['0x31579a', 'movs', 'r4, #0'], ['0x31579c', 'add', 'r7, sp, #8'], ['0x31579e', 'str', 'r4, [r3]'], ['0x3157a0', 'bl', '#0x315644']]]}
- {'site': '0x3157c0', 'target': '0x315034', 'contexts': [[['0x3157a0', 'bl', '#0x315644'], ['0x3157a4', 'ldr', 'r3, [pc, #0x3c]'], ['0x3157a6', 'ldr', 'r0, [r3]'], ['0x3157a8', 'ldr', 'r3, [pc, #0x3c]'], ['0x3157aa', 'ldr', 'r1, [r3]'], ['0x3157ac', 'blx', '#0xe56c4'], ['0x3157b0', 'mov', 'r5, r0'], ['0x3157b2', 'cbz', 'r0, #0x3157d2'], ['0x3157b4', 'movs', 'r0, #1'], ['0x3157b6', 'movs', 'r1, #0x34'], ['0x3157b8', 'mov', 'r2, r5'], ['0x3157ba', 'mov', 'r3, r4'], ['0x3157bc', 'str', 'r4, [sp]'], ['0x3157be', 'str', 'r4, [sp, #4]'], ['0x3157c0', 'bl', '#0x315034']], [['0x31579e', 'str', 'r4, [r3]'], ['0x3157a0', 'bl', '#0x315644'], ['0x3157a4', 'ldr', 'r3, [pc, #0x3c]'], ['0x3157a6', 'ldr', 'r0, [r3]'], ['0x3157a8', 'ldr', 'r3, [pc, #0x3c]'], ['0x3157aa', 'ldr', 'r1, [r3]'], ['0x3157ac', 'blx', '#0xe56c4'], ['0x3157b0', 'mov', 'r5, r0'], ['0x3157b2', 'cbz', 'r0, #0x3157d2'], ['0x3157b4', 'movs', 'r0, #1'], ['0x3157b6', 'movs', 'r1, #0x34'], ['0x3157b8', 'mov', 'r2, r5'], ['0x3157ba', 'mov', 'r3, r4'], ['0x3157bc', 'str', 'r4, [sp]'], ['0x3157be', 'str', 'r4, [sp, #4]'], ['0x3157c0', 'bl', '#0x315034']]]}
- {'site': '0x315808', 'target': '0x315644', 'contexts': [[['0x3157e8', 'strh', 'r0, [r7, #0x34]'], ['0x3157ea', 'lsls', 'r7, r6, #3'], ['0x3157ec', 'adds', 'r5, r2, #0'], ['0x3157ee', 'lsls', 'r2, r7, #2'], ['0x3157f0', 'strh', 'r0, [r0, #0x36]'], ['0x3157f2', 'lsls', 'r7, r6, #3'], ['0x3157f4', 'push', '{r4, r5, r7, lr}'], ['0x3157f6', 'sub', 'sp, #8'], ['0x3157f8', 'movs', 'r1, #0'], ['0x3157fa', 'ldr', 'r0, [pc, #0x44]'], ['0x3157fc', 'add', 'r7, sp, #8'], ['0x3157fe', 'blx', '#0xe5f28'], ['0x315802', 'ldr', 'r3, [pc, #0x40]'], ['0x315804', 'movs', 'r4, #0'], ['0x315806', 'str', 'r4, [r3]'], ['0x315808', 'bl', '#0x315644']], [['0x3157e6', 'lsls', 'r0, r6, #3'], ['0x3157e8', 'strh', 'r0, [r7, #0x34]'], ['0x3157ea', 'lsls', 'r7, r6, #3'], ['0x3157ec', 'adds', 'r5, r2, #0'], ['0x3157ee', 'lsls', 'r2, r7, #2'], ['0x3157f0', 'strh', 'r0, [r0, #0x36]'], ['0x3157f2', 'lsls', 'r7, r6, #3'], ['0x3157f4', 'push', '{r4, r5, r7, lr}'], ['0x3157f6', 'sub', 'sp, #8'], ['0x3157f8', 'movs', 'r1, #0'], ['0x3157fa', 'ldr', 'r0, [pc, #0x44]'], ['0x3157fc', 'add', 'r7, sp, #8'], ['0x3157fe', 'blx', '#0xe5f28'], ['0x315802', 'ldr', 'r3, [pc, #0x40]'], ['0x315804', 'movs', 'r4, #0'], ['0x315806', 'str', 'r4, [r3]'], ['0x315808', 'bl', '#0x315644']]]}
- {'site': '0x31582a', 'target': '0x315034', 'contexts': [[['0x31580a', 'vqrdmulh.s16', 'd4, d12, d14'], ['0x31580e', 'ldr', 'r1, [pc, #0x3c]'], ['0x315810', 'ldr', 'r2, [pc, #0x3c]'], ['0x315812', 'ldr', 'r0, [r3]'], ['0x315814', 'mov', 'r3, r4'], ['0x315816', 'blx', '#0xe00c8'], ['0x31581a', 'mov', 'r5, r0'], ['0x31581c', 'cbz', 'r0, #0x31583c'], ['0x31581e', 'movs', 'r0, #1'], ['0x315820', 'movs', 'r1, #0x24'], ['0x315822', 'mov', 'r2, r5'], ['0x315824', 'mov', 'r3, r4'], ['0x315826', 'str', 'r4, [sp]'], ['0x315828', 'str', 'r4, [sp, #4]'], ['0x31582a', 'bl', '#0x315034']], [['0x315808', 'bl', '#0x315644'], ['0x31580c', 'ldr', 'r3, [pc, #0x38]'], ['0x31580e', 'ldr', 'r1, [pc, #0x3c]'], ['0x315810', 'ldr', 'r2, [pc, #0x3c]'], ['0x315812', 'ldr', 'r0, [r3]'], ['0x315814', 'mov', 'r3, r4'], ['0x315816', 'blx', '#0xe00c8'], ['0x31581a', 'mov', 'r5, r0'], ['0x31581c', 'cbz', 'r0, #0x31583c'], ['0x31581e', 'movs', 'r0, #1'], ['0x315820', 'movs', 'r1, #0x24'], ['0x315822', 'mov', 'r2, r5'], ['0x315824', 'mov', 'r3, r4'], ['0x315826', 'str', 'r4, [sp]'], ['0x315828', 'str', 'r4, [sp, #4]'], ['0x31582a', 'bl', '#0x315034']]]}
- {'site': '0x315a32', 'target': '0x315644', 'contexts': [[['0x315a12', 'lsls', 'r0, r1, #8'], ['0x315a14', 'bl', '#0x315194'], ['0x315a18', 'mov', 'r0, r4'], ['0x315a1a', 'add.w', 'r7, r7, #0x14'], ['0x315a1e', 'mov', 'sp, r7'], ['0x315a20', 'pop', '{r4, r7, pc}'], ['0x315a22', 'movs', 'r0, r0'], ['0x315a24', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, fp, lr}'], ['0x315a28', 'sub', 'sp, #0x1c'], ['0x315a2a', 'mov', 'r4, r0'], ['0x315a2c', 'add', 'r7, sp, #8'], ['0x315a2e', 'bl', '#0x315134'], ['0x315a32', 'bl', '#0x315644']], [['0x315a10', 'add.w', 'r2, r7, #8'], ['0x315a14', 'bl', '#0x315194'], ['0x315a18', 'mov', 'r0, r4'], ['0x315a1a', 'add.w', 'r7, r7, #0x14'], ['0x315a1e', 'mov', 'sp, r7'], ['0x315a20', 'pop', '{r4, r7, pc}'], ['0x315a22', 'movs', 'r0, r0'], ['0x315a24', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, fp, lr}'], ['0x315a28', 'sub', 'sp, #0x1c'], ['0x315a2a', 'mov', 'r4, r0'], ['0x315a2c', 'add', 'r7, sp, #8'], ['0x315a2e', 'bl', '#0x315134'], ['0x315a32', 'bl', '#0x315644']]]}
- {'site': '0x315a7c', 'target': '0x315034', 'contexts': [[['0x315a5c', 'cmp', 'r0, #0'], ['0x315a5e', 'beq.w', '#0x315b92'], ['0x315a62', 'ldr', 'r2, [r0]'], ['0x315a64', 'movw', 'r3, #0x1004'], ['0x315a68', 'cmp', 'r2, r3'], ['0x315a6a', 'bne.w', '#0x315b70'], ['0x315a6e', 'ldrh', 'r1, [r0, #6]'], ['0x315a70', 'ldrh', 'r3, [r0, #4]'], ['0x315a72', 'str', 'r1, [sp]'], ['0x315a74', 'ldr', 'r1, [r0, #0x14]'], ['0x315a76', 'movs', 'r0, #0'], ['0x315a78', 'str', 'r1, [sp, #4]'], ['0x315a7a', 'movs', 'r1, #0x9b'], ['0x315a7c', 'bl', '#0x315034']], [['0x315a5a', 'mov', 'r4, r0'], ['0x315a5c', 'cmp', 'r0, #0'], ['0x315a5e', 'beq.w', '#0x315b92'], ['0x315a62', 'ldr', 'r2, [r0]'], ['0x315a64', 'movw', 'r3, #0x1004'], ['0x315a68', 'cmp', 'r2, r3'], ['0x315a6a', 'bne.w', '#0x315b70'], ['0x315a6e', 'ldrh', 'r1, [r0, #6]'], ['0x315a70', 'ldrh', 'r3, [r0, #4]'], ['0x315a72', 'str', 'r1, [sp]'], ['0x315a74', 'ldr', 'r1, [r0, #0x14]'], ['0x315a76', 'movs', 'r0, #0'], ['0x315a78', 'str', 'r1, [sp, #4]'], ['0x315a7a', 'movs', 'r1, #0x9b'], ['0x315a7c', 'bl', '#0x315034']]]}
- {'site': '0x315ad0', 'target': '0x315034', 'contexts': [[['0x315ab0', 'beq', '#0x315abe'], ['0x315ab2', 'cmp.w', 'r8, #1'], ['0x315ab6', 'mov.w', 'r4, #0'], ['0x315aba', 'bne', '#0x315b0e'], ['0x315abc', 'b', '#0x315aec'], ['0x315abe', 'movs', 'r4, #1'], ['0x315ac0', 'mov', 'r0, r8'], ['0x315ac2', 'str', 'r4, [r1, #4]'], ['0x315ac4', 'mov', 'r3, r4'], ['0x315ac6', 'movs', 'r1, #0xa7'], ['0x315ac8', 'str.w', 'r8, [sp]'], ['0x315acc', 'str.w', 'r8, [sp, #4]'], ['0x315ad0', 'bl', '#0x315034']], [['0x315aae', 'lsrs', 'r0, r0, #0x1c'], ['0x315ab0', 'beq', '#0x315abe'], ['0x315ab2', 'cmp.w', 'r8, #1'], ['0x315ab6', 'mov.w', 'r4, #0'], ['0x315aba', 'bne', '#0x315b0e'], ['0x315abc', 'b', '#0x315aec'], ['0x315abe', 'movs', 'r4, #1'], ['0x315ac0', 'mov', 'r0, r8'], ['0x315ac2', 'str', 'r4, [r1, #4]'], ['0x315ac4', 'mov', 'r3, r4'], ['0x315ac6', 'movs', 'r1, #0xa7'], ['0x315ac8', 'str.w', 'r8, [sp]'], ['0x315acc', 'str.w', 'r8, [sp, #4]'], ['0x315ad0', 'bl', '#0x315034']]]}
- {'site': '0x315af8', 'target': '0x315034', 'contexts': [[['0x315ad8', 'mov', 'r0, r4'], ['0x315ada', 'movs', 'r1, #0xa'], ['0x315adc', 'mov', 'r2, r8'], ['0x315ade', 'ldr', 'r3, [r3, r5]'], ['0x315ae0', 'str', 'r3, [sp]'], ['0x315ae2', 'ldr', 'r3, [pc, #0x150]'], ['0x315ae4', 'blx', '#0xdfea8'], ['0x315ae8', 'movs', 'r4, #0'], ['0x315aea', 'b', '#0x315b34'], ['0x315aec', 'movs', 'r3, #2'], ['0x315aee', 'mov', 'r0, r4'], ['0x315af0', 'str', 'r3, [r1, #4]'], ['0x315af2', 'movs', 'r1, #0xac'], ['0x315af4', 'str', 'r4, [sp]'], ['0x315af6', 'str', 'r4, [sp, #4]'], ['0x315af8', 'bl', '#0x315034']], [['0x315ad6', 'adds', 'r0, #0'], ['0x315ad8', 'mov', 'r0, r4'], ['0x315ada', 'movs', 'r1, #0xa'], ['0x315adc', 'mov', 'r2, r8'], ['0x315ade', 'ldr', 'r3, [r3, r5]'], ['0x315ae0', 'str', 'r3, [sp]'], ['0x315ae2', 'ldr', 'r3, [pc, #0x150]'], ['0x315ae4', 'blx', '#0xdfea8'], ['0x315ae8', 'movs', 'r4, #0'], ['0x315aea', 'b', '#0x315b34'], ['0x315aec', 'movs', 'r3, #2'], ['0x315aee', 'mov', 'r0, r4'], ['0x315af0', 'str', 'r3, [r1, #4]'], ['0x315af2', 'movs', 'r1, #0xac'], ['0x315af4', 'str', 'r4, [sp]'], ['0x315af6', 'str', 'r4, [sp, #4]'], ['0x315af8', 'bl', '#0x315034']]]}
- {'site': '0x315b1a', 'target': '0x315034', 'contexts': [[], [['0x315af8', 'bl', '#0x315034'], ['0x315afc', 'ldr.w', 'r3, [sb]'], ['0x315b00', 'mov', 'r0, r8'], ['0x315b02', 'movs', 'r1, #0xa'], ['0x315b04', 'mov', 'r2, r4'], ['0x315b06', 'ldr', 'r3, [r3, r5]'], ['0x315b08', 'str', 'r3, [sp]'], ['0x315b0a', 'ldr', 'r3, [pc, #0x12c]'], ['0x315b0c', 'b', '#0x315ae4'], ['0x315b0e', 'str', 'r4, [r1, #4]'], ['0x315b10', 'mov', 'r0, r4'], ['0x315b12', 'movs', 'r1, #0xb1'], ['0x315b14', 'mov', 'r3, r8'], ['0x315b16', 'str', 'r4, [sp]'], ['0x315b18', 'str', 'r4, [sp, #4]'], ['0x315b1a', 'bl', '#0x315034']]]}
- {'site': '0x315b7c', 'target': '0x315034', 'contexts': [[['0x315b5c', 'str', 'r2, [r7, #4]'], ['0x315b5e', 'ldr', 'r3, [pc, #0xe4]'], ['0x315b60', 'ldr', 'r2, [r7, #4]'], ['0x315b62', 'ldr', 'r3, [r3]'], ['0x315b64', 'cmp', 'r2, r3'], ['0x315b66', 'blo', '#0x315a96'], ['0x315b68', 'mov', 'r5, fp'], ['0x315b6a', 'bl', '#0x3152a4'], ['0x315b6e', 'b', '#0x315bae'], ['0x315b70', 'movs', 'r6, #0'], ['0x315b72', 'movs', 'r0, #1'], ['0x315b74', 'movs', 'r1, #0xc0'], ['0x315b76', 'mov', 'r3, r6'], ['0x315b78', 'str', 'r6, [sp]'], ['0x315b7a', 'str', 'r6, [sp, #4]'], ['0x315b7c', 'bl', '#0x315034']], [['0x315b5a', 'adds', 'r2, #1'], ['0x315b5c', 'str', 'r2, [r7, #4]'], ['0x315b5e', 'ldr', 'r3, [pc, #0xe4]'], ['0x315b60', 'ldr', 'r2, [r7, #4]'], ['0x315b62', 'ldr', 'r3, [r3]'], ['0x315b64', 'cmp', 'r2, r3'], ['0x315b66', 'blo', '#0x315a96'], ['0x315b68', 'mov', 'r5, fp'], ['0x315b6a', 'bl', '#0x3152a4'], ['0x315b6e', 'b', '#0x315bae'], ['0x315b70', 'movs', 'r6, #0'], ['0x315b72', 'movs', 'r0, #1'], ['0x315b74', 'movs', 'r1, #0xc0'], ['0x315b76', 'mov', 'r3, r6'], ['0x315b78', 'str', 'r6, [sp]'], ['0x315b7a', 'str', 'r6, [sp, #4]'], ['0x315b7c', 'bl', '#0x315034']]]}
- {'site': '0x315b9e', 'target': '0x315034', 'contexts': [[], [['0x315b7c', 'bl', '#0x315034'], ['0x315b80', 'ldr', 'r3, [r4]'], ['0x315b82', 'movs', 'r0, #1'], ['0x315b84', 'movs', 'r1, #0xa'], ['0x315b86', 'mov', 'r2, r6'], ['0x315b88', 'str', 'r3, [sp]'], ['0x315b8a', 'ldr', 'r3, [pc, #0xbc]'], ['0x315b8c', 'blx', '#0xdfea8'], ['0x315b90', 'b', '#0x315bae'], ['0x315b92', 'str', 'r0, [sp]'], ['0x315b94', 'movs', 'r1, #0xc6'], ['0x315b96', 'str', 'r0, [sp, #4]'], ['0x315b98', 'mov', 'r2, r4'], ['0x315b9a', 'movs', 'r0, #1'], ['0x315b9c', 'mov', 'r3, r4'], ['0x315b9e', 'bl', '#0x315034']]]}
- {'site': '0x315bd6', 'target': '0x315034', 'contexts': [[['0x315bb6', 'mov', 'r4, r0'], ['0x315bb8', 'cbz', 'r0, #0x315bca'], ['0x315bba', 'ldr', 'r1, [pc, #0x94]'], ['0x315bbc', 'mov', 'r2, r5'], ['0x315bbe', 'blx', '#0xe0568'], ['0x315bc2', 'mov', 'r0, r4'], ['0x315bc4', 'bl', '#0x35a5a4'], ['0x315bc8', 'b', '#0x315c26'], ['0x315bca', 'str', 'r0, [sp]'], ['0x315bcc', 'movs', 'r1, #0xd3'], ['0x315bce', 'str', 'r0, [sp, #4]'], ['0x315bd0', 'mov', 'r2, r4'], ['0x315bd2', 'movs', 'r0, #1'], ['0x315bd4', 'mov', 'r3, r4'], ['0x315bd6', 'bl', '#0x315034']], [['0x315bb4', 'stc2', 'p6, c4, [sb, #-0x10]'], ['0x315bb8', 'cbz', 'r0, #0x315bca'], ['0x315bba', 'ldr', 'r1, [pc, #0x94]'], ['0x315bbc', 'mov', 'r2, r5'], ['0x315bbe', 'blx', '#0xe0568'], ['0x315bc2', 'mov', 'r0, r4'], ['0x315bc4', 'bl', '#0x35a5a4'], ['0x315bc8', 'b', '#0x315c26'], ['0x315bca', 'str', 'r0, [sp]'], ['0x315bcc', 'movs', 'r1, #0xd3'], ['0x315bce', 'str', 'r0, [sp, #4]'], ['0x315bd0', 'mov', 'r2, r4'], ['0x315bd2', 'movs', 'r0, #1'], ['0x315bd4', 'mov', 'r3, r4'], ['0x315bd6', 'bl', '#0x315034']]]}
- {'site': '0x315bfc', 'target': '0x315034', 'contexts': [[['0x315bdc', 'movs', 'r1, #0xa'], ['0x315bde', 'mov', 'r2, r4'], ['0x315be0', 'ldr', 'r3, [pc, #0x70]'], ['0x315be2', 'blx', '#0xdfea8'], ['0x315be6', 'ldr', 'r3, [r5]'], ['0x315be8', 'mov', 'r0, r5'], ['0x315bea', 'ldr', 'r3, [r3, #8]'], ['0x315bec', 'blx', 'r3'], ['0x315bee', 'b', '#0x315c26'], ['0x315bf0', 'movs', 'r0, #1'], ['0x315bf2', 'movs', 'r1, #0xda'], ['0x315bf4', 'mov', 'r2, r5'], ['0x315bf6', 'mov', 'r3, r5'], ['0x315bf8', 'str', 'r5, [sp]'], ['0x315bfa', 'str', 'r5, [sp, #4]'], ['0x315bfc', 'bl', '#0x315034']], [['0x315bda', 'movs', 'r0, #1'], ['0x315bdc', 'movs', 'r1, #0xa'], ['0x315bde', 'mov', 'r2, r4'], ['0x315be0', 'ldr', 'r3, [pc, #0x70]'], ['0x315be2', 'blx', '#0xdfea8'], ['0x315be6', 'ldr', 'r3, [r5]'], ['0x315be8', 'mov', 'r0, r5'], ['0x315bea', 'ldr', 'r3, [r3, #8]'], ['0x315bec', 'blx', 'r3'], ['0x315bee', 'b', '#0x315c26'], ['0x315bf0', 'movs', 'r0, #1'], ['0x315bf2', 'movs', 'r1, #0xda'], ['0x315bf4', 'mov', 'r2, r5'], ['0x315bf6', 'mov', 'r3, r5'], ['0x315bf8', 'str', 'r5, [sp]'], ['0x315bfa', 'str', 'r5, [sp, #4]'], ['0x315bfc', 'bl', '#0x315034']]]}
- {'site': '0x315c16', 'target': '0x315034', 'contexts': [[['0x315bf6', 'mov', 'r3, r5'], ['0x315bf8', 'str', 'r5, [sp]'], ['0x315bfa', 'str', 'r5, [sp, #4]'], ['0x315bfc', 'bl', '#0x315034'], ['0x315c00', 'movs', 'r0, #1'], ['0x315c02', 'movs', 'r1, #0xa'], ['0x315c04', 'mov', 'r2, r5'], ['0x315c06', 'ldr', 'r3, [pc, #0x50]'], ['0x315c08', 'b', '#0x315c22'], ['0x315c0a', 'movs', 'r0, #1'], ['0x315c0c', 'movs', 'r1, #0xe0'], ['0x315c0e', 'mov', 'r2, r4'], ['0x315c10', 'mov', 'r3, r4'], ['0x315c12', 'str', 'r4, [sp]'], ['0x315c14', 'str', 'r4, [sp, #4]'], ['0x315c16', 'bl', '#0x315034']], [['0x315bf4', 'mov', 'r2, r5'], ['0x315bf6', 'mov', 'r3, r5'], ['0x315bf8', 'str', 'r5, [sp]'], ['0x315bfa', 'str', 'r5, [sp, #4]'], ['0x315bfc', 'bl', '#0x315034'], ['0x315c00', 'movs', 'r0, #1'], ['0x315c02', 'movs', 'r1, #0xa'], ['0x315c04', 'mov', 'r2, r5'], ['0x315c06', 'ldr', 'r3, [pc, #0x50]'], ['0x315c08', 'b', '#0x315c22'], ['0x315c0a', 'movs', 'r0, #1'], ['0x315c0c', 'movs', 'r1, #0xe0'], ['0x315c0e', 'mov', 'r2, r4'], ['0x315c10', 'mov', 'r3, r4'], ['0x315c12', 'str', 'r4, [sp]'], ['0x315c14', 'str', 'r4, [sp, #4]'], ['0x315c16', 'bl', '#0x315034']]]}
- {'site': '0x3294c6', 'target': '0x329320', 'contexts': [[['0x3294a6', 'cmp', 'r2, #0xa'], ['0x3294a8', 'str', 'r3, [r7, #0x28]'], ['0x3294aa', 'orr.w', 'sb, r8, sb, lsl #16'], ['0x3294ae', 'str.w', 'lr, [r7, #0x24]'], ['0x3294b2', 'orr.w', 'fp, sl, fp, lsl #16'], ['0x3294b6', 'ldrh', 'r2, [r5]'], ['0x3294b8', 'ldrh', 'r3, [r5, #2]'], ['0x3294ba', 'movs', 'r5, #0'], ['0x3294bc', 'mov', 'r0, r5'], ['0x3294be', 'str', 'r5, [sp]'], ['0x3294c0', 'str', 'r5, [sp, #4]'], ['0x3294c2', 'str.w', 'ip, [r7]'], ['0x3294c6', 'bl', '#0x329320']], [['0x3294a4', 'lsl.w', 'sl, sl, #8'], ['0x3294a8', 'str', 'r3, [r7, #0x28]'], ['0x3294aa', 'orr.w', 'sb, r8, sb, lsl #16'], ['0x3294ae', 'str.w', 'lr, [r7, #0x24]'], ['0x3294b2', 'orr.w', 'fp, sl, fp, lsl #16'], ['0x3294b6', 'ldrh', 'r2, [r5]'], ['0x3294b8', 'ldrh', 'r3, [r5, #2]'], ['0x3294ba', 'movs', 'r5, #0'], ['0x3294bc', 'mov', 'r0, r5'], ['0x3294be', 'str', 'r5, [sp]'], ['0x3294c0', 'str', 'r5, [sp, #4]'], ['0x3294c2', 'str.w', 'ip, [r7]'], ['0x3294c6', 'bl', '#0x329320']]]}
- {'site': '0x3294fa', 'target': '0x329320', 'contexts': [[['0x3294da', 'orrs', 'r0, r0'], ['0x3294dc', 'str', 'r3, [sp]'], ['0x3294de', 'sxth', 'r3, r1'], ['0x3294e0', 'ldr.w', 'lr, [r7, #0x1c]'], ['0x3294e4', 'orr.w', 'r3, r3, r2, lsl #16'], ['0x3294e8', 'str', 'r3, [sp, #4]'], ['0x3294ea', 'ldr', 'r3, [r7, #0x20]'], ['0x3294ec', 'mov', 'r0, r5'], ['0x3294ee', 'mov.w', 'r1, #0x198'], ['0x3294f2', 'orr.w', 'r2, sb, r3'], ['0x3294f6', 'orr.w', 'r3, fp, lr'], ['0x3294fa', 'bl', '#0x329320']], [['0x3294d8', 'orr.w', 'r3, ip, r0, lsl #16'], ['0x3294dc', 'str', 'r3, [sp]'], ['0x3294de', 'sxth', 'r3, r1'], ['0x3294e0', 'ldr.w', 'lr, [r7, #0x1c]'], ['0x3294e4', 'orr.w', 'r3, r3, r2, lsl #16'], ['0x3294e8', 'str', 'r3, [sp, #4]'], ['0x3294ea', 'ldr', 'r3, [r7, #0x20]'], ['0x3294ec', 'mov', 'r0, r5'], ['0x3294ee', 'mov.w', 'r1, #0x198'], ['0x3294f2', 'orr.w', 'r2, sb, r3'], ['0x3294f6', 'orr.w', 'r3, fp, lr'], ['0x3294fa', 'bl', '#0x329320']]]}
- {'site': '0x329548', 'target': '0x329320', 'contexts': [[['0x329528', 'ldr', 'r0, [r7, #0x24]'], ['0x32952a', 'str', 'r1, [sp]'], ['0x32952c', 'sxth.w', 'r1, lr'], ['0x329530', 'ldr.w', 'lr, [r7, #4]'], ['0x329534', 'orr.w', 'r1, r1, r0, lsl #16'], ['0x329538', 'mov', 'r0, r5'], ['0x32953a', 'ldr', 'r5, [r7, #0x10]'], ['0x32953c', 'orr.w', 'r3, r3, lr'], ['0x329540', 'str', 'r1, [sp, #4]'], ['0x329542', 'mov.w', 'r1, #0x19e'], ['0x329546', 'orrs', 'r2, r5'], ['0x329548', 'bl', '#0x329320']], [['0x329526', 'asrs', 'r0, r0'], ['0x329528', 'ldr', 'r0, [r7, #0x24]'], ['0x32952a', 'str', 'r1, [sp]'], ['0x32952c', 'sxth.w', 'r1, lr'], ['0x329530', 'ldr.w', 'lr, [r7, #4]'], ['0x329534', 'orr.w', 'r1, r1, r0, lsl #16'], ['0x329538', 'mov', 'r0, r5'], ['0x32953a', 'ldr', 'r5, [r7, #0x10]'], ['0x32953c', 'orr.w', 'r3, r3, lr'], ['0x329540', 'str', 'r1, [sp, #4]'], ['0x329542', 'mov.w', 'r1, #0x19e'], ['0x329546', 'orrs', 'r2, r5'], ['0x329548', 'bl', '#0x329320']]]}
- {'site': '0x3295de', 'target': '0x329360', 'contexts': [[['0x3295be', 'movs', 'r4, #0'], ['0x3295c0', 'str', 'r4, [r3]'], ['0x3295c2', 'movs', 'r5, #1'], ['0x3295c4', 'ldr', 'r3, [pc, #0x48]'], ['0x3295c6', 'add', 'r7, sp, #8'], ['0x3295c8', 'strb', 'r4, [r3]'], ['0x3295ca', 'ldr', 'r3, [pc, #0x48]'], ['0x3295cc', 'strb', 'r4, [r3]'], ['0x3295ce', 'ldr', 'r3, [pc, #0x48]'], ['0x3295d0', 'strb', 'r5, [r3]'], ['0x3295d2', 'ldr', 'r3, [pc, #0x48]'], ['0x3295d4', 'strb', 'r5, [r3]'], ['0x3295d6', 'ldr', 'r3, [pc, #0x48]'], ['0x3295d8', 'str', 'r4, [r3]'], ['0x3295da', 'ldr', 'r3, [pc, #0x48]'], ['0x3295dc', 'str', 'r4, [r3]'], ['0x3295de', 'bl', '#0x329360']], [['0x3295bc', 'sub', 'sp, #0xc'], ['0x3295be', 'movs', 'r4, #0'], ['0x3295c0', 'str', 'r4, [r3]'], ['0x3295c2', 'movs', 'r5, #1'], ['0x3295c4', 'ldr', 'r3, [pc, #0x48]'], ['0x3295c6', 'add', 'r7, sp, #8'], ['0x3295c8', 'strb', 'r4, [r3]'], ['0x3295ca', 'ldr', 'r3, [pc, #0x48]'], ['0x3295cc', 'strb', 'r4, [r3]'], ['0x3295ce', 'ldr', 'r3, [pc, #0x48]'], ['0x3295d0', 'strb', 'r5, [r3]'], ['0x3295d2', 'ldr', 'r3, [pc, #0x48]'], ['0x3295d4', 'strb', 'r5, [r3]'], ['0x3295d6', 'ldr', 'r3, [pc, #0x48]'], ['0x3295d8', 'str', 'r4, [r3]'], ['0x3295da', 'ldr', 'r3, [pc, #0x48]'], ['0x3295dc', 'str', 'r4, [r3]'], ['0x3295de', 'bl', '#0x329360']]]}
- {'site': '0x3295f2', 'target': '0x329320', 'contexts': [[['0x3295d2', 'ldr', 'r3, [pc, #0x48]'], ['0x3295d4', 'strb', 'r5, [r3]'], ['0x3295d6', 'ldr', 'r3, [pc, #0x48]'], ['0x3295d8', 'str', 'r4, [r3]'], ['0x3295da', 'ldr', 'r3, [pc, #0x48]'], ['0x3295dc', 'str', 'r4, [r3]'], ['0x3295de', 'bl', '#0x329360'], ['0x3295e2', 'mov', 'r6, r0'], ['0x3295e4', 'cbz', 'r0, #0x329604'], ['0x3295e6', 'str', 'r0, [sp]'], ['0x3295e8', 'movs', 'r1, #0x25'], ['0x3295ea', 'mov', 'r0, r5'], ['0x3295ec', 'movs', 'r2, #7'], ['0x3295ee', 'mov', 'r3, r4'], ['0x3295f0', 'str', 'r4, [sp, #4]'], ['0x3295f2', 'bl', '#0x329320']], [['0x3295d0', 'strb', 'r5, [r3]'], ['0x3295d2', 'ldr', 'r3, [pc, #0x48]'], ['0x3295d4', 'strb', 'r5, [r3]'], ['0x3295d6', 'ldr', 'r3, [pc, #0x48]'], ['0x3295d8', 'str', 'r4, [r3]'], ['0x3295da', 'ldr', 'r3, [pc, #0x48]'], ['0x3295dc', 'str', 'r4, [r3]'], ['0x3295de', 'bl', '#0x329360'], ['0x3295e2', 'mov', 'r6, r0'], ['0x3295e4', 'cbz', 'r0, #0x329604'], ['0x3295e6', 'str', 'r0, [sp]'], ['0x3295e8', 'movs', 'r1, #0x25'], ['0x3295ea', 'mov', 'r0, r5'], ['0x3295ec', 'movs', 'r2, #7'], ['0x3295ee', 'mov', 'r3, r4'], ['0x3295f0', 'str', 'r4, [sp, #4]'], ['0x3295f2', 'bl', '#0x329320']]]}
- {'site': '0x32964c', 'target': '0x329320', 'contexts': [[['0x32962c', 'push', '{r4, r5, r7, lr}'], ['0x32962e', 'sub', 'sp, #8'], ['0x329630', 'ldr', 'r3, [pc, #0x30]'], ['0x329632', 'add', 'r7, sp, #8'], ['0x329634', 'ldr', 'r0, [r3]'], ['0x329636', 'bl', '#0x3292f4'], ['0x32963a', 'mov', 'r5, r0'], ['0x32963c', 'cbz', 'r0, #0x32965e'], ['0x32963e', 'movs', 'r4, #0'], ['0x329640', 'movs', 'r0, #1'], ['0x329642', 'movs', 'r1, #0x33'], ['0x329644', 'mov', 'r2, r5'], ['0x329646', 'mov', 'r3, r4'], ['0x329648', 'str', 'r4, [sp]'], ['0x32964a', 'str', 'r4, [sp, #4]'], ['0x32964c', 'bl', '#0x329320']], [['0x32962a', 'lsls', 'r2, r7, #2'], ['0x32962c', 'push', '{r4, r5, r7, lr}'], ['0x32962e', 'sub', 'sp, #8'], ['0x329630', 'ldr', 'r3, [pc, #0x30]'], ['0x329632', 'add', 'r7, sp, #8'], ['0x329634', 'ldr', 'r0, [r3]'], ['0x329636', 'bl', '#0x3292f4'], ['0x32963a', 'mov', 'r5, r0'], ['0x32963c', 'cbz', 'r0, #0x32965e'], ['0x32963e', 'movs', 'r4, #0'], ['0x329640', 'movs', 'r0, #1'], ['0x329642', 'movs', 'r1, #0x33'], ['0x329644', 'mov', 'r2, r5'], ['0x329646', 'mov', 'r3, r4'], ['0x329648', 'str', 'r4, [sp]'], ['0x32964a', 'str', 'r4, [sp, #4]'], ['0x32964c', 'bl', '#0x329320']]]}
- {'site': '0x329680', 'target': '0x329320', 'contexts': [[['0x329660', 'pop', '{r4, r5, r7, pc}'], ['0x329662', 'nop', ''], ['0x329664', 'ldrh', 'r4, [r0, #0x1e]'], ['0x329666', 'lsls', 'r7, r6, #3'], ['0x329668', 'add', 'sp, r2'], ['0x32966a', 'lsls', 'r2, r7, #2'], ['0x32966c', 'push', '{r4, r5, r7, lr}'], ['0x32966e', 'movs', 'r4, #0'], ['0x329670', 'sub', 'sp, #8'], ['0x329672', 'mov', 'r0, r4'], ['0x329674', 'movs', 'r1, #0x3b'], ['0x329676', 'add', 'r7, sp, #8'], ['0x329678', 'movs', 'r2, #7'], ['0x32967a', 'mov', 'r3, r4'], ['0x32967c', 'str', 'r4, [sp]'], ['0x32967e', 'str', 'r4, [sp, #4]'], ['0x329680', 'bl', '#0x329320']], [['0x32965e', 'mov', 'sp, r7'], ['0x329660', 'pop', '{r4, r5, r7, pc}'], ['0x329662', 'nop', ''], ['0x329664', 'ldrh', 'r4, [r0, #0x1e]'], ['0x329666', 'lsls', 'r7, r6, #3'], ['0x329668', 'add', 'sp, r2'], ['0x32966a', 'lsls', 'r2, r7, #2'], ['0x32966c', 'push', '{r4, r5, r7, lr}'], ['0x32966e', 'movs', 'r4, #0'], ['0x329670', 'sub', 'sp, #8'], ['0x329672', 'mov', 'r0, r4'], ['0x329674', 'movs', 'r1, #0x3b'], ['0x329676', 'add', 'r7, sp, #8'], ['0x329678', 'movs', 'r2, #7'], ['0x32967a', 'mov', 'r3, r4'], ['0x32967c', 'str', 'r4, [sp]'], ['0x32967e', 'str', 'r4, [sp, #4]'], ['0x329680', 'bl', '#0x329320']]]}
- {'site': '0x3296b6', 'target': '0x329320', 'contexts': [[['0x329696', 'str', 'r4, [sp, #4]'], ['0x329698', 'mov', 'r0, r4'], ['0x32969a', 'movs', 'r1, #0x44'], ['0x32969c', 'b', '#0x3296b2'], ['0x32969e', 'movs', 'r0, #1'], ['0x3296a0', 'movs', 'r1, #0xa'], ['0x3296a2', 'mov', 'r2, r5'], ['0x3296a4', 'ldr', 'r3, [pc, #0x54]'], ['0x3296a6', 'blx', '#0xdfea8'], ['0x3296aa', 'mov', 'r0, r5'], ['0x3296ac', 'movs', 'r1, #0x49'], ['0x3296ae', 'str', 'r5, [sp]'], ['0x3296b0', 'str', 'r5, [sp, #4]'], ['0x3296b2', 'movs', 'r2, #7'], ['0x3296b4', 'mov', 'r3, r0'], ['0x3296b6', 'bl', '#0x329320']], [['0x329694', 'str', 'r4, [sp]'], ['0x329696', 'str', 'r4, [sp, #4]'], ['0x329698', 'mov', 'r0, r4'], ['0x32969a', 'movs', 'r1, #0x44'], ['0x32969c', 'b', '#0x3296b2'], ['0x32969e', 'movs', 'r0, #1'], ['0x3296a0', 'movs', 'r1, #0xa'], ['0x3296a2', 'mov', 'r2, r5'], ['0x3296a4', 'ldr', 'r3, [pc, #0x54]'], ['0x3296a6', 'blx', '#0xdfea8'], ['0x3296aa', 'mov', 'r0, r5'], ['0x3296ac', 'movs', 'r1, #0x49'], ['0x3296ae', 'str', 'r5, [sp]'], ['0x3296b0', 'str', 'r5, [sp, #4]'], ['0x3296b2', 'movs', 'r2, #7'], ['0x3296b4', 'mov', 'r3, r0'], ['0x3296b6', 'bl', '#0x329320']]]}
- {'site': '0x3296ba', 'target': '0x329360', 'contexts': [[['0x32969a', 'movs', 'r1, #0x44'], ['0x32969c', 'b', '#0x3296b2'], ['0x32969e', 'movs', 'r0, #1'], ['0x3296a0', 'movs', 'r1, #0xa'], ['0x3296a2', 'mov', 'r2, r5'], ['0x3296a4', 'ldr', 'r3, [pc, #0x54]'], ['0x3296a6', 'blx', '#0xdfea8'], ['0x3296aa', 'mov', 'r0, r5'], ['0x3296ac', 'movs', 'r1, #0x49'], ['0x3296ae', 'str', 'r5, [sp]'], ['0x3296b0', 'str', 'r5, [sp, #4]'], ['0x3296b2', 'movs', 'r2, #7'], ['0x3296b4', 'mov', 'r3, r0'], ['0x3296b6', 'bl', '#0x329320'], ['0x3296ba', 'bl', '#0x329360']], [['0x329698', 'mov', 'r0, r4'], ['0x32969a', 'movs', 'r1, #0x44'], ['0x32969c', 'b', '#0x3296b2'], ['0x32969e', 'movs', 'r0, #1'], ['0x3296a0', 'movs', 'r1, #0xa'], ['0x3296a2', 'mov', 'r2, r5'], ['0x3296a4', 'ldr', 'r3, [pc, #0x54]'], ['0x3296a6', 'blx', '#0xdfea8'], ['0x3296aa', 'mov', 'r0, r5'], ['0x3296ac', 'movs', 'r1, #0x49'], ['0x3296ae', 'str', 'r5, [sp]'], ['0x3296b0', 'str', 'r5, [sp, #4]'], ['0x3296b2', 'movs', 'r2, #7'], ['0x3296b4', 'mov', 'r3, r0'], ['0x3296b6', 'bl', '#0x329320'], ['0x3296ba', 'bl', '#0x329360']]]}
- {'site': '0x3296d0', 'target': '0x329320', 'contexts': [[['0x3296b0', 'str', 'r5, [sp, #4]'], ['0x3296b2', 'movs', 'r2, #7'], ['0x3296b4', 'mov', 'r3, r0'], ['0x3296b6', 'bl', '#0x329320'], ['0x3296ba', 'bl', '#0x329360'], ['0x3296be', 'mov', 'r4, r0'], ['0x3296c0', 'cbz', 'r0, #0x3296e2'], ['0x3296c2', 'movs', 'r5, #0'], ['0x3296c4', 'str', 'r0, [sp]'], ['0x3296c6', 'movs', 'r1, #0x4f'], ['0x3296c8', 'movs', 'r0, #1'], ['0x3296ca', 'movs', 'r2, #7'], ['0x3296cc', 'mov', 'r3, r5'], ['0x3296ce', 'str', 'r5, [sp, #4]'], ['0x3296d0', 'bl', '#0x329320']], [['0x3296ae', 'str', 'r5, [sp]'], ['0x3296b0', 'str', 'r5, [sp, #4]'], ['0x3296b2', 'movs', 'r2, #7'], ['0x3296b4', 'mov', 'r3, r0'], ['0x3296b6', 'bl', '#0x329320'], ['0x3296ba', 'bl', '#0x329360'], ['0x3296be', 'mov', 'r4, r0'], ['0x3296c0', 'cbz', 'r0, #0x3296e2'], ['0x3296c2', 'movs', 'r5, #0'], ['0x3296c4', 'str', 'r0, [sp]'], ['0x3296c6', 'movs', 'r1, #0x4f'], ['0x3296c8', 'movs', 'r0, #1'], ['0x3296ca', 'movs', 'r2, #7'], ['0x3296cc', 'mov', 'r3, r5'], ['0x3296ce', 'str', 'r5, [sp, #4]'], ['0x3296d0', 'bl', '#0x329320']]]}
- {'site': '0x3296ee', 'target': '0x329320', 'contexts': [[['0x3296ce', 'str', 'r5, [sp, #4]'], ['0x3296d0', 'bl', '#0x329320'], ['0x3296d4', 'movs', 'r0, #1'], ['0x3296d6', 'movs', 'r1, #0xa'], ['0x3296d8', 'mov', 'r2, r5'], ['0x3296da', 'ldr', 'r3, [pc, #0x24]'], ['0x3296dc', 'str', 'r4, [sp]'], ['0x3296de', 'blx', '#0xdfea8'], ['0x3296e2', 'movs', 'r0, #0'], ['0x3296e4', 'movs', 'r1, #0x54'], ['0x3296e6', 'movs', 'r2, #7'], ['0x3296e8', 'mov', 'r3, r0'], ['0x3296ea', 'str', 'r4, [sp]'], ['0x3296ec', 'str', 'r0, [sp, #4]'], ['0x3296ee', 'bl', '#0x329320']], [['0x3296cc', 'mov', 'r3, r5'], ['0x3296ce', 'str', 'r5, [sp, #4]'], ['0x3296d0', 'bl', '#0x329320'], ['0x3296d4', 'movs', 'r0, #1'], ['0x3296d6', 'movs', 'r1, #0xa'], ['0x3296d8', 'mov', 'r2, r5'], ['0x3296da', 'ldr', 'r3, [pc, #0x24]'], ['0x3296dc', 'str', 'r4, [sp]'], ['0x3296de', 'blx', '#0xdfea8'], ['0x3296e2', 'movs', 'r0, #0'], ['0x3296e4', 'movs', 'r1, #0x54'], ['0x3296e6', 'movs', 'r2, #7'], ['0x3296e8', 'mov', 'r3, r0'], ['0x3296ea', 'str', 'r4, [sp]'], ['0x3296ec', 'str', 'r0, [sp, #4]'], ['0x3296ee', 'bl', '#0x329320']]]}
- {'site': '0x329718', 'target': '0x329320', 'contexts': [[['0x3296f8', 'movs', 'r2, r0'], ['0x3296fa', 'asrs', 'r7, r0, #0x18'], ['0x3296fc', 'add', 'lr, fp'], ['0x3296fe', 'lsls', 'r2, r7, #2'], ['0x329700', 'cmp', 'r4, r0'], ['0x329702', 'lsls', 'r2, r7, #2'], ['0x329704', 'push', '{r4, r5, r7, lr}'], ['0x329706', 'movs', 'r4, #0'], ['0x329708', 'sub', 'sp, #8'], ['0x32970a', 'mov', 'r0, r4'], ['0x32970c', 'movs', 'r1, #0x59'], ['0x32970e', 'add', 'r7, sp, #8'], ['0x329710', 'movs', 'r2, #7'], ['0x329712', 'mov', 'r3, r4'], ['0x329714', 'str', 'r4, [sp]'], ['0x329716', 'str', 'r4, [sp, #4]'], ['0x329718', 'bl', '#0x329320']], [['0x3296f6', 'nop', ''], ['0x3296f8', 'movs', 'r2, r0'], ['0x3296fa', 'asrs', 'r7, r0, #0x18'], ['0x3296fc', 'add', 'lr, fp'], ['0x3296fe', 'lsls', 'r2, r7, #2'], ['0x329700', 'cmp', 'r4, r0'], ['0x329702', 'lsls', 'r2, r7, #2'], ['0x329704', 'push', '{r4, r5, r7, lr}'], ['0x329706', 'movs', 'r4, #0'], ['0x329708', 'sub', 'sp, #8'], ['0x32970a', 'mov', 'r0, r4'], ['0x32970c', 'movs', 'r1, #0x59'], ['0x32970e', 'add', 'r7, sp, #8'], ['0x329710', 'movs', 'r2, #7'], ['0x329712', 'mov', 'r3, r4'], ['0x329714', 'str', 'r4, [sp]'], ['0x329716', 'str', 'r4, [sp, #4]'], ['0x329718', 'bl', '#0x329320']]]}
- {'site': '0x32974e', 'target': '0x329320', 'contexts': [[['0x32972e', 'str', 'r4, [sp, #4]'], ['0x329730', 'mov', 'r0, r4'], ['0x329732', 'movs', 'r1, #0x62'], ['0x329734', 'b', '#0x32974a'], ['0x329736', 'movs', 'r0, #1'], ['0x329738', 'movs', 'r1, #0xa'], ['0x32973a', 'mov', 'r2, r5'], ['0x32973c', 'ldr', 'r3, [pc, #0x58]'], ['0x32973e', 'blx', '#0xdfea8'], ['0x329742', 'mov', 'r0, r5'], ['0x329744', 'movs', 'r1, #0x67'], ['0x329746', 'str', 'r5, [sp]'], ['0x329748', 'str', 'r5, [sp, #4]'], ['0x32974a', 'mov', 'r3, r0'], ['0x32974c', 'movs', 'r2, #7'], ['0x32974e', 'bl', '#0x329320']], [['0x32972c', 'str', 'r4, [sp]'], ['0x32972e', 'str', 'r4, [sp, #4]'], ['0x329730', 'mov', 'r0, r4'], ['0x329732', 'movs', 'r1, #0x62'], ['0x329734', 'b', '#0x32974a'], ['0x329736', 'movs', 'r0, #1'], ['0x329738', 'movs', 'r1, #0xa'], ['0x32973a', 'mov', 'r2, r5'], ['0x32973c', 'ldr', 'r3, [pc, #0x58]'], ['0x32973e', 'blx', '#0xdfea8'], ['0x329742', 'mov', 'r0, r5'], ['0x329744', 'movs', 'r1, #0x67'], ['0x329746', 'str', 'r5, [sp]'], ['0x329748', 'str', 'r5, [sp, #4]'], ['0x32974a', 'mov', 'r3, r0'], ['0x32974c', 'movs', 'r2, #7'], ['0x32974e', 'bl', '#0x329320']]]}
- {'site': '0x32976c', 'target': '0x329320', 'contexts': [[['0x32974c', 'movs', 'r2, #7'], ['0x32974e', 'bl', '#0x329320'], ['0x329752', 'ldr', 'r3, [pc, #0x48]'], ['0x329754', 'ldr', 'r0, [r3]'], ['0x329756', 'bl', '#0x3292f4'], ['0x32975a', 'mov', 'r4, r0'], ['0x32975c', 'cbz', 'r0, #0x32977e'], ['0x32975e', 'movs', 'r5, #0'], ['0x329760', 'movs', 'r0, #1'], ['0x329762', 'movs', 'r1, #0x6d'], ['0x329764', 'mov', 'r2, r4'], ['0x329766', 'mov', 'r3, r5'], ['0x329768', 'str', 'r5, [sp]'], ['0x32976a', 'str', 'r5, [sp, #4]'], ['0x32976c', 'bl', '#0x329320']], [['0x32974a', 'mov', 'r3, r0'], ['0x32974c', 'movs', 'r2, #7'], ['0x32974e', 'bl', '#0x329320'], ['0x329752', 'ldr', 'r3, [pc, #0x48]'], ['0x329754', 'ldr', 'r0, [r3]'], ['0x329756', 'bl', '#0x3292f4'], ['0x32975a', 'mov', 'r4, r0'], ['0x32975c', 'cbz', 'r0, #0x32977e'], ['0x32975e', 'movs', 'r5, #0'], ['0x329760', 'movs', 'r0, #1'], ['0x329762', 'movs', 'r1, #0x6d'], ['0x329764', 'mov', 'r2, r4'], ['0x329766', 'mov', 'r3, r5'], ['0x329768', 'str', 'r5, [sp]'], ['0x32976a', 'str', 'r5, [sp, #4]'], ['0x32976c', 'bl', '#0x329320']]]}
- {'site': '0x32978a', 'target': '0x329320', 'contexts': [[['0x32976a', 'str', 'r5, [sp, #4]'], ['0x32976c', 'bl', '#0x329320'], ['0x329770', 'movs', 'r0, #1'], ['0x329772', 'movs', 'r1, #0xa'], ['0x329774', 'mov', 'r2, r5'], ['0x329776', 'ldr', 'r3, [pc, #0x28]'], ['0x329778', 'str', 'r4, [sp]'], ['0x32977a', 'blx', '#0xdfea8'], ['0x32977e', 'movs', 'r0, #0'], ['0x329780', 'movs', 'r1, #0x72'], ['0x329782', 'movs', 'r2, #7'], ['0x329784', 'mov', 'r3, r0'], ['0x329786', 'str', 'r4, [sp]'], ['0x329788', 'str', 'r0, [sp, #4]'], ['0x32978a', 'bl', '#0x329320']], [['0x329768', 'str', 'r5, [sp]'], ['0x32976a', 'str', 'r5, [sp, #4]'], ['0x32976c', 'bl', '#0x329320'], ['0x329770', 'movs', 'r0, #1'], ['0x329772', 'movs', 'r1, #0xa'], ['0x329774', 'mov', 'r2, r5'], ['0x329776', 'ldr', 'r3, [pc, #0x28]'], ['0x329778', 'str', 'r4, [sp]'], ['0x32977a', 'blx', '#0xdfea8'], ['0x32977e', 'movs', 'r0, #0'], ['0x329780', 'movs', 'r1, #0x72'], ['0x329782', 'movs', 'r2, #7'], ['0x329784', 'mov', 'r3, r0'], ['0x329786', 'str', 'r4, [sp]'], ['0x329788', 'str', 'r0, [sp, #4]'], ['0x32978a', 'bl', '#0x329320']]]}
- {'site': '0x3297e0', 'target': '0x329320', 'contexts': [[['0x3297c0', 'bne', '#0x32982c'], ['0x3297c2', 'movs', 'r0, #1'], ['0x3297c4', 'movs', 'r6, #1'], ['0x3297c6', 'bl', '#0x329384'], ['0x3297ca', 'strb', 'r6, [r5]'], ['0x3297cc', 'mov', 'r4, r0'], ['0x3297ce', 'cmp', 'r0, #0'], ['0x3297d0', 'beq', '#0x32982c'], ['0x3297d2', 'movs', 'r5, #0'], ['0x3297d4', 'mov', 'r0, r6'], ['0x3297d6', 'movs', 'r1, #0xcc'], ['0x3297d8', 'mov', 'r2, r4'], ['0x3297da', 'mov', 'r3, r5'], ['0x3297dc', 'str', 'r5, [sp]'], ['0x3297de', 'str', 'r5, [sp, #4]'], ['0x3297e0', 'bl', '#0x329320']], [['0x3297be', 'cmp', 'r3, #0'], ['0x3297c0', 'bne', '#0x32982c'], ['0x3297c2', 'movs', 'r0, #1'], ['0x3297c4', 'movs', 'r6, #1'], ['0x3297c6', 'bl', '#0x329384'], ['0x3297ca', 'strb', 'r6, [r5]'], ['0x3297cc', 'mov', 'r4, r0'], ['0x3297ce', 'cmp', 'r0, #0'], ['0x3297d0', 'beq', '#0x32982c'], ['0x3297d2', 'movs', 'r5, #0'], ['0x3297d4', 'mov', 'r0, r6'], ['0x3297d6', 'movs', 'r1, #0xcc'], ['0x3297d8', 'mov', 'r2, r4'], ['0x3297da', 'mov', 'r3, r5'], ['0x3297dc', 'str', 'r5, [sp]'], ['0x3297de', 'str', 'r5, [sp, #4]'], ['0x3297e0', 'bl', '#0x329320']]]}
- {'site': '0x329816', 'target': '0x329320', 'contexts': [[['0x3297f6', 'ldr', 'r3, [pc, #0x48]'], ['0x3297f8', 'ldrb', 'r4, [r3]'], ['0x3297fa', 'cbz', 'r4, #0x32982c'], ['0x3297fc', 'movs', 'r0, #1'], ['0x3297fe', 'movs', 'r5, #0'], ['0x329800', 'bl', '#0x3293cc'], ['0x329804', 'strb', 'r5, [r6]'], ['0x329806', 'mov', 'r4, r0'], ['0x329808', 'cbz', 'r0, #0x32982c'], ['0x32980a', 'movs', 'r0, #1'], ['0x32980c', 'movs', 'r1, #0xe3'], ['0x32980e', 'mov', 'r2, r4'], ['0x329810', 'mov', 'r3, r5'], ['0x329812', 'str', 'r5, [sp]'], ['0x329814', 'str', 'r5, [sp, #4]'], ['0x329816', 'bl', '#0x329320']], [['0x3297f4', 'bgt', '#0x32982a'], ['0x3297f6', 'ldr', 'r3, [pc, #0x48]'], ['0x3297f8', 'ldrb', 'r4, [r3]'], ['0x3297fa', 'cbz', 'r4, #0x32982c'], ['0x3297fc', 'movs', 'r0, #1'], ['0x3297fe', 'movs', 'r5, #0'], ['0x329800', 'bl', '#0x3293cc'], ['0x329804', 'strb', 'r5, [r6]'], ['0x329806', 'mov', 'r4, r0'], ['0x329808', 'cbz', 'r0, #0x32982c'], ['0x32980a', 'movs', 'r0, #1'], ['0x32980c', 'movs', 'r1, #0xe3'], ['0x32980e', 'mov', 'r2, r4'], ['0x329810', 'mov', 'r3, r5'], ['0x329812', 'str', 'r5, [sp]'], ['0x329814', 'str', 'r5, [sp, #4]'], ['0x329816', 'bl', '#0x329320']]]}
- {'site': '0x32986c', 'target': '0x329320', 'contexts': [[['0x32984c', 'ldr', 'r3, [pc, #0x34]'], ['0x32984e', 'push', '{r4, r5, r7, lr}'], ['0x329850', 'sub', 'sp, #8'], ['0x329852', 'add', 'r7, sp, #8'], ['0x329854', 'strb', 'r0, [r3]'], ['0x329856', 'bl', '#0x3297a4'], ['0x32985a', 'mov', 'r4, r0'], ['0x32985c', 'cbz', 'r0, #0x32987e'], ['0x32985e', 'movs', 'r5, #0'], ['0x329860', 'movs', 'r0, #1'], ['0x329862', 'movs', 'r1, #0xa3'], ['0x329864', 'mov', 'r2, r4'], ['0x329866', 'mov', 'r3, r5'], ['0x329868', 'str', 'r5, [sp]'], ['0x32986a', 'str', 'r5, [sp, #4]'], ['0x32986c', 'bl', '#0x329320']], [['0x32984a', 'lsls', 'r2, r7, #2'], ['0x32984c', 'ldr', 'r3, [pc, #0x34]'], ['0x32984e', 'push', '{r4, r5, r7, lr}'], ['0x329850', 'sub', 'sp, #8'], ['0x329852', 'add', 'r7, sp, #8'], ['0x329854', 'strb', 'r0, [r3]'], ['0x329856', 'bl', '#0x3297a4'], ['0x32985a', 'mov', 'r4, r0'], ['0x32985c', 'cbz', 'r0, #0x32987e'], ['0x32985e', 'movs', 'r5, #0'], ['0x329860', 'movs', 'r0, #1'], ['0x329862', 'movs', 'r1, #0xa3'], ['0x329864', 'mov', 'r2, r4'], ['0x329866', 'mov', 'r3, r5'], ['0x329868', 'str', 'r5, [sp]'], ['0x32986a', 'str', 'r5, [sp, #4]'], ['0x32986c', 'bl', '#0x329320']]]}
- {'site': '0x3298ba', 'target': '0x329320', 'contexts': [[['0x32989a', 'movs', 'r0, #1'], ['0x32989c', 'add', 'r7, sp, #8'], ['0x32989e', 'ldr', 'r2, [r3]'], ['0x3298a0', 'adds', 'r2, r0, r2'], ['0x3298a2', 'str', 'r2, [r3]'], ['0x3298a4', 'bl', '#0x3297a4'], ['0x3298a8', 'mov', 'r4, r0'], ['0x3298aa', 'cbz', 'r0, #0x3298cc'], ['0x3298ac', 'movs', 'r5, #0'], ['0x3298ae', 'movs', 'r0, #1'], ['0x3298b0', 'movs', 'r1, #0x7f'], ['0x3298b2', 'mov', 'r2, r4'], ['0x3298b4', 'mov', 'r3, r5'], ['0x3298b6', 'str', 'r5, [sp]'], ['0x3298b8', 'str', 'r5, [sp, #4]'], ['0x3298ba', 'bl', '#0x329320']], [['0x329898', 'adds', 'r0, #0xff'], ['0x32989a', 'movs', 'r0, #1'], ['0x32989c', 'add', 'r7, sp, #8'], ['0x32989e', 'ldr', 'r2, [r3]'], ['0x3298a0', 'adds', 'r2, r0, r2'], ['0x3298a2', 'str', 'r2, [r3]'], ['0x3298a4', 'bl', '#0x3297a4'], ['0x3298a8', 'mov', 'r4, r0'], ['0x3298aa', 'cbz', 'r0, #0x3298cc'], ['0x3298ac', 'movs', 'r5, #0'], ['0x3298ae', 'movs', 'r0, #1'], ['0x3298b0', 'movs', 'r1, #0x7f'], ['0x3298b2', 'mov', 'r2, r4'], ['0x3298b4', 'mov', 'r3, r5'], ['0x3298b6', 'str', 'r5, [sp]'], ['0x3298b8', 'str', 'r5, [sp, #4]'], ['0x3298ba', 'bl', '#0x329320']]]}
- {'site': '0x32991a', 'target': '0x329320', 'contexts': [[['0x3298fa', 'movs', 'r0, #2'], ['0x3298fc', 'movs', 'r6, #1'], ['0x3298fe', 'bl', '#0x329384'], ['0x329902', 'strb', 'r6, [r5]'], ['0x329904', 'mov', 'r4, r0'], ['0x329906', 'cmp', 'r0, #0'], ['0x329908', 'beq', '#0x329968'], ['0x32990a', 'movs', 'r5, #0'], ['0x32990c', 'mov', 'r0, r6'], ['0x32990e', 'movw', 'r1, #0x105'], ['0x329912', 'mov', 'r2, r4'], ['0x329914', 'mov', 'r3, r5'], ['0x329916', 'str', 'r5, [sp]'], ['0x329918', 'str', 'r5, [sp, #4]'], ['0x32991a', 'bl', '#0x329320']], [['0x3298f8', 'bne', '#0x329968'], ['0x3298fa', 'movs', 'r0, #2'], ['0x3298fc', 'movs', 'r6, #1'], ['0x3298fe', 'bl', '#0x329384'], ['0x329902', 'strb', 'r6, [r5]'], ['0x329904', 'mov', 'r4, r0'], ['0x329906', 'cmp', 'r0, #0'], ['0x329908', 'beq', '#0x329968'], ['0x32990a', 'movs', 'r5, #0'], ['0x32990c', 'mov', 'r0, r6'], ['0x32990e', 'movw', 'r1, #0x105'], ['0x329912', 'mov', 'r2, r4'], ['0x329914', 'mov', 'r3, r5'], ['0x329916', 'str', 'r5, [sp]'], ['0x329918', 'str', 'r5, [sp, #4]'], ['0x32991a', 'bl', '#0x329320']]]}
- {'site': '0x329952', 'target': '0x329320', 'contexts': [[['0x329932', 'ldrb', 'r4, [r3]'], ['0x329934', 'cbz', 'r4, #0x329968'], ['0x329936', 'movs', 'r0, #2'], ['0x329938', 'movs', 'r5, #0'], ['0x32993a', 'bl', '#0x3293cc'], ['0x32993e', 'strb', 'r5, [r6]'], ['0x329940', 'mov', 'r4, r0'], ['0x329942', 'cbz', 'r0, #0x329968'], ['0x329944', 'movs', 'r0, #1'], ['0x329946', 'mov.w', 'r1, #0x11c'], ['0x32994a', 'mov', 'r2, r4'], ['0x32994c', 'mov', 'r3, r5'], ['0x32994e', 'str', 'r5, [sp]'], ['0x329950', 'str', 'r5, [sp, #4]'], ['0x329952', 'bl', '#0x329320']], [['0x329930', 'ldr', 'r3, [pc, #0x48]'], ['0x329932', 'ldrb', 'r4, [r3]'], ['0x329934', 'cbz', 'r4, #0x329968'], ['0x329936', 'movs', 'r0, #2'], ['0x329938', 'movs', 'r5, #0'], ['0x32993a', 'bl', '#0x3293cc'], ['0x32993e', 'strb', 'r5, [r6]'], ['0x329940', 'mov', 'r4, r0'], ['0x329942', 'cbz', 'r0, #0x329968'], ['0x329944', 'movs', 'r0, #1'], ['0x329946', 'mov.w', 'r1, #0x11c'], ['0x32994a', 'mov', 'r2, r4'], ['0x32994c', 'mov', 'r3, r5'], ['0x32994e', 'str', 'r5, [sp]'], ['0x329950', 'str', 'r5, [sp, #4]'], ['0x329952', 'bl', '#0x329320']]]}
- {'site': '0x3299a8', 'target': '0x329320', 'contexts': [[['0x329988', 'ldr', 'r3, [pc, #0x34]'], ['0x32998a', 'push', '{r4, r5, r7, lr}'], ['0x32998c', 'sub', 'sp, #8'], ['0x32998e', 'add', 'r7, sp, #8'], ['0x329990', 'strb', 'r0, [r3]'], ['0x329992', 'bl', '#0x3298dc'], ['0x329996', 'mov', 'r4, r0'], ['0x329998', 'cbz', 'r0, #0x3299ba'], ['0x32999a', 'movs', 'r5, #0'], ['0x32999c', 'movs', 'r0, #1'], ['0x32999e', 'movs', 'r1, #0xb5'], ['0x3299a0', 'mov', 'r2, r4'], ['0x3299a2', 'mov', 'r3, r5'], ['0x3299a4', 'str', 'r5, [sp]'], ['0x3299a6', 'str', 'r5, [sp, #4]'], ['0x3299a8', 'bl', '#0x329320']], [['0x329986', 'lsls', 'r2, r7, #2'], ['0x329988', 'ldr', 'r3, [pc, #0x34]'], ['0x32998a', 'push', '{r4, r5, r7, lr}'], ['0x32998c', 'sub', 'sp, #8'], ['0x32998e', 'add', 'r7, sp, #8'], ['0x329990', 'strb', 'r0, [r3]'], ['0x329992', 'bl', '#0x3298dc'], ['0x329996', 'mov', 'r4, r0'], ['0x329998', 'cbz', 'r0, #0x3299ba'], ['0x32999a', 'movs', 'r5, #0'], ['0x32999c', 'movs', 'r0, #1'], ['0x32999e', 'movs', 'r1, #0xb5'], ['0x3299a0', 'mov', 'r2, r4'], ['0x3299a2', 'mov', 'r3, r5'], ['0x3299a4', 'str', 'r5, [sp]'], ['0x3299a6', 'str', 'r5, [sp, #4]'], ['0x3299a8', 'bl', '#0x329320']]]}
- {'site': '0x3299f6', 'target': '0x329320', 'contexts': [[['0x3299d6', 'movs', 'r0, #1'], ['0x3299d8', 'add', 'r7, sp, #8'], ['0x3299da', 'ldr', 'r2, [r3]'], ['0x3299dc', 'adds', 'r2, r0, r2'], ['0x3299de', 'str', 'r2, [r3]'], ['0x3299e0', 'bl', '#0x3298dc'], ['0x3299e4', 'mov', 'r4, r0'], ['0x3299e6', 'cbz', 'r0, #0x329a08'], ['0x3299e8', 'movs', 'r5, #0'], ['0x3299ea', 'movs', 'r0, #1'], ['0x3299ec', 'movs', 'r1, #0x91'], ['0x3299ee', 'mov', 'r2, r4'], ['0x3299f0', 'mov', 'r3, r5'], ['0x3299f2', 'str', 'r5, [sp]'], ['0x3299f4', 'str', 'r5, [sp, #4]'], ['0x3299f6', 'bl', '#0x329320']], [['0x3299d4', 'adds', 'r0, #0xff'], ['0x3299d6', 'movs', 'r0, #1'], ['0x3299d8', 'add', 'r7, sp, #8'], ['0x3299da', 'ldr', 'r2, [r3]'], ['0x3299dc', 'adds', 'r2, r0, r2'], ['0x3299de', 'str', 'r2, [r3]'], ['0x3299e0', 'bl', '#0x3298dc'], ['0x3299e4', 'mov', 'r4, r0'], ['0x3299e6', 'cbz', 'r0, #0x329a08'], ['0x3299e8', 'movs', 'r5, #0'], ['0x3299ea', 'movs', 'r0, #1'], ['0x3299ec', 'movs', 'r1, #0x91'], ['0x3299ee', 'mov', 'r2, r4'], ['0x3299f0', 'mov', 'r3, r5'], ['0x3299f2', 'str', 'r5, [sp]'], ['0x3299f4', 'str', 'r5, [sp, #4]'], ['0x3299f6', 'bl', '#0x329320']]]}
- {'site': '0x329c80', 'target': '0x329c1a', 'contexts': [[['0x329c60', 'bfi', 'r4, r0, #0, #4'], ['0x329c64', 'movs', 'r0, #0'], ['0x329c66', 'bfi', 'r0, r1, #4, #0xc'], ['0x329c6a', 'strh', 'r0, [r7, #2]'], ['0x329c6c', 'ldr', 'r1, [r7]'], ['0x329c6e', 'mov', 'r0, r7'], ['0x329c70', 'strb', 'r4, [r7, #4]'], ['0x329c72', 'add.w', 'r4, r7, #8'], ['0x329c76', 'bfi', 'r1, r2, #8, #0xc'], ['0x329c7a', 'str', 'r1, [r7]'], ['0x329c7c', 'strb', 'r3, [r4, #-0x8]!'], ['0x329c80', 'bl', '#0x329c1a']], [['0x329c5e', 'strh', 'r4, [r7, #4]'], ['0x329c60', 'bfi', 'r4, r0, #0, #4'], ['0x329c64', 'movs', 'r0, #0'], ['0x329c66', 'bfi', 'r0, r1, #4, #0xc'], ['0x329c6a', 'strh', 'r0, [r7, #2]'], ['0x329c6c', 'ldr', 'r1, [r7]'], ['0x329c6e', 'mov', 'r0, r7'], ['0x329c70', 'strb', 'r4, [r7, #4]'], ['0x329c72', 'add.w', 'r4, r7, #8'], ['0x329c76', 'bfi', 'r1, r2, #8, #0xc'], ['0x329c7a', 'str', 'r1, [r7]'], ['0x329c7c', 'strb', 'r3, [r4, #-0x8]!'], ['0x329c80', 'bl', '#0x329c1a']]]}
- {'site': '0x329cfc', 'target': '0x329c1a', 'contexts': [[['0x329cdc', 'blx', '#0xe08cc'], ['0x329ce0', 'movs', 'r1, r2'], ['0x329ce2', 'asrs', 'r6, r0, #0x18'], ['0x329ce4', 'ldrh', 'r0, [r1, #0x1e]'], ['0x329ce6', 'lsls', 'r7, r6, #3'], ['0x329ce8', 'push', '{r7, lr}'], ['0x329cea', 'sub', 'sp, #8'], ['0x329cec', 'add', 'r7, sp, #0'], ['0x329cee', 'movs', 'r3, #0'], ['0x329cf0', 'str', 'r3, [r7, #4]'], ['0x329cf2', 'str', 'r3, [r7]'], ['0x329cf4', 'bfi', 'r3, r0, #4, #0xc'], ['0x329cf8', 'mov', 'r0, r7'], ['0x329cfa', 'strh', 'r3, [r7, #4]'], ['0x329cfc', 'bl', '#0x329c1a']], [['0x329cda', 'mcr', 'p5, #4, pc, c12, c6, #5'], ['0x329cde', 'ldcl', 'p0, c0, [r6, #0x44]!'], ['0x329ce2', 'asrs', 'r6, r0, #0x18'], ['0x329ce4', 'ldrh', 'r0, [r1, #0x1e]'], ['0x329ce6', 'lsls', 'r7, r6, #3'], ['0x329ce8', 'push', '{r7, lr}'], ['0x329cea', 'sub', 'sp, #8'], ['0x329cec', 'add', 'r7, sp, #0'], ['0x329cee', 'movs', 'r3, #0'], ['0x329cf0', 'str', 'r3, [r7, #4]'], ['0x329cf2', 'str', 'r3, [r7]'], ['0x329cf4', 'bfi', 'r3, r0, #4, #0xc'], ['0x329cf8', 'mov', 'r0, r7'], ['0x329cfa', 'strh', 'r3, [r7, #4]'], ['0x329cfc', 'bl', '#0x329c1a']]]}
- {'site': '0x329d32', 'target': '0x329c1a', 'contexts': [[['0x329d12', 'sub', 'sp, #0xc'], ['0x329d14', 'add', 'r7, sp, #0'], ['0x329d16', 'movs', 'r3, #0'], ['0x329d18', 'add.w', 'r4, r7, #8'], ['0x329d1c', 'str', 'r3, [r7, #4]'], ['0x329d1e', 'movs', 'r2, #1'], ['0x329d20', 'bfi', 'r3, r0, #4, #0xc'], ['0x329d24', 'mov', 'r0, r7'], ['0x329d26', 'strh', 'r3, [r7, #4]'], ['0x329d28', 'bfi', 'r3, r2, #0, #4'], ['0x329d2c', 'strb', 'r3, [r7, #4]'], ['0x329d2e', 'str', 'r1, [r4, #-0x8]!'], ['0x329d32', 'bl', '#0x329c1a']], [['0x329d10', 'push', '{r4, r7, lr}'], ['0x329d12', 'sub', 'sp, #0xc'], ['0x329d14', 'add', 'r7, sp, #0'], ['0x329d16', 'movs', 'r3, #0'], ['0x329d18', 'add.w', 'r4, r7, #8'], ['0x329d1c', 'str', 'r3, [r7, #4]'], ['0x329d1e', 'movs', 'r2, #1'], ['0x329d20', 'bfi', 'r3, r0, #4, #0xc'], ['0x329d24', 'mov', 'r0, r7'], ['0x329d26', 'strh', 'r3, [r7, #4]'], ['0x329d28', 'bfi', 'r3, r2, #0, #4'], ['0x329d2c', 'strb', 'r3, [r7, #4]'], ['0x329d2e', 'str', 'r1, [r4, #-0x8]!'], ['0x329d32', 'bl', '#0x329c1a']]]}
- {'site': '0x329d6a', 'target': '0x329c1a', 'contexts': [[['0x329d4a', 'add', 'r7, sp, #0'], ['0x329d4c', 'movs', 'r3, #0'], ['0x329d4e', 'movs', 'r2, #3'], ['0x329d50', 'str', 'r3, [r7, #4]'], ['0x329d52', 'str', 'r3, [r7]'], ['0x329d54', 'bfi', 'r3, r0, #4, #0xc'], ['0x329d58', 'mov', 'r0, r7'], ['0x329d5a', 'strh', 'r3, [r7, #4]'], ['0x329d5c', 'bfi', 'r3, r2, #0, #4'], ['0x329d60', 'strb', 'r3, [r7, #4]'], ['0x329d62', 'movs', 'r3, #0'], ['0x329d64', 'bfi', 'r3, r1, #4, #0xc'], ['0x329d68', 'strh', 'r3, [r7, #2]'], ['0x329d6a', 'bl', '#0x329c1a']], [['0x329d48', 'sub', 'sp, #8'], ['0x329d4a', 'add', 'r7, sp, #0'], ['0x329d4c', 'movs', 'r3, #0'], ['0x329d4e', 'movs', 'r2, #3'], ['0x329d50', 'str', 'r3, [r7, #4]'], ['0x329d52', 'str', 'r3, [r7]'], ['0x329d54', 'bfi', 'r3, r0, #4, #0xc'], ['0x329d58', 'mov', 'r0, r7'], ['0x329d5a', 'strh', 'r3, [r7, #4]'], ['0x329d5c', 'bfi', 'r3, r2, #0, #4'], ['0x329d60', 'strb', 'r3, [r7, #4]'], ['0x329d62', 'movs', 'r3, #0'], ['0x329d64', 'bfi', 'r3, r1, #4, #0xc'], ['0x329d68', 'strh', 'r3, [r7, #2]'], ['0x329d6a', 'bl', '#0x329c1a']]]}
- {'site': '0x329da2', 'target': '0x329c1a', 'contexts': [[['0x329d82', 'add', 'r7, sp, #0'], ['0x329d84', 'movs', 'r3, #0'], ['0x329d86', 'movs', 'r2, #4'], ['0x329d88', 'str', 'r3, [r7, #4]'], ['0x329d8a', 'str', 'r3, [r7]'], ['0x329d8c', 'bfi', 'r3, r0, #4, #0xc'], ['0x329d90', 'mov', 'r0, r7'], ['0x329d92', 'strh', 'r3, [r7, #4]'], ['0x329d94', 'bfi', 'r3, r2, #0, #4'], ['0x329d98', 'strb', 'r3, [r7, #4]'], ['0x329d9a', 'movs', 'r3, #0'], ['0x329d9c', 'bfi', 'r3, r1, #4, #0xc'], ['0x329da0', 'strh', 'r3, [r7, #2]'], ['0x329da2', 'bl', '#0x329c1a']], [['0x329d80', 'sub', 'sp, #8'], ['0x329d82', 'add', 'r7, sp, #0'], ['0x329d84', 'movs', 'r3, #0'], ['0x329d86', 'movs', 'r2, #4'], ['0x329d88', 'str', 'r3, [r7, #4]'], ['0x329d8a', 'str', 'r3, [r7]'], ['0x329d8c', 'bfi', 'r3, r0, #4, #0xc'], ['0x329d90', 'mov', 'r0, r7'], ['0x329d92', 'strh', 'r3, [r7, #4]'], ['0x329d94', 'bfi', 'r3, r2, #0, #4'], ['0x329d98', 'strb', 'r3, [r7, #4]'], ['0x329d9a', 'movs', 'r3, #0'], ['0x329d9c', 'bfi', 'r3, r1, #4, #0xc'], ['0x329da0', 'strh', 'r3, [r7, #2]'], ['0x329da2', 'bl', '#0x329c1a']]]}
- {'site': '0x329e72', 'target': '0x329ce8', 'contexts': [[['0x329e52', 'b', '#0x329e72'], ['0x329e54', 'movs', 'r0, #1'], ['0x329e56', 'movs', 'r1, #0xa'], ['0x329e58', 'mov', 'r2, r4'], ['0x329e5a', 'ldr', 'r3, [pc, #0x28]'], ['0x329e5c', 'blx', '#0xdfea8'], ['0x329e60', 'movs', 'r0, #0x58'], ['0x329e62', 'b', '#0x329e72'], ['0x329e64', 'movs', 'r0, #1'], ['0x329e66', 'movs', 'r1, #0xa'], ['0x329e68', 'mov', 'r2, r4'], ['0x329e6a', 'ldr', 'r3, [pc, #0x1c]'], ['0x329e6c', 'blx', '#0xdfea8'], ['0x329e70', 'movs', 'r0, #0x59'], ['0x329e72', 'bl', '#0x329ce8']], [['0x329e50', 'movs', 'r0, #0x57'], ['0x329e52', 'b', '#0x329e72'], ['0x329e54', 'movs', 'r0, #1'], ['0x329e56', 'movs', 'r1, #0xa'], ['0x329e58', 'mov', 'r2, r4'], ['0x329e5a', 'ldr', 'r3, [pc, #0x28]'], ['0x329e5c', 'blx', '#0xdfea8'], ['0x329e60', 'movs', 'r0, #0x58'], ['0x329e62', 'b', '#0x329e72'], ['0x329e64', 'movs', 'r0, #1'], ['0x329e66', 'movs', 'r1, #0xa'], ['0x329e68', 'mov', 'r2, r4'], ['0x329e6a', 'ldr', 'r3, [pc, #0x1c]'], ['0x329e6c', 'blx', '#0xdfea8'], ['0x329e70', 'movs', 'r0, #0x59'], ['0x329e72', 'bl', '#0x329ce8']]]}
- {'site': '0x329ede', 'target': '0x329ce8', 'contexts': [[['0x329ebe', 'b', '#0x329ede'], ['0x329ec0', 'movs', 'r0, #1'], ['0x329ec2', 'movs', 'r1, #0xa'], ['0x329ec4', 'mov', 'r2, r4'], ['0x329ec6', 'ldr', 'r3, [pc, #0x28]'], ['0x329ec8', 'blx', '#0xdfea8'], ['0x329ecc', 'movs', 'r0, #0x5b'], ['0x329ece', 'b', '#0x329ede'], ['0x329ed0', 'movs', 'r0, #1'], ['0x329ed2', 'movs', 'r1, #0xa'], ['0x329ed4', 'mov', 'r2, r4'], ['0x329ed6', 'ldr', 'r3, [pc, #0x1c]'], ['0x329ed8', 'blx', '#0xdfea8'], ['0x329edc', 'movs', 'r0, #0x5c'], ['0x329ede', 'bl', '#0x329ce8']], [['0x329ebc', 'movs', 'r0, #0x5a'], ['0x329ebe', 'b', '#0x329ede'], ['0x329ec0', 'movs', 'r0, #1'], ['0x329ec2', 'movs', 'r1, #0xa'], ['0x329ec4', 'mov', 'r2, r4'], ['0x329ec6', 'ldr', 'r3, [pc, #0x28]'], ['0x329ec8', 'blx', '#0xdfea8'], ['0x329ecc', 'movs', 'r0, #0x5b'], ['0x329ece', 'b', '#0x329ede'], ['0x329ed0', 'movs', 'r0, #1'], ['0x329ed2', 'movs', 'r1, #0xa'], ['0x329ed4', 'mov', 'r2, r4'], ['0x329ed6', 'ldr', 'r3, [pc, #0x1c]'], ['0x329ed8', 'blx', '#0xdfea8'], ['0x329edc', 'movs', 'r0, #0x5c'], ['0x329ede', 'bl', '#0x329ce8']]]}
- {'site': '0x329f00', 'target': '0x329ce8', 'contexts': [[['0x329ee0', 'vmax.u8', 'd4, d3, d16'], ['0x329ee4', 'pop', '{r4, r5, r7, pc}'], ['0x329ee6', 'nop', ''], ['0x329ee8', 'movs', 'r5, r0'], ['0x329eea', 'asrs', 'r6, r0, #0x18'], ['0x329eec', 'ldr', 'r4, [pc, #0x9c]'], ['0x329eee', 'lsls', 'r2, r7, #2'], ['0x329ef0', 'ldr', 'r4, [pc, #0x1a8]'], ['0x329ef2', 'lsls', 'r2, r7, #2'], ['0x329ef4', 'ldr', 'r4, [pc, #0x2b4]'], ['0x329ef6', 'lsls', 'r2, r7, #2'], ['0x329ef8', 'push', '{r4, r5, r7, lr}'], ['0x329efa', 'movs', 'r0, #2'], ['0x329efc', 'ldr', 'r4, [pc, #0x1c]'], ['0x329efe', 'add', 'r7, sp, #0'], ['0x329f00', 'bl', '#0x329ce8']], [['0x329ede', 'bl', '#0x329ce8'], ['0x329ee2', 'mov', 'r0, r4'], ['0x329ee4', 'pop', '{r4, r5, r7, pc}'], ['0x329ee6', 'nop', ''], ['0x329ee8', 'movs', 'r5, r0'], ['0x329eea', 'asrs', 'r6, r0, #0x18'], ['0x329eec', 'ldr', 'r4, [pc, #0x9c]'], ['0x329eee', 'lsls', 'r2, r7, #2'], ['0x329ef0', 'ldr', 'r4, [pc, #0x1a8]'], ['0x329ef2', 'lsls', 'r2, r7, #2'], ['0x329ef4', 'ldr', 'r4, [pc, #0x2b4]'], ['0x329ef6', 'lsls', 'r2, r7, #2'], ['0x329ef8', 'push', '{r4, r5, r7, lr}'], ['0x329efa', 'movs', 'r0, #2'], ['0x329efc', 'ldr', 'r4, [pc, #0x1c]'], ['0x329efe', 'add', 'r7, sp, #0'], ['0x329f00', 'bl', '#0x329ce8']]]}
- {'site': '0x32a510', 'target': '0x32a4fc', 'contexts': [[['0x32a4f0', 'add', 'r7, sp, #0'], ['0x32a4f2', 'pop', '{r7, pc}'], ['0x32a4f4', 'push', '{r7, lr}'], ['0x32a4f6', 'adds', 'r0, #0x10'], ['0x32a4f8', 'add', 'r7, sp, #0'], ['0x32a4fa', 'pop', '{r7, pc}'], ['0x32a4fc', 'push', '{r7, lr}'], ['0x32a4fe', 'add', 'r7, sp, #0'], ['0x32a500', 'str', 'r1, [r0]'], ['0x32a502', 'pop', '{r7, pc}'], ['0x32a504', 'push', '{r7, lr}'], ['0x32a506', 'sub', 'sp, #8'], ['0x32a508', 'mov', 'r3, r0'], ['0x32a50a', 'add', 'r7, sp, #0'], ['0x32a50c', 'adds', 'r0, r7, #4'], ['0x32a50e', 'ldr', 'r1, [r3, #0xc]'], ['0x32a510', 'bl', '#0x32a4fc']], [['0x32a4ee', 'adds', 'r0, #8'], ['0x32a4f0', 'add', 'r7, sp, #0'], ['0x32a4f2', 'pop', '{r7, pc}'], ['0x32a4f4', 'push', '{r7, lr}'], ['0x32a4f6', 'adds', 'r0, #0x10'], ['0x32a4f8', 'add', 'r7, sp, #0'], ['0x32a4fa', 'pop', '{r7, pc}'], ['0x32a4fc', 'push', '{r7, lr}'], ['0x32a4fe', 'add', 'r7, sp, #0'], ['0x32a500', 'str', 'r1, [r0]'], ['0x32a502', 'pop', '{r7, pc}'], ['0x32a504', 'push', '{r7, lr}'], ['0x32a506', 'sub', 'sp, #8'], ['0x32a508', 'mov', 'r3, r0'], ['0x32a50a', 'add', 'r7, sp, #0'], ['0x32a50c', 'adds', 'r0, r7, #4'], ['0x32a50e', 'ldr', 'r1, [r3, #0xc]'], ['0x32a510', 'bl', '#0x32a4fc']]]}
- {'site': '0x32a532', 'target': '0x32a4fc', 'contexts': [[['0x32a512', 'vqrshrun.s64', 'd22, q12, #0xc'], ['0x32a516', 'add.w', 'r7, r7, #8'], ['0x32a51a', 'mov', 'sp, r7'], ['0x32a51c', 'pop', '{r7, pc}'], ['0x32a51e', 'push', '{r7, lr}'], ['0x32a520', 'add', 'r7, sp, #0'], ['0x32a522', 'bl', '#0x32a504'], ['0x32a526', 'pop', '{r7, pc}'], ['0x32a528', 'push', '{r7, lr}'], ['0x32a52a', 'sub', 'sp, #8'], ['0x32a52c', 'add', 'r7, sp, #0'], ['0x32a52e', 'adds', 'r1, r0, #4'], ['0x32a530', 'adds', 'r0, r7, #4'], ['0x32a532', 'bl', '#0x32a4fc']], [['0x32a510', 'bl', '#0x32a4fc'], ['0x32a514', 'ldr', 'r0, [r7, #4]'], ['0x32a516', 'add.w', 'r7, r7, #8'], ['0x32a51a', 'mov', 'sp, r7'], ['0x32a51c', 'pop', '{r7, pc}'], ['0x32a51e', 'push', '{r7, lr}'], ['0x32a520', 'add', 'r7, sp, #0'], ['0x32a522', 'bl', '#0x32a504'], ['0x32a526', 'pop', '{r7, pc}'], ['0x32a528', 'push', '{r7, lr}'], ['0x32a52a', 'sub', 'sp, #8'], ['0x32a52c', 'add', 'r7, sp, #0'], ['0x32a52e', 'adds', 'r1, r0, #4'], ['0x32a530', 'adds', 'r0, r7, #4'], ['0x32a532', 'bl', '#0x32a4fc']]]}
- {'site': '0x32a544', 'target': '0x32a528', 'contexts': [[], [['0x32a522', 'bl', '#0x32a504'], ['0x32a526', 'pop', '{r7, pc}'], ['0x32a528', 'push', '{r7, lr}'], ['0x32a52a', 'sub', 'sp, #8'], ['0x32a52c', 'add', 'r7, sp, #0'], ['0x32a52e', 'adds', 'r1, r0, #4'], ['0x32a530', 'adds', 'r0, r7, #4'], ['0x32a532', 'bl', '#0x32a4fc'], ['0x32a536', 'ldr', 'r0, [r7, #4]'], ['0x32a538', 'add.w', 'r7, r7, #8'], ['0x32a53c', 'mov', 'sp, r7'], ['0x32a53e', 'pop', '{r7, pc}'], ['0x32a540', 'push', '{r7, lr}'], ['0x32a542', 'add', 'r7, sp, #0'], ['0x32a544', 'bl', '#0x32a528']]]}
- {'site': '0x32a8de', 'target': '0x32a8ba', 'contexts': [[['0x32a8be', 'add', 'r7, sp, #0'], ['0x32a8c0', 'movs', 'r1, #0'], ['0x32a8c2', 'movs', 'r2, #0x10'], ['0x32a8c4', 'adds', 'r0, #4'], ['0x32a8c6', 'blx', '#0xe178c'], ['0x32a8ca', 'movs', 'r3, #0'], ['0x32a8cc', 'mov', 'r0, r4'], ['0x32a8ce', 'str', 'r3, [r4, #0x14]'], ['0x32a8d0', 'bl', '#0x32a8a8'], ['0x32a8d4', 'mov', 'r0, r4'], ['0x32a8d6', 'pop', '{r3, r4, r7, pc}'], ['0x32a8d8', 'push', '{r3, r4, r7, lr}'], ['0x32a8da', 'mov', 'r4, r0'], ['0x32a8dc', 'add', 'r7, sp, #0'], ['0x32a8de', 'bl', '#0x32a8ba']], [['0x32a8bc', 'mov', 'r4, r0'], ['0x32a8be', 'add', 'r7, sp, #0'], ['0x32a8c0', 'movs', 'r1, #0'], ['0x32a8c2', 'movs', 'r2, #0x10'], ['0x32a8c4', 'adds', 'r0, #4'], ['0x32a8c6', 'blx', '#0xe178c'], ['0x32a8ca', 'movs', 'r3, #0'], ['0x32a8cc', 'mov', 'r0, r4'], ['0x32a8ce', 'str', 'r3, [r4, #0x14]'], ['0x32a8d0', 'bl', '#0x32a8a8'], ['0x32a8d4', 'mov', 'r0, r4'], ['0x32a8d6', 'pop', '{r3, r4, r7, pc}'], ['0x32a8d8', 'push', '{r3, r4, r7, lr}'], ['0x32a8da', 'mov', 'r4, r0'], ['0x32a8dc', 'add', 'r7, sp, #0'], ['0x32a8de', 'bl', '#0x32a8ba']]]}
- {'site': '0x32a8ec', 'target': '0x32a8d8', 'contexts': [[['0x32a8cc', 'mov', 'r0, r4'], ['0x32a8ce', 'str', 'r3, [r4, #0x14]'], ['0x32a8d0', 'bl', '#0x32a8a8'], ['0x32a8d4', 'mov', 'r0, r4'], ['0x32a8d6', 'pop', '{r3, r4, r7, pc}'], ['0x32a8d8', 'push', '{r3, r4, r7, lr}'], ['0x32a8da', 'mov', 'r4, r0'], ['0x32a8dc', 'add', 'r7, sp, #0'], ['0x32a8de', 'bl', '#0x32a8ba'], ['0x32a8e2', 'mov', 'r0, r4'], ['0x32a8e4', 'pop', '{r3, r4, r7, pc}'], ['0x32a8e6', 'push', '{r3, r4, r7, lr}'], ['0x32a8e8', 'mov', 'r4, r0'], ['0x32a8ea', 'add', 'r7, sp, #0'], ['0x32a8ec', 'bl', '#0x32a8d8']], [['0x32a8ca', 'movs', 'r3, #0'], ['0x32a8cc', 'mov', 'r0, r4'], ['0x32a8ce', 'str', 'r3, [r4, #0x14]'], ['0x32a8d0', 'bl', '#0x32a8a8'], ['0x32a8d4', 'mov', 'r0, r4'], ['0x32a8d6', 'pop', '{r3, r4, r7, pc}'], ['0x32a8d8', 'push', '{r3, r4, r7, lr}'], ['0x32a8da', 'mov', 'r4, r0'], ['0x32a8dc', 'add', 'r7, sp, #0'], ['0x32a8de', 'bl', '#0x32a8ba'], ['0x32a8e2', 'mov', 'r0, r4'], ['0x32a8e4', 'pop', '{r3, r4, r7, pc}'], ['0x32a8e6', 'push', '{r3, r4, r7, lr}'], ['0x32a8e8', 'mov', 'r4, r0'], ['0x32a8ea', 'add', 'r7, sp, #0'], ['0x32a8ec', 'bl', '#0x32a8d8']]]}
- {'site': '0x32acb4', 'target': '0x329ce8', 'contexts': [[], [['0x32ac92', 'bl', '#0x32a0a0'], ['0x32ac96', 'ldr', 'r0, [r0]'], ['0x32ac98', 'bl', '#0x32ac14'], ['0x32ac9c', 'mov', 'r2, r0'], ['0x32ac9e', 'cbz', 'r0, #0x32aca8'], ['0x32aca0', 'mov', 'r1, r6'], ['0x32aca2', 'bl', '#0x31ff9c'], ['0x32aca6', 'b', '#0x32acb8'], ['0x32aca8', 'movs', 'r0, #1'], ['0x32acaa', 'movs', 'r1, #0xa'], ['0x32acac', 'ldr', 'r3, [pc, #0x18]'], ['0x32acae', 'blx', '#0xdfea8'], ['0x32acb2', 'movs', 'r0, #0x12'], ['0x32acb4', 'bl', '#0x329ce8']]]}
- {'site': '0x32acda', 'target': '0x32accc', 'contexts': [[['0x32acba', 'cmp', 'r4, r8'], ['0x32acbc', 'blt', '#0x32ac8c'], ['0x32acbe', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32acc2', 'nop', ''], ['0x32acc4', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32acc6', 'lsls', 'r7, r6, #3'], ['0x32acc8', 'ldr', 'r5, [pc, #0x90]'], ['0x32acca', 'lsls', 'r2, r7, #2'], ['0x32accc', 'push', '{r7, lr}'], ['0x32acce', 'adds', 'r0, #0x10'], ['0x32acd0', 'add', 'r7, sp, #0'], ['0x32acd2', 'pop', '{r7, pc}'], ['0x32acd4', 'push', '{r7, lr}'], ['0x32acd6', 'sub', 'sp, #8'], ['0x32acd8', 'add', 'r7, sp, #0'], ['0x32acda', 'bl', '#0x32accc']], [['0x32acb8', 'adds', 'r4, #1'], ['0x32acba', 'cmp', 'r4, r8'], ['0x32acbc', 'blt', '#0x32ac8c'], ['0x32acbe', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32acc2', 'nop', ''], ['0x32acc4', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32acc6', 'lsls', 'r7, r6, #3'], ['0x32acc8', 'ldr', 'r5, [pc, #0x90]'], ['0x32acca', 'lsls', 'r2, r7, #2'], ['0x32accc', 'push', '{r7, lr}'], ['0x32acce', 'adds', 'r0, #0x10'], ['0x32acd0', 'add', 'r7, sp, #0'], ['0x32acd2', 'pop', '{r7, pc}'], ['0x32acd4', 'push', '{r7, lr}'], ['0x32acd6', 'sub', 'sp, #8'], ['0x32acd8', 'add', 'r7, sp, #0'], ['0x32acda', 'bl', '#0x32accc']]]}
- {'site': '0x32ace2', 'target': '0x32a6ce', 'contexts': [[['0x32acc2', 'nop', ''], ['0x32acc4', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32acc6', 'lsls', 'r7, r6, #3'], ['0x32acc8', 'ldr', 'r5, [pc, #0x90]'], ['0x32acca', 'lsls', 'r2, r7, #2'], ['0x32accc', 'push', '{r7, lr}'], ['0x32acce', 'adds', 'r0, #0x10'], ['0x32acd0', 'add', 'r7, sp, #0'], ['0x32acd2', 'pop', '{r7, pc}'], ['0x32acd4', 'push', '{r7, lr}'], ['0x32acd6', 'sub', 'sp, #8'], ['0x32acd8', 'add', 'r7, sp, #0'], ['0x32acda', 'bl', '#0x32accc'], ['0x32acde', 'mov', 'r1, r0'], ['0x32ace0', 'adds', 'r0, r7, #4'], ['0x32ace2', 'bl', '#0x32a6ce']], [['0x32acc0', 'strh', 'r0, [r6, #0xe]'], ['0x32acc2', 'nop', ''], ['0x32acc4', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32acc6', 'lsls', 'r7, r6, #3'], ['0x32acc8', 'ldr', 'r5, [pc, #0x90]'], ['0x32acca', 'lsls', 'r2, r7, #2'], ['0x32accc', 'push', '{r7, lr}'], ['0x32acce', 'adds', 'r0, #0x10'], ['0x32acd0', 'add', 'r7, sp, #0'], ['0x32acd2', 'pop', '{r7, pc}'], ['0x32acd4', 'push', '{r7, lr}'], ['0x32acd6', 'sub', 'sp, #8'], ['0x32acd8', 'add', 'r7, sp, #0'], ['0x32acda', 'bl', '#0x32accc'], ['0x32acde', 'mov', 'r1, r0'], ['0x32ace0', 'adds', 'r0, r7, #4'], ['0x32ace2', 'bl', '#0x32a6ce']]]}
- {'site': '0x32ad04', 'target': '0x32a6ce', 'contexts': [[['0x32ace4', 'ldc2l', 'p1, c15, [r4], #0x1c'], ['0x32ace8', 'lsls', 'r0, r1, #0x1c'], ['0x32acea', 'mov', 'sp, r7'], ['0x32acec', 'pop', '{r7, pc}'], ['0x32acee', 'push', '{r7, lr}'], ['0x32acf0', 'adds', 'r0, #0x10'], ['0x32acf2', 'add', 'r7, sp, #0'], ['0x32acf4', 'pop', '{r7, pc}'], ['0x32acf6', 'push', '{r7, lr}'], ['0x32acf8', 'sub', 'sp, #8'], ['0x32acfa', 'add', 'r7, sp, #0'], ['0x32acfc', 'bl', '#0x32acee'], ['0x32ad00', 'mov', 'r1, r0'], ['0x32ad02', 'adds', 'r0, r7, #4'], ['0x32ad04', 'bl', '#0x32a6ce']], [['0x32ace2', 'bl', '#0x32a6ce'], ['0x32ace6', 'add.w', 'r7, r7, #8'], ['0x32acea', 'mov', 'sp, r7'], ['0x32acec', 'pop', '{r7, pc}'], ['0x32acee', 'push', '{r7, lr}'], ['0x32acf0', 'adds', 'r0, #0x10'], ['0x32acf2', 'add', 'r7, sp, #0'], ['0x32acf4', 'pop', '{r7, pc}'], ['0x32acf6', 'push', '{r7, lr}'], ['0x32acf8', 'sub', 'sp, #8'], ['0x32acfa', 'add', 'r7, sp, #0'], ['0x32acfc', 'bl', '#0x32acee'], ['0x32ad00', 'mov', 'r1, r0'], ['0x32ad02', 'adds', 'r0, r7, #4'], ['0x32ad04', 'bl', '#0x32a6ce']]]}
- {'site': '0x32ad24', 'target': '0x32acf6', 'contexts': [[['0x32ad04', 'bl', '#0x32a6ce'], ['0x32ad08', 'add.w', 'r7, r7, #8'], ['0x32ad0c', 'mov', 'sp, r7'], ['0x32ad0e', 'pop', '{r7, pc}'], ['0x32ad10', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32ad14', 'sub', 'sp, #8'], ['0x32ad16', 'mov', 'r6, r0'], ['0x32ad18', 'add', 'r7, sp, #0'], ['0x32ad1a', 'mov', 'r4, r1'], ['0x32ad1c', 'mov', 'r5, r2'], ['0x32ad1e', 'mov', 'r8, r3'], ['0x32ad20', 'b', '#0x32ad46'], ['0x32ad22', 'mov', 'r0, r4'], ['0x32ad24', 'bl', '#0x32acf6']], [['0x32ad02', 'adds', 'r0, r7, #4'], ['0x32ad04', 'bl', '#0x32a6ce'], ['0x32ad08', 'add.w', 'r7, r7, #8'], ['0x32ad0c', 'mov', 'sp, r7'], ['0x32ad0e', 'pop', '{r7, pc}'], ['0x32ad10', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32ad14', 'sub', 'sp, #8'], ['0x32ad16', 'mov', 'r6, r0'], ['0x32ad18', 'add', 'r7, sp, #0'], ['0x32ad1a', 'mov', 'r4, r1'], ['0x32ad1c', 'mov', 'r5, r2'], ['0x32ad1e', 'mov', 'r8, r3'], ['0x32ad20', 'b', '#0x32ad46'], ['0x32ad22', 'mov', 'r0, r4'], ['0x32ad24', 'bl', '#0x32acf6']]]}
- {'site': '0x32ad2e', 'target': '0x30eab2', 'contexts': [[['0x32ad0e', 'pop', '{r7, pc}'], ['0x32ad10', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32ad14', 'sub', 'sp, #8'], ['0x32ad16', 'mov', 'r6, r0'], ['0x32ad18', 'add', 'r7, sp, #0'], ['0x32ad1a', 'mov', 'r4, r1'], ['0x32ad1c', 'mov', 'r5, r2'], ['0x32ad1e', 'mov', 'r8, r3'], ['0x32ad20', 'b', '#0x32ad46'], ['0x32ad22', 'mov', 'r0, r4'], ['0x32ad24', 'bl', '#0x32acf6'], ['0x32ad28', 'mov', 'r2, r8'], ['0x32ad2a', 'mov', 'r1, r0'], ['0x32ad2c', 'mov', 'r0, r6'], ['0x32ad2e', 'bl', '#0x30eab2']], [['0x32ad0c', 'mov', 'sp, r7'], ['0x32ad0e', 'pop', '{r7, pc}'], ['0x32ad10', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32ad14', 'sub', 'sp, #8'], ['0x32ad16', 'mov', 'r6, r0'], ['0x32ad18', 'add', 'r7, sp, #0'], ['0x32ad1a', 'mov', 'r4, r1'], ['0x32ad1c', 'mov', 'r5, r2'], ['0x32ad1e', 'mov', 'r8, r3'], ['0x32ad20', 'b', '#0x32ad46'], ['0x32ad22', 'mov', 'r0, r4'], ['0x32ad24', 'bl', '#0x32acf6'], ['0x32ad28', 'mov', 'r2, r8'], ['0x32ad2a', 'mov', 'r1, r0'], ['0x32ad2c', 'mov', 'r0, r6'], ['0x32ad2e', 'bl', '#0x30eab2']]]}
- {'site': '0x32ad38', 'target': '0x32a41c', 'contexts': [[['0x32ad18', 'add', 'r7, sp, #0'], ['0x32ad1a', 'mov', 'r4, r1'], ['0x32ad1c', 'mov', 'r5, r2'], ['0x32ad1e', 'mov', 'r8, r3'], ['0x32ad20', 'b', '#0x32ad46'], ['0x32ad22', 'mov', 'r0, r4'], ['0x32ad24', 'bl', '#0x32acf6'], ['0x32ad28', 'mov', 'r2, r8'], ['0x32ad2a', 'mov', 'r1, r0'], ['0x32ad2c', 'mov', 'r0, r6'], ['0x32ad2e', 'bl', '#0x30eab2'], ['0x32ad32', 'cbnz', 'r0, #0x32ad3e'], ['0x32ad34', 'mov', 'r0, r4'], ['0x32ad36', 'mov', 'r5, r4'], ['0x32ad38', 'bl', '#0x32a41c']], [['0x32ad16', 'mov', 'r6, r0'], ['0x32ad18', 'add', 'r7, sp, #0'], ['0x32ad1a', 'mov', 'r4, r1'], ['0x32ad1c', 'mov', 'r5, r2'], ['0x32ad1e', 'mov', 'r8, r3'], ['0x32ad20', 'b', '#0x32ad46'], ['0x32ad22', 'mov', 'r0, r4'], ['0x32ad24', 'bl', '#0x32acf6'], ['0x32ad28', 'mov', 'r2, r8'], ['0x32ad2a', 'mov', 'r1, r0'], ['0x32ad2c', 'mov', 'r0, r6'], ['0x32ad2e', 'bl', '#0x30eab2'], ['0x32ad32', 'cbnz', 'r0, #0x32ad3e'], ['0x32ad34', 'mov', 'r0, r4'], ['0x32ad36', 'mov', 'r5, r4'], ['0x32ad38', 'bl', '#0x32a41c']]]}
- {'site': '0x32ad40', 'target': '0x32a414', 'contexts': [[['0x32ad20', 'b', '#0x32ad46'], ['0x32ad22', 'mov', 'r0, r4'], ['0x32ad24', 'bl', '#0x32acf6'], ['0x32ad28', 'mov', 'r2, r8'], ['0x32ad2a', 'mov', 'r1, r0'], ['0x32ad2c', 'mov', 'r0, r6'], ['0x32ad2e', 'bl', '#0x30eab2'], ['0x32ad32', 'cbnz', 'r0, #0x32ad3e'], ['0x32ad34', 'mov', 'r0, r4'], ['0x32ad36', 'mov', 'r5, r4'], ['0x32ad38', 'bl', '#0x32a41c'], ['0x32ad3c', 'b', '#0x32ad44'], ['0x32ad3e', 'mov', 'r0, r4'], ['0x32ad40', 'bl', '#0x32a414']], [['0x32ad1e', 'mov', 'r8, r3'], ['0x32ad20', 'b', '#0x32ad46'], ['0x32ad22', 'mov', 'r0, r4'], ['0x32ad24', 'bl', '#0x32acf6'], ['0x32ad28', 'mov', 'r2, r8'], ['0x32ad2a', 'mov', 'r1, r0'], ['0x32ad2c', 'mov', 'r0, r6'], ['0x32ad2e', 'bl', '#0x30eab2'], ['0x32ad32', 'cbnz', 'r0, #0x32ad3e'], ['0x32ad34', 'mov', 'r0, r4'], ['0x32ad36', 'mov', 'r5, r4'], ['0x32ad38', 'bl', '#0x32a41c'], ['0x32ad3c', 'b', '#0x32ad44'], ['0x32ad3e', 'mov', 'r0, r4'], ['0x32ad40', 'bl', '#0x32a414']]]}
- {'site': '0x32ad4e', 'target': '0x32a4fc', 'contexts': [[['0x32ad2e', 'bl', '#0x30eab2'], ['0x32ad32', 'cbnz', 'r0, #0x32ad3e'], ['0x32ad34', 'mov', 'r0, r4'], ['0x32ad36', 'mov', 'r5, r4'], ['0x32ad38', 'bl', '#0x32a41c'], ['0x32ad3c', 'b', '#0x32ad44'], ['0x32ad3e', 'mov', 'r0, r4'], ['0x32ad40', 'bl', '#0x32a414'], ['0x32ad44', 'mov', 'r4, r0'], ['0x32ad46', 'cmp', 'r4, #0'], ['0x32ad48', 'bne', '#0x32ad22'], ['0x32ad4a', 'adds', 'r0, r7, #4'], ['0x32ad4c', 'mov', 'r1, r5'], ['0x32ad4e', 'bl', '#0x32a4fc']], [['0x32ad2c', 'mov', 'r0, r6'], ['0x32ad2e', 'bl', '#0x30eab2'], ['0x32ad32', 'cbnz', 'r0, #0x32ad3e'], ['0x32ad34', 'mov', 'r0, r4'], ['0x32ad36', 'mov', 'r5, r4'], ['0x32ad38', 'bl', '#0x32a41c'], ['0x32ad3c', 'b', '#0x32ad44'], ['0x32ad3e', 'mov', 'r0, r4'], ['0x32ad40', 'bl', '#0x32a414'], ['0x32ad44', 'mov', 'r4, r0'], ['0x32ad46', 'cmp', 'r4, #0'], ['0x32ad48', 'bne', '#0x32ad22'], ['0x32ad4a', 'adds', 'r0, r7, #4'], ['0x32ad4c', 'mov', 'r1, r5'], ['0x32ad4e', 'bl', '#0x32a4fc']]]}
- {'site': '0x32ad68', 'target': '0x32a1f0', 'contexts': [[['0x32ad48', 'bne', '#0x32ad22'], ['0x32ad4a', 'adds', 'r0, r7, #4'], ['0x32ad4c', 'mov', 'r1, r5'], ['0x32ad4e', 'bl', '#0x32a4fc'], ['0x32ad52', 'ldr', 'r0, [r7, #4]'], ['0x32ad54', 'add.w', 'r7, r7, #8'], ['0x32ad58', 'mov', 'sp, r7'], ['0x32ad5a', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32ad5e', 'push', '{r4, r5, r6, r7, lr}'], ['0x32ad60', 'sub', 'sp, #0xc'], ['0x32ad62', 'add', 'r7, sp, #0'], ['0x32ad64', 'mov', 'r4, r0'], ['0x32ad66', 'mov', 'r5, r1'], ['0x32ad68', 'bl', '#0x32a1f0']], [['0x32ad46', 'cmp', 'r4, #0'], ['0x32ad48', 'bne', '#0x32ad22'], ['0x32ad4a', 'adds', 'r0, r7, #4'], ['0x32ad4c', 'mov', 'r1, r5'], ['0x32ad4e', 'bl', '#0x32a4fc'], ['0x32ad52', 'ldr', 'r0, [r7, #4]'], ['0x32ad54', 'add.w', 'r7, r7, #8'], ['0x32ad58', 'mov', 'sp, r7'], ['0x32ad5a', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32ad5e', 'push', '{r4, r5, r6, r7, lr}'], ['0x32ad60', 'sub', 'sp, #0xc'], ['0x32ad62', 'add', 'r7, sp, #0'], ['0x32ad64', 'mov', 'r4, r0'], ['0x32ad66', 'mov', 'r5, r1'], ['0x32ad68', 'bl', '#0x32a1f0']]]}
- {'site': '0x32ad70', 'target': '0x32a49c', 'contexts': [[], [['0x32ad4e', 'bl', '#0x32a4fc'], ['0x32ad52', 'ldr', 'r0, [r7, #4]'], ['0x32ad54', 'add.w', 'r7, r7, #8'], ['0x32ad58', 'mov', 'sp, r7'], ['0x32ad5a', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32ad5e', 'push', '{r4, r5, r6, r7, lr}'], ['0x32ad60', 'sub', 'sp, #0xc'], ['0x32ad62', 'add', 'r7, sp, #0'], ['0x32ad64', 'mov', 'r4, r0'], ['0x32ad66', 'mov', 'r5, r1'], ['0x32ad68', 'bl', '#0x32a1f0'], ['0x32ad6c', 'mov', 'r6, r0'], ['0x32ad6e', 'mov', 'r0, r4'], ['0x32ad70', 'bl', '#0x32a49c']]]}
- {'site': '0x32ad7c', 'target': '0x32ad10', 'contexts': [[['0x32ad5c', 'strh', 'r0, [r6, #0xe]'], ['0x32ad5e', 'push', '{r4, r5, r6, r7, lr}'], ['0x32ad60', 'sub', 'sp, #0xc'], ['0x32ad62', 'add', 'r7, sp, #0'], ['0x32ad64', 'mov', 'r4, r0'], ['0x32ad66', 'mov', 'r5, r1'], ['0x32ad68', 'bl', '#0x32a1f0'], ['0x32ad6c', 'mov', 'r6, r0'], ['0x32ad6e', 'mov', 'r0, r4'], ['0x32ad70', 'bl', '#0x32a49c'], ['0x32ad74', 'mov', 'r1, r6'], ['0x32ad76', 'mov', 'r3, r5'], ['0x32ad78', 'mov', 'r2, r0'], ['0x32ad7a', 'mov', 'r0, r4'], ['0x32ad7c', 'bl', '#0x32ad10']], [['0x32ad5a', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32ad5e', 'push', '{r4, r5, r6, r7, lr}'], ['0x32ad60', 'sub', 'sp, #0xc'], ['0x32ad62', 'add', 'r7, sp, #0'], ['0x32ad64', 'mov', 'r4, r0'], ['0x32ad66', 'mov', 'r5, r1'], ['0x32ad68', 'bl', '#0x32a1f0'], ['0x32ad6c', 'mov', 'r6, r0'], ['0x32ad6e', 'mov', 'r0, r4'], ['0x32ad70', 'bl', '#0x32a49c'], ['0x32ad74', 'mov', 'r1, r6'], ['0x32ad76', 'mov', 'r3, r5'], ['0x32ad78', 'mov', 'r2, r0'], ['0x32ad7a', 'mov', 'r0, r4'], ['0x32ad7c', 'bl', '#0x32ad10']]]}
- {'site': '0x32ad84', 'target': '0x32a528', 'contexts': [[['0x32ad64', 'mov', 'r4, r0'], ['0x32ad66', 'mov', 'r5, r1'], ['0x32ad68', 'bl', '#0x32a1f0'], ['0x32ad6c', 'mov', 'r6, r0'], ['0x32ad6e', 'mov', 'r0, r4'], ['0x32ad70', 'bl', '#0x32a49c'], ['0x32ad74', 'mov', 'r1, r6'], ['0x32ad76', 'mov', 'r3, r5'], ['0x32ad78', 'mov', 'r2, r0'], ['0x32ad7a', 'mov', 'r0, r4'], ['0x32ad7c', 'bl', '#0x32ad10'], ['0x32ad80', 'str', 'r0, [r7, #4]'], ['0x32ad82', 'mov', 'r0, r4'], ['0x32ad84', 'bl', '#0x32a528']], [['0x32ad62', 'add', 'r7, sp, #0'], ['0x32ad64', 'mov', 'r4, r0'], ['0x32ad66', 'mov', 'r5, r1'], ['0x32ad68', 'bl', '#0x32a1f0'], ['0x32ad6c', 'mov', 'r6, r0'], ['0x32ad6e', 'mov', 'r0, r4'], ['0x32ad70', 'bl', '#0x32a49c'], ['0x32ad74', 'mov', 'r1, r6'], ['0x32ad76', 'mov', 'r3, r5'], ['0x32ad78', 'mov', 'r2, r0'], ['0x32ad7a', 'mov', 'r0, r4'], ['0x32ad7c', 'bl', '#0x32ad10'], ['0x32ad80', 'str', 'r0, [r7, #4]'], ['0x32ad82', 'mov', 'r0, r4'], ['0x32ad84', 'bl', '#0x32a528']]]}
- {'site': '0x32ad8e', 'target': '0x32a0da', 'contexts': [[['0x32ad6e', 'mov', 'r0, r4'], ['0x32ad70', 'bl', '#0x32a49c'], ['0x32ad74', 'mov', 'r1, r6'], ['0x32ad76', 'mov', 'r3, r5'], ['0x32ad78', 'mov', 'r2, r0'], ['0x32ad7a', 'mov', 'r0, r4'], ['0x32ad7c', 'bl', '#0x32ad10'], ['0x32ad80', 'str', 'r0, [r7, #4]'], ['0x32ad82', 'mov', 'r0, r4'], ['0x32ad84', 'bl', '#0x32a528'], ['0x32ad88', 'mov', 'r1, r7'], ['0x32ad8a', 'str', 'r0, [r7]'], ['0x32ad8c', 'adds', 'r0, r7, #4'], ['0x32ad8e', 'bl', '#0x32a0da']], [['0x32ad6c', 'mov', 'r6, r0'], ['0x32ad6e', 'mov', 'r0, r4'], ['0x32ad70', 'bl', '#0x32a49c'], ['0x32ad74', 'mov', 'r1, r6'], ['0x32ad76', 'mov', 'r3, r5'], ['0x32ad78', 'mov', 'r2, r0'], ['0x32ad7a', 'mov', 'r0, r4'], ['0x32ad7c', 'bl', '#0x32ad10'], ['0x32ad80', 'str', 'r0, [r7, #4]'], ['0x32ad82', 'mov', 'r0, r4'], ['0x32ad84', 'bl', '#0x32a528'], ['0x32ad88', 'mov', 'r1, r7'], ['0x32ad8a', 'str', 'r0, [r7]'], ['0x32ad8c', 'adds', 'r0, r7, #4'], ['0x32ad8e', 'bl', '#0x32a0da']]]}
- {'site': '0x32ad96', 'target': '0x32acd4', 'contexts': [[['0x32ad76', 'mov', 'r3, r5'], ['0x32ad78', 'mov', 'r2, r0'], ['0x32ad7a', 'mov', 'r0, r4'], ['0x32ad7c', 'bl', '#0x32ad10'], ['0x32ad80', 'str', 'r0, [r7, #4]'], ['0x32ad82', 'mov', 'r0, r4'], ['0x32ad84', 'bl', '#0x32a528'], ['0x32ad88', 'mov', 'r1, r7'], ['0x32ad8a', 'str', 'r0, [r7]'], ['0x32ad8c', 'adds', 'r0, r7, #4'], ['0x32ad8e', 'bl', '#0x32a0da'], ['0x32ad92', 'cbnz', 'r0, #0x32ada6'], ['0x32ad94', 'ldr', 'r0, [r7, #4]'], ['0x32ad96', 'bl', '#0x32acd4']], [['0x32ad74', 'mov', 'r1, r6'], ['0x32ad76', 'mov', 'r3, r5'], ['0x32ad78', 'mov', 'r2, r0'], ['0x32ad7a', 'mov', 'r0, r4'], ['0x32ad7c', 'bl', '#0x32ad10'], ['0x32ad80', 'str', 'r0, [r7, #4]'], ['0x32ad82', 'mov', 'r0, r4'], ['0x32ad84', 'bl', '#0x32a528'], ['0x32ad88', 'mov', 'r1, r7'], ['0x32ad8a', 'str', 'r0, [r7]'], ['0x32ad8c', 'adds', 'r0, r7, #4'], ['0x32ad8e', 'bl', '#0x32a0da'], ['0x32ad92', 'cbnz', 'r0, #0x32ada6'], ['0x32ad94', 'ldr', 'r0, [r7, #4]'], ['0x32ad96', 'bl', '#0x32acd4']]]}
- {'site': '0x32ada0', 'target': '0x30eab2', 'contexts': [[['0x32ad80', 'str', 'r0, [r7, #4]'], ['0x32ad82', 'mov', 'r0, r4'], ['0x32ad84', 'bl', '#0x32a528'], ['0x32ad88', 'mov', 'r1, r7'], ['0x32ad8a', 'str', 'r0, [r7]'], ['0x32ad8c', 'adds', 'r0, r7, #4'], ['0x32ad8e', 'bl', '#0x32a0da'], ['0x32ad92', 'cbnz', 'r0, #0x32ada6'], ['0x32ad94', 'ldr', 'r0, [r7, #4]'], ['0x32ad96', 'bl', '#0x32acd4'], ['0x32ad9a', 'mov', 'r1, r5'], ['0x32ad9c', 'mov', 'r2, r0'], ['0x32ad9e', 'mov', 'r0, r4'], ['0x32ada0', 'bl', '#0x30eab2']], [['0x32ad7e', 'vshr.u8', 'q11, q12, #8'], ['0x32ad82', 'mov', 'r0, r4'], ['0x32ad84', 'bl', '#0x32a528'], ['0x32ad88', 'mov', 'r1, r7'], ['0x32ad8a', 'str', 'r0, [r7]'], ['0x32ad8c', 'adds', 'r0, r7, #4'], ['0x32ad8e', 'bl', '#0x32a0da'], ['0x32ad92', 'cbnz', 'r0, #0x32ada6'], ['0x32ad94', 'ldr', 'r0, [r7, #4]'], ['0x32ad96', 'bl', '#0x32acd4'], ['0x32ad9a', 'mov', 'r1, r5'], ['0x32ad9c', 'mov', 'r2, r0'], ['0x32ad9e', 'mov', 'r0, r4'], ['0x32ada0', 'bl', '#0x30eab2']]]}
- {'site': '0x32ada8', 'target': '0x32a528', 'contexts': [[['0x32ad88', 'mov', 'r1, r7'], ['0x32ad8a', 'str', 'r0, [r7]'], ['0x32ad8c', 'adds', 'r0, r7, #4'], ['0x32ad8e', 'bl', '#0x32a0da'], ['0x32ad92', 'cbnz', 'r0, #0x32ada6'], ['0x32ad94', 'ldr', 'r0, [r7, #4]'], ['0x32ad96', 'bl', '#0x32acd4'], ['0x32ad9a', 'mov', 'r1, r5'], ['0x32ad9c', 'mov', 'r2, r0'], ['0x32ad9e', 'mov', 'r0, r4'], ['0x32ada0', 'bl', '#0x30eab2'], ['0x32ada4', 'cbz', 'r0, #0x32adae'], ['0x32ada6', 'mov', 'r0, r4'], ['0x32ada8', 'bl', '#0x32a528']], []]}
- {'site': '0x32adbc', 'target': '0x32ad5e', 'contexts': [[['0x32ad9c', 'mov', 'r2, r0'], ['0x32ad9e', 'mov', 'r0, r4'], ['0x32ada0', 'bl', '#0x30eab2'], ['0x32ada4', 'cbz', 'r0, #0x32adae'], ['0x32ada6', 'mov', 'r0, r4'], ['0x32ada8', 'bl', '#0x32a528'], ['0x32adac', 'b', '#0x32adb0'], ['0x32adae', 'ldr', 'r0, [r7, #4]'], ['0x32adb0', 'add.w', 'r7, r7, #0xc'], ['0x32adb4', 'mov', 'sp, r7'], ['0x32adb6', 'pop', '{r4, r5, r6, r7, pc}'], ['0x32adb8', 'push', '{r7, lr}'], ['0x32adba', 'add', 'r7, sp, #0'], ['0x32adbc', 'bl', '#0x32ad5e']], [['0x32ad9a', 'mov', 'r1, r5'], ['0x32ad9c', 'mov', 'r2, r0'], ['0x32ad9e', 'mov', 'r0, r4'], ['0x32ada0', 'bl', '#0x30eab2'], ['0x32ada4', 'cbz', 'r0, #0x32adae'], ['0x32ada6', 'mov', 'r0, r4'], ['0x32ada8', 'bl', '#0x32a528'], ['0x32adac', 'b', '#0x32adb0'], ['0x32adae', 'ldr', 'r0, [r7, #4]'], ['0x32adb0', 'add.w', 'r7, r7, #0xc'], ['0x32adb4', 'mov', 'sp, r7'], ['0x32adb6', 'pop', '{r4, r5, r6, r7, pc}'], ['0x32adb8', 'push', '{r7, lr}'], ['0x32adba', 'add', 'r7, sp, #0'], ['0x32adbc', 'bl', '#0x32ad5e']]]}
- {'site': '0x32add8', 'target': '0x32adb8', 'contexts': [[['0x32adb8', 'push', '{r7, lr}'], ['0x32adba', 'add', 'r7, sp, #0'], ['0x32adbc', 'bl', '#0x32ad5e'], ['0x32adc0', 'pop', '{r7, pc}'], ['0x32adc2', 'movs', 'r0, r0'], ['0x32adc4', 'push', '{r4, r7, lr}'], ['0x32adc6', 'sub', 'sp, #0x14'], ['0x32adc8', 'ldr', 'r4, [pc, #0x4c]'], ['0x32adca', 'add', 'r7, sp, #0'], ['0x32adcc', 'add.w', 'r1, r7, #0x10'], ['0x32add0', 'str', 'r0, [r1, #-0xc]!'], ['0x32add4', 'ldr', 'r0, [r4]'], ['0x32add6', 'adds', 'r0, #0x18'], ['0x32add8', 'bl', '#0x32adb8']], [['0x32adb6', 'pop', '{r4, r5, r6, r7, pc}'], ['0x32adb8', 'push', '{r7, lr}'], ['0x32adba', 'add', 'r7, sp, #0'], ['0x32adbc', 'bl', '#0x32ad5e'], ['0x32adc0', 'pop', '{r7, pc}'], ['0x32adc2', 'movs', 'r0, r0'], ['0x32adc4', 'push', '{r4, r7, lr}'], ['0x32adc6', 'sub', 'sp, #0x14'], ['0x32adc8', 'ldr', 'r4, [pc, #0x4c]'], ['0x32adca', 'add', 'r7, sp, #0'], ['0x32adcc', 'add.w', 'r1, r7, #0x10'], ['0x32add0', 'str', 'r0, [r1, #-0xc]!'], ['0x32add4', 'ldr', 'r0, [r4]'], ['0x32add6', 'adds', 'r0, #0x18'], ['0x32add8', 'bl', '#0x32adb8']]]}
- {'site': '0x32ade2', 'target': '0x32a540', 'contexts': [[['0x32adc2', 'movs', 'r0, r0'], ['0x32adc4', 'push', '{r4, r7, lr}'], ['0x32adc6', 'sub', 'sp, #0x14'], ['0x32adc8', 'ldr', 'r4, [pc, #0x4c]'], ['0x32adca', 'add', 'r7, sp, #0'], ['0x32adcc', 'add.w', 'r1, r7, #0x10'], ['0x32add0', 'str', 'r0, [r1, #-0xc]!'], ['0x32add4', 'ldr', 'r0, [r4]'], ['0x32add6', 'adds', 'r0, #0x18'], ['0x32add8', 'bl', '#0x32adb8'], ['0x32addc', 'str', 'r0, [r7, #0xc]'], ['0x32adde', 'ldr', 'r0, [r4]'], ['0x32ade0', 'adds', 'r0, #0x18'], ['0x32ade2', 'bl', '#0x32a540']], [['0x32adc0', 'pop', '{r7, pc}'], ['0x32adc2', 'movs', 'r0, r0'], ['0x32adc4', 'push', '{r4, r7, lr}'], ['0x32adc6', 'sub', 'sp, #0x14'], ['0x32adc8', 'ldr', 'r4, [pc, #0x4c]'], ['0x32adca', 'add', 'r7, sp, #0'], ['0x32adcc', 'add.w', 'r1, r7, #0x10'], ['0x32add0', 'str', 'r0, [r1, #-0xc]!'], ['0x32add4', 'ldr', 'r0, [r4]'], ['0x32add6', 'adds', 'r0, #0x18'], ['0x32add8', 'bl', '#0x32adb8'], ['0x32addc', 'str', 'r0, [r7, #0xc]'], ['0x32adde', 'ldr', 'r0, [r4]'], ['0x32ade0', 'adds', 'r0, #0x18'], ['0x32ade2', 'bl', '#0x32a540']]]}
- {'site': '0x32adf0', 'target': '0x32a066', 'contexts': [[['0x32add0', 'str', 'r0, [r1, #-0xc]!'], ['0x32add4', 'ldr', 'r0, [r4]'], ['0x32add6', 'adds', 'r0, #0x18'], ['0x32add8', 'bl', '#0x32adb8'], ['0x32addc', 'str', 'r0, [r7, #0xc]'], ['0x32adde', 'ldr', 'r0, [r4]'], ['0x32ade0', 'adds', 'r0, #0x18'], ['0x32ade2', 'bl', '#0x32a540'], ['0x32ade6', 'add.w', 'r1, r7, #8'], ['0x32adea', 'str', 'r0, [r7, #8]'], ['0x32adec', 'add.w', 'r0, r7, #0xc'], ['0x32adf0', 'bl', '#0x32a066']], [['0x32adce', 'lsls', 'r0, r2, #4'], ['0x32add0', 'str', 'r0, [r1, #-0xc]!'], ['0x32add4', 'ldr', 'r0, [r4]'], ['0x32add6', 'adds', 'r0, #0x18'], ['0x32add8', 'bl', '#0x32adb8'], ['0x32addc', 'str', 'r0, [r7, #0xc]'], ['0x32adde', 'ldr', 'r0, [r4]'], ['0x32ade0', 'adds', 'r0, #0x18'], ['0x32ade2', 'bl', '#0x32a540'], ['0x32ade6', 'add.w', 'r1, r7, #8'], ['0x32adea', 'str', 'r0, [r7, #8]'], ['0x32adec', 'add.w', 'r0, r7, #0xc'], ['0x32adf0', 'bl', '#0x32a066']]]}
- {'site': '0x32adfc', 'target': '0x32a076', 'contexts': [[['0x32addc', 'str', 'r0, [r7, #0xc]'], ['0x32adde', 'ldr', 'r0, [r4]'], ['0x32ade0', 'adds', 'r0, #0x18'], ['0x32ade2', 'bl', '#0x32a540'], ['0x32ade6', 'add.w', 'r1, r7, #8'], ['0x32adea', 'str', 'r0, [r7, #8]'], ['0x32adec', 'add.w', 'r0, r7, #0xc'], ['0x32adf0', 'bl', '#0x32a066'], ['0x32adf4', 'mov', 'r4, r0'], ['0x32adf6', 'cbz', 'r0, #0x32ae04'], ['0x32adf8', 'add.w', 'r0, r7, #0xc'], ['0x32adfc', 'bl', '#0x32a076']], [['0x32adda', 'vshr.u64', 'q11, q12, #0x12'], ['0x32adde', 'ldr', 'r0, [r4]'], ['0x32ade0', 'adds', 'r0, #0x18'], ['0x32ade2', 'bl', '#0x32a540'], ['0x32ade6', 'add.w', 'r1, r7, #8'], ['0x32adea', 'str', 'r0, [r7, #8]'], ['0x32adec', 'add.w', 'r0, r7, #0xc'], ['0x32adf0', 'bl', '#0x32a066'], ['0x32adf4', 'mov', 'r4, r0'], ['0x32adf6', 'cbz', 'r0, #0x32ae04'], ['0x32adf8', 'add.w', 'r0, r7, #0xc'], ['0x32adfc', 'bl', '#0x32a076']]]}
- {'site': '0x32ae08', 'target': '0x329d7e', 'contexts': [[['0x32ade8', 'lsls', 'r0, r1, #4'], ['0x32adea', 'str', 'r0, [r7, #8]'], ['0x32adec', 'add.w', 'r0, r7, #0xc'], ['0x32adf0', 'bl', '#0x32a066'], ['0x32adf4', 'mov', 'r4, r0'], ['0x32adf6', 'cbz', 'r0, #0x32ae04'], ['0x32adf8', 'add.w', 'r0, r7, #0xc'], ['0x32adfc', 'bl', '#0x32a076'], ['0x32ae00', 'ldr', 'r0, [r0, #4]'], ['0x32ae02', 'b', '#0x32ae0e'], ['0x32ae04', 'movs', 'r0, #0x20'], ['0x32ae06', 'ldr', 'r1, [r7, #4]'], ['0x32ae08', 'bl', '#0x329d7e']], [['0x32ade6', 'add.w', 'r1, r7, #8'], ['0x32adea', 'str', 'r0, [r7, #8]'], ['0x32adec', 'add.w', 'r0, r7, #0xc'], ['0x32adf0', 'bl', '#0x32a066'], ['0x32adf4', 'mov', 'r4, r0'], ['0x32adf6', 'cbz', 'r0, #0x32ae04'], ['0x32adf8', 'add.w', 'r0, r7, #0xc'], ['0x32adfc', 'bl', '#0x32a076'], ['0x32ae00', 'ldr', 'r0, [r0, #4]'], ['0x32ae02', 'b', '#0x32ae0e'], ['0x32ae04', 'movs', 'r0, #0x20'], ['0x32ae06', 'ldr', 'r1, [r7, #4]'], ['0x32ae08', 'bl', '#0x329d7e']]]}
- {'site': '0x32ae20', 'target': '0x32adc4', 'contexts': [[['0x32ae00', 'ldr', 'r0, [r0, #4]'], ['0x32ae02', 'b', '#0x32ae0e'], ['0x32ae04', 'movs', 'r0, #0x20'], ['0x32ae06', 'ldr', 'r1, [r7, #4]'], ['0x32ae08', 'bl', '#0x329d7e'], ['0x32ae0c', 'mov', 'r0, r4'], ['0x32ae0e', 'add.w', 'r7, r7, #0x14'], ['0x32ae12', 'mov', 'sp, r7'], ['0x32ae14', 'pop', '{r4, r7, pc}'], ['0x32ae16', 'nop', ''], ['0x32ae18', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32ae1a', 'lsls', 'r7, r6, #3'], ['0x32ae1c', 'push', '{r7, lr}'], ['0x32ae1e', 'add', 'r7, sp, #0'], ['0x32ae20', 'bl', '#0x32adc4']], []]}
- {'site': '0x32b140', 'target': '0x32a076', 'contexts': [[['0x32b120', 'movs', 'r1, #0xa'], ['0x32b122', 'movs', 'r2, #0'], ['0x32b124', 'ldr', 'r3, [pc, #0x1f4]'], ['0x32b126', 'str', 'r0, [sp]'], ['0x32b128', 'movs', 'r0, #1'], ['0x32b12a', 'blx', '#0xdfea8'], ['0x32b12e', 'movs', 'r0, #1'], ['0x32b130', 'movs', 'r1, #0xa'], ['0x32b132', 'movs', 'r2, #0'], ['0x32b134', 'ldr', 'r3, [pc, #0x1e8]'], ['0x32b136', 'blx', '#0xdfea8'], ['0x32b13a', 'b', '#0x32b154'], ['0x32b13c', 'add.w', 'r0, r7, #0x18'], ['0x32b140', 'bl', '#0x32a076']], [['0x32b11e', 'strb.w', 'r2, [fp, #0x10a]'], ['0x32b122', 'movs', 'r2, #0'], ['0x32b124', 'ldr', 'r3, [pc, #0x1f4]'], ['0x32b126', 'str', 'r0, [sp]'], ['0x32b128', 'movs', 'r0, #1'], ['0x32b12a', 'blx', '#0xdfea8'], ['0x32b12e', 'movs', 'r0, #1'], ['0x32b130', 'movs', 'r1, #0xa'], ['0x32b132', 'movs', 'r2, #0'], ['0x32b134', 'ldr', 'r3, [pc, #0x1e8]'], ['0x32b136', 'blx', '#0xdfea8'], ['0x32b13a', 'b', '#0x32b154'], ['0x32b13c', 'add.w', 'r0, r7, #0x18'], ['0x32b140', 'bl', '#0x32a076']]]}
- {'site': '0x32b158', 'target': '0x32a540', 'contexts': [[['0x32b138', 'cdp', 'p0, #0xb, c14, c8, c11, #0'], ['0x32b13c', 'add.w', 'r0, r7, #0x18'], ['0x32b140', 'bl', '#0x32a076'], ['0x32b144', 'ldr', 'r0, [r0, #4]'], ['0x32b146', 'bl', '#0x2ea3d4'], ['0x32b14a', 'add.w', 'r0, r7, #0x18'], ['0x32b14e', 'movs', 'r1, #0'], ['0x32b150', 'bl', '#0x32a080'], ['0x32b154', 'ldr', 'r0, [r5]'], ['0x32b156', 'adds', 'r0, #0x18'], ['0x32b158', 'bl', '#0x32a540']], [['0x32b136', 'blx', '#0xdfea8'], ['0x32b13a', 'b', '#0x32b154'], ['0x32b13c', 'add.w', 'r0, r7, #0x18'], ['0x32b140', 'bl', '#0x32a076'], ['0x32b144', 'ldr', 'r0, [r0, #4]'], ['0x32b146', 'bl', '#0x2ea3d4'], ['0x32b14a', 'add.w', 'r0, r7, #0x18'], ['0x32b14e', 'movs', 'r1, #0'], ['0x32b150', 'bl', '#0x32a080'], ['0x32b154', 'ldr', 'r0, [r5]'], ['0x32b156', 'adds', 'r0, #0x18'], ['0x32b158', 'bl', '#0x32a540']]]}
- {'site': '0x32b166', 'target': '0x32a066', 'contexts': [[['0x32b146', 'bl', '#0x2ea3d4'], ['0x32b14a', 'add.w', 'r0, r7, #0x18'], ['0x32b14e', 'movs', 'r1, #0'], ['0x32b150', 'bl', '#0x32a080'], ['0x32b154', 'ldr', 'r0, [r5]'], ['0x32b156', 'adds', 'r0, #0x18'], ['0x32b158', 'bl', '#0x32a540'], ['0x32b15c', 'add.w', 'r1, r7, #0x10'], ['0x32b160', 'str', 'r0, [r7, #0x10]'], ['0x32b162', 'add.w', 'r0, r7, #0x18'], ['0x32b166', 'bl', '#0x32a066']], [['0x32b144', 'ldr', 'r0, [r0, #4]'], ['0x32b146', 'bl', '#0x2ea3d4'], ['0x32b14a', 'add.w', 'r0, r7, #0x18'], ['0x32b14e', 'movs', 'r1, #0'], ['0x32b150', 'bl', '#0x32a080'], ['0x32b154', 'ldr', 'r0, [r5]'], ['0x32b156', 'adds', 'r0, #0x18'], ['0x32b158', 'bl', '#0x32a540'], ['0x32b15c', 'add.w', 'r1, r7, #0x10'], ['0x32b160', 'str', 'r0, [r7, #0x10]'], ['0x32b162', 'add.w', 'r0, r7, #0x18'], ['0x32b166', 'bl', '#0x32a066']]]}
- {'site': '0x32b912', 'target': '0x32b8f4', 'contexts': [[['0x32b8f2', 'ittt', 'al'], ['0x32b8f4', 'push', '{r7, lr}'], ['0x32b8f6', 'add', 'r7, sp, #0'], ['0x32b8f8', 'pop.w', '{r7, lr}'], ['0x32b8fc', 'b.w', '#0x32b8e6'], ['0x32b900', 'push', '{r3, r4, r7, lr}'], ['0x32b902', 'mov', 'r4, r0'], ['0x32b904', 'add', 'r7, sp, #0'], ['0x32b906', 'mov', 'r0, r1'], ['0x32b908', 'adds', 'r1, r4, #4'], ['0x32b90a', 'blx', '#0xe0550'], ['0x32b90e', 'mov', 'r1, r0'], ['0x32b910', 'mov', 'r0, r4'], ['0x32b912', 'bl', '#0x32b8f4']], [['0x32b8f0', 'b.w', '#0x32b8d8'], ['0x32b8f4', 'push', '{r7, lr}'], ['0x32b8f6', 'add', 'r7, sp, #0'], ['0x32b8f8', 'pop.w', '{r7, lr}'], ['0x32b8fc', 'b.w', '#0x32b8e6'], ['0x32b900', 'push', '{r3, r4, r7, lr}'], ['0x32b902', 'mov', 'r4, r0'], ['0x32b904', 'add', 'r7, sp, #0'], ['0x32b906', 'mov', 'r0, r1'], ['0x32b908', 'adds', 'r1, r4, #4'], ['0x32b90a', 'blx', '#0xe0550'], ['0x32b90e', 'mov', 'r1, r0'], ['0x32b910', 'mov', 'r0, r4'], ['0x32b912', 'bl', '#0x32b8f4']]]}
- {'site': '0x32b940', 'target': '0x32adb8', 'contexts': [[['0x32b920', 'add', 'r7, sp, #0'], ['0x32b922', 'pop.w', '{r7, lr}'], ['0x32b926', 'b.w', '#0x32b900'], ['0x32b92a', 'movs', 'r0, r0'], ['0x32b92c', 'push', '{r4, r5, r7, lr}'], ['0x32b92e', 'sub', 'sp, #0x10'], ['0x32b930', 'ldr', 'r4, [pc, #0x68]'], ['0x32b932', 'add', 'r7, sp, #0'], ['0x32b934', 'add.w', 'r1, r7, #0x10'], ['0x32b938', 'str', 'r0, [r1, #-0xc]!'], ['0x32b93c', 'ldr', 'r0, [r4]'], ['0x32b93e', 'adds', 'r0, #0x18'], ['0x32b940', 'bl', '#0x32adb8']], [['0x32b91e', 'push', '{r7, lr}'], ['0x32b920', 'add', 'r7, sp, #0'], ['0x32b922', 'pop.w', '{r7, lr}'], ['0x32b926', 'b.w', '#0x32b900'], ['0x32b92a', 'movs', 'r0, r0'], ['0x32b92c', 'push', '{r4, r5, r7, lr}'], ['0x32b92e', 'sub', 'sp, #0x10'], ['0x32b930', 'ldr', 'r4, [pc, #0x68]'], ['0x32b932', 'add', 'r7, sp, #0'], ['0x32b934', 'add.w', 'r1, r7, #0x10'], ['0x32b938', 'str', 'r0, [r1, #-0xc]!'], ['0x32b93c', 'ldr', 'r0, [r4]'], ['0x32b93e', 'adds', 'r0, #0x18'], ['0x32b940', 'bl', '#0x32adb8']]]}
- {'site': '0x32b94a', 'target': '0x32a540', 'contexts': [[['0x32b92a', 'movs', 'r0, r0'], ['0x32b92c', 'push', '{r4, r5, r7, lr}'], ['0x32b92e', 'sub', 'sp, #0x10'], ['0x32b930', 'ldr', 'r4, [pc, #0x68]'], ['0x32b932', 'add', 'r7, sp, #0'], ['0x32b934', 'add.w', 'r1, r7, #0x10'], ['0x32b938', 'str', 'r0, [r1, #-0xc]!'], ['0x32b93c', 'ldr', 'r0, [r4]'], ['0x32b93e', 'adds', 'r0, #0x18'], ['0x32b940', 'bl', '#0x32adb8'], ['0x32b944', 'str', 'r0, [r7, #0xc]'], ['0x32b946', 'ldr', 'r0, [r4]'], ['0x32b948', 'adds', 'r0, #0x18'], ['0x32b94a', 'bl', '#0x32a540']], [['0x32b928', 'itete', 'al'], ['0x32b92a', 'movs', 'r0, r0'], ['0x32b92c', 'push', '{r4, r5, r7, lr}'], ['0x32b92e', 'sub', 'sp, #0x10'], ['0x32b930', 'ldr', 'r4, [pc, #0x68]'], ['0x32b932', 'add', 'r7, sp, #0'], ['0x32b934', 'add.w', 'r1, r7, #0x10'], ['0x32b938', 'str', 'r0, [r1, #-0xc]!'], ['0x32b93c', 'ldr', 'r0, [r4]'], ['0x32b93e', 'adds', 'r0, #0x18'], ['0x32b940', 'bl', '#0x32adb8'], ['0x32b944', 'str', 'r0, [r7, #0xc]'], ['0x32b946', 'ldr', 'r0, [r4]'], ['0x32b948', 'adds', 'r0, #0x18'], ['0x32b94a', 'bl', '#0x32a540']]]}
- {'site': '0x32b958', 'target': '0x32a066', 'contexts': [[['0x32b938', 'str', 'r0, [r1, #-0xc]!'], ['0x32b93c', 'ldr', 'r0, [r4]'], ['0x32b93e', 'adds', 'r0, #0x18'], ['0x32b940', 'bl', '#0x32adb8'], ['0x32b944', 'str', 'r0, [r7, #0xc]'], ['0x32b946', 'ldr', 'r0, [r4]'], ['0x32b948', 'adds', 'r0, #0x18'], ['0x32b94a', 'bl', '#0x32a540'], ['0x32b94e', 'add.w', 'r1, r7, #8'], ['0x32b952', 'str', 'r0, [r7, #8]'], ['0x32b954', 'add.w', 'r0, r7, #0xc'], ['0x32b958', 'bl', '#0x32a066']], [['0x32b936', 'lsls', 'r0, r2, #4'], ['0x32b938', 'str', 'r0, [r1, #-0xc]!'], ['0x32b93c', 'ldr', 'r0, [r4]'], ['0x32b93e', 'adds', 'r0, #0x18'], ['0x32b940', 'bl', '#0x32adb8'], ['0x32b944', 'str', 'r0, [r7, #0xc]'], ['0x32b946', 'ldr', 'r0, [r4]'], ['0x32b948', 'adds', 'r0, #0x18'], ['0x32b94a', 'bl', '#0x32a540'], ['0x32b94e', 'add.w', 'r1, r7, #8'], ['0x32b952', 'str', 'r0, [r7, #8]'], ['0x32b954', 'add.w', 'r0, r7, #0xc'], ['0x32b958', 'bl', '#0x32a066']]]}
- {'site': '0x32b962', 'target': '0x32a076', 'contexts': [[], [['0x32b940', 'bl', '#0x32adb8'], ['0x32b944', 'str', 'r0, [r7, #0xc]'], ['0x32b946', 'ldr', 'r0, [r4]'], ['0x32b948', 'adds', 'r0, #0x18'], ['0x32b94a', 'bl', '#0x32a540'], ['0x32b94e', 'add.w', 'r1, r7, #8'], ['0x32b952', 'str', 'r0, [r7, #8]'], ['0x32b954', 'add.w', 'r0, r7, #0xc'], ['0x32b958', 'bl', '#0x32a066'], ['0x32b95c', 'cbz', 'r0, #0x32b98e'], ['0x32b95e', 'add.w', 'r0, r7, #0xc'], ['0x32b962', 'bl', '#0x32a076']]]}
- {'site': '0x32b990', 'target': '0x329ce8', 'contexts': [[['0x32b970', 'mov', 'r0, r5'], ['0x32b972', 'bl', '#0x3054d8'], ['0x32b976', 'cbnz', 'r0, #0x32b994'], ['0x32b978', 'cbz', 'r5, #0x32b982'], ['0x32b97a', 'ldr', 'r3, [r5]'], ['0x32b97c', 'mov', 'r0, r5'], ['0x32b97e', 'ldr', 'r3, [r3, #4]'], ['0x32b980', 'blx', 'r3'], ['0x32b982', 'ldr', 'r0, [r4]'], ['0x32b984', 'ldr', 'r1, [r7, #0xc]'], ['0x32b986', 'adds', 'r0, #0x18'], ['0x32b988', 'bl', '#0x32b91e'], ['0x32b98c', 'b', '#0x32b994'], ['0x32b98e', 'movs', 'r0, #0x1e'], ['0x32b990', 'bl', '#0x329ce8']], [['0x32b96e', 'cbnz', 'r0, #0x32b994'], ['0x32b970', 'mov', 'r0, r5'], ['0x32b972', 'bl', '#0x3054d8'], ['0x32b976', 'cbnz', 'r0, #0x32b994'], ['0x32b978', 'cbz', 'r5, #0x32b982'], ['0x32b97a', 'ldr', 'r3, [r5]'], ['0x32b97c', 'mov', 'r0, r5'], ['0x32b97e', 'ldr', 'r3, [r3, #4]'], ['0x32b980', 'blx', 'r3'], ['0x32b982', 'ldr', 'r0, [r4]'], ['0x32b984', 'ldr', 'r1, [r7, #0xc]'], ['0x32b986', 'adds', 'r0, #0x18'], ['0x32b988', 'bl', '#0x32b91e'], ['0x32b98c', 'b', '#0x32b994'], ['0x32b98e', 'movs', 'r0, #0x1e'], ['0x32b990', 'bl', '#0x329ce8']]]}
- {'site': '0x32b9ac', 'target': '0x32a414', 'contexts': [[['0x32b98c', 'b', '#0x32b994'], ['0x32b98e', 'movs', 'r0, #0x1e'], ['0x32b990', 'bl', '#0x329ce8'], ['0x32b994', 'add.w', 'r7, r7, #0x10'], ['0x32b998', 'mov', 'sp, r7'], ['0x32b99a', 'pop', '{r4, r5, r7, pc}'], ['0x32b99c', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32b99e', 'lsls', 'r7, r6, #3'], ['0x32b9a0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9a2', 'mov', 'r5, r0'], ['0x32b9a4', 'add', 'r7, sp, #0'], ['0x32b9a6', 'mov', 'r4, r1'], ['0x32b9a8', 'b', '#0x32b9ca'], ['0x32b9aa', 'mov', 'r0, r4'], ['0x32b9ac', 'bl', '#0x32a414']], [['0x32b98a', 'vaddl.u8', 'q15, d9, d2'], ['0x32b98e', 'movs', 'r0, #0x1e'], ['0x32b990', 'bl', '#0x329ce8'], ['0x32b994', 'add.w', 'r7, r7, #0x10'], ['0x32b998', 'mov', 'sp, r7'], ['0x32b99a', 'pop', '{r4, r5, r7, pc}'], ['0x32b99c', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32b99e', 'lsls', 'r7, r6, #3'], ['0x32b9a0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9a2', 'mov', 'r5, r0'], ['0x32b9a4', 'add', 'r7, sp, #0'], ['0x32b9a6', 'mov', 'r4, r1'], ['0x32b9a8', 'b', '#0x32b9ca'], ['0x32b9aa', 'mov', 'r0, r4'], ['0x32b9ac', 'bl', '#0x32a414']]]}
- {'site': '0x32b9b4', 'target': '0x32b9a0', 'contexts': [[['0x32b994', 'add.w', 'r7, r7, #0x10'], ['0x32b998', 'mov', 'sp, r7'], ['0x32b99a', 'pop', '{r4, r5, r7, pc}'], ['0x32b99c', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32b99e', 'lsls', 'r7, r6, #3'], ['0x32b9a0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9a2', 'mov', 'r5, r0'], ['0x32b9a4', 'add', 'r7, sp, #0'], ['0x32b9a6', 'mov', 'r4, r1'], ['0x32b9a8', 'b', '#0x32b9ca'], ['0x32b9aa', 'mov', 'r0, r4'], ['0x32b9ac', 'bl', '#0x32a414'], ['0x32b9b0', 'mov', 'r1, r0'], ['0x32b9b2', 'mov', 'r0, r5'], ['0x32b9b4', 'bl', '#0x32b9a0']], [['0x32b992', 'vld2.8', '{d15[0], d16[0]}, [sl], r7'], ['0x32b996', 'lsls', 'r0, r2, #0x1c'], ['0x32b998', 'mov', 'sp, r7'], ['0x32b99a', 'pop', '{r4, r5, r7, pc}'], ['0x32b99c', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32b99e', 'lsls', 'r7, r6, #3'], ['0x32b9a0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9a2', 'mov', 'r5, r0'], ['0x32b9a4', 'add', 'r7, sp, #0'], ['0x32b9a6', 'mov', 'r4, r1'], ['0x32b9a8', 'b', '#0x32b9ca'], ['0x32b9aa', 'mov', 'r0, r4'], ['0x32b9ac', 'bl', '#0x32a414'], ['0x32b9b0', 'mov', 'r1, r0'], ['0x32b9b2', 'mov', 'r0, r5'], ['0x32b9b4', 'bl', '#0x32b9a0']]]}
- {'site': '0x32b9ba', 'target': '0x32a41c', 'contexts': [[['0x32b99a', 'pop', '{r4, r5, r7, pc}'], ['0x32b99c', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32b99e', 'lsls', 'r7, r6, #3'], ['0x32b9a0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9a2', 'mov', 'r5, r0'], ['0x32b9a4', 'add', 'r7, sp, #0'], ['0x32b9a6', 'mov', 'r4, r1'], ['0x32b9a8', 'b', '#0x32b9ca'], ['0x32b9aa', 'mov', 'r0, r4'], ['0x32b9ac', 'bl', '#0x32a414'], ['0x32b9b0', 'mov', 'r1, r0'], ['0x32b9b2', 'mov', 'r0, r5'], ['0x32b9b4', 'bl', '#0x32b9a0'], ['0x32b9b8', 'mov', 'r0, r4'], ['0x32b9ba', 'bl', '#0x32a41c']], [['0x32b998', 'mov', 'sp, r7'], ['0x32b99a', 'pop', '{r4, r5, r7, pc}'], ['0x32b99c', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32b99e', 'lsls', 'r7, r6, #3'], ['0x32b9a0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9a2', 'mov', 'r5, r0'], ['0x32b9a4', 'add', 'r7, sp, #0'], ['0x32b9a6', 'mov', 'r4, r1'], ['0x32b9a8', 'b', '#0x32b9ca'], ['0x32b9aa', 'mov', 'r0, r4'], ['0x32b9ac', 'bl', '#0x32a414'], ['0x32b9b0', 'mov', 'r1, r0'], ['0x32b9b2', 'mov', 'r0, r5'], ['0x32b9b4', 'bl', '#0x32b9a0'], ['0x32b9b8', 'mov', 'r0, r4'], ['0x32b9ba', 'bl', '#0x32a41c']]]}
- {'site': '0x32b9c4', 'target': '0x32b8f4', 'contexts': [[['0x32b9a4', 'add', 'r7, sp, #0'], ['0x32b9a6', 'mov', 'r4, r1'], ['0x32b9a8', 'b', '#0x32b9ca'], ['0x32b9aa', 'mov', 'r0, r4'], ['0x32b9ac', 'bl', '#0x32a414'], ['0x32b9b0', 'mov', 'r1, r0'], ['0x32b9b2', 'mov', 'r0, r5'], ['0x32b9b4', 'bl', '#0x32b9a0'], ['0x32b9b8', 'mov', 'r0, r4'], ['0x32b9ba', 'bl', '#0x32a41c'], ['0x32b9be', 'mov', 'r1, r4'], ['0x32b9c0', 'mov', 'r6, r0'], ['0x32b9c2', 'mov', 'r0, r5'], ['0x32b9c4', 'bl', '#0x32b8f4']], [['0x32b9a2', 'mov', 'r5, r0'], ['0x32b9a4', 'add', 'r7, sp, #0'], ['0x32b9a6', 'mov', 'r4, r1'], ['0x32b9a8', 'b', '#0x32b9ca'], ['0x32b9aa', 'mov', 'r0, r4'], ['0x32b9ac', 'bl', '#0x32a414'], ['0x32b9b0', 'mov', 'r1, r0'], ['0x32b9b2', 'mov', 'r0, r5'], ['0x32b9b4', 'bl', '#0x32b9a0'], ['0x32b9b8', 'mov', 'r0, r4'], ['0x32b9ba', 'bl', '#0x32a41c'], ['0x32b9be', 'mov', 'r1, r4'], ['0x32b9c0', 'mov', 'r6, r0'], ['0x32b9c2', 'mov', 'r0, r5'], ['0x32b9c4', 'bl', '#0x32b8f4']]]}
- {'site': '0x32b9d6', 'target': '0x32a1f0', 'contexts': [[['0x32b9b6', 'vpadal.s16', 'd20, d16'], ['0x32b9ba', 'bl', '#0x32a41c'], ['0x32b9be', 'mov', 'r1, r4'], ['0x32b9c0', 'mov', 'r6, r0'], ['0x32b9c2', 'mov', 'r0, r5'], ['0x32b9c4', 'bl', '#0x32b8f4'], ['0x32b9c8', 'mov', 'r4, r6'], ['0x32b9ca', 'cmp', 'r4, #0'], ['0x32b9cc', 'bne', '#0x32b9aa'], ['0x32b9ce', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32b9d0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9d2', 'add', 'r7, sp, #0'], ['0x32b9d4', 'mov', 'r4, r0'], ['0x32b9d6', 'bl', '#0x32a1f0']], [['0x32b9b4', 'bl', '#0x32b9a0'], ['0x32b9b8', 'mov', 'r0, r4'], ['0x32b9ba', 'bl', '#0x32a41c'], ['0x32b9be', 'mov', 'r1, r4'], ['0x32b9c0', 'mov', 'r6, r0'], ['0x32b9c2', 'mov', 'r0, r5'], ['0x32b9c4', 'bl', '#0x32b8f4'], ['0x32b9c8', 'mov', 'r4, r6'], ['0x32b9ca', 'cmp', 'r4, #0'], ['0x32b9cc', 'bne', '#0x32b9aa'], ['0x32b9ce', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32b9d0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9d2', 'add', 'r7, sp, #0'], ['0x32b9d4', 'mov', 'r4, r0'], ['0x32b9d6', 'bl', '#0x32a1f0']]]}
- {'site': '0x32b9de', 'target': '0x32b9a0', 'contexts': [[['0x32b9be', 'mov', 'r1, r4'], ['0x32b9c0', 'mov', 'r6, r0'], ['0x32b9c2', 'mov', 'r0, r5'], ['0x32b9c4', 'bl', '#0x32b8f4'], ['0x32b9c8', 'mov', 'r4, r6'], ['0x32b9ca', 'cmp', 'r4, #0'], ['0x32b9cc', 'bne', '#0x32b9aa'], ['0x32b9ce', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32b9d0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9d2', 'add', 'r7, sp, #0'], ['0x32b9d4', 'mov', 'r4, r0'], ['0x32b9d6', 'bl', '#0x32a1f0'], ['0x32b9da', 'mov', 'r1, r0'], ['0x32b9dc', 'mov', 'r0, r4'], ['0x32b9de', 'bl', '#0x32b9a0']], [['0x32b9bc', 'stc2', 'p6, c4, [pc, #-0x84]!'], ['0x32b9c0', 'mov', 'r6, r0'], ['0x32b9c2', 'mov', 'r0, r5'], ['0x32b9c4', 'bl', '#0x32b8f4'], ['0x32b9c8', 'mov', 'r4, r6'], ['0x32b9ca', 'cmp', 'r4, #0'], ['0x32b9cc', 'bne', '#0x32b9aa'], ['0x32b9ce', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32b9d0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9d2', 'add', 'r7, sp, #0'], ['0x32b9d4', 'mov', 'r4, r0'], ['0x32b9d6', 'bl', '#0x32a1f0'], ['0x32b9da', 'mov', 'r1, r0'], ['0x32b9dc', 'mov', 'r0, r4'], ['0x32b9de', 'bl', '#0x32b9a0']]]}
- {'site': '0x32b9e4', 'target': '0x32a4a4', 'contexts': [[['0x32b9c4', 'bl', '#0x32b8f4'], ['0x32b9c8', 'mov', 'r4, r6'], ['0x32b9ca', 'cmp', 'r4, #0'], ['0x32b9cc', 'bne', '#0x32b9aa'], ['0x32b9ce', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32b9d0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9d2', 'add', 'r7, sp, #0'], ['0x32b9d4', 'mov', 'r4, r0'], ['0x32b9d6', 'bl', '#0x32a1f0'], ['0x32b9da', 'mov', 'r1, r0'], ['0x32b9dc', 'mov', 'r0, r4'], ['0x32b9de', 'bl', '#0x32b9a0'], ['0x32b9e2', 'mov', 'r0, r4'], ['0x32b9e4', 'bl', '#0x32a4a4']], [['0x32b9c2', 'mov', 'r0, r5'], ['0x32b9c4', 'bl', '#0x32b8f4'], ['0x32b9c8', 'mov', 'r4, r6'], ['0x32b9ca', 'cmp', 'r4, #0'], ['0x32b9cc', 'bne', '#0x32b9aa'], ['0x32b9ce', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32b9d0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9d2', 'add', 'r7, sp, #0'], ['0x32b9d4', 'mov', 'r4, r0'], ['0x32b9d6', 'bl', '#0x32a1f0'], ['0x32b9da', 'mov', 'r1, r0'], ['0x32b9dc', 'mov', 'r0, r4'], ['0x32b9de', 'bl', '#0x32b9a0'], ['0x32b9e2', 'mov', 'r0, r4'], ['0x32b9e4', 'bl', '#0x32a4a4']]]}
- {'site': '0x32b9ec', 'target': '0x32a49c', 'contexts': [[['0x32b9cc', 'bne', '#0x32b9aa'], ['0x32b9ce', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32b9d0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9d2', 'add', 'r7, sp, #0'], ['0x32b9d4', 'mov', 'r4, r0'], ['0x32b9d6', 'bl', '#0x32a1f0'], ['0x32b9da', 'mov', 'r1, r0'], ['0x32b9dc', 'mov', 'r0, r4'], ['0x32b9de', 'bl', '#0x32b9a0'], ['0x32b9e2', 'mov', 'r0, r4'], ['0x32b9e4', 'bl', '#0x32a4a4'], ['0x32b9e8', 'mov', 'r5, r0'], ['0x32b9ea', 'mov', 'r0, r4'], ['0x32b9ec', 'bl', '#0x32a49c']], [['0x32b9ca', 'cmp', 'r4, #0'], ['0x32b9cc', 'bne', '#0x32b9aa'], ['0x32b9ce', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32b9d0', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32b9d2', 'add', 'r7, sp, #0'], ['0x32b9d4', 'mov', 'r4, r0'], ['0x32b9d6', 'bl', '#0x32a1f0'], ['0x32b9da', 'mov', 'r1, r0'], ['0x32b9dc', 'mov', 'r0, r4'], ['0x32b9de', 'bl', '#0x32b9a0'], ['0x32b9e2', 'mov', 'r0, r4'], ['0x32b9e4', 'bl', '#0x32a4a4'], ['0x32b9e8', 'mov', 'r5, r0'], ['0x32b9ea', 'mov', 'r0, r4'], ['0x32b9ec', 'bl', '#0x32a49c']]]}
- {'site': '0x32b9f8', 'target': '0x32a4ac', 'contexts': [[], [['0x32b9d6', 'bl', '#0x32a1f0'], ['0x32b9da', 'mov', 'r1, r0'], ['0x32b9dc', 'mov', 'r0, r4'], ['0x32b9de', 'bl', '#0x32b9a0'], ['0x32b9e2', 'mov', 'r0, r4'], ['0x32b9e4', 'bl', '#0x32a4a4'], ['0x32b9e8', 'mov', 'r5, r0'], ['0x32b9ea', 'mov', 'r0, r4'], ['0x32b9ec', 'bl', '#0x32a49c'], ['0x32b9f0', 'str', 'r0, [r5]'], ['0x32b9f2', 'mov', 'r6, r0'], ['0x32b9f4', 'mov', 'r0, r4'], ['0x32b9f6', 'movs', 'r5, #0'], ['0x32b9f8', 'bl', '#0x32a4ac']]]}
- {'site': '0x32ba00', 'target': '0x32a4b4', 'contexts': [[], [['0x32b9de', 'bl', '#0x32b9a0'], ['0x32b9e2', 'mov', 'r0, r4'], ['0x32b9e4', 'bl', '#0x32a4a4'], ['0x32b9e8', 'mov', 'r5, r0'], ['0x32b9ea', 'mov', 'r0, r4'], ['0x32b9ec', 'bl', '#0x32a49c'], ['0x32b9f0', 'str', 'r0, [r5]'], ['0x32b9f2', 'mov', 'r6, r0'], ['0x32b9f4', 'mov', 'r0, r4'], ['0x32b9f6', 'movs', 'r5, #0'], ['0x32b9f8', 'bl', '#0x32a4ac'], ['0x32b9fc', 'str', 'r5, [r0]'], ['0x32b9fe', 'mov', 'r0, r4'], ['0x32ba00', 'bl', '#0x32a4b4']]]}
- {'site': '0x32ba1c', 'target': '0x32a1f0', 'contexts': [[['0x32b9fc', 'str', 'r5, [r0]'], ['0x32b9fe', 'mov', 'r0, r4'], ['0x32ba00', 'bl', '#0x32a4b4'], ['0x32ba04', 'str', 'r6, [r0]'], ['0x32ba06', 'str', 'r5, [r4, #0x14]'], ['0x32ba08', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32ba0a', 'push', '{r7, lr}'], ['0x32ba0c', 'add', 'r7, sp, #0'], ['0x32ba0e', 'pop.w', '{r7, lr}'], ['0x32ba12', 'b.w', '#0x32b9d0'], ['0x32ba16', 'push', '{r3, r4, r7, lr}'], ['0x32ba18', 'add', 'r7, sp, #0'], ['0x32ba1a', 'mov', 'r4, r0'], ['0x32ba1c', 'bl', '#0x32a1f0']], [['0x32b9fa', 'ldc2l', 'p0, c6, [r8, #-0x14]'], ['0x32b9fe', 'mov', 'r0, r4'], ['0x32ba00', 'bl', '#0x32a4b4'], ['0x32ba04', 'str', 'r6, [r0]'], ['0x32ba06', 'str', 'r5, [r4, #0x14]'], ['0x32ba08', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32ba0a', 'push', '{r7, lr}'], ['0x32ba0c', 'add', 'r7, sp, #0'], ['0x32ba0e', 'pop.w', '{r7, lr}'], ['0x32ba12', 'b.w', '#0x32b9d0'], ['0x32ba16', 'push', '{r3, r4, r7, lr}'], ['0x32ba18', 'add', 'r7, sp, #0'], ['0x32ba1a', 'mov', 'r4, r0'], ['0x32ba1c', 'bl', '#0x32a1f0']]]}
- {'site': '0x32ba24', 'target': '0x32b9a0', 'contexts': [[['0x32ba04', 'str', 'r6, [r0]'], ['0x32ba06', 'str', 'r5, [r4, #0x14]'], ['0x32ba08', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32ba0a', 'push', '{r7, lr}'], ['0x32ba0c', 'add', 'r7, sp, #0'], ['0x32ba0e', 'pop.w', '{r7, lr}'], ['0x32ba12', 'b.w', '#0x32b9d0'], ['0x32ba16', 'push', '{r3, r4, r7, lr}'], ['0x32ba18', 'add', 'r7, sp, #0'], ['0x32ba1a', 'mov', 'r4, r0'], ['0x32ba1c', 'bl', '#0x32a1f0'], ['0x32ba20', 'mov', 'r1, r0'], ['0x32ba22', 'mov', 'r0, r4'], ['0x32ba24', 'bl', '#0x32b9a0']], [['0x32ba02', 'ldc2l', 'p0, c6, [r8, #-0x18]'], ['0x32ba06', 'str', 'r5, [r4, #0x14]'], ['0x32ba08', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32ba0a', 'push', '{r7, lr}'], ['0x32ba0c', 'add', 'r7, sp, #0'], ['0x32ba0e', 'pop.w', '{r7, lr}'], ['0x32ba12', 'b.w', '#0x32b9d0'], ['0x32ba16', 'push', '{r3, r4, r7, lr}'], ['0x32ba18', 'add', 'r7, sp, #0'], ['0x32ba1a', 'mov', 'r4, r0'], ['0x32ba1c', 'bl', '#0x32a1f0'], ['0x32ba20', 'mov', 'r1, r0'], ['0x32ba22', 'mov', 'r0, r4'], ['0x32ba24', 'bl', '#0x32b9a0']]]}
- {'site': '0x32bd10', 'target': '0x32ba0a', 'contexts': [[['0x32bcf0', 'mov', 'r0, sl'], ['0x32bcf2', 'add.w', 'fp, r4, #0x84'], ['0x32bcf6', 'str', 'r5, [r4, #8]'], ['0x32bcf8', 'add.w', 'r6, r4, #0x48'], ['0x32bcfc', 'bl', '#0x2eb0ae'], ['0x32bd00', 'mov', 'r0, fp'], ['0x32bd02', 'bl', '#0x32a216'], ['0x32bd06', 'add.w', 'ip, r4, #0x18'], ['0x32bd0a', 'mov', 'r0, ip'], ['0x32bd0c', 'str.w', 'ip, [r7, #0xc]'], ['0x32bd10', 'bl', '#0x32ba0a']], [['0x32bcee', 'str', 'r3, [r4, #0x10]'], ['0x32bcf0', 'mov', 'r0, sl'], ['0x32bcf2', 'add.w', 'fp, r4, #0x84'], ['0x32bcf6', 'str', 'r5, [r4, #8]'], ['0x32bcf8', 'add.w', 'r6, r4, #0x48'], ['0x32bcfc', 'bl', '#0x2eb0ae'], ['0x32bd00', 'mov', 'r0, fp'], ['0x32bd02', 'bl', '#0x32a216'], ['0x32bd06', 'add.w', 'ip, r4, #0x18'], ['0x32bd0a', 'mov', 'r0, ip'], ['0x32bd0c', 'str.w', 'ip, [r7, #0xc]'], ['0x32bd10', 'bl', '#0x32ba0a']]]}
- {'site': '0x32be40', 'target': '0x32a8e6', 'contexts': [[['0x32be20', 'mov', 'r4, r0'], ['0x32be22', 'bl', '#0x2f1818'], ['0x32be26', 'ldr', 'r3, [pc, #0x13c]'], ['0x32be28', 'mov', 'r5, r4'], ['0x32be2a', 'add.w', 'fp, r4, #0x78'], ['0x32be2e', 'add.w', 'sl, r4, #0x84'], ['0x32be32', 'add.w', 'sb, r4, #0x90'], ['0x32be36', 'add.w', 'r8, r4, #0x9c'], ['0x32be3a', 'str', 'r3, [r5], #0x18'], ['0x32be3e', 'mov', 'r0, r5'], ['0x32be40', 'bl', '#0x32a8e6']], [['0x32be1e', 'add', 'r7, sp, #0'], ['0x32be20', 'mov', 'r4, r0'], ['0x32be22', 'bl', '#0x2f1818'], ['0x32be26', 'ldr', 'r3, [pc, #0x13c]'], ['0x32be28', 'mov', 'r5, r4'], ['0x32be2a', 'add.w', 'fp, r4, #0x78'], ['0x32be2e', 'add.w', 'sl, r4, #0x84'], ['0x32be32', 'add.w', 'sb, r4, #0x90'], ['0x32be36', 'add.w', 'r8, r4, #0x9c'], ['0x32be3a', 'str', 'r3, [r5], #0x18'], ['0x32be3e', 'mov', 'r0, r5'], ['0x32be40', 'bl', '#0x32a8e6']]]}
- {'site': '0x32bea2', 'target': '0x32ba0a', 'contexts': [[['0x32be82', 'bl', '#0x31b9b0'], ['0x32be86', 'mov', 'r0, r8'], ['0x32be88', 'bl', '#0x32a48e'], ['0x32be8c', 'movs', 'r6, #0'], ['0x32be8e', 'movs', 'r3, #0xa'], ['0x32be90', 'mov', 'r0, fp'], ['0x32be92', 'str', 'r3, [r4, #0x10]'], ['0x32be94', 'str', 'r6, [r4, #8]'], ['0x32be96', 'bl', '#0x2eb0ae'], ['0x32be9a', 'mov', 'r0, sl'], ['0x32be9c', 'bl', '#0x32a216'], ['0x32bea0', 'mov', 'r0, r5'], ['0x32bea2', 'bl', '#0x32ba0a']], [['0x32be80', 'mov', 'r0, sb'], ['0x32be82', 'bl', '#0x31b9b0'], ['0x32be86', 'mov', 'r0, r8'], ['0x32be88', 'bl', '#0x32a48e'], ['0x32be8c', 'movs', 'r6, #0'], ['0x32be8e', 'movs', 'r3, #0xa'], ['0x32be90', 'mov', 'r0, fp'], ['0x32be92', 'str', 'r3, [r4, #0x10]'], ['0x32be94', 'str', 'r6, [r4, #8]'], ['0x32be96', 'bl', '#0x2eb0ae'], ['0x32be9a', 'mov', 'r0, sl'], ['0x32be9c', 'bl', '#0x32a216'], ['0x32bea0', 'mov', 'r0, r5'], ['0x32bea2', 'bl', '#0x32ba0a']]]}
- {'site': '0x32bf78', 'target': '0x329ce8', 'contexts': [[['0x32bf58', 'mov', 'r0, r4'], ['0x32bf5a', 'bl', '#0x2f0c38'], ['0x32bf5e', 'blx', '#0xe08cc'], ['0x32bf62', 'nop', ''], ['0x32bf64', 'ldr', 'r3, [pc, #0x100]'], ['0x32bf66', 'lsls', 'r2, r7, #2'], ['0x32bf68', 'strb', 'r0, [r3, #0x14]'], ['0x32bf6a', 'lsls', 'r2, r7, #2'], ['0x32bf6c', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32bf70', 'mov', 'r6, r0'], ['0x32bf72', 'ldr', 'r5, [pc, #0x30]'], ['0x32bf74', 'add', 'r7, sp, #0'], ['0x32bf76', 'movs', 'r0, #0'], ['0x32bf78', 'bl', '#0x329ce8']], [['0x32bf56', 'stc2l', 'p6, c4, [sl, #-0x80]!'], ['0x32bf5a', 'bl', '#0x2f0c38'], ['0x32bf5e', 'blx', '#0xe08cc'], ['0x32bf62', 'nop', ''], ['0x32bf64', 'ldr', 'r3, [pc, #0x100]'], ['0x32bf66', 'lsls', 'r2, r7, #2'], ['0x32bf68', 'strb', 'r0, [r3, #0x14]'], ['0x32bf6a', 'lsls', 'r2, r7, #2'], ['0x32bf6c', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32bf70', 'mov', 'r6, r0'], ['0x32bf72', 'ldr', 'r5, [pc, #0x30]'], ['0x32bf74', 'add', 'r7, sp, #0'], ['0x32bf76', 'movs', 'r0, #0'], ['0x32bf78', 'bl', '#0x329ce8']]]}
- {'site': '0x32bf8a', 'target': '0x32be18', 'contexts': [[['0x32bf6a', 'lsls', 'r2, r7, #2'], ['0x32bf6c', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32bf70', 'mov', 'r6, r0'], ['0x32bf72', 'ldr', 'r5, [pc, #0x30]'], ['0x32bf74', 'add', 'r7, sp, #0'], ['0x32bf76', 'movs', 'r0, #0'], ['0x32bf78', 'bl', '#0x329ce8'], ['0x32bf7c', 'ldr', 'r3, [r5]'], ['0x32bf7e', 'cbnz', 'r3, #0x32bf90'], ['0x32bf80', 'movs', 'r0, #0xb0'], ['0x32bf82', 'blx', '#0xdf4b8'], ['0x32bf86', 'mov', 'r1, r6'], ['0x32bf88', 'mov', 'r4, r0'], ['0x32bf8a', 'bl', '#0x32be18']], [['0x32bf68', 'strb', 'r0, [r3, #0x14]'], ['0x32bf6a', 'lsls', 'r2, r7, #2'], ['0x32bf6c', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32bf70', 'mov', 'r6, r0'], ['0x32bf72', 'ldr', 'r5, [pc, #0x30]'], ['0x32bf74', 'add', 'r7, sp, #0'], ['0x32bf76', 'movs', 'r0, #0'], ['0x32bf78', 'bl', '#0x329ce8'], ['0x32bf7c', 'ldr', 'r3, [r5]'], ['0x32bf7e', 'cbnz', 'r3, #0x32bf90'], ['0x32bf80', 'movs', 'r0, #0xb0'], ['0x32bf82', 'blx', '#0xdf4b8'], ['0x32bf86', 'mov', 'r1, r6'], ['0x32bf88', 'mov', 'r4, r0'], ['0x32bf8a', 'bl', '#0x32be18']]]}
- {'site': '0x32c090', 'target': '0x30eab2', 'contexts': [[['0x32c070', 'pop', '{r7, pc}'], ['0x32c072', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32c076', 'sub', 'sp, #8'], ['0x32c078', 'mov', 'r6, r0'], ['0x32c07a', 'add', 'r7, sp, #0'], ['0x32c07c', 'mov', 'r4, r1'], ['0x32c07e', 'mov', 'r5, r2'], ['0x32c080', 'mov', 'r8, r3'], ['0x32c082', 'b', '#0x32c0a8'], ['0x32c084', 'mov', 'r0, r4'], ['0x32c086', 'bl', '#0x30ec2a'], ['0x32c08a', 'mov', 'r2, r8'], ['0x32c08c', 'mov', 'r1, r0'], ['0x32c08e', 'mov', 'r0, r6'], ['0x32c090', 'bl', '#0x30eab2']], [['0x32c06e', 'movs', 'r3, r0'], ['0x32c070', 'pop', '{r7, pc}'], ['0x32c072', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32c076', 'sub', 'sp, #8'], ['0x32c078', 'mov', 'r6, r0'], ['0x32c07a', 'add', 'r7, sp, #0'], ['0x32c07c', 'mov', 'r4, r1'], ['0x32c07e', 'mov', 'r5, r2'], ['0x32c080', 'mov', 'r8, r3'], ['0x32c082', 'b', '#0x32c0a8'], ['0x32c084', 'mov', 'r0, r4'], ['0x32c086', 'bl', '#0x30ec2a'], ['0x32c08a', 'mov', 'r2, r8'], ['0x32c08c', 'mov', 'r1, r0'], ['0x32c08e', 'mov', 'r0, r6'], ['0x32c090', 'bl', '#0x30eab2']]]}
- {'site': '0x32c102', 'target': '0x30eab2', 'contexts': [[['0x32c0e2', 'str', 'r0, [r7, #4]'], ['0x32c0e4', 'mov', 'r0, r4'], ['0x32c0e6', 'bl', '#0x31ba46'], ['0x32c0ea', 'mov', 'r1, r7'], ['0x32c0ec', 'str', 'r0, [r7]'], ['0x32c0ee', 'adds', 'r0, r7, #4'], ['0x32c0f0', 'bl', '#0x30eae6'], ['0x32c0f4', 'cbnz', 'r0, #0x32c108'], ['0x32c0f6', 'ldr', 'r0, [r7, #4]'], ['0x32c0f8', 'bl', '#0x30ec4c'], ['0x32c0fc', 'mov', 'r1, r5'], ['0x32c0fe', 'mov', 'r2, r0'], ['0x32c100', 'mov', 'r0, r4'], ['0x32c102', 'bl', '#0x30eab2']], [['0x32c0e0', 'vshr.u8', 'q11, q12, #8'], ['0x32c0e4', 'mov', 'r0, r4'], ['0x32c0e6', 'bl', '#0x31ba46'], ['0x32c0ea', 'mov', 'r1, r7'], ['0x32c0ec', 'str', 'r0, [r7]'], ['0x32c0ee', 'adds', 'r0, r7, #4'], ['0x32c0f0', 'bl', '#0x30eae6'], ['0x32c0f4', 'cbnz', 'r0, #0x32c108'], ['0x32c0f6', 'ldr', 'r0, [r7, #4]'], ['0x32c0f8', 'bl', '#0x30ec4c'], ['0x32c0fc', 'mov', 'r1, r5'], ['0x32c0fe', 'mov', 'r2, r0'], ['0x32c100', 'mov', 'r0, r4'], ['0x32c102', 'bl', '#0x30eab2']]]}
- {'site': '0x32c5c2', 'target': '0x329ce8', 'contexts': [[['0x32c5a2', 'uxtb', 'r0, r0'], ['0x32c5a4', 'pop', '{r7, pc}'], ['0x32c5a6', 'movs', 'r0, r0'], ['0x32c5a8', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32c5aa', 'mov', 'r3, r0'], ['0x32c5ac', 'ldr', 'r4, [pc, #0x40]'], ['0x32c5ae', 'add', 'r7, sp, #0'], ['0x32c5b0', 'mov', 'r5, r1'], ['0x32c5b2', 'mov', 'r1, r3'], ['0x32c5b4', 'ldr', 'r0, [r4]'], ['0x32c5b6', 'adds', 'r0, #0x60'], ['0x32c5b8', 'bl', '#0x32c596'], ['0x32c5bc', 'mov', 'r6, r0'], ['0x32c5be', 'cbz', 'r0, #0x32c5ca'], ['0x32c5c0', 'movs', 'r0, #0xf'], ['0x32c5c2', 'bl', '#0x329ce8']], [['0x32c5a0', 'movs', 'r1, r0'], ['0x32c5a2', 'uxtb', 'r0, r0'], ['0x32c5a4', 'pop', '{r7, pc}'], ['0x32c5a6', 'movs', 'r0, r0'], ['0x32c5a8', 'push', '{r3, r4, r5, r6, r7, lr}'], ['0x32c5aa', 'mov', 'r3, r0'], ['0x32c5ac', 'ldr', 'r4, [pc, #0x40]'], ['0x32c5ae', 'add', 'r7, sp, #0'], ['0x32c5b0', 'mov', 'r5, r1'], ['0x32c5b2', 'mov', 'r1, r3'], ['0x32c5b4', 'ldr', 'r0, [r4]'], ['0x32c5b6', 'adds', 'r0, #0x60'], ['0x32c5b8', 'bl', '#0x32c596'], ['0x32c5bc', 'mov', 'r6, r0'], ['0x32c5be', 'cbz', 'r0, #0x32c5ca'], ['0x32c5c0', 'movs', 'r0, #0xf'], ['0x32c5c2', 'bl', '#0x329ce8']]]}
- {'site': '0x32c5dc', 'target': '0x329ce8', 'contexts': [[['0x32c5bc', 'mov', 'r6, r0'], ['0x32c5be', 'cbz', 'r0, #0x32c5ca'], ['0x32c5c0', 'movs', 'r0, #0xf'], ['0x32c5c2', 'bl', '#0x329ce8'], ['0x32c5c6', 'movs', 'r0, #0'], ['0x32c5c8', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32c5ca', 'ldr', 'r3, [r4]'], ['0x32c5cc', 'ldr', 'r3, [r3, #0x14]'], ['0x32c5ce', 'eors', 'r5, r3'], ['0x32c5d0', 'bic', 'r5, r5, #0xfe0'], ['0x32c5d4', 'bic', 'r5, r5, #0x1f'], ['0x32c5d8', 'cbz', 'r5, #0x32c5e4'], ['0x32c5da', 'movs', 'r0, #0x10'], ['0x32c5dc', 'bl', '#0x329ce8']], []]}
- {'site': '0x32c5e6', 'target': '0x329ce8', 'contexts': [[['0x32c5c6', 'movs', 'r0, #0'], ['0x32c5c8', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32c5ca', 'ldr', 'r3, [r4]'], ['0x32c5cc', 'ldr', 'r3, [r3, #0x14]'], ['0x32c5ce', 'eors', 'r5, r3'], ['0x32c5d0', 'bic', 'r5, r5, #0xfe0'], ['0x32c5d4', 'bic', 'r5, r5, #0x1f'], ['0x32c5d8', 'cbz', 'r5, #0x32c5e4'], ['0x32c5da', 'movs', 'r0, #0x10'], ['0x32c5dc', 'bl', '#0x329ce8'], ['0x32c5e0', 'mov', 'r0, r6'], ['0x32c5e2', 'pop', '{r3, r4, r5, r6, r7, pc}'], ['0x32c5e4', 'movs', 'r0, #0x11'], ['0x32c5e6', 'bl', '#0x329ce8']], []]}
- {'site': '0x32c65c', 'target': '0x329ce8', 'contexts': [[['0x32c63c', 'vmls.i8', 'd17, d25, d0'], ['0x32c640', 'cbnz', 'r0, #0x32c660'], ['0x32c642', 'ldr', 'r3, [pc, #0x2c]'], ['0x32c644', 'adds', 'r1, r7, #4'], ['0x32c646', 'ldr', 'r0, [r3]'], ['0x32c648', 'adds', 'r0, #0x6c'], ['0x32c64a', 'bl', '#0x2eb6c8'], ['0x32c64e', 'b', '#0x32c660'], ['0x32c650', 'movs', 'r0, #1'], ['0x32c652', 'movs', 'r1, #0xa'], ['0x32c654', 'ldr', 'r3, [pc, #0x1c]'], ['0x32c656', 'blx', '#0xdfea8'], ['0x32c65a', 'movs', 'r0, #0x13'], ['0x32c65c', 'bl', '#0x329ce8']], [['0x32c63a', 'bl', '#0x3054d0'], ['0x32c63e', 'adds', 'r0, r0, r6'], ['0x32c640', 'cbnz', 'r0, #0x32c660'], ['0x32c642', 'ldr', 'r3, [pc, #0x2c]'], ['0x32c644', 'adds', 'r1, r7, #4'], ['0x32c646', 'ldr', 'r0, [r3]'], ['0x32c648', 'adds', 'r0, #0x6c'], ['0x32c64a', 'bl', '#0x2eb6c8'], ['0x32c64e', 'b', '#0x32c660'], ['0x32c650', 'movs', 'r0, #1'], ['0x32c652', 'movs', 'r1, #0xa'], ['0x32c654', 'ldr', 'r3, [pc, #0x1c]'], ['0x32c656', 'blx', '#0xdfea8'], ['0x32c65a', 'movs', 'r0, #0x13'], ['0x32c65c', 'bl', '#0x329ce8']]]}
- {'site': '0x32c8b0', 'target': '0x32a49c', 'contexts': [[['0x32c890', 'lsls', 'r0, r2, #4'], ['0x32c892', 'bl', '#0x32c124'], ['0x32c896', 'mov', 'r0, r4'], ['0x32c898', 'add.w', 'r7, r7, #8'], ['0x32c89c', 'mov', 'sp, r7'], ['0x32c89e', 'pop', '{r4, r5, r7, pc}'], ['0x32c8a0', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32c8a4', 'sub', 'sp, #8'], ['0x32c8a6', 'mov', 'r4, r0'], ['0x32c8a8', 'add', 'r7, sp, #0'], ['0x32c8aa', 'mov', 'r5, r2'], ['0x32c8ac', 'mov', 'r6, r3'], ['0x32c8ae', 'cbnz', 'r1, #0x32c8de'], ['0x32c8b0', 'bl', '#0x32a49c']], [['0x32c88e', 'add.w', 'r1, r4, #0x10'], ['0x32c892', 'bl', '#0x32c124'], ['0x32c896', 'mov', 'r0, r4'], ['0x32c898', 'add.w', 'r7, r7, #8'], ['0x32c89c', 'mov', 'sp, r7'], ['0x32c89e', 'pop', '{r4, r5, r7, pc}'], ['0x32c8a0', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32c8a4', 'sub', 'sp, #8'], ['0x32c8a6', 'mov', 'r4, r0'], ['0x32c8a8', 'add', 'r7, sp, #0'], ['0x32c8aa', 'mov', 'r5, r2'], ['0x32c8ac', 'mov', 'r6, r3'], ['0x32c8ae', 'cbnz', 'r1, #0x32c8de'], ['0x32c8b0', 'bl', '#0x32a49c']]]}
- {'site': '0x32c8bc', 'target': '0x32a6ce', 'contexts': [[['0x32c89c', 'mov', 'sp, r7'], ['0x32c89e', 'pop', '{r4, r5, r7, pc}'], ['0x32c8a0', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32c8a4', 'sub', 'sp, #8'], ['0x32c8a6', 'mov', 'r4, r0'], ['0x32c8a8', 'add', 'r7, sp, #0'], ['0x32c8aa', 'mov', 'r5, r2'], ['0x32c8ac', 'mov', 'r6, r3'], ['0x32c8ae', 'cbnz', 'r1, #0x32c8de'], ['0x32c8b0', 'bl', '#0x32a49c'], ['0x32c8b4', 'cmp', 'r5, r0'], ['0x32c8b6', 'beq', '#0x32c8de'], ['0x32c8b8', 'mov', 'r1, r6'], ['0x32c8ba', 'adds', 'r0, r7, #4'], ['0x32c8bc', 'bl', '#0x32a6ce']], [['0x32c89a', 'lsls', 'r0, r1, #0x1c'], ['0x32c89c', 'mov', 'sp, r7'], ['0x32c89e', 'pop', '{r4, r5, r7, pc}'], ['0x32c8a0', 'push.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32c8a4', 'sub', 'sp, #8'], ['0x32c8a6', 'mov', 'r4, r0'], ['0x32c8a8', 'add', 'r7, sp, #0'], ['0x32c8aa', 'mov', 'r5, r2'], ['0x32c8ac', 'mov', 'r6, r3'], ['0x32c8ae', 'cbnz', 'r1, #0x32c8de'], ['0x32c8b0', 'bl', '#0x32a49c'], ['0x32c8b4', 'cmp', 'r5, r0'], ['0x32c8b6', 'beq', '#0x32c8de'], ['0x32c8b8', 'mov', 'r1, r6'], ['0x32c8ba', 'adds', 'r0, r7, #4'], ['0x32c8bc', 'bl', '#0x32a6ce']]]}
- {'site': '0x32c8c4', 'target': '0x32acd4', 'contexts': [[['0x32c8a4', 'sub', 'sp, #8'], ['0x32c8a6', 'mov', 'r4, r0'], ['0x32c8a8', 'add', 'r7, sp, #0'], ['0x32c8aa', 'mov', 'r5, r2'], ['0x32c8ac', 'mov', 'r6, r3'], ['0x32c8ae', 'cbnz', 'r1, #0x32c8de'], ['0x32c8b0', 'bl', '#0x32a49c'], ['0x32c8b4', 'cmp', 'r5, r0'], ['0x32c8b6', 'beq', '#0x32c8de'], ['0x32c8b8', 'mov', 'r1, r6'], ['0x32c8ba', 'adds', 'r0, r7, #4'], ['0x32c8bc', 'bl', '#0x32a6ce'], ['0x32c8c0', 'mov', 'r8, r0'], ['0x32c8c2', 'mov', 'r0, r5'], ['0x32c8c4', 'bl', '#0x32acd4']], [['0x32c8a2', 'rors', 'r0, r6'], ['0x32c8a4', 'sub', 'sp, #8'], ['0x32c8a6', 'mov', 'r4, r0'], ['0x32c8a8', 'add', 'r7, sp, #0'], ['0x32c8aa', 'mov', 'r5, r2'], ['0x32c8ac', 'mov', 'r6, r3'], ['0x32c8ae', 'cbnz', 'r1, #0x32c8de'], ['0x32c8b0', 'bl', '#0x32a49c'], ['0x32c8b4', 'cmp', 'r5, r0'], ['0x32c8b6', 'beq', '#0x32c8de'], ['0x32c8b8', 'mov', 'r1, r6'], ['0x32c8ba', 'adds', 'r0, r7, #4'], ['0x32c8bc', 'bl', '#0x32a6ce'], ['0x32c8c0', 'mov', 'r8, r0'], ['0x32c8c2', 'mov', 'r0, r5'], ['0x32c8c4', 'bl', '#0x32acd4']]]}
- {'site': '0x32c8ce', 'target': '0x30eab2', 'contexts': [[['0x32c8ae', 'cbnz', 'r1, #0x32c8de'], ['0x32c8b0', 'bl', '#0x32a49c'], ['0x32c8b4', 'cmp', 'r5, r0'], ['0x32c8b6', 'beq', '#0x32c8de'], ['0x32c8b8', 'mov', 'r1, r6'], ['0x32c8ba', 'adds', 'r0, r7, #4'], ['0x32c8bc', 'bl', '#0x32a6ce'], ['0x32c8c0', 'mov', 'r8, r0'], ['0x32c8c2', 'mov', 'r0, r5'], ['0x32c8c4', 'bl', '#0x32acd4'], ['0x32c8c8', 'mov', 'r1, r8'], ['0x32c8ca', 'mov', 'r2, r0'], ['0x32c8cc', 'mov', 'r0, r4'], ['0x32c8ce', 'bl', '#0x30eab2']], [['0x32c8ac', 'mov', 'r6, r3'], ['0x32c8ae', 'cbnz', 'r1, #0x32c8de'], ['0x32c8b0', 'bl', '#0x32a49c'], ['0x32c8b4', 'cmp', 'r5, r0'], ['0x32c8b6', 'beq', '#0x32c8de'], ['0x32c8b8', 'mov', 'r1, r6'], ['0x32c8ba', 'adds', 'r0, r7, #4'], ['0x32c8bc', 'bl', '#0x32a6ce'], ['0x32c8c0', 'mov', 'r8, r0'], ['0x32c8c2', 'mov', 'r0, r5'], ['0x32c8c4', 'bl', '#0x32acd4'], ['0x32c8c8', 'mov', 'r1, r8'], ['0x32c8ca', 'mov', 'r2, r0'], ['0x32c8cc', 'mov', 'r0, r4'], ['0x32c8ce', 'bl', '#0x30eab2']]]}
- {'site': '0x32c902', 'target': '0x32a4fc', 'contexts': [[['0x32c8e2', 'mov', 'r1, r6'], ['0x32c8e4', 'mov', 'r0, r4'], ['0x32c8e6', 'bl', '#0x32c87c'], ['0x32c8ea', 'mov', 'r2, r5'], ['0x32c8ec', 'adds', 'r3, r4, #4'], ['0x32c8ee', 'mov', 'r6, r0'], ['0x32c8f0', 'mov', 'r0, r8'], ['0x32c8f2', 'mov', 'r1, r6'], ['0x32c8f4', 'blx', '#0xdf9f4'], ['0x32c8f8', 'ldr', 'r3, [r4, #0x14]'], ['0x32c8fa', 'mov', 'r0, r7'], ['0x32c8fc', 'mov', 'r1, r6'], ['0x32c8fe', 'adds', 'r3, #1'], ['0x32c900', 'str', 'r3, [r4, #0x14]'], ['0x32c902', 'bl', '#0x32a4fc']], [['0x32c8e0', 'lsrs', 'r1, r0, #0x20'], ['0x32c8e2', 'mov', 'r1, r6'], ['0x32c8e4', 'mov', 'r0, r4'], ['0x32c8e6', 'bl', '#0x32c87c'], ['0x32c8ea', 'mov', 'r2, r5'], ['0x32c8ec', 'adds', 'r3, r4, #4'], ['0x32c8ee', 'mov', 'r6, r0'], ['0x32c8f0', 'mov', 'r0, r8'], ['0x32c8f2', 'mov', 'r1, r6'], ['0x32c8f4', 'blx', '#0xdf9f4'], ['0x32c8f8', 'ldr', 'r3, [r4, #0x14]'], ['0x32c8fa', 'mov', 'r0, r7'], ['0x32c8fc', 'mov', 'r1, r6'], ['0x32c8fe', 'adds', 'r3, #1'], ['0x32c900', 'str', 'r3, [r4, #0x14]'], ['0x32c902', 'bl', '#0x32a4fc']]]}
- {'site': '0x32c922', 'target': '0x32a1f0', 'contexts': [[['0x32c902', 'bl', '#0x32a4fc'], ['0x32c906', 'ldr', 'r0, [r7]'], ['0x32c908', 'add.w', 'r7, r7, #8'], ['0x32c90c', 'mov', 'sp, r7'], ['0x32c90e', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32c912', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, lr}'], ['0x32c916', 'sub', 'sp, #0x20'], ['0x32c918', 'mov', 'r4, r0'], ['0x32c91a', 'add', 'r7, sp, #0'], ['0x32c91c', 'mov', 'r0, r1'], ['0x32c91e', 'mov', 'r5, r1'], ['0x32c920', 'mov', 'r8, r2'], ['0x32c922', 'bl', '#0x32a1f0']], [['0x32c900', 'str', 'r3, [r4, #0x14]'], ['0x32c902', 'bl', '#0x32a4fc'], ['0x32c906', 'ldr', 'r0, [r7]'], ['0x32c908', 'add.w', 'r7, r7, #8'], ['0x32c90c', 'mov', 'sp, r7'], ['0x32c90e', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32c912', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, lr}'], ['0x32c916', 'sub', 'sp, #0x20'], ['0x32c918', 'mov', 'r4, r0'], ['0x32c91a', 'add', 'r7, sp, #0'], ['0x32c91c', 'mov', 'r0, r1'], ['0x32c91e', 'mov', 'r5, r1'], ['0x32c920', 'mov', 'r8, r2'], ['0x32c922', 'bl', '#0x32a1f0']]]}
- {'site': '0x32c92e', 'target': '0x32a49c', 'contexts': [[['0x32c90e', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32c912', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, lr}'], ['0x32c916', 'sub', 'sp, #0x20'], ['0x32c918', 'mov', 'r4, r0'], ['0x32c91a', 'add', 'r7, sp, #0'], ['0x32c91c', 'mov', 'r0, r1'], ['0x32c91e', 'mov', 'r5, r1'], ['0x32c920', 'mov', 'r8, r2'], ['0x32c922', 'bl', '#0x32a1f0'], ['0x32c926', 'mov.w', 'sl, #1'], ['0x32c92a', 'mov', 'r6, r0'], ['0x32c92c', 'mov', 'r0, r5'], ['0x32c92e', 'bl', '#0x32a49c']], [['0x32c90c', 'mov', 'sp, r7'], ['0x32c90e', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32c912', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, lr}'], ['0x32c916', 'sub', 'sp, #0x20'], ['0x32c918', 'mov', 'r4, r0'], ['0x32c91a', 'add', 'r7, sp, #0'], ['0x32c91c', 'mov', 'r0, r1'], ['0x32c91e', 'mov', 'r5, r1'], ['0x32c920', 'mov', 'r8, r2'], ['0x32c922', 'bl', '#0x32a1f0'], ['0x32c926', 'mov.w', 'sl, #1'], ['0x32c92a', 'mov', 'r6, r0'], ['0x32c92c', 'mov', 'r0, r5'], ['0x32c92e', 'bl', '#0x32a49c']]]}
- {'site': '0x32c93c', 'target': '0x32a6ce', 'contexts': [[['0x32c91c', 'mov', 'r0, r1'], ['0x32c91e', 'mov', 'r5, r1'], ['0x32c920', 'mov', 'r8, r2'], ['0x32c922', 'bl', '#0x32a1f0'], ['0x32c926', 'mov.w', 'sl, #1'], ['0x32c92a', 'mov', 'r6, r0'], ['0x32c92c', 'mov', 'r0, r5'], ['0x32c92e', 'bl', '#0x32a49c'], ['0x32c932', 'mov', 'sb, r0'], ['0x32c934', 'b', '#0x32c968'], ['0x32c936', 'mov', 'r1, r8'], ['0x32c938', 'add.w', 'r0, r7, #0x1c'], ['0x32c93c', 'bl', '#0x32a6ce']], [['0x32c91a', 'add', 'r7, sp, #0'], ['0x32c91c', 'mov', 'r0, r1'], ['0x32c91e', 'mov', 'r5, r1'], ['0x32c920', 'mov', 'r8, r2'], ['0x32c922', 'bl', '#0x32a1f0'], ['0x32c926', 'mov.w', 'sl, #1'], ['0x32c92a', 'mov', 'r6, r0'], ['0x32c92c', 'mov', 'r0, r5'], ['0x32c92e', 'bl', '#0x32a49c'], ['0x32c932', 'mov', 'sb, r0'], ['0x32c934', 'b', '#0x32c968'], ['0x32c936', 'mov', 'r1, r8'], ['0x32c938', 'add.w', 'r0, r7, #0x1c'], ['0x32c93c', 'bl', '#0x32a6ce']]]}
- {'site': '0x32c944', 'target': '0x32acf6', 'contexts': [[['0x32c924', 'stc2l', 'p0, c15, [r5], #-0x13c'], ['0x32c928', 'lsrs', 'r1, r0, #8'], ['0x32c92a', 'mov', 'r6, r0'], ['0x32c92c', 'mov', 'r0, r5'], ['0x32c92e', 'bl', '#0x32a49c'], ['0x32c932', 'mov', 'sb, r0'], ['0x32c934', 'b', '#0x32c968'], ['0x32c936', 'mov', 'r1, r8'], ['0x32c938', 'add.w', 'r0, r7, #0x1c'], ['0x32c93c', 'bl', '#0x32a6ce'], ['0x32c940', 'mov', 'sb, r0'], ['0x32c942', 'mov', 'r0, r6'], ['0x32c944', 'bl', '#0x32acf6']], [['0x32c922', 'bl', '#0x32a1f0'], ['0x32c926', 'mov.w', 'sl, #1'], ['0x32c92a', 'mov', 'r6, r0'], ['0x32c92c', 'mov', 'r0, r5'], ['0x32c92e', 'bl', '#0x32a49c'], ['0x32c932', 'mov', 'sb, r0'], ['0x32c934', 'b', '#0x32c968'], ['0x32c936', 'mov', 'r1, r8'], ['0x32c938', 'add.w', 'r0, r7, #0x1c'], ['0x32c93c', 'bl', '#0x32a6ce'], ['0x32c940', 'mov', 'sb, r0'], ['0x32c942', 'mov', 'r0, r6'], ['0x32c944', 'bl', '#0x32acf6']]]}
- {'site': '0x32c94e', 'target': '0x30eab2', 'contexts': [[['0x32c92e', 'bl', '#0x32a49c'], ['0x32c932', 'mov', 'sb, r0'], ['0x32c934', 'b', '#0x32c968'], ['0x32c936', 'mov', 'r1, r8'], ['0x32c938', 'add.w', 'r0, r7, #0x1c'], ['0x32c93c', 'bl', '#0x32a6ce'], ['0x32c940', 'mov', 'sb, r0'], ['0x32c942', 'mov', 'r0, r6'], ['0x32c944', 'bl', '#0x32acf6'], ['0x32c948', 'mov', 'r1, sb'], ['0x32c94a', 'mov', 'r2, r0'], ['0x32c94c', 'mov', 'r0, r5'], ['0x32c94e', 'bl', '#0x30eab2']], [['0x32c92c', 'mov', 'r0, r5'], ['0x32c92e', 'bl', '#0x32a49c'], ['0x32c932', 'mov', 'sb, r0'], ['0x32c934', 'b', '#0x32c968'], ['0x32c936', 'mov', 'r1, r8'], ['0x32c938', 'add.w', 'r0, r7, #0x1c'], ['0x32c93c', 'bl', '#0x32a6ce'], ['0x32c940', 'mov', 'sb, r0'], ['0x32c942', 'mov', 'r0, r6'], ['0x32c944', 'bl', '#0x32acf6'], ['0x32c948', 'mov', 'r1, sb'], ['0x32c94a', 'mov', 'r2, r0'], ['0x32c94c', 'mov', 'r0, r5'], ['0x32c94e', 'bl', '#0x30eab2']]]}
- {'site': '0x32c958', 'target': '0x32a41c', 'contexts': [[['0x32c938', 'add.w', 'r0, r7, #0x1c'], ['0x32c93c', 'bl', '#0x32a6ce'], ['0x32c940', 'mov', 'sb, r0'], ['0x32c942', 'mov', 'r0, r6'], ['0x32c944', 'bl', '#0x32acf6'], ['0x32c948', 'mov', 'r1, sb'], ['0x32c94a', 'mov', 'r2, r0'], ['0x32c94c', 'mov', 'r0, r5'], ['0x32c94e', 'bl', '#0x30eab2'], ['0x32c952', 'mov', 'sl, r0'], ['0x32c954', 'cbz', 'r0, #0x32c95e'], ['0x32c956', 'mov', 'r0, r6'], ['0x32c958', 'bl', '#0x32a41c']], [['0x32c936', 'mov', 'r1, r8'], ['0x32c938', 'add.w', 'r0, r7, #0x1c'], ['0x32c93c', 'bl', '#0x32a6ce'], ['0x32c940', 'mov', 'sb, r0'], ['0x32c942', 'mov', 'r0, r6'], ['0x32c944', 'bl', '#0x32acf6'], ['0x32c948', 'mov', 'r1, sb'], ['0x32c94a', 'mov', 'r2, r0'], ['0x32c94c', 'mov', 'r0, r5'], ['0x32c94e', 'bl', '#0x30eab2'], ['0x32c952', 'mov', 'sl, r0'], ['0x32c954', 'cbz', 'r0, #0x32c95e'], ['0x32c956', 'mov', 'r0, r6'], ['0x32c958', 'bl', '#0x32a41c']]]}
- {'site': '0x32c960', 'target': '0x32a414', 'contexts': [[['0x32c940', 'mov', 'sb, r0'], ['0x32c942', 'mov', 'r0, r6'], ['0x32c944', 'bl', '#0x32acf6'], ['0x32c948', 'mov', 'r1, sb'], ['0x32c94a', 'mov', 'r2, r0'], ['0x32c94c', 'mov', 'r0, r5'], ['0x32c94e', 'bl', '#0x30eab2'], ['0x32c952', 'mov', 'sl, r0'], ['0x32c954', 'cbz', 'r0, #0x32c95e'], ['0x32c956', 'mov', 'r0, r6'], ['0x32c958', 'bl', '#0x32a41c'], ['0x32c95c', 'b', '#0x32c964'], ['0x32c95e', 'mov', 'r0, r6'], ['0x32c960', 'bl', '#0x32a414']], [['0x32c93e', 'cdp2', 'p6, #0xc, c4, c7, c1, #4'], ['0x32c942', 'mov', 'r0, r6'], ['0x32c944', 'bl', '#0x32acf6'], ['0x32c948', 'mov', 'r1, sb'], ['0x32c94a', 'mov', 'r2, r0'], ['0x32c94c', 'mov', 'r0, r5'], ['0x32c94e', 'bl', '#0x30eab2'], ['0x32c952', 'mov', 'sl, r0'], ['0x32c954', 'cbz', 'r0, #0x32c95e'], ['0x32c956', 'mov', 'r0, r6'], ['0x32c958', 'bl', '#0x32a41c'], ['0x32c95c', 'b', '#0x32c964'], ['0x32c95e', 'mov', 'r0, r6'], ['0x32c960', 'bl', '#0x32a414']]]}
- {'site': '0x32c972', 'target': '0x32a4fc', 'contexts': [[['0x32c952', 'mov', 'sl, r0'], ['0x32c954', 'cbz', 'r0, #0x32c95e'], ['0x32c956', 'mov', 'r0, r6'], ['0x32c958', 'bl', '#0x32a41c'], ['0x32c95c', 'b', '#0x32c964'], ['0x32c95e', 'mov', 'r0, r6'], ['0x32c960', 'bl', '#0x32a414'], ['0x32c964', 'mov', 'sb, r6'], ['0x32c966', 'mov', 'r6, r0'], ['0x32c968', 'cmp', 'r6, #0'], ['0x32c96a', 'bne', '#0x32c936'], ['0x32c96c', 'add.w', 'r0, r7, #0x10'], ['0x32c970', 'mov', 'r1, sb'], ['0x32c972', 'bl', '#0x32a4fc']], [['0x32c950', 'ldrh.w', 'r4, [r0, #0x682]'], ['0x32c954', 'cbz', 'r0, #0x32c95e'], ['0x32c956', 'mov', 'r0, r6'], ['0x32c958', 'bl', '#0x32a41c'], ['0x32c95c', 'b', '#0x32c964'], ['0x32c95e', 'mov', 'r0, r6'], ['0x32c960', 'bl', '#0x32a414'], ['0x32c964', 'mov', 'sb, r6'], ['0x32c966', 'mov', 'r6, r0'], ['0x32c968', 'cmp', 'r6, #0'], ['0x32c96a', 'bne', '#0x32c936'], ['0x32c96c', 'add.w', 'r0, r7, #0x10'], ['0x32c970', 'mov', 'r1, sb'], ['0x32c972', 'bl', '#0x32a4fc']]]}
- {'site': '0x32c98e', 'target': '0x32a0da', 'contexts': [[['0x32c96e', 'movs', 'r0, r2'], ['0x32c970', 'mov', 'r1, sb'], ['0x32c972', 'bl', '#0x32a4fc'], ['0x32c976', 'cmp.w', 'sl, #0'], ['0x32c97a', 'beq', '#0x32c9ba'], ['0x32c97c', 'mov', 'r0, r5'], ['0x32c97e', 'bl', '#0x32a504'], ['0x32c982', 'add.w', 'r1, r7, #0x20'], ['0x32c986', 'str', 'r0, [r1, #-0x14]!'], ['0x32c98a', 'add.w', 'r0, r7, #0x10'], ['0x32c98e', 'bl', '#0x32a0da']], [['0x32c96c', 'add.w', 'r0, r7, #0x10'], ['0x32c970', 'mov', 'r1, sb'], ['0x32c972', 'bl', '#0x32a4fc'], ['0x32c976', 'cmp.w', 'sl, #0'], ['0x32c97a', 'beq', '#0x32c9ba'], ['0x32c97c', 'mov', 'r0, r5'], ['0x32c97e', 'bl', '#0x32a504'], ['0x32c982', 'add.w', 'r1, r7, #0x20'], ['0x32c986', 'str', 'r0, [r1, #-0x14]!'], ['0x32c98a', 'add.w', 'r0, r7, #0x10'], ['0x32c98e', 'bl', '#0x32a0da']]]}
- {'site': '0x32c9bc', 'target': '0x32acd4', 'contexts': [[['0x32c99c', 'bl', '#0x32c8a0'], ['0x32c9a0', 'movs', 'r3, #1'], ['0x32c9a2', 'add.w', 'r1, r7, #8'], ['0x32c9a6', 'strb', 'r3, [r7, #0x1b]'], ['0x32c9a8', 'add.w', 'r2, r7, #0x1b'], ['0x32c9ac', 'str', 'r0, [r7, #8]'], ['0x32c9ae', 'mov', 'r0, r4'], ['0x32c9b0', 'b', '#0x32ca00'], ['0x32c9b2', 'add.w', 'r0, r7, #0x10'], ['0x32c9b6', 'bl', '#0x32a6e4'], ['0x32c9ba', 'ldr', 'r0, [r7, #0x10]'], ['0x32c9bc', 'bl', '#0x32acd4']], [['0x32c99a', 'mov', 'r0, r5'], ['0x32c99c', 'bl', '#0x32c8a0'], ['0x32c9a0', 'movs', 'r3, #1'], ['0x32c9a2', 'add.w', 'r1, r7, #8'], ['0x32c9a6', 'strb', 'r3, [r7, #0x1b]'], ['0x32c9a8', 'add.w', 'r2, r7, #0x1b'], ['0x32c9ac', 'str', 'r0, [r7, #8]'], ['0x32c9ae', 'mov', 'r0, r4'], ['0x32c9b0', 'b', '#0x32ca00'], ['0x32c9b2', 'add.w', 'r0, r7, #0x10'], ['0x32c9b6', 'bl', '#0x32a6e4'], ['0x32c9ba', 'ldr', 'r0, [r7, #0x10]'], ['0x32c9bc', 'bl', '#0x32acd4']]]}
- {'site': '0x32c9c8', 'target': '0x32a6ce', 'contexts': [[['0x32c9a8', 'add.w', 'r2, r7, #0x1b'], ['0x32c9ac', 'str', 'r0, [r7, #8]'], ['0x32c9ae', 'mov', 'r0, r4'], ['0x32c9b0', 'b', '#0x32ca00'], ['0x32c9b2', 'add.w', 'r0, r7, #0x10'], ['0x32c9b6', 'bl', '#0x32a6e4'], ['0x32c9ba', 'ldr', 'r0, [r7, #0x10]'], ['0x32c9bc', 'bl', '#0x32acd4'], ['0x32c9c0', 'mov', 'r1, r8'], ['0x32c9c2', 'mov', 'r6, r0'], ['0x32c9c4', 'add.w', 'r0, r7, #0x18'], ['0x32c9c8', 'bl', '#0x32a6ce']], [['0x32c9a6', 'strb', 'r3, [r7, #0x1b]'], ['0x32c9a8', 'add.w', 'r2, r7, #0x1b'], ['0x32c9ac', 'str', 'r0, [r7, #8]'], ['0x32c9ae', 'mov', 'r0, r4'], ['0x32c9b0', 'b', '#0x32ca00'], ['0x32c9b2', 'add.w', 'r0, r7, #0x10'], ['0x32c9b6', 'bl', '#0x32a6e4'], ['0x32c9ba', 'ldr', 'r0, [r7, #0x10]'], ['0x32c9bc', 'bl', '#0x32acd4'], ['0x32c9c0', 'mov', 'r1, r8'], ['0x32c9c2', 'mov', 'r6, r0'], ['0x32c9c4', 'add.w', 'r0, r7, #0x18'], ['0x32c9c8', 'bl', '#0x32a6ce']]]}
- {'site': '0x32c9d2', 'target': '0x30eab2', 'contexts': [[['0x32c9b2', 'add.w', 'r0, r7, #0x10'], ['0x32c9b6', 'bl', '#0x32a6e4'], ['0x32c9ba', 'ldr', 'r0, [r7, #0x10]'], ['0x32c9bc', 'bl', '#0x32acd4'], ['0x32c9c0', 'mov', 'r1, r8'], ['0x32c9c2', 'mov', 'r6, r0'], ['0x32c9c4', 'add.w', 'r0, r7, #0x18'], ['0x32c9c8', 'bl', '#0x32a6ce'], ['0x32c9cc', 'mov', 'r1, r6'], ['0x32c9ce', 'mov', 'r2, r0'], ['0x32c9d0', 'mov', 'r0, r5'], ['0x32c9d2', 'bl', '#0x30eab2']], [['0x32c9b0', 'b', '#0x32ca00'], ['0x32c9b2', 'add.w', 'r0, r7, #0x10'], ['0x32c9b6', 'bl', '#0x32a6e4'], ['0x32c9ba', 'ldr', 'r0, [r7, #0x10]'], ['0x32c9bc', 'bl', '#0x32acd4'], ['0x32c9c0', 'mov', 'r1, r8'], ['0x32c9c2', 'mov', 'r6, r0'], ['0x32c9c4', 'add.w', 'r0, r7, #0x18'], ['0x32c9c8', 'bl', '#0x32a6ce'], ['0x32c9cc', 'mov', 'r1, r6'], ['0x32c9ce', 'mov', 'r2, r0'], ['0x32c9d0', 'mov', 'r0, r5'], ['0x32c9d2', 'bl', '#0x30eab2']]]}
- {'site': '0x32ca6a', 'target': '0x32adb8', 'contexts': [[['0x32ca4a', 'bl', '#0x31b8e0'], ['0x32ca4e', 'cbz', 'r0, #0x32ca60'], ['0x32ca50', 'add.w', 'r0, r7, #0x30'], ['0x32ca54', 'bl', '#0x31b8f0'], ['0x32ca58', 'ldr', 'r6, [r0, #4]'], ['0x32ca5a', 'b', '#0x32ca62'], ['0x32ca5c', 'mov', 'r6, r1'], ['0x32ca5e', 'b', '#0x32ca62'], ['0x32ca60', 'mov', 'r6, r0'], ['0x32ca62', 'ldr', 'r5, [pc, #0xa0]'], ['0x32ca64', 'adds', 'r1, r7, #4'], ['0x32ca66', 'ldr', 'r0, [r5]'], ['0x32ca68', 'adds', 'r0, #0x18'], ['0x32ca6a', 'bl', '#0x32adb8']], [['0x32ca48', 'movs', 'r0, r6'], ['0x32ca4a', 'bl', '#0x31b8e0'], ['0x32ca4e', 'cbz', 'r0, #0x32ca60'], ['0x32ca50', 'add.w', 'r0, r7, #0x30'], ['0x32ca54', 'bl', '#0x31b8f0'], ['0x32ca58', 'ldr', 'r6, [r0, #4]'], ['0x32ca5a', 'b', '#0x32ca62'], ['0x32ca5c', 'mov', 'r6, r1'], ['0x32ca5e', 'b', '#0x32ca62'], ['0x32ca60', 'mov', 'r6, r0'], ['0x32ca62', 'ldr', 'r5, [pc, #0xa0]'], ['0x32ca64', 'adds', 'r1, r7, #4'], ['0x32ca66', 'ldr', 'r0, [r5]'], ['0x32ca68', 'adds', 'r0, #0x18'], ['0x32ca6a', 'bl', '#0x32adb8']]]}
- {'site': '0x32ca74', 'target': '0x32a540', 'contexts': [[['0x32ca54', 'bl', '#0x31b8f0'], ['0x32ca58', 'ldr', 'r6, [r0, #4]'], ['0x32ca5a', 'b', '#0x32ca62'], ['0x32ca5c', 'mov', 'r6, r1'], ['0x32ca5e', 'b', '#0x32ca62'], ['0x32ca60', 'mov', 'r6, r0'], ['0x32ca62', 'ldr', 'r5, [pc, #0xa0]'], ['0x32ca64', 'adds', 'r1, r7, #4'], ['0x32ca66', 'ldr', 'r0, [r5]'], ['0x32ca68', 'adds', 'r0, #0x18'], ['0x32ca6a', 'bl', '#0x32adb8'], ['0x32ca6e', 'str', 'r0, [r7, #0x28]'], ['0x32ca70', 'ldr', 'r0, [r5]'], ['0x32ca72', 'adds', 'r0, #0x18'], ['0x32ca74', 'bl', '#0x32a540']], [['0x32ca52', 'movs', 'r0, r6'], ['0x32ca54', 'bl', '#0x31b8f0'], ['0x32ca58', 'ldr', 'r6, [r0, #4]'], ['0x32ca5a', 'b', '#0x32ca62'], ['0x32ca5c', 'mov', 'r6, r1'], ['0x32ca5e', 'b', '#0x32ca62'], ['0x32ca60', 'mov', 'r6, r0'], ['0x32ca62', 'ldr', 'r5, [pc, #0xa0]'], ['0x32ca64', 'adds', 'r1, r7, #4'], ['0x32ca66', 'ldr', 'r0, [r5]'], ['0x32ca68', 'adds', 'r0, #0x18'], ['0x32ca6a', 'bl', '#0x32adb8'], ['0x32ca6e', 'str', 'r0, [r7, #0x28]'], ['0x32ca70', 'ldr', 'r0, [r5]'], ['0x32ca72', 'adds', 'r0, #0x18'], ['0x32ca74', 'bl', '#0x32a540']]]}
- {'site': '0x32ca82', 'target': '0x32a0da', 'contexts': [[['0x32ca62', 'ldr', 'r5, [pc, #0xa0]'], ['0x32ca64', 'adds', 'r1, r7, #4'], ['0x32ca66', 'ldr', 'r0, [r5]'], ['0x32ca68', 'adds', 'r0, #0x18'], ['0x32ca6a', 'bl', '#0x32adb8'], ['0x32ca6e', 'str', 'r0, [r7, #0x28]'], ['0x32ca70', 'ldr', 'r0, [r5]'], ['0x32ca72', 'adds', 'r0, #0x18'], ['0x32ca74', 'bl', '#0x32a540'], ['0x32ca78', 'add.w', 'r1, r7, #0x24'], ['0x32ca7c', 'str', 'r0, [r7, #0x24]'], ['0x32ca7e', 'add.w', 'r0, r7, #0x28'], ['0x32ca82', 'bl', '#0x32a0da']], [['0x32ca60', 'mov', 'r6, r0'], ['0x32ca62', 'ldr', 'r5, [pc, #0xa0]'], ['0x32ca64', 'adds', 'r1, r7, #4'], ['0x32ca66', 'ldr', 'r0, [r5]'], ['0x32ca68', 'adds', 'r0, #0x18'], ['0x32ca6a', 'bl', '#0x32adb8'], ['0x32ca6e', 'str', 'r0, [r7, #0x28]'], ['0x32ca70', 'ldr', 'r0, [r5]'], ['0x32ca72', 'adds', 'r0, #0x18'], ['0x32ca74', 'bl', '#0x32a540'], ['0x32ca78', 'add.w', 'r1, r7, #0x24'], ['0x32ca7c', 'str', 'r0, [r7, #0x24]'], ['0x32ca7e', 'add.w', 'r0, r7, #0x28'], ['0x32ca82', 'bl', '#0x32a0da']]]}
- {'site': '0x32cade', 'target': '0x329d7e', 'contexts': [[['0x32cabe', 'mov', 'r1, r4'], ['0x32cac0', 'add.w', 'r2, r7, #0x14'], ['0x32cac4', 'bl', '#0x32ca10'], ['0x32cac8', 'b', '#0x32caf0'], ['0x32caca', 'ldr', 'r3, [r7, #4]'], ['0x32cacc', 'movs', 'r0, #1'], ['0x32cace', 'movs', 'r1, #0xa'], ['0x32cad0', 'mov', 'r2, r4'], ['0x32cad2', 'str', 'r3, [sp]'], ['0x32cad4', 'ldr', 'r3, [pc, #0x30]'], ['0x32cad6', 'blx', '#0xdfea8'], ['0x32cada', 'movs', 'r0, #0x19'], ['0x32cadc', 'ldr', 'r1, [r7, #4]'], ['0x32cade', 'bl', '#0x329d7e']], [['0x32cabc', 'movs', 'r4, r1'], ['0x32cabe', 'mov', 'r1, r4'], ['0x32cac0', 'add.w', 'r2, r7, #0x14'], ['0x32cac4', 'bl', '#0x32ca10'], ['0x32cac8', 'b', '#0x32caf0'], ['0x32caca', 'ldr', 'r3, [r7, #4]'], ['0x32cacc', 'movs', 'r0, #1'], ['0x32cace', 'movs', 'r1, #0xa'], ['0x32cad0', 'mov', 'r2, r4'], ['0x32cad2', 'str', 'r3, [sp]'], ['0x32cad4', 'ldr', 'r3, [pc, #0x30]'], ['0x32cad6', 'blx', '#0xdfea8'], ['0x32cada', 'movs', 'r0, #0x19'], ['0x32cadc', 'ldr', 'r1, [r7, #4]'], ['0x32cade', 'bl', '#0x329d7e']]]}
- {'site': '0x32cae8', 'target': '0x32a076', 'contexts': [[['0x32cac8', 'b', '#0x32caf0'], ['0x32caca', 'ldr', 'r3, [r7, #4]'], ['0x32cacc', 'movs', 'r0, #1'], ['0x32cace', 'movs', 'r1, #0xa'], ['0x32cad0', 'mov', 'r2, r4'], ['0x32cad2', 'str', 'r3, [sp]'], ['0x32cad4', 'ldr', 'r3, [pc, #0x30]'], ['0x32cad6', 'blx', '#0xdfea8'], ['0x32cada', 'movs', 'r0, #0x19'], ['0x32cadc', 'ldr', 'r1, [r7, #4]'], ['0x32cade', 'bl', '#0x329d7e'], ['0x32cae2', 'b', '#0x32caf0'], ['0x32cae4', 'add.w', 'r0, r7, #0x28'], ['0x32cae8', 'bl', '#0x32a076']], [['0x32cac6', 'vshr.u32', 'd14, d2, #0x1c'], ['0x32caca', 'ldr', 'r3, [r7, #4]'], ['0x32cacc', 'movs', 'r0, #1'], ['0x32cace', 'movs', 'r1, #0xa'], ['0x32cad0', 'mov', 'r2, r4'], ['0x32cad2', 'str', 'r3, [sp]'], ['0x32cad4', 'ldr', 'r3, [pc, #0x30]'], ['0x32cad6', 'blx', '#0xdfea8'], ['0x32cada', 'movs', 'r0, #0x19'], ['0x32cadc', 'ldr', 'r1, [r7, #4]'], ['0x32cade', 'bl', '#0x329d7e'], ['0x32cae2', 'b', '#0x32caf0'], ['0x32cae4', 'add.w', 'r0, r7, #0x28'], ['0x32cae8', 'bl', '#0x32a076']]]}
- {'site': '0x32cd96', 'target': '0x329c1a', 'contexts': [[['0x32cd76', 'str', 'r4, [r7, #0x10]'], ['0x32cd78', 'bfi', 'r3, r2, #4, #0xc'], ['0x32cd7c', 'subs', 'r2, #0x18'], ['0x32cd7e', 'strh', 'r3, [r7, #0x10]'], ['0x32cd80', 'bfi', 'r3, r2, #0, #4'], ['0x32cd84', 'strb', 'r3, [r7, #0x10]'], ['0x32cd86', 'add.w', 'r0, r7, #0xc'], ['0x32cd8a', 'ldr', 'r3, [r7, #4]'], ['0x32cd8c', 'str', 'r4, [r7, #0xc]'], ['0x32cd8e', 'lsrs', 'r4, r4, #0x10'], ['0x32cd90', 'bfi', 'r4, r3, #4, #0xc'], ['0x32cd94', 'strh', 'r4, [r7, #0xe]'], ['0x32cd96', 'bl', '#0x329c1a']], [['0x32cd74', 'mov', 'r3, r4'], ['0x32cd76', 'str', 'r4, [r7, #0x10]'], ['0x32cd78', 'bfi', 'r3, r2, #4, #0xc'], ['0x32cd7c', 'subs', 'r2, #0x18'], ['0x32cd7e', 'strh', 'r3, [r7, #0x10]'], ['0x32cd80', 'bfi', 'r3, r2, #0, #4'], ['0x32cd84', 'strb', 'r3, [r7, #0x10]'], ['0x32cd86', 'add.w', 'r0, r7, #0xc'], ['0x32cd8a', 'ldr', 'r3, [r7, #4]'], ['0x32cd8c', 'str', 'r4, [r7, #0xc]'], ['0x32cd8e', 'lsrs', 'r4, r4, #0x10'], ['0x32cd90', 'bfi', 'r4, r3, #4, #0xc'], ['0x32cd94', 'strh', 'r4, [r7, #0xe]'], ['0x32cd96', 'bl', '#0x329c1a']]]}
- {'site': '0x32cde6', 'target': '0x329ce8', 'contexts': [[['0x32cdc6', 'nop', ''], ['0x32cdc8', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32cdca', 'lsls', 'r7, r6, #3'], ['0x32cdcc', 'ldr', 'r4, [sp, #0x254]'], ['0x32cdce', 'movs', 'r2, r6'], ['0x32cdd0', 'strb', 'r2, [r4, r6]'], ['0x32cdd2', 'lsls', 'r2, r7, #2'], ['0x32cdd4', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, fp, lr}'], ['0x32cdd8', 'sub', 'sp, #0x3c'], ['0x32cdda', 'ldr', 'r4, [pc, #0x138]'], ['0x32cddc', 'mov', 'sl, r0'], ['0x32cdde', 'add', 'r7, sp, #8'], ['0x32cde0', 'movs', 'r0, #0x14'], ['0x32cde2', 'mov.w', 'r8, #0'], ['0x32cde6', 'bl', '#0x329ce8']], [['0x32cdc4', 'stc', 'p15, c11, [r4]'], ['0x32cdc8', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32cdca', 'lsls', 'r7, r6, #3'], ['0x32cdcc', 'ldr', 'r4, [sp, #0x254]'], ['0x32cdce', 'movs', 'r2, r6'], ['0x32cdd0', 'strb', 'r2, [r4, r6]'], ['0x32cdd2', 'lsls', 'r2, r7, #2'], ['0x32cdd4', 'push.w', '{r4, r5, r6, r7, r8, sb, sl, fp, lr}'], ['0x32cdd8', 'sub', 'sp, #0x3c'], ['0x32cdda', 'ldr', 'r4, [pc, #0x138]'], ['0x32cddc', 'mov', 'sl, r0'], ['0x32cdde', 'add', 'r7, sp, #8'], ['0x32cde0', 'movs', 'r0, #0x14'], ['0x32cde2', 'mov.w', 'r8, #0'], ['0x32cde6', 'bl', '#0x329ce8']]]}
- {'site': '0x32cefa', 'target': '0x329ce8', 'contexts': [[['0x32ceda', 'vshr.s32', 'd18, d7, #0x1a'], ['0x32cede', 'mov', 'r1, r6'], ['0x32cee0', 'bl', '#0x329d10'], ['0x32cee4', 'movs', 'r0, #0x18'], ['0x32cee6', 'mov', 'r1, r5'], ['0x32cee8', 'bl', '#0x329d10'], ['0x32ceec', 'add.w', 'r8, r8, #1'], ['0x32cef0', 'ldr', 'r3, [r7, #4]'], ['0x32cef2', 'cmp', 'r8, r3'], ['0x32cef4', 'blt.w', '#0x32cdf6'], ['0x32cef8', 'movs', 'r0, #0x15'], ['0x32cefa', 'bl', '#0x329ce8']], [['0x32ced8', 'blx', '#0xdfea8'], ['0x32cedc', 'movs', 'r0, #0x17'], ['0x32cede', 'mov', 'r1, r6'], ['0x32cee0', 'bl', '#0x329d10'], ['0x32cee4', 'movs', 'r0, #0x18'], ['0x32cee6', 'mov', 'r1, r5'], ['0x32cee8', 'bl', '#0x329d10'], ['0x32ceec', 'add.w', 'r8, r8, #1'], ['0x32cef0', 'ldr', 'r3, [r7, #4]'], ['0x32cef2', 'cmp', 'r8, r3'], ['0x32cef4', 'blt.w', '#0x32cdf6'], ['0x32cef8', 'movs', 'r0, #0x15'], ['0x32cefa', 'bl', '#0x329ce8']]]}
- {'site': '0x32cffc', 'target': '0x329ce8', 'contexts': [[['0x32cfdc', 'ldr', 'r3, [r3, #4]'], ['0x32cfde', 'blx', 'r3'], ['0x32cfe0', 'add.w', 'r0, r7, #0x1c'], ['0x32cfe4', 'adds', 'r1, r7, #4'], ['0x32cfe6', 'add.w', 'r2, r7, #0x28'], ['0x32cfea', 'bl', '#0x2f976e'], ['0x32cfee', 'ldr', 'r0, [r4]'], ['0x32cff0', 'ldr', 'r1, [r7, #0x34]'], ['0x32cff2', 'adds', 'r0, #0x30'], ['0x32cff4', 'bl', '#0x32ba80'], ['0x32cff8', 'b', '#0x32d000'], ['0x32cffa', 'movs', 'r0, #0x1c'], ['0x32cffc', 'bl', '#0x329ce8']], [['0x32cfda', 'mov', 'r0, r5'], ['0x32cfdc', 'ldr', 'r3, [r3, #4]'], ['0x32cfde', 'blx', 'r3'], ['0x32cfe0', 'add.w', 'r0, r7, #0x1c'], ['0x32cfe4', 'adds', 'r1, r7, #4'], ['0x32cfe6', 'add.w', 'r2, r7, #0x28'], ['0x32cfea', 'bl', '#0x2f976e'], ['0x32cfee', 'ldr', 'r0, [r4]'], ['0x32cff0', 'ldr', 'r1, [r7, #0x34]'], ['0x32cff2', 'adds', 'r0, #0x30'], ['0x32cff4', 'bl', '#0x32ba80'], ['0x32cff8', 'b', '#0x32d000'], ['0x32cffa', 'movs', 'r0, #0x1c'], ['0x32cffc', 'bl', '#0x329ce8']]]}
- {'site': '0x32d4fe', 'target': '0x329ce8', 'contexts': [[['0x32d4de', 'adds', 'r5, #1'], ['0x32d4e0', 'adds', 'r0, #0x6c'], ['0x32d4e2', 'bl', '#0x2ea3c6'], ['0x32d4e6', 'ldr', 'r0, [r0]'], ['0x32d4e8', 'bl', '#0x320958'], ['0x32d4ec', 'cmp', 'r5, r6'], ['0x32d4ee', 'blt', '#0x32d4da'], ['0x32d4f0', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32d4f4', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32d4f8', 'b.w', '#0x32d5e4'], ['0x32d4fc', 'movs', 'r0, #0x34'], ['0x32d4fe', 'bl', '#0x329ce8']], [['0x32d4dc', 'mov', 'r1, r5'], ['0x32d4de', 'adds', 'r5, #1'], ['0x32d4e0', 'adds', 'r0, #0x6c'], ['0x32d4e2', 'bl', '#0x2ea3c6'], ['0x32d4e6', 'ldr', 'r0, [r0]'], ['0x32d4e8', 'bl', '#0x320958'], ['0x32d4ec', 'cmp', 'r5, r6'], ['0x32d4ee', 'blt', '#0x32d4da'], ['0x32d4f0', 'pop.w', '{r4, r5, r6, r7, r8, pc}'], ['0x32d4f4', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32d4f8', 'b.w', '#0x32d5e4'], ['0x32d4fc', 'movs', 'r0, #0x34'], ['0x32d4fe', 'bl', '#0x329ce8']]]}
- {'site': '0x32d530', 'target': '0x329ce8', 'contexts': [[['0x32d510', 'ldr', 'r3, [r0, #0x10]'], ['0x32d512', 'push', '{r4, r5, r7, lr}'], ['0x32d514', 'cmp', 'r3, #0x11'], ['0x32d516', 'add', 'r7, sp, #0'], ['0x32d518', 'mov', 'r4, r0'], ['0x32d51a', 'bne', '#0x32d546'], ['0x32d51c', 'movs', 'r1, #1'], ['0x32d51e', 'movs', 'r0, #8'], ['0x32d520', 'subs', 'r3, #0x11'], ['0x32d522', 'ldr', 'r2, [r4, #8]'], ['0x32d524', 'bl', '#0x329ae0'], ['0x32d528', 'ldr', 'r1, [r4, #8]'], ['0x32d52a', 'cmp', 'r1, #2'], ['0x32d52c', 'bne', '#0x32d53c'], ['0x32d52e', 'movs', 'r0, #0x33'], ['0x32d530', 'bl', '#0x329ce8']], [['0x32d50e', 'lsls', 'r7, r6, #3'], ['0x32d510', 'ldr', 'r3, [r0, #0x10]'], ['0x32d512', 'push', '{r4, r5, r7, lr}'], ['0x32d514', 'cmp', 'r3, #0x11'], ['0x32d516', 'add', 'r7, sp, #0'], ['0x32d518', 'mov', 'r4, r0'], ['0x32d51a', 'bne', '#0x32d546'], ['0x32d51c', 'movs', 'r1, #1'], ['0x32d51e', 'movs', 'r0, #8'], ['0x32d520', 'subs', 'r3, #0x11'], ['0x32d522', 'ldr', 'r2, [r4, #8]'], ['0x32d524', 'bl', '#0x329ae0'], ['0x32d528', 'ldr', 'r1, [r4, #8]'], ['0x32d52a', 'cmp', 'r1, #2'], ['0x32d52c', 'bne', '#0x32d53c'], ['0x32d52e', 'movs', 'r0, #0x33'], ['0x32d530', 'bl', '#0x329ce8']]]}
- {'site': '0x32d7a4', 'target': '0x329ce8', 'contexts': [[['0x32d784', 'bl', '#0x329f20'], ['0x32d788', 'ldr', 'r3, [r5]'], ['0x32d78a', 'movs', 'r5, #1'], ['0x32d78c', 'ldr', 'r6, [pc, #0x48]'], ['0x32d78e', 'str', 'r5, [r3, #8]'], ['0x32d790', 'str', 'r5, [r3, #0xc]'], ['0x32d792', 'str', 'r4, [r3, #0x14]'], ['0x32d794', 'cmp.w', 'r8, #0'], ['0x32d798', 'bne', '#0x32d7a2'], ['0x32d79a', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32d79e', 'b.w', '#0x32d6f4'], ['0x32d7a2', 'movs', 'r0, #7'], ['0x32d7a4', 'bl', '#0x329ce8']], [['0x32d782', 'cbnz', 'r2, #0x32d788'], ['0x32d784', 'bl', '#0x329f20'], ['0x32d788', 'ldr', 'r3, [r5]'], ['0x32d78a', 'movs', 'r5, #1'], ['0x32d78c', 'ldr', 'r6, [pc, #0x48]'], ['0x32d78e', 'str', 'r5, [r3, #8]'], ['0x32d790', 'str', 'r5, [r3, #0xc]'], ['0x32d792', 'str', 'r4, [r3, #0x14]'], ['0x32d794', 'cmp.w', 'r8, #0'], ['0x32d798', 'bne', '#0x32d7a2'], ['0x32d79a', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32d79e', 'b.w', '#0x32d6f4'], ['0x32d7a2', 'movs', 'r0, #7'], ['0x32d7a4', 'bl', '#0x329ce8']]]}
- {'site': '0x32d7b2', 'target': '0x329ce8', 'contexts': [[['0x32d792', 'str', 'r4, [r3, #0x14]'], ['0x32d794', 'cmp.w', 'r8, #0'], ['0x32d798', 'bne', '#0x32d7a2'], ['0x32d79a', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32d79e', 'b.w', '#0x32d6f4'], ['0x32d7a2', 'movs', 'r0, #7'], ['0x32d7a4', 'bl', '#0x329ce8'], ['0x32d7a8', 'ldr', 'r3, [r6]'], ['0x32d7aa', 'ldr', 'r3, [r3, #0x10]'], ['0x32d7ac', 'cmp', 'r3, #0x11'], ['0x32d7ae', 'bne', '#0x32d7d2'], ['0x32d7b0', 'movs', 'r0, #0x32'], ['0x32d7b2', 'bl', '#0x329ce8']], [['0x32d790', 'str', 'r5, [r3, #0xc]'], ['0x32d792', 'str', 'r4, [r3, #0x14]'], ['0x32d794', 'cmp.w', 'r8, #0'], ['0x32d798', 'bne', '#0x32d7a2'], ['0x32d79a', 'pop.w', '{r4, r5, r6, r7, r8, lr}'], ['0x32d79e', 'b.w', '#0x32d6f4'], ['0x32d7a2', 'movs', 'r0, #7'], ['0x32d7a4', 'bl', '#0x329ce8'], ['0x32d7a8', 'ldr', 'r3, [r6]'], ['0x32d7aa', 'ldr', 'r3, [r3, #0x10]'], ['0x32d7ac', 'cmp', 'r3, #0x11'], ['0x32d7ae', 'bne', '#0x32d7d2'], ['0x32d7b0', 'movs', 'r0, #0x32'], ['0x32d7b2', 'bl', '#0x329ce8']]]}
- {'site': '0x32d822', 'target': '0x329ce8', 'contexts': [[['0x32d802', 'mov', 'r8, r3'], ['0x32d804', 'ldr', 'r2, [r3]'], ['0x32d806', 'ldr', 'r4, [r2, #8]'], ['0x32d808', 'ldr', 'r6, [r2, #0x10]'], ['0x32d80a', 'cmp', 'r4, #2'], ['0x32d80c', 'bne', '#0x32d81c'], ['0x32d80e', 'mov', 'r0, r7'], ['0x32d810', 'mov', 'r1, r5'], ['0x32d812', 'bl', '#0x32c5a8'], ['0x32d816', 'cmp', 'r0, #0'], ['0x32d818', 'bne', '#0x32d8ba'], ['0x32d81a', 'b', '#0x32d848'], ['0x32d81c', 'cmp', 'r4, #1'], ['0x32d81e', 'bne', '#0x32d828'], ['0x32d820', 'movs', 'r0, #5'], ['0x32d822', 'bl', '#0x329ce8']], [['0x32d800', 'ldr', 'r3, [pc, #0xc8]'], ['0x32d802', 'mov', 'r8, r3'], ['0x32d804', 'ldr', 'r2, [r3]'], ['0x32d806', 'ldr', 'r4, [r2, #8]'], ['0x32d808', 'ldr', 'r6, [r2, #0x10]'], ['0x32d80a', 'cmp', 'r4, #2'], ['0x32d80c', 'bne', '#0x32d81c'], ['0x32d80e', 'mov', 'r0, r7'], ['0x32d810', 'mov', 'r1, r5'], ['0x32d812', 'bl', '#0x32c5a8'], ['0x32d816', 'cmp', 'r0, #0'], ['0x32d818', 'bne', '#0x32d8ba'], ['0x32d81a', 'b', '#0x32d848'], ['0x32d81c', 'cmp', 'r4, #1'], ['0x32d81e', 'bne', '#0x32d828'], ['0x32d820', 'movs', 'r0, #5'], ['0x32d822', 'bl', '#0x329ce8']]]}
- {'site': '0x32d8f0', 'target': '0x329ce8', 'contexts': [[['0x32d8d0', 'ldrsb', 'r6, [r7, r2]'], ['0x32d8d2', 'lsls', 'r2, r7, #2'], ['0x32d8d4', 'push', '{r4, r5, r7, lr}'], ['0x32d8d6', 'mov', 'r4, r0'], ['0x32d8d8', 'add', 'r7, sp, #0'], ['0x32d8da', 'mov', 'r0, r1'], ['0x32d8dc', 'bl', '#0x32c148'], ['0x32d8e0', 'cmp', 'r0, #0'], ['0x32d8e2', 'beq', '#0x32d912'], ['0x32d8e4', 'movs', 'r3, #0xa'], ['0x32d8e6', 'str', 'r3, [r4, #0x10]'], ['0x32d8e8', 'ldr', 'r3, [r4, #8]'], ['0x32d8ea', 'cmp', 'r3, #2'], ['0x32d8ec', 'bne', '#0x32d900'], ['0x32d8ee', 'movs', 'r0, #0x2b'], ['0x32d8f0', 'bl', '#0x329ce8']], [['0x32d8ce', 'lsls', 'r7, r6, #3'], ['0x32d8d0', 'ldrsb', 'r6, [r7, r2]'], ['0x32d8d2', 'lsls', 'r2, r7, #2'], ['0x32d8d4', 'push', '{r4, r5, r7, lr}'], ['0x32d8d6', 'mov', 'r4, r0'], ['0x32d8d8', 'add', 'r7, sp, #0'], ['0x32d8da', 'mov', 'r0, r1'], ['0x32d8dc', 'bl', '#0x32c148'], ['0x32d8e0', 'cmp', 'r0, #0'], ['0x32d8e2', 'beq', '#0x32d912'], ['0x32d8e4', 'movs', 'r3, #0xa'], ['0x32d8e6', 'str', 'r3, [r4, #0x10]'], ['0x32d8e8', 'ldr', 'r3, [r4, #8]'], ['0x32d8ea', 'cmp', 'r3, #2'], ['0x32d8ec', 'bne', '#0x32d900'], ['0x32d8ee', 'movs', 'r0, #0x2b'], ['0x32d8f0', 'bl', '#0x329ce8']]]}
- {'site': '0x32d906', 'target': '0x329ce8', 'contexts': [[['0x32d8e6', 'str', 'r3, [r4, #0x10]'], ['0x32d8e8', 'ldr', 'r3, [r4, #8]'], ['0x32d8ea', 'cmp', 'r3, #2'], ['0x32d8ec', 'bne', '#0x32d900'], ['0x32d8ee', 'movs', 'r0, #0x2b'], ['0x32d8f0', 'bl', '#0x329ce8'], ['0x32d8f4', 'bl', '#0x32cf24'], ['0x32d8f8', 'pop.w', '{r4, r5, r7, lr}'], ['0x32d8fc', 'b.w', '#0x32d5e4'], ['0x32d900', 'cmp', 'r3, #1'], ['0x32d902', 'bne', '#0x32d926'], ['0x32d904', 'movs', 'r0, #0x2c'], ['0x32d906', 'bl', '#0x329ce8']], [['0x32d8e4', 'movs', 'r3, #0xa'], ['0x32d8e6', 'str', 'r3, [r4, #0x10]'], ['0x32d8e8', 'ldr', 'r3, [r4, #8]'], ['0x32d8ea', 'cmp', 'r3, #2'], ['0x32d8ec', 'bne', '#0x32d900'], ['0x32d8ee', 'movs', 'r0, #0x2b'], ['0x32d8f0', 'bl', '#0x329ce8'], ['0x32d8f4', 'bl', '#0x32cf24'], ['0x32d8f8', 'pop.w', '{r4, r5, r7, lr}'], ['0x32d8fc', 'b.w', '#0x32d5e4'], ['0x32d900', 'cmp', 'r3, #1'], ['0x32d902', 'bne', '#0x32d926'], ['0x32d904', 'movs', 'r0, #0x2c'], ['0x32d906', 'bl', '#0x329ce8']]]}
- {'site': '0x32d982', 'target': '0x329ce8', 'contexts': [[['0x32d962', 'ldr', 'r2, [r3]'], ['0x32d964', 'ldr', 'r4, [r2, #8]'], ['0x32d966', 'ldr', 'r6, [r2, #0x10]'], ['0x32d968', 'cmp', 'r4, #1'], ['0x32d96a', 'bne', '#0x32d97c'], ['0x32d96c', 'add.w', 'r0, r7, #0x10'], ['0x32d970', 'mov', 'r1, r5'], ['0x32d972', 'bl', '#0x32c5a8'], ['0x32d976', 'cmp', 'r0, #0'], ['0x32d978', 'bne', '#0x32da2c'], ['0x32d97a', 'b', '#0x32d9a8'], ['0x32d97c', 'cmp', 'r4, #2'], ['0x32d97e', 'bne', '#0x32d988'], ['0x32d980', 'movs', 'r0, #9'], ['0x32d982', 'bl', '#0x329ce8']], [['0x32d960', 'mov', 'r8, r3'], ['0x32d962', 'ldr', 'r2, [r3]'], ['0x32d964', 'ldr', 'r4, [r2, #8]'], ['0x32d966', 'ldr', 'r6, [r2, #0x10]'], ['0x32d968', 'cmp', 'r4, #1'], ['0x32d96a', 'bne', '#0x32d97c'], ['0x32d96c', 'add.w', 'r0, r7, #0x10'], ['0x32d970', 'mov', 'r1, r5'], ['0x32d972', 'bl', '#0x32c5a8'], ['0x32d976', 'cmp', 'r0, #0'], ['0x32d978', 'bne', '#0x32da2c'], ['0x32d97a', 'b', '#0x32d9a8'], ['0x32d97c', 'cmp', 'r4, #2'], ['0x32d97e', 'bne', '#0x32d988'], ['0x32d980', 'movs', 'r0, #9'], ['0x32d982', 'bl', '#0x329ce8']]]}
- {'site': '0x32da64', 'target': '0x329ce8', 'contexts': [[['0x32da44', 'ldrsb', 'r0, [r1, r4]'], ['0x32da46', 'lsls', 'r2, r7, #2'], ['0x32da48', 'push', '{r4, r5, r7, lr}'], ['0x32da4a', 'mov', 'r4, r0'], ['0x32da4c', 'add', 'r7, sp, #0'], ['0x32da4e', 'mov', 'r0, r1'], ['0x32da50', 'bl', '#0x32c148'], ['0x32da54', 'cmp', 'r0, #0'], ['0x32da56', 'beq', '#0x32da82'], ['0x32da58', 'movs', 'r3, #0x10'], ['0x32da5a', 'str', 'r3, [r4, #0x10]'], ['0x32da5c', 'ldr', 'r3, [r4, #8]'], ['0x32da5e', 'cmp', 'r3, #1'], ['0x32da60', 'bne', '#0x32da70'], ['0x32da62', 'movs', 'r0, #0x2d'], ['0x32da64', 'bl', '#0x329ce8']], [['0x32da42', 'lsls', 'r7, r6, #3'], ['0x32da44', 'ldrsb', 'r0, [r1, r4]'], ['0x32da46', 'lsls', 'r2, r7, #2'], ['0x32da48', 'push', '{r4, r5, r7, lr}'], ['0x32da4a', 'mov', 'r4, r0'], ['0x32da4c', 'add', 'r7, sp, #0'], ['0x32da4e', 'mov', 'r0, r1'], ['0x32da50', 'bl', '#0x32c148'], ['0x32da54', 'cmp', 'r0, #0'], ['0x32da56', 'beq', '#0x32da82'], ['0x32da58', 'movs', 'r3, #0x10'], ['0x32da5a', 'str', 'r3, [r4, #0x10]'], ['0x32da5c', 'ldr', 'r3, [r4, #8]'], ['0x32da5e', 'cmp', 'r3, #1'], ['0x32da60', 'bne', '#0x32da70'], ['0x32da62', 'movs', 'r0, #0x2d'], ['0x32da64', 'bl', '#0x329ce8']]]}
- {'site': '0x32da76', 'target': '0x329ce8', 'contexts': [[['0x32da56', 'beq', '#0x32da82'], ['0x32da58', 'movs', 'r3, #0x10'], ['0x32da5a', 'str', 'r3, [r4, #0x10]'], ['0x32da5c', 'ldr', 'r3, [r4, #8]'], ['0x32da5e', 'cmp', 'r3, #1'], ['0x32da60', 'bne', '#0x32da70'], ['0x32da62', 'movs', 'r0, #0x2d'], ['0x32da64', 'bl', '#0x329ce8'], ['0x32da68', 'pop.w', '{r4, r5, r7, lr}'], ['0x32da6c', 'b.w', '#0x32d5e4'], ['0x32da70', 'cmp', 'r3, #2'], ['0x32da72', 'bne', '#0x32da96'], ['0x32da74', 'movs', 'r0, #0x2e'], ['0x32da76', 'bl', '#0x329ce8']], [['0x32da54', 'cmp', 'r0, #0'], ['0x32da56', 'beq', '#0x32da82'], ['0x32da58', 'movs', 'r3, #0x10'], ['0x32da5a', 'str', 'r3, [r4, #0x10]'], ['0x32da5c', 'ldr', 'r3, [r4, #8]'], ['0x32da5e', 'cmp', 'r3, #1'], ['0x32da60', 'bne', '#0x32da70'], ['0x32da62', 'movs', 'r0, #0x2d'], ['0x32da64', 'bl', '#0x329ce8'], ['0x32da68', 'pop.w', '{r4, r5, r7, lr}'], ['0x32da6c', 'b.w', '#0x32d5e4'], ['0x32da70', 'cmp', 'r3, #2'], ['0x32da72', 'bne', '#0x32da96'], ['0x32da74', 'movs', 'r0, #0x2e'], ['0x32da76', 'bl', '#0x329ce8']]]}
- {'site': '0x32dbf6', 'target': '0x32a540', 'contexts': [[['0x32dbd6', 'sub', 'sp, #0x14'], ['0x32dbd8', 'ldr', 'r4, [pc, #0x70]'], ['0x32dbda', 'movs', 'r3, #0x17'], ['0x32dbdc', 'add', 'r7, sp, #0'], ['0x32dbde', 'ldr', 'r0, [r4]'], ['0x32dbe0', 'str', 'r3, [r0, #0x10]'], ['0x32dbe2', 'adds', 'r0, #0x84'], ['0x32dbe4', 'bl', '#0x32a216'], ['0x32dbe8', 'ldr', 'r0, [r4]'], ['0x32dbea', 'adds', 'r0, #0x18'], ['0x32dbec', 'bl', '#0x32a51e'], ['0x32dbf0', 'str', 'r0, [r7, #0xc]'], ['0x32dbf2', 'ldr', 'r0, [r4]'], ['0x32dbf4', 'adds', 'r0, #0x18'], ['0x32dbf6', 'bl', '#0x32a540']], [['0x32dbd4', 'push', '{r4, r7, lr}'], ['0x32dbd6', 'sub', 'sp, #0x14'], ['0x32dbd8', 'ldr', 'r4, [pc, #0x70]'], ['0x32dbda', 'movs', 'r3, #0x17'], ['0x32dbdc', 'add', 'r7, sp, #0'], ['0x32dbde', 'ldr', 'r0, [r4]'], ['0x32dbe0', 'str', 'r3, [r0, #0x10]'], ['0x32dbe2', 'adds', 'r0, #0x84'], ['0x32dbe4', 'bl', '#0x32a216'], ['0x32dbe8', 'ldr', 'r0, [r4]'], ['0x32dbea', 'adds', 'r0, #0x18'], ['0x32dbec', 'bl', '#0x32a51e'], ['0x32dbf0', 'str', 'r0, [r7, #0xc]'], ['0x32dbf2', 'ldr', 'r0, [r4]'], ['0x32dbf4', 'adds', 'r0, #0x18'], ['0x32dbf6', 'bl', '#0x32a540']]]}
- {'site': '0x32dc02', 'target': '0x32a076', 'contexts': [[['0x32dbe2', 'adds', 'r0, #0x84'], ['0x32dbe4', 'bl', '#0x32a216'], ['0x32dbe8', 'ldr', 'r0, [r4]'], ['0x32dbea', 'adds', 'r0, #0x18'], ['0x32dbec', 'bl', '#0x32a51e'], ['0x32dbf0', 'str', 'r0, [r7, #0xc]'], ['0x32dbf2', 'ldr', 'r0, [r4]'], ['0x32dbf4', 'adds', 'r0, #0x18'], ['0x32dbf6', 'bl', '#0x32a540'], ['0x32dbfa', 'str', 'r0, [r7, #8]'], ['0x32dbfc', 'b', '#0x32dc32'], ['0x32dbfe', 'add.w', 'r0, r7, #0xc'], ['0x32dc02', 'bl', '#0x32a076']], [['0x32dbe0', 'str', 'r3, [r0, #0x10]'], ['0x32dbe2', 'adds', 'r0, #0x84'], ['0x32dbe4', 'bl', '#0x32a216'], ['0x32dbe8', 'ldr', 'r0, [r4]'], ['0x32dbea', 'adds', 'r0, #0x18'], ['0x32dbec', 'bl', '#0x32a51e'], ['0x32dbf0', 'str', 'r0, [r7, #0xc]'], ['0x32dbf2', 'ldr', 'r0, [r4]'], ['0x32dbf4', 'adds', 'r0, #0x18'], ['0x32dbf6', 'bl', '#0x32a540'], ['0x32dbfa', 'str', 'r0, [r7, #8]'], ['0x32dbfc', 'b', '#0x32dc32'], ['0x32dbfe', 'add.w', 'r0, r7, #0xc'], ['0x32dc02', 'bl', '#0x32a076']]]}
- {'site': '0x32dc3a', 'target': '0x32a066', 'contexts': [[['0x32dc1a', 'vmlal.u8', 'q11, d4, d19'], ['0x32dc1e', 'ldr', 'r0, [r7, #4]'], ['0x32dc20', 'ldr.w', 'r1, [r3, #0xa8]'], ['0x32dc24', 'bl', '#0x2eaa20'], ['0x32dc28', 'add.w', 'r0, r7, #0xc'], ['0x32dc2c', 'movs', 'r1, #0'], ['0x32dc2e', 'bl', '#0x32a080'], ['0x32dc32', 'add.w', 'r0, r7, #0xc'], ['0x32dc36', 'add.w', 'r1, r7, #8'], ['0x32dc3a', 'bl', '#0x32a066']], [['0x32dc18', 'bl', '#0x32dba4'], ['0x32dc1c', 'ldr', 'r3, [r4]'], ['0x32dc1e', 'ldr', 'r0, [r7, #4]'], ['0x32dc20', 'ldr.w', 'r1, [r3, #0xa8]'], ['0x32dc24', 'bl', '#0x2eaa20'], ['0x32dc28', 'add.w', 'r0, r7, #0xc'], ['0x32dc2c', 'movs', 'r1, #0'], ['0x32dc2e', 'bl', '#0x32a080'], ['0x32dc32', 'add.w', 'r0, r7, #0xc'], ['0x32dc36', 'add.w', 'r1, r7, #8'], ['0x32dc3a', 'bl', '#0x32a066']]]}
- {'site': '0x32dc6e', 'target': '0x329ce8', 'contexts': [[['0x32dc4e', 'lsls', 'r7, r6, #3'], ['0x32dc50', 'push', '{r4, r5, r7, lr}'], ['0x32dc52', 'mov', 'r4, r0'], ['0x32dc54', 'add', 'r7, sp, #0'], ['0x32dc56', 'mov', 'r0, r1'], ['0x32dc58', 'bl', '#0x32c2d0'], ['0x32dc5c', 'cmp', 'r0, #0'], ['0x32dc5e', 'beq', '#0x32dc8c'], ['0x32dc60', 'movs', 'r3, #0'], ['0x32dc62', 'str.w', 'r3, [r4, #0xa4]'], ['0x32dc66', 'ldr', 'r3, [r4, #8]'], ['0x32dc68', 'cmp', 'r3, #3'], ['0x32dc6a', 'bne', '#0x32dc7a'], ['0x32dc6c', 'movs', 'r0, #0x46'], ['0x32dc6e', 'bl', '#0x329ce8']], [['0x32dc4c', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32dc4e', 'lsls', 'r7, r6, #3'], ['0x32dc50', 'push', '{r4, r5, r7, lr}'], ['0x32dc52', 'mov', 'r4, r0'], ['0x32dc54', 'add', 'r7, sp, #0'], ['0x32dc56', 'mov', 'r0, r1'], ['0x32dc58', 'bl', '#0x32c2d0'], ['0x32dc5c', 'cmp', 'r0, #0'], ['0x32dc5e', 'beq', '#0x32dc8c'], ['0x32dc60', 'movs', 'r3, #0'], ['0x32dc62', 'str.w', 'r3, [r4, #0xa4]'], ['0x32dc66', 'ldr', 'r3, [r4, #8]'], ['0x32dc68', 'cmp', 'r3, #3'], ['0x32dc6a', 'bne', '#0x32dc7a'], ['0x32dc6c', 'movs', 'r0, #0x46'], ['0x32dc6e', 'bl', '#0x329ce8']]]}
- {'site': '0x32dc80', 'target': '0x329ce8', 'contexts': [[['0x32dc60', 'movs', 'r3, #0'], ['0x32dc62', 'str.w', 'r3, [r4, #0xa4]'], ['0x32dc66', 'ldr', 'r3, [r4, #8]'], ['0x32dc68', 'cmp', 'r3, #3'], ['0x32dc6a', 'bne', '#0x32dc7a'], ['0x32dc6c', 'movs', 'r0, #0x46'], ['0x32dc6e', 'bl', '#0x329ce8'], ['0x32dc72', 'pop.w', '{r4, r5, r7, lr}'], ['0x32dc76', 'b.w', '#0x329fc4'], ['0x32dc7a', 'cmp', 'r3, #4'], ['0x32dc7c', 'bne', '#0x32dca0'], ['0x32dc7e', 'movs', 'r0, #0x47'], ['0x32dc80', 'bl', '#0x329ce8']], [['0x32dc5e', 'beq', '#0x32dc8c'], ['0x32dc60', 'movs', 'r3, #0'], ['0x32dc62', 'str.w', 'r3, [r4, #0xa4]'], ['0x32dc66', 'ldr', 'r3, [r4, #8]'], ['0x32dc68', 'cmp', 'r3, #3'], ['0x32dc6a', 'bne', '#0x32dc7a'], ['0x32dc6c', 'movs', 'r0, #0x46'], ['0x32dc6e', 'bl', '#0x329ce8'], ['0x32dc72', 'pop.w', '{r4, r5, r7, lr}'], ['0x32dc76', 'b.w', '#0x329fc4'], ['0x32dc7a', 'cmp', 'r3, #4'], ['0x32dc7c', 'bne', '#0x32dca0'], ['0x32dc7e', 'movs', 'r0, #0x47'], ['0x32dc80', 'bl', '#0x329ce8']]]}
- {'site': '0x32dcd0', 'target': '0x32a540', 'contexts': [[['0x32dcb0', 'ldr', 'r3, [r3, #8]'], ['0x32dcb2', 'cbnz', 'r3, #0x32dcb8'], ['0x32dcb4', 'bl', '#0x329f20'], ['0x32dcb8', 'ldr', 'r0, [r5]'], ['0x32dcba', 'movs', 'r3, #4'], ['0x32dcbc', 'str', 'r3, [r0, #8]'], ['0x32dcbe', 'str', 'r3, [r0, #0xc]'], ['0x32dcc0', 'cbnz', 'r4, #0x32dcfc'], ['0x32dcc2', 'adds', 'r0, #0x18'], ['0x32dcc4', 'bl', '#0x32a51e'], ['0x32dcc8', 'ldr', 'r3, [pc, #0x44]'], ['0x32dcca', 'str', 'r0, [r7, #4]'], ['0x32dccc', 'ldr', 'r0, [r3]'], ['0x32dcce', 'adds', 'r0, #0x18'], ['0x32dcd0', 'bl', '#0x32a540']], [['0x32dcae', 'ldr', 'r3, [r5]'], ['0x32dcb0', 'ldr', 'r3, [r3, #8]'], ['0x32dcb2', 'cbnz', 'r3, #0x32dcb8'], ['0x32dcb4', 'bl', '#0x329f20'], ['0x32dcb8', 'ldr', 'r0, [r5]'], ['0x32dcba', 'movs', 'r3, #4'], ['0x32dcbc', 'str', 'r3, [r0, #8]'], ['0x32dcbe', 'str', 'r3, [r0, #0xc]'], ['0x32dcc0', 'cbnz', 'r4, #0x32dcfc'], ['0x32dcc2', 'adds', 'r0, #0x18'], ['0x32dcc4', 'bl', '#0x32a51e'], ['0x32dcc8', 'ldr', 'r3, [pc, #0x44]'], ['0x32dcca', 'str', 'r0, [r7, #4]'], ['0x32dccc', 'ldr', 'r0, [r3]'], ['0x32dcce', 'adds', 'r0, #0x18'], ['0x32dcd0', 'bl', '#0x32a540']]]}
- {'site': '0x32dcda', 'target': '0x32a076', 'contexts': [[['0x32dcba', 'movs', 'r3, #4'], ['0x32dcbc', 'str', 'r3, [r0, #8]'], ['0x32dcbe', 'str', 'r3, [r0, #0xc]'], ['0x32dcc0', 'cbnz', 'r4, #0x32dcfc'], ['0x32dcc2', 'adds', 'r0, #0x18'], ['0x32dcc4', 'bl', '#0x32a51e'], ['0x32dcc8', 'ldr', 'r3, [pc, #0x44]'], ['0x32dcca', 'str', 'r0, [r7, #4]'], ['0x32dccc', 'ldr', 'r0, [r3]'], ['0x32dcce', 'adds', 'r0, #0x18'], ['0x32dcd0', 'bl', '#0x32a540'], ['0x32dcd4', 'str', 'r0, [r7]'], ['0x32dcd6', 'b', '#0x32dce8'], ['0x32dcd8', 'adds', 'r0, r7, #4'], ['0x32dcda', 'bl', '#0x32a076']], [['0x32dcb8', 'ldr', 'r0, [r5]'], ['0x32dcba', 'movs', 'r3, #4'], ['0x32dcbc', 'str', 'r3, [r0, #8]'], ['0x32dcbe', 'str', 'r3, [r0, #0xc]'], ['0x32dcc0', 'cbnz', 'r4, #0x32dcfc'], ['0x32dcc2', 'adds', 'r0, #0x18'], ['0x32dcc4', 'bl', '#0x32a51e'], ['0x32dcc8', 'ldr', 'r3, [pc, #0x44]'], ['0x32dcca', 'str', 'r0, [r7, #4]'], ['0x32dccc', 'ldr', 'r0, [r3]'], ['0x32dcce', 'adds', 'r0, #0x18'], ['0x32dcd0', 'bl', '#0x32a540'], ['0x32dcd4', 'str', 'r0, [r7]'], ['0x32dcd6', 'b', '#0x32dce8'], ['0x32dcd8', 'adds', 'r0, r7, #4'], ['0x32dcda', 'bl', '#0x32a076']]]}
- {'site': '0x32dcec', 'target': '0x32a066', 'contexts': [[['0x32dccc', 'ldr', 'r0, [r3]'], ['0x32dcce', 'adds', 'r0, #0x18'], ['0x32dcd0', 'bl', '#0x32a540'], ['0x32dcd4', 'str', 'r0, [r7]'], ['0x32dcd6', 'b', '#0x32dce8'], ['0x32dcd8', 'adds', 'r0, r7, #4'], ['0x32dcda', 'bl', '#0x32a076'], ['0x32dcde', 'ldr', 'r1, [r0]'], ['0x32dce0', 'cbnz', 'r1, #0x32dcf6'], ['0x32dce2', 'adds', 'r0, r7, #4'], ['0x32dce4', 'bl', '#0x32a080'], ['0x32dce8', 'adds', 'r0, r7, #4'], ['0x32dcea', 'mov', 'r1, r7'], ['0x32dcec', 'bl', '#0x32a066']], [['0x32dcca', 'str', 'r0, [r7, #4]'], ['0x32dccc', 'ldr', 'r0, [r3]'], ['0x32dcce', 'adds', 'r0, #0x18'], ['0x32dcd0', 'bl', '#0x32a540'], ['0x32dcd4', 'str', 'r0, [r7]'], ['0x32dcd6', 'b', '#0x32dce8'], ['0x32dcd8', 'adds', 'r0, r7, #4'], ['0x32dcda', 'bl', '#0x32a076'], ['0x32dcde', 'ldr', 'r1, [r0]'], ['0x32dce0', 'cbnz', 'r1, #0x32dcf6'], ['0x32dce2', 'adds', 'r0, r7, #4'], ['0x32dce4', 'bl', '#0x32a080'], ['0x32dce8', 'adds', 'r0, r7, #4'], ['0x32dcea', 'mov', 'r1, r7'], ['0x32dcec', 'bl', '#0x32a066']]]}
- {'site': '0x32dcfe', 'target': '0x329ce8', 'contexts': [[['0x32dcde', 'ldr', 'r1, [r0]'], ['0x32dce0', 'cbnz', 'r1, #0x32dcf6'], ['0x32dce2', 'adds', 'r0, r7, #4'], ['0x32dce4', 'bl', '#0x32a080'], ['0x32dce8', 'adds', 'r0, r7, #4'], ['0x32dcea', 'mov', 'r1, r7'], ['0x32dcec', 'bl', '#0x32a066'], ['0x32dcf0', 'cmp', 'r0, #0'], ['0x32dcf2', 'bne', '#0x32dcd8'], ['0x32dcf4', 'b', '#0x32dd04'], ['0x32dcf6', 'bl', '#0x32dbd4'], ['0x32dcfa', 'b', '#0x32dd08'], ['0x32dcfc', 'movs', 'r0, #0x41'], ['0x32dcfe', 'bl', '#0x329ce8']], [['0x32dcdc', 'vst1.32', '{d22[0]}, [ip], r1'], ['0x32dce0', 'cbnz', 'r1, #0x32dcf6'], ['0x32dce2', 'adds', 'r0, r7, #4'], ['0x32dce4', 'bl', '#0x32a080'], ['0x32dce8', 'adds', 'r0, r7, #4'], ['0x32dcea', 'mov', 'r1, r7'], ['0x32dcec', 'bl', '#0x32a066'], ['0x32dcf0', 'cmp', 'r0, #0'], ['0x32dcf2', 'bne', '#0x32dcd8'], ['0x32dcf4', 'b', '#0x32dd04'], ['0x32dcf6', 'bl', '#0x32dbd4'], ['0x32dcfa', 'b', '#0x32dd08'], ['0x32dcfc', 'movs', 'r0, #0x41'], ['0x32dcfe', 'bl', '#0x329ce8']]]}
- {'site': '0x32dd22', 'target': '0x329ce8', 'contexts': [[['0x32dd02', 'b', '#0x32dd08'], ['0x32dd04', 'bl', '#0x329f74'], ['0x32dd08', 'add.w', 'r7, r7, #8'], ['0x32dd0c', 'mov', 'sp, r7'], ['0x32dd0e', 'pop', '{r4, r5, r7, pc}'], ['0x32dd10', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32dd12', 'lsls', 'r7, r6, #3'], ['0x32dd14', 'push', '{r4, r5, r6, r7, lr}'], ['0x32dd16', 'sub', 'sp, #0xc'], ['0x32dd18', 'ldr', 'r4, [pc, #0xac]'], ['0x32dd1a', 'mov', 'r6, r0'], ['0x32dd1c', 'add', 'r7, sp, #8'], ['0x32dd1e', 'movs', 'r0, #0x3d'], ['0x32dd20', 'mov', 'r5, r4'], ['0x32dd22', 'bl', '#0x329ce8']], []]}
- {'site': '0x32ddf6', 'target': '0x32a540', 'contexts': [[['0x32ddd6', 'sub', 'sp, #0x14'], ['0x32ddd8', 'ldr', 'r4, [pc, #0x70]'], ['0x32ddda', 'movs', 'r3, #0x15'], ['0x32dddc', 'add', 'r7, sp, #0'], ['0x32ddde', 'ldr', 'r0, [r4]'], ['0x32dde0', 'str', 'r3, [r0, #0x10]'], ['0x32dde2', 'adds', 'r0, #0x84'], ['0x32dde4', 'bl', '#0x32a216'], ['0x32dde8', 'ldr', 'r0, [r4]'], ['0x32ddea', 'adds', 'r0, #0x18'], ['0x32ddec', 'bl', '#0x32a51e'], ['0x32ddf0', 'str', 'r0, [r7, #0xc]'], ['0x32ddf2', 'ldr', 'r0, [r4]'], ['0x32ddf4', 'adds', 'r0, #0x18'], ['0x32ddf6', 'bl', '#0x32a540']], [['0x32ddd4', 'push', '{r4, r7, lr}'], ['0x32ddd6', 'sub', 'sp, #0x14'], ['0x32ddd8', 'ldr', 'r4, [pc, #0x70]'], ['0x32ddda', 'movs', 'r3, #0x15'], ['0x32dddc', 'add', 'r7, sp, #0'], ['0x32ddde', 'ldr', 'r0, [r4]'], ['0x32dde0', 'str', 'r3, [r0, #0x10]'], ['0x32dde2', 'adds', 'r0, #0x84'], ['0x32dde4', 'bl', '#0x32a216'], ['0x32dde8', 'ldr', 'r0, [r4]'], ['0x32ddea', 'adds', 'r0, #0x18'], ['0x32ddec', 'bl', '#0x32a51e'], ['0x32ddf0', 'str', 'r0, [r7, #0xc]'], ['0x32ddf2', 'ldr', 'r0, [r4]'], ['0x32ddf4', 'adds', 'r0, #0x18'], ['0x32ddf6', 'bl', '#0x32a540']]]}
- {'site': '0x32de02', 'target': '0x32a076', 'contexts': [[['0x32dde2', 'adds', 'r0, #0x84'], ['0x32dde4', 'bl', '#0x32a216'], ['0x32dde8', 'ldr', 'r0, [r4]'], ['0x32ddea', 'adds', 'r0, #0x18'], ['0x32ddec', 'bl', '#0x32a51e'], ['0x32ddf0', 'str', 'r0, [r7, #0xc]'], ['0x32ddf2', 'ldr', 'r0, [r4]'], ['0x32ddf4', 'adds', 'r0, #0x18'], ['0x32ddf6', 'bl', '#0x32a540'], ['0x32ddfa', 'str', 'r0, [r7, #8]'], ['0x32ddfc', 'b', '#0x32de32'], ['0x32ddfe', 'add.w', 'r0, r7, #0xc'], ['0x32de02', 'bl', '#0x32a076']], [['0x32dde0', 'str', 'r3, [r0, #0x10]'], ['0x32dde2', 'adds', 'r0, #0x84'], ['0x32dde4', 'bl', '#0x32a216'], ['0x32dde8', 'ldr', 'r0, [r4]'], ['0x32ddea', 'adds', 'r0, #0x18'], ['0x32ddec', 'bl', '#0x32a51e'], ['0x32ddf0', 'str', 'r0, [r7, #0xc]'], ['0x32ddf2', 'ldr', 'r0, [r4]'], ['0x32ddf4', 'adds', 'r0, #0x18'], ['0x32ddf6', 'bl', '#0x32a540'], ['0x32ddfa', 'str', 'r0, [r7, #8]'], ['0x32ddfc', 'b', '#0x32de32'], ['0x32ddfe', 'add.w', 'r0, r7, #0xc'], ['0x32de02', 'bl', '#0x32a076']]]}
- {'site': '0x32de3a', 'target': '0x32a066', 'contexts': [[['0x32de1a', 'cdp2', 'p8, #0xc, c6, c4, c3, #1'], ['0x32de1e', 'ldr', 'r0, [r7, #4]'], ['0x32de20', 'ldr.w', 'r1, [r3, #0xa4]'], ['0x32de24', 'bl', '#0x2eaa74'], ['0x32de28', 'add.w', 'r0, r7, #0xc'], ['0x32de2c', 'movs', 'r1, #0'], ['0x32de2e', 'bl', '#0x32a080'], ['0x32de32', 'add.w', 'r0, r7, #0xc'], ['0x32de36', 'add.w', 'r1, r7, #8'], ['0x32de3a', 'bl', '#0x32a066']], [['0x32de18', 'bl', '#0x32dba4'], ['0x32de1c', 'ldr', 'r3, [r4]'], ['0x32de1e', 'ldr', 'r0, [r7, #4]'], ['0x32de20', 'ldr.w', 'r1, [r3, #0xa4]'], ['0x32de24', 'bl', '#0x2eaa74'], ['0x32de28', 'add.w', 'r0, r7, #0xc'], ['0x32de2c', 'movs', 'r1, #0'], ['0x32de2e', 'bl', '#0x32a080'], ['0x32de32', 'add.w', 'r0, r7, #0xc'], ['0x32de36', 'add.w', 'r1, r7, #8'], ['0x32de3a', 'bl', '#0x32a066']]]}
- {'site': '0x32de6e', 'target': '0x329ce8', 'contexts': [[['0x32de4e', 'lsls', 'r7, r6, #3'], ['0x32de50', 'push', '{r4, r5, r7, lr}'], ['0x32de52', 'mov', 'r4, r0'], ['0x32de54', 'add', 'r7, sp, #0'], ['0x32de56', 'mov', 'r0, r1'], ['0x32de58', 'bl', '#0x32c2d0'], ['0x32de5c', 'cmp', 'r0, #0'], ['0x32de5e', 'beq', '#0x32de8c'], ['0x32de60', 'movs', 'r3, #0'], ['0x32de62', 'str.w', 'r3, [r4, #0xa8]'], ['0x32de66', 'ldr', 'r3, [r4, #8]'], ['0x32de68', 'cmp', 'r3, #4'], ['0x32de6a', 'bne', '#0x32de7a'], ['0x32de6c', 'movs', 'r0, #0x49'], ['0x32de6e', 'bl', '#0x329ce8']], [['0x32de4c', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32de4e', 'lsls', 'r7, r6, #3'], ['0x32de50', 'push', '{r4, r5, r7, lr}'], ['0x32de52', 'mov', 'r4, r0'], ['0x32de54', 'add', 'r7, sp, #0'], ['0x32de56', 'mov', 'r0, r1'], ['0x32de58', 'bl', '#0x32c2d0'], ['0x32de5c', 'cmp', 'r0, #0'], ['0x32de5e', 'beq', '#0x32de8c'], ['0x32de60', 'movs', 'r3, #0'], ['0x32de62', 'str.w', 'r3, [r4, #0xa8]'], ['0x32de66', 'ldr', 'r3, [r4, #8]'], ['0x32de68', 'cmp', 'r3, #4'], ['0x32de6a', 'bne', '#0x32de7a'], ['0x32de6c', 'movs', 'r0, #0x49'], ['0x32de6e', 'bl', '#0x329ce8']]]}
- {'site': '0x32de80', 'target': '0x329ce8', 'contexts': [[['0x32de60', 'movs', 'r3, #0'], ['0x32de62', 'str.w', 'r3, [r4, #0xa8]'], ['0x32de66', 'ldr', 'r3, [r4, #8]'], ['0x32de68', 'cmp', 'r3, #4'], ['0x32de6a', 'bne', '#0x32de7a'], ['0x32de6c', 'movs', 'r0, #0x49'], ['0x32de6e', 'bl', '#0x329ce8'], ['0x32de72', 'pop.w', '{r4, r5, r7, lr}'], ['0x32de76', 'b.w', '#0x329f74'], ['0x32de7a', 'cmp', 'r3, #3'], ['0x32de7c', 'bne', '#0x32dea0'], ['0x32de7e', 'movs', 'r0, #0x4a'], ['0x32de80', 'bl', '#0x329ce8']], [['0x32de5e', 'beq', '#0x32de8c'], ['0x32de60', 'movs', 'r3, #0'], ['0x32de62', 'str.w', 'r3, [r4, #0xa8]'], ['0x32de66', 'ldr', 'r3, [r4, #8]'], ['0x32de68', 'cmp', 'r3, #4'], ['0x32de6a', 'bne', '#0x32de7a'], ['0x32de6c', 'movs', 'r0, #0x49'], ['0x32de6e', 'bl', '#0x329ce8'], ['0x32de72', 'pop.w', '{r4, r5, r7, lr}'], ['0x32de76', 'b.w', '#0x329f74'], ['0x32de7a', 'cmp', 'r3, #3'], ['0x32de7c', 'bne', '#0x32dea0'], ['0x32de7e', 'movs', 'r0, #0x4a'], ['0x32de80', 'bl', '#0x329ce8']]]}
- {'site': '0x32e150', 'target': '0x32a540', 'contexts': [[['0x32e130', 'ldr', 'r3, [r3, #8]'], ['0x32e132', 'cbnz', 'r3, #0x32e138'], ['0x32e134', 'bl', '#0x329f20'], ['0x32e138', 'ldr', 'r0, [r5]'], ['0x32e13a', 'movs', 'r3, #3'], ['0x32e13c', 'str', 'r3, [r0, #8]'], ['0x32e13e', 'str', 'r3, [r0, #0xc]'], ['0x32e140', 'cbnz', 'r4, #0x32e17c'], ['0x32e142', 'adds', 'r0, #0x18'], ['0x32e144', 'bl', '#0x32a51e'], ['0x32e148', 'ldr', 'r3, [pc, #0x44]'], ['0x32e14a', 'str', 'r0, [r7, #4]'], ['0x32e14c', 'ldr', 'r0, [r3]'], ['0x32e14e', 'adds', 'r0, #0x18'], ['0x32e150', 'bl', '#0x32a540']], [['0x32e12e', 'ldr', 'r3, [r5]'], ['0x32e130', 'ldr', 'r3, [r3, #8]'], ['0x32e132', 'cbnz', 'r3, #0x32e138'], ['0x32e134', 'bl', '#0x329f20'], ['0x32e138', 'ldr', 'r0, [r5]'], ['0x32e13a', 'movs', 'r3, #3'], ['0x32e13c', 'str', 'r3, [r0, #8]'], ['0x32e13e', 'str', 'r3, [r0, #0xc]'], ['0x32e140', 'cbnz', 'r4, #0x32e17c'], ['0x32e142', 'adds', 'r0, #0x18'], ['0x32e144', 'bl', '#0x32a51e'], ['0x32e148', 'ldr', 'r3, [pc, #0x44]'], ['0x32e14a', 'str', 'r0, [r7, #4]'], ['0x32e14c', 'ldr', 'r0, [r3]'], ['0x32e14e', 'adds', 'r0, #0x18'], ['0x32e150', 'bl', '#0x32a540']]]}
- {'site': '0x32e15a', 'target': '0x32a076', 'contexts': [[['0x32e13a', 'movs', 'r3, #3'], ['0x32e13c', 'str', 'r3, [r0, #8]'], ['0x32e13e', 'str', 'r3, [r0, #0xc]'], ['0x32e140', 'cbnz', 'r4, #0x32e17c'], ['0x32e142', 'adds', 'r0, #0x18'], ['0x32e144', 'bl', '#0x32a51e'], ['0x32e148', 'ldr', 'r3, [pc, #0x44]'], ['0x32e14a', 'str', 'r0, [r7, #4]'], ['0x32e14c', 'ldr', 'r0, [r3]'], ['0x32e14e', 'adds', 'r0, #0x18'], ['0x32e150', 'bl', '#0x32a540'], ['0x32e154', 'str', 'r0, [r7]'], ['0x32e156', 'b', '#0x32e168'], ['0x32e158', 'adds', 'r0, r7, #4'], ['0x32e15a', 'bl', '#0x32a076']], [['0x32e138', 'ldr', 'r0, [r5]'], ['0x32e13a', 'movs', 'r3, #3'], ['0x32e13c', 'str', 'r3, [r0, #8]'], ['0x32e13e', 'str', 'r3, [r0, #0xc]'], ['0x32e140', 'cbnz', 'r4, #0x32e17c'], ['0x32e142', 'adds', 'r0, #0x18'], ['0x32e144', 'bl', '#0x32a51e'], ['0x32e148', 'ldr', 'r3, [pc, #0x44]'], ['0x32e14a', 'str', 'r0, [r7, #4]'], ['0x32e14c', 'ldr', 'r0, [r3]'], ['0x32e14e', 'adds', 'r0, #0x18'], ['0x32e150', 'bl', '#0x32a540'], ['0x32e154', 'str', 'r0, [r7]'], ['0x32e156', 'b', '#0x32e168'], ['0x32e158', 'adds', 'r0, r7, #4'], ['0x32e15a', 'bl', '#0x32a076']]]}
- {'site': '0x32e16c', 'target': '0x32a066', 'contexts': [[['0x32e14c', 'ldr', 'r0, [r3]'], ['0x32e14e', 'adds', 'r0, #0x18'], ['0x32e150', 'bl', '#0x32a540'], ['0x32e154', 'str', 'r0, [r7]'], ['0x32e156', 'b', '#0x32e168'], ['0x32e158', 'adds', 'r0, r7, #4'], ['0x32e15a', 'bl', '#0x32a076'], ['0x32e15e', 'ldr', 'r1, [r0]'], ['0x32e160', 'cbnz', 'r1, #0x32e176'], ['0x32e162', 'adds', 'r0, r7, #4'], ['0x32e164', 'bl', '#0x32a080'], ['0x32e168', 'adds', 'r0, r7, #4'], ['0x32e16a', 'mov', 'r1, r7'], ['0x32e16c', 'bl', '#0x32a066']], [['0x32e14a', 'str', 'r0, [r7, #4]'], ['0x32e14c', 'ldr', 'r0, [r3]'], ['0x32e14e', 'adds', 'r0, #0x18'], ['0x32e150', 'bl', '#0x32a540'], ['0x32e154', 'str', 'r0, [r7]'], ['0x32e156', 'b', '#0x32e168'], ['0x32e158', 'adds', 'r0, r7, #4'], ['0x32e15a', 'bl', '#0x32a076'], ['0x32e15e', 'ldr', 'r1, [r0]'], ['0x32e160', 'cbnz', 'r1, #0x32e176'], ['0x32e162', 'adds', 'r0, r7, #4'], ['0x32e164', 'bl', '#0x32a080'], ['0x32e168', 'adds', 'r0, r7, #4'], ['0x32e16a', 'mov', 'r1, r7'], ['0x32e16c', 'bl', '#0x32a066']]]}
- {'site': '0x32e17e', 'target': '0x329ce8', 'contexts': [[['0x32e15e', 'ldr', 'r1, [r0]'], ['0x32e160', 'cbnz', 'r1, #0x32e176'], ['0x32e162', 'adds', 'r0, r7, #4'], ['0x32e164', 'bl', '#0x32a080'], ['0x32e168', 'adds', 'r0, r7, #4'], ['0x32e16a', 'mov', 'r1, r7'], ['0x32e16c', 'bl', '#0x32a066'], ['0x32e170', 'cmp', 'r0, #0'], ['0x32e172', 'bne', '#0x32e158'], ['0x32e174', 'b', '#0x32e184'], ['0x32e176', 'bl', '#0x32ddd4'], ['0x32e17a', 'b', '#0x32e188'], ['0x32e17c', 'movs', 'r0, #0x3c'], ['0x32e17e', 'bl', '#0x329ce8']], [['0x32e15c', 'vmlal.u8', 'q3, d12, d1'], ['0x32e160', 'cbnz', 'r1, #0x32e176'], ['0x32e162', 'adds', 'r0, r7, #4'], ['0x32e164', 'bl', '#0x32a080'], ['0x32e168', 'adds', 'r0, r7, #4'], ['0x32e16a', 'mov', 'r1, r7'], ['0x32e16c', 'bl', '#0x32a066'], ['0x32e170', 'cmp', 'r0, #0'], ['0x32e172', 'bne', '#0x32e158'], ['0x32e174', 'b', '#0x32e184'], ['0x32e176', 'bl', '#0x32ddd4'], ['0x32e17a', 'b', '#0x32e188'], ['0x32e17c', 'movs', 'r0, #0x3c'], ['0x32e17e', 'bl', '#0x329ce8']]]}
- {'site': '0x32e1a0', 'target': '0x329ce8', 'contexts': [[['0x32e180', 'ldc2', 'p0, c14, [r3, #4]!'], ['0x32e184', 'bl', '#0x329fc4'], ['0x32e188', 'add.w', 'r7, r7, #8'], ['0x32e18c', 'mov', 'sp, r7'], ['0x32e18e', 'pop', '{r4, r5, r7, pc}'], ['0x32e190', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32e192', 'lsls', 'r7, r6, #3'], ['0x32e194', 'push', '{r4, r5, r6, r7, lr}'], ['0x32e196', 'sub', 'sp, #0xc'], ['0x32e198', 'ldr', 'r5, [pc, #0x9c]'], ['0x32e19a', 'mov', 'r6, r0'], ['0x32e19c', 'add', 'r7, sp, #8'], ['0x32e19e', 'movs', 'r0, #0x38'], ['0x32e1a0', 'bl', '#0x329ce8']], [['0x32e17e', 'bl', '#0x329ce8'], ['0x32e182', 'b', '#0x32e188'], ['0x32e184', 'bl', '#0x329fc4'], ['0x32e188', 'add.w', 'r7, r7, #8'], ['0x32e18c', 'mov', 'sp, r7'], ['0x32e18e', 'pop', '{r4, r5, r7, pc}'], ['0x32e190', 'ldrh', 'r0, [r1, #0x1e]'], ['0x32e192', 'lsls', 'r7, r6, #3'], ['0x32e194', 'push', '{r4, r5, r6, r7, lr}'], ['0x32e196', 'sub', 'sp, #0xc'], ['0x32e198', 'ldr', 'r5, [pc, #0x9c]'], ['0x32e19a', 'mov', 'r6, r0'], ['0x32e19c', 'add', 'r7, sp, #8'], ['0x32e19e', 'movs', 'r0, #0x38'], ['0x32e1a0', 'bl', '#0x329ce8']]]}
- {'site': '0x49e4ea', 'target': '0x32f688', 'contexts': [[['0x49e4ca', 'ldrb', 'r6, [r3, r2]'], ['0x49e4cc', 'mov', 'r0, r6'], ['0x49e4ce', 'bl', '#0x33006c'], ['0x49e4d2', 'movs', 'r3, #0'], ['0x49e4d4', 'str', 'r3, [sp, #8]'], ['0x49e4d6', 'movs', 'r1, #0xe'], ['0x49e4d8', 'ldr', 'r3, [pc, #0x54]'], ['0x49e4da', 'movw', 'r2, #0x5bf'], ['0x49e4de', 'str', 'r6, [sp]'], ['0x49e4e0', 'add', 'r3, pc'], ['0x49e4e2', 'str', 'r0, [sp, #4]'], ['0x49e4e4', 'mov', 'r0, r4'], ['0x49e4e6', 'bl', '#0x352c14'], ['0x49e4ea', 'bl', '#0x32f688']], [['0x49e4c8', 'add', 'r3, pc'], ['0x49e4ca', 'ldrb', 'r6, [r3, r2]'], ['0x49e4cc', 'mov', 'r0, r6'], ['0x49e4ce', 'bl', '#0x33006c'], ['0x49e4d2', 'movs', 'r3, #0'], ['0x49e4d4', 'str', 'r3, [sp, #8]'], ['0x49e4d6', 'movs', 'r1, #0xe'], ['0x49e4d8', 'ldr', 'r3, [pc, #0x54]'], ['0x49e4da', 'movw', 'r2, #0x5bf'], ['0x49e4de', 'str', 'r6, [sp]'], ['0x49e4e0', 'add', 'r3, pc'], ['0x49e4e2', 'str', 'r0, [sp, #4]'], ['0x49e4e4', 'mov', 'r0, r4'], ['0x49e4e6', 'bl', '#0x352c14'], ['0x49e4ea', 'bl', '#0x32f688']]]}
- {'site': '0x5834e4', 'target': '0x312e40', 'contexts': [[['0x5834c4', 'str', 'r2, [r2, r4]'], ['0x5834c6', 'str', 'r5, [r2, r4]'], ['0x5834c8', 'str', 'r1, [r2, r5]'], ['0x5834ca', 'str', 'r1, [r2, r5]'], ['0x5834cc', 'adds', 'r0, r3, #0'], ['0x5834ce', 'str', 'r1, [r2, r5]'], ['0x5834d0', 'str', 'r1, [r2, r5]'], ['0x5834d2', 'subs', 'r2, #0x51'], ['0x5834d4', 'tst', 'r6, r7'], ['0x5834d6', 'lsls', 'r3, r1, #1'], ['0x5834d8', 'bl', '#0x30456c'], ['0x5834dc', 'b', '#0x583580'], ['0x5834de', 'bl', '#0x329014'], ['0x5834e2', 'b', '#0x583580'], ['0x5834e4', 'bl', '#0x312e40']], [['0x5834c2', 'str', 'r7, [r1, r4]'], ['0x5834c4', 'str', 'r2, [r2, r4]'], ['0x5834c6', 'str', 'r5, [r2, r4]'], ['0x5834c8', 'str', 'r1, [r2, r5]'], ['0x5834ca', 'str', 'r1, [r2, r5]'], ['0x5834cc', 'adds', 'r0, r3, #0'], ['0x5834ce', 'str', 'r1, [r2, r5]'], ['0x5834d0', 'str', 'r1, [r2, r5]'], ['0x5834d2', 'subs', 'r2, #0x51'], ['0x5834d4', 'tst', 'r6, r7'], ['0x5834d6', 'lsls', 'r3, r1, #1'], ['0x5834d8', 'bl', '#0x30456c'], ['0x5834dc', 'b', '#0x583580'], ['0x5834de', 'bl', '#0x329014'], ['0x5834e2', 'b', '#0x583580'], ['0x5834e4', 'bl', '#0x312e40']]]}
## Next steps
Compare container initialization and search, identify insertion candidates from incoming call contexts, then validate key 8 and object provenance. Raw halfword contexts are not proven execution paths. No hardware conclusion.
