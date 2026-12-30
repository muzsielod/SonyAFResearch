# A7 / A7S Silent-Shutter Probe 16 — application-layer ELF/string trace

Generated: `2026-12-30T13:00:09.607232+00:00` UTC

Read-only static analysis. Both `libObj.so` files passed exact size and SHA-256 checks.

## Purpose

Determine whether the known Silent Shutter identifiers in A7/A7S `libObj.so` have direct ELF, relocation, pointer, or executable-code references that can lead from the setting sequence to command construction/dispatch. String presence alone is not treated as proof of invocation.

## A7 libObj.so

- Path: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libObj.so`
- Size: `21,420,748`
- SHA-256: `292483e6a66c58888c18e336ff1748b0a745b38212a5cb89f2c3f129fa1dfd1b`
- ELF type/machine: `3` / `40`
- ELF entry: `0x00199490`
- Sections: 26; program headers: 5

### String-hit summary

- Named anchor occurrences: **11**
- Generic SilentShutter occurrences: **14**
- Hits with raw absolute-pointer refs: **6**
- Exact executable xref candidates: **0**
- Matching symbol names: **0**

### String anchors and neighborhoods

#### `SequenceSetSilentShutterMode` at `0x01129820` (0x01129820, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x01129780` `_struct[0x%04x] L%d.`
- `0x01129795` `[CAMUSER]: GetObjMsgFromSetInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
- `0x011297E9` `[CAMUSER]:  %s[0x%04x] have no MsgProp. L%d`
- `0x01129815` `N7CamUser28SequenceSetSilentShutterModeE`
- `0x0112983E` `[CAMUSER]: SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`

#### `MSGID_SET_SILENT_SHUTTER_MODE_CMD` at `0x0115EFC6` (0x0115EFC6, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x0115EF28` `MSGID_SET_GAIN_UP_LONGFLASH_CMP`
- `0x0115EF48` `MSGID_SET_IRIS_DIAL_CMD`
- `0x0115EF60` `MSGID_SET_IRIS_DIAL_CMP`
- `0x0115EF78` `MSGID_SET_STILL_EE_FRAME_RATE_MODE_CMD`
- `0x0115EF9F` `MSGID_SET_STILL_EE_FRAME_RATE_MODE_CMP`
- `0x0115EFC6` `MSGID_SET_SILENT_SHUTTER_MODE_CMD`
- `0x0115EFE8` `MSGID_SET_SILENT_SHUTTER_MODE_CMP`
- `0x0115F00A` `MSGID_SET_HYPER_GAIN_MODE_CMD`
- `0x0115F028` `MSGID_SET_HYPER_GAIN_MODE_CMP`
- `0x0115F046` `MSGID_SET_AF_AREA_POINT_CMD`

#### `VALUEID_SILENT_SHUTTER_ON` at `0x01153F0F` (0x01153F0F, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x01153E6F` `UP_DISABLE`
- `0x01153E7A` `VALUEID_IRIS_DIAL_BACKUP_ENABLE`
- `0x01153E9A` `VALUEID_STILL_EE_FRATE_AUTO`
- `0x01153EB6` `VALUEID_STILL_EE_FRATE_MAX`
- `0x01153ED1` `VALUEID_FOCUS_MACRO_MAGNIFIER_PLUS`
- `0x01153EF4` `VALUEID_SILENT_SHUTTER_OFF`
- `0x01153F0F` `VALUEID_SILENT_SHUTTER_ON`
- `0x01153F29` `VALUEID_HYPER_GAIN_OFF`
- `0x01153F40` `VALUEID_HYPER_GAIN_ON`
- `0x01153F56` `VALUEID_MULTI_SHOT_NR_LEVEL_NORMAL`
- `0x01153F79` `VALUEID_MULTI_SHOT_NR_LEVEL_HIGH`

