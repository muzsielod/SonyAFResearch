# Sony A7 callback installation and event-table analysis

> Read-only local ARM ELF analysis. Reports references and relocation metadata, not firmware bytes.

- ELF files scanned: 644
- Files with relevant findings/errors: 13

## nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so

### Relevant PLT imports

- _ZN10ScalarView11SpecialOpenEiPKcS1_S1_b | PLT 0x000484B4 | GOT 0x00087FDC
- _ZN10ScalarView11SpecialOpenEP8ViewBaseiPKcS3_S3_b | PLT 0x0004A278 | GOT 0x0008892C

### Direct calls or tail branches

- _ZN42CmnViewProcessDataElementCustomOneTouchNFC8execProcEv 0x00066DF4: blx at 0x00066E2E -> _ZN10ScalarView11SpecialOpenEP8ViewBaseiPKcS3_S3_b 0x0004A278 | GOT 0x0008892C
- _ZN43CmnViewProcessDataElementCustomIntroduction8execProcEv 0x00062604: blx at 0x0006261C -> _ZN10ScalarView11SpecialOpenEiPKcS1_S1_b 0x000484B4 | GOT 0x00087FDC
- _ZN46CmnViewProcessDataElementCustomApplicationList8execProcEv 0x00050CEC: blx at 0x00050D04 -> _ZN10ScalarView11SpecialOpenEiPKcS1_S1_b 0x000484B4 | GOT 0x00087FDC

### Relevant dynamic relocations

- .rel.plt 0x00087FDC -> _ZN10ScalarView11SpecialOpenEiPKcS1_S1_b (type 22)
- .rel.plt 0x0008892C -> _ZN10ScalarView11SpecialOpenEP8ViewBaseiPKcS3_S3_b (type 22)

## nflasha15_unpacked_unpacked/lib/libInfraDlnaControl.so

### Relevant PLT imports

- _ZN14MintImsFactory21CreateEventDispatcherEP17MintFsmEventQueue | PLT 0x000288E4 | GOT 0x0007C5B8

### Relevant dynamic relocations

- .rel.dyn 0x0007B984 -> _ZN14MintImsFactory21CreateEventDispatcherEP17MintFsmEventQueue (type 2)
- .rel.plt 0x0007C5B8 -> _ZN14MintImsFactory21CreateEventDispatcherEP17MintFsmEventQueue (type 22)

## nflasha15_unpacked_unpacked/lib/libInfraMscServer.so

### Relevant PLT imports

- _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt | PLT 0x00003D50 | GOT 0x00012A10

### Direct calls or tail branches

- _ZN17MassStorageServerC1Ev 0x000044C0: blx at 0x00004524 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt 0x00003D50 | GOT 0x00012A10
- _ZN17MassStorageServerC2Ev 0x000044C0: blx at 0x00004524 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt 0x00003D50 | GOT 0x00012A10

### Relevant dynamic relocations

- .rel.plt 0x00012A10 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt (type 22)

## nflasha15_unpacked_unpacked/lib/libInfraMtpServer.so


### Relevant dynamic relocations

- .rel.plt 0x0002E024 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt (type 22)

## nflasha15_unpacked_unpacked/lib/libInfraRemote.so

### Relevant PLT imports

- _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt | PLT 0x00008938 | GOT 0x00010528

### Direct calls or tail branches

- _ZN14InfraRemoteUsbC1Ev 0x000094F8: blx at 0x00009562 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt 0x00008938 | GOT 0x00010528
- _ZN14InfraRemoteUsbC2Ev 0x000094F8: blx at 0x00009562 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt 0x00008938 | GOT 0x00010528

### Relevant dynamic relocations

- .rel.plt 0x00010528 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt (type 22)

## nflasha15_unpacked_unpacked/lib/libInfraUsbHostStorage.so

### Relevant PLT imports

- _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt | PLT 0x00002604 | GOT 0x0000C418

### Direct calls or tail branches

- _ZN11HostStorageC2Ev 0x00002ACC: blx at 0x00002B36 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt 0x00002604 | GOT 0x0000C418
- _ZN11HostStorageC1Ev 0x00002ACC: blx at 0x00002B36 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt 0x00002604 | GOT 0x0000C418

### Relevant dynamic relocations

- .rel.plt 0x0000C418 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt (type 22)

## nflasha15_unpacked_unpacked/lib/libmintx.so

### Relevant PLT imports

- _ZN22MintFsmEventDispatcherC2EP17MintFsmEventQueue | PLT 0x000C4834 | GOT 0x0016A318
- _ZN22MintImsEventDispatcherC1EP17MintFsmEventQueueii | PLT 0x000C51C0 | GOT 0x0016A62C
- _ZN22MintFsmEventDispatcherC2Ev | PLT 0x000C57EC | GOT 0x0016A82C
- _ZN22MintFsmEventDispatcher6AddFsmEP7MintFsm | PLT 0x000C7E40 | GOT 0x0016B488
- _ZN22MintFsmEventDispatcherD2Ev | PLT 0x000CA810 | GOT 0x0016C210
- _ZN22MintFsmEventDispatcher12StopDispatchEv | PLT 0x000CAA6C | GOT 0x0016C2D0
- _ZN22MintFsmEventDispatcher9RemoveFsmEP7MintFsm | PLT 0x000CAEB0 | GOT 0x0016C42C
- _ZN22MintFsmEventDispatcher13StartDispatchEv | PLT 0x000CB0CC | GOT 0x0016C4DC
- _ZN22MintImsEventDispatcherD1Ev | PLT 0x000CD2D4 | GOT 0x0016CFCC
- _ZN15MintImsLauncherC1EP11MsDBManagerP11MintHttpNacP22MintFsmEventDispatcherP24MintImsDeviceDescriptionP21MintImsServiceFactoryP17MintImsSSLauncher | PLT 0x000CD784 | GOT 0x0016D150
- _ZN22MintFsmEventDispatcherD1Ev | PLT 0x000CE06C | GOT 0x0016D434
- _ZN22MintFsmEventDispatcher4InitEv | PLT 0x000CEAE4 | GOT 0x0016D794

### Direct calls or tail branches

