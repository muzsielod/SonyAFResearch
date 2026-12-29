# Sony A7 / A7 II cross-library model/event resolver

Read-only ARM ELF inspection. Firmware is not modified or executed.

## Purpose

Find the implementation (if present in the extracted shared objects) of the issuer-side model-name helper imported by libScalarDaemon, and compare the exact focus callback descriptor object names across firmware versions.

## Summary

```json
{
  "a7_libraries_with_relevant_symbols_or_objects": 2,
  "a7ii_libraries_with_relevant_symbols_or_objects": 2,
  "a7_focus_object_instances": 9,
  "a7ii_focus_object_instances": 12,
  "shared_focus_object_names": 9,
  "a7_only_focus_object_names": [],
  "a7ii_only_focus_object_names": [
    "_ZN12SCALARDAEMON33CameraEventFocusPositionEventListE",
    "_ZN12SCALARDAEMON33CameraEventTrackingFocusParamListE",
    "_ZN12SCALARDAEMON37CameraEventTrackingFocusInfoEventListE"
  ],
  "issuer_model_name_definitions_a7": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE",
      "defined": true,
      "section_index": "10",
      "value": "0x000E6031",
      "size": 12,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "issuer_model_name_definitions_a7ii": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE",
      "defined": true,
      "section_index": "10",
      "value": "0x001345C9",
      "size": 12,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ]
}
```

## Cross-library model/event symbols

```json
{
  "a7_definitions": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE",
      "defined": true,
      "section_index": "10",
      "value": "0x000E6031",
      "size": 12,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    },
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE",
      "defined": true,
      "section_index": "10",
      "value": "0x000E6D6D",
      "size": 276,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    },
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdENS_9SYS_MODELEm",
      "defined": true,
      "section_index": "10",
      "value": "0x000D66CD",
      "size": 20,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    },
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList",
      "defined": true,
      "section_index": "10",
      "value": "0x000E5EA1",
      "size": 244,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    },
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE",
      "defined": true,
      "section_index": "10",
      "value": "0x000E9F61",
      "size": 324,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    },
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm",
      "defined": true,
      "section_index": "10",
      "value": "0x000D6695",
      "size": 56,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "a7_imports": [],
  "a7ii_definitions": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList",
      "defined": true,
      "section_index": "10",
      "value": "0x0013440D",
      "size": 124,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    },
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE",
      "defined": true,
      "section_index": "10",
      "value": "0x001351B1",
      "size": 280,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    },
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdENS_9SYS_MODELEm",
      "defined": true,
      "section_index": "10",
      "value": "0x00124111",
      "size": 20,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    },
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE",
      "defined": true,
      "section_index": "10",
      "value": "0x001345C9",
      "size": 12,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    },
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm",
      "defined": true,
      "section_index": "10",
      "value": "0x001240ED",
      "size": 36,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    },
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE",
      "defined": true,
      "section_index": "10",
      "value": "0x00139355",
      "size": 480,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "a7ii_imports": []
}
```

## Focus callback object inventory difference

```json
[
  {
    "name": "_ZN12SCALARDAEMON25CameraEventFocusParamListE",
    "a7_count": 1,
    "a7ii_count": 1,
    "a7_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON25CameraEventFocusParamListE",
        "address": "0x001D20FC",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON25CameraEventFocusParamListE",
        "address": "0x001F5B50",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "shared"
  },
  {
    "name": "_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE",
    "a7_count": 1,
    "a7ii_count": 1,
    "a7_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE",
        "address": "0x001D2008",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE",
        "address": "0x001F5A0C",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "shared"
  },
  {
    "name": "_ZN12SCALARDAEMON29CameraEventFocusModeEventListE",
    "a7_count": 1,
    "a7ii_count": 1,
    "a7_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON29CameraEventFocusModeEventListE",
        "address": "0x001D1FA4",
        "size": 8,
        "section_index": "21",
        "defined": true
      }
    ],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON29CameraEventFocusModeEventListE",
        "address": "0x001F598C",
        "size": 8,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "shared"
  },
  {
    "name": "_ZN12SCALARDAEMON30CameraEventFocusStartParamListE",
    "a7_count": 1,
    "a7ii_count": 1,
    "a7_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON30CameraEventFocusStartParamListE",
        "address": "0x001D21CC",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON30CameraEventFocusStartParamListE",
        "address": "0x001F5C60",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "shared"
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE",
    "a7_count": 1,
    "a7ii_count": 1,
    "a7_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE",
        "address": "0x001D21B8",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE",
        "address": "0x001F5C4C",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "shared"
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE",
    "a7_count": 1,
    "a7ii_count": 1,
    "a7_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE",
        "address": "0x001D1FAC",
        "size": 8,
        "section_index": "21",
        "defined": true
      }
    ],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE",
        "address": "0x001F599C",
        "size": 8,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "shared"
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE",
    "a7_count": 1,
    "a7ii_count": 1,
    "a7_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE",
        "address": "0x001D219C",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE",
        "address": "0x001F5C30",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "shared"
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE",
    "a7_count": 1,
    "a7ii_count": 1,
    "a7_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE",
        "address": "0x001D202C",
        "size": 44,
        "section_index": "21",
        "defined": true
      }
    ],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE",
        "address": "0x001F5A40",
        "size": 52,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "shared"
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusPositionEventListE",
    "a7_count": 0,
    "a7ii_count": 1,
    "a7_locations": [],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON33CameraEventFocusPositionEventListE",
        "address": "0x001F58F0",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "A7II-only"
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventTrackingFocusParamListE",
    "a7_count": 0,
    "a7ii_count": 1,
    "a7_locations": [],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON33CameraEventTrackingFocusParamListE",
        "address": "0x001F5B1C",
        "size": 8,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "A7II-only"
  },
  {
    "name": "_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE",
    "a7_count": 1,
    "a7ii_count": 1,
    "a7_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE",
        "address": "0x001D2124",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE",
        "address": "0x001F5B90",
        "size": 12,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "shared"
  },
  {
    "name": "_ZN12SCALARDAEMON37CameraEventTrackingFocusInfoEventListE",
    "a7_count": 0,
    "a7ii_count": 1,
    "a7_locations": [],
    "a7ii_locations": [
      {
        "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
        "name": "_ZN12SCALARDAEMON37CameraEventTrackingFocusInfoEventListE",
        "address": "0x001F59B4",
        "size": 16,
        "section_index": "21",
        "defined": true
      }
    ],
    "status": "A7II-only"
  }
]
```

