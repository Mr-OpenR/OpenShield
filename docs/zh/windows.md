# Stillgate Windows 版

**[English](../en/windows.md) · [العربية](../ar/windows.md) · [中文](windows.md)**

在电脑上的**所有浏览器和程序**中拦截广告、跟踪器和恶意网站 —— Chrome、Edge、Firefox、游戏、Spotify 等等。
支持 **Windows 10 和 Windows 11**（64 位）。免费，MIT 许可证。

**工作原理：** Stillgate 把约 87,000 个广告和恶意软件域名写入 Windows 的 `hosts` 文件
（`C:\Windows\System32\drivers\etc\hosts`），并指向 `0.0.0.0`。没有任何程序在后台运行，因此**不会拖慢电脑**。
你自己在 hosts 文件中的条目会被保留，关闭 Stillgate 会删除它添加的全部内容。

**对杀毒软件友好（1.1.1 及以上版本）：**
- Stillgate 运行在 **python.org 官方 Python** 上，其 `python.exe` / `pythonw.exe` 由 *Python Software Foundation* 数字签名。
  不使用任何加壳或自解压程序。
- 在 Windows 上 **从不** 拦截微软自己的域名（Windows 更新、遥测、必应、MSN、Office 等），
  因为 Windows Defender 会把拦截这些域名的 hosts 文件报告为 *“HostsFileHijack”*。

---

## 1. 下载

下载 **[Stillgate-Windows-Setup.exe](https://github.com/Mr-OpenR/OpenShield/releases/latest/download/Stillgate-Windows-Setup.exe)**
（或从 [Releases 发布页面](https://github.com/Mr-OpenR/OpenShield/releases/latest) 下载）。

> 从 1.0 / 1.1 版（`Stillgate-Windows.exe`）升级？删除旧文件，安装这个即可，设置会保留。

## 2. 安装

1. 双击 **Stillgate-Windows-Setup.exe**。
2. 如果出现 **“Windows 已保护你的电脑”（SmartScreen）**，点击 **更多信息 → 仍要运行**。
   （没有付费公司证书签名的新程序都会出现此提示。）
3. **“你要允许此应用对你的设备进行更改吗？”** → **是**。
4. 按安装向导操作：接受 MIT 许可证 → **下一步** →（可选）*创建桌面快捷方式* → **安装** → **完成**。

Stillgate 安装在 `C:\Program Files\Stillgate`，并出现在 **开始菜单** 中。

## 3. 开启保护

1. 从开始菜单打开 **Stillgate**（安装完成后也会自动打开）。
2. Windows 询问 *“你要允许此应用对你的设备进行更改吗？”*，显示 **Python** —— 已验证的发布者
   **Python Software Foundation**。这就是 Stillgate 的运行引擎。点击 **是**。
   （因为 hosts 文件属于系统文件，所以需要管理员权限。）
3. Stillgate 会以 **独立应用窗口** 打开（不是浏览器标签页），只与你自己的电脑通信（`127.0.0.1`），不会连到网上。
4. 点击大圆形按钮 **关**。几秒钟后按钮变成绿色 **开**，并显示已拦截的域名数量。
5. **重启浏览器**（关闭所有浏览器窗口后重新打开）。

就这样。关闭窗口或重启电脑后，保护依然有效。可以用顶部的 **EN / العربية / 中文** 按钮切换语言。

## 4. 窗口说明

| 部分 | 作用 |
|---|---|
| 大按钮 | 开启 / 关闭拦截 |
| 已拦截域名 / 列表更新时间 | 拦截的域名数量和列表日期 |
| 立即更新拦截列表 | 下载最新列表 |
| 每天自动更新 | 创建 Windows 计划任务 *Stillgate Daily Update*（每天 13:17 在后台静默运行；如果当时电脑关机，开机后会立即补做更新） |
| 始终放行 / 始终拦截 | 自定义规则（放行一个域名也会放行它的子域名） |
| 规则旁的 × | 删除该规则 |
| 关闭此窗口 | 关闭控制页面。**保护保持开启。** |

关闭 Stillgate 窗口只会关闭窗口，保护仍然有效。以后需要修改设置，再次从开始菜单打开 Stillgate 即可。

## 5. 命令行（可选）

以 **管理员身份打开终端 / PowerShell**（右键点击开始按钮 → *终端(管理员)*），运行：

```
stillgate status
stillgate enable
stillgate disable
stillgate update
stillgate allow example.com
stillgate block ads.example.com
stillgate unallow example.com
stillgate unblock ads.example.com
stillgate autoupdate on
```

（如果提示找不到 `stillgate`，请打开新的终端，或使用 `"C:\Program Files\Stillgate\stillgate.cmd"`。）

## 6. 常见问题

**Windows Defender 或其他杀毒软件仍然报警**
1. 打开 **Windows 安全中心 → 病毒和威胁防护 → 保护历史记录**，打开最新的一条。
   查看 **受影响的项目**：只有提到 `Stillgate`、`hosts` 或 `C:\Program Files\Stillgate` 的项目才与 Stillgate 有关。
   其他日期或其他文件的警报属于别的程序。
2. 如果确实与 Stillgate 有关，选择 **操作 → 在设备上允许**，然后重新打开 Stillgate。
3. 请向微软报告误报，以便为所有人修复：
   **https://www.microsoft.com/en-us/wdsi/filesubmission** → 选择 *Software developer* 或 *Home customer* →
   上传 `Stillgate-Windows-Setup.exe` → 选择 *Incorrectly detected as malware*。
4. 其他杀毒软件（火绒、360、腾讯电脑管家、卡巴斯基等）可能有 “hosts 文件保护” 选项 —— 请允许 Stillgate 或关闭该选项。

你可以确认下载的是原始文件：将 `Get-FileHash .\Stillgate-Windows-Setup.exe` 的结果与 Releases 页面上的
`SHA256SUMS.txt` 比对。安装程序由 GitHub 根据公开的源代码自动构建，每次发布前都会用 Microsoft Defender 扫描。

**仍然看到广告**
- 完全重启浏览器。
- Chrome / Edge：**设置 → 隐私 → 使用安全 DNS** → **关闭**，或选择 *使用你当前的服务提供商*。
  Firefox：**设置 → 隐私与安全 → 基于 HTTPS 的 DNS → 关闭**。
- 点击 **立即更新拦截列表**。
- YouTube 视频广告和社交媒体的推广帖子无法被任何 hosts/DNS 拦截器拦截。
- 微软自己投放的广告（必应、MSN）在 Windows 上不会被拦截 —— 见顶部说明。

**某个网站无法正常使用**
把它加入 **始终放行**（例如 `example.com`），然后刷新页面。

**“Stillgate 需要管理员权限”**
你在 Windows 询问时点击了 *否*。请重新打开 Stillgate 并点击 **是**。如果是公司电脑，可能需要联系 IT 管理员。

**撤销所有修改**
打开 Stillgate 关闭保护，或卸载它（见下文）—— 卸载时会自动删除 Stillgate 添加的所有条目。
原始 hosts 文件的备份保存在 `C:\ProgramData\Stillgate\hosts.original.backup`。

## 7. 卸载

**设置 → 应用 → 已安装的应用 → Stillgate → ⋯ → 卸载。**
这会从 hosts 文件中删除 Stillgate 的条目，并删除每日更新任务和全部程序文件。hosts 文件将恢复到原来的样子。

> 中国大陆用户提示：如果无法连接 GitHub 下载完整列表，Stillgate 会自动使用内置列表；可以稍后再点击“立即更新拦截列表”。
