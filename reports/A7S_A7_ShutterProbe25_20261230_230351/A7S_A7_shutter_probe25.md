# A7 / A7S Silent-Shutter Probe 25 — PLT stub and import resolution

Generated UTC: `2026-12-30T21:03:55+00:00`

Read-only static ELF analysis. Exact library identities are checked before inspection; no firmware or library bytes are changed.

## Key handler finding

Both resolved `0x40E3` handlers compare a helper result against `0x768E` and `0x75E6`. Either value branches to the record-writing block; other values take the `NON SUPPORTED MsgID` diagnostic path. This identifies the accepted gate values, but not the semantic names of their source objects or the receiver that consumes the constructed record.

## Probe objective

Probe 25 inspects each called `.plt` address as code in ARM and Thumb modes, traces literal-based register setup without assuming a uniform PLT stride, and maps any computed indirect-load slot to the exact ELF relocation and `.dynsym` entry. A symbol is named only when that address-level match exists.

## A7

- Library SHA-256: `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`
- Library size: `21,420,748`
- `.plt`: `{'index': 9, 'name_off': 78, 'type': 1, 'flags': 6, 'addr': 1635192, 'offset': 1635192, 'size': 41236, 'link': 0, 'info': 0, 'align': 4, 'entsize': 4, 'name': '.plt'}`
- `.rel.plt` entries: `3179`
- Relocation type counts: `{'22': 3179}`

### Called PLT entries

#### `0x1931ec`

- .plt section offset: `0x3e74`
- raw bytes: `12 c6 8f e2 4a ca 8c e2 c8 f7 bc e5 78 47 c0 46 12 c6 8f e2 4a ca 8c e2 bc f7 bc e5 78 47 c0 46`
- mapping: `{'file_offset': 1651180, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0x1931ec 12 c6 8f e2  add ip, pc, #0x1200000
0x1931f0 4a ca 8c e2  add ip, ip, #0x4a000
0x1931f4 c8 f7 bc e5  ldr pc, [ip, #0x7c8]!
0x1931f8 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x1931fc 12 c6 8f e2  add ip, pc, #0x1200000
0x193200 4a ca 8c e2  add ip, ip, #0x4a000
0x193204 bc f7 bc e5  ldr pc, [ip, #0x7bc]!
0x193208 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x19320c 12 c6 8f e2  add ip, pc, #0x1200000
0x193210 4a ca 8c e2  add ip, ip, #0x4a000
0x193214 b0 f7 bc e5  ldr pc, [ip, #0x7b0]!
0x193218 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x19321c 12 c6 8f e2  add ip, pc, #0x1200000
0x193220 4a ca 8c e2  add ip, ip, #0x4a000
0x193224 a4 f7 bc e5  ldr pc, [ip, #0x7a4]!
0x193228 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
```

Thumb-state decode:
```text
0x1931ec 12 c6        stm r6!, {r1, r4}
0x1931ee 8f e2        b #0x193710
0x1931f0 4a ca        ldm r2!, {r1, r3, r6}
0x1931f2 8c e2        b #0x19370e
0x1931f4 c8 f7 bc e5  blx #0xffd5bd70
0x1931f8 78 47        bx pc
0x1931fa c0 46        mov r8, r8
0x1931fc 12 c6        stm r6!, {r1, r4}
0x1931fe 8f e2        b #0x193720
0x193200 4a ca        ldm r2!, {r1, r3, r6}
0x193202 8c e2        b #0x19371e
0x193204 bc f7 bc e5  blx #0xffd4fd80
0x193208 78 47        bx pc
0x19320a c0 46        mov r8, r8
0x19320c 12 c6        stm r6!, {r1, r4}
0x19320e 8f e2        b #0x193730
```

ARM literal/register trace:
```json
[
  {
    "address": "0x1931ec",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13931f4"
    }
  },
  {
    "address": "0x1931f0",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x4a000",
    "computed_register": {
      "register": "ip",
      "value": "0x13dd1f4"
    }
  },
  {
    "address": "0x1931f4",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x7c8]!",
    "memory_slot": "0x13dd9bc",
    "slot_mapping": {
      "file_offset": 20797884,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1619620,
        "r_offset": 20830652,
        "r_info": 196374,
        "symbol_index": 767,
        "type": 22,
        "symbol": "_ZNK3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EE8GetValueEv",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x1931f8",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x1931fc",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1393204"
    }
  },
  {
    "address": "0x193200",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x4a000",
    "computed_register": {
      "register": "ip",
      "value": "0x13dd204"
    }
  },
  {
    "address": "0x193204",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x7bc]!",
    "memory_slot": "0x13dd9c0",
    "slot_mapping": {
      "file_offset": 20797888,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1619628,
        "r_offset": 20830656,
        "r_info": 1042198,
        "symbol_index": 4071,
        "type": 22,
        "symbol": "_ZN21CmnViewModelIfWrapper19requestModelExecuteEPKcmP9ParamList",
        "symbol_value": 8790549
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x193208",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x19320c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1393214"
    }
  },
  {
    "address": "0x193210",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x4a000",
    "computed_register": {
      "register": "ip",
      "value": "0x13dd214"
    }
  },
  {
    "address": "0x193214",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x7b0]!",
    "memory_slot": "0x13dd9c4",
    "slot_mapping": {
      "file_offset": 20797892,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1619636,
        "r_offset": 20830660,
        "r_info": 196630,
        "symbol_index": 768,
        "type": 22,
        "symbol": "memset",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x193218",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x19321c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1393224"
    }
  },
  {
    "address": "0x193220",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x4a000",
    "computed_register": {
      "register": "ip",
      "value": "0x13dd224"
    }
  },
  {
    "address": "0x193224",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x7a4]!",
    "memory_slot": "0x13dd9c8",
    "slot_mapping": {
      "file_offset": 20797896,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1619644,
        "r_offset": 20830664,
        "r_info": 196886,
        "symbol_index": 769,
        "type": 22,
        "symbol": "_ZNSs6insertEjPKcj",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x193228",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x19322c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1393234"
    }
  },
  {
    "address": "0x193230",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x4a000",
    "computed_register": {
      "register": "ip",
      "value": "0x13dd234"
    }
  },
  {
    "address": "0x193234",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x798]!",
    "memory_slot": "0x13dd9cc",
    "slot_mapping": {
      "file_offset": 20797900,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1619652,
        "r_offset": 20830668,
        "r_info": 914454,
        "symbol_index": 3572,
        "type": 22,
        "symbol": "_ZN21ACT_PictureEffectPlay4castEPN2ux6wgtsys6WidgetE",
        "symbol_value": 9696457
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x193238",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1393240"
    }
  }
]
```

#### `0x19320c`

- .plt section offset: `0x3e94`
- raw bytes: `12 c6 8f e2 4a ca 8c e2 b0 f7 bc e5 78 47 c0 46 12 c6 8f e2 4a ca 8c e2 a4 f7 bc e5 78 47 c0 46`
- mapping: `{'file_offset': 1651212, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0x19320c 12 c6 8f e2  add ip, pc, #0x1200000
0x193210 4a ca 8c e2  add ip, ip, #0x4a000
0x193214 b0 f7 bc e5  ldr pc, [ip, #0x7b0]!
0x193218 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x19321c 12 c6 8f e2  add ip, pc, #0x1200000
0x193220 4a ca 8c e2  add ip, ip, #0x4a000
0x193224 a4 f7 bc e5  ldr pc, [ip, #0x7a4]!
0x193228 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x19322c 12 c6 8f e2  add ip, pc, #0x1200000
0x193230 4a ca 8c e2  add ip, ip, #0x4a000
0x193234 98 f7 bc e5  ldr pc, [ip, #0x798]!
0x193238 12 c6 8f e2  add ip, pc, #0x1200000
0x19323c 4a ca 8c e2  add ip, ip, #0x4a000
0x193240 90 f7 bc e5  ldr pc, [ip, #0x790]!
0x193244 12 c6 8f e2  add ip, pc, #0x1200000
0x193248 4a ca 8c e2  add ip, ip, #0x4a000
```

Thumb-state decode:
```text
0x19320c 12 c6        stm r6!, {r1, r4}
0x19320e 8f e2        b #0x193730
0x193210 4a ca        ldm r2!, {r1, r3, r6}
0x193212 8c e2        b #0x19372e
0x193214 b0 f7 bc e5  blx #0xffd43d90
0x193218 78 47        bx pc
0x19321a c0 46        mov r8, r8
0x19321c 12 c6        stm r6!, {r1, r4}
0x19321e 8f e2        b #0x193740
0x193220 4a ca        ldm r2!, {r1, r3, r6}
0x193222 8c e2        b #0x19373e
0x193224 a4 f7 bc e5  blx #0xffd37da0
0x193228 78 47        bx pc
0x19322a c0 46        mov r8, r8
0x19322c 12 c6        stm r6!, {r1, r4}
0x19322e 8f e2        b #0x193750
```

ARM literal/register trace:
```json
[
  {
    "address": "0x19320c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1393214"
    }
  },
  {
    "address": "0x193210",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x4a000",
    "computed_register": {
      "register": "ip",
      "value": "0x13dd214"
    }
  },
  {
    "address": "0x193214",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x7b0]!",
    "memory_slot": "0x13dd9c4",
    "slot_mapping": {
      "file_offset": 20797892,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1619636,
        "r_offset": 20830660,
        "r_info": 196630,
        "symbol_index": 768,
        "type": 22,
        "symbol": "memset",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x193218",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x19321c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1393224"
    }
  },
  {
    "address": "0x193220",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x4a000",
    "computed_register": {
      "register": "ip",
      "value": "0x13dd224"
    }
  },
  {
    "address": "0x193224",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x7a4]!",
    "memory_slot": "0x13dd9c8",
    "slot_mapping": {
      "file_offset": 20797896,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1619644,
        "r_offset": 20830664,
        "r_info": 196886,
        "symbol_index": 769,
        "type": 22,
        "symbol": "_ZNSs6insertEjPKcj",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x193228",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x19322c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1393234"
    }
  },
  {
    "address": "0x193230",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x4a000",
    "computed_register": {
      "register": "ip",
      "value": "0x13dd234"
    }
  },
  {
    "address": "0x193234",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x798]!",
    "memory_slot": "0x13dd9cc",
    "slot_mapping": {
      "file_offset": 20797900,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1619652,
        "r_offset": 20830668,
        "r_info": 914454,
        "symbol_index": 3572,
        "type": 22,
        "symbol": "_ZN21ACT_PictureEffectPlay4castEPN2ux6wgtsys6WidgetE",
        "symbol_value": 9696457
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x193238",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1393240"
    }
  },
  {
    "address": "0x19323c",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x4a000",
    "computed_register": {
      "register": "ip",
      "value": "0x13dd240"
    }
  },
  {
    "address": "0x193240",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x790]!",
    "memory_slot": "0x13dd9d0",
    "slot_mapping": {
      "file_offset": 20797904,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1619660,
        "r_offset": 20830672,
        "r_info": 197142,
        "symbol_index": 770,
        "type": 22,
        "symbol": "_ZN5MprIf13ChangePbSpeedEN3MPR9PlaySpeedE",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x193244",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x139324c"
    }
  },
  {
    "address": "0x193248",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x4a000",
    "computed_register": {
      "register": "ip",
      "value": "0x13dd24c"
    }
  },
  {
    "address": "0x19324c",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x788]!",
    "memory_slot": "0x13dd9d4",
    "slot_mapping": {
      "file_offset": 20797908,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1619668,
        "r_offset": 20830676,
        "r_info": 807958,
        "symbol_index": 3156,
        "type": 22,
        "symbol": "_ZN5Event12setParamListEP9ParamList",
        "symbol_value": 11481119
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x193250",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1393258"
    }
  },
  {
    "address": "0x193254",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x4a000",
    "computed_register": {
      "register": "ip",
      "value": "0x13dd258"
    }
  },
  {
    "address": "0x193258",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x780]!",
    "memory_slot": "0x13dd9d8",
    "slot_mapping": {
      "file_offset": 20797912,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1619676,
        "r_offset": 20830680,
        "r_info": 197398,
        "symbol_index": 771,
        "type": 22,
        "symbol": "_ZN5MprIf22GetTotalPbTimeInFolderEmN3MPR14EntryConditionENS0_7EntryIdEm",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  }
]
```

#### `0x194f94`

- .plt section offset: `0x5c1c`
- raw bytes: `12 c6 8f e2 49 ca 8c e2 40 f3 bc e5 78 47 c0 46 12 c6 8f e2 49 ca 8c e2 34 f3 bc e5 12 c6 8f e2`
- mapping: `{'file_offset': 1658772, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0x194f94 12 c6 8f e2  add ip, pc, #0x1200000
0x194f98 49 ca 8c e2  add ip, ip, #0x49000
0x194f9c 40 f3 bc e5  ldr pc, [ip, #0x340]!
0x194fa0 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x194fa4 12 c6 8f e2  add ip, pc, #0x1200000
0x194fa8 49 ca 8c e2  add ip, ip, #0x49000
0x194fac 34 f3 bc e5  ldr pc, [ip, #0x334]!
0x194fb0 12 c6 8f e2  add ip, pc, #0x1200000
0x194fb4 49 ca 8c e2  add ip, ip, #0x49000
0x194fb8 2c f3 bc e5  ldr pc, [ip, #0x32c]!
0x194fbc 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x194fc0 12 c6 8f e2  add ip, pc, #0x1200000
0x194fc4 49 ca 8c e2  add ip, ip, #0x49000
0x194fc8 20 f3 bc e5  ldr pc, [ip, #0x320]!
0x194fcc 12 c6 8f e2  add ip, pc, #0x1200000
0x194fd0 49 ca 8c e2  add ip, ip, #0x49000
```

Thumb-state decode:
```text
0x194f94 12 c6        stm r6!, {r1, r4}
0x194f96 8f e2        b #0x1954b8
0x194f98 49 ca        ldm r2!, {r0, r3, r6}
0x194f9a 8c e2        b #0x1954b6
0x194f9c 40 f3 bc e5  blx #0x8d5b18
0x194fa0 78 47        bx pc
0x194fa2 c0 46        mov r8, r8
0x194fa4 12 c6        stm r6!, {r1, r4}
0x194fa6 8f e2        b #0x1954c8
0x194fa8 49 ca        ldm r2!, {r0, r3, r6}
0x194faa 8c e2        b #0x1954c6
0x194fac 34 f3 bc e5  blx #0x8c9b28
0x194fb0 12 c6        stm r6!, {r1, r4}
0x194fb2 8f e2        b #0x1954d4
0x194fb4 49 ca        ldm r2!, {r0, r3, r6}
0x194fb6 8c e2        b #0x1954d2
```

ARM literal/register trace:
```json
[
  {
    "address": "0x194f94",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1394f9c"
    }
  },
  {
    "address": "0x194f98",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x49000",
    "computed_register": {
      "register": "ip",
      "value": "0x13ddf9c"
    }
  },
  {
    "address": "0x194f9c",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x340]!",
    "memory_slot": "0x13de2dc",
    "slot_mapping": {
      "file_offset": 20800220,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1624292,
        "r_offset": 20832988,
        "r_info": 293398,
        "symbol_index": 1146,
        "type": 22,
        "symbol": "osal_snd_sync_direct",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x194fa0",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x194fa4",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1394fac"
    }
  },
  {
    "address": "0x194fa8",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x49000",
    "computed_register": {
      "register": "ip",
      "value": "0x13ddfac"
    }
  },
  {
    "address": "0x194fac",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x334]!",
    "memory_slot": "0x13de2e0",
    "slot_mapping": {
      "file_offset": 20800224,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1624300,
        "r_offset": 20832992,
        "r_info": 641302,
        "symbol_index": 2505,
        "type": 22,
        "symbol": "_ZN16WrapperArtFilter12setArtFilterEP15ViewBaseProductNS_18WRAPPER_ART_FILTERE",
        "symbol_value": 8823325
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x194fb0",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1394fb8"
    }
  },
  {
    "address": "0x194fb4",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x49000",
    "computed_register": {
      "register": "ip",
      "value": "0x13ddfb8"
    }
  },
  {
    "address": "0x194fb8",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x32c]!",
    "memory_slot": "0x13de2e4",
    "slot_mapping": {
      "file_offset": 20800228,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1624308,
        "r_offset": 20832996,
        "r_info": 981782,
        "symbol_index": 3835,
        "type": 22,
        "symbol": "_ZN19CmnViewBigModelUtil25isRecModeDivideStillMovieEv",
        "symbol_value": 8573841
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x194fbc",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x194fc0",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1394fc8"
    }
  },
  {
    "address": "0x194fc4",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x49000",
    "computed_register": {
      "register": "ip",
      "value": "0x13ddfc8"
    }
  },
  {
    "address": "0x194fc8",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x320]!",
    "memory_slot": "0x13de2e8",
    "slot_mapping": {
      "file_offset": 20800232,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1624316,
        "r_offset": 20833000,
        "r_info": 976662,
        "symbol_index": 3815,
        "type": 22,
        "symbol": "_ZN18PAS_ThumbNailIndex4castEPN2ux6wgtsys6WidgetE",
        "symbol_value": 10229221
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x194fcc",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1394fd4"
    }
  },
  {
    "address": "0x194fd0",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x49000",
    "computed_register": {
      "register": "ip",
      "value": "0x13ddfd4"
    }
  },
  {
    "address": "0x194fd4",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x318]!",
    "memory_slot": "0x13de2ec",
    "slot_mapping": {
      "file_offset": 20800236,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1624324,
        "r_offset": 20833004,
        "r_info": 293654,
        "symbol_index": 1147,
        "type": 22,
        "symbol": "_Z17envDebugPrintInitv",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x194fd8",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x194fdc",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1394fe4"
    }
  },
  {
    "address": "0x194fe0",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x49000",
    "computed_register": {
      "register": "ip",
      "value": "0x13ddfe4"
    }
  }
]
```