## Matching libraries and details

### A7

Shared objects scanned: `446`; matching libraries: `2`; errors: `1`.

#### `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libObj.so`

Model namespace strings:
```json
[
  {
    "address": "0x00FB8B61",
    "section": ".rodata",
    "value": "model/SCALAR_CAMERA"
  },
  {
    "address": "0x00F8CF79",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH"
  },
  {
    "address": "0x00FB8B67",
    "section": ".rodata",
    "value": "SCALAR_CAMERA"
  },
  {
    "address": "0x0101AAE8",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_FACE_DETECTION_NOTIFY"
  },
  {
    "address": "0x0101AB30",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: transId=0x%08x result=0x%x"
  },
  {
    "address": "0x0101AB6D",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_PARAMETERS_START"
  },
  {
    "address": "0x0101ABB0",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_PARAMETERS_END"
  },
  {
    "address": "0x0101ABF1",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: transId=0x%08x result=0x%x inhFactor=%d"
  },
  {
    "address": "0x0101AC3B",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_WB_LOCK"
  },
  {
    "address": "0x0101AC71",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_BRACKET_AF"
  },
  {
    "address": "0x0101ACAA",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_NOTIFY_FACE_DETECTION"
  },
  {
    "address": "0x0101ACEA",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: result=0x%x dataSize=%d"
  },
  {
    "address": "0x0101AD24",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_PREVIEW_PATH"
  },
  {
    "address": "0x0101AD63",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: transId=0x%08x result=0x%x previewPath=0x%x frameNumMax=%d"
  },
  {
    "address": "0x0101ADC0",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_GET_PREVIEW_INFO"
  },
  {
    "address": "0x0101ADFF",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: transId=0x%08x result=0x%x version=0x%04x"
  },
  {
    "address": "0x0101AE4B",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: ticket[%d]=0x%08x"
  },
  {
    "address": "0x0101AE7F",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_GET_PREVIEW_BUFFERING_FRAME"
  },
  {
    "address": "0x0101AEC9",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_PREVIEW_BUFFERING"
  },
  {
    "address": "0x0101AF0D",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_GET_PREVIEW_SA_ANALIZED_DATA"
  },
  {
    "address": "0x0101AF58",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_PREVIEW_SA_ANALIZED_NOTIFY"
  },
  {
    "address": "0x0101AFA5",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_NOTIFY_PREVIEW_SA_ANALIZED"
  },
  {
    "address": "0x0101AFEA",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: result=0x%x"
  },
  {
    "address": "0x0101B018",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_NOTIFY_PREVIEW_PATH_ERR"
  },
  {
    "address": "0x0101B05A",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: result=0x%x debugCode=0x%x"
  },
  {
    "address": "0x0101B097",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_NOTIFY_PROPER_EXPOSURE_LEVEL"
  },
  {
    "address": "0x0101B0DE",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: result=0x%x properExposureLevel=0x%04x"
  },
  {
    "address": "0x0101B127",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_FORCE_EXPOSURE_CONTROL_MODE"
  },
  {
    "address": "0x0101B175",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: result=0x%x transId=0x%08x"
  },
  {
    "address": "0x0101B1B2",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_GET_PROPER_EXPOSURE_LEVEL"
  },
  {
    "address": "0x0101B1FA",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_FORCE_EXPOSURE_LEVEL"
  },
  {
    "address": "0x0101B241",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_DATA_RGB_MATRIX"
  },
  {
    "address": "0x0101B27B",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixRRSet=0x%08x rgbMatrixRRAct=0x%08x"
  },
  {
    "address": "0x0101B2C9",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixRGSet=0x%08x rgbMatrixRGAct=0x%08x"
  },
  {
    "address": "0x0101B317",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixRBSet=0x%08x rgbMatrixRBAct=0x%08x"
  },
  {
    "address": "0x0101B365",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixGRSet=0x%08x rgbMatrixGRAct=0x%08x"
  },
  {
    "address": "0x0101B3B3",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixGGSet=0x%08x rgbMatrixGGAct=0x%08x"
  },
  {
    "address": "0x0101B401",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixGBSet=0x%08x rgbMatrixGBAct=0x%08x"
  },
  {
    "address": "0x0101B44F",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixBRSet=0x%08x rgbMatrixBRAct=0x%08x"
  },
  {
    "address": "0x0101B49D",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixBGSet=0x%08x rgbMatrixBGAct=0x%08x"
  },
  {
    "address": "0x0101B4EB",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixBBSet=0x%08x rgbMatrixBBAct=0x%08x"
  },
  {
    "address": "0x0101B539",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixSwSet=0x%08x rgbMatrixSwAct=0x%08x"
  },
  {
    "address": "0x0101B587",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_DATA_COLOR_DEPTH"
  },
  {
    "address": "0x0101B5C2",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthRedSet=0x%08x colorDepthRedAct=0x%08x"
  },
  {
    "address": "0x0101B614",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthGreenSet=0x%08x colorDepthGreenAct=0x%08x"
  },
  {
    "address": "0x0101B66A",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthBlueSet=0x%08x colorDepthBlueAct=0x%08x"
  },
  {
    "address": "0x0101B6BE",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthCyanSet=0x%08x colorDepthCyanAct=0x%08x"
  },
  {
    "address": "0x0101B712",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthMagentaSet=0x%08x colorDepthMagentaAct=0x%08x"
  },
  {
    "address": "0x0101B76C",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthYellowSet=0x%08x colorDepthYellowAct=0x%08x"
  },
  {
    "address": "0x0101B7C4",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_DATA_PICTURE_CONTROL_EV_SHIFT"
  },
  {
    "address": "0x0101B80C",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: pictureControlEvShift Set=0x%08x Act=0x%08x"
  },
  {
    "address": "0x0101B85A",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_DATA_SHARPNESS_GAIN"
  },
  {
    "address": "0x0101B898",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: sharpnessGainSet=0x%08x sharpnessGainAct=0x%08x"
  },
  {
    "address": "0x0101B8EA",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: sharpnessGainModeSet=0x%08x sharpnessGainModeAct=0x%08x"
  },
  {
    "address": "0x0101B944",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_EXTENDED_GAMMA_TABLE"
  },
  {
    "address": "0x0101B98B",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: extendedGammaTableModeSet=%d"
  },
  {
    "address": "0x0101B9CA",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: extendedGammaTablePointerSet=0x%08x"
  },
  {
    "address": "0x0101BA10",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: Unknown InfoId(0x%08x)"
  }
]
```

