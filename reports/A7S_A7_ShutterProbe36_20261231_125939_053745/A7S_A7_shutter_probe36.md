# Probe 36 — command dispatch candidates

Probe 35 established command 0x5B / parameter 0x291 and query 0x6C / parameter 0x293. Next: identify receiving dispatch and compare A7 support.

## A7: lib/cmn_view_processDataMgr.so
Functions: 1646; candidates: 6
Anchors: `{}`
- 0x522c5 _ZN35CmnViewProcessDataElementCustomBase19getModelInfoExpStepEv: 
- 0x52315 _ZN35CmnViewProcessDataElementCustomBase22getModelInfoFlashShiftEv: 
- 0x52365 _ZN35CmnViewProcessDataElementCustomBase24getModelInfoExposureBiasEv: 
- 0x53f8d _ZN45CmnViewProcessDataElementCustomContrastAFArea26getModelInfoDataFlexPointsEv: 
- 0x545c5 _ZN50CmnViewProcessDataElementCustomContrastAF_FocusSet26getModelInfoDataFlexPointsEv: 
- 0x6d551 _ZN43CmnViewProcessDataElementCustomWhiteBalance16isValueGrayedOutEi: 0x18d

## A7: lib/libScalarDaemon.so
Functions: 4352; candidates: 3
Anchors: `{}`
- 0xe5ea1 _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList: 
- 0xe6111 _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelInfoENS_9SYS_MODELEiP9ParamListPKS2_: 
- 0xe6d6d _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE: 

## A7: lib/libObj.so
Functions: 2329; candidates: 17
Anchors: `{}`
- 0x4ddbb3 _ZN8ViewBase19requestModelExecuteEPKcmP9ParamList: 
- 0x4ddbed _ZN8ViewBase12getModelInfoEPKciP9ParamListPKS2_: 
- 0x504b65 _ZN13viewManagerIf12getModelInfoEPKciP9ParamListPKS2_: 
- 0x504be9 _ZN13viewManagerIf19requestModelExecuteEPKcmP9ParamList: 
- 0x75b6cd rsrc_port_init: 0x5b, 0x6c
- 0x82c6b1 _ZN19CmnViewBigModelUtil28getModelInfoMediaTypeSlotTwoEP15ViewBaseProduct: 
- 0x841fa9 _ZN19WrapperProgramShift15setProgramShiftEP15ViewBaseProductNS_29WRAPPER_PROGRAM_SHIFT_CONTROLE: 0x18d
- 0x862215 _ZN21CmnViewModelIfWrapper19requestModelExecuteEPKcmP9ParamList: 
- 0x862233 _ZN21CmnViewModelIfWrapper12getModelInfoEPKciP9ParamListPKS2_: 
- 0x86b2e1 _ZN12CmnViewFocus20getModelInfoFlexSpotEv: 
- 0x86bf39 _ZN12CmnViewFocus36requestModelExecuteSetAfAreaModeFlexEiib: 
- 0x86cd71 _ZN19WrapperWhiteBalance7isInhOnEP15ViewBaseProductNS_21WRAPPER_WHITE_BALANCEE: 0x18d
- 0x86e7d1 _ZN13ViewBaseForMR12getModelInfoEPKciP9ParamListPKS2_: 
- 0x86e7fd _ZN13ViewBaseForMR19requestModelExecuteEPKcmP9ParamList: 
- 0xaec5a9 _ZN11ViewManager12getModelInfoEiiP9ParamListPKS0_: 
- 0xaf229f _ZN4View12getModelInfoEiiP9ParamListPKS0_: 
- 0xaf41a5 _ZN22AbstractUtilityManager30createRequestModelExecuteEventEimP9ParamList: 

## A7: bin/orb-server
Functions: 9065; candidates: 1
Anchors: `{}`
- 0x285589 _ZN4libj4node6detail3net6Socket7connectEPS3_PNS1_2uv3TcpEN5boost10shared_ptrIKNS_6StringEEEiiSC_: 0x5b, 0x6c

