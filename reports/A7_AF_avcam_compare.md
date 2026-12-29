# Sony A7 / A7 II av-cam.bin autofocus inventory

Read-only static inspection. Raw firmware bytes are read but never modified or executed.
The LIRO runtime load base is not assumed; header pointers are reported as stored values only.

## Coverage

| Metric | A7 | A7 II |
|---|---:|---:|
| av-cam.bin bytes | 10884172 | 12127544 |
| printable strings (6+ chars) | 45030 | 47669 |
| AF-related strings | 87 | 171 |
| C++ / RTTI-like AF signatures | 24 | 28 |
| source path references | 597 | 672 |
| unique source paths | 594 | 670 |
| focus-related source paths | 113 | 116 |
| embedded ELF magic occurrences | 0 | 0 |

## Image identity and header

### A7
- File: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin`
- SHA-256: `2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54`
- Bytes 0x04–0x07: `ORIL`; ORIL valid: `True`
- Version word at 0x08: `4`
- First 64 bytes: `0a 00 00 ea 4f 52 49 4c 04 00 00 00 44 10 54 43 58 10 54 43 b4 10 54 43 68 10 54 43 78 10 54 43 88 10 54 43 98 10 54 43 9c 10 54 43 a0 10 54 43 a0 08 9f e5 ff 10 a0 e3 21 10 c0 e5 98 08 9f e5`
- Header words at 0x0C–0x2C:
  - `0x0C` = `0x43541044`
  - `0x10` = `0x43541058`
  - `0x14` = `0x435410B4`
  - `0x18` = `0x43541068`
  - `0x1C` = `0x43541078`
  - `0x20` = `0x43541088`
  - `0x24` = `0x43541098`
  - `0x28` = `0x4354109C`
  - `0x2C` = `0x435410A0`

### A7 II
- File: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin`
- SHA-256: `412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4`
- Bytes 0x04–0x07: `ORIL`; ORIL valid: `True`
- Version word at 0x08: `4`
- First 64 bytes: `0a 00 00 ea 4f 52 49 4c 04 00 00 00 44 10 54 43 58 10 54 43 b4 10 54 43 68 10 54 43 78 10 54 43 88 10 54 43 98 10 54 43 9c 10 54 43 a0 10 54 43 a0 08 9f e5 ff 10 a0 e3 21 10 c0 e5 98 08 9f e5`
- Header words at 0x0C–0x2C:
  - `0x0C` = `0x43541044`
  - `0x10` = `0x43541058`
  - `0x14` = `0x435410B4`
  - `0x18` = `0x43541068`
  - `0x1C` = `0x43541078`
  - `0x20` = `0x43541088`
  - `0x24` = `0x43541098`
  - `0x28` = `0x4354109C`
  - `0x2C` = `0x435410A0`

## AF-related source-path references

