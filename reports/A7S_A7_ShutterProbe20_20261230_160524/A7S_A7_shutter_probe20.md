# A7 / A7S Silent-Shutter Probe 20 — 0x40E3 branch-table and handler resolution

Generated: `2026-12-30T14:07:29Z`

Read-only analysis. Both exact-hash-matched `libObj.so` files were inspected.

## Purpose

Probe 19 showed that the A7S sequence-adjacent routine loads command ID `0x40E3` and calls helper `0x009334FC`. That helper range-checks the `0x4000-0x40FF` family and uses a Thumb TBH jump table. Probe 20 resolves the exact `0x40E3` entry and attempts to follow it to the handler function pointer, while searching A7/A7S executable code for an analogous dispatcher.

## A7 full `.text` code scans

- SHA-256: `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`

### THUMB mode

- Valid decoded instructions: `5,272,884`
- Skipped data bytes: `24,698`
- `MOVW #0x40E3` hits: `3`
- TBH instructions: `557`
- Candidate `0x4000`/`0xFF` dispatcher patterns: `0`

- Immediate hit at `0x00CBC784`: `movw r0, #0x40e3`
- Immediate hit at `0x00D28B90`: `movw r2, #0x40e3`
- Immediate hit at `0x00D5EDB8`: `movw r0, #0x40e3`
### ARM mode

- Valid decoded instructions: `2,486,890`
- Skipped data bytes: `3,703,496`
- `MOVW #0x40E3` hits: `1`
- TBH instructions: `0`
- Candidate `0x4000`/`0xFF` dispatcher patterns: `0`

- Immediate hit at `0x00B81D4C`: `movwlo r6, #0x40e3`
## A7S full `.text` code scans

- SHA-256: `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`

### THUMB mode

- Valid decoded instructions: `3,965,944`
- Skipped data bytes: `13,536`
- `MOVW #0x40E3` hits: `3`
- TBH instructions: `457`
- Candidate `0x4000`/`0xFF` dispatcher patterns: `1`

- Immediate hit at `0x0093A0BC`: `movw r0, #0x40e3`
- Immediate hit at `0x009A2FAE`: `movw r2, #0x40e3`
- Immediate hit at `0x009D4100`: `movw r0, #0x40e3`

### TBH candidate `0x00933702`
```text
0x009336E2 ldr.w r2, [pc, #0x7d4]
0x009336E6 ldr r5, [r4, r2]
0x009336E8 b.w #0x934280
0x009336EC ldr.w r2, [pc, #0x7cc]
0x009336F0 ldr r5, [r4, r2]
0x009336F2 b.w #0x934280
0x009336F6 movs r5, #0
0x009336F8 sub.w r2, r6, #0x4000
0x009336FC cmp r2, #0xff
0x009336FE bhi.w #0x93427e
0x00933702 tbh [pc, r2, lsl #1]
```
### ARM mode

- Valid decoded instructions: `1,866,852`
- Skipped data bytes: `2,947,776`
- `MOVW #0x40E3` hits: `1`
- TBH instructions: `0`
- Candidate `0x4000`/`0xFF` dispatcher patterns: `0`

- Immediate hit at `0x005369A0`: `movwlo r8, #0x40e3`
## A7S command `0x40E3` exact TBH dispatch

- Dispatcher helper: `0x009334FC`
- TBH instruction: `0x00933702`
- Index: `0xE3` (command minus `0x4000`)

### Neighboring command table entries

| Command | Table slot | Halfword | Computed target |
|---:|---:|---:|---:|
| `0x40DF` | `0x009338C4` | `0x0559` | `0x009341B8` |
| `0x40E0` | `0x009338C6` | `0x055C` | `0x009341BE` |
| `0x40E1` | `0x009338C8` | `0x055F` | `0x009341C4` |
| `0x40E2` | `0x009338CA` | `0x0562` | `0x009341CA` |
| `0x40E3` | `0x009338CC` | `0x0565` | `0x009341D0` |
| `0x40E4` | `0x009338CE` | `0x0568` | `0x009341D6` |
| `0x40E5` | `0x009338D0` | `0x056B` | `0x009341DC` |
| `0x40E6` | `0x009338D2` | `0x056E` | `0x009341E2` |
| `0x40E7` | `0x009338D4` | `0x0571` | `0x009341E8` |

