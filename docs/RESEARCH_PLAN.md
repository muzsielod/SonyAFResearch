# Research plan

## Phase 0 — Repository and evidence baseline

- [x] Create a dedicated repository.
- [x] Record the target camera and known development environment.
- [ ] Verify ILCE-7 model, firmware version, and installed PMCA-RE version directly.
- [ ] Record stock AF behaviour using a repeatable test scene and lens.
- [ ] Capture firmware package provenance and hashes without committing firmware payloads.

## Phase 1 — Public tooling and firmware reconnaissance

- Review PMCA-RE / OpenMemories documentation and supported device capabilities.
- Determine what firmware packages and update metadata are legally and practically obtainable.
- Establish whether firmware can be unpacked and compared without bypassing device security.
- Inventory executable formats, partitions, libraries, symbols, and version metadata where available.
- Keep extracted proprietary payloads local; commit only original notes, scripts, hashes, and legally redistributable metadata.

## Phase 2 — ILCE-7 vs ILCE-7M2

Sony's launch material states that the α7 II retained a 117-point phase-detection / 25-point contrast-detection hybrid AF arrangement and claimed approximately 30% faster AF responsiveness and 1.5× improved tracking versus the original α7, attributing this to new subject-position and motion-prediction algorithms. These are manufacturer claims, not independently established targets for this project.

Questions:
- Which firmware components differ between ILCE-7 and ILCE-7M2?
- Can AF-related code paths be identified with defensible evidence?
- Are differences in algorithms, calibration data, sensor readout, lens-drive policy, or hardware interfaces?
- Can any behaviour be reproduced through an external/native application, or does it require replacing internal camera firmware components?

## Phase 3 — ILCE-7M3 as a reference

The α7 III has a substantially different AF hardware configuration (693 phase-detection points and 425 contrast-detection points). Treat it as a source of high-level algorithmic ideas, not a binary transplant target.

Investigate only after the α7 / α7 II comparison has produced reliable results.

## Phase 4 — Safe adaptation and validation

- Prefer an external or reversible prototype over firmware replacement.
- Do not alter sensor calibration, actuator limits, safety interlocks, or undocumented persistent settings without a specific validated reason.
- Compare stock and experimental results using identical lens, scene, lighting, focus distance, AF mode, and battery conditions.
- Report median and spread, not only best-case timings.
- Require repeatable improvement without increased focus misses, hunting, instability, or image-quality regressions.

## Stop conditions

Stop device-side work if firmware provenance is uncertain, recovery is not demonstrated, required interfaces are undocumented, or the experiment could leave the camera unbootable. A theoretical algorithmic similarity is not sufficient justification for flashing.


## Parallel workstream — ILCE-7 electronic/silent shutter feasibility

This workstream is documented separately from autofocus and does not change the AF research objectives or imply an AF improvement. It uses ILCE-7 3.20 as the target and ILCE-7S 3.20 as a static comparison donor.

- [x] Validate both `av-cam.bin` image bases from header pointers.
- [x] Confirm a structured ILCE-7 LIRO dispatch row for command `0x40E3`.
- [x] Confirm the A7 handler stores the payload byte at state offset `+0x220`; A7S uses `+0x250`.
- [x] Run Capstone-based displacement scans to produce follow-up candidates.
- [x] Trace the A7S state consumer through capture-type selection and shutter-class policy; preserve runtime pointer/object identity as unresolved.
- [x] Recover the bounded A7 IMX157 `ShutMode` validation and five-way TBB branch; keep caller and mode semantics unresolved.
- [ ] Trace an A7-specific downstream state consumer/converter, if one exists; displacement-only candidates are insufficient.
- [ ] Resolve the A7 application message/sequence to the LIRO command path.
- [ ] Identify the A7 IMX157 SetMode/SetRead/SetExposure functions and semantic mode table.
- [ ] Trace the `SequenceSetFrontEShutterMode` message path as a separate EFC positive control.
- [x] Complete bounded Probe 77 EFCS metadata/RTTI comparison; suspend where no state-to-capture edge is proven.
- [x] Build a bounded evidence matrix for mechanical still, EFCS, movie/live view, and A7S silent capture; preserve unsupported readout links as unknown.
- [ ] Trace capture policy, sensor readout, packet flags, and mechanical-curtain sequencing.
- [ ] Make a feasibility decision and a reversible test specification only after the static path is closed.

**Current status (Probe 77):** A7 has a registered `0x40E3` handler and setter field, but the statically analyzed application gate returns zero and no downstream A7 state consumer or capture-policy path is established. The A7S comparison has a static state-consumer-to-capture-policy chain; Probe 73 found four modeled getter-cell reads but no supported writer or static alias to setter-derived block `0x43EA1D84`, so runtime object identity remains unproven. Probes 74–75 recover the bounded A7 candidate's five-way `[r1+7]` dispatch, its `r3==0x11` bypass and two entry-object output writes, but no direct caller or supported instruction-level code reference. A7S has one raw tagged-pointer data candidate for its structural analog; owner and runtime dispatch remain unknown. Probe 76 found no verified A7 mechanical-still, EFCS-consumer, or movie/live-view sensor-readout path. Probe 77 found model-parallel EFCS sequence RTTI and adjacent command/completion-name slots in `libObj.so`, but only as data metadata; no executable raw-pointer reference or state/capture edge was recovered. Video/live-view strings do not establish still-resolution capability. Neither A7 full-electronic readout nor mechanical-curtain suppression is proven. No firmware modification, repacking, device access, or flashing has occurred. See [the dedicated research record](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md) for evidence and limits.

## Probe 73 — A7S consumer-state object identity (completed)

- **Hypothesis:** the object returned through A7S getter `0x437B38EC` and consumed at `[object+0x250]` is the state block whose setter-derived field is `0x43EA1FD4`.
- **Direct relevance:** validates that the recovered donor policy chain consumes the Silent Shutter setter state rather than an unrelated object with the same field offset.
- **Expected evidence:** references and stores to pointer cell `0x43EA70A0`; bounded writer/initializer and caller path; provenance to `0x43EA1D84` or a documented static-analysis limit. A7 comparison only where independently anchored.
- **Exit criterion:** enumerate supported writer/caller forms and document remaining runtime-only uncertainty if no static alias is recovered.
- **Result:** the complete hash-verified real-input scan found four exact modeled Thumb reads through `0x43EA70A0`, including a direct sequence that dereferences the cell, reads `[object+0x250]`, calls converter `0x4379EC04`, and stores its result. It found no modeled write, raw pointer-word occurrence, or static alias to `0x43EA1D84`. A7 had no established equivalent getter path. This does not prove runtime object identity or capture reachability.
- **Suspension conditions:** do not repeat global displacement scans or expand unrelated tables; the missing supported-form writer/alias met the stop condition. No runtime, firmware, camera, or hardware work.
- **Report:** [JSON](../reports/A7S_A7_ShutterProbe73_20270101_124136_776996/A7S_A7_shutter_probe73.json) · [Markdown](../reports/A7S_A7_ShutterProbe73_20270101_124136_776996/A7S_A7_shutter_probe73.md); report commit `0b7a4e5e4994f129bcfcfc4656802cd0771a1107`.

## Probe 74 — A7 IMX157 shutter-mode dispatch (completed)

- **Hypothesis:** A7 routine candidate `0x436C5886` reads a shutter-mode selector from `[r1+7]`, validates values 0–4, and dispatches through `TBB [pc,fp]` at `0x436C598A`.
- **Direct relevance:** follows the A7-specific `ShutMode` diagnostic into bounded per-case configuration/timing code without transferring A7S semantics.
- **Expected evidence:** complete CFG/TBB targets, input/caller provenance, each case's structure/flag operations, and code/data-flow evidence before examining `0x43B8E584`.
- **Exit criterion:** recover the bounded dispatch and supported input provenance, or document unresolved indirect callers and mode semantics.
- **Suspension conditions:** no broad pointer/helper expansion; do not inspect `0x43B8E584` without a concrete reference; no mode names inferred from strings; static analysis only.
- **Result:** 290 reachable instructions, one return, and no unresolved ordinary direct-flow edges. The five targets are `0x436C5994`, `0x436C59A4`, `0x436C59E4`, `0x436C5A4E`, and `0x436C5A82`. The `r3==0x11` path bypasses the selector read; the other path uses `[r1+7]` and preserves the byte in `r11` across three bounded helpers. Per-case code edits structure flags/fields, reads or copies input values, and computes/stores lookup-derived values. Full ARM/Thumb direct-call and supported code-reference scans found no caller or exact function pointer. No direct sensor-register/actuator write or physical shutter/readout meaning is established. Candidate table `0x43B8E584` had no supported-form reference and was not inspected.
- **Report:** [JSON](../reports/A7S_A7_ShutterProbe74_20270101_131847_005194/A7S_A7_shutter_probe74.json) · [Markdown](../reports/A7S_A7_ShutterProbe74_20270101_131847_005194/A7S_A7_shutter_probe74.md); report commit `c474596b4094c9f7a5fefd69df2c9e0a5fb5b393`.

## Probe 75 — A7/A7S selector, bypass, and EFCS provenance (completed)

- **Hypotheses:** A7 selectors may correspond to capture modes but must not be named without caller evidence; `r3==0x11` may be a special state but is not assumed to be shutter mode; `[r5+0x340]` may be a shared calculated output whose owner/consumer needs independent proof; the A7S function may be a model-specific structural analog.
- **Direct relevance:** determine whether the A7 dispatcher, bypass, or output is linked to mechanical still or EFCS, and compare only independently supported A7S structure.
- **Expected evidence:** selector and `r3` dataflow; direct/indirect caller evidence; output-field writer/read identity; EFC-specific code/dataflow if present.
- **Exit criterion:** establish a shutter/capture linkage or document supported caller and consumer forms that remain unresolved.
- **Suspension conditions:** stop without a shutter-specific caller/consumer; no generic callback expansion, firmware/device/hardware work, or semantic mode labels from strings.
- **Result:** the `[r0+0x1c]` value immediately before the A7 candidate entry is compared with `0x11`; that path bypasses `[r1+7]`, calls `0x436C6C10` with `object+0x21c`, and returns 2. Field meaning remains unknown. Otherwise `[r1+7]` selects TBB cases 0–4. In-function `r5=r0` ties two halfword writes at `+0x340` to the entry object; the separate reader at `0x435FDE18` has no established same-object provenance. A7 has no direct call or raw pointer-word hit. A7S has no direct call but one raw tagged-word candidate at `0x43FCE078` for `0x436F4169` amid pointer-like words; no owner or runtime dispatch is proven. No EFCS-specific edge was established; EFCS terms remain application metadata.
- **A7S comparison:** the analog tests `[r0+0x1ac]`, reads selector `[sl+9]`, uses different case targets, and calls a different helper on its `0x11` bypass. The shared shape does not establish matching semantics.
- **Reports:** [Probe 75 JSON](../reports/A7S_A7_ShutterProbe75_20270101_142718_0415/A7S_A7_shutter_probe75.json) · [Markdown](../reports/A7S_A7_ShutterProbe75_20270101_142718_0415/A7S_A7_shutter_probe75.md).

## Probe 76 — Still, EFCS, and movie/live-view comparison (completed)

- **Hypothesis:** available static evidence can distinguish mechanical still, EFCS still, movie/live view, and A7S silent capture without treating streaming as proof of full-resolution silent still.
- **Direct relevance:** keep readout, exposure dimensions/timing, buffering, and curtain policy as separate claims.
- **Expected evidence:** bounded model-specific code/dataflow anchors for each path, with explicit gaps where no path is established.
- **Exit criterion:** produce an evidence-only comparison and stop where linkage is absent.
- **Suspension conditions:** no inference from labels/strings to readout, still-resolution capability, exposure timing, or curtain suppression; no broad subsystem expansion or hardware work.
- **Result:** A7 mechanical still remains unknown; EFCS has application sequence/message identifiers and a rejected-message diagnostic but no verified firmware consumer; movie/live view has only string anchors and no verified sensor setup or still-resolution link; A7S has the bounded software capture-policy path from Probe 72, but pointer/object identity and physical actuator response remain unverified. The A7/A7S five-way dispatches are structurally similar, not semantically mapped. The comparison does not establish A7 electronic-readout capability.
- **Reports:** [Probe 76 JSON](../reports/A7S_A7_ShutterProbe76_20270101_142718_0415/A7S_A7_shutter_probe76.json) · [Markdown](../reports/A7S_A7_ShutterProbe76_20270101_142718_0415/A7S_A7_shutter_probe76.md).

