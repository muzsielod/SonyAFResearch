[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$Worktree = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$ProjectRoot = Split-Path -Parent $Worktree
$Branch = 'muzsielod-research/phaseaf-tag-consumer'
$Python = Join-Path $ProjectRoot 'tools\fwtool-venv\Scripts\python.exe'
$A7Image = Join-Path $ProjectRoot 'extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin'
$A7IIImage = Join-Path $ProjectRoot 'extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin'
$Catalogue = Join-Path $Worktree 'reports\A7_AF_avcam_rtti_trace_v2.json'
$Codeflow = Join-Path $Worktree 'reports\A7_AF_avcam_state_codeflow_xrefs_v1.json'
$OutputPrefix = Join-Path $Worktree 'reports\A7II_PhaseAF_ctor_idiom_trace_v1'
$JsonPath = "$OutputPrefix.json"
$MarkdownPath = "$OutputPrefix.md"

Set-Location $Worktree

$TrackedChanges = @(git status --porcelain --untracked-files=no)
if ($LASTEXITCODE -ne 0) { throw 'Could not inspect tracked Git changes.' }
if ($TrackedChanges.Count -ne 0) {
    $TrackedChanges | ForEach-Object { Write-Host $_ }
    throw 'Tracked changes exist. Nothing will be reset or overwritten.'
}

$Untracked = @(git ls-files --others --exclude-standard)
if ($LASTEXITCODE -ne 0) { throw 'Could not inspect untracked files.' }
if ($Untracked.Count -ne 0) {
    $Untracked | ForEach-Object { Write-Host $_ }
    throw 'Untracked files exist. Nothing will be reset or overwritten.'
}

if (Test-Path $JsonPath) { throw "Refusing to overwrite existing report: $JsonPath" }
if (Test-Path $MarkdownPath) { throw "Refusing to overwrite existing report: $MarkdownPath" }
if (-not (Test-Path $Python -PathType Leaf)) { throw "Python environment not found: $Python" }
foreach ($InputPath in @($A7Image, $A7IIImage, $Catalogue, $Codeflow)) {
    if (-not (Test-Path $InputPath -PathType Leaf)) {
        throw "Required input is missing: $InputPath"
    }
}

$env:PYTHONDONTWRITEBYTECODE = '1'
if ([string]::IsNullOrWhiteSpace($env:PYTHONPATH)) {
    $env:PYTHONPATH = $Worktree
} else {
    $env:PYTHONPATH = $Worktree + [System.IO.Path]::PathSeparator + $env:PYTHONPATH
}

$LogDirectory = Join-Path $Worktree 'reports\run_logs'
New-Item -ItemType Directory -Force -Path $LogDirectory | Out-Null
$Timestamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$LogPath = Join-Path $LogDirectory "phaseaf_ctor_idiom_trace_$Timestamp.log"
if (Test-Path $LogPath) { throw "Refusing to overwrite existing run log: $LogPath" }

$RunError = $null
try {
    Start-Transcript -LiteralPath $LogPath -Force | Out-Null

    Write-Host 'SonyAFResearch PhaseAF constructor-idiom trace'
    Write-Host "Timestamp: $(Get-Date -Format o)"
    Write-Host "Branch target: $Branch"
    Write-Host 'Mode: read-only static analysis. AV-CAM images are not modified.'

    $TestFiles = @(
        'test_avcam_phaseaf_ctor_idiom_trace_v1.py',
        'test_avcam_phaseaf_trace_v1.py',
        'test_avcam_vptr_init_probe_v1.py'
    )
    foreach ($TestFile in $TestFiles) {
        Write-Host ''
        Write-Host "=== REGRESSION: $TestFile ==="
        & $Python (Join-Path $Worktree "tests\$TestFile")
        if ($LASTEXITCODE -ne 0) { throw "Regression suite failed: $TestFile" }
    }

    Write-Host ''
    Write-Host '=== SEEDED PC-RELATIVE THUMB V_PTR CONSTRUCTION TRACE ==='
    $TraceArguments = @(
        (Join-Path $Worktree 'tools\avcam_phaseaf_ctor_idiom_trace_v1.py'),
        '--a7', $A7Image,
        '--a7ii', $A7IIImage,
        '--catalogue', $Catalogue,
        '--codeflow', $Codeflow,
        '--output-prefix', $OutputPrefix
    )
    & $Python @TraceArguments
    if ($LASTEXITCODE -ne 0) { throw 'PhaseAF constructor-idiom scan failed.' }

    Write-Host ''
    Write-Host '=== REPORT VALIDATION ==='
    $Validation = @'
import json
import sys
from pathlib import Path

report = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
expected = {
    "a7": (10884172, "2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54"),
    "a7ii": (12127544, "412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4"),
}
for model in ("a7", "a7ii"):
    item = report[model]
    size, digest = expected[model]
    assert item["input"]["size"] == size, (model, item["input"]["size"])
    assert item["input"]["sha256"] == digest, (model, item["input"]["sha256"])
    assert item["validated_sequence_count"] >= 0
    assert item["seed_entry_count"] >= item["validated_sequence_count"]
print("Input identities and report structure validated.")
print("RTTI catalogue SHA256:", report["catalogue"]["sha256"])
print("Seeded code-flow SHA256:", report["codeflow"]["sha256"])
for model in ("a7", "a7ii"):
    item = report[model]
    print(
        item["label"],
        "seeds =", item["seed_entry_count"],
        "; validated =", item["validated_sequence_count"],
        "; PhaseAF vptr matches =", item["phaseaf_vptr_match_count"],
        "; MarioAfc calibrations =", item["marioafc_vptr_match_count"],
    )
    known = "0x228210" if model == "a7" else "0x2f6334"
    found = any(x["candidate_offset"] == known for x in item["marioafc_calibration_matches"])
    print("Known MarioAfc Tracking entry", known, "resolved =", found)
    if not found:
        print("WARNING: known MarioAfc calibration entry did not resolve; review PC/table calculation before interpretation.")
print("REPORT VALIDATION PASSED")
print("Tool SHA256:", report["tool"]["sha256"])
'@
    $ValidationPath = Join-Path $env:TEMP 'validate_phaseaf_ctor_idiom_trace_v1.py'
    [System.IO.File]::WriteAllText(
        $ValidationPath,
        $Validation,
        [System.Text.UTF8Encoding]::new($false)
    )
    & $Python $ValidationPath $JsonPath
    if ($LASTEXITCODE -ne 0) { throw 'Report validation failed.' }

    Write-Host ''
    Write-Host 'Only RTTI method entries and direct Thumb BL targets from the existing seeded trace were examined.'
    Write-Host 'Vptr and parent-slot matches are static constructor-pattern evidence only, not caller reachability.'
}
catch {
    $RunError = $_.Exception.Message
    Write-Host "RUN FAILED: $RunError"
}
finally {
    try { Stop-Transcript | Out-Null } catch {}
}

if (-not (Test-Path $LogPath -PathType Leaf)) {
    throw "Transcript was not created; no run log can be published. Cause: $RunError"
}
$TranscriptText = [System.IO.File]::ReadAllText($LogPath)
$TranscriptText = $TranscriptText.Replace($Worktree, '<WORKTREE>')
$TranscriptText = $TranscriptText.Replace($ProjectRoot, '<PROJECT_ROOT>')
if ($env:USERNAME) { $TranscriptText = $TranscriptText.Replace($env:USERNAME, '<WINDOWS_USER>') }
if ($env:COMPUTERNAME) { $TranscriptText = $TranscriptText.Replace($env:COMPUTERNAME, '<COMPUTER>') }
[System.IO.File]::WriteAllText(
    $LogPath,
    $TranscriptText,
    [System.Text.UTF8Encoding]::new($false)
)

$LogRelative = "reports/run_logs/$(Split-Path -Leaf $LogPath)"
if (-not (Test-Path $LogPath -PathType Leaf)) {
    throw 'The transcript was not created; there is no run log to publish.'
}
$FilesToAdd = @($LogRelative)
foreach ($ReportPath in @('reports/A7II_PhaseAF_ctor_idiom_trace_v1.json',
                          'reports/A7II_PhaseAF_ctor_idiom_trace_v1.md')) {
    $full = Join-Path $Worktree ($ReportPath -replace '/', '\')
    if (Test-Path $full -PathType Leaf) { $FilesToAdd += $ReportPath }
}

git add -- $FilesToAdd
if ($LASTEXITCODE -ne 0) { throw 'git add failed.' }

git diff --cached --check
if ($LASTEXITCODE -ne 0) { throw 'git diff --cached --check failed.' }

Write-Host ''
Write-Host '=== COMMIT RUN LOG AND ANY GENERATED REPORTS ==='
git commit -m 'Add PhaseAF constructor idiom trace and run log'
if ($LASTEXITCODE -ne 0) { throw 'git commit failed. The local staged inputs are retained.' }

Write-Host ''
Write-Host '=== PUSH TO RESEARCH BRANCH ==='
git push origin "HEAD:refs/heads/$Branch"
if ($LASTEXITCODE -ne 0) { throw 'git push failed. The local commit is retained and can be pushed later.' }

$Commit = (git rev-parse HEAD).Trim()
if ($LASTEXITCODE -ne 0) { throw 'Could not read the completed commit ID.' }
$Remaining = @(git status --porcelain --untracked-files=all)
if ($LASTEXITCODE -ne 0) { throw 'Could not verify the final worktree status.' }
if ($Remaining.Count -ne 0) {
    $Remaining | ForEach-Object { Write-Host $_ }
    throw 'The post-push worktree is not clean.'
}

Write-Host 'SUCCESS: PhaseAF constructor-idiom JSON, Markdown, and sanitized full run log committed and pushed.'
Write-Host "Commit: $Commit"
Write-Host "Log: $LogRelative"
Write-Host "Branch: $Branch"
Write-Host 'No proprietary firmware binaries were added; AV-CAM inputs were opened read-only.'
if ($RunError) {
    throw "Run failed, but the sanitized transcript was committed and pushed: $LogRelative. Cause: $RunError"
}