#### `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libScalarDaemon.so`

Symbols:
```json
{
  "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE",
      "defined": true,
      "section_index": "10",
      "value": "0x000D79ED",
      "size": 44,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE",
      "defined": true,
      "section_index": "10",
      "value": "0x000E6031",
      "size": 12,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZNK12SCALARDAEMON11SystemModel12getModelNameEv": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZNK12SCALARDAEMON11SystemModel12getModelNameEv",
      "defined": true,
      "section_index": "10",
      "value": "0x000EBD39",
      "size": 14,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE",
      "defined": true,
      "section_index": "10",
      "value": "0x000D79C9",
      "size": 36,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv",
      "defined": true,
      "section_index": "10",
      "value": "0x000EBF59",
      "size": 172,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE",
      "defined": true,
      "section_index": "10",
      "value": "0x000E6D6D",
      "size": 276,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE",
      "defined": true,
      "section_index": "10",
      "value": "0x000D79AD",
      "size": 28,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdENS_9SYS_MODELEm": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdENS_9SYS_MODELEm",
      "defined": true,
      "section_index": "10",
      "value": "0x000D66CD",
      "size": 20,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList",
      "defined": true,
      "section_index": "10",
      "value": "0x000E5EA1",
      "size": 244,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE",
      "defined": true,
      "section_index": "10",
      "value": "0x000E9F61",
      "size": 324,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv",
      "defined": true,
      "section_index": "10",
      "value": "0x000EABD1",
      "size": 140,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE",
      "defined": true,
      "section_index": "10",
      "value": "0x000D78F9",
      "size": 180,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm",
      "defined": true,
      "section_index": "10",
      "value": "0x000D6695",
      "size": 56,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ]
}
```

Focus callback objects:
```json
[
  {
    "name": "_ZN12SCALARDAEMON25CameraEventFocusParamListE",
    "address": "0x001D20FC",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE",
    "address": "0x001D2008",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON29CameraEventFocusModeEventListE",
    "address": "0x001D1FA4",
    "size": 8,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON30CameraEventFocusStartParamListE",
    "address": "0x001D21CC",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE",
    "address": "0x001D21B8",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE",
    "address": "0x001D1FAC",
    "size": 8,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE",
    "address": "0x001D219C",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE",
    "address": "0x001D202C",
    "size": 44,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE",
    "address": "0x001D2124",
    "size": 12,
    "section_index": "21",
    "defined": true
  }
]
```

Relevant relocations:
```json
[
  {
    "section": ".rel.dyn",
    "index": 7678,
    "offset": "0x001D22B0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON26CameraEventFocusModeInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 7679,
    "offset": "0x001D22B4",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON29CameraEventFocusModeEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7680,
    "offset": "0x001D22B8",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7681,
    "offset": "0x001D22D0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventAutoFocusModeInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 7682,
    "offset": "0x001D22D4",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7683,
    "offset": "0x001D22D8",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7696,
    "offset": "0x001D239C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7697,
    "offset": "0x001D23A0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7738,
    "offset": "0x001D2610",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON25CameraEventFocusParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7739,
    "offset": "0x001D2614",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7756,
    "offset": "0x001D270C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventFocusStartParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7757,
    "offset": "0x001D2710",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7758,
    "offset": "0x001D2720",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7759,
    "offset": "0x001D2724",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7802,
    "offset": "0x001D28FC",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7803,
    "offset": "0x001D2900",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7846,
    "offset": "0x001D2AA0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7847,
    "offset": "0x001D2AA4",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 7848,
    "offset": "0x001D2AA8",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 7849,
    "offset": "0x001D2AAC",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.plt",
    "index": 397,
    "offset": "0x001C4DFC",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "section": ".rel.plt",
    "index": 730,
    "offset": "0x001C5330",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv"
  },
  {
    "section": ".rel.plt",
    "index": 931,
    "offset": "0x001C5654",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm"
  },
  {
    "section": ".rel.plt",
    "index": 1642,
    "offset": "0x001C6170",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE"
  },
  {
    "section": ".rel.plt",
    "index": 1703,
    "offset": "0x001C6264",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "section": ".rel.plt",
    "index": 2031,
    "offset": "0x001C6784",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "section": ".rel.plt",
    "index": 2229,
    "offset": "0x001C6A9C",
    "type": 22,
    "symbol": "_ZNK12SCALARDAEMON11SystemModel12getModelNameEv"
  },
  {
    "section": ".rel.plt",
    "index": 2351,
    "offset": "0x001C6C84",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE"
  },
  {
    "section": ".rel.plt",
    "index": 2374,
    "offset": "0x001C6CE0",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE"
  },
  {
    "section": ".rel.plt",
    "index": 2385,
    "offset": "0x001C6D0C",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "section": ".rel.plt",
    "index": 2543,
    "offset": "0x001C6F84",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv"
  },
  {
    "section": ".rel.plt",
    "index": 3228,
    "offset": "0x001C7A38",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList"
  }
]
```

