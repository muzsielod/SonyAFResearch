# Probe 71 — helper caller arguments and A7 record layout
Read-only follow-up; both firmware hashes verified; no firmware modification.

- A7: 10884172 bytes; SHA-256 `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`.
- A7S: 11455416 bytes; SHA-256 `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e`.

## Caller evidence
- Probe 70's full-image scan found 0 direct immediate and 92 bounded register-indirect A7 helper candidates; 92 are reachable in the recovered caller CFG. A7S independently has 0 direct and 93 indirect candidates. These counts do not prove runtime calls.
- At A7 `0x437bcc0a`, `r0` is built by `0x437bcbfa` + `0x437bcc06` as table base `0x43f7344c`. `r1` is copied from `r5`; its unique reaching definition is `mov r5,r0` at `0x437bc770`, immediately after the 32-bit entry `push.w` at `0x437bc76c`; the upstream value of the caller's entry `r0` is unresolved. The helper then overwrites `r1` from `[r3]` before use.
- `r3` resolves to cursor cell `0x43e4e014`; its static image word is `0x0`. The target is conditional on caller-entry `r1 == 0`; the adjacent callsite flag test also controls whether this call is taken.

## A7 table layout and state-link check
- `0x43f7344c` contains 23 active 8-byte records. Each has a 16-bit field at `+0`, byte value `2` at `+2`, byte `0` at `+3`, and a 32-bit value at `+4`; the next record at `0x43f73504` is all zero.
- The JSON enumerates all records and mapped `+4` words. No field/value word equals the known A7 state base, setter field, or setter code. No capture-policy function/address is yet established, so this is not proof of no semantic relationship.

## A7S comparison and limits
- A7S independently has the exact helper instruction body at `0x43aeeb4e`, a separate caller candidate `0x437e0974`, and 93 bounded indirect sites. Its first candidate table is `0x44000974` with 6 active records. No A7 addresses or record semantics are projected onto A7S.
- Static call-scan candidates, register reaching definitions, and record fields do not establish execution or sensor/capture behavior.

Full instruction and record evidence is in the adjacent JSON report.