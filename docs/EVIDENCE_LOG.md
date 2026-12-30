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
- **Additional lead:** A7S hits at `0x437B6F70` and `0x43813E90` load `+0x250) and call converter `0x4379EC04`, aligning with the public A7S trace. No corresponding A7 converter or equivalent has yet been confirmed.
- **Confidence:** High for decoded instructions and counts; A7 consumer mapping remains open.
- **Reference:** Probe 4 output and [public A7S execution trace](https://github.com/nicolvus/a6000-fw-decomp/blob/main/work/claude/a7s_silent_execution_trace.md).