## Probe 77 — EFCS still-path positive control (completed; path unresolved)

- **Hypothesis:** EFCS application metadata can be followed to an A7 sequence/state consumer and capture-policy edge, with A7S as a bounded comparison.
- **Direct relevance:** use EFCS as the closest still-capture positive control without equating it to full electronic silent readout.
- **Expected evidence:** sequence/message handlers and callers, state-field provenance, sensor/readout/timing operations, and mechanical-curtain policy branches.
- **Exit criterion:** establish a state-to-capture edge or model-to-model code-structure comparison; otherwise document the narrow dependency and stop.
- **Suspension conditions:** stop if only strings, identifiers, RTTI, and data metadata appear without a supported object/caller/capture edge; no generic callback or graph expansion.
- **Result:** all four A7/A7S firmware hashes verified; synthetic tests and complete real-input report generation passed. Both `libObj.so` files contain the named sequence RTTI and adjacent command/completion-name pointer slots in `.data.rel.ro` (A7 file slots `0x133E2D0/0x133E2D4`; A7S `0xEA7C6C/0xEA7C70`). No searched EFCS string has a direct raw-pointer reference in executable load segments; no `av-cam.bin` EFCS labels, state-field edge, sensor/readout/timing call, capture-policy branch, or curtain decision was established. This is metadata-level comparison, not code-structure equivalence; the exit criterion was not met and the suspension condition was.
- **Limits:** raw-pointer search does not cover PC-relative, MOVW/MOVT, GOT-relative, or computed-address references. Metadata does not prove runtime registration or execution.
- **Reports:** [Probe 77 JSON](../reports/A7S_A7_ShutterProbe77_20270101_144952_917/A7S_A7_shutter_probe77.json) · [Markdown](../reports/A7S_A7_ShutterProbe77_20270101_144952_917/A7S_A7_shutter_probe77.md); report commit `b32428ddec8b1105390572bf3985b75fcd1289e6`.

## Probe 8 finding and next action (2026-12-30)

The five wrapper functions identified by Probe 7 have no direct Thumb BL/BLX callers in Probe 8. Four of them do have raw Thumb-tagged function-pointer words in A7 data space. The next probe therefore targets possible virtual/callback dispatch: inspect the surrounding pointer tables, references to their bases or slots, and indirect `BLX Rm` callsites; trace the actual incoming `r3` argument. These words are leads, not proof of active vtables or Silent Shutter use. The state-block consumer remains unconfirmed. See the dedicated research record and E-010 for addresses, raw report links, and limits.

## Probe 9 finding and Probe 10 action (2026-12-30)

Probe 9 found pointer clusters around four Thumb-tagged wrapper references but its limited literal/ADR xref decoder produced no code references or recoverable indirect BLX contexts. The wrappers themselves contain PC-relative literal loads, PC-base additions, and register-offset loads. Probe 10 therefore symbolically tracks these operations and SP-relative spills/reloads, then inspects adjacent Thumb-tagged target windows. This is a more targeted step than repeating raw displacement or literal-only scans. All table/object interpretations remain provisional until an invocation path and state-object identity are established.

## Probe 10 correction required before further interpretation (2026-12-30)

The initial Probe 10 report is published, but its dataflow results are invalid because PC-source ADD, signed SP offsets, and three-operand SUB were mishandled. Do not advance to a new pointer interpretation based on its zero-read output. Run the corrected Probe 10 Fixed runner first; only then resume tracing the computed global/object bases and register-indexed reads. The corrected helper includes a synthetic end-to-end tracer regression test. The original report's raw pointer/data-window observations remain valid.


## Probe 10 Fixed result and Probe 11 action (2026-12-30)

The corrected Probe 10 run is complete and its JSON/Markdown report is on the dedicated research branch. The remaining `FAILED: To ...` console line is a runner-status false negative: the exact commit and report files are present on GitHub, so the analysis does not need to be rerun.

The important A7 result is that four wrappers converge on computed base `0x43F9AABE` and index `+0x400`, while another wrapper uses nearby base `0x43F9AAC0` to load several static object pointers. None of the five wrappers directly resolves the setter-derived A7 state field, and none contains a tracked register-indirect `BLX` in its decoded window.

**Probe 11 should:**
1. Treat `0x43F9AABE` and `0x43F9AAC0` as address anchors, not as presumed vtable/global-object identities.
2. Scan A7 code for their construction and use through literal loads, `ADD Rd,PC`, MOVW/MOVT pairs, and register-offset reads.
3. Recover nearby data words and references for the resolved targets `0x43EEEFB8`, `0x43DB6BA8`, and `0x43EEC214`, plus the unresolved words read at `0x43F9AEBE`, `0x43F9B4FA`, and `0x43F9C0AE`.
4. Trace indirect dispatch only after the base/object provenance is stronger; include caller context outside the five wrapper windows.
5. Keep the A7 setter field `0x43E2CC4C` as an explicit negative/positive search target. A matching displacement alone is not enough; require a trace from the setter-derived state object.

**Exit criterion:** identify the owner and role of at least one computed base/object and its call context, or document why the current static image cannot resolve it. Do not infer Silent Shutter use from address proximity or pointer-looking words.


## Probe 11 runner prepared (2026-12-30)

The self-contained runner is `A7S_A7_ShutterProbe11_AutoUpload.ps1` (SHA-256 `c993588372aa4f8db10279c36acecdf2fcec8fdbfe09b30f4dd6e1dda68c8e48`). Run it from the project's `tools` directory after saving the script there. It embeds its Python helper, validates both firmware hashes, scans the A7 image for raw, PC-relative and MOVW/MOVT references to the computed bases/objects and setter-state anchors, and automatically uploads only its timestamped report folder. The revised Git wrapper captures native stdout/stderr separately and verifies the remote branch ref instead of trusting printed push text.

Synthetic Python tests passed for the instruction-pattern decoders and report generation. The PowerShell runtime and actual A7/A7S firmware scan have not been tested in this environment; the first real run remains the validation step.


## Probe 11 findings and Probe 12 action (2026-12-30)

Probe 11 produced a strong initializer candidate: `MOVW lr,#0xAABE` at `0x439F1400`, `MOVT lr,#0x43F9` at `0x439F1408`, then `MOV r8,#1` and `STRB r8,[lr]` at `0x439F1418`. A `CBZ` at `0x439F13F0` branches into the block at `0x439F13FE`. The same image area contains a pointer-rich structure at `0x43F9AAC0`, with a single raw pointer slot to that address at `0x43F9F060`. These are leads, not confirmed semantic labels.

**Probe 12 should:**
1. Decode a wider range around `0x439F13C0..0x439F1500`, recover nearby PUSH/prologue candidates and direct BL callers to the containing function, and validate the branch into the initializer-like sequence.
2. Search code for PC-relative, ADR, MOVW/MOVT and raw references to pointer slot `0x43F9F060`, object base `0x43F9AAC0`, flag address `0x43F9AABE`, and the A7 setter state block/field.
3. Dump the full pointer-rich structure from `0x43F9AAC0` and classify each word conservatively; disassemble Thumb-tagged entries as candidate target windows, then inspect whether their first instructions resemble function entries.
4. Search the code image for references to selected table entries and identify any caller or dispatch mechanism that uses the structure.
5. Preserve the alignment distinction between `0x43F9AEBE` (unaligned value `0xC21443F1`) and `0x43F9AEC0` (aligned in-image word `0x43EEC214`).

**Exit criterion:** identify and verify the owner/consumer of the pointer-rich structure or document the exact unresolved references. Do not infer a Silent Shutter link without object provenance to `0x43E2CA2C`/`0x43E2CC4C`.


## Probe 12 runner prepared (2026-12-30)

The self-contained runner `A7S_A7_ShutterProbe12_AutoUpload.ps1` is ready (SHA-256 `5e3ba9205d2b84301952f3636eb41f43cd4ba07edfbbfdbb9d4e2d8331f6f656`). It will verify both firmware images, inspect the candidate initializer around `0x439F13FE`, search references to pointer slot `0x43F9F060`, map and disassemble Thumb-tagged entries under `0x43F9AAC0`, and look for references to the A7 Silent Shutter setter field. Synthetic tests passed for MOVW/MOVT reconstruction, PC-relative LDR addressing and PUSH pattern recognition; the actual firmware run and PowerShell execution remain pending.


## Probe 12 reachability correction and Probe 13 action (2026-12-30)

Do not treat the Probe 11 store at `0x439F1418` as an active initializer write. Probe 12 found that function entry `0x439F13B0` sets `r5=0`, compares it with zero, and branches to `0x439F1620`, bypassing the block containing that store. Two direct BL callers to the function entry are known, but they do not prove execution of the skipped fallthrough. The only route that would change this conclusion is an alternate direct or indirect entry into the interior.

Probe 13 (`A7S_A7_ShutterProbe13_AutoUpload.ps1`, SHA-256 `ae2fd665086b4b110405058806cc364dc699ab78fdf9f6a0562fffabcea49203`) will search full-image direct branch/call targets into the skipped body, check raw Thumb pointer references to the interior addresses, inspect BLX-register candidates in the function and table targets, and qualify the single pointer-slot LDR-literal candidate. Synthetic instruction-decoder and report-generation tests passed; PowerShell and actual firmware execution remain unverified here.


## Probe 13 result and Probe 14 action (2026-12-30)

Probe 13 is uploaded. Its key control-flow result corrects the Probe 12 interpretation: the branch at `0x439F13C4` skips the linear fall-through, but the branch destination at `0x439F1620` increments `0x43EDE784` and branches back to `0x439F13F0`. When the prior counter value in `r6` is zero, the `CBZ` at `0x439F13F0` enters `0x439F13FE`, where the code sets the byte at `0x43F9AABE` to 1. The end-of-block `CBZ r5` is also statically taken because `r5=0`, and the path reaches `0x439F1630` to increment the counter and exit. This is a conditional internal path from the normal entry, not an external alternate entry. The counter's initial/runtime value is still unknown. See E-016 and the reachability correction in the dedicated research record.

Probe 13 also reported a halfword branch-pattern candidate at `0x439F1694 -> 0x439F1440`. The source is outside the bounded function window and may be code, data, or another routine; it is not accepted as a real edge yet.

**Probe 14 should:**
1. Dump the A7 bytes/words at `0x43EDE784` and nearby addresses; search raw, PC-relative, ADR, MOVW/MOVT and other computed references to determine the guard/counter storage's image placement and possible initialization.
2. Reconstruct the function's minimal CFG with explicit conditional values: `0x439F13C4 -> 0x439F1620 -> 0x439F13F0`; `CBZ r6 -> 0x439F13FE`; and `CBZ r5 -> 0x439F1630`. Record the callsite contexts for both direct callers.
3. Extract raw bytes and decode several aligned windows around `0x439F1670..0x439F16D0`, including `0x439F1694`. Identify nearby function prologues, literal/data boundaries, incoming branches, and reachable predecessor chains before classifying the `0x439F1694 -> 0x439F1440` pattern.
4. Inspect the initializer's nearby data at `0x43F9AABE..0x43F9AAC0` and trace the direct helper callees at `0x439F24F0`, `0x439FE298`, `0x439F2694`, `0x439FE38C`, and `0x43B304D8` far enough to identify their roles and check for setter/capture-state references.
5. Keep the two claims separate: proving this routine's one-time initialization path does not prove that the initialized object or its helpers consume Silent Shutter state. Continue to require a data-flow link to `0x43E2CA2C` / `0x43E2CC4C` or an independently traced sequence/capture path.

**Exit criterion:** validate the counter/guard and the external branch source, and determine whether any initialized object/helper has a defensible link to the A7 Silent Shutter setter state. Do not infer shutter functionality from the one-time initialization store or table proximity.


## Probe 14 result and Probe 15 action (2026-12-30)

