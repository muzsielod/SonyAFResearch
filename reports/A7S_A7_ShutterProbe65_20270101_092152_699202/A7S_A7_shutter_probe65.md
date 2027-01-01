# Probe 65 — TopologyManager event-lifecycle candidates
Read-only, hash-verified bounded Thumb windows cross-checked against adjacent diagnostic strings.
## A7
- Input: 21420748 bytes; SHA-256 `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`; verified.
### getObjLifeCycleFromEvent candidate at 0x44fc18
- Bounded decode: 90 bytes; matching log-string references: 3.
- Diagnostic strings: `0xf85a82` [WRPPR_TOPOLOGY] TM::getObjLifeCycleFromEvent() l_pPrmNumber==NULL | `0xf85ac5` [WRPPR_TOPOLOGY] TM::getObjLifeCycleFromEvent() l_pParamList==NULL | `0xf85b08` [WRPPR_TOPOLOGY] TM::getObjLifeCycleFromEvent() a_pEvent==NULL
- `r0` values passed to following helper calls: `0x57` at `0x44fc48` -> `0x44faa8`, `0x58` at `0x44fc58` -> `0x44faa8`, `0x59` at `0x44fc68` -> `0x44faa8`
- Calls: `0x44fc22` -> `0x18ff98`, `0x44fc2c` -> `0x44fc08`, `0x44fc44` -> `0x1911b8`, `0x44fc54` -> `0x1911b8`, `0x44fc64` -> `0x1911b8`, `0x44fc6a` -> `0x44faa8`
```asm
0x44fc18 push {r4, r5, r7, lr}
0x44fc1a mov r4, r1
0x44fc1c add r7, sp, #0
0x44fc1e cbz r1, #0x44fc5c
0x44fc20 mov r0, r1
0x44fc22 blx #0x18ff98
0x44fc26 mov r4, r0
0x44fc28 cbz r0, #0x44fc4c
0x44fc2a ldr r1, [pc, #0x48]
0x44fc2c bl #0x44fc08
0x44fc30 mov r4, r0
0x44fc32 cbz r0, #0x44fc3c
0x44fc34 pop.w {r4, r5, r7, lr}
0x44fc38 b.w #0x44fc00
0x44fc3c movs r0, #1
0x44fc3e movs r1, #0xa
0x44fc40 mov r2, r4
0x44fc42 ldr r3, [pc, #0x34]
0x44fc44 blx #0x1911b8
0x44fc48 movs r0, #0x57
0x44fc4a b #0x44fc6a
0x44fc4c movs r0, #1
0x44fc4e movs r1, #0xa
0x44fc50 mov r2, r4
0x44fc52 ldr r3, [pc, #0x28]
0x44fc54 blx #0x1911b8
0x44fc58 movs r0, #0x58
0x44fc5a b #0x44fc6a
0x44fc5c movs r0, #1
0x44fc5e movs r1, #0xa
0x44fc60 mov r2, r4
0x44fc62 ldr r3, [pc, #0x1c]
0x44fc64 blx #0x1911b8
0x44fc68 movs r0, #0x59
0x44fc6a bl #0x44faa8
0x44fc6e mov r0, r4
0x44fc70 pop {r4, r5, r7, pc}
```
### getTopLifeCycleFromEvent candidate at 0x44fc84
- Bounded decode: 90 bytes; matching log-string references: 3.
- Diagnostic strings: `0xf85b47` [WRPPR_TOPOLOGY] TM::getTopLifeCycleFromEvent() l_pPrmNumber==NULL | `0xf85b8a` [WRPPR_TOPOLOGY] TM::getTopLifeCycleFromEvent() l_pParamList==NULL | `0xf85bcd` [WRPPR_TOPOLOGY] TM::getTopLifeCycleFromEvent() a_pEvent==NULL
- `r0` values passed to following helper calls: `0x5a` at `0x44fcb4` -> `0x44faa8`, `0x5b` at `0x44fcc4` -> `0x44faa8`, `0x5c` at `0x44fcd4` -> `0x44faa8`
- Calls: `0x44fc8e` -> `0x18ff98`, `0x44fc98` -> `0x44fc08`, `0x44fcb0` -> `0x1911b8`, `0x44fcc0` -> `0x1911b8`, `0x44fcd0` -> `0x1911b8`, `0x44fcd6` -> `0x44faa8`
```asm
0x44fc84 push {r4, r5, r7, lr}
0x44fc86 mov r4, r1
0x44fc88 add r7, sp, #0
0x44fc8a cbz r1, #0x44fcc8
0x44fc8c mov r0, r1
0x44fc8e blx #0x18ff98
0x44fc92 mov r4, r0
0x44fc94 cbz r0, #0x44fcb8
0x44fc96 ldr r1, [pc, #0x48]
0x44fc98 bl #0x44fc08
0x44fc9c mov r4, r0
0x44fc9e cbz r0, #0x44fca8
0x44fca0 pop.w {r4, r5, r7, lr}
0x44fca4 b.w #0x44fc00
0x44fca8 movs r0, #1
0x44fcaa movs r1, #0xa
0x44fcac mov r2, r4
0x44fcae ldr r3, [pc, #0x34]
0x44fcb0 blx #0x1911b8
0x44fcb4 movs r0, #0x5a
0x44fcb6 b #0x44fcd6
0x44fcb8 movs r0, #1
0x44fcba movs r1, #0xa
0x44fcbc mov r2, r4
0x44fcbe ldr r3, [pc, #0x28]
0x44fcc0 blx #0x1911b8
0x44fcc4 movs r0, #0x5b
0x44fcc6 b #0x44fcd6
0x44fcc8 movs r0, #1
0x44fcca movs r1, #0xa
0x44fccc mov r2, r4
0x44fcce ldr r3, [pc, #0x1c]
0x44fcd0 blx #0x1911b8
0x44fcd4 movs r0, #0x5c
0x44fcd6 bl #0x44faa8
0x44fcda mov r0, r4
0x44fcdc pop {r4, r5, r7, pc}
```
## A7S
- Input: 16184848 bytes; SHA-256 `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`; verified.
### getObjLifeCycleFromEvent candidate at 0x329e20
- Bounded decode: 90 bytes; matching log-string references: 3.
- Diagnostic strings: `0xba4b62` [WRPPR_TOPOLOGY] TM::getObjLifeCycleFromEvent() l_pPrmNumber==NULL | `0xba4ba5` [WRPPR_TOPOLOGY] TM::getObjLifeCycleFromEvent() l_pParamList==NULL | `0xba4be8` [WRPPR_TOPOLOGY] TM::getObjLifeCycleFromEvent() a_pEvent==NULL
- `r0` values passed to following helper calls: `0x57` at `0x329e50` -> `0x329ce8`, `0x58` at `0x329e60` -> `0x329ce8`, `0x59` at `0x329e70` -> `0x329ce8`
- Calls: `0x329e2a` -> `0xdf0cc`, `0x329e34` -> `0x2ea1c0`, `0x329e4c` -> `0xdfea8`, `0x329e5c` -> `0xdfea8`, `0x329e6c` -> `0xdfea8`, `0x329e72` -> `0x329ce8`
```asm
0x329e20 push {r4, r5, r7, lr}
0x329e22 mov r4, r1
0x329e24 add r7, sp, #0
0x329e26 cbz r1, #0x329e64
0x329e28 mov r0, r1
0x329e2a blx #0xdf0cc
0x329e2e mov r4, r0
0x329e30 cbz r0, #0x329e54
0x329e32 ldr r1, [pc, #0x48]
0x329e34 bl #0x2ea1c0
0x329e38 mov r4, r0
0x329e3a cbz r0, #0x329e44
0x329e3c pop.w {r4, r5, r7, lr}
0x329e40 b.w #0x2ea1b8
0x329e44 movs r0, #1
0x329e46 movs r1, #0xa
0x329e48 mov r2, r4
0x329e4a ldr r3, [pc, #0x34]
0x329e4c blx #0xdfea8
0x329e50 movs r0, #0x57
0x329e52 b #0x329e72
0x329e54 movs r0, #1
0x329e56 movs r1, #0xa
0x329e58 mov r2, r4
0x329e5a ldr r3, [pc, #0x28]
0x329e5c blx #0xdfea8
0x329e60 movs r0, #0x58
0x329e62 b #0x329e72
0x329e64 movs r0, #1
0x329e66 movs r1, #0xa
0x329e68 mov r2, r4
0x329e6a ldr r3, [pc, #0x1c]
0x329e6c blx #0xdfea8
0x329e70 movs r0, #0x59
0x329e72 bl #0x329ce8
0x329e76 mov r0, r4
0x329e78 pop {r4, r5, r7, pc}
```
### getTopLifeCycleFromEvent candidate at 0x329e8c
- Bounded decode: 90 bytes; matching log-string references: 3.
- Diagnostic strings: `0xba4c27` [WRPPR_TOPOLOGY] TM::getTopLifeCycleFromEvent() l_pPrmNumber==NULL | `0xba4c6a` [WRPPR_TOPOLOGY] TM::getTopLifeCycleFromEvent() l_pParamList==NULL | `0xba4cad` [WRPPR_TOPOLOGY] TM::getTopLifeCycleFromEvent() a_pEvent==NULL
- `r0` values passed to following helper calls: `0x5a` at `0x329ebc` -> `0x329ce8`, `0x5b` at `0x329ecc` -> `0x329ce8`, `0x5c` at `0x329edc` -> `0x329ce8`
- Calls: `0x329e96` -> `0xdf0cc`, `0x329ea0` -> `0x2ea1c0`, `0x329eb8` -> `0xdfea8`, `0x329ec8` -> `0xdfea8`, `0x329ed8` -> `0xdfea8`, `0x329ede` -> `0x329ce8`
```asm
0x329e8c push {r4, r5, r7, lr}
0x329e8e mov r4, r1
0x329e90 add r7, sp, #0
0x329e92 cbz r1, #0x329ed0
0x329e94 mov r0, r1
0x329e96 blx #0xdf0cc
0x329e9a mov r4, r0
0x329e9c cbz r0, #0x329ec0
0x329e9e ldr r1, [pc, #0x48]
0x329ea0 bl #0x2ea1c0
0x329ea4 mov r4, r0
0x329ea6 cbz r0, #0x329eb0
0x329ea8 pop.w {r4, r5, r7, lr}
0x329eac b.w #0x2ea1b8
0x329eb0 movs r0, #1
0x329eb2 movs r1, #0xa
0x329eb4 mov r2, r4
0x329eb6 ldr r3, [pc, #0x34]
0x329eb8 blx #0xdfea8
0x329ebc movs r0, #0x5a
0x329ebe b #0x329ede
0x329ec0 movs r0, #1
0x329ec2 movs r1, #0xa
0x329ec4 mov r2, r4
0x329ec6 ldr r3, [pc, #0x28]
0x329ec8 blx #0xdfea8
0x329ecc movs r0, #0x5b
0x329ece b #0x329ede
0x329ed0 movs r0, #1
0x329ed2 movs r1, #0xa
0x329ed4 mov r2, r4
0x329ed6 ldr r3, [pc, #0x1c]
0x329ed8 blx #0xdfea8
0x329edc movs r0, #0x5c
0x329ede bl #0x329ce8
0x329ee2 mov r0, r4
0x329ee4 pop {r4, r5, r7, pc}
```
## Interpretation limits
- The decoded windows use candidate method boundaries and do not simulate conditional branches.
- Log labels and NULL-path helper arguments do not prove a successful registry lookup or event callback.
- The numeric 0x5B helper-argument candidate is not evidence of identity with the separate Silent Shutter command 0x5B.
- No path from these lifecycle helpers to the Silent Shutter setter, sensor mode, or curtain control is established.
The paired function names and NULL diagnostics support that this code handles event-lifecycle queries in the TopologyManager diagnostic family. The observed `0x57`–`0x5C` immediates are passed in r0 to a common helper on bounded NULL/error branches; in particular, `0x5B` here is a helper-argument candidate, not a demonstrated Silent Shutter event dispatch. No successful event-to-capture path is shown.