### A7
- `VdfSrvcCmdSetFocusLockFrameInfo.cpp` (string at `0x70A841`)
- `VdfInputCmdUpdateFaceFramePin.cpp` (string at `0x70D771`)
- `VdfFaceFrameUtility.cpp` (string at `0x70E367`)
- `lc_AF_Scan.cpp` (string at `0x720261`)
- `StillContrastAF/lc_PreReadAF.cpp` (string at `0x72062B`)
- `wrapper/Face.cpp` (string at `0x724B2C`)
- `lc_BracketAF.cpp` (string at `0x72B352`)
- `CaptureAfterEffect_Selector.cpp` (string at `0x72FEDD`)
- `CaptureAfterEnc_Selector.cpp` (string at `0x72FEFD`)
- `CaptureAfterRead_Selector.cpp` (string at `0x72FF1A`)
- `Stage_FaceDetect.cpp` (string at `0x7480A8`)
- `Stage_SoftFocus.cpp` (string at `0x748DB1`)
- `src/common/MpgDataFlowInfraMsgSend.cpp` (string at `0x757307`)
- `FC/Api/fc_api_camera_param.cpp` (string at `0x76C31D`)
- `FC/Api/fc_api_cap.cpp` (string at `0x76C4BD`)
- `FC/Api/fc_api_idt.cpp` (string at `0x76C70D`)
- `FC/Api/fc_api_monitoring.cpp` (string at `0x76C910`)
- `FC/Api/fc_api_startup.cpp` (string at `0x76CA02`)
- `FC/Api/fc_api_tracking.cpp` (string at `0x76CC36`)
- `FC/Drv/fc_drv_frc.cpp` (string at `0x76CD67`)
- `FC/fc_seq_controller.cpp` (string at `0x76CD9C`)
- `FC/fc_tsk_start.cpp` (string at `0x76CDD4`)
- `FC/Feature/fc_feature_develop_art.cpp` (string at `0x76CE57`)
- `FC/Feature/fc_feature_mon_obj_for_face.cpp` (string at `0x76CF0D`)
- `FC/Feature/fc_feature_pmv.cpp` (string at `0x76D020`)
- `FC/Feature/fc_feature_re_init.cpp` (string at `0x76D06E`)
- `FC/Feature/fc_feature_touch.cpp` (string at `0x76D0CB`)
- `FC/Feature/fc_feature_track_init.cpp` (string at `0x76D20F`)
- `FC/Lib/fc_lib_dds.cpp` (string at `0x76D26E`)
- `FC/Lib/fc_lib_image.cpp` (string at `0x76D2AF`)
- `FC/Lib/fc_lib_message.cpp` (string at `0x76D3AC`)
- `FC/fc_api.cpp` (string at `0x76D536`)
- `FC/fc_top.cpp` (string at `0x76D544`)
- `FC/Lib/fc_lib_if_flash.cpp` (string at `0x76D552`)
- `FC/Lib/fc_lib_print.cpp` (string at `0x76D56D`)
- `FC/Lib/fc_lib_record_log.cpp` (string at `0x76D585`)
- `FC/Lib/fc_lib_resource.cpp` (string at `0x76D5A2`)
- `FC/Seq/fc_seq_base.cpp` (string at `0x76D5BD`)
- `FC/Seq/fc_seq_mon_face.cpp` (string at `0x76D5D4`)
- `FC/Drv/fc_drv_fdt.cpp` (string at `0x76D5EF`)
- `FC/Drv/fc_drv_vat.cpp` (string at `0x76D605`)
- `FC/Drv/fc_drv_detsa.cpp` (string at `0x76D61B`)
- `FC/Alg/fc_alg_smoothing.cpp` (string at `0x76D633`)
- `FC/Alg/fc_alg_remove_overlap.cpp` (string at `0x76D64F`)
- `FC/Alg/fc_alg_target_selecting.cpp` (string at `0x76D670`)
- `FC/Alg/fc_alg_tracking.cpp` (string at `0x76D693`)
- `FC/Alg/fc_alg_pre_fdt.cpp` (string at `0x76D6AE`)
- `FC/Feature/fc_feature_mon_face.cpp` (string at `0x76D6C8`)
- `FC/Seq/fc_seq_attribute.cpp` (string at `0x76D6EB`)
- `FC/Drv/fc_drv_fat.cpp` (string at `0x76D707`)
- `FC/Alg/fc_alg_attribute.cpp` (string at `0x76D71D`)
- `FC/Seq/fc_data_frc.cpp` (string at `0x76D739`)
- `FC/Alg/fc_alg_frc.cpp` (string at `0x76D750`)
- `FC/SaFuncDrv/recog_sa_drv.cpp` (string at `0x76D766`)
- `FC/Seq/fc_seq_mon_object.cpp` (string at `0x76D784`)
- `FC/Seq/fc_data_mon_object.cpp` (string at `0x76D7A1`)
- `FC/Drv/fc_drv_iro.cpp` (string at `0x76D7BF`)
- `FC/Alg/fc_alg_tracking_obj_color.cpp` (string at `0x76D7D5`)
- `FC/Alg/fc_alg_tracking_obj.cpp` (string at `0x76D7FA`)
- `FC/Alg/fc_alg_extract_color.cpp` (string at `0x76D819`)
- `FC/Feature/fc_feature_mon_object.cpp` (string at `0x76D839`)
- `FC/Seq/fc_seq_mon_frame.cpp` (string at `0x76D85E`)
- `FC/Seq/fc_data_track_human_frame.cpp` (string at `0x76D87A`)
- `FC/Seq/fc_data_track_object_frame.cpp` (string at `0x76D89F`)
- `FC/Seq/fc_seq_vae.cpp` (string at `0x76D8C5`)
- `FC/Seq/fc_data_vae.cpp` (string at `0x76D8DB`)
- `FC/Drv/fc_drv_vae.cpp` (string at `0x76D8F2`)
- `FC/Feature/fc_feature_vae.cpp` (string at `0x76D908`)
- `FC/Seq/fc_seq_oneshot.cpp` (string at `0x76D926`)
- `FC/Alg/fc_alg_blink.cpp` (string at `0x76D940`)
- `FC/Alg/fc_alg_exif_face_data.cpp` (string at `0x76D958`)
- `FC/Alg/fc_alg_exif_makernote.cpp` (string at `0x76D979`)
- `FC/Feature/fc_feature_capture.cpp` (string at `0x76D99A`)
- `FC/Feature/fc_feature_retouch.cpp` (string at `0x76D9BC`)
- `FC/Feature/fc_feature_panorama.cpp` (string at `0x76D9DE`)
- `FC/Feature/fc_feature_develop.cpp` (string at `0x76DA01`)
- `FC/Feature/fc_feature_panorama_face_meta.cpp` (string at `0x76DA23`)
- `FC/Seq/fc_seq_touch.cpp` (string at `0x76DA50`)
- `FC/Alg/fc_alg_touch.cpp` (string at `0x76DA68`)
- `FC/Feature/fc_feature_touch_for_scanaf.cpp` (string at `0x76DA80`)
- `FC/Seq/fc_seq_prc.cpp` (string at `0x76DAAB`)
- `FC/Drv/fc_drv_prc.cpp` (string at `0x76DAC1`)
- `FC/Feature/fc_feature_prc_retouch.cpp` (string at `0x76DAD7`)
- `FC/Feature/fc_feature_base_setting.cpp` (string at `0x76DAFD`)
- `FC/Misc/fc_detect_cb_handler.cpp` (string at `0x76DB24`)
- `FC/Misc/fc_prc_request_controller.cpp` (string at `0x76DB45`)
- `FC/Misc/fc_scalara_detect_cb_handler.cpp` (string at `0x76DC54`)
- `FC/SaFuncDrv/fc_sa_frc2_drv.cpp` (string at `0x76DC7D`)
- `FC/SaFuncDrv/fc_sa_frc2_mmu.cpp` (string at `0x76DE12`)
- `FC/Seq/fc_seq_re_init.cpp` (string at `0x76E1DC`)
- `FC/Seq/fc_seq_track_init.cpp` (string at `0x76E2C5`)
- `FC/Alg/fc_alg_normalize.cpp` (string at `0x772B52`)
- `FC/Alg/fc_alg_tracking_face_object.cpp` (string at `0x772B8A`)
- `./FC/Lib/fc_lib_frame.h` (string at `0x772BC5`)
- `FC/Drv/fc_drv_bt.cpp` (string at `0x772D72`)
- `FC/Drv/fc_drv_stk.cpp` (string at `0x772FB2`)
- `FC/Seq/fc_data_pmv.cpp` (string at `0x7731AD`)
- `./FC/Alg/fc_alg_select_key.h` (string at `0x7732EC`)
- `FC/Seq/fc_seq_pmv.cpp` (string at `0x77356B`)
- `FC/Seq/fc_seq_rec_face.cpp` (string at `0x77360A`)
- `FC/Alg/fc_alg_object.cpp` (string at `0x773885`)
- `FC/Alg/fc_alg_pmv.cpp` (string at `0x773923`)
- `FC/Alg/fc_alg_select_key.cpp` (string at `0x773A12`)
- `FC/Api/fc_api_callback.cpp` (string at `0x773B9C`)
- `FC/Api/fc_api_face_record.cpp` (string at `0x773C0E`)
- `FC/Api/fc_api_retouch.cpp` (string at `0x773D16`)
- `FC/Drv/fc_drv_edt.cpp` (string at `0x773E22`)
- `FC/Drv/fc_drv_iro2g.cpp` (string at `0x773E8D`)
- `FC/Drv/fc_drv_pmv.cpp` (string at `0x773EC3`)
- `FC/Feature/fc_feature_beauty_effect.cpp` (string at `0x774082`)
- `FC/Feature/fc_feature_rec_face.cpp` (string at `0x774136`)
- `FC/Feature/fc_feature_retouch_art.cpp` (string at `0x774199`)
- `FC/Feature/fc_feature_scalara_oneshot.cpp` (string at `0x7741FF`)

