# Sony ILCE-7 static ELF cross-reference scan

> Read-only local analysis. This report contains symbol/reference metadata, not firmware bytes or disassembly.

- Root: C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev
- ELF files scanned: **644**
- Files with relevant matches/errors: **7**

## setPostEventFunc

- Definitions: 3; imports: 1; references: 3
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN14ScalarDaemonIf16setPostEventFuncEPFvP5EventE at 0x000D3558, size 28, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON12ScalarDaemon16setPostEventFuncEPFvP5EventE at 0x000D37C0, size 48, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON23SystemEventIssuerCommon16setPostEventFuncEPFvP5EventE at 0x000E5FE0, size 52, .text
- Import: nflasha15_unpacked_unpacked\lib\libObj.so _ZN14ScalarDaemonIf16setPostEventFuncEPFvP5EventE
- Relocation: nflasha15_unpacked_unpacked\lib\libObj.so .rel.plt 0x013DCF70 -> _ZN14ScalarDaemonIf16setPostEventFuncEPFvP5EventE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C51F0 -> _ZN12SCALARDAEMON23SystemEventIssuerCommon16setPostEventFuncEPFvP5EventE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C6FA8 -> _ZN12SCALARDAEMON12ScalarDaemon16setPostEventFuncEPFvP5EventE (type 22)

## s_postEventFunc

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON23SystemEventIssuerCommon15s_postEventFuncE at 0x001D31F8, size 4, .bss
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001C7F48 -> _ZN12SCALARDAEMON23SystemEventIssuerCommon15s_postEventFuncE (type 21)

## SDEventMap

