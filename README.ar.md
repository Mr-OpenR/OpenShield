<div dir="rtl">

<p align="center"><img src="desktop/icon256.png" width="96" alt="OpenShield"></p>

<h1 align="center">OpenShield</h1>

<p align="center">
<b>مانع إعلانات مجاني ومفتوح المصدر لأندرويد و Android TV و HarmonyOS و iPhone/iPad و Mac و Windows و Linux.</b><br>
بدون روت · بدون حساب · بدون تتبع · رخصة MIT
</p>

<p align="center">
<a href="README.md">English</a> · <b>العربية</b> · <a href="README.zh.md">中文</a>
</p>

---

يحظر OpenShield الإعلانات وأدوات التتبع والمواقع الضارة المعروفة **على مستوى النظام بالكامل**: في كل تطبيق ولعبة
ومتصفح، وليس في متصفح واحد فقط. يستخدم قائمة [Steven Black hosts](https://github.com/StevenBlack/hosts) المعروفة
(نحو 88,000 نطاق) بالإضافة إلى قائمة مدمجة، ويتيح لك إضافة قواعد سماح / حظر خاصة بك.
التطبيق متوفر **بالإنجليزية والعربية والصينية**.

## التنزيل

| الجهاز | الملف | الدليل |
|---|---|---|
| 📱 هاتف / جهاز لوحي أندرويد (5.0+) | [**OpenShield-Android.apk**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Android.apk) | [العربية](docs/ar/android.md) · [English](docs/en/android.md) · [中文](docs/zh/android.md) |
| 📺 Android TV / Google TV / Fire TV | نفس الملف [**OpenShield-Android.apk**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Android.apk) | [العربية](docs/ar/android-tv.md) · [English](docs/en/android-tv.md) · [中文](docs/zh/android-tv.md) |
| 🟥 هواوي / HarmonyOS 2–4 · HarmonyOS NEXT | نفس الملف [**OpenShield-Android.apk**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Android.apk) (NEXT: طريقة بدون تثبيت) | [العربية](docs/ar/harmonyos.md) · [English](docs/en/harmonyos.md) · [中文](docs/zh/harmonyos.md) |
| 🍎 iPhone / iPad ‏(iOS 14+) | [**OpenShield-iOS-Mac.mobileconfig**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-iOS-Mac.mobileconfig) (افتحه في Safari) | [العربية](docs/ar/ios.md) · [English](docs/en/ios.md) · [中文](docs/zh/ios.md) |
| 🪟 Windows 10 / 11 (64 بت) | [**OpenShield-Windows-Setup.exe**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Windows-Setup.exe) | [العربية](docs/ar/windows.md) · [English](docs/en/windows.md) · [中文](docs/zh/windows.md) |
| 💻 Mac ‏(macOS 11+) | [**Apple Silicon**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-macOS-AppleSilicon.zip) · [**Intel**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-macOS-Intel.zip) | [العربية](docs/ar/macos.md) · [English](docs/en/macos.md) · [中文](docs/zh/macos.md) |
| 🐧 Linux (‏x86 بنظام 64 بت) | [**OpenShield-Linux-x86_64.tar.gz**](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Linux-x86_64.tar.gz) | [العربية](docs/ar/linux.md) · [English](docs/en/linux.md) · [中文](docs/zh/linux.md) |

كل الملفات موجودة في [صفحة الإصدارات](https://github.com/Mr-OpenR/OpenShield/releases/latest)، وتُبنى تلقائيًا من هذا
الكود المصدري بواسطة GitHub Actions مع بصمات SHA-256.

## طريقة العمل

**أندرويد و Android TV:** شبكة VPN محلية تنقل طلبات DNS فقط، وتعمل داخل جهازك فقط. طلبات نطاقات الإعلانات تحصل على
`0.0.0.0`، وكل ما عداها يذهب إلى خادم DNS الذي تختاره (Cloudflare أو Quad9 أو Google أو AdGuard أو AliDNS).
حركة الإنترنت العادية لا تمر عبر الـ VPN، لذلك لا تتأثر السرعة ولا البطارية.

**iPhone و iPad:** لا تسمح Apple بتطبيقات حظر إعلانات مجانية خارج App Store، لذلك يوفّر OpenShield ملف تعريف DNS
جاهزًا للتثبيت: DNS مشفّر (DNS-over-HTTPS) إلى AdGuard DNS يحظر نطاقات الإعلانات والتتبع في كل التطبيقات.

**Windows و Mac و Linux:** يكتب OpenShield كتلة واضحة العلامات من نطاقات الإعلانات في ملف `hosts` الخاص بالنظام. لا يعمل
شيء في الخلفية. تبقى إدخالاتك الخاصة كما هي، وإيقافه يزيل بالضبط ما أضافه.
تُفتح نافذة التحكم في متصفحك كصفحة محلية خاصة، ويتضمن البرنامج واجهة سطر أوامر كاملة.

**الحدود (تنطبق على كل موانع DNS/hosts):** إعلانات فيديو يوتيوب والمنشورات المموّلة في الشبكات الاجتماعية تأتي من
نفس خوادم المحتوى ولا يمكن حظرها بهذه الطريقة. أما إعلانات البانر والنوافذ المنبثقة والإعلانات داخل التطبيقات
والألعاب وأدوات التتبع فيتم حظرها.

## الخصوصية

لا توجد خوادم لـ OpenShield. تتصل التطبيقات فقط بخادم DNS الذي تختاره (أندرويد) و
`raw.githubusercontent.com` لتنزيل قائمة الحظر. لا تحليلات، لا إعلانات، لا حسابات.

## البناء من المصدر

- **أندرويد:** افتح المجلد `android/` في Android Studio ← *Build APK*، أو نفّذ `cd android && ./gradlew assembleRelease`.
- **Windows / Linux:** الأمر `python3 desktop/openshield.py` يعمل مباشرة (بايثون 3.8+).
- **إصدار جديد:** حدّث ملف `VERSION` ثم ادفع commit تحتوي رسالته على `[release]` (أو وسمًا مثل `v1.0.1`)، وسيبني GitHub كل التطبيقات وينشر الإصدار.

## الرخصة

[MIT](LICENSE) © 2026 مساهمو OpenShield. قائمة Steven Black hosts مرخصة أيضًا برخصة MIT.

</div>