#### `0x196090`

- .plt section offset: `0x6d18`
- raw bytes: `12 c6 8f e2 48 ca 8c e2 80 f7 bc e5 12 c6 8f e2 48 ca 8c e2 78 f7 bc e5 12 c6 8f e2 48 ca 8c e2`
- mapping: `{'file_offset': 1663120, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0x196090 12 c6 8f e2  add ip, pc, #0x1200000
0x196094 48 ca 8c e2  add ip, ip, #72, #20
0x196098 80 f7 bc e5  ldr pc, [ip, #0x780]!
0x19609c 12 c6 8f e2  add ip, pc, #0x1200000
0x1960a0 48 ca 8c e2  add ip, ip, #72, #20
0x1960a4 78 f7 bc e5  ldr pc, [ip, #0x778]!
0x1960a8 12 c6 8f e2  add ip, pc, #0x1200000
0x1960ac 48 ca 8c e2  add ip, ip, #72, #20
0x1960b0 70 f7 bc e5  ldr pc, [ip, #0x770]!
0x1960b4 12 c6 8f e2  add ip, pc, #0x1200000
0x1960b8 48 ca 8c e2  add ip, ip, #72, #20
0x1960bc 68 f7 bc e5  ldr pc, [ip, #0x768]!
0x1960c0 12 c6 8f e2  add ip, pc, #0x1200000
0x1960c4 48 ca 8c e2  add ip, ip, #72, #20
0x1960c8 60 f7 bc e5  ldr pc, [ip, #0x760]!
0x1960cc 12 c6 8f e2  add ip, pc, #0x1200000
```

Thumb-state decode:
```text
0x196090 12 c6        stm r6!, {r1, r4}
0x196092 8f e2        b #0x1965b4
0x196094 48 ca        ldm r2!, {r3, r6}
0x196096 8c e2        b #0x1965b2
0x196098 80 f7 bc e5  blx #0xffd16c14
0x19609c 12 c6        stm r6!, {r1, r4}
0x19609e 8f e2        b #0x1965c0
0x1960a0 48 ca        ldm r2!, {r3, r6}
0x1960a2 8c e2        b #0x1965be
0x1960a4 78 f7 bc e5  blx #0xffd0ec20
0x1960a8 12 c6        stm r6!, {r1, r4}
0x1960aa 8f e2        b #0x1965cc
0x1960ac 48 ca        ldm r2!, {r3, r6}
0x1960ae 8c e2        b #0x1965ca
0x1960b0 70 f7 bc e5  blx #0xffd06c2c
0x1960b4 12 c6        stm r6!, {r1, r4}
```

ARM literal/register trace:
```json
[
  {
    "address": "0x196090",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1396098"
    }
  },
  {
    "address": "0x196094",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x13960e0"
    }
  },
  {
    "address": "0x196098",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x780]!",
    "memory_slot": "0x1396860",
    "slot_mapping": {
      "file_offset": 20506720,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1484452,
        "r_offset": 20539488,
        "r_info": 733186,
        "symbol_index": 2864,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter8getUint8EtRh",
        "symbol_value": 6572805
      }
    ],
    "indirect_branch_target": "0x0"
  },
  {
    "address": "0x19609c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13960a4"
    }
  },
  {
    "address": "0x1960a0",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x13960ec"
    }
  },
  {
    "address": "0x1960a4",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x778]!",
    "memory_slot": "0x1396864",
    "slot_mapping": {
      "file_offset": 20506724,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1490332,
        "r_offset": 20539492,
        "r_info": 625666,
        "symbol_index": 2444,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter9getSint16EtRs",
        "symbol_value": 6572813
      }
    ],
    "indirect_branch_target": "0x0"
  },
  {
    "address": "0x1960a8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13960b0"
    }
  },
  {
    "address": "0x1960ac",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x13960f8"
    }
  },
  {
    "address": "0x1960b0",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x770]!",
    "memory_slot": "0x1396868",
    "slot_mapping": {
      "file_offset": 20506728,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1496212,
        "r_offset": 20539496,
        "r_info": 643074,
        "symbol_index": 2512,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter9getUint16EtRt",
        "symbol_value": 6572821
      }
    ],
    "indirect_branch_target": "0x0"
  },
  {
    "address": "0x1960b4",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13960bc"
    }
  },
  {
    "address": "0x1960b8",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x1396104"
    }
  },
  {
    "address": "0x1960bc",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x768]!",
    "memory_slot": "0x139686c",
    "slot_mapping": {
      "file_offset": 20506732,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1502092,
        "r_offset": 20539500,
        "r_info": 905986,
        "symbol_index": 3539,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter9getSint32EtRi",
        "symbol_value": 6572829
      }
    ],
    "indirect_branch_target": "0x0"
  },
  {
    "address": "0x1960c0",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13960c8"
    }
  },
  {
    "address": "0x1960c4",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x1396110"
    }
  },
  {
    "address": "0x1960c8",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x760]!",
    "memory_slot": "0x1396870",
    "slot_mapping": {
      "file_offset": 20506736,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1507972,
        "r_offset": 20539504,
        "r_info": 920578,
        "symbol_index": 3596,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter9getUint32EtRj",
        "symbol_value": 6572837
      }
    ],
    "indirect_branch_target": "0x0"
  },
  {
    "address": "0x1960cc",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13960d4"
    }
  },
  {
    "address": "0x1960d0",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x139611c"
    }
  },
  {
    "address": "0x1960d4",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x758]!",
    "memory_slot": "0x1396874",
    "slot_mapping": {
      "file_offset": 20506740,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1513852,
        "r_offset": 20539508,
        "r_info": 865282,
        "symbol_index": 3380,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter9getSint64EtRx",
        "symbol_value": 6572845
      }
    ],
    "indirect_branch_target": "0x0"
  },
  {
    "address": "0x1960d8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13960e0"
    }
  },
  {
    "address": "0x1960dc",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x1396128"
    }
  }
]
```

#### `0x1966c0`

- .plt section offset: `0x7348`
- raw bytes: `12 c6 8f e2 48 ca 8c e2 40 f3 bc e5 78 47 c0 46 12 c6 8f e2 48 ca 8c e2 34 f3 bc e5 78 47 c0 46`
- mapping: `{'file_offset': 1664704, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0x1966c0 12 c6 8f e2  add ip, pc, #0x1200000
0x1966c4 48 ca 8c e2  add ip, ip, #72, #20
0x1966c8 40 f3 bc e5  ldr pc, [ip, #0x340]!
0x1966cc 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x1966d0 12 c6 8f e2  add ip, pc, #0x1200000
0x1966d4 48 ca 8c e2  add ip, ip, #72, #20
0x1966d8 34 f3 bc e5  ldr pc, [ip, #0x334]!
0x1966dc 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x1966e0 12 c6 8f e2  add ip, pc, #0x1200000
0x1966e4 48 ca 8c e2  add ip, ip, #72, #20
0x1966e8 28 f3 bc e5  ldr pc, [ip, #0x328]!
0x1966ec 12 c6 8f e2  add ip, pc, #0x1200000
0x1966f0 48 ca 8c e2  add ip, ip, #72, #20
0x1966f4 20 f3 bc e5  ldr pc, [ip, #0x320]!
0x1966f8 12 c6 8f e2  add ip, pc, #0x1200000
0x1966fc 48 ca 8c e2  add ip, ip, #72, #20
```

Thumb-state decode:
```text
0x1966c0 12 c6        stm r6!, {r1, r4}
0x1966c2 8f e2        b #0x196be4
0x1966c4 48 ca        ldm r2!, {r3, r6}
0x1966c6 8c e2        b #0x196be2
0x1966c8 40 f3 bc e5  blx #0x8d7244
0x1966cc 78 47        bx pc
0x1966ce c0 46        mov r8, r8
0x1966d0 12 c6        stm r6!, {r1, r4}
0x1966d2 8f e2        b #0x196bf4
0x1966d4 48 ca        ldm r2!, {r3, r6}
0x1966d6 8c e2        b #0x196bf2
0x1966d8 34 f3 bc e5  blx #0x8cb254
0x1966dc 78 47        bx pc
0x1966de c0 46        mov r8, r8
0x1966e0 12 c6        stm r6!, {r1, r4}
0x1966e2 8f e2        b #0x196c04
```

ARM literal/register trace:
```json
[
  {
    "address": "0x1966c0",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13966c8"
    }
  },
  {
    "address": "0x1966c4",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x1396710"
    }
  },
  {
    "address": "0x1966c8",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x340]!",
    "memory_slot": "0x1396a50",
    "slot_mapping": {
      "file_offset": 20507216,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x87f89d",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 784436,
        "r_offset": 20539984,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x87f89d"
  },
  {
    "address": "0x1966cc",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x1966d0",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13966d8"
    }
  },
  {
    "address": "0x1966d4",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x1396720"
    }
  },
  {
    "address": "0x1966d8",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x334]!",
    "memory_slot": "0x1396a54",
    "slot_mapping": {
      "file_offset": 20507220,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x87f8a5",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 784444,
        "r_offset": 20539988,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x87f8a5"
  },
  {
    "address": "0x1966dc",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x1966e0",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13966e8"
    }
  },
  {
    "address": "0x1966e4",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x1396730"
    }
  },
  {
    "address": "0x1966e8",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x328]!",
    "memory_slot": "0x1396a58",
    "slot_mapping": {
      "file_offset": 20507224,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x87f8ad",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 784452,
        "r_offset": 20539992,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x87f8ad"
  },
  {
    "address": "0x1966ec",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13966f4"
    }
  },
  {
    "address": "0x1966f0",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x139673c"
    }
  },
  {
    "address": "0x1966f4",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x320]!",
    "memory_slot": "0x1396a5c",
    "slot_mapping": {
      "file_offset": 20507228,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x87fd0d",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 784460,
        "r_offset": 20539996,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x87fd0d"
  },
  {
    "address": "0x1966f8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1396700"
    }
  },
  {
    "address": "0x1966fc",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x1396748"
    }
  },
  {
    "address": "0x196700",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x318]!",
    "memory_slot": "0x1396a60",
    "slot_mapping": {
      "file_offset": 20507232,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x87fd25",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 784468,
        "r_offset": 20540000,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x87fd25"
  },
  {
    "address": "0x196704",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x139670c"
    }
  },
  {
    "address": "0x196708",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x1396754"
    }
  },
  {
    "address": "0x19670c",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x310]!",
    "memory_slot": "0x1396a64",
    "slot_mapping": {
      "file_offset": 20507236,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1478596,
        "r_offset": 20540004,
        "r_info": 638722,
        "symbol_index": 2495,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter8getSint8EtRa",
        "symbol_value": 6572797
      }
    ],
    "indirect_branch_target": "0x0"
  }
]
```

#### `0x19696c`

- .plt section offset: `0x75f4`
- raw bytes: `12 c6 8f e2 48 ca 8c e2 64 f1 bc e5 78 47 c0 46 12 c6 8f e2 48 ca 8c e2 58 f1 bc e5 12 c6 8f e2`
- mapping: `{'file_offset': 1665388, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0x19696c 12 c6 8f e2  add ip, pc, #0x1200000
0x196970 48 ca 8c e2  add ip, ip, #72, #20
0x196974 64 f1 bc e5  ldr pc, [ip, #0x164]!
0x196978 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x19697c 12 c6 8f e2  add ip, pc, #0x1200000
0x196980 48 ca 8c e2  add ip, ip, #72, #20
0x196984 58 f1 bc e5  ldr pc, [ip, #0x158]!
0x196988 12 c6 8f e2  add ip, pc, #0x1200000
0x19698c 48 ca 8c e2  add ip, ip, #72, #20
0x196990 50 f1 bc e5  ldr pc, [ip, #0x150]!
0x196994 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x196998 12 c6 8f e2  add ip, pc, #0x1200000
0x19699c 48 ca 8c e2  add ip, ip, #72, #20
0x1969a0 44 f1 bc e5  ldr pc, [ip, #0x144]!
0x1969a4 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x1969a8 12 c6 8f e2  add ip, pc, #0x1200000
```

Thumb-state decode:
```text
0x19696c 12 c6        stm r6!, {r1, r4}
0x19696e 8f e2        b #0x196e90
0x196970 48 ca        ldm r2!, {r3, r6}
0x196972 8c e2        b #0x196e8e
0x196974 64 f1 bc e5  blx #0x6fb4f0
0x196978 78 47        bx pc
0x19697a c0 46        mov r8, r8
0x19697c 12 c6        stm r6!, {r1, r4}
0x19697e 8f e2        b #0x196ea0
0x196980 48 ca        ldm r2!, {r3, r6}
0x196982 8c e2        b #0x196e9e
0x196984 58 f1 bc e5  blx #0x6ef500
0x196988 12 c6        stm r6!, {r1, r4}
0x19698a 8f e2        b #0x196eac
0x19698c 48 ca        ldm r2!, {r3, r6}
0x19698e 8c e2        b #0x196eaa
```

ARM literal/register trace:
```json
[
  {
    "address": "0x19696c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1396974"
    }
  },
  {
    "address": "0x196970",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x13969bc"
    }
  },
  {
    "address": "0x196974",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x164]!",
    "memory_slot": "0x1396b20",
    "slot_mapping": {
      "file_offset": 20507424,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1519764,
        "r_offset": 20540192,
        "r_info": 879618,
        "symbol_index": 3436,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter9getUint64EtRy",
        "symbol_value": 6572853
      }
    ],
    "indirect_branch_target": "0x0"
  },
  {
    "address": "0x196978",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x19697c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1396984"
    }
  },
  {
    "address": "0x196980",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x13969cc"
    }
  },
  {
    "address": "0x196984",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x158]!",
    "memory_slot": "0x1396b24",
    "slot_mapping": {
      "file_offset": 20507428,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1525644,
        "r_offset": 20540196,
        "r_info": 702978,
        "symbol_index": 2746,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter9getReal32EtRf",
        "symbol_value": 6572861
      }
    ],
    "indirect_branch_target": "0x0"
  },
  {
    "address": "0x196988",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1396990"
    }
  },
  {
    "address": "0x19698c",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x13969d8"
    }
  },
  {
    "address": "0x196990",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x150]!",
    "memory_slot": "0x1396b28",
    "slot_mapping": {
      "file_offset": 20507432,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1531524,
        "r_offset": 20540200,
        "r_info": 657922,
        "symbol_index": 2570,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter9getReal64EtRd",
        "symbol_value": 6572869
      }
    ],
    "indirect_branch_target": "0x0"
  },
  {
    "address": "0x196994",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x196998",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13969a0"
    }
  },
  {
    "address": "0x19699c",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x13969e8"
    }
  },
  {
    "address": "0x1969a0",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x144]!",
    "memory_slot": "0x1396b2c",
    "slot_mapping": {
      "file_offset": 20507436,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1537404,
        "r_offset": 20540204,
        "r_info": 846338,
        "symbol_index": 3306,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter14getAsciiStringEtRPKc",
        "symbol_value": 6572877
      }
    ],
    "indirect_branch_target": "0x0"
  },
  {
    "address": "0x1969a4",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x1969a8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13969b0"
    }
  },
  {
    "address": "0x1969ac",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x13969f8"
    }
  },
  {
    "address": "0x1969b0",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x138]!",
    "memory_slot": "0x1396b30",
    "slot_mapping": {
      "file_offset": 20507440,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x0",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 1543284,
        "r_offset": 20540208,
        "r_info": 606210,
        "symbol_index": 2368,
        "type": 2,
        "symbol": "_ZN2ux6wgtlay15LayoutConverter16getUnicodeStringEtRPKc",
        "symbol_value": 6572885
      }
    ],
    "indirect_branch_target": "0x0"
  },
  {
    "address": "0x1969b4",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13969bc"
    }
  },
  {
    "address": "0x1969b8",
    "mnemonic": "add",
    "op_str": "ip, ip, #72, #20",
    "computed_register": {
      "register": "ip",
      "value": "0x1396a04"
    }
  }
]
```

#### `0x1973f8`