#### `VALUEID_SILENT_SHUTTER_OFF` at `0x01153EF4` (0x01153EF4, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x01153E54` `ABLE`
- `0x01153E59` `VALUEID_IRIS_DIAL_BACKUP_DISABLE`
- `0x01153E7A` `VALUEID_IRIS_DIAL_BACKUP_ENABLE`
- `0x01153E9A` `VALUEID_STILL_EE_FRATE_AUTO`
- `0x01153EB6` `VALUEID_STILL_EE_FRATE_MAX`
- `0x01153ED1` `VALUEID_FOCUS_MACRO_MAGNIFIER_PLUS`
- `0x01153EF4` `VALUEID_SILENT_SHUTTER_OFF`
- `0x01153F0F` `VALUEID_SILENT_SHUTTER_ON`
- `0x01153F29` `VALUEID_HYPER_GAIN_OFF`
- `0x01153F40` `VALUEID_HYPER_GAIN_ON`
- `0x01153F56` `VALUEID_MULTI_SHOT_NR_LEVEL_NORMAL`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x01027575` (0x01027575, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x010274D5` `odeCmpEvt`
- `0x010274DF` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x0102750C` `SEeNoSet`
- `0x01027515` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x01027542` `pvt_subActionObjectSilentShutterModeCmpEvt`
- `0x0102756D` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x01027595` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x010275C3` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x0102759D` (0x0102759D, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x010274FD` `_RATE_MODE_SET`
- `0x0102750C` `SEeNoSet`
- `0x01027515` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x01027542` `pvt_subActionObjectSilentShutterModeCmpEvt`
- `0x0102756D` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x01027595` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x010275C3` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`
- `0x010275EB` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT Value`
- `0x01027619` `Set Act ft`
- `0x01027624` `pvt_ActionGpCmp`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x010275CB` (0x010275CB, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x0102752B` `EE_FRAME_RATE_MODE_ACT`
- `0x01027542` `pvt_subActionObjectSilentShutterModeCmpEvt`
- `0x0102756D` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x01027595` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x010275C3` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`
- `0x010275EB` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT Value`
- `0x01027619` `Set Act ft`
- `0x01027624` `pvt_ActionGpCmp`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x010275F3` (0x010275F3, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x01027553` `ctSilentShutterModeCmpEvt`
- `0x0102756D` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x01027595` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x010275C3` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`
- `0x010275EB` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT Value`
- `0x01027619` `Set Act ft`
- `0x01027624` `pvt_ActionGpCmp`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x0111093F` (0x0111093F, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x0111089F` `s NULL #########`
- `0x011108B0` `[CAMUSER]: CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
- `0x01110914` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`
- `0x01110975` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE is NULL #########`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x011109A0` (0x011109A0, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x01110900` ` MsgID[0x%04x]#####`
- `0x01110914` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`
- `0x01110975` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE is NULL #########`
- `0x011109CE` `[CAMUSER]: CamMsgConv) ##### ERROR!!!  SetHyperGainModeForLiro NON SUPPORTED MsgID[0x%04x]#####`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x0115B2B6` (0x0115B2B6, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x0115B216` `IAL_ENABLE_SET`
- `0x0115B225` `PARAMID_IRIS_DIAL_BACKUP_SET`
- `0x0115B242` `PARAMID_IRIS_DIAL_NO_ACT`
- `0x0115B25B` `PARAMID_IRIS_DIAL_ENABLE_ACT`
- `0x0115B278` `PARAMID_IRIS_DIAL_BACKUP_ACT`
- `0x0115B295` `PARAMID_STILL_EE_FRAME_RATE_MODE`
- `0x0115B2B6` `PARAMID_SILENT_SHUTTER_MODE`
- `0x0115B2D2` `PARAMID_HYPER_GAIN_MODE`
- `0x0115B2EA` `PARAMID_HYPER_GAIN_MODE_SET`
- `0x0115B306` `PARAMID_HYPER_GAIN_MODE_ACT`
- `0x0115B322` `PARAMID_MULTI_SHOT_NR_LEVEL`

#### `SilentShutter` at `0x01021D39` (0x01021D39, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x01021C99` ` ParamList PARAMID_DATA_FE_LOCK`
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

#### `SilentShutter` at `0x0102331D` (0x0102331D, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x0102327D` `_TIMER_WITH_DRIVE_MODE`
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

#### `SilentShutter` at `0x01027555` (0x01027555, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x010274B5` `subActionObjectStillEeFrameRateModeCmpEvt`
- `0x010274DF` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x0102750C` `SEeNoSet`
- `0x01027515` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x01027542` `pvt_subActionObjectSilentShutterModeCmpEvt`
- `0x0102756D` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x01027595` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x010275C3` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`

#### `SilentShutter` at `0x0102A9E9` (0x0102A9E9, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x0102A949` `OCALTIME_SECOND`
- `0x0102A959` `pvt_subActionObjectMultiNrProcEvt`
- `0x0102A97B` `Invalid PARAMID_MULTI_NR_PROGRESS_POS`
- `0x0102A9A1` `Invalid PARAMID_MUTL_NR_PROGRESS_MAX`
- `0x0102A9C6` `MProcEvt`
- `0x0102A9FB` `Invalid ParamList PARAMID_DATA_SILENT_SHUTTER_MODE`
- `0x0102AA2E` `Invalid Silent Shutter modelval`
- `0x0102AA4E` `Silent`
- `0x0102AA55` `pvt_SetInit_GainUpLongflash`

#### `SilentShutter` at `0x011108DA` (0x011108DA, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x0111083A` `TRL UNKNOWN[0x%04x] #########`
- `0x01110858` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_AF_AREA_POINT_CTRL is NULL #########`
- `0x011108B0` `[CAMUSER]: CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
- `0x01110914` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`

#### `SilentShutter` at `0x0112982B` (0x0112982B, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x0112978B` `04x] L%d.`
- `0x01129795` `[CAMUSER]: GetObjMsgFromSetInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
- `0x011297E9` `[CAMUSER]:  %s[0x%04x] have no MsgProp. L%d`
- `0x01129815` `N7CamUser28SequenceSetSilentShutterModeE`
- `0x0112983E` `[CAMUSER]: SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`
- `0x01129882` `[CAMUSER]: FinalStateSetCommon) CmpTransition() is not implementation.`

#### `SilentShutter` at `0x0112984F` (0x0112984F, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x011297AF` `tInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
- `0x011297E9` `[CAMUSER]:  %s[0x%04x] have no MsgProp. L%d`
- `0x01129815` `N7CamUser28SequenceSetSilentShutterModeE`
- `0x0112983E` `[CAMUSER]: SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`
- `0x01129882` `[CAMUSER]: FinalStateSetCommon) CmpTransition() is not implementation.`

#### `SilentShutterMode` at `0x01021D39` (0x01021D39, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x01021C99` ` ParamList PARAMID_DATA_FE_LOCK`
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

#### `SilentShutterMode` at `0x0102331D` (0x0102331D, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x0102327D` `_TIMER_WITH_DRIVE_MODE`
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

#### `SilentShutterMode` at `0x01027555` (0x01027555, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x010274B5` `subActionObjectStillEeFrameRateModeCmpEvt`
- `0x010274DF` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x0102750C` `SEeNoSet`
- `0x01027515` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x01027542` `pvt_subActionObjectSilentShutterModeCmpEvt`
- `0x0102756D` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x01027595` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x010275C3` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`

#### `SilentShutterMode` at `0x0102A9E9` (0x0102A9E9, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x0102A949` `OCALTIME_SECOND`
- `0x0102A959` `pvt_subActionObjectMultiNrProcEvt`
- `0x0102A97B` `Invalid PARAMID_MULTI_NR_PROGRESS_POS`
- `0x0102A9A1` `Invalid PARAMID_MUTL_NR_PROGRESS_MAX`
- `0x0102A9C6` `MProcEvt`
- `0x0102A9FB` `Invalid ParamList PARAMID_DATA_SILENT_SHUTTER_MODE`
- `0x0102AA2E` `Invalid Silent Shutter modelval`
- `0x0102AA4E` `Silent`
- `0x0102AA55` `pvt_SetInit_GainUpLongflash`

#### `SilentShutterMode` at `0x011108DA` (0x011108DA, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x0111083A` `TRL UNKNOWN[0x%04x] #########`
- `0x01110858` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_AF_AREA_POINT_CTRL is NULL #########`
- `0x011108B0` `[CAMUSER]: CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
- `0x01110914` `[CAMUSER]: CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`

#### `SilentShutterMode` at `0x0112982B` (0x0112982B, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x0112978B` `04x] L%d.`
- `0x01129795` `[CAMUSER]: GetObjMsgFromSetInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
- `0x011297E9` `[CAMUSER]:  %s[0x%04x] have no MsgProp. L%d`
- `0x01129815` `N7CamUser28SequenceSetSilentShutterModeE`
- `0x0112983E` `[CAMUSER]: SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`
- `0x01129882` `[CAMUSER]: FinalStateSetCommon) CmpTransition() is not implementation.`

#### `SilentShutterMode` at `0x0112984F` (0x0112984F, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x011297AF` `tInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
- `0x011297E9` `[CAMUSER]:  %s[0x%04x] have no MsgProp. L%d`
- `0x01129815` `N7CamUser28SequenceSetSilentShutterModeE`
- `0x0112983E` `[CAMUSER]: SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`
- `0x01129882` `[CAMUSER]: FinalStateSetCommon) CmpTransition() is not implementation.`

### Executable-section xref candidates

- No direct literal/ADR code-reference candidates were recovered by this bounded scan.

### Matching symbol names

- No matching ELF symbol names.

### Relevant section inventory

- `.dynsym` type=11 flags=0x2 VA=0x00004DE4 file=0x00004DE4 size=69488
- `.dynstr` type=3 flags=0x2 VA=0x00015D54 file=0x00015D54 size=186618
- `.rel.dyn` type=9 flags=0x2 VA=0x0004587C file=0x0004587C size=1324952
- `.rel.plt` type=9 flags=0x2 VA=0x00189014 file=0x00189014 size=25432
- `.init` type=1 flags=0x6 VA=0x0018F36C file=0x0018F36C size=10
- `.plt` type=1 flags=0x6 VA=0x0018F378 file=0x0018F378 size=41236
- `.text` type=1 flags=0x6 VA=0x00199490 file=0x00199490 size=13651056
- `.fini` type=1 flags=0x6 VA=0x00E9E100 file=0x00E9E100 size=6
- `.rodata` type=1 flags=0x2 VA=0x00E9E108 file=0x00E9E108 size=3181861
- `.data.rel.ro` type=1 flags=0x3 VA=0x013342F8 file=0x0132C2F8 size=688632
- `.data` type=1 flags=0x3 VA=0x013E9428 file=0x013E1428 size=573760
- `.shstrtab` type=3 flags=0x0 VA=0x00000000 file=0x0146D5DA size=223

## A7S libObj.so

- Path: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7S\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libObj.so`
- Size: `16,184,848`
- SHA-256: `084d4c3a2a7730c919c5059e1caeb0551b52ccb653f5c4fb945358727a2c4f65`
- ELF type/machine: `3` / `40`
- ELF entry: `0x000E5FF0`
- Sections: 26; program headers: 5

