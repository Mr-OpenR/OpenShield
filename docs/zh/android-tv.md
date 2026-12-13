# OpenShield 安卓电视 / Google TV 版

**[English](../en/android-tv.md) · [العربية](../ar/android-tv.md) · [中文](android-tv.md)**

与手机相同的应用（`OpenShield-Android.apk`）可以在 **Android TV**、**Google TV**、
**Chromecast with Google TV**、**NVIDIA Shield**、**小米盒子 / 小米电视棒**、**Amazon Fire TV**
（Fire OS 基于 Android）以及各类电视盒子上运行。它带有电视主屏幕横幅，并且完全支持遥控器操作。

---

## 1. 允许安装商店以外的应用

1. **设置 → 系统 → 关于** → 连续点击 **Android TV OS 版本号** 7 次，直到提示 *“您现在处于开发者模式”*。
2. 返回 **设置 → 应用 → 安全与限制 → 未知来源**（或 *安装未知应用*），
   允许你用来安装的应用（例如 **Downloader** 或文件管理器）。

**Fire TV：** *设置 → My Fire TV → 开发者选项 → 安装未知应用* → 为 **Downloader** 打开。
（如果没有开发者选项：*My Fire TV → 关于* → 在设备名称上按 7 次确认键。）

**国产电视 / 盒子（小米、海信、TCL、当贝等）：** 通常在 *设置 → 安全 / 通用设置 → 未知来源* 中允许安装；
也可以使用 **当贝助手** 等工具安装 APK。

## 2. 下载并安装 — 任选一种方法

### 方法 A：“Downloader” 应用（最简单，无需电脑）

1. 在电视上从 Google Play 商店 / Amazon 应用商店安装 **Downloader**（AFTVnews 出品）。
2. 打开后在 URL 输入框中输入：

   `https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Android.apk`

3. 选择 **Go**。下载完成后选择 **安装**，然后 **打开**。

### 方法 B：U 盘

1. 在电脑上从 [Releases 发布页面](https://github.com/Mr-OpenR/OpenShield/releases/latest)
   下载 `OpenShield-Android.apk`，复制到 U 盘。
2. 把 U 盘插到电视上，打开文件管理器（如 **File Commander**、**X-plore**、**FX File Explorer** 或电视自带的文件管理），
   打开 APK → **安装**。

### 方法 C：“Send files to TV” 应用

在手机和电视上都安装 **Send files to TV**，从手机发送 APK 到电视，然后在电视上打开安装。

## 3. 用遥控器开启

1. 从电视主屏幕打开 **OpenShield**（如果没看到横幅，请在 **应用** 列表中查找）。
2. 大圆形按钮已经被选中（有白色光圈）。按遥控器上的 **确认 / OK** 键。
3. 弹出 *“OpenShield 想要设置 VPN 连接”* → 选择 **确定**。
4. 按钮变成绿色 **开**。完成 — 电视上所有应用和浏览器中的广告都会被拦截。

使用 **方向键** 在按钮之间移动，被选中的项目会显示白色或绿色边框。
选中 **最近拦截** 列表后，可以在应用异常时放行某个域名。

## 4. 重启后保持运行

如果之前是开启状态，电视重启后 OpenShield 会自动重新开启。为了更稳定：

- **设置 → 网络和互联网 → VPN**（部分电视：*设置 → 设备偏好设置 → 网络 → VPN*）→
  OpenShield 旁边的 ⚙ → **始终开启的 VPN**。不是所有电视都有这个菜单，没有也没关系。
- **Fire TV / 部分盒子：** 请把 OpenShield 保留在最近使用的应用中；有些盒子会强制关闭后台应用。

## 5. 常见问题

**没有出现“VPN 连接请求”或没有任何反应**
少数电视厂商在系统中删除了 VPN 授权窗口（部分索尼、海信型号出现过）。
在这类电视上，任何基于 VPN 的广告拦截器都无法工作。替代方案：在 Windows/Linux 电脑上使用 OpenShield，
或把 **路由器的 DNS** 设置为可拦截广告的 DNS，例如 AdGuard DNS（`94.140.14.14`）。

**YouTube 仍然有广告**
YouTube 视频广告与视频来自同一服务器，因此 DNS 拦截无法去除（所有 DNS 广告拦截器都一样）。
其他大多数电视应用中的广告和横幅可以被拦截。

**某个应用打不开**
打开 OpenShield → 选择 **最近拦截** → 选择要放行的域名。

**用遥控器输入域名很慢**
使用屏幕键盘，或在手机上用 *Google TV* 应用作为键盘。

## 6. 卸载

**设置 → 应用 → OpenShield → 卸载。**
