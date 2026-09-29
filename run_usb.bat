@echo off
setlocal
set SCRIPT_DIR=%~dp0

if exist "%SCRIPT_DIR%.venv\Scripts\python.exe" (
    "%SCRIPT_DIR%.venv\Scripts\python.exe" "%SCRIPT_DIR%robot.py" run-usb %*
) else (
    python "%SCRIPT_DIR%robot.py" run-usb %*
)
