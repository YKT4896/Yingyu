<div align="center">

<img src="assets/icon/icon.png" width="96" height="96" alt="Yingyu · 映屿">

# Yingyu · 映屿

### 把你的 Emby 和 Jellyfin 媒体库，变成一间私人放映厅

在手机上选片，回家用电脑接着看。朋友也在同一台服务器上？发一个六位房间号，就能一起看。

**杜比视界 P5 / P7 / P8 播放**　·　Android 兼容设备可尝试原生直出（P7 除外）　·　Windows 支持 HDR / SDR 转换

**[下载最新正式版](https://github.com/YKT4896/Yingyu/releases/latest)**　·　**[国内镜像 CNB](https://cnb.cool/yingyu-player/downloads/-/releases)**　·　[查看更新记录与测试版](https://github.com/YKT4896/Yingyu/releases)

Android 8.0 及以上（手机 / 平板，arm64-v8a） · Windows 10 / 11（x64） · 免费无广告

[主要功能](#-主要功能) · [播放与画质](#-播放与画质) · [杜比视界支持范围](#杜比视界支持范围) · [界面预览](#-界面预览) · [获取与安装](#-获取与安装) · [赞助](#-赞助) · [版权与免责声明](#-版权与免责声明)

</div>

> **第一次使用映屿？** 请准备好你有权访问的 Emby 或 Jellyfin 服务器地址和账号。映屿只提供播放器，不提供片源或账号。

## 🎬 为什么做这个？

接触 Emby 的时间不算长，期间也尝试过不少第三方播放器，但总觉得差了点意思。要么是界面不太符合自己的审美，要么是功能和交互用起来不够顺手，有些问题也迟迟得不到解决。

恰好赶上了一个 AI 快速发展的时代，很多以前想做却没能力实现的事情，现在也可以自己动手尝试了。既然有想法，也有条件去实现，那为什么不试试呢？

我想做的不只是一个能看电影的播放器，而是一个兼顾颜值、画质和流畅度的私人放映厅。无论是手机、平板还是电脑，都能拥有舒适、纯粹的观影体验。

当然，映屿目前还有很多不完善的地方，我也会在日常使用中不断优化和打磨。最初只是想做一个自己喜欢的播放器，也希望它能成为更多人喜欢的播放器。

<p align="right"><strong>Yingyu · 映屿</strong></p>

## ✨ 主要功能

### 从海报墙挑一部今晚想看的电影

- **逛片库**　首页精选和详情页跟随海报变换配色。你可以调整首页栏目顺序，隐藏不常看的内容，也可以让随机推荐帮你挑片。
- **跨服搜索**　一次搜索多个已登录的服务器。遇到同一部影片的多个版本，可以对比画质、码率和音轨，也可以交给映屿自动选择。
- **接着看**　使用同一服务器账号，等观看进度同步后就能换设备续播。追剧时可以按季选集、跳过片头片尾，或设为播完本集就停。

### 和朋友一起看

从影片详情页的「更多」发起邀请，好友输入六位房间号即可申请加入。双方就绪后倒计时开播，暂停、拖动进度和缓冲都会同步。房主可以开放共同控制，大家也能发送短句、商量下一部看什么。

Emby 支持双人同看，Jellyfin 房间最多 8 人。参与者需要使用同一台服务器，并有权观看对应影片。部分互动功能需要服务器授予遥控权限。

### 字幕、弹幕和声音，按自己的习惯调

- **双字幕与离线翻译**　同时显示主副字幕，搜索、下载或导入外挂字幕。按需下载翻译模型后，可以在本机翻译文字字幕，中外文对照着看。
- **弹幕**　调节时间偏移，按关键词、颜色或长度过滤。剧集匹配错了，可以只修正这一集，也可以让整季记住你的选择。
- **声音**　对白太轻时可试试人声增强。遇到音画不同步，可以单独微调音频延迟。

### 在家看原盘，出门看离线

支持蓝光原盘（ISO / BDMV）和 STRM 串流播放。服务器有多条线路时，可以先测速，也可以在播放中切换。出门前按季批量下载，回来后按观看记录清理已看影片。

## 🎞️ 播放与画质

| | Android 手机与平板 | Windows 电脑 |
| --- | --- | --- |
| 播放内核 | 自动模式优先用 Media3（实验性）播放兼容在线片源。原盘、复杂字幕等场景优先使用 MPV，也可以手动切换 | 使用 MPV，支持键盘快捷键、Ctrl 加滚轮缩放和画中画 |
| HDR 与杜比视界 | 根据屏幕和片源选择输出。兼容设备可尝试原生杜比视界直出，P7 除外 | 结合当前显示器和系统 HDR 状态，选择 HDR 或 SDR 输出 |
| 日常操作 | 双指缩放、黑边识别、画中画控制 | 悬停预览章节、快捷切换音轨与字幕，兼容显卡可尝试硬件超分 |

**想自己调画面？** 在播放器里打开「画质增强」，分别调节亮度和暗部，按住对比原画。播放 SDR 时还可以切到专业模式，直接拖动亮度和红、绿、蓝曲线，或试试动漫超分与画面平滑。

### 杜比视界支持范围

**片源标有 Dolby Vision，屏幕会显示什么？** P5、P7、P8 是影片的杜比视界格式（Profile）。播放时可以打开「播放信息」，分别查看片源格式和实际输出。只有确认原生直出时，设备才以杜比视界模式显示。

| 杜比视界片源 | Android 手机与平板 | Windows 电脑 |
| --- | --- | --- |
| **P5 / P8** | 兼容设备可尝试原生杜比视界直出。条件不满足时，可转为 HDR 或 SDR 播放 | 根据显示器和系统设置转换为 HDR 或 SDR，不提供原生杜比视界直出 |
| **P7 双层（MEL / FEL）** | 优先播放 HDR10 基础层或由 MPV 转换输出，暂不支持原生杜比视界直出 | 支持转换为 HDR 或 SDR 播放，不提供原生杜比视界直出 |

**Android 如何开启直出？** 在「设置 → 画面与声音」开启 HDR，再打开「杜比视界直出（实验性）」。需要 Android 10 或更高版本，屏幕和硬件解码器都要支持对应格式。除 P5、P8 外，MPV 也可在兼容设备上尝试 P4、P9、P10 直出。蓝光原盘、图像字幕或手动画质调节可能使播放器改用转换输出。

**P7 播放有什么区别？** 开启 HDR 并选择「自动适配」后，Android 上兼容的单视频轨 P7 影片可由 Media3 播放 HDR10 基础层。这种方式保留 HDR10 画面，不使用杜比动态元数据和增强层。想调亮度或暗部时，点「画质增强」即可切换到 MPV，保留播放进度和暂停状态。

**转换播放**会把画面映射到当前屏幕可显示的 HDR 或 SDR 范围。支持播放 P7 FEL 片源并不保证完整还原 FEL 增强层。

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

在 [GitHub 正式版](https://github.com/YKT4896/Yingyu/releases/latest) 或 [CNB 国内镜像](https://cnb.cool/yingyu-player/downloads/-/releases) 选择适合设备的安装包。想体验新功能，可以在 [全部版本](https://github.com/YKT4896/Yingyu/releases) 中选择标有 Pre-release 的测试版。

| 平台 | 安装包 | 安装提示 |
| --- | --- | --- |
| Android | `Yingyu-Android-arm64-版本号.apk` | 仅支持 arm64-v8a，32 位设备无法安装 |
| Windows | `Yingyu-Setup-x64-版本号.exe` | 升级前请退出映屿。安装器使用自签名证书，系统可能提示发布者不受信任 |

可用同一版本的 `SHA256SUMS.txt` 核对安装包。当前系列支持覆盖升级，旧系列使用独立的安装身份，数据不互通。

首次打开映屿，选择 Emby 或 Jellyfin，输入服务器地址并登录。Jellyfin 也可以使用快速连接，在已登录的设备上批准六位连接码。

后续可在应用内检查更新。测试版提醒默认关闭，可在设置中开启。

## 💖 赞助

如果映屿对你有帮助，欢迎通过下方赞赏码（微信 / 支付宝），自愿支持项目持续维护。感谢你的支持！

| 微信赞赏 | 支付宝 |
| :---: | :---: |
| <img src="assets/sponsor/wechat.png" alt="微信赞赏码" width="240" height="240"> | <img src="assets/sponsor/alipay-qr.jpg" alt="支付宝" width="240" height="240"> |

## 👤 联系作者

- **作者**：一颗糖
- **邮箱**：[kaixuan489646859@163.com](mailto:kaixuan489646859@163.com)

## ⚖️ 版权与免责声明

### 关于映屿

映屿（Yingyu）是一款独立开发的免费第三方媒体播放器，致力于为用户提供优质的私人影音体验。软件免费使用，无广告，暂未开放源代码。

### 版权与使用声明

- 映屿仅提供媒体浏览与播放功能，不提供、存储、分发任何影视资源、媒体服务器或共享账号。
- 所有媒体内容均来源于用户自行添加的媒体服务器及其授权访问的资源。
- 请遵守所在国家或地区的法律法规，仅访问和播放具有合法使用权的内容。
- 用户应对自行接入的服务器及所使用的媒体内容负责。

### 第三方组件与鸣谢

映屿的开发离不开优秀的开源项目，感谢所有开源社区及开发者的贡献。

本软件使用的第三方开源组件，其版权归各自权利人所有，并遵循相应的开源许可协议。

[第三方开源组件与许可声明](https://github.com/YKT4896/Yingyu/blob/main/THIRD_PARTY_NOTICES.md) · [开源组件修改与来源](https://github.com/YKT4896/Yingyu/tree/main/third-party-patches)

### 商标与关联声明

Emby、Jellyfin、Dolby、Dolby Vision 等名称及商标归各自权利人所有。映屿为独立开发的第三方应用，与上述品牌及其所属组织不存在隶属、合作或官方授权关系。