### String-hit summary

- Named anchor occurrences: **11**
- Generic SilentShutter occurrences: **14**
- Hits with raw absolute-pointer refs: **6**
- Exact executable xref candidates: **0**
- Matching symbol names: **0**

### String anchors and neighborhoods

#### `SequenceSetSilentShutterMode` at `0x00CE4490` (0x00CE4490, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00CE43F0` `struct[0x%04x] p_valid_struct[0x%04x] L%d.`
- `0x00CE441B` `GetObjMsgFromSetInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
- `0x00CE4464` ` %s[0x%04x] have no MsgProp. L%d`
- `0x00CE4485` `N7CamUser28SequenceSetSilentShutterModeE`
- `0x00CE44AE` `SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`
- `0x00CE44E7` `FinalStateSetCommon) CmpTransition() is not implementation.`

#### `MSGID_SET_SILENT_SHUTTER_MODE_CMD` at `0x00D1FF87` (0x00D1FF87, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x00D1FEE9` `MSGID_SET_GAIN_UP_LONGFLASH_CMP`
- `0x00D1FF09` `MSGID_SET_IRIS_DIAL_CMD`
- `0x00D1FF21` `MSGID_SET_IRIS_DIAL_CMP`
- `0x00D1FF39` `MSGID_SET_STILL_EE_FRAME_RATE_MODE_CMD`
- `0x00D1FF60` `MSGID_SET_STILL_EE_FRAME_RATE_MODE_CMP`
- `0x00D1FF87` `MSGID_SET_SILENT_SHUTTER_MODE_CMD`
- `0x00D1FFA9` `MSGID_SET_SILENT_SHUTTER_MODE_CMP`
- `0x00D1FFCB` `MSGID_SET_HYPER_GAIN_MODE_CMD`
- `0x00D1FFE9` `MSGID_SET_HYPER_GAIN_MODE_CMP`
- `0x00D20007` `MSGID_SET_AF_AREA_POINT_CMD`

