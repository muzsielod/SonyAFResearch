# SonyAFResearch

Reverse-engineering research into the autofocus pipeline of the original Sony α7 (ILCE-7), with the Sony α7 II (ILCE-7M2) as the first comparison target and the α7 III (ILCE-7M3) as a later, more ambitious reference.

**Status:** reconnaissance only. No camera firmware has been modified, and no autofocus improvement has yet been demonstrated.

## Research objectives

1. Establish a reproducible stock-autofocus baseline on the ILCE-7 running firmware 3.20.
2. Inventory public reverse-engineering tools, firmware packages, and documented camera interfaces.
3. Compare publicly available firmware metadata and extracted structures for ILCE-7, ILCE-7M2, and ILCE-7M3.
4. Identify which autofocus behaviours are software-controlled and which depend on sensor, processor, lens, or other hardware.
5. Evaluate whether selected later-generation concepts can be safely reimplemented or adapted for the original camera.

## Ground rules

- Do not flash experimental firmware during reconnaissance.
- Preserve verified stock firmware and recovery paths before any device-side experiment.
- Do not commit proprietary Sony firmware images, keys, or other copyrighted firmware payloads.
- Record evidence, confidence, hardware dependencies, and test results for every finding.
- Keep this project independent from SonyEyeFocus and Darkroom.
- Treat claims about speed or tracking improvements as hypotheses until independently benchmarked.

## Repository map

- [Research plan](docs/RESEARCH_PLAN.md)
- [Hardware baseline](docs/HARDWARE_BASELINE.md)
- [Experiment protocol](docs/EXPERIMENT_PROTOCOL.md)
- [Evidence log](docs/EVIDENCE_LOG.md)
- [Tooling reconnaissance](docs/TOOLING.md)
- [Public firmware sources](docs/PUBLIC_FIRMWARE_SOURCES.md)
- [A7 AF cross-library scan](reports/A7_AF_cross_library_xrefs.md)
- [AF event deep-dive workflow](docs/AF_EVENT_DEEPDIVE.md)
- [AF event deep-dive scanner](tools/elf_event_deepdive.py)
- [Callback wiring analysis workflow](docs/CALLBACK_WIRING_ANALYSIS.md)
- [Indirect callback and event-table scanner](tools/elf_callback_wiring.py)
- [Targeted focus registration trace](docs/AF_REGISTRATION_TRACE.md)
- [Focus registration trace scanner](tools/elf_af_registration_trace.py)
- [Autofocus control-path trace workflow](docs/AF_CONTROL_PATH_TRACE.md)
- [Autofocus control-path scanner](tools/elf_af_control_path.py)
- [A7 vs A7 II differential workflow](docs/AF_CROSS_GENERATION_DIFF.md)
- [A7 vs A7 II differential scanner](tools/elf_af_differential.py)
- [ILCE-7 silent-shutter research (parallel workstream)](docs/capture/A7_ILCE7_SILENT_SHUTTER_RESEARCH.md)

## Initial known camera

- Target: Sony α7 / ILCE-7
- Reported firmware: 3.20
- Development host: Windows 11
- Existing tool environment: PMCA-RE Reloaded 1.13.0

Details must be re-verified against the physical camera and local tool installation before device operations.

## Licensing

Project-authored documentation and code are intended to be released under **GPL-2.0-or-later**. This license does not apply to third-party materials or proprietary Sony firmware.