### A7 II
- `VdfSrvcCmdSetFocusLockFrameInfo.cpp` (string at `0x7B1306`)
- `VdfInputCmdUpdateFaceFramePin.cpp` (string at `0x7B41F7`)
- `VdfFaceFrameUtility.cpp` (string at `0x7B5222`)
- `StillContrastAF/lc_PreReadAF.cpp` (string at `0x7C4CFE`)
- `wrapper/Face.cpp` (string at `0x7C853F`)
- `SB_Async/SB_Face.cpp` (string at `0x7CE88E`)
- `lc_BracketAF.cpp` (string at `0x7CF135`)
- `CaptureAfterEffect_Selector.cpp` (string at `0x7D3735`)
- `CaptureAfterEnc_Selector.cpp` (string at `0x7D3755`)
- `CaptureAfterRead_Selector.cpp` (string at `0x7D3772`)
- `Sequence_Face.cpp` (string at `0x7DCA5B`)
- `Stage_FaceDetect.cpp` (string at `0x7EDAA1`)
- `Stage_SoftFocus.cpp` (string at `0x7EE682`)
- `src/common/MpgDataFlowInfraMsgSend.cpp` (string at `0x7FB4C7`)
- `FC/Api/fc_api_camera_param.cpp` (string at `0x810255`)
- `FC/Api/fc_api_cap.cpp` (string at `0x8103F5`)
- `FC/Api/fc_api_idt.cpp` (string at `0x810645`)
- `FC/Api/fc_api_monitoring.cpp` (string at `0x810848`)
- `FC/Api/fc_api_startup.cpp` (string at `0x81094C`)
- `FC/Api/fc_api_tracking.cpp` (string at `0x810B80`)
- `FC/Drv/fc_drv_frc.cpp` (string at `0x810CB1`)
- `FC/fc_seq_controller.cpp` (string at `0x810CE6`)
- `FC/fc_top.cpp` (string at `0x810E2B`)
- `FC/fc_tsk_start.cpp` (string at `0x810EAB`)
- `FC/Feature/fc_feature_develop_art.cpp` (string at `0x810F2E`)
- `FC/Feature/fc_feature_mon_obj_for_face.cpp` (string at `0x810FE4`)
- `FC/Feature/fc_feature_pmv.cpp` (string at `0x8110F7`)
- `FC/Feature/fc_feature_re_init.cpp` (string at `0x811145`)
- `FC/Feature/fc_feature_touch.cpp` (string at `0x8111A2`)
- `FC/Feature/fc_feature_track_init.cpp` (string at `0x8112E6`)
- `FC/Lib/fc_lib_dds.cpp` (string at `0x811345`)
- `FC/Lib/fc_lib_image.cpp` (string at `0x811386`)
- `FC/Lib/fc_lib_message.cpp` (string at `0x811483`)
- `FC/fc_api.cpp` (string at `0x8115EE`)
- `FC/Lib/fc_lib_if_flash.cpp` (string at `0x8115FC`)
- `FC/Lib/fc_lib_print.cpp` (string at `0x811617`)
- `FC/Lib/fc_lib_record_log.cpp` (string at `0x81162F`)
- `FC/Lib/fc_lib_resource.cpp` (string at `0x81164C`)
- `FC/Seq/fc_seq_base.cpp` (string at `0x811667`)
- `FC/Seq/fc_seq_mon_face.cpp` (string at `0x81167E`)
- `FC/Drv/fc_drv_fdt.cpp` (string at `0x811699`)
- `FC/Drv/fc_drv_vat.cpp` (string at `0x8116AF`)
- `FC/Drv/fc_drv_detsa.cpp` (string at `0x8116C5`)
- `FC/Alg/fc_alg_smoothing.cpp` (string at `0x8116DD`)
- `FC/Alg/fc_alg_remove_overlap.cpp` (string at `0x8116F9`)
- `FC/Alg/fc_alg_target_selecting.cpp` (string at `0x81171A`)
- `FC/Alg/fc_alg_tracking.cpp` (string at `0x81173D`)
- `FC/Alg/fc_alg_pre_fdt.cpp` (string at `0x811758`)
- `FC/Feature/fc_feature_mon_face.cpp` (string at `0x811772`)
- `FC/Seq/fc_seq_attribute.cpp` (string at `0x811795`)
- `FC/Drv/fc_drv_fat.cpp` (string at `0x8117B1`)
- `FC/Alg/fc_alg_attribute.cpp` (string at `0x8117C7`)
- `FC/Seq/fc_data_frc.cpp` (string at `0x8117E3`)
- `FC/Alg/fc_alg_frc.cpp` (string at `0x8117FA`)
- `FC/SaFuncDrv/recog_sa_drv.cpp` (string at `0x811810`)
- `FC/Seq/fc_seq_mon_object.cpp` (string at `0x81182E`)
- `FC/Seq/fc_data_mon_object.cpp` (string at `0x81184B`)
- `FC/Drv/fc_drv_iro.cpp` (string at `0x811869`)
- `FC/Alg/fc_alg_tracking_obj_color.cpp` (string at `0x81187F`)
- `FC/Alg/fc_alg_tracking_obj.cpp` (string at `0x8118A4`)
- `FC/Alg/fc_alg_extract_color.cpp` (string at `0x8118C3`)
- `FC/Feature/fc_feature_mon_object.cpp` (string at `0x8118E3`)
- `FC/Seq/fc_seq_mon_frame.cpp` (string at `0x811908`)
- `FC/Seq/fc_data_track_human_frame.cpp` (string at `0x811924`)
- `FC/Seq/fc_data_track_object_frame.cpp` (string at `0x811949`)
- `FC/Seq/fc_seq_vae.cpp` (string at `0x81196F`)
- `FC/Seq/fc_data_vae.cpp` (string at `0x811985`)
- `FC/Drv/fc_drv_vae.cpp` (string at `0x81199C`)
- `FC/Feature/fc_feature_vae.cpp` (string at `0x8119B2`)
- `FC/Seq/fc_seq_oneshot.cpp` (string at `0x8119D0`)
- `FC/Alg/fc_alg_blink.cpp` (string at `0x8119EA`)
- `FC/Alg/fc_alg_exif_face_data.cpp` (string at `0x811A02`)
- `FC/Alg/fc_alg_exif_makernote.cpp` (string at `0x811A23`)
- `FC/Feature/fc_feature_capture.cpp` (string at `0x811A44`)
- `FC/Feature/fc_feature_retouch.cpp` (string at `0x811A66`)
- `FC/Feature/fc_feature_panorama.cpp` (string at `0x811A88`)
- `FC/Feature/fc_feature_develop.cpp` (string at `0x811AAB`)
- `FC/Feature/fc_feature_panorama_face_meta.cpp` (string at `0x811ACD`)
- `FC/Seq/fc_seq_touch.cpp` (string at `0x811AFA`)
- `FC/Alg/fc_alg_touch.cpp` (string at `0x811B12`)
- `FC/Feature/fc_feature_touch_for_scanaf.cpp` (string at `0x811B2A`)
- `FC/Seq/fc_seq_prc.cpp` (string at `0x811B55`)
- `FC/Drv/fc_drv_prc.cpp` (string at `0x811B6B`)
- `FC/Feature/fc_feature_prc_retouch.cpp` (string at `0x811B81`)
- `FC/Feature/fc_feature_base_setting.cpp` (string at `0x811BA7`)
- `FC/Misc/fc_detect_cb_handler.cpp` (string at `0x811BCE`)
- `FC/Misc/fc_prc_request_controller.cpp` (string at `0x811BEF`)
- `FC/Misc/fc_scalara_detect_cb_handler.cpp` (string at `0x811CFE`)
- `FC/SaFuncDrv/fc_sa_frc2_drv.cpp` (string at `0x811D27`)
- `FC/SaFuncDrv/fc_sa_frc2_mmu.cpp` (string at `0x811EF2`)
- `FC/Seq/fc_data_pmv.cpp` (string at `0x8121A2`)
- `./FC/Alg/fc_alg_select_key.h` (string at `0x8123D0`)
- `FC/Seq/fc_seq_pmv.cpp` (string at `0x81271F`)
- `FC/Seq/fc_seq_rec_face.cpp` (string at `0x8127BE`)
- `FC/Seq/fc_seq_re_init.cpp` (string at `0x8127D9`)
- `FC/Seq/fc_seq_track_init.cpp` (string at `0x8128AA`)
- `FC/Alg/fc_alg_normalize.cpp` (string at `0x81518C`)
- `FC/Alg/fc_alg_object.cpp` (string at `0x8151C4`)
- `./FC/Lib/fc_lib_frame.h` (string at `0x815247`)
- `FC/Alg/fc_alg_pmv.cpp` (string at `0x81527A`)
- `FC/Alg/fc_alg_select_key.cpp` (string at `0x815369`)
- `FC/Alg/fc_alg_tracking_face_object.cpp` (string at `0x81552F`)
- `FC/Alg/fc_alg_track_init.cpp` (string at `0x8156FF`)
- `FC/Api/fc_api_callback.cpp` (string at `0x815732`)
- `FC/Api/fc_api_face_record.cpp` (string at `0x8157A4`)
- `FC/Api/fc_api_retouch.cpp` (string at `0x8158AC`)
- `FC/Drv/fc_drv_bt.cpp` (string at `0x815913`)
- `FC/Drv/fc_drv_edt.cpp` (string at `0x815A18`)
- `FC/Drv/fc_drv_iro2g.cpp` (string at `0x815C63`)
- `FC/Drv/fc_drv_pmv.cpp` (string at `0x815C99`)
- `FC/Drv/fc_drv_smod.cpp` (string at `0x815E11`)
- `FC/Drv/fc_drv_stk.cpp` (string at `0x815E6E`)
- `FC/Feature/fc_feature_beauty_effect.cpp` (string at `0x815F31`)
- `FC/Feature/fc_feature_rec_face.cpp` (string at `0x815FE5`)
- `FC/Feature/fc_feature_retouch_art.cpp` (string at `0x816048`)
- `FC/Feature/fc_feature_scalara_oneshot.cpp` (string at `0x8160AE`)

