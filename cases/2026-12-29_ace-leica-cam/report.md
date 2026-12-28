# 这条视频是怎么做的：douyin_7714512953441013001.mp4

**怎么做的**：混合制作：实拍还是 AI 待确认 69% + 代码/模板渲染 15% + 3D 渲染 10% + 静态图 + 推拉动效 7%

- 0:26 · 横屏 16:9 · 50 个镜头，平均 0.5 秒一个
- 判断可靠度 58%，依据：工具测量
- ⚠️ **画面还没经过看图模型**：实拍 / AI / 3D / 代码渲染只靠像素统计，平台转码后经常整体判错。先开 VLM 或让 agent 看图复核，再按这份报告去复刻
- ⚠️ 有 58 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | 实拍 17 镜（42%），待确认、AI 生成视频 18 镜（27%），待确认、代码/模板渲染 6 镜（15%）、3D 渲染 4 镜（10%）、静态图 + 推拉动效 5 镜（7%）；含真实素材 17 镜（42%） | 分 3 个场景拍；AI 分 9 次生成；录屏 / 代码做动效；一张图做静帧或推拉 |
| **后期包装** | 字幕 9 句（底部，最多 1 行）：白字、关键词红色高亮、字高 2.1%；入场：直接出现×3、缩放弹出×2、淡入×1、逐字出现×1；说到关键词时变色；句中有弹跳/变色动效；花字 9 处（字号大、多色/渐变、黄色字、橙色字、粗描边、青色字、红色字）：「抖音」、「抖音号: Ace._07 Q」、「Ace Pro」、「Q Ace.」、「五」、「抖音」等；文字标注 15 处（其中 1 个跟着物体移动）：「Insta360」、「Q Ace.」、「IN 在」、「ING」、「抖音号：Ace._07 Q 」、「Independen tra」等；贴纸/动图 动态贴纸/GIF 1 处；可能的音效卡点（信号候选，待确认）：切镜 4 处、花字出现 3 处、文字标注出现 3 处；按台词定位 5 处（换文案时跟着这句话走，不按原秒数放）：花字「抖音」 → 「CO-ENGINEERED WITH」开始后 1.0s、花字「Q Ace.」 → 「CO-ENGINEERED WITH」开始后 1.0s、花字「SHOT& TENDEID 」 → 「CO-ENGINEERED WITH」开始后 1.5s等；常驻图层 3 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：花字「抖音」 0.0–22.6s（3 段）、花字「抖音号: Ace._07 Q」 0.0–8.1s（2 段）、花字「Q Ace.」 2.5–23.1s（4 段） | 导出 `packaging/subtitles.srt` 对齐时间轴 |
| **声音配置** | 人声、背景音乐（108 BPM、待确认）、音效 10 处 | 配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.4 · 0.1s | — | 固定（主体在动） | AI 生成视频 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:00.5 · 0.2s | — | 固定（主体在动） | AI 生成视频 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:00.8 · 0.2s | — | 平滑运镜 | AI 生成视频 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:01.0 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:01.4 · 0.2s | — | 平滑运镜 | AI 生成视频 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:01.6 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:02.0 · 1.5s | — | 平滑运镜 | AI 生成视频 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:03.5 · 0.4s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:03.9 · 0.4s | — | 平滑运镜 | 3D 渲染 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:04.3 · 1.4s | — | 平滑运镜 | 实拍 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:05.7 · 1.6s | — | 固定 | 实拍 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:07.3 · 0.4s | — | 平滑运镜 | 3D 渲染 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:07.7 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:08.0 · 0.5s | — | 平滑运镜 | 实拍 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:08.5 · 0.2s | — | 平滑运镜 | 实拍 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:08.8 · 0.4s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:09.1 · 0.4s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:09.5 · 0.3s | — | 平滑运镜 | 实拍 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:09.9 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:10.3 · 0.5s | — | 固定 | 3D 渲染 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:10.8 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:11.1 · 0.6s | — | 平滑运镜 | 实拍 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:11.8 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:12.2 · 0.2s | — | 平滑运镜 | AI 生成视频 |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:12.5 · 0.2s | — | 平滑运镜 | 实拍 |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:12.8 · 0.3s | — | 平滑运镜 | 实拍 |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:13.1 · 0.5s | — | 平滑运镜 | 静态图 + 推拉动效 |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:13.5 · 0.2s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:13.7 · 0.2s | — | 平滑运镜 | 实拍 |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:13.9 · 0.8s | — | 平滑运镜 | 实拍 |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:14.7 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:15.1 · 0.6s | — | 平滑运镜 | 实拍 |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:15.7 · 0.6s | — | 平滑运镜 | 实拍 |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:16.3 · 0.5s | — | 固定（主体在动） | AI 生成视频 |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:16.8 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:17.1 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:17.5 · 0.4s | — | 固定 | 代码/模板渲染 |
| 39 | ![#39](shots/shot_039_first.jpg) | 0:17.9 · 0.1s | — | 固定 | 代码/模板渲染 |
| 40 | ![#40](shots/shot_040_first.jpg) | 0:18.0 · 0.1s | — | 固定 | 代码/模板渲染 |
| 41 | ![#41](shots/shot_041_first.jpg) | 0:18.2 · 0.1s | — | 固定 | 代码/模板渲染 |
| 42 | ![#42](shots/shot_042_first.jpg) | 0:18.3 · 0.1s | — | 固定 | 代码/模板渲染 |
| 43 | ![#43](shots/shot_043_first.jpg) | 0:18.4 · 0.1s | — | 固定 | AI 生成视频 |
| 44 | ![#44](shots/shot_044_first.jpg) | 0:18.5 · 0.4s | — | 平滑运镜 | 实拍 |
| 45 | ![#45](shots/shot_045_first.jpg) | 0:18.9 · 0.6s | — | 平滑运镜 | 实拍 |
| 46 | ![#46](shots/shot_046_first.jpg) | 0:19.5 · 1.4s | — | 平滑运镜 | 实拍 |
| 47 | ![#47](shots/shot_047_first.jpg) | 0:20.9 · 1.0s | — | 平滑运镜 | 实拍 |
| 48 | ![#48](shots/shot_048_first.jpg) | 0:22.0 · 1.2s | — | 平滑运镜 | 3D 渲染 |
| 49 | ![#49](shots/shot_049_first.jpg) | 0:23.2 · 0.3s | — | 平滑运镜 | 实拍 |
| 50 | ![#50](shots/shot_050_first.jpg) | 0:23.5 · 3.0s | — | 平滑运镜 | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）；人脸检测器在这些镜头看到脸（真人或角色）：#37

## 拍法与打光

- 取景：景别 中景 71%、近景 29%；主体是画面清晰区域（没有人脸，景别为估算）
- 机位：移动机位（稳定器/手持平移） 86%、固定机位（三脚架/支架/放在桌上） 14%；常见运镜 推
- 打光：正面柔光（平光）。主光 正面（光从镜头方向来，主体两侧亮度接近），从下往上（屏幕/桌面反光/低位光源）；光比 约 1.2:1（相差 0.2 档）；柔光（明暗过渡宽）；色温偏暖（约 3000–4000K）；主体下半部偏亮：可能有来自下方的光（屏幕、桌面反光）；背景略虚
- 调色：高饱和鲜艳；高饱和、对比正常、黑位正常、整体偏暖
- 形式：手持拍物品（开箱/带货/第一视角）（人脸为主体 0%、物品/手为主体 100%、手持 86%）

<details class="ref"><summary>逐项测量与看图结果（6 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 中景 | 测量 |
| 机位 | 拍摄方式 | 移动机位（稳定器/手持平移） | 测量 |
| 打光 | 软硬 | 柔光（明暗过渡宽） | 测量 |
| 打光 | 色温 | 偏暖（约 3000–4000K） | 测量 |
| 调色 | 调色风格 | 高饱和鲜艳 | 测量 |
| 形式 | 视频形式 | 手持拍物品（开箱/带货/第一视角） | 测量 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 字幕 9 句（底部，最多 1 行）：白字、关键词红色高亮、字高 2.1%；入场：直接出现×3、缩放弹出×2、淡入×1、逐字出现×1；说到关键词时变色；句中有弹跳/变色动效
- 花字 9 处（字号大、多色/渐变、黄色字、橙色字、粗描边、青色字、红色字）：「抖音」、「抖音号: Ace._07 Q」、「Ace Pro」、「Q Ace.」、「五」、「抖音」等
- 文字标注 15 处（其中 1 个跟着物体移动）：「Insta360」、「Q Ace.」、「IN 在」、「ING」、「抖音号：Ace._07 Q 」、「Independen tra」等
- 贴纸/动图 动态贴纸/GIF 1 处
- 可能的音效卡点（信号候选，待确认）：切镜 4 处、花字出现 3 处、文字标注出现 3 处
- 按台词定位 5 处（换文案时跟着这句话走，不按原秒数放）：花字「抖音」 → 「CO-ENGINEERED WITH」开始后 1.0s、花字「Q Ace.」 → 「CO-ENGINEERED WITH」开始后 1.0s、花字「SHOT& TENDEID 」 → 「CO-ENGINEERED WITH」开始后 1.5s等
- 常驻图层 3 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：花字「抖音」 0.0–22.6s（3 段）、花字「抖音号: Ace._07 Q」 0.0–8.1s（2 段）、花字「Q Ace.」 2.5–23.1s（4 段）

<details class="ref"><summary>文字时间轴（33 条）</summary>

| 时间 | 类型 | 文字 | 样式 | 入场 / 出场 | 音效 |
|---|---|---|---|---|---|
| 0.00–5.00s | 花字 | 抖音 | 白字、关键词红色高亮、字高 9.5%（约 68px） | 淡出 | — |
| 0.00–4.60s | 花字 | 抖音号: Ace._07 ⏎ Q Ace. | 黄字、字高 4.8%（约 34px） | 淡出（中途有弹跳/变色） | — |
| 0.00–1.10s | 文字标注·跟随物体 | Insta360 | 橙字、棕描边、字高 2.2%（约 16px） | 直接消失（中途有弹跳/变色） | — |
| 0.00–0.60s | 花字 | Ace Pro | 橙字、红描边、粗体、字高 2.5%（约 18px） | 直接消失 | — |
| 1.00–1.10s | 文字标注 | Q Ace. | 灰字、白描边、字高 5.6%（约 40px） | 直接出现 / 直接消失 | — |
| 2.50–4.60s | 花字 | Q Ace. | 青字、白描边、粗体、字高 5.3%（约 39px） | 逐字 | pop |
| 2.80–3.50s | 文字标注 | IN ⏎ 在 | 红字、关键词橙色高亮、字高 25.1%（约 181px） | 淡入 / 直接消失 | pop |
| 2.80–3.50s | 文字标注 | ING | 橙字、橙描边、关键词红色高亮、字高 27.9%（约 201px） | 淡入 / 直接消失 | — |
| 2.80–3.50s | 花字 | 五 | 青字、红描边、字高 22.4%（约 161px） | 淡入 / 直接消失 | — |
| 4.00–5.10s | 字幕 | CO-ENGINEERED WITH | 红字、关键词红色高亮、字高 2.1%（约 15px） | 直接出现 / 淡出 | — |
| 5.00–9.10s | 花字 | 抖音 | 白字、关键词黄色高亮、字高 9.3%（约 67px） | 淡入 / 缩小消失（中途有弹跳/变色） | — |
| 5.00–8.10s | 文字标注 | 抖音号：Ace._07 ⏎ Q Ace. | 灰字、字高 5.0%（约 36px） | 逐字 / 直接消失（中途有弹跳/变色） | — |
| 5.00–7.60s | 花字 | Q Ace. | 黑字、关键词黄色高亮、字高 5.4%（约 39px） | 淡入 / 滑出（中途有弹跳/变色） | — |
| 6.00–8.10s | 字幕 | Ace Pro | 白字、粗体、字高 2.8%（约 20px） | 弹出 / 直接消失（中途有弹跳/变色） | — |
| 6.80–7.30s | 字幕 | Luica | 红字、字高 2.8%（约 20px） | 淡入 / 直接消失 | — |
| 7.00–10.60s | 字幕 | CO-ENGINEERED WITH | 灰字、关键词灰色高亮、字高 2.1%（约 15px） | 逐字 / 缩小消失（中途有弹跳/变色） | — |
| 7.30–7.80s | 文字标注 | Independen ⏎ travel | 白字、橙描边、字高 45.2%（约 326px） | 直接出现 / 直接消失 | pop |
| 7.50–7.60s | 文字标注 | LEICA | 青字、黑描边、字高 3.1%（约 22px） | 直接出现 / 直接消失 | — |
| 7.50–7.60s | 文字标注 | Insta360 | 灰字、黑描边、字高 4.3%（约 31px） | 直接出现 / 直接消失 | — |
| 7.50–7.60s | 文字标注 | Ace | 灰字、字高 3.6%（约 26px） | 直接出现 / 直接消失 | — |
| 8.50–8.60s | 花字 | SHOT& ⏎ TENDEID IBY | 白字、红描边、关键词黄色高亮、字高 15.2%（约 110px） | 直接出现 / 直接消失 | pop |
| 8.50–8.60s | 文字标注 | AC上 | 白字、红描边、字高 24.7%（约 178px） | 直接出现 / 直接消失 | — |
| 9.00–9.90s | 字幕 | Leica | 白字、关键词红色高亮、字高 2.5%（约 18px） | 直接消失 | — |
| 10.40–10.60s | 文字标注 | 推荐使用美团App | 橙字、棕描边、字高 23.2%（约 167px） | 直接出现 / 直接消失 | ding |
| 10.40–22.60s | 文字标注 | 抖音 | 白字、白描边、字高 7.8%（约 57px） | 直接出现 / 滑出 | — |
| 10.40–10.90s | 文字标注 | 39.9333°N 116.3333°E | 白字、字高 5.0%（约 36px） | 直接出现 / 直接消失 | — |
| 11.00–11.10s | 字幕 | ED WITH | 蓝字、关键词蓝色高亮、字高 1.8%（约 13px） | 直接出现 / 直接消失 | — |
| 11.50–13.60s | 字幕 | Ace Pro | 白字、粗体、字高 2.8%（约 20px） | 弹出 / 直接消失 | — |
| 13.50–13.60s | 文字标注 | P | 白字、字高 8.9%（约 64px） | 直接出现 / 直接消失 | — |
| 14.00–16.60s | 文字标注 | Q Ace. | 黑字、白描边、字高 5.6%（约 40px） | 淡出（中途有弹跳/变色） | — |
| 14.00–14.60s | 字幕 | CO-ENGINEERED WITH | 黑字、字高 1.9%（约 14px） | 直接出现 / 直接消失 | — |
| 16.00–23.10s | 字幕 | CO-ENGINEERED WITH | 灰字、关键词红色高亮、字高 2.1%（约 15px） | 直接消失 | — |
| 18.00–23.10s | 花字 | Q Ace. | 红字、白描边、粗体、字高 5.1%（约 37px） | （中途有弹跳/变色） | whoosh |

</details>

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 14.00–15.00s | 动态贴纸/GIF | x40% y46% 宽15% 高18% | 在动 | 中（跨切镜不变） | ![sticker_01](packaging/sticker_01.jpg) |

| 时间 | 元素 | 跟哪句台词 |
|---|---|---|
| 5.00s | 花字「抖音」 | 「CO-ENGINEERED WITH」开始后 1.0s |
| 5.00s | 花字「Q Ace.」 | 「CO-ENGINEERED WITH」开始后 1.0s |
| 8.50s | 花字「SHOT& TENDEID 」 | 「CO-ENGINEERED WITH」开始后 1.5s |
| 14.00s | 动态贴纸/GIF | 「CO-ENGINEERED WITH」开始后 0.0s |
| 18.00s | 花字「Q Ace.」 | 「CO-ENGINEERED WITH」开始后 2.0s |

- 复刻：字幕文件 `packaging/subtitles.srt` 可直接导入剪辑软件换成自己的话；带样式的字幕/花字版本在 `packaging/overlays.ass`；贴纸和动图去素材库找同款

## 声音

**人声**

- 偏女声
- 来源：待确认
- 复刻：capsule-cinema DoubaoTTSTool / UniversalTTSTool（或 MiniMax 克隆音色）；需要卡原时间窗时用时长可控 TTS；按「脚本」里每句的语气生成，只在情绪转折的句子加语气标签，台词按说话的样子写（停顿、语气词），不按书面稿念

**配乐**

- 节奏：108 BPM；F major；片尾提前结束
- 来源：待确认
- 复刻：原曲倾向现成曲库配乐：按 BPM/情绪/调性在曲库检索同类曲，或用 AI 生成相近风格的免版权曲

**音效**（10 处）

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 0.55s | [试听](sfx/sfx_01.wav) | whoosh | — | 切镜 |
| 2.44s | [试听](sfx/sfx_02.wav) | pop | 花字「Q Ace.」出现 | 花字「Q Ace.」出现 |
| 2.86s | [试听](sfx/sfx_03.wav) | pop | 文字标注「IN 在」出现 | 文字标注「IN 在」出现 |
| 7.29s | [试听](sfx/sfx_04.wav) | pop | 文字标注「Independen trave」出现 | 文字标注「Independen trave」出现 |
| 8.44s | [试听](sfx/sfx_05.wav) | pop | 花字「SHOT& TENDEID IB」出现 | 花字「SHOT& TENDEID IB」出现 |
| 10.31s | [试听](sfx/sfx_06.wav) | ding | 文字标注「推荐使用美团App」出现 | 文字标注「推荐使用美团App」出现 |
| 17.03s | [试听](sfx/sfx_07.wav) | ding | 文字标注「3」出现 | 切镜 |
| 17.59s | [试听](sfx/sfx_08.wav) | whoosh | 文字标注「Golden」出现 | 切镜 |
| 18.01s | [试听](sfx/sfx_09.wav) | whoosh | 花字「Q Ace.」出现 | 花字「Q Ace.」出现 |
| 23.45s | [试听](sfx/sfx_10.wav) | ding | 文字标注「抖音号: Ace._07」出现 | 切镜 |

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -16.3 dBFS，峰值 -0.1 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 4.3dB，镜头内 6.3dB）
- 人声占 11% 时长，基频约 206.1Hz
- 人声来源：待确认（TTS 配音 43%，真人录音 43%，AI 视频原生对白（随画面生成） 14%）
- 速度也可能是 53.8/215.3 BPM；配乐占 81% 时长（1.5–22.96s）；段落变化点 10.0s, 22.0s；26% 的切点落在节拍上（随机约 21%）
- 配乐来源：待确认（现成曲库配乐 60%，AI 生成音乐 20%，现成知名歌曲 20%）
  - 音乐是给画面垫底的配乐：普通视频的配乐大概率来自现成曲库（先验）
  - 人声是说话/旁白而不是唱歌（持续音高占比 0.00）：属于「旁白 + BGM」的普通视频形式
  - 除了视频形式的先验和片尾形状这类弱证据，没有关于这段音乐本身的证据（没听出来源、没有平台音乐信息）：来源待确认，AI 生成的配乐在这里和曲库配乐分不开
  - 确认方法：在抖音/小红书原视频页面看音乐标签：显示歌名 → 现成曲目；显示「@作者创作的原声」→ 作者自己上传（MV 类多为 AI 歌）
  - 确认方法：用汽水音乐/QQ 音乐「听歌识曲」或 ACRCloud 识别：识别得到就是现成歌曲
- 音效来源：音效库/剪辑软件后期添加（音效库/剪辑软件后期添加 57%，AI 视频模型随画面生成（原生音频） 29%，实拍同期声 14%）
  - 3D/动画类视频的卡通音效也常由程序合成或音效库添加（例如 capsule-cinema plush 配方用程序合成）

</details>

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL 等）时，设置 REA_VLM_BASE_URL、REA_VLM_API_KEY、REA_VLM_MODEL。配好后加 --vlm 重跑）：实拍 / AI / 3D 的区分只靠信号取证，建议配置多模态模型后加 --vlm 重跑，或由 agent 看图复核
- 镜头 #1（0.0–0.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #2（0.4–0.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #3（0.5–0.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #4（0.8–1.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #5（1.0–1.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（1.4–1.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #7（1.6–2.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #8（2.0–3.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #9（3.5–3.9s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #10（3.9–4.3s）：3D 渲染 只有 48% 置信，次选 AI 生成视频
- 镜头 #11（4.3–5.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #12（5.7–7.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #13（7.3–7.7s）：3D 渲染 只有 37% 置信，次选 AI 生成视频
- 镜头 #14（7.7–8.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #15（8.0–8.5s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #16（8.5–8.8s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #17（8.8–9.1s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #18（9.1–9.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #19（9.5–9.9s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #20（9.9–10.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #21（10.3–10.8s）：3D 渲染 只有 33% 置信，次选 AI 生成视频
- 镜头 #22（10.8–11.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #23（11.1–11.8s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #24（11.8–12.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #25（12.2–12.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #26（12.5–12.8s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #27（12.8–13.1s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #28（13.1–13.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #29（13.5–13.7s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #30（13.7–13.9s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #31（13.9–14.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #32（14.7–15.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #33（15.1–15.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #34（15.7–16.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #35（16.3–16.8s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #36（16.8–17.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #37（17.1–17.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #38（17.5–17.9s）：代码/模板渲染 只有 31% 置信，次选 AI 生成视频
- 镜头 #38（17.5–17.9s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #39（17.9–18.0s）：代码/模板渲染 只有 37% 置信，次选 AI 生成视频
- 镜头 #39（17.9–18.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #40（18.0–18.2s）：代码/模板渲染 只有 38% 置信，次选 AI 生成视频
- 镜头 #40（18.0–18.2s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #41（18.2–18.3s）：代码/模板渲染 只有 39% 置信，次选 AI 生成视频
- 镜头 #41（18.2–18.3s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #42（18.3–18.4s）：代码/模板渲染 只有 41% 置信，次选 AI 生成视频
- 镜头 #42（18.3–18.4s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #43（18.4–18.5s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #44（18.5–18.9s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #45（18.9–19.5s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #46（19.5–20.9s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #47（20.9–22.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #48（22.0–23.2s）：3D 渲染 只有 38% 置信，次选 AI 生成视频
- 镜头 #49（23.2–23.5s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 声音没有 AI 听过：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（60%），确认方法见「声音」
- 人声来源待确认：更像TTS 配音（43%），确认方法见「声音」

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「桌拍 / 开箱 / 带货」。按下面的顺序做，每步要的细节在后面对应的小节里。另有 27% 的时长是「AI 视觉短片 / 主题混剪」，步骤里一起列了。

1. **写内容**：照分镜表的 50 个镜头逐镜写自己的画面
2. **备素材**：画面里的真实素材（实拍视频素材）要拿到原文件，清单见「要准备的素材」
3. **补提示词**：这次没开看图，生成单元里的镜头描述是空的；先让 agent 看图补写
4. **AI 生成**：9 次生成（共 10 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
5. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
6. **拍摄**：3 个场景，同一场景的镜头一起拍；以中景为主；光：正面柔光（平光），桌面正上方/镜头后方放一盏大柔光灯（或两盏左右对称 45°）；调色高饱和鲜艳（机位清单在「拍摄」）
7. **动效画面**：让 agent 出一版能改的工程，在它上面换文字和画面，不要从零写；第一版只是起点，和原片差在哪见「代码合成」
8. **静图推拉**：换成自己的图，agent 会按原片的推拉方向和速度做出来
9. **配音**：原片人声的来源待确认；自己录或用 TTS 配
10. **剪辑**：按分镜表的顺序和时长剪，原片 50 个镜头、平均 0.5 秒一刀；6 处转场在「剪辑」
11. **字幕和花字**：字幕导入 `packaging/subtitles.srt` 换成自己的话，样式：白字、关键词红色高亮；花字 9 处、贴纸/动图 1 处；时间和样式在「剪辑包装层」
12. **配乐**：找同速度、同情绪的曲子（来源待确认，约 108 BPM，F 大调）
13. **音效**：10 处，按「声音」里的时间点从音效库找同类的放上
14. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #11、#12、#19、#23、#30、#31、#34、#45–#47、#49（成片 8.79s）
- 布光：彩色氛围光（RGB 灯 / 霓虹），主光正面，偏暖（约 3000–4000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 固定/推/摇/移：镜头 #11、#19、#23、#30、#31、#34、#47、#49，成片 5.21s，建议拍 21.2s
- 机位 中景 · 固定机位（三脚架/支架/放在桌上） · 固定：镜头 #12，成片 1.58s，建议拍 3.6s
- 机位 近景 · 移动机位（稳定器/手持平移） · 推：镜头 #45、#46，成片 2.0s，建议拍 6.0s

**S2**：镜头 #15、#16（成片 0.71s）
- 布光：彩色氛围光（RGB 灯 / 霓虹），主光正面，偏暖（约 3000–4000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 摇/移：镜头 #15、#16，成片 0.71s，建议拍 4.7s

**S3**：镜头 #26、#27、#33、#44（成片 1.54s）
- 布光：正面柔光（平光），主光正面，偏暖（约 3000–4000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 固定：镜头 #27，成片 0.33s，建议拍 2.3s
- 机位 近景 · 移动机位（稳定器/手持平移） · 推/摇/移：镜头 #26、#33、#44，成片 1.21s，建议拍 7.2s

器材（按测得的光线推的）：
- 桌面正上方/镜头后方放一盏大柔光灯（或两盏左右对称 45°）
- 白色桌面或白卡反光，阴影会更淡

### AI 生成

**分 9 次生成，共 10 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8、G9 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1–#3 | 0.0–0.8s | 生成 4s，剪到 0.8s | 参考图 |
| G2 | #4、#5 | 0.8–1.4s | 生成 4s，剪到 0.6s | 参考图 |
| G3 | #6–#8、#10 | 1.4–3.5s、3.9–4.3s | 生成 4s，剪到 2.5s | 参考图 |
| G4 | #13、#14 | 7.3–8.0s | 生成 4s，剪到 0.8s | 参考图 |
| G5 | #20–#22 | 9.9–11.1s | 生成 4s，剪到 1.2s | 参考图 |
| G6 | #24、#25 | 11.8–12.5s | 生成 4s，剪到 0.8s | 参考图 |
| G7 | #32 | 14.7–15.1s | 生成 4s，剪到 0.5s | 参考图 |
| G8 | #35–#37、#43 | 16.3–17.5s、18.4–18.5s | 生成 4s，剪到 1.3s | 参考图 |
| G9 | #48 | 22.0–23.2s | 生成 4s，剪到 1.2s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播是真人录的：单独录好再混进去，不让视频模型生成，方便改文案和卡时间
- 包装层：生成镜头上的花字、文字标注、字幕、贴纸属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（22 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #1 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_001_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot001.png` |
| #2 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_002_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot002.png` |
| #3 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_003_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot003.png` |
| #4 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_004_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot004.png` |
| #5 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_005_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot005.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #7 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
| #8 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_008_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot008.png` |
| #10 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #13 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_013_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot013.png` |
| #14 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_014_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot014.png` |
| #20 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_020_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot020.png` |
| #21 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_021_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot021.png` |
| #22 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_022_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot022.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |
| #25 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_025_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot025.png` |
| #32 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_032_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot032.png` |
| #35 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_035_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot035.png` |
| #36 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_036_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot036.png` |
| #37 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_037_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot037.png` |
| #43 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_043_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot043.png` |
| #48 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_048_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot048.png` |

- **#1 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中
- **#2 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#3 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中，镜头推
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中，镜头推
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中，镜头摇/移
- **#7 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中，镜头推
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部左侧，镜头拉
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面上部左侧，镜头拉
- **#13 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面左侧
- **#14 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中，镜头推
- **#20 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中，镜头拉
- **#21 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中
- **#22 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头摇/移
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头推
- **#25 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中，镜头摇/移
- **#32 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧，镜头推
- **#35 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面左侧
- **#36 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面右侧，镜头拉
- **#37 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面上部正中
- **#43 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中
- **#48 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧，镜头推

</details>

<details><summary>G1 · 镜头 #1–#3 · 0.8s</summary>

- 参考图：原片镜头 #1、#2、#3 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, hard light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.417, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.542, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #4、#5 · 0.6s</summary>

- 参考图：原片镜头 #4、#5 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, hard light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.250, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #6–#8、#10 · 2.5s</summary>

- 参考图：原片镜头 #6、#7、#8、#10 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, hard light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.208, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.541, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.083, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #13、#14 · 0.8s</summary>

- 参考图：原片镜头 #13、#14 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, hard light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.417, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #20–#22 · 1.2s</summary>

- 参考图：原片镜头 #20、#21、#22 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, hard light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.458, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.958, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #24、#25 · 0.8s</summary>

- 参考图：原片镜头 #24、#25 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, hard light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.500, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #32 · 0.5s</summary>

- 参考图：原片镜头 #32 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, hard light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #35–#37、#43 · 1.3s</summary>

- 参考图：原片镜头 #35、#36、#37、#43 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, hard light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.542, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.834, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.209, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · 镜头 #48 · 1.2s</summary>

- 参考图：原片镜头 #48 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, hard light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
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

- 段1：镜头 #38–#42（17.5–18.4s）
- 段2：镜头 #50（23.5–26.5s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 矢量图形：SVG 图形 + interpolate()/spring() 关键帧，按画面量出位置和节奏
- 文字动效：逐词/逐字 spring() 进场（位移+缩放+透明度），强调词加色块；字体、字号、行距按画面量
- 界面/文档：HTML/CSS 按截图还原卡片和版式（圆角、阴影、字号），元素用 spring() 进场；真界面可直接录屏

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #38 | 17.5–17.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 红、白、黄 | 抖音 |
| #39 | 17.9–18.0s | 文字动效 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #c90c0a · #cca221 #af851d #e3c433 #8c6220 · 前景 #d7b223 #e7c065 #f7ebd5 #49280c | 小抖音 / Golden |
| #40 | 18.0–18.2s | 文字动效 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 红、黄、白 | 抖音 / Golden |
| #41 | 18.2–18.3s | 文字动效 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #be0d0b · #d60d0a #d3a829 #b88a24 #926621 · 前景 #d9b525 #e5bd6f #f9efda #4a2a0d | 抖音 / Golden |
| #42 | 18.3–18.4s | 文字动效 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #be0d0b · #d60d0a #5b5234 #8c7e51 #9eacad · 前景 #9cb3b8 #2e2515 #eedbc9 #ae915d | 抖音 |
| #50 | 23.5–26.5s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0a0f1c · #171b2c #2c2f3e #4e505b #69787e · 前景 #5a6973 #f7f6f8 #96969c #a26744 | 来抖音 发现更多创作者 / 抖音 / 抖音号: Ace._07 |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #38 | 17.5–17.9s | #ae0007 | #cfd1cf，中心 (0.64, 0.40)，半径 0.20 | #dad7d1 #242113 #a29f94 | 357 | 0.20 0.09 0.95 0.90 | — |
| scene_02 | #39 | 17.9–18.0s | #ae0007 | #d2b231，中心 (0.54, 0.49)，半径 0.31 | #d5bd31 #efe1b4 #2f1b08 | 688 | 0.20 0.09 0.95 0.90 | — |
| scene_03 | #40 | 18.0–18.2s | #ae0007 | #c1c0b7，中心 (0.36, 0.47)，半径 0.20 | #dbd7cf #202421 #999577 | 264 | 0.20 0.09 0.95 0.90 | — |
| scene_04 | #41 | 18.2–18.3s | #ae0007 | #d2b231，中心 (0.54, 0.49)，半径 0.31 | #d6bf33 #f0e4bf #33210c | 694 | 0.20 0.09 0.95 0.90 | — |
| scene_05 | #42 | 18.3–18.4s | #ae0007 | #e19378，中心 (0.55, 0.47)，半径 0.25 | #b6c5c0 #252112 #9d9759 | 572 | 0.20 0.09 0.95 0.90 | — |
| scene_06 | #50 | 23.5–26.5s | #0d1019 | #797b82，中心 (0.36, 0.49)，半径 0.10 | #9e826c #fafafa #527d7d | 2 | 0.25 0.10 0.74 0.57 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #38 17.5–17.9s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #39 17.9–18.0s · 0 个</summary>

![#39 17.9–18.0s](shots/shot_039_strip.jpg)

- 背景 #c90c0a；其他主色 #cca221 #af851d #e3c433 #8c6220；前景（画上去的那层）#d7b223 #e7c065 #f7ebd5 #49280c
- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #40 18.0–18.2s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #41 18.2–18.3s · 0 个</summary>

![#41 18.2–18.3s](shots/shot_041_strip.jpg)

- 背景 #be0d0b；其他主色 #d60d0a #d3a829 #b88a24 #926621；前景（画上去的那层）#d9b525 #e5bd6f #f9efda #4a2a0d
- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #42 18.3–18.4s · 0 个</summary>

![#42 18.3–18.4s](shots/shot_042_strip.jpg)

- 背景 #be0d0b；其他主色 #d60d0a #5b5234 #8c7e51 #9eacad；前景（画上去的那层）#9cb3b8 #2e2515 #eedbc9 #ae915d
- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #50 23.5–26.5s · 0 个</summary>

![#50 23.5–26.5s](shots/shot_050_strip.jpg)

- 背景 #0a0f1c；其他主色 #171b2c #2c2f3e #4e505b #69787e；前景（画上去的那层）#5a6973 #f7f6f8 #96969c #a26744
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#50 23.5–26.5s](shots/shot_050_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #cccbcf · 文字「抖音号: Ace._07 / 抖音搜索 / Ace.」 · [截图](shots/shot_050_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 53%–60%，y 48%–55% · #7b7d87 · 文字「Ace.」 · [截图](shots/shot_050_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #74757e · 文字「来抖音 发现更多创作者」 · [截图](shots/shot_050_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 本地重建

- #9 静态图 + 推拉动效 0.4s；#17 静态图 + 推拉动效 0.4s；#18 静态图 + 推拉动效 0.4s；#28 静态图 + 推拉动效 0.5s；#29 静态图 + 推拉动效 0.2s：一张图 + 测得的缩放/平移参数，ffmpeg 直接出

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：每分钟 110.9 刀，实拍镜头平均 0.65s；机位/场景 4 个；同机位跳切 0 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 58%；100% 的切点落在说话停顿处（剪气口）；转场 模糊转场×1、硬切×43、跳剪×2、甩镜×2、划像×1

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 7.7–7.7s | #14 | 甩镜，向下 |
| 7.8–8.0s | #15 | 甩镜，向下，0.2 秒 |
| 20.7–21.0s | #47 | 划像，向右，0.3 秒 |
| 22.0–22.2s | #48 | 模糊转场，0.2 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:00.417 · AI 生成视频 + 代码/剪辑叠加（字幕、花字）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光画面左侧偏前方；硬光（明暗分界清楚）；色调偏暖
- 文字轨（字幕/middle）：Insta360 / Ace Pro
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号：Ace._07
- 文字轨（标题/top）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 43%，实拍 35%，3D 渲染 11%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.40、用色 141 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#2 00:00.417–00:00.542 · AI 生成视频 + 代码/剪辑叠加（花字）</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏暖
- 文字轨（文字/middle）：Ace
- 文字轨（标题/top）：小抖音
- 文字轨（标题/top）：抖音号： Ace._07
- 文字轨（标题/top）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.57、用色 313 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#3 00:00.542–00:00.792 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片、花字）</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏暖
- 文字轨（文字/middle）：conrn
- 文字轨（文字/middle）：配
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号：Ace._07

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，实拍 38%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.57、用色 517 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#4 00:00.792–00:01.042 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片、花字）</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光画面左侧偏前方；硬光（明暗分界清楚）；色调偏暖
- 文字轨（文字/middle）：Insta360
- 文字轨（标题/top）：小抖音
- 文字轨（标题/top）：抖音号:Ace._07
- 文字轨（标题/top）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，3D 渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.10、用色 195 种、平坦块 11%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#5 00:01.042–00:01.417 · AI 生成视频 + 代码/剪辑叠加（花字）</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光画面左侧（侧光）；硬光（明暗分界清楚）；色调偏暖
- 文字轨（标题/top）：小抖音

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 39%，实拍 32%，3D 渲染 17%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.19、用色 273 种、平坦块 12%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#6 00:01.417–00:01.625 · AI 生成视频 + 代码/剪辑叠加（花字）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调中性
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号: Ace._07
- 文字轨（标题/top）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 40%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 160 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#7 00:01.625–00:01.958 · AI 生成视频 + 代码/剪辑叠加（花字）</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光画面左侧（侧光）；硬光（明暗分界清楚）；色调偏冷
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号：Ace._07 / Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.24、用色 149 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#8 00:01.958–00:03.500 · AI 生成视频 + 代码/剪辑叠加（字幕、花字）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；运镜拉；主光画面右侧偏前方；硬光（明暗分界清楚）；色调偏冷
- 文字轨（字幕/middle）：BE / ING
- 文字轨（字幕/middle）：日 / 五 / 在
- 文字轨（标题/top）：抖音 / DAYS / IN
- 文字轨（标题/top）：抖音号: Ace._07 / 抖音号： Ace._07

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，3D 渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 254 种、平坦块 21%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#9 00:03.500–00:03.917 · 静态图 + 推拉动效 + 代码/剪辑叠加（文字标注、花字）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（文字/bottom）：影石Insta360 Ace Pro 3
- 文字轨（文字/middle）：北京
- 文字轨（标题/top）：小抖音
- 文字轨（标题/top）：抖音号: Ace._07

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 83%，AI 生成视频 10%，屏幕录制/截图 2%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 99%，残差 0.09px，无局部运动）→ 静态图推拉：缩放 +0.0%/s，平移 2px/s
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 178 种、平坦块 14%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#10 00:03.917–00:04.333 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注、花字）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏左；运镜拉；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏暖
- 文字轨（字幕/bottom）：影石Insta360 Ace Pro 3 / CO-ENGINEERED WITH Lca
- 文字轨（文字/middle）：北京
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号:Ace._07

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 48%，AI 生成视频 18%，实拍 15%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#11 00:04.333–00:05.708 · 实拍 + 代码/剪辑叠加（字幕、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；彩色氛围光（RGB 灯 / 霓虹）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：影石Insta360 / Ace Pro 3 / CO-ENGINEERED WITH / 抖音号：Ace._07
- 文字轨（文字/bottom）：抖音
- 文字轨（标题/top）：よ抖音
- 文字轨（标题/top）：抖音号：Ace._07

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 70%，AI 生成视频 19%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=4.38、用色 432 种、平坦块 0%
  - 时域噪声 1.97、逐像素不变比例 13%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#12 00:05.708–00:07.292 · 实拍 + 代码/剪辑叠加（字幕、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；固定机位（三脚架/支架/放在桌上）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro / Ace Pro 3
- 文字轨（字幕/bottom）：Q Ace. / CO-ENGINEERED / Luica

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 49%，AI 生成视频 38%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=4.98、用色 246 种、平坦块 5%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#13 00:07.292–00:07.708 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注、图形贴片、花字）</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏暖
- 文字轨（字幕/bottom）：小抖音 / Insta360 / Ace
- 文字轨（字幕/bottom）：抖音号: Ace._07 / 影石Insta360 Ace Pro 3
- 文字轨（字幕/bottom）：Q Ace. / CO-ENGINEERED WITH
- 文字轨（文字/middle）：Independen

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 37%，AI 生成视频 24%，实拍 20%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#14 00:07.708–00:08.042 · AI 生成视频 + 代码/剪辑叠加（字幕、花字）</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：小抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro
- 文字轨（字幕/bottom）：Q Ace. / CO-ENGINEERED WITH

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，实拍 42%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.66、用色 226 种、平坦块 4%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#15 00:08.042–00:08.500 · 实拍 + 代码/剪辑叠加（字幕、标题、图形贴片、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；彩色氛围光（RGB 灯 / 霓虹）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：ACE / 排播号：Ace._07
- 文字轨（字幕/bottom）：影石Insta360 Aco Pro3 / Q Ace. / CO-ENONODRES MTH
- 文字轨（标题/top）：SHIOT&
- 文字轨（标题/top）：EIDEDBY

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 36%，3D 渲染 27%，AI 生成视频 19%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.88、用色 283 种、平坦块 24%
  - 时域噪声 0.81、逐像素不变比例 40%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#16 00:08.500–00:08.750 · 实拍 + 代码/剪辑叠加（字幕、文字标注、标题、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：AC上 / ce._07
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：影石Insta360Ace Pro
- 文字轨（标题/top）：SHOT&

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 70%，AI 生成视频 19%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=4.49、用色 283 种、平坦块 0%
  - 时域噪声 2.29、逐像素不变比例 8%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#17 00:08.750–00:09.125 · 静态图 + 推拉动效 + 代码/剪辑叠加（字幕、图形贴片、花字）</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号： Ace._07 / 影石Insta360 Ace Pro 3
- 文字轨（字幕/bottom）：Q Ace. / CO-ENGINEERED WITH / Leica

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 86%，AI 生成视频 9%，屏幕录制/截图 1%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 98%，残差 0.06px，无局部运动）→ 静态图推拉：缩放 +0.4%/s，平移 5px/s
  - 纹理呈照片/视频特征：噪声 σ=0.75、用色 154 种、平坦块 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#18 00:09.125–00:09.542 · 静态图 + 推拉动效 + 代码/剪辑叠加（字幕、图形贴片）</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：抖音号： Ace._07 / 影石Insta360 Ace Pro 3
- 文字轨（字幕/bottom）：Q Ace. / CO-ENGINEERED WITH / Leica

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 85%，AI 生成视频 9%，屏幕录制/截图 2%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 98%，残差 0.06px，无局部运动）→ 静态图推拉：缩放 -0.1%/s，平移 5px/s
  - 纹理呈照片/视频特征：噪声 σ=0.64、用色 171 种、平坦块 14%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#19 00:09.542–00:09.875 · 实拍 + 代码/剪辑叠加（文字标注、字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.3 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：小抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro 3 / Q Ace.
- 文字轨（文字/middle）：大

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 70%，AI 生成视频 19%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=3.06、用色 406 种、平坦块 0%
  - 时域噪声 2.10、逐像素不变比例 8%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#20 00:09.875–00:10.333 · AI 生成视频 + 代码/剪辑叠加（字幕）</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 Ace Pro 3
- 文字轨（文字/bottom）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.57、用色 299 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#21 00:10.333–00:10.833 · 3D 渲染 + 代码/剪辑叠加（字幕、图形贴片）</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏暖
- 文字轨（字幕/bottom）：抖音 / 39.9333°N 116.3333°E
- 文字轨（字幕/bottom）：抖音号： Ace._07 / 影石Insta360 Ace Pro 3
- 文字轨（字幕/bottom）：Q Ace. / CO-ENGINEERED WITH fca
- 文字轨（文字/middle）：推荐使用美团App

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 33%，AI 生成视频 26%，实拍 21%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#22 00:10.833–00:11.125 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜摇/移；主光画面左侧（侧光）；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: Ace._07 / 影石Insta360 Ace Pro3 / Q Ace.
- 文字轨（文字/bottom）：ED WITH

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 40%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.51、用色 166 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#23 00:11.125–00:11.750 · 实拍 + 代码/剪辑叠加（文字标注、字幕、图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；硬光（明暗分界清楚）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro
- 文字轨（文字/bottom）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 63%，AI 生成视频 26%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.82、用色 353 种、平坦块 0%
  - 时域噪声 1.57、逐像素不变比例 23%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#24 00:11.750–00:12.250 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光画面右侧偏前方；硬光（明暗分界清楚）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro
- 文字轨（文字/bottom）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，实拍 38%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.50、用色 247 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#25 00:12.250–00:12.500 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、图形贴片）</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 石Insta360 / Ace Pro3
- 文字轨（文字/bottom）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.40、用色 189 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#26 00:12.500–00:12.750 · 实拍 + 代码/剪辑叠加（文字标注、字幕、图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.3 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro 3
- 文字轨（文字/bottom）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 68%，AI 生成视频 21%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=3.93、用色 269 种、平坦块 0%
  - 时域噪声 1.25、逐像素不变比例 33%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#27 00:12.750–00:13.083 · 实拍 + 代码/剪辑叠加（文字标注、字幕、图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光画面左侧偏前方；光比约 1.5:1（相差 0.6 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro
- 文字轨（文字/bottom）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 65%，AI 生成视频 24%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=2.40、用色 356 种、平坦块 1%
  - 时域噪声 1.11、逐像素不变比例 41%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#28 00:13.083–00:13.542 · 静态图 + 推拉动效 + 代码/剪辑叠加（字幕、图形贴片）</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：P / 抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / Ace Pro
- 文字轨（文字/bottom）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 74%，AI 生成视频 16%，屏幕录制/截图 3%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 98%，残差 0.04px，无局部运动）→ 静态图推拉：缩放 +0.3%/s，平移 7px/s
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#29 00:13.542–00:13.708 · 静态图 + 推拉动效 + 代码/剪辑叠加（文字标注、字幕、图形贴片）</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace
- 文字轨（文字/bottom）：Q Ace.
- 文字轨（文字/middle）：街贤成

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 82%，AI 生成视频 12%，屏幕录制/截图 1%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 99%，残差 0.04px，无局部运动）→ 静态图推拉：缩放 -0.3%/s，平移 7px/s
  - 纹理呈照片/视频特征：噪声 σ=3.68、用色 241 种、平坦块 0%
  - 时域噪声 1.47、逐像素不变比例 26%：存在传感器噪声，符合实拍

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#30 00:13.708–00:13.917 · 实拍 + 代码/剪辑叠加（文字标注、字幕、图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 AeePro / Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 60%，AI 生成视频 30%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.09、用色 212 种、平坦块 1%
  - 时域噪声 1.79、逐像素不变比例 16%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#31 00:13.917–00:14.667 · 实拍 + 代码/剪辑叠加（字幕、动态贴纸/GIF）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.7:1（相差 0.8 档）；中等柔度
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 Ace Pro 3 / Q Ace.
- 文字轨（字幕/bottom）：CO-ENGINEERED WITH / CO-ENGINEERED WI

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 70%，AI 生成视频 19%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=4.76、用色 243 种、平坦块 0%
  - 时域噪声 2.43、逐像素不变比例 4%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#32 00:14.667–00:15.125 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、动态贴纸/GIF）</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro 3
- 文字轨（文字/bottom）：Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 33%，3D 渲染 15%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.87、用色 271 种、平坦块 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#33 00:15.125–00:15.708 · 实拍 + 代码/剪辑叠加（文字标注、字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_033](shots/shot_033.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.6:1（相差 0.7 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号： Ace._07 / 影石Insta360 Ace Pro3 / Q Ace.
- 文字轨（文字/bottom）：CO-ENGINEERED WITH

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 70%，AI 生成视频 19%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=2.96、用色 200 种、平坦块 0%
  - 时域噪声 2.14、逐像素不变比例 8%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#34 00:15.708–00:16.292 · 实拍 + 代码/剪辑叠加（字幕、图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_034](shots/shot_034.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：小抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro 3
- 文字轨（字幕/bottom）：Q Ace. / ENGINEERED WITH

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 70%，AI 生成视频 19%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=3.85、用色 343 种、平坦块 1%
  - 时域噪声 1.81、逐像素不变比例 12%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#35 00:16.292–00:16.833 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_035](shots/shot_035.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 石Insta360 Ace Pro 3
- 文字轨（文字/bottom）：Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 58%，实拍 29%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.96、用色 226 种、平坦块 2%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#36 00:16.833–00:17.125 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_036](shots/shot_036.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: Ace._07 / 影石Insta360 / Ace Pro / 3
- 文字轨（字幕/bottom）：Q Ace. / CO-ENGINEERED WITH

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 40%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.58、用色 207 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#37 00:17.125–00:17.500 · AI 生成视频 + 代码/剪辑叠加（字幕）</summary>

![shot_037](shots/shot_037.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；主光画面左侧偏前方；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：小抖音
- 文字轨（字幕/bottom）：抖音号： Ace._07 / 影石Insta360 Aco Pro 3
- 文字轨（字幕/bottom）：Q Ace. / CO-ENOINOORED NIT

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，实拍 37%，数字人口播 6%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：22% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 3%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 182 种、平坦块 14%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#38 00:17.500–00:17.917 · 代码/模板渲染</summary>

![shot_038](shots/shot_038.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号： Ace._07 / 影石Insta360 Ace Pro 3
- 文字轨（画面内容文字/bottom）：Q Ace. / CO-ENGINEERED WITH fca

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 31%，AI 生成视频 24%，实拍 20%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 96% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#39 00:17.917–00:18.042 · 代码/模板渲染</summary>

![shot_039](shots/shot_039.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：小抖音
- 文字轨（画面内容文字/bottom）：抖音号： Ace._07 / 影石Insta360 / Ace Pro 3
- 文字轨（画面内容文字/bottom）：Q Ace. / CO-ENGINEERED WITH fca
- 文字轨（画面内容文字/middle）：Golden

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 37%，AI 生成视频 26%，实拍 24%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#40 00:18.042–00:18.167 · 代码/模板渲染</summary>

![shot_040](shots/shot_040.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro 3
- 文字轨（画面内容文字/bottom）：Q Ace. / CO-EMORED NTH
- 文字轨（画面内容文字/middle）：Golden

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 38%，AI 生成视频 24%，实拍 19%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#41 00:18.167–00:18.292 · 代码/模板渲染</summary>

![shot_041](shots/shot_041.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号：Ace._07 / 影石Insta360 Ace Pro3
- 文字轨（画面内容文字/bottom）：Q Ace. / CO-EMOMOORED NTH
- 文字轨（画面内容文字/middle）：Golden

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 39%，AI 生成视频 26%，实拍 24%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#42 00:18.292–00:18.417 · 代码/模板渲染</summary>

![shot_042](shots/shot_042.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号：Ace._07 / 影石Insta360 Ace Pro3
- 文字轨（画面内容文字/bottom）：Q Ace. / CO-EMOMORED NTH
- 文字轨（画面内容文字/middle）：Golden / <西 / W

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 41%，AI 生成视频 28%，实拍 20%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#43 00:18.417–00:18.542 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_043](shots/shot_043.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏暖
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号： Ace._07 / 影石Insta360 / Ace Pro 3
- 文字轨（字幕/bottom）：Q Ace. / CO-ENGINEERED WITH fca
- 文字轨（文字/middle）：Golden

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 27%，代码/模板渲染 26%，实拍 21%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：AI 生成

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#44 00:18.542–00:18.917 · 实拍 + 代码/剪辑叠加（文字标注、字幕、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_044](shots/shot_044.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro / 3
- 文字轨（字幕/bottom）：Q Ace. / CO-ENONODRED WT

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 64%，AI 生成视频 25%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.26、用色 293 种、平坦块 3%
  - 时域噪声 1.41、逐像素不变比例 20%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#45 00:18.917–00:19.500 · 实拍 + 代码/剪辑叠加（文字标注、字幕、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_045](shots/shot_045.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.5:1（相差 0.6 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：Ace._07 / 影石Insta360 / Ace Pro 3
- 文字轨（字幕/bottom）：Ace. / CO-ENGINEERED WITH

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 70%，AI 生成视频 19%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=3.23、用色 270 种、平坦块 0%
  - 时域噪声 2.03、逐像素不变比例 8%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#46 00:19.500–00:20.917 · 实拍 + 代码/剪辑叠加（文字标注、字幕、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_046](shots/shot_046.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.3 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: Ace._07 / 影石Insta360 / Ace Pro 3 / Q Ace.
- 文字轨（文字/bottom）：CO-ENGINEERED WITH

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 67%，AI 生成视频 21%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.57、用色 277 种、平坦块 4%
  - 时域噪声 1.37、逐像素不变比例 28%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#47 00:20.917–00:21.958 · 实拍 + 代码/剪辑叠加（字幕、图形贴片、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_047](shots/shot_047.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 画面里物体上的字（不是后期字幕）：抖音
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: Ace._07 / 影石Insta360 / Ace Pro / Q Ace.
- 文字轨（字幕/bottom）：CO-ENGINEERED WITH / Q Ace.

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 68%，AI 生成视频 21%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=4.31、用色 320 种、平坦块 2%
  - 时域噪声 1.34、逐像素不变比例 30%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#48 00:21.958–00:23.208 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注、图形贴片、花字）</summary>

![shot_048](shots/shot_048.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏暖
- 文字轨（字幕/bottom）：抖音号： Ace._07 / 影石Insta360 Ace Pro 3 / 抖音号：Ace._07
- 文字轨（字幕/bottom）：Q Ace. / CO-ENGINEERED WITH fca / CO-ENGINEERED WITH f
- 文字轨（文字/bottom）：广抖音

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 38%，AI 生成视频 25%，实拍 20%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#49 00:23.208–00:23.500 · 实拍 + 代码/剪辑叠加（文字标注、字幕、图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_049](shots/shot_049.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.4 档）；中等柔度
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号： Ace._07 / 影石Insta360 / Ace PrD 3
- 文字轨（字幕/bottom）：Q Ace. / CO-ENOINOORIT

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 46%，AI 生成视频 42%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.78、用色 373 种、平坦块 2%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#50 00:23.500–00:26.500 · 代码/模板渲染</summary>

![shot_050](shots/shot_050.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：来抖音 发现更多创作者
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/middle）：抖音号: Ace._07
- 文字轨（画面内容文字/middle）：抖音搜索 / Ace. / Q

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 80%，AI 生成视频 10%，屏幕录制/截图 6%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 4%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 77%、95% 像素仅用 7 种颜色、横竖直边 29%
  - 平坦底色上有大量细小高频细节（小字号文字/界面），像截图或文档画面
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（13%，周期 5）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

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
