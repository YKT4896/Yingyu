# 第三方通知

映屿（Yingyu）为免费软件，**自研源码不公开（专有）**。本文件说明软件所含第三方开源组件及其许可证。
这些组件的修改补丁与上游来源锁定信息见 [`third-party-patches/`](third-party-patches/README.md)。

## 组件与许可证

| 组件 | 许可证 | 上游 |
|---|---|---|
| Flutter / Dart SDK | BSD-3-Clause | https://github.com/flutter/flutter |
| mpv | LGPL-2.1-or-later | https://github.com/mpv-player/mpv |
| FFmpeg | LGPL-2.1-or-later / GPL（按构建选项） | https://ffmpeg.org |
| libplacebo v6.338.2 | LGPL-2.1-or-later | https://github.com/haasn/libplacebo |
| libbluray 1.3.4 | LGPL-2.1-or-later | https://code.videolan.org/videolan/libbluray |
| media_kit 1.2.6 | MIT | https://github.com/media-kit/media-kit |
| media_kit_video 2.0.1 | MIT | https://github.com/media-kit/media-kit |
| liquid_glass_widgets 0.21.3 | MIT | https://github.com/sdegenaar/liquid_glass_widgets |
| dart-pinyin 3.3.0 | BSD-2-Clause | https://github.com/sun-jiao/dart-pinyin |
| NipaPlay-Reload（界面呈现改编来源） | MIT | https://github.com/MCDFsteve/NipaPlay-Reload |

各组件许可证原文随软件安装包内 `assets/OPEN_SOURCE_NOTICES.txt` 提供，应用内「设置 → 关于 → 开源相关」可查看。

## LGPL 义务的履行

对于以 LGPL 授权的组件（mpv、FFmpeg、libplacebo、libbluray），映屿在
[`third-party-patches/`](third-party-patches/README.md) 公开其对上游源码所做的有限修改补丁，
并附上游固定 commit / 版本与原始归档 SHA256，供按图索骥重建对应的修改版本。

## 商标与免责声明

映屿仅提供独立第三方 Emby 客户端软件，不提供任何服务器、账号、影视、音频、字幕或弹幕资源。
请仅连接获准使用的服务，并播放你有权使用的内容。

**Dolby / 杜比**：映屿与 Dolby Laboratories 无隶属、授权或背书关系。Dolby、Dolby Vision 及相关标识为
Dolby Laboratories 的商标或注册商标。软件中的 HDR 与杜比视界兼容处理不代表官方认证或原生直通；
实际支持取决于你的设备与片源。Emby、Jellyfin 等均为各自权利人的商标，映屿与其无隶属或背书关系。