## Source-path comparison

Unique paths: A7 `594`, A7 II `670`; common `564`, A7-only `30`, A7 II-only `106`.

### A7-only focus source paths
- `lc_AF_Scan.cpp`

### A7 II-only focus source paths
- `FC/Alg/fc_alg_track_init.cpp`
- `FC/Drv/fc_drv_smod.cpp`
- `SB_Async/SB_Face.cpp`
- `Sequence_Face.cpp`

## C++ / RTTI-like AF signature comparison

Unique A7 signatures `24`; A7 II `28`; common `17`; A7-only `7`; A7 II-only `11`.

### A7-only signatures
- `[CAMERA_MAIN_YC]: DCV::job_YC_CalcParam: FocusPosPrivate = 0x%x`
- `[CAMERA_MAIN_YC]: DCV::job_YC_CalcParam: FocusPosPublic  = 0x%x`
- `[CAMERA_MAIN_YC]: DCV::job_YC_SetParam: FocusPosPrivate = 0x%x`
- `[CAMERA_MAIN_YC]: DCV::job_YC_SetParam: FocusPosPublic  = 0x%x`
- `[CAMERA_MAIN_YC]: DCV::job_YC_SetPreParam: focus_pos = 0x%x`
- `[CAMERA_MAIN_YC]: DCV::job_YC_SetSaCamDspParam (BAYER): focus_pos    = 0x%x`
- `[CAMERA_MAIN_YC]: DCV::job_YC_SetSaCamDspParam (CV): focus_pos    = 0x%x`

