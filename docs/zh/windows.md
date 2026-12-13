# OpenShield Windows 版

**[English](../en/windows.md) · [العربية](../ar/windows.md) · [中文](windows.md)**

在电脑上的**所有浏览器和程序**中拦截广告、跟踪器和恶意网站 —— Chrome、Edge、Firefox、
游戏、Spotify、Skype 等等。支持 **Windows 10 和 Windows 11**（64 位）。免费，MIT 许可证。

**工作原理：** OpenShield 把约 88,000 个广告和恶意软件域名写入 Windows 的 `hosts` 文件
（`C:\Windows\System32\drivers\etc\hosts`），并指向 `0.0.0.0`。没有任何程序在后台运行，
因此**不会拖慢电脑**。你自己在 hosts 文件中的条目会被保留，关闭 OpenShield 会删除它添加的全部内容。

---

## 1. 下载

下载 **[OpenShield-Windows.exe](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Windows.exe)**
（或从 [Releases 发布页面](https://github.com/Mr-OpenR/OpenShield/releases/latest) 下载）。

无需安装 —— 它只是一个程序文件。可以放在任何位置，例如桌面或 `文档` 文件夹。

## 2. 首次启动

1. 双击 **OpenShield-Windows.exe**。
2. 出现 **“Windows 已保护你的电脑”（SmartScreen）**，因为这是一个新程序，没有公司数字签名。
   点击 **更多信息 → 仍要运行**。
3. 出现 **“你要允许此应用对你的设备进行更改吗？”** → 点击 **是**。
   因为 hosts 文件属于系统文件，所以需要管理员权限。
4. OpenShield 窗口会在 **浏览器中** 打开。（这是你电脑上的本地私有页面 —— `http://127.0.0.1:…` —— 不在网上。）
5. 点击大圆形按钮 **关**。几秒钟后按钮变成绿色 **开**，并显示已拦截的域名数量。
6. **重启浏览器**（关闭所有浏览器窗口后重新打开）。

就这样。关闭窗口或重启电脑后，保护依然有效。

可以用顶部的 **EN / العربية / 中文** 按钮切换语言。

## 3. 窗口说明

| 部分 | 作用 |
|---|---|
| 大按钮 | 开启 / 关闭拦截 |
| 已拦截域名 / 列表更新时间 | 拦截的域名数量和列表日期 |
| 立即更新拦截列表 | 下载最新列表 |
| 每天自动更新 | 创建 Windows 计划任务 *OpenShield Daily Update*（每天在后台静默运行）。程序会复制一份到 `C:\ProgramData\OpenShield`，即使你移动了下载的文件也能继续更新 |
| 始终放行 / 始终拦截 | 自定义规则（放行一个域名也会放行它的子域名） |
| 规则旁的 × | 删除该规则 |
| 关闭此窗口 | 关闭控制页面。**保护保持开启。** |

关闭浏览器标签页约 10 分钟后，控制程序也会自动退出。
以后需要修改设置，再次运行 `OpenShield-Windows.exe` 即可。

## 4. 命令行（可选）

以 **管理员身份打开终端 / PowerShell**（右键点击开始按钮 → *终端(管理员)*），进入程序所在文件夹并运行：

```
.\OpenShield-Windows.exe status
.\OpenShield-Windows.exe enable
.\OpenShield-Windows.exe disable
.\OpenShield-Windows.exe update
.\OpenShield-Windows.exe allow example.com
.\OpenShield-Windows.exe block ads.example.com
.\OpenShield-Windows.exe unallow example.com
.\OpenShield-Windows.exe unblock ads.example.com
.\OpenShield-Windows.exe autoupdate on
```

## 5. 常见问题

**Windows Defender 提示 “SettingsModifier:Win32/HostsFileHijack” 或阻止修改**
Defender 会对 *任何* 修改 hosts 文件的程序发出警告。打开 **Windows 安全中心 → 病毒和威胁防护 → 保护历史记录**，
选中该项目，选择 **在设备上允许**，然后重新开启 OpenShield。
其他杀毒软件（火绒、360、腾讯电脑管家、卡巴斯基等）可能有 “hosts 文件保护” 选项 —— 请允许 OpenShield 或关闭该选项。

**杀毒软件删除了 OpenShield-Windows.exe**
用 PyInstaller 打包的程序有时会被误报。完整源代码在本仓库中公开，文件由 GitHub 自动构建。
你可以把文件的 SHA-256 与 Releases 页面上的 `SHA256SUMS.txt` 进行比对：`Get-FileHash .\OpenShield-Windows.exe`。

**仍然看到广告**
- 完全重启浏览器。
- Chrome / Edge：**设置 → 隐私 → 使用安全 DNS** → **关闭**，或选择 *使用你当前的服务提供商*。
  Firefox：**设置 → 隐私与安全 → 基于 HTTPS 的 DNS → 关闭**。
- 点击 **立即更新拦截列表**。
- YouTube 视频广告和社交媒体的推广帖子无法被任何 hosts/DNS 拦截器拦截。

**某个网站无法正常使用**
把它加入 **始终放行**（例如 `example.com`），然后刷新页面。

**“没有获得权限”**
你在 Windows 询问时点击了 *否*。请重新运行程序并点击 **是**。如果是公司电脑，可能需要联系 IT 管理员。

**完全无法上网**
正常情况下不会发生，但你随时可以撤销所有修改：打开 OpenShield 点击 **开** 按钮将其关闭，或以管理员身份运行
`OpenShield-Windows.exe disable`。原始 hosts 文件的备份保存在 `C:\ProgramData\OpenShield\hosts.original.backup`。

## 6. 完全卸载

1. 打开 OpenShield → 关闭保护 → 关闭 **每天自动更新**。
2. 删除 `OpenShield-Windows.exe` 和文件夹 `C:\ProgramData\OpenShield`。

hosts 文件将恢复到原来的样子。

> 中国大陆用户提示：如果无法连接 GitHub 下载完整列表，OpenShield 会自动使用内置列表；可以稍后再点击“立即更新拦截列表”。
