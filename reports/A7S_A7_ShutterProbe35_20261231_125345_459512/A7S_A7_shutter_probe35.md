# Probe 35 — named shutter function traces

Read-only; both libObj identities verified.

## A7: lib/cmn_view_processDataMgr.so
SHA256: `398ebfcd934358281863e284eb403f35730f96c972bb80db1f76d0a7c7b9f55a`

## A7: lib/libScalarDaemon.so
SHA256: `58f28b1f0012a2b444e1d46a2f697412653e6388c66a17b4f5a9077cd29dd09f`

## A7S: lib/cmn_view_processDataMgr.so
SHA256: `0a748a0ee455068f02c214e18ea66d84aad43387a95d0d914c4367932fd0aed4`

### _ZN44CmnViewProcessDataElementCustomSilentShutterD1Ev (0x6e2d1)
Decoded 36 / 36 bytes.
```text
0x6e2d0 98b5 push {r3, r4, r7, lr} 
0x6e2d2 0446 mov r4, r0 
0x6e2d4 054b ldr r3, [pc, #0x14] 
0x6e2d6 00af add r7, sp, #0 
0x6e2d8 054a ldr r2, [pc, #0x14] 
0x6e2da 7b44 add r3, pc 
0x6e2dc 9b58 ldr r3, [r3, r2] 
0x6e2de 0833 adds r3, #8 
0x6e2e0 0360 str r3, [r0] 
0x6e2e2 fdf7baee blx #0x6c058  ; {"target": "0x6c058", "symbols": [], "plt_slot": "0xc4b64", "relocations": [{"name": "_ZN35CmnViewProcessDataElementCustomBaseD2Ev", "type": 22}]}
0x6e2e6 2046 mov r0, r4 
0x6e2e8 98bd pop {r3, r4, r7, pc} 
0x6e2ea 00bf nop  
0x6e2ec b255 strb r2, [r6, r6] 
0x6e2ee 0500 movs r5, r0 
0x6e2f0 0c15 asrs r4, r1, #0x14 
0x6e2f2 0000 movs r0, r0 
```

### _ZN44CmnViewProcessDataElementCustomSilentShutterD2Ev (0x6e2d1)
Decoded 36 / 36 bytes.
```text
0x6e2d0 98b5 push {r3, r4, r7, lr} 
0x6e2d2 0446 mov r4, r0 
0x6e2d4 054b ldr r3, [pc, #0x14] 
0x6e2d6 00af add r7, sp, #0 
0x6e2d8 054a ldr r2, [pc, #0x14] 
0x6e2da 7b44 add r3, pc 
0x6e2dc 9b58 ldr r3, [r3, r2] 
0x6e2de 0833 adds r3, #8 
0x6e2e0 0360 str r3, [r0] 
0x6e2e2 fdf7baee blx #0x6c058  ; {"target": "0x6c058", "symbols": [], "plt_slot": "0xc4b64", "relocations": [{"name": "_ZN35CmnViewProcessDataElementCustomBaseD2Ev", "type": 22}]}
0x6e2e6 2046 mov r0, r4 
0x6e2e8 98bd pop {r3, r4, r7, pc} 
0x6e2ea 00bf nop  
0x6e2ec b255 strb r2, [r6, r6] 
0x6e2ee 0500 movs r5, r0 
0x6e2f0 0c15 asrs r4, r1, #0x14 
0x6e2f2 0000 movs r0, r0 
```

### _ZN44CmnViewProcessDataElementCustomSilentShutterD0Ev (0x737fd)
Decoded 20 / 20 bytes.
```text
0x737fc 98b5 push {r3, r4, r7, lr} 
0x737fe 0446 mov r4, r0 
0x73800 00af add r7, sp, #0 
0x73802 f6f7c0e8 blx #0x69984  ; {"target": "0x69984", "symbols": [], "plt_slot": "0xc3f48", "relocations": [{"name": "_ZN44CmnViewProcessDataElementCustomSilentShutterD1Ev", "type": 22}]}
0x73806 2046 mov r0, r4 
0x73808 f5f7e8ea blx #0x68ddc  ; {"target": "0x68ddc", "symbols": [], "plt_slot": "0xc3b94", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0x7380c 2046 mov r0, r4 
0x7380e 98bd pop {r3, r4, r7, pc} 
```