- Definitions: 21; imports: 0; references: 49
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D79EC, size 44, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap10getSDEventEmjRNS_11SD_EVENT_IDE at 0x000D6C30, size 196, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D79C8, size 36, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap23setGetSystemEventIdFuncEPFmPKcmE at 0x000D6660, size 52, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMapC1Ev at 0x000D6AD0, size 50, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap4lockEv at 0x000D66E0, size 14, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMapD2Ev at 0x000D711C, size 40, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap22getSDEventObserverListENS_11SD_EVENT_IDE at 0x000D6EC8, size 128, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D79AC, size 28, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdENS_9SYS_MODELEm at 0x000D66CC, size 20, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv at 0x000D3754, size 8, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMapC2Ev at 0x000D6AD0, size 50, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap6unlockEv at 0x000D66EE, size 14, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap5clearEv at 0x000D70C0, size 56, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap16s_getEventIdFuncE at 0x001D2FE8, size 4, .bss
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D7170, size 312, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap10getSDEventEmRNS_11SD_EVENT_IDE at 0x000D6CF4, size 18, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D78F8, size 180, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D77E4, size 276, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm at 0x000D6694, size 56, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMapD1Ev at 0x000D711C, size 40, .text
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001C8244 -> _ZN12SCALARDAEMON10SDEventMap16s_getEventIdFuncE (type 21)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C4DFC -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C53B4 -> _ZN12SCALARDAEMON10SDEventMapD1Ev (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C5654 -> _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C56A8 -> _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C6034 -> _ZN12SCALARDAEMON10SDEventMap5clearEv (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C6264 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C65DC -> _ZN12SCALARDAEMON10SDEventMap4lockEv (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C6784 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C6D0C -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C6EE0 -> _ZN12SCALARDAEMON10SDEventMapC1Ev (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C7068 -> _ZN12SCALARDAEMON10SDEventMap10getSDEventEmjRNS_11SD_EVENT_IDE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C7220 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C72A0 -> _ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C741C -> _ZN12SCALARDAEMON10SDEventMap23setGetSystemEventIdFuncEPFmPKcmE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C75B0 -> _ZN12SCALARDAEMON10SDEventMap22getSDEventObserverListENS_11SD_EVENT_IDE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C7884 -> _ZN12SCALARDAEMON10SDEventMap6unlockEv (type 22)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D79EC -> _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm 0x000CC264 at 0x000D7A00 (PLT, GOT 0x001C5654)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList 0x000D5AD4 -> _ZN12SCALARDAEMON10SDEventMap10getSDEventEmjRNS_11SD_EVENT_IDE 0x000D12F0 at 0x000D5AE2 (PLT, GOT 0x001C7068)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap10getSDEventEmjRNS_11SD_EVENT_IDE 0x000D6C30 -> _ZN12SCALARDAEMON10SDEventMap4lockEv 0x000CF270 at 0x000D6C40 (PLT, GOT 0x001C65DC)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15EventDispatcherC1Ev 0x000D6552 -> _ZN12SCALARDAEMON10SDEventMapC1Ev 0x000D0E34 at 0x000D6580 (PLT, GOT 0x001C6EE0)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D79C8 -> _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm 0x000CC264 at 0x000D79D8 (PLT, GOT 0x001C5654)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15EventDispatcherD2Ev 0x000D650C -> _ZN12SCALARDAEMON10SDEventMapD1Ev 0x000CBA40 at 0x000D651C (PLT, GOT 0x001C53B4)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDComEventC2ERKNS0_17InstanceParameterE 0x000F7A90 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 at 0x000F7B0E (PLT, GOT 0x001C7220)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDComEventC2ERKNS0_17InstanceParameterE 0x000F7A90 -> _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CC368 at 0x000F7B40 (PLT, GOT 0x001C56A8)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv 0x000EBF58 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 at 0x000EBF80 (PLT, GOT 0x001C7220)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv 0x000EBF58 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CF78C at 0x000EBF90 (PLT, GOT 0x001C6784)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE 0x000E6D6C -> _ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm 0x000CC264 at 0x000E6D8A (PLT, GOT 0x001C5654)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap22getSDEventObserverListENS_11SD_EVENT_IDE 0x000D6EC8 -> _ZN12SCALARDAEMON10SDEventMap4lockEv 0x000CF270 at 0x000D6EDA (PLT, GOT 0x001C65DC)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D79AC -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CA8AC at 0x000D79BC (PLT, GOT 0x001C4DFC)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15EventDispatcher15dispatchSDEventENS_11SD_EVENT_IDEPK9ParamList 0x000D5866 -> _ZN12SCALARDAEMON10SDEventMap22getSDEventObserverListENS_11SD_EVENT_IDE 0x000D232C at 0x000D5876 (PLT, GOT 0x001C75B0)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15EventDispatcher5clearEv 0x000D6130 -> _ZN12SCALARDAEMON10SDEventMap5clearEv 0x000CE100 at 0x000D613C (PLT, GOT 0x001C6034)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap5clearEv 0x000D70C0 -> _ZN12SCALARDAEMON10SDEventMap4lockEv 0x000CF270 at 0x000D70D8 (PLT, GOT 0x001C65DC)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 at 0x000EA2B4 (PLT, GOT 0x001C7220)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CE7BC at 0x000EA2D4 (PLT, GOT 0x001C6264)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CE7BC at 0x000EA2E0 (PLT, GOT 0x001C6264)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CE7BC at 0x000EA2EC (PLT, GOT 0x001C6264)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CA8AC at 0x000EA2FC (PLT, GOT 0x001C4DFC)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDComEventD1Ev 0x000F78E4 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 at 0x000F7978 (PLT, GOT 0x001C7220)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDComEventD1Ev 0x000F78E4 -> _ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D19C4 at 0x000F79A2 (PLT, GOT 0x001C72A0)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D7170 -> _ZN12SCALARDAEMON10SDEventMap4lockEv 0x000CF270 at 0x000D7182 (PLT, GOT 0x001C65DC)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON12ScalarDaemon17setGetEventIdFuncEPFmPKcmE 0x000D37F0 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 at 0x000D380E (PLT, GOT 0x001C7220)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON12ScalarDaemon17setGetEventIdFuncEPFmPKcmE 0x000D37F0 -> _ZN12SCALARDAEMON10SDEventMap23setGetSystemEventIdFuncEPFmPKcmE 0x000D1E58 at 0x000D3818 (PLT, GOT 0x001C741C)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15SystemModelInfo13registerEventEv 0x000EABD0 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 at 0x000EABFE (PLT, GOT 0x001C7220)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15SystemModelInfo13registerEventEv 0x000EABD0 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D089C at 0x000EAC2C (PLT, GOT 0x001C6D0C)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON12ScalarDaemon13importEventIdENS0_14IMPORTED_EVENTEm 0x000D384C -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 at 0x000D38E2 (PLT, GOT 0x001C7220)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D78F8 -> _ZN12SCALARDAEMON10SDEventMap4lockEv 0x000CF270 at 0x000D7932 (PLT, GOT 0x001C65DC)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D78F8 -> _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CC368 at 0x000D7992 (PLT, GOT 0x001C56A8)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D77E4 -> _ZN12SCALARDAEMON10SDEventMap4lockEv 0x000CF270 at 0x000D77F4 (PLT, GOT 0x001C65DC)

## registerEventObserver

- Definitions: 2; imports: 0; references: 5
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D7170, size 312, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D77E4, size 276, .text
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C56A8 -> _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C72A0 -> _ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDComEventC2ERKNS0_17InstanceParameterE 0x000F7A90 -> _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CC368 at 0x000F7B40 (PLT, GOT 0x001C56A8)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDComEventD1Ev 0x000F78E4 -> _ZN12SCALARDAEMON10SDEventMap23unregisterEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D19C4 at 0x000F79A2 (PLT, GOT 0x001C72A0)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D78F8 -> _ZN12SCALARDAEMON10SDEventMap21registerEventObserverENS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CC368 at 0x000D7992 (PLT, GOT 0x001C56A8)

## registerEventId

- Definitions: 4; imports: 0; references: 11
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D79EC, size 44, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D79C8, size 36, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D79AC, size 28, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE at 0x000D78F8, size 180, .text
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C4DFC -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C6264 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C6784 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C6D0C -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE (type 22)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv 0x000EBF58 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CF78C at 0x000EBF90 (PLT, GOT 0x001C6784)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D79AC -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CA8AC at 0x000D79BC (PLT, GOT 0x001C4DFC)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CE7BC at 0x000EA2D4 (PLT, GOT 0x001C6264)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CE7BC at 0x000EA2E0 (PLT, GOT 0x001C6264)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CE7BC at 0x000EA2EC (PLT, GOT 0x001C6264)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000CA8AC at 0x000EA2FC (PLT, GOT 0x001C4DFC)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15SystemModelInfo13registerEventEv 0x000EABD0 -> _ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE 0x000D089C at 0x000EAC2C (PLT, GOT 0x001C6D0C)

## dispatchSystemEvent

- Definitions: 2; imports: 0; references: 5
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList at 0x000D5AD4, size 124, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event at 0x000D5B50, size 208, .text
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C4A2C -> _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C6B64 -> _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event (type 22)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event 0x000D5B50 -> _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList 0x000C9CE4 at 0x000D5B9A (PLT, GOT 0x001C4A2C)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event 0x000D5B50 -> _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList 0x000C9CE4 at 0x000D5BEC (PLT, GOT 0x001C4A2C)
- Call: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON12ScalarDaemon21onSystemEventReceivedER5EventP8ViewBase 0x000D4CE8 -> _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event 0x000D0374 at 0x000D4D18 (PLT, GOT 0x001C6B64)

## onSystemEventReceived

- Definitions: 2; imports: 1; references: 3
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON12ScalarDaemon21onSystemEventReceivedER5EventP8ViewBase at 0x000D4CE8, size 72, .text
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN14ScalarDaemonIf21onSystemEventReceivedER5EventP8ViewBase at 0x000D3538, size 32, .text
- Import: nflasha15_unpacked_unpacked\lib\libObj.so _ZN14ScalarDaemonIf21onSystemEventReceivedER5EventP8ViewBase
- Relocation: nflasha15_unpacked_unpacked\lib\libObj.so .rel.plt 0x013DF30C -> _ZN14ScalarDaemonIf21onSystemEventReceivedER5EventP8ViewBase (type 22)
- Call: nflasha15_unpacked_unpacked\lib\libObj.so _ZN10ScalarView12EventHandlerEP5Eventm 0x0050623C -> _ZN14ScalarDaemonIf21onSystemEventReceivedER5EventP8ViewBase 0x00198400 at 0x00506294 (PLT, GOT 0x013DF30C)
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.plt 0x001C55F8 -> _ZN12SCALARDAEMON12ScalarDaemon21onSystemEventReceivedER5EventP8ViewBase (type 22)

## CameraEventFocusStartParamCb

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE at 0x000EE95C, size 116, .text
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D2710 -> _ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2)

## CameraEventFocusDoneEventCb

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE at 0x000F264C, size 968, .text
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D2724 -> _ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2)

## CameraEventFocusModeEventCb

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE at 0x000F0FA4, size 360, .text
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D22B8 -> _ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2)

## CameraEventAutoFocusModeEventCb

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE at 0x000F0E60, size 324, .text
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D22D8 -> _ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2)

