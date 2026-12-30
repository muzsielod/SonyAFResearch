# A7 / A7S Silent-Shutter Probe 24 — handler imports and downstream call trace

Generated UTC: `2026-12-30T18:18:19Z`

Read-only analysis. Exact-hash-matched application libraries only; no firmware or library bytes were changed.

## Purpose

Probe 23 resolved the A7 0x40E3 handler pointer. Probe 24 identifies the handler’s imported APIs, computes data/string addresses from LDR-literal plus T16 ADD Rd,PC pairs, and inspects its direct in-library callees. This remains a static call-graph investigation.

## A7

- SHA-256: `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`
- Size: `21,420,748`

- Handler pointer slot: `0x013E3F4C`
- Raw Thumb pointer: `0x00C947C1`
- Handler address: `0x00C947C0`

### PLT imports used by handler/callees

```json
{
  "plt_section": {
    "name": ".plt",
    "address": "0x0018F378",
    "size": 41236,
    "entry_size_field": 4
  },
  "relocation_section": {
    "name": ".rel.plt",
    "count": 3179,
    "entry_size": 8
  },
  "layout": null,
  "layout_candidates": [],
  "targets": {
    "0x001931EC": {
      "resolved": false,
      "target": "0x001931EC",
      "inside_plt": true
    },
    "0x0019320C": {
      "resolved": false,
      "target": "0x0019320C",
      "inside_plt": true
    },
    "0x00194F94": {
      "resolved": false,
      "target": "0x00194F94",
      "inside_plt": true
    },
    "0x00196090": {
      "resolved": false,
      "target": "0x00196090",
      "inside_plt": true
    },
    "0x001966C0": {
      "resolved": false,
      "target": "0x001966C0",
      "inside_plt": true
    },
    "0x0019696C": {
      "resolved": false,
      "target": "0x0019696C",
      "inside_plt": true
    },
    "0x001973F8": {
      "resolved": false,
      "target": "0x001973F8",
      "inside_plt": true
    },
    "0x00198648": {
      "resolved": false,
      "target": "0x00198648",
      "inside_plt": true
    },
    "0x001992A8": {
      "resolved": false,
      "target": "0x001992A8",
      "inside_plt": true
    }
  }
}
```

### Computed handler PC-relative targets

These are computed from the literal addend plus the PC value read by the following 16-bit `ADD Rd,PC`; the literal addend itself is not treated as an absolute pointer.

