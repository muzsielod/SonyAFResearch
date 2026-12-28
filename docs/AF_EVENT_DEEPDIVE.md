# Targeted AF event-wiring analysis

The script tools/elf_event_deepdive.py follows up on reports/A7_AF_cross_library_xrefs.md. It focuses on the unresolved callback installation path and the focus-event callback tables.

## Run locally

The existing Python virtual environment already contains pyelftools and capstone.

~~~powershell
$Project = 'C:\Users\Muzsi\Desktop\Projects\_A7_Improvements'
$Python = Join-Path $Project 'tools\fwtool-venv\Scripts\python.exe'
$Dev = Join-Path $Project 'extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev'
$Script = Join-Path $Project 'tools\elf_event_deepdive.py'
$Report = Join-Path $Project 'research\A7_AF_event_deepdive.md'
$Json = Join-Path $Project 'research\A7_AF_event_deepdive.json'

Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/muzsielod/SonyAFResearch/main/tools/elf_event_deepdive.py' -OutFile $Script

& $Python $Script --root $Dev --output $Report --json-output $Json
if ($LASTEXITCODE -ne 0) { throw "AF event deep-dive failed: $LASTEXITCODE" }

Get-Item $Report, $Json | Select-Object FullName, Length, LastWriteTime
~~~

## What it adds

- Maps relevant imported functions to ARM PLT stubs and GOT slots.
- Searches defined functions for direct calls and tail branches to those stubs.
- Checks PC-relative loads that may access relevant import GOT slots.
- Reports dynamic relocations involving focus/autofocus event callbacks and event-list data.
- Lists named data objects near the previously identified focus event tables.
- Identifies relevant callback, event-dispatch, registration, and ScalarView function definitions.

## Output handling

The report contains symbol names, addresses, sizes, relocations and call-site metadata. It deliberately omits firmware bytes and instruction dumps. Review the report before committing it; keep extracted Sony libraries and all raw disassembly local.

Imports are not proof of execution. A candidate GOT load is not proof of an indirect call. A callback relocation identifies a stored callback pointer but does not prove when or whether the associated registration is active.