## CameraEventAutoFocusAreaParamCb

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE at 0x000F0830, size 220, .text
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D23A0 -> _ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2)

## CameraEventFocusParamCb

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE at 0x000F3B10, size 300, .text
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D2614 -> _ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2)

## CameraEventFocusAreaInfoEventCb

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE at 0x000EE4F8, size 356, .text
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D2AA4 -> _ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2)

## CameraEventFocusStartParamList

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON30CameraEventFocusStartParamListE at 0x001D21CC, size 12, .data
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D270C -> _ZN12SCALARDAEMON30CameraEventFocusStartParamListE (type 2)

## CameraEventFocusDoneEventList

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON29CameraEventFocusDoneEventListE at 0x001D2008, size 12, .data
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D2720 -> _ZN12SCALARDAEMON29CameraEventFocusDoneEventListE (type 2)

## CameraEventFocusModeEventList

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON29CameraEventFocusModeEventListE at 0x001D1FA4, size 8, .data
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D22B4 -> _ZN12SCALARDAEMON29CameraEventFocusModeEventListE (type 2)

## CameraEventAutoFocusModeEventList

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE at 0x001D1FAC, size 8, .data
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D22D4 -> _ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE (type 2)

## CameraEventAutoFocusAreaParamList

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE at 0x001D21B8, size 12, .data
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D239C -> _ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE (type 2)

