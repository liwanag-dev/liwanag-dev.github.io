# This script prompts for an OpenAI API key securely, and DOES NOT save it to disk.
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
Write-Host "";Write-Host "TAIWAN MANDARIN - AI CHARACTER VOICE GENERATOR" -ForegroundColor Cyan
Write-Host "AI-generated voices. OpenAI API usage is billed separately from ChatGPT subscriptions."
Write-Host "";Write-Host "1. Preview: first 12 textbook dialogue recordings (small trial)"
Write-Host "2. All 123 textbook dialogue lines (characters change voices automatically)"
Write-Host "3. Textbook + pronunciation examples (about 648 recordings)"
Write-Host "4. Oral test questions + answers (about 463 recordings)"
Write-Host "5. Written test questions + choices (about 952 recordings)"
Write-Host "6. Every available clip (2082 recordings; substantial batch)"
Write-Host "";Write-Host "Re-running resumes and SKIPS audio files already generated."
$choice = Read-Host "Choose 1-6 (Enter for 1)"
if (-not $choice) {$choice='1'}
switch ($choice) {
 '1' {$scope='dialogues';$limit='12';$bulk=$false}
 '2' {$scope='dialogues';$limit='0';$bulk=$true}
 '3' {$scope='textbook';$limit='0';$bulk=$true}
 '4' {$scope='oral';$limit='0';$bulk=$true}
 '5' {$scope='written';$limit='0';$bulk=$true}
 '6' {$scope='all';$limit='0';$bulk=$true}
 default {Write-Host 'Invalid option.';exit 2}
}
if ($bulk) {
 Write-Host "This may make many paid API requests. Estimated costs depend on API pricing and audio duration." -ForegroundColor Yellow
 $sure=Read-Host "Enter GENERATE to confirm this batch"
 if ($sure -cne 'GENERATE') {Write-Host 'Cancelled.';exit 0}
}
$secureKey = Read-Host 'Paste your OpenAI API key (input hidden)' -AsSecureString
$ptr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secureKey)
try {$env:OPENAI_API_KEY=[Runtime.InteropServices.Marshal]::PtrToStringBSTR($ptr)}
finally {[Runtime.InteropServices.Marshal]::ZeroFreeBSTR($ptr)}
try {
 $python=Get-Command py -ErrorAction SilentlyContinue
 if ($python) {$exe='py';$prefix=@('-3')}
 else {$python=Get-Command python -ErrorAction SilentlyContinue;if (!$python) {throw 'Python 3 is required. Install Python 3 from python.org and enable Add Python to PATH.'};$exe='python';$prefix=@()}
 $argv=$prefix+@('generate_ai_voices.py','--scope',$scope,'--limit',$limit)
 if($bulk){$argv+=@('--confirm-bulk')}
 & $exe @argv
 Write-Host '';Write-Host 'Once clips are created, open index.html in Chrome or Edge. Your MP3s will be used automatically.' -ForegroundColor Green
} finally {Remove-Item Env:OPENAI_API_KEY -ErrorAction SilentlyContinue}