- _ZN22MintImsEventDispatcherC2EP17MintFsmEventQueueii 0x000E71F8: blx at 0x000E7206 -> _ZN22MintFsmEventDispatcherC2EP17MintFsmEventQueue 0x000C4834 | GOT 0x0016A318
- _ZN22MintImsEventDispatcher4InitEv 0x000E70CC: blx at 0x000E711E -> _ZN22MintFsmEventDispatcher4InitEv 0x000CEAE4 | GOT 0x0016D794
- _ZN22MintImsEventDispatcher12StopDispatchEv 0x000E707C: blx at 0x000E7082 -> _ZN22MintFsmEventDispatcher12StopDispatchEv 0x000CAA6C | GOT 0x0016C2D0
- _ZN22MintImsEventDispatcherC1Ev 0x000E723C: blx at 0x000E7244 -> _ZN22MintFsmEventDispatcherC2Ev 0x000C57EC | GOT 0x0016A82C
- _ZN14MintImsFactory10InitializeEv 0x000E7D9E: blx at 0x000E7E58 -> _ZN15MintImsLauncherC1EP11MsDBManagerP11MintHttpNacP22MintFsmEventDispatcherP24MintImsDeviceDescriptionP21MintImsServiceFactoryP17MintImsSSLauncher 0x000CD784 | GOT 0x0016D150
- _ZN14MintImsFactory10InitializeEv 0x000E7D9E: blx at 0x000E7E66 -> _ZN22MintFsmEventDispatcher6AddFsmEP7MintFsm 0x000C7E40 | GOT 0x0016B488
- _ZN14MintImsFactory21CreateEventDispatcherEP17MintFsmEventQueue 0x000E7C10: blx at 0x000E7C26 -> _ZN22MintImsEventDispatcherC1EP17MintFsmEventQueueii 0x000C51C0 | GOT 0x0016A62C
- _ZN22MintImsEventDispatcherC2Ev 0x000E723C: blx at 0x000E7244 -> _ZN22MintFsmEventDispatcherC2Ev 0x000C57EC | GOT 0x0016A82C
- _ZN22MintFsmEventDispatcherD0Ev 0x000E55C4: blx at 0x000E55CA -> _ZN22MintFsmEventDispatcherD1Ev 0x000CE06C | GOT 0x0016D434
- _ZN22MintImsEventDispatcherD0Ev 0x000E71DC: blx at 0x000E71E2 -> _ZN22MintImsEventDispatcherD1Ev 0x000CD2D4 | GOT 0x0016CFCC
- _ZN14MintImsFactory12freeInstanceEv 0x000E7CB8: blx at 0x000E7CEA -> _ZN22MintFsmEventDispatcher9RemoveFsmEP7MintFsm 0x000CAEB0 | GOT 0x0016C42C
- _ZN22MintImsEventDispatcherD1Ev 0x000E715C: blx at 0x000E71B0 -> _ZN22MintFsmEventDispatcherD2Ev 0x000CA810 | GOT 0x0016C210
- _ZN22MintImsEventDispatcherD1Ev 0x000E715C: blx at 0x000E71C2 -> _ZN22MintFsmEventDispatcherD2Ev 0x000CA810 | GOT 0x0016C210
- _ZN22MintImsEventDispatcherD2Ev 0x000E715C: blx at 0x000E71B0 -> _ZN22MintFsmEventDispatcherD2Ev 0x000CA810 | GOT 0x0016C210
- _ZN22MintImsEventDispatcherD2Ev 0x000E715C: blx at 0x000E71C2 -> _ZN22MintFsmEventDispatcherD2Ev 0x000CA810 | GOT 0x0016C210
- _ZN22MintImsEventDispatcherC1EP17MintFsmEventQueueii 0x000E71F8: blx at 0x000E7206 -> _ZN22MintFsmEventDispatcherC2EP17MintFsmEventQueue 0x000C4834 | GOT 0x0016A318

### Relevant dynamic relocations

- .rel.dyn 0x001629A4 -> _ZTI22MintFsmEventDispatcher (type 2)
- .rel.dyn 0x00162BF0 -> _ZTI22MintFsmEventDispatcher (type 2)
- .rel.dyn 0x001629A8 -> _ZN22MintFsmEventDispatcherD1Ev (type 2)
- .rel.dyn 0x001629AC -> _ZN22MintFsmEventDispatcherD0Ev (type 2)
- .rel.dyn 0x001629B0 -> _ZN22MintFsmEventDispatcher4InitEv (type 2)
- .rel.dyn 0x001629B4 -> _ZN22MintFsmEventDispatcher13StartDispatchEv (type 2)
- .rel.dyn 0x001629B8 -> _ZN22MintFsmEventDispatcher12StopDispatchEv (type 2)
- .rel.dyn 0x001629C4 -> _ZN22MintFsmEventDispatcher4LockEv (type 2)
- .rel.dyn 0x00162BB4 -> _ZN22MintFsmEventDispatcher4LockEv (type 2)
- .rel.dyn 0x001629C8 -> _ZN22MintFsmEventDispatcher6UnlockEv (type 2)
- .rel.dyn 0x00162BB8 -> _ZN22MintFsmEventDispatcher6UnlockEv (type 2)
- .rel.dyn 0x001629D4 -> _ZTS22MintFsmEventDispatcher (type 2)
- .rel.dyn 0x00162B94 -> _ZTI22MintImsEventDispatcher (type 2)
- .rel.dyn 0x00162BC8 -> _ZTI22MintImsEventDispatcher (type 2)
- .rel.dyn 0x00162B98 -> _ZN22MintImsEventDispatcherD1Ev (type 2)
- .rel.dyn 0x00162B9C -> _ZN22MintImsEventDispatcherD0Ev (type 2)
- .rel.dyn 0x00162BA0 -> _ZN22MintImsEventDispatcher4InitEv (type 2)
- .rel.dyn 0x00162BA4 -> _ZN22MintImsEventDispatcher13StartDispatchEv (type 2)
- .rel.dyn 0x00162BA8 -> _ZN22MintImsEventDispatcher12StopDispatchEv (type 2)
- .rel.dyn 0x00162BAC -> _ZN22MintImsEventDispatcher4WaitEv (type 2)
- .rel.dyn 0x00162BB0 -> _ZN22MintImsEventDispatcher6SignalEv (type 2)
- .rel.dyn 0x00162BBC -> _ZN22MintImsEventDispatcher3RunEv (type 2)
- .rel.dyn 0x00162BC0 -> _ZN22MintImsEventDispatcher4StopEv (type 2)
- .rel.dyn 0x00162BCC -> _ZThn56_N22MintImsEventDispatcherD1Ev (type 2)
- .rel.dyn 0x00162BD0 -> _ZThn56_N22MintImsEventDispatcherD0Ev (type 2)
- .rel.dyn 0x00162BD4 -> _ZThn56_N22MintImsEventDispatcher3RunEv (type 2)
- .rel.dyn 0x00162BD8 -> _ZThn56_N22MintImsEventDispatcher4StopEv (type 2)
- .rel.dyn 0x00162BE4 -> _ZTS22MintImsEventDispatcher (type 2)
- .rel.dyn 0x00162E1C -> _ZN14MintImsFactory21CreateEventDispatcherEP17MintFsmEventQueue (type 2)
- .rel.dyn 0x0016D7DC -> _ZTV22MintFsmEventDispatcher (type 21)
- .rel.dyn 0x0016D808 -> _ZTV22MintImsEventDispatcher (type 21)
- .rel.plt 0x0016A318 -> _ZN22MintFsmEventDispatcherC2EP17MintFsmEventQueue (type 22)
- .rel.plt 0x0016A62C -> _ZN22MintImsEventDispatcherC1EP17MintFsmEventQueueii (type 22)
- .rel.plt 0x0016A82C -> _ZN22MintFsmEventDispatcherC2Ev (type 22)
- .rel.plt 0x0016AB60 -> _ZN22MintFsmEventDispatcher7EnqueueERK12MintFsmEvent (type 22)
- .rel.plt 0x0016AF4C -> _ZN19MintImsNwIfListenerC1EP22MintFsmEventDispatcherP15MintNwIfMonitor (type 22)
- .rel.plt 0x0016B488 -> _ZN22MintFsmEventDispatcher6AddFsmEP7MintFsm (type 22)
- .rel.plt 0x0016C210 -> _ZN22MintFsmEventDispatcherD2Ev (type 22)
- .rel.plt 0x0016C2D0 -> _ZN22MintFsmEventDispatcher12StopDispatchEv (type 22)
- .rel.plt 0x0016C42C -> _ZN22MintFsmEventDispatcher9RemoveFsmEP7MintFsm (type 22)
- .rel.plt 0x0016C4DC -> _ZN22MintFsmEventDispatcher13StartDispatchEv (type 22)
- .rel.plt 0x0016CC3C -> _ZN16MintImsInterfaceC1EP22MintFsmEventDispatcherP19MintImsNwIfListener (type 22)
- .rel.plt 0x0016CFCC -> _ZN22MintImsEventDispatcherD1Ev (type 22)
- .rel.plt 0x0016D150 -> _ZN15MintImsLauncherC1EP11MsDBManagerP11MintHttpNacP22MintFsmEventDispatcherP24MintImsDeviceDescriptionP21MintImsServiceFactoryP17MintImsSSLauncher (type 22)
- .rel.plt 0x0016D434 -> _ZN22MintFsmEventDispatcherD1Ev (type 22)
- .rel.plt 0x0016D794 -> _ZN22MintFsmEventDispatcher4InitEv (type 22)