#### `VALUEID_SILENT_SHUTTER_ON` at `0x00D14187` (0x00D14187, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 1, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x00D140E7` `UP_DISABLE`
- `0x00D140F2` `VALUEID_IRIS_DIAL_BACKUP_ENABLE`
- `0x00D14112` `VALUEID_STILL_EE_FRATE_AUTO`
- `0x00D1412E` `VALUEID_STILL_EE_FRATE_MAX`
- `0x00D14149` `VALUEID_FOCUS_MACRO_MAGNIFIER_PLUS`
- `0x00D1416C` `VALUEID_SILENT_SHUTTER_OFF`
- `0x00D14187` `VALUEID_SILENT_SHUTTER_ON`
- `0x00D141A1` `VALUEID_HYPER_GAIN_OFF`
- `0x00D141B8` `VALUEID_HYPER_GAIN_ON`
- `0x00D141CE` `VALUEID_MULTI_SHOT_NR_LEVEL_NORMAL`
- `0x00D141F1` `VALUEID_MULTI_SHOT_NR_LEVEL_HIGH`

#### `VALUEID_SILENT_SHUTTER_OFF` at `0x00D1416C` (0x00D1416C, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x00D140CC` `ABLE`
- `0x00D140D1` `VALUEID_IRIS_DIAL_BACKUP_DISABLE`
- `0x00D140F2` `VALUEID_IRIS_DIAL_BACKUP_ENABLE`
- `0x00D14112` `VALUEID_STILL_EE_FRATE_AUTO`
- `0x00D1412E` `VALUEID_STILL_EE_FRATE_MAX`
- `0x00D14149` `VALUEID_FOCUS_MACRO_MAGNIFIER_PLUS`
- `0x00D1416C` `VALUEID_SILENT_SHUTTER_OFF`
- `0x00D14187` `VALUEID_SILENT_SHUTTER_ON`
- `0x00D141A1` `VALUEID_HYPER_GAIN_OFF`
- `0x00D141B8` `VALUEID_HYPER_GAIN_ON`
- `0x00D141CE` `VALUEID_MULTI_SHOT_NR_LEVEL_NORMAL`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x00C342CE` (0x00C342CE, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x00C3422E` `odeCmpEvt`
- `0x00C34238` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x00C34265` `SEeNoSet`
- `0x00C3426E` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x00C3429B` `pvt_subActionObjectSilentShutterModeCmpEvt`
- `0x00C342C6` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x00C342EE` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x00C3431C` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x00C342F6` (0x00C342F6, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00C34256` `_RATE_MODE_SET`
- `0x00C34265` `SEeNoSet`
- `0x00C3426E` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x00C3429B` `pvt_subActionObjectSilentShutterModeCmpEvt`
- `0x00C342C6` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x00C342EE` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x00C3431C` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`
- `0x00C34344` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT Value`
- `0x00C34372` `Set Act ft`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x00C34324` (0x00C34324, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x00C34284` `EE_FRAME_RATE_MODE_ACT`
- `0x00C3429B` `pvt_subActionObjectSilentShutterModeCmpEvt`
- `0x00C342C6` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x00C342EE` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x00C3431C` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`
- `0x00C34344` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT Value`
- `0x00C34372` `Set Act ft`
- `0x00C3437D` `pvt_subActionObjectMotionShotModeCmpEvt`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x00C3434C` (0x00C3434C, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00C342AC` `ctSilentShutterModeCmpEvt`
- `0x00C342C6` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x00C342EE` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x00C3431C` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`
- `0x00C34344` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT Value`
- `0x00C34372` `Set Act ft`
- `0x00C3437D` `pvt_subActionObjectMotionShotModeCmpEvt`
- `0x00C343A5` `Invalid PARAMID_MOTION_SHOT_MODE_SET`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x00CCE164` (0x00CCE164, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00CCE0C4` `D_AF_AREA_POINT_CTRL is NULL #########`
- `0x00CCE0EB` `CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
- `0x00CCE144` `CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`
- `0x00CCE19A` `CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE is NULL #########`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x00CCE1BA` (0x00CCE1BA, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00CCE11A` `eForLiro NON SUPPORTED MsgID[0x%04x]#####`
- `0x00CCE144` `CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`
- `0x00CCE19A` `CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE is NULL #########`
- `0x00CCE1E8` `CamMsgConv) ##### ERROR!!!  SetHyperGainModeForLiro NON SUPPORTED MsgID[0x%04x]#####`

#### `PARAMID_SILENT_SHUTTER_MODE` at `0x00D1BA6C` (0x00D1BA6C, section `.rodata`)

Raw pointer refs: `{'raw_va': 1, 'raw_thumb_va': 0, 'raw_file_offset': 1, 'relocations': 1}`

Nearby strings:
- `0x00D1B9CC` `IAL_ENABLE_SET`
- `0x00D1B9DB` `PARAMID_IRIS_DIAL_BACKUP_SET`
- `0x00D1B9F8` `PARAMID_IRIS_DIAL_NO_ACT`
- `0x00D1BA11` `PARAMID_IRIS_DIAL_ENABLE_ACT`
- `0x00D1BA2E` `PARAMID_IRIS_DIAL_BACKUP_ACT`
- `0x00D1BA4B` `PARAMID_STILL_EE_FRAME_RATE_MODE`
- `0x00D1BA6C` `PARAMID_SILENT_SHUTTER_MODE`
- `0x00D1BA88` `PARAMID_HYPER_GAIN_MODE`
- `0x00D1BAA0` `PARAMID_HYPER_GAIN_MODE_SET`
- `0x00D1BABC` `PARAMID_HYPER_GAIN_MODE_ACT`
- `0x00D1BAD8` `PARAMID_MULTI_SHOT_NR_LEVEL`

#### `SilentShutter` at `0x00C2E053` (0x00C2E053, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00C2DFB3` `iew`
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

#### `SilentShutter` at `0x00C303DC` (0x00C303DC, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00C3033C` ` ParamList PARAMID_DATA_FE_LOCK`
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
- `0x00C3045C` `pvt_ActionSetStillDateCodeAdd`

#### `SilentShutter` at `0x00C31673` (0x00C31673, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00C315D3` `_TIMER_WITH_DRIVE_MODE`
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

#### `SilentShutter` at `0x00C342AE` (0x00C342AE, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00C3420E` `subActionObjectStillEeFrameRateModeCmpEvt`
- `0x00C34238` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x00C34265` `SEeNoSet`
- `0x00C3426E` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x00C3429B` `pvt_subActionObjectSilentShutterModeCmpEvt`
- `0x00C342C6` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x00C342EE` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x00C3431C` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`

#### `SilentShutter` at `0x00CCE10A` (0x00CCE10A, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00CCE06A` `ARAMID_AF_AREA_POINT_CTRL UNKNOWN[0x%04x] #########`
- `0x00CCE09E` `CamMsgConv) ######## ERROR !!!! PARAMID_AF_AREA_POINT_CTRL is NULL #########`
- `0x00CCE0EB` `CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
- `0x00CCE144` `CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`

#### `SilentShutter` at `0x00CE449B` (0x00CE449B, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00CE43FB` `4x] p_valid_struct[0x%04x] L%d.`
- `0x00CE441B` `GetObjMsgFromSetInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
- `0x00CE4464` ` %s[0x%04x] have no MsgProp. L%d`
- `0x00CE4485` `N7CamUser28SequenceSetSilentShutterModeE`
- `0x00CE44AE` `SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`
- `0x00CE44E7` `FinalStateSetCommon) CmpTransition() is not implementation.`

#### `SilentShutter` at `0x00CE44B4` (0x00CE44B4, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00CE4414` `] L%d.`
- `0x00CE441B` `GetObjMsgFromSetInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
- `0x00CE4464` ` %s[0x%04x] have no MsgProp. L%d`
- `0x00CE4485` `N7CamUser28SequenceSetSilentShutterModeE`
- `0x00CE44AE` `SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`
- `0x00CE44E7` `FinalStateSetCommon) CmpTransition() is not implementation.`
- `0x00CE4523` `FinalStateSetCommon) %s:mp_CurrentCmd is NULL`

#### `SilentShutterMode` at `0x00C2E053` (0x00C2E053, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00C2DFB3` `iew`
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

