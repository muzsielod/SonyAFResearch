# Probe 34 — shutter symbol and relocation comparison

Read-only; both libObj identities verified.

## A7
ELFs: 315; errors: 0
| Module | Symbols | Relocations |
|---|---:|---:|
| `bin/orb-server` | 142 | 0 |
| `bin/sdmon.elf` | 0 | 0 |
| `lib/CautionConfig.so` | 204 | 309 |
| `lib/cmn_view_processDataMgr.so` | 62 | 61 |
| `lib/cmnFnWrapper.so` | 15 | 13 |
| `lib/cmnShiftShutterSpeed.so` | 9 | 3 |
| `lib/CmnShootingInfoLayoutMgr.so` | 4 | 4 |
| `lib/libInfraRemoteControlNet.so` | 3 | 3 |
| `lib/libInfraWebApi.so` | 12 | 16 |
| `lib/libObj.so` | 32 | 60 |
| `lib/libScalarDaemon.so` | 73 | 65 |
| `lib/libsencore.so` | 0 | 0 |
| `lib/viewUnified2.so` | 1 | 0 |
| `lib/viewUnified3.so` | 1 | 1 |
| `lib/viewUnified4.so` | 16 | 16 |
| `lib/viewUnified7.so` | 5 | 5 |
| `lib/wrapperFaceDetectionSmileShutter.so` | 13 | 9 |
| `lib/wrapperSettingUtil.so` | 1 | 1 |
| `lib/wrapperShutterSpeed.so` | 13 | 7 |

### Mode/curtain symbols
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesCustomFrontCurtainShutterRoot` at `0x1a9fe4` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodesCustomFrontCurtainShutterDefault` at `0x194318` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeRootCustomFrontCurtainShutter` at `0x198d14` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeCustomFrontCurtainShutterOff` at `0x1a9fb4` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeCustomFrontCurtainShutterOn` at `0x1a9f8c` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListCustomFrontCurtainShutterRoot` at `0x151d78` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListSilentShutterOn` at `0x149e9c` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodesSilentShutterDefault` at `0x1938d8` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeSilentShutterOn` at `0x1a5e2c` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodesNumOfSilentShutterDefault` at `0x1938d4` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListCustomFrontCurtainShutterOn` at `0x151dfc` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesSilentShutterRoot` at `0x1a5e68` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesCustomFrontCurtainShutterOff` at `0x1a9ff0` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesSilentShutterOn` at `0x1a5e54` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeSilentShutterOff` at `0x1a5e00` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesCustomFrontCurtainShutterOn` at `0x1a9fdc` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListSilentShutterRoot` at `0x149e48` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesSilentShutterOff` at `0x1a5e5c` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListCustomFrontCurtainShutterOff` at `0x151db4` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeRootSilentShutter` at `0x198400` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodesNumOfCustomFrontCurtainShutterDefault` at `0x194314` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListSilentShutterOff` at `0x149e6c` (defined)
- `lib/libObj.so`: `cmnViewSettingNodeRootCustomFrontCurtainShutter` at `0x0` (import)
- `lib/viewUnified7.so`: `cmnViewSettingNodeRootSilentShutter` at `0x0` (import)

### Direct dependency provider candidates
- `lib/libObj.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootTouchShutter`
- `lib/libObj.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootCustomFrontCurtainShutter`
- `lib/libObj.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootAelWShutter`
- `lib/libObj.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootFaceDetect_SmileShutter`
- `lib/libObj.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootMovieAutoSlowShutter`
- `lib/libObj.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootAfWShutter`

## A7S
ELFs: 322; errors: 0
| Module | Symbols | Relocations |
|---|---:|---:|
| `bin/orb-server` | 142 | 0 |
| `bin/sdmon.elf` | 0 | 0 |
| `lib/CautionConfig.so` | 425 | 685 |
| `lib/cmn_view_processDataMgr.so` | 117 | 116 |
| `lib/cmnFnWrapper.so` | 5 | 3 |
| `lib/cmnShiftShutterSpeed.so` | 9 | 3 |
| `lib/CmnShootingInfoLayoutMgr.so` | 8 | 8 |
| `lib/libInfraRemoteControlNet.so` | 3 | 3 |
| `lib/libInfraWebApi.so` | 12 | 16 |
| `lib/libObj.so` | 0 | 0 |
| `lib/libScalarDaemon.so` | 77 | 70 |
| `lib/libsencore.so` | 0 | 0 |
| `lib/viewUnified2.so` | 35 | 33 |
| `lib/viewUnified3.so` | 1 | 1 |
| `lib/viewUnified4.so` | 17 | 17 |
| `lib/viewUnified7.so` | 5 | 5 |
| `lib/wrapperFaceDetectionSmileShutter.so` | 13 | 9 |
| `lib/wrapperSettingUtil.so` | 1 | 1 |
| `lib/wrapperShutterSpeed.so` | 13 | 7 |

