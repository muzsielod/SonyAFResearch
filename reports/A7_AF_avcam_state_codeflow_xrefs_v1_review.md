# A7 / A7 II AV-CAM AF state code-flow scan v1 — reviewed interpretation

**Date:** 2026-12-29  
**Raw report:** [A7_AF_avcam_state_codeflow_xrefs_v1.md](A7_AF_avcam_state_codeflow_xrefs_v1.md) and [JSON](A7_AF_avcam_state_codeflow_xrefs_v1.json)  
**Scope:** Static analysis of code paths seeded from the AF-state vtable method entries. No firmware modification or camera-side testing.

## Input verification and coverage

The scan reports the expected AV-CAM SHA-256 values:

- A7: `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`
- A7 II: `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`

| Metric | A7 | A7 II |
|---|---:|---:|
| Unique seeded method entries | 28 | 41 |
| Decoded instructions summed over seeds | 283 | 484 |
| Actual direct BL / immediate BLX calls | 6 | 22 |
| Indirect BLX-register calls | 2 | 4 |
| Table-branch exits (TBB/TBH) | 1 | 1 |
| BX LR returns | 29 | 36 |
| Matching references to catalogued vtable/method/RTTI addresses | 0 | 0 |

### Report-label correction

The raw JSON fields `direct_call_edge_count` and `direct_call_edges`, and the Markdown heading “Direct calls from state methods”, are over-broadly named. They aggregate all recorded control-flow exits. In the actual records, `call_kind` is authoritative:

- `direct`: direct BL or immediate BLX calls.
- `indirect`: BLX through a register.
- `table_dispatch`: TBB/TBH.
- `indirect_branch`: in this scan, every such record is `BX LR`, i.e. a function return.

Therefore the raw totals 38 (A7) and 63 (A7 II) are not counts of direct calls. The corrected direct-call counts are 6 and 22 respectively. The raw report remains unchanged so its original output is preserved; use this review for interpretation.

## EyeFocus findings

The A7 II EyeFocus vtable entry points are confirmed as decoded code seeds. The class has several shared methods, but the inspected class-specific differences are small state-management routines:

- **Slot 1, `0x618F74` (EyeFocus-only):** reads the object field at `+4`; when it equals 4, subtracts 2 and stores it back; it also clears the field at `+8` on that branch. It contains no call, pixel-processing loop, or detected image-analysis operation in the decoded body. This is consistent with state/countdown handling, not evidence of an AF detection algorithm.
- **Slot 3, `0x618E62` (EyeFocus-only):** returns the immediate value 9. The corresponding EyeStart method at `0x618E5A` returns 7; Normal at `0x618E3A` returns 2. The semantic meaning of these values is not yet established.
- **Slot 7, `0x618EA6`:** used by EyeFocus, Normal, TrackSelect, S1, Enter and SelfTimer. It updates object state and exits through a TBB table branch at `0x618EBA`. It is not unique to EyeFocus, and the table targets were not resolved by this scanner.
- **Slot 8, `0x618FC8`:** shared by all ten listed PhaseAF state classes, including EyeFocus. It makes a direct call to `0x5FF824` and three indirect virtual calls through the second object's vtable. This is a shared lifecycle/service path, not EyeFocus-specific evidence.
- **Slot 13, `0x35CE10`:** shared by EyeFocus, EyeStart, Normal and other states.

No decoded seeded method contains a matching reference to the catalogued EyeFocus vtable address point, RTTI object, or known method addresses. No direct call to the EyeFocus-only method `0x618F74` was found in the seeded method paths.

## Cross-generation interpretation

- The A7 has its older `CPafStateEyeStart` implementation, including a distinct slot-5 routine at `0x5702E4`; it does not have the same nested PhaseAF state family or a corresponding EyeFocus class in the examined RTTI/vtable inventory.
- The A7 II has a distinct EyeFocus class and a different set of state-management methods, but the decoded EyeFocus-specific method is not an image-processing algorithm.
- The A7 II EyeFocus class's existence is established statically. Its construction, selection, and runtime reachability are **not** established.
- A zero count of catalogued address references means only that no such reference was found in the decoded paths from these seeds. It does not establish that no constructor/factory reference exists elsewhere in the image.

## Limits

The scanner starts only at known virtual-method entries. It does not discover constructors or factories independently, does not recursively follow direct BL targets, and does not resolve the TBB table. Static control-flow decoding does not prove that a method is invoked at runtime.

## Recommended next investigation

1. Resolve the TBB table used by `0x618EA6` and compare the dispatch cases with the A7 EyeStart / A7 II EyeStart state routines.
2. Disassemble the common helper `0x5FF824` reached from `0x618FC8`, then resolve the three indirect virtual-call targets and their roles.
3. Separately pursue EyeFocus construction/activation through validated code and data references; do not treat the absence of references in this seeded subset as proof of absence.
4. Keep algorithmic-performance claims and backport work on hold until an actual detection/tracking/motion-estimation path and its A7 dependency differences are identified.

**Conclusion:** This first seeded pass improves confidence in the state-method boundaries and establishes EyeFocus-specific state handling, but it does not identify a performance-enhancing AF algorithm or prove that EyeFocus is activated in normal operation. No backport candidate is ready.
