<div dir="rtl">

# Stillgate لأجهزة Mac ‏(macOS)

**[English](../en/macos.md) · [العربية](macos.md) · [中文](../zh/macos.md)**

يحظر الإعلانات وأدوات التتبع والمواقع الضارة في **كل المتصفحات والتطبيقات** على جهاز Mac — Safari و Chrome و Firefox
و Spotify وكل شيء. مجاني برخصة MIT. طريقتان — اختر واحدة:

| | **الطريقة أ: تطبيق Stillgate** (مُستحسنة) | **الطريقة ب: ملف تعريف DNS** (الأسهل) |
|---|---|---|
| القوائم | نحو 25,000 نطاق (قائمة Stillgate) + القائمة المدمجة | قوائم AdGuard DNS |
| قواعد السماح / الحظر الخاصة بك | ✅ | ❌ |
| بدون خدمة DNS خارجية | ✅ | ❌ (يستخدم AdGuard DNS) |
| المتطلبات | macOS 11 Big Sur أو أحدث | macOS 11 Big Sur أو أحدث |

---

## الطريقة أ — تطبيق Stillgate

**طريقة العمل:** يضيف التطبيق نطاقات الإعلانات والبرمجيات الضارة إلى ملف `/etc/hosts` في جهاز Mac ويوجّهها إلى `0.0.0.0`.
لا يعمل شيء في الخلفية. تبقى إدخالاتك الخاصة كما هي، وإيقافه يزيل بالضبط ما أضافه.

### 1. نزّل الملف المناسب

تحقق من جهازك: قائمة Apple  ← **حول هذا الـ Mac** ← *الشريحة* (Apple M1/M2/M3/M4…) أو *المعالج* (Intel).

- **Apple Silicon ‏(M1 و M2 و M3 و M4…):**
  [Stillgate-macOS-AppleSilicon.zip](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-macOS-AppleSilicon.zip)
- **Intel:**
  [Stillgate-macOS-Intel.zip](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-macOS-Intel.zip)

### 2. التثبيت

1. افتح ملف zip الذي نزّلته (عادةً يفك Safari الضغط تلقائيًا) ← ستحصل على **Stillgate.app**.
2. اسحب **Stillgate.app** إلى مجلد **التطبيقات (Applications)**.

### 3. التشغيل الأول (التطبيق ليس من App Store)

يمنع macOS التطبيقات غير الموقّعة من مطوّر Apple مدفوع، لذلك يحتاج التشغيل الأول خطوة إضافية واحدة:

**macOS 15 Sequoia وما بعده**
1. انقر نقرًا مزدوجًا على **Stillgate** ← تظهر رسالة *«لم يتم الفتح»* ← انقر **تم**.
2. افتح **إعدادات النظام ← الخصوصية والأمان**، انزل إلى *«تم حظر Stillgate…»* ← انقر **فتح على أي حال**
   ← أدخل كلمة المرور ← **فتح على أي حال** مرة أخرى.

**macOS 11–14**
1. في التطبيقات، **انقر بزر الفأرة الأيمن** (أو Control مع النقر) على **Stillgate** ← **فتح** ← **فتح**.

**إذا قال macOS إن التطبيق «تالف ولا يمكن فتحه»**، افتح **الطرفية (Terminal)** ونفّذ هذا مرة واحدة ثم حاول مجددًا:

<div dir="ltr">

```bash
xattr -dr com.apple.quarantine /Applications/Stillgate.app
```

</div>

تحتاج لهذا في المرة الأولى فقط.

### 4. التشغيل

1. افتح **Stillgate**. يسأل macOS: *«يحتاج Stillgate إلى كلمة المرور لتعديل ملف hosts»* ← أدخل كلمة مرور الـ Mac ← **موافق**.
2. تُفتح Stillgate **في نافذة تطبيق خاصة بها** وليس في تبويب متصفح، وتتصل بجهاز Mac فقط (`127.0.0.1`).
3. انقر الزر الكبير **إيقاف** ← يتحول إلى الأخضر **تشغيل**.
4. **أعد تشغيل المتصفح** (Cmd+Q ثم افتحه من جديد).

