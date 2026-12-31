# Probe 43 — interface resolver callback callers
Probe 42 identified ScalarDaemonIf::setGetEventIdFunc. Search all ELF imports and symbol-bounded direct calls to this interface setter; retain caller instructions and PC-relative literals to identify the callback passed in r0. Stripped callers and indirect calls may be missed. No firmware writes.

## A7: 315 ELF files, 0 errors

lib\libObj.so
[('_ZN14ScalarDaemonIf17setGetEventIdFuncEPFjPKcjE', 0, 0, 'SHN_UNDEF', 'STT_NOTYPE')]
Relocation slots: [20830972]

lib\libScalarDaemon.so
[('_ZN14ScalarDaemonIf17setGetEventIdFuncEPFjPKcjE', 865653, 28, '10', 'STT_FUNC')]
Relocation slots: []

## A7S: 322 ELF files, 0 errors

lib\libObj.so
[('_ZN14ScalarDaemonIf17setGetEventIdFuncEPFjPKcjE', 0, 0, 'SHN_UNDEF', 'STT_NOTYPE')]
Relocation slots: [15712576]

lib\libScalarDaemon.so
[('_ZN14ScalarDaemonIf17setGetEventIdFuncEPFjPKcjE', 953693, 28, '10', 'STT_FUNC')]
Relocation slots: []