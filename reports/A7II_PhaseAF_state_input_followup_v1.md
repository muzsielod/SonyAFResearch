# PhaseAF state-input and S1 byte-target follow-up

Tool SHA-256: `858c88efea506e1812336986eadfcb6b3ab5c4c710a3f85c68ebaf43dfce6784`
A7 II AV-CAM SHA-256: `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`

## Bounded traces

### `0x1c90c0` — state_input_probe_1C90C0
4 instructions; 1 blocks; truncated=False.
Calls: none

- `0x1c90c0` `ldr r0, [pc, #4]`
- `0x1c90c2` `add r0, pc`
- `0x1c90c4` `ldr r0, [r0]`
- `0x1c90c6` `bx lr`

### `0x5e3334` — state_mode_branch_5E3334
24 instructions; 6 blocks; truncated=False.
Calls: `0x5e3336 -> 0x5e3310`, `0x5e3324 -> 0x1eda0c`, `0x5e32f6 -> 0x1c9130`, `0x5e32fe -> 0x1c9ea8`

- `0x5e3334` `push {r4, lr}`
- `0x5e3336` `bl #0x5e3310`
- `0x5e333a` `cbnz r0, #0x5e3344`
- `0x5e333c` `pop.w {r4, lr}`
- `0x5e3340` `b.w #0x5e3322`
- `0x5e3344` `movs r0, #1`
- `0x5e3346` `pop {r4, pc}`
- `0x5e3322` `push {r4, lr}`
- `0x5e3324` `bl #0x1eda0c`
- `0x5e3328` `cbz r0, #0x5e3332`
- `0x5e332a` `pop.w {r4, lr}`
- `0x5e332e` `b.w #0x5e32f4`
- `0x5e3332` `pop {r4, pc}`
- `0x5e32f4` `push {r3, lr}`
- `0x5e32f6` `bl #0x1c9130`
- `0x5e32fa` `cmp r0, #5`
- `0x5e32fc` `bne #0x5e330c`
- `0x5e32fe` `bl #0x1c9ea8`
- `0x5e3302` `rsbs.w r0, r0, #1`
- `0x5e3306` `it lo`
- `0x5e3308` `movs r0, #0`
- `0x5e330a` `pop {r3, pc}`
- `0x5e330c` `movs r0, #0`
- `0x5e330e` `pop {r3, pc}`

### `0x3e65fc` — state_mode_branch_3E65FC
6 instructions; 1 blocks; truncated=False.
Calls: none

- `0x3e65fc` `ldr r3, [pc, #8]`
- `0x3e65fe` `ldr r2, [pc, #0xc]`
- `0x3e6600` `add r3, pc`
- `0x3e6602` `ldr r3, [r3, r2]`
- `0x3e6604` `ldrb r0, [r3]`
- `0x3e6606` `bx lr`

## S1 byte-store destination

Cell `0xb900b8` contains `0x4403575b`, mapped to `0xaf475b`; low bit set=True.
This address is used by `STRB r1,[r3]` at `0x230D26`; the window is data, not code.

## Limits

- Static image contents may differ from runtime-initialized memory.
- CFGs are bounded to 40 blocks, 360 instructions, and 0x18000 bytes per root.
- Roots are explicit targets from the previous report; this is not a full call graph.
- The odd byte-store address is not classified as a code pointer solely from its low bit.
- No firmware bytes are changed; no camera is accessed, flashed, or tested.
