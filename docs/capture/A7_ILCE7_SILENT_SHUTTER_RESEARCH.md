# ILCE-7 Silent-Shutter Capability Research

**Status (2027-01-01; through Probe 77):** read-only static reconnaissance in progress. The original ILCE-7 contains the `0x40E3` LIRO handler and writes its command byte to A7 state field `0x43E2CC4C`, but the selected A7 application handler's static message-ID gate resolves to a zero-return routine. No downstream A7 state consumer or capture-policy equivalent is established. The A7S comparison has a statically visible consumer-to-type-to-capture-policy chain, but Probe 73 found no supported-form writer or static alias linking getter cell `0x43EA70A0` to setter-derived block `0x43EA1D84`; runtime identity remains unproven. Probe 74 recovered the bounded A7 IMX157 candidate's five-way TBB at `0x436C598A`. Probe 75 found no direct caller or supported instruction-level code reference; it did find one unclassified A7S tagged function-pointer word in a pointer-rich data region, not proof of an active call. For the A7 candidate, the immediately preceding `[r0+0x1c]` load is compared with `0x11` on the bypass path (the function boundary is not symbol-confirmed), which skips `[r1+7]`; field semantics are unknown. The two `[r5+0x340]` writes are to the function's entry object, while a separate read does not share proven object provenance. Probe 76 found only EFCS application metadata and movie/live-view string anchors, with no supported sensor-readout linkage. Probe 77 found a parallel EFCS sequence RTTI name and adjacent command/completion-name pointer slots in A7/A7S `libObj.so`, but only in data metadata; its bounded raw-pointer scan recovered no EFCS-string pointer in executable load segments and no state-to-capture edge. No selector meaning, A7 full-electronic readout, full-resolution still capability, or mechanical-curtain suppression is established.

This is a parallel firmware-capability workstream for the same original ILCE-7 body. It is intentionally kept separate from the autofocus research questions: the presence of this work in SonyAFResearch does not imply that silent-shutter work improves autofocus.

## Objective

Determine whether the original Sony α7 (ILCE-7), firmware 3.20, can be made to perform fully electronic/silent capture through a carefully scoped firmware adaptation, using the α7S (ILCE-7S), firmware 3.20, as a comparison donor.

The objective is **not** to transplant A7S firmware wholesale. The A7 and A7S have different imager-controller identifiers and different state-structure offsets. Every sensor mode, timing value, capture policy, and actuator command must be traced in the A7 itself.

## Safety and evidence rules

- This work remains offline and read-only during reconnaissance.
- No firmware image has been modified, repacked for installation, or flashed.
- Do not commit proprietary Sony firmware payloads, keys, decrypted partitions, or camera dumps. Keep them local.
- Commit only project-authored notes, scripts, hashes, and legally redistributable metadata.
- Preserve the original firmware package and a verified recovery route before considering any device-side experiment.
- Treat strings, candidate tables, and matching byte patterns as leads, not proof of an executed path.
- Do not infer sensor-mode equivalence across A7 and A7S from matching numeric values.
- Separate a menu/setting path, a state setter, an imager readout mode, and actual mechanical-curtain suppression. They are distinct claims requiring separate evidence.

## Local firmware artifacts examined

These are identifiers and hashes for the local extracted files. The binary payloads are not included in this repository.

| Model | Component | Size | SHA-256 |
|---|---|---:|---|
| ILCE-7S 3.20 | `av-cam.bin` | 11,455,416 bytes | `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e` |
| ILCE-7 3.20 | `av-cam.bin` | 10,884,172 bytes | `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54` |
| ILCE-7S 3.20 | `libObj.so` | 16,184,848 bytes | `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65` |
| ILCE-7 3.20 | `libObj.so` | 21,420,748 bytes | `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b` |

The A7S `av-cam.bin` hash matches the hash prefix used by the public A7S reverse-engineering reference. This anchors the A7S comparison to the same firmware image rather than to an assumed version.

## Confirmed progress

### 1. Both LIRO image bases are validated

The header pointer fields at offsets `0x0C`, `0x10`, `0x14`, `0x18`, `0x1C`, `0x20`, `0x24`, `0x28`, and `0x2C` independently resolve to image base `0x43541000` in both firmware images. This validates the file-offset-to-image-VA mapping used for the handler analysis.

### 2. Original A7 has a registered `0x40E3` LIRO command

The structurally valid A7 dispatch row is:

- File offset: `0xA2FA0C`
- Image VA: `0x43F70A0C`
- Command: `0x40E3`
- Flags: `0`
- Handler pointer: `0x43784C61`
- Padding: `0`
- Handler code file offset: `0x243C60`

The neighboring entries are `0x40E1`, `0x40EB`, `0x40EC`, `0x40E2`, `0x40E3`, `0x40E4`, `0x40E5`, `0x40E6`, and `0x40E7`. Their handler pointers all map into the validated A7 image. This is a real structured dispatch table entry, not an isolated occurrence of the two bytes `E3 40`.

The A7S has the corresponding command in its own dispatch table:

- File offset: `0xAB69E4`
- Image VA: `0x43FF79E4`
- Handler pointer: `0x437A9CB1`
- Handler code file offset: `0x268CB0`

### 3. The A7 and A7S handlers implement the same setter pattern

The 20-byte handler slots begin with matching Thumb instruction sequences.

A7 handler bytes:

```text
03 4B 02 7A 01 20 7B 44 C3 F8 20 22 70 47 00 BF C2 7D 6A 00
```

A7S handler bytes:

```text
03 4B 02 7A 01 20 7B 44 C3 F8 50 22 70 47 00 BF CA 80 6F 00
```

The instruction sequence decodes as a PC-relative state-base setup, a byte read from the incoming command payload at `r0 + 8`, success return value `1`, and a wide store of that byte:

- A7: `STR.W r2, [r3, #0x220]`
- A7S: `STR.W r2, [r3, #0x250]`

The differing immediate is significant: the setter uses a different state-structure field offset in the A7. The code establishes that the A7 accepts the command payload and stores its setting byte. It does **not** establish that the capture pipeline subsequently consumes the byte, selects an electronic readout mode, or suppresses mechanical curtain movement.

Probe 3 ran before Capstone was installed in the project virtual environment, so it preserved raw bytes rather than a Capstone disassembly listing. The instruction interpretation above is based on the Thumb encodings; the Capstone-assisted state-field scan is the next independent cross-check.

### 4. A7S Silent Shutter identifiers also exist in the A7 application layer

The earlier string scan found the following identifiers in the A7 `libObj.so`:

- `SequenceSetSilentShutterMode`
- `MSGID_SET_SILENT_SHUTTER_MODE_CMD`
- `VALUEID_SILENT_SHUTTER_ON`
- `VALUEID_SILENT_SHUTTER_OFF`
- `PARAMID_SILENT_SHUTTER_MODE`
- Additional `SilentShutter` / `SilentShutterMode` strings

The A7 `CautionConfig.so` also contains `SilentShutter` strings. These are useful application/configuration-layer leads, but string presence alone does not prove that the UI exposes the setting, that the message is emitted, or that its message factory and downstream sequence are active.

### 5. A7 and A7S use different imager-controller identifiers

The A7 firmware contains the string `IMX157`; the A7S firmware contains `IMX235`. Both images also contain the diagnostic string `ShutMode:%d is not supported.` The diagnostic cannot by itself be interpreted as a global prohibition of electronic shutter: it may be conditional on the requested mode or controller state.

A heuristic candidate mode-data region was identified in each image:

- A7: file offset `0x64D584`, image VA `0x43B8E584`
- A7S: file offset `0x67FCD8`, image VA `0x43BC0CD8`

The A7S table contains values including `0x4E` through `0x51`; the A7 candidate contains values including `0x4E` and `0x4F`. **Neither candidate array has been semantically identified.** Probe 3 found no direct pointer reference to either array start. They must not be called sensor readout modes until references from the actual SetMode/SetRead code establish their meaning.

## Current conclusion

The original A7 has more than dormant application strings: it has a structurally registered `0x40E3` command and a handler that stores the command byte into an A7-specific state field. The handler's core logic closely matches the A7S implementation.

This makes the original A7 a credible candidate for further investigation. It does not yet prove that the A7 hardware/firmware can execute fully electronic capture. The critical missing evidence is the path from the state byte at `+0x220` to A7 imager mode selection, capture policy, and the final shutter/curtain-control operations.

## Work plan

### Phase A — Trace state-field consumers (next)

1. Run the Capstone-enabled Probe 4 against both local `av-cam.bin` images.
2. Review all candidate Thumb-2 loads/stores using the A7 `+0x220` and A7S `+0x250` displacements.
3. Validate each hit by its surrounding decoded instructions and control-flow context. Exclude the known setter itself from the downstream-consumer list.
4. Identify the function(s) that test or branch on the setting byte. If the code uses an indirect pointer or a copied state structure, expand the search beyond direct immediate-offset accesses.
5. Record a side-by-side A7/A7S consumer map with confidence labels.

**Exit criterion:** at least one defensible downstream consumer is identified, or the direct-access search is documented as inconclusive and the search strategy is expanded.

### Phase B — Resolve the application message and sequence path

1. Resolve the A7 `SequenceSetSilentShutterMode` identifier to its string section, references, related message IDs, sequence factory registration, and vtable/RTTI where available.
2. Determine whether the A7 setting command can be issued by the normal application layer or whether only the low-level handler remains.
3. Compare the A7 application/message path against the known A7S path.
4. Distinguish an active registered sequence from dead strings, unused resources, or an uninstantiated factory.

**Exit criterion:** evidence shows whether the application-level ON/OFF command reaches the `0x40E3` LIRO setter in the A7.

### Phase C — Trace the A7 imager and sensor-mode implementation

1. Identify the exact A7 imager-controller class and its SetMode, SetRead, SetExposure, and GetParam implementations.
2. Trace the `IMX157`-specific mode parameter data and establish the semantics of candidate mode tables through code references.
3. Find all checks involving shutter mode, including the `ShutMode` unsupported path, and determine their conditions.
4. Compare with A7S only after identifying equivalent A7 functions and data structures.
5. Do not copy A7S values `0x4E`–`0x51` into A7 without proof of equivalent mode semantics and timing.

**Exit criterion:** the A7 sensor's available readout modes, shutter classes, and relevant exposure/readout timing constraints are understood well enough to judge electronic-capture feasibility.

### Phase D — Trace capture policy and physical curtain operations

1. Follow the selected A7 mode through capture-policy selection and packet/command construction.
2. Identify exactly where the A7 requests mechanical first- and second-curtain operations.
3. Determine whether the A7 has an existing policy bit/flag that can suppress those operations while preserving required initialization, restoration, and safety behavior.
4. Trace the complete image-readout path to confirm that sensor data is delivered correctly when mechanical curtain operations are skipped.
5. Compare the A7S reference chain as a guide, not as a binary transplant recipe.

**Exit criterion:** a complete A7-specific static path demonstrates that electronic readout can be requested and both exposure curtain operations can be safely bypassed, or establishes a concrete hardware/firmware blocker.

### Phase E — Feasibility decision and validation plan

Only after Phases A–D:

- Write a model-specific patch specification with exact functions, fields, invariants, and dependencies.
- Define static assertions and binary-diff checks before any modified image is produced.
- Define a conservative test matrix for exposure, rolling-shutter artifacts, banding/flicker, flash restrictions, continuous shooting, image corruption, and mechanical restoration.
- Verify stock backup, boot/recovery route, and a way to restore stock firmware before any device-side experiment.
- Treat a first boot or a menu toggle as insufficient validation; image output and physical shutter behavior must both be verified.

**No-go conditions:** unresolved sensor timing, uncertain command semantics, missing restoration path, unverified firmware provenance, unexplained differences in actuator control, or any possibility of leaving the camera unbootable.

## Current open questions

- Which A7 function reads the state byte at `+0x220` after the LIRO handler writes it?
- Does the A7 application-layer sequence actually register and issue the Silent Shutter command?
- What are the real semantics of the candidate A7 mode-data table?
- Can the IMX157 controller select the required electronic readout mode at the needed resolutions, frame rates, and exposure times?
- Does the A7 capture policy contain a curtain-suppression mechanism analogous to the A7S path?
- Which mechanical curtain operations must remain for initialization or restoration, even if the exposure sequence itself is electronic?

## Reference material

- A7S silent-shutter reconstruction: https://github.com/nicolvus/a6000-fw-decomp/blob/main/docs/capture/a7s-silent-reconstruction.md
- A7S/A6000 control path: https://github.com/nicolvus/a6000-fw-decomp/blob/main/docs/capture/s401-a7s-silent-control-path.md
- Public research repository: https://github.com/nicolvus/a6000-fw-decomp

These external references describe the A7S/A6000 work, not the original A7. A7-specific conclusions in this document must come from the ILCE-7 3.20 image and must be revalidated as the analysis proceeds.


## Current handover — 2027-01-01, through Probe 77

### Workspace and provenance

