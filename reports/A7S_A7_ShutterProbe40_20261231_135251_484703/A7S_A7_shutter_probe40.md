# Probe 40 — indirect event resolver relocation and initialization candidates

Read-only; both libObj identities verified. Probe 39 identified an indirect resolver. This probe resolves its GOT cell and inventories related registration and initialization functions. Branch targets are static candidates, not necessarily calls.

## A7: lib/libScalarDaemon.so
SHA256: `58f28b1f0012a2b444e1d46a2f697412653e6388c66a17b4f5a9077cd29dd09f`

### Resolver GOT evidence
```json
{
  "got": "0x1c8244",
  "raw": "00000000",
  "relocations": [
    {
      "name": "_ZN12SCALARDAEMON10SDEventMap16s_getEventIdFuncE",
      "type": 21
    }
  ],
  "symbols": [
    {
      "name": "_ZN12SCALARDAEMON10SDEventMap16s_getEventIdFuncE",
      "value": "0x1d2fe8",
      "size": 4,
      "section": "22"
    }
  ],
  "related_relocations": [
    {
      "offset": "0x1c8244",
      "type": 21
    }
  ]
}
```

### _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv (0xd3755)
Decoded 8 / 8 bytes.
```text
0xd3754 80b5 push {r7, lr} 
0xd3756 00af add r7, sp, #0 
0xd3758 0068 ldr r0, [r0] 
0xd375a 80bd pop {r7, pc} 
```

### _ZN12SCALARDAEMON10SDEventMap23setGetSystemEventIdFuncEPFmPKcmE (0xd6661)
Decoded 52 / 52 bytes.
```text
0xd6660 b0b5 push {r4, r5, r7, lr} 
0xd6662 82b0 sub sp, #8 
0xd6664 084b ldr r3, [pc, #0x20]  ; literal 0xd6688 = 0x6520f
0xd6666 0d46 mov r5, r1 
0xd6668 0091 str r1, [sp] 
0xd666a 7b44 add r3, pc 
0xd666c 02af add r7, sp, #8 
0xd666e 074c ldr r4, [pc, #0x1c]  ; literal 0xd668c = 0xee13a
0xd6670 4ff4aa70 mov.w r0, #0x154 
0xd6674 0021 movs r1, #0 
0xd6676 0422 movs r2, #4 
0xd6678 fff794ff bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd667c 044b ldr r3, [pc, #0x10]  ; literal 0xd6690 = 0x3a88
0xd667e 7c44 add r4, pc 
0xd6680 e358 ldr r3, [r4, r3] 
0xd6682 1d60 str r5, [r3] 
0xd6684 bd46 mov sp, r7 
0xd6686 b0bd pop {r4, r5, r7, pc} 
0xd6688 0f52 strh r7, [r1, r0] 
0xd668a 0600 movs r6, r0 
0xd668c 3ae1 b #0xd6904  ; {"target": "0xd6904", "symbols": []}
0xd668e 0e00 movs r6, r1 
0xd6690 883a subs r2, #0x88 
0xd6692 0000 movs r0, r0 
```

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

### _ZN12SCALARDAEMON10SDEventMap4lockEv (0xd66e1)
Decoded 14 / 14 bytes.
```text
0xd66e0 80b5 push {r7, lr} 
0xd66e2 3030 adds r0, #0x30 
0xd66e4 00af add r7, sp, #0 
0xd66e6 bde88040 pop.w {r7, lr} 
0xd66ea f3f7a9b8 b.w #0xc9840  ; {"target": "0xc9840", "symbols": [], "plt_slot": "0x1c48a8", "relocations": [{"name": "pthread_mutex_lock", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMap6unlockEv (0xd66ef)
Decoded 14 / 14 bytes.
```text
0xd66ee 80b5 push {r7, lr} 
0xd66f0 3030 adds r0, #0x30 
0xd66f2 00af add r7, sp, #0 
0xd66f4 bde88040 pop.w {r7, lr} 
0xd66f8 fcf7aabb b.w #0xd2e50  ; {"target": "0xd2e50", "symbols": [], "plt_slot": "0x1c7944", "relocations": [{"name": "pthread_mutex_unlock", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMapC1Ev (0xd6ad1)
Decoded 50 / 50 bytes.
```text
0xd6ad0 b0b5 push {r4, r5, r7, lr} 
0xd6ad2 0446 mov r4, r0 
0xd6ad4 00af add r7, sp, #0 
0xd6ad6 04f14805 add.w r5, r4, #0x48 
0xd6ada f6f71eee blx #0xcd718  ; {"target": "0xcd718", "symbols": [], "plt_slot": "0x1c5d04", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEEC1Ev", "type": 22}]}
0xd6ade 04f11800 add.w r0, r4, #0x18 
0xd6ae2 faf76aef blx #0xd19b8  ; {"target": "0xd19b8", "symbols": [], "plt_slot": "0x1c729c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEEC1Ev", "type": 22}]}
0xd6ae6 2846 mov r0, r5 
0xd6ae8 f3f730ef blx #0xca94c  ; {"target": "0xca94c", "symbols": [], "plt_slot": "0x1c4e30", "relocations": [{"name": "pthread_mutexattr_init", "type": 22}]}
0xd6aec 0121 movs r1, #1 
0xd6aee 2846 mov r0, r5 
0xd6af0 fbf7a4e8 blx #0xd1c3c  ; {"target": "0xd1c3c", "symbols": [], "plt_slot": "0x1c736c", "relocations": [{"name": "pthread_mutexattr_settype", "type": 22}]}
0xd6af4 04f13000 add.w r0, r4, #0x30 
0xd6af8 2946 mov r1, r5 
0xd6afa f2f732ef blx #0xc9960  ; {"target": "0xc9960", "symbols": [], "plt_slot": "0x1c4904", "relocations": [{"name": "pthread_mutex_init", "type": 22}]}
0xd6afe 2046 mov r0, r4 
0xd6b00 b0bd pop {r4, r5, r7, pc} 
```

### _ZN12SCALARDAEMON10SDEventMapC2Ev (0xd6ad1)
Decoded 50 / 50 bytes.
```text
0xd6ad0 b0b5 push {r4, r5, r7, lr} 
0xd6ad2 0446 mov r4, r0 
0xd6ad4 00af add r7, sp, #0 
0xd6ad6 04f14805 add.w r5, r4, #0x48 
0xd6ada f6f71eee blx #0xcd718  ; {"target": "0xcd718", "symbols": [], "plt_slot": "0x1c5d04", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEEC1Ev", "type": 22}]}
0xd6ade 04f11800 add.w r0, r4, #0x18 
0xd6ae2 faf76aef blx #0xd19b8  ; {"target": "0xd19b8", "symbols": [], "plt_slot": "0x1c729c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEEC1Ev", "type": 22}]}
0xd6ae6 2846 mov r0, r5 
0xd6ae8 f3f730ef blx #0xca94c  ; {"target": "0xca94c", "symbols": [], "plt_slot": "0x1c4e30", "relocations": [{"name": "pthread_mutexattr_init", "type": 22}]}
0xd6aec 0121 movs r1, #1 
0xd6aee 2846 mov r0, r5 
0xd6af0 fbf7a4e8 blx #0xd1c3c  ; {"target": "0xd1c3c", "symbols": [], "plt_slot": "0x1c736c", "relocations": [{"name": "pthread_mutexattr_settype", "type": 22}]}
0xd6af4 04f13000 add.w r0, r4, #0x30 
0xd6af8 2946 mov r1, r5 
0xd6afa f2f732ef blx #0xc9960  ; {"target": "0xc9960", "symbols": [], "plt_slot": "0x1c4904", "relocations": [{"name": "pthread_mutex_init", "type": 22}]}
0xd6afe 2046 mov r0, r4 
0xd6b00 b0bd pop {r4, r5, r7, pc} 
```

### _ZN12SCALARDAEMON10SDEventMap10getSDEventEmjRNS_11SD_EVENT_IDE (0xd6c31)
Decoded 196 / 196 bytes.
```text
0xd6c30 2de9f043 push.w {r4, r5, r6, r7, r8, sb, lr} 
0xd6c34 8bb0 sub sp, #0x2c 
0xd6c36 0e46 mov r6, r1 
0xd6c38 04af add r7, sp, #0x10 
0xd6c3a 1546 mov r5, r2 
0xd6c3c 9846 mov r8, r3 
0xd6c3e 0446 mov r4, r0 
0xd6c40 f8f716eb blx #0xcf270  ; {"target": "0xcf270", "symbols": [], "plt_slot": "0x1c65dc", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xd6c44 2a46 mov r2, r5 
0xd6c46 3846 mov r0, r7 
0xd6c48 3146 mov r1, r6 
0xd6c4a f8f710ee blx #0xcf86c  ; {"target": "0xcf86c", "symbols": [], "plt_slot": "0x1c67cc", "relocations": [{"name": "_ZSt9make_pairImjESt4pairIT_T0_ES1_S2_", "type": 22}]}
0xd6c4e 3946 mov r1, r7 
0xd6c50 2046 mov r0, r4 
0xd6c52 f9f754ee blx #0xd08fc  ; {"target": "0xd08fc", "symbols": [], "plt_slot": "0x1c6d2c", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEE4findERS6_", "type": 22}]}
0xd6c56 07f11001 add.w r1, r7, #0x10 
0xd6c5a 3861 str r0, [r7, #0x10] 
0xd6c5c 07f11400 add.w r0, r7, #0x14 
0xd6c60 f4f720ef blx #0xcbaa4  ; {"target": "0xcbaa4", "symbols": [], "plt_slot": "0x1c53d4", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKS0_ImjEN12SCALARDAEMON11SD_EVENT_IDEEEC1ERKSt17_Rb_tree_iteratorIS5_E", "type": 22}]}
0xd6c64 2046 mov r0, r4 
0xd6c66 fbf764ef blx #0xd2b30  ; {"target": "0xd2b30", "symbols": [], "plt_slot": "0x1c7848", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEE3endEv", "type": 22}]}
0xd6c6a 07f10c01 add.w r1, r7, #0xc 
0xd6c6e f860 str r0, [r7, #0xc] 
0xd6c70 07f10800 add.w r0, r7, #8 
0xd6c74 f4f716ef blx #0xcbaa4  ; {"target": "0xcbaa4", "symbols": [], "plt_slot": "0x1c53d4", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKS0_ImjEN12SCALARDAEMON11SD_EVENT_IDEEEC1ERKSt17_Rb_tree_iteratorIS5_E", "type": 22}]}
0xd6c78 07f11400 add.w r0, r7, #0x14 
0xd6c7c 07f10801 add.w r1, r7, #8 
0xd6c80 f6f74eea blx #0xcd120  ; {"target": "0xcd120", "symbols": [], "plt_slot": "0x1c5b14", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKS0_ImjEN12SCALARDAEMON11SD_EVENT_IDEEEeqERKS6_", "type": 22}]}
0xd6c84 8146 mov sb, r0 
0xd6c86 88b1 cbz r0, #0xd6cac 
0xd6c88 4ff0ff33 mov.w r3, #-1 
0xd6c8c c8f80030 str.w r3, [r8] 
0xd6c90 164b ldr r3, [pc, #0x58]  ; literal 0xd6cec = 0x64c6c
0xd6c92 4ff4aa70 mov.w r0, #0x154 
0xd6c96 0021 movs r1, #0 
0xd6c98 0422 movs r2, #4 
0xd6c9a 7b44 add r3, pc 
0xd6c9c 0096 str r6, [sp] 
0xd6c9e 0195 str r5, [sp, #4] 
0xd6ca0 fff780fc bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd6ca4 2046 mov r0, r4 
0xd6ca6 fbf7a4ef blx #0xd2bf0  ; {"target": "0xd2bf0", "symbols": [], "plt_slot": "0x1c7884", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xd6caa 18e0 b #0xd6cde  ; {"target": "0xd6cde", "symbols": []}
0xd6cac 07f11400 add.w r0, r7, #0x14 
0xd6cb0 f7f726eb blx #0xce300  ; {"target": "0xce300", "symbols": [], "plt_slot": "0x1c60dc", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKS0_ImjEN12SCALARDAEMON11SD_EVENT_IDEEEptEv", "type": 22}]}
0xd6cb4 8368 ldr r3, [r0, #8] 
0xd6cb6 2046 mov r0, r4 
0xd6cb8 c8f80030 str.w r3, [r8] 
0xd6cbc fbf798ef blx #0xd2bf0  ; {"target": "0xd2bf0", "symbols": [], "plt_slot": "0x1c7884", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xd6cc0 d8f80000 ldr.w r0, [r8] 
0xd6cc4 f8f7acef blx #0xcfc20  ; {"target": "0xcfc20", "symbols": [], "plt_slot": "0x1c6900", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE", "type": 22}]}
0xd6cc8 094b ldr r3, [pc, #0x24]  ; literal 0xd6cf0 = 0x64c72
0xd6cca 4946 mov r1, sb 
0xd6ccc 0422 movs r2, #4 
0xd6cce 7b44 add r3, pc 
0xd6cd0 0096 str r6, [sp] 
0xd6cd2 0195 str r5, [sp, #4] 
0xd6cd4 0290 str r0, [sp, #8] 
0xd6cd6 4ff4aa70 mov.w r0, #0x154 
0xd6cda fff763fc bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd6cde 0020 movs r0, #0 
0xd6ce0 07f11c07 add.w r7, r7, #0x1c 
0xd6ce4 bd46 mov sp, r7 
0xd6ce6 bde8f083 pop.w {r4, r5, r6, r7, r8, sb, pc} 
0xd6cea 00bf nop  
0xd6cec 6c4c ldr r4, [pc, #0x1b0]  ; literal 0xd6ea0 = 0x46204602
0xd6cee 0600 movs r6, r0 
0xd6cf0 724c ldr r4, [pc, #0x1c8]  ; literal 0xd6ebc = 0xaf00b580
0xd6cf2 0600 movs r6, r0 
```