- .plt section offset: `0x8080`
- raw bytes: `12 c6 8f e2 47 ca 8c e2 14 fa bc e5 12 c6 8f e2 47 ca 8c e2 0c fa bc e5 12 c6 8f e2 47 ca 8c e2`
- mapping: `{'file_offset': 1668088, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0x1973f8 12 c6 8f e2  add ip, pc, #0x1200000
0x1973fc 47 ca 8c e2  add ip, ip, #0x47000
0x197400 14 fa bc e5  ldr pc, [ip, #0xa14]!
0x197404 12 c6 8f e2  add ip, pc, #0x1200000
0x197408 47 ca 8c e2  add ip, ip, #0x47000
0x19740c 0c fa bc e5  ldr pc, [ip, #0xa0c]!
0x197410 12 c6 8f e2  add ip, pc, #0x1200000
0x197414 47 ca 8c e2  add ip, ip, #0x47000
0x197418 04 fa bc e5  ldr pc, [ip, #0xa04]!
0x19741c 12 c6 8f e2  add ip, pc, #0x1200000
0x197420 47 ca 8c e2  add ip, ip, #0x47000
0x197424 fc f9 bc e5  ldr pc, [ip, #0x9fc]!
0x197428 12 c6 8f e2  add ip, pc, #0x1200000
0x19742c 47 ca 8c e2  add ip, ip, #0x47000
0x197430 f4 f9 bc e5  ldr pc, [ip, #0x9f4]!
0x197434 12 c6 8f e2  add ip, pc, #0x1200000
```

Thumb-state decode:
```text
0x1973f8 12 c6        stm r6!, {r1, r4}
0x1973fa 8f e2        b #0x19791c
0x1973fc 47 ca        ldm r2, {r0, r1, r2, r6}
0x1973fe 8c e2        b #0x19791a
0x197400 14 fa        .byte 0x14, 0xfa
0x197402 bc e5        b #0x196f7e
0x197404 12 c6        stm r6!, {r1, r4}
0x197406 8f e2        b #0x197928
0x197408 47 ca        ldm r2, {r0, r1, r2, r6}
0x19740a 8c e2        b #0x197926
0x19740c 0c fa        .byte 0x0c, 0xfa
0x19740e bc e5        b #0x196f8a
0x197410 12 c6        stm r6!, {r1, r4}
0x197412 8f e2        b #0x197934
0x197414 47 ca        ldm r2, {r0, r1, r2, r6}
0x197416 8c e2        b #0x197932
```

ARM literal/register trace:
```json
[
  {
    "address": "0x1973f8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1397400"
    }
  },
  {
    "address": "0x1973fc",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x47000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de400"
    }
  },
  {
    "address": "0x197400",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xa14]!",
    "memory_slot": "0x13dee14",
    "slot_mapping": {
      "file_offset": 20803092,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1630036,
        "r_offset": 20835860,
        "r_info": 404502,
        "symbol_index": 1580,
        "type": 22,
        "symbol": "osal_valloc_msg_wait",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x197404",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x139740c"
    }
  },
  {
    "address": "0x197408",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x47000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de40c"
    }
  },
  {
    "address": "0x19740c",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xa0c]!",
    "memory_slot": "0x13dee18",
    "slot_mapping": {
      "file_offset": 20803096,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1630044,
        "r_offset": 20835864,
        "r_info": 404758,
        "symbol_index": 1581,
        "type": 22,
        "symbol": "_ZN16DataflowInfraMsg8GetSrcIdEPj",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x197410",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1397418"
    }
  },
  {
    "address": "0x197414",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x47000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de418"
    }
  },
  {
    "address": "0x197418",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xa04]!",
    "memory_slot": "0x13dee1c",
    "slot_mapping": {
      "file_offset": 20803100,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1630052,
        "r_offset": 20835868,
        "r_info": 405014,
        "symbol_index": 1582,
        "type": 22,
        "symbol": "_ZN5MprIf35BeginConvertBurstShotGrpToConditionEmN3MPR14EntryConditionENS0_7EntryIdEmm",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x19741c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1397424"
    }
  },
  {
    "address": "0x197420",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x47000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de424"
    }
  },
  {
    "address": "0x197424",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x9fc]!",
    "memory_slot": "0x13dee20",
    "slot_mapping": {
      "file_offset": 20803104,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1630060,
        "r_offset": 20835872,
        "r_info": 965910,
        "symbol_index": 3773,
        "type": 22,
        "symbol": "_ZN18ACT_IconMovieAudioD1Ev",
        "symbol_value": 9538801
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x197428",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1397430"
    }
  },
  {
    "address": "0x19742c",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x47000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de430"
    }
  },
  {
    "address": "0x197430",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x9f4]!",
    "memory_slot": "0x13dee24",
    "slot_mapping": {
      "file_offset": 20803108,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1630068,
        "r_offset": 20835876,
        "r_info": 405270,
        "symbol_index": 1583,
        "type": 22,
        "symbol": "_ZN31C_DataflowInfra_Entry_BreakInfoD1Ev",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x197434",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x139743c"
    }
  },
  {
    "address": "0x197438",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x47000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de43c"
    }
  },
  {
    "address": "0x19743c",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x9ec]!",
    "memory_slot": "0x13dee28",
    "slot_mapping": {
      "file_offset": 20803112,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1630076,
        "r_offset": 20835880,
        "r_info": 1092118,
        "symbol_index": 4266,
        "type": 22,
        "symbol": "TsOtScriptList_init",
        "symbol_value": 6230103
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x197440",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1397448"
    }
  },
  {
    "address": "0x197444",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x47000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de448"
    }
  }
]
```

#### `0x198648`

- .plt section offset: `0x92d0`
- raw bytes: `12 c6 8f e2 46 ca 8c e2 6c fd bc e5 12 c6 8f e2 46 ca 8c e2 64 fd bc e5 12 c6 8f e2 46 ca 8c e2`
- mapping: `{'file_offset': 1672776, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0x198648 12 c6 8f e2  add ip, pc, #0x1200000
0x19864c 46 ca 8c e2  add ip, ip, #0x46000
0x198650 6c fd bc e5  ldr pc, [ip, #0xd6c]!
0x198654 12 c6 8f e2  add ip, pc, #0x1200000
0x198658 46 ca 8c e2  add ip, ip, #0x46000
0x19865c 64 fd bc e5  ldr pc, [ip, #0xd64]!
0x198660 12 c6 8f e2  add ip, pc, #0x1200000
0x198664 46 ca 8c e2  add ip, ip, #0x46000
0x198668 5c fd bc e5  ldr pc, [ip, #0xd5c]!
0x19866c 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x198670 12 c6 8f e2  add ip, pc, #0x1200000
0x198674 46 ca 8c e2  add ip, ip, #0x46000
0x198678 50 fd bc e5  ldr pc, [ip, #0xd50]!
0x19867c 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0x198680 12 c6 8f e2  add ip, pc, #0x1200000
0x198684 46 ca 8c e2  add ip, ip, #0x46000
```

Thumb-state decode:
```text
0x198648 12 c6        stm r6!, {r1, r4}
0x19864a 8f e2        b #0x198b6c
0x19864c 46 ca        ldm r2, {r1, r2, r6}
0x19864e 8c e2        b #0x198b6a
0x198650 6c fd bc e5  stc2l p5, c14, [ip, #-0x2f0]!
0x198654 12 c6        stm r6!, {r1, r4}
0x198656 8f e2        b #0x198b78
0x198658 46 ca        ldm r2, {r1, r2, r6}
0x19865a 8c e2        b #0x198b76
0x19865c 64 fd bc e5  stc2l p5, c14, [r4, #-0x2f0]!
0x198660 12 c6        stm r6!, {r1, r4}
0x198662 8f e2        b #0x198b84
0x198664 46 ca        ldm r2, {r1, r2, r6}
0x198666 8c e2        b #0x198b82
0x198668 5c fd bc e5  ldc2l p5, c14, [ip, #-0x2f0]
0x19866c 78 47        bx pc
```

ARM literal/register trace:
```json
[
  {
    "address": "0x198648",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1398650"
    }
  },
  {
    "address": "0x19864c",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de650"
    }
  },
  {
    "address": "0x198650",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xd6c]!",
    "memory_slot": "0x13df3bc",
    "slot_mapping": {
      "file_offset": 20804540,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1632932,
        "r_offset": 20837308,
        "r_info": 460566,
        "symbol_index": 1799,
        "type": 22,
        "symbol": "osal_free_msg",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x198654",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x139865c"
    }
  },
  {
    "address": "0x198658",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de65c"
    }
  },
  {
    "address": "0x19865c",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xd64]!",
    "memory_slot": "0x13df3c0",
    "slot_mapping": {
      "file_offset": 20804544,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1632940,
        "r_offset": 20837312,
        "r_info": 460822,
        "symbol_index": 1800,
        "type": 22,
        "symbol": "_ZN3MWF8RsrcAcsr7ReleaseEv",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x198660",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1398668"
    }
  },
  {
    "address": "0x198664",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de668"
    }
  },
  {
    "address": "0x198668",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xd5c]!",
    "memory_slot": "0x13df3c4",
    "slot_mapping": {
      "file_offset": 20804548,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1632948,
        "r_offset": 20837316,
        "r_info": 506902,
        "symbol_index": 1980,
        "type": 22,
        "symbol": "_ZN14UpdaterWrapper10initializeEv",
        "symbol_value": 4654165
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x19866c",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x198670",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1398678"
    }
  },
  {
    "address": "0x198674",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de678"
    }
  },
  {
    "address": "0x198678",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xd50]!",
    "memory_slot": "0x13df3c8",
    "slot_mapping": {
      "file_offset": 20804552,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1632956,
        "r_offset": 20837320,
        "r_info": 989974,
        "symbol_index": 3867,
        "type": 22,
        "symbol": "_ZN20ACT_LabelCaptureTime4castEPN2ux6wgtsys6WidgetE",
        "symbol_value": 9600437
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x19867c",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0x198680",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1398688"
    }
  },
  {
    "address": "0x198684",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de688"
    }
  },
  {
    "address": "0x198688",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xd44]!",
    "memory_slot": "0x13df3cc",
    "slot_mapping": {
      "file_offset": 20804556,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1632964,
        "r_offset": 20837324,
        "r_info": 599574,
        "symbol_index": 2342,
        "type": 22,
        "symbol": "_ZN17ACT_FocusDistance4castEPN2ux6wgtsys6WidgetE",
        "symbol_value": 9651169
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x19868c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x1398694"
    }
  },
  {
    "address": "0x198690",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13de694"
    }
  },
  {
    "address": "0x198694",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xd3c]!",
    "memory_slot": "0x13df3d0",
    "slot_mapping": {
      "file_offset": 20804560,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1632972,
        "r_offset": 20837328,
        "r_info": 1027350,
        "symbol_index": 4013,
        "type": 22,
        "symbol": "_ZN16LG_master_camera58Layoutlayout_CNM_REC_LENSRING_FUNCTION_TYPEB_PARAMETERTEXTC1Ev",
        "symbol_value": 9097753
      }
    ],
    "indirect_branch_target": "0x18f378"
  }
]
```

#### `0x1992a8`

- .plt section offset: `0x9f30`
- raw bytes: `12 c6 8f e2 46 ca 8c e2 d8 f4 bc e5 12 c6 8f e2 46 ca 8c e2 d0 f4 bc e5 12 c6 8f e2 46 ca 8c e2`
- mapping: `{'file_offset': 1675944, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0x1992a8 12 c6 8f e2  add ip, pc, #0x1200000
0x1992ac 46 ca 8c e2  add ip, ip, #0x46000
0x1992b0 d8 f4 bc e5  ldr pc, [ip, #0x4d8]!
0x1992b4 12 c6 8f e2  add ip, pc, #0x1200000
0x1992b8 46 ca 8c e2  add ip, ip, #0x46000
0x1992bc d0 f4 bc e5  ldr pc, [ip, #0x4d0]!
0x1992c0 12 c6 8f e2  add ip, pc, #0x1200000
0x1992c4 46 ca 8c e2  add ip, ip, #0x46000
0x1992c8 c8 f4 bc e5  ldr pc, [ip, #0x4c8]!
0x1992cc 12 c6 8f e2  add ip, pc, #0x1200000
0x1992d0 46 ca 8c e2  add ip, ip, #0x46000
0x1992d4 c0 f4 bc e5  ldr pc, [ip, #0x4c0]!
0x1992d8 12 c6 8f e2  add ip, pc, #0x1200000
0x1992dc 46 ca 8c e2  add ip, ip, #0x46000
0x1992e0 b8 f4 bc e5  ldr pc, [ip, #0x4b8]!
0x1992e4 12 c6 8f e2  add ip, pc, #0x1200000
```

Thumb-state decode:
```text
0x1992a8 12 c6        stm r6!, {r1, r4}
0x1992aa 8f e2        b #0x1997cc
0x1992ac 46 ca        ldm r2, {r1, r2, r6}
0x1992ae 8c e2        b #0x1997ca
0x1992b0 d8 f4 bc e5  blx #0xffa71e2c
0x1992b4 12 c6        stm r6!, {r1, r4}
0x1992b6 8f e2        b #0x1997d8
0x1992b8 46 ca        ldm r2, {r1, r2, r6}
0x1992ba 8c e2        b #0x1997d6
0x1992bc d0 f4 bc e5  blx #0xffa69e38
0x1992c0 12 c6        stm r6!, {r1, r4}
0x1992c2 8f e2        b #0x1997e4
0x1992c4 46 ca        ldm r2, {r1, r2, r6}
0x1992c6 8c e2        b #0x1997e2
0x1992c8 c8 f4 bc e5  blx #0xffa61e44
0x1992cc 12 c6        stm r6!, {r1, r4}
```

ARM literal/register trace:
```json
[
  {
    "address": "0x1992a8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13992b0"
    }
  },
  {
    "address": "0x1992ac",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13df2b0"
    }
  },
  {
    "address": "0x1992b0",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x4d8]!",
    "memory_slot": "0x13df788",
    "slot_mapping": {
      "file_offset": 20805512,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1634876,
        "r_offset": 20838280,
        "r_info": 500502,
        "symbol_index": 1955,
        "type": 22,
        "symbol": "osal_snd_msg",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x1992b4",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13992bc"
    }
  },
  {
    "address": "0x1992b8",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13df2bc"
    }
  },
  {
    "address": "0x1992bc",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x4d0]!",
    "memory_slot": "0x13df78c",
    "slot_mapping": {
      "file_offset": 20805516,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1634884,
        "r_offset": 20838284,
        "r_info": 500758,
        "symbol_index": 1956,
        "type": 22,
        "symbol": "_ZN5MprIf20GetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x1992c0",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13992c8"
    }
  },
  {
    "address": "0x1992c4",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13df2c8"
    }
  },
  {
    "address": "0x1992c8",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x4c8]!",
    "memory_slot": "0x13df790",
    "slot_mapping": {
      "file_offset": 20805520,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1634892,
        "r_offset": 20838288,
        "r_info": 899862,
        "symbol_index": 3515,
        "type": 22,
        "symbol": "_ZN27CmnForUseMultipleViewStatus14getGainInMovieEv",
        "symbol_value": 8787629
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x1992cc",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13992d4"
    }
  },
  {
    "address": "0x1992d0",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13df2d4"
    }
  },
  {
    "address": "0x1992d4",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x4c0]!",
    "memory_slot": "0x13df794",
    "slot_mapping": {
      "file_offset": 20805524,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1634900,
        "r_offset": 20838292,
        "r_info": 501014,
        "symbol_index": 1957,
        "type": 22,
        "symbol": "_ZN5MprIf21ClearContentConditionEmN3MPR14EntryGroupTypeENS0_17EntryCategoryTypeE",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x1992d8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13992e0"
    }
  },
  {
    "address": "0x1992dc",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13df2e0"
    }
  },
  {
    "address": "0x1992e0",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x4b8]!",
    "memory_slot": "0x13df798",
    "slot_mapping": {
      "file_offset": 20805528,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1634908,
        "r_offset": 20838296,
        "r_info": 699414,
        "symbol_index": 2732,
        "type": 22,
        "symbol": "_ZN24WrapperFlashCompensation11getMaxValueEP15ViewBaseProduct",
        "symbol_value": 9367387
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x1992e4",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13992ec"
    }
  },
  {
    "address": "0x1992e8",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13df2ec"
    }
  },
  {
    "address": "0x1992ec",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x4b0]!",
    "memory_slot": "0x13df79c",
    "slot_mapping": {
      "file_offset": 20805532,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x18f378",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 1634916,
        "r_offset": 20838300,
        "r_info": 540182,
        "symbol_index": 2110,
        "type": 22,
        "symbol": "_ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_",
        "symbol_value": 8830149
      }
    ],
    "indirect_branch_target": "0x18f378"
  },
  {
    "address": "0x1992f0",
    "mnemonic": "add",
    "op_str": "ip, pc, #0x1200000",
    "computed_register": {
      "register": "ip",
      "value": "0x13992f8"
    }
  },
  {
    "address": "0x1992f4",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x46000",
    "computed_register": {
      "register": "ip",
      "value": "0x13df2f8"
    }
  }
]
```

### Relocation-linked PLT results

