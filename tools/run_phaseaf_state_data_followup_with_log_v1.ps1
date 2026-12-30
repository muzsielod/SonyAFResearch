[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$Worktree = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$ProjectRoot = Split-Path -Parent $Worktree
$Branch = 'muzsielod-research/phaseaf-tag-consumer'
$Python = Join-Path $ProjectRoot 'tools\fwtool-venv\Scripts\python.exe'
$A7II = Join-Path $ProjectRoot 'extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin'
$Previous = Join-Path $Worktree 'reports\A7II_PhaseAF_dispatch_followup_v1.json'
$Prefix = Join-Path $Worktree 'reports\A7II_PhaseAF_state_data_followup_v1'
$Json = "$Prefix.json"
$Markdown = "$Prefix.md"
Set-Location -LiteralPath $Worktree
$Status = @(git status --porcelain --untracked-files=all)
if ($LASTEXITCODE -ne 0) { throw 'Git status failed.' }
if ($Status.Count -ne 0) { $Status | ForEach-Object { Write-Host $_ }; throw 'Worktree is not clean.' }
$Head = (git rev-parse HEAD).Trim()
$Remote = @(git ls-remote origin "refs/heads/$Branch")
if ($LASTEXITCODE -ne 0 -or $Remote.Count -ne 1) { throw 'Cannot verify remote branch head.' }
if ($Remote[0].Split([char]9)[0] -ne $Head) { throw 'Local worktree differs from remote. Fetch/reset the clean worktree first.' }
foreach ($Path in @($Python, $A7II, $Previous)) { if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { throw "Missing input: $Path" } }
foreach ($Path in @($Json, $Markdown)) { if (Test-Path -LiteralPath $Path) { throw "Refusing to overwrite: $Path" } }
$env:PYTHONDONTWRITEBYTECODE = '1'
if ([string]::IsNullOrWhiteSpace($env:PYTHONPATH)) { $env:PYTHONPATH = $Worktree } else { $env:PYTHONPATH = $Worktree + [IO.Path]::PathSeparator + $env:PYTHONPATH }
$LogDir = Join-Path $Worktree 'reports\run_logs'
New-Item -ItemType Directory -Force -Path $LogDir | Out-Null
$Log = Join-Path $LogDir ('phaseaf_state_data_followup_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.log')
$Failure = $null
try {
    Start-Transcript -LiteralPath $Log -Force | Out-Null
    Write-Host "PhaseAF state/data follow-up; base HEAD $Head"
    & $Python (Join-Path $Worktree 'tests\test_avcam_phaseaf_state_data_followup_v1.py')
    if ($LASTEXITCODE -ne 0) { throw 'Regression tests failed.' }
    & $Python (Join-Path $Worktree 'tools\avcam_phaseaf_state_data_followup_v1.py') --a7ii $A7II --previous-report $Previous --output-prefix $Prefix
    if ($LASTEXITCODE -ne 0) { throw 'Firmware-backed analysis failed.' }
    $Check = @'
import json,sys
from pathlib import Path
r=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
assert r["input"]["verified"] and r["input"]["size"]==12127544
assert r["input"]["sha256"]=="412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4"
t={x["name"]:x for x in r["state_mapping_tables"]}
assert len(t["state_mapping_table_2F3444"]["entries"])==4
assert len(t["state_mapping_table_2F3460"]["entries"])==3
assert r["shared_dispatch"]["cell"]=="0xb8d01c"
assert r["shared_dispatch"]["root_value"]=="0x43541000"
chain=r["shared_dispatch"]["member_chain"]
assert chain["first_member_value"]=="0x435410b4"
m={x["member_offset"]:x for x in chain["members"]}
assert m["0x1dc"]["cell_file_offset"]=="0x290"
assert r["s1_byte_store_target"]["source_cell"]=="0xb900b8"
assert r["s1_byte_store_target"]["value"]=="0x4403575b"
assert {f["key"] for f in r["functions"]}=={"state_input_source_1C9EDC","external_global_field_getter_1BAC60"}
print("Validated image identity, both state tables, shared root, +0x1DC member cell, and S1 byte-store target.")
for name,table in t.items(): print(name,[(x["index"],x["value"]) for x in table["entries"]])
for x in m.values(): print("member",x["member_offset"],"cell",x["cell_file_offset"],"value",x["value"],x.get("classification"))
print("S1 byte target",r["s1_byte_store_target"]["value"],"mapped",r["s1_byte_store_target"]["mapped_file_offset"])
'@
    $CheckPath = Join-Path $env:TEMP 'validate_phaseaf_state_data_followup_v1.py'
    [IO.File]::WriteAllText($CheckPath, $Check, [Text.UTF8Encoding]::new($false))
    & $Python $CheckPath $Json
    if ($LASTEXITCODE -ne 0) { throw 'Generated report validation failed.' }
} catch {
    $Failure = $_.Exception.Message
    Write-Host "RUN FAILED: $Failure"
} finally { try { Stop-Transcript | Out-Null } catch { } }
if (-not (Test-Path -LiteralPath $Log -PathType Leaf)) { throw "Missing transcript; failure: $Failure" }
$Text = [IO.File]::ReadAllText($Log).Replace($Worktree, '<WORKTREE>').Replace($ProjectRoot, '<PROJECT_ROOT>')
if ($env:USERNAME) { $Text = $Text.Replace($env:USERNAME, '<WINDOWS_USER>') }
if ($env:COMPUTERNAME) { $Text = $Text.Replace($env:COMPUTERNAME, '<COMPUTER>') }
$Text = [regex]::Replace($Text, '[ \t]+(?=\r?$)', '', [Text.RegularExpressions.RegexOptions]::Multiline).TrimEnd([char[]]@(13,10)) + [Environment]::NewLine
[IO.File]::WriteAllText($Log, $Text, [Text.UTF8Encoding]::new($false))
if (Test-Path -LiteralPath $Markdown) { $Clean=[IO.File]::ReadAllText($Markdown).TrimEnd([char[]]@(13,10))+[Environment]::NewLine; [IO.File]::WriteAllText($Markdown,$Clean,[Text.UTF8Encoding]::new($false)) }
$Files=@("reports/run_logs/$(Split-Path -Leaf $Log)")
if (Test-Path -LiteralPath $Json) { $Files+='reports/A7II_PhaseAF_state_data_followup_v1.json' }
if (Test-Path -LiteralPath $Markdown) { $Files+='reports/A7II_PhaseAF_state_data_followup_v1.md' }
git add -- $Files
if ($LASTEXITCODE -ne 0) { throw 'git add failed.' }
git diff --cached --check
if ($LASTEXITCODE -ne 0) { throw 'Whitespace check failed; staged files retained.' }
git commit -m 'Publish PhaseAF state data follow-up'
if ($LASTEXITCODE -ne 0) { throw 'Commit failed; staged files retained.' }
git push origin "HEAD:refs/heads/$Branch"
if ($LASTEXITCODE -ne 0) { throw 'Push failed; local commit retained.' }
$Remaining=@(git status --porcelain --untracked-files=all)
if ($LASTEXITCODE -ne 0 -or $Remaining.Count -ne 0) { $Remaining | ForEach-Object { Write-Host $_ }; throw 'Worktree is not clean after push.' }
Write-Host "Published state/data follow-up. Commit: $((git rev-parse HEAD).Trim())"
if ($Failure) { throw "Analysis failed; sanitized run log was published. $Failure" }
