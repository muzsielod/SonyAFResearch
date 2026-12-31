# Probe 37 — model destination and dispatch inventory

Probe 36 confirmed @M00F for commands 0x5B and 0x6C. Named scans did not identify a receiver. This probe expands to all ELF files in the extracted subtree and inspects the unresolved tail anchor in both instruction modes.

## A7
- lib/CautionConfig.so: SilentShutter, FrontCurtainShutter; 11 symbols; 14 relocations
- lib/cmn_view_processDataMgr.so: @M00F, model/CAMERA; 2 symbols; 2 relocations
- lib/cmnviewMRUtil.so: @M00F, model/CAMERA; 3 symbols; 2 relocations
- lib/libObj.so: @M00F, model/CAMERA, SilentShutter, FrontCurtainShutter; 6 symbols; 9 relocations
- lib/libScalarDaemon.so: ; 106 symbols; 2 relocations
- lib/recUtil.so: @M00F; 1 symbols; 1 relocations
- lib/viewUnified2.so: @M00F, model/CAMERA; 2 symbols; 8 relocations
- lib/viewUnified3.so: ; 1 symbols; 1 relocations
- lib/viewUnified4.so: @M00F, model/CAMERA; 4 symbols; 13 relocations
- lib/viewUnified5.so: ; 1 symbols; 1 relocations
- lib/viewUnified6.so: @M00F, model/CAMERA; 1 symbols; 1 relocations
- lib/viewUnified7.so: @M00F, model/CAMERA, SilentShutter; 4 symbols; 16 relocations
- lib/viewUnified8.so: @M00F, model/CAMERA; 1 symbols; 1 relocations
- lib/wrapperAperture.so: ; 1 symbols; 1 relocations
- lib/wrapperDriveMode.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperFaceDetectionSmileShutter.so: @M00F; 0 symbols; 0 relocations
- lib/wrapperFlashCompensation.so: @M00F; 0 symbols; 0 relocations
- lib/wrapperImageAspect.so: @M00F; 0 symbols; 0 relocations
- lib/wrapperImageQuality.so: @M00F; 0 symbols; 0 relocations
- lib/wrapperImageSize.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperIso.so: ; 1 symbols; 1 relocations
- lib/wrapperPanorama3DDirection.so: ; 1 symbols; 1 relocations
- lib/wrapperPanoramaMode.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperPeaking.so: ; 1 symbols; 1 relocations
- lib/wrapperProgramShift.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperSettingUtil.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperShutterSpeed.so: ; 1 symbols; 1 relocations
- lib/wrapperSoftSkinEffect.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperSpeedPriorityMode.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperWhiteBalance.so: ; 1 symbols; 1 relocations

## A7S
- lib/CautionConfig.so: SilentShutter, FrontCurtainShutter; 11 symbols; 14 relocations
- lib/cmn_view_processDataMgr.so: @M00F, model/CAMERA, SilentShutter; 20 symbols; 20 relocations
- lib/cmnFnWrapper.so: @M00F; 1 symbols; 1 relocations
- lib/CmnShootingInfoLayoutMgr.so: SilentShutter; 3 symbols; 3 relocations
- lib/cmnviewMRUtil.so: @M00F, model/CAMERA; 3 symbols; 2 relocations
- lib/libObj.so: @M00F, SilentShutter; 5 symbols; 1 relocations
- lib/libScalarDaemon.so: SilentShutter; 115 symbols; 5 relocations
  - Tail anchor: {"bytes": "7847c04600c68fe2a6ca8ce2b8f8bce500c68fe2a6ca8ce2", "decodings": {"ARM": ["0xe3850 uxtab16mi r4, r0, r8, ror #8", "0xe3854 add ip, pc, #0, #12", "0xe3858 add ip, ip, #0xa6000", "0xe385c ldr pc, [ip, #0x8b8]!", "0xe3860 add ip, pc, #0, #12", "0xe3864 add ip, ip, #0xa6000"], "Thumb": ["0xe3850 bx pc", "0xe3852 mov r8, r8"]}}
- lib/recUtil.so: @M00F; 1 symbols; 1 relocations
- lib/viewUnified2.so: @M00F, model/CAMERA, SilentShutter, FrontCurtainShutter; 12 symbols; 24 relocations
- lib/viewUnified3.so: ; 1 symbols; 1 relocations
- lib/viewUnified4.so: @M00F, model/CAMERA; 4 symbols; 13 relocations
- lib/viewUnified5.so: ; 1 symbols; 1 relocations
- lib/viewUnified6.so: @M00F, model/CAMERA; 1 symbols; 1 relocations
- lib/viewUnified7.so: @M00F, model/CAMERA, SilentShutter; 4 symbols; 16 relocations
- lib/viewUnified8.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperAperture.so: ; 1 symbols; 1 relocations
- lib/wrapperDriveMode.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperFaceDetectionSmileShutter.so: @M00F; 0 symbols; 0 relocations
- lib/wrapperFlashCompensation.so: @M00F; 0 symbols; 0 relocations
- lib/wrapperImageAspect.so: @M00F; 0 symbols; 0 relocations
- lib/wrapperImageQuality.so: @M00F; 0 symbols; 0 relocations
- lib/wrapperImageSize.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperIso.so: ; 1 symbols; 1 relocations
- lib/wrapperLocalArea.so: ; 1 symbols; 1 relocations
- lib/wrapperPanorama3DDirection.so: ; 1 symbols; 1 relocations
- lib/wrapperPanoramaMode.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperPeaking.so: ; 2 symbols; 2 relocations
- lib/wrapperPictureProfile.so: @M00F; 0 symbols; 0 relocations
- lib/wrapperProgramShift.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperSettingUtil.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperShutterSpeed.so: ; 1 symbols; 1 relocations
- lib/wrapperSoftSkinEffect.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperSpeedPriorityMode.so: @M00F; 1 symbols; 1 relocations
- lib/wrapperWhiteBalance.so: ; 1 symbols; 1 relocations
- lib/wrapperZebra.so: ; 1 symbols; 1 relocations

## Limits
- Strings and symbol names do not prove receiver identity. File offsets are not virtual addresses. Dual-mode decoding does not establish execution mode. No firmware writes.
