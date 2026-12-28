# 这条视频是怎么做的：douyin_7706082043281665969.mp4

**怎么做的**：混合制作：实拍还是 AI 待确认 92% + 代码/模板渲染 8%

- 0:38 · 横屏 16:9 · 22 个镜头，平均 1.8 秒一个
- 判断可靠度 53%，依据：工具测量
- ⚠️ **画面还没经过看图模型**：实拍 / AI / 3D / 代码渲染只靠像素统计，平台转码后经常整体判错。先开 VLM 或让 agent 看图复核，再按这份报告去复刻
- ⚠️ 有 24 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | 实拍 9 镜（54%），待确认、AI 生成视频 12 镜（38%），待确认、代码/模板渲染 1 镜（8%）；含真实素材 9 镜（54%） | 分 7 个场景拍；AI 分 6 次生成；录屏 / 代码做动效 |
| **后期包装** | 字幕 13 句（底部，最多 1 行）：黑字、白描边、字高 4.9%；入场：直接出现×10、逐字出现×1、缩放弹出×1；花字 8 处（字号大、黄色字、多色/渐变、蓝色字、弹出入场、棕色字）：「Q初雪剪辑」、「Travel Viary」、「抖音」、「Q初雪剪辑」、「Q初雪剪辑」、「Q初雪剪辑」等；文字标注 46 处：「抖音号：7861054688」、「HOLIDAYTRAVEL 」、「ALL GREYS SHOP」、「   B          」、「抖音」、「ENJOY」等；贴纸/动图 动态贴纸/GIF 2 处；可能的音效卡点（信号候选，待确认）：文字标注出现 22 处、花字出现 2 处、字幕出现 1 处；按台词定位 6 处（换文案时跟着这句话走，不按原秒数放）：花字「Q初雪剪辑」 → 「and」开始前 0.5s、花字「Travel Viary」 → 「and」开始前 0.5s、动态贴纸/GIF → 「and」说完后 0.7s等；常驻图层 6 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音号：7861054688」 0.0–35.6s（2 段）、文字标注「ALL GREYS SHOP」 0.0–35.1s（2 段）、花字「抖音」 5.0–35.6s、文字标注「mUSIC」 7.5–32.3s（3 段）等 | 导出 `packaging/subtitles.srt` 对齐时间轴 |
| **声音配置** | 人声（真人录音）、背景音乐（115 BPM、AI 生成音乐）、音效 27 处 | 人声：自己录；配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.2s | — | 固定 | AI 生成视频 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.2 · 0.6s | — | 平滑运镜 | 实拍 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:00.8 · 0.8s | — | 平滑运镜 | 实拍 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:01.6 · 0.5s | — | 手持晃动 | 实拍 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:02.1 · 0.6s | — | 固定（主体在动） | AI 生成视频 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:02.7 · 0.4s | — | 固定 | AI 生成视频 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:03.1 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:04.2 · 1.3s | — | 平滑运镜 | 实拍 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:05.5 · 1.8s | — | 平滑运镜 | 实拍 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:07.3 · 2.9s | — | 平滑运镜 | AI 生成视频 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:10.3 · 4.9s | — | 平滑运镜 | 实拍 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:15.2 · 0.8s | — | 固定 | AI 生成视频 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:16.0 · 0.6s | — | 固定 | AI 生成视频 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:16.6 · 0.5s | — | 固定 | AI 生成视频 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:17.1 · 0.5s | — | 固定 | AI 生成视频 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:17.6 · 0.5s | — | 固定 | AI 生成视频 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:18.2 · 1.8s | — | 固定 | AI 生成视频 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:20.0 · 7.5s | — | 固定 | 实拍 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:27.5 · 4.8s | — | 固定（主体在动） | AI 生成视频 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:32.3 · 1.1s | — | 平滑运镜 | 实拍 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:33.4 · 2.5s | — | 平滑运镜 | 实拍 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:35.9 · 3.0s | — | 平滑运镜 | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）

## 拍法与打光

- 取景：景别 近景 64%、中景 34%、特写 2%；主体是画面清晰区域（没有人脸，景别为估算）
- 机位：移动机位（稳定器/手持平移） 62%、固定机位（三脚架/支架/放在桌上） 36%、手持 2%；常见运镜 摇/移
- 打光：逆光/背景比主体亮。主光 画面左侧偏前方，从上往下（顶灯/路灯/高位光源）；光比 约 1.5:1（相差 0.6 档）；中等柔度；色温偏暖（约 3000–4000K）；背景明显虚化（浅景深/人像模式）
- 调色：高饱和鲜艳；高饱和、高对比、黑位正常、整体偏暖
- 形式：手持拍物品（开箱/带货/第一视角）（人脸为主体 0%、物品/手为主体 100%、手持 64%）

<details class="ref"><summary>逐项测量与看图结果（6 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 近景 | 测量 |
| 机位 | 拍摄方式 | 混合：移动机位（稳定器/手持平移） 62%、固定机位（三脚架/支架/放在桌上） 36%、手持 2% | 测量 |
| 打光 | 软硬 | 中等柔度 | 测量 |
| 打光 | 色温 | 偏暖（约 3000–4000K） | 测量 |
| 调色 | 调色风格 | 高饱和鲜艳 | 测量 |
| 形式 | 视频形式 | 手持拍物品（开箱/带货/第一视角） | 测量 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 字幕 13 句（底部，最多 1 行）：黑字、白描边、字高 4.9%；入场：直接出现×10、逐字出现×1、缩放弹出×1
- 花字 8 处（字号大、黄色字、多色/渐变、蓝色字、弹出入场、棕色字）：「Q初雪剪辑」、「Travel Viary」、「抖音」、「Q初雪剪辑」、「Q初雪剪辑」、「Q初雪剪辑」等
- 文字标注 46 处：「抖音号：7861054688」、「HOLIDAYTRAVEL 」、「ALL GREYS SHOP」、「   B          」、「抖音」、「ENJOY」等
- 贴纸/动图 动态贴纸/GIF 2 处
- 可能的音效卡点（信号候选，待确认）：文字标注出现 22 处、花字出现 2 处、字幕出现 1 处
- 按台词定位 6 处（换文案时跟着这句话走，不按原秒数放）：花字「Q初雪剪辑」 → 「and」开始前 0.5s、花字「Travel Viary」 → 「and」开始前 0.5s、动态贴纸/GIF → 「and」说完后 0.7s等
- 常驻图层 6 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音号：7861054688」 0.0–35.6s（2 段）、文字标注「ALL GREYS SHOP」 0.0–35.1s（2 段）、花字「抖音」 5.0–35.6s、文字标注「mUSIC」 7.5–32.3s（3 段）等

