# A7 / A7 II PhaseAF helper and virtual-dispatch trace

Read-only bounded Thumb traces from RTTI-validated methods and existing direct-call edges. Direct calls are recorded, not recursively followed unless explicitly seeded.

Tool SHA-256: 3af72d2fd4205ff2b16001c904bb4955c9a8259cb97e298ab2daa00cb01d962b
RTTI SHA-256: c41da9f705bf296383260bfeb523ff420f82e957d0c4643f02cdbd1e650ce6d0
Codeflow SHA-256: 34c6ab5886dc3673ed173c9a47d73705084a555d7d3fa63b3d97d8b17f0f8816

## A7

Input verified: 10884172 bytes; SHA-256 2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54.
Validated RTTI methods: 2; validated direct-call edges: 3.

- 0x570204 (S1_slot5): 15 instructions, 5 blocks, 0 direct calls, 1 indirect/table transfers.
- 0x570340 (selector_slot6): 42 instructions, 5 blocks, 4 direct calls, 0 indirect/table transfers.
  - 0x570348 -> 0x56ee78
  - 0x570352 -> 0x56ee78
  - 0x57037e -> None
  - 0x57039a -> None
- 0x570314 (Enter_slot10): 20 instructions, 3 blocks, 1 direct calls, 0 indirect/table transfers.
  - 0x570328 -> 0x56ee78
- 0x56ee78 (copy_helper): 15 instructions, 1 blocks, 0 direct calls, 0 indirect/table transfers.

Slot-8 virtual-dispatch candidates: []

See JSON for disassembly and literal references.

## A7 II

Input verified: 12127544 bytes; SHA-256 412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4.
Validated RTTI methods: 4; validated direct-call edges: 5.

- 0x35ced4 (S1_slot5): 55 instructions, 8 blocks, 3 direct calls, 0 indirect/table transfers.
  - 0x35cefa -> 0x2f09d0
  - 0x35cf10 -> 0x230cf4
  - 0x35cf34 -> 0x230cf4
- 0x2f09d0 (S1_helper_2F09D0): 4 instructions, 1 blocks, 0 direct calls, 0 indirect/table transfers.
- 0x230cf4 (S1_helper_230CF4): 103 instructions, 6 blocks, 11 direct calls, 0 indirect/table transfers.
  - 0x230d4e -> 0x5dd8ec
  - 0x230d6a -> 0x5dd8ec
  - 0x230d7c -> 0x23848
  - 0x230d98 -> 0x230c54
  - 0x230daa -> 0x230c98
  - 0x230db2 -> 0x23784
  - 0x230dc0 -> 0x23848
  - 0x230dda -> 0x230c54
  - 0x230de0 -> 0x230c98
  - 0x230de8 -> 0x237a0
  - 0x230df0 -> 0x23864
- 0x5fef66 (state_init_5FEF66): 4 instructions, 1 blocks, 1 direct calls, 0 indirect/table transfers.
  - 0x5fef68 -> 0x2f3460
- 0x35cea8 (TrackSelect_slot1): 18 instructions, 3 blocks, 1 direct calls, 0 indirect/table transfers.
  - 0x35cec0 -> 0x5fef66
- 0x618f86 (Enter_slot1): 7 instructions, 1 blocks, 1 direct calls, 0 indirect/table transfers.
  - 0x618f8e -> 0x5fef66
- 0x618fc8 (shared_dispatcher_slot8): 35 instructions, 3 blocks, 4 direct calls, 0 indirect/table transfers.
  - 0x618fd0 -> 0x5ff824
  - 0x618ffc -> None
  - 0x619006 -> None
  - 0x619010 -> None

Slot-8 virtual-dispatch candidates: []

See JSON for disassembly and literal references.

## Limits

- Each CFG is bounded to 48 blocks, 420 instructions, and 0x20000 bytes from its root.
- The virtual slot-8 caller scan covers only the prior seeded AF state functions and new explicit roots; absence does not exclude other callers.
- Static traces do not prove runtime execution, object identity, algorithm semantics, or a measurable AF improvement.
- No firmware bytes are changed; no backport or camera-side test is performed.