```json
[
  {
    "ldr_instruction": "0x00C947EE",
    "literal_va": "0x00C948A0",
    "literal_addend": "0x0047C0B8",
    "add_pc_instruction": "0x00C947F4",
    "pc_value": "0x00C947F8",
    "pc_rule": "T16 ADD Rd,PC = instruction address + 4",
    "computed_target": "0x011108B0",
    "target_map": {
      "raw": "0x011108B0",
      "va": "0x011108B0",
      "thumb": false,
      "section": ".rodata",
      "section_offset": "0x2727A8",
      "load_segment": 1,
      "segment_flags": "0x5",
      "file_offset": "0x11108B0",
      "file_backed": true
    },
    "string_probe": {
      "va": "0x011108B0",
      "file_backed": true,
      "mapping": "section",
      "owner": ".rodata",
      "text": "[CAMUSER]: CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####",
      "raw_hex": "5b 43 41 4d 55 53 45 52 5d 3a 20 43 61 6d 4d 73 67 43 6f 6e 76 29 20 23 23 23 23 23 20 45 52 52 4f 52 21 21 21 20 20 53 65 74 53 69 6c 65 6e 74 53 68 75 74 74 65 72 4d 6f 64 65 46 6f 72 4c 69 72 6f 20 4e 4f 4e 20 53 55 50 50 4f 52 54 45 44 20 4d 73 67 49 44 5b 30 78 25 30 34 78 5d 23 23"
    }
  },
  {
    "ldr_instruction": "0x00C94806",
    "literal_va": "0x00C948A4",
    "literal_addend": "0x0047C0AF",
    "add_pc_instruction": "0x00C94808",
    "pc_value": "0x00C9480C",
    "pc_rule": "T16 ADD Rd,PC = instruction address + 4",
    "computed_target": "0x011108BB",
    "target_map": {
      "raw": "0x011108BB",
      "va": "0x011108BA",
      "thumb": true,
      "section": ".rodata",
      "section_offset": "0x2727B2",
      "load_segment": 1,
      "segment_flags": "0x5",
      "file_offset": "0x11108BA",
      "file_backed": true
    },
    "string_probe": {
      "va": "0x011108BB",
      "file_backed": true,
      "mapping": "section",
      "owner": ".rodata",
      "text": "CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####",
      "raw_hex": "43 61 6d 4d 73 67 43 6f 6e 76 29 20 23 23 23 23 23 20 45 52 52 4f 52 21 21 21 20 20 53 65 74 53 69 6c 65 6e 74 53 68 75 74 74 65 72 4d 6f 64 65 46 6f 72 4c 69 72 6f 20 4e 4f 4e 20 53 55 50 50 4f 52 54 45 44 20 4d 73 67 49 44 5b 30 78 25 30 34 78 5d 23 23 23 23 23"
    }
  },
  {
    "ldr_instruction": "0x00C9482E",
    "literal_va": "0x00C948A8",
    "literal_addend": "0x0047C0D8",
    "add_pc_instruction": "0x00C94838",
    "pc_value": "0x00C9483C",
    "pc_rule": "T16 ADD Rd,PC = instruction address + 4",
    "computed_target": "0x01110914",
    "target_map": {
      "raw": "0x01110914",
      "va": "0x01110914",
      "thumb": false,
      "section": ".rodata",
      "section_offset": "0x27280C",
      "load_segment": 1,
      "segment_flags": "0x5",
      "file_offset": "0x1110914",
      "file_backed": true
    },
    "string_probe": {
      "va": "0x01110914",
      "file_backed": true,
      "mapping": "section",
      "owner": ".rodata",
      "text": "[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########",
      "raw_hex": "5b 43 41 4d 55 53 45 52 5d 3a 20 43 61 6d 4d 73 67 43 6f 6e 76 29 20 23 23 23 23 23 23 23 23 20 45 52 52 4f 52 20 21 21 21 21 20 50 41 52 41 4d 49 44 5f 53 49 4c 45 4e 54 5f 53 48 55 54 54 45 52 5f 4d 4f 44 45 20 55 4e 4b 4e 4f 57 4e 5b 30 78 25 30 34 78 5d 20 23 23 23 23 23 23 23 23 23"
    }
  },
  {
    "ldr_instruction": "0x00C9483E",
    "literal_va": "0x00C948AC",
    "literal_addend": "0x0047C0D9",
    "add_pc_instruction": "0x00C94842",
    "pc_value": "0x00C94846",
    "pc_rule": "T16 ADD Rd,PC = instruction address + 4",
    "computed_target": "0x0111091F",
    "target_map": {
      "raw": "0x0111091F",
      "va": "0x0111091E",
      "thumb": true,
      "section": ".rodata",
      "section_offset": "0x272816",
      "load_segment": 1,
      "segment_flags": "0x5",
      "file_offset": "0x111091E",
      "file_backed": true
    },
    "string_probe": {
      "va": "0x0111091F",
      "file_backed": true,
      "mapping": "section",
      "owner": ".rodata",
      "text": "CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########",
      "raw_hex": "43 61 6d 4d 73 67 43 6f 6e 76 29 20 23 23 23 23 23 23 23 23 20 45 52 52 4f 52 20 21 21 21 21 20 50 41 52 41 4d 49 44 5f 53 49 4c 45 4e 54 5f 53 48 55 54 54 45 52 5f 4d 4f 44 45 20 55 4e 4b 4e 4f 57 4e 5b 30 78 25 30 34 78 5d 20 23 23 23 23 23 23 23 23 23"
    }
  },
  {
    "ldr_instruction": "0x00C9484A",
    "literal_va": "0x00C948B0",
    "literal_addend": "0x0047C11F",
    "add_pc_instruction": "0x00C94852",
    "pc_value": "0x00C94856",
    "pc_rule": "T16 ADD Rd,PC = instruction address + 4",
    "computed_target": "0x01110975",
    "target_map": {
      "raw": "0x01110975",
      "va": "0x01110974",
      "thumb": true,
      "section": ".rodata",
      "section_offset": "0x27286C",
      "load_segment": 1,
      "segment_flags": "0x5",
      "file_offset": "0x1110974",
      "file_backed": true
    },
    "string_probe": {
      "va": "0x01110975",
      "file_backed": true,
      "mapping": "section",
      "owner": ".rodata",
      "text": "[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE is NULL #########",
      "raw_hex": "5b 43 41 4d 55 53 45 52 5d 3a 20 43 61 6d 4d 73 67 43 6f 6e 76 29 20 23 23 23 23 23 23 23 23 20 45 52 52 4f 52 20 21 21 21 21 20 50 41 52 41 4d 49 44 5f 53 49 4c 45 4e 54 5f 53 48 55 54 54 45 52 5f 4d 4f 44 45 20 69 73 20 4e 55 4c 4c 20 23 23 23 23 23 23 23 23 23"
    }
  },
  {
    "ldr_instruction": "0x00C94858",
    "literal_va": "0x00C948B4",
    "literal_addend": "0x0047C122",
    "add_pc_instruction": "0x00C9485A",
    "pc_value": "0x00C9485E",
    "pc_rule": "T16 ADD Rd,PC = instruction address + 4",
    "computed_target": "0x01110980",
    "target_map": {
      "raw": "0x01110980",
      "va": "0x01110980",
      "thumb": false,
      "section": ".rodata",
      "section_offset": "0x272878",
      "load_segment": 1,
      "segment_flags": "0x5",
      "file_offset": "0x1110980",
      "file_backed": true
    },
    "string_probe": {
      "va": "0x01110980",
      "file_backed": true,
      "mapping": "section",
      "owner": ".rodata",
      "text": "CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE is NULL #########",
      "raw_hex": "43 61 6d 4d 73 67 43 6f 6e 76 29 20 23 23 23 23 23 23 23 23 20 45 52 52 4f 52 20 21 21 21 21 20 50 41 52 41 4d 49 44 5f 53 49 4c 45 4e 54 5f 53 48 55 54 54 45 52 5f 4d 4f 44 45 20 69 73 20 4e 55 4c 4c 20 23 23 23 23 23 23 23 23 23"
    }
  }
]
```

