# Autonomous handoff: continue A7 / A7 II PhaseAF EyeFocus investigation

## Mission

Continue the Sony ILCE-7 firmware 3.20 vs ILCE-7M2 firmware 4.01 autofocus reverse-engineering project. The immediate objective is to establish the data-flow and execution path around the A7 II PhaseAF state selector, especially the numeric EyeFocus tag (9), and then compare the equivalent original A7 implementation.

This is static research only. Do not modify, patch, rebuild, sign, flash, or execute firmware on a camera. Do not start silent-shutter work; autofocus remains the sole active workstream.

Work autonomously within the repository and the files actually available in your agent workspace. Do not claim access to the user's local Windows folders unless they are mounted in your environment. Do not ask the user to upload proprietary Sony firmware images or libraries to this public repository.

## Read these reports first

1. `reports/AF_BACKPORT_PROGRESS.md` — chronological source of truth and project constraints.
2. `reports/A7II_AF_TBB_618EBA_v1_review.md` — review of the resolved table and state-tag correlation.
3. `reports/A7II_AF_TBB_618EBA_v1.json` and `.md` — exact resolver output.
4. `reports/A7_AF_avcam_state_codeflow_xrefs_v1.json` and `.md` — seeded disassembly and call/exit observations.
5. `reports/A7_AF_avcam_state_codeflow_xrefs_v1_review.md` — scanner limitations and corrected edge counts.
6. `reports/A7_AF_avcam_rtti_trace_v2.json`, `reports/A7_AF_avcam_state_ctor_xrefs.json` — class/vtable catalogue.
7. `reports/A7_AF_avcam_compare.json` — original image sizes and hashes.
8. `reports/avcam_tbb_resolve_v1.py` — resolver implementation.

Preserve prior reports. Do not rewrite or silently correct old raw evidence. Add a new versioned report for each new analysis and explain any correction in the review.

## Verified baseline facts

### A7 II AV-CAM identity

- File size: 12,127,544 bytes.
- SHA-256: `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`.
- Derived linked base: `0x43541000`.
- Offsets in the reports are linked-image/file offsets, not runtime absolute addresses.

The binary is deliberately not assumed to be present in the repository. Check the actual workspace. If it is absent, limit analysis to published reports or write a local-only tool that the user can run against their existing local AV-CAM file. Never fabricate results from an unavailable binary.

### PhaseAF state classes and slot-3 constants

The vtable report identifies these derived state classes and methods returning immediate values:

| Class | Slot-3 method | Constant |
|---|---:|---:|
| CPafStateNone | `0x618E30` | 1 |
| CPafStateNormal | `0x618E3A` | 2 |
| CPafStateS1 | `0x618E44` | 3 |
| CPafStateEnter | `0x618E4E` | 4 |
| CPafStateSelfTimer | `0x618E52` | 5 |
| CPafStateTrackSelect | `0x618E56` | 6 |
| CPafStateEyeStart | `0x618E5A` | 7 |
| CPafStateSmile | `0x618E5E` | 8 |
| CPafStateEyeFocus | `0x618E62` | 9 |

The identified derived state-class list has no class with constant 10. Do not assume what 10 means; investigate whether it is a sentinel, another state family, or an unlisted class.

### Resolved TBB at 0x618EBA

- Instruction: `TBB [PC, R3]` at `0x618EBA`.
- Table base: `0x618EBE`.
- Table bytes: `10 04 0A 08 0E 06 0C`.
- Immediately preceding index guard:
  - `0x618EB4: SUBS R3,#1`
  - `0x618EB6: CMP R3,#6`
  - `0x618EB8: BHI 0x618EDA`
- The table values are unsigned bytes; each is doubled and added to table base.

| Index | Destination | Value assigned to R3 |
|---:|---:|---:|
| 0 | `0x618EDE` | 9 |
| 1 | `0x618EC6` | 2 |
| 2 | `0x618ED2` | 3 |
| 3 | `0x618ECE` | 4 |
| 4 | `0x618EDA` | 1 |
| 5 | `0x618ECA` | 5 |
| 6 | `0x618ED6` | 10 |

Every case converges at `0x618EE0`, which stores R3 to `[R0 + 0x14]`.

### Enclosing method at 0x618EA6

Published seeded disassembly:

```asm
0x618ea6: ldr   r3, [r0, #4]
0x618ea8: cbnz  r3, #0x618eae
0x618eaa: adds  r3, #1
0x618eac: b     #0x618ee0
0x618eae: ldrb.w r2, [r0, #0x20]
0x618eb2: cbnz  r2, #0x618ede
0x618eb4: subs  r3, #1
0x618eb6: cmp   r3, #6
0x618eb8: bhi   #0x618eda
0x618eba: tbb   [pc, r3]
```

Interpretation of the observed paths:
- If word `[this + 0x4]` is zero, the method writes 1 to `[this + 0x14]`.
- If `[this + 0x4]` is nonzero and byte `[this + 0x20]` is nonzero, it selects 9 directly.
- Otherwise it decrements the word at `+0x4`, uses the seven-entry bounded lookup, and writes the selected value to `+0x14`.
- The value 9 exactly matches the slot-3 constant for CPafStateEyeFocus. This is a strong state-tag correlation, not yet proof that an EyeFocus object is constructed or activated.