اختر لغتك من **EN / العربية / 中文** في الأعلى. تبقى الحماية تعمل بعد إغلاق النافذة وبعد إعادة تشغيل الجهاز.
لتغيير الإعدادات لاحقًا، افتح Stillgate مرة أخرى.

| جزء النافذة | وظيفته |
|---|---|
| الزر الكبير | تشغيل / إيقاف الحظر |
| تحديث قائمة الحظر الآن | ينزّل أحدث قائمة |
| التحديث تلقائيًا كل يوم | يثبّت مهمة يومية صغيرة (`/Library/LaunchDaemons/com.stillgate.update.plist`) |
| السماح دائمًا / الحظر دائمًا | قواعدك الخاصة |
| إغلاق هذه النافذة | يغلق صفحة التحكم. **تبقى الحماية تعمل.** |

### 5. أوامر الطرفية (اختياري)

<div dir="ltr">

```bash
OS=/Applications/Stillgate.app/Contents/MacOS/Stillgate
sudo $OS enable
sudo $OS disable
sudo $OS update
$OS status
sudo $OS allow example.com
sudo $OS block ads.example.com
sudo $OS autoupdate on
```

</div>

### 6. المشكلات

**ما زالت الإعلانات تظهر** — أعد تشغيل المتصفح. في Chrome: *الإعدادات ← الخصوصية والأمان ← استخدام DNS آمن ← إيقاف*.
في Firefox: *الإعدادات ← الخصوصية والأمان ← DNS عبر HTTPS ← إيقاف*. أوقف **ترحيل iCloud الخاص** إن كنت تستخدمه
(*إعدادات النظام ← [اسمك] ← iCloud ← الترحيل الخاص*). إعلانات فيديو يوتيوب والمنشورات المموّلة لا يمكن لأي مانع hosts/DNS حظرها.

**توقف موقع عن العمل** — أضفه إلى **السماح دائمًا**.

**المتصفح لم يُفتح** — افتح Stillgate مرة أخرى. إذا لم تظهر النافذة، نفّذ في الطرفية
`/Applications/Stillgate.app/Contents/MacOS/Stillgate` وسيطبع عنوان النافذة لتنسخه إلى المتصفح.

**التراجع عن كل شيء** — افتح Stillgate وأوقف الحماية، أو نفّذ `sudo /Applications/Stillgate.app/Contents/MacOS/Stillgate disable`.
ملف hosts الأصلي محفوظ في `/Library/Application Support/Stillgate/hosts.original.backup`.

### 7. الإزالة الكاملة

1. افتح Stillgate ← أوقف الحماية ← أوقف **التحديث تلقائيًا**.
2. اسحب **Stillgate.app** إلى سلة المهملات.
3. اختياري: احذف المجلد `/Library/Application Support/Stillgate`.

---

## الطريقة ب — ملف تعريف DNS (بدون تطبيق)

1. نزّل **[Stillgate-iOS-Mac.mobileconfig](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-iOS-Mac.mobileconfig)**.
2. انقر نقرًا مزدوجًا على الملف. يقول macOS: *«تثبيت ملف التعريف — راجع ملف التعريف في إعدادات النظام»*.
3. افتح **إعدادات النظام ← عام ← إدارة الجهاز** (macOS 13+) أو **تفضيلات النظام ← ملفات التعريف** (macOS 11–12).
4. انقر نقرًا مزدوجًا على **Stillgate Ad Blocker** ← **تثبيت…** ← أدخل كلمة المرور.

أصبحت الإعلانات محظورة عبر DNS المشفّر من AdGuard. للإزالة: نفس المكان ← اختر ملف التعريف ← **−** (إزالة).

> لا تحتاج إلى الطريقتين معًا — واحدة تكفي.

</div>
