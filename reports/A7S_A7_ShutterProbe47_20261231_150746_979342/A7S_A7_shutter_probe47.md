# Probe 47 — model ID decoder and shutter event candidates
Trace IdGenerator and composition helpers; search conditional candidate event words 0x1200F05B and 0x1200F06C and named shutter functions including front curtain controls. Raw words are not proof of registration; absent words do not exclude computed IDs. Both libObj and ScalarDaemon identities verified; other hashes recorded. Bounded static analysis only.
```json
{
  "A7": {
    "id_generator": "0x4f0c1c",
    "composer": "0x44d5f8",
    "callback_pointer": "0x505575",
    "resolver_seed": "0x4f0d2c",
    "traces": [
      {
        "entry": "0x4f0c1c",
        "thumb": true,
        "depth": 0,
        "symbols": [
          "_ZN11IdGenerator3GetEPKc"
        ],
        "instructions": [
          {
            "address": "0x4f0c1c",
            "instruction": "push {r4, r5, r7, lr}"
          },
          {
            "address": "0x4f0c1e",
            "instruction": "sub sp, #0x90"
          },
          {
            "address": "0x4f0c20",
            "instruction": "mov r5, r0"
          },
          {
            "address": "0x4f0c22",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4f0c24",
            "instruction": "ldrb r3, [r0]"
          },
          {
            "address": "0x4f0c26",
            "instruction": "cmp r3, #0x40"
          },
          {
            "address": "0x4f0c28",
            "instruction": "beq #0x4f0cba",
            "target": "0x4f0cba",
            "symbols": []
          },
          {
            "address": "0x4f0c2a",
            "instruction": "bl #0x4f0468",
            "target": "0x4f0468",
            "symbols": []
          },
          {
            "address": "0x4f0c2e",
            "instruction": "mov r1, r5"
          },
          {
            "address": "0x4f0c30",
            "instruction": "add.w r2, r7, #0x8c"
          },
          {
            "address": "0x4f0c34",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x4f0c36",
            "instruction": "add.w r0, r7, #0x80"
          },
          {
            "address": "0x4f0c3a",
            "instruction": "blx #0x198ee0",
            "target": "0x198ee0",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x4f0c3e",
            "instruction": "add.w r0, r7, #0x7c"
          },
          {
            "address": "0x4f0c42",
            "instruction": "add.w r1, r7, #0x80"
          },
          {
            "address": "0x4f0c46",
            "instruction": "blx #0x19791c",
            "target": "0x19791c",
            "symbols": [],
            "relocation": "_ZNSsC1ERKSs"
          },
          {
            "address": "0x4f0c4a",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f0c4c",
            "instruction": "add.w r1, r7, #0x7c"
          },
          {
            "address": "0x4f0c50",
            "instruction": "add.w r2, r7, #0x68"
          },
          {
            "address": "0x4f0c54",
            "instruction": "adds r3, r7, #4"
          },
          {
            "address": "0x4f0c56",
            "instruction": "bl #0x4f028c",
            "target": "0x4f028c",
            "symbols": []
          },
          {
            "address": "0x4f0c5a",
            "instruction": "add.w r0, r7, #0x7c"
          },
          {
            "address": "0x4f0c5e",
            "instruction": "blx #0x194068",
            "target": "0x194068",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x4f0c62",
            "instruction": "add.w r0, r7, #0x78"
          },
          {
            "address": "0x4f0c66",
            "instruction": "add.w r1, r7, #0x68"
          },
          {
            "address": "0x4f0c6a",
            "instruction": "add.w r2, r7, #0x88"
          },
          {
            "address": "0x4f0c6e",
            "instruction": "blx #0x198ee0",
            "target": "0x198ee0",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x4f0c72",
            "instruction": "adds r0, r4, #4"
          },
          {
            "address": "0x4f0c74",
            "instruction": "add.w r1, r7, #0x78"
          },
          {
            "address": "0x4f0c78",
            "instruction": "bl #0x4f0a54",
            "target": "0x4f0a54",
            "symbols": []
          },
          {
            "address": "0x4f0c7c",
            "instruction": "ldr r4, [r0]"
          },
          {
            "address": "0x4f0c7e",
            "instruction": "add.w r0, r7, #0x78"
          },
          {
            "address": "0x4f0c82",
            "instruction": "blx #0x194068",
            "target": "0x194068",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x4f0c86",
            "instruction": "cbz r4, #0x4f0cac"
          },
          {
            "address": "0x4f0c88",
            "instruction": "add.w r0, r7, #0x74"
          },
          {
            "address": "0x4f0c8c",
            "instruction": "adds r1, r7, #4"
          },
          {
            "address": "0x4f0c8e",
            "instruction": "add.w r2, r7, #0x84"
          },
          {
            "address": "0x4f0c92",
            "instruction": "blx #0x198ee0",
            "target": "0x198ee0",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x4f0c96",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f0c98",
            "instruction": "add.w r1, r7, #0x74"
          },
          {
            "address": "0x4f0c9c",
            "instruction": "bl #0x4c6112",
            "target": "0x4c6112",
            "symbols": []
          },
          {
            "address": "0x4f0ca0",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x4f0ca2",
            "instruction": "add.w r0, r7, #0x74"
          },
          {
            "address": "0x4f0ca6",
            "instruction": "blx #0x194068",
            "target": "0x194068",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x4f0caa",
            "instruction": "b #0x4f0cb0",
            "target": "0x4f0cb0",
            "symbols": []
          },
          {
            "address": "0x4f0cba",
            "instruction": "ldr r1, [pc, #0x6c]",
            "literal_address": "0x4f0d28",
            "literal": "0xab6d00"
          },
          {
            "address": "0x4f0cbc",
            "instruction": "movs r2, #5"
          },
          {
            "address": "0x4f0cbe",
            "instruction": "add r1, pc"
          },
          {
            "address": "0x4f0cc0",
            "instruction": "blx #0x1952bc",
            "target": "0x1952bc",
            "symbols": [],
            "relocation": "strncmp"
          },
          {
            "address": "0x4f0cc4",
            "instruction": "cbz r0, #0x4f0cf4"
          },
          {
            "address": "0x4f0cc6",
            "instruction": "ldrb r4, [r5, #2]"
          },
          {
            "address": "0x4f0cc8",
            "instruction": "cmp r4, #0x40"
          },
          {
            "address": "0x4f0cca",
            "instruction": "bls #0x4f0cd0",
            "target": "0x4f0cd0",
            "symbols": []
          },
          {
            "address": "0x4f0ccc",
            "instruction": "subs r4, #0x37"
          },
          {
            "address": "0x4f0cce",
            "instruction": "b #0x4f0cd2",
            "target": "0x4f0cd2",
            "symbols": []
          },
          {
            "address": "0x4f0cb0",
            "instruction": "add.w r0, r7, #0x80"
          },
          {
            "address": "0x4f0cb4",
            "instruction": "blx #0x194068",
            "target": "0x194068",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x4f0cb8",
            "instruction": "b #0x4f0cf8",
            "target": "0x4f0cf8",
            "symbols": []
          },
          {
            "address": "0x4f0cd0",
            "instruction": "subs r4, #0x30"
          },
          {
            "address": "0x4f0cd2",
            "instruction": "ldrb r3, [r5, #3]"
          },
          {
            "address": "0x4f0cd4",
            "instruction": "lsls r4, r4, #8"
          },
          {
            "address": "0x4f0cd6",
            "instruction": "cmp r3, #0x40"
          },
          {
            "address": "0x4f0cd8",
            "instruction": "bls #0x4f0cde",
            "target": "0x4f0cde",
            "symbols": []
          },
          {
            "address": "0x4f0cda",
            "instruction": "subs r3, #0x37"
          },
          {
            "address": "0x4f0cdc",
            "instruction": "b #0x4f0ce0",
            "target": "0x4f0ce0",
            "symbols": []
          },
          {
            "address": "0x4f0cf8",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4f0cfa",
            "instruction": "add.w r7, r7, #0x90"
          },
          {
            "address": "0x4f0cfe",
            "instruction": "mov sp, r7"
          },
          {
            "address": "0x4f0d00",
            "instruction": "pop {r4, r5, r7, pc}"
          },
          {
            "address": "0x4f0cde",
            "instruction": "subs r3, #0x30"
          },
          {
            "address": "0x4f0ce0",
            "instruction": "lsls r2, r3, #4"
          },
          {
            "address": "0x4f0ce2",
            "instruction": "ldrb r3, [r5, #4]"
          },
          {
            "address": "0x4f0ce4",
            "instruction": "cmp r3, #0x40"
          },
          {
            "address": "0x4f0ce6",
            "instruction": "bls #0x4f0cec",
            "target": "0x4f0cec",
            "symbols": []
          },
          {
            "address": "0x4f0ce8",
            "instruction": "subs r3, #0x37"
          },
          {
            "address": "0x4f0cea",
            "instruction": "b #0x4f0cee",
            "target": "0x4f0cee",
            "symbols": []
          },
          {
            "address": "0x4f0cec",
            "instruction": "subs r3, #0x30"
          },
          {
            "address": "0x4f0cee",
            "instruction": "adds r4, r2, r4"
          },
          {
            "address": "0x4f0cf0",
            "instruction": "adds r4, r4, r3"
          },
          {
            "address": "0x4f0cf2",
            "instruction": "b #0x4f0cf8",
            "target": "0x4f0cf8",
            "symbols": []
          }
        ]
      },
      {
        "entry": "0x44d5f8",
        "thumb": true,
        "depth": 0,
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
        "entry": "0x4c6112",
        "thumb": true,
        "depth": 1,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4c6112",
            "instruction": "push {r4, r5, r7, lr}"
          },
          {
            "address": "0x4c6114",
            "instruction": "sub sp, #8"
          },
          {
            "address": "0x4c6116",
            "instruction": "adds r5, r0, #4"
          },
          {
            "address": "0x4c6118",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4c611a",
            "instruction": "ldr r4, [r0, #0x1c]"
          },
          {
            "address": "0x4c611c",
            "instruction": "mov r0, r5"
          },
          {
            "address": "0x4c611e",
            "instruction": "bl #0x4c6108",
            "target": "0x4c6108",
            "symbols": []
          },
          {
            "address": "0x4c6122",
            "instruction": "str r0, [r7, #4]"
          },
          {
            "address": "0x4c6124",
            "instruction": "mov r0, r5"
          },
          {
            "address": "0x4c6126",
            "instruction": "bl #0x46088c",
            "target": "0x46088c",
            "symbols": []
          },
          {
            "address": "0x4c612a",
            "instruction": "mov r1, r7"
          },
          {
            "address": "0x4c612c",
            "instruction": "str r0, [r7]"
          },
          {
            "address": "0x4c612e",
            "instruction": "adds r0, r7, #4"
          },
          {
            "address": "0x4c6130",
            "instruction": "bl #0x4c5b3a",
            "target": "0x4c5b3a",
            "symbols": []
          },
          {
            "address": "0x4c6134",
            "instruction": "cbz r0, #0x4c613e"
          },
          {
            "address": "0x4c6136",
            "instruction": "adds r0, r7, #4"
          },
          {
            "address": "0x4c6138",
            "instruction": "bl #0x4c5b4a",
            "target": "0x4c5b4a",
            "symbols": []
          },
          {
            "address": "0x4c613c",
            "instruction": "ldr r4, [r0, #4]"
          },
          {
            "address": "0x4c613e",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x4c6140",
            "instruction": "add.w r7, r7, #8"
          },
          {
            "address": "0x4c6144",
            "instruction": "mov sp, r7"
          },
          {
            "address": "0x4c6146",
            "instruction": "pop {r4, r5, r7, pc}"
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
      },
      {
        "entry": "0x4c6108",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4c6108",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x4c610a",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4c610c",
            "instruction": "bl #0x4c60ae",
            "target": "0x4c60ae",
            "symbols": []
          },
          {
            "address": "0x4c6110",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x46088c",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x46088c",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x46088e",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x460890",
            "instruction": "bl #0x460874",
            "target": "0x460874",
            "symbols": []
          },
          {
            "address": "0x460894",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x4c5b3a",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4c5b3a",
            "instruction": "ldr r3, [r0]"
          },
          {
            "address": "0x4c5b3c",
            "instruction": "ldr r0, [r1]"
          },
          {
            "address": "0x4c5b3e",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x4c5b40",
            "instruction": "subs r0, r3, r0"
          },
          {
            "address": "0x4c5b42",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4c5b44",
            "instruction": "it ne"
          },
          {
            "address": "0x4c5b46",
            "instruction": "movs r0, #1"
          },
          {
            "address": "0x4c5b48",
            "instruction": "pop {r7, pc}"
          }
        ]
      },
      {
        "entry": "0x4c5b4a",
        "thumb": true,
        "depth": 2,
        "symbols": [],
        "instructions": [
          {
            "address": "0x4c5b4a",
            "instruction": "ldr r0, [r0]"
          },
          {
            "address": "0x4c5b4c",
            "instruction": "push {r7, lr}"
          },
          {
            "address": "0x4c5b4e",
            "instruction": "adds r0, #0x10"
          },
          {
            "address": "0x4c5b50",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x4c5b52",
            "instruction": "pop {r7, pc}"
          }
        ]
      }
    ],
    "pending_entries": [],
    "modules": {
      "lib/libObj.so": {
        "sha256": "292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b",
        "candidate_event_words": [],
        "shutter_symbols": [
          {
            "name": "cmnViewSettingNodeRootCustomFrontCurtainShutter",
            "value": "0x0",
            "size": 0,
            "instructions": []
          }
        ]
      },
      "lib/libScalarDaemon.so": {
        "sha256": "58f28b1f0012a2b444e1d46a2f697412653e6388c66a17b4f5a9077cd29dd09f",
        "candidate_event_words": [],
        "shutter_symbols": []
      },
      "lib/cmn_view_processDataMgr.so": {
        "sha256": "398ebfcd934358281863e284eb403f35730f96c972bb80db1f76d0a7c7b9f55a",
        "candidate_event_words": [],
        "shutter_symbols": []
      },
      "bin/orb-server": {
        "sha256": "5a240961ee167a6c17f8d3d1e3c1306599971b499532b027d2388bd83e485c4f",
        "candidate_event_words": [],
        "shutter_symbols": []
      }
    }
  },
  "A7S": {
    "id_generator": "0x37f5fc",
    "composer": "0x30023c",
    "callback_pointer": "0x393efd",
    "resolver_seed": "0x37f70c",
    "traces": [
      {
        "entry": "0x37f5fc",
        "thumb": true,
        "depth": 0,
        "symbols": [
          "_ZN11IdGenerator3GetEPKc"
        ],
        "instructions": [
          {
            "address": "0x37f5fc",
            "instruction": "push {r4, r5, r7, lr}"
          },
          {
            "address": "0x37f5fe",
            "instruction": "sub sp, #0x90"
          },
          {
            "address": "0x37f600",
            "instruction": "mov r5, r0"
          },
          {
            "address": "0x37f602",
            "instruction": "add r7, sp, #0"
          },
          {
            "address": "0x37f604",
            "instruction": "ldrb r3, [r0]"
          },
          {
            "address": "0x37f606",
            "instruction": "cmp r3, #0x40"
          },
          {
            "address": "0x37f608",
            "instruction": "beq #0x37f69a",
            "target": "0x37f69a",
            "symbols": []
          },
          {
            "address": "0x37f60a",
            "instruction": "bl #0x37ee48",
            "target": "0x37ee48",
            "symbols": []
          },
          {
            "address": "0x37f60e",
            "instruction": "mov r1, r5"
          },
          {
            "address": "0x37f610",
            "instruction": "add.w r2, r7, #0x8c"
          },
          {
            "address": "0x37f614",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x37f616",
            "instruction": "add.w r0, r7, #0x80"
          },
          {
            "address": "0x37f61a",
            "instruction": "blx #0xe5b80",
            "target": "0xe5b80",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x37f61e",
            "instruction": "add.w r0, r7, #0x7c"
          },
          {
            "address": "0x37f622",
            "instruction": "add.w r1, r7, #0x80"
          },
          {
            "address": "0x37f626",
            "instruction": "blx #0xe4c18",
            "target": "0xe4c18",
            "symbols": [],
            "relocation": "_ZNSsC1ERKSs"
          },
          {
            "address": "0x37f62a",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37f62c",
            "instruction": "add.w r1, r7, #0x7c"
          },
          {
            "address": "0x37f630",
            "instruction": "add.w r2, r7, #0x68"
          },
          {
            "address": "0x37f634",
            "instruction": "adds r3, r7, #4"
          },
          {
            "address": "0x37f636",
            "instruction": "bl #0x37ec6c",
            "target": "0x37ec6c",
            "symbols": []
          },
          {
            "address": "0x37f63a",
            "instruction": "add.w r0, r7, #0x7c"
          },
          {
            "address": "0x37f63e",
            "instruction": "blx #0xe2268",
            "target": "0xe2268",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x37f642",
            "instruction": "add.w r0, r7, #0x78"
          },
          {
            "address": "0x37f646",
            "instruction": "add.w r1, r7, #0x68"
          },
          {
            "address": "0x37f64a",
            "instruction": "add.w r2, r7, #0x88"
          },
          {
            "address": "0x37f64e",
            "instruction": "blx #0xe5b80",
            "target": "0xe5b80",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x37f652",
            "instruction": "adds r0, r4, #4"
          },
          {
            "address": "0x37f654",
            "instruction": "add.w r1, r7, #0x78"
          },
          {
            "address": "0x37f658",
            "instruction": "bl #0x37f434",
            "target": "0x37f434",
            "symbols": []
          },
          {
            "address": "0x37f65c",
            "instruction": "ldr r4, [r0]"
          },
          {
            "address": "0x37f65e",
            "instruction": "add.w r0, r7, #0x78"
          },
          {
            "address": "0x37f662",
            "instruction": "blx #0xe2268",
            "target": "0xe2268",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x37f666",
            "instruction": "cbz r4, #0x37f68c"
          },
          {
            "address": "0x37f668",
            "instruction": "add.w r0, r7, #0x74"
          },
          {
            "address": "0x37f66c",
            "instruction": "adds r1, r7, #4"
          },
          {
            "address": "0x37f66e",
            "instruction": "add.w r2, r7, #0x84"
          },
          {
            "address": "0x37f672",
            "instruction": "blx #0xe5b80",
            "target": "0xe5b80",
            "symbols": [],
            "relocation": "_ZNSsC1EPKcRKSaIcE"
          },
          {
            "address": "0x37f676",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37f678",
            "instruction": "add.w r1, r7, #0x74"
          },
          {
            "address": "0x37f67c",
            "instruction": "blx #0xe0e2c",
            "target": "0xe0e2c",
            "symbols": [],
            "relocation": "_ZN7IdTable6findIdESs"
          },
          {
            "address": "0x37f680",
            "instruction": "mov r4, r0"
          },
          {
            "address": "0x37f682",
            "instruction": "add.w r0, r7, #0x74"
          },
          {
            "address": "0x37f686",
            "instruction": "blx #0xe2268",
            "target": "0xe2268",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x37f68a",
            "instruction": "b #0x37f690",
            "target": "0x37f690",
            "symbols": []
          },
          {
            "address": "0x37f69a",
            "instruction": "ldr r1, [pc, #0x6c]",
            "literal_address": "0x37f708",
            "literal": "0x83119c"
          },
          {
            "address": "0x37f69c",
            "instruction": "movs r2, #5"
          },
          {
            "address": "0x37f69e",
            "instruction": "add r1, pc"
          },
          {
            "address": "0x37f6a0",
            "instruction": "blx #0xe2ffc",
            "target": "0xe2ffc",
            "symbols": [],
            "relocation": "strncmp"
          },
          {
            "address": "0x37f6a4",
            "instruction": "cbz r0, #0x37f6d4"
          },
          {
            "address": "0x37f6a6",
            "instruction": "ldrb r4, [r5, #2]"
          },
          {
            "address": "0x37f6a8",
            "instruction": "cmp r4, #0x40"
          },
          {
            "address": "0x37f6aa",
            "instruction": "bls #0x37f6b0",
            "target": "0x37f6b0",
            "symbols": []
          },
          {
            "address": "0x37f6ac",
            "instruction": "subs r4, #0x37"
          },
          {
            "address": "0x37f6ae",
            "instruction": "b #0x37f6b2",
            "target": "0x37f6b2",
            "symbols": []
          },
          {
            "address": "0x37f690",
            "instruction": "add.w r0, r7, #0x80"
          },
          {
            "address": "0x37f694",
            "instruction": "blx #0xe2268",
            "target": "0xe2268",
            "symbols": [],
            "relocation": "_ZNSsD1Ev"
          },
          {
            "address": "0x37f698",
            "instruction": "b #0x37f6d8",
            "target": "0x37f6d8",
            "symbols": []
          },
          {
            "address": "0x37f6b0",
            "instruction": "subs r4, #0x30"
          },
          {
            "address": "0x37f6b2",
            "instruction": "ldrb r3, [r5, #3]"
          },
          {
            "address": "0x37f6b4",
            "instruction": "lsls r4, r4, #8"
          },
          {
            "address": "0x37f6b6",
            "instruction": "cmp r3, #0x40"
          },
          {
            "address": "0x37f6b8",
            "instruction": "bls #0x37f6be",
            "target": "0x37f6be",
            "symbols": []
          },
          {
            "address": "0x37f6ba",
            "instruction": "subs r3, #0x37"
          },
          {
            "address": "0x37f6bc",
            "instruction": "b #0x37f6c0",
            "target": "0x37f6c0",
            "symbols": []
          },
          {
            "address": "0x37f6d8",
            "instruction": "mov r0, r4"
          },
          {
            "address": "0x37f6da",
            "instruction": "add.w r7, r7, #0x90"
          },
          {
            "address": "0x37f6de",
            "instruction": "mov sp, r7"
          },
          {
            "address": "0x37f6e0",
            "instruction": "pop {r4, r5, r7, pc}"
          },
          {
            "address": "0x37f6be",
            "instruction": "subs r3, #0x30"
          },
          {
            "address": "0x37f6c0",
            "instruction": "lsls r2, r3, #4"
          },
          {
            "address": "0x37f6c2",
            "instruction": "ldrb r3, [r5, #4]"
          },
          {
            "address": "0x37f6c4",
            "instruction": "cmp r3, #0x40"
          },
          {
            "address": "0x37f6c6",
            "instruction": "bls #0x37f6cc",
            "target": "0x37f6cc",
            "symbols": []
          },
          {
            "address": "0x37f6c8",
            "instruction": "subs r3, #0x37"
          },
          {
            "address": "0x37f6ca",
            "instruction": "b #0x37f6ce",
            "target": "0x37f6ce",
            "symbols": []
          },
          {
            "address": "0x37f6cc",
            "instruction": "subs r3, #0x30"
          },
          {
            "address": "0x37f6ce",
            "instruction": "adds r4, r2, r4"
          },
          {
            "address": "0x37f6d0",
            "instruction": "adds r4, r4, r3"
          },
          {
            "address": "0x37f6d2",
            "instruction": "b #0x37f6d8",
            "target": "0x37f6d8",
            "symbols": []
          }
        ]
      },
      {
        "entry": "0x30023c",
        "thumb": true,
        "depth": 0,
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
    "pending_entries": [],
    "modules": {
      "lib/libObj.so": {
        "sha256": "084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65",
        "candidate_event_words": [],
        "shutter_symbols": []
      },
      "lib/libScalarDaemon.so": {
        "sha256": "9ec2744f6d502ac19e523b97acf94d85433964eb406b015376e29d8f598b9392",
        "candidate_event_words": [],
        "shutter_symbols": [
          {
            "name": "_ZN12SCALARDAEMON35CameraEventSilentShutterModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE",
            "value": "0x1019b9",
            "size": 126,
            "instructions": [
              {
                "address": "0x1019b8",
                "instruction": "push {r4, r5, r6, r7, lr}"
              },
              {
                "address": "0x1019ba",
                "instruction": "sub sp, #0xc"
              },
              {
                "address": "0x1019bc",
                "instruction": "mov r6, r0"
              },
              {
                "address": "0x1019be",
                "instruction": "mov r0, r1"
              },
              {
                "address": "0x1019c0",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x1019c2",
                "instruction": "mov r5, r1"
              },
              {
                "address": "0x1019c4",
                "instruction": "blx #0xe3734",
                "target": "0xe3734",
                "relocation": "_ZNSt4listIP13SDComMsgParamSaIS1_EE5clearEv"
              },
              {
                "address": "0x1019c8",
                "instruction": "cbz r6, #0x101a20"
              },
              {
                "address": "0x1019ca",
                "instruction": "mov r0, r6"
              },
              {
                "address": "0x1019cc",
                "instruction": "movs r4, #0"
              },
              {
                "address": "0x1019ce",
                "instruction": "str r4, [r7, #4]"
              },
              {
                "address": "0x1019d0",
                "instruction": "blx #0xdef24",
                "target": "0xdef24",
                "relocation": "_ZNK12SCALARDAEMON14ParameterEntry14getParameterIdEv"
              },
              {
                "address": "0x1019d4",
                "instruction": "movw r3, #0x1465"
              },
              {
                "address": "0x1019d8",
                "instruction": "cmp r0, r3"
              },
              {
                "address": "0x1019da",
                "instruction": "bne #0x101a22"
              },
              {
                "address": "0x1019dc",
                "instruction": "mov r0, r6"
              },
              {
                "address": "0x1019de",
                "instruction": "blx #0xe0598",
                "target": "0xe0598",
                "relocation": "_ZNK12SCALARDAEMON14ParameterEntry3getEv"
              },
              {
                "address": "0x1019e2",
                "instruction": "movw r1, #0x18d"
              },
              {
                "address": "0x1019e6",
                "instruction": "mov r2, r0"
              },
              {
                "address": "0x1019e8",
                "instruction": "adds r0, r7, #4"
              },
              {
                "address": "0x1019ea",
                "instruction": "blx #0xe7e38",
                "target": "0xe7e38",
                "relocation": "_ZN12SCALARDAEMON35CommandProcessorCameraGetParameters18getSDComParamValueERiN15ScalarDaemonMsg29MSG_PARAM_ID_CAMERA_PARAMETEREi"
              },
              {
                "address": "0x1019ee",
                "instruction": "mov r6, r0"
              },
              {
                "address": "0x1019f0",
                "instruction": "cbnz r0, #0x101a22"
              },
              {
                "address": "0x1019f2",
                "instruction": "movs r0, #0x10"
              },
              {
                "address": "0x1019f4",
                "instruction": "blx #0xde6f0",
                "target": "0xde6f0",
                "relocation": "_Znwj"
              },
              {
                "address": "0x1019f8",
                "instruction": "movw r1, #0x18d"
              },
              {
                "address": "0x1019fc",
                "instruction": "mov r2, r6"
              },
              {
                "address": "0x1019fe",
                "instruction": "mov r4, r0"
              },
              {
                "address": "0x101a00",
                "instruction": "blx #0xe5efc",
                "target": "0xe5efc",
                "relocation": "_ZN16SDComMsgIntParamC1Eti"
              },
              {
                "address": "0x101a04",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x101a06",
                "instruction": "ldr r1, [r7, #4]"
              },
              {
                "address": "0x101a08",
                "instruction": "blx #0xe47e0",
                "target": "0xe47e0",
                "relocation": "_ZN16SDComMsgIntParam7setDataEi"
              },
              {
                "address": "0x101a0c",
                "instruction": "add.w r1, r7, #8"
              },
              {
                "address": "0x101a10",
                "instruction": "mov r0, r5"
              },
              {
                "address": "0x101a12",
                "instruction": "str r4, [r1, #-0x8]!"
              },
              {
                "address": "0x101a16",
                "instruction": "mov r1, r7"
              },
              {
                "address": "0x101a18",
                "instruction": "blx #0xe84d4",
                "target": "0xe84d4",
                "relocation": "_ZNSt4listIP13SDComMsgParamSaIS1_EE9push_backERKS1_"
              },
              {
                "address": "0x101a1c",
                "instruction": "movs r4, #1"
              },
              {
                "address": "0x101a1e",
                "instruction": "b #0x101a22"
              },
              {
                "address": "0x101a20",
                "instruction": "mov r4, r6"
              },
              {
                "address": "0x101a22",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x101a24",
                "instruction": "add.w r7, r7, #0xc"
              },
              {
                "address": "0x101a28",
                "instruction": "mov sp, r7"
              },
              {
                "address": "0x101a2a",
                "instruction": "pop {r4, r5, r6, r7, pc}"
              },
              {
                "address": "0x101a2c",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x101a2e",
                "instruction": "blx #0xe336c",
                "target": "0xe336c",
                "relocation": "_ZdlPv"
              },
              {
                "address": "0x101a32",
                "instruction": "blx #0xe4104",
                "target": "0xe4104",
                "relocation": "__cxa_end_cleanup"
              }
            ]
          },
          {
            "name": "_ZN12SCALARDAEMON37CameraEventSilentShutterModeParamListE",
            "value": "0x197ea8",
            "size": 8,
            "instructions": []
          },
          {
            "name": "_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters19s_silentShutterModeE",
            "value": "0x1998a8",
            "size": 8,
            "instructions": []
          },
          {
            "name": "_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter20setSilentShutterModeEi",
            "value": "0xf74b5",
            "size": 70,
            "instructions": [
              {
                "address": "0xf74b4",
                "instruction": "push.w {r4, r5, r6, r7, r8, lr}"
              },
              {
                "address": "0xf74b8",
                "instruction": "mov r5, r0"
              },
              {
                "address": "0xf74ba",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0xf74bc",
                "instruction": "movs r0, #0x10"
              },
              {
                "address": "0xf74be",
                "instruction": "blx #0xde6f0",
                "target": "0xde6f0",
                "relocation": "_Znwj"
              },
              {
                "address": "0xf74c2",
                "instruction": "mov r4, r0"
              },
              {
                "address": "0xf74c4",
                "instruction": "blx #0xe12ec",
                "target": "0xe12ec",
                "relocation": "_ZN12SCALARDAEMON12SysParamListC1Ev"
              },
              {
                "address": "0xf74c8",
                "instruction": "movs r0, #0x10"
              },
              {
                "address": "0xf74ca",
                "instruction": "blx #0xde6f0",
                "target": "0xde6f0",
                "relocation": "_Znwj"
              },
              {
                "address": "0xf74ce",
                "instruction": "mov r1, r5"
              },
              {
                "address": "0xf74d0",
                "instruction": "mov r6, r0"
              },
              {
                "address": "0xf74d2",
                "instruction": "blx #0xe6b14",
                "target": "0xe6b14",
                "relocation": "_ZN9PrmNumberC1Ei"
              },
              {
                "address": "0xf74d6",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0xf74d8",
                "instruction": "mov r2, r6"
              },
              {
                "address": "0xf74da",
                "instruction": "movw r1, #0x291"
              },
              {
                "address": "0xf74de",
                "instruction": "blx #0xe76dc",
                "target": "0xe76dc",
                "relocation": "_ZN12SCALARDAEMON12SysParamList3addEmP9ParamBase"
              },
              {
                "address": "0xf74e2",
                "instruction": "movs r0, #3"
              },
              {
                "address": "0xf74e4",
                "instruction": "movs r1, #0x5b"
              },
              {
                "address": "0xf74e6",
                "instruction": "mov r2, r4"
              },
              {
                "address": "0xf74e8",
                "instruction": "pop.w {r4, r5, r6, r7, r8, lr}"
              },
              {
                "address": "0xf74ec",
                "instruction": "b.w #0xe3850"
              },
              {
                "address": "0xf74f0",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0xf74f2",
                "instruction": "blx #0xe336c",
                "target": "0xe336c",
                "relocation": "_ZdlPv"
              },
              {
                "address": "0xf74f6",
                "instruction": "blx #0xe4104",
                "target": "0xe4104",
                "relocation": "__cxa_end_cleanup"
              }
            ]
          }
        ]
      },
      "lib/cmn_view_processDataMgr.so": {
        "sha256": "0a748a0ee455068f02c214e18ea66d84aad43387a95d0d914c4367932fd0aed4",
        "candidate_event_words": [],
        "shutter_symbols": [
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutter12getProcessIdERi",
            "value": "0x9dd59",
            "size": 24,
            "instructions": [
              {
                "address": "0x9dd58",
                "instruction": "ldr r3, [r0, #8]"
              },
              {
                "address": "0x9dd5a",
                "instruction": "movw r2, #0x12b"
              },
              {
                "address": "0x9dd5e",
                "instruction": "push {r7, lr}"
              },
              {
                "address": "0x9dd60",
                "instruction": "cmp r3, r2"
              },
              {
                "address": "0x9dd62",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x9dd64",
                "instruction": "beq #0x9dd6c"
              },
              {
                "address": "0x9dd66",
                "instruction": "str r3, [r1]"
              },
              {
                "address": "0x9dd68",
                "instruction": "movs r0, #1"
              },
              {
                "address": "0x9dd6a",
                "instruction": "pop {r7, pc}"
              },
              {
                "address": "0x9dd6c",
                "instruction": "movs r0, #0"
              },
              {
                "address": "0x9dd6e",
                "instruction": "pop {r7, pc}"
              }
            ]
          },
          {
            "name": "_ZZN44CmnViewProcessDataElementCustomSilentShutter11getInstanceEvE3ins",
            "value": "0xd2494",
            "size": 24,
            "instructions": []
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutter21setValueToModelCustomEa",
            "value": "0x9de59",
            "size": 76,
            "instructions": [
              {
                "address": "0x9de58",
                "instruction": "push {r4, r5, r7, lr}"
              },
              {
                "address": "0x9de5a",
                "instruction": "movs r0, #0x10"
              },
              {
                "address": "0x9de5c",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x9de5e",
                "instruction": "mov r4, r1"
              },
              {
                "address": "0x9de60",
                "instruction": "blx #0x6a984",
                "target": "0x6a984",
                "relocation": "_Znwj"
              },
              {
                "address": "0x9de64",
                "instruction": "mov r1, r4"
              },
              {
                "address": "0x9de66",
                "instruction": "mov r5, r0"
              },
              {
                "address": "0x9de68",
                "instruction": "blx #0x6b8b4",
                "target": "0x6b8b4",
                "relocation": "_ZN9PrmNumberC1Ei"
              },
              {
                "address": "0x9de6c",
                "instruction": "movs r0, #8"
              },
              {
                "address": "0x9de6e",
                "instruction": "blx #0x6a984",
                "target": "0x6a984",
                "relocation": "_Znwj"
              },
              {
                "address": "0x9de72",
                "instruction": "mov r4, r0"
              },
              {
                "address": "0x9de74",
                "instruction": "blx #0x69150",
                "target": "0x69150",
                "relocation": "_ZN9ParamListC1Ev"
              },
              {
                "address": "0x9de78",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x9de7a",
                "instruction": "mov r2, r5"
              },
              {
                "address": "0x9de7c",
                "instruction": "movw r1, #0x291"
              },
              {
                "address": "0x9de80",
                "instruction": "blx #0x6ab58",
                "target": "0x6ab58",
                "relocation": "_ZN9ParamList3addEmP9ParamBase"
              },
              {
                "address": "0x9de84",
                "instruction": "ldr r0, [pc, #0x18]",
                "literal_bytes": "e85b0000"
              },
              {
                "address": "0x9de86",
                "instruction": "movs r1, #0x5b"
              },
              {
                "address": "0x9de88",
                "instruction": "mov r2, r4"
              },
              {
                "address": "0x9de8a",
                "instruction": "add r0, pc"
              },
              {
                "address": "0x9de8c",
                "instruction": "blx #0x6ade4",
                "target": "0x6ade4",
                "relocation": "_ZN21CmnViewModelIfWrapper19requestModelExecuteEPKcmP9ParamList"
              },
              {
                "address": "0x9de90",
                "instruction": "movs r0, #1"
              },
              {
                "address": "0x9de92",
                "instruction": "pop {r4, r5, r7, pc}"
              },
              {
                "address": "0x9de94",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x9de96",
                "instruction": "blx #0x68ddc",
                "target": "0x68ddc",
                "relocation": "_ZdlPv"
              },
              {
                "address": "0x9de9a",
                "instruction": "blx #0x693fc",
                "target": "0x693fc",
                "relocation": "__cxa_end_cleanup"
              },
              {
                "address": "0x9de9e",
                "instruction": "nop "
              },
              {
                "address": "0x9dea0",
                "instruction": "ldrh r0, [r5, r7]"
              },
              {
                "address": "0x9dea2",
                "instruction": "movs r0, r0"
              }
            ]
          },
          {
            "name": "_ZTV44CmnViewProcessDataElementCustomSilentShutter",
            "value": "0xc2948",
            "size": 104,
            "instructions": []
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutter11isGrayedOutEv",
            "value": "0x9dd71",
            "size": 54,
            "instructions": [
              {
                "address": "0x9dd70",
                "instruction": "push {r4, r7, lr}"
              },
              {
                "address": "0x9dd72",
                "instruction": "sub sp, #0xc"
              },
              {
                "address": "0x9dd74",
                "instruction": "mov r4, r0"
              },
              {
                "address": "0x9dd76",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x9dd78",
                "instruction": "adds r0, r7, #4"
              },
              {
                "address": "0x9dd7a",
                "instruction": "blx #0x69188",
                "target": "0x69188",
                "relocation": "_ZN18WrapperSettingUtilC1Ev"
              },
              {
                "address": "0x9dd7e",
                "instruction": "adds r0, r7, #4"
              },
              {
                "address": "0x9dd80",
                "instruction": "ldr r1, [r4, #4]"
              },
              {
                "address": "0x9dd82",
                "instruction": "movw r2, #0x447"
              },
              {
                "address": "0x9dd86",
                "instruction": "blx #0x6b710",
                "target": "0x6b710",
                "relocation": "_ZN18WrapperSettingUtil7isInhOnEP15ViewBaseProductj"
              },
              {
                "address": "0x9dd8a",
                "instruction": "mov r4, r0"
              },
              {
                "address": "0x9dd8c",
                "instruction": "adds r0, r7, #4"
              },
              {
                "address": "0x9dd8e",
                "instruction": "blx #0x6a2ec",
                "target": "0x6a2ec",
                "relocation": "_ZN18WrapperSettingUtilD1Ev"
              },
              {
                "address": "0x9dd92",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x9dd94",
                "instruction": "add.w r7, r7, #0xc"
              },
              {
                "address": "0x9dd98",
                "instruction": "mov sp, r7"
              },
              {
                "address": "0x9dd9a",
                "instruction": "pop {r4, r7, pc}"
              },
              {
                "address": "0x9dd9c",
                "instruction": "adds r0, r7, #4"
              },
              {
                "address": "0x9dd9e",
                "instruction": "blx #0x6a2ec",
                "target": "0x6a2ec",
                "relocation": "_ZN18WrapperSettingUtilD1Ev"
              },
              {
                "address": "0x9dda2",
                "instruction": "blx #0x693fc",
                "target": "0x693fc",
                "relocation": "__cxa_end_cleanup"
              }
            ]
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutter26convertValueIdToModelValueEiRa",
            "value": "0x9de39",
            "size": 30,
            "instructions": [
              {
                "address": "0x9de38",
                "instruction": "push {r7, lr}"
              },
              {
                "address": "0x9de3a",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x9de3c",
                "instruction": "cbz r1, #0x9de44"
              },
              {
                "address": "0x9de3e",
                "instruction": "cmp r1, #1"
              },
              {
                "address": "0x9de40",
                "instruction": "bne #0x9de52"
              },
              {
                "address": "0x9de42",
                "instruction": "b #0x9de4c"
              },
              {
                "address": "0x9de44",
                "instruction": "movs r3, #2"
              },
              {
                "address": "0x9de46",
                "instruction": "movs r0, #1"
              },
              {
                "address": "0x9de48",
                "instruction": "strb r3, [r2]"
              },
              {
                "address": "0x9de4a",
                "instruction": "pop {r7, pc}"
              },
              {
                "address": "0x9de4c",
                "instruction": "strb r1, [r2]"
              },
              {
                "address": "0x9de4e",
                "instruction": "mov r0, r1"
              },
              {
                "address": "0x9de50",
                "instruction": "pop {r7, pc}"
              },
              {
                "address": "0x9de52",
                "instruction": "movs r0, #0"
              },
              {
                "address": "0x9de54",
                "instruction": "pop {r7, pc}"
              }
            ]
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutterD1Ev",
            "value": "0x6e2d1",
            "size": 36,
            "instructions": [
              {
                "address": "0x6e2d0",
                "instruction": "push {r3, r4, r7, lr}"
              },
              {
                "address": "0x6e2d2",
                "instruction": "mov r4, r0"
              },
              {
                "address": "0x6e2d4",
                "instruction": "ldr r3, [pc, #0x14]",
                "literal_bytes": "b2550500"
              },
              {
                "address": "0x6e2d6",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x6e2d8",
                "instruction": "ldr r2, [pc, #0x14]",
                "literal_bytes": "0c150000"
              },
              {
                "address": "0x6e2da",
                "instruction": "add r3, pc"
              },
              {
                "address": "0x6e2dc",
                "instruction": "ldr r3, [r3, r2]"
              },
              {
                "address": "0x6e2de",
                "instruction": "adds r3, #8"
              },
              {
                "address": "0x6e2e0",
                "instruction": "str r3, [r0]"
              },
              {
                "address": "0x6e2e2",
                "instruction": "blx #0x6c058",
                "target": "0x6c058",
                "relocation": "_ZN35CmnViewProcessDataElementCustomBaseD2Ev"
              },
              {
                "address": "0x6e2e6",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x6e2e8",
                "instruction": "pop {r3, r4, r7, pc}"
              },
              {
                "address": "0x6e2ea",
                "instruction": "nop "
              },
              {
                "address": "0x6e2ec",
                "instruction": "strb r2, [r6, r6]"
              },
              {
                "address": "0x6e2ee",
                "instruction": "movs r5, r0"
              },
              {
                "address": "0x6e2f0",
                "instruction": "asrs r4, r1, #0x14"
              },
              {
                "address": "0x6e2f2",
                "instruction": "movs r0, r0"
              }
            ]
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutterC2Ev",
            "value": "0x9de15",
            "size": 36,
            "instructions": [
              {
                "address": "0x9de14",
                "instruction": "push {r4, r5, r7, lr}"
              },
              {
                "address": "0x9de16",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x9de18",
                "instruction": "ldr r4, [pc, #0x14]",
                "literal_bytes": "6a5a0200"
              },
              {
                "address": "0x9de1a",
                "instruction": "mov r5, r0"
              },
              {
                "address": "0x9de1c",
                "instruction": "blx #0x696c4",
                "target": "0x696c4",
                "relocation": "_ZN35CmnViewProcessDataElementCustomBaseC2Ev"
              },
              {
                "address": "0x9de20",
                "instruction": "ldr r3, [pc, #0x10]",
                "literal_bytes": "0c150000"
              },
              {
                "address": "0x9de22",
                "instruction": "add r4, pc"
              },
              {
                "address": "0x9de24",
                "instruction": "mov r0, r5"
              },
              {
                "address": "0x9de26",
                "instruction": "ldr r3, [r4, r3]"
              },
              {
                "address": "0x9de28",
                "instruction": "adds r3, #8"
              },
              {
                "address": "0x9de2a",
                "instruction": "str r3, [r5]"
              },
              {
                "address": "0x9de2c",
                "instruction": "pop {r4, r5, r7, pc}"
              },
              {
                "address": "0x9de2e",
                "instruction": "nop "
              },
              {
                "address": "0x9de30",
                "instruction": "ldrh r2, [r5, r1]"
              },
              {
                "address": "0x9de32",
                "instruction": "movs r2, r0"
              },
              {
                "address": "0x9de34",
                "instruction": "asrs r4, r1, #0x14"
              },
              {
                "address": "0x9de36",
                "instruction": "movs r0, r0"
              }
            ]
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutter8setValueEi",
            "value": "0x9dee9",
            "size": 46,
            "instructions": [
              {
                "address": "0x9dee8",
                "instruction": "push {r4, r7, lr}"
              },
              {
                "address": "0x9deea",
                "instruction": "sub sp, #0xc"
              },
              {
                "address": "0x9deec",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x9deee",
                "instruction": "adds r2, r7, #7"
              },
              {
                "address": "0x9def0",
                "instruction": "mov r4, r0"
              },
              {
                "address": "0x9def2",
                "instruction": "blx #0x6b704",
                "target": "0x6b704",
                "relocation": "_ZN44CmnViewProcessDataElementCustomSilentShutter26convertValueIdToModelValueEiRa"
              },
              {
                "address": "0x9def6",
                "instruction": "cbz r0, #0x9df0e"
              },
              {
                "address": "0x9def8",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x9defa",
                "instruction": "ldrsb.w r1, [r7, #7]"
              },
              {
                "address": "0x9defe",
                "instruction": "blx #0x698cc",
                "target": "0x698cc",
                "relocation": "_ZN44CmnViewProcessDataElementCustomSilentShutter21setValueToModelCustomEa"
              },
              {
                "address": "0x9df02",
                "instruction": "cbz r0, #0x9df0e"
              },
              {
                "address": "0x9df04",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x9df06",
                "instruction": "ldrsb.w r1, [r7, #7]"
              },
              {
                "address": "0x9df0a",
                "instruction": "blx #0x6b670",
                "target": "0x6b670",
                "relocation": "_ZN44CmnViewProcessDataElementCustomSilentShutter22setValueToBackupCustomEa"
              },
              {
                "address": "0x9df0e",
                "instruction": "add.w r7, r7, #0xc"
              },
              {
                "address": "0x9df12",
                "instruction": "mov sp, r7"
              },
              {
                "address": "0x9df14",
                "instruction": "pop {r4, r7, pc}"
              }
            ]
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutter22setValueToBackupCustomEa",
            "value": "0x9dea5",
            "size": 68,
            "instructions": [
              {
                "address": "0x9dea4",
                "instruction": "push {r4, r7, lr}"
              },
              {
                "address": "0x9dea6",
                "instruction": "sub sp, #0x14"
              },
              {
                "address": "0x9dea8",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x9deaa",
                "instruction": "add.w r0, r7, #0xc"
              },
              {
                "address": "0x9deae",
                "instruction": "strb r1, [r7, #7]"
              },
              {
                "address": "0x9deb0",
                "instruction": "blx #0x69188",
                "target": "0x69188",
                "relocation": "_ZN18WrapperSettingUtilC1Ev"
              },
              {
                "address": "0x9deb4",
                "instruction": "ldr r0, [pc, #0x2c]",
                "literal_bytes": "2c0b0701"
              },
              {
                "address": "0x9deb6",
                "instruction": "adds r1, r7, #7"
              },
              {
                "address": "0x9deb8",
                "instruction": "blx #0x6b578",
                "target": "0x6b578",
                "relocation": "_ZN13BackupManager10Bkup_WriteEiPKv"
              },
              {
                "address": "0x9debc",
                "instruction": "mov r4, r0"
              },
              {
                "address": "0x9debe",
                "instruction": "add.w r0, r7, #0xc"
              },
              {
                "address": "0x9dec2",
                "instruction": "blx #0x6a2ec",
                "target": "0x6a2ec",
                "relocation": "_ZN18WrapperSettingUtilD1Ev"
              },
              {
                "address": "0x9dec6",
                "instruction": "rsbs.w r0, r4, #1"
              },
              {
                "address": "0x9deca",
                "instruction": "it lo"
              },
              {
                "address": "0x9decc",
                "instruction": "movlo r0, #0"
              },
              {
                "address": "0x9dece",
                "instruction": "add.w r7, r7, #0x14"
              },
              {
                "address": "0x9ded2",
                "instruction": "mov sp, r7"
              },
              {
                "address": "0x9ded4",
                "instruction": "pop {r4, r7, pc}"
              },
              {
                "address": "0x9ded6",
                "instruction": "add.w r0, r7, #0xc"
              },
              {
                "address": "0x9deda",
                "instruction": "blx #0x6a2ec",
                "target": "0x6a2ec",
                "relocation": "_ZN18WrapperSettingUtilD1Ev"
              },
              {
                "address": "0x9dede",
                "instruction": "blx #0x693fc",
                "target": "0x693fc",
                "relocation": "__cxa_end_cleanup"
              },
              {
                "address": "0x9dee2",
                "instruction": "nop "
              },
              {
                "address": "0x9dee4",
                "instruction": "lsrs r4, r5, #0xc"
              },
              {
                "address": "0x9dee6",
                "instruction": "lsls r7, r0, #4"
              }
            ]
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutter8getValueERi",
            "value": "0x9dda9",
            "size": 108,
            "instructions": [
              {
                "address": "0x9dda8",
                "instruction": "push {r4, r7, lr}"
              },
              {
                "address": "0x9ddaa",
                "instruction": "sub sp, #0xc"
              },
              {
                "address": "0x9ddac",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x9ddae",
                "instruction": "mov r0, r7"
              },
              {
                "address": "0x9ddb0",
                "instruction": "mov r4, r1"
              },
              {
                "address": "0x9ddb2",
                "instruction": "blx #0x69150",
                "target": "0x69150",
                "relocation": "_ZN9ParamListC1Ev"
              },
              {
                "address": "0x9ddb6",
                "instruction": "ldr r0, [pc, #0x58]",
                "literal_bytes": "b65c0000"
              },
              {
                "address": "0x9ddb8",
                "instruction": "movs r1, #0x6c"
              },
              {
                "address": "0x9ddba",
                "instruction": "mov r2, r7"
              },
              {
                "address": "0x9ddbc",
                "instruction": "add r0, pc"
              },
              {
                "address": "0x9ddbe",
                "instruction": "movs r3, #0"
              },
              {
                "address": "0x9ddc0",
                "instruction": "blx #0x6ae7c",
                "target": "0x6ae7c",
                "relocation": "_ZN21CmnViewModelIfWrapper12getModelInfoEPKciP9ParamListPKS2_"
              },
              {
                "address": "0x9ddc4",
                "instruction": "cbz r0, #0x9ddee"
              },
              {
                "address": "0x9ddc6",
                "instruction": "mov r0, r7"
              },
              {
                "address": "0x9ddc8",
                "instruction": "movw r1, #0x293"
              },
              {
                "address": "0x9ddcc",
                "instruction": "blx #0x69b40",
                "target": "0x69b40",
                "relocation": "_ZN9PrmNumber3GETEPK9ParamListm"
              },
              {
                "address": "0x9ddd0",
                "instruction": "mov r3, r0"
              },
              {
                "address": "0x9ddd2",
                "instruction": "cbz r0, #0x9ddf2"
              },
              {
                "address": "0x9ddd4",
                "instruction": "blx #0x6b284",
                "target": "0x6b284",
                "relocation": "_ZNK9PrmNumber9getNumberEv"
              },
              {
                "address": "0x9ddd8",
                "instruction": "cmp r0, #1"
              },
              {
                "address": "0x9ddda",
                "instruction": "bne #0x9dde0"
              },
              {
                "address": "0x9dddc",
                "instruction": "str r0, [r4]"
              },
              {
                "address": "0x9ddde",
                "instruction": "b #0x9ddee"
              },
              {
                "address": "0x9dde0",
                "instruction": "cmp r0, #2"
              },
              {
                "address": "0x9dde2",
                "instruction": "mov.w r3, #0"
              },
              {
                "address": "0x9dde6",
                "instruction": "bne #0x9ddf2"
              },
              {
                "address": "0x9dde8",
                "instruction": "str r3, [r4]"
              },
              {
                "address": "0x9ddea",
                "instruction": "movs r4, #1"
              },
              {
                "address": "0x9ddec",
                "instruction": "b #0x9ddf4"
              },
              {
                "address": "0x9ddee",
                "instruction": "mov r4, r0"
              },
              {
                "address": "0x9ddf0",
                "instruction": "b #0x9ddf4"
              },
              {
                "address": "0x9ddf2",
                "instruction": "mov r4, r3"
              },
              {
                "address": "0x9ddf4",
                "instruction": "mov r0, r7"
              },
              {
                "address": "0x9ddf6",
                "instruction": "blx #0x6affc",
                "target": "0x6affc",
                "relocation": "_ZN9ParamListD1Ev"
              },
              {
                "address": "0x9ddfa",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x9ddfc",
                "instruction": "add.w r7, r7, #0xc"
              },
              {
                "address": "0x9de00",
                "instruction": "mov sp, r7"
              },
              {
                "address": "0x9de02",
                "instruction": "pop {r4, r7, pc}"
              },
              {
                "address": "0x9de04",
                "instruction": "mov r0, r7"
              },
              {
                "address": "0x9de06",
                "instruction": "blx #0x6affc",
                "target": "0x6affc",
                "relocation": "_ZN9ParamListD1Ev"
              },
              {
                "address": "0x9de0a",
                "instruction": "blx #0x693fc",
                "target": "0x693fc",
                "relocation": "__cxa_end_cleanup"
              },
              {
                "address": "0x9de0e",
                "instruction": "nop "
              },
              {
                "address": "0x9de10",
                "instruction": "ldrb r6, [r6, r2]"
              },
              {
                "address": "0x9de12",
                "instruction": "movs r0, r0"
              }
            ]
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutter11getInstanceEv",
            "value": "0x73811",
            "size": 92,
            "instructions": [
              {
                "address": "0x73810",
                "instruction": "push {r3, r4, r5, r6, r7, lr}"
              },
              {
                "address": "0x73812",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x73814",
                "instruction": "ldr r4, [pc, #0x40]",
                "literal_bytes": "74000500"
              },
              {
                "address": "0x73816",
                "instruction": "ldr r3, [pc, #0x44]",
                "literal_bytes": "14170000"
              },
              {
                "address": "0x73818",
                "instruction": "add r4, pc"
              },
              {
                "address": "0x7381a",
                "instruction": "ldr r6, [r4, r3]"
              },
              {
                "address": "0x7381c",
                "instruction": "ldr r3, [r6]"
              },
              {
                "address": "0x7381e",
                "instruction": "tst.w r3, #1"
              },
              {
                "address": "0x73822",
                "instruction": "ldr r3, [pc, #0x3c]",
                "literal_bytes": "68150000"
              },
              {
                "address": "0x73824",
                "instruction": "ldr r5, [r4, r3]"
              },
              {
                "address": "0x73826",
                "instruction": "bne #0x7384a"
              },
              {
                "address": "0x73828",
                "instruction": "mov r0, r6"
              },
              {
                "address": "0x7382a",
                "instruction": "blx #0x68be4",
                "target": "0x68be4",
                "relocation": "__cxa_guard_acquire"
              },
              {
                "address": "0x7382e",
                "instruction": "cbz r0, #0x7384a"
              },
              {
                "address": "0x73830",
                "instruction": "mov r0, r5"
              },
              {
                "address": "0x73832",
                "instruction": "blx #0x6bd68",
                "target": "0x6bd68",
                "relocation": "_ZN44CmnViewProcessDataElementCustomSilentShutterC1Ev"
              },
              {
                "address": "0x73836",
                "instruction": "mov r0, r6"
              },
              {
                "address": "0x73838",
                "instruction": "blx #0x69ec0",
                "target": "0x69ec0",
                "relocation": "__cxa_guard_release"
              },
              {
                "address": "0x7383c",
                "instruction": "ldr r3, [pc, #0x24]",
                "literal_bytes": "b0180000"
              },
              {
                "address": "0x7383e",
                "instruction": "mov r0, r5"
              },
              {
                "address": "0x73840",
                "instruction": "ldr r1, [r4, r3]"
              },
              {
                "address": "0x73842",
                "instruction": "ldr r3, [pc, #0x24]",
                "literal_bytes": "1c1b0000"
              },
              {
                "address": "0x73844",
                "instruction": "ldr r2, [r4, r3]"
              },
              {
                "address": "0x73846",
                "instruction": "blx #0x6b508",
                "target": "0x6b508",
                "relocation": "__aeabi_atexit"
              },
              {
                "address": "0x7384a",
                "instruction": "mov r0, r5"
              },
              {
                "address": "0x7384c",
                "instruction": "pop {r3, r4, r5, r6, r7, pc}"
              },
              {
                "address": "0x7384e",
                "instruction": "mov r0, r6"
              },
              {
                "address": "0x73850",
                "instruction": "blx #0x6badc",
                "target": "0x6badc",
                "relocation": "__cxa_guard_abort"
              },
              {
                "address": "0x73854",
                "instruction": "blx #0x693fc",
                "target": "0x693fc",
                "relocation": "__cxa_end_cleanup"
              },
              {
                "address": "0x73858",
                "instruction": "lsls r4, r6, #1"
              },
              {
                "address": "0x7385a",
                "instruction": "movs r5, r0"
              },
              {
                "address": "0x7385c",
                "instruction": "asrs r4, r2, #0x1c"
              },
              {
                "address": "0x7385e",
                "instruction": "movs r0, r0"
              },
              {
                "address": "0x73860",
                "instruction": "asrs r0, r5, #0x15"
              },
              {
                "address": "0x73862",
                "instruction": "movs r0, r0"
              },
              {
                "address": "0x73864",
                "instruction": "adds r0, r6, r2"
              },
              {
                "address": "0x73866",
                "instruction": "movs r0, r0"
              },
              {
                "address": "0x73868",
                "instruction": "subs r4, r3, r4"
              },
              {
                "address": "0x7386a",
                "instruction": "movs r0, r0"
              }
            ]
          },
          {
            "name": "_ZGVZN44CmnViewProcessDataElementCustomSilentShutter11getInstanceEvE3ins",
            "value": "0xd2490",
            "size": 4,
            "instructions": []
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutterD0Ev",
            "value": "0x737fd",
            "size": 20,
            "instructions": [
              {
                "address": "0x737fc",
                "instruction": "push {r3, r4, r7, lr}"
              },
              {
                "address": "0x737fe",
                "instruction": "mov r4, r0"
              },
              {
                "address": "0x73800",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x73802",
                "instruction": "blx #0x69984",
                "target": "0x69984",
                "relocation": "_ZN44CmnViewProcessDataElementCustomSilentShutterD1Ev"
              },
              {
                "address": "0x73806",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x73808",
                "instruction": "blx #0x68ddc",
                "target": "0x68ddc",
                "relocation": "_ZdlPv"
              },
              {
                "address": "0x7380c",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x7380e",
                "instruction": "pop {r3, r4, r7, pc}"
              }
            ]
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutterC1Ev",
            "value": "0x9de15",
            "size": 36,
            "instructions": [
              {
                "address": "0x9de14",
                "instruction": "push {r4, r5, r7, lr}"
              },
              {
                "address": "0x9de16",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x9de18",
                "instruction": "ldr r4, [pc, #0x14]",
                "literal_bytes": "6a5a0200"
              },
              {
                "address": "0x9de1a",
                "instruction": "mov r5, r0"
              },
              {
                "address": "0x9de1c",
                "instruction": "blx #0x696c4",
                "target": "0x696c4",
                "relocation": "_ZN35CmnViewProcessDataElementCustomBaseC2Ev"
              },
              {
                "address": "0x9de20",
                "instruction": "ldr r3, [pc, #0x10]",
                "literal_bytes": "0c150000"
              },
              {
                "address": "0x9de22",
                "instruction": "add r4, pc"
              },
              {
                "address": "0x9de24",
                "instruction": "mov r0, r5"
              },
              {
                "address": "0x9de26",
                "instruction": "ldr r3, [r4, r3]"
              },
              {
                "address": "0x9de28",
                "instruction": "adds r3, #8"
              },
              {
                "address": "0x9de2a",
                "instruction": "str r3, [r5]"
              },
              {
                "address": "0x9de2c",
                "instruction": "pop {r4, r5, r7, pc}"
              },
              {
                "address": "0x9de2e",
                "instruction": "nop "
              },
              {
                "address": "0x9de30",
                "instruction": "ldrh r2, [r5, r1]"
              },
              {
                "address": "0x9de32",
                "instruction": "movs r2, r0"
              },
              {
                "address": "0x9de34",
                "instruction": "asrs r4, r1, #0x14"
              },
              {
                "address": "0x9de36",
                "instruction": "movs r0, r0"
              }
            ]
          },
          {
            "name": "_ZTI44CmnViewProcessDataElementCustomSilentShutter",
            "value": "0xc2938",
            "size": 12,
            "instructions": []
          },
          {
            "name": "_ZN44CmnViewProcessDataElementCustomSilentShutterD2Ev",
            "value": "0x6e2d1",
            "size": 36,
            "instructions": [
              {
                "address": "0x6e2d0",
                "instruction": "push {r3, r4, r7, lr}"
              },
              {
                "address": "0x6e2d2",
                "instruction": "mov r4, r0"
              },
              {
                "address": "0x6e2d4",
                "instruction": "ldr r3, [pc, #0x14]",
                "literal_bytes": "b2550500"
              },
              {
                "address": "0x6e2d6",
                "instruction": "add r7, sp, #0"
              },
              {
                "address": "0x6e2d8",
                "instruction": "ldr r2, [pc, #0x14]",
                "literal_bytes": "0c150000"
              },
              {
                "address": "0x6e2da",
                "instruction": "add r3, pc"
              },
              {
                "address": "0x6e2dc",
                "instruction": "ldr r3, [r3, r2]"
              },
              {
                "address": "0x6e2de",
                "instruction": "adds r3, #8"
              },
              {
                "address": "0x6e2e0",
                "instruction": "str r3, [r0]"
              },
              {
                "address": "0x6e2e2",
                "instruction": "blx #0x6c058",
                "target": "0x6c058",
                "relocation": "_ZN35CmnViewProcessDataElementCustomBaseD2Ev"
              },
              {
                "address": "0x6e2e6",
                "instruction": "mov r0, r4"
              },
              {
                "address": "0x6e2e8",
                "instruction": "pop {r3, r4, r7, pc}"
              },
              {
                "address": "0x6e2ea",
                "instruction": "nop "
              },
              {
                "address": "0x6e2ec",
                "instruction": "strb r2, [r6, r6]"
              },
              {
                "address": "0x6e2ee",
                "instruction": "movs r5, r0"
              },
              {
                "address": "0x6e2f0",
                "instruction": "asrs r4, r1, #0x14"
              },
              {
                "address": "0x6e2f2",
                "instruction": "movs r0, r0"
              }
            ]
          },
          {
            "name": "_ZTS44CmnViewProcessDataElementCustomSilentShutter",
            "value": "0xa6d0e",
            "size": 47,
            "instructions": []
          }
        ]
      },
      "bin/orb-server": {
        "sha256": "2ef500ba5871b8017b94ef2af4788eb8c27e1614e6510db8f8b1839ab70ad4c6",
        "candidate_event_words": [],
        "shutter_symbols": []
      }
    }
  }
}
```