## nflasha15_unpacked_unpacked/lib/libObj.so

### Relevant PLT imports

- _ZN14ScalarDaemonIf16setPostEventFuncEPFvP5EventE | PLT 0x00191078 | GOT 0x013DCF70
- _ZN10ScalarView11SpecialOpenEiPKcS1_S1_b | PLT 0x00191764 | GOT 0x013DD190
- _ZN10ScalarView11SpecialOpenEP8ViewBaseiPKcS3_S3_b | PLT 0x00192364 | GOT 0x013DD544
- _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt | PLT 0x001977D0 | GOT 0x013DEF44
- _ZN14ScalarDaemonIf21onSystemEventReceivedER5EventP8ViewBase | PLT 0x00198400 | GOT 0x013DF30C

### Direct calls or tail branches

- _ZN10ScalarView12EventHandlerEP5Eventm 0x0050623C: blx at 0x00506294 -> _ZN14ScalarDaemonIf21onSystemEventReceivedER5EventP8ViewBase 0x00198400 | GOT 0x013DF30C

### Relevant dynamic relocations

- .rel.plt 0x013DCF70 -> _ZN14ScalarDaemonIf16setPostEventFuncEPFvP5EventE (type 22)
- .rel.plt 0x013DD190 -> _ZN10ScalarView11SpecialOpenEiPKcS1_S1_b (type 22)
- .rel.plt 0x013DD544 -> _ZN10ScalarView11SpecialOpenEP8ViewBaseiPKcS3_S3_b (type 22)
- .rel.plt 0x013DEF44 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt (type 22)
- .rel.plt 0x013DF30C -> _ZN14ScalarDaemonIf21onSystemEventReceivedER5EventP8ViewBase (type 22)

## nflasha15_unpacked_unpacked/lib/libScalarDaemon.so

### Relevant PLT imports

- _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList | PLT 0x000C9CE4 | GOT 0x001C4A2C
- _ZN12SCALARDAEMON15EventDispatcher16createSDComEventEv | PLT 0x000C9E38 | GOT 0x001C4A9C
- _ZN12SCALARDAEMON15EventDispatcher23releaseAllEventDispatchEj | PLT 0x000CA258 | GOT 0x001C4BF4
- _ZN12SCALARDAEMON15EventDispatcher20releaseEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE | PLT 0x000CA6A8 | GOT 0x001C4D58
- _ZN12SCALARDAEMON15EventDispatcher21createSDComEventGroupEv | PLT 0x000CA964 | GOT 0x001C4E38
- _ZN12SCALARDAEMON15EventDispatcherD1Ev | PLT 0x000CB3A4 | GOT 0x001C5190
- _ZN12SCALARDAEMON23SystemEventIssuerCommon16setPostEventFuncEPFvP5EventE | PLT 0x000CB4CC | GOT 0x001C51F0
- _ZN12SCALARDAEMON12ScalarDaemon21onSystemEventReceivedER5EventP8ViewBase | PLT 0x000CC148 | GOT 0x001C55F8
- _ZN12SCALARDAEMON15EventDispatcher5clearEv | PLT 0x000CE5E0 | GOT 0x001C61CC
- _ZN12SCALARDAEMON15EventDispatcher21deleteSDComEventGroupEv | PLT 0x000CEA78 | GOT 0x001C6348
- _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE | PLT 0x000CEAB4 | GOT 0x001C635C
- _ZN12SCALARDAEMON15EventDispatcher16dispatchKeyEventENS_8KEY_CODEENS_9KEY_STATEE | PLT 0x000CF024 | GOT 0x001C651C
- _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv | PLT 0x000CF17C | GOT 0x001C658C
- _ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv | PLT 0x000CFC08 | GOT 0x001C68F8
- _ZN12SCALARDAEMON15EventDispatcher4lockEv | PLT 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event | PLT 0x000D0374 | GOT 0x001C6B64
- _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv | PLT 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv | PLT 0x000D1028 | GOT 0x001C6F84
- _ZN12SCALARDAEMON12ScalarDaemon16setPostEventFuncEPFvP5EventE | PLT 0x000D1098 | GOT 0x001C6FA8
- _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv | PLT 0x000D1840 | GOT 0x001C7220
- _ZNK12SCALARDAEMON15EventDispatcher19showSDComEventStateEv | PLT 0x000D1C00 | GOT 0x001C7358
- _ZN12SCALARDAEMON15EventDispatcher6unlockEv | PLT 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList | PLT 0x000D25B4 | GOT 0x001C7684

### Direct calls or tail branches

