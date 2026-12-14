<p align="center"><img src="desktop/icon256.png" width="96" alt="Stillgate"></p>

<h1 align="center">Stillgate</h1>

<p align="center">
<b>Free, open-source ad blocker for Android, Android TV, HarmonyOS, iPhone/iPad, Mac, Windows and Linux.</b><br>
No root · No account · No tracking · MIT License
</p>

<p align="center">
<b>English</b> · <a href="README.ar.md">العربية</a> · <a href="README.zh.md">中文</a>
</p>

---

Stillgate blocks ads, trackers and known malware sites **system-wide**: in every app, game and browser,
not only in one browser. It uses a blocklist compiled only from MIT-licensed sources
([lists/stillgate-hosts.txt](lists/stillgate-hosts.txt), ~25,000 domains) plus a built-in list, and lets you add your own allow / block rules.
The app is available in **English, Arabic and Chinese**.

## Download

| Device | File | Guide |
|---|---|---|
| 📱 Android phone / tablet (5.0+) | [**Stillgate-Android.apk**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Android.apk) | [English](docs/en/android.md) · [العربية](docs/ar/android.md) · [中文](docs/zh/android.md) |
| 📺 Android TV / Google TV / Fire TV | same [**Stillgate-Android.apk**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Android.apk) | [English](docs/en/android-tv.md) · [العربية](docs/ar/android-tv.md) · [中文](docs/zh/android-tv.md) |
| 🟥 Huawei / HarmonyOS 2–4 · HarmonyOS NEXT | same [**Stillgate-Android.apk**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Android.apk) (NEXT: no-install method) | [English](docs/en/harmonyos.md) · [العربية](docs/ar/harmonyos.md) · [中文](docs/zh/harmonyos.md) |
| 🍎 iPhone / iPad (iOS 14+) | [**Stillgate-iOS-Mac.mobileconfig**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-iOS-Mac.mobileconfig) (open in Safari) | [English](docs/en/ios.md) · [العربية](docs/ar/ios.md) · [中文](docs/zh/ios.md) |
| 🪟 Windows 10 / 11 (64-bit) | [**Stillgate-Windows-Setup.exe**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Windows-Setup.exe) | [English](docs/en/windows.md) · [العربية](docs/ar/windows.md) · [中文](docs/zh/windows.md) |
| 💻 Mac (macOS 11+) | [**Apple Silicon**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-macOS-AppleSilicon.zip) · [**Intel**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-macOS-Intel.zip) | [English](docs/en/macos.md) · [العربية](docs/ar/macos.md) · [中文](docs/zh/macos.md) |
| 🐧 Linux (64-bit x86) | [**Stillgate-Linux-x86_64.tar.gz**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Linux-x86_64.tar.gz) | [English](docs/en/linux.md) · [العربية](docs/ar/linux.md) · [中文](docs/zh/linux.md) |

All files are on the [Releases page](https://github.com/Mr-OpenR/OpenShield/releases/latest), built automatically
from this source code by GitHub Actions, with SHA-256 checksums.

## How it works

**Android & Android TV:** a local VPN that only carries DNS lookups, and only on your device. Lookups for ad domains get
`0.0.0.0`; everything else goes to the DNS server you pick (Cloudflare, Quad9, Google, AdGuard or AliDNS).
Normal internet traffic does not pass through the VPN, so speed and battery are not affected.

**iPhone & iPad:** Apple does not allow free ad-blocking apps outside the App Store, so Stillgate provides a
ready-to-install Apple DNS profile: encrypted DNS-over-HTTPS to AdGuard DNS, which blocks ad and tracker domains in every app.

**Windows, Mac & Linux:** Stillgate writes a clearly marked block of ad domains into the system `hosts` file. Nothing runs
in the background. Your own hosts entries are kept, and turning it off removes exactly what it added.
The control window opens in your browser as a private local page, and a full command-line interface is included.

**Limits (true for every DNS/hosts blocker):** YouTube video ads and sponsored posts on social networks come from the
same servers as the content and cannot be blocked this way. Banner, pop-up, in-app and in-game ads and trackers are blocked.

## Privacy

There are no Stillgate servers. The apps only contact your chosen DNS server (Android) and
`raw.githubusercontent.com` to download the blocklist. No analytics, no ads, no account.

## Repository layout

```
android/      Android + Android TV app (Java, no third-party libraries)
apple/        iPhone / iPad / Mac DNS profile
desktop/      Windows + macOS + Linux app (one Python file, packaged with PyInstaller)
docs/         Guides: en / ar / zh
.github/      Automatic builds and releases
```

## Build from source

- **Android:** open `android/` in Android Studio → *Build APK*, or `cd android && ./gradlew assembleRelease` (JDK 17 + Android SDK).
- **Windows / Linux:** `python3 desktop/stillgate.py` runs directly (Python 3.8+). To build the single-file program:
  `pip install pyinstaller certifi` then see `.github/workflows/build.yml`.
- **Release:** update `VERSION`, then push a commit whose message contains `[release]` (or push a tag like `v1.0.1`).
  GitHub builds all apps and publishes the release.

## Tests and thanks

Every release is checked with **AdBlockTest**, made by TurtleCute ([Turtlecute33/adblocktest](https://github.com/Turtlecute33/adblocktest)), a fork of d3ward's toolz. Thank you to TurtleCute, to d3ward, to Blokada and to the OISD List. Results and screenshots: [docs/AdBlockTest.md](docs/AdBlockTest.md).

## License

[MIT](LICENSE) © 2026 Stillgate contributors. The blocklist in `lists/` is compiled only from MIT-licensed sources; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
