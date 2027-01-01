# Probe 69 — dispatch-consumer provenance
Read-only, hash-verified ARM/Thumb scans of Probe 68 pointer regions and independently selected A7S donor targets.

- A7: 10884172 bytes; SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`; verified.
- A7S: 11455416 bytes; SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e`; verified.

## A7 wrapper-pointer cells
The embedded Thumb words are candidate function pointers. Table membership and execution are separate claims.
- `wrapper_1`: cell `0x43f73378` contains `0x437bb985` (Thumb target `0x437bb984`; expected wrapper: `True`); raw offsets: `0xa32378`.
- `wrapper_2`: cell `0x43f733a8` contains `0x437bbc79` (Thumb target `0x437bbc78`; expected wrapper: `True`); raw offsets: `0xa323a8`.
- `wrapper_3`: cell `0x43f73440` contains `0x437bc0c9` (Thumb target `0x437bc0c8`; expected wrapper: `True`); raw offsets: `0xa32440`.
- `wrapper_4`: no pointer cell was established by Probe 68.
- `wrapper_5`: cell `0x43f88c6c` contains `0x43846b81` (Thumb target `0x43846b80`; expected wrapper: `True`); raw offsets: `0xa47c6c`.

### A7 THUMB scan
- Linear-sweep instructions: 4,757,539.
- Relative table-address constructions in tracked windows: 3.
- Tracked table-region accesses: 2; resolved indirect calls: 1; direct calls to wrapper entries: 0.
- `0x437bbf8e` `ldr r3, [r3]` read `0x43f73430`, value `0x2` (not a selected wrapper).
- `0x437bc1e4` `str r2, [r3]` write `0x43f73430`.
- `BLX r4` at `0x437bcc0a`: resolved target `0x43abac68` (indirect helper call with candidate-region address argument; not a selected wrapper; mode Thumb); candidate-region address arguments {'r0': '0x43f7344c'}; origin: bounded literal-load plus ADD-PC.

### A7 ARM scan
- Linear-sweep instructions: 2,721,043.
- Relative table-address constructions in tracked windows: 0.
- Tracked table-region accesses: 0; resolved indirect calls: 0; direct calls to wrapper entries: 0.

## A7S comparison
A7S was checked using only its independently identified donor routine and type converter; A7 table addresses were not reused.
- `A7S donor conversion routine` `0x43813d90` Thumb-pointer offsets: `0xaeb0d8`.
- `A7S silent-type converter` `0x4379ec04` Thumb-pointer offsets: none.
- THUMB direct-call xrefs to those targets: 0x43813d90 (2); 0x4379ec04 (2); tracked indirect calls: 0.
- ARM direct-call xrefs to those targets: 0x43813d90 (0); 0x4379ec04 (0); tracked indirect calls: 0.

## Classification and conclusion
The four established embedded wrapper-pointer cells have no tracked code-side accesses and their wrapper entries have no direct call xrefs in these sweeps. The one relevant indirect call resolves to helper `0x43ABAC68` (Thumb) and receives candidate-region address `0x43F7344C` in `r0`; it does not load any of the wrapper-pointer cells. This is not evidence of callback or virtual dispatch, so the four cells remain pointer-only evidence with their structure and role unknown. Direct BL/BLX-immediate xrefs are reported separately from BLX-register; any missing reference is limited to the modeled scans, not proof of absence.

## Limits
- The full-image ARM/Thumb scans are linear candidate sweeps, not recovered function boundaries or proof of runtime reachability.
- The tracker supports PC-relative literal plus ADD-PC construction, simple MOV aliases, and static word loads from mapped aliases; it does not model stack spills, object provenance, arbitrary arithmetic, relocations, or all virtual-call patterns.
- For relevant BLX-register sites, target recovery is a bounded backward last-definition check for a PC-relative literal load plus ADD-PC; it is not control-flow or function-boundary recovery.
- A function pointer stored in a static region is table evidence only unless a code-side load and indirect call are both resolved.
- A7S targets are the independently observed donor conversion routine and converter; no A7 table-cell address or layout is transplanted to A7S.
- A missing static reference is not proof that a runtime or indirect consumer does not exist.