- _ZN12SCALARDAEMON15EventDispatcher23releaseAllEventDispatchEj 0x000D630E: blx at 0x000D631C -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher23releaseAllEventDispatchEj 0x000D630E: blx at 0x000D63A2 -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON33CommandProcessorCameraTakePicture14AsyncProcessor7executeEv 0x00107CFC: blx at 0x00107DC4 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON12ScalarDaemonD1Ev 0x000D5360: blx at 0x000D5390 -> _ZN12SCALARDAEMON15EventDispatcherD1Ev 0x000CB3A4 | GOT 0x001C5190
- _ZN12SCALARDAEMON34CommandProcessorRegisterEventGroup13SyncProcessor7executeEv 0x000FCFA8: blx at 0x000FCFE6 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON34CommandProcessorRegisterEventGroup13SyncProcessor7executeEv 0x000FCFA8: blx at 0x000FCFEE -> _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE 0x000CEAB4 | GOT 0x001C635C
- _ZN12SCALARDAEMON29CommandProcessorRegisterEvent14AsyncProcessor7executeEv 0x000FD788: blx at 0x000FD7C2 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON29CommandProcessorRegisterEvent14AsyncProcessor7executeEv 0x000FD788: blx at 0x000FD7F4 -> _ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList 0x000D25B4 | GOT 0x001C7684
- _ZN12SCALARDAEMON12ScalarDaemon8finalizeEv 0x000D4B08: blx at 0x000D4B46 -> _ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv 0x000CFC08 | GOT 0x001C68F8
- _ZN12SCALARDAEMON12ScalarDaemon8finalizeEv 0x000D4B08: blx at 0x000D4B52 -> _ZN12SCALARDAEMON15EventDispatcher5clearEv 0x000CE5E0 | GOT 0x001C61CC
- _ZN12SCALARDAEMON25CommandProcessorShowState13SyncProcessor14showStateSDComEi 0x001294B8: blx at 0x001294C0 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON15EventDispatcherD2Ev 0x000D650C: blx at 0x000D6512 -> _ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv 0x000CFC08 | GOT 0x001C68F8
- _ZN12SCALARDAEMON10SDComEventC2ERKNS0_17InstanceParameterE 0x000F7A90: blx at 0x000F7B06 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON10SDComEventC2ERKNS0_17InstanceParameterE 0x000F7A90: blx at 0x000F7B0E -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 | GOT 0x001C7220
- _ZN12SCALARDAEMON15EventDispatcher20requestEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE 0x000D6460: blx at 0x000D6484 -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher20requestEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE 0x000D6460: blx at 0x000D64B6 -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON15EventDispatcher20requestEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE 0x000D6460: blx at 0x000D64DC -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON27CommandProcessorCloseCamera13SyncProcessor7executeEv 0x0010883C: blx at 0x001088B4 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON27CommandProcessorCloseCamera13SyncProcessor7executeEv 0x0010883C: blx at 0x001088C0 -> _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE 0x000CEAB4 | GOT 0x001C635C
- _ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv 0x000D5FCC: blx at 0x000D5FD4 -> _ZN12SCALARDAEMON15EventDispatcher21deleteSDComEventGroupEv 0x000CEA78 | GOT 0x001C6348
- _ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv 0x000D5FCC: blx at 0x000D5FDA -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv 0x000D5FCC: blx at 0x000D6030 -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv 0x000EBF58: blx at 0x000EBF7C -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv 0x000EBF58: blx at 0x000EBF80 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 | GOT 0x001C7220
- _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event 0x000D5B50: blx at 0x000D5B9A -> _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList 0x000C9CE4 | GOT 0x001C4A2C
- _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event 0x000D5B50: blx at 0x000D5BEC -> _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList 0x000C9CE4 | GOT 0x001C4A2C
- _ZN12SCALARDAEMON15EventDispatcher16createSDComEventEv 0x000D60A4: blx at 0x000D60B4 -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher16createSDComEventEv 0x000D60A4: blx at 0x000D60F4 -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON15EventDispatcher16createSDComEventEv 0x000D60A4: blx at 0x000D610A -> _ZN12SCALARDAEMON15EventDispatcher21createSDComEventGroupEv 0x000CA964 | GOT 0x001C4E38
- _ZN12SCALARDAEMON23SystemEventIssuerCommon12releaseModelENS_14SYS_MODEL_TREEE 0x000E6FC4: blx at 0x000E7070 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON26CommandProcessorOpenCamera9finishJobENS_10SD_RETCODEE 0x00109B64: blx at 0x00109C7C -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON26CommandProcessorOpenCamera9finishJobENS_10SD_RETCODEE 0x00109B64: blx at 0x00109C88 -> _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE 0x000CEAB4 | GOT 0x001C635C
- _ZN12SCALARDAEMON12ScalarDaemonD2Ev 0x000D5360: blx at 0x000D5390 -> _ZN12SCALARDAEMON15EventDispatcherD1Ev 0x000CB3A4 | GOT 0x001C5190
- _ZN12SCALARDAEMON39CommandProcessorCameraSetRecordingMedia14AsyncProcessor7executeEv 0x00114130: blx at 0x0011422A -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON39CommandProcessorCameraSetRecordingMedia14AsyncProcessor7executeEv 0x00114130: blx at 0x00114250 -> _ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList 0x000D25B4 | GOT 0x001C7684
- _ZN12SCALARDAEMON39CommandProcessorCameraSetRecordingMedia14AsyncProcessor7executeEv 0x00114130: blx at 0x00114364 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON39CommandProcessorCameraSetRecordingMedia14AsyncProcessor7executeEv 0x00114130: blx at 0x00114392 -> _ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList 0x000D25B4 | GOT 0x001C7684
- _ZN12SCALARDAEMON26CommandProcessorOpenCamera14AsyncProcessor23execPostSetInitForStillEv 0x001091FC: blx at 0x00109218 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON12ScalarDaemon30onClientDisconnectionRequestedEj 0x000D4C3C: blx at 0x000D4C64 -> _ZN12SCALARDAEMON15EventDispatcher23releaseAllEventDispatchEj 0x000CA258 | GOT 0x001C4BF4
- _ZN12SCALARDAEMON15EventDispatcher21deleteSDComEventGroupEv 0x000D5E9A: blx at 0x000D5EA2 -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher21deleteSDComEventGroupEv 0x000D5E9A: blx at 0x000D5F00 -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON15EventDispatcher5clearEv 0x000D6130: blx at 0x000D6142 -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher5clearEv 0x000D6130: blx at 0x000D617E -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON34CommandProcessorRegisterEventGroup14AsyncProcessor7executeEv 0x000FCEEC: blx at 0x000FCF28 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON34CommandProcessorRegisterEventGroup14AsyncProcessor7executeEv 0x000FCEEC: blx at 0x000FCF30 -> _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE 0x000CEAB4 | GOT 0x001C635C
- _ZN12SCALARDAEMON34CommandProcessorRegisterEventGroup14AsyncProcessor7executeEv 0x000FCEEC: blx at 0x000FCF60 -> _ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList 0x000D25B4 | GOT 0x001C7684
- _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290: blx at 0x000EA2AC -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290: blx at 0x000EA2B4 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 | GOT 0x001C7220
- _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000EA290: blx at 0x000EA32A -> _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv 0x000D1028 | GOT 0x001C6F84
- _ZN12SCALARDAEMON38CommandProcessorCameraSetFileEventMode14AsyncProcessor13registerEventEb 0x0011292C: blx at 0x0011293A -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON12ScalarDaemon21onSystemEventReceivedER5EventP8ViewBase 0x000D4CE8: blx at 0x000D4D18 -> _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event 0x000D0374 | GOT 0x001C6B64
- _ZN12SCALARDAEMON15EventDispatcher20initializeSDComEventEv 0x000D603C: blx at 0x000D6046 -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher20initializeSDComEventEv 0x000D603C: blx at 0x000D6084 -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON26CommandProcessorOpenCamera14AsyncProcessor14execPreSetInitEv 0x00109858: blx at 0x00109918 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON26CommandProcessorOpenCamera14AsyncProcessor14execPreSetInitEv 0x00109858: blx at 0x00109920 -> _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE 0x000CEAB4 | GOT 0x001C635C
- _ZN12SCALARDAEMON12ScalarDaemon9openSDComEv 0x000D3980: blx at 0x000D39A6 -> _ZN12SCALARDAEMON15EventDispatcher16createSDComEventEv 0x000C9E38 | GOT 0x001C4A9C
- _ZN12SCALARDAEMON10SDComEventD1Ev 0x000F78E4: blx at 0x000F7970 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON10SDComEventD1Ev 0x000F78E4: blx at 0x000F7978 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 | GOT 0x001C7220
- _ZN12SCALARDAEMON34CommandProcessorCameraStartPreview14AsyncProcessor7executeEv 0x001071F8: blx at 0x00107214 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON26CommandProcessorOpenCamera14AsyncProcessor23execPostSetInitForMovieEv 0x00109034: blx at 0x00109050 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON15EventDispatcher21createSDComEventGroupEv 0x000D5F0C: blx at 0x000D5F1A -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher21createSDComEventGroupEv 0x000D5F0C: blx at 0x000D5F92 -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON29CommandProcessorRegisterEvent13SyncProcessor7executeEv 0x000FD858: blx at 0x000FD892 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON29CommandProcessorRegisterEvent13SyncProcessor7executeEv 0x000FD858: blx at 0x000FD8F8 -> _ZN12SCALARDAEMON15EventDispatcher20releaseEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE 0x000CA6A8 | GOT 0x001C4D58
- _ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor7executeEv 0x00106AD0: blx at 0x00106B3E -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor7executeEv 0x00106AD0: blx at 0x00106B46 -> _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE 0x000CEAB4 | GOT 0x001C635C
- _ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor7executeEv 0x00106AD0: blx at 0x00106CE6 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor7executeEv 0x00106AD0: blx at 0x00106CFE -> _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE 0x000CEAB4 | GOT 0x001C635C
- _ZN12SCALARDAEMON10SDComEventC1ERKNS0_17InstanceParameterE 0x000F7A90: blx at 0x000F7B06 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON10SDComEventC1ERKNS0_17InstanceParameterE 0x000F7A90: blx at 0x000F7B0E -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 | GOT 0x001C7220
- _ZN12SCALARDAEMON40CommandProcessorSetScreenGainControlType14AsyncProcessor7executeEv 0x0012E8A0: blx at 0x0012E926 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON10DMMWrapper12osalCallbackEPvS1_ 0x000DA7B0: blx at 0x000DA8B2 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON12ScalarDaemon17setGetEventIdFuncEPFmPKcmE 0x000D37F0: blx at 0x000D380E -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 | GOT 0x001C7220
- _ZN12SCALARDAEMON12ScalarDaemon17setGetEventIdFuncEPFmPKcmE 0x000D37F0: blx at 0x000D3834 -> _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv 0x000CF17C | GOT 0x001C658C
- _ZN12SCALARDAEMON15EventDispatcherD1Ev 0x000D650C: blx at 0x000D6512 -> _ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv 0x000CFC08 | GOT 0x001C68F8
- _ZN12SCALARDAEMON10SDComEventD2Ev 0x000F78E4: blx at 0x000F7970 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON10SDComEventD2Ev 0x000F78E4: blx at 0x000F7978 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 | GOT 0x001C7220
- _ZN12SCALARDAEMON15SystemModelInfo13registerEventEv 0x000EABD0: blx at 0x000EABF6 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON15SystemModelInfo13registerEventEv 0x000EABD0: blx at 0x000EABFE -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 | GOT 0x001C7220
- _ZN12SCALARDAEMON12ScalarDaemon13importEventIdENS0_14IMPORTED_EVENTEm 0x000D384C: blx at 0x000D38E2 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv 0x000D1840 | GOT 0x001C7220
- _ZN12SCALARDAEMON15EventDispatcher20releaseEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE 0x000D63B4: blx at 0x000D63D8 -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher20releaseEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE 0x000D63B4: blx at 0x000D640A -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON15EventDispatcher20releaseEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE 0x000D63B4: blx at 0x000D6430 -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList 0x000D6220: blx at 0x000D6234 -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList 0x000D6220: blx at 0x000D628A -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEPK9ParamList 0x000D629A: blx at 0x000D62AA -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEPK9ParamList 0x000D629A: blx at 0x000D62FE -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON11SystemModel11notifyEventENS_11SD_EVENT_IDEPK9ParamList 0x000EC22C: blx at 0x000EC290 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv 0x000D0EC4 | GOT 0x001C6F10
- _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE 0x000D618A: blx at 0x000D619A -> _ZN12SCALARDAEMON15EventDispatcher4lockEv 0x000D01A4 | GOT 0x001C6ACC
- _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE 0x000D618A: blx at 0x000D61D4 -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680
- _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE 0x000D618A: blx at 0x000D6210 -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv 0x000D25A8 | GOT 0x001C7680

