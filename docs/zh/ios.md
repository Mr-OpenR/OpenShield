# OpenShield iPhone 和 iPad 版

**[English](../en/ios.md) · [العربية](../ar/ios.md) · [中文](ios.md)**

在 iPhone 或 iPad 的**所有应用和浏览器**中拦截广告和跟踪器 —— Safari、Chrome、游戏以及所有应用。
免费，无需 App Store，无需账号，没有后台程序，不耗电。支持 **iOS / iPadOS 14 及以上**。

**工作原理：** 安装一个苹果的 *DNS 设置描述文件*。它让你的 iPhone 通过加密连接（DNS-over-HTTPS）使用 **AdGuard DNS**
查询网站地址。AdGuard DNS 对广告和跟踪域名返回“空”，广告就无法加载。这是 iOS 内置的功能，无需从 App Store 安装任何东西。

> **为什么没有 iPhone 版 OpenShield 应用？** 苹果只允许通过 App Store 或付费的苹果开发者账号安装 VPN 类广告拦截应用。
> 从 GitHub 下载的免费应用无法安装到 iPhone 上。描述文件是免费、开箱即用的方式。

---

## 1. 下载描述文件（请使用 Safari）

在 iPhone 上用 **Safari** 打开以下链接（Chrome 等其他浏览器无法安装描述文件）：

**https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-iOS-Mac.mobileconfig**

Safari 提示 *“此网站正尝试下载一个配置描述文件。你要允许吗？”* → 点击 **允许**。
看到 *“已下载描述文件”* → 点击 **关闭**。

## 2. 安装

1. 打开 **设置**，顶部会出现 **已下载描述文件**，点击它。
   （如果没有：**设置 → 通用 → VPN 与设备管理 → OpenShield Ad Blocker**。）
2. 点击右上角 **安装**，输入 iPhone **锁屏密码**。
3. 提示描述文件 *“未验证”* —— 这只表示它没有公司签名。再次点击 **安装**。
4. 点击 **完成**。

## 3. 确认已开启

**设置 → 通用 → VPN 与设备管理 → DNS** 中应显示已选中（✓）**OpenShield DNS (AdGuard ad blocking)**。
如果有多个 DNS 项，点击 OpenShield 选中它。

完成。关闭并重新打开你的应用和 Safari。现在无论使用 Wi-Fi 还是蜂窝数据，应用、游戏和网站中的广告都会被拦截。

## 4. 常见问题

**某个网站或应用无法使用**
描述文件无法单独放行某个域名。可以临时关闭：**设置 → 通用 → VPN 与设备管理 → DNS → 自动**，
使用完应用后再选回 OpenShield。

**仍然看到广告**
- 完全关闭应用（上滑划掉）后重新打开。
- 如果你使用 **VPN 应用**，它连接时可能会替换 DNS 设置。
- 如果开启了 **iCloud 专用代理（Private Relay）**，请关闭它（**设置 → [你的名字] → iCloud → 专用代理**），它在 Safari 中使用自己的 DNS。
- YouTube 视频广告和社交应用中的推广帖子与内容来自同一服务器，任何 DNS 拦截器都无法拦截。

**公共 Wi-Fi 登录页面不出现（酒店、机场）**
暂时把 DNS 设为 **自动**，登录后再选回 OpenShield。

**中国大陆用户**
AdGuard DNS 在中国大陆可能较慢或无法访问。如果网页加载变慢，请移除该描述文件。

## 5. 移除

**设置 → 通用 → VPN 与设备管理 → OpenShield Ad Blocker → 移除描述文件。** iPhone 会立即恢复正常。

## 隐私

DNS 查询以加密方式发送到 AdGuard DNS（https://adguard-dns.io）。AdGuard 表示其公共 DNS 不记录查询日志。
OpenShield 没有服务器，不收集任何数据。描述文件是纯文本，你可以在本仓库的 `apple/OpenShield-iOS-Mac.mobileconfig` 中查看。