<details class="ref"><summary>文字时间轴（67 条）</summary>

| 时间 | 类型 | 文字 | 样式 | 入场 / 出场 | 音效 |
|---|---|---|---|---|---|
| 0.00–4.60s | 文字标注 | 抖音号：78610546886 ⏎ Q初雪剪辑 | 青字、白描边、字高 4.5%（约 32px） | 缩小消失 | — |
| 0.00–0.20s | 文字标注 | HOLIDAYTRAVEL ⏎ RECORD | 白字、黑描边、字高 8.8%（约 64px） | 直接消失 | — |
| 0.00–24.10s | 文字标注 | ALL GREYS SHOPPING SHARING | 白字、字高 2.8%（约 20px） | 淡出（中途有弹跳/变色） | — |
| 0.50–0.60s | 文字标注 |    B              | 黑字、粗体、字高 2.2%（约 16px） | 直接出现 / 直接消失 | whoosh |
| 1.00–2.10s | 文字标注 | 抖音 | 白字、字高 10.0%（约 72px） | 直接消失 | ding |
| 1.00–3.10s | 文字标注 | ENJOY | 白字、棕描边、字高 7.6%（约 55px） | 逐字 / 缩小消失（中途有弹跳/变色） | — |
| 1.30–3.10s | 文字标注 | Live up to every trip | 白字、关键词棕色高亮、字高 5.3%（约 38px） | 逐字 / 直接消失 | ding |
| 1.50–1.60s | 花字 | Q初雪剪辑 | 黄字、字高 4.6%（约 33px） | 直接出现 / 直接消失 | — |
| 1.50–3.10s | 花字 | Travel Viary | 黄字、关键词黄色高亮、字高 23.1%（约 167px） | 逐字 / 淡出 | — |
| 2.00–2.10s | 字幕 | and | 橙字、白描边、字高 4.4%（约 32px） | 直接出现 / 直接消失 | — |
| 2.80–3.10s | 文字标注 | whet no one loks a à, mach lin wints tr  | 橙字、粗体、字高 1.8%（约 13px） | 直接出现 / 直接消失 | — |
| 3.00–3.60s | 文字标注 | Q初雪剪辑 | 白字、白描边、字高 4.4%（约 32px） | 弹出 / 直接消失 | ding |
| 3.50–4.00s | 文字标注 | 抖音 | 白字、字高 8.2%（约 59px） | 直接出现 / 缩小消失 | whoosh |
| 4.00–4.60s | 字幕 | Im  t    true | 黑字、字高 4.4%（约 32px） | 直接出现 / 直接消失 | — |
| 4.80–6.60s | 文字标注 | when no me kks a , much ln want tn eome  | 灰字、粗体、字高 1.8%（约 13px） | 直接出现 | — |
| 4.90–5.20s | 字幕 | I'm dreaming of a love that's true | 黑字、字高 4.4%（约 32px） | 直接出现 / 直接消失 | pop |
| 5.00–5.50s | 文字标注 | musIc | 青字、字高 6.0%（约 43px） | 直接出现 / 直接消失 | — |
| 5.00–35.60s | 花字 | 抖音 | 白字、关键词白色高亮、字高 7.9%（约 57px） | 直接出现 / 直接消失（中途有弹跳/变色） | — |
| 5.00–35.60s | 文字标注 | 抖音号：78610546886 ⏎ Q初雪剪辑 | 棕字、白描边、字高 4.5%（约 32px） | 直接出现 / 直接消失（中途有弹跳/变色） | — |
| 6.00–6.60s | 字幕 | warmth that stays all | 白字、白描边、字高 4.4%（约 31px） | 直接出现 | — |
| 6.50–8.30s | 字幕·跟随物体 | warmth that stays all the way through | 棕字、黑描边、关键词黑色高亮、字高 4.6%（约 33px） | 直接消失 | — |
| 7.50–14.10s | 文字标注 | mUSIC | 橙字、字高 6.9%（约 50px） | 直接出现 / 直接消失 | — |
| 7.50–8.10s | 文字标注 | m ony o ere you kow  our heartis wom out | 灰字、蓝描边、字高 2.3%（约 16px） | 直接出现 | — |
| 7.50–12.10s | 花字 | Q初雪剪辑 | 蓝字、白描边、粗体、字高 5.3%（约 38px） | 直接消失 | — |
| 7.50–9.60s | 文字标注 | when no ome looks at it, moch len wants  | 灰字、字高 1.9%（约 14px） | 直接出现 / 直接消失 | — |
| 9.00–10.10s | 文字标注 | How you fhe your lie is your boins for r | 灰字、字高 1.9%（约 14px） | 淡出 | pop |
| 12.10–14.00s | 文字标注 | when no one lboás at a, mch imn wauns to | 橙字、粗体、字高 1.8%（约 13px） | 直接出现 / 直接消失 | — |
| 13.50–18.60s | 花字 | Q初雪剪辑 | 黑字、白描边、字高 5.0%（约 36px） | 弹出 | ding |
| 14.50–15.10s | 字幕·跟随物体 | a gentle beat insidy | 白字、黑描边、字高 5.6%（约 41px） | 直接出现 / 淡出 | — |
| 15.20–18.80s | 文字标注 | mUSIC | 棕字、字高 7.8%（约 56px） | 滑入 / 直接消失 | whoosh |
| 15.30–16.60s | 字幕 | a gentle beat inside my heart | 黑字、白描边、字高 4.9%（约 35px） | 直接出现 / 直接消失 | — |
| 15.50–16.00s | 文字标注 | How you lioe your life is your be | 黑字、字高 2.1%（约 15px） | — | ding |
| 16.80–17.30s | 文字标注 | ooly o  youow  you he  o ou u by  | 黄字、字高 2.2%（约 16px） | 淡入 / 滑出 | ding |
| 17.00–19.10s | 文字标注 | when no one looks at à, much less wants  | 灰字、字高 1.8%（约 13px） | 直接消失 | ding |
| 18.50–19.20s | 文字标注 | Howe you le your lie is your boine. o mo | 黑字、粗体、字高 2.2%（约 16px） | 逐字 / 直接消失 | pop |
| 18.50–18.70s | 文字标注 | in only onoe Beore you know i, our heart | 黑字、字高 2.2%（约 16px） | 直接出现 | — |
| 19.30–20.00s | 文字标注 | SiSru | 青字、字高 7.4%（约 53px） | 直接消失 | whoosh |
| 20.00–20.10s | 字幕 | feel the | 黑字、字高 5.1%（约 37px） | 直接出现 / 直接消失 | — |
| 20.00–20.10s | 文字标注 | roo | 棕字、白底框、字高 3.1%（约 22px） | 直接出现 / 直接消失 | — |
| 20.50–22.60s | 花字 | Q初雪剪辑 | 棕字、白描边、字高 5.0%（约 36px） | 直接出现 / 淡出 | pop |
| 21.00–22.10s | 字幕 | feel the groove it's in my bones | 黑字、字高 5.1%（约 37px） | 直接出现 / 直接消失 | — |
| 24.50–24.70s | 文字标注 | ALL-GREYS | 白字、字高 3.2%（约 23px） | 直接出现 / 淡出 | pop |
| 24.50–25.60s | 文字标注 | d our bodies arr given m | 灰字、关键词灰色高亮、字高 1.8%（约 13px） | 直接出现 / 直接消失 | — |
| 24.50–24.70s | 文字标注 |  po ha  wo ou a yur bod he com po | 灰字、字高 2.2%（约 16px） | 直接出现 / 直接消失 | — |
| 25.00–25.10s | 文字标注 | nher our bearts  | 灰字、字高 1.4%（约 10px） | 直接出现 / 直接消失 | whoosh |
| 25.00–25.10s | 文字标注 |   ht   o  you o h o a po | 灰字、字高 2.2%（约 16px） | 直接出现 / 直接消失 | — |
| 25.00–27.10s | 花字 | Q初雪剪辑 | 蓝字、白描边、黑底框、字高 5.2%（约 38px） | 淡入 | — |
| 25.90–26.20s | 文字标注 | ALSG SG SIG SNG | 白字、字高 2.8%（约 20px） | 淡入 | pop |
| 26.50–32.30s | 文字标注 | mUSIC | 灰字、字高 7.5%（约 54px） | 弹出 / 直接消失（中途有弹跳/变色） | ding |
| 26.50–26.60s | 文字标注 | ALL GREYS SHOPPING SHARING | 白字、字高 2.8%（约 20px） | 直接出现 / 直接消失 | — |
| 27.00–27.10s | 文字标注 | ALG SG SI SNG | 白字、字高 2.8%（约 20px） | 直接出现 / 直接消失 | ding |
| 27.00–27.10s | 文字标注 | Howr you lhe yoor lik it your fanimen Jo | 灰字、字高 2.4%（约 17px） | 直接出现 / 直接消失 | — |
| 27.00–27.10s | 文字标注 | L our bodis are ghem to | 黑字、粗体、字高 2.1%（约 15px） | 直接出现 / 直接消失 | — |
| 27.00–27.10s | 文字标注 |  oy o Be yu   you at i wom ou a your bd  | 灰字、关键词蓝色高亮、字高 2.2%（约 16px） | 直接出现 / 直接消失 | — |
| 27.50–28.60s | 文字标注 | when no one looks at it, moch les wants  | 橙字、粗体、字高 1.8%（约 13px） | 直接出现 / 直接消失 | ding |
| 27.50–35.10s | 文字标注 | ALL GREYS SHOPPING SHARING | 白字、棕描边、字高 2.8%（约 20px） | 直接出现（中途有弹跳/变色） | — |
| 28.50–31.60s | 文字标注 | us only once. Before you know k, your he | 棕字、字高 1.8%（约 13px） | 直接出现 | — |
| 28.70–31.00s | 字幕·跟随物体 | let the bass keep f lowing on | 棕字、白描边、字高 5.3%（约 39px） | 逐字 / 淡出 | — |
| 29.00–29.10s | 文字标注 | I our bodies arr gien to | 棕字、字高 1.7%（约 12px） | — | whoosh |
| 29.00–30.60s | 花字 | Q初雪剪辑 | 棕字、字高 5.0%（约 36px） | 直接出现 | — |
| 30.50–31.60s | 文字标注 | when no one looks at it, much les wants  | 橙字、粗体、字高 1.8%（约 13px） | 直接消失 | — |
| 31.70–32.60s | 字幕 | pure good vibes | 白字、蓝描边、字高 5.5%（约 40px） | 弹出 / 淡出 | — |
| 32.90–33.10s | 字幕 | pu  s  ht | 灰字、白描边、字高 5.4%（约 39px） | 直接出现 / 直接消失 | — |
| 33.00–35.60s | 文字标注 | Q初雪剪辑 | 黑字、白描边、字高 4.6%（约 33px） | 淡入 / 直接消失 | — |
| 33.50–35.10s | 字幕 | pure good vibes all night long | 棕字、白描边、字高 4.9%（约 35px） | 直接出现 / 淡出（中途有弹跳/变色） | — |
| 34.90–36.00s | 文字标注 | mUSIC | 灰字、字高 8.1%（约 59px） | 淡入 / 滑出 | ding |
| 35.50–35.60s | 文字标注 | RECORD | 黑字、白描边、字高 8.8%（约 63px） | 直接出现 / 直接消失 | ding、pop |

