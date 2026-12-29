# A7 / A7 II LIRO loader trace review

- **Date:** 2026-12-29
- **Scope:** Review of the already-published A7 / A7 II im.elf and liro.ko static trace. No firmware binaries were modified.
- **Raw report:** reports/A7II_LIRO_loader_trace_v1.md and .json
- **Raw report commit:** 2302dbf859f88348fa2203f1638ee7c389e48ca0
- **Tool:** tools/liro_loader_trace_v1.py; reported SHA-256 b35dddf4306a164ffb568c15eb933006c453abb7a0ca507eebe0db161c60bb4b.

## Input identity

| Input | Size | SHA-256 |
|---|---:|---|
| A7 im.elf | 23,108 | 1878e474c04fea3599657e60e67b12ac529195d74244a50884d7f6a5ff179a7d |
| A7 liro.ko | 65,160 | 7846c11c02d81397284abe6822d00749c45797a3abbb04369004a4b041016a1d |
| A7 II im.elf | 23,168 | 33d629a30d02d5d3cc93ccd7efdabb6e68f39cda494d6f5765d043aa1ef295ff |
| A7 II liro.ko | 64,632 | 901b1e9186680ca3660bb23863de85db073852fd0873b70b4cd4f3e34bb210c6 |

## Findings supported by the trace

### 1. The AV-CAM loader configuration is present in im.elf

Both im.elf images contain the strings:

- fn=/system/av-cam.bin load=1 debug=1
- %s adr=0x%x %s %s

The trace identified PC-relative literal-pointer references in executable .text sections:

| Model | Configuration string reference | Format-string reference |
|---|---:|---:|
| A7 | 0xB3DC | 0xB3E2 |
| A7 II | 0xB50C | 0xB512 |

The surrounding instruction windows include a call through the PLT (0x909C on A7 and 0x9160 on A7 II). The raw report does not resolve those PLT entries to imported symbol names or trace the source of the adr argument. These references therefore establish a configuration/logging path, not the upstream address producer.

### 2. LIRO explicitly accepts an externally supplied firmware destination

Both liro.ko images expose module-parameter metadata for:

- adr:uint
- load:int
- fn:string

The liro_init function has the same 348-byte size and instruction layout in both versions. In the inspected disassembly it:

- reads the address value from the LIRO global parameter block at [r4 + 0x2C];
- branches to the "Address not set, firmware will no be loaded!" message if that value is zero;
- otherwise adds 0xC0000000 to the supplied value and stores the converted address in the task context.

The tsk_entry function is also the same size (940 bytes) in both versions. It uses the configured filename field (the fn parameter) with filp_open, reads the file using vfs_read, and uses the address field at global offset +0x2C as its destination buffer. Its strings include "Load firmware %s to %x".

This establishes that LIRO expects a destination address supplied as a module parameter and uses it when loading the firmware file. It does not establish who supplies the value, how the value is chosen, or whether the AV-CAM image is rebased or relocated after the load.

### 3. The sampled LIRO loader implementations are largely shared, with one material mapping difference

Selected function sizes match between A7 and A7 II for liro_init (348 bytes), tsk_entry (940), arch_init (48), init_module (48), get_cp_start (36), tsk_entry_2nd (260), liro_resume (608), and liro_suspend (452).

The os_init_mapping function differs:

- A7: 384 bytes, with a nontrivial page-table/mapping routine.
- A7 II: 16 bytes, a prologue/return stub in the inspected function body.

arch_init calls this function conditionally in both images. The trace does not establish the semantic name of the controlling module field or why this mapping implementation differs. Treat this as a loader/platform difference, not as evidence of an autofocus algorithm change.


### 4. Supplementary im.elf address-source trace

Two additional, already-committed reports extend the original loader trace:

- `reports/A7II_im_elf_adr_source_trace_v1.md` / `.json`, commit `8631847912b5b43b5a8c134365695a41f41e513f`; tool SHA-256 `4205d7aa7aa7d8de52158f7271aa85ff990a31145a6e3b8c56c894f23499ac40`.
- `reports/A7II_im_elf_plt_adr_source_v1.md` / `.json`, commit `51466612e08a15d587df7ff27b2db61bde044426`; tool SHA-256 `ab527676a77ed45720fbe8aa146f73fb1780e3c398723c996f4851fe1fadddbd`.

The saved EHABI-bounded caller disassembly shows the A7 function range `0xB368..0xB430` and the A7 II range `0xB498..0xB560`. In both versions:

- A stack field at `r7+0x404` is initialized to zero, then passed as the output buffer to a PLT call (`0x8E80` on A7; `0x8F44` on A7 II). The field is read afterwards, and if it equals `0xFFFFFFFF`, a second PLT call is made (`0x8E80` again with a different key; the second call target in A7 II is likewise `0x8F44`).
- The two key values are loaded from literal words `0xFA007C` and `0xFA0076`. If the fallback read path also fails, a literal `0xC2F00000` is stored into the field.
- The field at `r7+0x404` is then passed as the `%x` argument to the format string `%s adr=0x%x %s %s`, and the formatted text is passed to a wrapper function (`0xB2D0` on A7; `0xB400` on A7 II).
- This narrows the source of the LIRO `adr` text parameter to a value fetched through a backup/configuration read path, with a second key and a constant fallback. It does not reveal what the key identifiers mean or whether the fetched value is the final runtime load address.

The separate PLT report inventories the ordered `.rel.plt` symbols and disassembles candidate PLT targets, but its section-size heuristic retains multiple possible header/stride layouts. Accordingly, `Backup_read` is a candidate for the two key-read calls, and `snprintf` is a candidate for the format call; neither import name is promoted to a unique confirmed mapping by these reports. The format string and register/stack argument setup are consistent with a snprintf-style call, but the PLT layout still needs a definitive resolution.

## What remains unresolved

1. The caller-side source is narrowed to a stack field populated by two PLT calls using key values 0xFA007C and 0xFA0076, with a fallback literal 0xC2F00000. The exact key semantics and read-function import remain unresolved.
2. The format-string call that constructs the adr parameter has a snprintf-compatible argument setup, but the saved PLT layout alternatives do not uniquely establish the imported symbol.
3. The selected value at runtime on either camera is not known; the fallback constant is not proof of the normal configured value or of the final memory address.
4. The reports do not establish whether AV-CAM receives runtime fixups/relocations, nor do they identify a PhaseAF constructor or EyeFocus vptr initialization path.
5. The loader comparison does not identify a subject-detection, phase-data, tracking, motion-prediction, or focus-control algorithm improvement.

## Review of the attempted rerun

The later logging runner stopped at its no-overwrite guard because both v1 report files were already present in the worktree and tracked on the research branch. It stopped before running the regression tests or tracer; it did not alter the existing report pair and did not generate a new LIRO run log. The existing report pair was already committed by 2302dbf859f88348fa2203f1638ee7c389e48ca0.

The reports directory currently has the prior backup-callback transcript, but no matching LIRO trace transcript. Do not represent the failed rerun as a successful test or analysis run.

## Next research direction

Return to the autofocus-specific objective. The LIRO address source is now narrowed to values read through a backup/configuration path, but its keys, PLT import mappings, and final runtime address are still unresolved. Prioritize the AF state-machine constructors and the A7 II PhaseAF state-tag consumer; use the known MarioAfcState constructor pattern as a code-generation reference when searching for PhaseAF vptr initialization. Compare the corresponding A7 path.

No backport, firmware modification, or camera-side experiment is justified by this loader trace.
