---
videomd: 1
name: douyin-7722689953997540651
description: 《douyin》。 制作方式（推断）：AI 生成视频 40%（待确认）、3D 渲染 40%、代码/模板渲染 19%
source:
  file: douyin_7722689953997540651.mp4
  sha256: 1d6434bbf91dd07982a46d876ee21d01d48a1fe703b3b9aa35631f46e3da70cb
  duration: 33.0
  size: 1280x720
  fps: 25.0
  aspect: '16:9'
shots: 25
lang: zh
made_mix:
  ai_video: 0.4036
  cg_3d: 0.4024
  code_render: 0.1939
confidence: 0.45
readers:
- tools
open_questions: 25
generator:
  name: rea-video
  version: 0.1.0
---

# douyin_7722689953997540651.mp4

**结论**（推断）：混合制作：AI 生成视频 40% + 3D 渲染 40% + 代码/模板渲染 19%（其中 40% 时长实拍还是 AI 待确认：平台转码抹掉了噪声证据，需开 VLM 或让 agent 看图复核）；叠加层：花字、文字标注、图形贴片、字幕、标题（代码/剪辑软件合成）；声音：可能的音效 18 处（信号候选，待确认）；剪辑包装：花字 1 处、文字标注 17 处、可能有 6 个音效卡在文字/贴纸出现上（待确认）
**制作方式**（推断，按时长）：AI 生成视频 40%（待确认）、3D 渲染 40%、代码/模板渲染 19%
**复刻**：3D 渲染 10 镜 + AI 视频 12 镜 → 6 个生成单元、6 次 MiniMax H3 / H3 Max 调用；代码渲染/录屏 3 镜 → 1 个代码工程（3 段）

## 下一步

- 没开 VLM：能看图就先复核，`rea-video review <本目录>` → 填 `review_answers.json` → `rea-video apply-review <本目录>`
- 复刻：生成、拼接和验收由 Capsule Cinema 负责。`rea-video remake <本目录>` 会交给它，能自动做的先做掉，其余原片占位；`remake/status.md` 逐镜写了还要做什么。拿到新镜头写进 `remake/mine.json` 再跑一次
- 代码渲染镜头建议让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按 `video/rhythm.md` 的节奏和关键帧写代码重做，可以参考 HyperFrames、Remotion；`rea-video code-remake <本目录>` 只出粒子 / 数据可视化这类画面的快速草稿
- AI 类镜头：提示词在 `video/remake.md` 的「生成单元」；要自动生成用 Capsule Cinema：`scripts/remake_reference.py prepare <本目录>`，再 `run <jobs.json> --dry-run`，会计费，先问用户

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL…
- 镜头 #1（0.0–2.4s）：3D 渲染 只有 43% 置信，次选 AI 生成视频
- 镜头 #2（2.4–3.5s）：3D 渲染 只有 45% 置信，次选 AI 生成视频
- 镜头 #3（3.5–4.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #4（4.9–6.3s）：3D 渲染 只有 58% 置信，次选 代码/模板渲染
- 镜头 #5（6.3–7.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（7.4–8.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #7（8.2–9.1s）：3D 渲染 只有 31% 置信，次选 AI 生成视频
- 另有 17 处，见 `video/timeline.md` 里带 `flag` 的行

## 地图

先读本页；要细节时只打开需要的文件。每行是 `路径 | 约 token | 里面有什么 · 什么时候读`，路径相对本目录。

```videomd-map
video/timeline.md | 1393 | 时间线：一行一个镜头 · 想知道某段讲什么、哪镜要复核、某镜怎么做
video/content.md | 72 | 内容与结构 · 要讲什么、叙事线、结构时间轴、台词
video/cast.md | 52 | 角色、场景与道具 · 做角色参考图、写首帧提示词
video/sound.md | 524 | 声音 · 人声、BGM、音效、节拍和来源
video/rhythm.md | 914 | 节奏与关键帧 · 切点和转场的时间、镜头长度、画面变化曲线、每镜关键帧
video/packaging.md | 792 | 剪辑包装 · 字幕、花字、贴纸、画中画的时间和样式
video/remake.md | 6994 | 复刻方案 · 生成单元、拍摄场次、代码合成、要准备的真实素材、表演与情绪
video/shots/*.md | 479 | 逐镜细节，token 是每个文件的平均值 · 核实某一镜：看得到的、推断和依据、提示词、帧图
breakdown.json | 98948 | 完整原始数据 · 程序读取；模型一般不用打开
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
