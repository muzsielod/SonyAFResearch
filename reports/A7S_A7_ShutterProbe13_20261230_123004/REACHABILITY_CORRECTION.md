# Probe 13 interpretation correction — the store is conditionally reachable

This note supersedes the "Current interpretation" and corresponding reachability wording in the original Probe 13 report.

The report correctly decoded the constant-zero branch at `0x439F13C4` but did not follow its destination far enough to reconstruct the complete control-flow path.

The corrected route is:

1. `0x439F13B0` initializes `r5=0`.
2. `0x439F13C4` branches to `0x439F1620`.
3. `0x439F1620..0x439F162C` loads, increments, and stores the value at `0x43EDE784`; the prior value is retained in `r6`.
4. `0x439F162E` branches back to `0x439F13F0`.
5. When the prior counter value is zero, `CBZ r6` at `0x439F13F0` enters `0x439F13FE`, where the code constructs `0x43F9AABE` in `lr` and stores byte value 1 at `0x439F1418`.
6. The statically-zero `r5` makes `CBZ r5` at `0x439F1602` branch to `0x439F1630`, which increments the counter again and exits through `0x439F13F2`.

Therefore the store is **conditionally reachable from normal function entry** when the previous counter value is zero. It is not necessary to posit an external alternate entry. The runtime initialization and actual value of the counter have not yet been established, so this is not proof of execution on a particular camera boot.

Probe 13 separately reports a branch-pattern candidate at `0x439F1694 -> 0x439F1440`. Because its source lies outside the bounded disassembly window and the scanner examines halfword-aligned bytes, it remains unverified until Probe 14 checks its surrounding code and predecessor context.

This correction does not establish that the flag or nearby pointer-rich structure has anything to do with Silent Shutter. No link to setter state `0x43E2CA2C` / `0x43E2CC4C` or to the A7 capture pipeline has been found.

See the updated research record and E-016 for the complete qualification.
