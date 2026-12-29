# A7 II PhaseAF TBB dispatch review

**Target:** Sony ILCE-7M2 firmware 4.01, AV-CAM image  
**Analysis:** Static, read-only; no firmware modifications  
**TBB instruction:** `0x618EBA`, `TBB [PC, R3]`  
**Table base:** `0x618EBE`  
**Input image SHA-256:** `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`

## 1. Verified table

The table bytes at `0x618EBE` are:

`10 04 0A 08 0E 06 0C`

For Thumb TBB, each unsigned byte is multiplied by two and added to the table base. The seven calculated destinations agree with the independently decoded instructions in the published resolver output.

| Index | Byte | Destination | Instruction at destination | Value written to [r0 + 0x14] |
|---:|---:|---:|---|---:|
| 0 | `0x10` | `0x618EDE` | `MOVS r3,#9` | 9 |
| 1 | `0x04` | `0x618EC6` | `MOVS r3,#2` | 2 |
| 2 | `0x0A` | `0x618ED2` | `MOVS r3,#3` | 3 |
| 3 | `0x08` | `0x618ECE` | `MOVS r3,#4` | 4 |
| 4 | `0x0E` | `0x618EDA` | `MOVS r3,#1` | 1 |
| 5 | `0x06` | `0x618ECA` | `MOVS r3,#5` | 5 |
| 6 | `0x0C` | `0x618ED6` | `MOVS r3,#10` | 10 |

All cases converge on `0x618EE0`, which stores the selected value to object offset `+0x14`. Index 0 falls through to that store; the other table cases branch to it.

## 2. Bounds and selection logic

The dispatch sequence at `0x618EB4–0x618EBA` is:

```asm
0x618eb4: subs r3, #1
0x618eb6: cmp  r3, #6
0x618eb8: bhi  0x618eda
0x618eba: tbb  [pc, r3]
```

This bounds the table index to unsigned values 0 through 6. The fallback at `0x618EDA` sets the output value to 1.

The enclosing method at `0x618EA6` contains two additional paths:

- It first reads a word at object offset `+0x4`. If that value is zero, it increments it to 1 and stores 1 at `+0x14`, bypassing the TBB.
- If the word at `+0x4` is nonzero, it reads a byte at object offset `+0x20`. If that byte is nonzero, it selects value 9 directly. Otherwise it decrements the word at `+0x4` and uses the bounded table/fallback sequence.

Thus, for nonzero `[r0 + 0x4]`, a nonzero byte at `[r0 + 0x20]` selects 9; when that byte is zero, the lookup maps selector values 1–7 to `[9, 2, 3, 4, 1, 5, 10]`, with larger values falling back to 1.

## 3. Correlation with PhaseAF state identifiers

The same A7 II PhaseAF vtable analysis identified slot-3 methods that return these immediate constants:

| State class | Slot-3 method | Returned value |
|---|---:|---:|
| `CPafStateNone` | `0x618E30` | 1 |
| `CPafStateNormal` | `0x618E3A` | 2 |
| `CPafStateS1` | `0x618E44` | 3 |
| `CPafStateEnter` | `0x618E4E` | 4 |
| `CPafStateSelfTimer` | `0x618E52` | 5 |
| `CPafStateTrackSelect` | `0x618E56` | 6 |
| `CPafStateEyeStart` | `0x618E5A` | 7 |
| `CPafStateSmile` | `0x618E5E` | 8 |
| `CPafStateEyeFocus` | `0x618E62` | 9 |

The table output values 1–5 and 9 therefore match the constants returned by the corresponding discovered state-class slot-3 methods. In particular, output value 9 is a strong numeric match for `CPafStateEyeFocus`. Output value 10 has no corresponding class among the nine derived PhaseAF state classes listed above.

This makes it reasonable to interpret the `+0x14` output as a PhaseAF state-type/tag selection value. That interpretation is strongly supported by the exact constant correspondence, but the field's formal name and its consumer have not yet been identified.

## 4. What this establishes about EyeFocus

This is stronger evidence than the earlier vtable-only result:

- A shared method used in slot 7 by multiple PhaseAF state classes writes a state-like value to object offset `+0x14`.
- One condition in that method explicitly selects numeric value 9.
- The value 9 matches the value returned by the EyeFocus class's slot-3 method at `0x618E62`.
- One ordinary table case also selects 9.

This establishes a **static state-selection path to the EyeFocus numeric identifier** within the shared PhaseAF method. It does not yet establish that the selector flag at `+0x20` means “eye detected” or “eye focus requested”, nor that the downstream code constructs or activates an EyeFocus object in normal camera operation.

The table itself is not an image-processing or phase-detection algorithm. It is a small selector/remapping mechanism.

## 5. Remaining work

1. Trace reads of the selector/result fields, especially `[object + 0x14]`, to find the consumer or state factory.
2. Identify the semantic meaning and writers of the byte at `[object + 0x20]`.
3. Investigate shared PhaseAF method `0x618FC8`, its direct call to `0x5FF824`, and the three indirect virtual calls.
4. Establish whether the EyeFocus state can be selected and constructed on an actual A7 II execution path.
5. Compare the equivalent A7 state-selection logic before considering any backport.

## Evidence limits

All addresses are AV-CAM linked-image file offsets. The results are static disassembly; they do not prove a runtime path, camera setting, actual detection event, or measured autofocus performance improvement. No firmware has been modified.
