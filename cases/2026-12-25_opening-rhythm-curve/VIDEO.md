---
videomd: 1
name: douyin-7719495712387435816
description: 《douyin》。 制作方式（推断）：代码/模板渲染 53%、3D 渲染 29%、AI 生成视频 17%（待确认）、实拍 1%（待确认）
source:
  file: douyin_7719495712387435816.mp4
  sha256: 93655752cb47c6292959e83c18d6960b8e89f9eb41d911c493ee00007d2e9948
  duration: 80.367
  size: 1280x720
  fps: 30.0
  aspect: '16:9'
shots: 47
lang: zh
made_mix:
  code_render: 0.5346
  cg_3d: 0.2899
  ai_video: 0.1667
  live_action: 0.0087
confidence: 0.544
readers:
- tools
open_questions: 44
generator:
  name: rea-video
  version: 0.1.0
---

# douyin_7719495712387435816.mp4

**结论**（推断）：混合制作：代码/模板渲染 53% + 3D 渲染 29% + AI 生成视频 17% + 实拍 1%；叠加层：动态贴纸/GIF、图形贴片（代码/剪辑软件合成）；用到真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（0.7s）；声音：人声 + 可能的音效 21 处（信号候选，待确认）；剪辑包装：贴纸/动图 2 处、可能有 1 个音效卡在文字/贴纸出现上（待确认）
**制作方式**（推断，按时长）：代码/模板渲染 53%、3D 渲染 29%、AI 生成视频 17%（待确认）、实拍 1%（待确认）
**复刻**：AI 视频 15 镜 + 3D 渲染 13 镜 → 8 个生成单元、8 次 MiniMax H3 / H3 Max 调用；实拍 2 镜 → 2 个场景、2 个机位；代码渲染/录屏 17 镜 → 1 个代码工程（11 段）
**要拿到的真实素材**：2 个镜头（1% 时长），清单见 `video/remake.md`

## 下一步

- 没开 VLM：能看图就先复核，`rea-video review <本目录>` → 填 `review_answers.json` → `rea-video apply-review <本目录>`
- 复刻：生成、拼接和验收由 Capsule Cinema 负责。`rea-video remake <本目录>` 会交给它，能自动做的先做掉，其余原片占位；`remake/status.md` 逐镜写了还要做什么。拿到新镜头写进 `remake/mine.json` 再跑一次
- 代码渲染镜头建议让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按 `video/rhythm.md` 的节奏和关键帧写代码重做，可以参考 HyperFrames、Remotion；`rea-video code-remake <本目录>` 只出粒子 / 数据可视化这类画面的快速草稿
- AI 类镜头：提示词在 `video/remake.md` 的「生成单元」；要自动生成用 Capsule Cinema：`scripts/remake_reference.py prepare <本目录>`，再 `run <jobs.json> --dry-run`，会计费，先问用户

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL…
- 镜头 #1（0.0–0.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #2（0.4–1.1s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #3（1.1–1.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #4（1.9–2.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（3.9–7.0s）：代码/模板渲染 只有 60% 置信，次选 3D 渲染
- 镜头 #6（3.9–7.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #7（7.0–7.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 另有 36 处，见 `video/timeline.md` 里带 `flag` 的行

## 地图

先读本页；要细节时只打开需要的文件。每行是 `路径 | 约 token | 里面有什么 · 什么时候读`，路径相对本目录。

```videomd-map
video/timeline.md | 2387 | 时间线：一行一个镜头 · 想知道某段讲什么、哪镜要复核、某镜怎么做
video/content.md | 72 | 内容与结构 · 要讲什么、叙事线、结构时间轴、台词
video/cast.md | 56 | 角色、场景与道具 · 做角色参考图、写首帧提示词
video/sound.md | 601 | 声音 · 人声、BGM、音效、节拍和来源
video/rhythm.md | 1898 | 节奏与关键帧 · 切点和转场的时间、镜头长度、画面变化曲线、每镜关键帧
video/look.md | 496 | 拍法、打光与剪辑 · 有实拍镜头时：景别、机位、布光、器材
video/packaging.md | 221 | 剪辑包装 · 字幕、花字、贴纸、画中画的时间和样式
video/remake.md | 13907 | 复刻方案 · 生成单元、拍摄场次、代码合成、要准备的真实素材、表演与情绪
video/shots/*.md | 459 | 逐镜细节，token 是每个文件的平均值 · 核实某一镜：看得到的、推断和依据、提示词、帧图
breakdown.json | 134841 | 完整原始数据 · 程序读取；模型一般不用打开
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
