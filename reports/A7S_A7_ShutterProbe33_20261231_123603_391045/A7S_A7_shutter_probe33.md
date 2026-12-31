# Probe 33 — capture-control candidate inventory

Read-only. Both libObj identities verified.

## A7
ELFs: 315; errors: 0
| Module | Strings | Symbols |
|---|---:|---:|
| `bin/adjstctl.elf` | 1 | 0 |
| `bin/orb-server` | 184 | 142 |
| `bin/sdmon.elf` | 26 | 0 |
| `lib/CautionConfig.so` | 206 | 204 |
| `lib/cmn_view_processDataMgr.so` | 66 | 62 |
| `lib/cmnFnWrapper.so` | 15 | 15 |
| `lib/cmnShiftShutterSpeed.so` | 11 | 9 |
| `lib/CmnShootingInfoLayoutMgr.so` | 4 | 4 |
| `lib/libInfraMediaCommon.so` | 1 | 0 |
| `lib/libInfraRemoteControlNet.so` | 21 | 3 |
| `lib/libInfraWebApi.so` | 44 | 12 |
| `lib/libObj.so` | 259 | 32 |
| `lib/libScalarDaemon.so` | 144 | 73 |
| `lib/libsencore.so` | 2 | 0 |
| `lib/viewUnified2.so` | 8 | 1 |
| `lib/viewUnified3.so` | 1 | 1 |
| `lib/viewUnified4.so` | 17 | 16 |
| `lib/viewUnified7.so` | 5 | 5 |
| `lib/wrapperFaceDetectionSmileShutter.so` | 15 | 13 |
| `lib/wrapperSettingUtil.so` | 1 | 1 |
| `lib/wrapperShutterSpeed.so` | 15 | 13 |
| `scenario/MPR_SCN_INSTALL_MAP_DEMOMOVIE.so` | 1 | 0 |
## A7S
ELFs: 322; errors: 0
| Module | Strings | Symbols |
|---|---:|---:|
| `bin/adjstctl.elf` | 1 | 0 |
| `bin/orb-server` | 186 | 142 |
| `bin/sdmon.elf` | 37 | 0 |
| `lib/CautionConfig.so` | 427 | 425 |
| `lib/cmn_view_processDataMgr.so` | 124 | 117 |
| `lib/cmnFnWrapper.so` | 5 | 5 |
| `lib/cmnShiftShutterSpeed.so` | 11 | 9 |
| `lib/CmnShootingInfoLayoutMgr.so` | 8 | 8 |
| `lib/libInfraMediaCommon.so` | 1 | 0 |
| `lib/libInfraRemoteControlNet.so` | 3 | 3 |
| `lib/libInfraWebApi.so` | 28 | 12 |
| `lib/libObj.so` | 207 | 0 |
| `lib/libScalarDaemon.so` | 121 | 77 |
| `lib/libsencore.so` | 2 | 0 |
| `lib/viewUnified2.so` | 69 | 35 |
| `lib/viewUnified3.so` | 1 | 1 |
| `lib/viewUnified4.so` | 18 | 17 |
| `lib/viewUnified7.so` | 5 | 5 |
| `lib/wrapperFaceDetectionSmileShutter.so` | 15 | 13 |
| `lib/wrapperSettingUtil.so` | 1 | 1 |
| `lib/wrapperShutterSpeed.so` | 15 | 13 |
| `scenario/MPR_SCN_INSTALL_MAP_DEMOMOVIE.so` | 1 | 0 |

## Limits
- String and symbol matches are candidates, not proven call edges or hardware support.
- Only extracted filesystem subtree is scanned; other firmware partitions remain unexamined.
