# Evidence log

Use one entry per claim or discovery. Distinguish manufacturer statements, independent measurements, direct observations, and hypotheses.

## E-001 — α7 II AF improvement claims

- **Claim:** α7 II AF responsiveness is approximately 30% faster and subject tracking approximately 1.5× improved relative to original α7.
- **Source:** Sony α7 II launch announcement (2014-11-26).
- **Evidence type:** Manufacturer claim.
- **Notes:** Sony attributes the improvements to new subject-position detection and motion-prediction algorithms. Sony notes the comparison is based on internal metrics. Do not treat these percentages as expected results for a modified α7.
- **Confidence:** High that Sony made the claim; independent magnitude remains unverified.
- **Reference:** https://sony.mediaroom.com/2014-11-26-Sony-Introduces-the-a7II-the-Worlds-First-Full-Frame-Camera-with-5-Axis-Image-Stabilization

## E-002 — α7 II AF point configuration

- **Claim:** α7 II uses 117 phase-detection points and 25 contrast-detection points.
- **Source:** Sony official specifications and launch announcement.
- **Evidence type:** Manufacturer specification.
- **Confidence:** High.
- **Reference:** https://www.sony.com/electronics/support/e-mount-body/ilce-7m2/specifications

## E-003 — α7 III AF point configuration

- **Claim:** α7 III specifies 693 phase-detection points and 425 contrast-detection points in full-frame mode.
- **Source:** Sony official specifications.
- **Evidence type:** Manufacturer specification.
- **Confidence:** High.
- **Reference:** https://www.sony.com/electronics/support/e-mount-body-ilce-7-series/ilce-7m3/specifications


## E-004 — Original ILCE-7 registers LIRO command 0x40E3

