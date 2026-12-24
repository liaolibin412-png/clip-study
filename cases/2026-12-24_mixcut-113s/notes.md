# @半宅.films 113s 混剪（未完成）

- 抖音 ID：`7497242873256021248`，原片 `samples/douyin_7497242873256021248.mp4`（113s · 36MB）
- 当前仅有：`rea-video-test/out_douyin_mixcut/storyboard.jpg`
- 状态：🔴 **未完成拆解，不得引用任何统计数字**

## 阻塞记录
1. 首次跑 `decompose` 在写音效切片 `cut_sfx` 时触发 Windows 线程耗尽 → 已修 `stems.py` 为 `DEVNULL` 并降 `--workers 2`。
2. 二次跑到后段 OCR 报 `bad allocation` → 待用 `--no-ocr` 补跑。

## 补跑命令
```bash
cd "<WORKSPACE>/rea-video-test/rea-video-main"
"<WORKSPACE>/rea-video-venv/Scripts/python.exe" -u -m rea_video -v decompose \
  "<WORKSPACE>/samples/douyin_7497242873256021248.mp4" \
  -o "<WORKSPACE>/rea-video-test/out_douyin_mixcut" \
  --no-vlm --no-stems --no-asr --no-speakers --no-moments --no-ocr --workers 2 --lang zh
```
完成后跑 `tools/archive_case.py` 归档并补写本文件。
