# Probe 41 — resolver setter callers
Probe 40 resolved the callback storage. Search all ELF imports and symbol-bounded direct calls to the setter. Stripped callers and indirect calls may be missed. No firmware writes.

## A7: 315 ELF files, 0 errors

lib\libScalarDaemon.so
[('_ZN12SCALARDAEMON10SDEventMap23setGetSystemEventIdFuncEPFmPKcmE', 878177, 52, '10', 'STT_FUNC')]
Relocation slots: [1864732]

_ZN12SCALARDAEMON12ScalarDaemon17setGetEventIdFuncEPFmPKcmE 0xd37f1 calls ['0xd3818']
```text
{"address": "0xd37f0", "instruction": "push {r4, r5, r7, lr}"}
{"address": "0xd37f2", "instruction": "sub sp, #8"}
{"address": "0xd37f4", "instruction": "ldr r3, [pc, #0x4c]", "literal": "0x6707c"}
{"address": "0xd37f6", "instruction": "mov r4, r0"}
{"address": "0xd37f8", "instruction": "mov.w r0, #0x154"}
{"address": "0xd37fc", "instruction": "add r7, sp, #8"}
{"address": "0xd37fe", "instruction": "str r1, [sp]"}
{"address": "0xd3800", "instruction": "movs r2, #4"}
{"address": "0xd3802", "instruction": "add r3, pc"}
{"address": "0xd3804", "instruction": "mov r5, r1"}
{"address": "0xd3806", "instruction": "movs r1, #0"}
{"address": "0xd3808", "instruction": "bl #0xd3670", "target": "0xd3670", "relocation": ""}
{"address": "0xd380c", "instruction": "ldr r0, [r4]"}
{"address": "0xd380e", "instruction": "blx #0xd1840", "target": "0xd1840", "relocation": "_ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv"}
{"address": "0xd3812", "instruction": "mov r1, r0"}
{"address": "0xd3814", "instruction": "cbz r0, #0xd381e"}
{"address": "0xd3816", "instruction": "mov r1, r5"}
{"address": "0xd3818", "instruction": "blx #0xd1e58", "target": "0xd1e58", "relocation": "_ZN12SCALARDAEMON10SDEventMap23setGetSystemEventIdFuncEPFmPKcmE"}
{"address": "0xd381c", "instruction": "b #0xd382c", "target": "0xd382c", "relocation": ""}
{"address": "0xd381e", "instruction": "ldr r3, [pc, #0x28]", "literal": "0x67097"}
{"address": "0xd3820", "instruction": "mov.w r0, #0x154"}
{"address": "0xd3824", "instruction": "movs r2, #1"}
{"address": "0xd3826", "instruction": "add r3, pc"}
{"address": "0xd3828", "instruction": "bl #0xd3670", "target": "0xd3670", "relocation": ""}
{"address": "0xd382c", "instruction": "ldrb.w r3, [r4, #0x36]"}
{"address": "0xd3830", "instruction": "cbnz r3, #0xd383e"}
{"address": "0xd3832", "instruction": "ldr r0, [r4, #8]"}
{"address": "0xd3834", "instruction": "blx #0xcf17c", "target": "0xcf17c", "relocation": "_ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv"}
{"address": "0xd3838", "instruction": "movs r3, #1"}
{"address": "0xd383a", "instruction": "strb.w r3, [r4, #0x36]"}
{"address": "0xd383e", "instruction": "mov sp, r7"}
{"address": "0xd3840", "instruction": "pop {r4, r5, r7, pc}"}
{"address": "0xd3842", "instruction": "nop "}
{"address": "0xd3844", "instruction": "strb r4, [r7, #1]"}
{"address": "0xd3846", "instruction": "movs r6, r0"}
{"address": "0xd3848", "instruction": "strb r7, [r2, #2]"}
{"address": "0xd384a", "instruction": "movs r6, r0"}
```

## A7S: 322 ELF files, 0 errors

lib\libScalarDaemon.so
[('_ZN12SCALARDAEMON10SDEventMap23setGetSystemEventIdFuncEPFmPKcmE', 965261, 24, '10', 'STT_FUNC')]
Relocation slots: [1619196]

_ZN12SCALARDAEMON12ScalarDaemon17setGetEventIdFuncEPFmPKcmE 0xe8f9b calls ['0xe8fac']
```text
{"address": "0xe8f9a", "instruction": "push {r4, r5, r7, lr}"}
{"address": "0xe8f9c", "instruction": "mov r4, r0"}
{"address": "0xe8f9e", "instruction": "add r7, sp, #0"}
{"address": "0xe8fa0", "instruction": "ldr r0, [r0]"}
{"address": "0xe8fa2", "instruction": "mov r5, r1"}
{"address": "0xe8fa4", "instruction": "blx #0xe6f68", "target": "0xe6f68", "relocation": "_ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv"}
{"address": "0xe8fa8", "instruction": "cbz r0, #0xe8fb0"}
{"address": "0xe8faa", "instruction": "mov r1, r5"}
{"address": "0xe8fac", "instruction": "blx #0xe75c8", "target": "0xe75c8", "relocation": "_ZN12SCALARDAEMON10SDEventMap23setGetSystemEventIdFuncEPFmPKcmE"}
{"address": "0xe8fb0", "instruction": "ldrb.w r3, [r4, #0x36]"}
{"address": "0xe8fb4", "instruction": "cbnz r3, #0xe8fc2"}
{"address": "0xe8fb6", "instruction": "ldr r0, [r4, #8]"}
{"address": "0xe8fb8", "instruction": "blx #0xe4618", "target": "0xe4618", "relocation": "_ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv"}
{"address": "0xe8fbc", "instruction": "movs r3, #1"}
{"address": "0xe8fbe", "instruction": "strb.w r3, [r4, #0x36]"}
{"address": "0xe8fc2", "instruction": "pop {r4, r5, r7, pc}"}
```