### Direct in-library callees

#### Callee `0x00C93108`

- Instructions: `67`; blocks: `3`; limit reached: `False`

Computed PC-relative data targets:

```json
[]
```

Bounded disassembly:

```text
0x00C93108 08 b4        push {r3}
0x00C9310A 00 23        movs r3, #0
0x00C9310C 2d e9 f0 4f  push.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x00C93110 8a b0        sub sp, #0x28
0x00C93112 00 af        add r7, sp, #0
0x00C93114 07 f1 4c 05  add.w r5, r7, #0x4c
0x00C93118 80 46        mov r8, r0
0x00C9311A 89 46        mov sb, r1
0x00C9311C 92 46        mov sl, r2
0x00C9311E 55 f8 04 bb  ldr fp, [r5], #4
0x00C93122 07 f1 20 01  add.w r1, r7, #0x20
0x00C93126 25 48        ldr r0, [pc, #0x94]
0x00C93128 9a 22        movs r2, #0x9a
0x00C9312A 7d 62        str r5, [r7, #0x24]
0x00C9312C 04 f5 64 c9  blx #0x1973f8
0x00C93130 06 46        mov r6, r0
0x00C93132 00 28        cmp r0, #0
0x00C93134 3a d1        bne #0xc931ac
0x00C93136 3c 6a        ldr r4, [r7, #0x20]
0x00C93138 00 23        movs r3, #0
0x00C9313A 01 22        movs r2, #1
0x00C9313C 31 46        mov r1, r6
0x00C9313E 38 46        mov r0, r7
0x00C93140 a4 f8 02 80  strh.w r8, [r4, #2]
0x00C93144 4f f0 20 08  mov.w r8, #0x20
0x00C93148 22 80        strh r2, [r4]
0x00C9314A 00 22        movs r2, #0
0x00C9314C c4 f8 04 90  str.w sb, [r4, #4]
0x00C93150 c4 e9 02 23  strd r2, r3, [r4, #8]
0x00C93154 42 46        mov r2, r8
0x00C93156 a4 f8 10 a0  strh.w sl, [r4, #0x10]
0x00C9315A 00 f5 58 c8  blx #0x19320c
0x00C9315E 39 46        mov r1, r7
0x00C93160 17 48        ldr r0, [pc, #0x5c]
0x00C93162 c7 f8 00 80  str.w r8, [r7]
0x00C93166 01 f5 16 cf  blx #0x194f94
0x00C9316A d7 e9 06 23  ldrd r2, r3, [r7, #0x18]
0x00C9316E 81 21        movs r1, #0x81
0x00C93170 04 f1 14 00  add.w r0, r4, #0x14
0x00C93174 c4 e9 02 23  strd r2, r3, [r4, #8]
0x00C93178 5a 46        mov r2, fp
0x00C9317A 2b 46        mov r3, r5
0x00C9317C 02 f5 88 cf  blx #0x196090
0x00C93180 00 28        cmp r0, #0
0x00C93182 04 da        bge #0xc9318e
0x00C93184 39 6a        ldr r1, [r7, #0x20]
0x00C93186 0d 48        ldr r0, [pc, #0x34]
0x00C93188 05 f5 5e ca  blx #0x198648
0x00C9318C 0e e0        b #0xc931ac
0x00C931AC 07 f1 28 07  add.w r7, r7, #0x28
0x00C931B0 bd 46        mov sp, r7
0x00C931B2 bd e8 f0 4f  pop.w {r4, r5, r6, r7, r8, sb, sl, fp, lr}
0x00C931B6 01 b0        add sp, #4
0x00C931B8 70 47        bx lr
0x00C9318E 80 28        cmp r0, #0x80
0x00C93190 a8 bf        it ge
0x00C93192 80 20        movs r0, #0x80
0x00C93194 0a 22        movs r2, #0xa
0x00C93196 23 18        adds r3, r4, r0
0x00C93198 01 30        adds r0, #1
0x00C9319A 60 82        strh r0, [r4, #0x12]
0x00C9319C 1a 75        strb r2, [r3, #0x14]
0x00C9319E 5e 75        strb r6, [r3, #0x15]
0x00C931A0 39 6a        ldr r1, [r7, #0x20]
0x00C931A2 06 48        ldr r0, [pc, #0x18]
0x00C931A4 41 f8 04 0c  str r0, [r1, #-0x4]
0x00C931A8 06 f5 7e c8  blx #0x1992a8
```