### _ZN44CmnViewProcessDataElementCustomSilentShutter11getInstanceEv (0x73811)
Decoded 92 / 92 bytes.
```text
0x73810 f8b5 push {r3, r4, r5, r6, r7, lr} 
0x73812 00af add r7, sp, #0 
0x73814 104c ldr r4, [pc, #0x40] 
0x73816 114b ldr r3, [pc, #0x44] 
0x73818 7c44 add r4, pc 
0x7381a e658 ldr r6, [r4, r3] 
0x7381c 3368 ldr r3, [r6] 
0x7381e 13f0010f tst.w r3, #1 
0x73822 0f4b ldr r3, [pc, #0x3c] 
0x73824 e558 ldr r5, [r4, r3] 
0x73826 10d1 bne #0x7384a 
0x73828 3046 mov r0, r6 
0x7382a f5f7dce9 blx #0x68be4  ; {"target": "0x68be4", "symbols": [], "plt_slot": "0xc3af8", "relocations": [{"name": "__cxa_guard_acquire", "type": 22}]}
0x7382e 60b1 cbz r0, #0x7384a 
0x73830 2846 mov r0, r5 
0x73832 f8f79aea blx #0x6bd68  ; {"target": "0x6bd68", "symbols": [], "plt_slot": "0xc4a80", "relocations": [{"name": "_ZN44CmnViewProcessDataElementCustomSilentShutterC1Ev", "type": 22}]}
0x73836 3046 mov r0, r6 
0x73838 f6f742eb blx #0x69ec0  ; {"target": "0x69ec0", "symbols": [], "plt_slot": "0xc40ec", "relocations": [{"name": "__cxa_guard_release", "type": 22}]}
0x7383c 094b ldr r3, [pc, #0x24] 
0x7383e 2846 mov r0, r5 
0x73840 e158 ldr r1, [r4, r3] 
0x73842 094b ldr r3, [pc, #0x24] 
0x73844 e258 ldr r2, [r4, r3] 
0x73846 f7f760ee blx #0x6b508  ; {"target": "0x6b508", "symbols": [], "plt_slot": "0xc47d8", "relocations": [{"name": "__aeabi_atexit", "type": 22}]}
0x7384a 2846 mov r0, r5 
0x7384c f8bd pop {r3, r4, r5, r6, r7, pc} 
0x7384e 3046 mov r0, r6 
0x73850 f8f744e9 blx #0x6badc  ; {"target": "0x6badc", "symbols": [], "plt_slot": "0xc49b4", "relocations": [{"name": "__cxa_guard_abort", "type": 22}]}
0x73854 f5f7d2ed blx #0x693fc  ; {"target": "0x693fc", "symbols": [], "plt_slot": "0xc3d84", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0x73858 7400 lsls r4, r6, #1 
0x7385a 0500 movs r5, r0 
0x7385c 1417 asrs r4, r2, #0x1c 
0x7385e 0000 movs r0, r0 
0x73860 6815 asrs r0, r5, #0x15 
0x73862 0000 movs r0, r0 
0x73864 b018 adds r0, r6, r2 
0x73866 0000 movs r0, r0 
0x73868 1c1b subs r4, r3, r4 
0x7386a 0000 movs r0, r0 
```

### _ZN44CmnViewProcessDataElementCustomSilentShutter12getProcessIdERi (0x9dd59)
Decoded 24 / 24 bytes.
```text
0x9dd58 8368 ldr r3, [r0, #8] 
0x9dd5a 40f22b12 movw r2, #0x12b 
0x9dd5e 80b5 push {r7, lr} 
0x9dd60 9342 cmp r3, r2 
0x9dd62 00af add r7, sp, #0 
0x9dd64 02d0 beq #0x9dd6c 
0x9dd66 0b60 str r3, [r1] 
0x9dd68 0120 movs r0, #1 
0x9dd6a 80bd pop {r7, pc} 
0x9dd6c 0020 movs r0, #0 
0x9dd6e 80bd pop {r7, pc} 
```