#### `SilentShutterMode` at `0x00C303DC` (0x00C303DC, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00C3033C` ` ParamList PARAMID_DATA_FE_LOCK`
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
- `0x00C3045C` `pvt_ActionSetStillDateCodeAdd`

#### `SilentShutterMode` at `0x00C31673` (0x00C31673, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00C315D3` `_TIMER_WITH_DRIVE_MODE`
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

#### `SilentShutterMode` at `0x00C342AE` (0x00C342AE, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00C3420E` `subActionObjectStillEeFrameRateModeCmpEvt`
- `0x00C34238` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_SET`
- `0x00C34265` `SEeNoSet`
- `0x00C3426E` `Invalid PARAMID_STILL_EE_FRAME_RATE_MODE_ACT`
- `0x00C3429B` `pvt_subActionObjectSilentShutterModeCmpEvt`
- `0x00C342C6` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET`
- `0x00C342EE` `Invalid PARAMID_SILENT_SHUTTER_MODE_SET Value`
- `0x00C3431C` `Invalid PARAMID_SILENT_SHUTTER_MODE_ACT`

#### `SilentShutterMode` at `0x00CCE10A` (0x00CCE10A, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00CCE06A` `ARAMID_AF_AREA_POINT_CTRL UNKNOWN[0x%04x] #########`
- `0x00CCE09E` `CamMsgConv) ######## ERROR !!!! PARAMID_AF_AREA_POINT_CTRL is NULL #########`
- `0x00CCE0EB` `CamMsgConv) ##### ERROR!!!  SetSilentShutterModeForLiro NON SUPPORTED MsgID[0x%04x]#####`
- `0x00CCE144` `CamMsgConv) ######## ERROR !!!! PARAMID_SILENT_SHUTTER_MODE UNKNOWN[0x%04x] #########`

