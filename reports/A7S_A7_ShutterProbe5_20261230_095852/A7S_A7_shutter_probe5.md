# A7 / A7S Silent-Shutter Probe 5

Generated: `2026-12-30T07:58:58+00:00` (UTC)

Read-only static analysis. Firmware images were hash-verified and not modified.

## State block derivation

| Image | State block | State field | Displacement | Load/store candidates | Raw pointer refs | Literal refs |
|---|---:|---:|---:|---:|---:|---:|
| A7S | `0x43EA1D84` | `0x43EA1FD4` | `0x00000250` | 134 | 0 | 0 |
| A7 | `0x43E2CA2C` | `0x43E2CC4C` | `0x00000220` | 111 | 0 | 0 |

## Highest-ranked field-access candidates

### A7S

| VA | Access | Instruction | Score | Calls | Tests |
|---:|---|---|---:|---:|---:|
| `0x437CB526` | read | `ldr.w r0, [r4, #0x250]` | 9 | 1 | 1 |
| `0x437EE6E0` | read | `ldrh.w r3, [r4, #0x250]` | 9 | 1 | 1 |
| `0x43813E90` | read | `ldr.w r0, [r3, #0x250]` | 9 | 1 | 1 |
| `0x43666EDC` | read | `ldr.w r1, [r5, #0x250]` | 7 | 2 | 1 |
| `0x4384C5DA` | read | `ldr.w r7, [r0, #0x250]` | 7 | 1 | 1 |
| `0x439AE338` | read | `ldr.w r3, [r7, #0x250]` | 7 | 1 | 1 |
| `0x43556F3E` | read | `ldrh.w r1, [sp, #0x250]` | 6 | 1 | 0 |
| `0x4361537E` | read | `ldrb.w r3, [r5, #0x250]` | 6 | 1 | 0 |
| `0x436263A8` | read | `ldr.w r0, [r0, #0x250]` | 6 | 2 | 0 |
| `0x436263E0` | read | `ldr.w r0, [r5, #0x250]` | 6 | 1 | 0 |
| `0x436263F6` | read | `ldr.w r0, [r5, #0x250]` | 6 | 2 | 0 |
| `0x43626436` | read | `ldr.w r0, [r5, #0x250]` | 6 | 1 | 0 |
| `0x43649E6C` | read | `ldrb.w r3, [r4, #0x250]` | 6 | 1 | 0 |
| `0x43659CDA` | read | `ldr.w r2, [r4, #0x250]` | 6 | 1 | 0 |
| `0x4366394C` | read | `ldr.w r1, [r5, #0x250]` | 6 | 1 | 0 |
| `0x43663AE8` | read | `ldr.w r1, [r5, #0x250]` | 6 | 1 | 0 |
| `0x4366497C` | read | `ldr.w r1, [r7, #0x250]` | 6 | 1 | 0 |
| `0x43665E3E` | read | `ldr.w r1, [r4, #0x250]` | 6 | 1 | 0 |
| `0x43693136` | read | `ldrsh.w r2, [sl, #0x250]` | 6 | 1 | 0 |
| `0x436A1340` | read | `ldr.w sl, [pc, #0x250]` | 6 | 1 | 0 |

### A7

| VA | Access | Instruction | Score | Calls | Tests |
|---:|---|---|---:|---:|---:|
| `0x4368CD60` | read | `ldr.w r3, [r3, #0x220]` | 9 | 1 | 1 |
| `0x4368D318` | read | `ldr.w r3, [r3, #0x220]` | 9 | 1 | 1 |
| `0x43834744` | read | `ldrb.w r0, [r2, #0x220]` | 9 | 1 | 1 |
| `0x43A84A2E` | read | `ldr.w r3, [r3, #0x220]` | 9 | 1 | 1 |
| `0x43A8B1D4` | read | `ldr.w r3, [r3, #0x220]` | 9 | 1 | 1 |
| `0x4385C2E2` | read | `ldrh.w r2, [r4, #0x220]` | 7 | 1 | 1 |
| `0x43A4B596` | read | `ldr.w r0, [r6, #0x220]` | 7 | 1 | 1 |
| `0x435F5DF8` | read | `ldrb.w r1, [r4, #0x220]` | 6 | 2 | 0 |
| `0x43603DAA` | read | `ldr.w fp, [pc, #0x220]` | 6 | 1 | 0 |
| `0x43614558` | read | `ldr.w r3, [r4, #0x220]` | 6 | 1 | 0 |
| `0x43654874` | read | `ldr.w fp, [r8, #0x220]` | 6 | 1 | 0 |
| `0x4367A022` | read | `ldr.w r8, [pc, #0x220]` | 6 | 1 | 0 |
| `0x436841EA` | read | `ldr.w r3, [r3, #0x220]` | 6 | 2 | 0 |
| `0x43685690` | read | `ldr.w r3, [r3, #0x220]` | 6 | 2 | 0 |
| `0x4368D046` | read | `ldr.w r3, [r3, #0x220]` | 6 | 1 | 0 |
| `0x436E9462` | read | `ldr.w r8, [r5, #0x220]` | 6 | 3 | 0 |
| `0x437078D2` | read | `ldrb.w r3, [r0, #0x220]` | 6 | 3 | 0 |
| `0x437AB48A` | read | `ldrb.w r3, [r4, #0x220]` | 6 | 0 | 1 |
| `0x438863B0` | read | `ldrh.w lr, [r4, #0x220]` | 6 | 1 | 0 |
| `0x438C97DA` | read | `ldrh.w r0, [r3, #0x220]` | 6 | 2 | 0 |

## A7S selector table cross-check

- Address: `0x43BC1658` (file offset `0x00680658`)
- Decoded little-endian 32-bit words: `[0, 2]`
- Expected `[0, 2]`: **True**

## Interpretation limits

- Matching field offsets are broad candidates; they do not prove the base register points to the setter's state block.
- Local instruction windows and call/test counts help rank candidates but do not establish function identity or reachability.
- A7S addresses are comparison anchors only. They are not assumed to map to A7 functions.
- No conclusion about electronic capture or physical curtain suppression follows from this probe alone.

Full instruction windows, pointer references, anchor disassemblies, and table candidates are in the JSON report.
