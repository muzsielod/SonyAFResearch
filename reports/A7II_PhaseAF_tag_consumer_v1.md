# A7 / A7 II PhaseAF tag-consumer and selector trace

**Scope:** Read-only static analysis of local AV-CAM images. No firmware changes.

## Input verification

- **A7:** `extracted/A7/decrypted/firmware.tar_unpacked/0700_part_image/dev/nflasha3_unpacked_unpacked/av-cam.bin`; 10,884,172 bytes; SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54` (verified).
- **A7 II:** `extracted/A7M2/decrypted/fwtool_unpack_20261228_225805/firmware.tar_unpacked/0700_part_image/dev/nflasha3_unpacked_unpacked/av-cam.bin`; 12,127,544 bytes; SHA-256 `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4` (verified).

Tool: `avcam_phaseaf_trace_v1.py` v1.0.0; SHA-256 `b549ff85d9e84a140f49984379b810b23ce5c43f8b0f23b9993a7584eb7df32f`; Capstone 5.0.7; explicit ARM Thumb mode.

## Confirmed A7 II data flow

- `0x618FC8` is slot 8 in 10 PhaseAF vtables, including EyeFocus. `r4` preserves incoming `r0` (`this`); `r5` preserves incoming `r1` (argument object).
- It calls `0x5FF824` with `r0=this+4`, `r1=argument`. The helper copies six fields covering the first 16 bytes of the argument into offsets `+0x4` through `+0x13`.
- The selector byte is written at `0x618ff0` to `[this+0x20]`; `0x618EAE` reads `[this+0x20]` in the tag-selection methods.
- Selector rule: `0 if arg[0x18]==0; otherwise 1 if arg[0x1c]!=1; otherwise preserve arg[0x18] only when (arg_u16[0x20]-0x24c) modulo 65536 is 0 or 1; else 0`. The 16-bit subtraction wraps before the unsigned comparison; thus the special halfword values are exactly `0x24c` and `0x24d`. A nonzero input byte can be preserved.
- This confirms a shared PhaseAF selector writer and a same-layout read, but does not identify the flag's semantic name.

### State tag at `+0x14`

| Writer entry | Vtable owner(s) | Tag behavior |
|---|---|---|
| `0x618e86` | CPafStateNone | [this+4]==0 -> 1; otherwise [this+0x20]==0 -> 0, nonzero -> 9 |
| `0x618ea6` | CPafStateTrackSelect, CPafStateS1, CPafStateNormal, CPafStateEnter, CPafStateSelfTimer, CPafStateEyeFocus | [this+4]==0 -> 1; otherwise selector nonzero -> 9; else TBB remap |
| `0x618f44` | CPafStateEyeStart | [this+4]==0 -> 1; otherwise selector zero -> 7, nonzero -> 9 |
| `0x618f5c` | CPafStateSmile | [this+4]==0 -> 1; otherwise selector zero -> 8, nonzero -> 9 |

The bounded TBB at `0x618EBA` has table base `0x618EBE` and maps indexes `0..6` to tags `[9, 2, 3, 4, 1, 5, 10]`; out-of-range values fall back to 1. The output 9 is not exclusive to one writer: the EyeStart, Smile, None, and shared selector paths can also write 9.

**Consumer result:** No verified read of `[this+0x14]` was found in the examined state-vtable methods. The `+0x14` loads at `0x618FF8` and `0x618FB8` use `r5` (the incoming argument), not the preserved receiver `r4/r0`. The load at `0x618FB8` is statically bypassed because its direct callee `0x62A910` returns zero and the caller immediately exits on zero. These are not established consumers of the tag written through `r0`.

## Three virtual calls from `0x618FC8`

| Call | Vtable byte offset | Slot | EyeFocus target |
|---|---:|---:|---|
| `0x618ffc` | `0x30` | 13 | `0x35ce10` |
| `0x619006` | `0x10` | 5 | `0x618e20` |
| `0x619010` | `0x0` | 1 | `0x618f74` |

The RTTI-derived vtable catalogue resolves each slot for all ten known PhaseAF classes (see the JSON `indirect_calls.mapping`). For EyeFocus the targets are slot 13 `0x35CE10`, slot 5 `0x618E20`, and slot 1 `0x618F74`. The inspected portions are shared state bookkeeping, a return-only method, and a counter/field cleanup method; none establishes eye-detection or image processing.

`0x5FF824` is a fixed sequence of word/halfword loads and stores, copying 16 bytes from the argument into `this+4`. It contains no call and does not copy the `+0x14` tag.

## Original A7 comparison

- No `CPafStateEyeFocus` class is present in the examined A7 state-vtable inventory (9 classes; A7 II has 10).
- The A7 shared selector is `0x570340` (slot 6 in 9 state vtables). It classifies an argument byte at `+0x1a`, uses the same `+0x1c == 1` and `0x24c/0x24d` halfword test, and writes `[this+0x40]`; the A7 II uses argument `+0x18` and writes `[this+0x20]`.
- A7 state-like values are written at `+0x34` by three inspected methods: None (`0x5701E4`), EyeStart (`0x5702E4`), and Smile (`0x5702FC`). Their zero/nonzero selector cases parallel the A7 II None/EyeStart/Smile cases, but A7 uses `+0x40` and `+0x34`, while A7 II uses `+0x20` and `+0x14`. The class hierarchy, field offsets, slot numbers, helper-copy shape, and downstream dispatch are not identical.
- This establishes a structural analogue, not an equivalent EyeFocus factory or a transplantable implementation.

## Reachability and blockers

- EyeFocus RTTI/vtable metadata and slot-3 value 9 are established. A consumer of the written `+0x14` value, a constructor/factory that selects EyeFocus, and normal-operation activation are not.
- The tag value 10 remains unmatched in the known state-class set.
- A complete image-wide consumer scan remains unproven: prior broad xrefs do not establish a verified executable map, so this report limits conclusions to the seeded vtable methods and exact decoded call path.
- Next: obtain a verified full code/data map or independent function boundaries, then trace references to the tag field and EyeFocus vtable through the state manager and caller-side parameter producers.

## Reproduction

Run from the repository root with the existing local firmware-analysis virtual environment and the two local AV-CAM paths:

```powershell
$source = 'C:\Users\Muzsi\Desktop\Projects\_A7_Improvements'
$python = Join-Path $source 'tools\fwtool-venv\Scripts\python.exe'
$a7 = Join-Path $source 'extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin'
$a7ii = Join-Path $source 'extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin'
& $python .\tools\avcam_phaseaf_trace_v1.py --a7 $a7 --a7ii $a7ii --catalog .\reports\A7_AF_avcam_state_ctor_xrefs.json --output-prefix .\reports\A7II_PhaseAF_tag_consumer_v1
```

The tool reads the local inputs without modifying them, rejects size/hash mismatches, and writes only the versioned textual JSON/Markdown outputs under `reports\`.

## Evidence limitations

- Inputs were opened read-only; no firmware bytes were changed or copied into the repository.
- The broad whole-image xref reports are candidate inventories, not a verified executable map.
- No full-image consumer search is claimed; conclusions are limited to verified instructions and the cited vtable-seeded method catalogue.
- Static mappings do not prove a method is called at runtime.
- The meanings of selector inputs 0x24c/0x24d, state tag 10, and the +0x22 state byte remain unknown.
- The analysis does not identify an image-processing algorithm or establish an autofocus performance gain.