### _ZN44CmnViewProcessDataElementCustomSilentShutter11isGrayedOutEv (0x9dd71)
Decoded 54 / 54 bytes.
```text
0x9dd70 90b5 push {r4, r7, lr} 
0x9dd72 83b0 sub sp, #0xc 
0x9dd74 0446 mov r4, r0 
0x9dd76 00af add r7, sp, #0 
0x9dd78 381d adds r0, r7, #4 
0x9dd7a cbf706ea blx #0x69188  ; {"target": "0x69188", "symbols": [], "plt_slot": "0xc3cbc", "relocations": [{"name": "_ZN18WrapperSettingUtilC1Ev", "type": 22}]}
0x9dd7e 381d adds r0, r7, #4 
0x9dd80 6168 ldr r1, [r4, #4] 
0x9dd82 40f24742 movw r2, #0x447 
0x9dd86 cdf7c4ec blx #0x6b710  ; {"target": "0x6b710", "symbols": [], "plt_slot": "0xc4880", "relocations": [{"name": "_ZN18WrapperSettingUtil7isInhOnEP15ViewBaseProductj", "type": 22}]}
0x9dd8a 0446 mov r4, r0 
0x9dd8c 381d adds r0, r7, #4 
0x9dd8e ccf7aeea blx #0x6a2ec  ; {"target": "0x6a2ec", "symbols": [], "plt_slot": "0xc4238", "relocations": [{"name": "_ZN18WrapperSettingUtilD1Ev", "type": 22}]}
0x9dd92 2046 mov r0, r4 
0x9dd94 07f10c07 add.w r7, r7, #0xc 
0x9dd98 bd46 mov sp, r7 
0x9dd9a 90bd pop {r4, r7, pc} 
0x9dd9c 381d adds r0, r7, #4 
0x9dd9e ccf7a6ea blx #0x6a2ec  ; {"target": "0x6a2ec", "symbols": [], "plt_slot": "0xc4238", "relocations": [{"name": "_ZN18WrapperSettingUtilD1Ev", "type": 22}]}
0x9dda2 cbf72ceb blx #0x693fc  ; {"target": "0x693fc", "symbols": [], "plt_slot": "0xc3d84", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
```

