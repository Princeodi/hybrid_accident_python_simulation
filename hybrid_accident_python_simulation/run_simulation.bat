@echo off
setlocal

if "%~1"=="" (
    set EVENTS=100
) else (
    set EVENTS=%~1
)

python main.py --events %EVENTS%

pause
