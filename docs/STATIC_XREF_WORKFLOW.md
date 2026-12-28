# Local static ELF cross-reference workflow

The scanner at tools/elf_crossref.py reads locally extracted ARM ELF files only. It does not modify firmware, launch Sony updaters, connect to the camera, or upload firmware.

## Run on the A7 A15 and A16 partitions

Use the existing project virtual environment, which already has pyelftools and capstone installed:

~~~powershell
$Project = 'C:\Users\Muzsi\Desktop\Projects\_A7_Improvements'
$Python = Join-Path $Project 'tools\fwtool-venv\Scripts\python.exe'
$Dev = Join-Path $Project 'extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev'
$Report = Join-Path $Project 'research\A7_AF_cross_library_xrefs.md'
$Json = Join-Path $Project 'research\A7_AF_cross_library_xrefs.json'

& $Python (Join-Path $Project 'tools\elf_crossref.py') --root $Dev --output $Report --json-output $Json
if ($LASTEXITCODE -ne 0) { throw "ELF cross-reference scan failed: $LASTEXITCODE" }
Get-Item $Report, $Json | Select-Object FullName, Length, LastWriteTime
~~~

Scanning the dev directory covers both A15 and A16. The scanner searches for:

- post-event callback setter and global callback pointer;
- event observer, event ID registration, and event-dispatch symbols;
- focus and autofocus event callbacks and their parameter/event lists;
- phase-detection and focus-area adapter functions.

## Output and handling

- Keep Sony firmware images, extracted libraries, and raw disassembly local.
- The reports contain symbol names, addresses, relocation/call references, and candidate data-pointer locations; they deliberately omit instruction dumps and firmware bytes.
- Review generated reports before committing them. Do not publish material that reproduces substantial proprietary firmware content.
- Imports and relocations show link-time references, not proof of runtime execution. Pointer matches are heuristic and require validation.
- No static match does not prove that a callback is never installed.
