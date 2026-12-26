@echo off
chcp 65001 >nul
setlocal
title Video ^& Audio Merger - Uninstall

set "SCRIPT_DIR=%~dp0"
set "PS_SCRIPT=%SCRIPT_DIR%scripts\uninstall.ps1"
if not exist "%PS_SCRIPT%" set "PS_SCRIPT=%SCRIPT_DIR%uninstall.ps1"

if not exist "%PS_SCRIPT%" (
    echo [ERROR] uninstall.ps1 not found!
    pause
    exit /b 1
)

powershell -NoProfile -ExecutionPolicy Bypass -File "%PS_SCRIPT%"
pause
