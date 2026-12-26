---
videomd: 1
name: douyin-7716580605269441946
description: 《douyin》。 制作方式（推断）：AI 生成视频 77%、代码/模板渲染 23%
source:
  file: douyin_7716580605269441946.mp4
  sha256: 95a8aa62a9b94bd02ccecd66f2f4e2d98e59aaca8b70163e50b4cf7fdc7c0e75
  duration: 44.367
  size: 720x1280
  fps: 58.039
  aspect: '9:16'
shots: 11
lang: zh
made_mix:
  ai_video: 0.7701
  code_render: 0.2299
confidence: 0.803
readers:
- tools
- agent
open_questions: 3
generator:
  name: rea-video
  version: 0.1.0
---

# douyin_7716580605269441946.mp4

**结论**（推断）：混合制作：AI 生成视频 77% + 代码/模板渲染 23%（其中 37% 时长有影视片段线索（黑边版式），可能是影视解说或混剪，需看图确认）；叠加层：字幕、标题（代码/剪辑软件合成）；声音：人声 + BGM 84.7BPM（待确认，倾向现成曲库配乐） + 音效 8 处；剪辑包装：字幕 27 句、标题 4 处、文字标注 14 处、4 个音效卡在文字/贴纸出现上
**制作方式**（推断，按时长）：AI 生成视频 77%、代码/模板渲染 23%
**复刻**：AI 视频 5 镜 → 5 个生成单元、5 次 MiniMax H3 / H3 Max 调用；代码渲染/录屏 6 镜 → 1 个代码工程（2 段）

## 下一步

- 复刻：生成、拼接和验收由 Capsule Cinema 负责。`rea-video remake <本目录>` 会交给它，能自动做的先做掉，其余原片占位；`remake/status.md` 逐镜写了还要做什么。拿到新镜头写进 `remake/mine.json` 再跑一次
- 代码渲染镜头建议让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按 `video/rhythm.md` 的节奏和关键帧写代码重做，可以参考 HyperFrames、Remotion；`rea-video code-remake <本目录>` 只出粒子 / 数据可视化这类画面的快速草稿
- AI 类镜头：提示词在 `video/remake.md` 的「生成单元」；要自动生成用 Capsule Cinema：`scripts/remake_reference.py prepare <本目录>`，再 `run <jobs.json> --dry-run`，会计费，先问用户

## 不确定点

- 镜头 #9（38.2–39.1s）：嵌入视频片段 是真实素材还是生成的，待确认
- 声音没有 AI 听过（复核只看了画面）：人声是真人还是 TTS 是按波形推断的；音效是从单独分离出的音效轨里找的，类型是按声音特征估的。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（52%），确认方法见「声音」

## 地图

先读本页；要细节时只打开需要的文件。每行是 `路径 | 约 token | 里面有什么 · 什么时候读`，路径相对本目录。

```videomd-map
video/timeline.md | 649 | 时间线：一行一个镜头 · 想知道某段讲什么、哪镜要复核、某镜怎么做
video/content.md | 72 | 内容与结构 · 要讲什么、叙事线、结构时间轴、台词
video/cast.md | 48 | 角色、场景与道具 · 做角色参考图、写首帧提示词
video/sound.md | 717 | 声音 · 人声、BGM、音效、节拍和来源
video/rhythm.md | 743 | 节奏与关键帧 · 切点和转场的时间、镜头长度、画面变化曲线、每镜关键帧
video/packaging.md | 1900 | 剪辑包装 · 字幕、花字、贴纸、画中画的时间和样式
video/remake.md | 5831 | 复刻方案 · 生成单元、拍摄场次、代码合成、要准备的真实素材、表演与情绪
video/shots/*.md | 695 | 逐镜细节，token 是每个文件的平均值 · 核实某一镜：看得到的、推断和依据、提示词、帧图
breakdown.json | 123005 | 完整原始数据 · 程序读取；模型一般不用打开
shots/ | - | 每镜的联系表和首尾帧 · 看图核实
storyboard.jpg | - | 全片故事板 · 一眼看全片
stems/ | - | 人声、配乐、音效分轨 · 听声音、复刻配音配乐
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
