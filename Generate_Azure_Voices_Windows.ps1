# Azure zh-TW voice generator launcher. The key is asked for at a hidden prompt and
# only lives in this window's memory (unless you choose to keep it in HTML\.env yourself).
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$env:PYTHONUTF8 = '1'; $env:PYTHONIOENCODING = 'utf-8'
try { [Console]::OutputEncoding = [Text.Encoding]::UTF8 } catch {}

Write-Host ""; Write-Host "TAIWAN MANDARIN - AZURE zh-TW VOICE GENERATOR" -ForegroundColor Cyan
Write-Host "Native Taiwan voices (HsiaoChen, HsiaoYu, YunJhe). Free tier: ~500,000 characters/month."
Write-Host ""
Write-Host "1. Trial: tone samples + Lesson 1 dialogues (32 clips, ~2 min)"
Write-Host "2. Whole textbook: dialogues, vocab, examples, grammar (667 clips, ~3,400 chars, ~40 min)"
Write-Host "3. Oral test questions + answers (463 clips, ~25 min)"
Write-Host "4. Written test questions + choices (952 clips, ~40 min)"
Write-Host "5. Everything, including teacher lessons and Daily Life (2,516 clips)"
Write-Host "6. List the zh-TW voices available in your region"
Write-Host "7. Zhuyin lesson sounds missing from the textbook set (23 clips, ~2 min)"
Write-Host "8. Teacher lessons + Daily Life: Zhuyin, textbook, oral, written and daily-life lessons (54 lessons, 214 parts + 197 daily phrases)"
Write-Host ""; Write-Host "Re-running resumes and SKIPS clips already generated. Ctrl+C stops safely."
$choice = Read-Host "Choose 1-8 (Enter for 1)"
if (-not $choice) { $choice = '1' }
$scopes = @{ '1' = 'trial'; '2' = 'textbook'; '3' = 'oral'; '4' = 'written'; '5' = 'all'; '7' = 'zhuyin'; '8' = 'lessons' }
if ($choice -eq '6') { $argv = @('--list-voices') }
elseif ($scopes.ContainsKey($choice)) { $argv = @('--scope', $scopes[$choice]) }
else { Write-Host 'Invalid option.'; exit 2 }

$hasEnvFile = (Test-Path '.env') -and ((Get-Content '.env' -Raw) -match 'AZURE_SPEECH_KEY\s*=\s*\S')
if (-not $hasEnvFile) {
  $region = Read-Host 'Azure Speech region (e.g. eastasia, southeastasia, eastus)'
  $secureKey = Read-Host 'Paste your Azure Speech key (input hidden)' -AsSecureString
  $ptr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secureKey)
  try { $env:AZURE_SPEECH_KEY = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($ptr) }
  finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($ptr) }
  $env:AZURE_SPEECH_REGION = $region.Trim()
} else { Write-Host 'Using the key and region saved in HTML\.env' -ForegroundColor DarkGray }

try {
  if (Get-Command py -ErrorAction SilentlyContinue) { $exe = 'py'; $prefix = @('-3') }
  elseif (Get-Command python -ErrorAction SilentlyContinue) { $exe = 'python'; $prefix = @() }
  else { throw 'Python 3 is required. Install it from python.org and tick "Add Python to PATH".' }
  & $exe @($prefix + @('generate_azure_voices.py') + $argv)
  if ($choice -ne '6') { Write-Host ''; Write-Host 'Open index.html in Chrome or Edge; new MP3s are used automatically.' -ForegroundColor Green }
} finally {
  Remove-Item Env:AZURE_SPEECH_KEY -ErrorAction SilentlyContinue
  Remove-Item Env:AZURE_SPEECH_REGION -ErrorAction SilentlyContinue
}
