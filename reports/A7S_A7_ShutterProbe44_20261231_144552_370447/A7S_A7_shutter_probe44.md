# Probe 44 — executable section scan
Probe 43 found imports but no named callers. Scan both instruction modes for canonical PLT veneers and direct branches. Context may be misaligned or contain data; indirect calls and noncanonical veneers are not covered. Both library hashes verified.
```json
{
  "A7": {
    "slots": [
      "0x13ddafc"
    ],
    "veneers": [
      "0x1935ec"
    ],
    "calls": [
      {
        "address": "0x505d74",
        "mode": "Thumb",
        "target": "0x1935ec",
        "section": ".text",
        "context": [
          {
            "address": "0x505d34",
            "instruction": "str r0, [sp, #0x20]"
          },
          {
            "address": "0x505d36",
            "instruction": "add r5, pc"
          },
          {
            "address": "0x505d38",
            "instruction": "ldr r3, [pc, #0x138]",
            "literal": "0xf715e8"
          },
          {
            "address": "0x505d3a",
            "instruction": "mov r0, sb"
          },
          {
            "address": "0x505d3c",
            "instruction": "add r3, pc"
          },
          {
            "address": "0x505d3e",
            "instruction": "ldr r3, [r3]"
          },
          {
            "address": "0x505d40",
            "instruction": "str r3, [r5, #4]"
          },
          {
            "address": "0x505d42",
            "instruction": "bl #0x505690"
          },
          {
            "address": "0x505d46",
            "instruction": "movs r1, #0xf"
          },
          {
            "address": "0x505d48",
            "instruction": "str r0, [r5, #0xc]"
          },
          {
            "address": "0x505d4a",
            "instruction": "mov r0, sb"
          },
          {
            "address": "0x505d4c",
            "instruction": "bl #0x505690"
          },
          {
            "address": "0x505d50",
            "instruction": "movs r1, #0x10"
          },
          {
            "address": "0x505d52",
            "instruction": "str r0, [r5, #0x14]"
          },
          {
            "address": "0x505d54",
            "instruction": "mov r0, sb"
          },
          {
            "address": "0x505d56",
            "instruction": "bl #0x505690"
          },
          {
            "address": "0x505d5a",
            "instruction": "str r0, [r5, #0x1c]"
          },
          {
            "address": "0x505d5c",
            "instruction": "mov r0, r8"
          },
          {
            "address": "0x505d5e",
            "instruction": "blx #0x19920c"
          },
          {
            "address": "0x505d62",
            "instruction": "ldr r0, [r4, #8]"
          },
          {
            "address": "0x505d64",
            "instruction": "blx #0x1914ac"
          },
          {
            "address": "0x505d68",
            "instruction": "ldr r0, [pc, #0x10c]",
            "literal": "0xfffff6a7"
          },
          {
            "address": "0x505d6a",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x505d6c",
            "instruction": "blx #0x191078"
          },
          {
            "address": "0x505d70",
            "instruction": "ldr r0, [pc, #0x108]",
            "literal": "0xfffff7ff"
          },
          {
            "address": "0x505d72",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x505d74",
            "instruction": "blx #0x1935ec"
          },
          {
            "address": "0x505d78",
            "instruction": "cbz r6, #0x505d80"
          },
          {
            "address": "0x505d7a",
            "instruction": "movs r3, #0"
          },
          {
            "address": "0x505d7c",
            "instruction": "mov r2, r3"
          },
          {
            "address": "0x505d7e",
            "instruction": "b #0x505da0"
          }
        ]
      }
    ]
  },
  "A7S": {
    "slots": [
      "0xefc140"
    ],
    "veneers": [
      "0xe1aa8"
    ],
    "calls": [
      {
        "address": "0x394796",
        "mode": "Thumb",
        "target": "0xe1aa8",
        "section": ".text",
        "context": [
          {
            "address": "0x394756",
            "instruction": "str r0, [sp, #0x20]"
          },
          {
            "address": "0x394758",
            "instruction": "add r5, pc"
          },
          {
            "address": "0x39475a",
            "instruction": "ldr r3, [pc, #0x140]",
            "literal": "0xbe4876"
          },
          {
            "address": "0x39475c",
            "instruction": "mov r0, sb"
          },
          {
            "address": "0x39475e",
            "instruction": "add r3, pc"
          },
          {
            "address": "0x394760",
            "instruction": "ldr r3, [r3]"
          },
          {
            "address": "0x394762",
            "instruction": "str r3, [r5, #4]"
          },
          {
            "address": "0x394764",
            "instruction": "bl #0x394018"
          },
          {
            "address": "0x394768",
            "instruction": "movs r1, #0xf"
          },
          {
            "address": "0x39476a",
            "instruction": "str r0, [r5, #0xc]"
          },
          {
            "address": "0x39476c",
            "instruction": "mov r0, sb"
          },
          {
            "address": "0x39476e",
            "instruction": "bl #0x394018"
          },
          {
            "address": "0x394772",
            "instruction": "movs r1, #0x10"
          },
          {
            "address": "0x394774",
            "instruction": "str r0, [r5, #0x14]"
          },
          {
            "address": "0x394776",
            "instruction": "mov r0, sb"
          },
          {
            "address": "0x394778",
            "instruction": "bl #0x394018"
          },
          {
            "address": "0x39477c",
            "instruction": "str r0, [r5, #0x1c]"
          },
          {
            "address": "0x39477e",
            "instruction": "mov r0, r8"
          },
          {
            "address": "0x394780",
            "instruction": "blx #0xe5dec"
          },
          {
            "address": "0x394784",
            "instruction": "ldr r0, [r4, #8]"
          },
          {
            "address": "0x394786",
            "instruction": "blx #0xe00e0"
          },
          {
            "address": "0x39478a",
            "instruction": "ldr r0, [pc, #0x114]",
            "literal": "0xfffff60d"
          },
          {
            "address": "0x39478c",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x39478e",
            "instruction": "blx #0xdfdec"
          },
          {
            "address": "0x394792",
            "instruction": "ldr r0, [pc, #0x110]",
            "literal": "0xfffff765"
          },
          {
            "address": "0x394794",
            "instruction": "add r0, pc"
          },
          {
            "address": "0x394796",
            "instruction": "blx #0xe1aa8"
          },
          {
            "address": "0x39479a",
            "instruction": "cbz r6, #0x3947a2"
          },
          {
            "address": "0x39479c",
            "instruction": "movs r3, #0"
          },
          {
            "address": "0x39479e",
            "instruction": "mov r2, r3"
          },
          {
            "address": "0x3947a0",
            "instruction": "b #0x3947c2"
          }
        ]
      }
    ]
  }
}
```
