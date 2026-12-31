# Probe 52 — Incoming references
Verified libObj hashes. Thumb push candidates, direct BL/B.W and aligned words only. Indirect jumps, IT predicates and external callers remain unresolved. EFCS names are provisional.
## A7
- 0x71ae0e pvt_SetSilentShutterMode | entry ['0x71ae08'] | direct ['0x71e000'] | slots []
- 0x71dfa2 pvt_ActionSetSilentShutterMode | entry ['0x71df9c'] | direct ['0x71e3b8'] | slots []
- 0x72d474 pvt_subActionObjectSilentShutterModeCmpEvt | entry ['0x72d46c'] | direct ['0x72d5da', '0x72da22'] | slots ['0x13e80cc']
- 0x73c04c pvt_SetInit_SilentShutterMode | entry ['0x73c044'] | direct [] | slots ['0x13e26c0']
## A7S
- 0x5d2bec pvt_SetInit_SilentShutterMode | entry ['0x5d2be4'] | direct [] | slots ['0xeff4cc']
- 0x5db502 pvt_SetSilentShutterMode | entry ['0x5db4fc'] | direct ['0x5de898'] | slots []
- 0x5de83a pvt_ActionSetSilentShutterMode | entry ['0x5de834'] | direct ['0x5decf6'] | slots []
- 0x5e66c4 pvt_subActionObjectSilentShutterModeCmpEvt | entry ['0x5e66bc'] | direct ['0x5e682a', '0x5e6868'] | slots ['0xf02d74']