### _ZN44CmnViewProcessDataElementCustomSilentShutter8getValueERi (0x9dda9)
Decoded 108 / 108 bytes.
```text
0x9dda8 90b5 push {r4, r7, lr} 
0x9ddaa 83b0 sub sp, #0xc 
0x9ddac 00af add r7, sp, #0 
0x9ddae 3846 mov r0, r7 
0x9ddb0 0c46 mov r4, r1 
0x9ddb2 cbf7cee9 blx #0x69150  ; {"target": "0x69150", "symbols": [], "plt_slot": "0xc3cac", "relocations": [{"name": "_ZN9ParamListC1Ev", "type": 22}]}
0x9ddb6 1648 ldr r0, [pc, #0x58] 
0x9ddb8 6c21 movs r1, #0x6c 
0x9ddba 3a46 mov r2, r7 
0x9ddbc 7844 add r0, pc 
0x9ddbe 0023 movs r3, #0 
0x9ddc0 cdf75ce8 blx #0x6ae7c  ; {"target": "0x6ae7c", "symbols": [], "plt_slot": "0xc45d0", "relocations": [{"name": "_ZN21CmnViewModelIfWrapper12getModelInfoEPKciP9ParamListPKS2_", "type": 22}]}
0x9ddc4 98b1 cbz r0, #0x9ddee 
0x9ddc6 3846 mov r0, r7 
0x9ddc8 40f29321 movw r1, #0x293 
0x9ddcc cbf7b8ee blx #0x69b40  ; {"target": "0x69b40", "symbols": [], "plt_slot": "0xc3fd4", "relocations": [{"name": "_ZN9PrmNumber3GETEPK9ParamListm", "type": 22}]}
0x9ddd0 0346 mov r3, r0 
0x9ddd2 70b1 cbz r0, #0x9ddf2 
0x9ddd4 cdf756ea blx #0x6b284  ; {"target": "0x6b284", "symbols": [], "plt_slot": "0xc4710", "relocations": [{"name": "_ZNK9PrmNumber9getNumberEv", "type": 22}]}
0x9ddd8 0128 cmp r0, #1 
0x9ddda 01d1 bne #0x9dde0 
0x9dddc 2060 str r0, [r4] 
0x9ddde 06e0 b #0x9ddee 
0x9dde0 0228 cmp r0, #2 
0x9dde2 4ff00003 mov.w r3, #0 
0x9dde6 04d1 bne #0x9ddf2 
0x9dde8 2360 str r3, [r4] 
0x9ddea 0124 movs r4, #1 
0x9ddec 02e0 b #0x9ddf4 
0x9ddee 0446 mov r4, r0 
0x9ddf0 00e0 b #0x9ddf4 
0x9ddf2 1c46 mov r4, r3 
0x9ddf4 3846 mov r0, r7 
0x9ddf6 cdf702e9 blx #0x6affc  ; {"target": "0x6affc", "symbols": [], "plt_slot": "0xc4648", "relocations": [{"name": "_ZN9ParamListD1Ev", "type": 22}]}
0x9ddfa 2046 mov r0, r4 
0x9ddfc 07f10c07 add.w r7, r7, #0xc 
0x9de00 bd46 mov sp, r7 
0x9de02 90bd pop {r4, r7, pc} 
0x9de04 3846 mov r0, r7 
0x9de06 cdf7fae8 blx #0x6affc  ; {"target": "0x6affc", "symbols": [], "plt_slot": "0xc4648", "relocations": [{"name": "_ZN9ParamListD1Ev", "type": 22}]}
0x9de0a cbf7f8ea blx #0x693fc  ; {"target": "0x693fc", "symbols": [], "plt_slot": "0xc3d84", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0x9de0e 00bf nop  
0x9de10 b65c ldrb r6, [r6, r2] 
0x9de12 0000 movs r0, r0 
```

### _ZN44CmnViewProcessDataElementCustomSilentShutterC1Ev (0x9de15)
Decoded 36 / 36 bytes.
```text
0x9de14 b0b5 push {r4, r5, r7, lr} 
0x9de16 00af add r7, sp, #0 
0x9de18 054c ldr r4, [pc, #0x14] 
0x9de1a 0546 mov r5, r0 
0x9de1c cbf752ec blx #0x696c4  ; {"target": "0x696c4", "symbols": [], "plt_slot": "0xc3e68", "relocations": [{"name": "_ZN35CmnViewProcessDataElementCustomBaseC2Ev", "type": 22}]}
0x9de20 044b ldr r3, [pc, #0x10] 
0x9de22 7c44 add r4, pc 
0x9de24 2846 mov r0, r5 
0x9de26 e358 ldr r3, [r4, r3] 
0x9de28 0833 adds r3, #8 
0x9de2a 2b60 str r3, [r5] 
0x9de2c b0bd pop {r4, r5, r7, pc} 
0x9de2e 00bf nop  
0x9de30 6a5a ldrh r2, [r5, r1] 
0x9de32 0200 movs r2, r0 
0x9de34 0c15 asrs r4, r1, #0x14 
0x9de36 0000 movs r0, r0 
```

