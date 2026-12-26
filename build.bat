@echo off
chcp 65001 >nul
setlocal
title Video ^& Audio Merger - Build EXE

cd /d "%~dp0"
echo Installing/checking PyInstaller and Pillow...
python -m pip install --upgrade pyinstaller pillow
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to install build dependencies.
    pause
    exit /b 1
)

echo.
echo Building VideoAudioMerger.exe...
python -m PyInstaller --clean --noconfirm VideoAudioMerger.spec
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] PyInstaller build failed.
    pause
    exit /b 1
)

echo.
echo [OK] Build complete: dist\VideoAudioMerger.exe
echo Tip: Place ffmpeg.exe next to VideoAudioMerger.exe or run setup.bat.
pause
