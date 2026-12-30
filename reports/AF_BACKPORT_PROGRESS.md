# Autofocus backport progress log

**Last updated:** 2026-12-29  
**Target:** Sony α7 / ILCE-7, firmware 3.20  
**Reference:** Sony α7 II / ILCE-7M2, firmware 4.01  
**Repository:** [SonyAFResearch](https://github.com/muzsielod/SonyAFResearch)  
**Status:** Static reverse engineering; no firmware modifications or camera-side experiments.

## Purpose

Maintain a chronological, evidence-linked record of the autofocus investigation and eventual backport decision. This document is a project index and status summary; detailed technical evidence remains in the individual reports listed below.

The objective is **not** to transplant the α7 II firmware wholesale. It is to determine whether a specific later-generation autofocus behaviour can be understood and safely adapted to the original α7 architecture.

## Safety and evidence rules

- Static analysis only during the current research phase. Do not modify or flash camera firmware.
- Keep proprietary Sony firmware payloads, keys, and non-redistributable binaries out of this repository.
- Preserve the original α7 implementation as the baseline.
- Treat strings, source-path metadata, function-size changes, and unverified instruction candidates as leads, not proof of executable behaviour.
- Distinguish algorithmic changes from command/control plumbing, UI feedback, calibration, and hardware-specific behaviour.
- Do not claim an autofocus performance gain until repeatable measurements demonstrate it.
- A successful static build or structurally valid image would not, by itself, establish safe camera compatibility.

## Current high-level status

| Workstream | Status | Interpretation |
|---|---|---|
| Firmware/package reconnaissance | Substantial progress | Both firmware trees and key metadata have been examined locally. |
| Cross-library AF inventory | Completed initial pass | Candidate AF libraries and symbols identified. |
| AF command/control path | Investigated | A7 and A7 II command/event differences documented. |
| Event registration and callbacks | Investigated | Registration chain and additional A7 II callback families traced. |
| Lens communicator comparison | Initial comparison complete | 18 selected normalized methods matched; no clear low-level lens-communicator improvement established. |
| AV-CAM inventory and string comparison | Initial pass complete | AF-related metadata and source-path differences identified. |
| PhaseAF state/vtable analysis | Initial pass complete | A7 II has an expanded state family, including a distinct EyeFocus class. |
| MarioAfc state-family comparison | New constructor-pattern lead | Both generations have the same nine MarioAfc state class names. Their derived slot-1 methods contain a PC-relative table-based vptr setup pattern; A7 II Scan has an additional vtable slot. This provides a calibration pattern for PhaseAF constructor discovery, not evidence of an AF gain. |
| PhaseAF constructor-idiom trace | Seeded-only tool, tests, and logged runner prepared; local execution pending | Inspects only RTTI-derived Thumb vtable method entries and direct Thumb BL targets from the existing seeded control-flow trace. It Capstone-validates the PC-relative vptr sequence and computed table target; it does not scan arbitrary image bytes or claim runtime activation. |
| State constructor/factory reachability | Not established; PC-relative constructor scanner prepared | A MarioAfcState-derived slot-1 idiom supplies a concrete Thumb table-based vptr-construction pattern. A constrained local scanner now validates that exact sequence and matches computed vptrs against RTTI vtables; execution and caller reachability remain pending. |
| LIRO loader and module analysis | Address source narrowed to backup/config reads; exact PLT imports and runtime value unresolved | `im.elf` reads a stack field through two keyed PLT calls (`0xFA007C`, fallback `0xFA0076`) and uses `0xC2F00000` if both fail. The format call is snprintf-compatible, but PLT layout alternatives remain. LIRO consumes `adr` as its destination. This remains loader plumbing, not an AF improvement. |
| Seeded control-flow xref analysis | Follow-up completed; consumer unresolved | The shared A7 II selector writer, its argument predicate, `0x5FF824`, TBB outputs, and all three indirect slot mappings were decoded. No receiver-based `+0x14` consumer was found in the examined state-vtable methods. |
| Specific performance-enhancing algorithm | Not identified | Current evidence does not establish which code implements Sony's claimed AF improvement. |
| Backport design/implementation | Not started | Must wait for algorithm and dependency evidence. |
| Performance/hardware validation | Not started | No measured improvement. |

## Investigation chronology and findings

### 1. Firmware reconnaissance and cross-generation inventory

- Compared the original α7 firmware 3.20 with α7 II firmware 4.01.
- Identified relevant components including `libObj.so`, `libScalarDaemon.so`, `libcamera.so`, and `libInfraLensCommunicator.so`.
- A firmware-wide scan covered 1,259 A7 files (644 ELF files; 43 AF-candidate ELF files) and 1,536 A7 II files (731 ELF files; 46 AF-candidate ELF files).
- Important qualification: strings found in non-ELF data files do not establish that the data contains executable AF logic.

Supporting reports:
- `reports/A7_AF_firmware_wide_scan.md`
- `reports/A7_AF_firmware_wide_scan.json`

### 2. A7 autofocus control path

Recorded A7-side functions and paths include:

- `CommandProcessorCameraAutoFocus::SyncProcessor::extractSDComMessage()` at `0xFEA14`, including handling of parameter ID `0x42`.
- `CommandProcessorCameraAutoFocus::SyncProcessor::execute()` at `0xFEB34`.
- `focusStartForStill()` at `0xE3618`; `focusStartForMovie()` at `0xE1B84`.
- `afStartForStill(int,int)` at `0xE2480`; `afStartForMovie(int,int)` at `0xE241E`.
- Existing focus-area geometry and flexible-spot APIs.
- The A7 camera HAL already handles common focus events, including focus done, standard focus, focus light, focus start, and focus-area information.

These findings establish existing control infrastructure, not an AF performance advantage.

### 3. A7 II command and event additions

Identified A7 II additions include:

- `libcamera.so`: `startTrackingFocus(int,int)` at `0x1D72C` and `startOneShotFocusDrive(int,int)` at `0x1DB80`.
- New command/message IDs include `0x1042` (start tracking), `0x1043` (stop tracking), and `0x103F` (one-shot focus drive).
- New HAL handling for tracking-focus information and focus-position events.
- `libScalarDaemon.so`: new start/stop tracking and one-shot focus-drive command processors and corresponding event-issuer methods.
- Additional callbacks use ParameterStorage IDs `0x12F4`, `0x12F5`, `0x1301`, `0x1302`, `0x1304`, and `0x1305`, mapping information into outgoing SDCom parameters.

Interpretation: these are concrete control/event-interface differences. Their presence alone does not prove a faster or more accurate underlying AF algorithm.

### 4. Event registration investigation

- Traced the A7 II model registration chain through `SystemModelGroup::registerAllModelEvents()`, model `registerModelEvents()`, `SystemModelInfo::registerEvent()`, and `SDEventMap::registerEventId`.
- Traced SDCom event creation and observer/parameter-observer registration through `EventDispatcher`, `SDComEvent`, and `ParameterStorage`.
- Corrected an earlier interpretation: `SDComEvent::initialize()` is called by the constructor in both firmware versions. The A7 II additionally calls `EventDispatcher::initializeSDComEvent()` from `openSDCom()` as a second initialization pass.
- The A7 II has additional focus-position, tracking-focus parameter, and tracking-focus-info callback descriptors.
- Traced the A7 II stop-tracking path through the command processor, PLT, issuer, and common event issuer. The local model event ID 13 is not a global event ID.

Interpretation: event infrastructure is better understood, but it remains necessary to prove how the algorithm consumes and produces these events.

### 5. Lens communicator comparison

- 18 selected normalized `libInfraLensCommunicator.so` methods matched between the A7 and A7 II.
- No clear low-level lens-command communicator change has been established from this selected comparison.
- Do not generalize this result to every lens-related component or every possible method.

### 6. AV-CAM inventory and PhaseAF state family

Inventory facts:

- A7 `av-cam.bin`: 10,884,172 bytes; SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`.
- A7 II `av-cam.bin`: 12,127,544 bytes; SHA-256 `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`.
- Both are ORIL images with header version word 4; header pointers yielded the same derived linked base, `0x43541000`.
- The A7 II contains additional AF-related strings and source-path metadata, including tracking-related and face-related paths. These are leads, not proof that a given source file or algorithm is present and active.

PhaseAF observations:

- The A7 contains state classes including `CPafStateTrackSelect`, `CPafStateEyeStart`, and `MarioAfcStateTracking`.
- The A7 II contains an expanded/nested `PhaseAF::State` family, including `CPafStateEyeFocus`, as well as EyeStart, Normal, TrackSelect, and other states.
- Corrected RTTI/vtable analysis identified 9 candidate PhaseAF state tables in A7 and 10 in A7 II.
- The A7 II EyeFocus vtable is at address point `0xB2FE90` (RTTI cell `0xB2FE8C`); EyeStart address point `0xB2FE50`.
- The A7 EyeStart address point is `0xA0A9B0`.
- A7 II EyeFocus differs from EyeStart in selected virtual slots. Its unique method at `0x618F74` appears, from the inspected instructions, to implement state/countdown transition handling rather than image processing. Another differing method at `0x618E62` returns the value 9.
- This establishes a distinct state class and some distinct transition semantics. It does **not** establish that A7 lacks eye detection, that the A7 II state is activated in normal operation, or that it is the source of a measurable AF improvement.

Supporting reports:
- `reports/A7_AF_avcam_compare.md`
- `reports/A7_AF_avcam_compare.json`
- `reports/A7_AF_avcam_xrefs.md`
- `reports/A7_AF_avcam_xrefs.json`
- `reports/A7_AF_avcam_rtti_trace.md`
- `reports/A7_AF_avcam_rtti_trace.json`
- `reports/A7_AF_avcam_rtti_trace_v2.md`
- `reports/A7_AF_avcam_rtti_trace_v2.json`
- `reports/A7_AF_avcam_state_ctor_xrefs.md`
- `reports/A7_AF_avcam_state_ctor_xrefs.json`

### 7. Instruction-reference scan: limitations and correction

- The initial state instruction-xref scanner reported 29 A7 and 41 A7 II instruction-reference candidates.
- The scanner prefiltered raw bytes across the complete AV-CAM blob rather than restricting decoding to verified code regions. Many candidates decode as implausible instructions and may be data interpreted as code.
- Therefore, the 29/41 figures are **unverified candidates**, not confirmed cross-references.
- One more plausible A7 II call at `0x618EE8` targets `0x618E66`, a method shared by multiple PhaseAF states. It does not establish a constructor or EyeFocus activation.
- No direct vtable address-point word occurrences were found by that scan.
- No EyeFocus-specific method reference was established.

Supporting reports:
- `reports/A7_AF_avcam_state_instruction_xrefs.md`
- `reports/A7_AF_avcam_state_instruction_xrefs.json`

### 8. Seeded code-flow scan: first execution and review

The seeded scanner was run against both local AV-CAM images and the two generated reports were published:

- `reports/A7_AF_avcam_state_codeflow_xrefs_v1.md`
- `reports/A7_AF_avcam_state_codeflow_xrefs_v1.json`

Input hashes matched the previously inventoried images. The scanner decoded 28 unique vtable method entries / 283 instructions summed across seeds for A7, and 41 entries / 484 instructions for A7 II.

Important report correction: the raw report's `direct_call_edge_count` values (38 A7 / 63 A7 II) aggregate all recorded exits, not just direct calls. The records classify 6 A7 / 22 A7 II as actual direct BL or immediate BLX calls; 2 / 4 as BLX-register indirect calls; 1 table dispatch per side; and 29 / 36 BX-LR returns. The field name and Markdown section title are over-broad; `call_kind` is authoritative. The raw report has been preserved, and the correction is documented in the review report.

EyeFocus findings:

- The A7 II EyeFocus-only slot-1 method at `0x618F74` manipulates object state fields (`+4` and `+8`) and has no calls or image-processing loop in its decoded body. It is consistent with state/countdown handling, not an AF image-analysis algorithm.
- EyeFocus slot 3 at `0x618E62` returns 9; EyeStart's corresponding method at `0x618E5A` returns 7; Normal's at `0x618E3A` returns 2. The values' semantics remain unknown.
- EyeFocus slot 7 uses `0x618EA6`, which is shared with Normal, TrackSelect, S1, Enter and SelfTimer. It contains a TBB dispatch at `0x618EBA`, which this scan did not resolve.
- EyeFocus slot 8 uses `0x618FC8`, shared across all ten PhaseAF states. It calls `0x5FF824` and makes three indirect virtual calls. This is a shared path, not evidence of EyeFocus-specific detection.
- The seeded decoded paths contained zero matches to the catalogued vtable/method/RTTI addresses. No direct call to EyeFocus-only method `0x618F74` was found.

Interpretation: the A7 II EyeFocus class and some distinct state-management semantics are statically established. Its constructor/factory, runtime selection, and activation are not. This scan does not identify the subject-detection, tracking, or motion-estimation algorithm and does not establish a performance improvement.

The review and limitations are recorded in `reports/A7_AF_avcam_state_codeflow_xrefs_v1_review.md`.

**Next targeted work:** trace the state-tag value written at object offset `+0x14` to its consumer/factory; identify the writer and meaning of the byte at `+0x20`; inspect `0x5FF824` and the three indirect virtual calls from shared method `0x618FC8`; then establish whether the EyeFocus state can be constructed and activated. Keep backport design and silent-shutter work deferred.
### 9. A7 II PhaseAF TBB dispatch resolution

The targeted resolver was run against the A7 II AV-CAM image. Its file size and SHA-256 matched the established inventory (`12,127,544` bytes; `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`). The `TBB [PC, R3]` at `0x618EBA` uses table base `0x618EBE`; the seven table bytes are `10 04 0A 08 0E 06 0C`.

- The bounded index sequence is `SUBS r3,#1; CMP r3,#6; BHI 0x618EDA`; valid table indices are 0–6, with out-of-range values falling back to output tag 1.
- The seven cases write `[9, 2, 3, 4, 1, 5, 10]` to object offset `+0x14`.
- The enclosing method at `0x618EA6` writes 1 directly when `[object + 0x4]` is zero. When it is nonzero, a nonzero byte at `[object + 0x20]` selects 9 directly; otherwise the bounded lookup maps the decremented `+0x4` value.
- These output values correlate exactly with the constants returned by slot-3 methods for known PhaseAF states: None=1, Normal=2, S1=3, Enter=4, SelfTimer=5, TrackSelect=6, EyeStart=7, Smile=8, EyeFocus=9. Value 10 has no match among the nine identified derived state classes.
- This is strong evidence that the method writes a PhaseAF state-type/tag value. It also establishes a static selection route to numeric value 9, matching EyeFocus. The semantic meaning of `[object + 0x20]`, the `+0x14` consumer, and actual EyeFocus construction/activation remain unproven.

Supporting reports:
- `reports/A7II_AF_TBB_618EBA_v1.md`
- `reports/A7II_AF_TBB_618EBA_v1.json`
- `reports/A7II_AF_TBB_618EBA_v1_review.md`
- Resolver: `reports/avcam_tbb_resolve_v1.py`

**Next:** see section 10 for the tag-consumer and selector follow-up.

### 10. A7 / A7 II tag-consumer and selector follow-up

The user's local source directory, `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements`, was available read-only. Both AV-CAM images were present and matched the established identities:

- A7: 10,884,172 bytes; SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`.
- A7 II: 12,127,544 bytes; SHA-256 `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`.

No firmware images were copied into this repository or modified. The read-only analysis tool and result artifacts are:

- `tools/avcam_phaseaf_trace_v1.py`
- `tests/test_avcam_phaseaf_trace_v1.py`
- `reports/A7II_PhaseAF_tag_consumer_v1.json`
- `reports/A7II_PhaseAF_tag_consumer_v1.md`
- `reports/A7II_PhaseAF_tag_consumer_v1_review.md`

Findings:

- `0x618FC8` is slot 8 in all ten A7 II PhaseAF state vtables. It copies 16 bytes from its argument into `this+4` through `this+0x13` via `0x5FF824`, computes a selector byte from argument offsets `+0x18`, `+0x1c`, and `+0x20`, and stores it at `[this+0x20]`. When the halfword at argument `+0x20` is gated by `[arg+0x1c] == 1`, only `0x24c` and `0x24d` preserve a nonzero input byte; other values clear it.
- The selector read at `0x618EAE` uses the same state-object base and field offset. This supports a same-layout producer/read relationship, but does not name the selector's semantics or prove the two methods execute in sequence.
- The state tag writers at `0x618E86`, `0x618EA6`, `0x618F44`, and `0x618F5C` write `[this+0x14]`. The TBB at `0x618EBA` maps `[9,2,3,4,1,5,10]`; tag 9 is also selected by the None, EyeStart, Smile, and shared selector paths, so it is not unique evidence of EyeFocus activation.
- No verified read of `[this+0x14]` by the same `this` object was found in the examined state-vtable methods. The `+0x14` load in `0x618FC8` is from preserved argument register `r5` and is passed to slot 13; a second load in `0x618F96` is bypassed because its direct callee `0x62A910` returns zero. Neither establishes consumption of the written tag.
- The three indirect calls in `0x618FC8` dispatch through vtable byte offsets `+0x30`, `+0x10`, and `+0x00` (slots 13, 5, and 1). For EyeFocus the catalogued targets are `0x35CE10`, `0x618E20`, and `0x618F74`. This is shared state housekeeping, not evidence of an eye-detection algorithm.
- The original A7 has a related but non-identical selector at `0x570340`: argument byte `+0x1a` and selector field `this+0x40`, with the same `+0x1c == 1` and `0x24c/0x24d` halfword test. Its inspected None, EyeStart, and Smile tag methods write at `this+0x34`; no EyeFocus class is present in the examined A7 state-vtable inventory. The differences in layouts, slots, copy-helper behavior, and downstream dispatch prevent treating this as a proven equivalent factory.
- EyeFocus RTTI/vtable metadata remains established, but no state-tag consumer, constructor/factory, normal-operation reachability, or image-processing path was verified. Tag 10 also remains unmatched.

The tool uses Capstone 5.0.7 in explicit ARM Thumb mode and verifies both image sizes and SHA-256 values before analysis. Its unit suite covers selector branch semantics, unsigned halfword wrap, TBB PC/base arithmetic, and vtable slot numbering. Tool SHA-256: `b549ff85d9e84a140f49984379b810b23ce5c43f8b0f23b9993a7584eb7df32f`. The JSON records the same tool hash and reproduction command; only text analysis artifacts are intended for commit.

The app-managed branch is `muzsielod-research/phaseaf-tag-consumer`; the requested unprefixed branch name was not available through this worktree, and the user authorized continuing on this prefixed non-main branch.

**Next:** establish the exact A7/A7 II LIRO loading and relocation behaviour from their own `im.elf` and `liro.ko`, then use that evidence to guide a wider AV-CAM vtable/factory search. Keep performance and backport claims deferred.

### 11. PhaseAF vtable address-point initialization probe

The read-only probe was run against the same verified A7 and A7 II AV-CAM inputs:

- A7: 10,884,172 bytes; SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`.
- A7 II: 12,127,544 bytes; SHA-256 `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`.
- Nine A7 and ten A7 II PhaseAF vtable address points were checked, including A7 II EyeFocus at file offset `0xb2fe90` / linked-address candidate `0x44070e90`.
- No exact absolute-address or file-offset occurrences were found for any address point in either full AV-CAM blob.
- No same-register Thumb MOVW/MOVT pair within the tool's 0x40-byte window was found for any address point.
- This is a bounded negative result. It does not exclude ADR/ADD construction, literal-pool arithmetic, runtime relocation/fixup, table-index lookup, or initialization from code outside AV-CAM.

Supporting outputs:
- `reports/A7II_PhaseAF_vptr_init_probe_v1.md`
- `reports/A7II_PhaseAF_vptr_init_probe_v1.json`
- `tools/avcam_vptr_init_probe_v1.py`
- `tests/test_avcam_vptr_init_probe_v1.py`

The read-only LIRO inventory was run against all four local files and its outputs were pushed to the research branch. The runner verified these exact file identities:

- A7 `im.elf`: 23,108 bytes; SHA-256 `1878e474c04fea3599657e60e67b12ac529195d74244a50884d7f6a5ff179a7d`.
- A7 `liro.ko`: 65,160 bytes; SHA-256 `7846c11c02d81397284abe6822d00749c45797a3abbb04369004a4b041016a1d`.
- A7 II `im.elf`: 23,168 bytes; SHA-256 `33d629a30d02d5d3cc93ccd7efdabb6e68f39cda494d6f5765d043aa1ef295ff`.
- A7 II `liro.ko`: 64,632 bytes; SHA-256 `901b1e9186680ca3660bb23863de85db073852fd0873b70b4cd4f3e34bb210c6`.

Inventory findings:

- Both `im.elf` files are ARM ELF32 `ET_EXEC`; both `liro.ko` files are ARM ELF32 `ET_REL`.
- Both `im.elf` executables contain `fn=/system/av-cam.bin load=1 debug=1` and the format string `%s adr=0x%x %s %s`.
- Both LIRO modules contain parameter metadata for `adr:uint` and `load:int`, plus `/proc/liro/start`, `Load firmware %s to %x`, and `Address not set, firmware will no be loaded!`.
- The inventory records 59 A7 / 60 A7 II relocations in `im.elf`, and 1,408 A7 / 1,401 A7 II relocations in `liro.ko`.
- Several key LIRO function offsets match across the two modules, including `liro_resume` at `0xe8`, `liro_suspend` at `0x348`, and `init_module` at `0x538`. The A7 II `liro_proc_init` starts at `0x578`, versus `0x6e8` on A7.

Interpretation: both generations expose a LIRO interface that accepts a firmware address and a load option. The inventory does **not** show which exact code supplies `adr`, the runtime address selected on each camera, or whether the AV-CAM image is rebased or otherwise fixed up. No relocation was applied.

Supporting outputs and tool:
- `reports/A7II_LIRO_loader_inventory_v1.md`
- `reports/A7II_LIRO_loader_inventory_v1.json`
- `tools/avcam_liro_loader_inventory_v1.py`
- `tests/test_avcam_liro_loader_inventory_v1.py`
- Inventory report commit: `0a1d5fb7a596b53f618fffcdde6099af5c6c1043`
- The five inventory unit tests passed.

**Next:** trace the AV-CAM configuration string references inside `im.elf`, and the LIRO module-parameter, initialization, string-reference, and relocation paths inside `liro.ko`. This is the purpose of the new tracer in section 12.

### 12. LIRO configuration and initialization trace preparation

A second read-only tool and unit-test file have been added to the research branch:

- `tools/liro_loader_trace_v1.py`
- `tests/test_liro_loader_trace_v1.py`
- Final tool revision: `c468bd4d697f2d2fa8c64e77b1ca06596a9f3b22` (includes a guard to ignore Capstone skipdata pseudo-instructions).
- Test revision: `cb75b60f7a0ba3d3af3a5d5e7454e04a532bcdb1` (includes a direct-script import-path bootstrap).

The tracer verifies the exact A7/A7 II `im.elf` and `liro.ko` sizes and hashes before analysis. It uses Capstone to scan executable `im.elf` sections in ARM and Thumb modes for PC-relative references to the AV-CAM configuration strings, and uses pyelftools to inspect LIRO function symbols, initialization code, module parameters, and relevant `ET_REL` relocations. It resolves section-symbol `R_ARM_ABS32` addends to candidate strings without applying relocations. It also emits disassembly for selected initialization functions and any function owning a resolved string relocation.

The tracer has **not yet been run** against the local firmware files. Its planned outputs are:

- `reports/A7II_LIRO_loader_trace_v1.md`
- `reports/A7II_LIRO_loader_trace_v1.json`

Its xref scan is deliberately bounded: an ARM/Thumb decode candidate is not automatically a reachable instruction. The follow-up must verify surrounding control flow before making loader-address or runtime claims.

**Next:** run the new tracer locally, review its output for the code that constructs and supplies `adr`, and follow the LIRO load/entry path far enough to determine whether AV-CAM addresses are fixed, dynamically selected, or adjusted after loading. Then revisit the AV-CAM vtable/factory search with those constraints.


### 13. LIRO configuration and initialization trace — run and review

The A7 / A7 II tracer output was already present on the research branch and was reviewed rather than overwritten. The raw report pair was committed in `2302dbf859f88348fa2203f1638ee7c389e48ca0`:

- `reports/A7II_LIRO_loader_trace_v1.json`
- `reports/A7II_LIRO_loader_trace_v1.md`
- Tool SHA-256: `b35dddf4306a164ffb568c15eb933006c453abb7a0ca507eebe0db161c60bb4b`.
- Review: `reports/A7II_LIRO_loader_trace_v1_review.md`, commit `aa38548aa907a51b5fd7ca5bd1ac4e1090160851`.

The report records the four input sizes and SHA-256 values from section 11. Findings supported by the saved disassembly:

- A7 `im.elf` has PC-relative literal-pointer references to the AV-CAM configuration string and `adr` format string at `0xB3DC` and `0xB3E2`; A7 II has corresponding references at `0xB50C` and `0xB512`.
- The respective call paths include PLT calls at A7 `0x909C` and A7 II `0x9160`. The trace did not resolve these entries to imported symbol names or trace the source of the `adr` argument.
- Both LIRO modules expose `adr:uint`, `load:int`, and `fn:string` parameters.
- Both versions have matching 348-byte `liro_init` and 940-byte `tsk_entry` functions in the inspected implementation. `liro_init` reads the supplied address from the LIRO parameter block, skips loading if it is zero, and otherwise adds `0xC0000000` before storing the converted address in task context. `tsk_entry` opens the configured filename, reads with `vfs_read`, and uses the address field as the destination.
- A7 `os_init_mapping` is 384 bytes and contains a nontrivial mapping routine; the A7 II counterpart is a 16-byte prologue/return stub. The trigger and relevance to AV-CAM fixups remain unresolved. This is a loader/platform difference, not evidence of an AF improvement.

Interpretation: LIRO's externally supplied destination parameter and the file-loading path are supported by instruction-level evidence. The report does not identify who supplies `adr`, the final runtime address selected on either camera, or any AV-CAM relocation/fixup mechanism. It does not resolve PhaseAF constructors, the `+0x14` tag consumer, or EyeFocus runtime reachability.

The later logging-runner attempt stopped at its no-overwrite guard because both v1 report files were already tracked in the worktree. It stopped before regression tests or analysis and did not generate a new LIRO run log. The existing report pair was preserved; the failed attempt is not counted as a successful test run.

**Next:** return to the AF-specific investigation. Establish credible readers of the A7 II state tag written at `+0x14`, trace any consumer into its callers, state manager, and factory, and compare the corresponding A7 path. Do not infer reachability from raw instruction candidates or vtable metadata alone.

### 14. Address-source refinement and state-constructor pattern discovery

Supplementary LIRO address-source reports were already present on the research branch and were reviewed:

- `reports/A7II_im_elf_adr_source_trace_v1.md` / `.json`, commit `8631847912b5b43b5a8c134365695a41f41e513f`; tool SHA-256 `4205d7aa7aa7d8de52158f7271aa85ff990a31145a6e3b8c56c894f23499ac40`.
- `reports/A7II_im_elf_plt_adr_source_v1.md` / `.json`, commit `51466612e08a15d587df7ff27b2db61bde044426`; tool SHA-256 `ab527676a77ed45720fbe8aa146f73fb1780e3c398723c996f4851fe1fadddbd`.
- Their interpretation and limitations are appended to `reports/A7II_LIRO_loader_trace_v1_review.md` (commit `1950a1744c9cdf297988a28b44e84b8c44ca11a3`).

Address-source findings:

- A7 EHABI-bounded caller range: `0xB368..0xB430`; A7 II: `0xB498..0xB560`.
- Both caller functions initialize stack field `[r7+0x404]`, pass it as an output buffer to a PLT call, and later read the returned value. The first call uses literal key `0xFA007C`; if the result is `0xFFFFFFFF`, a second keyed read uses `0xFA0076`. If the fallback also fails, the code stores literal `0xC2F00000`.
- The selected field is passed to the `%x` conversion in `%s adr=0x%x %s %s`, then the formatted string reaches a wrapper that performs the LIRO setup.
- The candidate PLT layout maps the read calls to `Backup_read` and the format call to `snprintf`, but alternate header/stride interpretations produce competing symbols. Keep those names as candidates, not confirmed imports. The key meanings and final runtime address are still unknown.

An additional structural comparison was made from `reports/A7_AF_avcam_rtti_trace_v2.json`:

- A7 has 18 catalogued AF state type names: nine `CPafState` classes and nine `MarioAfcState` classes.
- A7 II has 19: ten PhaseAF `CPafState` classes (including the distinct `CPafStateEyeFocus`) and the same nine `MarioAfcState` class names.
- Both generations' derived `MarioAfcState` slot-1 methods show the same constructor-like Thumb sequence: PC-relative literals are combined with a table lookup, the result is incremented by 8 and stored to `[r0]`, then the method calls the base `MarioAfcState` slot-1 method and returns. Representative entries are A7 `0x228210` (Tracking) and A7 II `0x2F6334` (Tracking).
- This is a credible example of vptr construction via PC-relative table lookup and explains why a probe limited to literal vptr values or MOVW/MOVT pairs could miss a constructor. It is not yet a PhaseAF match, and it does not prove that the derived state entry runs at runtime.
- A7 II `MarioAfcStateScan` exposes an additional vtable slot 7 (`0x5FFE52`) that is absent from the A7 Scan vtable catalogue. Its meaning and behavioral impact have not been traced.

**Next:** use the MarioAfcState constructor pattern as a calibration template for a constrained, instruction-validated scan of the existing A7 and A7 II AV-CAM images. Match computed vptr candidates against the RTTI-derived PhaseAF address points, especially A7 II EyeFocus, and retain constructor reachability as a separate unresolved question. Then trace the callers and compare the equivalent A7 state-machine paths.

### 15. PhaseAF PC-relative vptr-construction scan preparation

New local-only research files have been added to the research branch:

- `tools/avcam_phaseaf_ctor_idiom_trace_v1.py` — seeded-only Thumb constructor-pattern tracer.
- `tests/test_avcam_phaseaf_ctor_idiom_trace_v1.py` — synthetic tests for Thumb PC arithmetic, literal-pool/table resolution, little-endian reads, instruction-sequence validation, RTTI parent/slot mapping, and seed-mode filtering.
- `tools/run_phaseaf_ctor_idiom_trace_with_log_v1.ps1` — regression, scan, report-validation, sanitized transcript, commit, and push runner.

Planned outputs from the local run:

- `reports/A7II_PhaseAF_ctor_idiom_trace_v1.json`
- `reports/A7II_PhaseAF_ctor_idiom_trace_v1.md`
- `reports/run_logs/phaseaf_ctor_idiom_trace_<timestamp>.log`

Scanner design and scope correction:

- The RTTI v2 catalogue and seeded code-flow JSON are both checked against the exact A7/A7 II image sizes and hashes before they supply candidate entries.
- The scanner does **not** sweep the AV-CAM blob for raw opcode patterns. It seeds only from Thumb method entries identified in the PhaseAF/MarioAfc RTTI-derived vtables and direct Thumb `BL` targets reached by the existing vtable-seeded code-flow trace.
- At each justified seed, it decodes a bounded 32-byte window with Capstone in explicit Thumb mode and requires the complete constructor-like sequence: two PC-relative LDRs, ADD r3,PC, saved receiver, indexed table load, +8, STR to [r0], direct BL, receiver restore, and POP return.
- The literal LDRs use word-aligned Thumb PC addressing; the 16-bit ADD register form reads PC as instruction address +4. The table-derived word plus 8 is compared with RTTI-derived address points.
- The direct BL target is compared with the parent class slot-1 method when the RTTI catalogue identifies it. Known MarioAfc-derived entries are the intended cross-generation calibration.
- The currently published catalogues yield an expected unique seed set of 85 A7 entries and 110 A7 II entries: 82/96 unique RTTI method offsets plus 5/21 direct Thumb BL targets, with overlap. These are seed-index counts from existing reports, not a scan result.
- The runner now preserves and publishes the sanitized transcript even when a test or analysis step fails; it includes JSON/Markdown only when those files were successfully generated.
- Candidate sites are still not backed by a complete executable-section/function-boundary map. Vtable method pointers and direct BL destinations are justified seeds, but a bounded decode does not prove execution, allocation, or caller reachability.
- A constructor outside these seeds, or one using a different code-generation idiom, will not be found. This is a deliberately bounded investigation, not a complete constructor census.

The tool and tests have **not** been run against the user's local AV-CAM binaries in this assistant environment. Do not treat the tool, tests, or any anticipated candidate count as analysis results.

**Next:** run `tools/run_phaseaf_ctor_idiom_trace_with_log_v1.ps1` using the dedicated worktree and existing firmware venv. Review the committed JSON/Markdown/log, first confirm that the A7/A7 II MarioAfc Tracking entries resolve as calibration matches, then examine any PhaseAF vptr matches—especially EyeFocus—and trace candidate callers before making reachability claims.
## Open questions

1. What exact code implements the A7 II subject-position detection and motion-prediction improvements described by Sony?
2. Which algorithmic differences are distinct from the additional command/event/UI plumbing?
3. Is the A7 II EyeFocus state constructed and reachable in a normal AF workflow? Which factory, constructor, or state-transition path activates it?
4. Which A7 II algorithm dependencies are present and compatible in the A7?
5. Do any differences require A7 II-specific sensor readout, calibration, processor capabilities, or lens/actuator behaviour?
6. Can a useful improvement be adapted without changing safety-critical actuator limits, calibration, or undocumented persistent settings?
7. What reversible and independently recoverable validation route could be justified, if any?

## Backport readiness criteria

Do not start a firmware backport merely because a new state, symbol, string, or callback has been found. Before implementation, require:

- A specific candidate behaviour or algorithm, with code-level evidence.
- A defensible A7 II execution/reachability path.
- A corresponding A7 baseline path and a clear behavioural difference.
- A dependency map covering calls, data structures, parameters, events, hardware interfaces, and version-specific assumptions.
- Evidence that the relevant hardware inputs and outputs exist on the original A7.
- A documented adaptation strategy that avoids blind address-based binary transplantation.
- A safe build, integrity-check, recovery, and validation plan.

## Progress accounting

As of this update:

- **Demonstrated autofocus performance improvement:** none.
- **Backported and tested improvements:** none.
- **Measured performance gain on an α7:** none.
- **AF architecture/control-path research:** substantial, ongoing.
- **Current focus:** run the prepared PC-relative vptr-construction scanner with the verified local A7/A7 II images, calibrate against MarioAfcState constructors, then trace any PhaseAF candidate callers and the `+0x14` tag consumer. Compare A7/A7 II state-manager paths; do not infer EyeFocus activation from vtable matches alone.

Do not express backport progress as a percentage until there is a defined, evidence-based set of implementation milestones. Research completion and performance improvement are different measures.

## Update procedure

At the end of each meaningful investigation:
1. Add a dated entry to the chronology.
2. Link the exact report(s), tool version, and relevant commit where available.
3. Record what the evidence establishes and what it does not establish.
4. Update the high-level status and open questions.
5. Record the next concrete action.

Keep this document concise enough to scan; put detailed disassembly, raw inventories, and large result sets in separate reports.

### 15. PhaseAF helper and virtual-dispatch trace preparation

Added and pushed a bounded read-only helper trace:

- `tools/avcam_phaseaf_helper_trace_v1.py`
- `tests/test_avcam_phaseaf_helper_trace_v1.py`
- `tools/run_phaseaf_helper_trace_with_log_v1.ps1`
- Tool SHA-256: `3af72d2fd4205ff2b16001c904bb4955c9a8259cb97e298ab2daa00cb01d962b`
- Commit: `0ccc222dcc701fdf8d85ba9f842b6b99e47266ca`

The analysis roots are tied to the existing, hash-verified RTTI and seeded direct-call evidence:

- A7: S1 slot 5 at `0x570204`, selector slot 6 at `0x570340`, Enter slot 10 at `0x570314`, and the called copy helper `0x56EE78`.
- A7 II: S1 slot 5 at `0x35CED4`, its direct BL targets `0x2F09D0` and `0x230CF4`, state-init helper `0x5FEF66`, TrackSelect slot 1 at `0x35CEA8`, Enter slot 1 at `0x618F86`, and shared PhaseAF slot 8 at `0x618FC8`.

The tracer validates the relevant RTTI method entries and previously observed direct-call edges before decoding. Each Thumb CFG is bounded to 48 basic blocks, 420 instructions, and a 0x20000-byte span from its justified root. Direct calls are recorded but are not recursively followed unless explicitly seeded. PC-relative literal references are recorded as candidates.

A slot-8 virtual-dispatch candidate scan checks a narrow register-linked sequence (`LDR vptr`, `LDR [vptr+0x1C]`, `BLX`) across the prior seeded AF state-method disassembly and newly traced roots. It permits the receiver in a general register and de-duplicates overlapping instruction rows. This is not a complete inbound-caller census: callers outside those seeds, other compiler idioms, or cross-module callers remain outside the scope.

The six synthetic regression tests cover Thumb literal-PC alignment, conditional-branch classification, a positive slot-8 dispatch pattern, a receiver held in a non-`r0` register, and negative cases for the wrong vtable slot and mismatched call register. They are included in the repository runner; the local firmware-backed analysis has not yet been run.

**Next:** run `tools/run_phaseaf_helper_trace_with_log_v1.ps1` from the dedicated worktree after fetching this commit. Review the published JSON/Markdown/run log directly, compare the A7/A7 II helper behavior, and determine whether any slot-8 caller candidates warrant deeper caller-side tracing. No runtime reachability, algorithm semantics, AF performance gain, or backport compatibility is claimed at this preparation stage.

**Execution result (2026-12-29):** the local run completed successfully and was published at commit `f0e0b44c61dca3b2cf36dd27132ce667032c2c10`. Six regression tests passed. Both AV-CAM identities, all six selected RTTI method entries, and all eight pre-existing direct-call edge anchors validated. The run log is `reports/run_logs/phaseaf_helper_trace_20261229_232528.log`.

Initial interpretation from the disassembly:

- A7 S1 slot 5 (`0x570204`) is a short TBB-based selector path. It writes one of tags 1 or 9 to the S1 object's `+0x34` field based on its state fields and selector byte `+0x40`.
- A7 II S1 slot 5 (`0x35CED4`) is structurally different: it checks values in the input structure at `+0x24`, `+0x28), `+0x2c`, updates object bytes `+0x24)–`+0x26), and calls `0x230CF4` on three paths. This is a state/diagnostic-looking path, not demonstrated subject-detection or focus-control logic.
- `0x2F09D0` is a four-instruction getter: a PC-relative literal plus `ADD PC` resolves to an internal data location candidate at AV-CAM offset `0xA204BC), then the routine loads and returns the 32-bit value stored there. The value's semantic meaning is not known.
- `0x230CF4` manipulates an internal data structure whose PC-relative base candidates resolve to AV-CAM offset `0x8FE160`; it increments bounded counters (one comparison is against `0x258`, 600 decimal), indexes 12-byte records, calls `0x5DD8EC`, and stores three 32-bit values in each record. This strongly resembles a bounded recorder/telemetry buffer, but the record semantics and caller-facing label strings are not yet decoded.
- The A7 II TrackSelect and Enter slot-1 methods call `0x5FEF66`; that four-instruction wrapper calls `0x2F3460) then tail-branches to `0x631114`. The two latter routines remain the next state-initialization path to inspect.
- The seeded AF state-method graph yielded zero candidate inbound virtual calls through slot 8 on both cameras. This is limited to the currently seeded method disassemblies and helper roots; it is not a complete caller census.

The helper trace tool currently has a literal-reference report but does not calculate the effective address of every `ADD Rd, PC` sequence. A follow-up should explicitly resolve these PC-relative global/data targets, inspect strings passed into `0x230CF4`, and trace `0x2F3460`, `0x631114`, and the recorder's helper calls before assigning semantic names.


### 16. PhaseAF state-conversion and callback-path follow-up — executed and reviewed (2026-12-30)

The bounded follow-up tracer was added, run against the local A7 II AV-CAM image, and its report plus sanitized run log were published.

- Tool: `tools/avcam_phaseaf_dispatch_followup_v1.py`
- Tests: `tests/test_avcam_phaseaf_dispatch_followup_v1.py` — all 8 synthetic regression tests passed.
- Runner: `tools/run_phaseaf_dispatch_followup_with_log_v1.ps1`
- Tool SHA-256: `c3b3f3e6804ddd0923fa808ee45e3426534271d3f93a2e6f9f617d89d3ca9141`
- Run/report commit: `d8697429b8d5308355a9b26270507cb6e6d5b6e5`
- Outputs: `reports/A7II_PhaseAF_dispatch_followup_v1.json`, `reports/A7II_PhaseAF_dispatch_followup_v1.md`
- Run log: `reports/run_logs/phaseaf_dispatch_followup_20261230_092615.log`
- Verified A7 II AV-CAM: 12,127,544 bytes; SHA-256 `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`.

#### Supported findings

1. **The S1 helper's previously missed indexed lookup is resolved.** At `0x230D22`, the corrected register-flow resolver preserves the live register values on the conditional fall-through path and calculates `0xB87280 + 0x8E38 = 0xB900B8`. The word at that cell is `0x4403575B`, which maps as a linked-address candidate to AV-CAM offset `0xAF475B`. In the preceding code the loaded value is subsequently used as the base of a byte store (`STRB r1,[r3]` at `0x230D26`). The low bit is set; its exact storage semantics and runtime use remain unknown. Do not name this a callback or state variable without further evidence.

2. **The state/mode conversion chain is now bounded to its immediate dependency.** `0x2F3444` calls `0x1C9EDC`, checks the returned value against 3, and for in-range results indexes a word table at `0x6DACAC`. Its caller `0x2F3460` then subtracts 2 from that result and, for the accepted range, indexes a second word table at `0x6DACBC`; otherwise it returns zero. This demonstrates a two-stage bounded mapping path, but the semantic enum names and the behaviour of `0x1C9EDC` have not yet been decoded.

3. **The recorder's helper at `0x5DD8EC` is a tail branch, not yet a named clock API.** It branches to `0x1BAC60`, which loads a pointer from a literal value `0xF3C30000`, reads field `+0xE0`, and returns it. The literal is outside the AV-CAM image, so this is an external/global address candidate; no timestamp semantics are established.

4. **An additional indirect member access was discovered in `0x237BC`.** That helper uses the shared `0xB87280` lookup base and index `0x5D9C`, obtains `0x43541000`, loads the word at `[base+0x14]` (reported as `0x435410B4`), then loads an indirect target at member offset `+0x1DC`. With the current static linked-base interpretation, the corresponding image cell is `0x290`. The previous follow-up's callback summary did not inspect `+0x1DC`; this remains an explicit missing check.

#### Corrections and interpretation limits

- The earlier runner's failed assertion was incorrect: the helper lookup base is `0xB87280`, not `0xB87880`. The corrected report and validation confirmed `0xB87280`.
- The output at `0xB900B8` should not yet be treated as a callback function pointer. The consuming instruction is a byte store through the loaded value, not an indirect branch.
- The callback-pointer-chain summary in the follow-up report is exploratory only. In particular it inspected `+0x1D4`, `+0x1D8`, `+0x1F0`, and `+0x1F4`, but omitted the separately evidenced `+0x1DC` member from `0x237BC`. Its zero-valued sampled members do not prove that the entire object is uninitialized or unused.
- The labels `timestamp_or_clock_helper` and `memory_or_copy_helper` are provisional tool keys, not confirmed semantic names.
- None of these findings establishes subject detection, motion prediction, AF actuator control, PhaseAF EyeFocus activation, a measurable performance improvement, or backport compatibility.

#### Next research plan

1. **Resolve the actual state conversion data.** Dump and validate the words at `0x6DACAC` and `0x6DACBC`; trace `0x1C9EDC` to determine the source of the mapped input and compare its return mapping with the caller's second table.
2. **Close the indirect member chain.** Read the verified image cell at `0x290` (the `+0x1DC` member), inspect neighbouring dispatch fields, determine whether the loaded value is a code pointer or data pointer, and follow it only if the stored value and Thumb state support that classification.
3. **Inspect the S1 helper's byte-store target.** Dump a bounded byte/word window around `0xAF475B`, retain the low-bit detail, and trace only justified xrefs/callers. Establish whether the pointer refers to a byte flag, packed field, or something else.
4. **Refine recorder semantics without guessing.** Keep `0x1BAC60` as an external/global field getter until its owning object or data source is identified. Avoid assigning “timestamp” semantics solely from the record layout.
5. **Return to the backport objective.** Once these state/diagnostic paths are characterized, resume the PhaseAF constructor/factory and `+0x14` state-tag-consumer investigation; then compare the A7 implementation and identify any actual algorithmic changes. Do not broaden to silent-shutter work or start a backport before the AF evidence criteria below are met.

**Current conclusion:** the new trace has refined state-conversion and recorder/data-dispatch plumbing. It has not yet exposed an A7 II autofocus algorithm improvement. The next run should answer the specific data/indirect-call questions above, rather than repeat the same bounded helper scan.

### 17. PhaseAF state-table and indirect-member data follow-up — executed and published (2026-12-30)

The next bounded A7 II trace ran successfully against the locally verified AV-CAM image. All 10 synthetic regression tests passed, the firmware SHA-256 matched the established inventory, and the runner's report checks passed. The JSON, Markdown report, and sanitized run log were published at commit `b1006e86fbbbdbdb27cd588a8dd8b906cd1f8d99`.

- Tool: `tools/avcam_phaseaf_state_data_followup_v1.py`
- Tests: `tests/test_avcam_phaseaf_state_data_followup_v1.py` — 10 passed.
- Runner: `tools/run_phaseaf_state_data_followup_with_log_v1.ps1`
- Tool SHA-256: `859676aacd8a5019115ac3c839a8e64647f4a4d8c264666e3412a2fc6bae4100`
- Outputs: `reports/A7II_PhaseAF_state_data_followup_v1.json`, `reports/A7II_PhaseAF_state_data_followup_v1.md`
- Run log: `reports/run_logs/phaseaf_state_data_followup_20261230_093857.log`
- Verified A7 II AV-CAM: 12,127,544 bytes; SHA-256 `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`.

#### Supported findings

1. **Both state-conversion tables are now decoded.** The table at `0x6DACAC`, indexed by `0x2F3444`, contains `[0,1,2,3]`. The table at `0x6DACBC`, indexed by `0x2F3460`, contains `[1,2,3]`. The caller path first invokes `0x1C9EDC`, bounds its result, and applies the first mapping; the outer helper applies the second bounded mapping. These are scalar values, not code pointers. The source of the input and the meaning of the resulting enum/state values remain unresolved.

2. **The state-input helper's immediate control flow is clearer.** `0x1C9EDC` calls `0x1C90C0`; return values 1 and 2 take separate branches, while other values map to zero. The value-2 branch calls `0x3E65FC` and uses a two-entry word table. The value-1 branch calls `0x5E3334`, follows an object pointer, reads byte offset `+0x106`, and returns 1 or 2 based on that byte. The exact meanings of these APIs and the object field are not established.

3. **The previously omitted shared-object member at `+0x1DC` is checked.** The shared dispatch cell `0xB8D01C` contains `0x43541000`; dereferencing root offset `+0x14` yields `0x435410B4`. The sampled members at `+0x1D4`, `+0x1D8`, `+0x1DC`, `+0x1F0`, and `+0x1F4` are all null in the static image (cells `0x288`, `0x28C`, `0x290`, `0x2A4`, and `0x2A8`). Thus the `+0x1DC` member does not currently provide a static target to follow. Runtime initialization may populate these cells; this static zero state does not prove they remain null at runtime.

4. **The S1 byte-store destination is mapped but not semantically identified.** The lookup at `0x230D22` resolves to cell `0xB900B8`, containing `0x4403575B`. The S1 helper uses this value as the base of `STRB r1,[r3]` at `0x230D26`. It maps to file offset `0xAF475B`; the inspected 96-byte static window is zero-filled. The low bit is set, but because the value is used as a byte-store address, it must not be labelled a callback merely because it resembles an odd Thumb address. Its storage/object meaning and runtime initialization are unknown.

5. **The external/global getter remains unnamed.** `0x5DD8EC` tail-branches to `0x1BAC60`, which loads a literal external/global address candidate `0xF3C30000`, reads field `+0xE0`, and returns it. This is not enough to call it a clock or timestamp API.

#### Corrections and limits

- The prior dispatch follow-up's callback-chain sampling omitted member `+0x1DC`; this run checks it and finds a null static cell.
- The tables contain scalar mapping values, not function addresses.
- All pointer/member observations are from the static AV-CAM image. Runtime initialization, relocations, or later object setup may change the corresponding memory.
- The run is a bounded trace of explicitly justified roots, not a whole-image call graph or proof of normal-operation reachability.
- No subject detection, motion prediction, AF drive algorithm, EyeFocus activation, performance improvement, or backport compatibility has been established.

#### Next research plan

1. Trace `0x1C90C0`, `0x5E3334`, and `0x3E65FC` to identify the input source behind the state conversion and determine whether it is generic camera/UI state or AF-specific state.
2. Trace the justified initialization/assignment paths for the shared object rooted at `0x43541000`, to determine whether the currently null member cells are populated and under what conditions. Keep the scope tied to existing references; do not perform an unbounded whole-image scan.
3. Inspect the S1 byte-store destination at `0xAF475B` in its surrounding data layout and trace the code that initializes or owns it. Determine whether the odd address is simply a byte field in an object/region rather than a code pointer.
4. After the state/diagnostic plumbing is classified, return to the unresolved PhaseAF state-tag consumer, EyeFocus constructor/factory, and algorithmic A7/A7 II comparison. Only then assess whether a specific algorithmic change is a plausible backport candidate.

**Current conclusion:** this run closes the immediate state-table and static member-chain questions. It strengthens the interpretation that the traced path is state/configuration plumbing, but does not yet reveal the later camera's AF performance algorithm.

### 18. PhaseAF state-input dependency trace — executed and published (2026-12-30)

The bounded follow-up completed and published its JSON, Markdown, and sanitized run log at commit `c3957d4df24a76e80f0701e2dc9498ffa1aa1227`.

- Tool: `tools/avcam_phaseaf_state_input_followup_v1.py`
- Tests: `tests/test_avcam_phaseaf_state_input_followup_v1.py` — 6 passed.
- Runner: `tools/run_phaseaf_state_input_followup_with_log_v1.ps1`
- Tool SHA-256: `858c88efea506e1812336986eadfcb6b3ab5c4c710a3f85c68ebaf43dfce6784`
- Outputs: `reports/A7II_PhaseAF_state_input_followup_v1.json`, `reports/A7II_PhaseAF_state_input_followup_v1.md`
- Run log: `reports/run_logs/phaseaf_state_input_followup_20261230_095945.log`
- Verified A7 II AV-CAM: 12,127,544 bytes; SHA-256 `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`.

#### Supported findings

1. **The `0x1C90C0` getter resolves a PC-relative global-address candidate.** The function loads literal `0x9870AE` at `0x1C90C8`, executes `ADD r0,PC` at `0x1C90C2` (Thumb PC value `0x1C90C6`), then dereferences the computed address. The resulting candidate is `0xB53174`. The current report does not yet include the dword stored at that cell, so the getter's returned value and semantics remain unresolved.

2. **The `0x3E65FC` helper reads a byte through the shared `0xB87280` table base.** Its literal at `0x3E6608` is `0x7A0C7C`; the ADD-PC at `0x3E6600` uses `0x3E6604`, resolving the base to `0xB87280`. The second literal is index `0x2794`, giving effective cell `0xB89A14`. The function loads a word from that cell and then reads one byte at the resulting address. The target word and byte value were not included in this report and must be inspected before assigning meaning.

3. **The state-input branch is a layered predicate, not yet an AF-specific mode definition.** `0x5E3334` calls `0x5E3310`; if nonzero it returns 1. Otherwise it calls `0x1EDA0C`, then `0x1C9130`, and conditionally `0x1C9EA8`; the resulting paths return small scalar values. This supports a state/condition test interpretation, but the called functions' semantics are not yet established.

4. **The S1 byte-store destination remains an address candidate only.** Cell `0xB900B8` contains `0x4403575B`, mapping to `0xAF475B`; `0x230D26` uses it as the destination base for `STRB r1,[r3]`. A 160-byte static window centred on that location is zero-filled. The low bit being set does not turn a byte-store address into a code pointer; the storage owner and runtime initialization remain unknown.

#### Limits

- The trace is bounded to three explicit roots and does not provide complete caller/xref coverage.
- The global cells are static-image observations. Runtime initialization or relocation can change their values.
- No AF-specific enum names, active runtime branch, subject detection, motion prediction, focus-drive algorithm, EyeFocus activation, performance gain, or backport compatibility has been proven.

#### Next research plan

1. Trace the explicit callees `0x5E3310`, `0x1EDA0C`, `0x1C9130`, and `0x1C9EA8`; keep each CFG bounded and preserve direct-call evidence.
2. Read and classify the dword at `0xB53174`, the dword at `0xB89A14`, and the byte reached through the latter. Follow a data/code pointer only if the stored value maps consistently to the verified image and its use supports that classification.
3. Inspect nearby data and justified writer/initializer paths for the `0xAF475B` byte-store target. Do not infer a function pointer from the odd address.
4. Once these paths are classified, return to the original unresolved AF questions: PhaseAF state-tag consumer, EyeFocus constructor/factory and actual algorithmic A7/A7 II differences. The current evidence still points primarily to state/configuration plumbing, not a proven AF performance enhancement.

**Current conclusion:** the most useful new lead is the shared table lookup at `0xB89A14` and the global getter at `0xB53174`. Decoding their stored values and the state predicate's callees is the next justified step; a firmware backport remains premature.
