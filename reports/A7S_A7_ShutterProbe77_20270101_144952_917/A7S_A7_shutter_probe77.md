# Probe 77 — EFCS still-path positive control

Read-only static analysis. Both `av-cam.bin` and `libObj.so` hashes were checked for A7 and A7S.

## Probe definition

- **Hypothesis:** EFCS still-path metadata in libObj can be followed to a concrete sequence/state consumer and capture-policy edge in A7, with A7S as a bounded comparison.
- **Direct relevance:** Tests EFCS as the closest still-capture positive control without equating it to fully electronic silent readout.
- **Expected evidence:** EFCS command/handler/caller references, state-field provenance, sensor/readout/timing operations, or mechanical-curtain policy branches.
- **Exit criterion:** Establish a state-to-capture-path edge or a model-to-model code-structure comparison; otherwise record the narrow unresolved dependency and stop.
- **Suspension condition:** Stop if evidence remains limited to strings, identifiers, RTTI, or isolated metadata without a supported object/caller/capture edge.

## Results

### A7

- Verified A7/A7S firmware and library identities: `av-cam.bin` 10884172 bytes, SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`; `libObj.so` 21420748 bytes, SHA-256 `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`.
- EFCS message-name pair found at library string VAs `0x102306a` and `0x115dfb5`; pointer slots are adjacent: `True` (data slots `0x133e2d0, 0x133e2d4`).
- `SequenceSetFrontEShutterMode` RTTI name is present with a data-section pointer reference; this is class metadata, not proof of construction or dispatch.
- Direct raw pointer references from executable load segments to the searched EFCS strings: 0.
- No state field, sensor/readout/timing call, or mechanical-curtain branch is established by these metadata references.
- `av-cam.bin` EFCS string scan: `{"ESHUTTER": [], "ElectronicShutter": [], "FrontCurtain": [], "FrontEShutter": []}`.

### A7S

- Verified A7/A7S firmware and library identities: `av-cam.bin` 11455416 bytes, SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e`; `libObj.so` 16184848 bytes, SHA-256 `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`.
- EFCS message-name pair found at library string VAs `0xc31427` and `0xd1ef76`; pointer slots are adjacent: `True` (data slots `0xea7c6c, 0xea7c70`).
- `SequenceSetFrontEShutterMode` RTTI name is present with a data-section pointer reference; this is class metadata, not proof of construction or dispatch.
- Direct raw pointer references from executable load segments to the searched EFCS strings: 0.
- No state field, sensor/readout/timing call, or mechanical-curtain branch is established by these metadata references.
- `av-cam.bin` EFCS string scan: `{"ESHUTTER": [], "ElectronicShutter": [], "FrontCurtain": [], "FrontEShutter": []}`.

## Conclusion

Probe 77 confirms a model-parallel EFCS application metadata/RTTI footprint: each `libObj.so` contains the named sequence type and an adjacent command/completion identifier pair. The only recovered references are data/relocation metadata; this probe establishes no executable caller, state-field provenance, sensor-readout/timing path, capture-policy edge, or curtain decision. The EFCS positive-control trace therefore meets its suspension condition and stops here; no broader callback or generic graph expansion is justified.

## Limits

- Raw pointer-word references do not enumerate PC-relative, MOVW/MOVT, GOT-relative, or computed-address references.
- RTTI and message-name tables establish compiled metadata, not runtime registration or execution.
- No runtime, sensor, actuator, or physical curtain behavior is inferred.

JSON evidence: `A7S_A7_shutter_probe77.json`.