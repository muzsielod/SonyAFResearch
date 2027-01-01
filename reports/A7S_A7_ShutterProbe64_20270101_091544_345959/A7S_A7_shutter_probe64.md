# Probe 64 — constructor-installed method-table resolution
Read-only, hash-verified ELF/Thumb analysis of the candidate singleton constructors identified in Probe 63.
## A7
- Input: 21420748 bytes; SHA-256 `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`; verified.
- Constructor candidate: `0x4523b8`; table load `['0x4523c6', 'ldr', 'r3, [pc, #0x13c]']` resolves to `0xf85a60`.
- Candidate object-pointer store: `['0x4523da', 'str', 'r3, [r5], #0x18']`.
- Table section: `.rodata`; executable pointer entries: 4.
- Adjacent length-prefixed name candidate at `0xf85a70`: `TopologyManager`.
| Slot | Encoded pointer | Code target | Relocations |
|---|---|---|---|
| `0xf85a60` | `0x452271` | `0x452270` (`.text`) | .rel.dyn type 23 |
| `0xf85a64` | `0x4523a5` | `0x4523a4` (`.text`) | .rel.dyn type 23 |
| `0xf85a68` | `0x454fbd` | `0x454fbc` (`.text`) | .rel.dyn type 23 |
| `0xf85a6c` | `0x44f9bf` | `0x44f9be` (`.text`) | .rel.dyn type 23 |
### Entry 0 at 0x452270
```asm
0x452270 push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x452274 sub sp, #0x14
0x452276 ldr r3, [pc, #0x128]
0x452278 mov r4, r0
0x45227a add r7, sp, #0
0x45227c movs r1, #0x80
0x45227e str r3, [r0]
0x452280 ldr r0, [r0, #4]
0x452282 bl #0x4e9ab4
0x452286 add.w sl, r4, #0x78
```
### Entry 1 at 0x4523a4
```asm
0x4523a4 push {r3, r4, r7, lr}
0x4523a6 mov r4, r0
0x4523a8 add r7, sp, #0
0x4523aa bl #0x452270
0x4523ae mov r0, r4
0x4523b0 blx #0x192040
0x4523b4 mov r0, r4
0x4523b6 pop {r3, r4, r7, pc}
```
### Entry 2 at 0x454fbc
```asm
0x454fbc push {r4, r5, r7, lr}
0x454fbe sub sp, #8
0x454fc0 mov r5, r0
0x454fc2 add r7, sp, #8
0x454fc4 mov r4, r1
0x454fc6 cmp r1, #0
0x454fc8 beq.w #0x455214
0x454fcc mov r0, r1
0x454fce blx #0x18fce8
0x454fd2 ldr r3, [pc, #0x1b4]
```
### Entry 3 at 0x44f9be
```asm
0x44f9be push {r7, lr}
0x44f9c0 add r7, sp, #0
0x44f9c2 pop {r7, pc}
```
## A7S
- Input: 16184848 bytes; SHA-256 `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`; verified.
- Constructor candidate: `0x32be18`; table load `['0x32be26', 'ldr', 'r3, [pc, #0x13c]']` resolves to `0xba4b40`.
- Candidate object-pointer store: `['0x32be3a', 'str', 'r3, [r5], #0x18']`.
- Table section: `.rodata`; executable pointer entries: 4.
- Adjacent length-prefixed name candidate at `0xba4b50`: `TopologyManager`.
| Slot | Encoded pointer | Code target | Relocations |
|---|---|---|---|
| `0xba4b40` | `0x32bcd1` | `0x32bcd0` (`.text`) | .rel.dyn type 23 |
| `0xba4b44` | `0x32be05` | `0x32be04` (`.text`) | .rel.dyn type 23 |
| `0xba4b48` | `0x32dea5` | `0x32dea4` (`.text`) | .rel.dyn type 23 |
| `0xba4b4c` | `0x329c15` | `0x329c14` (`.text`) | .rel.dyn type 23 |
### Entry 0 at 0x32bcd0
```asm
0x32bcd0 push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x32bcd4 sub sp, #0x14
0x32bcd6 ldr r3, [pc, #0x128]
0x32bcd8 mov r4, r0
0x32bcda add r7, sp, #0
0x32bcdc movs r1, #0x80
0x32bcde str r3, [r0]
0x32bce0 ldr r0, [r0, #4]
0x32bce2 bl #0x378498
0x32bce6 add.w sl, r4, #0x78
```
### Entry 1 at 0x32be04
```asm
0x32be04 push {r3, r4, r7, lr}
0x32be06 mov r4, r0
0x32be08 add r7, sp, #0
0x32be0a bl #0x32bcd0
0x32be0e mov r0, r4
0x32be10 blx #0xe09f4
0x32be14 mov r0, r4
0x32be16 pop {r3, r4, r7, pc}
```
### Entry 2 at 0x32dea4
```asm
0x32dea4 push {r4, r5, r7, lr}
0x32dea6 sub sp, #8
0x32dea8 mov r5, r0
0x32deaa add r7, sp, #8
0x32deac mov r4, r1
0x32deae cmp r1, #0
0x32deb0 beq.w #0x32e0fc
0x32deb4 mov r0, r1
0x32deb6 blx #0xdeeb4
0x32deba ldr r3, [pc, #0x1b4]
```
### Entry 3 at 0x329c14
```asm
0x329c14 push {r7, lr}
0x329c16 add r7, sp, #0
0x329c18 pop {r7, pc}
```
## Interpretation limits
- Adjacent length-prefixed text is a class-name candidate, not proof of RTTI or ABI layout.
- Executable pointers and constructor stores do not establish runtime dispatch or method semantics.
- Relocation entries and bounded instruction previews do not reconstruct complete functions.
- Matching table layout across models does not prove equivalent behavior.
The same length-prefixed `TopologyManager` name candidate occurs next to both model-specific tables. This supports, but does not prove, that the Probe 63 candidate singleton is a TopologyManager object; no entry is identified as a Silent Shutter registration or capture callback by this probe.