</details>

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 2.80–4.10s | 动态贴纸/GIF | x25% y9% 宽10% 高18% | 在动 | 中（跨切镜不变） | ![sticker_01](packaging/sticker_01.jpg) |
| 20.10–32.20s | 动态贴纸/GIF | x0% y82% 宽15% 高18% | 在动 | 中（跨切镜不变） | ![sticker_02](packaging/sticker_02.jpg) |

| 时间 | 元素 | 跟哪句台词 |
|---|---|---|
| 1.50s | 花字「Q初雪剪辑」 | 「and」开始前 0.5s |
| 1.50s | 花字「Travel Viary」 | 「and」开始前 0.5s |
| 2.80s | 动态贴纸/GIF | 「and」说完后 0.7s |
| 7.50s | 花字「Q初雪剪辑」 | 「warmth that stays 」开始后 1.0s |
| 20.50s | 花字「Q初雪剪辑」 | 「feel the」说完后 0.4s |
| 29.00s | 花字「Q初雪剪辑」 | 「let the bass keep 」开始后 0.3s |

- 复刻：字幕文件 `packaging/subtitles.srt` 可直接导入剪辑软件换成自己的话；带样式的字幕/花字版本在 `packaging/overlays.ass`；贴纸和动图去素材库找同款

## 声音