#### Callee `0x00D1DC68`

- Instructions: `23`; blocks: `2`; limit reached: `False`

Computed PC-relative data targets:

```json
[]
```

Bounded disassembly:

```text
0x00D1DC68 0f b4        push {r0, r1, r2, r3}
0x00D1DC6A 80 21        movs r1, #0x80
0x00D1DC6C 80 b5        push {r7, lr}
0x00D1DC6E a2 b0        sub sp, #0x88
0x00D1DC70 00 af        add r7, sp, #0
0x00D1DC72 07 f1 90 03  add.w r3, r7, #0x90
0x00D1DC76 38 1d        adds r0, r7, #4
0x00D1DC78 53 f8 04 2b  ldr r2, [r3], #4
0x00D1DC7C c7 f8 84 30  str.w r3, [r7, #0x84]
0x00D1DC80 78 f4 06 ca  blx #0x196090
0x00D1DC84 02 1e        subs r2, r0, #0
0x00D1DC86 06 db        blt #0xd1dc96
0x00D1DC88 01 20        movs r0, #1
0x00D1DC8A 39 1d        adds r1, r7, #4
0x00D1DC8C 80 2a        cmp r2, #0x80
0x00D1DC8E a8 bf        it ge
0x00D1DC90 80 22        movs r2, #0x80
0x00D1DC92 ff f7 ad fe  bl #0xd1d9f0
0x00D1DC96 07 f1 88 07  add.w r7, r7, #0x88
0x00D1DC9A bd 46        mov sp, r7
0x00D1DC9C bd e8 80 40  pop.w {r7, lr}
0x00D1DCA0 04 b0        add sp, #0x10
0x00D1DCA2 70 47        bx lr
```