### _ZN44CmnViewProcessDataElementCustomSilentShutterC2Ev (0x9de15)
Decoded 36 / 36 bytes.
```text
0x9de14 b0b5 push {r4, r5, r7, lr} 
0x9de16 00af add r7, sp, #0 
0x9de18 054c ldr r4, [pc, #0x14] 
0x9de1a 0546 mov r5, r0 
0x9de1c cbf752ec blx #0x696c4  ; {"target": "0x696c4", "symbols": [], "plt_slot": "0xc3e68", "relocations": [{"name": "_ZN35CmnViewProcessDataElementCustomBaseC2Ev", "type": 22}]}
0x9de20 044b ldr r3, [pc, #0x10] 
0x9de22 7c44 add r4, pc 
0x9de24 2846 mov r0, r5 
0x9de26 e358 ldr r3, [r4, r3] 
0x9de28 0833 adds r3, #8 
0x9de2a 2b60 str r3, [r5] 
0x9de2c b0bd pop {r4, r5, r7, pc} 
0x9de2e 00bf nop  
0x9de30 6a5a ldrh r2, [r5, r1] 
0x9de32 0200 movs r2, r0 
0x9de34 0c15 asrs r4, r1, #0x14 
0x9de36 0000 movs r0, r0 
```

### _ZN44CmnViewProcessDataElementCustomSilentShutter26convertValueIdToModelValueEiRa (0x9de39)
Decoded 30 / 30 bytes.
```text
0x9de38 80b5 push {r7, lr} 
0x9de3a 00af add r7, sp, #0 
0x9de3c 11b1 cbz r1, #0x9de44 
0x9de3e 0129 cmp r1, #1 
0x9de40 07d1 bne #0x9de52 
0x9de42 03e0 b #0x9de4c 
0x9de44 0223 movs r3, #2 
0x9de46 0120 movs r0, #1 
0x9de48 1370 strb r3, [r2] 
0x9de4a 80bd pop {r7, pc} 
0x9de4c 1170 strb r1, [r2] 
0x9de4e 0846 mov r0, r1 
0x9de50 80bd pop {r7, pc} 
0x9de52 0020 movs r0, #0 
0x9de54 80bd pop {r7, pc} 
```

### _ZN44CmnViewProcessDataElementCustomSilentShutter21setValueToModelCustomEa (0x9de59)
Decoded 76 / 76 bytes.
```text
0x9de58 b0b5 push {r4, r5, r7, lr} 
0x9de5a 1020 movs r0, #0x10 
0x9de5c 00af add r7, sp, #0 
0x9de5e 0c46 mov r4, r1 
0x9de60 ccf790ed blx #0x6a984  ; {"target": "0x6a984", "symbols": [], "plt_slot": "0xc4444", "relocations": [{"name": "_Znwj", "type": 22}]}
0x9de64 2146 mov r1, r4 
0x9de66 0546 mov r5, r0 
0x9de68 cdf724ed blx #0x6b8b4  ; {"target": "0x6b8b4", "symbols": [], "plt_slot": "0xc4904", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0x9de6c 0820 movs r0, #8 
0x9de6e ccf78aed blx #0x6a984  ; {"target": "0x6a984", "symbols": [], "plt_slot": "0xc4444", "relocations": [{"name": "_Znwj", "type": 22}]}
0x9de72 0446 mov r4, r0 
0x9de74 cbf76ce9 blx #0x69150  ; {"target": "0x69150", "symbols": [], "plt_slot": "0xc3cac", "relocations": [{"name": "_ZN9ParamListC1Ev", "type": 22}]}
0x9de78 2046 mov r0, r4 
0x9de7a 2a46 mov r2, r5 
0x9de7c 40f29121 movw r1, #0x291 
0x9de80 ccf76aee blx #0x6ab58  ; {"target": "0x6ab58", "symbols": [], "plt_slot": "0xc44d4", "relocations": [{"name": "_ZN9ParamList3addEmP9ParamBase", "type": 22}]}
0x9de84 0648 ldr r0, [pc, #0x18] 
0x9de86 5b21 movs r1, #0x5b 
0x9de88 2246 mov r2, r4 
0x9de8a 7844 add r0, pc 
0x9de8c ccf7aaef blx #0x6ade4  ; {"target": "0x6ade4", "symbols": [], "plt_slot": "0xc45a0", "relocations": [{"name": "_ZN21CmnViewModelIfWrapper19requestModelExecuteEPKcmP9ParamList", "type": 22}]}
0x9de90 0120 movs r0, #1 
0x9de92 b0bd pop {r4, r5, r7, pc} 
0x9de94 2046 mov r0, r4 
0x9de96 caf7a2ef blx #0x68ddc  ; {"target": "0x68ddc", "symbols": [], "plt_slot": "0xc3b94", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0x9de9a cbf7b0ea blx #0x693fc  ; {"target": "0x693fc", "symbols": [], "plt_slot": "0xc3d84", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0x9de9e 00bf nop  
0x9dea0 e85b ldrh r0, [r5, r7] 
0x9dea2 0000 movs r0, r0 
```