### A7 II-only signatures
- `DCV::job_YC_CalcParam: FocusPosPrivate = 0x%x`
- `DCV::job_YC_CalcParam: FocusPosPublic  = 0x%x`
- `DCV::job_YC_SetParam: FocusPosPrivate = 0x%x`
- `DCV::job_YC_SetParam: FocusPosPublic  = 0x%x`
- `DCV::job_YC_SetPreParam: focus_pos = 0x%x`
- `DCV::job_YC_SetSaCamDspParam (BAYER): focus_pos    = 0x%x`
- `DCV::job_YC_SetSaCamDspParam (CV): focus_pos    = 0x%x`
- `virtual __uint8_t VDF::VdfSrvcDrawOsdProcesser::Get2ndAfWindowState(VDF::SubsystemAccessorIf*, __uint32_t)`
- `virtual bool VDF::VdfSrvcDrawOsdManager::IsSameFocusArea(VDF::MsgAccessorIf*, VDF::SubsystemAccessorIf*)`
- `virtual bool VDF::VdfSrvcDrawOsdManager::IsSameValOfFocusArea(DataflowInfra_StdYc::PIN_YC_FOCUS_AF_AREA, VDF::WINDOW_STRUCT_FOCUS_AREA)`
- `virtual void VDF::VdfSrvcDrawOsdProcesser::GetLocked2ndAfWindowNo(VDF::SubsystemAccessorIf*, __uint32_t, __uint8_t, __uint8_t*, __uint32_t*)`

