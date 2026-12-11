# VideoLAN 原盘读取组件

- 来源：https://download.videolan.org/pub/videolan/libbluray/1.3.4/libbluray-1.3.4.tar.bz2
- 固定版本：libbluray 1.3.4，包含该官方发布归档自带的 libudfread 快照；不猜测该快照独立版本号。
- 下载时用同目录官方 `.sha512` 校验，归档 SHA256/SHA512 在 `source-lock.json`。重建所用源码树的文件摘要在 `upstream-sha256.json`，包括下述单文件回移。
- 许可证：LGPL-2.1-or-later。原文 `libbluray-1.3.4/COPYING`，逐文件版权声明及 libudfread 源码一并保留。
- Android NDK 30.0.16248370 编译，API 26，支持 arm64-v8a、armeabi-v7a、x86_64。64 位 ELF 使用 16 KiB 段对齐。
- `src/libbluray/bdnav/navigation.c` 回移 VideoLAN 对章节标记的数组边界和片段角度修正。官方 1.3.4 归档中的该文件 SHA-256 为 `0981c4824bd05a7a5100e2e15b3f40c7a776f50da7aa5118ce698fa0c838aa8d`。[VideoLAN 上游提交](https://code.videolan.org/videolan/libbluray/-/commit/3357d079)

应用胶水在 `android/app/src/main/cpp/` 和 `android/app/src/main/java/com/yingyu/player/DiscBridge.java`。使用公开 API `bd_open_stream`、`bd_open_files`、`bd_get_titles`、`bd_get_title_info`、`bd_open_file_dec`。ISO 使用扇区回调；HTTP BDMV 使用文件/目录回调；播放列表的 90 kHz 入出点交给固定 MPV 的 EDL 时间线。原盘菜单不在此实现范围，BD-J 入口使用本工程明确禁用的桩，不加载 JVM、不执行盘内程序；没有引入 AACS/BD+ 解密库。

`tools/build_disc.py` 先核对源码树逐文件摘要，再用 NDK Clang 交叉编译，生成 `prebuilt/` 与 `build-lock.json`。未裁剪符号在 `build/symbols/disc/`。静态链接固定工具链的 NDK libc++，许可证为 Apache-2.0 with LLVM-exception，原文在 `NDK-llvm-NOTICE.txt` 及应用内许可页。全量源码和重建配方允许重新链接修改后的 LGPL 组件。

本机 Android SDK 附带 CMake 3.22.1 在编译器检测阶段异常退出，已采用等价的显式 NDK Clang 构建，不绕过编译或链接错误；附带 CMakeLists 供可用 CMake 环境使用。两套配方均明确列出上游源文件及 BD-J 禁用桩。

## 验证边界

交叉编译、ELF/符号/包摘要检查与 Dart 回环 HTTP/原生通道替身测试分别记录。未在代理环境加载 MPV 或原盘组件进行实播；不能将回调替身、文件名识别、播放列表合成测试当作真实 ISO/BDMV 解析与设备解码验收。