### Whole-.text direct-call references to these callees

```json
{
  "thumb": {
    "valid_instructions": 5272884,
    "skipped_data_bytes": 24698,
    "targets": {
      "0x00C93108": {
        "caller_count": 1244,
        "sample_callers": [
          {
            "at": "0x00C931F0",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93262",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C9327C",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C932D4",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93346",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93360",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C933B0",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C933C6",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93410",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93426",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93470",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93486",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C934C6",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C934DC",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C9351E",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93534",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93576",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C9358C",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C935EC",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93638",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93652",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C936E6",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93726",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93740",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C937DE",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93824",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C9383E",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C9386A",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93908",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          },
          {
            "at": "0x00C93938",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00C93108"
          }
        ]
      },
      "0x00D1DC68": {
        "caller_count": 2748,
        "sample_callers": [
          {
            "at": "0x00C32766",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C32D2A",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C33024",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C33124",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C33154",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C331B0",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C331C8",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C33224",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C3323C",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C3328C",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C332A4",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C332F4",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C3330C",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C335E2",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C338D6",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C33992",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C33CD2",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C33F18",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C341C2",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C3479C",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C34864",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C348C2",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C34920",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C349C4",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C34AC4",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C34BB8",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C34CC8",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C34D98",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C34E40",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          },
          {
            "at": "0x00C34EB0",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00D1DC68"
          }
        ]
      }
    }
  },
  "arm": {
    "valid_instructions": 2486890,
    "skipped_data_bytes": 3703496,
    "targets": {
      "0x00C93108": {
        "caller_count": 0,
        "sample_callers": []
      },
      "0x00D1DC68": {
        "caller_count": 0,
        "sample_callers": []
      }
    }
  }
}
```

### Silent-Shutter diagnostic string occurrences

```json
{
  "SetSilentShutterModeForLiro": [
    {
      "file_offset": "0x11108D7",
      "virtual_addresses": [
        {
          "section": ".rodata",
          "va": "0x011108D7"
        }
      ]
    }
  ],
  "SetSilentShutterModeForLiro NON SUPPORTED MsgID": [
    {
      "file_offset": "0x11108D7",
      "virtual_addresses": [
        {
          "section": ".rodata",
          "va": "0x011108D7"
        }
      ]
    }
  ],
  "PARAMID_SILENT_SHUTTER_MODE UNKNOWN": [
    {
      "file_offset": "0x111093F",
      "virtual_addresses": [
        {
          "section": ".rodata",
          "va": "0x0111093F"
        }
      ]
    }
  ],
  "PARAMID_SILENT_SHUTTER_MODE is NULL": [
    {
      "file_offset": "0x11109A0",
      "virtual_addresses": [
        {
          "section": ".rodata",
          "va": "0x011109A0"
        }
      ]
    }
  ]
}
```

## A7S

- SHA-256: `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`
- Size: `16,184,848`

- Handler pointer slot: `0x00F0042C`
- Raw Thumb pointer: `0x00918951`
- Handler address: `0x00918950`

### PLT imports used by handler/callees

```json
{
  "plt_section": {
    "name": ".plt",
    "address": "0x000DE770",
    "size": 30844,
    "entry_size_field": 4
  },
  "relocation_section": {
    "name": ".rel.plt",
    "count": 2437,
    "entry_size": 8
  },
  "layout": null,
  "layout_candidates": [],
  "targets": {
    "0x000E1770": {
      "resolved": false,
      "target": "0x000E1770",
      "inside_plt": true
    },
    "0x000E3A48": {
      "resolved": false,
      "target": "0x000E3A48",
      "inside_plt": true
    },
    "0x000E3EC8": {
      "resolved": false,
      "target": "0x000E3EC8",
      "inside_plt": true
    },
    "0x000E40C8": {
      "resolved": false,
      "target": "0x000E40C8",
      "inside_plt": true
    }
  }
}
```

### Computed handler PC-relative targets

These are computed from the literal addend plus the PC value read by the following 16-bit `ADD Rd,PC`; the literal addend itself is not treated as an absolute pointer.

