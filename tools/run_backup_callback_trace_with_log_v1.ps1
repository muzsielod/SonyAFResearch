[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$Worktree = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$ProjectRoot = Split-Path -Parent $Worktree
$Branch = 'muzsielod-research/phaseaf-tag-consumer'
$Python = Join-Path $ProjectRoot 'tools\fwtool-venv\Scripts\python.exe'
$A7Dev = Join-Path $ProjectRoot 'extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev'
$A7IIDev = Join-Path $ProjectRoot 'extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev'

Set-Location $Worktree

$ExpectedReports = @(
    'reports/A7II_backup_kernel_message_trace_v1.json',
    'reports/A7II_backup_kernel_message_trace_v1.md',
    'reports/A7II_backup_osal_callback_trace_v1.json',
    'reports/A7II_backup_osal_callback_trace_v1.md',
    'reports/A7II_libbackup_sync_msg_trace_v1.json',
    'reports/A7II_libbackup_sync_msg_trace_v1.md',
    'reports/A7II_osal_backup_message_scan_v1.json',
    'reports/A7II_osal_backup_message_scan_v1.md',
    'reports/A7II_backup_callback_function_trace_v1.json',
    'reports/A7II_backup_callback_function_trace_v1.md'
) | Sort-Object

$TrackedChanges = @(git status --porcelain --untracked-files=no)
if ($LASTEXITCODE -ne 0) { throw 'Could not inspect tracked Git changes.' }
if ($TrackedChanges.Count -ne 0) {
    $TrackedChanges | ForEach-Object { Write-Host $_ }
    throw 'Tracked changes exist. Nothing will be reset or overwritten.'
}

$ActualBefore = @(
    git status --porcelain --untracked-files=all |
    ForEach-Object { $_.Substring(3) } |
    Sort-Object
)
if ($LASTEXITCODE -ne 0) { throw 'Could not inspect the worktree.' }

$Difference = Compare-Object -ReferenceObject $ExpectedReports -DifferenceObject $ActualBefore
if ($Difference) {
    $Difference | Format-Table
    throw 'The untracked reports do not match the ten expected files. Nothing will be overwritten.'
}

foreach ($relative in $ExpectedReports) {
    if (-not (Test-Path (Join-Path $Worktree ($relative -replace '/', '\')))) {
        throw "Expected report is missing: $relative"
    }
}

if (-not (Test-Path $Python)) { throw "Python environment not found: $Python" }
if (-not (Test-Path $A7Dev)) { throw "A7 firmware directory not found: $A7Dev" }
if (-not (Test-Path $A7IIDev)) { throw "A7 II firmware directory not found: $A7IIDev" }

$env:PYTHONDONTWRITEBYTECODE = '1'

$LogDirectory = Join-Path $Worktree 'reports\run_logs'
New-Item -ItemType Directory -Force -Path $LogDirectory | Out-Null
$Timestamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$LogPath = Join-Path $LogDirectory "backup_callback_trace_$Timestamp.log"
if (Test-Path $LogPath) { throw "Log already exists: $LogPath" }

try {
    Start-Transcript -LiteralPath $LogPath -Force | Out-Null

    Write-Host 'SonyAFResearch callback analysis run'
    Write-Host "Timestamp: $(Get-Date -Format o)"
    Write-Host "Branch: $Branch"
    Write-Host 'Mode: read-only static analysis. Firmware files are not modified.'

    $TestFiles = @(
        'test_backup_callback_function_trace_v1.py',
        'test_backup_osal_callback_trace_v1.py',
        'test_backup_kernel_message_trace_v1.py',
        'test_osal_backup_message_scan_v1.py',
        'test_libbackup_sync_msg_trace_v1.py',
        'test_libbackup_dispatch_trace_v1.py',
        'test_libbackup_function_trace_v1.py',
        'test_backup_symbol_provider_scan_v1.py'
    )

    foreach ($TestFile in $TestFiles) {
        Write-Host ''
        Write-Host "=== REGRESSION: $TestFile ==="
        & $Python (Join-Path $Worktree "tests\$TestFile")
        if ($LASTEXITCODE -ne 0) { throw "Regression suite failed: $TestFile" }
    }

    $OutputPrefix = Join-Path $Worktree 'reports\A7II_backup_callback_function_trace_v1'
    Write-Host ''
    Write-Host '=== CALLBACK FUNCTION AND OSAL DISPATCH TRACE ==='
    $TraceArguments = @(
        (Join-Path $Worktree 'tools\backup_callback_function_trace_v1.py'),
        '--a7-dev-root', $A7Dev,
        '--a7ii-dev-root', $A7IIDev,
        '--output-prefix', $OutputPrefix
    )
    & $Python @TraceArguments
    if ($LASTEXITCODE -ne 0) { throw 'Callback function trace failed.' }

    Write-Host ''
    Write-Host '=== FULL MARKDOWN REPORT ==='
    Get-Content -LiteralPath "$OutputPrefix.md"

    Write-Host ''
    Write-Host '=== REPORT VALIDATION ==='
    $Validation = @'
import json
import sys
from pathlib import Path

report = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
expected = {
    "a7": {
        "backup": "01250b1f9f651979220fa7ce7ebd8a804f9e754842e608bbca42b5c098cdcf6e",
        "osal": "b754722b81760ec8ace5f337f9df06c634ff0d86422a5b5d3333b61ea954ef2c",
    },
    "a7ii": {
        "backup": "6b55b55bf9de5e47c9cc2fc0ba9bfa340c9f7775817c1c2837ea6dbd71136a7c",
        "osal": "9705e06f4a97bde56a93d27ae34a739d531f3020ed90cc8dcddcfb48ca9da3b9",
    },
}
assert report["message_ids"] == ["0x003e014d", "0x003e0150"]
for key in ("a7", "a7ii"):
    model = report[key]
    assert model["backup_module"]["sha256"] == expected[key]["backup"]
    assert model["osal_module"]["sha256"] == expected[key]["osal"]
    bf = model["backup_module"]["functions"]
    of = model["osal_module"]["functions"]
    for name in ("func_cb_sync", "func_cb_async", "backup_async_msg", "Backup_reg_cb", "Backup_unreg_cb"):
        assert name in bf, (key, name)
    for name in ("osal_reg_sync_msg_queue_cb", "osal_reg_msg_queue_cb", "osal_unreg_msg_queue_cb", "reg_sync_msg_queue_cb", "__osal_snd_sync_msg"):
        assert name in of, (key, name)
    print(model["label"], "callback and OSAL symbols validated")
print("VALIDATION PASSED")
print("Tool SHA256:", report["tool"]["sha256"])
'@

    $ValidationPath = Join-Path $env:TEMP 'validate_backup_callback_function_trace_v1.py'
    [System.IO.File]::WriteAllText(
        $ValidationPath,
        $Validation,
        [System.Text.UTF8Encoding]::new($false)
    )
    & $Python $ValidationPath "$OutputPrefix.json"
    if ($LASTEXITCODE -ne 0) { throw 'Report validation failed.' }

    Write-Host ''
    Write-Host 'All tests, trace, and report validation completed.'
}
finally {
    try { Stop-Transcript | Out-Null } catch {}
}

# Remove machine-specific identifiers from the transcript before publishing it.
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
$FilesToAdd = @($ExpectedReports) + @($LogRelative)

foreach ($relative in $FilesToAdd) {
    $full = Join-Path $Worktree ($relative -replace '/', '\')
    if (-not (Test-Path $full)) { throw "File to publish is missing: $relative" }
}

git diff --check
if ($LASTEXITCODE -ne 0) { throw 'git diff --check failed.' }

Write-Host ''
Write-Host '=== ADD TEN REPORTS AND RUN LOG ==='
git add -- $FilesToAdd
if ($LASTEXITCODE -ne 0) { throw 'git add failed.' }

Write-Host ''
Write-Host '=== COMMIT REPORTS AND LOG ==='
git commit -m 'Add backup callback trace reports and run log'
if ($LASTEXITCODE -ne 0) { throw 'git commit failed. The local staged commit inputs are retained.' }

Write-Host ''
Write-Host '=== PUSH TO RESEARCH BRANCH ==='
git push origin "HEAD:refs/heads/$Branch"
if ($LASTEXITCODE -ne 0) { throw 'git push failed. The local commit is retained and can be pushed later.' }

Write-Host ''
Write-Host 'SUCCESS: ten reports and the complete run log were committed and pushed.'
Write-Host "Log: $LogPath"
Write-Host "Branch: $Branch"
Write-Host 'No firmware files were modified.'
