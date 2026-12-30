[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$Worktree = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$ProjectRoot = Split-Path -Parent $Worktree
$Branch = 'muzsielod-research/phaseaf-tag-consumer'
$Python = Join-Path $ProjectRoot 'tools\fwtool-venv\Scripts\python.exe'
$A7II = Join-Path $ProjectRoot 'extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin'
$Previous = Join-Path $Worktree 'reports\A7II_PhaseAF_state_recorder_trace_v1.json'
$Prefix = Join-Path $Worktree 'reports\A7II_PhaseAF_dispatch_followup_v1'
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
foreach ($Path in @($Python, $A7II, $Previous)) {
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
$Log = Join-Path $LogDir ('phaseaf_dispatch_followup_' + (Get-Date -Format 'yyyyMMdd_HHmmss') + '.log')
$Failure = $null
try {
    Start-Transcript -LiteralPath $Log -Force | Out-Null
    Write-Host "PhaseAF dispatch follow-up; base HEAD $Head"
    & $Python -m unittest discover -s (Join-Path $Worktree 'tests') -p 'test_avcam_phaseaf_dispatch_followup_v1.py' -v
    if ($LASTEXITCODE -ne 0) { throw 'Regression tests failed.' }
    & $Python (Join-Path $Worktree 'tools\avcam_phaseaf_dispatch_followup_v1.py') `
        --a7ii $A7II --previous-report $Previous --output-prefix $Prefix
    if ($LASTEXITCODE -ne 0) { throw 'Firmware-backed analysis failed.' }
    $Check = @'
import json,sys
from pathlib import Path
r=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
expected=(12127544,"412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4")
x=r["input"]
assert x["verified"] and x["size"]==expected[0] and x["sha256"]==expected[1]
assert len(r["functions"])==4
fns={f["key"]:f for f in r["functions"]}
for key in ("state_conversion_helper_2F3444","timestamp_or_clock_helper_1BAC60","memory_or_copy_helper_4B6940","recorder_secondary_helper_237BC"):
 assert key in fns,key
loads=r["fixed_indexed_load_resolver"]["indexed_load_candidates"]
match=[v for v in loads if v["instruction"]=="0x230d22" and v["effective_file_offset"]=="0xb900b8"]
assert match,loads
assert match[0]["in_image"]
assert isinstance(match[0]["loaded_word"],str)
print("Validated A7 II image identity, four helper roots, and conditional-fallthrough indexed load at 0xB900B8.")
print("Indexed lookup word:",match[0]["loaded_word"])
print("Callback pointer-chain candidates:",len(r["callback_pointer_chains"]))
for f in r["functions"]:
 print(f["entry"],f["key"],"instructions",f["instruction_count"],"blocks",f["block_count"],"calls",len(f["direct_calls"]))
'@
    $CheckPath = Join-Path $env:TEMP 'validate_phaseaf_dispatch_followup_v1.py'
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
if (Test-Path -LiteralPath $Json) { $Files += 'reports/A7II_PhaseAF_dispatch_followup_v1.json' }
if (Test-Path -LiteralPath $Markdown) { $Files += 'reports/A7II_PhaseAF_dispatch_followup_v1.md' }
git add -- $Files
if ($LASTEXITCODE -ne 0) { throw 'git add failed.' }
git diff --cached --check
if ($LASTEXITCODE -ne 0) { throw 'Whitespace check failed; staged files retained.' }
git commit -m 'Publish PhaseAF dispatch follow-up trace'
if ($LASTEXITCODE -ne 0) { throw 'Commit failed; staged files retained.' }
git push origin "HEAD:refs/heads/$Branch"
if ($LASTEXITCODE -ne 0) { throw 'Push failed; local commit retained.' }
$Remaining = @(git status --porcelain --untracked-files=all)
if ($LASTEXITCODE -ne 0 -or $Remaining.Count -ne 0) {
    $Remaining | ForEach-Object { Write-Host $_ }
    throw 'Worktree is not clean after push.'
}
Write-Host "Published dispatch follow-up. Commit: $((git rev-parse HEAD).Trim())"
if ($Failure) { throw "Analysis failed; the sanitized run log was published. $Failure" }