#### `SilentShutterMode` at `0x00CE449B` (0x00CE449B, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00CE43FB` `4x] p_valid_struct[0x%04x] L%d.`
- `0x00CE441B` `GetObjMsgFromSetInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
- `0x00CE4464` ` %s[0x%04x] have no MsgProp. L%d`
- `0x00CE4485` `N7CamUser28SequenceSetSilentShutterModeE`
- `0x00CE44AE` `SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`
- `0x00CE44E7` `FinalStateSetCommon) CmpTransition() is not implementation.`

#### `SilentShutterMode` at `0x00CE44B4` (0x00CE44B4, section `.rodata`)

Raw pointer refs: `{'raw_va': 0, 'raw_thumb_va': 0, 'raw_file_offset': 0, 'relocations': 0}`

Nearby strings:
- `0x00CE4414` `] L%d.`
- `0x00CE441B` `GetObjMsgFromSetInitStract) p_in_value_struct[0x%04x] p_msg[0x%04x] L%d.`
- `0x00CE4464` ` %s[0x%04x] have no MsgProp. L%d`
- `0x00CE4485` `N7CamUser28SequenceSetSilentShutterModeE`
- `0x00CE44AE` `SeqSetSilentShutterMode) ##### [%d] SEND MSG ERROR #####`
- `0x00CE44E7` `FinalStateSetCommon) CmpTransition() is not implementation.`
- `0x00CE4523` `FinalStateSetCommon) %s:mp_CurrentCmd is NULL`