### Relevant dynamic relocations

- .rel.dyn 0x001C7F48 -> _ZN12SCALARDAEMON23SystemEventIssuerCommon15s_postEventFuncE (type 21)
- .rel.dyn 0x001C8328 -> _ZN12SCALARDAEMON16g_sdComEventListE (type 21)
- .rel.dyn 0x001C8350 -> _ZN12SCALARDAEMON21g_sdComEventGroupListE (type 21)
- .rel.dyn 0x001D22B0 -> _ZN12SCALARDAEMON26CameraEventFocusModeInitCbEv (type 2)
- .rel.dyn 0x001D22B8 -> _ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2)
- .rel.dyn 0x001D22D0 -> _ZN12SCALARDAEMON30CameraEventAutoFocusModeInitCbEv (type 2)
- .rel.dyn 0x001D22D8 -> _ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2)
- .rel.dyn 0x001D23A0 -> _ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2)
- .rel.dyn 0x001D2614 -> _ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2)
- .rel.dyn 0x001D2710 -> _ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2)
- .rel.dyn 0x001D2724 -> _ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2)
- .rel.dyn 0x001D2900 -> _ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2)
- .rel.dyn 0x001D2AA4 -> _ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE (type 2)
- .rel.dyn 0x001D2AAC -> _ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE (type 2)
- .rel.plt 0x001C4A2C -> _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventEmjPK9ParamList (type 22)
- .rel.plt 0x001C4A9C -> _ZN12SCALARDAEMON15EventDispatcher16createSDComEventEv (type 22)
- .rel.plt 0x001C4BF4 -> _ZN12SCALARDAEMON15EventDispatcher23releaseAllEventDispatchEj (type 22)
- .rel.plt 0x001C4D58 -> _ZN12SCALARDAEMON15EventDispatcher20releaseEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE (type 22)
- .rel.plt 0x001C4E38 -> _ZN12SCALARDAEMON15EventDispatcher21createSDComEventGroupEv (type 22)
- .rel.plt 0x001C5190 -> _ZN12SCALARDAEMON15EventDispatcherD1Ev (type 22)
- .rel.plt 0x001C51F0 -> _ZN12SCALARDAEMON23SystemEventIssuerCommon16setPostEventFuncEPFvP5EventE (type 22)
- .rel.plt 0x001C55F8 -> _ZN12SCALARDAEMON12ScalarDaemon21onSystemEventReceivedER5EventP8ViewBase (type 22)
- .rel.plt 0x001C5848 -> _ZN12SCALARDAEMON15EventDispatcherC1Ev (type 22)
- .rel.plt 0x001C5B1C -> _ZN12SCALARDAEMON15EventDispatcher15dispatchSDEventENS_11SD_EVENT_IDEPK9ParamList (type 22)
- .rel.plt 0x001C5DA0 -> _ZN12SCALARDAEMON15EventDispatcher20initializeSDComEventEv (type 22)
- .rel.plt 0x001C5E98 -> _ZN12SCALARDAEMON15EventDispatcher20requestEventDispatchEjN15ScalarDaemonMsg10MESSAGE_IDE (type 22)
- .rel.plt 0x001C61CC -> _ZN12SCALARDAEMON15EventDispatcher5clearEv (type 22)
- .rel.plt 0x001C6348 -> _ZN12SCALARDAEMON15EventDispatcher21deleteSDComEventGroupEv (type 22)
- .rel.plt 0x001C635C -> _ZN12SCALARDAEMON15EventDispatcher18getSDComEventGroupEN15ScalarDaemonMsg10MESSAGE_IDE (type 22)
- .rel.plt 0x001C651C -> _ZN12SCALARDAEMON15EventDispatcher16dispatchKeyEventENS_8KEY_CODEENS_9KEY_STATEE (type 22)
- .rel.plt 0x001C658C -> _ZN12SCALARDAEMON16SystemModelGroup22registerAllModelEventsEv (type 22)
- .rel.plt 0x001C68F8 -> _ZN12SCALARDAEMON15EventDispatcher16deleteSDComEventEv (type 22)
- .rel.plt 0x001C6ACC -> _ZN12SCALARDAEMON15EventDispatcher4lockEv (type 22)
- .rel.plt 0x001C6B64 -> _ZN12SCALARDAEMON15EventDispatcher19dispatchSystemEventER5Event (type 22)
- .rel.plt 0x001C6F10 -> _ZNK12SCALARDAEMON12ScalarDaemon18getEventDispatcherEv (type 22)
- .rel.plt 0x001C6F84 -> _ZN12SCALARDAEMON11SystemModel19registerModelEventsEv (type 22)
- .rel.plt 0x001C6FA8 -> _ZN12SCALARDAEMON12ScalarDaemon16setPostEventFuncEPFvP5EventE (type 22)
- .rel.plt 0x001C7220 -> _ZNK12SCALARDAEMON15EventDispatcher13getSDEventMapEv (type 22)
- .rel.plt 0x001C7358 -> _ZNK12SCALARDAEMON15EventDispatcher19showSDComEventStateEv (type 22)
- .rel.plt 0x001C7680 -> _ZN12SCALARDAEMON15EventDispatcher6unlockEv (type 22)
- .rel.plt 0x001C7684 -> _ZN12SCALARDAEMON15EventDispatcher18dispatchSDComEventEN15ScalarDaemonMsg10MESSAGE_IDEjPK9ParamList (type 22)

### Event table: _ZN12SCALARDAEMON21g_sdComEventGroupListE
- Address: 0x001D2270; size: 24 bytes; relocations: 2

- +0x0004 (0x001D2274) ->  [.rel.dyn, type 23]
- +0x000C (0x001D227C) ->  [.rel.dyn, type 23]

### Event table: _ZN12SCALARDAEMON16g_sdComEventListE
- Address: 0x001D25C8; size: 1512 bytes; relocations: 140