Probe 14 is uploaded. It confirms the conditional normal-entry path to the `0x439F1418` store, but also reveals that the global at `0x43EDE784` is zero-filled in the raw image (file offset `0x0099D784`) and has MOVW/MOVT constructions in the main routine and neighboring code. Its exact synchronization/lifetime role is not known. The candidate external branch at `0x439F1694` is rejected: three aligned in-image words at `0x439F1694/1698/169C` are `0x43EDE6D4`, `0x43EDE620`, and `0x43EDE4DC`, consistent with a data/literal pool before the next routine. The byte at `0x43F9AABE` is already `1` in the static A7 image. These observations do not connect the generic initializer to Silent Shutter. See E-017 and the updated research record.

**Probe 15 should:**
1. Recheck the raw counter and flag addresses with exact file offsets and baseline bytes; preserve the distinction between static image contents and runtime RAM initialization.
2. Reconstruct the function at `0x439F16A0` beyond its constant-zero branch, including the target at `0x439F170C`, its callers, and any counter/reference transitions. Do not treat skipped fall-through instructions as executed.
3. Enumerate all code-context-validated MOVW/MOVT constructions of `0x43EDE784` and trace the surrounding reads/writes; distinguish code hits from instruction-shaped data and determine whether any access is atomic, non-atomic, or merely an address constant.
4. Extend the caller/helper analysis for `0x439F13B0` and its five helper targets only as far as needed to identify the initialized objects' ownership and lifecycle. Keep generic object setup separate from capture/sensor-policy paths.
5. Search for the A7 setter-derived object `0x43E2CA2C` / field `0x43E2CC4C` and any path from these initialization helpers to capture selectors or shutter operations. A negative raw-reference scan is not proof of no indirect/copy-based consumer.

**Exit criterion:** determine whether the `0x43EDE784` state and `0x43F9AABE` byte belong to an identifiable generic initialization/lifetime mechanism, or document the remaining ambiguity; do not claim Silent Shutter relevance without a data-flow chain from the setter.


## Probe 15 runner prepared (2026-12-30)

The self-contained Windows runner `A7S_A7_ShutterProbe15_AutoUpload.ps1` is prepared (SHA-256 `6f0972b85f4316d1caeb6f37be253416d139cc7ed8ac7eed83ccdccde28be9e8`). It verifies both complete firmware images, inspects the `0x43EDE784` counter window and `0x43F9AABE` static byte, reconstructs candidate MOVW/MOVT addresses, decodes the neighboring routine at `0x439F16A0`, checks the literal-pool words near `0x439F1694`, and records main-function callers plus the five helper windows. It uploads only its timestamped report directory to the dedicated research branch and verifies the remote commit.

Python syntax and synthetic checks pass for address mapping, operand parsing, hexdump extraction, and MOVW/MOVT counter-address reconstruction. The PowerShell runtime and actual A7/A7S firmware scan remain to be validated on the user's Windows environment.


## Probe 15 result and Probe 16 action (2026-12-30)

Probe 15 is uploaded. The main routine `0x439F13B0` atomically increments the counter at `0x43EDE784`; when its prior value is zero it initializes several global structures and writes 1 to `0x43F9AABE`, then increments the counter again on its statically selected exit branch. The adjacent routine `0x439F16A0` forces a constant-zero branch to a simple decrement path; its separate atomic decrement/cleanup block is bypassed on normal entry. The counter/flag ownership remains unknown, and no raw references to the A7 setter block/field were found. This cluster is being treated as generic lifecycle infrastructure rather than a Silent Shutter consumer unless further evidence contradicts that. See E-018 and the dedicated research record.

**Probe 16 returns to the application layer.** It locates the previously hash-identified A7 and A7S `libObj.so` files under the extracted firmware trees, verifies exact sizes/SHA-256 identities, parses ELF32/ARM section and symbol metadata, inventories relocation sections, and searches the exact Silent Shutter identifiers:
- `SequenceSetSilentShutterMode`
- `MSGID_SET_SILENT_SHUTTER_MODE_CMD`
- `VALUEID_SILENT_SHUTTER_ON` / `VALUEID_SILENT_SHUTTER_OFF`
- `PARAMID_SILENT_SHUTTER_MODE`

It records surrounding string-table entries, raw allocated-section pointer references, relocation references, and direct PC-relative literal/ADR/MOVW-MOVT code-reference candidates in executable sections for both models. It is designed to determine whether the A7 has a message/sequence metadata and code-reference path comparable to the A7S, without treating string presence as execution proof.

**Probe 16 exit criterion:** establish the strongest available chain from A7 Silent Shutter sequence/message strings through their ELF/metaobject/relocation/code references, and compare the resulting structure to A7S. If strings have no recoverable active references, report that limitation and move to Qt metadata/sequence-factory registration rather than returning to generic counter tracing.


## Probe 16 runner prepared (2026-12-30)

The self-contained Windows runner `A7S_A7_ShutterProbe16_AutoUpload.ps1` is prepared (SHA-256 `90ff2990b54c488cd0d6a515e7ac091a2dd4d6f7e40a0ab47a535a2cb4e024a9`). It searches the A7/A7S extracted trees for `libObj.so`, selects only files matching the previously recorded exact sizes and SHA-256 hashes, parses ELF32/ARM sections, symbols, and relocations, and records the known Silent Shutter string anchors with allocated-section pointer refs and exact executable LDR-literal/ADR/MOVW-MOVT candidates. Only timestamped report files are uploaded to the dedicated research branch.

Python syntax compilation passed. Synthetic tests passed for ELF header/section parsing, VA/file-offset translation, allocated-section pointer-reference filtering, Thumb LDR-literal xref recovery, and complete Markdown report generation. The actual extracted libraries, Capstone scan on those libraries, and Windows PowerShell execution remain to be validated on the user's machine.


## Probe 16 result and Probe 17 action (2026-12-30)

Probe 16 found a matching A7/A7S Silent Shutter application-metadata footprint in `libObj.so`: relocation-backed command-ID, parameter-related, and ON/OFF value pointers are present in both libraries, alongside sequence-class/method strings. Both also contain the diagnostic `SetSilentShutterModeForLiro NON SUPPORTED MsgID`, which now deserves direct control-flow investigation. See E-019 and the capture research record.

**Probe 16 code-scan limitation:** its Capstone `md.disasm` loops did not enable skip-data, so each pass terminated at the first undecodable unit. The extremely low `.text` instruction counts mean the reported zero code xrefs are not a valid whole-section negative result. Do not rely on that zero. Probe 17 corrects the scan.

**Probe 17 objectives:**
1. Repeat the A7/A7S executable-section scan with Capstone skip-data enabled in both ARM and Thumb modes. Count valid instructions and skipped data units per section so scan coverage is visible; treat both-mode hits as candidates until validated against actual instruction mode and surrounding code.
2. Search code for exact references to the Silent Shutter sequence class-name string, `pvt_SetSilentShutterMode`, `pvt_ActionSetSilentShutterMode`, `pvt_SetInit_SilentShutterMode`, `SetSilentShutterModeForLiro NON SUPPORTED MsgID`, and the `PARAMID_SILENT_SHUTTER_MODE UNKNOWN` / `is NULL` diagnostics, as well as the existing command/value/parameter identifiers.
3. Include the virtual addresses of relocation-backed `.data.rel.ro` pointer slots as additional code-scan targets. Dump aligned pointer/relocation neighborhoods around the command-ID, parameter-related, and ON/OFF value slots in both libraries; map words to printable `.rodata` strings where possible without assigning unverified C++/Qt structure types.
4. Compare A7 and A7S diagnostic/method neighborhoods and any code-reference candidates. In particular, determine whether the `NON SUPPORTED MsgID` diagnostic is referenced by executable code, and if so, decode its enclosing function and local branch conditions. Do not infer that the diagnostic is taken merely because its format string exists.
5. For useful code hits, trace local basic blocks and direct callers as far as the static evidence allows. Keep the distinction between the application sequence, LIRO message conversion, A7 handler `0x43784C61`, and the downstream capture-policy consumer.

**Probe 17 exit criterion:** recover either a validated code path from the Silent Shutter sequence/metadata toward message construction or an explicit LIRO rejection branch, or document the remaining indirection/coverage limit and choose a more targeted metadata/dispatch-table analysis. No firmware modification, repacking, or flashing is in scope.

## Probe 17 runner prepared (2026-12-30)

The self-contained Windows runner `A7S_A7_ShutterProbe17_AutoUpload.ps1` is prepared (SHA-256 `9c855e7bb479440b995459da21805814cc42e1424cc0ba6115abff89a8682c36`). It locates the previously hash-identified A7/A7S `libObj.so` files, re-verifies exact size/SHA-256 identities, scans expanded method/diagnostic strings, collects relocation-backed `.data.rel.ro` neighborhoods, and repeats PC-relative/direct-address candidate scanning with Capstone skip-data enabled. It uploads only timestamped metadata and short candidate references to the dedicated research branch.

Python syntax compilation and synthetic tests passed for skip-data continuation, exact Thumb LDR-literal target resolution, and relocation-backed pointer-window extraction. The assistant container does not have Capstone or Windows PowerShell, so the real-library Capstone scan and PowerShell auto-upload still require validation on the user Windows environment; the established project venv previously had Capstone 5.0.7.


## Probe 17 result and Probe 18 action (2026-12-30)

Probe 17 repaired the Probe 16 scan limitation: Capstone skip-data allowed both ARM and Thumb sweeps to traverse the complete executable sections. No direct LDR-literal, ADR, or MOVW/MOVT candidates to the selected Silent Shutter string and `.data.rel.ro` slot targets were recovered in either model. Treat this as a negative result only for those exact static reference forms; indirect/computed dispatch remains open.

The relocation neighborhoods show corresponding A7/A7S data structures: a contiguous command-ID/CMP-ID list containing the Silent Shutter pair, a three-entry parameter-name/SET/ACT group, and an adjacent OFF/ON value pair. The class-name string `N7CamUser28SequenceSetSilentShutterModeE` is reached by a relocation-backed pointer in `.data.rel.ro`; the preceding typeinfo vptr relocation names `_ZTVN10__cxxabiv120__si_class_type_infoE`. This is consistent with a C++ single-inheritance typeinfo object. A7 typeinfo starts at `0x013D0700`; A7S at `0x00EEE770`. See E-020 and the main capture research record.

**Probe 18 follows class identity into virtual dispatch metadata:**
1. Resolve the class RTTI record's name pointer, ABI kind, and base-typeinfo pointer; follow the base chain with cycle/zero-pointer guards and compare A7 to A7S.
2. Search allocated relocation-backed data for references to the exact class typeinfo address. For each `.data.rel.ro` reference, examine preceding offset-to-top and following relocation-backed pointers; only classify a candidate as a vtable when the surrounding shape and executable targets support that interpretation.
3. Enumerate virtual-method pointer slots for plausible vtables, preserve each raw pointer's Thumb/ARM bit, map it to an executable section, and disassemble a bounded instruction prefix. Record direct calls and local method structure without inventing method names.
4. Compare A7/A7S inheritance chains, vtable sizes, and corresponding method slot patterns. Investigate any method with recognizable sequence `GetObjMsgFromSetInitStract`, message-send diagnostics, parameter setup, or LIRO converter references.
5. Keep the distinction between the C++ setting sequence, application method, LIRO message conversion, A7 LIRO handler `0x43784C61`, and capture-policy consumer. A discovered vtable is not proof of invocation or shutter hardware behavior.

**Probe 18 exit criterion:** recover the Silent Shutter sequence class's likely base class and one or more structurally validated vtable method candidates in A7, then compare their bounded code to A7S. Use those method addresses to define the next narrow control-flow/caller trace.

## Probe 18 runner prepared (2026-12-30)

The self-contained Windows runner `A7S_A7_ShutterProbe18_AutoUpload.ps1` is prepared (SHA-256 `b7bb67654aaa588181ac96f01bbba1e9097448a53187f6349428c18d2c597e40`). It locates the previously hash-identified A7/A7S `libObj.so` files, re-verifies exact identities, resolves the mangled `SequenceSetSilentShutterMode` class-name relocation into an Itanium ABI RTTI candidate, follows single-inheritance base RTTI, searches `.data.rel.ro` for typeinfo references, tests vtable-shaped relocation groups, and disassembles up to 48 instructions per plausible method. The external helper `A7S_A7_ShutterProbe18.py` is embedded in the PowerShell runner and written to the project `tools` directory on execution (helper SHA-256 `fa2282f927783c1a111cb9b2f0df7cebb16479a4c6b900ff6b7229b837d0c93a`). Only timestamped JSON/Markdown/summary output is uploaded.

