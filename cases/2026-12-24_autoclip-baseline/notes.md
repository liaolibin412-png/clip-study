# autoclip 自产成片基线 b67a72bca5

- 原片：`autoclip/outputs/b67a72bca5/final.mp4`（23.933s · 1080×1920 · 30fps）
- 完整报告：`report.html` / `report.md` ｜ 分层拆片包：`VIDEO.md` ｜ 分镜总览：`storyboard.jpg`
- 实测字段：`facts.json` ｜ 全量看图复核答案：`review_answers.json`
- 拆解状态：**完整拆解 + 全量 6 镜人工看图复核 + `apply-review`**（本库唯一完成全量复核的案例）

## 实测与复核

| 阶段 | 结论 | 置信度 |
|---|---|---:|
| 离线 `decompose`（`--no-vlm`） | 混合：3D 渲染 58% + 实拍 42% | 0.618 |
| 看图复核 `review → apply-review` | **实拍 100%** + 后期字幕/文字标注 | **0.762** |

离线把黄昏海面散景（shot_001/006）判成 `cg_3d(61% / 59%)`，逐镜看图后改判 `live_action`。
shot_004 人工判 `static_hold`，融合规则在「实拍/AI 轴」上跟了工具结论，但**记录了分歧与理由**。

## 包装层实测
字幕 6 句（均 8.8 字，底部白字灰描边、字高 3.7%）、文字标注 4 处、BGM 129.2 BPM / D minor；
导出 `subtitles.srt` / `overlays.ass` / `timeline.json`。OCR 把「中缅边境」读成「面边境刻」，
但标了来源与置信度。

## 发现的问题（对 `autoclip` 直接有用）
- 🔴 **切镜误判**：9.3s 处黑底字幕卡 + 淡入转场被切成独立镜头 `shot_004`（8.93–10.73s），
  前 0.4s 纯黑字幕、后半已切下一镜实拍 → 需防「转场中段误切」。
- `VIDEO.md` 4.8KB / `video/timeline.md` 3.0KB vs `breakdown.json` 125KB（约 26 倍），`videomd --check` 通过。
