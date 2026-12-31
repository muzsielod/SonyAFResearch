# Probe 38 — model transport and interworking veneer traces

Read-only; both libObj identities verified. Probe 37 identified a Thumb-to-ARM veneer at 0xe3850; this probe resolves its relocation and compares named transport functions. Branch targets are static candidates, not necessarily calls.

## A7: lib/cmn_view_processDataMgr.so
SHA256: `398ebfcd934358281863e284eb403f35730f96c972bb80db1f76d0a7c7b9f55a`

## A7: lib/libScalarDaemon.so
SHA256: `58f28b1f0012a2b444e1d46a2f697412653e6388c66a17b4f5a9077cd29dd09f`

### _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList (0xe5ea1)
Decoded 244 / 244 bytes.
```text
0xe5ea0 334b ldr r3, [pc, #0xcc] 
0xe5ea2 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0xe5ea6 82b0 sub sp, #8 
0xe5ea8 7b44 add r3, pc 
0xe5eaa 8146 mov sb, r0 
0xe5eac 02af add r7, sp, #8 
0xe5eae 0e46 mov r6, r1 
0xe5eb0 4ff4aa70 mov.w r0, #0x154 
0xe5eb4 0021 movs r1, #0 
0xe5eb6 9046 mov r8, r2 
0xe5eb8 0422 movs r2, #4 
0xe5eba 2e4d ldr r5, [pc, #0xb8] 
0xe5ebc fff73aff bl #0xe5d34  ; {"target": "0xe5d34", "symbols": []}
0xe5ec0 edf7b0e9 blx #0xd3224  ; {"target": "0xd3224", "symbols": [], "plt_slot": "0x1c7a7c", "relocations": [{"name": "_ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv", "type": 22}]}
0xe5ec4 7d44 add r5, pc 
0xe5ec6 ebf73ee9 blx #0xd1144  ; {"target": "0xd1144", "symbols": [], "plt_slot": "0x1c6fe0", "relocations": [{"name": "_ZNK12SCALARDAEMON12ScalarDaemon15getSystemObjectEv", "type": 22}]}
0xe5eca 8246 mov sl, r0 
0xe5ecc 1020 movs r0, #0x10 
0xe5ece e3f780ec blx #0xc97d0  ; {"target": "0xc97d0", "symbols": [], "plt_slot": "0x1c4884", "relocations": [{"name": "_Znwj", "type": 22}]}
0xe5ed2 daf10103 rsbs.w r3, sl, #1 
0xe5ed6 4946 mov r1, sb 
0xe5ed8 3246 mov r2, r6 
0xe5eda 38bf it lo 
0xe5edc 0023 movlo r3, #0 
0xe5ede 0446 mov r4, r0 
0xe5ee0 ebf736eb blx #0xd1550  ; {"target": "0xd1550", "symbols": [], "plt_slot": "0x1c7130", "relocations": [{"name": "_ZN5EventC1Emhh", "type": 22}]}
0xe5ee4 44b9 cbnz r4, #0xe5ef8 
0xe5ee6 244b ldr r3, [pc, #0x90] 
0xe5ee8 4ff4aa70 mov.w r0, #0x154 
0xe5eec 2146 mov r1, r4 
0xe5eee 0122 movs r2, #1 
0xe5ef0 7b44 add r3, pc 
0xe5ef2 fff71fff bl #0xe5d34  ; {"target": "0xe5d34", "symbols": []}
0xe5ef6 32e0 b #0xe5f5e  ; {"target": "0xe5f5e", "symbols": []}
0xe5ef8 b8f1000f cmp.w r8, #0 
0xe5efc 03d0 beq #0xe5f06 
0xe5efe 2046 mov r0, r4 
0xe5f00 4146 mov r1, r8 
0xe5f02 e8f728ea blx #0xce354  ; {"target": "0xce354", "symbols": [], "plt_slot": "0x1c60f8", "relocations": [{"name": "_ZN5Event12setParamListEP9ParamList", "type": 22}]}
0xe5f06 1d4b ldr r3, [pc, #0x74] 
0xe5f08 eb58 ldr r3, [r5, r3] 
0xe5f0a 1968 ldr r1, [r3] 
0xe5f0c d1b1 cbz r1, #0xe5f44 
0xe5f0e 2046 mov r0, r4 
0xe5f10 8847 blx r1  ; {}
0xe5f12 022e cmp r6, #2 
0xe5f14 04d0 beq #0xe5f20 
0xe5f16 042e cmp r6, #4 
0xe5f18 05d1 bne #0xe5f26 
0xe5f1a 194b ldr r3, [pc, #0x64] 
0xe5f1c 7b44 add r3, pc 
0xe5f1e 04e0 b #0xe5f2a  ; {"target": "0xe5f2a", "symbols": []}
0xe5f20 184b ldr r3, [pc, #0x60] 
0xe5f22 7b44 add r3, pc 
0xe5f24 01e0 b #0xe5f2a  ; {"target": "0xe5f2a", "symbols": []}
0xe5f26 184b ldr r3, [pc, #0x60] 
0xe5f28 7b44 add r3, pc 
0xe5f2a 0193 str r3, [sp, #4] 
0xe5f2c 4ff4aa70 mov.w r0, #0x154 
0xe5f30 164b ldr r3, [pc, #0x58] 
0xe5f32 0021 movs r1, #0 
0xe5f34 0322 movs r2, #3 
0xe5f36 cdf80090 str.w sb, [sp] 
0xe5f3a 7b44 add r3, pc 
0xe5f3c fff7fafe bl #0xe5d34  ; {"target": "0xe5d34", "symbols": []}
0xe5f40 0020 movs r0, #0 
0xe5f42 0de0 b #0xe5f60  ; {"target": "0xe5f60", "symbols": []}
0xe5f44 124b ldr r3, [pc, #0x48] 
0xe5f46 4ff4aa70 mov.w r0, #0x154 
0xe5f4a 0122 movs r2, #1 
0xe5f4c 7b44 add r3, pc 
0xe5f4e fff7f1fe bl #0xe5d34  ; {"target": "0xe5d34", "symbols": []}
0xe5f52 2046 mov r0, r4 
0xe5f54 e5f7fce9 blx #0xcb350  ; {"target": "0xcb350", "symbols": [], "plt_slot": "0x1c5174", "relocations": [{"name": "_ZN5EventD1Ev", "type": 22}]}
0xe5f58 2046 mov r0, r4 
0xe5f5a e8f772e8 blx #0xce040  ; {"target": "0xce040", "symbols": [], "plt_slot": "0x1c5ff4", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xe5f5e 0120 movs r0, #1 
0xe5f60 bd46 mov sp, r7 
0xe5f62 bde8f087 pop.w {r4, r5, r6, r7, r8, sb, sl, pc} 
0xe5f66 2046 mov r0, r4 
0xe5f68 e8f76ae8 blx #0xce040  ; {"target": "0xce040", "symbols": [], "plt_slot": "0x1c5ff4", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xe5f6c e8f79cee blx #0xceca8  ; {"target": "0xceca8", "symbols": [], "plt_slot": "0x1c63fc", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xe5f70 dc18 adds r4, r3, r3 
0xe5f72 0700 movs r7, r0 
0xe5f74 f4e80d00 ldrd r0, r0, [r4], #0x34 
0xe5f78 d218 adds r2, r2, r3 
0xe5f7a 0700 movs r7, r0 
0xe5f7c 8c37 adds r7, #0x8c 
0xe5f7e 0000 movs r0, r0 
0xe5f80 5c18 adds r4, r3, r1 
0xe5f82 0700 movs r7, r0 
0xe5f84 4918 adds r1, r1, r1 
0xe5f86 0700 movs r7, r0 
0xe5f88 3d18 adds r5, r7, r0 
0xe5f8a 0700 movs r7, r0 
0xe5f8c c718 adds r7, r0, r3 
0xe5f8e 0700 movs r7, r0 
0xe5f90 e518 adds r5, r4, r3 
0xe5f92 0700 movs r7, r0 
```

