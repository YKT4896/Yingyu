# media_kit_video 2.0.1 limited local adapter

Official package: https://pub.dev/packages/media_kit_video/versions/2.0.1

Source archive: https://pub.dev/api/archives/media_kit_video-2.0.1.tar.gz

Archive SHA256: `afaa509e7b7e0bf247557a3a740cde903a52c34ace9810f94500e127bd7b043d`

This is the exact version and archive digest in Yingyu 0.7.2's delivered lockfile. The original archive and its 147-file manifest are retained next to this directory; the original MIT license remains in LICENSE. No MPV, FFmpeg, VideoLAN, Android bridge or other package version is upgraded.

Yingyu 0.7.3 changes only the Android `widListener` in `lib/src/video_controller/android_video_controller/real.dart` and adds `surface_update.dart` next to it. Initial and cleanup surfaces no longer issue an unsolicited seek. A replacement with an existing video frame reads native time-pos instead of the asynchronously updated Dart position; it does not seek while MPV is seeking/idle or when the native position is unknown. Upstream vo/surface-size/wid/vid ordering is preserved.

Digests for the two adaptation files are in `../media-kit-video-patch.json`. `tools/prepare_surface_replay073.py` extracts both complete old and current listeners, replacing only property/seek IO for offline counterfactual tests. Those checks are not native playback or startup timing evidence.

1.2.5/code153 coalesces queued Android `widListener` callbacks by the existing Surface serial under the existing output lock. An obsolete callback cannot rebuild the newest Surface again. In-flight transactions complete normally; real replacements, zero-Surface cleanup, HDR ownership and exact refresh positioning keep their established paths. No native library or shader changes. The full listener replay catches three queued callbacks rebuilding the same final VO three times before this fix, once after. This is a synthetic lifecycle regression, not physical GPU timing or proof of a particular EGL failure.
