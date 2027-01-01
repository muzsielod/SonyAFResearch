# Probe 102 — Silent shutter type

Read-only static analysis. A7 functions are ranked hypotheses. A matching displacement alone cannot prove object identity. Calls, field accesses and return paths are bounded and may miss indirect references or aliases.

## A7S

- diagnostic = None
- got = 0x44024540
- cell = 0x4402be04
- object_pointer = 0x43ea3108
- field_address = 0x43ea3182
- initial_byte = 0
- lookup_address = 0x43bc1658
- lookup_words = [0, 2]
- field_hits = 22

```
0x4379ec04 144b ldr r3, [pc, #0x50]
0x4379ec06 10b5 push {r4, lr}
0x4379ec08 7b44 add r3, pc
0x4379ec0a 59b1 cbz r1, #0x4379ec24
0x4379ec0c 01f59642 add.w r2, r1, #0x4b00
0x4379ec10 d2f88440 ldr.w r4, [r2, #0x84]
0x4379ec14 d4b9 cbnz r4, #0x4379ec4c
0x4379ec16 91f88527 ldrb.w r2, [r1, #0x785]
0x4379ec1a cab9 cbnz r2, #0x4379ec50
0x4379ec1c d1f8e011 ldr.w r1, [r1, #0x1e0]
0x4379ec20 1929 cmp r1, #0x19
0x4379ec22 17d0 beq #0x4379ec54
0x4379ec24 0128 cmp r0, #1
0x4379ec26 04d8 bhi #0x4379ec32
0x4379ec28 0c4a ldr r2, [pc, #0x30]
0x4379ec2a 7a44 add r2, pc
0x4379ec2c 52f82000 ldr.w r0, [r2, r0, lsl #2]
0x4379ec30 00e0 b #0x4379ec34
0x4379ec32 0020 movs r0, #0
0x4379ec34 0a4a ldr r2, [pc, #0x28]
0x4379ec36 9b58 ldr r3, [r3, r2]
0x4379ec38 93f87a30 ldrb.w r3, [r3, #0x7a]
0x4379ec3c 5bb1 cbz r3, #0x4379ec56
0x4379ec3e 0948 ldr r0, [pc, #0x24]
0x4379ec40 0221 movs r1, #2
0x4379ec42 7844 add r0, pc
0x4379ec44 58f166fa bl #0x438f7114
0x4379ec48 0220 movs r0, #2
0x4379ec4a 10bd pop {r4, pc}
0x4379ec4c 0020 movs r0, #0
0x4379ec4e 10bd pop {r4, pc}
0x4379ec50 2046 mov r0, r4
0x4379ec52 10bd pop {r4, pc}
0x4379ec54 1046 mov r0, r2
0x4379ec56 10bd pop {r4, pc}
```