## Highest-priority investigation tasks

### Task A — identify all credible readers/consumers of [this + 0x14]

Find code that reads the state tag written at `0x618EE0`.

Requirements:
- Prefer verified code regions, function starts seeded from RTTI/vtables, actual control-flow traversal, known call targets, relocation/dispatch metadata, and corroborated cross-references.
- Establish read/write instruction semantics and register provenance. A raw byte-pattern match alone is not a confirmed xref.
- Determine whether the field is compared against constants 1–10, used as an array/table index, passed to a state factory, or copied into another object/parameter.
- Find the consumer's callers and identify whether it can instantiate or select one of the known PhaseAF state classes.
- Report all relevant candidates with instruction addresses, function bounds/confidence, and evidence for the object's base register.
- Keep alternate object layouts/pointer aliases open until proven.

### Task B — trace the selector byte [this + 0x20]

A likely writer is the shared method at `0x618FC8`, used as slot 8 by the ten PhaseAF state vtables in the v2/constructor catalogue. Re-verify the complete instructions before using this as a firm conclusion.

Known disassembly:

```asm
0x618fc8: push    {r3, r4, r5, lr}
0x618fca: mov     r5, r1
0x618fcc: mov     r4, r0
0x618fce: adds    r0, #4
0x618fd0: bl      0x5FF824
0x618fd4: ldrb    r3, [r5, #0x18]
0x618fd6: cbz     r3, 0x618ff0
0x618fd8: ldr     r3, [r5, #0x1c]
0x618fda: cmp     r3, #1
0x618fdc: bne     0x618fee
0x618fde: ldrh    r2, [r5, #0x20]
0x618fe0: sub.w   r2, r2, #0x24c
0x618fe4: uxth    r2, r2
0x618fe6: cmp     r2, #1
0x618fe8: it      hi
0x618fea: movs    r3, #0
0x618fec: b       0x618ff0
0x618fee: movs    r3, #1
0x618ff0: strb.w  r3, [r4, #0x20]
0x618ff4: mov     r0, r4
0x618ff6: ldr     r3, [r4]
0x618ff8: ldr     r1, [r5, #0x14]
0x618ffa: ldr     r3, [r3, #0x30]
0x618ffc: blx     r3
0x618ffe: ldr     r3, [r4]
0x619000: mov     r0, r4
0x619002: mov     r1, r5
0x619004: ldr     r3, [r3, #0x10]
0x619006: blx     r3
0x619008: ldr     r3, [r4]
0x61900a: mov     r0, r4
0x61900c: mov     r1, r5
0x61900e: ldr     r3, [r3]
0x619010: blx     r3
0x619012: pop     {r3, r4, r5, pc}
```

Register facts:
- `r4` preserves original `r0` (the `this` pointer).
- `r5` preserves original `r1` (an input/argument object; exact type unknown).
- It calls `0x5FF824` with `r0 = this + 4`.
- It writes one byte to `[this + 0x20]`.
- Then it makes three virtual calls through the vtable at `[this]`, slots at byte offsets `+0x30`, `+0x10`, and `+0x00` respectively.

Carefully derive the conditional value written:
- If argument byte `[arg + 0x18]` is zero, the method reaches the store with R3=0.
- If it is nonzero and word `[arg + 0x1C]` is not 1, the branch sets R3=1.
- If it is nonzero and word `[arg + 0x1C]` equals 1, the halfword `[arg + 0x20]` is compared after subtracting `0x24C` and zero-extending to 16 bits; `R3` is set to zero when the result is unsigned-greater-than 1. Otherwise the nonzero byte loaded from `[arg + 0x18]` remains in R3.
- This is a candidate writer for the same `this + 0x20` byte read at `0x618EAE`. Verify the object identity and whether it is called on the relevant state object before asserting the data-flow link.

Tasks:
1. Disassemble and understand `0x5FF824` and the data/object passed as `this + 4`.
2. Find callers/references to `0x618FC8` or its vtable slot-8 virtual dispatch. Identify possible caller parameter producers.
3. Trace the argument object's fields `+0x18`, `+0x1C`, and `+0x20` backwards to their writers and semantics.
4. Resolve all three virtual calls, including the actual vtable classes/targets at runtime where statically possible.
5. Check whether this selector-byte writer is common framework housekeeping or whether it depends on an eye-specific event/condition.

### Task C — discover the consumer and the full PhaseAF state transition path

- Search for the code which consumes the `+0x14` tag and selects a state class/factory.
- Identify constructors, factory functions, placement-new/vptr initialization sequences, or a switch/dispatch table that maps 1–10 to states.
- Determine whether the EyeFocus vtable address point (`0xB2FE90`, RTTI cell `0xB2FE8C`) is referenced from a verified code path.
- Follow callers and upstream condition producers; do not conclude reachability merely because a vtable or typeinfo object exists.
- Distinguish state selection, object allocation/constructor dispatch, and actual subsequent execution of EyeFocus virtual methods.

