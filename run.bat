@echo off
chcp 65001 >nul
cd /d "%~dp0"
python video_audio_merger.py
if %ERRORLEVEL% NEQ 0 pause