## AF string clusters

### A7
- `0x6E182A`–`0x6E8F01`: 20 AF-related strings; frequent terms: Face (6), FaceDetect (2), focusModeValid (2), focusMode (2), focusPositionValid (2), focusPositionNumerator (2), focusPositionDenominator (2), FACE_DET_PARAM (2), Det_StopFaceDetect (2), SetFaceDetect (1), StopFaceDetect (1), StartFaceDetect (1)
  - `FaceDetect ON.`
  - `FaceDetect OFF.`
  - `Face Detect -> OFF.`
- `0x7052BF`–`0x7126F8`: 21 AF-related strings; frequent terms: VdfSrvcDrawOsdManager (6), VDF_AUTO_FOCUS_LOCK_TYPE (4), VdfSrvcDrawOsdProcesser (3), VDF_ERR (2), VdfSrvcCmdSetFocusLockFrameInfo (2), N3VDF30VdfDataflowInfraSenderAsserterE (1), N3VDF34VdfDataflowInfraSenderAsserterImplE (1), VdfDefineConverter (1), N3VDF23VdfInputCmdFocusInfoPinE (1), N3VDF31VdfSrvcCmdSetFocusLockFrameInfoE (1), IsFocalPlanePhaseDetectionAfLocked (1), VDF_PRM_SRVC_DRAW_FOCUS_LOCK_FRAME (1)
  - `N3VDF30VdfDataflowInfraSenderAsserterE`
  - `[VDF]SusRes: SetDataflowMsg() error %d`
  - `N3VDF34VdfDataflowInfraSenderAsserterImplE`
