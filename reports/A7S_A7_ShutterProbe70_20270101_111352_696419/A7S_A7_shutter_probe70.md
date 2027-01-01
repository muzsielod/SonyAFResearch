# Probe 70 — candidate table-copy helper provenance
Read-only A7/A7S hash-verified ARM/Thumb analysis; no firmware modification.

- A7: 10884172 bytes; SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`; verified.
- A7S: 11455416 bytes; SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e`; verified.

## Helper identity and complete control flow
- A7 helper: `0x43abac68` (file offset `0x579c68`), 56 bytes; CFG has 25 reachable instructions and no calls.
- A7S exact-byte match: `0x43aeeb4e` (file offset `0x5adb4e`); code signature matches byte-for-byte.
- It reads the cursor through `r3`, treats `r0` as 8-byte records, stops on a zero count byte at record `+2`, and reads a word at `+4`. For each selected byte it updates `r6` using that word and the byte index, reads `[r6-1]`, copies to `r2`, then updates the 32-bit cursor at `[r3]`. The word is not proven to be a direct pointer.
- The JSON contains the full CFG disassembly, memory operands, and returns for both helper addresses.

## Incoming references and path condition
- A7: 0 direct immediate calls; 92 bounded register-indirect candidates; raw tagged/untagged pointer-word offsets {'Thumb-tagged': [], 'untagged': []}.
  - Dominant candidate caller `0x437bc76c`: 92/92 candidate sites are reachable in the recovered CFG.
  - At `0x437bcc0a`, r0 is `0x43f7344c`; this call has helper `0x43abac68` as its candidate target only on the `CBZ r1` path (`r1 == 0`); the nonzero path assigns `0x437bc3f8`. Bounded tracking gives r3 cursor cell `0x43e4e014` (static word `0x0`) and r6 context `0x43f1ec82`. These are not verified runtime values.
- A7S: 0 direct immediate calls; 93 bounded register-indirect candidates; raw tagged/untagged pointer-word offsets {'Thumb-tagged': [], 'untagged': []}.
  - Dominant candidate caller `0x437e0974`: 93/93 candidate sites are reachable in the recovered CFG.
  - A7S also has a conditional setup: `CBZ r1` at `0x437e0982` reaches helper `0x43aeeb4e`; the nonzero path candidate is `0x437e05d4`.

## A7 candidate region
- `0x43f7344c` maps to file offset `0xa3244c` and has 1024 possible 8-byte slots. The helper's count byte terminates after 23 active records at `0x43f73504`.
- Active table words do not directly equal the known A7 setter field `0x43e2cc4c`. At the candidate call, bounded tracking gives cursor cell `0x43e4e014` with static word `0x0` and r6 `0x43f1ec82`; runtime register values and effective source reads remain unverified.

## A7S comparison and limits
A7S has an independently found exact helper-code match and is analyzed from its own references; no A7 addresses or tables are assumed to apply to it. The helper has no calls, so no capture-policy call is established. Its indirect source addresses may fall outside the mapped firmware image, and the linear-sweep call scan is not proof of runtime reachability.

- The image-wide caller scan is a linear sweep with bounded literal/register tracking; data-as-code and unmodeled dispatch can create false negatives or candidates.
- The A7 caller CFG confirms reachable BLX-register sites, but its r4 value is path-dependent at the entry r1 == 0 test; dynamic runtime reachability and entry arguments remain unknown.
- The helper's byte-source addresses depend on incoming r6 and a mutable cursor; static image bytes do not reveal runtime memory outside the mapped firmware image.
- The exact A7S byte signature establishes identical helper instructions, not identical surrounding object semantics. A7S comparisons use only its own recovered helper references and argument data.
- No conclusion is made that the neighboring embedded A7 pointers form a callback table, virtual table, or capture-state object.