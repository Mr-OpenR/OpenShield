<div dir="rtl">

# OpenShield لنظام Linux

**[English](../en/linux.md) · [العربية](linux.md) · [中文](../zh/linux.md)**

يحظر الإعلانات وأدوات التتبع والمواقع الضارة في **كل المتصفحات والبرامج** على جهاز لينكس.
يعمل على Ubuntu و Debian و Linux Mint و Pop!_OS و Fedora و openSUSE و Arch و Manjaro و elementary OS
و Zorin وغيرها (معالجات x86 بنظام 64 بت). مجاني برخصة MIT.

**طريقة العمل:** يضيف OpenShield نحو 88,000 نطاق للإعلانات والبرمجيات الضارة إلى `/etc/hosts` ويوجّهها إلى `0.0.0.0`.
لا يعمل شيء في الخلفية. تبقى إدخالاتك الخاصة في `/etc/hosts` كما هي، وإيقاف OpenShield يزيل بالضبط ما أضافه.

---

## 1. التنزيل والتثبيت

افتح الطرفية (Terminal) ونفّذ:

<div dir="ltr">

```bash
cd ~/Downloads
wget https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Linux-x86_64.tar.gz
tar -xzf OpenShield-Linux-x86_64.tar.gz
cd OpenShield-Linux-x86_64
sudo ./install.sh
```

</div>

(لا يوجد `wget`؟ استخدم `curl -LO` مع نفس الرابط، أو نزّل الملف من
[صفحة الإصدارات](https://github.com/Mr-OpenR/OpenShield/releases/latest) بالمتصفح).

يقوم المثبّت بوضع:
- البرنامج في `/usr/local/bin/openshield`
- **OpenShield** في قائمة التطبيقات (مع أيقونة)

إذا لم يستطع البرنامج المرفق العمل على نظام قديم جدًا، يستخدم المثبّت تلقائيًا نسخة بايثون
(تحتاج `python3` الموجود في كل التوزيعات تقريبًا).

## 2. التشغيل — من النافذة

1. افتح **OpenShield** من قائمة التطبيقات (أو نفّذ `openshield` في الطرفية).
2. تظهر نافذة كلمة المرور (*«المصادقة مطلوبة لتشغيل … كمستخدم خارق»*). اكتب **كلمة مرورك**.
   هذا ضروري لأن `/etc/hosts` ملف تابع للنظام.
3. تُفتح نافذة OpenShield **في متصفح الإنترنت** (صفحة خاصة على جهازك، `http://127.0.0.1:…`).
4. انقر الزر الكبير **إيقاف** ← يتحول إلى الأخضر **تشغيل**.
5. **أعد تشغيل المتصفح.**

اختر لغتك من **EN / العربية / 中文** في الأعلى. تبقى الحماية تعمل بعد إغلاق النافذة وبعد إعادة التشغيل.

## 3. التشغيل — من الطرفية

<div dir="ltr">

```bash
sudo openshield enable        # تشغيل الحماية (ينزّل القائمة الكاملة أول مرة)
sudo openshield disable       # إيقاف الحماية
sudo openshield update        # تنزيل أحدث قائمة
openshield status             # عرض الحالة (بدون sudo)
sudo openshield allow example.com       # عدم حظر هذا النطاق أبدًا (ونطاقاته الفرعية)
sudo openshield block ads.example.com   # حظر هذا النطاق دائمًا
sudo openshield unallow example.com
sudo openshield unblock ads.example.com
sudo openshield autoupdate on # تحديث القائمة تلقائيًا كل يوم
```

</div>

**التحديث اليومي التلقائي** يستخدم مؤقّت systemd (`openshield-update.timer`) أو في الأنظمة التي بلا systemd
الملف `/etc/cron.daily/openshield`. تحقق منه بالأمر `systemctl list-timers openshield-update.timer`.

## 4. بدون تثبيت (نسخة محمولة)

يمكنك تشغيله مباشرة من المجلد بعد فك الضغط:

<div dir="ltr">

```bash
./openshield                      # النافذة
sudo ./openshield enable          # الطرفية
# أو نسخة بايثون على أي معمارية (ARM و Raspberry Pi وغيرها):
sudo python3 openshield.py enable
```

</div>

## 5. المشكلات

**لا تظهر نافذة كلمة المرور**
سطح المكتب لديك لا يحتوي على وكيل *polkit* (شائع في مديري النوافذ البسيطة). شغّله من الطرفية بدلًا من ذلك:
سيطلب `openshield` كلمة المرور عبر `sudo`، أو نفّذ `sudo openshield enable`.

**المتصفح لا يُفتح**
تعرض الطرفية عنوانًا مثل `http://127.0.0.1:41234/?t=…` — انسخه إلى المتصفح.

**ما زالت الإعلانات تظهر**
- أعد تشغيل المتصفح بالكامل.
- Firefox: *الإعدادات ← الخصوصية والأمان ← DNS عبر HTTPS* ← **إيقاف**.
  Chrome/Chromium: *الإعدادات ← الخصوصية والأمان ← استخدام DNS آمن* ← **إيقاف**.
- البرامج داخل **Flatpak/Snap** تستخدم ملف `/etc/hosts` الخاص بالنظام — لا حاجة لأي إجراء.
- إذا كنت تستخدم برنامج DNS خاصًا (Pi-hole أو dnsmasq أو unbound) لا يقرأ `/etc/hosts`،
  فلن يؤثر عليه OpenShield.
- إعلانات فيديو يوتيوب والمنشورات المموّلة في مواقع التواصل لا يمكن لأي مانع يعتمد على hosts/DNS حظرها.

**توقف موقع عن العمل**
`sudo openshield allow example.com` (أو استخدم *السماح دائمًا* في النافذة).

**التحقق مما تم تغييره**
الأمر `grep -c "^0.0.0.0" /etc/hosts` يعرض عدد الأسطر التي أضافها OpenShield. ملفك الأصلي محفوظ في
`/var/lib/openshield/hosts.original.backup`.

**Raspberry Pi وأجهزة ARM**
البرنامج الجاهز مخصص لمعالجات Intel/AMD بنظام 64 بت. على ARM استخدم نسخة بايثون: `sudo python3 openshield.py enable`.

## 6. الإزالة الكاملة

<div dir="ltr">

```bash
cd ~/Downloads/OpenShield-Linux-x86_64
sudo ./uninstall.sh
```

</div>

يزيل هذا كتلة OpenShield من `/etc/hosts` والتحديث اليومي وعنصر القائمة وكل ملفات البرنامج.

</div>