- +0x0024 (0x001D25EC) -> _ZN12SCALARDAEMON27CameraEventShutterEventListE [.rel.dyn, type 2]
- +0x0028 (0x001D25F0) -> _ZN12SCALARDAEMON25CameraEventShutterEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0048 (0x001D2610) -> _ZN12SCALARDAEMON25CameraEventFocusParamListE [.rel.dyn, type 2]
- +0x004C (0x001D2614) -> _ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x0078 (0x001D2640) -> _ZN12SCALARDAEMON35CameraEventCompressedImageEventListE [.rel.dyn, type 2]
- +0x007C (0x001D2644) -> _ZN12SCALARDAEMON33CameraEventCompressedImageEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0094 (0x001D265C) -> _ZN12SCALARDAEMON28CameraEventApertureEventListE [.rel.dyn, type 2]
- +0x0098 (0x001D2660) -> _ZN12SCALARDAEMON26CameraEventApertureEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x00B0 (0x001D2678) -> _ZN12SCALARDAEMON32CameraEventShutterSpeedEventListE [.rel.dyn, type 2]
- +0x00B4 (0x001D267C) -> _ZN12SCALARDAEMON30CameraEventShutterSpeedEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x00D4 (0x001D269C) -> _ZN12SCALARDAEMON35CameraEventAutoReviewStartParamListE [.rel.dyn, type 2]
- +0x00D8 (0x001D26A0) -> _ZN12SCALARDAEMON33CameraEventAutoReviewStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x00E8 (0x001D26B0) -> _ZN12SCALARDAEMON34CameraEventAutoReviewInfoEventListE [.rel.dyn, type 2]
- +0x00EC (0x001D26B4) -> _ZN12SCALARDAEMON32CameraEventAutoReviewInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0100 (0x001D26C8) -> _ZN12SCALARDAEMON29CameraEventPreviewStartInitCbEv [.rel.dyn, type 2]
- +0x0104 (0x001D26CC) -> _ZN12SCALARDAEMON32CameraEventPreviewStartEventListE [.rel.dyn, type 2]
- +0x0108 (0x001D26D0) -> _ZN12SCALARDAEMON30CameraEventPreviewStartEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0120 (0x001D26E8) -> _ZN12SCALARDAEMON38CameraEventAutoISOSensitivityEventListE [.rel.dyn, type 2]
- +0x0124 (0x001D26EC) -> _ZN12SCALARDAEMON36CameraEventAutoISOSensitivityEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0128 (0x001D26F0) -> _ZN12SCALARDAEMON38CameraEventAutoISOSensitivityParamListE [.rel.dyn, type 2]
- +0x012C (0x001D26F4) -> _ZN12SCALARDAEMON36CameraEventAutoISOSensitivityParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x0144 (0x001D270C) -> _ZN12SCALARDAEMON30CameraEventFocusStartParamListE [.rel.dyn, type 2]
- +0x0148 (0x001D2710) -> _ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x0158 (0x001D2720) -> _ZN12SCALARDAEMON29CameraEventFocusDoneEventListE [.rel.dyn, type 2]
- +0x015C (0x001D2724) -> _ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0174 (0x001D273C) -> _ZN12SCALARDAEMON35CameraEventPreviewDetectedEventListE [.rel.dyn, type 2]
- +0x0178 (0x001D2740) -> _ZN12SCALARDAEMON33CameraEventPreviewDetectedEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0190 (0x001D2758) -> _ZN12SCALARDAEMON32CameraEventFaceDetectedEventListE [.rel.dyn, type 2]
- +0x0194 (0x001D275C) -> _ZN12SCALARDAEMON30CameraEventFaceDetectedEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x01A8 (0x001D2770) -> _ZN12SCALARDAEMON28CameraEventFocalLengthInitCbEv [.rel.dyn, type 2]
- +0x01AC (0x001D2774) -> _ZN12SCALARDAEMON31CameraEventFocalLengthEventListE [.rel.dyn, type 2]
- +0x01B0 (0x001D2778) -> _ZN12SCALARDAEMON29CameraEventFocalLengthEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x01C8 (0x001D2790) -> _ZN12SCALARDAEMON40CameraEventDirectShutterStoppedEventListE [.rel.dyn, type 2]
- +0x01CC (0x001D2794) -> _ZN12SCALARDAEMON38CameraEventDirectShutterStoppedEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x01E4 (0x001D27AC) -> _ZN12SCALARDAEMON35CameraEventCustomWbCaptureEventListE [.rel.dyn, type 2]
- +0x01E8 (0x001D27B0) -> _ZN12SCALARDAEMON33CameraEventCustomWbCaptureEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x01FC (0x001D27C4) -> _ZN12SCALARDAEMON26CameraEventEquipmentInitCbEv [.rel.dyn, type 2]
- +0x0200 (0x001D27C8) -> _ZN12SCALARDAEMON29CameraEventEquipmentEventListE [.rel.dyn, type 2]
- +0x0204 (0x001D27CC) -> _ZN12SCALARDAEMON27CameraEventEquipmentEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0208 (0x001D27D0) -> _ZN12SCALARDAEMON29CameraEventEquipmentParamListE [.rel.dyn, type 2]
- +0x020C (0x001D27D4) -> _ZN12SCALARDAEMON27CameraEventEquipmentParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x021C (0x001D27E4) -> _ZN12SCALARDAEMON38CameraSequenceEventRawCaptureEventListE [.rel.dyn, type 2]
- +0x0220 (0x001D27E8) -> _ZN12SCALARDAEMON36CameraSequenceEventRawCaptureEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0238 (0x001D2800) -> _ZN12SCALARDAEMON43CameraSequenceEventPreviewSaNotifyEventListE [.rel.dyn, type 2]
- +0x023C (0x001D2804) -> _ZN12SCALARDAEMON41CameraSequenceEventPreviewSaNotifyEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0254 (0x001D281C) -> _ZN12SCALARDAEMON40CameraSequenceEventPreviewErrorEventListE [.rel.dyn, type 2]
- +0x0258 (0x001D2820) -> _ZN12SCALARDAEMON38CameraSequenceEventPreviewErrorEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0270 (0x001D2838) -> _ZN12SCALARDAEMON15SensorEventListE [.rel.dyn, type 2]
- +0x0274 (0x001D283C) -> _ZN12SCALARDAEMON19SensorEventCallbackENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0288 (0x001D2850) -> _ZN12SCALARDAEMON14MediaEventInitEv [.rel.dyn, type 2]
- +0x028C (0x001D2854) -> _ZN12SCALARDAEMON14MediaEventListE [.rel.dyn, type 2]
- +0x0290 (0x001D2858) -> _ZN12SCALARDAEMON12MediaEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0294 (0x001D285C) -> _ZN12SCALARDAEMON19MediaEventParamListE [.rel.dyn, type 2]
- +0x0298 (0x001D2860) -> _ZN12SCALARDAEMON21MediaEventParamListCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x02B0 (0x001D2878) -> _ZN12SCALARDAEMON21DisplayEventParamListE [.rel.dyn, type 2]
- +0x02B4 (0x001D287C) -> _ZN12SCALARDAEMON23DisplayEventParamListCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x02C4 (0x001D288C) -> _ZN12SCALARDAEMON17GridLineEventListE [.rel.dyn, type 2]
- +0x02C8 (0x001D2890) -> _ZN12SCALARDAEMON21GridLineEventCallbackENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x02DC (0x001D28A4) -> _ZN12SCALARDAEMON19CautionUpdateInitCbEv [.rel.dyn, type 2]
- +0x02E0 (0x001D28A8) -> _ZN12SCALARDAEMON22CautionUpdateEventListE [.rel.dyn, type 2]
- +0x02E4 (0x001D28AC) -> _ZN12SCALARDAEMON20CautionUpdateEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x02F8 (0x001D28C0) -> _ZN12SCALARDAEMON29CautionEventTemperatureInitCbEv [.rel.dyn, type 2]
- +0x02FC (0x001D28C4) -> _ZN12SCALARDAEMON32CautionEventTemperatureEventListE [.rel.dyn, type 2]
- +0x0300 (0x001D28C8) -> _ZN12SCALARDAEMON30CautionEventTemperatureEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0318 (0x001D28E0) -> _ZN12SCALARDAEMON31CameraEventFlashChargeEventListE [.rel.dyn, type 2]
- +0x031C (0x001D28E4) -> _ZN12SCALARDAEMON29CameraEventFlashChargeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0320 (0x001D28E8) -> _ZN12SCALARDAEMON31CameraEventFlashChargeParamListE [.rel.dyn, type 2]
- +0x0324 (0x001D28EC) -> _ZN12SCALARDAEMON29CameraEventFlashChargeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x0334 (0x001D28FC) -> _ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE [.rel.dyn, type 2]
- +0x0338 (0x001D2900) -> _ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0350 (0x001D2918) -> _ZN12SCALARDAEMON27CameraEventAeRangeEventListE [.rel.dyn, type 2]
- +0x0354 (0x001D291C) -> _ZN12SCALARDAEMON25CameraEventAeRangeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x036C (0x001D2934) -> _ZN12SCALARDAEMON33CameraEventMeteringRangeEventListE [.rel.dyn, type 2]
- +0x0370 (0x001D2938) -> _ZN12SCALARDAEMON31CameraEventMeteringRangeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0374 (0x001D293C) -> _ZN12SCALARDAEMON33CameraEventMeteringRangeParamListE [.rel.dyn, type 2]
- +0x0378 (0x001D2940) -> _ZN12SCALARDAEMON31CameraEventMeteringRangeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x0384 (0x001D294C) -> _ZN12SCALARDAEMON29CameraEventEvDifferenceInitCbEv [.rel.dyn, type 2]
- +0x0388 (0x001D2950) -> _ZN12SCALARDAEMON32CameraEventEvDifferenceEventListE [.rel.dyn, type 2]
- +0x038C (0x001D2954) -> _ZN12SCALARDAEMON30CameraEventEvDifferenceEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x03A4 (0x001D296C) -> _ZN12SCALARDAEMON34CameraEventRecordingMediaEventListE [.rel.dyn, type 2]
- +0x03A8 (0x001D2970) -> _ZN12SCALARDAEMON32CameraEventRecordingMediaEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x03C0 (0x001D2988) -> _ZN12SCALARDAEMON32CameraEventAutoEmissionEventListE [.rel.dyn, type 2]
- +0x03C4 (0x001D298C) -> _ZN12SCALARDAEMON30CameraEventAutoEmissionEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x03C8 (0x001D2990) -> _ZN12SCALARDAEMON32CameraEventAutoEmissionParamListE [.rel.dyn, type 2]
- +0x03CC (0x001D2994) -> _ZN12SCALARDAEMON30CameraEventAutoEmissionParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x03D8 (0x001D29A0) -> _ZN12SCALARDAEMON17SystemStateInitCbEv [.rel.dyn, type 2]
- +0x03DC (0x001D29A4) -> _ZN12SCALARDAEMON20SystemStateEventListE [.rel.dyn, type 2]
- +0x03E0 (0x001D29A8) -> _ZN12SCALARDAEMON18SystemStateEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x03F8 (0x001D29C0) -> _ZN12SCALARDAEMON33CameraEventAutoSceneModeEventListE [.rel.dyn, type 2]
- +0x03FC (0x001D29C4) -> _ZN12SCALARDAEMON31CameraEventAutoSceneModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0400 (0x001D29C8) -> _ZN12SCALARDAEMON33CameraEventAutoSceneModeParamListE [.rel.dyn, type 2]
- +0x0404 (0x001D29CC) -> _ZN12SCALARDAEMON31CameraEventAutoSceneModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x0414 (0x001D29DC) -> _ZN12SCALARDAEMON29CameraEventPowerZoomEventListE [.rel.dyn, type 2]
- +0x0418 (0x001D29E0) -> _ZN12SCALARDAEMON27CameraEventPowerZoomEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x041C (0x001D29E4) -> _ZN12SCALARDAEMON29CameraEventPowerZoomParamListE [.rel.dyn, type 2]
- +0x0420 (0x001D29E8) -> _ZN12SCALARDAEMON27CameraEventPowerZoomParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x0438 (0x001D2A00) -> _ZN12SCALARDAEMON25DisplayOSDStatusParamListE [.rel.dyn, type 2]
- +0x043C (0x001D2A04) -> _ZN12SCALARDAEMON27DisplayOSDStatusParamListCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x044C (0x001D2A14) -> _ZN12SCALARDAEMON32CameraEventProgramShiftEventListE [.rel.dyn, type 2]
- +0x0450 (0x001D2A18) -> _ZN12SCALARDAEMON30CameraEventProgramShiftEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0464 (0x001D2A2C) -> _ZN12SCALARDAEMON29CameraEventZoomPositionInitCbEv [.rel.dyn, type 2]
- +0x0468 (0x001D2A30) -> _ZN12SCALARDAEMON32CameraEventZoomPositionEventListE [.rel.dyn, type 2]
- +0x046C (0x001D2A34) -> _ZN12SCALARDAEMON30CameraEventZoomPositionEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0484 (0x001D2A4C) -> _ZN12SCALARDAEMON32CameraEventAutoApscModeEventListE [.rel.dyn, type 2]
- +0x0488 (0x001D2A50) -> _ZN12SCALARDAEMON30CameraEventAutoApscModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x048C (0x001D2A54) -> _ZN12SCALARDAEMON32CameraEventAutoApscModeParamListE [.rel.dyn, type 2]
- +0x0490 (0x001D2A58) -> _ZN12SCALARDAEMON30CameraEventAutoApscModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x049C (0x001D2A64) -> _ZN12SCALARDAEMON31CameraEventPrvwMagChangedInitCbEv [.rel.dyn, type 2]
- +0x04A0 (0x001D2A68) -> _ZN12SCALARDAEMON34CameraEventPrvwMagChangedEventListE [.rel.dyn, type 2]
- +0x04A4 (0x001D2A6C) -> _ZN12SCALARDAEMON32CameraEventPrvwMagChangedEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x04BC (0x001D2A84) -> _ZN12SCALARDAEMON31CameraEventPrvwMagInfoEventListE [.rel.dyn, type 2]
- +0x04C0 (0x001D2A88) -> _ZN12SCALARDAEMON30CameraEventPrvwMagInfodEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x04D8 (0x001D2AA0) -> _ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE [.rel.dyn, type 2]
- +0x04DC (0x001D2AA4) -> _ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x04E0 (0x001D2AA8) -> _ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE [.rel.dyn, type 2]
- +0x04E4 (0x001D2AAC) -> _ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x04F0 (0x001D2AB8) -> _ZN12SCALARDAEMON30MovieEventStartRecordingInitCbEv [.rel.dyn, type 2]
- +0x04F4 (0x001D2ABC) -> _ZN12SCALARDAEMON33MovieEventStartRecordingEventListE [.rel.dyn, type 2]
- +0x04F8 (0x001D2AC0) -> _ZN12SCALARDAEMON31MovieEventStartRecordingEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x050C (0x001D2AD4) -> _ZN12SCALARDAEMON29MovieEventStopRecordingInitCbEv [.rel.dyn, type 2]
- +0x0510 (0x001D2AD8) -> _ZN12SCALARDAEMON32MovieEventStopRecordingEventListE [.rel.dyn, type 2]
- +0x0514 (0x001D2ADC) -> _ZN12SCALARDAEMON30MovieEventStopRecordingEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0528 (0x001D2AF0) -> _ZN12SCALARDAEMON28MovieEventStartWritingInitCbEv [.rel.dyn, type 2]
- +0x052C (0x001D2AF4) -> _ZN12SCALARDAEMON31MovieEventStartWritingEventListE [.rel.dyn, type 2]
- +0x0530 (0x001D2AF8) -> _ZN12SCALARDAEMON29MovieEventStartWritingEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0544 (0x001D2B0C) -> _ZN12SCALARDAEMON31MovieEventCompleteWritingInitCbEv [.rel.dyn, type 2]
- +0x0548 (0x001D2B10) -> _ZN12SCALARDAEMON34MovieEventCompleteWritingEventListE [.rel.dyn, type 2]
- +0x054C (0x001D2B14) -> _ZN12SCALARDAEMON32MovieEventCompleteWritingEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x0560 (0x001D2B28) -> _ZN12SCALARDAEMON23MovieEventRecTimeInitCbEv [.rel.dyn, type 2]
- +0x0564 (0x001D2B2C) -> _ZN12SCALARDAEMON26MovieEventRecTimeEventListE [.rel.dyn, type 2]
- +0x0568 (0x001D2B30) -> _ZN12SCALARDAEMON24MovieEventRecTimeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x057C (0x001D2B44) -> _ZN12SCALARDAEMON25MovieEventRecRemainInitCbEv [.rel.dyn, type 2]
- +0x0580 (0x001D2B48) -> _ZN12SCALARDAEMON28MovieEventRecRemainEventListE [.rel.dyn, type 2]
- +0x0584 (0x001D2B4C) -> _ZN12SCALARDAEMON26MovieEventRecRemainEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x059C (0x001D2B64) -> _ZN12SCALARDAEMON34CameraEventAutoCameraGainEventListE [.rel.dyn, type 2]
- +0x05A0 (0x001D2B68) -> _ZN12SCALARDAEMON32CameraEventAutoCameraGainEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]
- +0x05A4 (0x001D2B6C) -> _ZN12SCALARDAEMON34CameraEventAutoCameraGainParamListE [.rel.dyn, type 2]
- +0x05A8 (0x001D2B70) -> _ZN12SCALARDAEMON32CameraEventAutoCameraGainParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE [.rel.dyn, type 2]
- +0x05B8 (0x001D2B80) -> _ZN12SCALARDAEMON39CameraEventProperExposureLevelEventListE [.rel.dyn, type 2]
- +0x05BC (0x001D2B84) -> _ZN12SCALARDAEMON37CameraEventProperExposureLevelEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE [.rel.dyn, type 2]

