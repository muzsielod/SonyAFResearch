# Probe 67 — exact setter-state address provenance
Read-only, hash-verified whole-image ARM/Thumb scans with bounded candidate review.
## A7
- Input: 10884172 bytes; SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`; verified.
- Setter-derived block/field: `0x43e2ca2c` / `0x43e2cc4c`.
- Raw exact-address words: `0x43e2ca2c` at 0 file offsets; `0x43e2cc4c` at 0 file offsets.
### THUMB full-image sweep
- Linear-sweep instructions: 4,757,539.
- Exact PC-relative literal references: 0; adjacent MOVW/MOVT exact-address pairs: 0.
- Literal-plus-ADD-PC address constructions: 254; exact block/field accesses through tracked aliases: 3.
- `0x43784c68` `str.w r2, [r3, #0x220]` is a write of `0x43e2cc4c` (state_field); known setter: `True`.
- `0x43785ec0` `strh r5, [r4]` is a write of `0x43e2ca2c` (state_base); known setter: `False`.
- `0x43785ffe` `str.w r5, [r4, #0x220]` is a write of `0x43e2cc4c` (state_field); known setter: `False`.
### ARM full-image sweep
- Linear-sweep instructions: 2,721,043.
- Exact PC-relative literal references: 0; adjacent MOVW/MOVT exact-address pairs: 0.
- Literal-plus-ADD-PC address constructions: 0; exact block/field accesses through tracked aliases: 0.
- Direct Thumb call xrefs to `candidate_reader`: `0x437bbb98`, `0x437bbe3c`, `0x437bc1a4`, `0x4384642a`, `0x43846db0`.
- Direct Thumb call xrefs to `generic_accessor`: none found.
### Candidate interpretation
- The highest-ranked byte-load candidate at `0x43834744` is inside the bounded routine beginning `0x43834728`. The routine loads `r4` from `[sp, #0x20]`, copies it to `r2`, then reads `[r2 + 0x220]` and compares the byte with `[r0 + 0x634]`.
- Direct-call candidates place a pointer in the caller's `sp + 8` argument slot (the callee's `[sp + 0x20]` after its six-register push); the observed sources are caller registers, not a statically resolved alias to `0x43E2CA2C`.
- Other `+0x220` byte loads include a copy from `[r4 + 0x220]` to `[fp + 0x1B8]` and a small accessor returning `[r0 + 0x220]`. These remain generic object-field candidates without setter-state identity.
- The additional exact field write at `0x43785FFE` is in a bulk state-initialization sequence: `r4` is constructed as `0x43E2CA2C`, `r5` is set to zero, and `r5` is stored at `[r4 + 0x220]` among many other field initializations. It is not a reader.
## A7S
- Input: 11455416 bytes; SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e`; verified.
- Setter-derived block/field: `0x43ea1d84` / `0x43ea1fd4`.
- Raw exact-address words: `0x43ea1d84` at 0 file offsets; `0x43ea1fd4` at 0 file offsets.
### THUMB full-image sweep
- Linear-sweep instructions: 5,019,348.
- Exact PC-relative literal references: 0; adjacent MOVW/MOVT exact-address pairs: 0.
- Literal-plus-ADD-PC address constructions: 264; exact block/field accesses through tracked aliases: 3.
- `0x437a9cb8` `str.w r2, [r3, #0x250]` is a write of `0x43ea1fd4` (state_field); known setter: `True`.
- `0x437aae82` `strh r5, [r4]` is a write of `0x43ea1d84` (state_base); known setter: `False`.
- `0x437aafc4` `str.w r5, [r4, #0x250]` is a write of `0x43ea1fd4` (state_field); known setter: `False`.
### ARM full-image sweep
- Linear-sweep instructions: 2,863,854.
- Exact PC-relative literal references: 0; adjacent MOVW/MOVT exact-address pairs: 0.
- Literal-plus-ADD-PC address constructions: 0; exact block/field accesses through tracked aliases: 0.
- Direct Thumb call xrefs to `donor_conversion_caller`: `0x43b157fa`, `0x43b15890`.
- Direct Thumb call xrefs to `silent_type_converter`: `0x437b6f74`, `0x43813e94`.
### Candidate interpretation
- The donor routine at `0x43813D90` reads `[r3 + 0x250]`, passes it to converter `0x4379EC04`, tests for type `2`, and stores the result in its capture object. The register base is obtained through an earlier helper/object load; this confirms a donor candidate path, not an A7-equivalent consumer.
- The additional exact field write at `0x437AAFC4` is in a bulk state-initialization sequence: `r4` is constructed as `0x43EA1D84`, `r5` is set to zero, and `r5` is stored at `[r4 + 0x250]` among many other field initializations. It is not a reader.
## Conclusion
The setter's own PC-relative construction and store are recovered and verified in both images. Each image also has a separately resolved bulk-initialization write of zero to the same state field; the other exact-address access is a halfword store at the state-block base. No exact-address read was found by the modeled literal-plus-PC and simple-MOV alias tracker. Offset-only candidates remain unresolved; the prominent A7 candidate uses a caller-supplied stack pointer whose identity is not established.
## Next investigation
Trace the pointer passed in the A7 candidate's `sp + 8` argument slot back through its five direct-call contexts (three calls pass `r5`, two pass `r6`), prioritizing any producer that resolves to the setter state block. If that does not establish identity, close the A7S donor object's origin and compare the corresponding A7 capture-state construction; do not expand another global displacement scan.
## Limitations
- Whole-image Thumb/ARM sweeps are linear candidate scans; code/data boundaries and runtime reachability are not established by a decoded instruction alone.
- The relative-address tracker handles a literal load, a nearby ADD-PC, and simple MOV aliases; it does not model stack spills, indirect global loads, callee side effects, or arbitrary register arithmetic.
- No ELF relocation table exists in these raw av-cam.bin images; relocation-based conclusions are unavailable for this input format.
- A field-displacement match is not a state-object identity. Candidate readers require proof that their base aliases the setter-derived block.
- No sensor-readout semantics, complete capture-policy path, or mechanical-curtain behavior is established.