### Possible field accesses
- 0x43548ca4 [['possible_argument', ['0x43548cba', '16f0a1fd', 'bl', '#0x4355f800']]]
- 0x437442d4 [['possible_argument', ['0x437442e0', 'a4f2e8fc', 'bl', '#0x439e8cb4']]]
- 0x437442e6 [['possible_argument', ['0x437442f6', '6ff282ee', 'blx', '#0x439b3ffc']]]
- 0x43744302 [['possible_argument', ['0x43744310', '78f2b0fc', 'bl', '#0x439bcc74']]]
- 0x437447fc [['possible_argument', ['0x4374480c', 'fff740f8', 'bl', '#0x43743890']]]
- 0x43744844 [['possible_argument', ['0x43744854', 'fff71cf8', 'bl', '#0x43743890']]]
- 0x43744c48 [['possible_argument', ['0x43744c54', '9cf2d4fc', 'bl', '#0x439e1600']]]
- 0x4379e522 [['possible_argument', ['0x4379e532', '49f308fd', 'bl', '#0x43ae7f46']]]
- 0x4379ec34 [['read', ['0x4379ec38', '93f87a30', 'ldrb.w', 'r3, [r3, #0x7a]']]]
- 0x437a0eee [['possible_argument', ['0x437a0f36', '56f1edf8', 'bl', '#0x438f7114']]]
- 0x437a1552 [['possible_argument', ['0x437a156c', '55f1d2fd', 'bl', '#0x438f7114']]]
- 0x437a2bce [['possible_argument', ['0x437a2bdc', '11f20eea', 'blx', '#0x439b3ffc']]]
- 0x43818322 [['possible_argument', ['0x43818330', '9bf164ee', 'blx', '#0x439b3ffc']]]
- 0x4381f84c [['possible_argument', ['0x4381f878', 'd7f04cfc', 'bl', '#0x438f7114']]]
- 0x43821c7a [['possible_argument', ['0x43821c8a', 'fff7e5ff', 'bl', '#0x43821c58']]]
- 0x43833354 [['possible_argument', ['0x43833366', '2cf54bfa', 'bl', '#0x4355f800']]]
- 0x4383393a [['possible_argument', ['0x4383394e', 'a2f293fc', 'bl', '#0x43ad6278']]]
- 0x438b6d86 [['possible_argument', ['0x438b6da0', '40f0b8f9', 'bl', '#0x438f7114']]]
- 0x438b7a6a [['possible_argument', ['0x438b7a80', '3ff048fb', 'bl', '#0x438f7114']]]
- 0x438b7bee [['possible_argument', ['0x438b7bfe', '30f2aff9', 'bl', '#0x43ae7f60']]]
- 0x438bea04 [['possible_argument', ['0x438bea10', 'dcf6befd', 'bl', '#0x4379b590']]]
- 0x438bea5c [['possible_argument', ['0x438bea68', 'dcf692fd', 'bl', '#0x4379b590']]]

### Direct branch matches (2)
- 0x437b6f74 e7f746fe bl #0x4379ec04
- 0x43813e94 8af7b6fe bl #0x4379ec04

## A7

- 0x4362ba5c score 0.8283
- 0x4392525c score 0.7432
- 0x4390ee94 score 0.7432
- 0x4390433c score 0.7432
- 0x438dd1c6 score 0.7432
- 0x436d3f54 score 0.7006
- 0x43622da8 score 0.7006
- 0x438cdc40 score 0.6732
- 0x4383fccc score 0.6732
- 0x437d5418 score 0.6732
- 0x4371ca74 score 0.6732
- 0x439b401c score 0.6581

### Direct branch matches (24)
- 0x43719b6e 02f081ff bl #0x4371ca74
- 0x43727dd4 acf7bef8 bl #0x436d3f54
- 0x4374d09c 86f75aff bl #0x436d3f54
- 0x437a80b4 2bf74eff bl #0x436d3f54
- 0x437cb742 08f707fc bl #0x436d3f54
- 0x437e06fe f3f629fc bl #0x436d3f54
- 0x438480e8 8bf634ff bl #0x436d3f54
- 0x4384c62e 87f691fc bl #0x436d3f54
- 0x4384c704 87f626fc bl #0x436d3f54
- 0x4384e0de 85f639ff bl #0x436d3f54
- 0x4388fa44 b0f742f9 bl #0x4383fccc
- 0x43904386 fff7d9ff bl #0x4390433c
- 0x439253f0 fff734ff bl #0x4392525c
- 0x439c8506 ebf789fd bl #0x439b401c
- 0x43a567a6 ccf7fff2 bl #0x43622da8
- 0x43aaca4c 28f5e4fc bl #0x437d5418
- 0x43aaf2da 24f43bfe bl #0x436d3f54
- 0x43abc95c 17f4fafa bl #0x436d3f54
- 0x43ac0ed8 13f43cf8 bl #0x436d3f54
- 0x43ac19a0 12f4d8fa bl #0x436d3f54
- 0x43ac1a18 12f49cfa bl #0x436d3f54
- 0x43ada2e4 f9f736f6 bl #0x436d3f54
- 0x43ada2fa f9f72bf6 bl #0x436d3f54
- 0x43af07ec ddf528ba b.w #0x438cdc40
