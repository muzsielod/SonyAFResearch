# Probe 72 — A7S capture-policy rebase and A7/IMX157 anchors

## Probe definition

- **Hypothesis:** A7S has a statically visible silent-state consumer that branches into capture type, sensor-mode selection, and shutter-class policy; a structurally equivalent A7 path may be detectable from the A7 setter field and capture-policy signatures.
- **Direct relevance:** closes the donor-side policy chain while testing whether the original A7 has a state-linked counterpart; EFC and IMX157 are model-specific controls, not assumed equivalents.
- **Expected evidence:** validated A7/A7S hashes; bounded disassembly and static words; explicit pointer/object identity qualifications; A7 candidate readers and controller anchors; matching EFC metadata anchors.
- **Exit criterion:** establish the A7S consumer-to-policy chain and either resolve an A7 state-linked analogue or record the specific missing provenance; identify the next bounded EFC/IMX157 investigation.
- **Suspension conditions:** suspend generic pointer/table expansion unless a concrete shutter-specific anchor appears; suspend physical-curtain conclusions without MCU/actuator evidence; do not infer A7 sensor modes from A7S values.

## Input identity

### av_cam

- A7: 10884172 bytes, SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54` — verified.
- A7S: 11455416 bytes, SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e` — verified.

### libObj

- A7: 21420748 bytes, SHA-256 `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b` — verified.
- A7S: 16184848 bytes, SHA-256 `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65` — verified.

## A7S state consumer and policy

The bounded local A7S windows corroborate the known chain: the getter returns the address of global pointer cell `0x43EA70A0`; the capture consumer dereferences that cell, reads `+0x250`, calls converter `0x4379EC04`, and writes the converted type to capture `+0x78C`. Type 2 sets capture `+0x748`; selector `0x43826D58` returns drive modes `0x4E/0x4F` under its mode inputs. Policy `0x438649BC` distinguishes the type-2 branch from a separate `+0x424` flag branch.

The external A7S reconstruction resolves type 2 to shutter class 0 and maps the separate flag branch to EFC behavior. It also describes parallel sensor-mode and curtain-packet paths. The MCU's decision to suppress physical curtain motion is a strong inference, not directly verified actuator behavior. The local static words at the pointer cell, setter base, and field are zero; runtime pointer initialization and identity between the dereferenced object and setter-derived base remain unproven.

## Original A7 comparison

Probe 67's exact-address scan found no modeled read of `0x43E2CC4C`. The three A7 `+0x220` load candidates still lack state-object provenance: `0x43834744` uses a caller-supplied stack pointer, `0x437AB48A` copies a byte from an unidentified object, and `0x43A474A2` is an uncalled generic accessor. None is an established A7 silent-state consumer or capture-policy equivalent.

## EFC positive-control status

Both verified `libObj.so` files contain `FrontEShutter` sequence/command/parameter identifiers and a `SetFrontEShutterModeForLiro NON SUPPORTED MsgID` diagnostic. These are compiled application metadata and error anchors only. The A7S firmware policy has a separate EFC-related flag path alongside the silent-type/class path, but this probe does not establish the matching A7 policy or the physical action of either curtain. `SequenceFcStartFaceDetectionCmd` is unrelated by name to `SequenceSetFrontEShutterMode` and is not used as EFC evidence.

## IMX157 investigation started

A7 `av-cam.bin` contains `IMX157` / `C_ImagerCtrl`, `ShutMode:%d is not supported.`, and SetExposure/SetRead diagnostics. A full Thumb linear scan found one modeled relative-PC reference to the ShutMode diagnostic, constructed at `0x436C5AD4`/`0x436C5AD8` inside a CFG entry candidate at `0x436C5886`; no reference to the full `Invalid SetExposure Error!!` string start at `0x43C571DE` was recovered. The candidate CFG reaches the diagnostic after loading a byte from `[r1+7]`, comparing it to 4, and taking `BHI`; the error path passes the value in `r11` to `0x438DAA80` and returns `1`, assuming standard callee-saved preservation of `r11` across intervening calls; those callees were not all verified. Its table branch at `0x436C598A` remains unresolved, so this is not a complete function proof or a recovered source-level method name. Values 0–4, the identity of the parameter structure, and the relationship to electronic readout remain unknown.

The next bounded IMX157 step should map all callers and diagnostic xrefs for the `0x436C5886` routine candidate, resolve the `TBB [pc, fp]` targets and their mode-dependent paths, then trace references to the `0x43B8E584` table only if those paths establish a data relationship. Do not assign `SetExposure` semantics based on string adjacency, or transfer A7S values into A7.

## Next bounded work and limits

1. Continue the A7S policy chain by tracing the runtime writer/initializer of pointer cell `0x43EA70A0`; preserve setter-to-consumer object identity as unproven until independently tied.
2. Continue A7 IMX157 only from the diagnostic-referenced routine candidate: resolve its mode table branch and direct callers; stop if input hashes or instruction boundaries do not validate.
3. Use FrontEShutter as a separate positive control by tracing its A7/A7S message handler and firmware consumer; do not conflate EFC with full electronic readout.
4. Revisit the A7 state-field analogue only if the A7S chain yields a concrete state/capture-policy anchor; require object provenance, not displacement similarity.

No firmware or camera state was changed. No firmware payload was uploaded. All findings are static and read-only.

## Sources

- A7S external reconstruction: nicolvus/a6000-fw-decomp, commit a16f4bfa2aaa1fa1e7b7607fb22646f3c3ae7c30, docs/capture/a7s-silent-reconstruction.md
- A7S curtain trace: nicolvus/a6000-fw-decomp, docs/capture/s52-a7s-curtain-trace.md
- A7S class-to-exposure propagation: nicolvus/a6000-fw-decomp, docs/capture/s52-shutmode-propagation.md
- A7S flag consumer cross-check: nicolvus/a6000-fw-decomp, work/claude/s52_silent_flag_consumers.md
- Local state-address scan: reports/A7S_A7_ShutterProbe67_20270101_095530_630296/A7S_A7_shutter_probe67.md
- Local EFC metadata inventory: reports/A7S_A7_ShutterProbe33_20261231_123603_391045/A7S_A7_shutter_probe33.json

## Reproducibility

Run `Probe72.py --self-test`, then `Probe72.py --output-dir <path>` with `--input-root` set to the local extracted firmware root. Use `--upload` to create, commit, push, and verify only the generated report directory on `research/a7-ilce7-silent-shutter`.
