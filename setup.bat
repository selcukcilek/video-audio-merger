@echo off
chcp 65001 >nul
setlocal
title Video ^& Audio Merger - One-Click Setup

set "SCRIPT_DIR=%~dp0"
set "PS_SCRIPT=%SCRIPT_DIR%scripts\setup.ps1"

if not exist "%PS_SCRIPT%" (
    echo [ERROR] scripts\setup.ps1 not found!
    pause
    exit /b 1
)

powershell -NoProfile -ExecutionPolicy Bypass -File "%PS_SCRIPT%" -SourceDir "%SCRIPT_DIR%."
set "EXIT_CODE=%ERRORLEVEL%"

echo.
if %EXIT_CODE% NEQ 0 (
    echo [ERROR] Setup exited with code %EXIT_CODE%.
    pause
) else (
    timeout /t 3 >nul
)
exit /b %EXIT_CODE%