Model namespace strings:
```json
[
  {
    "address": "0x00158D63",
    "section": ".rodata",
    "value": "model/SCALAR_CAMERA"
  },
  {
    "address": "0x00158E70",
    "section": ".rodata",
    "value": "model/SCALAR_CAMERA_PATCH"
  },
  {
    "address": "0x0013CE37",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_UPDATE"
  },
  {
    "address": "0x0013D09B",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_UPDATE"
  },
  {
    "address": "0x0013D716",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_WB_MODE"
  },
  {
    "address": "0x0013D73E",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_COLOR_MODE"
  },
  {
    "address": "0x0013D769",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_EXPOSURE_MODE"
  },
  {
    "address": "0x0013D797",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_FOCUS_MODE"
  },
  {
    "address": "0x0013D7C2",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_EXPOSURE_BIAS"
  },
  {
    "address": "0x0013D7F0",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_F_NUMBER"
  },
  {
    "address": "0x0013D819",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_SHUTTER_SPEED"
  },
  {
    "address": "0x0013D847",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_ISO_SPEED_RATE"
  },
  {
    "address": "0x0013D876",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_ISO_GAIN_STATUS"
  },
  {
    "address": "0x0013D8A5",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_AE_METER_MODE"
  },
  {
    "address": "0x0013D8D3",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_AF_AREA_MODE"
  },
  {
    "address": "0x0013D900",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_PICTURE_EFFECT"
  },
  {
    "address": "0x0013D92F",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_MANUAL_LENS_CORRECTION"
  },
  {
    "address": "0x0013D966",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_SHUTTER_SPEED_LOW_LIMIT"
  },
  {
    "address": "0x0013D99E",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_TOUCH_SPOT_COLOR"
  },
  {
    "address": "0x0013D9CF",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_TOUCH_SPOT_COLOR"
  },
  {
    "address": "0x0013D9FF",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_COLOR_CORRECT"
  },
  {
    "address": "0x0013DA2D",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_FOCAL_LENGTH"
  },
  {
    "address": "0x0013DA5A",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_LENS_SPEC"
  },
  {
    "address": "0x0013DA84",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_CUSTOM_WB_STBY"
  },
  {
    "address": "0x0013DAB2",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_CUSTOM_WB_CAPTURE"
  },
  {
    "address": "0x0013DAE3",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_CUSTOM_WB_SAVE"
  },
  {
    "address": "0x0013DB11",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_CUSTOM_WB"
  },
  {
    "address": "0x0013DB3B",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_FACE_FRAME_OUT_DISP"
  },
  {
    "address": "0x0013DB6F",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_LENS_MOUNT_TYPE"
  },
  {
    "address": "0x0013DB9E",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_PHASE_DETECT_SENSOR_LENS_ADAPTOR"
  },
  {
    "address": "0x0013DBDF",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_EZOOM_MODE"
  },
  {
    "address": "0x0013DC0B",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_FACE_SCAN_MODE"
  },
  {
    "address": "0x0013DC3A",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_TOUCH_FLEX_SPOT"
  },
  {
    "address": "0x0013DC6A",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_AE_OUT_OF_RANGE"
  },
  {
    "address": "0x0013DC9A",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_METERING_OUT_OF_RANGE"
  },
  {
    "address": "0x0013DCD0",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_EV_ERROR"
  },
  {
    "address": "0x0013DCF9",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_AEL"
  },
  {
    "address": "0x0013DD1D",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_LIVEVIEW_DISPLAY"
  },
  {
    "address": "0x0013DD4E",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_SHOOTING_PREVIEW_MODE"
  },
  {
    "address": "0x0013DD84",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_LENS_ID"
  },
  {
    "address": "0x0013DDAC",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_SR_JUDGE"
  },
  {
    "address": "0x0013DDD4",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_POWER_ZOOM"
  },
  {
    "address": "0x0013DDFE",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_PROGRAM_SHIFT"
  },
  {
    "address": "0x0013DE2B",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_MF_ASSIST_MODE"
  },
  {
    "address": "0x0013DE5A",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_CAM_FOCUS_CHECK_EXPANSION"
  },
  {
    "address": "0x0013DE94",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_CAM_FOCUS_CHECK_EXPANSION_START_STOP_REQ"
  },
  {
    "address": "0x0013DEDD",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_SIRCS_REMOTE_CONTROL"
  },
  {
    "address": "0x0013DF13",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_CAMERA_GAIN"
  },
  {
    "address": "0x0013DF40",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_WB_SHIFT"
  },
  {
    "address": "0x0013DF69",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_LENS_IRIS_RING_TYPE"
  },
  {
    "address": "0x0013EB62",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_FACE_DETECTION_NOTIFY"
  },
  {
    "address": "0x0013EBA1",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_NOTIFY_FACE_DETECTION"
  },
  {
    "address": "0x0013EBD8",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_WB_LOCK"
  },
  {
    "address": "0x0013EC05",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_BRACKET_AF"
  },
  {
    "address": "0x0013EC35",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_PARAMETERS_START"
  },
  {
    "address": "0x0013EC6F",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_PARAMETERS_END"
  },
  {
    "address": "0x0013ECA7",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_PREVIEW_PATH"
  },
  {
    "address": "0x0013ECDD",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_GET_PREVIEW_INFO"
  },
  {
    "address": "0x0013ED13",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_GET_PREVIEW_BUFFERING_FRAME"
  },
  {
    "address": "0x0013ED54",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_PREVIEW_BUFFERING"
  },
  {
    "address": "0x0013ED8F",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_GET_PREVIEW_SA_ANALIZED_DATA"
  },
  {
    "address": "0x0013EDD1",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_PREVIEW_SA_ANALIZED_NOTIFY"
  },
  {
    "address": "0x0013EE15",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_NOTIFY_PREVIEW_SA_ANALIZED"
  },
  {
    "address": "0x0013EE51",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_NOTIFY_PREVIEW_PATH_ERR"
  },
  {
    "address": "0x0013EE8A",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_NOTIFY_PROPER_EXPOSURE_LEVEL"
  },
  {
    "address": "0x0013EEC8",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_FORCE_EXPOSURE_CONTROL_MODE"
  },
  {
    "address": "0x0013EF0D",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_GET_PROPER_EXPOSURE_LEVEL"
  },
  {
    "address": "0x0013EF4C",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_FORCE_EXPOSURE_LEVEL"
  },
  {
    "address": "0x0013EF8B",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_DATA_RGB_MATRIX"
  },
  {
    "address": "0x0013EFBD",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_DATA_COLOR_DEPTH"
  },
  {
    "address": "0x0013EFF0",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_DATA_PICTURE_CONTROL_EV_SHIFT"
  },
  {
    "address": "0x0013F030",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_DATA_SHARPNESS_GAIN"
  },
  {
    "address": "0x0013F066",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_EXTENDED_GAMMA_TABLE"
  },
  {
    "address": "0x00158C46",
    "section": ".rodata",
    "value": "SCALAR_CAMERA"
  },
  {
    "address": "0x00158CB4",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH"
  },
  {
    "address": "0x00158D69",
    "section": ".rodata",
    "value": "SCALAR_CAMERA"
  },
  {
    "address": "0x00158E76",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH"
  }
]
```

