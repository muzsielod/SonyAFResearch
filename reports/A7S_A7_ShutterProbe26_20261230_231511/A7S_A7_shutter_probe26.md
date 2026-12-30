# Sony A7 / A7S Silent-Shutter Probe 26 — relative-relocation target disassembly

Generated UTC: `2026-12-30T21:15:13+00:00`

Read-only static ELF analysis. Exact library size/SHA-256 identities are checked before code inspection.

## Objective

Probe25 found these symbol-less R_ARM_RELATIVE destinations from the called PLT veneers. Probe26 follows those exact relative pointers into local Thumb code, decodes bounded CFGs, records direct callees and candidate code/data references, and compares the resulting structures. No API name is inferred for a symbol-less relocation.

## A7

Library SHA-256: `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`; size: `21,420,748`.

### Stub 0x1966c0 — slot 0x1396a50 — code 0x87f89c

- Static pointer: `0x87f89d`; relocation(s): `[{"section": ".rel.dyn", "section_index": 6, "entry_offset": 784436, "r_offset": 20539984, "r_info": 23, "symbol_index": 0, "type": 23, "symbol": "", "symbol_value": 0}]`
- Section/mapping: `.text` / `{'file_offset': 8911004, 'segment': 1, 'flags': 5, 'file_backed': True}`
- CFG: 4 instructions, 1 blocks; limits: `{'max_blocks': 40, 'max_instructions': 360, 'max_span': '0x5000', 'limit_reached': False}`

#### Bounded disassembly
```text
BLOCK 0x87f89c stop=return
0x87f89c 80 b5        push {r7, lr}
0x87f89e 00 20        movs r0, #0
0x87f8a0 00 af        add r7, sp, #0
0x87f8a2 80 bd        pop {r7, pc}
```

#### Direct calls / branches / literals
```json
{
  "calls": [],
  "branches": [],
  "indirect_exits": [],
  "pc_literals": []
}
```

#### Candidate references
```json
{
  "pointer_references": {
    "values_searched": [
      "0x87f89c",
      "0x87f89d"
    ],
    "hit_count_capped": 80,
    "hits": [
      {
        "file_offset": "0x1382cb8",
        "va": "0x138acb8",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1383398",
        "va": "0x138b398",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1383568",
        "va": "0x138b568",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x13836a8",
        "va": "0x138b6a8",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1383808",
        "va": "0x138b808",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1383e10",
        "va": "0x138be10",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1384000",
        "va": "0x138c000",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1384290",
        "va": "0x138c290",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x13844b0",
        "va": "0x138c4b0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1384740",
        "va": "0x138c740",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1384880",
        "va": "0x138c880",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1384f70",
        "va": "0x138cf70",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1385a08",
        "va": "0x138da08",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1385b70",
        "va": "0x138db70",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1386038",
        "va": "0x138e038",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x13868b0",
        "va": "0x138e8b0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1386a10",
        "va": "0x138ea10",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1386e00",
        "va": "0x138ee00",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1387008",
        "va": "0x138f008",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1387608",
        "va": "0x138f608",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1387998",
        "va": "0x138f998",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1387b90",
        "va": "0x138fb90",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1387c48",
        "va": "0x138fc48",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1387d00",
        "va": "0x138fd00",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1387db0",
        "va": "0x138fdb0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1388048",
        "va": "0x1390048",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1388560",
        "va": "0x1390560",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1388750",
        "va": "0x1390750",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1388d10",
        "va": "0x1390d10",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1388e50",
        "va": "0x1390e50",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x13891a0",
        "va": "0x13911a0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1389508",
        "va": "0x1391508",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1389648",
        "va": "0x1391648",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1389a80",
        "va": "0x1391a80",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1389b20",
        "va": "0x1391b20",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1389dc0",
        "va": "0x1391dc0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1389e78",
        "va": "0x1391e78",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138a318",
        "va": "0x1392318",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138aac0",
        "va": "0x1392ac0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138ae38",
        "va": "0x1392e38",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138b188",
        "va": "0x1393188",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138b448",
        "va": "0x1393448",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138bb68",
        "va": "0x1393b68",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138bc08",
        "va": "0x1393c08",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138be88",
        "va": "0x1393e88",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138c200",
        "va": "0x1394200",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138c640",
        "va": "0x1394640",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138c6e0",
        "va": "0x13946e0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138cb40",
        "va": "0x1394b40",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138cea0",
        "va": "0x1394ea0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138cfe0",
        "va": "0x1394fe0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138d080",
        "va": "0x1395080",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138d620",
        "va": "0x1395620",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138dac0",
        "va": "0x1395ac0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138db60",
        "va": "0x1395b60",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138dcc0",
        "va": "0x1395cc0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138e000",
        "va": "0x1396000",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138e420",
        "va": "0x1396420",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138e590",
        "va": "0x1396590",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138ea50",
        "va": "0x1396a50",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138eba0",
        "va": "0x1396ba0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138efb0",
        "va": "0x1396fb0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138f2f0",
        "va": "0x13972f0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138f588",
        "va": "0x1397588",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138f628",
        "va": "0x1397628",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138f9f0",
        "va": "0x13979f0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138faa0",
        "va": "0x1397aa0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x138fcc0",
        "va": "0x1397cc0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x13903b0",
        "va": "0x13983b0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1390450",
        "va": "0x1398450",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x13904f0",
        "va": "0x13984f0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1390780",
        "va": "0x1398780",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x13909f0",
        "va": "0x13989f0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1390ff8",
        "va": "0x1398ff8",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1391278",
        "va": "0x1399278",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x13915f8",
        "va": "0x13995f8",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x13916f0",
        "va": "0x13996f0",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1391830",
        "va": "0x1399830",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1391a48",
        "va": "0x1399a48",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0x1391c48",
        "va": "0x1399c48",
        "word": "0x87f89d",
        "section": ".data.rel.ro"
      }
    ]
  },
  "direct_call_xrefs": {
    "scanned_linear_instructions": 5285233,
    "candidate_caller_count_capped": 0,
    "hits": [],
    "method": "Capstone Thumb linear sweep with skipdata; heuristic xrefs only"
  }
}
```

