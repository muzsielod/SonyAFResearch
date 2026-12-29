# A7 II PhaseAF TBB dispatch resolution

Static, read-only analysis of the AV-CAM image. No firmware changes are made.

## Image verification
- File: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin`
- Size: `12,127,544` bytes
- SHA-256: `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`
- Expected SHA-256: `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`
- Verification: **passed**

## TBB and table
- Instruction: `tbb [pc, r3]` at `0x618eba`
- Table base: `0x618ebe` (Thumb PC = instruction address + 4)
- Table bytes: `10 04 0a 08 0e 06 0c`
- Entry count: 7
- Index bound evidence: `[{'address': '0x618eb4', 'mnemonic': 'subs', 'op_str': 'r3, #1'}, {'address': '0x618eb6', 'mnemonic': 'cmp', 'op_str': 'r3, #6'}, {'address': '0x618eb8', 'mnemonic': 'bhi', 'op_str': '#0x618eda'}]`

For TBB, each unsigned table byte is doubled and added to the table base.
The preceding `SUBS r3,#1; CMP r3,#6; BHI fallback` bounds the index to 0..6.

| Index | Byte | Displacement (byte × 2) | Target offset |
|---:|---:|---:|---:|
| 0 | `0x10` | `0x20` | `0x618ede` |
| 1 | `0x04` | `0x8` | `0x618ec6` |
| 2 | `0x0a` | `0x14` | `0x618ed2` |
| 3 | `0x08` | `0x10` | `0x618ece` |
| 4 | `0x0e` | `0x1c` | `0x618eda` |
| 5 | `0x06` | `0xc` | `0x618eca` |
| 6 | `0x0c` | `0x18` | `0x618ed6` |

## Destination previews

### Index 0 → `0x618ede`

```asm
0x618ede: movs     r3, #9
0x618ee0: str      r3, [r0, #0x14]
0x618ee2: bx       lr
```

### Index 1 → `0x618ec6`

```asm
0x618ec6: movs     r3, #2
0x618ec8: b        #0x618ee0
```

### Index 2 → `0x618ed2`

```asm
0x618ed2: movs     r3, #3
0x618ed4: b        #0x618ee0
```

### Index 3 → `0x618ece`

```asm
0x618ece: movs     r3, #4
0x618ed0: b        #0x618ee0
```

### Index 4 → `0x618eda`

```asm
0x618eda: movs     r3, #1
0x618edc: b        #0x618ee0
```

### Index 5 → `0x618eca`

```asm
0x618eca: movs     r3, #5
0x618ecc: b        #0x618ee0
```

### Index 6 → `0x618ed6`

```asm
0x618ed6: movs     r3, #0xa
0x618ed8: b        #0x618ee0
```

## Interpretation limits
- Targets are file offsets in the AV-CAM linked-image coordinate system.
- These are bounded linear previews, not full control-flow graphs.
- The table does not by itself establish which case executes at runtime or the semantic meaning of each state value.
- Runtime reachability and state-object construction remain separate questions.
