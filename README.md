# 📱 APK Screenshot Toolkit

[![CI](https://github.com/Neaterry6/apk-screenshot-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/Neaterry6/apk-screenshot-toolkit/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

Screenshot and screen-record Android apps/APKs over ADB — install, launch, rotate landscape/portrait, capture, pull.

Part of the open-source toolkit by [Neaterry6](https://github.com/Neaterry6) — see the profile for the full suite (scrapers, builders, security, screenshot and media tools).

## ✨ Features

- `devices` — list connected Android devices/emulators
- `install app.apk` then `launch com.example.app`
- `shot -o screen.png` — instant PNG screenshot via `adb exec-out`
- `record --seconds 30 -o demo.mp4` — screenrecord + pull to your PC
- `rotate landscape|portrait` — force orientation for angled shots
- Resolution presets: `wm size` override for mobile/tablet/TV captures, with reset

## 📦 Install

Requires Python 3.10+.

```bash
pip install git+https://github.com/Neaterry6/apk-screenshot-toolkit
```

Or from a clone (editable, for development):

```bash
git clone https://github.com/Neaterry6/apk-screenshot-toolkit
cd apk-screenshot-toolkit
pip install -e .
```

> **Requirements:** Android platform-tools (`adb`) on PATH, USB debugging enabled on the device (or a running emulator).

## 🚀 Usage

```bash
apk-screenshot devices
apk-screenshot install app.apk
apk-screenshot launch net.dconco.hiphotos
apk-screenshot rotate landscape && apk-screenshot shot -o landscape.png
apk-screenshot record --seconds 30 -o demo.mp4
apk-screenshot preset tablet   # 1600x2560 override; `preset reset` to undo
```

Run `apk-screenshot --help` for every option.

## ⚖️ Responsible use

Only use this tool on sites, media, devices and files you own or have explicit permission to work with. No DRM, paywall or access-control bypass. See [SECURITY.md](SECURITY.md).

## 🛠️ Development

```bash
pip install -e .
python -m unittest discover -s tests -v
```

## 📄 License

MIT © Akewushola Abdulbakri Temitope ([Neaterry6](https://github.com/Neaterry6)) — see [LICENSE](LICENSE).
