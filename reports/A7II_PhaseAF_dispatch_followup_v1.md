# PhaseAF state-conversion and callback-path follow-up

Tool SHA-256: `c3b3f3e6804ddd0923fa808ee45e3426534271d3f93a2e6f9f617d89d3ca9141`
A7 II AV-CAM SHA-256: `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`

## Corrected S1 indexed load

The earlier resolver discarded register state at a conditional branch. This version retains values only along sequential fall-through and resets state at code discontinuities and unconditional transfers.

- `0x230d22`: base `0xb87280` + index `0x8e38` = `0xb900b8`; loaded word `0x4403575b`.

## Explicit helper roots

### `0x2f3444` — state_conversion_helper_2F3444
10 instructions, 2 blocks; 1 direct-call instructions.
- `0x2f3446` bl -> `0x1c9edc` (direct).
- ADD-PC `0x2f3450` computes `0x6dacac`; image offset `0x6dacac`.

### `0x1bac60` — timestamp_or_clock_helper_1BAC60
3 instructions, 1 blocks; 0 direct-call instructions.

### `0x4b6940` — memory_or_copy_helper_4B6940
11 instructions, 3 blocks; 1 direct-call instructions.
- `0x4b6d54` bl -> `0x4b713c` (direct).

### `0x237bc` — recorder_secondary_helper_237BC
9 instructions, 1 blocks; 1 direct-call instructions.
- `0x237cc` blx -> `r3` (indirect).
- ADD-PC `0x237c2` computes `0xb87280`; image offset `0xb87280`.
- Indexed load `0x237c4` -> image offset `0xb8d01c`, word `0x43541000`.

## Callback pointer-chain candidates

- Global cell `0xb8d01c` contains `0x43541000`; root file offset `0x0`.
  - First dereference: `{'cell_file_offset': '0x14', 'value': '0x435410b4', 'value_file_offset': '0xb4', 'value_kind': 'linked_address'}`
  - Field `0x1d4`: `0x0` -> `0x0` (raw_image_offset_candidate).
  - Field `0x1d8`: `0x0` -> `0x0` (raw_image_offset_candidate).
  - Field `0x1f0`: `0x0` -> `0x0` (raw_image_offset_candidate).
  - Field `0x1f4`: `0x0` -> `0x0` (raw_image_offset_candidate).
- Global cell `0xb900b8` contains `0x4403575b`; root file offset `0xaf475b`.
  - First dereference: `{'cell_file_offset': '0xaf476f', 'value': '0x0', 'value_file_offset': '0x0', 'value_kind': 'raw_image_offset_candidate'}`
  - Field `0x1d4`: `0x0` -> `0x0` (raw_image_offset_candidate).
  - Field `0x1d8`: `0x0` -> `0x0` (raw_image_offset_candidate).
  - Field `0x1f0`: `0x0` -> `0x0` (raw_image_offset_candidate).
  - Field `0x1f4`: `0x0` -> `0x0` (raw_image_offset_candidate).

## Limits

- Each CFG is bounded to 40 basic blocks, 380 instructions, and a 0x20000-byte span from its root.
- The explicit roots are direct-call or tail-branch targets from the prior verified report; this is not a full call graph.
- Callback pointer chains are emitted only when each dereference maps inside the image; values are not assigned semantic names.
- A decoded helper or callback does not prove that the path is activated during normal AF operation.
- No firmware bytes are changed; no camera is accessed, flashed, or tested.
