# 映屿第三方补丁与来源说明

本目录收录映屿（Yingyu）对所用开源第三方库所做的**有限修改补丁**及其上游来源锁定信息。
公开目的是履行这些库许可证（LGPL-2.1-or-later 等）关于"提供修改"的义务。

**这里不包含映屿自身的应用源码。** 映屿应用本体（界面、业务逻辑、交互与美化）为专有软件，源码不公开。

## 目录结构

- `patches/` — 对上游源码的修改补丁，按映屿内部版本目录分组。文件名即被修改的上游源文件。
- `upstream/` — 每个库的上游地址、固定 commit / 版本、原始归档 SHA256 与许可证说明；另有顶层 `native-lock.json`、`native-source-lock.json` 等来源锁定清单。

## 涉及的组件与上游

| 组件 | 许可证 | 上游 |
|---|---|---|
| mpv | LGPL-2.1-or-later | https://github.com/mpv-player/mpv |
| FFmpeg | LGPL-2.1-or-later / GPL（按构建） | https://ffmpeg.org |
| libplacebo v6.338.2 | LGPL-2.1-or-later | https://github.com/haasn/libplacebo |
| libbluray 1.3.4 | LGPL-2.1-or-later | https://code.videolan.org/videolan/libbluray |
| media_kit 1.2.6 | MIT | https://github.com/media-kit/media-kit |
| media_kit_video 2.0.1 | MIT | https://github.com/media-kit/media-kit |
| liquid_glass_widgets 0.21.3 | MIT | https://github.com/sdegenaar/liquid_glass_widgets |
| dart-pinyin 3.3.0 | BSD-2-Clause | https://github.com/sun-jiao/dart-pinyin |

完整许可证原文见映屿安装包内 `assets/OPEN_SOURCE_NOTICES.txt`（应用内「设置 → 关于 → 开源相关」可查看）。

## 如何重建

1. 按 `upstream/` 中对应说明锁定上游 commit / 版本，下载原始源码并核对其 SHA256。
2. 将 `patches/` 中对应目录的补丁依次打到上游源码（补丁头含路径与目标文件）。
3. 上游地址、版本号与逐文件摘要以 `upstream/` 内的 `UPSTREAM*.md` 和 `*-lock.json` 为准。

映屿的修改均为播放兼容性、时间戳传递、HDR/杜比呈现相关的有限适配；应用保持不转码。