Python syntax compilation and a synthetic ELF32/ARM test passed for class-name relocation discovery, `__si_class_type_info` parsing, base-chain following, RTTI reference enumeration, and the conservative vtable-shape/function-pointer checks. The assistant container has no Windows PowerShell or Capstone, so PowerShell execution and real-library method disassembly still require validation in the user's Windows environment; the established project venv previously had Capstone 5.0.7.

## Probe 18 result and Probe 19 action (2026-12-30)

Probe 18 recovers the A7/A7S `SequenceSetSilentShutterMode` C++ RTTI records, confirms both derive from `SFW::SequenceBase`, and resolves plausible four-entry vtables. Most importantly, A7S code immediately following the vtable-method region contains `MOVW r0,#0x40E3` at `0x0093A0BC` followed by `BL 0x009334FC` at `0x0093A0C0`. `0x40E3` matches the known A7 LIRO Silent Shutter command ID. The A7 adjacent routine candidate begins at `0x00CBC684`, but Probe 18's bounded prefix ended at `0x00CBC6BA` before it could establish a comparable command-ID use. See E-021 and the main capture research record. This is a strong lead, not yet proof that the A7S routine belongs to the sequence class or that the helper successfully dispatches the command.

**Probe 19 objectives:**
1. Re-verify both `libObj.so` identities and disassemble reachable Thumb basic blocks starting at A7 `0x00CBC684` and A7S `0x0093A078`. Follow direct conditional/unconditional branches, record returns, indirect exits, decode gaps, and bounded-window/step limits. Do not assume a source-level function boundary where no symbol/debug information exists.
2. Determine whether the A7 candidate routine also constructs `0x40E3` (or otherwise supplies the Silent Shutter command ID) and identify the exact callsite and argument registers. Compare call order, helper targets, and branch conditions with A7S.
3. Trace the A7S direct helper target `0x009334FC` far enough to establish whether it performs message/LIRO conversion, parameter dispatch, or an unrelated operation. Record its direct calls and PC-relative string/literal references; do not assign it a role solely from its caller.
4. Check whether the candidate code uses or references the already recovered `MSGID_SET_SILENT_SHUTTER_MODE_CMD`, `PARAMID_SILENT_SHUTTER_MODE`, `VALUEID_SILENT_SHUTTER_ON/OFF`, and the `SetSilentShutterModeForLiro NON SUPPORTED MsgID` diagnostic. A diagnostic string is not an executed rejection path until its reference and controlling branch are recovered.
5. Keep application sequence, command construction, LIRO conversion/dispatch, A7 firmware handler `0x43784C61`, setter state `0x43E2CA2C/0x43E2CC4C`, and downstream capture-policy consumers as distinct stages. Require a concrete data/control-flow bridge before claiming the setting reaches capture policy.

**Probe 19 exit criterion:** either recover a defensible A7/A7S sequence-to-command/helper path (including the A7 counterpart or a documented difference), or identify the exact remaining indirection/coverage boundary and select a narrower follow-up. No firmware modification, repacking, or flashing is in scope.

## Probe 19 runner prepared (2026-12-30)

The self-contained Windows runner `A7S_A7_ShutterProbe19_AutoUpload.ps1` is prepared (SHA-256 `15675a370f3eccc370617ff4312ba292779c2e5aea87e005b286b0eed514b9e4`). It embeds and writes the matching Python helper `A7S_A7_ShutterProbe19.py` (standalone SHA-256 `8c98b99fccdff2b760a1f1c6682c8a6082abd8d69b93057c29fd5be23813999a`) to the project `tools` directory, verifies exact A7/A7S library identities, performs bounded Thumb CFG traversal at the two candidate starts, and disassembles the A7S helper at `0x009334FC`. It uploads only timestamped JSON/Markdown/summary report files and independently verifies the updated branch head. The Python helper passes syntax compilation and a synthetic ELF32 header/section/VA/string-lookup test. PowerShell execution and the real-library Capstone analysis have not been run in the assistant environment; the first real scan depends on the user's established project venv with Capstone.
## Probe 19 result and Probe 20 action (2026-12-30)

Probe 19 provides a concrete A7S application-to-dispatch lead. The sequence-adjacent candidate at `0x0093A078` passes command `0x40E3` in r0 to `0x009334FC`. The callee is a generic table-driven message-ID dispatcher: the `0x40E3` value reaches the `0x4000..0x40FF` range and enters `TBH [pc,r2,lsl#1]` at `0x00933702` with index `0xE3`. Its case stubs load an indirect pointer from [r4,r2] and converge on `BLX r5`, with a null guard. Probe 19 did not resolve the table halfword or handler pointer. The A7 candidate at `0x00CBC684` has no `MOVW #0x40E3` in its 67-instruction bounded CFG, which is not a full-library negative result. See E-022 and the main research record.

**Probe 20 objectives:**
1. Re-verify the A7/A7S libObj.so size and SHA-256 identities before scanning.
2. Decode the exact Thumb TBH halfword at index `0xE3` for command `0x40E3`, and inspect neighboring entries `0x40DF..0x40E7` to validate table alignment and branch-target arithmetic. For `TBH [pc,...]`, use the ARM-defined base of instruction address + 4 (not Align(PC,4)); record the slot bytes, halfword, and computed target explicitly.
3. Follow the selected branch target to its case stub; resolve the PC-relative offset literal, reconstruct the dispatch base established by the helper prologue, and compute the exact `[r4 + offset]` function-pointer slot. Read the raw word and check for a relocation at that exact slot. Preserve Thumb-bit semantics and map any non-null pointer to the executable section.
4. If the function pointer resolves to code, decode its bounded CFG, direct calls, PC-relative literals, and any relevant NON SUPPORTED MsgID or Silent Shutter parameter diagnostics. A populated slot is evidence of a registered handler, not proof the handler accepts the command or reaches capture policy.
5. Scan the entire .text of both libraries in Thumb and ARM modes with Capstone skip-data enabled for exact `MOVW #0x40E3` candidates and Thumb TBH dispatcher fingerprints. Compare any A7 candidate against the A7S helper shape; treat whole-section instruction hits as candidates until surrounding code is validated.
6. Keep application sequence, generic dispatcher, table slot, indirect handler, A7 LIRO setter `0x43784C61`, setter state `0x43E2CA2C/0x43E2CC4C`, and capture-policy consumer as separate stages. Require evidence for each bridge.

**Probe 20 exit criterion:** resolve the A7S `0x40E3` branch-table entry and, if statically possible, its handler pointer; determine whether the A7 contains a corresponding full-section command-immediate/dispatcher candidate. If the static pointer cannot be resolved due to relocation/runtime state, document the exact blocker and pivot to relocation/registration analysis. No firmware modification, repacking, or flashing is in scope.

## Probe 20 runner prepared (2026-12-30)

The self-contained Windows runner `A7S_A7_ShutterProbe20_AutoUpload_Fixed.ps1` is prepared (SHA-256 `8a70641667ff6e43f61fec6aa02ecbeac9286c3abcc95bf4b89b5a9ba6b72a94`). It embeds and writes `A7S_A7_ShutterProbe20.py` (SHA-256 `9e0f09586c6ab1c93905983b75c0359128bed1c7f2647de2d73547ce1c1bd5df`) under the project tools directory, verifies both exact library identities, resolves the A7S TBH index `0xE3`, computes the candidate indirect function-pointer slot and relocation, and performs full .text ARM/Thumb skip-data scans for `0x40E3` immediates and dispatcher patterns. It uploads only JSON, Markdown, and summary report files through Git using the already-configured Windows credentials; native output is captured so routine Git stderr text is not treated as an error. `-NoUpload` preserves local reports without attempting the Git stage.

Python syntax compilation passed. Synthetic tests passed for Thumb TBH PC/table-entry/branch-target arithmetic (including the non-word-aligned instruction address), and for the helper's PC-relative base and `0x40E3 -> 0xE3` index arithmetic. The assistant environment has no Capstone or Windows PowerShell, so the real library sweep and first PowerShell run require validation on the user's established Windows venv.
## Probe 20 result and Probe 21 action (2026-12-30)

Probe 20 resolves the A7S `0x40E3` dispatcher entry to a non-null static relocated Thumb pointer at `0x00F0042C`, raw value `0x00918951`, targeting handler `0x00918950`. A conditional path in that handler writes record bytes `05 ?? E3 40` and appends the four bytes of the third dispatched argument. This is strong evidence of a registered message-record/serialization handler for the command, not proof of next-layer acceptance or capture-policy effect.

The full-section scan also changes the A7 comparison: A7 contains Thumb `MOVW #0x40E3` candidates at `0x00CBC784`, `0x00D28B90`, and `0x00D5EDB8`, plus an ARM-mode `movwlo` candidate at `0x00B81D4C`. A7S has Thumb candidates at `0x0093A0BC`, `0x009A2FAE`, and `0x009D4100`, plus an ARM-mode candidate at `0x005369A0`. The previous Probe 19 A7 no-hit applied only to 67 instructions in one bounded routine and must not be generalized to the library. Probe 20 found no A7 Thumb dispatcher matching the exact A7S `0x4000/0xFF` + TBH fingerprint; alternative A7 dispatch mechanisms remain possible. See E-023 and the main capture research record.

**Probe 21 objectives:**
1. Re-verify exact size/SHA-256 identities of both `libObj.so` files.
2. Stream each whole `.text` section in Thumb and ARM modes with skip-data enabled, capture instruction windows around every `MOVW #0x40E3` hit, and report instruction counts / skipped-data coverage.
3. For each hit, collect preceding/following instructions, nearby prologue-like push/save patterns, calls in the following block, literal references, and up to three heuristic CFG candidates. Mark whether each CFG actually reaches the command-immediate instruction; do not infer a function/class owner from address proximity.
4. Prioritize A7 `0x00CBC784` because it follows closely after the previously recovered A7 sequence-vtable code at `0x00CBC64C..0x00CBC682`. Determine whether the hit belongs to a separate method, continues a preceding routine, or reaches a dispatcher/helper call. Trace direct calls only as far as the static evidence supports.
5. Inspect the other A7 hits `0x00D28B90` / `0x00D5EDB8` and A7S hits `0x009A2FAE` / `0x009D4100` for repeated call/argument patterns. Check ARM-mode candidate hit sites only as low-confidence candidates until local instruction boundaries and control flow are validated.
6. Re-express the A7S `0x00918950` handler's conditional record write in terms of actual register inputs and byte offsets. Preserve the unresolved identity of type-check values `0x768E` and `0x75E6`. Do not equate serialization with successful capture command execution.

**Probe 21 exit criterion:** identify at least one A7 `0x40E3` site as a code path with a credible caller/dispatch destination, or document why its stripped/bounded control flow remains ambiguous. Compare it with the A7S sequence-adjacent call and determine whether the implementations are structurally analogous. Keep the application sequence, serialized message handler, A7 LIRO setter `0x43784C61`, setter state `0x43E2CA2C/0x43E2CC4C`, and capture-policy consumer separate until each bridge is demonstrated.

## Probe 21 runner prepared (2026-12-30)

The self-contained Windows runner `A7S_A7_ShutterProbe21_AutoUpload.ps1` is prepared (SHA-256 `3bc3edf168cd1e690859fd7a8650d2e6a61fea0d1a4d65b2454521cc7fec04bc`). It embeds and writes helper `A7S_A7_ShutterProbe21.py` (SHA-256 `5c31547498106dc666b73865305757e6bce0aed68742fc0010f8c5caf110facc`), verifies the two known `libObj.so` hashes, performs full-section Thumb/ARM skip-data scans, records context around every known `0x40E3` immediate, selects nearby prologue-like CFG candidates, and inspects the resolved A7S handler's conditional output-record writes. It uploads only timestamped JSON/Markdown/summary output using the configured Windows Git credentials; the native process wrapper uses exit codes rather than treating ordinary Git stderr status text as a failure. No analysis inputs are modified.