### Mode/curtain symbols
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesCustomFrontCurtainShutterRoot` at `0x259fac` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodesCustomFrontCurtainShutterDefault` at `0x2537bc` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeRootCustomFrontCurtainShutter` at `0x28d624` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeCustomFrontCurtainShutterOff` at `0x268844` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeCustomFrontCurtainShutterOn` at `0x25d10c` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListCustomFrontCurtainShutterRoot` at `0x1fb1b0` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListSilentShutterOn` at `0x1cf6f4` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodesSilentShutterDefault` at `0x251e2c` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeSilentShutterOn` at `0x26c9dc` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodesNumOfSilentShutterDefault` at `0x25489c` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListCustomFrontCurtainShutterOn` at `0x1d2eb8` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesSilentShutterRoot` at `0x258eb4` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesCustomFrontCurtainShutterOff` at `0x266d7c` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesSilentShutterOn` at `0x27e404` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeSilentShutterOff` at `0x263e64` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesCustomFrontCurtainShutterOn` at `0x284e08` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListSilentShutterRoot` at `0x21a114` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertiesSilentShutterOff` at `0x270ea4` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListCustomFrontCurtainShutterOff` at `0x1cfcf4` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodeRootSilentShutter` at `0x28ca94` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingNodesNumOfCustomFrontCurtainShutterDefault` at `0x24df88` (defined)
- `lib/CautionConfig.so`: `cmnViewSettingPropertyListSilentShutterOff` at `0x1e2d5c` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutter12getProcessIdERi` at `0x9dd59` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZZN44CmnViewProcessDataElementCustomSilentShutter11getInstanceEvE3ins` at `0xd2494` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutter21setValueToModelCustomEa` at `0x9de59` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZTV44CmnViewProcessDataElementCustomSilentShutter` at `0xc2948` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutter11isGrayedOutEv` at `0x9dd71` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutter26convertValueIdToModelValueEiRa` at `0x9de39` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutterD1Ev` at `0x6e2d1` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutterC2Ev` at `0x9de15` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutter8setValueEi` at `0x9dee9` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutter22setValueToBackupCustomEa` at `0x9dea5` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutter8getValueERi` at `0x9dda9` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutter11getInstanceEv` at `0x73811` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZGVZN44CmnViewProcessDataElementCustomSilentShutter11getInstanceEvE3ins` at `0xd2490` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutterD0Ev` at `0x737fd` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutterC1Ev` at `0x9de15` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZTI44CmnViewProcessDataElementCustomSilentShutter` at `0xc2938` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZN44CmnViewProcessDataElementCustomSilentShutterD2Ev` at `0x6e2d1` (defined)
- `lib/cmn_view_processDataMgr.so`: `_ZTS44CmnViewProcessDataElementCustomSilentShutter` at `0xa6d0e` (defined)
- `lib/CmnShootingInfoLayoutMgr.so`: `_ZN17ACT_SilentShutterC1Ev` at `0x0` (import)
- `lib/CmnShootingInfoLayoutMgr.so`: `_ZN17ACT_SilentShutter17setAppearanceModeE18WGT_AppearanceMode` at `0x0` (import)
- `lib/CmnShootingInfoLayoutMgr.so`: `_ZN17ACT_SilentShutterD1Ev` at `0x0` (import)
- `lib/CmnShootingInfoLayoutMgr.so`: `_ZN18CmnShootingInfoMgr29isSilentShootingIconAvailableEv` at `0x5cd1` (defined)
- `lib/libScalarDaemon.so`: `_ZN12SCALARDAEMON35CameraEventSilentShutterModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` at `0x1019b9` (defined)
- `lib/libScalarDaemon.so`: `_ZN12SCALARDAEMON37CameraEventSilentShutterModeParamListE` at `0x197ea8` (defined)
- `lib/libScalarDaemon.so`: `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters19s_silentShutterModeE` at `0x1998a8` (defined)
- `lib/libScalarDaemon.so`: `_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter20setSilentShutterModeEi` at `0xf74b5` (defined)
- `lib/viewUnified2.so`: `cmnViewSettingNodeRootSilentShutter` at `0x0` (import)
- `lib/viewUnified2.so`: `cmnViewSettingNodeRootCustomFrontCurtainShutter` at `0x0` (import)
- `lib/viewUnified2.so`: `_ZN17ACT_SilentShutter4castEPN2ux6wgtsys6WidgetE` at `0x2c3961` (defined)
- `lib/viewUnified2.so`: `_ZN17ACT_SilentShutterD1Ev` at `0x2c3999` (defined)
- `lib/viewUnified2.so`: `_ZN17ACT_SilentShutterC1Ev` at `0x2c39f5` (defined)
- `lib/viewUnified2.so`: `_ZN17ACT_SilentShutter17setAppearanceModeE18WGT_AppearanceMode` at `0x2b33e9` (defined)
- `lib/viewUnified7.so`: `cmnViewSettingNodeRootSilentShutter` at `0x0` (import)

### Direct dependency provider candidates
- `lib/viewUnified2.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootAelWShutter`
- `lib/viewUnified2.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootFaceDetect_SmileShutter`
- `lib/viewUnified2.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootMovieAutoSlowShutter`
- `lib/viewUnified2.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootSilentShutter`
- `lib/viewUnified2.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootAfWShutter`
- `lib/viewUnified2.so` → `lib/CautionConfig.so`: `cmnViewSettingNodeRootCustomFrontCurtainShutter`

## Limits
- Exact symbol names and DT_NEEDED relationships are static evidence, not proof of runtime binding or invocation.
- Symbol versions, loader scope, indirect IPC and stripped functions require further analysis.
- Only the Probe 33 filesystem subtree is scanned; only libObj inputs have pre-established hashes. Other ELF hashes are recorded.