- `0x71B8FC`–`0x73B3AB`: 29 AF-related strings; frequent terms: SendFaceFocusYCPin0 (4), focus_pos (3), FocusPosPrivate (2), FocusPosPublic (2), ZoomFocusEMG (1), SOFTFOCUS (1), FOCUS_SWITCH_MODE (1), StillContrastAF (1), REQ_EXP_FOCUSED_ON (1), REQ_EXP_FOCUSED_OFF (1), ExpFocusTransition (1), N6Camera8Function17ExecExpFocusTransE (1)
  - `ZoomFocusEMG`
  - `SOFTFOCUS 100mm F2.8`
  - `[CAMERA_MAIN]: I don't know this FOCUS_SWITCH_MODE. Please check init_cam_SetCamParam.cpp %d`
- `0x746C78`–`0x749AF0`: 5 AF-related strings; frequent terms: Focus (1), Stage_FaceDetect (1), SoftFocus_Base (1), Stage_SoftFocus (1), Defocus (1)
  - `[IMAGING_CAP]: %s: MEM_UNIT_TYPE_CAM_SA_BOKS_MINI_YC(Focus) Allocation error`
  - `Stage_FaceDetect.cpp`
  - `SoftFocus_Base`
- `0x764C6D`–`0x76A143`: 9 AF-related strings; frequent terms: stdYc2sfrYc_FOCUS_INFO (1), C_DataflowInfra_Entry_FocusInfo (1), hndl_for_focus_raw (1), hndl_for_focus_roughly_ycc (1), hndl_for_focus_full_ycc (1), hndl_for_focus_roughly_raw (1), hndl_for_focus_8th_ycc (1), hndl_for_focus_16th_ycc (1), hndl_for_focus_64th_ycc (1)
  - `[SFRA] stdYc2sfrYc_FOCUS_INFO( src=NULL )`
  - `31C_DataflowInfra_Entry_FocusInfo`
  - `[CAMERA_SA]: %s GetAddr error hndl_for_focus_raw`