Validation completed here: Python syntax compilation; helper CLI argument parsing; a synthetic ELF32/ARM header/section/VA mapping and Thumb-bit test; and arithmetic checks confirming that the handler's branch path writes bytes `0x05`, `0xE3`, and `0x40` at the reported output offsets. Capstone and Windows PowerShell are unavailable in the assistant environment, so full real-library scan and first PowerShell execution remain to be validated on the user's Windows system.
## Probe 21 result and Probe 22 action (2026-12-30)

Probe 21 confirms an A7 sequence-adjacent command call: `0x00CBC740` reaches a local argument setup with r0=`0x40E3`, r1=`[r4,#0x18]`, r2=`r7+4`, and r3=`[r4,#0x10]`, then calls `0x00CB51A8`. The A7S counterpart candidate at `0x0093A078` prepares the corresponding registers and calls `0x009334FC`. Matching bulk command-ID family sites also call those helpers (A7 `0x00D5EDBC`; A7S `0x009D4104`). A separate pair of metadata-registration-looking helpers is called with command `0x40E3` in r2 and descriptor/type value `0x768E` in r3 (A7 `0x00D2742C`; A7S `0x009A1880`). These code paths are described in E-024.

**Probe 21 CFG correction:** Capstone can tag BL/BLX in both CALL and JUMP groups. Probe 21's CFG logic did not exclude CALL-group instructions from its jump-successor logic, so some call targets could be traversed as if they were intra-function branches. The fact that A7 `0x00CBC740` reaches `0x00CBC784` via sequential instructions remains valid, but the old CFG instruction/block counts should not be used as pure function-size metrics. Probe 22 explicitly excludes calls from CFG successor expansion.

**Probe 22 objectives:**
1. Verify the exact A7/A7S libObj.so sizes and SHA-256 identities again.
2. Trace the A7 command-dispatch helper candidate `0x00CB51A8` and compare its full bounded Thumb CFG, branch conditions, PC-relative literals, table branches, direct calls, and data-base construction with the known A7S dispatcher `0x009334FC`.
3. For any A7 TBB/TBH, derive the command-family index for `0x40E3` where the code establishes a range offset; use correct Thumb PC/table arithmetic and inspect neighboring entries. If a case stub loads an indexed GOT/function pointer, compute the pointer slot and inspect the raw word and relocation before following the target.
4. Reconfirm the A7S `0x40E3` table handler route to `0x00918950` for comparison, without assuming static GOT state equals runtime loader state.
5. Find whole-section direct BL/BLX call references to both dispatch helpers in Thumb and ARM candidate modes, record instruction/skip coverage, and capture nearby argument setup for each caller. In particular compare the sequence callsites and the bulk command-family callsites.
6. Trace the distinct metadata helpers A7 `0x00D2742C` and A7S `0x009A1880` to determine what the `0x40E3` / `0x768E` descriptor construction represents. Do not equate metadata registration with a successful message dispatch.
7. Keep the sequence caller, message helper, any table slot/indirect handler, A7 LIRO setter `0x43784C61`, setter state `0x43E2CA2C/0x43E2CC4C`, and downstream capture-policy consumer separate until each bridge is directly supported.

**Probe 22 exit criterion:** determine whether A7 helper `0x00CB51A8` implements a dispatcher structurally comparable to A7S `0x009334FC`, and, if so, resolve the A7 `0x40E3` route to a concrete handler pointer or identify the exact unresolved indirection. Report the two metadata helpers separately. Do not infer sensor readout, curtain suppression, or successful camera execution from message serialization alone.

## Probe 22 runner prepared (2026-12-30)

The self-contained Windows runner `A7S_A7_ShutterProbe22_AutoUpload.ps1` is prepared (SHA-256 `a5d223c9dbe47060b7dd283e5183198c5f81c8fb9917ddf0aed292b12c9bd497`). It embeds helper `A7S_A7_ShutterProbe22.py` (SHA-256 `38c6af2a22dfb6cb5177a46f801597d634aa80e03303c514c88c1878d0715c01`), verifies the two known libraries, traces the A7/A7S sequence and metadata helpers, compares caller argument preparation, and searches the complete .text for direct callers of each helper in Thumb and ARM candidate modes. Each .text mode is scanned once per library to capture references to both helpers. The CFG builder explicitly excludes BL/BLX calls from jump-successor expansion; only conditional/unconditional branch instructions are followed. It attempts to resolve any helper TBH/TBB table entry and subsequent indexed GOT handler pointer/relocation, but treats unresolved layouts as unresolved. It uploads only timestamped JSON/Markdown/summary output using configured Windows Git credentials; the native-process wrapper uses exit codes instead of treating ordinary Git stderr text as failure.

Validation completed here: Python syntax compilation; helper CLI argument parsing; a TBH PC/table/target arithmetic self-test for the A7S known vector; helper-target and command-index checks; and exact verification that the embedded Python source in the PowerShell runner matches the standalone helper byte-for-byte. The assistant environment has no Capstone or Windows PowerShell, so actual library scanning and the first Windows PowerShell run remain to be validated on the user's machine.
## Probe 22 result and Probe 23 action (2026-12-30)

Probe 22 confirms that A7 helper `0x00CB51A8` and A7S helper `0x009334FC` use corresponding two-stage Thumb TBH dispatchers. Both route command `0x40E3` to index `0xE3` through their `0x4000` family table:
- A7 TBH `0x00CB53B0`, table slot `0x00CB557A`, halfword `0x0569`, case target `0x00CB5E86`. The case loads offset `0x78E4` and then reads `[r5,r2]` before `BLX r6`.
- A7S TBH `0x00933702`, table slot `0x009338CC`, halfword `0x0565`, case target `0x009341D0`. Its previously resolved pointer slot `0x00F0042C` contains relocated Thumb pointer `0x00918951`.

A7 uses r5 as its dispatch-base register, whereas A7S uses r4. Probe 22's resolver incorrectly assumed r4 for both, so A7 pointer-slot resolution returned null despite a fully resolved TBH case stub. The A7 base/slot arithmetic is independently reconstructable: `0x007274AA` (literal at `0x00CB5AF0`) plus PC value `0x00CB51BE` from the 16-bit `ADD r5,pc` at `0x00CB51BA` gives base candidate `0x013DC668`; adding `0x78E4` gives candidate slot `0x013E3F4C`. This virtual address is not covered by the named section-header ranges already recovered, so Probe 23 must map PT_LOAD segments and verify file-backed coverage before reading. The prior null-handler wording is also narrowed: the CBZ fallback blocks are reached from out-of-range handling, not from the selected in-range 0x40E3 TBH path. See E-025 and the main capture research record.

The paired metadata helpers also have parallel shapes. A7 `0x00D2742C` and A7S `0x009A1880` both receive command ID `0x40E3` in r2 and descriptor value `0x768E` in r3, perform descriptor/list lookup and object work, then forward the preserved command ID to their respective sequence/message helper. Keep this metadata path distinct from the direct sequence call.

**Probe 23 objectives:**
1. Re-verify exact size/SHA-256 identities for A7 and A7S libObj.so.
2. Resolve the A7 dispatch base with register-aware PIC analysis: recover r5 from the literal load at `0x00CB51AE` and the 16-bit high-register `ADD r5,pc` at `0x00CB51BA`. Use the architecture's PC value for this instruction (address + 4, not the word-aligned literal-load PC rule) and report each arithmetic step.
3. Compute selected slot `0x013E3F4C` from the case literal offset `0x78E4`. Parse ELF program headers/PT_LOAD and check virtual-address membership, p_filesz versus p_memsz, file offset and available bytes. Do not treat a sectionless address as zero or unmapped without this check.
4. If file-backed, read the raw pointer word at `0x013E3F4C`, preserve Thumb bit, map target into executable segment, enumerate relocation(s) at the exact pointer slot, and disassemble a bounded Thumb CFG of the handler. If only memory-backed beyond p_filesz, document the BSS/runtime-initialization ambiguity and pivot to relocation or constructor/reference analysis. Never infer a null runtime pointer from absent file bytes.
5. Compare the A7 handler and A7S handler `0x00918950` at the record-field level: arguments, conditional type checks, output bytes, return/status behavior, direct callees, and diagnostics. Do not assume identical semantics from their dispatcher shape.
6. Recheck the A7/A7S metadata helper call paths just enough to verify argument preservation and helper handoff; avoid broad tracing of unrelated metadata entries.
7. Keep the sequence callsite, generic dispatcher, selected per-command handler, serialized message/LIRO route, A7 firmware setter `0x43784C61`, setter field `0x43E2CC4C`, and downstream capture-policy consumer separate until each link has direct evidence.

**Probe 23 exit criterion:** either resolve a statically populated A7 `0x40E3` handler pointer and trace its message record behavior, or precisely establish why the pointer slot is loader/runtime initialized and cannot be resolved from the static ELF. This determines whether the original A7 and A7S have corresponding handlers for the setting command. It still will not prove that the sensor/capture path suppresses mechanical curtains.

## Probe 23 runner prepared (2026-12-30)

The self-contained Windows runner `A7S_A7_ShutterProbe23_AutoUpload.ps1` is prepared (SHA-256 `cb132fcc28a8be67ddd5c3dcfd95ca2a718ee876a9c794ebd495773a6cd7ae02`). It embeds and writes helper `A7S_A7_ShutterProbe23.py` (SHA-256 `b3a8c42be59e9cd7b6eebbfa7c716a623ed82cf663aa2f02d1b2d77a16bd6c7f`) under the project tools directory. It verifies both exact library identities, parses ELF PT_LOAD program headers in addition to section headers, supports file-backed address reads in ranges not covered by named sections, infers the dispatcher-base destination register (r5 for A7 and r4 for A7S), and resolves the case-stub indexed pointer slot and any relocation before tracing a handler. It uploads only timestamped JSON/Markdown/summary output with the configured Windows Git credentials.

Validation completed here: Python compilation and helper self-test passed. Synthetic tests verified PT_LOAD file-backed reads in a sectionless address range, both PIC base variants (A7 r5 and A7S r4), the Thumb PC+4 arithmetic for the 16-bit ADD Rd,PC sequence, and the known A7S slot result `0x00F0042C`. The assistant environment has no Windows PowerShell or Capstone, so real-library analysis and the first Windows runner execution must still be validated on the user's Windows system.

## Probe 23 result and Probe 24 action (2026-12-30)

Probe 23 resolves the A7 indexed GOT slot at 0x013E3F4C: it is file-backed in PT_LOAD segment 2 / .got, contains static Thumb pointer 0x00C947C1, and has a .rel.dyn relocation type 23. Its target 0x00C947C0 is executable Thumb code. This closes the Probe 22 r5/r4 register-resolution gap. A7S remains resolved at 0x00F0042C -> 0x00918950.

Both handlers have conditional writes for the same record structure: 0x05 at offset 0, command bytes E3 40 at +2/+3, and the four bytes of the saved handler r2 value at +4..+7, followed by additional status handling at +8. The type-check values 0x768E and 0x75E6 are still unnamed. This establishes matching static handler/record construction, not runtime acceptance or capture behavior. See E-026 and the dedicated research record.

**Probe 24 objectives:**
1. Verify both exact libObj.so identities again.
2. Resolve handler PLT calls against .rel.plt / .dynsym, validating the PLT entry stride and resolver-prefix arithmetic before naming any imported API.
3. Compute each handler's PC-relative data/string addresses from LDR-literal plus T16 ADD Rd,PC; allow intervening non-clobbering setup instructions and use the exact T16 PC+4 rule. Do not treat the literal addend itself as an absolute pointer.
4. Decode bounded CFGs for A7 local callees 0x00C93108 and 0x00D1DC68, and A7S local callee 0x00998B90; identify their PLT calls, PC-relative strings/data, and direct-call references in the full .text.
5. Locate the exact SetSilentShutterModeForLiro / NON SUPPORTED MsgID / parameter diagnostic strings and report their containing sections and VAs. A string hit alone is not an executed branch.
6. Use only a validated API name, computed string target, or direct callee reference to pick the next narrow call-graph step toward LIRO delivery and the A7 setter. Keep the application sequence, generic dispatcher, selected command handler, receiver, setter 0x43784C61, state 0x43E2CA2C/0x43E2CC4C, and capture-policy consumer separate.

