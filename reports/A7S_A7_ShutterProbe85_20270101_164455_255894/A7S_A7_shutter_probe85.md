# Probe 85 — RTTI and virtual dispatch candidates

Exact hash inputs. Read-only. Candidate ABI interpretation and halfword decodes are not proof of class ownership or execution.

## A7
### RTTI
```json
{
  "header": "0x43f4b858",
  "address_point": "0x43f4b860",
  "offset_to_top": 0,
  "typeinfo": "0x43f6869c",
  "typeinfo_words": [
    "0x43f4fa60",
    "0x43c5766e",
    "0x43f67e64",
    "0x1320000",
    "0x1320001",
    "0x1320002",
    "0x0",
    "0x43f983c8"
  ],
  "name_pointer": "0x43c5766e",
  "candidate_name": "N6Camera6Imager6IMX15712C_ImagerCtrlE",
  "slot_target": "0x436c5885",
  "candidate_base_typeinfo": [
    {
      "index": 2,
      "pointer": "0x43f67e64",
      "name": "N6Camera6Imager8C_ImagerE"
    },
    {
      "index": 7,
      "pointer": "0x43f983c8",
      "name": null
    }
  ]
}
```
### References
- {'location': '0x43f4b85c', 'target': '0x43f6869c'}
- {'location': '0x43f9f3bc', 'target': '0x43f4b858'}
### constructor_candidates
Total: 0
### dispatch_candidates
Total: 0

## A7S
### RTTI
```json
{
  "header": "0x43fce048",
  "address_point": "0x43fce050",
  "offset_to_top": 0,
  "typeinfo": "0x43feeb20",
  "typeinfo_words": [
    "0x43fd2020",
    "0x43c9cdd6",
    "0x43fee350",
    "0x3",
    "0x1",
    "0x1",
    "0x80000",
    "0x43f9c03c"
  ],
  "name_pointer": "0x43c9cdd6",
  "candidate_name": "N6Camera6Imager6IMX23519C_ImagerCtrl_IMX235E",
  "slot_target": "0x436f4169",
  "candidate_base_typeinfo": [
    {
      "index": 2,
      "pointer": "0x43fee350",
      "name": "N6Camera6Imager14ImagerCtrlBaseE"
    },
    {
      "index": 7,
      "pointer": "0x43f9c03c",
      "name": null
    }
  ]
}
```
### References
- {'location': '0x43fce04c', 'target': '0x43feeb20'}
- {'location': '0x4402ac80', 'target': '0x43fce048'}
### constructor_candidates
Total: 0
### dispatch_candidates
Total: 2
- {'load': ['0x436f2928', '1b6a', 'ldr', 'r3, [r3, #0x20]'], 'following': [['0x436f292a', '9847', 'blx', 'r3']], 'context': [['0x436f291c', '04f2fafb', 'bl', '#0x438f7114'], ['0x436f2920', '0120', 'movs', 'r0, #1'], ['0x436f2922', '08bd', 'pop', '{r3, pc}'], ['0x436f2924', '0068', 'ldr', 'r0, [r0]'], ['0x436f2926', '0368', 'ldr', 'r3, [r0]'], ['0x436f2928', '1b6a', 'ldr', 'r3, [r3, #0x20]'], ['0x436f292a', '9847', 'blx', 'r3'], ['0x436f292c', '08bd', 'pop', '{r3, pc}'], ['0x436f292e', '00bf', 'nop', ''], ['0x436f2930', 'c396', 'str', 'r6, [sp, #0x30c]'], ['0x436f2932', '5a00', 'lsls', 'r2, r3, #1'], ['0x436f2934', '7d94', 'str', 'r4, [sp, #0x1f4]'], ['0x436f2936', '5a00', 'lsls', 'r2, r3, #1'], ['0x436f2938', '08b5', 'push', '{r3, lr}'], ['0x436f293a', '39b9', 'cbnz', 'r1, #0x436f294c'], ['0x436f293c', '0648', 'ldr', 'r0, [pc, #0x18]'], ['0x436f293e', '0749', 'ldr', 'r1, [pc, #0x1c]']], 'warning': 'Register may be overwritten; receiver and vtable not proven.'}
- {'load': ['0x436f2950', '9b6a', 'ldr', 'r3, [r3, #0x28]'], 'following': [['0x436f2952', '9847', 'blx', 'r3']], 'context': [['0x436f2944', '04f2e6fb', 'bl', '#0x438f7114'], ['0x436f2948', '0120', 'movs', 'r0, #1'], ['0x436f294a', '08bd', 'pop', '{r3, pc}'], ['0x436f294c', '0068', 'ldr', 'r0, [r0]'], ['0x436f294e', '0368', 'ldr', 'r3, [r0]'], ['0x436f2950', '9b6a', 'ldr', 'r3, [r3, #0x28]'], ['0x436f2952', '9847', 'blx', 'r3'], ['0x436f2954', '08bd', 'pop', '{r3, pc}'], ['0x436f2956', '00bf', 'nop', ''], ['0x436f2958', '9b96', 'str', 'r6, [sp, #0x26c]'], ['0x436f295a', '5a00', 'lsls', 'r2, r3, #1'], ['0x436f295c', 'b894', 'str', 'r4, [sp, #0x2e0]'], ['0x436f295e', '5a00', 'lsls', 'r2, r3, #1'], ['0x436f2960', '08b5', 'push', '{r3, lr}'], ['0x436f2962', '39b9', 'cbnz', 'r1, #0x436f2974'], ['0x436f2964', '0648', 'ldr', 'r0, [pc, #0x18]'], ['0x436f2966', '0749', 'ldr', 'r1, [pc, #0x1c]']], 'warning': 'Register may be overwritten; receiver and vtable not proven.'}
