# Probe 39 — event ID mapping and model dispatch traces

Read-only; both libObj identities verified. Probe 38 resolved the Silent Shutter setter tail to SystemEventIssuerCommon::issueEvent. This probe follows event ID mapping, model naming and receiver candidates. Branch targets are static candidates, not necessarily calls.

## A7: lib/cmnviewMRUtil.so
SHA256: `92f0873806bbca812b7ffee70fda4162acb438676e4b5508338f2c35bd84c0cf`

### _ZN9CmnMRUtil12getModelInfoEP8ViewBasePKciP9ParamListPKS4_ (0xb2d5)
Decoded 568 / 568 bytes.
```text
0xb2d4 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0xb2d8 8cb0 sub sp, #0x30 
0xb2da 00af add r7, sp, #0 
0xb2dc 8846 mov r8, r1 
0xb2de 1146 mov r1, r2 
0xb2e0 0646 mov r6, r0 
0xb2e2 1c46 mov r4, r3 
0xb2e4 3d6d ldr r5, [r7, #0x50] 
0xb2e6 d7f854a0 ldr.w sl, [r7, #0x54] 
0xb2ea fef71ced blx #0x9d24  ; {"target": "0x9d24", "symbols": [], "plt_slot": "0x2d478", "relocations": [{"name": "_ZN9CmnMRUtil31_temporaryConvModelID2ModelNameEPKc", "type": 22}]}
0xb2ee 8146 mov sb, r0 
0xb2f0 3046 mov r0, r6 
0xb2f2 fef70ced blx #0x9d0c  ; {"target": "0x9d0c", "symbols": [], "plt_slot": "0x2d470", "relocations": [{"name": "_ZN9CmnMRUtil14isPanoramaModeEv", "type": 22}]}
0xb2f6 0028 cmp r0, #0 
0xb2f8 00f0f780 beq.w #0xb4ea 
0xb2fc 7e49 ldr r1, [pc, #0x1f8]  ; literal 0xb4f8 = 0x19463
0xb2fe 4846 mov r0, sb 
0xb300 1022 movs r2, #0x10 
0xb302 7944 add r1, pc 
0xb304 fef7ccef blx #0xa2a0  ; {"target": "0xa2a0", "symbols": [], "plt_slot": "0x2d640", "relocations": [{"name": "strncmp", "type": 22}]}
0xb308 0028 cmp r0, #0 
0xb30a 40f0ee80 bne.w #0xb4ea 
0xb30e 7b48 ldr r0, [pc, #0x1ec]  ; literal 0xb4fc = 0x194f1
0xb310 7844 add r0, pc 
0xb312 cee0 b #0xb4b2  ; {"target": "0xb4b2", "symbols": []}
0xb314 3046 mov r0, r6 
0xb316 4146 mov r1, r8 
0xb318 fef77aec blx #0x9c10  ; {"target": "0x9c10", "symbols": [], "plt_slot": "0x2d41c", "relocations": [{"name": "_ZN9CmnMRUtil11isMovieModeEP8ViewBase", "type": 22}]}
0xb31c 0028 cmp r0, #0 
0xb31e 00f0c780 beq.w #0xb4b0 
0xb322 7749 ldr r1, [pc, #0x1dc]  ; literal 0xb500 = 0x1943d
0xb324 4846 mov r0, sb 
0xb326 1022 movs r2, #0x10 
0xb328 7944 add r1, pc 
0xb32a fef7baef blx #0xa2a0  ; {"target": "0xa2a0", "symbols": [], "plt_slot": "0x2d640", "relocations": [{"name": "strncmp", "type": 22}]}
0xb32e 0028 cmp r0, #0 
0xb330 40f0be80 bne.w #0xb4b0 
0xb334 7348 ldr r0, [pc, #0x1cc]  ; literal 0xb504 = 0x1941a
0xb336 7844 add r0, pc 
0xb338 bbe0 b #0xb4b2  ; {"target": "0xb4b2", "symbols": []}
0xb33a a4f12f03 sub.w r3, r4, #0x2f 
0xb33e 012b cmp r3, #1 
0xb340 00f2b680 bhi.w #0xb4b0 
0xb344 7049 ldr r1, [pc, #0x1c0]  ; literal 0xb508 = 0x1941b
0xb346 4846 mov r0, sb 
0xb348 1022 movs r2, #0x10 
0xb34a 7944 add r1, pc 
0xb34c fef7a8ef blx #0xa2a0  ; {"target": "0xa2a0", "symbols": [], "plt_slot": "0x2d640", "relocations": [{"name": "strncmp", "type": 22}]}
0xb350 0028 cmp r0, #0 
0xb352 40f0ad80 bne.w #0xb4b0 
0xb356 07f12400 add.w r0, r7, #0x24 
0xb35a fef748eb blx #0x99ec  ; {"target": "0x99ec", "symbols": [], "plt_slot": "0x2d36c", "relocations": [{"name": "_ZNSt4pairISt17_Rb_tree_iteratorIS_IKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEES6_EC1Ev", "type": 22}]}
0xb35e 07f12c00 add.w r0, r7, #0x2c 
0xb362 4146 mov r1, r8 
0xb364 fef74ced blx #0x9e00  ; {"target": "0x9e00", "symbols": [], "plt_slot": "0x2d4c0", "relocations": [{"name": "_ZN14CmnViewInhUtilC1EP15ViewBaseProduct", "type": 22}]}
0xb368 07f10800 add.w r0, r7, #8 
0xb36c fef784ed blx #0x9e78  ; {"target": "0x9e78", "symbols": [], "plt_slot": "0x2d4e8", "relocations": [{"name": "_ZN14CmnViewExpModeC1Ev", "type": 22}]}
0xb370 07f11c00 add.w r0, r7, #0x1c 
0xb374 fef77aeb blx #0x9a6c  ; {"target": "0x9a6c", "symbols": [], "plt_slot": "0x2d394", "relocations": [{"name": "_ZN9ParamListC1Ev", "type": 22}]}
0xb378 07f12c00 add.w r0, r7, #0x2c 
0xb37c 1621 movs r1, #0x16 
0xb37e 0322 movs r2, #3 
0xb380 0123 movs r3, #1 
0xb382 fef7b8ed blx #0x9ef4  ; {"target": "0x9ef4", "symbols": [], "plt_slot": "0x2d510", "relocations": [{"name": "_ZN14CmnViewInhUtil10isFactorOnEiib", "type": 22}]}
0xb386 30b9 cbnz r0, #0xb396 
0xb388 07f10800 add.w r0, r7, #8 
0xb38c 4146 mov r1, r8 
0xb38e fef710ee blx #0x9fb0  ; {"target": "0x9fb0", "symbols": [], "plt_slot": "0x2d54c", "relocations": [{"name": "_ZN14CmnViewExpMode15getShootingModeEP15ViewBaseProduct", "type": 22}]}
0xb392 0246 mov r2, r0 
0xb394 00e0 b #0xb398  ; {"target": "0xb398", "symbols": []}
0xb396 0122 movs r2, #1 
0xb398 07f11400 add.w r0, r7, #0x14 
0xb39c 2146 mov r1, r4 
0xb39e fef730ef blx #0xa200  ; {"target": "0xa200", "symbols": [], "plt_slot": "0x2d60c", "relocations": [{"name": "_ZN9CmnMRUtil21dro_hdr_info_case_keyC1Eii", "type": 22}]}
0xb3a2 3846 mov r0, r7 
0xb3a4 06f59c71 add.w r1, r6, #0x138 
0xb3a8 07f11402 add.w r2, r7, #0x14 
0xb3ac fef754ec blx #0x9c58  ; {"target": "0x9c58", "symbols": [], "plt_slot": "0x2d434", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil21dro_hdr_info_case_keyENS0_23dro_hdr_info_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb3b0 97e80300 ldm.w r7, {r0, r1} 
0xb3b4 07f12406 add.w r6, r7, #0x24 
0xb3b8 86e80300 stm.w r6, {r0, r1} 
0xb3bc 3046 mov r0, r6 
0xb3be 07f12801 add.w r1, r7, #0x28 
0xb3c2 fef748ed blx #0x9e54  ; {"target": "0x9e54", "symbols": [], "plt_slot": "0x2d4dc", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEneERKS6_", "type": 22}]}
0xb3c6 0028 cmp r0, #0 
0xb3c8 64d0 beq #0xb494 
0xb3ca 3046 mov r0, r6 
0xb3cc fef792ec blx #0x9cf4  ; {"target": "0x9cf4", "symbols": [], "plt_slot": "0x2d468", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEptEv", "type": 22}]}
0xb3d0 8468 ldr r4, [r0, #8] 
0xb3d2 c668 ldr r6, [r0, #0xc] 
0xb3d4 2846 mov r0, r5 
0xb3d6 fef76aef blx #0xa2ac  ; {"target": "0xa2ac", "symbols": [], "plt_slot": "0x2d644", "relocations": [{"name": "_ZN9ParamList5clearEv", "type": 22}]}
0xb3da 0cbb cbnz r4, #0xb420 
0xb3dc 16e0 b #0xb40c  ; {"target": "0xb40c", "symbols": []}
0xb3de 07f12400 add.w r0, r7, #0x24 
0xb3e2 fef788ec blx #0x9cf4  ; {"target": "0x9cf4", "symbols": [], "plt_slot": "0x2d468", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEptEv", "type": 22}]}
0xb3e6 4669 ldr r6, [r0, #0x14] 
0xb3e8 0469 ldr r4, [r0, #0x10] 
0xb3ea 1020 movs r0, #0x10 
0xb3ec fef77ced blx #0x9ee8  ; {"target": "0x9ee8", "symbols": [], "plt_slot": "0x2d50c", "relocations": [{"name": "_Znwj", "type": 22}]}
0xb3f0 8046 mov r8, r0 
0xb3f2 2146 mov r1, r4 
0xb3f4 fef7f2ee blx #0xa1dc  ; {"target": "0xa1dc", "symbols": [], "plt_slot": "0x2d600", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0xb3f8 2846 mov r0, r5 
0xb3fa 3146 mov r1, r6 
0xb3fc 4246 mov r2, r8 
0xb3fe fef78ced blx #0x9f18  ; {"target": "0x9f18", "symbols": [], "plt_slot": "0x2d51c", "relocations": [{"name": "_ZN9ParamList3addEmP9ParamBase", "type": 22}]}
0xb402 07f12400 add.w r0, r7, #0x24 
0xb406 0021 movs r1, #0 
0xb408 fef76eec blx #0x9ce8  ; {"target": "0x9ce8", "symbols": [], "plt_slot": "0x2d464", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEppEi", "type": 22}]}
0xb40c 07f12400 add.w r0, r7, #0x24 
0xb410 07f12801 add.w r1, r7, #0x28 
0xb414 fef71eed blx #0x9e54  ; {"target": "0x9e54", "symbols": [], "plt_slot": "0x2d4dc", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEneERKS6_", "type": 22}]}
0xb418 0028 cmp r0, #0 
0xb41a e0d1 bne #0xb3de 
0xb41c 0124 movs r4, #1 
0xb41e 3ae0 b #0xb496  ; {"target": "0xb496", "symbols": []}
0xb420 2046 mov r0, r4 
0xb422 3146 mov r1, r6 
0xb424 07f11c02 add.w r2, r7, #0x1c 
0xb428 5346 mov r3, sl 
0xb42a fef7c8eb blx #0x9bbc  ; {"target": "0x9bbc", "symbols": [], "plt_slot": "0x2d400", "relocations": [{"name": "_ZN13viewManagerIf12getModelInfoEPKciP9ParamListPKS2_", "type": 22}]}
0xb42e 0446 mov r4, r0 
0xb430 38bb cbnz r0, #0xb482 
0xb432 30e0 b #0xb496  ; {"target": "0xb496", "symbols": []}
0xb434 07f12400 add.w r0, r7, #0x24 
0xb438 fef75cec blx #0x9cf4  ; {"target": "0x9cf4", "symbols": [], "plt_slot": "0x2d468", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEptEv", "type": 22}]}
0xb43c 0346 mov r3, r0 
0xb43e 07f11c00 add.w r0, r7, #0x1c 
0xb442 1969 ldr r1, [r3, #0x10] 
0xb444 fef720ec blx #0x9c88  ; {"target": "0x9c88", "symbols": [], "plt_slot": "0x2d444", "relocations": [{"name": "_ZN9PrmNumber3GETEPK9ParamListm", "type": 22}]}
0xb448 0646 mov r6, r0 
0xb44a a8b1 cbz r0, #0xb478 
0xb44c 07f12400 add.w r0, r7, #0x24 
0xb450 fef750ec blx #0x9cf4  ; {"target": "0x9cf4", "symbols": [], "plt_slot": "0x2d468", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEptEv", "type": 22}]}
0xb454 d0f81480 ldr.w r8, [r0, #0x14] 
0xb458 3046 mov r0, r6 
0xb45a fef71eee blx #0xa098  ; {"target": "0xa098", "symbols": [], "plt_slot": "0x2d598", "relocations": [{"name": "_ZNK9PrmNumber9getNumberEv", "type": 22}]}
0xb45e 0646 mov r6, r0 
0xb460 1020 movs r0, #0x10 
0xb462 fef742ed blx #0x9ee8  ; {"target": "0x9ee8", "symbols": [], "plt_slot": "0x2d50c", "relocations": [{"name": "_Znwj", "type": 22}]}
0xb466 8146 mov sb, r0 
0xb468 3146 mov r1, r6 
0xb46a fef7b8ee blx #0xa1dc  ; {"target": "0xa1dc", "symbols": [], "plt_slot": "0x2d600", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0xb46e 2846 mov r0, r5 
0xb470 4146 mov r1, r8 
0xb472 4a46 mov r2, sb 
0xb474 fef750ed blx #0x9f18  ; {"target": "0x9f18", "symbols": [], "plt_slot": "0x2d51c", "relocations": [{"name": "_ZN9ParamList3addEmP9ParamBase", "type": 22}]}
0xb478 07f12400 add.w r0, r7, #0x24 
0xb47c 0021 movs r1, #0 
0xb47e fef734ec blx #0x9ce8  ; {"target": "0x9ce8", "symbols": [], "plt_slot": "0x2d464", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEppEi", "type": 22}]}
0xb482 07f12400 add.w r0, r7, #0x24 
0xb486 07f12801 add.w r1, r7, #0x28 
0xb48a fef7e4ec blx #0x9e54  ; {"target": "0x9e54", "symbols": [], "plt_slot": "0x2d4dc", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEneERKS6_", "type": 22}]}
0xb48e 0028 cmp r0, #0 
0xb490 d0d1 bne #0xb434 
0xb492 00e0 b #0xb496  ; {"target": "0xb496", "symbols": []}
0xb494 0446 mov r4, r0 
0xb496 07f11c00 add.w r0, r7, #0x1c 
0xb49a fef7c2ed blx #0xa020  ; {"target": "0xa020", "symbols": [], "plt_slot": "0x2d570", "relocations": [{"name": "_ZN9ParamListD1Ev", "type": 22}]}
0xb49e 07f10800 add.w r0, r7, #8 
0xb4a2 fef76aee blx #0xa178  ; {"target": "0xa178", "symbols": [], "plt_slot": "0x2d5e0", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xb4a6 07f12c00 add.w r0, r7, #0x2c 
0xb4aa fef778ee blx #0xa19c  ; {"target": "0xa19c", "symbols": [], "plt_slot": "0x2d5ec", "relocations": [{"name": "_ZN14CmnViewInhUtilD1Ev", "type": 22}]}
0xb4ae 06e0 b #0xb4be  ; {"target": "0xb4be", "symbols": []}
0xb4b0 4846 mov r0, sb 
0xb4b2 2146 mov r1, r4 
0xb4b4 2a46 mov r2, r5 
0xb4b6 5346 mov r3, sl 
0xb4b8 fef780eb blx #0x9bbc  ; {"target": "0x9bbc", "symbols": [], "plt_slot": "0x2d400", "relocations": [{"name": "_ZN13viewManagerIf12getModelInfoEPKciP9ParamListPKS2_", "type": 22}]}
0xb4bc 0446 mov r4, r0 
0xb4be 2046 mov r0, r4 
0xb4c0 07f13007 add.w r7, r7, #0x30 
0xb4c4 bd46 mov sp, r7 
0xb4c6 bde8f087 pop.w {r4, r5, r6, r7, r8, sb, sl, pc} 
0xb4ca 07f11c00 add.w r0, r7, #0x1c 
0xb4ce fef7a8ed blx #0xa020  ; {"target": "0xa020", "symbols": [], "plt_slot": "0x2d570", "relocations": [{"name": "_ZN9ParamListD1Ev", "type": 22}]}
0xb4d2 ffe7 b #0xb4d4  ; {"target": "0xb4d4", "symbols": []}
0xb4d4 07f10800 add.w r0, r7, #8 
0xb4d8 fef74eee blx #0xa178  ; {"target": "0xa178", "symbols": [], "plt_slot": "0x2d5e0", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xb4dc ffe7 b #0xb4de  ; {"target": "0xb4de", "symbols": []}
0xb4de 07f12c00 add.w r0, r7, #0x2c 
0xb4e2 fef75cee blx #0xa19c  ; {"target": "0xa19c", "symbols": [], "plt_slot": "0x2d5ec", "relocations": [{"name": "_ZN14CmnViewInhUtilD1Ev", "type": 22}]}
0xb4e6 fef716eb blx #0x9b14  ; {"target": "0x9b14", "symbols": [], "plt_slot": "0x2d3c8", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xb4ea 3046 mov r0, r6 
0xb4ec fef70aee blx #0xa104  ; {"target": "0xa104", "symbols": [], "plt_slot": "0x2d5bc", "relocations": [{"name": "_ZN9CmnMRUtil5isDSCEv", "type": 22}]}
0xb4f0 0028 cmp r0, #0 
0xb4f2 3ff422af beq.w #0xb33a 
0xb4f6 0de7 b #0xb314  ; {"target": "0xb314", "symbols": []}
0xb4f8 6394 str r4, [sp, #0x18c] 
0xb4fa 0100 movs r1, r0 
0xb4fc f194 str r4, [sp, #0x3c4] 
0xb4fe 0100 movs r1, r0 
0xb500 3d94 str r4, [sp, #0xf4] 
0xb502 0100 movs r1, r0 
0xb504 1a94 str r4, [sp, #0x68] 
0xb506 0100 movs r1, r0 
0xb508 1b94 str r4, [sp, #0x6c] 
0xb50a 0100 movs r1, r0 
```

### _ZN9CmnMRUtil12getModelInfoEPKciP9ParamListPKS2_ (0xb50d)
Decoded 30 / 30 bytes.
```text
0xb50c b0b5 push {r4, r5, r7, lr} 
0xb50e 82b0 sub sp, #8 
0xb510 02af add r7, sp, #8 
0xb512 0093 str r3, [sp] 
0xb514 0d46 mov r5, r1 
0xb516 3b69 ldr r3, [r7, #0x10] 
0xb518 1446 mov r4, r2 
0xb51a 0021 movs r1, #0 
0xb51c 2a46 mov r2, r5 
0xb51e 0193 str r3, [sp, #4] 
0xb520 2346 mov r3, r4 
0xb522 fef77ceb blx #0x9c1c  ; {"target": "0x9c1c", "symbols": [], "plt_slot": "0x2d420", "relocations": [{"name": "_ZN9CmnMRUtil12getModelInfoEP8ViewBasePKciP9ParamListPKS4_", "type": 22}]}
0xb526 bd46 mov sp, r7 
0xb528 b0bd pop {r4, r5, r7, pc} 
```

