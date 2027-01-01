# Probe 76 — Bounded still, EFCS, movie/live-view, and A7S comparison

## Probe definition

- **Hypothesis:** A7/A7S firmware contains separable mechanical-still, EFCS-still, movie/live-view, and A7S silent-still paths; the A7S IMX235 routine at 0x436F4168 is a structural analog of A7 0x436C5886 but model-specific.
- **Direct relevance:** Separate electronic sensor readout evidence from still exposure dimensions, timing, buffering, and curtain policy.
- **Expected evidence:** verified model-specific code/data-flow anchors for mechanical still, EFCS, movie/live-view, and A7S silent capture; preserve unknown links.
- **Exit criterion:** Build a bounded comparison only from verified code/data-flow anchors and stop where static linkage is absent.
- **Suspension conditions:** Do not expand unrelated movie/capture subsystems without a sensor-mode-specific anchor; no firmware modification, device, or hardware work.

## Verified inputs

### av_cam
- A7: 10884172 bytes, SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54` — verified.
- A7S: 11455416 bytes, SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e` — verified.
### libObj
- A7: 21420748 bytes, SHA-256 `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b` — verified.
- A7S: 16184848 bytes, SHA-256 `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65` — verified.

## Evidence matrix

| Path | Supported evidence | Status |
|---|---|---|
| A7 mechanical still | No model-specific mechanical-still readout/curtain chain recovered in these bounded probes. | unknown |
| A7 EFCS still | libObj contains EFCS sequence/message identifiers and unsupported-MsgID diagnostic; no proven firmware consumer path. | metadata only |
| A7 movie/live view | Only MovieCodec, movie-command, and LiveView SET_JPEG string anchors; no mode-to-sensor configuration or still-resolution link recovered. | string anchors only |
| A7S fully electronic still | Probe 72 static capture consumer reads object+0x250, converts state, sets capture type 2 and a separate policy flag; pointer-cell/object identity and physical curtain action remain unproven. | bounded software policy path |
| A7 IMX157 candidate | Five-way TBB selector read from [r1+7], distinct structure/flag and arithmetic paths; caller and mode meaning unknown. | bounded dispatcher; mode unknown |
| A7S IMX235 analog | Five-way TBB selector read from [sl+9]; different object fields, helper targets, switch bytes, and branch code. | structural similarity only |

## A7/A7S controller-candidate comparison

- **A7:** object `r5 = r0`; state test `[r0+0x1c] == 0x11 (load immediately before candidate entry)`; selector `[r1+7] -> fp`; targets 0→`0x436c5994`, 1→`0x436c59a4`, 2→`0x436c59e4`, 3→`0x436c5a4e`, 4→`0x436c5a82`; bypass `0x436C6C10; object+0x21c`.
- **A7S:** object `r4 = r0`; state test `[r0+0x1ac] == 0x11`; selector `[sl+9] -> r6`; targets 0→`0x436f424c`, 1→`0x436f425c`, 2→`0x436f42fc`, 3→`0x436f4290`, 4→`0x436f42c4`; bypass `0x436F5DB8; object+0x13c`.
- **Conclusion:** Both routines have five-case dispatch and a 0x11 bypass, but their selector offsets, object offsets, helper targets, lookup fields, and target branches differ. This supports structural relation only; it does not map selector values or prove matching sensor/shutter behavior.

MovieCodec, `movie codec command`, and `LiveView SET_JPEG***` strings are only anchors. No verified dataflow connects these strings to sensor readout configuration or establishes still-resolution capability.

## Limits

- A movie/live-view string or streaming command does not prove full-resolution still readout, still exposure timing, or suppression of mechanical curtains.
- The A7S capture policy is static software evidence; pointer-cell identity and physical actuator response remain unverified.
- Neither A7 IMX157 selectors nor A7S IMX235 selector values are semantically named.
