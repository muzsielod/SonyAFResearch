# Probe 82 — Selector 2 diagnostics and candidate state accesses

Exact hash inputs. No firmware changes. Linear diagnostic context is not path-sensitive. Field scan is bounded and may decode overlapping instructions; object ownership unverified.

## A7
### Selector 2 instructions
- 0x436c59e4 a378 ldrb r3, [r4, #2]
- 0x436c59e6 4ff4c661 mov.w r1, #0x630
- 0x436c59ea 43f00403 orr r3, r3, #4
- 0x436c59ee a370 strb r3, [r4, #2]
- 0x436c59f0 a378 ldrb r3, [r4, #2]
- 0x436c59f2 6ff38613 bfc r3, #6, #1
- 0x436c59f6 a370 strb r3, [r4, #2]
- 0x436c59f8 a378 ldrb r3, [r4, #2]
- 0x436c59fa 43f01003 orr r3, r3, #0x10
- 0x436c59fe a370 strb r3, [r4, #2]
- 0x436c5a00 bb78 ldrb r3, [r7, #2]
- 0x436c5a02 6ff3c303 bfc r3, #3, #1
- 0x436c5a06 bb70 strb r3, [r7, #2]
- 0x436c5a08 6c4b ldr r3, [pc, #0x1b0]
- 0x436c5a0a 99f80620 ldrb.w r2, [sb, #6]
- 0x436c5a0e f358 ldr r3, [r6, r3]
- 0x436c5a10 9a70 strb r2, [r3, #2]
- 0x436c5a12 6b4b ldr r3, [pc, #0x1ac]
- 0x436c5a14 99f81240 ldrb.w r4, [sb, #0x12]
- 0x436c5a18 f358 ldr r3, [r6, r3]
- 0x436c5a1a 9c70 strb r4, [r3, #2]
- 0x436c5a1c 43f25433 movw r3, #0x3354
- 0x436c5a20 95f80c21 ldrb.w r2, [r5, #0x10c]
### Diagnostic candidates
### Field access candidates

## A7S
### Selector 2 instructions
- 0x436f42fc 2d48 ldr r0, [pc, #0xb4]
- 0x436f42fe 3146 mov r1, r6
- 0x436f4300 7844 add r0, pc
- 0x436f4302 02f207ff bl #0x438f7114
- 0x436f4306 0120 movs r0, #1
- 0x436f4308 38e0 b #0x436f437c
### Diagnostic candidates
- ['0x436f4302', '02f207ff', 'bl', '#0x438f7114'] r0=0x43c9c8bb string='ShutMode:%d is not supported.'
### Field access candidates
- 0x3e4 0x436f29fc f995 str r5, [sp, #0x3e4]
- 0x3f2 0x436f3b86 84f8f233 strb.w r3, [r4, #0x3f2]
- 0x3e4 0x436f3b8a 84f8e433 strb.w r3, [r4, #0x3e4]
- 0x3ea 0x436f3b8e 84f8ea33 strb.w r3, [r4, #0x3ea]
- 0x3f0 0x436f3b92 84f8f033 strb.w r3, [r4, #0x3f0]
- 0x400 0x436f3b96 84f80034 strb.w r3, [r4, #0x400]
- 0x401 0x436f3b9a 84f80134 strb.w r3, [r4, #0x401]
- 0x3f8 0x436f3b9e c4f8f833 str.w r3, [r4, #0x3f8]
- 0x3f4 0x436f3bb0 c4f8f433 str.w r3, [r4, #0x3f4]
- 0x401 0x436f4896 94f80114 ldrb.w r1, [r4, #0x401]
- 0x400 0x436f489e 94f80014 ldrb.w r1, [r4, #0x400]
- 0x3f4 0x436f48aa d4f8f423 ldr.w r2, [r4, #0x3f4]
- 0x400 0x436f48ba 84f80034 strb.w r3, [r4, #0x400]
- 0x3f4 0x436f48c0 c4f8f463 str.w r6, [r4, #0x3f4]
- 0x401 0x436f48c8 84f80124 strb.w r2, [r4, #0x401]
- 0x400 0x436f48cc 84f80034 strb.w r3, [r4, #0x400]
- 0x3f8 0x436f48d6 d4f8f803 ldr.w r0, [r4, #0x3f8]
- 0x3f8 0x436f48e2 c4f8f803 str.w r0, [r4, #0x3f8]
- 0x400 0x436f48ee 94f80024 ldrb.w r2, [r4, #0x400]
- 0x3f8 0x436f490a c4f8f803 str.w r0, [r4, #0x3f8]
- 0x3f4 0x436f4912 d4f8f433 ldr.w r3, [r4, #0x3f4]
- 0x3f4 0x436f4920 c4f8f463 str.w r6, [r4, #0x3f4]
- 0x3f8 0x436f492a c4f8f833 str.w r3, [r4, #0x3f8]
- 0x400 0x436f492e 84f80034 strb.w r3, [r4, #0x400]
- 0x400 0x436f493a 84f80024 strb.w r2, [r4, #0x400]
- 0x401 0x436f493e 84f80134 strb.w r3, [r4, #0x401]
- 0x3f4 0x436f496a c4f8f433 str.w r3, [r4, #0x3f4]
- 0x3f4 0x436f4974 d4f8f433 ldr.w r3, [r4, #0x3f4]
- 0x401 0x436f497c 94f80114 ldrb.w r1, [r4, #0x401]
- 0x3f8 0x436f4984 d4f8f833 ldr.w r3, [r4, #0x3f8]
- 0x3f2 0x436f4a20 94f8f203 ldrb.w r0, [r4, #0x3f2]
- 0x3e4 0x436f4a2e 83f8e423 strb.w r2, [r3, #0x3e4]
- 0x3f2 0x436f4a56 84f8f213 strb.w r1, [r4, #0x3f2]
