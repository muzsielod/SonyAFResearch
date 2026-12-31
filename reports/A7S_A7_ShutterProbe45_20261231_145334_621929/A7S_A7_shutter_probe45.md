# Probe 45 — resolved event callback implementations
Trace callback roots and direct callees to depth two, bounded to 40 functions and 250 instructions per function. Both library identities verified. Indirect calls, external tail branches and computed dataflow remain unresolved.
```json
{
  "A7": {
    "callback_pointer": "0x505575",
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
            "symbols": []
          }
        ]
      }
    ]
  },
  "A7S": {
    "callback_pointer": "0x393efd",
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
            "symbols": []
          }
        ]
      }
    ]
  }
}
```