```json
[
  {
    "call_target": "0x1931ec",
    "slot": "0x13dd9bc",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1619620,
      "r_offset": 20830652,
      "r_info": 196374,
      "symbol_index": 767,
      "type": 22,
      "symbol": "_ZNK3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EE8GetValueEv",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1931ec",
    "slot": "0x13dd9c0",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1619628,
      "r_offset": 20830656,
      "r_info": 1042198,
      "symbol_index": 4071,
      "type": 22,
      "symbol": "_ZN21CmnViewModelIfWrapper19requestModelExecuteEPKcmP9ParamList",
      "symbol_value": 8790549
    }
  },
  {
    "call_target": "0x1931ec",
    "slot": "0x13dd9c4",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1619636,
      "r_offset": 20830660,
      "r_info": 196630,
      "symbol_index": 768,
      "type": 22,
      "symbol": "memset",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1931ec",
    "slot": "0x13dd9c8",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1619644,
      "r_offset": 20830664,
      "r_info": 196886,
      "symbol_index": 769,
      "type": 22,
      "symbol": "_ZNSs6insertEjPKcj",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1931ec",
    "slot": "0x13dd9cc",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1619652,
      "r_offset": 20830668,
      "r_info": 914454,
      "symbol_index": 3572,
      "type": 22,
      "symbol": "_ZN21ACT_PictureEffectPlay4castEPN2ux6wgtsys6WidgetE",
      "symbol_value": 9696457
    }
  },
  {
    "call_target": "0x19320c",
    "slot": "0x13dd9c4",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1619636,
      "r_offset": 20830660,
      "r_info": 196630,
      "symbol_index": 768,
      "type": 22,
      "symbol": "memset",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x19320c",
    "slot": "0x13dd9c8",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1619644,
      "r_offset": 20830664,
      "r_info": 196886,
      "symbol_index": 769,
      "type": 22,
      "symbol": "_ZNSs6insertEjPKcj",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x19320c",
    "slot": "0x13dd9cc",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1619652,
      "r_offset": 20830668,
      "r_info": 914454,
      "symbol_index": 3572,
      "type": 22,
      "symbol": "_ZN21ACT_PictureEffectPlay4castEPN2ux6wgtsys6WidgetE",
      "symbol_value": 9696457
    }
  },
  {
    "call_target": "0x19320c",
    "slot": "0x13dd9d0",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1619660,
      "r_offset": 20830672,
      "r_info": 197142,
      "symbol_index": 770,
      "type": 22,
      "symbol": "_ZN5MprIf13ChangePbSpeedEN3MPR9PlaySpeedE",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x19320c",
    "slot": "0x13dd9d4",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1619668,
      "r_offset": 20830676,
      "r_info": 807958,
      "symbol_index": 3156,
      "type": 22,
      "symbol": "_ZN5Event12setParamListEP9ParamList",
      "symbol_value": 11481119
    }
  },
  {
    "call_target": "0x19320c",
    "slot": "0x13dd9d8",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1619676,
      "r_offset": 20830680,
      "r_info": 197398,
      "symbol_index": 771,
      "type": 22,
      "symbol": "_ZN5MprIf22GetTotalPbTimeInFolderEmN3MPR14EntryConditionENS0_7EntryIdEm",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x194f94",
    "slot": "0x13de2dc",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1624292,
      "r_offset": 20832988,
      "r_info": 293398,
      "symbol_index": 1146,
      "type": 22,
      "symbol": "osal_snd_sync_direct",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x194f94",
    "slot": "0x13de2e0",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1624300,
      "r_offset": 20832992,
      "r_info": 641302,
      "symbol_index": 2505,
      "type": 22,
      "symbol": "_ZN16WrapperArtFilter12setArtFilterEP15ViewBaseProductNS_18WRAPPER_ART_FILTERE",
      "symbol_value": 8823325
    }
  },
  {
    "call_target": "0x194f94",
    "slot": "0x13de2e4",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1624308,
      "r_offset": 20832996,
      "r_info": 981782,
      "symbol_index": 3835,
      "type": 22,
      "symbol": "_ZN19CmnViewBigModelUtil25isRecModeDivideStillMovieEv",
      "symbol_value": 8573841
    }
  },
  {
    "call_target": "0x194f94",
    "slot": "0x13de2e8",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1624316,
      "r_offset": 20833000,
      "r_info": 976662,
      "symbol_index": 3815,
      "type": 22,
      "symbol": "_ZN18PAS_ThumbNailIndex4castEPN2ux6wgtsys6WidgetE",
      "symbol_value": 10229221
    }
  },
  {
    "call_target": "0x194f94",
    "slot": "0x13de2ec",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1624324,
      "r_offset": 20833004,
      "r_info": 293654,
      "symbol_index": 1147,
      "type": 22,
      "symbol": "_Z17envDebugPrintInitv",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x196090",
    "slot": "0x1396860",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1484452,
      "r_offset": 20539488,
      "r_info": 733186,
      "symbol_index": 2864,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter8getUint8EtRh",
      "symbol_value": 6572805
    }
  },
  {
    "call_target": "0x196090",
    "slot": "0x1396864",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1490332,
      "r_offset": 20539492,
      "r_info": 625666,
      "symbol_index": 2444,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter9getSint16EtRs",
      "symbol_value": 6572813
    }
  },
  {
    "call_target": "0x196090",
    "slot": "0x1396868",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1496212,
      "r_offset": 20539496,
      "r_info": 643074,
      "symbol_index": 2512,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter9getUint16EtRt",
      "symbol_value": 6572821
    }
  },
  {
    "call_target": "0x196090",
    "slot": "0x139686c",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1502092,
      "r_offset": 20539500,
      "r_info": 905986,
      "symbol_index": 3539,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter9getSint32EtRi",
      "symbol_value": 6572829
    }
  },
  {
    "call_target": "0x196090",
    "slot": "0x1396870",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1507972,
      "r_offset": 20539504,
      "r_info": 920578,
      "symbol_index": 3596,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter9getUint32EtRj",
      "symbol_value": 6572837
    }
  },
  {
    "call_target": "0x196090",
    "slot": "0x1396874",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1513852,
      "r_offset": 20539508,
      "r_info": 865282,
      "symbol_index": 3380,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter9getSint64EtRx",
      "symbol_value": 6572845
    }
  },
  {
    "call_target": "0x1966c0",
    "slot": "0x1396a50",
    "slot_word": "0x87f89d",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 784436,
      "r_offset": 20539984,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1966c0",
    "slot": "0x1396a54",
    "slot_word": "0x87f8a5",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 784444,
      "r_offset": 20539988,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1966c0",
    "slot": "0x1396a58",
    "slot_word": "0x87f8ad",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 784452,
      "r_offset": 20539992,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1966c0",
    "slot": "0x1396a5c",
    "slot_word": "0x87fd0d",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 784460,
      "r_offset": 20539996,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1966c0",
    "slot": "0x1396a60",
    "slot_word": "0x87fd25",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 784468,
      "r_offset": 20540000,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1966c0",
    "slot": "0x1396a64",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1478596,
      "r_offset": 20540004,
      "r_info": 638722,
      "symbol_index": 2495,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter8getSint8EtRa",
      "symbol_value": 6572797
    }
  },
  {
    "call_target": "0x19696c",
    "slot": "0x1396b20",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1519764,
      "r_offset": 20540192,
      "r_info": 879618,
      "symbol_index": 3436,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter9getUint64EtRy",
      "symbol_value": 6572853
    }
  },
  {
    "call_target": "0x19696c",
    "slot": "0x1396b24",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1525644,
      "r_offset": 20540196,
      "r_info": 702978,
      "symbol_index": 2746,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter9getReal32EtRf",
      "symbol_value": 6572861
    }
  },
  {
    "call_target": "0x19696c",
    "slot": "0x1396b28",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1531524,
      "r_offset": 20540200,
      "r_info": 657922,
      "symbol_index": 2570,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter9getReal64EtRd",
      "symbol_value": 6572869
    }
  },
  {
    "call_target": "0x19696c",
    "slot": "0x1396b2c",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1537404,
      "r_offset": 20540204,
      "r_info": 846338,
      "symbol_index": 3306,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter14getAsciiStringEtRPKc",
      "symbol_value": 6572877
    }
  },
  {
    "call_target": "0x19696c",
    "slot": "0x1396b30",
    "slot_word": "0x0",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 1543284,
      "r_offset": 20540208,
      "r_info": 606210,
      "symbol_index": 2368,
      "type": 2,
      "symbol": "_ZN2ux6wgtlay15LayoutConverter16getUnicodeStringEtRPKc",
      "symbol_value": 6572885
    }
  },
  {
    "call_target": "0x1973f8",
    "slot": "0x13dee14",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1630036,
      "r_offset": 20835860,
      "r_info": 404502,
      "symbol_index": 1580,
      "type": 22,
      "symbol": "osal_valloc_msg_wait",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1973f8",
    "slot": "0x13dee18",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1630044,
      "r_offset": 20835864,
      "r_info": 404758,
      "symbol_index": 1581,
      "type": 22,
      "symbol": "_ZN16DataflowInfraMsg8GetSrcIdEPj",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1973f8",
    "slot": "0x13dee1c",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1630052,
      "r_offset": 20835868,
      "r_info": 405014,
      "symbol_index": 1582,
      "type": 22,
      "symbol": "_ZN5MprIf35BeginConvertBurstShotGrpToConditionEmN3MPR14EntryConditionENS0_7EntryIdEmm",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1973f8",
    "slot": "0x13dee20",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1630060,
      "r_offset": 20835872,
      "r_info": 965910,
      "symbol_index": 3773,
      "type": 22,
      "symbol": "_ZN18ACT_IconMovieAudioD1Ev",
      "symbol_value": 9538801
    }
  },
  {
    "call_target": "0x1973f8",
    "slot": "0x13dee24",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1630068,
      "r_offset": 20835876,
      "r_info": 405270,
      "symbol_index": 1583,
      "type": 22,
      "symbol": "_ZN31C_DataflowInfra_Entry_BreakInfoD1Ev",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1973f8",
    "slot": "0x13dee28",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1630076,
      "r_offset": 20835880,
      "r_info": 1092118,
      "symbol_index": 4266,
      "type": 22,
      "symbol": "TsOtScriptList_init",
      "symbol_value": 6230103
    }
  },
  {
    "call_target": "0x198648",
    "slot": "0x13df3bc",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1632932,
      "r_offset": 20837308,
      "r_info": 460566,
      "symbol_index": 1799,
      "type": 22,
      "symbol": "osal_free_msg",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x198648",
    "slot": "0x13df3c0",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1632940,
      "r_offset": 20837312,
      "r_info": 460822,
      "symbol_index": 1800,
      "type": 22,
      "symbol": "_ZN3MWF8RsrcAcsr7ReleaseEv",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x198648",
    "slot": "0x13df3c4",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1632948,
      "r_offset": 20837316,
      "r_info": 506902,
      "symbol_index": 1980,
      "type": 22,
      "symbol": "_ZN14UpdaterWrapper10initializeEv",
      "symbol_value": 4654165
    }
  },
  {
    "call_target": "0x198648",
    "slot": "0x13df3c8",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1632956,
      "r_offset": 20837320,
      "r_info": 989974,
      "symbol_index": 3867,
      "type": 22,
      "symbol": "_ZN20ACT_LabelCaptureTime4castEPN2ux6wgtsys6WidgetE",
      "symbol_value": 9600437
    }
  },
  {
    "call_target": "0x198648",
    "slot": "0x13df3cc",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1632964,
      "r_offset": 20837324,
      "r_info": 599574,
      "symbol_index": 2342,
      "type": 22,
      "symbol": "_ZN17ACT_FocusDistance4castEPN2ux6wgtsys6WidgetE",
      "symbol_value": 9651169
    }
  },
  {
    "call_target": "0x198648",
    "slot": "0x13df3d0",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1632972,
      "r_offset": 20837328,
      "r_info": 1027350,
      "symbol_index": 4013,
      "type": 22,
      "symbol": "_ZN16LG_master_camera58Layoutlayout_CNM_REC_LENSRING_FUNCTION_TYPEB_PARAMETERTEXTC1Ev",
      "symbol_value": 9097753
    }
  },
  {
    "call_target": "0x1992a8",
    "slot": "0x13df788",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1634876,
      "r_offset": 20838280,
      "r_info": 500502,
      "symbol_index": 1955,
      "type": 22,
      "symbol": "osal_snd_msg",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1992a8",
    "slot": "0x13df78c",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1634884,
      "r_offset": 20838284,
      "r_info": 500758,
      "symbol_index": 1956,
      "type": 22,
      "symbol": "_ZN5MprIf20GetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1992a8",
    "slot": "0x13df790",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1634892,
      "r_offset": 20838288,
      "r_info": 899862,
      "symbol_index": 3515,
      "type": 22,
      "symbol": "_ZN27CmnForUseMultipleViewStatus14getGainInMovieEv",
      "symbol_value": 8787629
    }
  },
  {
    "call_target": "0x1992a8",
    "slot": "0x13df794",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1634900,
      "r_offset": 20838292,
      "r_info": 501014,
      "symbol_index": 1957,
      "type": 22,
      "symbol": "_ZN5MprIf21ClearContentConditionEmN3MPR14EntryGroupTypeENS0_17EntryCategoryTypeE",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0x1992a8",
    "slot": "0x13df798",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1634908,
      "r_offset": 20838296,
      "r_info": 699414,
      "symbol_index": 2732,
      "type": 22,
      "symbol": "_ZN24WrapperFlashCompensation11getMaxValueEP15ViewBaseProduct",
      "symbol_value": 9367387
    }
  },
  {
    "call_target": "0x1992a8",
    "slot": "0x13df79c",
    "slot_word": "0x18f378",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 1634916,
      "r_offset": 20838300,
      "r_info": 540182,
      "symbol_index": 2110,
      "type": 22,
      "symbol": "_ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_",
      "symbol_value": 8830149
    }
  }
]
```

### Dynamic tag and section metadata

```json
{
  "sections": [
    {
      "index": 2,
      "name": ".dynsym",
      "type": 11,
      "addr": 19940,
      "offset": 19940,
      "size": 69488,
      "link": 3,
      "info": 3,
      "align": 4,
      "entsize": 16
    },
    {
      "index": 3,
      "name": ".dynstr",
      "type": 3,
      "addr": 89428,
      "offset": 89428,
      "size": 186618,
      "link": 0,
      "info": 0,
      "align": 1,
      "entsize": 0
    },
    {
      "index": 6,
      "name": ".rel.dyn",
      "type": 9,
      "addr": 284796,
      "offset": 284796,
      "size": 1324952,
      "link": 2,
      "info": 0,
      "align": 4,
      "entsize": 8
    },
    {
      "index": 7,
      "name": ".rel.plt",
      "type": 9,
      "addr": 1609748,
      "offset": 1609748,
      "size": 25432,
      "link": 2,
      "info": 9,
      "align": 4,
      "entsize": 8
    },
    {
      "index": 9,
      "name": ".plt",
      "type": 1,
      "addr": 1635192,
      "offset": 1635192,
      "size": 41236,
      "link": 0,
      "info": 0,
      "align": 4,
      "entsize": 4
    },
    {
      "index": 10,
      "name": ".text",
      "type": 1,
      "addr": 1676432,
      "offset": 1676432,
      "size": 13651056,
      "link": 0,
      "info": 0,
      "align": 16,
      "entsize": 0
    },
    {
      "index": 19,
      "name": ".dynamic",
      "type": 6,
      "addr": 20825328,
      "offset": 20792560,
      "size": 376,
      "link": 3,
      "info": 0,
      "align": 4,
      "entsize": 8
    },
    {
      "index": 20,
      "name": ".got",
      "type": 1,
      "addr": 20825704,
      "offset": 20792936,
      "size": 52672,
      "link": 0,
      "info": 0,
      "align": 4,
      "entsize": 4
    }
  ],
  "dynamic_tags": [
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d7a2"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d7b2"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d7c0"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d7ca"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d7d4"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d7e4"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d7f6"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d804"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d810"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d81d"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d82f"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d840"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d850"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d86a"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d87b"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d892"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d89f"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2d8ad"
    },
    {
      "tag": "DT_SONAME",
      "tag_value": 14,
      "value": "0x2d8de"
    },
    {
      "tag": "DT_INIT",
      "tag_value": 12,
      "value": "0x18f36d"
    },
    {
      "tag": "DT_FINI",
      "tag_value": 13,
      "value": "0xe9e101"
    },
    {
      "tag": "DT_INIT_ARRAY",
      "tag_value": 25,
      "value": "0x1333000"
    },
    {
      "tag": "DT_INIT_ARRAYSZ",
      "tag_value": 27,
      "value": "0x12e8"
    },
    {
      "tag": "DT_FINI_ARRAY",
      "tag_value": 26,
      "value": "0x13342e8"
    },
    {
      "tag": "DT_FINI_ARRAYSZ",
      "tag_value": 28,
      "value": "0x8"
    },
    {
      "tag": "DT_GNU_HASH",
      "tag_value": 1879047925,
      "value": "0xd4"
    },
    {
      "tag": "DT_STRTAB",
      "tag_value": 5,
      "value": "0x15d54"
    },
    {
      "tag": "DT_SYMTAB",
      "tag_value": 6,
      "value": "0x4de4"
    },
    {
      "tag": "DT_STRSZ",
      "tag_value": 10,
      "value": "0x2d8fa"
    },
    {
      "tag": "DT_SYMENT",
      "tag_value": 11,
      "value": "0x10"
    },
    {
      "tag": "DT_PLTGOT",
      "tag_value": 3,
      "value": "0x13dc668"
    },
    {
      "tag": "DT_PLTRELSZ",
      "tag_value": 2,
      "value": "0x6358"
    },
    {
      "tag": "DT_PLTREL",
      "tag_value": 20,
      "value": "0x11"
    },
    {
      "tag": "DT_JMPREL",
      "tag_value": 23,
      "value": "0x189014"
    },
    {
      "tag": "DT_REL",
      "tag_value": 17,
      "value": "0x4587c"
    },
    {
      "tag": "DT_RELSZ",
      "tag_value": 18,
      "value": "0x143798"
    },
    {
      "tag": "DT_RELENT",
      "tag_value": 19,
      "value": "0x8"
    },
    {
      "tag": "DT_TEXTREL",
      "tag_value": 22,
      "value": "0x0"
    },
    {
      "tag": "DT_VERNEED",
      "tag_value": 1879048190,
      "value": "0x4583c"
    },
    {
      "tag": "DT_VERNEEDNUM",
      "tag_value": 1879048191,
      "value": "0x2"
    },
    {
      "tag": "DT_VERSYM",
      "tag_value": 1879048176,
      "value": "0x4364e"
    },
    {
      "tag": "0x6ffffffa",
      "tag_value": 1879048186,
      "value": "0x1f060"
    },
    {
      "tag": "DT_NULL",
      "tag_value": 0,
      "value": "0x0"
    }
  ],
  "stride_candidates_that_fit_all_targets": []
}
```