**人声**

- 是唱的
- 来源：真人录音
- 复刻：自己录：手机或领夹麦贴近嘴，安静房间里录；台词照「内容与结构」的脚本表改写

**配乐**

- 节奏：115 BPM；F major；片尾ends_with_video
- 来源：AI 生成音乐
- 复刻：原曲倾向 AI 生成：用 Suno 等（capsule-cinema UniversalMusicGenerationTool）按风格/BPM/调性重新生成，MV 类连歌词一起按新内容写

**音效**（27 处）

<details class="ref"><summary>全部 27 处音效</summary>

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 0.46s | [试听](sfx/sfx_01.wav) | whoosh | 文字标注「   B            」出现 | 文字标注「   B            」出现 |
| 0.99s | [试听](sfx/sfx_02.wav) | ding | 文字标注「抖音」出现 | 文字标注「抖音」出现 |
| 1.25s | [试听](sfx/sfx_03.wav) | ding | 文字标注「Live up to every」出现 | 文字标注「Live up to every」出现 |
| 3.09s | [试听](sfx/sfx_04.wav) | ding | 文字标注「Q初雪剪辑」出现 | 文字标注「Q初雪剪辑」出现 |
| 3.61s | [试听](sfx/sfx_05.wav) | whoosh | 文字标注「抖音」出现 | 文字标注「抖音」出现 |
| 4.92s | [试听](sfx/sfx_06.wav) | pop | 文字标注「musIc」出现 | 字幕「I'm dreaming of 」出现 |
| 9.12s | [试听](sfx/sfx_07.wav) | pop | 文字标注「How you fhe your」出现 | 文字标注「How you fhe your」出现 |
| 13.58s | [试听](sfx/sfx_08.wav) | ding | 花字「Q初雪剪辑」出现 | 花字「Q初雪剪辑」出现 |
| 15.17s | [试听](sfx/sfx_09.wav) | whoosh | 文字标注「mUSIC」出现 | 文字标注「mUSIC」出现 |
| 15.43s | [试听](sfx/sfx_10.wav) | ding | 文字标注「How you lioe you」出现 | 文字标注「How you lioe you」出现 |
| 16.74s | [试听](sfx/sfx_11.wav) | ding | 文字标注「ooly o  youow  y」出现 | 文字标注「ooly o  youow  y」出现 |
| 17.01s | [试听](sfx/sfx_12.wav) | ding | 文字标注「when no one look」出现 | 文字标注「when no one look」出现 |
| 18.58s | [试听](sfx/sfx_13.wav) | pop | 文字标注「Howe you le your」出现 | 文字标注「Howe you le your」出现 |
| 19.26s | [试听](sfx/sfx_14.wav) | whoosh | 文字标注「SiSru」出现 | 文字标注「SiSru」出现 |
| 20.41s | [试听](sfx/sfx_15.wav) | pop | 花字「Q初雪剪辑」出现 | 花字「Q初雪剪辑」出现 |
| 21.72s | [试听](sfx/sfx_16.wav) | ding | — | — |
| 24.60s | [试听](sfx/sfx_17.wav) | pop | 文字标注「ALL-GREYS」出现 | 文字标注「ALL-GREYS」出现 |
| 25.14s | [试听](sfx/sfx_18.wav) | whoosh | 文字标注「nher our bearts 」出现 | 文字标注「nher our bearts 」出现 |
| 25.93s | [试听](sfx/sfx_19.wav) | pop | 文字标注「ALSG SG SIG SNG」出现 | 文字标注「ALSG SG SIG SNG」出现 |
| 26.45s | [试听](sfx/sfx_20.wav) | ding | 文字标注「mUSIC」出现 | 文字标注「mUSIC」出现 |
| 26.97s | [试听](sfx/sfx_21.wav) | ding | 文字标注「ALG SG SI SNG」出现 | 文字标注「ALG SG SI SNG」出现 |
| 27.50s | [试听](sfx/sfx_22.wav) | ding | 文字标注「when no one look」出现 | 文字标注「when no one look」出现 |
| 29.07s | [试听](sfx/sfx_23.wav) | whoosh | 文字标注「I our bodies arr」出现 | 文字标注「I our bodies arr」出现 |
| 34.84s | [试听](sfx/sfx_24.wav) | ding | — | 文字标注「mUSIC」出现 |
| 35.11s | [试听](sfx/sfx_25.wav) | whoosh | — | — |
| 35.36s | [试听](sfx/sfx_26.wav) | ding | — | 文字标注「RECORD」出现 |
| 35.63s | [试听](sfx/sfx_27.wav) | pop | — | 文字标注「RECORD」出现 |