### _ZN44CmnViewProcessDataElementCustomSilentShutter22setValueToBackupCustomEa (0x9dea5)
Decoded 68 / 68 bytes.
```text
0x9dea4 90b5 push {r4, r7, lr} 
0x9dea6 85b0 sub sp, #0x14 
0x9dea8 00af add r7, sp, #0 
0x9deaa 07f10c00 add.w r0, r7, #0xc 
0x9deae f971 strb r1, [r7, #7] 
0x9deb0 cbf76ae9 blx #0x69188  ; {"target": "0x69188", "symbols": [], "plt_slot": "0xc3cbc", "relocations": [{"name": "_ZN18WrapperSettingUtilC1Ev", "type": 22}]}
0x9deb4 0b48 ldr r0, [pc, #0x2c] 
0x9deb6 f91d adds r1, r7, #7 
0x9deb8 cdf75eeb blx #0x6b578  ; {"target": "0x6b578", "symbols": [], "plt_slot": "0xc47fc", "relocations": [{"name": "_ZN13BackupManager10Bkup_WriteEiPKv", "type": 22}]}
0x9debc 0446 mov r4, r0 
0x9debe 07f10c00 add.w r0, r7, #0xc 
0x9dec2 ccf714ea blx #0x6a2ec  ; {"target": "0x6a2ec", "symbols": [], "plt_slot": "0xc4238", "relocations": [{"name": "_ZN18WrapperSettingUtilD1Ev", "type": 22}]}
0x9dec6 d4f10100 rsbs.w r0, r4, #1 
0x9deca 38bf it lo 
0x9decc 0020 movlo r0, #0 
0x9dece 07f11407 add.w r7, r7, #0x14 
0x9ded2 bd46 mov sp, r7 
0x9ded4 90bd pop {r4, r7, pc} 
0x9ded6 07f10c00 add.w r0, r7, #0xc 
0x9deda ccf708ea blx #0x6a2ec  ; {"target": "0x6a2ec", "symbols": [], "plt_slot": "0xc4238", "relocations": [{"name": "_ZN18WrapperSettingUtilD1Ev", "type": 22}]}
0x9dede cbf78eea blx #0x693fc  ; {"target": "0x693fc", "symbols": [], "plt_slot": "0xc3d84", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0x9dee2 00bf nop  
0x9dee4 2c0b lsrs r4, r5, #0xc 
0x9dee6 0701 lsls r7, r0, #4 
```

### _ZN44CmnViewProcessDataElementCustomSilentShutter8setValueEi (0x9dee9)
Decoded 46 / 46 bytes.
```text
0x9dee8 90b5 push {r4, r7, lr} 
0x9deea 83b0 sub sp, #0xc 
0x9deec 00af add r7, sp, #0 
0x9deee fa1d adds r2, r7, #7 
0x9def0 0446 mov r4, r0 
0x9def2 cdf708ec blx #0x6b704  ; {"target": "0x6b704", "symbols": [], "plt_slot": "0xc487c", "relocations": [{"name": "_ZN44CmnViewProcessDataElementCustomSilentShutter26convertValueIdToModelValueEiRa", "type": 22}]}
0x9def6 50b1 cbz r0, #0x9df0e 
0x9def8 2046 mov r0, r4 
0x9defa 97f90710 ldrsb.w r1, [r7, #7] 
0x9defe cbf7e6ec blx #0x698cc  ; {"target": "0x698cc", "symbols": [], "plt_slot": "0xc3f0c", "relocations": [{"name": "_ZN44CmnViewProcessDataElementCustomSilentShutter21setValueToModelCustomEa", "type": 22}]}
0x9df02 20b1 cbz r0, #0x9df0e 
0x9df04 2046 mov r0, r4 
0x9df06 97f90710 ldrsb.w r1, [r7, #7] 
0x9df0a cdf7b2eb blx #0x6b670  ; {"target": "0x6b670", "symbols": [], "plt_slot": "0xc484c", "relocations": [{"name": "_ZN44CmnViewProcessDataElementCustomSilentShutter22setValueToBackupCustomEa", "type": 22}]}
0x9df0e 07f10c07 add.w r7, r7, #0xc 
0x9df12 bd46 mov sp, r7 
0x9df14 90bd pop {r4, r7, pc} 
```

