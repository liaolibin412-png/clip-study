# 这条视频是怎么做的：douyin_7708738518041791782.mp4

**怎么做的**：混合制作：代码/模板渲染 49% + AI 生成视频 31% + 3D 渲染 10% + 实拍 9%（其中 39% 时长实拍还是 AI 证据不足，待确认）

- 1:06 · 横屏 16:9 · 42 个镜头，平均 1.6 秒一个
- 判断可靠度 56%，依据：工具测量 + AI 助手看图复核 8 镜
- ⚠️ 有 40 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | 代码/模板渲染 11 镜（49%）、AI 生成视频 15 镜（31%），待确认、3D 渲染 11 镜（10%）、实拍 5 镜（9%），待确认；含真实素材 5 镜（9%） | 分 5 个场景拍；AI 分 9 次生成；录屏 / 代码做动效 |
| **后期包装** | 字幕 12 句（底部，最多 2 行）：白字、白描边、字高 5.4%；入场：直接出现×6；花字 1 处（青色字、粗描边）：「TENERIFE_Cinem」；文字标注 15 处（其中 2 个跟着物体移动）：「抖音」、「Q小柒教剪辑」、「抖音」、「长镜头」、「(铺开整个场景、舒缓节奏)」、「排音」等；贴纸/动图 动态贴纸/GIF 2 处；可能的音效卡点（信号候选，待确认）：文字标注出现 8 处、字幕出现 3 处、切镜 3 处、贴纸出现 1 处；按台词定位 4 处（换文案时跟着这句话走，不按原秒数放）：文字标注「抖音」 → 「抖音号：60747245893 Q小」开始后 19.0s，对上「抖音」、动态贴纸/GIF → 「如果你还没有建立剪辑思维」开始后 0.1s、动态贴纸/GIF → 「抖音号：60747245893 Q小」开始后 32.2s等；常驻图层 1 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–63.6s（3 段） | 导出 `packaging/subtitles.srt` 对齐时间轴 |
| **声音配置** | 人声（TTS 配音）、背景音乐（134 BPM、待确认）、音效 32 处 | 人声：TTS 配音；配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 1.6s | — | 平滑运镜 | 代码/模板渲染 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:01.6 · 0.7s | — | 平滑运镜 | 代码/模板渲染 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:02.3 · 0.8s | — | 固定（主体在动） | AI 生成视频 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:03.2 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:04.0 · 0.4s | — | 平滑运镜 | 实拍 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:04.3 · 0.5s | — | 平滑运镜 | 3D 渲染 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:04.8 · 0.5s | — | 平滑运镜 | 3D 渲染 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:05.3 · 6.9s | — | 固定 | 代码/模板渲染 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:12.2 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:12.7 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:13.8 · 10.7s | — | 固定 | 代码/模板渲染 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:24.4 · 6.7s | — | 固定 | AI 生成视频 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:31.1 · 0.9s | — | 整图推拉/平移 | 实拍 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:32.0 · 0.6s | — | 固定（主体在动） | 3D 渲染 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:32.5 · 0.5s | — | 平滑运镜 | 代码/模板渲染 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:33.1 · 4.0s | — | 平滑运镜 | 实拍 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:37.1 · 0.8s | — | 平滑运镜 | 3D 渲染 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:37.9 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:38.4 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:39.1 · 0.8s | — | 手持晃动 | 3D 渲染 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:39.9 · 0.9s | — | 平滑运镜 | 3D 渲染 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:40.7 · 0.5s | — | 平滑运镜 | 3D 渲染 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:41.3 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:41.7 · 0.6s | — | 手持晃动 | 实拍 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:42.3 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:43.3 · 2.1s | — | 固定 | 代码/模板渲染 |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:45.5 · 3.0s | — | 固定 | AI 生成视频 |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:48.5 · 1.9s | — | 固定（主体在动） | AI 生成视频 |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:50.3 · 0.7s | — | 固定 | 代码/模板渲染 |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:51.0 · 0.9s | — | 固定 | AI 生成视频 |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:51.9 · 1.8s | — | 固定 | 代码/模板渲染 |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:53.8 · 1.4s | — | 固定 | 3D 渲染 |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:55.1 · 3.3s | — | 固定 | 代码/模板渲染 |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:58.4 · 1.8s | — | 平滑运镜 | AI 生成视频 |
| 35 | ![#35](shots/shot_035_first.jpg) | 1:00.2 · 0.4s | — | 平滑运镜 | 3D 渲染 |
| 36 | ![#36](shots/shot_036_first.jpg) | 1:00.6 · 0.4s | — | 平滑运镜 | 实拍 |
| 37 | ![#37](shots/shot_037_first.jpg) | 1:00.9 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 38 | ![#38](shots/shot_038_first.jpg) | 1:01.3 · 0.4s | — | 固定 | 3D 渲染 |
| 39 | ![#39](shots/shot_039_first.jpg) | 1:01.7 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 40 | ![#40](shots/shot_040_first.jpg) | 1:02.0 · 0.3s | — | 平滑运镜 | 3D 渲染 |
| 41 | ![#41](shots/shot_041_first.jpg) | 1:02.3 · 1.3s | — | 固定 | 代码/模板渲染 |
| 42 | ![#42](shots/shot_042_first.jpg) | 1:03.7 · 3.0s | — | 平滑运镜 | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）；人脸检测器在这些镜头看到脸（真人或角色）：#3、#33、#34

## 拍法与打光

- 取景：景别 中景 80%、近景 20%；主体是画面清晰区域（没有人脸，景别为估算）
- 机位：移动机位（稳定器/手持平移） 76%、固定机位（三脚架/支架/放在桌上） 14%、手持 10%；常见运镜 推
- 打光：正面柔光（平光）。主光 正面（光从镜头方向来，主体两侧亮度接近），与主体同高；光比 约 1.3:1（相差 0.3 档）；柔光（明暗过渡宽）；色温偏暖（约 3000–4000K）；背景略虚
- 调色：自然（接近原色）；饱和度正常、对比正常、黑位正常、整体中性

<details class="ref"><summary>逐项测量与看图结果（5 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 中景 | 测量 |
| 机位 | 拍摄方式 | 移动机位（稳定器/手持平移） | 测量 |
| 打光 | 软硬 | 柔光（明暗过渡宽） | 测量 |
| 打光 | 色温 | 偏暖（约 3000–4000K） | 测量 |
| 调色 | 调色风格 | 自然（接近原色） | 测量 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 字幕 12 句（底部，最多 2 行）：白字、白描边、字高 5.4%；入场：直接出现×6
- 花字 1 处（青色字、粗描边）：「TENERIFE_Cinem」
- 文字标注 15 处（其中 2 个跟着物体移动）：「抖音」、「Q小柒教剪辑」、「抖音」、「长镜头」、「(铺开整个场景、舒缓节奏)」、「排音」等
- 贴纸/动图 动态贴纸/GIF 2 处
- 可能的音效卡点（信号候选，待确认）：文字标注出现 8 处、字幕出现 3 处、切镜 3 处、贴纸出现 1 处
- 按台词定位 4 处（换文案时跟着这句话走，不按原秒数放）：文字标注「抖音」 → 「抖音号：60747245893 Q小」开始后 19.0s，对上「抖音」、动态贴纸/GIF → 「如果你还没有建立剪辑思维」开始后 0.1s、动态贴纸/GIF → 「抖音号：60747245893 Q小」开始后 32.2s等
- 常驻图层 1 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–63.6s（3 段）

<details class="ref"><summary>文字时间轴（28 条）</summary>

| 时间 | 类型 | 文字 | 样式 | 入场 / 出场 | 音效 |
|---|---|---|---|---|---|
| 0.00–5.00s | 文字标注 | 抖音 | 白字、字高 8.6%（约 62px） | 直接消失 | — |
| 0.10–1.10s | 字幕 | 今天我们学习的是 | 白字、黑描边、字高 6.3%（约 46px） | 直接出现 / 直接消失 | — |
| 2.30–4.00s | 字幕 | 如果你还没有建立剪辑思维 | 白字、黑描边、字高 6.5%（约 47px） | 直接出现 | ding |
| 3.00–3.10s | 文字标注 | Q小柒教剪辑 | 橙字、白描边、粗体、字高 4.4%（约 32px） | 直接出现 / 直接消失 | — |
| 4.00–5.30s | 字幕 | 一定要收藏好这个 | 白字、黑描边、字高 6.7%（约 48px） | 直接出现 / 直接消失 | — |
| 5.00–63.60s | 字幕 | 抖音号：60747245893 ⏎ Q小柒教剪辑 | 白字、黑描边、字高 4.5%（约 32px） | 直接出现 / 缩小消失 | — |
| 10.00–12.30s | 字幕 | Q小柒教剪辑 | 白字、字高 5.4%（约 39px） | 直接消失 | — |
| 24.00–29.60s | 文字标注 | 抖音 | 白字、字高 7.6%（约 55px） | （中途有弹跳/变色） | whoosh |
| 24.50–27.10s | 字幕 | Q小柒教剪辑 | 黑字、白描边、字高 5.4%（约 39px） | — | — |
| 27.50–31.10s | 文字标注·跟随物体 | 长镜头 | 黑字、白描边、字高 20.4%（约 147px） | 弹出 / 直接消失 | — |
| 28.90–31.10s | 文字标注 | (铺开整个场景、舒缓节奏) | 白字、字高 9.6%（约 69px） | 直接出现 / 直接消失 | — |
| 30.00–30.10s | 文字标注 | 排音 | 白字、黑底框、字高 8.6%（约 62px） | 直接出现 / 直接消失 | ding |
| 30.50–63.60s | 文字标注 | 抖音 | 白字、字高 7.8%（约 57px） | 直接消失 | — |
| 30.50–31.10s | 字幕 | Q小柒教剪辑 | 黑字、白描边、字高 5.4%（约 39px） | 直接消失 | — |
| 41.00–42.60s | 字幕 | Q小柒教剪辑 | 棕字、白描边、字高 5.0%（约 36px） | 直接出现 | — |
| 46.00–48.50s | 字幕 | Q小柒教剪辑 | 黑字、白描边、字高 5.4%（约 39px） | 直接消失 | — |
| 46.50–48.50s | 文字标注 | 多短 | 白字、字高 24.2%（约 174px） | 直接出现 / 直接消失 | ding |
| 47.00–48.10s | 文字标注 | 豆一长 | 白字、字高 29.4%（约 212px） | 直接出现 / 直接消失 | — |
| 49.50–51.00s | 字幕 | Q小柒教剪辑 | 橙字、白描边、灰底框、粗体、字高 5.3%（约 38px） | 直接出现 / 直接消失 | — |
| 53.00–53.80s | 字幕 | 小柒教剪辑 | 白字、灰底框、字高 5.4%（约 39px） | 直接消失 | ding、ding |
| 54.00–55.10s | 文字标注 | TENERIFE_Cinematic travel film_1080p.mp4 | 青字、青描边、字高 3.6%（约 26px） | 直接出现 / 直接消失 | hit、pop |
| 54.00–55.10s | 花字 | TENERIFE_Cinematic | 青字、青描边、字高 3.5%（约 25px） | 直接出现 / 直接消失 | — |
| 54.00–55.10s | 文字标注 | TEN | 灰字、绿描边、字高 2.9%（约 21px） | 淡入 / 直接消失 | — |
| 54.50–55.10s | 文字标注 | TEN TEN TEN TEI TEN | 白字、绿描边、青底框、字高 3.4%（约 24px） | 直接出现 / 直接消失 | ding |
| 54.50–55.10s | 文字标注·跟随物体 | TENERIFE Cinematic | 青字、青描边、字高 3.1%（约 22px） | 逐字 / 直接消失 | — |
| 54.50–55.10s | 文字标注 | Ciné | 青字、青描边、字高 2.9%（约 21px） | 直接出现 / 直接消失 | — |
| 60.00–60.70s | 字幕 | Q小柒教剪辑 | 灰字、白描边、字高 4.6%（约 33px） | 淡出 | — |
| 61.30–62.10s | 文字标注 | 画面自带呼吸感 | 白字、黑描边、字高 6.4%（约 46px） | 直接出现 / 滑出 | pop、pop |

</details>

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 2.40–3.90s | 动态贴纸/GIF | x25% y64% 宽10% 高27% | 在动 | 中（跨切镜不变） | ![sticker_01](packaging/sticker_01.jpg) |
| 37.20–38.30s | 动态贴纸/GIF | x20% y18% 宽10% 高27% | 在动 | 中（跨切镜不变） | ![sticker_02](packaging/sticker_02.jpg) |
- 另有 1 处画面里突然出现的东西没算作贴纸（3D/动画/版式画面里元素本来就会出现）

| 时间 | 元素 | 跟哪句台词 |
|---|---|---|
| 2.40s | 动态贴纸/GIF | 「如果你还没有建立剪辑思维」开始后 0.1s |
| 24.00s | 文字标注「抖音」 | 「抖音号：60747245893 Q小」开始后 19.0s，对上「抖音」 |
| 37.20s | 动态贴纸/GIF | 「抖音号：60747245893 Q小」开始后 32.2s |
| 54.00s | 花字「TENERIFE_Cinem」 | 「抖音号：60747245893 Q小」开始后 49.0s |

- 复刻：字幕文件 `packaging/subtitles.srt` 可直接导入剪辑软件换成自己的话；带样式的字幕/花字版本在 `packaging/overlays.ass`；贴纸和动图去素材库找同款

## 声音

**人声**

- 偏女声
- 来源：TTS 配音
- 复刻：TTS 配音：剪映「文本朗读」或其他配音工具，选相近的音色和语速

**配乐**

- 节奏：134 BPM；F major；片尾提前结束
- 来源：待确认
- 复刻：原曲倾向现成曲库配乐：按 BPM/情绪/调性在曲库检索同类曲，或用 AI 生成相近风格的免版权曲

**音效**（32 处）

<details class="ref"><summary>全部 32 处音效</summary>

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 2.35s | [试听](sfx/sfx_01.wav) | ding | 动态贴纸/GIF出现 | 字幕「如果你还没有建立剪辑思维」出现 |
| 5.98s | [试听](sfx/sfx_02.wav) | pop | — | — |
| 6.75s | [试听](sfx/sfx_03.wav) | whoosh | — | — |
| 6.98s | [试听](sfx/sfx_04.wav) | whoosh | 文字标注「两短一卡1名短一卡1」出现 | — |
| 7.28s | [试听](sfx/sfx_05.wav) | hit | 文字标注「两短一长（多短一长）」出现 | — |
| 10.55s | [试听](sfx/sfx_06.wav) | whoosh | 文字标注「拉长时长」出现 | — |
| 14.47s | [试听](sfx/sfx_07.wav) | whoosh | — | — |
| 19.03s | [试听](sfx/sfx_08.wav) | ding | 文字标注「短镜头」出现 | — |
| 19.61s | [试听](sfx/sfx_09.wav) | whoosh | 文字标注「近景」出现 | — |
| 20.05s | [试听](sfx/sfx_10.wav) | ding | 文字标注「特写、」出现 | — |
| 22.73s | [试听](sfx/sfx_11.wav) | ding | 文字标注「(快速抛出细节、收紧节奏)」出现 | — |
| 24.08s | [试听](sfx/sfx_12.wav) | whoosh | 文字标注「抖音」出现 | 文字标注「抖音」出现 |
| 29.99s | [试听](sfx/sfx_13.wav) | ding | 文字标注「排音」出现 | 文字标注「排音」出现 |
| 37.21s | [试听](sfx/sfx_14.wav) | whoosh | 动态贴纸/GIF出现 | 动态贴纸/GIF出现 |
| 43.42s | [试听](sfx/sfx_15.wav) | ding | 文字标注「各类短视频」出现 | 切镜 |
| 46.45s | [试听](sfx/sfx_16.wav) | ding | 文字标注「多短」出现 | 文字标注「多短」出现 |
| 50.54s | [试听](sfx/sfx_17.wav) | ding | 文字标注「抖」出现 | — |
| 50.76s | [试听](sfx/sfx_18.wav) | hit | — | — |
| 51.04s | [试听](sfx/sfx_19.wav) | whoosh | — | 切镜 |
| 52.83s | [试听](sfx/sfx_20.wav) | ding | — | 字幕「小柒教剪辑」出现 |
| 52.95s | [试听](sfx/sfx_21.wav) | ding | — | 字幕「小柒教剪辑」出现 |
| 53.92s | [试听](sfx/sfx_22.wav) | hit | — | 文字标注「TENERIFE_Cinemat」出现 |
| 54.15s | [试听](sfx/sfx_23.wav) | pop | — | 文字标注「TENERIFE_Cinemat」出现 |
| 54.59s | [试听](sfx/sfx_24.wav) | ding | 文字标注「TEN TEN TEN TEI 」出现 | 文字标注「TEN TEN TEN TEI 」出现 |
| 55.19s | [试听](sfx/sfx_25.wav) | hit | — | 切镜 |
| 55.51s | [试听](sfx/sfx_26.wav) | whoosh | 文字标注「小」出现 | — |
| 55.70s | [试听](sfx/sfx_27.wav) | ding | 文字标注「大」出现 | — |
| 57.61s | [试听](sfx/sfx_28.wav) | ding | 文字标注「视听节奏」出现 | — |
| 61.15s | [试听](sfx/sfx_29.wav) | pop | — | 文字标注「画面自带呼吸感」出现 |
| 61.28s | [试听](sfx/sfx_30.wav) | pop | — | 文字标注「画面自带呼吸感」出现 |
| 64.70s | [试听](sfx/sfx_31.wav) | ding | — | — |
| 64.92s | [试听](sfx/sfx_32.wav) | ding | — | — |

</details>

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -17.1 dBFS，峰值 0.0 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 4.5dB，镜头内 5.0dB）
- 人声占 34% 时长，基频约 256.4Hz
- 人声来源：TTS 配音（TTS 配音 64%，真人录音 27%，AI 视频原生对白（随画面生成） 9%）
  - 人声和背景声跨切点连续：整条旁白是后期单独配上去的（TTS 或真人配音）
- 速度也可能是 67.1/268.5 BPM；配乐占 31% 时长（18.47–42.93s）；段落变化点 43.5s, 52.0s, 56.0s, 62.0s；7% 的切点落在节拍上（随机约 10%）
- 配乐来源：待确认（现成曲库配乐 60%，AI 生成音乐 20%，现成知名歌曲 20%）
  - 音乐是给画面垫底的配乐：普通视频的配乐大概率来自现成曲库（先验）
  - 人声是说话/旁白而不是唱歌（持续音高占比 0.13）：属于「旁白 + BGM」的普通视频形式
  - 除了视频形式的先验和片尾形状这类弱证据，没有关于这段音乐本身的证据（没听出来源、没有平台音乐信息）：来源待确认，AI 生成的配乐在这里和曲库配乐分不开
  - 确认方法：在抖音/小红书原视频页面看音乐标签：显示歌名 → 现成曲目；显示「@作者创作的原声」→ 作者自己上传（MV 类多为 AI 歌）
  - 确认方法：用汽水音乐/QQ 音乐「听歌识曲」或 ACRCloud 识别：识别得到就是现成歌曲
- 音效来源：音效库/剪辑软件后期添加（音效库/剪辑软件后期添加 57%，AI 视频模型随画面生成（原生音频） 29%，实拍同期声 14%）
  - 3D/动画类视频的卡通音效也常由程序合成或音效库添加（例如 capsule-cinema plush 配方用程序合成）

</details>

## 不确定点

- 镜头 #2（1.6–2.3s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #3（2.3–3.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #4（3.2–4.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #5（4.0–4.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #6（4.3–4.8s）：3D 渲染 只有 59% 置信，次选 代码/模板渲染
- 镜头 #7（4.8–5.3s）：3D 渲染 只有 50% 置信，次选 代码/模板渲染
- 镜头 #9（12.2–12.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #10（12.7–13.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #11（13.8–24.4s）：代码/模板渲染 只有 50% 置信，次选 AI 生成视频
- 镜头 #12（24.4–31.1s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #13（31.1–32.0s）：实拍 只有 34% 置信，次选 静态图 + 推拉动效
- 镜头 #14（32.0–32.5s）：3D 渲染 只有 59% 置信，次选 代码/模板渲染
- 镜头 #15（32.5–33.1s）：代码/模板渲染 只有 59% 置信，次选 3D 渲染
- 镜头 #16（33.1–37.1s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #17（37.1–37.9s）：3D 渲染 只有 46% 置信，次选 AI 生成视频
- 镜头 #18（37.9–38.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #19（38.4–39.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #20（39.1–39.9s）：3D 渲染 只有 43% 置信，次选 实拍
- 镜头 #21（39.9–40.7s）：3D 渲染 只有 43% 置信，次选 AI 生成视频
- 镜头 #22（40.7–41.3s）：3D 渲染 只有 53% 置信，次选 AI 生成视频
- 镜头 #23（41.3–41.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #24（41.7–42.3s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #25（42.3–43.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #26（43.3–45.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #27（45.5–48.5s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #28（48.5–50.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #29（50.3–51.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #30（51.0–51.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #31（51.9–53.8s）：代码/模板渲染 只有 31% 置信，次选 AI 生成视频
- 镜头 #31（51.9–53.8s）：嵌入视频片段、照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #32（53.8–55.1s）：3D 渲染 只有 25% 置信，次选 AI 生成视频
- 镜头 #34（58.4–60.2s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #35（60.2–60.6s）：3D 渲染 只有 31% 置信，次选 AI 生成视频
- 镜头 #36（60.6–60.9s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #37（60.9–61.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #38（61.3–61.7s）：3D 渲染 只有 31% 置信，次选 AI 生成视频
- 镜头 #39（61.7–62.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #40（62.0–62.3s）：3D 渲染 只有 30% 置信，次选 AI 生成视频
- 声音没有 AI 听过（复核只看了画面）：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（60%），确认方法见「声音」

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「动效科普 / 数据动画」。按下面的顺序做，每步要的细节在后面对应的小节里。另有 31% 的时长是「AI 剧情短片」，步骤里一起列了。

1. **写内容**：照分镜表的 42 个镜头逐镜写自己的画面
2. **备素材**：画面里的真实素材（实拍视频素材）要拿到原文件，清单见「要准备的素材」
3. **补提示词**：这次没开看图，生成单元里的镜头描述是空的；先让 agent 看图补写
4. **AI 生成**：9 次生成（共 28 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
5. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
6. **实拍镜头**：5 个镜头要自己拍，机位和布光见下方「拍摄」
7. **动效画面**：让 agent 出一版能改的工程，在它上面换文字和画面，不要从零写；第一版只是起点，和原片差在哪见「代码合成」
8. **配音**：原片是 TTS 配音；自己录或用 TTS 配
9. **剪辑**：按分镜表的顺序和时长剪，原片 42 个镜头、平均 1.6 秒一刀；5 处转场在「剪辑」
10. **字幕和花字**：字幕导入 `packaging/subtitles.srt` 换成自己的话，样式：白字、白描边；花字 1 处、贴纸/动图 2 处；时间和样式在「剪辑包装层」
11. **配乐**：找同速度、同情绪的曲子（来源待确认，约 134 BPM，F 大调）
12. **音效**：32 处，按「声音」里的时间点从音效库找同类的放上
13. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #5（成片 0.37s）
- 布光：正面柔光（平光），主光正面，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 拉：镜头 #5，成片 0.37s，建议拍 2.4s

**S2**：镜头 #13（成片 0.87s）
- 布光：正面柔光（平光），主光正面，偏冷（日光/冷白 LED）
- 机位 近景 · 固定机位（三脚架/支架/放在桌上） · 摇/移：镜头 #13，成片 0.87s，建议拍 2.9s

**S3**：镜头 #16（成片 4.03s）
- 布光：正面柔光（平光），主光正面，偏暖（约 3000–4000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 推：镜头 #16，成片 4.03s，建议拍 6.0s

**S4**：镜头 #24（成片 0.6s）
- 布光：侧前方主光 + 补光（标准布光），主光画面右侧偏前方，中性（约 5000K）
- 机位 中景 · 手持 · 推：镜头 #24，成片 0.6s，建议拍 2.6s

**S5**：镜头 #36（成片 0.37s）
- 布光：正面柔光（平光），主光正面，中性（约 5000K）
- 机位 近景 · 移动机位（稳定器/手持平移） · 推：镜头 #36，成片 0.37s，建议拍 2.4s

器材（按测得的光线推的）：
- 桌面正上方/镜头后方放一盏大柔光灯（或两盏左右对称 45°）
- 白色桌面或白卡反光，阴影会更淡

### AI 生成

**分 9 次生成，共 28 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8、G9 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #3、#4 | 2.3–4.0s | 生成 4s，剪到 1.6s | 参考图 |
| G2 | #6、#7、#9、#10 | 4.3–5.3s、12.2–13.8s | 生成 4s，剪到 2.5s | 参考图 |
| G3 | #12 | 24.4–31.1s | 6.7s | 参考图 |
| G4 | #14 | 32.0–32.5s | 生成 4s，剪到 0.6s | 参考图 |
| G5 | #17–#20 | 37.1–39.9s | 生成 4s，剪到 2.8s | 参考图 |
| G6 | #21–#23 | 39.9–41.7s | 生成 4s，剪到 1.8s | 参考图 |
| G7 | #25、#27、#28、#30 | 42.3–43.3s、45.5–50.3s、51.0–51.9s | 6.9s | 参考图 |
| G8 | #32、#34、#35 | 53.8–55.1s、58.4–60.6s | 3.5s | 参考图 |
| G9 | #37–#40 | 60.9–62.3s | 生成 4s，剪到 1.4s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播建议单独 TTS 再混进去，方便改文案和卡时间
- 包装层：生成镜头上的文字标注、字幕、贴纸、花字属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（26 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #3 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_003_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot003.png` |
| #4 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_004_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot004.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #7 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
| #9 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #10 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #14 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_014_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot014.png` |
| #17 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_017_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot017.png` |
| #18 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_018_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot018.png` |
| #19 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_019_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot019.png` |
| #20 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_020_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot020.png` |
| #21 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_021_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot021.png` |
| #22 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_022_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot022.png` |
| #23 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_023_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot023.png` |
| #25 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_025_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot025.png` |
| #27 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_027_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot027.png` |
| #28 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_028_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot028.png` |
| #30 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_030_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot030.png` |
| #32 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_032_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot032.png` |
| #34 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_034_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot034.png` |
| #35 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_035_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot035.png` |
| #37 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_037_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot037.png` |
| #38 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_038_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot038.png` |
| #39 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_039_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot039.png` |
| #40 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_040_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot040.png` |

- **#3 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面上部右侧
- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中，镜头摇/移
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧，镜头拉
- **#7 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中，镜头推
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧，镜头推
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部左侧
- **#14 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#17 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头拉
- **#18 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#19 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#20 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#21 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧，镜头推
- **#22 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#23 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头推
- **#25 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧，镜头拉
- **#27 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#28 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中
- **#30 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头拉
- **#32 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#34 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧，镜头拉
- **#35 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部左侧，镜头摇/移
- **#37 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#38 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#39 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中，镜头推
- **#40 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推

</details>

<details><summary>G1 · 镜头 #3、#4 · 1.6s</summary>

- 参考图：原片镜头 #3、#4 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.833, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #6、#7、#9、#10 · 2.5s</summary>

- 参考图：原片镜头 #6、#7、#9、#10 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.467, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.967, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.467, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #12 · 6.7s</summary>

- 参考图：原片镜头 #12 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #14 · 0.6s</summary>

- 参考图：原片镜头 #14 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #17–#20 · 2.8s</summary>

- 参考图：原片镜头 #17、#18、#19、#20 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.767, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.267, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.000, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #21–#23 · 1.8s</summary>

- 参考图：原片镜头 #21、#22、#23 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.867, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.400, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #25、#27、#28、#30 · 6.9s</summary>

- 参考图：原片镜头 #25、#27、#28、#30 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.067, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:04.067, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:05.934, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #32、#34、#35 · 3.5s</summary>

- 参考图：原片镜头 #32、#34、#35 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.367, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.167, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · 镜头 #37–#40 · 1.4s</summary>

- 参考图：原片镜头 #37、#38、#39、#40 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.367, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.734, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.067, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>MiniMax H3 / H3 Max 的提示词写法</summary>

- **结构**：分字段写：integrated_multimodal_description:（画面和动作）→ overall_soundscape:（环境声和音效，1–4 句）→ non_diegetic_music:（配乐的乐器和速度，1–3 句，没有写 N/A）。两个声音字段不要留空，留空容易出多余的人声
- **语言**：提示词用英文；台词和画面文字保留原语言
- **长度**：7000 字符以内
- **多镜头和时间**：「[Shot 1] …」不带时间；后面的镜头写「[Shot 2] At 00:03.500, the camera cuts to...」，用单个递增的时间点，不用时间段。叠化和淡入淡出只在需要时写
- **参考素材怎么指代**：标记 <Subject N>（可复用的人和物）、<Picture N>（关键帧 / 分镜锚点）、<Video N>（整段编辑、续写或照它的结构）、<Audio N>，视频和音频各自编号；summary 开头用方括号写任务类型（reference generation、video editing、video continuation、audio reference 等，多个用 " + " 连接），每个参考只给一个用途并写明，比如只管运镜和切点；参考生成的提示词分六段：subject_definitions、summary、retention_analysis、detailed_description、overall_soundscape、non_diegetic_music，并标明保留程度（fully_preserved / partially_preserved / attribute_transfer / weak_reference）。托管 API 也收白话写法（"following the motion in reference video 1"）
- **台词和声音**：说话人编号 (S1)、(S2)，全片不变，台词放在 <d>[English] I get off at the next station.</d> 里，语气和动作写在标签外；旁白写 "says in an off-screen voiceover" 并说明嘴闭着。台词跨切镜用 <scenetrans>，被片尾截断用 <cutoff>。台词里不要用省略号。英文双引号表示画面上的文字，原文照抄、不翻译
- **不想要的内容**：没有负面字段；列禁止项会把这些概念带进画面，用正面描述
- **运镜**：自然语言写运动类型、幅度和速度（"slow push-in with small amplitude"），中等幅度、正常速度不用写；只改景别或角度时优先写运镜，不另切一刀。第三方指南测到只写 "slow dolly-in" 推得很小，写清起幅和落幅（从全景推到特写）更明显；它还建议一个镜头一个主运动，不用 then 串动作
- **首帧 / 首尾帧模式下写什么**：第一行写对齐句，再空一行：图生视频 "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced."；首尾帧把 <Picture N> 对到具体秒数。帧模式和参考模式不能混用
- **帧图和参考图**：图片边长 256–5760 px，宽高比 0.4–2.5，30 MB 以内；参考最多 9 图、3 段视频（共 15 秒）、3 段音频
- **自动改写**：只有 H3 Max 有 prompt_expansion_mode（disabled / balanced / quality），要精确控制就设 disabled
- **注意**：
  - 带音频参考时容易说错人，把台词绑到看得见的动作上
  - 参考模式细节容易漂：同一个标签不重新定义，但每个镜头用同样的话重写一遍要保持的外观（发型、衣服、道具）；每个镜头留够时长，5 秒切三刀每镜不到两秒（第三方指南）
  - 时间点只是计划：第三方实测切镜只晚零点一秒左右，台词却可能晚两秒多；台词卡点要求严时把时间点写早、前面的动作写短
  - 参考生成的 detailed_description 通常 350–500 个英文词；台词多时以装下完整台词时间线为准，不硬凑字数

</details>

### 代码合成

让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）写代码重做成一个工程，可以参考 HyperFrames、Remotion 这类 HTML 视频框架：切点、转场和每镜关键帧照「节奏与关键帧」，版式、配色和元素照下面的场景；文字、界面 100% 可控，改文案只改数据。

- 段1：镜头 #1、#2（0.0–2.3s）
- 段2：镜头 #8（5.3–12.2s）
- 段3：镜头 #11（13.8–24.4s）
- 段4：镜头 #15（32.5–33.1s）
- 段5：镜头 #26（43.3–45.5s）
- 段6：镜头 #29（50.3–51.0s）
- 段7：镜头 #31（51.9–53.8s）
- 段8：镜头 #33（55.1–58.4s）
- 段9：镜头 #41、#42（62.3–66.7s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 粒子/点云：Three.js 粒子系统（点按目标形状采样，形状间插值变形，加辉光后期），用 @remotion/three 逐帧渲染
- 文字动效：逐词/逐字 spring() 进场（位移+缩放+透明度），强调词加色块；字体、字号、行距按画面量
- 矢量图形：SVG 图形 + interpolate()/spring() 关键帧，按画面量出位置和节奏
- 界面/文档：HTML/CSS 按截图还原卡片和版式（圆角、阴影、字号），元素用 spring() 进场；真界面可直接录屏

粒子类镜头：每一镜粒子拼成什么形状、怎么动是复刻好坏的关键，章节牌、标注、数字等 HUD 文字用 HTML 层叠在上面，按下表逐镜做，不要所有镜头共用一个背景。

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #1 | 0.0–1.6s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 画面向左移 | 底 #040205 · #534941 #393434 #211f21 #66615d · 前景 #050305 #5f5854 #87837f #c3c2c2 | 今天我们学习的是 / 抖音 / 小抖音 / 抖音号： 60747245893 / Q小柒教剪辑 / 抖音号：60747245893 |
| #2 | 1.6–2.3s | 文字动效 | （待看图补：画面元素拼成什么、怎么动） | 推近 3%/s | 白 | 镜头组接 / 抖音 / 抖音号：60747245893 / Q小柒教剪辑 |
| #8 | 5.3–12.2s | 文字动效 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、橙 | Q小柒教剪辑 / 镜头组接万能公式 |
| #11 | 13.8–24.4s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #020305 · #131212 #4f4942 #302a20 #979791 · 前景 #9f9e99 #dfe1e4 #58503c #e5910c | Q小柒教剪辑 / 短镜头 |
| #15 | 32.5–33.1s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 推近 33%/s，画面向左移，旋转 | 底 #0d0a0d · #151517 #2c2529 #5d5d62 #828183 · 前景 #c4c6ca #949293 #545459 #af2726 | 抖音 / Q小柒教剪辑 / 2 / 6 / 3 / 5 |
| #26 | 43.3–45.5s | 文字动效 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、橙、黄 | Q小柒教剪辑 / 各类短视频 |
| #29 | 50.3–51.0s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #0b0b0f · #19181a #2f2522 #443630 #726155 · 前景 #543e30 #886e5b #bba08a #e9d8c9 | — |
| #31 | 51.9–53.8s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、橙、黄 | 抖音 / 小柒教剪辑 |
| #33 | 55.1–58.4s | 文字动效 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、红、橙 | Q小柒教剪辑 / 视听节奏 |
| #41 | 62.3–63.7s | 文字动效 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白 | Q小柒教剪辑 / 视频节奏 |
| #42 | 63.7–66.7s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0a0f1c · #151525 #191d30 #2c2f3e #4b4d58 · 前景 #5e5e65 #fcfbfd #888891 #bebec6 | 来抖音 发现更多创作者 / 抖音 / 抖音号: 60747245893 |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #1 | 0.0–1.6s | #1d1f1e | #60635c，中心 (0.45, 0.62)，半径 0.20 | #74736f #4d4843 #a9a7a1 | 173 | 0.04 0.29 0.99 0.99 | — |
| scene_02 | #11 | 13.8–18.8s | #262515 | #b5b5b1，中心 (0.49, 0.42)，半径 0.26 | #a1a29e #fafbfa #666757 | 57 | 0.03 0.03 0.83 0.86 | 拉远 11%/s、顺时针转 1.9°/s、平移 (-5.9%, +4.2%)/s、粒子各自漂动 |
| scene_03 | #11 | 18.8–24.4s | #060403 | #707467，中心 (0.37, 0.51)，半径 0.17 | #d3dadb #514f38 #9a9b87 | 274 | 0.05 0.05 0.91 0.94 | 从上一场景变形过来 |
| scene_04 | #15 | 32.5–33.1s | #141213 | #564646，中心 (0.79, 0.71)，半径 0.12 | #b9bcba #a5212d #666560 | 23 | 0.03 0.01 0.97 0.86 | — |
| scene_05 | #29 | 50.3–51.0s | #0e0d0a | #4b443d，中心 (0.95, 0.80)，半径 0.09 | #564130 #a18668 #e1d2bb | 316 | 0.09 0.02 0.98 0.98 | 基本不动 |
| scene_06 | #31 | 51.9–53.8s | #232a23 | #c7d3d2，中心 (0.53, 0.20)，半径 0.15 | #738456 #d6e1df #0b1a15 | 71 | 0.01 0.04 0.98 0.94 | 基本不动 |
| scene_07 | #42 | 63.7–66.7s | #0d1019 | #7a7c83，中心 (0.35, 0.50)，半径 0.09 | #5e625e #77796f #48494a | 2 | 0.45 0.10 0.55 0.23 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #1 0.0–1.6s · 2 个</summary>

![#1 0.0–1.6s](shots/shot_001_strip.jpg)

- 背景 #040205；其他主色 #534941 #393434 #211f21 #66615d；前景（画上去的那层）#050305 #5f5854 #87837f #c3c2c2
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#1 0.0–1.6s](shots/shot_001_elements.jpg)

- [截图 L1](shots/shot_001_ly_01.jpg) [截图 L2](shots/shot_001_ly_02.jpg) · 持续运动层：61% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 1.53–1.60s · 上（x 36%–64%，y 24%–28%） · 出现，瞬间 · #97948e · [截图](shots/shot_001_el_01.jpg)
2. 1.53–1.60s · 下（x 36%–64%，y 68%–72%） · 出现，瞬间 · #5a5859 · [截图](shots/shot_001_el_02.jpg)

</details>

<details class="ref"><summary>动效 #2 1.6–2.3s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #8 5.3–12.2s（模糊切入） · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #11 13.8–24.4s · 4 个</summary>

![#11 13.8–24.4s](shots/shot_011_strip.jpg)

- 背景 #020305；其他主色 #131212 #4f4942 #302a20 #979791；前景（画上去的那层）#9f9e99 #dfe1e4 #58503c #e5910c
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#11 13.8–24.4s](shots/shot_011_elements.jpg)

- 持续运动层：3% 的画面整镜都在动（x 27%–100%，y 44%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 17.43–18.03s · 下（x 31%–100%，y 36%–100%） · 变化，向上移动，匀速 · #2d2924 · 文字「抖音 / 抖音号:60747245893 / Q小柒教剪辑」 · [截图](shots/shot_011_el_01.jpg)
2. 17.77–18.03s · 中左（x 0%–4%，y 36%–64%） · 变化，匀速 · #000000 · [截图](shots/shot_011_el_02.jpg)
3. 19.23–20.63s · 上（x 18%–82%，y 24%–40%） · 出现，向右展开（描线/生长/擦除），缓入缓出 · #9e6000 · 文字「近景 / 特写 / 特写、」 · [截图](shots/shot_011_el_03.jpg)
4. 22.50–22.90s · 中（x 24%–76%，y 40%–52%） · 出现，向上移入，匀速 · #9c9a9c · [截图](shots/shot_011_el_04.jpg)

</details>

<details class="ref"><summary>动效 #15 32.5–33.1s · 3 个</summary>

![#15 32.5–33.1s](shots/shot_015_strip.jpg)

- 背景 #0d0a0d；其他主色 #151517 #2c2529 #5d5d62 #828183；前景（画上去的那层）#c4c6ca #949293 #545459 #af2726
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#15 32.5–33.1s](shots/shot_015_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 78%–84%，y 86%–92% · #918e91 · [截图](shots/shot_015_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 41%–59%，y 90%–97% · #a19f9f · 文字「开车片段能用」 · [截图](shots/shot_015_st_02.jpg)
- [截图 L1](shots/shot_015_ly_01.jpg) [截图 L2](shots/shot_015_ly_02.jpg) · 持续运动层：16% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 32.60–32.67s · 下左（x 4%–11%，y 72%–76%） · 消失，瞬间 · #25305a · [截图](shots/shot_015_el_01.jpg)
2. 32.60–32.80s · 下左（x 4%–20%，y 80%–100%） · 消失，向下移动，先快后慢 · #424a55 · [截图](shots/shot_015_el_02.jpg)
3. 32.87–33.00s · 上左（x 0%–11%，y 0%–16%） · 出现，向左移入，瞬间 · #32313a · [截图](shots/shot_015_el_03.jpg)

</details>

<details class="ref"><summary>动效 #26 43.3–45.5s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #29 50.3–51.0s · 4 个</summary>

![#29 50.3–51.0s](shots/shot_029_strip.jpg)

- 背景 #0b0b0f；其他主色 #19181a #2f2522 #443630 #726155；前景（画上去的那层）#543e30 #886e5b #bba08a #e9d8c9
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#29 50.3–51.0s](shots/shot_029_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 62%–76%，y 15%–24% · #b28966 · [截图](shots/shot_029_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 27%–32%，y 35%–54% · #908a7d · [截图](shots/shot_029_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 96%–100%，y 35%–55% · #d2cbc1 · [截图](shots/shot_029_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 91%–99%，y 58%–74% · #b29e92 · [截图](shots/shot_029_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 68%–76%，y 72%–84% · #a58674 · [截图](shots/shot_029_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 38%–44%，y 81%–100% · #9d713e · [截图](shots/shot_029_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 93%–100%，y 84%–98% · #ae9d91 · 文字「Q小柒教剪辑」 · [截图](shots/shot_029_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 82%–91%，y 86%–98% · #6d6968 · 文字「抖音号：60747245893 / Q小柒教剪辑」 · [截图](shots/shot_029_st_08.jpg)
1. 50.40–50.87s · 上右（x 40%–98%，y 0%–36%） · 变化，缓入缓出 · #1c1512 · [截图](shots/shot_029_el_01.jpg)
2. 50.40–50.93s · 中左（x 2%–56%，y 24%–100%） · 变化，向下移动，缓入缓出 · #151414 · [截图](shots/shot_029_el_02.jpg)
3. 50.40–50.87s · 中右（x 82%–100%，y 36%–56%） · 变化，向左移动，缓入缓出 · #2b2118 · [截图](shots/shot_029_el_03.jpg)
4. 50.47–50.87s · 下右（x 78%–100%，y 60%–92%） · 变化，向右移动，匀速 · #2e2626 · 文字「抖音号：60747245893」 · [截图](shots/shot_029_el_04.jpg)

</details>

<details class="ref"><summary>动效 #31 51.9–53.8s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #33 55.1–58.4s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #41 62.3–63.7s（划像切入） · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #42 63.7–66.7s · 0 个</summary>

![#42 63.7–66.7s](shots/shot_042_strip.jpg)

- 背景 #0a0f1c；其他主色 #151525 #191d30 #2c2f3e #4b4d58；前景（画上去的那层）#5e5e65 #fcfbfd #888891 #bebec6
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#42 63.7–66.7s](shots/shot_042_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #cbcace · 文字「抖音号: 60747245893 / 抖音搜索 / 小柒教剪辑」 · [截图](shots/shot_042_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 48%–64%，y 48%–55% · #91929d · 文字「小柒教剪辑」 · [截图](shots/shot_042_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #74757e · 文字「来抖音 发现更多创作者」 · [截图](shots/shot_042_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：每分钟 36.9 刀，实拍镜头平均 1.25s；机位/场景 3 个；同机位跳切 0 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 91%；转场 模糊转场×2、硬切×36、叠化×1、甩镜×1、划像×1

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 2.1–2.5s | #3 | 模糊转场，0.4 秒 |
| 5.3–5.8s | #8 | 模糊转场，0.5 秒 |
| 24.4–25.1s | #12 | 甩镜，向上，0.7 秒 |
| 45.2–45.6s | #27 | 叠化，0.4 秒 |
| 62.3–62.5s | #41 | 划像，0.3 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:01.600 · 代码/模板渲染</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：今天我们学习的是
- 文字轨（画面内容文字/middle）：过渡 / 镜头 / 呼吸感 / 音
- 文字轨（画面内容文字/top）：抖音 / 小抖音
- 文字轨（画面内容文字/top）：抖音号： 60747245893 / Q小柒教剪辑 / 抖音号：60747245893
- [QwenWork(抽样看图复核9/42) 看图] 黑底教学开场动画：水面倒影+标签词组浮出（音效/蒙太奇/镜头组接/节奏/构图），高亮方块选中，自制动效

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 83%，3D 渲染 4%，2D 动画 3%（fused_agent）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 19%，每百个亮像素 9 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 33%、95% 像素仅用 52 种颜色、横竖直边 29%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#2 00:01.600–00:02.333 · 代码/模板渲染</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/middle）：音效 / 蒙太奇 / 节奏 / 构图
- 文字轨（画面内容文字/middle）：镜头组接
- 文字轨（画面内容文字/top）：抖音
- 文字轨（画面内容文字/top）：抖音号：60747245893
- [QwenWork(抽样看图复核9/42) 看图] 开场续：描边方块放大选中「镜头组接」，菱形转场，纯包装动画

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 78%，AI 生成视频 5%，影视片段 4%（fused_agent）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.46、用色 87 种、平坦块 13%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#3 00:02.333–00:03.167 · AI 生成视频 + 代码/剪辑叠加（文字标注、标题、动态贴纸/GIF）</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；偏右；主光画面左侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：如果你还没有建立剪辑思维
- 文字轨（标题/top）：小抖音 / 抖音
- 文字轨（标题/top）：抖音号:60747245893 / 抖音号：60747245893
- 文字轨（标题/top）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 41%，实拍 34%，数字人口播 17%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：22% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 0%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 85 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容
  - 83% 的采样帧有正脸且机位固定，音轨有人声

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#4 00:03.167–00:03.967 · AI 生成视频 + 代码/剪辑叠加（文字标注、标题、动态贴纸/GIF）</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：如果你还没有建立剪辑思维
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号：60747245893
- 文字轨（标题/top）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，3D 渲染 28%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.41、用色 45 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#5 00:03.967–00:04.333 · 实拍 + 代码/剪辑叠加（文字标注、标题、图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.3 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：定要收藏好这个
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号:60747245893
- 文字轨（标题/top）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 59%，AI 生成视频 17%，3D 渲染 14%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=2.00、用色 79 种、平坦块 1%
  - 时域噪声 1.68、逐像素不变比例 18%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#6 00:04.333–00:04.800 · 3D 渲染 + 代码/剪辑叠加（文字标注、标题）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜拉；主光画面左侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：一定要收藏好这个
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号: 60747245893
- 文字轨（标题/top）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 59%，代码/模板渲染 16%，AI 生成视频 11%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 50%、95% 像素仅用 40 种颜色、横竖直边 9%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#7 00:04.800–00:05.300 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光画面左侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: 60747245893 / 一定要收藏好这个
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 50%，代码/模板渲染 21%，AI 生成视频 13%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 40%、95% 像素仅用 53 种颜色、横竖直边 10%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#8 00:05.300–00:12.233 · 代码/模板渲染</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音号：60747245893 / 原理很简单
- 文字轨（画面内容文字/bottom）：Q小柒教剪辑
- 文字轨（画面内容文字/bottom）：卜抖音 / 抖音 / 小抖音
- 文字轨（画面内容文字/middle）：镜头组接万能公式 / 快速切短 / 拉长时长
- 镜头内动效节拍：7.97s
- [QwenWork(抽样看图复核9/42) 看图] 核心公式卡：黑底网格+橙色书法标题「镜头组接万能公式·句短一长」，绿/蓝胶片条内嵌演示小窗

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 84%，AI 生成视频 6%，数字人口播 3%（fused_agent）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.76、用色 61 种、平坦块 14%
  - 重复帧呈 25→30? 规律（5%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#9 00:12.233–00:12.733 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: 60747245893 / 拿这个视频给大家举例
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 33%，3D 渲染 15%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 77 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#10 00:12.733–00:13.767 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜推；主光画面左侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：60747245893 / 拿这个视频给大家举例 / 抖音号： 60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，3D 渲染 27%，实拍 27%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.34、用色 61 种、平坦块 12%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#11 00:13.767–00:24.433 · 代码/模板渲染</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 画面里物体上的字（不是后期字幕）：1
- 文字轨（画面内容文字/bottom）：抖音 / 排音
- 文字轨（画面内容文字/bottom）：抖音号:60747245893 / 抖音号： 60747245893 / 有个关键点一定要记住 / 抖音号：60747245893
- 文字轨（画面内容文字/bottom）：Q小柒教剪辑
- 文字轨（画面内容文字/middle）：近景 / 特写 / 1 / 特写、
- 镜头内动效节拍：16.77s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 50%，AI 生成视频 22%，3D 渲染 22%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（亮部平滑过渡只占 24%，每百个亮像素 10 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 10%、95% 像素仅用 62 种颜色、横竖直边 34%
  - 重复帧呈 25→30? 规律（9%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#12 00:24.433–00:31.100 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面右侧偏前方；中等柔度；色调偏冷
- 画面里物体上的字（不是后期字幕）：长镜头
- 文字轨（字幕/bottom）：抖音 / 排音 / 小抖音
- 文字轨（文字/bottom）：抖音号：60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑
- 文字轨（字幕/middle）：中 / 中景、全 / 中景、全景、 / 远

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 54%，代码/模板渲染 20%，3D 渲染 19%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 重复帧呈 24→30 规律（13%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#13 00:31.100–00:31.967 · 实拍 + 代码/剪辑叠加（文字标注、字幕、图形贴片）；引入真实素材（实拍视频素材）</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；固定机位（三脚架/支架/放在桌上）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：60747245893 / 不光是旅拍
- 文字轨（文字/bottom）：Q小柒教剪辑
- [QwenWork(抽样看图复核9/42) 看图] 实拍演示素材：白色轿车正面，棕榈树投影，车灯亮起；无生成伪影

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 31%，静态图 + 推拉动效 22%，AI 生成视频 14%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 93%，残差 0.13px，无局部运动）→ 静态图推拉：缩放 -0.8%/s，平移 6px/s
  - 纹理呈照片/视频特征：噪声 σ=0.24、用色 118 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#14 00:31.967–00:32.533 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（字幕/bottom）：抖音号： 60747245893 / 开车片段能用
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 59%，代码/模板渲染 14%，AI 生成视频 11%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 32%、95% 像素仅用 28 种颜色、横竖直边 15%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#15 00:32.533–00:33.067 · 代码/模板渲染</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号：60747245893 / 开车片段能用
- 文字轨（画面内容文字/bottom）：Q小柒教剪辑
- 文字轨（画面内容文字/middle）：2

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 59%，3D 渲染 22%，AI 生成视频 8%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 15%，每百个亮像素 6 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 52%、95% 像素仅用 65 种颜色、横竖直边 11%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#16 00:33.067–00:37.100 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.3 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（字幕/bottom）：抖音号：60747245893 / Q小柒教剪辑
- 文字轨（字幕/bottom）：Q小柒教剪辑 / 小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 44%，AI 生成视频 40%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.81、用色 126 种、平坦块 9%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#17 00:37.100–00:37.867 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕、动态贴纸/GIF）</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: 60747245893 / 做饭能用
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 46%，AI 生成视频 20%，实拍 17%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#18 00:37.867–00:38.367 · AI 生成视频 + 代码/剪辑叠加（文字标注、动态贴纸/GIF）</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/bottom）：小抖音
- 文字轨（文字/bottom）：抖音号:60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.33、用色 126 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#19 00:38.367–00:39.100 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、图形贴片）</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：60747245893 / Q小柒教剪辑 / 抖音号: 60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 45%，实拍 37%，3D 渲染 7%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 105 种、平坦块 8%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#20 00:39.100–00:39.867 · 3D 渲染 + 代码/剪辑叠加（文字标注）</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号： 60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 43%，实拍 24%，AI 生成视频 17%（deterministic）
- 素材来源：制作方渲染

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#21 00:39.867–00:40.733 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（字幕/bottom）：抖音号：60747245893 / 抖音号:60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 43%，AI 生成视频 22%，实拍 18%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#22 00:40.733–00:41.267 · 3D 渲染 + 代码/剪辑叠加（文字标注）</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号：60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 53%，AI 生成视频 15%，实拍 13%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 28%、95% 像素仅用 51 种颜色、横竖直边 13%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#23 00:41.267–00:41.667 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号:60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，实拍 32%，3D 渲染 18%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 71 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#24 00:41.667–00:42.267 · 实拍 + 代码/剪辑叠加（文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；手持；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.8:1（相差 0.9 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号:60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 47%，AI 生成视频 32%，3D 渲染 11%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 94 种、平坦块 2%
  - 时域噪声 2.05、逐像素不变比例 10%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#25 00:42.267–00:43.333 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜拉；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：60747245893 / Q小柒教剪辑 / 抖音号:60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，3D 渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.20、用色 68 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#26 00:43.333–00:45.467 · 代码/模板渲染</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：小抖音 / 全部适配 / 抖音
- 文字轨（画面内容文字/bottom）：抖音号：60747245893 / 人工工
- 文字轨（画面内容文字/bottom）：Q小柒教剪辑
- 文字轨（画面内容文字/top）：ロ天ベIル
- [QwenWork(抽样看图复核9/42) 看图] 适配文字卡：黑网格底书法字「各类短视频 全部适配」，内嵌两张实拍小窗；以卡为主

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 70%，AI 生成视频 8%，影视片段 5%（fused_agent）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.09、用色 108 种、平坦块 6%

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#27 00:45.467–00:48.467 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、标题）</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调偏冷
- 文字轨（字幕/bottom）：全部适配 / 小抖音 / 抖音
- 文字轨（文字/bottom）：抖音号：60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑
- 文字轨（字幕/middle）：两短一长 / 一长 / 两短 / 多短

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，3D 渲染 37%，代码/模板渲染 18%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 重复帧呈 25→30? 规律（5%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#28 00:48.467–00:50.333 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: 60747245893 / 抖音号：60747245893 / Q小柒教剪辑
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.43、用色 134 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#29 00:50.333–00:51.000 · 代码/模板渲染</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖 / 音
- 文字轨（画面内容文字/bottom）：抖音号：60747245893 / Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 77%，3D 渲染 15%，AI 生成视频 1%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 3%，每百个亮像素 11 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 1%、95% 像素仅用 70 种颜色、横竖直边 18%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#30 00:51.000–00:51.933 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光画面右侧偏前方；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：抖音号：60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑
- 文字轨（文字/bottom）：抖音

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 28%，3D 渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 78 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#31 00:51.933–00:53.767 · 代码/模板渲染</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号：60747245893 / Q小柒教剪辑
- 文字轨（画面内容文字/bottom）：小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 31%，AI 生成视频 30%，实拍 25%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：嵌入视频片段、照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.21、用色 130 种、平坦块 21%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#32 00:53.767–00:55.133 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕、图形贴片、花字）</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：60747245893 / 靠长短时长对比
- 文字轨（文字/bottom）：Q小柒教剪辑
- 文字轨（字幕/middle）：TENERIFE Cinematic TEN TE TEN TEN TEI TE / TENERIFE_Cin€ / TENERIFE_Cinematic travel film_1080p.mp4 / TENERIFE_Cinematic

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 25%，AI 生成视频 24%，代码/模板渲染 23%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#33 00:55.133–00:58.400 · 代码/模板渲染</summary>

![shot_033](shots/shot_033.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音 / 小抖音 / d抖音 / 寸抖音
- 文字轨（画面内容文字/bottom）：抖音号：60747245893 / 搭配景别的反差 / 就能做出干净利落的节奏感
- 文字轨（画面内容文字/bottom）：Q小柒教剪辑
- 文字轨（画面内容文字/middle）：大 / 小
- 镜头内动效节拍：57.10s
- [QwenWork(抽样看图复核9/42) 看图] 对比教学卡：黑网格底黄色标题「视听节奏」，左右「小/大」对比+内嵌实拍/影视片段小窗

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 68%，AI 生成视频 9%，影视片段 4%（fused_agent）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 63% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 低照度画面：80% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 0%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 人脸占画面 31%、83% 的采样帧都有：是人物近景画面，平坦色块多来自墙面/衣服，渲染特征降权
  - 纹理呈照片/视频特征：噪声 σ=0.73、用色 32 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容
  - 83% 的采样帧有正脸且机位固定，音轨有人声
  - 画面统计只在贴纸/动图之外的区域测量（x0% y0% 宽100% 高46%）

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#34 00:58.400–01:00.200 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_034](shots/shot_034.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜拉；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号：60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 78%，3D 渲染 12%，代码/模板渲染 3%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 人脸占画面 67%、50% 的采样帧都有：是人物近景画面，平坦色块多来自墙面/衣服，渲染特征降权
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 40 种、平坦块 6%
  - 重复帧呈 24→30 规律（12%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#35 01:00.200–01:00.567 · 3D 渲染 + 代码/剪辑叠加（文字标注）</summary>

![shot_035](shots/shot_035.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；运镜摇/移；主光画面右侧偏前方；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号:60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 31%，AI 生成视频 30%，实拍 25%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 44 种、平坦块 8%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#36 01:00.567–01:00.933 · 实拍 + 代码/剪辑叠加（文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_036](shots/shot_036.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.0:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号：60747245893
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 55%，AI 生成视频 34%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.17、用色 134 种、平坦块 1%
  - 时域噪声 1.42、逐像素不变比例 28%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#37 01:00.933–01:01.300 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_037](shots/shot_037.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面左侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号： 60747245893 / Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 35%，3D 渲染 13%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 87 种、平坦块 8%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#38 01:01.300–01:01.667 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_038](shots/shot_038.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：60747245893 / 画面自带呼吸感
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 31%，AI 生成视频 30%，实拍 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 25 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#39 01:01.667–01:02.000 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_039](shots/shot_039.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：60747245893 / 画面自带呼吸感 / Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 30%，3D 渲染 21%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 64 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#40 01:02.000–01:02.333 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_040](shots/shot_040.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号： 60747245893 / 画面自带呼吸感
- 文字轨（文字/bottom）：Q小柒教剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 31%，AI 生成视频 30%，实拍 25%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.33、用色 34 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#41 01:02.333–01:03.667 · 代码/模板渲染</summary>

![shot_041](shots/shot_041.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音 / 小抖音
- 文字轨（画面内容文字/bottom）：抖音号：60747245893 / 节奏一下子就稳了 / Q小柒教剪辑
- 文字轨（画面内容文字/bottom）：Q小柒教剪辑
- 文字轨（画面内容文字/middle）：视频节奏
- [QwenWork(抽样看图复核9/42) 看图] 纯章节卡：黑网格底银灰书法「视频节奏」，无实拍画面

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 71%，3D 渲染 8%，2D 动画 5%（fused_agent）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#42 01:03.667–01:06.667 · 代码/模板渲染</summary>

![shot_042](shots/shot_042.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：来抖音 发现更多创作者
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/middle）：抖音号: 60747245893
- 文字轨（画面内容文字/middle）：抖音搜索 / 小柒教剪辑 / Q
- [QwenWork(抽样看图复核9/42) 看图] 抖音平台片尾卡：黑底+圆形头像+抖音号+搜索框「小柒教剪辑」+来抖音发现更多创作者，静态3.00s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 79%，AI 生成视频 10%，屏幕录制/截图 7%（fused_agent）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 4%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 76%、95% 像素仅用 8 种颜色、横竖直边 29%
  - 平坦底色上有大量细小高频细节（小字号文字/界面），像截图或文档画面
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（16%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

### 元数据线索

- 编码器：`Lavf58.76.100`
- platform：Douyin/TikTok

### 说明

- 确定性取证对「是否在动、是否整图推拉、是否渲染纹理、是否 24→30 帧率转换」很可靠；对实拍 / AI / 3D 的区分要靠看图（看图模型或 AI 助手复核），最好再自己对照截图看一眼。
- 元数据经平台转码常被清除，缺失不代表没有。
- 完整数据在 `breakdown.json`；给模型读的拆片包从 `VIDEO.md` 开始。

---

由 [REA-VIDEO](https://github.com/JuneYaooo/rea-video) 生成 · https://github.com/JuneYaooo/rea-video
