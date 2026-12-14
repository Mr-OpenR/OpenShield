<div dir="rtl">

# Stillgate لنظام Linux

**[English](../en/linux.md) · [العربية](linux.md) · [中文](../zh/linux.md)**

يحظر الإعلانات وأدوات التتبع والمواقع الضارة في **كل المتصفحات والبرامج** على جهاز لينكس.
يعمل على Ubuntu و Debian و Linux Mint و Pop!_OS و Fedora و openSUSE و Arch و Manjaro و elementary OS
و Zorin وغيرها (معالجات x86 بنظام 64 بت). مجاني برخصة MIT.

**طريقة العمل:** يضيف Stillgate نحو 25,000 نطاق للإعلانات والبرمجيات الضارة إلى `/etc/hosts` ويوجّهها إلى `0.0.0.0`.
لا يعمل شيء في الخلفية. تبقى إدخالاتك الخاصة في `/etc/hosts` كما هي، وإيقاف Stillgate يزيل بالضبط ما أضافه.

---

## 1. التنزيل والتثبيت

افتح الطرفية (Terminal) ونفّذ:

<div dir="ltr">

```bash
cd ~/Downloads
wget https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Linux-x86_64.tar.gz
tar -xzf Stillgate-Linux-x86_64.tar.gz
cd Stillgate-Linux-x86_64
sudo ./install.sh
```

</div>

(لا يوجد `wget`؟ استخدم `curl -LO` مع نفس الرابط، أو نزّل الملف من
[صفحة الإصدارات](https://github.com/Mr-OpenR/OpenShield/releases/latest) بالمتصفح).

يقوم المثبّت بوضع:
- البرنامج في `/usr/local/bin/stillgate`
- **Stillgate** في قائمة التطبيقات (مع أيقونة)

إذا لم يستطع البرنامج المرفق العمل على نظام قديم جدًا، يستخدم المثبّت تلقائيًا نسخة بايثون
(تحتاج `python3` الموجود في كل التوزيعات تقريبًا).

## 2. التشغيل — من النافذة

1. افتح **Stillgate** من قائمة التطبيقات (أو نفّذ `stillgate` في الطرفية).
2. تظهر نافذة كلمة المرور (*«المصادقة مطلوبة لتشغيل … كمستخدم خارق»*). اكتب **كلمة مرورك**.
   هذا ضروري لأن `/etc/hosts` ملف تابع للنظام.
3. تُفتح نافذة Stillgate **في متصفح الإنترنت** (صفحة خاصة على جهازك، `http://127.0.0.1:…`).
4. انقر الزر الكبير **إيقاف** ← يتحول إلى الأخضر **تشغيل**.
5. **أعد تشغيل المتصفح.**

اختر لغتك من **EN / العربية / 中文** في الأعلى. تبقى الحماية تعمل بعد إغلاق النافذة وبعد إعادة التشغيل.

## 3. التشغيل — من الطرفية

<div dir="ltr">

```bash
sudo stillgate enable        # تشغيل الحماية (ينزّل القائمة الكاملة أول مرة)
sudo stillgate disable       # إيقاف الحماية
sudo stillgate update        # تنزيل أحدث قائمة
stillgate status             # عرض الحالة (بدون sudo)
sudo stillgate allow example.com       # عدم حظر هذا النطاق أبدًا (ونطاقاته الفرعية)
sudo stillgate block ads.example.com   # حظر هذا النطاق دائمًا
sudo stillgate unallow example.com
sudo stillgate unblock ads.example.com
sudo stillgate autoupdate on # تحديث القائمة تلقائيًا كل يوم
```

</div>

**التحديث اليومي التلقائي** يستخدم مؤقّت systemd (`stillgate-update.timer`) أو في الأنظمة التي بلا systemd
الملف `/etc/cron.daily/stillgate`. تحقق منه بالأمر `systemctl list-timers stillgate-update.timer`.

## 4. بدون تثبيت (نسخة محمولة)

يمكنك تشغيله مباشرة من المجلد بعد فك الضغط:

<div dir="ltr">

```bash
./stillgate                      # النافذة
sudo ./stillgate enable          # الطرفية
# أو نسخة بايثون على أي معمارية (ARM و Raspberry Pi وغيرها):
sudo python3 stillgate.py enable
```

</div>

## 5. المشكلات

**لا تظهر نافذة كلمة المرور**
سطح المكتب لديك لا يحتوي على وكيل *polkit* (شائع في مديري النوافذ البسيطة). شغّله من الطرفية بدلًا من ذلك:
سيطلب `stillgate` كلمة المرور عبر `sudo`، أو نفّذ `sudo stillgate enable`.

**المتصفح لا يُفتح**
تعرض الطرفية عنوانًا مثل `http://127.0.0.1:41234/?t=…` — انسخه إلى المتصفح.

**ما زالت الإعلانات تظهر**
- أعد تشغيل المتصفح بالكامل.
- Firefox: *الإعدادات ← الخصوصية والأمان ← DNS عبر HTTPS* ← **إيقاف**.
  Chrome/Chromium: *الإعدادات ← الخصوصية والأمان ← استخدام DNS آمن* ← **إيقاف**.
- البرامج داخل **Flatpak/Snap** تستخدم ملف `/etc/hosts` الخاص بالنظام — لا حاجة لأي إجراء.
- إذا كنت تستخدم برنامج DNS خاصًا (Pi-hole أو dnsmasq أو unbound) لا يقرأ `/etc/hosts`،
  فلن يؤثر عليه Stillgate.
- إعلانات فيديو يوتيوب والمنشورات المموّلة في مواقع التواصل لا يمكن لأي مانع يعتمد على hosts/DNS حظرها.

**توقف موقع عن العمل**
`sudo stillgate allow example.com` (أو استخدم *السماح دائمًا* في النافذة).

**التحقق مما تم تغييره**
الأمر `grep -c "^0.0.0.0" /etc/hosts` يعرض عدد الأسطر التي أضافها Stillgate. ملفك الأصلي محفوظ في
`/var/lib/stillgate/hosts.original.backup`.

**Raspberry Pi وأجهزة ARM**
البرنامج الجاهز مخصص لمعالجات Intel/AMD بنظام 64 بت. على ARM استخدم نسخة بايثون: `sudo python3 stillgate.py enable`.

## 6. الإزالة الكاملة

<div dir="ltr">

```bash
cd ~/Downloads/Stillgate-Linux-x86_64
sudo ./uninstall.sh
```

</div>

يزيل هذا كتلة Stillgate من `/etc/hosts` والتحديث اليومي وعنصر القائمة وكل ملفات البرنامج.

</div>