## nflasha15_unpacked_unpacked/lib/libUsbAppDlSvr.so

### Relevant PLT imports

- _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt | PLT 0x00008ED8 | GOT 0x0001FE6C

### Relevant dynamic relocations

- .rel.plt 0x0001FE6C -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt (type 22)

## nflasha15_unpacked_unpacked/lib/libUsbControl.so

### Relevant PLT imports

- _ZN3UFW3Fsm11handleEventEPKNS_18FsmEventDispatcherEiPiPPFvPS0_iPvE | PLT 0x0000926C | GOT 0x0001F4B0
- _ZN3UFW3Fsm7doEntryEPKNS_18FsmEventDispatcherE | PLT 0x0000934C | GOT 0x0001F4F8
- _ZN3UFW3Fsm6doExitEPKNS_18FsmEventDispatcherE | PLT 0x00009858 | GOT 0x0001F688
- _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt | PLT 0x00009970 | GOT 0x0001F6E0

### Direct calls or tail branches

- _ZN10UsbControlC1Ev 0x0001204C: blx at 0x00012164 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt 0x00009970 | GOT 0x0001F6E0
- _ZN10UsbControlC2Ev 0x0001204C: blx at 0x00012164 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt 0x00009970 | GOT 0x0001F6E0
- _ZN3UFW3Fsm6doExitEPKNS_18FsmEventDispatcherE 0x0000AB04: blx at 0x0000AB1A -> _ZN3UFW3Fsm11handleEventEPKNS_18FsmEventDispatcherEiPiPPFvPS0_iPvE 0x0000926C | GOT 0x0001F4B0
- _ZN3UFW3Fsm11executeMainEi 0x0000AB3A: blx at 0x0000AB62 -> _ZN3UFW3Fsm11handleEventEPKNS_18FsmEventDispatcherEiPiPPFvPS0_iPvE 0x0000926C | GOT 0x0001F4B0
- _ZN3UFW3Fsm11executeMainEi 0x0000AB3A: blx at 0x0000AB8A -> _ZN3UFW3Fsm6doExitEPKNS_18FsmEventDispatcherE 0x00009858 | GOT 0x0001F688
- _ZN3UFW3Fsm11executeMainEi 0x0000AB3A: blx at 0x0000ABA2 -> _ZN3UFW3Fsm6doExitEPKNS_18FsmEventDispatcherE 0x00009858 | GOT 0x0001F688
- _ZN3UFW3Fsm11executeMainEi 0x0000AB3A: blx at 0x0000ABBE -> _ZN3UFW3Fsm7doEntryEPKNS_18FsmEventDispatcherE 0x0000934C | GOT 0x0001F4F8
- _ZN3UFW3Fsm7doEntryEPKNS_18FsmEventDispatcherE 0x0000AACE: blx at 0x0000AAE4 -> _ZN3UFW3Fsm11handleEventEPKNS_18FsmEventDispatcherEiPiPPFvPS0_iPvE 0x0000926C | GOT 0x0001F4B0