</details>

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -13.7 dBFS，峰值 -0.1 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 7.9dB，镜头内 6.0dB）
- 人声占 63% 时长，基频约 177.8Hz
- 人声来源：真人录音（真人录音 73%，TTS 配音 20%，AI 视频原生对白（随画面生成） 7%）
  - 54% 的画面偏实拍（还没看图确认）：人声多为同期录音或真人配音
- 速度也可能是 57.4/229.7 BPM；配乐占 95% 时长（0.0–36.94s）；段落变化点 6.5s, 34.0s；45% 的切点落在节拍上（随机约 25%）
- 配乐来源：AI 生成音乐（AI 生成音乐 52%，现成知名歌曲 26%，现成曲库配乐 22%）
  - 整片音乐不间断，人声是唱的（持续音高占比 0.42）：像一首带人声的歌/音乐 MV，AI 歌概率高（未开 VLM，按 MV 先验但降权）
  - 音乐与视频同时收尾：按片长剪辑或定制过（两种来源都可能，弱证据）
  - 确认方法：在抖音/小红书原视频页面看音乐标签：显示歌名 → 现成曲目；显示「@作者创作的原声」→ 作者自己上传（MV 类多为 AI 歌）
  - 确认方法：用汽水音乐/QQ 音乐「听歌识曲」或 ACRCloud 识别：识别得到就是现成歌曲
- 音效来源：实拍同期声（实拍同期声 65%，音效库/剪辑软件后期添加 24%，AI 视频模型随画面生成（原生音频） 12%）
  - 画面以实拍为主：环境声多为同期声

</details>

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL 等）时，设置 REA_VLM_BASE_URL、REA_VLM_API_KEY、REA_VLM_MODEL。配好后加 --vlm 重跑）：实拍 / AI / 3D 的区分只靠信号取证，建议配置多模态模型后加 --vlm 重跑，或由 agent 看图复核
- 镜头 #1（0.0–0.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #2（0.2–0.8s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #3（0.8–1.6s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #4（1.6–2.1s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #5（2.1–2.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（2.7–3.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #7（3.1–4.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #8（4.2–5.5s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #9（5.5–7.3s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #10（7.3–10.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #11（10.3–15.2s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #12（15.2–16.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #13（16.0–16.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #14（16.6–17.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #15（17.1–17.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #16（17.6–18.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #17（18.2–20.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #18（20.0–27.5s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #19（27.5–32.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #20（32.3–33.4s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #21（33.4–35.9s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 声音没有 AI 听过：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像AI 生成音乐（52%），确认方法见「声音」

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「桌拍 / 开箱 / 带货」。按下面的顺序做，每步要的细节在后面对应的小节里。另有 38% 的时长是「AI 音乐 MV」，步骤里一起列了。

1. **写内容**：照分镜表的 22 个镜头逐镜写自己的画面
2. **备素材**：画面里的真实素材（实拍视频素材）要拿到原文件，清单见「要准备的素材」
3. **补提示词**：这次没开看图，生成单元里的镜头描述是空的；先让 agent 看图补写
4. **AI 生成**：6 次生成（共 15 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
5. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
6. **拍摄**：7 个场景，同一场景的镜头一起拍；以近景为主；光：逆光/背景比主体亮，物品背对窗户，正面放反光板或白卡补光；调色高饱和鲜艳（机位清单在「拍摄」）
7. **动效画面**：让 agent 出一版能改的工程，在它上面换文字和画面，不要从零写；第一版只是起点，和原片差在哪见「代码合成」
8. **配音**：原片是真人录音；自己录或用 TTS 配
9. **剪辑**：按分镜表的顺序和时长剪，原片 22 个镜头、平均 1.8 秒一刀；10 处转场在「剪辑」
10. **字幕和花字**：字幕导入 `packaging/subtitles.srt` 换成自己的话，样式：黑字、白描边；花字 8 处、贴纸/动图 2 处；时间和样式在「剪辑包装层」
11. **配乐**：找同速度、同情绪的曲子（来源AI 生成音乐（倾向，待确认），约 115 BPM，F 大调）
12. **音效**：27 处，按「声音」里的时间点从音效库找同类的放上
13. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #2（成片 0.57s）
- 布光：夜景/弱光环境光，没有专门补光，主光正面，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 拉：镜头 #2，成片 0.57s，建议拍 2.6s

**S2**：镜头 #3、#4（成片 1.3s）
- 布光：正面柔光（平光），主光正面，偏暖（约 3000–4000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 固定：镜头 #3，成片 0.82s，建议拍 2.8s
- 机位 特写 · 手持 · 固定：镜头 #4，成片 0.48s，建议拍 2.5s

**S3**：镜头 #8（成片 1.33s）
- 布光：逆光/背景比主体亮，主光正面，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 推：镜头 #8，成片 1.33s，建议拍 3.3s

**S4**：镜头 #9（成片 1.83s）
- 布光：逆光/背景比主体亮，主光画面左侧偏前方，偏暖（约 3000–4000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 推：镜头 #9，成片 1.83s，建议拍 3.8s

