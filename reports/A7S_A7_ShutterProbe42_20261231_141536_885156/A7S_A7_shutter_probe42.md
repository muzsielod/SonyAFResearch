# Probe 42 — outer resolver initializer callers
Probe 41 identified ScalarDaemon::setGetEventIdFunc. Search all ELF imports and symbol-bounded direct calls to this outer setter; retain caller instructions and PC-relative literals to identify the callback passed in r1. Stripped callers and indirect calls may be missed. No firmware writes.

## A7: 315 ELF files, 0 errors

lib\libScalarDaemon.so
[('_ZN12SCALARDAEMON12ScalarDaemon17setGetEventIdFuncEPFmPKcmE', 866289, 92, '10', 'STT_FUNC')]
Relocation slots: [1864156]

_ZN14ScalarDaemonIf17setGetEventIdFuncEPFjPKcjE 0xd3575 calls ['0xd358a']
```text
{"address": "0xd3574", "instruction": "push {r4, r5, r7, lr}"}
{"address": "0xd3576", "instruction": "add r7, sp, #0"}
{"address": "0xd3578", "instruction": "mov r4, r0"}
{"address": "0xd357a", "instruction": "blx #0xcd32c", "target": "0xcd32c", "relocation": "_ZN12SCALARDAEMON12ScalarDaemon10isExistentEv"}
{"address": "0xd357e", "instruction": "cbz r0, #0xd358e"}
{"address": "0xd3580", "instruction": "blx #0xd3224", "target": "0xd3224", "relocation": "_ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv"}
{"address": "0xd3584", "instruction": "mov r1, r4"}
{"address": "0xd3586", "instruction": "pop.w {r4, r5, r7, lr}"}
{"address": "0xd358a", "instruction": "b.w #0xd176c", "target": "0xd176c", "relocation": "_ZN12SCALARDAEMON12ScalarDaemon17setGetEventIdFuncEPFmPKcmE"}
{"address": "0xd358e", "instruction": "pop {r4, r5, r7, pc}"}
```

## A7S: 322 ELF files, 0 errors

lib\libScalarDaemon.so
[('_ZN12SCALARDAEMON12ScalarDaemon17setGetEventIdFuncEPFmPKcmE', 954267, 42, '10', 'STT_FUNC')]
Relocation slots: [1618588]

_ZN14ScalarDaemonIf17setGetEventIdFuncEPFjPKcjE 0xe8d5d calls ['0xe8d72']
```text
{"address": "0xe8d5c", "instruction": "push {r4, r5, r7, lr}"}
{"address": "0xe8d5e", "instruction": "add r7, sp, #0"}
{"address": "0xe8d60", "instruction": "mov r4, r0"}
{"address": "0xe8d62", "instruction": "blx #0xe2530", "target": "0xe2530", "relocation": "_ZN12SCALARDAEMON12ScalarDaemon10isExistentEv"}
{"address": "0xe8d66", "instruction": "cbz r0, #0xe8d76"}
{"address": "0xe8d68", "instruction": "blx #0xe8b74", "target": "0xe8b74", "relocation": "_ZN12SCALARDAEMON12ScalarDaemon11getInstanceEv"}
{"address": "0xe8d6c", "instruction": "mov r1, r4"}
{"address": "0xe8d6e", "instruction": "pop.w {r4, r5, r7, lr}"}
{"address": "0xe8d72", "instruction": "b.w #0xe6e7c", "target": "0xe6e7c", "relocation": "_ZN12SCALARDAEMON12ScalarDaemon17setGetEventIdFuncEPFmPKcmE"}
{"address": "0xe8d76", "instruction": "pop {r4, r5, r7, pc}"}
```