## A7S: lib/libScalarDaemon.so
SHA256: `9ec2744f6d502ac19e523b97acf94d85433964eb406b015376e29d8f598b9392`

### _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter20setSilentShutterModeEi (0xf74b5)
Decoded 70 / 70 bytes.
```text
0xf74b4 2de9f041 push.w {r4, r5, r6, r7, r8, lr} 
0xf74b8 0546 mov r5, r0 
0xf74ba 00af add r7, sp, #0 
0xf74bc 1020 movs r0, #0x10 
0xf74be e7f718e9 blx #0xde6f0  ; {"target": "0xde6f0", "symbols": [], "plt_slot": "0x1886c4", "relocations": [{"name": "_Znwj", "type": 22}]}
0xf74c2 0446 mov r4, r0 
0xf74c4 e9f712ef blx #0xe12ec  ; {"target": "0xe12ec", "symbols": [], "plt_slot": "0x189508", "relocations": [{"name": "_ZN12SCALARDAEMON12SysParamListC1Ev", "type": 22}]}
0xf74c8 1020 movs r0, #0x10 
0xf74ca e7f712e9 blx #0xde6f0  ; {"target": "0xde6f0", "symbols": [], "plt_slot": "0x1886c4", "relocations": [{"name": "_Znwj", "type": 22}]}
0xf74ce 2946 mov r1, r5 
0xf74d0 0646 mov r6, r0 
0xf74d2 eff720eb blx #0xe6b14  ; {"target": "0xe6b14", "symbols": [], "plt_slot": "0x18b184", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0xf74d6 2046 mov r0, r4 
0xf74d8 3246 mov r2, r6 
0xf74da 40f29121 movw r1, #0x291 
0xf74de f0f7fee8 blx #0xe76dc  ; {"target": "0xe76dc", "symbols": [], "plt_slot": "0x18b554", "relocations": [{"name": "_ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase", "type": 22}]}
0xf74e2 0320 movs r0, #3 
0xf74e4 5b21 movs r1, #0x5b 
0xf74e6 2246 mov r2, r4 
0xf74e8 bde8f041 pop.w {r4, r5, r6, r7, r8, lr} 
0xf74ec ecf7b0b9 b.w #0xe3850 
0xf74f0 2046 mov r0, r4 
0xf74f2 ebf73cef blx #0xe336c  ; {"target": "0xe336c", "symbols": [], "plt_slot": "0x189f78", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xf74f6 ecf706ee blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
```

