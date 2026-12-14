<p align="center"><img src="desktop/icon256.png" width="96" alt="Stillgate"></p>

<h1 align="center">Stillgate</h1>

<p align="center">
<b>适用于 Android、Android TV、鸿蒙 HarmonyOS、iPhone/iPad、Mac、Windows 和 Linux 的免费开源广告拦截器。</b><br>
无需 Root · 无需账号 · 无跟踪 · MIT 许可证
</p>

<p align="center">
<a href="README.md">English</a> · <a href="README.ar.md">العربية</a> · <b>中文</b>
</p>

---

Stillgate 在**整个系统范围内**拦截广告、跟踪器和已知恶意网站：所有应用、游戏和浏览器都有效，而不只是某一个浏览器。
它使用仅由 MIT 许可证来源编译的拦截列表（[lists/stillgate-hosts.txt](lists/stillgate-hosts.txt)，约 25,000 个域名）加上内置列表，
并支持添加你自己的放行 / 拦截规则。应用界面支持 **英文、阿拉伯文和中文**。

## 下载

| 设备 | 文件 | 使用指南 |
|---|---|---|
| 📱 安卓手机 / 平板（5.0+） | [**Stillgate-Android.apk**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Android.apk) | [中文](docs/zh/android.md) · [English](docs/en/android.md) · [العربية](docs/ar/android.md) |
| 📺 安卓电视 / Google TV / Fire TV | 同一个 [**Stillgate-Android.apk**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Android.apk) | [中文](docs/zh/android-tv.md) · [English](docs/en/android-tv.md) · [العربية](docs/ar/android-tv.md) |
| 🟥 华为 / 鸿蒙 2–4 · 纯血鸿蒙 NEXT | 同一个 [**Stillgate-Android.apk**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Android.apk)（NEXT：免安装方案） | [中文](docs/zh/harmonyos.md) · [English](docs/en/harmonyos.md) · [العربية](docs/ar/harmonyos.md) |
| 🍎 iPhone / iPad（iOS 14+） | [**Stillgate-iOS-Mac.mobileconfig**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-iOS-Mac.mobileconfig)（用 Safari 打开） | [中文](docs/zh/ios.md) · [English](docs/en/ios.md) · [العربية](docs/ar/ios.md) |
| 🪟 Windows 10 / 11（64 位） | [**Stillgate-Windows-Setup.exe**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Windows-Setup.exe) | [中文](docs/zh/windows.md) · [English](docs/en/windows.md) · [العربية](docs/ar/windows.md) |
| 💻 Mac（macOS 11+） | [**Apple 芯片**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-macOS-AppleSilicon.zip) · [**Intel**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-macOS-Intel.zip) | [中文](docs/zh/macos.md) · [English](docs/en/macos.md) · [العربية](docs/ar/macos.md) |
| 🐧 Linux（64 位 x86） | [**Stillgate-Linux-x86_64.tar.gz**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Linux-x86_64.tar.gz) | [中文](docs/zh/linux.md) · [English](docs/en/linux.md) · [العربية](docs/ar/linux.md) |

所有文件都在 [Releases 发布页面](https://github.com/Mr-OpenR/OpenShield/releases/latest)，
由 GitHub Actions 根据本仓库源代码自动构建，并附带 SHA-256 校验值。

## 工作原理

**Android 和 Android TV：** 在设备本地运行一个只处理 DNS 查询的 VPN。广告域名的查询会得到 `0.0.0.0`，
其余查询发送到你选择的 DNS 服务器（Cloudflare、Quad9、Google、AdGuard 或阿里 DNS）。
普通网络流量不经过这个 VPN，因此不影响网速和电量。

**iPhone 和 iPad：** 苹果不允许在 App Store 之外安装免费的广告拦截应用，因此 Stillgate 提供一个可直接安装的苹果 DNS 描述文件：
通过加密的 DNS-over-HTTPS 使用 AdGuard DNS，在所有应用中拦截广告和跟踪域名。

**Windows、Mac 和 Linux：** Stillgate 在系统 `hosts` 文件中写入一段带有明确标记的广告域名列表。没有任何程序在后台运行。
你自己的 hosts 条目会被保留，关闭时只删除它添加的内容。控制窗口以本地私有网页的形式在浏览器中打开，并附带完整的命令行工具。

**局限（所有 DNS/hosts 拦截器都一样）：** YouTube 视频广告和社交网络中的推广帖子与正常内容来自同一服务器，
无法用这种方式拦截。横幅、弹窗、应用内和游戏内广告以及跟踪器都可以被拦截。

## 隐私

Stillgate 没有任何服务器。应用只会连接你选择的 DNS 服务器（Android）以及
`raw.githubusercontent.com`（下载拦截列表）。没有统计分析，没有广告，不需要账号。

## 从源代码构建

- **Android：** 用 Android Studio 打开 `android/` → *Build APK*，或运行 `cd android && ./gradlew assembleRelease`。
- **Windows / Linux：** `python3 desktop/stillgate.py` 可直接运行（Python 3.8+）。
- **发布新版本：** 修改 `VERSION` 文件，然后推送提交信息中包含 `[release]` 的提交（或推送类似 `v1.0.1` 的标签），GitHub 会自动构建并发布。

## 测试与致谢

每个版本都会用 **AdBlockTest** 测试，它由 TurtleCute 制作（[Turtlecute33/adblocktest](https://github.com/Turtlecute33/adblocktest)），是 d3ward toolz 的分支。感谢 TurtleCute、d3ward、Blokada 和 OISD 列表。结果和截图见 [docs/AdBlockTest.md](docs/AdBlockTest.md)。

## 许可证

[MIT](LICENSE) © 2026 Stillgate 贡献者。拦截列表由 MIT 许可证来源编译，详见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。
