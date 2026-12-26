param(
    [string]$SourceDir = (Split-Path -Parent $PSScriptRoot),
    [switch]$NoLaunch,
    [switch]$SkipFFmpegDownload
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$AppId = "VideoAudioMerger"
$AppVersion = "2.0.0"
$InstallDir = Join-Path $env:LOCALAPPDATA "Programs\$AppId"
$IsTR = (Get-UICulture).TwoLetterISOLanguageName -eq "tr"

function Msg($en, $tr) {
    if ($IsTR) { return $tr } else { return $en }
}

Write-Host ""
Write-Host "=====================================================" -ForegroundColor Cyan
Write-Host ("  " + (Msg "Video & Audio Merger - One-Click Setup v$AppVersion" "Video & Ses Birleştirici - Tek Tık Kurulum v$AppVersion")) -ForegroundColor White
Write-Host "=====================================================" -ForegroundColor Cyan
Write-Host ""

# 1. Create install directory
Write-Host ("[1/5] " + (Msg "Preparing install folder..." "Kurulum klasörü hazırlanıyor...")) -ForegroundColor Yellow
New-Item -ItemType Directory -Force -Path $InstallDir | Out-Null
Write-Host ("      -> $InstallDir") -ForegroundColor DarkGray

# 2. Install application binary (or source launcher fallback)
Write-Host ("[2/5] " + (Msg "Installing application..." "Uygulama kuruluyor...")) -ForegroundColor Yellow
$ExeCandidates = @(
    (Join-Path $SourceDir "VideoAudioMerger.exe"),
    (Join-Path $SourceDir "dist\VideoAudioMerger.exe")
)
$FoundExe = $ExeCandidates | Where-Object { Test-Path $_ } | Select-Object -First 1

$TargetExe = Join-Path $InstallDir "VideoAudioMerger.exe"
$LaunchTarget = $TargetExe
$LaunchArgs = ""

if ($FoundExe) {
    Copy-Item -Force -Path $FoundExe -Destination $TargetExe
    Write-Host ("      -> " + (Msg "Copied VideoAudioMerger.exe" "VideoAudioMerger.exe kopyalandı")) -ForegroundColor Green
} else {
    Write-Host ("      -> " + (Msg "Prebuilt EXE not found, installing Python script..." "Hazır EXE bulunamadı, Python sürümü kuruluyor...")) -ForegroundColor DarkYellow
    $SrcPy = Join-Path $SourceDir "video_audio_merger.py"
    if (-not (Test-Path $SrcPy)) {
        throw (Msg "Neither VideoAudioMerger.exe nor video_audio_merger.py found in $SourceDir" "$SourceDir içinde VideoAudioMerger.exe veya video_audio_merger.py bulunamadı")
    }
    Copy-Item -Force -Path $SrcPy -Destination (Join-Path $InstallDir "video_audio_merger.py")
    $PythonW = (Get-Command pythonw -ErrorAction SilentlyContinue).Source
    $Python = (Get-Command python -ErrorAction SilentlyContinue).Source
    if ($PythonW) {
        $LaunchTarget = $PythonW
        $LaunchArgs = "`"$(Join-Path $InstallDir 'video_audio_merger.py')`""
    } elseif ($Python) {
        $LaunchTarget = $Python
        $LaunchArgs = "`"$(Join-Path $InstallDir 'video_audio_merger.py')`""
    } else {
        throw (Msg "Python is not installed and VideoAudioMerger.exe is missing." "Python kurulu değil ve VideoAudioMerger.exe bulunamadı.")
    }
}

# Copy assets (icon)
$SrcAssets = Join-Path $SourceDir "assets"
if (Test-Path $SrcAssets) {
    $DstAssets = Join-Path $InstallDir "assets"
    New-Item -ItemType Directory -Force -Path $DstAssets | Out-Null
    Copy-Item -Force -Path (Join-Path $SrcAssets "*") -Destination $DstAssets
}

# Copy uninstaller
$SrcUninstallPs1 = Join-Path $SourceDir "scripts\uninstall.ps1"
if (Test-Path $SrcUninstallPs1) {
    Copy-Item -Force -Path $SrcUninstallPs1 -Destination (Join-Path $InstallDir "uninstall.ps1")
}
$SrcUninstallBat = Join-Path $SourceDir "uninstall.bat"
if (Test-Path $SrcUninstallBat) {
    Copy-Item -Force -Path $SrcUninstallBat -Destination (Join-Path $InstallDir "uninstall.bat")
}

# 3. Check / install FFmpeg
Write-Host ("[3/5] " + (Msg "Checking FFmpeg..." "FFmpeg kontrol ediliyor...")) -ForegroundColor Yellow
$TargetFFmpeg = Join-Path $InstallDir "ffmpeg.exe"
$LocalFFmpegCandidates = @(
    (Join-Path $SourceDir "ffmpeg.exe"),
    (Join-Path $SourceDir "dist\ffmpeg.exe"),
    (Join-Path $SourceDir "bin\ffmpeg.exe"),
    $TargetFFmpeg
)
$FoundLocalFFmpeg = $LocalFFmpegCandidates | Where-Object { Test-Path $_ } | Select-Object -First 1
$PathFFmpeg = (Get-Command ffmpeg -ErrorAction SilentlyContinue).Source

if ($FoundLocalFFmpeg) {
    if ($FoundLocalFFmpeg -ne $TargetFFmpeg) {
        Copy-Item -Force -Path $FoundLocalFFmpeg -Destination $TargetFFmpeg
    }
    Write-Host ("      -> " + (Msg "FFmpeg copied locally (ready offline)." "FFmpeg yerel olarak kopyalandı (çevrimdışı hazır).")) -ForegroundColor Green
} elseif ($PathFFmpeg) {
    Write-Host ("      -> " + (Msg "FFmpeg found in PATH: $PathFFmpeg" "FFmpeg PATH içinde bulundu: $PathFFmpeg")) -ForegroundColor Green
} elseif (-not $SkipFFmpegDownload) {
    Write-Host ("      -> " + (Msg "FFmpeg not found. Downloading official Windows build..." "FFmpeg bulunamadı. Resmi Windows sürümü indiriliyor...")) -ForegroundColor Cyan
    $TmpZip = Join-Path $env:TEMP "ffmpeg-essentials.zip"
    $TmpExtract = Join-Path $env:TEMP "ffmpeg-extract"
    try {
        [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
        $Url = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
        Invoke-WebRequest -Uri $Url -OutFile $TmpZip -UseBasicParsing
        if (Test-Path $TmpExtract) { Remove-Item -Recurse -Force $TmpExtract }
        Expand-Archive -Path $TmpZip -DestinationPath $TmpExtract -Force
        $DownloadedExe = Get-ChildItem -Path $TmpExtract -Filter "ffmpeg.exe" -Recurse | Select-Object -First 1
        if ($DownloadedExe) {
            Copy-Item -Force -Path $DownloadedExe.FullName -Destination $TargetFFmpeg
            Write-Host ("      -> " + (Msg "FFmpeg installed successfully." "FFmpeg başarıyla kuruldu.")) -ForegroundColor Green
        } else {
            Write-Warning (Msg "Could not find ffmpeg.exe in downloaded archive." "İndirilen arşiv içinde ffmpeg.exe bulunamadı.")
        }
    } catch {
        Write-Warning (Msg "Automatic FFmpeg download failed: $($_.Exception.Message)" "Otomatik FFmpeg indirme başarısız: $($_.Exception.Message)")
        Write-Host ("      -> " + (Msg "You can install it later with: winget install Gyan.FFmpeg" "Daha sonra şu komutla kurabilirsiniz: winget install Gyan.FFmpeg")) -ForegroundColor DarkYellow
    } finally {
        Remove-Item -Force -ErrorAction SilentlyContinue $TmpZip
        Remove-Item -Recurse -Force -ErrorAction SilentlyContinue $TmpExtract
    }
} else {
    Write-Host ("      -> " + (Msg "Skipped FFmpeg download." "FFmpeg indirme atlandı.")) -ForegroundColor DarkYellow
}

# 4. Create Desktop & Start Menu shortcuts
Write-Host ("[4/5] " + (Msg "Creating shortcuts..." "Kısayollar oluşturuluyor...")) -ForegroundColor Yellow
$ShortcutName = Msg "Video & Audio Merger.lnk" "Video ve Ses Birleştirici.lnk"
$IconPath = Join-Path $InstallDir "assets\icon.ico"
$WshShell = New-Object -ComObject WScript.Shell

$DesktopShortcut = Join-Path ([Environment]::GetFolderPath("Desktop")) $ShortcutName
$StartMenuDir = Join-Path ([Environment]::GetFolderPath("Programs")) "Video & Audio Merger"
New-Item -ItemType Directory -Force -Path $StartMenuDir | Out-Null
$StartMenuShortcut = Join-Path $StartMenuDir $ShortcutName

foreach ($LnkPath in @($DesktopShortcut, $StartMenuShortcut)) {
    $Shortcut = $WshShell.CreateShortcut($LnkPath)
    $Shortcut.TargetPath = $LaunchTarget
    if ($LaunchArgs) { $Shortcut.Arguments = $LaunchArgs }
    $Shortcut.WorkingDirectory = $InstallDir
    if (Test-Path $IconPath) {
        $Shortcut.IconLocation = "$IconPath,0"
    } elseif (Test-Path $TargetExe) {
        $Shortcut.IconLocation = "$TargetExe,0"
    }
    $Shortcut.Description = Msg "Merge video and audio files losslessly with FFmpeg" "FFmpeg ile video ve ses dosyalarını kayıpsız birleştirin"
    $Shortcut.Save()
}
Write-Host ("      -> " + (Msg "Desktop and Start Menu shortcuts created." "Masaüstü ve Başlat Menüsü kısayolları oluşturuldu.")) -ForegroundColor Green

# 5. Register uninstaller in HKCU (no admin required)
Write-Host ("[5/5] " + (Msg "Registering app in Windows Installed Apps..." "Windows Yüklü Uygulamalara kaydediliyor...")) -ForegroundColor Yellow
$RegKey = "HKCU:\Software\Microsoft\Windows\CurrentVersion\Uninstall\$AppId"
New-Item -Path $RegKey -Force | Out-Null
Set-ItemProperty -Path $RegKey -Name "DisplayName" -Value "Video & Audio Merger"
Set-ItemProperty -Path $RegKey -Name "DisplayVersion" -Value $AppVersion
Set-ItemProperty -Path $RegKey -Name "Publisher" -Value "Open Source (MIT)"
Set-ItemProperty -Path $RegKey -Name "InstallLocation" -Value $InstallDir
Set-ItemProperty -Path $RegKey -Name "DisplayIcon" -Value $(if (Test-Path $IconPath) { $IconPath } else { $TargetExe })
Set-ItemProperty -Path $RegKey -Name "UninstallString" -Value "cmd.exe /c `"$(Join-Path $InstallDir 'uninstall.bat')`""
Set-ItemProperty -Path $RegKey -Name "NoModify" -Value 1 -Type DWord
Set-ItemProperty -Path $RegKey -Name "NoRepair" -Value 1 -Type DWord

Write-Host ""
Write-Host ("  [OK] " + (Msg "Installation completed successfully!" "Kurulum başarıyla tamamlandı!")) -ForegroundColor Green
Write-Host ""

if (-not $NoLaunch) {
    Write-Host ("  " + (Msg "Launching Video & Audio Merger..." "Uygulama başlatılıyor...")) -ForegroundColor Cyan
    if ($LaunchArgs) {
        Start-Process -FilePath $LaunchTarget -ArgumentList $LaunchArgs -WorkingDirectory $InstallDir
    } else {
        Start-Process -FilePath $LaunchTarget -WorkingDirectory $InstallDir
    }
}
