[CmdletBinding()]
param()
$ErrorActionPreference='Stop'
$Worktree=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$ProjectRoot=Split-Path -Parent $Worktree
$Branch='muzsielod-research/phaseaf-tag-consumer'
$Python=Join-Path $ProjectRoot 'tools\fwtool-venv\Scripts\python.exe'
$A7=Join-Path $ProjectRoot 'extracted\A7\decrypted\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin'
$A7II=Join-Path $ProjectRoot 'extracted\A7M2\decrypted\fwtool_unpack_20261228_225805\firmware.tar_unpacked\0700_part_image\dev\nflasha3_unpacked_unpacked\av-cam.bin'
$Cat=Join-Path $Worktree 'reports\A7_AF_avcam_rtti_trace_v2.json'
$Flow=Join-Path $Worktree 'reports\A7_AF_avcam_state_codeflow_xrefs_v1.json'
$Prefix=Join-Path $Worktree 'reports\A7II_PhaseAF_helper_trace_v1'
$Json="$Prefix.json";$Md="$Prefix.md"
Set-Location -LiteralPath $Worktree
$Status=@(git status --porcelain --untracked-files=all)
if($LASTEXITCODE -ne 0){throw 'Git status failed.'}
if($Status.Count){$Status|ForEach-Object{Write-Host $_};throw 'Worktree is not clean.'}
$Head=(git rev-parse HEAD).Trim()
$Remote=@(git ls-remote origin "refs/heads/$Branch")
if($LASTEXITCODE -ne 0 -or $Remote.Count -ne 1){throw 'Cannot verify remote head.'}
if($Remote[0].Split([char]9)[0] -ne $Head){throw 'Local worktree differs from remote. Fetch/reset the clean worktree first.'}
foreach($p in @($Python,$A7,$A7II,$Cat,$Flow)){if(-not(Test-Path -LiteralPath $p -PathType Leaf)){throw "Missing input: $p"}}
foreach($p in @($Json,$Md)){if(Test-Path -LiteralPath $p){throw "Refusing to overwrite: $p"}}
$env:PYTHONDONTWRITEBYTECODE='1'
if([string]::IsNullOrWhiteSpace($env:PYTHONPATH)){$env:PYTHONPATH=$Worktree}else{$env:PYTHONPATH=$Worktree+[IO.Path]::PathSeparator+$env:PYTHONPATH}
$LogDir=Join-Path $Worktree 'reports\run_logs';New-Item -ItemType Directory -Force -Path $LogDir|Out-Null
$Log=Join-Path $LogDir ('phaseaf_helper_trace_'+(Get-Date -Format 'yyyyMMdd_HHmmss')+'.log')
$Failure=$null
try{
 Start-Transcript -LiteralPath $Log -Force|Out-Null
 Write-Host "PhaseAF helper trace; base HEAD $Head"
 & $Python (Join-Path $Worktree 'tests\test_avcam_phaseaf_helper_trace_v1.py')
 if($LASTEXITCODE -ne 0){throw 'Regression tests failed.'}
 & $Python (Join-Path $Worktree 'tools\avcam_phaseaf_helper_trace_v1.py') --a7 $A7 --a7ii $A7II --catalogue $Cat --codeflow $Flow --output-prefix $Prefix
 if($LASTEXITCODE -ne 0){throw 'Analysis failed.'}
 $Check=@'
import json,sys
from pathlib import Path
r=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
e={"a7":(10884172,"2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54"),"a7ii":(12127544,"412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4")}
for k,(n,h) in e.items():
 assert r[k]["input"]["verified"] and r[k]["input"]["size"]==n and r[k]["input"]["sha256"]==h
 assert len(r[k]["validated_methods"]) and len(r[k]["validated_direct_edges"])
print("Validated both image identities, RTTI methods and known direct-call edges.")
for k in ("a7","a7ii"):
 x=r[k];print(x["label"],"roots",len(x["functions"]),"slot-8 candidates",len(x["slot8_dispatch_candidates"]))
 for f in x["functions"]:print(f["entry"],f["key"],f["instruction_count"],f["block_count"],"calls",len(f["direct_calls"]))
'@
 $CheckPath=Join-Path $env:TEMP 'validate_phaseaf_helper_trace_v1.py'
 [IO.File]::WriteAllText($CheckPath,$Check,[Text.UTF8Encoding]::new($false))
 & $Python $CheckPath $Json
 if($LASTEXITCODE -ne 0){throw 'Report validation failed.'}
}catch{$Failure=$_.Exception.Message;Write-Host "RUN FAILED: $Failure"}
finally{try{Stop-Transcript|Out-Null}catch{}}
if(-not(Test-Path -LiteralPath $Log -PathType Leaf)){throw "Missing transcript: $Failure"}
$Text=[IO.File]::ReadAllText($Log).Replace($Worktree,'<WORKTREE>').Replace($ProjectRoot,'<PROJECT_ROOT>')
if($env:USERNAME){$Text=$Text.Replace($env:USERNAME,'<WINDOWS_USER>')}
if($env:COMPUTERNAME){$Text=$Text.Replace($env:COMPUTERNAME,'<COMPUTER>')}
$Text=[regex]::Replace($Text,'[ \t]+(?=\r?$)','',[Text.RegularExpressions.RegexOptions]::Multiline).TrimEnd([char[]]@(13,10))+[Environment]::NewLine
[IO.File]::WriteAllText($Log,$Text,[Text.UTF8Encoding]::new($false))
if(Test-Path -LiteralPath $Md){$s=[IO.File]::ReadAllText($Md).TrimEnd([char[]]@(13,10))+[Environment]::NewLine;[IO.File]::WriteAllText($Md,$s,[Text.UTF8Encoding]::new($false))}
$Files=@("reports/run_logs/$(Split-Path -Leaf $Log)")
if(Test-Path -LiteralPath $Json){$Files+='reports/A7II_PhaseAF_helper_trace_v1.json'}
if(Test-Path -LiteralPath $Md){$Files+='reports/A7II_PhaseAF_helper_trace_v1.md'}
git add -- $Files;if($LASTEXITCODE -ne 0){throw 'git add failed.'}
git diff --cached --check;if($LASTEXITCODE -ne 0){throw 'Whitespace check failed.'}
git commit -m 'Publish PhaseAF helper trace and run log';if($LASTEXITCODE -ne 0){throw 'Commit failed; staged files retained.'}
git push origin "HEAD:refs/heads/$Branch";if($LASTEXITCODE -ne 0){throw 'Push failed; local commit retained.'}
$Remaining=@(git status --porcelain --untracked-files=all)
if($LASTEXITCODE -ne 0 -or $Remaining.Count){$Remaining|ForEach-Object{Write-Host $_};throw 'Worktree not clean after push.'}
Write-Host "Published helper trace. Commit: $((git rev-parse HEAD).Trim())"
if($Failure){throw "Analysis failed; log published. $Failure"}