**Probe 24 exit criterion:** identify at least one handler-side API/string target or in-library callee with a defensible role in forwarding/LIRO handling, or document the exact unresolved static edge. No inference of setter execution or electronic-curtain control from message serialization.

## Probe 24 runner prepared (2026-12-30)

The self-contained Windows runner A7S_A7_ShutterProbe24_AutoUpload.ps1 is prepared (SHA-256: 005fd3561a546aed7fd48a5d7b8f73ae38db785a65859813e2d8857d12affea4; 64,913 bytes). Its embedded Python helper is A7S_A7_ShutterProbe24.py (SHA-256: 73bd96be65052e5bc386cfe52cccc1a8ab504b34b881aba6e264891316c3684f; 57,299 bytes).

The runner rechecks the exact A7/A7S libObj.so sizes and SHA-256 identities, resolves PLT imports only where .plt/.rel.plt layout arithmetic maps a requested call target to an actual relocation entry, computes observed T16 LDR-literal + ADD Rd,PC targets while allowing intervening non-clobbering setup instructions, disassembles bounded direct in-library callees, counts whole-.text direct-call references, and locates the known Silent Shutter LIRO diagnostic strings. It uploads only timestamped JSON, Markdown, and SUMMARY.txt report files to the dedicated research branch. The helper is installed in the project tools directory by the runner; firmware/library inputs are only read and hash-checked.

Validation completed here on this final runner revision: Python syntax compilation; PROBE24_SELF_TEST; a synthetic ELF32 PLT/.rel.plt/.dynsym mapping test that verifies three symbol names against their relocation-ordered stubs; the Thumb PC+4 arithmetic vectors for the handler LDR/ADD pairs; and exact equality between the embedded and standalone helper sources. The final embedded Python source matches the standalone helper byte-for-byte. Windows PowerShell is unavailable in this environment, and the actual A7/A7S library scan has not been run here. The first execution on the user's Windows machine remains the validation step.
## Probe 24 result — conditional MsgID gate and unsupported path (2026-12-30)

Probe 24 produced the report in reports/A7S_A7_ShutterProbe24_20261230_201634/. In both selected 0x40E3 handlers, the helper return is compared against 0x768E and 0x75E6. Either value reaches the record-construction block; any other value reaches an explicit SetSilentShutterModeForLiro NON SUPPORTED MsgID diagnostic. The A7 diagnostic string is at 0x011108B0 and the A7S counterpart at 0x00CCE0EB. This strongly identifies the two values as accepted MsgID gates for this handler, although the helper's semantic identity and the message-class names remain unresolved. The success path writes the expected 0x05 / E3 40 / four-byte payload record; subsequent 0x450 / 0x451 checks set the status byte at +8, with unknown outcomes reaching PARAMID_SILENT_SHUTTER_MODE UNKNOWN diagnostics.

Probe 24 also identifies handler-side local logging/formatting callees and their additional PLT references, but it does not resolve any PLT target to a .rel.plt/.dynsym symbol. Its .plt entry-size metadata is 4, while .plt size and .rel.plt count do not provide a defensible one-to-one mapping. No imported API names are claimed. See E-027 and the dedicated research record.

**Probe 24 exit assessment:** the handler's success gate and explicit unsupported-message path are now statically established. The transport/API edge remains unresolved, so Probe 25 focuses on code-level PLT/GOT tracing without assuming a section-wide stub stride.

## Probe 25 objectives

1. Re-verify the exact A7 and A7S libObj.so size/SHA-256 identities before analysis.
2. Inspect every handler/local-callee PLT target as both ARM-state and Thumb-state code. Record raw bytes, decode windows, and exact section/PT_LOAD mappings.
3. Trace ARM literal loads and simple register arithmetic from each called PLT entry. For any indirect load, calculate the effective GOT slot and read it only when file-backed.
4. Match the computed GOT slot by exact relocation r_offset, then use that relocation's linked .dynsym table and symbol index to name the import. Do not infer imports from a guessed .plt stride or sh_entsize.
5. Record .dynamic tags, .plt/.rel.plt/.dynsym/.got section metadata, relocation type counts, and relevant dynamic-symbol name hints to diagnose any remaining unresolved mapping.
6. Compare A7/A7S import identities only when both sides have exact code-to-slot-to-relocation-to-symbol evidence. A dynamic import label does not prove runtime execution.
7. Maintain the distinction between the 0x40E3 sequence/helper, selected handler, MsgID gate values 0x768E/0x75E6, serialized record, transport/receiver, A7 setter 0x43784C61, state 0x43E2CA2C/0x43E2CC4C, and capture-policy consumer.

**Probe 25 exit criterion:** resolve at least one handler-side PLT call by exact GOT-slot/relocation/.dynsym correspondence, or establish the actual stub form and precisely document why that symbol link cannot be recovered from this ELF. Do not infer receiver acceptance or capture effects from a static import label.

## Probe 25 runner prepared (2026-12-30)

The Windows AutoUpload runner A7S_A7_ShutterProbe25_AutoUpload.ps1 is prepared (SHA-256: b982dabbdb70b883b25f8d0a26dd142d902d773e2853c0837ffb13e05004247b; 28,252 bytes). It embeds helper A7S_A7_ShutterProbe25.py (SHA-256: 99ecfe405be699b8bacdab3c63696584f25306c34ac81204728771f6f92c227f; 23,954 bytes) and installs it under the project tools directory. The helper locates the two expected libObj.so files under extracted/A7 and extracted/A7S, checks exact size and SHA-256, parses ELF32 program/section headers, dynamic symbols, REL relocations and dynamic tags, and records ARM/Thumb disassembly plus literal/register traces for the observed PLT targets. It only associates a PLT call with an imported name when the calculated indirect-load slot exactly matches a relocation and that relocation's symbol index resolves through .dynsym. It uploads only timestamped JSON, Markdown, and SUMMARY.txt report outputs on research/a7-ilce7-silent-shutter.

Validation completed here: Python compilation passed; PROBE25_SELF_TEST passed (including PT_LOAD file-backed-vs-memory-only mapping and candidate-stride diagnostic checks); the source embedded in the PowerShell runner matches the standalone helper text exactly. The user Windows environment has Capstone 5.0.7 installed, as used by the preceding probes. PowerShell execution and the actual A7/A7S library inspection have not been run in this environment; the first execution on the Windows machine remains required. No firmware or library inputs are modified.
### Probe 25 runner preflight correction (2026-12-30)

The first Windows invocation stopped before analysis because the runner incorrectly queried Git in the extraction workspace `_A7_Improvements`, while the active Git checkout is the separate `_SonyAFResearch_vptr_probe_worktree`. The failure was a runner path-assumption bug, not an ELF-analysis failure; the report helper had not yet run and no report files were staged.

Corrected runner: `A7S_A7_ShutterProbe25_AutoUpload_Fixed.ps1` (SHA-256 `b982dabbdb70b883b25f8d0a26dd142d902d773e2853c0837ffb13e05004247b`; 28,252 bytes). It keeps the analysis/extraction root at `_A7_Improvements` for locating the exact-hash firmware libraries and Python helper, detects the Git worktree root from the caller's current directory, verifies the expected research branch there, and writes/stages/commits/pushes the report under that worktree's `reports/` folder. This allows the separate worktree `.git` file as well as a normal Git directory. The embedded Python helper is byte-for-byte unchanged from the original Probe25 runner.

Validation of the corrected file: transformation assertions passed; embedded helper equality passed; Python compilation passed; `PROBE25_SELF_TEST PASS`. PowerShell execution and the real A7/A7S library scan remain unverified. Run the corrected script while the PowerShell current directory is `_SonyAFResearch_vptr_probe_worktree` on `research/a7-ilce7-silent-shutter`.
### Probe 25 detached-HEAD preflight correction (2026-12-30)

The second Windows invocation confirmed that Git recognizes the nested research worktree but `git branch --show-current` emits no branch name there. This is the normal detached-HEAD result; the previous fixed runner incorrectly treated empty output as a Git query failure. No analysis ran, the helper was not installed, and no files were staged or committed.

Corrected runner: `A7S_A7_ShutterProbe25_AutoUpload_DetachedHeadFix.ps1` (SHA-256 `1d59a8780c1c9c35d323d7a99f906c8536adda4a4b37626350f20b9749fbd42f`; 30,668 bytes). It now treats blank `branch --show-current` output as a detached-HEAD candidate, resolves HEAD, and only proceeds when HEAD exactly equals the expected local branch tip or its `origin/` tracking ref. In detached mode it pushes the new commit using the explicit non-force refspec `HEAD:refs/heads/research/a7-ilce7-silent-shutter`, then refreshes the local origin tracking ref. If neither expected ref exactly matches HEAD, it stops before writing or staging any report.

Validation: embedded Python helper is byte-for-byte identical to the original Probe25 runner; Python compilation and `PROBE25_SELF_TEST PASS`; separate temporary bare-remote/worktree test verified detached-HEAD detection, explicit branch refspec push, and post-push tracking-ref update. This environment has no PowerShell executable, so Windows PowerShell parsing and runtime remain unverified. The actual firmware-library scan has still not run.
### Probe 25 isolated-worktree runner correction (2026-12-30)

The third Windows preflight correctly refused to commit from detached HEAD `c3957d4df24a76e80f0701e2dc9498ffa1aa1227`. GitHub identifies that commit as `Publish PhaseAF state input follow-up`; it is not the current Silent Shutter research branch tip. The refusal was safe: no analysis was run, no report was staged, and no existing worktree content was changed. The prior exact-commit check was too restrictive for this shared repository worktree, so it was replaced rather than bypassed.

Corrected runner: `A7S_A7_ShutterProbe25_AutoUpload_IsolatedWorktree.ps1` (SHA-256 `7db1c0cd7bae6e0dbb27a081b3e09bb36811dc61703d5dfe162e06c8eaa9400`; 30,601 bytes). It detects the repository from the caller's current directory, verifies that `origin` points to `muzsielod/SonyAFResearch`, fetches only `research/a7-ilce7-silent-shutter`, and creates a uniquely timestamped temporary detached worktree under the Windows TEMP directory from that exact fetched branch tip. It analyzes the read-only firmware libraries from `_A7_Improvements`, writes the three report files only into the isolated worktree, commits them there, and pushes with the non-force refspec `HEAD:refs/heads/research/a7-ilce7-silent-shutter`. After a successful push it refreshes the origin tracking ref and removes only the temporary worktree created by this runner. The caller's pre-existing detached worktree and HEAD are never switched, reset, staged, or committed. If analysis or push fails, the temporary worktree is intentionally retained so any report/commit can be recovered.

The embedded Probe25 helper remains byte-for-byte unchanged (SHA-256 `99ecfe405be699b8bacdab3c63696584f25306c34ac81204728771f6f92c227f`). Validation completed: static assertions confirm the isolated fetch/worktree/push/cleanup flow and absence of the old branch-equality logic; a temporary bare-remote integration test passed for a caller worktree detached at an unrelated PhaseAF-like commit, confirmed a pushed Probe25 commit on the target branch, and verified that the caller's detached HEAD remained unchanged. This environment has no Windows PowerShell executable, so PowerShell parsing/runtime and the actual A7/A7S library scan remain unverified. No firmware or library inputs were modified.
## Probe 25 result — exact PLT/GOT imports and local relative targets (2026-12-30)

Probe 25 completed successfully and was uploaded at commit `e13f8bf36572d83d695d24ab33a1827724a2fc14`, report folder `reports/A7S_A7_ShutterProbe25_20261230_230351/`. Both library hashes match the pinned identities. The isolated-worktree uploader preserved the caller's unrelated detached worktree and pushed only the three report files.

Exact GOT slot / relocation / `.dynsym` resolution produced the A7 imports: 0x1931EC -> ParamStd_Template<int, Type7>::GetValue; 0x19320C -> memset; 0x194F94 -> osal_snd_sync_direct; 0x196090 -> LayoutConverter::getUint8; 0x19696C -> LayoutConverter::getUint64; 0x1973F8 -> osal_valloc_msg_wait; 0x198648 -> osal_free_msg; and 0x1992A8 -> osal_snd_msg. A7 target 0x1966C0 resolves instead through `.rel.dyn` type 23 / symbol index 0 at slot 0x01396A50 to static Thumb pointer 0x0087F89D (code 0x0087F89C).