### _ZN12SCALARDAEMON10SDEventMap10getSDEventEmRNS_11SD_EVENT_IDE (0xd6cf5)
Decoded 18 / 18 bytes.
```text
0xd6cf4 80b5 push {r7, lr} 
0xd6cf6 1346 mov r3, r2 
0xd6cf8 00af add r7, sp, #0 
0xd6cfa 4ff0ff32 mov.w r2, #-1 
0xd6cfe bde88040 pop.w {r7, lr} 
0xd6d02 faf7f3ba b.w #0xd12ec  ; {"target": "0xd12ec", "symbols": [], "plt_slot": "0x1c7068", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap10getSDEventEmjRNS_11SD_EVENT_IDE", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMap22getSDEventObserverListENS_11SD_EVENT_IDE (0xd6ec9)
Decoded 128 / 128 bytes.
```text
0xd6ec8 b0b5 push {r4, r5, r7, lr} 
0xd6eca 88b0 sub sp, #0x20 
0xd6ecc 02af add r7, sp, #8 
0xd6ece 0546 mov r5, r0 
0xd6ed0 07f11804 add.w r4, r7, #0x18 
0xd6ed4 1835 adds r5, #0x18 
0xd6ed6 44f8141d str r1, [r4, #-0x14]! 
0xd6eda f8f7cae9 blx #0xcf270  ; {"target": "0xcf270", "symbols": [], "plt_slot": "0x1c65dc", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xd6ede 2146 mov r1, r4 
0xd6ee0 2846 mov r0, r5 
0xd6ee2 faf71eee blx #0xd1b20  ; {"target": "0xd1b20", "symbols": [], "plt_slot": "0x1c7310", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE4findERSA_", "type": 22}]}
0xd6ee6 07f11001 add.w r1, r7, #0x10 
0xd6eea 3861 str r0, [r7, #0x10] 
0xd6eec 07f11400 add.w r0, r7, #0x14 
0xd6ef0 f8f77eed blx #0xcf9f0  ; {"target": "0xcf9f0", "symbols": [], "plt_slot": "0x1c684c", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEC1ERKSt17_Rb_tree_iteratorIS9_E", "type": 22}]}
0xd6ef4 2846 mov r0, r5 
0xd6ef6 f7f776ea blx #0xce3e4  ; {"target": "0xce3e4", "symbols": [], "plt_slot": "0x1c6128", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE3endEv", "type": 22}]}
0xd6efa 07f10c01 add.w r1, r7, #0xc 
0xd6efe f860 str r0, [r7, #0xc] 
0xd6f00 07f10800 add.w r0, r7, #8 
0xd6f04 f8f774ed blx #0xcf9f0  ; {"target": "0xcf9f0", "symbols": [], "plt_slot": "0x1c684c", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEC1ERKSt17_Rb_tree_iteratorIS9_E", "type": 22}]}
0xd6f08 07f11400 add.w r0, r7, #0x14 
0xd6f0c 07f10801 add.w r1, r7, #8 
0xd6f10 f9f7b6e8 blx #0xd0080  ; {"target": "0xd0080", "symbols": [], "plt_slot": "0x1c6a6c", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEeqERKSA_", "type": 22}]}
0xd6f14 68b1 cbz r0, #0xd6f32 
0xd6f16 7868 ldr r0, [r7, #4] 
0xd6f18 f8f782ee blx #0xcfc20  ; {"target": "0xcfc20", "symbols": [], "plt_slot": "0x1c6900", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_11SD_EVENT_IDE", "type": 22}]}
0xd6f1c 094b ldr r3, [pc, #0x24]  ; literal 0xd6f44 = 0x64a55
0xd6f1e 0021 movs r1, #0 
0xd6f20 0422 movs r2, #4 
0xd6f22 7b44 add r3, pc 
0xd6f24 0090 str r0, [sp] 
0xd6f26 4ff4aa70 mov.w r0, #0x154 
0xd6f2a fff73bfb bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd6f2e 0020 movs r0, #0 
0xd6f30 04e0 b #0xd6f3c  ; {"target": "0xd6f3c", "symbols": []}
0xd6f32 07f11400 add.w r0, r7, #0x14 
0xd6f36 f5f798e8 blx #0xcc068  ; {"target": "0xcc068", "symbols": [], "plt_slot": "0x1c55b0", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEptEv", "type": 22}]}
0xd6f3a 0430 adds r0, #4 
0xd6f3c 07f11807 add.w r7, r7, #0x18 
0xd6f40 bd46 mov sp, r7 
0xd6f42 b0bd pop {r4, r5, r7, pc} 
0xd6f44 554a ldr r2, [pc, #0x154]  ; literal 0xd709c = 0x46204606
0xd6f46 0600 movs r6, r0 
```

### _ZN12SCALARDAEMON10SDEventMap5clearEv (0xd70c1)
Decoded 56 / 56 bytes.
```text
0xd70c0 0c4b ldr r3, [pc, #0x30]  ; literal 0xd70f4 = 0x64903
0xd70c2 0021 movs r1, #0 
0xd70c4 b0b5 push {r4, r5, r7, lr} 
0xd70c6 0422 movs r2, #4 
0xd70c8 0446 mov r4, r0 
0xd70ca 00af add r7, sp, #0 
0xd70cc 7b44 add r3, pc 
0xd70ce 4ff4aa70 mov.w r0, #0x154 
0xd70d2 fff767fa bl #0xd65a4  ; {"target": "0xd65a4", "symbols": []}
0xd70d6 2046 mov r0, r4 
0xd70d8 f8f7cae8 blx #0xcf270  ; {"target": "0xcf270", "symbols": [], "plt_slot": "0x1c65dc", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xd70dc 2046 mov r0, r4 
0xd70de f3f7a4ea blx #0xca628  ; {"target": "0xca628", "symbols": [], "plt_slot": "0x1c4d30", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEE5clearEv", "type": 22}]}
0xd70e2 04f11800 add.w r0, r4, #0x18 
0xd70e6 f9f75eed blx #0xd0ba4  ; {"target": "0xd0ba4", "symbols": [], "plt_slot": "0x1c6e0c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE5clearEv", "type": 22}]}
0xd70ea 2046 mov r0, r4 
0xd70ec bde8b040 pop.w {r4, r5, r7, lr} 
0xd70f0 fbf77cbd b.w #0xd2bec  ; {"target": "0xd2bec", "symbols": [], "plt_slot": "0x1c7884", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xd70f4 0349 ldr r1, [pc, #0xc]  ; literal 0xd7104 = 0xf7f94620
0xd70f6 0600 movs r6, r0 
```

### _ZN12SCALARDAEMON10SDEventMapD1Ev (0xd711d)
Decoded 40 / 40 bytes.
```text
0xd711c 98b5 push {r3, r4, r7, lr} 
0xd711e 0446 mov r4, r0 
0xd7120 00af add r7, sp, #0 
0xd7122 00f13000 add.w r0, r0, #0x30 
0xd7126 f7f736eb blx #0xce794  ; {"target": "0xce794", "symbols": [], "plt_slot": "0x1c6258", "relocations": [{"name": "pthread_mutex_destroy", "type": 22}]}
0xd712a 04f14800 add.w r0, r4, #0x48 
0xd712e f3f7fcec blx #0xcab28  ; {"target": "0xcab28", "symbols": [], "plt_slot": "0x1c4ecc", "relocations": [{"name": "pthread_mutexattr_destroy", "type": 22}]}
0xd7132 04f11800 add.w r0, r4, #0x18 
0xd7136 fbf74eee blx #0xd2dd4  ; {"target": "0xd2dd4", "symbols": [], "plt_slot": "0x1c791c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEED1Ev", "type": 22}]}
0xd713a 2046 mov r0, r4 
0xd713c f7f778ef blx #0xcf030  ; {"target": "0xcf030", "symbols": [], "plt_slot": "0x1c6520", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEED1Ev", "type": 22}]}
0xd7140 2046 mov r0, r4 
0xd7142 98bd pop {r3, r4, r7, pc} 
```

### _ZN12SCALARDAEMON10SDEventMapD2Ev (0xd711d)
Decoded 40 / 40 bytes.
```text
0xd711c 98b5 push {r3, r4, r7, lr} 
0xd711e 0446 mov r4, r0 
0xd7120 00af add r7, sp, #0 
0xd7122 00f13000 add.w r0, r0, #0x30 
0xd7126 f7f736eb blx #0xce794  ; {"target": "0xce794", "symbols": [], "plt_slot": "0x1c6258", "relocations": [{"name": "pthread_mutex_destroy", "type": 22}]}
0xd712a 04f14800 add.w r0, r4, #0x48 
0xd712e f3f7fcec blx #0xcab28  ; {"target": "0xcab28", "symbols": [], "plt_slot": "0x1c4ecc", "relocations": [{"name": "pthread_mutexattr_destroy", "type": 22}]}
0xd7132 04f11800 add.w r0, r4, #0x18 
0xd7136 fbf74eee blx #0xd2dd4  ; {"target": "0xd2dd4", "symbols": [], "plt_slot": "0x1c791c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEED1Ev", "type": 22}]}
0xd713a 2046 mov r0, r4 
0xd713c f7f778ef blx #0xcf030  ; {"target": "0xcf030", "symbols": [], "plt_slot": "0x1c6520", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEED1Ev", "type": 22}]}
0xd7140 2046 mov r0, r4 
0xd7142 98bd pop {r3, r4, r7, pc} 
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

### _ZNK12SCALARDAEMON27CameraSettingParameterEntry12getModelNameEv (0xdd8cb)
Decoded 8 / 8 bytes.
```text
0xdd8ca 80b5 push {r7, lr} 
0xdd8cc 00af add r7, sp, #0 
0xdd8ce 406f ldr r0, [r0, #0x74] 
0xdd8d0 80bd pop {r7, pc} 
```

### _ZNK12SCALARDAEMON12ScalarDaemon19getSystemModelGroupEv (0xe1b5f)
Decoded 8 / 8 bytes.
```text
0xe1b5e 80b5 push {r7, lr} 
0xe1b60 00af add r7, sp, #0 
0xe1b62 8068 ldr r0, [r0, #8] 
0xe1b64 80bd pop {r7, pc} 
```

### _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE (0xe6031)
Decoded 12 / 12 bytes.
```text
0xe6030 80b5 push {r7, lr} 
0xe6032 00af add r7, sp, #0 
0xe6034 bde88040 pop.w {r7, lr} 
0xe6038 eaf75ebb b.w #0xd06f8  ; {"target": "0xd06f8", "symbols": [], "plt_slot": "0x1c6c84", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE", "type": 22}]}
```

### _ZN12SCALARDAEMON16SystemModelGroup11getTreeNameENS_14SYS_MODEL_TREEE (0xe9ec1)
Decoded 160 / 160 bytes.
```text
0xe9ec0 80b5 push {r7, lr} 
0xe9ec2 82b0 sub sp, #8 
0xe9ec4 02af add r7, sp, #8 
0xe9ec6 0928 cmp r0, #9 
0xe9ec8 21d8 bhi #0xe9f0e 
0xe9eca dfe800f0 tbb [pc, r0] 
0xe9ece 052c cmp r4, #5 
0xe9ed0 080b lsrs r0, r1, #0xc 
0xe9ed2 0e11 asrs r6, r1, #4 
0xe9ed4 1417 asrs r4, r2, #0x1c 
0xe9ed6 1a1d adds r2, r3, #4 
0xe9ed8 1548 ldr r0, [pc, #0x54]  ; literal 0xe9f30 = 0x6ed57
0xe9eda 7844 add r0, pc 
0xe9edc 25e0 b #0xe9f2a  ; {"target": "0xe9f2a", "symbols": []}
0xe9ede 1548 ldr r0, [pc, #0x54]  ; literal 0xe9f34 = 0x6ed70
0xe9ee0 7844 add r0, pc 
0xe9ee2 22e0 b #0xe9f2a  ; {"target": "0xe9f2a", "symbols": []}
0xe9ee4 1448 ldr r0, [pc, #0x50]  ; literal 0xe9f38 = 0x6ed80
0xe9ee6 7844 add r0, pc 
0xe9ee8 1fe0 b #0xe9f2a  ; {"target": "0xe9f2a", "symbols": []}
0xe9eea 1448 ldr r0, [pc, #0x50]  ; literal 0xe9f3c = 0x6ed96
0xe9eec 7844 add r0, pc 
0xe9eee 1ce0 b #0xe9f2a  ; {"target": "0xe9f2a", "symbols": []}
0xe9ef0 1348 ldr r0, [pc, #0x4c]  ; literal 0xe9f40 = 0x6ed9f
0xe9ef2 7844 add r0, pc 
0xe9ef4 19e0 b #0xe9f2a  ; {"target": "0xe9f2a", "symbols": []}
0xe9ef6 1348 ldr r0, [pc, #0x4c]  ; literal 0xe9f44 = 0x6edb3
0xe9ef8 7844 add r0, pc 
0xe9efa 16e0 b #0xe9f2a  ; {"target": "0xe9f2a", "symbols": []}
0xe9efc 1248 ldr r0, [pc, #0x48]  ; literal 0xe9f48 = 0x6edc6
0xe9efe 7844 add r0, pc 
0xe9f00 13e0 b #0xe9f2a  ; {"target": "0xe9f2a", "symbols": []}
0xe9f02 1248 ldr r0, [pc, #0x48]  ; literal 0xe9f4c = 0x6edd0
0xe9f04 7844 add r0, pc 
0xe9f06 10e0 b #0xe9f2a  ; {"target": "0xe9f2a", "symbols": []}
0xe9f08 1148 ldr r0, [pc, #0x44]  ; literal 0xe9f50 = 0x6ede4
0xe9f0a 7844 add r0, pc 
0xe9f0c 0de0 b #0xe9f2a  ; {"target": "0xe9f2a", "symbols": []}
0xe9f0e 114b ldr r3, [pc, #0x44]  ; literal 0xe9f54 = 0x6edea
0xe9f10 0021 movs r1, #0 
0xe9f12 0090 str r0, [sp] 
0xe9f14 0122 movs r2, #1 
0xe9f16 4ff4aa70 mov.w r0, #0x154 
0xe9f1a 7b44 add r3, pc 
0xe9f1c fff772ff bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xe9f20 0d48 ldr r0, [pc, #0x34]  ; literal 0xe9f58 = 0xa2c8b
0xe9f22 7844 add r0, pc 
0xe9f24 01e0 b #0xe9f2a  ; {"target": "0xe9f2a", "symbols": []}
0xe9f26 0d48 ldr r0, [pc, #0x34]  ; literal 0xe9f5c = 0x6ed15
0xe9f28 7844 add r0, pc 
0xe9f2a bd46 mov sp, r7 
0xe9f2c 80bd pop {r7, pc} 
0xe9f2e 00bf nop  
0xe9f30 57ed0600 ldcl p0, c0, [r7, #-0x18] 
0xe9f34 70ed0600 ldcl p0, c0, [r0, #-0x18]! 
0xe9f38 80ed0600 stc p0, c0, [r0, #0x18] 
0xe9f3c 96ed0600 ldc p0, c0, [r6, #0x18] 
0xe9f40 9fed0600 ldc p0, c0, [pc, #0x18] 
0xe9f44 b3ed0600 ldc p0, c0, [r3, #0x18]! 
0xe9f48 c6ed0600 stcl p0, c0, [r6, #0x18] 
0xe9f4c d0ed0600 ldcl p0, c0, [r0, #0x18] 
0xe9f50 e4ed0600 stcl p0, c0, [r4, #0x18]! 
0xe9f54 eaed0600 stcl p0, c0, [sl, #0x18]! 
0xe9f58 8b2c cmp r4, #0x8b 
0xe9f5a 0a00 movs r2, r1 
0xe9f5c 15ed0600 ldc p0, c0, [r5, #-0x18] 
```

### _ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE (0xe9f61)
Decoded 324 / 324 bytes.
```text
0xe9f60 80b5 push {r7, lr} 
0xe9f62 82b0 sub sp, #8 
0xe9f64 02af add r7, sp, #8 
0xe9f66 1828 cmp r0, #0x18 
0xe9f68 56d8 bhi #0xea018 
0xe9f6a dfe800f0 tbb [pc, r0] 
0xe9f6e 0d61 str r5, [r1, #0x10] 
0xe9f70 1013 asrs r0, r2, #0xc 
0xe9f72 1619 adds r6, r2, r4 
0xe9f74 1c25 movs r5, #0x1c 
0xe9f76 1f22 movs r2, #0x1f 
0xe9f78 282b cmp r3, #0x28 
0xe9f7a 2e31 adds r1, #0x2e 
0xe9f7c 3437 adds r7, #0x34 
0xe9f7e 3a3d subs r5, #0x3a 
0xe9f80 4043 muls r0, r0, r0 
0xe9f82 4649 ldr r1, [pc, #0x118]  ; literal 0xea09c = 0xa2b81
0xe9f84 4c4f ldr r7, [pc, #0x130]  ; literal 0xea0b8 = 0x2001bf18
0xe9f86 5200 lsls r2, r2, #1 
0xe9f88 2b48 ldr r0, [pc, #0xac]  ; literal 0xea038 = 0x6edbb
0xe9f8a 7844 add r0, pc 
0xe9f8c 52e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9f8e 2b48 ldr r0, [pc, #0xac]  ; literal 0xea03c = 0x6edcf
0xe9f90 7844 add r0, pc 
0xe9f92 4fe0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9f94 2a48 ldr r0, [pc, #0xa8]  ; literal 0xea040 = 0x6eddd
0xe9f96 7844 add r0, pc 
0xe9f98 4ce0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9f9a 2a48 ldr r0, [pc, #0xa8]  ; literal 0xea044 = 0x6edee
0xe9f9c 7844 add r0, pc 
0xe9f9e 49e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fa0 2948 ldr r0, [pc, #0xa4]  ; literal 0xea048 = 0x6ee05
0xe9fa2 7844 add r0, pc 
0xe9fa4 46e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fa6 2948 ldr r0, [pc, #0xa4]  ; literal 0xea04c = 0x6ee0f
0xe9fa8 7844 add r0, pc 
0xe9faa 43e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fac 2848 ldr r0, [pc, #0xa0]  ; literal 0xea050 = 0x6ee14
0xe9fae 7844 add r0, pc 
0xe9fb0 40e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fb2 2848 ldr r0, [pc, #0xa0]  ; literal 0xea054 = 0x6ee18
0xe9fb4 7844 add r0, pc 
0xe9fb6 3de0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fb8 2748 ldr r0, [pc, #0x9c]  ; literal 0xea058 = 0x6ee1c
0xe9fba 7844 add r0, pc 
0xe9fbc 3ae0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fbe 2748 ldr r0, [pc, #0x9c]  ; literal 0xea05c = 0x6ee25
0xe9fc0 7844 add r0, pc 
0xe9fc2 37e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fc4 2648 ldr r0, [pc, #0x98]  ; literal 0xea060 = 0x6ee2b
0xe9fc6 7844 add r0, pc 
0xe9fc8 34e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fca 2648 ldr r0, [pc, #0x98]  ; literal 0xea064 = 0x6ee35
0xe9fcc 7844 add r0, pc 
0xe9fce 31e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fd0 2548 ldr r0, [pc, #0x94]  ; literal 0xea068 = 0x6ee3d
0xe9fd2 7844 add r0, pc 
0xe9fd4 2ee0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fd6 2548 ldr r0, [pc, #0x94]  ; literal 0xea06c = 0x6ee47
0xe9fd8 7844 add r0, pc 
0xe9fda 2be0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fdc 2448 ldr r0, [pc, #0x90]  ; literal 0xea070 = 0x6ee53
0xe9fde 7844 add r0, pc 
0xe9fe0 28e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fe2 2448 ldr r0, [pc, #0x90]  ; literal 0xea074 = 0x6ee59
0xe9fe4 7844 add r0, pc 
0xe9fe6 25e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fe8 2348 ldr r0, [pc, #0x8c]  ; literal 0xea078 = 0x6ee65
0xe9fea 7844 add r0, pc 
0xe9fec 22e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9fee 2348 ldr r0, [pc, #0x8c]  ; literal 0xea07c = 0x6ee71
0xe9ff0 7844 add r0, pc 
0xe9ff2 1fe0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9ff4 2248 ldr r0, [pc, #0x88]  ; literal 0xea080 = 0x6ee76
0xe9ff6 7844 add r0, pc 
0xe9ff8 1ce0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xe9ffa 2248 ldr r0, [pc, #0x88]  ; literal 0xea084 = 0x6ee8a
0xe9ffc 7844 add r0, pc 
0xe9ffe 19e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xea000 2148 ldr r0, [pc, #0x84]  ; literal 0xea088 = 0x6ee95
0xea002 7844 add r0, pc 
0xea004 16e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xea006 2148 ldr r0, [pc, #0x84]  ; literal 0xea08c = 0x6eeaa
0xea008 7844 add r0, pc 
0xea00a 13e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xea00c 2048 ldr r0, [pc, #0x80]  ; literal 0xea090 = 0x6eebb
0xea00e 7844 add r0, pc 
0xea010 10e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xea012 2048 ldr r0, [pc, #0x80]  ; literal 0xea094 = 0x6eec1
0xea014 7844 add r0, pc 
0xea016 0de0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xea018 1f4b ldr r3, [pc, #0x7c]  ; literal 0xea098 = 0x6eebb
0xea01a 0021 movs r1, #0 
0xea01c 0090 str r0, [sp] 
0xea01e 0122 movs r2, #1 
0xea020 4ff4aa70 mov.w r0, #0x154 
0xea024 7b44 add r3, pc 
0xea026 fff7edfe bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xea02a 1c48 ldr r0, [pc, #0x70]  ; literal 0xea09c = 0xa2b81
0xea02c 7844 add r0, pc 
0xea02e 01e0 b #0xea034  ; {"target": "0xea034", "symbols": []}
0xea030 1b48 ldr r0, [pc, #0x6c]  ; literal 0xea0a0 = 0x6ed20
0xea032 7844 add r0, pc 
0xea034 bd46 mov sp, r7 
0xea036 80bd pop {r7, pc} 
0xea038 bbed0600 ldc p0, c0, [fp, #0x18]! 
0xea03c cfed0600 stcl p0, c0, [pc, #0x18] 
0xea040 dded0600 ldcl p0, c0, [sp, #0x18] 
0xea044 eeed0600 stcl p0, c0, [lr, #0x18]! 
0xea048 05ee0600 cdp p0, #0, c0, c5, c6, #0 
0xea04c 0fee0600 cdp p0, #0, c0, c15, c6, #0 
0xea050 14ee0600 cdp p0, #1, c0, c4, c6, #0 
0xea054 18ee0600 cdp p0, #1, c0, c8, c6, #0 
0xea058 1cee0600 cdp p0, #1, c0, c12, c6, #0 
0xea05c 25ee0600 cdp p0, #2, c0, c5, c6, #0 
0xea060 2bee0600 cdp p0, #2, c0, c11, c6, #0 
0xea064 35ee0600 cdp p0, #3, c0, c5, c6, #0 
0xea068 3dee0600 cdp p0, #3, c0, c13, c6, #0 
0xea06c 47ee0600 cdp p0, #4, c0, c7, c6, #0 
0xea070 53ee0600 cdp p0, #5, c0, c3, c6, #0 
0xea074 59ee0600 cdp p0, #5, c0, c9, c6, #0 
0xea078 65ee0600 cdp p0, #6, c0, c5, c6, #0 
0xea07c 71ee0600 cdp p0, #7, c0, c1, c6, #0 
0xea080 76ee0600 cdp p0, #7, c0, c6, c6, #0 
0xea084 8aee0600 cdp p0, #8, c0, c10, c6, #0 
0xea088 95ee0600 cdp p0, #9, c0, c5, c6, #0 
0xea08c aaee0600 cdp p0, #0xa, c0, c10, c6, #0 
0xea090 bbee0600 cdp p0, #0xb, c0, c11, c6, #0 
0xea094 c1ee0600 cdp p0, #0xc, c0, c1, c6, #0 
0xea098 bbee0600 cdp p0, #0xb, c0, c11, c6, #0 
0xea09c 812b cmp r3, #0x81 
0xea09e 0a00 movs r2, r1 
0xea0a0 20ed0600 stc p0, c0, [r0, #-0x18]! 
```

### _ZN12SCALARDAEMON16SystemModelGroup10invalidateEv (0xea1d9)
Decoded 92 / 92 bytes.
```text
0xea1d8 154b ldr r3, [pc, #0x54]  ; literal 0xea230 = 0x6ed3c
0xea1da 0021 movs r1, #0 
0xea1dc 90b5 push {r4, r7, lr} 
0xea1de 83b0 sub sp, #0xc 
0xea1e0 0422 movs r2, #4 
0xea1e2 7b44 add r3, pc 
0xea1e4 0446 mov r4, r0 
0xea1e6 00af add r7, sp, #0 
0xea1e8 4ff4aa70 mov.w r0, #0x154 
0xea1ec fff70afe bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xea1f0 381d adds r0, r7, #4 
0xea1f2 e4f780ea blx #0xce6f4  ; {"target": "0xce6f4", "symbols": [], "plt_slot": "0x1c6224", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xea1f6 2046 mov r0, r4 
0xea1f8 e3f71ae8 blx #0xcd230  ; {"target": "0xcd230", "symbols": [], "plt_slot": "0x1c5b6c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xea1fc 7860 str r0, [r7, #4] 
0xea1fe 08e0 b #0xea212  ; {"target": "0xea212", "symbols": []}
0xea200 381d adds r0, r7, #4 
0xea202 e2f794ed blx #0xccd2c  ; {"target": "0xccd2c", "symbols": [], "plt_slot": "0x1c59d0", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xea206 4068 ldr r0, [r0, #4] 
0xea208 e2f792e9 blx #0xcc530  ; {"target": "0xcc530", "symbols": [], "plt_slot": "0x1c573c", "relocations": [{"name": "_ZN12SCALARDAEMON11SystemModel10invalidateEv", "type": 22}]}
0xea20c 381d adds r0, r7, #4 
0xea20e e8f7f4ed blx #0xd2df8  ; {"target": "0xd2df8", "symbols": [], "plt_slot": "0x1c7928", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv", "type": 22}]}
0xea212 2046 mov r0, r4 
0xea214 e1f79eea blx #0xcb754  ; {"target": "0xcb754", "symbols": [], "plt_slot": "0x1c52c0", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xea218 3946 mov r1, r7 
0xea21a 3860 str r0, [r7] 
0xea21c 381d adds r0, r7, #4 
0xea21e e7f734ef blx #0xd2088  ; {"target": "0xd2088", "symbols": [], "plt_slot": "0x1c74d4", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xea222 0028 cmp r0, #0 
0xea224 ecd1 bne #0xea200 
0xea226 07f10c07 add.w r7, r7, #0xc 
0xea22a bd46 mov sp, r7 
0xea22c 90bd pop {r4, r7, pc} 
0xea22e 00bf nop  
0xea230 3ced0600 ldc p0, c0, [ip, #-0x18]! 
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

### _ZNK12SCALARDAEMON16SystemModelGroup14getSystemModelENS_9SYS_MODELE (0xea581)
Decoded 100 / 104 bytes.
```text
0xea580 90b5 push {r4, r7, lr} 
0xea582 87b0 sub sp, #0x1c 
0xea584 02af add r7, sp, #8 
0xea586 0446 mov r4, r0 
0xea588 07f10c00 add.w r0, r7, #0xc 
0xea58c 7960 str r1, [r7, #4] 
0xea58e e0f7f4ef blx #0xcb578  ; {"target": "0xcb578", "symbols": [], "plt_slot": "0x1c5228", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xea592 391d adds r1, r7, #4 
0xea594 2046 mov r0, r4 
0xea596 e0f7eced blx #0xcb170  ; {"target": "0xcb170", "symbols": [], "plt_slot": "0x1c50d4", "relocations": [{"name": "_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE4findERS7_", "type": 22}]}
0xea59a f860 str r0, [r7, #0xc] 
0xea59c 2046 mov r0, r4 
0xea59e e8f708ee blx #0xd31b0  ; {"target": "0xd31b0", "symbols": [], "plt_slot": "0x1c7a58", "relocations": [{"name": "_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xea5a2 07f11001 add.w r1, r7, #0x10 
0xea5a6 41f8080d str r0, [r1, #-0x8]! 
0xea5aa 07f10c00 add.w r0, r7, #0xc 
0xea5ae e3f766e9 blx #0xcd87c  ; {"target": "0xcd87c", "symbols": [], "plt_slot": "0x1c5d78", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEeqERKS7_", "type": 22}]}
0xea5b2 68b1 cbz r0, #0xea5d0 
0xea5b4 7868 ldr r0, [r7, #4] 
0xea5b6 e1f77ee8 blx #0xcb6b4  ; {"target": "0xcb6b4", "symbols": [], "plt_slot": "0x1c528c", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_9SYS_MODELE", "type": 22}]}
0xea5ba 0a4b ldr r3, [pc, #0x28]  ; literal 0xea5e4 = 0x6eafd
0xea5bc 0021 movs r1, #0 
0xea5be 0122 movs r2, #1 
0xea5c0 7b44 add r3, pc 
0xea5c2 0090 str r0, [sp] 
0xea5c4 4ff4aa70 mov.w r0, #0x154 
0xea5c8 fff71cfc bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xea5cc 0020 movs r0, #0 
0xea5ce 04e0 b #0xea5da  ; {"target": "0xea5da", "symbols": []}
0xea5d0 07f10c00 add.w r0, r7, #0xc 
0xea5d4 e0f77ee9 blx #0xca8d4  ; {"target": "0xca8d4", "symbols": [], "plt_slot": "0x1c4e08", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xea5d8 4068 ldr r0, [r0, #4] 
0xea5da 07f11407 add.w r7, r7, #0x14 
0xea5de bd46 mov sp, r7 
0xea5e0 90bd pop {r4, r7, pc} 
0xea5e2 00bf nop  
```

### _ZNK12SCALARDAEMON16SystemModelGroup15showModelStatesENS_9SYS_MODELE (0xea5e9)
Decoded 152 / 168 bytes.
```text
0xea5e8 b0b5 push {r4, r5, r7, lr} 
0xea5ea 82b0 sub sp, #8 
0xea5ec 0446 mov r4, r0 
0xea5ee 00af add r7, sp, #0 
0xea5f0 0a20 movs r0, #0xa 
0xea5f2 0d46 mov r5, r1 
0xea5f4 e2f78ce9 blx #0xcc910  ; {"target": "0xcc910", "symbols": [], "plt_slot": "0x1c587c", "relocations": [{"name": "putchar", "type": 22}]}
0xea5f8 2048 ldr r0, [pc, #0x80]  ; literal 0xea67c = 0x6eb04
0xea5fa 7844 add r0, pc 
0xea5fc e1f71eec blx #0xcbe3c  ; {"target": "0xcbe3c", "symbols": [], "plt_slot": "0x1c54f8", "relocations": [{"name": "puts", "type": 22}]}
0xea600 b5f1ff3f cmp.w r5, #-1 
0xea604 0bd0 beq #0xea61e 
0xea606 2046 mov r0, r4 
0xea608 2946 mov r1, r5 
0xea60a e1f752ed blx #0xcc0b0  ; {"target": "0xcc0b0", "symbols": [], "plt_slot": "0x1c55c8", "relocations": [{"name": "_ZNK12SCALARDAEMON16SystemModelGroup14getSystemModelENS_9SYS_MODELE", "type": 22}]}
0xea60e 08b1 cbz r0, #0xea614 
0xea610 e6f7bce8 blx #0xd078c  ; {"target": "0xd078c", "symbols": [], "plt_slot": "0x1c6cb4", "relocations": [{"name": "_ZNK12SCALARDAEMON11SystemModel9showStateEv", "type": 22}]}
0xea614 1a48 ldr r0, [pc, #0x68]  ; literal 0xea680 = 0x6eb27
0xea616 7844 add r0, pc 
0xea618 e1f710ec blx #0xcbe3c  ; {"target": "0xcbe3c", "symbols": [], "plt_slot": "0x1c54f8", "relocations": [{"name": "puts", "type": 22}]}
0xea61c 2ae0 b #0xea674  ; {"target": "0xea674", "symbols": []}
0xea61e 2046 mov r0, r4 
0xea620 e7f7d8eb blx #0xd1dd4  ; {"target": "0xd1dd4", "symbols": [], "plt_slot": "0x1c73f0", "relocations": [{"name": "_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE4sizeEv", "type": 22}]}
0xea624 0146 mov r1, r0 
0xea626 1748 ldr r0, [pc, #0x5c]  ; literal 0xea684 = 0x6eb54
0xea628 7844 add r0, pc 
0xea62a e1f75ee9 blx #0xcb8e8  ; {"target": "0xcb8e8", "symbols": [], "plt_slot": "0x1c5344", "relocations": [{"name": "printf", "type": 22}]}
0xea62e 1648 ldr r0, [pc, #0x58]  ; literal 0xea688 = 0x6eb0d
0xea630 7844 add r0, pc 
0xea632 e1f704ec blx #0xcbe3c  ; {"target": "0xcbe3c", "symbols": [], "plt_slot": "0x1c54f8", "relocations": [{"name": "puts", "type": 22}]}
0xea636 381d adds r0, r7, #4 
0xea638 e0f79eef blx #0xcb578  ; {"target": "0xcb578", "symbols": [], "plt_slot": "0x1c5228", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xea63c 2046 mov r0, r4 
0xea63e e5f7c2ea blx #0xcfbc4  ; {"target": "0xcfbc4", "symbols": [], "plt_slot": "0x1c68e4", "relocations": [{"name": "_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xea642 7860 str r0, [r7, #4] 
0xea644 0ce0 b #0xea660  ; {"target": "0xea660", "symbols": []}
0xea646 381d adds r0, r7, #4 
0xea648 e0f744e9 blx #0xca8d4  ; {"target": "0xca8d4", "symbols": [], "plt_slot": "0x1c4e08", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xea64c 4068 ldr r0, [r0, #4] 
0xea64e e6f79ee8 blx #0xd078c  ; {"target": "0xd078c", "symbols": [], "plt_slot": "0x1c6cb4", "relocations": [{"name": "_ZNK12SCALARDAEMON11SystemModel9showStateEv", "type": 22}]}
0xea652 0e48 ldr r0, [pc, #0x38]  ; literal 0xea68c = 0x6eae9
0xea654 7844 add r0, pc 
0xea656 e1f7f2eb blx #0xcbe3c  ; {"target": "0xcbe3c", "symbols": [], "plt_slot": "0x1c54f8", "relocations": [{"name": "puts", "type": 22}]}
0xea65a 381d adds r0, r7, #4 
0xea65c e8f7e2ec blx #0xd3024  ; {"target": "0xd3024", "symbols": [], "plt_slot": "0x1c79d8", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv", "type": 22}]}
0xea660 2046 mov r0, r4 
0xea662 e8f7a6ed blx #0xd31b0  ; {"target": "0xd31b0", "symbols": [], "plt_slot": "0x1c7a58", "relocations": [{"name": "_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xea666 3946 mov r1, r7 
0xea668 3860 str r0, [r7] 
0xea66a 381d adds r0, r7, #4 
0xea66c e5f776e8 blx #0xcf75c  ; {"target": "0xcf75c", "symbols": [], "plt_slot": "0x1c6774", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xea670 0028 cmp r0, #0 
0xea672 e8d1 bne #0xea646 
0xea674 07f10807 add.w r7, r7, #8 
0xea678 bd46 mov sp, r7 
0xea67a b0bd pop {r4, r5, r7, pc} 
0xea67c 04eb0600 add.w r0, r4, r6 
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

### _ZN12SCALARDAEMON16SystemModelGroupD1Ev (0xea751)
Decoded 132 / 132 bytes.
```text
0xea750 90b5 push {r4, r7, lr} 
0xea752 85b0 sub sp, #0x14 
0xea754 00af add r7, sp, #0 
0xea756 0446 mov r4, r0 
0xea758 07f10c00 add.w r0, r7, #0xc 
0xea75c e3f7caef blx #0xce6f4  ; {"target": "0xce6f4", "symbols": [], "plt_slot": "0x1c6224", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xea760 12e0 b #0xea788  ; {"target": "0xea788", "symbols": []}
0xea762 2046 mov r0, r4 
0xea764 e2f764ed blx #0xcd230  ; {"target": "0xcd230", "symbols": [], "plt_slot": "0x1c5b6c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xea768 07f11003 add.w r3, r7, #0x10 
0xea76c 43f8040d str r0, [r3, #-0x4]! 
0xea770 1846 mov r0, r3 
0xea772 e2f7dcea blx #0xccd2c  ; {"target": "0xccd2c", "symbols": [], "plt_slot": "0x1c59d0", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xea776 4068 ldr r0, [r0, #4] 
0xea778 10b1 cbz r0, #0xea780 
0xea77a 0368 ldr r3, [r0] 
0xea77c 5b68 ldr r3, [r3, #4] 
0xea77e 9847 blx r3  ; {}
0xea780 2046 mov r0, r4 
0xea782 f968 ldr r1, [r7, #0xc] 
0xea784 e4f782eb blx #0xcee8c  ; {"target": "0xcee8c", "symbols": [], "plt_slot": "0x1c6498", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5eraseESt17_Rb_tree_iteratorIS8_E", "type": 22}]}
0xea788 2046 mov r0, r4 
0xea78a e2f752ed blx #0xcd230  ; {"target": "0xcd230", "symbols": [], "plt_slot": "0x1c5b6c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xea78e b860 str r0, [r7, #8] 
0xea790 2046 mov r0, r4 
0xea792 e0f7e0ef blx #0xcb754  ; {"target": "0xcb754", "symbols": [], "plt_slot": "0x1c52c0", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xea796 391d adds r1, r7, #4 
0xea798 7860 str r0, [r7, #4] 
0xea79a 07f10800 add.w r0, r7, #8 
0xea79e e7f774ec blx #0xd2088  ; {"target": "0xd2088", "symbols": [], "plt_slot": "0x1c74d4", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xea7a2 0146 mov r1, r0 
0xea7a4 0028 cmp r0, #0 
0xea7a6 dcd1 bne #0xea762 
0xea7a8 094b ldr r3, [pc, #0x24]  ; literal 0xea7d0 = 0x6e9e4
0xea7aa 4ff4aa70 mov.w r0, #0x154 
0xea7ae 0422 movs r2, #4 
0xea7b0 7b44 add r3, pc 
0xea7b2 fff727fb bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xea7b6 2046 mov r0, r4 
0xea7b8 e5f726e9 blx #0xcfa08  ; {"target": "0xcfa08", "symbols": [], "plt_slot": "0x1c6854", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xea7bc 2046 mov r0, r4 
0xea7be 07f11407 add.w r7, r7, #0x14 
0xea7c2 bd46 mov sp, r7 
0xea7c4 90bd pop {r4, r7, pc} 
0xea7c6 2046 mov r0, r4 
0xea7c8 e5f71ee9 blx #0xcfa08  ; {"target": "0xcfa08", "symbols": [], "plt_slot": "0x1c6854", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xea7cc e4f76cea blx #0xceca8  ; {"target": "0xceca8", "symbols": [], "plt_slot": "0x1c63fc", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xea7d0 e4e90600 strd r0, r0, [r4, #0x18]! 
```

### _ZN12SCALARDAEMON16SystemModelGroupD2Ev (0xea751)
Decoded 132 / 132 bytes.
```text
0xea750 90b5 push {r4, r7, lr} 
0xea752 85b0 sub sp, #0x14 
0xea754 00af add r7, sp, #0 
0xea756 0446 mov r4, r0 
0xea758 07f10c00 add.w r0, r7, #0xc 
0xea75c e3f7caef blx #0xce6f4  ; {"target": "0xce6f4", "symbols": [], "plt_slot": "0x1c6224", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xea760 12e0 b #0xea788  ; {"target": "0xea788", "symbols": []}
0xea762 2046 mov r0, r4 
0xea764 e2f764ed blx #0xcd230  ; {"target": "0xcd230", "symbols": [], "plt_slot": "0x1c5b6c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xea768 07f11003 add.w r3, r7, #0x10 
0xea76c 43f8040d str r0, [r3, #-0x4]! 
0xea770 1846 mov r0, r3 
0xea772 e2f7dcea blx #0xccd2c  ; {"target": "0xccd2c", "symbols": [], "plt_slot": "0x1c59d0", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xea776 4068 ldr r0, [r0, #4] 
0xea778 10b1 cbz r0, #0xea780 
0xea77a 0368 ldr r3, [r0] 
0xea77c 5b68 ldr r3, [r3, #4] 
0xea77e 9847 blx r3  ; {}
0xea780 2046 mov r0, r4 
0xea782 f968 ldr r1, [r7, #0xc] 
0xea784 e4f782eb blx #0xcee8c  ; {"target": "0xcee8c", "symbols": [], "plt_slot": "0x1c6498", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5eraseESt17_Rb_tree_iteratorIS8_E", "type": 22}]}
0xea788 2046 mov r0, r4 
0xea78a e2f752ed blx #0xcd230  ; {"target": "0xcd230", "symbols": [], "plt_slot": "0x1c5b6c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xea78e b860 str r0, [r7, #8] 
0xea790 2046 mov r0, r4 
0xea792 e0f7e0ef blx #0xcb754  ; {"target": "0xcb754", "symbols": [], "plt_slot": "0x1c52c0", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xea796 391d adds r1, r7, #4 
0xea798 7860 str r0, [r7, #4] 
0xea79a 07f10800 add.w r0, r7, #8 
0xea79e e7f774ec blx #0xd2088  ; {"target": "0xd2088", "symbols": [], "plt_slot": "0x1c74d4", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xea7a2 0146 mov r1, r0 
0xea7a4 0028 cmp r0, #0 
0xea7a6 dcd1 bne #0xea762 
0xea7a8 094b ldr r3, [pc, #0x24]  ; literal 0xea7d0 = 0x6e9e4
0xea7aa 4ff4aa70 mov.w r0, #0x154 
0xea7ae 0422 movs r2, #4 
0xea7b0 7b44 add r3, pc 
0xea7b2 fff727fb bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xea7b6 2046 mov r0, r4 
0xea7b8 e5f726e9 blx #0xcfa08  ; {"target": "0xcfa08", "symbols": [], "plt_slot": "0x1c6854", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xea7bc 2046 mov r0, r4 
0xea7be 07f11407 add.w r7, r7, #0x14 
0xea7c2 bd46 mov sp, r7 
0xea7c4 90bd pop {r4, r7, pc} 
0xea7c6 2046 mov r0, r4 
0xea7c8 e5f71ee9 blx #0xcfa08  ; {"target": "0xcfa08", "symbols": [], "plt_slot": "0x1c6854", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xea7cc e4f76cea blx #0xceca8  ; {"target": "0xceca8", "symbols": [], "plt_slot": "0x1c63fc", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xea7d0 e4e90600 strd r0, r0, [r4, #0x18]! 
```

### _ZN12SCALARDAEMON16SystemModelGroup11createModelERKNS_11SystemModel17InstanceParameterE (0xea9bd)
Decoded 108 / 108 bytes.
```text
0xea9bc f0b5 push {r4, r5, r6, r7, lr} 
0xea9be 89b0 sub sp, #0x24 
0xea9c0 0646 mov r6, r0 
0xea9c2 02af add r7, sp, #8 
0xea9c4 0c46 mov r4, r1 
0xea9c6 0868 ldr r0, [r1] 
0xea9c8 e0f774ee blx #0xcb6b4  ; {"target": "0xcb6b4", "symbols": [], "plt_slot": "0x1c528c", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_9SYS_MODELE", "type": 22}]}
0xea9cc 154b ldr r3, [pc, #0x54]  ; literal 0xeaa24 = 0x6e7ed
0xea9ce 0021 movs r1, #0 
0xea9d0 0422 movs r2, #4 
0xea9d2 7b44 add r3, pc 
0xea9d4 0090 str r0, [sp] 
0xea9d6 4ff4aa70 mov.w r0, #0x154 
0xea9da fff713fa bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xea9de 2820 movs r0, #0x28 
0xea9e0 def7f6ee blx #0xc97d0  ; {"target": "0xc97d0", "symbols": [], "plt_slot": "0x1c4884", "relocations": [{"name": "_Znwj", "type": 22}]}
0xea9e4 2146 mov r1, r4 
0xea9e6 0546 mov r5, r0 
0xea9e8 e4f7e4e8 blx #0xcebb4  ; {"target": "0xcebb4", "symbols": [], "plt_slot": "0x1c63ac", "relocations": [{"name": "_ZN12SCALARDAEMON11SystemModelC1ERKNS0_17InstanceParameterE", "type": 22}]}
0xea9ec 2a46 mov r2, r5 
0xea9ee 07f11000 add.w r0, r7, #0x10 
0xea9f2 2168 ldr r1, [r4] 
0xea9f4 e4f7a0ec blx #0xcf338  ; {"target": "0xcf338", "symbols": [], "plt_slot": "0x1c661c", "relocations": [{"name": "_ZSt9make_pairIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelEESt4pairIT_T0_ES5_S6_", "type": 22}]}
0xea9f8 07f11001 add.w r1, r7, #0x10 
0xea9fc 07f10800 add.w r0, r7, #8 
0xeaa00 e3f714e9 blx #0xcdc2c  ; {"target": "0xcdc2c", "symbols": [], "plt_slot": "0x1c5ea8", "relocations": [{"name": "_ZNSt4pairIKN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelEEC1IS1_S4_EERKS_IT_T0_E", "type": 22}]}
0xeaa04 3846 mov r0, r7 
0xeaa06 3146 mov r1, r6 
0xeaa08 07f10802 add.w r2, r7, #8 
0xeaa0c e6f778ea blx #0xd0f00  ; {"target": "0xd0f00", "symbols": [], "plt_slot": "0x1c6f24", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE6insertERKS8_", "type": 22}]}
0xeaa10 07f11c07 add.w r7, r7, #0x1c 
0xeaa14 bd46 mov sp, r7 
0xeaa16 f0bd pop {r4, r5, r6, r7, pc} 
0xeaa18 2846 mov r0, r5 
0xeaa1a e3f712eb blx #0xce040  ; {"target": "0xce040", "symbols": [], "plt_slot": "0x1c5ff4", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xeaa1e e4f744e9 blx #0xceca8  ; {"target": "0xceca8", "symbols": [], "plt_slot": "0x1c63fc", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xeaa22 00bf nop  
0xeaa24 ede7 b #0xeaa02  ; {"target": "0xeaa02", "symbols": []}
0xeaa26 0600 movs r6, r0 
```

### _ZN12SCALARDAEMON16SystemModelGroupC1Ev (0xeaa29)
Decoded 84 / 84 bytes.
```text
0xeaa28 f8b5 push {r3, r4, r5, r6, r7, lr} 
0xeaa2a 00af add r7, sp, #0 
0xeaa2c 104d ldr r5, [pc, #0x40]  ; literal 0xeaa70 = 0xd9d82
0xeaa2e 0646 mov r6, r0 
0xeaa30 0024 movs r4, #0 
0xeaa32 e6f7eced blx #0xd160c  ; {"target": "0xd160c", "symbols": [], "plt_slot": "0x1c716c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEEC1Ev", "type": 22}]}
0xeaa36 7d44 add r5, pc 
0xeaa38 03e0 b #0xeaa42  ; {"target": "0xeaa42", "symbols": []}
0xeaa3a 3046 mov r0, r6 
0xeaa3c def734ee blx #0xc96a8  ; {"target": "0xc96a8", "symbols": [], "plt_slot": "0x1c4828", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup11createModelERKNS_11SystemModel17InstanceParameterE", "type": 22}]}
0xeaa40 0134 adds r4, #1 
0xeaa42 0c4b ldr r3, [pc, #0x30]  ; literal 0xeaa74 = 0x34e8
0xeaa44 2201 lsls r2, r4, #4 
0xeaa46 eb58 ldr r3, [r5, r3] 
0xeaa48 d118 adds r1, r2, r3 
0xeaa4a d358 ldr r3, [r2, r3] 
0xeaa4c b3f1ff3f cmp.w r3, #-1 
0xeaa50 f3d1 bne #0xeaa3a 
0xeaa52 094b ldr r3, [pc, #0x24]  ; literal 0xeaa78 = 0x6e79f
0xeaa54 4ff4aa70 mov.w r0, #0x154 
0xeaa58 0021 movs r1, #0 
0xeaa5a 0322 movs r2, #3 
0xeaa5c 7b44 add r3, pc 
0xeaa5e fff7d1f9 bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xeaa62 3046 mov r0, r6 
0xeaa64 f8bd pop {r3, r4, r5, r6, r7, pc} 
0xeaa66 3046 mov r0, r6 
0xeaa68 e4f7ceef blx #0xcfa08  ; {"target": "0xcfa08", "symbols": [], "plt_slot": "0x1c6854", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xeaa6c e4f71ce9 blx #0xceca8  ; {"target": "0xceca8", "symbols": [], "plt_slot": "0x1c63fc", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xeaa70 829d ldr r5, [sp, #0x208] 
0xeaa72 0d00 movs r5, r1 
0xeaa74 e834 adds r4, #0xe8 
0xeaa76 0000 movs r0, r0 
0xeaa78 9fe7 b #0xea9ba  ; {"target": "0xea9ba", "symbols": []}
0xeaa7a 0600 movs r6, r0 
```

### _ZN12SCALARDAEMON16SystemModelGroupC2Ev (0xeaa29)
Decoded 84 / 84 bytes.
```text
0xeaa28 f8b5 push {r3, r4, r5, r6, r7, lr} 
0xeaa2a 00af add r7, sp, #0 
0xeaa2c 104d ldr r5, [pc, #0x40]  ; literal 0xeaa70 = 0xd9d82
0xeaa2e 0646 mov r6, r0 
0xeaa30 0024 movs r4, #0 
0xeaa32 e6f7eced blx #0xd160c  ; {"target": "0xd160c", "symbols": [], "plt_slot": "0x1c716c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEEC1Ev", "type": 22}]}
0xeaa36 7d44 add r5, pc 
0xeaa38 03e0 b #0xeaa42  ; {"target": "0xeaa42", "symbols": []}
0xeaa3a 3046 mov r0, r6 
0xeaa3c def734ee blx #0xc96a8  ; {"target": "0xc96a8", "symbols": [], "plt_slot": "0x1c4828", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup11createModelERKNS_11SystemModel17InstanceParameterE", "type": 22}]}
0xeaa40 0134 adds r4, #1 
0xeaa42 0c4b ldr r3, [pc, #0x30]  ; literal 0xeaa74 = 0x34e8
0xeaa44 2201 lsls r2, r4, #4 
0xeaa46 eb58 ldr r3, [r5, r3] 
0xeaa48 d118 adds r1, r2, r3 
0xeaa4a d358 ldr r3, [r2, r3] 
0xeaa4c b3f1ff3f cmp.w r3, #-1 
0xeaa50 f3d1 bne #0xeaa3a 
0xeaa52 094b ldr r3, [pc, #0x24]  ; literal 0xeaa78 = 0x6e79f
0xeaa54 4ff4aa70 mov.w r0, #0x154 
0xeaa58 0021 movs r1, #0 
0xeaa5a 0322 movs r2, #3 
0xeaa5c 7b44 add r3, pc 
0xeaa5e fff7d1f9 bl #0xe9e04  ; {"target": "0xe9e04", "symbols": []}
0xeaa62 3046 mov r0, r6 
0xeaa64 f8bd pop {r3, r4, r5, r6, r7, pc} 
0xeaa66 3046 mov r0, r6 
0xeaa68 e4f7ceef blx #0xcfa08  ; {"target": "0xcfa08", "symbols": [], "plt_slot": "0x1c6854", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xeaa6c e4f71ce9 blx #0xceca8  ; {"target": "0xceca8", "symbols": [], "plt_slot": "0x1c63fc", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xeaa70 829d ldr r5, [sp, #0x208] 
0xeaa72 0d00 movs r5, r1 
0xeaa74 e834 adds r4, #0xe8 
0xeaa76 0000 movs r0, r0 
0xeaa78 9fe7 b #0xea9ba  ; {"target": "0xea9ba", "symbols": []}
0xeaa7a 0600 movs r6, r0 
```

### _ZNK12SCALARDAEMON11SystemModel12getModelNameEv (0xebd39)
Decoded 14 / 14 bytes.
```text
0xebd38 80b5 push {r7, lr} 
0xebd3a 00af add r7, sp, #0 
0xebd3c 4068 ldr r0, [r0, #4] 
0xebd3e bde88040 pop.w {r7, lr} 
0xebd42 e4f7d9bc b.w #0xd06f8  ; {"target": "0xd06f8", "symbols": [], "plt_slot": "0x1c6c84", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE", "type": 22}]}
```

## A7S: lib/libScalarDaemon.so
SHA256: `9ec2744f6d502ac19e523b97acf94d85433964eb406b015376e29d8f598b9392`

### Resolver GOT evidence
```json
{
  "got": "0x18c49c",
  "raw": "00000000",
  "relocations": [
    {
      "name": "_ZN12SCALARDAEMON10SDEventMap16s_getEventIdFuncE",
      "type": 21
    }
  ],
  "symbols": [
    {
      "name": "_ZN12SCALARDAEMON10SDEventMap16s_getEventIdFuncE",
      "value": "0x1990c0",
      "size": 4,
      "section": "22"
    }
  ],
  "related_relocations": [
    {
      "offset": "0x18c49c",
      "type": 21
    }
  ]
}
```

### _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv (0xe8e81)
Decoded 8 / 8 bytes.
```text
0xe8e80 80b5 push {r7, lr} 
0xe8e82 00af add r7, sp, #0 
0xe8e84 0068 ldr r0, [r0] 
0xe8e86 80bd pop {r7, pc} 
```

### _ZN12SCALARDAEMON10SDEventMap23setGetSystemEventIdFuncEPFmPKcmE (0xeba8d)
Decoded 24 / 24 bytes.
```text
0xeba8c 034b ldr r3, [pc, #0xc]  ; literal 0xeba9c = 0x9cb64
0xeba8e 044a ldr r2, [pc, #0x10]  ; literal 0xebaa0 = 0x3ea4
0xeba90 7b44 add r3, pc 
0xeba92 80b5 push {r7, lr} 
0xeba94 00af add r7, sp, #0 
0xeba96 9b58 ldr r3, [r3, r2] 
0xeba98 1960 str r1, [r3] 
0xeba9a 80bd pop {r7, pc} 
0xeba9c 64cb ldm r3!, {r2, r5, r6} 
0xeba9e 0900 movs r1, r1 
0xebaa0 a43e subs r6, #0xa4 
0xebaa2 0000 movs r0, r0 
```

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

### _ZN12SCALARDAEMON10SDEventMap4lockEv (0xebadd)
Decoded 14 / 14 bytes.
```text
0xebadc 80b5 push {r7, lr} 
0xebade 3030 adds r0, #0x30 
0xebae0 00af add r7, sp, #0 
0xebae2 bde88040 pop.w {r7, lr} 
0xebae6 f2f73bbe b.w #0xde760  ; {"target": "0xde760", "symbols": [], "plt_slot": "0x1886e8", "relocations": [{"name": "pthread_mutex_lock", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMap6unlockEv (0xebaeb)
Decoded 14 / 14 bytes.
```text
0xebaea 80b5 push {r7, lr} 
0xebaec 3030 adds r0, #0x30 
0xebaee 00af add r7, sp, #0 
0xebaf0 bde88040 pop.w {r7, lr} 
0xebaf4 fcf726be b.w #0xe8744  ; {"target": "0xe8744", "symbols": [], "plt_slot": "0x18ba9c", "relocations": [{"name": "pthread_mutex_unlock", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMapC1Ev (0xebecd)
Decoded 50 / 50 bytes.
```text
0xebecc b0b5 push {r4, r5, r7, lr} 
0xebece 0446 mov r4, r0 
0xebed0 00af add r7, sp, #0 
0xebed2 04f14805 add.w r5, r4, #0x48 
0xebed6 f6f72eed blx #0xe2934  ; {"target": "0xe2934", "symbols": [], "plt_slot": "0x189c34", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEEC1Ev", "type": 22}]}
0xebeda 04f11800 add.w r0, r4, #0x18 
0xebede fbf712e9 blx #0xe7104  ; {"target": "0xe7104", "symbols": [], "plt_slot": "0x18b370", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEEC1Ev", "type": 22}]}
0xebee2 2846 mov r0, r5 
0xebee4 f3f700ed blx #0xdf8e8  ; {"target": "0xdf8e8", "symbols": [], "plt_slot": "0x188c98", "relocations": [{"name": "pthread_mutexattr_init", "type": 22}]}
0xebee8 0121 movs r1, #1 
0xebeea 2846 mov r0, r5 
0xebeec fbf758ea blx #0xe73a0  ; {"target": "0xe73a0", "symbols": [], "plt_slot": "0x18b448", "relocations": [{"name": "pthread_mutexattr_settype", "type": 22}]}
0xebef0 04f13000 add.w r0, r4, #0x30 
0xebef4 2946 mov r1, r5 
0xebef6 f2f7b8ec blx #0xde868  ; {"target": "0xde868", "symbols": [], "plt_slot": "0x18873c", "relocations": [{"name": "pthread_mutex_init", "type": 22}]}
0xebefa 2046 mov r0, r4 
0xebefc b0bd pop {r4, r5, r7, pc} 
```

### _ZN12SCALARDAEMON10SDEventMapC2Ev (0xebecd)
Decoded 50 / 50 bytes.
```text
0xebecc b0b5 push {r4, r5, r7, lr} 
0xebece 0446 mov r4, r0 
0xebed0 00af add r7, sp, #0 
0xebed2 04f14805 add.w r5, r4, #0x48 
0xebed6 f6f72eed blx #0xe2934  ; {"target": "0xe2934", "symbols": [], "plt_slot": "0x189c34", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEEC1Ev", "type": 22}]}
0xebeda 04f11800 add.w r0, r4, #0x18 
0xebede fbf712e9 blx #0xe7104  ; {"target": "0xe7104", "symbols": [], "plt_slot": "0x18b370", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEEC1Ev", "type": 22}]}
0xebee2 2846 mov r0, r5 
0xebee4 f3f700ed blx #0xdf8e8  ; {"target": "0xdf8e8", "symbols": [], "plt_slot": "0x188c98", "relocations": [{"name": "pthread_mutexattr_init", "type": 22}]}
0xebee8 0121 movs r1, #1 
0xebeea 2846 mov r0, r5 
0xebeec fbf758ea blx #0xe73a0  ; {"target": "0xe73a0", "symbols": [], "plt_slot": "0x18b448", "relocations": [{"name": "pthread_mutexattr_settype", "type": 22}]}
0xebef0 04f13000 add.w r0, r4, #0x30 
0xebef4 2946 mov r1, r5 
0xebef6 f2f7b8ec blx #0xde868  ; {"target": "0xde868", "symbols": [], "plt_slot": "0x18873c", "relocations": [{"name": "pthread_mutex_init", "type": 22}]}
0xebefa 2046 mov r0, r4 
0xebefc b0bd pop {r4, r5, r7, pc} 
```

### _ZN12SCALARDAEMON10SDEventMap10getSDEventEmjRNS_11SD_EVENT_IDE (0xec02b)
Decoded 122 / 122 bytes.
```text
0xec02a 2de9f041 push.w {r4, r5, r6, r7, r8, lr} 
0xec02e 86b0 sub sp, #0x18 
0xec030 8846 mov r8, r1 
0xec032 00af add r7, sp, #0 
0xec034 1646 mov r6, r2 
0xec036 1d46 mov r5, r3 
0xec038 0446 mov r4, r0 
0xec03a f8f768eb blx #0xe470c  ; {"target": "0xe470c", "symbols": [], "plt_slot": "0x18a5d8", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xec03e 3246 mov r2, r6 
0xec040 3846 mov r0, r7 
0xec042 4146 mov r1, r8 
0xec044 f8f79cee blx #0xe4d80  ; {"target": "0xe4d80", "symbols": [], "plt_slot": "0x18a7ec", "relocations": [{"name": "_ZSt9make_pairImjESt4pairIT_T0_ES1_S2_", "type": 22}]}
0xec048 3946 mov r1, r7 
0xec04a 2046 mov r0, r4 
0xec04c f9f75cef blx #0xe5f08  ; {"target": "0xe5f08", "symbols": [], "plt_slot": "0x18ad98", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEE4findERS6_", "type": 22}]}
0xec050 07f11001 add.w r1, r7, #0x10 
0xec054 3861 str r0, [r7, #0x10] 
0xec056 07f11400 add.w r0, r7, #0x14 
0xec05a f4f778ed blx #0xe0b4c  ; {"target": "0xe0b4c", "symbols": [], "plt_slot": "0x189290", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKS0_ImjEN12SCALARDAEMON11SD_EVENT_IDEEEC1ERKSt17_Rb_tree_iteratorIS5_E", "type": 22}]}
0xec05e 2046 mov r0, r4 
0xec060 fcf7aee9 blx #0xe83c0  ; {"target": "0xe83c0", "symbols": [], "plt_slot": "0x18b980", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEE3endEv", "type": 22}]}
0xec064 07f10c01 add.w r1, r7, #0xc 
0xec068 f860 str r0, [r7, #0xc] 
0xec06a 07f10800 add.w r0, r7, #8 
0xec06e f4f76eed blx #0xe0b4c  ; {"target": "0xe0b4c", "symbols": [], "plt_slot": "0x189290", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKS0_ImjEN12SCALARDAEMON11SD_EVENT_IDEEEC1ERKSt17_Rb_tree_iteratorIS5_E", "type": 22}]}
0xec072 07f11400 add.w r0, r7, #0x14 
0xec076 07f10801 add.w r1, r7, #8 
0xec07a f6f738e9 blx #0xe22ec  ; {"target": "0xe22ec", "symbols": [], "plt_slot": "0x189a2c", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKS0_ImjEN12SCALARDAEMON11SD_EVENT_IDEEEeqERKS6_", "type": 22}]}
0xec07e 10b1 cbz r0, #0xec086 
0xec080 4ff0ff33 mov.w r3, #-1 
0xec084 04e0 b #0xec090  ; {"target": "0xec090", "symbols": []}
0xec086 07f11400 add.w r0, r7, #0x14 
0xec08a f7f7f4ea blx #0xe3674  ; {"target": "0xe3674", "symbols": [], "plt_slot": "0x18a078", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKS0_ImjEN12SCALARDAEMON11SD_EVENT_IDEEEptEv", "type": 22}]}
0xec08e 8368 ldr r3, [r0, #8] 
0xec090 2046 mov r0, r4 
0xec092 2b60 str r3, [r5] 
0xec094 fcf700ea blx #0xe8498  ; {"target": "0xe8498", "symbols": [], "plt_slot": "0x18b9c4", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
0xec098 0020 movs r0, #0 
0xec09a 07f11807 add.w r7, r7, #0x18 
0xec09e bd46 mov sp, r7 
0xec0a0 bde8f081 pop.w {r4, r5, r6, r7, r8, pc} 
```

### _ZN12SCALARDAEMON10SDEventMap10getSDEventEmRNS_11SD_EVENT_IDE (0xec0a5)
Decoded 18 / 18 bytes.
```text
0xec0a4 80b5 push {r7, lr} 
0xec0a6 1346 mov r3, r2 
0xec0a8 00af add r7, sp, #0 
0xec0aa 4ff0ff32 mov.w r2, #-1 
0xec0ae bde88040 pop.w {r7, lr} 
0xec0b2 faf77dbc b.w #0xe69b0  ; {"target": "0xe69b0", "symbols": [], "plt_slot": "0x18b110", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap10getSDEventEmjRNS_11SD_EVENT_IDE", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMap22getSDEventObserverListENS_11SD_EVENT_IDE (0xec277)
Decoded 100 / 100 bytes.
```text
0xec276 b0b5 push {r4, r5, r7, lr} 
0xec278 86b0 sub sp, #0x18 
0xec27a 00af add r7, sp, #0 
0xec27c 0546 mov r5, r0 
0xec27e 07f11804 add.w r4, r7, #0x18 
0xec282 1835 adds r5, #0x18 
0xec284 44f8141d str r1, [r4, #-0x14]! 
0xec288 f8f740ea blx #0xe470c  ; {"target": "0xe470c", "symbols": [], "plt_slot": "0x18a5d8", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xec28c 2146 mov r1, r4 
0xec28e 2846 mov r0, r5 
0xec290 faf7f8ef blx #0xe7284  ; {"target": "0xe7284", "symbols": [], "plt_slot": "0x18b3ec", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE4findERSA_", "type": 22}]}
0xec294 07f11001 add.w r1, r7, #0x10 
0xec298 3861 str r0, [r7, #0x10] 
0xec29a 07f11400 add.w r0, r7, #0x14 
0xec29e f8f732ee blx #0xe4f04  ; {"target": "0xe4f04", "symbols": [], "plt_slot": "0x18a86c", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEC1ERKSt17_Rb_tree_iteratorIS9_E", "type": 22}]}
0xec2a2 2846 mov r0, r5 
0xec2a4 f7f75eea blx #0xe3764  ; {"target": "0xe3764", "symbols": [], "plt_slot": "0x18a0c8", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE3endEv", "type": 22}]}
0xec2a8 07f10c01 add.w r1, r7, #0xc 
0xec2ac f860 str r0, [r7, #0xc] 
0xec2ae 07f10800 add.w r0, r7, #8 
0xec2b2 f8f728ee blx #0xe4f04  ; {"target": "0xe4f04", "symbols": [], "plt_slot": "0x18a86c", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEC1ERKSt17_Rb_tree_iteratorIS9_E", "type": 22}]}
0xec2b6 07f11400 add.w r0, r7, #0x14 
0xec2ba 07f10801 add.w r1, r7, #8 
0xec2be f9f7a0e9 blx #0xe5600  ; {"target": "0xe5600", "symbols": [], "plt_slot": "0x18aaac", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEeqERKSA_", "type": 22}]}
0xec2c2 28b9 cbnz r0, #0xec2d0 
0xec2c4 07f11400 add.w r0, r7, #0x14 
0xec2c8 f4f750ef blx #0xe116c  ; {"target": "0xe116c", "symbols": [], "plt_slot": "0x18948c", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS1_15SDEventObserverESaIS6_EEEEptEv", "type": 22}]}
0xec2cc 0430 adds r0, #4 
0xec2ce 00e0 b #0xec2d2  ; {"target": "0xec2d2", "symbols": []}
0xec2d0 0020 movs r0, #0 
0xec2d2 07f11807 add.w r7, r7, #0x18 
0xec2d6 bd46 mov sp, r7 
0xec2d8 b0bd pop {r4, r5, r7, pc} 
```

### _ZN12SCALARDAEMON10SDEventMap5clearEv (0xec453)
Decoded 34 / 34 bytes.
```text
0xec452 b0b5 push {r4, r5, r7, lr} 
0xec454 0446 mov r4, r0 
0xec456 00af add r7, sp, #0 
0xec458 f8f758e9 blx #0xe470c  ; {"target": "0xe470c", "symbols": [], "plt_slot": "0x18a5d8", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap4lockEv", "type": 22}]}
0xec45c 2046 mov r0, r4 
0xec45e f3f7a6e8 blx #0xdf5ac  ; {"target": "0xdf5ac", "symbols": [], "plt_slot": "0x188b90", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEE5clearEv", "type": 22}]}
0xec462 04f11800 add.w r0, r4, #0x18 
0xec466 f9f7c4ee blx #0xe61f0  ; {"target": "0xe61f0", "symbols": [], "plt_slot": "0x18ae8c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEE5clearEv", "type": 22}]}
0xec46a 2046 mov r0, r4 
0xec46c bde8b040 pop.w {r4, r5, r7, lr} 
0xec470 fcf710b8 b.w #0xe8494  ; {"target": "0xe8494", "symbols": [], "plt_slot": "0x18b9c4", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap6unlockEv", "type": 22}]}
```

### _ZN12SCALARDAEMON10SDEventMapD1Ev (0xec499)
Decoded 40 / 40 bytes.
```text
0xec498 98b5 push {r3, r4, r7, lr} 
0xec49a 0446 mov r4, r0 
0xec49c 00af add r7, sp, #0 
0xec49e 00f13000 add.w r0, r0, #0x30 
0xec4a2 f7f774eb blx #0xe3b8c  ; {"target": "0xe3b8c", "symbols": [], "plt_slot": "0x18a220", "relocations": [{"name": "pthread_mutex_destroy", "type": 22}]}
0xec4a6 04f14800 add.w r0, r4, #0x48 
0xec4aa f3f71eeb blx #0xdfae8  ; {"target": "0xdfae8", "symbols": [], "plt_slot": "0x188d40", "relocations": [{"name": "pthread_mutexattr_destroy", "type": 22}]}
0xec4ae 04f11800 add.w r0, r4, #0x18 
0xec4b2 fcf704e9 blx #0xe86bc  ; {"target": "0xe86bc", "symbols": [], "plt_slot": "0x18ba70", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEED1Ev", "type": 22}]}
0xec4b6 2046 mov r0, r4 
0xec4b8 f8f706e8 blx #0xe44c8  ; {"target": "0xe44c8", "symbols": [], "plt_slot": "0x18a51c", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEED1Ev", "type": 22}]}
0xec4bc 2046 mov r0, r4 
0xec4be 98bd pop {r3, r4, r7, pc} 
```

### _ZN12SCALARDAEMON10SDEventMapD2Ev (0xec499)
Decoded 40 / 40 bytes.
```text
0xec498 98b5 push {r3, r4, r7, lr} 
0xec49a 0446 mov r4, r0 
0xec49c 00af add r7, sp, #0 
0xec49e 00f13000 add.w r0, r0, #0x30 
0xec4a2 f7f774eb blx #0xe3b8c  ; {"target": "0xe3b8c", "symbols": [], "plt_slot": "0x18a220", "relocations": [{"name": "pthread_mutex_destroy", "type": 22}]}
0xec4a6 04f14800 add.w r0, r4, #0x48 
0xec4aa f3f71eeb blx #0xdfae8  ; {"target": "0xdfae8", "symbols": [], "plt_slot": "0x188d40", "relocations": [{"name": "pthread_mutexattr_destroy", "type": 22}]}
0xec4ae 04f11800 add.w r0, r4, #0x18 
0xec4b2 fcf704e9 blx #0xe86bc  ; {"target": "0xe86bc", "symbols": [], "plt_slot": "0x18ba70", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON11SD_EVENT_IDESt4listIPNS0_15SDEventObserverESaIS4_EESt4lessIS1_ESaISt4pairIKS1_S6_EEED1Ev", "type": 22}]}
0xec4b6 2046 mov r0, r4 
0xec4b8 f8f706e8 blx #0xe44c8  ; {"target": "0xe44c8", "symbols": [], "plt_slot": "0x18a51c", "relocations": [{"name": "_ZNSt3mapISt4pairImjEN12SCALARDAEMON11SD_EVENT_IDESt4lessIS1_ESaIS0_IKS1_S3_EEED1Ev", "type": 22}]}
0xec4bc 2046 mov r0, r4 
0xec4be 98bd pop {r3, r4, r7, pc} 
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

### _ZNK12SCALARDAEMON27CameraSettingParameterEntry12getModelNameEv (0xf1643)
Decoded 8 / 8 bytes.
```text
0xf1642 80b5 push {r7, lr} 
0xf1644 00af add r7, sp, #0 
0xf1646 406f ldr r0, [r0, #0x74] 
0xf1648 80bd pop {r7, pc} 
```

### _ZNK12SCALARDAEMON12ScalarDaemon19getSystemModelGroupEv (0xf4da3)
Decoded 8 / 8 bytes.
```text
0xf4da2 80b5 push {r7, lr} 
0xf4da4 00af add r7, sp, #0 
0xf4da6 8068 ldr r0, [r0, #8] 
0xf4da8 80bd pop {r7, pc} 
```

### _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE (0xf9ad5)
Decoded 12 / 12 bytes.
```text
0xf9ad4 80b5 push {r7, lr} 
0xf9ad6 00af add r7, sp, #0 
0xf9ad8 bde88040 pop.w {r7, lr} 
0xf9adc ecf7feb8 b.w #0xe5cdc  ; {"target": "0xe5cdc", "symbols": [], "plt_slot": "0x18ace4", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE", "type": 22}]}
```

### _ZN12SCALARDAEMON16SystemModelGroup11getTreeNameENS_14SYS_MODEL_TREEE (0xfd54d)
Decoded 104 / 156 bytes.
```text
0xfd54c 80b5 push {r7, lr} 
0xfd54e 00af add r7, sp, #0 
0xfd550 0b28 cmp r0, #0xb 
0xfd552 28d8 bhi #0xfd5a6 
0xfd554 dfe800f0 tbb [pc, r0] 
0xfd558 062a cmp r2, #6 
0xfd55a 090c lsrs r1, r1, #0x10 
0xfd55c 0f12 asrs r7, r1, #8 
0xfd55e 1518 adds r5, r2, r0 
0xfd560 1b1e subs r3, r3, #0 
0xfd562 2124 movs r4, #0x21 
0xfd564 1348 ldr r0, [pc, #0x4c]  ; literal 0xfd5b4 = 0x547c9
0xfd566 7844 add r0, pc 
0xfd568 80bd pop {r7, pc} 
0xfd56a 1348 ldr r0, [pc, #0x4c]  ; literal 0xfd5b8 = 0x547e2
0xfd56c 7844 add r0, pc 
0xfd56e 80bd pop {r7, pc} 
0xfd570 1248 ldr r0, [pc, #0x48]  ; literal 0xfd5bc = 0x547f2
0xfd572 7844 add r0, pc 
0xfd574 80bd pop {r7, pc} 
0xfd576 1248 ldr r0, [pc, #0x48]  ; literal 0xfd5c0 = 0x54808
0xfd578 7844 add r0, pc 
0xfd57a 80bd pop {r7, pc} 
0xfd57c 1148 ldr r0, [pc, #0x44]  ; literal 0xfd5c4 = 0x54811
0xfd57e 7844 add r0, pc 
0xfd580 80bd pop {r7, pc} 
0xfd582 1148 ldr r0, [pc, #0x44]  ; literal 0xfd5c8 = 0x54825
0xfd584 7844 add r0, pc 
0xfd586 80bd pop {r7, pc} 
0xfd588 1048 ldr r0, [pc, #0x40]  ; literal 0xfd5cc = 0x54838
0xfd58a 7844 add r0, pc 
0xfd58c 80bd pop {r7, pc} 
0xfd58e 1048 ldr r0, [pc, #0x40]  ; literal 0xfd5d0 = 0x54842
0xfd590 7844 add r0, pc 
0xfd592 80bd pop {r7, pc} 
0xfd594 0f48 ldr r0, [pc, #0x3c]  ; literal 0xfd5d4 = 0x54856
0xfd596 7844 add r0, pc 
0xfd598 80bd pop {r7, pc} 
0xfd59a 0f48 ldr r0, [pc, #0x3c]  ; literal 0xfd5d8 = 0x54866
0xfd59c 7844 add r0, pc 
0xfd59e 80bd pop {r7, pc} 
0xfd5a0 0e48 ldr r0, [pc, #0x38]  ; literal 0xfd5dc = 0x54876
0xfd5a2 7844 add r0, pc 
0xfd5a4 80bd pop {r7, pc} 
0xfd5a6 0e48 ldr r0, [pc, #0x38]  ; literal 0xfd5e0 = 0x5d235
0xfd5a8 7844 add r0, pc 
0xfd5aa 80bd pop {r7, pc} 
0xfd5ac 0d48 ldr r0, [pc, #0x34]  ; literal 0xfd5e4 = 0x5478d
0xfd5ae 7844 add r0, pc 
0xfd5b0 80bd pop {r7, pc} 
0xfd5b2 00bf nop  
```

### _ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE (0xfd5e9)
Decoded 260 / 384 bytes.
```text
0xfd5e8 80b5 push {r7, lr} 
0xfd5ea 00af add r7, sp, #0 
0xfd5ec 1d28 cmp r0, #0x1d 
0xfd5ee 76d8 bhi #0xfd6de 
0xfd5f0 dfe810f0 tbh [pc, r0, lsl #1] 
0xfd5f4 1e00 movs r6, r3 
0xfd5f6 7800 lsls r0, r7, #1 
0xfd5f8 2100 movs r1, r4 
0xfd5fa 2400 movs r4, r4 
0xfd5fc 2700 movs r7, r4 
0xfd5fe 2a00 movs r2, r5 
0xfd600 2d00 movs r5, r5 
0xfd602 3600 movs r6, r6 
0xfd604 3000 movs r0, r6 
0xfd606 3300 movs r3, r6 
0xfd608 3900 movs r1, r7 
0xfd60a 3c00 movs r4, r7 
0xfd60c 3f00 movs r7, r7 
0xfd60e 4200 lsls r2, r0, #1 
0xfd610 4500 lsls r5, r0, #1 
0xfd612 4800 lsls r0, r1, #1 
0xfd614 4b00 lsls r3, r1, #1 
0xfd616 4e00 lsls r6, r1, #1 
0xfd618 5100 lsls r1, r2, #1 
0xfd61a 5400 lsls r4, r2, #1 
0xfd61c 5700 lsls r7, r2, #1 
0xfd61e 5a00 lsls r2, r3, #1 
0xfd620 5d00 lsls r5, r3, #1 
0xfd622 6000 lsls r0, r4, #1 
0xfd624 6300 lsls r3, r4, #1 
0xfd626 6600 lsls r6, r4, #1 
0xfd628 6900 lsls r1, r5, #1 
0xfd62a 6c00 lsls r4, r5, #1 
0xfd62c 6f00 lsls r7, r5, #1 
0xfd62e 7200 lsls r2, r6, #1 
0xfd630 2e48 ldr r0, [pc, #0xb8]  ; literal 0xfd6ec = 0x547fa
0xfd632 7844 add r0, pc 
0xfd634 80bd pop {r7, pc} 
0xfd636 2e48 ldr r0, [pc, #0xb8]  ; literal 0xfd6f0 = 0x5480e
0xfd638 7844 add r0, pc 
0xfd63a 80bd pop {r7, pc} 
0xfd63c 2d48 ldr r0, [pc, #0xb4]  ; literal 0xfd6f4 = 0x5481c
0xfd63e 7844 add r0, pc 
0xfd640 80bd pop {r7, pc} 
0xfd642 2d48 ldr r0, [pc, #0xb4]  ; literal 0xfd6f8 = 0x5482d
0xfd644 7844 add r0, pc 
0xfd646 80bd pop {r7, pc} 
0xfd648 2c48 ldr r0, [pc, #0xb0]  ; literal 0xfd6fc = 0x54844
0xfd64a 7844 add r0, pc 
0xfd64c 80bd pop {r7, pc} 
0xfd64e 2c48 ldr r0, [pc, #0xb0]  ; literal 0xfd700 = 0x5484e
0xfd650 7844 add r0, pc 
0xfd652 80bd pop {r7, pc} 
0xfd654 2b48 ldr r0, [pc, #0xac]  ; literal 0xfd704 = 0x54853
0xfd656 7844 add r0, pc 
0xfd658 80bd pop {r7, pc} 
0xfd65a 2b48 ldr r0, [pc, #0xac]  ; literal 0xfd708 = 0x54857
0xfd65c 7844 add r0, pc 
0xfd65e 80bd pop {r7, pc} 
0xfd660 2a48 ldr r0, [pc, #0xa8]  ; literal 0xfd70c = 0x5485b
0xfd662 7844 add r0, pc 
0xfd664 80bd pop {r7, pc} 
0xfd666 2a48 ldr r0, [pc, #0xa8]  ; literal 0xfd710 = 0x54864
0xfd668 7844 add r0, pc 
0xfd66a 80bd pop {r7, pc} 
0xfd66c 2948 ldr r0, [pc, #0xa4]  ; literal 0xfd714 = 0x5486a
0xfd66e 7844 add r0, pc 
0xfd670 80bd pop {r7, pc} 
0xfd672 2948 ldr r0, [pc, #0xa4]  ; literal 0xfd718 = 0x54874
0xfd674 7844 add r0, pc 
0xfd676 80bd pop {r7, pc} 
0xfd678 2848 ldr r0, [pc, #0xa0]  ; literal 0xfd71c = 0x5487c
0xfd67a 7844 add r0, pc 
0xfd67c 80bd pop {r7, pc} 
0xfd67e 2848 ldr r0, [pc, #0xa0]  ; literal 0xfd720 = 0x54886
0xfd680 7844 add r0, pc 
0xfd682 80bd pop {r7, pc} 
0xfd684 2748 ldr r0, [pc, #0x9c]  ; literal 0xfd724 = 0x54892
0xfd686 7844 add r0, pc 
0xfd688 80bd pop {r7, pc} 
0xfd68a 2748 ldr r0, [pc, #0x9c]  ; literal 0xfd728 = 0x54898
0xfd68c 7844 add r0, pc 
0xfd68e 80bd pop {r7, pc} 
0xfd690 2648 ldr r0, [pc, #0x98]  ; literal 0xfd72c = 0x548a4
0xfd692 7844 add r0, pc 
0xfd694 80bd pop {r7, pc} 
0xfd696 2648 ldr r0, [pc, #0x98]  ; literal 0xfd730 = 0x548b0
0xfd698 7844 add r0, pc 
0xfd69a 80bd pop {r7, pc} 
0xfd69c 2548 ldr r0, [pc, #0x94]  ; literal 0xfd734 = 0x548b5
0xfd69e 7844 add r0, pc 
0xfd6a0 80bd pop {r7, pc} 
0xfd6a2 2548 ldr r0, [pc, #0x94]  ; literal 0xfd738 = 0x548c9
0xfd6a4 7844 add r0, pc 
0xfd6a6 80bd pop {r7, pc} 
0xfd6a8 2448 ldr r0, [pc, #0x90]  ; literal 0xfd73c = 0x548d4
0xfd6aa 7844 add r0, pc 
0xfd6ac 80bd pop {r7, pc} 
0xfd6ae 2448 ldr r0, [pc, #0x90]  ; literal 0xfd740 = 0x548e9
0xfd6b0 7844 add r0, pc 
0xfd6b2 80bd pop {r7, pc} 
0xfd6b4 2348 ldr r0, [pc, #0x8c]  ; literal 0xfd744 = 0x548fa
0xfd6b6 7844 add r0, pc 
0xfd6b8 80bd pop {r7, pc} 
0xfd6ba 2348 ldr r0, [pc, #0x8c]  ; literal 0xfd748 = 0x54900
0xfd6bc 7844 add r0, pc 
0xfd6be 80bd pop {r7, pc} 
0xfd6c0 2248 ldr r0, [pc, #0x88]  ; literal 0xfd74c = 0x54904
0xfd6c2 7844 add r0, pc 
0xfd6c4 80bd pop {r7, pc} 
0xfd6c6 2248 ldr r0, [pc, #0x88]  ; literal 0xfd750 = 0x5490b
0xfd6c8 7844 add r0, pc 
0xfd6ca 80bd pop {r7, pc} 
0xfd6cc 2148 ldr r0, [pc, #0x84]  ; literal 0xfd754 = 0x5491c
0xfd6ce 7844 add r0, pc 
0xfd6d0 80bd pop {r7, pc} 
0xfd6d2 2148 ldr r0, [pc, #0x84]  ; literal 0xfd758 = 0x54925
0xfd6d4 7844 add r0, pc 
0xfd6d6 80bd pop {r7, pc} 
0xfd6d8 2048 ldr r0, [pc, #0x80]  ; literal 0xfd75c = 0x5492d
0xfd6da 7844 add r0, pc 
0xfd6dc 80bd pop {r7, pc} 
0xfd6de 2048 ldr r0, [pc, #0x80]  ; literal 0xfd760 = 0x5d0fd
0xfd6e0 7844 add r0, pc 
0xfd6e2 80bd pop {r7, pc} 
0xfd6e4 1f48 ldr r0, [pc, #0x7c]  ; literal 0xfd764 = 0x54753
0xfd6e6 7844 add r0, pc 
0xfd6e8 80bd pop {r7, pc} 
0xfd6ea 00bf nop  
```

### _ZN12SCALARDAEMON16SystemModelGroup10invalidateEv (0xfd89b)
Decoded 70 / 70 bytes.
```text
0xfd89a 90b5 push {r4, r7, lr} 
0xfd89c 83b0 sub sp, #0xc 
0xfd89e 00af add r7, sp, #0 
0xfd8a0 0446 mov r4, r0 
0xfd8a2 381d adds r0, r7, #4 
0xfd8a4 e6f71ce9 blx #0xe3ae0  ; {"target": "0xe3ae0", "symbols": [], "plt_slot": "0x18a1e8", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xfd8a8 2046 mov r0, r4 
0xfd8aa e4f7b8ed blx #0xe241c  ; {"target": "0xe241c", "symbols": [], "plt_slot": "0x189a8c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xfd8ae 7860 str r0, [r7, #4] 
0xfd8b0 08e0 b #0xfd8c4  ; {"target": "0xfd8c4", "symbols": []}
0xfd8b2 381d adds r0, r7, #4 
0xfd8b4 e4f70ceb blx #0xe1ed0  ; {"target": "0xe1ed0", "symbols": [], "plt_slot": "0x1898dc", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xfd8b8 4068 ldr r0, [r0, #4] 
0xfd8ba e3f7d8ee blx #0xe166c  ; {"target": "0xe166c", "symbols": [], "plt_slot": "0x189628", "relocations": [{"name": "_ZN12SCALARDAEMON11SystemModel10invalidateEv", "type": 22}]}
0xfd8be 381d adds r0, r7, #4 
0xfd8c0 eaf70eef blx #0xe86e0  ; {"target": "0xe86e0", "symbols": [], "plt_slot": "0x18ba7c", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv", "type": 22}]}
0xfd8c4 2046 mov r0, r4 
0xfd8c6 e2f788ef blx #0xe07d8  ; {"target": "0xe07d8", "symbols": [], "plt_slot": "0x189170", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xfd8ca 3946 mov r1, r7 
0xfd8cc 3860 str r0, [r7] 
0xfd8ce 381d adds r0, r7, #4 
0xfd8d0 e9f7a6ef blx #0xe7820  ; {"target": "0xe7820", "symbols": [], "plt_slot": "0x18b5c0", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xfd8d4 0028 cmp r0, #0 
0xfd8d6 ecd1 bne #0xfd8b2 
0xfd8d8 07f10c07 add.w r7, r7, #0xc 
0xfd8dc bd46 mov sp, r7 
0xfd8de 90bd pop {r4, r7, pc} 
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

### _ZNK12SCALARDAEMON16SystemModelGroup14getSystemModelENS_9SYS_MODELE (0xfdbc5)
Decoded 74 / 74 bytes.
```text
0xfdbc4 90b5 push {r4, r7, lr} 
0xfdbc6 85b0 sub sp, #0x14 
0xfdbc8 00af add r7, sp, #0 
0xfdbca 0446 mov r4, r0 
0xfdbcc 07f10c00 add.w r0, r7, #0xc 
0xfdbd0 7960 str r1, [r7, #4] 
0xfdbd2 e2f7faec blx #0xe05c8  ; {"target": "0xe05c8", "symbols": [], "plt_slot": "0x1890c8", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xfdbd6 391d adds r1, r7, #4 
0xfdbd8 2046 mov r0, r4 
0xfdbda e2f7ecea blx #0xe01b4  ; {"target": "0xe01b4", "symbols": [], "plt_slot": "0x188f70", "relocations": [{"name": "_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE4findERS7_", "type": 22}]}
0xfdbde f860 str r0, [r7, #0xc] 
0xfdbe0 2046 mov r0, r4 
0xfdbe2 eaf788ef blx #0xe8af4  ; {"target": "0xe8af4", "symbols": [], "plt_slot": "0x18bbc8", "relocations": [{"name": "_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xfdbe6 07f11001 add.w r1, r7, #0x10 
0xfdbea 41f8080d str r0, [r1, #-0x8]! 
0xfdbee 07f10c00 add.w r0, r7, #0xc 
0xfdbf2 e4f75aef blx #0xe2aa8  ; {"target": "0xe2aa8", "symbols": [], "plt_slot": "0x189cac", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEeqERKS7_", "type": 22}]}
0xfdbf6 28b9 cbnz r0, #0xfdc04 
0xfdbf8 07f10c00 add.w r0, r7, #0xc 
0xfdbfc e1f732ee blx #0xdf864  ; {"target": "0xdf864", "symbols": [], "plt_slot": "0x188c6c", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xfdc00 4068 ldr r0, [r0, #4] 
0xfdc02 00e0 b #0xfdc06  ; {"target": "0xfdc06", "symbols": []}
0xfdc04 0020 movs r0, #0 
0xfdc06 07f11407 add.w r7, r7, #0x14 
0xfdc0a bd46 mov sp, r7 
0xfdc0c 90bd pop {r4, r7, pc} 
```

### _ZNK12SCALARDAEMON16SystemModelGroup15showModelStatesENS_9SYS_MODELE (0xfdc11)
Decoded 168 / 168 bytes.
```text
0xfdc10 b0b5 push {r4, r5, r7, lr} 
0xfdc12 82b0 sub sp, #8 
0xfdc14 0446 mov r4, r0 
0xfdc16 00af add r7, sp, #0 
0xfdc18 0a20 movs r0, #0xa 
0xfdc1a 0d46 mov r5, r1 
0xfdc1c e3f736ef blx #0xe1a8c  ; {"target": "0xe1a8c", "symbols": [], "plt_slot": "0x18977c", "relocations": [{"name": "putchar", "type": 22}]}
0xfdc20 2048 ldr r0, [pc, #0x80]  ; literal 0xfdca4 = 0x543fa
0xfdc22 7844 add r0, pc 
0xfdc24 e3f786e9 blx #0xe0f34  ; {"target": "0xe0f34", "symbols": [], "plt_slot": "0x1893d0", "relocations": [{"name": "puts", "type": 22}]}
0xfdc28 b5f1ff3f cmp.w r5, #-1 
0xfdc2c 0bd0 beq #0xfdc46 
0xfdc2e 2046 mov r0, r4 
0xfdc30 2946 mov r1, r5 
0xfdc32 e3f7c8ea blx #0xe11c4  ; {"target": "0xe11c4", "symbols": [], "plt_slot": "0x1894a8", "relocations": [{"name": "_ZNK12SCALARDAEMON16SystemModelGroup14getSystemModelENS_9SYS_MODELE", "type": 22}]}
0xfdc36 08b1 cbz r0, #0xfdc3c 
0xfdc38 e8f7a2e8 blx #0xe5d80  ; {"target": "0xe5d80", "symbols": [], "plt_slot": "0x18ad18", "relocations": [{"name": "_ZNK12SCALARDAEMON11SystemModel9showStateEv", "type": 22}]}
0xfdc3c 1a48 ldr r0, [pc, #0x68]  ; literal 0xfdca8 = 0x5441d
0xfdc3e 7844 add r0, pc 
0xfdc40 e3f778e9 blx #0xe0f34  ; {"target": "0xe0f34", "symbols": [], "plt_slot": "0x1893d0", "relocations": [{"name": "puts", "type": 22}]}
0xfdc44 2ae0 b #0xfdc9c  ; {"target": "0xfdc9c", "symbols": []}
0xfdc46 2046 mov r0, r4 
0xfdc48 e9f782ec blx #0xe7550  ; {"target": "0xe7550", "symbols": [], "plt_slot": "0x18b4d4", "relocations": [{"name": "_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE4sizeEv", "type": 22}]}
0xfdc4c 0146 mov r1, r0 
0xfdc4e 1748 ldr r0, [pc, #0x5c]  ; literal 0xfdcac = 0x5444a
0xfdc50 7844 add r0, pc 
0xfdc52 e2f792ee blx #0xe0978  ; {"target": "0xe0978", "symbols": [], "plt_slot": "0x1891f8", "relocations": [{"name": "printf", "type": 22}]}
0xfdc56 1648 ldr r0, [pc, #0x58]  ; literal 0xfdcb0 = 0x54403
0xfdc58 7844 add r0, pc 
0xfdc5a e3f76ce9 blx #0xe0f34  ; {"target": "0xe0f34", "symbols": [], "plt_slot": "0x1893d0", "relocations": [{"name": "puts", "type": 22}]}
0xfdc5e 381d adds r0, r7, #4 
0xfdc60 e2f7b2ec blx #0xe05c8  ; {"target": "0xe05c8", "symbols": [], "plt_slot": "0x1890c8", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xfdc64 2046 mov r0, r4 
0xfdc66 e7f754ea blx #0xe5110  ; {"target": "0xe5110", "symbols": [], "plt_slot": "0x18a914", "relocations": [{"name": "_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xfdc6a 7860 str r0, [r7, #4] 
0xfdc6c 0ce0 b #0xfdc88  ; {"target": "0xfdc88", "symbols": []}
0xfdc6e 381d adds r0, r7, #4 
0xfdc70 e1f7f8ed blx #0xdf864  ; {"target": "0xdf864", "symbols": [], "plt_slot": "0x188c6c", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xfdc74 4068 ldr r0, [r0, #4] 
0xfdc76 e8f784e8 blx #0xe5d80  ; {"target": "0xe5d80", "symbols": [], "plt_slot": "0x18ad18", "relocations": [{"name": "_ZNK12SCALARDAEMON11SystemModel9showStateEv", "type": 22}]}
0xfdc7a 0e48 ldr r0, [pc, #0x38]  ; literal 0xfdcb4 = 0x543df
0xfdc7c 7844 add r0, pc 
0xfdc7e e3f75ae9 blx #0xe0f34  ; {"target": "0xe0f34", "symbols": [], "plt_slot": "0x1893d0", "relocations": [{"name": "puts", "type": 22}]}
0xfdc82 381d adds r0, r7, #4 
0xfdc84 eaf764ee blx #0xe8950  ; {"target": "0xe8950", "symbols": [], "plt_slot": "0x18bb40", "relocations": [{"name": "_ZNSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv", "type": 22}]}
0xfdc88 2046 mov r0, r4 
0xfdc8a eaf734ef blx #0xe8af4  ; {"target": "0xe8af4", "symbols": [], "plt_slot": "0x18bbc8", "relocations": [{"name": "_ZNKSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xfdc8e 3946 mov r1, r7 
0xfdc90 3860 str r0, [r7] 
0xfdc92 381d adds r0, r7, #4 
0xfdc94 e6f7eaef blx #0xe4c6c  ; {"target": "0xe4c6c", "symbols": [], "plt_slot": "0x18a794", "relocations": [{"name": "_ZNKSt23_Rb_tree_const_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xfdc98 0028 cmp r0, #0 
0xfdc9a e8d1 bne #0xfdc6e 
0xfdc9c 07f10807 add.w r7, r7, #8 
0xfdca0 bd46 mov sp, r7 
0xfdca2 b0bd pop {r4, r5, r7, pc} 
0xfdca4 fa43 mvns r2, r7 
0xfdca6 0500 movs r5, r0 
0xfdca8 1d44 add r5, r3 
0xfdcaa 0500 movs r5, r0 
0xfdcac 4a44 add r2, sb 
0xfdcae 0500 movs r5, r0 
0xfdcb0 0344 add r3, r0 
0xfdcb2 0500 movs r5, r0 
0xfdcb4 df43 mvns r7, r3 
0xfdcb6 0500 movs r5, r0 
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

### _ZN12SCALARDAEMON16SystemModelGroupD1Ev (0xfdd77)
Decoded 112 / 112 bytes.
```text
0xfdd76 90b5 push {r4, r7, lr} 
0xfdd78 85b0 sub sp, #0x14 
0xfdd7a 00af add r7, sp, #0 
0xfdd7c 0446 mov r4, r0 
0xfdd7e 07f10c00 add.w r0, r7, #0xc 
0xfdd82 e5f7aeee blx #0xe3ae0  ; {"target": "0xe3ae0", "symbols": [], "plt_slot": "0x18a1e8", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xfdd86 12e0 b #0xfddae  ; {"target": "0xfddae", "symbols": []}
0xfdd88 2046 mov r0, r4 
0xfdd8a e4f748eb blx #0xe241c  ; {"target": "0xe241c", "symbols": [], "plt_slot": "0x189a8c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xfdd8e 07f11003 add.w r3, r7, #0x10 
0xfdd92 43f8040d str r0, [r3, #-0x4]! 
0xfdd96 1846 mov r0, r3 
0xfdd98 e4f79ae8 blx #0xe1ed0  ; {"target": "0xe1ed0", "symbols": [], "plt_slot": "0x1898dc", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xfdd9c 4068 ldr r0, [r0, #4] 
0xfdd9e 10b1 cbz r0, #0xfdda6 
0xfdda0 0368 ldr r3, [r0] 
0xfdda2 5b68 ldr r3, [r3, #4] 
0xfdda4 9847 blx r3  ; {}
0xfdda6 2046 mov r0, r4 
0xfdda8 f968 ldr r1, [r7, #0xc] 
0xfddaa e6f7a4ea blx #0xe42f4  ; {"target": "0xe42f4", "symbols": [], "plt_slot": "0x18a484", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5eraseESt17_Rb_tree_iteratorIS8_E", "type": 22}]}
0xfddae 2046 mov r0, r4 
0xfddb0 e4f734eb blx #0xe241c  ; {"target": "0xe241c", "symbols": [], "plt_slot": "0x189a8c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xfddb4 b860 str r0, [r7, #8] 
0xfddb6 2046 mov r0, r4 
0xfddb8 e2f70eed blx #0xe07d8  ; {"target": "0xe07d8", "symbols": [], "plt_slot": "0x189170", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xfddbc 391d adds r1, r7, #4 
0xfddbe 7860 str r0, [r7, #4] 
0xfddc0 07f10800 add.w r0, r7, #8 
0xfddc4 e9f72ced blx #0xe7820  ; {"target": "0xe7820", "symbols": [], "plt_slot": "0x18b5c0", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xfddc8 0028 cmp r0, #0 
0xfddca ddd1 bne #0xfdd88 
0xfddcc 2046 mov r0, r4 
0xfddce e7f7ace8 blx #0xe4f28  ; {"target": "0xe4f28", "symbols": [], "plt_slot": "0x18a878", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xfddd2 2046 mov r0, r4 
0xfddd4 07f11407 add.w r7, r7, #0x14 
0xfddd8 bd46 mov sp, r7 
0xfddda 90bd pop {r4, r7, pc} 
0xfdddc 2046 mov r0, r4 
0xfddde e7f7a4e8 blx #0xe4f28  ; {"target": "0xe4f28", "symbols": [], "plt_slot": "0x18a878", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xfdde2 e6f790e9 blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
```

### _ZN12SCALARDAEMON16SystemModelGroupD2Ev (0xfdd77)
Decoded 112 / 112 bytes.
```text
0xfdd76 90b5 push {r4, r7, lr} 
0xfdd78 85b0 sub sp, #0x14 
0xfdd7a 00af add r7, sp, #0 
0xfdd7c 0446 mov r4, r0 
0xfdd7e 07f10c00 add.w r0, r7, #0xc 
0xfdd82 e5f7aeee blx #0xe3ae0  ; {"target": "0xe3ae0", "symbols": [], "plt_slot": "0x18a1e8", "relocations": [{"name": "_ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev", "type": 22}]}
0xfdd86 12e0 b #0xfddae  ; {"target": "0xfddae", "symbols": []}
0xfdd88 2046 mov r0, r4 
0xfdd8a e4f748eb blx #0xe241c  ; {"target": "0xe241c", "symbols": [], "plt_slot": "0x189a8c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xfdd8e 07f11003 add.w r3, r7, #0x10 
0xfdd92 43f8040d str r0, [r3, #-0x4]! 
0xfdd96 1846 mov r0, r3 
0xfdd98 e4f79ae8 blx #0xe1ed0  ; {"target": "0xe1ed0", "symbols": [], "plt_slot": "0x1898dc", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv", "type": 22}]}
0xfdd9c 4068 ldr r0, [r0, #4] 
0xfdd9e 10b1 cbz r0, #0xfdda6 
0xfdda0 0368 ldr r3, [r0] 
0xfdda2 5b68 ldr r3, [r3, #4] 
0xfdda4 9847 blx r3  ; {}
0xfdda6 2046 mov r0, r4 
0xfdda8 f968 ldr r1, [r7, #0xc] 
0xfddaa e6f7a4ea blx #0xe42f4  ; {"target": "0xe42f4", "symbols": [], "plt_slot": "0x18a484", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5eraseESt17_Rb_tree_iteratorIS8_E", "type": 22}]}
0xfddae 2046 mov r0, r4 
0xfddb0 e4f734eb blx #0xe241c  ; {"target": "0xe241c", "symbols": [], "plt_slot": "0x189a8c", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv", "type": 22}]}
0xfddb4 b860 str r0, [r7, #8] 
0xfddb6 2046 mov r0, r4 
0xfddb8 e2f70eed blx #0xe07d8  ; {"target": "0xe07d8", "symbols": [], "plt_slot": "0x189170", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv", "type": 22}]}
0xfddbc 391d adds r1, r7, #4 
0xfddbe 7860 str r0, [r7, #4] 
0xfddc0 07f10800 add.w r0, r7, #8 
0xfddc4 e9f72ced blx #0xe7820  ; {"target": "0xe7820", "symbols": [], "plt_slot": "0x18b5c0", "relocations": [{"name": "_ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_", "type": 22}]}
0xfddc8 0028 cmp r0, #0 
0xfddca ddd1 bne #0xfdd88 
0xfddcc 2046 mov r0, r4 
0xfddce e7f7ace8 blx #0xe4f28  ; {"target": "0xe4f28", "symbols": [], "plt_slot": "0x18a878", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xfddd2 2046 mov r0, r4 
0xfddd4 07f11407 add.w r7, r7, #0x14 
0xfddd8 bd46 mov sp, r7 
0xfddda 90bd pop {r4, r7, pc} 
0xfdddc 2046 mov r0, r4 
0xfddde e7f7a4e8 blx #0xe4f28  ; {"target": "0xe4f28", "symbols": [], "plt_slot": "0x18a878", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xfdde2 e6f790e9 blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
```

### _ZN12SCALARDAEMON16SystemModelGroup11createModelERKNS_11SystemModel17InstanceParameterE (0xfdfcb)
Decoded 78 / 78 bytes.
```text
0xfdfca f0b5 push {r4, r5, r6, r7, lr} 
0xfdfcc 87b0 sub sp, #0x1c 
0xfdfce 0646 mov r6, r0 
0xfdfd0 00af add r7, sp, #0 
0xfdfd2 2820 movs r0, #0x28 
0xfdfd4 0c46 mov r4, r1 
0xfdfd6 e0f78ceb blx #0xde6f0  ; {"target": "0xde6f0", "symbols": [], "plt_slot": "0x1886c4", "relocations": [{"name": "_Znwj", "type": 22}]}
0xfdfda 2146 mov r1, r4 
0xfdfdc 0546 mov r5, r0 
0xfdfde e6f712e8 blx #0xe4004  ; {"target": "0xe4004", "symbols": [], "plt_slot": "0x18a390", "relocations": [{"name": "_ZN12SCALARDAEMON11SystemModelC1ERKNS0_17InstanceParameterE", "type": 22}]}
0xfdfe2 2a46 mov r2, r5 
0xfdfe4 07f11000 add.w r0, r7, #0x10 
0xfdfe8 2168 ldr r1, [r4] 
0xfdfea e6f700ec blx #0xe47ec  ; {"target": "0xe47ec", "symbols": [], "plt_slot": "0x18a620", "relocations": [{"name": "_ZSt9make_pairIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelEESt4pairIT_T0_ES5_S6_", "type": 22}]}
0xfdfee 07f11001 add.w r1, r7, #0x10 
0xfdff2 07f10800 add.w r0, r7, #8 
0xfdff6 e4f762ef blx #0xe2ebc  ; {"target": "0xe2ebc", "symbols": [], "plt_slot": "0x189dfc", "relocations": [{"name": "_ZNSt4pairIKN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelEEC1IS1_S4_EERKS_IT_T0_E", "type": 22}]}
0xfdffa 3846 mov r0, r7 
0xfdffc 3146 mov r1, r6 
0xfdffe 07f10802 add.w r2, r7, #8 
0xfe002 e8f7bcea blx #0xe657c  ; {"target": "0xe657c", "symbols": [], "plt_slot": "0x18afb4", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE6insertERKS8_", "type": 22}]}
0xfe006 07f11c07 add.w r7, r7, #0x1c 
0xfe00a bd46 mov sp, r7 
0xfe00c f0bd pop {r4, r5, r6, r7, pc} 
0xfe00e 2846 mov r0, r5 
0xfe010 e5f7ace9 blx #0xe336c  ; {"target": "0xe336c", "symbols": [], "plt_slot": "0x189f78", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xfe014 e6f776e8 blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
```

### _ZN12SCALARDAEMON16SystemModelGroupC1Ev (0xfe019)
Decoded 64 / 64 bytes.
```text
0xfe018 f8b5 push {r3, r4, r5, r6, r7, lr} 
0xfe01a 00af add r7, sp, #0 
0xfe01c 0c4c ldr r4, [pc, #0x30]  ; literal 0xfe050 = 0x8a5ce
0xfe01e 0646 mov r6, r0 
0xfe020 0025 movs r5, #0 
0xfe022 e8f76eee blx #0xe6d00  ; {"target": "0xe6d00", "symbols": [], "plt_slot": "0x18b224", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEEC1Ev", "type": 22}]}
0xfe026 7c44 add r4, pc 
0xfe028 03e0 b #0xfe032  ; {"target": "0xfe032", "symbols": []}
0xfe02a 3046 mov r0, r6 
0xfe02c e0f7c6ea blx #0xde5bc  ; {"target": "0xde5bc", "symbols": [], "plt_slot": "0x188664", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup11createModelERKNS_11SystemModel17InstanceParameterE", "type": 22}]}
0xfe030 0135 adds r5, #1 
0xfe032 084b ldr r3, [pc, #0x20]  ; literal 0xfe054 = 0x384c
0xfe034 2a01 lsls r2, r5, #4 
0xfe036 e358 ldr r3, [r4, r3] 
0xfe038 d118 adds r1, r2, r3 
0xfe03a d358 ldr r3, [r2, r3] 
0xfe03c b3f1ff3f cmp.w r3, #-1 
0xfe040 f3d1 bne #0xfe02a 
0xfe042 3046 mov r0, r6 
0xfe044 f8bd pop {r3, r4, r5, r6, r7, pc} 
0xfe046 3046 mov r0, r6 
0xfe048 e6f76eef blx #0xe4f28  ; {"target": "0xe4f28", "symbols": [], "plt_slot": "0x18a878", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xfe04c e6f75ae8 blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xfe050 cea5 adr r5, #0x338 
0xfe052 0800 movs r0, r1 
0xfe054 4c38 subs r0, #0x4c 
0xfe056 0000 movs r0, r0 
```

### _ZN12SCALARDAEMON16SystemModelGroupC2Ev (0xfe019)
Decoded 64 / 64 bytes.
```text
0xfe018 f8b5 push {r3, r4, r5, r6, r7, lr} 
0xfe01a 00af add r7, sp, #0 
0xfe01c 0c4c ldr r4, [pc, #0x30]  ; literal 0xfe050 = 0x8a5ce
0xfe01e 0646 mov r6, r0 
0xfe020 0025 movs r5, #0 
0xfe022 e8f76eee blx #0xe6d00  ; {"target": "0xe6d00", "symbols": [], "plt_slot": "0x18b224", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEEC1Ev", "type": 22}]}
0xfe026 7c44 add r4, pc 
0xfe028 03e0 b #0xfe032  ; {"target": "0xfe032", "symbols": []}
0xfe02a 3046 mov r0, r6 
0xfe02c e0f7c6ea blx #0xde5bc  ; {"target": "0xde5bc", "symbols": [], "plt_slot": "0x188664", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup11createModelERKNS_11SystemModel17InstanceParameterE", "type": 22}]}
0xfe030 0135 adds r5, #1 
0xfe032 084b ldr r3, [pc, #0x20]  ; literal 0xfe054 = 0x384c
0xfe034 2a01 lsls r2, r5, #4 
0xfe036 e358 ldr r3, [r4, r3] 
0xfe038 d118 adds r1, r2, r3 
0xfe03a d358 ldr r3, [r2, r3] 
0xfe03c b3f1ff3f cmp.w r3, #-1 
0xfe040 f3d1 bne #0xfe02a 
0xfe042 3046 mov r0, r6 
0xfe044 f8bd pop {r3, r4, r5, r6, r7, pc} 
0xfe046 3046 mov r0, r6 
0xfe048 e6f76eef blx #0xe4f28  ; {"target": "0xe4f28", "symbols": [], "plt_slot": "0x18a878", "relocations": [{"name": "_ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEED1Ev", "type": 22}]}
0xfe04c e6f75ae8 blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xfe050 cea5 adr r5, #0x338 
0xfe052 0800 movs r0, r1 
0xfe054 4c38 subs r0, #0x4c 
0xfe056 0000 movs r0, r0 
```

### _ZNK12SCALARDAEMON11SystemModel12getModelNameEv (0xfeee9)
Decoded 14 / 14 bytes.
```text
0xfeee8 80b5 push {r7, lr} 
0xfeeea 00af add r7, sp, #0 
0xfeeec 4068 ldr r0, [r0, #4] 
0xfeeee bde88040 pop.w {r7, lr} 
0xfeef2 e6f7f3be b.w #0xe5cdc  ; {"target": "0xe5cdc", "symbols": [], "plt_slot": "0x18ace4", "relocations": [{"name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE", "type": 22}]}
```

## Limits
- Linear symbol-bounded decoding may include literal pools or unreachable instructions.
- Direct targets and PLT relocations are static candidates, not runtime call evidence.
- Both libObj and ScalarDaemon hashes are verified.
- Indirect calls and IPC receiver semantics remain unresolved.
