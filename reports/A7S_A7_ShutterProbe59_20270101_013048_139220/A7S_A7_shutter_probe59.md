# Probe 59 — Registry constructor and registration
Read-only hash-verified bounded Thumb traces. Stores and literal pointer tables are candidates, not proven object fields or vtables. Selector immediates are not proof of registration. IT and indirect execution remain unresolved.
## A7
- Registry global: {'address': '0x1476240', 'value': None, 'relocation_symbol': None, 'has_relocation': False}
- Startup entry candidates: ['0x494054']
### constructor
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
### lifecycle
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
### startup
- Calls: [{'site': '0x494070', 'target': '0x45250c', 'plt': None, 'kind': 'bl'}, {'site': '0x494074', 'target': '0x490f38', 'plt': None, 'kind': 'bl'}, {'site': '0x494078', 'target': '0x495578', 'plt': None, 'kind': 'bl'}, {'site': '0x49407c', 'target': '0x458490', 'plt': None, 'kind': 'bl'}, {'site': '0x494080', 'target': '0x47b8c8', 'plt': None, 'kind': 'bl'}, {'site': '0x49408c', 'target': '0x476ef4', 'plt': None, 'kind': 'bl'}, {'site': '0x494096', 'target': '0x471764', 'plt': None, 'kind': 'bl'}, {'site': '0x49409a', 'target': '0x48daa8', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x466abc', 'outside bound']]
```asm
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
### callee_0x4523b8
- Calls: [{'site': '0x4523c2', 'target': '0x44fb78', 'plt': None, 'kind': 'bl'}, {'site': '0x4523e0', 'target': '0x450c74', 'plt': None, 'kind': 'bl'}, {'site': '0x4523ec', 'target': '0x450cc0', 'plt': None, 'kind': 'bl'}, {'site': '0x4523f8', 'target': '0x450d0c', 'plt': None, 'kind': 'bl'}, {'site': '0x452404', 'target': '0x450464', 'plt': None, 'kind': 'bl'}, {'site': '0x452410', 'target': '0x45048e', 'plt': None, 'kind': 'bl'}, {'site': '0x452416', 'target': '0x45048e', 'plt': None, 'kind': 'bl'}, {'site': '0x45241c', 'target': '0x4504b8', 'plt': None, 'kind': 'bl'}, {'site': '0x452422', 'target': '0x4504e2', 'plt': None, 'kind': 'bl'}, {'site': '0x452428', 'target': '0x450510', 'plt': None, 'kind': 'bl'}, {'site': '0x452436', 'target': '0x4500a6', 'plt': None, 'kind': 'bl'}, {'site': '0x45243c', 'target': '0x4500bc', 'plt': None, 'kind': 'bl'}, {'site': '0x452442', 'target': '0x451faa', 'plt': None, 'kind': 'bl'}, {'site': '0x452448', 'target': '0x452096', 'plt': None, 'kind': 'bl'}, {'site': '0x45244e', 'target': '0x45223e', 'plt': None, 'kind': 'bl'}, {'site': '0x452454', 'target': '0x4500a6', 'plt': None, 'kind': 'bl'}, {'site': '0x45245a', 'target': '0x4500d2', 'plt': None, 'kind': 'bl'}, {'site': '0x452460', 'target': '0x4500e8', 'plt': None, 'kind': 'bl'}, {'site': '0x452466', 'target': '0x450dc0', 'plt': None, 'kind': 'bl'}, {'site': '0x452478', 'target': '0x4e9d08', 'plt': None, 'kind': 'bl'}, {'site': '0x452498', 'target': '0x192014', 'plt': {'slot': '0x13dd444', 'symbol': '_ZN13BackupManager9Bkup_ReadEiPv'}, 'kind': 'blx'}]
- Stores: [['0x4523da', 'str', 'r3, [r5], #0x18'], ['0x4523ea', 'str', 'r3, [r7, #0xc]'], ['0x4523f6', 'str', 'r3, [r7, #8]'], ['0x452402', 'str', 'r3, [r7, #4]'], ['0x45240e', 'str', 'r3, [r7]'], ['0x452432', 'str', 'r3, [r4, #0x10]'], ['0x452434', 'str', 'r6, [r4, #8]'], ['0x45246a', 'str.w', 'r6, [r4, #0xa4]'], ['0x45246e', 'str.w', 'r6, [r4, #0xa8]'], ['0x45248c', 'str', 'r3, [r7, #0x24]'], ['0x4524aa', 'strb.w', 'r3, [r4, #0xac]']]
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x4523c6', 'ldr', 'r3, [pc, #0x13c]'], 'literal': {'address': '0x452504', 'value': '0xf85a60', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf85a60', 'value': '0x452271', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a64', 'value': '0x4523a5', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a68', 'value': '0x454fbd', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a6c', 'value': '0x44f9bf', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a70', 'value': '0x6f543531', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf85a74', 'value': '0x6f6c6f70', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf85a78', 'value': '0x614d7967', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf85a7c', 'value': '0x6567616e', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x45247c', 'ldr', 'r3, [pc, #0x88]'], 'literal': {'address': '0x452508', 'value': '0xf88418', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf88418', 'value': '0x87000d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8841c', 'value': '0x87000b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88420', 'value': '0x87000c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88424', 'value': '0x87000a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf88428', 'value': '0x0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf8842c', 'value': '0xf88458', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf88430', 'value': '0x4553f1', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf88434', 'value': '0x45536d', 'relocation_symbol': '', 'has_relocation': True}]}]
- Stops: [['0x4524be', 'pop.w']]
### callee_0x44faa8
- Calls: [{'site': '0x44fabc', 'target': '0x44f9d8', 'plt': None, 'kind': 'bl'}, {'site': '0x44fac4', 'target': '0x193358', 'plt': {'slot': '0x13dda2c', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x44fab0', 'str', 'r3, [r7, #4]'], ['0x44fab2', 'str', 'r3, [r7]'], ['0x44faba', 'strh', 'r3, [r7, #4]']]
- Selector 8 immediates: [['0x44faaa', 'sub', 'sp, #8'], ['0x44fac8', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x44face', 'pop']]
### callee_0x44fb78
- Calls: []
- Stores: [['0x44fb7e', 'str', 'r2, [r0]'], ['0x44fb80', 'str', 'r1, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x44fb78', 'ldr', 'r2, [pc, #8]'], 'literal': {'address': '0x44fb84', 'value': '0xf85a30', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf85a30', 'value': '0x44f9a9', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a34', 'value': '0x44f9c5', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a38', 'value': '0x44f9b9', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a3c', 'value': '0x0', 'relocation_symbol': '__cxa_pure_virtual', 'has_relocation': True}, {'address': '0xf85a40', 'value': '0x8', 'relocation_symbol': '_ZTVN10__cxxabiv117__class_type_infoE', 'has_relocation': True}, {'address': '0xf85a44', 'value': '0xf85a48', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xf85a48', 'value': '0x74553131', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf85a4c', 'value': '0x74696c69', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x44fb82', 'pop']]
### callee_0x450c74
- Calls: [{'site': '0x450c7a', 'target': '0x450c66', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450c80', 'pop']]
### callee_0x450cc0
- Calls: [{'site': '0x450cc6', 'target': '0x450cb2', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450ccc', 'pop']]
### callee_0x450d0c
- Calls: [{'site': '0x450d12', 'target': '0x450cfe', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450d18', 'pop']]
### callee_0x450464
- Calls: [{'site': '0x45046a', 'target': '0x450456', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450470', 'pop']]
### callee_0x45048e
- Calls: [{'site': '0x450494', 'target': '0x450480', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x45049a', 'pop']]
### callee_0x4504b8
- Calls: [{'site': '0x4504be', 'target': '0x4504aa', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4504c4', 'pop']]
### callee_0x4504e2
- Calls: [{'site': '0x4504e8', 'target': '0x4504d4', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4504ee', 'pop']]
### callee_0x450510
- Calls: [{'site': '0x450516', 'target': '0x4504fc', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x45051c', 'pop']]
### callee_0x4500a6
- Calls: []
- Stores: [['0x4500a2', 'str', 'r1, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4500a4', 'pop']]
### callee_0x4500bc
- Calls: []
- Stores: [['0x4500b8', 'str', 'r1, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4500ba', 'pop']]
### callee_0x451faa
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x451f70', 'outside bound']]
### callee_0x452096
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x45205c', 'outside bound']]
### callee_0x45223e
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x452204', 'outside bound']]
### callee_0x4500d2
- Calls: []
- Stores: [['0x4500ce', 'str', 'r1, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4500d0', 'pop']]
### callee_0x4500e8
- Calls: []
- Stores: [['0x4500e4', 'str', 'r1, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4500e6', 'pop']]
### callee_0x450dc0
- Calls: [{'site': '0x450dc6', 'target': '0x450da6', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4500f6', 'outside bound']]
### callee_0x4e9d08
- Calls: [{'site': '0x4e9d1c', 'target': '0x4e974e', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9d28', 'target': '0x4e975c', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9d38', 'target': '0x4e9cf8', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9d4c', 'target': '0x1911b8', 'plt': {'slot': '0x13dcfd0', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}]
- Stores: [['0x4e9d14', 'str', 'r1, [r7, #4]'], ['0x4e9d18', 'str', 'r2, [r7]'], ['0x4e9d46', 'str', 'r3, [sp]']]
- Selector 8 immediates: [['0x4e9d0c', 'add', 'r7, sp, #8'], ['0x4e9d30', 'add.w', 'r0, r7, #8']]
- Literal candidates: [{'instruction': ['0x4e9d48', 'ldr', 'r3, [pc, #0xc]'], 'literal': {'address': '0x4e9d58', 'value': '0xabdb46', 'relocation_symbol': None, 'has_relocation': False}, 'pointed_words': [{'address': '0xabdb46', 'value': '0x113bf00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xabdb4a', 'value': '0x6f0000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xabdb4e', 'value': '0xe92d0000', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xabdb52', 'value': '0xb09241f0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xabdb56', 'value': '0xaf004604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xabdb5a', 'value': '0xf1076a40', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xabdb5e', 'value': '0xf7fc012c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xabdb62', 'value': '0x7f63fa55', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x4e9d56', 'pop']]
### callee_0x44f9d8
- Calls: [{'site': '0x44f9fe', 'target': '0x1964f8', 'plt': {'slot': '0x13de978', 'symbol': 'memcpy'}, 'kind': 'blx'}]
- Stores: [['0x44f9e2', 'str', 'r2, [r7, #4]'], ['0x44f9e6', 'strb', 'r2, [r7]'], ['0x44f9ea', 'strb', 'r2, [r7, #1]'], ['0x44f9f0', 'strb', 'r2, [r7, #2]'], ['0x44f9f4', 'strb', 'r2, [r7, #3]'], ['0x44f9f8', 'strb', 'r2, [r7, #4]'], ['0x44f9fc', 'strb', 'r3, [r7, #5]']]
- Selector 8 immediates: [['0x44f9da', 'sub', 'sp, #8'], ['0x44f9f6', 'asrs', 'r2, r3, #8'], ['0x44fa02', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x44fa08', 'pop']]
### callee_0x450c66
- Calls: [{'site': '0x450c6c', 'target': '0x450c48', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450c72', 'pop']]
### callee_0x450cb2
- Calls: [{'site': '0x450cb8', 'target': '0x450c94', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450cbe', 'pop']]
### callee_0x450cfe
- Calls: [{'site': '0x450d04', 'target': '0x450ce0', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450d0a', 'pop']]
### callee_0x450456
- Calls: [{'site': '0x45045c', 'target': '0x450448', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450462', 'pop']]
### callee_0x450480
- Calls: [{'site': '0x450486', 'target': '0x450472', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x45048c', 'pop']]
### callee_0x4504aa
- Calls: [{'site': '0x4504b0', 'target': '0x45049c', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4504b6', 'pop']]
### callee_0x4504d4
- Calls: [{'site': '0x4504da', 'target': '0x4504c6', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4504e0', 'pop']]
### callee_0x4504fc
- Calls: [{'site': '0x450502', 'target': '0x4504f0', 'plt': None, 'kind': 'bl'}, {'site': '0x450508', 'target': '0x4500f6', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x45050e', 'pop']]
### callee_0x450da6
- Calls: [{'site': '0x450db4', 'target': '0x450d6a', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450dbe', 'pop']]
### callee_0x4e974e
- Calls: []
- Stores: [['0x4e9756', 'str', 'r1, [r0]'], ['0x4e9758', 'str', 'r2, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4e975a', 'pop']]
### callee_0x4e975c
- Calls: []
- Stores: [['0x4e9762', 'str', 'r2, [r0]'], ['0x4e9766', 'str', 'r2, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4e9768', 'pop']]
### callee_0x4e9cf8
- Calls: [{'site': '0x4e9cfe', 'target': '0x4e9bfa', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4e9d04', 'pop']]
### callee_0x450c48
- Calls: [{'site': '0x450c54', 'target': '0x19320c', 'plt': {'slot': '0x13dd9c4', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x450c5e', 'target': '0x450c36', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x450c5c', 'str', 'r3, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450c64', 'pop']]
### callee_0x450c94
- Calls: [{'site': '0x450ca0', 'target': '0x19320c', 'plt': {'slot': '0x13dd9c4', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x450caa', 'target': '0x450c82', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x450ca8', 'str', 'r3, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450cb0', 'pop']]
### callee_0x450ce0
- Calls: [{'site': '0x450cec', 'target': '0x19320c', 'plt': {'slot': '0x13dd9c4', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x450cf6', 'target': '0x450cce', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x450cf4', 'str', 'r3, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450cfc', 'pop']]
### callee_0x450448
- Calls: []
- Stores: [['0x45044a', 'str', 'r2, [r0]'], ['0x450450', 'str', 'r2, [r0, #4]'], ['0x450452', 'str', 'r2, [r0, #8]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x450454', 'pop']]
### callee_0x450472
- Calls: []
- Stores: [['0x450474', 'str', 'r2, [r0]'], ['0x45047a', 'str', 'r2, [r0, #4]'], ['0x45047c', 'str', 'r2, [r0, #8]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x45047e', 'pop']]
### callee_0x45049c
- Calls: []
- Stores: [['0x45049e', 'str', 'r2, [r0]'], ['0x4504a4', 'str', 'r2, [r0, #4]'], ['0x4504a6', 'str', 'r2, [r0, #8]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4504a8', 'pop']]
### callee_0x4504c6
- Calls: []
- Stores: [['0x4504c8', 'str', 'r2, [r0]'], ['0x4504ce', 'str', 'r2, [r0, #4]'], ['0x4504d0', 'str', 'r2, [r0, #8]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4504d2', 'pop']]
### callee_0x4504f0
- Calls: []
- Stores: [['0x4504f2', 'str', 'r2, [r0]'], ['0x4504f8', 'str', 'r2, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4504fa', 'pop']]
### callee_0x4500f6
- Calls: []
- Stores: [['0x4500fa', 'str', 'r0, [r0]'], ['0x4500fc', 'str', 'r0, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x4500fe', 'pop']]
### callee_0x450d6a
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x19203c', 'outside bound']]
### callee_0x4e9bfa
- Calls: [{'site': '0x4e9c0a', 'target': '0x4e9786', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9c16', 'target': '0x4e9836', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9c5a', 'target': '0x4e979e', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9c66', 'target': '0x4e97c8', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9c76', 'target': '0x4e9774', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9c84', 'target': '0x4e9b88', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9ce8', 'target': '0x4e9846', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9c9e', 'target': '0x4e9854', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9ca4', 'target': '0x4e98de', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9cb0', 'target': '0x4e983e', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9cba', 'target': '0x4d4e9c', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9cc8', 'target': '0x4e9b88', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9c24', 'target': '0x4e983e', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9c2c', 'target': '0x4e986e', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9c36', 'target': '0x4d4e9c', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9c40', 'target': '0x4e9796', 'plt': None, 'kind': 'bl'}, {'site': '0x4e9c48', 'target': '0x4e978e', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x4e9c6e', 'str', 'r0, [r1, #-0x14]!'], ['0x4e9c8e', 'strb', 'r3, [r7, #0x1b]'], ['0x4e9c94', 'str', 'r0, [r7, #8]'], ['0x4e9cd0', 'strb', 'r3, [r7, #0x17]'], ['0x4e9cd6', 'str', 'r0, [r7, #4]'], ['0x4e9cdc', 'strb', 'r0, [r7, #0x16]']]
- Selector 8 immediates: [['0x4e9c8a', 'add.w', 'r1, r7, #8']]
- Literal candidates: []
- Stops: [['0x4e9cf4', 'pop.w']]
## A7S
- Registry global: {'address': '0xf78bc8', 'value': None, 'relocation_symbol': None, 'has_relocation': False}
- Startup entry candidates: ['0x3053f0']
### constructor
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
### lifecycle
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
### startup
- Calls: [{'site': '0x30540c', 'target': '0x32bf6c', 'plt': None, 'kind': 'bl'}, {'site': '0x305410', 'target': '0x32ee28', 'plt': None, 'kind': 'bl'}, {'site': '0x305414', 'target': '0x2f8230', 'plt': None, 'kind': 'bl'}, {'site': '0x305418', 'target': '0x32f688', 'plt': None, 'kind': 'bl'}, {'site': '0x30541c', 'target': '0x311430', 'plt': None, 'kind': 'bl'}, {'site': '0x305428', 'target': '0x2f3c94', 'plt': None, 'kind': 'bl'}, {'site': '0x305432', 'target': '0x319bc8', 'plt': None, 'kind': 'bl'}, {'site': '0x305436', 'target': '0x2f98f4', 'plt': None, 'kind': 'bl'}, {'site': '0x30543a', 'target': '0x31f64c', 'plt': None, 'kind': 'bl'}, {'site': '0x30561c', 'target': '0xe043c', 'plt': {'slot': '0xefba38', 'symbol': 'osal_reg_msg_queue_cb'}, 'kind': 'blx'}, {'site': '0x30562e', 'target': '0xdfea8', 'plt': {'slot': '0xefb874', 'symbol': 'testmode_debugPrint'}, 'kind': 'blx'}, {'site': '0x30563e', 'target': '0x3055cc', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x305624', 'str', 'r0, [sp]'], ['0x30563a', 'str', 'r3, [sp]'], ['0x30563c', 'str', 'r3, [sp, #4]']]
- Selector 8 immediates: [['0x305614', 'add', 'r7, sp, #8']]
- Literal candidates: [{'instruction': ['0x305610', 'ldr', 'r3, [pc, #0x38]'], 'literal': {'address': '0x30564c', 'value': '0xf0c0dc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xf0c0dc', 'value': '0x8704ed', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0e0', 'value': '0xffffffff', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0e4', 'value': '0xcf016d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0e8', 'value': '0x87017b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0ec', 'value': '0xae8114', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f0', 'value': '0x870136', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f4', 'value': '0x18b04dc', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xf0c0f8', 'value': '0x8704dd', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x305612', 'ldr', 'r1, [pc, #0x3c]'], 'literal': {'address': '0x305650', 'value': '0xf77efc', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': []}, {'instruction': ['0x305616', 'ldr', 'r2, [pc, #0x3c]'], 'literal': {'address': '0x305654', 'value': '0x3057f5', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0x3057f4', 'value': '0x47f0e92d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x3057f8', 'value': '0x4d97b084', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x3057fc', 'value': '0xaf024604', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305800', 'value': '0x210a2004', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305804', 'value': '0x4b952200', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305808', 'value': '0x46aa9500', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x30580c', 'value': '0xeb4cf5da', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0x305810', 'value': '0xf0002c00', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x30562c', 'ldr', 'r3, [pc, #0x28]'], 'literal': {'address': '0x305658', 'value': '0xb9eb21', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xb9eb20', 'value': '0x52575b00', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb24', 'value': '0x5f525050', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb28', 'value': '0x59434341', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb2c', 'value': '0x734f205d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb30', 'value': '0x72456c61', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb34', 'value': '0x203d2072', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb38', 'value': '0x30257830', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb9eb3c', 'value': '0x5b007838', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x305648', 'pop']]
```asm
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
### callee_0x32be18
- Calls: [{'site': '0x32be22', 'target': '0x2f1818', 'plt': None, 'kind': 'bl'}, {'site': '0x32be40', 'target': '0x32a8e6', 'plt': None, 'kind': 'bl'}, {'site': '0x32be4c', 'target': '0x32a932', 'plt': None, 'kind': 'bl'}, {'site': '0x32be58', 'target': '0x32a97e', 'plt': None, 'kind': 'bl'}, {'site': '0x32be64', 'target': '0x31b986', 'plt': None, 'kind': 'bl'}, {'site': '0x32be70', 'target': '0x2eb184', 'plt': None, 'kind': 'bl'}, {'site': '0x32be76', 'target': '0x2eb184', 'plt': None, 'kind': 'bl'}, {'site': '0x32be7c', 'target': '0x32a460', 'plt': None, 'kind': 'bl'}, {'site': '0x32be82', 'target': '0x31b9b0', 'plt': None, 'kind': 'bl'}, {'site': '0x32be88', 'target': '0x32a48e', 'plt': None, 'kind': 'bl'}, {'site': '0x32be96', 'target': '0x2eb0ae', 'plt': None, 'kind': 'bl'}, {'site': '0x32be9c', 'target': '0x32a216', 'plt': None, 'kind': 'bl'}, {'site': '0x32bea2', 'target': '0x32ba0a', 'plt': None, 'kind': 'bl'}, {'site': '0x32bea8', 'target': '0x32baf6', 'plt': None, 'kind': 'bl'}, {'site': '0x32beae', 'target': '0x32bc9e', 'plt': None, 'kind': 'bl'}, {'site': '0x32beb4', 'target': '0x2eb0ae', 'plt': None, 'kind': 'bl'}, {'site': '0x32beba', 'target': '0x31b91c', 'plt': None, 'kind': 'bl'}, {'site': '0x32bec0', 'target': '0x31b932', 'plt': None, 'kind': 'bl'}, {'site': '0x32bec6', 'target': '0x32aa32', 'plt': None, 'kind': 'bl'}, {'site': '0x32bed8', 'target': '0xe20c8', 'plt': {'slot': '0xefc334', 'symbol': '_ZN14UtilityManager6registEiP11UtilityBase'}, 'kind': 'blx'}, {'site': '0x32bef8', 'target': '0xe09c8', 'plt': {'slot': '0xefbbfc', 'symbol': '_ZN13BackupManager9Bkup_ReadEiPv'}, 'kind': 'blx'}]
- Stores: [['0x32be3a', 'str', 'r3, [r5], #0x18'], ['0x32be4a', 'str', 'r3, [r7, #0xc]'], ['0x32be56', 'str', 'r3, [r7, #8]'], ['0x32be62', 'str', 'r3, [r7, #4]'], ['0x32be6e', 'str', 'r3, [r7]'], ['0x32be92', 'str', 'r3, [r4, #0x10]'], ['0x32be94', 'str', 'r6, [r4, #8]'], ['0x32beca', 'str.w', 'r6, [r4, #0xa4]'], ['0x32bece', 'str.w', 'r6, [r4, #0xa8]'], ['0x32beec', 'str', 'r3, [r7, #0x24]'], ['0x32bf0a', 'strb.w', 'r3, [r4, #0xac]']]
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x32be26', 'ldr', 'r3, [pc, #0x13c]'], 'literal': {'address': '0x32bf64', 'value': '0xba4b40', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba4b40', 'value': '0x32bcd1', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xba4b44', 'value': '0x32be05', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xba4b48', 'value': '0x32dea5', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xba4b4c', 'value': '0x329c15', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xba4b50', 'value': '0x6f543531', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4b54', 'value': '0x6f6c6f70', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4b58', 'value': '0x614d7967', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba4b5c', 'value': '0x6567616e', 'relocation_symbol': None, 'has_relocation': False}]}, {'instruction': ['0x32bedc', 'ldr', 'r3, [pc, #0x88]'], 'literal': {'address': '0x32bf68', 'value': '0xba7518', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xba7518', 'value': '0x87000d', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba751c', 'value': '0x87000b', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7520', 'value': '0x87000c', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7524', 'value': '0x87000a', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7528', 'value': '0x8', 'relocation_symbol': '_ZTVN10__cxxabiv117__class_type_infoE', 'has_relocation': True}, {'address': '0xba752c', 'value': '0xba7548', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xba7530', 'value': '0x0', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xba7534', 'value': '0xba7528', 'relocation_symbol': '', 'has_relocation': True}]}]
- Stops: [['0x32bf1e', 'pop.w']]
### callee_0x329ce8
- Calls: [{'site': '0x329cfc', 'target': '0x329c1a', 'plt': None, 'kind': 'bl'}, {'site': '0x329d04', 'target': '0xe1888', 'plt': {'slot': '0xefc094', 'symbol': 'setBlogData'}, 'kind': 'blx'}]
- Stores: [['0x329cf0', 'str', 'r3, [r7, #4]'], ['0x329cf2', 'str', 'r3, [r7]'], ['0x329cfa', 'strh', 'r3, [r7, #4]']]
- Selector 8 immediates: [['0x329cea', 'sub', 'sp, #8'], ['0x329d08', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x329d0e', 'pop']]
### callee_0x2f1818
- Calls: []
- Stores: [['0x2f181e', 'str', 'r2, [r0]'], ['0x2f1820', 'str', 'r1, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: [{'instruction': ['0x2f1818', 'ldr', 'r2, [pc, #8]'], 'literal': {'address': '0x2f1824', 'value': '0xb97488', 'relocation_symbol': '', 'has_relocation': True}, 'pointed_words': [{'address': '0xb97488', 'value': '0x2f0c39', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xb9748c', 'value': '0x2f0cb5', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xb97490', 'value': '0x2f0c49', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xb97494', 'value': '0x0', 'relocation_symbol': '__cxa_pure_virtual', 'has_relocation': True}, {'address': '0xb97498', 'value': '0x8', 'relocation_symbol': '_ZTVN10__cxxabiv117__class_type_infoE', 'has_relocation': True}, {'address': '0xb9749c', 'value': '0xb974a0', 'relocation_symbol': '', 'has_relocation': True}, {'address': '0xb974a0', 'value': '0x74553131', 'relocation_symbol': None, 'has_relocation': False}, {'address': '0xb974a4', 'value': '0x74696c69', 'relocation_symbol': None, 'has_relocation': False}]}]
- Stops: [['0x2f1822', 'pop']]
### callee_0x32a8e6
- Calls: [{'site': '0x32a8ec', 'target': '0x32a8d8', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a8f2', 'pop']]
### callee_0x32a932
- Calls: [{'site': '0x32a938', 'target': '0x32a924', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a93e', 'pop']]
### callee_0x32a97e
- Calls: [{'site': '0x32a984', 'target': '0x32a970', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a98a', 'pop']]
### callee_0x31b986
- Calls: [{'site': '0x31b98c', 'target': '0x31b978', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x31b992', 'pop']]
### callee_0x2eb184
- Calls: [{'site': '0x2eb18a', 'target': '0x2eb176', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x2eb190', 'pop']]
### callee_0x32a460
- Calls: [{'site': '0x32a466', 'target': '0x32a452', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a46c', 'pop']]
### callee_0x31b9b0
- Calls: [{'site': '0x31b9b6', 'target': '0x31b9a2', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x31b9bc', 'pop']]
### callee_0x32a48e
- Calls: [{'site': '0x32a494', 'target': '0x32a47a', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a49a', 'pop']]
### callee_0x2eb0ae
- Calls: []
- Stores: [['0x2eb0aa', 'str', 'r1, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x2eb0ac', 'pop']]
### callee_0x32a216
- Calls: []
- Stores: [['0x32a212', 'str', 'r1, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a214', 'pop']]
### callee_0x32ba0a
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32b9d0', 'outside bound']]
### callee_0x32baf6
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32babc', 'outside bound']]
### callee_0x32bc9e
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32bc64', 'outside bound']]
### callee_0x31b91c
- Calls: []
- Stores: [['0x31b918', 'str', 'r1, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x31b91a', 'pop']]
### callee_0x31b932
- Calls: []
- Stores: [['0x31b92e', 'str', 'r1, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x31b930', 'pop']]
### callee_0x32aa32
- Calls: [{'site': '0x32aa38', 'target': '0x32aa18', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a224', 'outside bound']]
### callee_0x329c1a
- Calls: [{'site': '0x329c40', 'target': '0xe3dc4', 'plt': {'slot': '0xefcc68', 'symbol': 'memcpy'}, 'kind': 'blx'}]
- Stores: [['0x329c24', 'str', 'r2, [r7, #4]'], ['0x329c28', 'strb', 'r2, [r7]'], ['0x329c2c', 'strb', 'r2, [r7, #1]'], ['0x329c32', 'strb', 'r2, [r7, #2]'], ['0x329c36', 'strb', 'r2, [r7, #3]'], ['0x329c3a', 'strb', 'r2, [r7, #4]'], ['0x329c3e', 'strb', 'r3, [r7, #5]']]
- Selector 8 immediates: [['0x329c1c', 'sub', 'sp, #8'], ['0x329c38', 'asrs', 'r2, r3, #8'], ['0x329c44', 'add.w', 'r7, r7, #8']]
- Literal candidates: []
- Stops: [['0x329c4a', 'pop']]
### callee_0x32a8d8
- Calls: [{'site': '0x32a8de', 'target': '0x32a8ba', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a8e4', 'pop']]
### callee_0x32a924
- Calls: [{'site': '0x32a92a', 'target': '0x32a906', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a930', 'pop']]
### callee_0x32a970
- Calls: [{'site': '0x32a976', 'target': '0x32a952', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a97c', 'pop']]
### callee_0x31b978
- Calls: [{'site': '0x31b97e', 'target': '0x31b96a', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x31b984', 'pop']]
### callee_0x2eb176
- Calls: [{'site': '0x2eb17c', 'target': '0x2eb168', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x2eb182', 'pop']]
### callee_0x32a452
- Calls: [{'site': '0x32a458', 'target': '0x32a444', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a45e', 'pop']]
### callee_0x31b9a2
- Calls: [{'site': '0x31b9a8', 'target': '0x31b994', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x31b9ae', 'pop']]
### callee_0x32a47a
- Calls: [{'site': '0x32a480', 'target': '0x32a46e', 'plt': None, 'kind': 'bl'}, {'site': '0x32a486', 'target': '0x32a224', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a48c', 'pop']]
### callee_0x32aa18
- Calls: [{'site': '0x32aa26', 'target': '0x32a9dc', 'plt': None, 'kind': 'bl'}]
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32aa30', 'pop']]
### callee_0x32a8ba
- Calls: [{'site': '0x32a8c6', 'target': '0xe178c', 'plt': {'slot': '0xefc044', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x32a8d0', 'target': '0x32a8a8', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x32a8ce', 'str', 'r3, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a8d6', 'pop']]
### callee_0x32a906
- Calls: [{'site': '0x32a912', 'target': '0xe178c', 'plt': {'slot': '0xefc044', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x32a91c', 'target': '0x32a8f4', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x32a91a', 'str', 'r3, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a922', 'pop']]
### callee_0x32a952
- Calls: [{'site': '0x32a95e', 'target': '0xe178c', 'plt': {'slot': '0xefc044', 'symbol': 'memset'}, 'kind': 'blx'}, {'site': '0x32a968', 'target': '0x32a940', 'plt': None, 'kind': 'bl'}]
- Stores: [['0x32a966', 'str', 'r3, [r4, #0x14]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a96e', 'pop']]
### callee_0x31b96a
- Calls: []
- Stores: [['0x31b96c', 'str', 'r2, [r0]'], ['0x31b972', 'str', 'r2, [r0, #4]'], ['0x31b974', 'str', 'r2, [r0, #8]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x31b976', 'pop']]
### callee_0x2eb168
- Calls: []
- Stores: [['0x2eb16a', 'str', 'r2, [r0]'], ['0x2eb170', 'str', 'r2, [r0, #4]'], ['0x2eb172', 'str', 'r2, [r0, #8]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x2eb174', 'pop']]
### callee_0x32a444
- Calls: []
- Stores: [['0x32a446', 'str', 'r2, [r0]'], ['0x32a44c', 'str', 'r2, [r0, #4]'], ['0x32a44e', 'str', 'r2, [r0, #8]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a450', 'pop']]
### callee_0x31b994
- Calls: []
- Stores: [['0x31b996', 'str', 'r2, [r0]'], ['0x31b99c', 'str', 'r2, [r0, #4]'], ['0x31b99e', 'str', 'r2, [r0, #8]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x31b9a0', 'pop']]
### callee_0x32a46e
- Calls: []
- Stores: [['0x32a470', 'str', 'r2, [r0]'], ['0x32a476', 'str', 'r2, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a478', 'pop']]
### callee_0x32a224
- Calls: []
- Stores: [['0x32a228', 'str', 'r0, [r0]'], ['0x32a22a', 'str', 'r0, [r0, #4]']]
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0x32a22c', 'pop']]
### callee_0x32a9dc
- Calls: []
- Stores: []
- Selector 8 immediates: []
- Literal candidates: []
- Stops: [['0xe09f0', 'outside bound']]
## Next steps
Compare constructor fields, identify insertion helpers and trace selector 8 argument provenance; pivot to command receiver search if registration remains generic. No hardware conclusion.