## A7S: lib/cmn_view_processDataMgr.so
Functions: 2395; candidates: 18
Anchors: `{"0x9de8a": {"target": "0xa3a76", "bytes": "404d30304600404d30303600404d30314400404d30323200404d304539006d6f64656c2f43414d455241006d6f64656c2f414952504c414e45006d6f64656c2f", "string": "@M00F"}, "0x9ddbc": {"target": "0xa3a76", "bytes": "404d30304600404d30303600404d30314400404d30323200404d304539006d6f64656c2f43414d455241006d6f64656c2f414952504c414e45006d6f64656c2f", "string": "@M00F"}}`
- 0x6e2d1 _ZN44CmnViewProcessDataElementCustomSilentShutterD1Ev, _ZN44CmnViewProcessDataElementCustomSilentShutterD2Ev: 
- 0x737fd _ZN44CmnViewProcessDataElementCustomSilentShutterD0Ev: 
- 0x73811 _ZN44CmnViewProcessDataElementCustomSilentShutter11getInstanceEv: 
- 0x77341 _ZN35CmnViewProcessDataElementCustomBase19getModelInfoExpStepEv: 
- 0x77391 _ZN35CmnViewProcessDataElementCustomBase22getModelInfoFlashShiftEv: 
- 0x773e1 _ZN35CmnViewProcessDataElementCustomBase24getModelInfoExposureBiasEv: 
- 0x79689 _ZN45CmnViewProcessDataElementCustomContrastAFArea26getModelInfoDataFlexPointsEv: 
- 0x7a5e1 _ZN50CmnViewProcessDataElementCustomContrastAF_FocusSet26getModelInfoDataFlexPointsEv: 
- 0x92571 _ZN47CmnViewProcessDataElementCustomPhaseAF_FocusSet26getModelInfoDataFlexPointsEv: 
- 0x9dd59 _ZN44CmnViewProcessDataElementCustomSilentShutter12getProcessIdERi: 
- 0x9dd71 _ZN44CmnViewProcessDataElementCustomSilentShutter11isGrayedOutEv: 0x447
- 0x9dda9 _ZN44CmnViewProcessDataElementCustomSilentShutter8getValueERi: 0x6c, 0x293
- 0x9de15 _ZN44CmnViewProcessDataElementCustomSilentShutterC1Ev, _ZN44CmnViewProcessDataElementCustomSilentShutterC2Ev: 
- 0x9de39 _ZN44CmnViewProcessDataElementCustomSilentShutter26convertValueIdToModelValueEiRa: 
- 0x9de59 _ZN44CmnViewProcessDataElementCustomSilentShutter21setValueToModelCustomEa: 0x5b, 0x291
- 0x9dea5 _ZN44CmnViewProcessDataElementCustomSilentShutter22setValueToBackupCustomEa: 
- 0x9dee9 _ZN44CmnViewProcessDataElementCustomSilentShutter8setValueEi: 
- 0xa0ab9 _ZN43CmnViewProcessDataElementCustomWhiteBalance16isValueGrayedOutEi: 0x18d

## A7S: lib/libScalarDaemon.so
Functions: 4765; candidates: 5
Anchors: `{"tail_0xe3850": {"slot": null, "symbols": []}}`
- 0xf74b5 _ZN12SCALARDAEMON32SystemEventIssuerCameraParameter20setSilentShutterModeEi: 0x5b, 0x291
- 0xf9919 _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList: 
- 0xf9bb5 _ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelInfoENS_9SYS_MODELEiP9ParamListPKS2_: 
- 0xfa5f1 _ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE: 
- 0x1019b9 _ZN12SCALARDAEMON35CameraEventSilentShutterModeParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE: 0x18d, 0x1465

## A7S: lib/libObj.so
Functions: 1786; candidates: 11
Anchors: `{}`
- 0x36c007 _ZN8ViewBase19requestModelExecuteEPKcmP9ParamList: 
- 0x36c041 _ZN8ViewBase12getModelInfoEPKciP9ParamListPKS2_: 
- 0x38bcf1 _ZN7LkmBase19requestModelExecuteEPKcmP9ParamList: 
- 0x38ec79 _ZN20LayoutableWidgetBase12getModelInfoEPKciP9ParamListPKS2_: 
- 0x3935e9 _ZN13viewManagerIf12getModelInfoEPKciP9ParamListPKS2_: 
- 0x39366d _ZN13viewManagerIf19requestModelExecuteEPKcmP9ParamList: 
- 0x39fec9 _ZN23ViewBaseBlogDefinitions29WriteViewBlogDataGetModelInfoEPKcsiiiii: 
- 0x5faa65 rsrc_port_init: 0x5b, 0x6c
- 0x726389 _ZN11ViewManager12getModelInfoEiiP9ParamListPKS0_: 
- 0x72bbb3 _ZN4View12getModelInfoEiiP9ParamListPKS0_: 
- 0x72dac1 _ZN22AbstractUtilityManager30createRequestModelExecuteEventEimP9ParamList: 

## A7S: bin/orb-server
Functions: 9065; candidates: 2
Anchors: `{}`
- 0x28aa79 _ZN4libj4node6detail3net6Socket7connectEPS3_PNS1_2uv3TcpEN5boost10shared_ptrIKNS_6StringEEEiiSC_: 0x5b, 0x6c
- 0x28fdf5 _ZN4libj4node6detail3net6Socket6OnReadclEN5boost10shared_ptrINS_7JsArrayEEE: 0x6c, 0x291

## Limits
- Immediate matches are not proof of command semantics.
- Symbol-bounded linear decoding may include data; stripped functions are not covered by the symbol scan.
- No runtime invocation or firmware writes.