Errors:
```json
[
  {
    "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7\\decrypted\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha16_unpacked_unpacked\\etc\\memmap\\libILDCSC_MUSASHI8Gb24m_PictureEffectPlus_00_02.so",
    "error": "ELFError: Magic number does not match"
  }
]
```

### A7II

Shared objects scanned: `526`; matching libraries: `2`; errors: `0`.

#### `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libObj.so`

Model namespace strings:
```json
[
  {
    "address": "0x00BF92E7",
    "section": ".rodata",
    "value": "model/SCALAR_CAMERA"
  },
  {
    "address": "0x00BC2778",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH"
  },
  {
    "address": "0x00BF92ED",
    "section": ".rodata",
    "value": "SCALAR_CAMERA"
  },
  {
    "address": "0x00C56A74",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_FACE_DETECTION_NOTIFY"
  },
  {
    "address": "0x00C56ABC",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: transId=0x%08x result=0x%x"
  },
  {
    "address": "0x00C56AF9",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_PARAMETERS_START"
  },
  {
    "address": "0x00C56B3C",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_PARAMETERS_END"
  },
  {
    "address": "0x00C56B7D",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: transId=0x%08x result=0x%x inhFactor=%d"
  },
  {
    "address": "0x00C56BC7",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_WB_LOCK"
  },
  {
    "address": "0x00C56BFD",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_BRACKET_AF"
  },
  {
    "address": "0x00C56C36",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_NOTIFY_FACE_DETECTION"
  },
  {
    "address": "0x00C56C76",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: result=0x%x dataSize=%d"
  },
  {
    "address": "0x00C56CB0",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_PREVIEW_PATH"
  },
  {
    "address": "0x00C56CEF",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: transId=0x%08x result=0x%x previewPath=0x%x frameNumMax=%d"
  },
  {
    "address": "0x00C56D4C",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_GET_PREVIEW_INFO"
  },
  {
    "address": "0x00C56D8B",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: transId=0x%08x result=0x%x version=0x%04x"
  },
  {
    "address": "0x00C56DD7",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: ticket[%d]=0x%08x"
  },
  {
    "address": "0x00C56E0B",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_GET_PREVIEW_BUFFERING_FRAME"
  },
  {
    "address": "0x00C56E55",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_PREVIEW_BUFFERING"
  },
  {
    "address": "0x00C56E99",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_GET_PREVIEW_SA_ANALIZED_DATA"
  },
  {
    "address": "0x00C56EE4",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_PREVIEW_SA_ANALIZED_NOTIFY"
  },
  {
    "address": "0x00C56F31",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_NOTIFY_PREVIEW_SA_ANALIZED"
  },
  {
    "address": "0x00C56F76",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: result=0x%x"
  },
  {
    "address": "0x00C56FA4",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_NOTIFY_PREVIEW_PATH_ERR"
  },
  {
    "address": "0x00C56FE6",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: result=0x%x debugCode=0x%x"
  },
  {
    "address": "0x00C57023",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_NOTIFY_PROPER_EXPOSURE_LEVEL"
  },
  {
    "address": "0x00C5706A",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: result=0x%x properExposureLevel=0x%04x"
  },
  {
    "address": "0x00C570B3",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_FORCE_EXPOSURE_CONTROL_MODE"
  },
  {
    "address": "0x00C57101",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: result=0x%x transId=0x%08x"
  },
  {
    "address": "0x00C5713E",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_GET_PROPER_EXPOSURE_LEVEL"
  },
  {
    "address": "0x00C57186",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_FORCE_EXPOSURE_LEVEL"
  },
  {
    "address": "0x00C571CD",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_DATA_RGB_MATRIX"
  },
  {
    "address": "0x00C57207",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixRRSet=0x%08x rgbMatrixRRAct=0x%08x"
  },
  {
    "address": "0x00C57255",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixRGSet=0x%08x rgbMatrixRGAct=0x%08x"
  },
  {
    "address": "0x00C572A3",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixRBSet=0x%08x rgbMatrixRBAct=0x%08x"
  },
  {
    "address": "0x00C572F1",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixGRSet=0x%08x rgbMatrixGRAct=0x%08x"
  },
  {
    "address": "0x00C5733F",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixGGSet=0x%08x rgbMatrixGGAct=0x%08x"
  },
  {
    "address": "0x00C5738D",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixGBSet=0x%08x rgbMatrixGBAct=0x%08x"
  },
  {
    "address": "0x00C573DB",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixBRSet=0x%08x rgbMatrixBRAct=0x%08x"
  },
  {
    "address": "0x00C57429",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixBGSet=0x%08x rgbMatrixBGAct=0x%08x"
  },
  {
    "address": "0x00C57477",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixBBSet=0x%08x rgbMatrixBBAct=0x%08x"
  },
  {
    "address": "0x00C574C5",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: rgbMatrixSwSet=0x%08x rgbMatrixSwAct=0x%08x"
  },
  {
    "address": "0x00C57513",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_DATA_COLOR_DEPTH"
  },
  {
    "address": "0x00C5754E",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthRedSet=0x%08x colorDepthRedAct=0x%08x"
  },
  {
    "address": "0x00C575A0",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthGreenSet=0x%08x colorDepthGreenAct=0x%08x"
  },
  {
    "address": "0x00C575F6",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthBlueSet=0x%08x colorDepthBlueAct=0x%08x"
  },
  {
    "address": "0x00C5764A",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthCyanSet=0x%08x colorDepthCyanAct=0x%08x"
  },
  {
    "address": "0x00C5769E",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthMagentaSet=0x%08x colorDepthMagentaAct=0x%08x"
  },
  {
    "address": "0x00C576F8",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: colorDepthYellowSet=0x%08x colorDepthYellowAct=0x%08x"
  },
  {
    "address": "0x00C57750",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_DATA_PICTURE_CONTROL_EV_SHIFT"
  },
  {
    "address": "0x00C57798",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: pictureControlEvShift Set=0x%08x Act=0x%08x"
  },
  {
    "address": "0x00C577E6",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_DATA_SHARPNESS_GAIN"
  },
  {
    "address": "0x00C57824",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: sharpnessGainSet=0x%08x sharpnessGainAct=0x%08x"
  },
  {
    "address": "0x00C57876",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: sharpnessGainModeSet=0x%08x sharpnessGainModeAct=0x%08x"
  },
  {
    "address": "0x00C578D0",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: INFO_RET_SET_EXTENDED_GAMMA_TABLE"
  },
  {
    "address": "0x00C57917",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: extendedGammaTableModeSet=%d"
  },
  {
    "address": "0x00C57956",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s()  out: extendedGammaTablePointerSet=0x%08x"
  },
  {
    "address": "0x00C5799C",
    "section": ".rodata",
    "value": "SCALAR_CAMERAPATCH] %s() GetInfo: Unknown InfoId(0x%08x)"
  }
]
```

