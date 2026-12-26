# Public firmware sources and extraction path

## Key distinction: updater package vs. camera dump

We have found an official, public Sony firmware updater for the original ILCE-7 at version 3.20. This is **not** a raw dump read from a physical camera. It is an official update package that contains firmware data and is a valid starting point for offline static analysis.

A raw camera dump is a separate artifact obtained from the camera itself. We do not need that raw dump to begin examining the official update image.

## Original α7 — ILCE-7 firmware 3.20

- Official Sony Windows updater: https://www.sony.com/electronics/support/e-mount-body-ilce-7-series/ilce-7/downloads/W0010867
- File name: `Update_ILCE7V320.exe`
- Version: 3.20
- Published size: 199 MB
- Sony release date: 2016-07-25 (US page; regional pages show 2016-07-26)
- Applicable models: ILCE-7 / ILCE-7K

Sony's page says this release adds support for SEL70200GM and improves stability with telephoto lenses such as SEL70200GM and SEL20TC.

## Extraction tool

The public `ma1co/fwtool.py` project explicitly lists FDAT firmware for architecture CXD90014, including ILCE-7, and accepts Windows updater executables as input.

- Tool: https://github.com/ma1co/fwtool.py
- Compatibility documentation: CXD90014 includes ILCE-7; CXD90045 includes ILCE-7M3.
- Documented input formats include Windows updater EXEs, extracted FirmwareData.dat files, and raw camera dumps.
- Documented command pattern: `fwtool unpack -f Update_ILCE_V100.exe -o outDir`

This makes the official ILCE-7 3.20 updater a concrete candidate for offline unpacking. We must verify the exact package format and extraction result before assuming all partitions/components are decoded.

## α7 II — ILCE-7M2 firmware 4.01

Sony provides an official Windows updater:

- Official Sony page: https://www.sony.com/electronics/support/downloads/00016064
- File name: `Update_ILCE7M2V401.exe`
- Version: 4.01
- Published size: 241 MB
- Release date: 2019-05-16

Sony's update history includes improved flexible-spot AF-area operability, among other changes. The public fwtool compatibility list explicitly names ILCE-7 and ILCE-7M3 architectures but does **not** explicitly name ILCE-7M2. Therefore, support for this exact updater must be tested/confirmed; do not assume it unpacks merely because it is an α7-family camera.

## α7 III — ILCE-7M3

The fwtool compatibility list explicitly associates CXD90045 with ILCE-7M3. We should locate and obtain the official ILCE-7M3 updater when the A7/A7 II analysis is underway, then validate its package format independently.

## Recommended next steps

1. Obtain the official ILCE-7 3.20 Windows updater from Sony.
2. Record its SHA-256 hash and file size locally.
3. Obtain fwtool from its original repository and inspect its help/version.
4. Unpack the updater into a local, non-synced working directory.
5. Record the tool version, command, output file inventory, hashes, and any errors in the evidence log.
6. Keep proprietary firmware payloads local. Commit only original scripts, metadata, hashes, and analysis notes unless redistribution rights are clear.

No updater should be launched to update a camera. We only need the downloaded EXE as an input file for offline analysis.
