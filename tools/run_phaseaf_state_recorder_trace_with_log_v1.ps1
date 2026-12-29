[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$Worktree = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$ProjectRoot = Split-Path -Parent $Worktree
$Branch = 'muzsielod-research/phaseaf-tag-consumer'
$Python = Join-Path $ProjectRoot 'tools\fwtool-venv\Scripts\python.exe'
$A7 = Join-Path $ProjectRoot 'extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin'
$A7II = Join-Path $ProjectRoot 'extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin'
$Catalogue = Join-Path $Worktree 'reports\A7_AF_avcam_rtti_trace_v2.json'
$Codeflow = Join-Path $Worktree 'reports\A7_AF_avcam_state_codeflow_xrefs_v1.json'
$Previous = Join-Path $Worktree 'reports\A7II_PhaseAF_helper_trace_v1.json'
$Prefix = Join-Path $Worktree 'reports\A7II_PhaseAF_state_recorder_trace_v1'
$Json = "$Prefix.json"
$Markdown = "$Prefix.md"
Set-Location -LiteralPath $Worktree

$Status = @(git status --porcelain --untracked-files=all)
if ($LASTEXITCODE -ne 0) { throw 'Git status failed.' }
if ($Status.Count -ne 0) {
    $Status | ForEach-Object { Write-Host $_ }
    throw 'Worktree is not clean. Preserve and commit or move local changes before running.'
}
$Head = (git rev-parse HEAD).Trim()
if ($LASTEXITCODE -ne 0) { throw 'Cannot read local HEAD.' }
$Remote = @(git ls-remote origin "refs/heads/$Branch")
if ($LASTEXITCODE -ne 0 -or $Remote.Count -ne 1) { throw 'Cannot verify remote branch head.' }
if ($Remote[0].Split([char]9)[0] -ne $Head) { throw 'Local worktree differs from the remote branch. Fetch/reset the clean worktree first.' }
foreach ($Path in @($Python, $A7, $A7II, $Catalogue, $Codeflow, $Previous)) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { throw "Missing input: $Path" }
}
foreach ($Path in @($Json, $Markdown)) {
    if (Test-Path -LiteralPath $Path) { throw "Refusing to overwrite existing output: $Path" }
}
$env:PYTHONDONTWRITEBYTECODE = '1'
if ([string]::IsNullOrWhiteSpace($env:PYTHONPATH)) {
    $env:PYTHONPATH = $Worktree
} else {
    $env:PYTHONPATH = $Worktree + [IO.Path]::PathSeparator + $env:PYTHONPATH
}
$LogDir = Join-Path $Worktree 'reports\run_logs'
New-Item -ItemType Directory -Force -Path $LogDir | Out-Null
$Log = Join-Path $LogDir ('phaseaf_state_recorder_trace_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.log')
$Failure = $null
try {
    Start-Transcript -LiteralPath $Log -Force | Out-Null
    Write-Host "PhaseAF state/recorder trace; base HEAD $Head"
    & $Python (Join-Path $Worktree 'tests\test_avcam_phaseaf_state_recorder_trace_v1.py')
    if ($LASTEXITCODE -ne 0) { throw 'Regression tests failed.' }
    & $Python (Join-Path $Worktree 'tools\avcam_phaseaf_state_recorder_trace_v1.py') `
        --a7 $A7 --a7ii $A7II --catalogue $Catalogue --codeflow $Codeflow `
        --helper-report $Previous --output-prefix $Prefix
    if ($LASTEXITCODE -ne 0) { throw 'Firmware-backed analysis failed.' }
    $Check = @'
import json,sys
from pathlib import Path
r=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
expected={"a7":(10884172,"2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54"),"a7ii":(12127544,"412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4")}
for key,(size,digest) in expected.items():
 x=r[key]["input"]
 assert x["verified"] and x["size"]==size and x["sha256"]==digest
assert r["a7"]["s1_tbb_dispatch"]["entry_count"]==7
assert len(r["a7"]["s1_tbb_dispatch"]["entries"])==7
fns={f["key"]:f for f in r["a7ii"]["functions"]}
for key in ("state_init_target_2F3460","state_init_tail_target_631114","called_helper_5DD8EC","recorder_helper_23848","recorder_helper_230C54","recorder_helper_230C98","recorder_helper_23784","recorder_helper_237A0","recorder_helper_23864","phaseaf_shared_helper_5FF824","global_value_getter_2F09D0","S1_helper_230CF4"):
 assert key in fns,key
caller=fns["S1_helper_230CF4"]
resolved={x["file_offset"] for x in caller["pc_add_targets"]}
assert {"0x8fe160","0xb87880"}.issubset(resolved),resolved
cells={x["effective_file_offset"] for x in caller["indexed_load_candidates"]}
assert "0xb906b8" in cells,cells
strings={x["offset"] for x in r["a7ii"]["raw_offset_string_candidates"]}
assert {"0x8f013a","0x8f0313"}.issubset(strings),strings
print("Validated both AV-CAM identities, seven A7 TBB entries, 12 A7 II roots, resolved global bases, indexed cell, and raw string offsets.")
for f in r["a7ii"]["functions"]:
 print(f["entry"],f["key"],"instructions",f["instruction_count"],"blocks",f["block_count"],"calls",len(f["direct_calls"]),"ADD-PC",len(f["pc_add_targets"]))
print("Raw strings:")
for x in r["a7ii"]["raw_offset_string_candidates"]:print(x["offset"],"printable",x["printable"],"text",x["text"])
'@
    $CheckPath = Join-Path $env:TEMP 'validate_phaseaf_state_recorder_trace_v1.py'
    [IO.File]::WriteAllText($CheckPath, $Check, [Text.UTF8Encoding]::new($false))
    & $Python $CheckPath $Json
    if ($LASTEXITCODE -ne 0) { throw 'Generated report validation failed.' }
} catch {
    $Failure = $_.Exception.Message
    Write-Host "RUN FAILED: $Failure"
} finally {
    try { Stop-Transcript | Out-Null } catch { }
}
if (-not (Test-Path -LiteralPath $Log -PathType Leaf)) { throw "Missing transcript; failure: $Failure" }
$Text = [IO.File]::ReadAllText($Log)
$Text = $Text.Replace($Worktree, '<WORKTREE>').Replace($ProjectRoot, '<PROJECT_ROOT>')
if ($env:USERNAME) { $Text = $Text.Replace($env:USERNAME, '<WINDOWS_USER>') }
if ($env:COMPUTERNAME) { $Text = $Text.Replace($env:COMPUTERNAME, '<COMPUTER>') }
$Text = [regex]::Replace($Text, '[ \t]+(?=\r?$)', '', [Text.RegularExpressions.RegexOptions]::Multiline).TrimEnd([char[]]@(13,10)) + [Environment]::NewLine
[IO.File]::WriteAllText($Log, $Text, [Text.UTF8Encoding]::new($false))
if (Test-Path -LiteralPath $Markdown) {
    $Clean = [IO.File]::ReadAllText($Markdown).TrimEnd([char[]]@(13,10)) + [Environment]::NewLine
    [IO.File]::WriteAllText($Markdown, $Clean, [Text.UTF8Encoding]::new($false))
}
$Files = @("reports/run_logs/$(Split-Path -Leaf $Log)")
if (Test-Path -LiteralPath $Json) { $Files += 'reports/A7II_PhaseAF_state_recorder_trace_v1.json' }
if (Test-Path -LiteralPath $Markdown) { $Files += 'reports/A7II_PhaseAF_state_recorder_trace_v1.md' }
git add -- $Files
if ($LASTEXITCODE -ne 0) { throw 'git add failed.' }
git diff --cached --check
if ($LASTEXITCODE -ne 0) { throw 'Whitespace check failed; staged files retained.' }
git commit -m 'Publish PhaseAF state and recorder helper trace'
if ($LASTEXITCODE -ne 0) { throw 'Commit failed; staged files retained.' }
git push origin "HEAD:refs/heads/$Branch"
if ($LASTEXITCODE -ne 0) { throw 'Push failed; local commit retained.' }
$Remaining = @(git status --porcelain --untracked-files=all)
if ($LASTEXITCODE -ne 0 -or $Remaining.Count -ne 0) {
    $Remaining | ForEach-Object { Write-Host $_ }
    throw 'Worktree is not clean after push.'
}
Write-Host "Published state/recorder trace. Commit: $((git rev-parse HEAD).Trim())"
if ($Failure) { throw "Analysis failed; the sanitized run log was published. $Failure" }