### Relevant dynamic relocations

- .rel.plt 0x0001F4B0 -> _ZN3UFW3Fsm11handleEventEPKNS_18FsmEventDispatcherEiPiPPFvPS0_iPvE (type 22)
- .rel.plt 0x0001F4F8 -> _ZN3UFW3Fsm7doEntryEPKNS_18FsmEventDispatcherE (type 22)
- .rel.plt 0x0001F688 -> _ZN3UFW3Fsm6doExitEPKNS_18FsmEventDispatcherE (type 22)
- .rel.plt 0x0001F6E0 -> _ZN3UFW3FsmC1EPKcPPKNS_18FsmEventDispatcherEPvt (type 22)

## nflasha15_unpacked_unpacked/lib/viewUnified6.so

### Relevant PLT imports

- _ZN10ScalarView21RecoverFactorySettingEv | PLT 0x0000EF48 | GOT 0x0005C408

### Relevant dynamic relocations

- .rel.plt 0x0005C408 -> _ZN10ScalarView21RecoverFactorySettingEv (type 22)

## nflasha15_unpacked_unpacked/lib/viewUnified8.so

### Relevant PLT imports

- _ZN10ScalarView6CreateEP8ViewBaseiPKcPKti | PLT 0x0000C1F8 | GOT 0x0003F5C4
- _ZN10ScalarView17TriggerTableEventEm | PLT 0x0000C478 | GOT 0x0003F688
- _ZN10ScalarView7DestroyEPS_ | PLT 0x0000C68C | GOT 0x0003F730
- _ZN10ScalarView12EventHandlerEP5Eventm | PLT 0x0000C984 | GOT 0x0003F820

### Relevant dynamic relocations

- .rel.plt 0x0003F5C4 -> _ZN10ScalarView6CreateEP8ViewBaseiPKcPKti (type 22)
- .rel.plt 0x0003F688 -> _ZN10ScalarView17TriggerTableEventEm (type 22)
- .rel.plt 0x0003F730 -> _ZN10ScalarView7DestroyEPS_ (type 22)
- .rel.plt 0x0003F820 -> _ZN10ScalarView12EventHandlerEP5Eventm (type 22)

## Interpretation limits

- A PLT import is a link dependency; only a branch or pointer reference in a function identifies a code use.
- A PC-relative load or ADR is a candidate function-pointer reference; inspect its surrounding instructions before assigning semantics.
- The indirect-use check follows only simple register copies for a short instruction window.
- Event-table relocations identify stored references, not registration timing or runtime execution.
- No match does not prove a function is unused; computed addresses, stripped code and unsupported instruction forms may be missed.