### Interesting dynamic symbols (name hints only)

```json
[
  {
    "name": "_ZN5AVBIZ8UNIVERSE16UCallbackHandler19DoPreHandleCallbackEPN3MWF6ObjMsgEj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootPlaybackSlideShow",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN11ObjAvbbcCmn18InitEnv4PcModelingEj",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS20DefaultSeqController14WriteOutputMsgEjPN3MWF6ObjMsgES3_",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIjLNS_5Param4TypeE38EEC1ERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootCameraDataDisplay",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE13UActiveObject25SendMsgToAppFromAppThreadEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootStillAFIlluminator",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13ObjActiveBase17BaseCmdProcessingEPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIhLNS_5Param4TypeE4EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootZoomSpeed",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN12SequenceBase12SetParameterEPN3MWF6ObjMsgES2_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE2Uc20SetBackendControllerEPNS0_18UBackendControllerE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN19DataflowInfraSender9SendASyncEjP16DataflowInfraMsg",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf20StartDriveEventCheckEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF11ObjMsgQueue7EnqueueEPKNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE7BizUtil10GetPointerEPN3MWF6ObjMsgEjPj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN7MprCtrl15GetModelVersionEPtS0_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE16UCallbackHandler14HandleCallbackEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5StmCh8rawparseEPN3STM20PARAM_COMP_RAW_PARSEEPNS1_19PARAM_REQ_RAW_PARSEE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN18ObjActiveBaseAvbbc31IssueCommandASyncFromThisObjectEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW9MsgSender7SendCmdEPN3MWF6ObjMsgES3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF9ParamDumpD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIhLNS_5Param4TypeE4EE8SetValueEh",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootAfTrackingDuration",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE19UInfraNotifyHandlerD2Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5StmCh4peekEPN3STM15PARAM_COMP_PEEKEPNS1_14PARAM_REQ_PEEKE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf18GetConsistencyInfoEmN3MPR14EntryConditionENS0_7EntryIdENS0_20ConsistencyCheckModeEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf12SetRecAspectEPNS_12VAspectParamEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF9ParamDump20SetParamIDConvFilterEPFPKcjjjE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN11ObjAvbbcCmn14OsalSndSyncMsgEjPKhj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootOutput4kMode",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIsLNS_5Param4TypeE42EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN14GlobalAccessor14SetEventSenderEPN3MWF11EventSenderE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIbLNS_5Param4TypeE39EE7GetSizeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIjLNS_5Param4TypeE38EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootCalibration",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf7UnmountEmbbPN3MPR19ModelConfigFileDataEb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIcLNS_5Param4TypeE2EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5State5EntryEPNS_3FsmEPNS_5EventE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ObjMsgList8Iterator5valueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ObjMsgList6GetMsgEi",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf16SetRecDefinitionEPNS_16VResolutionParamEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIbLNS_5Param4TypeE39EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf11EncodeStillEPNS_16EncodeStillParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF17ParamStd_TemplateIaLNS_5Param4TypeE3EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootFocusMagnifier",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ParamD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN11ObjAvbbcCmn16OsalSndMsgGlobalEjPKhj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIjLNS_5Param4TypeE8EEC1ERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN12SequenceBase15ReceiveResponseEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN11NetContUtil7NetDbIf16createRootHandleEN3MWF17ParamStd_TemplateIjLNS1_5Param4TypeE8EEES5_bb",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIaLNS_5Param4TypeE36EEC1EPKai",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootZoom",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13EventReceiverC1ENS0_8RecvModeE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE16UCallbackHandler17PreHandleCallbackEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ObjMsgList8IteratoraSERKS1_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootCustomPeakingColor",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN11NetContUtil7NetDbIf18createContentsListEN3MWF17ParamStd_TemplateIjLNS1_5Param4TypeE8EEEb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN14GlobalAccessor20GetEventSenderForAppEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootViewOnTv",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZNSt15basic_stringbufIcSt11char_traitsIcESaIcEEC1ESt13_Ios_Openmode",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW11RsrcWrapper13AcquireSingleEN7DefRsrc8AcsrId_tEN3MWF8RsrcAcsr8AcqAct_tEjRNS3_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootStlImageQuality",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5SdfCh12resizeRotateEPN3SDF18SDF_BASE_CMP_PARAMEPNS1_18SDF_BASE_ACK_PARAMEPNS1_27RESIZE_ROTATE_COMMAND_PARAME",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4USeq14TranslateEventEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ObjIf17IssueCommandAsyncEPvPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIhLNS_5Param4TypeE4EEC1Eh",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIjLNS_5Param4TypeE8EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootSetupLanguage",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIcLNS_5Param4TypeE35EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "mcmn_param_sync",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4USeq15SequenceStartedEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootMemoryCardFolderName",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootZoomFuncOnLensRing",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIcLNS_5Param4TypeE35EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "pthread_attr_getschedparam",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN11NetContUtil7NetDbIf21deleteContentFromListEPN3MWF6ObjMsgEjjb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13ObjActiveBase18RegistEventHandlerEPNS_13EventReceiverE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIhLNS_5Param4TypeE37EE7GetSizeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIjLNS_5Param4TypeE38EE8SetValueEPKji",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13ObjActiveBase19onResumingWithParamEPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootNoOsdOutputThroughHdmi",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraPin14RequestConnectEPK24_MSG_PIN_REQUEST_CONNECTj",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4USeq17OnSequenceStartedEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraPin7ConnectEPK16_MSG_PIN_CONNECT",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootWlanTest",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIcLNS_5Param4TypeE35EE7GetSizeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootMemoryRecall",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootCertificationLogo",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ParamBoardD2Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraPin4SendEmtm",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootStillLongExposureNR",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIPvLNS_5Param4TypeE9EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIbLNS_5Param4TypeE1EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIsLNS_5Param4TypeE5EEC1Es",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIsLNS_5Param4TypeE5EE8SetValueEs",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraMsg10GetMsgTypeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjMsgaSERKS0_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootMemoryCardRecordingMode",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf20BeginContentGroupingEPNS_25BeginContentGroupingParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN24CmnViewSettingPropertiesC1EPK16_settingPropertyi",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN18ObjActiveBaseAvbbc15eventProcessingEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraMsgC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS15DataflowInfraCh15infraConnectPinEPN3MWF6ObjMsgEPN13DataflowInfra18INFRA_GET_PIN_COMPEj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE7UObjPinC1ERNS0_2UcEN9DefObjPin7PinTypeEiNS4_6PinDirEPN3MWF11EventSenderE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ObjIf10ConnectPinEPvPNS_6ObjMsgES1_PNS_15ObjStatusViewerE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ObjMsgList9push_headEPKNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF17ParamStd_TemplateIjLNS_5Param4TypeE8EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootFocusMode",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE19UInfraNotifyHandlerC2ERNS0_2UcE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS16SequenceBase_Fsm16BeginExecCommandEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN13EventSwitcher14DeleteInstanceEPv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN23AbstractSequenceFactory14CreateSequenceEjjPN3MWF6ObjMsgES2_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN14ScalarDaemonIf16setPostEventFuncEPFvP5EventE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraPin17RequestDisconnectEPK27_MSG_PIN_REQUEST_DISCONNECTj",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootCustomExpCompSet",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN14GlobalAccessor14GetEventSenderEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootDialLock",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN15ViewPanoramaStl14GuardIsDmfModeEv",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIaLNS_5Param4TypeE3EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootStillHighISONR",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF11ObjMsgQueueD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootAudioMode",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS16SequenceBase_Fsm19BeginExecCommandFsmEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjPinC1EN9DefObjPin7PinTypeEiNS1_6PinDirEPNS_11EventSenderE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateItLNS_5Param4TypeE6EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN18CmnViewSettingNodeD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootPlaybackProtect",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootCustomLiveViewDisplay",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraMsg12SetGlobalMsgEPvt",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootFocusMagnificationTime",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootWheelLock",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF7ObjBase14SetEventSenderEPNS_11EventSenderE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootSetupAudioSignals",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootSceneSelection",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootAccessPoint",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "osal_reg_sync_msg_queue_cb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIsLNS_5Param4TypeE5EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootLockOnAF",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodesRootDefault",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW11MsgReceiver6RcvMsgEPjPPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootClockDateTimeSetup",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootStillSteadyShot",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateItLNS_5Param4TypeE43EEC1Ei",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS15DataflowInfraCh16infraConnectPin2EPN3MWF6ObjMsgES3_j",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE13UActiveObject21onSuspendingWithParamEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootSelfPortraitShooting",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootFocusSet",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjMsg19SetCommonRelayParamEjPKNS_5ParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN4GCM_19GOConnectionManagerC1EtPN3MWF11EventSenderEPNS_19stEvtObjMessageInfoEt",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "osal_reg_msg_queue_cb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootInitialize",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootCustomCtrlDialSetup",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootMovieRecordingSetting",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ObjIf14SetEventSenderEPvPNS_11EventSenderE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf19StopDriveEventCheckEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13ObjActiveBase11IsTerminateEPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5StmCh8destructEPN3STM19PARAM_COMP_DESTRUCTEPNS1_18PARAM_REQ_DESTRUCTE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIbLNS_5Param4TypeE39EE8SetValueEPKbi",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootSuperiorAutoSettings",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateItLNS_5Param4TypeE6EEC1Et",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZTIN3MWF13EventReceiverE",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW7MsgUtil9GetRetMsgEPv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootDispButton",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootMovieAudioRecordingLevel",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootTouchShutter",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZTIN17OBJAVBBCBASECLASS20DefaultSeqControllerE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF14EventIdFactory9ReleaseIdEj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ObjIf6GetPinEPvPNS_6ObjMsgEPNS_5ErrCdE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF12EventWrapperD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN11ObjAvbbcCmn10OsalSndMsgEjPKhj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootSettingSetupNtscPalSEL",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf15ParseStillImageEPNS_22ParseStillImageInParamEPNS_23ParseStillImageOutParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ObjIf12CreateObjectEPKcPNS_6ObjMsgEPNS_5ErrCdE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS20DefaultSeqController10CanExecuteEjPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN19DataflowInfraSenderD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootDisplayMACAddress",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateItLNS_5Param4TypeE43EEC1EPKti",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE14UAppCmdHandler17HandleAppASyncCmdEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootSetupVolumeSettings",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateItLNS_5Param4TypeE6EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIbLNS_5Param4TypeE1EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4USeq10PreProcMsgEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootMFAssist",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE13UActiveObject17IssueCommandAsyncEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootCustomReleaseWOLens",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootPortraitIFraming",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateItLNS_5Param4TypeE43EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS15DataflowInfraCh15infraConnectPinEPN3MWF6ObjMsgES3_j",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootSetupModeDialGuide",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf15SetMovieRecModeEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootObjectTracking",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF9ParamDump13SetFilterModeENS0_6FilterE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf15FlushWriteStillEPNS_20FlushWriteStillParamEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE13UActiveObject15eventProcessingEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootMemoryCardRecoverImageDB",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootSetupAFMicroAdjustment",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf15SetRecAudioTypeEPNS_14AudioTypeParamEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE14UPinCmdHandler12HandlePinCmdEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EEC1ERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootIntelligentAF",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootCustomExposureStep",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS20DefaultSeqController18AddWorkingSequenceEP9ISequence",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW7MsgUtil9GetCmdMsgEPv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraMsgD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf14PlayStillImageEmPNS_21PlayStillImageInParamEPNS_22PlayStillImageOutParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN7MprCtrl8IsDvModeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS8DetectCh21beautyEffectDetectionEPN3FDT31ApiStartArtfilterDetectionParamEPNS1_18ArtfilterCompParamE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraPinC1EPN19DefDataflowInfraPin12PIN_PROPERTYEP19DataflowInfraSender",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE18UBackendController8ScheduleEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5SdfCh9copyImageEPN3SDF18SDF_BASE_CMP_PARAMEPNS1_18SDF_BASE_ACK_PARAMEPNS1_24COPY_IMAGE_COMMAND_PARAME",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootStillMemory",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_Z21convertViewEventToABTjRj",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF17ParamStd_TemplateIbLNS_5Param4TypeE1EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjMsgD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF12EventWrapper16RegisterCallBackEjPFvPviS1_jES1_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE7BizUtil9GetObjMsgEPN3MWF6ObjMsgEjPj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIhLNS_5Param4TypeE4EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13ObjActiveBase10PostAppMsgEPKNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE2Uc21SetInfraNotifyHandlerEPNS0_19UInfraNotifyHandlerE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootApplicationList",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIjLNS_5Param4TypeE8EE8SetValueEj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIPvLNS_5Param4TypeE9EEC1ES1_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF12EventWrapperC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF11EventSender16SetEventReceiverEPKNS_13EventReceiverE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIjLNS_5Param4TypeE8EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootSetupPowerSave",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootDropSensor",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIbLNS_5Param4TypeE39EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRoot24pMode",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW11MsgReceiver7PostMsgEPv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "mcmn_param_getul",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootAfAreaContrastdetectAF",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN14GlobalAccessor12SendAppEventEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf18NotifyPullOutMediaEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootFlashComp",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN4GCM_19GOConnectionManager15eventProcessingEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf17ClearMovieRecModeEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootPlaybackImageIndex",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateItLNS_5Param4TypeE6EE8SetValueEt",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE14UPinCmdHandler16HandlePinOpenCmdEPN3MWF6ObjMsgEjjj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE13UActiveObject16IssueCommandSyncEPN3MWF6ObjMsgES4_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "cmnViewSettingNodeRootSetupDemoMode",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "mcmn_param_savemulti",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIcLNS_5Param4TypeE2EEC1Ec",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN12SequenceBase16BeginExecCommandEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  }
]
```

## A7S

- Library SHA-256: `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`
- Library size: `16,184,848`
- `.plt`: `{'index': 9, 'name_off': 78, 'type': 1, 'flags': 6, 'addr': 911216, 'offset': 911216, 'size': 30844, 'link': 0, 'info': 0, 'align': 4, 'entsize': 4, 'name': '.plt'}`
- `.rel.plt` entries: `2437`
- Relocation type counts: `{'22': 2437}`

### Called PLT entries

#### `0xe1770`

- .plt section offset: `0x3000`
- raw bytes: `0e c6 8f e2 1a ca 8c e2 c4 f8 bc e5 0e c6 8f e2 1a ca 8c e2 bc f8 bc e5 78 47 c0 46 0e c6 8f e2`
- mapping: `{'file_offset': 923504, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0xe1770 0e c6 8f e2  add ip, pc, #0xe00000
0xe1774 1a ca 8c e2  add ip, ip, #0x1a000
0xe1778 c4 f8 bc e5  ldr pc, [ip, #0x8c4]!
0xe177c 0e c6 8f e2  add ip, pc, #0xe00000
0xe1780 1a ca 8c e2  add ip, ip, #0x1a000
0xe1784 bc f8 bc e5  ldr pc, [ip, #0x8bc]!
0xe1788 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0xe178c 0e c6 8f e2  add ip, pc, #0xe00000
0xe1790 1a ca 8c e2  add ip, ip, #0x1a000
0xe1794 b0 f8 bc e5  ldr pc, [ip, #0x8b0]!
0xe1798 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0xe179c 0e c6 8f e2  add ip, pc, #0xe00000
0xe17a0 1a ca 8c e2  add ip, ip, #0x1a000
0xe17a4 a4 f8 bc e5  ldr pc, [ip, #0x8a4]!
0xe17a8 0e c6 8f e2  add ip, pc, #0xe00000
0xe17ac 1a ca 8c e2  add ip, ip, #0x1a000
```