- `0x772CD0`–`0x773E6B`: 3 AF-related strings; frequent terms: Face (1), TrackingFace (1), EyeDetection (1)
  - `Face Detected: Skip MonObj`
  - `TrackingFace Detected:%d`
  - `EyeDetection`

### A7 II
- `0x778FCF`–`0x780CB7`: 20 AF-related strings; frequent terms: Face (6), FaceDetect (2), focusModeValid (2), focusMode (2), focusPositionValid (2), focusPositionNumerator (2), focusPositionDenominator (2), FACE_DET_PARAM (2), Det_StopFaceDetect (2), SetFaceDetect (1), StopFaceDetect (1), StartFaceDetect (1)
  - `FaceDetect ON.`
  - `FaceDetect OFF.`
  - `Face Detect -> OFF.`
- `0x7AC36C`–`0x7E2F61`: 134 AF-related strings; frequent terms: VdfSrvcDrawOsdManager (8), VdfSrvcDrawOsdProcesser (5), VDF_AUTO_FOCUS_LOCK_TYPE (4), SendFaceFocusYCPin0 (4), focus_pos (3), VDF_ERR (2), VdfSrvcCmdSetFocusLockFrameInfo (2), defocus (2), FocusPosPrivate (2), FocusPosPublic (2), N3VDF30VdfDataflowInfraSenderAsserterE (1), N3VDF34VdfDataflowInfraSenderAsserterImplE (1)
  - `N3VDF30VdfDataflowInfraSenderAsserterE`
  - `[VDF]SusRes: SetDataflowMsg() error %d`
  - `N3VDF34VdfDataflowInfraSenderAsserterImplE`
- `0x7EC9B0`–`0x7EEFE7`: 5 AF-related strings; frequent terms: Focus (1), Stage_FaceDetect (1), SoftFocus_Base (1), Stage_SoftFocus (1), Defocus (1)
  - `%s: MEM_UNIT_TYPE_CAM_SA_BOKS_MINI_YC(Focus) Allocation error`
  - `Stage_FaceDetect.cpp`
  - `SoftFocus_Base`
- `0x807666`–`0x815A61`: 12 AF-related strings; frequent terms: stdYc2sfrYc_FOCUS_INFO (1), C_DataflowInfra_Entry_FocusInfo (1), hndl_for_focus_raw (1), hndl_for_focus_roughly_ycc (1), hndl_for_focus_full_ycc (1), hndl_for_focus_roughly_raw (1), hndl_for_focus_8th_ycc (1), hndl_for_focus_16th_ycc (1), hndl_for_focus_64th_ycc (1), Face (1), TrackingFace (1), EyeDetection (1)
  - `[SFRA] stdYc2sfrYc_FOCUS_INFO( src=NULL )`
  - `31C_DataflowInfra_Entry_FocusInfo`
  - `%s GetAddr error hndl_for_focus_raw`

## Interpretation limits

- The ORIL signature and header values identify a raw firmware image format; they do not supply a proven runtime load base.
- C/C++ source paths, mangled names, type names, and diagnostic strings can be compiled-in metadata. Their presence alone does not prove execution.
- File offsets are not runtime virtual addresses. Do not treat header pointer values as valid until the LIRO load address and relocation model are established.
- This script does not identify function boundaries, apply relocations, reconstruct vtables, or disassemble the image.
- An AF performance improvement requires locating the algorithm/control loop and its sensor/lens dependencies, then establishing an A7-compatible hardware path. This report alone cannot do that.