- **Claim:** The original ILCE-7 3.20 `av-cam.bin` contains a structurally valid LIRO dispatch row for command `0x40E3`, with flags and padding both zero, and handler pointer `0x43784C61`.
- **Evidence type:** Direct static analysis of the locally extracted firmware image. Nine header pointers independently validate image base `0x43541000`; the command's neighboring rows form a coherent dispatch sequence and their handler pointers resolve into the image.
- **Confidence:** High for the existence and structure of the dispatch entry. Runtime reachability has not been demonstrated.
- **Reference:** [ILCE-7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md); local A7 `av-cam.bin` SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`.

## E-005 — Original ILCE-7 LIRO handler writes the command byte to an A7-specific state offset

- **Claim:** Handler code at image VA `0x43784C60` reads a byte from the incoming payload at `r0 + 8`, returns success value `1`, and stores the byte at `[r3, #0x220]`. The corresponding A7S handler uses offset `0x250`.
- **Evidence type:** Thumb instruction bytes from Probe 3; instruction structure is identical apart from the store displacement and PC-relative literal. Probe 4 Capstone output independently decodes the A7 store as `STR.W r2, [r3, #0x220]` and the A7S store as `STR.W r2, [r3, #0x250]`.
- **Confidence:** High for setter behavior and differing field offsets. The identity of downstream readers and the capture semantics remain unverified.
- **Reference:** [ILCE-7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md); Probe 3/4 local reports.

## E-006 — Probe 4 generated broad state-displacement candidates, not confirmed consumers

- **Claim:** Capstone decoded 131 A7S immediate load/store candidates at displacement `+0x250` and 111 A7 candidates at `+0x220`.
- **Evidence type:** Automated static scan of Thumb-2 instruction encodings in the validated images.
- **Qualification:** These are broad candidates; the same displacements occur in unrelated objects and stack frames. The counts are not consumer counts and do not prove that the loaded/stored value is the Silent Shutter setting.
- **Additional lead:** A7S hits at `0x437B6F70` and `0x43813E90` load `+0x250` and call converter `0x4379EC04`, aligning with the public A7S trace. No corresponding A7 converter or equivalent has yet been confirmed.
- **Confidence:** High for decoded instructions and counts; A7 consumer mapping remains open.
- **Reference:** Probe 4 output and [public A7S execution trace](https://github.com/nicolvus/a6000-fw-decomp/blob/main/work/claude/a7s_silent_execution_trace.md).


## E-007 — Probe 5 independently reproduces the A7S converter-to-capture-state path, but not an A7 equivalent

- **Claim:** In A7S, code at `0x43813E90` loads `[r3,#0x250]`, calls converter `0x4379EC04`, compares the result with 2, writes it to capture-state `+0x78C`, and sets capture-state `+0x748=1` for type 2. This matches the published A7S sequence. The base object remains indirectly loaded (`r3 = [r5]`), so its identity with the LIRO setter-derived state block is not independently proven by Probe 5.
- **Evidence type:** Direct Capstone disassembly from the hash-verified A7S 3.20 image, included in the automatically uploaded Probe 5 JSON.
- **A7 result:** No one of the 111 A7 `+0x220` candidates in Probe 5's scan windows displayed this same load/call/`cmp #2`/capture-state-store pattern. Some high-ranked matches were identified as vtable dispatches. Byte-read candidates at `0x43834744` and `0x437AB48A` remain unresolved because the base-register object provenance is not established.
- **Qualification:** This rules out only the directly visible pattern in the scanned windows. An A7 implementation with different offsets, object layout, conversion structure, or indirect access remains possible.
- **Confidence:** High for the A7S instruction sequence and reported A7 candidate counts; no A7 silent-shutter consumer has been confirmed.
- **Reference:** [Probe 5 JSON](../reports/A7S_A7_ShutterProbe5_20261230_095852/A7S_A7_shutter_probe5.json), [Probe 5 report](../reports/A7S_A7_ShutterProbe5_20261230_095852/A7S_A7_shutter_probe5.md), and [ILCE-7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).


## E-008 — Probe 6 identifies an A7 five-record lookup and structure-copy candidate at the +0x220 displacement

- **Claim:** A7 code at `0x43834744` loads a byte from a stack-argument-supplied record array at offset `+0x220`, compares it to another object's byte, and repeats over five records separated by `0x18`. The argument pointer has not yet been resolved to the LIRO setter block, so this may be an unrelated lookup table or could expose the setter field if the caller passes the setter's state block.
- **Additional lead:** At `0x437AB48A`, A7 code loads `[r4,#0x220]` and stores the byte to `[fp,#0x1B8]` while surrounding instructions copy multiple fields and arrays between structures. The containing function and source/destination pointer identities remain unresolved.
- **Qualification:** These are decoded reads and value propagation, not confirmed Silent Shutter consumers. Probe 7 must recover callers and pointer origins before interpreting either path.
- **Evidence type:** Direct Capstone static disassembly and heuristic register slicing from the hash-verified Probe 6 report.
- **Confidence:** High for the instructions; low for attribution to the LIRO state field.
- **Reference:** [Probe 6 JSON](../reports/A7S_A7_ShutterProbe6_20261230_102046/A7S_A7_shutter_probe6.json), [Probe 6 report](../reports/A7S_A7_ShutterProbe6_20261230_102046/A7S_A7_shutter_probe6.md), and [ILCE-7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).


## E-009 — Probe 7 shows all five direct A7 lookup callers forward their incoming r3 parameter

- **Claim:** The five direct `BL` callers of A7 function `0x43834728` place the caller's incoming `r3` value in the callee's seventh-argument stack slot (`call-SP+8`). The forwarding occurs through `r5` or `r6` in the recovered caller functions.
- **Evidence type:** Direct Capstone disassembly plus heuristic stack-delta and register-origin tracing in the uploaded Probe 7 report.
- **Qualification:** The upstream value of that incoming `r3` argument is still unknown. No caller has yet been shown to pass the setter-derived state block `0x43E2CA2C`. This is evidence of argument forwarding, not yet evidence that the Silent Shutter setting is consumed.
- **Confidence:** High for the visible stores and register moves at the five call sites; unresolved for upstream pointer identity.
- **Reference:** [Probe 7 JSON](../reports/A7S_A7_ShutterProbe7_20261230_102754/A7S_A7_shutter_probe7.json), [Probe 7 report](../reports/A7S_A7_ShutterProbe7_20261230_102754/A7S_A7_shutter_probe7.md), and [ILCE-7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).

## E-010 — Probe 8 finds indirect-reference candidates but no direct callers above the five A7 wrappers

- **Claim:** Probe 8 finds zero direct Thumb BL/BLX callers to each of the five wrapper functions from Probe 7. It also finds four raw Thumb-tagged function-pointer words referencing four wrapper addresses, at image VAs `0x43F73378`, `0x43F733A8`, `0x43F73440`, and `0x43F88C6C`. No raw pointer reference to the setter-derived A7 state block `0x43E2CA2C` or field `0x43E2CC4C` was found.
- **Evidence type:** Direct raw-word scan and Thumb BL/BLX scan over the hash-verified A7 3.20 `av-cam.bin`; report generated with Python 3.15.2 and Capstone 5.0.7.
- **Qualification:** The four function-pointer words may be vtable, callback, or registration entries, but the table structure and invocation sites are not yet established. Zero direct callers does not exclude virtual dispatch, indirect calls, callbacks, tail calls, computed addresses, or copied objects. No Silent Shutter state consumer is confirmed.
- **Confidence:** High for the raw-word occurrences and the scan's zero direct-call result; unresolved for their runtime meaning.
- **Reference:** [Probe 8 JSON](../reports/A7S_A7_ShutterProbe8_20261230_105203/A7S_A7_shutter_probe8.json), [Probe 8 report](../reports/A7S_A7_ShutterProbe8_20261230_105203/A7S_A7_shutter_probe8.md), and [ILCE-7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).

## E-011 — Probe 9 maps four wrapper references into structured-looking data neighbourhoods, but no code xrefs resolve

- **Claim:** Probe 9 confirms four Thumb-tagged data words targeting A7 wrapper functions at VAs `0x43F73378`, `0x43F733A8`, `0x43F73440`, and `0x43F88C6C`. It also records adjacent pointer clusters, including 17 consecutive image-pointer words at `0x43F73328..0x43F7336C` and five Thumb-tagged words at `0x43F733B8..0x43F733CC`. The current scan reports zero raw references to candidate slot/base addresses, zero supported LDR-literal/ADR code xrefs, and consequently zero indirect BLX calls in recovered xref contexts.
- **Evidence type:** Direct raw-word scan and Capstone Thumb instruction-window scan over the hash-verified A7 3.20 `av-cam.bin`.
- **Qualification:** Pointer clusters are not proven vtables or active callback tables; many values are pointers to data. The xref search covers only selected LDR-literal/ADR encodings and code windows derived from those xrefs. It does not exclude MOVW/MOVT, GOT-relative, object-relative, or computed references. Probe 9's wrapper disassembly shows PC-relative literal loads followed by PC-base additions and register-offset loads, which motivate a more complete local dataflow trace. No Silent Shutter state consumer is confirmed.
- **Confidence:** High for the raw pointer-word locations and the decoded instruction patterns; unresolved for object/table meaning and runtime dispatch.
- **Reference:** [Probe 9 JSON](../reports/A7S_A7_ShutterProbe9_20261230_110111/A7S_A7_shutter_probe9.json), [Probe 9 report](../reports/A7S_A7_ShutterProbe9_20261230_110111/A7S_A7_shutter_probe9.md), and [ILCE-7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).

## E-012 — Probe 10 v1 dataflow output is invalid due three helper defects; corrected tracer prepared

- **Claim:** Probe 10 v1 completed and its report was uploaded, but its wrapper-local analysis output is invalid. The helper failed to resolve PC as a source operand for `ADD Rd,PC`, masked negative SP offsets to unsigned 32-bit values, and used addition rather than subtraction in its three-operand SUB form.
- **Directly retained observations:** Probe 10 v1's exact A7/A7S firmware identities, four wrapper pointer references, and raw data-window dumps are unaffected by these defects.
- **Corrective evidence:** The Probe 10 Fixed helper passes Python syntax compilation and synthetic tests that execute its actual local tracer over a constructed Thumb instruction sequence. The tests verify a PC-relative base, an indexed memory read, signed SP tracking, stack spill/reload, incoming stack-argument labelling, and a tracked register-indirect call.
- **Qualification:** No corrected scan against the actual firmware has yet been run. The PC-relative base calculations derived from v1's literal values are arithmetic checks only; semantic object identity and runtime reachability remain open.
- **Confidence:** High for the identified helper defects and regression tests; no new A7 Silent Shutter consumer is confirmed.
- **Reference:** [Probe 10 v1 JSON](../reports/A7S_A7_ShutterProbe10_20261230_111012/A7S_A7_shutter_probe10.json), [Probe 10 Fixed preparation record](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md). Arm PC-relative semantics: [Armv7-M Architecture Reference Manual, A4.2.2 / A7.7.4](https://documentation-service.arm.com/static/606dc36485368c4c2b1bf62f?lang=en#page=192).


## E-013 — Probe 10 Fixed resolves wrapper-local PC-relative bases and selected static object reads, but no Silent Shutter state access

- **Claim:** Four A7 wrappers (`0x437BB984`, `0x437BC0C8`, `0x43846310`, `0x43846B80`) independently compute the same base `0x43F9AABE` and perform a register-indexed read at `0x43F9AEBE`, whose stored word is `0xC21443F1`. A fifth wrapper (`0x437BBC78`) computes base `0x43F9AAC0` and resolves indexed reads to static words `0x43EEEFB8`, `0x43DB6BA8`, and `0x43EEC214`, then reads several fields in those objects.
- **Evidence type:** Corrected single-pass Thumb instruction/dataflow trace over the hash-verified A7 3.20 image. The report also includes an A7S comparison trace at `0x43813D90`.
- **Qualification:** These are address/data-flow observations, not semantic object identities. `0xC21443F1`, `0x36F843B1`, and `0x355843F4` are outside the static firmware image and remain unresolved. No register-indirect `BLX` was found in the five A7 wrapper windows, and no direct access to the A7 setter-derived block `0x43E2CA2C` or field `0x43E2CC4C` was resolved. The A7S control trace does not establish a Silent Shutter consumer either.
- **Confidence:** High for the decoded instructions and arithmetic under the corrected tracer; unresolved for ownership, live invocation, object meaning, and Silent Shutter relevance.
- **Reference:** [Probe 10 Fixed JSON](../reports/A7S_A7_ShutterProbe10_Fixed_20261230_111901/A7S_A7_shutter_probe10_fixed.json), [Probe 10 Fixed report](../reports/A7S_A7_ShutterProbe10_Fixed_20261230_111901/A7S_A7_shutter_probe10_fixed.md), and [ILCE-7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).


## E-014 — Probe 11 finds a candidate initializer store to 0x43F9AABE and a pointer-rich adjacent structure

- **Claim:** Probe 11 identifies a same-register MOVW/MOVT candidate constructing `0x43F9AABE` in `lr` at `0x439F1400`/`0x439F1408`; the nearby instruction sequence sets `r8=1` and stores a byte through `lr` at `0x439F1418`. The region at `0x43F9AAC0` begins with an 8-byte header-like area followed by many in-image address words from `0x43F9AAC8`. The raw value `0x43F9AAC0` appears once at `0x43F9F060`.
- **Evidence type:** Full-image halfword pattern scan, raw 32-bit word scan, and bounded Thumb disassembly/data-window extraction over the hash-verified A7 3.20 image.
- **Qualification:** MOVW/MOVT pairing and its nearby store are strong static leads, but the scanner traverses data and code without a complete CFG. The branch at `0x439F13F0` appears to target `0x439F13FE`, yet function boundaries, callers, and execution context remain to be verified. The pointer-rich area may be a dispatch/registration structure but is not proven to be a vtable. The unaligned read at `0x43F9AEBE` yields `0xC21443F1`; the adjacent aligned address `0x43F9AEC0` contains `0x43EEC214`. Neither has been connected to the Silent Shutter state field. No raw reference to `0x43E2CA2C` or `0x43E2CC4C` was found.
- **Confidence:** High for the bytes, address arithmetic, raw occurrences, and decoded instructions; moderate for treating the sequence as executable initializer code; unresolved for object/table identity and Silent Shutter relevance.
- **Reference:** [Probe 11 JSON](../reports/A7S_A7_ShutterProbe11_20261230_114151/A7S_A7_shutter_probe11.json), [Probe 11 report](../reports/A7S_A7_ShutterProbe11_20261230_114151/A7S_A7_shutter_probe11.md), and [ILCE-7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).


## E-015 — Probe 12 shows the candidate 0x43F9AABE store is bypassed from the normal function entry

- **Claim:** Function candidate `0x439F13B0` has a valid `PUSH.W` prologue, then sets `r5=0` with `MOVW` at `0x439F13B6` and `MOVT` at `0x439F13BC`. It compares `r5` with zero at `0x439F13C2` and branches to `0x439F1620` at `0x439F13C4`. The byte store at `0x439F1418` lies on the fallthrough path beginning at `0x439F13C8`, which is bypassed when entering through `0x439F13B0`. Two direct BL callers to the function entry were found at `0x439B2CAC` and `0x439DC068`.
- **Evidence type:** Direct Thumb disassembly and direct BL scan from Probe 12 over the hash-verified A7 3.20 image.
- **Qualification:** This establishes the branch result from the normal entry under the decoded constant values; it does not exclude an alternate direct branch, callback, computed entry, or indirect call into the interior. Probe 13 will search for such alternate entries. The bytes at `0x439F1418` are a real STRB instruction encoding, but it is not established as an executed initialization write. The nearby structure and its lone LDR-literal xref candidate also remain unattributed.
- **Confidence:** High for the function-entry instructions, constant-zero comparison, branch target and two direct BL callsites; unresolved for alternate interior entry and runtime behavior.
- **Reference:** [Probe 12 JSON](../reports/A7S_A7_ShutterProbe12_20261230_114803/A7S_A7_shutter_probe12.json), [Probe 12 report](../reports/A7S_A7_ShutterProbe12_20261230_114803/A7S_A7_shutter_probe12.md), and [Probe 13 report plan](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).


## E-016 — Probe 13 reveals an internal conditional path into the 0x43F9AABE initialization block

- **Claim:** The Probe 12 / Probe 13 conclusion that the `0x439F1418` store is unreachable from the normal function entry was incorrect. Although `BEQ.W` at `0x439F13C4` bypasses linear fall-through, its destination path at `0x439F1620` loads and increments a counter at `0x43EDE784`, then branches at `0x439F162E` to `0x439F13F0`. The `CBZ r6` at `0x439F13F0` reaches `0x439F13FE` when the prior counter value is zero. That path contains the MOVW/MOVT construction of `0x43F9AABE` and the byte store at `0x439F1418`. At the end, `r5=0` makes the `CBZ r5` at `0x439F1602` branch to `0x439F1630`, which increments the counter and exits.
- **Evidence type:** Probe 13 Capstone disassembly and its decoded internal branch edges on the hash-verified A7 3.20 image. The decisive edges are `0x439F162E -> 0x439F13F0`, `0x439F13F0 -> 0x439F13FE` (conditional on `r6==0`), and `0x439F1602 -> 0x439F1630` (conditional on `r5==0`, which is statically established).
- **Correction / qualification:** E-015 remains valid only as a statement that the *linear fall-through* from `0x439F13C8` is bypassed. It did not account for the internal branch from `0x439F162E` back to `0x439F13F0`. The byte store is statically conditionally reachable from the normal entry if the prior value at `0x43EDE784` is zero. Its initial runtime value and actual invocation are not yet established. The separate branch-pattern hit at `0x439F1694 -> 0x439F1440` needs source-code/reachability validation. No Silent Shutter setter-field consumer is established.
- **Confidence:** High for the decoded control-flow edges and conditional reachability; unresolved for initial counter state, runtime execution, initialization object's identity, and Silent Shutter relevance.
- **Reference:** [Probe 13 JSON](../reports/A7S_A7_ShutterProbe13_20261230_123004/A7S_A7_shutter_probe13.json), [Probe 13 Markdown](../reports/A7S_A7_ShutterProbe13_20261230_123004/A7S_A7_shutter_probe13.md), and [reachability correction](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).


## E-017 — Probe 14 shows a zero-filled guard-counter candidate and rejects the 0x439F1694 branch hit

- **Claim:** Probe 14 maps the guard/counter address `0x43EDE784` to file offset `0x0099D784`; the reported surrounding `0xC0)-byte raw-image window is zero-filled. MOVW/MOVT pairs construct this address at `0x439F13C8/0x439F13CE`, `0x439F1620/0x439F1624`, `0x439F16B0/0x439F16B8`, and `0x439F170C/0x439F1710`. The apparent external branch pattern at `0x439F1694` is not accepted as code: the aligned words at `0x439F1694/1698/169C` are `0x43EDE6D4`, `0x43EDE620`, and `0x43EDE4DC`, all in-image aligned addresses, immediately before a plausible routine prologue at `0x439F16A0`. The static byte at `0x43F9AABE` is already `1` in the raw image.
- **Evidence type:** Probe 14 Capstone disassembly, exact file-offset mapping, raw byte windows, and halfword-aligned MOVW/MOVT candidate scan over the hash-verified A7 3.20 image.
- **Qualification:** A zero-filled image window does not by itself prove startup initialization or the runtime value of the counter. MOVW/MOVT candidates are instruction-pattern leads that require context; the nearby routine at `0x439F16A0` has its own constant-zero branch which skips its linear fall-through. The three aligned words strongly resemble a data/literal pool rather than executable branches, but their owning section is not independently identified. The `0x43F9AABE` byte's role is unknown. The helper functions look like generic structure/object initialization and cleanup, but their domain-specific purpose is unresolved. No Silent Shutter setter-field consumer is established.
- **Confidence:** High for the raw bytes, addresses, decoded local instructions, and the rejection of `0x439F1694` as a branch edge; unresolved for global-variable semantics, initialization timing, helper identities, and Silent Shutter relevance.
- **Reference:** [Probe 14 JSON](../reports/A7S_A7_ShutterProbe14_20261230_124650/A7S_A7_shutter_probe14.json), [Probe 14 Markdown](../reports/A7S_A7_ShutterProbe14_20261230_124650/A7S_A7_shutter_probe14.md), and [A7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).


## E-018 — Probe 15 identifies an atomic counter/lifecycle cluster but no Silent Shutter connection

- **Claim:** Main routine `0x439F13B0` atomically increments dword `0x43EDE784` and branches into its initialization block when the prior count is zero. Its initialization path writes byte value 1 to `0x43F9AABE`, builds several global structures, and later increments the counter again through the statically taken `CBZ r5` path to `0x439F1630`. Neighbor routine `0x439F16A0` forces `r3=0), so its normal-entry `CBZ` reaches `0x439F170C`, a simple decrement/store/return path. Its adjacent linear block contains a separate atomic decrement and conditional cleanup sequence, but normal entry bypasses that block.
- **Evidence type:** Probe 15 Capstone disassembly, decoded control-flow candidates, exact address/file-offset mapping, MOVW/MOVT reconstruction, and raw 32-bit reference scans over the hash-verified A7 3.20 image.
- **Qualification:** The counter's name, owner, initial runtime value, and exact synchronization/lifetime semantics are not established. The zero-filled static bytes do not establish the runtime value after loader initialization. Probe 15's direct caller list confirms two BL callers to `0x439F13B0`, but does not establish a caller to `0x439F16A0`. The byte at `0x43F9AABE` is already 1 in the static image and its meaning is unknown. The helper patterns are consistent with generic structure/object lifecycle operations, not a proven domain-specific subsystem. No raw references to A7 setter block `0x43E2CA2C` or field `0x43E2CC4C` were found; indirect/computed consumers remain possible.
- **Confidence:** High for the decoded instructions, constant-branch results, and image bytes; moderate for describing the cluster as counter/lifecycle infrastructure; unresolved for ownership and any relation to capture.
- **Reference:** [Probe 15 JSON](../reports/A7S_A7_ShutterProbe15_20261230_144121/A7S_A7_shutter_probe15.json), [Probe 15 Markdown](../reports/A7S_A7_ShutterProbe15_20261230_144121/A7S_A7_shutter_probe15.md), and [A7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).


## E-019 — Probe 16 confirms relocation-backed A7 Silent Shutter application metadata; code sweep inconclusive

- **Claim:** Hash-verified A7 and A7S `libObj.so` contain matching Silent Shutter application-layer identifiers. In both, `MSGID_SET_SILENT_SHUTTER_MODE_CMD` has a relocation-backed `.data.rel.ro` pointer; `VALUEID_SILENT_SHUTTER_ON/OFF` have consecutive relocation-backed pointer slots; and three consecutive relocation slots point to the Silent Shutter parameter name / SET-ACT diagnostic substrings. Both also contain the mangled class-name string `N7CamUser28SequenceSetSilentShutterModeE`, sequence/action strings, and `SetSilentShutterModeForLiro NON SUPPORTED MsgID` diagnostic text. The A7 locations are documented in the Probe 16 section of the capture research record and have A7S analogues.
- **Evidence type:** Probe 16 ELF32/ARM section and relocation parsing, string-neighborhood extraction, raw pointer references in allocated sections, and exact SHA-256 identity checks for both `libObj.so` files.
- **Qualification:** Relocation-backed metadata shows that these string identifiers are part of static application metadata; it does not identify the owning C++/Qt structure type or prove the sequence is invoked. The LIRO `NON SUPPORTED MsgID` diagnostic may describe an error branch, an alternate message path, or unused code; its reachability is not established. No matching ELF symbol names were recovered. **The reported zero executable code xrefs are invalid as a negative finding:** the Probe 16 Capstone loop stopped at the first undecodable unit because skip-data was not enabled, and its reported `.text` instruction counts (212 Thumb / 2 ARM in A7; 208 Thumb / 2 ARM in A7S) cover only a tiny fraction of the executable sections.
- **Confidence:** High for file identities, section locations, raw pointer values, and relocation records; high that the metadata footprint is present in both libraries; unresolved for dispatch, error-branch reachability, and capture-policy linkage.
- **Reference:** [Probe 16 JSON](../reports/A7S_A7_ShutterProbe16_20261230_150009/A7S_A7_shutter_probe16.json), [Probe 16 Markdown](../reports/A7S_A7_ShutterProbe16_20261230_150009/A7S_A7_shutter_probe16.md), and [A7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).


## E-020 — Probe 17 confirms matching C++ sequence RTTI and ordered Silent Shutter metadata

- **Claim:** Probe 17's corrected Capstone scan enabled skip-data and traversed both ELF executable sections in ARM and Thumb candidate modes. It found zero exact LDR-literal, ADR, or MOVW/MOVT candidates to the selected Silent Shutter string and relocation-slot targets. The same report confirms ordered relocation-backed data groups in both libraries: command ID followed by its CMP ID; parameter name followed by SET and ACT entries; and adjacent OFF/ON value IDs. The mangled class name `N7CamUser28SequenceSetSilentShutterModeE` is referenced from `.data.rel.ro`; the immediately preceding typeinfo vptr field carries relocation symbol `_ZTVN10__cxxabiv120__si_class_type_infoE`, consistent with a C++ single-inheritance RTTI record. The A7 record begins at `0x013D0700`, and A7S at `0x00EEE770`.
- **Evidence type:** Probe 17 exact-hash ELF32/ARM scan; Capstone skip-data sweep with per-section instruction/skip counts; relocation-backed `.data.rel.ro` neighborhoods; and the class-name pointer plus RTTI vptr relocation.
- **Qualification:** ARM and Thumb counts are independent candidate passes over the same executable bytes, not unique instruction counts. The zero-hit scan excludes only the literal/ADR/MOVW-MOVT forms searched; indirect calls, computed addresses, copied metadata, and runtime registration remain possible. The RTTI shape identifies a single-inheritance typeinfo object, but the base typeinfo target and associated vtable/methods are not yet established. Neither class presence nor metadata presence proves invocation, successful LIRO conversion, or a sensor/capture-policy effect.
- **Confidence:** High for the scanned-byte/decoder counts, zero matches for the tested direct-reference patterns, relocation-slot contents, and RTTI-vptr identification; unresolved for class instantiation, virtual dispatch, the LIRO diagnostic branch, and capture-policy linkage.
- **Reference:** [Probe 17 JSON](../reports/A7S_A7_ShutterProbe17_20261230_151251/A7S_A7_shutter_probe17.json), [Probe 17 Markdown](../reports/A7S_A7_ShutterProbe17_20261230_151251/A7S_A7_shutter_probe17.md), and [A7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).

## E-021 — Probe 18 resolves the Silent Shutter sequence RTTI/vtable and finds an adjacent 0x40E3 call candidate

- **Claim:** Exact-hash-matched A7 and A7S `libObj.so` files contain structurally plausible Itanium ABI RTTI and four-entry vtables for `N7CamUser28SequenceSetSilentShutterModeE`. Both RTTI records identify `N3SFW12SequenceBaseE` as the base class. The A7 vtable address point is `0x013D06F0` and its entries target `0x00CBC64C/0x00CBC670/0x00CBC644/0x00CBC63C`; the A7S address point is `0x00EEE760` and its entries target `0x0093A040/0x0093A064/0x0093A038/0x0093A030`. In adjacent A7S code beginning at `0x0093A078`, instruction `0x0093A0BC` loads immediate `0x40E3` into `r0`, and `0x0093A0C0` directly calls `0x009334FC`. The immediate matches the A7 LIRO Silent Shutter command ID `0x40E3`.
- **Evidence type:** Probe 18 exact file size/SHA-256 checks; ELF32/ARM `.data.rel.ro` relocation parsing; Itanium ABI single-inheritance typeinfo/base-chain resolution; four relocation-backed vtable slots per library; bounded Thumb disassembly and direct-call decoding.
- **Qualification:** Vtable structure and base-type identity are strongly supported by relocation layout, but individual source-level virtual method names are not recovered. The `0x0093A078` routine is adjacent to, not symbolically proven to be owned by, the Silent Shutter class. `0x009334FC` is an unidentified helper. The matching `0x40E3` immediate is a strong command-argument candidate, but its runtime meaning, helper behavior, LIRO acceptance, corresponding A7 path, and any downstream capture-policy effect are not yet established. Probe 18's 48-instruction prefix at A7 `0x00CBC684` ended at `0x00CBC6BA` and is insufficient to exclude a later A7 command-ID construction.
- **Confidence:** High for the RTTI names/base, relocation-backed vtable slot addresses, decoded instruction bytes, immediate value, and direct call target; moderate for associating the adjacent A7S routine with the sequence implementation; unresolved for dispatch success and shutter/capture effect.
- **Reference:** [Probe 18 JSON](../reports/A7S_A7_ShutterProbe18_20261230_152929/A7S_A7_shutter_probe18.json), [Probe 18 Markdown](../reports/A7S_A7_ShutterProbe18_20261230_152929/A7S_A7_shutter_probe18.md), and [A7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).
## E-022 — Probe 19 traces A7S command 0x40E3 into a generic table-driven message dispatcher

- **Claim:** In the A7S libObj.so, the sequence-adjacent routine candidate at `0x0093A078` loads immediate `0x40E3` into r0 at `0x0093A0BC` and calls `0x009334FC` at `0x0093A0C0`. The helper retains the command ID in r6 and routes values from the `0x4000..0x40FF` range through `TBH [pc,r2,lsl#1]` at `0x00933702`, where the index for `0x40E3` is `0xE3`. The helper's case stubs load a candidate function pointer from `[r4,r2]` and converge on an indirect `BLX r5` call, guarded by a null check. The corresponding A7 candidate CFG at `0x00CBC684` has 67 decoded instructions and no `MOVW #0x40E3` hit in that bounded region.
- **Evidence type:** Probe 19 verified A7/A7S library sizes and SHA-256 identities; Thumb CFG traversal; immediate-value inspection; PC-relative literal reference recovery; branch-table dispatcher disassembly; direct-call/branch inventory.
- **Qualification:** The `0x40E3` TBH table entry at index `0xE3` was not read in Probe 19, and the selected case, function-pointer slot, relocation, and handler code remain unresolved. The dispatcher is generic; merely entering its `0x4000..0x40FF` table path does not prove a handler exists or accepts this command. A null function pointer bypasses the indirect call. The candidate caller start is adjacent to sequence vtable code but lacks a symbol/debug function boundary. The A7 no-hit result applies only to the 67-instruction bounded CFG, not to the full A7 .text section. The NON SUPPORTED MsgID diagnostic has not been linked to an executed branch.
- **Confidence:** High for the decoded immediate/callsite, helper comparison sequence, TBH dispatch structure, and bounded A7 no-hit; unresolved for the `0xE3` table content, actual handler pointer, runtime dispatch, and capture-policy effect.
- **Reference:** [Probe 19 JSON](../reports/A7S_A7_ShutterProbe19_20261230_154230/A7S_A7_shutter_probe19.json), [Probe 19 Markdown](../reports/A7S_A7_ShutterProbe19_20261230_154230/A7S_A7_shutter_probe19.md), and [A7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).
## E-023 — Probe 20 resolves a non-null A7S 0x40E3 handler and finds matching A7 code candidates

- **Claim:** In A7S libObj.so, the Thumb TBH at `0x00933702` maps command `0x40E3` to table index `0xE3`, halfword `0x0565` at slot `0x009338CC`, and branch target `0x009341D0`. The case stub loads offset `0x531C`, yielding pointer slot `0x00F0042C` in `.got`. The raw pointer is `0x00918951` (Thumb target `0x00918950` in `.text`), and relocation type 23 exists at that slot. The selected handler has a conditional record-writing path that writes `0x05` at offset 0, `0xE3` at offset +2, `0x40` at offset +3, and the third dispatched argument's four bytes at offsets +4..+7. Separately, whole-section scans find A7 Thumb `MOVW #0x40E3` candidates at `0x00CBC784`, `0x00D28B90`, and `0x00D5EDB8`; A7S Thumb candidates at `0x0093A0BC`, `0x009A2FAE`, and `0x009D4100`.
- **Evidence type:** Probe 20 exact library size/SHA-256 verification; full .text Capstone ARM/Thumb skip-data scans; correct Thumb TBH PC/table arithmetic and neighboring halfword checks; PC-relative dispatch-base and case-stub-literal reconstruction; GOT slot raw pointer and relocation lookup; bounded Thumb CFG of the selected handler.
- **Qualification:** The handler's record-write path is conditional on unresolved type/metadata checks (helper return values `0x768E` or `0x75E6`); their names are unknown. This supports a message serialization role, not successful camera command acceptance or capture-policy behavior. Relocation type 23 may cause runtime rebasing; the raw static GOT pointer is not a runtime observation. The A7 immediate hits are still whole-section candidates until their local code contexts/CFGs are inspected. Probe 20 found no A7 Thumb dispatcher with the exact `0x4000/0xFF` + TBH fingerprint, not proof of no A7 dispatcher by another design. The A7 ARM-mode hit at `0x00B81D4C` and A7S ARM-mode hit at `0x005369A0` are unvalidated `movwlo` candidates.
- **Confidence:** High for the A7S selected table slot, static non-null function-pointer value, relocation presence, decoded handler instructions, and whole-section command-immediate locations; moderate for interpreting the conditional byte sequence as command-record serialization; unresolved for A7 hit ownership, runtime dispatch, next-layer acceptance, and capture-policy linkage.
- **Reference:** [Probe 20 JSON](../reports/A7S_A7_ShutterProbe20_20261230_160524/A7S_A7_shutter_probe20.json), [Probe 20 Markdown](../reports/A7S_A7_ShutterProbe20_20261230_160524/A7S_A7_shutter_probe20.md), and [A7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).
## E-024 — Probe 21 shows matching A7/A7S command-call argument setup

- **Claim:** The A7 Thumb path from candidate entry `0x00CBC740` reaches command construction `0x00CBC784` and calls `0x00CB51A8` at `0x00CBC788`. Immediately before the call, it sets r0 to `0x40E3`, r1 to `[r4,#0x18]`, r2 to local pointer `r7+4`, and r3 to `[r4,#0x10]`. The A7S sequence-adjacent path similarly sets r0 to `0x40E3`, r1 to `[r4,#0x18]`, r2 to `r7+4`, and r3 to `[r4,#0x10]` before calling `0x009334FC` at `0x0093A0C0`. Corresponding bulk command-family sites call the same respective helpers: A7 `0x00D5EDBC -> 0x00CB51A8`, A7S `0x009D4104 -> 0x009334FC`. Separate metadata-registration-looking sites place `0x40E3` in r2 and `0x768E` in r3 before calling A7 `0x00D2742C` and A7S `0x009A1880`.
- **Evidence type:** Probe 21 exact-hash ELF verification; full-section ARM/Thumb skip-data instruction scans; instruction windows around all `MOVW #0x40E3` candidates; A7/A7S local Thumb CFG candidate tracing; direct callsite and register-preparation instruction sequences.
- **Qualification:** The starts `0x00CBC740` and `0x0093A078` are heuristic stripped-code entry candidates, not recovered source symbols/DWARF boundaries. The BL/BLX grouping bug in Probe 21's CFG builder can cause calls to be inventoried as branch edges and can inflate CFG counts with callee code. The local sequential path from `0x00CBC740` through `0x00CBC788` still establishes the A7 immediate/callsite and matching argument preparation. Probe 22 corrects the intraprocedural CFG handling. A7 helper `0x00CB51A8` and A7S helper `0x009334FC` have not yet been proven equivalent. The metadata helpers are distinct from the dispatch helpers. No successful message acceptance or capture-policy effect is shown.
- **Confidence:** High for the instruction bytes, local command-ID construction, direct call targets, and visible argument-register setup; moderate for associating the candidate sequence starts with the same class/method role; unresolved for helper equivalence, handler semantics in A7, runtime invocation, and capture-policy linkage.
- **Reference:** [Probe 21 JSON](../reports/A7S_A7_ShutterProbe21_20261230_162346/A7S_A7_shutter_probe21.json), [Probe 21 Markdown](../reports/A7S_A7_ShutterProbe21_20261230_162346/A7S_A7_shutter_probe21.md), and [A7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).
## E-025 — Probe 22 resolves the A7 0x40E3 TBH case and computes its indexed handler slot

- **Claim:** A7 helper `0x00CB51A8` contains a second Thumb TBH at `0x00CB53B0` that subtracts `0x4000` and accepts indexes through `0xF6`. Command `0x40E3` maps to index `0xE3`, table slot `0x00CB557A`, halfword `0x0569`, and branch target `0x00CB5E86`. The selected stub loads offset `0x78E4` and executes `LDR r6,[r5,r2]` before the shared `BLX r6` at `0x00CB5F02`. The r5 dispatch base is calculated from literal word `0x007274AA` plus PC value `0x00CB51BE` (the 16-bit Thumb ADD PC value, instruction address +4), giving base candidate `0x013DC668` and indexed pointer-slot candidate `0x013E3F4C`. Corresponding A7S path is resolved to populated relocation-backed GOT slot `0x00F0042C` and handler `0x00918950`.
- **Evidence type:** Probe 22 exact A7/A7S library identity checks; A7/A7S Thumb CFGs; TBH table extraction and neighboring entry validation; PC-relative literal inspection; dispatcher register data-flow; calculation of the A7 base/slot candidate. The existing A7S pointer slot/relocation is cross-checked against Probe 20.
- **Qualification:** Probe 22's pointer resolver only recognized r4 as the dispatch base; A7 uses r5. It therefore did not read the raw word or relocation at candidate slot `0x013E3F4C`. The candidate is in a range not covered by the earlier named-section lookup, so a valid file-backed PT_LOAD mapping must be checked before interpreting its contents. This is a scanner limitation, not a null-slot observation. The A7 selected stub does perform an indexed load and indirect BLX; the value loaded is unknown until the slot is resolved. The CBZ fallback at `0x00CB5EFE` is reached from out-of-range handling and is not a guard for the selected in-range `0x40E3` case. Likewise, A7S `0x0093427E` belongs to the range-fallback route, not a null guard for the selected `0x40E3` TBH entry. The A7/A7S helper shapes are strongly analogous, but no proof of live runtime invocation, downstream acceptance, or capture-policy effect is established.
- **Confidence:** High for the A7 TBH instruction, selected table halfword/target, case-stub load and indirect call, and arithmetic of the r5 base/slot candidate; unresolved for raw A7 pointer value, relocation, resolved A7 handler, and capture-policy linkage.
- **Reference:** [Probe 22 JSON](../reports/A7S_A7_ShutterProbe22_20261230_185421/A7S_A7_shutter_probe22.json), [Probe 22 Markdown](../reports/A7S_A7_ShutterProbe22_20261230_185421/A7S_A7_shutter_probe22.md), and [A7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).

## E-026 — Probe 23 resolves the original A7 0x40E3 handler and confirms matching record construction

- **Claim:** In original A7 libObj.so, the selected 0x40E3 TBH case indexes file-backed GOT slot 0x013E3F4C, whose static word 0x00C947C1 points to Thumb handler 0x00C947C0 in executable .text. The exact slot has a .rel.dyn relocation of type 23. The A7S comparison is GOT slot 0x00F0042C -> 0x00918951 -> handler 0x00918950, also with relocation type 23. Both handlers contain a conditional path that writes output byte 0x05 at offset 0, command bytes E3 40 at offsets +2/+3, and the four bytes of the handler's saved r2 payload at offsets +4..+7. Both then perform additional status handling that can write at offset +8.
- **Evidence type:** Probe 23 exact-size/SHA-256 library verification; ELF32 PT_LOAD and section mapping; A7 r5 PIC-base and selected case-offset arithmetic; exact GOT raw-word and relocation lookup; executable Thumb pointer mapping; bounded handler CFGs and direct-call inventories for both models.
- **Qualification:** These are static file contents and relocation records, not runtime pointer observations. The type-check constants 0x768E and 0x75E6 remain semantically unidentified. The command-record serialization path is conditional; it does not prove receiver acceptance, successful LIRO delivery, A7 setter invocation, state mutation, sensor behavior, or curtain suppression. The A7 and A7S handler CFGs differ in instruction/block count and surrounding status/log paths, so they are corresponding implementations, not identical machine code.
- **Confidence:** High for the selected table entry, A7/A7S static pointer slots, Thumb handler targets, relocation presence, and decoded byte stores; moderate for interpreting the conditional writes as the command record; unresolved for runtime dispatch and all downstream capture effects.
- **Reference:** [Probe 23 JSON](../reports/A7S_A7_ShutterProbe23_20261230_191754/A7S_A7_shutter_probe23.json), [Probe 23 Markdown](../reports/A7S_A7_ShutterProbe23_20261230_191754/A7S_A7_shutter_probe23.md), and [A7 silent-shutter research](capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md).