Thumb-state decode:
```text
0xe1770 0e c6        stm r6!, {r1, r2, r3}
0xe1772 8f e2        b #0xe1c94
0xe1774 1a ca        ldm r2!, {r1, r3, r4}
0xe1776 8c e2        b #0xe1c92
0xe1778 c4 f8 bc e5  str.w lr, [r4, #0x5bc]
0xe177c 0e c6        stm r6!, {r1, r2, r3}
0xe177e 8f e2        b #0xe1ca0
0xe1780 1a ca        ldm r2!, {r1, r3, r4}
0xe1782 8c e2        b #0xe1c9e
0xe1784 bc f8 bc e5  ldrh.w lr, [ip, #0x5bc]
0xe1788 78 47        bx pc
0xe178a c0 46        mov r8, r8
0xe178c 0e c6        stm r6!, {r1, r2, r3}
0xe178e 8f e2        b #0xe1cb0
0xe1790 1a ca        ldm r2!, {r1, r3, r4}
0xe1792 8c e2        b #0xe1cae
```

ARM literal/register trace:
```json
[
  {
    "address": "0xe1770",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee1778"
    }
  },
  {
    "address": "0xe1774",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x1a000",
    "computed_register": {
      "register": "ip",
      "value": "0xefb778"
    }
  },
  {
    "address": "0xe1778",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x8c4]!",
    "memory_slot": "0xefc03c",
    "slot_mapping": {
      "file_offset": 15679548,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 899452,
        "r_offset": 15712316,
        "r_info": 179222,
        "symbol_index": 700,
        "type": 22,
        "symbol": "_ZNK3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EE8GetValueEv",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0xde770"
  },
  {
    "address": "0xe177c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee1784"
    }
  },
  {
    "address": "0xe1780",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x1a000",
    "computed_register": {
      "register": "ip",
      "value": "0xefb784"
    }
  },
  {
    "address": "0xe1784",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x8bc]!",
    "memory_slot": "0xefc040",
    "slot_mapping": {
      "file_offset": 15679552,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 899460,
        "r_offset": 15712320,
        "r_info": 545558,
        "symbol_index": 2131,
        "type": 22,
        "symbol": "_ZN16GEN_FlexItemMove11isAnimationEv",
        "symbol_value": 3739615
      }
    ],
    "indirect_branch_target": "0xde770"
  },
  {
    "address": "0xe1788",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0xe178c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee1794"
    }
  },
  {
    "address": "0xe1790",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x1a000",
    "computed_register": {
      "register": "ip",
      "value": "0xefb794"
    }
  },
  {
    "address": "0xe1794",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x8b0]!",
    "memory_slot": "0xefc044",
    "slot_mapping": {
      "file_offset": 15679556,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 899468,
        "r_offset": 15712324,
        "r_info": 179478,
        "symbol_index": 701,
        "type": 22,
        "symbol": "memset",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0xde770"
  },
  {
    "address": "0xe1798",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0xe179c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee17a4"
    }
  },
  {
    "address": "0xe17a0",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x1a000",
    "computed_register": {
      "register": "ip",
      "value": "0xefb7a4"
    }
  },
  {
    "address": "0xe17a4",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x8a4]!",
    "memory_slot": "0xefc048",
    "slot_mapping": {
      "file_offset": 15679560,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 899476,
        "r_offset": 15712328,
        "r_info": 179734,
        "symbol_index": 702,
        "type": 22,
        "symbol": "_ZNSs6insertEjPKcj",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0xde770"
  },
  {
    "address": "0xe17a8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee17b0"
    }
  },
  {
    "address": "0xe17ac",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x1a000",
    "computed_register": {
      "register": "ip",
      "value": "0xefb7b0"
    }
  },
  {
    "address": "0xe17b0",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x89c]!",
    "memory_slot": "0xefc04c",
    "slot_mapping": {
      "file_offset": 15679564,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 899484,
        "r_offset": 15712332,
        "r_info": 179990,
        "symbol_index": 703,
        "type": 22,
        "symbol": "_ZN5MprIf13ChangePbSpeedEN3MPR9PlaySpeedE",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0xde770"
  },
  {
    "address": "0xe17b4",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee17bc"
    }
  },
  {
    "address": "0xe17b8",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x1a000",
    "computed_register": {
      "register": "ip",
      "value": "0xefb7bc"
    }
  },
  {
    "address": "0xe17bc",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x894]!",
    "memory_slot": "0xefc050",
    "slot_mapping": {
      "file_offset": 15679568,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 899492,
        "r_offset": 15712336,
        "r_info": 651798,
        "symbol_index": 2546,
        "type": 22,
        "symbol": "_ZN5Event12setParamListEP9ParamList",
        "symbol_value": 7522619
      }
    ],
    "indirect_branch_target": "0xde770"
  }
]
```

#### `0xe3a48`

- .plt section offset: `0x52d8`
- raw bytes: `0e c6 8f e2 19 ca 8c e2 00 f1 bc e5 0e c6 8f e2 19 ca 8c e2 f8 f0 bc e5 0e c6 8f e2 19 ca 8c e2`
- mapping: `{'file_offset': 932424, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0xe3a48 0e c6 8f e2  add ip, pc, #0xe00000
0xe3a4c 19 ca 8c e2  add ip, ip, #0x19000
0xe3a50 00 f1 bc e5  ldr pc, [ip, #0x100]!
0xe3a54 0e c6 8f e2  add ip, pc, #0xe00000
0xe3a58 19 ca 8c e2  add ip, ip, #0x19000
0xe3a5c f8 f0 bc e5  ldr pc, [ip, #0xf8]!
0xe3a60 0e c6 8f e2  add ip, pc, #0xe00000
0xe3a64 19 ca 8c e2  add ip, ip, #0x19000
0xe3a68 f0 f0 bc e5  ldr pc, [ip, #0xf0]!
0xe3a6c 0e c6 8f e2  add ip, pc, #0xe00000
0xe3a70 19 ca 8c e2  add ip, ip, #0x19000
0xe3a74 e8 f0 bc e5  ldr pc, [ip, #0xe8]!
0xe3a78 0e c6 8f e2  add ip, pc, #0xe00000
0xe3a7c 19 ca 8c e2  add ip, ip, #0x19000
0xe3a80 e0 f0 bc e5  ldr pc, [ip, #0xe0]!
0xe3a84 0e c6 8f e2  add ip, pc, #0xe00000
```

Thumb-state decode:
```text
0xe3a48 0e c6        stm r6!, {r1, r2, r3}
0xe3a4a 8f e2        b #0xe3f6c
0xe3a4c 19 ca        ldm r2!, {r0, r3, r4}
0xe3a4e 8c e2        b #0xe3f6a
0xe3a50 00 f1 bc e5  blx #0x5e45cc
0xe3a54 0e c6        stm r6!, {r1, r2, r3}
0xe3a56 8f e2        b #0xe3f78
0xe3a58 19 ca        ldm r2!, {r0, r3, r4}
0xe3a5a 8c e2        b #0xe3f76
0xe3a5c f8 f0 bc e5  blx #0x5dc5d8
0xe3a60 0e c6        stm r6!, {r1, r2, r3}
0xe3a62 8f e2        b #0xe3f84
0xe3a64 19 ca        ldm r2!, {r0, r3, r4}
0xe3a66 8c e2        b #0xe3f82
0xe3a68 f0 f0 bc e5  blx #0x5d45e4
0xe3a6c 0e c6        stm r6!, {r1, r2, r3}
```

ARM literal/register trace:
```json
[
  {
    "address": "0xe3a48",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3a50"
    }
  },
  {
    "address": "0xe3a4c",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x19000",
    "computed_register": {
      "register": "ip",
      "value": "0xefca50"
    }
  },
  {
    "address": "0xe3a50",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0x100]!",
    "memory_slot": "0xefcb50",
    "slot_mapping": {
      "file_offset": 15682384,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 905124,
        "r_offset": 15715152,
        "r_info": 317974,
        "symbol_index": 1242,
        "type": 22,
        "symbol": "vsnprintf",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0xde770"
  },
  {
    "address": "0xe3a54",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3a5c"
    }
  },
  {
    "address": "0xe3a58",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x19000",
    "computed_register": {
      "register": "ip",
      "value": "0xefca5c"
    }
  },
  {
    "address": "0xe3a5c",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xf8]!",
    "memory_slot": "0xefcb54",
    "slot_mapping": {
      "file_offset": 15682388,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 905132,
        "r_offset": 15715156,
        "r_info": 318230,
        "symbol_index": 1243,
        "type": 22,
        "symbol": "_ZN14GlobalAccessor13RegistSwBlockEjPv",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0xde770"
  },
  {
    "address": "0xe3a60",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3a68"
    }
  },
  {
    "address": "0xe3a64",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x19000",
    "computed_register": {
      "register": "ip",
      "value": "0xefca68"
    }
  },
  {
    "address": "0xe3a68",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xf0]!",
    "memory_slot": "0xefcb58",
    "slot_mapping": {
      "file_offset": 15682392,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 905140,
        "r_offset": 15715160,
        "r_info": 318486,
        "symbol_index": 1244,
        "type": 22,
        "symbol": "_ZN35C_DataflowInfra_Entry_ImageSizeInfo19SetData_DataContentEh",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0xde770"
  },
  {
    "address": "0xe3a6c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3a74"
    }
  },
  {
    "address": "0xe3a70",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x19000",
    "computed_register": {
      "register": "ip",
      "value": "0xefca74"
    }
  },
  {
    "address": "0xe3a74",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xe8]!",
    "memory_slot": "0xefcb5c",
    "slot_mapping": {
      "file_offset": 15682396,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 905148,
        "r_offset": 15715164,
        "r_info": 318742,
        "symbol_index": 1245,
        "type": 22,
        "symbol": "_ZN5MprIf21GetDcfContentPropertyEmN3MPR14EntryConditionENS0_7EntryIdENS0_13StillFileTypeEPNS0_10BufferAreaEm",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0xde770"
  },
  {
    "address": "0xe3a78",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3a80"
    }
  },
  {
    "address": "0xe3a7c",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x19000",
    "computed_register": {
      "register": "ip",
      "value": "0xefca80"
    }
  },
  {
    "address": "0xe3a80",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xe0]!",
    "memory_slot": "0xefcb60",
    "slot_mapping": {
      "file_offset": 15682400,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 905156,
        "r_offset": 15715168,
        "r_info": 318998,
        "symbol_index": 1246,
        "type": 22,
        "symbol": "_ZN17OBJAVBBCBASECLASS11BizRsrcAcsrC1EN7DefRsrc8AcsrId_tEPvPFvS3_N3MWF6ObjMsgEEPFvS3_S5_S2_Ej",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0xde770"
  },
  {
    "address": "0xe3a84",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3a8c"
    }
  },
  {
    "address": "0xe3a88",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x19000",
    "computed_register": {
      "register": "ip",
      "value": "0xefca8c"
    }
  },
  {
    "address": "0xe3a8c",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xd8]!",
    "memory_slot": "0xefcb64",
    "slot_mapping": {
      "file_offset": 15682404,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xde770",
    "slot_relocations": [
      {
        "section": ".rel.plt",
        "section_index": 7,
        "entry_offset": 905164,
        "r_offset": 15715172,
        "r_info": 319254,
        "symbol_index": 1247,
        "type": 22,
        "symbol": "_ZN5MprIf12SetStillSizeEmPmm",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0xde770"
  },
  {
    "address": "0xe3a90",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3a98"
    }
  },
  {
    "address": "0xe3a94",
    "mnemonic": "add",
    "op_str": "ip, ip, #0x19000",
    "computed_register": {
      "register": "ip",
      "value": "0xefca98"
    }
  }
]
```

#### `0xe3ec8`

- .plt section offset: `0x5758`
- raw bytes: `0e c6 8f e2 18 ca 8c e2 ec fd bc e5 78 47 c0 46 0e c6 8f e2 18 ca 8c e2 e0 fd bc e5 0e c6 8f e2`
- mapping: `{'file_offset': 933576, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0xe3ec8 0e c6 8f e2  add ip, pc, #0xe00000
0xe3ecc 18 ca 8c e2  add ip, ip, #24, #20
0xe3ed0 ec fd bc e5  ldr pc, [ip, #0xdec]!
0xe3ed4 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0xe3ed8 0e c6 8f e2  add ip, pc, #0xe00000
0xe3edc 18 ca 8c e2  add ip, ip, #24, #20
0xe3ee0 e0 fd bc e5  ldr pc, [ip, #0xde0]!
0xe3ee4 0e c6 8f e2  add ip, pc, #0xe00000
0xe3ee8 18 ca 8c e2  add ip, ip, #24, #20
0xe3eec d8 fd bc e5  ldr pc, [ip, #0xdd8]!
0xe3ef0 0e c6 8f e2  add ip, pc, #0xe00000
0xe3ef4 18 ca 8c e2  add ip, ip, #24, #20
0xe3ef8 d0 fd bc e5  ldr pc, [ip, #0xdd0]!
0xe3efc 0e c6 8f e2  add ip, pc, #0xe00000
0xe3f00 18 ca 8c e2  add ip, ip, #24, #20
0xe3f04 c8 fd bc e5  ldr pc, [ip, #0xdc8]!
```

Thumb-state decode:
```text
0xe3ec8 0e c6        stm r6!, {r1, r2, r3}
0xe3eca 8f e2        b #0xe43ec
0xe3ecc 18 ca        ldm r2!, {r3, r4}
0xe3ece 8c e2        b #0xe43ea
0xe3ed0 ec fd bc e5  stc2l p5, c14, [ip, #0x2f0]!
0xe3ed4 78 47        bx pc
0xe3ed6 c0 46        mov r8, r8
0xe3ed8 0e c6        stm r6!, {r1, r2, r3}
0xe3eda 8f e2        b #0xe43fc
0xe3edc 18 ca        ldm r2!, {r3, r4}
0xe3ede 8c e2        b #0xe43fa
0xe3ee0 e0 fd bc e5  stc2l p5, c14, [r0, #0x2f0]!
0xe3ee4 0e c6        stm r6!, {r1, r2, r3}
0xe3ee6 8f e2        b #0xe4408
0xe3ee8 18 ca        ldm r2!, {r3, r4}
0xe3eea 8c e2        b #0xe4406
```

ARM literal/register trace:
```json
[
  {
    "address": "0xe3ec8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3ed0"
    }
  },
  {
    "address": "0xe3ecc",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee3ee8"
    }
  },
  {
    "address": "0xe3ed0",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xdec]!",
    "memory_slot": "0xee4cd4",
    "slot_mapping": {
      "file_offset": 15584468,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x67bb55",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 563940,
        "r_offset": 15617236,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x67bb55"
  },
  {
    "address": "0xe3ed4",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0xe3ed8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3ee0"
    }
  },
  {
    "address": "0xe3edc",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee3ef8"
    }
  },
  {
    "address": "0xe3ee0",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xde0]!",
    "memory_slot": "0xee4cd8",
    "slot_mapping": {
      "file_offset": 15584472,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x67a747",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 563948,
        "r_offset": 15617240,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x67a747"
  },
  {
    "address": "0xe3ee4",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3eec"
    }
  },
  {
    "address": "0xe3ee8",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee3f04"
    }
  },
  {
    "address": "0xe3eec",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xdd8]!",
    "memory_slot": "0xee4cdc",
    "slot_mapping": {
      "file_offset": 15584476,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x67b1a9",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 563956,
        "r_offset": 15617244,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x67b1a9"
  },
  {
    "address": "0xe3ef0",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3ef8"
    }
  },
  {
    "address": "0xe3ef4",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee3f10"
    }
  },
  {
    "address": "0xe3ef8",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xdd0]!",
    "memory_slot": "0xee4ce0",
    "slot_mapping": {
      "file_offset": 15584480,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x67a7a1",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 563964,
        "r_offset": 15617248,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x67a7a1"
  },
  {
    "address": "0xe3efc",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3f04"
    }
  },
  {
    "address": "0xe3f00",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee3f1c"
    }
  },
  {
    "address": "0xe3f04",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xdc8]!",
    "memory_slot": "0xee4ce4",
    "slot_mapping": {
      "file_offset": 15584484,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x67b159",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 563972,
        "r_offset": 15617252,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x67b159"
  },
  {
    "address": "0xe3f08",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3f10"
    }
  },
  {
    "address": "0xe3f0c",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee3f28"
    }
  },
  {
    "address": "0xe3f10",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xdc0]!",
    "memory_slot": "0xee4ce8",
    "slot_mapping": {
      "file_offset": 15584488,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x67b695",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 563980,
        "r_offset": 15617256,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x67b695"
  },
  {
    "address": "0xe3f14",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee3f1c"
    }
  }
]
```