### _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelInfoENS_9SYS_MODELEiP9ParamListPKS2_ (0xe6111)
Decoded 216 / 216 bytes.
```text
0xe6110 2de9f043 push.w {r4, r5, r6, r7, r8, sb, lr} 
0xe6114 85b0 sub sp, #0x14 
0xe6116 04af add r7, sp, #0x10 
0xe6118 0c46 mov r4, r1 
0xe611a 9046 mov r8, r2 
0xe611c 1e46 mov r6, r3 
0xe611e 0546 mov r5, r0 
0xe6120 e5f7c8ea blx #0xcb6b4  ; {"target": "0xcb6b4", "symbols": [], "plt_slot": "0x1c528c", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_9SYS_MODELE", "type": 22}]}
0xe6124 2b4b ldr r3, [pc, #0xac] 
0xe6126 0021 movs r1, #0 
0xe6128 0422 movs r2, #4 
0xe612a 7b44 add r3, pc 
0xe612c 8de81100 stm.w sp, {r0, r4} 
0xe6130 4ff4aa70 mov.w r0, #0x154 
0xe6134 fff7fefd bl #0xe5d34  ; {"target": "0xe5d34", "symbols": []}
0xe6138 edf774e8 blx #0xd3224  ; {"target": "0xd3224", "symbols": [], "plt_slot": "0x1c7a7c", "relocations": [{"name": "_ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv", "type": 22}]}
0xe613c ebf702e8 blx #0xd1144  ; {"target": "0xd1144", "symbols": [], "plt_slot": "0x1c6fe0", "relocations": [{"name": "_ZNK12SCALARDAEMON12ScalarDaemon15getSystemObjectEv", "type": 22}]}
0xe6140 8146 mov sb, r0 
0xe6142 48b9 cbnz r0, #0xe6158 
0xe6144 244b ldr r3, [pc, #0x90] 
0xe6146 4ff4aa70 mov.w r0, #0x154 
0xe614a 4946 mov r1, sb 
0xe614c 0122 movs r2, #1 
0xe614e 7b44 add r3, pc 
0xe6150 fff7f0fd bl #0xe5d34  ; {"target": "0xe5d34", "symbols": []}
0xe6154 0520 movs r0, #5 
0xe6156 37e0 b #0xe61c8  ; {"target": "0xe61c8", "symbols": []}
0xe6158 2846 mov r0, r5 
0xe615a eaf75eeb blx #0xd0818  ; {"target": "0xd0818", "symbols": [], "plt_slot": "0x1c6ce0", "relocations": [{"name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE", "type": 22}]}
0xe615e 0146 mov r1, r0 
0xe6160 48b9 cbnz r0, #0xe6176 
0xe6162 1e4b ldr r3, [pc, #0x78] 
0xe6164 4ff4aa70 mov.w r0, #0x154 
0xe6168 0122 movs r2, #1 
0xe616a 0095 str r5, [sp] 
0xe616c 7b44 add r3, pc 
0xe616e fff7e1fd bl #0xe5d34  ; {"target": "0xe5d34", "symbols": []}
0xe6172 0220 movs r0, #2 
0xe6174 28e0 b #0xe61c8  ; {"target": "0xe61c8", "symbols": []}
0xe6176 4846 mov r0, sb 
0xe6178 2246 mov r2, r4 
0xe617a 4346 mov r3, r8 
0xe617c 0096 str r6, [sp] 
0xe617e eaf7b4ee blx #0xd0ee8  ; {"target": "0xd0ee8", "symbols": [], "plt_slot": "0x1c6f1c", "relocations": [{"name": "_ZN8ViewBase12getModelInfoEPKciP9ParamListPKS2_", "type": 22}]}
0xe6182 00bb cbnz r0, #0xe61c6 
0xe6184 edf74ee8 blx #0xd3224  ; {"target": "0xd3224", "symbols": [], "plt_slot": "0x1c7a7c", "relocations": [{"name": "_ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv", "type": 22}]}
0xe6188 eaf756e9 blx #0xd0438  ; {"target": "0xd0438", "symbols": [], "plt_slot": "0x1c6ba4", "relocations": [{"name": "_ZNK12SCALARDAEMON12ScalarDaemon19getSystemModelGroupEv", "type": 22}]}
0xe618c 2946 mov r1, r5 
0xe618e 2246 mov r2, r4 
0xe6190 e4f7fcea blx #0xca78c  ; {"target": "0xca78c", "symbols": [], "plt_slot": "0x1c4da0", "relocations": [{"name": "_ZNK12SCALARDAEMON16SystemModelGroup18getSystemModelInfoENS_9SYS_MODELEj", "type": 22}]}
0xe6194 0646 mov r6, r0 
0xe6196 2846 mov r0, r5 
0xe6198 e5f78cea blx #0xcb6b4  ; {"target": "0xcb6b4", "symbols": [], "plt_slot": "0x1c528c", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_9SYS_MODELE", "type": 22}]}
0xe619c 0546 mov r5, r0 
0xe619e 1eb1 cbz r6, #0xe61a8 
0xe61a0 3046 mov r0, r6 
0xe61a2 e7f76ced blx #0xcdc7c  ; {"target": "0xcdc7c", "symbols": [], "plt_slot": "0x1c5ec0", "relocations": [{"name": "_ZNK12SCALARDAEMON15SystemModelInfo7getNameEv", "type": 22}]}
0xe61a6 01e0 b #0xe61ac  ; {"target": "0xe61ac", "symbols": []}
0xe61a8 0d48 ldr r0, [pc, #0x34] 
0xe61aa 7844 add r0, pc 
0xe61ac 0d4b ldr r3, [pc, #0x34] 
0xe61ae 0021 movs r1, #0 
0xe61b0 0190 str r0, [sp, #4] 
0xe61b2 0122 movs r2, #1 
0xe61b4 4ff4aa70 mov.w r0, #0x154 
0xe61b8 7b44 add r3, pc 
0xe61ba 0095 str r5, [sp] 
0xe61bc 0294 str r4, [sp, #8] 
0xe61be fff7b9fd bl #0xe5d34  ; {"target": "0xe5d34", "symbols": []}
0xe61c2 0120 movs r0, #1 
0xe61c4 00e0 b #0xe61c8  ; {"target": "0xe61c8", "symbols": []}
0xe61c6 0020 movs r0, #0 
0xe61c8 07f10407 add.w r7, r7, #4 
0xe61cc bd46 mov sp, r7 
0xe61ce bde8f083 pop.w {r4, r5, r6, r7, r8, sb, pc} 
0xe61d2 00bf nop  
0xe61d4 a918 adds r1, r5, r2 
0xe61d6 0700 movs r7, r0 
0xe61d8 c818 adds r0, r1, r3 
0xe61da 0700 movs r7, r0 
0xe61dc f618 adds r6, r6, r3 
0xe61de 0700 movs r7, r0 
0xe61e0 d2fc0500 ldc2l p0, c0, [r2], {5} 
0xe61e4 f718 adds r7, r6, r3 
0xe61e6 0700 movs r7, r0 
```

