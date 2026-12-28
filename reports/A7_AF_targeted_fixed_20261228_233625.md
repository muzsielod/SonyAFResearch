# Sony A7 / A7 II targeted autofocus investigation

- A7: ILCE-7 firmware 3.20
- A7 II: ILCE-7M2 firmware 4.01
- Method: read-only scan of all shared libraries below each supplied A15 dev directory.
- No firmware bytes are modified.

## Scan coverage

| Metric | A7 | A7 II |
|---|---:|---:|
| Shared libraries scanned | 446 | 526 |
| Libraries with AF/focus symbols or imports | 31 | 33 |
| ELF scan errors | 1 | 0 |

## A7 II-only targeted functions

- `_ZN12CmnViewFocus13getOutputTypeEPi` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x0017E098, 44 bytes
- `_ZN12CmnViewFocus14getViewPatternEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x0017DD40, 80 bytes
- `_ZN12CmnViewFocus14isPanelRotatedEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x0017DF20, 24 bytes
- `_ZN12CmnViewFocus17doUpdateFlexArrowEjiib` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x00180350, 448 bytes
- `_ZN12CmnViewFocus19doShiftFlexibleSpotEiPiS0_b` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x0017FFF0, 464 bytes
- `_ZN12CmnViewFocus20doLimitFramePositionERiS0_` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001801C0, 190 bytes
- `_ZN12CmnViewFocus22doConvertCoordOsdtoYuvEPiS0_` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x0017E0C8, 184 bytes
- `_ZN12CmnViewFocus23isPhaseDetectAfAreaOnlyEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x0017F7B0, 88 bytes
- `_ZN12CmnViewFocus24doFlipHorizontalPositionEPi` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x0017E180, 48 bytes
- `_ZN12CmnViewFocus25doAdjustAtBoundaryForSpotEPiS0_bb` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x00180280, 208 bytes
- `_ZN12CmnViewFocus27resetFlexPointsAspectSwitchEi` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x0017F0C0, 48 bytes
- `_ZN12CmnViewFocus29doCorrectionForNormalMovementEii` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x0017FB74, 320 bytes
- `_ZN12CmnViewFocus44requestModelExecuteSetAfAreaModeExpandedFlexEiib` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x0017F314, 348 bytes
- `_ZN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECT6adjustERKS1_` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0012D3EE, 96 bytes
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEERSt4listINS0_12AF_AREA_RECTESaIS8_EE` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0012DF78, 204 bytes
- `_ZN12SCALARDAEMON17FocusAreaPosition20updateAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEE` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0012E044, 92 bytes
- `_ZN12SCALARDAEMON17FocusAreaPosition21getLastAfAreaTypeInfoERSt4listINS0_12AF_AREA_RECTESaIS2_EE` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0012E210, 28 bytes
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0012E22C, 256 bytes
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0012DA78, 1280 bytes
- `_ZN12SCALARDAEMON17FocusAreaPosition8flipSpotERKSt4pairIiiE` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0012D44E, 154 bytes
- `_ZN12SCALARDAEMON23SystemEventIssuerCamera17stopTrackingFocusEv` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0012F642, 18 bytes
- `_ZN12SCALARDAEMON23SystemEventIssuerCamera18startTrackingFocusEii` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0012F86A, 100 bytes
- `_ZN12SCALARDAEMON23SystemEventIssuerCamera20exeOneShotFocusDriveEii` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x001301C4, 98 bytes
- `_ZN12SCALARDAEMON30CameraEventFocusAreaInfoInitCbEv` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0013D4AC, 40 bytes
- `_ZN12SCALARDAEMON30CameraEventFocusPositionInitCbEv` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0013D618, 32 bytes
- `_ZN12SCALARDAEMON31CameraEventFocusPositionEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0013ED50, 316 bytes
- `_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotModeESt4pairIiiEi` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0013330E, 140 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessor19extractSDComMessageEP8SDComMsg` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F100, 8 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessor7executeEv` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F196, 98 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessorC1EPS0_` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F1F8, 36 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessorC2EPS0_` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F1F8, 36 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessorD0Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F12C, 20 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessorD1Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F108, 36 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessorD2Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F108, 36 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusC1Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F21C, 68 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusC2Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F21C, 68 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusD0Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F178, 20 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusD1Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F140, 56 bytes
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusD2Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015F140, 56 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessor19extractSDComMessageEP8SDComMsg` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DD76, 174 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessor7executeEv` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DE24, 104 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorC1EPS0_` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DE8C, 36 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorC2EPS0_` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DE8C, 36 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorD0Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DD0C, 20 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorD1Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DCE8, 36 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorD2Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DCE8, 36 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusC1Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DEB0, 76 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusC2Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DEB0, 76 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusD0Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DD58, 20 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusD1Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DD20, 56 bytes
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusD2Ev` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x0015DD20, 56 bytes
- `_ZN21CmnViewFeatureManager28isPhaseDetectSensorAvailableEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B5C0C, 30 bytes
- `_ZN21CmnViewFeatureManager32isGPMAPhaseDetectSensorAvailableEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B5C2A, 20 bytes
- `_ZN31C_DataflowInfra_Entry_FocusInfo19GetData_AfFocusAreaEPh` — `nflasha15_unpacked_unpacked/lib/dataflowInfraFramework.so`, 0x0001F938, 10 bytes
- `_ZN31C_DataflowInfra_Entry_FocusInfo19SetData_AfFocusAreaEh` — `nflasha15_unpacked_unpacked/lib/dataflowInfraFramework.so`, 0x0001F930, 8 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr13setDeviceTypeEi` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6F68, 28 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr17calcCoordOsdToYuvEiiPiS0_` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6980, 76 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr17getZoomPanelWidthEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6B06, 14 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr17isRangeTouchPointEii` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B708E, 84 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr18getZoomPanelHeightEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6B14, 14 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr21getCoordForZoomLayoutEPiS0_` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B69CC, 132 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr23getZoomPanelInsideWidthEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6B22, 14 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr24getCoordXForPanelFlippedEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B7054, 30 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr24getCoordYForPanelFlippedEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B7072, 28 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr24getZoomPanelInsideHeightEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6B30, 14 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr26getCameraInsideLayoutWidthEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6B3E, 20 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr27getCameraInsideLayoutHeightEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6B52, 20 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr4moveEi` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B64F2, 110 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr5isTopEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B64AA, 16 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr6isLeftEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B64CE, 16 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr6setPosEii` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6740, 298 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr7getPosXEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6A9A, 22 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr7getPosYEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6ADE, 12 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr7isRightEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B64DE, 20 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr8isBottomEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B64BA, 20 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr9checkAPSCEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6B68, 172 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr9getCoordXEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B671C, 36 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr9getCoordYEv` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B66B6, 28 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgrC1Eiii` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6F84, 208 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgrD1Ev` — `nflasha15_unpacked_unpacked/lib/viewUnified2.so`, 0x001B6468, 42 bytes
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea10getCautionERi` — `nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so`, 0x00098AA4, 158 bytes
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11backupWriteEii` — `nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so`, 0x00098F70, 48 bytes
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11getLockOnAfEv` — `nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so`, 0x00099448, 152 bytes
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea13getValueChildEiRi` — `nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so`, 0x000994E0, 272 bytes
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea15getValueCautionEiRi` — `nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so`, 0x00098B42, 262 bytes
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea21execProcWithConditionEi` — `nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so`, 0x00098A90, 20 bytes
- `_ZN7android20CameraHardwareDiadem18startTrackingFocusEii` — `nflasha16_unpacked_unpacked/lib/libcamera.so`, 0x0001D72C, 204 bytes

## A7-only targeted functions

- `_ZN12CmnViewFocus12doCompBorderEPiS0_` — `nflasha15_unpacked_unpacked/lib/libObj.so`, 0x0086BA4C, 168 bytes
- `_ZN12CmnViewFocus12doCompCenterEPiS0_` — `nflasha15_unpacked_unpacked/lib/libObj.so`, 0x0086B9CC, 128 bytes
- `_ZN12CmnViewFocus17doUpdateFlexArrowEjii` — `nflasha15_unpacked_unpacked/lib/libObj.so`, 0x0086B58C, 220 bytes
- `_ZN12CmnViewFocus19doShiftFlexibleSpotEiPiS0_` — `nflasha15_unpacked_unpacked/lib/libObj.so`, 0x0086B668, 228 bytes
- `_ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_` — `nflasha15_unpacked_unpacked/lib/libObj.so`, 0x0086BCC4, 120 bytes
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x000E11E8, 176 bytes
- `_ZN12SCALARDAEMON17FocusAreaPosition20flipVerticalPositionERSt4pairIiiE` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x000E091C, 64 bytes
- `_ZN12SCALARDAEMON17FocusAreaPosition21flipHorizonalPositionERSt4pairIiiE` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x000E095C, 60 bytes
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` — `nflasha15_unpacked_unpacked/lib/libScalarDaemon.so`, 0x000E0CF8, 1264 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgr17calcCoordYuvToOsdEiiPiS0_` — `nflasha15_unpacked_unpacked/lib/libObj.so`, 0x00839632, 74 bytes
- `_ZN38CmnViewFocusMagnificationCoordinateMgrC1Eii` — `nflasha15_unpacked_unpacked/lib/libObj.so`, 0x008397FC, 62 bytes
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea20isFeatureGpmaEnabledEv` — `nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so`, 0x00067C48, 12 bytes
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea24isFeatureContrastEnabledEv` — `nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so`, 0x00067C2C, 16 bytes

## Targeted function inventory

### A7

**nflasha15_unpacked_unpacked/lib/CautionConfig.so**

- `_ZN34CmnViewSettingNodePhaseDetectionAFD1Ev` at `0x000F47C0` (36 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFD2Ev` at `0x000F47C0` (36 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFD0Ev` at `0x000F4FC4` (20 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFC1ERKS_` at `0x0012D930` (36 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFC2ERKS_` at `0x0012D930` (36 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAF5cloneEv` at `0x0012D954` (34 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAF11_getSubNodeEv` at `0x0012D978` (132 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFC1EPP18CmnViewSettingNodeiPK24CmnViewSettingProperties` at `0x0012D9FC` (52 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFC2EPP18CmnViewSettingNodeiPK24CmnViewSettingProperties` at `0x0012D9FC` (52 bytes)

**nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so**

- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaD1Ev` at `0x0004BB44` (36 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaD2Ev` at `0x0004BB44` (36 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaD1Ev` at `0x0004BF58` (36 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaD2Ev` at `0x0004BF58` (36 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaD0Ev` at `0x0004E9AC` (20 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11getInstanceEv` at `0x0004E9C0` (92 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaD0Ev` at `0x0004F828` (20 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea11getInstanceEv` at `0x0004F83C` (92 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea12getProcessIdERi` at `0x00067A78` (20 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8execProcEv` at `0x00067A8C` (12 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea16isValueGrayedOutEi` at `0x00067A98` (106 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaC1Ev` at `0x00067B04` (36 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaC2Ev` at `0x00067B04` (36 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea21isGrayedOutWithReasonERNS_35CUSTOMELEMENT_PHASEFOCUSAREA_REASONE` at `0x00067B28` (240 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11isGrayedOutEv` at `0x00067C18` (20 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea24isFeatureContrastEnabledEv` at `0x00067C2C` (16 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea9isDisableEv` at `0x00067C3C` (12 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea20isFeatureGpmaEnabledEv` at `0x00067C48` (12 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8getValueERi` at `0x00067C54` (240 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8setValueEi` at `0x00067D44` (548 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea21isGpma2ANDPhaseDiffAFEv` at `0x00067F68` (92 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea14isValueDisableEi` at `0x00067FC4` (24 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea12getProcessIdERi` at `0x00068000` (20 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea9isDisableEv` at `0x00068014` (8 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea8getValueERi` at `0x0006801C` (12 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea8setValueEi` at `0x00068028` (12 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaC1Ev` at `0x00068034` (36 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaC2Ev` at `0x00068034` (36 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea21isGpma2ANDPhaseDiffAFEv` at `0x00068058` (92 bytes)
- AF/focus imports: `_ZN12CmnViewFocus15resetFlexPointsEv`, `_ZN12CmnViewFocus19resetOnlyFlexPointsEv`, `_ZN12CmnViewFocus20getCenterPointAspectEPiS0_i`, `_ZN12CmnViewFocus20getFlexibleSpotPointEPiS0_`, `_ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_`, `_ZN12CmnViewFocusC1EP15ViewBaseProduct`, `_ZN12CmnViewFocusD1Ev`, `_ZN18WrapperSettingUtil15isPhaseDetectAFEv`, `_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct`, `_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv`, `_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv`, `_ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv`, `_ZN40CmnViewModelWrpCameraFocusCheckExpansion22getFocusExpansionLevelEv`, `_ZN40CmnViewModelWrpCameraFocusCheckExpansion22setFocusCheckExpansionEi`, `_ZN40CmnViewModelWrpCameraFocusCheckExpansion25getFocusCheckExpStartStopEv`

**nflasha15_unpacked_unpacked/lib/cmnFnWrapper.so**

- AF/focus imports: `_ZN16WrapperFocusArea12getFocusAreaEP15ViewBaseProductPNS_18WRAPPER_FOCUS_AREAES2_`, `_ZN16WrapperFocusArea12setFocusAreaEP15ViewBaseProductNS_18WRAPPER_FOCUS_AREAE`, `_ZN16WrapperFocusArea7isInhOnEP15ViewBaseProductNS_18WRAPPER_FOCUS_AREAE`, `_ZN16WrapperFocusAreaC1Ev`, `_ZN16WrapperFocusAreaD1Ev`, `_ZN16WrapperFocusMode12getFocusModeEP15ViewBaseProductPNS_18WRAPPER_FOCUS_MODEES2_`, `_ZN16WrapperFocusMode12setFocusModeEP15ViewBaseProductNS_18WRAPPER_FOCUS_MODEE`, `_ZN16WrapperFocusMode7isInhOnEP15ViewBaseProductNS_18WRAPPER_FOCUS_MODEE`, `_ZN16WrapperFocusModeC1Ev`, `_ZN16WrapperFocusModeD1Ev`

**nflasha15_unpacked_unpacked/lib/CmnShootingInfoLayoutMgr.so**

- AF/focus imports: `_ZN13ACT_IconFocus17setAppearanceModeE18WGT_AppearanceMode`, `_ZN13ACT_IconFocusC1Ev`, `_ZN13ACT_IconFocusD1Ev`, `_ZN14ACT_IconAfArea17setAppearanceModeE18WGT_AppearanceMode`, `_ZN14ACT_IconAfAreaC1Ev`, `_ZN14ACT_IconAfAreaD1Ev`

**nflasha15_unpacked_unpacked/lib/dataflowInfraFramework.so**

- `_ZN26C_DataflowInfra_StdData_YC18GetEntry_FocusInfoEP31C_DataflowInfra_Entry_FocusInfo` at `0x0001C5D0` (12 bytes)
- `_ZN26C_DataflowInfra_StdData_YC18SetEntry_FocusInfoEP31C_DataflowInfra_Entry_FocusInfo` at `0x0001C5DC` (12 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfoD1Ev` at `0x0001F2C4` (36 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfoD2Ev` at `0x0001F2C4` (36 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfoD0Ev` at `0x0001F2E8` (20 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfoC1Ev` at `0x0001F2FC` (64 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfoC2Ev` at `0x0001F2FC` (64 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo11SetData_AllEPN19DataflowInfra_StdYc17PIN_YC_FOCUS_INFOE` at `0x0001F33C` (16 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo11GetData_AllEPN19DataflowInfra_StdYc17PIN_YC_FOCUS_INFOE` at `0x0001F34C` (22 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo13SetData_AfCmdEh` at `0x0001F362` (8 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo13GetData_AfCmdEPh` at `0x0001F36A` (10 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo19SetData_AfLockStateEh` at `0x0001F374` (8 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo19GetData_AfLockStateEPh` at `0x0001F37C` (10 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo20SetData_AfWindowTypeEh` at `0x0001F386` (8 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo20GetData_AfWindowTypeEPh` at `0x0001F38E` (10 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo23SetData_AfFocusingStateEh` at `0x0001F398` (8 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo23GetData_AfFocusingStateEPh` at `0x0001F3A0` (10 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo41SetData_FocalPlanePhaseDetectionLockStateEh` at `0x0001F3AA` (8 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo41GetData_FocalPlanePhaseDetectionLockStateEPh` at `0x0001F3B2` (10 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo21SetData_AfWindowStateEhh` at `0x0001F3BC` (92 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo21GetData_AfWindowStateEhPh` at `0x0001F418` (96 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo24SetData_2ndAfWindowStateEhh` at `0x0001F478` (196 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo24GetData_2ndAfWindowStateEhPh` at `0x0001F53C` (200 bytes)

**nflasha15_unpacked_unpacked/lib/libInfraScalarMpr.so**

- AF/focus imports: `_ZN5MprIf20GetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm`, `_ZN5MprIf20SetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm`

**Core library metadata — nflasha15_unpacked_unpacked/lib/libObj.so**
- Defined functions: 2335; symbol tables: defaultdict(<class 'int'>, {'.dynsym': 4343}); AF/focus symbols: 96; targeted functions: 22

**nflasha15_unpacked_unpacked/lib/libObj.so**

- `_ZN38CmnViewFocusMagnificationCoordinateMgr17calcCoordYuvToOsdEiiPiS0_` at `0x00839632` (74 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgrC1Eii` at `0x008397FC` (62 bytes)
- `_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x00868D00` (32 bytes)
- `_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x008693EC` (92 bytes)
- `_ZN12CmnViewFocusD1Ev` at `0x0086AD0C` (20 bytes)
- `_ZN12CmnViewFocus20getCenterPointAspectEPiS0_i` at `0x0086B080` (88 bytes)
- `_ZN12CmnViewFocusC1EP15ViewBaseProduct` at `0x0086B2B8` (40 bytes)
- `_ZN12CmnViewFocus20getModelInfoFlexSpotEv` at `0x0086B2E0` (108 bytes)
- `_ZN12CmnViewFocus17doUpdateFlexArrowEjii` at `0x0086B58C` (220 bytes)
- `_ZN12CmnViewFocus19doShiftFlexibleSpotEiPiS0_` at `0x0086B668` (228 bytes)
- `_ZN12CmnViewFocus12doCompCenterEPiS0_` at `0x0086B9CC` (128 bytes)
- `_ZN12CmnViewFocus12doCompBorderEPiS0_` at `0x0086BA4C` (168 bytes)
- `_ZN12CmnViewFocus22doConvertCoordYuvToOsdEPiS0_` at `0x0086BAF8` (184 bytes)
- `_ZN12CmnViewFocus20getFlexibleSpotPointEPiS0_` at `0x0086BBB0` (72 bytes)
- `_ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_` at `0x0086BCC4` (120 bytes)
- `_ZN12CmnViewFocus19resetOnlyFlexPointsEv` at `0x0086BDD4` (172 bytes)
- `_ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib` at `0x0086BF38` (552 bytes)
- `_ZN12CmnViewFocus15resetFlexPointsEv` at `0x0086C160` (44 bytes)
- `_ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii` at `0x0086C18C` (280 bytes)
- `_ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_` at `0x0086C2A4` (124 bytes)
- `_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv` at `0x0086E490` (80 bytes)
- `_ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv` at `0x0086E5D0` (92 bytes)
- AF/focus imports: `_ZN17OBJAVBBCBASECLASS5VdfCh18drawFocusLockFrameERKN3VDF27VDF_PRM_DISP_SET_HDMI_INPUTE`, `_ZN17OBJAVBBCBASECLASS5VdfCh21setFocusLockFrameInfoERKN3VDF38VDF_PRM_SRVC_SET_FOCUS_LOCK_FRAME_INFOE`, `_ZN5MprIf15GetContentFocusEmN3MPR14EntryConditionENS0_7EntryIdENS0_16EntryContentTypeEPbPS3_PS2_PNS0_8RSMPointE`, `_ZN5MprIf15SetContentFocusEmN3MPR14EntryConditionENS0_7EntryIdE`, `_ZN5MprIf17ClearContentFocusEmm`, `_ZN5MprIf19GetLastFocusedMediaEPmPN3MPR16EntryContentTypeE`, `_ZN5MprIf20GetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm`, `_ZN5MprIf20SetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm`, `_ZN5MprIf22ClearContentFocusPointEmmm`, `_ZN5MprIf23GetLastFocusContentTypeEmPN3MPR16EntryContentTypeE`, `cmnViewSettingNodeRootAFDriveSpeed`, `cmnViewSettingNodeRootAfAreaContrastdetectAF`, `cmnViewSettingNodeRootAfTrackingDuration`, `cmnViewSettingNodeRootFocusMagnificationTime`, `cmnViewSettingNodeRootFocusMagnifier`, `cmnViewSettingNodeRootFocusMode`, `cmnViewSettingNodeRootFocusSet`, `cmnViewSettingNodeRootPhaseDetectionAF`, `cmnViewSettingNodeRootPhaseDetectionAFArea`, `cmnViewSettingNodeRootPhaseDetectionAFVG`

**Core library metadata — nflasha15_unpacked_unpacked/lib/libScalarDaemon.so**
- Defined functions: 5600; symbol tables: defaultdict(<class 'int'>, {'.dynsym': 7512}); AF/focus symbols: 363; targeted functions: 22

**nflasha15_unpacked_unpacked/lib/libScalarDaemon.so**

- `_ZN12SCALARDAEMON17FocusAreaPosition20flipVerticalPositionERSt4pairIiiE` at `0x000E091C` (64 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition21flipHorizonalPositionERSt4pairIiiE` at `0x000E095C` (60 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` at `0x000E0CF8` (1264 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE` at `0x000E11E8` (176 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE` at `0x000E1298` (40 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS4_EE` at `0x000E12C0` (28 bytes)
- `_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotModeESt4pairIiiEb` at `0x000E4DD4` (208 bytes)
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` at `0x000EE4F8` (356 bytes)
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` at `0x000EF288` (1120 bytes)
- `_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` at `0x000F0830` (220 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD1Ev` at `0x000FE8D4` (36 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD2Ev` at `0x000FE8D4` (36 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD0Ev` at `0x000FE8F8` (20 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD1Ev` at `0x000FE90C` (56 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD2Ev` at `0x000FE90C` (56 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD0Ev` at `0x000FE944` (20 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor19extractSDComMessageEP8SDComMsg` at `0x000FEA14` (184 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC1EPS0_` at `0x000FEACC` (36 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC2EPS0_` at `0x000FEACC` (36 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusC1Ev` at `0x000FEAF0` (68 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusC2Ev` at `0x000FEAF0` (68 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` at `0x000FEB34` (700 bytes)

**nflasha15_unpacked_unpacked/lib/viewUnified3.so**

- AF/focus imports: `_ZN14PAS_2WayButton10setFocusUpEv`, `_ZN14PAS_2WayButton12setFocusDownEv`

**nflasha15_unpacked_unpacked/lib/viewUnified4.so**

- `_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv` at `0x00061B88` (80 bytes)
- `_ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv` at `0x00061CC8` (92 bytes)
- AF/focus imports: `_Z21Check_PAS_ExpandFocusPN2ux6wgtsys6WidgetE`, `_Z23Check_ACT_FocusDistancePN2ux6wgtsys6WidgetE`, `_ZN12CmnViewFocus12doCompBorderEPiS0_`, `_ZN12CmnViewFocus12doCompCenterEPiS0_`, `_ZN12CmnViewFocus15resetFlexPointsEv`, `_ZN12CmnViewFocus17doUpdateFlexArrowEjii`, `_ZN12CmnViewFocus19doShiftFlexibleSpotEiPiS0_`, `_ZN12CmnViewFocus19resetOnlyFlexPointsEv`, `_ZN12CmnViewFocus20getCenterPointAspectEPiS0_i`, `_ZN12CmnViewFocus20getFlexibleSpotPointEPiS0_`, `_ZN12CmnViewFocus20getModelInfoFlexSpotEv`, `_ZN12CmnViewFocus22doConvertCoordYuvToOsdEPiS0_`, `_ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_`, `_ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii`, `_ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib`, `_ZN12CmnViewFocusC1EP15ViewBaseProduct`, `_ZN12CmnViewFocusD1Ev`, `_ZN14PAS_2WayButton10setFocusUpEv`, `_ZN14PAS_2WayButton12setFocusDownEv`, `_ZN15PAS_ExpandFocus12isDigZoomSetEb`, `_ZN15PAS_ExpandFocus14setDigZoomSizeENS_9FocusSizeE`, `_ZN15PAS_ExpandFocus18setExpModeTeleZoomEb`, `_ZN15PAS_ExpandFocus20setMagnificationRateEf`, `_ZN15PAS_FocusWindow20setMagnificationRateEf`, `_ZN16LG_master_camera38Layoutlayout_CMN_M_REC_FOCUSCONTROL_LRC1Ev`, `_ZN16LG_master_camera42Layoutlayout_CMN_M_REC_EVF_FOCUSCONTROL_LRC1Ev`, `_ZN16WrapperFocusArea12getFocusAreaEP15ViewBaseProductPNS_18WRAPPER_FOCUS_AREAES2_`, `_ZN16WrapperFocusArea12setFocusAreaEP15ViewBaseProductNS_18WRAPPER_FOCUS_AREAE`, `_ZN16WrapperFocusArea7isInhOnEP15ViewBaseProductNS_18WRAPPER_FOCUS_AREAE`, `_ZN16WrapperFocusAreaC1Ev`, `_ZN16WrapperFocusAreaD1Ev`, `_ZN16WrapperFocusMode12getFocusModeEP15ViewBaseProductPNS_18WRAPPER_FOCUS_MODEES2_`, `_ZN16WrapperFocusMode12setFocusModeEP15ViewBaseProductNS_18WRAPPER_FOCUS_MODEE`, `_ZN16WrapperFocusMode7isInhOnEP15ViewBaseProductNS_18WRAPPER_FOCUS_MODEE`, `_ZN16WrapperFocusModeC1Ev`, `_ZN16WrapperFocusModeD1Ev`, `_ZN17ACT_FocusDistance15UserSetPropertyEii`, `_ZN18PAS_IconRangeGauge9setFocusWEf`, `_ZN22CmnViewMgrFocusControl19bkWriteFocusControlEi`, `_ZN26PAS_IconLevelBarAndSetting10setFocusOnEb`

**nflasha15_unpacked_unpacked/lib/viewUnified5.so**

- AF/focus imports: `_ZN14PAS_2WayButton10setFocusUpEv`, `_ZN14PAS_2WayButton12setFocusDownEv`

**nflasha15_unpacked_unpacked/lib/viewUnified7.so**

- AF/focus imports: `_Z21Check_PAS_FocusWindowPN2ux6wgtsys6WidgetE`, `_ZN12CmnViewFocus15resetFlexPointsEv`, `_ZN12CmnViewFocus17doUpdateFlexArrowEjii`, `_ZN12CmnViewFocus19doShiftFlexibleSpotEiPiS0_`, `_ZN12CmnViewFocus20getFlexibleSpotPointEPiS0_`, `_ZN12CmnViewFocus20getModelInfoFlexSpotEv`, `_ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii`, `_ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib`, `_ZN12CmnViewFocusC1EP15ViewBaseProduct`, `_ZN12CmnViewFocusD1Ev`, `_ZN15PAS_FocusWindow14setAspectRatioEi`, `_ZN15PAS_FocusWindow16setFocusAreaModeENS_13FocusAreaModeE`, `_ZN15PAS_FocusWindow20setMagnificationRateEf`, `_ZN18WrapperSettingUtil15isPhaseDetectAFEv`, `_ZN24CmnViewModelWrpCamAfMode11setLocalNumEii`, `_ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv`, `_ZN27CmnForUseMultipleViewStatus19setFocusAreaCStatusEb`, `cmnViewSettingNodeRootAFDriveSpeed`, `cmnViewSettingNodeRootAfAreaContrastdetectAF`, `cmnViewSettingNodeRootAfTrackingSpeed`, `cmnViewSettingNodeRootContrastAF_FocusSet`, `cmnViewSettingNodeRootFocusArea`, `cmnViewSettingNodeRootFocusMode`, `cmnViewSettingNodeRootPhaseDetectionAF`

**nflasha15_unpacked_unpacked/lib/wrapperFocusArea.so**

- AF/focus imports: `_ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv`

**nflasha15_unpacked_unpacked/lib/wrapperSettingUtil.so**

- `_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x0000385C` (32 bytes)
- `_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x00003F48` (92 bytes)

**nflasha16_unpacked_unpacked/lib/libandroid_runtime.so**

- AF/focus imports: `_ZN7android6Camera15cancelAutoFocusEv`, `_ZN7android6Camera9autoFocusEv`

**nflasha16_unpacked_unpacked/lib/libcamera.so**

- AF/focus imports: `_ZN7android16CameraParameters14KEY_FOCUS_MODEE`, `_ZN7android16CameraParameters15FOCUS_MODE_AUTOE`, `_ZN7android16CameraParameters15FOCUS_MODE_EDOFE`, `_ZN7android16CameraParameters16FOCUS_MODE_FIXEDE`, `_ZN7android16CameraParameters16FOCUS_MODE_MACROE`, `_ZN7android16CameraParameters19FOCUS_MODE_INFINITYE`, `_ZN7android16CameraParameters25KEY_SUPPORTED_FOCUS_MODESE`, `_ZN7android16CameraParameters27FOCUS_MODE_CONTINUOUS_VIDEOE`

**nflasha16_unpacked_unpacked/lib/libcameraex_jni.so**

- AF/focus imports: `_ZNK7android8CameraEx17getFocusAreaInfosEi`

### A7 II

**nflasha15_unpacked_unpacked/lib/CautionConfig.so**

- `_ZN34CmnViewSettingNodePhaseDetectionAFD1Ev` at `0x001A072C` (36 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFD2Ev` at `0x001A072C` (36 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFD0Ev` at `0x001A0750` (20 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFC1ERKS_` at `0x001A5568` (36 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFC2ERKS_` at `0x001A5568` (36 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAF5cloneEv` at `0x001A558C` (34 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAF11_getSubNodeEv` at `0x001A55B0` (168 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFC1EPP18CmnViewSettingNodeiPK24CmnViewSettingProperties` at `0x001A5658` (52 bytes)
- `_ZN34CmnViewSettingNodePhaseDetectionAFC2EPP18CmnViewSettingNodeiPK24CmnViewSettingProperties` at `0x001A5658` (52 bytes)

**nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so**

- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaD1Ev` at `0x00073EC8` (36 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaD2Ev` at `0x00073EC8` (36 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaD1Ev` at `0x00074300` (36 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaD2Ev` at `0x00074300` (36 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaD0Ev` at `0x00077664` (20 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11getInstanceEv` at `0x00077678` (92 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaD0Ev` at `0x000785AC` (20 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea11getInstanceEv` at `0x000785C0` (92 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea12getProcessIdERi` at `0x00098A6C` (24 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8execProcEv` at `0x00098A84` (12 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea21execProcWithConditionEi` at `0x00098A90` (20 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea10getCautionERi` at `0x00098AA4` (158 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea15getValueCautionEiRi` at `0x00098B42` (262 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea16isValueGrayedOutEi` at `0x00098C48` (268 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea9isDisableEv` at `0x00098D54` (16 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8getValueERi` at `0x00098D64` (388 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaC1Ev` at `0x00098EE8` (36 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaC2Ev` at `0x00098EE8` (36 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea21isGrayedOutWithReasonERNS_35CUSTOMELEMENT_PHASEFOCUSAREA_REASONE` at `0x00098F0C` (80 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11isGrayedOutEv` at `0x00098F5C` (20 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11backupWriteEii` at `0x00098F70` (48 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8setValueEi` at `0x00098FA0` (1076 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea21isGpma2ANDPhaseDiffAFEv` at `0x000993D4` (92 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea14isValueDisableEi` at `0x00099430` (24 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11getLockOnAfEv` at `0x00099448` (152 bytes)
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea13getValueChildEiRi` at `0x000994E0` (272 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea12getProcessIdERi` at `0x00099614` (24 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea9isDisableEv` at `0x0009962C` (8 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea8getValueERi` at `0x00099634` (12 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea8setValueEi` at `0x00099640` (12 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaC1Ev` at `0x0009964C` (36 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaC2Ev` at `0x0009964C` (36 bytes)
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea21isGpma2ANDPhaseDiffAFEv` at `0x00099670` (92 bytes)
- AF/focus imports: `_ZN12CmnViewFocus15resetFlexPointsEv`, `_ZN12CmnViewFocus19resetOnlyFlexPointsEv`, `_ZN12CmnViewFocus20getCenterPointAspectEPiS0_i`, `_ZN12CmnViewFocus20getFlexibleSpotPointEPiS0_`, `_ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_`, `_ZN12CmnViewFocus27resetFlexPointsAspectSwitchEi`, `_ZN12CmnViewFocusC1EP15ViewBaseProduct`, `_ZN12CmnViewFocusD1Ev`, `_ZN16CframeDisplayMgr12getFocusAreaEv`, `_ZN18WrapperSettingUtil15isPhaseDetectAFEv`, `_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct`, `_ZN21CmnViewFeatureManager28isPhaseDetectSensorAvailableEv`, `_ZN21CmnViewFeatureManager32isGPMAPhaseDetectSensorAvailableEv`, `_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv`, `_ZN26CmnViewModelWrpCameraFocus12setFocusHoldEi`, `_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv`, `_ZN40CmnViewModelWrpCameraFocusCheckExpansion22setFocusCheckExpansionEi`, `_ZN40CmnViewModelWrpCameraFocusCheckExpansion25getFocusCheckExpStartStopEv`

**nflasha15_unpacked_unpacked/lib/CmnShootingInfoLayoutMgr.so**

- AF/focus imports: `_ZN13ACT_IconFocus17setAppearanceModeE18WGT_AppearanceMode`, `_ZN13ACT_IconFocusC1Ev`, `_ZN14ACT_IconAfArea17setAppearanceModeE18WGT_AppearanceMode`, `_ZN14ACT_IconAfAreaC1Ev`

**nflasha15_unpacked_unpacked/lib/dataflowInfraFramework.so**

- `_ZN26C_DataflowInfra_StdData_YC18GetEntry_FocusInfoEP31C_DataflowInfra_Entry_FocusInfo` at `0x0001C8A8` (12 bytes)
- `_ZN26C_DataflowInfra_StdData_YC18SetEntry_FocusInfoEP31C_DataflowInfra_Entry_FocusInfo` at `0x0001C8B4` (12 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfoD1Ev` at `0x0001F5EC` (36 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfoD2Ev` at `0x0001F5EC` (36 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfoD0Ev` at `0x0001F610` (20 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfoC1Ev` at `0x0001F624` (64 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfoC2Ev` at `0x0001F624` (64 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo11SetData_AllEPN19DataflowInfra_StdYc17PIN_YC_FOCUS_INFOE` at `0x0001F664` (16 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo11GetData_AllEPN19DataflowInfra_StdYc17PIN_YC_FOCUS_INFOE` at `0x0001F674` (22 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo13SetData_AfCmdEh` at `0x0001F68A` (8 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo13GetData_AfCmdEPh` at `0x0001F692` (10 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo19SetData_AfLockStateEh` at `0x0001F69C` (8 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo19GetData_AfLockStateEPh` at `0x0001F6A4` (10 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo20SetData_AfWindowTypeEh` at `0x0001F6AE` (8 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo20GetData_AfWindowTypeEPh` at `0x0001F6B6` (10 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo23SetData_AfFocusingStateEh` at `0x0001F6C0` (8 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo23GetData_AfFocusingStateEPh` at `0x0001F6C8` (10 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo41SetData_FocalPlanePhaseDetectionLockStateEh` at `0x0001F6D2` (8 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo41GetData_FocalPlanePhaseDetectionLockStateEPh` at `0x0001F6DA` (10 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo21SetData_AfWindowStateEhh` at `0x0001F6E4` (94 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo21GetData_AfWindowStateEhPh` at `0x0001F742` (98 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo24SetData_2ndAfWindowStateEhh` at `0x0001F7A4` (196 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo24GetData_2ndAfWindowStateEhPh` at `0x0001F868` (200 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo19SetData_AfFocusAreaEh` at `0x0001F930` (8 bytes)
- `_ZN31C_DataflowInfra_Entry_FocusInfo19GetData_AfFocusAreaEPh` at `0x0001F938` (10 bytes)

**nflasha15_unpacked_unpacked/lib/libInfraScalarMpr.so**

- AF/focus imports: `_ZN5MprIf20GetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm`, `_ZN5MprIf20SetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm`

**Core library metadata — nflasha15_unpacked_unpacked/lib/libObj.so**
- Defined functions: 1798; symbol tables: defaultdict(<class 'int'>, {'.dynsym': 3693}); AF/focus symbols: 16; targeted functions: 0

**nflasha15_unpacked_unpacked/lib/libObj.so**

- AF/focus imports: `_ZN17OBJAVBBCBASECLASS5VdfCh18drawFocusLockFrameERKN3VDF27VDF_PRM_DISP_SET_HDMI_INPUTE`, `_ZN17OBJAVBBCBASECLASS5VdfCh21setFocusLockFrameInfoERKN3VDF38VDF_PRM_SRVC_SET_FOCUS_LOCK_FRAME_INFOE`, `_ZN5MprIf15GetContentFocusEmN3MPR14EntryConditionENS0_7EntryIdENS0_16EntryContentTypeEPbPS3_PS2_PNS0_8RSMPointE`, `_ZN5MprIf15SetContentFocusEmN3MPR14EntryConditionENS0_7EntryIdE`, `_ZN5MprIf17ClearContentFocusEmm`, `_ZN5MprIf19GetLastFocusedMediaEPmPN3MPR16EntryContentTypeE`, `_ZN5MprIf20GetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm`, `_ZN5MprIf20SetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm`, `_ZN5MprIf22ClearContentFocusPointEmmm`, `_ZN5MprIf23GetLastFocusContentTypeEmPN3MPR16EntryContentTypeE`

**Core library metadata — nflasha15_unpacked_unpacked/lib/libScalarDaemon.so**
- Defined functions: 7499; symbol tables: defaultdict(<class 'int'>, {'.dynsym': 10197}); AF/focus symbols: 551; targeted functions: 56

**nflasha15_unpacked_unpacked/lib/libScalarDaemon.so**

- `_ZN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECT6adjustERKS1_` at `0x0012D3EE` (96 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition8flipSpotERKSt4pairIiiE` at `0x0012D44E` (154 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` at `0x0012DA78` (1280 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEERSt4listINS0_12AF_AREA_RECTESaIS8_EE` at `0x0012DF78` (204 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition20updateAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEE` at `0x0012E044` (92 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE` at `0x0012E0A0` (40 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS4_EE` at `0x0012E0C8` (32 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition21getLastAfAreaTypeInfoERSt4listINS0_12AF_AREA_RECTESaIS2_EE` at `0x0012E210` (28 bytes)
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` at `0x0012E22C` (256 bytes)
- `_ZN12SCALARDAEMON23SystemEventIssuerCamera17stopTrackingFocusEv` at `0x0012F642` (18 bytes)
- `_ZN12SCALARDAEMON23SystemEventIssuerCamera18startTrackingFocusEii` at `0x0012F86A` (100 bytes)
- `_ZN12SCALARDAEMON23SystemEventIssuerCamera20exeOneShotFocusDriveEii` at `0x001301C4` (98 bytes)
- `_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotModeESt4pairIiiEi` at `0x0013330E` (140 bytes)
- `_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotModeESt4pairIiiEb` at `0x0013339A` (150 bytes)
- `_ZN12SCALARDAEMON30CameraEventFocusAreaInfoInitCbEv` at `0x0013D4AC` (40 bytes)
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` at `0x0013D4D4` (250 bytes)
- `_ZN12SCALARDAEMON30CameraEventFocusPositionInitCbEv` at `0x0013D618` (32 bytes)
- `_ZN12SCALARDAEMON31CameraEventFocusPositionEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` at `0x0013ED50` (316 bytes)
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` at `0x0013F474` (1232 bytes)
- `_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` at `0x001408AC` (146 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD1Ev` at `0x0014CE94` (36 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD2Ev` at `0x0014CE94` (36 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD0Ev` at `0x0014CEB8` (20 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD1Ev` at `0x0014CECC` (56 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD2Ev` at `0x0014CECC` (56 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD0Ev` at `0x0014CF04` (20 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` at `0x0014CF22` (266 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor19extractSDComMessageEP8SDComMsg` at `0x0014D02C` (96 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC1EPS0_` at `0x0014D08C` (36 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC2EPS0_` at `0x0014D08C` (36 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusC1Ev` at `0x0014D0B0` (68 bytes)
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusC2Ev` at `0x0014D0B0` (68 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorD1Ev` at `0x0015DCE8` (36 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorD2Ev` at `0x0015DCE8` (36 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorD0Ev` at `0x0015DD0C` (20 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusD1Ev` at `0x0015DD20` (56 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusD2Ev` at `0x0015DD20` (56 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusD0Ev` at `0x0015DD58` (20 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessor19extractSDComMessageEP8SDComMsg` at `0x0015DD76` (174 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessor7executeEv` at `0x0015DE24` (104 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorC1EPS0_` at `0x0015DE8C` (36 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorC2EPS0_` at `0x0015DE8C` (36 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusC1Ev` at `0x0015DEB0` (76 bytes)
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusC2Ev` at `0x0015DEB0` (76 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessor19extractSDComMessageEP8SDComMsg` at `0x0015F100` (8 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessorD1Ev` at `0x0015F108` (36 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessorD2Ev` at `0x0015F108` (36 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessorD0Ev` at `0x0015F12C` (20 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusD1Ev` at `0x0015F140` (56 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusD2Ev` at `0x0015F140` (56 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusD0Ev` at `0x0015F178` (20 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessor7executeEv` at `0x0015F196` (98 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessorC1EPS0_` at `0x0015F1F8` (36 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocus13SyncProcessorC2EPS0_` at `0x0015F1F8` (36 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusC1Ev` at `0x0015F21C` (68 bytes)
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusC2Ev` at `0x0015F21C` (68 bytes)

**nflasha15_unpacked_unpacked/lib/viewUnified2.so**

- `_ZN12CmnViewFocusD1Ev` at `0x0017D8E4` (22 bytes)
- `_ZN12CmnViewFocus20getCenterPointAspectEPiS0_i` at `0x0017DC40` (88 bytes)
- `_ZN12CmnViewFocus14getViewPatternEv` at `0x0017DD40` (80 bytes)
- `_ZN12CmnViewFocusC1EP15ViewBaseProduct` at `0x0017DE84` (44 bytes)
- `_ZN12CmnViewFocus20getModelInfoFlexSpotEv` at `0x0017DEB0` (112 bytes)
- `_ZN12CmnViewFocus14isPanelRotatedEv` at `0x0017DF20` (24 bytes)
- `_ZN12CmnViewFocus13getOutputTypeEPi` at `0x0017E098` (44 bytes)
- `_ZN12CmnViewFocus22doConvertCoordOsdtoYuvEPiS0_` at `0x0017E0C8` (184 bytes)
- `_ZN12CmnViewFocus24doFlipHorizontalPositionEPi` at `0x0017E180` (48 bytes)
- `_ZN12CmnViewFocus22doConvertCoordYuvToOsdEPiS0_` at `0x0017E438` (184 bytes)
- `_ZN12CmnViewFocus20getFlexibleSpotPointEPiS0_` at `0x0017E4F0` (72 bytes)
- `_ZN12CmnViewFocus19resetOnlyFlexPointsEv` at `0x0017E960` (184 bytes)
- `_ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib` at `0x0017ED3C` (712 bytes)
- `_ZN12CmnViewFocus15resetFlexPointsEv` at `0x0017F094` (44 bytes)
- `_ZN12CmnViewFocus27resetFlexPointsAspectSwitchEi` at `0x0017F0C0` (48 bytes)
- `_ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii` at `0x0017F0F0` (280 bytes)
- `_ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_` at `0x0017F208` (124 bytes)
- `_ZN12CmnViewFocus44requestModelExecuteSetAfAreaModeExpandedFlexEiib` at `0x0017F314` (348 bytes)
- `_ZN12CmnViewFocus23isPhaseDetectAfAreaOnlyEv` at `0x0017F7B0` (88 bytes)
- `_ZN12CmnViewFocus29doCorrectionForNormalMovementEii` at `0x0017FB74` (320 bytes)
- `_ZN12CmnViewFocus19doShiftFlexibleSpotEiPiS0_b` at `0x0017FFF0` (464 bytes)
- `_ZN12CmnViewFocus20doLimitFramePositionERiS0_` at `0x001801C0` (190 bytes)
- `_ZN12CmnViewFocus25doAdjustAtBoundaryForSpotEPiS0_bb` at `0x00180280` (208 bytes)
- `_ZN12CmnViewFocus17doUpdateFlexArrowEjiib` at `0x00180350` (448 bytes)
- `_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv` at `0x00182780` (80 bytes)
- `_ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv` at `0x001828C0` (92 bytes)
- `_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x00184B54` (32 bytes)
- `_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x00185314` (12 bytes)
- `_ZN21CmnViewFeatureManager28isPhaseDetectSensorAvailableEv` at `0x001B5C0C` (30 bytes)
- `_ZN21CmnViewFeatureManager32isGPMAPhaseDetectSensorAvailableEv` at `0x001B5C2A` (20 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgrD1Ev` at `0x001B6468` (42 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr5isTopEv` at `0x001B64AA` (16 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr8isBottomEv` at `0x001B64BA` (20 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr6isLeftEv` at `0x001B64CE` (16 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr7isRightEv` at `0x001B64DE` (20 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr4moveEi` at `0x001B64F2` (110 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr9getCoordYEv` at `0x001B66B6` (28 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr9getCoordXEv` at `0x001B671C` (36 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr6setPosEii` at `0x001B6740` (298 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr17calcCoordOsdToYuvEiiPiS0_` at `0x001B6980` (76 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr21getCoordForZoomLayoutEPiS0_` at `0x001B69CC` (132 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr7getPosXEv` at `0x001B6A9A` (22 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr7getPosYEv` at `0x001B6ADE` (12 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr17getZoomPanelWidthEv` at `0x001B6B06` (14 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr18getZoomPanelHeightEv` at `0x001B6B14` (14 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr23getZoomPanelInsideWidthEv` at `0x001B6B22` (14 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr24getZoomPanelInsideHeightEv` at `0x001B6B30` (14 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr26getCameraInsideLayoutWidthEv` at `0x001B6B3E` (20 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr27getCameraInsideLayoutHeightEv` at `0x001B6B52` (20 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr9checkAPSCEv` at `0x001B6B68` (172 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr13setDeviceTypeEi` at `0x001B6F68` (28 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgrC1Eiii` at `0x001B6F84` (208 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr24getCoordXForPanelFlippedEv` at `0x001B7054` (30 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr24getCoordYForPanelFlippedEv` at `0x001B7072` (28 bytes)
- `_ZN38CmnViewFocusMagnificationCoordinateMgr17isRangeTouchPointEii` at `0x001B708E` (84 bytes)
- AF/focus imports: `_ZN12InputService21changeLancFocusStatusEi`, `_ZN13AppWidgetBase7isFocusEv`, `_ZN13AppWidgetBase8setFocusEb`, `cmnViewSettingNodeRootAfAreaContrastdetectAF`, `cmnViewSettingNodeRootDispContAFArea`, `cmnViewSettingNodeRootFocusMagnificationTime`, `cmnViewSettingNodeRootFocusMagnifier`, `cmnViewSettingNodeRootFocusMode`, `cmnViewSettingNodeRootFocusSet`, `cmnViewSettingNodeRootPhaseDetectionAF`, `cmnViewSettingNodeRootPhaseDetectionAFArea`

**nflasha15_unpacked_unpacked/lib/viewUnified3.so**

- AF/focus imports: `_ZN14PAS_2WayButton10setFocusUpEv`, `_ZN14PAS_2WayButton12setFocusDownEv`

**nflasha15_unpacked_unpacked/lib/viewUnified4.so**

- AF/focus imports: `_Z21Check_PAS_ExpandFocusPN2ux6wgtsys6WidgetE`, `_ZN12CmnViewFocus13getOutputTypeEPi`, `_ZN12CmnViewFocus14getViewPatternEv`, `_ZN12CmnViewFocus14isPanelRotatedEv`, `_ZN12CmnViewFocus15resetFlexPointsEv`, `_ZN12CmnViewFocus16afWindowZoneInfoE`, `_ZN12CmnViewFocus17doUpdateFlexArrowEjiib`, `_ZN12CmnViewFocus19doShiftFlexibleSpotEiPiS0_b`, `_ZN12CmnViewFocus19resetOnlyFlexPointsEv`, `_ZN12CmnViewFocus20doLimitFramePositionERiS0_`, `_ZN12CmnViewFocus20getCenterPointAspectEPiS0_i`, `_ZN12CmnViewFocus20getFlexibleSpotPointEPiS0_`, `_ZN12CmnViewFocus20getModelInfoFlexSpotEv`, `_ZN12CmnViewFocus22doConvertCoordOsdtoYuvEPiS0_`, `_ZN12CmnViewFocus22doConvertCoordYuvToOsdEPiS0_`, `_ZN12CmnViewFocus23isPhaseDetectAfAreaOnlyEv`, `_ZN12CmnViewFocus24doFlipHorizontalPositionEPi`, `_ZN12CmnViewFocus25doAdjustAtBoundaryForSpotEPiS0_bb`, `_ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii`, `_ZN12CmnViewFocus29doCorrectionForNormalMovementEii`, `_ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib`, `_ZN12CmnViewFocusC1EP15ViewBaseProduct`, `_ZN12CmnViewFocusD1Ev`, `_ZN14PAS_2WayButton10setFocusUpEv`, `_ZN14PAS_2WayButton12setFocusDownEv`, `_ZN15PAS_ExpandFocus11setOuterPosEii`, `_ZN15PAS_ExpandFocus12isDigZoomSetEb`, `_ZN15PAS_ExpandFocus16showHideArrowsUpEb`, `_ZN15PAS_ExpandFocus17setInnerFocusSizeENS_9FocusSizeEii`, `_ZN15PAS_ExpandFocus18showHideArrowsDownEb`, `_ZN15PAS_ExpandFocus18showHideArrowsLeftEb`, `_ZN15PAS_ExpandFocus19showHideArrowsRightEb`, `_ZN15PAS_ExpandFocus20setMagnificationRateEf`, `_ZN16LG_master_camera38Layoutlayout_CMN_M_REC_FOCUSCONTROL_LRC1Ev`, `_ZN16LG_master_camera42Layoutlayout_CMN_M_REC_EVF_FOCUSCONTROL_LRC1Ev`, `_ZN16WrapperFocusArea12getFocusAreaEP15ViewBaseProductPNS_18WRAPPER_FOCUS_AREAES2_`, `_ZN16WrapperFocusArea12setFocusAreaEP15ViewBaseProductNS_18WRAPPER_FOCUS_AREAE`, `_ZN16WrapperFocusArea7isInhOnEP15ViewBaseProductNS_18WRAPPER_FOCUS_AREAE`, `_ZN16WrapperFocusAreaC1Ev`, `_ZN16WrapperFocusAreaD1Ev`

**nflasha15_unpacked_unpacked/lib/viewUnified5.so**

- AF/focus imports: `_ZN14PAS_2WayButton10setFocusUpEv`, `_ZN14PAS_2WayButton12setFocusDownEv`

**nflasha15_unpacked_unpacked/lib/viewUnified7.so**

- AF/focus imports: `_Z21Check_ACT_BarFocus_MFPN2ux6wgtsys6WidgetE`, `_Z21Check_PAS_FocusWindowPN2ux6wgtsys6WidgetE`, `_ZN12CmnViewFocus15resetFlexPointsEv`, `_ZN12CmnViewFocus17doUpdateFlexArrowEjiib`, `_ZN12CmnViewFocus19doShiftFlexibleSpotEiPiS0_b`, `_ZN12CmnViewFocus20doLimitFramePositionERiS0_`, `_ZN12CmnViewFocus20getFlexibleSpotPointEPiS0_`, `_ZN12CmnViewFocus20getModelInfoFlexSpotEv`, `_ZN12CmnViewFocus23isPhaseDetectAfAreaOnlyEv`, `_ZN12CmnViewFocus25handleFlexSwitchingPointsEiiii`, `_ZN12CmnViewFocus29doCorrectionForNormalMovementEii`, `_ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib`, `_ZN12CmnViewFocus44requestModelExecuteSetAfAreaModeExpandedFlexEiib`, `_ZN12CmnViewFocusC1EP15ViewBaseProduct`, `_ZN12CmnViewFocusD1Ev`, `_ZN15PAS_FocusWindow14setAspectRatioEi`, `_ZN15PAS_FocusWindow16setFocusAreaModeENS_13FocusAreaModeE`, `_ZN15PAS_FocusWindow20setMagnificationRateEf`, `_ZN18WrapperSettingUtil15isPhaseDetectAFEv`, `_ZN21CmnViewFeatureManager28isPhaseDetectSensorAvailableEv`, `_ZN21CmnViewFeatureManager32isGPMAPhaseDetectSensorAvailableEv`, `_ZN24CmnViewModelWrpCamAfMode11setLocalNumEii`, `_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv`, `_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv`, `_ZN27CmnForUseMultipleViewStatus19setFocusAreaCStatusEb`, `cmnViewSettingNodeRootAFDriveSpeed`, `cmnViewSettingNodeRootAFDriveSpeedMovie`, `cmnViewSettingNodeRootAfAreaContrastdetectAF`, `cmnViewSettingNodeRootAfTrackingDuration`, `cmnViewSettingNodeRootAfTrackingSpeed`, `cmnViewSettingNodeRootContrastAF_FocusSet`, `cmnViewSettingNodeRootFocusArea`, `cmnViewSettingNodeRootFocusMode`, `cmnViewSettingNodeRootPhaseAF_FocusSet`, `cmnViewSettingNodeRootPhaseDetectionAF`

**nflasha15_unpacked_unpacked/lib/wrapperFocusArea.so**

- AF/focus imports: `_ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv`

**nflasha15_unpacked_unpacked/lib/wrapperSettingUtil.so**

- `_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x00003BAC` (32 bytes)
- `_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x0000436C` (12 bytes)
- AF/focus imports: `_ZN21CmnViewFeatureManager28isPhaseDetectSensorAvailableEv`

**nflasha16_unpacked_unpacked/lib/libandroid_runtime.so**

- AF/focus imports: `_ZN7android6Camera15cancelAutoFocusEv`, `_ZN7android6Camera9autoFocusEv`

**nflasha16_unpacked_unpacked/lib/libcamera.so**

- `_ZN7android20CameraHardwareDiadem18startTrackingFocusEii` at `0x0001D72C` (204 bytes)
- AF/focus imports: `_ZN7android16CameraParameters14KEY_FOCUS_MODEE`, `_ZN7android16CameraParameters15FOCUS_MODE_AUTOE`, `_ZN7android16CameraParameters15FOCUS_MODE_EDOFE`, `_ZN7android16CameraParameters16FOCUS_MODE_FIXEDE`, `_ZN7android16CameraParameters16FOCUS_MODE_MACROE`, `_ZN7android16CameraParameters19FOCUS_MODE_INFINITYE`, `_ZN7android16CameraParameters25KEY_SUPPORTED_FOCUS_MODESE`, `_ZN7android16CameraParameters27FOCUS_MODE_CONTINUOUS_VIDEOE`

**nflasha16_unpacked_unpacked/lib/libcameraex_jni.so**

- AF/focus imports: `_ZNK7android8CameraEx17getFocusAreaInfosEi`

## Direct callers

### A7

**nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so**
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8setValueEi` (`0x00067D44`) → `PLT:_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea20isFeatureGpmaEnabledEv` at `0x00067D64`
- `_ZN51CmnViewProcessDataElementCustomExposureCompensation21isGrayedOutWithReasonERNS_33CUSTOMELEMENT_EXPOSURECOMP_REASONE` (`0x0005BDE8`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x0005BE0E`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea11isGrayedOutEv` (`0x00054094`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFArea21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x0005409C`
- `_ZN40CmnViewProcessDataElementCustomFocusModeD0Ev` (`0x0004CF90`) → `PLT:_ZN40CmnViewProcessDataElementCustomFocusModeD1Ev` at `0x0004CF96`
- `_ZN40CmnViewProcessDataElementCustomFocusArea11getInstanceEv` (`0x0004E358`) → `PLT:_ZN40CmnViewProcessDataElementCustomFocusAreaC1Ev` at `0x0004E37A`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11isGrayedOutEv` (`0x00067C18`) → `PLT:_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea21isGrayedOutWithReasonERNS_35CUSTOMELEMENT_PHASEFOCUSAREA_REASONE` at `0x00067C20`
- `_ZN39CmnViewProcessDataElementCustomFocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` (`0x0005F884`) → `PLT:_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv` at `0x0005F8A2`
- `_ZN39CmnViewProcessDataElementCustomFocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` (`0x0005F884`) → `PLT:_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv` at `0x0005F8DA`
- `_ZN39CmnViewProcessDataElementCustomFocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` (`0x0005F884`) → `PLT:_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv` at `0x0005F8E2`
- `_ZN39CmnViewProcessDataElementCustomFocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` (`0x0005F884`) → `PLT:_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv` at `0x0005FA0E`
- `_ZN39CmnViewProcessDataElementCustomFocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` (`0x0005F884`) → `PLT:_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv` at `0x0005FA16`
- `_ZN39CmnViewProcessDataElementCustomFocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` (`0x0005F884`) → `PLT:_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv` at `0x0005FABA`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea8getValueERi` (`0x000540A8`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFArea21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x000540BC`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea8getValueERi` (`0x000540A8`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x000540CE`
- `_ZN52CmnViewProcessDataElementCustomCommonShootingSetting11isGrayedOutEv` (`0x00053C58`) → `PLT:_ZN52CmnViewProcessDataElementCustomCommonShootingSetting21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x00053C60`
- `_ZN40CmnViewProcessDataElementCustomFocusArea11isGrayedOutEv` (`0x0005EDBC`) → `PLT:_ZN40CmnViewProcessDataElementCustomFocusArea21isGrayedOutWithReasonERNS_30CUSTOMELEMENT_FOCUSAREA_REASONE` at `0x0005EDC4`
- `_ZN44CmnViewProcessDataElementCustomExposureModes8getValueERi` (`0x0005C3D6`) → `PLT:_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x0005C4E6`
- `_ZN44CmnViewProcessDataElementCustomExposureModes8getValueERi` (`0x0005C3D6`) → `PLT:_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv` at `0x0005C4EC`
- `_ZN40CmnViewProcessDataElementCustomFocusArea8setValueEi` (`0x0005EAAC`) → `PLT:_ZN12CmnViewFocusC1EP15ViewBaseProduct` at `0x0005EB3C`
- `_ZN40CmnViewProcessDataElementCustomFocusArea8setValueEi` (`0x0005EAAC`) → `PLT:_ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_` at `0x0005EB4C`
- `_ZN40CmnViewProcessDataElementCustomFocusArea8setValueEi` (`0x0005EAAC`) → `PLT:_ZN12CmnViewFocusD1Ev` at `0x0005EB52`
- `_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSetD0Ev` (`0x0004F75C`) → `PLT:_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSetD1Ev` at `0x0004F762`
- `_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSet11getInstanceEv` (`0x0004F770`) → `PLT:_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSetC1Ev` at `0x0004F792`
- `_ZN48CmnViewProcessDataElementCustomMovieExposureMode8getValueERi` (`0x0006504C`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x0006508E`
- `_ZN46CmnViewProcessDataElementCustomFocusHoldButtonD0Ev` (`0x0004E70C`) → `PLT:_ZN46CmnViewProcessDataElementCustomFocusHoldButtonD1Ev` at `0x0004E712`
- `_ZN39CmnViewProcessDataElementCustomFocusSet10getCautionERi` (`0x0005FAE0`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x0005FAF2`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea8execProcEv` (`0x0005420C`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFArea21isGpma2ANDPhaseDiffAFEv` at `0x00054210`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier11getInstanceEv` (`0x0004F8AC`) → `PLT:_ZN45CmnViewProcessDataElementCustomFocusMagnifierC1Ev` at `0x0004F8CE`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea14isValueDisableEi` (`0x00067FC4`) → `PLT:_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea21isGpma2ANDPhaseDiffAFEv` at `0x00067FCA`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier11isGrayedOutEv` (`0x0005F280`) → `PLT:_ZN45CmnViewProcessDataElementCustomFocusMagnifier21isGrayedOutWithReasonERNS_29CUSTOMELEMENT_FOCUSMAG_REASONE` at `0x0005F288`
- `_ZN48CmnViewProcessDataElementCustomMovieExposureMode16isValueGrayedOutEi` (`0x00064E30`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x00064E48`
- `_ZN39CmnViewProcessDataElementCustomFocusSet11isGrayedOutEv` (`0x0005FB1E`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x0005FB26`
- `_ZN40CmnViewProcessDataElementCustomFocusAreaD0Ev` (`0x0004E344`) → `PLT:_ZN40CmnViewProcessDataElementCustomFocusAreaD1Ev` at `0x0004E34A`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaD0Ev` (`0x0004E9AC`) → `PLT:_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaD1Ev` at `0x0004E9B2`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11getInstanceEv` (`0x0004E9C0`) → `PLT:_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaC1Ev` at `0x0004E9E2`
- `_ZN52CmnViewProcessDataElementCustomMovieRecordingSetting24updateCenterFlexibleSpotEv` (`0x000660B4`) → `PLT:_ZN12CmnViewFocusC1EP15ViewBaseProduct` at `0x000660D0`
- `_ZN52CmnViewProcessDataElementCustomMovieRecordingSetting24updateCenterFlexibleSpotEv` (`0x000660B4`) → `PLT:_ZN12CmnViewFocus15resetFlexPointsEv` at `0x00066102`
- `_ZN52CmnViewProcessDataElementCustomMovieRecordingSetting24updateCenterFlexibleSpotEv` (`0x000660B4`) → `PLT:_ZN12CmnViewFocus19resetOnlyFlexPointsEv` at `0x0006610C`
- `_ZN52CmnViewProcessDataElementCustomMovieRecordingSetting24updateCenterFlexibleSpotEv` (`0x000660B4`) → `PLT:_ZN12CmnViewFocusD1Ev` at `0x00066114`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifierD0Ev` (`0x0004F898`) → `PLT:_ZN45CmnViewProcessDataElementCustomFocusMagnifierD1Ev` at `0x0004F89E`
- `_ZN46CmnViewProcessDataElementCustomFocusHoldButton8getValueERi` (`0x0005EFA0`) → `PLT:_ZN46CmnViewProcessDataElementCustomFocusHoldButton24getValueFromBackupCustomERi` at `0x0005EFAA`
- `_ZN40CmnViewProcessDataElementCustomFocusMode11getInstanceEv` (`0x0004CFA4`) → `PLT:_ZN40CmnViewProcessDataElementCustomFocusModeC1Ev` at `0x0004CFC6`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8getValueERi` (`0x00067C54`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x00067C6C`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8getValueERi` (`0x00067C54`) → `PLT:_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea20isFeatureGpmaEnabledEv` at `0x00067C74`
- `_ZN39CmnViewProcessDataElementCustomFocusSetD0Ev` (`0x0004F978`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSetD1Ev` at `0x0004F97E`
- `_ZN40CmnViewProcessDataElementCustomFocusArea8getValueERi` (`0x0005EBD0`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x0005EBE8`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier8execProcEv` (`0x0005F100`) → `PLT:_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv` at `0x0005F120`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier8execProcEv` (`0x0005F100`) → `PLT:_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv` at `0x0005F128`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier8execProcEv` (`0x0005F100`) → `PLT:_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x0005F132`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier8execProcEv` (`0x0005F100`) → `PLT:_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv` at `0x0005F140`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier8execProcEv` (`0x0005F100`) → `PLT:_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv` at `0x0005F150`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier8execProcEv` (`0x0005F100`) → `PLT:_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv` at `0x0005F18A`
- `_ZN46CmnViewProcessDataElementCustomFocusHoldButton8setValueEi` (`0x0005EF54`) → `PLT:_ZN46CmnViewProcessDataElementCustomFocusHoldButton22setValueToBackupCustomEi` at `0x0005EF5A`
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaD0Ev` (`0x0004F828`) → `PLT:_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaD1Ev` at `0x0004F82E`
- `_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSet11isGrayedOutEv` (`0x000546CC`) → `PLT:_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x000546D4`
- `_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSet8getValueERi` (`0x000544A8`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x000544D8`
- `_ZN39CmnViewProcessDataElementCustomFocusSet18ActionSetExpansionEv` (`0x0005FB8C`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSet5isLCDEv` at `0x0005FB94`
- `_ZN39CmnViewProcessDataElementCustomFocusSet18ActionSetExpansionEv` (`0x0005FB8C`) → `PLT:_ZN40CmnViewModelWrpCameraFocusCheckExpansion25getFocusCheckExpStartStopEv` at `0x0005FBD2`
- `_ZN39CmnViewProcessDataElementCustomFocusSet18ActionSetExpansionEv` (`0x0005FB8C`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSet16isMFAssistEnableEv` at `0x0005FBDC`
- `_ZN39CmnViewProcessDataElementCustomFocusSet18ActionSetExpansionEv` (`0x0005FB8C`) → `PLT:_ZN40CmnViewModelWrpCameraFocusCheckExpansion22setFocusCheckExpansionEi` at `0x0005FBE4`
- `_ZN39CmnViewProcessDataElementCustomFocusSet18ActionSetExpansionEv` (`0x0005FB8C`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSet16isMFAssistEnableEv` at `0x0005FC08`
- `_ZN39CmnViewProcessDataElementCustomFocusSet18ActionSetExpansionEv` (`0x0005FB8C`) → `PLT:_ZN40CmnViewModelWrpCameraFocusCheckExpansion22setFocusCheckExpansionEi` at `0x0005FC10`
- `_ZN46CmnViewProcessDataElementCustomFocusHoldButton11getInstanceEv` (`0x0004E720`) → `PLT:_ZN46CmnViewProcessDataElementCustomFocusHoldButtonC1Ev` at `0x0004E742`
- `_ZN44CmnViewProcessDataElementCustomExposureModes16isValueGrayedOutEi` (`0x0005C2EC`) → `PLT:_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x0005C3A0`
- `_ZN44CmnViewProcessDataElementCustomExposureModes16isValueGrayedOutEi` (`0x0005C2EC`) → `PLT:_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv` at `0x0005C3A6`
- `_ZN46CmnViewProcessDataElementCustomFocusHoldButton22setValueToBackupCustomEi` (`0x0005EF20`) → `PLT:_ZN46CmnViewProcessDataElementCustomFocusHoldButton27convertValueIdToBackupValueEiRi` at `0x0005EF32`
- `_ZN39CmnViewProcessDataElementCustomFocusSet8execProcEv` (`0x0005FC30`) → `PLT:_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv` at `0x0005FC52`
- `_ZN39CmnViewProcessDataElementCustomFocusSet8execProcEv` (`0x0005FC30`) → `PLT:_ZN40CmnViewModelWrpCameraFocusCheckExpansion22getFocusExpansionLevelEv` at `0x0005FC8E`
- `_ZN39CmnViewProcessDataElementCustomFocusSet8execProcEv` (`0x0005FC30`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSet18ActionSetExpansionEv` at `0x0005FC96`
- `_ZN39CmnViewProcessDataElementCustomFocusSet8execProcEv` (`0x0005FC30`) → `PLT:_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv` at `0x0005FCCA`
- `_ZN39CmnViewProcessDataElementCustomFocusSet8execProcEv` (`0x0005FC30`) → `PLT:_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv` at `0x0005FCD2`
- `_ZN45CmnViewProcessDataElementCustomContrastAFAreaD0Ev` (`0x0004E93C`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFAreaD1Ev` at `0x0004E942`
- `_ZN39CmnViewProcessDataElementCustomFocusSet11getInstanceEv` (`0x0004F98C`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSetC1Ev` at `0x0004F9AE`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea24isFeatureContrastEnabledEv` (`0x00067C2C`) → `PLT:_ZN26CmnViewModelWrpCameraFocus31getPhaseDetectSensorLensAdapterEv` at `0x00067C30`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier21isGrayedOutWithReasonERNS_29CUSTOMELEMENT_FOCUSMAG_REASONE` (`0x0005F1C4`) → `PLT:_ZN26CmnViewModelWrpCameraFocus12getFocusModeEv` at `0x0005F1EA`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier21isGrayedOutWithReasonERNS_29CUSTOMELEMENT_FOCUSMAG_REASONE` (`0x0005F1C4`) → `PLT:_ZN26CmnViewModelWrpCameraFocus18getAutoFocusSetValEv` at `0x0005F1F2`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier21isGrayedOutWithReasonERNS_29CUSTOMELEMENT_FOCUSMAG_REASONE` (`0x0005F1C4`) → `PLT:_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x0005F1FC`
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea11getInstanceEv` (`0x0004F83C`) → `PLT:_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaC1Ev` at `0x0004F85E`
- `_ZN47CmnViewProcessDataElementCustomImageAspectRatio8setValueEi` (`0x00060EF4`) → `PLT:_ZN12CmnViewFocusC1EP15ViewBaseProduct` at `0x00060FA8`
- `_ZN47CmnViewProcessDataElementCustomImageAspectRatio8setValueEi` (`0x00060EF4`) → `PLT:_ZN12CmnViewFocus20getCenterPointAspectEPiS0_i` at `0x00060FBA`
- `_ZN47CmnViewProcessDataElementCustomImageAspectRatio8setValueEi` (`0x00060EF4`) → `PLT:_ZN12CmnViewFocus15resetFlexPointsEv` at `0x00060FFE`
- `_ZN47CmnViewProcessDataElementCustomImageAspectRatio8setValueEi` (`0x00060EF4`) → `PLT:_ZN12CmnViewFocus19resetOnlyFlexPointsEv` at `0x0006106C`
- `_ZN47CmnViewProcessDataElementCustomImageAspectRatio8setValueEi` (`0x00060EF4`) → `PLT:_ZN12CmnViewFocusD1Ev` at `0x00061074`

**nflasha15_unpacked_unpacked/lib/cmnFnWrapper.so**
- `_ZN12CmnFnWrapper27getSingleLayerFunctionValueEP15ViewBaseProducti` (`0x00006308`) → `PLT:_ZN16WrapperFocusMode12getFocusModeEP15ViewBaseProductPNS_18WRAPPER_FOCUS_MODEES2_` at `0x00006488`
- `_ZN12CmnFnWrapper27getSingleLayerFunctionValueEP15ViewBaseProducti` (`0x00006308`) → `PLT:_ZN12CmnFnWrapper28ConvertfocusmodeEnumtoMenuIdEN16WrapperFocusMode18WRAPPER_FOCUS_MODEE` at `0x00006490`
- `_ZN12CmnFnWrapper27getSingleLayerFunctionValueEP15ViewBaseProducti` (`0x00006308`) → `PLT:_ZN16WrapperFocusArea12getFocusAreaEP15ViewBaseProductPNS_18WRAPPER_FOCUS_AREAES2_` at `0x0000649E`
- `_ZN12CmnFnWrapper27getSingleLayerFunctionValueEP15ViewBaseProducti` (`0x00006308`) → `PLT:_ZN12CmnFnWrapper25ConvertAfAreaEnumtoMenuIdEN16WrapperFocusArea18WRAPPER_FOCUS_AREAE` at `0x000064A6`
- `_ZN12CmnFnWrapperD1Ev` (`0x00005B6C`) → `PLT:_ZN16WrapperFocusModeD1Ev` at `0x00005B84`
- `_ZN12CmnFnWrapperD1Ev` (`0x00005B6C`) → `PLT:_ZN16WrapperFocusAreaD1Ev` at `0x00005B8A`
- `_ZN12CmnFnWrapperD1Ev` (`0x00005B6C`) → `PLT:_ZN16WrapperFocusModeD1Ev` at `0x00005C38`
- `_ZN12CmnFnWrapperD1Ev` (`0x00005B6C`) → `PLT:_ZN16WrapperFocusAreaD1Ev` at `0x00005C40`
- `_ZN12CmnFnWrapperD2Ev` (`0x00005B6C`) → `PLT:_ZN16WrapperFocusModeD1Ev` at `0x00005B84`
- `_ZN12CmnFnWrapperD2Ev` (`0x00005B6C`) → `PLT:_ZN16WrapperFocusAreaD1Ev` at `0x00005B8A`
- `_ZN12CmnFnWrapperD2Ev` (`0x00005B6C`) → `PLT:_ZN16WrapperFocusModeD1Ev` at `0x00005C38`
- `_ZN12CmnFnWrapperD2Ev` (`0x00005B6C`) → `PLT:_ZN16WrapperFocusAreaD1Ev` at `0x00005C40`
- `_ZN12CmnFnWrapper5isInhEP15ViewBaseProductii` (`0x00006FB8`) → `PLT:_ZN12CmnFnWrapper25ConvertAfareaMenuIDtoEnumEi` at `0x00007140`
- `_ZN12CmnFnWrapper5isInhEP15ViewBaseProductii` (`0x00006FB8`) → `PLT:_ZN12CmnFnWrapper28ConvertfocusmodeMenuIDtoEnumEi` at `0x00007156`
- `_ZN12CmnFnWrapperC1Ev` (`0x00005996`) → `PLT:_ZN16WrapperFocusAreaC1Ev` at `0x00005A90`
- `_ZN12CmnFnWrapperC1Ev` (`0x00005996`) → `PLT:_ZN16WrapperFocusModeC1Ev` at `0x00005A9A`
- `_ZN12CmnFnWrapperC1Ev` (`0x00005996`) → `PLT:_ZN16WrapperFocusModeD1Ev` at `0x00005AB4`
- `_ZN12CmnFnWrapperC1Ev` (`0x00005996`) → `PLT:_ZN16WrapperFocusAreaD1Ev` at `0x00005ABC`
- `_ZN12CmnFnWrapper27setSingleLayerFunctionValueEP15ViewBaseProductii` (`0x00006500`) → `PLT:_ZN12CmnFnWrapper25ConvertAfareaMenuIDtoEnumEi` at `0x0000667A`
- `_ZN12CmnFnWrapper27setSingleLayerFunctionValueEP15ViewBaseProductii` (`0x00006500`) → `PLT:_ZN12CmnFnWrapper28ConvertfocusmodeMenuIDtoEnumEi` at `0x00006690`
- `_ZN12CmnFnWrapperC2Ev` (`0x00005996`) → `PLT:_ZN16WrapperFocusAreaC1Ev` at `0x00005A90`
- `_ZN12CmnFnWrapperC2Ev` (`0x00005996`) → `PLT:_ZN16WrapperFocusModeC1Ev` at `0x00005A9A`
- `_ZN12CmnFnWrapperC2Ev` (`0x00005996`) → `PLT:_ZN16WrapperFocusModeD1Ev` at `0x00005AB4`
- `_ZN12CmnFnWrapperC2Ev` (`0x00005996`) → `PLT:_ZN16WrapperFocusAreaD1Ev` at `0x00005ABC`

**nflasha15_unpacked_unpacked/lib/CmnShootingInfoLayoutMgr.so**
- `_ZN18CmnShootingInfoMgrC1Ev` (`0x000048BC`) → `PLT:_ZN13ACT_IconFocusC1Ev` at `0x00004900`
- `_ZN18CmnShootingInfoMgrC1Ev` (`0x000048BC`) → `PLT:_ZN14ACT_IconAfAreaC1Ev` at `0x0000490E`
- `_ZN18CmnShootingInfoMgrC1Ev` (`0x000048BC`) → `PLT:_ZN14ACT_IconAfAreaD1Ev` at `0x00004C26`
- `_ZN18CmnShootingInfoMgrC1Ev` (`0x000048BC`) → `PLT:_ZN13ACT_IconFocusD1Ev` at `0x00004C2E`
- `_ZN18CmnShootingInfoMgrC2Ev` (`0x000048BC`) → `PLT:_ZN13ACT_IconFocusC1Ev` at `0x00004900`
- `_ZN18CmnShootingInfoMgrC2Ev` (`0x000048BC`) → `PLT:_ZN14ACT_IconAfAreaC1Ev` at `0x0000490E`
- `_ZN18CmnShootingInfoMgrC2Ev` (`0x000048BC`) → `PLT:_ZN14ACT_IconAfAreaD1Ev` at `0x00004C26`
- `_ZN18CmnShootingInfoMgrC2Ev` (`0x000048BC`) → `PLT:_ZN13ACT_IconFocusD1Ev` at `0x00004C2E`
- `_ZN18CmnShootingInfoMgrD1Ev` (`0x00004524`) → `PLT:_ZN14ACT_IconAfAreaD1Ev` at `0x000046A8`
- `_ZN18CmnShootingInfoMgrD1Ev` (`0x00004524`) → `PLT:_ZN13ACT_IconFocusD1Ev` at `0x000046B0`
- `_ZN18CmnShootingInfoMgrD1Ev` (`0x00004524`) → `PLT:_ZN14ACT_IconAfAreaD1Ev` at `0x0000486E`
- `_ZN18CmnShootingInfoMgrD1Ev` (`0x00004524`) → `PLT:_ZN13ACT_IconFocusD1Ev` at `0x00004878`
- `_ZN18CmnShootingInfoMgrD2Ev` (`0x00004524`) → `PLT:_ZN14ACT_IconAfAreaD1Ev` at `0x000046A8`
- `_ZN18CmnShootingInfoMgrD2Ev` (`0x00004524`) → `PLT:_ZN13ACT_IconFocusD1Ev` at `0x000046B0`
- `_ZN18CmnShootingInfoMgrD2Ev` (`0x00004524`) → `PLT:_ZN14ACT_IconAfAreaD1Ev` at `0x0000486E`
- `_ZN18CmnShootingInfoMgrD2Ev` (`0x00004524`) → `PLT:_ZN13ACT_IconFocusD1Ev` at `0x00004878`

**nflasha15_unpacked_unpacked/lib/dataflowInfraFramework.so**
- `_ZN31C_DataflowInfra_Entry_FocusInfoD0Ev` (`0x0001F2E8`) → `PLT:_ZN31C_DataflowInfra_Entry_FocusInfoD1Ev` at `0x0001F2EE`

**nflasha15_unpacked_unpacked/lib/libInfraScalarMpr.so**
- `_ZN18InfraScalarMprCore22CallMprSetContentPointEPNS_10CallerInfoEPN17DefInfraScalarMpr14EntryConditionEPNS2_7EntryIdEi` (`0x0001BE48`) → `PLT:_ZN5MprIf20SetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm` at `0x0001BF00`

**nflasha15_unpacked_unpacked/lib/libInputServant.so**
- `ISV_sync_cb` (`0x000030A8`) → `PLT:ISH_convert_focus2isv` at `0x0000312A`
- `ISV_sync_cb` (`0x000030A8`) → `PLT:focus_cb` at `0x00003242`

**nflasha15_unpacked_unpacked/lib/libObj.so**
- `_ZN12CmnFnWrapperD1Ev` (`0x0083A7FE`) → `PLT:_ZN16WrapperFocusModeD1Ev` at `0x0083A816`
- `_ZN12CmnFnWrapperD1Ev` (`0x0083A7FE`) → `PLT:_ZN16WrapperFocusAreaD1Ev` at `0x0083A81C`
- `_ZN12CmnFnWrapperD1Ev` (`0x0083A7FE`) → `PLT:_ZN16WrapperFocusModeD1Ev` at `0x0083A8CA`
- `_ZN12CmnFnWrapperD1Ev` (`0x0083A7FE`) → `PLT:_ZN16WrapperFocusAreaD1Ev` at `0x0083A8D2`
- `_ZN12CmnFnWrapper27getSingleLayerFunctionValueEP15ViewBaseProducti` (`0x0083AF98`) → `PLT:_ZN16WrapperFocusMode12getFocusModeEP15ViewBaseProductPNS_18WRAPPER_FOCUS_MODEES2_` at `0x0083B118`
- `_ZN12CmnFnWrapper27getSingleLayerFunctionValueEP15ViewBaseProducti` (`0x0083AF98`) → `PLT:_ZN16WrapperFocusArea12getFocusAreaEP15ViewBaseProductPNS_18WRAPPER_FOCUS_AREAES2_` at `0x0083B12E`
- `_ZN16WrapperFocusArea12setFocusAreaEP15ViewBaseProductNS_18WRAPPER_FOCUS_AREAE` (`0x00862184`) → `PLT:_ZN16WrapperFocusArea7isInhOnEP15ViewBaseProductNS_18WRAPPER_FOCUS_AREAE` at `0x00862192`
- `_ZN12CmnFnWrapperC1Ev` (`0x0083A628`) → `PLT:_ZN16WrapperFocusAreaC1Ev` at `0x0083A722`
- `_ZN12CmnFnWrapperC1Ev` (`0x0083A628`) → `PLT:_ZN16WrapperFocusModeC1Ev` at `0x0083A72C`
- `_ZN12CmnFnWrapperC1Ev` (`0x0083A628`) → `PLT:_ZN16WrapperFocusModeD1Ev` at `0x0083A746`
- `_ZN12CmnFnWrapperC1Ev` (`0x0083A628`) → `PLT:_ZN16WrapperFocusAreaD1Ev` at `0x0083A74E`
- `_ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_` (`0x0086C2A4`) → `PLT:_ZN12CmnViewFocus22doSetTouchPointInRangeEPiS0_` at `0x0086C2E8`
- `_ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_` (`0x0086C2A4`) → `PLT:_ZN12CmnViewFocus12doCompBorderEPiS0_` at `0x0086C2F2`
- `_ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_` (`0x0086C2A4`) → `PLT:_ZN12CmnViewFocus12doCompCenterEPiS0_` at `0x0086C2FC`
- `_ZN12CmnViewFocus27doSetFlexibleSpotFromBackupEPiS0_` (`0x0086C2A4`) → `PLT:_ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib` at `0x0086C308`
- `_ZN17CmnViewRemoteUtilC1Ev` (`0x0083F5D0`) → `PLT:_ZN16WrapperFocusModeC1Ev` at `0x0083F670`
- `_ZN12CmnViewFocus20getFlexibleSpotPointEPiS0_` (`0x0086BBB0`) → `PLT:_ZN12CmnViewFocus22doConvertCoordYuvToOsdEPiS0_` at `0x0086BBE2`

**nflasha15_unpacked_unpacked/lib/libScalarDaemon.so**
- `_ZN12SCALARDAEMON17FocusAreaPosition26convertToScalarCoordinatesERKSt4pairIiiE` (`0x000E0ABE`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_` at `0x000E0AE4`
- `_ZN12SCALARDAEMON24CameraSettingInheritance27preserveCameraSettingAfModeEPNS_27CameraSettingParameterEntryEPNS_20SystemParameterEntryEi` (`0x000DDB24`) → `PLT:_ZN12SCALARDAEMON24CameraSettingInheritance13getBkupAfModeEiPi` at `0x000DDB46`
- `_ZN12SCALARDAEMON17FocusAreaPosition23convertToOsdCoordinatesERKSt4pairIiiE` (`0x000E0A5C`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_` at `0x000E0A96`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x001046D0`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter12setFocusModeEii` at `0x00104E26`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x001046D0`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter13setAfAreaModeEi` at `0x00104EB0`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x001046D0`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition23convertToOsdCoordinatesERKSt4pairIiiE` at `0x00104EF2`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x001046D0`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotModeESt4pairIiiEb` at `0x00104EFC`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x001046D0`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition23convertToOsdCoordinatesERKSt4pairIiiE` at `0x00105002`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x001046D0`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotModeESt4pairIiiEb` at `0x0010500C`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x001046D0`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotSizeEi` at `0x00105052`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x001046D0`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setPictureEffectSoftFocusEi` at `0x00105728`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x001046D0`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter18setAfAreaLocalModeEi` at `0x0010625E`
- `_ZN12SCALARDAEMON47CommandProcessorCameraStartPreviewMagnification14AsyncProcessor7executeEv` (`0x00116158`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_` at `0x00116296`
- `_ZN12SCALARDAEMON47CommandProcessorCameraStartPreviewMagnification14AsyncProcessor7executeEv` (`0x00116158`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition23convertToOsdCoordinatesERKSt4pairIiiE` at `0x001162CA`
- `_ZN12SCALARDAEMON47CommandProcessorCameraStartPreviewMagnification14AsyncProcessor7executeEv` (`0x00116158`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera22setFocusCheckExpansionEiSt4pairIiiE` at `0x00116304`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED1Ev` (`0x000EEAB4`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE8_M_clearEv` at `0x000EEABA`
- `_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorD0Ev` (`0x00114914`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorD1Ev` at `0x0011491A`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessor7executeEv` (`0x000FF050`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera17focusStopForStillEv` at `0x000FF132`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessor7executeEv` (`0x000FF050`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera17focusStopForMovieEv` at `0x000FF156`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessor7executeEv` (`0x000FF050`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForStillEii` at `0x000FF192`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessor7executeEv` (`0x000FF050`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForMovieEii` at `0x000FF1BA`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessor7executeEv` (`0x000FF050`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForStillEii` at `0x000FF1F6`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessor7executeEv` (`0x000FF050`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForMovieEii` at `0x000FF21A`
- `_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfoD0Ev` (`0x0010CED0`) → `PLT:_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfoD1Ev` at `0x0010CED6`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusC1Ev` (`0x000FF00C`) → `PLT:_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorC1EPS0_` at `0x000FF02C`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1Ev` (`0x000EE6C6`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2Ev` at `0x000EE6CC`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters10initializeEN15ScalarDaemonMsg25MSG_PARAM_CAMERA_REC_MODEE` (`0x00103F8C`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition26convertToScalarCoordinatesERKSt4pairIiiE` at `0x0010424A`
- `_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5beginEv` (`0x0010D0FC`) → `PLT:_ZNSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1EPKSt15_List_node_base` at `0x0010D108`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED2Ev` (`0x000EEAC2`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED2Ev` at `0x000EEAC8`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv` (`0x000E0B32`) → `PLT:_ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1EPSt15_List_node_base` at `0x000E0B3C`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x0010D250`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1Ev` at `0x0010D396`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x0010D250`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE` at `0x0010D400`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x0010D250`) → `PLT:_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE4sizeEv` at `0x0010D408`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x0010D250`) → `PLT:_ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1Ev` at `0x0010D426`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x0010D250`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5beginEv` at `0x0010D42C`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x0010D250`) → `PLT:_ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEppEv` at `0x0010D4AE`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x0010D250`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv` at `0x0010D4B6`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x0010D250`) → `PLT:_ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_` at `0x0010D4C4`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1Ev` (`0x000EE6B2`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE10_List_implC1Ev` at `0x000EE6B8`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1Ev` (`0x000EE6B2`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE7_M_initEv` at `0x000EE6BE`
- `_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_` (`0x000E03CC`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getImagerAspectRatioEv` at `0x000E03EC`
- `_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_` (`0x000E03CC`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE` at `0x000E03FA`
- `_ZN12SCALARDAEMON32CommandProcessorImgFilterExecute16executeSoftFocusEv` (`0x001245D8`) → `PLT:_ZN12SCALARDAEMON28SystemEventIssuerImageFilter15filterSoftFocusEiii` at `0x0012468E`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED2Ev` (`0x000EEAB4`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE8_M_clearEv` at `0x000EEABA`
- `_ZN12SCALARDAEMON30CommandProcessorCameraAdjustAF14AsyncProcessor7executeEv` (`0x0010A994`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter18setAutoFocusAdjustEii` at `0x0010AB10`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9push_backERKS2_` (`0x000E0CDE`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv` at `0x000E0CE6`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9push_backERKS2_` (`0x000E0CDE`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9_M_insertESt14_List_iteratorIS2_ERKS2_` at `0x000E0CF0`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE14_M_create_nodeERKS2_` (`0x000E0CA4`) → `PLT:_ZN9__gnu_cxx13new_allocatorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEE9constructEPS3_RKS3_` at `0x000E0CBA`
- `_ZN12SCALARDAEMON17FocusAreaPosition29convertScalarToYUVCoordinatesERKSt4pairIiiE` (`0x000E0998`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getYUVCoordinateSystemERSt4pairIiiES3_` at `0x000E09D2`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusC1Ev` (`0x000FEAF0`) → `PLT:_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC1EPS0_` at `0x000FEB10`
- `_ZN12SCALARDAEMON21GridLineEventCallbackENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (`0x000F4D8C`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition19getCurrentYUVLayoutEv` at `0x000F51EA`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5clearEv` (`0x000E0B98`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE8_M_clearEv` at `0x000E0B9E`
- `_ZN12SCALARDAEMON29CommandProcessorFactoryCamera15createProcessorEN15ScalarDaemonMsg10MESSAGE_IDE` (`0x00108B58`) → `PLT:_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusC1Ev` at `0x00108C52`
- `_ZN12SCALARDAEMON17FocusAreaPosition29convertYUVToScalarCoordinatesERKSt4pairIiiE` (`0x000E09FA`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getYUVCoordinateSystemERSt4pairIiiES3_` at `0x000E0A20`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusC2Ev` (`0x000FF00C`) → `PLT:_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorC1EPS0_` at `0x000FF02C`
- `_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorD0Ev` (`0x001148DC`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorD1Ev` at `0x001148E2`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2Ev` (`0x000EE6C6`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2Ev` at `0x000EE6CC`
- `_ZN12SCALARDAEMON17FocusAreaPosition19getCurrentYUVLayoutEv` (`0x000E0644`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition24getCurrentAspectRatioActEv` at `0x000E06D4`
- `_ZN12SCALARDAEMON17FocusAreaPosition19getCurrentYUVLayoutEv` (`0x000E0644`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition12getYUVLayoutENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOE` at `0x000E06FA`
- `_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_` (`0x000E0730`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition24getCurrentAspectRatioActEv` at `0x000E07AC`
- `_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_` (`0x000E0730`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_` at `0x000E07D4`
- `_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionC1Ev` (`0x00114AA0`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorC1EPS0_` at `0x00114AC0`
- `_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionC1Ev` (`0x00114AA0`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorC1EPS0_` at `0x00114AD0`
- `_ZN12SCALARDAEMON17FocusAreaPosition20flipVerticalPositionERSt4pairIiiE` (`0x000E091C`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_` at `0x000E093A`
- `_ZSt10__distanceISt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEENSt15iterator_traitsIT_E15difference_typeES6_S6_St18input_iterator_tag` (`0x0010D1FC`) → `PLT:_ZNSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEppEv` at `0x0010D20E`
- `_ZSt10__distanceISt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEENSt15iterator_traitsIT_E15difference_typeES6_S6_St18input_iterator_tag` (`0x0010D1FC`) → `PLT:_ZNKSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_` at `0x0010D216`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2Ev` (`0x000EE6B2`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE10_List_implC1Ev` at `0x000EE6B8`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2Ev` (`0x000EE6B2`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE7_M_initEv` at `0x000EE6BE`
- `_ZN12SCALARDAEMON46CommandProcessorCameraStopPreviewMagnification14AsyncProcessor7executeEv` (`0x00118138`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera22setFocusCheckExpansionEi` at `0x0011817E`
- `_ZN12SCALARDAEMON30CommandProcessorGetVideoLayout14AsyncProcessor7executeEv` (`0x0012C808`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition19getCurrentYUVLayoutEv` at `0x0012CAAC`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` (`0x000E0CF8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition23getMovieSteadyShotStateENS0_8REC_MODEE` at `0x000E0D78`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` (`0x000E0CF8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE` at `0x000E0DBC`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` (`0x000E0CF8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition19getFlexibleSpotSizeENS0_7ZOOMINGENS0_12AF_AREA_TYPEE` at `0x000E0DE0`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` (`0x000E0CF8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getImagerAspectRatioEv` at `0x000E0E00`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` (`0x000E0CF8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE` at `0x000E0E20`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` (`0x000E0CF8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition19getFlexibleSpotSizeENS0_7ZOOMINGENS0_12AF_AREA_TYPEE` at `0x000E0E44`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` (`0x000E0CF8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_` at `0x000E0E9E`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` (`0x000E0CF8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_` at `0x000E0FA0`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` (`0x000E0CF8`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9push_backERKS2_` at `0x000E1074`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` (`0x000E0CF8`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9push_backERKS2_` at `0x000E1186`
- `_ZN12SCALARDAEMON17FocusAreaPosition12getYUVLayoutENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOE` (`0x000E0478`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getImagerAspectRatioEv` at `0x000E04A4`
- `_ZN12SCALARDAEMON17FocusAreaPosition12getYUVLayoutENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOE` (`0x000E0478`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE` at `0x000E04B2`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusC2Ev` (`0x000FEAF0`) → `PLT:_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC1EPS0_` at `0x000FEB10`
- `_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfoC1Ev` (`0x0010D0B0`) → `PLT:_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo13SyncProcessorC1EPS0_` at `0x0010D0D0`
- `_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo13SyncProcessorD0Ev` (`0x0010CE84`) → `PLT:_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo13SyncProcessorD1Ev` at `0x0010CE8A`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` (`0x000FEB34`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera18focusStartForStillEv` at `0x000FEC16`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` (`0x000FEB34`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera18focusStartForMovieEv` at `0x000FEC3A`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` (`0x000FEB34`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForStillEii` at `0x000FEC76`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` (`0x000FEB34`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForMovieEii` at `0x000FEC9E`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` (`0x000FEB34`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForStillEii` at `0x000FECDA`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` (`0x000FEB34`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForMovieEii` at `0x000FECFE`
- `_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionC2Ev` (`0x00114AA0`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorC1EPS0_` at `0x00114AC0`
- `_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionC2Ev` (`0x00114AA0`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition14AsyncProcessorC1EPS0_` at `0x00114AD0`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorD0Ev` (`0x000FEE14`) → `PLT:_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorD1Ev` at `0x000FEE1A`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x000EF288`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition24getCurrentAspectRatioActEv` at `0x000EF4FC`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x000EF288`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1Ev` at `0x000EF582`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x000EF288`) → `PLT:_ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1Ev` at `0x000EF5B4`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x000EF288`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5beginEv` at `0x000EF5BA`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x000EF288`) → `PLT:_ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEppEv` at `0x000EF634`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x000EF288`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv` at `0x000EF63C`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x000EF288`) → `PLT:_ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_` at `0x000EF64A`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD0Ev` (`0x000FE8F8`) → `PLT:_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD1Ev` at `0x000FE8FE`
- `_ZN12SCALARDAEMON17FocusAreaPosition23getMovieSteadyShotStateENS0_8REC_MODEE` (`0x000E0880`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition16getModelCategoryEv` at `0x000E088C`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5beginEv` (`0x000EE68C`) → `PLT:_ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1EPSt15_List_node_base` at `0x000EE698`
- `_ZN12SCALARDAEMON44CommandProcessorCameraGetPreviewDisplayColor14AsyncProcessor7executeEv` (`0x0010E5A0`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition23convertToOsdCoordinatesERKSt4pairIiiE` at `0x0010E602`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9_M_insertESt14_List_iteratorIS2_ERKS2_` (`0x000E0CC8`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE14_M_create_nodeERKS2_` at `0x000E0CD0`
- `_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x000F0830`) → `PLT:_ZN12SCALARDAEMON35CommandProcessorCameraGetParameters32getSDComParamValueIdOfAfAreaModeERii` at `0x000F0876`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD0Ev` (`0x000FE944`) → `PLT:_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD1Ev` at `0x000FE94A`
- `_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotModeESt4pairIiiEb` (`0x000E4DD4`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition26convertToScalarCoordinatesERKSt4pairIiiE` at `0x000E4E3E`
- `_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfoC2Ev` (`0x0010D0B0`) → `PLT:_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo13SyncProcessorC1EPS0_` at `0x0010D0D0`
- `_ZN12SCALARDAEMON31CommandProcessorFactoryCameraEx15createProcessorEN15ScalarDaemonMsg10MESSAGE_IDE` (`0x00118E54`) → `PLT:_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfoC1Ev` at `0x0011903C`
- `_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE4sizeEv` (`0x0010D232`) → `PLT:_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5beginEv` at `0x0010D238`
- `_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE4sizeEv` (`0x0010D232`) → `PLT:_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv` at `0x0010D240`
- `_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE4sizeEv` (`0x0010D232`) → `PLT:_ZSt8distanceISt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEENSt15iterator_traitsIT_E15difference_typeES6_S6_` at `0x0010D248`
- `_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv` (`0x0010D116`) → `PLT:_ZNSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1EPKSt15_List_node_base` at `0x0010D120`
- `_ZN12SCALARDAEMON17FocusAreaPosition21flipHorizonalPositionERSt4pairIiiE` (`0x000E095C`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_` at `0x000E097E`
- `_ZN12SCALARDAEMON32CommandProcessorImgFilterExecute14AsyncProcessor7executeEv` (`0x00125A94`) → `PLT:_ZN12SCALARDAEMON32CommandProcessorImgFilterExecute16executeSoftFocusEv` at `0x00125B52`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE8_M_clearEv` (`0x000E0B7E`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE11_M_put_nodeEPSt10_List_nodeIS2_E` at `0x000E0B8C`
- `_ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (`0x000F0E60`) → `PLT:_ZN12SCALARDAEMON35CommandProcessorCameraGetParameters35getSDComParamValueIdOfAutoFocusModeERii` at `0x000F0F7C`
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE` (`0x000E11E8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` at `0x000E1236`
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE` (`0x000E11E8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEEbiRSt4listINS0_12AF_AREA_RECTESaIS9_EE` at `0x000E1274`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED1Ev` (`0x000EEAC2`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED2Ev` at `0x000EEAC8`
- `_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionD0Ev` (`0x0011496C`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionD1Ev` at `0x00114972`

**nflasha15_unpacked_unpacked/lib/wrapperSettingUtil.so**
- `_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` (`0x0000385C`) → `PLT:_ZN18WrapperSettingUtil19_getAutoFocusSystemEP15ViewBaseProductPa` at `0x00003864`

### A7 II

**nflasha15_unpacked_unpacked/lib/CautionConfig.so**
- `_ZN27CmnViewSettingNodeFocusModeD0Ev` (`0x0019FF00`) → `PLT:_ZN27CmnViewSettingNodeFocusModeD1Ev` at `0x0019FF06`
- `_ZN34CmnViewSettingNodePhaseAF_FocusSetC2EPP18CmnViewSettingNodeiPK24CmnViewSettingProperties` (`0x001A3838`) → `PLT:_ZN34CmnViewSettingNodePhaseAF_FocusSet11_getSubNodeEv` at `0x001A3850`
- `_ZN37CmnViewSettingNodeContrastAF_FocusSetD0Ev` (`0x0019FC28`) → `PLT:_ZN37CmnViewSettingNodeContrastAF_FocusSetD1Ev` at `0x0019FC2E`
- `_ZN40CmnViewSettingNodeAfAreaContrastdetectAFD0Ev` (`0x0019FFE0`) → `PLT:_ZN40CmnViewSettingNodeAfAreaContrastdetectAFD1Ev` at `0x0019FFE6`
- `_ZN40CmnViewSettingNodeAfAreaContrastdetectAFC2EPP18CmnViewSettingNodeiPK24CmnViewSettingProperties` (`0x001A2E60`) → `PLT:_ZN40CmnViewSettingNodeAfAreaContrastdetectAF11_getSubNodeEv` at `0x001A2E78`
- `_ZN34CmnViewSettingNodePhaseAF_FocusSet5cloneEv` (`0x001A3780`) → `PLT:_ZN34CmnViewSettingNodePhaseAF_FocusSetC1ERKS_` at `0x001A3790`
- `_ZN34CmnViewSettingNodePhaseDetectionAFD0Ev` (`0x001A0750`) → `PLT:_ZN34CmnViewSettingNodePhaseDetectionAFD1Ev` at `0x001A0756`
- `_ZN33CmnViewSettingNodeFocusHoldButtonC2EPP18CmnViewSettingNodeiPK24CmnViewSettingProperties` (`0x001A7828`) → `PLT:_ZN33CmnViewSettingNodeFocusHoldButton11_getSubNodeEv` at `0x001A7840`
- `_ZN34CmnViewSettingNodePhaseAF_FocusSetC1EPP18CmnViewSettingNodeiPK24CmnViewSettingProperties` (`0x001A3838`) → `PLT:_ZN34CmnViewSettingNodePhaseAF_FocusSet11_getSubNodeEv` at `0x001A3850`
- `_ZN40CmnViewSettingNodeAfAreaContrastdetectAFC1EPP18CmnViewSettingNodeiPK24CmnViewSettingProperties` (`0x001A2E60`) → `PLT:_ZN40CmnViewSettingNodeAfAreaContrastdetectAF11_getSubNodeEv` at `0x001A2E78`
- `_ZN33CmnViewSettingNodeFocusHoldButtonC1EPP18CmnViewSettingNodeiPK24CmnViewSettingProperties` (`0x001A7828`) → `PLT:_ZN33CmnViewSettingNodeFocusHoldButton11_getSubNodeEv` at `0x001A7840`

**nflasha15_unpacked_unpacked/lib/cmn_view_processDataMgr.so**
- `_ZN48CmnViewProcessDataElementCustomAfDriveSpeedMovie8getValueERi` (`0x0007BAEC`) → `PLT:_ZN48CmnViewProcessDataElementCustomAfDriveSpeedMovie23getValueFromModelCustomEPi` at `0x0007BAF8`
- `_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet8setValueEi` (`0x0009889C`) → `PLT:_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet21setFocusAreaPhaseGPMAEi` at `0x000988B0`
- `_ZN50CmnViewProcessDataElementCustomLocalAreaLimitation28executeLocalAreaNumberCenterEv` (`0x00093194`) → `PLT:_ZN16CframeDisplayMgr12getFocusAreaEv` at `0x000931A8`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8setValueEi` (`0x00098FA0`) → `PLT:_ZN21CmnViewFeatureManager32isGPMAPhaseDetectSensorAvailableEv` at `0x00098FCA`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8setValueEi` (`0x00098FA0`) → `PLT:_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11backupWriteEii` at `0x000991BA`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8setValueEi` (`0x00098FA0`) → `PLT:_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11backupWriteEii` at `0x000992AE`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8setValueEi` (`0x00098FA0`) → `PLT:_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11backupWriteEii` at `0x00099312`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea11getLockOnAfEv` (`0x00099448`) → `PLT:_ZN21CmnViewFeatureManager32isGPMAPhaseDetectSensorAvailableEv` at `0x00099454`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea11isGrayedOutEv` (`0x00080566`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFArea21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x0008056E`
- `_ZN43CmnViewProcessDataElementCustomAFDriveSpeedD0Ev` (`0x0007A0A4`) → `PLT:_ZN43CmnViewProcessDataElementCustomAFDriveSpeedD1Ev` at `0x0007A0AA`
- `_ZN40CmnViewProcessDataElementCustomFocusModeD0Ev` (`0x00075C48`) → `PLT:_ZN40CmnViewProcessDataElementCustomFocusModeD1Ev` at `0x00075C4E`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea8getValueERi` (`0x0008057C`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFArea21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x00080592`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea8getValueERi` (`0x0008057C`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x000805A6`
- `_ZN40CmnViewProcessDataElementCustomFocusArea11isGrayedOutEv` (`0x0008D27E`) → `PLT:_ZN40CmnViewProcessDataElementCustomFocusArea21isGrayedOutWithReasonERNS_30CUSTOMELEMENT_FOCUSAREA_REASONE` at `0x0008D286`
- `_ZN48CmnViewProcessDataElementCustomAfDriveSpeedMovieD0Ev` (`0x0007899C`) → `PLT:_ZN48CmnViewProcessDataElementCustomAfDriveSpeedMovieD1Ev` at `0x000789A2`
- `_ZN48CmnViewProcessDataElementCustomAfDriveSpeedMovie8setValueEi` (`0x0007BBC8`) → `PLT:_ZN48CmnViewProcessDataElementCustomAfDriveSpeedMovie22setValueToBackupCustomEi` at `0x0007BBEA`
- `_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet21getFocusAreaPhaseGPMAEv` (`0x00098978`) → `PLT:_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet17getLockOnAFOptionEv` at `0x000989E0`
- `_ZN44CmnViewProcessDataElementCustomExposureModes8getValueERi` (`0x0008A40E`) → `PLT:_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x0008A596`
- `_ZN40CmnViewProcessDataElementCustomFocusArea8setValueEi` (`0x0008D028`) → `PLT:_ZN12CmnViewFocusC1EP15ViewBaseProduct` at `0x0008D0B8`
- `_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSetD0Ev` (`0x000784E0`) → `PLT:_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSetD1Ev` at `0x000784E6`
- `_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSet11getInstanceEv` (`0x000784F4`) → `PLT:_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSetC1Ev` at `0x00078516`
- `_ZN48CmnViewProcessDataElementCustomMovieExposureMode8getValueERi` (`0x0009505C`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x000950AC`
- `_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSetD0Ev` (`0x00078470`) → `PLT:_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSetD1Ev` at `0x00078476`
- `_ZN46CmnViewProcessDataElementCustomFocusHoldButtonD0Ev` (`0x000773C4`) → `PLT:_ZN46CmnViewProcessDataElementCustomFocusHoldButtonD1Ev` at `0x000773CA`
- `_ZN39CmnViewProcessDataElementCustomFocusSet10getCautionERi` (`0x0008E140`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x0008E15E`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea8execProcEv` (`0x00080770`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFArea21isGpma2ANDPhaseDiffAFEv` at `0x00080774`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier11isGrayedOutEv` (`0x0008D914`) → `PLT:_ZN45CmnViewProcessDataElementCustomFocusMagnifier21isGrayedOutWithReasonERNS_29CUSTOMELEMENT_FOCUSMAG_REASONE` at `0x0008D91C`
- `_ZN48CmnViewProcessDataElementCustomMovieExposureMode16isValueGrayedOutEi` (`0x00094E64`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x00094E7C`
- `_ZN49CmnViewProcessDataElementCustomAfTrackingDuration8getValueERi` (`0x0007C9B0`) → `PLT:_ZN49CmnViewProcessDataElementCustomAfTrackingDuration23getValueFromModelCustomEPi` at `0x0007C9BC`
- `_ZN49CmnViewProcessDataElementCustomAfTrackingDuration8getValueERi` (`0x0007C9B0`) → `PLT:_ZN49CmnViewProcessDataElementCustomAfTrackingDuration24getValueFromBackupCustomEPi` at `0x0007C9C6`
- `_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet21setFocusAreaPhaseGPMAEi` (`0x00098740`) → `PLT:_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet11backupWriteEii` at `0x00098818`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea9isDisableEv` (`0x00098D54`) → `PLT:_ZN21CmnViewFeatureManager28isPhaseDetectSensorAvailableEv` at `0x00098D58`
- `_ZN39CmnViewProcessDataElementCustomFocusSet11isGrayedOutEv` (`0x0008E20E`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x0008E216`
- `_ZN40CmnViewProcessDataElementCustomFocusAreaD0Ev` (`0x00076FFC`) → `PLT:_ZN40CmnViewProcessDataElementCustomFocusAreaD1Ev` at `0x00077002`
- `_ZN40CmnViewProcessDataElementCustomFocusMode8getValueERi` (`0x0008DEC4`) → `PLT:_ZN40CmnViewProcessDataElementCustomFocusMode23isDriveModeSelfPortraitEv` at `0x0008DECE`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaD0Ev` (`0x00077664`) → `PLT:_ZN48CmnViewProcessDataElementCustomPhaseDetectAFAreaD1Ev` at `0x0007766A`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea21execProcWithConditionEi` (`0x00080798`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFArea21isGpma2ANDPhaseDiffAFEv` at `0x000807A6`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea11getInstanceEv` (`0x00077608`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFAreaC1Ev` at `0x0007762A`
- `_ZN52CmnViewProcessDataElementCustomMovieRecordingSetting24updateCenterFlexibleSpotEv` (`0x0009615C`) → `PLT:_ZN12CmnViewFocusC1EP15ViewBaseProduct` at `0x00096178`
- `_ZN49CmnViewProcessDataElementCustomAfTrackingDuration8setValueEi` (`0x0007CACA`) → `PLT:_ZN49CmnViewProcessDataElementCustomAfTrackingDuration22setValueToBackupCustomEi` at `0x0007CAEC`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifierD0Ev` (`0x0007861C`) → `PLT:_ZN45CmnViewProcessDataElementCustomFocusMagnifierD1Ev` at `0x00078622`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea8setValueEi` (`0x0008089C`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFArea11backupWriteEii` at `0x00080AE2`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea8setValueEi` (`0x0008089C`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFArea11backupWriteEii` at `0x00080B0A`
- `_ZN45CmnViewProcessDataElementCustomContrastAFArea8setValueEi` (`0x0008089C`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFArea11backupWriteEii` at `0x00080BB0`
- `_ZN46CmnViewProcessDataElementCustomFocusHoldButton8getValueERi` (`0x0008D544`) → `PLT:_ZN46CmnViewProcessDataElementCustomFocusHoldButton22setValueToBackupCustomEi` at `0x0008D674`
- `_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet8getValueERi` (`0x00098A0C`) → `PLT:_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet21getFocusAreaPhaseGPMAEv` at `0x00098A26`
- `_ZN40CmnViewProcessDataElementCustomFocusMode11getInstanceEv` (`0x00075C5C`) → `PLT:_ZN40CmnViewProcessDataElementCustomFocusModeC1Ev` at `0x00075C7E`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8getValueERi` (`0x00098D64`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x00098D7E`
- `_ZN48CmnViewProcessDataElementCustomPhaseDetectAFArea8getValueERi` (`0x00098D64`) → `PLT:_ZN21CmnViewFeatureManager32isGPMAPhaseDetectSensorAvailableEv` at `0x00098D84`
- `_ZN39CmnViewProcessDataElementCustomFocusSetD0Ev` (`0x000786FC`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSetD1Ev` at `0x00078702`
- `_ZN40CmnViewProcessDataElementCustomFocusArea8getValueERi` (`0x0008D140`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x0008D158`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier8execProcEv` (`0x0008D7D4`) → `PLT:_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x0008D806`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier8execProcEv` (`0x0008D7D4`) → `PLT:_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x0008D814`
- `_ZN46CmnViewProcessDataElementCustomFocusHoldButton8setValueEi` (`0x0008D508`) → `PLT:_ZN46CmnViewProcessDataElementCustomFocusHoldButton22setValueToBackupCustomEi` at `0x0008D50E`
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaD0Ev` (`0x000785AC`) → `PLT:_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaD1Ev` at `0x000785B2`
- `_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSet11isGrayedOutEv` (`0x00081316`) → `PLT:_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x0008131E`
- `_ZN50CmnViewProcessDataElementCustomContrastAF_FocusSet8getValueERi` (`0x00081090`) → `PLT:_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` at `0x000810C4`
- `_ZN39CmnViewProcessDataElementCustomFocusSet18ActionSetExpansionEv` (`0x0008E294`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSet16isMFAssistEnableEv` at `0x0008E2E4`
- `_ZN39CmnViewProcessDataElementCustomFocusSet18ActionSetExpansionEv` (`0x0008E294`) → `PLT:_ZN39CmnViewProcessDataElementCustomFocusSet16isMFAssistEnableEv` at `0x0008E310`
- `_ZN46CmnViewProcessDataElementCustomFocusHoldButton11getInstanceEv` (`0x000773D8`) → `PLT:_ZN46CmnViewProcessDataElementCustomFocusHoldButtonC1Ev` at `0x000773FA`
- `_ZN44CmnViewProcessDataElementCustomExposureModes16isValueGrayedOutEi` (`0x0008A2F0`) → `PLT:_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x0008A3D8`
- `_ZN46CmnViewProcessDataElementCustomFocusHoldButton22setValueToBackupCustomEi` (`0x0008D4D4`) → `PLT:_ZN46CmnViewProcessDataElementCustomFocusHoldButton27convertValueIdToBackupValueEiRi` at `0x0008D4E6`
- `_ZN46CmnViewProcessDataElementCustomMovieFileFormat24updateCenterFlexibleSpotEv` (`0x00095760`) → `PLT:_ZN12CmnViewFocusC1EP15ViewBaseProduct` at `0x0009577C`
- `_ZN45CmnViewProcessDataElementCustomContrastAFAreaD0Ev` (`0x000775F4`) → `PLT:_ZN45CmnViewProcessDataElementCustomContrastAFAreaD1Ev` at `0x000775FA`
- `_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet11getInstanceEv` (`0x00078484`) → `PLT:_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSetC1Ev` at `0x000784A6`
- `_ZN52CmnViewProcessDataElementCustomCommonShootingSetting8getValueERi` (`0x0008002C`) → `PLT:_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x00080058`
- `_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet11isGrayedOutEv` (`0x000986D6`) → `PLT:_ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet21isGrayedOutWithReasonERNS_38CUSTOMELEMENT_CONTRASTFOCUSAREA_REASONE` at `0x000986DE`
- `_ZN47CmnViewProcessDataElementCustomImageAspectRatio13setValueExtraEi` (`0x0008FFC4`) → `PLT:_ZN12CmnViewFocusC1EP15ViewBaseProduct` at `0x00090002`
- `_ZN47CmnViewProcessDataElementCustomImageAspectRatio13setValueExtraEi` (`0x0008FFC4`) → `PLT:_ZN12CmnViewFocus27resetFlexPointsAspectSwitchEi` at `0x00090026`
- `_ZN45CmnViewProcessDataElementCustomFocusMagnifier21isGrayedOutWithReasonERNS_29CUSTOMELEMENT_FOCUSMAG_REASONE` (`0x0008D890`) → `PLT:_ZN18WrapperSettingUtil15isPhaseDetectAFEv` at `0x0008D8C6`
- `_ZN46CmnViewProcessDataElementCustomPhaseDetectArea11getInstanceEv` (`0x000785C0`) → `PLT:_ZN46CmnViewProcessDataElementCustomPhaseDetectAreaC1Ev` at `0x000785E2`
- `_ZN47CmnViewProcessDataElementCustomImageAspectRatio8setValueEi` (`0x000902A8`) → `PLT:_ZN12CmnViewFocusC1EP15ViewBaseProduct` at `0x0009035C`
- `_ZN47CmnViewProcessDataElementCustomImageAspectRatio8setValueEi` (`0x000902A8`) → `PLT:_ZN12CmnViewFocus20getCenterPointAspectEPiS0_i` at `0x0009036E`
- `_ZN49CmnViewProcessDataElementCustomAfTrackingDuration11getInstanceEv` (`0x00078A20`) → `PLT:_ZN49CmnViewProcessDataElementCustomAfTrackingDurationC1Ev` at `0x00078A42`

**nflasha15_unpacked_unpacked/lib/libBizFw.so**
- `_ZN17OBJAVBBCBASECLASS5VdfCh21setFocusLockFrameInfoERKN3VDF38VDF_PRM_SRVC_SET_FOCUS_LOCK_FRAME_INFOE` (`0x000395D0`) → `PLT:_ZN3VDF38VDF_PRM_SRVC_SET_FOCUS_LOCK_FRAME_INFOC1Ev` at `0x000395DE`

**nflasha15_unpacked_unpacked/lib/libHapiLib.so**
- `_ZN7HapiLib3Cam15CamApiSoftFocus11getInstanceEv` (`0x0000F554`) → `PLT:_ZN7HapiLib3Cam15CamApiSoftFocusC1Ev` at `0x0000F570`

**nflasha15_unpacked_unpacked/lib/libInfraScalarMpr.so**
- `_ZN18InfraScalarMprCore22CallMprSetContentPointEPNS_10CallerInfoEPN17DefInfraScalarMpr14EntryConditionEPNS2_7EntryIdEi` (`0x0001E070`) → `PLT:_ZN5MprIf20SetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm` at `0x0001E12C`
- `_ZN18InfraScalarMprCore13CallMprCnvUriEPN3MWF6ObjMsgEjPcPN18InfraScalarMprUtil14UriParseResultEPNS_17ContentInfoOnPoolEPPNS_10CallerInfoE` (`0x0001D898`) → `PLT:_ZN5MprIf20GetContentFocusPointEmN3MPR14EntryConditionENS0_7EntryIdEm` at `0x0001DE4E`

**nflasha15_unpacked_unpacked/lib/libInputServant.so**
- `ISV_sync_cb` (`0x0000282C`) → `PLT:ISH_convert_focus2isv` at `0x000028AE`
- `ISV_sync_cb` (`0x0000282C`) → `PLT:focus_cb` at `0x000029C6`

**nflasha15_unpacked_unpacked/lib/libScalarDaemon.so**
- `_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5beginEv` (`0x0012D768`) → `PLT:_ZNSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1EPKSt15_List_node_base` at `0x0012D774`
- `_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv` (`0x0012D782`) → `PLT:_ZNSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1EPKSt15_List_node_base` at `0x0012D78C`
- `_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfoC2Ev` (`0x00156B48`) → `PLT:_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo13SyncProcessorC1EPS0_` at `0x00156B68`
- `_ZN12SCALARDAEMON26CommandProcessorOpenCamera14AsyncProcessor23execPostSetInitForMovieEv` (`0x00154348`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition29convertYUVToScalarCoordinatesERKSt4pairIiiE` at `0x0015440E`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE22_M_initialize_dispatchISt20_List_const_iteratorIS2_EEEvT_S8_St12__false_type` (`0x0012DA42`) → `PLT:_ZNKSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEdeEv` at `0x0012DA52`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE22_M_initialize_dispatchISt20_List_const_iteratorIS2_EEEvT_S8_St12__false_type` (`0x0012DA42`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9push_backERKS2_` at `0x0012DA5A`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE22_M_initialize_dispatchISt20_List_const_iteratorIS2_EEEvT_S8_St12__false_type` (`0x0012DA42`) → `PLT:_ZNKSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_` at `0x0012DA68`
- `_ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (`0x00140E48`) → `PLT:_ZN12SCALARDAEMON35CommandProcessorCameraGetParameters31getSDComParamValueIdOfFocusModeERiii` at `0x00140F68`
- `_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_` (`0x0012D318`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition24getCurrentAspectRatioActEv` at `0x0012D37A`
- `_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemERSt4pairIiiES3_` (`0x0012D318`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_` at `0x0012D38E`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusC2Ev` (`0x0014D0B0`) → `PLT:_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC1EPS0_` at `0x0014D0D0`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5eraseESt14_List_iteratorIS2_E` (`0x0012D898`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE8_M_eraseESt14_List_iteratorIS2_E` at `0x0012D8AE`
- `_ZN12SCALARDAEMON46CommandProcessorCameraStopPreviewMagnification14AsyncProcessor7executeEv` (`0x0015EBF2`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera22setFocusCheckExpansionEi` at `0x0015EC14`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9pop_frontEv` (`0x0012D884`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE8_M_eraseESt14_List_iteratorIS2_E` at `0x0012D892`
- `_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorD0Ev` (`0x0015C314`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPosition13SyncProcessorD1Ev` at `0x0015C31A`
- `_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfoD0Ev` (`0x00156A28`) → `PLT:_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfoD1Ev` at `0x00156A2E`
- `_ZN12SCALARDAEMON44CommandProcessorCameraStartOneShotFocusDrive13SyncProcessor7executeEv` (`0x0015D244`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera20exeOneShotFocusDriveEii` at `0x0015D28A`
- `_ZN12SCALARDAEMON30CommandProcessorGetVideoLayout14AsyncProcessor7executeEv` (`0x001703BE`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition19getCurrentYUVLayoutEv` at `0x0017058A`
- `_ZN12SCALARDAEMON17FocusAreaPosition12getYUVLayoutENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOE` (`0x0012D104`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getImagerAspectRatioEv` at `0x0012D130`
- `_ZN12SCALARDAEMON17FocusAreaPosition12getYUVLayoutENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOE` (`0x0012D104`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE` at `0x0012D13E`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE6insertISt20_List_const_iteratorIS2_EEEvSt14_List_iteratorIS2_ET_SA_` (`0x0012E13A`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1ISt20_List_const_iteratorIS2_EEET_S8_RKS3_` at `0x0012E14E`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE6insertISt20_List_const_iteratorIS2_EEEvSt14_List_iteratorIS2_ET_SA_` (`0x0012E13A`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE6spliceESt14_List_iteratorIS2_ERS4_` at `0x0012E158`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE6insertISt20_List_const_iteratorIS2_EEEvSt14_List_iteratorIS2_ET_SA_` (`0x0012E13A`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED1Ev` at `0x0012E15E`
- `_ZN12SCALARDAEMON44CommandProcessorCameraStartOneShotFocusDriveC1Ev` (`0x0015D2D0`) → `PLT:_ZN12SCALARDAEMON44CommandProcessorCameraStartOneShotFocusDrive13SyncProcessorC1EPS0_` at `0x0015D2F6`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD0Ev` (`0x0014CF04`) → `PLT:_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusD1Ev` at `0x0014CF0A`
- `_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x001408AC`) → `PLT:_ZN12SCALARDAEMON35CommandProcessorCameraGetParameters32getSDComParamValueIdOfAfAreaModeERii` at `0x001408E0`
- `_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x001408AC`) → `PLT:_ZN12SCALARDAEMON35CommandProcessorCameraGetParameters35getSDComParamValueIdOfAfAreaModeAltERii` at `0x001408F0`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1ISt20_List_const_iteratorIS2_EEET_S8_RKS3_` (`0x0012E112`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2ERKS3_` at `0x0012E11E`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1ISt20_List_const_iteratorIS2_EEET_S8_RKS3_` (`0x0012E112`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE22_M_initialize_dispatchISt20_List_const_iteratorIS2_EEEvT_S8_St12__false_type` at `0x0012E128`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5clearEv` (`0x0012D856`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE8_M_clearEv` at `0x0012D85C`
- `_ZN12SCALARDAEMON17FocusAreaPosition23convertToOsdCoordinatesERKSt4pairIiiE` (`0x0012D5AC`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition25getScalarCoordinateSystemERSt4pairIiiES3_` at `0x0012D5D2`
- `_ZN12SCALARDAEMON38CommandProcessorCameraSetFocusHoldMode13SyncProcessorD0Ev` (`0x0015ADCC`) → `PLT:_ZN12SCALARDAEMON38CommandProcessorCameraSetFocusHoldMode13SyncProcessorD1Ev` at `0x0015ADD2`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE8_M_clearEv` (`0x0012D820`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE11_M_put_nodeEPSt10_List_nodeIS2_E` at `0x0012D82E`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9_M_insertESt14_List_iteratorIS2_ERKS2_` (`0x0012DA14`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE14_M_create_nodeERKS2_` at `0x0012DA1C`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE6spliceESt14_List_iteratorIS2_ERS4_` (`0x0012D90C`) → `PLT:_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5emptyEv` at `0x0012D91A`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE6spliceESt14_List_iteratorIS2_ERS4_` (`0x0012D90C`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE11_M_transferESt14_List_iteratorIS2_ES6_S6_` at `0x0012D936`
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusC1Ev` (`0x0015DEB0`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorC1EPS0_` at `0x0015DED8`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD0Ev` (`0x0014CEB8`) → `PLT:_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorD1Ev` at `0x0014CEBE`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1Ev` (`0x0012D6E4`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE10_List_implC1Ev` at `0x0012D6EA`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE14_M_create_nodeERKS2_` (`0x0012D9F0`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE11_M_get_nodeEv` at `0x0012D9F8`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition23getMovieSteadyShotStateENS0_8REC_MODEE` at `0x0012DAE0`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE` at `0x0012DB24`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition19getFlexibleSpotSizeENS0_7ZOOMINGENS0_12AF_AREA_TYPEE` at `0x0012DB48`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getImagerAspectRatioEv` at `0x0012DB6E`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE` at `0x0012DB98`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition19getFlexibleSpotSizeENS0_7ZOOMINGENS0_12AF_AREA_TYPEE` at `0x0012DBBC`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getImagerAspectRatioEv` at `0x0012DBDA`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE` at `0x0012DBFA`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition19getFlexibleSpotSizeENS0_7ZOOMINGENS0_12AF_AREA_TYPEE` at `0x0012DC1E`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_` at `0x0012DD6C`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition25getScalarCoordinateSystemERSt4pairIiiES3_` at `0x0012DD88`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9push_backERKS2_` at `0x0012DE2C`
- `_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` (`0x0012DA78`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9push_backERKS2_` at `0x0012DF16`
- `_ZN12SCALARDAEMON44CommandProcessorCameraStartOneShotFocusDriveC2Ev` (`0x0015D2D0`) → `PLT:_ZN12SCALARDAEMON44CommandProcessorCameraStartOneShotFocusDrive13SyncProcessorC1EPS0_` at `0x0015D2F6`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5frontEv` (`0x0012D728`) → `PLT:_ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEdeEv` at `0x0012D73C`
- `_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusD0Ev` (`0x0015F178`) → `PLT:_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusD1Ev` at `0x0015F17E`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusD0Ev` (`0x0014D164`) → `PLT:_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusD1Ev` at `0x0014D16A`
- `_ZN12SCALARDAEMON24CameraSettingInheritance27preserveCameraSettingAfModeEPNS_27CameraSettingParameterEntryEPNS_20SystemParameterEntryEi` (`0x0012A454`) → `PLT:_ZN12SCALARDAEMON24CameraSettingInheritance13getBkupAfModeEiPi` at `0x0012A464`
- `_ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (`0x00140D18`) → `PLT:_ZN12SCALARDAEMON35CommandProcessorCameraGetParameters35getSDComParamValueIdOfAutoFocusModeERii` at `0x00140E2A`
- `_ZN12SCALARDAEMON35CameraEventTouchFlexSpotInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x00141024`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` at `0x001411BC`
- `_ZN12SCALARDAEMON35CameraEventTouchFlexSpotInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x00141024`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition8flipSpotERKSt4pairIiiE` at `0x001411C8`
- `_ZN12SCALARDAEMON35CameraEventTouchFlexSpotInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x00141024`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition29convertScalarToYUVCoordinatesERKSt4pairIiiE` at `0x00141204`
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusC2Ev` (`0x0015DEB0`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorC1EPS0_` at `0x0015DED8`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2Ev` (`0x0012D6E4`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE10_List_implC1Ev` at `0x0012D6EA`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters13SyncProcessor19extractSDComMessageEP8SDComMsg` (`0x00150F5C`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` at `0x001515FA`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessor7executeEv` (`0x0014D182`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera17focusStopForStillEv` at `0x0014D1F4`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessor7executeEv` (`0x0014D182`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForStillEii` at `0x0014D224`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessor7executeEv` (`0x0014D182`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForMovieEii` at `0x0014D232`
- `_ZN12SCALARDAEMON17FocusAreaPosition29convertScalarToYUVCoordinatesERKSt4pairIiiE` (`0x0012D4E8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition25getScalarCoordinateSystemERSt4pairIiiES3_` at `0x0012D50E`
- `_ZN12SCALARDAEMON17FocusAreaPosition29convertScalarToYUVCoordinatesERKSt4pairIiiE` (`0x0012D4E8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getYUVCoordinateSystemERSt4pairIiiES3_` at `0x0012D522`
- `_ZSt10__distanceISt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEENSt15iterator_traitsIT_E15difference_typeES6_S6_St18input_iterator_tag` (`0x0012D79A`) → `PLT:_ZNKSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_` at `0x0012D7B4`
- `_ZN12SCALARDAEMON31CommandProcessorFactoryCameraEx15createProcessorEN15ScalarDaemonMsg10MESSAGE_IDE` (`0x0015F490`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionC1Ev` at `0x0015F5B6`
- `_ZN12SCALARDAEMON31CommandProcessorFactoryCameraEx15createProcessorEN15ScalarDaemonMsg10MESSAGE_IDE` (`0x0015F490`) → `PLT:_ZN12SCALARDAEMON44CommandProcessorCameraStartOneShotFocusDriveC1Ev` at `0x0015F7AE`
- `_ZN12SCALARDAEMON31CommandProcessorFactoryCameraEx15createProcessorEN15ScalarDaemonMsg10MESSAGE_IDE` (`0x0015F490`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocusC1Ev` at `0x0015F7EA`
- `_ZN12SCALARDAEMON31CommandProcessorFactoryCameraEx15createProcessorEN15ScalarDaemonMsg10MESSAGE_IDE` (`0x0015F490`) → `PLT:_ZN12SCALARDAEMON39CommandProcessorCameraStopTrackingFocusC1Ev` at `0x0015F7F8`
- `_ZN12SCALARDAEMON31CommandProcessorFactoryCameraEx15createProcessorEN15ScalarDaemonMsg10MESSAGE_IDE` (`0x0015F490`) → `PLT:_ZN12SCALARDAEMON38CommandProcessorCameraSetFocusHoldModeC1Ev` at `0x0015F806`
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS4_EE` (`0x0012E0C8`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEERSt4listINS0_12AF_AREA_RECTESaIS8_EE` at `0x0012E0E0`
- `_ZN12SCALARDAEMON17FocusAreaPosition29convertYUVToScalarCoordinatesERKSt4pairIiiE` (`0x0012D54A`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getYUVCoordinateSystemERSt4pairIiiES3_` at `0x0012D570`
- `_ZN12SCALARDAEMON17FocusAreaPosition29convertYUVToScalarCoordinatesERKSt4pairIiiE` (`0x0012D54A`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition25getScalarCoordinateSystemERSt4pairIiiES3_` at `0x0012D584`
- `_ZN12SCALARDAEMON17FocusAreaPosition19getCurrentYUVLayoutEv` (`0x0012D264`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition24getCurrentAspectRatioActEv` at `0x0012D2E6`
- `_ZN12SCALARDAEMON21GridLineEventCallbackENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (`0x0014428C`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition19getCurrentYUVLayoutEv` at `0x00144576`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2ISt20_List_const_iteratorIS2_EEET_S8_RKS3_` (`0x0012E112`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2ERKS3_` at `0x0012E11E`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2ISt20_List_const_iteratorIS2_EEET_S8_RKS3_` (`0x0012E112`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE22_M_initialize_dispatchISt20_List_const_iteratorIS2_EEEvT_S8_St12__false_type` at `0x0012E128`
- `_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE4sizeEv` (`0x0012D7D0`) → `PLT:_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv` at `0x0012D7DE`
- `_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE4sizeEv` (`0x0012D7D0`) → `PLT:_ZSt8distanceISt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEENSt15iterator_traitsIT_E15difference_typeES6_S6_` at `0x0012D7E6`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5eraseESt14_List_iteratorIS2_ES6_` (`0x0012D8BC`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5eraseESt14_List_iteratorIS2_E` at `0x0012D8CE`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5eraseESt14_List_iteratorIS2_ES6_` (`0x0012D8BC`) → `PLT:_ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_` at `0x0012D8D8`
- `_ZN12SCALARDAEMON47CommandProcessorCameraStartPreviewMagnification14AsyncProcessor7executeEv` (`0x0015D4A4`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition25getScalarCoordinateSystemERSt4pairIiiES3_` at `0x0015D574`
- `_ZN12SCALARDAEMON47CommandProcessorCameraStartPreviewMagnification14AsyncProcessor7executeEv` (`0x0015D4A4`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_` at `0x0015D5B0`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x0013F474`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition24getCurrentAspectRatioActEv` at `0x0013F6D8`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x0013F474`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20updateAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEE` at `0x0013F788`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x0013F474`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1Ev` at `0x0013F792`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x0013F474`) → `PLT:_ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1Ev` at `0x0013F7AC`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x0013F474`) → `PLT:_ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEdeEv` at `0x0013F7C6`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x0013F474`) → `PLT:_ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEppEv` at `0x0013F880`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x0013F474`) → `PLT:_ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_` at `0x0013F898`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x0013F474`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED1Ev` at `0x0013F8E0`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE` (`0x0013F474`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED1Ev` at `0x0013F922`
- `_ZN12SCALARDAEMON30CameraEventPrvwMagInfodEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (`0x0013FB98`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition29convertYUVToScalarCoordinatesERKSt4pairIiiE` at `0x0013FC10`
- `_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo13SyncProcessorD0Ev` (`0x001569DC`) → `PLT:_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo13SyncProcessorD1Ev` at `0x001569E2`
- `_ZN12SCALARDAEMON17FocusAreaPosition21getLastAfAreaTypeInfoERSt4listINS0_12AF_AREA_RECTESaIS2_EE` (`0x0012E210`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEaSERKS4_` at `0x0012E21C`
- `_ZNK12SCALARDAEMON35CommandProcessorCameraGetParameters21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x0014D810`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition29convertYUVToScalarCoordinatesERKSt4pairIiiE` at `0x0014E69E`
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` (`0x0012E22C`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1Ev` at `0x0012E250`
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` (`0x0012E22C`) → `PLT:_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE4sizeEv` at `0x0012E260`
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` (`0x0012E22C`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9pop_frontEv` at `0x0012E270`
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` (`0x0012E22C`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5frontEv` at `0x0012E278`
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` (`0x0012E22C`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE9pop_frontEv` at `0x0012E290`
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` (`0x0012E22C`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5frontEv` at `0x0012E298`
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` (`0x0012E22C`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECT7centerXEv` at `0x0012E2EE`
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` (`0x0012E22C`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECT7centerYEv` at `0x0012E2F6`
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` (`0x0012E22C`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED1Ev` at `0x0012E308`
- `_ZN12SCALARDAEMON17FocusAreaPosition26adjustFlexibleSpotPositionERKSt4pairIiiE` (`0x0012E22C`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED1Ev` at `0x0012E312`
- `_ZN12SCALARDAEMON17FocusAreaPosition26convertToScalarCoordinatesERKSt4pairIiiE` (`0x0012D60E`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition25getScalarCoordinateSystemERSt4pairIiiES3_` at `0x0012D648`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED1Ev` (`0x0012D83A`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE8_M_clearEv` at `0x0012D840`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters10initializeEN15ScalarDaemonMsg25MSG_PARAM_CAMERA_REC_MODEE` (`0x00152358`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition26convertToScalarCoordinatesERKSt4pairIiiE` at `0x0015255C`
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE` (`0x0012E0A0`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEERSt4listINS0_12AF_AREA_RECTESaIS8_EE` at `0x0012E0C0`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEaSERKS4_` (`0x0012E16A`) → `PLT:_ZNKSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE3endEv` at `0x0012E190`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEaSERKS4_` (`0x0012E16A`) → `PLT:_ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_` at `0x0012E19E`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEaSERKS4_` (`0x0012E16A`) → `PLT:_ZNKSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_` at `0x0012E1AA`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEaSERKS4_` (`0x0012E16A`) → `PLT:_ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEdeEv` at `0x0012E1B6`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEaSERKS4_` (`0x0012E16A`) → `PLT:_ZNKSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEdeEv` at `0x0012E1BE`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEaSERKS4_` (`0x0012E16A`) → `PLT:_ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEppEv` at `0x0012E1D4`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEaSERKS4_` (`0x0012E16A`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5eraseESt14_List_iteratorIS2_ES6_` at `0x0012E1E6`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEaSERKS4_` (`0x0012E16A`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE6insertISt20_List_const_iteratorIS2_EEEvSt14_List_iteratorIS2_ET_SA_` at `0x0012E1F4`
- `_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEaSERKS4_` (`0x0012E16A`) → `PLT:_ZNKSt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEeqERKS3_` at `0x0012E206`
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEERSt4listINS0_12AF_AREA_RECTESaIS8_EE` (`0x0012DF78`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5clearEv` at `0x0012DF90`
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEERSt4listINS0_12AF_AREA_RECTESaIS8_EE` (`0x0012DF78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` at `0x0012DFCC`
- `_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEERSt4listINS0_12AF_AREA_RECTESaIS8_EE` (`0x0012DF78`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition27normalizationAfAreaPositionENS0_11IMAGER_SIZEENS0_7ZOOMINGEfNS0_7AF_TYPEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_10WIDE_IMAGEENS0_12AF_AREA_TYPEENS0_9LENS_SIZEEbiRSt4listINS0_12AF_AREA_RECTESaISA_EE` at `0x0012E020`
- `_ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (`0x0013D4D4`) → `PLT:_ZN12SCALARDAEMON30CameraEventFocusAreaInfoInitCbEv` at `0x0013D59C`
- `_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorD0Ev` (`0x0014D118`) → `PLT:_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocus13SyncProcessorD1Ev` at `0x0014D11E`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x0014FB04`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter13setAfAreaModeEi` at `0x0014FEEE`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x0014FB04`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotModeESt4pairIiiEb` at `0x0014FF26`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x0014FB04`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter16setAfAreaModeAltEi` at `0x0014FF3E`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x0014FB04`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotModeESt4pairIiiEb` at `0x0014FFC0`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x0014FB04`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotSizeEi` at `0x00150004`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x0014FB04`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setPictureEffectSoftFocusEi` at `0x001501BE`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x0014FB04`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter18setAfAreaLocalModeEi` at `0x0015078E`
- `_ZN12SCALARDAEMON35CommandProcessorCameraSetParameters14AsyncProcessor13setParametersEv` (`0x0014FB04`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter16setTrackingFocusEi` at `0x00150BD2`
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorD0Ev` (`0x0015DD0C`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessorD1Ev` at `0x0015DD12`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED2Ev` (`0x0012D83A`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE8_M_clearEv` at `0x0012D840`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1ERKS3_` (`0x0012E0F4`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE10_List_implC1ERKSaISt10_List_nodeIS2_EE` at `0x0012E0FE`
- `_ZN12SCALARDAEMON29CommandProcessorFactoryCamera15createProcessorEN15ScalarDaemonMsg10MESSAGE_IDE` (`0x0015390E`) → `PLT:_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusC1Ev` at `0x00153A00`
- `_ZN12SCALARDAEMON29CommandProcessorFactoryCamera15createProcessorEN15ScalarDaemonMsg10MESSAGE_IDE` (`0x0015390E`) → `PLT:_ZN12SCALARDAEMON37CommandProcessorCameraCancelAutoFocusC1Ev` at `0x00153A0E`
- `_ZN12SCALARDAEMON40CommandProcessorCameraStartTrackingFocus13SyncProcessor7executeEv` (`0x0015DE24`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera18startTrackingFocusEii` at `0x0015DE6A`
- `_ZSt8distanceISt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEENSt15iterator_traitsIT_E15difference_typeES6_S6_` (`0x0012D7C6`) → `PLT:_ZSt10__distanceISt20_List_const_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEENSt15iterator_traitsIT_E15difference_typeES6_S6_St18input_iterator_tag` at `0x0012D7CA`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` (`0x0014CF22`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera18focusStartForStillEv` at `0x0014CF94`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` (`0x0014CF22`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera18focusStartForMovieEv` at `0x0014CF9E`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` (`0x0014CF22`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForStillEii` at `0x0014CFC8`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessor7executeEv` (`0x0014CF22`) → `PLT:_ZN12SCALARDAEMON23SystemEventIssuerCamera15afStartForMovieEii` at `0x0014CFD4`
- `_ZN12SCALARDAEMON32CommandProcessorImgFilterExecute14AsyncProcessor7executeEv` (`0x00167DAC`) → `PLT:_ZN12SCALARDAEMON32CommandProcessorImgFilterExecute16executeSoftFocusEv` at `0x00167E4C`
- `_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter25setAfAreaFlexibleSpotModeESt4pairIiiEb` (`0x0013339A`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition26convertToScalarCoordinatesERKSt4pairIiiE` at `0x00133404`
- `_ZN12SCALARDAEMON30CommandProcessorCameraAdjustAF14AsyncProcessor7executeEv` (`0x00155220`) → `PLT:_ZN12SCALARDAEMON32SystemEventIssuerCameraParameter18setAutoFocusAdjustEii` at `0x001552F0`
- `_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfoC1Ev` (`0x00156B48`) → `PLT:_ZN12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo13SyncProcessorC1EPS0_` at `0x00156B68`
- `_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_` (`0x0012D064`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getImagerAspectRatioEv` at `0x0012D084`
- `_ZN12SCALARDAEMON17FocusAreaPosition22getOsdCoordinateSystemENS0_12DISPLAY_TYPEENS0_10WIDE_IMAGEENS0_12ASPECT_RATIOERSt4pairIiiES6_` (`0x0012D064`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition20getDisplayTypeDetailENS0_12DISPLAY_TYPEE` at `0x0012D092`
- `_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocusC1Ev` (`0x0014D0B0`) → `PLT:_ZN12SCALARDAEMON31CommandProcessorCameraAutoFocus13SyncProcessorC1EPS0_` at `0x0014D0D0`
- `_ZN12SCALARDAEMON17FocusAreaPosition20updateAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEE` (`0x0012E044`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE5clearEv` at `0x0012E064`
- `_ZN12SCALARDAEMON17FocusAreaPosition20updateAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEE` (`0x0012E044`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_7AF_TYPEEfNS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEENS0_9LENS_SIZEERSt4listINS0_12AF_AREA_RECTESaIS8_EE` at `0x0012E086`
- `_ZN12SCALARDAEMON32CameraEventPrvwMagChangedEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE` (`0x0013FCB4`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition29convertYUVToScalarCoordinatesERKSt4pairIiiE` at `0x0013FD4A`
- `_ZN12SCALARDAEMON26CommandProcessorOpenCamera14AsyncProcessor23execPostSetInitForStillEv` (`0x001544EC`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition29convertYUVToScalarCoordinatesERKSt4pairIiiE` at `0x001545FA`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x00156B8C`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC1Ev` at `0x00156C80`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x00156B8C`) → `PLT:_ZN12SCALARDAEMON17FocusAreaPosition17getAfAreaTypeInfoENS0_11IMAGER_SIZEENS0_12DISPLAY_TYPEENS0_12ASPECT_RATIOENS0_15FOCUS_AREA_TYPEERSt4listINS0_12AF_AREA_RECTESaIS6_EE` at `0x00156C9C`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x00156B8C`) → `PLT:_ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEC1Ev` at `0x00156CAA`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x00156B8C`) → `PLT:_ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEdeEv` at `0x00156CBE`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x00156B8C`) → `PLT:_ZNSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEppEv` at `0x00156D0E`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x00156B8C`) → `PLT:_ZNKSt14_List_iteratorIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTEEneERKS3_` at `0x00156D24`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x00156B8C`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED1Ev` at `0x00156D36`
- `_ZNK12SCALARDAEMON38CommandProcessorCameraGetFocusAreaInfo21makeResponseParamListERSt4listIP13SDComMsgParamSaIS3_EE` (`0x00156B8C`) → `PLT:_ZNSt4listIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EED1Ev` at `0x00156D5E`
- `_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EEC2ERKS3_` (`0x0012E0F4`) → `PLT:_ZNSt10_List_baseIN12SCALARDAEMON17FocusAreaPosition12AF_AREA_RECTESaIS2_EE10_List_implC1ERKSaISt10_List_nodeIS2_EE` at `0x0012E0FE`
- `_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionD0Ev` (`0x0015C36C`) → `PLT:_ZN12SCALARDAEMON40CommandProcessorCameraShiftFocusPositionD1Ev` at `0x0015C372`
- `_ZN12SCALARDAEMON44CommandProcessorCameraStartOneShotFocusDrive13SyncProcessorD0Ev` (`0x0015D124`) → `PLT:_ZN12SCALARDAEMON44CommandProcessorCameraStartOneShotFocusDrive13SyncProcessorD1Ev` at `0x0015D12A`
- `_ZN12SCALARDAEMON32CommandProcessorImgFilterExecute16executeSoftFocusEv` (`0x00167330`) → `PLT:_ZN12SCALARDAEMON28SystemEventIssuerImageFilter15filterSoftFocusEiii` at `0x00167382`

**nflasha15_unpacked_unpacked/lib/wrapperSettingUtil.so**
- `_ZN18WrapperSettingUtil30isPhaseDifferenceAutoFocusModeEP15ViewBaseProduct` (`0x00003BAC`) → `PLT:_ZN18WrapperSettingUtil19_getAutoFocusSystemEP15ViewBaseProductPa` at `0x00003BB4`

**nflasha16_unpacked_unpacked/lib/libcamera.so**
- `_ZN7android20CameraHardwareDiadem11sendCommandEiii` (`0x00020380`) → `FUNC:_ZN7android20CameraHardwareDiadem18startTrackingFocusEii` at `0x0002050C`

## Scan errors

- A7 `nflasha16_unpacked_unpacked\etc\memmap\libILDCSC_MUSASHI8Gb24m_PictureEffectPlus_00_02.so`: ELFError: Magic number does not match

## Interpretation notes

- A missing named function is not proof of removed functionality; it may be renamed, stripped, inlined, or moved.
- Direct-caller results include direct BL/BLX calls and PLT imports. Indirect register calls require manual review of the target function disassembly.
- No conclusion about sensor-level image-analysis AF is made.

Full disassembly and symbol metadata: `A7_AF_targeted_fixed_20261228_233625.json`
