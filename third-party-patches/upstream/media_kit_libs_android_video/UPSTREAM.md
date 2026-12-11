# 上游与构建差异

Java 源码和 Android manifest 来自 pub.dev `media_kit_libs_android_video 1.3.8`，保留 MIT 原许可。

`android/build.gradle` 改为从本地 jniLibs 打包经 SHA256 固定的 media-kit 官方 v1.1.8 full 原生库，替代上游构建时下载 v1.1.7 default JAR 的任务。没有改写插件 Java、JNI 接口或 libmpv 二进制。

版本与原始下载 URL、SHA256 在上级 `native-lock.json`。原包通过 https://pub.dev/api/archives/media_kit_libs_android_video-1.3.8.tar.gz 可获取。原生构建项目 https://github.com/media-kit/libmpv-android-video-build/tree/v1.1.8 。`tools/prepare_dependencies.py` 准备包；APK 静态审计核对实际 .so 与官方 JAR。