**S5**：镜头 #11、#21（成片 7.48s）
- 布光：逆光/背景比主体亮，主光画面右侧偏前方，中性（约 5000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 拉：镜头 #21，成片 2.55s，建议拍 4.5s
- 机位 近景 · 移动机位（稳定器/手持平移） · 摇/移：镜头 #11，成片 4.93s，建议拍 6.9s

**S6**：镜头 #18（成片 7.5s）
- 布光：逆光/背景比主体亮，主光画面左侧偏前方，偏暖（约 3000–4000K）
- 机位 近景 · 固定机位（三脚架/支架/放在桌上） · 固定：镜头 #18，成片 7.5s，建议拍 9.5s

**S7**：镜头 #20（成片 1.1s）
- 布光：彩色氛围光（RGB 灯 / 霓虹），主光画面左侧偏前方，偏暖（约 3000–4000K）
- 机位 近景 · 移动机位（稳定器/手持平移） · 拉：镜头 #20，成片 1.1s，建议拍 3.1s

器材（按测得的光线推的）：
- 物品背对窗户，正面放反光板或白卡补光

### AI 生成

**分 6 次生成，共 15 秒**

> ⚠️ G1、G2、G3、G4、G5、G6 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1 | 0.0–0.2s | 生成 4s，剪到 0.2s | 参考图 |
| G2 | #5–#7 | 2.1–4.2s | 生成 4s，剪到 2.1s | 参考图 |
| G3 | #10 | 7.3–10.3s | 生成 4s，剪到 2.9s | 参考图 |
| G4 | #12、#13 | 15.2–16.6s | 生成 4s，剪到 1.4s | 参考图 |
| G5 | #14–#17 | 16.6–20.0s | 生成 4s，剪到 3.4s | 参考图 |
| G6 | #19 | 27.5–32.3s | 4.8s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播是真人录的：单独录好再混进去，不让视频模型生成，方便改文案和卡时间
- 包装层：生成镜头上的文字标注、花字、字幕、贴纸属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（12 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #1 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_001_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot001.png` |
| #5 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_005_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot005.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #7 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
| #10 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_013_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot013.png` |
| #14 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_014_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot014.png` |
| #15 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_015_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot015.png` |
| #16 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_016_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot016.png` |
| #17 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_017_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot017.png` |
| #19 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_019_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot019.png` |

- **#1 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中
- **#7 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中，镜头推
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头拉
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#13 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#14 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#15 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#16 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#17 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#19 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧

</details>

<details><summary>G1 · 镜头 #1 · 0.2s</summary>

- 参考图：原片镜头 #1 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, soft light, warm tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #5–#7 · 2.1s</summary>

- 参考图：原片镜头 #5、#6、#7 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, soft light, warm tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.633, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.033, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #10 · 2.9s</summary>

- 参考图：原片镜头 #10 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, soft light, warm tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #12、#13 · 1.4s</summary>

- 参考图：原片镜头 #12、#13 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, soft light, warm tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.833, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #14–#17 · 3.4s</summary>

- 参考图：原片镜头 #14、#15、#16、#17 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, soft light, warm tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.533, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.066, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.599, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #19 · 4.8s</summary>

- 参考图：原片镜头 #19 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; coloured ambient light, soft light, warm tones, background clearly blurred.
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

- 段1：镜头 #22（35.9–38.9s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 界面/文档：HTML/CSS 按截图还原卡片和版式（圆角、阴影、字号），元素用 spring() 进场；真界面可直接录屏

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #22 | 35.9–38.9s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0a0f1c · #171a2b #2c2f3e #4c4f5c #717279 · 前景 #f6f5f7 #98959b #63626a #f4ba47 | 来抖音 发现更多创作者 / 抖音 / 抖音号：78610546886 |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #22 | 35.9–38.9s | #0d1019 | #7a7c82，中心 (0.38, 0.44)，半径 0.11 | #f0c14d #867e78 #f6f7f5 | 8 | 0.25 0.10 0.75 0.57 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #22 35.9–38.9s · 0 个</summary>