### _ZN9CmnMRUtil19requestModelExecuteEP8ViewBasePKcmP9ParamList (0xb6b1)
Decoded 1492 / 1492 bytes.
```text
0xb6b0 2de9f04f push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr} 
0xb6b4 b5b0 sub sp, #0xd4 
0xb6b6 02af add r7, sp, #8 
0xb6b8 1646 mov r6, r2 
0xb6ba 0446 mov r4, r0 
0xb6bc 07f1b800 add.w r0, r7, #0xb8 
0xb6c0 f960 str r1, [r7, #0xc] 
0xb6c2 9846 mov r8, r3 
0xb6c4 d7f8f050 ldr.w r5, [r7, #0xf0] 
0xb6c8 fef72ce9 blx #0x9924  ; {"target": "0x9924", "symbols": [], "plt_slot": "0x2d32c", "relocations": [{"name": "_ZNSt4pairISt17_Rb_tree_iteratorIS_IKN9CmnMRUtil14model_case_keyENS1_16model_case_valueEEES6_EC1Ev", "type": 22}]}
0xb6cc 3146 mov r1, r6 
0xb6ce 2046 mov r0, r4 
0xb6d0 fef728eb blx #0x9d24  ; {"target": "0x9d24", "symbols": [], "plt_slot": "0x2d478", "relocations": [{"name": "_ZN9CmnMRUtil31_temporaryConvModelID2ModelNameEPKc", "type": 22}]}
0xb6d4 0646 mov r6, r0 
0xb6d6 2046 mov r0, r4 
0xb6d8 fef718eb blx #0x9d0c  ; {"target": "0x9d0c", "symbols": [], "plt_slot": "0x2d470", "relocations": [{"name": "_ZN9CmnMRUtil14isPanoramaModeEv", "type": 22}]}
0xb6dc 0028 cmp r0, #0 
0xb6de 00f0c382 beq.w #0xbc68 
0xb6e2 de49 ldr r1, [pc, #0x378]  ; literal 0xba5c = 0x1907d
0xb6e4 3046 mov r0, r6 
0xb6e6 1022 movs r2, #0x10 
0xb6e8 7944 add r1, pc 
0xb6ea fef7daed blx #0xa2a0  ; {"target": "0xa2a0", "symbols": [], "plt_slot": "0x2d640", "relocations": [{"name": "strncmp", "type": 22}]}
0xb6ee 0028 cmp r0, #0 
0xb6f0 40f0ba82 bne.w #0xbc68 
0xb6f4 da48 ldr r0, [pc, #0x368]  ; literal 0xba60 = 0x1910b
0xb6f6 7844 add r0, pc 
0xb6f8 d5e0 b #0xb8a6  ; {"target": "0xb8a6", "symbols": []}
0xb6fa 2046 mov r0, r4 
0xb6fc f968 ldr r1, [r7, #0xc] 
0xb6fe fef788ea blx #0x9c10  ; {"target": "0x9c10", "symbols": [], "plt_slot": "0x2d41c", "relocations": [{"name": "_ZN9CmnMRUtil11isMovieModeEP8ViewBase", "type": 22}]}
0xb702 0028 cmp r0, #0 
0xb704 00f0ce80 beq.w #0xb8a4 
0xb708 d649 ldr r1, [pc, #0x358]  ; literal 0xba64 = 0x19057
0xb70a 3046 mov r0, r6 
0xb70c 1022 movs r2, #0x10 
0xb70e 7944 add r1, pc 
0xb710 fef7c6ed blx #0xa2a0  ; {"target": "0xa2a0", "symbols": [], "plt_slot": "0x2d640", "relocations": [{"name": "strncmp", "type": 22}]}
0xb714 0028 cmp r0, #0 
0xb716 40f0c580 bne.w #0xb8a4 
0xb71a d348 ldr r0, [pc, #0x34c]  ; literal 0xba68 = 0x19034
0xb71c 7844 add r0, pc 
0xb71e c2e0 b #0xb8a6  ; {"target": "0xb8a6", "symbols": []}
0xb720 a8f12803 sub.w r3, r8, #0x28 
0xb724 012b cmp r3, #1 
0xb726 00f2bd80 bhi.w #0xb8a4 
0xb72a d049 ldr r1, [pc, #0x340]  ; literal 0xba6c = 0x19035
0xb72c 3046 mov r0, r6 
0xb72e 1022 movs r2, #0x10 
0xb730 7944 add r1, pc 
0xb732 fef7b6ed blx #0xa2a0  ; {"target": "0xa2a0", "symbols": [], "plt_slot": "0x2d640", "relocations": [{"name": "strncmp", "type": 22}]}
0xb736 0028 cmp r0, #0 
0xb738 40f0b480 bne.w #0xb8a4 
0xb73c 07f1b000 add.w r0, r7, #0xb0 
0xb740 fef726ed blx #0xa190  ; {"target": "0xa190", "symbols": [], "plt_slot": "0x2d5e8", "relocations": [{"name": "_ZNSt4pairISt17_Rb_tree_iteratorIS_IKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEES6_EC1Ev", "type": 22}]}
0xb744 07f1c400 add.w r0, r7, #0xc4 
0xb748 f968 ldr r1, [r7, #0xc] 
0xb74a fef75aeb blx #0x9e00  ; {"target": "0x9e00", "symbols": [], "plt_slot": "0x2d4c0", "relocations": [{"name": "_ZN14CmnViewInhUtilC1EP15ViewBaseProduct", "type": 22}]}
0xb74e 07f12400 add.w r0, r7, #0x24 
0xb752 fef792eb blx #0x9e78  ; {"target": "0x9e78", "symbols": [], "plt_slot": "0x2d4e8", "relocations": [{"name": "_ZN14CmnViewExpModeC1Ev", "type": 22}]}
0xb756 07f1c400 add.w r0, r7, #0xc4 
0xb75a 1621 movs r1, #0x16 
0xb75c 0322 movs r2, #3 
0xb75e 0123 movs r3, #1 
0xb760 fef7c8eb blx #0x9ef4  ; {"target": "0x9ef4", "symbols": [], "plt_slot": "0x2d510", "relocations": [{"name": "_ZN14CmnViewInhUtil10isFactorOnEiib", "type": 22}]}
0xb764 e0b9 cbnz r0, #0xb7a0 
0xb766 07f12400 add.w r0, r7, #0x24 
0xb76a f968 ldr r1, [r7, #0xc] 
0xb76c fef720ec blx #0x9fb0  ; {"target": "0x9fb0", "symbols": [], "plt_slot": "0x2d54c", "relocations": [{"name": "_ZN14CmnViewExpMode15getShootingModeEP15ViewBaseProduct", "type": 22}]}
0xb770 0128 cmp r0, #1 
0xb772 8146 mov sb, r0 
0xb774 16d1 bne #0xb7a4 
0xb776 b8f1290f cmp.w r8, #0x29 
0xb77a 13d1 bne #0xb7a4 
0xb77c 2846 mov r0, r5 
0xb77e 40f2bb11 movw r1, #0x1bb 
0xb782 fef782ea blx #0x9c88  ; {"target": "0x9c88", "symbols": [], "plt_slot": "0x2d444", "relocations": [{"name": "_ZN9PrmNumber3GETEPK9ParamListm", "type": 22}]}
0xb786 68b1 cbz r0, #0xb7a4 
0xb788 fef786ec blx #0xa098  ; {"target": "0xa098", "symbols": [], "plt_slot": "0x2d598", "relocations": [{"name": "_ZNK9PrmNumber9getNumberEv", "type": 22}]}
0xb78c c0b2 uxtb r0, r0 
0xb78e 87f8c000 strb.w r0, [r7, #0xc0] 
0xb792 38b9 cbnz r0, #0xb7a4 
0xb794 ae48 ldr r0, [pc, #0x2b8]  ; literal 0xba50 = 0x1070105
0xb796 07f1c001 add.w r1, r7, #0xc0 
0xb79a fef7baec blx #0xa110  ; {"target": "0xa110", "symbols": [], "plt_slot": "0x2d5c0", "relocations": [{"name": "_ZN13BackupManager10Bkup_WriteEiPKv", "type": 22}]}
0xb79e 01e0 b #0xb7a4  ; {"target": "0xb7a4", "symbols": []}
0xb7a0 4ff00109 mov.w sb, #1 
0xb7a4 07f1a800 add.w r0, r7, #0xa8 
0xb7a8 4146 mov r1, r8 
0xb7aa 4a46 mov r2, sb 
0xb7ac fef77ceb blx #0x9ea8  ; {"target": "0x9ea8", "symbols": [], "plt_slot": "0x2d4f8", "relocations": [{"name": "_ZN9CmnMRUtil20dro_hdr_exe_case_keyC1Emi", "type": 22}]}
0xb7b0 07f11809 add.w sb, r7, #0x18 
0xb7b4 04f5a871 add.w r1, r4, #0x150 
0xb7b8 4846 mov r0, sb 
0xb7ba 07f1a802 add.w r2, r7, #0xa8 
0xb7be fef732eb blx #0x9e24  ; {"target": "0x9e24", "symbols": [], "plt_slot": "0x2d4cc", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil20dro_hdr_exe_case_keyENS0_22dro_hdr_exe_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb7c2 99e80300 ldm.w sb, {r0, r1} 
0xb7c6 07f1b00a add.w sl, r7, #0xb0 
0xb7ca 8ae80300 stm.w sl, {r0, r1} 
0xb7ce 5046 mov r0, sl 
0xb7d0 07f1b401 add.w r1, r7, #0xb4 
0xb7d4 fef7dce8 blx #0x9990  ; {"target": "0x9990", "symbols": [], "plt_slot": "0x2d350", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEneERKS6_", "type": 22}]}
0xb7d8 0028 cmp r0, #0 
0xb7da 4dd0 beq #0xb878 
0xb7dc 5046 mov r0, sl 
0xb7de fef7a8eb blx #0x9f30  ; {"target": "0x9f30", "symbols": [], "plt_slot": "0x2d524", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEptEv", "type": 22}]}
0xb7e2 8668 ldr r6, [r0, #8] 
0xb7e4 d0f80c80 ldr.w r8, [r0, #0xc] 
0xb7e8 46b9 cbnz r6, #0xb7fc 
0xb7ea 002d cmp r5, #0 
0xb7ec 4ad0 beq #0xb884 
0xb7ee 2846 mov r0, r5 
0xb7f0 fef716ec blx #0xa020  ; {"target": "0xa020", "symbols": [], "plt_slot": "0x2d570", "relocations": [{"name": "_ZN9ParamListD1Ev", "type": 22}]}
0xb7f4 2846 mov r0, r5 
0xb7f6 fef7e8e8 blx #0x99c8  ; {"target": "0x99c8", "symbols": [], "plt_slot": "0x2d360", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xb7fa 43e0 b #0xb884  ; {"target": "0xb884", "symbols": []}
0xb7fc 0820 movs r0, #8 
0xb7fe fef774eb blx #0x9ee8  ; {"target": "0x9ee8", "symbols": [], "plt_slot": "0x2d50c", "relocations": [{"name": "_Znwj", "type": 22}]}
0xb802 8146 mov sb, r0 
0xb804 8246 mov sl, r0 
0xb806 fef732e9 blx #0x9a6c  ; {"target": "0x9a6c", "symbols": [], "plt_slot": "0x2d394", "relocations": [{"name": "_ZN9ParamListC1Ev", "type": 22}]}
0xb80a 25e0 b #0xb858  ; {"target": "0xb858", "symbols": []}
0xb80c 07f1b000 add.w r0, r7, #0xb0 
0xb810 fef78eeb blx #0x9f30  ; {"target": "0x9f30", "symbols": [], "plt_slot": "0x2d524", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEptEv", "type": 22}]}
0xb814 0346 mov r3, r0 
0xb816 2846 mov r0, r5 
0xb818 1969 ldr r1, [r3, #0x10] 
0xb81a fef736ea blx #0x9c88  ; {"target": "0x9c88", "symbols": [], "plt_slot": "0x2d444", "relocations": [{"name": "_ZN9PrmNumber3GETEPK9ParamListm", "type": 22}]}
0xb81e 8346 mov fp, r0 
0xb820 a8b1 cbz r0, #0xb84e 
0xb822 07f1b000 add.w r0, r7, #0xb0 
0xb826 fef784eb blx #0x9f30  ; {"target": "0x9f30", "symbols": [], "plt_slot": "0x2d524", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEptEv", "type": 22}]}
0xb82a 4069 ldr r0, [r0, #0x14] 
0xb82c b860 str r0, [r7, #8] 
0xb82e 5846 mov r0, fp 
0xb830 fef732ec blx #0xa098  ; {"target": "0xa098", "symbols": [], "plt_slot": "0x2d598", "relocations": [{"name": "_ZNK9PrmNumber9getNumberEv", "type": 22}]}
0xb834 7860 str r0, [r7, #4] 
0xb836 1020 movs r0, #0x10 
0xb838 fef756eb blx #0x9ee8  ; {"target": "0x9ee8", "symbols": [], "plt_slot": "0x2d50c", "relocations": [{"name": "_Znwj", "type": 22}]}
0xb83c 8346 mov fp, r0 
0xb83e 7968 ldr r1, [r7, #4] 
0xb840 fef7ccec blx #0xa1dc  ; {"target": "0xa1dc", "symbols": [], "plt_slot": "0x2d600", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0xb844 4846 mov r0, sb 
0xb846 b968 ldr r1, [r7, #8] 
0xb848 5a46 mov r2, fp 
0xb84a fef766eb blx #0x9f18  ; {"target": "0x9f18", "symbols": [], "plt_slot": "0x2d51c", "relocations": [{"name": "_ZN9ParamList3addEmP9ParamBase", "type": 22}]}
0xb84e 07f1b000 add.w r0, r7, #0xb0 
0xb852 0021 movs r1, #0 
0xb854 fef730e9 blx #0x9ab8  ; {"target": "0x9ab8", "symbols": [], "plt_slot": "0x2d3ac", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEppEi", "type": 22}]}
0xb858 07f1b000 add.w r0, r7, #0xb0 
0xb85c 07f1b401 add.w r1, r7, #0xb4 
0xb860 fef796e8 blx #0x9990  ; {"target": "0x9990", "symbols": [], "plt_slot": "0x2d350", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEneERKS6_", "type": 22}]}
0xb864 0028 cmp r0, #0 
0xb866 d1d1 bne #0xb80c 
0xb868 3db1 cbz r5, #0xb87a 
0xb86a 2846 mov r0, r5 
0xb86c fef7d8eb blx #0xa020  ; {"target": "0xa020", "symbols": [], "plt_slot": "0x2d570", "relocations": [{"name": "_ZN9ParamListD1Ev", "type": 22}]}
0xb870 2846 mov r0, r5 
0xb872 fef7aae8 blx #0x99c8  ; {"target": "0x99c8", "symbols": [], "plt_slot": "0x2d360", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xb876 00e0 b #0xb87a  ; {"target": "0xb87a", "symbols": []}
0xb878 aa46 mov sl, r5 
0xb87a 07f12400 add.w r0, r7, #0x24 
0xb87e fef77cec blx #0xa178  ; {"target": "0xa178", "symbols": [], "plt_slot": "0x2d5e0", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xb882 04e0 b #0xb88e  ; {"target": "0xb88e", "symbols": []}
0xb884 07f12400 add.w r0, r7, #0x24 
0xb888 fef776ec blx #0xa178  ; {"target": "0xa178", "symbols": [], "plt_slot": "0x2d5e0", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xb88c 05e0 b #0xb89a  ; {"target": "0xb89a", "symbols": []}
0xb88e 07f1c400 add.w r0, r7, #0xc4 
0xb892 5546 mov r5, sl 
0xb894 fef782ec blx #0xa19c  ; {"target": "0xa19c", "symbols": [], "plt_slot": "0x2d5ec", "relocations": [{"name": "_ZN14CmnViewInhUtilD1Ev", "type": 22}]}
0xb898 04e0 b #0xb8a4  ; {"target": "0xb8a4", "symbols": []}
0xb89a 07f1c400 add.w r0, r7, #0xc4 
0xb89e fef77eec blx #0xa19c  ; {"target": "0xa19c", "symbols": [], "plt_slot": "0x2d5ec", "relocations": [{"name": "_ZN14CmnViewInhUtilD1Ev", "type": 22}]}
0xb8a2 e8e1 b #0xbc76  ; {"target": "0xbc76", "symbols": []}
0xb8a4 3046 mov r0, r6 
0xb8a6 4146 mov r1, r8 
0xb8a8 2a46 mov r2, r5 
0xb8aa fef7d2eb blx #0xa050  ; {"target": "0xa050", "symbols": [], "plt_slot": "0x2d580", "relocations": [{"name": "_ZN13viewManagerIf19requestModelExecuteEPKcmP9ParamList", "type": 22}]}
0xb8ae 002d cmp r5, #0 
0xb8b0 00f0e181 beq.w #0xbc76 
0xb8b4 2046 mov r0, r4 
0xb8b6 fef77ce9 blx #0x9bb0  ; {"target": "0x9bb0", "symbols": [], "plt_slot": "0x2d3fc", "relocations": [{"name": "_ZN9CmnMRUtil4isMREv", "type": 22}]}
0xb8ba 8146 mov sb, r0 
0xb8bc 0028 cmp r0, #0 
0xb8be 00f0d780 beq.w #0xba70 
0xb8c2 3146 mov r1, r6 
0xb8c4 4246 mov r2, r8 
0xb8c6 07f11009 add.w sb, r7, #0x10 
0xb8ca 07f1a000 add.w r0, r7, #0xa0 
0xb8ce fef72eed blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb8d2 4846 mov r0, sb 
0xb8d4 04f13001 add.w r1, r4, #0x30 
0xb8d8 07f1a002 add.w r2, r7, #0xa0 
0xb8dc fef702e8 blx #0x98e4  ; {"target": "0x98e4", "symbols": [], "plt_slot": "0x2d318", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb8e0 99e80300 ldm.w sb, {r0, r1} 
0xb8e4 07f1b80a add.w sl, r7, #0xb8 
0xb8e8 0023 movs r3, #0 
0xb8ea 2a46 mov r2, r5 
0xb8ec 4ff0010b mov.w fp, #1 
0xb8f0 8ae80300 stm.w sl, {r0, r1} 
0xb8f4 2046 mov r0, r4 
0xb8f6 5146 mov r1, sl 
0xb8f8 cdf800b0 str.w fp, [sp] 
0xb8fc fef7f0eb blx #0xa0e0  ; {"target": "0xa0e0", "symbols": [], "plt_slot": "0x2d5b0", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xb900 2046 mov r0, r4 
0xb902 5449 ldr r1, [pc, #0x150]  ; literal 0xba54 = 0x107085c
0xb904 fef7a8ec blx #0xa258  ; {"target": "0xa258", "symbols": [], "plt_slot": "0x2d628", "relocations": [{"name": "_ZN9CmnMRUtil19get_backup_value_mrEi", "type": 22}]}
0xb908 0228 cmp r0, #2 
0xb90a 02d0 beq #0xb912 
0xb90c 0328 cmp r0, #3 
0xb90e 32d1 bne #0xb976 
0xb910 17e0 b #0xb942  ; {"target": "0xb942", "symbols": []}
0xb912 3146 mov r1, r6 
0xb914 4246 mov r2, r8 
0xb916 07f19800 add.w r0, r7, #0x98 
0xb91a fef708ed blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb91e 4846 mov r0, sb 
0xb920 04f16001 add.w r1, r4, #0x60 
0xb924 07f19802 add.w r2, r7, #0x98 
0xb928 fdf7dcef blx #0x98e4  ; {"target": "0x98e4", "symbols": [], "plt_slot": "0x2d318", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb92c 99e80300 ldm.w sb, {r0, r1} 
0xb930 2a46 mov r2, r5 
0xb932 0023 movs r3, #0 
0xb934 8ae80300 stm.w sl, {r0, r1} 
0xb938 2046 mov r0, r4 
0xb93a cdf800b0 str.w fp, [sp] 
0xb93e 5146 mov r1, sl 
0xb940 17e0 b #0xb972  ; {"target": "0xb972", "symbols": []}
0xb942 3146 mov r1, r6 
0xb944 4246 mov r2, r8 
0xb946 07f19000 add.w r0, r7, #0x90 
0xb94a fef7f0ec blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb94e 4846 mov r0, sb 
0xb950 04f17801 add.w r1, r4, #0x78 
0xb954 07f19002 add.w r2, r7, #0x90 
0xb958 fdf7c4ef blx #0x98e4  ; {"target": "0x98e4", "symbols": [], "plt_slot": "0x2d318", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb95c 99e80300 ldm.w sb, {r0, r1} 
0xb960 2a46 mov r2, r5 
0xb962 04f11803 add.w r3, r4, #0x18 
0xb966 8ae80300 stm.w sl, {r0, r1} 
0xb96a 2046 mov r0, r4 
0xb96c 5146 mov r1, sl 
0xb96e cdf800b0 str.w fp, [sp] 
0xb972 fef7b6eb blx #0xa0e0  ; {"target": "0xa0e0", "symbols": [], "plt_slot": "0x2d5b0", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xb976 3146 mov r1, r6 
0xb978 4246 mov r2, r8 
0xb97a 07f11009 add.w sb, r7, #0x10 
0xb97e 07f18800 add.w r0, r7, #0x88 
0xb982 fef7d4ec blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb986 4846 mov r0, sb 
0xb988 04f1a801 add.w r1, r4, #0xa8 
0xb98c 07f18802 add.w r2, r7, #0x88 
0xb990 fdf7a8ef blx #0x98e4  ; {"target": "0x98e4", "symbols": [], "plt_slot": "0x2d318", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb994 99e80300 ldm.w sb, {r0, r1} 
0xb998 07f1b80a add.w sl, r7, #0xb8 
0xb99c 04f11803 add.w r3, r4, #0x18 
0xb9a0 2a46 mov r2, r5 
0xb9a2 fb60 str r3, [r7, #0xc] 
0xb9a4 8ae80300 stm.w sl, {r0, r1} 
0xb9a8 2046 mov r0, r4 
0xb9aa 5146 mov r1, sl 
0xb9ac 4ff0010b mov.w fp, #1 
0xb9b0 cdf800b0 str.w fp, [sp] 
0xb9b4 fef794eb blx #0xa0e0  ; {"target": "0xa0e0", "symbols": [], "plt_slot": "0x2d5b0", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xb9b8 2046 mov r0, r4 
0xb9ba 2749 ldr r1, [pc, #0x9c]  ; literal 0xba58 = 0x10703a1
0xb9bc fef74cec blx #0xa258  ; {"target": "0xa258", "symbols": [], "plt_slot": "0x2d628", "relocations": [{"name": "_ZN9CmnMRUtil19get_backup_value_mrEi", "type": 22}]}
0xb9c0 0328 cmp r0, #3 
0xb9c2 02d0 beq #0xb9ca 
0xb9c4 0428 cmp r0, #4 
0xb9c6 25d1 bne #0xba14 
0xb9c8 0be0 b #0xb9e2  ; {"target": "0xb9e2", "symbols": []}
0xb9ca 3146 mov r1, r6 
0xb9cc 4246 mov r2, r8 
0xb9ce 07f18000 add.w r0, r7, #0x80 
0xb9d2 fef7acec blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb9d6 4846 mov r0, sb 
0xb9d8 04f1d801 add.w r1, r4, #0xd8 
0xb9dc 07f18002 add.w r2, r7, #0x80 
0xb9e0 0ae0 b #0xb9f8  ; {"target": "0xb9f8", "symbols": []}
0xb9e2 3146 mov r1, r6 
0xb9e4 4246 mov r2, r8 
0xb9e6 07f17800 add.w r0, r7, #0x78 
0xb9ea fef7a0ec blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb9ee 4846 mov r0, sb 
0xb9f0 04f1c001 add.w r1, r4, #0xc0 
0xb9f4 07f17802 add.w r2, r7, #0x78 
0xb9f8 fdf774ef blx #0x98e4  ; {"target": "0x98e4", "symbols": [], "plt_slot": "0x2d318", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb9fc 99e80300 ldm.w sb, {r0, r1} 
0xba00 2a46 mov r2, r5 
0xba02 fb68 ldr r3, [r7, #0xc] 
0xba04 8ae80300 stm.w sl, {r0, r1} 
0xba08 2046 mov r0, r4 
0xba0a 5146 mov r1, sl 
0xba0c cdf800b0 str.w fp, [sp] 
0xba10 fef766eb blx #0xa0e0  ; {"target": "0xa0e0", "symbols": [], "plt_slot": "0x2d5b0", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xba14 3146 mov r1, r6 
0xba16 4246 mov r2, r8 
0xba18 07f11006 add.w r6, r7, #0x10 
0xba1c 07f17000 add.w r0, r7, #0x70 
0xba20 fef784ec blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xba24 3046 mov r0, r6 
0xba26 04f14801 add.w r1, r4, #0x48 
0xba2a 07f17002 add.w r2, r7, #0x70 
0xba2e fdf75aef blx #0x98e4  ; {"target": "0x98e4", "symbols": [], "plt_slot": "0x2d318", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xba32 96e80300 ldm.w r6, {r0, r1} 
0xba36 07f1b802 add.w r2, r7, #0xb8 
0xba3a 0023 movs r3, #0 
0xba3c 82e80300 stm.w r2, {r0, r1} 
0xba40 1146 mov r1, r2 
0xba42 2046 mov r0, r4 
0xba44 2a46 mov r2, r5 
0xba46 0093 str r3, [sp] 
0xba48 fef74aeb blx #0xa0e0  ; {"target": "0xa0e0", "symbols": [], "plt_slot": "0x2d5b0", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xba4c 13e1 b #0xbc76  ; {"target": "0xbc76", "symbols": []}
0xba4e 00bf nop  
0xba50 0501 lsls r5, r0, #4 
0xba52 0701 lsls r7, r0, #4 
0xba54 5c08 lsrs r4, r3, #1 
0xba56 0701 lsls r7, r0, #4 
0xba58 a103 lsls r1, r4, #0xe 
0xba5a 0701 lsls r7, r0, #4 
0xba5c 7d90 str r0, [sp, #0x1f4] 
0xba5e 0100 movs r1, r0 
0xba60 0b91 str r1, [sp, #0x2c] 
0xba62 0100 movs r1, r0 
0xba64 5790 str r0, [sp, #0x15c] 
0xba66 0100 movs r1, r0 
0xba68 3490 str r0, [sp, #0xd0] 
0xba6a 0100 movs r1, r0 
0xba6c 3590 str r0, [sp, #0xd4] 
0xba6e 0100 movs r1, r0 
0xba70 3146 mov r1, r6 
0xba72 4246 mov r2, r8 
0xba74 07f1100a add.w sl, r7, #0x10 
0xba78 07f16800 add.w r0, r7, #0x68 
0xba7c fef756ec blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xba80 5046 mov r0, sl 
0xba82 04f1a801 add.w r1, r4, #0xa8 
0xba86 07f16802 add.w r2, r7, #0x68 
0xba8a fdf72cef blx #0x98e4  ; {"target": "0x98e4", "symbols": [], "plt_slot": "0x2d318", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xba8e 9ae80300 ldm.w sl, {r0, r1} 
0xba92 07f1b80b add.w fp, r7, #0xb8 
0xba96 2a46 mov r2, r5 
0xba98 4b46 mov r3, sb 
0xba9a 8be80300 stm.w fp, {r0, r1} 
0xba9e 2046 mov r0, r4 
0xbaa0 5946 mov r1, fp 
0xbaa2 cdf80090 str.w sb, [sp] 
0xbaa6 fef71ceb blx #0xa0e0  ; {"target": "0xa0e0", "symbols": [], "plt_slot": "0x2d5b0", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xbaaa 2046 mov r0, r4 
0xbaac 7449 ldr r1, [pc, #0x1d0]  ; literal 0xbc80 = 0x1070087
0xbaae fef7a4e8 blx #0x9bf8  ; {"target": "0x9bf8", "symbols": [], "plt_slot": "0x2d414", "relocations": [{"name": "_ZN9CmnMRUtil16get_backup_valueEi", "type": 22}]}
0xbab2 0328 cmp r0, #3 
0xbab4 02d0 beq #0xbabc 
0xbab6 0428 cmp r0, #4 
0xbab8 25d1 bne #0xbb06 
0xbaba 0be0 b #0xbad4  ; {"target": "0xbad4", "symbols": []}
0xbabc 3146 mov r1, r6 
0xbabe 4246 mov r2, r8 
0xbac0 07f16000 add.w r0, r7, #0x60 
0xbac4 fef732ec blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbac8 5046 mov r0, sl 
0xbaca 04f1d801 add.w r1, r4, #0xd8 
0xbace 07f16002 add.w r2, r7, #0x60 
0xbad2 0ae0 b #0xbaea  ; {"target": "0xbaea", "symbols": []}
0xbad4 3146 mov r1, r6 
0xbad6 4246 mov r2, r8 
0xbad8 07f15800 add.w r0, r7, #0x58 
0xbadc fef726ec blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbae0 5046 mov r0, sl 
0xbae2 04f1c001 add.w r1, r4, #0xc0 
0xbae6 07f15802 add.w r2, r7, #0x58 
0xbaea fdf7fcee blx #0x98e4  ; {"target": "0x98e4", "symbols": [], "plt_slot": "0x2d318", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xbaee 9ae80300 ldm.w sl, {r0, r1} 
0xbaf2 2a46 mov r2, r5 
0xbaf4 4b46 mov r3, sb 
0xbaf6 8be80300 stm.w fp, {r0, r1} 
0xbafa 2046 mov r0, r4 
0xbafc 5946 mov r1, fp 
0xbafe cdf80090 str.w sb, [sp] 
0xbb02 fef7eeea blx #0xa0e0  ; {"target": "0xa0e0", "symbols": [], "plt_slot": "0x2d5b0", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xbb06 07f12400 add.w r0, r7, #0x24 
0xbb0a fef7b6e9 blx #0x9e78  ; {"target": "0x9e78", "symbols": [], "plt_slot": "0x2d4e8", "relocations": [{"name": "_ZN14CmnViewExpModeC1Ev", "type": 22}]}
0xbb0e 07f12400 add.w r0, r7, #0x24 
0xbb12 f968 ldr r1, [r7, #0xc] 
0xbb14 fef74cea blx #0x9fb0  ; {"target": "0x9fb0", "symbols": [], "plt_slot": "0x2d54c", "relocations": [{"name": "_ZN14CmnViewExpMode15getShootingModeEP15ViewBaseProduct", "type": 22}]}
0xbb18 0328 cmp r0, #3 
0xbb1a 0dd1 bne #0xbb38 
0xbb1c 07f15000 add.w r0, r7, #0x50 
0xbb20 3146 mov r1, r6 
0xbb22 4246 mov r2, r8 
0xbb24 fef702ec blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbb28 07f11009 add.w sb, r7, #0x10 
0xbb2c 04f17801 add.w r1, r4, #0x78 
0xbb30 4846 mov r0, sb 
0xbb32 07f15002 add.w r2, r7, #0x50 
0xbb36 0ee0 b #0xbb56  ; {"target": "0xbb56", "symbols": []}
0xbb38 0228 cmp r0, #2 
0xbb3a 1bd1 bne #0xbb74 
0xbb3c 07f14800 add.w r0, r7, #0x48 
0xbb40 3146 mov r1, r6 
0xbb42 4246 mov r2, r8 
0xbb44 fef7f2eb blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbb48 07f11009 add.w sb, r7, #0x10 
0xbb4c 04f19001 add.w r1, r4, #0x90 
0xbb50 4846 mov r0, sb 
0xbb52 07f14802 add.w r2, r7, #0x48 
0xbb56 fdf7c6ee blx #0x98e4  ; {"target": "0x98e4", "symbols": [], "plt_slot": "0x2d318", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xbb5a 99e80300 ldm.w sb, {r0, r1} 
0xbb5e 07f1b802 add.w r2, r7, #0xb8 
0xbb62 0023 movs r3, #0 
0xbb64 82e80300 stm.w r2, {r0, r1} 
0xbb68 1146 mov r1, r2 
0xbb6a 2046 mov r0, r4 
0xbb6c 2a46 mov r2, r5 
0xbb6e 0093 str r3, [sp] 
0xbb70 fef7b6ea blx #0xa0e0  ; {"target": "0xa0e0", "symbols": [], "plt_slot": "0x2d5b0", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xbb74 07f1c801 add.w r1, r7, #0xc8 
0xbb78 0023 movs r3, #0 
0xbb7a 2046 mov r0, r4 
0xbb7c 41f8083d str r3, [r1, #-0x8]! 
0xbb80 fef75ee8 blx #0x9c40  ; {"target": "0x9c40", "symbols": [], "plt_slot": "0x2d42c", "relocations": [{"name": "_ZN9CmnMRUtil19getModeDialPositionEPi", "type": 22}]}
0xbb84 0028 cmp r0, #0 
0xbb86 56d0 beq #0xbc36 
0xbb88 d7f8c030 ldr.w r3, [r7, #0xc0] 
0xbb8c 0b2b cmp r3, #0xb 
0xbb8e 1dd0 beq #0xbbcc 
0xbb90 102b cmp r3, #0x10 
0xbb92 34d0 beq #0xbbfe 
0xbb94 0a2b cmp r3, #0xa 
0xbb96 4ed1 bne #0xbc36 
0xbb98 2846 mov r0, r5 
0xbb9a 4ff49571 mov.w r1, #0x12a 
0xbb9e fef774e8 blx #0x9c88  ; {"target": "0x9c88", "symbols": [], "plt_slot": "0x2d444", "relocations": [{"name": "_ZN9PrmNumber3GETEPK9ParamListm", "type": 22}]}
0xbba2 0028 cmp r0, #0 
0xbba4 47d0 beq #0xbc36 
0xbba6 fef778ea blx #0xa098  ; {"target": "0xa098", "symbols": [], "plt_slot": "0x2d598", "relocations": [{"name": "_ZNK9PrmNumber9getNumberEv", "type": 22}]}
0xbbaa 0138 subs r0, #1 
0xbbac 0328 cmp r0, #3 
0xbbae 42d8 bhi #0xbc36 
0xbbb0 07f14000 add.w r0, r7, #0x40 
0xbbb4 3146 mov r1, r6 
0xbbb6 4246 mov r2, r8 
0xbbb8 fef7b8eb blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbbbc 07f11006 add.w r6, r7, #0x10 
0xbbc0 04f1f001 add.w r1, r4, #0xf0 
0xbbc4 3046 mov r0, r6 
0xbbc6 07f14002 add.w r2, r7, #0x40 
0xbbca 25e0 b #0xbc18  ; {"target": "0xbc18", "symbols": []}
0xbbcc 2846 mov r0, r5 
0xbbce 4ff49571 mov.w r1, #0x12a 
0xbbd2 fef75ae8 blx #0x9c88  ; {"target": "0x9c88", "symbols": [], "plt_slot": "0x2d444", "relocations": [{"name": "_ZN9PrmNumber3GETEPK9ParamListm", "type": 22}]}
0xbbd6 70b3 cbz r0, #0xbc36 
0xbbd8 fef75eea blx #0xa098  ; {"target": "0xa098", "symbols": [], "plt_slot": "0x2d598", "relocations": [{"name": "_ZNK9PrmNumber9getNumberEv", "type": 22}]}
0xbbdc 0938 subs r0, #9 
0xbbde 1728 cmp r0, #0x17 
0xbbe0 29d8 bhi #0xbc36 
0xbbe2 07f13800 add.w r0, r7, #0x38 
0xbbe6 3146 mov r1, r6 
0xbbe8 4246 mov r2, r8 
0xbbea fef7a0eb blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbbee 07f11006 add.w r6, r7, #0x10 
0xbbf2 04f58471 add.w r1, r4, #0x108 
0xbbf6 3046 mov r0, r6 
0xbbf8 07f13802 add.w r2, r7, #0x38 
0xbbfc 0ce0 b #0xbc18  ; {"target": "0xbc18", "symbols": []}
0xbbfe 07f13000 add.w r0, r7, #0x30 
0xbc02 3146 mov r1, r6 
0xbc04 4246 mov r2, r8 
0xbc06 fef792eb blx #0xa32c  ; {"target": "0xa32c", "symbols": [], "plt_slot": "0x2d66c", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbc0a 07f11006 add.w r6, r7, #0x10 
0xbc0e 04f59071 add.w r1, r4, #0x120 
0xbc12 3046 mov r0, r6 
0xbc14 07f13002 add.w r2, r7, #0x30 
0xbc18 fdf764ee blx #0x98e4  ; {"target": "0x98e4", "symbols": [], "plt_slot": "0x2d318", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xbc1c 96e80300 ldm.w r6, {r0, r1} 
0xbc20 07f1b802 add.w r2, r7, #0xb8 
0xbc24 0023 movs r3, #0 
0xbc26 82e80300 stm.w r2, {r0, r1} 
0xbc2a 1146 mov r1, r2 
0xbc2c 2046 mov r0, r4 
0xbc2e 2a46 mov r2, r5 
0xbc30 0093 str r3, [sp] 
0xbc32 fef756ea blx #0xa0e0  ; {"target": "0xa0e0", "symbols": [], "plt_slot": "0x2d5b0", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xbc36 07f12400 add.w r0, r7, #0x24 
0xbc3a fef79eea blx #0xa178  ; {"target": "0xa178", "symbols": [], "plt_slot": "0x2d5e0", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xbc3e 1ae0 b #0xbc76  ; {"target": "0xbc76", "symbols": []}
0xbc40 4846 mov r0, sb 
0xbc42 fdf7c2ee blx #0x99c8  ; {"target": "0x99c8", "symbols": [], "plt_slot": "0x2d360", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xbc46 ffe7 b #0xbc48  ; {"target": "0xbc48", "symbols": []}
0xbc48 07f12400 add.w r0, r7, #0x24 
0xbc4c fef794ea blx #0xa178  ; {"target": "0xa178", "symbols": [], "plt_slot": "0x2d5e0", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xbc50 ffe7 b #0xbc52  ; {"target": "0xbc52", "symbols": []}
0xbc52 07f1c400 add.w r0, r7, #0xc4 
0xbc56 fef7a2ea blx #0xa19c  ; {"target": "0xa19c", "symbols": [], "plt_slot": "0x2d5ec", "relocations": [{"name": "_ZN14CmnViewInhUtilD1Ev", "type": 22}]}
0xbc5a 03e0 b #0xbc64  ; {"target": "0xbc64", "symbols": []}
0xbc5c 07f12400 add.w r0, r7, #0x24 
0xbc60 fef78aea blx #0xa178  ; {"target": "0xa178", "symbols": [], "plt_slot": "0x2d5e0", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xbc64 fdf756ef blx #0x9b14  ; {"target": "0x9b14", "symbols": [], "plt_slot": "0x2d3c8", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xbc68 2046 mov r0, r4 
0xbc6a fef74cea blx #0xa104  ; {"target": "0xa104", "symbols": [], "plt_slot": "0x2d5bc", "relocations": [{"name": "_ZN9CmnMRUtil5isDSCEv", "type": 22}]}
0xbc6e 0028 cmp r0, #0 
0xbc70 3ff456ad beq.w #0xb720 
0xbc74 41e5 b #0xb6fa  ; {"target": "0xb6fa", "symbols": []}
0xbc76 07f1cc07 add.w r7, r7, #0xcc 
0xbc7a bd46 mov sp, r7 
0xbc7c bde8f08f pop.w {r4, r5, r6, r7, r8, sb, sl, fp, pc} 
0xbc80 8700 lsls r7, r0, #2 
0xbc82 0701 lsls r7, r0, #4 
```

