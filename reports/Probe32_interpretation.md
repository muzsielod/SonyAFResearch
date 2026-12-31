# Probe 32 findings for ILCE-7 silent shooting

[Trace report](A7S_A7_ShutterProbe32_20261231_112415_699258/A7S_A7_shutter_probe32.md) · [Structured results](A7S_A7_ShutterProbe32_20261231_112415_699258/A7S_A7_shutter_probe32.json) · [Runner](../tools/Probe32.py)

Both library identities matched. The code traces below are A7S only. No firmware was changed.

## Corrections to Probe 31

All eight roots stayed below both limits. Each address occurs once per root. The trace at 0x69361A now contains 150 instructions and the trace at 0x6937EC contains 107. These are reachable addresses under the decoder's rules, including followed tail branches. They do not establish exact source function sizes. The POP.W returns at 0x6937E6 and 0x6938DA prevent false fallthrough. The call at 0x693812 belongs to the trace starting at 0x6937EC.

| ARM entry | GOT slot | R_ARM_JUMP_SLOT symbol |
|---|---|---|
| 0xE0478 | 0xEFBA4C | sqrtf |
| 0xE5DA4 | 0xEFD674 | stella_print_log |

These symbols come from exact .rel.plt entries. The common initial slot word 0xDE770 does not identify either function.

## Four-way dispatch

0x69361A reads a halfword at object offset 0x1A. It examines the low four bits, stops on zero, and advances by four bits and two operand positions per iteration. The TBB at 0x693638 uses the low nibble minus one after a range check.

| Nibble | Target | Observed behavior |
|---|---|---|
| 1 | 0x693640 | Repeated products and combinations with paired operands |
| 2 | 0x6936BA | Four calls to 0x693536 with paired operands |
| 3 | 0x6936F4 | Two initial helpers followed by repeated products and combinations |
| 4 | 0x6937C0 | Sets mask 0x08 in the byte at offset 0x18 |

The helper at 0x68E4FA performs a signed long multiply, corrects negative products by 0xFFFF and extracts bits 16 through 47. This supports a fixed-point arithmetic interpretation. The purpose of the flag remains unknown. No evidence ties these four cases to shutter modes.

## Research decision

Deprioritize this helper chain unless an independent capture-side reference connects it to silent shooting. Return to the last independently supported A7S silent-setting consumer. Track the same receiver and value across a capture request, then compare the corresponding A7 path. Require a demonstrated link to exposure sequencing or mechanical curtain control before inferring support. Static traces here establish neither hardware feasibility nor impossibility.
