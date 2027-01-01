# Probe 79 - paired controller table candidates

Does the A7 entry two words before the exposure candidate resemble the A7S SetMode comparison routine? Which static references reach the surrounding region?
Relative index 0 is the Probe 78 pointer, not a proven table start.

| Relative index | A7 word | A7S word | Matching leading mnemonics (max 8) |
|---:|---|---|---:|
| -32 | 0x43AA3C3B | 0x436F326D | 0 |
| -31 | 0x43AA3C09 | 0x436F3191 | 0 |
| -30 | 0x43AA3C0D | 0x43AD9899 | 0 |
| -29 | 0x43AA3C31 | 0x43AD996B | 0 |
| -28 | 0x43AA3C3F | 0x43AD98BD | 0 |
| -27 | 0x43AA3C49 | 0x439A2695 | 0 |
| -26 | 0x43AA3C35 | 0x439A2695 | 0 |
| -25 | 0x43AA3C6F | 0x43AD9853 | 0 |
| -24 | 0x43AA3C73 | 0x439A2695 | 0 |
| -23 | 0x43AA3C77 | 0x43AD9891 | 0 |
| -22 | 0x43AA3C85 | 0x43AD98BB | 0 |
| -21 | 0x43AA3C4B | 0x00000000 | 0 |
| -20 | 0x43AA3C57 | 0x00000000 | 0 |
| -19 | 0x43AA3C63 | 0x43FEE358 | 0 |
| -18 | 0x43988231 | 0x436F3645 | 1 |
| -17 | 0x43988231 | 0x43AD9B79 | 0 |
| -16 | 0x43988231 | 0x436F381D | 0 |
| -15 | 0x43988231 | 0x43AD9B8B | 0 |
| -14 | 0x43988231 | 0x436F362D | 1 |
| -13 | 0x43AA3C43 | 0x436F3639 | 0 |
| -12 | 0x43AA3C91 | 0x00000000 | 0 |
| -11 | 0x00000000 | 0x43FEEB20 | 0 |
| -10 | 0x00000000 | 0x436F27B5 | 0 |
| -9 | 0x43F6869C | 0x43AD9841 | 0 |
| -8 | 0x436C4CFD | 0x436F3F29 | 8 |
| -7 | 0x436C4CB9 | 0x436F3EE5 | 8 |
| -6 | 0x436C4619 | 0x436F2AF5 | 8 |
| -5 | 0x436C48D5 | 0x436F2AE1 | 0 |
| -4 | 0x436C5439 | 0x436F3DB9 | 1 |
| -3 | 0x436C52A1 | 0x436F3C99 | 0 |
| -2 | 0x436C5181 | 0x436F3B45 | 3 |
| -1 | 0x436C5009 | 0x436F3465 | 0 |
| 0 | 0x436C5885 | 0x436F4169 | 0 |
| 1 | 0x43AA3C01 | 0x43AD9855 | 8 |
| 2 | 0x436C5CB9 | 0x436F4A95 | 0 |
| 3 | 0x43AA3C05 | 0x43AD9859 | 8 |
| 4 | 0x436C67F1 | 0x436F5A15 | 0 |
| 5 | 0x436C4EF9 | 0x436F3A41 | 0 |
| 6 | 0x436C55D9 | 0x436F35C1 | 1 |
| 7 | 0x436C63A5 | 0x436F53F5 | 1 |
| 8 | 0x436C4FC5 | 0x43AD9E75 | 4 |
| 9 | 0x436C4E51 | 0x43AD98CB | 2 |
| 10 | 0x436C4BAD | 0x436F3901 | 7 |
| 11 | 0x43AA3DBD | 0x43AD9E51 | 8 |
| 12 | 0x436C4BC1 | 0x436F3915 | 6 |
| 13 | 0x436C6115 | 0x436F4421 | 0 |
| 14 | 0x436C488D | 0x436F2AC1 | 1 |
| 15 | 0x43AA3C39 | 0x436F3975 | 0 |
| 16 | 0x436C4C39 | 0x43AD9E09 | 0 |
| 17 | 0x43AA3D75 | 0x435437B9 | 2 |
| 18 | 0x43543379 | 0x436F3A99 | 8 |
| 19 | 0x436C4C91 | 0x43AD9E45 | 0 |
| 20 | 0x43AA3DB1 | 0x43AD9E4B | 0 |
| 21 | 0x43AA3DB7 | 0x43AD98A5 | 0 |
| 22 | 0x43AA3C35 | 0x43AD98A9 | 2 |
| 23 | 0x43AA3C6F | 0x43AD98AD | 1 |
| 24 | 0x43AA3C73 | 0x43543B91 | 0 |
| 25 | 0x43AA3C77 | 0x43543879 | 0 |
| 26 | 0x43AA3C85 | 0x43AD9899 | 1 |
| 27 | 0x43543771 | 0x43AD996B | 0 |
| 28 | 0x43543439 | 0x43AD98BD | 0 |
| 29 | 0x43AA3C63 | 0x436F3AC1 | 0 |
| 30 | 0x436C4C55 | 0x436F3929 | 0 |
| 31 | 0x436C4F6D | 0x43AD9E07 | 0 |
| 32 | 0x436C4BD5 | 0x436F3991 | 0 |