#### `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libScalarDaemon.so`

Symbols:
```json
{
  "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList",
      "defined": true,
      "section_index": "10",
      "value": "0x0013440D",
      "size": 124,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE",
      "defined": true,
      "section_index": "10",
      "value": "0x001351B1",
      "size": 280,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdENS_9SYS_MODELEm": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdENS_9SYS_MODELEm",
      "defined": true,
      "section_index": "10",
      "value": "0x00124111",
      "size": 20,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE",
      "defined": true,
      "section_index": "10",
      "value": "0x001252D5",
      "size": 44,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZNK12SCALARDAEMON11SystemModel12getModelNameEv": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZNK12SCALARDAEMON11SystemModel12getModelNameEv",
      "defined": true,
      "section_index": "10",
      "value": "0x0013ACB5",
      "size": 14,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv",
      "defined": true,
      "section_index": "10",
      "value": "0x0013AF87",
      "size": 104,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE",
      "defined": true,
      "section_index": "10",
      "value": "0x001345C9",
      "size": 12,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv",
      "defined": true,
      "section_index": "10",
      "value": "0x00139EC7",
      "size": 72,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm",
      "defined": true,
      "section_index": "10",
      "value": "0x001240ED",
      "size": 36,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE",
      "defined": true,
      "section_index": "10",
      "value": "0x00125295",
      "size": 28,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE",
      "defined": true,
      "section_index": "10",
      "value": "0x00139355",
      "size": 480,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE",
      "defined": true,
      "section_index": "10",
      "value": "0x00125223",
      "size": 114,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ],
  "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE": [
    {
      "library": "C:\\Users\\Muzsi\\Desktop\\Projects\\_A7_Improvements\\extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha15_unpacked_unpacked\\lib\\libScalarDaemon.so",
      "table": ".dynsym",
      "name": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE",
      "defined": true,
      "section_index": "10",
      "value": "0x001252B1",
      "size": 36,
      "type": "STT_FUNC",
      "bind": "STB_GLOBAL"
    }
  ]
}
```

Focus callback objects:
```json
[
  {
    "name": "_ZN12SCALARDAEMON25CameraEventFocusParamListE",
    "address": "0x001F5B50",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE",
    "address": "0x001F5A0C",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON29CameraEventFocusModeEventListE",
    "address": "0x001F598C",
    "size": 8,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON30CameraEventFocusStartParamListE",
    "address": "0x001F5C60",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE",
    "address": "0x001F5C4C",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE",
    "address": "0x001F599C",
    "size": 8,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE",
    "address": "0x001F5C30",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE",
    "address": "0x001F5A40",
    "size": 52,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventFocusPositionEventListE",
    "address": "0x001F58F0",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON33CameraEventTrackingFocusParamListE",
    "address": "0x001F5B1C",
    "size": 8,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE",
    "address": "0x001F5B90",
    "size": 12,
    "section_index": "21",
    "defined": true
  },
  {
    "name": "_ZN12SCALARDAEMON37CameraEventTrackingFocusInfoEventListE",
    "address": "0x001F59B4",
    "size": 16,
    "section_index": "21",
    "defined": true
  }
]
```

