# A7 / A7S Silent-Shutter Probe 17 — corrected code sweep and metadata-table trace

Generated: `2026-12-30T13:12:51.642983+00:00` UTC

Read-only static analysis. Both `libObj.so` files passed exact size and SHA-256 checks.

## Purpose

Repair Probe 16's incomplete code sweep by enabling Capstone skip-data decoding, then trace Silent Shutter method/diagnostic strings and relocation-backed `.data.rel.ro` pointer-table neighborhoods. The explicit `NON SUPPORTED MsgID` diagnostic is investigated as a candidate, not assumed to describe the path taken for this setting.

## A7 libObj.so

- Path: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libObj.so`
- Size: `21,420,748`
- SHA-256: `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`
- ELF entry: `0x00199490`
- String anchors: 11; generic matches: 14; focused method/diagnostic matches: 7
- Relocation-backed pointer-table windows: 7

### Focus strings and cross-references

- `SequenceSetSilentShutterMode` at `0x01129820` (file `0x01129820`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
- `MSGID_SET_SILENT_SHUTTER_MODE_CMD` at `0x0115EFC6` (file `0x0115EFC6`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}
- `VALUEID_SILENT_SHUTTER_ON` at `0x01153F0F` (file `0x01153F0F`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}
- `VALUEID_SILENT_SHUTTER_OFF` at `0x01153EF4` (file `0x01153EF4`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x01027575` (file `0x01027575`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x0102759D` (file `0x0102759D`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x010275CB` (file `0x010275CB`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x010275F3` (file `0x010275F3`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x0111093F` (file `0x0111093F`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x011109A0` (file `0x011109A0`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x0115B2B6` (file `0x0115B2B6`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}
- `SetSilentShutterModeForLiro NON SUPPORTED MsgID` at `0x011108D7` (file `0x011108D7`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x01110837` `T_CTRL UNKNOWN[0x%04x] #########`
  - `0x01110858` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_AF_AREA_POINT_CTRL is NULL #########`
  - `0x011108B0` `[CAMUSER]: CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
  - `0x01110914` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`
- `PARAMID_SILENT_SHUTTER_MODE UNKNOWN` at `0x0111093F` (file `0x0111093F`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x0111089F` `s NULL #########`
  - `0x011108B0` `[CAMUSER]: CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
  - `0x01110914` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`
  - `0x01110975` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE is NULL #########`
- `PARAMID_SILENT_SHUTTER_MODE is NULL` at `0x011109A0` (file `0x011109A0`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x01110900` ` MsgID[0x%04x]#####`
  - `0x01110914` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`
  - `0x01110975` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE is NULL #########`
  - `0x011109CE` `[CAMUSER]: CamMsgConv) ##### ERROR!!!  SetHyperGainModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
- `pvt_SetSilentShutterMode` at `0x01021D32` (file `0x01021D32`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x01021C92` `Invalid ParamList PARAMID_DATA_FE_LOCK`
  - `0x01021CB9` `FELNoPrm`
  - `0x01021CC2` `TShut`
  - `0x01021CC8` `pvt_SetGainUpLongflash`
  - `0x01021CDF` `Invalid target`
  - `0x01021CEE` `LongFObj`
  - `0x01021CF7` `LongF`
  - `0x01021CFD` `Issued DefObjCamera::MSGID_SET_GAIN_UP_LONGFLASH_CMD`
  - `0x01021D32` `pvt_SetSilentShutterMode`
  - `0x01021D4B` `ErrSilnt`
  - `0x01021D54` `pvt_ActionSetStillDateCodeAdd`
  - `0x01021D72` `Invalid ParamList PARAMID_DATA_STILL_DATE_ADD`
  - `0x01021DA0` `pvt_ActionSetStrobeChargeEnable`
- `pvt_ActionSetSilentShutterMode` at `0x01023310` (file `0x01023310`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x01023270` `MID_DATA_SELF_TIMER_WITH_DRIVE_MODE`
  - `0x01023294` `SelfTimerSet`
  - `0x010232A1` `SelfMode`
  - `0x010232AA` `pvt_ActionSetTouchShutterMode`
  - `0x010232C8` `pvt_ActionSetGainUpLongflash`
  - `0x010232E5` `SEeFrame`
  - `0x010232EE` `pvt_ActionSetStillEeFrameRateMode`
  - `0x01023310` `pvt_ActionSetSilentShutterMode`
  - `0x0102332F` `pvt_ActionGpSet`
  - `0x0102333F` `SetInitE `
  - `0x0102334B` `pvt_ExeLongCapCancel`
  - `0x01023360` `Failed ObjCamera::MSGID_SYNC_LONG_CAP_BYPASS_CMD (err)`
- `pvt_SetInit_SilentShutterMode` at `0x0102A9DD` (file `0x0102A9DD`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x0102A93D` `a::PARAMID_LOCALTIME_SECOND`
  - `0x0102A959` `pvt_subActionObjectMultiNrProcEvt`
  - `0x0102A97B` `Invalid PARAMID_MULTI_NR_PROGRESS_POS`
  - `0x0102A9A1` `Invalid PARAMID_MUTL_NR_PROGRESS_MAX`
  - `0x0102A9C6` `MProcEvt`
  - `0x0102A9FB` `Invalid ParamList PARAMID_DATA_SILENT_SHUTTER_MODE`
  - `0x0102AA2E` `Invalid Silent Shutter modelval`
  - `0x0102AA4E` `Silent`
  - `0x0102AA55` `pvt_SetInit_GainUpLongflash`
- `N7CamUser28SequenceSetSilentShutterModeE` at `0x01129815` (file `0x01129815`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}
  - `0x01129775` `4x] p_valid_struct[0x%04x] L%d.`
  - `0x01129795` `[CAMUSER]: GetObjMsgFromSetInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
  - `0x011297E9` `[CAMUSER]:  %s[0x%04x] have no MsgProp. L%d`
  - `0x01129815` `N7CamUser28SequenceSetSilentShutterModeE`
  - `0x0112983E` `[CAMUSER]: SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`

### `.data.rel.ro` pointer-table neighborhoods

#### slots `0x01346520`; window `0x013464E0`–`0x01346564`
- `0x013464E0` raw=`0x0115EE02` reloc=23 → `MSGID_SET_TOUCH_SHUTTER_MODE_CMD`
- `0x013464E4` raw=`0x0115EE23` reloc=23 → `MSGID_SET_TOUCH_SHUTTER_MODE_CMP`
- `0x013464E8` raw=`0x0115EE44` reloc=23 → `MSGID_SET_REMOTE_MODE_CMD`
- `0x013464EC` raw=`0x0115EE5E` reloc=23 → `MSGID_SET_REMOTE_MODE_CMP`
- `0x013464F0` raw=`0x0115EE78` reloc=23 → `MSGID_SET_ZOOM_DRIVE_ASSIGN_CMD`
- `0x013464F4` raw=`0x0115EE98` reloc=23 → `MSGID_SET_ZOOM_DRIVE_ASSIGN_CMP`
- `0x013464F8` raw=`0x0115EEB8` reloc=23 → `MSGID_SET_ZOOM_DRIVE_SPEED_CMD`
- `0x013464FC` raw=`0x0115EED7` reloc=23 → `MSGID_SET_ZOOM_DRIVE_SPEED_CMP`
- `0x01346500` raw=`0x0115EEF6` reloc=23 → `MSGID_SET_VIEW_ANGLE_CMD`
- `0x01346504` raw=`0x0115EF0F` reloc=23 → `MSGID_SET_VIEW_ANGLE_CMP`
- `0x01346508` raw=`0x01021D12` reloc=23 → `MSGID_SET_GAIN_UP_LONGFLASH_CMD`
- `0x0134650C` raw=`0x0115EF28` reloc=23 → `MSGID_SET_GAIN_UP_LONGFLASH_CMP`
- `0x01346510` raw=`0x0115EF48` reloc=23 → `MSGID_SET_IRIS_DIAL_CMD`
- `0x01346514` raw=`0x0115EF60` reloc=23 → `MSGID_SET_IRIS_DIAL_CMP`
- `0x01346518` raw=`0x0115EF78` reloc=23 → `MSGID_SET_STILL_EE_FRAME_RATE_MODE_CMD`
- `0x0134651C` raw=`0x0115EF9F` reloc=23 → `MSGID_SET_STILL_EE_FRAME_RATE_MODE_CMP`
- `0x01346520` raw=`0x0115EFC6` reloc=23 → `MSGID_SET_SILENT_SHUTTER_MODE_CMD` **[anchor]**
- `0x01346524` raw=`0x0115EFE8` reloc=23 → `MSGID_SET_SILENT_SHUTTER_MODE_CMP`
- `0x01346528` raw=`0x0115F00A` reloc=23 → `MSGID_SET_HYPER_GAIN_MODE_CMD`
- `0x0134652C` raw=`0x0115F028` reloc=23 → `MSGID_SET_HYPER_GAIN_MODE_CMP`
- `0x01346530` raw=`0x0115F046` reloc=23 → `MSGID_SET_AF_AREA_POINT_CMD`
- `0x01346534` raw=`0x0115F062` reloc=23 → `MSGID_SET_AF_AREA_POINT_CMP`
- `0x01346538` raw=`0x0115F07E` reloc=23 → `MSGID_SET_STILL_AF_SENSIBILITY_CMD`
- `0x0134653C` raw=`0x0115F0A1` reloc=23 → `MSGID_SET_STILL_AF_SENSIBILITY_CMP`
- `0x01346540` raw=`0x0115F0C4` reloc=23 → `MSGID_SET_PUSH_AUTO_FOCUS_MODE_CMD`
- `0x01346544` raw=`0x0115F0E7` reloc=23 → `MSGID_SET_PUSH_AUTO_FOCUS_MODE_CMP`
- `0x01346548` raw=`0x0115F10A` reloc=23 → `MSGID_SET_STEPZOOM_MODE_CMD`
- `0x0134654C` raw=`0x0115F126` reloc=23 → `MSGID_SET_STEPZOOM_MODE_CMP`
- `0x01346550` raw=`0x0115F142` reloc=23 → `MSGID_SET_PRE_AF_CMD`
- `0x01346554` raw=`0x0115F157` reloc=23 → `MSGID_SET_PRE_AF_CMP`
- `0x01346558` raw=`0x0115F16C` reloc=23 → `MSGID_SET_SIRCS_REMOTE_CONTROLL_CMD`
- `0x0134655C` raw=`0x0115F190` reloc=23 → `MSGID_SET_SIRCS_REMOTE_CONTROLL_CMP`
- `0x01346560` raw=`0x0115F1B4` reloc=23 → `MSGID_SET_FOCUS_INFINITY_CMD`

#### slots `0x01349030`; window `0x01348FF0`–`0x01349074`
- `0x01348FF0` raw=`0x01153D2E` reloc=23 → `VALUEID_VIEW_ANGLE_MIDDLE`
- `0x01348FF4` raw=`0x01153D48` reloc=23 → `VALUEID_VIEW_ANGLE_NARROW`
- `0x01348FF8` raw=`0x01153D62` reloc=23 → `VALUEID_LENS_BARREL_STATUS_INVALID`
- `0x01348FFC` raw=`0x01153D85` reloc=23 → `VALUEID_LENS_BARREL_STATUS_NEUTRAL`
- `0x01349000` raw=`0x01153DA8` reloc=23 → `VALUEID_LENS_BARREL_STATUS_NORMAL`
- `0x01349004` raw=`0x01153DCA` reloc=23 → `VALUEID_LENS_BARREL_STATUS_MACRO`
- `0x01349008` raw=`0x01153DEB` reloc=23 → `VALUEID_GAIN_UP_LONGFLASH_OFF`
- `0x0134900C` raw=`0x01153E09` reloc=23 → `VALUEID_GAIN_UP_LONGFLASH_ON`
- `0x01349010` raw=`0x01153E26` reloc=23 → `VALUEID_IRIS_DIAL_DISABLE`
- `0x01349014` raw=`0x01153E40` reloc=23 → `VALUEID_IRIS_DIAL_ENABLE`
- `0x01349018` raw=`0x01153E59` reloc=23 → `VALUEID_IRIS_DIAL_BACKUP_DISABLE`
- `0x0134901C` raw=`0x01153E7A` reloc=23 → `VALUEID_IRIS_DIAL_BACKUP_ENABLE`
- `0x01349020` raw=`0x01153E9A` reloc=23 → `VALUEID_STILL_EE_FRATE_AUTO`
- `0x01349024` raw=`0x01153EB6` reloc=23 → `VALUEID_STILL_EE_FRATE_MAX`
- `0x01349028` raw=`0x01153ED1` reloc=23 → `VALUEID_FOCUS_MACRO_MAGNIFIER_PLUS`
- `0x0134902C` raw=`0x01153EF4` reloc=23 → `VALUEID_SILENT_SHUTTER_OFF`
- `0x01349030` raw=`0x01153F0F` reloc=23 → `VALUEID_SILENT_SHUTTER_ON` **[anchor]**
- `0x01349034` raw=`0x01153F29` reloc=23 → `VALUEID_HYPER_GAIN_OFF`
- `0x01349038` raw=`0x01153F40` reloc=23 → `VALUEID_HYPER_GAIN_ON`
- `0x0134903C` raw=`0x01153F56` reloc=23 → `VALUEID_MULTI_SHOT_NR_LEVEL_NORMAL`
- `0x01349040` raw=`0x01153F79` reloc=23 → `VALUEID_MULTI_SHOT_NR_LEVEL_HIGH`
- `0x01349044` raw=`0x01153F9A` reloc=23 → `VALUEID_FOCUS_AREA_EXPANDED_LOCAL`
- `0x01349048` raw=`0x01153FBC` reloc=23 → `VALUEID_BALANCE_PRIORITY`
- `0x0134904C` raw=`0x01153FD5` reloc=23 → `VALUEID_AF_AREA_POINT_CTRL_AUTO`
- `0x01349050` raw=`0x01153FF5` reloc=23 → `VALUEID_AF_AREA_POINT_CTRL_LV1`
- `0x01349054` raw=`0x01154014` reloc=23 → `VALUEID_AF_AREA_POINT_STATUS_LEVEL_0`
- `0x01349058` raw=`0x01154039` reloc=23 → `VALUEID_AF_AREA_POINT_STATUS_LEVEL_1`
- `0x0134905C` raw=`0x0115405E` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_1`
- `0x01349060` raw=`0x01154083` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_2`
- `0x01349064` raw=`0x011540A8` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_3`
- `0x01349068` raw=`0x011540CD` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_4`
- `0x0134906C` raw=`0x011540F2` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_5`
- `0x01349070` raw=`0x01154117` reloc=23 → `VALUEID_PUSH_AUTO_FOCUS_OFF`

#### slots `0x0134902C`; window `0x01348FEC`–`0x01349070`
- `0x01348FEC` raw=`0x01153D16` reloc=23 → `VALUEID_VIEW_ANGLE_WIDE`
- `0x01348FF0` raw=`0x01153D2E` reloc=23 → `VALUEID_VIEW_ANGLE_MIDDLE`
- `0x01348FF4` raw=`0x01153D48` reloc=23 → `VALUEID_VIEW_ANGLE_NARROW`
- `0x01348FF8` raw=`0x01153D62` reloc=23 → `VALUEID_LENS_BARREL_STATUS_INVALID`
- `0x01348FFC` raw=`0x01153D85` reloc=23 → `VALUEID_LENS_BARREL_STATUS_NEUTRAL`
- `0x01349000` raw=`0x01153DA8` reloc=23 → `VALUEID_LENS_BARREL_STATUS_NORMAL`
- `0x01349004` raw=`0x01153DCA` reloc=23 → `VALUEID_LENS_BARREL_STATUS_MACRO`
- `0x01349008` raw=`0x01153DEB` reloc=23 → `VALUEID_GAIN_UP_LONGFLASH_OFF`
- `0x0134900C` raw=`0x01153E09` reloc=23 → `VALUEID_GAIN_UP_LONGFLASH_ON`
- `0x01349010` raw=`0x01153E26` reloc=23 → `VALUEID_IRIS_DIAL_DISABLE`
- `0x01349014` raw=`0x01153E40` reloc=23 → `VALUEID_IRIS_DIAL_ENABLE`
- `0x01349018` raw=`0x01153E59` reloc=23 → `VALUEID_IRIS_DIAL_BACKUP_DISABLE`
- `0x0134901C` raw=`0x01153E7A` reloc=23 → `VALUEID_IRIS_DIAL_BACKUP_ENABLE`
- `0x01349020` raw=`0x01153E9A` reloc=23 → `VALUEID_STILL_EE_FRATE_AUTO`
- `0x01349024` raw=`0x01153EB6` reloc=23 → `VALUEID_STILL_EE_FRATE_MAX`
- `0x01349028` raw=`0x01153ED1` reloc=23 → `VALUEID_FOCUS_MACRO_MAGNIFIER_PLUS`
- `0x0134902C` raw=`0x01153EF4` reloc=23 → `VALUEID_SILENT_SHUTTER_OFF` **[anchor]**
- `0x01349030` raw=`0x01153F0F` reloc=23 → `VALUEID_SILENT_SHUTTER_ON`
- `0x01349034` raw=`0x01153F29` reloc=23 → `VALUEID_HYPER_GAIN_OFF`
- `0x01349038` raw=`0x01153F40` reloc=23 → `VALUEID_HYPER_GAIN_ON`
- `0x0134903C` raw=`0x01153F56` reloc=23 → `VALUEID_MULTI_SHOT_NR_LEVEL_NORMAL`
- `0x01349040` raw=`0x01153F79` reloc=23 → `VALUEID_MULTI_SHOT_NR_LEVEL_HIGH`
- `0x01349044` raw=`0x01153F9A` reloc=23 → `VALUEID_FOCUS_AREA_EXPANDED_LOCAL`
- `0x01349048` raw=`0x01153FBC` reloc=23 → `VALUEID_BALANCE_PRIORITY`
- `0x0134904C` raw=`0x01153FD5` reloc=23 → `VALUEID_AF_AREA_POINT_CTRL_AUTO`
- `0x01349050` raw=`0x01153FF5` reloc=23 → `VALUEID_AF_AREA_POINT_CTRL_LV1`
- `0x01349054` raw=`0x01154014` reloc=23 → `VALUEID_AF_AREA_POINT_STATUS_LEVEL_0`
- `0x01349058` raw=`0x01154039` reloc=23 → `VALUEID_AF_AREA_POINT_STATUS_LEVEL_1`
- `0x0134905C` raw=`0x0115405E` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_1`
- `0x01349060` raw=`0x01154083` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_2`
- `0x01349064` raw=`0x011540A8` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_3`
- `0x01349068` raw=`0x011540CD` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_4`
- `0x0134906C` raw=`0x011540F2` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_5`

#### slots `0x01347C1C`; window `0x01347BDC`–`0x01347C60`
- `0x01347BDC` raw=`0x0115B189` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE`
- `0x01347BE0` raw=`0x01027463` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_SET`
- `0x01347BE4` raw=`0x0102748E` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_ACT`
- `0x01347BE8` raw=`0x0115B1A8` reloc=23 → `PARAMID_IRIS_DIAL_NO`
- `0x01347BEC` raw=`0x0115B1BD` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE`
- `0x01347BF0` raw=`0x0115B1D6` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP`
- `0x01347BF4` raw=`0x0115B1EF` reloc=23 → `PARAMID_IRIS_DIAL_NO_SET`
- `0x01347BF8` raw=`0x0115B208` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_SET`
- `0x01347BFC` raw=`0x0115B225` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_SET`
- `0x01347C00` raw=`0x0115B242` reloc=23 → `PARAMID_IRIS_DIAL_NO_ACT`
- `0x01347C04` raw=`0x0115B25B` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_ACT`
- `0x01347C08` raw=`0x0115B278` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_ACT`
- `0x01347C0C` raw=`0x0115B295` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE`
- `0x01347C10` raw=`0x010274E7` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x01347C14` raw=`0x0102751D` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x01347C18` raw=`0x0115B2B6` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE`
- `0x01347C1C` raw=`0x01027575` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_SET` **[anchor]**
- `0x01347C20` raw=`0x010275CB` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_ACT`
- `0x01347C24` raw=`0x0115B2D2` reloc=23 → `PARAMID_HYPER_GAIN_MODE`
- `0x01347C28` raw=`0x0115B2EA` reloc=23 → `PARAMID_HYPER_GAIN_MODE_SET`
- `0x01347C2C` raw=`0x0115B306` reloc=23 → `PARAMID_HYPER_GAIN_MODE_ACT`
- `0x01347C30` raw=`0x0115B322` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL`
- `0x01347C34` raw=`0x0115B33E` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_SET`
- `0x01347C38` raw=`0x0115B35E` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_ACT`
- `0x01347C3C` raw=`0x0115B37E` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM`
- `0x01347C40` raw=`0x0115B39E` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_SET`
- `0x01347C44` raw=`0x0115B3C2` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_ACT`
- `0x01347C48` raw=`0x0115B3E6` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL`
- `0x01347C4C` raw=`0x0115B401` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_SET`
- `0x01347C50` raw=`0x0115B420` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_ACT`
- `0x01347C54` raw=`0x0115B43F` reloc=23 → `PARAMID_AF_AREA_POINT_STATUS`
- `0x01347C58` raw=`0x0115B45C` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY`
- `0x01347C5C` raw=`0x0115B479` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY_SET`

#### slots `0x01347C20`; window `0x01347BE0`–`0x01347C64`
- `0x01347BE0` raw=`0x01027463` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_SET`
- `0x01347BE4` raw=`0x0102748E` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_ACT`
- `0x01347BE8` raw=`0x0115B1A8` reloc=23 → `PARAMID_IRIS_DIAL_NO`
- `0x01347BEC` raw=`0x0115B1BD` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE`
- `0x01347BF0` raw=`0x0115B1D6` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP`
- `0x01347BF4` raw=`0x0115B1EF` reloc=23 → `PARAMID_IRIS_DIAL_NO_SET`
- `0x01347BF8` raw=`0x0115B208` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_SET`
- `0x01347BFC` raw=`0x0115B225` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_SET`
- `0x01347C00` raw=`0x0115B242` reloc=23 → `PARAMID_IRIS_DIAL_NO_ACT`
- `0x01347C04` raw=`0x0115B25B` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_ACT`
- `0x01347C08` raw=`0x0115B278` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_ACT`
- `0x01347C0C` raw=`0x0115B295` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE`
- `0x01347C10` raw=`0x010274E7` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x01347C14` raw=`0x0102751D` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x01347C18` raw=`0x0115B2B6` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE`
- `0x01347C1C` raw=`0x01027575` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x01347C20` raw=`0x010275CB` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_ACT` **[anchor]**
- `0x01347C24` raw=`0x0115B2D2` reloc=23 → `PARAMID_HYPER_GAIN_MODE`
- `0x01347C28` raw=`0x0115B2EA` reloc=23 → `PARAMID_HYPER_GAIN_MODE_SET`
- `0x01347C2C` raw=`0x0115B306` reloc=23 → `PARAMID_HYPER_GAIN_MODE_ACT`
- `0x01347C30` raw=`0x0115B322` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL`
- `0x01347C34` raw=`0x0115B33E` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_SET`
- `0x01347C38` raw=`0x0115B35E` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_ACT`
- `0x01347C3C` raw=`0x0115B37E` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM`
- `0x01347C40` raw=`0x0115B39E` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_SET`
- `0x01347C44` raw=`0x0115B3C2` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_ACT`
- `0x01347C48` raw=`0x0115B3E6` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL`
- `0x01347C4C` raw=`0x0115B401` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_SET`
- `0x01347C50` raw=`0x0115B420` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_ACT`
- `0x01347C54` raw=`0x0115B43F` reloc=23 → `PARAMID_AF_AREA_POINT_STATUS`
- `0x01347C58` raw=`0x0115B45C` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY`
- `0x01347C5C` raw=`0x0115B479` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY_SET`
- `0x01347C60` raw=`0x0115B49A` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY_ACT`

#### slots `0x01347C18`; window `0x01347BD8`–`0x01347C5C`
- `0x01347BD8` raw=`0x0115B16E` reloc=23 → `PARAMID_LENS_BARREL_STATUS`
- `0x01347BDC` raw=`0x0115B189` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE`
- `0x01347BE0` raw=`0x01027463` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_SET`
- `0x01347BE4` raw=`0x0102748E` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_ACT`
- `0x01347BE8` raw=`0x0115B1A8` reloc=23 → `PARAMID_IRIS_DIAL_NO`
- `0x01347BEC` raw=`0x0115B1BD` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE`
- `0x01347BF0` raw=`0x0115B1D6` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP`
- `0x01347BF4` raw=`0x0115B1EF` reloc=23 → `PARAMID_IRIS_DIAL_NO_SET`
- `0x01347BF8` raw=`0x0115B208` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_SET`
- `0x01347BFC` raw=`0x0115B225` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_SET`
- `0x01347C00` raw=`0x0115B242` reloc=23 → `PARAMID_IRIS_DIAL_NO_ACT`
- `0x01347C04` raw=`0x0115B25B` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_ACT`
- `0x01347C08` raw=`0x0115B278` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_ACT`
- `0x01347C0C` raw=`0x0115B295` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE`
- `0x01347C10` raw=`0x010274E7` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x01347C14` raw=`0x0102751D` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x01347C18` raw=`0x0115B2B6` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE` **[anchor]**
- `0x01347C1C` raw=`0x01027575` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x01347C20` raw=`0x010275CB` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_ACT`
- `0x01347C24` raw=`0x0115B2D2` reloc=23 → `PARAMID_HYPER_GAIN_MODE`
- `0x01347C28` raw=`0x0115B2EA` reloc=23 → `PARAMID_HYPER_GAIN_MODE_SET`
- `0x01347C2C` raw=`0x0115B306` reloc=23 → `PARAMID_HYPER_GAIN_MODE_ACT`
- `0x01347C30` raw=`0x0115B322` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL`
- `0x01347C34` raw=`0x0115B33E` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_SET`
- `0x01347C38` raw=`0x0115B35E` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_ACT`
- `0x01347C3C` raw=`0x0115B37E` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM`
- `0x01347C40` raw=`0x0115B39E` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_SET`
- `0x01347C44` raw=`0x0115B3C2` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_ACT`
- `0x01347C48` raw=`0x0115B3E6` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL`
- `0x01347C4C` raw=`0x0115B401` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_SET`
- `0x01347C50` raw=`0x0115B420` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_ACT`
- `0x01347C54` raw=`0x0115B43F` reloc=23 → `PARAMID_AF_AREA_POINT_STATUS`
- `0x01347C58` raw=`0x0115B45C` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY`

#### slots `0x013D0704`; window `0x013D06C4`–`0x013D0748`
- `0x013D06CC` raw=`0x013D06D8` reloc=23
- `0x013D06D0` raw=`0x00CBBB5D` reloc=23
- `0x013D06D4` raw=`0x00CBBB65` reloc=23
- `0x013D06D8` raw=`0x00000008` reloc=2
- `0x013D06DC` raw=`0x01129392` reloc=23 → `N7CamUser12CamModeEORecE`
- `0x013D06E0` raw=`0x013CFEB8` reloc=23
- `0x013D06EC` raw=`0x013D0700` reloc=23
- `0x013D06F0` raw=`0x00CBC64D` reloc=23
- `0x013D06F4` raw=`0x00CBC671` reloc=23
- `0x013D06F8` raw=`0x00CBC645` reloc=23
- `0x013D06FC` raw=`0x00CBC63D` reloc=23
- `0x013D0700` raw=`0x00000008` reloc=2
- `0x013D0704` raw=`0x01129815` reloc=23 → `N7CamUser28SequenceSetSilentShutterModeE` **[anchor]**
- `0x013D0708` raw=`0x013D2488` reloc=23
- `0x013D0714` raw=`0x013D0730` reloc=23
- `0x013D0718` raw=`0x00CBCAA1` reloc=23
- `0x013D071C` raw=`0x00CBCB11` reloc=23
- `0x013D0720` raw=`0x00CBD607` reloc=23
- `0x013D0724` raw=`0x00CBD425` reloc=23
- `0x013D0728` raw=`0x00CBC9ED` reloc=23
- `0x013D0730` raw=`0x00000008` reloc=2
- `0x013D0734` raw=`0x01129939` reloc=23 → `N7CamUser19FinalStateSetCommonE`
- `0x013D073C` raw=`0x00000001` reloc=None
- `0x013D0740` raw=`0x013CCC98` reloc=23

### Executable-section candidate references

Capstone was run with skip-data enabled in both ARM and Thumb modes; the two modes deliberately over-approximate mixed-mode code and require instruction-context validation.

- `.init:thumb` valid instructions=4; skipped data units=0; bytes=10
- `.init:arm` valid instructions=1; skipped data units=1; bytes=10
- `.plt:thumb` valid instructions=17,438; skipped data units=685; bytes=41,236
- `.plt:arm` valid instructions=10,309; skipped data units=0; bytes=41,236
- `.text:thumb` valid instructions=5,272,884; skipped data units=12,349; bytes=13,651,056
- `.text:arm` valid instructions=2,486,890; skipped data units=925,874; bytes=13,651,056
- `.fini:thumb` valid instructions=3; skipped data units=0; bytes=6
- `.fini:arm` valid instructions=1; skipped data units=0; bytes=6

- No direct literal/ADR/MOVW-MOVT candidate was recovered by the corrected sweep. Computed or indirect references remain possible.

### Matching symbol names

- No matching ELF symbol names.

## A7S libObj.so

- Path: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7S\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libObj.so`
- Size: `16,184,848`
- SHA-256: `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`
- ELF entry: `0x000E5FF0`
- String anchors: 11; generic matches: 14; focused method/diagnostic matches: 7
- Relocation-backed pointer-table windows: 7

### Focus strings and cross-references

- `SequenceSetSilentShutterMode` at `0x00CE4490` (file `0x00CE4490`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
- `MSGID_SET_SILENT_SHUTTER_MODE_CMD` at `0x00D1FF87` (file `0x00D1FF87`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}
- `VALUEID_SILENT_SHUTTER_ON` at `0x00D14187` (file `0x00D14187`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}
- `VALUEID_SILENT_SHUTTER_OFF` at `0x00D1416C` (file `0x00D1416C`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x00C342CE` (file `0x00C342CE`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x00C342F6` (file `0x00C342F6`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x00C34324` (file `0x00C34324`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x00C3434C` (file `0x00C3434C`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x00CCE164` (file `0x00CCE164`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x00CCE1BA` (file `0x00CCE1BA`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
- `PARAMID_SILENT_SHUTTER_MODE` at `0x00D1BA6C` (file `0x00D1BA6C`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}
- `SetSilentShutterModeForLiro NON SUPPORTED MsgID` at `0x00CCE107` (file `0x00CCE107`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x00CCE067` `! PARAMID_AF_AREA_POINT_CTRL UNKNOWN[0x%04x] #########`
  - `0x00CCE09E` `CamMsgConv) ######## ERROR !!!! PARAMID_AF_AREA_POINT_CTRL is NULL #########`
  - `0x00CCE0EB` `CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
  - `0x00CCE144` `CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`
- `PARAMID_SILENT_SHUTTER_MODE UNKNOWN` at `0x00CCE164` (file `0x00CCE164`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x00CCE0C4` `D_AF_AREA_POINT_CTRL is NULL #########`
  - `0x00CCE0EB` `CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
  - `0x00CCE144` `CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`
  - `0x00CCE19A` `CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE is NULL #########`
- `PARAMID_SILENT_SHUTTER_MODE is NULL` at `0x00CCE1BA` (file `0x00CCE1BA`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x00CCE11A` `eForLiro NON SUPPORTED MsgID[0x%04x]#####`
  - `0x00CCE144` `CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`
  - `0x00CCE19A` `CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE is NULL #########`
  - `0x00CCE1E8` `CamMsgConv) ##### ERROR!!!  SetHyperGainModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
- `pvt_SetSilentShutterMode` at `0x00C303D5` (file `0x00C303D5`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x00C30335` `Invalid ParamList PARAMID_DATA_FE_LOCK`
  - `0x00C3035C` `FELNoPrm`
  - `0x00C30365` `TShut`
  - `0x00C3036B` `pvt_SetGainUpLongflash`
  - `0x00C30382` `Invalid target`
  - `0x00C30391` `LongFObj`
  - `0x00C3039A` `LongF`
  - `0x00C303A0` `Issued DefObjCamera::MSGID_SET_GAIN_UP_LONGFLASH_CMD`
  - `0x00C303D5` `pvt_SetSilentShutterMode`
  - `0x00C303EE` `Invalid Parameter`
  - `0x00C30400` `ErrSilnt`
  - `0x00C30409` `pvt_SetMotionShotMode`
  - `0x00C3041F` `ErrMShot`
  - `0x00C30428` `pvt_SetMotionShotResult`
  - `0x00C30440` `m_MotionShotResult.m_Result`
- `pvt_ActionSetSilentShutterMode` at `0x00C31666` (file `0x00C31666`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x00C315C6` `MID_DATA_SELF_TIMER_WITH_DRIVE_MODE`
  - `0x00C315EA` `SelfTimerSet`
  - `0x00C315F7` `SelfMode`
  - `0x00C31600` `pvt_ActionSetTouchShutterMode`
  - `0x00C3161E` `pvt_ActionSetGainUpLongflash`
  - `0x00C3163B` `SEeFrame`
  - `0x00C31644` `pvt_ActionSetStillEeFrameRateMode`
  - `0x00C31666` `pvt_ActionSetSilentShutterMode`
  - `0x00C31685` `pvt_ActionSetMotionShotMode`
  - `0x00C316A1` `pvt_ActionGpSet`
  - `0x00C316B1` `SetInitE `
  - `0x00C316BD` `pvt_ActionObjectHotshoeLancStrobeCmp`
  - `0x00C316E2` `Invalid Param(PARAMID_COMP_RESULT`
- `pvt_SetInit_SilentShutterMode` at `0x00C2E047` (file `0x00C2E047`, section `.rodata`); pointer refs={'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}
  - `0x00C2DFA7` `STLREC`
  - `0x00C2DFAE` `LiveView`
  - `0x00C2DFB7` `AutoReview`
  - `0x00C2DFC2` `Swing`
  - `0x00C2DFC8` `NRProcess`
  - `0x00C2DFD2` `NRCap`
  - `0x00C2DFD8` `pvt_SetInit_MotionShotMode`
  - `0x00C2DFF3` `Invalid ParamList PARAMID_DATA_MOTION_SHOT_MODE`
  - `0x00C2E023` `Invalid Motion Shot modelval`
  - `0x00C2E040` `Motion`
  - `0x00C2E047` `pvt_SetInit_SilentShutterMode`
  - `0x00C2E065` `Invalid ParamList PARAMID_DATA_SILENT_SHUTTER_MODE`
  - `0x00C2E098` `Invalid Silent Shutter modelval`
  - `0x00C2E0B8` `Silent`
  - `0x00C2E0BF` `pvt_SetInit_GainUpLongflash`
- `N7CamUser28SequenceSetSilentShutterModeE` at `0x00CE4485` (file `0x00CE4485`, section `.rodata`); pointer refs={'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}
  - `0x00CE43E5` `k) p_value_struct[0x%04x] p_valid_struct[0x%04x] L%d.`
  - `0x00CE441B` `GetObjMsgFromSetInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
  - `0x00CE4464` ` %s[0x%04x] have no MsgProp. L%d`
  - `0x00CE4485` `N7CamUser28SequenceSetSilentShutterModeE`
  - `0x00CE44AE` `SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`
  - `0x00CE44E7` `FinalStateSetCommon) CmpTransition() is not implementation.`

### `.data.rel.ro` pointer-table neighborhoods

#### slots `0x00EAFEBC`; window `0x00EAFE7C`–`0x00EAFF00`
- `0x00EAFE7C` raw=`0x00D1FDC3` reloc=23 → `MSGID_SET_TOUCH_SHUTTER_MODE_CMD`
- `0x00EAFE80` raw=`0x00D1FDE4` reloc=23 → `MSGID_SET_TOUCH_SHUTTER_MODE_CMP`
- `0x00EAFE84` raw=`0x00D1FE05` reloc=23 → `MSGID_SET_REMOTE_MODE_CMD`
- `0x00EAFE88` raw=`0x00D1FE1F` reloc=23 → `MSGID_SET_REMOTE_MODE_CMP`
- `0x00EAFE8C` raw=`0x00D1FE39` reloc=23 → `MSGID_SET_ZOOM_DRIVE_ASSIGN_CMD`
- `0x00EAFE90` raw=`0x00D1FE59` reloc=23 → `MSGID_SET_ZOOM_DRIVE_ASSIGN_CMP`
- `0x00EAFE94` raw=`0x00D1FE79` reloc=23 → `MSGID_SET_ZOOM_DRIVE_SPEED_CMD`
- `0x00EAFE98` raw=`0x00D1FE98` reloc=23 → `MSGID_SET_ZOOM_DRIVE_SPEED_CMP`
- `0x00EAFE9C` raw=`0x00D1FEB7` reloc=23 → `MSGID_SET_VIEW_ANGLE_CMD`
- `0x00EAFEA0` raw=`0x00D1FED0` reloc=23 → `MSGID_SET_VIEW_ANGLE_CMP`
- `0x00EAFEA4` raw=`0x00C303B5` reloc=23 → `MSGID_SET_GAIN_UP_LONGFLASH_CMD`
- `0x00EAFEA8` raw=`0x00D1FEE9` reloc=23 → `MSGID_SET_GAIN_UP_LONGFLASH_CMP`
- `0x00EAFEAC` raw=`0x00D1FF09` reloc=23 → `MSGID_SET_IRIS_DIAL_CMD`
- `0x00EAFEB0` raw=`0x00D1FF21` reloc=23 → `MSGID_SET_IRIS_DIAL_CMP`
- `0x00EAFEB4` raw=`0x00D1FF39` reloc=23 → `MSGID_SET_STILL_EE_FRAME_RATE_MODE_CMD`
- `0x00EAFEB8` raw=`0x00D1FF60` reloc=23 → `MSGID_SET_STILL_EE_FRAME_RATE_MODE_CMP`
- `0x00EAFEBC` raw=`0x00D1FF87` reloc=23 → `MSGID_SET_SILENT_SHUTTER_MODE_CMD` **[anchor]**
- `0x00EAFEC0` raw=`0x00D1FFA9` reloc=23 → `MSGID_SET_SILENT_SHUTTER_MODE_CMP`
- `0x00EAFEC4` raw=`0x00D1FFCB` reloc=23 → `MSGID_SET_HYPER_GAIN_MODE_CMD`
- `0x00EAFEC8` raw=`0x00D1FFE9` reloc=23 → `MSGID_SET_HYPER_GAIN_MODE_CMP`
- `0x00EAFECC` raw=`0x00D20007` reloc=23 → `MSGID_SET_AF_AREA_POINT_CMD`
- `0x00EAFED0` raw=`0x00D20023` reloc=23 → `MSGID_SET_AF_AREA_POINT_CMP`
- `0x00EAFED4` raw=`0x00D2003F` reloc=23 → `MSGID_SET_STILL_AF_SENSIBILITY_CMD`
- `0x00EAFED8` raw=`0x00D20062` reloc=23 → `MSGID_SET_STILL_AF_SENSIBILITY_CMP`
- `0x00EAFEDC` raw=`0x00D20085` reloc=23 → `MSGID_SET_PUSH_AUTO_FOCUS_MODE_CMD`
- `0x00EAFEE0` raw=`0x00D200A8` reloc=23 → `MSGID_SET_PUSH_AUTO_FOCUS_MODE_CMP`
- `0x00EAFEE4` raw=`0x00D200CB` reloc=23 → `MSGID_SET_STEPZOOM_MODE_CMD`
- `0x00EAFEE8` raw=`0x00D200E7` reloc=23 → `MSGID_SET_STEPZOOM_MODE_CMP`
- `0x00EAFEEC` raw=`0x00D20103` reloc=23 → `MSGID_SET_PRE_AF_CMD`
- `0x00EAFEF0` raw=`0x00D20118` reloc=23 → `MSGID_SET_PRE_AF_CMP`
- `0x00EAFEF4` raw=`0x00D2012D` reloc=23 → `MSGID_SET_SIRCS_REMOTE_CONTROLL_CMD`
- `0x00EAFEF8` raw=`0x00D20151` reloc=23 → `MSGID_SET_SIRCS_REMOTE_CONTROLL_CMP`
- `0x00EAFEFC` raw=`0x00D20175` reloc=23 → `MSGID_SET_FOCUS_INFINITY_CMD`

#### slots `0x00EB2B4C`; window `0x00EB2B0C`–`0x00EB2B90`
- `0x00EB2B0C` raw=`0x00D13FA6` reloc=23 → `VALUEID_VIEW_ANGLE_MIDDLE`
- `0x00EB2B10` raw=`0x00D13FC0` reloc=23 → `VALUEID_VIEW_ANGLE_NARROW`
- `0x00EB2B14` raw=`0x00D13FDA` reloc=23 → `VALUEID_LENS_BARREL_STATUS_INVALID`
- `0x00EB2B18` raw=`0x00D13FFD` reloc=23 → `VALUEID_LENS_BARREL_STATUS_NEUTRAL`
- `0x00EB2B1C` raw=`0x00D14020` reloc=23 → `VALUEID_LENS_BARREL_STATUS_NORMAL`
- `0x00EB2B20` raw=`0x00D14042` reloc=23 → `VALUEID_LENS_BARREL_STATUS_MACRO`
- `0x00EB2B24` raw=`0x00D14063` reloc=23 → `VALUEID_GAIN_UP_LONGFLASH_OFF`
- `0x00EB2B28` raw=`0x00D14081` reloc=23 → `VALUEID_GAIN_UP_LONGFLASH_ON`
- `0x00EB2B2C` raw=`0x00D1409E` reloc=23 → `VALUEID_IRIS_DIAL_DISABLE`
- `0x00EB2B30` raw=`0x00D140B8` reloc=23 → `VALUEID_IRIS_DIAL_ENABLE`
- `0x00EB2B34` raw=`0x00D140D1` reloc=23 → `VALUEID_IRIS_DIAL_BACKUP_DISABLE`
- `0x00EB2B38` raw=`0x00D140F2` reloc=23 → `VALUEID_IRIS_DIAL_BACKUP_ENABLE`
- `0x00EB2B3C` raw=`0x00D14112` reloc=23 → `VALUEID_STILL_EE_FRATE_AUTO`
- `0x00EB2B40` raw=`0x00D1412E` reloc=23 → `VALUEID_STILL_EE_FRATE_MAX`
- `0x00EB2B44` raw=`0x00D14149` reloc=23 → `VALUEID_FOCUS_MACRO_MAGNIFIER_PLUS`
- `0x00EB2B48` raw=`0x00D1416C` reloc=23 → `VALUEID_SILENT_SHUTTER_OFF`
- `0x00EB2B4C` raw=`0x00D14187` reloc=23 → `VALUEID_SILENT_SHUTTER_ON` **[anchor]**
- `0x00EB2B50` raw=`0x00D141A1` reloc=23 → `VALUEID_HYPER_GAIN_OFF`
- `0x00EB2B54` raw=`0x00D141B8` reloc=23 → `VALUEID_HYPER_GAIN_ON`
- `0x00EB2B58` raw=`0x00D141CE` reloc=23 → `VALUEID_MULTI_SHOT_NR_LEVEL_NORMAL`
- `0x00EB2B5C` raw=`0x00D141F1` reloc=23 → `VALUEID_MULTI_SHOT_NR_LEVEL_HIGH`
- `0x00EB2B60` raw=`0x00D14212` reloc=23 → `VALUEID_FOCUS_AREA_EXPANDED_LOCAL`
- `0x00EB2B64` raw=`0x00D14234` reloc=23 → `VALUEID_BALANCE_PRIORITY`
- `0x00EB2B68` raw=`0x00D1424D` reloc=23 → `VALUEID_AF_AREA_POINT_CTRL_AUTO`
- `0x00EB2B6C` raw=`0x00D1426D` reloc=23 → `VALUEID_AF_AREA_POINT_CTRL_LV1`
- `0x00EB2B70` raw=`0x00D1428C` reloc=23 → `VALUEID_AF_AREA_POINT_STATUS_LEVEL_0`
- `0x00EB2B74` raw=`0x00D142B1` reloc=23 → `VALUEID_AF_AREA_POINT_STATUS_LEVEL_1`
- `0x00EB2B78` raw=`0x00D142D6` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_1`
- `0x00EB2B7C` raw=`0x00D142FB` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_2`
- `0x00EB2B80` raw=`0x00D14320` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_3`
- `0x00EB2B84` raw=`0x00D14345` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_4`
- `0x00EB2B88` raw=`0x00D1436A` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_5`
- `0x00EB2B8C` raw=`0x00D1438F` reloc=23 → `VALUEID_PUSH_AUTO_FOCUS_OFF`

#### slots `0x00EB2B48`; window `0x00EB2B08`–`0x00EB2B8C`
- `0x00EB2B08` raw=`0x00D13F8E` reloc=23 → `VALUEID_VIEW_ANGLE_WIDE`
- `0x00EB2B0C` raw=`0x00D13FA6` reloc=23 → `VALUEID_VIEW_ANGLE_MIDDLE`
- `0x00EB2B10` raw=`0x00D13FC0` reloc=23 → `VALUEID_VIEW_ANGLE_NARROW`
- `0x00EB2B14` raw=`0x00D13FDA` reloc=23 → `VALUEID_LENS_BARREL_STATUS_INVALID`
- `0x00EB2B18` raw=`0x00D13FFD` reloc=23 → `VALUEID_LENS_BARREL_STATUS_NEUTRAL`
- `0x00EB2B1C` raw=`0x00D14020` reloc=23 → `VALUEID_LENS_BARREL_STATUS_NORMAL`
- `0x00EB2B20` raw=`0x00D14042` reloc=23 → `VALUEID_LENS_BARREL_STATUS_MACRO`
- `0x00EB2B24` raw=`0x00D14063` reloc=23 → `VALUEID_GAIN_UP_LONGFLASH_OFF`
- `0x00EB2B28` raw=`0x00D14081` reloc=23 → `VALUEID_GAIN_UP_LONGFLASH_ON`
- `0x00EB2B2C` raw=`0x00D1409E` reloc=23 → `VALUEID_IRIS_DIAL_DISABLE`
- `0x00EB2B30` raw=`0x00D140B8` reloc=23 → `VALUEID_IRIS_DIAL_ENABLE`
- `0x00EB2B34` raw=`0x00D140D1` reloc=23 → `VALUEID_IRIS_DIAL_BACKUP_DISABLE`
- `0x00EB2B38` raw=`0x00D140F2` reloc=23 → `VALUEID_IRIS_DIAL_BACKUP_ENABLE`
- `0x00EB2B3C` raw=`0x00D14112` reloc=23 → `VALUEID_STILL_EE_FRATE_AUTO`
- `0x00EB2B40` raw=`0x00D1412E` reloc=23 → `VALUEID_STILL_EE_FRATE_MAX`
- `0x00EB2B44` raw=`0x00D14149` reloc=23 → `VALUEID_FOCUS_MACRO_MAGNIFIER_PLUS`
- `0x00EB2B48` raw=`0x00D1416C` reloc=23 → `VALUEID_SILENT_SHUTTER_OFF` **[anchor]**
- `0x00EB2B4C` raw=`0x00D14187` reloc=23 → `VALUEID_SILENT_SHUTTER_ON`
- `0x00EB2B50` raw=`0x00D141A1` reloc=23 → `VALUEID_HYPER_GAIN_OFF`
- `0x00EB2B54` raw=`0x00D141B8` reloc=23 → `VALUEID_HYPER_GAIN_ON`
- `0x00EB2B58` raw=`0x00D141CE` reloc=23 → `VALUEID_MULTI_SHOT_NR_LEVEL_NORMAL`
- `0x00EB2B5C` raw=`0x00D141F1` reloc=23 → `VALUEID_MULTI_SHOT_NR_LEVEL_HIGH`
- `0x00EB2B60` raw=`0x00D14212` reloc=23 → `VALUEID_FOCUS_AREA_EXPANDED_LOCAL`
- `0x00EB2B64` raw=`0x00D14234` reloc=23 → `VALUEID_BALANCE_PRIORITY`
- `0x00EB2B68` raw=`0x00D1424D` reloc=23 → `VALUEID_AF_AREA_POINT_CTRL_AUTO`
- `0x00EB2B6C` raw=`0x00D1426D` reloc=23 → `VALUEID_AF_AREA_POINT_CTRL_LV1`
- `0x00EB2B70` raw=`0x00D1428C` reloc=23 → `VALUEID_AF_AREA_POINT_STATUS_LEVEL_0`
- `0x00EB2B74` raw=`0x00D142B1` reloc=23 → `VALUEID_AF_AREA_POINT_STATUS_LEVEL_1`
- `0x00EB2B78` raw=`0x00D142D6` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_1`
- `0x00EB2B7C` raw=`0x00D142FB` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_2`
- `0x00EB2B80` raw=`0x00D14320` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_3`
- `0x00EB2B84` raw=`0x00D14345` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_4`
- `0x00EB2B88` raw=`0x00D1436A` reloc=23 → `VALUEID_STILL_AF_SENSIBILITY_LEVEL_5`

#### slots `0x00EB1624`; window `0x00EB15E4`–`0x00EB1668`
- `0x00EB15E4` raw=`0x00D1B93F` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE`
- `0x00EB15E8` raw=`0x00C341BC` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_SET`
- `0x00EB15EC` raw=`0x00C341E7` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_ACT`
- `0x00EB15F0` raw=`0x00D1B95E` reloc=23 → `PARAMID_IRIS_DIAL_NO`
- `0x00EB15F4` raw=`0x00D1B973` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE`
- `0x00EB15F8` raw=`0x00D1B98C` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP`
- `0x00EB15FC` raw=`0x00D1B9A5` reloc=23 → `PARAMID_IRIS_DIAL_NO_SET`
- `0x00EB1600` raw=`0x00D1B9BE` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_SET`
- `0x00EB1604` raw=`0x00D1B9DB` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_SET`
- `0x00EB1608` raw=`0x00D1B9F8` reloc=23 → `PARAMID_IRIS_DIAL_NO_ACT`
- `0x00EB160C` raw=`0x00D1BA11` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_ACT`
- `0x00EB1610` raw=`0x00D1BA2E` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_ACT`
- `0x00EB1614` raw=`0x00D1BA4B` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE`
- `0x00EB1618` raw=`0x00C34240` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x00EB161C` raw=`0x00C34276` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x00EB1620` raw=`0x00D1BA6C` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE`
- `0x00EB1624` raw=`0x00C342CE` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_SET` **[anchor]**
- `0x00EB1628` raw=`0x00C34324` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_ACT`
- `0x00EB162C` raw=`0x00D1BA88` reloc=23 → `PARAMID_HYPER_GAIN_MODE`
- `0x00EB1630` raw=`0x00D1BAA0` reloc=23 → `PARAMID_HYPER_GAIN_MODE_SET`
- `0x00EB1634` raw=`0x00D1BABC` reloc=23 → `PARAMID_HYPER_GAIN_MODE_ACT`
- `0x00EB1638` raw=`0x00D1BAD8` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL`
- `0x00EB163C` raw=`0x00D1BAF4` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_SET`
- `0x00EB1640` raw=`0x00D1BB14` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_ACT`
- `0x00EB1644` raw=`0x00D1BB34` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM`
- `0x00EB1648` raw=`0x00D1BB54` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_SET`
- `0x00EB164C` raw=`0x00D1BB78` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_ACT`
- `0x00EB1650` raw=`0x00D1BB9C` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL`
- `0x00EB1654` raw=`0x00D1BBB7` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_SET`
- `0x00EB1658` raw=`0x00D1BBD6` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_ACT`
- `0x00EB165C` raw=`0x00D1BBF5` reloc=23 → `PARAMID_AF_AREA_POINT_STATUS`
- `0x00EB1660` raw=`0x00D1BC12` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY`
- `0x00EB1664` raw=`0x00D1BC2F` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY_SET`

#### slots `0x00EB1628`; window `0x00EB15E8`–`0x00EB166C`
- `0x00EB15E8` raw=`0x00C341BC` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_SET`
- `0x00EB15EC` raw=`0x00C341E7` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_ACT`
- `0x00EB15F0` raw=`0x00D1B95E` reloc=23 → `PARAMID_IRIS_DIAL_NO`
- `0x00EB15F4` raw=`0x00D1B973` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE`
- `0x00EB15F8` raw=`0x00D1B98C` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP`
- `0x00EB15FC` raw=`0x00D1B9A5` reloc=23 → `PARAMID_IRIS_DIAL_NO_SET`
- `0x00EB1600` raw=`0x00D1B9BE` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_SET`
- `0x00EB1604` raw=`0x00D1B9DB` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_SET`
- `0x00EB1608` raw=`0x00D1B9F8` reloc=23 → `PARAMID_IRIS_DIAL_NO_ACT`
- `0x00EB160C` raw=`0x00D1BA11` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_ACT`
- `0x00EB1610` raw=`0x00D1BA2E` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_ACT`
- `0x00EB1614` raw=`0x00D1BA4B` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE`
- `0x00EB1618` raw=`0x00C34240` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x00EB161C` raw=`0x00C34276` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x00EB1620` raw=`0x00D1BA6C` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE`
- `0x00EB1624` raw=`0x00C342CE` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x00EB1628` raw=`0x00C34324` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_ACT` **[anchor]**
- `0x00EB162C` raw=`0x00D1BA88` reloc=23 → `PARAMID_HYPER_GAIN_MODE`
- `0x00EB1630` raw=`0x00D1BAA0` reloc=23 → `PARAMID_HYPER_GAIN_MODE_SET`
- `0x00EB1634` raw=`0x00D1BABC` reloc=23 → `PARAMID_HYPER_GAIN_MODE_ACT`
- `0x00EB1638` raw=`0x00D1BAD8` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL`
- `0x00EB163C` raw=`0x00D1BAF4` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_SET`
- `0x00EB1640` raw=`0x00D1BB14` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_ACT`
- `0x00EB1644` raw=`0x00D1BB34` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM`
- `0x00EB1648` raw=`0x00D1BB54` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_SET`
- `0x00EB164C` raw=`0x00D1BB78` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_ACT`
- `0x00EB1650` raw=`0x00D1BB9C` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL`
- `0x00EB1654` raw=`0x00D1BBB7` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_SET`
- `0x00EB1658` raw=`0x00D1BBD6` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_ACT`
- `0x00EB165C` raw=`0x00D1BBF5` reloc=23 → `PARAMID_AF_AREA_POINT_STATUS`
- `0x00EB1660` raw=`0x00D1BC12` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY`
- `0x00EB1664` raw=`0x00D1BC2F` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY_SET`
- `0x00EB1668` raw=`0x00D1BC50` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY_ACT`

#### slots `0x00EB1620`; window `0x00EB15E0`–`0x00EB1664`
- `0x00EB15E0` raw=`0x00D1B924` reloc=23 → `PARAMID_LENS_BARREL_STATUS`
- `0x00EB15E4` raw=`0x00D1B93F` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE`
- `0x00EB15E8` raw=`0x00C341BC` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_SET`
- `0x00EB15EC` raw=`0x00C341E7` reloc=23 → `PARAMID_GAIN_UP_LONGFLASH_MODE_ACT`
- `0x00EB15F0` raw=`0x00D1B95E` reloc=23 → `PARAMID_IRIS_DIAL_NO`
- `0x00EB15F4` raw=`0x00D1B973` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE`
- `0x00EB15F8` raw=`0x00D1B98C` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP`
- `0x00EB15FC` raw=`0x00D1B9A5` reloc=23 → `PARAMID_IRIS_DIAL_NO_SET`
- `0x00EB1600` raw=`0x00D1B9BE` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_SET`
- `0x00EB1604` raw=`0x00D1B9DB` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_SET`
- `0x00EB1608` raw=`0x00D1B9F8` reloc=23 → `PARAMID_IRIS_DIAL_NO_ACT`
- `0x00EB160C` raw=`0x00D1BA11` reloc=23 → `PARAMID_IRIS_DIAL_ENABLE_ACT`
- `0x00EB1610` raw=`0x00D1BA2E` reloc=23 → `PARAMID_IRIS_DIAL_BACKUP_ACT`
- `0x00EB1614` raw=`0x00D1BA4B` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE`
- `0x00EB1618` raw=`0x00C34240` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x00EB161C` raw=`0x00C34276` reloc=23 → `PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x00EB1620` raw=`0x00D1BA6C` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE` **[anchor]**
- `0x00EB1624` raw=`0x00C342CE` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x00EB1628` raw=`0x00C34324` reloc=23 → `PARAMID_SILENT_SHUTTER_MODE_ACT`
- `0x00EB162C` raw=`0x00D1BA88` reloc=23 → `PARAMID_HYPER_GAIN_MODE`
- `0x00EB1630` raw=`0x00D1BAA0` reloc=23 → `PARAMID_HYPER_GAIN_MODE_SET`
- `0x00EB1634` raw=`0x00D1BABC` reloc=23 → `PARAMID_HYPER_GAIN_MODE_ACT`
- `0x00EB1638` raw=`0x00D1BAD8` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL`
- `0x00EB163C` raw=`0x00D1BAF4` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_SET`
- `0x00EB1640` raw=`0x00D1BB14` reloc=23 → `PARAMID_MULTI_SHOT_NR_LEVEL_ACT`
- `0x00EB1644` raw=`0x00D1BB34` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM`
- `0x00EB1648` raw=`0x00D1BB54` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_SET`
- `0x00EB164C` raw=`0x00D1BB78` reloc=23 → `PARAMID_FOCUS_AREA_SEMIWIDE_NUM_ACT`
- `0x00EB1650` raw=`0x00D1BB9C` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL`
- `0x00EB1654` raw=`0x00D1BBB7` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_SET`
- `0x00EB1658` raw=`0x00D1BBD6` reloc=23 → `PARAMID_AF_AREA_POINT_CTRL_ACT`
- `0x00EB165C` raw=`0x00D1BBF5` reloc=23 → `PARAMID_AF_AREA_POINT_STATUS`
- `0x00EB1660` raw=`0x00D1BC12` reloc=23 → `PARAMID_STILL_AF_SENSIBILITY`

#### slots `0x00EEE774`; window `0x00EEE734`–`0x00EEE7B8`
- `0x00EEE73C` raw=`0x00EEE748` reloc=23
- `0x00EEE740` raw=`0x0093980D` reloc=23
- `0x00EEE744` raw=`0x00939815` reloc=23
- `0x00EEE748` raw=`0x00000008` reloc=2
- `0x00EEE74C` raw=`0x00CE40B2` reloc=23 → `N7CamUser12CamModeEORecE`
- `0x00EEE750` raw=`0x00EEDF00` reloc=23
- `0x00EEE75C` raw=`0x00EEE770` reloc=23
- `0x00EEE760` raw=`0x0093A041` reloc=23
- `0x00EEE764` raw=`0x0093A065` reloc=23
- `0x00EEE768` raw=`0x0093A039` reloc=23
- `0x00EEE76C` raw=`0x0093A031` reloc=23
- `0x00EEE770` raw=`0x00000008` reloc=2
- `0x00EEE774` raw=`0x00CE4485` reloc=23 → `N7CamUser28SequenceSetSilentShutterModeE` **[anchor]**
- `0x00EEE778` raw=`0x00EF05E0` reloc=23
- `0x00EEE784` raw=`0x00EEE7A0` reloc=23
- `0x00EEE788` raw=`0x0093A2F1` reloc=23
- `0x00EEE78C` raw=`0x0093A361` reloc=23
- `0x00EEE790` raw=`0x0093AE0F` reloc=23
- `0x00EEE794` raw=`0x0093AC2D` reloc=23
- `0x00EEE798` raw=`0x0093A251` reloc=23
- `0x00EEE7A0` raw=`0x00000008` reloc=2
- `0x00EEE7A4` raw=`0x00CE457D` reloc=23 → `N7CamUser19FinalStateSetCommonE`
- `0x00EEE7AC` raw=`0x00000001` reloc=None
- `0x00EEE7B0` raw=`0x00EEAC68` reloc=23

### Executable-section candidate references

Capstone was run with skip-data enabled in both ARM and Thumb modes; the two modes deliberately over-approximate mixed-mode code and require instruction-context validation.

- `.init:thumb` valid instructions=4; skipped data units=0; bytes=10
- `.init:arm` valid instructions=1; skipped data units=1; bytes=10
- `.plt:thumb` valid instructions=12,984; skipped data units=541; bytes=30,844
- `.plt:arm` valid instructions=7,711; skipped data units=0; bytes=30,844
- `.text:thumb` valid instructions=3,965,944; skipped data units=6,768; bytes=10,415,184
- `.text:arm` valid instructions=1,866,852; skipped data units=736,944; bytes=10,415,184
- `.fini:thumb` valid instructions=3; skipped data units=0; bytes=6
- `.fini:arm` valid instructions=1; skipped data units=0; bytes=6

- No direct literal/ADR/MOVW-MOVT candidate was recovered by the corrected sweep. Computed or indirect references remain possible.

### Matching symbol names

- No matching ELF symbol names.

## Limits

- ARM and Thumb scans are candidate-generation passes, not proof of actual instruction mode. `skipdata` guarantees the scan continues past undecodable bytes, but also means instruction-shaped data can produce false positives.
- Direct string references and pointer-slot address references do not prove invocation. Each useful candidate requires surrounding disassembly, control-flow validation, and preferably caller/dispatch tracing.
- The relocation-backed `.data.rel.ro` windows are reported as raw pointer neighborhoods; their exact C++/Qt data structure types are not assumed.
- The scan does not emulate dynamic relocations, C++ virtual dispatch, Qt runtime behavior, LIRO message execution, or sensor timing.
- No firmware or library bytes are modified; only metadata, pointers, and short instruction references are written to the report.
