# A7 / A7S Silent-Shutter Probe 11

Generated: `2026-12-30T09:41:52+00:00` UTC
Python: `3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)]`
Capstone: `5.0.7`

Read-only static reconnaissance. Firmware files were checked against exact expected size and SHA-256 before analysis.

## Question

Probe 10 Fixed recovered two nearby A7 PC-relative bases (`0x43F9AABE` and `0x43F9AAC0`), selected register-indexed reads, and several values loaded from those locations. Probe 11 searches the full A7 image for raw references, PC-relative literal/ADR xrefs, and MOVW/MOVT immediate construction candidates, and maps the nearby data bytes.

## Firmware identity

- A7 size: `10884172` bytes; SHA-256: `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`
- A7S size: `11455416` bytes; SHA-256: `b857d33879d610abd185148d676de7ea0f753af3a08389994e788d617925103e`
- A7 image VA range: `0x43541000` .. `0x43FA244C` (exclusive end)

## Raw references to address/value anchors

Counts below are exact little-endian 32-bit byte-pattern occurrences, including unaligned offsets. They are not code xrefs.

| Anchor | Value | Occurrences |
|---|---:|---:|
| `computed_base_A` | `0x43F9AABE` | 0 |
| `computed_base_B` | `0x43F9AAC0` | 1 |
| `effective_read_A` | `0x43F9AEBE` | 0 |
| `effective_read_B` | `0x43F9AEC0` | 0 |
| `indexed_read_5B94` | `0x43FA0654` | 0 |
| `indexed_read_66EC` | `0x43FA11AC` | 0 |
| `indexed_read_0A3C` | `0x43F9B4FA` | 0 |
| `indexed_read_15F0` | `0x43F9C0AE` | 0 |
| `loaded_value_A` | `0xC21443F1` | 1 |
| `loaded_object_1` | `0x43EEEFB8` | 2 |
| `loaded_object_2` | `0x43DB6BA8` | 1 |
| `loaded_object_3` | `0x43EEC214` | 2 |
| `loaded_value_B` | `0x36F843B1` | 1 |
| `loaded_value_C` | `0x355843F4` | 1 |
| `setter_state_block` | `0x43E2CA2C` | 0 |
| `setter_state_field` | `0x43E2CC4C` | 0 |
| `setter_handler_thumb` | `0x43784C61` | 1 |
| `wrapper_1_thumb` | `0x437BB985` | 1 |
| `wrapper_2_thumb` | `0x437BBC79` | 1 |
| `wrapper_3_thumb` | `0x437BC0C9` | 1 |
| `wrapper_4_thumb` | `0x43846311` | 0 |
| `wrapper_5_thumb` | `0x43846B81` | 1 |

### Probe 10 literal constants

The corrected Probe 10 wrapper literal slots are checked independently for raw occurrences. Each occurrence still needs an instruction/pool-context check.

| Slot label | Literal VA | Value | Raw occurrences |
|---|---:|---:|---:|
| `base_A_from_wrapper_1` | `0x437BBC70` | `0x007DF122` | 1 |
| `base_B_from_wrapper_2` | `0x437BBEEC` | `0x007DEE34` | 1 |
| `base_A_from_wrapper_3` | `0x437BC1FC` | `0x007DE9DE` | 1 |
| `base_A_from_wrapper_4` | `0x43846484` | `0x00754792` | 1 |
| `base_A_from_wrapper_5` | `0x43846DEC` | `0x00753F2E` | 1 |
| `offset_0x400_w1` | `0x437BBC74` | `0x00000400` | 1579 |
| `offset_0x400_w2` | `0x437BBEF8` | `0x00000400` | 1579 |
| `offset_0x400_w3` | `0x437BC200` | `0x00000400` | 1579 |
| `offset_0x400_w4` | `0x43846488` | `0x00000400` | 1579 |
| `offset_0x0A3C_w5` | `0x43846DF0` | `0x00000A3C` | 38 |
| `offset_0x15F0_w5` | `0x43846DF4` | `0x000015F0` | 84 |
| `offset_0x0400_w5` | `0x43846DF8` | `0x00000400` | 1579 |

## Full-image PC-relative reference scan

Candidate counts: `{"adr16": 0, "ldr_literal16": 10, "ldr_literal32_positive": 2}`.

These are halfword-pattern matches whose calculated PC-relative target equals one of the known base, object, state, wrapper, or literal-slot addresses. Candidate instruction bytes and nearby disassembly are included in the JSON report. Because the scan traverses code and data alike, each hit must be validated in its containing function.

