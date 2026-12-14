## Stillgate 2.0.0 (renamed from OpenShield)

**Tests:** every release is checked with AdBlockTest by TurtleCute (thank you; see [docs/AdBlockTest.md](docs/AdBlockTest.md)). · **الاختبارات:** تُختبر كل نسخة بـ AdBlockTest من TurtleCute (شكرًا). · **测试：** 每个版本都用 AdBlockTest（TurtleCute 制作，感谢）测试。

**English:** The app is now called **Stillgate**, with a new logo. The blocklist is now compiled only from MIT-licensed sources, so the project no longer redistributes lists under non-commercial or share-alike terms. About 25,000 domains; earlier versions had about 88,000. Your rules and settings move over automatically on first start. The old OpenShield app stays on your computer until you uninstall it. See `THIRD_PARTY_NOTICES.md`.

**العربية:** تغيّر اسم التطبيق إلى **Stillgate** مع شعار جديد. أصبحت قائمة الحظر مجمّعة من مصادر مرخصة برخصة MIT فقط، لذلك لم يعد المشروع يعيد توزيع قوائم بشروط غير تجارية أو المشاركة بالمثل. نحو 25,000 نطاق بدلًا من نحو 88,000. تنتقل قواعدك وإعداداتك تلقائيًا عند أول تشغيل. انظر `THIRD_PARTY_NOTICES.md`.

**中文：** 应用更名为 **Stillgate**，并换上新标志。拦截列表现在只由 MIT 许可证来源编译，项目不再转发非商业或相同方式共享条款的列表。约 25,000 个域名（旧版约 88,000 个）。首次启动时会自动迁移你的规则和设置。详见 `THIRD_PARTY_NOTICES.md`。

## Stillgate 1.2.0

**Windows and Mac:** Stillgate now opens in its own app window, not in a browser tab. · **ويندوز وMac:** تُفتح Stillgate الآن في نافذة تطبيق خاصة بها بدلًا من تبويب المتصفح. · **Windows 与 Mac：** Stillgate 现在以独立应用窗口打开，不再是浏览器标签页。

**Fixed — daily automatic update:** the task now runs at 13:17 and catches up as soon as the computer is on again if it was off (Windows, Mac, Linux). The switch shows what the system really has. Failed updates are shown in the window and written to `stillgate.log`. · **تم الإصلاح — التحديث اليومي التلقائي:** تعمل المهمة الساعة 13:17 وتلحق بالتحديث فور تشغيل الجهاز إذا كان مغلقًا، ويعرض المفتاح الحالة الفعلية للنظام، وتُعرض أخطاء التحديث في النافذة وتُكتب في `stillgate.log`. · **修复——每天自动更新：** 任务每天 13:17 运行；如果当时电脑关机，开机后会补做更新。开关显示系统中的真实状态，更新失败会在窗口中显示并写入 `stillgate.log`。

## Stillgate 1.1.1

**Windows:** new installer that runs on the official signed Python and never blocks Microsoft domains — fixes Microsoft Defender warnings. · **ويندوز:** مثبّت جديد يعمل على بايثون الرسمي الموقّع ولا يحظر نطاقات مايكروسوفت — يحل تحذيرات Microsoft Defender. · **Windows：** 新安装程序基于官方签名 Python，且不拦截微软域名 —— 解决 Microsoft Defender 误报。

### Earlier in 1.1.0

**New:** Mac app (Apple Silicon + Intel) and iPhone/iPad ad-blocking profile · جديد: تطبيق Mac وملف تعريف لـ iPhone/iPad · 新增：Mac 应用和 iPhone/iPad 描述文件

Free, open-source ad blocker — MIT License · مانع إعلانات مجاني ومفتوح المصدر · 免费开源广告拦截器

| Device · الجهاز · 设备 | Download · التنزيل · 下载 | Guide · الدليل · 指南 |
|---|---|---|
| 📱 Android 5.0+ | `Stillgate-Android.apk` | [EN](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/en/android.md) · [AR](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/ar/android.md) · [中文](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/zh/android.md) |
| 📺 Android TV / Google TV / Fire TV | `Stillgate-Android.apk` | [EN](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/en/android-tv.md) · [AR](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/ar/android-tv.md) · [中文](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/zh/android-tv.md) |
| 🟥 Huawei HarmonyOS 2–4 / NEXT | `Stillgate-Android.apk` (NEXT: no-install method) | [EN](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/en/harmonyos.md) · [AR](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/ar/harmonyos.md) · [中文](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/zh/harmonyos.md) |
| 🍎 iPhone / iPad (iOS 14+) | `Stillgate-iOS-Mac.mobileconfig` (Safari) | [EN](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/en/ios.md) · [AR](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/ar/ios.md) · [中文](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/zh/ios.md) |
| 🪟 Windows 10/11 | `Stillgate-Windows-Setup.exe` | [EN](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/en/windows.md) · [AR](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/ar/windows.md) · [中文](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/zh/windows.md) |
| 💻 Mac (macOS 11+) | `Stillgate-macOS-AppleSilicon.zip` · `Stillgate-macOS-Intel.zip` | [EN](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/en/macos.md) · [AR](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/ar/macos.md) · [中文](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/zh/macos.md) |
| 🐧 Linux x86_64 | `Stillgate-Linux-x86_64.tar.gz` | [EN](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/en/linux.md) · [AR](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/ar/linux.md) · [中文](https://github.com/Mr-OpenR/OpenShield/blob/main/docs/zh/linux.md) |

**English:** Blocks ads, trackers and malware domains in every app and browser. Android/TV uses a local DNS-only VPN
(no root); Windows/Linux use the system hosts file. ~88,000 domains (Steven Black list) + your own rules.
App languages: English, Arabic, Chinese.

**العربية:** يحظر الإعلانات وأدوات التتبع والنطاقات الضارة في كل التطبيقات والمتصفحات. يستخدم أندرويد/التلفاز شبكة VPN
محلية لطلبات DNS فقط (بدون روت)، ويستخدم Windows/Linux ملف hosts الخاص بالنظام. نحو 88,000 نطاق + قواعدك الخاصة.
لغات التطبيق: الإنجليزية والعربية والصينية.

**中文：** 在所有应用和浏览器中拦截广告、跟踪器和恶意域名。Android/电视使用仅处理 DNS 的本地 VPN（无需 Root），
Windows/Linux 使用系统 hosts 文件。约 88,000 个域名（Steven Black 列表）+ 自定义规则。界面语言：英文、阿拉伯文、中文。

Verify downloads with `SHA256SUMS.txt`.
