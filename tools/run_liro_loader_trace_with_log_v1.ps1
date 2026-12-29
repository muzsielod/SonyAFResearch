[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$Worktree = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$ProjectRoot = Split-Path -Parent $Worktree
$Branch = 'muzsielod-research/phaseaf-tag-consumer'
$Python = Join-Path $ProjectRoot 'tools\fwtool-venv\Scripts\python.exe'
$A7Dev = Join-Path $ProjectRoot 'extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev'
$A7IIDev = Join-Path $ProjectRoot 'extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev'
$OutputPrefix = Join-Path $Worktree 'reports\A7II_LIRO_loader_trace_v1'
$JsonPath = "$OutputPrefix.json"
$MarkdownPath = "$OutputPrefix.md"

Set-Location $Worktree

# Refuse to overwrite local work or prior outputs.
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
    throw 'Untracked files exist. Nothing will be overwritten.'
}

if (Test-Path $JsonPath) { throw "Refusing to overwrite existing report: $JsonPath" }
if (Test-Path $MarkdownPath) { throw "Refusing to overwrite existing report: $MarkdownPath" }
if (-not (Test-Path $Python)) { throw "Python environment not found: $Python" }
if (-not (Test-Path $A7Dev)) { throw "A7 firmware dev directory not found: $A7Dev" }
if (-not (Test-Path $A7IIDev)) { throw "A7 II firmware dev directory not found: $A7IIDev" }

$RequiredInputs = @(
    (Join-Path $A7Dev 'nflasha15_unpacked_unpacked\bin\im.elf'),
    (Join-Path $A7Dev 'nflasha15_unpacked_unpacked\kmod\liro.ko'),
    (Join-Path $A7IIDev 'nflasha15_unpacked_unpacked\bin\im.elf'),
    (Join-Path $A7IIDev 'nflasha15_unpacked_unpacked\kmod\liro.ko')
)
foreach ($InputPath in $RequiredInputs) {
    if (-not (Test-Path $InputPath -PathType Leaf)) {
        throw "Required firmware analysis input is missing: $InputPath"
    }
}

$env:PYTHONDONTWRITEBYTECODE = '1'
$ExistingPythonPath = $env:PYTHONPATH
if ([string]::IsNullOrWhiteSpace($ExistingPythonPath)) {
    $env:PYTHONPATH = $Worktree
} else {
    $env:PYTHONPATH = $Worktree + [System.IO.Path]::PathSeparator + $ExistingPythonPath
}
$LogDirectory = Join-Path $Worktree 'reports\run_logs'
New-Item -ItemType Directory -Force -Path $LogDirectory | Out-Null
$Timestamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$LogPath = Join-Path $LogDirectory "liro_loader_trace_$Timestamp.log"
if (Test-Path $LogPath) { throw "Refusing to overwrite existing run log: $LogPath" }

