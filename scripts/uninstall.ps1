$ErrorActionPreference = "SilentlyContinue"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$AppId = "VideoAudioMerger"
$InstallDir = Join-Path $env:LOCALAPPDATA "Programs\$AppId"
$IsTR = (Get-UICulture).TwoLetterISOLanguageName -eq "tr"

function Msg($en, $tr) {
    if ($IsTR) { return $tr } else { return $en }
}

Write-Host ""
Write-Host (Msg "Removing Video & Audio Merger..." "Video ve Ses Birleştirici kaldırılıyor...") -ForegroundColor Yellow

# Remove shortcuts
$Desktop = [Environment]::GetFolderPath("Desktop")
foreach ($Name in @("Video & Audio Merger.lnk", "Video ve Ses Birleştirici.lnk")) {
    Remove-Item -Force (Join-Path $Desktop $Name)
}
$StartMenuDir = Join-Path ([Environment]::GetFolderPath("Programs")) "Video & Audio Merger"
if (Test-Path $StartMenuDir) {
    Remove-Item -Recurse -Force $StartMenuDir
}

# Remove registry uninstall entry
$RegKey = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\$AppId"
if (Test-Path $RegKey) {
    Remove-Item -Recurse -Force $RegKey
}

# Remove install folder (skip currently running script safely via delayed cmd)
if (Test-Path $InstallDir) {
    Start-Process -FilePath "cmd.exe" -ArgumentList "/c ping 127.0.0.1 -n 2 >nul && rmdir /s /q `"$InstallDir`"" -WindowStyle Hidden
}

Write-Host (Msg "[OK] Uninstall completed." "[OK] Kaldırma işlemi tamamlandı.") -ForegroundColor Green
