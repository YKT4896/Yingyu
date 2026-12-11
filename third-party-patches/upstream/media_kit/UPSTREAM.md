# media_kit 1.2.6 · 映屿 URL 保留与生命周期事件补丁

上游为 [media-kit/media-kit](https://github.com/media-kit/media-kit)，MIT 许可证原文在本目录 LICENSE。
此目录来自官方 [pub.dev 1.2.6 归档](https://pub.dev/api/archives/media_kit-1.2.6.tar.gz)，原始归档 SHA256：
`ae9e79597500c7ad6083a3c7b7b7544ddabfceacce7ae5c9709b0ec16a5d6643`。

网络修改仍仅有两处 URL 返回值：

- `lib/src/models/media/media_native.dart` 的 `normalizeURI` 网络分支。
- `lib/src/player/native/player/real.dart` 的 `_sanitizeUri` 网络分支。

仍由 URIParser 识别网络地址，但直接返回输入字符串，避免 `Uri.toString()` 将 `%2f` 改为 `%2F`、将 `%41` 改为 `A`，或改变签名 URL 的其他转义形式。文件与目录分支不变；Media 缓存与 loadlist 使用同一个原始地址。

另将本副本 pubspec 的 Dart 最低版本从 3.1 改为 3.10，准确反映上游 web 实现已使用 Dart 3.10 API 的事实。应用本身使用 Dart 3.12.2。没有修改 web 实现，也没有忽略生产源码分析告警。

0.1.2 在 `real.dart` 额外导出只读 `NativePlaybackEvent` 流：从 libmpv 既有事件循环复制 `END_FILE` 的结束原因/错误码，以及 `SEEK`、`VIDEO_RECONFIG`、`PLAYBACK_RESTART`。复制值后再异步分发，不保存 C 指针，不新增原生客户端或媒体请求；释放播放器时关闭该流。原有命令、状态、日志和错误流不变。

应用按上游原有日志来源判定错误，并保留 `vd` 前缀以区分可恢复的视频初始化错误与音频错误。只有已核对的 `Could not open codec.` 视频初始化消息允许有界恢复；实际 `END_FILE/ERROR` 立即失败。MPV 二进制未修改，官方 API 依据为 [client.h](https://github.com/mpv-player/mpv/blob/78d43740f52db817d98bcf24fb30a76ab6fa13ff/libmpv/client.h) 与随源码固定交付的同提交归档。

原始 75 文件摘要见相邻 `media-kit-1.2.6-upstream-sha256.json`；三份修改文件摘要、来源见 `media-kit-patch.json`。构建前逐文件校验。上游自有的原生集成测试未在此应用环境运行；应用使用不加载 MPV 的回归测试验证 URL 和请求头缓存，另编译 Android release。原生读取与播放效果由用户实机验证。