try {
    Start-Transcript -LiteralPath $LogPath -Force | Out-Null

    Write-Host 'SonyAFResearch LIRO / AV-CAM loader trace'
    Write-Host "Timestamp: $(Get-Date -Format o)"
    Write-Host "Branch target: $Branch"
    Write-Host 'Mode: read-only static analysis. Firmware inputs are not modified.'

    $TestFiles = @(
        'test_liro_loader_trace_v1.py',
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
    Write-Host '=== LIRO LOADER TRACE ==='
    $TraceArguments = @(
        (Join-Path $Worktree 'tools\liro_loader_trace_v1.py'),
        '--a7-dev-root', $A7Dev,
        '--a7ii-dev-root', $A7IIDev,
        '--output-prefix', $OutputPrefix
    )
    & $Python @TraceArguments
    if ($LASTEXITCODE -ne 0) { throw 'LIRO loader trace failed.' }

    Write-Host ''
    Write-Host '=== REPORT VALIDATION ==='
    $Validation = @'
import json
import sys
from pathlib import Path

path = Path(sys.argv[1])
report = json.loads(path.read_text(encoding="utf-8"))
expected = {
    "a7": {
        "im.elf": (23108, "1878e474c04fea3599657e60e67b12ac529195d74244a50884d7f6a5ff179a7d"),
        "liro.ko": (65160, "7846c11c02d81397284abe6822d00749c45797a3abbb04369004a4b041016a1d"),
    },
    "a7ii": {
        "im.elf": (23168, "33d629a30d02d5d3cc93ccd7efdabb6e68f39cda494d6f5765d043aa1ef295ff"),
        "liro.ko": (64632, "901b1e9186680ca3660bb23863de85db073852fd0873b70b4cd4f3e34bb210c6"),
    },
}
required_functions = {
    "liro_init", "init_module", "liro_proc_init", "liro_resume",
    "liro_suspend", "get_cp_start", "liro_enable_hook", "liro_disable_hook",
}
for model in ("a7", "a7ii"):
    files = report[model]["files"]
    for filename, (size, digest) in expected[model].items():
        item = files[filename]
        assert item["size"] == size, (model, filename, item["size"])
        assert item["sha256"] == digest, (model, filename, item["sha256"])
    im = files["im.elf"]
    assert any("fn=/system/av-cam.bin" in x["text"] for x in im["strings"])
    assert any("adr=0x%x" in x["text"] for x in im["strings"])
    liro = files["liro.ko"]
    names = {x["name"] for x in liro["function_symbols"]}
    assert required_functions <= names, (model, sorted(required_functions - names))
    parameters = "\n".join(liro["parameters"])
    assert "parmtype=adr:uint" in parameters
    assert "parmtype=load:int" in parameters
    print(
        report[model]["label"],
        "input hashes verified;",
        "im.elf string refs =", len(im["string_xrefs"]),
        "; LIRO functions =", len(liro["function_symbols"]),
        "; loader-string relocations =", len(liro["string_relocations"]),
    )
print("REPORT VALIDATION PASSED")
print("Tool SHA256:", report["tool"]["sha256"])
'@
    $ValidationPath = Join-Path $env:TEMP 'validate_liro_loader_trace_v1.py'
    [System.IO.File]::WriteAllText(
        $ValidationPath,
        $Validation,
        [System.Text.UTF8Encoding]::new($false)
    )
    & $Python $ValidationPath $JsonPath
    if ($LASTEXITCODE -ne 0) { throw 'Report validation failed.' }

    Write-Host ''
    Write-Host '=== GENERATED REPORTS ==='
    Write-Host 'reports/A7II_LIRO_loader_trace_v1.json'
    Write-Host 'reports/A7II_LIRO_loader_trace_v1.md'
    Write-Host 'The JSON records input hashes, executable sections, instruction-reference candidates, function symbols, relocations, and disassembly.'
    Write-Host 'Candidate references in im.elf require control-flow review; this report does not apply relocations.'
    Write-Host 'Analysis and report validation completed.'
}
finally {
    try { Stop-Transcript | Out-Null } catch {}
}

# Remove machine-specific identifiers from the transcript before publication.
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
$FilesToAdd = @(
    'reports/A7II_LIRO_loader_trace_v1.json',
    'reports/A7II_LIRO_loader_trace_v1.md',
    $LogRelative
)
foreach ($relative in $FilesToAdd) {
    $full = Join-Path $Worktree ($relative -replace '/', '\')
    if (-not (Test-Path $full -PathType Leaf)) { throw "File to publish is missing: $relative" }
}

git diff --check
if ($LASTEXITCODE -ne 0) { throw 'git diff --check failed.' }

Write-Host ''
Write-Host '=== STAGE EXACT TEXTUAL REPORTS AND RUN LOG ==='
git add -- $FilesToAdd
if ($LASTEXITCODE -ne 0) { throw 'git add failed.' }

Write-Host ''
Write-Host '=== COMMIT REPORTS AND LOG ==='
git commit -m 'Add LIRO loader trace reports and run log'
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

Write-Host ''
Write-Host 'SUCCESS: reports and sanitized full run log committed and pushed.'
Write-Host "Commit: $Commit"
Write-Host "Log: $LogRelative"
Write-Host "Branch: $Branch"
Write-Host 'No proprietary firmware files were added; analysis inputs were read only.'
