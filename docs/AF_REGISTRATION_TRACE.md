# Targeted focus registration trace

Use tools/elf_af_registration_trace.py after reports/A7_AF_callback_wiring.md.

This pass narrows the next investigation to the two libraries that carry the AF UI/event boundary:

- libObj.so: ScalarView creation, event handling, special-open paths, and EventHandlerWrapper construction.
- libScalarDaemon.so: the post-event setter implementations, model event registration functions, focus-mode/autofocus-mode initializers, and SDComEvent construction/initialization.

It also identifies which named data object, if any, owns each focus-related relocation in the 0x001D2100–0x001D25C8 range. This is important because some focus and autofocus callback relocations occur outside g_sdComEventList.

## Run locally

~~~powershell
$Project = 'C:\Users\Muzsi\Desktop\Projects\_A7_Improvements'
$Python = Join-Path $Project 'tools\fwtool-venv\Scripts\python.exe'
$Dev = Join-Path $Project 'extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev'
$Script = Join-Path $Project 'tools\elf_af_registration_trace.py'
$Report = Join-Path $Project 'research\A7_AF_registration_trace.md'
$Json = Join-Path $Project 'research\A7_AF_registration_trace.json'

Invoke-WebRequest -Uri 'https://raw.githubusercontent.com/muzsielod/SonyAFResearch/main/tools/elf_af_registration_trace.py' -OutFile $Script

& $Python $Script --dev $Dev --output $Report --json-output $Json
if ($LASTEXITCODE -ne 0) { throw "AF registration trace failed: $LASTEXITCODE" }

Get-Item $Report, $Json | Select-Object FullName, Length, LastWriteTime
~~~

## What to inspect

1. In ScalarView::Create and the selected ScalarView paths, look for a call to ScalarDaemonIf::setPostEventFunc and identify the callback function address passed in R0.
2. In ScalarDaemonIf::setPostEventFunc and ScalarDaemon::setPostEventFunc, verify how the callback pointer is forwarded and stored.
3. In SystemModelGroup::registerAllModelEvents and SystemModel::registerModelEvents, identify the sequence that installs the focus-mode and autofocus-mode event observers.
4. Use relocation ownership around 0x001D22xx–0x001D24xx to determine which static registration object contains those entries.

## Output hygiene

The script writes symbol names, disassembly, relocation addresses and metadata only. It does not write the firmware files or copy raw data sections into the report. Keep updater files and extracted ELF libraries local; inspect generated reports before committing them.
