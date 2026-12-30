# PhaseAF state-table and indirect-member data follow-up

Tool SHA-256: `859676aacd8a5019115ac3c839a8e64647f4a4d8c264666e3412a2fc6bae4100`
A7 II AV-CAM SHA-256: `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`

## State mapping tables

### `state_mapping_table_2F3444` at `0x6dacac`
- Index 0: `0x0` (scalar_or_unresolved_value; Thumb bit=None).
- Index 1: `0x1` (scalar_or_unresolved_value; Thumb bit=None).
- Index 2: `0x2` (scalar_or_unresolved_value; Thumb bit=None).
- Index 3: `0x3` (scalar_or_unresolved_value; Thumb bit=None).

### `state_mapping_table_2F3460` at `0x6dacbc`
- Index 0: `0x1` (scalar_or_unresolved_value; Thumb bit=None).
- Index 1: `0x2` (scalar_or_unresolved_value; Thumb bit=None).
- Index 2: `0x3` (scalar_or_unresolved_value; Thumb bit=None).

## Shared indirect member chain

Lookup cell `0xb8d01c` contains `0x43541000`.
The helper dereferences `[root+0x14]`; the resulting member base and the sampled member slots are in JSON.

- Member `0x1d4` at cell `0x288`: `0x0`; null_pointer (null_pointer).
- Member `0x1d8` at cell `0x28c`: `0x0`; null_pointer (null_pointer).
- Member `0x1dc` at cell `0x290`: `0x0`; null_pointer (null_pointer).
- Member `0x1f0` at cell `0x2a4`: `0x0`; null_pointer (null_pointer).
- Member `0x1f4` at cell `0x2a8`: `0x0`; null_pointer (null_pointer).

## S1 byte-store destination

Cell `0xb900b8` contains `0x4403575b` -> file offset `0xaf475b` (linked_address).
The earlier S1 helper uses this value as the base of a byte store. The window is a data inspection only; it is not decoded as code.

## Additional bounded function traces

### `0x1c9edc` — state_input_source_1C9EDC
32 instructions, 5 blocks; truncated=False.
Calls: `0x1c9ede -> 0x1c90c0`, `0x1c9eee -> 0x3e65fc`, `0x1c9f02 -> 0x5e3334`
- `0x1c9edc` `push {r4, lr}`
- `0x1c9ede` `bl #0x1c90c0`
- `0x1c9ee2` `ldr r4, [pc, #0x44]`
- `0x1c9ee4` `add r4, pc`
- `0x1c9ee6` `cmp r0, #1`
- `0x1c9ee8` `beq #0x1c9f02`
- `0x1c9eea` `cmp r0, #2`
- `0x1c9eec` `bne #0x1c9f1e`
- `0x1c9eee` `bl #0x3e65fc`
- `0x1c9ef2` `subs r0, #1`
- `0x1c9ef4` `cmp r0, #2`
- `0x1c9ef6` `bhi #0x1c9f22`
- `0x1c9ef8` `ldr r3, [pc, #0x30]`
- `0x1c9efa` `add r3, pc`
- `0x1c9efc` `ldr.w r0, [r3, r0, lsl #2]`
- `0x1c9f00` `pop {r4, pc}`
- `0x1c9f02` `bl #0x5e3334`
- `0x1c9f06` `cbz r0, #0x1c9f24`
- `0x1c9f08` `ldr r3, [pc, #0x24]`
- `0x1c9f0a` `ldr r3, [r4, r3]`
- `0x1c9f0c` `ldr r0, [r3]`
- `0x1c9f0e` `cbz r0, #0x1c9f24`
- `0x1c9f10` `ldrb.w r0, [r0, #0x106]`
- `0x1c9f14` `cmp r0, #1`
- `0x1c9f16` `ite eq`
- `0x1c9f18` `movs r0, #2`
- `0x1c9f1a` `movs r0, #1`
- `0x1c9f1c` `pop {r4, pc}`
- `0x1c9f1e` `movs r0, #0`
- `0x1c9f20` `pop {r4, pc}`
- `0x1c9f22` `movs r0, #1`
- `0x1c9f24` `pop {r4, pc}`

### `0x1bac60` — external_global_field_getter_1BAC60
3 instructions, 1 blocks; truncated=False.
- `0x1bac60` `ldr r3, [pc, #4]`
- `0x1bac62` `ldr.w r0, [r3, #0xe0]`
- `0x1bac66` `bx lr`

## Limits

- The image identity and prior-report anchors are checked before analysis.
- Function traces are bounded to 36 blocks, 320 instructions, and 0x18000 bytes per root.
- The data-cell reads describe the static AV-CAM file image; runtime initialization may change these cells.
- A member value is only a code-pointer candidate when its address maps into the image and its low bit is consistent with Thumb; actual invocation is not proven.
- The byte-store target is reported as an address used by STRB, not assumed to be a function pointer.
- No firmware bytes are changed; no camera is accessed, flashed, or tested.
