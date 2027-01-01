# Probe 78 - A7 shutter dispatch entry boundary

Does a static reference enter the field load before the previously tested push?
A7S tagged pointer control at 0x43FCE078 passed. This checks pointer detection only.
The A7 load at 0x436C5884 falls through to the push and comparison. Entry at the push alone would skip that load.

| Model | Candidate | Pointer words | Branch candidates | First instruction |
|---|---|---:|---:|---|
| A7 | 0x436C5874 | 0 | 0 | vst4.8 {d0[1], d1[1], d2[1], d3[1]}, [r0:0x20], r7 |
| A7 | 0x436C5876 | 0 | 0 | lsls r7, r6, #0xc |
| A7 | 0x436C5878 | 0 | 0 | strh r6, [r2, r4] |
| A7 | 0x436C587A | 0 | 0 | lsls r5, r1, #2 |
| A7 | 0x436C587C | 0 | 0 | ldr r0, [pc, #0x3f0] |
| A7 | 0x436C587E | 0 | 0 | movs r0, r0 |
| A7 | 0x436C5880 | 0 | 0 | adds r3, #0x10 |
| A7 | 0x436C5882 | 0 | 0 | lsls r4, r1, #1 |
| A7 | 0x436C5884 | 1 | 0 | ldr r3, [r0, #0x1c] |
| A7 | 0x436C5886 | 0 | 0 | push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr} |
| A7S | 0x436F4168 | 1 | 0 | push.w {r0, r1, r2, r3, r4, r5, r6, r7, r8, sb, sl, lr} |

## A7 0x436C5884

- Word 0x43F4B880 contains 0x436C5885 (aligned True)

~~~
0x436C5884 c369 ldr r3, [r0, #0x1c]
0x436C5886 2de9f04f push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x436C588A 112b cmp r3, #0x11
0x436C588C bc4e ldr r6, [pc, #0x2f0]
0x436C588E 89b0 sub sp, #0x24
0x436C5890 0546 mov r5, r0
0x436C5892 8946 mov sb, r1
0x436C5894 7e44 add r6, pc
0x436C5896 11d1 bne #0x436c58bc
0x436C5898 00f50770 add.w r0, r0, #0x21c
0x436C589C 0121 movs r1, #1
0x436C589E 01f0b7f9 bl #0x436c6c10
~~~

## A7 0x436C5886


~~~
0x436C5886 2de9f04f push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x436C588A 112b cmp r3, #0x11
0x436C588C bc4e ldr r6, [pc, #0x2f0]
0x436C588E 89b0 sub sp, #0x24
0x436C5890 0546 mov r5, r0
0x436C5892 8946 mov sb, r1
0x436C5894 7e44 add r6, pc
0x436C5896 11d1 bne #0x436c58bc
0x436C5898 00f50770 add.w r0, r0, #0x21c
0x436C589C 0121 movs r1, #1
0x436C589E 01f0b7f9 bl #0x436c6c10
0x436C58A2 0028 cmp r0, #0
~~~

## A7S 0x436F4168

- Word 0x43FCE078 contains 0x436F4169 (aligned True)

~~~
0x436F4168 2de9ff47 push.w {r0, r1, r2, r3, r4, r5, r6, r7, r8, sb, sl, lr}
0x436F416C 0446 mov r4, r0
0x436F416E d0f8ac31 ldr.w r3, [r0, #0x1ac]
0x436F4172 8a46 mov sl, r1
0x436F4174 834d ldr r5, [pc, #0x20c]
0x436F4176 112b cmp r3, #0x11
0x436F4178 7d44 add r5, pc
0x436F417A 06d1 bne #0x436f418a
0x436F417C 00f59e70 add.w r0, r0, #0x13c
0x436F4180 0121 movs r1, #1
0x436F4182 01f019fe bl #0x436f5db8
0x436F4186 0220 movs r0, #2
~~~

## Limits and decision

Exact little-endian words, Thumb BL and unconditional B/B.W, ARM immediate BLX only. Linear scans can decode data or overlapping instructions. Earlier halfwords are boundary hypotheses.
Check instruction alignment, preceding returns, table ownership and argument flow before accepting a caller. No matches cannot exclude computed or indirect dispatch.
Follow a supported caller or table slot to the selector source. If inconclusive, stop this scan and compare the bounded A7S controller table with A7. No physical mode labels inferred.