### Executable-section xref candidates

- No direct literal/ADR code-reference candidates were recovered by this bounded scan.

### Matching symbol names

- No matching ELF symbol names.

### Relevant section inventory

- `.dynsym` type=11 flags=0x2 VA=0x000035A0 file=0x000035A0 size=58400
- `.dynstr` type=3 flags=0x2 VA=0x000119C0 file=0x000119C0 size=146030
- `.rel.dyn` type=9 flags=0x2 VA=0x000370F4 file=0x000370F4 size=666184
- `.rel.plt` type=9 flags=0x2 VA=0x000D9B3C file=0x000D9B3C size=19496
- `.init` type=1 flags=0x6 VA=0x000DE764 file=0x000DE764 size=10
- `.plt` type=1 flags=0x6 VA=0x000DE770 file=0x000DE770 size=30844
- `.text` type=1 flags=0x6 VA=0x000E5FF0 file=0x000E5FF0 size=10415184
- `.fini` type=1 flags=0x6 VA=0x00AD4C40 file=0x00AD4C40 size=6
- `.rodata` type=1 flags=0x2 VA=0x00AD4C48 file=0x00AD4C48 size=2674542
- `.data.rel.ro` type=1 flags=0x3 VA=0x00E9F738 file=0x00E97738 size=374888
- `.data` type=1 flags=0x3 VA=0x00F039E0 file=0x00EFB9E0 size=472736
- `.shstrtab` type=3 flags=0x0 VA=0x00000000 file=0x00F6F120 size=223

## Comparative interpretation

Compare whether the same identifiers, string-table neighborhoods, relocation patterns, and code xrefs exist in both models. Shared strings support common application-layer implementation but do not alone prove that the original A7 emits the LIRO `0x40E3` command. A defensible application path requires a reference chain from the string/metaobject or message factory to the command constructor/dispatch, then a link to the A7 handler.

## Limits

- ELF string references may be stored as offsets or indirect Qt metaobject tables rather than absolute pointers; raw-pointer absence is not proof of no reference.
- Executable sections are decoded in both ARM and Thumb modes; instruction-shaped data and mixed-mode false positives can occur. Only exact references to known string VAs are reported.
- The scan does not emulate relocation, dynamic loading, C++ virtual dispatch, Qt signal/slot runtime behavior, or LIRO message execution.
- No source code, proprietary payload bytes, or firmware images are modified. The report stores small metadata/disassembly findings, not a copy of the libraries.
