# OpenShield Linux 版

**[English](../en/linux.md) · [العربية](../ar/linux.md) · [中文](linux.md)**

在 Linux 电脑上的**所有浏览器和程序**中拦截广告、跟踪器和恶意网站。
支持 Ubuntu、Debian、Linux Mint、Pop!_OS、Fedora、openSUSE、Arch、Manjaro、elementary OS、Zorin、
deepin、统信 UOS、openKylin 等发行版（64 位 x86）。免费，MIT 许可证。

**工作原理：** OpenShield 把约 88,000 个广告和恶意软件域名写入 `/etc/hosts`，并指向 `0.0.0.0`。
没有任何程序在后台运行。你在 `/etc/hosts` 中的原有条目会被保留，关闭 OpenShield 只会删除它自己添加的内容。

---

## 1. 下载并安装

打开终端，运行：

```bash
cd ~/Downloads
wget https://github.com/Mr-OpenR/OpenShield/releases/latest/download/OpenShield-Linux-x86_64.tar.gz
tar -xzf OpenShield-Linux-x86_64.tar.gz
cd OpenShield-Linux-x86_64
sudo ./install.sh
```

（没有 `wget`？用 `curl -LO` 加同一个链接，或者用浏览器从
[Releases 发布页面](https://github.com/Mr-OpenR/OpenShield/releases/latest) 下载。）
中文系统中下载目录可能叫 `~/下载`。

安装程序会：
- 把程序放到 `/usr/local/bin/openshield`
- 在应用菜单中添加 **OpenShield**（带图标）

如果附带的程序无法在很旧的系统上运行，安装程序会自动改用 Python 版本（需要 `python3`，几乎所有发行版都自带）。

## 2. 开启保护 —— 使用窗口

1. 从应用菜单打开 **OpenShield**（或在终端运行 `openshield`）。
2. 弹出密码窗口（*“需要认证才能以超级用户身份运行……”*），输入 **你的登录密码**。
   因为 `/etc/hosts` 是系统文件，所以需要这一步。
3. OpenShield 窗口会在 **浏览器中** 打开（你电脑上的本地私有页面，`http://127.0.0.1:…`）。
4. 点击大圆形按钮 **关** → 变成绿色 **开**。
5. **重启浏览器。**

可以用顶部的 **EN / العربية / 中文** 切换语言。关闭窗口或重启电脑后，保护依然有效。

## 3. 开启保护 —— 使用终端

```bash
sudo openshield enable        # 开启保护（第一次会下载完整列表）
sudo openshield disable       # 关闭保护
sudo openshield update        # 下载最新列表
openshield status             # 查看状态（不需要 sudo）
sudo openshield allow example.com       # 永不拦截此域名（及其子域名）
sudo openshield block ads.example.com   # 始终拦截此域名
sudo openshield unallow example.com
sudo openshield unblock ads.example.com
sudo openshield autoupdate on # 每天自动更新列表
```

**每日自动更新** 使用 systemd 定时器（`openshield-update.timer`），在没有 systemd 的系统上使用
`/etc/cron.daily/openshield`。可以用 `systemctl list-timers openshield-update.timer` 查看。

## 4. 免安装（便携使用）

也可以直接在解压后的文件夹中运行：

```bash
./openshield                      # 窗口
sudo ./openshield enable          # 终端
# 或在任何架构（ARM、树莓派等）上使用 Python 版本：
sudo python3 openshield.py enable
```

## 5. 常见问题

**没有弹出密码窗口**
你的桌面环境没有 *polkit* 认证代理（在精简的窗口管理器中很常见）。请改为在终端启动：
`openshield` 会通过 `sudo` 询问密码，或者直接运行 `sudo openshield enable`。

**浏览器没有自动打开**
终端中会显示类似 `http://127.0.0.1:41234/?t=…` 的地址，复制到浏览器中打开即可。

**仍然看到广告**
- 完全重启浏览器。
- Firefox：*设置 → 隐私与安全 → 基于 HTTPS 的 DNS* → **关闭**。
  Chrome/Chromium：*设置 → 隐私和安全 → 使用安全 DNS* → **关闭**。
- **Flatpak/Snap** 沙盒中的程序同样使用系统的 `/etc/hosts`，无需额外操作。
- 如果你使用自己的 DNS 软件（Pi-hole、dnsmasq、unbound）且它不读取 `/etc/hosts`，OpenShield 不会影响它。
- YouTube 视频广告和社交媒体的推广帖子无法被任何 hosts/DNS 拦截器拦截。

**某个网站无法正常使用**
`sudo openshield allow example.com`（或在窗口中使用 *始终放行*）。

**查看修改了什么**
`grep -c "^0.0.0.0" /etc/hosts` 可以显示 OpenShield 添加了多少行。原始文件备份在
`/var/lib/openshield/hosts.original.backup`。

**树莓派 / ARM 电脑**
现成的程序适用于 64 位 Intel/AMD。在 ARM 上请使用 Python 版本：`sudo python3 openshield.py enable`。

## 6. 完全卸载

```bash
cd ~/Downloads/OpenShield-Linux-x86_64
sudo ./uninstall.sh
```

这会从 `/etc/hosts` 中删除 OpenShield 添加的内容，并删除每日更新任务、菜单项和全部程序文件。

> 中国大陆用户提示：如果无法访问 GitHub，OpenShield 会自动使用内置列表；稍后可再运行 `sudo openshield update`。
