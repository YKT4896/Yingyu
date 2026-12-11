<div align="center">

<img src="assets/icon/icon.png" width="96" height="96" alt="Yingyu · 映屿">

# Yingyu · 映屿

### 面向 Android 与 Windows 的原生第三方 Emby / Jellyfin / WebDAV 影院播放器

基于 MPV 内核，原画直出不转码，带来纯净流畅的跨端观影体验

**沉浸式放映厅 · 液态玻璃质感 · 原画直出不转码 · 蓝光原盘 / STRM · HDR / 杜比视界 · 弹幕与字幕 · 离线缓存 · 多账号管理**

**[📦 GitHub Releases 下载](https://github.com/YKT4896/Yingyu/releases/latest)**　　**[⚡ 国内镜像下载（CNB）](https://cnb.cool/yingyu-player/downloads/-/releases)**

Android 8.0+（手机 / 平板，仅 arm64） / Windows 10 / 11（x64） · 免费无广告

[更新日志](CHANGELOG.md) · [主要功能](#-主要功能) · [界面预览](#-界面预览) · [获取与安装](#-获取与安装) · [赞助](#-赞助) · [免责声明](#-免责声明)

</div>

## 🎬 为什么做这个？

接触 Emby 的时间不算长，期间也尝试过不少第三方播放器，但总觉得差了点意思。要么是界面不太符合自己的审美，要么是功能和交互用起来不够顺手，有些问题也迟迟得不到解决。

恰好赶上了一个 AI 快速发展的时代，很多以前想做却没能力实现的事情，现在也可以自己动手尝试了。既然有想法，也有条件去实现，那为什么不试试呢？

我想做的不只是一个能看电影的播放器，而是一个兼顾颜值、画质和流畅度的私人放映厅。无论是手机、平板还是电脑，都能拥有舒适、纯粹的观影体验。

当然，映屿目前还有很多不完善的地方，我也会在日常使用中不断优化和打磨。最初只是想做一个自己喜欢的播放器，也希望它能成为更多人喜欢的播放器。

<p align="right"><strong>Yingyu · 映屿</strong></p>

## ✨ 主要功能

- 🎭 **沉浸式放映厅**：双端统一采用纯黑白放映厅视觉与底层硬件加速液态玻璃引擎，支持深浅色主题切换与丝滑 GPU 过渡动效。
- 🎞️ **原画直出不转码**：内置 MPV 播放内核，完整兼容常见封装与编码，支持 **ISO / BDMV 蓝光原盘** 及 **STRM** 直链播放。
- 🌈 **HDR 与画质增强**：支持 HDR10 / HLG / 杜比视界兼容处理，提供可选的 **SDR 增强转 HDR**（含 1080p 蓝光原盘）与手机端 IMAX 动态画幅防误裁。
- ⚡ **流式缓冲与倍速优化**：针对公网高码率与限流直链优化缓冲恢复策略，支持 0.5×–4.0× 倍速播放、高刷屏幕适配及长播直链自动续签。
- 💬 **弹幕与字幕**：支持挂载公共弹幕与自定义外观，支持内封 / 外挂字幕、字幕位置微调、离线翻译及 HDR 字幕亮度保护。
- 🧭 **媒体库与续播**：支持多服务器 / 多账号快速切换与备注管理、全局搜索、随机推荐与跳过片头片尾；同一 Emby 服务器、同一账号下，手机 / 平板 / Windows 的观看进度、已看标记与续播位置自动同步，换设备无缝接续观看。
- 💾 **离线下载与缓存管理**：支持剧集批量离线下载、专属缓存管理仪表盘与磁盘安全余量守护。
- 🔄 **应用内更新**：内置国内镜像加速（CNB）与 GitHub 官方源自动回退，支持正式版与测试版更新检查。

## 📸 界面预览

### Windows 桌面端

<table>
<tr>
<th colspan="2" align="center">放映厅首页</th>
</tr>
<tr>
<td colspan="2" align="center"><a href="assets/screenshots/pc-home.webp"><img src="assets/screenshots/pc-home.webp" alt="PC 放映厅首页" width="100%"></a></td>
</tr>
<tr>
<th align="center">媒体库</th>
<th align="center">影片详情页</th>
</tr>
<tr>
<td align="center"><a href="assets/screenshots/pc-library.webp"><img src="assets/screenshots/pc-library.webp" alt="PC 媒体库"></a></td>
<td align="center"><a href="assets/screenshots/pc-detail.webp"><img src="assets/screenshots/pc-detail.webp" alt="PC 影片详情页"></a></td>
</tr>
<tr>
<th align="center">随机推荐</th>
<th align="center">搜索界面</th>
</tr>
<tr>
<td align="center"><a href="assets/screenshots/pc-random.webp"><img src="assets/screenshots/pc-random.webp" alt="PC 随机推荐"></a></td>
<td align="center"><a href="assets/screenshots/pc-search.webp"><img src="assets/screenshots/pc-search.webp" alt="PC 搜索界面"></a></td>
</tr>
<tr>
<th align="center">搜索结果</th>
<th align="center">播放器样式</th>
</tr>
<tr>
<td align="center"><a href="assets/screenshots/pc-search-results.webp"><img src="assets/screenshots/pc-search-results.webp" alt="PC 搜索结果"></a></td>
<td align="center"><a href="assets/screenshots/pc-playback.webp"><img src="assets/screenshots/pc-playback.webp" alt="PC 播放界面"></a></td>
</tr>
</table>

### Android 平板端

<table>
<tr>
<th colspan="2" align="center">平板首页</th>
</tr>
<tr>
<td colspan="2" align="center"><a href="assets/screenshots/android-tablet-home.webp"><img src="assets/screenshots/android-tablet-home.webp" alt="安卓平板首页" width="100%"></a></td>
</tr>
<tr>
<th colspan="2" align="center">平板播放界面</th>
</tr>
<tr>
<td colspan="2" align="center"><a href="assets/screenshots/android-tablet-playback.webp"><img src="assets/screenshots/android-tablet-playback.webp" alt="安卓平板播放界面" width="100%"></a></td>
</tr>
</table>

### Android 手机端

| 放映厅首页 | 媒体库 | 搜索页面 | 账户界面 |
| :---: | :---: | :---: | :---: |
| ![安卓手机首页](assets/screenshots/android-phone-home.webp) | ![安卓手机媒体库](assets/screenshots/android-phone-library.webp) | ![安卓手机搜索页面](assets/screenshots/android-phone-search.webp) | ![安卓手机账户界面](assets/screenshots/android-phone-account.webp) |

## 📥 获取与安装

请前往 **[GitHub Releases](https://github.com/YKT4896/Yingyu/releases/latest)** 或 **[CNB 国内镜像](https://cnb.cool/yingyu-player/downloads/-/releases)** 获取最新正式版或测试版安装包（附 `SHA256SUMS.txt` 校验文件）。

**Android（手机 / 平板）**

1. 下载对应版本的 `Yingyu-Android-arm64-版本号.apk` 并安装（Android 8.0 及以上，**仅 arm64-v8a**，32 位设备无法安装）。
2. 同一系列的后续版本可直接覆盖升级，数据与设置完整保留；旧系列包名不同，会与之并存安装，数据不互通。

**Windows（x64）**

1. 下载对应版本的 `Yingyu-Setup-x64-版本号.exe` 并运行安装（升级前请先关闭正在运行的映屿，保留原有数据与缓存）。
2. 安装器未购买代码签名证书，若系统提示「Windows 已保护你的电脑」，点击 **更多信息 → 仍要运行** 即可。

**开始使用**

打开映屿，添加你有权访问的 Emby、Jellyfin 服务器地址或 WebDAV 目录并连接，即可浏览媒体库与开始播放。

## 💖 赞助

如果映屿对你有帮助，欢迎通过下方赞赏码（微信 / 支付宝），自愿支持项目持续维护。感谢你的支持！

| 微信赞赏 | 支付宝 |
| :---: | :---: |
| <img src="assets/sponsor/wechat.png" alt="微信赞赏码" width="240" height="240"> | <img src="assets/sponsor/alipay-qr.jpg" alt="支付宝" width="240" height="240"> |

## 👤 联系作者

- **作者**：一颗糖
- **邮箱**：[kaixuan489646859@163.com](mailto:kaixuan489646859@163.com)

## ⚖️ 开源协议与免责声明

本项目为**免费软件，自研源码不公开（专有）**。所含第三方开源组件遵循各自许可证，其修改补丁与上游来源见 [third-party-patches](third-party-patches/README.md)；完整第三方通知见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

映屿仅提供独立第三方媒体客户端软件（支持 Emby、Jellyfin、WebDAV），不提供任何服务器、账号、影视、音频、字幕或弹幕资源。请仅连接获准使用的服务，并播放你有权使用的内容。映屿与 Emby、Jellyfin、Dolby 及相关权利人无隶属或背书关系；HDR 与杜比视界兼容处理不代表官方认证或原生直通。
