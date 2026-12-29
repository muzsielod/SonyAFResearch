# Sony A7 / A7 II model-event and focus registration trace

Read-only ARM ELF analysis. Firmware is not modified.

Model/event pair under investigation: SYS_MODEL `2`, local event ID `13`.

## Interpretation guardrails

- The model-name switch result identifies the string used to key model-local event registration/lookup.
- The event ID is model-local; it is not automatically the same as an SD_EVENT_ID or a CameraEx message ID.
- Dynamic relocations show symbol references and callback descriptor layout, but runtime registration still depends on constructors/initialization paths.
- Missing symbols do not prove missing functionality if a build strips or renames the equivalent.

## A7

ELF: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libScalarDaemon.so`

Function symbols: `5712`; relocations: `11121`; decoded ARM PLT stubs: `3248`.

### SYS_MODEL -> model name (SystemModelGroup)

```json
{
  "function": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE",
  "function_address": "0x000E9F60",
  "enum_value": 2,
  "branch_table_kind": "tbb",
  "branch_table_address": "0x000E9F6A",
  "table_base": "0x000E9F6E",
  "table_entry_address": "0x000E9F70",
  "table_entry_value": "0x10",
  "branch_target": "0x000E9F8E",
  "case_disassembly": [
    "0x000E9F8E: ldr      r0, [pc, #0xac]",
    "0x000E9F90: add      r0, pc",
    "0x000E9F92: b        #0xea034",
    "0x000E9F94: ldr      r0, [pc, #0xa8]",
    "0x000E9F96: add      r0, pc",
    "0x000E9F98: b        #0xea034",
    "0x000E9F9A: ldr      r0, [pc, #0xa8]",
    "0x000E9F9C: add      r0, pc"
  ],
  "literal_address": "0x000EA03C",
  "literal_delta": "0x0006EDCF",
  "add_pc_address": "0x000E9F90",
  "string_address": "0x00158D63",
  "model_name": "model/SCALAR_CAMERA"
}
```

### SYS_MODEL -> model name (SystemEventIssuerCommon)

```json
{
  "error": "no TBB/TBH switch found",
  "preview": [
    "0x000E6030: push {r7, lr}",
    "0x000E6032: add r7, sp, #0",
    "0x000E6034: pop.w {r7, lr}",
    "0x000E6038: b.w #0xd06f8"
  ]
}
```

### Stop-tracking call target at 0x11B128

```text
None
```

### Key function disassembly

#### `_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm` @ `0x000D6694` (56 bytes)

```asm
0x000D6694: ldr       r3, [pc, #0x28]
0x000D6696: ldr       r2, [pc, #0x2c]
0x000D6698: add       r3, pc
0x000D669A: push      {r7, lr}
0x000D669C: add       r7, sp, #0
0x000D669E: ldr       r3, [r3, r2]
0x000D66A0: ldr       r3, [r3]
0x000D66A2: cbnz      r3, #0xd66ba
0x000D66A4: mov       r1, r3
0x000D66A6: ldr       r3, [pc, #0x20]
0x000D66A8: mov.w     r0, #0x154
0x000D66AC: movs      r2, #1
0x000D66AE: add       r3, pc
0x000D66B0: bl        #0xd65a4
0x000D66B4: mov.w     r0, #-1
0x000D66B8: pop       {r7, pc}
0x000D66BA: blx       r3
0x000D66BC: pop       {r7, pc}
0x000D66BE: nop
0x000D66C0: b         #0xd6904
0x000D66C2: movs      r6, r1
0x000D66C4: subs      r2, #0x88
0x000D66C6: movs      r0, r0
0x000D66C8: strh      r6, [r1, r0]
0x000D66CA: movs      r6, r0
```

#### `_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdENS_9SYS_MODELEm` @ `0x000D66CC` (20 bytes)

```asm
0x000D66CC: push      {r4, r5, r7, lr}
0x000D66CE: add       r7, sp, #0
0x000D66D0: mov       r4, r1
0x000D66D2: blx       #0xd06fc ; PLT -> _ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE [GOT 0x001C6C84]
0x000D66D6: mov       r1, r4
0x000D66D8: pop.w     {r4, r5, r7, lr}
0x000D66DC: b.w       #0xcc260 ; Thumb->ARM veneer -> PLT -> _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm [stub 0x000CC264, GOT 0x001C5654]
```

#### `_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE` @ `0x000E6030` (12 bytes)

```asm
0x000E6030: push      {r7, lr}
0x000E6032: add       r7, sp, #0
0x000E6034: pop.w     {r7, lr}
0x000E6038: b.w       #0xd06f8 ; Thumb->ARM veneer -> PLT -> _ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE [stub 0x000D06FC, GOT 0x001C6C84]
```

#### `_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE` @ `0x000E6D6C` (276 bytes)

```asm
0x000E6D6C: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x000E6D70: sub       sp, #0x18
0x000E6D72: add       r7, sp, #0x10
0x000E6D74: mov       r6, r1
0x000E6D76: mov       r5, r2
0x000E6D78: mov       sl, r0
0x000E6D7A: blx       #0xd0818 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE [GOT 0x001C6CE0]
0x000E6D7E: mov       r4, r0
0x000E6D80: blx       #0xd0e28 ; PLT -> _ZN11IdGenerator3GetEPKc [GOT 0x001C6EDC]
0x000E6D84: mov       r1, r6
0x000E6D86: mov       r8, r0
0x000E6D88: mov       r0, r4
0x000E6D8A: blx       #0xcc264 ; PLT -> _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm [GOT 0x001C5654]
0x000E6D8E: ldr       r3, [pc, #0xe8]
0x000E6D90: movs      r1, #0
0x000E6D92: movs      r2, #3
0x000E6D94: add       r3, pc
0x000E6D96: mov       sb, r0
0x000E6D98: mov.w     r0, #0x154
0x000E6D9C: stm.w     sp, {r4, r6, sb}
0x000E6DA0: bl        #0xe5d34
0x000E6DA4: movs      r4, #0
0x000E6DA6: movs      r0, #2
0x000E6DA8: uxth.w    r1, r8
0x000E6DAC: uxth      r2, r6
0x000E6DAE: mov       r3, r4
0x000E6DB0: str       r4, [sp]
0x000E6DB2: str       r4, [sp, #4]
0x000E6DB4: blx       #0xcfa20 ; PLT -> _ZN12SCALARDAEMON11LogRecorder10recordLog0Etttttt [GOT 0x001C685C]
0x000E6DB8: cmp       r5, #0
0x000E6DBA: beq       #0xe6e18
0x000E6DBC: str       r4, [r7]
0x000E6DBE: b         #0xe6df8
0x000E6DC0: mov       r0, r5
0x000E6DC2: mov       r1, r4
0x000E6DC4: adds      r2, r7, #4
0x000E6DC6: mov       r3, r7
0x000E6DC8: blx       #0xcd730 ; PLT -> _ZNK12SCALARDAEMON12SysParamList8getParamEjRmRP9ParamBase [GOT 0x001C5D0C]
0x000E6DCC: cbnz      r0, #0xe6dde
0x000E6DCE: mov       r0, sl
0x000E6DD0: blx       #0xd14a4 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon11getLogPrmIdENS_9SYS_MODELE [GOT 0x001C70F8]
0x000E6DD4: ldr       r1, [r7, #4]
0x000E6DD6: ldr       r2, [r7]
0x000E6DD8: blx       #0xca38c ; PLT -> _ZN12SCALARDAEMON11LogRecorder17recordLogModelPrmEjjP9ParamBase [GOT 0x001C4C58]
0x000E6DDC: b         #0xe6df6
0x000E6DDE: blx       #0xced1c ; PLT -> _ZN12SCALARDAEMON9getStringENS_10SD_RETCODEE [GOT 0x001C6420]
0x000E6DE2: ldr       r3, [pc, #0x98]
0x000E6DE4: movs      r1, #0
0x000E6DE6: movs      r2, #1
0x000E6DE8: add       r3, pc
0x000E6DEA: str       r4, [sp]
0x000E6DEC: str       r0, [sp, #4]
0x000E6DEE: mov.w     r0, #0x154
0x000E6DF2: bl        #0xe5d34
0x000E6DF6: adds      r4, #1
0x000E6DF8: mov       r0, r5
0x000E6DFA: blx       #0xd18b8 ; PLT -> _ZNK12SCALARDAEMON12SysParamList7getSizeEv [GOT 0x001C7248]
0x000E6DFE: cmp       r4, r0
0x000E6E00: blo       #0xe6dc0
0x000E6E02: mov       r0, r5
0x000E6E04: blx       #0xcaea0 ; PLT -> _ZN12SCALARDAEMON12SysParamList16deliverParamListEv [GOT 0x001C4FEC]
0x000E6E08: mov       r4, r0
0x000E6E0A: mov       r0, r5
0x000E6E0C: blx       #0xccff8 ; PLT -> _ZN12SCALARDAEMON12SysParamListD1Ev [GOT 0x001C5AB4]
0x000E6E10: mov       r0, r5
0x000E6E12: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E6E16: b         #0xe6e26
0x000E6E18: movs      r0, #8
0x000E6E1A: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E6E1E: mov       r5, r0
0x000E6E20: mov       r4, r0
0x000E6E22: blx       #0xca958 ; PLT -> _ZN9ParamListC1Ev [GOT 0x001C4E34]
0x000E6E26: movs      r0, #0x10
0x000E6E28: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E6E2C: mov       r1, r8
0x000E6E2E: mov       r5, r0
0x000E6E30: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E6E34: mov       r2, r5
0x000E6E36: movs      r1, #7
0x000E6E38: mov       r0, r4
0x000E6E3A: blx       #0xd2244 ; PLT -> _ZN9ParamList3addEmP9ParamBase [GOT 0x001C7564]
0x000E6E3E: movs      r0, #0x10
0x000E6E40: blx       #0xc97d0 ; PLT -> _Znwj [GOT 0x001C4884]
0x000E6E44: mov       r1, sb
0x000E6E46: mov       r5, r0
0x000E6E48: blx       #0xd1438 ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001C70D4]
0x000E6E4C: mov       r0, r4
0x000E6E4E: movs      r1, #8
0x000E6E50: mov       r2, r5
0x000E6E52: blx       #0xd2244 ; PLT -> _ZN9ParamList3addEmP9ParamBase [GOT 0x001C7564]
0x000E6E56: movs      r1, #2
0x000E6E58: mov       r2, r4
0x000E6E5A: ldr       r0, [pc, #0x18]
0x000E6E5C: blx       #0xd314c ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList [GOT 0x001C7A38]
0x000E6E60: add.w     r7, r7, #8
0x000E6E64: mov       sp, r7
0x000E6E66: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x000E6E6A: mov       r0, r5
0x000E6E6C: blx       #0xce040 ; PLT -> _ZdlPv [GOT 0x001C5FF4]
0x000E6E70: blx       #0xceca8 ; PLT -> __cxa_end_cleanup [GOT 0x001C63FC]
0x000E6E74: ands      r3, r0
0x000E6E76: asrs      r0, r0, #4
0x000E6E78: asrs      r4, r5, #0xd
0x000E6E7A: movs      r7, r0
0x000E6E7C: asrs      r2, r2, #0xd
0x000E6E7E: movs      r7, r0
```

#### `_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE` @ `0x000E9F60` (324 bytes)

```asm
0x000E9F60: push      {r7, lr}
0x000E9F62: sub       sp, #8
0x000E9F64: add       r7, sp, #8
0x000E9F66: cmp       r0, #0x18
0x000E9F68: bhi       #0xea018
0x000E9F6A: tbb       [pc, r0]
0x000E9F6E: str       r5, [r1, #0x10]
0x000E9F70: asrs      r0, r2, #0xc
0x000E9F72: adds      r6, r2, r4
0x000E9F74: movs      r5, #0x1c
0x000E9F76: movs      r2, #0x1f
0x000E9F78: cmp       r3, #0x28
0x000E9F7A: adds      r1, #0x2e
0x000E9F7C: adds      r7, #0x34
0x000E9F7E: subs      r5, #0x3a
0x000E9F80: muls      r0, r0, r0
0x000E9F82: ldr       r1, [pc, #0x118]
0x000E9F84: ldr       r7, [pc, #0x130]
0x000E9F86: lsls      r2, r2, #1
0x000E9F88: ldr       r0, [pc, #0xac]
0x000E9F8A: add       r0, pc
0x000E9F8C: b         #0xea034
0x000E9F8E: ldr       r0, [pc, #0xac]
0x000E9F90: add       r0, pc
0x000E9F92: b         #0xea034
0x000E9F94: ldr       r0, [pc, #0xa8]
0x000E9F96: add       r0, pc
0x000E9F98: b         #0xea034
0x000E9F9A: ldr       r0, [pc, #0xa8]
0x000E9F9C: add       r0, pc
0x000E9F9E: b         #0xea034
0x000E9FA0: ldr       r0, [pc, #0xa4]
0x000E9FA2: add       r0, pc
0x000E9FA4: b         #0xea034
0x000E9FA6: ldr       r0, [pc, #0xa4]
0x000E9FA8: add       r0, pc
0x000E9FAA: b         #0xea034
0x000E9FAC: ldr       r0, [pc, #0xa0]
0x000E9FAE: add       r0, pc
0x000E9FB0: b         #0xea034
0x000E9FB2: ldr       r0, [pc, #0xa0]
0x000E9FB4: add       r0, pc
0x000E9FB6: b         #0xea034
0x000E9FB8: ldr       r0, [pc, #0x9c]
0x000E9FBA: add       r0, pc
0x000E9FBC: b         #0xea034
0x000E9FBE: ldr       r0, [pc, #0x9c]
0x000E9FC0: add       r0, pc
0x000E9FC2: b         #0xea034
0x000E9FC4: ldr       r0, [pc, #0x98]
0x000E9FC6: add       r0, pc
0x000E9FC8: b         #0xea034
0x000E9FCA: ldr       r0, [pc, #0x98]
0x000E9FCC: add       r0, pc
0x000E9FCE: b         #0xea034
0x000E9FD0: ldr       r0, [pc, #0x94]
0x000E9FD2: add       r0, pc
0x000E9FD4: b         #0xea034
0x000E9FD6: ldr       r0, [pc, #0x94]
0x000E9FD8: add       r0, pc
0x000E9FDA: b         #0xea034
0x000E9FDC: ldr       r0, [pc, #0x90]
0x000E9FDE: add       r0, pc
0x000E9FE0: b         #0xea034
0x000E9FE2: ldr       r0, [pc, #0x90]
0x000E9FE4: add       r0, pc
0x000E9FE6: b         #0xea034
0x000E9FE8: ldr       r0, [pc, #0x8c]
0x000E9FEA: add       r0, pc
0x000E9FEC: b         #0xea034
0x000E9FEE: ldr       r0, [pc, #0x8c]
0x000E9FF0: add       r0, pc
0x000E9FF2: b         #0xea034
0x000E9FF4: ldr       r0, [pc, #0x88]
0x000E9FF6: add       r0, pc
0x000E9FF8: b         #0xea034
0x000E9FFA: ldr       r0, [pc, #0x88]
0x000E9FFC: add       r0, pc
0x000E9FFE: b         #0xea034
0x000EA000: ldr       r0, [pc, #0x84]
0x000EA002: add       r0, pc
0x000EA004: b         #0xea034
0x000EA006: ldr       r0, [pc, #0x84]
0x000EA008: add       r0, pc
0x000EA00A: b         #0xea034
0x000EA00C: ldr       r0, [pc, #0x80]
0x000EA00E: add       r0, pc
0x000EA010: b         #0xea034
0x000EA012: ldr       r0, [pc, #0x80]
0x000EA014: add       r0, pc
0x000EA016: b         #0xea034
0x000EA018: ldr       r3, [pc, #0x7c]
0x000EA01A: movs      r1, #0
0x000EA01C: str       r0, [sp]
0x000EA01E: movs      r2, #1
0x000EA020: mov.w     r0, #0x154
0x000EA024: add       r3, pc
0x000EA026: bl        #0xe9e04
0x000EA02A: ldr       r0, [pc, #0x70]
0x000EA02C: add       r0, pc
0x000EA02E: b         #0xea034
0x000EA030: ldr       r0, [pc, #0x6c]
0x000EA032: add       r0, pc
0x000EA034: mov       sp, r7
0x000EA036: pop       {r7, pc}
0x000EA038: ldc       p0, c0, [fp, #0x18]!
0x000EA03C: stcl      p0, c0, [pc, #0x18]
0x000EA040: ldcl      p0, c0, [sp, #0x18]
0x000EA044: stcl      p0, c0, [lr, #0x18]!
0x000EA048: cdp       p0, #0, c0, c5, c6, #0
0x000EA04C: cdp       p0, #0, c0, c15, c6, #0
0x000EA050: cdp       p0, #1, c0, c4, c6, #0
0x000EA054: cdp       p0, #1, c0, c8, c6, #0
0x000EA058: cdp       p0, #1, c0, c12, c6, #0
0x000EA05C: cdp       p0, #2, c0, c5, c6, #0
0x000EA060: cdp       p0, #2, c0, c11, c6, #0
0x000EA064: cdp       p0, #3, c0, c5, c6, #0
0x000EA068: cdp       p0, #3, c0, c13, c6, #0
0x000EA06C: cdp       p0, #4, c0, c7, c6, #0
0x000EA070: cdp       p0, #5, c0, c3, c6, #0
0x000EA074: cdp       p0, #5, c0, c9, c6, #0
0x000EA078: cdp       p0, #6, c0, c5, c6, #0
0x000EA07C: cdp       p0, #7, c0, c1, c6, #0
0x000EA080: cdp       p0, #7, c0, c6, c6, #0
0x000EA084: cdp       p0, #8, c0, c10, c6, #0
0x000EA088: cdp       p0, #9, c0, c5, c6, #0
0x000EA08C: cdp       p0, #0xa, c0, c10, c6, #0
0x000EA090: cdp       p0, #0xb, c0, c11, c6, #0
0x000EA094: cdp       p0, #0xc, c0, c1, c6, #0
0x000EA098: cdp       p0, #0xb, c0, c11, c6, #0
0x000EA09C: cmp       r3, #0x81
0x000EA09E: movs      r2, r1
0x000EA0A0: stc       p0, c0, [r0, #-0x18]!
```

#### `_ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv` @ `0x000EA290` (236 bytes)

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
0x000EA2A8: blx       #0xd3224 ; PLT -> _ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv [GOT 0x001C7A7C]
0x000EA2AC: blx       #0xd0ec4 ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv [GOT 0x001C6F10]
0x000EA2B0: mov       r1, r0
0x000EA2B2: cbz       r0, #0xea2be
0x000EA2B4: blx       #0xd1840 ; PLT -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv [GOT 0x001C7220]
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
0x000EA2D4: blx       #0xce7bc ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C6264]
0x000EA2D8: movs      r2, #0x11
0x000EA2DA: movs      r3, #0
0x000EA2DC: mov       r0, r4
0x000EA2DE: ldr       r1, [pc, #0x84]
0x000EA2E0: blx       #0xce7bc ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C6264]
0x000EA2E4: movs      r2, #0x1e
0x000EA2E6: movs      r3, #0
0x000EA2E8: mov       r0, r4
0x000EA2EA: ldr       r1, [pc, #0x7c]
0x000EA2EC: blx       #0xce7bc ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C6264]
0x000EA2F0: movs      r3, #0
0x000EA2F2: mov       r0, r4
0x000EA2F4: str       r3, [sp]
0x000EA2F6: ldr       r1, [pc, #0x70]
0x000EA2F8: movs      r2, #1
0x000EA2FA: adds      r3, #0x1f
0x000EA2FC: blx       #0xca8ac ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C4DFC]
0x000EA300: b         #0xea312
0x000EA302: ldr       r3, [pc, #0x70]
0x000EA304: mov.w     r0, #0x154
0x000EA308: movs      r1, #0
0x000EA30A: movs      r2, #1
0x000EA30C: add       r3, pc
0x000EA30E: bl        #0xe9e04
0x000EA312: adds      r0, r7, #4
0x000EA314: blx       #0xce6f4 ; PLT -> _ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev [GOT 0x001C6224]
0x000EA318: mov       r0, r5
0x000EA31A: blx       #0xcd230 ; PLT -> _ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv [GOT 0x001C5B6C]
0x000EA31E: str       r0, [r7, #4]
0x000EA320: b         #0xea334
0x000EA322: adds      r0, r7, #4
0x000EA324: blx       #0xccd2c ; PLT -> _ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv [GOT 0x001C59D0]
0x000EA328: ldr       r0, [r0, #4]
0x000EA32A: blx       #0xd1028 ; PLT -> _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv [GOT 0x001C6F84]
0x000EA32E: adds      r0, r7, #4
0x000EA330: blx       #0xd2df8 ; PLT -> _ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv [GOT 0x001C7928]
0x000EA334: mov       r0, r5
0x000EA336: blx       #0xcb754 ; PLT -> _ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv [GOT 0x001C52C0]
0x000EA33A: mov       r1, r7
0x000EA33C: str       r0, [r7]
0x000EA33E: adds      r0, r7, #4
0x000EA340: blx       #0xd2088 ; PLT -> _ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_ [GOT 0x001C74D4]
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

#### `_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv` @ `0x000EABD0` (140 bytes)

```asm
0x000EABD0: push      {r4, r5, r6, r7, lr}
0x000EABD2: sub       sp, #0xc
0x000EABD4: mov       r4, r0
0x000EABD6: add       r7, sp, #8
0x000EABD8: ldr       r0, [r0, #4]
0x000EABDA: blx       #0xd0114 ; PLT -> _ZNK12SCALARDAEMON11SystemModel12getModelNameEv [GOT 0x001C6A9C]
0x000EABDE: ldr       r3, [pc, #0x70]
0x000EABE0: movs      r1, #0
0x000EABE2: movs      r2, #4
0x000EABE4: add       r3, pc
0x000EABE6: str       r0, [sp]
0x000EABE8: mov       r5, r0
0x000EABEA: mov.w     r0, #0x154
0x000EABEE: bl        #0xeaaac
0x000EABF2: blx       #0xd3224 ; PLT -> _ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv [GOT 0x001C7A7C]
0x000EABF6: blx       #0xd0ec4 ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv [GOT 0x001C6F10]
0x000EABFA: mov       r1, r0
0x000EABFC: cbz       r0, #0xeac08
0x000EABFE: blx       #0xd1840 ; PLT -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv [GOT 0x001C7220]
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
0x000EAC1A: blx       #0xcfcc0 ; PLT -> _ZNK12SCALARDAEMON11SystemModel15getLocalEventIdEv [GOT 0x001C6934]
0x000EAC1E: ldr       r3, [r4, #0x14]
0x000EAC20: mov       r1, r5
0x000EAC22: stm.w     sp, {r3, r4}
0x000EAC26: ldr       r3, [r4, #8]
0x000EAC28: mov       r2, r0
0x000EAC2A: mov       r0, r6
0x000EAC2C: blx       #0xd089c ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001C6D0C]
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

### Focus callback descriptor objects

```json
[
  {
    "name": "_ZN12SCALARDAEMON29CameraEventFocusModeEventListE",
    "address": "0x001D1FA4",
    "size": 8,
    "section": ".data",
    "bytes": "03 12 00 00 ff ff ff ff 03 12 00 00 ff ff ff ff 19 00 00 00 ff ff ff ff 33 13 00 00 00 00 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE",
    "address": "0x001D1FAC",
    "size": 8,
    "section": ".data",
    "bytes": "03 12 00 00 ff ff ff ff 19 00 00 00 ff ff ff ff 33 13 00 00 00 00 00 00 19 13 00 00 00 00 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE",
    "address": "0x001D2008",
    "size": 12,
    "section": ".data",
    "bytes": "01 13 00 00 01 20 00 00 ff ff ff ff 02 00 00 00 ff ff ff ff 00 14 00 00 ff ff ff ff 2f 12 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE",
    "address": "0x001D202C",
    "size": 44,
    "section": ".data",
    "bytes": "e8 12 00 00 e5 12 00 00 34 12 00 00 3c 12 00 00 a0 12 00 00 13 13 00 00 00 16 00 00 eb 12 00 00 0d 1f 00 00 13 1f 00 00 00 00 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON25CameraEventFocusParamListE",
    "address": "0x001D20FC",
    "size": 12,
    "section": ".data",
    "bytes": "01 13 00 00 01 1e 00 00 00 00 00 00 1f 12 00 00 02 00 00 00 ff ff ff ff 42 13 00 00 00 00 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE",
    "address": "0x001D2124",
    "size": 12,
    "section": ".data",
    "bytes": "1a 13 00 00 02 00 00 00 ff ff ff ff bb 12 00 00 00 00 00 00 9f 12 00 00 4b 13 00 00 46 13 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE",
    "address": "0x001D219C",
    "size": 12,
    "section": ".data",
    "bytes": "02 00 00 00 05 f0 00 00 ff ff ff ff c3 12 00 00 00 00 00 00 02 00 00 00 ff ff ff ff 34 12 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE",
    "address": "0x001D21B8",
    "size": 12,
    "section": ".data",
    "bytes": "34 12 00 00 3c 12 00 00 00 00 00 00 02 00 00 00 ff ff ff ff 01 13 00 00 01 1e 00 00 00 00 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON30CameraEventFocusStartParamListE",
    "address": "0x001D21CC",
    "size": 12,
    "section": ".data",
    "bytes": "01 13 00 00 01 1e 00 00 00 00 00 00 08 17 00 00 00 18 00 00 ff ff ff ff ed 12 00 00 00 00 00 00",
    "nearby_relocations": []
  }
]
```

### Focus callback relocations

```json
[
  {
    "section": ".rel.dyn",
    "index": 7678,
    "offset": "0x001D22B0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON26CameraEventFocusModeInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 7679,
    "offset": "0x001D22B4",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON29CameraEventFocusModeEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7680,
    "offset": "0x001D22B8",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7681,
    "offset": "0x001D22D0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventAutoFocusModeInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 7682,
    "offset": "0x001D22D4",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7683,
    "offset": "0x001D22D8",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7696,
    "offset": "0x001D239C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7697,
    "offset": "0x001D23A0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7738,
    "offset": "0x001D2610",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON25CameraEventFocusParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7739,
    "offset": "0x001D2614",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7756,
    "offset": "0x001D270C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventFocusStartParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7757,
    "offset": "0x001D2710",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7758,
    "offset": "0x001D2720",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7759,
    "offset": "0x001D2724",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7802,
    "offset": "0x001D28FC",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7803,
    "offset": "0x001D2900",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7846,
    "offset": "0x001D2AA0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7847,
    "offset": "0x001D2AA4",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7848,
    "offset": "0x001D2AA8",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7849,
    "offset": "0x001D2AAC",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  }
]
```

### Relevant model/event PLT imports

```json
[
  {
    "stub": "0x000C9CE4",
    "got": "0x001C4A2C",
    "symbol": "_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList"
  },
  {
    "stub": "0x000CA8AC",
    "got": "0x001C4DFC",
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "stub": "0x000CC264",
    "got": "0x001C5654",
    "symbol": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm"
  },
  {
    "stub": "0x000CE4C8",
    "got": "0x001C6170",
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE"
  },
  {
    "stub": "0x000CE7BC",
    "got": "0x001C6264",
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "stub": "0x000CF78C",
    "got": "0x001C6784",
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "stub": "0x000D0114",
    "got": "0x001C6A9C",
    "symbol": "_ZNK12SCALARDAEMON11SystemModel12getModelNameEv"
  },
  {
    "stub": "0x000D0374",
    "got": "0x001C6B64",
    "symbol": "_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event"
  },
  {
    "stub": "0x000D06FC",
    "got": "0x001C6C84",
    "symbol": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE"
  },
  {
    "stub": "0x000D0818",
    "got": "0x001C6CE0",
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE"
  },
  {
    "stub": "0x000D089C",
    "got": "0x001C6D0C",
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "stub": "0x000D2180",
    "got": "0x001C7524",
    "symbol": "_ZNK12SCALARDAEMON27CameraSettingParameterEntry12getModelNameEv"
  },
  {
    "stub": "0x000D314C",
    "got": "0x001C7A38",
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList"
  }
]
```

### Focus-related strings

```json
[
  {
    "address": "0x0013B5AE",
    "value": "==================== SDCom Event ====================",
    "section": ".rodata"
  },
  {
    "address": "0x0013CD8D",
    "value": "SDEVENT_INVALID",
    "section": ".rodata"
  },
  {
    "address": "0x0013CD9D",
    "value": "SDEVENT_LOOPBACK",
    "section": ".rodata"
  },
  {
    "address": "0x0013CDAE",
    "value": "SDEVENT_GENERAL",
    "section": ".rodata"
  },
  {
    "address": "0x0013CDBE",
    "value": "SDEVENT_TIMER_NOTIFIED",
    "section": ".rodata"
  },
  {
    "address": "0x0013CDD5",
    "value": "SDEVENT_MODEL_CMDENB_CHANGED",
    "section": ".rodata"
  },
  {
    "address": "0x0013CDF2",
    "value": "SDEVENT_MODEL_REQUEST_COMP",
    "section": ".rodata"
  },
  {
    "address": "0x0013CE0D",
    "value": "SDEVENT_MODEL_SCALAR_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CE29",
    "value": "SDEVENT_MODEL_SCALAR_CAMERA_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CE4C",
    "value": "SDEVENT_MODEL_SCALAR_STILLREC_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CE71",
    "value": "SDEVENT_MODEL_SCALAR_STILLREC_PATCH_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CE9C",
    "value": "SDEVENT_MODEL_SCALAR_PB_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CEBB",
    "value": "SDEVENT_MODEL_BEEP_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CED5",
    "value": "SDEVENT_MODEL_MEDIA_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CEF0",
    "value": "SDEVENT_MODEL_HISTOGRAM_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CF0F",
    "value": "SDEVENT_MODEL_DISPLAY_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CF2C",
    "value": "SDEVENT_MODEL_GRID_LINE_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CF4B",
    "value": "SDEVENT_MODEL_INH_WRAPPER_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CF6C",
    "value": "SDEVENT_DIGITALLEVEL_ANGLE_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CF8E",
    "value": "SDEVENT_UTIL_VIEW_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CFA7",
    "value": "SDEVENT_CAUTION_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CFBE",
    "value": "SDEVENT_MODEL_POWER_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CFD9",
    "value": "SDEVENT_MODEL_TOUCH_PANEL_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013CFFA",
    "value": "SDEVENT_MODEL_ROOT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D014",
    "value": "SDEVENT_LENS_ZOOM_LEVER_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D033",
    "value": "SDEVENT_LENS_ZOOM_RING_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D051",
    "value": "SDEVENT_LENS_IRIS_RING_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D06F",
    "value": "SDEVENT_USER_OPERATION_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D08D",
    "value": "SDEVENT_MODEL_SCALAR_CAMERA_PATCH_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D0B6",
    "value": "SDEVENT_MODEL_SCALAR_MIC_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D0D6",
    "value": "SDEVENT_MODEL_SCALAR_MOVIEREC_SUB_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D0FF",
    "value": "SDEVENT_MODEL_SCALAR_MOVIEREC_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D124",
    "value": "SDEVENT_MODEL_SIRCS_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D13F",
    "value": "SDEVENT_TACT_TELE_ON_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D15B",
    "value": "SDEVENT_TACT_WIDE_ON_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D177",
    "value": "SDEVENT_TACT_TELE_REPEAT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D197",
    "value": "SDEVENT_TACT_WIDE_REPEAT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D1B7",
    "value": "SDEVENT_TACT_TELE_OFF_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D1D4",
    "value": "SDEVENT_TACT_WIDE_OFF_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D1F1",
    "value": "SDEVENT_JACK_CONNECTOR_UM_ZOOM_TELE_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D21C",
    "value": "SDEVENT_JACK_CONNECTOR_UM_ZOOM_WIDE_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D247",
    "value": "SDEVENT_JACK_CONNECTOR_UM_ZOOM_TELE_REPEAT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D279",
    "value": "SDEVENT_JACK_CONNECTOR_UM_ZOOM_WIDE_REPEAT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D2AB",
    "value": "SDEVENT_JACK_CONNECTOR_UM_ZOOM_OFF_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D2D5",
    "value": "SDEVENT_INFO_SCALAR_RET_CREATE_TICKET",
    "section": ".rodata"
  },
  {
    "address": "0x0013D2FB",
    "value": "SDEVENT_INFO_SCALAR_RET_SHARE_TICKET",
    "section": ".rodata"
  },
  {
    "address": "0x0013D320",
    "value": "SDEVENT_INFO_SCALAR_RET_DESTRUCT_TICKET",
    "section": ".rodata"
  },
  {
    "address": "0x0013D348",
    "value": "SDEVENT_INFO_SCALAR_RET_CREATE_SA_PROGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x0013D372",
    "value": "SDEVENT_INFO_SCALAR_RET_REPLACE_SA_PROGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x0013D39D",
    "value": "SDEVENT_INFO_SCALAR_RET_RELEASE_SA_PROGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x0013D3C8",
    "value": "SDEVENT_INFO_SCALAR_RET_SA_PROGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x0013D3EB",
    "value": "SDEVENT_INFO_SCALAR_RET_CANCEL_SA_PROGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x0013D415",
    "value": "SDEVENT_INFO_SCALAR_RET_RESIZE_TRIM",
    "section": ".rodata"
  },
  {
    "address": "0x0013D439",
    "value": "SDEVENT_INFO_SCALAR_RET_SET_CONTENT_TARGET",
    "section": ".rodata"
  },
  {
    "address": "0x0013D464",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_DEVELOP",
    "section": ".rodata"
  },
  {
    "address": "0x0013D48B",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_ADDITION_NR",
    "section": ".rodata"
  },
  {
    "address": "0x0013D4B6",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_HDR",
    "section": ".rodata"
  },
  {
    "address": "0x0013D4D9",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_RICHTONE_MONOCHROME",
    "section": ".rodata"
  },
  {
    "address": "0x0013D50C",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_SUPER_RESOLUTION",
    "section": ".rodata"
  },
  {
    "address": "0x0013D53C",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_MINIATURE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D565",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_SOFT_FOCUS",
    "section": ".rodata"
  },
  {
    "address": "0x0013D58F",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_FACE_NR",
    "section": ".rodata"
  },
  {
    "address": "0x0013D5B6",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_CONTRAST_PLUS",
    "section": ".rodata"
  },
  {
    "address": "0x0013D5E3",
    "value": "SDEVENT_INFO_SCALAR_RET_ADJUST_ROTATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D609",
    "value": "SDEVENT_INFO_SCALAR_RET_REDUCE_RED_EYE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D630",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_ART_EFFECT",
    "section": ".rodata"
  },
  {
    "address": "0x0013D65A",
    "value": "SDEVENT_INFO_SCALAR_RET_DETECT_FACE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D67E",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_DECODE_STILL_IMAGE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D6AC",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_DISPLAY_STILL_IMAGE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D6DB",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_RECORD_STILL_IMAGE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D709",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_WB_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D731",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_COLOR_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D75C",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_EXPOSURE_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D78A",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_FOCUS_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D7B5",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_EXPOSURE_BIAS",
    "section": ".rodata"
  },
  {
    "address": "0x0013D7E3",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_F_NUMBER",
    "section": ".rodata"
  },
  {
    "address": "0x0013D80C",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_SHUTTER_SPEED",
    "section": ".rodata"
  },
  {
    "address": "0x0013D83A",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_ISO_SPEED_RATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D869",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_ISO_GAIN_STATUS",
    "section": ".rodata"
  },
  {
    "address": "0x0013D898",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_AE_METER_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D8C6",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_AF_AREA_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013D8F3",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_PICTURE_EFFECT",
    "section": ".rodata"
  },
  {
    "address": "0x0013D922",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_MANUAL_LENS_CORRECTION",
    "section": ".rodata"
  },
  {
    "address": "0x0013D959",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_SHUTTER_SPEED_LOW_LIMIT",
    "section": ".rodata"
  },
  {
    "address": "0x0013D991",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_TOUCH_SPOT_COLOR",
    "section": ".rodata"
  },
  {
    "address": "0x0013D9C2",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_TOUCH_SPOT_COLOR",
    "section": ".rodata"
  },
  {
    "address": "0x0013D9F2",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_COLOR_CORRECT",
    "section": ".rodata"
  },
  {
    "address": "0x0013DA20",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_FOCAL_LENGTH",
    "section": ".rodata"
  },
  {
    "address": "0x0013DA4D",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_LENS_SPEC",
    "section": ".rodata"
  },
  {
    "address": "0x0013DA77",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_CUSTOM_WB_STBY",
    "section": ".rodata"
  },
  {
    "address": "0x0013DAA5",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_CUSTOM_WB_CAPTURE",
    "section": ".rodata"
  },
  {
    "address": "0x0013DAD6",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_CUSTOM_WB_SAVE",
    "section": ".rodata"
  },
  {
    "address": "0x0013DB04",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_CUSTOM_WB",
    "section": ".rodata"
  },
  {
    "address": "0x0013DB2E",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_FACE_FRAME_OUT_DISP",
    "section": ".rodata"
  },
  {
    "address": "0x0013DB62",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_LENS_MOUNT_TYPE",
    "section": ".rodata"
  },
  {
    "address": "0x0013DB91",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_PHASE_DETECT_SENSOR_LENS_ADAPTOR",
    "section": ".rodata"
  },
  {
    "address": "0x0013DBD1",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_DATA_EZOOM_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013DBFD",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_DATA_FACE_SCAN_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013DC2D",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_TOUCH_FLEX_SPOT",
    "section": ".rodata"
  },
  {
    "address": "0x0013DC5D",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_AE_OUT_OF_RANGE",
    "section": ".rodata"
  },
  {
    "address": "0x0013DC8D",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_METERING_OUT_OF_RANGE",
    "section": ".rodata"
  },
  {
    "address": "0x0013DCC3",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_EV_ERROR",
    "section": ".rodata"
  },
  {
    "address": "0x0013DCEC",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_AEL",
    "section": ".rodata"
  },
  {
    "address": "0x0013DD10",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_LIVEVIEW_DISPLAY",
    "section": ".rodata"
  },
  {
    "address": "0x0013DD41",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_SHOOTING_PREVIEW_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013DD77",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_LENS_ID",
    "section": ".rodata"
  },
  {
    "address": "0x0013DD9F",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_SR_JUDGE",
    "section": ".rodata"
  },
  {
    "address": "0x0013DDC7",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_POWER_ZOOM",
    "section": ".rodata"
  },
  {
    "address": "0x0013DDF1",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_PROGRAM_SHIFT",
    "section": ".rodata"
  },
  {
    "address": "0x0013DE1E",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_MF_ASSIST_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013DE4D",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_CAM_FOCUS_CHECK_EXPANSION",
    "section": ".rodata"
  },
  {
    "address": "0x0013DE87",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_CAM_FOCUS_CHECK_EXPANSION_START_STOP_REQ",
    "section": ".rodata"
  },
  {
    "address": "0x0013DED0",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_SIRCS_REMOTE_CONTROL",
    "section": ".rodata"
  },
  {
    "address": "0x0013DF05",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_DATA_CAMERA_GAIN",
    "section": ".rodata"
  },
  {
    "address": "0x0013DF32",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_DATA_WB_SHIFT",
    "section": ".rodata"
  },
  {
    "address": "0x0013DF5C",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_LENS_IRIS_RING_TYPE",
    "section": ".rodata"
  },
  {
    "address": "0x0013DF8F",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_STILLREC",
    "section": ".rodata"
  },
  {
    "address": "0x0013DFB9",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_FOCUS",
    "section": ".rodata"
  },
  {
    "address": "0x0013DFE0",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_REMAIN",
    "section": ".rodata"
  },
  {
    "address": "0x0013E009",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_CAPTURE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E033",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STILL_SIZE_PIXEL",
    "section": ".rodata"
  },
  {
    "address": "0x0013E066",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STILL_FORMAT",
    "section": ".rodata"
  },
  {
    "address": "0x0013E095",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STROBE_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E0C3",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STROBE_EV_SHIFT",
    "section": ".rodata"
  },
  {
    "address": "0x0013E0F5",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_DRO_LEVEL",
    "section": ".rodata"
  },
  {
    "address": "0x0013E121",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_HDR_LEVEL",
    "section": ".rodata"
  },
  {
    "address": "0x0013E14D",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_RED_EYE_REDUCTION_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E186",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_AVIEW_TIME",
    "section": ".rodata"
  },
  {
    "address": "0x0013E1B3",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_CAM_INFO",
    "section": ".rodata"
  },
  {
    "address": "0x0013E1DE",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_GPS_INFO",
    "section": ".rodata"
  },
  {
    "address": "0x0013E209",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_REC_DATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E234",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STILL_MAIN_SIZE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E266",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_DRIVE_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E293",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_BRACKET_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E2C2",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_SELF_TIMER_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E2F4",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_SELF_TIMER_STATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E327",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_EXT_STROBE_A_MNT",
    "section": ".rodata"
  },
  {
    "address": "0x0013E359",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_EXT_STROBE_E_MNT",
    "section": ".rodata"
  },
  {
    "address": "0x0013E38B",
    "value": "SD_EVENT_INFO_SCALAR_STILLREC_STS_CHANGE_MIX_PB_MODE_ENABLE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E3C7",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_CAPTURE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E3F0",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_STROBE_CHARGE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E41F",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_AUTO_STROBE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E44C",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_AF_LIGHT",
    "section": ".rodata"
  },
  {
    "address": "0x0013E476",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STEADYSHOT_STILL",
    "section": ".rodata"
  },
  {
    "address": "0x0013E4A9",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_DEVICE_READY",
    "section": ".rodata"
  },
  {
    "address": "0x0013E4D7",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_STROBE_POPUP",
    "section": ".rodata"
  },
  {
    "address": "0x0013E505",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_DIR_NAME",
    "section": ".rodata"
  },
  {
    "address": "0x0013E530",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_FILE_NAME",
    "section": ".rodata"
  },
  {
    "address": "0x0013E55C",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_SELF_TIMER_RESULT",
    "section": ".rodata"
  },
  {
    "address": "0x0013E58F",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_SOFT_SKIN_EFFECT_LEVEL",
    "section": ".rodata"
  },
  {
    "address": "0x0013E5C8",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STILL_COLOR_SPACE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E5FC",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_NR_LONG_EXP",
    "section": ".rodata"
  },
  {
    "address": "0x0013E62A",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_AUTO_REVIEW_TYPE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E65C",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_SET_SPINAL_REFLEX",
    "section": ".rodata"
  },
  {
    "address": "0x0013E695",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_SET_RAW_CAPTURE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E6CC",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_SET_FILE_EVENT_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E707",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_CREATE_STREAM",
    "section": ".rodata"
  },
  {
    "address": "0x0013E73C",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_NOTIFY_CAPTURE_START",
    "section": ".rodata"
  },
  {
    "address": "0x0013E774",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_NOTIFY_RAW_CAPTURE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E7AA",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_NOTIFY_JPEG_FILE",
    "section": ".rodata"
  },
  {
    "address": "0x0013E7DE",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_CHANGE_RELEASE_STATUS",
    "section": ".rodata"
  },
  {
    "address": "0x0013E81B",
    "value": "SDEVENT_INFO_MEDIA_IS_MEDIA_EXIST",
    "section": ".rodata"
  },
  {
    "address": "0x0013E83D",
    "value": "SDEVENT_INFO_HAS_MEDIA_MOUNT_ERROR",
    "section": ".rodata"
  },
  {
    "address": "0x0013E860",
    "value": "SDEVENT_INFO_CURRENT_MEDIA",
    "section": ".rodata"
  },
  {
    "address": "0x0013E87B",
    "value": "SDEVENT_INFO_HISTOGRAM_DATA_SETTING",
    "section": ".rodata"
  },
  {
    "address": "0x0013E89F",
    "value": "SDEVENT_INFO_HISTOGRAM_DATA_HISTOGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x0013E8C5",
    "value": "SDEVENT_INFO_HISTOGRAM_DATA_PLAY_LAYOUT_CHANGED",
    "section": ".rodata"
  },
  {
    "address": "0x0013E8F5",
    "value": "SDEVENT_INFO_DISPLAY_STATUS_PANEL_EVF",
    "section": ".rodata"
  },
  {
    "address": "0x0013E91B",
    "value": "SDEVENT_INFO_DISPLAY_STATUS_EXT_EVF",
    "section": ".rodata"
  },
  {
    "address": "0x0013E93F",
    "value": "SDEVENT_INFO_DISPLAY_DATA_LINEOUT",
    "section": ".rodata"
  },
  {
    "address": "0x0013E961",
    "value": "SDEVENT_INFO_DISPLAY_DATA_OUTPUT_LINEOUT",
    "section": ".rodata"
  },
  {
    "address": "0x0013E98A",
    "value": "SDEVENT_INFO_DISPLAY_DATA_LINEOUT_RESOLUTION",
    "section": ".rodata"
  },
  {
    "address": "0x0013E9B7",
    "value": "SDEVENT_INFO_DISPLAY_DATA_HDMI_FORMAT_HD",
    "section": ".rodata"
  },
  {
    "address": "0x0013E9E0",
    "value": "SDEVENT_INFO_DISPLAY_DATA_HDMI_FORMAT_SD",
    "section": ".rodata"
  },
  {
    "address": "0x0013EA09",
    "value": "SDEVENT_INFO_DISPLAY_DATA_YUV_LAYOUT_WIDE",
    "section": ".rodata"
  },
  {
    "address": "0x0013EA33",
    "value": "SDEVENT_INFO_DISPLAY_DATA_VIEW_PATTERN",
    "section": ".rodata"
  },
  {
    "address": "0x0013EA5A",
    "value": "SDEVENT_INFO_GRID_LINE_DATA_YUVAREA",
    "section": ".rodata"
  },
  {
    "address": "0x0013EA7E",
    "value": "SDEVENT_INFO_INH_WRAPPER_DATA_INH_DETAIL",
    "section": ".rodata"
  },
  {
    "address": "0x0013EAA7",
    "value": "SDEVENT_INFO_POWER_BOX_TEMPERATURE",
    "section": ".rodata"
  },
  {
    "address": "0x0013EACA",
    "value": "SDEVENT_INFO_POWER_BATTERY_TEMPERATURE",
    "section": ".rodata"
  },
  {
    "address": "0x0013EAF1",
    "value": "SDEVENT_INFO_TOUCH_PANEL_ENABLED_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013EB17",
    "value": "SDEVENT_DMM_LOAD_EXTRA_MAP_CMP",
    "section": ".rodata"
  },
  {
    "address": "0x0013EB36",
    "value": "SDEVENT_DMM_SET_ALLOC_RULE_CMP",
    "section": ".rodata"
  },
  {
    "address": "0x0013EB55",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_SET_FACE_DETECTION_NOTIFY",
    "section": ".rodata"
  },
  {
    "address": "0x0013EB94",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_NOTIFY_FACE_DETECTION",
    "section": ".rodata"
  },
  {
    "address": "0x0013EBCB",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_WB_LOCK",
    "section": ".rodata"
  },
  {
    "address": "0x0013EBF8",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_BRACKET_AF",
    "section": ".rodata"
  },
  {
    "address": "0x0013EC28",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_SET_PARAMETERS_START",
    "section": ".rodata"
  },
  {
    "address": "0x0013EC62",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_SET_PARAMETERS_END",
    "section": ".rodata"
  },
  {
    "address": "0x0013EC9A",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_SET_PREVIEW_PATH",
    "section": ".rodata"
  },
  {
    "address": "0x0013ECD0",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_GET_PREVIEW_INFO",
    "section": ".rodata"
  },
  {
    "address": "0x0013ED06",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_GET_PREVIEW_BUFFERING_FRAME",
    "section": ".rodata"
  },
  {
    "address": "0x0013ED47",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_SET_PREVIEW_BUFFERING",
    "section": ".rodata"
  },
  {
    "address": "0x0013ED82",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_GET_PREVIEW_SA_ANALIZED_DATA",
    "section": ".rodata"
  },
  {
    "address": "0x0013EDC4",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_SET_PREVIEW_SA_ANALIZED_NOTIFY",
    "section": ".rodata"
  },
  {
    "address": "0x0013EE08",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_NOTIFY_PREVIEW_SA_ANALIZED",
    "section": ".rodata"
  },
  {
    "address": "0x0013EE44",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_NOTIFY_PREVIEW_PATH_ERR",
    "section": ".rodata"
  },
  {
    "address": "0x0013EE7D",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_NOTIFY_PROPER_EXPOSURE_LEVEL",
    "section": ".rodata"
  },
  {
    "address": "0x0013EEBB",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_SET_FORCE_EXPOSURE_CONTROL_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0013EF00",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_GET_PROPER_EXPOSURE_LEVEL",
    "section": ".rodata"
  },
  {
    "address": "0x0013EF3F",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_PATCH_RET_SET_FORCE_EXPOSURE_LEVEL",
    "section": ".rodata"
  },
  {
    "address": "0x0013EF7D",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_PATCH_DATA_RGB_MATRIX",
    "section": ".rodata"
  },
  {
    "address": "0x0013EFAF",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_PATCH_DATA_COLOR_DEPTH",
    "section": ".rodata"
  },
  {
    "address": "0x0013EFE2",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_PATCH_DATA_PICTURE_CONTROL_EV_SHIFT",
    "section": ".rodata"
  },
  {
    "address": "0x0013F022",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_PATCH_DATA_SHARPNESS_GAIN",
    "section": ".rodata"
  },
  {
    "address": "0x0013F058",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_PATCH_RET_SET_EXTENDED_GAMMA_TABLE",
    "section": ".rodata"
  },
  {
    "address": "0x0013F097",
    "value": "SDEVENT_INFO_SCALAR_MIC_DATA_LOW_CUT",
    "section": ".rodata"
  },
  {
    "address": "0x0013F0BC",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_SUB_STS_STILLREC",
    "section": ".rodata"
  },
  {
    "address": "0x0013F0EA",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_SUB_STS_FOCUS",
    "section": ".rodata"
  },
  {
    "address": "0x0013F115",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_SUB_DATA_DRO_LEVEL",
    "section": ".rodata"
  },
  {
    "address": "0x0013F145",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_STS_MOVEE",
    "section": ".rodata"
  },
  {
    "address": "0x0013F16C",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_STS_MOVREC",
    "section": ".rodata"
  },
  {
    "address": "0x0013F194",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_STS_MOVWRITE",
    "section": ".rodata"
  },
  {
    "address": "0x0013F1BE",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_STS_REC_START_READY",
    "section": ".rodata"
  },
  {
    "address": "0x0013F1EF",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_DATA_RECTIME_AVI",
    "section": ".rodata"
  },
  {
    "address": "0x0013F21D",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_DATA_RECTIME_DISC",
    "section": ".rodata"
  },
  {
    "address": "0x0013F24C",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_DATA_MOVREMAIN",
    "section": ".rodata"
  },
  {
    "address": "0x0013F278",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_DATA_MOVFORMMAT",
    "section": ".rodata"
  },
  {
    "address": "0x0013F2A5",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_DATA_MOV_AUDIO_IN",
    "section": ".rodata"
  },
  {
    "address": "0x0013F2D4",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_DATA_STEADYSHOT_MOVIE",
    "section": ".rodata"
  },
  {
    "address": "0x0013F307",
    "value": "SDEVENT_INFO_SCALAR_MOVIEREC_DATA_CINEMA_TONE",
    "section": ".rodata"
  },
  {
    "address": "0x0013F335",
    "value": "SDEVENT_PREVIEW_START",
    "section": ".rodata"
  },
  {
    "address": "0x0013F34B",
    "value": "SDEVENT_SYSTEM_STATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013F360",
    "value": "SDEVENT_MODEL_RELEASED",
    "section": ".rodata"
  },
  {
    "address": "0x0013F377",
    "value": "SDEVENT_CAPTURE_FAILED",
    "section": ".rodata"
  },
  {
    "address": "0x0013F38E",
    "value": "SDEVENT_SCREEN_GAIN_CONTROL_TYPE_UPDATED",
    "section": ".rodata"
  },
  {
    "address": "0x0013F3B7",
    "value": "SDEVENT_CAMERA_OPEN_CMP",
    "section": ".rodata"
  },
  {
    "address": "0x0013F4E8",
    "value": "MSG_CATEGORY_CAMERA_SEQ",
    "section": ".rodata"
  },
  {
    "address": "0x0013F5B3",
    "value": "MSG_CATEGORY_CAMERA",
    "section": ".rodata"
  },
  {
    "address": "0x0013F5C7",
    "value": "MSG_CATEGORY_CAMERA_EVENT",
    "section": ".rodata"
  },
  {
    "address": "0x0013F628",
    "value": "MSGID_REGISTER_EVENT",
    "section": ".rodata"
  },
  {
    "address": "0x0013F63D",
    "value": "MSGID_UNREGISTER_EVENT",
    "section": ".rodata"
  },
  {
    "address": "0x0013F6F3",
    "value": "MSGID_EVENT_SYSTE_STATE",
    "section": ".rodata"
  },
  {
    "address": "0x0013F70B",
    "value": "MSGID_REGISTER_EVENT_GROUP",
    "section": ".rodata"
  },
  {
    "address": "0x0013F726",
    "value": "MSGID_UNREGISTER_EVENT_GROUP",
    "section": ".rodata"
  },
  {
    "address": "0x0013F7C3",
    "value": "MSGID_CAMERA_OPEN",
    "section": ".rodata"
  },
  {
    "address": "0x0013F7D5",
    "value": "MSGID_CAMERA_CLOSE",
    "section": ".rodata"
  },
  {
    "address": "0x0013F7E8",
    "value": "MSGID_CAMERA_GET_PARAMETERS",
    "section": ".rodata"
  },
  {
    "address": "0x0013F804",
    "value": "MSGID_CAMERA_SET_PARAMETERS",
    "section": ".rodata"
  },
  {
    "address": "0x0013F820",
    "value": "MSGID_CAMERA_START_PREVIEW",
    "section": ".rodata"
  },
  {
    "address": "0x0013F83B",
    "value": "MSGID_CAMERA_STOP_PREVIEW",
    "section": ".rodata"
  },
  {
    "address": "0x0013F855",
    "value": "MSGID_CAMERA_START_AUTO_FOCUS",
    "section": ".rodata"
  },
  {
    "address": "0x0013F873",
    "value": "MSGID_CAMERA_CANCEL_AUTO_FOCUS",
    "section": ".rodata"
  },
  {
    "address": "0x0013F892",
    "value": "MSGID_CAMERA_TAKE_PICTURE",
    "section": ".rodata"
  },
  {
    "address": "0x0013F8AC",
    "value": "MSGID_CAMERA_CANCEL_TAKE_PICTURE",
    "section": ".rodata"
  },
  {
    "address": "0x0013F8CD",
    "value": "MSGID_CAMERA_GET_SUPPORTED_PARAMETERS",
    "section": ".rodata"
  },
  {
    "address": "0x0013F8F3",
    "value": "MSGID_CAMERA_START_DIRECT_SHUTTER",
    "section": ".rodata"
  },
  {
    "address": "0x0013F915",
    "value": "MSGID_CAMERA_STOP_DIRECT_SHUTTER",
    "section": ".rodata"
  },
  {
    "address": "0x0013F936",
    "value": "MSGID_CAMERA_EX_OPEN",
    "section": ".rodata"
  },
  {
    "address": "0x0013F94B",
    "value": "MSGID_CAMERA_SET_AUTO_REVIEW_TIME",
    "section": ".rodata"
  }
]
```

## A7II

ELF: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libScalarDaemon.so`

Function symbols: `7618`; relocations: `15378`; decoded ARM PLT stubs: `4097`.

### SYS_MODEL -> model name (SystemModelGroup)

```json
{
  "function": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE",
  "function_address": "0x00139354",
  "enum_value": 2,
  "branch_table_kind": "tbh",
  "branch_table_address": "0x0013935E",
  "table_base": "0x00139362",
  "table_entry_address": "0x00139366",
  "table_entry_value": "0x0029",
  "branch_target": "0x001393B4",
  "case_disassembly": [
    "0x001393B4: ldr      r0, [pc, #0xe4]",
    "0x001393B6: add      r0, pc",
    "0x001393B8: pop      {r7, pc}",
    "0x001393BA: ldr      r0, [pc, #0xe4]",
    "0x001393BC: add      r0, pc",
    "0x001393BE: pop      {r7, pc}",
    "0x001393C0: ldr      r0, [pc, #0xe0]",
    "0x001393C2: add      r0, pc"
  ],
  "literal_address": "0x0013949C",
  "literal_delta": "0x00068E34",
  "add_pc_address": "0x001393B6",
  "string_address": "0x001A21EE",
  "model_name": "model/SCALAR_CAMERA"
}
```

### SYS_MODEL -> model name (SystemEventIssuerCommon)

```json
{
  "error": "no TBB/TBH switch found",
  "preview": [
    "0x001345C8: push {r7, lr}",
    "0x001345CA: add r7, sp, #0",
    "0x001345CC: pop.w {r7, lr}",
    "0x001345D0: b.w #0x11dd44"
  ]
}
```

### Stop-tracking call target at 0x11B128

```text
Thumb->ARM veneer -> PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE [stub 0x0011B12C, GOT 0x001E4E34]
```

### Key function disassembly

#### `_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm` @ `0x001240EC` (36 bytes)

```asm
0x001240EC: ldr       r3, [pc, #0x18]
0x001240EE: ldr       r2, [pc, #0x1c]
0x001240F0: add       r3, pc
0x001240F2: push      {r7, lr}
0x001240F4: add       r7, sp, #0
0x001240F6: ldr       r3, [r3, r2]
0x001240F8: ldr       r3, [r3]
0x001240FA: cbz       r3, #0x124100
0x001240FC: blx       r3
0x001240FE: pop       {r7, pc}
0x00124100: mov.w     r0, #-1
0x00124104: pop       {r7, pc}
0x00124106: nop
0x00124108: ldc       p0, c0, [r4, #-0x2c]!
0x0012410C: ldr       r2, [pc, #0x220]
0x0012410E: movs      r0, r0
```

#### `_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdENS_9SYS_MODELEm` @ `0x00124110` (20 bytes)

```asm
0x00124110: push      {r4, r5, r7, lr}
0x00124112: add       r7, sp, #0
0x00124114: mov       r4, r1
0x00124116: blx       #0x11dd48 ; PLT -> _ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE [GOT 0x001E5C70]
0x0012411A: mov       r1, r4
0x0012411C: pop.w     {r4, r5, r7, lr}
0x00124120: b.w       #0x1184a8 ; Thumb->ARM veneer -> PLT -> _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm [stub 0x001184AC, GOT 0x001E3FF4]
```

#### `_ZN12SCALARDAEMON23SystemEventIssuerCamera17stopTrackingFocusEv` @ `0x0012F642` (18 bytes)

```asm
0x0012F642: push      {r7, lr}
0x0012F644: movs      r0, #2
0x0012F646: add       r7, sp, #0
0x0012F648: movs      r1, #0xd
0x0012F64A: movs      r2, #0
0x0012F64C: pop.w     {r7, lr}
0x0012F650: b.w       #0x11b128 ; Thumb->ARM veneer -> PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE [stub 0x0011B12C, GOT 0x001E4E34]
```

#### `_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE` @ `0x001345C8` (12 bytes)

```asm
0x001345C8: push      {r7, lr}
0x001345CA: add       r7, sp, #0
0x001345CC: pop.w     {r7, lr}
0x001345D0: b.w       #0x11dd44 ; Thumb->ARM veneer -> PLT -> _ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE [stub 0x0011DD48, GOT 0x001E5C70]
```

#### `_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE` @ `0x001351B0` (280 bytes)

```asm
0x001351B0: push.w    {r4, r5, r6, r7, r8, sb, sl, lr}
0x001351B4: sub       sp, #0x10
0x001351B6: add       r7, sp, #8
0x001351B8: mov       r8, r1
0x001351BA: mov       r5, r2
0x001351BC: mov       r6, r0
0x001351BE: blx       #0x11dedc ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE [GOT 0x001E5CF0]
0x001351C2: ldr       r4, [pc, #0xfc]
0x001351C4: add       r4, pc
0x001351C6: mov       sl, r0
0x001351C8: blx       #0x11e690 ; PLT -> _ZN11IdGenerator3GetEPKc [GOT 0x001E5F70]
0x001351CC: mov       r1, r8
0x001351CE: mov       sb, r0
0x001351D0: mov       r0, sl
0x001351D2: blx       #0x1184ac ; PLT -> _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm [GOT 0x001E3FF4]
0x001351D6: ldr       r3, [pc, #0xec]
0x001351D8: ldr       r3, [r4, r3]
0x001351DA: mov       sl, r0
0x001351DC: b         #0x1351ea
0x001351DE: cmp       r6, r2
0x001351E0: bne       #0x1351e8
0x001351E2: ldr       r2, [r3, #4]
0x001351E4: cmp       r8, r2
0x001351E6: beq       #0x1351f4
0x001351E8: adds      r3, #8
0x001351EA: ldr       r2, [r3]
0x001351EC: cmp.w     r2, #-1
0x001351F0: bne       #0x1351de
0x001351F2: b         #0x1352a0
0x001351F4: mov.w     r8, #0
0x001351F8: cbz       r5, #0x135244
0x001351FA: movs      r4, #0
0x001351FC: str       r4, [r7]
0x001351FE: b         #0x135224
0x00135200: mov       r0, r5
0x00135202: mov       r1, r4
0x00135204: adds      r2, r7, #4
0x00135206: mov       r3, r7
0x00135208: blx       #0x119eac ; PLT -> _ZNK12SCALARDAEMON12SysParamList8getParamEjRmRP9ParamBase [GOT 0x001E4848]
0x0013520C: cbnz      r0, #0x135222
0x0013520E: cmp.w     r8, #0
0x00135212: beq       #0x135222
0x00135214: mov       r0, r6
0x00135216: blx       #0x11ee84 ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon11getLogPrmIdENS_9SYS_MODELE [GOT 0x001E6204]
0x0013521A: ldr       r1, [r7, #4]
0x0013521C: ldr       r2, [r7]
0x0013521E: blx       #0x115ea8 ; PLT -> _ZN12SCALARDAEMON11LogRecorder17recordLogModelPrmEjjP9ParamBase [GOT 0x001E33AC]
0x00135222: adds      r4, #1
0x00135224: mov       r0, r5
0x00135226: blx       #0x11f430 ; PLT -> _ZNK12SCALARDAEMON12SysParamList7getSizeEv [GOT 0x001E63D8]
0x0013522A: cmp       r4, r0
0x0013522C: blo       #0x135200
0x0013522E: mov       r0, r5
0x00135230: blx       #0x116c44 ; PLT -> _ZN12SCALARDAEMON12SysParamList16deliverParamListEv [GOT 0x001E3810]
0x00135234: mov       r4, r0
0x00135236: mov       r0, r5
0x00135238: blx       #0x1195b4 ; PLT -> _ZN12SCALARDAEMON12SysParamListD1Ev [GOT 0x001E4564]
0x0013523C: mov       r0, r5
0x0013523E: blx       #0x11ab48 ; PLT -> _ZdlPv [GOT 0x001E4C48]
0x00135242: b         #0x135252
0x00135244: movs      r0, #8
0x00135246: blx       #0x11507c ; PLT -> _Znwj [GOT 0x001E2F10]
0x0013524A: mov       r5, r0
0x0013524C: mov       r4, r0
0x0013524E: blx       #0x11656c ; PLT -> _ZN9ParamListC1Ev [GOT 0x001E35D8]
0x00135252: movs      r0, #0x10
0x00135254: blx       #0x11507c ; PLT -> _Znwj [GOT 0x001E2F10]
0x00135258: mov       r1, sb
0x0013525A: mov       r5, r0
0x0013525C: blx       #0x11ee0c ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001E61DC]
0x00135260: mov       r2, r5
0x00135262: movs      r1, #7
0x00135264: mov       r0, r4
0x00135266: blx       #0x11fffc ; PLT -> _ZN9ParamList3addEmP9ParamBase [GOT 0x001E67AC]
0x0013526A: movs      r0, #0x10
0x0013526C: blx       #0x11507c ; PLT -> _Znwj [GOT 0x001E2F10]
0x00135270: mov       r1, sl
0x00135272: mov       r5, r0
0x00135274: blx       #0x11ee0c ; PLT -> _ZN9PrmNumberC1Ei [GOT 0x001E61DC]
0x00135278: mov       r0, r4
0x0013527A: movs      r1, #8
0x0013527C: mov       r2, r5
0x0013527E: blx       #0x11fffc ; PLT -> _ZN9ParamList3addEmP9ParamBase [GOT 0x001E67AC]
0x00135282: movs      r1, #2
0x00135284: mov       r2, r4
0x00135286: ldr       r0, [pc, #0x34]
0x00135288: blx       #0x12133c ; PLT -> _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList [GOT 0x001E6DD8]
0x0013528C: add.w     r7, r7, #8
0x00135290: mov       sp, r7
0x00135292: pop.w     {r4, r5, r6, r7, r8, sb, sl, pc}
0x00135296: mov       r0, r5
0x00135298: blx       #0x11ab48 ; PLT -> _ZdlPv [GOT 0x001E4C48]
0x0013529C: blx       #0x11bb74 ; PLT -> __cxa_end_cleanup [GOT 0x001E5188]
0x001352A0: movs      r3, #0
0x001352A2: uxth.w    r2, r8
0x001352A6: movs      r0, #2
0x001352A8: uxth.w    r1, sb
0x001352AC: str       r3, [sp]
0x001352AE: mov.w     r8, #1
0x001352B2: str       r3, [sp, #4]
0x001352B4: blx       #0x11cd98 ; PLT -> _ZN12SCALARDAEMON11LogRecorder10recordLog0Etttttt [GOT 0x001E5768]
0x001352B8: b         #0x1351f8
0x001352BA: nop
0x001352BC: ands      r3, r0
0x001352BE: asrs      r0, r0, #4
0x001352C0: bgt       #0x135384
0x001352C2: movs      r2, r1
0x001352C4: ldr       r0, [pc, #0x20]
0x001352C6: movs      r0, r0
```

#### `_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE` @ `0x00139354` (480 bytes)

```asm
0x00139354: push      {r7, lr}
0x00139356: add       r7, sp, #0
0x00139358: cmp       r0, #0x25
0x0013935A: bhi.w     #0x13948c
0x0013935E: tbh       [pc, r0, lsl #1]
0x00139362: movs      r6, r4
0x00139364: lsls      r0, r3, #2
0x00139366: movs      r1, r5
0x00139368: movs      r4, r5
0x0013936A: movs      r7, r5
0x0013936C: movs      r2, r6
0x0013936E: movs      r5, r6
0x00139370: movs      r6, r7
0x00139372: movs      r0, r7
0x00139374: movs      r3, r7
0x00139376: lsls      r1, r0, #1
0x00139378: lsls      r4, r0, #1
0x0013937A: lsls      r7, r0, #1
0x0013937C: lsls      r2, r1, #1
0x0013937E: lsls      r5, r1, #1
0x00139380: lsls      r0, r2, #1
0x00139382: lsls      r3, r2, #1
0x00139384: lsls      r6, r2, #1
0x00139386: lsls      r1, r3, #1
0x00139388: lsls      r4, r3, #1
0x0013938A: lsls      r7, r3, #1
0x0013938C: lsls      r2, r4, #1
0x0013938E: lsls      r5, r4, #1
0x00139390: lsls      r0, r5, #1
0x00139392: lsls      r3, r5, #1
0x00139394: lsls      r6, r5, #1
0x00139396: lsls      r1, r6, #1
0x00139398: lsls      r4, r6, #1
0x0013939A: lsls      r7, r6, #1
0x0013939C: lsls      r2, r7, #1
0x0013939E: lsls      r5, r7, #1
0x001393A0: lsls      r0, r0, #2
0x001393A2: lsls      r3, r0, #2
0x001393A4: lsls      r6, r0, #2
0x001393A6: lsls      r1, r1, #2
0x001393A8: lsls      r4, r1, #2
0x001393AA: lsls      r7, r1, #2
0x001393AC: lsls      r2, r2, #2
0x001393AE: ldr       r0, [pc, #0xe8]
0x001393B0: add       r0, pc
0x001393B2: pop       {r7, pc}
0x001393B4: ldr       r0, [pc, #0xe4]
0x001393B6: add       r0, pc
0x001393B8: pop       {r7, pc}
0x001393BA: ldr       r0, [pc, #0xe4]
0x001393BC: add       r0, pc
0x001393BE: pop       {r7, pc}
0x001393C0: ldr       r0, [pc, #0xe0]
0x001393C2: add       r0, pc
0x001393C4: pop       {r7, pc}
0x001393C6: ldr       r0, [pc, #0xe0]
0x001393C8: add       r0, pc
0x001393CA: pop       {r7, pc}
0x001393CC: ldr       r0, [pc, #0xdc]
0x001393CE: add       r0, pc
0x001393D0: pop       {r7, pc}
0x001393D2: ldr       r0, [pc, #0xdc]
0x001393D4: add       r0, pc
0x001393D6: pop       {r7, pc}
0x001393D8: ldr       r0, [pc, #0xd8]
0x001393DA: add       r0, pc
0x001393DC: pop       {r7, pc}
0x001393DE: ldr       r0, [pc, #0xd8]
0x001393E0: add       r0, pc
0x001393E2: pop       {r7, pc}
0x001393E4: ldr       r0, [pc, #0xd4]
0x001393E6: add       r0, pc
0x001393E8: pop       {r7, pc}
0x001393EA: ldr       r0, [pc, #0xd4]
0x001393EC: add       r0, pc
0x001393EE: pop       {r7, pc}
0x001393F0: ldr       r0, [pc, #0xd0]
0x001393F2: add       r0, pc
0x001393F4: pop       {r7, pc}
0x001393F6: ldr       r0, [pc, #0xd0]
0x001393F8: add       r0, pc
0x001393FA: pop       {r7, pc}
0x001393FC: ldr       r0, [pc, #0xcc]
0x001393FE: add       r0, pc
0x00139400: pop       {r7, pc}
0x00139402: ldr       r0, [pc, #0xcc]
0x00139404: add       r0, pc
0x00139406: pop       {r7, pc}
0x00139408: ldr       r0, [pc, #0xc8]
0x0013940A: add       r0, pc
0x0013940C: pop       {r7, pc}
0x0013940E: ldr       r0, [pc, #0xc8]
0x00139410: add       r0, pc
0x00139412: pop       {r7, pc}
0x00139414: ldr       r0, [pc, #0xc4]
0x00139416: add       r0, pc
0x00139418: pop       {r7, pc}
0x0013941A: ldr       r0, [pc, #0xc4]
0x0013941C: add       r0, pc
0x0013941E: pop       {r7, pc}
0x00139420: ldr       r0, [pc, #0xc0]
0x00139422: add       r0, pc
0x00139424: pop       {r7, pc}
0x00139426: ldr       r0, [pc, #0xc0]
0x00139428: add       r0, pc
0x0013942A: pop       {r7, pc}
0x0013942C: ldr       r0, [pc, #0xbc]
0x0013942E: add       r0, pc
0x00139430: pop       {r7, pc}
0x00139432: ldr       r0, [pc, #0xbc]
0x00139434: add       r0, pc
0x00139436: pop       {r7, pc}
0x00139438: ldr       r0, [pc, #0xb8]
0x0013943A: add       r0, pc
0x0013943C: pop       {r7, pc}
0x0013943E: ldr       r0, [pc, #0xb8]
0x00139440: add       r0, pc
0x00139442: pop       {r7, pc}
0x00139444: ldr       r0, [pc, #0xb4]
0x00139446: add       r0, pc
0x00139448: pop       {r7, pc}
0x0013944A: ldr       r0, [pc, #0xb4]
0x0013944C: add       r0, pc
0x0013944E: pop       {r7, pc}
0x00139450: ldr       r0, [pc, #0xb0]
0x00139452: add       r0, pc
0x00139454: pop       {r7, pc}
0x00139456: ldr       r0, [pc, #0xb0]
0x00139458: add       r0, pc
0x0013945A: pop       {r7, pc}
0x0013945C: ldr       r0, [pc, #0xac]
0x0013945E: add       r0, pc
0x00139460: pop       {r7, pc}
0x00139462: ldr       r0, [pc, #0xac]
0x00139464: add       r0, pc
0x00139466: pop       {r7, pc}
0x00139468: ldr       r0, [pc, #0xa8]
0x0013946A: add       r0, pc
0x0013946C: pop       {r7, pc}
0x0013946E: ldr       r0, [pc, #0xa8]
0x00139470: add       r0, pc
0x00139472: pop       {r7, pc}
0x00139474: ldr       r0, [pc, #0xa4]
0x00139476: add       r0, pc
0x00139478: pop       {r7, pc}
0x0013947A: ldr       r0, [pc, #0xa4]
0x0013947C: add       r0, pc
0x0013947E: pop       {r7, pc}
0x00139480: ldr       r0, [pc, #0xa0]
0x00139482: add       r0, pc
0x00139484: pop       {r7, pc}
0x00139486: ldr       r0, [pc, #0xa0]
0x00139488: add       r0, pc
0x0013948A: pop       {r7, pc}
0x0013948C: ldr       r0, [pc, #0x9c]
0x0013948E: add       r0, pc
0x00139490: pop       {r7, pc}
0x00139492: ldr       r0, [pc, #0x9c]
0x00139494: add       r0, pc
0x00139496: pop       {r7, pc}
0x00139498: ldrh      r0, [r4, #0x30]
0x0013949A: movs      r6, r0
0x0013949C: ldrh      r4, [r6, #0x30]
0x0013949E: movs      r6, r0
0x001394A0: ldrh      r2, [r0, #0x32]
0x001394A2: movs      r6, r0
0x001394A4: ldrh      r3, [r2, #0x32]
0x001394A6: movs      r6, r0
0x001394A8: ldrh      r2, [r5, #0x32]
0x001394AA: movs      r6, r0
0x001394AC: ldrh      r4, [r6, #0x32]
0x001394AE: movs      r6, r0
0x001394B0: ldrh      r1, [r7, #0x32]
0x001394B2: movs      r6, r0
0x001394B4: ldrh      r5, [r7, #0x32]
0x001394B6: movs      r6, r0
0x001394B8: ldrh      r1, [r0, #0x34]
0x001394BA: movs      r6, r0
0x001394BC: ldrh      r2, [r1, #0x34]
0x001394BE: movs      r6, r0
0x001394C0: ldrh      r0, [r2, #0x34]
0x001394C2: movs      r6, r0
0x001394C4: ldrh      r2, [r3, #0x34]
0x001394C6: movs      r6, r0
0x001394C8: ldrh      r2, [r4, #0x34]
0x001394CA: movs      r6, r0
0x001394CC: ldrh      r4, [r5, #0x34]
0x001394CE: movs      r6, r0
0x001394D0: ldrh      r0, [r7, #0x34]
0x001394D2: movs      r6, r0
0x001394D4: ldrh      r6, [r7, #0x34]
0x001394D6: movs      r6, r0
0x001394D8: ldrh      r2, [r1, #0x36]
0x001394DA: movs      r6, r0
0x001394DC: ldrh      r6, [r2, #0x36]
0x001394DE: movs      r6, r0
0x001394E0: ldrh      r3, [r3, #0x36]
0x001394E2: movs      r6, r0
0x001394E4: ldrh      r7, [r5, #0x36]
0x001394E6: movs      r6, r0
0x001394E8: ldrh      r2, [r7, #0x36]
0x001394EA: movs      r6, r0
0x001394EC: ldrh      r7, [r1, #0x38]
0x001394EE: movs      r6, r0
0x001394F0: ldrh      r0, [r4, #0x38]
0x001394F2: movs      r6, r0
0x001394F4: ldrh      r6, [r4, #0x38]
0x001394F6: movs      r6, r0
0x001394F8: ldrh      r2, [r5, #0x38]
0x001394FA: movs      r6, r0
0x001394FC: ldrh      r1, [r6, #0x38]
0x001394FE: movs      r6, r0
0x00139500: ldrh      r2, [r0, #0x3a]
0x00139502: movs      r6, r0
0x00139504: ldrh      r3, [r1, #0x3a]
0x00139506: movs      r6, r0
0x00139508: ldrh      r3, [r2, #0x3a]
0x0013950A: movs      r6, r0
0x0013950C: ldrh      r2, [r4, #0x3a]
0x0013950E: movs      r6, r0
0x00139510: ldrh      r1, [r5, #0x3a]
0x00139512: movs      r6, r0
0x00139514: ldrh      r0, [r6, #0x3a]
0x00139516: movs      r6, r0
0x00139518: ldrh      r0, [r7, #0x3a]
0x0013951A: movs      r6, r0
0x0013951C: ldrh      r2, [r2, #0x3c]
0x0013951E: movs      r6, r0
0x00139520: ldrh      r0, [r6, #0x3c]
0x00139522: movs      r6, r0
0x00139524: ldrh      r6, [r1, #0x3e]
0x00139526: movs      r6, r0
0x00139528: ldrh      r1, [r7, #0x3e]
0x0013952A: movs      r6, r0
0x0013952C: movs      r4, #0xdf
0x0013952E: movs      r7, r0
0x00139530: ldrh      r1, [r1, #0x2a]
0x00139532: movs      r6, r0
```

#### `_ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv` @ `0x001396F4` (152 bytes)

```asm
0x001396F4: push      {r4, r5, r7, lr}
0x001396F6: sub       sp, #0x10
0x001396F8: add       r7, sp, #8
0x001396FA: mov       r5, r0
0x001396FC: blx       #0x121438 ; PLT -> _ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv [GOT 0x001E6E28]
0x00139700: blx       #0x11e738 ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv [GOT 0x001E5FA8]
0x00139704: cbz       r0, #0x139740
0x00139706: blx       #0x11f36c ; PLT -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv [GOT 0x001E6398]
0x0013970A: mov       r4, r0
0x0013970C: cbz       r0, #0x139740
0x0013970E: ldr       r1, [pc, #0x70]
0x00139710: movs      r2, #0x10
0x00139712: movs      r3, #0
0x00139714: blx       #0x11b518 ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001E4F78]
0x00139718: ldr       r1, [pc, #0x68]
0x0013971A: movs      r2, #0x11
0x0013971C: movs      r3, #0
0x0013971E: mov       r0, r4
0x00139720: blx       #0x11b518 ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001E4F78]
0x00139724: ldr       r1, [pc, #0x60]
0x00139726: movs      r2, #0x1e
0x00139728: movs      r3, #0
0x0013972A: mov       r0, r4
0x0013972C: blx       #0x11b518 ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001E4F78]
0x00139730: movs      r3, #0
0x00139732: mov       r0, r4
0x00139734: str       r3, [sp]
0x00139736: ldr       r1, [pc, #0x50]
0x00139738: movs      r2, #1
0x0013973A: adds      r3, #0x1f
0x0013973C: blx       #0x1164a8 ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001E3598]
0x00139740: adds      r0, r7, #4
0x00139742: blx       #0x11b404 ; PLT -> _ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEC1Ev [GOT 0x001E4F20]
0x00139746: mov       r0, r5
0x00139748: blx       #0x11983c ; PLT -> _ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE5beginEv [GOT 0x001E4634]
0x0013974C: str       r0, [r7, #4]
0x0013974E: b         #0x139762
0x00139750: adds      r0, r7, #4
0x00139752: blx       #0x119244 ; PLT -> _ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEptEv [GOT 0x001E444C]
0x00139756: ldr       r0, [r0, #4]
0x00139758: blx       #0x11e920 ; PLT -> _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv [GOT 0x001E6048]
0x0013975C: adds      r0, r7, #4
0x0013975E: blx       #0x120f1c ; PLT -> _ZNSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEppEv [GOT 0x001E6C88]
0x00139762: mov       r0, r5
0x00139764: blx       #0x117714 ; PLT -> _ZNSt3mapIN12SCALARDAEMON9SYS_MODELEPNS0_11SystemModelESt4lessIS1_ESaISt4pairIKS1_S3_EEE3endEv [GOT 0x001E3B90]
0x00139768: mov       r1, r7
0x0013976A: str       r0, [r7]
0x0013976C: adds      r0, r7, #4
0x0013976E: blx       #0x11fd90 ; PLT -> _ZNKSt17_Rb_tree_iteratorISt4pairIKN12SCALARDAEMON9SYS_MODELEPNS1_11SystemModelEEEneERKS7_ [GOT 0x001E66E4]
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

#### `_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv` @ `0x00139EC6` (72 bytes)

```asm
0x00139EC6: push      {r4, r5, r6, r7, lr}
0x00139EC8: sub       sp, #0xc
0x00139ECA: mov       r4, r0
0x00139ECC: add       r7, sp, #8
0x00139ECE: ldr       r0, [r0, #4]
0x00139ED0: blx       #0x11d624 ; PLT -> _ZNK12SCALARDAEMON11SystemModel12getModelNameEv [GOT 0x001E5A24]
0x00139ED4: mov       r6, r0
0x00139ED6: blx       #0x121438 ; PLT -> _ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv [GOT 0x001E6E28]
0x00139EDA: blx       #0x11e738 ; PLT -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv [GOT 0x001E5FA8]
0x00139EDE: cbz       r0, #0x139f04
0x00139EE0: blx       #0x11f36c ; PLT -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv [GOT 0x001E6398]
0x00139EE4: mov       r5, r0
0x00139EE6: cbz       r0, #0x139f04
0x00139EE8: ldr       r0, [r4, #4]
0x00139EEA: blx       #0x11d0d4 ; PLT -> _ZNK12SCALARDAEMON11SystemModel15getLocalEventIdEv [GOT 0x001E5870]
0x00139EEE: ldr       r3, [r4, #0x14]
0x00139EF0: mov       r1, r6
0x00139EF2: stm.w     sp, {r3, r4}
0x00139EF6: ldr       r3, [r4, #8]
0x00139EF8: mov       r2, r0
0x00139EFA: mov       r0, r5
0x00139EFC: blx       #0x11df6c ; PLT -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE [GOT 0x001E5D20]
0x00139F00: movs      r0, #0
0x00139F02: b         #0x139f06
0x00139F04: movs      r0, #1
0x00139F06: add.w     r7, r7, #4
0x00139F0A: mov       sp, r7
0x00139F0C: pop       {r4, r5, r6, r7, pc}
```

### Focus callback descriptor objects

```json
[
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusPositionEventListE",
    "address": "0x001F58F0",
    "size": 12,
    "section": ".data",
    "bytes": "33 12 00 00 02 00 00 00 ff ff ff ff c5 12 00 00 00 00 00 00 37 12 00 00 00 14 00 00 00 1e 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON29CameraEventFocusModeEventListE",
    "address": "0x001F598C",
    "size": 8,
    "section": ".data",
    "bytes": "03 12 00 00 ff ff ff ff 64 14 00 00 00 00 00 00 03 12 00 00 ff ff ff ff 19 00 00 00 ff ff ff ff",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE",
    "address": "0x001F599C",
    "size": 8,
    "section": ".data",
    "bytes": "03 12 00 00 ff ff ff ff 19 00 00 00 ff ff ff ff 33 14 00 00 00 00 00 00 3a 12 00 00 3b 12 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON37CameraEventTrackingFocusInfoEventListE",
    "address": "0x001F59B4",
    "size": 16,
    "section": ".data",
    "bytes": "3a 12 00 00 3b 12 00 00 02 00 00 00 ff ff ff ff 00 13 00 00 19 00 00 00 ff ff ff ff 23 14 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE",
    "address": "0x001F5A0C",
    "size": 12,
    "section": ".data",
    "bytes": "01 13 00 00 01 20 00 00 ff ff ff ff 09 14 00 00 ff ff ff ff 02 00 00 00 ff ff ff ff 0a 14 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE",
    "address": "0x001F5A40",
    "size": 52,
    "section": ".data",
    "bytes": "e8 12 00 00 e5 12 00 00 34 12 00 00 3c 12 00 00 a0 12 00 00 13 14 00 00 00 17 00 00 eb 12 00 00 0d 1f 00 00 1f 1f 00 00 09 13 00 00 0a 13 00 00 00 00 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventTrackingFocusParamListE",
    "address": "0x001F5B1C",
    "size": 8,
    "section": ".data",
    "bytes": "01 13 00 00 00 00 00 00 1d 12 00 00 02 00 00 00 ff ff ff ff 05 12 00 00 02 00 00 00 ff ff ff ff",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON25CameraEventFocusParamListE",
    "address": "0x001F5B50",
    "size": 12,
    "section": ".data",
    "bytes": "01 14 00 00 01 1e 00 00 00 00 00 00 6c 14 00 00 00 00 00 00 1f 12 00 00 02 00 00 00 ff ff ff ff",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE",
    "address": "0x001F5B90",
    "size": 12,
    "section": ".data",
    "bytes": "1a 13 00 00 02 00 00 00 ff ff ff ff bb 12 00 00 00 00 00 00 9f 12 00 00 4b 14 00 00 46 14 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE",
    "address": "0x001F5C30",
    "size": 12,
    "section": ".data",
    "bytes": "02 00 00 00 05 f0 00 00 ff ff ff ff fd 12 00 00 00 00 00 00 c3 12 00 00 00 00 00 00 34 12 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE",
    "address": "0x001F5C4C",
    "size": 12,
    "section": ".data",
    "bytes": "34 12 00 00 3c 12 00 00 00 00 00 00 ed 12 00 00 00 00 00 00 01 14 00 00 01 1e 00 00 00 00 00 00",
    "nearby_relocations": []
  },
  {
    "name": "_ZN12SCALARDAEMON30CameraEventFocusStartParamListE",
    "address": "0x001F5C60",
    "size": 12,
    "section": ".data",
    "bytes": "01 14 00 00 01 1e 00 00 00 00 00 00 02 00 00 00 ff ff ff ff 02 00 00 00 ff ff ff ff 05 14 00 00",
    "nearby_relocations": []
  }
]
```

### Focus callback relocations

```json
[
  {
    "section": ".rel.dyn",
    "index": 10963,
    "offset": "0x001F5D64",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON26CameraEventFocusModeInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 10964,
    "offset": "0x001F5D68",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON29CameraEventFocusModeEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 10965,
    "offset": "0x001F5D6C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 10966,
    "offset": "0x001F5D84",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventAutoFocusModeInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 10967,
    "offset": "0x001F5D88",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 10968,
    "offset": "0x001F5D8C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 10981,
    "offset": "0x001F5E50",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 10982,
    "offset": "0x001F5E54",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11026,
    "offset": "0x001F6090",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventTrackingFocusParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11027,
    "offset": "0x001F6094",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventTrackingFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11048,
    "offset": "0x001F6250",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON25CameraEventFocusParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11049,
    "offset": "0x001F6254",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11066,
    "offset": "0x001F634C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventFocusStartParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11067,
    "offset": "0x001F6350",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11068,
    "offset": "0x001F6360",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11069,
    "offset": "0x001F6364",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11114,
    "offset": "0x001F653C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11115,
    "offset": "0x001F6540",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11158,
    "offset": "0x001F66DC",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventFocusAreaInfoInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 11159,
    "offset": "0x001F66E0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11160,
    "offset": "0x001F66E4",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11161,
    "offset": "0x001F66E8",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11162,
    "offset": "0x001F66EC",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11186,
    "offset": "0x001F67D8",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventFocusPositionInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 11187,
    "offset": "0x001F67DC",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventFocusPositionEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11188,
    "offset": "0x001F67E0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventFocusPositionEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11220,
    "offset": "0x001F690C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON34CameraEventTrackingFocusInfoInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 11221,
    "offset": "0x001F6910",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON37CameraEventTrackingFocusInfoEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11222,
    "offset": "0x001F6914",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON35CameraEventTrackingFocusInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.plt",
    "index": 1056,
    "offset": "0x001E3EB4",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON30CameraEventFocusAreaInfoInitCbEv"
  }
]
```

### Relevant model/event PLT imports

```json
[
  {
    "stub": "0x00115608",
    "got": "0x001E30E0",
    "symbol": "_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList"
  },
  {
    "stub": "0x001164A8",
    "got": "0x001E3598",
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "stub": "0x001184AC",
    "got": "0x001E3FF4",
    "symbol": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm"
  },
  {
    "stub": "0x0011B12C",
    "got": "0x001E4E34",
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE"
  },
  {
    "stub": "0x0011B518",
    "got": "0x001E4F78",
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "stub": "0x0011CA64",
    "got": "0x001E565C",
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "stub": "0x0011D624",
    "got": "0x001E5A24",
    "symbol": "_ZNK12SCALARDAEMON11SystemModel12getModelNameEv"
  },
  {
    "stub": "0x0011D910",
    "got": "0x001E5B18",
    "symbol": "_ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event"
  },
  {
    "stub": "0x0011DD48",
    "got": "0x001E5C70",
    "symbol": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE"
  },
  {
    "stub": "0x0011DEDC",
    "got": "0x001E5CF0",
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE"
  },
  {
    "stub": "0x0011DF6C",
    "got": "0x001E5D20",
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "stub": "0x0011FEA0",
    "got": "0x001E673C",
    "symbol": "_ZNK12SCALARDAEMON27CameraSettingParameterEntry12getModelNameEv"
  },
  {
    "stub": "0x0012133C",
    "got": "0x001E6DD8",
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList"
  }
]
```

### Focus-related strings

```json
[
  {
    "address": "0x00183F64",
    "value": "==================== SDCom Event ====================",
    "section": ".rodata"
  },
  {
    "address": "0x001843B8",
    "value": "SDEVENT_INVALID",
    "section": ".rodata"
  },
  {
    "address": "0x001843C8",
    "value": "SDEVENT_LOOPBACK",
    "section": ".rodata"
  },
  {
    "address": "0x001843D9",
    "value": "SDEVENT_GENERAL",
    "section": ".rodata"
  },
  {
    "address": "0x001843E9",
    "value": "SDEVENT_TIMER_NOTIFIED",
    "section": ".rodata"
  },
  {
    "address": "0x00184400",
    "value": "SDEVENT_MODEL_CMDENB_CHANGED",
    "section": ".rodata"
  },
  {
    "address": "0x0018441D",
    "value": "SDEVENT_MODEL_REQUEST_COMP",
    "section": ".rodata"
  },
  {
    "address": "0x00184438",
    "value": "SDEVENT_MODEL_SCALAR_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184454",
    "value": "SDEVENT_MODEL_SCALAR_CAMERA_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184477",
    "value": "SDEVENT_MODEL_SCALAR_STILLREC_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018449C",
    "value": "SDEVENT_MODEL_SCALAR_STILLREC_PATCH_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001844C7",
    "value": "SDEVENT_MODEL_SCALAR_PB_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001844E6",
    "value": "SDEVENT_MODEL_BEEP_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184500",
    "value": "SDEVENT_MODEL_MEDIA_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018451B",
    "value": "SDEVENT_MODEL_HISTOGRAM_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018453A",
    "value": "SDEVENT_MODEL_DISPLAY_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184557",
    "value": "SDEVENT_MODEL_GRID_LINE_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184576",
    "value": "SDEVENT_MODEL_INH_WRAPPER_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184597",
    "value": "SDEVENT_DIGITALLEVEL_ANGLE_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001845B9",
    "value": "SDEVENT_UTIL_VIEW_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001845D2",
    "value": "SDEVENT_CAUTION_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001845E9",
    "value": "SDEVENT_MODEL_POWER_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184604",
    "value": "SDEVENT_MODEL_TOUCH_PANEL_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184625",
    "value": "SDEVENT_MODEL_ROOT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018463F",
    "value": "SDEVENT_LENS_ZOOM_LEVER_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018465E",
    "value": "SDEVENT_LENS_ZOOM_RING_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018467C",
    "value": "SDEVENT_LENS_IRIS_RING_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018469A",
    "value": "SDEVENT_USER_OPERATION_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001846B8",
    "value": "SDEVENT_MODEL_SCALAR_CAMERA_PATCH_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001846E1",
    "value": "SDEVENT_MODEL_SCALAR_MIC_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184701",
    "value": "SDEVENT_MODEL_SCALAR_MOVIEREC_SUB_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018472A",
    "value": "SDEVENT_MODEL_SCALAR_MOVIEREC_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018474F",
    "value": "SDEVENT_MODEL_SIRCS_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018476A",
    "value": "SDEVENT_TACT_TELE_ON_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184786",
    "value": "SDEVENT_TACT_WIDE_ON_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001847A2",
    "value": "SDEVENT_TACT_TELE_REPEAT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001847C2",
    "value": "SDEVENT_TACT_WIDE_REPEAT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001847E2",
    "value": "SDEVENT_TACT_TELE_OFF_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001847FF",
    "value": "SDEVENT_TACT_WIDE_OFF_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018481C",
    "value": "SDEVENT_JACK_CONNECTOR_UM_ZOOM_TELE_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184847",
    "value": "SDEVENT_JACK_CONNECTOR_UM_ZOOM_WIDE_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184872",
    "value": "SDEVENT_JACK_CONNECTOR_UM_ZOOM_TELE_REPEAT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001848A4",
    "value": "SDEVENT_JACK_CONNECTOR_UM_ZOOM_WIDE_REPEAT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001848D6",
    "value": "SDEVENT_JACK_CONNECTOR_UM_ZOOM_OFF_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184900",
    "value": "SDEVENT_MODEL_FOLDER_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018491C",
    "value": "SDEVENT_MODEL_SCALAR_AUDIOREC_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184941",
    "value": "SDEVENT_MODEL_SPEAKER_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018495E",
    "value": "SDEVENT_ROLL_QUAD_POSITION_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184980",
    "value": "SDEVENT_MODEL_FORMAT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018499C",
    "value": "SDEVENT_MODEL_HANDOVER_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001849BA",
    "value": "SDEVENT_MODEL_REPAIR_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001849D6",
    "value": "SDEVENT_MODEL_SALVAGE_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x001849F3",
    "value": "SDEVENT_MODEL_AUTO_POWER_OFF_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184A17",
    "value": "SDEVENT_ZOOM_TELE_ON_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184A33",
    "value": "SDEVENT_ZOOM_WIDE_ON_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184A4F",
    "value": "SDEVENT_ZOOM_TELE_REPEAT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184A6F",
    "value": "SDEVENT_ZOOM_WIDE_REPEAT_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184A8F",
    "value": "SDEVENT_MODEL_GEO_UPDATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184AA8",
    "value": "SDEVENT_INFO_SCALAR_RET_CREATE_TICKET",
    "section": ".rodata"
  },
  {
    "address": "0x00184ACE",
    "value": "SDEVENT_INFO_SCALAR_RET_SHARE_TICKET",
    "section": ".rodata"
  },
  {
    "address": "0x00184AF3",
    "value": "SDEVENT_INFO_SCALAR_RET_DESTRUCT_TICKET",
    "section": ".rodata"
  },
  {
    "address": "0x00184B1B",
    "value": "SDEVENT_INFO_SCALAR_RET_CREATE_SA_PROGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x00184B45",
    "value": "SDEVENT_INFO_SCALAR_RET_REPLACE_SA_PROGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x00184B70",
    "value": "SDEVENT_INFO_SCALAR_RET_RELEASE_SA_PROGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x00184B9B",
    "value": "SDEVENT_INFO_SCALAR_RET_SA_PROGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x00184BBE",
    "value": "SDEVENT_INFO_SCALAR_RET_CANCEL_SA_PROGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x00184BE8",
    "value": "SDEVENT_INFO_SCALAR_RET_RESIZE_TRIM",
    "section": ".rodata"
  },
  {
    "address": "0x00184C0C",
    "value": "SDEVENT_INFO_SCALAR_RET_SET_CONTENT_TARGET",
    "section": ".rodata"
  },
  {
    "address": "0x00184C37",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_DEVELOP",
    "section": ".rodata"
  },
  {
    "address": "0x00184C5E",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_ADDITION_NR",
    "section": ".rodata"
  },
  {
    "address": "0x00184C89",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_HDR",
    "section": ".rodata"
  },
  {
    "address": "0x00184CAC",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_RICHTONE_MONOCHROME",
    "section": ".rodata"
  },
  {
    "address": "0x00184CDF",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_SUPER_RESOLUTION",
    "section": ".rodata"
  },
  {
    "address": "0x00184D0F",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_MINIATURE",
    "section": ".rodata"
  },
  {
    "address": "0x00184D38",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_SOFT_FOCUS",
    "section": ".rodata"
  },
  {
    "address": "0x00184D62",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_FACE_NR",
    "section": ".rodata"
  },
  {
    "address": "0x00184D89",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_CONTRAST_PLUS",
    "section": ".rodata"
  },
  {
    "address": "0x00184DB6",
    "value": "SDEVENT_INFO_SCALAR_RET_ADJUST_ROTATE",
    "section": ".rodata"
  },
  {
    "address": "0x00184DDC",
    "value": "SDEVENT_INFO_SCALAR_RET_REDUCE_RED_EYE",
    "section": ".rodata"
  },
  {
    "address": "0x00184E03",
    "value": "SDEVENT_INFO_SCALAR_RET_FILTER_ART_EFFECT",
    "section": ".rodata"
  },
  {
    "address": "0x00184E2D",
    "value": "SDEVENT_INFO_SCALAR_RET_DETECT_FACE",
    "section": ".rodata"
  },
  {
    "address": "0x00184E51",
    "value": "SDEVENT_INFO_SCALAR_RET_EXTRACT_BUFFERING_START",
    "section": ".rodata"
  },
  {
    "address": "0x00184E81",
    "value": "SDEVENT_INFO_SCALAR_RET_EXTRACT_BUFFERING_STOP",
    "section": ".rodata"
  },
  {
    "address": "0x00184EB0",
    "value": "SDEVENT_INFO_SCALAR_RET_EXTRACT_GET_FRAME",
    "section": ".rodata"
  },
  {
    "address": "0x00184EDA",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_DECODE_STILL_IMAGE",
    "section": ".rodata"
  },
  {
    "address": "0x00184F08",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_DISPLAY_STILL_IMAGE",
    "section": ".rodata"
  },
  {
    "address": "0x00184F37",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_RECORD_STILL_IMAGE",
    "section": ".rodata"
  },
  {
    "address": "0x00184F65",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_SET_QFHD_PB_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x00184F91",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_AUDIO_DEC_OPEN",
    "section": ".rodata"
  },
  {
    "address": "0x00184FBB",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_AUDIO_DEC_START",
    "section": ".rodata"
  },
  {
    "address": "0x00184FE6",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_AUDIO_DEC_STOP",
    "section": ".rodata"
  },
  {
    "address": "0x00185010",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_AUDIO_DEC_CLOSE",
    "section": ".rodata"
  },
  {
    "address": "0x0018503B",
    "value": "SDEVENT_INFO_SCALAR_PB_NOTIFY_AUDIO_INTERNAL_DEC_STOP",
    "section": ".rodata"
  },
  {
    "address": "0x00185071",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_AUDIO_CHANGE_SPEED",
    "section": ".rodata"
  },
  {
    "address": "0x0018509F",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_MOVIE_PB_CONFIG",
    "section": ".rodata"
  },
  {
    "address": "0x001850CA",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_MOVIE_PB_START",
    "section": ".rodata"
  },
  {
    "address": "0x001850F4",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_MOVIE_PB_STOP",
    "section": ".rodata"
  },
  {
    "address": "0x0018511D",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_MOVIE_PB_SPEED",
    "section": ".rodata"
  },
  {
    "address": "0x00185147",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_MOVIE_PB_SEEK",
    "section": ".rodata"
  },
  {
    "address": "0x00185170",
    "value": "SDEVENT_INFO_SCALAR_PB_NOTIFY_MOVIE_PB_INTERNAL_STOP",
    "section": ".rodata"
  },
  {
    "address": "0x001851A5",
    "value": "SDEVENT_INFO_SCALAR_PB_NOTIFY_MOVIE_PB_TIME",
    "section": ".rodata"
  },
  {
    "address": "0x001851D1",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_START_HIGHLIGHT_MOVIE_MAKER",
    "section": ".rodata"
  },
  {
    "address": "0x00185208",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_EXIT_HIGHLIGHT_MOVIE_MAKER",
    "section": ".rodata"
  },
  {
    "address": "0x0018523E",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_EXE_MAKE_HIGHLIGHT_SCENARIO_START",
    "section": ".rodata"
  },
  {
    "address": "0x0018527B",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_EXE_MAKE_HIGHLIGHT_SCENARIO_CANCEL",
    "section": ".rodata"
  },
  {
    "address": "0x001852B9",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_EXE_MAKE_HIGHLIGHT_MOVIE_PREPARE",
    "section": ".rodata"
  },
  {
    "address": "0x001852F5",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_EXE_MAKE_HIGHLIGHT_MOVIE_START",
    "section": ".rodata"
  },
  {
    "address": "0x0018532F",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_EXE_MAKE_HIGHLIGHT_MOVIE_EXIT",
    "section": ".rodata"
  },
  {
    "address": "0x00185368",
    "value": "SDEVENT_INFO_SCALAR_PB_RET_EXE_MAKE_HIGHLIGHT_MOVIE_CANCEL",
    "section": ".rodata"
  },
  {
    "address": "0x001853A3",
    "value": "SDEVENT_INFO_SCALAR_PB_NOTIFY_HIGHLIGHT_MAKE_SCENARIO_CMP",
    "section": ".rodata"
  },
  {
    "address": "0x001853DD",
    "value": "SDEVENT_INFO_SCALAR_PB_NOTIFY_HIGHLIGHT_MAKE_MOVIE_CMP",
    "section": ".rodata"
  },
  {
    "address": "0x00185414",
    "value": "SDEVENT_INFO_SCALAR_PB_NOTIFY_HIGHLIGHT_MAKE_MOVIE_PROGRESS",
    "section": ".rodata"
  },
  {
    "address": "0x00185450",
    "value": "SDEVENT_INFO_SCALAR_PB_NOTIFY_HIGHLIGHT_MAKE_MOVIE_FINISHED",
    "section": ".rodata"
  },
  {
    "address": "0x0018548C",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_WB_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x001854B4",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_COLOR_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x001854DF",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_EXPOSURE_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0018550D",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_FOCUS_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x00185538",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_EXPOSURE_BIAS",
    "section": ".rodata"
  },
  {
    "address": "0x00185566",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_F_NUMBER",
    "section": ".rodata"
  },
  {
    "address": "0x0018558F",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_SHUTTER_SPEED",
    "section": ".rodata"
  },
  {
    "address": "0x001855BD",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_ISO_SPEED_RATE",
    "section": ".rodata"
  },
  {
    "address": "0x001855EC",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_ISO_GAIN_STATUS",
    "section": ".rodata"
  },
  {
    "address": "0x0018561B",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_AE_METER_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x00185649",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_AF_AREA_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x00185676",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_PICTURE_EFFECT",
    "section": ".rodata"
  },
  {
    "address": "0x001856A5",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_MANUAL_LENS_CORRECTION",
    "section": ".rodata"
  },
  {
    "address": "0x001856DC",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_SHUTTER_SPEED_LOW_LIMIT",
    "section": ".rodata"
  },
  {
    "address": "0x00185714",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_TOUCH_SPOT_COLOR",
    "section": ".rodata"
  },
  {
    "address": "0x00185745",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_TOUCH_SPOT_COLOR",
    "section": ".rodata"
  },
  {
    "address": "0x00185775",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_COLOR_CORRECT",
    "section": ".rodata"
  },
  {
    "address": "0x001857A3",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_FOCAL_LENGTH",
    "section": ".rodata"
  },
  {
    "address": "0x001857D0",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_LENS_SPEC",
    "section": ".rodata"
  },
  {
    "address": "0x001857FA",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_CUSTOM_WB_STBY",
    "section": ".rodata"
  },
  {
    "address": "0x00185828",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_CUSTOM_WB_CAPTURE",
    "section": ".rodata"
  },
  {
    "address": "0x00185859",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_CUSTOM_WB_SAVE",
    "section": ".rodata"
  },
  {
    "address": "0x00185887",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_CUSTOM_WB",
    "section": ".rodata"
  },
  {
    "address": "0x001858B1",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_FACE_FRAME_OUT_DISP",
    "section": ".rodata"
  },
  {
    "address": "0x001858E5",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_LENS_MOUNT_TYPE",
    "section": ".rodata"
  },
  {
    "address": "0x00185914",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_PHASE_DETECT_SENSOR_LENS_ADAPTOR",
    "section": ".rodata"
  },
  {
    "address": "0x00185954",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_DATA_EZOOM_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x00185980",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_DATA_FACE_SCAN_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x001859B0",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_TOUCH_FLEX_SPOT",
    "section": ".rodata"
  },
  {
    "address": "0x001859E0",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_AE_OUT_OF_RANGE",
    "section": ".rodata"
  },
  {
    "address": "0x00185A10",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_METERING_OUT_OF_RANGE",
    "section": ".rodata"
  },
  {
    "address": "0x00185A46",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_EV_ERROR",
    "section": ".rodata"
  },
  {
    "address": "0x00185A6F",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_AEL",
    "section": ".rodata"
  },
  {
    "address": "0x00185A93",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_LIVEVIEW_DISPLAY",
    "section": ".rodata"
  },
  {
    "address": "0x00185AC4",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_SHOOTING_PREVIEW_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x00185AFA",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_LENS_ID",
    "section": ".rodata"
  },
  {
    "address": "0x00185B22",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_SR_JUDGE",
    "section": ".rodata"
  },
  {
    "address": "0x00185B4A",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_POWER_ZOOM",
    "section": ".rodata"
  },
  {
    "address": "0x00185B74",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_PROGRAM_SHIFT",
    "section": ".rodata"
  },
  {
    "address": "0x00185BA1",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_MF_ASSIST_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x00185BD0",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_CAM_FOCUS_CHECK_EXPANSION",
    "section": ".rodata"
  },
  {
    "address": "0x00185C0A",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_CAM_FOCUS_CHECK_EXPANSION_START_STOP_REQ",
    "section": ".rodata"
  },
  {
    "address": "0x00185C53",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_SIRCS_REMOTE_CONTROL",
    "section": ".rodata"
  },
  {
    "address": "0x00185C88",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_CAMERA_GAIN",
    "section": ".rodata"
  },
  {
    "address": "0x00185CB4",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_WB_SHIFT",
    "section": ".rodata"
  },
  {
    "address": "0x00185CDD",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_FOCUS_POS",
    "section": ".rodata"
  },
  {
    "address": "0x00185D07",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_LENS_IRIS_RING_TYPE",
    "section": ".rodata"
  },
  {
    "address": "0x00185D3A",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_FLIP_IMAGE",
    "section": ".rodata"
  },
  {
    "address": "0x00185D65",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_DATA_PRO_COLOR_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x00185D94",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_DATA_TRACKING_FACE_REMEMBER_EXIT_CAM_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x00185DDA",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_STS_TOUCH_SCAN",
    "section": ".rodata"
  },
  {
    "address": "0x00185E05",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_STS_TRACKING",
    "section": ".rodata"
  },
  {
    "address": "0x00185E2E",
    "value": "SD_EVENT_INFO_SCALAR_CAMERA_DATA_STILL_VIEW_ANGLE",
    "section": ".rodata"
  },
  {
    "address": "0x00185E60",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_INFO_DATA_MOUNT_ADAPTER_FOCUS_TYPE",
    "section": ".rodata"
  },
  {
    "address": "0x00185E9E",
    "value": "SDEVENT_INFO_SCALAR_CAMERA_STS_LENS_SIZE",
    "section": ".rodata"
  },
  {
    "address": "0x00185EC7",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_STILLREC",
    "section": ".rodata"
  },
  {
    "address": "0x00185EF1",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_FOCUS",
    "section": ".rodata"
  },
  {
    "address": "0x00185F18",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_REMAIN",
    "section": ".rodata"
  },
  {
    "address": "0x00185F41",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_CAPTURE",
    "section": ".rodata"
  },
  {
    "address": "0x00185F6B",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STILL_SIZE_PIXEL",
    "section": ".rodata"
  },
  {
    "address": "0x00185F9E",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STILL_FORMAT",
    "section": ".rodata"
  },
  {
    "address": "0x00185FCD",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STROBE_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x00185FFB",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STROBE_EV_SHIFT",
    "section": ".rodata"
  },
  {
    "address": "0x0018602D",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_DRO_LEVEL",
    "section": ".rodata"
  },
  {
    "address": "0x00186059",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_HDR_LEVEL",
    "section": ".rodata"
  },
  {
    "address": "0x00186085",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_RED_EYE_REDUCTION_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x001860BE",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_AVIEW_TIME",
    "section": ".rodata"
  },
  {
    "address": "0x001860EB",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_CAM_INFO",
    "section": ".rodata"
  },
  {
    "address": "0x00186116",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_GPS_INFO",
    "section": ".rodata"
  },
  {
    "address": "0x00186141",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_REC_DATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018616C",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STILL_MAIN_SIZE",
    "section": ".rodata"
  },
  {
    "address": "0x0018619E",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_DRIVE_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x001861CB",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_BRACKET_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x001861FA",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_SELF_TIMER_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0018622C",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_SELF_TIMER_STATE",
    "section": ".rodata"
  },
  {
    "address": "0x0018625F",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_EXT_STROBE_A_MNT",
    "section": ".rodata"
  },
  {
    "address": "0x00186291",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_EXT_STROBE_E_MNT",
    "section": ".rodata"
  },
  {
    "address": "0x001862C3",
    "value": "SD_EVENT_INFO_SCALAR_STILLREC_STS_CHANGE_MIX_PB_MODE_ENABLE",
    "section": ".rodata"
  },
  {
    "address": "0x001862FF",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_CAPTURE",
    "section": ".rodata"
  },
  {
    "address": "0x00186328",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_STROBE_CHARGE",
    "section": ".rodata"
  },
  {
    "address": "0x00186357",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_AUTO_STROBE",
    "section": ".rodata"
  },
  {
    "address": "0x00186384",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_AF_LIGHT",
    "section": ".rodata"
  },
  {
    "address": "0x001863AE",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STEADYSHOT_STILL",
    "section": ".rodata"
  },
  {
    "address": "0x001863E1",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_DEVICE_READY",
    "section": ".rodata"
  },
  {
    "address": "0x0018640F",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_STROBE_POPUP",
    "section": ".rodata"
  },
  {
    "address": "0x0018643D",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_DIR_NAME",
    "section": ".rodata"
  },
  {
    "address": "0x00186468",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_FILE_NAME",
    "section": ".rodata"
  },
  {
    "address": "0x00186494",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_SELF_TIMER_RESULT",
    "section": ".rodata"
  },
  {
    "address": "0x001864C7",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_SOFT_SKIN_EFFECT_LEVEL",
    "section": ".rodata"
  },
  {
    "address": "0x00186500",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_STILL_COLOR_SPACE",
    "section": ".rodata"
  },
  {
    "address": "0x00186534",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_NR_LONG_EXP",
    "section": ".rodata"
  },
  {
    "address": "0x00186562",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_AUTO_REVIEW_TYPE",
    "section": ".rodata"
  },
  {
    "address": "0x00186594",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_MOTION_SHOT_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x001865C7",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_STS_MOTION_SHOT_RESULT",
    "section": ".rodata"
  },
  {
    "address": "0x001865FB",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_DATA_RAW_REC_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x0018662A",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_SET_SPINAL_REFLEX",
    "section": ".rodata"
  },
  {
    "address": "0x00186663",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_SET_RAW_CAPTURE",
    "section": ".rodata"
  },
  {
    "address": "0x0018669A",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_SET_FILE_EVENT_MODE",
    "section": ".rodata"
  },
  {
    "address": "0x001866D5",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_CREATE_STREAM",
    "section": ".rodata"
  },
  {
    "address": "0x0018670A",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_NOTIFY_CAPTURE_START",
    "section": ".rodata"
  },
  {
    "address": "0x00186742",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_NOTIFY_RAW_CAPTURE",
    "section": ".rodata"
  },
  {
    "address": "0x00186778",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_NOTIFY_JPEG_FILE",
    "section": ".rodata"
  },
  {
    "address": "0x001867AC",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_CHANGE_RELEASE_STATUS",
    "section": ".rodata"
  },
  {
    "address": "0x001867E9",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_EXPOSURE_COMPLETE",
    "section": ".rodata"
  },
  {
    "address": "0x0018681E",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_STORE_IMAGE_COMPLETE",
    "section": ".rodata"
  },
  {
    "address": "0x00186856",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_CAPTURE_STATUS_END",
    "section": ".rodata"
  },
  {
    "address": "0x0018688C",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_DISPLAY_STILL_IMAGE",
    "section": ".rodata"
  },
  {
    "address": "0x001868C7",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_SET_ADDITIONAL_DATA_SIZE",
    "section": ".rodata"
  },
  {
    "address": "0x00186907",
    "value": "SDEVENT_INFO_SCALAR_STILLREC_PATCH_RET_SET_EXIF_INFO",
    "section": ".rodata"
  },
  {
    "address": "0x0018693C",
    "value": "SDEVENT_INFO_MEDIA_IS_MEDIA_EXIST",
    "section": ".rodata"
  },
  {
    "address": "0x0018695E",
    "value": "SDEVENT_INFO_HAS_MEDIA_MOUNT_ERROR",
    "section": ".rodata"
  },
  {
    "address": "0x00186981",
    "value": "SDEVENT_INFO_CURRENT_MEDIA",
    "section": ".rodata"
  },
  {
    "address": "0x0018699C",
    "value": "SDEVENT_INFO_LIVE_STREAMING_MEDIA_TYPE_LIST",
    "section": ".rodata"
  },
  {
    "address": "0x001869C8",
    "value": "SDEVENT_INFO_IS_NEED_REPAIR",
    "section": ".rodata"
  },
  {
    "address": "0x001869E4",
    "value": "SDEVENT_INFO_REPAIR_MEDIA",
    "section": ".rodata"
  },
  {
    "address": "0x001869FE",
    "value": "SDEVENT_INFO_MEDIA_TYPE_LIST",
    "section": ".rodata"
  },
  {
    "address": "0x00186A1B",
    "value": "SDEVENT_INFO_REPAIR_STATUS_OF_BROWSE_REPAIR_MEDIA",
    "section": ".rodata"
  },
  {
    "address": "0x00186A4D",
    "value": "SDEVENT_INFO_IS_NEED_SALVAGE_OR_RESTORE",
    "section": ".rodata"
  },
  {
    "address": "0x00186A75",
    "value": "SDEVENT_INFO_NEED_SALVAGE_LIST",
    "section": ".rodata"
  },
  {
    "address": "0x00186A94",
    "value": "SDSEVENT_INFO_NEED_RESTORE_LIST",
    "section": ".rodata"
  },
  {
    "address": "0x00186AB4",
    "value": "SDEVENT_INFO_HISTOGRAM_DATA_SETTING",
    "section": ".rodata"
  },
  {
    "address": "0x00186AD8",
    "value": "SDEVENT_INFO_HISTOGRAM_DATA_HISTOGRAM",
    "section": ".rodata"
  },
  {
    "address": "0x00186AFE",
    "value": "SDEVENT_INFO_HISTOGRAM_DATA_PLAY_LAYOUT_CHANGED",
    "section": ".rodata"
  },
  {
    "address": "0x00186B2E",
    "value": "SDEVENT_INFO_DISPLAY_STATUS_PANEL_EVF",
    "section": ".rodata"
  },
  {
    "address": "0x00186B54",
    "value": "SDEVENT_INFO_DISPLAY_STATUS_EXT_EVF",
    "section": ".rodata"
  },
  {
    "address": "0x00186B78",
    "value": "SDEVENT_INFO_DISPLAY_DATA_LINEOUT",
    "section": ".rodata"
  },
  {
    "address": "0x00186B9A",
    "value": "SDEVENT_INFO_DISPLAY_DATA_OUTPUT_LINEOUT",
    "section": ".rodata"
  },
  {
    "address": "0x00186BC3",
    "value": "SDEVENT_INFO_DISPLAY_DATA_LINEOUT_RESOLUTION",
    "section": ".rodata"
  },
  {
    "address": "0x00186BF0",
    "value": "SDEVENT_INFO_DISPLAY_DATA_HDMI_FORMAT_HD",
    "section": ".rodata"
  },
  {
    "address": "0x00186C19",
    "value": "SDEVENT_INFO_DISPLAY_DATA_HDMI_FORMAT_SD",
    "section": ".rodata"
  },
  {
    "address": "0x00186C42",
    "value": "SDEVENT_INFO_DISPLAY_DATA_YUV_LAYOUT_WIDE",
    "section": ".rodata"
  },
  {
    "address": "0x00186C6C",
    "value": "SDEVENT_INFO_DISPLAY_DATA_VIEW_PATTERN",
    "section": ".rodata"
  },
  {
    "address": "0x00186C93",
    "value": "SDEVENT_INFO_DISPLAY_STATUS_OSD_OFF",
    "section": ".rodata"
  },
  {
    "address": "0x00186CB7",
    "value": "SDEVENT_INFO_DISPLAY_DATA_TCUB_DISP_OUT",
    "section": ".rodata"
  },
  {
    "address": "0x00186CDF",
    "value": "SD_EVENT_INFO_DISPLAY_DATA_VIEW_FRAME_RATE",
    "section": ".rodata"
  },
  {
    "address": "0x00186D0A",
    "value": "SDEVENT_INFO_GRID_LINE_DATA_YUVAREA",
    "section": ".rodata"
  },
  {
    "address": "0x00186D2E",
    "value": "SDEVENT_INFO_INH_WRAPPER_DATA_INH_DETAIL",
    "section": ".rodata"
  }
]
```

## Cross-version symbol differences

```json
{
  "a7_only_relevant_symbols": [],
  "a7ii_only_relevant_symbols": [
    "_ZN12SCALARDAEMON23SystemEventIssuerCamera17stopTrackingFocusEv",
    "_ZN12SCALARDAEMON30CameraEventFocusAreaInfoInitCbEv",
    "_ZN12SCALARDAEMON30CameraEventFocusPositionInitCbEv",
    "_ZN12SCALARDAEMON31CameraEventFocusPositionEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE",
    "_ZN12SCALARDAEMON31CameraEventTrackingFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE",
    "_ZN12SCALARDAEMON34CameraEventTrackingFocusInfoInitCbEv",
    "_ZN12SCALARDAEMON35CameraEventTrackingFocusInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  ],
  "shared_relevant_symbol_count": 34,
  "a7_focus_event_callback_object_count": 9,
  "a7ii_focus_event_callback_object_count": 12,
  "a7_focus_callback_relocation_count": 20,
  "a7ii_focus_callback_relocation_count": 30
}
```