- Repository: `muzsielod/SonyAFResearch`; dedicated branch: `research/a7-ilce7-silent-shutter`.
- Probe 67 report: `reports/A7S_A7_ShutterProbe67_20270101_095530_630296/`; report commit `dcf584682023a4374a64ed5b42e4fa343600c874`.
- Probe 68 report: `reports/A7S_A7_ShutterProbe68_20270101_100503_911535/`; report commit `5583256798a679dfe85b089c8de4351077bf5754`.
- Probe 69 report: `reports/A7S_A7_ShutterProbe69_20270101_103737_899060/`; report commit `c7a4ae357ef3dae9d11a787e9714879fcca80a57`.
- Probe 70 report: `reports/A7S_A7_ShutterProbe70_20270101_111352_696419/`; published at commit `2d9b5f912304d2ee9f2b0a8dc8cee90437320ee4`. The final report includes the corrected A7S fallthrough-target classification.
- Probe 71 report: `reports/A7S_A7_ShutterProbe71_20270101_113807_596263/`; report commit `a0b8154b9cea0147df01d6040d33ad7c7c88eb50`.
- Probe 72 report: `reports/A7S_A7_ShutterProbe72_20270101_122043_348435/`; report commit `3c25c73a9d369535938d43cae64a66e886f6c38e`. The isolated upload staged only its JSON/Markdown outputs, pushed, and verified the remote SHA.
- Probe 73 report: `reports/A7S_A7_ShutterProbe73_20270101_124136_776996/`; report commit `0b7a4e5e4994f129bcfcfc4656802cd0771a1107`. The isolated upload staged only its JSON/Markdown outputs, pushed, and verified the remote SHA.
- Probe 74 report: `reports/A7S_A7_ShutterProbe74_20270101_131847_005194/`; report commit `c474596b4094c9f7a5fefd69df2c9e0a5fb5b393`. The isolated upload staged only its JSON/Markdown outputs, pushed, and verified the remote SHA.
- Probe 75 report: `reports/A7S_A7_ShutterProbe75_20270101_142718_0415/`; Probe 76 report: `reports/A7S_A7_ShutterProbe76_20270101_142718_0415/`. Both use hash-verified A7/A7S `av-cam.bin` and `libObj.so`; synthetic tests and full real-input generation passed. Reports and docs were published at commit `834ad7c8ad23add5649a35e223eb3eeb0b7093f5`; the remote branch SHA was verified.
- Probe 77 report: `reports/A7S_A7_ShutterProbe77_20270101_144952_917/`; report commit `b32428ddec8b1105390572bf3985b75fcd1289e6`. All four A7/A7S `av-cam.bin` and `libObj.so` hashes were reverified; synthetic tests and complete real-input report generation passed. Both libraries have the named EFCS sequence RTTI and adjacent command/completion-name pointer slots (file offsets `0x133E2D0/0x133E2D4` A7; `0xEA7C6C/0xEA7C70` A7S); these are data metadata only. The bounded raw-pointer scan recovered no searched EFCS string pointer in executable load segments and no state/capture/readout/curtain edge; its suspension condition was met. External runner: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\tools\Probe77.py` (SHA-256 `C71722972B56D023F3E380073A60272E66E9E21AD4B1ED7CAD41BE9A5C1E24BD`).
- Publication staged only these reports and research documentation; `main` was not checked out or changed. Probe scripts and firmware inputs remain outside the repository.
- All analysis is offline and read-only. No firmware/library was changed, repacked, transferred, or flashed. Only authored Markdown/JSON reports and this research documentation are published.

### 2026-12-31 baseline progress estimates — evidence check through Probe 77

The supplied estimate was approximately 25–30% overall, with the following area estimates. The status column checks those estimates against the evidence through Probe 77; it does not claim that the percentages are measured completion values.

| Research area | 2026-12-31 estimate | Evidence status through Probe 77 |
|---|---:|---|
| A7 firmware identification and `0x40E3` registration | 90% | Confirmed for the narrow static claim: firmware identity, dispatch-table row, handler, and payload-byte store are established. Runtime reachability is not implied. |
| LIRO setter and state-field identification | 85% | Setter and A7-specific `+0x220` field are confirmed; Probe 67 also resolves separate zero-initialization writes. No exact-address read is established. |
| Application dispatch and message construction | 50% | Partial: Silent Shutter metadata and the A7 handler path are present, but the analyzed message-ID gate returns zero and the successful construction path is not established. Probe 77's EFCS sequence RTTI and adjacent command/completion-name slots are metadata only, not an active constructor or consumer. |
| Connecting the application path to the setter | 15% | Still unresolved: no end-to-end application-to-`0x40E3` setter link; Probe 66's lifecycle utilities do not supply one. |
| A7 capture policy and state consumers | 5% | Still unresolved for A7: Probes 67–71 found no setter-state consumer. Probes 72–73 document the A7S donor consumer/policy chain but do not establish A7 equivalence or getter-cell identity with the setter-derived block. |
| IMX157 sensor readout and electronic modes | 0% | Probes 74–75 recover a five-way byte-indexed dispatch, its bypass, and calculated object-field writes, but not caller provenance, mode meanings, sensor-register programming, or readout semantics. Probes 76–77 add no sensor-readout link; Probe 77's EFCS result remains application metadata. The 0% estimate for established electronic-readout capability remains unchanged. |
| Mechanical-curtain suppression | 0% | No A7 curtain-control or suppression path established. |
| Backport implementation and validation | 0% | Correctly deferred; static prerequisites are unresolved and no firmware or device changes are permitted in this research phase. |

The 25–30% aggregate remains the supplied rough estimate of investigation coverage only. Probes 72–76 do not justify recalculating it: no weighting or completion definition was supplied, and the estimate is not a probability of feasibility, implementation readiness, or likelihood that silent capture works.

Verified local artifact identities:

| Input | Size | SHA-256 |
|---|---:|---|
| `Update_ILCE7V320.exe` | 209,361,976 | `cbce144ff4176c90d1c9d5121b9b1edba18ab91ac8f213abd5b18c6edc3aaa68` |
| `Update_ILCE7SV320.exe` | 218,727,472 | `80c84ff15eb152ebf2f847d44b95f1474689b4d5fb23876c627062a4352ef5a9` |
| A7 `FirmwareData_ILCE7V320.dat` | 205,956,248 | `cd98e3dacc8054a614a258fd2a76e545ee5f2694aa0a2c7f248148b7da3edcc5` |
| A7 `av-cam.bin` | 10,884,172 | `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54` |
| A7 `libObj.so` | 21,420,748 | `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b` |
| A7S `av-cam.bin` | 11,455,416 | `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e` |
| A7S `libObj.so` | 16,184,848 | `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65` |

The separately extracted A7S and `A7S_pr57_stage` libraries/images have identical hashes for these listed A7S artifacts. The extracted A7S firmware-data container was not found at the expected model-specific path; do not report its identity as verified. Python is `3.15.2` from `_A7_Improvements\tools\fwtool-repackaged-pr57\.venv`; Probe 63–70 synthetic self-tests and full report runs pass there with Capstone and pyelftools importable.

### Consolidated Probe 32+ history

- **Probes 32–34:** corrected an earlier A7S tail-target attribution; the A7/A7S firmware filesystem scan found Silent Shutter and front-curtain configuration symbols in both models. These are configuration/name evidence, not proof of an active setting or supported sensor mode.
- **Probes 35–38:** traced application/configuration event candidates for command `0x5B` / parameter `0x291` and query `0x6C` / parameter `0x293`; resolved an A7 Silent Shutter setter path into `SystemEventIssuerCommon::issueEvent`. This establishes an event-issuing path, not its receiver, effect, or an electronic capture path.
- **Probes 39–43:** followed event-ID/model-map resolver and callback setter candidates across `libScalarDaemon.so` and `libObj.so`. Cross-library imports and registration-like functions exist, but the callback/receiver chain was not closed. Direct-call scans do not cover indirect calls or stripped callers.
- **Probes 44–50:** broadened the ELF/callback/model scans. Probe 49 confirms the relocation-backed model conversion table maps `@M00F` to `model/STILL_REC` in both libraries. Probe 50's A7/A7S raw-pointer and Thumb-reference counts differ sharply (49/1,212 vs 0/15); those linear scans are not evidence that the A7 alone has a receiver, and ARM, indirect, and alternate reference forms were not exhausted.
- **Probes 51–54:** found corresponding Silent Shutter strings and method names in both `libObj.so` files, plus candidate method references/callers and mode/event constants. The `0x768E`, `0x768F`, `0x9983`–`0x9985`, `0x450` and `0x451` hits are not by themselves proof of a receiver, a registered callback, or execution. Thumb windows are bounded; indirect dispatch and IT predicates remain limitations.
- **Probes 55–58:** investigated candidate registry globals at A7 `0x01476240` and A7S `0x00F78BC8`. Both addresses are in `.bss` and have no static file value. Literal references, apparent initialization stores, and candidate startup paths were recovered; these should not be conflated with registration of Silent Shutter. Probe 57's `init_arrays` and pointer-word inventories are candidate data, not a recovered list of executed constructors.
- **Probes 59–62:** expanded traces around constructor/lifecycle/startup/search/lookup/resolver candidates. Probe 59 records constructor candidate `0x4523B8`, startup candidate `0x494054`, and a lazy allocator/constructor path at `0x45250C`; A7S analogues are `0x32BE18`, `0x3053F0`, and `0x329EF8`. Probe 62 reports 48 A7 and 49 A7S code references to the registry pointer literal, but does not prove those contexts mutate the intended registry or register key 8 / a Silent Shutter callback. The call-target counts in Probes 60–62 vary with the bounded root set and are not comparable counts of runtime callers.
- **Probe 63:** verified the same A7/A7S library identities and found 48/49 PC-relative references to the candidate `.bss` cells. In bounded linear traces, A7 `0x45250C` and A7S `0x32BF72` each check the cell, allocate `0xB0` bytes when empty, call constructor candidates `0x4523B8` / `0x32BE18`, then store the returned pointer at `0x01476240` / `0x00F78BC8`. Separate cleanup candidates at A7 `0x44FCF4` and A7S `0x329EFC` call an indirect method and clear the cell. Each model has two literal-reference traces with exact-cell stores. These establish a plausible singleton/object lifecycle around the candidate globals, not the object's semantic type, event registration, or any Silent Shutter relationship. Report: `reports/A7S_A7_ShutterProbe63_20270101_091151_195340/`.
- **Probe 64:** resolved the constructor literal loads to A7 `.rodata` table `0xF85A60` and A7S table `0xBA4B40`; each constructor stores that table pointer at the candidate object's base. Each table has four `.rel.dyn` type-23 entries resolving to Thumb code in `.text`. Immediately after the four entries is the same length-prefixed text `15TopologyManager`. This supports, but does not prove, that the Probe 63 singleton is a TopologyManager object; it does not establish its ABI role, a registry relationship, or any Silent Shutter callback. Report: `reports/A7S_A7_ShutterProbe64_20270101_091544_345959/`.
- **Probe 65:** matched `getObjLifeCycleFromEvent` and `getTopLifeCycleFromEvent` diagnostic strings to bounded A7/A7S Thumb windows. Both functions have NULL checks for the event, parameter list, and parameter number. The values `0x57`–`0x5C` are passed in `r0` to a common helper on these NULL/error branches; `0x5B` is the helper argument for the `getTopLifeCycleFromEvent` parameter-list-null branch. This numeric overlap does not show that it is the separate Silent Shutter command `0x5B`. Successful lifecycle lookup, callback registration, and a link to shutter capture remain unproven. Report: `reports/A7S_A7_ShutterProbe65_20270101_092152_699202/`.
- **Probe 66:** followed the non-NULL lifecycle branches and resolved the indirect ARM/Thumb veneers through ELF `.rel.plt` entries. In both models, the event call resolves to `_ZNK5Event12getParamListEv`; the query wrapper sets `r2=1` and resolves to `_ZNK9ParamList3getEmm`. `getObjLifeCycleFromEvent` passes key `0x16060004`, while `getTopLifeCycleFromEvent` passes `0x16060005`; on a non-NULL query result, the return helper loads `[r0 + 0xC]`. A7 GOT slots are `0x13DCA38` / `0x13DF700`; A7S slots are `0xEFB408` / `0xEFD648`. These results identify a bounded event-parameter lookup utility, not a Silent Shutter callback, registry insertion, or capture path. Report: `reports/A7S_A7_ShutterProbe66_20270101_093142_318833/`.
- **Probe 67:** verified A7/A7S `av-cam.bin` hashes and swept the full images in Thumb and ARM modes for exact state addresses, literal-plus-PC constructions, adjacent MOVW/MOVT pairs, and tracked MOV aliases. It recovered the known setter stores at A7 `0x43784C68` -> `0x43E2CC4C` and A7S `0x437A9CB8` -> `0x43EA1FD4`, plus each model's bulk initializer: A7 `0x43785FFE` and A7S `0x437AAFC4` store zero (`r5` was set to zero) to the same field amid many other state writes. Each initializer also writes a halfword at its state-block base. No exact-address reads were recovered by the modeled alias tracker; Probe 5's `+0x220`/`+0x250` candidates remain unlinked to these blocks. Report: `reports/A7S_A7_ShutterProbe67_20270101_095530_630296/`.
- **Probe 68:** confirmed that the five A7 direct calls to candidate reader `0x43834728` are inside wrapper routines that copy entry `r3` to `r5` or `r6` and pass it in the reader's caller `sp+8` slot. Full-image ARM/Thumb sweeps found no direct BL/BLX xrefs to those five wrapper entries. Four entries have exact Thumb function-pointer words at file offsets `0xA32378`, `0xA323A8`, `0xA32440`, and `0xA47C6C`; the surrounding embedded data and dispatch consumer remain unresolved. These pointer words do not establish a state-block or Silent Shutter connection. Report: `reports/A7S_A7_ShutterProbe68_20270101_100503_911535/`.
- **Probe 69:** swept the A7/A7S images in ARM and Thumb modes, confirming the four embedded A7 words resolve to Probe 68 wrapper entries, while finding no tracked code-side reads of those cells and no direct calls to the five wrapper entries. The only tracked A7 data accesses are a read and write of adjacent address `0x43F73430` (read value `2`); another PC-relative construction supplies `0x43F7344C` in `r0` to `BLX r4` at `0x437BCC0A`. A bounded backward definition trace resolves `r4` through `LDR` `0x437BC78C` / `ADD` `0x437BC790` to helper `0x43ABAC68` (Thumb). This call does not load a wrapper-pointer cell and is not evidence of callback or virtual dispatch. In A7S, the independent donor/converter targets have two direct Thumb-call xrefs each; no A7 table layout was presumed. Report: `reports/A7S_A7_ShutterProbe69_20270101_103737_899060/`.
- **Probe 70:** completely recovered the bounded Thumb CFG of A7 helper `0x43ABAC68` (56 bytes, 25 reachable instructions, return at `0x43ABAC9E`, no calls) and found one exact A7S match at `0x43AEEB4E`. The helper consumes `r0` as 8-byte records, terminates on a zero count at `+2`, reads a word at `+4`, uses evolving `r6` to derive `[r6-1]` byte reads, copies to the `r2` cursor, and updates the cursor cell at `r3`; the word is not established as a pointer. At A7 candidate call `0x437BCC0A`, bounded tracking gives `r0=0x43F7344C`, `r3=0x43E4E014` (static word zero), and `r6=0x43F1EC82`, with runtime path/register values unverified. The candidate region has 23 active 8-byte records, all count 2, and a zero-count terminator at `0x43F73504`; its source words do not directly equal setter field `0x43E2CC4C`. Crucially, the helper assignment is path-dependent: `CBZ r1` at `0x437BC77A` selects `0x43ABAC68`, while the nonzero fallthrough selects `0x437BC3F8`; A7S independently shows `CBZ r1` at `0x437E0982` selecting its exact-match helper `0x43AEEB4E` and alternate `0x437E05D4`. The 92 A7 / 93 A7S CFG-reachable indirect sites are candidate callsites, not proof they all execute with those helper targets. This corrects Probe 69's unqualified target wording. No state consumer, callback/vtable dispatch, or capture-policy connection is established. Report: [JSON](../../reports/A7S_A7_ShutterProbe70_20270101_111352_696419/A7S_A7_shutter_probe70.json) · [Markdown](../../reports/A7S_A7_ShutterProbe70_20270101_111352_696419/A7S_A7_shutter_probe70.md).
- **Probe 71:** verified both firmware identities and refined the A7 candidate call using the recovered caller CFG, respecting the 32-bit Thumb instruction boundary at `0x437BC76C`. The valid entry sequence is `push.w` at `0x437BC76C` then `mov r5,r0` at `0x437BC770`; an overlapping decode at halfword `0x437BC76E` is not an instruction. At `BLX r4` `0x437BCC0A`, `r1` is copied from `r5`, so its upstream source is the caller function's entry `r0` (value unresolved); the helper's first instruction overwrites incoming `r1` from `[r3]`. Separately, `LDRB r3,[r7,#0xC]` / `TST r3,#2` / `BEQ` at `0x437BCBF2`–`0x437BCBF8` means the call is skipped when mask `0x2` is clear. `r0` resolves to table `0x43F7344C`, `r3` to cursor cell `0x43E4E014` (static image word zero); neither runtime state is established. The table contains 23 active 8-byte records and an all-zero terminator; none directly matches the known A7 state base, setter field, or setter code. No exact capture-policy anchor is established, so semantic linkage remains unknown. A7S has the independently confirmed exact helper body and its own caller/table candidate; A7 semantics are not projected onto it. Report: [JSON](../../reports/A7S_A7_ShutterProbe71_20270101_113807_596263/A7S_A7_shutter_probe71.json) · [Markdown](../../reports/A7S_A7_ShutterProbe71_20270101_113807_596263/A7S_A7_shutter_probe71.md).
- **Probe 72:** revalidated A7/A7S `av-cam.bin` and `libObj.so` sizes/hashes and documented the donor policy consumer, A7 limitations, EFC metadata-only evidence, and an A7 IMX157 diagnostic anchor. A7S capture consumer `0x43813E90` dereferences the pointer returned by `0x437B38EC`, reads `[object+0x250]`, calls converter `0x4379EC04`, stores the type at capture `+0x78C`, and sets capture `+0x748` when type 2; selector `0x43826D58` returns `0x4E`/`0x4F` under its inputs, while policy `0x438649BC` also has a separate `+0x424` flag path. The static pointer cell `0x43EA70A0`, setter base `0x43EA1D84`, and field `0x43EA1FD4` contain zero, so runtime initialization and object identity remain unproven; the external reconstruction maps type 2 to shutter class 0 and the separate flag to EFC, but physical curtain behavior is not directly verified. For A7, the full Thumb linear scan found one modeled relative-PC reference to `ShutMode:%d is not supported.` at `0x43C5723E`, constructed by `LDR`/`ADD PC` at `0x436C5AD4`/`0x436C5AD8` inside entry candidate `0x436C5886`; no reference to full `Invalid SetExposure Error!!` string start `0x43C571DE` was recovered. The reachable path loads a byte from `[r1+7]`, compares it with 4, and takes `BHI` to the diagnostic path; it passes the value in `r11` to `0x438DAA80` and returns `1`. The bounded CFG has 120 reachable instructions and one return, but leaves `TBB [pc, fp]` at `0x436C598A` unresolved; no source-level method name, mode semantics, readout behavior, or A7 capture policy is established. Both libraries contain FrontEShutter metadata and unsupported-MsgID diagnostics only. Report: [JSON](../../reports/A7S_A7_ShutterProbe72_20270101_122043_348435/A7S_A7_shutter_probe72.json) · [Markdown](../../reports/A7S_A7_ShutterProbe72_20270101_122043_348435/A7S_A7_shutter_probe72.md).
- **Probe 73:** verified the A7/A7S `av-cam.bin` identities and tested supported-form references/accesses to A7S getter cell `0x43EA70A0` and setter-derived state base `0x43EA1D84`. Four exact modeled Thumb reads use the getter cell; the sequence at `0x437B6F60–0x437B6F7E` loads its pointer, reads `[object+0x250]`, calls converter `0x4379EC04`, and stores the result at `[r7+0x7E8]`. No modeled write to the getter cell, raw pointer-word occurrence, or static alias to the setter-derived block was found. The A7 control still has no established counterpart to this getter cell. These results leave pointer initialization/object identity runtime-only under this probe's supported literal/ADD-PC, adjacent MOVW/MOVT, and simple MOV-alias models; they do not establish any A7 consumer or physical shutter behavior. Report: [JSON](../../reports/A7S_A7_ShutterProbe73_20270101_124136_776996/A7S_A7_shutter_probe73.json) · [Markdown](../../reports/A7S_A7_ShutterProbe73_20270101_124136_776996/A7S_A7_shutter_probe73.md).

The underlying per-probe JSON and Markdown reports are the controlling evidence; this summary does not upgrade any candidate, heuristic function boundary, linear-sweep xref, or bounded trace into proof of runtime execution.

### Evidence assessment

**Confirmed static findings**

- The A7 LIRO dispatch table contains command `0x40E3`; its handler at `0x43784C61` stores the payload byte into A7 state block `0x43E2CA2C + 0x220 = 0x43E2CC4C`. The A7S comparison uses state block `0x43EA1D84 + 0x250 = 0x43EA1FD4`.
- Both A7 and A7S `libObj.so` contain the Silent Shutter sequence metadata, parameter/value identifiers, and a populated relocation-backed `0x40E3` message handler.
- In A7 `libObj.so`, the selected `0x40E3` handler calls veneer `0x001966C0`; its relative relocation slot `0x01396A50` points to `0x0087F89C`, a four-instruction routine that returns zero. The handler compares that result with nonzero accepted gate values `0x768E` and `0x75E6`; its analyzed path therefore takes the explicit unsupported-MsgID diagnostic rather than the record-builder success branch. This is a strong conclusion about this statically linked handler path, not proof that every possible A7 route is unsupported.
- The A7S selected handler resolves to a nontrivial indexed-object helper path and serializes the command conditionally. The A7S donor path does not prove equivalent A7 capture behavior.
- The paired lifecycle utilities in both libraries call `Event::getParamList` and `ParamList::get` with keys `0x16060004` / `0x16060005`, then return the parameter object's field at `+0xC`. Their successful path is now resolved through relocation-backed import veneers; its relationship to Silent Shutter remains unproven.
- Probe 67 exactly resolves the A7/A7S setter-derived state bases and fields, and identifies a separate zeroing initializer write to each field. The bounded literal-plus-PC/MOV-alias scan recovered no exact-address reads; this is not a proof against unsupported pointer forms or indirect accesses.
- Probe 72 traces the A7S capture consumer from getter `0x437B38EC` through state-field read `+0x250`, converter `0x4379EC04`, capture type storage `+0x78C`, and the type-2 capture flag at `+0x748`; selector `0x43826D58` has a type-2 path to `0x4E`/`0x4F`, while policy `0x438649BC` distinguishes that path from a separate `+0x424` flag path. Probe 73 confirms the getter cell `0x43EA70A0` is read at four modeled Thumb sites and that one direct consumer reads `[object+0x250]`, but no supported-form writer or static alias to setter base `0x43EA1D84` is established. Static image words for the cell and setter-derived addresses are zero; runtime initialization and object identity are not proven. External A7S evidence maps type 2 to shutter class 0 and the separate flag to EFC, but physical curtain behavior remains unverified.
- Probe 72's full A7 Thumb sweep found a modeled relative-PC reference to `ShutMode:%d is not supported.` at `0x43C5723E`, constructed at `0x436C5AD4`/`0x436C5AD8` inside entry candidate `0x436C5886`. A bounded CFG follows the `r11`/`[r1+7]` value through a `>4` branch to the logger candidate and return; the table branch at `0x436C598A` is unresolved, the source-level method name is unknown, and the value flow across intervening calls relies on the callee-saved-register convention. The full `Invalid SetExposure Error!!` string start has no modeled reference. No mode or readout semantics are assigned.
- Probe 68 confirms the five generic A7 candidate-reader wrappers forward their incoming `r3` argument to `0x43834728` as `sp+8`. Four wrapper addresses occur as embedded Thumb function-pointer words, but no direct ARM/Thumb calls to those wrapper entries were recovered and the data structure/dispatch path is unknown.
- Probe 69 confirms the four embedded words at `0x43F73378`, `0x43F733A8`, `0x43F73440`, and `0x43F88C6C` point to four Probe 68 wrapper entries; no tracked code-side reads of these cells or direct calls to the five wrappers were found. The only tracked data accesses in the candidate region are a read/write of adjacent `0x43F73430`. A separate `BLX r4` at `0x437BCC0A` receives constructed address `0x43F7344C` in `r0` and resolves to helper `0x43ABAC68` (Thumb); this is not a wrapper-cell dispatch and its argument's meaning is unknown.
- Probe 70 identifies the helper's complete bounded instruction behavior and exact A7S byte match. The A7 `0x43F7344C` region has 23 active records followed by a zero-count terminator, but its words are dynamically combined with `r6` and cannot be labeled as direct addresses from static data alone. `r3=0x43E4E014` and `r6=0x43F1EC82` are bounded tracker candidates, not confirmed runtime values. The helper includes no calls or setter/capture-specific references.
- The checked-out firmware package and extracted A7/A7S `av-cam.bin` and `libObj.so` identities match the hashes recorded above and in earlier reports.

**Strong hypotheses, not established conclusions**

- The named A7 Silent Shutter sequence/configuration and the event issuer likely belong to a user-facing setting path.
- The globals `0x01476240` / `0x00F78BC8` are likely singleton pointers to a TopologyManager-like object: each model's constructor installs a four-entry relocated method table adjacent to a length-prefixed `TopologyManager` name candidate. This does not establish that it is an interface/event registry, nor its relation to Silent Shutter.
- Probe 63/64 establish a parallel lazy-allocation and constructor-table shape across both models. Different constructor callees, method targets, and relocations require model-specific analysis; parallel structure does not prove equivalent behavior.
- Probe 65 supports event-lifecycle utilities in the TopologyManager diagnostic family. The inspected windows show NULL/error handling, not a successful lifecycle result or a Silent Shutter callback.
- Probe 66 confirms the successful lookup operation and imported methods, but does not prove that the lifecycle keys are registry selectors, callback IDs, or Silent Shutter identifiers.
- The exact state-field initializer stores found by Probe 67 are writes of zero in bulk state initialization, not evidence of a consumer.
- The Probe 68 embedded Thumb pointers and generic field-displacement readers do not prove a callback, capture-state object, or connection to the LIRO setter.
- Probe 69's nearby helper call and candidate-region address do not identify a callback table, virtual table, state consumer, or connection to Silent Shutter; the four pointer cells remain pointer-only evidence.
- Probe 70's exact helper-code match and structured-looking A7 candidate region do not establish the data structure's semantic role or an A7S/A7 object equivalence beyond identical helper instructions.
- A7's static zero-return gate suggests its ordinary `0x40E3` message route cannot reach the success branch as analyzed. An alternate route, runtime pointer substitution, or independent capture mechanism has not been ruled out.

**Disproved or explicitly rejected interpretations**

- Probe 10 v1 dataflow counts/results are invalid due to PC operand, signed SP offset, and SUB handling defects; only its raw observations remain usable.
- The Probe 11 apparent initializer store is conditionally reachable through the corrected Probe 13 path, but Probe 14–15 show its byte is already 1 in the static image and its semantic role is unknown; it is not established as a shutter flag.
- Probe 12's “bypassed initializer” conclusion was superseded by Probe 13, which followed the counter branch back into the store block.
- The A7S `+0x250` displacement candidate pattern and A7 `+0x220` hits are not standalone proof of a setting consumer; the A7 candidate sites remain unlinked to the LIRO state object.
- The `0x5B` immediate in the Probe 65 TopologyManager trace is passed to a common helper on a parameter-list-null branch; its numeric match to the Silent Shutter command is not evidence that the paths are related.
- A7S `0x4E`–`0x51` values and heuristic A7 mode-table candidates are not identified sensor modes and must not be transplanted.
- Probe 69's linear-sweep resolution of `0x437BCC0A` to `0x43ABAC68` is conditional, not unconditional: the A7 caller assigns that target only on the `CBZ r1` path; the nonzero path assigns `0x437BC3F8`.
- The front-curtain/Silent Shutter configuration strings, event IDs, model names, pointer tables, and relocation candidates do not prove fully electronic readout, image delivery, or mechanical-curtain suppression.

### Address anchors and unresolved links

| Layer | A7 anchor | Status |
|---|---|---|
| LIRO dispatch / setter | command `0x40E3`; handler `0x43784C61`; state field `0x43E2CC4C` | Handler and store are confirmed; consumers are not |
| Application message gate | `libObj.so` handler `0x00C947C0`; veneer `0x001966C0`; slot `0x01396A50`; target `0x0087F89C` | Zero-return and unsupported gate path confirmed statically |
| Sequence/configuration | `SequenceSetSilentShutterMode`; `pvt_SetSilentShutterMode`; command `0x5B` / parameter `0x291`; query `0x6C` / parameter `0x293` | Metadata/event candidates; complete receiver-to-firmware path unproven |
| Event-model map | `@M00F` -> `model/STILL_REC` | Relocation-backed string mapping confirmed; shutter handler registration not proven |
| Singleton candidate | A7 `0x01476240` (`.bss`), lazy path `0x45250C`, constructor `0x4523B8`, table `0xF85A60`; A7S `0x00F78BC8` (`.bss`), lazy path `0x32BF72`, constructor `0x32BE18`, table `0xBA4B40` | Adjacent `15TopologyManager` strings support a type-name candidate; registry role, key 8, and shutter registration remain unproven |
| Event lifecycle | A7 `0x44FC18` / `0x44FC84`; A7S `0x329E20` / `0x329E8C`; `Event::getParamList`, `ParamList::get`, keys `0x16060004` / `0x16060005` | Successful parameter lookup and returned field `+0xC` confirmed in bounded paths; callback registration and shutter linkage remain unknown |
| A7 candidate field reader / pointer cells | routine `0x43834728`; wrapper cells `0x43F73378`, `0x43F733A8`, `0x43F73440`, `0x43F88C6C`; helper `0x43ABAC68`; region `0x43F7344C` | Five calls pass an unresolved pointer in `sp+8`; no wrapper-cell reads or direct calls are confirmed. Probes 70–71 trace the helper and 23 active records, but not a state or capture-policy link; target is conditional on caller-entry `r1 == 0`. Probe 71 traces helper-call `r1` to the caller function's entry `r0`; the adjacent mask-`0x2` test gates the call. |
| A7S capture policy | getter `0x437B38EC`; pointer cell `0x43EA70A0`; field `0x43EA1FD4`; consumer `0x43813E90`; converter `0x4379EC04`; selector `0x43826D58`; policy `0x438649BC` | Static consumer-to-policy chain established. Pointer-cell runtime initialization and identity with setter-derived state remain unproven; no A7 equivalent established. |
| A7 IMX157 diagnostic path | `ShutMode` string `0x43C5723E`; routine entry candidate `0x436C5886`; table branch `0x436C598A`; candidate mode table `0x43B8E584` | One modeled relative-PC diagnostic reference and a bounded mode-value validation path; TBB targets, function identity, mode meanings, and table semantics unknown. |
| Sensor/readout | A7 `IMX157`; A7S `IMX235` | A7-specific readout modes, timing, and electronic-readout semantics unknown |
| Physical shutter | No verified A7 curtain-control path | First/second curtain suppression and restoration unknown |

Still unproven: whether an A7 application path can pass the `0x40E3` handler's gate; whether any alternate handler writes the setter field; whether the A7 field is consumed; whether the A7S consumer's pointer aliases the setter-derived block at runtime; what the A7 `IMX157` SetMode/SetRead/SetExposure modes mean; whether capture policy can skip both mechanical curtains; and whether image transfer/save remains correct.

### Next investigation and safety boundary

Probes 63–77 are complete. Probe 66 resolved event-parameter lookup helpers but found no shutter callback. Probes 67–71 established the setter fields and did not link the A7 `+0x220` candidates to the setter block; the generic pointer/table branch remains suspended absent a concrete shutter-specific anchor. Probes 72–73 established a bounded A7S consumer-to-capture-policy chain and four modeled getter-cell reads, but no supported-form pointer-cell writer or static identity link to the setter-derived block.

Probe 74 recovered all five bounded A7 TBB targets and reachable paths from the `0x436C5886` function-shape candidate. Probe 75 found the preceding `[r0+0x1c]` load compared with `0x11`; that path bypasses `[r1+7]` and calls a helper using `object+0x21c`, but the field's semantics remain unknown. The other path selects five branches from `[r1+7]`. Its two writes at `[r5+0x340]` are to the function's entry object (`r5=r0`); the only other displacement match is a read at `0x435FDE18` whose `r5` object is not linked. No direct BL/BLX caller or supported instruction-level code reference was found. A7S has one raw tagged-word candidate at `0x43FCE078` for `0x436F4169` amid pointer-like words, but no owner, table registration, or runtime dispatch is proven. The A7S analog has a different selector/object layout and helper targets; the match is structural only.

Probe 76 bounded the comparison without inventing missing paths: A7 mechanical-still readout/curtain behavior remains unknown; EFC identifiers plus an unsupported-message diagnostic remain application metadata; MovieCodec/movie-command/LiveView strings do not establish sensor setup or still-resolution capability; and the A7S type/capture-policy chain is software evidence with pointer identity and physical curtain action unresolved. Probe 77 further found a parallel EFCS sequence RTTI name and adjacent command/completion-name slots in both `libObj.so` files, but no supported executable pointer reference, state provenance, or capture consumer. This is a metadata-level comparison, not a code-path equivalence. Neither probe establishes a semantic label for any selector, A7 full-electronic readout, full-resolution still capture, or mechanical-curtain suppression. Probe reports: [Probe 75 JSON](../../reports/A7S_A7_ShutterProbe75_20270101_142718_0415/A7S_A7_shutter_probe75.json) · [Markdown](../../reports/A7S_A7_ShutterProbe75_20270101_142718_0415/A7S_A7_shutter_probe75.md); [Probe 76 JSON](../../reports/A7S_A7_ShutterProbe76_20270101_142718_0415/A7S_A7_shutter_probe76.json) · [Markdown](../../reports/A7S_A7_ShutterProbe76_20270101_142718_0415/A7S_A7_shutter_probe76.md); [Probe 77 JSON](../../reports/A7S_A7_ShutterProbe77_20270101_144952_917/A7S_A7_shutter_probe77.json) · [Markdown](../../reports/A7S_A7_ShutterProbe77_20270101_144952_917/A7S_A7_shutter_probe77.md).

#### Probe 73 — A7S consumer-state object identity (completed)

- **Hypothesis:** the object returned through A7S getter `0x437B38EC` and consumed at `[object+0x250]` is the state block whose setter-derived field is `0x43EA1FD4`.
- **Direct relevance:** validates whether the recovered donor-side capture-policy branch actually consumes the Silent Shutter setter state rather than an unrelated object with the same field offset.
- **Expected evidence:** exact references and stores to pointer cell `0x43EA70A0`; a bounded writer/initializer and call path; tracked pointer provenance to `0x43EA1D84` or an explicit reason that static identity cannot be established. Compare A7 only where corresponding construction or policy structure is independently recovered.
- **Exit criterion:** enumerate the supported writer/caller forms and document remaining runtime-only uncertainty if no static alias is recovered.
- **Result:** four exact modeled Thumb reads from cell `0x43EA70A0`, including the direct `[object+0x250]` consumer at `0x437B6F6C`; no modeled writer, raw pointer-word occurrence, or alias to `0x43EA1D84` was found. The direct sequence calls converter `0x4379EC04` and stores the result at `[r7+0x7E8]`, but does not prove the object identity or capture reachability. The scan is bounded to supported literal/ADD-PC, adjacent MOVW/MOVT, and simple MOV-alias forms. A7 has no established equivalent getter path. The suspension condition was met; do not resume generic cell-writer searches absent a new shutter-specific anchor.
- **Report:** [JSON](../../reports/A7S_A7_ShutterProbe73_20270101_124136_776996/A7S_A7_shutter_probe73.json) · [Markdown](../../reports/A7S_A7_ShutterProbe73_20270101_124136_776996/A7S_A7_shutter_probe73.md). Report commit `0b7a4e5e4994f129bcfcfc4656802cd0771a1107`.

#### Probe 74 — A7 IMX157 shutter-mode dispatch (completed)

- **Hypothesis:** the A7 routine candidate at `0x436C5886` reads a shutter-mode selector from `[r1+7]` and dispatches five mode-specific paths through `TBB [pc,fp]` at `0x436C598A`.
- **Direct relevance:** follows the A7-specific `ShutMode` diagnostic anchor into its actual bounded per-case sensor/timing configuration code without transferring A7S mode meanings.
- **Expected evidence:** complete CFG and TBB entries, input/caller provenance, each case's structure/register operations, and code/data-flow evidence before inspecting candidate table `0x43B8E584`.
- **Exit criterion:** recover the bounded dispatch and supported input provenance, or document its unresolved indirect callers and semantics.
- **Suspension conditions:** no broad pointer/helper expansion; do not inspect `0x43B8E584` without a concrete reference; no semantic names inferred from strings; static analysis only, with no firmware/device/hardware changes.
- **Result:** the CFG has 290 reachable instructions, one return at `0x436C5B7C`, and no unresolved ordinary direct-flow edges; the TBB entries are bytes `03,0B,2B,60,7A`, targeting `0x436C5994`, `0x436C59A4`, `0x436C59E4`, `0x436C5A4E`, and `0x436C5A82`. The `r3==0x11` branch bypasses the selector read; the other path reads byte `[r1+7]`, bounds it to 0–4, and preserves it in `r11` across three bounded helper calls. Per-case code changes object flags/fields, copies selected input bytes, and computes/stores values using lookup data and helper calls. Full-image ARM/Thumb direct-call and supported-form code-reference scans found no caller or exact function pointer. No direct sensor-register/actuator write or shutter/readout semantics are established. No supported-form reference tied `0x43B8E584` to this routine, so its contents were not inspected. IT-block predicates are present but not encoded into CFG path constraints.
- **Report:** [JSON](../../reports/A7S_A7_ShutterProbe74_20270101_131847_005194/A7S_A7_shutter_probe74.json) · [Markdown](../../reports/A7S_A7_ShutterProbe74_20270101_131847_005194/A7S_A7_shutter_probe74.md). Report commit `c474596b4094c9f7a5fefd69df2c9e0a5fb5b393`.

#### Probe 75 — A7/A7S selector, bypass, and EFCS provenance (completed)

- **Hypotheses:** A7 selectors may correspond to capture modes but must not be named without caller evidence; `r3==0x11` may be a special state but is not assumed to be shutter mode; `[r5+0x340]` may be a shared calculated output whose owner/consumer needs independent proof; the A7S function may be a model-specific structural analog.
- **Direct relevance:** determine whether the A7 dispatcher, bypass, or output is linked to mechanical still or EFCS, and compare only independently supported A7S structure.
- **Expected evidence:** selector and `r3` dataflow; direct/indirect caller evidence; output-field writer/read identity; EFC-specific code/dataflow if present.
- **Exit criterion:** establish a shutter/capture linkage or document supported caller and consumer forms that remain unresolved.
- **Suspension conditions:** stop without a shutter-specific caller/consumer; no generic callback expansion, firmware/device/hardware work, or semantic mode labels from strings.
- **Result:** the A7 candidate's `[r0+0x1c]` value is compared with `0x11`; its bypass calls `0x436C6C10` with `r0=object+0x21c` and returns 2. Field meaning remains unknown. Otherwise `[r1+7]` selects TBB cases 0–4. In-function `r5=r0` ties two halfword writes at `+0x340` to the entry object. The separate reader at `0x435FDE18` has no established same-object provenance. A7 has no direct call or raw pointer-word hit; A7S has no direct call but one raw tagged-word candidate at `0x43FCE078` (`0x436F4169`) in a pointer-rich region; its ownership/dispatch is unproven. No EFC-specific edge was established; EFC terms remain `libObj.so` metadata.
- **A7S comparison:** the analog tests `[r0+0x1ac]`, reads selector `[sl+9]`, uses different case targets, and calls another helper on its `0x11` bypass. The shared shape does not establish matching semantics.
- **Report:** [JSON](../../reports/A7S_A7_ShutterProbe75_20270101_142718_0415/A7S_A7_shutter_probe75.json) · [Markdown](../../reports/A7S_A7_ShutterProbe75_20270101_142718_0415/A7S_A7_shutter_probe75.md).

#### Probe 76 — Still, EFCS, and movie/live-view comparison (completed)

- **Hypothesis:** available static evidence can distinguish mechanical still, EFCS still, movie/live view, and A7S silent capture without treating streaming as proof of full-resolution silent still.
- **Direct relevance:** keep readout, exposure dimensions/timing, buffering, and curtain policy as separate claims.
- **Expected evidence:** bounded model-specific code/dataflow anchors for each path, with explicit gaps where no path is established.
- **Exit criterion:** produce an evidence-only comparison and stop where linkage is absent.
- **Suspension conditions:** no inference from labels/strings to readout, still-resolution capability, exposure timing, or curtain suppression; no broad subsystem expansion or hardware work.
- **Result:** A7 mechanical still remains unknown; EFC has application sequence/message identifiers and a rejected-message diagnostic but no verified firmware consumer; movie/live-view has only string anchors and no verified sensor setup or still-resolution link; A7S has the bounded software capture-policy path from Probe 72, but pointer/object identity and physical actuator response remain unverified. The A7/A7S five-way dispatches are structurally similar, not semantically mapped. The comparison does not establish A7 electronic-readout capability.
- **Report:** [JSON](../../reports/A7S_A7_ShutterProbe76_20270101_142718_0415/A7S_A7_shutter_probe76.json) · [Markdown](../../reports/A7S_A7_ShutterProbe76_20270101_142718_0415/A7S_A7_shutter_probe76.md).

#### Probe 77 — EFCS still-path positive control (completed; path unresolved)

- **Hypothesis:** EFCS application metadata can be followed to a concrete A7 sequence/state consumer and capture-policy edge, with A7S used only as a bounded comparison.
- **Direct relevance:** use EFCS as a still-capture positive control without equating it to full electronic silent readout.
- **Expected evidence:** sequence/message handlers and callers, state-field provenance, sensor/readout/timing operations, and mechanical-curtain policy branches.
- **Exit criterion:** establish a state-to-capture edge or model-to-model code-structure comparison; otherwise document the narrow dependency and stop.
- **Suspension conditions:** stop if evidence is limited to strings, identifiers, RTTI, and data metadata without a supported object/caller/capture edge; no broad callback or graph expansion.
- **Result:** all four firmware input hashes were verified and the complete synthetic/real-input report path passed. Both `libObj.so` files contain the `SequenceSetFrontEShutterMode` RTTI name and adjacent command/completion-name pointer slots in `.data.rel.ro` (A7 file slots `0x133E2D0/0x133E2D4`; A7S file slots `0xEA7C6C/0xEA7C70`). No searched EFCS string has a direct raw-pointer reference in an executable load segment; the scanned `av-cam.bin` files contain no matching EFCS labels. No executable caller, state-field edge, sensor/readout/timing call, capture-policy branch, or curtain decision is established. The cross-model result is metadata-level only, not a code-structure comparison; the exit criterion was not met and the suspension condition was.
- **Limits:** the raw-pointer scan does not cover PC-relative, MOVW/MOVT, GOT-relative, or computed-address references. RTTI and message-name tables do not establish runtime registration or execution.
- **Report:** [JSON](../../reports/A7S_A7_ShutterProbe77_20270101_144952_917/A7S_A7_shutter_probe77.json) · [Markdown](../../reports/A7S_A7_ShutterProbe77_20270101_144952_917/A7S_A7_shutter_probe77.md). Report commit `b32428ddec8b1105390572bf3985b75fcd1289e6`.

Keep the A7 message-ID rejection and A7S getter-cell/setter-state identity documented and deprioritized unless a new shutter-specific code/capture anchor appears. Probe 77 met its suspension condition at EFCS metadata/RTTI; do not expand generic callbacks or tables to force a consumer link. Treat movie/live-view strings as leads, not readout evidence. Preserve unknowns and static/runtime distinctions; no firmware modification, repacking, device installation, flashing, or autofocus work.

Before any report upload, verify exact input hashes, run synthetic tests and the complete real-input report-generation path, inspect both JSON/Markdown outputs, and prove only that report directory is staged. Probe 72 used a detached temporary worktree on the dedicated branch, staged only its two report files, pushed, and checked the remote ref SHA; continue using that isolation pattern. Commit only authored documentation/report outputs on `research/a7-ilce7-silent-shutter`; never modify `main`.

### Resume commands

```powershell
$root = 'C:\Users\Muzsi\Desktop\Projects\_A7_Improvements'
$python = Join-Path $root 'tools\fwtool-repackaged-pr57\.venv\Scripts\python.exe'
$repo = 'C:\Users\Muzsi\Documents\GitHub\SonyAFResearch'
& $python (Join-Path $root 'tools\Probe67.py') --self-test --project-root $root --repo $repo
& $python (Join-Path $root 'tools\Probe69.py') --self-test --project-root $root --repo $repo
& $python (Join-Path $root 'tools\Probe70.py') --self-test --project-root $root --repo $repo
& $python (Join-Path $root 'tools\Probe70.py') --output-dir (Join-Path $root 'reports\A7S_A7_ShutterProbe70_local') --project-root $root --repo $repo
& $python (Join-Path $root 'tools\Probe71.py') --self-test --project-root $root --repo $repo
& $python (Join-Path $root 'tools\Probe71.py') --output-dir (Join-Path $root 'Probe71_local_output') --project-root $root --repo $repo
& $python (Join-Path $root 'tools\Probe74.py') --self-test --input-root (Join-Path $root 'extracted') --repo $repo
# Probe 74 report is uploaded; the A7 dispatch is mapped, but callers and mode semantics remain unknown.
# Latest Probe 74 report commit:
c474596b4094c9f7a5fefd69df2c9e0a5fb5b393
```


## Probe 4 — state-field displacement scan (2026-12-30)

Capstone 5.0.9 was installed successfully in the existing project virtual environment. Probe 4 then decoded Thumb-2 instructions around every candidate load/store whose immediate displacement equals the setter's field offset.

Results:

| Image | Offset searched | Raw immediate load/store candidates |
|---|---:|---:|
| A7S | `+0x250` | 131 |
| A7 | `+0x220` | 111 |

**Interpretation constraint:** these counts are not counts of confirmed accesses to the Silent Shutter setting. The same displacement occurs in unrelated objects and stack frames. The scan is a broad candidate generator only. Each hit needs object-pointer provenance, surrounding control flow, and function identity before being classified as a consumer.

### A7S comparison anchors now available

The public A7S reconstruction identifies:

- Converter `0x4379EC04`: maps the UI setting through a `{0,2}` table; type 2 is the Silent case.
- A7S callers at `0x437B65A0` and `0x43813D90`.
- One caller reads `S[0]+0x250`; the A7S state singleton is reported at `0x43EA70A0`.
- Capture selector `0x43826D58`: type 2 selects sensor drive modes `0x4E/0x4F`.
- Capture policy `0x438649BC`: type 2 selects shutter class 0.
- IMX235 SetMode `0x436F3B44`; IMX235 SetExposure `0x436F4168`.

Probe 4 independently surfaced the A7S accesses at `0x437B6F70` and `0x43813E90` with calls to `0x4379EC04`. The latter aligns with the published `0x43813D90` caller's code region. This is a useful anchor for comparative function tracing.

### Original A7 status after Probe 4

Probe 4 did **not** yet identify a verified A7 equivalent of the A7S converter, capture selector, or shutter-policy branch. The `+0x220` candidates include many unrelated object/stack accesses. The presence of an A7 `0x40E3` handler remains established, but whether an A7 consumer converts the stored byte into a Silent capture type remains open.

The A7 imager-controller marker is `IMX157`; the A7S marker is `IMX235`. Numeric drive-mode IDs and register-table values must be resolved separately for each controller.

## Refined next research step — Probe 5

The next probe should stop treating the field displacement as a global identity. It should:

1. Disassemble the A7/A7S `0x40E3` handlers and resolve their PC-relative state-block address calculations.
2. Extract code windows around the A7S converter callers and known capture/policy functions from the public reconstruction.
3. Search the A7 for equivalent function structure, with immediate field displacement normalized from `+0x250` to `+0x220`, and report candidate functions plus complete disassembly windows.
4. Search for A7-specific selector tables, calls and branch conditions; do not assume the A7S `{0,2}` table or capture functions exist unchanged.
5. Produce a ranked candidate list with instruction bytes, VA, file offset, call targets and explicit confidence; do not label a candidate as a confirmed consumer without pointer/data-flow evidence.

If no A7 equivalent converter exists, investigate whether the A7 handler is dormant or only accepts a command with no active capture consumer. In parallel, continue the A7-specific IMX157 SetMode/SetExposure trace and determine whether any suitable electronic readout mode and curtain policy exist.

**Probe 4 limitation:** it searched for instruction immediates, not register provenance or object identity. Its 131/111 counts must never be presented as confirmed consumer counts.


## A7S donor path to reconstruct model-specifically

The public A7S 3.20 static reconstruction supplies a concrete comparison chain. These are **A7S findings**, not proof that the original A7 implements the same downstream logic:

1. LIRO command `0x40E3` stores the payload byte at state block `0x43EA1D84 + 0x250`.
2. Converter `0x4379EC04` maps the UI setting through the table at `0x43BC1658` (`{0,2})); type 2 is the Silent case. It also checks additional capture conditions and has a debug override.
3. Its callers include `0x437B65A0` and `0x43813D90`. The latter path writes the converted type into capture state `+0x78C); type 2 also sets capture field `+0x748`.
4. Capture selector `0x43826D58` selects drive modes `0x4E/0x4F) for the Silent type, and another mapping stage may select `0x50/0x51`.
5. Shutter-class policy `0x438649BC` selects class 0 for type 2 under its stated conditions.
6. IMX235 SetMode `0x436F3B44` has dedicated entries for the Silent drive modes. The corresponding configuration matrix differs substantially from the normal still-photo mode.
7. IMX235 SetExposure `0x436F4168` accepts several ShutMode values and rejects 2. The mapping from policy class 0 to SetExposure parameter 9 is still identified as an inference in the external reconstruction.

The donor research explicitly leaves electrical meaning of the sensor register values and full image transfer/save behavior unverified. It also does not by itself prove the physical curtain is suppressed. The A7-specific investigation must close these same links in the A7 image and trace its own mechanism-control path.

Sources:
- [A7S execution trace](https://github.com/nicolvus/a6000-fw-decomp/blob/main/work/claude/a7s_silent_execution_trace.md)
- [A7S selector closure](https://github.com/nicolvus/a6000-fw-decomp/blob/main/analysis/s402_static_closure/a7s_silent_selector.json)
- [A7S reconstruction and sensor comparison](https://github.com/nicolvus/a6000-fw-decomp/blob/main/docs/capture/a7s-silent-reconstruction.md)

## Probe 5 runner

The Probe 5 PowerShell runner is designed for the local extracted A7/A7S images and the existing Capstone-enabled virtual environment. It derives the state-block base from each handler's PC-relative literal sequence; searches field loads followed by calls or branch tests; records pointer and literal references to the derived block/field; extracts the known A7S comparison windows; and looks for candidate `{0,2}` tables in both images.

The output remains a candidate report. An offset match or similar instruction sequence is not sufficient to establish object identity, call reachability, or runtime use. The next interpretation step is to compare each candidate's function context and pointer provenance against the A7S anchors.


## Probe 5 execution and automatic Git upload

The self-contained Windows runner is supplied with this research update as `A7S_A7_ShutterProbe5_AutoUpload.ps1`; save it in the local project's `tools` directory before running it.

Run it from the local A7 improvement project:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
& "C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\tools\A7S_A7_ShutterProbe5_AutoUpload.ps1"
```

The runner writes its embedded Python helper to the local `tools` directory, uses the existing Capstone-enabled virtual environment, and validates both complete firmware files by exact size, SHA-256, handler bytes, and decoded setter displacement before producing results. It creates a timestamped local directory under `reports` containing the JSON trace, Markdown summary, and `SUMMARY.txt`.

Unless `-NoUpload` is supplied, the runner clones only the dedicated research branch into a temporary worktree, copies only that report directory, commits it, pushes it, and verifies that the remote branch head equals the pushed commit. It never stages or uploads either firmware image, decrypted partition, local helper environment, or unrelated worktree changes. On a failed push, the local report is retained and the temporary clone is left in place for recovery.

Upload requires Git for Windows and a credential with write access to this repository. An authenticated GitHub CLI session (`gh auth status`) is preferred and is wired into Git; otherwise the configured Git Credential Manager credentials are used. The optional `-NoUpload` switch runs the probe locally without publishing its report.

The uploaded report is the input for the next analysis pass. Candidate field accesses remain unconfirmed until object-pointer provenance, control flow, and caller identity are established.


## Probe 5 runner correction (2026-12-30)

The first automatic-runner attempt stopped during the independent setter-displacement check, before analysis reports were generated or uploaded. The cause was in the probe, not the firmware: the handler slot includes a 32-bit literal-pool word after the `BX LR` return. Capstone was asked to decode the full 20-byte slot and interpreted the literal bytes as a spurious `STRH` with displacement `6`, overwriting the real `STR.W` displacement.

The corrected runner now stops instruction inspection at `BX LR`, identifies the setter store by its `r3` base register, and requires exactly one match for the expected field offset. Static regression checks confirm:

- A7: literal `0x006A7DC2` plus PC value `0x43784C6A` derives state block `0x43E2CA2C`; setter store displacement `0x220`.
- A7S: literal `0x006F80CA` plus PC value `0x437A9CBA` derives state block `0x43EA1D84`; setter store displacement `0x250`.

The embedded Python source compiles successfully. Full firmware analysis still requires running the corrected script on the local, hash-verified firmware files. The failed run's timestamped output folder may be empty; retain it as a diagnostic record or remove it manually after successful rerun.


## Probe 5 results — validated donor chain, A7 consumers still unresolved (2026-12-30)

The corrected automatic Probe 5 completed against both exact-hash firmware images. The reports were published in commit `0a2052fdfc201eca1b41fdeac897754cfac93499` under `reports/A7S_A7_ShutterProbe5_20261230_095852/`.

### Verified by Probe 5

- The handler-derived state blocks independently resolve to A7S `0x43EA1D84` (field `0x43EA1FD4`, offset `+0x250`) and A7 `0x43E2CA2C` (field `0x43E2CC4C`, offset `+0x220`).
- Capstone confirms each setter store before `BX LR`; the literal pool after the return is excluded from decoding.
- No raw 32-bit pointer occurrences or PC-relative LDR-literal references to either derived state-block/field address were found.
- The A7S field scan yielded 134 instruction candidates (76 reads, 58 writes); the A7 scan yielded 111 (65 reads, 46 writes). These remain displacement-only candidate sets.
- The A7S candidate at `0x43813E90` structurally reproduces the published converter-to-capture sequence: load `[r3,#0x250]`, call converter `0x4379EC04`, compare the result with 2, store it to capture-state `+0x78C`, and set capture-state `+0x748=1` when the result is 2. This is a strong code-pattern match. However, the candidate's base register is loaded indirectly (`r3 = [r5]`), and Probe 5 found no direct references to the setter-derived block. The identity between this caller's object and the LIRO setter's state block therefore remains unproven, as in the qualification in the external A7S reconstruction.
- The A7S selector table at `0x43BC1658` independently decodes to `[0,2]`.

### Original A7 interpretation

- None of the 111 A7 displacement candidates has the donor chain's local pattern of a field load followed by a call and a `cmp #2`; none of their stored instruction windows writes capture-state offsets `+0x78C` or `+0x748`.
- Several high-ranked A7 hits are false positives for this question: they load an entry from an object vtable at offset `+0x220` and immediately invoke it with `BLX`. Those are virtual dispatch slots, not reads of the silent-shutter state field.
- A7 byte-read candidates at `0x43834744` and `0x437AB48A` remain unresolved. Their base-register provenance has not been tied to the handler's state block. The former compares the loaded byte with another value; the latter copies the byte into a separate structure. Neither is classified as a silent-shutter consumer.
- There is therefore still no confirmed A7 counterpart of the A7S converter/capture-type path. This is a meaningful negative result for the simple direct-field pattern, not proof that no indirect or differently structured consumer exists.

### Next probe — establish object provenance and function identity

1. Recover wider containing-function context for the A7 byte-read candidates and the best A7S donor caller.
2. Trace the base register backward through moves, loads, PC-relative literals, and incoming method arguments; distinguish vtable offsets from data fields.
3. Identify callers and singleton/object construction for any candidate whose base pointer can be tied to the A7 setter's state.
4. Search the A7 code for normalized converter/capture-policy logic even if its register allocation, offsets, or control flow differ from A7S.
5. If that path remains absent, prioritize the A7 application sequence/message registration path and A7-specific imager-controller implementation rather than expanding raw displacement matching.

**Do not patch or transplant values based on Probe 5.** The A7 downstream consumer and IMX157 readout/shutter policies remain unproven.


## Probe 6 — targeted object-provenance trace (prepared 2026-12-30)

Probe 6 targets the unresolved byte-read candidates from Probe 5 rather than repeating the broad displacement scan. It extracts wider instruction context, searches backward for plausible Thumb PUSH-based function entries, and records a heuristic last-writer chain for each candidate base register. The A7S converter caller at `0x43813E90` is included as the donor comparison; A7 candidates `0x43834744` and `0x437AB48A` are the primary targets. Additional adjacent-field-copy and vtable-dispatch sites are included to help distinguish real data fields from virtual method slots.

The runner is `A7S_A7_ShutterProbe6_AutoUpload.ps1`. Save it in the local project's `tools` directory and run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
& "C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\tools\A7S_A7_ShutterProbe6_AutoUpload.ps1"
```

It uses the same hash-verified local A7/A7S images and existing Python virtual environment, writes JSON/Markdown/SUMMARY reports locally, then clones the dedicated branch and pushes only the generated report folder. The upload check compares the remote branch head to the local report commit even when the `git push` process returns a late non-zero status; it will report success only when the remote head exactly matches. `-NoUpload` is available for a local-only run.

**Probe 6 limitations:** function-entry recovery and backward register slicing are heuristic. The report retains alternative prologue candidates and explicitly labels the source chain as unresolved when no reliable local definition exists. No firmware is modified or published.

**Environment note:** Probe 5's uploaded report identifies Capstone `5.0.7`, while the earlier setup step had been recorded as `5.0.9`. Probe 6 records the exact Python executable, Python version, and Capstone version so this environment discrepancy can be reconciled; both Probe 5 handler stores decoded successfully.


## Probe 6 diagnostic runner update (2026-12-30)

The initial Probe 6 attempt terminated during the Python analysis before creating its report. The console excerpt available from that run ended at `Traceback (most recent call last):`, so the underlying Python exception is not yet identified. A diagnostic revision of the runner now disables PowerShell 7 native-stderr promotion while collecting child-process output and writes the complete Python exception to `PROBE6_ERROR.txt` in the timestamped report directory. It prints that file on failure. The firmware remains read-only. This is a diagnostics improvement, not evidence that the underlying analysis error has been fixed; the next run is needed to capture the specific exception before changing the analysis logic.


## Probe 6 summary-format correction (2026-12-30)

The full traceback from the diagnostic run identified a report-formatting defect, not a firmware-analysis failure. Probe 6 stores `field_offset` as a preformatted hexadecimal string (for example, `0x00000220`), but `build_summary()` attempted to apply Python's integer-only `:x` format code to that string. The correction prints the existing hex string directly. The embedded Python source compiles, and a synthetic regression test exercises `build_summary()` for both A7 (`0x00000220`) and A7S (`0x00000250`) successfully. This validation does not replace a full local run against the firmware images; rerun the corrected runner to generate and automatically publish the actual Probe 6 report.


## Probe 6 results — two A7 object-flow leads, neither yet tied to the setter block (2026-12-30)

Probe 6 was uploaded in commit `9a07cde71d613f8f2ffc84905cd77952279d686c` under `reports/A7S_A7_ShutterProbe6_20261230_102046/`. It records Python 3.15.2 and Capstone 5.0.7 in the actual run environment.

### A7 candidate at 0x43834744

The byte load is inside a clearly recovered function beginning at `0x43834728`. The base is loaded from a stack argument (`r4 = [sp,#0x20]`) and copied into `r2). The code compares `[r2 + 0x220]` against a byte at `[r0 + 0x634]`, then increments `r2` by `0x18` and repeats the comparison for five records. A match selects corresponding data from a record and copies fields into another structure.

This is not yet a confirmed read of the Silent Shutter setting. It does, however, create a precise caller-side question: what pointer is supplied in the stack argument at `[sp,#0x20]`? If that argument is the setter-derived state block `0x43E2CA2C), the first record's byte at `+0x220` would be exactly the field written by LIRO. If it is some unrelated five-entry table, this is a displacement collision. Caller and stack-argument provenance is therefore the priority for Probe 7.

### A7 candidate at 0x437AB48A

The instruction `LDRB.W r3,[r4,#0x220]` is immediately followed by `STRB.W r3,[fp,#0x1B8]`. The wider window shows extensive field-by-field and blockwise copying between structures, including loops over 0x18-byte records. The candidate could therefore be part of a structure-copy/translation path, but the report could not recover the containing function entry or identify the origins of `r4` and `fp`.

The read is a real decoded load and its value is propagated to another object. It is not yet proof that the source object is the LIRO state block or that the destination field is consumed by capture selection.

### Other A7 candidate at 0x435F5DF8

This lies in a repeated diagnostic/serialization-like sequence that reads alternating fields at offsets `0x1FC` through at least `0x23C` and passes each value to the same helper `0x435ADDE0`. The `+0x220` hit is one element in that adjacent-field sequence and should not currently be treated as evidence of a shutter-mode branch.

### Updated conclusion

Probe 6 has identified one potentially high-value caller argument to resolve and one possible structure-copy propagation path. No A7 consumer is confirmed yet. Probe 7 should recover callers, inspect the stack argument feeding `0x43834728`, widen function-entry search around `0x437AB48A`, and trace both source and destination object pointers. The A7S donor chain remains a comparison only.


## Probe 7 — caller and stack-argument provenance (prepared 2026-12-30)

Probe 7 targets the next decisive link identified by Probe 6:

1. Find direct Thumb `BL` references and raw pointer occurrences for the A7 function at `0x43834728`.
2. For each direct caller, recover plausible caller prologues and track SP adjustments through the call.
3. The callee pushes six registers (24 bytes) and reads its array pointer from `[sp,#0x20]`; under the normal call-frame layout this maps to caller call-SP+8. Probe 7 therefore searches for the caller's store to that exact stack slot and records the source register's local definition chain.
4. Search 64 KiB backward from the A7 structure-copy candidate at `0x437AB48A` for possible function entries, then check direct callers and trace `r4` (source) and `fp` (destination) where possible.
5. Retain the adjacent-field sequence at `0x435F5DF8` and the A7S donor caller window as controls.

The automatic runner is `A7S_A7_ShutterProbe7_AutoUpload.ps1`. Save it in the local project's `tools` directory and run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
& "C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\tools\A7S_A7_ShutterProbe7_AutoUpload.ps1"
```

It validates both firmware hashes, writes JSON/Markdown/SUMMARY locally, then commits and pushes only the report directory. After a push it retries `git ls-remote` and, when authenticated GitHub CLI is available, falls back to the GitHub REST ref endpoint to independently verify the branch head. The optional `-NoUpload` switch skips publication. The runner is read-only with respect to the firmware.

**Interpretation constraint:** a direct call or pointer reference does not prove that the argument is the LIRO state block. The strongest result would be a caller-side argument value resolving to `0x43E2CA2C` (or a traceable pointer to it). Otherwise the `+0x220` field remains an offset collision or an unrelated structure field. The `0x437AB48A` copy remains unclassified until its source object is resolved.


**Probe 7 runner integrity:** the supplied `A7S_A7_ShutterProbe7_AutoUpload.ps1` has SHA-256 `5e2e3bda70469590e0bbf7bc37748d7b27114f084d31f35e8805258895bd1a58`. Its embedded Python passes syntax compilation in the preparation environment. A full local run against the user's firmware is still required to produce the evidence report.


## Probe 7 result — five lookup callers forward their incoming r3 argument (2026-12-30)

Probe 7 was uploaded in commit `92db54753d2e84bcbefb9568df5a150f590ec2eb` under `reports/A7S_A7_ShutterProbe7_20261230_102754/`.

The five direct `BL` callers of A7 function `0x43834728` were recovered at call sites `0x437BBB98`, `0x437BBE3C`, `0x437BC1A4`, `0x4384642A`, and `0x43846DB0`. The callee reads its seventh AAPCS argument from `[sp,#0x20]` after a 24-byte PUSH, corresponding to caller call-SP+8. For each caller, the final write to that stack slot forwards the caller function's incoming `r3` value (via `r5` or `r6`); the caller functions do not construct the pointer locally at those call sites.

This is a new interprocedural lead but does **not** identify the value of the original `r3` parameter. None of the five callers proves that the pointer is the setter-derived A7 state block `0x43E2CA2C`. Probe 8 therefore follows the incoming argument farther up the direct-call graph.

## Probe 8 — recursive upstream argument provenance (prepared 2026-12-30)

Probe 8 starts at the five caller functions recovered in Probe 7 (`0x437BB984`, `0x437BBC78`, `0x437BC0C8`, `0x43846310`, `0x43846B80`) and traces their incoming `r3` argument through direct Thumb `BL`/`BLX` callers. At each call site it records the origin of the forwarded argument, alternative PUSH-based function-entry candidates, surrounding instruction context, and any PC-relative literal that exactly matches the A7 setter-derived state block or field. If the value came from another incoming argument register, the trace continues one more caller level, with explicit depth and per-node limits.

The automatic runner is `A7S_A7_ShutterProbe8_AutoUpload.ps1`. Save it in the local project's `tools` directory and run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
& "C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\tools\A7S_A7_ShutterProbe8_AutoUpload.ps1"
```

The runner verifies the same exact A7/A7S firmware identities, writes JSON/Markdown/SUMMARY locally, and automatically commits/pushes only the report directory to this research branch. It supports `-NoUpload` for a local-only run. It does not modify or upload firmware binaries.

**Interpretation constraints:** this probe follows direct call edges and uses heuristic PUSH-based function-entry recovery and local linear register tracing. It may miss virtual dispatch, callbacks, tail calls, computed pointers, or nonstandard function prologues. An incoming argument that remains unresolved is not evidence that the object equals the LIRO state block. Even a confirmed state pointer would only establish a setting consumer; the imager-mode, capture-policy and curtain-actuation path would still need separate proof.

**Runner integrity:** embedded Python syntax compilation and synthetic summary/Markdown/upstream-traversal tests pass. PowerShell execution and the full local firmware run remain to be tested on the user's Windows environment. SHA-256: `dd25827826dd6a645edf4ec92f62c019162d281c049996eb179a07bd9475013b`. The traversal is capped at six direct callers per node and 50 total edges; caller prologue recovery searches back 0x3000 bytes per call to keep the recursive scan bounded.

## Probe 8 result — direct-call upstream trace stops at indirect-reference candidates (2026-12-30)

Probe 8 was uploaded under commit `5b0f0efc1017991b05be26d0f4fb28ef5f3f531f` in `reports/A7S_A7_ShutterProbe8_20261230_105203/`. The remote branch head was independently checked and equals that commit, despite the PowerShell runner printing a late `FAILED: To ...` line.

The A7 trace found **zero direct Thumb BL/BLX callers** to each of the five wrapper functions identified in Probe 7:
`0x437BB984`, `0x437BBC78`, `0x437BC0C8`, `0x43846310`, and `0x43846B80`. Consequently, Probe 8 generated no upstream argument-flow edges. This means the direct-call-only strategy could not find their callers; it does not demonstrate that the functions are unreachable or unused.

The image contains four raw Thumb function-pointer words targeting four of the five wrapper entries:

| Wrapper target | Pointer word location (image VA) | File offset | Raw word |
|---|---:|---:|---:|
| `0x437BB984` | `0x43F73378` | `0x00A32378` | `0x437BB985` |
| `0x437BBC78` | `0x43F733A8` | `0x00A323A8` | `0x437BBC79` |
| `0x437BC0C8` | `0x43F73440` | `0x00A32440` | `0x437BC0C9` |
| `0x43846B80` | `0x43F88C6C` | `0x00A47C6C` | `0x43846B81` |

No raw pointer word for `0x43846310` was found. These data locations are **indirect-dispatch/registration candidates**, not proven vtables or active callback entries. The surrounding table layout, references to its base, and the code that loads and invokes these pointers have not yet been resolved.

Probe 8 also found zero raw references to the A7 state-block base `0x43E2CA2C` or field address `0x43E2CC4C`. This does not exclude computed pointers, copied structures, or access through an indirect object reference.

### Updated interpretation

The five wrapper functions receive their lookup-array pointer through their incoming `r3` parameter, as established by Probe 7, but Probe 8 cannot identify who supplies that parameter because it sees no direct call sites to the wrappers. The four Thumb-tagged data references suggest that at least some wrapper entries may be registered in a function-pointer table or invoked through virtual/callback dispatch. That possibility is the next concrete lead; it remains a hypothesis until the table and invoking code are traced.

### Probe 9 — resolve indirect wrapper dispatch

Probe 9 should:

1. Dump aligned 32-bit words around each of the four pointer locations above (and the missing fifth wrapper's nearby data references), classifying values that point into executable image ranges.
2. Identify whether the locations belong to contiguous function-pointer tables, separate vtables, callback registries, or unrelated data. Preserve raw bytes and file offsets.
3. Search for references to the candidate table bases/slots, including PC-relative literal loads and code that obtains an object vptr or callback-table pointer.
4. Locate indirect `BLX Rm` dispatch sites that can consume those table entries. For each candidate, recover the containing function, the slot/index calculation, and the live argument setup for `r0-r3`; especially determine the source of wrapper `r3`.
5. Investigate the unreferenced wrapper `0x43846310` separately and test whether its address is constructed or referenced through a different representation.
6. Revisit the `0x437AB48A` structure-copy lead only if the resulting pointer/object context can identify its source or destination structures.

**Probe 9 exit criterion:** either identify a plausible indirect invocation path and trace its incoming `r3` value to a concrete object, or document why the observed function-pointer words cannot be connected to an invocation site. Do not classify a wrapper as an active Silent Shutter consumer unless the incoming object is tied to the setter-derived A7 state field and its value is shown to affect capture selection.

The Probe 8 JSON and Markdown remain the controlling raw evidence; this interpretation is deliberately narrower than a claim that the setting is unused.

## Probe 9 runner — indirect-dispatch and pointer-table mapping (prepared 2026-12-30)

The self-contained Windows runner is `A7S_A7_ShutterProbe9_AutoUpload.ps1`. It validates the same exact A7 and A7S firmware identities, writes the embedded helper `A7S_A7_ShutterProbe9.py` into the local `tools` directory, and stores its JSON/Markdown/SUMMARY output in a timestamped report directory. Unless `-NoUpload` is used, it commits and pushes only that report folder to the dedicated research branch, then checks the remote branch head against the local commit.

The probe examines aligned data words around the four wrapper pointer locations from Probe 8, groups adjacent image-pointer candidates, searches for 16-bit LDR-literal/ADR and selected 32-bit LDR-literal references to candidate slots/bases, and reports indirect `BLX Rm` instructions within recovered code-reference windows. It also includes short code windows for the five wrapper entries. Candidate function-pointer tables and invocation paths remain hypotheses until object identity, table layout, and callsite data flow are established.

**Runner integrity:** SHA-256 `c7857dbd248bff6528873b54e537d1dc0780523c5f70450d0e9c2eedd2724a75`. Embedded Python syntax compilation, report-summary/Markdown builders, and synthetic pointer-window/contiguous-cluster tests pass. PowerShell parser execution and Capstone-dependent analysis against the user's local firmware have not yet been run in the preparation environment. The runner does not modify, repack, upload, or flash either firmware image.

## Probe 9 result — pointer neighbourhoods found, but current xref decoder did not resolve their callers (2026-12-30)

Probe 9's report was uploaded in commit `875c8d729203f73c7c17deeb43f91fd5a57fb876` under `reports/A7S_A7_ShutterProbe9_20261230_110111/`. The GitHub branch ref was independently checked and equals the commit emitted by the runner, despite the runner's final `FAILED: To ...` line.

The A7 image again contains the four Thumb-tagged wrapper pointers:
- `0x43F73378` → `0x437BB984`
- `0x43F733A8` → `0x437BBC78`
- `0x43F73440` → `0x437BC0C8`
- `0x43F88C6C` → `0x43846B80`

The pointer windows show additional structured-looking data neighbourhoods: 17 consecutive image-pointer words at `0x43F73328..0x43F7336C`; a five-word Thumb-tagged cluster at `0x43F733B8..0x43F733CC`; and a seven-word mixed cluster at `0x43F88CA4..0x43F88CC0`. These are **candidate records/tables only**. Some values point to data addresses rather than code, so contiguous image pointers must not be automatically classified as a vtable.

Probe 9 found zero raw references to the candidate slot/base addresses and zero LDR-literal/ADR xrefs using its supported instruction forms. As a result, it recovered zero code-xref contexts and zero indirect BLX-register candidates *within those recovered xref contexts*. This is not a full indirect-call search: the xref decoder recognizes only selected PC-relative forms and does not model MOVW/MOVT pairs, GOT-relative dataflow, object-relative loads, or arbitrary computed addresses.

The wrapper instruction windows provide a more useful direction. All five show PC-relative literal/GOT-style patterns followed by object-relative loads, for example:
- `0x437BB984`: `LDR literal`, `ADD r0, PC`, later `LDR r3, [r0, r3]`
- `0x437BBC78`: `LDR literal` pair, `ADD r8, PC`, then `LDR r3, [r8, r3]`
- `0x437BC0C8`: `LDR literal`, `ADD r0, PC`, then `LDR r3, [r0, r3]`
- `0x43846310`: `LDR literal`, `ADD ip, PC`, then `LDR r3, [ip, r3]`
- `0x43846B80`: two literal/PC-base sequences followed by object-relative loads.

These sequences may resolve to global table pointers or object fields once the literal values, PC bases, and saved stack values are tracked together. The report's disassembly does not yet establish what the loaded objects represent.

### Probe 10 — resolve wrapper-local PC/GOT and stack dataflow

Probe 10 performs a bounded local constant-propagation pass inside each wrapper. It resolves PC-relative literal loads, `ADD Rd, PC` bases, register-offset memory loads when base/index values are known, and values spilled/reloaded through SP-relative stack slots. It also inspects Thumb-tagged targets found in the pointer windows and emits short disassembly windows for them.

**Probe 10 exit criterion:** determine whether the wrapper-local computations resolve to one of the observed table slots, a containing global/object address, or a further pointer whose contents include a wrapper or adjacent method target. This remains a local linear trace: branch paths, arbitrary aliases, and interprocedural state are not proven. The Thumb-tagged addresses may still be inactive metadata or unrelated callbacks; do not label them as active dispatch without invocation evidence.

Probe 9 raw evidence: [JSON](../../reports/A7S_A7_ShutterProbe9_20261230_110111/A7S_A7_shutter_probe9.json), [Markdown](../../reports/A7S_A7_ShutterProbe9_20261230_110111/A7S_A7_shutter_probe9.md).

## Probe 10 runner — wrapper-local memory-flow (prepared 2026-12-30)

The self-contained Windows runner is `A7S_A7_ShutterProbe10_AutoUpload.ps1`. Save it under the local project's `tools` directory and run:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
& "C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\tools\A7S_A7_ShutterProbe10_AutoUpload.ps1"
```

It validates the exact A7/A7S image sizes and SHA-256 values; writes JSON, Markdown, and SUMMARY reports locally; and uploads only the timestamped report folder to this branch. `-NoUpload` runs the analysis without publishing. Its remote verification checks Git and falls back to the public GitHub REST ref endpoint even when GitHub CLI is not installed.

**Runner integrity:** SHA-256 `2a952b4255b176b7a547fe42b864eaa18eea2ea7678c0e09d4c90cae6ca5530f`. Embedded Python syntax compilation and synthetic summary/Markdown report-builder tests pass. PowerShell parser execution and Capstone-dependent analysis against the user's local firmware have not been run in the preparation environment. The runner is read-only with respect to both firmware files; neither image is modified, repacked, uploaded, or flashed.

## Probe 10 v1 — runner completed, but local dataflow results are invalid (2026-12-30)

Probe 10 v1 was uploaded under commit `9695562d6ba134a7fce2b03280608decd46a892b` in `reports/A7S_A7_ShutterProbe10_20261230_111012/`. The remote branch ref was independently verified against that exact commit.

**Do not use the v1 wrapper-local flow counts or its zero-resolved-read conclusion.** Review of the uploaded JSON and embedded helper found three independent analysis defects:

1. PC was returned as unresolved by the generic operand reader. The `ADD Rd, PC` path checked for a known source value before its special PC handling, so the valid PC source never reached that handling. This explains why all five wrappers reported `PC-adds=0` even though the disassembly contains these operations. Since the literal offset was never rebased against PC, subsequent register-offset loads could not be calculated.
2. SP offsets were converted to unsigned 32-bit values after subtraction. For example, an entry-relative `SP=-0x70` became `0xFFFFFF90`, and adding a stack displacement `0x7C` produced the nonsensical `0x10000000C` reported by the script. The resulting stack-slot labels and values are unusable.
3. Three-operand SUB was evaluated as addition. This independently corrupts any tracked register or SP value that passes through that instruction form.

These are defects in the analysis helper, not evidence of a firmware failure. The original run's exact firmware hash checks, raw pointer references, and raw data-window dumps remain useful as independent observations. The invalid dataflow output must not be used to claim that the wrappers have no resolved object reads or indirect calls.

### PC-relative constants re-derived from the uploaded instructions

The wrapper disassembly and literal values in Probe 10 v1 allow an independent check of the first PC-relative ADD at each entry. Arm's Thumb PC-relative rules distinguish PC (`instruction address + 4`) from `Align(PC,4)`; the supported ADD source form uses the word-aligned value (Armv7-M Architecture Reference Manual, A4.2.2 and A7.7.4).

| Wrapper | ADD instruction | Literal value loaded into destination | `Align(PC,4)` | Computed destination |
|---|---:|---:|---:|---:|
| `0x437BB984` | `0x437BB99A` | `0x007DF122` | `0x437BB99C` | `0x43F9AABE` |
| `0x437BBC78` | `0x437BBC88` | `0x007DEE34` | `0x437BBC8C` | `0x43F9AAC0` |
| `0x437BC0C8` | `0x437BC0DE` | `0x007DE9DE` | `0x437BC0E0` | `0x43F9AABE` |
| `0x43846310` | `0x4384632A` | `0x00754792` | `0x4384632C` | `0x43F9AABE` |
| `0x43846B80` | `0x43846B8E` | `0x00753F2E` | `0x43846B90` | `0x43F9AABE` |

This establishes the arithmetic result encoded by the instructions, not the semantic identity of the resulting global/object region. Four wrappers converge on candidate base `0x43F9AABE`; the second resolves to `0x43F9AAC0`. The corrected run must inspect the subsequent indexed memory reads to determine what these bases address and whether those reads produce function pointers or object pointers.

## Probe 10 Fixed — corrected dataflow runner (prepared 2026-12-30)

The corrected runner is `A7S_A7_ShutterProbe10_Fixed_AutoUpload.ps1`. It retains the hash checks, wrapper targets, data-window inspection, and report-only Git upload, but fixes the PC operand evaluation, signed entry-relative SP tracking, and ADD/SUB arithmetic.

The embedded helper now includes self-tests that execute the actual `resolve_wrapper_flow()` function against a synthetic Thumb sequence. The test verifies: (a) a PC-relative literal followed by `ADD Rd,PC`, (b) a register-indexed global memory read, (c) a signed local stack spill and reload, (d) classification of an incoming stack argument, and (e) tracking of the reloaded function pointer through `BLX Rm`. Additional arithmetic checks cover both two- and three-operand SUB forms.

Run it from the project:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
& "C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\tools\A7S_A7_ShutterProbe10_Fixed_AutoUpload.ps1"
```

The corrected helper prints a self-test PASS line before reading the firmware. It writes JSON/Markdown/SUMMARY to a new `A7S_A7_ShutterProbe10_Fixed_<timestamp>` directory and uploads only that report directory to this branch. It does not modify or upload firmware.

**Runner integrity:** PowerShell runner SHA-256 `6aa8dfd27bb13ff666570a43af31ddb8057f79b4b707b80c6bc2f8a96b8c9c85`; embedded Python helper SHA-256 `a631ba86ae011abca5905beb6f6a01a48d9eba1e85760bed1b76a179edd1172c`. Python syntax compilation and the arithmetic plus synthetic end-to-end tracer self-tests pass in the preparation environment. A PowerShell parser is not available here, and the Capstone scan against the user's local firmware still requires the user's Windows run.

**Interpretation constraint:** this remains a single linear local trace, not path-sensitive symbolic execution or complete object alias analysis. Even corrected pointer and memory reads are leads until their code paths, object identities, and relation to the A7 Silent Shutter setter field are established.


## Probe 10 Fixed — wrapper-local PC-relative and object-flow trace (2026-12-30)

The corrected Probe 10 helper was run against both hash-verified images. The A7 image identity matches the established SHA-256 and size. The report is published under [Probe 10 Fixed](../reports/A7S_A7_ShutterProbe10_Fixed_20261230_111901/A7S_A7_shutter_probe10_fixed.md) and its [JSON data](../reports/A7S_A7_ShutterProbe10_Fixed_20261230_111901/A7S_A7_shutter_probe10_fixed.json).

### A7 wrapper-local findings

- Four of the five investigated wrappers (`0x437BB984`, `0x437BC0C8`, `0x43846310`, and `0x43846B80`) independently materialize the same PC-relative base, `0x43F9AABE`, using different literal values and PC locations. Each subsequently performs a register-indexed read at base `+0x400`, effective address `0x43F9AEBE`. The stored word is `0xC21443F1`; this value is outside the static firmware image and cannot be treated as a resolved ROM object or as a confirmed pointer.
- Wrapper `0x437BBC78` instead materializes `0x43F9AAC0`. Its indexed reads resolve static image words at `0x43FA0654` (`0x43EEEFB8`), `0x43FA11AC` (`0x43DB6BA8`), and `0x43F9AEC0` (`0x43EEC214`). It then reads fields at offsets including `+0xDC`, `+0xDE`, `+0x40`, `+0x41`, and `+0xCA`. The static snapshot values reported for those fields are zero. The semantic identity of these objects is not established.
- The fifth wrapper, `0x43846B80`, also indexes the `0x43F9AABE` base at additional offsets `0xA3C` and `0x15F0`; the resulting words `0x36F843B1` and `0x355843F4` are outside the firmware image and remain unresolved.
- The corrected single-pass tracer reports no register-indirect `BLX` calls inside any of the five wrapper windows.
- No direct memory access or loaded value in these wrapper windows resolves to the A7 setter-derived state block `0x43E2CA2C` or field `0x43E2CC4C`.

### A7S control trace

The A7S comparison function `0x43813D90` materializes `0x44024540`; an indexed read at `0x4402B1D4` returns `0x43EA2C94`, followed by reads from that object at offsets `+0x20`, `+0x21`, `+0x22`, and `+0x24`. This demonstrates that the corrected tracer can follow a PC-relative base through a register-indexed load and subsequent object-relative reads in the comparison image. It does **not** show the A7S Silent Shutter setter field at `+0x250`, and should not be mistaken for the published A7S capture-state consumer.

### Interpretation and next step

Probe 10 Fixed improves the address provenance for these wrappers, but still does not identify their incoming `r3` object, their owning class/table, or a downstream Silent Shutter consumer. The common A7 base `0x43F9AABE` and adjacent `0x43F9AAC0` base are now concrete analysis anchors. Probe 11 should map references and data structures around these computed bases, inspect MOVW/MOVT and other address-construction sequences across the A7 image, and search the broader caller context for indirect dispatch. Avoid interpreting `0xC21443F1`, `0x36F843B1`, or `0x355843F4` as pointers until their address-space semantics are established.

The runner still prints a `FAILED: To ...` line after `git push`, but GitHub confirms the exact report commit is present on the research branch. The analysis and upload therefore succeeded; the remaining issue is the runner's push-status reporting, whose root cause has not yet been established. No analysis rerun is needed to address that message.

No firmware was modified, repacked, or flashed.


## Probe 11 runner prepared (2026-12-30)

The self-contained Windows runner `A7S_A7_ShutterProbe11_AutoUpload.ps1` is prepared for the local extracted A7/A7S images. SHA-256: `c993588372aa4f8db10279c36acecdf2fcec8fdbfe09b30f4dd6e1dda68c8e48`. It embeds `A7S_A7_ShutterProbe11.py`, verifies both images by exact size and SHA-256, then performs an A7 full-image scan for raw 32-bit references, Thumb 16-bit LDR-literal and ADR xrefs, positive Thumb-2 LDR-literal xrefs, and MOVW/MOVT immediate-pair candidates. It also emits focused byte/word windows around `0x43F9AA80..0x43F9AF80` and the selected object addresses.

The auto-upload path now launches native Git processes through `Start-Process` with separate stdout/stderr capture, checks the process exit code, and independently verifies `refs/heads/research/a7-ilce7-silent-shutter` with `git ls-remote`. If the branch advances concurrently, it checks whether the report commit is an ancestor of the new remote head. This avoids treating native stderr text such as Git's `To https://...` push line as a PowerShell terminating error. The exact cause of the earlier runner's false error was not proven; the new process-handling path is designed to avoid that failure mode.

Validation completed here: Python syntax compilation; synthetic LDR-literal16, ADR16, and LDR.W-literal32 target calculations; synthetic MOVW/MOVT immediate reconstruction and pair matching; and a full-size synthetic-image report-generation smoke test. A PowerShell parser/runtime and the actual proprietary local firmware images are not available in this environment, so the Windows execution and real-image findings remain unverified until the user runs the script.


## Probe 11 — an initializer candidate writes the computed base; adjacent pointer-rich structure found (2026-12-30)

Probe 11 is published in [JSON](../reports/A7S_A7_ShutterProbe11_20261230_114151/A7S_A7_shutter_probe11.json) and [Markdown](../reports/A7S_A7_ShutterProbe11_20261230_114151/A7S_A7_shutter_probe11.md). Both A7 and A7S firmware identities passed exact size and SHA-256 checks.

### New A7 observations

- The A7 raw scan finds the exact word `0x43F9AAC0` once, stored at VA `0x43F9F060`. This is a data-slot occurrence, not yet a code xref to the slot.
- The halfword-wide MOVW/MOVT scan retains one same-register candidate pair constructing `0x43F9AABE` in `lr`: `MOVW lr,#0xAABE` at `0x439F1400`, followed by `MOVT lr,#0x43F9` at `0x439F1408`.
- In the same decoded window, `0x439F1410` sets `r8=1`, and `0x439F1418` executes `STRB.W r8,[lr]`. If the window is executable code as its surrounding instructions and branch target suggest, this writes byte value 1 to `0x43F9AABE`. The block is reached by the decoded `CBZ r6` at `0x439F13F0` branching to `0x439F13FE`. A formal function boundary/caller proof is still outstanding.
- Data beginning at `0x43F9AAC0` contains a leading 8-byte header-like region followed by in-image address words starting at `0x43F9AAC8`. Many entries have the Thumb bit set; the sequence is pointer-rich and a plausible dispatch/registration structure, but it is not proven to be a vtable or active function table.
- The unaligned word read at `0x43F9AEBE` is `0xC21443F1`; the adjacent aligned word at `0x43F9AEC0` is `0x43EEC214`. This two-byte overlap matters: do not treat the first value as a valid firmware function/data pointer merely because it appears pointer-like.
- The three statically resolved object-like values `0x43EEEFB8`, `0x43DB6BA8`, and `0x43EEC214` point into image regions that are zero-filled in the examined file snapshot. They may describe RAM-backed objects or reserved regions; their runtime state is unavailable from this static image alone.
- Probe 11 found no raw occurrences of the setter-derived A7 state block `0x43E2CA2C` or field `0x43E2CC4C`.

### Interpretation and Probe 12

The strongest new lead is the apparent initializer store to `0x43F9AABE` plus the nearby pointer-rich structure and its sole raw base-pointer slot at `0x43F9F060`. Probe 12 should validate the `0x439F13FE` code path and its containing function, identify references to the `0x43F9F060` pointer slot, recover the full `0x43F9AAC0` table and classify/disassemble its Thumb-tagged entries, and inspect callers/consumers of any confirmed table base. It must keep the Silent Shutter setter state block/field as explicit search targets. No table name, class identity, or Silent Shutter relationship is assigned yet.

No firmware was modified, repacked, or flashed.


## Probe 12 runner prepared (2026-12-30)

The self-contained Windows runner `A7S_A7_ShutterProbe12_AutoUpload.ps1` is prepared. SHA-256: `5e3ba9205d2b84301952f3636eb41f43cd4ba07edfbbfdbb9d4e2d8331f6f656`. It embeds `A7S_A7_ShutterProbe12.py`, verifies both complete firmware images by exact size and SHA-256, then inspects the `0x439F13C0..0x439F1540` initializer candidate, PUSH/prologue candidates and direct BL references, the pointer slot at `0x43F9F060`, and the structure beginning at `0x43F9AAC0`. Thumb-tagged table entries are decoded as candidate targets only. It also scans for PC-relative and MOVW/MOVT references to the computed structure, pointer slot, initializer globals, and A7 setter state field.

The Git wrapper captures native stdout/stderr separately, checks exit codes, and independently verifies the remote branch head; when a concurrent commit advances the branch, it checks whether the report commit is an ancestor. Validation completed here: Python syntax compilation; tests confirming the exact Probe 11 MOVW/MOVT encodings reconstruct `0x43F9AABE` in `r14`; synthetic same-register pair, LDR-literal address, and PUSH-with-LR candidate tests. A PowerShell parser/runtime and the actual local firmware images are not available here, so only the first Windows run validates the runner end-to-end. No firmware is modified by the probe.


## Probe 12 reachability re-evaluation — the apparent initializer store is on a bypassed path (2026-12-30)

Probe 12's wider decode changes the interpretation of the Probe 11 candidate. At the callable function candidate entry `0x439F13B0`, the prologue is a valid `PUSH.W`, followed by `MOVW r5,#0` at `0x439F13B6` and `MOVT r5,#0` at `0x439F13BC`. The function then executes `CMP r5,#0` at `0x439F13C2` and `BEQ.W 0x439F1620` at `0x439F13C4`. With `r5` constant zero, the equality branch is taken when execution enters at `0x439F13B0`; it bypasses the fallthrough body beginning at `0x439F13C8`, including the candidate byte store `STRB r8,[lr]` at `0x439F1418`.

The entry is called directly at `0x439B2CAC` and `0x439DC068`, so the function candidate is not merely an isolated address. However, that does not make the skipped store active. An alternate direct branch, callback, computed entry, or indirect call into the function interior could change the analysis; those possibilities are the subject of Probe 13. Until such an entry is demonstrated, the write to `0x43F9AABE` must be classified as **unreachable from the normal function entry**, not as a confirmed initializer write.

Probe 12 also confirms 15 Thumb-tagged pointer candidates in the structure beginning at `0x43F9AAC0`. Their disassembled starts are mixed: several resemble function entries, while others look like interior/data decodes. The structure is not established as a vtable. Its pointer slot at `0x43F9F060` contains `0x43F9AAC0`, but the only LDR-literal xref candidate (`0x43F9EF30`) lies in a region whose code ownership has not been validated; treat it as a possible data-pattern false positive. There are still no raw references to the A7 setter-derived state block `0x43E2CA2C` or field `0x43E2CC4C`.

The Probe 11 observation that the bytes at `0x439F1418` encode a store remains correct. The earlier implication that this is an executed initialization action is superseded by this control-flow qualification.

### Probe 13 runner

The self-contained Windows runner `A7S_A7_ShutterProbe13_AutoUpload.ps1` is prepared; SHA-256 `ae2fd665086b4b110405058806cc364dc699ab78fdf9f6a0562fffabcea49203`. It verifies both complete firmware images, sweeps direct Thumb branch/call targets into the candidate body range (including CBZ/CBNZ and common Thumb-2 branch forms), searches raw Thumb pointer values to the interior, inspects register-indirect BLX candidates in the function and table-target windows, and rechecks the structure and pointer-slot context. It auto-uploads only the timestamped report folder and verifies the remote branch head independently.

Validation completed here: Python syntax compilation; synthetic MOVW/MOVT, B16, conditional B16, CBZ, conditional B.W, BL and BLX-pattern tests; and a synthetic full-image report-generation smoke test. A PowerShell parser/runtime and the actual local firmware images are not available in this environment, so first-run Windows validation remains required. No firmware is modified, repacked, or flashed.


# Probe 13 reachability correction

**Supersedes the reachability conclusion in Probe 12 / Probe 13.** The earlier analysis correctly noticed that the unconditional-at-runtime branch at `0x439F13C4` skips the linear fall-through at `0x439F13C8`, but it failed to follow the branch destination's return edge into the skipped region.

## Correct path through the function

The Probe 13 disassembly shows this path:

1. At entry `0x439F13B0`, `MOVW r5,#0` and `MOVT r5,#0` set `r5=0`. The `BEQ.W` at `0x439F13C4` therefore reaches `0x439F1620`.
2. At `0x439F1620..0x439F162C`, the code forms `r4=0x43EDE784`, loads the prior value into `r6`, increments it, and stores the incremented value.
3. The unconditional branch at `0x439F162E` targets `0x439F13F0`.
4. The `CBZ r6` at `0x439F13F0` branches to `0x439F13FE` when the prior counter value was zero. That path executes the `MOVW/MOVT lr` pair which constructs `0x43F9AABE`, followed by `MOV r8,#1` and `STRB r8,[lr]` at `0x439F1418`.
5. After the initialization block, `CBZ r5` at `0x439F1602` is taken because `r5=0`; it reaches `0x439F1630`, increments the same counter again, and branches to the function epilogue at `0x439F13F2`.

Therefore the store at `0x439F1418` is **conditionally reachable from the normal function entry** when the previous value at `0x43EDE784` is zero. The path is internal to the function; an external alternate entry is not required. The initial counter value and its runtime initialization are not yet established, so this is a demonstrated static conditional path, not proof that the camera executes it in a particular boot/session.

## Remaining uncertainty

Probe 13 also found a separate halfword-aligned branch-pattern candidate at `0x439F1694` targeting `0x439F1440`. Its source lies outside the bounded function window used by that report. It must be checked against surrounding bytes, valid code boundaries, and reachable predecessors before being treated as an actual external edge.

The store target `0x43F9AABE` is still only a candidate initialization flag. Its proximity to the pointer-rich structure at `0x43F9AAC0` does not identify that structure's purpose. No access to A7 Silent Shutter setter block `0x43E2CA2C` or field `0x43E2CC4C` was found, and no link from this initialization routine to the capture pipeline is established.

Probe 13 report: [JSON](A7S_A7_ShutterProbe13_20261230_123004/A7S_A7_shutter_probe13.json) · [Markdown](A7S_A7_ShutterProbe13_20261230_123004/A7S_A7_shutter_probe13.md).


## Probe 14 findings — counter storage and false branch-pattern hit (2026-12-30)

Probe 14 confirms the corrected Probe 13 path and adds important context:

- The global address used as the guard/counter, `0x43EDE784`, maps to file offset `0x0099D784`. Its surrounding `0xC0)-byte window in the raw A7 image is zero-filled. This is a static-image observation; the exact loader/section semantics and runtime value at the time of either call are not yet proven.
- MOVW/MOVT pairs construct `0x43EDE784` at `0x439F13C8/0x439F13CE`, `0x439F1620/0x439F1624`, `0x439F16B0/0x439F16B8`, and `0x439F170C/0x439F1710`. The latter two occur around a neighboring routine beginning at `0x439F16A0`; its prologue sets `r3=0` and the `CBZ r3` at `0x439F16AE` skips the linear fall-through block beginning at `0x439F16B0`. These are address-construction observations, not proof of a particular lock, reference-count, or one-time-init implementation.
- The full-image scan hit at `0x439F1694` is a false branch candidate. The four-byte-aligned words at `0x439F1694`, `0x439F1698`, and `0x439F169C` are respectively `0x43EDE6D4`, `0x43EDE620`, and `0x43EDE4DC`, all aligned in-image addresses. Together with the neighboring valid prologue at `0x439F16A0`, the bytes are much more consistent with a literal/data pool immediately before the next routine than with an executable branch at the halfword offset.
- The static byte at `0x43F9AABE` is already `1` in the raw A7 image. The conditionally reachable `STRB 1` at `0x439F1418` therefore writes a value that is already present in the image snapshot. The byte's semantic identity remains unknown; do not describe it as a Silent Shutter flag.
- The helper windows (`0x439F24F0`, `0x439FE298`, `0x439F2694`, `0x439FE38C`, and `0x43B304D8`) show generic object/structure initialization, zeroing, copy, and cleanup-like patterns. Their domain roles have not been established.

The corrected conclusion is that the `0x439F1418` store is conditionally reachable from the normal entry through the counter path, but it is not shown to consume or control the Silent Shutter setting. Probe 14 found no raw references to the A7 setter state block `0x43E2CA2C` or field `0x43E2CC4C`. Continue to separate reachability of a generic initialization path from proof of capture-policy linkage.

Probe 14 report: [JSON](../../reports/A7S_A7_ShutterProbe14_20261230_124650/A7S_A7_shutter_probe14.json) · [Markdown](../../reports/A7S_A7_ShutterProbe14_20261230_124650/A7S_A7_shutter_probe14.md).


## Probe 15 findings — counter increment/decrement and generic object lifecycle (2026-12-30)

Probe 15 confirms the corrected Probe 13/14 control-flow interpretation and clarifies the neighboring routine:

- Main routine `0x439F13B0` constructs counter address `0x43EDE784`, executes an exclusive-load/store retry loop to increment it, and preserves the prior value in `r6`. If that prior value is zero, it enters the initialization block at `0x439F13FE`. This path stores byte value 1 at `0x43F9AABE` and initializes several other global structures through helper calls. Because `r5` is statically zero, the later `CBZ r5` reaches `0x439F1630`, which increments the same counter again.
- Neighboring routine `0x439F16A0` sets `r3=0) with MOVW/MOVT and immediately branches via `CBZ r3` to `0x439F170C`. The normal-entry path there performs a simple load/decrement/store of `0x43EDE784` and branches to the return path. Its adjacent linear fall-through contains an atomic decrement and a cleanup branch when the value equals 2, but the constant-zero branch bypasses that code on normal entry. No runtime invocation of this neighboring routine is established by Probe 15.
- The counter area at file offset `0x0099D784` is zero-filled in the static image. Probe 15 again finds no raw 32-bit references to the counter, flag, setter block, or setter field. These negative raw scans do not exclude computed/relocated references, but they add no evidence of a shutter-related use.
- The byte at `0x43F9AABE` (file offset `0x00A59ABE`) is already 1 in the static image. Its semantic role remains unidentified.
- The main routine's helpers continue to show generic structure initialization, list/state setup, copy, and cleanup-like operations. Their ownership and semantic names are not established.

**Current interpretation:** this cluster is consistent with generic reference-counted or singleton/object-lifecycle infrastructure, but the exact lifecycle semantics are unproven. It is not a Silent Shutter finding. No data-flow link to A7 setter block `0x43E2CA2C` or field `0x43E2CC4C` was found. The next probe therefore returns to the application layer and tests whether the named Silent Shutter sequence/message identifiers in A7 `libObj.so` are linked to active code or dispatch metadata.

Probe 15 report: [JSON](../../reports/A7S_A7_ShutterProbe15_20261230_144121/A7S_A7_shutter_probe15.json) · [Markdown](../../reports/A7S_A7_ShutterProbe15_20261230_144121/A7S_A7_shutter_probe15.md).


## Probe 16 findings — matching A7/A7S application metadata (2026-12-30)

Probe 16 located both previously hash-identified `libObj.so` files and verified their exact identities. Each library contains the same set of 11 named Silent Shutter anchor occurrences and 14 generic `SilentShutter` / `SilentShutterMode` matches. The important result is not merely string presence: the command, parameter, and value identifiers have relocation-backed pointers in each ELF's `.data.rel.ro` section.

- In A7, `MSGID_SET_SILENT_SHUTTER_MODE_CMD` at `0x0115EFC6` is referenced by a relocation-backed slot at file offset `0x0133E520` (section VA `0x01346520`). In A7S, the corresponding identifier at `0x00D1FF87` is referenced at file offset `0x00EA7EBC` (section VA `0x00EAFEBC`).
- A7's parameter-related relocation slots are consecutive at file offsets `0x0133FC18/1C/20` (section VAs `0x01347C18/1C/20`). A7S has the corresponding three-slot group at `0x00EA9620/24/28` (section VAs `0x00EB1620/24/28`). Their targets include the Silent Shutter parameter name and the matching SET/ACT diagnostic substrings. The precise C++/Qt structure type is not yet established.
- The ON/OFF value identifiers are referenced by consecutive relocation slots: A7 file offsets `0x0134102C/30` (section VAs `0x0134902C/30`); A7S file offsets `0x00EAAB48/4C` (section VAs `0x00EB2B48/4C`).
- Both libraries also contain the mangled C++ class-name string `N7CamUser28SequenceSetSilentShutterModeE`, sequence diagnostics, action/method names, and the diagnostic `SetSilentShutterModeForLiro NON SUPPORTED MsgID`. The latter makes the LIRO converter's Silent Shutter support an explicit point to investigate, but its presence alone does not establish that the diagnostic is reached for the setting sequence.
- No matching Silent Shutter ELF symbol names were recovered. The sequence-name string itself had no raw pointer/relocation reference in this pass. These findings do not establish a complete sequence-to-message-to-capture-policy chain.

**Probe 16 code-reference result is withdrawn as inconclusive.** Its Capstone sweep did not enable skip-data decoding, so disassembly stopped at the first undecodable unit in each mode. The reported counts were only 212 Thumb / 2 ARM instructions in A7's 13,651,056-byte `.text` section and 208 Thumb / 2 ARM instructions in A7S's 10,415,184-byte `.text` section. Consequently, the reported zero executable cross-references cannot be treated as a full-section negative result. Probe 17 repeats this scan with skip-data enabled and targets the diagnostic/method strings plus the relocation-backed pointer slots.

**Current interpretation:** A7 has a substantially matching application-layer Silent Shutter metadata footprint to A7S, including command ID, parameter ID, ON/OFF values, and sequence-class strings. This strengthens the case that an application command path exists in A7. Whether its LIRO message conversion is rejected, whether that diagnostic is a dead/alternate error path, and whether a successful command reaches capture policy remain open. No firmware or library has been modified.

Probe 16 report: [JSON](../../reports/A7S_A7_ShutterProbe16_20261230_150009/A7S_A7_shutter_probe16.json) · [Markdown](../../reports/A7S_A7_ShutterProbe16_20261230_150009/A7S_A7_shutter_probe16.md).


## Probe 17 findings — complete direct-reference sweep and C++ sequence RTTI (2026-12-30)

Probe 17 repeats the executable-section search with Capstone skip-data enabled. The scan now traverses the large `.text` sections instead of stopping at the first undecodable unit. It reports 5,272,884 Thumb / 2,486,890 ARM valid instructions for A7 `.text`, and 3,965,944 Thumb / 1,866,852 ARM valid instructions for A7S `.text`; the two modes are independent candidate-generating passes and must not be added as unique instructions. There were **zero** exact LDR-literal, ADR, or MOVW/MOVT candidates to the scanned Silent Shutter string anchors and relocation-backed pointer-slot targets in either library. This is now a valid negative result for those specific instruction forms across the reported section sweep, not proof that there are no indirect or computed references.

The data-table neighborhoods strengthen the application-metadata finding:
- The command-ID slot is embedded in an ordered command/complete-message pointer list. A7 slot VA `0x01346520` points to `MSGID_SET_SILENT_SHUTTER_MODE_CMD`, immediately followed by `MSGID_SET_SILENT_SHUTTER_MODE_CMP`; A7S has the corresponding pair at `0x00EAFEBC/0x00EAFEC0`.
- The parameter metadata is represented by a three-pointer group: parameter name, SET diagnostic/name, and ACT diagnostic/name. A7 slot VAs are `0x01347C18/1C/20`; A7S slots are `0x00EB1620/24/28`.
- The OFF and ON value identifiers occupy adjacent relocation-backed slots. A7 VAs `0x0134902C/30`; A7S VAs `0x00EB2B48/4C`.
- The mangled string `N7CamUser28SequenceSetSilentShutterModeE` is referenced from `.data.rel.ro` in both libraries. Immediately before its name-pointer slot is a relocation with the symbol `_ZTVN10__cxxabiv120__si_class_type_infoE`, so the surrounding object is consistent with an Itanium C++ ABI single-inheritance typeinfo record, not just an unreferenced diagnostic string. The A7 record begins at `0x013D0700` (name pointer slot `0x013D0704`); the A7S record begins at `0x00EEE770` (name pointer slot `0x00EEE774`). Each record's base-typeinfo pointer is present at offset `+8`, but its target identity is left for Probe 18 to resolve.

**Current interpretation:** A7 and A7S have corresponding command/complete IDs, parameter SET/ACT entries, ON/OFF value entries, and a C++ RTTI descriptor for `SequenceSetSilentShutterMode`. This is strong structural evidence that the Silent Shutter sequence class and its setting metadata are compiled into A7 `libObj.so`. The actual sequence vtable methods, how the class is instantiated, whether the LIRO converter rejects the command, and whether it reaches a capture-policy consumer remain unresolved. Probe 18 follows the typeinfo/base chain, searches for vtable references, and disassembles bounded prefixes of plausible virtual methods.

Probe 17 report: [JSON](../../reports/A7S_A7_ShutterProbe17_20261230_151251/A7S_A7_shutter_probe17.json) · [Markdown](../../reports/A7S_A7_ShutterProbe17_20261230_151251/A7S_A7_shutter_probe17.md).

## Probe 18 findings — sequence RTTI, vtable, and a nearby 0x40E3 dispatch candidate (2026-12-30)

Probe 18 successfully resolves the `SequenceSetSilentShutterMode` RTTI record and a structurally plausible vtable in both exact-hash-matched `libObj.so` files:

- A7 typeinfo `0x013D0700` names `N7CamUser28SequenceSetSilentShutterModeE` and points to base RTTI `0x013D2488`, identified as `N3SFW12SequenceBaseE`. Its typeinfo reference is at `0x013D06EC`; the plausible vtable address point is `0x013D06F0`.
- A7S typeinfo `0x00EEE770` has the same class name and base `N3SFW12SequenceBaseE`. Its typeinfo reference is at `0x00EEE75C`; the plausible vtable address point is `0x00EEE760`.
- Both vtables have four relocation-backed Thumb entries. A7 entries resolve to `0x00CBC64C`, `0x00CBC670`, `0x00CBC644`, and `0x00CBC63C`. A7S entries resolve to `0x0093A040`, `0x0093A064`, `0x0093A038`, and `0x0093A030`.
- The first two entries in each library contain object-construction/destruction-like instruction patterns; the last two are short zero-return stubs. These are behavioral descriptions of the bounded code, not recovered source-level method names.

The most important new lead is immediately after the A7S vtable-method region. A routine candidate begins at `0x0093A078`. Within its bounded linear disassembly, `MOVW r0,#0x40E3` occurs at `0x0093A0BC`, followed by `BL 0x009334FC` at `0x0093A0C0`. The constant `0x40E3` matches the LIRO command ID for `MSGID_SET_SILENT_SHUTTER_MODE_CMD` previously located in the original A7 firmware. This creates a strong candidate link from nearby sequence/application code to the known command ID and a helper call.

The corresponding A7 adjacent code candidate begins at `0x00CBC684`. Probe 18 captured only a bounded prefix through `0x00CBC6BA`; that prefix did not reach a comparable command-ID construction, so the A7/A7S behavioral comparison is not yet complete. Neither candidate routine has a recovered ELF symbol or debug boundary, and adjacency to the sequence vtable is not by itself proof of ownership by that class. The helper at `0x009334FC` is not yet semantically identified. Probe 19 therefore follows reachable Thumb basic blocks from both candidate starts and traces the A7S helper.

**Current interpretation:** the C++ sequence class, its `SequenceBase` inheritance, and a four-entry vtable are structurally established in both libraries. The A7S code region immediately after the vtable includes a direct `0x40E3` command-ID candidate passed in `r0` to `0x009334FC`. This is the strongest application-to-command lead so far, but argument propagation, helper semantics, LIRO acceptance/rejection, A7 equivalence, and downstream capture-policy linkage remain unproven. The `SetSilentShutterModeForLiro NON SUPPORTED MsgID` diagnostic remains an unclassified diagnostic string, not evidence that the branch is taken.

Probe 18 report: [JSON](../../reports/A7S_A7_ShutterProbe18_20261230_152929/A7S_A7_shutter_probe18.json) · [Markdown](../../reports/A7S_A7_ShutterProbe18_20261230_152929/A7S_A7_shutter_probe18.md).
## Probe 19 findings — A7S sequence-adjacent command call and generic LIRO dispatcher (2026-12-30)

Probe 19 uploaded its exact-hash-matched A7/A7S libObj.so report. The chosen code starts remain heuristic because neither has a symbol/debug boundary; the result must not be interpreted as a complete function/class cross-reference.

- A7 trace from `0x00CBC684` followed 67 instructions over three basic blocks. It did not construct `0x40E3` with a MOVW in that bounded CFG. The visible path builds/populates a local descriptor-like object and calls several PLT entries. This does not rule out an alternate A7 path elsewhere in .text or a different command-ID construction.
- A7S trace from `0x0093A078` followed 51 instructions over three blocks. At `0x0093A0B6..0x0093A0C0`, it loads object fields into r1/r3, sets r2 to a stack argument structure, loads `0x40E3` into r0 at `0x0093A0BC`, then calls `0x009334FC` at `0x0093A0C0`.
- The A7S callee `0x009334FC` is a table-driven message-ID dispatcher, not a symbolically named Silent Shutter routine. It saves the incoming command ID in r6, retains the other caller arguments in r0/r1, and performs range/special-value checks. For `0x40E3`, the visible comparisons fall through to a generic `0x4000..0x40FF` path: subtract `0x4000`, check against `0xFF`, then execute `TBH [pc,r2,lsl#1]` at `0x00933702`. The computed index is `0xE3`.
- The `TBH` case blocks load offsets through PC-relative literals, use `ldr r5,[r4,r2]` to fetch an indirect handler pointer, and converge on a shared `BLX r5` call at `0x00934282`. A null-handler guard at `0x0093427E` can bypass the indirect call. Probe 19 did not extract the `0xE3` halfword table entry or resolve the corresponding handler pointer, so it has not yet established whether the Silent Shutter command's slot is populated.
- The diagnostic `SetSilentShutterModeForLiro NON SUPPORTED MsgID` remains an anchor string only. Probe 19 did not demonstrate a reference to it or a taken rejection branch.

**Current interpretation:** A7S provides a concrete sequence-adjacent code path that passes `0x40E3` into a generic LIRO/message dispatcher. The dispatcher has a table-driven path for the `0x4000` family and makes an indirect handler call if the selected slot is non-null. This is stronger than string/RTTI presence, but command acceptance depends on the still-unresolved table entry/handler. The corresponding A7 adjacent CFG does not contain a `MOVW #0x40E3` construction, and the A7 whole-section search is the next check. No downstream link to A7 setter state `0x43E2CA2C/0x43E2CC4C` or the capture-policy consumer is established.

Probe 19 report: [JSON](../../reports/A7S_A7_ShutterProbe19_20261230_154230/A7S_A7_shutter_probe19.json) · [Markdown](../../reports/A7S_A7_ShutterProbe19_20261230_154230/A7S_A7_shutter_probe19.md).
## Probe 20 findings — resolved A7S 0x40E3 table slot and A7 command-ID occurrences (2026-12-30)

Probe 20 verifies both exact-hash-matched A7/A7S libObj.so files and provides two important corrections to the prior working model.

**A7S command dispatch is statically populated.** The Thumb TBH instruction at `0x00933702` uses table base `0x00933706`. Command `0x40E3` subtracts `0x4000` to produce index `0xE3` (decimal 227), selecting halfword `0x0565` at `0x009338CC` and branch target `0x009341D0`. The adjacent entries `0x40DF..0x40E7` resolve to a coherent six-byte-spaced case-stub sequence, supporting the table interpretation.

The selected stub at `0x009341D0` loads offset `0x531C` from literal `0x009342DC` and then reads the function pointer at `[r4+r2]`. The dispatch base established by the helper prologue is `0x00EFB110` in `.got`, so the selected pointer slot is `0x00F0042C`. Its static word is `0x00918951`, a Thumb-tagged pointer to `0x00918950` in `.text`. A relocation of type 23 is present at the exact GOT slot. This means the static image contains a non-null relocated handler candidate; the runtime loader may rebase it.

The bounded handler CFG at `0x00918950` contains a conditional record-writing path. After type/metadata checks using helper `0x000E3EC8`, one of the checked paths writes byte `0x05` at record offset 0, byte `0xE3` at offset +2, byte `0x40` at offset +3, and the four bytes of input register `r8` at offsets +4..+7. Since `r8` receives the third dispatched argument, this path serializes command identifier `0x40E3` in little-endian order (`E3 40`) followed by a four-byte payload. The checked type-return constants are `0x768E` and `0x75E6`; their semantic names are not recovered. This is strong evidence for an actual message-record/serialization handler registered for the ID, but it does not prove that the next layer accepts the message or that camera capture policy changes.

**The original A7 also contains command 0x40E3 instruction candidates.** Whole-section Capstone scans with skip-data enabled found:
- A7 Thumb: `0x00CBC784`, `0x00D28B90`, `0x00D5EDB8`.
- A7 ARM-mode candidate: `0x00B81D4C` (decoded as `movwlo`; requires local validation because ARM-mode instruction-shaped data may create candidates).
- A7S Thumb: `0x0093A0BC`, `0x009A2FAE`, `0x009D4100`.
- A7S ARM-mode candidate: `0x005369A0` (also a `movwlo` pattern candidate requiring local validation).

This supersedes any broad reading of Probe 19's bounded A7 no-hit. Probe 19 only tested 67 instructions at `0x00CBC684`; Probe 20's whole-section scan proves that the immediate appears elsewhere in A7. Probe 20 did not find an A7 Thumb TBH dispatcher matching the A7S `0x4000/0xFF` fingerprint. It does not prove that A7 lacks another dispatcher design.

**Next step:** Probe 21 traces every whole-section `MOVW #0x40E3` hit in local instruction context and heuristic CFGs, with special focus on A7 `0x00CBC784` because it lies shortly after the code recovered around the Silent Shutter sequence vtable. It also examines A7S's other two Thumb hits and re-documents the conditional record writes of the resolved handler.

**Current interpretation:** A7S has a non-null static handler slot for command `0x40E3`, and a checked handler branch writes the command's `E3 40` bytes into a message record. A7 contains multiple instructions constructing the same command ID, but their surrounding functions and dispatch destinations have not yet been identified. No direct bridge to the A7 firmware setter state `0x43E2CA2C/0x43E2CC4C` or the downstream capture-policy consumer is established. Static analysis still cannot prove runtime pointer initialization or sensor/curtain behavior.

Probe 20 report: [JSON](../../reports/A7S_A7_ShutterProbe20_20261230_160524/A7S_A7_shutter_probe20.json) · [Markdown](../../reports/A7S_A7_ShutterProbe20_20261230_160524/A7S_A7_shutter_probe20.md).
## Probe 21 findings — A7 sequence caller reaches command 0x40E3 and A7/A7S use corresponding helpers (2026-12-30)

Probe 21 resolves the key A7 hit at `0x00CBC784` to a Thumb code path beginning at candidate entry `0x00CBC740`. Its caller instructions prepare the same four arguments seen in A7S:
- `r0 = 0x40E3` via `MOVW` at `0x00CBC784`.
- `r1 = [r4,#0x18]` at `0x00CBC77E`.
- `r2 = address `r7+4` at `0x00CBC780`.
- `r3 = [r4,#0x10]` at `0x00CBC782`.
- Direct call at `0x00CBC788` to A7 helper candidate `0x00CB51A8`.

The A7S routine candidate at `0x0093A078` prepares the matching object/argument registers, loads the same command ID at `0x0093A0BC`, and calls `0x009334FC` at `0x0093A0C0`. This makes `0x00CB51A8` the primary A7 counterpart candidate to the previously analyzed A7S generic message dispatcher `0x009334FC`. Their actual behavior has not yet been compared.

Probe 21 also shows corresponding bulk command-table code:
- A7 site `0x00D5EDB8` constructs `0x40E3` and calls `0x00CB51A8` at `0x00D5EDBC` amid neighboring command IDs `0x40DF..0x40E9`.
- A7S site `0x009D4100` constructs `0x40E3` and calls `0x009334FC` at `0x009D4104` amid the same neighboring command-ID family.

A separate metadata-registration-looking pattern is present in both:
- A7 `0x00D28B90` places `0x40E3` in `r2`, `0x768E` in `r3`, and calls `0x00D2742C` at `0x00D28B9A`.
- A7S `0x009A2FAE` places `0x40E3` in `r2`, `0x768E` in `r3`, and calls `0x009A1880` at `0x009A2FB8`.
These helpers are kept distinct from the direct command dispatch helpers.

**Probe 21 CFG qualification:** the report's nearby-prologue CFG from A7 `0x00CBC740` does reach `0x00CBC784` along the sequential path, which is supported by the instructions in the report. However, the CFG builder's Capstone group handling also listed some BL/BLX call targets as branch edges and included callee instructions in its CFG inventory. Therefore its total instruction/block counts and call-target traversal must not be interpreted as a pure intraprocedural CFG. Probe 22 corrects this by treating BL/BLX only as calls and retaining only actual jump instructions as CFG successors. The basic claim that the A7 sequence candidate executes the MOVW and has a direct call immediately afterward remains supported by the local code bytes.

**Current interpretation:** A7 and A7S both contain sequence-adjacent callsites that pass command `0x40E3` using matching argument positions to different helper addresses, plus corresponding bulk command-family and metadata-registration sites. The next decisive step is to compare A7 helper `0x00CB51A8` against A7S helper `0x009334FC`, resolve any branch/table/indirect-handler structure in the A7 helper, and compare the distinct metadata helpers. Neither sequence helper's successful message acceptance nor any link to A7 setter state/capture policy is established yet.

Probe 21 report: [JSON](../../reports/A7S_A7_ShutterProbe21_20261230_162346/A7S_A7_shutter_probe21.json) · [Markdown](../../reports/A7S_A7_ShutterProbe21_20261230_162346/A7S_A7_shutter_probe21.md).
## Probe 22 findings — A7 has the same 0x4000 TBH dispatcher and command 0x40E3 case (2026-12-30)

Probe 22 verifies both exact-hash-matched A7/A7S libObj.so files and resolves the original A7 helper's command-family branch table. This materially strengthens the A7/A7S equivalence.

### A7 dispatcher and selected command case

- A7 sequence/message helper is `0x00CB51A8`. It uses two Thumb TBH tables, as does A7S helper `0x009334FC`.
- A7's first table at `0x00CB51C4` handles the `0x3000` family. Its second table at `0x00CB53B0` subtracts `0x4000` and compares the resulting index against `0xF6`. Command `0x40E3` gives index `0xE3` (227), so it is within the accepted table range.
- The second table base is `0x00CB53B4`. Entry 227 is at `0x00CB557A`, contains halfword `0x0569`, and branches to `0x00CB5E86`.
- The A7 selected case stub at `0x00CB5E86` loads offset word `0x000078E4` from literal address `0x00CB5F68`, then loads a handler pointer using `LDR r6,[r5,r2]` at `0x00CB5E88`, and branches to shared indirect-call block `0x00CB5F00`. That block executes `BLX r6` at `0x00CB5F02`.
- The A7S equivalent is already resolved: TBH `0x00933702`, entry `0x009338CC`, halfword `0x0565`, target `0x009341D0`, offset word `0x531C`, GOT slot `0x00F0042C`, and relocated Thumb handler `0x00918950`.

### A7 handler pointer slot: calculation recovered, contents not yet read

Probe 22's A7 resolver returned no pointer slot because it assumed the dispatcher base register was r4, while A7 code uses r5. The A7 prologue establishes r5 as follows:

- `LDR.W r5,[pc,#0x940]` at `0x00CB51AE` reads literal word `0x007274AA` from `0x00CB5AF0`.
- `ADD r5,pc` at `0x00CB51BA` adds the Thumb PC value for this 16-bit high-register ADD, which is instruction address + 4: `0x00CB51BE`.
- The computed base candidate is therefore `0x013DC668`.
- Adding the case-stub offset `0x78E4` yields candidate indexed function-pointer slot `0x013E3F4C`.

This candidate lies outside the file's ordinary named section-header ranges recovered by the earlier parser, so the exact raw word and relocation cannot be assumed from section data. The next probe adds ELF program-header/PT_LOAD mapping and file-backed segment reads, allowing it to test whether `0x013E3F4C` actually maps to bytes and, if so, read the pointer and relocation.

### Dispatcher comparison and correction to prior null-guard wording

The A7 helper uses the same broad range-check → TBH → per-command stub → indexed indirect-call architecture as A7S. Their upper bounds differ: A7's second family accepts indexes through `0xF6`, while A7S checks through `0xFF`. Both include index `0xE3`.

**Important control-flow qualification:** the `CB5EFE` / `93427E` CBZ blocks are reached from the out-of-range fallback branches, not from the selected in-range `0x40E3` TBH entries. They must not be described as null guards for the selected handler slots. The selected `0x40E3` stubs proceed to their shared indirect BLX blocks. Whether each slot is populated must be established by resolving the individual slot itself.

### Metadata helper comparison

The A7 metadata helper `0x00D2742C` and A7S helper `0x009A1880` have matching 62-instruction / 3-block shapes. Both receive the command ID in r2 and descriptor/type value `0x768E` in r3 from their respective metadata callsites. Both preserve the command ID and eventually forward it to their respective sequence/message helper:
- A7 `0x00D274CA` calls `0x00CB51A8` with r0 restored from fp (the original command ID), plus temporary metadata arguments.
- A7S `0x009A191E` calls `0x009334FC` in the corresponding stage.

The metadata helpers also perform descriptor lookup / iteration and associated object operations before forwarding the command. This is consistent with the helpers being structurally analogous metadata-to-message construction paths, but the semantic names of their lookup helpers and descriptor structures are not recovered.

**Current interpretation:** A7 and A7S both have a compiled Silent Shutter sequence callsite and a generic message helper with a command-family TBH dispatcher. A7's `0x40E3` branch-table entry is resolved to a case stub and an indexed handler-pointer load. The A7 pointer base and candidate slot are now arithmetically derived, but Probe 22 did not read the A7 slot because of its r5/r4 resolver limitation. This is not evidence that the A7 slot is empty. The next probe reads the candidate through PT_LOAD mappings and resolves any handler, while preserving the distinction between message-record serialization, the separate A7 LIRO setter at `0x43784C61`, setter state `0x43E2CA2C/0x43E2CC4C`, and downstream capture policy.

Probe 22 report: [JSON](../../reports/A7S_A7_ShutterProbe22_20261230_185421/A7S_A7_shutter_probe22.json) · [Markdown](../../reports/A7S_A7_ShutterProbe22_20261230_185421/A7S_A7_shutter_probe22.md).

## Probe 23 findings — original A7 0x40E3 handler resolved and compared (2026-12-30)

Probe 23's PT_LOAD-aware, register-generalized resolver successfully reads the original A7 handler pointer. This resolves the most important uncertainty left by Probe 22.

### A7 handler pointer resolution

- The A7 r5 dispatcher base is 0x013DC668; the selected case offset is 0x78E4; therefore the indexed pointer slot is 0x013E3F4C.
- The slot is file-backed in .got, PT_LOAD segment 2, at file offset 0x013DBF4C. Its static word is 0x00C947C1, a Thumb-tagged pointer to 0x00C947C0 in .text (PT_LOAD segment 1, file offset 0x00C947C0).
- .rel.dyn contains relocation type 23 at the exact A7 pointer slot.
- The A7S comparison remains 0x00F0042C -> 0x00918951, mapping to Thumb handler 0x00918950, also with .rel.dyn relocation type 23.
- This is no longer an unresolved or presumed-null A7 slot. Both static ELF images contain a nonzero, relocation-backed handler pointer for the selected 0x40E3 case. The runtime-loaded pointer value is not observed by this static analysis.

### Handler record behavior

The resolved A7 handler at 0x00C947C0 decodes to 88 instructions / 11 bounded basic blocks. The A7S counterpart at 0x00918950 decodes to 64 instructions / 9 blocks. Their control flow is not byte-for-byte identical, but both exhibit the same key conditional record-write pattern:

- They call a helper and compare its return against 0x768E, then repeat with 0x75E6. The semantic names of these values and helper operations are not recovered.
- On the branch that writes the command record, A7 writes 0x05 at output offset 0, 0xE3 at offset +2, 0x40 at offset +3, then the four bytes of the handler's r2 input (saved in r8) at offsets +4 through +7. The A7S handler writes the same values and payload offsets using its own output-pointer register.
- The E3 40 byte order is the little-endian representation of command ID 0x40E3. The indexed dispatcher stub moves its r3 argument into r2 before invoking the selected handler, so the handler's saved r2 is the forwarded payload value.
- Both handlers then perform additional status/branch handling that can write a byte at output offset +8. The conditions and return paths differ in their surrounding layout; the meaning of this byte is not established.

The A7 handler also makes direct calls to in-library routines 0x00C93108 and 0x00D1DC68, as well as PLT entries 0x001966C0, 0x0019696C, and 0x001931EC. The A7S handler calls in-library routine 0x00998B90 and PLT entries 0x000E3EC8, 0x000E40C8, and 0x000E1770. Their imported API identities, computed PC-relative data/string targets, and direct-callee roles remain the next useful static targets.

### Interpretation

The combined evidence now establishes that both original A7 and A7S application libraries have a statically populated, relocation-backed handler selected for command 0x40E3, and that each handler contains a conditional path constructing a matching command record with a four-byte payload.

This still does **not** establish that the receiver accepts the record, that the LIRO route invokes A7 firmware setter 0x43784C61, that setter state 0x43E2CC4C changes, or that sensor readout / mechanical-curtain behavior is altered. The generic dispatch helper, selected handler, serialized message, LIRO setter, setter state, and downstream capture policy remain separate evidence layers.

Probe 23 report: [JSON](../../reports/A7S_A7_ShutterProbe23_20261230_191754/A7S_A7_shutter_probe23.json) · [Markdown](../../reports/A7S_A7_ShutterProbe23_20261230_191754/A7S_A7_shutter_probe23.md).

**Report housekeeping:** Probe 23's original SUMMARY.txt title incorrectly said "Probe 22". The summary file has been corrected in a follow-up commit; its original JSON/Markdown report data are unchanged.

## Probe 24 action — identify handler imports and trace the next in-library calls

Probe 24 is designed to reduce the remaining gap between record serialization and the LIRO/setter layer:

1. Parse .rel.plt against .dynsym and map the handler's exact PLT call addresses to imported symbol names only when the .plt entry/relocation layout validates.
2. Recover the actual targets of observed Thumb LDR-literal + ADD Rd,PC sequences. The literal words are addends, not absolute VAs; use the T16 ADD PC value of instruction address + 4. Probe 24 will extract printable strings when the computed targets are file-backed.
3. Disassemble bounded in-library callees from A7 handler 0x00C947C0 (0x00C93108, 0x00D1DC68) and A7S handler 0x00918950 (0x00998B90), collect their direct PLT calls, and count whole-.text direct callers.
4. Search the exact Silent Shutter LIRO diagnostic/method strings in each library and report their file/virtual locations without assuming that string presence proves an executed branch.
5. Use the resulting API names, computed message/string targets, and callee references to choose the next narrow trace toward the LIRO receiver and firmware setter. Keep any unproven deeper call edge explicit.

**Probe 24 exit criterion:** identify at least one handler-side API/string target or in-library callee with a defensible role in the message-forwarding/LIRO route, or document exactly which dispatch layer remains unresolved. Do not equate record construction with setter invocation or electronic-curtain control.
## Probe 24 findings — handler gates, unsupported-message path, and unresolved PLT calls (2026-12-30)

Probe 24 confirms that conditional record construction is more specific than the earlier static record-write pattern suggested. In both original A7 and A7S, the selected 0x40E3 handler calls the same helper three times along the relevant path and compares its result with two values:

- A7: 0x00C947CE / 0x00C947DC compare the helper return against 0x768E and 0x75E6 respectively; either equality branches to the record builder at 0x00C94868.
- A7S: 0x0091895C / 0x0091896A perform the corresponding comparisons and branch to 0x009189C4.
- If neither value matches, both handlers take an explicit diagnostic route. A7 computes the string pointer for “CamMsgConv) ##### ERROR!!! SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####” at 0x011108B0; A7S computes the corresponding string at 0x00CCE0EB. The helper result is passed as the %04x value. This strongly supports treating 0x768E and 0x75E6 as the two accepted MsgID gate values for this handler, although the semantic identities of the producing helper and message classes remain unknown.

The success branch writes byte 0x05 at record offset 0, command bytes E3 40 at offsets +2/+3, and the 32-bit payload at +4..+7, consistent with command 0x40E3. It then invokes further PLT calls and checks status values 0x450 and 0x451; those branches write 0 or 1 at offset +8. Other results reach separate PARAMID_SILENT_SHUTTER_MODE UNKNOWN diagnostics. The A7 null diagnostic is also present in the handler’s computed PC-relative targets. The meaning of the status byte and whether these outcomes correspond to transport success remain unproven.

### Handler-side callee and PLT inventory

- A7 handler 0x00C947C0 calls PLT entries 0x001966C0, 0x0019696C, and 0x001931EC, and local helpers 0x00C93108 and 0x00D1DC68. The first local helper is a 67-instruction logging/record helper with six additional PLT calls; the second is a 23-instruction wrapper that also calls 0x00196090.
- A7S handler 0x00918950 calls PLT entries 0x000E3EC8, 0x000E40C8, and 0x000E1770, plus local helper 0x00998B90. The local helper is a 23-instruction logging/record helper and has 2,809 direct Thumb call references across the scanned .text.
- Probe 24 could not map the called PLT addresses to .rel.plt / .dynsym symbols. The recorded .plt section sh_entsize is 4, but the section sizes (A7 41,236 bytes; A7S 30,844 bytes) do not map one-to-one to the .rel.plt entry counts (3,179 and 2,437). No import names have therefore been assigned. Probe 25 will inspect the called entries as code and trace literal-based GOT slots to exact relocation offsets rather than assume a uniform stride.

### Interpretation

Probe 24 establishes a conditional gate before record construction: only the two observed values 0x768E and 0x75E6 take the success branch; other helper results are explicitly reported as unsupported MsgIDs. This is stronger evidence about the handler’s local control flow, but it does not identify the upstream object/helper semantics or prove that the serialized record is accepted by a receiver. The message-forwarding/LIRO path, A7 setter 0x43784C61, state 0x43E2CC4C, and capture-policy consumer remain separate unresolved stages.

Probe 24 report: [JSON](../../reports/A7S_A7_ShutterProbe24_20261230_201634/A7S_A7_shutter_probe24.json) · [Markdown](../../reports/A7S_A7_ShutterProbe24_20261230_201634/A7S_A7_shutter_probe24.md).

## Probe 25 action — resolve called PLT stubs without a guessed stride

Probe 25 will inspect every PLT target observed in the A7/A7S handlers and their direct local callees in both ARM and Thumb states. It will trace ARM literal loads and simple register arithmetic, compute any GOT slot reached by an indirect load, then match that exact address against relocation r_offset values and the relocation section’s linked .dynsym table. It also records .dynamic tags, relevant section metadata, and dynamic-symbol name hints. The section sh_entsize is metadata only; no PLT stride or symbol mapping will be assumed unless a code/data-flow-to-relocation match validates it.

Probe 25’s next exit criterion is to resolve at least one of the handler-side PLT calls by exact GOT-slot/relocation/symbol correspondence, or to document the actual stub form and the specific reason the symbol link remains unresolved. It must not infer runtime execution or setter/capture effects from an import label alone.
## Probe 25 findings — exact PLT/GOT relocation resolution (2026-12-30)

Probe 25's isolated-worktree runner completed on Windows and uploaded an exact-hash, read-only report. The A7 libObj.so is 21,420,748 bytes / SHA-256 292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b; A7S is 16,184,848 bytes / SHA-256 084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65.

### A7 called-stub mapping

Probe 25 traced each called ARM stub's first PC-relative/register-computed GOT slot and matched the exact slot address to its relocation and linked .dynsym entry. The relevant handler/local-callee targets resolve as follows:

- 0x001931EC -> .rel.plt type 22, symbol `_ZNK3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EE8GetValueEv` (ParamStd_Template<int, Type7>::GetValue).
- 0x0019320C -> .rel.plt type 22, `memset`.
- 0x00194F94 -> .rel.plt type 22, `osal_snd_sync_direct`.
- 0x00196090 -> .rel.dyn type 2, `_ZN2ux6wgtlay15LayoutConverter8getUint8EtRh` (LayoutConverter::getUint8).
- 0x0019696C -> .rel.dyn type 2, `_ZN2ux6wgtlay15LayoutConverter9getUint64EtRy` (LayoutConverter::getUint64).
- 0x001973F8 -> .rel.plt type 22, `osal_valloc_msg_wait`.
- 0x00198648 -> .rel.plt type 22, `osal_free_msg`.
- 0x001992A8 -> .rel.plt type 22, `osal_snd_msg`.
- 0x001966C0 -> .rel.dyn type 23 / symbol index 0, whose file-backed slot 0x01396A50 contains static Thumb pointer 0x0087F89D (code address 0x0087F89C`. This is a relative relocation to in-library code, not an imported dynamic symbol; it is the next function to decode.

### A7S called-stub mapping

- 0x000E1770 -> .rel.plt type 22, `_ZNK3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EE8GetValueEv`, the same ParamStd getter imported by A7.
- 0x000E3A48 -> .rel.plt type 22, `vsnprintf`.
- 0x000E3EC8 -> .rel.dyn type 23 / symbol index 0, static Thumb pointer 0x0067BB55 in slot 0x00EE4CD4 (code address 0x0067BB54).
- 0x000E40C8 -> .rel.dyn type 23 / symbol index 0, static Thumb pointer 0x0067B3F9 in slot 0x00EE4D70 (code address 0x0067B3F8).

The three relative-relocation destinations 0x0087F89C (A7), 0x0067BB54 (A7S), and 0x0067B3F8 (A7S) are the highest-value next disassembly targets. A7/A7S both use the same imported ParamStd getter for the later 0x450/0x451 result check. The error/logging-side local callees also expose OSAL allocation/send/free and formatting imports; because these are reached from the handler's diagnostic helper branches, they must not be conflated with proof that the 0x40E3 record itself was delivered to the LIRO receiver.

### Relocation interpretation and limitations

The report observes ARM relocation type 22 (.rel.plt) for imported jump-slot entries and type 23 (.rel.dyn) with symbol index 0 for relative pointers to in-library Thumb code. It also finds .rel.dyn type 2 symbol-backed entries for the LayoutConverter methods. No global PLT stride was assumed; each named import is supported by an exact computed GOT-slot / relocation / .dynsym correspondence. Probe 25's routine decoder inspects a window of adjacent veneer code to expose those slot patterns, so the first computed slot at each exact call target is the relevant edge; later adjacent slots are neighboring PLT veneers, not additional direct calls from the handler.

**Interpretation:** Probe25 resolves the API boundary for the handler and the local callees, but still does not identify the two local function implementations used to obtain/convert the handler's message values. The output record is still not proven accepted by a downstream receiver. Probe26 will disassemble those three relative-relocation targets, their direct callees, and code/data references to determine whether they form the MsgID extraction/parameter conversion layer.

Probe 25 report: [JSON](../../reports/A7S_A7_ShutterProbe25_20261230_230351/A7S_A7_shutter_probe25.json) · [Markdown](../../reports/A7S_A7_ShutterProbe25_20261230_230351/A7S_A7_shutter_probe25.md).
## Probe 26 findings — the A7 local target returns zero; A7S follows a structured object path (2026-12-30)

Probe 26 verified both exact library identities and followed the symbol-less R_ARM_RELATIVE pointers from Probe 25 into file-backed executable `.text`.

### A7 target 0x0087F89C

- Stub `0x001966C0` loads the pointer at slot `0x01396A50`; the static word is `0x0087F89D` with `.rel.dyn` relocation type 23 / symbol index 0. The Thumb code entry is `0x0087F89C`.
- The complete bounded body is four instructions: `PUSH {r7,lr}`; `MOVS r0,#0`; `ADD r7,sp,#0`; `POP {r7,pc}`. There are no direct calls, branches, or PC-relative literals. The function therefore returns integer zero for all inputs in the decoded body.
- Probe26's aligned-word scan found at least 80 references to the raw pointer in `.data.rel.ro` (the search cap was reached at 80); the handler's called veneer slot itself is one such reference. Its linear-sweep direct-call scan found no direct callers of the function address. These are consistent with a shared default/fallback method pointer, but no vtable boundary or C++ class/method identity has yet been proven.

### A7S local helper 0x0067BB54 and thunk 0x0067B3F8

- A7S slot `0x00EE4CD4` contains static pointer `0x0067BB55`, backed by `.rel.dyn` type 23 / symbol index 0; Thumb entry `0x0067BB54` is file-backed in executable `.text`.
- The 35-instruction body reads an index value from `[r0,#0x348]`, uses multiplier `0x5C`, and computes member addresses as `object + 0x34C + 0x5C*index`, and directly calls `0x00697E8C` twice, `0x00697DAE` once, and `0x0067104C` twice. It prepares two stack output values and returns normally. These memory/register operations are observed; their higher-level type/API semantics are not yet identified.
- A7S slot `0x00EE4D70` contains pointer `0x0067B3F9`, also `.rel.dyn` type 23 / symbol index 0. Its Thumb entry `0x0067B3F8` adjusts r0 by `0x14`, restores the saved frame, then tail-branches to `0x00678CEC`. Probe26 did not yet decode that destination as part of this stub's control flow.
- The two A7S local pointers each have two aligned static references in `.data.rel.ro`. Probe26's linear-sweep direct-call scan found no immediate direct BL/BLX references to the function addresses; the observed handler edges enter through the ARM veneers and relative pointer slots.

### Interpretation and next question

This is a substantial static implementation asymmetry: the A7-called veneer reaches a four-instruction zero-return routine, while the corresponding A7S veneer reaches a structured indexed-object helper. If the A7 handler's three calls at `0x00C947CE`, `0x00C947DC`, and `0x00C947EA` do use the exact slot/target resolved here, that target's zero return cannot satisfy either handler gate (`0x768E` or `0x75E6`) and the handler would take its `NON SUPPORTED MsgID` diagnostic path. This is a strong static-path implication, not a runtime observation; Probe27 will cross-check direct calls to the veneers, all pointer-table reference contexts, and the deeper A7S callees before treating the model difference as settled.

Probe 26 report: [JSON](../../reports/A7S_A7_ShutterProbe26_20261230_231511/A7S_A7_shutter_probe26.json) · [Markdown](../../reports/A7S_A7_ShutterProbe26_20261230_231511/A7S_A7_shutter_probe26.md).

## Probe 27 action — classify the A7 zero-return target and trace the A7S helper's callees

Probe27 will inspect all aligned references to the three relative-pointer targets, with neighboring `.data.rel.ro` words and exact relocations, to test whether the A7 zero-return pointer is used as a repeated default method entry. It will scan `.text` for direct BL/BLX references to the veneers and code targets in both ARM and Thumb states. On A7S it will disassemble the 0x14-adjusting thunk destination `0x00678CEC` and the three direct callees from `0x0067BB54` (`0x00697E8C`, `0x00697DAE`, `0x0067104C`. It will retain uncertainty around stripped-function boundaries, class/vtable identities, and runtime relocation.

Probe27 exit criterion: establish the static call/reference shape around the A7 zero-return target and obtain bounded CFG/call/literal inventories for the A7S local helper's direct callees and tail target. Do not equate any helper with a semantic API or infer live execution, LIRO setter mutation, or shutter behavior.
## Probe 27 findings — 107 A7 pointer references and the A7S helper call graph (2026-12-30)

Probe 27 completed and was uploaded at `reports/A7S_A7_ShutterProbe27_20261230_234921/` (report commit `db186554eccda5687661aacc94d6b983e268093e`). Both exact A7/A7S library identities matched.

### A7 zero-return pointer context

- A7 pointer target 0x0087F89C appears in **107** aligned words in `.data.rel.ro`; all 107 are backed by `.rel.dyn` type-23 / symbol-index-0 relocations. The search was not truncated.
- Every one of the 107 neighborhoods has the same six central adjacent entries at word offsets -4, -2, -1, 0, +1 and +2: 0x87F8BD, 0x87F88D, 0x87F895, 0x87F89D, 0x87F8A5, and 0x87F8AD. Entries at -3 and +3 vary between contexts. This repeated layout is consistent with the target occupying a stable slot in many related function-pointer tables, but it does not by itself prove a C++ vtable boundary or class identity.
- The ARM/Thumb direct-call scan found 3,928 candidate BLX references to the veneer at 0x001966C0, and one ARM-state direct BLX reference to the body 0x0087F89C at 0x00BC18C4. The veneer has a computed ARM-state GOT slot at 0x01396A50; its exact `.rel.dyn` relative relocation points to 0x0087F89D / Thumb code 0x0087F89C. The body remains the four-instruction `MOVS r0,#0` zero-return routine.

### A7S helper call graph

- The 0x0067BB54 helper remains referenced twice in `.data.rel.ro` via the relative-pointer tables. Its 35-instruction body uses the object count/field at +0x348, stride 0x5C and member offset +0x34C; it calls 0x00697E8C twice, 0x00697DAE once and 0x0067104C twice.
- 0x0067104C is a five-instruction helper that loads a 32-bit value through r0 and returns its arithmetic negation (`LDR r0,[r0]`; `RSBS r0,r0,#0`).
- 0x00678CEC is a four-instruction getter that returns the byte at `[r0,#0x1C]`. The thunk 0x0067B3F8 first adds 0x14 to r0 and tail-branches there, so the composite read is at object+0x30.
- 0x00697DAE calls 0x00697C26, 0x00697C58, 0x00697D34, 0x0067B9CC and 0x00697D86; one branch tail-branches to 0x00693930. 0x00697E8C calls 0x00697C26, 0x00697C58, 0x0067B9CC (twice) and 0x00697D34; its branches tail-transfer to 0x006939E4 or 0x00697E68. These direct targets are the next local layer to decode.
- Whole-.text linear sweeps found 3,717 candidate direct calls to the A7S veneer 0x000E3EC8 and 2,893 to 0x000E40C8; 6 candidate calls to 0x0067104C, 4 to 0x00697DAE and 6 to 0x00697E8C. There were no direct BL/BLX-immediate candidates for the two relative-pointer functions 0x0067BB54 and 0x0067B3F8; their entries are reached through the veneers/relative-pointer tables. These are linear-sweep candidate counts, not recovered source-level callers.

### Updated A7 handler-gate assessment

Probe 27 confirms that the A7 handler makes three gate-stage calls to the same veneer at 0x001966C0 (handler sites 0x00C947CE, 0x00C947DC and 0x00C947EA), followed by a fourth call to that veneer at 0x00C94800 after entering the unsupported-MsgID branch. The first three results are compared with 0x768E and 0x75E6; the third result is passed to the first NON SUPPORTED MsgID diagnostic. The fourth call's result is passed to a second NON SUPPORTED MsgID diagnostic. Probe24's computed string targets confirm the two diagnostic paths use the same format string; the PARAMID_SILENT_SHUTTER_MODE UNKNOWN/NULL paths are separate later branches. All four calls use the same veneer and relative slot, which resolves to the four-instruction zero-return body at 0x0087F89C. Therefore, **in the statically linked A7 implementation represented by this ELF**, neither gate-stage result can match either accepted nonzero MsgID, and the handler follows its explicit unsupported-MsgID diagnostic route. This is now a strong static control-flow conclusion rather than merely a suspicion that A7 may be unsupported.

The remaining qualification is runtime: this is static relocation and code evidence, not a live memory/call trace. It demonstrates that the shipped static A7 handler/stub arrangement is internally inconsistent with the two success gate constants unless some later runtime mechanism changes the target or bypasses this code. No such mechanism has yet been found. This result is specific to this command handler and does not prove that the entire camera has no other silent-shutter mechanism.

Probe 27 report: [JSON](../../reports/A7S_A7_ShutterProbe27_20261230_234921/A7S_A7_shutter_probe27.json) · [Markdown](../../reports/A7S_A7_ShutterProbe27_20261230_234921/A7S_A7_shutter_probe27.md).

## Probe 28 action — verify the A7 static rejection path and trace deeper A7S callees

Probe28 will independently recheck the A7 pointer slot and relocation, decode all four handler BLX callsites (the first three MsgID-gate calls and the fourth secondary NON SUPPORTED MsgID diagnostic call) and the ARM veneer, capture the independent ARM direct caller window at 0x00BC18C4, and summarize all 107 relocation-backed function-pointer contexts by neighboring slot. This cross-check will keep the direct ARM caller distinct from the handler's indirect veneer route.

On A7S, Probe28 will trace the next local callees from 0x00697DAE / 0x00697E8C (0x00697C26, 0x00697C58, 0x0067B9CC, 0x00697D34, 0x00697D86) and their tail targets 0x00693930, 0x006939E4 and 0x00697E68, alongside the 0x0067104C and 0x00678CEC getter behavior. The aim is to identify how the A7S path obtains message IDs and parameter values without assigning semantics from offsets alone.

Probe28 exit criterion: establish the static A7 handler-to-zero-return veneer path directly from all four handler call instructions through the exact relative relocation and report the full pointer-table neighborhood statistics; decode the A7S next-level local graph and preserve its argument/data-flow observations. Runtime message acceptance, LIRO setter execution and shutter behavior remain separate proof stages.
## Probe 28 findings — A7 handler path rechecked; A7S local helper graph expanded (2026-12-30)

Probe28 completed and uploaded at commit `c810daf58d169b0e94f6e720c5cd01e3f7be8ae1`, report directory `reports/A7S_A7_ShutterProbe28_20261231_000522/`. Its report timestamp is 2026-12-30T22:05:25Z. Both pinned library identities matched exactly: A7 21,420,748 bytes / SHA-256 `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`; A7S 16,184,848 bytes / SHA-256 `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`. The report says `read_only: true` and `libraries_modified: false`.

### A7 handler and relative pointer

- The ARM veneer at `0x001966C0` computes an indirect PC-relative target; the first observed relative slot is `0x01396A50`. Its `.rel.dyn` entry is type 23 / symbol index 0 and the slot word is `0x0087F89D`, the Thumb pointer for code at `0x0087F89C`.
- Probe28 independently enumerates four handler calls through that veneer: `0x00C947CE`, `0x00C947DC`, `0x00C947EA`, and `0x00C94800`. The first three are the MsgID-gate calls compared against `0x768E` and `0x75E6`; the fourth follows the first unsupported-MsgID diagnostic and supplies the value for a second unsupported-MsgID diagnostic. The later PARAMID UNKNOWN/NULL branches remain separate.
- The target body still explicitly sets `r0=0` and returns. In the statically linked ELF path, the first three results therefore cannot equal either nonzero accepted MsgID. This is a strong static handler-path conclusion, not proof of runtime execution or a global statement that no other camera silent-shutter mechanism exists.
- All 107 aligned pointer references in `.data.rel.ro` were reproduced, each with a matching relative relocation. The same six central neighboring pointer entries recur at offsets -4, -2, -1, 0, +1 and +2. This confirms repeated table-like pointer context, not a recovered C++ vtable boundary or class identity.
- The linear-sweep ARM/Thumb scan again reports one candidate direct call to `0x0087F89C` at `0x00BC18C4`. However, Probe28's separate caller window starts at `0x00BC1894` and its decoder output stops at an earlier instruction; it does not actually show the instruction at `0x00BC18C4`. Probe29 will decode exactly at the claimed address before treating the caller edge as confirmed.

### A7S helper logic exposed by the expanded trace

- `0x0067BB54` retains the object arithmetic previously observed: it reads a 32-bit index at `[object+0x348]`, uses a `0x5C` stride and computes member addresses at `object + 0x34C + 0x5C*index`. It calls `0x00697E8C`, `0x00697DAE`, and the word-dereference/negation helper `0x0067104C`.
- `0x00697C26` checks `[object+0x10]`; when zero, it calls `0x00697BA4`, `0x00697C0E`, and `0x00692140`, then stores the value retained from `0x00697BA4` at `[object+0x10]` after the `0x00692140` call. The semantic object type is unknown.
- `0x00697C58` calls `0x00691DB4`, XORs the return with one, and zero-extends the result to a byte. This is an observed Boolean-like transformation, not a named API.
- `0x0067B9CC` dereferences a 32-bit input, converts the signed integer to float, multiplies by a PC-relative float constant, and returns the float bits in `r0`.
- `0x00697D34` is a small pointer adjustment (`r0 += 8`). `0x00697D86` calls `0x00697D66` and `0x0069776C`.
- `0x00697DAE` and `0x00697E8C` share the `0x00697C26` / `0x00697C58` checks and the integer-to-float helper. Their exits include tail transfers to `0x00693930` and `0x006939E4`; `0x00697E8C` also tail-transfers to `0x00697E68`.
- The A7S report contains 13 function traces. Despite Probe28's stated objective, it omits `0x00697E68`. Probe29 will include it and trace the newly exposed direct callees as bounded roots. All direct-call xrefs remain linear-sweep candidates, and no source-level type or API names are inferred.

### Interpretation and next step

Probe28 reinforces a model-specific static difference: A7's selected 0x40E3 handler path reaches a zero-return relative target, whereas A7S reaches an indexed-object helper graph with nontrivial local processing. The analysis still does not establish receiver acceptance, invocation of the A7 setter at `0x0043784C61`, mutation of `0x43E2CA2C / 0x43E2CC4C`, sensor-readout behavior, or mechanical-curtain suppression. Probe29 will close the missed A7 exact-callsite decode and follow the omitted A7S tail target.

Probe 28 report: [JSON](../../reports/A7S_A7_ShutterProbe28_20261231_000522/A7S_A7_shutter_probe28.json) · [Markdown](../../reports/A7S_A7_ShutterProbe28_20261231_000522/A7S_A7_shutter_probe28.md) · [Summary](../../reports/A7S_A7_ShutterProbe28_20261231_000522/SUMMARY.txt).

## Probe 29 result — exact A7 direct call confirmed; A7S state-dependent helper branches expanded (2026-12-31)

Probe29 uploaded at commit `b93f9f54e850f77453033cd628149600d5cb93a7`, report folder `reports/A7S_A7_ShutterProbe29_20261231_101338/`. Both pinned library identities matched exactly. The report states `read_only: true` and `libraries_modified: false`.

### A7: the separate ARM caller is now an exact direct edge

The instruction at `0x00BC18C4` was decoded independently in ARM state. Its exact bytes are `F4 F7 F2 FA`, decoding to `BLX 0x0087F89C`. The instruction is file-backed in an executable PT_LOAD segment. This confirms a direct ARM call to the same four-instruction Thumb routine reached indirectly by the handler's veneer.

This direct caller is independent of the four handler callsites at `0x00C947CE`, `0x00C947DC`, `0x00C947EA`, and `0x00C94800`. It does not change the handler-specific analysis: the first three handler calls still go through veneer `0x001966C0`, slot `0x01396A50`,  and the static relative pointer to `0x0087F89C`. The direct call proves a second static call edge, but the limited caller context does not identify its high-level purpose.

### A7S: 23 bounded traces now cover the omitted tail target and next helper layer

Probe29 decoded `0x00697E68` (15 instructions) and the additional direct callees exposed by Probe28. Key register/memory observations:

- `0x00697C26` checks `[object+0x10]`. When it is zero, the code calls `0x00697BA4`, `0x00697C0E`, and `0x00692140`,  then stores the retained value back to `[object+0x10]`. This establishes a lazy field-initialization pattern, not the field's semantic type.
- `0x00691DB4` loads a 32-bit word from `[object+4]` and extracts bit 1. `0x00697C58` inverts that result with XOR 1 and zero-extends it, yielding a Boolean-like state predicate.
- `0x00697E8C` and `0x00697DAE` both obtain the `+0x10` field and inspect the predicate. Their branches lead to different helper paths: `0x00697E8C` can tail-transfer to `0x006939E4` or `0x00697E68`; `0x00697DAE` can tail-transfer to `0x00693930` or call `0x00697D86`.
- `0x00697E68` calls `0x00697D66`, prepares its arguments, then calls `0x0069703A`. `0x00697D66` uses the same `0x00697C26` / `0x00697C58` state path and branches to `0x00697D24` or `0x00697D44`.
- `0x0067BB54` still computes indexed members from `object + 0x34C + 0x5C*index`, where `index` is loaded from `[object+0x348]`. It passes pairs of payload pointers to `0x00697E8C`,  calls `0x00697DAE`,  and uses `0x0067104C` to load and arithmetic-negate two pointed-to 32-bit values before another `0x00697E8C` call.
- `0x0067B9CC` converts a signed 32-bit integer to float, multiplies by a PC-relative float constant, and returns the float bits. No unit or parameter meaning is assigned.

### Probe29 arithmetic correction

The generated `helper_object_arithmetic` prose in the Probe29 JSON incorrectly included `+0x348` in the computed member pointer. The raw instruction sequence is authoritative: `LDR r0,[r4,#0x348]` loads the index value; `MLA r0,r6,r0,r4` computes `object + 0x5C*index`; `ADD r0,#0x34C` produces the final member address. The correct expression is `object + 0x34C + 0x5C*index`, where `index = *(uint32_t *)(object+0x348)`. The Probe29 JSON narrative string is superseded by this instruction-derived correction.

### Interpretation boundary

The additional edges make the A7S indexed-object path more concrete: it has a lazily populated field, a bit-derived predicate, state-dependent helper branches, pointer-to-float conversion, and separate downstream paths. The trace still does not identify the object class, the meaning of its fields, or the end-to-end command/receiver role. No A7 LIRO setter execution, capture-policy selection, sensor readout, or curtain suppression is established.

Probe29 report: [JSON](../../reports/A7S_A7_ShutterProbe29_20261231_101338/A7S_A7_shutter_probe29.json) · [Markdown](../../reports/A7S_A7_ShutterProbe29_20261231_101338/A7S_A7_shutter_probe29.md) · [Summary](../../reports/A7S_A7_ShutterProbe29_20261231_101338/SUMMARY.txt).

## Probe 30 action — trace the remaining A7S helper leaves

Probe30 follows the next direct callees from the new Probe29 graph: `0x0069703A`, `0x00697D24`, `0x00697D44`, `0x006975F4`,  `0x00696C64`, the lazy-object initializer `0x00697B96`,  object lookup/initialization helpers `0x00691F38`, `0x00691E78`,  and `0x006935D4`,  plus the field helpers `0x00691B60`, `0x00691B68`, `0x00691B84`, `0x00691CC4`,  `0x006920D8`,  `0x00693536`, `0x0069361A`,  and `0x0068E4E2`. It verifies both exact library identities and emits bounded Thumb CFGs, direct calls, branches, and PC-relative literal observations. The objective is to determine what these local helper paths actually read/write before assigning any higher-level meaning.

Probe30 exit criterion: recover bounded disassembly for the remaining direct callees and map their memory effects/edges back to the Probe29 callsites. No runtime, receiver, setter, sensor, or curtain conclusion is inferred.

## Probe 30 result — A7S local helper leaves expose floating-point transforms and object operations (2026-12-31)

Probe30 uploaded at commit `113f29f3debc2db97571f8a59c5c9e8f80f7dff0`, report folder `reports/A7S_A7_ShutterProbe30_20261231_103705/`. Both pinned `libObj.so` identities matched exactly. The report states `read_only: true` and `libraries_modified: false`; 17 new A7S roots were traced.

### Instruction-level findings

- `0x0069703A` performs four single-precision multiply/accumulate updates. It reads coefficient groups from `[r1+0x00..0x2C]`, combines three input scalars supplied through `r3`, `r2`, and a stack argument, then adds the results into four destination floats at `[r0+0x30]`, `+0x34`, `+0x38`, and `+0x3C`.
- `0x00696C64` loads sixteen single-precision values from `r1), iterates over four 16-byte groups from the `r2` input, performs four-component multiply-accumulate operations, writes a 0x40-byte scratch result, and calls `0x00696B32`. This is matrix-like numeric data processing at the instruction level; its domain meaning is unknown.
- `0x006975F4` sums squares from three floating-point inputs, computes a square root when the comparison path requires it, tests the result, and then follows a path through ARM-state stub `0x000E0478`. The stub's imported target is not yet resolved.
- `0x006935D4` obtains two pointer-derived values through PC-relative global references and writes a structured set of fields at offsets `0x00`, `+0x04`, `+0x08`, `+0x0C`, `+0x10`, `+0x14`, `+0x18`, and `+0x1A` of the destination object. This is a concrete initialization pattern, not a recovered type.
- `0x00691B68` preserves the low two bits of a word, ORs in bits from its second argument, and stores the result. `0x00691B84` and `0x006920D8` read a word at object+4 and clear its low two bits before returning it.
- `0x00691CC4` uses an ARM-state stub at `0x000E5DA4` on its null-input diagnostic path. The exact imported target and related message remain open.
- `0x0069361A` reached the 180-instruction limit in Probe30. Its report is explicitly incomplete at that boundary; Probe31 raises the trace budget and separately traces its adjacent/related `0x006937EC` path.

### Interpretation boundary

The A7S local object graph now clearly contains numeric transforms, pointer/bit-field operations, structure initialization and diagnostic/validation paths. These observations help characterize the A7S helper implementation, but they do not prove that the entire graph is a Silent Shutter algorithm. Source-level names, units, class identity and actual runtime invocation remain unknown. No A7 receiver acceptance, A7 LIRO setter execution, capture-policy selection, IMX157 readout, or mechanical-curtain suppression is established.

Probe30 report: [JSON](../../reports/A7S_A7_ShutterProbe30_20261231_103705/A7S_A7_shutter_probe30.json) · [Markdown](../../reports/A7S_A7_ShutterProbe30_20261231_103705/A7S_A7_shutter_probe30.md) · [Summary](../../reports/A7S_A7_ShutterProbe30_20261231_103705/SUMMARY.txt).

## Probe 31 action — complete the capped A7S trace and resolve imported helper stubs

Probe31 expands the A7S roots exposed by Probe30: `0x00693D42`, `0x00691B92`, `0x00691D14`, `0x00691D52`, `0x00696B32`, `0x0068E4FA`, and higher-budget traces for `0x0069361A` and `0x006937EC`. It decodes the ARM-state stubs at `0x000E0478` and `0x000E5DA4`, retaining their PC-relative slot words and any exact `.rel.plt` / dynamic-symbol resolution.

Probe30's control-flow walker did not extract the conditional target operand for Thumb `CBZ` / `CBNZ` instructions, because Capstone places the branch target in the second operand. Probe31 explicitly reads that second operand and queues it as a conditional CFG edge. Its self-test includes synthetic CBZ/CBNZ target checks. This is a tooling coverage correction, not a change to the firmware interpretation.

Probe31 exit criterion: trace the previously capped control-flow path without silently truncating it, enumerate all CBZ/CBNZ targets on the traced paths, map the two ARM stubs to exact dynamic imports where relocation metadata permits, and retain limits/indirect exits when a path remains unresolved. No runtime, receiver, setter, sensor, or curtain conclusion is inferred.

## Probe 31 runner prepared (2026-12-31)

Windows runner: `A7S_A7_ShutterProbe31_AutoUpload_IsolatedWorktree.ps1` (SHA-256 `39433c026bbebd18569c5b176636ba9a381e36a6a4fb1a2e0b38383e43371d9d`; 30,142 bytes). Standalone helper: `A7S_A7_ShutterProbe31.py` (SHA-256 `1026735e7162663fb575a9e10a918643c687923efdc972f960b6743e0bf0022e`; 22,668 bytes). The PowerShell runner embeds the helper byte-for-byte.

Validation in this environment: Python compilation passed; `PROBE31_SELF_TEST PASS`, including explicit second-operand CBZ/CBNZ extraction checks; the embedded helper matches the standalone helper byte-for-byte. The runner captures Git stdout/stderr separately and checks the real Git exit code, avoiding PowerShell's prior NativeCommandError handling of ordinary Git progress. Windows PowerShell parsing and the real-library Capstone trace have not been run here. Store the runner in `_A7_Improvements\tools` and launch it from the actual SonyAFResearch worktree. No firmware/library inputs are modified.