#### `0xe40c8`

- .plt section offset: `0x5958`
- raw bytes: `0e c6 8f e2 18 ca 8c e2 88 fc bc e5 78 47 c0 46 0e c6 8f e2 18 ca 8c e2 7c fc bc e5 0e c6 8f e2`
- mapping: `{'file_offset': 934088, 'segment': 1, 'flags': 5, 'file_backed': True}`

ARM-state decode:
```text
0xe40c8 0e c6 8f e2  add ip, pc, #0xe00000
0xe40cc 18 ca 8c e2  add ip, ip, #24, #20
0xe40d0 88 fc bc e5  ldr pc, [ip, #0xc88]!
0xe40d4 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0xe40d8 0e c6 8f e2  add ip, pc, #0xe00000
0xe40dc 18 ca 8c e2  add ip, ip, #24, #20
0xe40e0 7c fc bc e5  ldr pc, [ip, #0xc7c]!
0xe40e4 0e c6 8f e2  add ip, pc, #0xe00000
0xe40e8 18 ca 8c e2  add ip, ip, #24, #20
0xe40ec 74 fc bc e5  ldr pc, [ip, #0xc74]!
0xe40f0 78 47 c0 46  uxtab16mi r4, r0, r8, ror #8
0xe40f4 0e c6 8f e2  add ip, pc, #0xe00000
0xe40f8 18 ca 8c e2  add ip, ip, #24, #20
0xe40fc 68 fc bc e5  ldr pc, [ip, #0xc68]!
0xe4100 0e c6 8f e2  add ip, pc, #0xe00000
0xe4104 18 ca 8c e2  add ip, ip, #24, #20
```

Thumb-state decode:
```text
0xe40c8 0e c6        stm r6!, {r1, r2, r3}
0xe40ca 8f e2        b #0xe45ec
0xe40cc 18 ca        ldm r2!, {r3, r4}
0xe40ce 8c e2        b #0xe45ea
0xe40d0 88 fc bc e5  stc2 p5, c14, [r8], {0xbc}
0xe40d4 78 47        bx pc
0xe40d6 c0 46        mov r8, r8
0xe40d8 0e c6        stm r6!, {r1, r2, r3}
0xe40da 8f e2        b #0xe45fc
0xe40dc 18 ca        ldm r2!, {r3, r4}
0xe40de 8c e2        b #0xe45fa
0xe40e0 7c fc bc e5  ldc2l p5, c14, [ip], #-0x2f0
0xe40e4 0e c6        stm r6!, {r1, r2, r3}
0xe40e6 8f e2        b #0xe4608
0xe40e8 18 ca        ldm r2!, {r3, r4}
0xe40ea 8c e2        b #0xe4606
```

ARM literal/register trace:
```json
[
  {
    "address": "0xe40c8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee40d0"
    }
  },
  {
    "address": "0xe40cc",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee40e8"
    }
  },
  {
    "address": "0xe40d0",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xc88]!",
    "memory_slot": "0xee4d70",
    "slot_mapping": {
      "file_offset": 15584624,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x67b3f9",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 564252,
        "r_offset": 15617392,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x67b3f9"
  },
  {
    "address": "0xe40d4",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0xe40d8",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee40e0"
    }
  },
  {
    "address": "0xe40dc",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee40f8"
    }
  },
  {
    "address": "0xe40e0",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xc7c]!",
    "memory_slot": "0xee4d74",
    "slot_mapping": {
      "file_offset": 15584628,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x67a8c9",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 564260,
        "r_offset": 15617396,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x67a8c9"
  },
  {
    "address": "0xe40e4",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee40ec"
    }
  },
  {
    "address": "0xe40e8",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee4104"
    }
  },
  {
    "address": "0xe40ec",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xc74]!",
    "memory_slot": "0xee4d78",
    "slot_mapping": {
      "file_offset": 15584632,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x67a7b1",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 564268,
        "r_offset": 15617400,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x67a7b1"
  },
  {
    "address": "0xe40f0",
    "mnemonic": "uxtab16mi",
    "op_str": "r4, r0, r8, ror #8"
  },
  {
    "address": "0xe40f4",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee40fc"
    }
  },
  {
    "address": "0xe40f8",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee4114"
    }
  },
  {
    "address": "0xe40fc",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xc68]!",
    "memory_slot": "0xee4d7c",
    "slot_mapping": {
      "file_offset": 15584636,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x67a041",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 564276,
        "r_offset": 15617404,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x67a041"
  },
  {
    "address": "0xe4100",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee4108"
    }
  },
  {
    "address": "0xe4104",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee4120"
    }
  },
  {
    "address": "0xe4108",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xc60]!",
    "memory_slot": "0xee4d80",
    "slot_mapping": {
      "file_offset": 15584640,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0x8",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 747580,
        "r_offset": 15617408,
        "r_info": 68610,
        "symbol_index": 268,
        "type": 2,
        "symbol": "_ZTVN10__cxxabiv120__si_class_type_infoE",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0x8"
  },
  {
    "address": "0xe410c",
    "mnemonic": "add",
    "op_str": "ip, pc, #0xe00000",
    "computed_register": {
      "register": "ip",
      "value": "0xee4114"
    }
  },
  {
    "address": "0xe4110",
    "mnemonic": "add",
    "op_str": "ip, ip, #24, #20",
    "computed_register": {
      "register": "ip",
      "value": "0xee412c"
    }
  },
  {
    "address": "0xe4114",
    "mnemonic": "ldr",
    "op_str": "pc, [ip, #0xc58]!",
    "memory_slot": "0xee4d84",
    "slot_mapping": {
      "file_offset": 15584644,
      "segment": 2,
      "flags": 6,
      "file_backed": true
    },
    "slot_word": "0xc41db9",
    "slot_relocations": [
      {
        "section": ".rel.dyn",
        "section_index": 6,
        "entry_offset": 564284,
        "r_offset": 15617412,
        "r_info": 23,
        "symbol_index": 0,
        "type": 23,
        "symbol": "",
        "symbol_value": 0
      }
    ],
    "indirect_branch_target": "0xc41db9"
  }
]
```

### Relocation-linked PLT results

```json
[
  {
    "call_target": "0xe1770",
    "slot": "0xefc03c",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 899452,
      "r_offset": 15712316,
      "r_info": 179222,
      "symbol_index": 700,
      "type": 22,
      "symbol": "_ZNK3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EE8GetValueEv",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe1770",
    "slot": "0xefc040",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 899460,
      "r_offset": 15712320,
      "r_info": 545558,
      "symbol_index": 2131,
      "type": 22,
      "symbol": "_ZN16GEN_FlexItemMove11isAnimationEv",
      "symbol_value": 3739615
    }
  },
  {
    "call_target": "0xe1770",
    "slot": "0xefc044",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 899468,
      "r_offset": 15712324,
      "r_info": 179478,
      "symbol_index": 701,
      "type": 22,
      "symbol": "memset",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe1770",
    "slot": "0xefc048",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 899476,
      "r_offset": 15712328,
      "r_info": 179734,
      "symbol_index": 702,
      "type": 22,
      "symbol": "_ZNSs6insertEjPKcj",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe1770",
    "slot": "0xefc04c",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 899484,
      "r_offset": 15712332,
      "r_info": 179990,
      "symbol_index": 703,
      "type": 22,
      "symbol": "_ZN5MprIf13ChangePbSpeedEN3MPR9PlaySpeedE",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe1770",
    "slot": "0xefc050",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 899492,
      "r_offset": 15712336,
      "r_info": 651798,
      "symbol_index": 2546,
      "type": 22,
      "symbol": "_ZN5Event12setParamListEP9ParamList",
      "symbol_value": 7522619
    }
  },
  {
    "call_target": "0xe3a48",
    "slot": "0xefcb50",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 905124,
      "r_offset": 15715152,
      "r_info": 317974,
      "symbol_index": 1242,
      "type": 22,
      "symbol": "vsnprintf",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe3a48",
    "slot": "0xefcb54",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 905132,
      "r_offset": 15715156,
      "r_info": 318230,
      "symbol_index": 1243,
      "type": 22,
      "symbol": "_ZN14GlobalAccessor13RegistSwBlockEjPv",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe3a48",
    "slot": "0xefcb58",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 905140,
      "r_offset": 15715160,
      "r_info": 318486,
      "symbol_index": 1244,
      "type": 22,
      "symbol": "_ZN35C_DataflowInfra_Entry_ImageSizeInfo19SetData_DataContentEh",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe3a48",
    "slot": "0xefcb5c",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 905148,
      "r_offset": 15715164,
      "r_info": 318742,
      "symbol_index": 1245,
      "type": 22,
      "symbol": "_ZN5MprIf21GetDcfContentPropertyEmN3MPR14EntryConditionENS0_7EntryIdENS0_13StillFileTypeEPNS0_10BufferAreaEm",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe3a48",
    "slot": "0xefcb60",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 905156,
      "r_offset": 15715168,
      "r_info": 318998,
      "symbol_index": 1246,
      "type": 22,
      "symbol": "_ZN17OBJAVBBCBASECLASS11BizRsrcAcsrC1EN7DefRsrc8AcsrId_tEPvPFvS3_N3MWF6ObjMsgEEPFvS3_S5_S2_Ej",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe3a48",
    "slot": "0xefcb64",
    "slot_word": "0xde770",
    "relocation": {
      "section": ".rel.plt",
      "section_index": 7,
      "entry_offset": 905164,
      "r_offset": 15715172,
      "r_info": 319254,
      "symbol_index": 1247,
      "type": 22,
      "symbol": "_ZN5MprIf12SetStillSizeEmPmm",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe3ec8",
    "slot": "0xee4cd4",
    "slot_word": "0x67bb55",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 563940,
      "r_offset": 15617236,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe3ec8",
    "slot": "0xee4cd8",
    "slot_word": "0x67a747",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 563948,
      "r_offset": 15617240,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe3ec8",
    "slot": "0xee4cdc",
    "slot_word": "0x67b1a9",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 563956,
      "r_offset": 15617244,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe3ec8",
    "slot": "0xee4ce0",
    "slot_word": "0x67a7a1",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 563964,
      "r_offset": 15617248,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe3ec8",
    "slot": "0xee4ce4",
    "slot_word": "0x67b159",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 563972,
      "r_offset": 15617252,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe3ec8",
    "slot": "0xee4ce8",
    "slot_word": "0x67b695",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 563980,
      "r_offset": 15617256,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe40c8",
    "slot": "0xee4d70",
    "slot_word": "0x67b3f9",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 564252,
      "r_offset": 15617392,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe40c8",
    "slot": "0xee4d74",
    "slot_word": "0x67a8c9",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 564260,
      "r_offset": 15617396,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe40c8",
    "slot": "0xee4d78",
    "slot_word": "0x67a7b1",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 564268,
      "r_offset": 15617400,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe40c8",
    "slot": "0xee4d7c",
    "slot_word": "0x67a041",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 564276,
      "r_offset": 15617404,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe40c8",
    "slot": "0xee4d80",
    "slot_word": "0x8",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 747580,
      "r_offset": 15617408,
      "r_info": 68610,
      "symbol_index": 268,
      "type": 2,
      "symbol": "_ZTVN10__cxxabiv120__si_class_type_infoE",
      "symbol_value": 0
    }
  },
  {
    "call_target": "0xe40c8",
    "slot": "0xee4d84",
    "slot_word": "0xc41db9",
    "relocation": {
      "section": ".rel.dyn",
      "section_index": 6,
      "entry_offset": 564284,
      "r_offset": 15617412,
      "r_info": 23,
      "symbol_index": 0,
      "type": 23,
      "symbol": "",
      "symbol_value": 0
    }
  }
]
```

### Dynamic tag and section metadata

```json
{
  "sections": [
    {
      "index": 2,
      "name": ".dynsym",
      "type": 11,
      "addr": 13728,
      "offset": 13728,
      "size": 58400,
      "link": 3,
      "info": 3,
      "align": 4,
      "entsize": 16
    },
    {
      "index": 3,
      "name": ".dynstr",
      "type": 3,
      "addr": 72128,
      "offset": 72128,
      "size": 146030,
      "link": 0,
      "info": 0,
      "align": 1,
      "entsize": 0
    },
    {
      "index": 6,
      "name": ".rel.dyn",
      "type": 9,
      "addr": 225524,
      "offset": 225524,
      "size": 666184,
      "link": 2,
      "info": 0,
      "align": 4,
      "entsize": 8
    },
    {
      "index": 7,
      "name": ".rel.plt",
      "type": 9,
      "addr": 891708,
      "offset": 891708,
      "size": 19496,
      "link": 2,
      "info": 9,
      "align": 4,
      "entsize": 8
    },
    {
      "index": 9,
      "name": ".plt",
      "type": 1,
      "addr": 911216,
      "offset": 911216,
      "size": 30844,
      "link": 0,
      "info": 0,
      "align": 4,
      "entsize": 4
    },
    {
      "index": 10,
      "name": ".text",
      "type": 1,
      "addr": 942064,
      "offset": 942064,
      "size": 10415184,
      "link": 0,
      "info": 0,
      "align": 16,
      "entsize": 0
    },
    {
      "index": 19,
      "name": ".dynamic",
      "type": 6,
      "addr": 15708064,
      "offset": 15675296,
      "size": 368,
      "link": 3,
      "info": 0,
      "align": 4,
      "entsize": 8
    },
    {
      "index": 20,
      "name": ".got",
      "type": 1,
      "addr": 15708432,
      "offset": 15675664,
      "size": 35024,
      "link": 0,
      "info": 0,
      "align": 4,
      "entsize": 4
    }
  ],
  "dynamic_tags": [
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x23927"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x23937"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x23945"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2394f"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x23959"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x23969"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x2397b"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x23989"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x23995"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x239a2"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x239b4"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x239c5"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x239d5"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x239ef"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x23a06"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x23a13"
    },
    {
      "tag": "DT_NEEDED",
      "tag_value": 1,
      "value": "0x23a21"
    },
    {
      "tag": "DT_SONAME",
      "tag_value": 14,
      "value": "0x23a52"
    },
    {
      "tag": "DT_INIT",
      "tag_value": 12,
      "value": "0xde765"
    },
    {
      "tag": "DT_FINI",
      "tag_value": 13,
      "value": "0xad4c41"
    },
    {
      "tag": "DT_INIT_ARRAY",
      "tag_value": 25,
      "value": "0xe9f310"
    },
    {
      "tag": "DT_INIT_ARRAYSZ",
      "tag_value": 27,
      "value": "0x41c"
    },
    {
      "tag": "DT_FINI_ARRAY",
      "tag_value": 26,
      "value": "0xe9f72c"
    },
    {
      "tag": "DT_FINI_ARRAYSZ",
      "tag_value": 28,
      "value": "0x8"
    },
    {
      "tag": "DT_GNU_HASH",
      "tag_value": 1879047925,
      "value": "0xd4"
    },
    {
      "tag": "DT_STRTAB",
      "tag_value": 5,
      "value": "0x119c0"
    },
    {
      "tag": "DT_SYMTAB",
      "tag_value": 6,
      "value": "0x35a0"
    },
    {
      "tag": "DT_STRSZ",
      "tag_value": 10,
      "value": "0x23a6e"
    },
    {
      "tag": "DT_SYMENT",
      "tag_value": 11,
      "value": "0x10"
    },
    {
      "tag": "DT_PLTGOT",
      "tag_value": 3,
      "value": "0xefb110"
    },
    {
      "tag": "DT_PLTRELSZ",
      "tag_value": 2,
      "value": "0x4c28"
    },
    {
      "tag": "DT_PLTREL",
      "tag_value": 20,
      "value": "0x11"
    },
    {
      "tag": "DT_JMPREL",
      "tag_value": 23,
      "value": "0xd9b3c"
    },
    {
      "tag": "DT_REL",
      "tag_value": 17,
      "value": "0x370f4"
    },
    {
      "tag": "DT_RELSZ",
      "tag_value": 18,
      "value": "0xa2a48"
    },
    {
      "tag": "DT_RELENT",
      "tag_value": 19,
      "value": "0x8"
    },
    {
      "tag": "DT_TEXTREL",
      "tag_value": 22,
      "value": "0x0"
    },
    {
      "tag": "DT_VERNEED",
      "tag_value": 1879048190,
      "value": "0x370b4"
    },
    {
      "tag": "DT_VERNEEDNUM",
      "tag_value": 1879048191,
      "value": "0x2"
    },
    {
      "tag": "DT_VERSYM",
      "tag_value": 1879048176,
      "value": "0x3542e"
    },
    {
      "tag": "0x6ffffffa",
      "tag_value": 1879048186,
      "value": "0xf16c"
    },
    {
      "tag": "DT_NULL",
      "tag_value": 0,
      "value": "0x0"
    }
  ],
  "stride_candidates_that_fit_all_targets": []
}
```

### Interesting dynamic symbols (name hints only)