```json
[
  {
    "ldr_instruction": "0x0091897E",
    "literal_va": "0x009189FC",
    "literal_addend": "0x003B5767",
    "add_pc_instruction": "0x00918980",
    "pc_value": "0x00918984",
    "pc_rule": "T16 ADD Rd,PC = instruction address + 4",
    "computed_target": "0x00CCE0EB",
    "target_map": {
      "raw": "0x00CCE0EB",
      "va": "0x00CCE0EA",
      "thumb": true,
      "section": ".rodata",
      "section_offset": "0x1F94A2",
      "load_segment": 1,
      "segment_flags": "0x5",
      "file_offset": "0xCCE0EA",
      "file_backed": true
    },
    "string_probe": {
      "va": "0x00CCE0EB",
      "file_backed": true,
      "mapping": "section",
      "owner": ".rodata",
      "text": "CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####",
      "raw_hex": "43 61 6d 4d 73 67 43 6f 6e 76 29 20 23 23 23 23 23 20 45 52 52 4f 52 21 21 21 20 20 53 65 74 53 69 6c 65 6e 74 53 68 75 74 74 65 72 4d 6f 64 65 46 6f 72 4c 69 72 6f 20 4e 4f 4e 20 53 55 50 50 4f 52 54 45 44 20 4d 73 67 49 44 5b 30 78 25 30 34 78 5d 23 23 23 23 23"
    }
  },
  {
    "ldr_instruction": "0x009189A8",
    "literal_va": "0x00918A00",
    "literal_addend": "0x003B5796",
    "add_pc_instruction": "0x009189AA",
    "pc_value": "0x009189AE",
    "pc_rule": "T16 ADD Rd,PC = instruction address + 4",
    "computed_target": "0x00CCE144",
    "target_map": {
      "raw": "0x00CCE144",
      "va": "0x00CCE144",
      "thumb": false,
      "section": ".rodata",
      "section_offset": "0x1F94FC",
      "load_segment": 1,
      "segment_flags": "0x5",
      "file_offset": "0xCCE144",
      "file_backed": true
    },
    "string_probe": {
      "va": "0x00CCE144",
      "file_backed": true,
      "mapping": "section",
      "owner": ".rodata",
      "text": "CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########",
      "raw_hex": "43 61 6d 4d 73 67 43 6f 6e 76 29 20 23 23 23 23 23 23 23 23 20 45 52 52 4f 52 20 21 21 21 21 20 50 41 52 41 4d 49 44 5f 53 49 4c 45 4e 54 5f 53 48 55 54 54 45 52 5f 4d 4f 44 45 20 55 4e 4b 4e 4f 57 4e 5b 30 78 25 30 34 78 5d 20 23 23 23 23 23 23 23 23 23"
    }
  },
  {
    "ldr_instruction": "0x009189B6",
    "literal_va": "0x00918A04",
    "literal_addend": "0x003B57DE",
    "add_pc_instruction": "0x009189B8",
    "pc_value": "0x009189BC",
    "pc_rule": "T16 ADD Rd,PC = instruction address + 4",
    "computed_target": "0x00CCE19A",
    "target_map": {
      "raw": "0x00CCE19A",
      "va": "0x00CCE19A",
      "thumb": false,
      "section": ".rodata",
      "section_offset": "0x1F9552",
      "load_segment": 1,
      "segment_flags": "0x5",
      "file_offset": "0xCCE19A",
      "file_backed": true
    },
    "string_probe": {
      "va": "0x00CCE19A",
      "file_backed": true,
      "mapping": "section",
      "owner": ".rodata",
      "text": "CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE is NULL #########",
      "raw_hex": "43 61 6d 4d 73 67 43 6f 6e 76 29 20 23 23 23 23 23 23 23 23 20 45 52 52 4f 52 20 21 21 21 21 20 50 41 52 41 4d 49 44 5f 53 49 4c 45 4e 54 5f 53 48 55 54 54 45 52 5f 4d 4f 44 45 20 69 73 20 4e 55 4c 4c 20 23 23 23 23 23 23 23 23 23"
    }
  }
]
```

### Direct in-library callees

#### Callee `0x00998B90`

- Instructions: `23`; blocks: `2`; limit reached: `False`

Computed PC-relative data targets:

```json
[]
```

Bounded disassembly:

