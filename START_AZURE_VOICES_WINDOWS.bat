@echo off
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0Generate_Azure_Voices_Windows.ps1"
echo.
pause
