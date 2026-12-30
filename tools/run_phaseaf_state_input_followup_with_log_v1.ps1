[CmdletBinding()]
param()
$ErrorActionPreference='Stop'
$Worktree=(Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$ProjectRoot=Split-Path -Parent $Worktree
$Branch='muzsielod-research/phaseaf-tag-consumer'
$Python=Join-Path $ProjectRoot 'tools\\fwtool-venv\\Scripts\\python.exe'
$A7II=Join-Path $ProjectRoot 'extracted\\A7M2\\decrypted\\fwtool_unpack_20261228_225805\\firmware.tar_unpacked\\0700_part_image\\dev\\nflasha3_unpacked_unpacked\\av-cam.bin'
$Previous=Join-Path $Worktree 'reports\\A7II_PhaseAF_state_data_followup_v1.json'
$Prefix=Join-Path $Worktree 'reports\\A7II_PhaseAF_state_input_followup_v1'
Set-Location $Worktree
if(@(git status --porcelain --untracked-files=all).Count){throw 'Worktree is not clean.'}
$Head=(git rev-parse HEAD).Trim(); $Remote=@(git ls-remote origin "refs/heads/$Branch")
if($LASTEXITCODE -ne 0 -or $Remote.Count -ne 1 -or $Remote[0].Split([char]9)[0] -ne $Head){throw 'Worktree is not synchronized to remote branch head.'}
foreach($p in @($Python,$A7II,$Previous)){if(-not(Test-Path $p -PathType Leaf)){throw "Missing input: $p"}}
foreach($p in @("$Prefix.json","$Prefix.md")){if(Test-Path $p){throw "Refusing to overwrite $p"}}
$env:PYTHONDONTWRITEBYTECODE='1'; $env:PYTHONPATH=$Worktree
$LogDir=Join-Path $Worktree 'reports\\run_logs'; New-Item -ItemType Directory -Force $LogDir|Out-Null
$Log=Join-Path $LogDir ('phaseaf_state_input_followup_'+(Get-Date -Format 'yyyyMMdd_HHmmss')+'.log'); $Failure=$null
try{
 Start-Transcript -LiteralPath $Log -Force|Out-Null
 Write-Host "PhaseAF state-input follow-up; base HEAD $Head"
 & $Python (Join-Path $Worktree 'tests\\test_avcam_phaseaf_state_input_followup_v1.py'); if($LASTEXITCODE -ne 0){throw 'Tests failed.'}
 & $Python (Join-Path $Worktree 'tools\\avcam_phaseaf_state_input_followup_v1.py') --a7ii $A7II --previous-report $Previous --output-prefix $Prefix
 if($LASTEXITCODE -ne 0){throw 'Analysis failed.'}
} catch {$Failure=$_.Exception.Message;Write-Host "RUN FAILED: $Failure"} finally{try{Stop-Transcript|Out-Null}catch{}}
if(-not(Test-Path $Log)){throw 'Missing run log.'}
$t=[IO.File]::ReadAllText($Log).Replace($Worktree,'<WORKTREE>').Replace($ProjectRoot,'<PROJECT_ROOT>')
if($env:USERNAME){$t=$t.Replace($env:USERNAME,'<WINDOWS_USER>')}; if($env:COMPUTERNAME){$t=$t.Replace($env:COMPUTERNAME,'<COMPUTER>')}
$t=[regex]::Replace($t,'[ \t]+(?=\r?$)','',[Text.RegularExpressions.RegexOptions]::Multiline).TrimEnd()+"`r`n"
[IO.File]::WriteAllText($Log,$t,[Text.UTF8Encoding]::new($false))
$files=@("reports/run_logs/$(Split-Path -Leaf $Log)")
if(Test-Path "$Prefix.json"){$files+='reports/A7II_PhaseAF_state_input_followup_v1.json'}
if(Test-Path "$Prefix.md"){$files+='reports/A7II_PhaseAF_state_input_followup_v1.md'}
git add -- $files; if($LASTEXITCODE -ne 0){throw 'git add failed.'}
git diff --cached --check; if($LASTEXITCODE -ne 0){throw 'Whitespace check failed.'}
git commit -m 'Publish PhaseAF state input follow-up'; if($LASTEXITCODE -ne 0){throw 'Commit failed.'}
git push origin "HEAD:refs/heads/$Branch"; if($LASTEXITCODE -ne 0){throw 'Push failed; local commit retained.'}
if($Failure){throw "Analysis failed; sanitized run log was published. $Failure"}
Write-Host "Published PhaseAF state-input follow-up. Commit: $((git rev-parse HEAD).Trim())"