```text
0x00998B90 0f b4        push {r0, r1, r2, r3}
0x00998B92 80 21        movs r1, #0x80
0x00998B94 80 b5        push {r7, lr}
0x00998B96 a2 b0        sub sp, #0x88
0x00998B98 00 af        add r7, sp, #0
0x00998B9A 07 f1 90 03  add.w r3, r7, #0x90
0x00998B9E 38 1d        adds r0, r7, #4
0x00998BA0 53 f8 04 2b  ldr r2, [r3], #4
0x00998BA4 c7 f8 84 30  str.w r3, [r7, #0x84]
0x00998BA8 4a f7 4e cf  blx #0xe3a48
0x00998BAC 02 1e        subs r2, r0, #0
0x00998BAE 06 db        blt #0x998bbe
0x00998BB0 01 20        movs r0, #1
0x00998BB2 39 1d        adds r1, r7, #4
0x00998BB4 80 2a        cmp r2, #0x80
0x00998BB6 a8 bf        it ge
0x00998BB8 80 22        movs r2, #0x80
0x00998BBA ff f7 ad fe  bl #0x998918
0x00998BBE 07 f1 88 07  add.w r7, r7, #0x88
0x00998BC2 bd 46        mov sp, r7
0x00998BC4 bd e8 80 40  pop.w {r7, lr}
0x00998BC8 04 b0        add sp, #0x10
0x00998BCA 70 47        bx lr
```

### Whole-.text direct-call references to these callees

```json
{
  "thumb": {
    "valid_instructions": 3965944,
    "skipped_data_bytes": 13536,
    "targets": {
      "0x00998B90": {
        "caller_count": 2809,
        "sample_callers": [
          {
            "at": "0x0087980A",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x00879CFA",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x00879F20",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A012",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A034",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A07E",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A088",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A0D2",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A0DC",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A11A",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A124",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A162",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A16C",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A346",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A566",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A60E",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A874",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087A9E8",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087ABBE",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087B0C2",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087B172",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087B1BA",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087B202",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087B27C",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087B35E",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087B438",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087B530",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087B5EA",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087B684",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          },
          {
            "at": "0x0087B6DE",
            "mode": "THUMB",
            "instruction": "bl",
            "target": "0x00998B90"
          }
        ]
      }
    }
  },
  "arm": {
    "valid_instructions": 1866852,
    "skipped_data_bytes": 2947776,
    "targets": {
      "0x00998B90": {
        "caller_count": 0,
        "sample_callers": []
      }
    }
  }
}
```

### Silent-Shutter diagnostic string occurrences

```json
{
  "SetSilentShutterModeForLiro": [
    {
      "file_offset": "0xCCE107",
      "virtual_addresses": [
        {
          "section": ".rodata",
          "va": "0x00CCE107"
        }
      ]
    }
  ],
  "SetSilentShutterModeForLiro NON SUPPORTED MsgID": [
    {
      "file_offset": "0xCCE107",
      "virtual_addresses": [
        {
          "section": ".rodata",
          "va": "0x00CCE107"
        }
      ]
    }
  ],
  "PARAMID_SILENT_SHUTTER_MODE UNKNOWN": [
    {
      "file_offset": "0xCCE164",
      "virtual_addresses": [
        {
          "section": ".rodata",
          "va": "0x00CCE164"
        }
      ]
    }
  ],
  "PARAMID_SILENT_SHUTTER_MODE is NULL": [
    {
      "file_offset": "0xCCE1BA",
      "virtual_addresses": [
        {
          "section": ".rodata",
          "va": "0x00CCE1BA"
        }
      ]
    }
  ]
}
```

## Interpretation limits

- PLT names are accepted only when a `.plt` entry aligns with a relocation in `.rel.plt`; unresolved layouts stay unresolved.
- PC-relative targets are computed only for the observed T16 `LDR literal` followed immediately by `ADD Rd,PC` pattern.
- A direct call edge or matching diagnostic string does not prove that the branch executes at runtime.
- The handler’s serialized `0x40E3` record is not proof of receiver acceptance, setter mutation, sensor behavior, or curtain suppression.
- One-level callee analysis is bounded. Any deeper target remains a candidate for a subsequent focused probe.
- No firmware or library bytes are modified.