## A7S

Library SHA-256: `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`; size: `16,184,848`.

### Stub 0xe3ec8 — slot 0xee4cd4 — code 0x67bb54

- Static pointer: `0x67bb55`; relocation(s): `[{"section": ".rel.dyn", "section_index": 6, "entry_offset": 563940, "r_offset": 15617236, "r_info": 23, "symbol_index": 0, "type": 23, "symbol": "", "symbol_value": 0}]`
- Section/mapping: `.text` / `{'file_offset': 6798164, 'segment': 1, 'flags': 5, 'file_backed': True}`
- CFG: 35 instructions, 1 blocks; limits: `{'max_blocks': 40, 'max_instructions': 360, 'max_span': '0x5000', 'limit_reached': False}`

#### Bounded disassembly
```text
BLOCK 0x67bb54 stop=return
0x67bb54 2d e9 f0 43  push.w {r4, r5, r6, r7, r8, sb, lr}
0x67bb58 83 b0        sub sp, #0xc
0x67bb5a 04 46        mov r4, r0
0x67bb5c 5c 26        movs r6, #0x5c
0x67bb5e 02 f1 04 08  add.w r8, r2, #4
0x67bb62 d0 f8 48 03  ldr.w r0, [r0, #0x348]
0x67bb66 00 af        add r7, sp, #0
0x67bb68 89 46        mov sb, r1
0x67bb6a 15 46        mov r5, r2
0x67bb6c 11 46        mov r1, r2
0x67bb6e 42 46        mov r2, r8
0x67bb70 06 fb 00 40  mla r0, r6, r0, r4
0x67bb74 00 f5 53 70  add.w r0, r0, #0x34c
0x67bb78 1c f0 88 f9  bl #0x697e8c
0x67bb7c d4 f8 48 03  ldr.w r0, [r4, #0x348]
0x67bb80 49 46        mov r1, sb
0x67bb82 06 fb 00 40  mla r0, r6, r0, r4
0x67bb86 00 f5 53 70  add.w r0, r0, #0x34c
0x67bb8a 1c f0 10 f9  bl #0x697dae
0x67bb8e d4 f8 48 33  ldr.w r3, [r4, #0x348]
0x67bb92 28 46        mov r0, r5
0x67bb94 06 fb 03 44  mla r4, r6, r3, r4
0x67bb98 f5 f7 58 fa  bl #0x67104c
0x67bb9c 04 f5 53 74  add.w r4, r4, #0x34c
0x67bba0 78 60        str r0, [r7, #4]
0x67bba2 40 46        mov r0, r8
0x67bba4 f5 f7 52 fa  bl #0x67104c
0x67bba8 39 1d        adds r1, r7, #4
0x67bbaa 3a 46        mov r2, r7
0x67bbac 38 60        str r0, [r7]
0x67bbae 20 46        mov r0, r4
0x67bbb0 1c f0 6c f9  bl #0x697e8c
0x67bbb4 07 f1 0c 07  add.w r7, r7, #0xc
0x67bbb8 bd 46        mov sp, r7
0x67bbba bd e8 f0 83  pop.w {r4, r5, r6, r7, r8, sb, pc}
```

