<div align="center">

<img src="assets/banner.png" alt="Video & Audio Merger Banner" width="100%" />

<br />

**English** • [Türkçe (README.tr.md)](README.tr.md)

[![Platform](https://img.shields.io/badge/platform-Windows%2010%20%2F%2011-0078D6?style=flat-square&logo=windows)](https://github.com/YOUR_USERNAME/video-audio-merger/releases)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![FFmpeg](https://img.shields.io/badge/powered%20by-FFmpeg-007808?style=flat-square&logo=ffmpeg&logoColor=white)](https://ffmpeg.org/)
[![Languages](https://img.shields.io/badge/UI-English%20%7C%20T%C3%BCrk%C3%A7e-3B82F6?style=flat-square)](#features)
[![License](https://img.shields.io/badge/license-MIT-10B981?style=flat-square)](LICENSE)

A sleek, lightweight Windows desktop app that merges a video file with a separate audio track **losslessly** (no video re-encoding) using FFmpeg.

</div>

---

## Features

- **Modern Dark UI** — Clean Slate dark theme, sharp high-DPI rendering, custom app icon, and dark Windows title bar.
- **Instant Bilingual Support (EN / TR)** — Switch between English and Turkish live inside the app without restarting. Your preference is saved automatically.
- **Lossless & Fast Video Copy** — Uses `-c:v copy` so video quality stays 100% identical and merging finishes in seconds.
- **Flexible Audio Options** — Choose **AAC** (`128k` / `192k` / `256k` / `320k`) for maximum MP4 compatibility, or **Copy** for instant zero-loss muxing (`.m4a`/`.aac`).
- **Real-Time Progress & Cancel** — Displays live percentage progress parsed from FFmpeg, file size/duration hints, and a safe **Cancel** button.
- **Smart FFmpeg Detection** — Automatically detects `ffmpeg.exe` next to the app, in `bin/` or `ffmpeg/`, or in your system `PATH` (works properly in both script and PyInstaller `.exe` modes).
- **One-Click Windows Setup** — Double-click `setup.bat` to install the app, auto-fetch FFmpeg if missing, create Desktop & Start Menu shortcuts, and register an uninstaller.
- **Quick Post-Merge Actions** — Open the output folder or play the merged video directly when finished.
- **Zero Runtime pip Dependencies** — Built purely on Python's standard library (`tkinter`).

---

## Supported Formats

| Type | Extensions |
| :--- | :--- |
| **Video Input** | `.mp4`, `.mkv`, `.webm`, `.mov`, `.avi`, `.m4v`, `.flv` |
| **Audio Input** | `.mp3`, `.m4a`, `.aac`, `.wav`, `.ogg`, `.flac`, `.opus` |
| **Output** | `.mp4` (with `+faststart` for instant web/mobile playback) |

---

## One-Click Installation (Recommended)

1. Download the latest release zip from **Releases** (or clone this repository).
2. Extract it to any folder.
3. Double-click **`setup.bat`**.

What `setup.bat` does automatically:
- Installs the app into `%LOCALAPPDATA%\Programs\VideoAudioMerger` (no administrator rights required).
- Copies `ffmpeg.exe` if included, detects it in `PATH`, or **automatically downloads the official Windows FFmpeg essentials build** if missing.
- Creates **Desktop** and **Start Menu** shortcuts with the app icon.
- Registers an entry in **Windows Settings → Apps** for clean uninstallation (or run `uninstall.bat`).
- Launches the app immediately when done.

> **Tip:** Both `setup.bat` and `uninstall.bat` automatically display messages in **Turkish** or **English** based on your Windows display language.

---

## Usage

1. Launch **Video & Audio Merger** from your Desktop or Start Menu.
2. Select a **Video File** (`01`). The output path is filled automatically (`<name>_merged.mp4` or `<name>_sesli.mp4`).
3. Select an **Audio File** (`02`). File size and duration appear automatically.
4. *(Optional)* Adjust **Audio Bitrate**, **Audio Codec**, **Trim to shortest stream (`-shortest`)**, or **Open output folder when done**.
5. Click **Merge Video & Audio**.
6. Once complete, click **Open Folder** or **Play Output**.

Use the **`EN | TR`** pill in the top-right corner at any time to switch languages.

---

## Run from Source

Requires **Python 3.10+** and **FFmpeg** (either in `PATH` or placed as `ffmpeg.exe` in the project folder).

```bash
git clone https://github.com/YOUR_USERNAME/video-audio-merger.git
cd video-audio-merger
python video_audio_merger.py
```

Or simply double-click **`run.bat`**.

### Useful CLI Flags

```bash
python video_audio_merger.py --version
python video_audio_merger.py --check-ffmpeg
```

---

## Build Standalone Windows `.exe`

Double-click **`build.bat`**, or run:

```bash
pip install pyinstaller pillow
pyinstaller --clean --noconfirm VideoAudioMerger.spec
```

The standalone executable will be generated at `dist/VideoAudioMerger.exe`.

> **Optional Inno Setup Installer:** If you have [Inno Setup 6](https://jrsoftware.org/isinfo.php) installed, you can compile `installer/VideoAudioMerger.iss` into a single `VideoAudioMerger-Setup-2.0.0.exe`.

---

## Project Structure

```text
video-audio-merger/
├── .github/
│   └── workflows/
│       └── release.yml          # Auto-builds Windows EXE & release zip on git tag
├── assets/
│   ├── banner.png               # README header banner
│   ├── icon.ico                 # Multi-size Windows icon
│   └── icon.png                 # High-resolution app icon
├── installer/
│   └── VideoAudioMerger.iss     # Optional Inno Setup 6 installer script
├── scripts/
│   ├── setup.ps1                # One-click installer logic (EN/TR)
│   └── uninstall.ps1            # One-click uninstaller logic (EN/TR)
├── .gitignore
├── build.bat                    # One-click PyInstaller EXE builder
├── LICENSE                      # MIT License
├── README.md                    # English documentation
├── README.tr.md                 # Turkish documentation
├── requirements.txt             # Optional build dependencies
├── run.bat                      # Quick run from Python source
├── setup.bat                    # One-click Windows installer launcher
├── uninstall.bat                # One-click Windows uninstaller launcher
├── video_audio_merger.py        # Main desktop application
└── VideoAudioMerger.spec        # PyInstaller build configuration
```

---

## What Changed in v2.0.0

- Complete modern dark UI redesign with custom icon, progress bar, and Windows 11 dark title bar.
- Full English & Turkish bilingual UI with live toggle and saved preference.
- Fixed PyInstaller `--onefile` FFmpeg path resolution bug (now uses `sys.executable` directory instead of temp `_MEI` folder).
- Added UTF-8 safe FFmpeg output decoding, cancellation support, overwrite protection, file size/duration hints, and `+faststart` MP4 output.
- Added one-click Windows setup (`setup.bat`), uninstaller (`uninstall.bat`), Inno Setup script, and GitHub Actions release workflow.

---

## Contributing

Pull requests, bug reports, and feature ideas are welcome! Feel free to open an issue or submit a PR.

## License

Licensed under the [MIT License](LICENSE).  
This project calls [FFmpeg](https://ffmpeg.org/) as an external binary and does not redistribute FFmpeg source code inside the repository.