### Task D — inspect the shared slot-8 path

- Analyze `0x618FC8`, direct call `0x5FF824`, and all three indirect virtual calls.
- Use their resolved targets and data flow to identify whether the method participates in state updates, AF mode configuration, face/eye result processing, or generic state framework operations.
- Do not infer semantic meaning from the numeric field offsets alone.

### Task E — compare with original A7

After the A7 II path is understood:
- Search the A7 AV-CAM/vtable/RTTI inventory for an equivalent state-tag selector and comparable object fields.
- Compare state enums/classes, writers, consumers, and transition paths.
- Do not presume absence solely because a symbol, string, or class name is absent.
- Determine which differences are genuine algorithmic changes versus state framework, parameter/event plumbing, model-specific support, or UI integration.

## Workspace and binary availability rule

Check whether the agent environment actually contains the original user-extracted A7 and A7 II AV-CAM images. Known original local paths are:

A7:
`extracted/A7/decrypted/firmware.tar_unpacked/0700_part_image/dev/nflasha3_unpacked_unpacked/av-cam.bin`

A7 II:
`extracted/A7M2/decrypted/fwtool_unpack_20261228_225805/firmware.tar_unpacked/0700_part_image/dev/nflasha3_unpacked_unpacked/av-cam.bin`

These paths may not exist in a GitHub-hosted agent workspace. Do not assume they do.

If binaries are unavailable:
- Continue with the published JSON/Markdown evidence and any source/script files in the repo.
- Clearly separate inferences possible from saved disassembly from questions that require the actual image.
- Write a deterministic, read-only local analysis tool in a versioned path such as `tools/` that uses the user's existing venv and local AV-CAM path.
- The tool must verify the image size and SHA-256 before processing, use Capstone with explicit ARM/Thumb mode and correct instruction alignment, avoid whole-blob raw opcode scanning, and produce compact JSON + Markdown outputs under the local `research/` directory.
- Include a complete copyable PowerShell command that writes outputs under the user's existing project `research/` folder. User can run it and commit only the textual report outputs. Do not require manual copy/paste of large logs.
- Do not invent results or treat an unexecuted tool as evidence.

## Scanner quality requirements

- Use existing parser/image metadata if present to determine verified executable regions and mode. Document exactly how code/data separation is established.
- Seed execution paths from known vtable function pointers, validated function entries, verified direct-call targets, and justified constructor/factory candidates.
- Correctly handle Thumb BL/BLX, conditional branches, CBZ/CBNZ, TBB/TBH, literal loads, PC-relative address calculations, and function returns.
- Preserve Thumb bit / code mode where relevant.
- Record indirect calls with vtable slot offset and receiver provenance. Resolve only when the relevant vtable/class is known.
- If no reliable function boundary or code/data separation is available, mark reference candidates as unverified. Do not label every data-blob decode as code.
- Record input image hash, tool version/hash, command line, decoded instruction counts, candidate confidence, and explicit limitations.
- Add focused unit/synthetic tests for branch arithmetic, endianness, Thumb PC rules, TBB/TBH table base and target calculations, vtable indexing, and register/base-object provenance.

## Deliverables

Work on a new branch named approximately `research/phaseaf-tag-consumer`; do not commit directly to `main`.

1. New versioned analysis tool(s), if needed, in `tools/`.
2. Compact result JSON and readable Markdown in `reports/`. Keep proprietary firmware images and derived raw payloads out of the repo.
3. A review report distinguishing confirmed instructions, inferred field relationships, unresolved runtime reachability, and hypotheses.
4. Update `reports/AF_BACKPORT_PROGRESS.md` with the new findings, exact report links, input hashes, remaining blockers, and next investigation.
5. Commit all textual tools/tests/reports on the branch and provide the branch name, commit SHA, changed-file list, and a concise evidence-based summary. Do not merge to main without the user's instruction.

## Conclusions that must not be overstated

At present, the evidence supports:
- A distinct A7 II PhaseAF EyeFocus class exists in RTTI/vtable metadata.
- Its slot-3 method returns 9.
- The TBB-enclosing method writes values to `[this + 0x14]`; one explicit condition and one table case select 9.
- A shared method at `0x618FC8` writes `[this + 0x20]` and is a plausible upstream producer of the selector byte consumed at `0x618EAE`, but object identity and call-path linkage still need proof.

The evidence does NOT yet establish:
- that `+0x20` specifically means eye detection or eye-priority;
- that the EyeFocus object is instantiated/reachable in normal A7 II operation;
- that the new state implements image processing, subject detection, or tracking;
- that the A7 II has a measurable autofocus performance gain attributable to this code;
- that any component is transplantable to the A7.

## Stop/go criteria

Do not propose a backport until there is:
1. a verified producer-to-consumer data-flow path for the state tag and selector;
2. a defensible constructor/factory and runtime-reachability path for EyeFocus;
3. a corresponding A7 path and evidence-based behavioral difference;
4. a dependency map covering code, object layouts, data, events, lens/sensor interfaces, and hardware assumptions;
5. a safe, reversible adaptation and validation plan.

Do not work on silent shutter until the autofocus investigation is complete.
