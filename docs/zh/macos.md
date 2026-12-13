# OpenShield Mac 版（macOS）

**[English](../en/macos.md) · [العربية](../ar/macos.md) · [中文](macos.md)**

在 Mac 上的**所有浏览器和应用**中拦截广告、跟踪器和恶意网站 —— Safari、Chrome、Firefox、Spotify 等。
免费，MIT 许可证。两种方式，任选其一：

| | **方式 A：OpenShield 应用**（推荐） | **方式 B：DNS 描述文件**（最简单） |
|---|---|---|
| 拦截列表 | 约 88,000 个域名（Steven Black 列表）+ 内置列表 | AdGuard DNS 列表 |
| 自定义放行 / 拦截规则 | ✅ | ❌ |
| 不依赖外部 DNS 服务 | ✅ | ❌（使用 AdGuard DNS） |
| 系统要求 | macOS 11 Big Sur 或更新 | macOS 11 Big Sur 或更新 |

---

## 方式 A — OpenShield 应用

**工作原理：** 应用把广告和恶意软件域名写入 Mac 的 `/etc/hosts` 文件并指向 `0.0.0.0`。
没有程序在后台运行。你原有的 hosts 条目会被保留，关闭时只删除它自己添加的内容。

### 1. 下载对应的文件

查看你的 Mac：苹果菜单  → **关于本机** → *芯片*（Apple M1/M2/M3/M4…）或 *处理器*（Intel）。

- **Apple 芯片（M1、M2、M3、M4…）：**
  [OpenShield-macOS-AppleSilicon.zip](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-macOS-AppleSilicon.zip)
- **Intel：**
  [OpenShield-macOS-Intel.zip](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-macOS-Intel.zip)

### 2. 安装

1. 打开下载的 zip（Safari 通常会自动解压）→ 得到 **OpenShield.app**。
2. 把 **OpenShield.app** 拖到 **应用程序（Applications）** 文件夹。

### 3. 首次打开（应用不是来自 App Store）

macOS 会阻止没有付费苹果开发者签名的应用，所以首次打开需要多一步：

**macOS 15 Sequoia 及更新版本**
1. 双击 **OpenShield** → 提示 *“未打开”* → 点击 **完成**。
2. 打开 **系统设置 → 隐私与安全性**，向下滚动到 *“已阻止 OpenShield…”* → 点击 **仍要打开**
   → 输入密码 → 再次点击 **仍要打开**。

**macOS 11–14**
1. 在应用程序中 **右键点击**（或按住 Control 点击）**OpenShield** → **打开** → **打开**。

**如果 macOS 提示应用“已损坏，无法打开”**，打开 **终端** 运行一次以下命令，然后再试：

```bash
xattr -dr com.apple.quarantine /Applications/OpenShield.app
```

只需要第一次这样做。

### 4. 开启保护

1. 打开 **OpenShield**。macOS 提示：*“OpenShield 需要你的密码来修改 hosts 文件”* → 输入 Mac 登录密码 → **好**。
2. OpenShield 窗口会在 **浏览器中** 打开（你 Mac 上的本地私有页面，`http://127.0.0.1:…`）。
3. 点击大圆形按钮 **关** → 变成绿色 **开**。
4. **重启浏览器**（Cmd+Q 后重新打开）。

可以用顶部的 **EN / العربية / 中文** 切换语言。关闭窗口或重启 Mac 后，保护依然有效。以后要修改设置，再次打开 OpenShield 即可。

| 窗口部分 | 作用 |
|---|---|
| 大按钮 | 开启 / 关闭拦截 |
| 立即更新拦截列表 | 下载最新列表 |
| 每天自动更新 | 安装一个每日任务（`/Library/LaunchDaemons/com.openshield.update.plist`） |
| 始终放行 / 始终拦截 | 自定义规则 |
| 关闭此窗口 | 关闭控制页面。**保护保持开启。** |

### 5. 终端命令（可选）

```bash
OS=/Applications/OpenShield.app/Contents/MacOS/OpenShield
sudo $OS enable
sudo $OS disable
sudo $OS update
$OS status
sudo $OS allow example.com
sudo $OS block ads.example.com
sudo $OS autoupdate on
```

### 6. 常见问题

**仍然看到广告** —— 重启浏览器。Chrome：*设置 → 隐私和安全 → 使用安全 DNS → 关闭*。
Firefox：*设置 → 隐私与安全 → 基于 HTTPS 的 DNS → 关闭*。如果使用 **iCloud 专用代理**，请关闭它
（*系统设置 → [你的名字] → iCloud → 专用代理*）。YouTube 视频广告和社交媒体推广帖子无法被任何 hosts/DNS 拦截器拦截。

**某个网站无法使用** —— 把它加入 **始终放行**。

**浏览器没有打开** —— 再次打开 OpenShield。如果仍然没有出现，在终端运行
`/Applications/OpenShield.app/Contents/MacOS/OpenShield`，它会显示窗口地址，复制到浏览器即可。

**撤销所有修改** —— 打开 OpenShield 关闭保护，或运行 `sudo /Applications/OpenShield.app/Contents/MacOS/OpenShield disable`。
原始 hosts 文件备份在 `/Library/Application Support/OpenShield/hosts.original.backup`。

### 7. 完全卸载

1. 打开 OpenShield → 关闭保护 → 关闭 **每天自动更新**。
2. 把 **OpenShield.app** 拖到废纸篓。
3. 可选：删除文件夹 `/Library/Application Support/OpenShield`。

---

## 方式 B — DNS 描述文件（无需应用）

1. 下载 **[OpenShield-iOS-Mac.mobileconfig](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-iOS-Mac.mobileconfig)**。
2. 双击该文件。macOS 提示 *“描述文件安装 —— 请在系统设置中查看描述文件”*。
3. 打开 **系统设置 → 通用 → 设备管理**（macOS 13+）或 **系统偏好设置 → 描述文件**（macOS 11–12）。
4. 双击 **OpenShield Ad Blocker** → **安装…** → 输入密码。

现在广告将通过 AdGuard 的加密 DNS 被拦截。移除方法：在同一位置选中描述文件 → 点击 **−**（移除）。

> 两种方式不需要同时使用 —— 选一种就够了。
>
> 中国大陆用户：AdGuard DNS 可能较慢或无法访问，建议使用方式 A。