## CameraEventFocusParamList

- Definitions: 1; imports: 0; references: 1
- Definition: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so _ZN12SCALARDAEMON25CameraEventFocusParamListE at 0x001D20FC, size 12, .data
- Relocation: nflasha15_unpacked_unpacked\lib\libScalarDaemon.so .rel.dyn 0x001D2610 -> _ZN12SCALARDAEMON25CameraEventFocusParamListE (type 2)

## isPhaseDetectAF

- Definitions: 2; imports: 2; references: 7
- Definition: nflasha15_unpacked_unpacked\lib\libObj.so _ZN18WrapperSettingUtil15isPhaseDetectAFEv at 0x008693EC, size 92, .text
- Definition: nflasha15_unpacked_unpacked\lib\wrapperSettingUtil.so _ZN18WrapperSettingUtil15isPhaseDetectAFEv at 0x00003F48, size 92, .text
- Import: nflasha15_unpacked_unpacked\lib\cmn_view_processDataMgr.so _ZN18WrapperSettingUtil15isPhaseDetectAFEv
- Import: nflasha15_unpacked_unpacked\lib\viewUnified7.so _ZN18WrapperSettingUtil15isPhaseDetectAFEv
- Relocation: nflasha15_unpacked_unpacked\lib\cmn_view_processDataMgr.so .rel.plt 0x00088788 -> _ZN18WrapperSettingUtil15isPhaseDetectAFEv (type 22)
- Call: nflasha15_unpacked_unpacked\lib\cmn_view_processDataMgr.so _ZN44CmnViewProcessDataElementCustomExposureModes8getValueERi 0x0005C3D6 -> _ZN18WrapperSettingUtil15isPhaseDetectAFEv 0x00049D44 at 0x0005C4E6 (PLT, GOT 0x00088788)
- Call: nflasha15_unpacked_unpacked\lib\cmn_view_processDataMgr.so _ZN45CmnViewProcessDataElementCustomFocusMagnifier8execProcEv 0x0005F100 -> _ZN18WrapperSettingUtil15isPhaseDetectAFEv 0x00049D44 at 0x0005F132 (PLT, GOT 0x00088788)
- Call: nflasha15_unpacked_unpacked\lib\cmn_view_processDataMgr.so _ZN44CmnViewProcessDataElementCustomExposureModes16isValueGrayedOutEi 0x0005C2EC -> _ZN18WrapperSettingUtil15isPhaseDetectAFEv 0x00049D44 at 0x0005C3A0 (PLT, GOT 0x00088788)
- Call: nflasha15_unpacked_unpacked\lib\cmn_view_processDataMgr.so _ZN45CmnViewProcessDataElementCustomFocusMagnifier21isGrayedOutWithReasonERNS_29CUSTOMELEMENT_FOCUSMAG_REASONE 0x0005F1C4 -> _ZN18WrapperSettingUtil15isPhaseDetectAFEv 0x00049D44 at 0x0005F1FC (PLT, GOT 0x00088788)
- Relocation: nflasha15_unpacked_unpacked\lib\libObj.so .rel.plt 0x013DED98 -> _ZN18WrapperSettingUtil15isPhaseDetectAFEv (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\viewUnified7.so .rel.plt 0x000556E4 -> _ZN18WrapperSettingUtil15isPhaseDetectAFEv (type 22)

## getPhaseDetectSensorLensAdapter

- Definitions: 2; imports: 3; references: 6
- Definition: nflasha15_unpacked_unpacked\lib\libObj.so _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv at 0x0086E5D0, size 92, .text
- Definition: nflasha15_unpacked_unpacked\lib\viewUnified4.so _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv at 0x00061CC8, size 92, .text
- Import: nflasha15_unpacked_unpacked\lib\cmn_view_processDataMgr.so _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv
- Import: nflasha15_unpacked_unpacked\lib\viewUnified7.so _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv
- Import: nflasha15_unpacked_unpacked\lib\wrapperFocusArea.so _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv
- Relocation: nflasha15_unpacked_unpacked\lib\cmn_view_processDataMgr.so .rel.plt 0x00087FC0 -> _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv (type 22)
- Call: nflasha15_unpacked_unpacked\lib\cmn_view_processDataMgr.so _ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea24isFeatureContrastEnabledEv 0x00067C2C -> _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv 0x00048454 at 0x00067C30 (PLT, GOT 0x00087FC0)
- Relocation: nflasha15_unpacked_unpacked\lib\libObj.so .rel.plt 0x013DCD88 -> _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\viewUnified4.so .rel.plt 0x0018B8E8 -> _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\viewUnified7.so .rel.plt 0x00055488 -> _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\wrapperFocusArea.so .rel.plt 0x00009B5C -> _ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv (type 22)

## requestModelExecuteSetAfAreaModeFlex

- Definitions: 1; imports: 2; references: 4
- Definition: nflasha15_unpacked_unpacked\lib\libObj.so _ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib at 0x0086BF38, size 552, .text
- Import: nflasha15_unpacked_unpacked\lib\viewUnified4.so _ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib
- Import: nflasha15_unpacked_unpacked\lib\viewUnified7.so _ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib
- Relocation: nflasha15_unpacked_unpacked\lib\libObj.so .rel.plt 0x013DD0D8 -> _ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib (type 22)
- Call: nflasha15_unpacked_unpacked\lib\libObj.so _ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_ 0x0086C2A4 -> _ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib 0x00191510 at 0x0086C308 (PLT, GOT 0x013DD0D8)
- Relocation: nflasha15_unpacked_unpacked\lib\viewUnified4.so .rel.plt 0x0018BBE4 -> _ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\viewUnified7.so .rel.plt 0x00055574 -> _ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib (type 22)

## doSetTouchPointInRange

- Definitions: 1; imports: 1; references: 3
- Definition: nflasha15_unpacked_unpacked\lib\libObj.so _ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_ at 0x0086BCC4, size 120, .text
- Import: nflasha15_unpacked_unpacked\lib\viewUnified4.so _ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_
- Relocation: nflasha15_unpacked_unpacked\lib\libObj.so .rel.plt 0x013DF79C -> _ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_ (type 22)
- Call: nflasha15_unpacked_unpacked\lib\libObj.so _ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_ 0x0086C2A4 -> _ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_ 0x001992E4 at 0x0086C2E8 (PLT, GOT 0x013DF79C)
- Relocation: nflasha15_unpacked_unpacked\lib\viewUnified4.so .rel.plt 0x0018BF98 -> _ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_ (type 22)

## handleFlexSwitchingPoints

- Definitions: 1; imports: 2; references: 3
- Definition: nflasha15_unpacked_unpacked\lib\libObj.so _ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii at 0x0086C18C, size 280, .text
- Import: nflasha15_unpacked_unpacked\lib\viewUnified4.so _ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii
- Import: nflasha15_unpacked_unpacked\lib\viewUnified7.so _ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii
- Relocation: nflasha15_unpacked_unpacked\lib\libObj.so .rel.plt 0x013DE1F8 -> _ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\viewUnified4.so .rel.plt 0x0018C218 -> _ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii (type 22)
- Relocation: nflasha15_unpacked_unpacked\lib\viewUnified7.so .rel.plt 0x0005576C -> _ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii (type 22)

## Files

- nflasha15_unpacked_unpacked\lib\cmn_view_processDataMgr.so — symbols 2, relocations 2, calls 5, data-pointer candidates 0, mapped PLT entries 892
- nflasha15_unpacked_unpacked\lib\libObj.so — symbols 7, relocations 7, calls 3, data-pointer candidates 0, mapped PLT entries 2259
- nflasha15_unpacked_unpacked\lib\libScalarDaemon.so — symbols 42, relocations 36, calls 35, data-pointer candidates 0, mapped PLT entries 2529
- nflasha15_unpacked_unpacked\lib\viewUnified4.so — symbols 4, relocations 4, calls 0, data-pointer candidates 0, mapped PLT entries 495
- nflasha15_unpacked_unpacked\lib\viewUnified7.so — symbols 4, relocations 4, calls 0, data-pointer candidates 0, mapped PLT entries 254
- nflasha15_unpacked_unpacked\lib\wrapperFocusArea.so — symbols 1, relocations 1, calls 0, data-pointer candidates 0, mapped PLT entries 0
- nflasha15_unpacked_unpacked\lib\wrapperSettingUtil.so — symbols 1, relocations 0, calls 0, data-pointer candidates 0, mapped PLT entries 64

## Interpretation limits

- Imports and relocations prove a link-time reference, not runtime execution.
- Direct BL/BLX matches are static callsites, not proof of runtime reachability.
- Data-pointer matches are heuristic and require validation in context.
- Indirect calls, dynamic symbol lookup, stripped code, and unlabelled routines may be missed.
- No static match does not prove that a callback is never installed.