### _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE (0xe6d6d)
Decoded 276 / 276 bytes.
```text
0xe6d6c 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0xe6d70 86b0 sub sp, #0x18 
0xe6d72 04af add r7, sp, #0x10 
0xe6d74 0e46 mov r6, r1 
0xe6d76 1546 mov r5, r2 
0xe6d78 8246 mov sl, r0 
0xe6d7a e9f74eed blx #0xd0818  ; {"target": "0xd0818", "symbols": [], "plt_slot": "0x1c6ce0", "relocations": [{"name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE", "type": 22}]}
0xe6d7e 0446 mov r4, r0 
0xe6d80 eaf752e8 blx #0xd0e28  ; {"target": "0xd0e28", "symbols": [], "plt_slot": "0x1c6edc", "relocations": [{"name": "_ZN11IdGenerator3GetEPKc", "type": 22}]}
0xe6d84 3146 mov r1, r6 
0xe6d86 8046 mov r8, r0 
0xe6d88 2046 mov r0, r4 
0xe6d8a e5f76cea blx #0xcc264  ; {"target": "0xcc264", "symbols": [], "plt_slot": "0x1c5654", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm", "type": 22}]}
0xe6d8e 3a4b ldr r3, [pc, #0xe8] 
0xe6d90 0021 movs r1, #0 
0xe6d92 0322 movs r2, #3 
0xe6d94 7b44 add r3, pc 
0xe6d96 8146 mov sb, r0 
0xe6d98 4ff4aa70 mov.w r0, #0x154 
0xe6d9c 8de85002 stm.w sp, {r4, r6, sb} 
0xe6da0 fef7c8ff bl #0xe5d34  ; {"target": "0xe5d34", "symbols": []}
0xe6da4 0024 movs r4, #0 
0xe6da6 0220 movs r0, #2 
0xe6da8 1ffa88f1 uxth.w r1, r8 
0xe6dac b2b2 uxth r2, r6 
0xe6dae 2346 mov r3, r4 
0xe6db0 0094 str r4, [sp] 
0xe6db2 0194 str r4, [sp, #4] 
0xe6db4 e8f734ee blx #0xcfa20  ; {"target": "0xcfa20", "symbols": [], "plt_slot": "0x1c685c", "relocations": [{"name": "_ZN12SCALARDAEMON11LogRecorder10recordLog0Etttttt", "type": 22}]}
0xe6db8 002d cmp r5, #0 
0xe6dba 2dd0 beq #0xe6e18 
0xe6dbc 3c60 str r4, [r7] 
0xe6dbe 1be0 b #0xe6df8  ; {"target": "0xe6df8", "symbols": []}
0xe6dc0 2846 mov r0, r5 
0xe6dc2 2146 mov r1, r4 
0xe6dc4 3a1d adds r2, r7, #4 
0xe6dc6 3b46 mov r3, r7 
0xe6dc8 e6f7b2ec blx #0xcd730  ; {"target": "0xcd730", "symbols": [], "plt_slot": "0x1c5d0c", "relocations": [{"name": "_ZNK12SCALARDAEMON12SysParamList8getParamEjRmRP9ParamBase", "type": 22}]}
0xe6dcc 38b9 cbnz r0, #0xe6dde 
0xe6dce 5046 mov r0, sl 
0xe6dd0 eaf768eb blx #0xd14a4  ; {"target": "0xd14a4", "symbols": [], "plt_slot": "0x1c70f8", "relocations": [{"name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon11getLogPrmIdENS_9SYS_MODELE", "type": 22}]}
0xe6dd4 7968 ldr r1, [r7, #4] 
0xe6dd6 3a68 ldr r2, [r7] 
0xe6dd8 e3f7d8ea blx #0xca38c  ; {"target": "0xca38c", "symbols": [], "plt_slot": "0x1c4c58", "relocations": [{"name": "_ZN12SCALARDAEMON11LogRecorder17recordLogModelPrmEjjP9ParamBase", "type": 22}]}
0xe6ddc 0be0 b #0xe6df6  ; {"target": "0xe6df6", "symbols": []}
0xe6dde e7f79eef blx #0xced1c  ; {"target": "0xced1c", "symbols": [], "plt_slot": "0x1c6420", "relocations": [{"name": "_ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE", "type": 22}]}
0xe6de2 264b ldr r3, [pc, #0x98] 
0xe6de4 0021 movs r1, #0 
0xe6de6 0122 movs r2, #1 
0xe6de8 7b44 add r3, pc 
0xe6dea 0094 str r4, [sp] 
0xe6dec 0190 str r0, [sp, #4] 
0xe6dee 4ff4aa70 mov.w r0, #0x154 
0xe6df2 fef79fff bl #0xe5d34  ; {"target": "0xe5d34", "symbols": []}
0xe6df6 0134 adds r4, #1 
0xe6df8 2846 mov r0, r5 
0xe6dfa eaf75eed blx #0xd18b8  ; {"target": "0xd18b8", "symbols": [], "plt_slot": "0x1c7248", "relocations": [{"name": "_ZNK12SCALARDAEMON12SysParamList7getSizeEv", "type": 22}]}
0xe6dfe 8442 cmp r4, r0 
0xe6e00 ded3 blo #0xe6dc0 
0xe6e02 2846 mov r0, r5 
0xe6e04 e4f74ce8 blx #0xcaea0  ; {"target": "0xcaea0", "symbols": [], "plt_slot": "0x1c4fec", "relocations": [{"name": "_ZN12SCALARDAEMON12SysParamList16deliverParamListEv", "type": 22}]}
0xe6e08 0446 mov r4, r0 
0xe6e0a 2846 mov r0, r5 
0xe6e0c e6f7f4e8 blx #0xccff8  ; {"target": "0xccff8", "symbols": [], "plt_slot": "0x1c5ab4", "relocations": [{"name": "_ZN12SCALARDAEMON12SysParamListD1Ev", "type": 22}]}
0xe6e10 2846 mov r0, r5 
0xe6e12 e7f716e9 blx #0xce040  ; {"target": "0xce040", "symbols": [], "plt_slot": "0x1c5ff4", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xe6e16 06e0 b #0xe6e26  ; {"target": "0xe6e26", "symbols": []}
0xe6e18 0820 movs r0, #8 
0xe6e1a e2f7daec blx #0xc97d0  ; {"target": "0xc97d0", "symbols": [], "plt_slot": "0x1c4884", "relocations": [{"name": "_Znwj", "type": 22}]}
0xe6e1e 0546 mov r5, r0 
0xe6e20 0446 mov r4, r0 
0xe6e22 e3f79aed blx #0xca958  ; {"target": "0xca958", "symbols": [], "plt_slot": "0x1c4e34", "relocations": [{"name": "_ZN9ParamListC1Ev", "type": 22}]}
0xe6e26 1020 movs r0, #0x10 
0xe6e28 e2f7d2ec blx #0xc97d0  ; {"target": "0xc97d0", "symbols": [], "plt_slot": "0x1c4884", "relocations": [{"name": "_Znwj", "type": 22}]}
0xe6e2c 4146 mov r1, r8 
0xe6e2e 0546 mov r5, r0 
0xe6e30 eaf702eb blx #0xd1438  ; {"target": "0xd1438", "symbols": [], "plt_slot": "0x1c70d4", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0xe6e34 2a46 mov r2, r5 
0xe6e36 0721 movs r1, #7 
0xe6e38 2046 mov r0, r4 
0xe6e3a ebf704ea blx #0xd2244  ; {"target": "0xd2244", "symbols": [], "plt_slot": "0x1c7564", "relocations": [{"name": "_ZN9ParamList3addEmP9ParamBase", "type": 22}]}
0xe6e3e 1020 movs r0, #0x10 
0xe6e40 e2f7c6ec blx #0xc97d0  ; {"target": "0xc97d0", "symbols": [], "plt_slot": "0x1c4884", "relocations": [{"name": "_Znwj", "type": 22}]}
0xe6e44 4946 mov r1, sb 
0xe6e46 0546 mov r5, r0 
0xe6e48 eaf7f6ea blx #0xd1438  ; {"target": "0xd1438", "symbols": [], "plt_slot": "0x1c70d4", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0xe6e4c 2046 mov r0, r4 
0xe6e4e 0821 movs r1, #8 
0xe6e50 2a46 mov r2, r5 
0xe6e52 ebf7f8e9 blx #0xd2244  ; {"target": "0xd2244", "symbols": [], "plt_slot": "0x1c7564", "relocations": [{"name": "_ZN9ParamList3addEmP9ParamBase", "type": 22}]}
0xe6e56 0221 movs r1, #2 
0xe6e58 2246 mov r2, r4 
0xe6e5a 0648 ldr r0, [pc, #0x18] 
0xe6e5c ecf776e9 blx #0xd314c  ; {"target": "0xd314c", "symbols": [], "plt_slot": "0x1c7a38", "relocations": [{"name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList", "type": 22}]}
0xe6e60 07f10807 add.w r7, r7, #8 
0xe6e64 bd46 mov sp, r7 
0xe6e66 bde8f087 pop.w {r4, r5, r6, r7, r8, sb, sl, pc} 
0xe6e6a 2846 mov r0, r5 
0xe6e6c e7f7e8e8 blx #0xce040  ; {"target": "0xce040", "symbols": [], "plt_slot": "0x1c5ff4", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xe6e70 e7f71aef blx #0xceca8  ; {"target": "0xceca8", "symbols": [], "plt_slot": "0x1c63fc", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xe6e74 0340 ands r3, r0 
0xe6e76 0011 asrs r0, r0, #4 
0xe6e78 6c13 asrs r4, r5, #0xd 
0xe6e7a 0700 movs r7, r0 
0xe6e7c 5213 asrs r2, r2, #0xd 
0xe6e7e 0700 movs r7, r0 
```

