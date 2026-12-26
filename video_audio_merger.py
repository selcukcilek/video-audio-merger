"""
Video & Audio Merger (TR / EN)
A modern, lightweight, lossless video + audio muxer powered by FFmpeg.
"""

from __future__ import annotations

import ctypes
import json
import locale
import os
import re
import shutil
import subprocess
import sys
import threading
import time
import tkinter as tk
import webbrowser
from tkinter import filedialog, messagebox, ttk
from typing import Optional

APP_NAME = "Video & Audio Merger"
APP_VERSION = "2.0.0"
APP_CONFIG_DIR = os.path.join(
    os.environ.get("APPDATA") or os.path.expanduser("~"), "VideoAudioMerger"
)
APP_CONFIG_PATH = os.path.join(APP_CONFIG_DIR, "config.json")
GITHUB_URL = "https://github.com/YOUR_USERNAME/video-audio-merger"

# Color palette (Modern Slate Dark)
COLORS = {
    "bg": "#0F172A",
    "card": "#1E293B",
    "card_border": "#334155",
    "input_bg": "#0B1220",
    "input_border": "#334155",
    "input_focus": "#3B82F6",
    "text": "#F8FAFC",
    "muted": "#94A3B8",
    "dim": "#64748B",
    "accent": "#3B82F6",
    "accent_hover": "#2563EB",
    "accent_pressed": "#1D4ED8",
    "secondary": "#334155",
    "secondary_hover": "#475569",
    "success": "#10B981",
    "success_bg": "#064E3B",
    "warning": "#F59E0B",
    "error": "#EF4444",
    "error_bg": "#450A0A",
    "danger": "#DC2626",
    "danger_hover": "#B91C1C",
    "progress_track": "#0B1220",
}

TRANSLATIONS = {
    "en": {
        "window_title": "Video & Audio Merger",
        "subtitle": "Fast, lossless video + audio muxer powered by FFmpeg",
        "ffmpeg_ready_local": "FFmpeg ready (local)",
        "ffmpeg_ready_path": "FFmpeg ready (PATH)",
        "ffmpeg_missing": "FFmpeg not found",
        "ffmpeg_help_btn": "How to fix",
        "ffmpeg_help_title": "FFmpeg Not Found",
        "ffmpeg_help_body": (
            "FFmpeg is required to merge video and audio files.\n\n"
            "Easy fix options:\n"
            "1. Run setup.bat from the project folder (one-click installer).\n"
            "2. Place ffmpeg.exe next to this application.\n"
            "3. Install via terminal: winget install Gyan.FFmpeg\n"
            "4. Or add FFmpeg's bin folder to your Windows PATH."
        ),
        "section_files": "FILES",
        "clear_btn": "Clear",
        "video_label": "Video File",
        "audio_label": "Audio File",
        "output_label": "Output File (MP4)",
        "browse_btn": "Browse",
        "save_as_btn": "Save As",
        "hint_empty_video": "MP4, MKV, WEBM, MOV, AVI, M4V, FLV",
        "hint_empty_audio": "MP3, M4A, AAC, WAV, OGG, FLAC, OPUS",
        "hint_empty_output": "Auto-filled after choosing a video",
        "hint_missing_file": "File not found",
        "hint_size": "Size: {size}",
        "hint_size_dur": "Size: {size}  •  Duration: {dur}",
        "section_options": "OPTIONS",
        "bitrate_label": "Audio Bitrate",
        "codec_label": "Audio Codec",
        "codec_aac": "AAC (Best compatibility)",
        "codec_copy": "Copy (Original stream, instant)",
        "shortest_label": "Trim to shortest stream (-shortest)",
        "open_folder_done_label": "Open output folder when done",
        "merge_btn": "Merge Video & Audio",
        "cancel_btn": "Cancel",
        "open_folder_btn": "Open Folder",
        "play_btn": "Play Output",
        "status_ready": "Ready to merge",
        "status_merging": "Merging… {pct}%",
        "status_merging_indet": "Merging… please wait",
        "status_cancelling": "Cancelling…",
        "status_cancelled": "Merge cancelled.",
        "status_done": "Done! Merged in {elapsed}s",
        "status_error": "Error during merge.",
        "err_title": "Error",
        "err_select_files": "Please select valid video and audio files.",
        "err_empty_out": "Output file path cannot be empty.",
        "err_same_path": "Output file cannot be the same as the input video or audio file.",
        "err_ffmpeg_title": "FFmpeg Error",
        "err_unknown": "Unknown FFmpeg error.",
        "done_title": "Merge Complete",
        "done_body": "File saved successfully:\n{out}",
        "default_suffix": "_merged.mp4",
        "video_filter": "Video Files",
        "audio_filter": "Audio Files",
        "mp4_filter": "MP4 Video",
        "all_filter": "All Files",
        "pick_video_title": "Select Video File",
        "pick_audio_title": "Select Audio File",
        "pick_out_title": "Save Merged Video As",
        "footer_right": "Lossless video stream copy  •  MIT License",
    },
    "tr": {
        "window_title": "Video & Ses Birleştirici",
        "subtitle": "FFmpeg tabanlı hızlı ve kayıpsız video + ses birleştirici",
        "ffmpeg_ready_local": "FFmpeg hazır (yerel)",
        "ffmpeg_ready_path": "FFmpeg hazır (PATH)",
        "ffmpeg_missing": "FFmpeg bulunamadı",
        "ffmpeg_help_btn": "Nasıl çözülür?",
        "ffmpeg_help_title": "FFmpeg Bulunamadı",
        "ffmpeg_help_body": (
            "Video ve ses dosyalarını birleştirmek için FFmpeg gereklidir.\n\n"
            "Kolay çözüm yolları:\n"
            "1. Proje klasöründeki setup.bat dosyasını çalıştırın (tek tık kurulum).\n"
            "2. ffmpeg.exe dosyasını bu uygulamanın yanına koyun.\n"
            "3. Terminalden kurun: winget install Gyan.FFmpeg\n"
            "4. Veya FFmpeg'in bin klasörünü Windows PATH'e ekleyin."
        ),
        "section_files": "DOSYALAR",
        "clear_btn": "Temizle",
        "video_label": "Video Dosyası",
        "audio_label": "Ses Dosyası",
        "output_label": "Çıktı Dosyası (MP4)",
        "browse_btn": "Seç",
        "save_as_btn": "Kaydet",
        "hint_empty_video": "MP4, MKV, WEBM, MOV, AVI, M4V, FLV",
        "hint_empty_audio": "MP3, M4A, AAC, WAV, OGG, FLAC, OPUS",
        "hint_empty_output": "Video seçildiğinde otomatik doldurulur",
        "hint_missing_file": "Dosya bulunamadı",
        "hint_size": "Boyut: {size}",
        "hint_size_dur": "Boyut: {size}  •  Süre: {dur}",
        "section_options": "SEÇENEKLER",
        "bitrate_label": "Ses Bit Hızı",
        "codec_label": "Ses Kodeği",
        "codec_aac": "AAC (En iyi uyumluluk)",
        "codec_copy": "Kopyala (Orijinal ses, anında)",
        "shortest_label": "Kısa olan akışa göre kes (-shortest)",
        "open_folder_done_label": "Bitince çıktı klasörünü aç",
        "merge_btn": "Video ve Sesi Birleştir",
        "cancel_btn": "İptal",
        "open_folder_btn": "Klasörü Aç",
        "play_btn": "Videoyu Oynat",
        "status_ready": "Birleştirmeye hazır",
        "status_merging": "Birleştiriliyor… %{pct}",
        "status_merging_indet": "Birleştiriliyor… lütfen bekleyin",
        "status_cancelling": "İptal ediliyor…",
        "status_cancelled": "İşlem iptal edildi.",
        "status_done": "Tamamlandı! ({elapsed} sn)",
        "status_error": "Birleştirme sırasında hata oluştu.",
        "err_title": "Hata",
        "err_select_files": "Lütfen geçerli bir video ve ses dosyası seçin.",
        "err_empty_out": "Çıktı dosyası yolu boş olamaz.",
        "err_same_path": "Çıktı dosyası giriş video veya ses dosyasıyla aynı olamaz.",
        "err_ffmpeg_title": "FFmpeg Hatası",
        "err_unknown": "Bilinmeyen FFmpeg hatası.",
        "done_title": "Tamamlandı",
        "done_body": "Dosya başarıyla kaydedildi:\n{out}",
        "default_suffix": "_sesli.mp4",
        "video_filter": "Video Dosyaları",
        "audio_filter": "Ses Dosyaları",
        "mp4_filter": "MP4 Video",
        "all_filter": "Tüm Dosyalar",
        "pick_video_title": "Video Dosyası Seç",
        "pick_audio_title": "Ses Dosyası Seç",
        "pick_out_title": "Çıktı Dosyasını Kaydet",
        "footer_right": "Kayıpsız video kopyalama  •  MIT Lisansı",
    },
}