### _ZN12SCALARDAEMON35CameraEventSilentShutterModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (0x1019b9)
Decoded 126 / 126 bytes.
```text
0x1019b8 f0b5 push {r4, r5, r6, r7, lr} 
0x1019ba 83b0 sub sp, #0xc 
0x1019bc 0646 mov r6, r0 
0x1019be 0846 mov r0, r1 
0x1019c0 00af add r7, sp, #0 
0x1019c2 0d46 mov r5, r1 
0x1019c4 e1f7b6ee blx #0xe3734  ; {"target": "0xe3734", "symbols": [], "plt_slot": "0x18a0b8", "relocations": [{"name": "_ZNSt4listIP13SDComMsgParamSaIS1_EE5clearEv", "type": 22}]}
0x1019c8 56b3 cbz r6, #0x101a20 
0x1019ca 3046 mov r0, r6 
0x1019cc 0024 movs r4, #0 
0x1019ce 7c60 str r4, [r7, #4] 
0x1019d0 ddf7a8ea blx #0xdef24  ; {"target": "0xdef24", "symbols": [], "plt_slot": "0x188970", "relocations": [{"name": "_ZNK12SCALARDAEMON14ParameterEntry14getParameterIdEv", "type": 22}]}
0x1019d4 41f26543 movw r3, #0x1465 
0x1019d8 9842 cmp r0, r3 
0x1019da 22d1 bne #0x101a22 
0x1019dc 3046 mov r0, r6 
0x1019de def7dced blx #0xe0598  ; {"target": "0xe0598", "symbols": [], "plt_slot": "0x1890b8", "relocations": [{"name": "_ZNK12SCALARDAEMON14ParameterEntry3getEv", "type": 22}]}
0x1019e2 40f28d11 movw r1, #0x18d 
0x1019e6 0246 mov r2, r0 
0x1019e8 381d adds r0, r7, #4 
0x1019ea e6f726ea blx #0xe7e38  ; {"target": "0xe7e38", "symbols": [], "plt_slot": "0x18b7b8", "relocations": [{"name": "_ZN12SCALARDAEMON35CommandProcessorCameraGetParameters18getSDComParamValueERiN15ScalarDaemonMsg29MSG_PARAM_ID_CAMERA_PARAMETEREi", "type": 22}]}
0x1019ee 0646 mov r6, r0 
0x1019f0 b8b9 cbnz r0, #0x101a22 
0x1019f2 1020 movs r0, #0x10 
0x1019f4 dcf77cee blx #0xde6f0  ; {"target": "0xde6f0", "symbols": [], "plt_slot": "0x1886c4", "relocations": [{"name": "_Znwj", "type": 22}]}
0x1019f8 40f28d11 movw r1, #0x18d 
0x1019fc 3246 mov r2, r6 
0x1019fe 0446 mov r4, r0 
0x101a00 e4f77cea blx #0xe5efc  ; {"target": "0xe5efc", "symbols": [], "plt_slot": "0x18ad94", "relocations": [{"name": "_ZN16SDComMsgIntParamC1Eti", "type": 22}]}
0x101a04 2046 mov r0, r4 
0x101a06 7968 ldr r1, [r7, #4] 
0x101a08 e2f7eaee blx #0xe47e0  ; {"target": "0xe47e0", "symbols": [], "plt_slot": "0x18a61c", "relocations": [{"name": "_ZN16SDComMsgIntParam7setDataEi", "type": 22}]}
0x101a0c 07f10801 add.w r1, r7, #8 
0x101a10 2846 mov r0, r5 
0x101a12 41f8084d str r4, [r1, #-0x8]! 
0x101a16 3946 mov r1, r7 
0x101a18 e6f75ced blx #0xe84d4  ; {"target": "0xe84d4", "symbols": [], "plt_slot": "0x18b9d8", "relocations": [{"name": "_ZNSt4listIP13SDComMsgParamSaIS1_EE9push_backERKS1_", "type": 22}]}
0x101a1c 0124 movs r4, #1 
0x101a1e 00e0 b #0x101a22 
0x101a20 3446 mov r4, r6 
0x101a22 2046 mov r0, r4 
0x101a24 07f10c07 add.w r7, r7, #0xc 
0x101a28 bd46 mov sp, r7 
0x101a2a f0bd pop {r4, r5, r6, r7, pc} 
0x101a2c 2046 mov r0, r4 
0x101a2e e1f79eec blx #0xe336c  ; {"target": "0xe336c", "symbols": [], "plt_slot": "0x189f78", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0x101a32 e2f768eb blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
```

## Limits
- Linear symbol-bounded decoding may include literal pools or unreachable instructions.
- Direct targets and PLT relocations are static candidates, not runtime call evidence.
- Only libObj hashes are pre-established; target module hashes are recorded.
- Indirect calls and IPC receiver semantics remain unresolved.
