# Hardware baseline

## Target: Sony α7 (ILCE-7)

| Item | Current record | Verification |
|---|---|---|
| Camera | Sony α7 / ILCE-7 | User-reported; verify body label |
| Firmware | 3.20 | User-reported; verify camera menu |
| AF architecture | Hybrid phase-detection + contrast-detection | Verify against official model documentation |
| Host OS | Windows 11 | User-reported |
| PMCA-RE | Reloaded 1.13.0 | User-reported; verify executable/version |

## Comparison cameras

### Sony α7 II (ILCE-7M2)

Sony's official launch announcement specifies 117 focal-plane phase-detection points and 25 contrast-detection points. Sony claimed approximately 30% faster AF responsiveness and 1.5× improved subject tracking relative to the original α7, citing new subject-position detection and motion-prediction algorithms.

Primary references:
- Sony press release: https://sony.mediaroom.com/2014-11-26-Sony-Introduces-the-a7II-the-Worlds-First-Full-Frame-Camera-with-5-Axis-Image-Stabilization
- Sony specifications: https://www.sony.com/electronics/support/e-mount-body/ilce-7m2/specifications

### Sony α7 III (ILCE-7M3)

Sony's official specifications list 693 phase-detection AF points and 425 contrast-detection AF points in full-frame mode. Its sensor and AF subsystem are materially different from the original α7; firmware code should not be assumed portable.

Primary reference:
- Sony specifications: https://www.sony.com/electronics/support/e-mount-body-ilce-7-series/ilce-7m3/specifications

## Unknowns to resolve

- Exact SoC / processor and firmware component boundaries for each model.
- Whether autofocus control logic executes on the main application processor, sensor-side circuitry, or multiple cooperating components.
- Availability and format of official firmware packages for each model.
- Compatibility of extracted binaries, libraries, and data structures.
- Which PMCA-RE capabilities apply to ILCE-7 firmware 3.20 specifically.

Do not infer internal architecture from marketing names or processor-family assumptions. Record source and confidence for each finding.