Relevant relocations:
```json
[
  {
    "section": ".rel.dyn",
    "index": 10963,
    "offset": "0x001F5D64",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON26CameraEventFocusModeInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 10964,
    "offset": "0x001F5D68",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON29CameraEventFocusModeEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 10965,
    "offset": "0x001F5D6C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON27CameraEventFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 10966,
    "offset": "0x001F5D84",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventAutoFocusModeInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 10967,
    "offset": "0x001F5D88",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventAutoFocusModeEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 10968,
    "offset": "0x001F5D8C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventAutoFocusModeEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 10981,
    "offset": "0x001F5E50",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventAutoFocusAreaParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 10982,
    "offset": "0x001F5E54",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventAutoFocusAreaParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11026,
    "offset": "0x001F6090",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventTrackingFocusParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11027,
    "offset": "0x001F6094",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventTrackingFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11048,
    "offset": "0x001F6250",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON25CameraEventFocusParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11049,
    "offset": "0x001F6254",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON23CameraEventFocusParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11066,
    "offset": "0x001F634C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventFocusStartParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11067,
    "offset": "0x001F6350",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON28CameraEventFocusStartParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11068,
    "offset": "0x001F6360",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON29CameraEventFocusDoneEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11069,
    "offset": "0x001F6364",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON27CameraEventFocusDoneEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11114,
    "offset": "0x001F653C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON34CameraEventAutoFocusLightEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11115,
    "offset": "0x001F6540",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON32CameraEventAutoFocusLightEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11158,
    "offset": "0x001F66DC",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventFocusAreaInfoInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 11159,
    "offset": "0x001F66E0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11160,
    "offset": "0x001F66E4",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventFocusAreaInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11161,
    "offset": "0x001F66E8",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventFocusAreaInfoParamListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11162,
    "offset": "0x001F66EC",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventFocusAreaInfoParamCbEPKNS_14ParameterEntryERSt4listIP13SDComMsgParamSaIS5_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11186,
    "offset": "0x001F67D8",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON30CameraEventFocusPositionInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 11187,
    "offset": "0x001F67DC",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON33CameraEventFocusPositionEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11188,
    "offset": "0x001F67E0",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON31CameraEventFocusPositionEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.dyn",
    "index": 11220,
    "offset": "0x001F690C",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON34CameraEventTrackingFocusInfoInitCbEv"
  },
  {
    "section": ".rel.dyn",
    "index": 11221,
    "offset": "0x001F6910",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON37CameraEventTrackingFocusInfoEventListE"
  },
  {
    "section": ".rel.dyn",
    "index": 11222,
    "offset": "0x001F6914",
    "type": 2,
    "symbol": "_ZN12SCALARDAEMON35CameraEventTrackingFocusInfoEventCbENS_11SD_EVENT_IDEPK9ParamListRSt4listIP13SDComMsgParamSaIS6_EE"
  },
  {
    "section": ".rel.plt",
    "index": 473,
    "offset": "0x001E3598",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "section": ".rel.plt",
    "index": 888,
    "offset": "0x001E3C14",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON15SystemModelInfo13registerEventEv"
  },
  {
    "section": ".rel.plt",
    "index": 1056,
    "offset": "0x001E3EB4",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON30CameraEventFocusAreaInfoInitCbEv"
  },
  {
    "section": ".rel.plt",
    "index": 1136,
    "offset": "0x001E3FF4",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON10SDEventMap16getGlobalEventIdEPKcm"
  },
  {
    "section": ".rel.plt",
    "index": 2048,
    "offset": "0x001E4E34",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventENS_9SYS_MODELEmPNS_12SysParamListE"
  },
  {
    "section": ".rel.plt",
    "index": 2129,
    "offset": "0x001E4F78",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEmNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "section": ".rel.plt",
    "index": 2570,
    "offset": "0x001E565C",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "section": ".rel.plt",
    "index": 2812,
    "offset": "0x001E5A24",
    "type": 22,
    "symbol": "_ZNK12SCALARDAEMON11SystemModel12getModelNameEv"
  },
  {
    "section": ".rel.plt",
    "index": 2959,
    "offset": "0x001E5C70",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON16SystemModelGroup12getModelNameENS_9SYS_MODELE"
  },
  {
    "section": ".rel.plt",
    "index": 2991,
    "offset": "0x001E5CF0",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon12getModelNameENS_9SYS_MODELE"
  },
  {
    "section": ".rel.plt",
    "index": 3003,
    "offset": "0x001E5D20",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON10SDEventMap15registerEventIdEPKcmjNS_11SD_EVENT_IDEPNS_15SDEventObserverE"
  },
  {
    "section": ".rel.plt",
    "index": 3205,
    "offset": "0x001E6048",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON11SystemModel19registerModelEventsEv"
  },
  {
    "section": ".rel.plt",
    "index": 4073,
    "offset": "0x001E6DD8",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCommon10issueEventEmhP9ParamList"
  }
]
```