### Selected stub CFG

```text
0x009341D0 42 4a        ldr r2, [pc, #0x108]
0x009341D2 a5 58        ldr r5, [r4, r2]
0x009341D4 54 e0        b #0x934280
0x00934280 1a 46        mov r2, r3
0x00934282 a8 47        blx r5
0x00934284 f8 bd        pop {r3, r4, r5, r6, r7, pc}
```

### Dispatcher table base calculation

```json
{
  "ldr_instruction": "0x00933500",
  "literal_va": "0x00933E34",
  "literal_word": "0x005C7C00",
  "add_pc_instruction": "0x0093350C",
  "pc_value_added": "0x00933510",
  "computed_r4_base": "0x00EFB110",
  "computed_base_section": ".got"
}
```

### Literal offsets and indexed function-pointer resolution

```json
{
  "literal_offsets": [
    {
      "instruction": "0x009341D0",
      "literal_va": "0x009342DC",
      "offset_word": "0x0000531C",
      "offset_int": 21276
    }
  ],
  "indexed_handler_load": {
    "address": "0x009341D2",
    "size": 2,
    "bytes": "a5 58",
    "mnemonic": "ldr",
    "op_str": "r5, [r4, r2]"
  },
  "resolved_handler_pointer": {
    "offset_word": "0x0000531C",
    "computed_pointer_slot": "0x00F0042C",
    "slot_section": ".got",
    "raw_function_pointer": "0x00918951",
    "function_target": {
      "raw": "0x00918951",
      "va": "0x00918950",
      "thumb": true,
      "section": ".text",
      "section_offset": "0x832960"
    },
    "relocations_at_pointer_slot": [
      {
        "relocation_section": ".rel.dyn",
        "type": 23,
        "symbol_index": 0,
        "symbol_name": null,
        "symbol_value": null,
        "raw_word": "0x00918951"
      }
    ],
    "handler_cfg": {
      "start": "0x00918950",
      "instruction_count": 64,
      "basic_blocks": 9,
      "blocks": [
        {
          "start": "0x00918950",
          "instructions": 20,
          "end": "0x00918984",
          "stop": "unconditional_branch"
        },
        {
          "start": "0x009189C4",
          "instructions": 20,
          "end": "0x009189FA",
          "stop": "unconditional_branch"
        },
        {
          "start": "0x009189AC",
          "instructions": 3,
          "end": "0x009189B6",
          "stop": "return"
        },
        {
          "start": "0x00918984",
          "instructions": 8,
          "end": "0x0091899A",
          "stop": "unconditional_branch"
        },
        {
          "start": "0x009189B6",
          "instructions": 5,
          "end": "0x009189C4",
          "stop": "return"
        },
        {
          "start": "0x0091899A",
          "instructions": 2,
          "end": "0x0091899E",
          "stop": "unconditional_branch"
        },
        {
          "start": "0x009189A8",
          "instructions": 2,
          "end": "0x009189AC",
          "stop": "joins_previous_block"
        },
        {
          "start": "0x0091899E",
          "instructions": 4,
          "end": "0x009189A8",
          "stop": "return"
        },
        {
          "start": "0x009189A2",
          "instructions": 0,
          "end": null,
          "stop": "already_decoded"
        }
      ],
      "instructions": [
        {
          "address": "0x00918950",
          "size": 4,
          "bytes": "2d e9 f0 41",
          "mnemonic": "push.w",
          "op_str": "{r4, r5, r6, r7, r8, lr}"
        },
        {
          "address": "0x00918954",
          "size": 2,
          "bytes": "00 af",
          "mnemonic": "add",
          "op_str": "r7, sp, #0"
        },
        {
          "address": "0x00918956",
          "size": 2,
          "bytes": "05 46",
          "mnemonic": "mov",
          "op_str": "r5, r0"
        },
        {
          "address": "0x00918958",
          "size": 2,
          "bytes": "0c 46",
          "mnemonic": "mov",
          "op_str": "r4, r1"
        },
        {
          "address": "0x0091895A",
          "size": 2,
          "bytes": "90 46",
          "mnemonic": "mov",
          "op_str": "r8, r2"
        },
        {
          "address": "0x0091895C",
          "size": 4,
          "bytes": "cb f7 b4 ca",
          "mnemonic": "blx",
          "op_str": "#0xe3ec8"
        },
        {
          "address": "0x00918960",
          "size": 4,
          "bytes": "47 f2 8e 63",
          "mnemonic": "movw",
          "op_str": "r3, #0x768e"
        },
        {
          "address": "0x00918964",
          "size": 2,
          "bytes": "98 42",
          "mnemonic": "cmp",
          "op_str": "r0, r3"
        },
        {
          "address": "0x00918966",
          "size": 2,
          "bytes": "2d d0",
          "mnemonic": "beq",
          "op_str": "#0x9189c4"
        },
        {
          "address": "0x00918968",
          "size": 2,
          "bytes": "28 46",
          "mnemonic": "mov",
          "op_str": "r0, r5"
        },
        {
          "address": "0x0091896A",
          "size": 4,
          "bytes": "cb f7 ae ca",
          "mnemonic": "blx",
          "op_str": "#0xe3ec8"
        },
        {
          "address": "0x0091896E",
          "size": 4,
          "bytes": "47 f2 e6 53",
          "mnemonic": "movw",
          "op_str": "r3, #0x75e6"
        },
        {
          "address": "0x00918972",
          "size": 2,
          "bytes": "98 42",
          "mnemonic": "cmp",
          "op_str": "r0, r3"
        },
        {
          "address": "0x00918974",
          "size": 2,
          "bytes": "26 d0",
          "mnemonic": "beq",
          "op_str": "#0x9189c4"
        },
        {
          "address": "0x00918976",
          "size": 2,
          "bytes": "28 46",
          "mnemonic": "mov",
          "op_str": "r0, r5"
        },
        {
          "address": "0x00918978",
          "size": 4,
          "bytes": "cb f7 a6 ca",
          "mnemonic": "blx",
          "op_str": "#0xe3ec8"
        },
        {
          "address": "0x0091897C",
          "size": 2,
          "bytes": "01 46",
          "mnemonic": "mov",
          "op_str": "r1, r0"
        },
        {
          "address": "0x0091897E",
          "size": 2,
          "bytes": "1f 48",
          "mnemonic": "ldr",
          "op_str": "r0, [pc, #0x7c]"
        },
        {
          "address": "0x00918980",
          "size": 2,
          "bytes": "78 44",
          "mnemonic": "add",
          "op_str": "r0, pc"
        },
        {
          "address": "0x00918982",
          "size": 2,
          "bytes": "13 e0",
          "mnemonic": "b",
          "op_str": "#0x9189ac"
        },
        {
          "address": "0x009189C4",
          "size": 2,
          "bytes": "05 23",
          "mnemonic": "movs",
          "op_str": "r3, #5"
        },
        {
          "address": "0x009189C6",
          "size": 2,
          "bytes": "23 70",
          "mnemonic": "strb",
          "op_str": "r3, [r4]"
        },
        {
          "address": "0x009189C8",
          "size": 2,
          "bytes": "22 3b",
          "mnemonic": "subs",
          "op_str": "r3, #0x22"
        },
        {
          "address": "0x009189CA",
          "size": 4,
          "bytes": "84 f8 04 80",
          "mnemonic": "strb.w",
          "op_str": "r8, [r4, #4]"
        },
        {
          "address": "0x009189CE",
          "size": 2,
          "bytes": "a3 70",
          "mnemonic": "strb",
          "op_str": "r3, [r4, #2]"
        },
        {
          "address": "0x009189D0",
          "size": 2,
          "bytes": "28 46",
          "mnemonic": "mov",
          "op_str": "r0, r5"
        },
        {
          "address": "0x009189D2",
          "size": 2,
          "bytes": "5d 33",
          "mnemonic": "adds",
          "op_str": "r3, #0x5d"
        },
        {
          "address": "0x009189D4",
          "size": 4,
          "bytes": "49 f6 83 11",
          "mnemonic": "movw",
          "op_str": "r1, #0x9983"
        },
        {
          "address": "0x009189D8",
          "size": 2,
          "bytes": "e3 70",
          "mnemonic": "strb",
          "op_str": "r3, [r4, #3]"
        },
        {
          "address": "0x009189DA",
          "size": 4,
          "bytes": "4f ea 18 23",
          "mnemonic": "lsr.w",
          "op_str": "r3, r8, #8"
        },
        {
          "address": "0x009189DE",
          "size": 2,
          "bytes": "63 71",
          "mnemonic": "strb",
          "op_str": "r3, [r4, #5]"
        },
        {
          "address": "0x009189E0",
          "size": 4,
          "bytes": "4f ea 18 43",
          "mnemonic": "lsr.w",
          "op_str": "r3, r8, #0x10"
        },
        {
          "address": "0x009189E4",
          "size": 4,
          "bytes": "4f ea 18 68",
          "mnemonic": "lsr.w",
          "op_str": "r8, r8, #0x18"
        },
        {
          "address": "0x009189E8",
          "size": 2,
          "bytes": "a3 71",
          "mnemonic": "strb",
          "op_str": "r3, [r4, #6]"
        },
        {
          "address": "0x009189EA",
          "size": 4,
          "bytes": "84 f8 07 80",
          "mnemonic": "strb.w",
          "op_str": "r8, [r4, #7]"
        },
        {
          "address": "0x009189EE",
          "size": 2,
          "bytes": "00 26",
          "mnemonic": "movs",
          "op_str": "r6, #0"
        },
        {
          "address": "0x009189F0",
          "size": 4,
          "bytes": "cb f7 6a cb",
          "mnemonic": "blx",
          "op_str": "#0xe40c8"
        },
        {
          "address": "0x009189F4",
          "size": 2,
          "bytes": "00 28",
          "mnemonic": "cmp",
          "op_str": "r0, #0"
        },
        {
          "address": "0x009189F6",
          "size": 2,
          "bytes": "c5 d1",
          "mnemonic": "bne",
          "op_str": "#0x918984"
        },
        {
          "address": "0x009189F8",
          "size": 2,
          "bytes": "dd e7",
          "mnemonic": "b",
          "op_str": "#0x9189b6"
        },
        {
          "address": "0x009189AC",
          "size": 4,
          "bytes": "80 f0 f0 f8",
          "mnemonic": "bl",
          "op_str": "#0x998b90"
        },
        {
          "address": "0x009189B0",
          "size": 2,
          "bytes": "04 20",
          "mnemonic": "movs",
          "op_str": "r0, #4"
        },
        {
          "address": "0x009189B2",
          "size": 4,
          "bytes": "bd e8 f0 81",
          "mnemonic": "pop.w",
          "op_str": "{r4, r5, r6, r7, r8, pc}"
        },
        {
          "address": "0x00918984",
          "size": 4,
          "bytes": "c8 f7 f4 ce",
          "mnemonic": "blx",
          "op_str": "#0xe1770"
        },
        {
          "address": "0x00918988",
          "size": 4,
          "bytes": "b0 f5 8a 6f",
          "mnemonic": "cmp.w",
          "op_str": "r0, #0x450"
        },
        {
          "address": "0x0091898C",
          "size": 2,
          "bytes": "01 46",
          "mnemonic": "mov",
          "op_str": "r1, r0"
        },
        {
          "address": "0x0091898E",
          "size": 2,
          "bytes": "04 d0",
          "mnemonic": "beq",
          "op_str": "#0x91899a"
        },
        {
          "address": "0x00918990",
          "size": 4,
          "bytes": "40 f2 51 43",
          "mnemonic": "movw",
          "op_str": "r3, #0x451"
        },
        {
          "address": "0x00918994",
          "size": 2,
          "bytes": "98 42",
          "mnemonic": "cmp",
          "op_str": "r0, r3"
        },
        {
          "address": "0x00918996",
          "size": 2,
          "bytes": "07 d1",
          "mnemonic": "bne",
          "op_str": "#0x9189a8"
        },
        {
          "address": "0x00918998",
          "size": 2,
          "bytes": "01 e0",
          "mnemonic": "b",
          "op_str": "#0x91899e"
        },
        {
          "address": "0x009189B6",
          "size": 2,
          "bytes": "13 48",
          "mnemonic": "ldr",
          "op_str": "r0, [pc, #0x4c]"
        },
        {
          "address": "0x009189B8",
          "size": 2,
          "bytes": "78 44",
          "mnemonic": "add",
          "op_str": "r0, pc"
        },
        {
          "address": "0x009189BA",
          "size": 4,
          "bytes": "80 f0 e9 f8",
          "mnemonic": "bl",
          "op_str": "#0x998b90"
        },
        {
          "address": "0x009189BE",
          "size": 2,
          "bytes": "04 20",
          "mnemonic": "movs",
          "op_str": "r0, #4"
        },
        {
          "address": "0x009189C0",
          "size": 4,
          "bytes": "bd e8 f0 81",
          "mnemonic": "pop.w",
          "op_str": "{r4, r5, r6, r7, r8, pc}"
        },
        {
          "address": "0x0091899A",
          "size": 2,
          "bytes": "26 72",
          "mnemonic": "strb",
          "op_str": "r6, [r4, #8]"
        },
        {
          "address": "0x0091899C",
          "size": 2,
          "bytes": "01 e0",
          "mnemonic": "b",
          "op_str": "#0x9189a2"
        },
        {
          "address": "0x009189A8",
          "size": 2,
          "bytes": "15 48",
          "mnemonic": "ldr",
          "op_str": "r0, [pc, #0x54]"
        },
        {
          "address": "0x009189AA",
          "size": 2,
          "bytes": "78 44",
          "mnemonic": "add",
          "op_str": "r0, pc"
        },
        {
          "address": "0x0091899E",
          "size": 2,
          "bytes": "01 23",
          "mnemonic": "movs",
          "op_str": "r3, #1"
        },
        {
          "address": "0x009189A0",
          "size": 2,
          "bytes": "23 72",
          "mnemonic": "strb",
          "op_str": "r3, [r4, #8]"
        },
        {
          "address": "0x009189A2",
          "size": 2,
          "bytes": "30 46",
          "mnemonic": "mov",
          "op_str": "r0, r6"
        },
        {
          "address": "0x009189A4",
          "size": 4,
          "bytes": "bd e8 f0 81",
          "mnemonic": "pop.w",
          "op_str": "{r4, r5, r6, r7, r8, pc}"
        }
      ],
      "direct_calls": [
        {
          "at": "0x0091895C",
          "instruction": "blx",
          "target": "0x000E3EC8",
          "target_section": ".plt"
        },
        {
          "at": "0x0091896A",
          "instruction": "blx",
          "target": "0x000E3EC8",
          "target_section": ".plt"
        },
        {
          "at": "0x00918978",
          "instruction": "blx",
          "target": "0x000E3EC8",
          "target_section": ".plt"
        },
        {
          "at": "0x009189F0",
          "instruction": "blx",
          "target": "0x000E40C8",
          "target_section": ".plt"
        },
        {
          "at": "0x009189AC",
          "instruction": "bl",
          "target": "0x00998B90",
          "target_section": ".text"
        },
        {
          "at": "0x00918984",
          "instruction": "blx",
          "target": "0x000E1770",
          "target_section": ".plt"
        },
        {
          "at": "0x009189BA",
          "instruction": "bl",
          "target": "0x00998B90",
          "target_section": ".text"
        }
      ],
      "branches": [
        {
          "at": "0x0091895C",
          "instruction": "blx",
          "target": "0x000E3EC8",
          "conditional": true
        },
        {
          "at": "0x00918966",
          "instruction": "beq",
          "target": "0x009189C4",
          "conditional": true
        },
        {
          "at": "0x0091896A",
          "instruction": "blx",
          "target": "0x000E3EC8",
          "conditional": true
        },
        {
          "at": "0x00918974",
          "instruction": "beq",
          "target": "0x009189C4",
          "conditional": true
        },
        {
          "at": "0x00918978",
          "instruction": "blx",
          "target": "0x000E3EC8",
          "conditional": true
        },
        {
          "at": "0x00918982",
          "instruction": "b",
          "target": "0x009189AC",
          "conditional": false
        },
        {
          "at": "0x009189F0",
          "instruction": "blx",
          "target": "0x000E40C8",
          "conditional": true
        },
        {
          "at": "0x009189F6",
          "instruction": "bne",
          "target": "0x00918984",
          "conditional": true
        },
        {
          "at": "0x009189F8",
          "instruction": "b",
          "target": "0x009189B6",
          "conditional": false
        },
        {
          "at": "0x009189AC",
          "instruction": "bl",
          "target": "0x00998B90",
          "conditional": true
        },
        {
          "at": "0x00918984",
          "instruction": "blx",
          "target": "0x000E1770",
          "conditional": true
        },
        {
          "at": "0x0091898E",
          "instruction": "beq",
          "target": "0x0091899A",
          "conditional": true
        },
        {
          "at": "0x00918996",
          "instruction": "bne",
          "target": "0x009189A8",
          "conditional": true
        },
        {
          "at": "0x00918998",
          "instruction": "b",
          "target": "0x0091899E",
          "conditional": false
        },
        {
          "at": "0x009189BA",
          "instruction": "bl",
          "target": "0x00998B90",
          "conditional": true
        },
        {
          "at": "0x0091899C",
          "instruction": "b",
          "target": "0x009189A2",
          "conditional": false
        }
      ],
      "stop_conditions": [],
      "limit_reached": false,
      "pc_literal_refs": [
        {
          "instruction": "0x0091897E",
          "operand": "r0, [pc, #0x7c]",
          "literal_va": "0x009189FC",
          "literal_word": "0x003B5767",
          "literal_word_int": 3888999,
          "literal_target_map": {
            "raw": "0x003B5767",
            "va": "0x003B5766",
            "thumb": true,
            "section": ".text",
            "section_offset": "0x2CF776"
          }
        },
        {
          "instruction": "0x009189B6",
          "operand": "r0, [pc, #0x4c]",
          "literal_va": "0x00918A04",
          "literal_word": "0x003B57DE",
          "literal_word_int": 3889118,
          "literal_target_map": {
            "raw": "0x003B57DE",
            "va": "0x003B57DE",
            "thumb": false,
            "section": ".text",
            "section_offset": "0x2CF7EE"
          }
        },
        {
          "instruction": "0x009189A8",
          "operand": "r0, [pc, #0x54]",
          "literal_va": "0x00918A00",
          "literal_word": "0x003B5796",
          "literal_word_int": 3889046,
          "literal_target_map": {
            "raw": "0x003B5796",
            "va": "0x003B5796",
            "thumb": false,
            "section": ".text",
            "section_offset": "0x2CF7A6"
          }
        }
      ]
    }
  }
}
```

