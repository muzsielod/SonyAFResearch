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
| State constructor/factory reachability | Not established | Existing scanners have not proven runtime construction/activation paths. |
| Seeded control-flow xref analysis | First pass completed; TBB dispatch resolved | 28 A7 and 41 A7 II method entries decoded. The A7 II `0x618EBA` TBB maps selector inputs to PhaseAF state-like numeric tags, including EyeFocus tag 9; the flag's meaning and downstream state construction/activation remain unresolved. |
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

**Next:** trace reads of `[object + 0x14]` and writers of `[object + 0x20]`; inspect the `0x5FF824` call and three indirect calls from shared method `0x618FC8`; then search for the validated factory/activation path.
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
- **Current focus:** trace the A7 II PhaseAF state-tag consumer and the `+0x20` selection flag, then resolve the shared `0x618FC8` call path and EyeFocus construction/activation.

Do not express backport progress as a percentage until there is a defined, evidence-based set of implementation milestones. Research completion and performance improvement are different measures.

## Update procedure

At the end of each meaningful investigation:
1. Add a dated entry to the chronology.
2. Link the exact report(s), tool version, and relevant commit where available.
3. Record what the evidence establishes and what it does not establish.
4. Update the high-level status and open questions.
5. Record the next concrete action.

Keep this document concise enough to scan; put detailed disassembly, raw inventories, and large result sets in separate reports.