![#22 35.9–38.9s](shots/shot_022_strip.jpg)

- 背景 #0a0f1c；其他主色 #171a2b #2c2f3e #4c4f5c #717279；前景（画上去的那层）#f6f5f7 #98959b #63626a #f4ba47
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#22 35.9–38.9s](shots/shot_022_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #f9cace · 文字「抖音号：78610546886 / 抖音搜索 / 初雪剪辑」 · [截图](shots/shot_022_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 50%–62%，y 48%–55% · #888993 · 文字「初雪剪辑」 · [截图](shots/shot_022_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #73747c · 文字「来抖音 发现更多创作者」 · [截图](shots/shot_022_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：每分钟 32.4 刀，实拍镜头平均 2.35s；机位/场景 4 个；同机位跳切 0 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 46%；50% 的切点落在说话停顿处；转场 硬切×11、闪亮切×1、跳剪×2、推移×4、甩镜×1、划像×2

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 0.6–0.8s | #3 | 甩镜，向下，0.2 秒 |
| 1.9–2.3s | #5 | 划像，0.4 秒 |
| 2.6–2.8s | #6 | 划像，向左，0.1 秒 |
| 3.1–3.6s | #7 | 闪亮切，0.5 秒 |
| 5.4–5.8s | #9 | 推移，向右，新旧画面一起移动，0.3 秒 |
| 7.1–7.3s | #10 | 推移，向下，新画面滑入盖住旧画面，0.3 秒 |
| 9.8–10.7s | #11 | 推移，向右，新旧画面一起移动，0.9 秒 |
| 20.0–20.4s | #18 | 推移，向下，新画面滑入盖住旧画面，0.4 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:00.200 · AI 生成视频 + 代码/剪辑叠加（文字标注、标题）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；硬光（明暗分界清楚）；色调偏暖
- 文字轨（文字/bottom）：ALL GREYS SHOPPING SHARING
- 文字轨（文字/middle）：HOLIDAYTRAVEL
- 文字轨（文字/middle）：RECORD
- 文字轨（标题/top）：抖音号：78610546886

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，静帧停留 31%，实拍 9%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 73% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈照片/视频特征：噪声 σ=0.38、用色 200 种、平坦块 2%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin、Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#2 00:00.200–00:00.767 · 实拍 + 代码/剪辑叠加（字幕、标题）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；夜景/弱光环境光，没有专门补光；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.4 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING /    B             
- 文字轨（标题/top）：抖音号:78610546886
- 文字轨（标题/top）：Q初雪剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 41%，AI 生成视频 39%，3D 渲染 9%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.50、用色 123 种、平坦块 11%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#3 00:00.767–00:01.583 · 实拍 + 代码/剪辑叠加（文字标注、字幕、标题）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；中等柔度
- 文字轨（文字/bottom）：ALL GREYS SHOPPING SHARING
- 文字轨（字幕/middle）：ENJ / ENJOY
- 文字轨（文字/middle）：Travel Viary
- 文字轨（文字/middle）：e up to every trip

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 55%，AI 生成视频 21%，3D 渲染 12%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 190 种、平坦块 4%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.38、逐像素不变比例 26%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#4 00:01.583–00:02.067 · 实拍 + 代码/剪辑叠加（字幕、文字标注、标题、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：特写；手持；高调光（整体明亮、几乎没有暗部）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.3 档）；硬光（明暗分界清楚）
- 文字轨（字幕/bottom）：and / ALL GREYS SHOPPING SHARING
- 文字轨（文字/middle）：ENJOY
- 文字轨（文字/middle）：Travel Viary
- 文字轨（文字/middle）：Live up to every trip

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 44%，AI 生成视频 40%，3D 渲染 7%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 152 种、平坦块 3%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#5 00:02.067–00:02.700 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、标题、花字）</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（字幕/bottom）：I'm dreamips / ALL SYILG GNG
- 文字轨（文字/middle）：ENJOY
- 文字轨（文字/middle）：Travel Diany
- 文字轨（文字/middle）：Live up to every trip

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，实拍 31%，3D 渲染 18%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 161 种、平坦块 18%
  - 经过平台二次转码（Douyin、Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#6 00:02.700–00:03.100 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、标题、花字、动态贴纸/GIF）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（字幕/bottom）：I'm dreaming of a lougtha / ALL GREYS SHOPPING SHARING
- 文字轨（文字/bottom）：whet no one loks a à, mach lin wints tr 
- 文字轨（文字/middle）：ENJOY
- 文字轨（文字/middle）：Travel Diary

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 41%，实拍 34%，3D 渲染 13%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.15、用色 152 种、平坦块 15%
  - 经过平台二次转码（Douyin、Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#7 00:03.100–00:04.167 · AI 生成视频 + 代码/剪辑叠加（字幕、标题、动态贴纸/GIF）</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（字幕/bottom）：I'm dreaming of a love that's tru / ALL GREYS SHOPPING SHARING / Im  t    true
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号：78610546886 / Q初雪剪辑
- 文字轨（标题/top）：Q初雪剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.72、用色 175 种、平坦块 5%
  - 经过平台二次转码（Douyin、Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#8 00:04.167–00:05.500 · 实拍 + 代码/剪辑叠加（字幕、标题、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.4 档）；硬光（明暗分界清楚）
- 文字轨（字幕/bottom）：Imt      rue / ALL GREYS SHOPPING SHARING / 抖音 / I'm dreaming of a love that's true
- 文字轨（字幕/bottom）：when no me kks a , much ln want tn eome  / Q初雪剪辑
- 文字轨（标题/top）：抖音号：78610546886 / musIc
- 文字轨（标题/top）：Q初雪剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 57%，AI 生成视频 31%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 174 种、平坦块 4%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 0.94、逐像素不变比例 41%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#9 00:05.500–00:07.333 · 实拍 + 代码/剪辑叠加（字幕、文字标注、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光画面左侧偏前方；光比约 1.5:1（相差 0.6 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 小抖音 / warmthChat st / warmth that stays all
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 / 抖音号:78610546886
- 文字轨（文字/bottom）：Q初雪剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 56%，AI 生成视频 32%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.33、用色 182 种、平坦块 5%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 0.91、逐像素不变比例 44%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#10 00:07.333–00:10.267 · AI 生成视频 + 代码/剪辑叠加（字幕、花字）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏暖
- 文字轨（字幕/bottom）：抖音 / warmth that stays all the way through / 小抖音
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 /  ony o Be you kow  you lat is wo ou a yo / when no se loks at it, moch len wants to
- 文字轨（文字/bottom）：Q初雪剪辑
- 文字轨（标题/top）：mIUSLC / mUSIC

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 41%，实拍 39%，3D 渲染 10%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 138 种、平坦块 12%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#11 00:10.267–00:15.200 · 实拍 + 代码/剪辑叠加（字幕、标题、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光画面右侧偏前方；光比约 1.5:1（相差 0.5 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / no more logely / no more lonely nightsa / no more lonely nights apart
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 / 抖音号:78610546886 / ALL GHEYS SHOPPING SHARING
- 文字轨（文字/bottom）：Q初雪剪辑
- 文字轨（标题/top）：mUSIC / musiC / music

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 49%，AI 生成视频 37%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 135 种、平坦块 4%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#12 00:15.200–00:16.033 · AI 生成视频 + 代码/剪辑叠加（字幕、标题、图形贴片、花字）</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏暖
- 文字轨（字幕/bottom）：抖音 / a gentle beat inside my heart / 小抖音
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 / How you lioe your life is your be
- 文字轨（文字/bottom）：Q初雪剪辑
- 文字轨（标题/top）：mUSIC

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.43、用色 168 种、平坦块 2%
  - 经过平台二次转码（Douyin、Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#13 00:16.033–00:16.583 · AI 生成视频 + 代码/剪辑叠加（字幕、花字）</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏暖
- 文字轨（字幕/bottom）：抖音 / a gentle beat inside my heart
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886
- 文字轨（文字/bottom）：Q初雪剪辑
- 文字轨（标题/top）：mUsiC

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.34、用色 147 种、平坦块 3%
  - 经过平台二次转码（Douyin、Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#14 00:16.583–00:17.117 · AI 生成视频 + 代码/剪辑叠加（字幕、标题、花字）</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏暖
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 / ooly o  youow  you he  o ou u by  / wben no one looks at i, imch les wants t
- 文字轨（文字/bottom）：Q初雪剪辑
- 文字轨（标题/top）：mUSIC

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 144 种、平坦块 2%
  - 经过平台二次转码（Douyin、Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#15 00:17.117–00:17.650 · AI 生成视频 + 代码/剪辑叠加（字幕、标题、花字）</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏暖
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 / when no one looks at it mch les wans to 
- 文字轨（文字/bottom）：Q初雪剪辑
- 文字轨（标题/top）：mUSIC

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.37、用色 144 种、平坦块 2%
  - 经过平台二次转码（Douyin、Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#16 00:17.650–00:18.183 · AI 生成视频 + 代码/剪辑叠加（字幕、标题、图形贴片、花字）</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏暖
- 文字轨（文字/bottom）：小抖音
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 / when no one looks at à, much less wants 
- 文字轨（文字/bottom）：Q初雪剪辑
- 文字轨（标题/top）：mUSIC

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.37、用色 145 种、平坦块 2%
  - 经过平台二次转码（Douyin、Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#17 00:18.183–00:19.967 · AI 生成视频 + 代码/剪辑叠加（字幕、标题、花字）</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏暖
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 / Howe you le your lie is your boine. o mo / in only onoe Beore you know i, our heart
- 文字轨（文字/bottom）：Q初雪剪辑
- 文字轨（标题/top）：mUSIC / SiSru

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 158 种、平坦块 3%
  - 经过平台二次转码（Douyin、Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#18 00:19.967–00:27.467 · 实拍 + 代码/剪辑叠加（字幕、标题、花字、动态贴纸/GIF）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；固定机位（三脚架/支架/放在桌上）；逆光/背景比主体亮；主光画面左侧偏前方；光比约 1.7:1（相差 0.8 档）；中等柔度
- 画面里物体上的字（不是后期字幕）：小抖音、feel the、roo
- 文字轨（字幕/bottom）：小抖音 / feel the / roo / 抖音
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 / 抖音号:78610546886 / d our bodies are givem to
- 文字轨（文字/bottom）：Q初雪剪辑
- 文字轨（标题/top）：music

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 57%，AI 生成视频 30%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.53、用色 155 种、平坦块 2%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 0.88、逐像素不变比例 48%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#19 00:27.467–00:32.267 · AI 生成视频 + 代码/剪辑叠加（字幕、标题、花字、动态贴纸/GIF）</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏暖
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 /   y    s    d  a  / when no one looks at it, moch les wants 
- 文字轨（文字/bottom）：Q初雪剪辑
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（标题/top）：mUSIC

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 44%，实拍 36%，3D 渲染 9%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 308 种、平坦块 2%
  - 经过平台二次转码（Douyin、Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#20 00:32.267–00:33.367 · 实拍 + 代码/剪辑叠加（字幕、文字标注、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；彩色氛围光（RGB 灯 / 霓虹）；主光画面左侧偏前方；光比约 1.6:1（相差 0.6 档）；中等柔度
- 文字轨（字幕/bottom）：抖音 / pure good vibes / pu  s  ht
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 / 抖音号:78610546886
- 文字轨（文字/bottom）：Q初雪剪辑

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 60%，AI 生成视频 22%，3D 渲染 8%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.42、用色 253 种、平坦块 2%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.25、逐像素不变比例 31%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#21 00:33.367–00:35.917 · 实拍 + 代码/剪辑叠加（字幕、文字标注、标题、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；彩色氛围光（RGB 灯 / 霓虹）；主光画面右侧偏前方；光比约 1.5:1（相差 0.6 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：卜抖音 / pure good vibes all night long / 抖音
- 文字轨（字幕/bottom）：ALL GREYS SHOPPING SHARING / 抖音号：78610546886 / AL SRG SNL SNG
- 文字轨（文字/bottom）：Q初雪剪辑
- 文字轨（字幕/middle）：HOLIDAYTRAVEL / HOLIDAY TRAVEL / RECORD

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 60%，AI 生成视频 29%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.43、用色 185 种、平坦块 3%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 0.99、逐像素不变比例 42%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#22 00:35.917–00:38.867 · 代码/模板渲染</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：来抖音 发现更多创作者
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/middle）：抖音号：78610546886
- 文字轨（画面内容文字/middle）：抖音搜索 / 初雪剪辑 / Q

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 79%，AI 生成视频 10%，屏幕录制/截图 7%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 4%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 76%、95% 像素仅用 8 种颜色、横竖直边 28%
  - 平坦底色上有大量细小高频细节（小字号文字/界面），像截图或文档画面
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（16%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

### 元数据线索

- 编码器：`Lavf58.76.100`
- platform：Douyin, Douyin/TikTok

### 说明

- 确定性取证对「是否在动、是否整图推拉、是否渲染纹理、是否 24→30 帧率转换」很可靠；对实拍 / AI / 3D 的区分要靠看图（看图模型或 AI 助手复核），最好再自己对照截图看一眼。
- 元数据经平台转码常被清除，缺失不代表没有。
- 完整数据在 `breakdown.json`；给模型读的拆片包从 `VIDEO.md` 开始。

---

由 [REA-VIDEO](https://github.com/JuneYaooo/rea-video) 生成 · https://github.com/JuneYaooo/rea-video