DURATION_RE = re.compile(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)")
TIME_RE = re.compile(r"time=(\d+):(\d+):(\d+(?:\.\d+)?)")


def get_app_dir() -> str:
    """Return directory containing the executable (when frozen) or this script."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.abspath(__file__))


def get_resource_path(relative_path: str) -> str:
    """Return path to bundled resource (supports PyInstaller _MEIPASS)."""
    base = getattr(sys, "_MEIPASS", get_app_dir())
    candidate = os.path.join(base, relative_path)
    if os.path.exists(candidate):
        return candidate
    return os.path.join(get_app_dir(), relative_path)


def find_ffmpeg() -> tuple[Optional[str], Optional[str]]:
    """Locate ffmpeg executable. Returns (path, source) where source is 'local' or 'path'."""
    app_dir = get_app_dir()
    exe_name = "ffmpeg.exe" if os.name == "nt" else "ffmpeg"
    local_candidates = [
        os.path.join(app_dir, exe_name),
        os.path.join(app_dir, "bin", exe_name),
        os.path.join(app_dir, "ffmpeg", exe_name),
        os.path.join(app_dir, "ffmpeg", "bin", exe_name),
    ]
    for path in local_candidates:
        if os.path.isfile(path):
            return path, "local"
    which_path = shutil.which("ffmpeg")
    if which_path:
        return which_path, "path"
    return None, None


def detect_default_language() -> str:
    """Detect preferred UI language from saved config or Windows/system locale."""
    try:
        if os.path.isfile(APP_CONFIG_PATH):
            with open(APP_CONFIG_PATH, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            if data.get("lang") in ("en", "tr"):
                return data["lang"]
    except OSError:
        pass
    except json.JSONDecodeError:
        pass

    sys_lang = ""
    try:
        if os.name == "nt":
            lang_id = ctypes.windll.kernel32.GetUserDefaultUILanguage()
            # Primary language ID 0x1F is Turkish
            if (lang_id & 0x3FF) == 0x1F:
                return "tr"
        sys_lang = locale.getlocale()[0] or ""
    except Exception:
        pass
    return "tr" if sys_lang.lower().startswith("tr") else "en"


def save_config(lang: str) -> None:
    try:
        os.makedirs(APP_CONFIG_DIR, exist_ok=True)
        with open(APP_CONFIG_PATH, "w", encoding="utf-8") as fh:
            json.dump({"lang": lang}, fh, indent=2)
    except OSError:
        pass


def format_size(num_bytes: int) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if num_bytes < 1024 or unit == "TB":
            return f"{num_bytes:.1f} {unit}" if unit != "B" else f"{num_bytes} B"
        num_bytes /= 1024
    return f"{num_bytes:.1f} TB"


def format_seconds(sec: float) -> str:
    total = max(0, int(round(sec)))
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    if h > 0:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def parse_hms(h: str, m: str, s: str) -> float:
    return int(h) * 3600 + int(m) * 60 + float(s)


def probe_duration(ffmpeg_path: str, file_path: str) -> Optional[float]:
    """Read media duration quickly via `ffmpeg -i` stderr without needing ffprobe."""
    if not ffmpeg_path or not os.path.isfile(file_path):
        return None
    creationflags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    try:
        proc = subprocess.run(
            [ffmpeg_path, "-hide_banner", "-i", file_path],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=6,
            creationflags=creationflags,
        )
        match = DURATION_RE.search(proc.stderr or "")
        if match:
            return parse_hms(match.group(1), match.group(2), match.group(3))
    except Exception:
        return None
    return None


def enable_windows_polish(root: tk.Tk) -> None:
    """Enable high-DPI sharpness and dark window title bar on Windows 10/11."""
    if os.name != "nt":
        return
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass
    try:
        root.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(root.winfo_id())
        dark = ctypes.c_int(1)
        # DWMWA_USE_IMMUTABLE_DARK_MODE (20 on Win11/20H1+, 19 on older Win10)
        ctypes.windll.dwmapi.DwmSetWindowAttribute(
            hwnd, 20, ctypes.byref(dark), ctypes.sizeof(dark)
        )
    except Exception:
        pass


def open_path_in_os(path: str, select_file: bool = False) -> None:
    if not path:
        return
    try:
        if os.name == "nt":
            if select_file and os.path.isfile(path):
                subprocess.Popen(["explorer", "/select,", os.path.normpath(path)])
            else:
                target = os.path.dirname(path) if os.path.isfile(path) else path
                if os.path.exists(target):
                    os.startfile(target)
        elif sys.platform == "darwin":
            args = ["open", "-R", path] if select_file else ["open", path]
            subprocess.Popen(args)
        else:
            target = os.path.dirname(path) if select_file else path
            subprocess.Popen(["xdg-open", target])
    except Exception:
        pass


def play_file_in_os(path: str) -> None:
    if not os.path.isfile(path):
        return
    try:
        if os.name == "nt":
            os.startfile(path)
        elif sys.platform == "darwin":
            subprocess.Popen(["open", path])
        else:
            subprocess.Popen(["xdg-open", path])
    except Exception:
        pass


class ModernProgressBar(tk.Canvas):
    """Smooth custom flat progress bar supporting determinate and indeterminate modes."""

    def __init__(self, parent, height=8, **kwargs):
        super().__init__(
            parent,
            height=height,
            bg=COLORS["progress_track"],
            highlightthickness=0,
            bd=0,
            **kwargs,
        )
        self._height = height
        self._value = 0.0
        self._color = COLORS["accent"]
        self._indet = False
        self._indet_pos = 0.0
        self._indet_job = None
        self.bind("<Configure>", lambda _e: self._draw())

    def set_value(self, value: float, color: Optional[str] = None) -> None:
        self.stop_indeterminate()
        self._value = max(0.0, min(100.0, value))
        if color:
            self._color = color
        self._draw()

    def set_color(self, color: str) -> None:
        self._color = color
        self._draw()

    def start_indeterminate(self) -> None:
        if self._indet:
            return
        self._indet = True
        self._indet_pos = -0.25
        self._tick_indet()

    def stop_indeterminate(self) -> None:
        self._indet = False
        if self._indet_job is not None:
            try:
                self.after_cancel(self._indet_job)
            except Exception:
                pass
            self._indet_job = None

    def _tick_indet(self) -> None:
        if not self._indet:
            return
        self._indet_pos += 0.028
        if self._indet_pos > 1.05:
            self._indet_pos = -0.28
        self._draw()
        self._indet_job = self.after(18, self._tick_indet)

    def _draw(self) -> None:
        self.delete("all")
        w = max(self.winfo_width(), 1)
        h = self._height
        # Track
        self.create_rectangle(0, 0, w, h, fill=COLORS["progress_track"], outline="")
        if self._indet:
            x1 = max(0, self._indet_pos * w)
            x2 = min(w, (self._indet_pos + 0.28) * w)
            if x2 > x1:
                self.create_rectangle(x1, 0, x2, h, fill=COLORS["accent"], outline="")
        elif self._value > 0:
            fill_w = w * (self._value / 100.0)
            self.create_rectangle(0, 0, fill_w, h, fill=self._color, outline="")


class MergerApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.lang = detect_default_language()

        self.video_var = tk.StringVar()
        self.audio_var = tk.StringVar()
        self.out_var = tk.StringVar()
        self.bitrate_var = tk.StringVar(value="192k")
        self.codec_key = tk.StringVar(value="aac")
        self.shortest_var = tk.BooleanVar(value=True)
        self.open_done_var = tk.BooleanVar(value=False)

        self.video_dur: Optional[float] = None
        self.audio_dur: Optional[float] = None
        self.last_output_path: Optional[str] = None
        self.ffmpeg_path, self.ffmpeg_source = find_ffmpeg()

        self._proc: Optional[subprocess.Popen] = None
        self._cancel_requested = False
        self._is_merging = False
        self._icon_photo: Optional[tk.PhotoImage] = None
        self._header_icon_photo: Optional[tk.PhotoImage] = None

        self._configure_window()
        self._configure_styles()
        self._build_ui()
        self._apply_language()
        self._update_ffmpeg_badge()

        # React to manual edits in path entries
        self.video_var.trace_add("write", lambda *_: self._refresh_file_hint("video"))
        self.audio_var.trace_add("write", lambda *_: self._refresh_file_hint("audio"))
        self.out_var.trace_add("write", lambda *_: self._refresh_file_hint("out"))

    def tr(self, key: str, **kwargs) -> str:
        text = TRANSLATIONS[self.lang].get(key, key)
        return text.format(**kwargs) if kwargs else text

    def _configure_window(self) -> None:
        self.root.configure(bg=COLORS["bg"])
        self.root.resizable(False, False)
        width, height = 660, 625
        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()
        x = max(0, (screen_w - width) // 2)
        y = max(0, (screen_h - height) // 2 - 20)
        self.root.geometry(f"{width}x{height}+{x}+{y}")

        # Set window icon if available
        ico_path = get_resource_path(os.path.join("assets", "icon.ico"))
        png_path = get_resource_path(os.path.join("assets", "icon.png"))
        try:
            if os.name == "nt" and os.path.isfile(ico_path):
                self.root.iconbitmap(ico_path)
            if os.path.isfile(png_path):
                full_img = tk.PhotoImage(file=png_path)
                self._icon_photo = full_img
                self.root.iconphoto(True, full_img)
                # Downscale nicely for 40px header badge
                factor = max(1, full_img.width() // 44)
                self._header_icon_photo = full_img.subsample(factor, factor)
        except Exception:
            pass

        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _configure_styles(self) -> None:
        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except Exception:
            pass

        style.configure(
            "Dark.TCombobox",
            fieldbackground=COLORS["input_bg"],
            background=COLORS["secondary"],
            foreground=COLORS["text"],
            arrowcolor=COLORS["text"],
            bordercolor=COLORS["input_border"],
            lightcolor=COLORS["input_border"],
            darkcolor=COLORS["input_border"],
            padding=5,
        )
        style.map(
            "Dark.TCombobox",
            fieldbackground=[("readonly", COLORS["input_bg"])],
            foreground=[("readonly", COLORS["text"])],
            selectbackground=[("readonly", COLORS["accent"])],
            selectforeground=[("readonly", COLORS["text"])],
        )
        self.root.option_add("*TCombobox*Listbox.background", COLORS["card"])
        self.root.option_add("*TCombobox*Listbox.foreground", COLORS["text"])
        self.root.option_add("*TCombobox*Listbox.selectBackground", COLORS["accent"])
        self.root.option_add("*TCombobox*Listbox.selectForeground", COLORS["text"])

    def _make_button(
        self,
        parent,
        text: str,
        command,
        bg: str,
        hover_bg: str,
        fg: str = "#FFFFFF",
        font=("Segoe UI", 9, "bold"),
        padx: int = 12,
        pady: int = 6,
        width: int = 0,
    ) -> tk.Button:
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg=fg,
            activebackground=hover_bg,
            activeforeground=fg,
            disabledforeground="#94A3B8",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=font,
            padx=padx,
            pady=pady,
            highlightthickness=0,
        )
        if width:
            btn.configure(width=width)

        def on_enter(_e):
            if str(btn["state"]) != "disabled":
                btn.configure(bg=hover_bg)

        def on_leave(_e):
            if str(btn["state"]) != "disabled":
                btn.configure(bg=bg)

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        btn._base_bg = bg
        btn._hover_bg = hover_bg
        return btn

    def _make_entry(self, parent, textvariable: tk.StringVar) -> tk.Frame:
        wrap = tk.Frame(parent, bg=COLORS["input_border"], padx=1, pady=1)
        entry = tk.Entry(
            wrap,
            textvariable=textvariable,
            bg=COLORS["input_bg"],
            fg=COLORS["text"],
            insertbackground=COLORS["text"],
            selectbackground=COLORS["accent"],
            selectforeground="#FFFFFF",
            relief="flat",
            bd=0,
            font=("Segoe UI", 9),
        )
        entry.pack(fill="x", ipady=6, ipadx=8)
        entry.bind("<FocusIn>", lambda _e: wrap.configure(bg=COLORS["input_focus"]))
        entry.bind("<FocusOut>", lambda _e: wrap.configure(bg=COLORS["input_border"]))
        return wrap

    def _build_ui(self) -> None:
        container = tk.Frame(self.root, bg=COLORS["bg"], padx=24, pady=20)
        container.pack(fill="both", expand=True)

        # Header
        header = tk.Frame(container, bg=COLORS["bg"])
        header.pack(fill="x", pady=(0, 14))

        left_hdr = tk.Frame(header, bg=COLORS["bg"])
        left_hdr.pack(side="left", fill="y")

        if self._header_icon_photo is not None:
            icon_lbl = tk.Label(
                left_hdr, image=self._header_icon_photo, bg=COLORS["bg"], bd=0
            )
            icon_lbl.pack(side="left", padx=(0, 12))
        else:
            badge = tk.Canvas(
                left_hdr, width=42, height=42, bg=COLORS["bg"], highlightthickness=0
            )
            badge.pack(side="left", padx=(0, 12))
            badge.create_rectangle(2, 2, 40, 40, fill=COLORS["accent"], outline="")
            badge.create_polygon(16, 12, 16, 30, 31, 21, fill="#FFFFFF")

        title_stack = tk.Frame(left_hdr, bg=COLORS["bg"])
        title_stack.pack(side="left")

        self.lbl_title = tk.Label(
            title_stack,
            text="",
            bg=COLORS["bg"],
            fg=COLORS["text"],
            font=("Segoe UI", 16, "bold"),
        )
        self.lbl_title.pack(anchor="w")

        self.lbl_subtitle = tk.Label(
            title_stack,
            text="",
            bg=COLORS["bg"],
            fg=COLORS["muted"],
            font=("Segoe UI", 9),
        )
        self.lbl_subtitle.pack(anchor="w")

        # Language switcher pill (EN / TR)
        lang_wrap = tk.Frame(
            header,
            bg=COLORS["card_border"],
            padx=1,
            pady=1,
        )
        lang_wrap.pack(side="right", anchor="n", pady=(4, 0))
        lang_inner = tk.Frame(lang_wrap, bg=COLORS["card"], padx=3, pady=3)
        lang_inner.pack()

        self.btn_lang_en = tk.Button(
            lang_inner,
            text="EN",
            command=lambda: self.set_language("en"),
            font=("Segoe UI", 8, "bold"),
            relief="flat",
            bd=0,
            padx=10,
            pady=3,
            cursor="hand2",
            highlightthickness=0,
        )
        self.btn_lang_en.pack(side="left", padx=(0, 2))

        self.btn_lang_tr = tk.Button(
            lang_inner,
            text="TR",
            command=lambda: self.set_language("tr"),
            font=("Segoe UI", 8, "bold"),
            relief="flat",
            bd=0,
            padx=10,
            pady=3,
            cursor="hand2",
            highlightthickness=0,
        )
        self.btn_lang_tr.pack(side="left")

        # FFmpeg status bar
        ffmpeg_bar = tk.Frame(
            container,
            bg=COLORS["card"],
            highlightbackground=COLORS["card_border"],
            highlightthickness=1,
            padx=12,
            pady=7,
        )
        ffmpeg_bar.pack(fill="x", pady=(0, 12))

        self.ffmpeg_dot = tk.Canvas(
            ffmpeg_bar, width=10, height=10, bg=COLORS["card"], highlightthickness=0
        )
        self.ffmpeg_dot.pack(side="left", padx=(0, 8))

        self.lbl_ffmpeg = tk.Label(
            ffmpeg_bar,
            text="",
            bg=COLORS["card"],
            fg=COLORS["text"],
            font=("Segoe UI", 8, "bold"),
        )
        self.lbl_ffmpeg.pack(side="left")

        self.btn_ffmpeg_help = self._make_button(
            ffmpeg_bar,
            text="",
            command=self._show_ffmpeg_help,
            bg=COLORS["secondary"],
            hover_bg=COLORS["secondary_hover"],
            font=("Segoe UI", 8, "bold"),
            padx=9,
            pady=2,
        )
        self.btn_ffmpeg_help.pack(side="right")

        # Card 1: Files
        files_outer = tk.Frame(
            container,
            bg=COLORS["card"],
            highlightbackground=COLORS["card_border"],
            highlightthickness=1,
            padx=18,
            pady=14,
        )
        files_outer.pack(fill="x", pady=(0, 12))

        files_hdr = tk.Frame(files_outer, bg=COLORS["card"])
        files_hdr.pack(fill="x", pady=(0, 10))

        self.lbl_sec_files = tk.Label(
            files_hdr,
            text="",
            bg=COLORS["card"],
            fg=COLORS["accent"],
            font=("Segoe UI", 8, "bold"),
        )
        self.lbl_sec_files.pack(side="left")

        self.btn_clear = self._make_button(
            files_hdr,
            text="",
            command=self._clear_fields,
            bg=COLORS["card"],
            hover_bg=COLORS["secondary"],
            fg=COLORS["muted"],
            font=("Segoe UI", 8),
            padx=8,
            pady=2,
        )
        self.btn_clear.pack(side="right")

        # Video Row
        self.lbl_video, self.lbl_video_hint, self.btn_video = self._build_file_row(
            files_outer, "01", self.video_var, self.pick_video
        )
        # Audio Row
        self.lbl_audio, self.lbl_audio_hint, self.btn_audio = self._build_file_row(
            files_outer, "02", self.audio_var, self.pick_audio
        )
        # Output Row
        self.lbl_out, self.lbl_out_hint, self.btn_out = self._build_file_row(
            files_outer, "03", self.out_var, self.pick_out, last=True
        )

        # Card 2: Options
        opts_outer = tk.Frame(
            container,
            bg=COLORS["card"],
            highlightbackground=COLORS["card_border"],
            highlightthickness=1,
            padx=18,
            pady=13,
        )
        opts_outer.pack(fill="x", pady=(0, 14))

        self.lbl_sec_opts = tk.Label(
            opts_outer,
            text="",
            bg=COLORS["card"],
            fg=COLORS["accent"],
            font=("Segoe UI", 8, "bold"),
        )
        self.lbl_sec_opts.pack(anchor="w", pady=(0, 10))

        opts_grid = tk.Frame(opts_outer, bg=COLORS["card"])
        opts_grid.pack(fill="x")
        opts_grid.columnconfigure(0, weight=1)
        opts_grid.columnconfigure(1, weight=2)

        self.lbl_bitrate = tk.Label(
            opts_grid,
            text="",
            bg=COLORS["card"],
            fg=COLORS["muted"],
            font=("Segoe UI", 8, "bold"),
        )
        self.lbl_bitrate.grid(row=0, column=0, sticky="w", pady=(0, 4), padx=(0, 12))

        self.lbl_codec = tk.Label(
            opts_grid,
            text="",
            bg=COLORS["card"],
            fg=COLORS["muted"],
            font=("Segoe UI", 8, "bold"),
        )
        self.lbl_codec.grid(row=0, column=1, sticky="w", pady=(0, 4))

        self.cmb_bitrate = ttk.Combobox(
            opts_grid,
            textvariable=self.bitrate_var,
            values=("128k", "192k", "256k", "320k"),
            state="readonly",
            style="Dark.TCombobox",
            font=("Segoe UI", 9),
        )
        self.cmb_bitrate.grid(row=1, column=0, sticky="ew", padx=(0, 12))

        self.cmb_codec = ttk.Combobox(
            opts_grid,
            state="readonly",
            style="Dark.TCombobox",
            font=("Segoe UI", 9),
        )
        self.cmb_codec.grid(row=1, column=1, sticky="ew")
        self.cmb_codec.bind("<<ComboboxSelected>>", self._on_codec_changed)

        checks_row = tk.Frame(opts_outer, bg=COLORS["card"])
        checks_row.pack(fill="x", pady=(10, 0))

        self.chk_shortest = tk.Checkbutton(
            checks_row,
            text="",
            variable=self.shortest_var,
            bg=COLORS["card"],
            fg=COLORS["text"],
            activebackground=COLORS["card"],
            activeforeground=COLORS["text"],
            selectcolor=COLORS["input_bg"],
            highlightthickness=0,
            bd=0,
            font=("Segoe UI", 9),
            cursor="hand2",
        )
        self.chk_shortest.pack(side="left", padx=(0, 18))

        self.chk_open_done = tk.Checkbutton(
            checks_row,
            text="",
            variable=self.open_done_var,
            bg=COLORS["card"],
            fg=COLORS["text"],
            activebackground=COLORS["card"],
            activeforeground=COLORS["text"],
            selectcolor=COLORS["input_bg"],
            highlightthickness=0,
            bd=0,
            font=("Segoe UI", 9),
            cursor="hand2",
        )
        self.chk_open_done.pack(side="left")

        # Action Area
        action_row = tk.Frame(container, bg=COLORS["bg"])
        action_row.pack(fill="x", pady=(0, 10))

        self.btn_merge = self._make_button(
            action_row,
            text="",
            command=self.start_merge,
            bg=COLORS["accent"],
            hover_bg=COLORS["accent_hover"],
            font=("Segoe UI", 10, "bold"),
            pady=11,
        )
        self.btn_merge.pack(side="left", fill="x", expand=True)

        self.btn_cancel = self._make_button(
            action_row,
            text="",
            command=self.cancel_merge,
            bg=COLORS["danger"],
            hover_bg=COLORS["danger_hover"],
            font=("Segoe UI", 10, "bold"),
            padx=18,
            pady=11,
        )

        # Progress Bar
        self.progress = ModernProgressBar(container, height=8)
        self.progress.pack(fill="x", pady=(0, 8))

        # Status & post-merge quick actions
        status_row = tk.Frame(container, bg=COLORS["bg"])
        status_row.pack(fill="x", pady=(0, 10))

        self.lbl_status = tk.Label(
            status_row,
            text="",
            bg=COLORS["bg"],
            fg=COLORS["muted"],
            font=("Segoe UI", 9),
        )
        self.lbl_status.pack(side="left")

        self.post_btns = tk.Frame(status_row, bg=COLORS["bg"])
        self.btn_open_folder = self._make_button(
            self.post_btns,
            text="",
            command=lambda: open_path_in_os(self.last_output_path or "", select_file=True),
            bg=COLORS["secondary"],
            hover_bg=COLORS["secondary_hover"],
            font=("Segoe UI", 8, "bold"),
            padx=10,
            pady=4,
        )
        self.btn_open_folder.pack(side="left", padx=(0, 6))

        self.btn_play = self._make_button(
            self.post_btns,
            text="",
            command=lambda: play_file_in_os(self.last_output_path or ""),
            bg=COLORS["success"],
            hover_bg="#059669",
            font=("Segoe UI", 8, "bold"),
            padx=10,
            pady=4,
        )
        self.btn_play.pack(side="left")

        # Footer
        footer = tk.Frame(container, bg=COLORS["bg"])
        footer.pack(side="bottom", fill="x")

        tk.Label(
            footer,
            text=f"v{APP_VERSION}",
            bg=COLORS["bg"],
            fg=COLORS["dim"],
            font=("Segoe UI", 8),
        ).pack(side="left")

        self.lbl_footer_right = tk.Label(
            footer,
            text="",
            bg=COLORS["bg"],
            fg=COLORS["dim"],
            font=("Segoe UI", 8),
            cursor="hand2",
        )
        self.lbl_footer_right.pack(side="right")
        self.lbl_footer_right.bind(
            "<Button-1>", lambda _e: webbrowser.open(GITHUB_URL)
        )

    def _build_file_row(self, parent, num: str, var: tk.StringVar, cmd, last: bool = False):
        row_frame = tk.Frame(parent, bg=COLORS["card"])
        row_frame.pack(fill="x", pady=(0, 0 if last else 11))

        top_line = tk.Frame(row_frame, bg=COLORS["card"])
        top_line.pack(fill="x", pady=(0, 3))

        tk.Label(
            top_line,
            text=num,
            bg=COLORS["input_bg"],
            fg=COLORS["accent"],
            font=("Segoe UI", 7, "bold"),
            padx=5,
            pady=1,
        ).pack(side="left", padx=(0, 7))

        lbl = tk.Label(
            top_line,
            text="",
            bg=COLORS["card"],
            fg=COLORS["text"],
            font=("Segoe UI", 9, "bold"),
        )
        lbl.pack(side="left")

        hint_lbl = tk.Label(
            top_line,
            text="",
            bg=COLORS["card"],
            fg=COLORS["dim"],
            font=("Segoe UI", 8),
        )
        hint_lbl.pack(side="right")

        input_line = tk.Frame(row_frame, bg=COLORS["card"])
        input_line.pack(fill="x")

        entry_wrap = self._make_entry(input_line, var)
        entry_wrap.pack(side="left", fill="x", expand=True, padx=(0, 8))

        btn = self._make_button(
            input_line,
            text="",
            command=cmd,
            bg=COLORS["secondary"],
            hover_bg=COLORS["secondary_hover"],
            font=("Segoe UI", 9, "bold"),
            width=9,
            pady=6,
        )
        btn.pack(side="right")
        return lbl, hint_lbl, btn

    def set_language(self, lang: str) -> None:
        if lang not in ("en", "tr"):
            return
        self.lang = lang
        save_config(lang)
        self._apply_language()

    def _apply_language(self) -> None:
        self.root.title(f"{self.tr('window_title')} — v{APP_VERSION}")
        self.lbl_title.configure(text=self.tr("window_title"))
        self.lbl_subtitle.configure(text=self.tr("subtitle"))

        # Language toggle pill highlight
        if self.lang == "en":
            self.btn_lang_en.configure(bg=COLORS["accent"], fg="#FFFFFF")
            self.btn_lang_tr.configure(bg=COLORS["card"], fg=COLORS["muted"])
        else:
            self.btn_lang_tr.configure(bg=COLORS["accent"], fg="#FFFFFF")
            self.btn_lang_en.configure(bg=COLORS["card"], fg=COLORS["muted"])

        self.lbl_sec_files.configure(text=self.tr("section_files"))
        self.btn_clear.configure(text=self.tr("clear_btn"))
        self.lbl_video.configure(text=self.tr("video_label"))
        self.lbl_audio.configure(text=self.tr("audio_label"))
        self.lbl_out.configure(text=self.tr("output_label"))
        self.btn_video.configure(text=self.tr("browse_btn"))
        self.btn_audio.configure(text=self.tr("browse_btn"))
        self.btn_out.configure(text=self.tr("save_as_btn"))

        self.lbl_sec_opts.configure(text=self.tr("section_options"))
        self.lbl_bitrate.configure(text=self.tr("bitrate_label"))
        self.lbl_codec.configure(text=self.tr("codec_label"))
        codec_values = (self.tr("codec_aac"), self.tr("codec_copy"))
        self.cmb_codec.configure(values=codec_values)
        self.cmb_codec.current(0 if self.codec_key.get() == "aac" else 1)
        self._on_codec_changed()

        self.chk_shortest.configure(text=self.tr("shortest_label"))
        self.chk_open_done.configure(text=self.tr("open_folder_done_label"))

        self.btn_merge.configure(text=self.tr("merge_btn"))
        self.btn_cancel.configure(text=self.tr("cancel_btn"))
        self.btn_open_folder.configure(text=self.tr("open_folder_btn"))
        self.btn_play.configure(text=self.tr("play_btn"))
        self.btn_ffmpeg_help.configure(text=self.tr("ffmpeg_help_btn"))
        self.lbl_footer_right.configure(text=self.tr("footer_right"))

        if not self._is_merging:
            self.lbl_status.configure(text=self.tr("status_ready"), fg=COLORS["muted"])

        self._update_ffmpeg_badge()
        self._refresh_file_hint("video")
        self._refresh_file_hint("audio")
        self._refresh_file_hint("out")

    def _on_codec_changed(self, _event=None) -> None:
        idx = self.cmb_codec.current()
        if idx == 1:
            self.codec_key.set("copy")
            self.cmb_bitrate.configure(state="disabled")
        else:
            self.codec_key.set("aac")
            self.cmb_bitrate.configure(state="readonly")

    def _update_ffmpeg_badge(self) -> None:
        self.ffmpeg_path, self.ffmpeg_source = find_ffmpeg()
        self.ffmpeg_dot.delete("all")
        if self.ffmpeg_path:
            self.ffmpeg_dot.create_oval(1, 1, 9, 9, fill=COLORS["success"], outline="")
            key = "ffmpeg_ready_local" if self.ffmpeg_source == "local" else "ffmpeg_ready_path"
            self.lbl_ffmpeg.configure(text=self.tr(key), fg=COLORS["success"])
            self.btn_ffmpeg_help.pack_forget()
        else:
            self.ffmpeg_dot.create_oval(1, 1, 9, 9, fill=COLORS["error"], outline="")
            self.lbl_ffmpeg.configure(text=self.tr("ffmpeg_missing"), fg=COLORS["error"])
            self.btn_ffmpeg_help.pack(side="right")

    def _show_ffmpeg_help(self) -> None:
        messagebox.showinfo(self.tr("ffmpeg_help_title"), self.tr("ffmpeg_help_body"))

    def _refresh_file_hint(self, kind: str) -> None:
        if kind == "video":
            path = self.video_var.get().strip()
            lbl = self.lbl_video_hint
            empty_key = "hint_empty_video"
            dur = self.video_dur
        elif kind == "audio":
            path = self.audio_var.get().strip()
            lbl = self.lbl_audio_hint
            empty_key = "hint_empty_audio"
            dur = self.audio_dur
        else:
            path = self.out_var.get().strip()
            lbl = self.lbl_out_hint
            lbl.configure(
                text=os.path.basename(path) if path else self.tr("hint_empty_output"),
                fg=COLORS["muted"] if path else COLORS["dim"],
            )
            return

        if not path:
            lbl.configure(text=self.tr(empty_key), fg=COLORS["dim"])
            return
        if not os.path.isfile(path):
            lbl.configure(text=self.tr("hint_missing_file"), fg=COLORS["warning"])
            return
        size_str = format_size(os.path.getsize(path))
        if dur is not None:
            lbl.configure(
                text=self.tr("hint_size_dur", size=size_str, dur=format_seconds(dur)),
                fg=COLORS["muted"],
            )
        else:
            lbl.configure(text=self.tr("hint_size", size=size_str), fg=COLORS["muted"])

    def _probe_async(self, kind: str, path: str) -> None:
        ffmpeg = self.ffmpeg_path
        if not ffmpeg:
            return

        def worker():
            dur = probe_duration(ffmpeg, path)

            def apply():
                current = self.video_var.get().strip() if kind == "video" else self.audio_var.get().strip()
                if current == path:
                    if kind == "video":
                        self.video_dur = dur
                    else:
                        self.audio_dur = dur
                    self._refresh_file_hint(kind)

            self.root.after(0, apply)

        threading.Thread(target=worker, daemon=True).start()

    def _clear_fields(self) -> None:
        if self._is_merging:
            return
        self.video_var.set("")
        self.audio_var.set("")
        self.out_var.set("")
        self.video_dur = None
        self.audio_dur = None
        self.post_btns.pack_forget()
        self.progress.set_value(0, COLORS["accent"])
        self.lbl_status.configure(text=self.tr("status_ready"), fg=COLORS["muted"])

    def pick_video(self) -> None:
        path = filedialog.askopenfilename(
            title=self.tr("pick_video_title"),
            filetypes=[
                (self.tr("video_filter"), "*.mp4 *.mkv *.webm *.mov *.avi *.m4v *.flv"),
                (self.tr("all_filter"), "*.*"),
            ],
        )
        if path:
            self.video_dur = None
            self.video_var.set(path)
            if not self.out_var.get().strip():
                base, _ = os.path.splitext(path)
                self.out_var.set(base + self.tr("default_suffix"))
            self._probe_async("video", path)

    def pick_audio(self) -> None:
        path = filedialog.askopenfilename(
            title=self.tr("pick_audio_title"),
            filetypes=[
                (self.tr("audio_filter"), "*.mp3 *.m4a *.aac *.wav *.ogg *.flac *.opus"),
                (self.tr("all_filter"), "*.*"),
            ],
        )
        if path:
            self.audio_dur = None
            self.audio_var.set(path)
            self._probe_async("audio", path)

    def pick_out(self) -> None:
        path = filedialog.asksaveasfilename(
            title=self.tr("pick_out_title"),
            defaultextension=".mp4",
            filetypes=[(self.tr("mp4_filter"), "*.mp4"), (self.tr("all_filter"), "*.*")],
        )
        if path:
            self.out_var.set(path)

    def _set_controls_state(self, merging: bool) -> None:
        self._is_merging = merging
        state = "disabled" if merging else "normal"
        self.btn_video.configure(state=state)
        self.btn_audio.configure(state=state)
        self.btn_out.configure(state=state)
        self.btn_clear.configure(state=state)
        self.btn_merge.configure(state=state)
        if merging:
            self.post_btns.pack_forget()
            self.btn_cancel.pack(side="right", padx=(8, 0))
        else:
            self.btn_cancel.pack_forget()

    def start_merge(self) -> None:
        video = self.video_var.get().strip()
        audio = self.audio_var.get().strip()
        out = self.out_var.get().strip()

        if not os.path.isfile(video) or not os.path.isfile(audio):
            messagebox.showerror(self.tr("err_title"), self.tr("err_select_files"))
            return
        if not out:
            messagebox.showerror(self.tr("err_title"), self.tr("err_empty_out"))
            return
        norm_out = os.path.normcase(os.path.abspath(out))
        if norm_out in (
            os.path.normcase(os.path.abspath(video)),
            os.path.normcase(os.path.abspath(audio)),
        ):
            messagebox.showerror(self.tr("err_title"), self.tr("err_same_path"))
            return

        self._update_ffmpeg_badge()
        if not self.ffmpeg_path:
            messagebox.showerror(self.tr("ffmpeg_help_title"), self.tr("ffmpeg_help_body"))
            return

        self._cancel_requested = False
        self._set_controls_state(True)
        self.progress.set_value(0, COLORS["accent"])
        self.progress.start_indeterminate()
        self.lbl_status.configure(text=self.tr("status_merging_indet"), fg=COLORS["text"])

        codec = self.codec_key.get()
        bitrate = self.bitrate_var.get()
        shortest = self.shortest_var.get()

        threading.Thread(
            target=self._run_ffmpeg,
            args=(self.ffmpeg_path, video, audio, out, codec, bitrate, shortest),
            daemon=True,
        ).start()

    def cancel_merge(self) -> None:
        if self._proc and self._proc.poll() is None:
            self._cancel_requested = True
            self.lbl_status.configure(text=self.tr("status_cancelling"), fg=COLORS["warning"])
            try:
                self._proc.terminate()
            except Exception:
                pass

    def _run_ffmpeg(
        self,
        ffmpeg: str,
        video: str,
        audio: str,
        out: str,
        codec: str,
        bitrate: str,
        shortest: bool,
    ) -> None:
        start_time = time.time()
        target_dur = self.video_dur
        if shortest and self.video_dur and self.audio_dur:
            target_dur = min(self.video_dur, self.audio_dur)
        elif target_dur is None:
            target_dur = probe_duration(ffmpeg, video)

        cmd = [ffmpeg, "-y", "-hide_banner", "-i", video, "-i", audio, "-c:v", "copy"]
        if codec == "copy":
            cmd.extend(["-c:a", "copy"])
        else:
            cmd.extend(["-c:a", "aac", "-b:a", bitrate])
        cmd.extend(["-map", "0:v:0", "-map", "1:a:0"])
        if shortest:
            cmd.append("-shortest")
        cmd.extend(["-movflags", "+faststart", out])

        creationflags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
        stderr_tail: list[str] = []
        returncode = -1

        try:
            self._proc = subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.PIPE,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=creationflags,
            )
            assert self._proc.stderr is not None
            for line in self._proc.stderr:
                stderr_tail.append(line)
                if len(stderr_tail) > 40:
                    stderr_tail.pop(0)
                if target_dur and target_dur > 0:
                    match = TIME_RE.search(line)
                    if match:
                        cur = parse_hms(match.group(1), match.group(2), match.group(3))
                        pct = min(99, max(1, int((cur / target_dur) * 100)))
                        self.root.after(0, lambda p=pct: self._update_progress(p))
            returncode = self._proc.wait()
        except Exception as exc:
            stderr_tail.append(str(exc))
            returncode = -1
        finally:
            self._proc = None

        elapsed = time.time() - start_time
        err_text = "".join(stderr_tail)[-900:].strip()

        def finish():
            self.progress.stop_indeterminate()
            self._set_controls_state(False)
            if self._cancel_requested:
                self.progress.set_value(0, COLORS["warning"])
                self.lbl_status.configure(text=self.tr("status_cancelled"), fg=COLORS["warning"])
                # Remove incomplete output file created before cancellation
                try:
                    if os.path.isfile(out) and os.path.getsize(out) < 1024 * 1024:
                        os.remove(out)
                except OSError:
                    pass
                return

            if returncode == 0:
                self.last_output_path = out
                self.progress.set_value(100, COLORS["success"])
                self.lbl_status.configure(
                    text=self.tr("status_done", elapsed=f"{elapsed:.1f}"),
                    fg=COLORS["success"],
                )
                self.post_btns.pack(side="right")
                if self.open_done_var.get():
                    open_path_in_os(out, select_file=True)
                messagebox.showinfo(self.tr("done_title"), self.tr("done_body", out=out))
            else:
                self.progress.set_value(100, COLORS["error"])
                self.lbl_status.configure(text=self.tr("status_error"), fg=COLORS["error"])
                messagebox.showerror(
                    self.tr("err_ffmpeg_title"), err_text or self.tr("err_unknown")
                )

        self.root.after(0, finish)

    def _update_progress(self, pct: int) -> None:
        if not self._is_merging or self._cancel_requested:
            return
        self.progress.set_value(pct, COLORS["accent"])
        self.lbl_status.configure(text=self.tr("status_merging", pct=pct), fg=COLORS["text"])

    def _on_close(self) -> None:
        if self._proc and self._proc.poll() is None:
            try:
                self._proc.terminate()
            except Exception:
                pass
        self.root.destroy()


def main() -> int:
    if "--version" in sys.argv:
        print(f"{APP_NAME} v{APP_VERSION}")
        return 0
    if "--check-ffmpeg" in sys.argv:
        path, source = find_ffmpeg()
        if path:
            print(f"OK ({source}): {path}")
            return 0
        print("MISSING: ffmpeg not found")
        return 1

    root = tk.Tk()
    enable_windows_polish(root)
    MergerApp(root)
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