### _ZN9CmnMRUtil19requestModelExecuteEPKcmP9ParamList (0xbc85)
Decoded 26 / 26 bytes.
```text
0xbc84 b0b5 push {r4, r5, r7, lr} 
0xbc86 82b0 sub sp, #8 
0xbc88 0d46 mov r5, r1 
0xbc8a 1446 mov r4, r2 
0xbc8c 0021 movs r1, #0 
0xbc8e 0093 str r3, [sp] 
0xbc90 02af add r7, sp, #8 
0xbc92 2a46 mov r2, r5 
0xbc94 2346 mov r3, r4 
0xbc96 fef728eb blx #0xa2e8  ; {"target": "0xa2e8", "symbols": [], "plt_slot": "0x2d658", "relocations": [{"name": "_ZN9CmnMRUtil19requestModelExecuteEP8ViewBasePKcmP9ParamList", "type": 22}]}
0xbc9a bd46 mov sp, r7 
0xbc9c b0bd pop {r4, r5, r7, pc} 
```

## A7: lib/libScalarDaemon.so
SHA256: `58f28b1f0012a2b444e1d46a2f697412653e6388c66a17b4f5a9077cd29dd09f`

### _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm (0xd6695)
Decoded 56 / 56 bytes.
```text
0xd6694 0a4b ldr r3, [pc, #0x28]  ; literal 0xd66c0 = 0xee120
0xd6696 0b4a ldr r2, [pc, #0x2c]  ; literal 0xd66c4 = 0x3a88
0xd6698 7b44 add r3, pc 
0xd669a 80b5 push {r7, lr} 
0xd669c 00af add r7, sp, #0 
0xd669e 9b58 ldr r3, [r3, r2] 
0xd66a0 1b68 ldr r3, [r3] 
0xd66a2 53b9 cbnz r3, #0xd66ba 
0xd66a4 1946 mov r1, r3 
0xd66a6 084b ldr r3, [pc, #0x20]  ; literal 0xd66c8 = 0x6520e
0xd66a8 4ff4aa70 mov.w r0, #0x154 
0xd66ac 0122 movs r2, #1 
0xd66ae 7b44 add r3, pc 
0xd66b0 fff778ff bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd66b4 4ff0ff30 mov.w r0, #-1 
0xd66b8 80bd pop {r7, pc} 
0xd66ba 9847 blx r3  ; {}
0xd66bc 80bd pop {r7, pc} 
0xd66be 00bf nop  
0xd66c0 20e1 b #0xd6904  ; {"target": "0xd6904", "symbols": []}
0xd66c2 0e00 movs r6, r1 
0xd66c4 883a subs r2, #0x88 
0xd66c6 0000 movs r0, r0 
0xd66c8 0e52 strh r6, [r1, r0] 
0xd66ca 0600 movs r6, r0 
```