```json
[
  {
    "name": "_ZN5AVBIZ8UNIVERSE16UCallbackHandler19DoPreHandleCallbackEPN3MWF6ObjMsgEj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS20DefaultSeqController14WriteOutputMsgEjPN3MWF6ObjMsgES3_",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIjLNS_5Param4TypeE38EEC1ERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE13UActiveObject25SendMsgToAppFromAppThreadEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13ObjActiveBase17BaseCmdProcessingEPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIhLNS_5Param4TypeE4EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN12SequenceBase12SetParameterEPN3MWF6ObjMsgES2_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE2Uc20SetBackendControllerEPNS0_18UBackendControllerE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN19DataflowInfraSender9SendASyncEjP16DataflowInfraMsg",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf20StartDriveEventCheckEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF11ObjMsgQueue7EnqueueEPKNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE7BizUtil10GetPointerEPN3MWF6ObjMsgEjPj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN7MprCtrl15GetModelVersionEPtS0_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE16UCallbackHandler14HandleCallbackEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5StmCh8rawparseEPN3STM20PARAM_COMP_RAW_PARSEEPNS1_19PARAM_REQ_RAW_PARSEE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN18ObjActiveBaseAvbbc31IssueCommandASyncFromThisObjectEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW9MsgSender7SendCmdEPN3MWF6ObjMsgES3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF9ParamDumpD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIhLNS_5Param4TypeE4EE8SetValueEh",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE19UInfraNotifyHandlerD2Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5StmCh4peekEPN3STM15PARAM_COMP_PEEKEPNS1_14PARAM_REQ_PEEKE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf18GetConsistencyInfoEmN3MPR14EntryConditionENS0_7EntryIdENS0_20ConsistencyCheckModeEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf12SetRecAspectEPNS_12VAspectParamEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF9ParamDump20SetParamIDConvFilterEPFPKcjjjE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN11ObjAvbbcCmn14OsalSndSyncMsgEjPKhj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIsLNS_5Param4TypeE42EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN14GlobalAccessor14SetEventSenderEPN3MWF11EventSenderE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIbLNS_5Param4TypeE39EE7GetSizeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIjLNS_5Param4TypeE38EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf7UnmountEmbbPN3MPR19ModelConfigFileDataEb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIcLNS_5Param4TypeE2EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5State5EntryEPNS_3FsmEPNS_5EventE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ObjMsgList8Iterator5valueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ObjMsgList6GetMsgEi",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf16SetRecDefinitionEPNS_16VResolutionParamEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIbLNS_5Param4TypeE39EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf11EncodeStillEPNS_16EncodeStillParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF17ParamStd_TemplateIaLNS_5Param4TypeE3EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ParamD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17NetCommonLibrary_17InfraRCNetWrapper29StartRemoconCmdAvoidAdvertiseEPcN24DefInfraRemoteControlNet12EN_SSDP_TYPEE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN11ObjAvbbcCmn16OsalSndMsgGlobalEjPKhj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIjLNS_5Param4TypeE8EEC1ERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN12SequenceBase15ReceiveResponseEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN11NetContUtil7NetDbIf16createRootHandleEN3MWF17ParamStd_TemplateIjLNS1_5Param4TypeE8EEES5_bb",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIaLNS_5Param4TypeE36EEC1EPKai",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13EventReceiverC1ENS0_8RecvModeE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE16UCallbackHandler17PreHandleCallbackEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ObjMsgList8IteratoraSERKS1_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN11NetContUtil7NetDbIf18createContentsListEN3MWF17ParamStd_TemplateIjLNS1_5Param4TypeE8EEEb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN14GlobalAccessor20GetEventSenderForAppEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNSt15basic_stringbufIcSt11char_traitsIcESaIcEEC1ESt13_Ios_Openmode",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW11RsrcWrapper13AcquireSingleEN7DefRsrc8AcsrId_tEN3MWF8RsrcAcsr8AcqAct_tEjRNS3_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5SdfCh12resizeRotateEPN3SDF18SDF_BASE_CMP_PARAMEPNS1_18SDF_BASE_ACK_PARAMEPNS1_27RESIZE_ROTATE_COMMAND_PARAME",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4USeq14TranslateEventEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ObjIf17IssueCommandAsyncEPvPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIhLNS_5Param4TypeE4EEC1Eh",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIjLNS_5Param4TypeE8EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIcLNS_5Param4TypeE35EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "mcmn_param_sync",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4USeq15SequenceStartedEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIcLNS_5Param4TypeE35EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "pthread_attr_getschedparam",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN11NetContUtil7NetDbIf21deleteContentFromListEPN3MWF6ObjMsgEjjb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13ObjActiveBase18RegistEventHandlerEPNS_13EventReceiverE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIhLNS_5Param4TypeE37EE7GetSizeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIjLNS_5Param4TypeE38EE8SetValueEPKji",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13ObjActiveBase19onResumingWithParamEPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraPin14RequestConnectEPK24_MSG_PIN_REQUEST_CONNECTj",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4USeq17OnSequenceStartedEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraPin7ConnectEPK16_MSG_PIN_CONNECT",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIcLNS_5Param4TypeE35EE7GetSizeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ParamBoardD2Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraPin4SendEmtm",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIPvLNS_5Param4TypeE9EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIbLNS_5Param4TypeE1EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIsLNS_5Param4TypeE5EEC1Es",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIsLNS_5Param4TypeE5EE8SetValueEs",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraMsg10GetMsgTypeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf13AudioDecStartEPNS_18AudioDecStartParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjMsgaSERKS0_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf20BeginContentGroupingEPNS_25BeginContentGroupingParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN18ObjActiveBaseAvbbc15eventProcessingEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraMsgC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS15DataflowInfraCh15infraConnectPinEPN3MWF6ObjMsgEPN13DataflowInfra18INFRA_GET_PIN_COMPEj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE7UObjPinC1ERNS0_2UcEN9DefObjPin7PinTypeEiNS4_6PinDirEPN3MWF11EventSenderE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ObjIf10ConnectPinEPvPNS_6ObjMsgES1_PNS_15ObjStatusViewerE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ObjMsgList9push_headEPKNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF17ParamStd_TemplateIjLNS_5Param4TypeE8EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE19UInfraNotifyHandlerC2ERNS0_2UcE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS16SequenceBase_Fsm16BeginExecCommandEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN13EventSwitcher14DeleteInstanceEPv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN23AbstractSequenceFactory14CreateSequenceEjjPN3MWF6ObjMsgES2_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN14ScalarDaemonIf16setPostEventFuncEPFvP5EventE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraPin17RequestDisconnectEPK27_MSG_PIN_REQUEST_DISCONNECTj",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN14GlobalAccessor14GetEventSenderEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIaLNS_5Param4TypeE3EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF11ObjMsgQueueD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS16SequenceBase_Fsm19BeginExecCommandFsmEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjPinC1EN9DefObjPin7PinTypeEiNS1_6PinDirEPNS_11EventSenderE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateItLNS_5Param4TypeE6EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraMsg12SetGlobalMsgEPvt",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF7ObjBase14SetEventSenderEPNS_11EventSenderE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "osal_reg_sync_msg_queue_cb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIsLNS_5Param4TypeE5EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW11MsgReceiver6RcvMsgEPjPPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateItLNS_5Param4TypeE43EEC1Ei",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS15DataflowInfraCh16infraConnectPin2EPN3MWF6ObjMsgES3_j",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE13UActiveObject21onSuspendingWithParamEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjMsg19SetCommonRelayParamEjPKNS_5ParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN4GCM_19GOConnectionManagerC1EtPN3MWF11EventSenderEPNS_19stEvtObjMessageInfoEt",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "osal_reg_msg_queue_cb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ObjIf14SetEventSenderEPvPNS_11EventSenderE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf19StopDriveEventCheckEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13ObjActiveBase11IsTerminateEPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5StmCh8destructEPN3STM19PARAM_COMP_DESTRUCTEPNS1_18PARAM_REQ_DESTRUCTE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIbLNS_5Param4TypeE39EE8SetValueEPKbi",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateItLNS_5Param4TypeE6EEC1Et",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZTIN3MWF13EventReceiverE",
    "value": "0x0",
    "size": 0,
    "info": 17,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW7MsgUtil9GetRetMsgEPv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZTIN17OBJAVBBCBASECLASS20DefaultSeqControllerE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF14EventIdFactory9ReleaseIdEj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ObjIf6GetPinEPvPNS_6ObjMsgEPNS_5ErrCdE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF12EventWrapperD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN11ObjAvbbcCmn10OsalSndMsgEjPKhj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf15ParseStillImageEPNS_22ParseStillImageInParamEPNS_23ParseStillImageOutParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ObjIf12CreateObjectEPKcPNS_6ObjMsgEPNS_5ErrCdE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS20DefaultSeqController10CanExecuteEjPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN19DataflowInfraSenderD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateItLNS_5Param4TypeE43EEC1EPKti",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE14UAppCmdHandler17HandleAppASyncCmdEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateItLNS_5Param4TypeE6EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIbLNS_5Param4TypeE1EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4USeq10PreProcMsgEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE13UActiveObject17IssueCommandAsyncEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateItLNS_5Param4TypeE43EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS15DataflowInfraCh15infraConnectPinEPN3MWF6ObjMsgES3_j",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf15SetMovieRecModeEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF9ParamDump13SetFilterModeENS0_6FilterE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf15FlushWriteStillEPNS_20FlushWriteStillParamEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE13UActiveObject15eventProcessingEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf15SetRecAudioTypeEPNS_14AudioTypeParamEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE14UPinCmdHandler12HandlePinCmdEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EEC1ERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS20DefaultSeqController18AddWorkingSequenceEP9ISequence",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW7MsgUtil9GetCmdMsgEPv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraMsgD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf14PlayStillImageEmPNS_21PlayStillImageInParamEPNS_22PlayStillImageOutParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN7MprCtrl8IsDvModeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS8DetectCh21beautyEffectDetectionEPN3FDT31ApiStartArtfilterDetectionParamEPNS1_18ArtfilterCompParamE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraPinC1EPN19DefDataflowInfraPin12PIN_PROPERTYEP19DataflowInfraSender",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE18UBackendController8ScheduleEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5SdfCh9copyImageEPN3SDF18SDF_BASE_CMP_PARAMEPNS1_18SDF_BASE_ACK_PARAMEPNS1_24COPY_IMAGE_COMMAND_PARAME",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_Z21convertViewEventToABTjRj",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF17ParamStd_TemplateIbLNS_5Param4TypeE1EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjMsgD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF12EventWrapper16RegisterCallBackEjPFvPviS1_jES1_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE7BizUtil9GetObjMsgEPN3MWF6ObjMsgEjPj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIhLNS_5Param4TypeE4EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13ObjActiveBase10PostAppMsgEPKNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE2Uc21SetInfraNotifyHandlerEPNS0_19UInfraNotifyHandlerE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIjLNS_5Param4TypeE8EE8SetValueEj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIPvLNS_5Param4TypeE9EEC1ES1_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF12EventWrapperC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF11EventSender16SetEventReceiverEPKNS_13EventReceiverE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIjLNS_5Param4TypeE8EEaSERKS3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIbLNS_5Param4TypeE39EED1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW11MsgReceiver7PostMsgEPv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN14GlobalAccessor12SendAppEventEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf18NotifyPullOutMediaEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN4GCM_19GOConnectionManager15eventProcessingEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf17ClearMovieRecModeEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateItLNS_5Param4TypeE6EE8SetValueEt",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE14UPinCmdHandler16HandlePinOpenCmdEPN3MWF6ObjMsgEjjj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE13UActiveObject16IssueCommandSyncEPN3MWF6ObjMsgES4_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "mcmn_param_savemulti",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIcLNS_5Param4TypeE2EEC1Ec",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN12SequenceBase16BeginExecCommandEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf24NotifyDeviceDisconnectedEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf7ExitRecEPNS_12ExitRecParamEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ObjMsgList8pop_tailEPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN11ObjAvbbcCmn11OsalStopMsgEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIhLNS_5Param4TypeE37EEC1EPKhi",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "pthread_attr_setschedparam",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF10ObjMsgListD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13EventReceiverC1Ei",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "kikilog_set_notify_cb",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF17ParamStd_TemplateIiLNS_5Param4TypeE7EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5Event7SetDataEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF12EventHandlerD2Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjPinC1EN9DefObjPin7PinTypeENS1_6PinDirEPNS_11EventSenderE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf18MakeHighlightMovieEmmN3MPR8PlayModeEmPNS_14HighlightParamEmmbPNS_17HighlightBgmParamEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjMsgC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjMsg19SetCommonRelayParamEjRKNS_5ParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17NetCommonLibrary_17InfraRCNetWrapper15StartRemoconCmdEPcN24DefInfraRemoteControlNet12EN_SSDP_TYPEE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjMsgC1Ejj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraMsg9GetMsgNumEv",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "mcmn_param_setul",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "osal_stat_msgq",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW11MsgReceiverC1Etj",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4UFsm11OnStateExitEiPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4UFsm5GuardEiPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4USeq11DispatchMsgEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW9MsgSender22SendAsyncCmdAndWaitCmpEPN3MWF6ObjMsgES3_PFNS1_5ErrCdEPvS3_ES5_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "Backup_write_setting_attr",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF6ObjMsg8GetParamEjNS_5Param4TypeE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN14ScalarDaemonIf17setGetEventIdFuncEPFjPKcjE",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF9ParamDump4dumpEPvi",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF8RsrcAcsrC1EN7DefRsrc8AcsrId_tEPvPFvS3_NS_6ObjMsgEEPFvS3_S4_S2_E",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE18UBackendController4ExecEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIcLNS_5Param4TypeE35EEC1EPKci",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13ObjActiveBase17IssueCommandAsyncEPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjMsg20CopyCommonRelayParamEPKS0_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF17ParamStd_TemplateItLNS_5Param4TypeE6EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN7MprCtrl22IsNetworkWriteTestModeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateIhLNS_5Param4TypeE37EE8SetValueEPKhi",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS5EventD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS16SequenceBase_Fsm12ExecSendCompEP14GlobalAccessor",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF6ObjMsg11GetParamNumEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIiLNS_5Param4TypeE44EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf24SetRepresentativeContentEPNS_29SetRepresentativeContentParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17NetCommonLibrary_17InfraRCNetWrapperC1EtPN3MWF11EventSenderES3_PNS0_20stCompObjMessageInfoEt",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN18ObjActiveBaseAvbbc20GetPinInfoFromObjMsgERiS0_S0_PN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIjLNS_5Param4TypeE8EEC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF6ObjPin4SendEjPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN6MonLib9MsgFewArgEb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf13GetFormatTimeEmN3MPR7FmtTypeENS0_7FmtModeE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "Backup_read_setting_attr",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3UFW9MsgSenderD1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF7InhInfo13GetInhFeatureEPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF5ObjIf16IssueCommandSyncEPvPNS_6ObjMsgES3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5AVBIZ8UNIVERSE4USeq10ProcAppMsgEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS16SequenceBase_Fsm15ReceiveResponseEPN3MWF6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS8DetectCh18artfilterDetectionEPN3FDT31ApiStartArtfilterDetectionParamEPNS1_18ArtfilterCompParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf12AudioDecStopEPNS_17AudioDecStopParamE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN5MprIf24SetRecFaceDetectionParamEPNS_15FaceDetectParamEm",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN16DataflowInfraMsg13GetTopMsgSizeEv",
    "value": "0x0",
    "size": 0,
    "info": 16,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS12GuardFunctor5GuardEPNS_5EventE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN17OBJAVBBCBASECLASS13SeqController16GenerateSequenceEjPN3MWF6ObjMsgES3_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateItLNS_5Param4TypeE43EE7GetSizeEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN6MonLib10MsgNewLineEb",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF7InhInfo13GetAllInhInfoEPNS_6ObjMsgE",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF13EventReceiverC1Ev",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF19ParamArray_TemplateItLNS_5Param4TypeE43EE8SetValueEPKti",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN15IExecCmdFactory17GetAndExecCommandEiP14GlobalAccessorPN3MWF6ObjMsgES4_i",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF17ParamStd_TemplateIPvLNS_5Param4TypeE9EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZNK3MWF19ParamArray_TemplateIaLNS_5Param4TypeE36EE8GetValueEv",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  },
  {
    "name": "_ZN3MWF17ParamStd_TemplateIPvLNS_5Param4TypeE9EE8SetValueES1_",
    "value": "0x0",
    "size": 0,
    "info": 18,
    "shndx": 0
  }
]
```

## Interpretation limits

- A PLT call target is not called an import unless an indirect-load slot maps exactly to a relocation whose symbol index resolves through the linked `.dynsym` table.
- The `.plt` section's `sh_entsize` is recorded but not treated as an entry stride. Candidate stride arithmetic is only a diagnostic; it does not establish a mapping.
- A dynamic symbol name is only a static import label. It does not prove that the branch executes at runtime.
- The accepted values `0x768E` and `0x75E6` are control-flow gates for record construction; their application-level semantic labels remain unproven.
- No receiver acceptance, LIRO setter call, state change, sensor-readout behavior, or curtain suppression is established.
- No firmware or library bytes are modified.