#### Direct calls / branches / literals
```json
{
  "calls": [
    {
      "at": "0x67bb78",
      "instruction": "bl",
      "operand": "#0x697e8c",
      "target": "0x697e8c",
      "direct": true
    },
    {
      "at": "0x67bb8a",
      "instruction": "bl",
      "operand": "#0x697dae",
      "target": "0x697dae",
      "direct": true
    },
    {
      "at": "0x67bb98",
      "instruction": "bl",
      "operand": "#0x67104c",
      "target": "0x67104c",
      "direct": true
    },
    {
      "at": "0x67bba4",
      "instruction": "bl",
      "operand": "#0x67104c",
      "target": "0x67104c",
      "direct": true
    },
    {
      "at": "0x67bbb0",
      "instruction": "bl",
      "operand": "#0x697e8c",
      "target": "0x697e8c",
      "direct": true
    }
  ],
  "branches": [],
  "indirect_exits": [],
  "pc_literals": []
}
```

#### Candidate references
```json
{
  "pointer_references": {
    "values_searched": [
      "0x67bb54",
      "0x67bb55"
    ],
    "hit_count_capped": 2,
    "hits": [
      {
        "file_offset": "0xedccd4",
        "va": "0xee4cd4",
        "word": "0x67bb55",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0xedce4c",
        "va": "0xee4e4c",
        "word": "0x67bb55",
        "section": ".data.rel.ro"
      }
    ]
  },
  "direct_call_xrefs": {
    "scanned_linear_instructions": 3972712,
    "candidate_caller_count_capped": 0,
    "hits": [],
    "method": "Capstone Thumb linear sweep with skipdata; heuristic xrefs only"
  }
}
```

### Stub 0xe40c8 — slot 0xee4d70 — code 0x67b3f8

- Static pointer: `0x67b3f9`; relocation(s): `[{"section": ".rel.dyn", "section_index": 6, "entry_offset": 564252, "r_offset": 15617392, "r_info": 23, "symbol_index": 0, "type": 23, "symbol": "", "symbol_value": 0}]`
- Section/mapping: `.text` / `{'file_offset': 6796280, 'segment': 1, 'flags': 5, 'file_backed': True}`
- CFG: 5 instructions, 1 blocks; limits: `{'max_blocks': 40, 'max_instructions': 360, 'max_span': '0x5000', 'limit_reached': False}`

#### Bounded disassembly
```text
BLOCK 0x67b3f8 stop=unconditional_branch
0x67b3f8 80 b5        push {r7, lr}
0x67b3fa 14 30        adds r0, #0x14
0x67b3fc 00 af        add r7, sp, #0
0x67b3fe bd e8 80 40  pop.w {r7, lr}
0x67b402 fd f7 73 bc  b.w #0x678cec
```

#### Direct calls / branches / literals
```json
{
  "calls": [],
  "branches": [
    {
      "at": "0x67b402",
      "instruction": "b.w",
      "target": "0x678cec",
      "kind": "unconditional"
    }
  ],
  "indirect_exits": [],
  "pc_literals": []
}
```

#### Candidate references
```json
{
  "pointer_references": {
    "values_searched": [
      "0x67b3f8",
      "0x67b3f9"
    ],
    "hit_count_capped": 2,
    "hits": [
      {
        "file_offset": "0xedcd70",
        "va": "0xee4d70",
        "word": "0x67b3f9",
        "section": ".data.rel.ro"
      },
      {
        "file_offset": "0xedcee8",
        "va": "0xee4ee8",
        "word": "0x67b3f9",
        "section": ".data.rel.ro"
      }
    ]
  },
  "direct_call_xrefs": {
    "scanned_linear_instructions": 3972712,
    "candidate_caller_count_capped": 0,
    "hits": [],
    "method": "Capstone Thumb linear sweep with skipdata; heuristic xrefs only"
  }
}
```

## Interpretation limits

- Static R_ARM_RELATIVE contents are file values; runtime relocation execution is not observed.
- Bounded CFG roots use the Thumb bit from the pointer. CFG boundaries are heuristic because stripped binaries contain no reliable function symbols.
- Linear-sweep direct-call xrefs are candidates and may be affected by embedded data or mixed code regions.
- A local function's API role is not named without corroborating control-flow/data-flow evidence.
- No LIRO receiver acceptance, A7 setter invocation, state mutation, sensor-readout behavior, or curtain suppression is established.
- Firmware and library files are read-only; no camera is accessed, flashed, or tested.
