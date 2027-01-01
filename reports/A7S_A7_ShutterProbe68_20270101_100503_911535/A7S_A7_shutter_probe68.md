# Probe 68 — A7 candidate-reader caller provenance
Read-only, hash-verified Thumb direct-call scan and bounded argument alias review.

- A7 input: 10884172 bytes; SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`; verified.
- A7S identity cross-check: 11455416 bytes; SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e`; verified.
- A7 linear-sweep instructions: Thumb 4,757,539; ARM 2,721,043.
- Candidate reader: `0x43834728`; its five direct callers pass the candidate pointer in `sp + 8`.

## Wrapper functions and their callers
### `wrapper_1` at `0x437bb984`
- Inner reader call: `0x437bbb98`; forwards entry `r3` through `r5` to its stack `+8` argument: `True`.
- Direct call xrefs: THUMB 0; ARM 0.
- Embedded Thumb function-pointer words at `0xa32378` / `0x43f73378`; surrounding data structure is unresolved.
### `wrapper_2` at `0x437bbc78`
- Inner reader call: `0x437bbe3c`; forwards entry `r3` through `r5` to its stack `+8` argument: `True`.
- Direct call xrefs: THUMB 0; ARM 0.
- Embedded Thumb function-pointer words at `0xa323a8` / `0x43f733a8`; surrounding data structure is unresolved.
### `wrapper_3` at `0x437bc0c8`
- Inner reader call: `0x437bc1a4`; forwards entry `r3` through `r6` to its stack `+8` argument: `True`.
- Direct call xrefs: THUMB 0; ARM 0.
- Embedded Thumb function-pointer words at `0xa32440` / `0x43f73440`; surrounding data structure is unresolved.
### `wrapper_4` at `0x43846310`
- Inner reader call: `0x4384642a`; forwards entry `r3` through `r6` to its stack `+8` argument: `True`.
- Direct call xrefs: THUMB 0; ARM 0.
- No exact embedded Thumb function-pointer word found.
### `wrapper_5` at `0x43846b80`
- Inner reader call: `0x43846db0`; forwards entry `r3` through `r5` to its stack `+8` argument: `True`.
- Direct call xrefs: THUMB 0; ARM 0.
- Embedded Thumb function-pointer words at `0xa47c6c` / `0x43f88c6c`; surrounding data structure is unresolved.

## Conclusion
Each observed inner reader call is inside a wrapper that copies entry `r3` to `r5` or `r6` and passes it at the reader's stack `+8` slot. No direct ARM/Thumb BL/BLX xrefs to these five wrapper entries were recovered. Four entries have exact Thumb function-pointer words in opaque embedded data; their dispatch consumer and relation to the LIRO state block remain unresolved.

## Limits
- The full-image ARM/Thumb scans are linear sweeps; function boundaries and runtime reachability are not proven by a decoded instruction.
- Callsite alias recovery is bounded to the preceding 48 decoded instructions and does not model stack spills, branch paths, indirect calls, or callee side effects.
- A known absolute alias is reported only when a literal-plus-PC construction or a supported MOV/ADD alias resolves inside that bounded window.
- No conclusion about the A7S equivalent wrapper or capture semantics is made by this A7-focused probe.
