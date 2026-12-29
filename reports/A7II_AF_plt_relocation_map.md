# A7 II ARM PLT-to-relocation map

Read-only static ELF inspection. No firmware modification.

ELF: `C:\Users\Muzsi\Desktop\Projects\_A7_Improvements\extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha15_unpacked_unpacked\lib\libScalarDaemon.so`

Target: `0x0011D26C`

.plt: `0x00114DB4`, size `50872`, matched instruction patterns `4097`

## Target stub

```json
{
  "stub": "0x0011D26C",
  "got_address": "0x001E58F4",
  "words": [
    "0xE28FC600",
    "0xE28CCAC8",
    "0xE5BCF680"
  ],
  "immediates": [
    "0x0",
    "0xC8000",
    "0x680"
  ],
  "computed_address_sections": [
    {
      "name": ".got",
      "start": "0x001E2E28",
      "size": 19872,
      "end": "0x001E7BC8"
    }
  ]
}
```

## Relocation match for target stub

```json
[
  {
    "stub": "0x0011D26C",
    "got_address": "0x001E58F4",
    "words": [
      "0xE28FC600",
      "0xE28CCAC8",
      "0xE5BCF680"
    ],
    "immediates": [
      "0x0",
      "0xC8000",
      "0x680"
    ],
    "relocation": {
      "section": ".rel.plt",
      "index": 2736,
      "offset": "0x001E58F4",
      "type": 22,
      "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCamera17stopTrackingFocusEv"
    }
  }
]
```

## Stop-tracking import relocation

```json
[
  {
    "section": ".rel.plt",
    "index": 2736,
    "offset": "0x001E58F4",
    "type": 22,
    "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCamera17stopTrackingFocusEv"
  }
]
```

## PLT stub(s) resolving to stop-tracking import

```json
[
  {
    "stub": "0x0011D26C",
    "got_address": "0x001E58F4",
    "words": [
      "0xE28FC600",
      "0xE28CCAC8",
      "0xE5BCF680"
    ],
    "immediates": [
      "0x0",
      "0xC8000",
      "0x680"
    ],
    "relocation": {
      "section": ".rel.plt",
      "index": 2736,
      "offset": "0x001E58F4",
      "type": 22,
      "symbol": "_ZN12SCALARDAEMON23SystemEventIssuerCamera17stopTrackingFocusEv"
    }
  }
]
```

Matched stubs: `4097`; `.rel.plt` relocations: `4097`

## Stop-tracking processor execute()

```asm
0x0015F196: push.w    {r4, r5, r6, r7, r8, lr}
0x0015F19A: mov       r4, r0
0x0015F19C: ldr       r6, [r0, #4]
0x0015F19E: add       r7, sp, #0
0x0015F1A0: mov       r0, r6
0x0015F1A2: blx       #0x115d64
0x0015F1A6: mov       r5, r0
0x0015F1A8: cbnz      r0, #0x15f1b6
0x0015F1AA: mov       r0, r6
0x0015F1AC: movs      r1, #1
0x0015F1AE: pop.w     {r4, r5, r6, r7, r8, lr}
0x0015F1B2: b.w       #0x117b98
0x0015F1B6: ldr       r0, [r4, #8]
0x0015F1B8: movw      r1, #0x3001
0x0015F1BC: blx       #0x11d8ec
0x0015F1C0: mov       r6, r0
0x0015F1C2: cbz       r0, #0x15f1ca
0x0015F1C4: blx       #0x11ae18
0x0015F1C8: cbnz      r0, #0x15f1ec
0x0015F1CA: ldr       r0, [r4, #4]
0x0015F1CC: movs      r1, #1
0x0015F1CE: b         #0x15f1de
0x0015F1D0: ldr       r0, [r4, #4]
0x0015F1D2: movs      r1, #5
0x0015F1D4: b         #0x15f1de
0x0015F1D6: blx       #0x11d26c  <== TARGET CALL
0x0015F1DA: mov       r1, r0
0x0015F1DC: ldr       r0, [r4, #4]
0x0015F1DE: blx       #0x117b9c
0x0015F1E2: mov       r0, r5
0x0015F1E4: pop.w     {r4, r5, r6, r7, r8, lr}
0x0015F1E8: b.w       #0x15f18c
0x0015F1EC: mov       r0, r6
0x0015F1EE: blx       #0x11539c
0x0015F1F2: cmp       r0, #2
0x0015F1F4: bne       #0x15f1d0
0x0015F1F6: b         #0x15f1d6
```

Target stub successfully matched to a dynamic PLT relocation.