### _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdENS_9SYS_MODELEm (0xd66cd)
Decoded 20 / 20 bytes.
```text
0xd66cc b0b5 push {r4, r5, r7, lr} 
0xd66ce 00af add r7, sp, #0 
0xd66d0 0c46 mov r4, r1 
0xd66d2 faf714e8 blx #0xd06fc  ; {"target": "0xd06fc", "symbols": [], "plt_slot": "0x1c6c84", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE", "type": 22}]}
0xd66d6 2146 mov r1, r4 
0xd66d8 bde8b040 pop.w {r4, r5, r7, lr} 
0xd66dc f5f7c0bd b.w #0xcc260  ; {"target": "0xcc260", "symbols": [], "plt_slot": "0x1c5654", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xd7171)
Decoded 312 / 312 bytes.
```text
0xd7170 2de9f043 push.w {r4, r5, r6, r7, r8, sb, lr} 
0xd7174 89b0 sub sp, #0x24 
0xd7176 02af add r7, sp, #8 
0xd7178 0446 mov r4, r0 
0xd717a 9046 mov r8, r2 
0xd717c 7960 str r1, [r7, #4] 
0xd717e 04f11806 add.w r6, r4, #0x18 
0xd7182 f8f776e8 blx #0xcf270  ; {"target": "0xcf270", "symbols": [], "plt_slot": "0x1c65dc", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xd7186 07f11400 add.w r0, r7, #0x14 
0xd718a f9f75ce8 blx #0xd0244  ; {"target": "0xd0244", "symbols": [], "plt_slot": "0x1c6b00", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEC1Ev", "type": 22}]}
0xd718e 391d adds r1, r7, #4 
0xd7190 3046 mov r0, r6 
0xd7192 faf7c6ec blx #0xd1b20  ; {"target": "0xd1b20", "symbols": [], "plt_slot": "0x1c7310", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE4findERSA_", "type": 22}]}
0xd7196 7861 str r0, [r7, #0x14] 
0xd7198 3046 mov r0, r6 
0xd719a f7f724e9 blx #0xce3e4  ; {"target": "0xce3e4", "symbols": [], "plt_slot": "0x1c6128", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE3endEv", "type": 22}]}
0xd719e 07f11801 add.w r1, r7, #0x18 
0xd71a2 41f8080d str r0, [r1, #-0x8]! 
0xd71a6 07f11400 add.w r0, r7, #0x14 
0xd71aa faf79cec blx #0xd1ae4  ; {"target": "0xd1ae4", "symbols": [], "plt_slot": "0x1c72fc", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEeqERKSA_", "type": 22}]}
0xd71ae 68b1 cbz r0, #0xd71cc 
0xd71b0 7b68 ldr r3, [r7, #4] 
0xd71b2 4ff4aa70 mov.w r0, #0x154 
0xd71b6 0021 movs r1, #0 
0xd71b8 0122 movs r2, #1 
0xd71ba 0093 str r3, [sp] 
0xd71bc 364b ldr r3, [pc, #0xd8]  ; literal 0xd7298 = 0x6483d
0xd71be 7b44 add r3, pc 
0xd71c0 fff7f0f9 bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd71c4 2046 mov r0, r4 
0xd71c6 fbf714ed blx #0xd2bf0  ; {"target": "0xd2bf0", "symbols": [], "plt_slot": "0x1c7884", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xd71ca 5fe0 b #0xd728c  ; {"target": "0xd728c", "symbols": []}
0xd71cc 07f11400 add.w r0, r7, #0x14 
0xd71d0 f9f7b2ec blx #0xd0b38  ; {"target": "0xd0b38", "symbols": [], "plt_slot": "0x1c6de8", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEptEv", "type": 22}]}
0xd71d4 051d adds r5, r0, #4 
0xd71d6 07f10c00 add.w r0, r7, #0xc 
0xd71da f3f7d0e9 blx #0xca57c  ; {"target": "0xca57c", "symbols": [], "plt_slot": "0x1c4cf8", "relocations": [{"name": "_ZNSt14_List_iteratorIPN12SCALARDAEMON15SDEventObserverEEC1Ev", "type": 22}]}
0xd71de 2846 mov r0, r5 
0xd71e0 f3f7f2e8 blx #0xca3c8  ; {"target": "0xca3c8", "symbols": [], "plt_slot": "0x1c4c6c", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE5beginEv", "type": 22}]}
0xd71e4 f860 str r0, [r7, #0xc] 
0xd71e6 34e0 b #0xd7252  ; {"target": "0xd7252", "symbols": []}
0xd71e8 07f10c00 add.w r0, r7, #0xc 
0xd71ec faf7a2ee blx #0xd1f34  ; {"target": "0xd1f34", "symbols": [], "plt_slot": "0x1c7464", "relocations": [{"name": "_ZNKSt14_List_iteratorIPN12SCALARDAEMON15SDEventObserverEEdeEv", "type": 22}]}
0xd71f0 0368 ldr r3, [r0] 
0xd71f2 4345 cmp r3, r8 
0xd71f4 29d1 bne #0xd724a 
0xd71f6 f968 ldr r1, [r7, #0xc] 
0xd71f8 2846 mov r0, r5 
0xd71fa f5f7eaef blx #0xcd1d0  ; {"target": "0xcd1d0", "symbols": [], "plt_slot": "0x1c5b4c", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE5eraseESt14_List_iteratorIS2_E", "type": 22}]}
0xd71fe 7868 ldr r0, [r7, #4] 
0xd7200 f8f70eed blx #0xcfc20  ; {"target": "0xcfc20", "symbols": [], "plt_slot": "0x1c6900", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE", "type": 22}]}
0xd7204 254b ldr r3, [pc, #0x94]  ; literal 0xd729c = 0x64845
0xd7206 0021 movs r1, #0 
0xd7208 0322 movs r2, #3 
0xd720a 7b44 add r3, pc 
0xd720c 8de80101 stm.w sp, {r0, r8} 
0xd7210 4ff4aa70 mov.w r0, #0x154 
0xd7214 fff7c6f9 bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd7218 2846 mov r0, r5 
0xd721a f9f70eec blx #0xd0a38  ; {"target": "0xd0a38", "symbols": [], "plt_slot": "0x1c6d94", "relocations": [{"name": "_ZNKSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE5emptyEv", "type": 22}]}
0xd721e 78b1 cbz r0, #0xd7240 
0xd7220 7969 ldr r1, [r7, #0x14] 
0xd7222 3046 mov r0, r6 
0xd7224 f8f768ea blx #0xcf6f8  ; {"target": "0xcf6f8", "symbols": [], "plt_slot": "0x1c6754", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE5eraseESt17_Rb_tree_iteratorISB_E", "type": 22}]}
0xd7228 7868 ldr r0, [r7, #4] 
0xd722a f8f7faec blx #0xcfc20  ; {"target": "0xcfc20", "symbols": [], "plt_slot": "0x1c6900", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE", "type": 22}]}
0xd722e 1c4b ldr r3, [pc, #0x70]  ; literal 0xd72a0 = 0x64852
0xd7230 0021 movs r1, #0 
0xd7232 0322 movs r2, #3 
0xd7234 7b44 add r3, pc 
0xd7236 0090 str r0, [sp] 
0xd7238 4ff4aa70 mov.w r0, #0x154 
0xd723c fff7b2f9 bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd7240 2046 mov r0, r4 
0xd7242 fbf7d6ec blx #0xd2bf0  ; {"target": "0xd2bf0", "symbols": [], "plt_slot": "0x1c7884", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xd7246 0020 movs r0, #0 
0xd7248 21e0 b #0xd728e  ; {"target": "0xd728e", "symbols": []}
0xd724a 07f10c00 add.w r0, r7, #0xc 
0xd724e f6f71ae9 blx #0xcd484  ; {"target": "0xcd484", "symbols": [], "plt_slot": "0x1c5c30", "relocations": [{"name": "_ZNSt14_List_iteratorIPN12SCALARDAEMON15SDEventObserverEEppEv", "type": 22}]}
0xd7252 2846 mov r0, r5 
0xd7254 f2f722ef blx #0xca09c  ; {"target": "0xca09c", "symbols": [], "plt_slot": "0x1c4b64", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE3endEv", "type": 22}]}
0xd7258 07f10801 add.w r1, r7, #8 
0xd725c b860 str r0, [r7, #8] 
0xd725e 07f10c00 add.w r0, r7, #0xc 
0xd7262 f8f700e8 blx #0xcf264  ; {"target": "0xcf264", "symbols": [], "plt_slot": "0x1c65d8", "relocations": [{"name": "_ZNKSt14_List_iteratorIPN12SCALARDAEMON15SDEventObserverEEneERKS3_", "type": 22}]}
0xd7266 8146 mov sb, r0 
0xd7268 0028 cmp r0, #0 
0xd726a bdd1 bne #0xd71e8 
0xd726c 2046 mov r0, r4 
0xd726e fbf7c0ec blx #0xd2bf0  ; {"target": "0xd2bf0", "symbols": [], "plt_slot": "0x1c7884", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xd7272 7868 ldr r0, [r7, #4] 
0xd7274 f8f7d4ec blx #0xcfc20  ; {"target": "0xcfc20", "symbols": [], "plt_slot": "0x1c6900", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE", "type": 22}]}
0xd7278 0a4b ldr r3, [pc, #0x28]  ; literal 0xd72a4 = 0x64836
0xd727a 4946 mov r1, sb 
0xd727c 0122 movs r2, #1 
0xd727e 7b44 add r3, pc 
0xd7280 8de80101 stm.w sp, {r0, r8} 
0xd7284 4ff4aa70 mov.w r0, #0x154 
0xd7288 fff78cf9 bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd728c 0220 movs r0, #2 
0xd728e 07f11c07 add.w r7, r7, #0x1c 
0xd7292 bd46 mov sp, r7 
0xd7294 bde8f083 pop.w {r4, r5, r6, r7, r8, sb, pc} 
0xd7298 3d48 ldr r0, [pc, #0xf4]  ; literal 0xd7390 = 0x46204602
0xd729a 0600 movs r6, r0 
0xd729c 4548 ldr r0, [pc, #0x114]  ; literal 0xd73b4 = 0xf8404611
0xd729e 0600 movs r6, r0 
0xd72a0 5248 ldr r0, [pc, #0x148]  ; literal 0xd73ec = 0x3b04f840
0xd72a2 0600 movs r6, r0 
0xd72a4 3648 ldr r0, [pc, #0xd8]  ; literal 0xd7380 = 0xf7fa4628
0xd72a6 0600 movs r6, r0 
```

### _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xd77e5)
Decoded 276 / 276 bytes.
```text
0xd77e4 f0b5 push {r4, r5, r6, r7, lr} 
0xd77e6 93b0 sub sp, #0x4c 
0xd77e8 02af add r7, sp, #8 
0xd77ea 0546 mov r5, r0 
0xd77ec 3a60 str r2, [r7] 
0xd77ee 05f11804 add.w r4, r5, #0x18 
0xd77f2 7960 str r1, [r7, #4] 
0xd77f4 f7f73ced blx #0xcf270  ; {"target": "0xcf270", "symbols": [], "plt_slot": "0x1c65dc", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xd77f8 07f13c00 add.w r0, r7, #0x3c 
0xd77fc f8f722ed blx #0xd0244  ; {"target": "0xd0244", "symbols": [], "plt_slot": "0x1c6b00", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEC1Ev", "type": 22}]}
0xd7800 391d adds r1, r7, #4 
0xd7802 2046 mov r0, r4 
0xd7804 faf78ce9 blx #0xd1b20  ; {"target": "0xd1b20", "symbols": [], "plt_slot": "0x1c7310", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE4findERSA_", "type": 22}]}
0xd7808 f863 str r0, [r7, #0x3c] 
0xd780a 2046 mov r0, r4 
0xd780c f6f7eaed blx #0xce3e4  ; {"target": "0xce3e4", "symbols": [], "plt_slot": "0x1c6128", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE3endEv", "type": 22}]}
0xd7810 07f14001 add.w r1, r7, #0x40 
0xd7814 41f8080d str r0, [r1, #-0x8]! 
0xd7818 07f13c00 add.w r0, r7, #0x3c 
0xd781c faf762e9 blx #0xd1ae4  ; {"target": "0xd1ae4", "symbols": [], "plt_slot": "0x1c72fc", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEeqERKSA_", "type": 22}]}
0xd7820 a0b3 cbz r0, #0xd788c 
0xd7822 07f13000 add.w r0, r7, #0x30 
0xd7826 f4f71aec blx #0xcc05c  ; {"target": "0xcc05c", "symbols": [], "plt_slot": "0x1c55ac", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EEC1Ev", "type": 22}]}
0xd782a 07f13000 add.w r0, r7, #0x30 
0xd782e 3946 mov r1, r7 
0xd7830 f4f7c8ef blx #0xcc7c4  ; {"target": "0xcc7c4", "symbols": [], "plt_slot": "0x1c5810", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE9push_backERKS2_", "type": 22}]}
0xd7834 07f12800 add.w r0, r7, #0x28 
0xd7838 07f13001 add.w r1, r7, #0x30 
0xd783c 7e68 ldr r6, [r7, #4] 
0xd783e f9f7d0e9 blx #0xd0be0  ; {"target": "0xd0be0", "symbols": [], "plt_slot": "0x1c6e20", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EEC1ERKS4_", "type": 22}]}
0xd7842 07f11400 add.w r0, r7, #0x14 
0xd7846 3146 mov r1, r6 
0xd7848 07f12802 add.w r2, r7, #0x28 
0xd784c f3f754e9 blx #0xcaaf8  ; {"target": "0xcaaf8", "symbols": [], "plt_slot": "0x1c4ebc", "relocations": [{"name": "_ZSt9make_pairIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EEESt4pairIT_T0_ES8_S9_", "type": 22}]}
0xd7850 07f10800 add.w r0, r7, #8 
0xd7854 07f11401 add.w r1, r7, #0x14 
0xd7858 f4f76aeb blx #0xcbf30  ; {"target": "0xcbf30", "symbols": [], "plt_slot": "0x1c5548", "relocations": [{"name": "_ZNSt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS5_EEEC1IS1_S7_EERKS_IT_T0_E", "type": 22}]}
0xd785c 07f12000 add.w r0, r7, #0x20 
0xd7860 2146 mov r1, r4 
0xd7862 07f10802 add.w r2, r7, #8 
0xd7866 f3f7deec blx #0xcb224  ; {"target": "0xcb224", "symbols": [], "plt_slot": "0x1c5110", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE6insertERKSB_", "type": 22}]}
0xd786a 07f10800 add.w r0, r7, #8 
0xd786e f9f77eed blx #0xd136c  ; {"target": "0xd136c", "symbols": [], "plt_slot": "0x1c7090", "relocations": [{"name": "_ZNSt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS5_EEED1Ev", "type": 22}]}
0xd7872 07f11400 add.w r0, r7, #0x14 
0xd7876 f3f71ce9 blx #0xcaab0  ; {"target": "0xcaab0", "symbols": [], "plt_slot": "0x1c4ea4", "relocations": [{"name": "_ZNSt4pairIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EEED1Ev", "type": 22}]}
0xd787a 07f12800 add.w r0, r7, #0x28 
0xd787e f3f758ec blx #0xcb130  ; {"target": "0xcb130", "symbols": [], "plt_slot": "0x1c50c0", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EED1Ev", "type": 22}]}
0xd7882 07f13000 add.w r0, r7, #0x30 
0xd7886 f3f754ec blx #0xcb130  ; {"target": "0xcb130", "symbols": [], "plt_slot": "0x1c50c0", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EED1Ev", "type": 22}]}
0xd788a 07e0 b #0xd789c  ; {"target": "0xd789c", "symbols": []}
0xd788c 07f13c00 add.w r0, r7, #0x3c 
0xd7890 f9f752e9 blx #0xd0b38  ; {"target": "0xd0b38", "symbols": [], "plt_slot": "0x1c6de8", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEptEv", "type": 22}]}
0xd7894 3946 mov r1, r7 
0xd7896 0430 adds r0, #4 
0xd7898 f4f794ef blx #0xcc7c4  ; {"target": "0xcc7c4", "symbols": [], "plt_slot": "0x1c5810", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE9push_backERKS2_", "type": 22}]}
0xd789c 2846 mov r0, r5 
0xd789e fbf7a8e9 blx #0xd2bf0  ; {"target": "0xd2bf0", "symbols": [], "plt_slot": "0x1c7884", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xd78a2 7868 ldr r0, [r7, #4] 
0xd78a4 f8f7bce9 blx #0xcfc20  ; {"target": "0xcfc20", "symbols": [], "plt_slot": "0x1c6900", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE", "type": 22}]}
0xd78a8 3b68 ldr r3, [r7] 
0xd78aa 0021 movs r1, #0 
0xd78ac 0422 movs r2, #4 
0xd78ae 0193 str r3, [sp, #4] 
0xd78b0 104b ldr r3, [pc, #0x40]  ; literal 0xd78f4 = 0x64265
0xd78b2 7b44 add r3, pc 
0xd78b4 0090 str r0, [sp] 
0xd78b6 4ff4aa70 mov.w r0, #0x154 
0xd78ba fef773fe bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd78be 0020 movs r0, #0 
0xd78c0 07f14407 add.w r7, r7, #0x44 
0xd78c4 bd46 mov sp, r7 
0xd78c6 f0bd pop {r4, r5, r6, r7, pc} 
0xd78c8 07f10800 add.w r0, r7, #8 
0xd78cc f9f74eed blx #0xd136c  ; {"target": "0xd136c", "symbols": [], "plt_slot": "0x1c7090", "relocations": [{"name": "_ZNSt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS5_EEED1Ev", "type": 22}]}
0xd78d0 ffe7 b #0xd78d2  ; {"target": "0xd78d2", "symbols": []}
0xd78d2 07f11400 add.w r0, r7, #0x14 
0xd78d6 f3f7ece8 blx #0xcaab0  ; {"target": "0xcaab0", "symbols": [], "plt_slot": "0x1c4ea4", "relocations": [{"name": "_ZNSt4pairIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EEED1Ev", "type": 22}]}
0xd78da ffe7 b #0xd78dc  ; {"target": "0xd78dc", "symbols": []}
0xd78dc 07f12800 add.w r0, r7, #0x28 
0xd78e0 f3f726ec blx #0xcb130  ; {"target": "0xcb130", "symbols": [], "plt_slot": "0x1c50c0", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EED1Ev", "type": 22}]}
0xd78e4 ffe7 b #0xd78e6  ; {"target": "0xd78e6", "symbols": []}
0xd78e6 07f13000 add.w r0, r7, #0x30 
0xd78ea f3f722ec blx #0xcb130  ; {"target": "0xcb130", "symbols": [], "plt_slot": "0x1c50c0", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EED1Ev", "type": 22}]}
0xd78ee f7f7dce9 blx #0xceca8  ; {"target": "0xceca8", "symbols": [], "plt_slot": "0x1c63fc", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xd78f2 00bf nop  
0xd78f4 6542 rsbs r5, r4, #0 
0xd78f6 0600 movs r6, r0 
```

### _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xd78f9)
Decoded 180 / 180 bytes.
```text
0xd78f8 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0xd78fc 8eb0 sub sp, #0x38 
0xd78fe b1f1ff3f cmp.w r1, #-1 
0xd7902 04af add r7, sp, #0x10 
0xd7904 0546 mov r5, r0 
0xd7906 0e46 mov r6, r1 
0xd7908 9046 mov r8, r2 
0xd790a 1c46 mov r4, r3 
0xd790c d7f848a0 ldr.w sl, [r7, #0x48] 
0xd7910 0dd1 bne #0xd792e 
0xd7912 1846 mov r0, r3 
0xd7914 f8f784e9 blx #0xcfc20  ; {"target": "0xcfc20", "symbols": [], "plt_slot": "0x1c6900", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE", "type": 22}]}
0xd7918 224b ldr r3, [pc, #0x88]  ; literal 0xd79a4 = 0x6422e
0xd791a 0021 movs r1, #0 
0xd791c 0122 movs r2, #1 
0xd791e 7b44 add r3, pc 
0xd7920 0090 str r0, [sp] 
0xd7922 4ff4aa70 mov.w r0, #0x154 
0xd7926 fef73dfe bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd792a 0220 movs r0, #2 
0xd792c 35e0 b #0xd799a  ; {"target": "0xd799a", "symbols": []}
0xd792e 07f12009 add.w sb, r7, #0x20 
0xd7932 f7f79eec blx #0xcf270  ; {"target": "0xcf270", "symbols": [], "plt_slot": "0x1c65dc", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xd7936 4846 mov r0, sb 
0xd7938 3146 mov r1, r6 
0xd793a 4246 mov r2, r8 
0xd793c f7f796ef blx #0xcf86c  ; {"target": "0xcf86c", "symbols": [], "plt_slot": "0x1c67cc", "relocations": [{"name": "_ZSt9make_pairImjESt4pairIT_T0_ES1_S2_", "type": 22}]}
0xd7940 2346 mov r3, r4 
0xd7942 99e80600 ldm.w sb, {r1, r2} 
0xd7946 07f10c00 add.w r0, r7, #0xc 
0xd794a f9f732e9 blx #0xd0bb0  ; {"target": "0xd0bb0", "symbols": [], "plt_slot": "0x1c6e10", "relocations": [{"name": "_ZSt9make_pairISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDEES0_IT_T0_ES4_S5_", "type": 22}]}
0xd794e 07f10c01 add.w r1, r7, #0xc 
0xd7952 3846 mov r0, r7 
0xd7954 f8f7a8ec blx #0xd02a8  ; {"target": "0xd02a8", "symbols": [], "plt_slot": "0x1c6b20", "relocations": [{"name": "_ZNSt4pairIKS_ImjEN12SCALARDAEMON11SD_EVENT_IDEEC1IS0_S3_EERKS_IT_T0_E", "type": 22}]}
0xd7958 2946 mov r1, r5 
0xd795a 3a46 mov r2, r7 
0xd795c 07f11800 add.w r0, r7, #0x18 
0xd7960 f4f76aec blx #0xcc238  ; {"target": "0xcc238", "symbols": [], "plt_slot": "0x1c5648", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEE6insertERKS7_", "type": 22}]}
0xd7964 2846 mov r0, r5 
0xd7966 fbf744e9 blx #0xd2bf0  ; {"target": "0xd2bf0", "symbols": [], "plt_slot": "0x1c7884", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xd796a 2046 mov r0, r4 
0xd796c f8f758e9 blx #0xcfc20  ; {"target": "0xcfc20", "symbols": [], "plt_slot": "0x1c6900", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE", "type": 22}]}
0xd7970 0d4b ldr r3, [pc, #0x34]  ; literal 0xd79a8 = 0x6421e
0xd7972 0021 movs r1, #0 
0xd7974 0422 movs r2, #4 
0xd7976 7b44 add r3, pc 
0xd7978 8de84001 stm.w sp, {r6, r8} 
0xd797c 0290 str r0, [sp, #8] 
0xd797e 4ff4aa70 mov.w r0, #0x154 
0xd7982 fef70ffe bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd7986 baf1000f cmp.w sl, #0 
0xd798a 05d0 beq #0xd7998 
0xd798c 2846 mov r0, r5 
0xd798e 2146 mov r1, r4 
0xd7990 5246 mov r2, sl 
0xd7992 f4f7eaec blx #0xcc368  ; {"target": "0xcc368", "symbols": [], "plt_slot": "0x1c56a8", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xd7996 00e0 b #0xd799a  ; {"target": "0xd799a", "symbols": []}
0xd7998 5046 mov r0, sl 
0xd799a 07f12807 add.w r7, r7, #0x28 
0xd799e bd46 mov sp, r7 
0xd79a0 bde8f087 pop.w {r4, r5, r6, r7, r8, sb, sl, pc} 
0xd79a4 2e42 tst r6, r5 
0xd79a6 0600 movs r6, r0 
0xd79a8 1e42 tst r6, r3 
0xd79aa 0600 movs r6, r0 
```

### _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xd79ad)
Decoded 28 / 28 bytes.
```text
0xd79ac 90b5 push {r4, r7, lr} 
0xd79ae 83b0 sub sp, #0xc 
0xd79b0 1446 mov r4, r2 
0xd79b2 4ff0ff32 mov.w r2, #-1 
0xd79b6 0093 str r3, [sp] 
0xd79b8 02af add r7, sp, #8 
0xd79ba 2346 mov r3, r4 
0xd79bc f2f776ef blx #0xca8ac  ; {"target": "0xca8ac", "symbols": [], "plt_slot": "0x1c4dfc", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xd79c0 07f10407 add.w r7, r7, #4 
0xd79c4 bd46 mov sp, r7 
0xd79c6 90bd pop {r4, r7, pc} 
```

### _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xd79c9)
Decoded 36 / 36 bytes.
```text
0xd79c8 2de9f041 push.w {r4, r5, r6, r7, r8, lr} 
0xd79cc 00af add r7, sp, #0 
0xd79ce 0446 mov r4, r0 
0xd79d0 0846 mov r0, r1 
0xd79d2 1146 mov r1, r2 
0xd79d4 1e46 mov r6, r3 
0xd79d6 bd69 ldr r5, [r7, #0x18] 
0xd79d8 f4f744ec blx #0xcc264  ; {"target": "0xcc264", "symbols": [], "plt_slot": "0x1c5654", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm", "type": 22}]}
0xd79dc 3246 mov r2, r6 
0xd79de 2b46 mov r3, r5 
0xd79e0 0146 mov r1, r0 
0xd79e2 2046 mov r0, r4 
0xd79e4 bde8f041 pop.w {r4, r5, r6, r7, r8, lr} 
0xd79e8 f6f7e6be b.w #0xce7b8  ; {"target": "0xce7b8", "symbols": [], "plt_slot": "0x1c6264", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xd79ed)
Decoded 44 / 44 bytes.
```text
0xd79ec 2de9f041 push.w {r4, r5, r6, r7, r8, lr} 
0xd79f0 00af add r7, sp, #0 
0xd79f2 0446 mov r4, r0 
0xd79f4 0846 mov r0, r1 
0xd79f6 1146 mov r1, r2 
0xd79f8 1e46 mov r6, r3 
0xd79fa bd69 ldr r5, [r7, #0x18] 
0xd79fc d7f81c80 ldr.w r8, [r7, #0x1c] 
0xd7a00 f4f730ec blx #0xcc264  ; {"target": "0xcc264", "symbols": [], "plt_slot": "0x1c5654", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm", "type": 22}]}
0xd7a04 3246 mov r2, r6 
0xd7a06 2b46 mov r3, r5 
0xd7a08 c7f81880 str.w r8, [r7, #0x18] 
0xd7a0c 0146 mov r1, r0 
0xd7a0e 2046 mov r0, r4 
0xd7a10 bde8f041 pop.w {r4, r5, r6, r7, r8, lr} 
0xd7a14 f2f748bf b.w #0xca8a8  ; {"target": "0xca8a8", "symbols": [], "plt_slot": "0x1c4dfc", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
```

### _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE (0xe6031)
Decoded 12 / 12 bytes.
```text
0xe6030 80b5 push {r7, lr} 
0xe6032 00af add r7, sp, #0 
0xe6034 bde88040 pop.w {r7, lr} 
0xe6038 eaf75ebb b.w #0xd06f8  ; {"target": "0xd06f8", "symbols": [], "plt_slot": "0x1c6c84", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE", "type": 22}]}
```

### _ZN12SCALARDAEMON16SystemModelGroup32registerAllModelParameterEntriesEv (0xea235)
Decoded 92 / 92 bytes.
```text
0xea234 154b ldr r3, [pc, #0x54]  ; literal 0xea28c = 0x6ed17
0xea236 0021 movs r1, #0 
0xea238 90b5 push {r4, r7, lr} 
0xea23a 83b0 sub sp, #0xc 
0xea23c 0422 movs r2, #4 
0xea23e 7b44 add r3, pc 
0xea240 0446 mov r4, r0 
0xea242 00af add r7, sp, #0 
0xea244 4ff4aa70 mov.w r0, #0x154 
0xea248 fff7dcfd bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xea24c 381d adds r0, r7, #4 
0xea24e e4f752ea blx #0xce6f4  ; {"target": "0xce6f4", "symbols": [], "plt_slot": "0x1c6224", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xea252 2046 mov r0, r4 
0xea254 e2f7ecef blx #0xcd230  ; {"target": "0xcd230", "symbols": [], "plt_slot": "0x1c5b6c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xea258 7860 str r0, [r7, #4] 
0xea25a 08e0 b #0xea26e  ; {"target": "0xea26e", "symbols": []}
0xea25c 381d adds r0, r7, #4 
0xea25e e2f766ed blx #0xccd2c  ; {"target": "0xccd2c", "symbols": [], "plt_slot": "0x1c59d0", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xea262 4068 ldr r0, [r0, #4] 
0xea264 e3f7b0ea blx #0xcd7c8  ; {"target": "0xcd7c8", "symbols": [], "plt_slot": "0x1c5d3c", "relocations": [{"name": "_ZN12SCALARDAEMON11SystemModel29registerModelParameterEntriesEv", "type": 22}]}
0xea268 381d adds r0, r7, #4 
0xea26a e8f7c6ed blx #0xd2df8  ; {"target": "0xd2df8", "symbols": [], "plt_slot": "0x1c7928", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv", "type": 22}]}
0xea26e 2046 mov r0, r4 
0xea270 e1f770ea blx #0xcb754  ; {"target": "0xcb754", "symbols": [], "plt_slot": "0x1c52c0", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xea274 3946 mov r1, r7 
0xea276 3860 str r0, [r7] 
0xea278 381d adds r0, r7, #4 
0xea27a e7f706ef blx #0xd2088  ; {"target": "0xd2088", "symbols": [], "plt_slot": "0x1c74d4", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xea27e 0028 cmp r0, #0 
0xea280 ecd1 bne #0xea25c 
0xea282 07f10c07 add.w r7, r7, #0xc 
0xea286 bd46 mov sp, r7 
0xea288 90bd pop {r4, r7, pc} 
0xea28a 00bf nop  
0xea28c 17ed0600 ldc p0, c0, [r7, #-0x18] 
```

### _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv (0xea291)
Decoded 236 / 236 bytes.
```text
0xea290 364b ldr r3, [pc, #0xd8]  ; literal 0xea36c = 0x6ed08
0xea292 0021 movs r1, #0 
0xea294 b0b5 push {r4, r5, r7, lr} 
0xea296 84b0 sub sp, #0x10 
0xea298 0422 movs r2, #4 
0xea29a 7b44 add r3, pc 
0xea29c 0546 mov r5, r0 
0xea29e 02af add r7, sp, #8 
0xea2a0 4ff4aa70 mov.w r0, #0x154 
0xea2a4 fff7aefd bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xea2a8 e8f7bcef blx #0xd3224  ; {"target": "0xd3224", "symbols": [], "plt_slot": "0x1c7a7c", "relocations": [{"name": "_ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv", "type": 22}]}
0xea2ac e6f70aee blx #0xd0ec4  ; {"target": "0xd0ec4", "symbols": [], "plt_slot": "0x1c6f10", "relocations": [{"name": "_ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv", "type": 22}]}
0xea2b0 0146 mov r1, r0 
0xea2b2 20b1 cbz r0, #0xea2be 
0xea2b4 e7f7c4ea blx #0xd1840  ; {"target": "0xd1840", "symbols": [], "plt_slot": "0x1c7220", "relocations": [{"name": "_ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv", "type": 22}]}
0xea2b8 0446 mov r4, r0 
0xea2ba 40b9 cbnz r0, #0xea2ce 
0xea2bc 21e0 b #0xea302  ; {"target": "0xea302", "symbols": []}
0xea2be 2c4b ldr r3, [pc, #0xb0]  ; literal 0xea370 = 0x6ed1e
0xea2c0 4ff4aa70 mov.w r0, #0x154 
0xea2c4 0122 movs r2, #1 
0xea2c6 7b44 add r3, pc 
0xea2c8 fff79cfd bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xea2cc 19e0 b #0xea302  ; {"target": "0xea302", "symbols": []}
0xea2ce 1022 movs r2, #0x10 
0xea2d0 0023 movs r3, #0 
0xea2d2 2349 ldr r1, [pc, #0x8c]  ; literal 0xea360 = 0x11012007
0xea2d4 e4f772ea blx #0xce7bc  ; {"target": "0xce7bc", "symbols": [], "plt_slot": "0x1c6264", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xea2d8 1122 movs r2, #0x11 
0xea2da 0023 movs r3, #0 
0xea2dc 2046 mov r0, r4 
0xea2de 2149 ldr r1, [pc, #0x84]  ; literal 0xea364 = 0x1100400b
0xea2e0 e4f76cea blx #0xce7bc  ; {"target": "0xce7bc", "symbols": [], "plt_slot": "0x1c6264", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xea2e4 1e22 movs r2, #0x1e 
0xea2e6 0023 movs r3, #0 
0xea2e8 2046 mov r0, r4 
0xea2ea 1f49 ldr r1, [pc, #0x7c]  ; literal 0xea368 = 0x11014001
0xea2ec e4f766ea blx #0xce7bc  ; {"target": "0xce7bc", "symbols": [], "plt_slot": "0x1c6264", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xea2f0 0023 movs r3, #0 
0xea2f2 2046 mov r0, r4 
0xea2f4 0093 str r3, [sp] 
0xea2f6 1c49 ldr r1, [pc, #0x70]  ; literal 0xea368 = 0x11014001
0xea2f8 0122 movs r2, #1 
0xea2fa 1f33 adds r3, #0x1f 
0xea2fc e0f7d6ea blx #0xca8ac  ; {"target": "0xca8ac", "symbols": [], "plt_slot": "0x1c4dfc", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xea300 07e0 b #0xea312  ; {"target": "0xea312", "symbols": []}
0xea302 1c4b ldr r3, [pc, #0x70]  ; literal 0xea374 = 0x6ed29
0xea304 4ff4aa70 mov.w r0, #0x154 
0xea308 0021 movs r1, #0 
0xea30a 0122 movs r2, #1 
0xea30c 7b44 add r3, pc 
0xea30e fff779fd bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xea312 381d adds r0, r7, #4 
0xea314 e4f7eee9 blx #0xce6f4  ; {"target": "0xce6f4", "symbols": [], "plt_slot": "0x1c6224", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xea318 2846 mov r0, r5 
0xea31a e2f78aef blx #0xcd230  ; {"target": "0xcd230", "symbols": [], "plt_slot": "0x1c5b6c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xea31e 7860 str r0, [r7, #4] 
0xea320 08e0 b #0xea334  ; {"target": "0xea334", "symbols": []}
0xea322 381d adds r0, r7, #4 
0xea324 e2f702ed blx #0xccd2c  ; {"target": "0xccd2c", "symbols": [], "plt_slot": "0x1c59d0", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xea328 4068 ldr r0, [r0, #4] 
0xea32a e6f77eee blx #0xd1028  ; {"target": "0xd1028", "symbols": [], "plt_slot": "0x1c6f84", "relocations": [{"name": "_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv", "type": 22}]}
0xea32e 381d adds r0, r7, #4 
0xea330 e8f762ed blx #0xd2df8  ; {"target": "0xd2df8", "symbols": [], "plt_slot": "0x1c7928", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv", "type": 22}]}
0xea334 2846 mov r0, r5 
0xea336 e1f70eea blx #0xcb754  ; {"target": "0xcb754", "symbols": [], "plt_slot": "0x1c52c0", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xea33a 3946 mov r1, r7 
0xea33c 3860 str r0, [r7] 
0xea33e 381d adds r0, r7, #4 
0xea340 e7f7a2ee blx #0xd2088  ; {"target": "0xd2088", "symbols": [], "plt_slot": "0x1c74d4", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xea344 0146 mov r1, r0 
0xea346 0028 cmp r0, #0 
0xea348 ebd1 bne #0xea322 
0xea34a 0b4b ldr r3, [pc, #0x2c]  ; literal 0xea378 = 0x6ed32
0xea34c 4ff4aa70 mov.w r0, #0x154 
0xea350 0322 movs r2, #3 
0xea352 7b44 add r3, pc 
0xea354 fff756fd bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xea358 07f10807 add.w r7, r7, #8 
0xea35c bd46 mov sp, r7 
0xea35e b0bd pop {r4, r5, r7, pc} 
0xea360 0720 movs r0, #7 
0xea362 0111 asrs r1, r0, #4 
0xea364 0b40 ands r3, r1 
0xea366 0011 asrs r0, r0, #4 
0xea368 0140 ands r1, r0 
0xea36a 0111 asrs r1, r0, #4 
0xea36c 08ed0600 stc p0, c0, [r8, #-0x18] 
0xea370 1eed0600 ldc p0, c0, [lr, #-0x18] 
0xea374 29ed0600 stc p0, c0, [sb, #-0x18]! 
0xea378 32ed0600 ldc p0, c0, [r2, #-0x18]! 
```

### _ZNK12SCALARDAEMON16SystemModelGroup18getSystemModelInfoENS_9SYS_MODELEj (0xea691)
Decoded 24 / 24 bytes.
```text
0xea690 b0b5 push {r4, r5, r7, lr} 
0xea692 00af add r7, sp, #0 
0xea694 1446 mov r4, r2 
0xea696 e1f70ced blx #0xcc0b0  ; {"target": "0xcc0b0", "symbols": [], "plt_slot": "0x1c55c8", "relocations": [{"name": "_ZNK12SCALARDAEMON16SystemModelGroup14getSystemModelENS_9SYS_MODELE", "type": 22}]}
0xea69a 20b1 cbz r0, #0xea6a6 
0xea69c 2146 mov r1, r4 
0xea69e bde8b040 pop.w {r4, r5, r7, lr} 
0xea6a2 e0f7c5bc b.w #0xcb030  ; {"target": "0xcb030", "symbols": [], "plt_slot": "0x1c5070", "relocations": [{"name": "_ZNK12SCALARDAEMON11SystemModel18getSystemModelInfoEj", "type": 22}]}
0xea6a6 b0bd pop {r4, r5, r7, pc} 
```

## A7: lib/libObj.so
SHA256: `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`

### _ZN11IdGenerator3GetEPKc (0x4f0c1d)
Decoded 272 / 272 bytes.
```text
0x4f0c1c b0b5 push {r4, r5, r7, lr} 
0x4f0c1e a4b0 sub sp, #0x90 
0x4f0c20 0546 mov r5, r0 
0x4f0c22 00af add r7, sp, #0 
0x4f0c24 0378 ldrb r3, [r0] 
0x4f0c26 402b cmp r3, #0x40 
0x4f0c28 47d0 beq #0x4f0cba 
0x4f0c2a fff71dfc bl #0x4f0468  ; {"target": "0x4f0468", "symbols": []}
0x4f0c2e 2946 mov r1, r5 
0x4f0c30 07f18c02 add.w r2, r7, #0x8c 
0x4f0c34 0446 mov r4, r0 
0x4f0c36 07f18000 add.w r0, r7, #0x80 
0x4f0c3a a8f452e9 blx #0x198ee0  ; {"target": "0x198ee0", "symbols": [], "plt_slot": "0x13df660", "relocations": [{"name": "_ZNSsC1EPKcRKSaIcE", "type": 22}]}
0x4f0c3e 07f17c00 add.w r0, r7, #0x7c 
0x4f0c42 07f18001 add.w r1, r7, #0x80 
0x4f0c46 a6f46aee blx #0x19791c  ; {"target": "0x19791c", "symbols": [], "plt_slot": "0x13defac", "relocations": [{"name": "_ZNSsC1ERKSs", "type": 22}]}
0x4f0c4a 2046 mov r0, r4 
0x4f0c4c 07f17c01 add.w r1, r7, #0x7c 
0x4f0c50 07f16802 add.w r2, r7, #0x68 
0x4f0c54 3b1d adds r3, r7, #4 
0x4f0c56 fff719fb bl #0x4f028c  ; {"target": "0x4f028c", "symbols": []}
0x4f0c5a 07f17c00 add.w r0, r7, #0x7c 
0x4f0c5e a3f404ea blx #0x194068  ; {"target": "0x194068", "symbols": [], "plt_slot": "0x13dde3c", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x4f0c62 07f17800 add.w r0, r7, #0x78 
0x4f0c66 07f16801 add.w r1, r7, #0x68 
0x4f0c6a 07f18802 add.w r2, r7, #0x88 
0x4f0c6e a8f438e9 blx #0x198ee0  ; {"target": "0x198ee0", "symbols": [], "plt_slot": "0x13df660", "relocations": [{"name": "_ZNSsC1EPKcRKSaIcE", "type": 22}]}
0x4f0c72 201d adds r0, r4, #4 
0x4f0c74 07f17801 add.w r1, r7, #0x78 
0x4f0c78 fff7ecfe bl #0x4f0a54  ; {"target": "0x4f0a54", "symbols": []}
0x4f0c7c 0468 ldr r4, [r0] 
0x4f0c7e 07f17800 add.w r0, r7, #0x78 
0x4f0c82 a3f4f2e9 blx #0x194068  ; {"target": "0x194068", "symbols": [], "plt_slot": "0x13dde3c", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x4f0c86 8cb1 cbz r4, #0x4f0cac 
0x4f0c88 07f17400 add.w r0, r7, #0x74 
0x4f0c8c 391d adds r1, r7, #4 
0x4f0c8e 07f18402 add.w r2, r7, #0x84 
0x4f0c92 a8f426e9 blx #0x198ee0  ; {"target": "0x198ee0", "symbols": [], "plt_slot": "0x13df660", "relocations": [{"name": "_ZNSsC1EPKcRKSaIcE", "type": 22}]}
0x4f0c96 2046 mov r0, r4 
0x4f0c98 07f17401 add.w r1, r7, #0x74 
0x4f0c9c d5f739fa bl #0x4c6112  ; {"target": "0x4c6112", "symbols": []}
0x4f0ca0 0446 mov r4, r0 
0x4f0ca2 07f17400 add.w r0, r7, #0x74 
0x4f0ca6 a3f4e0e9 blx #0x194068  ; {"target": "0x194068", "symbols": [], "plt_slot": "0x13dde3c", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x4f0caa 01e0 b #0x4f0cb0  ; {"target": "0x4f0cb0", "symbols": []}
0x4f0cac 4ff0ff34 mov.w r4, #-1 
0x4f0cb0 07f18000 add.w r0, r7, #0x80 
0x4f0cb4 a3f4d8e9 blx #0x194068  ; {"target": "0x194068", "symbols": [], "plt_slot": "0x13dde3c", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x4f0cb8 1ee0 b #0x4f0cf8  ; {"target": "0x4f0cf8", "symbols": []}
0x4f0cba 1b49 ldr r1, [pc, #0x6c]  ; literal 0x4f0d28 = 0xab6d00
0x4f0cbc 0522 movs r2, #5 
0x4f0cbe 7944 add r1, pc 
0x4f0cc0 a4f4fcea blx #0x1952bc  ; {"target": "0x1952bc", "symbols": [], "plt_slot": "0x13de3d0", "relocations": [{"name": "strncmp", "type": 22}]}
0x4f0cc4 b0b1 cbz r0, #0x4f0cf4 
0x4f0cc6 ac78 ldrb r4, [r5, #2] 
0x4f0cc8 402c cmp r4, #0x40 
0x4f0cca 01d9 bls #0x4f0cd0 
0x4f0ccc 373c subs r4, #0x37 
0x4f0cce 00e0 b #0x4f0cd2  ; {"target": "0x4f0cd2", "symbols": []}
0x4f0cd0 303c subs r4, #0x30 
0x4f0cd2 eb78 ldrb r3, [r5, #3] 
0x4f0cd4 2402 lsls r4, r4, #8 
0x4f0cd6 402b cmp r3, #0x40 
0x4f0cd8 01d9 bls #0x4f0cde 
0x4f0cda 373b subs r3, #0x37 
0x4f0cdc 00e0 b #0x4f0ce0  ; {"target": "0x4f0ce0", "symbols": []}
0x4f0cde 303b subs r3, #0x30 
0x4f0ce0 1a01 lsls r2, r3, #4 
0x4f0ce2 2b79 ldrb r3, [r5, #4] 
0x4f0ce4 402b cmp r3, #0x40 
0x4f0ce6 01d9 bls #0x4f0cec 
0x4f0ce8 373b subs r3, #0x37 
0x4f0cea 00e0 b #0x4f0cee  ; {"target": "0x4f0cee", "symbols": []}
0x4f0cec 303b subs r3, #0x30 
0x4f0cee 1419 adds r4, r2, r4 
0x4f0cf0 e418 adds r4, r4, r3 
0x4f0cf2 01e0 b #0x4f0cf8  ; {"target": "0x4f0cf8", "symbols": []}
0x4f0cf4 6ff00104 mvn r4, #1 
0x4f0cf8 2046 mov r0, r4 
0x4f0cfa 07f19007 add.w r7, r7, #0x90 
0x4f0cfe bd46 mov sp, r7 
0x4f0d00 b0bd pop {r4, r5, r7, pc} 
0x4f0d02 07f17c00 add.w r0, r7, #0x7c 
0x4f0d06 05e0 b #0x4f0d14  ; {"target": "0x4f0d14", "symbols": []}
0x4f0d08 07f17800 add.w r0, r7, #0x78 
0x4f0d0c 02e0 b #0x4f0d14  ; {"target": "0x4f0d14", "symbols": []}
0x4f0d0e 05e0 b #0x4f0d1c  ; {"target": "0x4f0d1c", "symbols": []}
0x4f0d10 07f17400 add.w r0, r7, #0x74 
0x4f0d14 a3f4a8e9 blx #0x194068  ; {"target": "0x194068", "symbols": [], "plt_slot": "0x13dde3c", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x4f0d18 00e0 b #0x4f0d1c  ; {"target": "0x4f0d1c", "symbols": []}
0x4f0d1a ffe7 b #0x4f0d1c  ; {"target": "0x4f0d1c", "symbols": []}
0x4f0d1c 07f18000 add.w r0, r7, #0x80 
0x4f0d20 a3f4a2e9 blx #0x194068  ; {"target": "0x194068", "symbols": [], "plt_slot": "0x13dde3c", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x4f0d24 a1f4d8e8 blx #0x191ed8  ; {"target": "0x191ed8", "symbols": [], "plt_slot": "0x13dd3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0x4f0d28 006d ldr r0, [r0, #0x50] 
0x4f0d2a ab00 lsls r3, r5, #2 
```

### _ZN13viewManagerIf12getModelInfoEPKciP9ParamListPKS2_ (0x504b65)
Decoded 72 / 72 bytes.
```text
0x504b64 2de9f043 push.w {r4, r5, r6, r7, r8, sb, lr} 
0x504b68 83b0 sub sp, #0xc 
0x504b6a 0646 mov r6, r0 
0x504b6c 02af add r7, sp, #8 
0x504b6e 1046 mov r0, r2 
0x504b70 0c4c ldr r4, [pc, #0x30]  ; literal 0x504ba4 = 0xed7ae6
0x504b72 8846 mov r8, r1 
0x504b74 1546 mov r5, r2 
0x504b76 9946 mov sb, r3 
0x504b78 8df42ee9 blx #0x191dd8  ; {"target": "0x191dd8", "symbols": [], "plt_slot": "0x13dd394", "relocations": [{"name": "_ZN9ParamList5clearEv", "type": 22}]}
0x504b7c 0a4b ldr r3, [pc, #0x28]  ; literal 0x504ba8 = 0x5f78
0x504b7e 7c44 add r4, pc 
0x504b80 3046 mov r0, r6 
0x504b82 e358 ldr r3, [r4, r3] 
0x504b84 1c68 ldr r4, [r3] 
0x504b86 90f496ee blx #0x1958b4  ; {"target": "0x1958b4", "symbols": [], "plt_slot": "0x13de5a8", "relocations": [{"name": "_ZN11IdGenerator3GetEPKc", "type": 22}]}
0x504b8a 4246 mov r2, r8 
0x504b8c 2b46 mov r3, r5 
0x504b8e cdf80090 str.w sb, [sp] 
0x504b92 0146 mov r1, r0 
0x504b94 2046 mov r0, r4 
0x504b96 8ef4d8e8 blx #0x192d48  ; {"target": "0x192d48", "symbols": [], "plt_slot": "0x13dd84c", "relocations": [{"name": "_ZN11ViewManager12getModelInfoEiiP9ParamListPKS0_", "type": 22}]}
0x504b9a 07f10407 add.w r7, r7, #4 
0x504b9e bd46 mov sp, r7 
0x504ba0 bde8f083 pop.w {r4, r5, r6, r7, r8, sb, pc} 
0x504ba4 e67a ldrb r6, [r4, #0xb] 
0x504ba6 ed00 lsls r5, r5, #3 
0x504ba8 785f ldrsh r0, [r7, r5] 
0x504baa 0000 movs r0, r0 
```

### _ZN13viewManagerIf19requestModelExecuteEPKcmP9ParamList (0x504be9)
Decoded 68 / 68 bytes.
```text
0x504be8 0e4b ldr r3, [pc, #0x38]  ; literal 0x504c24 = 0xed7a72
0x504bea 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0x504bee 1446 mov r4, r2 
0x504bf0 0d4a ldr r2, [pc, #0x34]  ; literal 0x504c28 = 0x8854
0x504bf2 7b44 add r3, pc 
0x504bf4 00af add r7, sp, #0 
0x504bf6 0546 mov r5, r0 
0x504bf8 8946 mov sb, r1 
0x504bfa 9b58 ldr r3, [r3, r2] 
0x504bfc d3f80080 ldr.w r8, [r3] 
0x504c00 90f458ee blx #0x1958b4  ; {"target": "0x1958b4", "symbols": [], "plt_slot": "0x13de5a8", "relocations": [{"name": "_ZN11IdGenerator3GetEPKc", "type": 22}]}
0x504c04 4946 mov r1, sb 
0x504c06 0646 mov r6, r0 
0x504c08 2846 mov r0, r5 
0x504c0a ecf78ff8 bl #0x4f0d2c  ; {"target": "0x4f0d2c", "symbols": []}
0x504c0e 3146 mov r1, r6 
0x504c10 2346 mov r3, r4 
0x504c12 0246 mov r2, r0 
0x504c14 4046 mov r0, r8 
0x504c16 90f464eb blx #0x1952e0  ; {"target": "0x1952e0", "symbols": [], "plt_slot": "0x13de3dc", "relocations": [{"name": "_ZN22AbstractUtilityManager30createRequestModelExecuteEventEimP9ParamList", "type": 22}]}
0x504c1a bde8f047 pop.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0x504c1e fff7c5bf b.w #0x504bac  ; {"target": "0x504bac", "symbols": []}
0x504c22 00bf nop  
0x504c24 727a ldrb r2, [r6, #9] 
0x504c26 ed00 lsls r5, r5, #3 
0x504c28 5488 ldrh r4, [r2, #2] 
0x504c2a 0000 movs r0, r0 
```

### _ZN11ViewManager12getModelInfoEiiP9ParamListPKS0_ (0xaec5a9)
Decoded 14 / 14 bytes.
```text
0xaec5a8 80b5 push {r7, lr} 
0xaec5aa 00af add r7, sp, #0 
0xaec5ac 8069 ldr r0, [r0, #0x18] 
0xaec5ae bde88040 pop.w {r7, lr} 
0xaec5b2 03f08bbd b.w #0xaf00cc  ; {"target": "0xaf00cc", "symbols": []}
```

### _ZN22AbstractUtilityManager30createRequestModelExecuteEventEimP9ParamList (0xaf41a5)
Decoded 108 / 108 bytes.
```text
0xaf41a4 2de9f041 push.w {r4, r5, r6, r7, r8, lr} 
0xaf41a8 1020 movs r0, #0x10 
0xaf41aa 00af add r7, sp, #0 
0xaf41ac 0e46 mov r6, r1 
0xaf41ae 9046 mov r8, r2 
0xaf41b0 1d46 mov r5, r3 
0xaf41b2 9cf650c9 blx #0x190454  ; {"target": "0x190454", "symbols": [], "plt_slot": "0x13dcba8", "relocations": [{"name": "_Znwj", "type": 22}]}
0xaf41b6 1549 ldr r1, [pc, #0x54]  ; literal 0xaf420c = 0x11004003
0xaf41b8 0222 movs r2, #2 
0xaf41ba 0023 movs r3, #0 
0xaf41bc 0446 mov r4, r0 
0xaf41be 9bf69aca blx #0x18f6f4  ; {"target": "0x18f6f4", "symbols": [], "plt_slot": "0x13dc784", "relocations": [{"name": "_ZN5EventC1Emhh", "type": 22}]}
0xaf41c2 1db1 cbz r5, #0xaf41cc 
0xaf41c4 2046 mov r0, r4 
0xaf41c6 2946 mov r1, r5 
0xaf41c8 9ff63cc8 blx #0x193244  ; {"target": "0x193244", "symbols": [], "plt_slot": "0x13dd9d4", "relocations": [{"name": "_ZN5Event12setParamListEP9ParamList", "type": 22}]}
0xaf41cc 1020 movs r0, #0x10 
0xaf41ce 9cf642c9 blx #0x190454  ; {"target": "0x190454", "symbols": [], "plt_slot": "0x13dcba8", "relocations": [{"name": "_Znwj", "type": 22}]}
0xaf41d2 3146 mov r1, r6 
0xaf41d4 0546 mov r5, r0 
0xaf41d6 61f5fdf0 bl #0x4553d4  ; {"target": "0x4553d4", "symbols": []}
0xaf41da 2a46 mov r2, r5 
0xaf41dc 0721 movs r1, #7 
0xaf41de 2046 mov r0, r4 
0xaf41e0 9df64ecc blx #0x191a80  ; {"target": "0x191a80", "symbols": [], "plt_slot": "0x13dd28c", "relocations": [{"name": "_ZN5Event12addParameterEmP9ParamBase", "type": 22}]}
0xaf41e4 1020 movs r0, #0x10 
0xaf41e6 9cf636c9 blx #0x190454  ; {"target": "0x190454", "symbols": [], "plt_slot": "0x13dcba8", "relocations": [{"name": "_Znwj", "type": 22}]}
0xaf41ea 4146 mov r1, r8 
0xaf41ec 0546 mov r5, r0 
0xaf41ee 61f5f1f0 bl #0x4553d4  ; {"target": "0x4553d4", "symbols": []}
0xaf41f2 2046 mov r0, r4 
0xaf41f4 0821 movs r1, #8 
0xaf41f6 2a46 mov r2, r5 
0xaf41f8 9df642cc blx #0x191a80  ; {"target": "0x191a80", "symbols": [], "plt_slot": "0x13dd28c", "relocations": [{"name": "_ZN5Event12addParameterEmP9ParamBase", "type": 22}]}
0xaf41fc 2046 mov r0, r4 
0xaf41fe bde8f081 pop.w {r4, r5, r6, r7, r8, pc} 
0xaf4202 2046 mov r0, r4 
0xaf4204 9df61ccf blx #0x192040  ; {"target": "0x192040", "symbols": [], "plt_slot": "0x13dd450", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xaf4208 9df666ce blx #0x191ed8  ; {"target": "0x191ed8", "symbols": [], "plt_slot": "0x13dd3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xaf420c 0340 ands r3, r0 
0xaf420e 0011 asrs r0, r0, #4 
```

## A7S: lib/cmnviewMRUtil.so
SHA256: `842d2b510c22b10b93f6994b2f13456d7adcf78adbad33f82472c26d20c42663`

### _ZN9CmnMRUtil12getModelInfoEP8ViewBasePKciP9ParamListPKS4_ (0xb281)
Decoded 568 / 568 bytes.
```text
0xb280 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0xb284 8cb0 sub sp, #0x30 
0xb286 00af add r7, sp, #0 
0xb288 8846 mov r8, r1 
0xb28a 1146 mov r1, r2 
0xb28c 0646 mov r6, r0 
0xb28e 1c46 mov r4, r3 
0xb290 3d6d ldr r5, [r7, #0x50] 
0xb292 d7f854a0 ldr.w sl, [r7, #0x54] 
0xb296 fef77ced blx #0x9d90  ; {"target": "0x9d90", "symbols": [], "plt_slot": "0x1f344", "relocations": [{"name": "_ZN9CmnMRUtil31_temporaryConvModelID2ModelNameEPKc", "type": 22}]}
0xb29a 8146 mov sb, r0 
0xb29c 3046 mov r0, r6 
0xb29e fef76ced blx #0x9d78  ; {"target": "0x9d78", "symbols": [], "plt_slot": "0x1f33c", "relocations": [{"name": "_ZN9CmnMRUtil14isPanoramaModeEv", "type": 22}]}
0xb2a2 0028 cmp r0, #0 
0xb2a4 00f0f780 beq.w #0xb496 
0xb2a8 7e49 ldr r1, [pc, #0x1f8]  ; literal 0xb4a4 = 0xb27f
0xb2aa 4846 mov r0, sb 
0xb2ac 1022 movs r2, #0x10 
0xb2ae 7944 add r1, pc 
0xb2b0 fff720e8 blx #0xa2f4  ; {"target": "0xa2f4", "symbols": [], "plt_slot": "0x1f504", "relocations": [{"name": "strncmp", "type": 22}]}
0xb2b4 0028 cmp r0, #0 
0xb2b6 40f0ee80 bne.w #0xb496 
0xb2ba 7b48 ldr r0, [pc, #0x1ec]  ; literal 0xb4a8 = 0xb30a
0xb2bc 7844 add r0, pc 
0xb2be cee0 b #0xb45e  ; {"target": "0xb45e", "symbols": []}
0xb2c0 3046 mov r0, r6 
0xb2c2 4146 mov r1, r8 
0xb2c4 fef7daec blx #0x9c7c  ; {"target": "0x9c7c", "symbols": [], "plt_slot": "0x1f2e8", "relocations": [{"name": "_ZN9CmnMRUtil11isMovieModeEP8ViewBase", "type": 22}]}
0xb2c8 0028 cmp r0, #0 
0xb2ca 00f0c780 beq.w #0xb45c 
0xb2ce 7749 ldr r1, [pc, #0x1dc]  ; literal 0xb4ac = 0xb259
0xb2d0 4846 mov r0, sb 
0xb2d2 1022 movs r2, #0x10 
0xb2d4 7944 add r1, pc 
0xb2d6 fff70ee8 blx #0xa2f4  ; {"target": "0xa2f4", "symbols": [], "plt_slot": "0x1f504", "relocations": [{"name": "strncmp", "type": 22}]}
0xb2da 0028 cmp r0, #0 
0xb2dc 40f0be80 bne.w #0xb45c 
0xb2e0 7348 ldr r0, [pc, #0x1cc]  ; literal 0xb4b0 = 0xb236
0xb2e2 7844 add r0, pc 
0xb2e4 bbe0 b #0xb45e  ; {"target": "0xb45e", "symbols": []}
0xb2e6 a4f12f03 sub.w r3, r4, #0x2f 
0xb2ea 012b cmp r3, #1 
0xb2ec 00f2b680 bhi.w #0xb45c 
0xb2f0 7049 ldr r1, [pc, #0x1c0]  ; literal 0xb4b4 = 0xb237
0xb2f2 4846 mov r0, sb 
0xb2f4 1022 movs r2, #0x10 
0xb2f6 7944 add r1, pc 
0xb2f8 fef7fcef blx #0xa2f4  ; {"target": "0xa2f4", "symbols": [], "plt_slot": "0x1f504", "relocations": [{"name": "strncmp", "type": 22}]}
0xb2fc 0028 cmp r0, #0 
0xb2fe 40f0ad80 bne.w #0xb45c 
0xb302 07f12400 add.w r0, r7, #0x24 
0xb306 fef7a8eb blx #0x9a58  ; {"target": "0x9a58", "symbols": [], "plt_slot": "0x1f238", "relocations": [{"name": "_ZNSt4pairISt17_Rb_tree_iteratorIS_IKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEES6_EC1Ev", "type": 22}]}
0xb30a 07f12c00 add.w r0, r7, #0x2c 
0xb30e 4146 mov r1, r8 
0xb310 fef7aced blx #0x9e6c  ; {"target": "0x9e6c", "symbols": [], "plt_slot": "0x1f38c", "relocations": [{"name": "_ZN14CmnViewInhUtilC1EP15ViewBaseProduct", "type": 22}]}
0xb314 07f10800 add.w r0, r7, #8 
0xb318 fef7e4ed blx #0x9ee4  ; {"target": "0x9ee4", "symbols": [], "plt_slot": "0x1f3b4", "relocations": [{"name": "_ZN14CmnViewExpModeC1Ev", "type": 22}]}
0xb31c 07f11c00 add.w r0, r7, #0x1c 
0xb320 fef7daeb blx #0x9ad8  ; {"target": "0x9ad8", "symbols": [], "plt_slot": "0x1f260", "relocations": [{"name": "_ZN9ParamListC1Ev", "type": 22}]}
0xb324 07f12c00 add.w r0, r7, #0x2c 
0xb328 1621 movs r1, #0x16 
0xb32a 0322 movs r2, #3 
0xb32c 0123 movs r3, #1 
0xb32e fef71eee blx #0x9f6c  ; {"target": "0x9f6c", "symbols": [], "plt_slot": "0x1f3e0", "relocations": [{"name": "_ZN14CmnViewInhUtil10isFactorOnEiib", "type": 22}]}
0xb332 30b9 cbnz r0, #0xb342 
0xb334 07f10800 add.w r0, r7, #8 
0xb338 4146 mov r1, r8 
0xb33a fef776ee blx #0xa028  ; {"target": "0xa028", "symbols": [], "plt_slot": "0x1f41c", "relocations": [{"name": "_ZN14CmnViewExpMode15getShootingModeEP15ViewBaseProduct", "type": 22}]}
0xb33e 0246 mov r2, r0 
0xb340 00e0 b #0xb344  ; {"target": "0xb344", "symbols": []}
0xb342 0122 movs r2, #1 
0xb344 07f11400 add.w r0, r7, #0x14 
0xb348 2146 mov r1, r4 
0xb34a fef784ef blx #0xa254  ; {"target": "0xa254", "symbols": [], "plt_slot": "0x1f4d0", "relocations": [{"name": "_ZN9CmnMRUtil21dro_hdr_info_case_keyC1Eii", "type": 22}]}
0xb34e 3846 mov r0, r7 
0xb350 06f5a871 add.w r1, r6, #0x150 
0xb354 07f11402 add.w r2, r7, #0x14 
0xb358 fef7b4ec blx #0x9cc4  ; {"target": "0x9cc4", "symbols": [], "plt_slot": "0x1f300", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil21dro_hdr_info_case_keyENS0_23dro_hdr_info_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb35c 97e80300 ldm.w r7, {r0, r1} 
0xb360 07f12406 add.w r6, r7, #0x24 
0xb364 86e80300 stm.w r6, {r0, r1} 
0xb368 3046 mov r0, r6 
0xb36a 07f12801 add.w r1, r7, #0x28 
0xb36e fef7a8ed blx #0x9ec0  ; {"target": "0x9ec0", "symbols": [], "plt_slot": "0x1f3a8", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEneERKS6_", "type": 22}]}
0xb372 0028 cmp r0, #0 
0xb374 64d0 beq #0xb440 
0xb376 3046 mov r0, r6 
0xb378 fef7f2ec blx #0x9d60  ; {"target": "0x9d60", "symbols": [], "plt_slot": "0x1f334", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEptEv", "type": 22}]}
0xb37c 8468 ldr r4, [r0, #8] 
0xb37e c668 ldr r6, [r0, #0xc] 
0xb380 2846 mov r0, r5 
0xb382 fef7beef blx #0xa300  ; {"target": "0xa300", "symbols": [], "plt_slot": "0x1f508", "relocations": [{"name": "_ZN9ParamList5clearEv", "type": 22}]}
0xb386 0cbb cbnz r4, #0xb3cc 
0xb388 16e0 b #0xb3b8  ; {"target": "0xb3b8", "symbols": []}
0xb38a 07f12400 add.w r0, r7, #0x24 
0xb38e fef7e8ec blx #0x9d60  ; {"target": "0x9d60", "symbols": [], "plt_slot": "0x1f334", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEptEv", "type": 22}]}
0xb392 4669 ldr r6, [r0, #0x14] 
0xb394 0469 ldr r4, [r0, #0x10] 
0xb396 1020 movs r0, #0x10 
0xb398 fef7e2ed blx #0x9f60  ; {"target": "0x9f60", "symbols": [], "plt_slot": "0x1f3dc", "relocations": [{"name": "_Znwj", "type": 22}]}
0xb39c 8046 mov r8, r0 
0xb39e 2146 mov r1, r4 
0xb3a0 fef746ef blx #0xa230  ; {"target": "0xa230", "symbols": [], "plt_slot": "0x1f4c4", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0xb3a4 2846 mov r0, r5 
0xb3a6 3146 mov r1, r6 
0xb3a8 4246 mov r2, r8 
0xb3aa fef7f2ed blx #0x9f90  ; {"target": "0x9f90", "symbols": [], "plt_slot": "0x1f3ec", "relocations": [{"name": "_ZN9ParamList3addEmP9ParamBase", "type": 22}]}
0xb3ae 07f12400 add.w r0, r7, #0x24 
0xb3b2 0021 movs r1, #0 
0xb3b4 fef7ceec blx #0x9d54  ; {"target": "0x9d54", "symbols": [], "plt_slot": "0x1f330", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEppEi", "type": 22}]}
0xb3b8 07f12400 add.w r0, r7, #0x24 
0xb3bc 07f12801 add.w r1, r7, #0x28 
0xb3c0 fef77eed blx #0x9ec0  ; {"target": "0x9ec0", "symbols": [], "plt_slot": "0x1f3a8", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEneERKS6_", "type": 22}]}
0xb3c4 0028 cmp r0, #0 
0xb3c6 e0d1 bne #0xb38a 
0xb3c8 0124 movs r4, #1 
0xb3ca 3ae0 b #0xb442  ; {"target": "0xb442", "symbols": []}
0xb3cc 2046 mov r0, r4 
0xb3ce 3146 mov r1, r6 
0xb3d0 07f11c02 add.w r2, r7, #0x1c 
0xb3d4 5346 mov r3, sl 
0xb3d6 fef728ec blx #0x9c28  ; {"target": "0x9c28", "symbols": [], "plt_slot": "0x1f2cc", "relocations": [{"name": "_ZN13viewManagerIf12getModelInfoEPKciP9ParamListPKS2_", "type": 22}]}
0xb3da 0446 mov r4, r0 
0xb3dc 38bb cbnz r0, #0xb42e 
0xb3de 30e0 b #0xb442  ; {"target": "0xb442", "symbols": []}
0xb3e0 07f12400 add.w r0, r7, #0x24 
0xb3e4 fef7bcec blx #0x9d60  ; {"target": "0x9d60", "symbols": [], "plt_slot": "0x1f334", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEptEv", "type": 22}]}
0xb3e8 0346 mov r3, r0 
0xb3ea 07f11c00 add.w r0, r7, #0x1c 
0xb3ee 1969 ldr r1, [r3, #0x10] 
0xb3f0 fef780ec blx #0x9cf4  ; {"target": "0x9cf4", "symbols": [], "plt_slot": "0x1f310", "relocations": [{"name": "_ZN9PrmNumber3GETEPK9ParamListm", "type": 22}]}
0xb3f4 0646 mov r6, r0 
0xb3f6 a8b1 cbz r0, #0xb424 
0xb3f8 07f12400 add.w r0, r7, #0x24 
0xb3fc fef7b0ec blx #0x9d60  ; {"target": "0x9d60", "symbols": [], "plt_slot": "0x1f334", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEptEv", "type": 22}]}
0xb400 d0f81480 ldr.w r8, [r0, #0x14] 
0xb404 3046 mov r0, r6 
0xb406 fef778ee blx #0xa0f8  ; {"target": "0xa0f8", "symbols": [], "plt_slot": "0x1f460", "relocations": [{"name": "_ZNK9PrmNumber9getNumberEv", "type": 22}]}
0xb40a 0646 mov r6, r0 
0xb40c 1020 movs r0, #0x10 
0xb40e fef7a8ed blx #0x9f60  ; {"target": "0x9f60", "symbols": [], "plt_slot": "0x1f3dc", "relocations": [{"name": "_Znwj", "type": 22}]}
0xb412 8146 mov sb, r0 
0xb414 3146 mov r1, r6 
0xb416 fef70cef blx #0xa230  ; {"target": "0xa230", "symbols": [], "plt_slot": "0x1f4c4", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0xb41a 2846 mov r0, r5 
0xb41c 4146 mov r1, r8 
0xb41e 4a46 mov r2, sb 
0xb420 fef7b6ed blx #0x9f90  ; {"target": "0x9f90", "symbols": [], "plt_slot": "0x1f3ec", "relocations": [{"name": "_ZN9ParamList3addEmP9ParamBase", "type": 22}]}
0xb424 07f12400 add.w r0, r7, #0x24 
0xb428 0021 movs r1, #0 
0xb42a fef794ec blx #0x9d54  ; {"target": "0x9d54", "symbols": [], "plt_slot": "0x1f330", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEppEi", "type": 22}]}
0xb42e 07f12400 add.w r0, r7, #0x24 
0xb432 07f12801 add.w r1, r7, #0x28 
0xb436 fef744ed blx #0x9ec0  ; {"target": "0x9ec0", "symbols": [], "plt_slot": "0x1f3a8", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil21dro_hdr_info_case_keyENS1_23dro_hdr_info_case_valueEEEneERKS6_", "type": 22}]}
0xb43a 0028 cmp r0, #0 
0xb43c d0d1 bne #0xb3e0 
0xb43e 00e0 b #0xb442  ; {"target": "0xb442", "symbols": []}
0xb440 0446 mov r4, r0 
0xb442 07f11c00 add.w r0, r7, #0x1c 
0xb446 fef722ee blx #0xa08c  ; {"target": "0xa08c", "symbols": [], "plt_slot": "0x1f43c", "relocations": [{"name": "_ZN9ParamListD1Ev", "type": 22}]}
0xb44a 07f10800 add.w r0, r7, #8 
0xb44e fef7beee blx #0xa1cc  ; {"target": "0xa1cc", "symbols": [], "plt_slot": "0x1f4a4", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xb452 07f12c00 add.w r0, r7, #0x2c 
0xb456 fef7ccee blx #0xa1f0  ; {"target": "0xa1f0", "symbols": [], "plt_slot": "0x1f4b0", "relocations": [{"name": "_ZN14CmnViewInhUtilD1Ev", "type": 22}]}
0xb45a 06e0 b #0xb46a  ; {"target": "0xb46a", "symbols": []}
0xb45c 4846 mov r0, sb 
0xb45e 2146 mov r1, r4 
0xb460 2a46 mov r2, r5 
0xb462 5346 mov r3, sl 
0xb464 fef7e0eb blx #0x9c28  ; {"target": "0x9c28", "symbols": [], "plt_slot": "0x1f2cc", "relocations": [{"name": "_ZN13viewManagerIf12getModelInfoEPKciP9ParamListPKS2_", "type": 22}]}
0xb468 0446 mov r4, r0 
0xb46a 2046 mov r0, r4 
0xb46c 07f13007 add.w r7, r7, #0x30 
0xb470 bd46 mov sp, r7 
0xb472 bde8f087 pop.w {r4, r5, r6, r7, r8, sb, sl, pc} 
0xb476 07f11c00 add.w r0, r7, #0x1c 
0xb47a fef708ee blx #0xa08c  ; {"target": "0xa08c", "symbols": [], "plt_slot": "0x1f43c", "relocations": [{"name": "_ZN9ParamListD1Ev", "type": 22}]}
0xb47e ffe7 b #0xb480  ; {"target": "0xb480", "symbols": []}
0xb480 07f10800 add.w r0, r7, #8 
0xb484 fef7a2ee blx #0xa1cc  ; {"target": "0xa1cc", "symbols": [], "plt_slot": "0x1f4a4", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xb488 ffe7 b #0xb48a  ; {"target": "0xb48a", "symbols": []}
0xb48a 07f12c00 add.w r0, r7, #0x2c 
0xb48e fef7b0ee blx #0xa1f0  ; {"target": "0xa1f0", "symbols": [], "plt_slot": "0x1f4b0", "relocations": [{"name": "_ZN14CmnViewInhUtilD1Ev", "type": 22}]}
0xb492 fef776eb blx #0x9b80  ; {"target": "0x9b80", "symbols": [], "plt_slot": "0x1f294", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xb496 3046 mov r0, r6 
0xb498 fef764ee blx #0xa164  ; {"target": "0xa164", "symbols": [], "plt_slot": "0x1f484", "relocations": [{"name": "_ZN9CmnMRUtil5isDSCEv", "type": 22}]}
0xb49c 0028 cmp r0, #0 
0xb49e 3ff422af beq.w #0xb2e6 
0xb4a2 0de7 b #0xb2c0  ; {"target": "0xb2c0", "symbols": []}
0xb4a4 7fb2 sxtb r7, r7 
0xb4a6 0000 movs r0, r0 
0xb4a8 0ab3 cbz r2, #0xb4ee 
0xb4aa 0000 movs r0, r0 
0xb4ac 59b2 sxtb r1, r3 
0xb4ae 0000 movs r0, r0 
0xb4b0 36b2 sxth r6, r6 
0xb4b2 0000 movs r0, r0 
0xb4b4 37b2 sxth r7, r6 
0xb4b6 0000 movs r0, r0 
```

### _ZN9CmnMRUtil12getModelInfoEPKciP9ParamListPKS2_ (0xb4b9)
Decoded 30 / 30 bytes.
```text
0xb4b8 b0b5 push {r4, r5, r7, lr} 
0xb4ba 82b0 sub sp, #8 
0xb4bc 02af add r7, sp, #8 
0xb4be 0093 str r3, [sp] 
0xb4c0 0d46 mov r5, r1 
0xb4c2 3b69 ldr r3, [r7, #0x10] 
0xb4c4 1446 mov r4, r2 
0xb4c6 0021 movs r1, #0 
0xb4c8 2a46 mov r2, r5 
0xb4ca 0193 str r3, [sp, #4] 
0xb4cc 2346 mov r3, r4 
0xb4ce fef7dceb blx #0x9c88  ; {"target": "0x9c88", "symbols": [], "plt_slot": "0x1f2ec", "relocations": [{"name": "_ZN9CmnMRUtil12getModelInfoEP8ViewBasePKciP9ParamListPKS4_", "type": 22}]}
0xb4d2 bd46 mov sp, r7 
0xb4d4 b0bd pop {r4, r5, r7, pc} 
```

### _ZN9CmnMRUtil19requestModelExecuteEP8ViewBasePKcmP9ParamList (0xb65d)
Decoded 1536 / 1536 bytes.
```text
0xb65c 2de9f04f push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr} 
0xb660 b7b0 sub sp, #0xdc 
0xb662 02af add r7, sp, #8 
0xb664 1646 mov r6, r2 
0xb666 0446 mov r4, r0 
0xb668 07f1c000 add.w r0, r7, #0xc0 
0xb66c f960 str r1, [r7, #0xc] 
0xb66e 9846 mov r8, r3 
0xb670 d7f8f850 ldr.w r5, [r7, #0xf8] 
0xb674 fef786e9 blx #0x9984  ; {"target": "0x9984", "symbols": [], "plt_slot": "0x1f1f4", "relocations": [{"name": "_ZNSt4pairISt17_Rb_tree_iteratorIS_IKN9CmnMRUtil14model_case_keyENS1_16model_case_valueEEES6_EC1Ev", "type": 22}]}
0xb678 3146 mov r1, r6 
0xb67a 2046 mov r0, r4 
0xb67c fef788eb blx #0x9d90  ; {"target": "0x9d90", "symbols": [], "plt_slot": "0x1f344", "relocations": [{"name": "_ZN9CmnMRUtil31_temporaryConvModelID2ModelNameEPKc", "type": 22}]}
0xb680 0646 mov r6, r0 
0xb682 2046 mov r0, r4 
0xb684 fef778eb blx #0x9d78  ; {"target": "0x9d78", "symbols": [], "plt_slot": "0x1f33c", "relocations": [{"name": "_ZN9CmnMRUtil14isPanoramaModeEv", "type": 22}]}
0xb688 0028 cmp r0, #0 
0xb68a 00f0d982 beq.w #0xbc40 
0xb68e e449 ldr r1, [pc, #0x390]  ; literal 0xba20 = 0xae99
0xb690 3046 mov r0, r6 
0xb692 1022 movs r2, #0x10 
0xb694 7944 add r1, pc 
0xb696 fef72eee blx #0xa2f4  ; {"target": "0xa2f4", "symbols": [], "plt_slot": "0x1f504", "relocations": [{"name": "strncmp", "type": 22}]}
0xb69a 0028 cmp r0, #0 
0xb69c 40f0d082 bne.w #0xbc40 
0xb6a0 e048 ldr r0, [pc, #0x380]  ; literal 0xba24 = 0xaf24
0xb6a2 7844 add r0, pc 
0xb6a4 d5e0 b #0xb852  ; {"target": "0xb852", "symbols": []}
0xb6a6 2046 mov r0, r4 
0xb6a8 f968 ldr r1, [r7, #0xc] 
0xb6aa fef7e8ea blx #0x9c7c  ; {"target": "0x9c7c", "symbols": [], "plt_slot": "0x1f2e8", "relocations": [{"name": "_ZN9CmnMRUtil11isMovieModeEP8ViewBase", "type": 22}]}
0xb6ae 0028 cmp r0, #0 
0xb6b0 00f0ce80 beq.w #0xb850 
0xb6b4 dc49 ldr r1, [pc, #0x370]  ; literal 0xba28 = 0xae73
0xb6b6 3046 mov r0, r6 
0xb6b8 1022 movs r2, #0x10 
0xb6ba 7944 add r1, pc 
0xb6bc fef71aee blx #0xa2f4  ; {"target": "0xa2f4", "symbols": [], "plt_slot": "0x1f504", "relocations": [{"name": "strncmp", "type": 22}]}
0xb6c0 0028 cmp r0, #0 
0xb6c2 40f0c580 bne.w #0xb850 
0xb6c6 d948 ldr r0, [pc, #0x364]  ; literal 0xba2c = 0xae50
0xb6c8 7844 add r0, pc 
0xb6ca c2e0 b #0xb852  ; {"target": "0xb852", "symbols": []}
0xb6cc a8f12803 sub.w r3, r8, #0x28 
0xb6d0 012b cmp r3, #1 
0xb6d2 00f2bd80 bhi.w #0xb850 
0xb6d6 d649 ldr r1, [pc, #0x358]  ; literal 0xba30 = 0xae51
0xb6d8 3046 mov r0, r6 
0xb6da 1022 movs r2, #0x10 
0xb6dc 7944 add r1, pc 
0xb6de fef70aee blx #0xa2f4  ; {"target": "0xa2f4", "symbols": [], "plt_slot": "0x1f504", "relocations": [{"name": "strncmp", "type": 22}]}
0xb6e2 0028 cmp r0, #0 
0xb6e4 40f0b480 bne.w #0xb850 
0xb6e8 07f1b800 add.w r0, r7, #0xb8 
0xb6ec fef77aed blx #0xa1e4  ; {"target": "0xa1e4", "symbols": [], "plt_slot": "0x1f4ac", "relocations": [{"name": "_ZNSt4pairISt17_Rb_tree_iteratorIS_IKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEES6_EC1Ev", "type": 22}]}
0xb6f0 07f1cc00 add.w r0, r7, #0xcc 
0xb6f4 f968 ldr r1, [r7, #0xc] 
0xb6f6 fef7baeb blx #0x9e6c  ; {"target": "0x9e6c", "symbols": [], "plt_slot": "0x1f38c", "relocations": [{"name": "_ZN14CmnViewInhUtilC1EP15ViewBaseProduct", "type": 22}]}
0xb6fa 07f12400 add.w r0, r7, #0x24 
0xb6fe fef7f2eb blx #0x9ee4  ; {"target": "0x9ee4", "symbols": [], "plt_slot": "0x1f3b4", "relocations": [{"name": "_ZN14CmnViewExpModeC1Ev", "type": 22}]}
0xb702 07f1cc00 add.w r0, r7, #0xcc 
0xb706 1621 movs r1, #0x16 
0xb708 0322 movs r2, #3 
0xb70a 0123 movs r3, #1 
0xb70c fef72eec blx #0x9f6c  ; {"target": "0x9f6c", "symbols": [], "plt_slot": "0x1f3e0", "relocations": [{"name": "_ZN14CmnViewInhUtil10isFactorOnEiib", "type": 22}]}
0xb710 e0b9 cbnz r0, #0xb74c 
0xb712 07f12400 add.w r0, r7, #0x24 
0xb716 f968 ldr r1, [r7, #0xc] 
0xb718 fef786ec blx #0xa028  ; {"target": "0xa028", "symbols": [], "plt_slot": "0x1f41c", "relocations": [{"name": "_ZN14CmnViewExpMode15getShootingModeEP15ViewBaseProduct", "type": 22}]}
0xb71c 0128 cmp r0, #1 
0xb71e 8146 mov sb, r0 
0xb720 16d1 bne #0xb750 
0xb722 b8f1290f cmp.w r8, #0x29 
0xb726 13d1 bne #0xb750 
0xb728 2846 mov r0, r5 
0xb72a 40f2bb11 movw r1, #0x1bb 
0xb72e fef7e2ea blx #0x9cf4  ; {"target": "0x9cf4", "symbols": [], "plt_slot": "0x1f310", "relocations": [{"name": "_ZN9PrmNumber3GETEPK9ParamListm", "type": 22}]}
0xb732 68b1 cbz r0, #0xb750 
0xb734 fef7e0ec blx #0xa0f8  ; {"target": "0xa0f8", "symbols": [], "plt_slot": "0x1f460", "relocations": [{"name": "_ZNK9PrmNumber9getNumberEv", "type": 22}]}
0xb738 c0b2 uxtb r0, r0 
0xb73a 87f8c800 strb.w r0, [r7, #0xc8] 
0xb73e 38b9 cbnz r0, #0xb750 
0xb740 b448 ldr r0, [pc, #0x2d0]  ; literal 0xba14 = 0x1070105
0xb742 07f1c801 add.w r1, r7, #0xc8 
0xb746 fef714ed blx #0xa170  ; {"target": "0xa170", "symbols": [], "plt_slot": "0x1f488", "relocations": [{"name": "_ZN13BackupManager10Bkup_WriteEiPKv", "type": 22}]}
0xb74a 01e0 b #0xb750  ; {"target": "0xb750", "symbols": []}
0xb74c 4ff00109 mov.w sb, #1 
0xb750 07f1b000 add.w r0, r7, #0xb0 
0xb754 4146 mov r1, r8 
0xb756 4a46 mov r2, sb 
0xb758 fef7dceb blx #0x9f14  ; {"target": "0x9f14", "symbols": [], "plt_slot": "0x1f3c4", "relocations": [{"name": "_ZN9CmnMRUtil20dro_hdr_exe_case_keyC1Emi", "type": 22}]}
0xb75c 07f11809 add.w sb, r7, #0x18 
0xb760 04f5b471 add.w r1, r4, #0x168 
0xb764 4846 mov r0, sb 
0xb766 07f1b002 add.w r2, r7, #0xb0 
0xb76a fef792eb blx #0x9e90  ; {"target": "0x9e90", "symbols": [], "plt_slot": "0x1f398", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil20dro_hdr_exe_case_keyENS0_22dro_hdr_exe_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb76e 99e80300 ldm.w sb, {r0, r1} 
0xb772 07f1b80a add.w sl, r7, #0xb8 
0xb776 8ae80300 stm.w sl, {r0, r1} 
0xb77a 5046 mov r0, sl 
0xb77c 07f1bc01 add.w r1, r7, #0xbc 
0xb780 fef73ce9 blx #0x99fc  ; {"target": "0x99fc", "symbols": [], "plt_slot": "0x1f21c", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEneERKS6_", "type": 22}]}
0xb784 0028 cmp r0, #0 
0xb786 4dd0 beq #0xb824 
0xb788 5046 mov r0, sl 
0xb78a fef70eec blx #0x9fa8  ; {"target": "0x9fa8", "symbols": [], "plt_slot": "0x1f3f4", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEptEv", "type": 22}]}
0xb78e 8668 ldr r6, [r0, #8] 
0xb790 d0f80c80 ldr.w r8, [r0, #0xc] 
0xb794 46b9 cbnz r6, #0xb7a8 
0xb796 002d cmp r5, #0 
0xb798 4ad0 beq #0xb830 
0xb79a 2846 mov r0, r5 
0xb79c fef776ec blx #0xa08c  ; {"target": "0xa08c", "symbols": [], "plt_slot": "0x1f43c", "relocations": [{"name": "_ZN9ParamListD1Ev", "type": 22}]}
0xb7a0 2846 mov r0, r5 
0xb7a2 fef748e9 blx #0x9a34  ; {"target": "0x9a34", "symbols": [], "plt_slot": "0x1f22c", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xb7a6 43e0 b #0xb830  ; {"target": "0xb830", "symbols": []}
0xb7a8 0820 movs r0, #8 
0xb7aa fef7daeb blx #0x9f60  ; {"target": "0x9f60", "symbols": [], "plt_slot": "0x1f3dc", "relocations": [{"name": "_Znwj", "type": 22}]}
0xb7ae 8146 mov sb, r0 
0xb7b0 8246 mov sl, r0 
0xb7b2 fef792e9 blx #0x9ad8  ; {"target": "0x9ad8", "symbols": [], "plt_slot": "0x1f260", "relocations": [{"name": "_ZN9ParamListC1Ev", "type": 22}]}
0xb7b6 25e0 b #0xb804  ; {"target": "0xb804", "symbols": []}
0xb7b8 07f1b800 add.w r0, r7, #0xb8 
0xb7bc fef7f4eb blx #0x9fa8  ; {"target": "0x9fa8", "symbols": [], "plt_slot": "0x1f3f4", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEptEv", "type": 22}]}
0xb7c0 0346 mov r3, r0 
0xb7c2 2846 mov r0, r5 
0xb7c4 1969 ldr r1, [r3, #0x10] 
0xb7c6 fef796ea blx #0x9cf4  ; {"target": "0x9cf4", "symbols": [], "plt_slot": "0x1f310", "relocations": [{"name": "_ZN9PrmNumber3GETEPK9ParamListm", "type": 22}]}
0xb7ca 8346 mov fp, r0 
0xb7cc a8b1 cbz r0, #0xb7fa 
0xb7ce 07f1b800 add.w r0, r7, #0xb8 
0xb7d2 fef7eaeb blx #0x9fa8  ; {"target": "0x9fa8", "symbols": [], "plt_slot": "0x1f3f4", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEptEv", "type": 22}]}
0xb7d6 4069 ldr r0, [r0, #0x14] 
0xb7d8 b860 str r0, [r7, #8] 
0xb7da 5846 mov r0, fp 
0xb7dc fef78cec blx #0xa0f8  ; {"target": "0xa0f8", "symbols": [], "plt_slot": "0x1f460", "relocations": [{"name": "_ZNK9PrmNumber9getNumberEv", "type": 22}]}
0xb7e0 7860 str r0, [r7, #4] 
0xb7e2 1020 movs r0, #0x10 
0xb7e4 fef7bceb blx #0x9f60  ; {"target": "0x9f60", "symbols": [], "plt_slot": "0x1f3dc", "relocations": [{"name": "_Znwj", "type": 22}]}
0xb7e8 8346 mov fp, r0 
0xb7ea 7968 ldr r1, [r7, #4] 
0xb7ec fef720ed blx #0xa230  ; {"target": "0xa230", "symbols": [], "plt_slot": "0x1f4c4", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0xb7f0 4846 mov r0, sb 
0xb7f2 b968 ldr r1, [r7, #8] 
0xb7f4 5a46 mov r2, fp 
0xb7f6 fef7cceb blx #0x9f90  ; {"target": "0x9f90", "symbols": [], "plt_slot": "0x1f3ec", "relocations": [{"name": "_ZN9ParamList3addEmP9ParamBase", "type": 22}]}
0xb7fa 07f1b800 add.w r0, r7, #0xb8 
0xb7fe 0021 movs r1, #0 
0xb800 fef790e9 blx #0x9b24  ; {"target": "0x9b24", "symbols": [], "plt_slot": "0x1f278", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEppEi", "type": 22}]}
0xb804 07f1b800 add.w r0, r7, #0xb8 
0xb808 07f1bc01 add.w r1, r7, #0xbc 
0xb80c fef7f6e8 blx #0x99fc  ; {"target": "0x99fc", "symbols": [], "plt_slot": "0x1f21c", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil20dro_hdr_exe_case_keyENS1_22dro_hdr_exe_case_valueEEEneERKS6_", "type": 22}]}
0xb810 0028 cmp r0, #0 
0xb812 d1d1 bne #0xb7b8 
0xb814 3db1 cbz r5, #0xb826 
0xb816 2846 mov r0, r5 
0xb818 fef738ec blx #0xa08c  ; {"target": "0xa08c", "symbols": [], "plt_slot": "0x1f43c", "relocations": [{"name": "_ZN9ParamListD1Ev", "type": 22}]}
0xb81c 2846 mov r0, r5 
0xb81e fef70ae9 blx #0x9a34  ; {"target": "0x9a34", "symbols": [], "plt_slot": "0x1f22c", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xb822 00e0 b #0xb826  ; {"target": "0xb826", "symbols": []}
0xb824 aa46 mov sl, r5 
0xb826 07f12400 add.w r0, r7, #0x24 
0xb82a fef7d0ec blx #0xa1cc  ; {"target": "0xa1cc", "symbols": [], "plt_slot": "0x1f4a4", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xb82e 04e0 b #0xb83a  ; {"target": "0xb83a", "symbols": []}
0xb830 07f12400 add.w r0, r7, #0x24 
0xb834 fef7caec blx #0xa1cc  ; {"target": "0xa1cc", "symbols": [], "plt_slot": "0x1f4a4", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xb838 05e0 b #0xb846  ; {"target": "0xb846", "symbols": []}
0xb83a 07f1cc00 add.w r0, r7, #0xcc 
0xb83e 5546 mov r5, sl 
0xb840 fef7d6ec blx #0xa1f0  ; {"target": "0xa1f0", "symbols": [], "plt_slot": "0x1f4b0", "relocations": [{"name": "_ZN14CmnViewInhUtilD1Ev", "type": 22}]}
0xb844 04e0 b #0xb850  ; {"target": "0xb850", "symbols": []}
0xb846 07f1cc00 add.w r0, r7, #0xcc 
0xb84a fef7d2ec blx #0xa1f0  ; {"target": "0xa1f0", "symbols": [], "plt_slot": "0x1f4b0", "relocations": [{"name": "_ZN14CmnViewInhUtilD1Ev", "type": 22}]}
0xb84e fee1 b #0xbc4e  ; {"target": "0xbc4e", "symbols": []}
0xb850 3046 mov r0, r6 
0xb852 4146 mov r1, r8 
0xb854 2a46 mov r2, r5 
0xb856 fef732ec blx #0xa0bc  ; {"target": "0xa0bc", "symbols": [], "plt_slot": "0x1f44c", "relocations": [{"name": "_ZN13viewManagerIf19requestModelExecuteEPKcmP9ParamList", "type": 22}]}
0xb85a 002d cmp r5, #0 
0xb85c 00f0f781 beq.w #0xbc4e 
0xb860 2046 mov r0, r4 
0xb862 fef7dce9 blx #0x9c1c  ; {"target": "0x9c1c", "symbols": [], "plt_slot": "0x1f2c8", "relocations": [{"name": "_ZN9CmnMRUtil4isMREv", "type": 22}]}
0xb866 8146 mov sb, r0 
0xb868 0028 cmp r0, #0 
0xb86a 00f0e380 beq.w #0xba34 
0xb86e 3146 mov r1, r6 
0xb870 4246 mov r2, r8 
0xb872 07f11009 add.w sb, r7, #0x10 
0xb876 07f1a800 add.w r0, r7, #0xa8 
0xb87a fef782ed blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb87e 4846 mov r0, sb 
0xb880 04f13001 add.w r1, r4, #0x30 
0xb884 07f1a802 add.w r2, r7, #0xa8 
0xb888 fef75ce8 blx #0x9944  ; {"target": "0x9944", "symbols": [], "plt_slot": "0x1f1e0", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb88c 99e80300 ldm.w sb, {r0, r1} 
0xb890 07f1c00a add.w sl, r7, #0xc0 
0xb894 0023 movs r3, #0 
0xb896 2a46 mov r2, r5 
0xb898 4ff0010b mov.w fp, #1 
0xb89c 8ae80300 stm.w sl, {r0, r1} 
0xb8a0 2046 mov r0, r4 
0xb8a2 5146 mov r1, sl 
0xb8a4 cdf800b0 str.w fp, [sp] 
0xb8a8 fef74aec blx #0xa140  ; {"target": "0xa140", "symbols": [], "plt_slot": "0x1f478", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xb8ac 2046 mov r0, r4 
0xb8ae 5a49 ldr r1, [pc, #0x168]  ; literal 0xba18 = 0x107085c
0xb8b0 fef7fcec blx #0xa2ac  ; {"target": "0xa2ac", "symbols": [], "plt_slot": "0x1f4ec", "relocations": [{"name": "_ZN9CmnMRUtil19get_backup_value_mrEi", "type": 22}]}
0xb8b4 0228 cmp r0, #2 
0xb8b6 02d0 beq #0xb8be 
0xb8b8 0328 cmp r0, #3 
0xb8ba 32d1 bne #0xb922 
0xb8bc 17e0 b #0xb8ee  ; {"target": "0xb8ee", "symbols": []}
0xb8be 3146 mov r1, r6 
0xb8c0 4246 mov r2, r8 
0xb8c2 07f1a000 add.w r0, r7, #0xa0 
0xb8c6 fef75ced blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb8ca 4846 mov r0, sb 
0xb8cc 04f16001 add.w r1, r4, #0x60 
0xb8d0 07f1a002 add.w r2, r7, #0xa0 
0xb8d4 fef736e8 blx #0x9944  ; {"target": "0x9944", "symbols": [], "plt_slot": "0x1f1e0", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb8d8 99e80300 ldm.w sb, {r0, r1} 
0xb8dc 2a46 mov r2, r5 
0xb8de 0023 movs r3, #0 
0xb8e0 8ae80300 stm.w sl, {r0, r1} 
0xb8e4 2046 mov r0, r4 
0xb8e6 cdf800b0 str.w fp, [sp] 
0xb8ea 5146 mov r1, sl 
0xb8ec 17e0 b #0xb91e  ; {"target": "0xb91e", "symbols": []}
0xb8ee 3146 mov r1, r6 
0xb8f0 4246 mov r2, r8 
0xb8f2 07f19800 add.w r0, r7, #0x98 
0xb8f6 fef744ed blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb8fa 4846 mov r0, sb 
0xb8fc 04f17801 add.w r1, r4, #0x78 
0xb900 07f19802 add.w r2, r7, #0x98 
0xb904 fef71ee8 blx #0x9944  ; {"target": "0x9944", "symbols": [], "plt_slot": "0x1f1e0", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb908 99e80300 ldm.w sb, {r0, r1} 
0xb90c 2a46 mov r2, r5 
0xb90e 04f11803 add.w r3, r4, #0x18 
0xb912 8ae80300 stm.w sl, {r0, r1} 
0xb916 2046 mov r0, r4 
0xb918 5146 mov r1, sl 
0xb91a cdf800b0 str.w fp, [sp] 
0xb91e fef710ec blx #0xa140  ; {"target": "0xa140", "symbols": [], "plt_slot": "0x1f478", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xb922 3146 mov r1, r6 
0xb924 4246 mov r2, r8 
0xb926 07f11009 add.w sb, r7, #0x10 
0xb92a 07f19000 add.w r0, r7, #0x90 
0xb92e fef728ed blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb932 4846 mov r0, sb 
0xb934 04f1a801 add.w r1, r4, #0xa8 
0xb938 07f19002 add.w r2, r7, #0x90 
0xb93c fef702e8 blx #0x9944  ; {"target": "0x9944", "symbols": [], "plt_slot": "0x1f1e0", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb940 99e80300 ldm.w sb, {r0, r1} 
0xb944 07f1c00a add.w sl, r7, #0xc0 
0xb948 04f11803 add.w r3, r4, #0x18 
0xb94c 2a46 mov r2, r5 
0xb94e fb60 str r3, [r7, #0xc] 
0xb950 8ae80300 stm.w sl, {r0, r1} 
0xb954 2046 mov r0, r4 
0xb956 5146 mov r1, sl 
0xb958 4ff0010b mov.w fp, #1 
0xb95c cdf800b0 str.w fp, [sp] 
0xb960 fef7eeeb blx #0xa140  ; {"target": "0xa140", "symbols": [], "plt_slot": "0x1f478", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xb964 2046 mov r0, r4 
0xb966 2d49 ldr r1, [pc, #0xb4]  ; literal 0xba1c = 0x10703a1
0xb968 fef7a0ec blx #0xa2ac  ; {"target": "0xa2ac", "symbols": [], "plt_slot": "0x1f4ec", "relocations": [{"name": "_ZN9CmnMRUtil19get_backup_value_mrEi", "type": 22}]}
0xb96c 0428 cmp r0, #4 
0xb96e 1bd0 beq #0xb9a8 
0xb970 0a28 cmp r0, #0xa 
0xb972 0dd0 beq #0xb990 
0xb974 0328 cmp r0, #3 
0xb976 30d1 bne #0xb9da 
0xb978 3146 mov r1, r6 
0xb97a 4246 mov r2, r8 
0xb97c 07f18800 add.w r0, r7, #0x88 
0xb980 fef7feec blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb984 4846 mov r0, sb 
0xb986 04f1d801 add.w r1, r4, #0xd8 
0xb98a 07f18802 add.w r2, r7, #0x88 
0xb98e 16e0 b #0xb9be  ; {"target": "0xb9be", "symbols": []}
0xb990 3146 mov r1, r6 
0xb992 4246 mov r2, r8 
0xb994 07f18000 add.w r0, r7, #0x80 
0xb998 fef7f2ec blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb99c 4846 mov r0, sb 
0xb99e 04f1f001 add.w r1, r4, #0xf0 
0xb9a2 07f18002 add.w r2, r7, #0x80 
0xb9a6 0ae0 b #0xb9be  ; {"target": "0xb9be", "symbols": []}
0xb9a8 3146 mov r1, r6 
0xb9aa 4246 mov r2, r8 
0xb9ac 07f17800 add.w r0, r7, #0x78 
0xb9b0 fef7e6ec blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb9b4 4846 mov r0, sb 
0xb9b6 04f1c001 add.w r1, r4, #0xc0 
0xb9ba 07f17802 add.w r2, r7, #0x78 
0xb9be fdf7c2ef blx #0x9944  ; {"target": "0x9944", "symbols": [], "plt_slot": "0x1f1e0", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb9c2 99e80300 ldm.w sb, {r0, r1} 
0xb9c6 2a46 mov r2, r5 
0xb9c8 fb68 ldr r3, [r7, #0xc] 
0xb9ca 8ae80300 stm.w sl, {r0, r1} 
0xb9ce 2046 mov r0, r4 
0xb9d0 5146 mov r1, sl 
0xb9d2 cdf800b0 str.w fp, [sp] 
0xb9d6 fef7b4eb blx #0xa140  ; {"target": "0xa140", "symbols": [], "plt_slot": "0x1f478", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xb9da 3146 mov r1, r6 
0xb9dc 4246 mov r2, r8 
0xb9de 07f11006 add.w r6, r7, #0x10 
0xb9e2 07f17000 add.w r0, r7, #0x70 
0xb9e6 fef7ccec blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xb9ea 3046 mov r0, r6 
0xb9ec 04f14801 add.w r1, r4, #0x48 
0xb9f0 07f17002 add.w r2, r7, #0x70 
0xb9f4 fdf7a6ef blx #0x9944  ; {"target": "0x9944", "symbols": [], "plt_slot": "0x1f1e0", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xb9f8 96e80300 ldm.w r6, {r0, r1} 
0xb9fc 07f1c002 add.w r2, r7, #0xc0 
0xba00 0023 movs r3, #0 
0xba02 82e80300 stm.w r2, {r0, r1} 
0xba06 1146 mov r1, r2 
0xba08 2046 mov r0, r4 
0xba0a 2a46 mov r2, r5 
0xba0c 0093 str r3, [sp] 
0xba0e fef798eb blx #0xa140  ; {"target": "0xa140", "symbols": [], "plt_slot": "0x1f478", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xba12 1ce1 b #0xbc4e  ; {"target": "0xbc4e", "symbols": []}
0xba14 0501 lsls r5, r0, #4 
0xba16 0701 lsls r7, r0, #4 
0xba18 5c08 lsrs r4, r3, #1 
0xba1a 0701 lsls r7, r0, #4 
0xba1c a103 lsls r1, r4, #0xe 
0xba1e 0701 lsls r7, r0, #4 
0xba20 99ae add r6, sp, #0x264 
0xba22 0000 movs r0, r0 
0xba24 24af add r7, sp, #0x90 
0xba26 0000 movs r0, r0 
0xba28 73ae add r6, sp, #0x1cc 
0xba2a 0000 movs r0, r0 
0xba2c 50ae add r6, sp, #0x140 
0xba2e 0000 movs r0, r0 
0xba30 51ae add r6, sp, #0x144 
0xba32 0000 movs r0, r0 
0xba34 3146 mov r1, r6 
0xba36 4246 mov r2, r8 
0xba38 07f1100a add.w sl, r7, #0x10 
0xba3c 07f16800 add.w r0, r7, #0x68 
0xba40 fef79eec blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xba44 5046 mov r0, sl 
0xba46 04f1a801 add.w r1, r4, #0xa8 
0xba4a 07f16802 add.w r2, r7, #0x68 
0xba4e fdf77aef blx #0x9944  ; {"target": "0x9944", "symbols": [], "plt_slot": "0x1f1e0", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xba52 9ae80300 ldm.w sl, {r0, r1} 
0xba56 07f1c00b add.w fp, r7, #0xc0 
0xba5a 2a46 mov r2, r5 
0xba5c 4b46 mov r3, sb 
0xba5e 8be80300 stm.w fp, {r0, r1} 
0xba62 2046 mov r0, r4 
0xba64 5946 mov r1, fp 
0xba66 cdf80090 str.w sb, [sp] 
0xba6a fef76aeb blx #0xa140  ; {"target": "0xa140", "symbols": [], "plt_slot": "0x1f478", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xba6e 2046 mov r0, r4 
0xba70 7949 ldr r1, [pc, #0x1e4]  ; literal 0xbc58 = 0x1070087
0xba72 fef7f8e8 blx #0x9c64  ; {"target": "0x9c64", "symbols": [], "plt_slot": "0x1f2e0", "relocations": [{"name": "_ZN9CmnMRUtil16get_backup_valueEi", "type": 22}]}
0xba76 0428 cmp r0, #4 
0xba78 1bd0 beq #0xbab2 
0xba7a 0a28 cmp r0, #0xa 
0xba7c 0dd0 beq #0xba9a 
0xba7e 0328 cmp r0, #3 
0xba80 30d1 bne #0xbae4 
0xba82 3146 mov r1, r6 
0xba84 4246 mov r2, r8 
0xba86 07f16000 add.w r0, r7, #0x60 
0xba8a fef77aec blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xba8e 5046 mov r0, sl 
0xba90 04f1d801 add.w r1, r4, #0xd8 
0xba94 07f16002 add.w r2, r7, #0x60 
0xba98 16e0 b #0xbac8  ; {"target": "0xbac8", "symbols": []}
0xba9a 3146 mov r1, r6 
0xba9c 4246 mov r2, r8 
0xba9e 07f15800 add.w r0, r7, #0x58 
0xbaa2 fef76eec blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbaa6 5046 mov r0, sl 
0xbaa8 04f1f001 add.w r1, r4, #0xf0 
0xbaac 07f15802 add.w r2, r7, #0x58 
0xbab0 0ae0 b #0xbac8  ; {"target": "0xbac8", "symbols": []}
0xbab2 3146 mov r1, r6 
0xbab4 4246 mov r2, r8 
0xbab6 07f15000 add.w r0, r7, #0x50 
0xbaba fef762ec blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbabe 5046 mov r0, sl 
0xbac0 04f1c001 add.w r1, r4, #0xc0 
0xbac4 07f15002 add.w r2, r7, #0x50 
0xbac8 fdf73cef blx #0x9944  ; {"target": "0x9944", "symbols": [], "plt_slot": "0x1f1e0", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xbacc 9ae80300 ldm.w sl, {r0, r1} 
0xbad0 2a46 mov r2, r5 
0xbad2 4b46 mov r3, sb 
0xbad4 8be80300 stm.w fp, {r0, r1} 
0xbad8 2046 mov r0, r4 
0xbada 5946 mov r1, fp 
0xbadc cdf80090 str.w sb, [sp] 
0xbae0 fef72eeb blx #0xa140  ; {"target": "0xa140", "symbols": [], "plt_slot": "0x1f478", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xbae4 07f12400 add.w r0, r7, #0x24 
0xbae8 fef7fce9 blx #0x9ee4  ; {"target": "0x9ee4", "symbols": [], "plt_slot": "0x1f3b4", "relocations": [{"name": "_ZN14CmnViewExpModeC1Ev", "type": 22}]}
0xbaec 07f12400 add.w r0, r7, #0x24 
0xbaf0 f968 ldr r1, [r7, #0xc] 
0xbaf2 fef79aea blx #0xa028  ; {"target": "0xa028", "symbols": [], "plt_slot": "0x1f41c", "relocations": [{"name": "_ZN14CmnViewExpMode15getShootingModeEP15ViewBaseProduct", "type": 22}]}
0xbaf6 0328 cmp r0, #3 
0xbaf8 0dd1 bne #0xbb16 
0xbafa 07f14800 add.w r0, r7, #0x48 
0xbafe 3146 mov r1, r6 
0xbb00 4246 mov r2, r8 
0xbb02 fef73eec blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbb06 07f11009 add.w sb, r7, #0x10 
0xbb0a 04f17801 add.w r1, r4, #0x78 
0xbb0e 4846 mov r0, sb 
0xbb10 07f14802 add.w r2, r7, #0x48 
0xbb14 0ee0 b #0xbb34  ; {"target": "0xbb34", "symbols": []}
0xbb16 0228 cmp r0, #2 
0xbb18 1bd1 bne #0xbb52 
0xbb1a 07f14000 add.w r0, r7, #0x40 
0xbb1e 3146 mov r1, r6 
0xbb20 4246 mov r2, r8 
0xbb22 fef72eec blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbb26 07f11009 add.w sb, r7, #0x10 
0xbb2a 04f19001 add.w r1, r4, #0x90 
0xbb2e 4846 mov r0, sb 
0xbb30 07f14002 add.w r2, r7, #0x40 
0xbb34 fdf706ef blx #0x9944  ; {"target": "0x9944", "symbols": [], "plt_slot": "0x1f1e0", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xbb38 99e80300 ldm.w sb, {r0, r1} 
0xbb3c 07f1c002 add.w r2, r7, #0xc0 
0xbb40 0023 movs r3, #0 
0xbb42 82e80300 stm.w r2, {r0, r1} 
0xbb46 1146 mov r1, r2 
0xbb48 2046 mov r0, r4 
0xbb4a 2a46 mov r2, r5 
0xbb4c 0093 str r3, [sp] 
0xbb4e fef7f8ea blx #0xa140  ; {"target": "0xa140", "symbols": [], "plt_slot": "0x1f478", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xbb52 07f1d001 add.w r1, r7, #0xd0 
0xbb56 0023 movs r3, #0 
0xbb58 2046 mov r0, r4 
0xbb5a 41f8083d str r3, [r1, #-0x8]! 
0xbb5e fef7a6e8 blx #0x9cac  ; {"target": "0x9cac", "symbols": [], "plt_slot": "0x1f2f8", "relocations": [{"name": "_ZN9CmnMRUtil19getModeDialPositionEPi", "type": 22}]}
0xbb62 0028 cmp r0, #0 
0xbb64 53d0 beq #0xbc0e 
0xbb66 d7f8c830 ldr.w r3, [r7, #0xc8] 
0xbb6a 0a2b cmp r3, #0xa 
0xbb6c 02d0 beq #0xbb74 
0xbb6e 0b2b cmp r3, #0xb 
0xbb70 4dd1 bne #0xbc0e 
0xbb72 19e0 b #0xbba8  ; {"target": "0xbba8", "symbols": []}
0xbb74 07f13800 add.w r0, r7, #0x38 
0xbb78 3146 mov r1, r6 
0xbb7a 4246 mov r2, r8 
0xbb7c fef700ec blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbb80 07f11006 add.w r6, r7, #0x10 
0xbb84 04f58471 add.w r1, r4, #0x108 
0xbb88 3046 mov r0, r6 
0xbb8a 07f13802 add.w r2, r7, #0x38 
0xbb8e fdf7daee blx #0x9944  ; {"target": "0x9944", "symbols": [], "plt_slot": "0x1f1e0", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xbb92 96e80300 ldm.w r6, {r0, r1} 
0xbb96 07f1c002 add.w r2, r7, #0xc0 
0xbb9a 0023 movs r3, #0 
0xbb9c 82e80300 stm.w r2, {r0, r1} 
0xbba0 2046 mov r0, r4 
0xbba2 0093 str r3, [sp] 
0xbba4 1146 mov r1, r2 
0xbba6 2fe0 b #0xbc08  ; {"target": "0xbc08", "symbols": []}
0xbba8 07f13000 add.w r0, r7, #0x30 
0xbbac 3146 mov r1, r6 
0xbbae 4246 mov r2, r8 
0xbbb0 fef7e6eb blx #0xa380  ; {"target": "0xa380", "symbols": [], "plt_slot": "0x1f530", "relocations": [{"name": "_ZN9CmnMRUtil14model_case_keyC1EPKcm", "type": 22}]}
0xbbb4 07f11006 add.w r6, r7, #0x10 
0xbbb8 04f59071 add.w r1, r4, #0x120 
0xbbbc 3046 mov r0, r6 
0xbbbe 07f13002 add.w r2, r7, #0x30 
0xbbc2 fdf7c0ee blx #0x9944  ; {"target": "0x9944", "symbols": [], "plt_slot": "0x1f1e0", "relocations": [{"name": "_ZNSt8multimapIN9CmnMRUtil14model_case_keyENS0_16model_case_valueESt4lessIS1_ESaISt4pairIKS1_S2_EEE11equal_rangeERS6_", "type": 22}]}
0xbbc6 96e80300 ldm.w r6, {r0, r1} 
0xbbca 07f1c003 add.w r3, r7, #0xc0 
0xbbce 83e80300 stm.w r3, {r0, r1} 
0xbbd2 1846 mov r0, r3 
0xbbd4 fef78ce9 blx #0x9ef0  ; {"target": "0x9ef0", "symbols": [], "plt_slot": "0x1f3b8", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN9CmnMRUtil14model_case_keyENS1_16model_case_valueEEEptEv", "type": 22}]}
0xbbd8 0346 mov r3, r0 
0xbbda 2846 mov r0, r5 
0xbbdc 9968 ldr r1, [r3, #8] 
0xbbde fef78ae8 blx #0x9cf4  ; {"target": "0x9cf4", "symbols": [], "plt_slot": "0x1f310", "relocations": [{"name": "_ZN9PrmNumber3GETEPK9ParamListm", "type": 22}]}
0xbbe2 a0b1 cbz r0, #0xbc0e 
0xbbe4 fef788ea blx #0xa0f8  ; {"target": "0xa0f8", "symbols": [], "plt_slot": "0x1f460", "relocations": [{"name": "_ZNK9PrmNumber9getNumberEv", "type": 22}]}
0xbbe8 40b2 sxtb r0, r0 
0xbbea 2a28 cmp r0, #0x2a 
0xbbec 05dc bgt #0xbbfa 
0xbbee 2928 cmp r0, #0x29 
0xbbf0 05da bge #0xbbfe 
0xbbf2 0938 subs r0, #9 
0xbbf4 1a28 cmp r0, #0x1a 
0xbbf6 0ad8 bhi #0xbc0e 
0xbbf8 01e0 b #0xbbfe  ; {"target": "0xbbfe", "symbols": []}
0xbbfa 3228 cmp r0, #0x32 
0xbbfc 07d1 bne #0xbc0e 
0xbbfe 2046 mov r0, r4 
0xbc00 07f1c001 add.w r1, r7, #0xc0 
0xbc04 0023 movs r3, #0 
0xbc06 0093 str r3, [sp] 
0xbc08 2a46 mov r2, r5 
0xbc0a fef79aea blx #0xa140  ; {"target": "0xa140", "symbols": [], "plt_slot": "0x1f478", "relocations": [{"name": "_ZN9CmnMRUtil12write_backupERSt4pairISt17_Rb_tree_iteratorIS0_IKNS_14model_case_keyENS_16model_case_valueEEES6_EP9ParamListPSt3mapIiiSt4lessIiESaIS0_IKiiEEEb", "type": 22}]}
0xbc0e 07f12400 add.w r0, r7, #0x24 
0xbc12 fef7dcea blx #0xa1cc  ; {"target": "0xa1cc", "symbols": [], "plt_slot": "0x1f4a4", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xbc16 1ae0 b #0xbc4e  ; {"target": "0xbc4e", "symbols": []}
0xbc18 4846 mov r0, sb 
0xbc1a fdf70cef blx #0x9a34  ; {"target": "0x9a34", "symbols": [], "plt_slot": "0x1f22c", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xbc1e ffe7 b #0xbc20  ; {"target": "0xbc20", "symbols": []}
0xbc20 07f12400 add.w r0, r7, #0x24 
0xbc24 fef7d2ea blx #0xa1cc  ; {"target": "0xa1cc", "symbols": [], "plt_slot": "0x1f4a4", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xbc28 ffe7 b #0xbc2a  ; {"target": "0xbc2a", "symbols": []}
0xbc2a 07f1cc00 add.w r0, r7, #0xcc 
0xbc2e fef7e0ea blx #0xa1f0  ; {"target": "0xa1f0", "symbols": [], "plt_slot": "0x1f4b0", "relocations": [{"name": "_ZN14CmnViewInhUtilD1Ev", "type": 22}]}
0xbc32 03e0 b #0xbc3c  ; {"target": "0xbc3c", "symbols": []}
0xbc34 07f12400 add.w r0, r7, #0x24 
0xbc38 fef7c8ea blx #0xa1cc  ; {"target": "0xa1cc", "symbols": [], "plt_slot": "0x1f4a4", "relocations": [{"name": "_ZN14CmnViewExpModeD1Ev", "type": 22}]}
0xbc3c fdf7a0ef blx #0x9b80  ; {"target": "0x9b80", "symbols": [], "plt_slot": "0x1f294", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xbc40 2046 mov r0, r4 
0xbc42 fef790ea blx #0xa164  ; {"target": "0xa164", "symbols": [], "plt_slot": "0x1f484", "relocations": [{"name": "_ZN9CmnMRUtil5isDSCEv", "type": 22}]}
0xbc46 0028 cmp r0, #0 
0xbc48 3ff440ad beq.w #0xb6cc 
0xbc4c 2be5 b #0xb6a6  ; {"target": "0xb6a6", "symbols": []}
0xbc4e 07f1d407 add.w r7, r7, #0xd4 
0xbc52 bd46 mov sp, r7 
0xbc54 bde8f08f pop.w {r4, r5, r6, r7, r8, sb, sl, fp, pc} 
0xbc58 8700 lsls r7, r0, #2 
0xbc5a 0701 lsls r7, r0, #4 
```

### _ZN9CmnMRUtil19requestModelExecuteEPKcmP9ParamList (0xbc5d)
Decoded 26 / 26 bytes.
```text
0xbc5c b0b5 push {r4, r5, r7, lr} 
0xbc5e 82b0 sub sp, #8 
0xbc60 0d46 mov r5, r1 
0xbc62 1446 mov r4, r2 
0xbc64 0021 movs r1, #0 
0xbc66 0093 str r3, [sp] 
0xbc68 02af add r7, sp, #8 
0xbc6a 2a46 mov r2, r5 
0xbc6c 2346 mov r3, r4 
0xbc6e fef766eb blx #0xa33c  ; {"target": "0xa33c", "symbols": [], "plt_slot": "0x1f51c", "relocations": [{"name": "_ZN9CmnMRUtil19requestModelExecuteEP8ViewBasePKcmP9ParamList", "type": 22}]}
0xbc72 bd46 mov sp, r7 
0xbc74 b0bd pop {r4, r5, r7, pc} 
```

## A7S: lib/libScalarDaemon.so
SHA256: `9ec2744f6d502ac19e523b97acf94d85433964eb406b015376e29d8f598b9392`

### _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm (0xebaa5)
Decoded 36 / 36 bytes.
```text
0xebaa4 064b ldr r3, [pc, #0x18]  ; literal 0xebac0 = 0x9cb4c
0xebaa6 074a ldr r2, [pc, #0x1c]  ; literal 0xebac4 = 0x3ea4
0xebaa8 7b44 add r3, pc 
0xebaaa 80b5 push {r7, lr} 
0xebaac 00af add r7, sp, #0 
0xebaae 9b58 ldr r3, [r3, r2] 
0xebab0 1b68 ldr r3, [r3] 
0xebab2 0bb1 cbz r3, #0xebab8 
0xebab4 9847 blx r3  ; {}
0xebab6 80bd pop {r7, pc} 
0xebab8 4ff0ff30 mov.w r0, #-1 
0xebabc 80bd pop {r7, pc} 
0xebabe 00bf nop  
0xebac0 4ccb ldm r3, {r2, r3, r6} 
0xebac2 0900 movs r1, r1 
0xebac4 a43e subs r6, #0xa4 
0xebac6 0000 movs r0, r0 
```

### _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdENS_9SYS_MODELEm (0xebac9)
Decoded 20 / 20 bytes.
```text
0xebac8 b0b5 push {r4, r5, r7, lr} 
0xebaca 00af add r7, sp, #0 
0xebacc 0c46 mov r4, r1 
0xebace faf708e9 blx #0xe5ce0  ; {"target": "0xe5ce0", "symbols": [], "plt_slot": "0x18ace4", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE", "type": 22}]}
0xebad2 2146 mov r1, r4 
0xebad4 bde8b040 pop.w {r4, r5, r7, lr} 
0xebad8 f5f758bc b.w #0xe138c  ; {"target": "0xe138c", "symbols": [], "plt_slot": "0x18953c", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xec4eb)
Decoded 192 / 192 bytes.
```text
0xec4ea 2de9f041 push.w {r4, r5, r6, r7, r8, lr} 
0xec4ee 86b0 sub sp, #0x18 
0xec4f0 00af add r7, sp, #0 
0xec4f2 0446 mov r4, r0 
0xec4f4 9046 mov r8, r2 
0xec4f6 7960 str r1, [r7, #4] 
0xec4f8 04f11806 add.w r6, r4, #0x18 
0xec4fc f8f706e9 blx #0xe470c  ; {"target": "0xe470c", "symbols": [], "plt_slot": "0x18a5d8", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xec500 07f11400 add.w r0, r7, #0x14 
0xec504 f9f76ce9 blx #0xe57e0  ; {"target": "0xe57e0", "symbols": [], "plt_slot": "0x18ab48", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEC1Ev", "type": 22}]}
0xec508 391d adds r1, r7, #4 
0xec50a 3046 mov r0, r6 
0xec50c faf7baee blx #0xe7284  ; {"target": "0xe7284", "symbols": [], "plt_slot": "0x18b3ec", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE4findERSA_", "type": 22}]}
0xec510 7861 str r0, [r7, #0x14] 
0xec512 3046 mov r0, r6 
0xec514 f7f726e9 blx #0xe3764  ; {"target": "0xe3764", "symbols": [], "plt_slot": "0x18a0c8", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE3endEv", "type": 22}]}
0xec518 07f11801 add.w r1, r7, #0x18 
0xec51c 41f8080d str r0, [r1, #-0x8]! 
0xec520 07f11400 add.w r0, r7, #0x14 
0xec524 faf78aee blx #0xe723c  ; {"target": "0xe723c", "symbols": [], "plt_slot": "0x18b3d4", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEeqERKSA_", "type": 22}]}
0xec528 0028 cmp r0, #0 
0xec52a 35d1 bne #0xec598 
0xec52c 07f11400 add.w r0, r7, #0x14 
0xec530 f9f726ee blx #0xe6180  ; {"target": "0xe6180", "symbols": [], "plt_slot": "0x18ae68", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEptEv", "type": 22}]}
0xec534 051d adds r5, r0, #4 
0xec536 07f10c00 add.w r0, r7, #0xc 
0xec53a f2f7e2ef blx #0xdf500  ; {"target": "0xdf500", "symbols": [], "plt_slot": "0x188b58", "relocations": [{"name": "_ZNSt14_List_iteratorIPN12SCALARDAEMON15SDEventObserverEEC1Ev", "type": 22}]}
0xec53e 2846 mov r0, r5 
0xec540 f2f7f8ee blx #0xdf334  ; {"target": "0xdf334", "symbols": [], "plt_slot": "0x188ac4", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE5beginEv", "type": 22}]}
0xec544 f860 str r0, [r7, #0xc] 
0xec546 1be0 b #0xec580  ; {"target": "0xec580", "symbols": []}
0xec548 07f10c00 add.w r0, r7, #0xc 
0xec54c fbf7ace8 blx #0xe76a8  ; {"target": "0xe76a8", "symbols": [], "plt_slot": "0x18b544", "relocations": [{"name": "_ZNKSt14_List_iteratorIPN12SCALARDAEMON15SDEventObserverEEdeEv", "type": 22}]}
0xec550 0368 ldr r3, [r0] 
0xec552 4345 cmp r3, r8 
0xec554 10d1 bne #0xec578 
0xec556 2846 mov r0, r5 
0xec558 f968 ldr r1, [r7, #0xc] 
0xec55a f5f72aef blx #0xe23b0  ; {"target": "0xe23b0", "symbols": [], "plt_slot": "0x189a68", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE5eraseESt14_List_iteratorIS2_E", "type": 22}]}
0xec55e 2846 mov r0, r5 
0xec560 f9f788ed blx #0xe6074  ; {"target": "0xe6074", "symbols": [], "plt_slot": "0x18ae10", "relocations": [{"name": "_ZNKSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE5emptyEv", "type": 22}]}
0xec564 18b1 cbz r0, #0xec56e 
0xec566 3046 mov r0, r6 
0xec568 7969 ldr r1, [r7, #0x14] 
0xec56a f8f748eb blx #0xe4bfc  ; {"target": "0xe4bfc", "symbols": [], "plt_slot": "0x18a770", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE5eraseESt17_Rb_tree_iteratorISB_E", "type": 22}]}
0xec56e 2046 mov r0, r4 
0xec570 fbf792ef blx #0xe8498  ; {"target": "0xe8498", "symbols": [], "plt_slot": "0x18b9c4", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xec574 0020 movs r0, #0 
0xec576 13e0 b #0xec5a0  ; {"target": "0xec5a0", "symbols": []}
0xec578 07f10c00 add.w r0, r7, #0xc 
0xec57c f6f78ae8 blx #0xe2694  ; {"target": "0xe2694", "symbols": [], "plt_slot": "0x189b5c", "relocations": [{"name": "_ZNSt14_List_iteratorIPN12SCALARDAEMON15SDEventObserverEEppEv", "type": 22}]}
0xec580 2846 mov r0, r5 
0xec582 f2f73ced blx #0xdeffc  ; {"target": "0xdeffc", "symbols": [], "plt_slot": "0x1889b8", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE3endEv", "type": 22}]}
0xec586 07f10801 add.w r1, r7, #8 
0xec58a b860 str r0, [r7, #8] 
0xec58c 07f10c00 add.w r0, r7, #0xc 
0xec590 f8f7b6e8 blx #0xe4700  ; {"target": "0xe4700", "symbols": [], "plt_slot": "0x18a5d4", "relocations": [{"name": "_ZNKSt14_List_iteratorIPN12SCALARDAEMON15SDEventObserverEEneERKS3_", "type": 22}]}
0xec594 0028 cmp r0, #0 
0xec596 d7d1 bne #0xec548 
0xec598 2046 mov r0, r4 
0xec59a fbf77eef blx #0xe8498  ; {"target": "0xe8498", "symbols": [], "plt_slot": "0x18b9c4", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xec59e 0220 movs r0, #2 
0xec5a0 07f11807 add.w r7, r7, #0x18 
0xec5a4 bd46 mov sp, r7 
0xec5a6 bde8f081 pop.w {r4, r5, r6, r7, r8, pc} 
```

### _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xecae9)
Decoded 242 / 242 bytes.
```text
0xecae8 f0b5 push {r4, r5, r6, r7, lr} 
0xecaea 91b0 sub sp, #0x44 
0xecaec 00af add r7, sp, #0 
0xecaee 0546 mov r5, r0 
0xecaf0 3a60 str r2, [r7] 
0xecaf2 05f11804 add.w r4, r5, #0x18 
0xecaf6 7960 str r1, [r7, #4] 
0xecaf8 f7f708ee blx #0xe470c  ; {"target": "0xe470c", "symbols": [], "plt_slot": "0x18a5d8", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xecafc 07f13c00 add.w r0, r7, #0x3c 
0xecb00 f8f76eee blx #0xe57e0  ; {"target": "0xe57e0", "symbols": [], "plt_slot": "0x18ab48", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEC1Ev", "type": 22}]}
0xecb04 391d adds r1, r7, #4 
0xecb06 2046 mov r0, r4 
0xecb08 faf7bceb blx #0xe7284  ; {"target": "0xe7284", "symbols": [], "plt_slot": "0x18b3ec", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE4findERSA_", "type": 22}]}
0xecb0c f863 str r0, [r7, #0x3c] 
0xecb0e 2046 mov r0, r4 
0xecb10 f6f728ee blx #0xe3764  ; {"target": "0xe3764", "symbols": [], "plt_slot": "0x18a0c8", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE3endEv", "type": 22}]}
0xecb14 07f14001 add.w r1, r7, #0x40 
0xecb18 41f8080d str r0, [r1, #-0x8]! 
0xecb1c 07f13c00 add.w r0, r7, #0x3c 
0xecb20 faf78ceb blx #0xe723c  ; {"target": "0xe723c", "symbols": [], "plt_slot": "0x18b3d4", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEeqERKSA_", "type": 22}]}
0xecb24 a0b3 cbz r0, #0xecb90 
0xecb26 07f13000 add.w r0, r7, #0x30 
0xecb2a f4f71aeb blx #0xe1160  ; {"target": "0xe1160", "symbols": [], "plt_slot": "0x189488", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EEC1Ev", "type": 22}]}
0xecb2e 07f13000 add.w r0, r7, #0x30 
0xecb32 3946 mov r1, r7 
0xecb34 f4f7f2ee blx #0xe191c  ; {"target": "0xe191c", "symbols": [], "plt_slot": "0x189704", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE9push_backERKS2_", "type": 22}]}
0xecb38 07f12800 add.w r0, r7, #0x28 
0xecb3c 07f13001 add.w r1, r7, #0x30 
0xecb40 7e68 ldr r6, [r7, #4] 
0xecb42 f9f774eb blx #0xe622c  ; {"target": "0xe622c", "symbols": [], "plt_slot": "0x18aea0", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EEC1ERKS4_", "type": 22}]}
0xecb46 07f11400 add.w r0, r7, #0x14 
0xecb4a 3146 mov r1, r6 
0xecb4c 07f12802 add.w r2, r7, #0x28 
0xecb50 f2f7b2ef blx #0xdfab8  ; {"target": "0xdfab8", "symbols": [], "plt_slot": "0x188d30", "relocations": [{"name": "_ZSt9make_pairIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EEESt4pairIT_T0_ES8_S9_", "type": 22}]}
0xecb54 07f10800 add.w r0, r7, #8 
0xecb58 07f11401 add.w r1, r7, #0x14 
0xecb5c f4f76aea blx #0xe1034  ; {"target": "0xe1034", "symbols": [], "plt_slot": "0x189424", "relocations": [{"name": "_ZNSt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS5_EEEC1IS1_S7_EERKS_IT_T0_E", "type": 22}]}
0xecb60 07f12000 add.w r0, r7, #0x20 
0xecb64 2146 mov r1, r4 
0xecb66 07f10802 add.w r2, r7, #8 
0xecb6a f3f77eeb blx #0xe0268  ; {"target": "0xe0268", "symbols": [], "plt_slot": "0x188fac", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE6insertERKSB_", "type": 22}]}
0xecb6e 07f10800 add.w r0, r7, #8 
0xecb72 f9f75eef blx #0xe6a30  ; {"target": "0xe6a30", "symbols": [], "plt_slot": "0x18b138", "relocations": [{"name": "_ZNSt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS5_EEED1Ev", "type": 22}]}
0xecb76 07f11400 add.w r0, r7, #0x14 
0xecb7a f2f77aef blx #0xdfa70  ; {"target": "0xdfa70", "symbols": [], "plt_slot": "0x188d18", "relocations": [{"name": "_ZNSt4pairIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EEED1Ev", "type": 22}]}
0xecb7e 07f12800 add.w r0, r7, #0x28 
0xecb82 f3f7f8ea blx #0xe0174  ; {"target": "0xe0174", "symbols": [], "plt_slot": "0x188f5c", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EED1Ev", "type": 22}]}
0xecb86 07f13000 add.w r0, r7, #0x30 
0xecb8a f3f7f4ea blx #0xe0174  ; {"target": "0xe0174", "symbols": [], "plt_slot": "0x188f5c", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EED1Ev", "type": 22}]}
0xecb8e 07e0 b #0xecba0  ; {"target": "0xecba0", "symbols": []}
0xecb90 07f13c00 add.w r0, r7, #0x3c 
0xecb94 f9f7f4ea blx #0xe6180  ; {"target": "0xe6180", "symbols": [], "plt_slot": "0x18ae68", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEptEv", "type": 22}]}
0xecb98 3946 mov r1, r7 
0xecb9a 0430 adds r0, #4 
0xecb9c f4f7beee blx #0xe191c  ; {"target": "0xe191c", "symbols": [], "plt_slot": "0x189704", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EE9push_backERKS2_", "type": 22}]}
0xecba0 2846 mov r0, r5 
0xecba2 fbf77aec blx #0xe8498  ; {"target": "0xe8498", "symbols": [], "plt_slot": "0x18b9c4", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xecba6 0020 movs r0, #0 
0xecba8 07f14407 add.w r7, r7, #0x44 
0xecbac bd46 mov sp, r7 
0xecbae f0bd pop {r4, r5, r6, r7, pc} 
0xecbb0 07f10800 add.w r0, r7, #8 
0xecbb4 f9f73cef blx #0xe6a30  ; {"target": "0xe6a30", "symbols": [], "plt_slot": "0x18b138", "relocations": [{"name": "_ZNSt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS5_EEED1Ev", "type": 22}]}
0xecbb8 ffe7 b #0xecbba  ; {"target": "0xecbba", "symbols": []}
0xecbba 07f11400 add.w r0, r7, #0x14 
0xecbbe f2f758ef blx #0xdfa70  ; {"target": "0xdfa70", "symbols": [], "plt_slot": "0x188d18", "relocations": [{"name": "_ZNSt4pairIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EEED1Ev", "type": 22}]}
0xecbc2 ffe7 b #0xecbc4  ; {"target": "0xecbc4", "symbols": []}
0xecbc4 07f12800 add.w r0, r7, #0x28 
0xecbc8 f3f7d4ea blx #0xe0174  ; {"target": "0xe0174", "symbols": [], "plt_slot": "0x188f5c", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EED1Ev", "type": 22}]}
0xecbcc ffe7 b #0xecbce  ; {"target": "0xecbce", "symbols": []}
0xecbce 07f13000 add.w r0, r7, #0x30 
0xecbd2 f3f7d0ea blx #0xe0174  ; {"target": "0xe0174", "symbols": [], "plt_slot": "0x188f5c", "relocations": [{"name": "_ZNSt4listIPN12SCALARDAEMON15SDEventObserverESaIS2_EED1Ev", "type": 22}]}
0xecbd6 f7f796ea blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xecbdb)
Decoded 114 / 114 bytes.
```text
0xecbda 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0xecbde 8ab0 sub sp, #0x28 
0xecbe0 b1f1ff3f cmp.w r1, #-1 
0xecbe4 00af add r7, sp, #0 
0xecbe6 0546 mov r5, r0 
0xecbe8 8946 mov sb, r1 
0xecbea 9246 mov sl, r2 
0xecbec 1e46 mov r6, r3 
0xecbee bc6c ldr r4, [r7, #0x48] 
0xecbf0 24d0 beq #0xecc3c 
0xecbf2 07f12008 add.w r8, r7, #0x20 
0xecbf6 f7f78aed blx #0xe470c  ; {"target": "0xe470c", "symbols": [], "plt_slot": "0x18a5d8", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xecbfa 4046 mov r0, r8 
0xecbfc 4946 mov r1, sb 
0xecbfe 5246 mov r2, sl 
0xecc00 f8f7bee8 blx #0xe4d80  ; {"target": "0xe4d80", "symbols": [], "plt_slot": "0x18a7ec", "relocations": [{"name": "_ZSt9make_pairImjESt4pairIT_T0_ES1_S2_", "type": 22}]}
0xecc04 98e80600 ldm.w r8, {r1, r2} 
0xecc08 3346 mov r3, r6 
0xecc0a 07f10c00 add.w r0, r7, #0xc 
0xecc0e f9f7f6ea blx #0xe61fc  ; {"target": "0xe61fc", "symbols": [], "plt_slot": "0x18ae90", "relocations": [{"name": "_ZSt9make_pairISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDEES0_IT_T0_ES4_S5_", "type": 22}]}
0xecc12 07f10c01 add.w r1, r7, #0xc 
0xecc16 3846 mov r0, r7 
0xecc18 f8f720ee blx #0xe585c  ; {"target": "0xe585c", "symbols": [], "plt_slot": "0x18ab70", "relocations": [{"name": "_ZNSt4pairIKS_ImjEN12SCALARDAEMON11SD_EVENT_IDEEC1IS0_S3_EERKS_IT_T0_E", "type": 22}]}
0xecc1c 07f11800 add.w r0, r7, #0x18 
0xecc20 2946 mov r1, r5 
0xecc22 3a46 mov r2, r7 
0xecc24 f4f79eeb blx #0xe1364  ; {"target": "0xe1364", "symbols": [], "plt_slot": "0x189530", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEE6insertERKS7_", "type": 22}]}
0xecc28 2846 mov r0, r5 
0xecc2a fbf736ec blx #0xe8498  ; {"target": "0xe8498", "symbols": [], "plt_slot": "0x18b9c4", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xecc2e 3cb1 cbz r4, #0xecc40 
0xecc30 2846 mov r0, r5 
0xecc32 3146 mov r1, r6 
0xecc34 2246 mov r2, r4 
0xecc36 f4f734ec blx #0xe14a0  ; {"target": "0xe14a0", "symbols": [], "plt_slot": "0x189594", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xecc3a 02e0 b #0xecc42  ; {"target": "0xecc42", "symbols": []}
0xecc3c 0220 movs r0, #2 
0xecc3e 00e0 b #0xecc42  ; {"target": "0xecc42", "symbols": []}
0xecc40 2046 mov r0, r4 
0xecc42 07f12807 add.w r7, r7, #0x28 
0xecc46 bd46 mov sp, r7 
0xecc48 bde8f087 pop.w {r4, r5, r6, r7, r8, sb, sl, pc} 
```

### _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xecc4d)
Decoded 28 / 28 bytes.
```text
0xecc4c 90b5 push {r4, r7, lr} 
0xecc4e 83b0 sub sp, #0xc 
0xecc50 1446 mov r4, r2 
0xecc52 4ff0ff32 mov.w r2, #-1 
0xecc56 0093 str r3, [sp] 
0xecc58 02af add r7, sp, #8 
0xecc5a 2346 mov r3, r4 
0xecc5c f2f7eeed blx #0xdf83c  ; {"target": "0xdf83c", "symbols": [], "plt_slot": "0x188c60", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xecc60 07f10407 add.w r7, r7, #4 
0xecc64 bd46 mov sp, r7 
0xecc66 90bd pop {r4, r7, pc} 
```

### _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xecc69)
Decoded 36 / 36 bytes.
```text
0xecc68 2de9f041 push.w {r4, r5, r6, r7, r8, lr} 
0xecc6c 00af add r7, sp, #0 
0xecc6e 0446 mov r4, r0 
0xecc70 0846 mov r0, r1 
0xecc72 1146 mov r1, r2 
0xecc74 1e46 mov r6, r3 
0xecc76 bd69 ldr r5, [r7, #0x18] 
0xecc78 f4f78aeb blx #0xe1390  ; {"target": "0xe1390", "symbols": [], "plt_slot": "0x18953c", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm", "type": 22}]}
0xecc7c 3246 mov r2, r6 
0xecc7e 2b46 mov r3, r5 
0xecc80 0146 mov r1, r0 
0xecc82 2046 mov r0, r4 
0xecc84 bde8f041 pop.w {r4, r5, r6, r7, r8, lr} 
0xecc88 f6f792bf b.w #0xe3bb0  ; {"target": "0xe3bb0", "symbols": [], "plt_slot": "0x18a22c", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE (0xecc8d)
Decoded 44 / 44 bytes.
```text
0xecc8c 2de9f041 push.w {r4, r5, r6, r7, r8, lr} 
0xecc90 00af add r7, sp, #0 
0xecc92 0446 mov r4, r0 
0xecc94 0846 mov r0, r1 
0xecc96 1146 mov r1, r2 
0xecc98 1e46 mov r6, r3 
0xecc9a bd69 ldr r5, [r7, #0x18] 
0xecc9c d7f81c80 ldr.w r8, [r7, #0x1c] 
0xecca0 f4f776eb blx #0xe1390  ; {"target": "0xe1390", "symbols": [], "plt_slot": "0x18953c", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm", "type": 22}]}
0xecca4 3246 mov r2, r6 
0xecca6 2b46 mov r3, r5 
0xecca8 c7f81880 str.w r8, [r7, #0x18] 
0xeccac 0146 mov r1, r0 
0xeccae 2046 mov r0, r4 
0xeccb0 bde8f041 pop.w {r4, r5, r6, r7, r8, lr} 
0xeccb4 f2f7c0bd b.w #0xdf838  ; {"target": "0xdf838", "symbols": [], "plt_slot": "0x188c60", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
```

### _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE (0xf9ad5)
Decoded 12 / 12 bytes.
```text
0xf9ad4 80b5 push {r7, lr} 
0xf9ad6 00af add r7, sp, #0 
0xf9ad8 bde88040 pop.w {r7, lr} 
0xf9adc ecf7feb8 b.w #0xe5cdc  ; {"target": "0xe5cdc", "symbols": [], "plt_slot": "0x18ace4", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE", "type": 22}]}
```

### _ZN12SCALARDAEMON16SystemModelGroup32registerAllModelParameterEntriesEv (0xfd8e1)
Decoded 70 / 70 bytes.
```text
0xfd8e0 90b5 push {r4, r7, lr} 
0xfd8e2 83b0 sub sp, #0xc 
0xfd8e4 00af add r7, sp, #0 
0xfd8e6 0446 mov r4, r0 
0xfd8e8 381d adds r0, r7, #4 
0xfd8ea e6f7fae8 blx #0xe3ae0  ; {"target": "0xe3ae0", "symbols": [], "plt_slot": "0x18a1e8", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xfd8ee 2046 mov r0, r4 
0xfd8f0 e4f794ed blx #0xe241c  ; {"target": "0xe241c", "symbols": [], "plt_slot": "0x189a8c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xfd8f4 7860 str r0, [r7, #4] 
0xfd8f6 08e0 b #0xfd90a  ; {"target": "0xfd90a", "symbols": []}
0xfd8f8 381d adds r0, r7, #4 
0xfd8fa e4f7eaea blx #0xe1ed0  ; {"target": "0xe1ed0", "symbols": [], "plt_slot": "0x1898dc", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xfd8fe 4068 ldr r0, [r0, #4] 
0xfd900 e5f772e8 blx #0xe29e8  ; {"target": "0xe29e8", "symbols": [], "plt_slot": "0x189c6c", "relocations": [{"name": "_ZN12SCALARDAEMON11SystemModel29registerModelParameterEntriesEv", "type": 22}]}
0xfd904 381d adds r0, r7, #4 
0xfd906 eaf7ecee blx #0xe86e0  ; {"target": "0xe86e0", "symbols": [], "plt_slot": "0x18ba7c", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv", "type": 22}]}
0xfd90a 2046 mov r0, r4 
0xfd90c e2f764ef blx #0xe07d8  ; {"target": "0xe07d8", "symbols": [], "plt_slot": "0x189170", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xfd910 3946 mov r1, r7 
0xfd912 3860 str r0, [r7] 
0xfd914 381d adds r0, r7, #4 
0xfd916 e9f784ef blx #0xe7820  ; {"target": "0xe7820", "symbols": [], "plt_slot": "0x18b5c0", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xfd91a 0028 cmp r0, #0 
0xfd91c ecd1 bne #0xfd8f8 
0xfd91e 07f10c07 add.w r7, r7, #0xc 
0xfd922 bd46 mov sp, r7 
0xfd924 90bd pop {r4, r7, pc} 
```

### _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv (0xfd929)
Decoded 152 / 152 bytes.
```text
0xfd928 b0b5 push {r4, r5, r7, lr} 
0xfd92a 84b0 sub sp, #0x10 
0xfd92c 02af add r7, sp, #8 
0xfd92e 0546 mov r5, r0 
0xfd930 ebf720e9 blx #0xe8b74  ; {"target": "0xe8b74", "symbols": [], "plt_slot": "0x18bbf0", "relocations": [{"name": "_ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv", "type": 22}]}
0xfd934 e8f704ee blx #0xe6540  ; {"target": "0xe6540", "symbols": [], "plt_slot": "0x18afa0", "relocations": [{"name": "_ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv", "type": 22}]}
0xfd938 e0b1 cbz r0, #0xfd974 
0xfd93a e9f716eb blx #0xe6f68  ; {"target": "0xe6f68", "symbols": [], "plt_slot": "0x18b2e8", "relocations": [{"name": "_ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv", "type": 22}]}
0xfd93e 0446 mov r4, r0 
0xfd940 c0b1 cbz r0, #0xfd974 
0xfd942 1c49 ldr r1, [pc, #0x70]  ; literal 0xfd9b4 = 0x11012007
0xfd944 1022 movs r2, #0x10 
0xfd946 0023 movs r3, #0 
0xfd948 e6f734e9 blx #0xe3bb4  ; {"target": "0xe3bb4", "symbols": [], "plt_slot": "0x18a22c", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xfd94c 1a49 ldr r1, [pc, #0x68]  ; literal 0xfd9b8 = 0x1100400b
0xfd94e 1122 movs r2, #0x11 
0xfd950 0023 movs r3, #0 
0xfd952 2046 mov r0, r4 
0xfd954 e6f72ee9 blx #0xe3bb4  ; {"target": "0xe3bb4", "symbols": [], "plt_slot": "0x18a22c", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xfd958 1849 ldr r1, [pc, #0x60]  ; literal 0xfd9bc = 0x11014001
0xfd95a 1e22 movs r2, #0x1e 
0xfd95c 0023 movs r3, #0 
0xfd95e 2046 mov r0, r4 
0xfd960 e6f728e9 blx #0xe3bb4  ; {"target": "0xe3bb4", "symbols": [], "plt_slot": "0x18a22c", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xfd964 0023 movs r3, #0 
0xfd966 2046 mov r0, r4 
0xfd968 0093 str r3, [sp] 
0xfd96a 1449 ldr r1, [pc, #0x50]  ; literal 0xfd9bc = 0x11014001
0xfd96c 0122 movs r2, #1 
0xfd96e 1f33 adds r3, #0x1f 
0xfd970 e1f764ef blx #0xdf83c  ; {"target": "0xdf83c", "symbols": [], "plt_slot": "0x188c60", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE", "type": 22}]}
0xfd974 381d adds r0, r7, #4 
0xfd976 e6f7b4e8 blx #0xe3ae0  ; {"target": "0xe3ae0", "symbols": [], "plt_slot": "0x18a1e8", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xfd97a 2846 mov r0, r5 
0xfd97c e4f74eed blx #0xe241c  ; {"target": "0xe241c", "symbols": [], "plt_slot": "0x189a8c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xfd980 7860 str r0, [r7, #4] 
0xfd982 08e0 b #0xfd996  ; {"target": "0xfd996", "symbols": []}
0xfd984 381d adds r0, r7, #4 
0xfd986 e4f7a4ea blx #0xe1ed0  ; {"target": "0xe1ed0", "symbols": [], "plt_slot": "0x1898dc", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xfd98a 4068 ldr r0, [r0, #4] 
0xfd98c e8f796ee blx #0xe66bc  ; {"target": "0xe66bc", "symbols": [], "plt_slot": "0x18b01c", "relocations": [{"name": "_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv", "type": 22}]}
0xfd990 381d adds r0, r7, #4 
0xfd992 eaf7a6ee blx #0xe86e0  ; {"target": "0xe86e0", "symbols": [], "plt_slot": "0x18ba7c", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv", "type": 22}]}
0xfd996 2846 mov r0, r5 
0xfd998 e2f71eef blx #0xe07d8  ; {"target": "0xe07d8", "symbols": [], "plt_slot": "0x189170", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xfd99c 3946 mov r1, r7 
0xfd99e 3860 str r0, [r7] 
0xfd9a0 381d adds r0, r7, #4 
0xfd9a2 e9f73eef blx #0xe7820  ; {"target": "0xe7820", "symbols": [], "plt_slot": "0x18b5c0", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xfd9a6 0028 cmp r0, #0 
0xfd9a8 ecd1 bne #0xfd984 
0xfd9aa 07f10807 add.w r7, r7, #8 
0xfd9ae bd46 mov sp, r7 
0xfd9b0 b0bd pop {r4, r5, r7, pc} 
0xfd9b2 00bf nop  
0xfd9b4 0720 movs r0, #7 
0xfd9b6 0111 asrs r1, r0, #4 
0xfd9b8 0b40 ands r3, r1 
0xfd9ba 0011 asrs r0, r0, #4 
0xfd9bc 0140 ands r1, r0 
0xfd9be 0111 asrs r1, r0, #4 
```

### _ZNK12SCALARDAEMON16SystemModelGroup18getSystemModelInfoENS_9SYS_MODELEj (0xfdcb9)
Decoded 24 / 24 bytes.
```text
0xfdcb8 b0b5 push {r4, r5, r7, lr} 
0xfdcba 00af add r7, sp, #0 
0xfdcbc 1446 mov r4, r2 
0xfdcbe e3f782ea blx #0xe11c4  ; {"target": "0xe11c4", "symbols": [], "plt_slot": "0x1894a8", "relocations": [{"name": "_ZNK12SCALARDAEMON16SystemModelGroup14getSystemModelENS_9SYS_MODELE", "type": 22}]}
0xfdcc2 20b1 cbz r0, #0xfdcce 
0xfdcc4 2146 mov r1, r4 
0xfdcc6 bde8b040 pop.w {r4, r5, r7, lr} 
0xfdcca e2f7cbb9 b.w #0xe0064  ; {"target": "0xe0064", "symbols": [], "plt_slot": "0x188f08", "relocations": [{"name": "_ZNK12SCALARDAEMON11SystemModel18getSystemModelInfoEj", "type": 22}]}
0xfdcce b0bd pop {r4, r5, r7, pc} 
```

## A7S: lib/libObj.so
SHA256: `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`

### _ZN11IdGenerator3GetEPKc (0x37f5fd)
Decoded 272 / 272 bytes.
```text
0x37f5fc b0b5 push {r4, r5, r7, lr} 
0x37f5fe a4b0 sub sp, #0x90 
0x37f600 0546 mov r5, r0 
0x37f602 00af add r7, sp, #0 
0x37f604 0378 ldrb r3, [r0] 
0x37f606 402b cmp r3, #0x40 
0x37f608 47d0 beq #0x37f69a 
0x37f60a fff71dfc bl #0x37ee48  ; {"target": "0x37ee48", "symbols": []}
0x37f60e 2946 mov r1, r5 
0x37f610 07f18c02 add.w r2, r7, #0x8c 
0x37f614 0446 mov r4, r0 
0x37f616 07f18000 add.w r0, r7, #0x80 
0x37f61a 66f5b2ea blx #0xe5b80  ; {"target": "0xe5b80", "symbols": [], "plt_slot": "0xefd5c8", "relocations": [{"name": "_ZNSsC1EPKcRKSaIcE", "type": 22}]}
0x37f61e 07f17c00 add.w r0, r7, #0x7c 
0x37f622 07f18001 add.w r1, r7, #0x80 
0x37f626 65f5f8ea blx #0xe4c18  ; {"target": "0xe4c18", "symbols": [], "plt_slot": "0xefd0e8", "relocations": [{"name": "_ZNSsC1ERKSs", "type": 22}]}
0x37f62a 2046 mov r0, r4 
0x37f62c 07f17c01 add.w r1, r7, #0x7c 
0x37f630 07f16802 add.w r2, r7, #0x68 
0x37f634 3b1d adds r3, r7, #4 
0x37f636 fff719fb bl #0x37ec6c  ; {"target": "0x37ec6c", "symbols": []}
0x37f63a 07f17c00 add.w r0, r7, #0x7c 
0x37f63e 62f514ee blx #0xe2268  ; {"target": "0xe2268", "symbols": [], "plt_slot": "0xefc3bc", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x37f642 07f17800 add.w r0, r7, #0x78 
0x37f646 07f16801 add.w r1, r7, #0x68 
0x37f64a 07f18802 add.w r2, r7, #0x88 
0x37f64e 66f598ea blx #0xe5b80  ; {"target": "0xe5b80", "symbols": [], "plt_slot": "0xefd5c8", "relocations": [{"name": "_ZNSsC1EPKcRKSaIcE", "type": 22}]}
0x37f652 201d adds r0, r4, #4 
0x37f654 07f17801 add.w r1, r7, #0x78 
0x37f658 fff7ecfe bl #0x37f434  ; {"target": "0x37f434", "symbols": []}
0x37f65c 0468 ldr r4, [r0] 
0x37f65e 07f17800 add.w r0, r7, #0x78 
0x37f662 62f502ee blx #0xe2268  ; {"target": "0xe2268", "symbols": [], "plt_slot": "0xefc3bc", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x37f666 8cb1 cbz r4, #0x37f68c 
0x37f668 07f17400 add.w r0, r7, #0x74 
0x37f66c 391d adds r1, r7, #4 
0x37f66e 07f18402 add.w r2, r7, #0x84 
0x37f672 66f586ea blx #0xe5b80  ; {"target": "0xe5b80", "symbols": [], "plt_slot": "0xefd5c8", "relocations": [{"name": "_ZNSsC1EPKcRKSaIcE", "type": 22}]}
0x37f676 2046 mov r0, r4 
0x37f678 07f17401 add.w r1, r7, #0x74 
0x37f67c 61f5d6eb blx #0xe0e2c  ; {"target": "0xe0e2c", "symbols": [], "plt_slot": "0xefbd58", "relocations": [{"name": "_ZN7IdTable6findIdESs", "type": 22}]}
0x37f680 0446 mov r4, r0 
0x37f682 07f17400 add.w r0, r7, #0x74 
0x37f686 62f5f0ed blx #0xe2268  ; {"target": "0xe2268", "symbols": [], "plt_slot": "0xefc3bc", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x37f68a 01e0 b #0x37f690  ; {"target": "0x37f690", "symbols": []}
0x37f68c 4ff0ff34 mov.w r4, #-1 
0x37f690 07f18000 add.w r0, r7, #0x80 
0x37f694 62f5e8ed blx #0xe2268  ; {"target": "0xe2268", "symbols": [], "plt_slot": "0xefc3bc", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x37f698 1ee0 b #0x37f6d8  ; {"target": "0x37f6d8", "symbols": []}
0x37f69a 1b49 ldr r1, [pc, #0x6c]  ; literal 0x37f708 = 0x83119c
0x37f69c 0522 movs r2, #5 
0x37f69e 7944 add r1, pc 
0x37f6a0 63f5acec blx #0xe2ffc  ; {"target": "0xe2ffc", "symbols": [], "plt_slot": "0xefc808", "relocations": [{"name": "strncmp", "type": 22}]}
0x37f6a4 b0b1 cbz r0, #0x37f6d4 
0x37f6a6 ac78 ldrb r4, [r5, #2] 
0x37f6a8 402c cmp r4, #0x40 
0x37f6aa 01d9 bls #0x37f6b0 
0x37f6ac 373c subs r4, #0x37 
0x37f6ae 00e0 b #0x37f6b2  ; {"target": "0x37f6b2", "symbols": []}
0x37f6b0 303c subs r4, #0x30 
0x37f6b2 eb78 ldrb r3, [r5, #3] 
0x37f6b4 2402 lsls r4, r4, #8 
0x37f6b6 402b cmp r3, #0x40 
0x37f6b8 01d9 bls #0x37f6be 
0x37f6ba 373b subs r3, #0x37 
0x37f6bc 00e0 b #0x37f6c0  ; {"target": "0x37f6c0", "symbols": []}
0x37f6be 303b subs r3, #0x30 
0x37f6c0 1a01 lsls r2, r3, #4 
0x37f6c2 2b79 ldrb r3, [r5, #4] 
0x37f6c4 402b cmp r3, #0x40 
0x37f6c6 01d9 bls #0x37f6cc 
0x37f6c8 373b subs r3, #0x37 
0x37f6ca 00e0 b #0x37f6ce  ; {"target": "0x37f6ce", "symbols": []}
0x37f6cc 303b subs r3, #0x30 
0x37f6ce 1419 adds r4, r2, r4 
0x37f6d0 e418 adds r4, r4, r3 
0x37f6d2 01e0 b #0x37f6d8  ; {"target": "0x37f6d8", "symbols": []}
0x37f6d4 6ff00104 mvn r4, #1 
0x37f6d8 2046 mov r0, r4 
0x37f6da 07f19007 add.w r7, r7, #0x90 
0x37f6de bd46 mov sp, r7 
0x37f6e0 b0bd pop {r4, r5, r7, pc} 
0x37f6e2 07f17c00 add.w r0, r7, #0x7c 
0x37f6e6 05e0 b #0x37f6f4  ; {"target": "0x37f6f4", "symbols": []}
0x37f6e8 07f17800 add.w r0, r7, #0x78 
0x37f6ec 02e0 b #0x37f6f4  ; {"target": "0x37f6f4", "symbols": []}
0x37f6ee 05e0 b #0x37f6fc  ; {"target": "0x37f6fc", "symbols": []}
0x37f6f0 07f17400 add.w r0, r7, #0x74 
0x37f6f4 62f5b8ed blx #0xe2268  ; {"target": "0xe2268", "symbols": [], "plt_slot": "0xefc3bc", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x37f6f8 00e0 b #0x37f6fc  ; {"target": "0x37f6fc", "symbols": []}
0x37f6fa ffe7 b #0x37f6fc  ; {"target": "0x37f6fc", "symbols": []}
0x37f6fc 07f18000 add.w r0, r7, #0x80 
0x37f700 62f5b2ed blx #0xe2268  ; {"target": "0xe2268", "symbols": [], "plt_slot": "0xefc3bc", "relocations": [{"name": "_ZNSsD1Ev", "type": 22}]}
0x37f704 61f5e2e8 blx #0xe08cc  ; {"target": "0xe08cc", "symbols": [], "plt_slot": "0xefbbac", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0x37f708 9c11 asrs r4, r3, #6 
0x37f70a 8300 lsls r3, r0, #2 
```

### _ZN13viewManagerIf12getModelInfoEPKciP9ParamListPKS2_ (0x3935e9)
Decoded 72 / 72 bytes.
```text
0x3935e8 2de9f043 push.w {r4, r5, r6, r7, r8, sb, lr} 
0x3935ec 83b0 sub sp, #0xc 
0x3935ee 0646 mov r6, r0 
0x3935f0 02af add r7, sp, #8 
0x3935f2 1046 mov r0, r2 
0x3935f4 0c4c ldr r4, [pc, #0x30]  ; literal 0x393628 = 0xb67b0a
0x3935f6 8846 mov r8, r1 
0x3935f8 1546 mov r5, r2 
0x3935fa 9946 mov sb, r3 
0x3935fc 4df504e9 blx #0xe0808  ; {"target": "0xe0808", "symbols": [], "plt_slot": "0xefbb6c", "relocations": [{"name": "_ZN9ParamList5clearEv", "type": 22}]}
0x393600 0a4b ldr r3, [pc, #0x28]  ; literal 0x39362c = 0x4320
0x393602 7c44 add r4, pc 
0x393604 3046 mov r0, r6 
0x393606 e358 ldr r3, [r4, r3] 
0x393608 1c68 ldr r4, [r3] 
0x39360a 4ff5f8ee blx #0xe33fc  ; {"target": "0xe33fc", "symbols": [], "plt_slot": "0xefc950", "relocations": [{"name": "_ZN11IdGenerator3GetEPKc", "type": 22}]}
0x39360e 4246 mov r2, r8 
0x393610 2b46 mov r3, r5 
0x393612 cdf80090 str.w sb, [sp] 
0x393616 0146 mov r1, r0 
0x393618 2046 mov r0, r4 
0x39361a 4df5dcee blx #0xe13d4  ; {"target": "0xe13d4", "symbols": [], "plt_slot": "0xefbf1c", "relocations": [{"name": "_ZN11ViewManager12getModelInfoEiiP9ParamListPKS0_", "type": 22}]}
0x39361e 07f10407 add.w r7, r7, #4 
0x393622 bd46 mov sp, r7 
0x393624 bde8f083 pop.w {r4, r5, r6, r7, r8, sb, pc} 
0x393628 0a7b ldrb r2, [r1, #0xc] 
0x39362a b600 lsls r6, r6, #2 
0x39362c 2043 orrs r0, r4 
0x39362e 0000 movs r0, r0 
```

### _ZN13viewManagerIf19requestModelExecuteEPKcmP9ParamList (0x39366d)
Decoded 68 / 68 bytes.
```text
0x39366c 0e4b ldr r3, [pc, #0x38]  ; literal 0x3936a8 = 0xb67a96
0x39366e 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0x393672 1446 mov r4, r2 
0x393674 0d4a ldr r2, [pc, #0x34]  ; literal 0x3936ac = 0x5c94
0x393676 7b44 add r3, pc 
0x393678 00af add r7, sp, #0 
0x39367a 0546 mov r5, r0 
0x39367c 8946 mov sb, r1 
0x39367e 9b58 ldr r3, [r3, r2] 
0x393680 d3f80080 ldr.w r8, [r3] 
0x393684 4ff5baee blx #0xe33fc  ; {"target": "0xe33fc", "symbols": [], "plt_slot": "0xefc950", "relocations": [{"name": "_ZN11IdGenerator3GetEPKc", "type": 22}]}
0x393688 4946 mov r1, sb 
0x39368a 0646 mov r6, r0 
0x39368c 2846 mov r0, r5 
0x39368e ecf73df8 bl #0x37f70c  ; {"target": "0x37f70c", "symbols": []}
0x393692 3146 mov r1, r6 
0x393694 2346 mov r3, r4 
0x393696 0246 mov r2, r0 
0x393698 4046 mov r0, r8 
0x39369a 4ff5c2ec blx #0xe3020  ; {"target": "0xe3020", "symbols": [], "plt_slot": "0xefc814", "relocations": [{"name": "_ZN22AbstractUtilityManager30createRequestModelExecuteEventEimP9ParamList", "type": 22}]}
0x39369e bde8f047 pop.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0x3936a2 fff7c5bf b.w #0x393630  ; {"target": "0x393630", "symbols": []}
0x3936a6 00bf nop  
0x3936a8 967a ldrb r6, [r2, #0xa] 
0x3936aa b600 lsls r6, r6, #2 
0x3936ac 945c ldrb r4, [r2, r2] 
0x3936ae 0000 movs r0, r0 
```

### _ZN11ViewManager12getModelInfoEiiP9ParamListPKS0_ (0x726389)
Decoded 14 / 14 bytes.
```text
0x726388 80b5 push {r7, lr} 
0x72638a 00af add r7, sp, #0 
0x72638c 8069 ldr r0, [r0, #0x18] 
0x72638e bde88040 pop.w {r7, lr} 
0x726392 03f0fdbc b.w #0x729d90  ; {"target": "0x729d90", "symbols": []}
```

### _ZN22AbstractUtilityManager30createRequestModelExecuteEventEimP9ParamList (0x72dac1)
Decoded 108 / 108 bytes.
```text
0x72dac0 2de9f041 push.w {r4, r5, r6, r7, r8, lr} 
0x72dac4 1020 movs r0, #0x10 
0x72dac6 00af add r7, sp, #0 
0x72dac8 0e46 mov r6, r1 
0x72daca 9046 mov r8, r2 
0x72dacc 1d46 mov r5, r3 
0x72dace b1f5f4e4 blx #0xdf4b8  ; {"target": "0xdf4b8", "symbols": [], "plt_slot": "0xefb540", "relocations": [{"name": "_Znwj", "type": 22}]}
0x72dad2 1549 ldr r1, [pc, #0x54]  ; literal 0x72db28 = 0x11004003
0x72dad4 0222 movs r2, #2 
0x72dad6 0023 movs r3, #0 
0x72dad8 0446 mov r4, r0 
0x72dada b0f5a4e7 blx #0xdea24  ; {"target": "0xdea24", "symbols": [], "plt_slot": "0xefb1f0", "relocations": [{"name": "_ZN5EventC1Emhh", "type": 22}]}
0x72dade 1db1 cbz r5, #0x72dae8 
0x72dae0 2046 mov r0, r4 
0x72dae2 2946 mov r1, r5 
0x72dae4 b3f566e6 blx #0xe17b4  ; {"target": "0xe17b4", "symbols": [], "plt_slot": "0xefc050", "relocations": [{"name": "_ZN5Event12setParamListEP9ParamList", "type": 22}]}
0x72dae8 1020 movs r0, #0x10 
0x72daea b1f5e6e4 blx #0xdf4b8  ; {"target": "0xdf4b8", "symbols": [], "plt_slot": "0xefb540", "relocations": [{"name": "_Znwj", "type": 22}]}
0x72daee 3146 mov r1, r6 
0x72daf0 0546 mov r5, r0 
0x72daf2 baf7e3f0 bl #0x2e7cbc  ; {"target": "0x2e7cbc", "symbols": []}
0x72daf6 2a46 mov r2, r5 
0x72daf8 0721 movs r1, #7 
0x72dafa 2046 mov r0, r4 
0x72dafc b2f534e5 blx #0xe0568  ; {"target": "0xe0568", "symbols": [], "plt_slot": "0xefba98", "relocations": [{"name": "_ZN5Event12addParameterEmP9ParamBase", "type": 22}]}
0x72db00 1020 movs r0, #0x10 
0x72db02 b1f5dae4 blx #0xdf4b8  ; {"target": "0xdf4b8", "symbols": [], "plt_slot": "0xefb540", "relocations": [{"name": "_Znwj", "type": 22}]}
0x72db06 4146 mov r1, r8 
0x72db08 0546 mov r5, r0 
0x72db0a baf7d7f0 bl #0x2e7cbc  ; {"target": "0x2e7cbc", "symbols": []}
0x72db0e 2046 mov r0, r4 
0x72db10 0821 movs r1, #8 
0x72db12 2a46 mov r2, r5 
0x72db14 b2f528e5 blx #0xe0568  ; {"target": "0xe0568", "symbols": [], "plt_slot": "0xefba98", "relocations": [{"name": "_ZN5Event12addParameterEmP9ParamBase", "type": 22}]}
0x72db18 2046 mov r0, r4 
0x72db1a bde8f081 pop.w {r4, r5, r6, r7, r8, pc} 
0x72db1e 2046 mov r0, r4 
0x72db20 b2f568e7 blx #0xe09f4  ; {"target": "0xe09f4", "symbols": [], "plt_slot": "0xefbc08", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0x72db24 b2f5d2e6 blx #0xe08cc  ; {"target": "0xe08cc", "symbols": [], "plt_slot": "0xefbbac", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0x72db28 0340 ands r3, r0 
0x72db2a 0011 asrs r0, r0, #4 
```

## Limits
- Linear symbol-bounded decoding may include literal pools or unreachable instructions.
- Direct targets and PLT relocations are static candidates, not runtime call evidence.
- Only libObj hashes are pre-established; target module hashes are recorded.
- Indirect calls and IPC receiver semantics remain unresolved.
