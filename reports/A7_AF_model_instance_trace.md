# Sony A7 / A7 II model-instance and AF event initialization trace

Read-only static analysis. No firmware files are modified.

## A7

ELF: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libScalarDaemon.so`
Functions scanned: 5600

### Model/event constructors and registration functions

#### `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0xd79ec (44 bytes)

```asm
0x000D79EC: push.w    {r4, r5, r6, r7, r8, lr}
0x000D79F0: add       r7, sp, #0
0x000D79F2: mov       r4, r0
0x000D79F4: mov       r0, r1
0x000D79F6: mov       r1, r2
0x000D79F8: mov       r6, r3
0x000D79FA: ldr       r5, [r7, #0x18]
0x000D79FC: ldr.w     r8, [r7, #0x1c]
0x000D7A00: blx       #0xcc264
0x000D7A04: mov       r2, r6
0x000D7A06: mov       r3, r5
0x000D7A08: str.w     r8, [r7, #0x18]
0x000D7A0C: mov       r1, r0
0x000D7A0E: mov       r0, r4
0x000D7A10: pop.w     {r4, r5, r6, r7, r8, lr}
0x000D7A14: b.w       #0xca8a8
```

#### `_ZN12SCALARDAEMON15EventDispatcher23releaseAllEventDispatchEj` @ 0xd630e (164 bytes)

```asm
0x000D630E: push.w    {r4, r5, r6, r7, r8, lr}
0x000D6312: sub       sp, #0x10
0x000D6314: mov       r4, r0
0x000D6316: add       r7, sp, #0
0x000D6318: mov       r6, r1
0x000D631A: adds      r5, r4, #4
0x000D631C: blx       #0xd01a4
0x000D6320: add.w     r0, r7, #0xc
0x000D6324: blx       #0xd155c
0x000D6328: mov       r0, r5
0x000D632A: blx       #0xccc1c
0x000D632E: str       r0, [r7, #0xc]
0x000D6330: b         #0xd634a
0x000D6332: add.w     r0, r7, #0xc
0x000D6336: blx       #0xca048
0x000D633A: mov       r1, r6
0x000D633C: ldr       r0, [r0]
0x000D633E: blx       #0xd1970
0x000D6342: add.w     r0, r7, #0xc
0x000D6346: blx       #0xccad8
0x000D634A: mov       r0, r5
0x000D634C: blx       #0xc9b14
0x000D6350: add.w     r1, r7, #8
0x000D6354: str       r0, [r7, #8]
0x000D6356: add.w     r0, r7, #0xc
0x000D635A: blx       #0xd2fcc
0x000D635E: cmp       r0, #0
0x000D6360: bne       #0xd6332
0x000D6362: adds      r0, r7, #4
0x000D6364: add.w     r5, r4, #0xc
0x000D6368: blx       #0xd1b2c
0x000D636C: mov       r0, r5
0x000D636E: blx       #0xd0a20
0x000D6372: str       r0, [r7, #4]
0x000D6374: b         #0xd638a
0x000D6376: adds      r0, r7, #4
0x000D6378: blx       #0xcc22c
0x000D637C: mov       r1, r6
0x000D637E: ldr       r0, [r0]
0x000D6380: blx       #0xccee4
0x000D6384: adds      r0, r7, #4
0x000D6386: blx       #0xcab1c
0x000D638A: mov       r0, r5
0x000D638C: blx       #0xd26cc
0x000D6390: mov       r1, r7
0x000D6392: str       r0, [r7]
0x000D6394: adds      r0, r7, #4
0x000D6396: blx       #0xce04c
0x000D639A: mov       r8, r0
0x000D639C: cmp       r0, #0
0x000D639E: bne       #0xd6376
0x000D63A0: mov       r0, r4
0x000D63A2: blx       #0xd25a8
0x000D63A6: mov       r0, r8
0x000D63A8: add.w     r7, r7, #0x10
0x000D63AC: mov       sp, r7
0x000D63AE: pop.w     {r4, r5, r6, r7, r8, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList` @ 0xd5ad4 (124 bytes)

```asm
0x000D5AD4: push      {r4, r5, r6, r7, lr}
0x000D5AD6: sub       sp, #0x14
0x000D5AD8: add       r7, sp, #8
0x000D5ADA: mov       r5, r0
0x000D5ADC: mov       r6, r3
0x000D5ADE: ldr       r0, [r0]
0x000D5AE0: adds      r3, r7, #4
0x000D5AE2: blx       #0xd12f0
0x000D5AE6: mov       r4, r0
0x000D5AE8: cbz       r0, #0xd5b02
0x000D5AEA: blx       #0xced1c
0x000D5AEE: ldr       r3, [pc, #0x58]
0x000D5AF0: movs      r1, #0
0x000D5AF2: movs      r2, #1
0x000D5AF4: add       r3, pc
0x000D5AF6: str       r0, [sp]
0x000D5AF8: mov.w     r0, #0x154
0x000D5AFC: bl        #0xd5554
0x000D5B00: b         #0xd5b3c
0x000D5B02: ldr       r0, [r7, #4]
0x000D5B04: cmp.w     r0, #-1
0x000D5B08: beq       #0xd5b3c
0x000D5B0A: blx       #0xcfc20
0x000D5B0E: ldr       r3, [pc, #0x3c]
0x000D5B10: mov       r1, r4
0x000D5B12: movs      r2, #3
0x000D5B14: add       r3, pc
0x000D5B16: str       r0, [sp]
0x000D5B18: mov.w     r0, #0x154
0x000D5B1C: bl        #0xd5554
0x000D5B20: mov       r2, r4
0x000D5B22: mov       r3, r4
0x000D5B24: ldrh      r1, [r7, #4]
0x000D5B26: movs      r0, #3
0x000D5B28: str       r4, [sp]
0x000D5B2A: str       r4, [sp, #4]
0x000D5B2C: blx       #0xcfa20
0x000D5B30: mov       r0, r5
0x000D5B32: ldr       r1, [r7, #4]
0x000D5B34: mov       r2, r6
0x000D5B36: blx       #0xcd138
0x000D5B3A: mov       r4, r0
0x000D5B3C: mov       r0, r4
0x000D5B3E: add.w     r7, r7, #0xc
0x000D5B42: mov       sp, r7
0x000D5B44: pop       {r4, r5, r6, r7, pc}
0x000D5B46: nop       
0x000D5B48: ldrh      r4, [r0, r4]
0x000D5B4A: movs      r6, r0
0x000D5B4C: ldrh      r6, [r6, r4]
0x000D5B4E: movs      r6, r0
```

#### `_ZNK12SCALARDAEMON15EventDispatcher19showSDComEventStateEv` @ 0xd5a2c (136 bytes)

```asm
0x000D5A2C: push      {r4, r7, lr}
0x000D5A2E: sub       sp, #0xc
0x000D5A30: mov       r4, r0
0x000D5A32: add       r7, sp, #0
0x000D5A34: movs      r0, #0xa
0x000D5A36: blx       #0xcc910
0x000D5A3A: ldr       r0, [pc, #0x68]
0x000D5A3C: adds      r4, #4
0x000D5A3E: add       r0, pc
0x000D5A40: blx       #0xcbe3c
0x000D5A44: mov       r0, r4
0x000D5A46: blx       #0xcd8f0
0x000D5A4A: mov       r1, r0
0x000D5A4C: ldr       r0, [pc, #0x58]
0x000D5A4E: add       r0, pc
0x000D5A50: blx       #0xcb8e8
0x000D5A54: ldr       r0, [pc, #0x54]
0x000D5A56: add       r0, pc
0x000D5A58: blx       #0xcbe3c
0x000D5A5C: adds      r0, r7, #4
0x000D5A5E: blx       #0xcd700
0x000D5A62: mov       r0, r4
0x000D5A64: blx       #0xca030
0x000D5A68: str       r0, [r7, #4]
0x000D5A6A: b         #0xd5a86
0x000D5A6C: adds      r0, r7, #4
0x000D5A6E: blx       #0xcd248
0x000D5A72: ldr       r0, [r0]
0x000D5A74: blx       #0xcaf6c
0x000D5A78: ldr       r0, [pc, #0x34]
0x000D5A7A: add       r0, pc
0x000D5A7C: blx       #0xcbe3c
0x000D5A80: adds      r0, r7, #4
0x000D5A82: blx       #0xcffa4
0x000D5A86: mov       r0, r4
0x000D5A88: blx       #0xd2808
0x000D5A8C: mov       r1, r7
0x000D5A8E: str       r0, [r7]
0x000D5A90: adds      r0, r7, #4
0x000D5A92: blx       #0xd1d28
0x000D5A96: cmp       r0, #0
0x000D5A98: bne       #0xd5a6c
0x000D5A9A: add.w     r7, r7, #0xc
0x000D5A9E: mov       sp, r7
0x000D5AA0: pop       {r4, r7, pc}
0x000D5AA2: nop       
0x000D5AA4: ldrh      r4, [r5, r5]
0x000D5AA6: movs      r6, r0
0x000D5AA8: ldrh      r2, [r2, r6]
0x000D5AAA: movs      r6, r0
0x000D5AAC: ldr       r2, [pc, #0x328]
0x000D5AAE: movs      r0, r1
0x000D5AB0: ldr       r2, [pc, #0x298]
0x000D5AB2: movs      r0, r1
```

#### `_ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` @ 0xf264c (968 bytes)

```asm
0x000F264C: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000F2650: sub       sp, #0x24
0x000F2652: mov       r4, r0
0x000F2654: add       r7, sp, #8
0x000F2656: mov       r0, r2
0x000F2658: mov       fp, r2
0x000F265A: blx       #0xce3b4
0x000F265E: movw      r3, #0x1301
0x000F2662: cmp       r4, r3
0x000F2664: beq       #0xf2688
0x000F2666: movw      r3, #0x2001
0x000F266A: cmp       r4, r3
0x000F266C: beq       #0xf2688
0x000F266E: mov       r0, r4
0x000F2670: blx       #0xcfc20
0x000F2674: ldr       r3, [pc, #0x390]
0x000F2676: movs      r1, #0
0x000F2678: movs      r2, #1
0x000F267A: add       r3, pc
0x000F267C: str       r0, [sp]
0x000F267E: mov.w     r0, #0x154
0x000F2682: bl        #0xee15c
0x000F2686: b         #0xf297c
0x000F2688: blx       #0xd3224
0x000F268C: blx       #0xd107c
0x000F2690: movw      r3, #0x1301
0x000F2694: cmp       r4, r3
0x000F2696: mov       r5, r0
0x000F2698: bne.w     #0xf2824
0x000F269C: mov       r1, r4
0x000F269E: blx       #0xd0350
0x000F26A2: movw      r1, #0x1302
0x000F26A6: mov       sl, r0
0x000F26A8: mov       r0, r5
0x000F26AA: blx       #0xd0350
0x000F26AE: movw      r1, #0x1303
0x000F26B2: mov       r8, r0
0x000F26B4: mov       r0, r5
0x000F26B6: blx       #0xd0350
0x000F26BA: mov       sb, r0
0x000F26BC: cmp.w     sl, #0
0x000F26C0: beq       #0xf26ca
0x000F26C2: cmp.w     r8, #0
0x000F26C6: beq       #0xf26ca
0x000F26C8: cbnz      r0, #0xf26d8
0x000F26CA: ldr       r3, [pc, #0x340]
0x000F26CC: mov.w     r0, #0x154
0x000F26D0: movs      r1, #0
0x000F26D2: movs      r2, #1
0x000F26D4: add       r3, pc
0x000F26D6: b         #0xf286a
0x000F26D8: mov       r0, sl
0x000F26DA: blx       #0xce254
0x000F26DE: cmp       r0, #0
0x000F26E0: beq.w     #0xf29c6
0x000F26E4: mov       r0, sb
0x000F26E6: blx       #0xce254
0x000F26EA: cmp       r0, #0
0x000F26EC: beq.w     #0xf29c6
0x000F26F0: movs      r0, #0x18
0x000F26F2: blx       #0xc97d0
0x000F26F6: movs      r2, #0
0x000F26F8: movs      r1, #9
0x000F26FA: mov       r3, r2
0x000F26FC: mov       r5, r0
0x000F26FE: blx       #0xcaedc
0x000F2702: mov       r0, sb
0x000F2704: blx       #0xcb548
0x000F2708: mov       r4, r0
0x000F270A: cbz       r0, #0xf2712
0x000F270C: cmp       r0, #1
0x000F270E: bne       #0xf274c
0x000F2710: b         #0xf2740
0x000F2712: mov       r0, r8
0x000F2714: blx       #0xce254
0x000F2718: cbz       r0, #0xf2750
0x000F271A: mov       r0, r8
0x000F271C: mov       r6, r4
0x000F271E: blx       #0xcb548
0x000F2722: mov       r8, r0
0x000F2724: movs      r3, #1
0x000F2726: lsls      r3, r4
0x000F2728: tst.w     r3, r8
0x000F272C: beq       #0xf2738
0x000F272E: mov       r0, r5
0x000F2730: adds      r1, r4, #1
0x000F2732: blx       #0xcac90
0x000F2736: adds      r6, #1
0x000F2738: adds      r4, #1
0x000F273A: cmp       r4, #0x20
0x000F273C: bne       #0xf2724
0x000F273E: b         #0xf2752
0x000F2740: mov       r0, r5
0x000F2742: movs      r1, #0
0x000F2744: blx       #0xcac90
0x000F2748: mov       r6, r4
0x000F274A: b         #0xf2752
0x000F274C: movs      r6, #0
0x000F274E: b         #0xf2752
0x000F2750: mov       r6, r0
0x000F2752: mov       r0, sl
0x000F2754: blx       #0xcb548
0x000F2758: cmp       r0, #4
0x000F275A: bhi.w     #0xf2972
0x000F275E: tbh       [pc, r0, lsl #1]
0x000F2762: movs      r3, r4
0x000F2764: movs      r5, r0
0x000F2766: movs      r7, r5
0x000F2768: lsls      r0, r1, #4
0x000F276A: movs      r7, r1
0x000F276C: movs      r0, #0x10
0x000F276E: blx       #0xc97d0
0x000F2772: movs      r1, #0x12
0x000F2774: movs      r2, #0
0x000F2776: mov       r4, r0
0x000F2778: mov       r8, r0
0x000F277A: blx       #0xd08f0
0x000F277E: b         #0xf27a2
0x000F2780: movs      r0, #0x10
0x000F2782: blx       #0xc97d0
0x000F2786: movs      r1, #0x12
0x000F2788: movs      r2, #0
0x000F278A: mov       r4, r0
0x000F278C: mov       r8, r0
0x000F278E: blx       #0xd08f0
0x000F2792: mov       r0, sb
0x000F2794: blx       #0xcb548
0x000F2798: cmp       r0, #2
0x000F279A: beq       #0xf27a2
0x000F279C: cmp       r6, #0
0x000F279E: beq.w     #0xf29fc
0x000F27A2: mov       r0, r4
0x000F27A4: movs      r1, #1
0x000F27A6: b         #0xf27d6
0x000F27A8: movs      r0, #0x10
0x000F27AA: blx       #0xc97d0
0x000F27AE: movs      r1, #0x12
0x000F27B0: movs      r2, #0
0x000F27B2: mov       r4, r0
0x000F27B4: mov       r8, r0
0x000F27B6: blx       #0xd08f0
0x000F27BA: mov       r0, r4
0x000F27BC: movs      r1, #0
0x000F27BE: b         #0xf27d6
0x000F27C0: movs      r0, #0x10
0x000F27C2: blx       #0xc97d0
0x000F27C6: movs      r1, #0x12
0x000F27C8: movs      r2, #0
0x000F27CA: mov       r4, r0
0x000F27CC: mov       r8, r0
0x000F27CE: blx       #0xd08f0
0x000F27D2: mov       r0, r4
0x000F27D4: movs      r1, #2
0x000F27D6: blx       #0xcf32c
0x000F27DA: movs      r4, #1
0x000F27DC: cmp.w     r8, #0
0x000F27E0: beq.w     #0xf2972
0x000F27E4: movs      r0, #0x10
0x000F27E6: blx       #0xc97d0
0x000F27EA: movs      r1, #0x22
0x000F27EC: movs      r2, #0
0x000F27EE: mov       sb, r0
0x000F27F0: blx       #0xd08f0
0x000F27F4: mov       r1, r6
0x000F27F6: mov       r0, sb
0x000F27F8: blx       #0xcf32c
0x000F27FC: add.w     r1, r7, #0x18
0x000F2800: mov       r0, fp
0x000F2802: str       r8, [r1, #-0x4]!
0x000F2806: blx       #0xd2c2c
0x000F280A: add.w     r1, r7, #0x18
0x000F280E: mov       r0, fp
0x000F2810: str       sb, [r1, #-0x8]!
0x000F2814: blx       #0xd2c2c
0x000F2818: add.w     r1, r7, #0x18
0x000F281C: mov       r0, fp
0x000F281E: str       r5, [r1, #-0xc]!
0x000F2822: b         #0xf29c0
0x000F2824: movw      r3, #0x2001
0x000F2828: cmp       r4, r3
0x000F282A: bne.w     #0xf297c
0x000F282E: movw      r1, #0x1e01
0x000F2832: blx       #0xd0350
0x000F2836: movw      r1, #0x1e02
0x000F283A: mov       sl, r0
0x000F283C: mov       r0, r5
0x000F283E: blx       #0xd0350
0x000F2842: movw      r1, #0x1e03
0x000F2846: mov       r8, r0
0x000F2848: mov       r0, r5
0x000F284A: blx       #0xd0350
0x000F284E: mov       sb, r0
0x000F2850: cmp.w     sl, #0
0x000F2854: beq       #0xf285e
0x000F2856: cmp.w     r8, #0
0x000F285A: beq       #0xf285e
0x000F285C: cbnz      r0, #0xf2870
0x000F285E: ldr       r3, [pc, #0x1b0]
0x000F2860: mov.w     r0, #0x154
0x000F2864: movs      r1, #0
0x000F2866: movs      r2, #1
0x000F2868: add       r3, pc
0x000F286A: bl        #0xee15c
0x000F286E: b         #0xf297c
0x000F2870: mov       r0, sl
0x000F2872: blx       #0xce254
0x000F2876: cmp       r0, #0
0x000F2878: beq.w     #0xf29c6
0x000F287C: mov       r0, sb
0x000F287E: blx       #0xce254
0x000F2882: cmp       r0, #0
0x000F2884: beq.w     #0xf29c6
0x000F2888: movs      r0, #0x18
0x000F288A: blx       #0xc97d0
0x000F288E: movs      r2, #0
0x000F2890: movs      r1, #9
0x000F2892: mov       r3, r2
0x000F2894: mov       r5, r0
0x000F2896: blx       #0xcaedc
0x000F289A: mov       r0, sb
0x000F289C: blx       #0xcb548
0x000F28A0: mov       r4, r0
0x000F28A2: cbz       r0, #0xf28aa
0x000F28A4: cmp       r0, #1
0x000F28A6: bne       #0xf28e4
0x000F28A8: b         #0xf28d8
0x000F28AA: mov       r0, r8
0x000F28AC: blx       #0xce254
0x000F28B0: cbz       r0, #0xf28e8
0x000F28B2: mov       r0, r8
0x000F28B4: mov       r6, r4
0x000F28B6: blx       #0xcb548
0x000F28BA: mov       r8, r0
0x000F28BC: movs      r3, #1
0x000F28BE: lsls      r3, r4
0x000F28C0: tst.w     r3, r8
0x000F28C4: beq       #0xf28d0
0x000F28C6: mov       r0, r5
0x000F28C8: adds      r1, r4, #1
0x000F28CA: blx       #0xcac90
0x000F28CE: adds      r6, #1
0x000F28D0: adds      r4, #1
0x000F28D2: cmp       r4, #0x20
0x000F28D4: bne       #0xf28bc
0x000F28D6: b         #0xf28ea
0x000F28D8: mov       r0, r5
0x000F28DA: movs      r1, #0
0x000F28DC: blx       #0xcac90
0x000F28E0: mov       r6, r4
0x000F28E2: b         #0xf28ea
0x000F28E4: movs      r6, #0
0x000F28E6: b         #0xf28ea
0x000F28E8: mov       r6, r0
0x000F28EA: mov       r0, sl
0x000F28EC: blx       #0xcb548
0x000F28F0: cmp       r0, #4
0x000F28F2: bhi       #0xf2972
0x000F28F4: tbb       [pc, r0]
0x000F28F8: lsls      r0, r4, #0xc
0x000F28FA: subs      r5, #0x2c
0x000F28FC: movs      r5, r1
0x000F28FE: movs      r0, #0x10
0x000F2900: blx       #0xc97d0
0x000F2904: movs      r1, #0x12
0x000F2906: movs      r2, #0
0x000F2908: mov       r4, r0
0x000F290A: mov       r8, r0
0x000F290C: blx       #0xd08f0
0x000F2910: b         #0xf2932
0x000F2912: movs      r0, #0x10
0x000F2914: blx       #0xc97d0
0x000F2918: movs      r1, #0x12
0x000F291A: movs      r2, #0
0x000F291C: mov       r4, r0
0x000F291E: mov       r8, r0
0x000F2920: blx       #0xd08f0
0x000F2924: mov       r0, sb
0x000F2926: blx       #0xcb548
0x000F292A: cmp       r0, #2
0x000F292C: beq       #0xf2932
0x000F292E: cmp       r6, #0
0x000F2930: beq       #0xf2a02
0x000F2932: mov       r0, r4
0x000F2934: movs      r1, #1
0x000F2936: b         #0xf2966
0x000F2938: movs      r0, #0x10
0x000F293A: blx       #0xc97d0
0x000F293E: movs      r1, #0x12
0x000F2940: movs      r2, #0
0x000F2942: mov       r4, r0
0x000F2944: mov       r8, r0
0x000F2946: blx       #0xd08f0
0x000F294A: mov       r0, r4
0x000F294C: movs      r1, #0
0x000F294E: b         #0xf2966
0x000F2950: movs      r0, #0x10
0x000F2952: blx       #0xc97d0
0x000F2956: movs      r1, #0x12
0x000F2958: movs      r2, #0
0x000F295A: mov       r4, r0
0x000F295C: mov       r8, r0
0x000F295E: blx       #0xd08f0
0x000F2962: mov       r0, r4
0x000F2964: movs      r1, #2
0x000F2966: blx       #0xcf32c
0x000F296A: movs      r4, #1
0x000F296C: cmp.w     r8, #0
0x000F2970: bne       #0xf2980
0x000F2972: cbz       r5, #0xf29ca
0x000F2974: ldr       r3, [r5]
0x000F2976: mov       r0, r5
0x000F2978: ldr       r3, [r3, #4]
0x000F297A: blx       r3
0x000F297C: movs      r4, #0
0x000F297E: b         #0xf29cc
0x000F2980: movs      r0, #0x10
0x000F2982: blx       #0xc97d0
0x000F2986: movs      r1, #0x22
0x000F2988: movs      r2, #0
0x000F298A: mov       sb, r0
0x000F298C: blx       #0xd08f0
0x000F2990: mov       r1, r6
0x000F2992: mov       r0, sb
0x000F2994: blx       #0xcf32c
0x000F2998: add.w     r1, r7, #0x18
0x000F299C: mov       r0, fp
0x000F299E: str       r8, [r1, #-0x10]!
0x000F29A2: blx       #0xd2c2c
0x000F29A6: add.w     r1, r7, #0x18
0x000F29AA: mov       r0, fp
0x000F29AC: str       sb, [r1, #-0x14]!
0x000F29B0: blx       #0xd2c2c
0x000F29B4: add.w     r1, r7, #0x18
0x000F29B8: mov       r0, fp
0x000F29BA: str       r5, [r1, #-0x18]!
0x000F29BE: mov       r1, r7
0x000F29C0: blx       #0xd2c2c
0x000F29C4: b         #0xf29cc
0x000F29C6: mov       r4, r0
0x000F29C8: b         #0xf29cc
0x000F29CA: mov       r4, r5
0x000F29CC: mov       r0, r4
0x000F29CE: add.w     r7, r7, #0x1c
0x000F29D2: mov       sp, r7
0x000F29D4: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000F29D8: b         #0xf29ec
0x000F29DA: mov       r0, r4
0x000F29DC: blx       #0xce040
0x000F29E0: blx       #0xceca8
0x000F29E4: b         #0xf29da
0x000F29E6: b         #0xf29da
0x000F29E8: b         #0xf29da
0x000F29EA: b         #0xf29f8
0x000F29EC: mov       r0, r5
0x000F29EE: b         #0xf29dc
0x000F29F0: b         #0xf29da
0x000F29F2: b         #0xf29da
0x000F29F4: b         #0xf29da
0x000F29F6: b         #0xf29da
0x000F29F8: mov       r0, sb
0x000F29FA: b         #0xf29dc
0x000F29FC: mov       r0, r4
0x000F29FE: movs      r1, #4
0x000F2A00: b         #0xf27d6
0x000F2A02: mov       r0, r4
0x000F2A04: movs      r1, #4
0x000F2A06: b         #0xf2966
0x000F2A08: ldm       r6, {r0, r1, r2, r6, r7}
0x000F2A0A: movs      r6, r0
0x000F2A0C: ldm       r6!, {r0, r4, r5, r7}
0x000F2A0E: movs      r6, r0
0x000F2A10: ldm       r5!, {r0, r2, r3, r4}
0x000F2A12: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcherC1Ev` @ 0xd6552 (82 bytes)

```asm
0x000D6552: push.w    {r4, r5, r6, r7, r8, lr}
0x000D6556: mov       r4, r0
0x000D6558: add.w     r8, r0, #4
0x000D655C: add       r7, sp, #0
0x000D655E: mov       r0, r8
0x000D6560: add.w     r6, r4, #0xc
0x000D6564: blx       #0xcb278
0x000D6568: mov       r0, r6
0x000D656A: blx       #0xd10e0
0x000D656E: add.w     r0, r4, #0x14
0x000D6572: movs      r1, #0
0x000D6574: blx       #0xc9960
0x000D6578: movs      r0, #0x4c
0x000D657A: blx       #0xc97d0
0x000D657E: mov       r5, r0
0x000D6580: blx       #0xd0e34
0x000D6584: str       r5, [r4]
0x000D6586: mov       r0, r4
0x000D6588: pop.w     {r4, r5, r6, r7, r8, pc}
0x000D658C: mov       r0, r5
0x000D658E: blx       #0xce040
0x000D6592: b         #0xd6594
0x000D6594: mov       r0, r6
0x000D6596: blx       #0xcf20c
0x000D659A: mov       r0, r8
0x000D659C: blx       #0xcd65c
0x000D65A0: blx       #0xceca8
```

#### `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0xd79c8 (36 bytes)

```asm
0x000D79C8: push.w    {r4, r5, r6, r7, r8, lr}
0x000D79CC: add       r7, sp, #0
0x000D79CE: mov       r4, r0
0x000D79D0: mov       r0, r1
0x000D79D2: mov       r1, r2
0x000D79D4: mov       r6, r3
0x000D79D6: ldr       r5, [r7, #0x18]
0x000D79D8: blx       #0xcc264
0x000D79DC: mov       r2, r6
0x000D79DE: mov       r3, r5
0x000D79E0: mov       r1, r0
0x000D79E2: mov       r0, r4
0x000D79E4: pop.w     {r4, r5, r6, r7, r8, lr}
0x000D79E8: b.w       #0xce7b8
```

#### `_ZN12SCALARDAEMON15EventDispatcherD2Ev` @ 0xd650c (70 bytes)

```asm
0x000D650C: push      {r4, r5, r7, lr}
0x000D650E: add       r7, sp, #0
0x000D6510: mov       r5, r0
0x000D6512: blx       #0xcfc08
0x000D6516: ldr       r4, [r5]
0x000D6518: cbz       r4, #0xd6526
0x000D651A: mov       r0, r4
0x000D651C: blx       #0xcba40
0x000D6520: mov       r0, r4
0x000D6522: blx       #0xce040
0x000D6526: add.w     r0, r5, #0x14
0x000D652A: blx       #0xce794
0x000D652E: add.w     r0, r5, #0xc
0x000D6532: blx       #0xcf20c
0x000D6536: adds      r0, r5, #4
0x000D6538: blx       #0xcd65c
0x000D653C: mov       r0, r5
0x000D653E: pop       {r4, r5, r7, pc}
0x000D6540: add.w     r0, r5, #0xc
0x000D6544: blx       #0xcf20c
0x000D6548: adds      r0, r5, #4
0x000D654A: blx       #0xcd65c
0x000D654E: blx       #0xceca8
```

#### `_ZN12SCALARDAEMON11SystemModelC2ERKNS0_17InstanceParameterE` @ 0xeca2c (132 bytes)

```asm
0x000ECA2C: push.w    {r4, r5, r6, r7, r8, lr}
0x000ECA30: sub       sp, #8
0x000ECA32: ldr       r6, [pc, #0x70]
0x000ECA34: add       r7, sp, #8
0x000ECA36: mov       r4, r0
0x000ECA38: mov       r5, r1
0x000ECA3A: blx       #0xca4d8
0x000ECA3E: ldr       r3, [pc, #0x68]
0x000ECA40: add       r6, pc
0x000ECA42: add.w     r8, r4, #0x10
0x000ECA46: mov       r0, r8
0x000ECA48: ldr       r3, [r6, r3]
0x000ECA4A: movs      r6, #0
0x000ECA4C: adds      r3, #8
0x000ECA4E: str       r3, [r4]
0x000ECA50: ldr       r3, [r5]
0x000ECA52: str       r3, [r4, #4]
0x000ECA54: ldr       r3, [r5, #4]
0x000ECA56: str       r3, [r4, #8]
0x000ECA58: ldr       r3, [r5, #8]
0x000ECA5A: str       r3, [r4, #0xc]
0x000ECA5C: blx       #0xc9d00
0x000ECA60: b         #0xeca6a
0x000ECA62: mov       r0, r4
0x000ECA64: blx       #0xcbb1c
0x000ECA68: adds      r6, #4
0x000ECA6A: ldr       r3, [r5, #0xc]
0x000ECA6C: ldr       r1, [r3, r6]
0x000ECA6E: cmp.w     r1, #-1
0x000ECA72: bne       #0xeca62
0x000ECA74: ldr       r0, [r4, #4]
0x000ECA76: blx       #0xcb6b4
0x000ECA7A: ldr       r3, [pc, #0x30]
0x000ECA7C: movs      r1, #0
0x000ECA7E: str       r0, [sp]
0x000ECA80: movs      r2, #3
0x000ECA82: mov.w     r0, #0x154
0x000ECA86: add       r3, pc
0x000ECA88: bl        #0xebc6c
0x000ECA8C: mov       r0, r4
0x000ECA8E: mov       sp, r7
0x000ECA90: pop.w     {r4, r5, r6, r7, r8, pc}
0x000ECA94: mov       r0, r8
0x000ECA96: blx       #0xcfec8
0x000ECA9A: mov       r0, r4
0x000ECA9C: blx       #0xcc480
0x000ECAA0: blx       #0xceca8
0x000ECAA4: ldrb      r0, [r7, #0x15]
0x000ECAA6: movs      r5, r1
0x000ECAA8: adds      r5, #0xe4
0x000ECAAA: movs      r0, r0
0x000ECAAC: b         #0xed254
0x000ECAAE: movs      r6, r0
```

#### `_ZN12SCALARDAEMON10SDComEventC2ERKNS0_17InstanceParameterE` @ 0xf7a90 (380 bytes)

```asm
0x000F7A90: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000F7A94: mov       r4, r0
0x000F7A96: sub       sp, #0x1c
0x000F7A98: add.w     fp, r4, #4
0x000F7A9C: add       r7, sp, #8
0x000F7A9E: mov       r5, r1
0x000F7AA0: ldr       r6, [pc, #0x150]
0x000F7AA2: blx       #0xca4d8
0x000F7AA6: mov       r0, fp
0x000F7AA8: blx       #0xcd724
0x000F7AAC: ldr       r3, [pc, #0x148]
0x000F7AAE: add       r6, pc
0x000F7AB0: add.w     sl, r4, #0x24
0x000F7AB4: add.w     sb, r4, #0x2c
0x000F7AB8: ldr       r3, [r6, r3]
0x000F7ABA: add.w     r2, r3, #8
0x000F7ABE: adds      r3, #0x24
0x000F7AC0: str       r3, [r4, #4]
0x000F7AC2: ldr       r3, [r5, #4]
0x000F7AC4: str       r2, [r4]
0x000F7AC6: str       r3, [r4, #8]
0x000F7AC8: ldr       r3, [r5, #0xc]
0x000F7ACA: str       r3, [r4, #0xc]
0x000F7ACC: ldr       r3, [r5, #0x14]
0x000F7ACE: str       r3, [r4, #0x10]
0x000F7AD0: ldr       r3, [r5]
0x000F7AD2: str       r3, [r4, #0x14]
0x000F7AD4: ldrb      r3, [r5, #0x18]
0x000F7AD6: strb      r3, [r4, #0x18]
0x000F7AD8: add.w     r3, r4, #0x1c
0x000F7ADC: mov       r0, r3
0x000F7ADE: str       r3, [r7, #4]
0x000F7AE0: blx       #0xcae30
0x000F7AE4: mov       r0, sl
0x000F7AE6: blx       #0xcaf24
0x000F7AEA: mov       r0, sb
0x000F7AEC: blx       #0xd1538
0x000F7AF0: add.w     r0, r4, #0x34
0x000F7AF4: movs      r1, #0
0x000F7AF6: blx       #0xc9960
0x000F7AFA: mov       r0, r4
0x000F7AFC: blx       #0xce7f8
0x000F7B00: blx       #0xd3224
0x000F7B04: mov       r8, r0
0x000F7B06: blx       #0xd0ec4
0x000F7B0A: mov       r1, r0
0x000F7B0C: cbz       r0, #0xf7b16
0x000F7B0E: blx       #0xd1840
0x000F7B12: mov       r6, r0
0x000F7B14: b         #0xf7b26
0x000F7B16: ldr       r3, [pc, #0xe4]
0x000F7B18: mov.w     r0, #0x154
0x000F7B1C: movs      r2, #1
0x000F7B1E: add       r3, pc
0x000F7B20: bl        #0xf6f3c
0x000F7B24: movs      r6, #0
0x000F7B26: mov       r0, r8
0x000F7B28: blx       #0xd107c
0x000F7B2C: str       r0, [r7]
0x000F7B2E: cbz       r6, #0xf7b60
0x000F7B30: ldr       r3, [r5, #8]
0x000F7B32: cbz       r3, #0xf7b70
0x000F7B34: mov.w     r8, #0
0x000F7B38: b         #0xf7b52
0x000F7B3A: mov       r0, r6
0x000F7B3C: mov       r2, r4
0x000F7B3E: str       r1, [r7, #0xc]
0x000F7B40: blx       #0xcc368
0x000F7B44: mov       r0, sl
0x000F7B46: add.w     r1, r7, #0xc
0x000F7B4A: blx       #0xcbad8
0x000F7B4E: add.w     r8, r8, #4
0x000F7B52: ldr       r3, [r5, #8]
0x000F7B54: ldr.w     r1, [r3, r8]
0x000F7B58: cmp.w     r1, #-1
0x000F7B5C: bne       #0xf7b3a
0x000F7B5E: b         #0xf7b70
0x000F7B60: ldr       r3, [pc, #0x9c]
0x000F7B62: mov.w     r0, #0x154
0x000F7B66: mov       r1, r6
0x000F7B68: movs      r2, #1
0x000F7B6A: add       r3, pc
0x000F7B6C: bl        #0xf6f3c
0x000F7B70: ldr       r3, [r5, #0x10]
0x000F7B72: cbz       r3, #0xf7bae
0x000F7B74: movs      r6, #0
0x000F7B76: b         #0xf7ba6
0x000F7B78: ldr       r0, [r7]
0x000F7B7A: str       r1, [r7, #8]
0x000F7B7C: blx       #0xd0350
0x000F7B80: mov       r1, r0
0x000F7B82: cbz       r0, #0xf7b96
0x000F7B84: mov       r1, fp
0x000F7B86: blx       #0xca310
0x000F7B8A: mov       r0, sb
0x000F7B8C: add.w     r1, r7, #8
0x000F7B90: blx       #0xd2a40
0x000F7B94: b         #0xf7ba4
0x000F7B96: ldr       r3, [pc, #0x6c]
0x000F7B98: mov.w     r0, #0x154
0x000F7B9C: movs      r2, #1
0x000F7B9E: add       r3, pc
0x000F7BA0: bl        #0xf6f3c
0x000F7BA4: adds      r6, #4
0x000F7BA6: ldr       r3, [r5, #0x10]
0x000F7BA8: ldr       r1, [r3, r6]
0x000F7BAA: cmp       r1, #0
0x000F7BAC: bne       #0xf7b78
0x000F7BAE: ldr       r0, [r4, #0x14]
0x000F7BB0: blx       #0xca570
0x000F7BB4: ldr       r3, [pc, #0x50]
0x000F7BB6: movs      r1, #0
0x000F7BB8: movs      r2, #3
0x000F7BBA: add       r3, pc
0x000F7BBC: str       r0, [sp]
0x000F7BBE: mov.w     r0, #0x154
0x000F7BC2: bl        #0xf6f3c
0x000F7BC6: mov       r0, r4
0x000F7BC8: add.w     r7, r7, #0x14
0x000F7BCC: mov       sp, r7
0x000F7BCE: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000F7BD2: mov       r0, sb
0x000F7BD4: blx       #0xcc1d8
0x000F7BD8: mov       r0, sl
0x000F7BDA: blx       #0xd17b8
0x000F7BDE: ldr       r0, [r7, #4]
0x000F7BE0: blx       #0xcccbc
0x000F7BE4: adds      r0, r4, #4
0x000F7BE6: blx       #0xcae24
0x000F7BEA: mov       r0, r4
0x000F7BEC: blx       #0xcc480
0x000F7BF0: blx       #0xceca8
0x000F7BF4: ldm       r5!, {r1, r3}
0x000F7BF6: movs      r4, r1
0x000F7BF8: subs      r1, #0xc
0x000F7BFA: movs      r0, r0
0x000F7BFC: add       r2, sp, #0x1c0
0x000F7BFE: movs      r6, r0
0x000F7C00: add       r2, sp, #0x18c
0x000F7C02: movs      r6, r0
0x000F7C04: add       r2, sp, #0x1b4
0x000F7C06: movs      r6, r0
0x000F7C08: add       r2, sp, #0x22c
0x000F7C0A: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher20requestEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE` @ 0xd6460 (172 bytes)

```asm
0x000D6460: ldr       r3, [pc, #0xa0]
0x000D6462: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x000D6466: sub       sp, #0x14
0x000D6468: add       r3, pc
0x000D646A: mov       r4, r0
0x000D646C: mov.w     r0, #0x154
0x000D6470: add       r7, sp, #8
0x000D6472: mov       r6, r1
0x000D6474: mov       r5, r2
0x000D6476: movs      r1, #0
0x000D6478: movs      r2, #4
0x000D647A: add.w     r8, r4, #4
0x000D647E: bl        #0xd5554
0x000D6482: mov       r0, r4
0x000D6484: blx       #0xd01a4
0x000D6488: adds      r0, r7, #4
0x000D648A: blx       #0xd155c
0x000D648E: mov       r0, r8
0x000D6490: blx       #0xccc1c
0x000D6494: str       r0, [r7, #4]
0x000D6496: b         #0xd64c4
0x000D6498: adds      r0, r7, #4
0x000D649A: blx       #0xca048
0x000D649E: ldr.w     sb, [r0]
0x000D64A2: mov       r0, sb
0x000D64A4: blx       #0xd2f00
0x000D64A8: cmp       r0, r5
0x000D64AA: bne       #0xd64be
0x000D64AC: mov       r0, sb
0x000D64AE: mov       r1, r6
0x000D64B0: blx       #0xcc834
0x000D64B4: mov       r0, r4
0x000D64B6: blx       #0xd25a8
0x000D64BA: movs      r0, #0
0x000D64BC: b         #0xd64fa
0x000D64BE: adds      r0, r7, #4
0x000D64C0: blx       #0xccad8
0x000D64C4: mov       r0, r8
0x000D64C6: blx       #0xc9b14
0x000D64CA: mov       r1, r7
0x000D64CC: str       r0, [r7]
0x000D64CE: adds      r0, r7, #4
0x000D64D0: blx       #0xd2fcc
0x000D64D4: mov       sb, r0
0x000D64D6: cmp       r0, #0
0x000D64D8: bne       #0xd6498
0x000D64DA: mov       r0, r4
0x000D64DC: blx       #0xd25a8
0x000D64E0: mov       r0, r5
0x000D64E2: blx       #0xca570
0x000D64E6: ldr       r3, [pc, #0x20]
0x000D64E8: mov       r1, sb
0x000D64EA: movs      r2, #1
0x000D64EC: add       r3, pc
0x000D64EE: str       r0, [sp]
0x000D64F0: mov.w     r0, #0x154
0x000D64F4: bl        #0xd5554
0x000D64F8: movs      r0, #2
0x000D64FA: add.w     r7, r7, #0xc
0x000D64FE: mov       sp, r7
0x000D6500: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x000D6504: strh      r5, [r7, r5]
0x000D6506: movs      r6, r0
0x000D6508: strh      r1, [r7, r4]
0x000D650A: movs      r6, r0
```

#### `_ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` @ 0xee95c (116 bytes)

```asm
0x000EE95C: push      {r4, r7, lr}
0x000EE95E: sub       sp, #0xc
0x000EE960: mov       r4, r0
0x000EE962: mov       r0, r1
0x000EE964: add       r7, sp, #8
0x000EE966: blx       #0xce3b4
0x000EE96A: cbnz      r4, #0xee980
0x000EE96C: ldr       r3, [pc, #0x58]
0x000EE96E: mov.w     r0, #0x154
0x000EE972: mov       r1, r4
0x000EE974: movs      r2, #1
0x000EE976: add       r3, pc
0x000EE978: bl        #0xee15c
0x000EE97C: mov       r0, r4
0x000EE97E: b         #0xee9c0
0x000EE980: mov       r0, r4
0x000EE982: blx       #0xc9fd0
0x000EE986: movw      r2, #0x1301
0x000EE98A: cmp       r0, r2
0x000EE98C: beq       #0xee996
0x000EE98E: movw      r2, #0x1e01
0x000EE992: cmp       r0, r2
0x000EE994: bne       #0xee9a8
0x000EE996: mov       r0, r4
0x000EE998: blx       #0xcb548
0x000EE99C: sub.w     r1, r0, #3
0x000EE9A0: rsbs      r0, r1, #0
0x000EE9A2: adc.w     r0, r0, r1
0x000EE9A6: b         #0xee9c0
0x000EE9A8: blx       #0xcbe14
0x000EE9AC: ldr       r3, [pc, #0x1c]
0x000EE9AE: movs      r1, #0
0x000EE9B0: movs      r2, #1
0x000EE9B2: add       r3, pc
0x000EE9B4: str       r0, [sp]
0x000EE9B6: mov.w     r0, #0x154
0x000EE9BA: bl        #0xee15c
0x000EE9BE: movs      r0, #0
0x000EE9C0: add.w     r7, r7, #4
0x000EE9C4: mov       sp, r7
0x000EE9C6: pop       {r4, r7, pc}
0x000EE9C8: bls       #0xee98e
0x000EE9CA: movs      r6, r0
0x000EE9CC: bls       #0xee99a
0x000EE9CE: movs      r6, r0
```

#### `_ZN12SCALARDAEMON22SDComEventGroupElementC2EPNS_15SDComEventGroupEPKcRKNS_10SDComEvent17InstanceParameterE` @ 0xf5378 (96 bytes)

```asm
0x000F5378: push.w    {r4, r5, r6, r7, r8, lr}
0x000F537C: sub       sp, #8
0x000F537E: mov       r6, r1
0x000F5380: add       r7, sp, #8
0x000F5382: mov       r1, r3
0x000F5384: ldr       r5, [pc, #0x44]
0x000F5386: mov       r4, r0
0x000F5388: mov       r8, r2
0x000F538A: blx       #0xd3198
0x000F538E: ldr       r3, [pc, #0x40]
0x000F5390: add       r5, pc
0x000F5392: mov.w     r0, #0x154
0x000F5396: movs      r1, #0
0x000F5398: ldr       r3, [r5, r3]
0x000F539A: str       r6, [r4, #0x4c]
0x000F539C: add.w     r2, r3, #8
0x000F53A0: adds      r3, #0x24
0x000F53A2: str       r3, [r4, #4]
0x000F53A4: ldr       r3, [pc, #0x2c]
0x000F53A6: str       r2, [r4]
0x000F53A8: movs      r2, #3
0x000F53AA: str.w     r8, [r4, #0x50]
0x000F53AE: add       r3, pc
0x000F53B0: str.w     r8, [sp]
0x000F53B4: bl        #0xf52bc
0x000F53B8: mov       r0, r4
0x000F53BA: mov       sp, r7
0x000F53BC: pop.w     {r4, r5, r6, r7, r8, pc}
0x000F53C0: mov       r0, r4
0x000F53C2: blx       #0xd1714
0x000F53C6: blx       #0xceca8
0x000F53CA: nop       
0x000F53CC: bic       r0, r8, #0x8c0000
0x000F53D0: subs      r0, #0xbc
0x000F53D2: movs      r0, r0
0x000F53D4: stm       r0!, {r0, r1, r4}
0x000F53D6: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv` @ 0xd5fcc (112 bytes)

```asm
0x000D5FCC: push      {r4, r5, r7, lr}
0x000D5FCE: sub       sp, #0x10
0x000D5FD0: mov       r5, r0
0x000D5FD2: add       r7, sp, #0
0x000D5FD4: blx       #0xcea78
0x000D5FD8: mov       r0, r5
0x000D5FDA: blx       #0xd01a4
0x000D5FDE: add.w     r0, r7, #0xc
0x000D5FE2: blx       #0xd155c
0x000D5FE6: b         #0xd600e
0x000D5FE8: mov       r0, r4
0x000D5FEA: blx       #0xccc1c
0x000D5FEE: add.w     r3, r7, #0x10
0x000D5FF2: str       r0, [r3, #-0x4]!
0x000D5FF6: mov       r0, r3
0x000D5FF8: blx       #0xca048
0x000D5FFC: ldr       r0, [r0]
0x000D5FFE: cbz       r0, #0xd6006
0x000D6000: ldr       r3, [r0]
0x000D6002: ldr       r3, [r3, #4]
0x000D6004: blx       r3
0x000D6006: mov       r0, r4
0x000D6008: ldr       r1, [r7, #0xc]
0x000D600A: blx       #0xc9dc0
0x000D600E: adds      r4, r5, #4
0x000D6010: mov       r0, r4
0x000D6012: blx       #0xccc1c
0x000D6016: str       r0, [r7, #8]
0x000D6018: mov       r0, r4
0x000D601A: blx       #0xc9b14
0x000D601E: adds      r1, r7, #4
0x000D6020: str       r0, [r7, #4]
0x000D6022: add.w     r0, r7, #8
0x000D6026: blx       #0xd2fcc
0x000D602A: cmp       r0, #0
0x000D602C: bne       #0xd5fe8
0x000D602E: mov       r0, r5
0x000D6030: blx       #0xd25a8
0x000D6034: add.w     r7, r7, #0x10
0x000D6038: mov       sp, r7
0x000D603A: pop       {r4, r5, r7, pc}
```

#### `_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv` @ 0xebf58 (172 bytes)

```asm
0x000EBF58: push      {r4, r5, r7, lr}
0x000EBF5A: sub       sp, #0x10
0x000EBF5C: add       r7, sp, #8
0x000EBF5E: mov       r4, r0
0x000EBF60: blx       #0xd0114
0x000EBF64: ldr       r3, [pc, #0x90]
0x000EBF66: movs      r1, #0
0x000EBF68: movs      r2, #4
0x000EBF6A: add       r3, pc
0x000EBF6C: str       r0, [sp]
0x000EBF6E: mov       r5, r0
0x000EBF70: mov.w     r0, #0x154
0x000EBF74: bl        #0xebc6c
0x000EBF78: blx       #0xd3224
0x000EBF7C: blx       #0xd0ec4
0x000EBF80: blx       #0xd1840
0x000EBF84: mov       r1, r0
0x000EBF86: cbz       r0, #0xebf96
0x000EBF88: str       r4, [sp]
0x000EBF8A: mov       r1, r5
0x000EBF8C: ldr       r2, [r4, #8]
0x000EBF8E: ldr       r3, [r4, #0xc]
0x000EBF90: blx       #0xcf78c
0x000EBF94: b         #0xebfa4
0x000EBF96: ldr       r3, [pc, #0x64]
0x000EBF98: mov.w     r0, #0x154
0x000EBF9C: movs      r2, #1
0x000EBF9E: add       r3, pc
0x000EBFA0: bl        #0xebc6c
0x000EBFA4: adds      r0, r7, #4
0x000EBFA6: adds      r4, #0x10
0x000EBFA8: blx       #0xcf768
0x000EBFAC: mov       r0, r4
0x000EBFAE: blx       #0xca2e8
0x000EBFB2: str       r0, [r7, #4]
0x000EBFB4: b         #0xebfc8
0x000EBFB6: adds      r0, r7, #4
0x000EBFB8: blx       #0xd1dec
0x000EBFBC: ldr       r0, [r0, #4]
0x000EBFBE: blx       #0xcb8a8
0x000EBFC2: adds      r0, r7, #4
0x000EBFC4: blx       #0xcee80
0x000EBFC8: mov       r0, r4
0x000EBFCA: blx       #0xceb4c
0x000EBFCE: mov       r1, r7
0x000EBFD0: str       r0, [r7]
0x000EBFD2: adds      r0, r7, #4
0x000EBFD4: blx       #0xcfd60
0x000EBFD8: mov       r1, r0
0x000EBFDA: cmp       r0, #0
0x000EBFDC: bne       #0xebfb6
0x000EBFDE: ldr       r3, [pc, #0x20]
0x000EBFE0: mov.w     r0, #0x154
0x000EBFE4: movs      r2, #3
0x000EBFE6: str       r5, [sp]
0x000EBFE8: add       r3, pc
0x000EBFEA: bl        #0xebc6c
0x000EBFEE: add.w     r7, r7, #8
0x000EBFF2: mov       sp, r7
0x000EBFF4: pop       {r4, r5, r7, pc}
0x000EBFF6: nop       
```

#### `_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event` @ 0xd5b50 (208 bytes)

```asm
0x000D5B50: push.w    {r4, r5, r6, r7, r8, lr}
0x000D5B54: sub       sp, #0x10
0x000D5B56: mov       r5, r0
0x000D5B58: add       r7, sp, #8
0x000D5B5A: mov       r0, r1
0x000D5B5C: mov       r4, r1
0x000D5B5E: blx       #0xcc66c
0x000D5B62: mov       r8, r0
0x000D5B64: mov       r0, r4
0x000D5B66: blx       #0xcc2ec
0x000D5B6A: movs      r1, #0x19
0x000D5B6C: mov       r4, r0
0x000D5B6E: blx       #0xd30a0
0x000D5B72: cbz       r0, #0xd5bd0
0x000D5B74: blx       #0xcb20c
0x000D5B78: mov       r6, r0
0x000D5B7A: adds      r0, r7, #4
0x000D5B7C: blx       #0xcdbac
0x000D5B80: mov       r0, r6
0x000D5B82: blx       #0xcdbb8
0x000D5B86: str       r0, [r7, #4]
0x000D5B88: b         #0xd5bbc
0x000D5B8A: adds      r0, r7, #4
0x000D5B8C: blx       #0xcf110
0x000D5B90: mov       r1, r8
0x000D5B92: mov       r3, r0
0x000D5B94: mov       r0, r5
0x000D5B96: ldr       r2, [r3]
0x000D5B98: mov       r3, r4
0x000D5B9A: blx       #0xc9ce4
0x000D5B9E: cbz       r0, #0xd5bb6
0x000D5BA0: blx       #0xced1c
0x000D5BA4: ldr       r3, [pc, #0x70]
0x000D5BA6: movs      r1, #0
0x000D5BA8: movs      r2, #1
0x000D5BAA: add       r3, pc
0x000D5BAC: str       r0, [sp]
0x000D5BAE: mov.w     r0, #0x154
0x000D5BB2: bl        #0xd5554
0x000D5BB6: adds      r0, r7, #4
0x000D5BB8: blx       #0xd12a0
0x000D5BBC: mov       r0, r6
0x000D5BBE: blx       #0xcefb0
0x000D5BC2: mov       r1, r7
0x000D5BC4: str       r0, [r7]
0x000D5BC6: adds      r0, r7, #4
0x000D5BC8: blx       #0xce4d4
0x000D5BCC: cmp       r0, #0
0x000D5BCE: bne       #0xd5b8a
0x000D5BD0: mov       r0, r4
0x000D5BD2: movs      r1, #0x1d
0x000D5BD4: blx       #0xd10bc
0x000D5BD8: cbz       r0, #0xd5be2
0x000D5BDA: blx       #0xd1e8c
0x000D5BDE: mov       r2, r0
0x000D5BE0: b         #0xd5be6
0x000D5BE2: mov.w     r2, #-1
0x000D5BE6: mov       r3, r4
0x000D5BE8: mov       r0, r5
0x000D5BEA: mov       r1, r8
0x000D5BEC: blx       #0xc9ce4
0x000D5BF0: mov       r4, r0
0x000D5BF2: cbz       r0, #0xd5c0a
0x000D5BF4: blx       #0xced1c
0x000D5BF8: ldr       r3, [pc, #0x20]
0x000D5BFA: movs      r1, #0
0x000D5BFC: movs      r2, #1
0x000D5BFE: add       r3, pc
0x000D5C00: str       r0, [sp]
0x000D5C02: mov.w     r0, #0x154
0x000D5C06: bl        #0xd5554
0x000D5C0A: mov       r0, r4
0x000D5C0C: add.w     r7, r7, #8
0x000D5C10: mov       sp, r7
0x000D5C12: pop.w     {r4, r5, r6, r7, r8, pc}
0x000D5C16: nop       
0x000D5C18: ldrh      r7, [r0, r3]
0x000D5C1A: movs      r6, r0
0x000D5C1C: ldrh      r3, [r6, r1]
0x000D5C1E: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15SystemModelInfoC2EPNS_11SystemModelERKNS0_17InstanceParameterE` @ 0xebbd0 (156 bytes)

```asm
0x000EBBD0: push.w    {r4, r5, r6, r7, r8, lr}
0x000EBBD4: sub       sp, #8
0x000EBBD6: ldr       r6, [pc, #0x88]
0x000EBBD8: add       r7, sp, #8
0x000EBBDA: mov       r4, r0
0x000EBBDC: mov       r5, r2
0x000EBBDE: mov       r8, r1
0x000EBBE0: blx       #0xca4d8
0x000EBBE4: ldr       r3, [pc, #0x7c]
0x000EBBE6: add       r6, pc
0x000EBBE8: ldr       r3, [r6, r3]
0x000EBBEA: movs      r6, #0
0x000EBBEC: adds      r3, #8
0x000EBBEE: stm.w     r4, {r3, r8}
0x000EBBF2: ldr       r3, [r5]
0x000EBBF4: add.w     r8, r4, #0x18
0x000EBBF8: mov       r0, r8
0x000EBBFA: str       r3, [r4, #8]
0x000EBBFC: ldr       r3, [r5, #4]
0x000EBBFE: str       r3, [r4, #0xc]
0x000EBC00: ldrb      r3, [r5, #8]
0x000EBC02: strb      r3, [r4, #0x10]
0x000EBC04: ldr       r3, [r5, #0xc]
0x000EBC06: str       r3, [r4, #0x14]
0x000EBC08: blx       #0xced04
0x000EBC0C: b         #0xebc16
0x000EBC0E: mov       r0, r4
0x000EBC10: blx       #0xcf484
0x000EBC14: adds      r6, #0xc
0x000EBC16: ldr       r3, [r5, #0x10]
0x000EBC18: adds      r1, r3, r6
0x000EBC1A: ldr       r3, [r3, r6]
0x000EBC1C: cmp       r3, #0
0x000EBC1E: bne       #0xebc0e
0x000EBC20: ldr       r0, [r4, #4]
0x000EBC22: blx       #0xc9b44
0x000EBC26: blx       #0xcb6b4
0x000EBC2A: mov       r5, r0
0x000EBC2C: mov       r0, r4
0x000EBC2E: blx       #0xcdc7c
0x000EBC32: ldr       r3, [pc, #0x34]
0x000EBC34: movs      r1, #0
0x000EBC36: movs      r2, #4
0x000EBC38: add       r3, pc
0x000EBC3A: str       r5, [sp]
0x000EBC3C: str       r0, [sp, #4]
0x000EBC3E: mov.w     r0, #0x154
0x000EBC42: bl        #0xeaaac
0x000EBC46: mov       r0, r4
0x000EBC48: mov       sp, r7
0x000EBC4A: pop.w     {r4, r5, r6, r7, r8, pc}
0x000EBC4E: mov       r0, r8
0x000EBC50: blx       #0xcada0
0x000EBC54: mov       r0, r4
0x000EBC56: blx       #0xcc480
0x000EBC5A: blx       #0xceca8
0x000EBC5E: nop       
0x000EBC60: ldrh      r2, [r2, #0x1e]
0x000EBC62: movs      r5, r1
0x000EBC64: adds      r5, #0xc
0x000EBC66: movs      r0, r0
0x000EBC68: stcl      p0, c0, [lr], #0x18
```

#### `_ZN12SCALARDAEMON15EventDispatcher16createSDComEventEv` @ 0xd60a4 (140 bytes)

```asm
0x000D60A4: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000D60A8: sub       sp, #8
0x000D60AA: ldr       r5, [pc, #0x78]
0x000D60AC: movs      r4, #0
0x000D60AE: add       r7, sp, #0
0x000D60B0: add       r5, pc
0x000D60B2: mov       r8, r0
0x000D60B4: blx       #0xd01a4
0x000D60B8: mov       r6, r4
0x000D60BA: b         #0xd60e2
0x000D60BC: movs      r0, #0x4c
0x000D60BE: blx       #0xc97d0
0x000D60C2: movs      r1, #0x1c
0x000D60C4: mla       r1, r1, r6, sl
0x000D60C8: mov       sb, r0
0x000D60CA: blx       #0xcfe64
0x000D60CE: add.w     r1, r7, #8
0x000D60D2: add.w     r0, r8, #4
0x000D60D6: adds      r6, #1
0x000D60D8: adds      r4, #0x1c
0x000D60DA: str       sb, [r1, #-0x4]!
0x000D60DE: blx       #0xd17ec
0x000D60E2: ldr       r3, [pc, #0x44]
0x000D60E4: ldr.w     sl, [r5, r3]
0x000D60E8: ldr.w     sb, [r4, sl]
0x000D60EC: cmp.w     sb, #0
0x000D60F0: bne       #0xd60bc
0x000D60F2: mov       r0, r8
0x000D60F4: blx       #0xd25a8
0x000D60F8: ldr       r3, [pc, #0x30]
0x000D60FA: mov.w     r0, #0x154
0x000D60FE: mov       r1, sb
0x000D6100: movs      r2, #3
0x000D6102: add       r3, pc
0x000D6104: bl        #0xd5554
0x000D6108: mov       r0, r8
0x000D610A: blx       #0xca964
0x000D610E: add.w     r7, r7, #8
0x000D6112: mov       sp, r7
0x000D6114: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x000D6118: mov       r0, sb
0x000D611A: blx       #0xce040
0x000D611E: blx       #0xceca8
0x000D6122: nop       
0x000D6124: b         #0xd5f38
0x000D6126: movs      r6, r1
0x000D6128: subs      r3, #0x6c
0x000D612A: movs      r0, r0
0x000D612C: ldrsb     r6, [r3, r0]
0x000D612E: movs      r6, r0
```

#### `_ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` @ 0xf0fa4 (360 bytes)

```asm
0x000F0FA4: push.w    {r4, r5, r6, r7, r8, lr}
0x000F0FA8: sub       sp, #0x10
0x000F0FAA: mov       r4, r0
0x000F0FAC: add       r7, sp, #8
0x000F0FAE: mov       r0, r2
0x000F0FB0: mov       r5, r2
0x000F0FB2: blx       #0xce3b4
0x000F0FB6: movw      r3, #0x1203
0x000F0FBA: cmp       r4, r3
0x000F0FBC: beq       #0xf0fd4
0x000F0FBE: mov       r0, r4
0x000F0FC0: blx       #0xcfc20
0x000F0FC4: ldr       r3, [pc, #0x12c]
0x000F0FC6: movs      r1, #0
0x000F0FC8: movs      r2, #1
0x000F0FCA: add       r3, pc
0x000F0FCC: str       r0, [sp]
0x000F0FCE: mov.w     r0, #0x154
0x000F0FD2: b         #0xf1054
0x000F0FD4: blx       #0xd3224
0x000F0FD8: blx       #0xd107c
0x000F0FDC: movw      r1, #0x1213
0x000F0FE0: mov       r8, r0
0x000F0FE2: blx       #0xd0350
0x000F0FE6: mov       r4, r0
0x000F0FE8: cbnz      r0, #0xf0ffe
0x000F0FEA: ldr       r3, [pc, #0x10c]
0x000F0FEC: mov.w     r0, #0x154
0x000F0FF0: mov       r1, r4
0x000F0FF2: movs      r2, #1
0x000F0FF4: add       r3, pc
0x000F0FF6: mov       r6, r4
0x000F0FF8: bl        #0xee15c
0x000F0FFC: b         #0xf10a0
0x000F0FFE: blx       #0xce254
0x000F1002: cmp       r0, #0
0x000F1004: beq       #0xf109e
0x000F1006: mov       r0, r4
0x000F1008: blx       #0xc9a9c
0x000F100C: cmp       r0, #0
0x000F100E: beq       #0xf109e
0x000F1010: b         #0xf10b6
0x000F1012: ldr       r3, [pc, #0xe8]
0x000F1014: mov.w     r0, #0x154
0x000F1018: mov       r1, r6
0x000F101A: movs      r2, #1
0x000F101C: add       r3, pc
0x000F101E: bl        #0xee15c
0x000F1022: b         #0xf10a0
0x000F1024: blx       #0xce254
0x000F1028: cmp       r0, #0
0x000F102A: beq       #0xf109e
0x000F102C: mov       r0, r4
0x000F102E: blx       #0xc9a9c
0x000F1032: cmp       r0, #2
0x000F1034: bne       #0xf10c8
0x000F1036: mov       r0, r6
0x000F1038: blx       #0xc9a9c
0x000F103C: cmp       r0, #0
0x000F103E: beq       #0xf109e
0x000F1040: b         #0xf10c8
0x000F1042: blx       #0xced1c
0x000F1046: ldr       r3, [pc, #0xb8]
0x000F1048: movs      r1, #0
0x000F104A: movs      r2, #1
0x000F104C: add       r3, pc
0x000F104E: str       r0, [sp]
0x000F1050: mov.w     r0, #0x154
0x000F1054: bl        #0xee15c
0x000F1058: movs      r6, #0
0x000F105A: b         #0xf10a0
0x000F105C: ldr       r3, [pc, #0xa4]
0x000F105E: ldr       r2, [r7, #4]
0x000F1060: add       r3, pc
0x000F1062: ldr       r3, [r3]
0x000F1064: cmp       r2, r3
0x000F1066: beq       #0xf10a0
0x000F1068: movs      r0, #0x10
0x000F106A: blx       #0xc97d0
0x000F106E: movw      r1, #0x109
0x000F1072: mov       r2, r6
0x000F1074: mov       r4, r0
0x000F1076: blx       #0xd08f0
0x000F107A: ldr       r1, [r7, #4]
0x000F107C: mov       r0, r4
0x000F107E: blx       #0xcf32c
0x000F1082: add.w     r1, r7, #8
0x000F1086: mov       r0, r5
0x000F1088: movs      r6, #1
0x000F108A: str       r4, [r1, #-0x8]!
0x000F108E: mov       r1, r7
0x000F1090: blx       #0xd2c2c
0x000F1094: ldr       r3, [pc, #0x70]
0x000F1096: ldr       r2, [r7, #4]
0x000F1098: add       r3, pc
0x000F109A: str       r2, [r3]
0x000F109C: b         #0xf10a0
0x000F109E: mov       r6, r0
0x000F10A0: mov       r0, r6
0x000F10A2: add.w     r7, r7, #8
0x000F10A6: mov       sp, r7
0x000F10A8: pop.w     {r4, r5, r6, r7, r8, pc}
0x000F10AC: mov       r0, r4
0x000F10AE: blx       #0xce040
0x000F10B2: blx       #0xceca8
0x000F10B6: mov       r0, r8
0x000F10B8: movw      r1, #0x1215
0x000F10BC: blx       #0xd0350
0x000F10C0: mov       r6, r0
0x000F10C2: cmp       r0, #0
0x000F10C4: bne       #0xf1024
0x000F10C6: b         #0xf1012
0x000F10C8: add.w     r8, r7, #8
0x000F10CC: mov.w     r3, #-1
0x000F10D0: mov       r0, r4
0x000F10D2: str       r3, [r8, #-0x4]!
0x000F10D6: blx       #0xc9a9c
0x000F10DA: mov       r4, r0
0x000F10DC: mov       r0, r6
0x000F10DE: blx       #0xc9a9c
0x000F10E2: mov       r1, r4
0x000F10E4: mov       r2, r0
0x000F10E6: mov       r0, r8
0x000F10E8: blx       #0xcda90
0x000F10EC: mov       r6, r0
0x000F10EE: cmp       r0, #0
0x000F10F0: beq       #0xf105c
0x000F10F2: b         #0xf1042
0x000F10F4: bmi       #0xf10ce
0x000F10F6: movs      r6, r0
0x000F10F8: bpl       #0xf1106
0x000F10FA: movs      r6, r0
0x000F10FC: bpl       #0xf115a
0x000F10FE: movs      r6, r0
0x000F1100: bpl       #0xf119e
0x000F1102: movs      r6, r0
0x000F1104: movs      r2, #0x18
0x000F1106: movs      r6, r1
0x000F1108: movs      r1, #0xe0
0x000F110A: movs      r6, r1
```

#### `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0xd79ac (28 bytes)

```asm
0x000D79AC: push      {r4, r7, lr}
0x000D79AE: sub       sp, #0xc
0x000D79B0: mov       r4, r2
0x000D79B2: mov.w     r2, #-1
0x000D79B6: str       r3, [sp]
0x000D79B8: add       r7, sp, #8
0x000D79BA: mov       r3, r4
0x000D79BC: blx       #0xca8ac
0x000D79C0: add.w     r7, r7, #4
0x000D79C4: mov       sp, r7
0x000D79C6: pop       {r4, r7, pc}
```

#### `_ZN12SCALARDAEMON11SystemModelC1ERKNS0_17InstanceParameterE` @ 0xeca2c (132 bytes)

```asm
0x000ECA2C: push.w    {r4, r5, r6, r7, r8, lr}
0x000ECA30: sub       sp, #8
0x000ECA32: ldr       r6, [pc, #0x70]
0x000ECA34: add       r7, sp, #8
0x000ECA36: mov       r4, r0
0x000ECA38: mov       r5, r1
0x000ECA3A: blx       #0xca4d8
0x000ECA3E: ldr       r3, [pc, #0x68]
0x000ECA40: add       r6, pc
0x000ECA42: add.w     r8, r4, #0x10
0x000ECA46: mov       r0, r8
0x000ECA48: ldr       r3, [r6, r3]
0x000ECA4A: movs      r6, #0
0x000ECA4C: adds      r3, #8
0x000ECA4E: str       r3, [r4]
0x000ECA50: ldr       r3, [r5]
0x000ECA52: str       r3, [r4, #4]
0x000ECA54: ldr       r3, [r5, #4]
0x000ECA56: str       r3, [r4, #8]
0x000ECA58: ldr       r3, [r5, #8]
0x000ECA5A: str       r3, [r4, #0xc]
0x000ECA5C: blx       #0xc9d00
0x000ECA60: b         #0xeca6a
0x000ECA62: mov       r0, r4
0x000ECA64: blx       #0xcbb1c
0x000ECA68: adds      r6, #4
0x000ECA6A: ldr       r3, [r5, #0xc]
0x000ECA6C: ldr       r1, [r3, r6]
0x000ECA6E: cmp.w     r1, #-1
0x000ECA72: bne       #0xeca62
0x000ECA74: ldr       r0, [r4, #4]
0x000ECA76: blx       #0xcb6b4
0x000ECA7A: ldr       r3, [pc, #0x30]
0x000ECA7C: movs      r1, #0
0x000ECA7E: str       r0, [sp]
0x000ECA80: movs      r2, #3
0x000ECA82: mov.w     r0, #0x154
0x000ECA86: add       r3, pc
0x000ECA88: bl        #0xebc6c
0x000ECA8C: mov       r0, r4
0x000ECA8E: mov       sp, r7
0x000ECA90: pop.w     {r4, r5, r6, r7, r8, pc}
0x000ECA94: mov       r0, r8
0x000ECA96: blx       #0xcfec8
0x000ECA9A: mov       r0, r4
0x000ECA9C: blx       #0xcc480
0x000ECAA0: blx       #0xceca8
0x000ECAA4: ldrb      r0, [r7, #0x15]
0x000ECAA6: movs      r5, r1
0x000ECAA8: adds      r5, #0xe4
0x000ECAAA: movs      r0, r0
0x000ECAAC: b         #0xed254
0x000ECAAE: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcherC2Ev` @ 0xd6552 (82 bytes)

```asm
0x000D6552: push.w    {r4, r5, r6, r7, r8, lr}
0x000D6556: mov       r4, r0
0x000D6558: add.w     r8, r0, #4
0x000D655C: add       r7, sp, #0
0x000D655E: mov       r0, r8
0x000D6560: add.w     r6, r4, #0xc
0x000D6564: blx       #0xcb278
0x000D6568: mov       r0, r6
0x000D656A: blx       #0xd10e0
0x000D656E: add.w     r0, r4, #0x14
0x000D6572: movs      r1, #0
0x000D6574: blx       #0xc9960
0x000D6578: movs      r0, #0x4c
0x000D657A: blx       #0xc97d0
0x000D657E: mov       r5, r0
0x000D6580: blx       #0xd0e34
0x000D6584: str       r5, [r4]
0x000D6586: mov       r0, r4
0x000D6588: pop.w     {r4, r5, r6, r7, r8, pc}
0x000D658C: mov       r0, r5
0x000D658E: blx       #0xce040
0x000D6592: b         #0xd6594
0x000D6594: mov       r0, r6
0x000D6596: blx       #0xcf20c
0x000D659A: mov       r0, r8
0x000D659C: blx       #0xcd65c
0x000D65A0: blx       #0xceca8
```

#### `_ZN12SCALARDAEMON15EventDispatcher15dispatchSDEventENS_11SD_EVENT_IDEPK9ParamList` @ 0xd5866 (122 bytes)

```asm
0x000D5866: push.w    {r4, r5, r6, r7, r8, lr}
0x000D586A: sub       sp, #8
0x000D586C: mov       r8, r0
0x000D586E: add       r7, sp, #0
0x000D5870: mov       r6, r1
0x000D5872: ldr       r0, [r0]
0x000D5874: mov       r5, r2
0x000D5876: blx       #0xd232c
0x000D587A: mov       r4, r0
0x000D587C: cbz       r0, #0xd58bc
0x000D587E: adds      r0, r7, #4
0x000D5880: blx       #0xd1390
0x000D5884: mov       r0, r4
0x000D5886: blx       #0xd19a0
0x000D588A: str       r0, [r7, #4]
0x000D588C: b         #0xd58a8
0x000D588E: adds      r0, r7, #4
0x000D5890: blx       #0xce3a8
0x000D5894: ldr       r0, [r0]
0x000D5896: cbz       r0, #0xd58a2
0x000D5898: ldr       r3, [r0]
0x000D589A: mov       r1, r6
0x000D589C: mov       r2, r5
0x000D589E: ldr       r3, [r3, #8]
0x000D58A0: blx       r3
0x000D58A2: adds      r0, r7, #4
0x000D58A4: blx       #0xcfa14
0x000D58A8: mov       r0, r4
0x000D58AA: blx       #0xd242c
0x000D58AE: mov       r1, r7
0x000D58B0: str       r0, [r7]
0x000D58B2: adds      r0, r7, #4
0x000D58B4: blx       #0xc9648
0x000D58B8: cmp       r0, #0
0x000D58BA: bne       #0xd588e
0x000D58BC: ldr.w     r0, [r8]
0x000D58C0: blx       #0xd2bf0
0x000D58C4: blx       #0xd3224
0x000D58C8: blx       #0xd1544
0x000D58CC: mov       r1, r6
0x000D58CE: mov       r2, r5
0x000D58D0: blx       #0xcc0d8
0x000D58D4: movs      r0, #0
0x000D58D6: add.w     r7, r7, #8
0x000D58DA: mov       sp, r7
0x000D58DC: pop.w     {r4, r5, r6, r7, r8, pc}
```

#### `_ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` @ 0xf16e4 (292 bytes)

```asm
0x000F16E4: push.w    {r4, r5, r6, r7, r8, lr}
0x000F16E8: sub       sp, #0x10
0x000F16EA: mov       r4, r0
0x000F16EC: add       r7, sp, #8
0x000F16EE: mov       r0, r2
0x000F16F0: mov       r8, r2
0x000F16F2: blx       #0xce3b4
0x000F16F6: movw      r3, #0x131a
0x000F16FA: cmp       r4, r3
0x000F16FC: beq       #0xf171e
0x000F16FE: cmp       r4, #2
0x000F1700: beq       #0xf171e
0x000F1702: mov       r0, r4
0x000F1704: blx       #0xcfc20
0x000F1708: ldr       r3, [pc, #0xf0]
0x000F170A: movs      r1, #0
0x000F170C: movs      r2, #1
0x000F170E: add       r3, pc
0x000F1710: str       r0, [sp]
0x000F1712: mov.w     r0, #0x154
0x000F1716: bl        #0xee15c
0x000F171A: movs      r0, #0
0x000F171C: b         #0xf17e4
0x000F171E: blx       #0xd3224
0x000F1722: blx       #0xd107c
0x000F1726: movw      r1, #0x1354
0x000F172A: mov       r6, r0
0x000F172C: blx       #0xd0350
0x000F1730: mov       r4, r0
0x000F1732: cbnz      r0, #0xf1748
0x000F1734: ldr       r3, [pc, #0xc8]
0x000F1736: mov.w     r0, #0x154
0x000F173A: mov       r1, r4
0x000F173C: movs      r2, #1
0x000F173E: add       r3, pc
0x000F1740: bl        #0xee15c
0x000F1744: mov       r0, r4
0x000F1746: b         #0xf17e4
0x000F1748: ldr       r3, [r0]
0x000F174A: ldr       r3, [r3, #0xc]
0x000F174C: blx       r3
0x000F174E: mov       r0, r4
0x000F1750: blx       #0xce254
0x000F1754: cmp       r0, #0
0x000F1756: beq       #0xf17e4
0x000F1758: mov       r0, r6
0x000F175A: movw      r1, #0x1355
0x000F175E: blx       #0xd0350
0x000F1762: mov       r5, r0
0x000F1764: cbnz      r0, #0xf177a
0x000F1766: ldr       r3, [pc, #0x9c]
0x000F1768: mov.w     r0, #0x154
0x000F176C: mov       r1, r5
0x000F176E: movs      r2, #1
0x000F1770: add       r3, pc
0x000F1772: bl        #0xee15c
0x000F1776: mov       r0, r5
0x000F1778: b         #0xf17e4
0x000F177A: ldr       r3, [r0]
0x000F177C: ldr       r3, [r3, #0xc]
0x000F177E: blx       r3
0x000F1780: mov       r0, r5
0x000F1782: blx       #0xce254
0x000F1786: cbz       r0, #0xf17e4
0x000F1788: movs      r0, #0x10
0x000F178A: blx       #0xc97d0
0x000F178E: movs      r1, #0x38
0x000F1790: movs      r2, #0
0x000F1792: mov       r6, r0
0x000F1794: blx       #0xd08f0
0x000F1798: mov       r0, r4
0x000F179A: blx       #0xcd914
0x000F179E: mov       r1, r0
0x000F17A0: mov       r0, r6
0x000F17A2: blx       #0xcf32c
0x000F17A6: add.w     r1, r7, #8
0x000F17AA: mov       r0, r8
0x000F17AC: str       r6, [r1, #-0x4]!
0x000F17B0: blx       #0xd2c2c
0x000F17B4: movs      r0, #0x10
0x000F17B6: blx       #0xc97d0
0x000F17BA: movs      r1, #0x39
0x000F17BC: movs      r2, #0
0x000F17BE: mov       r4, r0
0x000F17C0: blx       #0xd08f0
0x000F17C4: mov       r0, r5
0x000F17C6: blx       #0xcd914
0x000F17CA: mov       r1, r0
0x000F17CC: mov       r0, r4
0x000F17CE: blx       #0xcf32c
0x000F17D2: add.w     r1, r7, #8
0x000F17D6: mov       r0, r8
0x000F17D8: str       r4, [r1, #-0x8]!
0x000F17DC: mov       r1, r7
0x000F17DE: blx       #0xd2c2c
0x000F17E2: movs      r0, #1
0x000F17E4: add.w     r7, r7, #8
0x000F17E8: mov       sp, r7
0x000F17EA: pop.w     {r4, r5, r6, r7, r8, pc}
0x000F17EE: mov       r0, r6
0x000F17F0: b         #0xf17f4
0x000F17F2: mov       r0, r4
0x000F17F4: blx       #0xce040
0x000F17F8: blx       #0xceca8
0x000F17FC: blo       #0xf1810
0x000F17FE: movs      r6, r0
0x000F1800: blo       #0xf1846
0x000F1802: movs      r6, r0
0x000F1804: blo       #0xf188a
0x000F1806: movs      r6, r0
```

#### `_ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv` @ 0xd3754 (8 bytes)

```asm
0x000D3754: push      {r7, lr}
0x000D3756: add       r7, sp, #0
0x000D3758: ldr       r0, [r0]
0x000D375A: pop       {r7, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher21deleteSDComEventGroupEv` @ 0xd5e9a (114 bytes)

```asm
0x000D5E9A: push      {r4, r5, r6, r7, lr}
0x000D5E9C: sub       sp, #0x14
0x000D5E9E: add       r7, sp, #0
0x000D5EA0: mov       r5, r0
0x000D5EA2: blx       #0xd01a4
0x000D5EA6: add.w     r0, r7, #0xc
0x000D5EAA: blx       #0xd1b2c
0x000D5EAE: b         #0xd5edc
0x000D5EB0: mov       r0, r4
0x000D5EB2: blx       #0xd0a20
0x000D5EB6: add.w     r3, r7, #0x10
0x000D5EBA: str       r0, [r3, #-0x4]!
0x000D5EBE: mov       r0, r3
0x000D5EC0: blx       #0xcc22c
0x000D5EC4: ldr       r6, [r0]
0x000D5EC6: cbz       r6, #0xd5ed4
0x000D5EC8: mov       r0, r6
0x000D5ECA: blx       #0xccd20
0x000D5ECE: mov       r0, r6
0x000D5ED0: blx       #0xce040
0x000D5ED4: mov       r0, r4
0x000D5ED6: ldr       r1, [r7, #0xc]
0x000D5ED8: blx       #0xcb2d8
0x000D5EDC: add.w     r4, r5, #0xc
0x000D5EE0: mov       r0, r4
0x000D5EE2: blx       #0xd0a20
0x000D5EE6: str       r0, [r7, #8]
0x000D5EE8: mov       r0, r4
0x000D5EEA: blx       #0xd26cc
0x000D5EEE: adds      r1, r7, #4
0x000D5EF0: str       r0, [r7, #4]
0x000D5EF2: add.w     r0, r7, #8
0x000D5EF6: blx       #0xce04c
0x000D5EFA: cmp       r0, #0
0x000D5EFC: bne       #0xd5eb0
0x000D5EFE: mov       r0, r5
0x000D5F00: blx       #0xd25a8
0x000D5F04: add.w     r7, r7, #0x14
0x000D5F08: mov       sp, r7
0x000D5F0A: pop       {r4, r5, r6, r7, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher16dispatchKeyEventENS_8KEY_CODEENS_9KEY_STATEE` @ 0xd5648 (64 bytes)

```asm
0x000D5648: push      {r4, r7, lr}
0x000D564A: sub       sp, #0xc
0x000D564C: add       r7, sp, #8
0x000D564E: mov       r4, r1
0x000D5650: blx       #0xd3224
0x000D5654: blx       #0xd1544
0x000D5658: cmp       r4, #2
0x000D565A: bhi       #0xd5668
0x000D565C: movw      r1, #0x102c
0x000D5660: blx       #0xd2738
0x000D5664: movs      r0, #0
0x000D5666: b         #0xd567c
0x000D5668: ldr       r3, [pc, #0x18]
0x000D566A: mov.w     r0, #0x154
0x000D566E: movs      r1, #0
0x000D5670: movs      r2, #1
0x000D5672: add       r3, pc
0x000D5674: str       r4, [sp]
0x000D5676: bl        #0xd5554
0x000D567A: movs      r0, #2
0x000D567C: add.w     r7, r7, #4
0x000D5680: mov       sp, r7
0x000D5682: pop       {r4, r7, pc}
0x000D5684: ldrsh     r6, [r4, r3]
0x000D5686: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher5clearEv` @ 0xd6130 (90 bytes)

```asm
0x000D6130: push      {r4, r5, r7, lr}
0x000D6132: sub       sp, #8
0x000D6134: mov       r4, r0
0x000D6136: add       r7, sp, #0
0x000D6138: adds      r5, r4, #4
0x000D613A: ldr       r0, [r0]
0x000D613C: blx       #0xce100
0x000D6140: mov       r0, r4
0x000D6142: blx       #0xd01a4
0x000D6146: adds      r0, r7, #4
0x000D6148: blx       #0xd155c
0x000D614C: mov       r0, r5
0x000D614E: blx       #0xccc1c
0x000D6152: str       r0, [r7, #4]
0x000D6154: b         #0xd6168
0x000D6156: adds      r0, r7, #4
0x000D6158: blx       #0xca048
0x000D615C: ldr       r0, [r0]
0x000D615E: blx       #0xd0044
0x000D6162: adds      r0, r7, #4
0x000D6164: blx       #0xccad8
0x000D6168: mov       r0, r5
0x000D616A: blx       #0xc9b14
0x000D616E: mov       r1, r7
0x000D6170: str       r0, [r7]
0x000D6172: adds      r0, r7, #4
0x000D6174: blx       #0xd2fcc
0x000D6178: cmp       r0, #0
0x000D617A: bne       #0xd6156
0x000D617C: mov       r0, r4
0x000D617E: blx       #0xd25a8
0x000D6182: add.w     r7, r7, #8
0x000D6186: mov       sp, r7
0x000D6188: pop       {r4, r5, r7, pc}
```

#### `_ZN12SCALARDAEMON30CameraEventAutoFocusModeInitCbEv` @ 0xee350 (20 bytes)

```asm
0x000EE350: ldr       r3, [pc, #0xc]
0x000EE352: mov.w     r2, #-1
0x000EE356: push      {r7, lr}
0x000EE358: add       r3, pc
0x000EE35A: add       r7, sp, #0
0x000EE35C: str       r2, [r3]
0x000EE35E: pop       {r7, pc}
0x000EE360: ldr       r7, [pc, #0xc0]
0x000EE362: movs      r6, r1
```

#### `_ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv` @ 0xea290 (236 bytes)

```asm
0x000EA290: ldr       r3, [pc, #0xd8]
0x000EA292: movs      r1, #0
0x000EA294: push      {r4, r5, r7, lr}
0x000EA296: sub       sp, #0x10
0x000EA298: movs      r2, #4
0x000EA29A: add       r3, pc
0x000EA29C: mov       r5, r0
0x000EA29E: add       r7, sp, #8
0x000EA2A0: mov.w     r0, #0x154
0x000EA2A4: bl        #0xe9e04
0x000EA2A8: blx       #0xd3224
0x000EA2AC: blx       #0xd0ec4
0x000EA2B0: mov       r1, r0
0x000EA2B2: cbz       r0, #0xea2be
0x000EA2B4: blx       #0xd1840
0x000EA2B8: mov       r4, r0
0x000EA2BA: cbnz      r0, #0xea2ce
0x000EA2BC: b         #0xea302
0x000EA2BE: ldr       r3, [pc, #0xb0]
0x000EA2C0: mov.w     r0, #0x154
0x000EA2C4: movs      r2, #1
0x000EA2C6: add       r3, pc
0x000EA2C8: bl        #0xe9e04
0x000EA2CC: b         #0xea302
0x000EA2CE: movs      r2, #0x10
0x000EA2D0: movs      r3, #0
0x000EA2D2: ldr       r1, [pc, #0x8c]
0x000EA2D4: blx       #0xce7bc
0x000EA2D8: movs      r2, #0x11
0x000EA2DA: movs      r3, #0
0x000EA2DC: mov       r0, r4
0x000EA2DE: ldr       r1, [pc, #0x84]
0x000EA2E0: blx       #0xce7bc
0x000EA2E4: movs      r2, #0x1e
0x000EA2E6: movs      r3, #0
0x000EA2E8: mov       r0, r4
0x000EA2EA: ldr       r1, [pc, #0x7c]
0x000EA2EC: blx       #0xce7bc
0x000EA2F0: movs      r3, #0
0x000EA2F2: mov       r0, r4
0x000EA2F4: str       r3, [sp]
0x000EA2F6: ldr       r1, [pc, #0x70]
0x000EA2F8: movs      r2, #1
0x000EA2FA: adds      r3, #0x1f
0x000EA2FC: blx       #0xca8ac
0x000EA300: b         #0xea312
0x000EA302: ldr       r3, [pc, #0x70]
0x000EA304: mov.w     r0, #0x154
0x000EA308: movs      r1, #0
0x000EA30A: movs      r2, #1
0x000EA30C: add       r3, pc
0x000EA30E: bl        #0xe9e04
0x000EA312: adds      r0, r7, #4
0x000EA314: blx       #0xce6f4
0x000EA318: mov       r0, r5
0x000EA31A: blx       #0xcd230
0x000EA31E: str       r0, [r7, #4]
0x000EA320: b         #0xea334
0x000EA322: adds      r0, r7, #4
0x000EA324: blx       #0xccd2c
0x000EA328: ldr       r0, [r0, #4]
0x000EA32A: blx       #0xd1028
0x000EA32E: adds      r0, r7, #4
0x000EA330: blx       #0xd2df8
0x000EA334: mov       r0, r5
0x000EA336: blx       #0xcb754
0x000EA33A: mov       r1, r7
0x000EA33C: str       r0, [r7]
0x000EA33E: adds      r0, r7, #4
0x000EA340: blx       #0xd2088
0x000EA344: mov       r1, r0
0x000EA346: cmp       r0, #0
0x000EA348: bne       #0xea322
0x000EA34A: ldr       r3, [pc, #0x2c]
0x000EA34C: mov.w     r0, #0x154
0x000EA350: movs      r2, #3
0x000EA352: add       r3, pc
0x000EA354: bl        #0xe9e04
0x000EA358: add.w     r7, r7, #8
0x000EA35C: mov       sp, r7
0x000EA35E: pop       {r4, r5, r7, pc}
0x000EA360: movs      r0, #7
0x000EA362: asrs      r1, r0, #4
0x000EA364: ands      r3, r1
0x000EA366: asrs      r0, r0, #4
0x000EA368: ands      r1, r0
0x000EA36A: asrs      r1, r0, #4
0x000EA36C: stc       p0, c0, [r8, #-0x18]
0x000EA370: ldc       p0, c0, [lr, #-0x18]
0x000EA374: stc       p0, c0, [sb, #-0x18]!
0x000EA378: ldc       p0, c0, [r2, #-0x18]!
```

#### `_ZN12SCALARDAEMON38CommandProcessorCameraSetFileEventMode14AsyncProcessor13registerEventEb` @ 0x11292c (92 bytes)

```asm
0x0011292C: push.w    {r4, r5, r6, r7, r8, lr}
0x00112930: add       r7, sp, #0
0x00112932: mov       r6, r1
0x00112934: mov       r4, r0
0x00112936: blx       #0xd3224
0x0011293A: blx       #0xd0ec4
0x0011293E: mov       r5, r0
0x00112940: cbnz      r0, #0x112958
0x00112942: ldr       r3, [pc, #0x40]
0x00112944: mov.w     r0, #0x154
0x00112948: mov       r1, r5
0x0011294A: movs      r2, #1
0x0011294C: add       r3, pc
0x0011294E: bl        #0x1127b0
0x00112952: movs      r0, #1
0x00112954: pop.w     {r4, r5, r6, r7, r8, pc}
0x00112958: ldr       r0, [r4, #4]
0x0011295A: blx       #0xca2ac
0x0011295E: blx       #0xcf884
0x00112962: mov       r1, r0
0x00112964: cbz       r6, #0x112974
0x00112966: mov       r0, r5
0x00112968: movw      r2, #0x2004
0x0011296C: pop.w     {r4, r5, r6, r7, r8, lr}
0x00112970: b.w       #0xcdbf8
0x00112974: mov       r0, r5
0x00112976: movw      r2, #0x2004
0x0011297A: pop.w     {r4, r5, r6, r7, r8, lr}
0x0011297E: b.w       #0xca6a4
0x00112982: nop       
0x00112984: ldrb      r7, [r2, #0xd]
0x00112986: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher20initializeSDComEventEv` @ 0xd603c (104 bytes)

```asm
0x000D603C: push      {r4, r5, r6, r7, lr}
0x000D603E: sub       sp, #0xc
0x000D6040: mov       r4, r0
0x000D6042: add       r7, sp, #0
0x000D6044: adds      r5, r4, #4
0x000D6046: blx       #0xd01a4
0x000D604A: adds      r0, r7, #4
0x000D604C: blx       #0xd155c
0x000D6050: mov       r0, r5
0x000D6052: blx       #0xccc1c
0x000D6056: str       r0, [r7, #4]
0x000D6058: b         #0xd606c
0x000D605A: adds      r0, r7, #4
0x000D605C: blx       #0xca048
0x000D6060: ldr       r0, [r0]
0x000D6062: blx       #0xce7f8
0x000D6066: adds      r0, r7, #4
0x000D6068: blx       #0xccad8
0x000D606C: mov       r0, r5
0x000D606E: blx       #0xc9b14
0x000D6072: mov       r1, r7
0x000D6074: str       r0, [r7]
0x000D6076: adds      r0, r7, #4
0x000D6078: blx       #0xd2fcc
0x000D607C: mov       r6, r0
0x000D607E: cmp       r0, #0
0x000D6080: bne       #0xd605a
0x000D6082: mov       r0, r4
0x000D6084: blx       #0xd25a8
0x000D6088: ldr       r3, [pc, #0x14]
0x000D608A: mov.w     r0, #0x154
0x000D608E: mov       r1, r6
0x000D6090: movs      r2, #3
0x000D6092: add       r3, pc
0x000D6094: bl        #0xd5554
0x000D6098: add.w     r7, r7, #0xc
0x000D609C: mov       sp, r7
0x000D609E: pop       {r4, r5, r6, r7, pc}
0x000D60A0: ldrsb     r1, [r3, r1]
0x000D60A2: movs      r6, r0
```

#### `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` @ 0xee4f8 (356 bytes)

```asm
0x000EE4F8: push.w    {r3, r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000EE4FC: add       r7, sp, #0
0x000EE4FE: blx       #0xd3224
0x000EE502: blx       #0xd107c
0x000EE506: movw      r1, #0x12db
0x000EE50A: mov       r4, r0
0x000EE50C: blx       #0xd0350
0x000EE510: mov       sl, r0
0x000EE512: cbnz      r0, #0xee522
0x000EE514: ldr       r3, [pc, #0x124]
0x000EE516: mov.w     r0, #0x154
0x000EE51A: mov       r1, sl
0x000EE51C: movs      r2, #1
0x000EE51E: add       r3, pc
0x000EE520: b         #0xee53c
0x000EE522: mov       r0, r4
0x000EE524: mov.w     r1, #0x12a0
0x000EE528: blx       #0xd0350
0x000EE52C: mov       sb, r0
0x000EE52E: cbnz      r0, #0xee542
0x000EE530: ldr       r3, [pc, #0x10c]
0x000EE532: mov.w     r0, #0x154
0x000EE536: mov       r1, sb
0x000EE538: movs      r2, #1
0x000EE53A: add       r3, pc
0x000EE53C: bl        #0xee15c
0x000EE540: b         #0xee636
0x000EE542: mov       r0, r4
0x000EE544: movw      r1, #0x1313
0x000EE548: blx       #0xd0350
0x000EE54C: mov       r8, r0
0x000EE54E: cbnz      r0, #0xee55e
0x000EE550: ldr       r3, [pc, #0xf0]
0x000EE552: mov.w     r0, #0x154
0x000EE556: mov       r1, r8
0x000EE558: movs      r2, #1
0x000EE55A: add       r3, pc
0x000EE55C: b         #0xee53c
0x000EE55E: mov       r0, r4
0x000EE560: movw      r1, #0x12e5
0x000EE564: blx       #0xd0350
0x000EE568: mov       r6, r0
0x000EE56A: cbnz      r0, #0xee57a
0x000EE56C: ldr       r3, [pc, #0xd8]
0x000EE56E: mov.w     r0, #0x154
0x000EE572: mov       r1, r6
0x000EE574: movs      r2, #1
0x000EE576: add       r3, pc
0x000EE578: b         #0xee53c
0x000EE57A: mov       r0, r4
0x000EE57C: movw      r1, #0x1234
0x000EE580: blx       #0xd0350
0x000EE584: mov       r5, r0
0x000EE586: cbnz      r0, #0xee596
0x000EE588: ldr       r3, [pc, #0xc0]
0x000EE58A: mov.w     r0, #0x154
0x000EE58E: mov       r1, r5
0x000EE590: movs      r2, #1
0x000EE592: add       r3, pc
0x000EE594: b         #0xee53c
0x000EE596: mov       r0, r4
0x000EE598: movw      r1, #0x123c
0x000EE59C: blx       #0xd0350
0x000EE5A0: mov       fp, r0
0x000EE5A2: cbnz      r0, #0xee5b2
0x000EE5A4: ldr       r3, [pc, #0xa8]
0x000EE5A6: mov.w     r0, #0x154
0x000EE5AA: mov       r1, fp
0x000EE5AC: movs      r2, #1
0x000EE5AE: add       r3, pc
0x000EE5B0: b         #0xee53c
0x000EE5B2: ldr.w     r3, [sl]
0x000EE5B6: mov       r0, sl
0x000EE5B8: ldr       r3, [r3, #0xc]
0x000EE5BA: blx       r3
0x000EE5BC: ldr.w     r3, [sb]
0x000EE5C0: mov       r0, sb
0x000EE5C2: ldr       r3, [r3, #0xc]
0x000EE5C4: blx       r3
0x000EE5C6: ldr.w     r3, [r8]
0x000EE5CA: mov       r0, r8
0x000EE5CC: ldr       r3, [r3, #0xc]
0x000EE5CE: blx       r3
0x000EE5D0: ldr       r3, [r6]
0x000EE5D2: mov       r0, r6
0x000EE5D4: ldr       r3, [r3, #0xc]
0x000EE5D6: blx       r3
0x000EE5D8: ldr.w     r3, [fp]
0x000EE5DC: mov       r0, fp
0x000EE5DE: ldr       r3, [r3, #0xc]
0x000EE5E0: blx       r3
0x000EE5E2: mov       r0, r4
0x000EE5E4: movw      r1, #0x12e8
0x000EE5E8: blx       #0xd0350
0x000EE5EC: mov       r6, r0
0x000EE5EE: cbnz      r0, #0xee5fe
0x000EE5F0: ldr       r3, [pc, #0x60]
0x000EE5F2: mov.w     r0, #0x154
0x000EE5F6: mov       r1, r6
0x000EE5F8: movs      r2, #1
0x000EE5FA: add       r3, pc
0x000EE5FC: b         #0xee53c
0x000EE5FE: movw      r1, #0x12e7
0x000EE602: mov       r0, r4
0x000EE604: blx       #0xd0350
0x000EE608: mov       r1, r0
0x000EE60A: cbnz      r0, #0xee618
0x000EE60C: ldr       r3, [pc, #0x48]
0x000EE60E: mov.w     r0, #0x154
0x000EE612: movs      r2, #1
0x000EE614: add       r3, pc
0x000EE616: b         #0xee53c
0x000EE618: ldr       r3, [r0]
0x000EE61A: ldr       r3, [r3, #0xc]
0x000EE61C: blx       r3
0x000EE61E: ldr       r3, [r6]
0x000EE620: mov       r0, r6
0x000EE622: ldr       r3, [r3, #0xc]
0x000EE624: blx       r3
0x000EE626: ldr       r3, [r5]
0x000EE628: mov       r0, r5
0x000EE62A: ldr       r3, [r3, #0x10]
0x000EE62C: blx       r3
0x000EE62E: ldr       r3, [r5]
0x000EE630: mov       r0, r5
0x000EE632: ldr       r3, [r3, #0xc]
0x000EE634: blx       r3
0x000EE636: movs      r0, #0
0x000EE638: pop.w     {r3, r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000EE63C: bls       #0xee702
0x000EE63E: movs      r6, r0
0x000EE640: bls       #0xee562
0x000EE642: movs      r6, r0
0x000EE644: bls       #0xee5c2
0x000EE646: movs      r6, r0
0x000EE648: bls       #0xee620
0x000EE64A: movs      r6, r0
0x000EE64C: bge       #0xee684
0x000EE64E: movs      r6, r0
0x000EE650: bge       #0xee6ea
0x000EE652: movs      r6, r0
0x000EE654: bge       #0xee6f6
0x000EE656: movs      r6, r0
0x000EE658: bge       #0xee75a
0x000EE65A: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher21createSDComEventGroupEv` @ 0xd5f0c (192 bytes)

```asm
0x000D5F0C: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000D5F10: sub       sp, #8
0x000D5F12: ldr       r6, [pc, #0xac]
0x000D5F14: add       r7, sp, #0
0x000D5F16: mov       sb, r0
0x000D5F18: add       r6, pc
0x000D5F1A: blx       #0xd01a4
0x000D5F1E: movs      r5, #0
0x000D5F20: b         #0xd5f80
0x000D5F22: movs      r0, #0x44
0x000D5F24: blx       #0xc97d0
0x000D5F28: ldr.w     r1, [r5, sl]
0x000D5F2C: mov       r4, r0
0x000D5F2E: blx       #0xcbbc4
0x000D5F32: add.w     r1, r7, #8
0x000D5F36: add.w     r0, sb, #0xc
0x000D5F3A: str       r4, [r1, #-0x4]!
0x000D5F3E: blx       #0xd0510
0x000D5F42: add.w     r3, r8, r5
0x000D5F46: ldr       r4, [r3, #4]
0x000D5F48: b         #0xd5f78
0x000D5F4A: movs      r0, #0x54
0x000D5F4C: blx       #0xc97d0
0x000D5F50: ldr       r1, [r7, #4]
0x000D5F52: ldr       r2, [r4]
0x000D5F54: adds      r3, r4, #4
0x000D5F56: mov       r8, r0
0x000D5F58: blx       #0xca3e0
0x000D5F5C: ldr       r0, [r7, #4]
0x000D5F5E: mov       r1, r8
0x000D5F60: blx       #0xcec2c
0x000D5F64: add.w     r1, r7, #8
0x000D5F68: add.w     r0, sb, #4
0x000D5F6C: adds      r4, #0x20
0x000D5F6E: str       r8, [r1, #-0x8]!
0x000D5F72: mov       r1, r7
0x000D5F74: blx       #0xd17ec
0x000D5F78: ldr       r3, [r4, #4]
0x000D5F7A: cmp       r3, #0
0x000D5F7C: bne       #0xd5f4a
0x000D5F7E: adds      r5, #8
0x000D5F80: ldr       r3, [pc, #0x40]
0x000D5F82: ldr.w     sl, [r6, r3]
0x000D5F86: mov       r8, sl
0x000D5F88: ldr.w     r4, [r5, sl]
0x000D5F8C: cmp       r4, #0
0x000D5F8E: bne       #0xd5f22
0x000D5F90: mov       r0, sb
0x000D5F92: blx       #0xd25a8
0x000D5F96: ldr       r3, [pc, #0x30]
0x000D5F98: mov.w     r0, #0x154
0x000D5F9C: mov       r1, r4
0x000D5F9E: movs      r2, #3
0x000D5FA0: add       r3, pc
0x000D5FA2: bl        #0xd5554
0x000D5FA6: mov       r0, r4
0x000D5FA8: add.w     r7, r7, #8
0x000D5FAC: mov       sp, r7
0x000D5FAE: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x000D5FB2: mov       r0, r4
0x000D5FB4: b         #0xd5fb8
0x000D5FB6: mov       r0, r8
0x000D5FB8: blx       #0xce040
0x000D5FBC: blx       #0xceca8
0x000D5FC0: stm.w     r0!, {r1, r2, r3}
0x000D5FC4: subs      r3, #0x94
0x000D5FC6: movs      r0, r0
0x000D5FC8: ldrsb     r5, [r2, r4]
0x000D5FCA: movs      r6, r0
```

#### `_ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` @ 0xf3b10 (300 bytes)

```asm
0x000F3B10: push      {r4, r5, r6, r7, lr}
0x000F3B12: sub       sp, #0x14
0x000F3B14: mov       r4, r0
0x000F3B16: mov       r0, r1
0x000F3B18: add       r7, sp, #8
0x000F3B1A: mov       r6, r1
0x000F3B1C: blx       #0xce3b4
0x000F3B20: cbnz      r4, #0xf3b34
0x000F3B22: ldr       r3, [pc, #0x110]
0x000F3B24: mov.w     r0, #0x154
0x000F3B28: mov       r1, r4
0x000F3B2A: movs      r2, #1
0x000F3B2C: add       r3, pc
0x000F3B2E: bl        #0xee15c
0x000F3B32: b         #0xf3c18
0x000F3B34: mov       r0, r4
0x000F3B36: blx       #0xc9fd0
0x000F3B3A: movw      r2, #0x1301
0x000F3B3E: cmp       r0, r2
0x000F3B40: beq       #0xf3b4c
0x000F3B42: movw      r2, #0x1e01
0x000F3B46: cmp       r0, r2
0x000F3B48: bne       #0xf3c00
0x000F3B4A: b         #0xf3ba4
0x000F3B4C: mov       r0, r4
0x000F3B4E: blx       #0xcb548
0x000F3B52: cmp       r0, #4
0x000F3B54: bhi       #0xf3c16
0x000F3B56: tbb       [pc, r0]
0x000F3B5A: lsls      r7, r1, #0xc
0x000F3B5C: ldrsh     r7, [r1, r0]
0x000F3B5E: movs      r3, r0
0x000F3B60: movs      r0, #0x10
0x000F3B62: blx       #0xc97d0
0x000F3B66: movs      r1, #1
0x000F3B68: movs      r2, #0
0x000F3B6A: mov       r4, r0
0x000F3B6C: mov       r5, r0
0x000F3B6E: blx       #0xd08f0
0x000F3B72: mov       r0, r4
0x000F3B74: movs      r1, #0
0x000F3B76: b         #0xf3b8e
0x000F3B78: movs      r0, #0x10
0x000F3B7A: blx       #0xc97d0
0x000F3B7E: movs      r1, #1
0x000F3B80: movs      r2, #0
0x000F3B82: mov       r4, r0
0x000F3B84: mov       r5, r0
0x000F3B86: blx       #0xd08f0
0x000F3B8A: mov       r0, r4
0x000F3B8C: movs      r1, #1
0x000F3B8E: blx       #0xcf32c
0x000F3B92: movs      r4, #1
0x000F3B94: cmp       r5, #0
0x000F3B96: beq       #0xf3c18
0x000F3B98: add.w     r1, r7, #8
0x000F3B9C: mov       r0, r6
0x000F3B9E: str       r5, [r1, #-0x4]!
0x000F3BA2: b         #0xf3bfa
0x000F3BA4: mov       r0, r4
0x000F3BA6: blx       #0xcb548
0x000F3BAA: cmp       r0, #4
0x000F3BAC: bhi       #0xf3c16
0x000F3BAE: tbb       [pc, r0]
0x000F3BB2: lsls      r7, r1, #0xc
0x000F3BB4: adds      r2, #0xf
0x000F3BB6: movs      r3, r0
0x000F3BB8: movs      r0, #0x10
0x000F3BBA: blx       #0xc97d0
0x000F3BBE: movs      r1, #1
0x000F3BC0: movs      r2, #0
0x000F3BC2: mov       r4, r0
0x000F3BC4: mov       r5, r0
0x000F3BC6: blx       #0xd08f0
0x000F3BCA: mov       r0, r4
0x000F3BCC: movs      r1, #0
0x000F3BCE: b         #0xf3be6
0x000F3BD0: movs      r0, #0x10
0x000F3BD2: blx       #0xc97d0
0x000F3BD6: movs      r1, #1
0x000F3BD8: movs      r2, #0
0x000F3BDA: mov       r4, r0
0x000F3BDC: mov       r5, r0
0x000F3BDE: blx       #0xd08f0
0x000F3BE2: mov       r0, r4
0x000F3BE4: movs      r1, #1
0x000F3BE6: blx       #0xcf32c
0x000F3BEA: movs      r4, #1
0x000F3BEC: cbz       r5, #0xf3c18
0x000F3BEE: add.w     r1, r7, #8
0x000F3BF2: mov       r0, r6
0x000F3BF4: str       r5, [r1, #-0x8]!
0x000F3BF8: mov       r1, r7
0x000F3BFA: blx       #0xd2c2c
0x000F3BFE: b         #0xf3c18
0x000F3C00: blx       #0xcbe14
0x000F3C04: ldr       r3, [pc, #0x30]
0x000F3C06: movs      r1, #0
0x000F3C08: movs      r2, #1
0x000F3C0A: add       r3, pc
0x000F3C0C: str       r0, [sp]
0x000F3C0E: mov.w     r0, #0x154
0x000F3C12: bl        #0xee15c
0x000F3C16: movs      r4, #0
0x000F3C18: mov       r0, r4
0x000F3C1A: add.w     r7, r7, #0xc
0x000F3C1E: mov       sp, r7
0x000F3C20: pop       {r4, r5, r6, r7, pc}
0x000F3C22: b         #0xf3c24
0x000F3C24: mov       r0, r4
0x000F3C26: blx       #0xce040
0x000F3C2A: blx       #0xceca8
0x000F3C2E: b         #0xf3c24
0x000F3C30: b         #0xf3c24
0x000F3C32: nop       
0x000F3C34: stm       r4!, {r1, r3}
0x000F3C36: movs      r6, r0
0x000F3C38: push      {r1, r3, r7}
0x000F3C3A: movs      r6, r0
```

#### `_ZN12SCALARDAEMON16SystemModelGroupC1Ev` @ 0xeaa28 (84 bytes)

```asm
0x000EAA28: push      {r3, r4, r5, r6, r7, lr}
0x000EAA2A: add       r7, sp, #0
0x000EAA2C: ldr       r5, [pc, #0x40]
0x000EAA2E: mov       r6, r0
0x000EAA30: movs      r4, #0
0x000EAA32: blx       #0xd160c
0x000EAA36: add       r5, pc
0x000EAA38: b         #0xeaa42
0x000EAA3A: mov       r0, r6
0x000EAA3C: blx       #0xc96a8
0x000EAA40: adds      r4, #1
0x000EAA42: ldr       r3, [pc, #0x30]
0x000EAA44: lsls      r2, r4, #4
0x000EAA46: ldr       r3, [r5, r3]
0x000EAA48: adds      r1, r2, r3
0x000EAA4A: ldr       r3, [r2, r3]
0x000EAA4C: cmp.w     r3, #-1
0x000EAA50: bne       #0xeaa3a
0x000EAA52: ldr       r3, [pc, #0x24]
0x000EAA54: mov.w     r0, #0x154
0x000EAA58: movs      r1, #0
0x000EAA5A: movs      r2, #3
0x000EAA5C: add       r3, pc
0x000EAA5E: bl        #0xe9e04
0x000EAA62: mov       r0, r6
0x000EAA64: pop       {r3, r4, r5, r6, r7, pc}
0x000EAA66: mov       r0, r6
0x000EAA68: blx       #0xcfa08
0x000EAA6C: blx       #0xceca8
0x000EAA70: ldr       r5, [sp, #0x208]
0x000EAA72: movs      r5, r1
0x000EAA74: adds      r4, #0xe8
0x000EAA76: movs      r0, r0
0x000EAA78: b         #0xea9ba
0x000EAA7A: movs      r6, r0
```

#### `_ZN12SCALARDAEMON10SDComEventC1ERKNS0_17InstanceParameterE` @ 0xf7a90 (380 bytes)

```asm
0x000F7A90: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000F7A94: mov       r4, r0
0x000F7A96: sub       sp, #0x1c
0x000F7A98: add.w     fp, r4, #4
0x000F7A9C: add       r7, sp, #8
0x000F7A9E: mov       r5, r1
0x000F7AA0: ldr       r6, [pc, #0x150]
0x000F7AA2: blx       #0xca4d8
0x000F7AA6: mov       r0, fp
0x000F7AA8: blx       #0xcd724
0x000F7AAC: ldr       r3, [pc, #0x148]
0x000F7AAE: add       r6, pc
0x000F7AB0: add.w     sl, r4, #0x24
0x000F7AB4: add.w     sb, r4, #0x2c
0x000F7AB8: ldr       r3, [r6, r3]
0x000F7ABA: add.w     r2, r3, #8
0x000F7ABE: adds      r3, #0x24
0x000F7AC0: str       r3, [r4, #4]
0x000F7AC2: ldr       r3, [r5, #4]
0x000F7AC4: str       r2, [r4]
0x000F7AC6: str       r3, [r4, #8]
0x000F7AC8: ldr       r3, [r5, #0xc]
0x000F7ACA: str       r3, [r4, #0xc]
0x000F7ACC: ldr       r3, [r5, #0x14]
0x000F7ACE: str       r3, [r4, #0x10]
0x000F7AD0: ldr       r3, [r5]
0x000F7AD2: str       r3, [r4, #0x14]
0x000F7AD4: ldrb      r3, [r5, #0x18]
0x000F7AD6: strb      r3, [r4, #0x18]
0x000F7AD8: add.w     r3, r4, #0x1c
0x000F7ADC: mov       r0, r3
0x000F7ADE: str       r3, [r7, #4]
0x000F7AE0: blx       #0xcae30
0x000F7AE4: mov       r0, sl
0x000F7AE6: blx       #0xcaf24
0x000F7AEA: mov       r0, sb
0x000F7AEC: blx       #0xd1538
0x000F7AF0: add.w     r0, r4, #0x34
0x000F7AF4: movs      r1, #0
0x000F7AF6: blx       #0xc9960
0x000F7AFA: mov       r0, r4
0x000F7AFC: blx       #0xce7f8
0x000F7B00: blx       #0xd3224
0x000F7B04: mov       r8, r0
0x000F7B06: blx       #0xd0ec4
0x000F7B0A: mov       r1, r0
0x000F7B0C: cbz       r0, #0xf7b16
0x000F7B0E: blx       #0xd1840
0x000F7B12: mov       r6, r0
0x000F7B14: b         #0xf7b26
0x000F7B16: ldr       r3, [pc, #0xe4]
0x000F7B18: mov.w     r0, #0x154
0x000F7B1C: movs      r2, #1
0x000F7B1E: add       r3, pc
0x000F7B20: bl        #0xf6f3c
0x000F7B24: movs      r6, #0
0x000F7B26: mov       r0, r8
0x000F7B28: blx       #0xd107c
0x000F7B2C: str       r0, [r7]
0x000F7B2E: cbz       r6, #0xf7b60
0x000F7B30: ldr       r3, [r5, #8]
0x000F7B32: cbz       r3, #0xf7b70
0x000F7B34: mov.w     r8, #0
0x000F7B38: b         #0xf7b52
0x000F7B3A: mov       r0, r6
0x000F7B3C: mov       r2, r4
0x000F7B3E: str       r1, [r7, #0xc]
0x000F7B40: blx       #0xcc368
0x000F7B44: mov       r0, sl
0x000F7B46: add.w     r1, r7, #0xc
0x000F7B4A: blx       #0xcbad8
0x000F7B4E: add.w     r8, r8, #4
0x000F7B52: ldr       r3, [r5, #8]
0x000F7B54: ldr.w     r1, [r3, r8]
0x000F7B58: cmp.w     r1, #-1
0x000F7B5C: bne       #0xf7b3a
0x000F7B5E: b         #0xf7b70
0x000F7B60: ldr       r3, [pc, #0x9c]
0x000F7B62: mov.w     r0, #0x154
0x000F7B66: mov       r1, r6
0x000F7B68: movs      r2, #1
0x000F7B6A: add       r3, pc
0x000F7B6C: bl        #0xf6f3c
0x000F7B70: ldr       r3, [r5, #0x10]
0x000F7B72: cbz       r3, #0xf7bae
0x000F7B74: movs      r6, #0
0x000F7B76: b         #0xf7ba6
0x000F7B78: ldr       r0, [r7]
0x000F7B7A: str       r1, [r7, #8]
0x000F7B7C: blx       #0xd0350
0x000F7B80: mov       r1, r0
0x000F7B82: cbz       r0, #0xf7b96
0x000F7B84: mov       r1, fp
0x000F7B86: blx       #0xca310
0x000F7B8A: mov       r0, sb
0x000F7B8C: add.w     r1, r7, #8
0x000F7B90: blx       #0xd2a40
0x000F7B94: b         #0xf7ba4
0x000F7B96: ldr       r3, [pc, #0x6c]
0x000F7B98: mov.w     r0, #0x154
0x000F7B9C: movs      r2, #1
0x000F7B9E: add       r3, pc
0x000F7BA0: bl        #0xf6f3c
0x000F7BA4: adds      r6, #4
0x000F7BA6: ldr       r3, [r5, #0x10]
0x000F7BA8: ldr       r1, [r3, r6]
0x000F7BAA: cmp       r1, #0
0x000F7BAC: bne       #0xf7b78
0x000F7BAE: ldr       r0, [r4, #0x14]
0x000F7BB0: blx       #0xca570
0x000F7BB4: ldr       r3, [pc, #0x50]
0x000F7BB6: movs      r1, #0
0x000F7BB8: movs      r2, #3
0x000F7BBA: add       r3, pc
0x000F7BBC: str       r0, [sp]
0x000F7BBE: mov.w     r0, #0x154
0x000F7BC2: bl        #0xf6f3c
0x000F7BC6: mov       r0, r4
0x000F7BC8: add.w     r7, r7, #0x14
0x000F7BCC: mov       sp, r7
0x000F7BCE: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000F7BD2: mov       r0, sb
0x000F7BD4: blx       #0xcc1d8
0x000F7BD8: mov       r0, sl
0x000F7BDA: blx       #0xd17b8
0x000F7BDE: ldr       r0, [r7, #4]
0x000F7BE0: blx       #0xcccbc
0x000F7BE4: adds      r0, r4, #4
0x000F7BE6: blx       #0xcae24
0x000F7BEA: mov       r0, r4
0x000F7BEC: blx       #0xcc480
0x000F7BF0: blx       #0xceca8
0x000F7BF4: ldm       r5!, {r1, r3}
0x000F7BF6: movs      r4, r1
0x000F7BF8: subs      r1, #0xc
0x000F7BFA: movs      r0, r0
0x000F7BFC: add       r2, sp, #0x1c0
0x000F7BFE: movs      r6, r0
0x000F7C00: add       r2, sp, #0x18c
0x000F7C02: movs      r6, r0
0x000F7C04: add       r2, sp, #0x1b4
0x000F7C06: movs      r6, r0
0x000F7C08: add       r2, sp, #0x22c
0x000F7C0A: movs      r6, r0
```

#### `_ZN12SCALARDAEMON22SDComEventGroupElementC1EPNS_15SDComEventGroupEPKcRKNS_10SDComEvent17InstanceParameterE` @ 0xf5378 (96 bytes)

```asm
0x000F5378: push.w    {r4, r5, r6, r7, r8, lr}
0x000F537C: sub       sp, #8
0x000F537E: mov       r6, r1
0x000F5380: add       r7, sp, #8
0x000F5382: mov       r1, r3
0x000F5384: ldr       r5, [pc, #0x44]
0x000F5386: mov       r4, r0
0x000F5388: mov       r8, r2
0x000F538A: blx       #0xd3198
0x000F538E: ldr       r3, [pc, #0x40]
0x000F5390: add       r5, pc
0x000F5392: mov.w     r0, #0x154
0x000F5396: movs      r1, #0
0x000F5398: ldr       r3, [r5, r3]
0x000F539A: str       r6, [r4, #0x4c]
0x000F539C: add.w     r2, r3, #8
0x000F53A0: adds      r3, #0x24
0x000F53A2: str       r3, [r4, #4]
0x000F53A4: ldr       r3, [pc, #0x2c]
0x000F53A6: str       r2, [r4]
0x000F53A8: movs      r2, #3
0x000F53AA: str.w     r8, [r4, #0x50]
0x000F53AE: add       r3, pc
0x000F53B0: str.w     r8, [sp]
0x000F53B4: bl        #0xf52bc
0x000F53B8: mov       r0, r4
0x000F53BA: mov       sp, r7
0x000F53BC: pop.w     {r4, r5, r6, r7, r8, pc}
0x000F53C0: mov       r0, r4
0x000F53C2: blx       #0xd1714
0x000F53C6: blx       #0xceca8
0x000F53CA: nop       
0x000F53CC: bic       r0, r8, #0x8c0000
0x000F53D0: subs      r0, #0xbc
0x000F53D2: movs      r0, r0
0x000F53D4: stm       r0!, {r0, r1, r4}
0x000F53D6: movs      r6, r0
```

#### `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` @ 0xef288 (1120 bytes)

```asm
0x000EF288: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x000EF28C: sub       sp, #0x5c
0x000EF28E: add       r7, sp, #0x20
0x000EF290: mov       r8, r0
0x000EF292: mov       r0, r1
0x000EF294: str       r1, [r7]
0x000EF296: blx       #0xce3b4
0x000EF29A: cmp.w     r8, #0
0x000EF29E: bne       #0xef2ae
0x000EF2A0: ldr       r3, [pc, #0x3f0]
0x000EF2A2: mov.w     r0, #0x154
0x000EF2A6: mov       r1, r8
0x000EF2A8: movs      r2, #1
0x000EF2AA: add       r3, pc
0x000EF2AC: b         #0xef398
0x000EF2AE: blx       #0xd3224
0x000EF2B2: blx       #0xd107c
0x000EF2B6: movw      r1, #0x12db
0x000EF2BA: mov       sb, r0
0x000EF2BC: blx       #0xd0350
0x000EF2C0: mov.w     r1, #0x12a0
0x000EF2C4: mov       r4, r0
0x000EF2C6: mov       r0, sb
0x000EF2C8: blx       #0xd0350
0x000EF2CC: movw      r1, #0x12e5
0x000EF2D0: mov       sl, r0
0x000EF2D2: mov       r0, sb
0x000EF2D4: blx       #0xd0350
0x000EF2D8: movw      r1, #0x1234
0x000EF2DC: str       r0, [r7, #4]
0x000EF2DE: mov       r0, sb
0x000EF2E0: blx       #0xd0350
0x000EF2E4: movw      r1, #0x123c
0x000EF2E8: mov       r5, r0
0x000EF2EA: mov       r0, sb
0x000EF2EC: blx       #0xd0350
0x000EF2F0: mov       r6, r0
0x000EF2F2: cbz       r4, #0xef2fe
0x000EF2F4: cmp.w     sl, #0
0x000EF2F8: beq       #0xef2fe
0x000EF2FA: ldr       r1, [r7, #4]
0x000EF2FC: cbnz      r1, #0xef310
0x000EF2FE: ldr       r3, [pc, #0x398]
0x000EF300: mov.w     r0, #0x154
0x000EF304: movs      r1, #0
0x000EF306: movs      r2, #1
0x000EF308: add       r3, pc
0x000EF30A: bl        #0xee15c
0x000EF30E: b         #0xef3f2
0x000EF310: ldr.w     r3, [sl]
0x000EF314: mov       r0, sl
0x000EF316: ldr       r3, [r3, #0xc]
0x000EF318: blx       r3
0x000EF31A: mov       r0, sl
0x000EF31C: blx       #0xce254
0x000EF320: mov       r4, r0
0x000EF322: cbnz      r0, #0xef332
0x000EF324: ldr       r3, [pc, #0x374]
0x000EF326: mov.w     r0, #0x154
0x000EF32A: mov       r1, r4
0x000EF32C: movs      r2, #1
0x000EF32E: add       r3, pc
0x000EF330: b         #0xef35c
0x000EF332: mov       r0, sl
0x000EF334: blx       #0xc9a9c
0x000EF338: mov       r4, r0
0x000EF33A: mov       r0, r8
0x000EF33C: blx       #0xc9fd0
0x000EF340: movw      r3, #0x12e5
0x000EF344: cmp       r0, r3
0x000EF346: beq       #0xef34e
0x000EF348: adds      r3, #3
0x000EF34A: cmp       r0, r3
0x000EF34C: bne       #0xef364
0x000EF34E: cbnz      r4, #0xef364
0x000EF350: ldr       r3, [pc, #0x34c]
0x000EF352: mov.w     r0, #0x154
0x000EF356: mov       r1, r4
0x000EF358: movs      r2, #3
0x000EF35A: add       r3, pc
0x000EF35C: bl        #0xee15c
0x000EF360: mov       r5, r4
0x000EF362: b         #0xef670
0x000EF364: movw      r1, #0x12e8
0x000EF368: mov       r0, sb
0x000EF36A: blx       #0xd0350
0x000EF36E: movw      r1, #0x12e7
0x000EF372: mov       fp, r0
0x000EF374: mov       r0, sb
0x000EF376: blx       #0xd0350
0x000EF37A: ldr       r3, [r0]
0x000EF37C: mov       sl, r0
0x000EF37E: ldr       r3, [r3, #0xc]
0x000EF380: blx       r3
0x000EF382: mov       r0, sl
0x000EF384: blx       #0xce254
0x000EF388: mov       r8, r0
0x000EF38A: cbnz      r0, #0xef3a0
0x000EF38C: ldr       r3, [pc, #0x314]
0x000EF38E: mov.w     r0, #0x154
0x000EF392: mov       r1, r8
0x000EF394: movs      r2, #1
0x000EF396: add       r3, pc
0x000EF398: bl        #0xee15c
0x000EF39C: mov       r5, r8
0x000EF39E: b         #0xef670
0x000EF3A0: ldr.w     r3, [fp]
0x000EF3A4: mov       r0, fp
0x000EF3A6: ldr       r3, [r3, #0xc]
0x000EF3A8: blx       r3
0x000EF3AA: mov       r0, fp
0x000EF3AC: blx       #0xce254
0x000EF3B0: mov       r8, r0
0x000EF3B2: cbnz      r0, #0xef3c2
0x000EF3B4: ldr       r3, [pc, #0x2f0]
0x000EF3B6: mov.w     r0, #0x154
0x000EF3BA: mov       r1, r8
0x000EF3BC: movs      r2, #1
0x000EF3BE: add       r3, pc
0x000EF3C0: b         #0xef398
0x000EF3C2: mov       r0, sl
0x000EF3C4: blx       #0xcb548
0x000EF3C8: cmp       r0, #1
0x000EF3CA: beq       #0xef406
0x000EF3CC: cmp       r0, #2
0x000EF3CE: beq       #0xef3d4
0x000EF3D0: cbz       r0, #0xef406
0x000EF3D2: b         #0xef3f6
0x000EF3D4: mov       r0, fp
0x000EF3D6: blx       #0xcb548
0x000EF3DA: cbz       r0, #0xef406
0x000EF3DC: cmp       r0, #1
0x000EF3DE: beq       #0xef406
0x000EF3E0: ldr       r3, [pc, #0x2c8]
0x000EF3E2: movs      r1, #0
0x000EF3E4: str       r0, [sp]
0x000EF3E6: movs      r2, #1
0x000EF3E8: mov.w     r0, #0x154
0x000EF3EC: add       r3, pc
0x000EF3EE: bl        #0xee15c
0x000EF3F2: movs      r5, #0
0x000EF3F4: b         #0xef670
0x000EF3F6: ldr       r3, [pc, #0x2b8]
0x000EF3F8: movs      r1, #0
0x000EF3FA: str       r0, [sp]
0x000EF3FC: movs      r2, #1
0x000EF3FE: mov.w     r0, #0x154
0x000EF402: add       r3, pc
0x000EF404: b         #0xef3ee
0x000EF406: mov       sl, r0
0x000EF408: cmp       r4, #0
0x000EF40A: bne       #0xef476
0x000EF40C: cbnz      r5, #0xef41c
0x000EF40E: ldr       r3, [pc, #0x2a4]
0x000EF410: mov.w     r0, #0x154
0x000EF414: mov       r1, r5
0x000EF416: movs      r2, #1
0x000EF418: add       r3, pc
0x000EF41A: b         #0xef53a
0x000EF41C: ldr       r3, [r5]
0x000EF41E: mov       r0, r5
0x000EF420: ldr       r3, [r3, #0xc]
0x000EF422: blx       r3
0x000EF424: mov       r0, r5
0x000EF426: blx       #0xce254
0x000EF42A: cbnz      r0, #0xef43a
0x000EF42C: ldr       r3, [pc, #0x288]
0x000EF42E: mov.w     r0, #0x154
0x000EF432: mov       r1, r4
0x000EF434: movs      r2, #1
0x000EF436: add       r3, pc
0x000EF438: b         #0xef35c
0x000EF43A: ldr       r3, [r5]
0x000EF43C: mov       r0, r5
0x000EF43E: ldr       r3, [r3, #0xc]
0x000EF440: blx       r3
0x000EF442: mov       r0, r5
0x000EF444: blx       #0xc9a9c
0x000EF448: subs      r3, r0, #1
0x000EF44A: cmp       r3, #0xa
0x000EF44C: bhi       #0xef466
0x000EF44E: tbb       [pc, r3]
0x000EF452: ldr       r7, [pc, #0x134]
0x000EF454: lsls      r2, r2, #0x19
0x000EF456: lsrs      r5, r6, #8
0x000EF458: lsrs      r2, r1, #8
0x000EF45A: lsrs      r2, r2, #9
0x000EF45C: lsls      r5, r1, #1
0x000EF45E: movs      r4, #3
0x000EF460: mov.w     fp, #2
0x000EF464: b         #0xef4fc
0x000EF466: ldr       r3, [pc, #0x254]
0x000EF468: movs      r1, #0
0x000EF46A: str       r0, [sp]
0x000EF46C: movs      r2, #1
0x000EF46E: mov.w     r0, #0x154
0x000EF472: add       r3, pc
0x000EF474: b         #0xef3ee
0x000EF476: cmp       r4, #1
0x000EF478: bne       #0xef4dc
0x000EF47A: cbnz      r6, #0xef48a
0x000EF47C: ldr       r3, [pc, #0x240]
0x000EF47E: mov.w     r0, #0x154
0x000EF482: mov       r1, r6
0x000EF484: mov       r2, r4
0x000EF486: add       r3, pc
0x000EF488: b         #0xef572
0x000EF48A: ldr       r3, [r6]
0x000EF48C: mov       r0, r6
0x000EF48E: ldr       r3, [r3, #0xc]
0x000EF490: blx       r3
0x000EF492: mov       r0, r6
0x000EF494: blx       #0xce254
0x000EF498: mov       r5, r0
0x000EF49A: cbnz      r0, #0xef4aa
0x000EF49C: ldr       r3, [pc, #0x224]
0x000EF49E: mov.w     r0, #0x154
0x000EF4A2: mov       r1, r5
0x000EF4A4: mov       r2, r4
0x000EF4A6: add       r3, pc
0x000EF4A8: b         #0xef53a
0x000EF4AA: mov       r0, r6
0x000EF4AC: blx       #0xc9a9c
0x000EF4B0: cmp       r0, #1
0x000EF4B2: beq       #0xef4bc
0x000EF4B4: cmp       r0, #2
0x000EF4B6: beq       #0xef4f6
0x000EF4B8: cbz       r0, #0xef4c4
0x000EF4BA: b         #0xef4cc
0x000EF4BC: movs      r4, #6
0x000EF4BE: mov.w     fp, #7
0x000EF4C2: b         #0xef4fc
0x000EF4C4: movs      r4, #0xb
0x000EF4C6: mov.w     fp, #5
0x000EF4CA: b         #0xef4fc
0x000EF4CC: ldr       r3, [pc, #0x1f8]
0x000EF4CE: movs      r1, #0
0x000EF4D0: str       r0, [sp]
0x000EF4D2: mov       r2, r4
0x000EF4D4: mov.w     r0, #0x154
0x000EF4D8: add       r3, pc
0x000EF4DA: b         #0xef3ee
0x000EF4DC: ldr       r3, [pc, #0x1ec]
0x000EF4DE: mov.w     r0, #0x154
0x000EF4E2: str       r4, [sp]
0x000EF4E4: movs      r1, #0
0x000EF4E6: movs      r2, #1
0x000EF4E8: add       r3, pc
0x000EF4EA: b         #0xef3ee
0x000EF4EC: movs      r4, #0
0x000EF4EE: b         #0xef4f2
0x000EF4F0: movs      r4, #1
0x000EF4F2: mov       fp, r4
0x000EF4F4: b         #0xef4fc
0x000EF4F6: movs      r4, #5
0x000EF4F8: mov.w     fp, #6
0x000EF4FC: blx       #0xd14fc
0x000EF500: cmp.w     r0, #-1
0x000EF504: mov       r8, r0
0x000EF506: bne       #0xef518
0x000EF508: ldr       r3, [pc, #0x1c4]
0x000EF50A: movs      r1, #0
0x000EF50C: str       r0, [sp]
0x000EF50E: movs      r2, #1
0x000EF510: mov.w     r0, #0x154
0x000EF514: add       r3, pc
0x000EF516: b         #0xef3ee
0x000EF518: ldr       r0, [r7, #4]
0x000EF51A: blx       #0xcb548
0x000EF51E: mov.w     r1, #0x1600
0x000EF522: str       r0, [r7, #4]
0x000EF524: mov       r0, sb
0x000EF526: blx       #0xd0350
0x000EF52A: mov       r5, r0
0x000EF52C: cbnz      r0, #0xef540
0x000EF52E: ldr       r3, [pc, #0x1a4]
0x000EF530: mov.w     r0, #0x154
0x000EF534: mov       r1, r5
0x000EF536: movs      r2, #1
0x000EF538: add       r3, pc
0x000EF53A: bl        #0xee15c
0x000EF53E: b         #0xef670
0x000EF540: ldr       r3, [r0]
0x000EF542: ldr       r3, [r3, #0xc]
0x000EF544: blx       r3
0x000EF546: mov       r0, r5
0x000EF548: blx       #0xce254
0x000EF54C: mov       r6, r0
0x000EF54E: cbz       r0, #0xef566
0x000EF550: mov       r0, r5
0x000EF552: blx       #0xc9a9c
0x000EF556: subs      r0, #1
0x000EF558: cmp       r0, #1
0x000EF55A: bhi       #0xef57a
0x000EF55C: ldr       r3, [pc, #0x178]
0x000EF55E: add       r3, pc
0x000EF560: ldr.w     r5, [r3, r0, lsl #2]
0x000EF564: b         #0xef57c
0x000EF566: ldr       r3, [pc, #0x174]
0x000EF568: mov.w     r0, #0x154
0x000EF56C: mov       r1, r6
0x000EF56E: movs      r2, #1
0x000EF570: add       r3, pc
0x000EF572: bl        #0xee15c
0x000EF576: mov       r5, r6
0x000EF578: b         #0xef670
0x000EF57A: movs      r5, #1
0x000EF57C: add.w     r6, r7, #0x24
0x000EF580: mov       r0, r6
0x000EF582: blx       #0xd1828
0x000EF586: vldr      s13, [r7, #4]
0x000EF58A: vcvt.f32.s32 s14, s13
0x000EF58E: vldr      s15, [pc, #0x100]
0x000EF592: mov       r1, sl
0x000EF594: mov       r2, r5
0x000EF596: mov       r3, r8
0x000EF598: str.w     fp, [sp]
0x000EF59C: str       r6, [sp, #4]
0x000EF59E: vdiv.f32  s13, s14, s15
0x000EF5A2: vmov      r0, s13
0x000EF5A6: blx       #0xccb54
0x000EF5AA: mov       r5, r0
0x000EF5AC: cmp       r0, #0
0x000EF5AE: bne       #0xef656
0x000EF5B0: add.w     r0, r7, #0x34
0x000EF5B4: blx       #0xc9930
0x000EF5B8: mov       r0, r6
0x000EF5BA: blx       #0xcb6e4
0x000EF5BE: str       r0, [r7, #0x34]
0x000EF5C0: b         #0xef638
0x000EF5C2: add.w     r0, r7, #0x34
0x000EF5C6: blx       #0xcdf28
0x000EF5CA: movs      r1, #0
0x000EF5CC: movs      r2, #3
0x000EF5CE: ldm.w     r0, {r6, r8, sb, sl}
0x000EF5D2: ldrb.w    fp, [r0, #0x18]
0x000EF5D6: stm.w     sp, {r5, r6, r8, sb}
0x000EF5DA: str.w     sl, [sp, #0x10]
0x000EF5DE: ldr       r3, [r0, #0x10]
0x000EF5E0: str       r3, [sp, #0x14]
0x000EF5E2: ldr       r3, [r0, #0x14]
0x000EF5E4: mov.w     r0, #0x154
0x000EF5E8: str       r3, [sp, #0x18]
0x000EF5EA: ldr       r3, [pc, #0xf4]
0x000EF5EC: add       r3, pc
0x000EF5EE: bl        #0xee15c
0x000EF5F2: movs      r0, #0x10
0x000EF5F4: str       r4, [r7, #0xc]
0x000EF5F6: strh      r5, [r7, #0x10]
0x000EF5F8: str       r6, [r7, #0x14]
0x000EF5FA: str.w     r8, [r7, #0x18]
0x000EF5FE: str.w     sb, [r7, #0x1c]
0x000EF602: str.w     sl, [r7, #0x20]
0x000EF606: strb.w    fp, [r7, #0x12]
0x000EF60A: blx       #0xc97d0
0x000EF60E: movs      r3, #0
0x000EF610: movs      r1, #0x47
0x000EF612: str       r3, [sp]
0x000EF614: add.w     r2, r7, #0xc
0x000EF618: adds      r3, #0x18
0x000EF61A: mov       r6, r0
0x000EF61C: blx       #0xd04c8
0x000EF620: add.w     r1, r7, #0x38
0x000EF624: ldr       r0, [r7]
0x000EF626: str       r6, [r1, #-0xc]!
0x000EF62A: blx       #0xd2c2c
0x000EF62E: add.w     r0, r7, #0x34
0x000EF632: adds      r5, #1
0x000EF634: blx       #0xca078
0x000EF638: add.w     r0, r7, #0x24
0x000EF63C: blx       #0xcf7c0
0x000EF640: add.w     r1, r7, #0x30
0x000EF644: str       r0, [r7, #0x30]
0x000EF646: add.w     r0, r7, #0x34
0x000EF64A: blx       #0xcebcc
0x000EF64E: cmp       r0, #0
0x000EF650: bne       #0xef5c2
0x000EF652: movs      r5, #1
0x000EF654: b         #0xef668
0x000EF656: ldr       r3, [pc, #0x8c]
0x000EF658: mov.w     r0, #0x154
0x000EF65C: movs      r1, #0
0x000EF65E: movs      r2, #1
0x000EF660: add       r3, pc
0x000EF662: bl        #0xee15c
0x000EF666: movs      r5, #0
0x000EF668: add.w     r0, r7, #0x24
0x000EF66C: blx       #0xcdd3c
0x000EF670: mov       r0, r5
0x000EF672: add.w     r7, r7, #0x3c
0x000EF676: mov       sp, r7
0x000EF678: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x000EF67C: mov       r0, r6
0x000EF67E: blx       #0xce040
0x000EF682: b         #0xef684
0x000EF684: add.w     r0, r7, #0x24
0x000EF688: blx       #0xcdd3c
0x000EF68C: blx       #0xceca8
0x000EF690: movs      r0, r0
0x000EF692: cmn       r0, r1
0x000EF694: blt       #0xef6f2
0x000EF696: movs      r6, r0
0x000EF698: blt       #0xef6c0
0x000EF69A: movs      r6, r0
0x000EF69C: blt       #0xef70a
0x000EF69E: movs      r6, r0
0x000EF6A0: blt       #0xef754
0x000EF6A2: movs      r6, r0
0x000EF6A4: blt       #0xef5ca
0x000EF6A6: movs      r6, r0
0x000EF6A8: blt       #0xef60e
0x000EF6AA: movs      r6, r0
0x000EF6AC: blt       #0xef64c
0x000EF6AE: movs      r6, r0
0x000EF6B0: bgt       #0xef6c4
0x000EF6B2: movs      r6, r0
0x000EF6B4: bgt       #0xef738
0x000EF6B6: movs      r6, r0
0x000EF6B8: bgt       #0xef796
0x000EF6BA: movs      r6, r0
0x000EF6BC: bgt       #0xef7be
0x000EF6BE: movs      r6, r0
0x000EF6C0: bgt       #0xef63a
0x000EF6C2: movs      r6, r0
0x000EF6C4: bgt       #0xef69a
0x000EF6C6: movs      r6, r0
0x000EF6C8: ble       #0xef6dc
0x000EF6CA: movs      r6, r0
0x000EF6CC: ble       #0xef766
0x000EF6CE: movs      r6, r0
0x000EF6D0: ble       #0xef7c4
0x000EF6D2: movs      r6, r0
0x000EF6D4: ble       #0xef620
0x000EF6D6: movs      r6, r0
0x000EF6D8: lsrs      r6, r5, #0xc
0x000EF6DA: movs      r7, r0
0x000EF6DC: ble       #0xef64e
0x000EF6DE: movs      r6, r0
0x000EF6E0: ble       #0xef5f6
0x000EF6E2: movs      r6, r0
0x000EF6E4: ble       #0xef7b2
0x000EF6E6: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher6unlockEv` @ 0xd5e7e (14 bytes)

```asm
0x000D5E7E: push      {r7, lr}
0x000D5E80: adds      r0, #0x14
0x000D5E82: add       r7, sp, #0
0x000D5E84: pop.w     {r7, lr}
0x000D5E88: b.w       #0xd2e50
```

#### `_ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0xd7170 (312 bytes)

```asm
0x000D7170: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x000D7174: sub       sp, #0x24
0x000D7176: add       r7, sp, #8
0x000D7178: mov       r4, r0
0x000D717A: mov       r8, r2
0x000D717C: str       r1, [r7, #4]
0x000D717E: add.w     r6, r4, #0x18
0x000D7182: blx       #0xcf270
0x000D7186: add.w     r0, r7, #0x14
0x000D718A: blx       #0xd0244
0x000D718E: adds      r1, r7, #4
0x000D7190: mov       r0, r6
0x000D7192: blx       #0xd1b20
0x000D7196: str       r0, [r7, #0x14]
0x000D7198: mov       r0, r6
0x000D719A: blx       #0xce3e4
0x000D719E: add.w     r1, r7, #0x18
0x000D71A2: str       r0, [r1, #-0x8]!
0x000D71A6: add.w     r0, r7, #0x14
0x000D71AA: blx       #0xd1ae4
0x000D71AE: cbz       r0, #0xd71cc
0x000D71B0: ldr       r3, [r7, #4]
0x000D71B2: mov.w     r0, #0x154
0x000D71B6: movs      r1, #0
0x000D71B8: movs      r2, #1
0x000D71BA: str       r3, [sp]
0x000D71BC: ldr       r3, [pc, #0xd8]
0x000D71BE: add       r3, pc
0x000D71C0: bl        #0xd65a4
0x000D71C4: mov       r0, r4
0x000D71C6: blx       #0xd2bf0
0x000D71CA: b         #0xd728c
0x000D71CC: add.w     r0, r7, #0x14
0x000D71D0: blx       #0xd0b38
0x000D71D4: adds      r5, r0, #4
0x000D71D6: add.w     r0, r7, #0xc
0x000D71DA: blx       #0xca57c
0x000D71DE: mov       r0, r5
0x000D71E0: blx       #0xca3c8
0x000D71E4: str       r0, [r7, #0xc]
0x000D71E6: b         #0xd7252
0x000D71E8: add.w     r0, r7, #0xc
0x000D71EC: blx       #0xd1f34
0x000D71F0: ldr       r3, [r0]
0x000D71F2: cmp       r3, r8
0x000D71F4: bne       #0xd724a
0x000D71F6: ldr       r1, [r7, #0xc]
0x000D71F8: mov       r0, r5
0x000D71FA: blx       #0xcd1d0
0x000D71FE: ldr       r0, [r7, #4]
0x000D7200: blx       #0xcfc20
0x000D7204: ldr       r3, [pc, #0x94]
0x000D7206: movs      r1, #0
0x000D7208: movs      r2, #3
0x000D720A: add       r3, pc
0x000D720C: stm.w     sp, {r0, r8}
0x000D7210: mov.w     r0, #0x154
0x000D7214: bl        #0xd65a4
0x000D7218: mov       r0, r5
0x000D721A: blx       #0xd0a38
0x000D721E: cbz       r0, #0xd7240
0x000D7220: ldr       r1, [r7, #0x14]
0x000D7222: mov       r0, r6
0x000D7224: blx       #0xcf6f8
0x000D7228: ldr       r0, [r7, #4]
0x000D722A: blx       #0xcfc20
0x000D722E: ldr       r3, [pc, #0x70]
0x000D7230: movs      r1, #0
0x000D7232: movs      r2, #3
0x000D7234: add       r3, pc
0x000D7236: str       r0, [sp]
0x000D7238: mov.w     r0, #0x154
0x000D723C: bl        #0xd65a4
0x000D7240: mov       r0, r4
0x000D7242: blx       #0xd2bf0
0x000D7246: movs      r0, #0
0x000D7248: b         #0xd728e
0x000D724A: add.w     r0, r7, #0xc
0x000D724E: blx       #0xcd484
0x000D7252: mov       r0, r5
0x000D7254: blx       #0xca09c
0x000D7258: add.w     r1, r7, #8
0x000D725C: str       r0, [r7, #8]
0x000D725E: add.w     r0, r7, #0xc
0x000D7262: blx       #0xcf264
0x000D7266: mov       sb, r0
0x000D7268: cmp       r0, #0
0x000D726A: bne       #0xd71e8
0x000D726C: mov       r0, r4
0x000D726E: blx       #0xd2bf0
0x000D7272: ldr       r0, [r7, #4]
0x000D7274: blx       #0xcfc20
0x000D7278: ldr       r3, [pc, #0x28]
0x000D727A: mov       r1, sb
0x000D727C: movs      r2, #1
0x000D727E: add       r3, pc
0x000D7280: stm.w     sp, {r0, r8}
0x000D7284: mov.w     r0, #0x154
0x000D7288: bl        #0xd65a4
0x000D728C: movs      r0, #2
0x000D728E: add.w     r7, r7, #0x1c
0x000D7292: mov       sp, r7
0x000D7294: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x000D7298: ldr       r0, [pc, #0xf4]
0x000D729A: movs      r6, r0
0x000D729C: ldr       r0, [pc, #0x114]
0x000D729E: movs      r6, r0
0x000D72A0: ldr       r0, [pc, #0x148]
0x000D72A2: movs      r6, r0
0x000D72A4: ldr       r0, [pc, #0xd8]
0x000D72A6: movs      r6, r0
```

#### `_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` @ 0xf0830 (220 bytes)

```asm
0x000F0830: push      {r4, r5, r6, r7, lr}
0x000F0832: sub       sp, #0x14
0x000F0834: mov       r4, r0
0x000F0836: mov       r0, r1
0x000F0838: add       r7, sp, #8
0x000F083A: mov       r5, r1
0x000F083C: blx       #0xce3b4
0x000F0840: cbnz      r4, #0xf0856
0x000F0842: ldr       r3, [pc, #0xbc]
0x000F0844: mov.w     r0, #0x154
0x000F0848: mov       r1, r4
0x000F084A: movs      r2, #1
0x000F084C: add       r3, pc
0x000F084E: bl        #0xee15c
0x000F0852: mov       r0, r4
0x000F0854: b         #0xf08ec
0x000F0856: mov       r0, r4
0x000F0858: blx       #0xc9fd0
0x000F085C: movw      r2, #0x1234
0x000F0860: cmp       r0, r2
0x000F0862: beq       #0xf086c
0x000F0864: adds      r2, #8
0x000F0866: cmp       r0, r2
0x000F0868: bne       #0xf0890
0x000F086A: b         #0xf087c
0x000F086C: mov       r0, r4
0x000F086E: blx       #0xcb548
0x000F0872: mov       r1, r0
0x000F0874: adds      r0, r7, #4
0x000F0876: blx       #0xd07a4
0x000F087A: b         #0xf088a
0x000F087C: mov       r0, r4
0x000F087E: blx       #0xcb548
0x000F0882: mov       r1, r0
0x000F0884: adds      r0, r7, #4
0x000F0886: blx       #0xcd4e8
0x000F088A: mov       r6, r0
0x000F088C: cbz       r0, #0xf08c0
0x000F088E: b         #0xf08a4
0x000F0890: blx       #0xcbe14
0x000F0894: ldr       r3, [pc, #0x6c]
0x000F0896: movs      r1, #0
0x000F0898: movs      r2, #1
0x000F089A: add       r3, pc
0x000F089C: str       r0, [sp]
0x000F089E: mov.w     r0, #0x154
0x000F08A2: b         #0xf08b8
0x000F08A4: mov       r0, r4
0x000F08A6: blx       #0xcb548
0x000F08AA: ldr       r3, [pc, #0x5c]
0x000F08AC: movs      r1, #0
0x000F08AE: movs      r2, #1
0x000F08B0: add       r3, pc
0x000F08B2: str       r0, [sp]
0x000F08B4: mov.w     r0, #0x154
0x000F08B8: bl        #0xee15c
0x000F08BC: movs      r0, #0
0x000F08BE: b         #0xf08ec
0x000F08C0: movs      r0, #0x10
0x000F08C2: blx       #0xc97d0
0x000F08C6: movw      r1, #0x10f
0x000F08CA: mov       r2, r6
0x000F08CC: mov       r4, r0
0x000F08CE: blx       #0xd08f0
0x000F08D2: ldr       r1, [r7, #4]
0x000F08D4: mov       r0, r4
0x000F08D6: blx       #0xcf32c
0x000F08DA: add.w     r1, r7, #8
0x000F08DE: mov       r0, r5
0x000F08E0: str       r4, [r1, #-0x8]!
0x000F08E4: mov       r1, r7
0x000F08E6: blx       #0xd2c2c
0x000F08EA: movs      r0, #1
0x000F08EC: add.w     r7, r7, #0xc
0x000F08F0: mov       sp, r7
0x000F08F2: pop       {r4, r5, r6, r7, pc}
0x000F08F4: mov       r0, r4
0x000F08F6: blx       #0xce040
0x000F08FA: blx       #0xceca8
0x000F08FE: nop       
0x000F0900: bvs       #0xf0804
0x000F0902: movs      r6, r0
0x000F0904: bvs       #0xf09f2
0x000F0906: movs      r6, r0
0x000F0908: bvs       #0xf0862
0x000F090A: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcherD1Ev` @ 0xd650c (70 bytes)

```asm
0x000D650C: push      {r4, r5, r7, lr}
0x000D650E: add       r7, sp, #0
0x000D6510: mov       r5, r0
0x000D6512: blx       #0xcfc08
0x000D6516: ldr       r4, [r5]
0x000D6518: cbz       r4, #0xd6526
0x000D651A: mov       r0, r4
0x000D651C: blx       #0xcba40
0x000D6520: mov       r0, r4
0x000D6522: blx       #0xce040
0x000D6526: add.w     r0, r5, #0x14
0x000D652A: blx       #0xce794
0x000D652E: add.w     r0, r5, #0xc
0x000D6532: blx       #0xcf20c
0x000D6536: adds      r0, r5, #4
0x000D6538: blx       #0xcd65c
0x000D653C: mov       r0, r5
0x000D653E: pop       {r4, r5, r7, pc}
0x000D6540: add.w     r0, r5, #0xc
0x000D6544: blx       #0xcf20c
0x000D6548: adds      r0, r5, #4
0x000D654A: blx       #0xcd65c
0x000D654E: blx       #0xceca8
```

#### `_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv` @ 0xeabd0 (140 bytes)

```asm
0x000EABD0: push      {r4, r5, r6, r7, lr}
0x000EABD2: sub       sp, #0xc
0x000EABD4: mov       r4, r0
0x000EABD6: add       r7, sp, #8
0x000EABD8: ldr       r0, [r0, #4]
0x000EABDA: blx       #0xd0114
0x000EABDE: ldr       r3, [pc, #0x70]
0x000EABE0: movs      r1, #0
0x000EABE2: movs      r2, #4
0x000EABE4: add       r3, pc
0x000EABE6: str       r0, [sp]
0x000EABE8: mov       r5, r0
0x000EABEA: mov.w     r0, #0x154
0x000EABEE: bl        #0xeaaac
0x000EABF2: blx       #0xd3224
0x000EABF6: blx       #0xd0ec4
0x000EABFA: mov       r1, r0
0x000EABFC: cbz       r0, #0xeac08
0x000EABFE: blx       #0xd1840
0x000EAC02: mov       r6, r0
0x000EAC04: cbnz      r0, #0xeac18
0x000EAC06: b         #0xeac34
0x000EAC08: ldr       r3, [pc, #0x48]
0x000EAC0A: mov.w     r0, #0x154
0x000EAC0E: movs      r2, #1
0x000EAC10: add       r3, pc
0x000EAC12: bl        #0xeaaac
0x000EAC16: b         #0xeac34
0x000EAC18: ldr       r0, [r4, #4]
0x000EAC1A: blx       #0xcfcc0
0x000EAC1E: ldr       r3, [r4, #0x14]
0x000EAC20: mov       r1, r5
0x000EAC22: stm.w     sp, {r3, r4}
0x000EAC26: ldr       r3, [r4, #8]
0x000EAC28: mov       r2, r0
0x000EAC2A: mov       r0, r6
0x000EAC2C: blx       #0xd089c
0x000EAC30: movs      r0, #0
0x000EAC32: b         #0xeac46
0x000EAC34: ldr       r3, [pc, #0x20]
0x000EAC36: mov.w     r0, #0x154
0x000EAC3A: movs      r1, #0
0x000EAC3C: movs      r2, #1
0x000EAC3E: add       r3, pc
0x000EAC40: bl        #0xeaaac
0x000EAC44: movs      r0, #1
0x000EAC46: add.w     r7, r7, #4
0x000EAC4A: mov       sp, r7
0x000EAC4C: pop       {r4, r5, r6, r7, pc}
0x000EAC4E: nop       
```

#### `_ZN12SCALARDAEMON26CameraEventFocusModeInitCbEv` @ 0xee33c (20 bytes)

```asm
0x000EE33C: ldr       r3, [pc, #0xc]
0x000EE33E: mov.w     r2, #-1
0x000EE342: push      {r7, lr}
0x000EE344: add       r3, pc
0x000EE346: add       r7, sp, #0
0x000EE348: str       r2, [r3]
0x000EE34A: pop       {r7, pc}
0x000EE34C: ldr       r7, [pc, #0xd0]
0x000EE34E: movs      r6, r1
```

#### `_ZN12SCALARDAEMON15EventDispatcher20releaseEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE` @ 0xd63b4 (172 bytes)

```asm
0x000D63B4: ldr       r3, [pc, #0xa0]
0x000D63B6: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x000D63BA: sub       sp, #0x14
0x000D63BC: add       r3, pc
0x000D63BE: mov       r4, r0
0x000D63C0: mov.w     r0, #0x154
0x000D63C4: add       r7, sp, #8
0x000D63C6: mov       r6, r1
0x000D63C8: mov       r5, r2
0x000D63CA: movs      r1, #0
0x000D63CC: movs      r2, #4
0x000D63CE: add.w     r8, r4, #4
0x000D63D2: bl        #0xd5554
0x000D63D6: mov       r0, r4
0x000D63D8: blx       #0xd01a4
0x000D63DC: adds      r0, r7, #4
0x000D63DE: blx       #0xd155c
0x000D63E2: mov       r0, r8
0x000D63E4: blx       #0xccc1c
0x000D63E8: str       r0, [r7, #4]
0x000D63EA: b         #0xd6418
0x000D63EC: adds      r0, r7, #4
0x000D63EE: blx       #0xca048
0x000D63F2: ldr.w     sb, [r0]
0x000D63F6: mov       r0, sb
0x000D63F8: blx       #0xd2f00
0x000D63FC: cmp       r0, r5
0x000D63FE: bne       #0xd6412
0x000D6400: mov       r0, sb
0x000D6402: mov       r1, r6
0x000D6404: blx       #0xd1970
0x000D6408: mov       r0, r4
0x000D640A: blx       #0xd25a8
0x000D640E: movs      r0, #0
0x000D6410: b         #0xd644e
0x000D6412: adds      r0, r7, #4
0x000D6414: blx       #0xccad8
0x000D6418: mov       r0, r8
0x000D641A: blx       #0xc9b14
0x000D641E: mov       r1, r7
0x000D6420: str       r0, [r7]
0x000D6422: adds      r0, r7, #4
0x000D6424: blx       #0xd2fcc
0x000D6428: mov       sb, r0
0x000D642A: cmp       r0, #0
0x000D642C: bne       #0xd63ec
0x000D642E: mov       r0, r4
0x000D6430: blx       #0xd25a8
0x000D6434: mov       r0, r5
0x000D6436: blx       #0xca570
0x000D643A: ldr       r3, [pc, #0x20]
0x000D643C: mov       r1, sb
0x000D643E: movs      r2, #1
0x000D6440: add       r3, pc
0x000D6442: str       r0, [sp]
0x000D6444: mov.w     r0, #0x154
0x000D6448: bl        #0xd5554
0x000D644C: movs      r0, #2
0x000D644E: add.w     r7, r7, #0xc
0x000D6452: mov       sp, r7
0x000D6454: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x000D6458: strh      r5, [r2, r6]
0x000D645A: movs      r6, r0
0x000D645C: strh      r1, [r2, r5]
0x000D645E: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList` @ 0xd6220 (122 bytes)

```asm
0x000D6220: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000D6224: sub       sp, #8
0x000D6226: mov       r4, r0
0x000D6228: add       r7, sp, #0
0x000D622A: mov       r5, r1
0x000D622C: mov       r8, r2
0x000D622E: mov       r6, r3
0x000D6230: add.w     sb, r4, #4
0x000D6234: blx       #0xd01a4
0x000D6238: adds      r0, r7, #4
0x000D623A: blx       #0xd155c
0x000D623E: mov       r0, sb
0x000D6240: blx       #0xccc1c
0x000D6244: str       r0, [r7, #4]
0x000D6246: b         #0xd6274
0x000D6248: adds      r0, r7, #4
0x000D624A: blx       #0xca048
0x000D624E: ldr.w     sl, [r0]
0x000D6252: mov       r0, sl
0x000D6254: blx       #0xd2f00
0x000D6258: cmp       r0, r5
0x000D625A: bne       #0xd626e
0x000D625C: ldr.w     r3, [sl]
0x000D6260: mov       r0, sl
0x000D6262: movs      r1, #2
0x000D6264: mov       r2, r8
0x000D6266: ldr       r5, [r3, #0x10]
0x000D6268: mov       r3, r6
0x000D626A: blx       r5
0x000D626C: b         #0xd6288
0x000D626E: adds      r0, r7, #4
0x000D6270: blx       #0xccad8
0x000D6274: mov       r0, sb
0x000D6276: blx       #0xc9b14
0x000D627A: mov       r1, r7
0x000D627C: str       r0, [r7]
0x000D627E: adds      r0, r7, #4
0x000D6280: blx       #0xd2fcc
0x000D6284: cmp       r0, #0
0x000D6286: bne       #0xd6248
0x000D6288: mov       r0, r4
0x000D628A: blx       #0xd25a8
0x000D628E: movs      r0, #0
0x000D6290: add.w     r7, r7, #8
0x000D6294: mov       sp, r7
0x000D6296: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
```

#### `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0xd78f8 (180 bytes)

```asm
0x000D78F8: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000D78FC: sub       sp, #0x38
0x000D78FE: cmp.w     r1, #-1
0x000D7902: add       r7, sp, #0x10
0x000D7904: mov       r5, r0
0x000D7906: mov       r6, r1
0x000D7908: mov       r8, r2
0x000D790A: mov       r4, r3
0x000D790C: ldr.w     sl, [r7, #0x48]
0x000D7910: bne       #0xd792e
0x000D7912: mov       r0, r3
0x000D7914: blx       #0xcfc20
0x000D7918: ldr       r3, [pc, #0x88]
0x000D791A: movs      r1, #0
0x000D791C: movs      r2, #1
0x000D791E: add       r3, pc
0x000D7920: str       r0, [sp]
0x000D7922: mov.w     r0, #0x154
0x000D7926: bl        #0xd65a4
0x000D792A: movs      r0, #2
0x000D792C: b         #0xd799a
0x000D792E: add.w     sb, r7, #0x20
0x000D7932: blx       #0xcf270
0x000D7936: mov       r0, sb
0x000D7938: mov       r1, r6
0x000D793A: mov       r2, r8
0x000D793C: blx       #0xcf86c
0x000D7940: mov       r3, r4
0x000D7942: ldm.w     sb, {r1, r2}
0x000D7946: add.w     r0, r7, #0xc
0x000D794A: blx       #0xd0bb0
0x000D794E: add.w     r1, r7, #0xc
0x000D7952: mov       r0, r7
0x000D7954: blx       #0xd02a8
0x000D7958: mov       r1, r5
0x000D795A: mov       r2, r7
0x000D795C: add.w     r0, r7, #0x18
0x000D7960: blx       #0xcc238
0x000D7964: mov       r0, r5
0x000D7966: blx       #0xd2bf0
0x000D796A: mov       r0, r4
0x000D796C: blx       #0xcfc20
0x000D7970: ldr       r3, [pc, #0x34]
0x000D7972: movs      r1, #0
0x000D7974: movs      r2, #4
0x000D7976: add       r3, pc
0x000D7978: stm.w     sp, {r6, r8}
0x000D797C: str       r0, [sp, #8]
0x000D797E: mov.w     r0, #0x154
0x000D7982: bl        #0xd65a4
0x000D7986: cmp.w     sl, #0
0x000D798A: beq       #0xd7998
0x000D798C: mov       r0, r5
0x000D798E: mov       r1, r4
0x000D7990: mov       r2, sl
0x000D7992: blx       #0xcc368
0x000D7996: b         #0xd799a
0x000D7998: mov       r0, sl
0x000D799A: add.w     r7, r7, #0x28
0x000D799E: mov       sp, r7
0x000D79A0: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x000D79A4: tst       r6, r5
0x000D79A6: movs      r6, r0
0x000D79A8: tst       r6, r3
0x000D79AA: movs      r6, r0
```

#### `_ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` @ 0xf0e60 (324 bytes)

```asm
0x000F0E60: push.w    {r4, r5, r6, r7, r8, lr}
0x000F0E64: sub       sp, #0x10
0x000F0E66: add       r7, sp, #8
0x000F0E68: mov       r4, r0
0x000F0E6A: mov       r0, r2
0x000F0E6C: mov       r5, r2
0x000F0E6E: mov.w     r6, #-1
0x000F0E72: str       r6, [r7, #4]
0x000F0E74: blx       #0xce3b4
0x000F0E78: movw      r3, #0x1203
0x000F0E7C: cmp       r4, r3
0x000F0E7E: beq       #0xf0e9a
0x000F0E80: mov       r0, r4
0x000F0E82: blx       #0xcfc20
0x000F0E86: ldr       r3, [pc, #0x100]
0x000F0E88: movs      r1, #0
0x000F0E8A: movs      r2, #1
0x000F0E8C: add       r3, pc
0x000F0E8E: str       r0, [sp]
0x000F0E90: mov.w     r0, #0x154
0x000F0E94: bl        #0xee15c
0x000F0E98: b         #0xf0f5c
0x000F0E9A: blx       #0xd3224
0x000F0E9E: blx       #0xd107c
0x000F0EA2: movw      r1, #0x1213
0x000F0EA6: mov       r8, r0
0x000F0EA8: blx       #0xd0350
0x000F0EAC: mov       r4, r0
0x000F0EAE: cbnz      r0, #0xf0ebe
0x000F0EB0: ldr       r3, [pc, #0xd8]
0x000F0EB2: mov.w     r0, #0x154
0x000F0EB6: mov       r1, r4
0x000F0EB8: movs      r2, #1
0x000F0EBA: add       r3, pc
0x000F0EBC: b         #0xf0ef2
0x000F0EBE: blx       #0xce254
0x000F0EC2: cmp       r0, #0
0x000F0EC4: beq       #0xf0f54
0x000F0EC6: mov       r0, r4
0x000F0EC8: blx       #0xc9a9c
0x000F0ECC: cmp       r0, #0
0x000F0ECE: beq       #0xf0f54
0x000F0ED0: b         #0xf0f74
0x000F0ED2: ldr       r3, [pc, #0xbc]
0x000F0ED4: add       r3, pc
0x000F0ED6: b         #0xf0f0e
0x000F0ED8: mov       r0, r8
0x000F0EDA: movw      r1, #0x1215
0x000F0EDE: blx       #0xd0350
0x000F0EE2: mov       r4, r0
0x000F0EE4: cbnz      r0, #0xf0ef8
0x000F0EE6: ldr       r3, [pc, #0xac]
0x000F0EE8: mov.w     r0, #0x154
0x000F0EEC: mov       r1, r4
0x000F0EEE: movs      r2, #1
0x000F0EF0: add       r3, pc
0x000F0EF2: bl        #0xee15c
0x000F0EF6: b         #0xf0f5e
0x000F0EF8: blx       #0xce254
0x000F0EFC: cbz       r0, #0xf0f54
0x000F0EFE: mov       r0, r4
0x000F0F00: blx       #0xc9a9c
0x000F0F04: mov       r1, r0
0x000F0F06: cbz       r0, #0xf0f58
0x000F0F08: b         #0xf0f7a
0x000F0F0A: ldr       r3, [pc, #0x8c]
0x000F0F0C: add       r3, pc
0x000F0F0E: str       r6, [r3]
0x000F0F10: b         #0xf0f5c
0x000F0F12: ldr       r3, [pc, #0x88]
0x000F0F14: ldr       r2, [r7, #4]
0x000F0F16: add       r3, pc
0x000F0F18: ldr       r3, [r3]
0x000F0F1A: cmp       r2, r3
0x000F0F1C: beq       #0xf0f5c
0x000F0F1E: movs      r0, #0x10
0x000F0F20: blx       #0xc97d0
0x000F0F24: movw      r1, #0x14f
0x000F0F28: movs      r2, #0
0x000F0F2A: mov       r4, r0
0x000F0F2C: blx       #0xd08f0
0x000F0F30: mov       r0, r4
0x000F0F32: ldr       r1, [r7, #4]
0x000F0F34: blx       #0xcf32c
0x000F0F38: add.w     r1, r7, #8
0x000F0F3C: mov       r0, r5
0x000F0F3E: str       r4, [r1, #-0x8]!
0x000F0F42: mov       r1, r7
0x000F0F44: blx       #0xd2c2c
0x000F0F48: ldr       r3, [pc, #0x54]
0x000F0F4A: ldr       r2, [r7, #4]
0x000F0F4C: movs      r4, #1
0x000F0F4E: add       r3, pc
0x000F0F50: str       r2, [r3]
0x000F0F52: b         #0xf0f5e
0x000F0F54: mov       r4, r0
0x000F0F56: b         #0xf0f5e
0x000F0F58: mov       r4, r0
0x000F0F5A: b         #0xf0f5e
0x000F0F5C: movs      r4, #0
0x000F0F5E: mov       r0, r4
0x000F0F60: add.w     r7, r7, #8
0x000F0F64: mov       sp, r7
0x000F0F66: pop.w     {r4, r5, r6, r7, r8, pc}
0x000F0F6A: mov       r0, r4
0x000F0F6C: blx       #0xce040
0x000F0F70: blx       #0xceca8
0x000F0F74: cmp       r0, #2
0x000F0F76: bne       #0xf0ed2
0x000F0F78: b         #0xf0ed8
0x000F0F7A: adds      r0, r7, #4
0x000F0F7C: blx       #0xcbe9c
0x000F0F80: cmp       r0, #0
0x000F0F82: beq       #0xf0f12
0x000F0F84: b         #0xf0f0a
0x000F0F86: nop       
0x000F0F88: bpl       #0xf0ffe
0x000F0F8A: movs      r6, r0
0x000F0F8C: bpl       #0xf1036
0x000F0F8E: movs      r6, r0
0x000F0F90: movs      r3, #0xb4
0x000F0F92: movs      r6, r1
0x000F0F94: bpl       #0xf107a
0x000F0F96: movs      r6, r0
0x000F0F98: movs      r3, #0x7c
0x000F0F9A: movs      r6, r1
0x000F0F9C: movs      r3, #0x72
0x000F0F9E: movs      r6, r1
0x000F0FA0: movs      r3, #0x3a
0x000F0FA2: movs      r6, r1
```

#### `_ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0xd77e4 (276 bytes)

```asm
0x000D77E4: push      {r4, r5, r6, r7, lr}
0x000D77E6: sub       sp, #0x4c
0x000D77E8: add       r7, sp, #8
0x000D77EA: mov       r5, r0
0x000D77EC: str       r2, [r7]
0x000D77EE: add.w     r4, r5, #0x18
0x000D77F2: str       r1, [r7, #4]
0x000D77F4: blx       #0xcf270
0x000D77F8: add.w     r0, r7, #0x3c
0x000D77FC: blx       #0xd0244
0x000D7800: adds      r1, r7, #4
0x000D7802: mov       r0, r4
0x000D7804: blx       #0xd1b20
0x000D7808: str       r0, [r7, #0x3c]
0x000D780A: mov       r0, r4
0x000D780C: blx       #0xce3e4
0x000D7810: add.w     r1, r7, #0x40
0x000D7814: str       r0, [r1, #-0x8]!
0x000D7818: add.w     r0, r7, #0x3c
0x000D781C: blx       #0xd1ae4
0x000D7820: cbz       r0, #0xd788c
0x000D7822: add.w     r0, r7, #0x30
0x000D7826: blx       #0xcc05c
0x000D782A: add.w     r0, r7, #0x30
0x000D782E: mov       r1, r7
0x000D7830: blx       #0xcc7c4
0x000D7834: add.w     r0, r7, #0x28
0x000D7838: add.w     r1, r7, #0x30
0x000D783C: ldr       r6, [r7, #4]
0x000D783E: blx       #0xd0be0
0x000D7842: add.w     r0, r7, #0x14
0x000D7846: mov       r1, r6
0x000D7848: add.w     r2, r7, #0x28
0x000D784C: blx       #0xcaaf8
0x000D7850: add.w     r0, r7, #8
0x000D7854: add.w     r1, r7, #0x14
0x000D7858: blx       #0xcbf30
0x000D785C: add.w     r0, r7, #0x20
0x000D7860: mov       r1, r4
0x000D7862: add.w     r2, r7, #8
0x000D7866: blx       #0xcb224
0x000D786A: add.w     r0, r7, #8
0x000D786E: blx       #0xd136c
0x000D7872: add.w     r0, r7, #0x14
0x000D7876: blx       #0xcaab0
0x000D787A: add.w     r0, r7, #0x28
0x000D787E: blx       #0xcb130
0x000D7882: add.w     r0, r7, #0x30
0x000D7886: blx       #0xcb130
0x000D788A: b         #0xd789c
0x000D788C: add.w     r0, r7, #0x3c
0x000D7890: blx       #0xd0b38
0x000D7894: mov       r1, r7
0x000D7896: adds      r0, #4
0x000D7898: blx       #0xcc7c4
0x000D789C: mov       r0, r5
0x000D789E: blx       #0xd2bf0
0x000D78A2: ldr       r0, [r7, #4]
0x000D78A4: blx       #0xcfc20
0x000D78A8: ldr       r3, [r7]
0x000D78AA: movs      r1, #0
0x000D78AC: movs      r2, #4
0x000D78AE: str       r3, [sp, #4]
0x000D78B0: ldr       r3, [pc, #0x40]
0x000D78B2: add       r3, pc
0x000D78B4: str       r0, [sp]
0x000D78B6: mov.w     r0, #0x154
0x000D78BA: bl        #0xd65a4
0x000D78BE: movs      r0, #0
0x000D78C0: add.w     r7, r7, #0x44
0x000D78C4: mov       sp, r7
0x000D78C6: pop       {r4, r5, r6, r7, pc}
0x000D78C8: add.w     r0, r7, #8
0x000D78CC: blx       #0xd136c
0x000D78D0: b         #0xd78d2
0x000D78D2: add.w     r0, r7, #0x14
0x000D78D6: blx       #0xcaab0
0x000D78DA: b         #0xd78dc
0x000D78DC: add.w     r0, r7, #0x28
0x000D78E0: blx       #0xcb130
0x000D78E4: b         #0xd78e6
0x000D78E6: add.w     r0, r7, #0x30
0x000D78EA: blx       #0xcb130
0x000D78EE: blx       #0xceca8
0x000D78F2: nop       
0x000D78F4: rsbs      r5, r4, #0
0x000D78F6: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEPK9ParamList` @ 0xd629a (116 bytes)

```asm
0x000D629A: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x000D629E: sub       sp, #0xc
0x000D62A0: mov       r4, r0
0x000D62A2: add       r7, sp, #0
0x000D62A4: mov       r5, r1
0x000D62A6: mov       r8, r2
0x000D62A8: adds      r6, r4, #4
0x000D62AA: blx       #0xd01a4
0x000D62AE: adds      r0, r7, #4
0x000D62B0: blx       #0xd155c
0x000D62B4: mov       r0, r6
0x000D62B6: blx       #0xccc1c
0x000D62BA: str       r0, [r7, #4]
0x000D62BC: b         #0xd62e8
0x000D62BE: adds      r0, r7, #4
0x000D62C0: blx       #0xca048
0x000D62C4: ldr.w     sb, [r0]
0x000D62C8: mov       r0, sb
0x000D62CA: blx       #0xd2f00
0x000D62CE: cmp       r0, r5
0x000D62D0: bne       #0xd62e2
0x000D62D2: ldr.w     r3, [sb]
0x000D62D6: mov       r0, sb
0x000D62D8: movs      r1, #2
0x000D62DA: mov       r2, r8
0x000D62DC: ldr       r3, [r3, #8]
0x000D62DE: blx       r3
0x000D62E0: b         #0xd62fc
0x000D62E2: adds      r0, r7, #4
0x000D62E4: blx       #0xccad8
0x000D62E8: mov       r0, r6
0x000D62EA: blx       #0xc9b14
0x000D62EE: mov       r1, r7
0x000D62F0: str       r0, [r7]
0x000D62F2: adds      r0, r7, #4
0x000D62F4: blx       #0xd2fcc
0x000D62F8: cmp       r0, #0
0x000D62FA: bne       #0xd62be
0x000D62FC: mov       r0, r4
0x000D62FE: blx       #0xd25a8
0x000D6302: movs      r0, #0
0x000D6304: add.w     r7, r7, #0xc
0x000D6308: mov       sp, r7
0x000D630A: pop.w     {r4, r5, r6, r7, r8, sb, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher4lockEv` @ 0xd5e8c (14 bytes)

```asm
0x000D5E8C: push      {r7, lr}
0x000D5E8E: adds      r0, #0x14
0x000D5E90: add       r7, sp, #0
0x000D5E92: pop.w     {r7, lr}
0x000D5E96: b.w       #0xc9840
```

#### `_ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv` @ 0xda450 (8 bytes)

```asm
0x000DA450: push      {r7, lr}
0x000DA452: add       r7, sp, #0
0x000DA454: ldr       r0, [r0]
0x000DA456: pop       {r7, pc}
```

#### `_ZN12SCALARDAEMON15SystemModelInfoC1EPNS_11SystemModelERKNS0_17InstanceParameterE` @ 0xebbd0 (156 bytes)

```asm
0x000EBBD0: push.w    {r4, r5, r6, r7, r8, lr}
0x000EBBD4: sub       sp, #8
0x000EBBD6: ldr       r6, [pc, #0x88]
0x000EBBD8: add       r7, sp, #8
0x000EBBDA: mov       r4, r0
0x000EBBDC: mov       r5, r2
0x000EBBDE: mov       r8, r1
0x000EBBE0: blx       #0xca4d8
0x000EBBE4: ldr       r3, [pc, #0x7c]
0x000EBBE6: add       r6, pc
0x000EBBE8: ldr       r3, [r6, r3]
0x000EBBEA: movs      r6, #0
0x000EBBEC: adds      r3, #8
0x000EBBEE: stm.w     r4, {r3, r8}
0x000EBBF2: ldr       r3, [r5]
0x000EBBF4: add.w     r8, r4, #0x18
0x000EBBF8: mov       r0, r8
0x000EBBFA: str       r3, [r4, #8]
0x000EBBFC: ldr       r3, [r5, #4]
0x000EBBFE: str       r3, [r4, #0xc]
0x000EBC00: ldrb      r3, [r5, #8]
0x000EBC02: strb      r3, [r4, #0x10]
0x000EBC04: ldr       r3, [r5, #0xc]
0x000EBC06: str       r3, [r4, #0x14]
0x000EBC08: blx       #0xced04
0x000EBC0C: b         #0xebc16
0x000EBC0E: mov       r0, r4
0x000EBC10: blx       #0xcf484
0x000EBC14: adds      r6, #0xc
0x000EBC16: ldr       r3, [r5, #0x10]
0x000EBC18: adds      r1, r3, r6
0x000EBC1A: ldr       r3, [r3, r6]
0x000EBC1C: cmp       r3, #0
0x000EBC1E: bne       #0xebc0e
0x000EBC20: ldr       r0, [r4, #4]
0x000EBC22: blx       #0xc9b44
0x000EBC26: blx       #0xcb6b4
0x000EBC2A: mov       r5, r0
0x000EBC2C: mov       r0, r4
0x000EBC2E: blx       #0xcdc7c
0x000EBC32: ldr       r3, [pc, #0x34]
0x000EBC34: movs      r1, #0
0x000EBC36: movs      r2, #4
0x000EBC38: add       r3, pc
0x000EBC3A: str       r5, [sp]
0x000EBC3C: str       r0, [sp, #4]
0x000EBC3E: mov.w     r0, #0x154
0x000EBC42: bl        #0xeaaac
0x000EBC46: mov       r0, r4
0x000EBC48: mov       sp, r7
0x000EBC4A: pop.w     {r4, r5, r6, r7, r8, pc}
0x000EBC4E: mov       r0, r8
0x000EBC50: blx       #0xcada0
0x000EBC54: mov       r0, r4
0x000EBC56: blx       #0xcc480
0x000EBC5A: blx       #0xceca8
0x000EBC5E: nop       
0x000EBC60: ldrh      r2, [r2, #0x1e]
0x000EBC62: movs      r5, r1
0x000EBC64: adds      r5, #0xc
0x000EBC66: movs      r0, r0
0x000EBC68: stcl      p0, c0, [lr], #0x18
```

#### `_ZN12SCALARDAEMON16SystemModelGroupC2Ev` @ 0xeaa28 (84 bytes)

```asm
0x000EAA28: push      {r3, r4, r5, r6, r7, lr}
0x000EAA2A: add       r7, sp, #0
0x000EAA2C: ldr       r5, [pc, #0x40]
0x000EAA2E: mov       r6, r0
0x000EAA30: movs      r4, #0
0x000EAA32: blx       #0xd160c
0x000EAA36: add       r5, pc
0x000EAA38: b         #0xeaa42
0x000EAA3A: mov       r0, r6
0x000EAA3C: blx       #0xc96a8
0x000EAA40: adds      r4, #1
0x000EAA42: ldr       r3, [pc, #0x30]
0x000EAA44: lsls      r2, r4, #4
0x000EAA46: ldr       r3, [r5, r3]
0x000EAA48: adds      r1, r2, r3
0x000EAA4A: ldr       r3, [r2, r3]
0x000EAA4C: cmp.w     r3, #-1
0x000EAA50: bne       #0xeaa3a
0x000EAA52: ldr       r3, [pc, #0x24]
0x000EAA54: mov.w     r0, #0x154
0x000EAA58: movs      r1, #0
0x000EAA5A: movs      r2, #3
0x000EAA5C: add       r3, pc
0x000EAA5E: bl        #0xe9e04
0x000EAA62: mov       r0, r6
0x000EAA64: pop       {r3, r4, r5, r6, r7, pc}
0x000EAA66: mov       r0, r6
0x000EAA68: blx       #0xcfa08
0x000EAA6C: blx       #0xceca8
0x000EAA70: ldr       r5, [sp, #0x208]
0x000EAA72: movs      r5, r1
0x000EAA74: adds      r4, #0xe8
0x000EAA76: movs      r0, r0
0x000EAA78: b         #0xea9ba
0x000EAA7A: movs      r6, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE` @ 0xd618a (150 bytes)

```asm
0x000D618A: push.w    {r4, r5, r6, r7, r8, lr}
0x000D618E: sub       sp, #0x18
0x000D6190: mov       r4, r0
0x000D6192: add       r7, sp, #0
0x000D6194: mov       r6, r1
0x000D6196: add.w     r5, r4, #0xc
0x000D619A: blx       #0xd01a4
0x000D619E: add.w     r0, r7, #0x14
0x000D61A2: blx       #0xd01bc
0x000D61A6: mov       r0, r5
0x000D61A8: blx       #0xd0a20
0x000D61AC: add.w     r1, r7, #0x10
0x000D61B0: str       r0, [r7, #0x10]
0x000D61B2: add.w     r0, r7, #0xc
0x000D61B6: blx       #0xc9874
0x000D61BA: ldr       r3, [r7, #0xc]
0x000D61BC: str       r3, [r7, #0x14]
0x000D61BE: b         #0xd61ec
0x000D61C0: add.w     r0, r7, #0x14
0x000D61C4: blx       #0xced34
0x000D61C8: ldr       r0, [r0]
0x000D61CA: blx       #0xcba80
0x000D61CE: cmp       r0, r6
0x000D61D0: bne       #0xd61e4
0x000D61D2: mov       r0, r4
0x000D61D4: blx       #0xd25a8
0x000D61D8: add.w     r0, r7, #0x14
0x000D61DC: blx       #0xced34
0x000D61E0: ldr       r0, [r0]
0x000D61E2: b         #0xd6216
0x000D61E4: add.w     r0, r7, #0x14
0x000D61E8: blx       #0xcdc38
0x000D61EC: mov       r0, r5
0x000D61EE: blx       #0xd26cc
0x000D61F2: add.w     r1, r7, #8
0x000D61F6: str       r0, [r7, #8]
0x000D61F8: adds      r0, r7, #4
0x000D61FA: blx       #0xc9874
0x000D61FE: add.w     r0, r7, #0x14
0x000D6202: adds      r1, r7, #4
0x000D6204: blx       #0xca508
0x000D6208: mov       r8, r0
0x000D620A: cmp       r0, #0
0x000D620C: bne       #0xd61c0
0x000D620E: mov       r0, r4
0x000D6210: blx       #0xd25a8
0x000D6214: mov       r0, r8
0x000D6216: add.w     r7, r7, #0x18
0x000D621A: mov       sp, r7
0x000D621C: pop.w     {r4, r5, r6, r7, r8, pc}
```

### Direct callers of target functions

### Dynamic relocations to model/event symbols
- .rel.dyn 0x1bfc24 -> `_ZTIN12SCALARDAEMON15SystemModelInfoE` (type 2)
- .rel.dyn 0x1bfc28 -> `_ZN12SCALARDAEMON15SystemModelInfoD1Ev` (type 2)
- .rel.dyn 0x1bfc2c -> `_ZN12SCALARDAEMON15SystemModelInfoD0Ev` (type 2)
- .rel.dyn 0x1bfc30 -> `_ZN12SCALARDAEMON15SystemModelInfo11notifyEventENS_11SD_EVENT_IDEPK9ParamList` (type 2)
- .rel.dyn 0x1bfc3c -> `_ZTSN12SCALARDAEMON15SystemModelInfoE` (type 2)
- .rel.dyn 0x1bfc48 -> `_ZTSN12SCALARDAEMON11SystemModelE` (type 2)
- .rel.dyn 0x1bfc54 -> `_ZTIN12SCALARDAEMON11SystemModelE` (type 2)
- .rel.dyn 0x1bfc58 -> `_ZN12SCALARDAEMON11SystemModelD1Ev` (type 2)
- .rel.dyn 0x1bfc5c -> `_ZN12SCALARDAEMON11SystemModelD0Ev` (type 2)
- .rel.dyn 0x1bfc60 -> `_ZN12SCALARDAEMON11SystemModel11notifyEventENS_11SD_EVENT_IDEPK9ParamList` (type 2)
- .rel.dyn 0x1bfccc -> `_ZTIN12SCALARDAEMON22SDComEventGroupElementE` (type 2)
- .rel.dyn 0x1bfce8 -> `_ZTIN12SCALARDAEMON22SDComEventGroupElementE` (type 2)
- .rel.dyn 0x1bfcd0 -> `_ZN12SCALARDAEMON22SDComEventGroupElementD1Ev` (type 2)
- .rel.dyn 0x1bfcd4 -> `_ZN12SCALARDAEMON22SDComEventGroupElementD0Ev` (type 2)
- .rel.dyn 0x1bfcd8 -> `_ZN12SCALARDAEMON22SDComEventGroupElement11notifyEventENS_11SD_EVENT_IDEPK9ParamList` (type 2)
- .rel.dyn 0x1bfcdc -> `_ZN12SCALARDAEMON22SDComEventGroupElement6notifyEPNS_14ParameterEntryE` (type 2)
- .rel.dyn 0x1bfce0 -> `_ZN12SCALARDAEMON22SDComEventGroupElement11notifyEventENS_11SD_EVENT_IDEjPK9ParamList` (type 2)
- .rel.dyn 0x1bfcec -> `_ZThn4_N12SCALARDAEMON22SDComEventGroupElementD1Ev` (type 2)
- .rel.dyn 0x1bfcf0 -> `_ZThn4_N12SCALARDAEMON22SDComEventGroupElementD0Ev` (type 2)
- .rel.dyn 0x1bfcf4 -> `_ZThn4_N12SCALARDAEMON22SDComEventGroupElement6notifyEPNS_14ParameterEntryE` (type 2)
- .rel.dyn 0x1bfcfc -> `_ZTSN12SCALARDAEMON22SDComEventGroupElementE` (type 2)
- .rel.dyn 0x1bfd00 -> `_ZTIN12SCALARDAEMON10SDComEventE` (type 2)
- .rel.dyn 0x1bfd0c -> `_ZTIN12SCALARDAEMON10SDComEventE` (type 2)
- .rel.dyn 0x1bfd28 -> `_ZTIN12SCALARDAEMON10SDComEventE` (type 2)
- .rel.dyn 0x1bfd10 -> `_ZN12SCALARDAEMON10SDComEventD1Ev` (type 2)
- .rel.dyn 0x1bfd14 -> `_ZN12SCALARDAEMON10SDComEventD0Ev` (type 2)
- .rel.dyn 0x1bfd18 -> `_ZN12SCALARDAEMON10SDComEvent11notifyEventENS_11SD_EVENT_IDEPK9ParamList` (type 2)
- .rel.dyn 0x1bfd1c -> `_ZN12SCALARDAEMON10SDComEvent6notifyEPNS_14ParameterEntryE` (type 2)
- .rel.dyn 0x1bfd20 -> `_ZN12SCALARDAEMON10SDComEvent11notifyEventENS_11SD_EVENT_IDEjPK9ParamList` (type 2)
- .rel.dyn 0x1bfd2c -> `_ZThn4_N12SCALARDAEMON10SDComEventD1Ev` (type 2)
- .rel.dyn 0x1bfd30 -> `_ZThn4_N12SCALARDAEMON10SDComEventD0Ev` (type 2)
- .rel.dyn 0x1bfd34 -> `_ZThn4_N12SCALARDAEMON10SDComEvent6notifyEPNS_14ParameterEntryE` (type 2)
- .rel.dyn 0x1bfd3c -> `_ZTSN12SCALARDAEMON10SDComEventE` (type 2)
- .rel.dyn 0x1c7cc8 -> `_ZTVN12SCALARDAEMON15SystemModelInfoE` (type 21)
- .rel.dyn 0x1c7da0 -> `_ZTVN12SCALARDAEMON11SystemModelE` (type 21)
- .rel.dyn 0x1c8078 -> `_ZTVN12SCALARDAEMON22SDComEventGroupElementE` (type 21)
- .rel.dyn 0x1c80c8 -> `_ZTVN12SCALARDAEMON10SDComEventE` (type 21)
- .rel.dyn 0x1d22b0 -> `_ZN12SCALARDAEMON26CameraEventFocusModeInitCbEv` (type 2)
- .rel.dyn 0x1d22b4 -> `_ZN12SCALARDAEMON29CameraEventFocusModeEventListE` (type 2)
- .rel.dyn 0x1d22b8 -> `_ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (type 2)
- .rel.dyn 0x1d22d0 -> `_ZN12SCALARDAEMON30CameraEventAutoFocusModeInitCbEv` (type 2)
- .rel.dyn 0x1d22d4 -> `_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE` (type 2)
- .rel.dyn 0x1d22d8 -> `_ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (type 2)
- .rel.dyn 0x1d239c -> `_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE` (type 2)
- .rel.dyn 0x1d23a0 -> `_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (type 2)
- .rel.dyn 0x1d2610 -> `_ZN12SCALARDAEMON25CameraEventFocusParamListE` (type 2)
- .rel.dyn 0x1d2614 -> `_ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (type 2)
- .rel.dyn 0x1d270c -> `_ZN12SCALARDAEMON30CameraEventFocusStartParamListE` (type 2)
- .rel.dyn 0x1d2710 -> `_ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (type 2)
- .rel.dyn 0x1d2720 -> `_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE` (type 2)
- .rel.dyn 0x1d2724 -> `_ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (type 2)
- .rel.dyn 0x1d28fc -> `_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE` (type 2)
- .rel.dyn 0x1d2900 -> `_ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (type 2)
- .rel.dyn 0x1d2aa0 -> `_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE` (type 2)
- .rel.dyn 0x1d2aa4 -> `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (type 2)
- .rel.dyn 0x1d2aa8 -> `_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE` (type 2)
- .rel.dyn 0x1d2aac -> `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (type 2)
- .rel.plt 0x1c47dc -> `_ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON10SDComEventEEE8allocateEjPKv` (type 22)
- .rel.plt 0x1c4828 -> `_ZN12SCALARDAEMON16SystemModelGroup11createModelERKNS_11SystemModel17InstanceParameterE` (type 22)
- .rel.plt 0x1c4844 -> `_ZNKSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE4findERS6_` (type 22)
- .rel.plt 0x1c4864 -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE12_Vector_implC1Ev` (type 22)
- .rel.plt 0x1c4878 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE15_M_destroy_nodeEPSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1c487c -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE7_M_initEv` (type 22)
- .rel.plt 0x1c48b4 -> `_ZN12SCALARDAEMON15SDComEventGroup4lockEv` (type 22)
- .rel.plt 0x1c48b8 -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1ERKSt14_List_iteratorIS2_E` (type 22)
- .rel.plt 0x1c48c0 -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE13_M_insert_auxEN9__gnu_cxx17__normal_iteratorIPS2_S4_EERKS2_` (type 22)
- .rel.plt 0x1c48f0 -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE5eraseESt17_Rb_tree_iteratorIS7_E` (type 22)
- .rel.plt 0x1c48fc -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_S_rightEPSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c4994 -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE3endEv` (type 22)
- .rel.plt 0x1c499c -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EED2Ev` (type 22)
- .rel.plt 0x1c49a4 -> `_ZNK12SCALARDAEMON11SystemModel10getModelIdEv` (type 22)
- .rel.plt 0x1c49c4 -> `_ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON22SDComEventGroupElementEE8allocateEjPKv` (type 22)
- .rel.plt 0x1c4a2c -> `_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList` (type 22)
- .rel.plt 0x1c4a34 -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEEC1Ev` (type 22)
- .rel.plt 0x1c4a44 -> `_ZN12SCALARDAEMON15SDComEventGroup19registerParameterIdEN15ScalarDaemonMsg12MSG_PARAM_IDE` (type 22)
- .rel.plt 0x1c4a74 -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE5eraseESt14_List_iteratorIS2_E` (type 22)
- .rel.plt 0x1c4a9c -> `_ZN12SCALARDAEMON15EventDispatcher16createSDComEventEv` (type 22)
- .rel.plt 0x1c4aa8 -> `_ZSt23__copy_move_backward_a2ILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_` (type 22)
- .rel.plt 0x1c4af8 -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEC1EPSt15_List_node_base` (type 22)
- .rel.plt 0x1c4b40 -> `_ZNKSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE5beginEv` (type 22)
- .rel.plt 0x1c4b44 -> `_ZN12SCALARDAEMON15SystemModelInfo24registerParameterEntriesEv` (type 22)
- .rel.plt 0x1c4b48 -> `_ZNKSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEdeEv` (type 22)
- .rel.plt 0x1c4bf4 -> `_ZN12SCALARDAEMON15EventDispatcher23releaseAllEventDispatchEj` (type 22)
- .rel.plt 0x1c4c24 -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE5beginEv` (type 22)
- .rel.plt 0x1c4c3c -> `_ZNK9__gnu_cxx17__normal_iteratorIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEE4baseEv` (type 22)
- .rel.plt 0x1c4c48 -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEneERKS6_` (type 22)
- .rel.plt 0x1c4c68 -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE19_M_get_Tp_allocatorEv` (type 22)
- .rel.plt 0x1c4c74 -> `_ZN12SCALARDAEMON22SDComEventGroupElementC1EPNS_15SDComEventGroupEPKcRKNS_10SDComEvent17InstanceParameterE` (type 22)
- .rel.plt 0x1c4c80 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EEC1Ev` (type 22)
- .rel.plt 0x1c4c90 -> `_ZN9__gnu_cxx13new_allocatorISt13_Rb_tree_nodeISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS3_11SystemModelEEEE10deallocateEPS9_j` (type 22)
- .rel.plt 0x1c4cd4 -> `_ZNKSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEneERKS3_` (type 22)
- .rel.plt 0x1c4ce0 -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE8_M_clearEv` (type 22)
- .rel.plt 0x1c4d58 -> `_ZN12SCALARDAEMON15EventDispatcher20releaseEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE` (type 22)
- .rel.plt 0x1c4d60 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE5beginEv` (type 22)
- .rel.plt 0x1c4d74 -> `_ZNK12SCALARDAEMON11SystemModel18showModelInfoStateEj` (type 22)
- .rel.plt 0x1c4d78 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE5beginEv` (type 22)
- .rel.plt 0x1c4d84 -> `_ZNKSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE4sizeEv` (type 22)
- .rel.plt 0x1c4da0 -> `_ZNK12SCALARDAEMON16SystemModelGroup18getSystemModelInfoENS_9SYS_MODELEj` (type 22)
- .rel.plt 0x1c4dbc -> `_ZNK12SCALARDAEMON16SystemModelGroup15showModelStatesENS_9SYS_MODELE` (type 22)
- .rel.plt 0x1c4dcc -> `_ZNSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEC1IjS3_EERKS_IT_T0_E` (type 22)
- .rel.plt 0x1c4df4 -> `_ZN12SCALARDAEMON15SystemModelInfo10invalidateEv` (type 22)
- .rel.plt 0x1c4dfc -> `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1c4e08 -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv` (type 22)
- .rel.plt 0x1c4e24 -> `_ZNK9__gnu_cxx17__normal_iteratorIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEEdeEv` (type 22)
- .rel.plt 0x1c4e2c -> `_ZNK12SCALARDAEMON15SystemModelInfo12getSDEventIdEv` (type 22)
- .rel.plt 0x1c4e38 -> `_ZN12SCALARDAEMON15EventDispatcher21createSDComEventGroupEv` (type 22)
- .rel.plt 0x1c4e54 -> `_ZNKSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE3endEv` (type 22)
- .rel.plt 0x1c4ea0 -> `_ZSt14__copy_move_a2ILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_` (type 22)
- .rel.plt 0x1c4ec8 -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEppEv` (type 22)
- .rel.plt 0x1c4ee4 -> `_ZNKSt10_Select1stISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEclERKS5_` (type 22)
- .rel.plt 0x1c4f28 -> `_ZN9__gnu_cxx17__normal_iteratorIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEEC1ERKS4_` (type 22)
- .rel.plt 0x1c4f2c -> `_ZN12SCALARDAEMON15SDComEventGroup14clearParamListEv` (type 22)
- .rel.plt 0x1c4f68 -> `_ZN12SCALARDAEMON20SystemParameterEntryC1ERKNS0_17InstanceParameterEPNS_15SystemModelInfoE` (type 22)
- .rel.plt 0x1c4f84 -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1EPKSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1c4f94 -> `_ZN9__gnu_cxx13new_allocatorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEE9constructEPS6_RKS6_` (type 22)
- .rel.plt 0x1c4fe0 -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEeqERKS7_` (type 22)
- .rel.plt 0x1c5030 -> `_ZNK12SCALARDAEMON10SDComEvent9showStateEv` (type 22)
- .rel.plt 0x1c5070 -> `_ZNK12SCALARDAEMON11SystemModel18getSystemModelInfoEj` (type 22)
- .rel.plt 0x1c50a4 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE5eraseESt17_Rb_tree_iteratorIS5_E` (type 22)
- .rel.plt 0x1c50d4 -> `_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE4findERS7_` (type 22)
- .rel.plt 0x1c5124 -> `_ZNKSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE12_M_check_lenEjPKc` (type 22)
- .rel.plt 0x1c512c -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EEC1Ev` (type 22)
- .rel.plt 0x1c514c -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE5eraseESt14_List_iteratorIS2_E` (type 22)
- .rel.plt 0x1c5160 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_S_rightEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c5190 -> `_ZN12SCALARDAEMON15EventDispatcherD1Ev` (type 22)
- .rel.plt 0x1c521c -> `_ZN12SCALARDAEMON16SystemModelGroupC1Ev` (type 22)
- .rel.plt 0x1c5224 -> `_ZN12SCALARDAEMON15SystemModelInfoD1Ev` (type 22)
- .rel.plt 0x1c5228 -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev` (type 22)
- .rel.plt 0x1c5240 -> `_ZNK12SCALARDAEMON15SystemModelInfo9showStateEb` (type 22)
- .rel.plt 0x1c525c -> `_ZN12SCALARDAEMON16SystemModelGroup11getTreeNameENS_14SYS_MODEL_TREEE` (type 22)
- .rel.plt 0x1c52c0 -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv` (type 22)
- .rel.plt 0x1c52c8 -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE4findERS3_` (type 22)
- .rel.plt 0x1c5330 -> `_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv` (type 22)
- .rel.plt 0x1c5370 -> `_ZN12SCALARDAEMON15SDComEventGroup9sendEventERKSt4listIP13SDComMsgParamSaIS3_EE` (type 22)
- .rel.plt 0x1c5394 -> `_ZNSt4pairIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelEEC1ERKS1_RKS3_` (type 22)
- .rel.plt 0x1c53ac -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE10_List_implC1Ev` (type 22)
- .rel.plt 0x1c53c4 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE14_M_create_nodeERKS2_` (type 22)
- .rel.plt 0x1c53c8 -> `_ZNK12SCALARDAEMON15SDComEventGroup13getEventMsgIdEv` (type 22)
- .rel.plt 0x1c53d0 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_M_beginEv` (type 22)
- .rel.plt 0x1c53e8 -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE7_M_initEv` (type 22)
- .rel.plt 0x1c53f8 -> `_ZN12SCALARDAEMON11SystemModel15createModelInfoEj` (type 22)
- .rel.plt 0x1c53fc -> `_ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON22SDComEventGroupElementEE10deallocateEPS3_j` (type 22)
- .rel.plt 0x1c5410 -> `_ZN12SCALARDAEMON15SystemModelInfoC1EPNS_11SystemModelERKNS0_17InstanceParameterE` (type 22)
- .rel.plt 0x1c542c -> `_ZN12SCALARDAEMON15SDComEventGroupC1EN15ScalarDaemonMsg10MESSAGE_IDE` (type 22)
- .rel.plt 0x1c5434 -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE4sizeEv` (type 22)
- .rel.plt 0x1c5444 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE10_M_insert_EPKSt18_Rb_tree_node_baseSE_RKS5_` (type 22)
- .rel.plt 0x1c5474 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EEC1Ev` (type 22)
- .rel.plt 0x1c5494 -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE3endEv` (type 22)
- .rel.plt 0x1c54c4 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEmmEv` (type 22)
- .rel.plt 0x1c54dc -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE6insertERKS7_` (type 22)
- .rel.plt 0x1c5514 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE7_S_leftEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c5534 -> `_ZNK12SCALARDAEMON15SystemModelInfo18isUpdatingNotifiedEv` (type 22)
- .rel.plt 0x1c5538 -> `_ZN12SCALARDAEMON15SDComEventGroup13notifyUpdatedERKSt4listIP13SDComMsgParamSaIS3_EE` (type 22)
- .rel.plt 0x1c5580 -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEppEv` (type 22)
- .rel.plt 0x1c55a0 -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE5beginEv` (type 22)
- .rel.plt 0x1c55c8 -> `_ZNK12SCALARDAEMON16SystemModelGroup14getSystemModelENS_9SYS_MODELE` (type 22)
- .rel.plt 0x1c55cc -> `_ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON10SDComEventEEE10deallocateEPS5_j` (type 22)
- .rel.plt 0x1c55e4 -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEC1Ev` (type 22)
- .rel.plt 0x1c5644 -> `_ZNKSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEdeEv` (type 22)
- .rel.plt 0x1c5650 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EED1Ev` (type 22)
- .rel.plt 0x1c5654 -> `_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm` (type 22)
- .rel.plt 0x1c56a8 -> `_ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1c56e8 -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE5beginEv` (type 22)
- .rel.plt 0x1c5738 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE10_M_insert_EPKSt18_Rb_tree_node_baseSF_RKS6_` (type 22)
- .rel.plt 0x1c573c -> `_ZN12SCALARDAEMON11SystemModel10invalidateEv` (type 22)
- .rel.plt 0x1c576c -> `_ZNKSt10_Select1stISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEclERKS6_` (type 22)
- .rel.plt 0x1c57ec -> `_ZNK12SCALARDAEMON15SystemModelInfo23getSystemParameterEntryENS_12PARAMETER_IDE` (type 22)
- .rel.plt 0x1c5800 -> `_ZSt13__copy_move_aILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_` (type 22)
- .rel.plt 0x1c5834 -> `_ZN12SCALARDAEMON10SDComEvent14registerClientEj` (type 22)
- .rel.plt 0x1c5848 -> `_ZN12SCALARDAEMON15EventDispatcherC1Ev` (type 22)
- .rel.plt 0x1c5854 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE6_S_keyEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c5870 -> `_ZN12SCALARDAEMON15SDComEventGroup6unlockEv` (type 22)
- .rel.plt 0x1c5900 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE13_Rb_tree_implISA_Lb0EEC1Ev` (type 22)
- .rel.plt 0x1c5910 -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEppEv` (type 22)
- .rel.plt 0x1c593c -> `_ZNK12SCALARDAEMON15SystemModelInfo9getNumberENS_12PARAMETER_IDE` (type 22)
- .rel.plt 0x1c595c -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE11_M_get_nodeEv` (type 22)
- .rel.plt 0x1c5978 -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE5beginEv` (type 22)
- .rel.plt 0x1c599c -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE11_M_allocateEj` (type 22)
- .rel.plt 0x1c59cc -> `_ZN12SCALARDAEMON15SDComEventGroupD1Ev` (type 22)
- .rel.plt 0x1c59d0 -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv` (type 22)
- .rel.plt 0x1c59f0 -> `_ZSt4copyIPPN12SCALARDAEMON22SDComEventGroupElementES3_ET0_T_S5_S4_` (type 22)
- .rel.plt 0x1c5a2c -> `_ZN12SCALARDAEMON15SDComEventGroup13startGroupingEv` (type 22)
- .rel.plt 0x1c5a58 -> `_ZSt9make_pairIjPN12SCALARDAEMON15SystemModelInfoEESt4pairIT_T0_ES4_S5_` (type 22)
- .rel.plt 0x1c5a5c -> `_ZN12SCALARDAEMON15SDComEventGroup16unregisterClientEj` (type 22)
- .rel.plt 0x1c5afc -> `_ZSt13copy_backwardIPPN12SCALARDAEMON22SDComEventGroupElementES3_ET0_T_S5_S4_` (type 22)
- .rel.plt 0x1c5b1c -> `_ZN12SCALARDAEMON15EventDispatcher15dispatchSDEventENS_11SD_EVENT_IDEPK9ParamList` (type 22)
- .rel.plt 0x1c5b6c -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv` (type 22)
- .rel.plt 0x1c5b74 -> `_ZNKSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEdeEv` (type 22)
- .rel.plt 0x1c5b88 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE16_M_insert_uniqueERKS5_` (type 22)
- .rel.plt 0x1c5b98 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE3endEv` (type 22)
- .rel.plt 0x1c5bf8 -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEeqERKS6_` (type 22)
- .rel.plt 0x1c5c54 -> `_ZN12SCALARDAEMON10SDComEvent4lockEv` (type 22)
- .rel.plt 0x1c5c78 -> `_ZN12SCALARDAEMON10SDComEvent9sendEventEjRKSt4listIP13SDComMsgParamSaIS3_EE` (type 22)
- .rel.plt 0x1c5c88 -> `_ZN9__gnu_cxx13new_allocatorISt13_Rb_tree_nodeISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS3_11SystemModelEEEE8allocateEjPKv` (type 22)
- .rel.plt 0x1c5cb8 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_S_valueEPKSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1c5cc8 -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EED1Ev` (type 22)
- .rel.plt 0x1c5cfc -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEC1Ev` (type 22)
- .rel.plt 0x1c5d1c -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE11_M_get_nodeEv` (type 22)
- .rel.plt 0x1c5d3c -> `_ZN12SCALARDAEMON11SystemModel29registerModelParameterEntriesEv` (type 22)
- .rel.plt 0x1c5d78 -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEeqERKS7_` (type 22)
- .rel.plt 0x1c5d9c -> `_ZNKSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE4sizeEv` (type 22)
- .rel.plt 0x1c5da0 -> `_ZN12SCALARDAEMON15EventDispatcher20initializeSDComEventEv` (type 22)
- .rel.plt 0x1c5dec -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE7_S_leftEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c5df8 -> `_ZN9__gnu_cxxmiIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEEENS_17__normal_iteratorIT_T0_E15difference_typeERKSB_SE_` (type 22)
- .rel.plt 0x1c5e3c -> `_ZN12SCALARDAEMON16SystemModelGroup10invalidateEv` (type 22)
- .rel.plt 0x1c5e68 -> `_ZN12SCALARDAEMON15SystemModelInfo6updateEv` (type 22)
- .rel.plt 0x1c5e98 -> `_ZN12SCALARDAEMON15EventDispatcher20requestEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE` (type 22)
- .rel.plt 0x1c5ea8 -> `_ZNSt4pairIKN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelEEC1IS1_S4_EERKS_IT_T0_E` (type 22)
- .rel.plt 0x1c5eac -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEppEv` (type 22)
- .rel.plt 0x1c5ec0 -> `_ZNK12SCALARDAEMON15SystemModelInfo7getNameEv` (type 22)
- .rel.plt 0x1c5edc -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEptEv` (type 22)
- .rel.plt 0x1c5ee8 -> `_ZNSt4pairISt17_Rb_tree_iteratorIS_IKjPN12SCALARDAEMON15SystemModelInfoEEEbEC1ERKS6_RKb` (type 22)
- .rel.plt 0x1c5f1c -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE4findERS1_` (type 22)
- .rel.plt 0x1c5f30 -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EEC2Ev` (type 22)
- .rel.plt 0x1c5f6c -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE14_M_create_nodeERKS5_` (type 22)
- .rel.plt 0x1c5f80 -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEeqERKS6_` (type 22)
- .rel.plt 0x1c5f84 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE8_M_eraseESt14_List_iteratorIS2_E` (type 22)
- .rel.plt 0x1c5fb0 -> `_ZNSt4pairISt17_Rb_tree_iteratorIS_IKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEbEC1ERKS7_RKb` (type 22)
- .rel.plt 0x1c5fbc -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EEC2Ev` (type 22)
- .rel.plt 0x1c5ff8 -> `_ZNKSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEneERKS3_` (type 22)
- .rel.plt 0x1c6018 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_S_valueEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c601c -> `_ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON10SDComEventEE9constructEPS3_RKS3_` (type 22)
- .rel.plt 0x1c6030 -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE11_M_get_nodeEv` (type 22)
- .rel.plt 0x1c6064 -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EEC2Ev` (type 22)
- .rel.plt 0x1c6080 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE6_M_endEv` (type 22)
- .rel.plt 0x1c60c8 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEmmEv` (type 22)
- .rel.plt 0x1c60d8 -> `_ZNSt4pairIjPN12SCALARDAEMON15SystemModelInfoEEC1ERKjRKS2_` (type 22)
- .rel.plt 0x1c6148 -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EEC1Ev` (type 22)
- .rel.plt 0x1c6168 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_S_rightEPSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c61bc -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE14_M_create_nodeERKS2_` (type 22)
- .rel.plt 0x1c61cc -> `_ZN12SCALARDAEMON15EventDispatcher5clearEv` (type 22)
- .rel.plt 0x1c61e8 -> `_ZNSt11__copy_moveILb0ELb1ESt26random_access_iterator_tagE8__copy_mIPN12SCALARDAEMON22SDComEventGroupElementEEEPT_PKS6_S9_S7_` (type 22)
- .rel.plt 0x1c6214 -> `_ZSt18uninitialized_copyIPPN12SCALARDAEMON22SDComEventGroupElementES3_ET0_T_S5_S4_` (type 22)
- .rel.plt 0x1c6224 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev` (type 22)
- .rel.plt 0x1c6230 -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_M_beginEv` (type 22)
- .rel.plt 0x1c6264 -> `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1c626c -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_M_beginEv` (type 22)
- .rel.plt 0x1c6278 -> `_ZN12SCALARDAEMON10SDComEvent10initializeEv` (type 22)
- .rel.plt 0x1c632c -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE11_M_put_nodeEPSt10_List_nodeIS2_E` (type 22)
- .rel.plt 0x1c6348 -> `_ZN12SCALARDAEMON15EventDispatcher21deleteSDComEventGroupEv` (type 22)
- .rel.plt 0x1c635c -> `_ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE` (type 22)
- .rel.plt 0x1c6368 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE6_M_endEv` (type 22)
- .rel.plt 0x1c6384 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EED1Ev` (type 22)
- .rel.plt 0x1c638c -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE3endEv` (type 22)
- .rel.plt 0x1c63ac -> `_ZN12SCALARDAEMON11SystemModelC1ERKNS0_17InstanceParameterE` (type 22)
- .rel.plt 0x1c63d4 -> `_ZN12SCALARDAEMON15SDComEventGroup10addElementEPNS_22SDComEventGroupElementE` (type 22)
- .rel.plt 0x1c6428 -> `_ZNKSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEdeEv` (type 22)
- .rel.plt 0x1c6478 -> `_ZSt22__copy_move_backward_aILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_` (type 22)
- .rel.plt 0x1c648c -> `_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1EPSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1c6494 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEppEv` (type 22)
- .rel.plt 0x1c6498 -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5eraseESt17_Rb_tree_iteratorIS8_E` (type 22)
- .rel.plt 0x1c64c4 -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE8_M_eraseESt14_List_iteratorIS2_E` (type 22)
- .rel.plt 0x1c64d0 -> `_ZSt22__uninitialized_move_aIPPN12SCALARDAEMON22SDComEventGroupElementES3_SaIS2_EET0_T_S6_S5_RT1_` (type 22)
- .rel.plt 0x1c651c -> `_ZN12SCALARDAEMON15EventDispatcher16dispatchKeyEventENS_8KEY_CODEENS_9KEY_STATEE` (type 22)
- .rel.plt 0x1c658c -> `_ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv` (type 22)
- .rel.plt 0x1c65bc -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EED1Ev` (type 22)
- .rel.plt 0x1c65f4 -> `_ZNSt20__uninitialized_copyILb1EE18uninitialized_copyIPPN12SCALARDAEMON22SDComEventGroupElementES5_EET0_T_S7_S6_` (type 22)
- .rel.plt 0x1c661c -> `_ZSt9make_pairIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelEESt4pairIT_T0_ES5_S6_` (type 22)
- .rel.plt 0x1c6688 -> `_ZN12SCALARDAEMON15SystemModelInfo20createParameterEntryERKNS_20SystemParameterEntry17InstanceParameterE` (type 22)
- .rel.plt 0x1c66bc -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE6_S_keyEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c6700 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE6_S_keyEPKSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1c674c -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE13_Rb_tree_implIS9_Lb0EEC1Ev` (type 22)
- .rel.plt 0x1c6770 -> `_ZN12SCALARDAEMON10SDComEvent13freeParamListERSt4listIP13SDComMsgParamSaIS3_EE` (type 22)
- .rel.plt 0x1c6774 -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_` (type 22)
- .rel.plt 0x1c6778 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEC1Ev` (type 22)
- .rel.plt 0x1c6784 -> `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1c683c -> `_ZN12SCALARDAEMON11SystemModelD1Ev` (type 22)
- .rel.plt 0x1c6854 -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev` (type 22)
- .rel.plt 0x1c6868 -> `_ZNKSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE4sizeEv` (type 22)
- .rel.plt 0x1c68e4 -> `_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv` (type 22)
- .rel.plt 0x1c68f8 -> `_ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv` (type 22)
- .rel.plt 0x1c6934 -> `_ZNK12SCALARDAEMON11SystemModel15getLocalEventIdEv` (type 22)
- .rel.plt 0x1c6968 -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEneERKS6_` (type 22)
- .rel.plt 0x1c6990 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_M_beginEv` (type 22)
- .rel.plt 0x1c69b4 -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE4sizeEv` (type 22)
- .rel.plt 0x1c69bc -> `_ZN12SCALARDAEMON10SDComEventC1ERKNS0_17InstanceParameterE` (type 22)
- .rel.plt 0x1c69c4 -> `_ZN12SCALARDAEMON15SDComEventGroup5flushEv` (type 22)
- .rel.plt 0x1c69d4 -> `_ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON15SDComEventGroupEEE10deallocateEPS5_j` (type 22)
- .rel.plt 0x1c69dc -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEED1Ev` (type 22)
- .rel.plt 0x1c6a24 -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEppEv` (type 22)
- .rel.plt 0x1c6a48 -> `_ZN12SCALARDAEMON15SDComEventGroup21unregisterParameterIdEN15ScalarDaemonMsg12MSG_PARAM_IDE` (type 22)
- .rel.plt 0x1c6a50 -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE10_List_implC1Ev` (type 22)
- .rel.plt 0x1c6a58 -> `_ZN12SCALARDAEMON10SDComEvent5clearEv` (type 22)
- .rel.plt 0x1c6a78 -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE13_M_deallocateEPS2_j` (type 22)
- .rel.plt 0x1c6a9c -> `_ZNK12SCALARDAEMON11SystemModel12getModelNameEv` (type 22)
- .rel.plt 0x1c6aa4 -> `_ZNKSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE5beginEv` (type 22)
- .rel.plt 0x1c6acc -> `_ZN12SCALARDAEMON15EventDispatcher4lockEv` (type 22)
- .rel.plt 0x1c6ad4 -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1Ev` (type 22)
- .rel.plt 0x1c6b04 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_S_valueEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c6b18 -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE8_M_clearEv` (type 22)
- .rel.plt 0x1c6b64 -> `_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event` (type 22)
- .rel.plt 0x1c6b70 -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEC1EPKSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1c6ba4 -> `_ZNK12SCALARDAEMON12ScalarDaemon19getSystemModelGroupEv` (type 22)
- .rel.plt 0x1c6bc4 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE11_M_put_nodeEPSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1c6be8 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE9push_backERKS2_` (type 22)
- .rel.plt 0x1c6c08 -> `_ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON15SDComEventGroupEE9constructEPS3_RKS3_` (type 22)
- .rel.plt 0x1c6c44 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE7_S_leftEPSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c6c84 -> `_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE` (type 22)
- .rel.plt 0x1c6cb4 -> `_ZNK12SCALARDAEMON11SystemModel9showStateEv` (type 22)
- .rel.plt 0x1c6d0c -> `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1c6d8c -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE5beginEv` (type 22)
- .rel.plt 0x1c6da8 -> `_ZN12SCALARDAEMON16SystemModelGroupD1Ev` (type 22)
- .rel.plt 0x1c6db8 -> `_ZN12SCALARDAEMON15SystemModelInfo8validateEv` (type 22)
- .rel.plt 0x1c6eac -> `_ZN12SCALARDAEMON15SDComEventGroup14registerClientEj` (type 22)
- .rel.plt 0x1c6eb8 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE14_M_create_nodeERKS6_` (type 22)
- .rel.plt 0x1c6ec0 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE9_M_insertESt14_List_iteratorIS2_ERKS2_` (type 22)
- .rel.plt 0x1c6f0c -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE14_M_lower_boundEPKSt13_Rb_tree_nodeIS6_ESG_RS3_` (type 22)
- .rel.plt 0x1c6f10 -> `_ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv` (type 22)
- .rel.plt 0x1c6f24 -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE6insertERKS8_` (type 22)
- .rel.plt 0x1c6f3c -> `_ZN9__gnu_cxx13new_allocatorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS2_11SystemModelEEE9constructEPS7_RKS7_` (type 22)
- .rel.plt 0x1c6f54 -> `_ZN12SCALARDAEMON22SDComEventGroupElementD1Ev` (type 22)
- .rel.plt 0x1c6f60 -> `_ZN9__gnu_cxx13new_allocatorISt13_Rb_tree_nodeISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEE8allocateEjPKv` (type 22)
- .rel.plt 0x1c6f84 -> `_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv` (type 22)
- .rel.plt 0x1c6f88 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_S_rightEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c6fac -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE15_M_destroy_nodeEPSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1c6fc0 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EEC1Ev` (type 22)
- .rel.plt 0x1c7018 -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EED1Ev` (type 22)
- .rel.plt 0x1c7038 -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EED2Ev` (type 22)
- .rel.plt 0x1c705c -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE3endEv` (type 22)
- .rel.plt 0x1c7078 -> `_ZSt8distanceISt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEENSt15iterator_traitsIT_E15difference_typeES6_S6_` (type 22)
- .rel.plt 0x1c70ac -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE13_Rb_tree_implIS9_Lb0EE13_M_initializeEv` (type 22)
- .rel.plt 0x1c70b0 -> `_ZN12SCALARDAEMON16SystemModelGroup32registerAllModelParameterEntriesEv` (type 22)
- .rel.plt 0x1c7120 -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE9_M_insertESt14_List_iteratorIS2_ERKS2_` (type 22)
- .rel.plt 0x1c7134 -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEC1Ev` (type 22)
- .rel.plt 0x1c7154 -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE5beginEv` (type 22)
- .rel.plt 0x1c716c -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEEC1Ev` (type 22)
- .rel.plt 0x1c7178 -> `_ZN9__gnu_cxx13new_allocatorISt13_Rb_tree_nodeISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEE10deallocateEPS8_j` (type 22)
- .rel.plt 0x1c7180 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_M_eraseEPSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1c7184 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE3endEv` (type 22)
- .rel.plt 0x1c71bc -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE5eraseESt17_Rb_tree_iteratorIS6_E` (type 22)
- .rel.plt 0x1c71c0 -> `_ZN12SCALARDAEMON10SDComEventD2Ev` (type 22)
- .rel.plt 0x1c71c8 -> `_ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON22SDComEventGroupElementEE9constructEPS3_RKS3_` (type 22)
- .rel.plt 0x1c71fc -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE11_M_put_nodeEPSt10_List_nodeIS2_E` (type 22)
- .rel.plt 0x1c7204 -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE9push_backERKS2_` (type 22)
- .rel.plt 0x1c7220 -> `_ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv` (type 22)
- .rel.plt 0x1c7284 -> `_ZN12SCALARDAEMON10SDComEvent16unregisterClientEj` (type 22)
- .rel.plt 0x1c72a0 -> `_ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1c7314 -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1Ev` (type 22)
- .rel.plt 0x1c7358 -> `_ZNK12SCALARDAEMON15EventDispatcher19showSDComEventStateEv` (type 22)
- .rel.plt 0x1c73b8 -> `_ZNKSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEneERKS3_` (type 22)
- .rel.plt 0x1c73c0 -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE6_M_endEv` (type 22)
- .rel.plt 0x1c73d0 -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEC1EPKSt15_List_node_base` (type 22)
- .rel.plt 0x1c73f0 -> `_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE4sizeEv` (type 22)
- .rel.plt 0x1c73f8 -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEptEv` (type 22)
- .rel.plt 0x1c74d4 -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_` (type 22)
- .rel.plt 0x1c74f4 -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE3endEv` (type 22)
- .rel.plt 0x1c7514 -> `_ZN12SCALARDAEMON10SDComEvent6unlockEv` (type 22)
- .rel.plt 0x1c7544 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_S_valueEPKSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1c7578 -> `_ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON15SDComEventGroupEEE8allocateEjPKv` (type 22)
- .rel.plt 0x1c75c0 -> `_ZN12SCALARDAEMON10SDComEvent9sendEventERKSt4listIP13SDComMsgParamSaIS3_EE` (type 22)
- .rel.plt 0x1c760c -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE11_M_get_nodeEv` (type 22)
- .rel.plt 0x1c7678 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE13_Rb_tree_implISA_Lb0EE13_M_initializeEv` (type 22)
- .rel.plt 0x1c7680 -> `_ZN12SCALARDAEMON15EventDispatcher6unlockEv` (type 22)
- .rel.plt 0x1c7684 -> `_ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList` (type 22)
- .rel.plt 0x1c76cc -> `_ZSt10__distanceISt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEENSt15iterator_traitsIT_E15difference_typeES6_S6_St18input_iterator_tag` (type 22)
- .rel.plt 0x1c76e0 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE3endEv` (type 22)
- .rel.plt 0x1c772c -> `_ZSt22__uninitialized_copy_aIPPN12SCALARDAEMON22SDComEventGroupElementES3_S2_ET0_T_S5_S4_RSaIT1_E` (type 22)
- .rel.plt 0x1c7740 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE11_M_put_nodeEPSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1c7744 -> `_ZNKSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE3endEv` (type 22)
- .rel.plt 0x1c77a0 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEC1EPSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1c77c8 -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE9push_backERKS2_` (type 22)
- .rel.plt 0x1c7814 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_M_eraseEPSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1c782c -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1EPSt15_List_node_base` (type 22)
- .rel.plt 0x1c7838 -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EED2Ev` (type 22)
- .rel.plt 0x1c784c -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE14_M_lower_boundEPKSt13_Rb_tree_nodeIS5_ESF_RS1_` (type 22)
- .rel.plt 0x1c7850 -> `_ZN12SCALARDAEMON10SDComEventD1Ev` (type 22)
- .rel.plt 0x1c7870 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE16_M_insert_uniqueERKS6_` (type 22)
- .rel.plt 0x1c78a4 -> `_ZNSt20__copy_move_backwardILb0ELb1ESt26random_access_iterator_tagE13__copy_move_bIPN12SCALARDAEMON22SDComEventGroupElementEEEPT_PKS6_S9_S7_` (type 22)
- .rel.plt 0x1c78d4 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE7_S_leftEPSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1c7928 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv` (type 22)
- .rel.plt 0x1c7940 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE6_S_keyEPKSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1c797c -> `_ZNK12SCALARDAEMON10SDComEvent13getEventMsgIdEv` (type 22)
- .rel.plt 0x1c79bc -> `_ZNKSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEneERKS3_` (type 22)
- .rel.plt 0x1c79d8 -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv` (type 22)
- .rel.plt 0x1c7a50 -> `_ZN12SCALARDAEMON10SDComEventC2ERKNS0_17InstanceParameterE` (type 22)
- .rel.plt 0x1c7a58 -> `_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv` (type 22)
- .rel.plt 0x1c7a70 -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE6_M_endEv` (type 22)

### Initialization sections
- .init_array @ 0x1b7700 size 32 bytes; raw bytes `a9320d000d9d0d0051ac0d0081780e00d9cf0e00f1d40e00816f100015a61300`
- .fini_array @ 0x1b7720 size 4 bytes; raw bytes `69320d00`

### Model/event objects
- `_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE` @ 0x1d21b8 size 12
- `_ZTVN12SCALARDAEMON11SystemModelE` @ 0x1bfc50 size 20
- `_ZTIN12SCALARDAEMON11SystemModelE` @ 0x1bfc44 size 12
- `_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE` @ 0x1d1fac size 8
- `_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE` @ 0x1d2124 size 12
- `_ZTIN12SCALARDAEMON10SDComEventE` @ 0x1bfd38 size 32
- `_ZTVN12SCALARDAEMON10SDComEventE` @ 0x1bfd08 size 48
- `_ZTSN12SCALARDAEMON15SystemModelInfoE` @ 0x15a95c size 34
- `_ZTIN12SCALARDAEMON22SDComEventGroupElementE` @ 0x1bfcf8 size 12
- `_ZTSN12SCALARDAEMON11SystemModelE` @ 0x15a97e size 30
- `_ZN12SCALARDAEMON29CameraEventFocusModeEventListE` @ 0x1d1fa4 size 8
- `_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE` @ 0x1d202c size 44
- `_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE` @ 0x1d219c size 12
- `_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE` @ 0x1d2008 size 12
- `_ZTSN12SCALARDAEMON22SDComEventGroupElementE` @ 0x16139c size 41
- `_ZN12SCALARDAEMON30CameraEventFocusStartParamListE` @ 0x1d21cc size 12
- `_ZTVN12SCALARDAEMON15SystemModelInfoE` @ 0x1bfc20 size 20
- `_ZN12SCALARDAEMON25CameraEventFocusParamListE` @ 0x1d20fc size 12
- `_ZTVN12SCALARDAEMON22SDComEventGroupElementE` @ 0x1bfcc8 size 48
- `_ZTSN12SCALARDAEMON10SDComEventE` @ 0x1621cd size 29
- `_ZTIN12SCALARDAEMON15SystemModelInfoE` @ 0x1bfc38 size 12

## A7II

ELF: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libScalarDaemon.so`
Functions scanned: 7499

### Model/event constructors and registration functions

#### `_ZN12SCALARDAEMON30CameraEventFocusPositionInitCbEv` @ 0x13d618 (32 bytes)

```asm
0x0013D618: ldr       r3, [pc, #0x14]
0x0013D61A: mov.w     r2, #-1
0x0013D61E: push      {r7, lr}
0x0013D620: add       r3, pc
0x0013D622: add       r7, sp, #0
0x0013D624: str       r2, [r3]
0x0013D626: ldr       r3, [pc, #0xc]
0x0013D628: add       r3, pc
0x0013D62A: str       r2, [r3]
0x0013D62C: pop       {r7, pc}
0x0013D62E: nop       
0x0013D630: ldr       r5, [sp, #0x2d0]
0x0013D632: movs      r3, r1
0x0013D634: ldr       r5, [sp, #0x100]
0x0013D636: movs      r3, r1
```

#### `_ZN12SCALARDAEMON10SDComEventC2ERKNS0_17InstanceParameterE` @ 0x147008 (288 bytes)

```asm
0x00147008: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x0014700C: mov       r5, r0
0x0014700E: sub       sp, #0x14
0x00147010: add.w     fp, r5, #4
0x00147014: add       r7, sp, #0
0x00147016: mov       r4, r1
0x00147018: ldr       r6, [pc, #0x104]
0x0014701A: blx       #0x116030
0x0014701E: mov       r0, fp
0x00147020: blx       #0x119ea0
0x00147024: ldr       r3, [pc, #0xfc]
0x00147026: add       r6, pc
0x00147028: add.w     sl, r5, #0x24
0x0014702C: add.w     sb, r5, #0x2c
0x00147030: ldr       r3, [r6, r3]
0x00147032: add.w     r2, r3, #8
0x00147036: adds      r3, #0x24
0x00147038: str       r3, [r5, #4]
0x0014703A: ldr       r3, [r4, #4]
0x0014703C: str       r2, [r5]
0x0014703E: str       r3, [r5, #8]
0x00147040: ldr       r3, [r4, #0xc]
0x00147042: str       r3, [r5, #0xc]
0x00147044: ldr       r3, [r4, #0x14]
0x00147046: str       r3, [r5, #0x10]
0x00147048: ldr       r3, [r4]
0x0014704A: str       r3, [r5, #0x14]
0x0014704C: ldrb      r3, [r4, #0x18]
0x0014704E: strb      r3, [r5, #0x18]
0x00147050: add.w     r3, r5, #0x1c
0x00147054: mov       r0, r3
0x00147056: str       r3, [r7, #4]
0x00147058: blx       #0x116ba8
0x0014705C: mov       r0, sl
0x0014705E: blx       #0x116cc8
0x00147062: mov       r0, sb
0x00147064: blx       #0x11ef60
0x00147068: add.w     r0, r5, #0x34
0x0014706C: movs      r1, #0
0x0014706E: blx       #0x115224
0x00147072: mov       r0, r5
0x00147074: blx       #0x11b554
0x00147078: blx       #0x121438
0x0014707C: mov       r8, r0
0x0014707E: blx       #0x11e738
0x00147082: mov       r6, r0
0x00147084: cbz       r0, #0x14708c
0x00147086: blx       #0x11f36c
0x0014708A: mov       r6, r0
0x0014708C: mov       r0, r8
0x0014708E: blx       #0x11e984
0x00147092: str       r0, [r7]
0x00147094: cbz       r6, #0x1470c4
0x00147096: ldr       r3, [r4, #8]
0x00147098: cbz       r3, #0x1470c4
0x0014709A: mov.w     r8, #0
0x0014709E: b         #0x1470b8
0x001470A0: mov       r0, r6
0x001470A2: mov       r2, r5
0x001470A4: str       r1, [r7, #0xc]
0x001470A6: blx       #0x118610
0x001470AA: mov       r0, sl
0x001470AC: add.w     r1, r7, #0xc
0x001470B0: blx       #0x117b70
0x001470B4: add.w     r8, r8, #4
0x001470B8: ldr       r3, [r4, #8]
0x001470BA: ldr.w     r1, [r3, r8]
0x001470BE: cmp.w     r1, #-1
0x001470C2: bne       #0x1470a0
0x001470C4: ldr       r3, [r4, #0x10]
0x001470C6: cbz       r3, #0x1470f0
0x001470C8: movs      r6, #0
0x001470CA: b         #0x1470e8
0x001470CC: ldr       r0, [r7]
0x001470CE: str       r1, [r7, #8]
0x001470D0: blx       #0x11d8ec
0x001470D4: cbz       r0, #0x1470e6
0x001470D6: mov       r1, fp
0x001470D8: blx       #0x115de0
0x001470DC: mov       r0, sb
0x001470DE: add.w     r1, r7, #8
0x001470E2: blx       #0x120a5c
0x001470E6: adds      r6, #4
0x001470E8: ldr       r3, [r4, #0x10]
0x001470EA: ldr       r1, [r3, r6]
0x001470EC: cmp       r1, #0
0x001470EE: bne       #0x1470cc
0x001470F0: mov       r0, r5
0x001470F2: add.w     r7, r7, #0x14
0x001470F6: mov       sp, r7
0x001470F8: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x001470FC: mov       r0, sb
0x001470FE: blx       #0x118420
0x00147102: mov       r0, sl
0x00147104: blx       #0x11f2b4
0x00147108: ldr       r0, [r7, #4]
0x0014710A: blx       #0x1191c8
0x0014710E: adds      r0, r5, #4
0x00147110: blx       #0x116b9c
0x00147114: mov       r0, r5
0x00147116: blx       #0x118780
0x0014711A: blx       #0x11bb74
0x0014711E: nop       
0x00147120: pop       {r1, r2, r3, r4, r5, r6, r7, pc}
0x00147122: movs      r1, r1
0x00147124: ldr       r0, [pc, #0x190]
0x00147126: movs      r0, r0
```

#### `_ZN12SCALARDAEMON16SystemModelGroupC2Ev` @ 0x139de4 (64 bytes)

```asm
0x00139DE4: push      {r3, r4, r5, r6, r7, lr}
0x00139DE6: add       r7, sp, #0
0x00139DE8: ldr       r4, [pc, #0x30]
0x00139DEA: mov       r6, r0
0x00139DEC: movs      r5, #0
0x00139DEE: blx       #0x11f080
0x00139DF2: add       r4, pc
0x00139DF4: b         #0x139dfe
0x00139DF6: mov       r0, r6
0x00139DF8: blx       #0x114f18
0x00139DFC: adds      r5, #1
0x00139DFE: ldr       r3, [pc, #0x20]
0x00139E00: lsls      r2, r5, #4
0x00139E02: ldr       r3, [r4, r3]
0x00139E04: adds      r1, r2, r3
0x00139E06: ldr       r3, [r2, r3]
0x00139E08: cmp.w     r3, #-1
0x00139E0C: bne       #0x139df6
0x00139E0E: mov       r0, r6
0x00139E10: pop       {r3, r4, r5, r6, r7, pc}
0x00139E12: mov       r0, r6
0x00139E14: blx       #0x11cd68
0x00139E18: blx       #0x11bb74
0x00139E1C: str       r0, [sp, #0xc8]
0x00139E1E: movs      r2, r1
0x00139E20: cmn       r4, r1
0x00139E22: movs      r0, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcherD2Ev` @ 0x12403a (70 bytes)

```asm
0x0012403A: push      {r4, r5, r7, lr}
0x0012403C: add       r7, sp, #0
0x0012403E: mov       r5, r0
0x00124040: blx       #0x11cfe8
0x00124044: ldr       r4, [r5]
0x00124046: cbz       r4, #0x124054
0x00124048: mov       r0, r4
0x0012404A: blx       #0x117aa8
0x0012404E: mov       r0, r4
0x00124050: blx       #0x11ab48
0x00124054: add.w     r0, r5, #0x14
0x00124058: blx       #0x11b4f0
0x0012405C: add.w     r0, r5, #0xc
0x00124060: blx       #0x11c2f4
0x00124064: adds      r0, r5, #4
0x00124066: blx       #0x119d8c
0x0012406A: mov       r0, r5
0x0012406C: pop       {r4, r5, r7, pc}
0x0012406E: add.w     r0, r5, #0xc
0x00124072: blx       #0x11c2f4
0x00124076: adds      r0, r5, #4
0x00124078: blx       #0x119d8c
0x0012407C: blx       #0x11bb74
```

#### `_ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` @ 0x140e48 (312 bytes)

```asm
0x00140E48: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x00140E4C: sub       sp, #0xc
0x00140E4E: mov       r4, r0
0x00140E50: add       r7, sp, #0
0x00140E52: mov       r0, r2
0x00140E54: mov       r5, r2
0x00140E56: blx       #0x11b000
0x00140E5A: movw      r3, #0x1203
0x00140E5E: cmp       r4, r3
0x00140E60: bne       #0x140f20
0x00140E62: blx       #0x121438
0x00140E66: blx       #0x11e984
0x00140E6A: movw      r1, #0x1213
0x00140E6E: mov       r8, r0
0x00140E70: blx       #0x11d8ec
0x00140E74: mov       r4, r0
0x00140E76: cmp       r0, #0
0x00140E78: beq       #0x140f1a
0x00140E7A: blx       #0x11ae18
0x00140E7E: cmp       r0, #0
0x00140E80: beq       #0x140f22
0x00140E82: mov       r0, r4
0x00140E84: blx       #0x11539c
0x00140E88: cmp       r0, #0
0x00140E8A: beq       #0x140f22
0x00140E8C: b         #0x140f36
0x00140E8E: blx       #0x11ae18
0x00140E92: cmp       r0, #0
0x00140E94: beq       #0x140f22
0x00140E96: mov       r0, r4
0x00140E98: blx       #0x11539c
0x00140E9C: cmp       r0, #2
0x00140E9E: bne       #0x140f48
0x00140EA0: mov       r0, r6
0x00140EA2: blx       #0x11539c
0x00140EA6: cmp       r0, #0
0x00140EA8: beq       #0x140f22
0x00140EAA: b         #0x140f48
0x00140EAC: ldr       r3, [pc, #0xc8]
0x00140EAE: ldr       r2, [r7, #4]
0x00140EB0: add       r3, pc
0x00140EB2: ldr       r3, [r3]
0x00140EB4: cmp       r2, r3
0x00140EB6: beq       #0x140f22
0x00140EB8: blx       #0x121438
0x00140EBC: movs      r1, #3
0x00140EBE: blx       #0x11ea68
0x00140EC2: cmp.w     r0, #-1
0x00140EC6: beq       #0x140ee4
0x00140EC8: mov       r0, r4
0x00140ECA: blx       #0x11539c
0x00140ECE: cmp       r0, #1
0x00140ED0: beq       #0x140edc
0x00140ED2: mov       r0, r6
0x00140ED4: blx       #0x11539c
0x00140ED8: cmp       r0, #6
0x00140EDA: bne       #0x140f72
0x00140EDC: movs      r0, #2
0x00140EDE: blx       #0x11cd50
0x00140EE2: cbnz      r0, #0x140f20
0x00140EE4: movs      r0, #0x10
0x00140EE6: blx       #0x11507c
0x00140EEA: movw      r1, #0x109
0x00140EEE: movs      r2, #0
0x00140EF0: mov       r4, r0
0x00140EF2: blx       #0x11dfe8
0x00140EF6: ldr       r1, [r7, #4]
0x00140EF8: mov       r0, r4
0x00140EFA: blx       #0x11c488
0x00140EFE: add.w     r1, r7, #8
0x00140F02: mov       r0, r5
0x00140F04: str       r4, [r1, #-0x8]!
0x00140F08: mov       r1, r7
0x00140F0A: blx       #0x120d14
0x00140F0E: ldr       r3, [pc, #0x6c]
0x00140F10: ldr       r2, [r7, #4]
0x00140F12: movs      r0, #1
0x00140F14: add       r3, pc
0x00140F16: str       r2, [r3]
0x00140F18: b         #0x140f22
0x00140F1A: b         #0x140f22
0x00140F1C: mov       r0, r6
0x00140F1E: b         #0x140f22
0x00140F20: movs      r0, #0
0x00140F22: add.w     r7, r7, #0xc
0x00140F26: mov       sp, r7
0x00140F28: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x00140F2C: mov       r0, r4
0x00140F2E: blx       #0x11ab48
0x00140F32: blx       #0x11bb74
0x00140F36: mov       r0, r8
0x00140F38: movw      r1, #0x1215
0x00140F3C: blx       #0x11d8ec
0x00140F40: mov       r6, r0
0x00140F42: cmp       r0, #0
0x00140F44: bne       #0x140e8e
0x00140F46: b         #0x140f1c
0x00140F48: add.w     r8, r7, #8
0x00140F4C: mov.w     r3, #-1
0x00140F50: mov       r0, r4
0x00140F52: str       r3, [r8, #-0x4]!
0x00140F56: blx       #0x11539c
0x00140F5A: mov       sb, r0
0x00140F5C: mov       r0, r6
0x00140F5E: blx       #0x11539c
0x00140F62: mov       r1, sb
0x00140F64: mov       r2, r0
0x00140F66: mov       r0, r8
0x00140F68: blx       #0x11a344
0x00140F6C: cmp       r0, #0
0x00140F6E: beq       #0x140eac
0x00140F70: b         #0x140f20
0x00140F72: movs      r0, #3
0x00140F74: b         #0x140ede
0x00140F76: nop       
0x00140F78: str       r0, [r1, #0x4c]
0x00140F7A: movs      r3, r1
0x00140F7C: str       r4, [r4, #0x44]
0x00140F7E: movs      r3, r1
```

#### `_ZN12SCALARDAEMON22SDComEventGroupElementC1EPNS_15SDComEventGroupEPKcRKNS_10SDComEvent17InstanceParameterE` @ 0x1445d8 (56 bytes)

```asm
0x001445D8: push.w    {r4, r5, r6, r7, r8, lr}
0x001445DC: mov       r6, r1
0x001445DE: add       r7, sp, #0
0x001445E0: mov       r1, r3
0x001445E2: ldr       r5, [pc, #0x24]
0x001445E4: mov       r4, r0
0x001445E6: mov       r8, r2
0x001445E8: blx       #0x1213a0
0x001445EC: ldr       r3, [pc, #0x1c]
0x001445EE: add       r5, pc
0x001445F0: mov       r0, r4
0x001445F2: ldr       r3, [r5, r3]
0x001445F4: str       r6, [r4, #0x4c]
0x001445F6: add.w     r2, r3, #8
0x001445FA: str.w     r8, [r4, #0x50]
0x001445FE: adds      r3, #0x24
0x00144600: str       r2, [r4]
0x00144602: str       r3, [r4, #4]
0x00144604: pop.w     {r4, r5, r6, r7, r8, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event` @ 0x1236ae (146 bytes)

```asm
0x001236AE: push.w    {r4, r5, r6, r7, r8, lr}
0x001236B2: sub       sp, #8
0x001236B4: mov       r5, r0
0x001236B6: add       r7, sp, #0
0x001236B8: mov       r0, r1
0x001236BA: mov       r4, r1
0x001236BC: blx       #0x1189d8
0x001236C0: mov       r8, r0
0x001236C2: mov       r0, r4
0x001236C4: blx       #0x118560
0x001236C8: movs      r1, #0x19
0x001236CA: mov       r4, r0
0x001236CC: blx       #0x12126c
0x001236D0: cbz       r0, #0x123716
0x001236D2: blx       #0x1170b8
0x001236D6: mov       r6, r0
0x001236D8: adds      r0, r7, #4
0x001236DA: blx       #0x11a4ac
0x001236DE: mov       r0, r6
0x001236E0: blx       #0x11a4d4
0x001236E4: str       r0, [r7, #4]
0x001236E6: b         #0x123702
0x001236E8: adds      r0, r7, #4
0x001236EA: blx       #0x11c174
0x001236EE: mov       r1, r8
0x001236F0: mov       r3, r0
0x001236F2: mov       r0, r5
0x001236F4: ldr       r2, [r3]
0x001236F6: mov       r3, r4
0x001236F8: blx       #0x115608
0x001236FC: adds      r0, r7, #4
0x001236FE: blx       #0x11ec10
0x00123702: mov       r0, r6
0x00123704: blx       #0x11bf50
0x00123708: mov       r1, r7
0x0012370A: str       r0, [r7]
0x0012370C: adds      r0, r7, #4
0x0012370E: blx       #0x11b144
0x00123712: cmp       r0, #0
0x00123714: bne       #0x1236e8
0x00123716: mov       r0, r4
0x00123718: movs      r1, #0x1d
0x0012371A: blx       #0x11e9d0
0x0012371E: cbz       r0, #0x123728
0x00123720: blx       #0x11fb4c
0x00123724: mov       r2, r0
0x00123726: b         #0x12372c
0x00123728: mov.w     r2, #-1
0x0012372C: mov       r0, r5
0x0012372E: mov       r1, r8
0x00123730: mov       r3, r4
0x00123732: blx       #0x115608
0x00123736: add.w     r7, r7, #8
0x0012373A: mov       sp, r7
0x0012373C: pop.w     {r4, r5, r6, r7, r8, pc}
```

#### `_ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0x125130 (242 bytes)

```asm
0x00125130: push      {r4, r5, r6, r7, lr}
0x00125132: sub       sp, #0x44
0x00125134: add       r7, sp, #0
0x00125136: mov       r5, r0
0x00125138: str       r2, [r7]
0x0012513A: add.w     r4, r5, #0x18
0x0012513E: str       r1, [r7, #4]
0x00125140: blx       #0x11c368
0x00125144: add.w     r0, r7, #0x3c
0x00125148: blx       #0x11d794
0x0012514C: adds      r1, r7, #4
0x0012514E: mov       r0, r4
0x00125150: blx       #0x11f714
0x00125154: str       r0, [r7, #0x3c]
0x00125156: mov       r0, r4
0x00125158: blx       #0x11b030
0x0012515C: add.w     r1, r7, #0x40
0x00125160: str       r0, [r1, #-0x8]!
0x00125164: add.w     r0, r7, #0x3c
0x00125168: blx       #0x11f6c0
0x0012516C: cbz       r0, #0x1251d8
0x0012516E: add.w     r0, r7, #0x30
0x00125172: blx       #0x118208
0x00125176: add.w     r0, r7, #0x30
0x0012517A: mov       r1, r7
0x0012517C: blx       #0x118b94
0x00125180: add.w     r0, r7, #0x28
0x00125184: add.w     r1, r7, #0x30
0x00125188: ldr       r6, [r7, #4]
0x0012518A: blx       #0x11e394
0x0012518E: add.w     r0, r7, #0x14
0x00125192: mov       r1, r6
0x00125194: add.w     r2, r7, #0x28
0x00125198: blx       #0x116794
0x0012519C: add.w     r0, r7, #8
0x001251A0: add.w     r1, r7, #0x14
0x001251A4: blx       #0x1180ac
0x001251A8: add.w     r0, r7, #0x20
0x001251AC: mov       r1, r4
0x001251AE: add.w     r2, r7, #8
0x001251B2: blx       #0x1170dc
0x001251B6: add.w     r0, r7, #8
0x001251BA: blx       #0x11ed00
0x001251BE: add.w     r0, r7, #0x14
0x001251C2: blx       #0x116734
0x001251C6: add.w     r0, r7, #0x28
0x001251CA: blx       #0x116fb8
0x001251CE: add.w     r0, r7, #0x30
0x001251D2: blx       #0x116fb8
0x001251D6: b         #0x1251e8
0x001251D8: add.w     r0, r7, #0x3c
0x001251DC: blx       #0x11e2cc
0x001251E0: mov       r1, r7
0x001251E2: adds      r0, #4
0x001251E4: blx       #0x118b94
0x001251E8: mov       r0, r5
0x001251EA: blx       #0x120ccc
0x001251EE: movs      r0, #0
0x001251F0: add.w     r7, r7, #0x44
0x001251F4: mov       sp, r7
0x001251F6: pop       {r4, r5, r6, r7, pc}
0x001251F8: add.w     r0, r7, #8
0x001251FC: blx       #0x11ed00
0x00125200: b         #0x125202
0x00125202: add.w     r0, r7, #0x14
0x00125206: blx       #0x116734
0x0012520A: b         #0x12520c
0x0012520C: add.w     r0, r7, #0x28
0x00125210: blx       #0x116fb8
0x00125214: b         #0x125216
0x00125216: add.w     r0, r7, #0x30
0x0012521A: blx       #0x116fb8
0x0012521E: blx       #0x11bb74
```

#### `_ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` @ 0x142192 (1072 bytes)

```asm
0x00142192: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x00142196: sub       sp, #0x24
0x00142198: add       r7, sp, #0
0x0014219A: mov       r5, r0
0x0014219C: mov       r0, r2
0x0014219E: str       r2, [r7, #4]
0x001421A0: blx       #0x11b000
0x001421A4: movw      r3, #0x1301
0x001421A8: cmp       r5, r3
0x001421AA: beq       #0x1421b6
0x001421AC: movw      r3, #0x2001
0x001421B0: cmp       r5, r3
0x001421B2: bne.w     #0x142564
0x001421B6: blx       #0x121438
0x001421BA: blx       #0x11e984
0x001421BE: movw      r3, #0x1301
0x001421C2: cmp       r5, r3
0x001421C4: mov       r4, r0
0x001421C6: bne.w     #0x1423be
0x001421CA: movw      r1, #0x1401
0x001421CE: blx       #0x11d8ec
0x001421D2: movw      r1, #0x1402
0x001421D6: mov       sl, r0
0x001421D8: mov       r0, r4
0x001421DA: blx       #0x11d8ec
0x001421DE: movw      r1, #0x1403
0x001421E2: mov       r6, r0
0x001421E4: mov       r0, r4
0x001421E6: blx       #0x11d8ec
0x001421EA: movw      r1, #0x1234
0x001421EE: mov       sb, r0
0x001421F0: mov       r0, r4
0x001421F2: blx       #0x11d8ec
0x001421F6: mov       r4, r0
0x001421F8: cmp.w     sl, #0
0x001421FC: beq.w     #0x14255c
0x00142200: cmp       r6, #0
0x00142202: beq.w     #0x142560
0x00142206: cmp.w     sb, #0
0x0014220A: beq.w     #0x142568
0x0014220E: cmp       r0, #0
0x00142210: beq.w     #0x142576
0x00142214: mov       r0, sl
0x00142216: blx       #0x11ae18
0x0014221A: cmp       r0, #0
0x0014221C: beq.w     #0x142570
0x00142220: mov       r0, sb
0x00142222: blx       #0x11ae18
0x00142226: cmp       r0, #0
0x00142228: beq.w     #0x142570
0x0014222C: ldr       r3, [r6]
0x0014222E: mov       r0, r6
0x00142230: ldr       r3, [r3, #0xc]
0x00142232: blx       r3
0x00142234: ldr       r3, [r4]
0x00142236: mov       r0, r4
0x00142238: ldr       r3, [r3, #0xc]
0x0014223A: blx       r3
0x0014223C: movs      r0, #0x18
0x0014223E: blx       #0x11507c
0x00142242: movs      r2, #0
0x00142244: movs      r1, #9
0x00142246: mov       r3, r2
0x00142248: mov       r5, r0
0x0014224A: blx       #0x116c74
0x0014224E: mov       r0, sb
0x00142250: blx       #0x117488
0x00142254: mov       r8, r0
0x00142256: cbz       r0, #0x14225e
0x00142258: cmp       r0, #1
0x0014225A: bne       #0x1422ea
0x0014225C: b         #0x1422e0
0x0014225E: mov       r0, r4
0x00142260: blx       #0x11539c
0x00142264: cmp       r0, #1
0x00142266: beq       #0x14226e
0x00142268: cmp       r0, #0xb
0x0014226A: bne.w     #0x1425a6
0x0014226E: mov       r0, r6
0x00142270: blx       #0x11539c
0x00142274: mov       r1, r0
0x00142276: cmp       r0, #0
0x00142278: bne.w     #0x1425a6
0x0014227C: mov       r0, r5
0x0014227E: mov.w     r8, #1
0x00142282: blx       #0x11696c
0x00142286: b         #0x1422ee
0x00142288: mov       r0, r6
0x0014228A: mov.w     fp, #0
0x0014228E: blx       #0x117488
0x00142292: mov       r8, fp
0x00142294: mov       r3, r0
0x00142296: movs      r2, #1
0x00142298: lsl.w     r2, r2, fp
0x0014229C: tst       r2, r3
0x0014229E: beq       #0x1422b2
0x001422A0: mov       r0, r5
0x001422A2: add.w     r1, fp, #1
0x001422A6: str       r3, [r7]
0x001422A8: blx       #0x11696c
0x001422AC: ldr       r3, [r7]
0x001422AE: add.w     r8, r8, #1
0x001422B2: add.w     fp, fp, #1
0x001422B6: cmp.w     fp, #0x20
0x001422BA: bne       #0x142296
0x001422BC: mov       r0, r4
0x001422BE: blx       #0x11539c
0x001422C2: cmp       r0, #1
0x001422C4: beq       #0x1422ee
0x001422C6: cmp       r0, #0xb
0x001422C8: beq       #0x1422ee
0x001422CA: mov       r0, r6
0x001422CC: blx       #0x11539c
0x001422D0: cbnz      r0, #0x1422ee
0x001422D2: mov       r0, r5
0x001422D4: movs      r1, #1
0x001422D6: blx       #0x11696c
0x001422DA: add.w     r8, r8, #1
0x001422DE: b         #0x1422ee
0x001422E0: mov       r0, r5
0x001422E2: movs      r1, #0
0x001422E4: blx       #0x11696c
0x001422E8: b         #0x1422ee
0x001422EA: mov.w     r8, #0
0x001422EE: mov       r0, sl
0x001422F0: blx       #0x117488
0x001422F4: cmp       r0, #4
0x001422F6: bhi.w     #0x14250a
0x001422FA: tbh       [pc, r0, lsl #1]
0x001422FE: movs      r4, r4
0x00142300: movs      r5, r0
0x00142302: movs      r0, r6
0x00142304: lsls      r6, r0, #4
0x00142306: movs      r7, r1
0x00142308: movs      r0, #0x10
0x0014230A: blx       #0x11507c
0x0014230E: movs      r1, #0x12
0x00142310: movs      r2, #0
0x00142312: mov       r4, r0
0x00142314: mov       r6, r0
0x00142316: blx       #0x11dfe8
0x0014231A: b         #0x142340
0x0014231C: movs      r0, #0x10
0x0014231E: blx       #0x11507c
0x00142322: movs      r1, #0x12
0x00142324: movs      r2, #0
0x00142326: mov       r4, r0
0x00142328: mov       r6, r0
0x0014232A: blx       #0x11dfe8
0x0014232E: mov       r0, sb
0x00142330: blx       #0x117488
0x00142334: cmp       r0, #2
0x00142336: beq       #0x142340
0x00142338: cmp.w     r8, #0
0x0014233C: beq.w     #0x1425b6
0x00142340: mov       r0, r4
0x00142342: movs      r1, #1
0x00142344: b         #0x142374
0x00142346: movs      r0, #0x10
0x00142348: blx       #0x11507c
0x0014234C: movs      r1, #0x12
0x0014234E: movs      r2, #0
0x00142350: mov       r4, r0
0x00142352: mov       r6, r0
0x00142354: blx       #0x11dfe8
0x00142358: mov       r0, r4
0x0014235A: movs      r1, #0
0x0014235C: b         #0x142374
0x0014235E: movs      r0, #0x10
0x00142360: blx       #0x11507c
0x00142364: movs      r1, #0x12
0x00142366: movs      r2, #0
0x00142368: mov       r4, r0
0x0014236A: mov       r6, r0
0x0014236C: blx       #0x11dfe8
0x00142370: mov       r0, r4
0x00142372: movs      r1, #2
0x00142374: blx       #0x11c488
0x00142378: movs      r4, #1
0x0014237A: cmp       r6, #0
0x0014237C: beq.w     #0x14250a
0x00142380: movs      r0, #0x10
0x00142382: blx       #0x11507c
0x00142386: movs      r1, #0x22
0x00142388: movs      r2, #0
0x0014238A: mov       sb, r0
0x0014238C: blx       #0x11dfe8
0x00142390: mov       r1, r8
0x00142392: mov       r0, sb
0x00142394: blx       #0x11c488
0x00142398: add.w     r1, r7, #0x20
0x0014239C: ldr       r0, [r7, #4]
0x0014239E: str       r6, [r1, #-0x4]!
0x001423A2: blx       #0x120d14
0x001423A6: add.w     r1, r7, #0x20
0x001423AA: ldr       r0, [r7, #4]
0x001423AC: str       sb, [r1, #-0x8]!
0x001423B0: blx       #0x120d14
0x001423B4: add.w     r1, r7, #0x20
0x001423B8: str       r5, [r1, #-0xc]!
0x001423BC: b         #0x142554
0x001423BE: movw      r3, #0x2001
0x001423C2: cmp       r5, r3
0x001423C4: bne.w     #0x142564
0x001423C8: movw      r1, #0x1e01
0x001423CC: blx       #0x11d8ec
0x001423D0: movw      r1, #0x1e02
0x001423D4: mov       sb, r0
0x001423D6: mov       r0, r4
0x001423D8: blx       #0x11d8ec
0x001423DC: movw      r1, #0x1e03
0x001423E0: mov       r8, r0
0x001423E2: mov       r0, r4
0x001423E4: blx       #0x11d8ec
0x001423E8: mov       r4, r0
0x001423EA: cmp.w     sb, #0
0x001423EE: beq.w     #0x142568
0x001423F2: cmp.w     r8, #0
0x001423F6: beq.w     #0x14256c
0x001423FA: cmp       r0, #0
0x001423FC: beq.w     #0x142576
0x00142400: mov       r0, sb
0x00142402: blx       #0x11ae18
0x00142406: cmp       r0, #0
0x00142408: beq.w     #0x142570
0x0014240C: mov       r0, r4
0x0014240E: blx       #0x11ae18
0x00142412: cmp       r0, #0
0x00142414: beq.w     #0x142570
0x00142418: movs      r0, #0x18
0x0014241A: blx       #0x11507c
0x0014241E: movs      r2, #0
0x00142420: movs      r1, #9
0x00142422: mov       r3, r2
0x00142424: mov       r5, r0
0x00142426: blx       #0x116c74
0x0014242A: mov       r0, r4
0x0014242C: blx       #0x117488
0x00142430: mov       r6, r0
0x00142432: cbz       r0, #0x14243a
0x00142434: cmp       r0, #1
0x00142436: bne       #0x14247a
0x00142438: b         #0x142470
0x0014243A: mov       r0, r8
0x0014243C: blx       #0x11ae18
0x00142440: cbz       r0, #0x14247e
0x00142442: mov       r0, r8
0x00142444: mov       r8, r6
0x00142446: blx       #0x117488
0x0014244A: mov       sl, r0
0x0014244C: movs      r3, #1
0x0014244E: lsl.w     r3, r3, r8
0x00142452: tst.w     r3, sl
0x00142456: beq       #0x142464
0x00142458: mov       r0, r5
0x0014245A: add.w     r1, r8, #1
0x0014245E: blx       #0x11696c
0x00142462: adds      r6, #1
0x00142464: add.w     r8, r8, #1
0x00142468: cmp.w     r8, #0x20
0x0014246C: bne       #0x14244c
0x0014246E: b         #0x142480
0x00142470: mov       r0, r5
0x00142472: movs      r1, #0
0x00142474: blx       #0x11696c
0x00142478: b         #0x142480
0x0014247A: movs      r6, #0
0x0014247C: b         #0x142480
0x0014247E: mov       r6, r0
0x00142480: mov       r0, sb
0x00142482: blx       #0x117488
0x00142486: cmp       r0, #4
0x00142488: bhi       #0x14250a
0x0014248A: tbb       [pc, r0]
0x0014248E: lsls      r1, r4, #0xc
0x00142490: subs      r6, #0x2d
0x00142492: movs      r6, r1
0x00142494: movs      r0, #0x10
0x00142496: blx       #0x11507c
0x0014249A: movs      r1, #0x12
0x0014249C: movs      r2, #0
0x0014249E: mov       r4, r0
0x001424A0: mov       r8, r0
0x001424A2: blx       #0x11dfe8
0x001424A6: mov       r0, r4
0x001424A8: b         #0x1424cc
0x001424AA: movs      r0, #0x10
0x001424AC: blx       #0x11507c
0x001424B0: movs      r1, #0x12
0x001424B2: movs      r2, #0
0x001424B4: mov       sb, r0
0x001424B6: mov       r8, r0
0x001424B8: blx       #0x11dfe8
0x001424BC: mov       r0, r4
0x001424BE: blx       #0x117488
0x001424C2: cmp       r0, #2
0x001424C4: beq       #0x1424ca
0x001424C6: cmp       r6, #0
0x001424C8: beq       #0x1425bc
0x001424CA: mov       r0, sb
0x001424CC: movs      r1, #1
0x001424CE: b         #0x1424fe
0x001424D0: movs      r0, #0x10
0x001424D2: blx       #0x11507c
0x001424D6: movs      r1, #0x12
0x001424D8: movs      r2, #0
0x001424DA: mov       r4, r0
0x001424DC: mov       r8, r0
0x001424DE: blx       #0x11dfe8
0x001424E2: mov       r0, r4
0x001424E4: movs      r1, #0
0x001424E6: b         #0x1424fe
0x001424E8: movs      r0, #0x10
0x001424EA: blx       #0x11507c
0x001424EE: movs      r1, #0x12
0x001424F0: movs      r2, #0
0x001424F2: mov       r4, r0
0x001424F4: mov       r8, r0
0x001424F6: blx       #0x11dfe8
0x001424FA: mov       r0, r4
0x001424FC: movs      r1, #2
0x001424FE: blx       #0x11c488
0x00142502: movs      r4, #1
0x00142504: cmp.w     r8, #0
0x00142508: bne       #0x142518
0x0014250A: cmp       r5, #0
0x0014250C: beq       #0x142574
0x0014250E: ldr       r3, [r5]
0x00142510: mov       r0, r5
0x00142512: ldr       r3, [r3, #4]
0x00142514: blx       r3
0x00142516: b         #0x142564
0x00142518: movs      r0, #0x10
0x0014251A: blx       #0x11507c
0x0014251E: movs      r1, #0x22
0x00142520: movs      r2, #0
0x00142522: mov       sb, r0
0x00142524: blx       #0x11dfe8
0x00142528: mov       r1, r6
0x0014252A: mov       r0, sb
0x0014252C: blx       #0x11c488
0x00142530: add.w     r1, r7, #0x20
0x00142534: ldr       r0, [r7, #4]
0x00142536: str       r8, [r1, #-0x10]!
0x0014253A: blx       #0x120d14
0x0014253E: add.w     r1, r7, #0x20
0x00142542: ldr       r0, [r7, #4]
0x00142544: str       sb, [r1, #-0x14]!
0x00142548: blx       #0x120d14
0x0014254C: add.w     r1, r7, #0x20
0x00142550: str       r5, [r1, #-0x18]!
0x00142554: ldr       r0, [r7, #4]
0x00142556: blx       #0x120d14
0x0014255A: b         #0x142576
0x0014255C: mov       r4, sl
0x0014255E: b         #0x142576
0x00142560: mov       r4, r6
0x00142562: b         #0x142576
0x00142564: movs      r4, #0
0x00142566: b         #0x142576
0x00142568: mov       r4, sb
0x0014256A: b         #0x142576
0x0014256C: mov       r4, r8
0x0014256E: b         #0x142576
0x00142570: mov       r4, r0
0x00142572: b         #0x142576
0x00142574: mov       r4, r5
0x00142576: mov       r0, r4
0x00142578: add.w     r7, r7, #0x24
0x0014257C: mov       sp, r7
0x0014257E: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x00142582: b         #0x142596
0x00142584: mov       r0, r4
0x00142586: blx       #0x11ab48
0x0014258A: blx       #0x11bb74
0x0014258E: b         #0x142584
0x00142590: b         #0x142584
0x00142592: b         #0x142584
0x00142594: b         #0x1425a2
0x00142596: mov       r0, r5
0x00142598: b         #0x142586
0x0014259A: b         #0x142584
0x0014259C: b         #0x1425a2
0x0014259E: b         #0x142584
0x001425A0: b         #0x142584
0x001425A2: mov       r0, sb
0x001425A4: b         #0x142586
0x001425A6: mov       r0, r6
0x001425A8: blx       #0x11ae18
0x001425AC: cmp       r0, #0
0x001425AE: bne.w     #0x142288
0x001425B2: mov       r8, r0
0x001425B4: b         #0x1422bc
0x001425B6: mov       r0, r4
0x001425B8: movs      r1, #4
0x001425BA: b         #0x142374
0x001425BC: mov       r0, sb
0x001425BE: movs      r1, #4
0x001425C0: b         #0x1424fe
```

#### `_ZN12SCALARDAEMON15SystemModelInfoC1EPNS_11SystemModelERKNS0_17InstanceParameterE` @ 0x13ac30 (108 bytes)

```asm
0x0013AC30: push.w    {r4, r5, r6, r7, r8, lr}
0x0013AC34: add       r7, sp, #0
0x0013AC36: ldr       r6, [pc, #0x5c]
0x0013AC38: mov       r4, r0
0x0013AC3A: mov       r5, r2
0x0013AC3C: mov       r8, r1
0x0013AC3E: blx       #0x116030
0x0013AC42: ldr       r3, [pc, #0x54]
0x0013AC44: add       r6, pc
0x0013AC46: ldr       r3, [r6, r3]
0x0013AC48: movs      r6, #0
0x0013AC4A: adds      r3, #8
0x0013AC4C: stm.w     r4, {r3, r8}
0x0013AC50: ldr       r3, [r5]
0x0013AC52: add.w     r8, r4, #0x18
0x0013AC56: mov       r0, r8
0x0013AC58: str       r3, [r4, #8]
0x0013AC5A: ldr       r3, [r5, #4]
0x0013AC5C: str       r3, [r4, #0xc]
0x0013AC5E: ldrb      r3, [r5, #8]
0x0013AC60: strb      r3, [r4, #0x10]
0x0013AC62: ldr       r3, [r5, #0xc]
0x0013AC64: str       r3, [r4, #0x14]
0x0013AC66: blx       #0x11bbdc
0x0013AC6A: b         #0x13ac74
0x0013AC6C: mov       r0, r4
0x0013AC6E: blx       #0x11c67c
0x0013AC72: adds      r6, #0xc
0x0013AC74: ldr       r3, [r5, #0x10]
0x0013AC76: adds      r1, r3, r6
0x0013AC78: ldr       r3, [r3, r6]
0x0013AC7A: cmp       r3, #0
0x0013AC7C: bne       #0x13ac6c
0x0013AC7E: mov       r0, r4
0x0013AC80: pop.w     {r4, r5, r6, r7, r8, pc}
0x0013AC84: mov       r0, r8
0x0013AC86: blx       #0x116b0c
0x0013AC8A: mov       r0, r4
0x0013AC8C: blx       #0x118780
0x0013AC90: blx       #0x11bb74
0x0013AC94: strh      r0, [r4, #0xe]
0x0013AC96: movs      r2, r1
0x0013AC98: cmn       r4, r7
0x0013AC9A: movs      r0, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList` @ 0x123dbc (122 bytes)

```asm
0x00123DBC: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x00123DC0: sub       sp, #8
0x00123DC2: mov       r4, r0
0x00123DC4: add       r7, sp, #0
0x00123DC6: mov       r5, r1
0x00123DC8: mov       r8, r2
0x00123DCA: mov       r6, r3
0x00123DCC: add.w     sb, r4, #4
0x00123DD0: blx       #0x11d6f0
0x00123DD4: adds      r0, r7, #4
0x00123DD6: blx       #0x11ef90
0x00123DDA: mov       r0, sb
0x00123DDC: blx       #0x1190ec
0x00123DE0: str       r0, [r7, #4]
0x00123DE2: b         #0x123e10
0x00123DE4: adds      r0, r7, #4
0x00123DE6: blx       #0x115a54
0x00123DEA: ldr.w     sl, [r0]
0x00123DEE: mov       r0, sl
0x00123DF0: blx       #0x121078
0x00123DF4: cmp       r0, r5
0x00123DF6: bne       #0x123e0a
0x00123DF8: ldr.w     r3, [sl]
0x00123DFC: mov       r0, sl
0x00123DFE: movs      r1, #2
0x00123E00: mov       r2, r8
0x00123E02: ldr       r5, [r3, #0x10]
0x00123E04: mov       r3, r6
0x00123E06: blx       r5
0x00123E08: b         #0x123e24
0x00123E0A: adds      r0, r7, #4
0x00123E0C: blx       #0x118f48
0x00123E10: mov       r0, sb
0x00123E12: blx       #0x115420
0x00123E16: mov       r1, r7
0x00123E18: str       r0, [r7]
0x00123E1A: adds      r0, r7, #4
0x00123E1C: blx       #0x121168
0x00123E20: cmp       r0, #0
0x00123E22: bne       #0x123de4
0x00123E24: mov       r0, r4
0x00123E26: blx       #0x120460
0x00123E2A: movs      r0, #0
0x00123E2C: add.w     r7, r7, #8
0x00123E30: mov       sp, r7
0x00123E32: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher5clearEv` @ 0x123ccc (90 bytes)

```asm
0x00123CCC: push      {r4, r5, r7, lr}
0x00123CCE: sub       sp, #8
0x00123CD0: mov       r4, r0
0x00123CD2: add       r7, sp, #0
0x00123CD4: adds      r5, r4, #4
0x00123CD6: ldr       r0, [r0]
0x00123CD8: blx       #0x11ac44
0x00123CDC: mov       r0, r4
0x00123CDE: blx       #0x11d6f0
0x00123CE2: adds      r0, r7, #4
0x00123CE4: blx       #0x11ef90
0x00123CE8: mov       r0, r5
0x00123CEA: blx       #0x1190ec
0x00123CEE: str       r0, [r7, #4]
0x00123CF0: b         #0x123d04
0x00123CF2: adds      r0, r7, #4
0x00123CF4: blx       #0x115a54
0x00123CF8: ldr       r0, [r0]
0x00123CFA: blx       #0x11d51c
0x00123CFE: adds      r0, r7, #4
0x00123D00: blx       #0x118f48
0x00123D04: mov       r0, r5
0x00123D06: blx       #0x115420
0x00123D0A: mov       r1, r7
0x00123D0C: str       r0, [r7]
0x00123D0E: adds      r0, r7, #4
0x00123D10: blx       #0x121168
0x00123D14: cmp       r0, #0
0x00123D16: bne       #0x123cf2
0x00123D18: mov       r0, r4
0x00123D1A: blx       #0x120460
0x00123D1E: add.w     r7, r7, #8
0x00123D22: mov       sp, r7
0x00123D24: pop       {r4, r5, r7, pc}
```

#### `_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` @ 0x1408ac (146 bytes)

```asm
0x001408AC: push      {r4, r5, r6, r7, lr}
0x001408AE: sub       sp, #0xc
0x001408B0: mov       r4, r0
0x001408B2: mov       r0, r1
0x001408B4: add       r7, sp, #0
0x001408B6: mov       r5, r1
0x001408B8: blx       #0x11b000
0x001408BC: cmp       r4, #0
0x001408BE: beq       #0x140926
0x001408C0: mov       r0, r4
0x001408C2: blx       #0x1159d0
0x001408C6: movw      r3, #0x1234
0x001408CA: cmp       r0, r3
0x001408CC: beq       #0x1408d6
0x001408CE: adds      r3, #8
0x001408D0: cmp       r0, r3
0x001408D2: bne       #0x14092a
0x001408D4: b         #0x1408e6
0x001408D6: mov       r0, r4
0x001408D8: blx       #0x117488
0x001408DC: mov       r1, r0
0x001408DE: adds      r0, r7, #4
0x001408E0: blx       #0x11de10
0x001408E4: b         #0x1408f4
0x001408E6: mov       r0, r4
0x001408E8: blx       #0x117488
0x001408EC: mov       r1, r0
0x001408EE: adds      r0, r7, #4
0x001408F0: blx       #0x119b9c
0x001408F4: mov       r6, r0
0x001408F6: cbnz      r0, #0x14092a
0x001408F8: movs      r0, #0x10
0x001408FA: blx       #0x11507c
0x001408FE: movw      r1, #0x10f
0x00140902: mov       r2, r6
0x00140904: mov       r4, r0
0x00140906: blx       #0x11dfe8
0x0014090A: ldr       r1, [r7, #4]
0x0014090C: mov       r0, r4
0x0014090E: blx       #0x11c488
0x00140912: add.w     r1, r7, #8
0x00140916: mov       r0, r5
0x00140918: str       r4, [r1, #-0x8]!
0x0014091C: mov       r1, r7
0x0014091E: blx       #0x120d14
0x00140922: movs      r0, #1
0x00140924: b         #0x14092c
0x00140926: mov       r0, r4
0x00140928: b         #0x14092c
0x0014092A: movs      r0, #0
0x0014092C: add.w     r7, r7, #0xc
0x00140930: mov       sp, r7
0x00140932: pop       {r4, r5, r6, r7, pc}
0x00140934: mov       r0, r4
0x00140936: blx       #0x11ab48
0x0014093A: blx       #0x11bb74
```

#### `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0x1252d4 (44 bytes)

```asm
0x001252D4: push.w    {r4, r5, r6, r7, r8, lr}
0x001252D8: add       r7, sp, #0
0x001252DA: mov       r4, r0
0x001252DC: mov       r0, r1
0x001252DE: mov       r1, r2
0x001252E0: mov       r6, r3
0x001252E2: ldr       r5, [r7, #0x18]
0x001252E4: ldr.w     r8, [r7, #0x1c]
0x001252E8: blx       #0x1184ac
0x001252EC: mov       r2, r6
0x001252EE: mov       r3, r5
0x001252F0: str.w     r8, [r7, #0x18]
0x001252F4: mov       r1, r0
0x001252F6: mov       r0, r4
0x001252F8: pop.w     {r4, r5, r6, r7, r8, lr}
0x001252FC: b.w       #0x1164a4
```

#### `_ZN12SCALARDAEMON15EventDispatcher21createSDComEventGroupEv` @ 0x123ae8 (172 bytes)

```asm
0x00123AE8: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x00123AEC: sub       sp, #8
0x00123AEE: ldr       r6, [pc, #0x9c]
0x00123AF0: add       r7, sp, #0
0x00123AF2: mov       r8, r0
0x00123AF4: add       r6, pc
0x00123AF6: blx       #0x11d6f0
0x00123AFA: movs      r5, #0
0x00123AFC: b         #0x123b5c
0x00123AFE: movs      r0, #0x44
0x00123B00: blx       #0x11507c
0x00123B04: ldr.w     r1, [r5, sl]
0x00123B08: mov       r4, r0
0x00123B0A: blx       #0x117c74
0x00123B0E: add.w     r1, r7, #8
0x00123B12: add.w     r0, r8, #0xc
0x00123B16: str       r4, [r1, #-0x4]!
0x00123B1A: blx       #0x11db10
0x00123B1E: add.w     r3, sb, r5
0x00123B22: ldr       r4, [r3, #4]
0x00123B24: b         #0x123b54
0x00123B26: movs      r0, #0x54
0x00123B28: blx       #0x11507c
0x00123B2C: ldr       r1, [r7, #4]
0x00123B2E: ldr       r2, [r4]
0x00123B30: adds      r3, r4, #4
0x00123B32: mov       sb, r0
0x00123B34: blx       #0x115efc
0x00123B38: ldr       r0, [r7, #4]
0x00123B3A: mov       r1, sb
0x00123B3C: blx       #0x11bad4
0x00123B40: add.w     r1, r7, #8
0x00123B44: add.w     r0, r8, #4
0x00123B48: adds      r4, #0x20
0x00123B4A: str       sb, [r1, #-0x8]!
0x00123B4E: mov       r1, r7
0x00123B50: blx       #0x11f300
0x00123B54: ldr       r3, [r4, #4]
0x00123B56: cmp       r3, #0
0x00123B58: bne       #0x123b26
0x00123B5A: adds      r5, #8
0x00123B5C: ldr       r3, [pc, #0x30]
0x00123B5E: ldr.w     sl, [r6, r3]
0x00123B62: mov       sb, sl
0x00123B64: ldr.w     r4, [r5, sl]
0x00123B68: cmp       r4, #0
0x00123B6A: bne       #0x123afe
0x00123B6C: mov       r0, r8
0x00123B6E: blx       #0x120460
0x00123B72: mov       r0, r4
0x00123B74: add.w     r7, r7, #8
0x00123B78: mov       sp, r7
0x00123B7A: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x00123B7E: mov       r0, r4
0x00123B80: b         #0x123b84
0x00123B82: mov       r0, sb
0x00123B84: blx       #0x11ab48
0x00123B88: blx       #0x11bb74
```

#### `_ZN12SCALARDAEMON26CameraEventFocusModeInitCbEv` @ 0x13d318 (20 bytes)

```asm
0x0013D318: ldr       r3, [pc, #0xc]
0x0013D31A: mov.w     r2, #-1
0x0013D31E: push      {r7, lr}
0x0013D320: add       r3, pc
0x0013D322: add       r7, sp, #0
0x0013D324: str       r2, [r3]
0x0013D326: pop       {r7, pc}
0x0013D328: adr       r0, #0x160
0x0013D32A: movs      r3, r1
```

#### `_ZN12SCALARDAEMON11SystemModelC2ERKNS0_17InstanceParameterE` @ 0x13b7d0 (100 bytes)

```asm
0x0013B7D0: push.w    {r4, r5, r6, r7, r8, lr}
0x0013B7D4: add       r7, sp, #0
0x0013B7D6: ldr       r6, [pc, #0x54]
0x0013B7D8: mov       r5, r0
0x0013B7DA: mov       r4, r1
0x0013B7DC: blx       #0x116030
0x0013B7E0: ldr       r3, [pc, #0x4c]
0x0013B7E2: add       r6, pc
0x0013B7E4: add.w     r8, r5, #0x10
0x0013B7E8: mov       r0, r8
0x0013B7EA: ldr       r3, [r6, r3]
0x0013B7EC: movs      r6, #0
0x0013B7EE: adds      r3, #8
0x0013B7F0: str       r3, [r5]
0x0013B7F2: ldr       r3, [r4]
0x0013B7F4: str       r3, [r5, #4]
0x0013B7F6: ldr       r3, [r4, #4]
0x0013B7F8: str       r3, [r5, #8]
0x0013B7FA: ldr       r3, [r4, #8]
0x0013B7FC: str       r3, [r5, #0xc]
0x0013B7FE: blx       #0x115624
0x0013B802: b         #0x13b80c
0x0013B804: mov       r0, r5
0x0013B806: blx       #0x117bb4
0x0013B80A: adds      r6, #4
0x0013B80C: ldr       r3, [r4, #0xc]
0x0013B80E: ldr       r1, [r3, r6]
0x0013B810: cmp.w     r1, #-1
0x0013B814: bne       #0x13b804
0x0013B816: mov       r0, r5
0x0013B818: pop.w     {r4, r5, r6, r7, r8, pc}
0x0013B81C: mov       r0, r8
0x0013B81E: blx       #0x11d378
0x0013B822: mov       r0, r5
0x0013B824: blx       #0x118780
0x0013B828: blx       #0x11bb74
0x0013B82C: strb      r2, [r0, #0x19]
0x0013B82E: movs      r2, r1
0x0013B830: add       r0, r1
0x0013B832: movs      r0, r0
```

#### `_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv` @ 0x13af86 (104 bytes)

```asm
0x0013AF86: push      {r4, r5, r7, lr}
0x0013AF88: sub       sp, #0x10
0x0013AF8A: add       r7, sp, #8
0x0013AF8C: mov       r4, r0
0x0013AF8E: blx       #0x11d624
0x0013AF92: mov       r5, r0
0x0013AF94: blx       #0x121438
0x0013AF98: blx       #0x11e738
0x0013AF9C: blx       #0x11f36c
0x0013AFA0: cbz       r0, #0x13afae
0x0013AFA2: str       r4, [sp]
0x0013AFA4: mov       r1, r5
0x0013AFA6: ldr       r2, [r4, #8]
0x0013AFA8: ldr       r3, [r4, #0xc]
0x0013AFAA: blx       #0x11ca64
0x0013AFAE: adds      r0, r7, #4
0x0013AFB0: adds      r4, #0x10
0x0013AFB2: blx       #0x11ca28
0x0013AFB6: mov       r0, r4
0x0013AFB8: blx       #0x115dac
0x0013AFBC: str       r0, [r7, #4]
0x0013AFBE: b         #0x13afd2
0x0013AFC0: adds      r0, r7, #4
0x0013AFC2: blx       #0x11fa98
0x0013AFC6: ldr       r0, [r0, #4]
0x0013AFC8: blx       #0x1178a4
0x0013AFCC: adds      r0, r7, #4
0x0013AFCE: blx       #0x11bda4
0x0013AFD2: mov       r0, r4
0x0013AFD4: blx       #0x11b96c
0x0013AFD8: mov       r1, r7
0x0013AFDA: str       r0, [r7]
0x0013AFDC: adds      r0, r7, #4
0x0013AFDE: blx       #0x11d184
0x0013AFE2: cmp       r0, #0
0x0013AFE4: bne       #0x13afc0
0x0013AFE6: add.w     r7, r7, #8
0x0013AFEA: mov       sp, r7
0x0013AFEC: pop       {r4, r5, r7, pc}
```

#### `_ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0x124b32 (192 bytes)

```asm
0x00124B32: push.w    {r4, r5, r6, r7, r8, lr}
0x00124B36: sub       sp, #0x18
0x00124B38: add       r7, sp, #0
0x00124B3A: mov       r4, r0
0x00124B3C: mov       r8, r2
0x00124B3E: str       r1, [r7, #4]
0x00124B40: add.w     r6, r4, #0x18
0x00124B44: blx       #0x11c368
0x00124B48: add.w     r0, r7, #0x14
0x00124B4C: blx       #0x11d794
0x00124B50: adds      r1, r7, #4
0x00124B52: mov       r0, r6
0x00124B54: blx       #0x11f714
0x00124B58: str       r0, [r7, #0x14]
0x00124B5A: mov       r0, r6
0x00124B5C: blx       #0x11b030
0x00124B60: add.w     r1, r7, #0x18
0x00124B64: str       r0, [r1, #-0x8]!
0x00124B68: add.w     r0, r7, #0x14
0x00124B6C: blx       #0x11f6c0
0x00124B70: cmp       r0, #0
0x00124B72: bne       #0x124be0
0x00124B74: add.w     r0, r7, #0x14
0x00124B78: blx       #0x11e2cc
0x00124B7C: adds      r5, r0, #4
0x00124B7E: add.w     r0, r7, #0xc
0x00124B82: blx       #0x1160e0
0x00124B86: mov       r0, r5
0x00124B88: blx       #0x115ee4
0x00124B8C: str       r0, [r7, #0xc]
0x00124B8E: b         #0x124bc8
0x00124B90: add.w     r0, r7, #0xc
0x00124B94: blx       #0x11fc00
0x00124B98: ldr       r3, [r0]
0x00124B9A: cmp       r3, r8
0x00124B9C: bne       #0x124bc0
0x00124B9E: mov       r0, r5
0x00124BA0: ldr       r1, [r7, #0xc]
0x00124BA2: blx       #0x1197d0
0x00124BA6: mov       r0, r5
0x00124BA8: blx       #0x11e1a8
0x00124BAC: cbz       r0, #0x124bb6
0x00124BAE: mov       r0, r6
0x00124BB0: ldr       r1, [r7, #0x14]
0x00124BB2: blx       #0x11c9a0
0x00124BB6: mov       r0, r4
0x00124BB8: blx       #0x120ccc
0x00124BBC: movs      r0, #0
0x00124BBE: b         #0x124be8
0x00124BC0: add.w     r0, r7, #0xc
0x00124BC4: blx       #0x119b2c
0x00124BC8: mov       r0, r5
0x00124BCA: blx       #0x115ac0
0x00124BCE: add.w     r1, r7, #8
0x00124BD2: str       r0, [r7, #8]
0x00124BD4: add.w     r0, r7, #0xc
0x00124BD8: blx       #0x11c35c
0x00124BDC: cmp       r0, #0
0x00124BDE: bne       #0x124b90
0x00124BE0: mov       r0, r4
0x00124BE2: blx       #0x120ccc
0x00124BE6: movs      r0, #2
0x00124BE8: add.w     r7, r7, #0x18
0x00124BEC: mov       sp, r7
0x00124BEE: pop.w     {r4, r5, r6, r7, r8, pc}
```

#### `_ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` @ 0x140d18 (304 bytes)

```asm
0x00140D18: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x00140D1C: sub       sp, #0xc
0x00140D1E: add       r7, sp, #0
0x00140D20: mov       r6, r0
0x00140D22: mov       r0, r2
0x00140D24: mov       r5, r2
0x00140D26: mov.w     r4, #-1
0x00140D2A: str       r4, [r7, #4]
0x00140D2C: blx       #0x11b000
0x00140D30: movw      r3, #0x1203
0x00140D34: cmp       r6, r3
0x00140D36: bne       #0x140e0c
0x00140D38: blx       #0x121438
0x00140D3C: blx       #0x11e984
0x00140D40: movw      r1, #0x1213
0x00140D44: mov       sb, r0
0x00140D46: blx       #0x11d8ec
0x00140D4A: mov       r6, r0
0x00140D4C: cmp       r0, #0
0x00140D4E: beq       #0x140e06
0x00140D50: blx       #0x11ae18
0x00140D54: cmp       r0, #0
0x00140D56: beq       #0x140e0e
0x00140D58: mov       r0, r6
0x00140D5A: blx       #0x11539c
0x00140D5E: cmp       r0, #0
0x00140D60: beq       #0x140e0e
0x00140D62: b         #0x140e22
0x00140D64: ldr       r3, [pc, #0xd0]
0x00140D66: add       r3, pc
0x00140D68: b         #0x140d94
0x00140D6A: mov       r0, sb
0x00140D6C: movw      r1, #0x1215
0x00140D70: blx       #0x11d8ec
0x00140D74: mov       r8, r0
0x00140D76: cmp       r0, #0
0x00140D78: beq       #0x140e08
0x00140D7A: blx       #0x11ae18
0x00140D7E: cmp       r0, #0
0x00140D80: beq       #0x140e0e
0x00140D82: mov       r0, r8
0x00140D84: blx       #0x11539c
0x00140D88: mov       r1, r0
0x00140D8A: cmp       r0, #0
0x00140D8C: beq       #0x140e0a
0x00140D8E: b         #0x140e28
0x00140D90: ldr       r3, [pc, #0xa8]
0x00140D92: add       r3, pc
0x00140D94: str       r4, [r3]
0x00140D96: b         #0x140e0c
0x00140D98: ldr       r3, [pc, #0xa4]
0x00140D9A: ldr       r2, [r7, #4]
0x00140D9C: add       r3, pc
0x00140D9E: ldr       r3, [r3]
0x00140DA0: cmp       r2, r3
0x00140DA2: beq       #0x140e0c
0x00140DA4: blx       #0x121438
0x00140DA8: movs      r1, #3
0x00140DAA: blx       #0x11ea68
0x00140DAE: cmp.w     r0, #-1
0x00140DB2: beq       #0x140dd0
0x00140DB4: mov       r0, r6
0x00140DB6: blx       #0x11539c
0x00140DBA: cmp       r0, #1
0x00140DBC: beq       #0x140dc8
0x00140DBE: mov       r0, r8
0x00140DC0: blx       #0x11539c
0x00140DC4: cmp       r0, #6
0x00140DC6: bne       #0x140e34
0x00140DC8: movs      r0, #2
0x00140DCA: blx       #0x11cd50
0x00140DCE: cbnz      r0, #0x140e0c
0x00140DD0: movs      r0, #0x10
0x00140DD2: blx       #0x11507c
0x00140DD6: movw      r1, #0x14f
0x00140DDA: movs      r2, #0
0x00140DDC: mov       r4, r0
0x00140DDE: blx       #0x11dfe8
0x00140DE2: ldr       r1, [r7, #4]
0x00140DE4: mov       r0, r4
0x00140DE6: blx       #0x11c488
0x00140DEA: add.w     r1, r7, #8
0x00140DEE: mov       r0, r5
0x00140DF0: str       r4, [r1, #-0x8]!
0x00140DF4: mov       r1, r7
0x00140DF6: blx       #0x120d14
0x00140DFA: ldr       r3, [pc, #0x48]
0x00140DFC: ldr       r2, [r7, #4]
0x00140DFE: movs      r0, #1
0x00140E00: add       r3, pc
0x00140E02: str       r2, [r3]
0x00140E04: b         #0x140e0e
0x00140E06: b         #0x140e0e
0x00140E08: b         #0x140e0e
0x00140E0A: b         #0x140e0e
0x00140E0C: movs      r0, #0
0x00140E0E: add.w     r7, r7, #0xc
0x00140E12: mov       sp, r7
0x00140E14: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x00140E18: mov       r0, r4
0x00140E1A: blx       #0x11ab48
0x00140E1E: blx       #0x11bb74
0x00140E22: cmp       r0, #2
0x00140E24: bne       #0x140d64
0x00140E26: b         #0x140d6a
0x00140E28: adds      r0, r7, #4
0x00140E2A: blx       #0x117ff0
0x00140E2E: cmp       r0, #0
0x00140E30: beq       #0x140d98
0x00140E32: b         #0x140d90
0x00140E34: movs      r0, #3
0x00140E36: b         #0x140dca
0x00140E38: ldr       r6, [r6, #0x28]
0x00140E3A: movs      r3, r1
0x00140E3C: ldr       r2, [r1, #0x28]
0x00140E3E: movs      r3, r1
0x00140E40: ldr       r0, [r0, #0x28]
0x00140E42: movs      r3, r1
0x00140E44: ldr       r4, [r3, #0x20]
0x00140E46: movs      r3, r1
```

#### `_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv` @ 0x139ec6 (72 bytes)

```asm
0x00139EC6: push      {r4, r5, r6, r7, lr}
0x00139EC8: sub       sp, #0xc
0x00139ECA: mov       r4, r0
0x00139ECC: add       r7, sp, #8
0x00139ECE: ldr       r0, [r0, #4]
0x00139ED0: blx       #0x11d624
0x00139ED4: mov       r6, r0
0x00139ED6: blx       #0x121438
0x00139EDA: blx       #0x11e738
0x00139EDE: cbz       r0, #0x139f04
0x00139EE0: blx       #0x11f36c
0x00139EE4: mov       r5, r0
0x00139EE6: cbz       r0, #0x139f04
0x00139EE8: ldr       r0, [r4, #4]
0x00139EEA: blx       #0x11d0d4
0x00139EEE: ldr       r3, [r4, #0x14]
0x00139EF0: mov       r1, r6
0x00139EF2: stm.w     sp, {r3, r4}
0x00139EF6: ldr       r3, [r4, #8]
0x00139EF8: mov       r2, r0
0x00139EFA: mov       r0, r5
0x00139EFC: blx       #0x11df6c
0x00139F00: movs      r0, #0
0x00139F02: b         #0x139f06
0x00139F04: movs      r0, #1
0x00139F06: add.w     r7, r7, #4
0x00139F0A: mov       sp, r7
0x00139F0C: pop       {r4, r5, r6, r7, pc}
```

#### `_ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv` @ 0x1396f4 (152 bytes)

```asm
0x001396F4: push      {r4, r5, r7, lr}
0x001396F6: sub       sp, #0x10
0x001396F8: add       r7, sp, #8
0x001396FA: mov       r5, r0
0x001396FC: blx       #0x121438
0x00139700: blx       #0x11e738
0x00139704: cbz       r0, #0x139740
0x00139706: blx       #0x11f36c
0x0013970A: mov       r4, r0
0x0013970C: cbz       r0, #0x139740
0x0013970E: ldr       r1, [pc, #0x70]
0x00139710: movs      r2, #0x10
0x00139712: movs      r3, #0
0x00139714: blx       #0x11b518
0x00139718: ldr       r1, [pc, #0x68]
0x0013971A: movs      r2, #0x11
0x0013971C: movs      r3, #0
0x0013971E: mov       r0, r4
0x00139720: blx       #0x11b518
0x00139724: ldr       r1, [pc, #0x60]
0x00139726: movs      r2, #0x1e
0x00139728: movs      r3, #0
0x0013972A: mov       r0, r4
0x0013972C: blx       #0x11b518
0x00139730: movs      r3, #0
0x00139732: mov       r0, r4
0x00139734: str       r3, [sp]
0x00139736: ldr       r1, [pc, #0x50]
0x00139738: movs      r2, #1
0x0013973A: adds      r3, #0x1f
0x0013973C: blx       #0x1164a8
0x00139740: adds      r0, r7, #4
0x00139742: blx       #0x11b404
0x00139746: mov       r0, r5
0x00139748: blx       #0x11983c
0x0013974C: str       r0, [r7, #4]
0x0013974E: b         #0x139762
0x00139750: adds      r0, r7, #4
0x00139752: blx       #0x119244
0x00139756: ldr       r0, [r0, #4]
0x00139758: blx       #0x11e920
0x0013975C: adds      r0, r7, #4
0x0013975E: blx       #0x120f1c
0x00139762: mov       r0, r5
0x00139764: blx       #0x117714
0x00139768: mov       r1, r7
0x0013976A: str       r0, [r7]
0x0013976C: adds      r0, r7, #4
0x0013976E: blx       #0x11fd90
0x00139772: cmp       r0, #0
0x00139774: bne       #0x139750
0x00139776: add.w     r7, r7, #8
0x0013977A: mov       sp, r7
0x0013977C: pop       {r4, r5, r7, pc}
0x0013977E: nop       
0x00139780: movs      r0, #7
0x00139782: asrs      r1, r0, #4
0x00139784: ands      r3, r1
0x00139786: asrs      r0, r0, #4
0x00139788: ands      r1, r0
0x0013978A: asrs      r1, r0, #4
```

#### `_ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` @ 0x1433c8 (252 bytes)

```asm
0x001433C8: push      {r4, r5, r6, r7, lr}
0x001433CA: sub       sp, #0xc
0x001433CC: mov       r4, r0
0x001433CE: mov       r0, r1
0x001433D0: add       r7, sp, #0
0x001433D2: mov       r6, r1
0x001433D4: blx       #0x11b000
0x001433D8: cmp       r4, #0
0x001433DA: beq       #0x1434aa
0x001433DC: mov       r0, r4
0x001433DE: blx       #0x1159d0
0x001433E2: movw      r3, #0x1401
0x001433E6: cmp       r0, r3
0x001433E8: beq       #0x1433f4
0x001433EA: movw      r3, #0x1e01
0x001433EE: cmp       r0, r3
0x001433F0: bne       #0x1434a8
0x001433F2: b         #0x14344c
0x001433F4: mov       r0, r4
0x001433F6: blx       #0x117488
0x001433FA: cmp       r0, #4
0x001433FC: bhi       #0x1434a8
0x001433FE: tbb       [pc, r0]
0x00143402: lsls      r7, r1, #0xc
0x00143404: strh      r7, [r1, r4]
0x00143406: movs      r3, r0
0x00143408: movs      r0, #0x10
0x0014340A: blx       #0x11507c
0x0014340E: movs      r1, #1
0x00143410: movs      r2, #0
0x00143412: mov       r4, r0
0x00143414: mov       r5, r0
0x00143416: blx       #0x11dfe8
0x0014341A: mov       r0, r4
0x0014341C: movs      r1, #0
0x0014341E: b         #0x143436
0x00143420: movs      r0, #0x10
0x00143422: blx       #0x11507c
0x00143426: movs      r1, #1
0x00143428: movs      r2, #0
0x0014342A: mov       r4, r0
0x0014342C: mov       r5, r0
0x0014342E: blx       #0x11dfe8
0x00143432: mov       r0, r4
0x00143434: movs      r1, #1
0x00143436: blx       #0x11c488
0x0014343A: movs      r4, #1
0x0014343C: cmp       r5, #0
0x0014343E: beq       #0x1434aa
0x00143440: add.w     r1, r7, #8
0x00143444: mov       r0, r6
0x00143446: str       r5, [r1, #-0x4]!
0x0014344A: b         #0x1434a2
0x0014344C: mov       r0, r4
0x0014344E: blx       #0x117488
0x00143452: cmp       r0, #4
0x00143454: bhi       #0x1434a8
0x00143456: tbb       [pc, r0]
0x0014345A: lsls      r7, r1, #0xc
0x0014345C: movs      r7, #0xf
0x0014345E: movs      r3, r0
0x00143460: movs      r0, #0x10
0x00143462: blx       #0x11507c
0x00143466: movs      r1, #1
0x00143468: movs      r2, #0
0x0014346A: mov       r4, r0
0x0014346C: mov       r5, r0
0x0014346E: blx       #0x11dfe8
0x00143472: mov       r0, r4
0x00143474: movs      r1, #0
0x00143476: b         #0x14348e
0x00143478: movs      r0, #0x10
0x0014347A: blx       #0x11507c
0x0014347E: movs      r1, #1
0x00143480: movs      r2, #0
0x00143482: mov       r4, r0
0x00143484: mov       r5, r0
0x00143486: blx       #0x11dfe8
0x0014348A: mov       r0, r4
0x0014348C: movs      r1, #1
0x0014348E: blx       #0x11c488
0x00143492: movs      r4, #1
0x00143494: cbz       r5, #0x1434aa
0x00143496: add.w     r1, r7, #8
0x0014349A: mov       r0, r6
0x0014349C: str       r5, [r1, #-0x8]!
0x001434A0: mov       r1, r7
0x001434A2: blx       #0x120d14
0x001434A6: b         #0x1434aa
0x001434A8: movs      r4, #0
0x001434AA: mov       r0, r4
0x001434AC: add.w     r7, r7, #0xc
0x001434B0: mov       sp, r7
0x001434B2: pop       {r4, r5, r6, r7, pc}
0x001434B4: b         #0x1434b6
0x001434B6: mov       r0, r4
0x001434B8: blx       #0x11ab48
0x001434BC: blx       #0x11bb74
0x001434C0: b         #0x1434b6
0x001434C2: b         #0x1434b6
```

#### `_ZN12SCALARDAEMON15EventDispatcher4lockEv` @ 0x123a68 (14 bytes)

```asm
0x00123A68: push      {r7, lr}
0x00123A6A: adds      r0, #0x14
0x00123A6C: add       r7, sp, #0
0x00123A6E: pop.w     {r7, lr}
0x00123A72: b.w       #0x115104
```

#### `_ZN12SCALARDAEMON38CommandProcessorCameraSetFileEventMode14AsyncProcessor13registerEventEb` @ 0x15acd0 (72 bytes)

```asm
0x0015ACD0: push.w    {r4, r5, r6, r7, r8, lr}
0x0015ACD4: add       r7, sp, #0
0x0015ACD6: mov       r6, r1
0x0015ACD8: mov       r4, r0
0x0015ACDA: blx       #0x121438
0x0015ACDE: blx       #0x11e738
0x0015ACE2: mov       r5, r0
0x0015ACE4: cmp       r0, #0
0x0015ACE6: beq       #0x15ad12
0x0015ACE8: ldr       r0, [r4, #4]
0x0015ACEA: blx       #0x115d64
0x0015ACEE: blx       #0x11cb84
0x0015ACF2: mov       r1, r0
0x0015ACF4: cbz       r6, #0x15ad04
0x0015ACF6: mov       r0, r5
0x0015ACF8: movw      r2, #0x2004
0x0015ACFC: pop.w     {r4, r5, r6, r7, r8, lr}
0x0015AD00: b.w       #0x11a52c
0x0015AD04: mov       r0, r5
0x0015AD06: movw      r2, #0x2004
0x0015AD0A: pop.w     {r4, r5, r6, r7, r8, lr}
0x0015AD0E: b.w       #0x11623c
0x0015AD12: movs      r0, #1
0x0015AD14: pop.w     {r4, r5, r6, r7, r8, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher20releaseEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE` @ 0x123f4e (118 bytes)

```asm
0x00123F4E: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x00123F52: sub       sp, #0xc
0x00123F54: mov       r4, r0
0x00123F56: add       r7, sp, #0
0x00123F58: mov       r5, r1
0x00123F5A: mov       r8, r2
0x00123F5C: adds      r6, r4, #4
0x00123F5E: blx       #0x11d6f0
0x00123F62: adds      r0, r7, #4
0x00123F64: blx       #0x11ef90
0x00123F68: mov       r0, r6
0x00123F6A: blx       #0x1190ec
0x00123F6E: str       r0, [r7, #4]
0x00123F70: b         #0x123f9e
0x00123F72: adds      r0, r7, #4
0x00123F74: blx       #0x115a54
0x00123F78: ldr.w     sb, [r0]
0x00123F7C: mov       r0, sb
0x00123F7E: blx       #0x121078
0x00123F82: cmp       r0, r8
0x00123F84: bne       #0x123f98
0x00123F86: mov       r0, sb
0x00123F88: mov       r1, r5
0x00123F8A: blx       #0x11f500
0x00123F8E: mov       r0, r4
0x00123F90: blx       #0x120460
0x00123F94: movs      r0, #0
0x00123F96: b         #0x123fba
0x00123F98: adds      r0, r7, #4
0x00123F9A: blx       #0x118f48
0x00123F9E: mov       r0, r6
0x00123FA0: blx       #0x115420
0x00123FA4: mov       r1, r7
0x00123FA6: str       r0, [r7]
0x00123FA8: adds      r0, r7, #4
0x00123FAA: blx       #0x121168
0x00123FAE: cmp       r0, #0
0x00123FB0: bne       #0x123f72
0x00123FB2: mov       r0, r4
0x00123FB4: blx       #0x120460
0x00123FB8: movs      r0, #2
0x00123FBA: add.w     r7, r7, #0xc
0x00123FBE: mov       sp, r7
0x00123FC0: pop.w     {r4, r5, r6, r7, r8, sb, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv` @ 0x123b94 (112 bytes)

```asm
0x00123B94: push      {r4, r5, r7, lr}
0x00123B96: sub       sp, #0x10
0x00123B98: mov       r5, r0
0x00123B9A: add       r7, sp, #0
0x00123B9C: blx       #0x11b88c
0x00123BA0: mov       r0, r5
0x00123BA2: blx       #0x11d6f0
0x00123BA6: add.w     r0, r7, #0xc
0x00123BAA: blx       #0x11ef90
0x00123BAE: b         #0x123bd6
0x00123BB0: mov       r0, r4
0x00123BB2: blx       #0x1190ec
0x00123BB6: add.w     r3, r7, #0x10
0x00123BBA: str       r0, [r3, #-0x4]!
0x00123BBE: mov       r0, r3
0x00123BC0: blx       #0x115a54
0x00123BC4: ldr       r0, [r0]
0x00123BC6: cbz       r0, #0x123bce
0x00123BC8: ldr       r3, [r0]
0x00123BCA: ldr       r3, [r3, #4]
0x00123BCC: blx       r3
0x00123BCE: mov       r0, r4
0x00123BD0: ldr       r1, [r7, #0xc]
0x00123BD2: blx       #0x115718
0x00123BD6: adds      r4, r5, #4
0x00123BD8: mov       r0, r4
0x00123BDA: blx       #0x1190ec
0x00123BDE: str       r0, [r7, #8]
0x00123BE0: mov       r0, r4
0x00123BE2: blx       #0x115420
0x00123BE6: adds      r1, r7, #4
0x00123BE8: str       r0, [r7, #4]
0x00123BEA: add.w     r0, r7, #8
0x00123BEE: blx       #0x121168
0x00123BF2: cmp       r0, #0
0x00123BF4: bne       #0x123bb0
0x00123BF6: mov       r0, r5
0x00123BF8: blx       #0x120460
0x00123BFC: add.w     r7, r7, #0x10
0x00123C00: mov       sp, r7
0x00123C02: pop       {r4, r5, r7, pc}
```

#### `_ZN12SCALARDAEMON11SystemModelC1ERKNS0_17InstanceParameterE` @ 0x13b7d0 (100 bytes)

```asm
0x0013B7D0: push.w    {r4, r5, r6, r7, r8, lr}
0x0013B7D4: add       r7, sp, #0
0x0013B7D6: ldr       r6, [pc, #0x54]
0x0013B7D8: mov       r5, r0
0x0013B7DA: mov       r4, r1
0x0013B7DC: blx       #0x116030
0x0013B7E0: ldr       r3, [pc, #0x4c]
0x0013B7E2: add       r6, pc
0x0013B7E4: add.w     r8, r5, #0x10
0x0013B7E8: mov       r0, r8
0x0013B7EA: ldr       r3, [r6, r3]
0x0013B7EC: movs      r6, #0
0x0013B7EE: adds      r3, #8
0x0013B7F0: str       r3, [r5]
0x0013B7F2: ldr       r3, [r4]
0x0013B7F4: str       r3, [r5, #4]
0x0013B7F6: ldr       r3, [r4, #4]
0x0013B7F8: str       r3, [r5, #8]
0x0013B7FA: ldr       r3, [r4, #8]
0x0013B7FC: str       r3, [r5, #0xc]
0x0013B7FE: blx       #0x115624
0x0013B802: b         #0x13b80c
0x0013B804: mov       r0, r5
0x0013B806: blx       #0x117bb4
0x0013B80A: adds      r6, #4
0x0013B80C: ldr       r3, [r4, #0xc]
0x0013B80E: ldr       r1, [r3, r6]
0x0013B810: cmp.w     r1, #-1
0x0013B814: bne       #0x13b804
0x0013B816: mov       r0, r5
0x0013B818: pop.w     {r4, r5, r6, r7, r8, pc}
0x0013B81C: mov       r0, r8
0x0013B81E: blx       #0x11d378
0x0013B822: mov       r0, r5
0x0013B824: blx       #0x118780
0x0013B828: blx       #0x11bb74
0x0013B82C: strb      r2, [r0, #0x19]
0x0013B82E: movs      r2, r1
0x0013B830: add       r0, r1
0x0013B832: movs      r0, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcherC1Ev` @ 0x124080 (82 bytes)

```asm
0x00124080: push.w    {r4, r5, r6, r7, r8, lr}
0x00124084: mov       r4, r0
0x00124086: add.w     r8, r0, #4
0x0012408A: add       r7, sp, #0
0x0012408C: mov       r0, r8
0x0012408E: add.w     r6, r4, #0xc
0x00124092: blx       #0x11713c
0x00124096: mov       r0, r6
0x00124098: blx       #0x11e9f4
0x0012409C: add.w     r0, r4, #0x14
0x001240A0: movs      r1, #0
0x001240A2: blx       #0x115224
0x001240A6: movs      r0, #0x4c
0x001240A8: blx       #0x11507c
0x001240AC: mov       r5, r0
0x001240AE: blx       #0x11e6a8
0x001240B2: str       r5, [r4]
0x001240B4: mov       r0, r4
0x001240B6: pop.w     {r4, r5, r6, r7, r8, pc}
0x001240BA: mov       r0, r5
0x001240BC: blx       #0x11ab48
0x001240C0: b         #0x1240c2
0x001240C2: mov       r0, r6
0x001240C4: blx       #0x11c2f4
0x001240C8: mov       r0, r8
0x001240CA: blx       #0x119d8c
0x001240CE: blx       #0x11bb74
```

#### `_ZN12SCALARDAEMON15EventDispatcher20requestEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE` @ 0x123fc4 (118 bytes)

```asm
0x00123FC4: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x00123FC8: sub       sp, #0xc
0x00123FCA: mov       r4, r0
0x00123FCC: add       r7, sp, #0
0x00123FCE: mov       r5, r1
0x00123FD0: mov       r8, r2
0x00123FD2: adds      r6, r4, #4
0x00123FD4: blx       #0x11d6f0
0x00123FD8: adds      r0, r7, #4
0x00123FDA: blx       #0x11ef90
0x00123FDE: mov       r0, r6
0x00123FE0: blx       #0x1190ec
0x00123FE4: str       r0, [r7, #4]
0x00123FE6: b         #0x124014
0x00123FE8: adds      r0, r7, #4
0x00123FEA: blx       #0x115a54
0x00123FEE: ldr.w     sb, [r0]
0x00123FF2: mov       r0, sb
0x00123FF4: blx       #0x121078
0x00123FF8: cmp       r0, r8
0x00123FFA: bne       #0x12400e
0x00123FFC: mov       r0, sb
0x00123FFE: mov       r1, r5
0x00124000: blx       #0x118c20
0x00124004: mov       r0, r4
0x00124006: blx       #0x120460
0x0012400A: movs      r0, #0
0x0012400C: b         #0x124030
0x0012400E: adds      r0, r7, #4
0x00124010: blx       #0x118f48
0x00124014: mov       r0, r6
0x00124016: blx       #0x115420
0x0012401A: mov       r1, r7
0x0012401C: str       r0, [r7]
0x0012401E: adds      r0, r7, #4
0x00124020: blx       #0x121168
0x00124024: cmp       r0, #0
0x00124026: bne       #0x123fe8
0x00124028: mov       r0, r4
0x0012402A: blx       #0x120460
0x0012402E: movs      r0, #2
0x00124030: add.w     r7, r7, #0xc
0x00124034: mov       sp, r7
0x00124036: pop.w     {r4, r5, r6, r7, r8, sb, pc}
```

#### `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` @ 0x13f474 (1232 bytes)

```asm
0x0013F474: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x0013F478: sub       sp, #0x54
0x0013F47A: add       r7, sp, #0x10
0x0013F47C: mov       sb, r0
0x0013F47E: mov       r0, r1
0x0013F480: str       r1, [r7, #8]
0x0013F482: blx       #0x11b000
0x0013F486: cmp.w     sb, #0
0x0013F48A: beq.w     #0x13f8e6
0x0013F48E: blx       #0x121438
0x0013F492: blx       #0x11e984
0x0013F496: movw      r1, #0x12db
0x0013F49A: mov       r5, r0
0x0013F49C: blx       #0x11d8ec
0x0013F4A0: mov.w     r1, #0x12a0
0x0013F4A4: mov       sl, r0
0x0013F4A6: mov       r0, r5
0x0013F4A8: blx       #0x11d8ec
0x0013F4AC: movw      r1, #0x12e5
0x0013F4B0: mov       fp, r0
0x0013F4B2: mov       r0, r5
0x0013F4B4: blx       #0x11d8ec
0x0013F4B8: movw      r1, #0x1234
0x0013F4BC: mov       r4, r0
0x0013F4BE: mov       r0, r5
0x0013F4C0: blx       #0x11d8ec
0x0013F4C4: movw      r1, #0x123c
0x0013F4C8: mov       r6, r0
0x0013F4CA: mov       r0, r5
0x0013F4CC: blx       #0x11d8ec
0x0013F4D0: movw      r1, #0x1309
0x0013F4D4: mov       r8, r0
0x0013F4D6: mov       r0, r5
0x0013F4D8: blx       #0x11d8ec
0x0013F4DC: mov       r3, r0
0x0013F4DE: cmp.w     sl, #0
0x0013F4E2: beq.w     #0x13f90a
0x0013F4E6: cmp.w     fp, #0
0x0013F4EA: beq.w     #0x13f8ea
0x0013F4EE: cmp       r4, #0
0x0013F4F0: beq.w     #0x13f900
0x0013F4F4: cmp       r0, #0
0x0013F4F6: beq.w     #0x13f8ee
0x0013F4FA: ldr.w     r2, [fp]
0x0013F4FE: mov       r0, fp
0x0013F500: ldr       r2, [r2, #0xc]
0x0013F502: str       r3, [r7, #4]
0x0013F504: blx       r2
0x0013F506: mov       r0, fp
0x0013F508: blx       #0x11ae18
0x0013F50C: cmp       r0, #0
0x0013F50E: beq.w     #0x13f908
0x0013F512: mov       r0, fp
0x0013F514: blx       #0x11539c
0x0013F518: mov       sl, r0
0x0013F51A: mov       r0, sb
0x0013F51C: blx       #0x1159d0
0x0013F520: movw      r2, #0x12e5
0x0013F524: ldr       r3, [r7, #4]
0x0013F526: cmp       r0, r2
0x0013F528: bne       #0x13f532
0x0013F52A: cmp.w     sl, #0
0x0013F52E: beq.w     #0x13f90a
0x0013F532: ldr       r2, [r3]
0x0013F534: mov       r0, r3
0x0013F536: ldr       r2, [r2, #0xc]
0x0013F538: str       r3, [r7, #4]
0x0013F53A: blx       r2
0x0013F53C: ldr       r3, [r7, #4]
0x0013F53E: mov       r0, r3
0x0013F540: blx       #0x11ae18
0x0013F544: ldr       r3, [r7, #4]
0x0013F546: cmp       r0, #0
0x0013F548: beq.w     #0x13f908
0x0013F54C: mov       r0, r3
0x0013F54E: blx       #0x11539c
0x0013F552: cmp.w     sl, #0
0x0013F556: bne       #0x13f590
0x0013F558: cbnz      r0, #0x13f596
0x0013F55A: mov       r0, r5
0x0013F55C: movw      r1, #0x3015
0x0013F560: blx       #0x11d8ec
0x0013F564: mov       fp, r0
0x0013F566: cmp       r0, #0
0x0013F568: beq.w     #0x13f90a
0x0013F56C: ldr       r3, [r0]
0x0013F56E: ldr       r3, [r3, #0xc]
0x0013F570: blx       r3
0x0013F572: mov       r0, fp
0x0013F574: blx       #0x11ae18
0x0013F578: cmp       r0, #0
0x0013F57A: beq.w     #0x13f90a
0x0013F57E: mov       r0, fp
0x0013F580: blx       #0x11539c
0x0013F584: rsbs.w    fp, r0, #1
0x0013F588: it        lo
0x0013F58A: movlo.w   fp, #0
0x0013F58E: b         #0x13f598
0x0013F590: mov.w     fp, #0
0x0013F594: b         #0x13f598
0x0013F596: mov       fp, sl
0x0013F598: mov       r0, sb
0x0013F59A: blx       #0x1159d0
0x0013F59E: movw      r3, #0x12e8
0x0013F5A2: cmp       r0, r3
0x0013F5A4: bne       #0x13f5b4
0x0013F5A6: cmp.w     fp, #0
0x0013F5AA: bne       #0x13f5b4
0x0013F5AC: cmp.w     sl, #0
0x0013F5B0: beq.w     #0x13f90a
0x0013F5B4: movw      r1, #0x12e8
0x0013F5B8: mov       r0, r5
0x0013F5BA: blx       #0x11d8ec
0x0013F5BE: movw      r1, #0x12e7
0x0013F5C2: mov       sb, r0
0x0013F5C4: mov       r0, r5
0x0013F5C6: blx       #0x11d8ec
0x0013F5CA: ldr       r3, [r0]
0x0013F5CC: str       r0, [r7, #0xc]
0x0013F5CE: ldr       r3, [r3, #0xc]
0x0013F5D0: blx       r3
0x0013F5D2: ldr       r0, [r7, #0xc]
0x0013F5D4: blx       #0x11ae18
0x0013F5D8: cmp       r0, #0
0x0013F5DA: beq.w     #0x13f908
0x0013F5DE: ldr.w     r3, [sb]
0x0013F5E2: mov       r0, sb
0x0013F5E4: ldr       r3, [r3, #0xc]
0x0013F5E6: blx       r3
0x0013F5E8: mov       r0, sb
0x0013F5EA: blx       #0x11ae18
0x0013F5EE: cmp       r0, #0
0x0013F5F0: beq.w     #0x13f908
0x0013F5F4: ldr       r0, [r7, #0xc]
0x0013F5F6: blx       #0x117488
0x0013F5FA: cmp       r0, #1
0x0013F5FC: beq       #0x13f618
0x0013F5FE: cmp       r0, #2
0x0013F600: beq       #0x13f60a
0x0013F602: cmp       r0, #0
0x0013F604: bne.w     #0x13f8fa
0x0013F608: b         #0x13f618
0x0013F60A: mov       r0, sb
0x0013F60C: blx       #0x117488
0x0013F610: cbz       r0, #0x13f618
0x0013F612: cmp       r0, #1
0x0013F614: bne.w     #0x13f8fa
0x0013F618: mov       sb, r0
0x0013F61A: cmp.w     sl, #0
0x0013F61E: bne       #0x13f684
0x0013F620: cmp       r6, #0
0x0013F622: beq.w     #0x13f8f2
0x0013F626: ldr       r3, [r6]
0x0013F628: mov       r0, r6
0x0013F62A: ldr       r3, [r3, #0xc]
0x0013F62C: blx       r3
0x0013F62E: mov       r0, r6
0x0013F630: blx       #0x11ae18
0x0013F634: cmp       r0, #0
0x0013F636: beq.w     #0x13f90a
0x0013F63A: ldr       r3, [r6]
0x0013F63C: mov       r0, r6
0x0013F63E: cmp.w     fp, #0
0x0013F642: ite       ne
0x0013F644: movne.w   sl, #2
0x0013F648: moveq.w   sl, #0
0x0013F64C: ldr       r3, [r3, #0xc]
0x0013F64E: blx       r3
0x0013F650: mov       r0, r6
0x0013F652: blx       #0x11539c
0x0013F656: subs      r0, #1
0x0013F658: cmp       r0, #0xa
0x0013F65A: bhi.w     #0x13f8fa
0x0013F65E: tbh       [pc, r0, lsl #1]
0x0013F662: movs      r3, r1
0x0013F664: movs      r5, r6
0x0013F666: movs      r0, r7
0x0013F668: movs      r5, r1
0x0013F66A: movs      r5, r5
0x0013F66C: lsls      r4, r1, #5
0x0013F66E: lsls      r4, r1, #5
0x0013F670: lsls      r4, r1, #5
0x0013F672: movs      r0, r7
0x0013F674: lsls      r4, r1, #5
0x0013F676: movs      r3, r1
0x0013F678: movs      r6, #0
0x0013F67A: b         #0x13f6ce
0x0013F67C: movs      r6, #3
0x0013F67E: mov.w     r8, #2
0x0013F682: b         #0x13f6d8
0x0013F684: cmp.w     sl, #1
0x0013F688: bne.w     #0x13f8fa
0x0013F68C: cmp.w     r8, #0
0x0013F690: beq.w     #0x13f8f6
0x0013F694: ldr.w     r3, [r8]
0x0013F698: mov       r0, r8
0x0013F69A: ldr       r3, [r3, #0xc]
0x0013F69C: blx       r3
0x0013F69E: mov       r0, r8
0x0013F6A0: blx       #0x11ae18
0x0013F6A4: cmp       r0, #0
0x0013F6A6: beq.w     #0x13f908
0x0013F6AA: mov       r0, r8
0x0013F6AC: blx       #0x11539c
0x0013F6B0: cmp       r0, #1
0x0013F6B2: beq       #0x13f6bc
0x0013F6B4: cmp       r0, #2
0x0013F6B6: beq       #0x13f6d2
0x0013F6B8: cbz       r0, #0x13f6c4
0x0013F6BA: b         #0x13f8fa
0x0013F6BC: movs      r6, #6
0x0013F6BE: mov.w     r8, #7
0x0013F6C2: b         #0x13f6d8
0x0013F6C4: movs      r6, #0xb
0x0013F6C6: mov.w     r8, #5
0x0013F6CA: b         #0x13f6d8
0x0013F6CC: movs      r6, #1
0x0013F6CE: mov       r8, r6
0x0013F6D0: b         #0x13f6d8
0x0013F6D2: movs      r6, #5
0x0013F6D4: mov.w     r8, #6
0x0013F6D8: blx       #0x11eedc
0x0013F6DC: cmp.w     r0, #-1
0x0013F6E0: mov       fp, r0
0x0013F6E2: beq.w     #0x13f8fa
0x0013F6E6: mov       r0, r4
0x0013F6E8: blx       #0x117488
0x0013F6EC: mov.w     r1, #0x1700
0x0013F6F0: str       r0, [r7, #0xc]
0x0013F6F2: mov       r0, r5
0x0013F6F4: blx       #0x11d8ec
0x0013F6F8: mov       r4, r0
0x0013F6FA: cmp       r0, #0
0x0013F6FC: beq.w     #0x13f900
0x0013F700: ldr       r3, [r0]
0x0013F702: ldr       r3, [r3, #0xc]
0x0013F704: blx       r3
0x0013F706: mov       r0, r4
0x0013F708: blx       #0x11ae18
0x0013F70C: cmp       r0, #0
0x0013F70E: beq.w     #0x13f908
0x0013F712: mov       r0, r4
0x0013F714: blx       #0x11539c
0x0013F718: subs      r0, #1
0x0013F71A: cmp       r0, #1
0x0013F71C: bhi       #0x13f728
0x0013F71E: ldr       r3, [pc, #0x210]
0x0013F720: add       r3, pc
0x0013F722: ldr.w     r4, [r3, r0, lsl #2]
0x0013F726: b         #0x13f72a
0x0013F728: movs      r4, #1
0x0013F72A: mov       r0, r5
0x0013F72C: movw      r1, #0x130a
0x0013F730: blx       #0x11d8ec
0x0013F734: mov       r5, r0
0x0013F736: cmp       r0, #0
0x0013F738: beq.w     #0x13f904
0x0013F73C: ldr       r3, [r0]
0x0013F73E: ldr       r3, [r3, #0xc]
0x0013F740: blx       r3
0x0013F742: mov       r0, r5
0x0013F744: blx       #0x11ae18
0x0013F748: cmp       r0, #0
0x0013F74A: beq.w     #0x13f908
0x0013F74E: mov       r0, r5
0x0013F750: blx       #0x11539c
0x0013F754: cmp       r0, #1
0x0013F756: bhi       #0x13f762
0x0013F758: ldr       r3, [pc, #0x1d8]
0x0013F75A: add       r3, pc
0x0013F75C: ldr.w     r3, [r3, r0, lsl #2]
0x0013F760: b         #0x13f764
0x0013F762: movs      r3, #1
0x0013F764: vldr      s13, [r7, #0xc]
0x0013F768: vcvt.f32.s32 s14, s13
0x0013F76C: vldr      s15, [pc, #0x1bc]
0x0013F770: str       r3, [sp, #8]
0x0013F772: mov       r2, sb
0x0013F774: mov       r3, r4
0x0013F776: mov       r0, sl
0x0013F778: str.w     r8, [sp, #4]
0x0013F77C: str.w     fp, [sp]
0x0013F780: vdiv.f32  s13, s14, s15
0x0013F784: vmov      r1, s13
0x0013F788: blx       #0x1161f0
0x0013F78C: mov       r8, r0
0x0013F78E: add.w     r0, r7, #0x2c
0x0013F792: blx       #0x11f354
0x0013F796: add.w     r0, r7, #0x2c
0x0013F79A: blx       #0x11d6a8
0x0013F79E: cmp.w     r8, #0
0x0013F7A2: bne.w     #0x13f8d2
0x0013F7A6: add.w     r0, r7, #0x3c
0x0013F7AA: ldr       r4, [pc, #0x18c]
0x0013F7AC: blx       #0x1151dc
0x0013F7B0: add.w     r0, r7, #0x2c
0x0013F7B4: blx       #0x117698
0x0013F7B8: add       r4, pc
0x0013F7BA: adds      r4, #0x14
0x0013F7BC: movs      r5, #1
0x0013F7BE: str       r0, [r7, #0x3c]
0x0013F7C0: b         #0x13f886
0x0013F7C2: add.w     r0, r7, #0x3c
0x0013F7C6: blx       #0x11a95c
0x0013F7CA: cmp.w     r8, #0x1f
0x0013F7CE: ldm.w     r0, {ip, lr}
0x0013F7D2: ldr       r1, [r0, #8]
0x0013F7D4: ldr       r2, [r0, #0xc]
0x0013F7D6: ldrb      r3, [r0, #0x18]
0x0013F7D8: uxth.w    r0, r8
0x0013F7DC: str       r6, [r7, #0x14]
0x0013F7DE: strh      r0, [r7, #0x18]
0x0013F7E0: str.w     ip, [r7, #0x1c]
0x0013F7E4: str.w     lr, [r7, #0x20]
0x0013F7E8: str       r1, [r7, #0x24]
0x0013F7EA: str       r2, [r7, #0x28]
0x0013F7EC: strb      r3, [r7, #0x1a]
0x0013F7EE: bgt       #0x13f832
0x0013F7F0: cbz       r5, #0x13f834
0x0013F7F2: ldr       r5, [r4, #-0x14]
0x0013F7F6: cmp       r6, r5
0x0013F7F8: bne       #0x13f832
0x0013F7FA: ldrh      r5, [r4, #-0x10]
0x0013F7FE: cmp       r5, r0
0x0013F800: bne       #0x13f832
0x0013F802: ldr       r0, [r4, #-0xc]
0x0013F806: cmp       ip, r0
0x0013F808: bne       #0x13f832
0x0013F80A: ldr       r0, [r4, #-0x8]
0x0013F80E: cmp       lr, r0
0x0013F810: bne       #0x13f832
0x0013F812: ldr       r0, [r4, #-0x4]
0x0013F816: cmp       r1, r0
0x0013F818: bne       #0x13f832
0x0013F81A: ldr       r1, [r4]
0x0013F81C: cmp       r2, r1
0x0013F81E: bne       #0x13f832
0x0013F820: ldrb      r5, [r4, #-0xe]
0x0013F824: rsb       lr, r3, r5
0x0013F828: rsbs.w    r5, lr, #0
0x0013F82C: adc.w     r5, r5, lr
0x0013F830: b         #0x13f834
0x0013F832: movs      r5, #0
0x0013F834: movs      r0, #0x10
0x0013F836: blx       #0x11507c
0x0013F83A: movs      r3, #0
0x0013F83C: movs      r1, #0x47
0x0013F83E: str       r3, [sp]
0x0013F840: add.w     r2, r7, #0x14
0x0013F844: adds      r3, #0x18
0x0013F846: mov       sb, r0
0x0013F848: blx       #0x11dabc
0x0013F84C: add.w     r1, r7, #0x40
0x0013F850: ldr       r0, [r7, #8]
0x0013F852: str       sb, [r1, #-0xc]!
0x0013F856: blx       #0x120d14
0x0013F85A: cmp.w     r8, #0x1f
0x0013F85E: bgt       #0x13f878
0x0013F860: add.w     lr, r7, #0x14
0x0013F864: sub.w     ip, r4, #0x14
0x0013F868: ldm.w     lr!, {r0, r1, r2, r3}
0x0013F86C: stm.w     ip!, {r0, r1, r2, r3}
0x0013F870: ldm.w     lr, {r0, r1}
0x0013F874: stm.w     ip, {r0, r1}
0x0013F878: add.w     r0, r7, #0x3c
0x0013F87C: add.w     r8, r8, #1
0x0013F880: blx       #0x115a9c
0x0013F884: adds      r4, #0x18
0x0013F886: add.w     r0, r7, #0x2c
0x0013F88A: blx       #0x11caa8
0x0013F88E: add.w     r1, r7, #0x38
0x0013F892: str       r0, [r7, #0x38]
0x0013F894: add.w     r0, r7, #0x3c
0x0013F898: blx       #0x11ba40
0x0013F89C: cmp       r0, #0
0x0013F89E: bne       #0x13f7c2
0x0013F8A0: cbz       r5, #0x13f8b2
0x0013F8A2: ldr       r5, [pc, #0x98]
0x0013F8A4: add       r5, pc
0x0013F8A6: ldr       r5, [r5]
0x0013F8A8: rsb       r0, r8, r5
0x0013F8AC: rsbs      r5, r0, #0
0x0013F8AE: adc.w     r5, r5, r0
0x0013F8B2: ldr       r3, [pc, #0x8c]
0x0013F8B4: add       r3, pc
0x0013F8B6: str.w     r8, [r3]
0x0013F8BA: cbnz      r5, #0x13f8d2
0x0013F8BC: blx       #0x121438
0x0013F8C0: blx       #0x11e738
0x0013F8C4: cbz       r0, #0x13f8d8
0x0013F8C6: movw      r1, #0xf007
0x0013F8CA: movs      r2, #0
0x0013F8CC: blx       #0x119728
0x0013F8D0: b         #0x13f8d8
0x0013F8D2: mov.w     sl, #0
0x0013F8D6: b         #0x13f8dc
0x0013F8D8: mov.w     sl, #1
0x0013F8DC: add.w     r0, r7, #0x2c
0x0013F8E0: blx       #0x11a6c4
0x0013F8E4: b         #0x13f90a
0x0013F8E6: mov       sl, sb
0x0013F8E8: b         #0x13f90a
0x0013F8EA: mov       sl, fp
0x0013F8EC: b         #0x13f90a
0x0013F8EE: mov       sl, r0
0x0013F8F0: b         #0x13f90a
0x0013F8F2: mov       sl, r6
0x0013F8F4: b         #0x13f90a
0x0013F8F6: mov       sl, r8
0x0013F8F8: b         #0x13f90a
0x0013F8FA: mov.w     sl, #0
0x0013F8FE: b         #0x13f90a
0x0013F900: mov       sl, r4
0x0013F902: b         #0x13f90a
0x0013F904: mov       sl, r0
0x0013F906: b         #0x13f90a
0x0013F908: mov       sl, r0
0x0013F90A: mov       r0, sl
0x0013F90C: add.w     r7, r7, #0x44
0x0013F910: mov       sp, r7
0x0013F912: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x0013F916: mov       r0, sb
0x0013F918: blx       #0x11ab48
0x0013F91C: b         #0x13f91e
0x0013F91E: add.w     r0, r7, #0x2c
0x0013F922: blx       #0x11a6c4
0x0013F926: blx       #0x11bb74
0x0013F92A: nop       
0x0013F92C: movs      r0, r0
0x0013F92E: cmn       r0, r1
0x0013F930: strh      r4, [r7, r7]
0x0013F932: movs      r6, r0
0x0013F934: strh      r2, [r1, r7]
0x0013F936: movs      r6, r0
0x0013F938: ldrb      r4, [r0, #0x15]
0x0013F93A: movs      r3, r1
0x0013F93C: ldrb      r4, [r0, #0x1e]
0x0013F93E: movs      r3, r1
0x0013F940: ldrb      r4, [r6, #0x1d]
0x0013F942: movs      r3, r1
```

#### `_ZN12SCALARDAEMON15EventDispatcher23releaseAllEventDispatchEj` @ 0x123eaa (164 bytes)

```asm
0x00123EAA: push.w    {r4, r5, r6, r7, r8, lr}
0x00123EAE: sub       sp, #0x10
0x00123EB0: mov       r4, r0
0x00123EB2: add       r7, sp, #0
0x00123EB4: mov       r6, r1
0x00123EB6: adds      r5, r4, #4
0x00123EB8: blx       #0x11d6f0
0x00123EBC: add.w     r0, r7, #0xc
0x00123EC0: blx       #0x11ef90
0x00123EC4: mov       r0, r5
0x00123EC6: blx       #0x1190ec
0x00123ECA: str       r0, [r7, #0xc]
0x00123ECC: b         #0x123ee6
0x00123ECE: add.w     r0, r7, #0xc
0x00123ED2: blx       #0x115a54
0x00123ED6: mov       r1, r6
0x00123ED8: ldr       r0, [r0]
0x00123EDA: blx       #0x11f500
0x00123EDE: add.w     r0, r7, #0xc
0x00123EE2: blx       #0x118f48
0x00123EE6: mov       r0, r5
0x00123EE8: blx       #0x115420
0x00123EEC: add.w     r1, r7, #8
0x00123EF0: str       r0, [r7, #8]
0x00123EF2: add.w     r0, r7, #0xc
0x00123EF6: blx       #0x121168
0x00123EFA: cmp       r0, #0
0x00123EFC: bne       #0x123ece
0x00123EFE: adds      r0, r7, #4
0x00123F00: add.w     r5, r4, #0xc
0x00123F04: blx       #0x11f720
0x00123F08: mov       r0, r5
0x00123F0A: blx       #0x11e190
0x00123F0E: str       r0, [r7, #4]
0x00123F10: b         #0x123f26
0x00123F12: adds      r0, r7, #4
0x00123F14: blx       #0x118474
0x00123F18: mov       r1, r6
0x00123F1A: ldr       r0, [r0]
0x00123F1C: blx       #0x119478
0x00123F20: adds      r0, r7, #4
0x00123F22: blx       #0x1167b8
0x00123F26: mov       r0, r5
0x00123F28: blx       #0x12060c
0x00123F2C: mov       r1, r7
0x00123F2E: str       r0, [r7]
0x00123F30: adds      r0, r7, #4
0x00123F32: blx       #0x11ab54
0x00123F36: mov       r8, r0
0x00123F38: cmp       r0, #0
0x00123F3A: bne       #0x123f12
0x00123F3C: mov       r0, r4
0x00123F3E: blx       #0x120460
0x00123F42: mov       r0, r8
0x00123F44: add.w     r7, r7, #0x10
0x00123F48: mov       sp, r7
0x00123F4A: pop.w     {r4, r5, r6, r7, r8, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher16dispatchKeyEventENS_8KEY_CODEENS_9KEY_STATEE` @ 0x1232fa (34 bytes)

```asm
0x001232FA: push      {r3, r4, r7, lr}
0x001232FC: add       r7, sp, #0
0x001232FE: mov       r4, r1
0x00123300: blx       #0x121438
0x00123304: blx       #0x11ef78
0x00123308: cmp       r4, #2
0x0012330A: bhi       #0x123318
0x0012330C: movw      r1, #0x102c
0x00123310: blx       #0x120688
0x00123314: movs      r0, #0
0x00123316: pop       {r3, r4, r7, pc}
0x00123318: movs      r0, #2
0x0012331A: pop       {r3, r4, r7, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher6unlockEv` @ 0x123a5a (14 bytes)

```asm
0x00123A5A: push      {r7, lr}
0x00123A5C: adds      r0, #0x14
0x00123A5E: add       r7, sp, #0
0x00123A60: pop.w     {r7, lr}
0x00123A64: b.w       #0x120fa8
```

#### `_ZN12SCALARDAEMON30CameraEventAutoFocusModeInitCbEv` @ 0x13d32c (20 bytes)

```asm
0x0013D32C: ldr       r3, [pc, #0xc]
0x0013D32E: mov.w     r2, #-1
0x0013D332: push      {r7, lr}
0x0013D334: add       r3, pc
0x0013D336: add       r7, sp, #0
0x0013D338: str       r2, [r3]
0x0013D33A: pop       {r7, pc}
0x0013D33C: adr       r4, #0x3a0
0x0013D33E: movs      r3, r1
```

#### `_ZN12SCALARDAEMON15EventDispatcherC2Ev` @ 0x124080 (82 bytes)

```asm
0x00124080: push.w    {r4, r5, r6, r7, r8, lr}
0x00124084: mov       r4, r0
0x00124086: add.w     r8, r0, #4
0x0012408A: add       r7, sp, #0
0x0012408C: mov       r0, r8
0x0012408E: add.w     r6, r4, #0xc
0x00124092: blx       #0x11713c
0x00124096: mov       r0, r6
0x00124098: blx       #0x11e9f4
0x0012409C: add.w     r0, r4, #0x14
0x001240A0: movs      r1, #0
0x001240A2: blx       #0x115224
0x001240A6: movs      r0, #0x4c
0x001240A8: blx       #0x11507c
0x001240AC: mov       r5, r0
0x001240AE: blx       #0x11e6a8
0x001240B2: str       r5, [r4]
0x001240B4: mov       r0, r4
0x001240B6: pop.w     {r4, r5, r6, r7, r8, pc}
0x001240BA: mov       r0, r5
0x001240BC: blx       #0x11ab48
0x001240C0: b         #0x1240c2
0x001240C2: mov       r0, r6
0x001240C4: blx       #0x11c2f4
0x001240C8: mov       r0, r8
0x001240CA: blx       #0x119d8c
0x001240CE: blx       #0x11bb74
```

#### `_ZN12SCALARDAEMON30CameraEventFocusAreaInfoInitCbEv` @ 0x13d4ac (40 bytes)

```asm
0x0013D4AC: ldr       r0, [pc, #0x1c]
0x0013D4AE: mov.w     r2, #0x300
0x0013D4B2: push      {r7, lr}
0x0013D4B4: add       r0, pc
0x0013D4B6: add       r7, sp, #0
0x0013D4B8: mov.w     r1, #-1
0x0013D4BC: blx       #0x118d84
0x0013D4C0: ldr       r3, [pc, #0xc]
0x0013D4C2: mov.w     r2, #-1
0x0013D4C6: add       r3, pc
0x0013D4C8: str       r2, [r3]
0x0013D4CA: pop       {r7, pc}
0x0013D4CC: adr       r0, #0x120
0x0013D4CE: movs      r3, r1
0x0013D4D0: adr       r3, #0x188
0x0013D4D2: movs      r3, r1
```

#### `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0x125294 (28 bytes)

```asm
0x00125294: push      {r4, r7, lr}
0x00125296: sub       sp, #0xc
0x00125298: mov       r4, r2
0x0012529A: mov.w     r2, #-1
0x0012529E: str       r3, [sp]
0x001252A0: add       r7, sp, #8
0x001252A2: mov       r3, r4
0x001252A4: blx       #0x1164a8
0x001252A8: add.w     r7, r7, #4
0x001252AC: mov       sp, r7
0x001252AE: pop       {r4, r7, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher20initializeSDComEventEv` @ 0x123c04 (82 bytes)

```asm
0x00123C04: push      {r4, r5, r7, lr}
0x00123C06: sub       sp, #8
0x00123C08: mov       r4, r0
0x00123C0A: add       r7, sp, #0
0x00123C0C: adds      r5, r4, #4
0x00123C0E: blx       #0x11d6f0
0x00123C12: adds      r0, r7, #4
0x00123C14: blx       #0x11ef90
0x00123C18: mov       r0, r5
0x00123C1A: blx       #0x1190ec
0x00123C1E: str       r0, [r7, #4]
0x00123C20: b         #0x123c34
0x00123C22: adds      r0, r7, #4
0x00123C24: blx       #0x115a54
0x00123C28: ldr       r0, [r0]
0x00123C2A: blx       #0x11b554
0x00123C2E: adds      r0, r7, #4
0x00123C30: blx       #0x118f48
0x00123C34: mov       r0, r5
0x00123C36: blx       #0x115420
0x00123C3A: mov       r1, r7
0x00123C3C: str       r0, [r7]
0x00123C3E: adds      r0, r7, #4
0x00123C40: blx       #0x121168
0x00123C44: cmp       r0, #0
0x00123C46: bne       #0x123c22
0x00123C48: mov       r0, r4
0x00123C4A: blx       #0x120460
0x00123C4E: add.w     r7, r7, #8
0x00123C52: mov       sp, r7
0x00123C54: pop       {r4, r5, r7, pc}
```

#### `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` @ 0x13d4d4 (250 bytes)

```asm
0x0013D4D4: push.w    {r3, r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x0013D4D8: add       r7, sp, #0
0x0013D4DA: blx       #0x121438
0x0013D4DE: blx       #0x11e984
0x0013D4E2: movw      r1, #0x12db
0x0013D4E6: mov       r5, r0
0x0013D4E8: blx       #0x11d8ec
0x0013D4EC: mov       fp, r0
0x0013D4EE: cmp       r0, #0
0x0013D4F0: beq       #0x13d5c8
0x0013D4F2: mov       r0, r5
0x0013D4F4: mov.w     r1, #0x12a0
0x0013D4F8: blx       #0x11d8ec
0x0013D4FC: mov       r8, r0
0x0013D4FE: cmp       r0, #0
0x0013D500: beq       #0x13d5c8
0x0013D502: mov       r0, r5
0x0013D504: movw      r1, #0x1413
0x0013D508: blx       #0x11d8ec
0x0013D50C: mov       sl, r0
0x0013D50E: cmp       r0, #0
0x0013D510: beq       #0x13d5c8
0x0013D512: mov       r0, r5
0x0013D514: movw      r1, #0x12e5
0x0013D518: blx       #0x11d8ec
0x0013D51C: mov       sb, r0
0x0013D51E: cmp       r0, #0
0x0013D520: beq       #0x13d5c8
0x0013D522: mov       r0, r5
0x0013D524: movw      r1, #0x1234
0x0013D528: blx       #0x11d8ec
0x0013D52C: mov       r6, r0
0x0013D52E: cmp       r0, #0
0x0013D530: beq       #0x13d5c8
0x0013D532: mov       r0, r5
0x0013D534: movw      r1, #0x123c
0x0013D538: blx       #0x11d8ec
0x0013D53C: mov       r4, r0
0x0013D53E: cmp       r0, #0
0x0013D540: beq       #0x13d5c8
0x0013D542: ldr.w     r3, [fp]
0x0013D546: mov       r0, fp
0x0013D548: ldr       r3, [r3, #0xc]
0x0013D54A: blx       r3
0x0013D54C: ldr.w     r3, [r8]
0x0013D550: mov       r0, r8
0x0013D552: ldr       r3, [r3, #0xc]
0x0013D554: blx       r3
0x0013D556: ldr.w     r3, [sl]
0x0013D55A: mov       r0, sl
0x0013D55C: ldr       r3, [r3, #0xc]
0x0013D55E: blx       r3
0x0013D560: ldr.w     r3, [sb]
0x0013D564: mov       r0, sb
0x0013D566: ldr       r3, [r3, #0xc]
0x0013D568: blx       r3
0x0013D56A: ldr       r3, [r4]
0x0013D56C: mov       r0, r4
0x0013D56E: ldr       r3, [r3, #0xc]
0x0013D570: blx       r3
0x0013D572: mov       r0, r5
0x0013D574: movw      r1, #0x12e8
0x0013D578: blx       #0x11d8ec
0x0013D57C: mov       sb, r0
0x0013D57E: cbz       r0, #0x13d5c8
0x0013D580: mov       r0, r5
0x0013D582: movw      r1, #0x12e7
0x0013D586: blx       #0x11d8ec
0x0013D58A: cbz       r0, #0x13d5c8
0x0013D58C: ldr       r3, [r0]
0x0013D58E: ldr       r3, [r3, #0xc]
0x0013D590: blx       r3
0x0013D592: ldr.w     r3, [sb]
0x0013D596: mov       r0, sb
0x0013D598: ldr       r3, [r3, #0xc]
0x0013D59A: blx       r3
0x0013D59C: blx       #0x1180d0
0x0013D5A0: mov       r0, r8
0x0013D5A2: blx       #0x11539c
0x0013D5A6: cbnz      r0, #0x13d5b8
0x0013D5A8: ldr       r3, [r6]
0x0013D5AA: mov       r0, r6
0x0013D5AC: ldr       r3, [r3, #0x10]
0x0013D5AE: blx       r3
0x0013D5B0: ldr       r3, [r6]
0x0013D5B2: mov       r0, r6
0x0013D5B4: ldr       r3, [r3, #0xc]
0x0013D5B6: b         #0x13d5c6
0x0013D5B8: ldr       r3, [r4]
0x0013D5BA: mov       r0, r4
0x0013D5BC: ldr       r3, [r3, #0x10]
0x0013D5BE: blx       r3
0x0013D5C0: ldr       r3, [r4]
0x0013D5C2: mov       r0, r4
0x0013D5C4: ldr       r3, [r3, #0xc]
0x0013D5C6: blx       r3
0x0013D5C8: movs      r0, #0
0x0013D5CA: pop.w     {r3, r4, r5, r6, r7, r8, sb, sl, fp, pc}
```

#### `_ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv` @ 0x127108 (8 bytes)

```asm
0x00127108: push      {r7, lr}
0x0012710A: add       r7, sp, #0
0x0012710C: ldr       r0, [r0]
0x0012710E: pop       {r7, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher16createSDComEventEv` @ 0x123c58 (116 bytes)

```asm
0x00123C58: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x00123C5C: sub       sp, #8
0x00123C5E: ldr       r5, [pc, #0x64]
0x00123C60: movs      r4, #0
0x00123C62: add       r7, sp, #0
0x00123C64: add       r5, pc
0x00123C66: mov       r8, r0
0x00123C68: blx       #0x11d6f0
0x00123C6C: mov       r6, r4
0x00123C6E: b         #0x123c96
0x00123C70: movs      r0, #0x4c
0x00123C72: blx       #0x11507c
0x00123C76: movs      r1, #0x1c
0x00123C78: mla       r1, r1, r6, sl
0x00123C7C: mov       sb, r0
0x00123C7E: blx       #0x11d304
0x00123C82: add.w     r1, r7, #8
0x00123C86: add.w     r0, r8, #4
0x00123C8A: adds      r6, #1
0x00123C8C: adds      r4, #0x1c
0x00123C8E: str       sb, [r1, #-0x4]!
0x00123C92: blx       #0x11f300
0x00123C96: ldr       r3, [pc, #0x30]
0x00123C98: ldr.w     sl, [r5, r3]
0x00123C9C: ldr.w     r3, [r4, sl]
0x00123CA0: cmp       r3, #0
0x00123CA2: bne       #0x123c70
0x00123CA4: mov       r0, r8
0x00123CA6: blx       #0x120460
0x00123CAA: mov       r0, r8
0x00123CAC: blx       #0x116578
0x00123CB0: add.w     r7, r7, #8
0x00123CB4: mov       sp, r7
0x00123CB6: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x00123CBA: mov       r0, sb
0x00123CBC: blx       #0x11ab48
0x00123CC0: blx       #0x11bb74
0x00123CC4: rsb.w     r0, r0, #0xb
0x00123CC8: ldr       r3, [pc, #0x330]
0x00123CCA: movs      r0, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEPK9ParamList` @ 0x123e36 (116 bytes)

```asm
0x00123E36: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x00123E3A: sub       sp, #0xc
0x00123E3C: mov       r4, r0
0x00123E3E: add       r7, sp, #0
0x00123E40: mov       r5, r1
0x00123E42: mov       r8, r2
0x00123E44: adds      r6, r4, #4
0x00123E46: blx       #0x11d6f0
0x00123E4A: adds      r0, r7, #4
0x00123E4C: blx       #0x11ef90
0x00123E50: mov       r0, r6
0x00123E52: blx       #0x1190ec
0x00123E56: str       r0, [r7, #4]
0x00123E58: b         #0x123e84
0x00123E5A: adds      r0, r7, #4
0x00123E5C: blx       #0x115a54
0x00123E60: ldr.w     sb, [r0]
0x00123E64: mov       r0, sb
0x00123E66: blx       #0x121078
0x00123E6A: cmp       r0, r5
0x00123E6C: bne       #0x123e7e
0x00123E6E: ldr.w     r3, [sb]
0x00123E72: mov       r0, sb
0x00123E74: movs      r1, #2
0x00123E76: mov       r2, r8
0x00123E78: ldr       r3, [r3, #8]
0x00123E7A: blx       r3
0x00123E7C: b         #0x123e98
0x00123E7E: adds      r0, r7, #4
0x00123E80: blx       #0x118f48
0x00123E84: mov       r0, r6
0x00123E86: blx       #0x115420
0x00123E8A: mov       r1, r7
0x00123E8C: str       r0, [r7]
0x00123E8E: adds      r0, r7, #4
0x00123E90: blx       #0x121168
0x00123E94: cmp       r0, #0
0x00123E96: bne       #0x123e5a
0x00123E98: mov       r0, r4
0x00123E9A: blx       #0x120460
0x00123E9E: movs      r0, #0
0x00123EA0: add.w     r7, r7, #0xc
0x00123EA4: mov       sp, r7
0x00123EA6: pop.w     {r4, r5, r6, r7, r8, sb, pc}
```

#### `_ZN12SCALARDAEMON31CameraEventFocusPositionEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` @ 0x13ed50 (316 bytes)

```asm
0x0013ED50: push.w    {r4, r5, r6, r7, r8, sb, lr}
0x0013ED54: sub       sp, #0xc
0x0013ED56: mov       r5, r0
0x0013ED58: add       r7, sp, #0
0x0013ED5A: mov       r0, r2
0x0013ED5C: mov       r8, r2
0x0013ED5E: blx       #0x11b000
0x0013ED62: movw      r3, #0x1233
0x0013ED66: cmp       r5, r3
0x0013ED68: beq       #0x13ed6e
0x0013ED6A: cmp       r5, #2
0x0013ED6C: bne       #0x13ee44
0x0013ED6E: blx       #0x121438
0x0013ED72: blx       #0x11e984
0x0013ED76: movw      r1, #0x12f4
0x0013ED7A: mov       r6, r0
0x0013ED7C: blx       #0x11d8ec
0x0013ED80: movw      r1, #0x12f5
0x0013ED84: mov       r4, r0
0x0013ED86: mov       r0, r6
0x0013ED88: blx       #0x11d8ec
0x0013ED8C: mov       r6, r0
0x0013ED8E: cmp       r4, #0
0x0013ED90: beq       #0x13ee3e
0x0013ED92: cmp       r0, #0
0x0013ED94: beq       #0x13ee42
0x0013ED96: mov       r0, r4
0x0013ED98: blx       #0x11ae18
0x0013ED9C: cmp       r0, #0
0x0013ED9E: beq       #0x13ee46
0x0013EDA0: mov       r0, r6
0x0013EDA2: blx       #0x11ae18
0x0013EDA6: cmp       r0, #0
0x0013EDA8: beq       #0x13ee46
0x0013EDAA: b         #0x13ee5e
0x0013EDAC: vmov      s15, sb
0x0013EDB0: mov       r4, r3
0x0013EDB2: vcvt.f32.u32 s14, s15
0x0013EDB6: vldr      s15, [pc, #0xc0]
0x0013EDBA: vmul.f32  s15, s14, s15
0x0013EDBE: vcvt.u32.f32 s15, s15
0x0013EDC2: vmov      sb, s15
0x0013EDC6: cmp       r5, #2
0x0013EDC8: beq       #0x13edde
0x0013EDCA: ldr       r3, [pc, #0xb0]
0x0013EDCC: add       r3, pc
0x0013EDCE: ldr       r3, [r3]
0x0013EDD0: cmp       r3, sb
0x0013EDD2: bne       #0x13edde
0x0013EDD4: ldr       r3, [pc, #0xa8]
0x0013EDD6: add       r3, pc
0x0013EDD8: ldr       r3, [r3]
0x0013EDDA: cmp       r3, r4
0x0013EDDC: beq       #0x13ee44
0x0013EDDE: movs      r0, #0x10
0x0013EDE0: blx       #0x11507c
0x0013EDE4: movs      r1, #0x84
0x0013EDE6: movs      r2, #0
0x0013EDE8: mov       r5, r0
0x0013EDEA: blx       #0x11dfe8
0x0013EDEE: movs      r0, #0x10
0x0013EDF0: blx       #0x11507c
0x0013EDF4: movs      r1, #0x85
0x0013EDF6: movs      r2, #0
0x0013EDF8: mov       r6, r0
0x0013EDFA: blx       #0x11dfe8
0x0013EDFE: mov       r1, sb
0x0013EE00: mov       r0, r5
0x0013EE02: blx       #0x11c488
0x0013EE06: mov       r1, r4
0x0013EE08: mov       r0, r6
0x0013EE0A: blx       #0x11c488
0x0013EE0E: add.w     r1, r7, #8
0x0013EE12: mov       r0, r8
0x0013EE14: str       r5, [r1, #-0x4]!
0x0013EE18: blx       #0x120d14
0x0013EE1C: add.w     r1, r7, #8
0x0013EE20: mov       r0, r8
0x0013EE22: str       r6, [r1, #-0x8]!
0x0013EE26: mov       r1, r7
0x0013EE28: blx       #0x120d14
0x0013EE2C: ldr       r3, [pc, #0x54]
0x0013EE2E: movs      r0, #1
0x0013EE30: add       r3, pc
0x0013EE32: str.w     sb, [r3]
0x0013EE36: ldr       r3, [pc, #0x50]
0x0013EE38: add       r3, pc
0x0013EE3A: str       r4, [r3]
0x0013EE3C: b         #0x13ee46
0x0013EE3E: mov       r0, r4
0x0013EE40: b         #0x13ee46
0x0013EE42: b         #0x13ee46
0x0013EE44: movs      r0, #0
0x0013EE46: add.w     r7, r7, #0xc
0x0013EE4A: mov       sp, r7
0x0013EE4C: pop.w     {r4, r5, r6, r7, r8, sb, pc}
0x0013EE50: mov       r0, r5
0x0013EE52: b         #0x13ee56
0x0013EE54: mov       r0, r6
0x0013EE56: blx       #0x11ab48
0x0013EE5A: blx       #0x11bb74
0x0013EE5E: mov       r0, r4
0x0013EE60: blx       #0x11539c
0x0013EE64: mov       sb, r0
0x0013EE66: mov       r0, r6
0x0013EE68: blx       #0x11539c
0x0013EE6C: movw      r3, #0xffff
0x0013EE70: cmp       r0, r3
0x0013EE72: mov       r4, r0
0x0013EE74: bhi       #0x13edac
0x0013EE76: b         #0x13edc6
0x0013EE78: movs      r0, r0
0x0013EE7A: movs      r0, r0
0x0013EE7C: strh      r0, [r1, #0x30]
0x0013EE7E: movs      r3, r1
0x0013EE80: strh      r2, [r2, #0x2c]
0x0013EE82: movs      r3, r1
0x0013EE84: strh      r4, [r4, #0x2c]
0x0013EE86: movs      r3, r1
0x0013EE88: strh      r0, [r6, #0x28]
0x0013EE8A: movs      r3, r1
```

#### `_ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` @ 0x13d8ae (62 bytes)

```asm
0x0013D8AE: push      {r3, r4, r7, lr}
0x0013D8B0: mov       r4, r0
0x0013D8B2: add       r7, sp, #0
0x0013D8B4: mov       r0, r1
0x0013D8B6: blx       #0x11b000
0x0013D8BA: cbz       r4, #0x13d8e4
0x0013D8BC: mov       r0, r4
0x0013D8BE: blx       #0x1159d0
0x0013D8C2: movw      r3, #0x1401
0x0013D8C6: cmp       r0, r3
0x0013D8C8: beq       #0x13d8d2
0x0013D8CA: movw      r3, #0x1e01
0x0013D8CE: cmp       r0, r3
0x0013D8D0: bne       #0x13d8e8
0x0013D8D2: mov       r0, r4
0x0013D8D4: blx       #0x117488
0x0013D8D8: sub.w     r1, r0, #3
0x0013D8DC: rsbs      r0, r1, #0
0x0013D8DE: adc.w     r0, r0, r1
0x0013D8E2: pop       {r3, r4, r7, pc}
0x0013D8E4: mov       r0, r4
0x0013D8E6: pop       {r3, r4, r7, pc}
0x0013D8E8: movs      r0, #0
0x0013D8EA: pop       {r3, r4, r7, pc}
```

#### `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0x125222 (114 bytes)

```asm
0x00125222: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x00125226: sub       sp, #0x28
0x00125228: cmp.w     r1, #-1
0x0012522C: add       r7, sp, #0
0x0012522E: mov       r5, r0
0x00125230: mov       sb, r1
0x00125232: mov       sl, r2
0x00125234: mov       r6, r3
0x00125236: ldr       r4, [r7, #0x48]
0x00125238: beq       #0x125284
0x0012523A: add.w     r8, r7, #0x20
0x0012523E: blx       #0x11c368
0x00125242: mov       r0, r8
0x00125244: mov       r1, sb
0x00125246: mov       r2, sl
0x00125248: blx       #0x11cb6c
0x0012524C: ldm.w     r8, {r1, r2}
0x00125250: mov       r3, r6
0x00125252: add.w     r0, r7, #0xc
0x00125256: blx       #0x11e364
0x0012525A: add.w     r1, r7, #0xc
0x0012525E: mov       r0, r7
0x00125260: blx       #0x11d81c
0x00125264: add.w     r0, r7, #0x18
0x00125268: mov       r1, r5
0x0012526A: mov       r2, r7
0x0012526C: blx       #0x118480
0x00125270: mov       r0, r5
0x00125272: blx       #0x120ccc
0x00125276: cbz       r4, #0x125288
0x00125278: mov       r0, r5
0x0012527A: mov       r1, r6
0x0012527C: mov       r2, r4
0x0012527E: blx       #0x118610
0x00125282: b         #0x12528a
0x00125284: movs      r0, #2
0x00125286: b         #0x12528a
0x00125288: mov       r0, r4
0x0012528A: add.w     r7, r7, #0x28
0x0012528E: mov       sp, r7
0x00125290: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
```

#### `_ZN12SCALARDAEMON15SystemModelInfoC2EPNS_11SystemModelERKNS0_17InstanceParameterE` @ 0x13ac30 (108 bytes)

```asm
0x0013AC30: push.w    {r4, r5, r6, r7, r8, lr}
0x0013AC34: add       r7, sp, #0
0x0013AC36: ldr       r6, [pc, #0x5c]
0x0013AC38: mov       r4, r0
0x0013AC3A: mov       r5, r2
0x0013AC3C: mov       r8, r1
0x0013AC3E: blx       #0x116030
0x0013AC42: ldr       r3, [pc, #0x54]
0x0013AC44: add       r6, pc
0x0013AC46: ldr       r3, [r6, r3]
0x0013AC48: movs      r6, #0
0x0013AC4A: adds      r3, #8
0x0013AC4C: stm.w     r4, {r3, r8}
0x0013AC50: ldr       r3, [r5]
0x0013AC52: add.w     r8, r4, #0x18
0x0013AC56: mov       r0, r8
0x0013AC58: str       r3, [r4, #8]
0x0013AC5A: ldr       r3, [r5, #4]
0x0013AC5C: str       r3, [r4, #0xc]
0x0013AC5E: ldrb      r3, [r5, #8]
0x0013AC60: strb      r3, [r4, #0x10]
0x0013AC62: ldr       r3, [r5, #0xc]
0x0013AC64: str       r3, [r4, #0x14]
0x0013AC66: blx       #0x11bbdc
0x0013AC6A: b         #0x13ac74
0x0013AC6C: mov       r0, r4
0x0013AC6E: blx       #0x11c67c
0x0013AC72: adds      r6, #0xc
0x0013AC74: ldr       r3, [r5, #0x10]
0x0013AC76: adds      r1, r3, r6
0x0013AC78: ldr       r3, [r3, r6]
0x0013AC7A: cmp       r3, #0
0x0013AC7C: bne       #0x13ac6c
0x0013AC7E: mov       r0, r4
0x0013AC80: pop.w     {r4, r5, r6, r7, r8, pc}
0x0013AC84: mov       r0, r8
0x0013AC86: blx       #0x116b0c
0x0013AC8A: mov       r0, r4
0x0013AC8C: blx       #0x118780
0x0013AC90: blx       #0x11bb74
0x0013AC94: strh      r0, [r4, #0xe]
0x0013AC96: movs      r2, r1
0x0013AC98: cmn       r4, r7
0x0013AC9A: movs      r0, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList` @ 0x123574 (66 bytes)

```asm
0x00123574: push      {r4, r5, r7, lr}
0x00123576: sub       sp, #0x10
0x00123578: add       r7, sp, #8
0x0012357A: mov       r4, r0
0x0012357C: mov       r5, r3
0x0012357E: ldr       r0, [r0]
0x00123580: adds      r3, r7, #4
0x00123582: blx       #0x11ec78
0x00123586: mov       r2, r0
0x00123588: cbnz      r0, #0x1235ac
0x0012358A: ldr       r1, [r7, #4]
0x0012358C: cmp.w     r1, #-1
0x00123590: beq       #0x1235ac
0x00123592: mov       r3, r2
0x00123594: str       r0, [sp]
0x00123596: str       r0, [sp, #4]
0x00123598: uxth      r1, r1
0x0012359A: movs      r0, #3
0x0012359C: blx       #0x11cd98
0x001235A0: mov       r2, r5
0x001235A2: mov       r0, r4
0x001235A4: ldr       r1, [r7, #4]
0x001235A6: blx       #0x119728
0x001235AA: mov       r2, r0
0x001235AC: mov       r0, r2
0x001235AE: add.w     r7, r7, #8
0x001235B2: mov       sp, r7
0x001235B4: pop       {r4, r5, r7, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcher15dispatchSDEventENS_11SD_EVENT_IDEPK9ParamList` @ 0x1234fa (122 bytes)

```asm
0x001234FA: push.w    {r4, r5, r6, r7, r8, lr}
0x001234FE: sub       sp, #8
0x00123500: mov       r8, r0
0x00123502: add       r7, sp, #0
0x00123504: mov       r6, r1
0x00123506: ldr       r0, [r0]
0x00123508: mov       r5, r2
0x0012350A: blx       #0x120108
0x0012350E: mov       r4, r0
0x00123510: cbz       r0, #0x123550
0x00123512: adds      r0, r7, #4
0x00123514: blx       #0x11ed24
0x00123518: mov       r0, r4
0x0012351A: blx       #0x11f558
0x0012351E: str       r0, [r7, #4]
0x00123520: b         #0x12353c
0x00123522: adds      r0, r7, #4
0x00123524: blx       #0x11aff4
0x00123528: ldr       r0, [r0]
0x0012352A: cbz       r0, #0x123536
0x0012352C: ldr       r3, [r0]
0x0012352E: mov       r1, r6
0x00123530: mov       r2, r5
0x00123532: ldr       r3, [r3, #8]
0x00123534: blx       r3
0x00123536: adds      r0, r7, #4
0x00123538: blx       #0x11cd74
0x0012353C: mov       r0, r4
0x0012353E: blx       #0x120264
0x00123542: mov       r1, r7
0x00123544: str       r0, [r7]
0x00123546: adds      r0, r7, #4
0x00123548: blx       #0x114eac
0x0012354C: cmp       r0, #0
0x0012354E: bne       #0x123522
0x00123550: ldr.w     r0, [r8]
0x00123554: blx       #0x120ccc
0x00123558: blx       #0x121438
0x0012355C: blx       #0x11ef78
0x00123560: mov       r1, r6
0x00123562: mov       r2, r5
0x00123564: blx       #0x1182d4
0x00123568: movs      r0, #0
0x0012356A: add.w     r7, r7, #8
0x0012356E: mov       sp, r7
0x00123570: pop.w     {r4, r5, r6, r7, r8, pc}
```

#### `_ZNK12SCALARDAEMON15EventDispatcher19showSDComEventStateEv` @ 0x123794 (136 bytes)

```asm
0x00123794: push      {r4, r7, lr}
0x00123796: sub       sp, #0xc
0x00123798: mov       r4, r0
0x0012379A: add       r7, sp, #0
0x0012379C: movs      r0, #0xa
0x0012379E: blx       #0x118d48
0x001237A2: ldr       r0, [pc, #0x68]
0x001237A4: adds      r4, #4
0x001237A6: add       r0, pc
0x001237A8: blx       #0x117f78
0x001237AC: mov       r0, r4
0x001237AE: blx       #0x11a118
0x001237B2: mov       r1, r0
0x001237B4: ldr       r0, [pc, #0x58]
0x001237B6: add       r0, pc
0x001237B8: blx       #0x1178d8
0x001237BC: ldr       r0, [pc, #0x54]
0x001237BE: add       r0, pc
0x001237C0: blx       #0x117f78
0x001237C4: adds      r0, r7, #4
0x001237C6: blx       #0x119e7c
0x001237CA: mov       r0, r4
0x001237CC: blx       #0x115a30
0x001237D0: str       r0, [r7, #4]
0x001237D2: b         #0x1237ee
0x001237D4: adds      r0, r7, #4
0x001237D6: blx       #0x119854
0x001237DA: ldr       r0, [r0]
0x001237DC: blx       #0x116d50
0x001237E0: ldr       r0, [pc, #0x34]
0x001237E2: add       r0, pc
0x001237E4: blx       #0x117f78
0x001237E8: adds      r0, r7, #4
0x001237EA: blx       #0x11d47c
0x001237EE: mov       r0, r4
0x001237F0: blx       #0x1207a0
0x001237F4: mov       r1, r7
0x001237F6: str       r0, [r7]
0x001237F8: adds      r0, r7, #4
0x001237FA: blx       #0x11f964
0x001237FE: cmp       r0, #0
0x00123800: bne       #0x1237d4
0x00123802: add.w     r7, r7, #0xc
0x00123806: mov       sp, r7
0x00123808: pop       {r4, r7, pc}
0x0012380A: nop       
0x0012380C: lsls      r2, r7, #0x1e
0x0012380E: movs      r6, r0
0x00123810: lsls      r0, r4, #0x1f
0x00123812: movs      r6, r0
0x00123814: lsls      r4, r4, #0x1d
0x00123816: movs      r0, r1
0x00123818: lsls      r0, r0, #0x1d
0x0012381A: movs      r0, r1
```

#### `_ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv` @ 0x121794 (8 bytes)

```asm
0x00121794: push      {r7, lr}
0x00121796: add       r7, sp, #0
0x00121798: ldr       r0, [r0]
0x0012179A: pop       {r7, pc}
```

#### `_ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` @ 0x141570 (224 bytes)

```asm
0x00141570: push.w    {r4, r5, r6, r7, r8, lr}
0x00141574: sub       sp, #8
0x00141576: mov       r4, r0
0x00141578: add       r7, sp, #0
0x0014157A: mov       r0, r2
0x0014157C: mov       r8, r2
0x0014157E: blx       #0x11b000
0x00141582: movw      r3, #0x131a
0x00141586: cmp       r4, r3
0x00141588: beq       #0x14158e
0x0014158A: cmp       r4, #2
0x0014158C: bne       #0x141632
0x0014158E: blx       #0x121438
0x00141592: blx       #0x11e984
0x00141596: movw      r1, #0x1454
0x0014159A: mov       r6, r0
0x0014159C: blx       #0x11d8ec
0x001415A0: mov       r4, r0
0x001415A2: cmp       r0, #0
0x001415A4: beq       #0x141636
0x001415A6: ldr       r3, [r0]
0x001415A8: ldr       r3, [r3, #0xc]
0x001415AA: blx       r3
0x001415AC: mov       r0, r4
0x001415AE: blx       #0x11ae18
0x001415B2: cmp       r0, #0
0x001415B4: beq       #0x141638
0x001415B6: mov       r0, r6
0x001415B8: movw      r1, #0x1455
0x001415BC: blx       #0x11d8ec
0x001415C0: mov       r5, r0
0x001415C2: cmp       r0, #0
0x001415C4: beq       #0x141638
0x001415C6: ldr       r3, [r0]
0x001415C8: ldr       r3, [r3, #0xc]
0x001415CA: blx       r3
0x001415CC: mov       r0, r5
0x001415CE: blx       #0x11ae18
0x001415D2: cbz       r0, #0x141638
0x001415D4: movs      r0, #0x10
0x001415D6: blx       #0x11507c
0x001415DA: movs      r1, #0x38
0x001415DC: movs      r2, #0
0x001415DE: mov       r6, r0
0x001415E0: blx       #0x11dfe8
0x001415E4: mov       r0, r4
0x001415E6: blx       #0x11a13c
0x001415EA: mov       r1, r0
0x001415EC: mov       r0, r6
0x001415EE: blx       #0x11c488
0x001415F2: add.w     r1, r7, #8
0x001415F6: mov       r0, r8
0x001415F8: str       r6, [r1, #-0x4]!
0x001415FC: blx       #0x120d14
0x00141600: movs      r0, #0x10
0x00141602: blx       #0x11507c
0x00141606: movs      r1, #0x39
0x00141608: movs      r2, #0
0x0014160A: mov       r4, r0
0x0014160C: blx       #0x11dfe8
0x00141610: mov       r0, r5
0x00141612: blx       #0x11a13c
0x00141616: mov       r1, r0
0x00141618: mov       r0, r4
0x0014161A: blx       #0x11c488
0x0014161E: add.w     r1, r7, #8
0x00141622: mov       r0, r8
0x00141624: str       r4, [r1, #-0x8]!
0x00141628: mov       r1, r7
0x0014162A: blx       #0x120d14
0x0014162E: movs      r0, #1
0x00141630: b         #0x141638
0x00141632: movs      r0, #0
0x00141634: b         #0x141638
0x00141636: b         #0x141638
0x00141638: add.w     r7, r7, #8
0x0014163C: mov       sp, r7
0x0014163E: pop.w     {r4, r5, r6, r7, r8, pc}
0x00141642: mov       r0, r6
0x00141644: b         #0x141648
0x00141646: mov       r0, r4
0x00141648: blx       #0x11ab48
0x0014164C: blx       #0x11bb74
```

#### `_ZN12SCALARDAEMON16SystemModelGroupC1Ev` @ 0x139de4 (64 bytes)

```asm
0x00139DE4: push      {r3, r4, r5, r6, r7, lr}
0x00139DE6: add       r7, sp, #0
0x00139DE8: ldr       r4, [pc, #0x30]
0x00139DEA: mov       r6, r0
0x00139DEC: movs      r5, #0
0x00139DEE: blx       #0x11f080
0x00139DF2: add       r4, pc
0x00139DF4: b         #0x139dfe
0x00139DF6: mov       r0, r6
0x00139DF8: blx       #0x114f18
0x00139DFC: adds      r5, #1
0x00139DFE: ldr       r3, [pc, #0x20]
0x00139E00: lsls      r2, r5, #4
0x00139E02: ldr       r3, [r4, r3]
0x00139E04: adds      r1, r2, r3
0x00139E06: ldr       r3, [r2, r3]
0x00139E08: cmp.w     r3, #-1
0x00139E0C: bne       #0x139df6
0x00139E0E: mov       r0, r6
0x00139E10: pop       {r3, r4, r5, r6, r7, pc}
0x00139E12: mov       r0, r6
0x00139E14: blx       #0x11cd68
0x00139E18: blx       #0x11bb74
0x00139E1C: str       r0, [sp, #0xc8]
0x00139E1E: movs      r2, r1
0x00139E20: cmn       r4, r1
0x00139E22: movs      r0, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE` @ 0x123d26 (150 bytes)

```asm
0x00123D26: push.w    {r4, r5, r6, r7, r8, lr}
0x00123D2A: sub       sp, #0x18
0x00123D2C: mov       r4, r0
0x00123D2E: add       r7, sp, #0
0x00123D30: mov       r6, r1
0x00123D32: add.w     r5, r4, #0xc
0x00123D36: blx       #0x11d6f0
0x00123D3A: add.w     r0, r7, #0x14
0x00123D3E: blx       #0x11d708
0x00123D42: mov       r0, r5
0x00123D44: blx       #0x11e190
0x00123D48: add.w     r1, r7, #0x10
0x00123D4C: str       r0, [r7, #0x10]
0x00123D4E: add.w     r0, r7, #0xc
0x00123D52: blx       #0x11512c
0x00123D56: ldr       r3, [r7, #0xc]
0x00123D58: str       r3, [r7, #0x14]
0x00123D5A: b         #0x123d88
0x00123D5C: add.w     r0, r7, #0x14
0x00123D60: blx       #0x11bc00
0x00123D64: ldr       r0, [r0]
0x00123D66: blx       #0x117b18
0x00123D6A: cmp       r0, r6
0x00123D6C: bne       #0x123d80
0x00123D6E: mov       r0, r4
0x00123D70: blx       #0x120460
0x00123D74: add.w     r0, r7, #0x14
0x00123D78: blx       #0x11bc00
0x00123D7C: ldr       r0, [r0]
0x00123D7E: b         #0x123db2
0x00123D80: add.w     r0, r7, #0x14
0x00123D84: blx       #0x11a56c
0x00123D88: mov       r0, r5
0x00123D8A: blx       #0x12060c
0x00123D8E: add.w     r1, r7, #8
0x00123D92: str       r0, [r7, #8]
0x00123D94: adds      r0, r7, #4
0x00123D96: blx       #0x11512c
0x00123D9A: add.w     r0, r7, #0x14
0x00123D9E: adds      r1, r7, #4
0x00123DA0: blx       #0x11606c
0x00123DA4: mov       r8, r0
0x00123DA6: cmp       r0, #0
0x00123DA8: bne       #0x123d5c
0x00123DAA: mov       r0, r4
0x00123DAC: blx       #0x120460
0x00123DB0: mov       r0, r8
0x00123DB2: add.w     r7, r7, #0x18
0x00123DB6: mov       sp, r7
0x00123DB8: pop.w     {r4, r5, r6, r7, r8, pc}
```

#### `_ZN12SCALARDAEMON15EventDispatcherD1Ev` @ 0x12403a (70 bytes)

```asm
0x0012403A: push      {r4, r5, r7, lr}
0x0012403C: add       r7, sp, #0
0x0012403E: mov       r5, r0
0x00124040: blx       #0x11cfe8
0x00124044: ldr       r4, [r5]
0x00124046: cbz       r4, #0x124054
0x00124048: mov       r0, r4
0x0012404A: blx       #0x117aa8
0x0012404E: mov       r0, r4
0x00124050: blx       #0x11ab48
0x00124054: add.w     r0, r5, #0x14
0x00124058: blx       #0x11b4f0
0x0012405C: add.w     r0, r5, #0xc
0x00124060: blx       #0x11c2f4
0x00124064: adds      r0, r5, #4
0x00124066: blx       #0x119d8c
0x0012406A: mov       r0, r5
0x0012406C: pop       {r4, r5, r7, pc}
0x0012406E: add.w     r0, r5, #0xc
0x00124072: blx       #0x11c2f4
0x00124076: adds      r0, r5, #4
0x00124078: blx       #0x119d8c
0x0012407C: blx       #0x11bb74
```

#### `_ZN12SCALARDAEMON22SDComEventGroupElementC2EPNS_15SDComEventGroupEPKcRKNS_10SDComEvent17InstanceParameterE` @ 0x1445d8 (56 bytes)

```asm
0x001445D8: push.w    {r4, r5, r6, r7, r8, lr}
0x001445DC: mov       r6, r1
0x001445DE: add       r7, sp, #0
0x001445E0: mov       r1, r3
0x001445E2: ldr       r5, [pc, #0x24]
0x001445E4: mov       r4, r0
0x001445E6: mov       r8, r2
0x001445E8: blx       #0x1213a0
0x001445EC: ldr       r3, [pc, #0x1c]
0x001445EE: add       r5, pc
0x001445F0: mov       r0, r4
0x001445F2: ldr       r3, [r5, r3]
0x001445F4: str       r6, [r4, #0x4c]
0x001445F6: add.w     r2, r3, #8
0x001445FA: str.w     r8, [r4, #0x50]
0x001445FE: adds      r3, #0x24
0x00144600: str       r2, [r4]
0x00144602: str       r3, [r4, #4]
0x00144604: pop.w     {r4, r5, r6, r7, r8, pc}
```

#### `_ZN12SCALARDAEMON10SDComEventC1ERKNS0_17InstanceParameterE` @ 0x147008 (288 bytes)

```asm
0x00147008: push.w    {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x0014700C: mov       r5, r0
0x0014700E: sub       sp, #0x14
0x00147010: add.w     fp, r5, #4
0x00147014: add       r7, sp, #0
0x00147016: mov       r4, r1
0x00147018: ldr       r6, [pc, #0x104]
0x0014701A: blx       #0x116030
0x0014701E: mov       r0, fp
0x00147020: blx       #0x119ea0
0x00147024: ldr       r3, [pc, #0xfc]
0x00147026: add       r6, pc
0x00147028: add.w     sl, r5, #0x24
0x0014702C: add.w     sb, r5, #0x2c
0x00147030: ldr       r3, [r6, r3]
0x00147032: add.w     r2, r3, #8
0x00147036: adds      r3, #0x24
0x00147038: str       r3, [r5, #4]
0x0014703A: ldr       r3, [r4, #4]
0x0014703C: str       r2, [r5]
0x0014703E: str       r3, [r5, #8]
0x00147040: ldr       r3, [r4, #0xc]
0x00147042: str       r3, [r5, #0xc]
0x00147044: ldr       r3, [r4, #0x14]
0x00147046: str       r3, [r5, #0x10]
0x00147048: ldr       r3, [r4]
0x0014704A: str       r3, [r5, #0x14]
0x0014704C: ldrb      r3, [r4, #0x18]
0x0014704E: strb      r3, [r5, #0x18]
0x00147050: add.w     r3, r5, #0x1c
0x00147054: mov       r0, r3
0x00147056: str       r3, [r7, #4]
0x00147058: blx       #0x116ba8
0x0014705C: mov       r0, sl
0x0014705E: blx       #0x116cc8
0x00147062: mov       r0, sb
0x00147064: blx       #0x11ef60
0x00147068: add.w     r0, r5, #0x34
0x0014706C: movs      r1, #0
0x0014706E: blx       #0x115224
0x00147072: mov       r0, r5
0x00147074: blx       #0x11b554
0x00147078: blx       #0x121438
0x0014707C: mov       r8, r0
0x0014707E: blx       #0x11e738
0x00147082: mov       r6, r0
0x00147084: cbz       r0, #0x14708c
0x00147086: blx       #0x11f36c
0x0014708A: mov       r6, r0
0x0014708C: mov       r0, r8
0x0014708E: blx       #0x11e984
0x00147092: str       r0, [r7]
0x00147094: cbz       r6, #0x1470c4
0x00147096: ldr       r3, [r4, #8]
0x00147098: cbz       r3, #0x1470c4
0x0014709A: mov.w     r8, #0
0x0014709E: b         #0x1470b8
0x001470A0: mov       r0, r6
0x001470A2: mov       r2, r5
0x001470A4: str       r1, [r7, #0xc]
0x001470A6: blx       #0x118610
0x001470AA: mov       r0, sl
0x001470AC: add.w     r1, r7, #0xc
0x001470B0: blx       #0x117b70
0x001470B4: add.w     r8, r8, #4
0x001470B8: ldr       r3, [r4, #8]
0x001470BA: ldr.w     r1, [r3, r8]
0x001470BE: cmp.w     r1, #-1
0x001470C2: bne       #0x1470a0
0x001470C4: ldr       r3, [r4, #0x10]
0x001470C6: cbz       r3, #0x1470f0
0x001470C8: movs      r6, #0
0x001470CA: b         #0x1470e8
0x001470CC: ldr       r0, [r7]
0x001470CE: str       r1, [r7, #8]
0x001470D0: blx       #0x11d8ec
0x001470D4: cbz       r0, #0x1470e6
0x001470D6: mov       r1, fp
0x001470D8: blx       #0x115de0
0x001470DC: mov       r0, sb
0x001470DE: add.w     r1, r7, #8
0x001470E2: blx       #0x120a5c
0x001470E6: adds      r6, #4
0x001470E8: ldr       r3, [r4, #0x10]
0x001470EA: ldr       r1, [r3, r6]
0x001470EC: cmp       r1, #0
0x001470EE: bne       #0x1470cc
0x001470F0: mov       r0, r5
0x001470F2: add.w     r7, r7, #0x14
0x001470F6: mov       sp, r7
0x001470F8: pop.w     {r4, r5, r6, r7, r8, sb, sl, fp, pc}
0x001470FC: mov       r0, sb
0x001470FE: blx       #0x118420
0x00147102: mov       r0, sl
0x00147104: blx       #0x11f2b4
0x00147108: ldr       r0, [r7, #4]
0x0014710A: blx       #0x1191c8
0x0014710E: adds      r0, r5, #4
0x00147110: blx       #0x116b9c
0x00147114: mov       r0, r5
0x00147116: blx       #0x118780
0x0014711A: blx       #0x11bb74
0x0014711E: nop       
0x00147120: pop       {r1, r2, r3, r4, r5, r6, r7, pc}
0x00147122: movs      r1, r1
0x00147124: ldr       r0, [pc, #0x190]
0x00147126: movs      r0, r0
```

#### `_ZN12SCALARDAEMON15EventDispatcher21deleteSDComEventGroupEv` @ 0x123a76 (114 bytes)

```asm
0x00123A76: push      {r4, r5, r6, r7, lr}
0x00123A78: sub       sp, #0x14
0x00123A7A: add       r7, sp, #0
0x00123A7C: mov       r5, r0
0x00123A7E: blx       #0x11d6f0
0x00123A82: add.w     r0, r7, #0xc
0x00123A86: blx       #0x11f720
0x00123A8A: b         #0x123ab8
0x00123A8C: mov       r0, r4
0x00123A8E: blx       #0x11e190
0x00123A92: add.w     r3, r7, #0x10
0x00123A96: str       r0, [r3, #-0x4]!
0x00123A9A: mov       r0, r3
0x00123A9C: blx       #0x118474
0x00123AA0: ldr       r6, [r0]
0x00123AA2: cbz       r6, #0x123ab0
0x00123AA4: mov       r0, r6
0x00123AA6: blx       #0x119238
0x00123AAA: mov       r0, r6
0x00123AAC: blx       #0x11ab48
0x00123AB0: mov       r0, r4
0x00123AB2: ldr       r1, [r7, #0xc]
0x00123AB4: blx       #0x1171a8
0x00123AB8: add.w     r4, r5, #0xc
0x00123ABC: mov       r0, r4
0x00123ABE: blx       #0x11e190
0x00123AC2: str       r0, [r7, #8]
0x00123AC4: mov       r0, r4
0x00123AC6: blx       #0x12060c
0x00123ACA: adds      r1, r7, #4
0x00123ACC: str       r0, [r7, #4]
0x00123ACE: add.w     r0, r7, #8
0x00123AD2: blx       #0x11ab54
0x00123AD6: cmp       r0, #0
0x00123AD8: bne       #0x123a8c
0x00123ADA: mov       r0, r5
0x00123ADC: blx       #0x120460
0x00123AE0: add.w     r7, r7, #0x14
0x00123AE4: mov       sp, r7
0x00123AE6: pop       {r4, r5, r6, r7, pc}
```

#### `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE` @ 0x1252b0 (36 bytes)

```asm
0x001252B0: push.w    {r4, r5, r6, r7, r8, lr}
0x001252B4: add       r7, sp, #0
0x001252B6: mov       r4, r0
0x001252B8: mov       r0, r1
0x001252BA: mov       r1, r2
0x001252BC: mov       r6, r3
0x001252BE: ldr       r5, [r7, #0x18]
0x001252C0: blx       #0x1184ac
0x001252C4: mov       r2, r6
0x001252C6: mov       r3, r5
0x001252C8: mov       r1, r0
0x001252CA: mov       r0, r4
0x001252CC: pop.w     {r4, r5, r6, r7, r8, lr}
0x001252D0: b.w       #0x11b514
```

### Direct callers of target functions

### Dynamic relocations to model/event symbols
- .rel.dyn 0x1dc084 -> `_ZTIN12SCALARDAEMON15SystemModelInfoE` (type 2)
- .rel.dyn 0x1dc088 -> `_ZN12SCALARDAEMON15SystemModelInfoD1Ev` (type 2)
- .rel.dyn 0x1dc08c -> `_ZN12SCALARDAEMON15SystemModelInfoD0Ev` (type 2)
- .rel.dyn 0x1dc090 -> `_ZN12SCALARDAEMON15SystemModelInfo11notifyEventENS_11SD_EVENT_IDEPK9ParamList` (type 2)
- .rel.dyn 0x1dc09c -> `_ZTSN12SCALARDAEMON15SystemModelInfoE` (type 2)
- .rel.dyn 0x1dc0a8 -> `_ZTSN12SCALARDAEMON11SystemModelE` (type 2)
- .rel.dyn 0x1dc0b4 -> `_ZTIN12SCALARDAEMON11SystemModelE` (type 2)
- .rel.dyn 0x1dc0b8 -> `_ZN12SCALARDAEMON11SystemModelD1Ev` (type 2)
- .rel.dyn 0x1dc0bc -> `_ZN12SCALARDAEMON11SystemModelD0Ev` (type 2)
- .rel.dyn 0x1dc0c0 -> `_ZN12SCALARDAEMON11SystemModel11notifyEventENS_11SD_EVENT_IDEPK9ParamList` (type 2)
- .rel.dyn 0x1dc12c -> `_ZTIN12SCALARDAEMON22SDComEventGroupElementE` (type 2)
- .rel.dyn 0x1dc148 -> `_ZTIN12SCALARDAEMON22SDComEventGroupElementE` (type 2)
- .rel.dyn 0x1dc130 -> `_ZN12SCALARDAEMON22SDComEventGroupElementD1Ev` (type 2)
- .rel.dyn 0x1dc134 -> `_ZN12SCALARDAEMON22SDComEventGroupElementD0Ev` (type 2)
- .rel.dyn 0x1dc138 -> `_ZN12SCALARDAEMON22SDComEventGroupElement11notifyEventENS_11SD_EVENT_IDEPK9ParamList` (type 2)
- .rel.dyn 0x1dc13c -> `_ZN12SCALARDAEMON22SDComEventGroupElement6notifyEPNS_14ParameterEntryE` (type 2)
- .rel.dyn 0x1dc140 -> `_ZN12SCALARDAEMON22SDComEventGroupElement11notifyEventENS_11SD_EVENT_IDEjPK9ParamList` (type 2)
- .rel.dyn 0x1dc14c -> `_ZThn4_N12SCALARDAEMON22SDComEventGroupElementD1Ev` (type 2)
- .rel.dyn 0x1dc150 -> `_ZThn4_N12SCALARDAEMON22SDComEventGroupElementD0Ev` (type 2)
- .rel.dyn 0x1dc154 -> `_ZThn4_N12SCALARDAEMON22SDComEventGroupElement6notifyEPNS_14ParameterEntryE` (type 2)
- .rel.dyn 0x1dc15c -> `_ZTSN12SCALARDAEMON22SDComEventGroupElementE` (type 2)
- .rel.dyn 0x1dc160 -> `_ZTIN12SCALARDAEMON10SDComEventE` (type 2)
- .rel.dyn 0x1dc16c -> `_ZTIN12SCALARDAEMON10SDComEventE` (type 2)
- .rel.dyn 0x1dc188 -> `_ZTIN12SCALARDAEMON10SDComEventE` (type 2)
- .rel.dyn 0x1dc170 -> `_ZN12SCALARDAEMON10SDComEventD1Ev` (type 2)
- .rel.dyn 0x1dc174 -> `_ZN12SCALARDAEMON10SDComEventD0Ev` (type 2)
- .rel.dyn 0x1dc178 -> `_ZN12SCALARDAEMON10SDComEvent11notifyEventENS_11SD_EVENT_IDEPK9ParamList` (type 2)
- .rel.dyn 0x1dc17c -> `_ZN12SCALARDAEMON10SDComEvent6notifyEPNS_14ParameterEntryE` (type 2)
- .rel.dyn 0x1dc180 -> `_ZN12SCALARDAEMON10SDComEvent11notifyEventENS_11SD_EVENT_IDEjPK9ParamList` (type 2)
- .rel.dyn 0x1dc18c -> `_ZThn4_N12SCALARDAEMON10SDComEventD1Ev` (type 2)
- .rel.dyn 0x1dc190 -> `_ZThn4_N12SCALARDAEMON10SDComEventD0Ev` (type 2)
- .rel.dyn 0x1dc194 -> `_ZThn4_N12SCALARDAEMON10SDComEvent6notifyEPNS_14ParameterEntryE` (type 2)
- .rel.dyn 0x1dc19c -> `_ZTSN12SCALARDAEMON10SDComEventE` (type 2)
- .rel.dyn 0x1e7124 -> `_ZTVN12SCALARDAEMON15SystemModelInfoE` (type 21)
- .rel.dyn 0x1e7230 -> `_ZTVN12SCALARDAEMON11SystemModelE` (type 21)
- .rel.dyn 0x1e7610 -> `_ZTVN12SCALARDAEMON22SDComEventGroupElementE` (type 21)
- .rel.dyn 0x1e768c -> `_ZTVN12SCALARDAEMON10SDComEventE` (type 21)
- .rel.dyn 0x1f5d64 -> `_ZN12SCALARDAEMON26CameraEventFocusModeInitCbEv` (type 2)
- .rel.dyn 0x1f5d68 -> `_ZN12SCALARDAEMON29CameraEventFocusModeEventListE` (type 2)
- .rel.dyn 0x1f5d6c -> `_ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (type 2)
- .rel.dyn 0x1f5d84 -> `_ZN12SCALARDAEMON30CameraEventAutoFocusModeInitCbEv` (type 2)
- .rel.dyn 0x1f5d88 -> `_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE` (type 2)
- .rel.dyn 0x1f5d8c -> `_ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (type 2)
- .rel.dyn 0x1f5e50 -> `_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE` (type 2)
- .rel.dyn 0x1f5e54 -> `_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (type 2)
- .rel.dyn 0x1f6250 -> `_ZN12SCALARDAEMON25CameraEventFocusParamListE` (type 2)
- .rel.dyn 0x1f6254 -> `_ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (type 2)
- .rel.dyn 0x1f634c -> `_ZN12SCALARDAEMON30CameraEventFocusStartParamListE` (type 2)
- .rel.dyn 0x1f6350 -> `_ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (type 2)
- .rel.dyn 0x1f6360 -> `_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE` (type 2)
- .rel.dyn 0x1f6364 -> `_ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (type 2)
- .rel.dyn 0x1f653c -> `_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE` (type 2)
- .rel.dyn 0x1f6540 -> `_ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (type 2)
- .rel.dyn 0x1f66dc -> `_ZN12SCALARDAEMON30CameraEventFocusAreaInfoInitCbEv` (type 2)
- .rel.dyn 0x1f66e0 -> `_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE` (type 2)
- .rel.dyn 0x1f66e4 -> `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (type 2)
- .rel.dyn 0x1f66e8 -> `_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE` (type 2)
- .rel.dyn 0x1f66ec -> `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (type 2)
- .rel.dyn 0x1f67d8 -> `_ZN12SCALARDAEMON30CameraEventFocusPositionInitCbEv` (type 2)
- .rel.dyn 0x1f67dc -> `_ZN12SCALARDAEMON33CameraEventFocusPositionEventListE` (type 2)
- .rel.dyn 0x1f67e0 -> `_ZN12SCALARDAEMON31CameraEventFocusPositionEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (type 2)
- .rel.plt 0x1e2e48 -> `_ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON10SDComEventEEE8allocateEjPKv` (type 22)
- .rel.plt 0x1e2ea0 -> `_ZN12SCALARDAEMON16SystemModelGroup11createModelERKNS_11SystemModel17InstanceParameterE` (type 22)
- .rel.plt 0x1e2ec4 -> `_ZNKSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE4findERS6_` (type 22)
- .rel.plt 0x1e2ee8 -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE12_Vector_implC1Ev` (type 22)
- .rel.plt 0x1e2f04 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE15_M_destroy_nodeEPSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1e2f08 -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE7_M_initEv` (type 22)
- .rel.plt 0x1e2f44 -> `_ZN12SCALARDAEMON15SDComEventGroup4lockEv` (type 22)
- .rel.plt 0x1e2f48 -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1ERKSt14_List_iteratorIS2_E` (type 22)
- .rel.plt 0x1e2f50 -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE13_M_insert_auxEN9__gnu_cxx17__normal_iteratorIPS2_S4_EERKS2_` (type 22)
- .rel.plt 0x1e2f7c -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE5eraseESt17_Rb_tree_iteratorIS7_E` (type 22)
- .rel.plt 0x1e2f8c -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_S_rightEPSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e3040 -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE3endEv` (type 22)
- .rel.plt 0x1e3048 -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EED2Ev` (type 22)
- .rel.plt 0x1e3050 -> `_ZNK12SCALARDAEMON11SystemModel10getModelIdEv` (type 22)
- .rel.plt 0x1e3078 -> `_ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON22SDComEventGroupElementEE8allocateEjPKv` (type 22)
- .rel.plt 0x1e30e0 -> `_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList` (type 22)
- .rel.plt 0x1e30e8 -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEEC1Ev` (type 22)
- .rel.plt 0x1e30fc -> `_ZN12SCALARDAEMON15SDComEventGroup19registerParameterIdEN15ScalarDaemonMsg12MSG_PARAM_IDE` (type 22)
- .rel.plt 0x1e3138 -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE5eraseESt14_List_iteratorIS2_E` (type 22)
- .rel.plt 0x1e3168 -> `_ZN12SCALARDAEMON15EventDispatcher16createSDComEventEv` (type 22)
- .rel.plt 0x1e3178 -> `_ZSt23__copy_move_backward_a2ILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_` (type 22)
- .rel.plt 0x1e31ec -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEC1EPSt15_List_node_base` (type 22)
- .rel.plt 0x1e3238 -> `_ZNKSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE5beginEv` (type 22)
- .rel.plt 0x1e3240 -> `_ZN12SCALARDAEMON15SystemModelInfo24registerParameterEntriesEv` (type 22)
- .rel.plt 0x1e3244 -> `_ZNKSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEdeEv` (type 22)
- .rel.plt 0x1e3318 -> `_ZN12SCALARDAEMON15EventDispatcher23releaseAllEventDispatchEj` (type 22)
- .rel.plt 0x1e335c -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE5beginEv` (type 22)
- .rel.plt 0x1e3380 -> `_ZNK9__gnu_cxx17__normal_iteratorIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEE4baseEv` (type 22)
- .rel.plt 0x1e3394 -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEneERKS6_` (type 22)
- .rel.plt 0x1e33bc -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE19_M_get_Tp_allocatorEv` (type 22)
- .rel.plt 0x1e33c8 -> `_ZN12SCALARDAEMON22SDComEventGroupElementC1EPNS_15SDComEventGroupEPKcRKNS_10SDComEvent17InstanceParameterE` (type 22)
- .rel.plt 0x1e33d4 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EEC1Ev` (type 22)
- .rel.plt 0x1e33e8 -> `_ZN9__gnu_cxx13new_allocatorISt13_Rb_tree_nodeISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS3_11SystemModelEEEE10deallocateEPS9_j` (type 22)
- .rel.plt 0x1e3440 -> `_ZNKSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEneERKS3_` (type 22)
- .rel.plt 0x1e344c -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE8_M_clearEv` (type 22)
- .rel.plt 0x1e34d4 -> `_ZN12SCALARDAEMON15EventDispatcher20releaseEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE` (type 22)
- .rel.plt 0x1e34dc -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE5beginEv` (type 22)
- .rel.plt 0x1e34f4 -> `_ZNK12SCALARDAEMON11SystemModel18showModelInfoStateEj` (type 22)
- .rel.plt 0x1e34f8 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE5beginEv` (type 22)
- .rel.plt 0x1e350c -> `_ZNKSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE4sizeEv` (type 22)
- .rel.plt 0x1e352c -> `_ZNK12SCALARDAEMON16SystemModelGroup18getSystemModelInfoENS_9SYS_MODELEj` (type 22)
- .rel.plt 0x1e3550 -> `_ZNK12SCALARDAEMON16SystemModelGroup15showModelStatesENS_9SYS_MODELE` (type 22)
- .rel.plt 0x1e3560 -> `_ZNSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEC1IjS3_EERKS_IT_T0_E` (type 22)
- .rel.plt 0x1e3590 -> `_ZN12SCALARDAEMON15SystemModelInfo10invalidateEv` (type 22)
- .rel.plt 0x1e3598 -> `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1e35a4 -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv` (type 22)
- .rel.plt 0x1e35c4 -> `_ZNK9__gnu_cxx17__normal_iteratorIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEEdeEv` (type 22)
- .rel.plt 0x1e35d0 -> `_ZNK12SCALARDAEMON15SystemModelInfo12getSDEventIdEv` (type 22)
- .rel.plt 0x1e35dc -> `_ZN12SCALARDAEMON15EventDispatcher21createSDComEventGroupEv` (type 22)
- .rel.plt 0x1e3600 -> `_ZNKSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE3endEv` (type 22)
- .rel.plt 0x1e3668 -> `_ZSt14__copy_move_a2ILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_` (type 22)
- .rel.plt 0x1e3698 -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEppEv` (type 22)
- .rel.plt 0x1e36b4 -> `_ZNKSt10_Select1stISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEclERKS5_` (type 22)
- .rel.plt 0x1e370c -> `_ZN9__gnu_cxx17__normal_iteratorIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEEC1ERKS4_` (type 22)
- .rel.plt 0x1e3710 -> `_ZN12SCALARDAEMON15SDComEventGroup14clearParamListEv` (type 22)
- .rel.plt 0x1e3758 -> `_ZN12SCALARDAEMON16ParameterStorage29getSystemModelInfoFromModelIdENS_9SYS_MODELEj` (type 22)
- .rel.plt 0x1e375c -> `_ZN12SCALARDAEMON20SystemParameterEntryC1ERKNS0_17InstanceParameterEPNS_15SystemModelInfoE` (type 22)
- .rel.plt 0x1e3788 -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1EPKSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1e37a8 -> `_ZN9__gnu_cxx13new_allocatorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEE9constructEPS6_RKS6_` (type 22)
- .rel.plt 0x1e3800 -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEeqERKS7_` (type 22)
- .rel.plt 0x1e3868 -> `_ZNK12SCALARDAEMON10SDComEvent9showStateEv` (type 22)
- .rel.plt 0x1e38d0 -> `_ZNK12SCALARDAEMON11SystemModel18getSystemModelInfoEj` (type 22)
- .rel.plt 0x1e390c -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE5eraseESt17_Rb_tree_iteratorIS5_E` (type 22)
- .rel.plt 0x1e3948 -> `_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE4findERS7_` (type 22)
- .rel.plt 0x1e39a8 -> `_ZNKSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE12_M_check_lenEjPKc` (type 22)
- .rel.plt 0x1e39ac -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EEC1Ev` (type 22)
- .rel.plt 0x1e39d0 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE5eraseESt14_List_iteratorIS2_E` (type 22)
- .rel.plt 0x1e39ec -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_S_rightEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e3a20 -> `_ZN12SCALARDAEMON15EventDispatcherD1Ev` (type 22)
- .rel.plt 0x1e3acc -> `_ZN12SCALARDAEMON16SystemModelGroupC1Ev` (type 22)
- .rel.plt 0x1e3ad4 -> `_ZN12SCALARDAEMON15SystemModelInfoD1Ev` (type 22)
- .rel.plt 0x1e3ad8 -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev` (type 22)
- .rel.plt 0x1e3afc -> `_ZNK12SCALARDAEMON15SystemModelInfo9showStateEb` (type 22)
- .rel.plt 0x1e3b1c -> `_ZN12SCALARDAEMON16SystemModelGroup11getTreeNameENS_14SYS_MODEL_TREEE` (type 22)
- .rel.plt 0x1e3b90 -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv` (type 22)
- .rel.plt 0x1e3ba0 -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE4findERS3_` (type 22)
- .rel.plt 0x1e3c14 -> `_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv` (type 22)
- .rel.plt 0x1e3c5c -> `_ZN12SCALARDAEMON15SDComEventGroup9sendEventERKSt4listIP13SDComMsgParamSaIS3_EE` (type 22)
- .rel.plt 0x1e3c88 -> `_ZNSt4pairIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelEEC1ERKS1_RKS3_` (type 22)
- .rel.plt 0x1e3cb0 -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE10_List_implC1Ev` (type 22)
- .rel.plt 0x1e3cd8 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE14_M_create_nodeERKS2_` (type 22)
- .rel.plt 0x1e3cdc -> `_ZNK12SCALARDAEMON15SDComEventGroup13getEventMsgIdEv` (type 22)
- .rel.plt 0x1e3ce4 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_M_beginEv` (type 22)
- .rel.plt 0x1e3cfc -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE7_M_initEv` (type 22)
- .rel.plt 0x1e3d0c -> `_ZN12SCALARDAEMON11SystemModel15createModelInfoEj` (type 22)
- .rel.plt 0x1e3d10 -> `_ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON22SDComEventGroupElementEE10deallocateEPS3_j` (type 22)
- .rel.plt 0x1e3d28 -> `_ZN12SCALARDAEMON15SystemModelInfoC1EPNS_11SystemModelERKNS0_17InstanceParameterE` (type 22)
- .rel.plt 0x1e3d48 -> `_ZN12SCALARDAEMON15SDComEventGroupC1EN15ScalarDaemonMsg10MESSAGE_IDE` (type 22)
- .rel.plt 0x1e3d54 -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE4sizeEv` (type 22)
- .rel.plt 0x1e3d68 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE10_M_insert_EPKSt18_Rb_tree_node_baseSE_RKS5_` (type 22)
- .rel.plt 0x1e3da0 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EEC1Ev` (type 22)
- .rel.plt 0x1e3dcc -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE3endEv` (type 22)
- .rel.plt 0x1e3e08 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEmmEv` (type 22)
- .rel.plt 0x1e3e24 -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE6insertERKS7_` (type 22)
- .rel.plt 0x1e3e68 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE7_S_leftEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e3e8c -> `_ZNK12SCALARDAEMON15SystemModelInfo18isUpdatingNotifiedEv` (type 22)
- .rel.plt 0x1e3e94 -> `_ZN12SCALARDAEMON15SDComEventGroup13notifyUpdatedERKSt4listIP13SDComMsgParamSaIS3_EE` (type 22)
- .rel.plt 0x1e3eb4 -> `_ZN12SCALARDAEMON30CameraEventFocusAreaInfoInitCbEv` (type 22)
- .rel.plt 0x1e3ee8 -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEppEv` (type 22)
- .rel.plt 0x1e3f0c -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE5beginEv` (type 22)
- .rel.plt 0x1e3f4c -> `_ZNK12SCALARDAEMON16SystemModelGroup14getSystemModelENS_9SYS_MODELE` (type 22)
- .rel.plt 0x1e3f54 -> `_ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON10SDComEventEEE10deallocateEPS5_j` (type 22)
- .rel.plt 0x1e3f6c -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEC1Ev` (type 22)
- .rel.plt 0x1e3fe4 -> `_ZNKSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEdeEv` (type 22)
- .rel.plt 0x1e3ff0 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EED1Ev` (type 22)
- .rel.plt 0x1e3ff4 -> `_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm` (type 22)
- .rel.plt 0x1e4064 -> `_ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1e40b4 -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE5beginEv` (type 22)
- .rel.plt 0x1e4118 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE10_M_insert_EPKSt18_Rb_tree_node_baseSF_RKS6_` (type 22)
- .rel.plt 0x1e411c -> `_ZN12SCALARDAEMON11SystemModel10invalidateEv` (type 22)
- .rel.plt 0x1e4150 -> `_ZNKSt10_Select1stISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEclERKS6_` (type 22)
- .rel.plt 0x1e41f4 -> `_ZNK12SCALARDAEMON15SystemModelInfo23getSystemParameterEntryENS_12PARAMETER_IDE` (type 22)
- .rel.plt 0x1e4210 -> `_ZSt13__copy_move_aILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_` (type 22)
- .rel.plt 0x1e4250 -> `_ZN12SCALARDAEMON10SDComEvent14registerClientEj` (type 22)
- .rel.plt 0x1e4274 -> `_ZN12SCALARDAEMON15EventDispatcherC1Ev` (type 22)
- .rel.plt 0x1e4280 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE6_S_keyEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e42a0 -> `_ZN12SCALARDAEMON15SDComEventGroup6unlockEv` (type 22)
- .rel.plt 0x1e433c -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE13_Rb_tree_implISA_Lb0EEC1Ev` (type 22)
- .rel.plt 0x1e4354 -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEppEv` (type 22)
- .rel.plt 0x1e438c -> `_ZNK12SCALARDAEMON15SystemModelInfo9getNumberENS_12PARAMETER_IDE` (type 22)
- .rel.plt 0x1e43b0 -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE11_M_get_nodeEv` (type 22)
- .rel.plt 0x1e43dc -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE5beginEv` (type 22)
- .rel.plt 0x1e4408 -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE11_M_allocateEj` (type 22)
- .rel.plt 0x1e4448 -> `_ZN12SCALARDAEMON15SDComEventGroupD1Ev` (type 22)
- .rel.plt 0x1e444c -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv` (type 22)
- .rel.plt 0x1e4470 -> `_ZSt4copyIPPN12SCALARDAEMON22SDComEventGroupElementES3_ET0_T_S5_S4_` (type 22)
- .rel.plt 0x1e44c0 -> `_ZN12SCALARDAEMON15SDComEventGroup13startGroupingEv` (type 22)
- .rel.plt 0x1e44fc -> `_ZSt9make_pairIjPN12SCALARDAEMON15SystemModelInfoEESt4pairIT_T0_ES4_S5_` (type 22)
- .rel.plt 0x1e4500 -> `_ZN12SCALARDAEMON15SDComEventGroup16unregisterClientEj` (type 22)
- .rel.plt 0x1e45b4 -> `_ZSt13copy_backwardIPPN12SCALARDAEMON22SDComEventGroupElementES3_ET0_T_S5_S4_` (type 22)
- .rel.plt 0x1e45dc -> `_ZN12SCALARDAEMON15EventDispatcher15dispatchSDEventENS_11SD_EVENT_IDEPK9ParamList` (type 22)
- .rel.plt 0x1e4634 -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv` (type 22)
- .rel.plt 0x1e463c -> `_ZNKSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEdeEv` (type 22)
- .rel.plt 0x1e4654 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE16_M_insert_uniqueERKS5_` (type 22)
- .rel.plt 0x1e4670 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE3endEv` (type 22)
- .rel.plt 0x1e46e8 -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEeqERKS6_` (type 22)
- .rel.plt 0x1e4754 -> `_ZN12SCALARDAEMON10SDComEvent4lockEv` (type 22)
- .rel.plt 0x1e477c -> `_ZN12SCALARDAEMON10SDComEvent9sendEventEjRKSt4listIP13SDComMsgParamSaIS3_EE` (type 22)
- .rel.plt 0x1e4790 -> `_ZN9__gnu_cxx13new_allocatorISt13_Rb_tree_nodeISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS3_11SystemModelEEEE8allocateEjPKv` (type 22)
- .rel.plt 0x1e47dc -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_S_valueEPKSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1e47ec -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EED1Ev` (type 22)
- .rel.plt 0x1e4838 -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEC1Ev` (type 22)
- .rel.plt 0x1e4864 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE11_M_get_nodeEv` (type 22)
- .rel.plt 0x1e488c -> `_ZN12SCALARDAEMON11SystemModel29registerModelParameterEntriesEv` (type 22)
- .rel.plt 0x1e48e0 -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEeqERKS7_` (type 22)
- .rel.plt 0x1e490c -> `_ZNKSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE4sizeEv` (type 22)
- .rel.plt 0x1e4910 -> `_ZN12SCALARDAEMON15EventDispatcher20initializeSDComEventEv` (type 22)
- .rel.plt 0x1e4974 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE7_S_leftEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e4988 -> `_ZN9__gnu_cxxmiIPPN12SCALARDAEMON22SDComEventGroupElementESt6vectorIS3_SaIS3_EEEENS_17__normal_iteratorIT_T0_E15difference_typeERKSB_SE_` (type 22)
- .rel.plt 0x1e49e0 -> `_ZN12SCALARDAEMON16SystemModelGroup10invalidateEv` (type 22)
- .rel.plt 0x1e4a18 -> `_ZN12SCALARDAEMON15SystemModelInfo6updateEv` (type 22)
- .rel.plt 0x1e4a5c -> `_ZN12SCALARDAEMON15EventDispatcher20requestEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE` (type 22)
- .rel.plt 0x1e4a6c -> `_ZNSt4pairIKN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelEEC1IS1_S4_EERKS_IT_T0_E` (type 22)
- .rel.plt 0x1e4a70 -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEppEv` (type 22)
- .rel.plt 0x1e4a90 -> `_ZNK12SCALARDAEMON15SystemModelInfo7getNameEv` (type 22)
- .rel.plt 0x1e4ab4 -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEptEv` (type 22)
- .rel.plt 0x1e4ac4 -> `_ZNSt4pairISt17_Rb_tree_iteratorIS_IKjPN12SCALARDAEMON15SystemModelInfoEEEbEC1ERKS6_RKb` (type 22)
- .rel.plt 0x1e4b00 -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE4findERS1_` (type 22)
- .rel.plt 0x1e4b28 -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EEC2Ev` (type 22)
- .rel.plt 0x1e4b6c -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE14_M_create_nodeERKS5_` (type 22)
- .rel.plt 0x1e4b90 -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEeqERKS6_` (type 22)
- .rel.plt 0x1e4b94 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE8_M_eraseESt14_List_iteratorIS2_E` (type 22)
- .rel.plt 0x1e4bd4 -> `_ZNSt4pairISt17_Rb_tree_iteratorIS_IKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEbEC1ERKS7_RKb` (type 22)
- .rel.plt 0x1e4bf4 -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EEC2Ev` (type 22)
- .rel.plt 0x1e4c4c -> `_ZNKSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEneERKS3_` (type 22)
- .rel.plt 0x1e4c70 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_S_valueEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e4c78 -> `_ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON10SDComEventEE9constructEPS3_RKS3_` (type 22)
- .rel.plt 0x1e4c98 -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE11_M_get_nodeEv` (type 22)
- .rel.plt 0x1e4cd8 -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EEC2Ev` (type 22)
- .rel.plt 0x1e4cfc -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE6_M_endEv` (type 22)
- .rel.plt 0x1e4d60 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEmmEv` (type 22)
- .rel.plt 0x1e4d74 -> `_ZNSt4pairIjPN12SCALARDAEMON15SystemModelInfoEEC1ERKjRKS2_` (type 22)
- .rel.plt 0x1e4e0c -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EEC1Ev` (type 22)
- .rel.plt 0x1e4e2c -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_S_rightEPSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e4eb0 -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE14_M_create_nodeERKS2_` (type 22)
- .rel.plt 0x1e4ec4 -> `_ZN12SCALARDAEMON15EventDispatcher5clearEv` (type 22)
- .rel.plt 0x1e4ee4 -> `_ZNSt11__copy_moveILb0ELb1ESt26random_access_iterator_tagE8__copy_mIPN12SCALARDAEMON22SDComEventGroupElementEEEPT_PKS6_S9_S7_` (type 22)
- .rel.plt 0x1e4f10 -> `_ZSt18uninitialized_copyIPPN12SCALARDAEMON22SDComEventGroupElementES3_ET0_T_S5_S4_` (type 22)
- .rel.plt 0x1e4f20 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev` (type 22)
- .rel.plt 0x1e4f30 -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_M_beginEv` (type 22)
- .rel.plt 0x1e4f78 -> `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1e4f80 -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_M_beginEv` (type 22)
- .rel.plt 0x1e4f8c -> `_ZN12SCALARDAEMON10SDComEvent10initializeEv` (type 22)
- .rel.plt 0x1e506c -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EE11_M_put_nodeEPSt10_List_nodeIS2_E` (type 22)
- .rel.plt 0x1e5098 -> `_ZN12SCALARDAEMON15EventDispatcher21deleteSDComEventGroupEv` (type 22)
- .rel.plt 0x1e50ac -> `_ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE` (type 22)
- .rel.plt 0x1e50b8 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE6_M_endEv` (type 22)
- .rel.plt 0x1e50d8 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EED1Ev` (type 22)
- .rel.plt 0x1e50e0 -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE3endEv` (type 22)
- .rel.plt 0x1e510c -> `_ZN12SCALARDAEMON11SystemModelC1ERKNS0_17InstanceParameterE` (type 22)
- .rel.plt 0x1e5154 -> `_ZN12SCALARDAEMON15SDComEventGroup10addElementEPNS_22SDComEventGroupElementE` (type 22)
- .rel.plt 0x1e51b4 -> `_ZNKSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEdeEv` (type 22)
- .rel.plt 0x1e5218 -> `_ZSt22__copy_move_backward_aILb0EPPN12SCALARDAEMON22SDComEventGroupElementES3_ET1_T0_S5_S4_` (type 22)
- .rel.plt 0x1e5234 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1EPSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1e523c -> `_ZNSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEppEv` (type 22)
- .rel.plt 0x1e5240 -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5eraseESt17_Rb_tree_iteratorIS8_E` (type 22)
- .rel.plt 0x1e527c -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE8_M_eraseESt14_List_iteratorIS2_E` (type 22)
- .rel.plt 0x1e528c -> `_ZSt22__uninitialized_move_aIPPN12SCALARDAEMON22SDComEventGroupElementES3_SaIS2_EET0_T_S6_S5_RT1_` (type 22)
- .rel.plt 0x1e52b0 -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE14_M_lower_boundEPKSt13_Rb_tree_nodeIS6_ESG_RS3_` (type 22)
- .rel.plt 0x1e530c -> `_ZN12SCALARDAEMON15EventDispatcher16dispatchKeyEventENS_8KEY_CODEENS_9KEY_STATEE` (type 22)
- .rel.plt 0x1e53b0 -> `_ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv` (type 22)
- .rel.plt 0x1e53f8 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EED1Ev` (type 22)
- .rel.plt 0x1e5444 -> `_ZNSt20__uninitialized_copyILb1EE18uninitialized_copyIPPN12SCALARDAEMON22SDComEventGroupElementES5_EET0_T_S7_S6_` (type 22)
- .rel.plt 0x1e547c -> `_ZSt9make_pairIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelEESt4pairIT_T0_ES5_S6_` (type 22)
- .rel.plt 0x1e5518 -> `_ZN12SCALARDAEMON15SystemModelInfo20createParameterEntryERKNS_20SystemParameterEntry17InstanceParameterE` (type 22)
- .rel.plt 0x1e5550 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE6_S_keyEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e55b4 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE6_S_keyEPKSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1e5614 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE13_Rb_tree_implIS9_Lb0EEC1Ev` (type 22)
- .rel.plt 0x1e563c -> `_ZN12SCALARDAEMON10SDComEvent13freeParamListERSt4listIP13SDComMsgParamSaIS3_EE` (type 22)
- .rel.plt 0x1e5640 -> `_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_` (type 22)
- .rel.plt 0x1e5648 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEC1Ev` (type 22)
- .rel.plt 0x1e565c -> `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1e5734 -> `_ZN12SCALARDAEMON11SystemModelD1Ev` (type 22)
- .rel.plt 0x1e5758 -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev` (type 22)
- .rel.plt 0x1e5778 -> `_ZNKSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE4sizeEv` (type 22)
- .rel.plt 0x1e5810 -> `_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv` (type 22)
- .rel.plt 0x1e5824 -> `_ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv` (type 22)
- .rel.plt 0x1e5870 -> `_ZNK12SCALARDAEMON11SystemModel15getLocalEventIdEv` (type 22)
- .rel.plt 0x1e58a8 -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEneERKS6_` (type 22)
- .rel.plt 0x1e58dc -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_M_beginEv` (type 22)
- .rel.plt 0x1e5918 -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE4sizeEv` (type 22)
- .rel.plt 0x1e5924 -> `_ZN12SCALARDAEMON10SDComEventC1ERKNS0_17InstanceParameterE` (type 22)
- .rel.plt 0x1e592c -> `_ZN12SCALARDAEMON15SDComEventGroup5flushEv` (type 22)
- .rel.plt 0x1e593c -> `_ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON15SDComEventGroupEEE10deallocateEPS5_j` (type 22)
- .rel.plt 0x1e5948 -> `_ZNSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEED1Ev` (type 22)
- .rel.plt 0x1e599c -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEppEv` (type 22)
- .rel.plt 0x1e59c0 -> `_ZN12SCALARDAEMON15SDComEventGroup21unregisterParameterIdEN15ScalarDaemonMsg12MSG_PARAM_IDE` (type 22)
- .rel.plt 0x1e59c8 -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE10_List_implC1Ev` (type 22)
- .rel.plt 0x1e59d0 -> `_ZN12SCALARDAEMON10SDComEvent5clearEv` (type 22)
- .rel.plt 0x1e59fc -> `_ZNSt12_Vector_baseIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE13_M_deallocateEPS2_j` (type 22)
- .rel.plt 0x1e5a24 -> `_ZNK12SCALARDAEMON11SystemModel12getModelNameEv` (type 22)
- .rel.plt 0x1e5a2c -> `_ZNKSt3mapIjPN12SCALARDAEMON15SystemModelInfoESt4lessIjESaISt4pairIKjS2_EEE5beginEv` (type 22)
- .rel.plt 0x1e5a68 -> `_ZN12SCALARDAEMON15EventDispatcher4lockEv` (type 22)
- .rel.plt 0x1e5a70 -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1Ev` (type 22)
- .rel.plt 0x1e5aa0 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_S_valueEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e5ac0 -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE8_M_clearEv` (type 22)
- .rel.plt 0x1e5b18 -> `_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event` (type 22)
- .rel.plt 0x1e5b24 -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEC1EPKSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1e5b64 -> `_ZNK12SCALARDAEMON12ScalarDaemon19getSystemModelGroupEv` (type 22)
- .rel.plt 0x1e5b8c -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE11_M_put_nodeEPSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1e5bbc -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE9push_backERKS2_` (type 22)
- .rel.plt 0x1e5be0 -> `_ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON15SDComEventGroupEE9constructEPS3_RKS3_` (type 22)
- .rel.plt 0x1e5c20 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE7_S_leftEPSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e5c70 -> `_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE` (type 22)
- .rel.plt 0x1e5ca8 -> `_ZNK12SCALARDAEMON11SystemModel9showStateEv` (type 22)
- .rel.plt 0x1e5d20 -> `_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1e5dd0 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE5beginEv` (type 22)
- .rel.plt 0x1e5df0 -> `_ZN12SCALARDAEMON16SystemModelGroupD1Ev` (type 22)
- .rel.plt 0x1e5e04 -> `_ZN12SCALARDAEMON15SystemModelInfo8validateEv` (type 22)
- .rel.plt 0x1e5f28 -> `_ZN12SCALARDAEMON15SDComEventGroup14registerClientEj` (type 22)
- .rel.plt 0x1e5f38 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE14_M_create_nodeERKS6_` (type 22)
- .rel.plt 0x1e5f48 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE9_M_insertESt14_List_iteratorIS2_ERKS2_` (type 22)
- .rel.plt 0x1e5fa8 -> `_ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv` (type 22)
- .rel.plt 0x1e5fc0 -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE6insertERKS8_` (type 22)
- .rel.plt 0x1e5fe4 -> `_ZN9__gnu_cxx13new_allocatorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS2_11SystemModelEEE9constructEPS7_RKS7_` (type 22)
- .rel.plt 0x1e600c -> `_ZN12SCALARDAEMON22SDComEventGroupElementD1Ev` (type 22)
- .rel.plt 0x1e6020 -> `_ZN9__gnu_cxx13new_allocatorISt13_Rb_tree_nodeISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEE8allocateEjPKv` (type 22)
- .rel.plt 0x1e6048 -> `_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv` (type 22)
- .rel.plt 0x1e604c -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_S_rightEPKSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e6074 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE15_M_destroy_nodeEPSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1e608c -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EEC1Ev` (type 22)
- .rel.plt 0x1e60f4 -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EED1Ev` (type 22)
- .rel.plt 0x1e611c -> `_ZNSt10_List_baseIPN12SCALARDAEMON10SDComEventESaIS2_EED2Ev` (type 22)
- .rel.plt 0x1e6144 -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE3endEv` (type 22)
- .rel.plt 0x1e616c -> `_ZSt8distanceISt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEENSt15iterator_traitsIT_E15difference_typeES6_S6_` (type 22)
- .rel.plt 0x1e61a0 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE13_Rb_tree_implIS9_Lb0EE13_M_initializeEv` (type 22)
- .rel.plt 0x1e61a8 -> `_ZN12SCALARDAEMON16SystemModelGroup32registerAllModelParameterEntriesEv` (type 22)
- .rel.plt 0x1e623c -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE9_M_insertESt14_List_iteratorIS2_ERKS2_` (type 22)
- .rel.plt 0x1e625c -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEC1Ev` (type 22)
- .rel.plt 0x1e628c -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE5beginEv` (type 22)
- .rel.plt 0x1e62a8 -> `_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEEC1Ev` (type 22)
- .rel.plt 0x1e62b0 -> `_ZN9__gnu_cxx13new_allocatorISt13_Rb_tree_nodeISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEE10deallocateEPS8_j` (type 22)
- .rel.plt 0x1e62b8 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_M_eraseEPSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1e62c0 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE3endEv` (type 22)
- .rel.plt 0x1e6314 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE5eraseESt17_Rb_tree_iteratorIS6_E` (type 22)
- .rel.plt 0x1e6318 -> `_ZN12SCALARDAEMON10SDComEventD2Ev` (type 22)
- .rel.plt 0x1e6324 -> `_ZN9__gnu_cxx13new_allocatorIPN12SCALARDAEMON22SDComEventGroupElementEE9constructEPS3_RKS3_` (type 22)
- .rel.plt 0x1e6368 -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE11_M_put_nodeEPSt10_List_nodeIS2_E` (type 22)
- .rel.plt 0x1e6374 -> `_ZNSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE9push_backERKS2_` (type 22)
- .rel.plt 0x1e6398 -> `_ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv` (type 22)
- .rel.plt 0x1e641c -> `_ZN12SCALARDAEMON10SDComEvent16unregisterClientEj` (type 22)
- .rel.plt 0x1e6444 -> `_ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE` (type 22)
- .rel.plt 0x1e64cc -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1Ev` (type 22)
- .rel.plt 0x1e6514 -> `_ZNK12SCALARDAEMON15EventDispatcher19showSDComEventStateEv` (type 22)
- .rel.plt 0x1e6588 -> `_ZNKSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEneERKS3_` (type 22)
- .rel.plt 0x1e6590 -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE6_M_endEv` (type 22)
- .rel.plt 0x1e65a8 -> `_ZNSt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEC1EPKSt15_List_node_base` (type 22)
- .rel.plt 0x1e65e0 -> `_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE4sizeEv` (type 22)
- .rel.plt 0x1e65ec -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEptEv` (type 22)
- .rel.plt 0x1e66e4 -> `_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_` (type 22)
- .rel.plt 0x1e6704 -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE3endEv` (type 22)
- .rel.plt 0x1e6728 -> `_ZN12SCALARDAEMON10SDComEvent6unlockEv` (type 22)
- .rel.plt 0x1e6770 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE8_S_valueEPKSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1e67c0 -> `_ZN9__gnu_cxx13new_allocatorISt10_List_nodeIPN12SCALARDAEMON15SDComEventGroupEEE8allocateEjPKv` (type 22)
- .rel.plt 0x1e6814 -> `_ZN12SCALARDAEMON10SDComEvent9sendEventERKSt4listIP13SDComMsgParamSaIS3_EE` (type 22)
- .rel.plt 0x1e687c -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE11_M_get_nodeEv` (type 22)
- .rel.plt 0x1e6910 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE13_Rb_tree_implISA_Lb0EE13_M_initializeEv` (type 22)
- .rel.plt 0x1e6918 -> `_ZN12SCALARDAEMON15EventDispatcher6unlockEv` (type 22)
- .rel.plt 0x1e691c -> `_ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList` (type 22)
- .rel.plt 0x1e6928 -> `_ZNSt20__copy_move_backwardILb0ELb1ESt26random_access_iterator_tagE13__copy_move_bIPN12SCALARDAEMON22SDComEventGroupElementEEEPT_PKS6_S9_S7_` (type 22)
- .rel.plt 0x1e6988 -> `_ZSt10__distanceISt20_List_const_iteratorIPN12SCALARDAEMON10SDComEventEEENSt15iterator_traitsIT_E15difference_typeES6_S6_St18input_iterator_tag` (type 22)
- .rel.plt 0x1e69a4 -> `_ZNSt4listIPN12SCALARDAEMON15SDComEventGroupESaIS2_EE3endEv` (type 22)
- .rel.plt 0x1e6a0c -> `_ZSt22__uninitialized_copy_aIPPN12SCALARDAEMON22SDComEventGroupElementES3_S2_ET0_T_S5_S4_RSaIT1_E` (type 22)
- .rel.plt 0x1e6a20 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE11_M_put_nodeEPSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1e6a24 -> `_ZNKSt4listIPN12SCALARDAEMON10SDComEventESaIS2_EE3endEv` (type 22)
- .rel.plt 0x1e6a98 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKjPN12SCALARDAEMON15SystemModelInfoEEEC1EPSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1e6acc -> `_ZNSt6vectorIPN12SCALARDAEMON22SDComEventGroupElementESaIS2_EE9push_backERKS2_` (type 22)
- .rel.plt 0x1e6b24 -> `_ZNSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE8_M_eraseEPSt13_Rb_tree_nodeIS5_E` (type 22)
- .rel.plt 0x1e6b40 -> `_ZNSt14_List_iteratorIPN12SCALARDAEMON15SDComEventGroupEEC1EPSt15_List_node_base` (type 22)
- .rel.plt 0x1e6b5c -> `_ZNSt10_List_baseIPN12SCALARDAEMON15SDComEventGroupESaIS2_EED2Ev` (type 22)
- .rel.plt 0x1e6b7c -> `_ZNKSt8_Rb_treeIjSt4pairIKjPN12SCALARDAEMON15SystemModelInfoEESt10_Select1stIS5_ESt4lessIjESaIS5_EE14_M_lower_boundEPKSt13_Rb_tree_nodeIS5_ESF_RS1_` (type 22)
- .rel.plt 0x1e6b80 -> `_ZN12SCALARDAEMON10SDComEventD1Ev` (type 22)
- .rel.plt 0x1e6bac -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE16_M_insert_uniqueERKS6_` (type 22)
- .rel.plt 0x1e6c24 -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE7_S_leftEPSt18_Rb_tree_node_base` (type 22)
- .rel.plt 0x1e6c88 -> `_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv` (type 22)
- .rel.plt 0x1e6cac -> `_ZNSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE6_S_keyEPKSt13_Rb_tree_nodeIS6_E` (type 22)
- .rel.plt 0x1e6cf4 -> `_ZNK12SCALARDAEMON10SDComEvent13getEventMsgIdEv` (type 22)
- .rel.plt 0x1e6d40 -> `_ZNKSt14_List_iteratorIPN12SCALARDAEMON10SDComEventEEneERKS3_` (type 22)
- .rel.plt 0x1e6d68 -> `_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv` (type 22)
- .rel.plt 0x1e6df8 -> `_ZN12SCALARDAEMON10SDComEventC2ERKNS0_17InstanceParameterE` (type 22)
- .rel.plt 0x1e6e00 -> `_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv` (type 22)
- .rel.plt 0x1e6e1c -> `_ZNKSt8_Rb_treeIN12SCALARDAEMON9SYS_MODELESt4pairIKS1_PNS0_11SystemModelEESt10_Select1stIS6_ESt4lessIS1_ESaIS6_EE6_M_endEv` (type 22)

### Initialization sections
- .init_array @ 0x1d1210 size 44 bytes; raw bytes `c9141200956c1200f97912002de31200d95c130069ba130005be130091771400992815008de81600c53e1800`
- .fini_array @ 0x1d123c size 4 bytes; raw bytes `89141200`

### Model/event objects
- `_ZTIN12SCALARDAEMON22SDComEventGroupElementE` @ 0x1dc158 size 12
- `_ZTIN12SCALARDAEMON10SDComEventE` @ 0x1dc198 size 32
- `_ZTSN12SCALARDAEMON22SDComEventGroupElementE` @ 0x1a4c28 size 41
- `_ZTVN12SCALARDAEMON15SystemModelInfoE` @ 0x1dc080 size 20
- `_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE` @ 0x1f5b90 size 12
- `_ZTIN12SCALARDAEMON15SystemModelInfoE` @ 0x1dc098 size 12
- `_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE` @ 0x1f5c4c size 12
- `_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE` @ 0x1f5a0c size 12
- `_ZTVN12SCALARDAEMON11SystemModelE` @ 0x1dc0b0 size 20
- `_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE` @ 0x1f5a40 size 52
- `_ZN12SCALARDAEMON30CameraEventFocusStartParamListE` @ 0x1f5c60 size 12
- `_ZTSN12SCALARDAEMON10SDComEventE` @ 0x1a5034 size 29
- `_ZTVN12SCALARDAEMON22SDComEventGroupElementE` @ 0x1dc128 size 48
- `_ZTSN12SCALARDAEMON11SystemModelE` @ 0x1a3f7b size 30
- `_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE` @ 0x1f5c30 size 12
- `_ZN12SCALARDAEMON25CameraEventFocusParamListE` @ 0x1f5b50 size 12
- `_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE` @ 0x1f599c size 8
- `_ZTSN12SCALARDAEMON15SystemModelInfoE` @ 0x1a3f59 size 34
- `_ZN12SCALARDAEMON29CameraEventFocusModeEventListE` @ 0x1f598c size 8
- `_ZN12SCALARDAEMON33CameraEventFocusPositionEventListE` @ 0x1f58f0 size 12
- `_ZTVN12SCALARDAEMON10SDComEventE` @ 0x1dc168 size 48
- `_ZTIN12SCALARDAEMON11SystemModelE` @ 0x1dc0a4 size 12
