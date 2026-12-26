<div align="center">

<img src="assets/banner.png" alt="Video & Ses Birleştirici Banner" width="100%" />

<br />

[English (README.md)](README.md) • **Türkçe**

[![Platform](https://img.shields.io/badge/platform-Windows%2010%20%2F%2011-0078D6?style=flat-square&logo=windows)](https://github.com/YOUR_USERNAME/video-audio-merger/releases)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![FFmpeg](https://img.shields.io/badge/altyap%C4%B1-FFmpeg-007808?style=flat-square&logo=ffmpeg&logoColor=white)](https://ffmpeg.org/)
[![Diller](https://img.shields.io/badge/aray%C3%BCz-T%C3%BCrk%C3%A7e%20%7C%20English-3B82F6?style=flat-square)](#ozellikler)
[![Lisans](https://img.shields.io/badge/lisans-MIT-10B981?style=flat-square)](LICENSE)

FFmpeg kullanarak bir video dosyası ile ayrı bir ses dosyasını görüntüyü yeniden kodlamadan (**kayıpsız ve çok hızlı**) birleştiren modern, hafif Windows masaüstü uygulaması.

</div>

---

## Özellikler

- **Modern Koyu Arayüz** — Slate koyu tema, keskin high-DPI yazı tipleri, özel uygulama ikonu ve Windows 10/11 koyu başlık çubuğu.
- **Anında Çift Dil Desteği (TR / EN)** — Uygulamayı yeniden başlatmadan sağ üstteki düğmeyle Türkçe ve İngilizce arasında geçiş yapabilirsiniz. Seçiminiz otomatik kaydedilir.
- **Kayıpsız & Hızlı Video Kopyalama** — `-c:v copy` kullandığı için video kalitesi %100 korunur ve birleştirme saniyeler içinde tamamlanır.
- **Esnek Ses Ayarları** — En yüksek MP4 uyumluluğu için **AAC** (`128k` / `192k` / `256k` / `320k`), `.m4a`/`.aac` için anında kayıpsız **Kopyala** seçeneği.
- **Canlı İlerleme ve İptal** — FFmpeg çıktısından gerçek yüzde takibi, dosya boyutu/süre önizlemesi ve güvenli **İptal** düğmesi.
- **Akıllı FFmpeg Algılama** — `ffmpeg.exe` dosyasını uygulama yanında, `bin/` veya `ffmpeg/` klasöründe ya da Windows `PATH` içinde otomatik bulur (PyInstaller `.exe` modunda sorunsuz çalışır).
- **Tek Tık Kurulum (`setup.bat`)** — Çift tıklayarak uygulamayı kurar, FFmpeg yoksa otomatik indirir, Masaüstü & Başlat Menüsü kısayolları oluşturur ve kaldırma kaydı ekler.
- **Hızlı Tamamlama Aksiyonları** — İşlem bittiğinde tek tıkla klasörü açma veya videoyu oynatma.
- **Ek Runtime Bağımlılığı Yok** — Sadece Python standart kütüphanesi (`tkinter`) ile çalışır.

---

## Desteklenen Formatlar

| Tür | Uzantılar |
| :--- | :--- |
| **Video Girişi** | `.mp4`, `.mkv`, `.webm`, `.mov`, `.avi`, `.m4v`, `.flv` |
| **Ses Girişi** | `.mp3`, `.m4a`, `.aac`, `.wav`, `.ogg`, `.flac`, `.opus` |
| **Çıktı** | `.mp4` (hızlı açılış için `+faststart` etkin) |

---

## Tek Tıkla Kurulum (Önerilen)

1. **Releases** sayfasından son sürüm zip dosyasını indirin (veya depoyu klonlayın).
2. Bir klasöre çıkartın.
3. **`setup.bat`** dosyasına çift tıklayın.

`setup.bat` otomatik olarak şunları yapar:
- Uygulamayı `%LOCALAPPDATA%\Programs\VideoAudioMerger` klasörüne kurar (yönetici izni gerekmez).
- Yanında `ffmpeg.exe` varsa kopyalar, `PATH`'te varsa kullanır; hiçbiri yoksa **resmi Windows FFmpeg paketini otomatik indirip kurar**.
- Uygulama simgesiyle **Masaüstü** ve **Başlat Menüsü** kısayollarını oluşturur.
- **Windows Ayarlar → Yüklü Uygulamalar** listesine kaldırma kaydı ekler (isterseniz `uninstall.bat` ile de kaldırabilirsiniz).
- Kurulum bitince uygulamayı otomatik başlatır.

---

## Kullanım

1. Masaüstü veya Başlat Menüsü kısayolundan uygulamayı açın.
2. **Video Dosyası** (`01`) seçin. Çıktı yolu otomatik doldurulur (`<dosya>_sesli.mp4` veya `<dosya>_merged.mp4`).
3. **Ses Dosyası** (`02`) seçin. Dosya boyutu ve süre otomatik gösterilir.
4. *(İsteğe bağlı)* **Ses Bit Hızı**, **Ses Kodeği**, **Kısa olan akışa göre kes (`-shortest`)** veya **Bitince çıktı klasörünü aç** ayarlarını seçin.
5. **Video ve Sesi Birleştir** düğmesine tıklayın.
6. Tamamlandığında **Klasörü Aç** veya **Videoyu Oynat** ile sonuca ulaşın.

---

## Kaynak Koddan Çalıştırma

**Python 3.10+** ve **FFmpeg** gerektirir (`PATH` içinde veya proje klasöründe `ffmpeg.exe`).

```bash
git clone https://github.com/YOUR_USERNAME/video-audio-merger.git
cd video-audio-merger
python video_audio_merger.py
```

Veya doğrudan **`run.bat`** dosyasına çift tıklayabilirsiniz.

---

## Bağımsız Windows `.exe` Oluşturma

**`build.bat`** dosyasına çift tıklayın veya şu komutu çalıştırın:

```bash
pip install pyinstaller pillow
pyinstaller --clean --noconfirm VideoAudioMerger.spec
```

Oluşturulan çalıştırılabilir dosya `dist/VideoAudioMerger.exe` konumunda hazır olur.

> **İsteğe Bağlı Inno Setup Paketi:** Bilgisayarınızda [Inno Setup 6](https://jrsoftware.org/isinfo.php) kuruluysa `installer/VideoAudioMerger.iss` dosyasını derleyerek tek dosya `VideoAudioMerger-Setup-2.0.0.exe` oluşturabilirsiniz.

---

## Lisans

[MIT Lisansı](LICENSE) altında lisanslanmıştır.  
Bu proje [FFmpeg](https://ffmpeg.org/)'i harici bir araç olarak çağırır; FFmpeg kaynak/ikili dosyaları GitHub deposuna dahil edilmez.
