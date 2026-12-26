# Firmware acquisition and extraction status

Date: 2026-12-26

## Result

The official updater packages are publicly documented, but this research session could not retrieve the binary files into the analysis workspace. No firmware image has been downloaded, unpacked, or analysed yet.

| Camera | Official package | Sony-listed size | Status |
|---|---|---:|---|
| ILCE-7 | `Update_ILCE7V320.exe`, version 3.20 | 199 MB | Official download page verified; binary retrieval blocked in this environment |
| ILCE-7M2 | `Update_ILCE7M2V401.exe`, version 4.01 | 241 MB | Official download page verified; binary retrieval blocked in this environment |

Official sources:
- ILCE-7 3.20: https://www.sony.com/electronics/support/e-mount-body-ilce-7-series/ilce-7/downloads/W0010867
- ILCE-7M2 4.01: https://www.sony.com/electronics/support/e-mount-body-ilce-7-series/ilce-7m2/downloads/00016064

The browser retrieval endpoint could read Sony's indexed support-page metadata but could not open the Sony download pages. The local execution environment also has no DNS/network access to Sony, so a direct binary transfer could not be completed. This is an environment limitation, not evidence that the packages are unavailable.

## Important extraction-tool finding

The original `ma1co/fwtool.py` project is a viable candidate for both comparison packages:

- Its README explicitly supports FDAT updates for architecture `CXD90014`, including ILCE-7.
- Its `devices.yml` identifies ILCE-7 as `CXD90014` and ILCE-7M2 as `CXD90014` (model IDs `0x41030013` and `0x51030031`, respectively).
- The same README explicitly documents accepting a Windows updater EXE as input:

```powershell
fwtool unpack -f Update_ILCE7V320.exe -o out-a7
fwtool unpack -f Update_ILCE7M2V401.exe -o out-a7m2
```

This is a strong compatibility indication, but extraction has not yet been executed against either actual package. We must verify output contents and errors before treating the packages as successfully unpacked.

References:
- fwtool README: https://github.com/ma1co/fwtool.py
- fwtool device database: https://github.com/ma1co/fwtool.py/blob/master/devices.yml

## What happens next

1. Obtain the two official EXE packages (or have the user provide the files if automated retrieval remains blocked).
2. Record SHA-256 hashes and file sizes before processing.
3. Run fwtool offline against copies of the EXEs; do not launch the Sony updater.
4. Inventory extracted partitions, filesystem images, executables, shared libraries, and metadata.
5. Identify candidate AF-related components by strings, symbols, dependencies, and cross-firmware comparison. Treat names/strings as leads, not proof.
6. Keep all proprietary firmware binaries local; publish only original analysis notes, hashes where appropriate, and redistributable scripts.

## Safety

No camera was connected, no camera dump was taken, no updater was launched, and no camera firmware or settings were modified.
