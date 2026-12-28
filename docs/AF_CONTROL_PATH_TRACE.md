# Autofocus control-path trace

This local static-analysis step follows the focus-event registration study.

The scanner disassembles symbol-selected functions in the A7 A15 libraries:

- libObj.so: flexible-spot and focus-area handling, phase-detect checks, and phase-detect sensor/lens adapter interfaces.
- libScalarDaemon.so: autofocus and cancel command processors, focus-position shifting, system-event issuance, callback setters, and focus-related event callbacks.
- libInfraLensCommunicator.so and libsencore.so, when present: lens-related interfaces and functions.

It also resolves several previously interesting instruction addresses to their containing function symbols and lists relevant imported functions.

Run tools/elf_af_control_path.py with the extracted A7 dev directory and provide both --output and --json-output paths. The scanner writes Markdown and JSON reports only; it does not write firmware data.

Upload only the generated text reports to reports/ in this repository. Do not upload firmware images, extracted libraries, keys, or binary dumps.

## Interpretation boundary

This is symbol-guided disassembly. It can identify interfaces and control-flow candidates, but indirect calls, function pointers, hardware interfaces, and missing symbols may require separate analysis. A function name or a call to a focus-related API is not evidence that the function implements the sensor image-analysis or lens-control algorithm.