A7S resolves 0xE1770 -> the same ParamStd_Template<int, Type7>::GetValue import and 0xE3A48 -> vsnprintf. Two symbol-less `.rel.dyn` type-23 pointers resolve to 0x0067BB55 / Thumb code 0x0067BB54 from slot 0x00EE4CD4 (stub 0xE3EC8), and 0x0067B3F9 / Thumb code 0x0067B3F8 from slot 0x00EE4D70 (stub 0xE40C8).

These are exact static relocation links. The OSAL allocate/send/free imports appear through A7's local diagnostic/logging helper call graph, and therefore are not evidence that the serialized 0x40E3 command record itself was accepted or transported to the LIRO setter. Likewise, the symbol-less relative pointers are local code candidates, not imports with a recovered semantic name. See E-028 and the main research record.

**Probe 25 exit assessment:** at least eight A7 import edges, two A7S import edges, and three local relative-pointer destinations are resolved at exact GOT-slot/relocation level. The next useful step is to inspect the local Thumb implementations, especially A7 0x0087F89C and A7S 0x0067BB54 / 0x0067B3F8, to identify their roles and direct callees.

## Probe 26 objectives

1. Re-verify exact A7/A7S library sizes and SHA-256 identities.
2. For each of the three Probe25 symbol-less relative pointers, verify the exact GOT slot word and `.rel.dyn` type-23 / symbol-index-0 relocation; abort that target if the static pointer or relocation differs.
3. Strip only the Thumb tag for code mapping, preserve the original raw pointer, map the function entry into `.text` / PT_LOAD, and decode bounded Thumb CFGs (up to 40 blocks / 360 instructions per root).
4. Record conditional/unconditional branches, direct calls, indirect exits, PC-relative literals, candidate strings, and basic-block termination reasons. Do not assign source-level function names without direct evidence.
5. Search for aligned static word references to each raw/canonical function pointer and perform a clearly labelled Thumb `.text` linear sweep for direct-call xrefs. Treat those xrefs as candidates because stripped code and embedded data can confuse linear disassembly.
6. Compare the three functions and their control-flow/call shapes across A7 and A7S. Identify direct callees and use their argument setup to select the next focused trace; keep any indirect/table-dispatched call unresolved until its target is resolved.
7. Maintain the evidence boundary: local conversion/accessor helper, record construction, diagnostic logging, transport/receiver, A7 LIRO setter 0x43784C61, state 0x43E2CA2C/0x43E2CC4C, and capture-policy consumer remain separate until directly linked.

**Probe 26 exit criterion:** recover bounded disassembly and direct-call/literal inventories for all three relative-pointer targets, plus code/data-reference evidence; if any target is outside file-backed executable memory or its relocation no longer validates, record that and stop interpreting it as code.

## Probe 26 runner prepared (2026-12-30)

Windows runner: `A7S_A7_ShutterProbe26_AutoUpload_IsolatedWorktree.ps1` (SHA-256 `c5dd35ffc4b62ccd5265e198d18888a2c36c9f46df43f4cc51452a8624f88e42`; 29,330 bytes). Embedded standalone helper: `A7S_A7_ShutterProbe26.py` (SHA-256 `ca94c5c9cf561f83c6b1a8b571d6525aefa30d43b4350bc4324f055309144ce5`; 23,521 bytes). The runner fetches the latest dedicated research branch into a fresh isolated temporary worktree, analyzes the exact-hash libraries from `_A7_Improvements`, uploads only timestamped JSON/Markdown/SUMMARY report files with a non-force refspec, then removes only the temporary worktree it created. The caller's existing detached worktree is not reset, switched, staged, or committed.

Validation completed here: Python compilation passed; `PROBE26_SELF_TEST PASS`; the PowerShell embedded helper matches the standalone helper byte-for-byte. This environment has no PowerShell executable or Capstone package, so Windows PowerShell parsing/runtime and real-library function disassembly remain to be verified by the next Windows execution. The user's pinned venv previously ran Capstone 5.0.7 in Probes 21–25. No firmware or library inputs are modified.
## Probe 26 result — A7 zero-return target versus A7S indexed-object helper (2026-12-30)

Probe 26 completed and uploaded at commit `03793b3a021601b6724ed26f0c4f67651ea72bf5`, report directory `reports/A7S_A7_ShutterProbe26_20261230_231511/`. Both pinned libObj.so hashes matched. The report remained read-only.

A7 veneer 0x001966C0 -> slot 0x01396A50 -> static relative pointer 0x0087F89D / Thumb code 0x0087F89C. This body is four instructions and sets r0=0 before returning. Its aligned pointer scan reaches the 80-hit output cap in `.data.rel.ro`; this suggests a widely reused default/fallback method pointer, but does not prove a vtable boundary or method name.

A7S veneer 0x000E3EC8 -> slot 0x00EE4CD4 -> 0x0067BB55 / Thumb code 0x0067BB54. The 35-instruction helper loads the index from `[r0,#0x348]`, uses a 0x5C stride and computes each member address as `object + 0x34C + 0x5C*index`, and calls 0x00697E8C twice, 0x00697DAE once and 0x0067104C twice. A7S veneer 0x000E40C8 -> slot 0x00EE4D70 -> 0x0067B3F9 / Thumb code 0x0067B3F8; that five-instruction thunk adjusts r0 by 0x14 and tail-branches to 0x00678CEC.

Static implication requiring confirmation: if A7 handler calls at 0x00C947CE / 0x00C947DC / 0x00C947EA use the exact slot and static target above, those calls receive zero and cannot satisfy either 0x768E or 0x75E6. That would lead to the unsupported-MsgID diagnostic on this statically decoded route. This is not a runtime observation and is not yet a final conclusion about camera behavior. E-029 records the qualification.

## Probe 27 objectives

1. Re-verify both exact library identities and all Probe25 relative pointer slots/relocations before following them.
2. For the A7 target 0x0087F89C, count all aligned raw/canonical-pointer occurrences without a low hit cap and retain bounded neighboring `.data.rel.ro` word/relocation contexts. Do not assign vtable/class identity solely from nearby pointer-like words.
3. Scan `.text` independently in ARM and Thumb states for direct BL/BLX references to the Probe25 veneers and each relevant local code target. Report each mode, counts and sample callsites. Treat linear-sweep matches as heuristic candidates.
4. On A7S, decode 0x00678CEC (tail target of 0x0067B3F8) and direct callees 0x00697E8C, 0x00697DAE and 0x0067104C. Record bounded CFGs, direct calls, branch exits and PC-relative literals.
5. Preserve object arithmetic from 0x0067BB54: load `index` from `[object+0x348]`, then compute `object + 0x34C + 0x5C*index` and investigate its direct callee arguments before applying semantic names.
6. Compare pointer-reference contexts and all discovered code references across A7/A7S. Keep the A7 zero-return implication conditional on exact call-to-veneer linkage; do not infer runtime execution, setter invocation, sensor mode or curtain suppression.

**Probe 27 exit criterion:** validate the A7 zero-return target's actual use context and produce bounded direct-callee/tail-target traces for the A7S helper. If static evidence continues to show A7's handler calls the zero-return veneer, record that as a probable static unsupported path while explicitly retaining the runtime/relocation qualification.

## Probe 27 runner prepared (2026-12-30)

Windows runner: `A7S_A7_ShutterProbe27_AutoUpload_IsolatedWorktree.ps1` (SHA-256 `9eb5e1be8a9705e7d3671cd6f1dad0a1e555fd6ed65a7c1a416670a3daaec569`; 36,976 bytes). Embedded standalone helper: `A7S_A7_ShutterProbe27.py` (SHA-256 `83c1d767dad435af1ea816902fed320a8be4bafd242a24db607be7e2451ef5ee`). The runner fetches the latest dedicated research branch into its own temporary worktree, analyzes the pinned firmware libraries from `_A7_Improvements`, and pushes only timestamped JSON/Markdown/SUMMARY output with a non-force refspec. It preserves the caller's existing detached worktree.

Validation completed here: Python compilation passed; `PROBE27_SELF_TEST PASS`, including a synthetic aligned-pointer-context test; the embedded Python helper matches the standalone helper byte-for-byte. The runner builds on the previously integration-tested isolated-worktree uploader. No PowerShell executable is available in this environment, so Windows PowerShell parsing/runtime and real library analysis have not been tested for Probe27. The actual analysis still requires execution on the Windows machine. No firmware or library inputs are modified.
## Probe 27 result — A7 static MsgID rejection path strengthened; A7S local helper graph expanded (2026-12-30)

Probe 27 completed and uploaded at `reports/A7S_A7_ShutterProbe27_20261230_234921/`, report commit `db186554eccda5687661aacc94d6b983e268093e`. Both pinned library hashes matched.

A7's zero-return target 0x0087F89C has 107 aligned relocation-backed `.data.rel.ro` references (complete, not truncated). The six central neighboring pointer entries at offsets -4, -2, -1, 0, +1 and +2 are identical across all 107 contexts: 0x87F8BD, 0x87F88D, 0x87F895, 0x87F89D, 0x87F8A5 and 0x87F8AD. This is a repeated function-pointer table shape, but no C++ vtable/class identity is assigned. Direct-call sweeps found 3,928 candidate calls to A7 veneer 0x1966C0 and one separate ARM direct BLX to 0x87F89C at 0xBC18C4.

Crucially, the A7 handler's three calls at 0xC947CE / 0xC947DC / 0xC947EA all target veneer 0x1966C0. Its first exact computed relative GOT slot 0x1396A50 contains static Thumb pointer 0x87F89D, and the target body returns zero. Therefore the statically linked handler path cannot satisfy either nonzero MsgID gate (0x768E / 0x75E6) and reaches the unsupported-MsgID diagnostic, unless runtime code/slot is changed or this route is bypassed. This is strong static ELF control-flow evidence, not a live runtime call trace. It is specific to this handler and does not exclude other camera mechanisms.

A7S helper 0x67BB54 reads `[object+0x348]`, uses 0x5C stride / +0x34C member addressing, and calls 0x697E8C, 0x697DAE and 0x67104C. The latter dereferences a word and returns its negation. Thunk 0x67B3F8 adds 0x14 and tail-branches to 0x678CEC, which loads a byte at +0x1C (combined object offset +0x30). The next-layer wrappers 0x697DAE and 0x697E8C call 0x697C26, 0x697C58, 0x697D34, 0x67B9CC and 0x697D86, with tail exits to 0x693930, 0x6939E4 and 0x697E68. See E-030 and the dedicated research record.

## Probe 28 objectives

1. Re-verify exact A7/A7S libObj.so hashes and the Probe25 `.rel.dyn` type-23 GOT slots before tracing.
2. A7: decode the ARM-state veneer at 0x1966C0, independently recompute/verify its first relative slot 0x1396A50, and show that the slot relocation and loaded static word map to Thumb function 0x87F89C.
3. A7: decode handler 0xC947C0 and extract all four BLX callsites targeting 0x1966C0, distinguishing the three MsgID-gate calls from the fourth secondary NON SUPPORTED MsgID diagnostic call, with local register/setup windows. Decode the separate ARM BLX caller window at 0xBC18C4 without conflating it with the handler route.
4. A7: rerun the complete aligned pointer scan for raw/canonical 0x87F89C/0x87F89D, retain every bounded context, and report neighbor-word frequency by relative slot. Do not assign vtable/class identity without ABI evidence.
5. A7S: decode one further direct-callee layer from 0x697DAE / 0x697E8C: 0x697C26, 0x697C58, 0x67B9CC, 0x697D34, 0x697D86, plus tail targets 0x693930, 0x6939E4 and 0x697E68. Retain direct call/branch/literal information.
6. Compare A7/A7S handler-side call graph and relative-pointer dispatch, but keep the A7 static unsupported path and A7S helper path as model-specific findings.
7. Preserve the proof boundary between application handler success/failure, message serialization/transport, LIRO receiver, A7 setter 0x43784C61, state 0x43E2CA2C/0x43E2CC4C, and sensor/curtain policy.

**Probe 28 exit criterion:** validate the A7 handler-to-veneer-to-relative-slot-to-zero-return chain with local callsite windows and full pointer-neighborhood statistics; recover the bounded A7S next-level call graph. Do not infer live runtime invocation or mechanical-curtain suppression.

