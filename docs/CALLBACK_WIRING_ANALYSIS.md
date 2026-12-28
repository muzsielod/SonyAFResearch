# Callback installation and event-table analysis

The tool tools/elf_callback_wiring.py is the next static pass after reports/A7_AF_event_deepdive.md.

It specifically investigates two remaining questions:

1. Where the libObj import of ScalarDaemonIf::setPostEventFunc is actually referenced. A direct BL/BLX call is not required if the function address is loaded and invoked indirectly.
2. How focus callback pointers are arranged inside libScalarDaemon's g_sdComEventList and g_sdComEventGroupList tables.

## Run locally

~~~powershell
$Project = 'C:\Users\Muzsi\Desktop\Projects\_A7_Improvements'
$Python = Join-Path $Project 'tools\fwtool-venv\Scripts\python.exe'
$Dev = Join-Path $Project 'extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev'
$Script = Join-Path $Project 'tools\elf_callback_wiring.py'
$Report = Join-Path $Project 'research\A7_AF_callback_wiring.md'
$Json = Join-Path $Project 'research\A7_AF_callback_wiring.json'

Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/muzsielod/SonyAFResearch/main/tools/elf_callback_wiring.py' -OutFile $Script

& $Python $Script --root $Dev --output $Report --json-output $Json
if ($LASTEXITCODE -ne 0) { throw "Callback wiring analysis failed: $LASTEXITCODE" }

Get-Item $Report, $Json | Select-Object FullName, Length, LastWriteTime
~~~

## What it reports

- PLT stub and GOT address for the callback setter imports.
- Direct calls and tail branches to those PLT stubs.
- PC-relative LDR and ADR references whose values resolve to setter PLT addresses or GOT slots.
- A short-window check for an indirect BLX/BX through the loaded register.
- Every dynamic relocation inside g_sdComEventList and g_sdComEventGroupList, expressed as a table-relative offset and target symbol.

The indirect-use check is deliberately conservative. A candidate pointer load is evidence to inspect, not proof of a callback installation. Table relocations prove that a table contains references, not that those entries have executed.

## Handling

Keep updater packages, extracted Sony libraries and full instruction dumps local. The generated report is metadata-only, but review it before committing. Do not upload proprietary firmware or binary payloads.