Model namespace strings:
```json
[
  {
    "address": "0x001A21EE",
    "section": ".rodata",
    "value": "model/SCALAR_CAMERA"
  },
  {
    "address": "0x001A22FB",
    "section": ".rodata",
    "value": "model/SCALAR_CAMERA_PATCH"
  },
  {
    "address": "0x00184462",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_UPDATE"
  },
  {
    "address": "0x001846C6",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_UPDATE"
  },
  {
    "address": "0x00185499",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_WB_MODE"
  },
  {
    "address": "0x001854C1",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_COLOR_MODE"
  },
  {
    "address": "0x001854EC",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_EXPOSURE_MODE"
  },
  {
    "address": "0x0018551A",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_FOCUS_MODE"
  },
  {
    "address": "0x00185545",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_EXPOSURE_BIAS"
  },
  {
    "address": "0x00185573",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_F_NUMBER"
  },
  {
    "address": "0x0018559C",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_SHUTTER_SPEED"
  },
  {
    "address": "0x001855CA",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_ISO_SPEED_RATE"
  },
  {
    "address": "0x001855F9",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_ISO_GAIN_STATUS"
  },
  {
    "address": "0x00185628",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_AE_METER_MODE"
  },
  {
    "address": "0x00185656",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_AF_AREA_MODE"
  },
  {
    "address": "0x00185683",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_PICTURE_EFFECT"
  },
  {
    "address": "0x001856B2",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_MANUAL_LENS_CORRECTION"
  },
  {
    "address": "0x001856E9",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_SHUTTER_SPEED_LOW_LIMIT"
  },
  {
    "address": "0x00185721",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_TOUCH_SPOT_COLOR"
  },
  {
    "address": "0x00185752",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_TOUCH_SPOT_COLOR"
  },
  {
    "address": "0x00185782",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_COLOR_CORRECT"
  },
  {
    "address": "0x001857B0",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_FOCAL_LENGTH"
  },
  {
    "address": "0x001857DD",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_LENS_SPEC"
  },
  {
    "address": "0x00185807",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_CUSTOM_WB_STBY"
  },
  {
    "address": "0x00185835",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_CUSTOM_WB_CAPTURE"
  },
  {
    "address": "0x00185866",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_CUSTOM_WB_SAVE"
  },
  {
    "address": "0x00185894",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_CUSTOM_WB"
  },
  {
    "address": "0x001858BE",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_FACE_FRAME_OUT_DISP"
  },
  {
    "address": "0x001858F2",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_LENS_MOUNT_TYPE"
  },
  {
    "address": "0x00185921",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_PHASE_DETECT_SENSOR_LENS_ADAPTOR"
  },
  {
    "address": "0x00185962",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_EZOOM_MODE"
  },
  {
    "address": "0x0018598E",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_FACE_SCAN_MODE"
  },
  {
    "address": "0x001859BD",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_TOUCH_FLEX_SPOT"
  },
  {
    "address": "0x001859ED",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_AE_OUT_OF_RANGE"
  },
  {
    "address": "0x00185A1D",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_METERING_OUT_OF_RANGE"
  },
  {
    "address": "0x00185A53",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_EV_ERROR"
  },
  {
    "address": "0x00185A7C",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_AEL"
  },
  {
    "address": "0x00185AA0",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_LIVEVIEW_DISPLAY"
  },
  {
    "address": "0x00185AD1",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_SHOOTING_PREVIEW_MODE"
  },
  {
    "address": "0x00185B07",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_LENS_ID"
  },
  {
    "address": "0x00185B2F",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_SR_JUDGE"
  },
  {
    "address": "0x00185B57",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_POWER_ZOOM"
  },
  {
    "address": "0x00185B81",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_PROGRAM_SHIFT"
  },
  {
    "address": "0x00185BAE",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_MF_ASSIST_MODE"
  },
  {
    "address": "0x00185BDD",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_CAM_FOCUS_CHECK_EXPANSION"
  },
  {
    "address": "0x00185C17",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_CAM_FOCUS_CHECK_EXPANSION_START_STOP_REQ"
  },
  {
    "address": "0x00185C60",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_SIRCS_REMOTE_CONTROL"
  },
  {
    "address": "0x00185C95",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_CAMERA_GAIN"
  },
  {
    "address": "0x00185CC1",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_WB_SHIFT"
  },
  {
    "address": "0x00185CEA",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_FOCUS_POS"
  },
  {
    "address": "0x00185D14",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_LENS_IRIS_RING_TYPE"
  },
  {
    "address": "0x00185D47",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_FLIP_IMAGE"
  },
  {
    "address": "0x00185D72",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_PRO_COLOR_MODE"
  },
  {
    "address": "0x00185DA2",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_TRACKING_FACE_REMEMBER_EXIT_CAM_MODE"
  },
  {
    "address": "0x00185DE8",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_TOUCH_SCAN"
  },
  {
    "address": "0x00185E13",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_TRACKING"
  },
  {
    "address": "0x00185E3C",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_DATA_STILL_VIEW_ANGLE"
  },
  {
    "address": "0x00185E6D",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_INFO_DATA_MOUNT_ADAPTER_FOCUS_TYPE"
  },
  {
    "address": "0x00185EAB",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_STS_LENS_SIZE"
  },
  {
    "address": "0x00186E8F",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_FACE_DETECTION_NOTIFY"
  },
  {
    "address": "0x00186ECE",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_NOTIFY_FACE_DETECTION"
  },
  {
    "address": "0x00186F05",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_WB_LOCK"
  },
  {
    "address": "0x00186F32",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_BRACKET_AF"
  },
  {
    "address": "0x00186F62",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_PARAMETERS_START"
  },
  {
    "address": "0x00186F9C",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_PARAMETERS_END"
  },
  {
    "address": "0x00186FD4",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_PREVIEW_PATH"
  },
  {
    "address": "0x0018700A",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_GET_PREVIEW_INFO"
  },
  {
    "address": "0x00187040",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_GET_PREVIEW_BUFFERING_FRAME"
  },
  {
    "address": "0x00187081",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_PREVIEW_BUFFERING"
  },
  {
    "address": "0x001870BC",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_GET_PREVIEW_SA_ANALIZED_DATA"
  },
  {
    "address": "0x001870FE",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_PREVIEW_SA_ANALIZED_NOTIFY"
  },
  {
    "address": "0x00187142",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_NOTIFY_PREVIEW_SA_ANALIZED"
  },
  {
    "address": "0x0018717E",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_NOTIFY_PREVIEW_PATH_ERR"
  },
  {
    "address": "0x001871B7",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_NOTIFY_PROPER_EXPOSURE_LEVEL"
  },
  {
    "address": "0x001871F5",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_FORCE_EXPOSURE_CONTROL_MODE"
  },
  {
    "address": "0x0018723A",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_GET_PROPER_EXPOSURE_LEVEL"
  },
  {
    "address": "0x00187279",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_FORCE_EXPOSURE_LEVEL"
  },
  {
    "address": "0x001872B8",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_DATA_RGB_MATRIX"
  },
  {
    "address": "0x001872EA",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_DATA_COLOR_DEPTH"
  },
  {
    "address": "0x0018731D",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_DATA_PICTURE_CONTROL_EV_SHIFT"
  },
  {
    "address": "0x0018735D",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_DATA_SHARPNESS_GAIN"
  },
  {
    "address": "0x00187393",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH_RET_SET_EXTENDED_GAMMA_TABLE"
  },
  {
    "address": "0x001A204D",
    "section": ".rodata",
    "value": "SCALAR_CAMERA"
  },
  {
    "address": "0x001A20BB",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH"
  },
  {
    "address": "0x001A21F4",
    "section": ".rodata",
    "value": "SCALAR_CAMERA"
  },
  {
    "address": "0x001A2301",
    "section": ".rodata",
    "value": "SCALAR_CAMERA_PATCH"
  }
]
```