## A7: lib/libObj.so
SHA256: `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`

### _ZN13viewManagerIf12getModelInfoEPKciP9ParamListPKS2_ (0x504b65)
Decoded 72 / 72 bytes.
```text
0x504b64 2de9f043 push.w {r4, r5, r6, r7, r8, sb, lr} 
0x504b68 83b0 sub sp, #0xc 
0x504b6a 0646 mov r6, r0 
0x504b6c 02af add r7, sp, #8 
0x504b6e 1046 mov r0, r2 
0x504b70 0c4c ldr r4, [pc, #0x30] 
0x504b72 8846 mov r8, r1 
0x504b74 1546 mov r5, r2 
0x504b76 9946 mov sb, r3 
0x504b78 8df42ee9 blx #0x191dd8  ; {"target": "0x191dd8", "symbols": [], "plt_slot": "0x13dd394", "relocations": [{"name": "_ZN9ParamList5clearEv", "type": 22}]}
0x504b7c 0a4b ldr r3, [pc, #0x28] 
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
0x504be8 0e4b ldr r3, [pc, #0x38] 
0x504bea 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0x504bee 1446 mov r4, r2 
0x504bf0 0d4a ldr r2, [pc, #0x34] 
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

### _ZN21CmnViewModelIfWrapper19requestModelExecuteEPKcmP9ParamList (0x862215)
Decoded 30 / 30 bytes.
```text
0x862214 2de9f041 push.w {r4, r5, r6, r7, r8, lr} 
0x862218 00af add r7, sp, #0 
0x86221a 0d46 mov r5, r1 
0x86221c 1446 mov r4, r2 
0x86221e 0646 mov r6, r0 
0x862220 2ff5ece0 blx #0x1913fc  ; {"target": "0x1913fc", "symbols": [], "plt_slot": "0x13dd084", "relocations": [{"name": "_ZN9CmnMRUtil11getInstanceEv", "type": 22}]}
0x862224 3146 mov r1, r6 
0x862226 2a46 mov r2, r5 
0x862228 2346 mov r3, r4 
0x86222a bde8f041 pop.w {r4, r5, r6, r7, r8, lr} 
0x86222e e2f77bb9 b.w #0x844528  ; {"target": "0x844528", "symbols": []}
```

### _ZN21CmnViewModelIfWrapper12getModelInfoEPKciP9ParamListPKS2_ (0x862233)
Decoded 40 / 40 bytes.
```text
0x862232 2de9f041 push.w {r4, r5, r6, r7, r8, lr} 
0x862236 82b0 sub sp, #8 
0x862238 0d46 mov r5, r1 
0x86223a 1446 mov r4, r2 
0x86223c 0646 mov r6, r0 
0x86223e 02af add r7, sp, #8 
0x862240 9846 mov r8, r3 
0x862242 2ff5dce0 blx #0x1913fc  ; {"target": "0x1913fc", "symbols": [], "plt_slot": "0x13dd084", "relocations": [{"name": "_ZN9CmnMRUtil11getInstanceEv", "type": 22}]}
0x862246 3146 mov r1, r6 
0x862248 2a46 mov r2, r5 
0x86224a 2346 mov r3, r4 
0x86224c cdf80080 str.w r8, [sp] 
0x862250 e1f7aefd bl #0x843db0  ; {"target": "0x843db0", "symbols": []}
0x862254 bd46 mov sp, r7 
0x862256 bde8f081 pop.w {r4, r5, r6, r7, r8, pc} 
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
0xaf41b6 1549 ldr r1, [pc, #0x54] 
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

## A7S: lib/cmn_view_processDataMgr.so
SHA256: `0a748a0ee455068f02c214e18ea66d84aad43387a95d0d914c4367932fd0aed4`

## A7S: lib/libScalarDaemon.so
SHA256: `9ec2744f6d502ac19e523b97acf94d85433964eb406b015376e29d8f598b9392`

### Probe37 tail veneer relocation: [{"name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE", "type": 22}] (0xe3850)
Decoded 0 / 16 bytes.
```text
```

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
0xf74ec ecf7b0b9 b.w #0xe3850  ; {"target": "0xe3850", "symbols": [], "plt_slot": "0x18a114", "relocations": [{"name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE", "type": 22}]}
0xf74f0 2046 mov r0, r4 
0xf74f2 ebf73cef blx #0xe336c  ; {"target": "0xe336c", "symbols": [], "plt_slot": "0x189f78", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xf74f6 ecf706ee blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
```

### _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList (0xf9919)
Decoded 124 / 124 bytes.
```text
0xf9918 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0xf991c 00af add r7, sp, #0 
0xf991e 8846 mov r8, r1 
0xf9920 1646 mov r6, r2 
0xf9922 8146 mov sb, r0 
0xf9924 eff726e9 blx #0xe8b74  ; {"target": "0xe8b74", "symbols": [], "plt_slot": "0x18bbf0", "relocations": [{"name": "_ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv", "type": 22}]}
0xf9928 ecf75cef blx #0xe67e4  ; {"target": "0xe67e4", "symbols": [], "plt_slot": "0x18b07c", "relocations": [{"name": "_ZNK12SCALARDAEMON12ScalarDaemon15getSystemObjectEv", "type": 22}]}
0xf992c 174d ldr r5, [pc, #0x5c] 
0xf992e 7d44 add r5, pc 
0xf9930 8246 mov sl, r0 
0xf9932 1020 movs r0, #0x10 
0xf9934 e4f7dcee blx #0xde6f0  ; {"target": "0xde6f0", "symbols": [], "plt_slot": "0x1886c4", "relocations": [{"name": "_Znwj", "type": 22}]}
0xf9938 daf10103 rsbs.w r3, sl, #1 
0xf993c 4946 mov r1, sb 
0xf993e 4246 mov r2, r8 
0xf9940 38bf it lo 
0xf9942 0023 movlo r3, #0 
0xf9944 0446 mov r4, r0 
0xf9946 edf77ee9 blx #0xe6c44  ; {"target": "0xe6c44", "symbols": [], "plt_slot": "0x18b1e8", "relocations": [{"name": "_ZN5EventC1Emhh", "type": 22}]}
0xf994a b4b1 cbz r4, #0xf997a 
0xf994c 1eb1 cbz r6, #0xf9956 
0xf994e 2046 mov r0, r4 
0xf9950 3146 mov r1, r6 
0xf9952 e9f7baee blx #0xe36c8  ; {"target": "0xe36c8", "symbols": [], "plt_slot": "0x18a094", "relocations": [{"name": "_ZN5Event12setParamListEP9ParamList", "type": 22}]}
0xf9956 0e4b ldr r3, [pc, #0x38] 
0xf9958 eb58 ldr r3, [r5, r3] 
0xf995a 1b68 ldr r3, [r3] 
0xf995c 23b1 cbz r3, #0xf9968 
0xf995e 2046 mov r0, r4 
0xf9960 9847 blx r3  ; {}
0xf9962 0020 movs r0, #0 
0xf9964 bde8f087 pop.w {r4, r5, r6, r7, r8, sb, sl, pc} 
0xf9968 2046 mov r0, r4 
0xf996a e6f71aed blx #0xe03a0  ; {"target": "0xe03a0", "symbols": [], "plt_slot": "0x189014", "relocations": [{"name": "_ZN5EventD1Ev", "type": 22}]}
0xf996e 2046 mov r0, r4 
0xf9970 e9f7fcec blx #0xe336c  ; {"target": "0xe336c", "symbols": [], "plt_slot": "0x189f78", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xf9974 0120 movs r0, #1 
0xf9976 bde8f087 pop.w {r4, r5, r6, r7, r8, sb, sl, pc} 
0xf997a 0120 movs r0, #1 
0xf997c bde8f087 pop.w {r4, r5, r6, r7, r8, sb, sl, pc} 
0xf9980 2046 mov r0, r4 
0xf9982 e9f7f4ec blx #0xe336c  ; {"target": "0xe336c", "symbols": [], "plt_slot": "0x189f78", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xf9986 eaf7beeb blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xf998a 00bf nop  
0xf998c c6ec0800 stcl p0, c0, [r6], {8} 
0xf9990 343b subs r3, #0x34 
0xf9992 0000 movs r0, r0 
```

### _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelInfoENS_9SYS_MODELEiP9ParamListPKS2_ (0xf9bb5)
Decoded 94 / 94 bytes.
```text
0xf9bb4 2de9f043 push.w {r4, r5, r6, r7, r8, sb, lr} 
0xf9bb8 83b0 sub sp, #0xc 
0xf9bba 02af add r7, sp, #8 
0xf9bbc 0c46 mov r4, r1 
0xf9bbe 1646 mov r6, r2 
0xf9bc0 9946 mov sb, r3 
0xf9bc2 0546 mov r5, r0 
0xf9bc4 eef7d6ef blx #0xe8b74  ; {"target": "0xe8b74", "symbols": [], "plt_slot": "0x18bbf0", "relocations": [{"name": "_ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv", "type": 22}]}
0xf9bc8 ecf70cee blx #0xe67e4  ; {"target": "0xe67e4", "symbols": [], "plt_slot": "0x18b07c", "relocations": [{"name": "_ZNK12SCALARDAEMON12ScalarDaemon15getSystemObjectEv", "type": 22}]}
0xf9bcc 8046 mov r8, r0 
0xf9bce b0b1 cbz r0, #0xf9bfe 
0xf9bd0 2846 mov r0, r5 
0xf9bd2 ecf728e9 blx #0xe5e24  ; {"target": "0xe5e24", "symbols": [], "plt_slot": "0x18ad4c", "relocations": [{"name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE", "type": 22}]}
0xf9bd6 0146 mov r1, r0 
0xf9bd8 98b1 cbz r0, #0xf9c02 
0xf9bda 4046 mov r0, r8 
0xf9bdc 2246 mov r2, r4 
0xf9bde 3346 mov r3, r6 
0xf9be0 cdf80090 str.w sb, [sp] 
0xf9be4 ecf7beec blx #0xe6564  ; {"target": "0xe6564", "symbols": [], "plt_slot": "0x18afac", "relocations": [{"name": "_ZN8ViewBase12getModelInfoEPKciP9ParamListPKS2_", "type": 22}]}
0xf9be8 68b9 cbnz r0, #0xf9c06 
0xf9bea eef7c4ef blx #0xe8b74  ; {"target": "0xe8b74", "symbols": [], "plt_slot": "0x18bbf0", "relocations": [{"name": "_ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv", "type": 22}]}
0xf9bee ebf70aef blx #0xe5a04  ; {"target": "0xe5a04", "symbols": [], "plt_slot": "0x18abfc", "relocations": [{"name": "_ZNK12SCALARDAEMON12ScalarDaemon19getSystemModelGroupEv", "type": 22}]}
0xf9bf2 2946 mov r1, r5 
0xf9bf4 2246 mov r2, r4 
0xf9bf6 e5f798ed blx #0xdf728  ; {"target": "0xdf728", "symbols": [], "plt_slot": "0x188c08", "relocations": [{"name": "_ZNK12SCALARDAEMON16SystemModelGroup18getSystemModelInfoENS_9SYS_MODELEj", "type": 22}]}
0xf9bfa 0120 movs r0, #1 
0xf9bfc 04e0 b #0xf9c08  ; {"target": "0xf9c08", "symbols": []}
0xf9bfe 0520 movs r0, #5 
0xf9c00 02e0 b #0xf9c08  ; {"target": "0xf9c08", "symbols": []}
0xf9c02 0220 movs r0, #2 
0xf9c04 00e0 b #0xf9c08  ; {"target": "0xf9c08", "symbols": []}
0xf9c06 0020 movs r0, #0 
0xf9c08 07f10407 add.w r7, r7, #4 
0xf9c0c bd46 mov sp, r7 
0xf9c0e bde8f083 pop.w {r4, r5, r6, r7, r8, sb, pc} 
```

### _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE (0xfa5f1)
Decoded 220 / 220 bytes.
```text
0xfa5f0 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0xfa5f4 84b0 sub sp, #0x10 
0xfa5f6 02af add r7, sp, #8 
0xfa5f8 1646 mov r6, r2 
0xfa5fa 8946 mov sb, r1 
0xfa5fc 8046 mov r8, r0 
0xfa5fe ebf712ec blx #0xe5e24  ; {"target": "0xe5e24", "symbols": [], "plt_slot": "0x18ad4c", "relocations": [{"name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE", "type": 22}]}
0xfa602 0446 mov r4, r0 
0xfa604 ebf74eef blx #0xe64a4  ; {"target": "0xe64a4", "symbols": [], "plt_slot": "0x18af6c", "relocations": [{"name": "_ZN11IdGenerator3GetEPKc", "type": 22}]}
0xfa608 4946 mov r1, sb 
0xfa60a 0546 mov r5, r0 
0xfa60c 2046 mov r0, r4 
0xfa60e e6f7c0ee blx #0xe1390  ; {"target": "0xe1390", "symbols": [], "plt_slot": "0x18953c", "relocations": [{"name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm", "type": 22}]}
0xfa612 0024 movs r4, #0 
0xfa614 a9b2 uxth r1, r5 
0xfa616 1ffa89f2 uxth.w r2, sb 
0xfa61a 2346 mov r3, r4 
0xfa61c 0094 str r4, [sp] 
0xfa61e 0194 str r4, [sp, #4] 
0xfa620 8246 mov sl, r0 
0xfa622 0220 movs r0, #2 
0xfa624 eaf792ec blx #0xe4f4c  ; {"target": "0xe4f4c", "symbols": [], "plt_slot": "0x18a884", "relocations": [{"name": "_ZN12SCALARDAEMON11LogRecorder10recordLog0Etttttt", "type": 22}]}
0xfa628 06b3 cbz r6, #0xfa66c 
0xfa62a 3c60 str r4, [r7] 
0xfa62c 0ee0 b #0xfa64c  ; {"target": "0xfa64c", "symbols": []}
0xfa62e 3046 mov r0, r6 
0xfa630 2146 mov r1, r4 
0xfa632 3a1d adds r2, r7, #4 
0xfa634 3b46 mov r3, r7 
0xfa636 e8f78ae9 blx #0xe294c  ; {"target": "0xe294c", "symbols": [], "plt_slot": "0x189c3c", "relocations": [{"name": "_ZNK12SCALARDAEMON12SysParamList8getParamEjRmRP9ParamBase", "type": 22}]}
0xfa63a 30b9 cbnz r0, #0xfa64a 
0xfa63c 4046 mov r0, r8 
0xfa63e ecf7a0ea blx #0xe6b80  ; {"target": "0xe6b80", "symbols": [], "plt_slot": "0x18b1a8", "relocations": [{"name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon11getLogPrmIdENS_9SYS_MODELE", "type": 22}]}
0xfa642 7968 ldr r1, [r7, #4] 
0xfa644 3a68 ldr r2, [r7] 
0xfa646 e4f758ee blx #0xdf2f8  ; {"target": "0xdf2f8", "symbols": [], "plt_slot": "0x188ab0", "relocations": [{"name": "_ZN12SCALARDAEMON11LogRecorder17recordLogModelPrmEjjP9ParamBase", "type": 22}]}
0xfa64a 0134 adds r4, #1 
0xfa64c 3046 mov r0, r6 
0xfa64e ecf7d4ec blx #0xe6ff8  ; {"target": "0xe6ff8", "symbols": [], "plt_slot": "0x18b318", "relocations": [{"name": "_ZNK12SCALARDAEMON12SysParamList7getSizeEv", "type": 22}]}
0xfa652 8442 cmp r4, r0 
0xfa654 ebd3 blo #0xfa62e 
0xfa656 3046 mov r0, r6 
0xfa658 e5f728ec blx #0xdfeac  ; {"target": "0xdfeac", "symbols": [], "plt_slot": "0x188e78", "relocations": [{"name": "_ZN12SCALARDAEMON12SysParamList16deliverParamListEv", "type": 22}]}
0xfa65c 0446 mov r4, r0 
0xfa65e 3046 mov r0, r6 
0xfa660 e7f7a4ed blx #0xe21ac  ; {"target": "0xe21ac", "symbols": [], "plt_slot": "0x1899c4", "relocations": [{"name": "_ZN12SCALARDAEMON12SysParamListD1Ev", "type": 22}]}
0xfa664 3046 mov r0, r6 
0xfa666 e8f782ee blx #0xe336c  ; {"target": "0xe336c", "symbols": [], "plt_slot": "0x189f78", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xfa66a 06e0 b #0xfa67a  ; {"target": "0xfa67a", "symbols": []}
0xfa66c 0820 movs r0, #8 
0xfa66e e4f740e8 blx #0xde6f0  ; {"target": "0xde6f0", "symbols": [], "plt_slot": "0x1886c4", "relocations": [{"name": "_Znwj", "type": 22}]}
0xfa672 0646 mov r6, r0 
0xfa674 0446 mov r4, r0 
0xfa676 e5f73ee9 blx #0xdf8f4  ; {"target": "0xdf8f4", "symbols": [], "plt_slot": "0x188c9c", "relocations": [{"name": "_ZN9ParamListC1Ev", "type": 22}]}
0xfa67a 1020 movs r0, #0x10 
0xfa67c e4f738e8 blx #0xde6f0  ; {"target": "0xde6f0", "symbols": [], "plt_slot": "0x1886c4", "relocations": [{"name": "_Znwj", "type": 22}]}
0xfa680 2946 mov r1, r5 
0xfa682 0646 mov r6, r0 
0xfa684 ecf746ea blx #0xe6b14  ; {"target": "0xe6b14", "symbols": [], "plt_slot": "0x18b184", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0xfa688 3246 mov r2, r6 
0xfa68a 0721 movs r1, #7 
0xfa68c 2046 mov r0, r4 
0xfa68e edf7bae9 blx #0xe7a04  ; {"target": "0xe7a04", "symbols": [], "plt_slot": "0x18b65c", "relocations": [{"name": "_ZN9ParamList3addEmP9ParamBase", "type": 22}]}
0xfa692 1020 movs r0, #0x10 
0xfa694 e4f72ce8 blx #0xde6f0  ; {"target": "0xde6f0", "symbols": [], "plt_slot": "0x1886c4", "relocations": [{"name": "_Znwj", "type": 22}]}
0xfa698 5146 mov r1, sl 
0xfa69a 0546 mov r5, r0 
0xfa69c ecf73aea blx #0xe6b14  ; {"target": "0xe6b14", "symbols": [], "plt_slot": "0x18b184", "relocations": [{"name": "_ZN9PrmNumberC1Ei", "type": 22}]}
0xfa6a0 2046 mov r0, r4 
0xfa6a2 0821 movs r1, #8 
0xfa6a4 2a46 mov r2, r5 
0xfa6a6 edf7aee9 blx #0xe7a04  ; {"target": "0xe7a04", "symbols": [], "plt_slot": "0x18b65c", "relocations": [{"name": "_ZN9ParamList3addEmP9ParamBase", "type": 22}]}
0xfa6aa 0221 movs r1, #2 
0xfa6ac 2246 mov r2, r4 
0xfa6ae 0648 ldr r0, [pc, #0x18] 
0xfa6b0 eef7eee9 blx #0xe8a90  ; {"target": "0xe8a90", "symbols": [], "plt_slot": "0x18bba8", "relocations": [{"name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList", "type": 22}]}
0xfa6b4 07f10807 add.w r7, r7, #8 
0xfa6b8 bd46 mov sp, r7 
0xfa6ba bde8f087 pop.w {r4, r5, r6, r7, r8, sb, sl, pc} 
0xfa6be 3046 mov r0, r6 
0xfa6c0 e8f754ee blx #0xe336c  ; {"target": "0xe336c", "symbols": [], "plt_slot": "0x189f78", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0xfa6c4 e9f71eed blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
0xfa6c8 0340 ands r3, r0 
0xfa6ca 0011 asrs r0, r0, #4 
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
0x101a1e 00e0 b #0x101a22  ; {"target": "0x101a22", "symbols": []}
0x101a20 3446 mov r4, r6 
0x101a22 2046 mov r0, r4 
0x101a24 07f10c07 add.w r7, r7, #0xc 
0x101a28 bd46 mov sp, r7 
0x101a2a f0bd pop {r4, r5, r6, r7, pc} 
0x101a2c 2046 mov r0, r4 
0x101a2e e1f79eec blx #0xe336c  ; {"target": "0xe336c", "symbols": [], "plt_slot": "0x189f78", "relocations": [{"name": "_ZdlPv", "type": 22}]}
0x101a32 e2f768eb blx #0xe4104  ; {"target": "0xe4104", "symbols": [], "plt_slot": "0x18a3e4", "relocations": [{"name": "__cxa_end_cleanup", "type": 22}]}
```

## A7S: lib/libObj.so
SHA256: `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`

### _ZN13viewManagerIf12getModelInfoEPKciP9ParamListPKS2_ (0x3935e9)
Decoded 72 / 72 bytes.
```text
0x3935e8 2de9f043 push.w {r4, r5, r6, r7, r8, sb, lr} 
0x3935ec 83b0 sub sp, #0xc 
0x3935ee 0646 mov r6, r0 
0x3935f0 02af add r7, sp, #8 
0x3935f2 1046 mov r0, r2 
0x3935f4 0c4c ldr r4, [pc, #0x30] 
0x3935f6 8846 mov r8, r1 
0x3935f8 1546 mov r5, r2 
0x3935fa 9946 mov sb, r3 
0x3935fc 4df504e9 blx #0xe0808  ; {"target": "0xe0808", "symbols": [], "plt_slot": "0xefbb6c", "relocations": [{"name": "_ZN9ParamList5clearEv", "type": 22}]}
0x393600 0a4b ldr r3, [pc, #0x28] 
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
0x39366c 0e4b ldr r3, [pc, #0x38] 
0x39366e 2de9f047 push.w {r4, r5, r6, r7, r8, sb, sl, lr} 
0x393672 1446 mov r4, r2 
0x393674 0d4a ldr r2, [pc, #0x34] 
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
0x72dad2 1549 ldr r1, [pc, #0x54] 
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
