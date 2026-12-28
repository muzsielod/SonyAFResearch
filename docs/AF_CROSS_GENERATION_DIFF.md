# A7 vs A7 II autofocus differential

This is the first controlled cross-generation static comparison for the original ILCE-7 firmware 3.20 and ILCE-7M2 firmware 4.01.

## Inputs

The scanner reads the extracted A15 development trees for both cameras. It requires these libraries in each tree:

- libObj.so
- libScalarDaemon.so

When present in both trees, it also compares:

- libInfraLensCommunicator.so
- libsencore.so

The scanner searches recursively below each supplied dev directory, so the libraries do not need to be directly inside dev/.

## Run on Windows

The Python environment already used by the A7 research tools should contain pyelftools and capstone.

Update the A7 II path below if its extraction folder has a different name on your computer.

~~~powershell
$Project = 'C:\Users\Muzsi\Desktop\Projects\_A7_Improvements'
$Python = Join-Path $Project 'tools\fwtool-venv\Scripts\python.exe'
$A7Dev = Join-Path $Project 'extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev'
$A7IIDev = Join-Path $Project 'extracted\A7M2\decrypted\firmware.tar_unpacked\0700_part_image\dev'
$Script = Join-Path $Project 'tools\elf_af_differential.py'

Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/muzsielod/SonyAFResearch/main/tools/elf_af_differential.py' -OutFile $Script

if (!(Test-Path $A7Dev)) { throw "A7 dev directory not found: $A7Dev" }
if (!(Test-Path $A7IIDev)) { throw "A7 II dev directory not found: $A7IIDev" }

& $Python $Script --self-test
if ($LASTEXITCODE -ne 0) { throw 'Differential scanner self-test failed.' }

& $Python $Script --a7-dev $A7Dev --a7ii-dev $A7IIDev --a7-label 'ILCE-7 firmware 3.20' --a7ii-label 'ILCE-7M2 firmware 4.01' --output (Join-Path $Project 'research\A7_vs_A7II_AF_differential.md') --json-output (Join-Path $Project 'research\A7_vs_A7II_AF_differential.json')
if ($LASTEXITCODE -ne 0) { throw 'A7/A7 II differential scan failed.' }
~~~

Upload only the two generated text reports to reports/ in this repository. Do not upload firmware images, extracted .so files, encryption keys, raw binary data, or updater packages.

## What is compared

The scanner selects AF-related functions by symbol name in each library. It matches functions only when their exact Itanium C++ mangled names are present in both builds.

For matched functions it records:

- Original virtual addresses and function sizes on both firmware versions.
- Decoded instruction counts and normalized instruction fingerprints.
- Normalized instruction-by-instruction differences.
- Direct calls and tail branches, including imported PLT symbols when resolvable.
- Immediate constants used by common ARM instructions, which helps surface changed parameter IDs and branch conditions.
- PC-relative literal-load references and relocation symbols.
- Relevant imported focus, AF, phase-detection, and lens symbols.

A C++ demangler is used when c++filt, llvm-cxxfilt, arm-linux-gnueabihf-c++filt, or the optional Python cxxfilt package is available. If no demangler is installed, mangled names remain valid matching keys and are reported as-is.

## Normalization and limitations

Instruction comparison normalizes direct branch destinations to symbol names or function-relative offsets. PC-relative literal addressing is represented without its firmware-specific displacement. Immediate constants are retained.

This avoids treating ordinary code layout shifts as functional changes while keeping many meaningful constants visible. It is not a full semantic equivalence proof. Compiler transformations, veneers, indirect calls, function pointers, stripped symbols, and code moved between libraries can produce unmatched or apparently different results.

An exact-name match does not prove that the matched functions have identical runtime behaviour. A name found on only one side does not prove a feature was removed; it may have been renamed, inlined, stripped, or relocated. A changed function is a candidate for manual disassembly review, not evidence of an AF improvement.

This scanner does not modify firmware, connect to a camera, execute updater packages, or identify the sensor image-analysis algorithm by assumption. A7 II findings must be interpreted alongside hardware differences between the camera generations.
