# A7 / A7S Silent-Shutter Probe 7

Generated: `2026-12-30T08:28:02+00:00` UTC
Python: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\tools\fwtool-repackaged-pr57\.venv\Scripts\python.exe` (3.15.2 (tags/v3.15.2:5e58eaa, Oct 25 2026, 17:27:03) [MSC v.1951 64 bit (AMD64)])
Capstone: `5.0.7`

Read-only static analysis. Firmware inputs were hash-verified and not modified.

## A7 five-record lookup at `0x43834728`

Direct BL callers found: **5**; raw pointer references: **0**.

The callee reads `[sp,#0x20]` after pushing 24 bytes, which maps to the caller's entry-SP+8 / call-SP+8 stack slot. The report searches caller-side SP-relative writes for that argument and retains register origins and surrounding instructions.

### Caller 1: BL at `0x437BBB98`

- Recovered caller start: `0x437BB984`
- Candidate seventh-argument writes: 2

```text
0x437BBB3C  0c 9a        ldr        r2, [sp, #0x30]
0x437BBB3E  04 93        str        r3, [sp, #0x10]
0x437BBB40  05 90        str        r0, [sp, #0x14]
0x437BBB42  20 46        mov        r0, r4
0x437BBB44  0d 9b        ldr        r3, [sp, #0x34]
0x437BBB46  06 92        str        r2, [sp, #0x18]
0x437BBB48  4a 46        mov        r2, sb
0x437BBB4A  cd f8 00 b0  str.w      fp, [sp]
0x437BBB4E  cd f8 04 80  str.w      r8, [sp, #4]
0x437BBB52  02 95        str        r5, [sp, #8]
0x437BBB54  cd f8 0c a0  str.w      sl, [sp, #0xc]
0x437BBB58  7a f0 20 fe  bl         #0x4383679c
0x437BBB5C  2e 20        movs       r0, #0x2e
0x437BBB5E  01 21        movs       r1, #1
0x437BBB60  80 f0 da fb  bl         #0x4383c318
0x437BBB64  2f 20        movs       r0, #0x2f
0x437BBB66  00 21        movs       r1, #0
0x437BBB68  80 f0 d6 fb  bl         #0x4383c318
0x437BBB6C  09 98        ldr        r0, [sp, #0x24]
0x437BBB6E  90 f8 ca 30  ldrb.w     r3, [r0, #0xca]
0x437BBB72  01 2b        cmp        r3, #1
0x437BBB74  12 d1        bne        #0x437bbb9c
0x437BBB76  0a 9a        ldr        r2, [sp, #0x28]
0x437BBB78  31 46        mov        r1, r6
0x437BBB7A  0b 9b        ldr        r3, [sp, #0x2c]
0x437BBB7C  0c 98        ldr        r0, [sp, #0x30]
0x437BBB7E  04 92        str        r2, [sp, #0x10]
0x437BBB80  4a 46        mov        r2, sb
0x437BBB82  05 93        str        r3, [sp, #0x14]
0x437BBB84  06 90        str        r0, [sp, #0x18]
0x437BBB86  20 46        mov        r0, r4
0x437BBB88  0d 9b        ldr        r3, [sp, #0x34]
0x437BBB8A  cd f8 00 b0  str.w      fp, [sp]
0x437BBB8E  cd f8 04 80  str.w      r8, [sp, #4]
0x437BBB92  02 95        str        r5, [sp, #8]
0x437BBB94  cd f8 0c a0  str.w      sl, [sp, #0xc]
0x437BBB98  78 f0 c6 fd  bl         #0x43834728
```

### Caller 2: BL at `0x437BBE3C`

- Recovered caller start: `0x437BBC78`
- Candidate seventh-argument writes: 2

```text
0x437BBDE2  20 46        mov        r0, r4
0x437BBDE4  06 92        str        r2, [sp, #0x18]
0x437BBDE6  3a 46        mov        r2, r7
0x437BBDE8  1c 9b        ldr        r3, [sp, #0x70]
0x437BBDEA  02 95        str        r5, [sp, #8]
0x437BBDEC  cd f8 0c 90  str.w      sb, [sp, #0xc]
0x437BBDF0  cd f8 14 a0  str.w      sl, [sp, #0x14]
0x437BBDF4  7a f0 d2 fc  bl         #0x4383679c
0x437BBDF8  98 f8 ca 30  ldrb.w     r3, [r8, #0xca]
0x437BBDFC  01 2b        cmp        r3, #1
0x437BBDFE  1f d1        bne        #0x437bbe40
0x437BBE00  17 9b        ldr        r3, [sp, #0x5c]
0x437BBE02  32 46        mov        r2, r6
0x437BBE04  20 46        mov        r0, r4
0x437BBE06  39 46        mov        r1, r7
0x437BBE08  8d e8 08 04  stm.w      sp, {r3, sl}
0x437BBE0C  2b 46        mov        r3, r5
0x437BBE0E  00 f3 5a fc  bl         #0x43abc6c6
0x437BBE12  38 46        mov        r0, r7
0x437BBE14  29 46        mov        r1, r5
0x437BBE16  1b f3 cf ff  bl         #0x43ad7db8
0x437BBE1A  18 98        ldr        r0, [sp, #0x60]
0x437BBE1C  15 9a        ldr        r2, [sp, #0x54]
0x437BBE1E  31 46        mov        r1, r6
0x437BBE20  17 9b        ldr        r3, [sp, #0x5c]
0x437BBE22  00 90        str        r0, [sp]
0x437BBE24  1b 98        ldr        r0, [sp, #0x6c]
0x437BBE26  01 92        str        r2, [sp, #4]
0x437BBE28  3a 46        mov        r2, r7
0x437BBE2A  04 93        str        r3, [sp, #0x10]
0x437BBE2C  06 90        str        r0, [sp, #0x18]
0x437BBE2E  20 46        mov        r0, r4
0x437BBE30  1c 9b        ldr        r3, [sp, #0x70]
0x437BBE32  02 95        str        r5, [sp, #8]
0x437BBE34  cd f8 0c 90  str.w      sb, [sp, #0xc]
0x437BBE38  cd f8 14 a0  str.w      sl, [sp, #0x14]
0x437BBE3C  78 f0 74 fc  bl         #0x43834728
```

### Caller 3: BL at `0x437BC1A4`

- Recovered caller start: `0x437BC0C8`
- Candidate seventh-argument writes: 2

```text
0x437BC142  01 92        str        r2, [sp, #4]
0x437BC144  3a 46        mov        r2, r7
0x437BC146  06 93        str        r3, [sp, #0x18]
0x437BC148  0c 9b        ldr        r3, [sp, #0x30]
0x437BC14A  02 96        str        r6, [sp, #8]
0x437BC14C  cd f8 0c a0  str.w      sl, [sp, #0xc]
0x437BC150  cd f8 10 b0  str.w      fp, [sp, #0x10]
0x437BC154  cd f8 14 80  str.w      r8, [sp, #0x14]
0x437BC158  7a f0 20 fb  bl         #0x4383679c
0x437BC15C  0d 9a        ldr        r2, [sp, #0x34]
0x437BC15E  92 f8 ca 30  ldrb.w     r3, [r2, #0xca]
0x437BC162  01 2b        cmp        r3, #1
0x437BC164  20 d1        bne        #0x437bc1a8
0x437BC166  2a 46        mov        r2, r5
0x437BC168  33 46        mov        r3, r6
0x437BC16A  20 46        mov        r0, r4
0x437BC16C  39 46        mov        r1, r7
0x437BC16E  cd f8 00 b0  str.w      fp, [sp]
0x437BC172  cd f8 04 80  str.w      r8, [sp, #4]
0x437BC176  00 f3 a6 fa  bl         #0x43abc6c6
0x437BC17A  38 46        mov        r0, r7
0x437BC17C  31 46        mov        r1, r6
0x437BC17E  1b f3 1b fe  bl         #0x43ad7db8
0x437BC182  09 9b        ldr        r3, [sp, #0x24]
0x437BC184  0b 9a        ldr        r2, [sp, #0x2c]
0x437BC186  20 46        mov        r0, r4
0x437BC188  29 46        mov        r1, r5
0x437BC18A  cd f8 00 90  str.w      sb, [sp]
0x437BC18E  01 93        str        r3, [sp, #4]
0x437BC190  06 92        str        r2, [sp, #0x18]
0x437BC192  3a 46        mov        r2, r7
0x437BC194  0c 9b        ldr        r3, [sp, #0x30]
0x437BC196  02 96        str        r6, [sp, #8]
0x437BC198  cd f8 0c a0  str.w      sl, [sp, #0xc]
0x437BC19C  cd f8 10 b0  str.w      fp, [sp, #0x10]
0x437BC1A0  cd f8 14 80  str.w      r8, [sp, #0x14]
0x437BC1A4  78 f0 c0 fa  bl         #0x43834728
```

### Caller 4: BL at `0x4384642A`

- Recovered caller start: `0x43846310`
- Candidate seventh-argument writes: 2

```text
0x438463CC  03 92        str        r2, [sp, #0xc]
0x438463CE  3a 46        mov        r2, r7
0x438463D0  02 96        str        r6, [sp, #8]
0x438463D2  06 93        str        r3, [sp, #0x18]
0x438463D4  0e 9b        ldr        r3, [sp, #0x38]
0x438463D6  cd f8 10 b0  str.w      fp, [sp, #0x10]
0x438463DA  cd f8 14 80  str.w      r8, [sp, #0x14]
0x438463DE  f0 f7 dd f9  bl         #0x4383679c
0x438463E2  0f 9a        ldr        r2, [sp, #0x3c]
0x438463E4  92 f8 ca 30  ldrb.w     r3, [r2, #0xca]
0x438463E8  01 2b        cmp        r3, #1
0x438463EA  20 d1        bne        #0x4384642e
0x438463EC  2a 46        mov        r2, r5
0x438463EE  33 46        mov        r3, r6
0x438463F0  20 46        mov        r0, r4
0x438463F2  39 46        mov        r1, r7
0x438463F4  cd f8 00 b0  str.w      fp, [sp]
0x438463F8  cd f8 04 80  str.w      r8, [sp, #4]
0x438463FC  76 f2 63 f9  bl         #0x43abc6c6
0x43846400  38 46        mov        r0, r7
0x43846402  31 46        mov        r1, r6
0x43846404  91 f2 d8 fc  bl         #0x43ad7db8
0x43846408  0b 9b        ldr        r3, [sp, #0x2c]
0x4384640A  0a 9a        ldr        r2, [sp, #0x28]
0x4384640C  20 46        mov        r0, r4
0x4384640E  29 46        mov        r1, r5
0x43846410  cd f8 00 a0  str.w      sl, [sp]
0x43846414  01 93        str        r3, [sp, #4]
0x43846416  0d 9b        ldr        r3, [sp, #0x34]
0x43846418  03 92        str        r2, [sp, #0xc]
0x4384641A  3a 46        mov        r2, r7
0x4384641C  02 96        str        r6, [sp, #8]
0x4384641E  06 93        str        r3, [sp, #0x18]
0x43846420  0e 9b        ldr        r3, [sp, #0x38]
0x43846422  cd f8 10 b0  str.w      fp, [sp, #0x10]
0x43846426  cd f8 14 80  str.w      r8, [sp, #0x14]
0x4384642A  ee f7 7d f9  bl         #0x43834728
```

### Caller 5: BL at `0x43846DB0`

- Recovered caller start: `0x43846B80`
- Candidate seventh-argument writes: 7

```text
0x43846D58  5a 46        mov        r2, fp
0x43846D5A  3b 46        mov        r3, r7
0x43846D5C  7e f7 7c fd  bl         #0x437c5858
0x43846D60  25 4b        ldr        r3, [pc, #0x94]
0x43846D62  0b 98        ldr        r0, [sp, #0x2c]
0x43846D64  c3 58        ldr        r3, [r0, r3]
0x43846D66  93 f8 ca 30  ldrb.w     r3, [r3, #0xca]
0x43846D6A  01 2b        cmp        r3, #1
0x43846D6C  2b d1        bne        #0x43846dc6
0x43846D6E  e3 7a        ldrb       r3, [r4, #0xb]
0x43846D70  01 2b        cmp        r3, #1
0x43846D72  1f d1        bne        #0x43846db4
0x43846D74  08 9a        ldr        r2, [sp, #0x20]
0x43846D76  2b 46        mov        r3, r5
0x43846D78  20 46        mov        r0, r4
0x43846D7A  41 46        mov        r1, r8
0x43846D7C  cd f8 00 b0  str.w      fp, [sp]
0x43846D80  01 92        str        r2, [sp, #4]
0x43846D82  32 46        mov        r2, r6
0x43846D84  75 f2 9f fc  bl         #0x43abc6c6
0x43846D88  40 46        mov        r0, r8
0x43846D8A  29 46        mov        r1, r5
0x43846D8C  91 f2 14 f8  bl         #0x43ad7db8
0x43846D90  08 9b        ldr        r3, [sp, #0x20]
0x43846D92  09 98        ldr        r0, [sp, #0x24]
0x43846D94  31 46        mov        r1, r6
0x43846D96  42 46        mov        r2, r8
0x43846D98  cd f8 00 90  str.w      sb, [sp]
0x43846D9C  05 93        str        r3, [sp, #0x14]
0x43846D9E  06 90        str        r0, [sp, #0x18]
0x43846DA0  20 46        mov        r0, r4
0x43846DA2  0a 9b        ldr        r3, [sp, #0x28]
0x43846DA4  01 97        str        r7, [sp, #4]
0x43846DA6  02 95        str        r5, [sp, #8]
0x43846DA8  cd f8 0c a0  str.w      sl, [sp, #0xc]
0x43846DAC  cd f8 10 b0  str.w      fp, [sp, #0x10]
0x43846DB0  ed f7 ba fc  bl         #0x43834728
```

## A7 structure-copy candidate at `0x437AB48A`

The instruction reads `[r4,#0x220]` and the next byte store propagates the result to `[fp,#0x1B8]`. The report scans up to 64 KiB backward for plausible function prologues, checks their callers, and traces the source/destination registers where a candidate entry can be recovered.

| Candidate function start | Distance | Score | Early stack frame |
|---|---:|---:|---|

## A7S donor comparison at `0x43813D90`

The A7S donor caller is included as a known structural comparison. No A7 equivalence is inferred from matching numeric offsets.

## Limitations

- A direct BL xref is not the only possible call mechanism; vtable/indirect calls may not appear in the BL list.
- The five-record lookup's stack slot is mapped to caller SP+8 from the callee's 24-byte PUSH and [sp,#0x20] load; the caller must still prove the actual value stored there.
- PUSH-based function-entry recovery and linear register slicing are heuristic; candidate entries are reported rather than silently treated as ground truth.
- Raw pointer occurrences may be data, relocation-like words, or coincidental values and require context.
- Even if an A7 object pointer is tied to the LIRO state block, this probe does not establish that the copied byte controls sensor readout, shutter class, or curtain actuation.
- No firmware image is modified, repacked, or uploaded by this probe.

The JSON contains all function candidates, xrefs, stack-argument traces, and instruction windows.