## mode_trace

Mnemonic sequence similarity (descriptive only): 0.7255813953488373
- A7: 106 decoded instructions, 12 calls, cap reached False. Stops: [['0x436C5286', 'pop {r4, r5, r6, pc}']]
- Comparisons and switches: [['0x436C518C', 'cmp', 'r3, #0'], ['0x436C5190', 'cmp', 'r3, #0x45'], ['0x436C5198', 'cmp', 'r3, #1'], ['0x436C51D4', 'cmp', 'r0, #0xff'], ['0x436C51FE', 'cbz', 'r0, #0x436c5226'], ['0x436C5216', 'cbz', 'r0, #0x436c5220'], ['0x436C5232', 'cbz', 'r0, #0x436c5254'], ['0x436C5238', 'cmp', 'r2, r3'], ['0x436C525C', 'cbz', 'r0, #0x436c5284']]
- A7S: 109 decoded instructions, 12 calls, cap reached False. Stops: [['0x436F3C7A', 'pop {r2, r3, r4, r5, r6, pc}']]
- Comparisons and switches: [['0x436F3B4E', 'cmp', 'r3, #0'], ['0x436F3B54', 'cmp', 'r3, #0x51'], ['0x436F3B60', 'cmp', 'r1, #1'], ['0x436F3B7E', 'cmp', 'r3, r1'], ['0x436F3BA8', 'cmp', 'r0, #1'], ['0x436F3BC4', 'cmp', 'r0, #0xff'], ['0x436F3BF0', 'cbz', 'r0, #0x436f3c2c'], ['0x436F3BF4', 'cbz', 'r3, #0x436f3c00'], ['0x436F3C18', 'cbz', 'r0, #0x436f3c22'], ['0x436F3C38', 'cbz', 'r0, #0x436f3c52'], ['0x436F3C42', 'cmp', 'r1, r2'], ['0x436F3C5A', 'cbz', 'r0, #0x436f3c7a']]

## exposure_trace

Mnemonic sequence similarity (descriptive only): 0.5925925925925926
- A7: 121 decoded instructions, 11 calls, cap reached False. Stops: [['0x436C5B7C', 'pop.w {r4, r5, r6, r7, r8, sb, sl, fp, pc}'], ['0x436C598A', 'tbb [pc, fp]']]
- Comparisons and switches: [['0x436C588A', 'cmp', 'r3, #0x11'], ['0x436C58A2', 'cmp', 'r0, #0'], ['0x436C58D0', 'cmp', 'r2, #0xff'], ['0x436C58E2', 'cmp', 'r2, #0xff'], ['0x436C58E8', 'cmp', 'r3, #0xff'], ['0x436C5916', 'cmp.w', 'fp, #0'], ['0x436C591C', 'cbnz', 'r4, #0x436c593a'], ['0x436C5962', 'cbz', 'r0, #0x436c596c'], ['0x436C5982', 'cmp.w', 'fp, #4'], ['0x436C598A', 'tbb', '[pc, fp]']]
- A7S: 95 decoded instructions, 8 calls, cap reached False. Stops: [['0x436F437E', 'pop.w {r4, r5, r6, r7, r8, sb, sl, pc}'], ['0x436F4242', 'tbb [pc, r6]']]
- Comparisons and switches: [['0x436F4176', 'cmp', 'r3, #0x11'], ['0x436F41A8', 'cmp', 'r2, #0xff'], ['0x436F41AE', 'cmp', 'r7, #0xff'], ['0x436F41B4', 'cmp', 'r3, #0xff'], ['0x436F41E8', 'cbnz', 'r6, #0x436f41f8'], ['0x436F41EA', 'cbnz', 'r7, #0x436f41f8'], ['0x436F4218', 'cbz', 'r0, #0x436f4236'], ['0x436F421C', 'cbz', 'r3, #0x436f422c'], ['0x436F421E', 'cmp', 'r6, #4'], ['0x436F423E', 'cmp', 'r6, #4'], ['0x436F4242', 'tbb', '[pc, r6]']]

## A7 references

Aligned words: 1. Thumb candidates: 0.
Direct branch candidates: [('0x436C5180', 0), ('0x436C5884', 0)]

## A7S references

Aligned words: 2. Thumb candidates: 0.
Direct branch candidates: [('0x436F3B44', 0), ('0x436F4168', 0)]

## Limits

Fixed +/-32-word neighborhoods may cross table boundaries. Odd in-image values can be data. Linear scans can decode overlapping instructions. Calls are treated as returning. IT predicates, computed jumps and switch destinations are not resolved. A trace ends at a switch on that path.
Reference scan covers aligned words, Thumb literal loads and short same-register ADD PC patterns. A missing match does not exclude other address forms. No inferred table ownership, active caller, sensor mode semantics or physical shutter behavior.
Next: validate any candidate address construction and object store, then the dispatch slot and selector source. If inconclusive, use specific comparison branches or a code-linked diagnostic before expanding.
