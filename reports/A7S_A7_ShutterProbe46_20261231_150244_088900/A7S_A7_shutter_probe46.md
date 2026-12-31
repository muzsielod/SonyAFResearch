# Probe 46 — resolved event callback implementations
Trace callback and explicit resolver roots, direct callees and out-of-window branches to depth two, bounded to 40 functions and 250 instructions per function. Both library identities verified. Out-of-window branches are candidate entries, not proven function boundaries. Indirect calls and computed dataflow remain unresolved.
```json
{
  "A7": {
    "callback_pointer": "0x505575",
    "resolver_seed": "0x4f0d2c",
    "traces": [
      {
        "entry": "0x505574",
        "thumb": true,
        "depth": 0,
        "symbols": [],
        "instructions": [
          {
            "address": "0x505574",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x505576",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x505578",
            "instruction": "pop.w {r7, lr}"
          },
          {
            "address": "0x50557c",
            "instruction": "b.w #0x4f0d2c",
            "target": "0x4f0d2c",
            "symbols": [],
            "edge": "out_of_window_branch"
          }
        ]
      },
      {
        "entry": "0x4f0d2c",
        "thumb": true,
        "depth": 0,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f0d2c",
            "instruction": "push {r4, r5, r6, r7, lr}"
          },
          {
            "address": "0x4f0d2e",
            "instruction": "sub sp, #0x94"
          },
          {
            "address": "0x4f0d30",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x4f0d32",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f0d34",
            "instruction": "mov r6, r1"
          },
          {
            "address": "0x4f0d36",
            "instruction": "ldrb r3, [r0]"
          },
          {
            "address": "0x4f0d38",
            "instruction": "cmp r3, #0x40"
          },
          {
            "address": "0x4f0d3a",
            "instruction": "beq #0x4f0dd0",
            "target": "0x4f0dd0",
            "symbols": []
          },
          {
            "address": "0x4f0d3c",
            "instruction": "add.w r0, r7, #0x80"
          },
          {
            "address": "0x4f0d40",
            "instruction": "mov r1, r4"
          },
          {
            "address": "0x4f0d42",
            "instruction": "add.w r2, r7, #0x8c"
          },
          {
            "address": "0x4f0d46",
            "instruction": "blx #0x198ee0",
            "target": "0x198ee0",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x4f0d4a",
            "instruction": "bl #0x4f0468",
            "target": "0x4f0468",
            "symbols": []
          },
          {
            "address": "0x4f0d4e",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x4f0d50",
            "instruction": "add.w r1, r7, #0x80"
          },
          {
            "address": "0x4f0d54",
            "instruction": "add.w r0, r7, #0x7c"
          },
          {
            "address": "0x4f0d58",
            "instruction": "blx #0x19791c",
            "target": "0x19791c",
            "symbols": [],
            "relocation": "_ZNSsC1ERKSs"
          },
          {
            "address": "0x4f0d5c",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f0d5e",
            "instruction": "add.w r1, r7, #0x7c"
          },
          {
            "address": "0x4f0d62",
            "instruction": "add.w r2, r7, #0x68"
          },
          {
            "address": "0x4f0d66",
            "instruction": "adds r3, r7, #4"
          },
          {
            "address": "0x4f0d68",
            "instruction": "bl #0x4f028c",
            "target": "0x4f028c",
            "symbols": []
          },
          {
            "address": "0x4f0d6c",
            "instruction": "add.w r0, r7, #0x7c"
          },
          {
            "address": "0x4f0d70",
            "instruction": "blx #0x194068",
            "target": "0x194068",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x4f0d74",
            "instruction": "add.w r0, r7, #0x78"
          },
          {
            "address": "0x4f0d78",
            "instruction": "add.w r1, r7, #0x68"
          },
          {
            "address": "0x4f0d7c",
            "instruction": "add.w r2, r7, #0x88"
          },
          {
            "address": "0x4f0d80",
            "instruction": "blx #0x198ee0",
            "target": "0x198ee0",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x4f0d84",
            "instruction": "adds r0, r4, #4"
          },
          {
            "address": "0x4f0d86",
            "instruction": "add.w r1, r7, #0x78"
          },
          {
            "address": "0x4f0d8a",
            "instruction": "bl #0x4f0a54",
            "target": "0x4f0a54",
            "symbols": []
          },
          {
            "address": "0x4f0d8e",
            "instruction": "ldr r5, [r0]"
          },
          {
            "address": "0x4f0d90",
            "instruction": "add.w r0, r7, #0x78"
          },
          {
            "address": "0x4f0d94",
            "instruction": "blx #0x194068",
            "target": "0x194068",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x4f0d98",
            "instruction": "cbz r5, #0x4f0dc2"
          },
          {
            "address": "0x4f0d9a",
            "instruction": "ldr r3, [r5]"
          },
          {
            "address": "0x4f0d9c",
            "instruction": "add.w r0, r7, #0x74"
          },
          {
            "address": "0x4f0da0",
            "instruction": "adds r1, r7, #4"
          },
          {
            "address": "0x4f0da2",
            "instruction": "add.w r2, r7, #0x84"
          },
          {
            "address": "0x4f0da6",
            "instruction": "ldr r4, [r3, #8]"
          },
          {
            "address": "0x4f0da8",
            "instruction": "blx #0x198ee0",
            "target": "0x198ee0",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x4f0dac",
            "instruction": "mov r0, r5"
          },
          {
            "address": "0x4f0dae",
            "instruction": "add.w r1, r7, #0x74"
          },
          {
            "address": "0x4f0db2",
            "instruction": "mov r2, r6"
          },
          {
            "address": "0x4f0db4",
            "instruction": "blx r4"
          },
          {
            "address": "0x4f0db6",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x4f0db8",
            "instruction": "add.w r0, r7, #0x74"
          },
          {
            "address": "0x4f0dbc",
            "instruction": "blx #0x194068",
            "target": "0x194068",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x4f0dc0",
            "instruction": "b #0x4f0dc6",
            "target": "0x4f0dc6",
            "symbols": []
          },
          {
            "address": "0x4f0dd0",
            "instruction": "blx #0x1958b4",
            "target": "0x1958b4",
            "symbols": [],
            "relocation": "_ZN11IdGenerator3GetEPKc"
          },
          {
            "address": "0x4f0dd4",
            "instruction": "ldrb r3, [r4, #1]"
          },
          {
            "address": "0x4f0dd6",
            "instruction": "cmp r3, #0x4d"
          },
          {
            "address": "0x4f0dd8",
            "instruction": "mov r1, r0"
          },
          {
            "address": "0x4f0dda",
            "instruction": "bne #0x4f0de2",
            "target": "0x4f0de2",
            "symbols": []
          },
          {
            "address": "0x4f0ddc",
            "instruction": "mov.w r0, #0x12000000"
          },
          {
            "address": "0x4f0de0",
            "instruction": "b #0x4f0dea",
            "target": "0x4f0dea",
            "symbols": []
          },
          {
            "address": "0x4f0dc6",
            "instruction": "add.w r0, r7, #0x80"
          },
          {
            "address": "0x4f0dca",
            "instruction": "blx #0x194068",
            "target": "0x194068",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x4f0dce",
            "instruction": "b #0x4f0df8",
            "target": "0x4f0df8",
            "symbols": []
          },
          {
            "address": "0x4f0de2",
            "instruction": "cmp r3, #0x56"
          },
          {
            "address": "0x4f0de4",
            "instruction": "bne #0x4f0df4",
            "target": "0x4f0df4",
            "symbols": []
          },
          {
            "address": "0x4f0de6",
            "instruction": "mov.w r0, #0x13000000"
          },
          {
            "address": "0x4f0dea",
            "instruction": "mov r2, r6"
          },
          {
            "address": "0x4f0dec",
            "instruction": "bl #0x44d5f8",
            "target": "0x44d5f8",
            "symbols": []
          },
          {
            "address": "0x4f0df0",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x4f0df2",
            "instruction": "b #0x4f0df8",
            "target": "0x4f0df8",
            "symbols": []
          },
          {
            "address": "0x4f0df8",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f0dfa",
            "instruction": "add.w r7, r7, #0x94"
          },
          {
            "address": "0x4f0dfe",
            "instruction": "mov sp, r7"
          },
          {
            "address": "0x4f0e00",
            "instruction": "pop {r4, r5, r6, r7, pc}"
          },
          {
            "address": "0x4f0df4",
            "instruction": "mov.w r4, #-1"
          }
        ]
      },
      {
        "entry": "0x4f0468",
        "thumb": true,
        "depth": 1,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f0468",
            "instruction": "ldr r0, [pc, #0x48]",
            "literal_address": "0x4f04b4",
            "literal": "0xf86de4"
          },
          {
            "address": "0x4f046a",
            "instruction": "push {r3, r4, r7, lr}"
          },
          {
            "address": "0x4f046c",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x4f046e",
            "instruction": "ldr r4, [pc, #0x48]",
            "literal_address": "0x4f04b8",
            "literal": "0xeec1f0"
          },
          {
            "address": "0x4f0470",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f0472",
            "instruction": "ldr r3, [r0]"
          },
          {
            "address": "0x4f0474",
            "instruction": "add r4, pc"
          },
          {
            "address": "0x4f0476",
            "instruction": "tst.w r3, #1"
          },
          {
            "address": "0x4f047a",
            "instruction": "bne #0x4f04a2",
            "target": "0x4f04a2",
            "symbols": []
          },
          {
            "address": "0x4f047c",
            "instruction": "blx #0x19218c",
            "target": "0x19218c",
            "symbols": [],
            "relocation": "__cxa_guard_acquire"
          },
          {
            "address": "0x4f0480",
            "instruction": "cbz r0, #0x4f04a2"
          },
          {
            "address": "0x4f0482",
            "instruction": "ldr r0, [pc, #0x38]",
            "literal_address": "0x4f04bc",
            "literal": "0xf86db0"
          },
          {
            "address": "0x4f0484",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x4f0486",
            "instruction": "bl #0x4f0444",
            "target": "0x4f0444",
            "symbols": []
          },
          {
            "address": "0x4f048a",
            "instruction": "ldr r0, [pc, #0x34]",
            "literal_address": "0x4f04c0",
            "literal": "0xf86dc4"
          },
          {
            "address": "0x4f048c",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x4f048e",
            "instruction": "blx #0x19920c",
            "target": "0x19920c",
            "symbols": [],
            "relocation": "__cxa_guard_release"
          },
          {
            "address": "0x4f0492",
            "instruction": "ldr r3, [pc, #0x30]",
            "literal_address": "0x4f04c4",
            "literal": "0x7cf8"
          },
          {
            "address": "0x4f0494",
            "instruction": "ldr r0, [pc, #0x30]",
            "literal_address": "0x4f04c8",
            "literal": "0xf86d9c"
          },
          {
            "address": "0x4f0496",
            "instruction": "ldr r1, [r4, r3]"
          },
          {
            "address": "0x4f0498",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x4f049a",
            "instruction": "ldr r3, [pc, #0x30]",
            "literal_address": "0x4f04cc",
            "literal": "0x71dc"
          },
          {
            "address": "0x4f049c",
            "instruction": "ldr r2, [r4, r3]"
          },
          {
            "address": "0x4f049e",
            "instruction": "blx #0x199268",
            "target": "0x199268",
            "symbols": [],
            "relocation": "__aeabi_atexit"
          },
          {
            "address": "0x4f04a2",
            "instruction": "ldr r0, [pc, #0x2c]",
            "literal_address": "0x4f04d0",
            "literal": "0xf86d90"
          },
          {
            "address": "0x4f04a4",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x4f04a6",
            "instruction": "pop {r3, r4, r7, pc}"
          }
        ]
      },
      {
        "entry": "0x4f028c",
        "thumb": true,
        "depth": 1,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f028c",
            "instruction": "push.w {r4, r5, r6, r7, r8, sb, sl, lr}"
          },
          {
            "address": "0x4f0290",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f0292",
            "instruction": "ldr.w r8, [pc, #0x70]",
            "literal_address": "0x4f0304",
            "literal": "0xa5690a"
          },
          {
            "address": "0x4f0296",
            "instruction": "mov r4, r1"
          },
          {
            "address": "0x4f0298",
            "instruction": "mov r6, r2"
          },
          {
            "address": "0x4f029a",
            "instruction": "mov r5, r3"
          },
          {
            "address": "0x4f029c",
            "instruction": "add r8, pc"
          },
          {
            "address": "0x4f029e",
            "instruction": "mov r0, r8"
          },
          {
            "address": "0x4f02a0",
            "instruction": "bl #0x4d7170",
            "target": "0x4d7170",
            "symbols": []
          },
          {
            "address": "0x4f02a4",
            "instruction": "mov r1, r8"
          },
          {
            "address": "0x4f02a6",
            "instruction": "movs r2, #0"
          },
          {
            "address": "0x4f02a8",
            "instruction": "mov r3, r0"
          },
          {
            "address": "0x4f02aa",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f02ac",
            "instruction": "blx #0x199038",
            "target": "0x199038",
            "symbols": [],
            "relocation": "_ZNKSs13find_first_ofEPKcjj"
          },
          {
            "address": "0x4f02b0",
            "instruction": "mov r8, r0"
          },
          {
            "address": "0x4f02b2",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f02b4",
            "instruction": "blx #0x192b34",
            "target": "0x192b34",
            "symbols": [],
            "relocation": "_ZNKSs4sizeEv"
          },
          {
            "address": "0x4f02b8",
            "instruction": "subs r0, #1"
          },
          {
            "address": "0x4f02ba",
            "instruction": "rsb sl, r8, r0"
          },
          {
            "address": "0x4f02be",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f02c0",
            "instruction": "blx #0x193908",
            "target": "0x193908",
            "symbols": [],
            "relocation": "_ZNKSs5c_strEv"
          },
          {
            "address": "0x4f02c4",
            "instruction": "cmp.w r8, #9"
          },
          {
            "address": "0x4f02c8",
            "instruction": "ite lt"
          },
          {
            "address": "0x4f02ca",
            "instruction": "mov r4, r8"
          },
          {
            "address": "0x4f02cc",
            "instruction": "movs r4, #9"
          },
          {
            "address": "0x4f02ce",
            "instruction": "mov r2, r4"
          },
          {
            "address": "0x4f02d0",
            "instruction": "cmp.w sl, #0x63"
          },
          {
            "address": "0x4f02d4",
            "instruction": "it ge"
          },
          {
            "address": "0x4f02d6",
            "instruction": "mov.w sl, #0x63"
          },
          {
            "address": "0x4f02da",
            "instruction": "mov.w r8, #0"
          },
          {
            "address": "0x4f02de",
            "instruction": "mov sb, r0"
          },
          {
            "address": "0x4f02e0",
            "instruction": "mov r0, r6"
          },
          {
            "address": "0x4f02e2",
            "instruction": "mov r1, sb"
          },
          {
            "address": "0x4f02e4",
            "instruction": "blx #0x1964f8",
            "target": "0x1964f8",
            "symbols": [],
            "relocation": "memcpy"
          },
          {
            "address": "0x4f02e8",
            "instruction": "adds r1, r4, #1"
          },
          {
            "address": "0x4f02ea",
            "instruction": "strb.w r8, [r6, r4]"
          },
          {
            "address": "0x4f02ee",
            "instruction": "mov r0, r5"
          },
          {
            "address": "0x4f02f0",
            "instruction": "add r1, sb"
          },
          {
            "address": "0x4f02f2",
            "instruction": "mov r2, sl"
          },
          {
            "address": "0x4f02f4",
            "instruction": "blx #0x1964f8",
            "target": "0x1964f8",
            "symbols": [],
            "relocation": "memcpy"
          },
          {
            "address": "0x4f02f8",
            "instruction": "strb.w r8, [r5, sl]"
          },
          {
            "address": "0x4f02fc",
            "instruction": "movs r0, #1"
          },
          {
            "address": "0x4f02fe",
            "instruction": "pop.w {r4, r5, r6, r7, r8, sb, sl, pc}"
          }
        ]
      },
      {
        "entry": "0x4f0a54",
        "thumb": true,
        "depth": 1,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f0a54",
            "instruction": "push {r4, r5, r7, lr}"
          },
          {
            "address": "0x4f0a56",
            "instruction": "sub sp, #0x18"
          },
          {
            "address": "0x4f0a58",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f0a5a",
            "instruction": "mov r5, r1"
          },
          {
            "address": "0x4f0a5c",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x4f0a5e",
            "instruction": "bl #0x4f06a2",
            "target": "0x4f06a2",
            "symbols": []
          },
          {
            "address": "0x4f0a62",
            "instruction": "str r0, [r7, #0x10]"
          },
          {
            "address": "0x4f0a64",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f0a66",
            "instruction": "bl #0x4f03a0",
            "target": "0x4f03a0",
            "symbols": []
          },
          {
            "address": "0x4f0a6a",
            "instruction": "add.w r1, r7, #0xc"
          },
          {
            "address": "0x4f0a6e",
            "instruction": "str r0, [r7, #0xc]"
          },
          {
            "address": "0x4f0a70",
            "instruction": "add.w r0, r7, #0x10"
          },
          {
            "address": "0x4f0a74",
            "instruction": "bl #0x4f0320",
            "target": "0x4f0320",
            "symbols": []
          },
          {
            "address": "0x4f0a78",
            "instruction": "cbnz r0, #0x4f0a90"
          },
          {
            "address": "0x4f0a7a",
            "instruction": "add.w r0, r7, #0x10"
          },
          {
            "address": "0x4f0a7e",
            "instruction": "bl #0x4f0316",
            "target": "0x4f0316",
            "symbols": []
          },
          {
            "address": "0x4f0a82",
            "instruction": "mov r1, r5"
          },
          {
            "address": "0x4f0a84",
            "instruction": "mov r2, r0"
          },
          {
            "address": "0x4f0a86",
            "instruction": "add.w r0, r7, #0x14"
          },
          {
            "address": "0x4f0a8a",
            "instruction": "bl #0x4f034e",
            "target": "0x4f034e",
            "symbols": []
          },
          {
            "address": "0x4f0a8e",
            "instruction": "cbz r0, #0x4f0ab2"
          },
          {
            "address": "0x4f0a90",
            "instruction": "mov r1, r5"
          },
          {
            "address": "0x4f0a92",
            "instruction": "add.w r2, r7, #8"
          },
          {
            "address": "0x4f0a96",
            "instruction": "mov r0, r7"
          },
          {
            "address": "0x4f0a98",
            "instruction": "movs r3, #0"
          },
          {
            "address": "0x4f0a9a",
            "instruction": "str r3, [r7, #8]"
          },
          {
            "address": "0x4f0a9c",
            "instruction": "bl #0x4f0332",
            "target": "0x4f0332",
            "symbols": []
          },
          {
            "address": "0x4f0aa0",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f0aa2",
            "instruction": "ldr r1, [r7, #0x10]"
          },
          {
            "address": "0x4f0aa4",
            "instruction": "mov r2, r7"
          },
          {
            "address": "0x4f0aa6",
            "instruction": "bl #0x4f0a2c",
            "target": "0x4f0a2c",
            "symbols": []
          },
          {
            "address": "0x4f0aaa",
            "instruction": "str r0, [r7, #0x10]"
          },
          {
            "address": "0x4f0aac",
            "instruction": "mov r0, r7"
          },
          {
            "address": "0x4f0aae",
            "instruction": "bl #0x4f0308",
            "target": "0x4f0308",
            "symbols": []
          },
          {
            "address": "0x4f0ab2",
            "instruction": "add.w r0, r7, #0x10"
          },
          {
            "address": "0x4f0ab6",
            "instruction": "bl #0x4f0316",
            "target": "0x4f0316",
            "symbols": []
          },
          {
            "address": "0x4f0aba",
            "instruction": "adds r0, #4"
          },
          {
            "address": "0x4f0abc",
            "instruction": "add.w r7, r7, #0x18"
          },
          {
            "address": "0x4f0ac0",
            "instruction": "mov sp, r7"
          },
          {
            "address": "0x4f0ac2",
            "instruction": "pop {r4, r5, r7, pc}"
          }
        ]
      },
      {
        "entry": "0x44d5f8",
        "thumb": true,
        "depth": 1,
        "symbols": [],
        "instructions": [
          {
            "address": "0x44d5f8",
            "instruction": "mov r3, r0"
          },
          {
            "address": "0x44d5fa",
            "instruction": "bic r0, r2, #0xfe0"
          },
          {
            "address": "0x44d5fe",
            "instruction": "bic r0, r0, #0x1f"
          },
          {
            "address": "0x44d602",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x44d604",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x44d606",
            "instruction": "cbnz r0, #0x44d60e"
          },
          {
            "address": "0x44d608",
            "instruction": "lsls r1, r1, #0xc"
          },
          {
            "address": "0x44d60a",
            "instruction": "adds r2, r2, r1"
          },
          {
            "address": "0x44d60c",
            "instruction": "adds r2, r2, r3"
          },
          {
            "address": "0x44d60e",
            "instruction": "mov r0, r2"
          },
          {
            "address": "0x44d610",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x4f0444",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f0444",
            "instruction": "push {r3, r4, r7, lr}"
          },
          {
            "address": "0x4f0446",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x4f0448",
            "instruction": "ldr r3, [pc, #0x14]",
            "literal_address": "0x4f0460",
            "literal": "0xeec216"
          },
          {
            "address": "0x4f044a",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f044c",
            "instruction": "ldr r2, [pc, #0x14]",
            "literal_address": "0x4f0464",
            "literal": "0x3e8c"
          },
          {
            "address": "0x4f044e",
            "instruction": "add r3, pc"
          },
          {
            "address": "0x4f0450",
            "instruction": "ldr r3, [r3, r2]"
          },
          {
            "address": "0x4f0452",
            "instruction": "adds r3, #8"
          },
          {
            "address": "0x4f0454",
            "instruction": "str r3, [r0], #4"
          },
          {
            "address": "0x4f0458",
            "instruction": "bl #0x4f0434",
            "target": "0x4f0434",
            "symbols": []
          },
          {
            "address": "0x4f045c",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f045e",
            "instruction": "pop {r3, r4, r7, pc}"
          }
        ]
      },
      {
        "entry": "0x4d7170",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4d7170",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x4d7172",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4d7174",
            "instruction": "pop.w {r7, lr}"
          },
          {
            "address": "0x4d7178",
            "instruction": "b.w #0x1921f4",
            "target": "0x1921f4",
            "symbols": [],
            "relocation": "strlen"
          }
        ]
      },
      {
        "entry": "0x4f06a2",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f06a2",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x4f06a4",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f06a6",
            "instruction": "bl #0x4f0680",
            "target": "0x4f0680",
            "symbols": []
          },
          {
            "address": "0x4f06aa",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x4f03a0",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f03a0",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x4f03a2",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f03a4",
            "instruction": "bl #0x4f0388",
            "target": "0x4f0388",
            "symbols": []
          },
          {
            "address": "0x4f03a8",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x4f0320",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f0320",
            "instruction": "ldr r3, [r0]"
          },
          {
            "address": "0x4f0322",
            "instruction": "ldr r0, [r1]"
          },
          {
            "address": "0x4f0324",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x4f0326",
            "instruction": "subs r3, r3, r0"
          },
          {
            "address": "0x4f0328",
            "instruction": "rsbs r0, r3, #0"
          },
          {
            "address": "0x4f032a",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f032c",
            "instruction": "adc.w r0, r0, r3"
          },
          {
            "address": "0x4f0330",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x4f0316",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f0316",
            "instruction": "ldr r0, [r0]"
          },
          {
            "address": "0x4f0318",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x4f031a",
            "instruction": "adds r0, #0x10"
          },
          {
            "address": "0x4f031c",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f031e",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x4f034e",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f034e",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x4f0350",
            "instruction": "mov r0, r1"
          },
          {
            "address": "0x4f0352",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f0354",
            "instruction": "mov r1, r2"
          },
          {
            "address": "0x4f0356",
            "instruction": "pop.w {r7, lr}"
          },
          {
            "address": "0x4f035a",
            "instruction": "b.w #0x460836",
            "target": "0x460836",
            "symbols": [],
            "edge": "unfollowed_branch"
          }
        ]
      },
      {
        "entry": "0x4f0332",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f0332",
            "instruction": "push {r4, r5, r7, lr}"
          },
          {
            "address": "0x4f0334",
            "instruction": "mov r5, r2"
          },
          {
            "address": "0x4f0336",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f0338",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x4f033a",
            "instruction": "blx #0x19791c",
            "target": "0x19791c",
            "symbols": [],
            "relocation": "_ZNSsC1ERKSs"
          },
          {
            "address": "0x4f033e",
            "instruction": "ldr r3, [r5]"
          },
          {
            "address": "0x4f0340",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f0342",
            "instruction": "str r3, [r4, #4]"
          },
          {
            "address": "0x4f0344",
            "instruction": "pop {r4, r5, r7, pc}"
          }
        ]
      },
      {
        "entry": "0x4f0a2c",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f0a2c",
            "instruction": "push {r4, r5, r7, lr}"
          },
          {
            "address": "0x4f0a2e",
            "instruction": "sub sp, #0x10"
          },
          {
            "address": "0x4f0a30",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f0a32",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x4f0a34",
            "instruction": "mov r5, r2"
          },
          {
            "address": "0x4f0a36",
            "instruction": "str r1, [r7, #4]"
          },
          {
            "address": "0x4f0a38",
            "instruction": "add.w r0, r7, #0xc"
          },
          {
            "address": "0x4f0a3c",
            "instruction": "adds r1, r7, #4"
          },
          {
            "address": "0x4f0a3e",
            "instruction": "bl #0x4f035e",
            "target": "0x4f035e",
            "symbols": []
          },
          {
            "address": "0x4f0a42",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f0a44",
            "instruction": "ldr r1, [r7, #0xc]"
          },
          {
            "address": "0x4f0a46",
            "instruction": "mov r2, r5"
          },
          {
            "address": "0x4f0a48",
            "instruction": "bl #0x4f08b2",
            "target": "0x4f08b2",
            "symbols": []
          },
          {
            "address": "0x4f0a4c",
            "instruction": "add.w r7, r7, #0x10"
          },
          {
            "address": "0x4f0a50",
            "instruction": "mov sp, r7"
          },
          {
            "address": "0x4f0a52",
            "instruction": "pop {r4, r5, r7, pc}"
          }
        ]
      },
      {
        "entry": "0x4f0308",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4f0308",
            "instruction": "push {r3, r4, r7, lr}"
          },
          {
            "address": "0x4f030a",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x4f030c",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f030e",
            "instruction": "blx #0x194068",
            "target": "0x194068",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x4f0312",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f0314",
            "instruction": "pop {r3, r4, r7, pc}"
          }
        ]
      }
    ],
    "pending_entries": []
  },
  "A7S": {
    "callback_pointer": "0x393efd",
    "resolver_seed": "0x37f70c",
    "traces": [
      {
        "entry": "0x393efc",
        "thumb": true,
        "depth": 0,
        "symbols": [],
        "instructions": [
          {
            "address": "0x393efc",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x393efe",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x393f00",
            "instruction": "pop.w {r7, lr}"
          },
          {
            "address": "0x393f04",
            "instruction": "b.w #0x37f70c",
            "target": "0x37f70c",
            "symbols": [],
            "edge": "out_of_window_branch"
          }
        ]
      },
      {
        "entry": "0x37f70c",
        "thumb": true,
        "depth": 0,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37f70c",
            "instruction": "push {r4, r5, r6, r7, lr}"
          },
          {
            "address": "0x37f70e",
            "instruction": "sub sp, #0x94"
          },
          {
            "address": "0x37f710",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x37f712",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37f714",
            "instruction": "mov r6, r1"
          },
          {
            "address": "0x37f716",
            "instruction": "ldrb r3, [r0]"
          },
          {
            "address": "0x37f718",
            "instruction": "cmp r3, #0x40"
          },
          {
            "address": "0x37f71a",
            "instruction": "beq #0x37f7b0",
            "target": "0x37f7b0",
            "symbols": []
          },
          {
            "address": "0x37f71c",
            "instruction": "add.w r0, r7, #0x80"
          },
          {
            "address": "0x37f720",
            "instruction": "mov r1, r4"
          },
          {
            "address": "0x37f722",
            "instruction": "add.w r2, r7, #0x8c"
          },
          {
            "address": "0x37f726",
            "instruction": "blx #0xe5b80",
            "target": "0xe5b80",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x37f72a",
            "instruction": "bl #0x37ee48",
            "target": "0x37ee48",
            "symbols": []
          },
          {
            "address": "0x37f72e",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x37f730",
            "instruction": "add.w r1, r7, #0x80"
          },
          {
            "address": "0x37f734",
            "instruction": "add.w r0, r7, #0x7c"
          },
          {
            "address": "0x37f738",
            "instruction": "blx #0xe4c18",
            "target": "0xe4c18",
            "symbols": [],
            "relocation": "_ZNSsC1ERKSs"
          },
          {
            "address": "0x37f73c",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37f73e",
            "instruction": "add.w r1, r7, #0x7c"
          },
          {
            "address": "0x37f742",
            "instruction": "add.w r2, r7, #0x68"
          },
          {
            "address": "0x37f746",
            "instruction": "adds r3, r7, #4"
          },
          {
            "address": "0x37f748",
            "instruction": "bl #0x37ec6c",
            "target": "0x37ec6c",
            "symbols": []
          },
          {
            "address": "0x37f74c",
            "instruction": "add.w r0, r7, #0x7c"
          },
          {
            "address": "0x37f750",
            "instruction": "blx #0xe2268",
            "target": "0xe2268",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x37f754",
            "instruction": "add.w r0, r7, #0x78"
          },
          {
            "address": "0x37f758",
            "instruction": "add.w r1, r7, #0x68"
          },
          {
            "address": "0x37f75c",
            "instruction": "add.w r2, r7, #0x88"
          },
          {
            "address": "0x37f760",
            "instruction": "blx #0xe5b80",
            "target": "0xe5b80",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x37f764",
            "instruction": "adds r0, r4, #4"
          },
          {
            "address": "0x37f766",
            "instruction": "add.w r1, r7, #0x78"
          },
          {
            "address": "0x37f76a",
            "instruction": "bl #0x37f434",
            "target": "0x37f434",
            "symbols": []
          },
          {
            "address": "0x37f76e",
            "instruction": "ldr r5, [r0]"
          },
          {
            "address": "0x37f770",
            "instruction": "add.w r0, r7, #0x78"
          },
          {
            "address": "0x37f774",
            "instruction": "blx #0xe2268",
            "target": "0xe2268",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x37f778",
            "instruction": "cbz r5, #0x37f7a2"
          },
          {
            "address": "0x37f77a",
            "instruction": "ldr r3, [r5]"
          },
          {
            "address": "0x37f77c",
            "instruction": "add.w r0, r7, #0x74"
          },
          {
            "address": "0x37f780",
            "instruction": "adds r1, r7, #4"
          },
          {
            "address": "0x37f782",
            "instruction": "add.w r2, r7, #0x84"
          },
          {
            "address": "0x37f786",
            "instruction": "ldr r4, [r3, #8]"
          },
          {
            "address": "0x37f788",
            "instruction": "blx #0xe5b80",
            "target": "0xe5b80",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x37f78c",
            "instruction": "mov r0, r5"
          },
          {
            "address": "0x37f78e",
            "instruction": "add.w r1, r7, #0x74"
          },
          {
            "address": "0x37f792",
            "instruction": "mov r2, r6"
          },
          {
            "address": "0x37f794",
            "instruction": "blx r4"
          },
          {
            "address": "0x37f796",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x37f798",
            "instruction": "add.w r0, r7, #0x74"
          },
          {
            "address": "0x37f79c",
            "instruction": "blx #0xe2268",
            "target": "0xe2268",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x37f7a0",
            "instruction": "b #0x37f7a6",
            "target": "0x37f7a6",
            "symbols": []
          },
          {
            "address": "0x37f7b0",
            "instruction": "blx #0xe33fc",
            "target": "0xe33fc",
            "symbols": [],
            "relocation": "_ZN11IdGenerator3GetEPKc"
          },
          {
            "address": "0x37f7b4",
            "instruction": "ldrb r3, [r4, #1]"
          },
          {
            "address": "0x37f7b6",
            "instruction": "cmp r3, #0x4d"
          },
          {
            "address": "0x37f7b8",
            "instruction": "mov r1, r0"
          },
          {
            "address": "0x37f7ba",
            "instruction": "bne #0x37f7c2",
            "target": "0x37f7c2",
            "symbols": []
          },
          {
            "address": "0x37f7bc",
            "instruction": "mov.w r0, #0x12000000"
          },
          {
            "address": "0x37f7c0",
            "instruction": "b #0x37f7ca",
            "target": "0x37f7ca",
            "symbols": []
          },
          {
            "address": "0x37f7a6",
            "instruction": "add.w r0, r7, #0x80"
          },
          {
            "address": "0x37f7aa",
            "instruction": "blx #0xe2268",
            "target": "0xe2268",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x37f7ae",
            "instruction": "b #0x37f7d8",
            "target": "0x37f7d8",
            "symbols": []
          },
          {
            "address": "0x37f7c2",
            "instruction": "cmp r3, #0x56"
          },
          {
            "address": "0x37f7c4",
            "instruction": "bne #0x37f7d4",
            "target": "0x37f7d4",
            "symbols": []
          },
          {
            "address": "0x37f7c6",
            "instruction": "mov.w r0, #0x13000000"
          },
          {
            "address": "0x37f7ca",
            "instruction": "mov r2, r6"
          },
          {
            "address": "0x37f7cc",
            "instruction": "bl #0x30023c",
            "target": "0x30023c",
            "symbols": []
          },
          {
            "address": "0x37f7d0",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x37f7d2",
            "instruction": "b #0x37f7d8",
            "target": "0x37f7d8",
            "symbols": []
          },
          {
            "address": "0x37f7d8",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37f7da",
            "instruction": "add.w r7, r7, #0x94"
          },
          {
            "address": "0x37f7de",
            "instruction": "mov sp, r7"
          },
          {
            "address": "0x37f7e0",
            "instruction": "pop {r4, r5, r6, r7, pc}"
          },
          {
            "address": "0x37f7d4",
            "instruction": "mov.w r4, #-1"
          }
        ]
      },
      {
        "entry": "0x37ee48",
        "thumb": true,
        "depth": 1,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37ee48",
            "instruction": "ldr r0, [pc, #0x48]",
            "literal_address": "0x37ee94",
            "literal": "0xbfa0b0"
          },
          {
            "address": "0x37ee4a",
            "instruction": "push {r3, r4, r7, lr}"
          },
          {
            "address": "0x37ee4c",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x37ee4e",
            "instruction": "ldr r4, [pc, #0x48]",
            "literal_address": "0x37ee98",
            "literal": "0xb7c2b8"
          },
          {
            "address": "0x37ee50",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37ee52",
            "instruction": "ldr r3, [r0]"
          },
          {
            "address": "0x37ee54",
            "instruction": "add r4, pc"
          },
          {
            "address": "0x37ee56",
            "instruction": "tst.w r3, #1"
          },
          {
            "address": "0x37ee5a",
            "instruction": "bne #0x37ee82",
            "target": "0x37ee82",
            "symbols": []
          },
          {
            "address": "0x37ee5c",
            "instruction": "blx #0xe0b58",
            "target": "0xe0b58",
            "symbols": [],
            "relocation": "__cxa_guard_acquire"
          },
          {
            "address": "0x37ee60",
            "instruction": "cbz r0, #0x37ee82"
          },
          {
            "address": "0x37ee62",
            "instruction": "ldr r0, [pc, #0x38]",
            "literal_address": "0x37ee9c",
            "literal": "0xbfa07c"
          },
          {
            "address": "0x37ee64",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x37ee66",
            "instruction": "bl #0x37ee24",
            "target": "0x37ee24",
            "symbols": []
          },
          {
            "address": "0x37ee6a",
            "instruction": "ldr r0, [pc, #0x34]",
            "literal_address": "0x37eea0",
            "literal": "0xbfa090"
          },
          {
            "address": "0x37ee6c",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x37ee6e",
            "instruction": "blx #0xe5dec",
            "target": "0xe5dec",
            "symbols": [],
            "relocation": "__cxa_guard_release"
          },
          {
            "address": "0x37ee72",
            "instruction": "ldr r3, [pc, #0x30]",
            "literal_address": "0x37eea4",
            "literal": "0x55b0"
          },
          {
            "address": "0x37ee74",
            "instruction": "ldr r0, [pc, #0x30]",
            "literal_address": "0x37eea8",
            "literal": "0xbfa068"
          },
          {
            "address": "0x37ee76",
            "instruction": "ldr r1, [r4, r3]"
          },
          {
            "address": "0x37ee78",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x37ee7a",
            "instruction": "ldr r3, [pc, #0x30]",
            "literal_address": "0x37eeac",
            "literal": "0x4e88"
          },
          {
            "address": "0x37ee7c",
            "instruction": "ldr r2, [r4, r3]"
          },
          {
            "address": "0x37ee7e",
            "instruction": "blx #0xe5e58",
            "target": "0xe5e58",
            "symbols": [],
            "relocation": "__aeabi_atexit"
          },
          {
            "address": "0x37ee82",
            "instruction": "ldr r0, [pc, #0x2c]",
            "literal_address": "0x37eeb0",
            "literal": "0xbfa05c"
          },
          {
            "address": "0x37ee84",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x37ee86",
            "instruction": "pop {r3, r4, r7, pc}"
          }
        ]
      },
      {
        "entry": "0x37ec6c",
        "thumb": true,
        "depth": 1,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37ec6c",
            "instruction": "push.w {r4, r5, r6, r7, r8, sb, sl, lr}"
          },
          {
            "address": "0x37ec70",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37ec72",
            "instruction": "ldr.w r8, [pc, #0x70]",
            "literal_address": "0x37ece4",
            "literal": "0x7ed114"
          },
          {
            "address": "0x37ec76",
            "instruction": "mov r4, r1"
          },
          {
            "address": "0x37ec78",
            "instruction": "mov r6, r2"
          },
          {
            "address": "0x37ec7a",
            "instruction": "mov r5, r3"
          },
          {
            "address": "0x37ec7c",
            "instruction": "add r8, pc"
          },
          {
            "address": "0x37ec7e",
            "instruction": "mov r0, r8"
          },
          {
            "address": "0x37ec80",
            "instruction": "bl #0x365690",
            "target": "0x365690",
            "symbols": []
          },
          {
            "address": "0x37ec84",
            "instruction": "mov r1, r8"
          },
          {
            "address": "0x37ec86",
            "instruction": "movs r2, #0"
          },
          {
            "address": "0x37ec88",
            "instruction": "mov r3, r0"
          },
          {
            "address": "0x37ec8a",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37ec8c",
            "instruction": "blx #0xe5cac",
            "target": "0xe5cac",
            "symbols": [],
            "relocation": "_ZNKSs13find_first_ofEPKcjj"
          },
          {
            "address": "0x37ec90",
            "instruction": "mov r8, r0"
          },
          {
            "address": "0x37ec92",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37ec94",
            "instruction": "blx #0xe1288",
            "target": "0xe1288",
            "symbols": [],
            "relocation": "_ZNKSs4sizeEv"
          },
          {
            "address": "0x37ec98",
            "instruction": "subs r0, #1"
          },
          {
            "address": "0x37ec9a",
            "instruction": "rsb sl, r8, r0"
          },
          {
            "address": "0x37ec9e",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37eca0",
            "instruction": "blx #0xe1d30",
            "target": "0xe1d30",
            "symbols": [],
            "relocation": "_ZNKSs5c_strEv"
          },
          {
            "address": "0x37eca4",
            "instruction": "cmp.w r8, #9"
          },
          {
            "address": "0x37eca8",
            "instruction": "ite lt"
          },
          {
            "address": "0x37ecaa",
            "instruction": "mov r4, r8"
          },
          {
            "address": "0x37ecac",
            "instruction": "movs r4, #9"
          },
          {
            "address": "0x37ecae",
            "instruction": "mov r2, r4"
          },
          {
            "address": "0x37ecb0",
            "instruction": "cmp.w sl, #0x63"
          },
          {
            "address": "0x37ecb4",
            "instruction": "it ge"
          },
          {
            "address": "0x37ecb6",
            "instruction": "mov.w sl, #0x63"
          },
          {
            "address": "0x37ecba",
            "instruction": "mov.w r8, #0"
          },
          {
            "address": "0x37ecbe",
            "instruction": "mov sb, r0"
          },
          {
            "address": "0x37ecc0",
            "instruction": "mov r0, r6"
          },
          {
            "address": "0x37ecc2",
            "instruction": "mov r1, sb"
          },
          {
            "address": "0x37ecc4",
            "instruction": "blx #0xe3dc4",
            "target": "0xe3dc4",
            "symbols": [],
            "relocation": "memcpy"
          },
          {
            "address": "0x37ecc8",
            "instruction": "adds r1, r4, #1"
          },
          {
            "address": "0x37ecca",
            "instruction": "strb.w r8, [r6, r4]"
          },
          {
            "address": "0x37ecce",
            "instruction": "mov r0, r5"
          },
          {
            "address": "0x37ecd0",
            "instruction": "add r1, sb"
          },
          {
            "address": "0x37ecd2",
            "instruction": "mov r2, sl"
          },
          {
            "address": "0x37ecd4",
            "instruction": "blx #0xe3dc4",
            "target": "0xe3dc4",
            "symbols": [],
            "relocation": "memcpy"
          },
          {
            "address": "0x37ecd8",
            "instruction": "strb.w r8, [r5, sl]"
          },
          {
            "address": "0x37ecdc",
            "instruction": "movs r0, #1"
          },
          {
            "address": "0x37ecde",
            "instruction": "pop.w {r4, r5, r6, r7, r8, sb, sl, pc}"
          }
        ]
      },
      {
        "entry": "0x37f434",
        "thumb": true,
        "depth": 1,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37f434",
            "instruction": "push {r4, r5, r7, lr}"
          },
          {
            "address": "0x37f436",
            "instruction": "sub sp, #0x18"
          },
          {
            "address": "0x37f438",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37f43a",
            "instruction": "mov r5, r1"
          },
          {
            "address": "0x37f43c",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x37f43e",
            "instruction": "bl #0x37f082",
            "target": "0x37f082",
            "symbols": []
          },
          {
            "address": "0x37f442",
            "instruction": "str r0, [r7, #0x10]"
          },
          {
            "address": "0x37f444",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37f446",
            "instruction": "bl #0x37ed80",
            "target": "0x37ed80",
            "symbols": []
          },
          {
            "address": "0x37f44a",
            "instruction": "add.w r1, r7, #0xc"
          },
          {
            "address": "0x37f44e",
            "instruction": "str r0, [r7, #0xc]"
          },
          {
            "address": "0x37f450",
            "instruction": "add.w r0, r7, #0x10"
          },
          {
            "address": "0x37f454",
            "instruction": "bl #0x37ed00",
            "target": "0x37ed00",
            "symbols": []
          },
          {
            "address": "0x37f458",
            "instruction": "cbnz r0, #0x37f470"
          },
          {
            "address": "0x37f45a",
            "instruction": "add.w r0, r7, #0x10"
          },
          {
            "address": "0x37f45e",
            "instruction": "bl #0x37ecf6",
            "target": "0x37ecf6",
            "symbols": []
          },
          {
            "address": "0x37f462",
            "instruction": "mov r1, r5"
          },
          {
            "address": "0x37f464",
            "instruction": "mov r2, r0"
          },
          {
            "address": "0x37f466",
            "instruction": "add.w r0, r7, #0x14"
          },
          {
            "address": "0x37f46a",
            "instruction": "bl #0x37ed2e",
            "target": "0x37ed2e",
            "symbols": []
          },
          {
            "address": "0x37f46e",
            "instruction": "cbz r0, #0x37f492"
          },
          {
            "address": "0x37f470",
            "instruction": "mov r1, r5"
          },
          {
            "address": "0x37f472",
            "instruction": "add.w r2, r7, #8"
          },
          {
            "address": "0x37f476",
            "instruction": "mov r0, r7"
          },
          {
            "address": "0x37f478",
            "instruction": "movs r3, #0"
          },
          {
            "address": "0x37f47a",
            "instruction": "str r3, [r7, #8]"
          },
          {
            "address": "0x37f47c",
            "instruction": "bl #0x37ed12",
            "target": "0x37ed12",
            "symbols": []
          },
          {
            "address": "0x37f480",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37f482",
            "instruction": "ldr r1, [r7, #0x10]"
          },
          {
            "address": "0x37f484",
            "instruction": "mov r2, r7"
          },
          {
            "address": "0x37f486",
            "instruction": "bl #0x37f40c",
            "target": "0x37f40c",
            "symbols": []
          },
          {
            "address": "0x37f48a",
            "instruction": "str r0, [r7, #0x10]"
          },
          {
            "address": "0x37f48c",
            "instruction": "mov r0, r7"
          },
          {
            "address": "0x37f48e",
            "instruction": "bl #0x37ece8",
            "target": "0x37ece8",
            "symbols": []
          },
          {
            "address": "0x37f492",
            "instruction": "add.w r0, r7, #0x10"
          },
          {
            "address": "0x37f496",
            "instruction": "bl #0x37ecf6",
            "target": "0x37ecf6",
            "symbols": []
          },
          {
            "address": "0x37f49a",
            "instruction": "adds r0, #4"
          },
          {
            "address": "0x37f49c",
            "instruction": "add.w r7, r7, #0x18"
          },
          {
            "address": "0x37f4a0",
            "instruction": "mov sp, r7"
          },
          {
            "address": "0x37f4a2",
            "instruction": "pop {r4, r5, r7, pc}"
          }
        ]
      },
      {
        "entry": "0x30023c",
        "thumb": true,
        "depth": 1,
        "symbols": [],
        "instructions": [
          {
            "address": "0x30023c",
            "instruction": "mov r3, r0"
          },
          {
            "address": "0x30023e",
            "instruction": "bic r0, r2, #0xfe0"
          },
          {
            "address": "0x300242",
            "instruction": "bic r0, r0, #0x1f"
          },
          {
            "address": "0x300246",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x300248",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x30024a",
            "instruction": "cbnz r0, #0x300252"
          },
          {
            "address": "0x30024c",
            "instruction": "lsls r1, r1, #0xc"
          },
          {
            "address": "0x30024e",
            "instruction": "adds r2, r2, r1"
          },
          {
            "address": "0x300250",
            "instruction": "adds r2, r2, r3"
          },
          {
            "address": "0x300252",
            "instruction": "mov r0, r2"
          },
          {
            "address": "0x300254",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x37ee24",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37ee24",
            "instruction": "push {r3, r4, r7, lr}"
          },
          {
            "address": "0x37ee26",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x37ee28",
            "instruction": "ldr r3, [pc, #0x14]",
            "literal_address": "0x37ee40",
            "literal": "0xb7c2de"
          },
          {
            "address": "0x37ee2a",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37ee2c",
            "instruction": "ldr r2, [pc, #0x14]",
            "literal_address": "0x37ee44",
            "literal": "0x2e3c"
          },
          {
            "address": "0x37ee2e",
            "instruction": "add r3, pc"
          },
          {
            "address": "0x37ee30",
            "instruction": "ldr r3, [r3, r2]"
          },
          {
            "address": "0x37ee32",
            "instruction": "adds r3, #8"
          },
          {
            "address": "0x37ee34",
            "instruction": "str r3, [r0], #4"
          },
          {
            "address": "0x37ee38",
            "instruction": "bl #0x37ee14",
            "target": "0x37ee14",
            "symbols": []
          },
          {
            "address": "0x37ee3c",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37ee3e",
            "instruction": "pop {r3, r4, r7, pc}"
          }
        ]
      },
      {
        "entry": "0x365690",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x365690",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x365692",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x365694",
            "instruction": "pop.w {r7, lr}"
          },
          {
            "address": "0x365698",
            "instruction": "b.w #0xe0b94",
            "target": "0xe0b94",
            "symbols": [],
            "relocation": "strlen"
          }
        ]
      },
      {
        "entry": "0x37f082",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37f082",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x37f084",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37f086",
            "instruction": "bl #0x37f060",
            "target": "0x37f060",
            "symbols": []
          },
          {
            "address": "0x37f08a",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x37ed80",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37ed80",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x37ed82",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37ed84",
            "instruction": "bl #0x37ed68",
            "target": "0x37ed68",
            "symbols": []
          },
          {
            "address": "0x37ed88",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x37ed00",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37ed00",
            "instruction": "ldr r3, [r0]"
          },
          {
            "address": "0x37ed02",
            "instruction": "ldr r0, [r1]"
          },
          {
            "address": "0x37ed04",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x37ed06",
            "instruction": "subs r3, r3, r0"
          },
          {
            "address": "0x37ed08",
            "instruction": "rsbs r0, r3, #0"
          },
          {
            "address": "0x37ed0a",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37ed0c",
            "instruction": "adc.w r0, r0, r3"
          },
          {
            "address": "0x37ed10",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x37ecf6",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37ecf6",
            "instruction": "ldr r0, [r0]"
          },
          {
            "address": "0x37ecf8",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x37ecfa",
            "instruction": "adds r0, #0x10"
          },
          {
            "address": "0x37ecfc",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37ecfe",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x37ed2e",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37ed2e",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x37ed30",
            "instruction": "mov r0, r1"
          },
          {
            "address": "0x37ed32",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37ed34",
            "instruction": "mov r1, r2"
          },
          {
            "address": "0x37ed36",
            "instruction": "pop.w {r7, lr}"
          },
          {
            "address": "0x37ed3a",
            "instruction": "b.w #0x30822a",
            "target": "0x30822a",
            "symbols": [],
            "edge": "unfollowed_branch"
          }
        ]
      },
      {
        "entry": "0x37ed12",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37ed12",
            "instruction": "push {r4, r5, r7, lr}"
          },
          {
            "address": "0x37ed14",
            "instruction": "mov r5, r2"
          },
          {
            "address": "0x37ed16",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37ed18",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x37ed1a",
            "instruction": "blx #0xe4c18",
            "target": "0xe4c18",
            "symbols": [],
            "relocation": "_ZNSsC1ERKSs"
          },
          {
            "address": "0x37ed1e",
            "instruction": "ldr r3, [r5]"
          },
          {
            "address": "0x37ed20",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37ed22",
            "instruction": "str r3, [r4, #4]"
          },
          {
            "address": "0x37ed24",
            "instruction": "pop {r4, r5, r7, pc}"
          }
        ]
      },
      {
        "entry": "0x37f40c",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37f40c",
            "instruction": "push {r4, r5, r7, lr}"
          },
          {
            "address": "0x37f40e",
            "instruction": "sub sp, #0x10"
          },
          {
            "address": "0x37f410",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37f412",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x37f414",
            "instruction": "mov r5, r2"
          },
          {
            "address": "0x37f416",
            "instruction": "str r1, [r7, #4]"
          },
          {
            "address": "0x37f418",
            "instruction": "add.w r0, r7, #0xc"
          },
          {
            "address": "0x37f41c",
            "instruction": "adds r1, r7, #4"
          },
          {
            "address": "0x37f41e",
            "instruction": "bl #0x37ed3e",
            "target": "0x37ed3e",
            "symbols": []
          },
          {
            "address": "0x37f422",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37f424",
            "instruction": "ldr r1, [r7, #0xc]"
          },
          {
            "address": "0x37f426",
            "instruction": "mov r2, r5"
          },
          {
            "address": "0x37f428",
            "instruction": "bl #0x37f292",
            "target": "0x37f292",
            "symbols": []
          },
          {
            "address": "0x37f42c",
            "instruction": "add.w r7, r7, #0x10"
          },
          {
            "address": "0x37f430",
            "instruction": "mov sp, r7"
          },
          {
            "address": "0x37f432",
            "instruction": "pop {r4, r5, r7, pc}"
          }
        ]
      },
      {
        "entry": "0x37ece8",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x37ece8",
            "instruction": "push {r3, r4, r7, lr}"
          },
          {
            "address": "0x37ecea",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x37ecec",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37ecee",
            "instruction": "blx #0xe2268",
            "target": "0xe2268",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x37ecf2",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37ecf4",
            "instruction": "pop {r3, r4, r7, pc}"
          }
        ]
      }
    ],
    "pending_entries": []
  }
}
```
