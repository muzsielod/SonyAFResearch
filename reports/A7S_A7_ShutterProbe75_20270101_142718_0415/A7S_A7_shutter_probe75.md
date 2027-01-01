# Probe 75 — A7/A7S shutter-selector and EFCS provenance

## Probe definition

- **Hypotheses:** A7 TBB selector values may map to capture modes, but no semantic name is assigned without caller/data-flow proof. The r3==0x11 bypass may represent a special object/controller state; its semantics are not assumed. A7 [r5+0x340] is a calculated shared output; readers and object ownership must be independently proven. The routine may be reached indirectly, but only concrete inbound references are considered. A7S 0x436F4168 may be a structural IMX235 analog, with model-specific behavior.
- **Direct relevance:** Determine whether A7 selector branches, the bypass, or shared output are statically tied to mechanical still or EFCS; test structural analogy to A7S without inventing mode semantics.
- **Expected evidence:** exact r3/object provenance, selector branches, output-field readers, supported callers, and EFCS-specific code/dataflow.
- **Exit criterion:** Establish a concrete caller/capture linkage or document that supported direct, pointer, and code-reference forms provide none.
- **Suspension conditions:** Stop without a shutter-specific caller or consumer; no broad pointer expansion, hardware work, or firmware changes.

## Verified inputs

### av_cam
- A7: 10884172 bytes, SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54` — verified.
- A7S: 11455416 bytes, SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e` — verified.
### libObj
- A7: 21420748 bytes, SHA-256 `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b` — verified.
- A7S: 16184848 bytes, SHA-256 `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65` — verified.

## Bypass and selector provenance

### A7

- Field load: `[r0+0x1c] -> r3 at 0x436C5884`.
- Compare: `r3 == 0x11 at 0x436C588A`.
- Same-object alias: `r5 = entry r0 at 0x436C5890`.
- Field semantics: unknown.
- Bypass: calls 0x436C6C10 with r0=object+0x21c, r1=1; on nonzero result logs via 0x436C4DA4 and returns 2; zero result also returns 2. The TBB and [r1+7] mode read are bypassed.
- Limit: The prelude load is immediately before the analyzed prologue; its same-function relationship is a strong control-flow candidate, not a symbol-backed boundary.

### A7S

- Field load: `[r0+0x1ac] -> r3 at 0x436F416E`.
- Compare: `r3 == 0x11 at 0x436F4176`.
- Same-object alias: `r4 = entry r0 at 0x436F416C`.
- Field semantics: unknown.
- Bypass: calls 0x436F5DB8 with r0=object+0x13c, r1=1; then returns 2 without the A7S TBB or [sl+9] selector read.
- Limit: Model-specific; semantic meaning remains unknown.

The A7/A7S full reachable CFGs, five table entries, direct calls, and unresolved edges are in JSON. Both selector inputs are bounded structural fields; neither has supported caller provenance assigning semantic mode names.

## Output field `[r5+0x340]`

Inside A7 candidate `0x436C5886`, `r5` is copied from entry `r0`; the two halfword writes at `0x436C5A7C` and `0x436C5ABC` therefore target entry-object offset `+0x340`. A full Thumb scan found one other `r5+0x340` read at `0x435FDE18`; no shared object/caller provenance links it to the writer. Owner/consumer semantics remain unknown.

## Callers and EFCS

- A7: direct BL/BLX callers 0; raw tagged/untagged function-pointer words 0.
- A7S: direct BL/BLX callers 0; raw tagged/untagged function-pointer words 1.
- The A7S raw tagged-word candidate is at `0x43fce078` in a pointer-rich data region; no owner, table registration, or runtime use is established.

The full image direct-call and supported-form code-reference scans are recorded in JSON. No EFC-specific code/data-flow edge to these mode switches was established. The compiled `libObj.so` EFC sequence/message identifiers and unsupported-MsgID diagnostic remain metadata, not a proven firmware-consumer path.

## Interpretation

- No selector is identified as mechanical still, EFCS, or full electronic still.
- The `r3 == 0x11` bypass is tied to an object field, but the field's behavior is unknown; do not name it as a shutter mode or special timing state.
- Both A7 and A7S have five-case switch candidates and a `0x11` bypass, but model-specific field offsets, selector offsets, helpers, and case bodies differ.
- No direct BL/BLX caller or supported instruction-level code reference was recovered. The A7S raw tagged-word candidate is a data lead, not proof of an active caller.

## Reproducibility

Run `Probe75.py --self-test`, then `Probe75.py --output75 <dir> --output76 <dir>` with `--input-root`; use `--upload` only after reviewing both reports.
