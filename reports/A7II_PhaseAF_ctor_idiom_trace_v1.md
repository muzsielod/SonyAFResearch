# A7 / A7 II PhaseAF PC-relative vptr-construction idiom trace

**Scope:** Bounded analysis of justified code-entry seeds only. No whole-image byte-pattern scan is performed. This does not claim a complete executable map, caller reachability, runtime object construction, or AF performance change.

Tool: avcam_phaseaf_ctor_idiom_trace_v1.py v1.0.0; SHA-256 0bc028fa8fadf71fb12d33509e9c8ed1a9374971d63b569a1ebb0a907fc0371d.
RTTI catalogue SHA-256: c41da9f705bf296383260bfeb523ff420f82e957d0c4643f02cdbd1e650ce6d0.
Seeded code-flow report SHA-256: 34c6ab5886dc3673ed173c9a47d73705084a555d7d3fa63b3d97d8b17f0f8816.

## Method

- Seed only from Thumb method entries identified by the RTTI-derived PhaseAF/MarioAfc vtable catalogue and direct BL targets reached by the existing vtable-seeded code-flow trace.
- Decode a bounded 32-byte window at each seed using Capstone in explicit Thumb mode; do not sweep-disassemble or byte-scan the whole AV-CAM image.
- Require the observed 11-instruction constructor-like sequence: LDR r3,[PC]; LDR r2,[PC]; ADD r3,PC; PUSH; MOV r4,r0; LDR r3,[r3,r2]; ADDS r3,#8; STR r3,[r0]; direct BL; MOV r0,r4; POP.
- Resolve the two literal loads, calculate the table address using the Thumb PC semantics for the 16-bit ADD register form, read the table word, add 8, and compare the result with RTTI-derived vtable address points.
- Compare the direct BL target with the parent class slot-1 method when the RTTI catalogue identifies it. This strengthens the constructor-like interpretation but does not prove execution.

## A7

- Input: 10884172 bytes; SHA-256 2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54 (verified).
- RTTI classes: 18; unique seeded entries: 85 (82 RTTI method entries, 3 direct BL targets).
- Validated constructor-like sequences: 8; PhaseAF vptr matches: 0; MarioAfc calibration matches: 8.

| Candidate | Seed source(s) | Computed target | Matched class | Family | Parent slot-1 call match | Confidence |
|---:|---|---:|---|---|---|---|
| 0x228170 | rtti_vtable_method | 0x43f4bc70 | N6Camera2LC16MarioAfcStateNopE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x228190 | rtti_vtable_method | 0x43f4bbb0 | N6Camera2LC23MarioAfcStateMoveToPeakE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x2281b0 | rtti_vtable_method | 0x43f4bbd0 | N6Camera2LC17MarioAfcStateWaitE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x2281d0 | rtti_vtable_method | 0x43f4bc10 | N6Camera2LC19MarioAfcStateLockedE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x2281f0 | rtti_vtable_method | 0x43f4bc50 | N6Camera2LC21MarioAfcStateApproachE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x228210 | rtti_vtable_method | 0x43f4bc30 | N6Camera2LC21MarioAfcStateTrackingE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x228230 | rtti_vtable_method | 0x43f4bc90 | N6Camera2LC17MarioAfcStateScanE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x228250 | rtti_vtable_method | 0x43f4bbf0 | N6Camera2LC19MarioAfcStateSearchE | MarioAfc | True | strong_vptr_and_parent_call_match |

## A7 II

- Input: 12127544 bytes; SHA-256 412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4 (verified).
- RTTI classes: 19; unique seeded entries: 110 (96 RTTI method entries, 15 direct BL targets).
- Validated constructor-like sequences: 8; PhaseAF vptr matches: 0; MarioAfc calibration matches: 8.

| Candidate | Seed source(s) | Computed target | Matched class | Family | Parent slot-1 call match | Confidence |
|---:|---|---:|---|---|---|---|
| 0x2f6294 | rtti_vtable_method | 0x4406ffc0 | N6Camera2LC16MarioAfcStateNopE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x2f62b4 | rtti_vtable_method | 0x4406ff00 | N6Camera2LC23MarioAfcStateMoveToPeakE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x2f62d4 | rtti_vtable_method | 0x4406ff20 | N6Camera2LC17MarioAfcStateWaitE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x2f62f4 | rtti_vtable_method | 0x4406ff60 | N6Camera2LC19MarioAfcStateLockedE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x2f6314 | rtti_vtable_method | 0x4406ffa0 | N6Camera2LC21MarioAfcStateApproachE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x2f6334 | rtti_vtable_method | 0x4406ff80 | N6Camera2LC21MarioAfcStateTrackingE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x2f6354 | rtti_vtable_method | 0x4406ffe0 | N6Camera2LC17MarioAfcStateScanE | MarioAfc | True | strong_vptr_and_parent_call_match |
| 0x2f6374 | rtti_vtable_method | 0x4406ff40 | N6Camera2LC19MarioAfcStateSearchE | MarioAfc | True | strong_vptr_and_parent_call_match |

## Interpretation limits

- The scan is limited to RTTI vtable method entries and direct BL targets reached by the prior seeded code-flow trace. Constructors not present in those seed sets will not be found.
- The catalogue verifies RTTI-derived class names and vtable candidates, not that any candidate reference is executed.
- Candidate addresses are not backed by a complete AV-CAM executable-section/function-boundary map; each bounded decode remains a candidate inspection.
- Computed vptr equality and a matching parent slot-1 call are static constructor-pattern evidence, not proof of callers, allocation, or normal-operation reachability.
- A missing PhaseAF match is bounded by these seeds and this exact idiom. Other compiler idioms, constructor wrappers, relocation/fixup paths, or constructors outside AV-CAM remain possible.
- The scan does not identify image-processing, subject-detection, tracking, motion-prediction, or focus-control algorithms.
- No autofocus performance improvement or backport compatibility is established.