## MOVW/MOVT construction scan

- Candidate same-register MOVW/MOVT pairs within 0x40 bytes: 1
- Candidate immediate-half instructions retained: 427

The scanner tests every halfword position. It reports candidate constructions for in-image target addresses only. These are not verified executable sequences until their code location, control flow, and instruction pairing are confirmed.

## Focused data region around the computed bases

The JSON includes a byte dump and aligned 32-bit words spanning `0x43F9AA80..0x43F9AF80`. This covers both computed bases and the `+0x400` reads at `0x43F9AEBE` and `0x43F9AEC0`, so the two-byte offset difference can be inspected directly.

```text
43F9AA80  0A 77 24 5D 6D 2E 6B 7B 27 7F 6F 3F 7A 53 7C 5B  .w$]m.k{'.o?zS|[
43F9AA90  1B 00 18 78 01 FF 02 01 01 01 01 00 00 00 00 00  ...x............
43F9AAA0  00 00 00 00 00 00 01 00 00 00 00 00 00 00 00 00  ................
43F9AAB0  00 00 01 01 01 01 01 01 01 01 01 01 01 01 01 00  ................
43F9AAC0  01 00 00 00 00 00 00 00 05 04 A2 43 A1 AE A6 43  ...........C...C
43F9AAD0  98 3D F6 43 8B 86 A4 43 20 20 F1 43 B9 F2 7E 43  .=.C...C  .C..~C
43F9AAE0  58 86 F9 43 A0 5D F4 43 5C 48 F1 43 E3 BB C9 43  X..C.].C\H.C...C
43F9AAF0  48 C0 F4 43 40 F1 F4 43 E8 80 F4 43 20 03 E0 43  H..C@..C...C ..C
43F9AB00  30 8D F4 43 BB 91 AB 43 88 06 F4 43 10 93 D6 43  0..C...C...C...C
43F9AB10  80 BF F3 43 6A 48 F1 43 73 23 A1 43 E4 3B E4 43  ...CjH.Cs#.C.;.C
43F9AB20  90 94 E1 43 24 BF EF 43 70 94 D6 43 87 44 AE 43  ...C$..Cp..C.D.C
43F9AB30  68 5E F4 43 CF 02 A2 43 00 A8 F4 43 20 B4 F4 43  h^.C...C...C ..C
43F9AB40  9A 4A F2 43 24 D9 F5 43 68 97 F4 43 CD 1E F2 43  .J.C$..Ch..C...C
43F9AB50  43 88 A4 43 84 F3 F7 43 30 C0 BE 43 48 98 F8 43  C..C...C0..CH..C
43F9AB60  4C 7D F8 43 00 00 00 00 B8 2B F4 43 20 92 F4 43  L}.C.....+.C ..C
43F9AB70  00 84 EE 43 A4 F3 DD 43 B0 2E DE 43 30 88 F4 43  ...C...C...C0..C
43F9AB80  0C 46 E2 43 06 25 F2 43 E5 EB 97 43 4C 15 F2 43  .F.C.%.C...CL..C
43F9AB90  B4 49 E4 43 EE D9 BE 43 08 2F DE 43 18 C4 F3 43  .I.C...C./.C...C
43F9ABA0  14 F6 DD 43 AC 35 F2 43 79 AF 95 43 F0 B5 F4 43  ...C.5.Cy..C...C
43F9ABB0  DB 8C AE 43 CC 1D E9 43 4D 15 67 43 A0 31 F4 43  ...C...CM.gC.1.C
43F9ABC0  F0 1C EC 43 05 EB 97 43 8D B0 6E 43 F8 7B F4 43  ...C...C..nC.{.C
43F9ABD0  32 80 F1 43 49 66 69 43 62 F0 EF 43 4D 1D 8E 43  2..CIfiCb..CM..C
43F9ABE0  BD 70 AE 43 E0 B4 E0 43 B4 16 F9 43 6C 7E EA 43  .p.C...C...Cl~.C
43F9ABF0  EA 65 EE 43 C0 56 F4 43 D3 31 A1 43 E4 7C F2 43  .e.C.V.C.1.C.|.C
43F9AC00  F4 D5 ED 43 7D CA F1 43 31 70 69 43 FC 22 E1 43  ...C}..C1piC.".C
43F9AC10  BF 80 F1 43 88 0E ED 43 B0 8A F4 43 09 32 F1 43  ...C...C...C.2.C
43F9AC20  78 F9 F4 43 F3 FD A0 43 D9 A5 54 43 E0 A3 F3 43  x..C...C..TC...C
43F9AC30  60 CF E2 43 58 BB F4 43 FD 37 98 43 C0 94 F4 43  `..CX..C.7.C...C
43F9AC40  A4 AD E0 43 D0 98 F3 43 94 59 EA 43 C5 7F F1 43  ...C...C.Y.C...C
43F9AC50  F8 21 F7 43 60 CC F3 43 D0 06 F5 43 3C 83 F5 43  .!.C`..C...C<..C
43F9AC60  2C B0 E1 43 3C 0D EC 43 08 5C F4 43 20 D4 F4 43  ,..C<..C.\.C ..C
43F9AC70  00 02 F5 43 57 80 F1 43 B0 10 F4 43 A8 04 F4 43  ...CW..C...C...C
43F9AC80  D7 E4 B3 43 BA DD BE 43 54 28 F2 43 18 31 F4 43  ...C...CT(.C.1.C
43F9AC90  10 D9 F3 43 7C 85 F9 43 E8 D5 E2 43 CC 18 E9 43  ...C|..C...C...C
43F9ACA0  B1 60 AE 43 28 C1 DE 43 08 D7 EC 43 22 CD EF 43  .`.C(..C...C"..C
43F9ACB0  18 9E F3 43 65 E9 97 43 80 E0 F4 43 79 99 AC 43  ...Ce..C...Cy..C
43F9ACC0  A5 EA 97 43 6F 85 B2 43 CD 64 67 43 03 54 F2 43  ...Co..C.dgC.T.C
43F9ACD0  3A CD EF 43 58 D7 F3 43 64 20 EE 43 DC 21 F6 43  :..CX..Cd .C.!.C
43F9ACE0  5D 18 F1 43 30 CA F3 43 60 BB F3 43 73 15 F2 43  ]..C0..C`..Cs..C
43F9ACF0  88 B1 F3 43 60 4C DB 43 D1 6F 69 43 CC 3C E9 43  ...C`L.C.oiC.<.C
43F9AD00  25 4B 67 43 A0 94 E1 43 44 0C E3 43 80 A3 D2 43  %KgC...CD..C...C
43F9AD10  69 47 AE 43 68 FF F3 43 A4 0E ED 43 75 23 A7 43  iG.Ch..C...Cu#.C
43F9AD20  31 80 A4 43 38 99 E8 43 B8 85 F9 43 A5 15 F2 43  1..C8..C...C...C
43F9AD30  F0 D3 F3 43 CD 98 F1 43 28 BE F4 43 5D 98 AB 43  ...C...C(..C]..C
43F9AD40  88 88 F4 43 28 BB F4 43 00 56 F4 43 B8 D8 F4 43  ...C(..C.V.C...C
43F9AD50  AF A5 F9 43 74 C0 BE 43 A4 30 F7 43 28 82 F4 43  ...Ct..C.0.C(..C
43F9AD60  60 97 F3 43 90 7F B7 43 3E FE F1 43 A0 D8 B4 43  `..C...C>..C...C
43F9AD70  A0 3E F6 43 88 15 F2 43 50 97 F3 43 C7 4C AE 43  .>.C...CP..C.L.C
43F9AD80  C8 84 F4 43 15 FE 66 43 24 18 E9 43 14 9A E1 43  ...C..fC$..C...C
43F9AD90  C0 D5 F3 43 29 5E AE 43 30 0B F4 43 03 2A F1 43  ...C)^.C0..C.*.C
43F9ADA0  C8 72 EF 43 F4 87 F2 43 AC DC BE 43 50 D0 F3 43  .r.C...C...CP..C
43F9ADB0  42 80 F1 43 42 15 F2 43 34 2F DE 43 0D 6A AE 43  B..CB..C4/.C.j.C
43F9ADC0  C0 39 E9 43 50 95 F4 43 83 15 F2 43 58 B0 F4 43  .9.CP..C...CX..C
43F9ADD0  FC 3D E9 43 D0 E2 F4 43 A8 84 F4 43 C0 D3 F3 43  .=.C...C...C...C
43F9ADE0  20 DB F3 43 66 48 EE 43 C0 01 F5 43 64 87 F2 43   ..CfH.C...Cd..C
43F9ADF0  F7 15 F2 43 7F 18 A1 43 9D 15 F2 43 03 6C F2 43  ...C...C...C.l.C
43F9AE00  90 3E E2 43 2D 97 57 43 94 F2 DD 43 81 22 8E 43  .>.C-.WC...C.".C
43F9AE10  50 15 F2 43 E3 35 AE 43 49 FC 7E 43 80 0B F7 43  P..C.5.CI.~C...C
43F9AE20  3D 92 F1 43 6C AE E6 43 32 CD EF 43 2C 17 E9 43  =..Cl..C2..C,..C
43F9AE30  B0 CD F4 43 38 21 BA 43 D9 93 66 43 05 E8 A0 43  ...C8!.C..fC...C
43F9AE40  00 A8 E8 43 A4 EE EA 43 13 16 F2 43 FC 72 DD 43  ...C...C...C.r.C
43F9AE50  A0 87 F4 43 A4 80 F1 43 B9 24 F2 43 29 8A 98 43  ...C...C.$.C)..C
43F9AE60  51 41 91 43 40 85 F1 43 28 F3 F4 43 4B 39 AE 43  QA.C@..C(..CK9.C
43F9AE70  40 CA F3 43 25 D1 78 43 AC 42 E2 43 90 D7 F3 43  @..C%.xC.B.C...C
43F9AE80  98 DE E2 43 A5 48 AE 43 10 83 EE 43 50 56 F4 43  ...C.H.C...CPV.C
43F9AE90  D8 5C F4 43 88 EC F4 43 15 E9 70 43 AD 27 AE 43  .\.C...C..pC.'.C
43F9AEA0  45 4B 59 43 28 BD F3 43 88 82 EE 43 88 00 F4 43  EKYC(..C...C...C
43F9AEB0  02 DE BE 43 10 FC F3 43 FC F3 E1 43 08 80 F1 43  ...C...C...C...C
43F9AEC0  14 C2 EE 43 25 80 F1 43 88 1C F4 43 5E 48 F1 43  ...C%..C...C^H.C
43F9AED0  24 CC E1 43 E4 17 E9 43 5C 31 F7 43 D0 E1 F4 43  $..C...C\1.C...C
43F9AEE0  CC 5A EA 43 20 BA F3 43 D1 C0 95 43 BD 80 A4 43  .Z.C ..C...C...C
43F9AEF0  FC 96 B5 43 91 30 80 43 18 1C F4 43 38 99 F4 43  ...C.0.C...C8..C
43F9AF00  AC 15 F2 43 53 49 AE 43 88 E8 F4 43 F0 FA F3 43  ...CSI.C...C...C
43F9AF10  68 87 F2 43 9C 49 E2 43 80 A7 F3 43 8B 45 AE 43  h..C.I.C...C.E.C
43F9AF20  89 2E AE 43 B8 FE F1 43 A4 94 E1 43 EC A0 DE 43  ...C...C...C...C
43F9AF30  F8 CF F3 43 67 53 AE 43 F1 91 76 43 C0 C8 F4 43  ...CgS.C..vC...C
43F9AF40  68 99 F4 43 D0 B7 F3 43 AC EB DD 43 39 E8 5F 43  h..C...C...C9._C
43F9AF50  19 6C 57 43 60 F1 EF 43 C0 80 F1 43 91 54 9C 43  .lWC`..C...C.T.C
43F9AF60  4B 15 F2 43 08 97 F4 43 93 98 AC 43 19 58 AE 43  K..C...C...C.X.C
43F9AF70  08 D2 F4 43 F1 2F AE 43 FE 14 F2 43 B0 D4 F3 43  ...C./.C...C...C
```

## Current interpretation

Probe 11 is a reference-mapping probe, not proof of a Silent Shutter consumer. The crucial positive result would be a defensible chain from one of these computed bases or loaded objects to the setter-derived A7 state block `0x43E2CA2C` / field `0x43E2CC4C`, with caller and control-flow context. A lack of matches only narrows the statically visible patterns scanned here.

## Limits and safety

- A raw occurrence of a value is not proof of a live reference or executable instruction.
- The computed bases and object-looking values are addresses/arithmetic observations only; their owning class, section, object type, and runtime lifetime are unknown.
- The scan for PC-relative instructions is halfword-aligned and pattern-based. It can match data and does not model full function boundaries or control flow.
- MOVW/MOVT candidates are obtained by scanning every halfword in the image. Instruction-shaped data can produce false positives; paired immediates are not proof of an executed address construction.
- Only statically visible references are reported. Runtime relocation, copied pointers, pointer arithmetic, callbacks, and dynamically populated tables may not be recovered.
- No positive or negative claim about Silent Shutter follows from these wrapper-base scans unless a reference is tied to the setter-derived A7 state object at 0x43E2CA2C / field 0x43E2CC4C.

No firmware image was modified, repacked, uploaded as firmware, or flashed.