### Resolved handler CFG

```text
0x00918950 2d e9 f0 41  push.w {r4, r5, r6, r7, r8, lr}
0x00918954 00 af        add r7, sp, #0
0x00918956 05 46        mov r5, r0
0x00918958 0c 46        mov r4, r1
0x0091895A 90 46        mov r8, r2
0x0091895C cb f7 b4 ca  blx #0xe3ec8
0x00918960 47 f2 8e 63  movw r3, #0x768e
0x00918964 98 42        cmp r0, r3
0x00918966 2d d0        beq #0x9189c4
0x00918968 28 46        mov r0, r5
0x0091896A cb f7 ae ca  blx #0xe3ec8
0x0091896E 47 f2 e6 53  movw r3, #0x75e6
0x00918972 98 42        cmp r0, r3
0x00918974 26 d0        beq #0x9189c4
0x00918976 28 46        mov r0, r5
0x00918978 cb f7 a6 ca  blx #0xe3ec8
0x0091897C 01 46        mov r1, r0
0x0091897E 1f 48        ldr r0, [pc, #0x7c]
0x00918980 78 44        add r0, pc
0x00918982 13 e0        b #0x9189ac
0x009189C4 05 23        movs r3, #5
0x009189C6 23 70        strb r3, [r4]
0x009189C8 22 3b        subs r3, #0x22
0x009189CA 84 f8 04 80  strb.w r8, [r4, #4]
0x009189CE a3 70        strb r3, [r4, #2]
0x009189D0 28 46        mov r0, r5
0x009189D2 5d 33        adds r3, #0x5d
0x009189D4 49 f6 83 11  movw r1, #0x9983
0x009189D8 e3 70        strb r3, [r4, #3]
0x009189DA 4f ea 18 23  lsr.w r3, r8, #8
0x009189DE 63 71        strb r3, [r4, #5]
0x009189E0 4f ea 18 43  lsr.w r3, r8, #0x10
0x009189E4 4f ea 18 68  lsr.w r8, r8, #0x18
0x009189E8 a3 71        strb r3, [r4, #6]
0x009189EA 84 f8 07 80  strb.w r8, [r4, #7]
0x009189EE 00 26        movs r6, #0
0x009189F0 cb f7 6a cb  blx #0xe40c8
0x009189F4 00 28        cmp r0, #0
0x009189F6 c5 d1        bne #0x918984
0x009189F8 dd e7        b #0x9189b6
0x009189AC 80 f0 f0 f8  bl #0x998b90
0x009189B0 04 20        movs r0, #4
0x009189B2 bd e8 f0 81  pop.w {r4, r5, r6, r7, r8, pc}
0x00918984 c8 f7 f4 ce  blx #0xe1770
0x00918988 b0 f5 8a 6f  cmp.w r0, #0x450
0x0091898C 01 46        mov r1, r0
0x0091898E 04 d0        beq #0x91899a
0x00918990 40 f2 51 43  movw r3, #0x451
0x00918994 98 42        cmp r0, r3
0x00918996 07 d1        bne #0x9189a8
0x00918998 01 e0        b #0x91899e
0x009189B6 13 48        ldr r0, [pc, #0x4c]
0x009189B8 78 44        add r0, pc
0x009189BA 80 f0 e9 f8  bl #0x998b90
0x009189BE 04 20        movs r0, #4
0x009189C0 bd e8 f0 81  pop.w {r4, r5, r6, r7, r8, pc}
0x0091899A 26 72        strb r6, [r4, #8]
0x0091899C 01 e0        b #0x9189a2
0x009189A8 15 48        ldr r0, [pc, #0x54]
0x009189AA 78 44        add r0, pc
0x0091899E 01 23        movs r3, #1
0x009189A0 23 72        strb r3, [r4, #8]
0x009189A2 30 46        mov r0, r6
0x009189A4 bd e8 f0 81  pop.w {r4, r5, r6, r7, r8, pc}
```

## Limits

- The Thumb TBH PC base is instruction address + 4 (not word-aligned); the selected halfword and computed target are reported explicitly for independent checking.
- The A7/A7S whole-section Thumb sweeps are pattern searches with skip-data enabled. Instruction-shaped data and false positive dispatcher fingerprints remain possible until CFG validation.
- The A7S helper is a generic message-ID dispatcher. A selected non-null table pointer would prove that the dispatcher has a slot for that ID, not that the handler accepts the message or reaches camera capture policy.
- Relocation/runtime initialization may alter pointer values; static ELF contents do not prove a live runtime pointer.
- No firmware or library bytes are modified; only addresses, table values, and bounded instruction listings are reported.