## Probe 28 runner prepared (2026-12-30)

Windows runner: `A7S_A7_ShutterProbe28_AutoUpload_IsolatedWorktree.ps1` (SHA-256 `f5f791f49a78fa7ed71e73c0a1e66090b68d8141745b5faaef226f72186dbe19`; 43,408 bytes). Embedded standalone helper: `A7S_A7_ShutterProbe28.py` (SHA-256 `826deceaf43e0f013aa7541b4e085165e779fe528ee2e7bcdfa4227420e74e9c`; 37,573 bytes). The runner fetches the latest dedicated research branch into a fresh isolated temporary worktree, analyzes the pinned firmware libraries from `_A7_Improvements`, and pushes only timestamped JSON/Markdown/SUMMARY output with a non-force refspec. It preserves the caller's existing detached worktree.

Validation completed here: Python compilation passed; `PROBE28_SELF_TEST PASS`; embedded Python helper matches the standalone helper byte-for-byte; static assertions confirmed the isolated-worktree fetch/add/push flow and expected report names. This environment has no PowerShell executable, so Windows PowerShell parsing/runtime and real library analysis have not been tested for Probe28. The actual analysis still requires execution on the Windows machine. No firmware or library inputs are modified.
## Probe 28 result — A7 exact gate callsites reproduced; A7S trace coverage gaps identified (2026-12-30)

Probe28 uploaded at commit `c810daf58d169b0e94f6e720c5cd01e3f7be8ae1`, report folder `reports/A7S_A7_ShutterProbe28_20261231_000522/`. Exact library sizes and SHA-256 identities matched and the report confirmed read-only analysis with no library modifications.

A7: the exact relative slot `0x01396A50` points via `.rel.dyn` type 23 / symbol index 0 to `0x0087F89D` / Thumb code `0x0087F89C`. Four handler calls to its veneer were recovered. Calls at `0x00C947CE`, `0x00C947DC` and `0x00C947EA` are the MsgID-gate stage; `0x00C94800` follows the first unsupported-MsgID diagnostic and is a second diagnostic-value call. The first three calls therefore still reach the static zero-return target before the comparisons against `0x768E` and `0x75E6`. The full pointer-context scan remains 107/107 relocation-backed. The separate ARM caller candidate at `0x00BC18C4` is not fully validated by the Probe28 disassembly window, which terminates before the claimed call instruction.

A7S: 13 bounded function traces were emitted. The report confirms object arithmetic at `+0x348`, stride `0x5C`, and member offset `+0x34C`; it traces local state/predicate helpers, a signed-int-to-float converter, and branches/tail exits through `0x00693930` and `0x006939E4`. The intended tail target `0x00697E68` is absent from the actual root list/output. This is a runner coverage omission, not evidence that the branch does not exist.

No receiver/setter/capture/sensor/curtain conclusion is added. E-031 records the result and the two coverage gaps.

## Probe 29 objectives

1. Re-verify both pinned library sizes and SHA-256 identities before decoding.
2. On A7, decode exactly four bytes at `0x00BC18C4` in ARM state, record the decoded instruction and immediate target, and separately retain small before/after byte windows. Confirm whether the exact instruction is a BLX to `0x0087F89C`; do not rely on a long linear window beginning earlier.
3. On A7S, decode omitted tail target `0x00697E68` and the unresolved direct callees exposed by Probe28: `0x00697BA4`, `0x00697C0E`, `0x00692140`, `0x00691DB4`, `0x00697D66`, `0x0069776C`, `0x0066EA78`, `0x00693528`, and `0x006937EC`.
4. Retain bounded CFGs, direct calls, branches, PC-relative literals, instruction/edge limits, and ARM/Thumb linear-sweep xrefs for these added roots. Preserve the earlier helper entry points for graph context.
5. Keep all A7S observations at register/memory-offset level until independently corroborated; do not infer object names, parameter meanings, or API semantics from offsets alone.
6. Maintain the proof boundary between local conversion, command record construction, transport/receiver, A7 LIRO setter `0x0043784C61`, state `0x43E2CA2C / 0x43E2CC4C`, and the capture-policy/sensor/curtain path.

**Probe29 exit criterion:** validate or reject the exact A7 ARM candidate call instruction and produce bounded traces for `0x00697E68` and the newly exposed A7S direct callees. No runtime execution, camera access, firmware modification, or flash operation is part of this probe.

## Probe 29 runner prepared (2026-12-31)

Windows runner: `A7S_A7_ShutterProbe29_AutoUpload_IsolatedWorktree.ps1` (SHA-256 `348423f9e6b3143f1c7a989fc336f5bb39b1e8741e070b95c9a55a0dab1f7159`; 45,414 bytes). Embedded standalone helper: `A7S_A7_ShutterProbe29.py` (SHA-256 `4b9065f5e1a4778c34fe808023b219e02a3aa937817520f7db55d5ac47151a22`; 39,573 bytes). The runner fetches the latest dedicated branch into its own detached temporary worktree, analyzes the pinned libraries from `_A7_Improvements`, uploads only timestamped JSON/Markdown/SUMMARY reports with a non-force refspec, then removes only its own temporary worktree.

Validation in this environment: Python compilation passed; `PROBE29_SELF_TEST PASS`; the PowerShell-embedded helper matches the standalone helper byte-for-byte; static assertions confirm the isolated-worktree fetch/add/push flow, exact expected report names, and the inclusion of `0x00697E68` plus the newly exposed direct callees. PowerShell itself is unavailable here, so Windows PowerShell parsing/runtime and real-library analysis remain to be verified by the next Windows execution. No firmware or library inputs are modified.

## Probe 29 result — exact A7 call confirmed; A7S helper graph expanded (2026-12-31)

Probe29 report uploaded at `reports/A7S_A7_ShutterProbe29_20261231_101338/` (commit `b93f9f54e850f77453033cd628149600d5cb93a7`). Exact A7/A7S library identities matched; `read_only: true` and `libraries_modified: false`.

The exact ARM instruction at A7 `0x00BC18C4` is bytes `F4 F7 F2 FA`, decoded as `BLX 0x0087F89C`. This confirms the independent direct call to the same four-instruction zero-return function; it is distinct from the handler's four indirect veneer calls. On A7S, the expanded 23-root report decodes `0x00697E68` and shows that `0x00697C26` lazily initializes `[object+0x10]` when null, while `0x00697C58` derives an inverted predicate from bit 1 of `[object+4]`. The `0x00697E8C` / `0x00697DAE` paths then select different helper/exit branches. These are opcode-level observations only.

The Probe29 JSON helper-summary string contained an arithmetic transcription error: `0x348` is the index-source field offset. The instructions load the index from `[object+0x348]`, then calculate `object + 0x34C + 0x5C*index`. The corrected instruction-derived formula is used below and in the main research record.

## Probe 30 objectives

1. Re-verify the pinned A7 and A7S `libObj.so` sizes and SHA-256 identities.
2. Trace the remaining A7S leaves reached by Probe29: `0x0069703A`, `0x00697D24`, `0x00697D44`, `0x006975F4`, `0x00696C64`,  `0x00697B96`, `0x00691F38`, `0x00691E78`, `0x006935D4`, `0x00691B60`, `0x00691B68`, `0x00691B84`, `0x00691CC4`, `0x006920D8`, `0x00693536`, `0x0069361A`, and `0x0068E4E2`.
3. Decode bounded Thumb CFGs and retain direct BL/BLX targets, conditional/unconditional branches, PC-relative literal loads, block/instruction limits, and file-backed executable mappings.
4. Map each newly decoded function back to its originating Probe29 callsite/branch; leave indirect calls and unresolved dispatches open.
5. Keep memory offsets and conversions at instruction level. Do not assign parameter names, class identity, unit semantics, or a command-transport role without independent evidence.
6. Maintain the boundary between local A7S helper logic, command record construction, message transport/receiver, A7 LIRO setter/state fields, capture-policy consumers, sensor readout, and physical curtain operations.

**Probe30 exit criterion:** recover bounded leaf-function traces and identify any additional concrete memory/branch operations; do not infer receiver acceptance, A7 setter invocation, electronic readout, or curtain suppression.

## Probe 30 runner prepared (2026-12-31)

Windows runner: `A7S_A7_ShutterProbe30_AutoUpload_IsolatedWorktree.ps1` (SHA-256 `a0a2e33f60c9c3383974d37fb72c58adae32d31f2cd710777964f6dd8b1ac900`; 20,734 bytes). Standalone helper: `A7S_A7_ShutterProbe30.py` (SHA-256 `5fe7e5834734ed8bb25cfd69f1ec4e36e7f48698fef83465695b74810b09a367`; 14,928 bytes); the runner embeds the helper byte-for-byte.

Validation in this environment: Python compilation and `PROBE30_SELF_TEST` passed; static checks confirmed that the embedded helper matches the standalone helper, the runner uses the expected SonyAFResearch branch, creates an isolated detached worktree, stages only the three Probe30 report files, and pushes a non-force refspec. Windows PowerShell parsing and the real-library Capstone scan have not been run in this environment; the pinned Windows virtual environment and local library files must execute the probe. The user should store the runner in `_A7_Improvements\tools` and launch it from the actual SonyAFResearch worktree. No firmware/library inputs are modified.

## Probe 30 result — A7S numeric helpers and object operations (2026-12-31)

Probe30 uploaded at `reports/A7S_A7_ShutterProbe30_20261231_103705/` (commit `113f29f3debc2db97571f8a59c5c9e8f80f7dff0`). Both library hashes matched and the report confirmed read-only analysis with no library modifications. Seventeen new A7S roots were traced. The report identifies four-field floating-point accumulation at `0x0069703A), a four-iteration four-component transform/scratch-output path at `0x00696C64), a three-component square-root/check path at `0x006975F4), multiple offset-based object stores at `0x006935D4), and pointer-bit operations at `0x00691B68), `0x00691B84), and `0x006920D8`. Two ARM-state helper stubs, `0x000E0478` and `0x000E5DA4`, remain unresolved. The `0x0069361A` CFG reached the 180-instruction limit and requires an expanded trace.

## Probe 31 objectives

1. Re-verify both pinned A7/A7S `libObj.so` identities before decoding.
2. Trace the additional A7S callees reached by Probe30: `0x00693D42`, `0x00691B92`, `0x00691D14`, `0x00691D52`, `0x00696B32), and `0x0068E4FA`.
3. Re-run `0x0069361A` with a 420-instruction budget and `0x006937EC` with an expanded budget; preserve all block/instruction limits and distinguish function-tail targets from fall-through.
4. Correctly extract Thumb `CBZ` and `CBNZ` branch targets from operand 2 (Capstone's second operand) and queue them as conditional CFG edges. Self-test the target extraction independently.
5. Decode A7S ARM-state stubs `0x000E0478` and `0x000E5DA4`, calculate their PC-relative slots, and resolve exact dynamic relocations / symbol names where present.
6. Maintain the boundary between local helpers, diagnostic logging, message transport/receiver, A7 LIRO setter/state fields, capture policy, sensor readout, and physical curtain operations.

**Probe31 exit criterion:** account for all reachable conditional targets in the bounded traces, resolve the two ARM stubs if relocation metadata permits, and clearly report any remaining indirect branches or trace caps. No runtime, receiver, setter, sensor, or curtain conclusion is inferred.

## Probe 31 runner prepared (2026-12-31)

Windows runner: `A7S_A7_ShutterProbe31_AutoUpload_IsolatedWorktree.ps1` (SHA-256 `39433c026bbebd18569c5b176636ba9a381e36a6a4fb1a2e0b38383e43371d9d`; 30,142 bytes). Standalone helper: `A7S_A7_ShutterProbe31.py` (SHA-256 `1026735e7162663fb575a9e10a918643c687923efdc972f960b6743e0bf0022e`; 22,668 bytes). Python compilation and `PROBE31_SELF_TEST` passed, including synthetic CBZ/CBNZ second-operand target checks; the embedded helper is byte-identical to the standalone file. The runner uses redirected files to capture Git stdout/stderr and makes decisions from Git's exit code. The actual Windows PowerShell execution and library scan remain to be tested. Store the runner in `_A7_Improvements\tools` and invoke it from the SonyAFResearch worktree. No firmware/library input is modified.
