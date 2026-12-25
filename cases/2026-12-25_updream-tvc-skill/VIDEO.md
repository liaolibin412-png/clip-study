---
videomd: 1
name: douyin-7716488672724538747
description: 《douyin》。 制作方式（推断）：AI 生成视频 82%、代码/模板渲染 10%、静态图 + 推拉动效 8%
source:
  file: douyin_7716488672724538747.mp4
  sha256: 5e2cd33eb29b06033ab67052c058b481fbd749a674a8eb7d96f777c970e54714
  duration: 36.183
  size: 1280x720
  fps: 57.54
  aspect: '16:9'
shots: 38
lang: zh
made_mix:
  ai_video: 0.8199
  code_render: 0.0972
  still_motion: 0.0829
confidence: 0.505
readers:
- tools
open_questions: 40
generator:
  name: rea-video
  version: 0.1.0
---

# douyin_7716488672724538747.mp4

**结论**（推断）：混合制作：AI 生成视频 82% + 代码/模板渲染 10% + 静态图 + 推拉动效 8%（其中 69% 时长实拍还是 AI 待确认：平台转码抹掉了噪声证据，需开 VLM 或让 agent 看图复核）；叠加层：动态贴纸/GIF、图形贴片（代码/剪辑软件合成）；声音：BGM 123.0BPM（待确认，倾向现成曲库配乐） + 可能的音效 13 处（信号候选，待确认）；剪辑包装：贴纸/动图 4 处、可能有 3 个音效卡在文字/贴纸出现上（待确认）
**制作方式**（推断，按时长）：AI 生成视频 82%、代码/模板渲染 10%、静态图 + 推拉动效 8%
**复刻**：AI 视频 32 镜 → 8 个生成单元、8 次 MiniMax H3 / H3 Max 调用；代码渲染/录屏 2 镜 → 1 个代码工程（2 段）；静图推拉/静帧 4 镜 → 本地重建

## 下一步

- 没开 VLM：能看图就先复核，`rea-video review <本目录>` → 填 `review_answers.json` → `rea-video apply-review <本目录>`
- 复刻：生成、拼接和验收由 Capsule Cinema 负责。`rea-video remake <本目录>` 会交给它，能自动做的先做掉，其余原片占位；`remake/status.md` 逐镜写了还要做什么。拿到新镜头写进 `remake/mine.json` 再跑一次
- 代码渲染镜头建议让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按 `video/rhythm.md` 的节奏和关键帧写代码重做，可以参考 HyperFrames、Remotion；`rea-video code-remake <本目录>` 只出粒子 / 数据可视化这类画面的快速草稿
- AI 类镜头：提示词在 `video/remake.md` 的「生成单元」；要自动生成用 Capsule Cinema：`scripts/remake_reference.py prepare <本目录>`，再 `run <jobs.json> --dry-run`，会计费，先问用户

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL…
- 镜头 #1（0.0–0.8s）：AI 生成视频 只有 50% 置信，次选 3D 渲染
- 镜头 #3（1.7–2.5s）：AI 生成视频 只有 49% 置信，次选 实拍
- 镜头 #4（2.5–4.2s）：AI 生成视频 只有 39% 置信，次选 实拍
- 镜头 #5（4.2–4.5s）：AI 生成视频 只有 46% 置信，次选 实拍
- 镜头 #6（4.5–5.5s）：静态图 + 推拉动效 只有 50% 置信，次选 AI 生成视频
- 镜头 #6（4.5–5.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #7（5.5–5.8s）：AI 生成视频 只有 35% 置信，次选 3D 渲染
- 另有 32 处，见 `video/timeline.md` 里带 `flag` 的行

## 地图

先读本页；要细节时只打开需要的文件。每行是 `路径 | 约 token | 里面有什么 · 什么时候读`，路径相对本目录。

```videomd-map
video/timeline.md | 1851 | 时间线：一行一个镜头 · 想知道某段讲什么、哪镜要复核、某镜怎么做
video/content.md | 72 | 内容与结构 · 要讲什么、叙事线、结构时间轴、台词
video/cast.md | 56 | 角色、场景与道具 · 做角色参考图、写首帧提示词
video/sound.md | 670 | 声音 · 人声、BGM、音效、节拍和来源
video/rhythm.md | 1300 | 节奏与关键帧 · 切点和转场的时间、镜头长度、画面变化曲线、每镜关键帧
video/packaging.md | 269 | 剪辑包装 · 字幕、花字、贴纸、画中画的时间和样式
video/remake.md | 7966 | 复刻方案 · 生成单元、拍摄场次、代码合成、要准备的真实素材、表演与情绪
video/shots/*.md | 434 | 逐镜细节，token 是每个文件的平均值 · 核实某一镜：看得到的、推断和依据、提示词、帧图
breakdown.json | 96899 | 完整原始数据 · 程序读取；模型一般不用打开
shots/ | - | 每镜的联系表和首尾帧 · 看图核实
storyboard.jpg | - | 全片故事板 · 一眼看全片
sfx/ | - | 每处音效的试听片段 · 找同款音效
packaging/ | - | 字幕文件、包装时间轴、贴纸截图 · 复刻字幕和包装
frames/ | - | 画面场景：每场景原尺寸帧、画上去那一层的抠图和采样点、测量值 · 复刻代码渲染画面
audio.png | - | 声音波形和节拍图 · 看节奏
```

## 读法

- 每行一个镜头：`#编号 起-止(秒) | 键 值 | …`。键后带 `~` 的是工具推断，不带的是画面里看得到或直接测得的。
- `story` 在叙事里的作用和讲的点 · `seen` 画面里看到的 · `act` 表演（情绪、强度、表情）· `camera` 运镜 · `overlay` 叠加层 · `made~` 制作方式（推断）· `material~` 素材来源（推断）· `remake` 复刻路线 · `flag` 需要复核
- 某一镜的全部细节在 `video/shots/编号.md`（如 `video/shots/07.md`）。
- 「看到的」可以对着截图核实；「推断」是工具和看图模型的判断，依据写在每镜文件的「判断依据」里，两者对不上时以截图为准。
