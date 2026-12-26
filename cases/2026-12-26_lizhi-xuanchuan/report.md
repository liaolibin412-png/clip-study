# 这条视频是怎么做的：douyin_7719866802738729913.mp4

**怎么做的**：混合制作：AI 生成视频 34% + 实拍 22% + 3D 渲染 20% + 代码/模板渲染 19% + 静态图 + 推拉动效 5%（其中 42% 时长实拍还是 AI 证据不足，待确认）

- 1:30 · 横屏 16:9 · 62 个镜头，平均 1.5 秒一个
- 判断可靠度 57%，依据：工具测量 + AI 助手看图复核 10 镜
- ⚠️ 有 49 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | AI 生成视频 29 镜（34%），待确认、实拍 13 镜（22%），待确认、3D 渲染 12 镜（20%）、代码/模板渲染 7 镜（19%）、静态图 + 推拉动效 1 镜（5%）；含真实素材 13 镜（22%） | 分 13 个场景拍；AI 分 15 次生成；录屏 / 代码做动效；一张图做静帧或推拉 |
| **后期包装** | 字幕 18 句（中部，最多 1 行）：灰字、关键词灰色高亮、字高 4.4%；入场：直接出现×6、缩放弹出×4、滑入×3、淡入×2、逐字出现×2；花字 13 处（字号大、蓝色字、多色/渐变、弹出入场、粗描边、红色字、倾斜、棕色字、橙色字）：「Q杜导来啦」、「GeekDirector」、「Staff」、「away when the 」、「915.2」、「Q杜导来啦」等；文字标注 62 处（其中 2 个跟着物体移动）：「A FILM BY Geek」、「GeekDirector」、「光」、「Q杜导来啦」、「Neon lights fl」、「哪束光照亮前行方向」等；贴纸/动图 动态贴纸/GIF 4 处、静态贴纸/图片 1 处；音效卡点：切镜 1 处、字幕出现 1 处；按台词定位 6 处（换文案时跟着这句话走，不按原秒数放）：花字「Staff」 → 「The crowd is hurry」开始后 1.3s、花字「away when the 」 → 「The crowd is hurry」开始后 1.7s、动态贴纸/GIF → 「The city's pulse n」开始后 0.4s等；常驻图层 9 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「A FILM BY Geek」 0.5–83.6s（6 段）、文字标注「Q杜导来啦」 5.0–83.1s（6 段）、动态贴纸/GIF 12.6–14.9s、动态贴纸/GIF 12.6–14.9s等 | 导出 `packaging/subtitles.srt` 对齐时间轴 |
| **声音配置** | 背景音乐（140 BPM、待确认）、音效 3 处 | 配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 1.6s | — | 平滑运镜 | 实拍 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:01.6 · 0.5s | — | 固定 | 代码/模板渲染 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:02.1 · 1.2s | — | 固定 | 代码/模板渲染 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:03.3 · 1.6s | — | 平滑运镜 | 3D 渲染 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:04.9 · 0.6s | — | 平滑运镜 | AI 生成视频 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:05.6 · 1.3s | — | 固定 | AI 生成视频 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:06.8 · 3.5s | — | 平滑运镜 | AI 生成视频 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:10.3 · 1.0s | — | 固定 | 实拍 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:11.4 · 0.1s | — | 固定 | AI 生成视频 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:11.5 · 0.2s | — | 固定 | AI 生成视频 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:11.7 · 0.2s | — | 固定 | AI 生成视频 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:11.8 · 0.2s | — | 固定 | AI 生成视频 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:12.0 · 0.5s | — | 固定 | AI 生成视频 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:12.5 · 0.4s | — | 固定 | AI 生成视频 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:12.9 · 2.2s | — | 平滑运镜 | 3D 渲染 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:15.0 · 1.7s | — | 平滑运镜 | 3D 渲染 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:16.7 · 2.2s | — | 平滑运镜 | 代码/模板渲染 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:18.9 · 1.9s | — | 平滑运镜 | AI 生成视频 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:20.8 · 0.6s | — | 平滑运镜 | AI 生成视频 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:21.4 · 0.6s | — | 平滑运镜 | 实拍 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:22.0 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:23.1 · 0.8s | — | 固定 | AI 生成视频 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:23.9 · 1.2s | — | 固定 | AI 生成视频 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:25.1 · 1.0s | — | 固定 | AI 生成视频 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:26.1 · 4.2s | — | 固定 | 代码/模板渲染 |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:30.3 · 1.8s | — | 固定 | 3D 渲染 |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:32.0 · 2.4s | — | 平滑运镜 | 实拍 |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:34.4 · 2.5s | — | 平滑运镜 | AI 生成视频 |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:36.9 · 1.8s | — | 平滑运镜 | 实拍 |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:38.8 · 3.1s | — | 平滑运镜 | 3D 渲染 |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:41.8 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:42.9 · 1.4s | — | 平滑运镜 | AI 生成视频 |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:44.2 · 4.2s | — | 固定 | 代码/模板渲染 |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:48.4 · 3.8s | — | 平滑运镜 | AI 生成视频 |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:52.2 · 1.1s | — | 平滑运镜 | 实拍 |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:53.3 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:54.1 · 1.0s | — | 平滑运镜 | 3D 渲染 |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:55.1 · 1.2s | — | 平滑运镜 | AI 生成视频 |
| 39 | ![#39](shots/shot_039_first.jpg) | 0:56.3 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 40 | ![#40](shots/shot_040_first.jpg) | 0:57.4 · 1.2s | — | 平滑运镜 | AI 生成视频 |
| 41 | ![#41](shots/shot_041_first.jpg) | 0:58.6 · 0.8s | — | 固定（主体在动） | 3D 渲染 |
| 42 | ![#42](shots/shot_042_first.jpg) | 0:59.5 · 4.2s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 43 | ![#43](shots/shot_043_first.jpg) | 1:03.6 · 0.4s | — | 固定 | 3D 渲染 |
| 44 | ![#44](shots/shot_044_first.jpg) | 1:04.0 · 0.4s | — | 固定（主体在动） | AI 生成视频 |
| 45 | ![#45](shots/shot_045_first.jpg) | 1:04.4 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 46 | ![#46](shots/shot_046_first.jpg) | 1:04.8 · 0.4s | — | 固定（主体在动） | AI 生成视频 |
| 47 | ![#47](shots/shot_047_first.jpg) | 1:05.2 · 1.0s | — | 平滑运镜 | 实拍 |
| 48 | ![#48](shots/shot_048_first.jpg) | 1:06.3 · 1.3s | — | 平滑运镜 | 实拍 |
| 49 | ![#49](shots/shot_049_first.jpg) | 1:07.6 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 50 | ![#50](shots/shot_050_first.jpg) | 1:08.7 · 0.7s | — | 平滑运镜 | 实拍 |
| 51 | ![#51](shots/shot_051_first.jpg) | 1:09.4 · 1.0s | — | 平滑运镜 | 3D 渲染 |
| 52 | ![#52](shots/shot_052_first.jpg) | 1:10.4 · 0.9s | — | 平滑运镜 | 实拍 |
| 53 | ![#53](shots/shot_053_first.jpg) | 1:11.3 · 0.9s | — | 平滑运镜 | AI 生成视频 |
| 54 | ![#54](shots/shot_054_first.jpg) | 1:12.2 · 0.8s | — | 平滑运镜 | 3D 渲染 |
| 55 | ![#55](shots/shot_055_first.jpg) | 1:13.0 · 1.4s | — | 平滑运镜 | AI 生成视频 |
| 56 | ![#56](shots/shot_056_first.jpg) | 1:14.3 · 1.5s | — | 平滑运镜 | 3D 渲染 |
| 57 | ![#57](shots/shot_057_first.jpg) | 1:15.8 · 2.4s | — | 固定 | 3D 渲染 |
| 58 | ![#58](shots/shot_058_first.jpg) | 1:18.2 · 2.3s | — | 平滑运镜 | 实拍 |
| 59 | ![#59](shots/shot_059_first.jpg) | 1:20.5 · 1.9s | — | 平滑运镜 | 实拍 |
| 60 | ![#60](shots/shot_060_first.jpg) | 1:22.4 · 2.9s | — | 固定 | 实拍 |
| 61 | ![#61](shots/shot_061_first.jpg) | 1:25.2 · 2.2s | — | 固定 | 代码/模板渲染 |
| 62 | ![#62](shots/shot_062_first.jpg) | 1:27.4 · 3.0s | — | 固定（主体在动） | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）；人脸检测器在这些镜头看到脸（真人或角色）：#34、#40、#50

## 拍法与打光

- 取景：景别 中景 68%、近景 23%、全景 6%；主体是画面清晰区域（没有人脸，景别为估算）
- 机位：移动机位（稳定器/手持平移） 80%、固定机位（三脚架/支架/放在桌上） 20%；常见运镜 推
- 打光：正面柔光（平光）。主光 正面（光从镜头方向来，主体两侧亮度接近），从上往下（顶灯/路灯/高位光源）；光比 约 1.1:1（相差 0.2 档）；柔光（明暗过渡宽）；色温偏冷（日光/冷白 LED）；背景明显虚化（浅景深/人像模式）
- 调色：自然（接近原色）；饱和度正常、对比正常、黑位正常、整体偏冷
- 形式：手持拍物品（开箱/带货/第一视角）（人脸为主体 13%、物品/手为主体 87%、手持 80%）

<details class="ref"><summary>逐项测量与看图结果（6 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 中景 | 测量 |
| 机位 | 拍摄方式 | 移动机位（稳定器/手持平移） | 测量 |
| 打光 | 软硬 | 柔光（明暗过渡宽） | 测量 |
| 打光 | 色温 | 偏冷（日光/冷白 LED） | 测量 |
| 调色 | 调色风格 | 自然（接近原色） | 测量 |
| 形式 | 视频形式 | 手持拍物品（开箱/带货/第一视角） | 测量 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 字幕 18 句（中部，最多 1 行）：灰字、关键词灰色高亮、字高 4.4%；入场：直接出现×6、缩放弹出×4、滑入×3、淡入×2、逐字出现×2
- 花字 13 处（字号大、蓝色字、多色/渐变、弹出入场、粗描边、红色字、倾斜、棕色字、橙色字）：「Q杜导来啦」、「GeekDirector」、「Staff」、「away when the 」、「915.2」、「Q杜导来啦」等
- 文字标注 62 处（其中 2 个跟着物体移动）：「A FILM BY Geek」、「GeekDirector」、「光」、「Q杜导来啦」、「Neon lights fl」、「哪束光照亮前行方向」等
- 贴纸/动图 动态贴纸/GIF 4 处、静态贴纸/图片 1 处
- 音效卡点：切镜 1 处、字幕出现 1 处
- 按台词定位 6 处（换文案时跟着这句话走，不按原秒数放）：花字「Staff」 → 「The crowd is hurry」开始后 1.3s、花字「away when the 」 → 「The crowd is hurry」开始后 1.7s、动态贴纸/GIF → 「The city's pulse n」开始后 0.4s等
- 常驻图层 9 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「A FILM BY Geek」 0.5–83.6s（6 段）、文字标注「Q杜导来啦」 5.0–83.1s（6 段）、动态贴纸/GIF 12.6–14.9s、动态贴纸/GIF 12.6–14.9s等

<details class="ref"><summary>文字时间轴（93 条）</summary>

| 时间 | 类型 | 文字 | 样式 | 入场 / 出场 | 音效 |
|---|---|---|---|---|---|
| 0.50–2.10s | 花字 | Q杜导来啦 | 蓝字、白描边、粗体、字高 4.6%（约 33px） | 滑入 / 滑出 | — |
| 0.50–24.10s | 文字标注 | A FILM BY ⏎ GeekDirector | 白字、字高 3.2%（约 23px） | 逐字 / 直接消失（中途有弹跳/变色） | — |
| 0.50–1.10s | 文字标注 | GeekDirector | 黑字、字高 2.6%（约 19px） | 弹出 / 直接消失 | — |
| 2.50–13.50s | 花字 | GeekDirector | 灰字、关键词白色高亮、字高 2.4%（约 17px） | 弹出 / 缩小消失（中途有弹跳/变色） | — |
| 3.40–5.00s | 文字标注 | 光 | 橙字、字高 11.8%（约 85px） | 直接出现 / 直接消失 | — |
| 3.40–5.00s | 字幕 | 寻 | 橙字、字高 10.3%（约 74px） | 直接出现 / 直接消失 | — |
| 3.50–4.60s | 字幕 | Seeking Light | 橙字、关键词蓝色高亮、字高 4.9%（约 35px） | 直接出现 / 直接消失（中途有弹跳/变色） | — |
| 5.00–7.10s | 文字标注 | Q杜导来啦 | 白字、白描边、字高 4.6%（约 33px） | 直接出现 | — |
| 7.60–9.80s | 字幕 | 霓虹灯闪烁不息 | 灰字、关键词白色高亮、字高 7.2%（约 52px） | 滑入 / 滑出 | — |
| 7.70–9.40s | 文字标注 | Neon lights flicker endlessly | 橙字、关键词白色高亮、字高 2.8%（约 20px） | 逐字 / 淡出 | — |
| 11.00–12.10s | 文字标注 | 哪束光照亮前行方向 | 黄字、黄描边、关键词灰色高亮、字高 6.2%（约 45px） | 滑入 | — |
| 11.40–12.20s | 字幕 | Which light illuminates the path ahead | 黄字、关键词灰色高亮、字高 2.9%（约 21px） | 淡入 / 淡出 | — |
| 11.50–14.10s | 文字标注 | Q杜导来啦 | 灰字、白描边、字高 4.6%（约 33px） | 直接出现 | — |
| 13.70–15.60s | 文字标注 | 人潮步履匆忙 | 白字、灰描边、字高 11.4%（约 82px） | 滑入 / 淡出 | — |
| 13.80–15.60s | 字幕 | The crowd is hurrying along | 白字、字高 4.7%（约 34px） | 逐字 / 滑出 | pop |
| 15.10–16.10s | 花字 | Staff | 蓝字、蓝描边、字高 3.0%（约 22px） | 直接出现 / 直接消失 | — |
| 15.30–16.20s | 字幕 | 乘客止 | 蓝字、灰描边、关键词灰色高亮、字高 4.4%（约 32px） | 滑入 / 直接消失 | — |
| 15.50–16.60s | 文字标注 | 24 | 蓝字、蓝描边、字高 7.9%（约 57px） | 淡入 / 淡出（中途有弹跳/变色） | — |
| 15.50–16.60s | 文字标注 | 24 | 灰字、黑描边、字高 7.9%（约 57px） | 淡入 / 淡出 | — |
| 15.50–16.70s | 字幕 | 骨动时，请勿靠近 | 红字、字高 2.6%（约 19px） | 滑入 / 滑出 | — |
| 15.50–16.80s | 花字 | away when the door slides | 红字、关键词红色高亮、字高 2.1%（约 15px） | 滑入 / 直接消失 | — |
| 15.50–36.60s | 文字标注 | GeekDirector | 灰字、关键词白色高亮、字高 2.6%（约 19px） | 淡入 / 直接消失（中途有弹跳/变色） | — |
| 16.50–16.60s | 字幕 | 乘 | 灰字、字高 4.4%（约 32px） | 直接出现 / 直接消失 | — |
| 16.50–16.60s | 字幕 | St | 蓝字、蓝描边、字高 3.1%（约 22px） | 直接出现 / 直接消失 | — |
| 17.00–18.40s | 字幕 | Which glimmer of light illuminates the f | 绿字、黑描边、字高 1.8%（约 13px） | 直接出现 / 直接消失 | — |
| 18.90–19.60s | 文字标注 | E | 灰字、粗体、字高 1.2%（约 9px） | 直接出现 / 缩小消失 | — |
| 19.00–19.10s | 花字 | 915.2 | 蓝字、关键词蓝色高亮、字高 2.6%（约 19px） | 直接出现 / 直接消失 | — |
| 19.50–21.20s | 文字标注 | Q杜导来啦 | 黑字、白描边、粗体、字高 4.6%（约 33px） | 直接消失 | — |
| 20.30–21.70s | 文字标注 | The city's pulse never stops | 灰字、关键词白色高亮、字高 3.5%（约 25px） | 逐字 / 直接消失 | — |
| 21.70–23.10s | 字幕 | The city's pulse never stopswhich starli | 灰字、字高 3.9%（约 28px） | 直接消失 | — |
| 22.00–23.60s | 文字标注·跟随物体 | 城市脉搏不息哪处星光穿越迷障 | 黄字、灰描边、关键词白色高亮、字高 6.4%（约 46px） | 直接消失（中途有弹跳/变色） | — |
| 23.40–23.60s | 文字标注 | 8T | 蓝字、蓝描边、粗体、字高 4.6%（约 33px） | 直接出现 / 直接消失 | — |
| 24.00–25.60s | 文字标注 | Q杜导来啦 | 灰字、白描边、字高 4.6%（约 33px） | 直接出现 | — |
| 24.40–24.60s | 文字标注 | 奔巳处香兼 | 蓝字、粗体、字高 9.7%（约 70px） | 直接出现 / 直接消失 | — |
| 27.00–29.50s | 字幕 | light | 灰字、黑描边、字高 5.9%（约 42px） | 弹出 / 缩小消失 | — |
| 30.50–32.10s | 花字 | Q杜导来啦 | 灰字、白描边、字高 5.0%（约 36px） | 弹出 / 直接消失 | — |
| 31.40–33.60s | 文字标注 | 抬头看 | 白字、字高 10.8%（约 78px） | 弹出 / 淡出 | — |
| 33.50–38.10s | 文字标注·跟随物体 | Q杜导来啦 | 灰字、白描边、字高 5.0%（约 36px） | 淡入 / 淡出（中途有弹跳/变色） | — |
| 36.00–36.10s | 文字标注 | A FILM DY ⏎ GeekDirector | 白字、关键词灰色高亮、粗体、字高 3.2%（约 23px） | 直接出现 / 直接消失 | — |
| 36.50–36.60s | 文字标注 | ，冲破迷障 | 黄字、白底框、字高 10.3%（约 74px） | 直接出现 / 直接消失 | — |
| 36.50–36.60s | 文字标注 | A FILM BY | 蓝字、关键词白色高亮、字高 4.0%（约 29px） | 直接出现 / 直接消失 | — |
| 38.80–66.60s | 文字标注 | A FILM BY ⏎ GeekDirector | 白字、字高 3.3%（约 23px） | 直接出现 / 滑出 | — |
| 39.00–42.60s | 文字标注 | GeekDirector | 灰字、关键词白色高亮、字高 2.6%（约 19px） | 滑入 | — |
| 40.50–42.10s | 文字标注 | 方向 | 白字、关键词白色高亮、字高 18.5%（约 133px） | 淡入 | — |
| 41.90–42.20s | 文字标注 | irection | 灰字、字高 4.7%（约 34px） | 直接出现 / 直接消失 | — |
| 42.00–42.60s | 文字标注 | 40 | 黑字、灰描边、字高 6.8%（约 49px） | 直接出现 / 直接消失 | — |
| 42.00–42.10s | 文字标注 | 不问 | 灰字、关键词白色高亮、字高 18.5%（约 133px） | 直接出现 / 直接消失 | — |
| 42.00–42.10s | 文字标注 | d | 黑字、字高 5.7%（约 41px） | 直接出现 / 直接消失 | — |
| 42.50–42.80s | 文字标注 | 不问 ⏎ 方 | 白字、灰描边、字高 18.3%（约 131px） | 直接出现 / 淡出 | — |
| 42.50–42.60s | 文字标注 | on | 灰字、字高 3.2%（约 23px） | 直接出现 / 直接消失 | — |
| 42.50–44.10s | 文字标注 | Q杜导来啦 | 灰字、字高 5.0%（约 36px） | — | — |
| 44.00–83.60s | 文字标注 | GeekDirector | 灰字、关键词白色高亮、字高 3.1%（约 22px） | 滑入 / 缩小消失 | — |
| 45.10–47.60s | 字幕 | nearby | 灰字、字高 5.3%（约 39px） | 弹出 / 淡出 | — |
| 49.00–52.30s | 文字标注 | 在指间 | 棕字、关键词红色高亮、字高 11.9%（约 86px） | 淡入 / 直接消失 | — |
| 51.00–52.10s | 花字 | Q杜导来啦 | 灰字、白描边、渐变、粗体、字高 4.8%（约 34px） | 淡入 / 直接消失 | — |
| 52.50–53.10s | 文字标注 | 在脚下 | 灰字、白描边、字高 11.2%（约 80px） | 直接出现 / 淡出 | — |
| 53.40–54.10s | 文字标注 | 在掌心 | 白字、关键词黑色高亮、字高 11.8%（约 85px） | 直接出现 / 直接消失 | — |
| 53.50–55.10s | 文字标注 | Q杜导来啦 | 灰字、白描边、字高 5.0%（约 36px） | — | — |
| 54.90–55.20s | 文字标注 | 在肩上 | 黑字、关键词白色高亮、字高 12.8%（约 92px） | 淡入 / 直接消失 | — |
| 55.50–56.10s | 文字标注 | 在街头 | 白字、灰底框、字高 11.2%（约 81px） | 淡入 / 淡出 | — |
| 55.50–55.60s | 字幕 | 18 | 灰字、字高 3.1%（约 22px） | 直接出现 / 直接消失 | — |
| 55.50–55.60s | 花字 | YAMAHA | 灰字、蓝描边、字高 9.2%（约 66px） | 直接出现 / 直接消失 | — |
| 56.80–57.40s | 文字标注 | 在巷尾 | 黑字、白描边、关键词橙色高亮、字高 11.8%（约 85px） | 淡入 | — |
| 57.50–58.70s | 文字标注 | 在路边 | 灰字、灰描边、字高 11.1%（约 80px） | 淡入 | — |
| 58.00–59.60s | 花字 | Q 杜导来啦 | 棕字、白描边、粗体、字高 5.0%（约 36px） | — | — |
| 58.70–59.50s | 文字标注 | 在缝隙 | 白字、字高 11.1%（约 80px） | 直接出现 / 直接消失 | — |
| 60.30–62.70s | 字幕 | one of | 灰字、字高 4.9%（约 35px） | 弹出 / 淡出 | — |
| 60.40–63.00s | 文字标注 | 是每一个平凡而又热爱的我们 | 黄字、关键词黑色高亮、字高 9.0%（约 65px） | 淡入 / 淡出 | — |
| 63.90–66.30s | 花字 | 我可以 ⏎ 成为 | 橙字、关键词灰色高亮、字高 11.8%（约 85px） | 直接出现 / 直接消失 | — |
| 64.50–66.30s | 文字标注 | 光 | 橙字、关键词橙色高亮、字高 21.0%（约 151px） | 直接出现 / 直接消失 | — |
| 65.00–65.10s | 花字 | Q 杜导来啦 | 蓝字、白描边、字高 4.6%（约 33px） | 直接出现 / 直接消失 | — |
| 66.40–67.60s | 文字标注 | 去解码时光 | 白字、白底框、字高 10.6%（约 76px） | 淡入 / 直接消失 | — |
| 66.40–67.60s | 字幕 | Go decode the light of time | 灰字、字高 4.0%（约 29px） | 淡入 / 直接消失 | — |
| 66.50–66.60s | 文字标注 | Q 杜导来啦 | 灰字、白描边、粗体、字高 5.0%（约 36px） | 直接出现 / 直接消失 | — |
| 67.00–76.60s | 文字标注 | A FILM BY | 白字、关键词白色高亮、字高 3.2%（约 23px） | 逐字（中途有弹跳/变色） | — |
| 67.90–68.70s | 文字标注 | 去穿透 | 蓝字、黑描边、关键词白色高亮、字高 11.7%（约 84px） | 淡入 / 直接消失 | — |
| 68.00–68.70s | 文字标注 | Q杜导来啦 | 灰字、白描边、字高 5.0%（约 36px） | 直接消失 | — |
| 69.00–69.10s | 文字标注 | 去折射 | 白字、字高 11.9%（约 86px） | 直接出现 / 直接消失 | — |
| 69.40–70.40s | 文字标注 | 去创造 | 白字、字高 12.1%（约 87px） | 直接出现 | — |
| 70.50–71.20s | 文字标注 | 去冒险 | 白字、棕底框、字高 11.7%（约 84px） | 淡入 / 直接消失 | — |
| 71.40–72.20s | 文字标注 | 去眺望 | 灰字、白描边、关键词白色高亮、字高 11.2%（约 80px） | 淡入 / 直接消失 | — |
| 71.50–74.10s | 文字标注 | Q杜导来啦 | 灰字、白描边、粗体、字高 5.0%（约 36px） | 滑入 | — |
| 72.30–73.00s | 文字标注 | 去追逐 | 白字、黑描边、字高 11.7%（约 84px） | 淡入 / 直接消失 | — |
| 73.10–74.40s | 文字标注 | 去发光 | 白字、白描边、灰底框、关键词灰色高亮、字高 11.3%（约 82px） | 淡入 / 直接消失 | — |
| 74.50–75.80s | 文字标注 | 去迎接 | 白字、橙描边、关键词黄色高亮、字高 11.5%（约 83px） | 直接出现 / 直接消失 | — |
| 75.00–77.10s | 花字 | Q杜导来啦 | 棕字、白描边、关键词橙色高亮、字高 5.0%（约 36px） | 直接出现 | — |
| 76.00–78.10s | 文字标注 | 去照亮褶皱 | 蓝字、蓝描边、关键词白色高亮、字高 11.5%（约 83px） | 滑入 / 直接消失 | — |
| 76.10–78.20s | 字幕 | To illuminate the folds | 蓝字、关键词黑色高亮、字高 4.0%（约 29px） | 弹出 / 直接消失 | — |
| 78.00–83.80s | 文字标注 | A FILM BY | 白字、字高 3.2%（约 23px） | 弹出 / 直接消失 | — |
| 79.40–81.10s | 文字标注 | 去温暖寒凉 | 灰字、黄描边、关键词黄色高亮、字高 9.2%（约 66px） | 逐字 / 滑出（中途有弹跳/变色） | — |
| 79.50–81.10s | 字幕 | To warm the cold | 灰字、关键词灰色高亮、字高 4.7%（约 34px） | 逐字 / 淡出（中途有弹跳/变色） | — |
| 80.00–83.10s | 花字 | Q杜导来啦 | 蓝字、白描边、粗体、字高 5.0%（约 36px） | 弹出 | — |
| 83.20–84.60s | 文字标注 | 与你 | 白字、橙描边、字高 7.2%（约 52px） | 逐字 / 淡出 | — |

</details>

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 12.60–14.90s | 动态贴纸/GIF | x75% y9% 宽15% 高18% | 在动 | 中（跨切镜不变） | ![sticker_01](packaging/sticker_01.jpg) |
| 12.60–14.90s | 动态贴纸/GIF | x20% y18% 宽15% 高18% | 在动 | 中（跨切镜不变） | ![sticker_02](packaging/sticker_02.jpg) |
| 22.10–23.80s | 动态贴纸/GIF | x40% y36% 宽10% 高18% | 在动 | 中（跨切镜不变） | ![sticker_03](packaging/sticker_03.jpg) |
| 56.40–58.50s | 静态贴纸/图片 | x0% y55% 宽15% 高18% | 静止 | 中（跨切镜不变） | ![sticker_04](packaging/sticker_04.jpg) |
| 65.30–67.50s | 动态贴纸/GIF | x65% y36% 宽10% 高27% | 在动 | 中（跨切镜不变） | ![sticker_05](packaging/sticker_05.jpg) |

| 时间 | 元素 | 跟哪句台词 |
|---|---|---|
| 15.10s | 花字「Staff」 | 「The crowd is hurry」开始后 1.3s |
| 15.50s | 花字「away when the 」 | 「The crowd is hurry」开始后 1.7s |
| 22.10s | 动态贴纸/GIF | 「The city's pulse n」开始后 0.4s |
| 55.50s | 花字「YAMAHA」 | 「18」开始后 0.0s |
| 56.40s | 静态贴纸/图片 | 「18」说完后 0.8s |
| 80.00s | 花字「Q杜导来啦」 | 「To warm the cold」开始后 0.5s |

- 复刻：字幕文件 `packaging/subtitles.srt` 可直接导入剪辑软件换成自己的话；带样式的字幕/花字版本在 `packaging/overlays.ass`；贴纸和动图去素材库找同款

## 声音

**配乐**

- 节奏：140 BPM；F major；片尾ends_with_video
- 来源：待确认
- 复刻：原曲倾向现成曲库配乐：按 BPM/情绪/调性在曲库检索同类曲，或用 AI 生成相近风格的免版权曲

**音效**（3）

| 声音 | 试听 | 类型 | 次数 | 出现在 | 对应画面 |
|---|---|---|---|---|---|
| F1 | [试听](sfx/sfx_01.wav) | ding | 1 | 12.9s | 切镜 |
| F2 | [试听](sfx/sfx_02.wav) | pop | 1 | 13.9s | 字幕「The crowd is hur」出现 |
| F3 | [试听](sfx/sfx_03.wav) | ding | 1 | 14.4s | — |

- 复刻：听一下每种声音，到剪辑软件的音效库找同类的，放到「出现在」的时间点

**听分轨**

- 配乐：[stems/music.wav](stems/music.wav)

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -17.9 dBFS，峰值 -0.0 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 2.9dB，镜头内 3.1dB）
- 速度也可能是 69.8/279.3 BPM；配乐占 80% 时长（8.49–87.86s）；段落变化点 4.0s, 15.5s, 20.5s, 24.5s, 28.5s, 86.0s；30% 的切点落在节拍上（随机约 26%）
- 配乐来源：待确认（现成曲库配乐 52%，AI 生成音乐 30%，现成知名歌曲 17%）
  - 音乐是给画面垫底的配乐：普通视频的配乐大概率来自现成曲库（先验）
  - 音乐与视频同时收尾：按片长剪辑或定制过（两种来源都可能，弱证据）
  - 除了视频形式的先验和片尾形状这类弱证据，没有关于这段音乐本身的证据（没听出来源、没有平台音乐信息）：来源待确认，AI 生成的配乐在这里和曲库配乐分不开
  - 确认方法：在抖音/小红书原视频页面看音乐标签：显示歌名 → 现成曲目；显示「@作者创作的原声」→ 作者自己上传（MV 类多为 AI 歌）
  - 确认方法：用汽水音乐/QQ 音乐「听歌识曲」或 ACRCloud 识别：识别得到就是现成歌曲

</details>

## 不确定点

- 镜头 #4（3.3–4.9s）：3D 渲染 只有 58% 置信，次选 代码/模板渲染
- 镜头 #5（4.9–5.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（5.6–6.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #7（6.8–10.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #9（11.4–11.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #10（11.5–11.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #11（11.7–11.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #12（11.8–12.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #13（12.0–12.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #14（12.5–12.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #15（12.9–15.0s）：3D 渲染 只有 33% 置信，次选 AI 生成视频
- 镜头 #16（15.0–16.7s）：3D 渲染 只有 30% 置信，次选 AI 生成视频
- 镜头 #17（16.7–18.9s）：代码/模板渲染 只有 42% 置信，次选 3D 渲染
- 镜头 #18（18.9–20.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #19（20.8–21.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #21（22.0–23.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #22（23.1–23.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #23（23.9–25.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #24（25.1–26.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #26（30.3–32.0s）：3D 渲染 只有 34% 置信，次选 AI 生成视频
- 镜头 #27（32.0–34.4s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #28（34.4–36.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #29（36.9–38.8s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #30（38.8–41.8s）：3D 渲染 只有 43% 置信，次选 AI 生成视频
- 镜头 #31（41.8–42.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #32（42.9–44.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #34（48.4–52.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #36（53.3–54.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #37（54.1–55.1s）：3D 渲染 只有 33% 置信，次选 AI 生成视频
- 镜头 #38（55.1–56.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #39（56.3–57.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #40（57.4–58.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #41（58.6–59.5s）：3D 渲染 只有 58% 置信，次选 代码/模板渲染
- 镜头 #43（63.6–64.0s）：3D 渲染 只有 37% 置信，次选 AI 生成视频
- 镜头 #44（64.0–64.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #45（64.4–64.8s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #46（64.8–65.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #47（65.2–66.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #49（67.6–68.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #50（68.7–69.4s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #51（69.4–70.4s）：3D 渲染 只有 38% 置信，次选 AI 生成视频
- 镜头 #52（70.4–71.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #53（71.3–72.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #54（72.2–73.0s）：3D 渲染 只有 37% 置信，次选 AI 生成视频
- 镜头 #55（73.0–74.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #56（74.3–75.8s）：3D 渲染 只有 57% 置信，次选 代码/模板渲染
- 镜头 #57（75.8–78.2s）：3D 渲染 只有 40% 置信，次选 代码/模板渲染
- 声音没有 AI 听过（复核只看了画面）：人声是真人还是 TTS 是按波形推断的；音效是从单独分离出的音效轨里找的，类型是按声音特征估的。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（52%），确认方法见「声音」

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「AI 剧情短片」。按下面的顺序做，每步要的细节在后面对应的小节里。

1. **写内容**：照分镜表的 62 个镜头逐镜写自己的画面
2. **备素材**：画面里的真实素材（实拍视频素材）要拿到原文件，清单见「要准备的素材」
3. **补提示词**：这次没开看图，生成单元里的镜头描述是空的；先让 agent 看图补写
4. **AI 生成**：15 次生成（共 49 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
5. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
6. **实拍镜头**：13 个镜头要自己拍，机位和布光见下方「拍摄」
7. **动效画面**：让 agent 出一版能改的工程，在它上面换文字和画面，不要从零写；第一版只是起点，和原片差在哪见「代码合成」
8. **静图推拉**：换成自己的图，agent 会按原片的推拉方向和速度做出来
9. **剪辑**：按分镜表的顺序和时长剪，原片 62 个镜头、平均 1.5 秒一刀；10 处转场在「剪辑」
10. **字幕和花字**：字幕导入 `packaging/subtitles.srt` 换成自己的话，样式：灰字、关键词灰色高亮；花字 13 处、贴纸/动图 5 处；时间和样式在「剪辑包装层」
11. **配乐**：找同速度、同情绪的曲子（来源待确认，约 140 BPM，F 大调）
12. **音效**：3 处，按「声音」里的时间点从音效库找同类的放上
13. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #1（成片 1.6s）
- 布光：正面柔光（平光），主光正面，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 拉：镜头 #1，成片 1.6s，建议拍 3.6s

**S2**：镜头 #8（成片 1.04s）
- 布光：正面柔光（平光），主光正面，偏冷（日光/冷白 LED）
- 机位 近景 · 固定机位（三脚架/支架/放在桌上） · 拉：镜头 #8，成片 1.04s，建议拍 3.0s

**S3**：镜头 #20（成片 0.56s）
- 布光：逆光/背景比主体亮，主光正面，偏冷（日光/冷白 LED）
- 机位 近景 · 移动机位（稳定器/手持平移） · 推：镜头 #20，成片 0.56s，建议拍 2.6s

**S4**：镜头 #27（成片 2.4s）
- 布光：侧前方主光 + 补光（标准布光），主光画面右侧偏前方，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 推：镜头 #27，成片 2.4s，建议拍 4.4s

**S5**：镜头 #29（成片 1.84s）
- 布光：高调光（整体明亮、几乎没有暗部），主光正面，偏冷（日光/冷白 LED）
- 机位 近景 · 移动机位（稳定器/手持平移） · 推：镜头 #29，成片 1.84s，建议拍 3.8s

**S6**：镜头 #35（成片 1.08s）
- 布光：侧前方主光 + 补光（标准布光），主光画面右侧偏前方，中性（约 5000K）
- 机位 全景 · 移动机位（稳定器/手持平移） · 推：镜头 #35，成片 1.08s，建议拍 3.1s

**S7**：镜头 #47（成片 1.04s）
- 布光：逆光/背景比主体亮，主光正面，偏暖（约 3000–4000K）
- 机位 近景 · 移动机位（稳定器/手持平移） · 推：镜头 #47，成片 1.04s，建议拍 3.0s

**S8**：镜头 #48（成片 1.28s）
- 布光：正面柔光（平光），主光正面，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 拉：镜头 #48，成片 1.28s，建议拍 3.3s

**S9**：镜头 #50（成片 0.68s）
- 布光：逆光/背景比主体亮，主光正面，偏暖（约 3000–4000K）
- 机位 特写 · 移动机位（稳定器/手持平移） · 推：镜头 #50，成片 0.68s，建议拍 2.7s

**S10**：镜头 #52（成片 0.92s）
- 布光：正面柔光（平光），主光正面，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 拉：镜头 #52，成片 0.92s，建议拍 2.9s

**S11**：镜头 #58（成片 2.28s）
- 布光：正面柔光（平光），主光正面，中性（约 5000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 拉：镜头 #58，成片 2.28s，建议拍 4.3s

**S12**：镜头 #59（成片 1.88s）
- 机位 中景 · 移动机位（稳定器/手持平移） · 摇/移：镜头 #59，成片 1.88s，建议拍 3.9s

**S13**：镜头 #60（成片 2.88s）
- 布光：逆光/背景比主体亮，主光正面，中性（约 5000K）
- 机位 中景 · 固定机位（三脚架/支架/放在桌上） · 固定：镜头 #60，成片 2.88s，建议拍 4.9s

器材（按测得的光线推的）：
- 桌面正上方/镜头后方放一盏大柔光灯（或两盏左右对称 45°）
- 白色桌面或白卡反光，阴影会更淡

### AI 生成

**分 15 次生成，共 49 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8、G9、G10、G11、G12、G13、G14、G15 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #4–#7 | 3.3–10.3s | 7.0s | 参考图 |
| G2 | #9–#12 | 11.4–12.0s | 生成 4s，剪到 0.6s | 参考图 |
| G3 | #13–#15 | 12.0–15.0s | 生成 4s，剪到 3.0s | 参考图 |
| G4 | #16、#18、#19 | 15.0–16.7s、18.9–21.4s | 生成 5s，剪到 4.2s | 参考图 |
| G5 | #21–#24 | 22.0–26.1s | 生成 5s，剪到 4.2s | 参考图 |
| G6 | #26 | 30.3–32.0s | 生成 4s，剪到 1.8s | 参考图 |
| G7 | #28 | 34.4–36.9s | 生成 4s，剪到 2.5s | 参考图 |
| G8 | #30–#32、#34 | 38.8–44.2s、48.4–52.2s | 生成 10s，剪到 9.3s | 参考图 |
| G9 | #36–#38 | 53.3–56.3s | 生成 4s，剪到 3.0s | 参考图 |
| G10 | #39–#41、#43 | 56.3–59.5s、63.6–64.0s | 3.6s | 参考图 |
| G11 | #44–#46 | 64.0–65.2s | 生成 4s，剪到 1.2s | 参考图 |
| G12 | #49 | 67.6–68.7s | 生成 4s，剪到 1.1s | 参考图 |
| G13 | #51 | 69.4–70.4s | 生成 4s，剪到 1.0s | 参考图 |
| G14 | #53–#55 | 71.3–74.3s | 生成 4s，剪到 3.0s | 参考图 |
| G15 | #56、#57 | 74.3–78.2s | 3.9s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声
- 包装层：生成镜头上的文字标注、花字、字幕、贴纸属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（41 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #4 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_004_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot004.png` |
| #5 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_005_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot005.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #7 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
| #9 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #10 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #11 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_011_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot011.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_013_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot013.png` |
| #14 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_014_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot014.png` |
| #15 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_015_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot015.png` |
| #16 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_016_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot016.png` |
| #18 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_018_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot018.png` |
| #19 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_019_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot019.png` |
| #21 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_021_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot021.png` |
| #22 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_022_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot022.png` |
| #23 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_023_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot023.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |
| #26 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_026_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot026.png` |
| #28 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_028_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot028.png` |
| #30 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_030_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot030.png` |
| #31 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_031_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot031.png` |
| #32 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_032_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot032.png` |
| #34 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_034_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot034.png` |
| #36 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_036_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot036.png` |
| #37 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_037_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot037.png` |
| #38 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_038_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot038.png` |
| #39 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_039_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot039.png` |
| #40 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_040_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot040.png` |
| #41 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_041_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot041.png` |
| #43 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_043_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot043.png` |
| #44 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_044_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot044.png` |
| #45 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_045_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot045.png` |
| #46 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_046_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot046.png` |
| #49 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_049_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot049.png` |
| #51 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_051_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot051.png` |
| #53 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_053_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot053.png` |
| #54 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_054_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot054.png` |
| #55 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_055_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot055.png` |
| #56 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_056_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot056.png` |
| #57 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_057_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot057.png` |

- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中，镜头拉
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面上部正中，镜头摇/移
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#7 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部右侧
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部右侧
- **#11 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部右侧
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#13 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#14 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#15 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#16 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#18 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#19 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#21 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧，镜头推
- **#22 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#23 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#26 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中
- **#28 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面左侧，镜头拉
- **#30 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中
- **#31 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中，镜头推
- **#32 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头拉
- **#34 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。大特写，主体在画面上部正中，镜头摇/移
- **#36 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头摇/移
- **#37 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头摇/移
- **#38 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中，镜头拉
- **#39 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中，镜头摇/移
- **#40 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部左侧
- **#41 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部左侧
- **#43 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#44 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#45 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#46 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中
- **#49 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中，镜头拉
- **#51 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#53 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#54 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#55 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#56 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头摇/移
- **#57 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧

</details>

<details><summary>G1 · 镜头 #4–#7 · 7.0s</summary>

- 参考图：原片镜头 #4、#5、#6、#7 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.600, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.240, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:03.520, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #9–#12 · 0.6s</summary>

- 参考图：原片镜头 #9、#10、#11、#12 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.120, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.320, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:00.480, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #13–#15 · 3.0s</summary>

- 参考图：原片镜头 #13、#14、#15 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.480, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.880, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #16、#18、#19 · 4.2s</summary>

- 参考图：原片镜头 #16、#18、#19 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.680, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.560, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #21–#24 · 4.2s</summary>

- 参考图：原片镜头 #21、#22、#23、#24 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.120, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.960, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:03.160, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #26 · 1.8s</summary>

- 参考图：原片镜头 #26 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #28 · 2.5s</summary>

- 参考图：原片镜头 #28 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #30–#32、#34 · 9.3s</summary>

- 参考图：原片镜头 #30、#31、#32、#34 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:03.080, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:04.120, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:05.480, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · 镜头 #36–#38 · 3.0s</summary>

- 参考图：原片镜头 #36、#37、#38 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.760, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.800, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G10 · 镜头 #39–#41、#43 · 3.6s</summary>

- 参考图：原片镜头 #39、#40、#41、#43 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.080, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.320, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:03.160, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G11 · 镜头 #44–#46 · 1.2s</summary>

- 参考图：原片镜头 #44、#45、#46 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.400, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.800, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G12 · 镜头 #49 · 1.1s</summary>

- 参考图：原片镜头 #49 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G13 · 镜头 #51 · 1.0s</summary>

- 参考图：原片镜头 #51 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G14 · 镜头 #53–#55 · 3.0s</summary>

- 参考图：原片镜头 #53、#54、#55 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.920, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.680, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G15 · 镜头 #56、#57 · 3.9s</summary>

- 参考图：原片镜头 #56、#57 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.480, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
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

- 段1：镜头 #2、#3（1.6–3.3s）
- 段2：镜头 #17（16.7–18.9s）
- 段3：镜头 #25（26.1–30.3s）
- 段4：镜头 #33（44.2–48.4s）
- 段5：镜头 #61、#62（85.2–90.4s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 粒子/点云：Three.js 粒子系统（点按目标形状采样，形状间插值变形，加辉光后期），用 @remotion/three 逐帧渲染
- 界面/文档：HTML/CSS 按截图还原卡片和版式（圆角、阴影、字号），元素用 spring() 进场；真界面可直接录屏

粒子类镜头：每一镜粒子拼成什么形状、怎么动是复刻好坏的关键，章节牌、标注、数字等 HUD 文字用 HTML 层叠在上面，按下表逐镜做，不要所有镜头共用一个背景。

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #2 | 1.6–2.1s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #000000 · #020002 · 前景 #3f3b3d #9e9ea0 #736f71 #e0e1e5 | 抖音 / 抖音号: GeekDirector / Q 杜导来啦 |
| #3 | 2.1–3.3s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #040002 · #000000 · 前景 #030101 #d4c0a3 #5f5d5d | 抖音 / 小抖音 / 抖音号: GeekDirector / Q 杜导来啦 / Q杜导来啦 |
| #17 | 16.7–18.9s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #141b1b · #1f2b29 #1b2523 #34392b #444c43 · 前景 #4c4d32 #ad8e32 #7f847e #d8ca95 | 抖音 / Q 杜导来啦 |
| #25 | 26.1–30.3s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #19191b · #2b2622 #514024 #3c3938 · 前景 #5a482f #858181 #cac8ca #c49846 | 抖音 / Q 杜导来啦 |
| #33 | 44.2–48.4s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #19191b · #393330 #252322 · 前景 #554734 #848081 #c8c8ca #c09543 | 抖音 / Q 杜导来啦 |
| #61 | 85.2–87.4s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #000002 ·  · 前景 #120f0e #65543c #949091 #e0dee0 | 抖音号: GeekDirector / 杜导来啦 |
| #62 | 87.4–90.4s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0b0f1b · #111322 #181d2f #2a2e3e #4c4f5c · 前景 #f8f7fa #bcb9c0 #8a8993 #5f5e6a | 来抖音 发现更多创作者 / 抖音 / 抖音号: GeekDirector |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #2 | 1.6–2.1s | #060401 | #2e2c2c，中心 (0.06, 0.10)，半径 0.07 | — | — | — | — |
| scene_02 | #3 | 2.1–3.3s | #060402 | #2d2b2b，中心 (0.06, 0.10)，半径 0.07 | #2b2325 #3f3033 #584c4c | 14 | 0.23 0.18 0.38 0.41 | — |
| scene_03 | #17 | 16.7–18.9s | #19221e | #55532d，中心 (0.79, 0.46)，半径 0.12 | #474f39 #847944 #ccb150 | 48 | 0.37 0.02 0.75 0.67 | 拉远 17%/s、逆时针转 2.8°/s、平移 (+18.0%, -53.9%)/s |
| scene_04 | #25 | 26.1–30.3s | #1c1b1b | #3b3b39，中心 (0.93, 0.89)，半径 0.08 | — | — | — | — |
| scene_05 | #33 | 44.2–48.4s | #1c1b1b | #3a3a38，中心 (0.93, 0.89)，半径 0.08 | — | — | — | — |
| scene_06 | #61 | 85.2–87.4s | #060404 | #282725，中心 (0.83, 0.81)，半径 0.09 | — | — | — | — |
| scene_07 | #62 | 87.4–90.4s | #0d1019 | #7a7c82，中心 (0.40, 0.40)，半径 0.12 | #b0b0b6 #f3f3f5 #8d5e6f | 3 | 0.25 0.10 0.74 0.90 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #2 1.6–2.1s · 0 个</summary>

![#2 1.6–2.1s](shots/shot_002_strip.jpg)

- 背景 #000000；其他主色 #020002；前景（画上去的那层）#3f3b3d #9e9ea0 #736f71 #e0e1e5
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#2 1.6–2.1s](shots/shot_002_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 1%–22%，y 12%–17% · #7f7e7d · 文字「抖音号: GeekDirector」 · [截图](shots/shot_002_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 1%–13%，y 18%–24% · #848284 · 文字「Q 杜导来啦」 · [截图](shots/shot_002_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 45%–55%，y 87%–94% · #423e40 · 文字「A FILM BY / GeekDirector」 · [截图](shots/shot_002_st_03.jpg)

</details>

<details class="ref"><summary>动效 #3 2.1–3.3s（闪亮切入：切进来时整幅画面先变亮，0.1s 内回落） · 7 个</summary>

![#3 2.1–3.3s（闪亮切入：切进来时整幅画面先变亮，0.1s 内回落）](shots/shot_003_strip.jpg)

- 背景 #040002；其他主色 #000000；前景（画上去的那层）#030101 #d4c0a3 #5f5d5d
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#3 2.1–3.3s（闪亮切入：切进来时整幅画面先变亮，0.1s 内回落）](shots/shot_003_elements.jpg)

- [截图 L1](shots/shot_003_ly_01.jpg) [截图 L2](shots/shot_003_ly_02.jpg) · 持续运动层：70% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 2.15–2.41s · 上左（x 0%–36%，y 0%–44%） · 消失，向下展开（描线/生长/擦除），瞬间 · #cb7a05 · 文字「抖音 / 抖音号: GeekDirector / Q 杜导来啦」 · [截图](shots/shot_003_el_01.jpg)
2. 2.21–2.28s · 上（x 49%–73%，y 0%–16%） · 消失，瞬间 · #c47605 · [截图](shots/shot_003_el_02.jpg)
3. 2.21–2.41s · 中（x 40%–67%，y 32%–80%） · 消失，向左移动，先快后慢 · #cc7c04 · [截图](shots/shot_003_el_03.jpg)
4. 2.21–2.41s · 下左（x 22%–31%，y 64%–72%） · 消失，缓入缓出 · #d78103 · [截图](shots/shot_003_el_04.jpg)
5. 2.21–2.28s · 下右（x 69%–100%，y 68%–100%） · 消失，瞬间 · #c47505 · [截图](shots/shot_003_el_05.jpg)
6. 2.68–2.81s · 上左（x 22%–33%，y 16%–36%） · 变化，瞬间 · #000000 · [截图](shots/shot_003_el_06.jpg)
7. 2.81–2.88s · 下（x 51%–76%，y 80%–100%） · 变化，瞬间 · #040203 · 文字「A FILM BY / GeekDirector」 · [截图](shots/shot_003_el_07.jpg)

</details>

<details class="ref"><summary>动效 #17 16.7–18.9s · 6 个</summary>

![#17 16.7–18.9s](shots/shot_017_strip.jpg)

- 背景 #141b1b；其他主色 #1f2b29 #1b2523 #34392b #444c43；前景（画上去的那层）#4c4d32 #ad8e32 #7f847e #d8ca95
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#17 16.7–18.9s](shots/shot_017_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #8c9191 · 文字「抖音号: GeekDirector / Q 杜导来啦 / Q杜导来啦」 · [截图](shots/shot_017_st_01.jpg)
- [截图 L1](shots/shot_017_ly_01.jpg) [截图 L2](shots/shot_017_ly_02.jpg) · 持续运动层：22% 的画面整镜都在动（x 9%–98%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 16.79–17.12s · 下（x 38%–44%，y 68%–80%） · 消失，匀速 · #b48131 · [截图](shots/shot_017_el_01.jpg)
2. 16.79–17.05s · 下（x 33%–47%，y 84%–100%） · 消失，向右移动，先快后慢 · #84692a · [截图](shots/shot_017_el_02.jpg)
3. 16.85–17.72s · 中（x 42%–60%，y 36%–68%） · 消失，向上移动，匀速 · #1f2924 · [截图](shots/shot_017_el_03.jpg)
4. 16.92–18.45s · 中右（x 58%–82%，y 32%–100%） · 变化，向右展开（描线/生长/擦除），匀速 · #101515 · [截图](shots/shot_017_el_04.jpg)
5. 17.72–18.65s · 上右（x 62%–73%，y 0%–16%） · 消失，向右移动，匀速 · #cfa23f · [截图](shots/shot_017_el_05.jpg)
6. 18.12–18.79s · 上右（x 80%–89%，y 0%–24%） · 变化，向下移动，匀速 · #171d19 · [截图](shots/shot_017_el_06.jpg)

</details>

<details class="ref"><summary>动效 #25 26.1–30.3s · 0 个</summary>

![#25 26.1–30.3s](shots/shot_025_strip.jpg)

- 背景 #19191b；其他主色 #2b2622 #514024 #3c3938；前景（画上去的那层）#5a482f #858181 #cac8ca #c49846
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#25 26.1–30.3s](shots/shot_025_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #8f8c8e · 文字「抖音号: GeekDirector / Q 杜导来啦」 · [截图](shots/shot_025_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 45%–55%，y 87%–94% · #6b6768 · 文字「A FILM BY / GeekDirector」 · [截图](shots/shot_025_st_02.jpg)
- [截图 L1](shots/shot_025_ly_01.jpg) [截图 L2](shots/shot_025_ly_02.jpg) · 持续运动层：4% 的画面整镜都在动（x 20%–98%，y 48%–88%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #33 44.2–48.4s · 0 个</summary>

![#33 44.2–48.4s](shots/shot_033_strip.jpg)

- 背景 #19191b；其他主色 #393330 #252322；前景（画上去的那层）#554734 #848081 #c8c8ca #c09543
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#33 44.2–48.4s](shots/shot_033_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #8d8a8d · 文字「抖音号: GeekDirector / Q 杜导来啦」 · [截图](shots/shot_033_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 45%–55%，y 87%–94% · #6a6668 · 文字「A FILM BY / GeekDirector」 · [截图](shots/shot_033_st_02.jpg)
- [截图 L1](shots/shot_033_ly_01.jpg) [截图 L2](shots/shot_033_ly_02.jpg) · 持续运动层：4% 的画面整镜都在动（x 18%–98%，y 48%–88%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #61 85.2–87.4s（叠化切入） · 1 个</summary>

![#61 85.2–87.4s（叠化切入）](shots/shot_061_strip.jpg)

- 背景 #000002；其他主色 —；前景（画上去的那层）#120f0e #65543c #949091 #e0dee0
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#61 85.2–87.4s（叠化切入）](shots/shot_061_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 78%–85%，y 86%–92% · #8e8c8e · [截图](shots/shot_061_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 86%–100%，y 87%–98% · #858281 · 文字「抖音号: GeekDirector / Q杜导来啦 / Q 杜导来啦」 · [截图](shots/shot_061_st_02.jpg)
- 持续运动层：2% 的画面整镜都在动（x 40%–100%，y 48%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 85.31–85.44s · 中（x 0%–100%，y 0%–100%） · 消失，瞬间 · #453828 · 文字「抖音 / 抖音号: GeekDirector / Q杜导来啦」 · [截图](shots/shot_061_el_01.jpg)

</details>

<details class="ref"><summary>动效 #62 87.4–90.4s · 0 个</summary>

![#62 87.4–90.4s](shots/shot_062_strip.jpg)

- 背景 #0b0f1b；其他主色 #111322 #181d2f #2a2e3e #4c4f5c；前景（画上去的那层）#f8f7fa #bcb9c0 #8a8993 #5f5e6a
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#62 87.4–90.4s](shots/shot_062_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #e7e6ec · 文字「抖音号: GeekDirector / 抖音搜索 / 杜导来啦」 · [截图](shots/shot_062_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 50%–62%，y 48%–55% · #858691 · 文字「杜导来啦」 · [截图](shots/shot_062_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #74747e · 文字「来抖音 发现更多创作者」 · [截图](shots/shot_062_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 本地重建

- #42 静态图 + 推拉动效 4.2s：一张图 + 测得的缩放/平移参数，ffmpeg 直接出

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：每分钟 40.5 刀，实拍镜头平均 1.5s；机位/场景 6 个；同机位跳切 0 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 78%；100% 的切点落在说话停顿处（剪气口）；转场 模糊转场×2、硬切×51、叠化×1、闪亮切×1、跳剪×6

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 2.1–2.2s | #3 | 闪亮切，0.1 秒 |
| 5.5–6.0s | #6 | 模糊转场，0.4 秒 |
| 21.4–21.6s | #20 | 模糊转场，0.2 秒 |
| 85.1–85.5s | #61 | 叠化，0.4 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:01.600 · 实拍 + 代码/剪辑叠加（字幕、标题、图形贴片、花字）；引入真实素材（实拍视频素材）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.3 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：A FILM BY / GeekDirector
- 文字轨（标题/top）：抖音 / 小抖音
- 文字轨（标题/top）：抖音号: GeekDirector / Q杜导来啦
- 文字轨（标题/top）：Q杜导来啦
- [QwenWork(抽样看图复核10/62) 看图] 雪山群峰+背包人物剪影前行，青蓝调，实拍（励志叙事开场）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 78%，AI 生成视频 5%，3D 渲染 5%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.81、用色 117 种、平坦块 19%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#2 00:01.600–00:02.080 · 代码/模板渲染</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：A FILM BY / GeekDirector
- 文字轨（画面内容文字/top）：抖音
- 文字轨（画面内容文字/top）：抖音号: GeekDirector
- 文字轨（画面内容文字/top）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 93%，屏幕录制/截图 2%，3D 渲染 1%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 1%，每百个亮像素 15 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 画面由暗底上的饱和辉光构成、几乎没有材质纹理（细纹理像素 3%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 87%、95% 像素仅用 1 种颜色、横竖直边 17%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#3 00:02.080–00:03.320 · 代码/模板渲染</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：A FILM BY / GeekDirector
- 文字轨（画面内容文字/top）：抖音 / 小抖音
- 文字轨（画面内容文字/top）：抖音号: GeekDirector / Q 杜导来啦 / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 93%，屏幕录制/截图 2%，3D 渲染 1%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（亮部平滑过渡只占 2%，每百个亮像素 15 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 画面由暗底上的饱和辉光构成、几乎没有材质纹理（细纹理像素 3%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 87%、95% 像素仅用 1 种颜色、横竖直边 17%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#4 00:03.320–00:04.920 · 3D 渲染 + 代码/剪辑叠加（字幕、标题、花字）</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（字幕/bottom）：A FILM BY / GeekDirector
- 文字轨（字幕/middle）：寻 / 光 / Seeking Líght / Seeking Light
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号: GeekDirector / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 58%，代码/模板渲染 14%，AI 生成视频 12%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 33%、95% 像素仅用 42 种颜色、横竖直边 18%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#5 00:04.920–00:05.560 · AI 生成视频 + 代码/剪辑叠加（字幕、花字）</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，实拍 32%，3D 渲染 18%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 70 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#6 00:05.560–00:06.840 · AI 生成视频 + 代码/剪辑叠加（字幕、花字）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（字幕/bottom）：Q杜导来啦 / Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，实拍 27%，3D 渲染 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 95 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#7 00:06.840–00:10.320 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、图形贴片、花字）</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调中性
- 画面里物体上的字（不是后期字幕）：抖音、小抖音
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q 杜导来啦
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（字幕/middle）：霓虹灯闪烁不息 / Neon lights flicker endlessly / Neon lights fiicker endlessly

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 291 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#8 00:10.320–00:11.360 · 实拍 + 代码/剪辑叠加（文字标注、字幕、花字）；引入真实素材（实拍视频素材）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；固定机位（三脚架/支架/放在桌上）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（字幕/bottom）：Q 杜导来啦 / Q杜导来啦
- 文字轨（文字/middle）：哪束光照亮前行方向
- [QwenWork(抽样看图复核10/62) 看图] 夜晚斑马线外卖骑手疾驰+车流灯光拖影，花字「唯热爱可抵岁月万难」渐显，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 80%，AI 生成视频 5%，3D 渲染 3%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 111 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#9 00:11.360–00:11.480 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirectar
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（字幕/middle）：哪束光照亮前行方向 / Which light illuminates the path ahead

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 29%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.31、用色 129 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#10 00:11.480–00:11.680 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（字幕/middle）：哪束光照亮前行方向 / Which light illuminates the path ahead

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，3D 渲染 15%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.34、用色 132 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#11 00:11.680–00:11.840 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirectar
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（字幕/middle）：哪束光照亮前行方向 / which light illuninstes the path ahead

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 30%，3D 渲染 18%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 159 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#12 00:11.840–00:12.000 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirectar
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（字幕/middle）：哪束光照亮前行方向 / waieh light

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 30%，3D 渲染 16%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.39、用色 163 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#13 00:12.000–00:12.480 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（字幕/middle）：哪束光照亮前行方向 / Which light illuminates the path ahead

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，3D 渲染 15%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 157 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#14 00:12.480–00:12.880 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、图形贴片、花字、动态贴纸/GIF）</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面左侧偏前方；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，3D 渲染 16%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 130 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#15 00:12.880–00:15.040 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注、花字、动态贴纸/GIF）</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q 杜导来啦
- 文字轨（字幕/bottom）：Q 杜导来啦 / Q杜导来啦
- 文字轨（文字/middle）：人潮步履匆忙

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 33%，AI 生成视频 29%，实拍 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#16 00:15.040–00:16.720 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：AFILMBY / 抖音号: GeekDirector / GeekDirector / Q杜导来啦
- 文字轨（字幕/middle）：乘客止 / Staff Onl / 乘客 / Staff
- 文字轨（字幕/middle）：潮步履匆忙 / 骨动时，请勿靠近 / away when the door slides

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 30%，AI 生成视频 29%，实拍 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.48、用色 78 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#17 00:16.720–00:18.880 · 代码/模板渲染</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q杜导来啦
- 文字轨（画面内容文字/bottom）：Q 杜导来啦
- 文字轨（画面内容文字/middle）：哪粒微光照亮理想足迹 / Which glimmer of light illuminates the f

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 42%，3D 渲染 28%，AI 生成视频 14%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 14%，每百个亮像素 10 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 26%、95% 像素仅用 16 种颜色、横竖直边 18%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#18 00:18.880–00:20.760 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（字幕/bottom）：Q 杜导来啦 / Q杜导来啦
- 文字轨（文字/middle）：915.2

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 29%，3D 渲染 22%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 76 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#19 00:20.760–00:21.400 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号： GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（字幕/middle）：城市脉搏不息 / The city's pulse never stops

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 39%，实拍 32%，3D 渲染 17%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 236 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#20 00:21.400–00:21.960 · 实拍 + 代码/剪辑叠加（文字标注、字幕）；引入真实素材（实拍视频素材）</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（字幕/middle）：城市脉搏不息 / The city's pulse never stops
- [QwenWork(抽样看图复核10/62) 看图] 女子倚栏远眺城市夜景，字幕「城市楼撑不起」+英文小注，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 80%，AI 生成视频 5%，3D 渲染 4%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 242 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#21 00:21.960–00:23.080 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、动态贴纸/GIF）</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（字幕/middle）：城市脉搏不息 / 哪处星光穿越迷障 / The city's pulse never stops which starl / 城市脉搏不息哪处星光穿越迷障

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 45%，实拍 37%，3D 渲染 8%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.27、用色 249 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#22 00:23.080–00:23.920 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、动态贴纸/GIF）</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（文字/middle）：8T

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 31%，3D 渲染 18%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 148 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#23 00:23.920–00:25.120 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（字幕/bottom）：Q杜导来啦 / Q 杜导来啦
- 文字轨（文字/middle）：奔巳处香兼

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 29%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 130 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#24 00:25.120–00:26.120 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，3D 渲染 22%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 127 种、平坦块 8%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#25 00:26.120–00:30.280 · 代码/模板渲染</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（画面内容文字/bottom）：Q 杜导来啦
- 文字轨（画面内容文字/middle）：我可以成为光 / can / light / c a n

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 87%，屏幕录制/截图 6%，3D 渲染 2%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 3%，每百个亮像素 14 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 91%、95% 像素仅用 1 种颜色、横竖直边 17%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#26 00:30.280–00:32.040 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/middle）：抬头看

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 34%，AI 生成视频 28%，实拍 23%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#27 00:32.040–00:34.440 · 实拍 + 代码/剪辑叠加（字幕、文字标注、图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.4:1（相差 0.5 档）；硬光（明暗分界清楚）
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q杜导来啦
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（字幕/middle）：抬头看 / 拍头看

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 54%，AI 生成视频 33%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.00、用色 114 种、平坦块 0%
  - 时域噪声 1.40、逐像素不变比例 22%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#28 00:34.440–00:36.920 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；运镜拉；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM EY / 抖音号: GeekDirector / GeekDirecror / A FILMBY
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（字幕/middle）：穿越漩涡，冲破迷障 / 穿越漩涡， / ，冲破迷障

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 33%，3D 渲染 15%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.55、用色 75 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#29 00:36.920–00:38.760 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；高调光（整体明亮、几乎没有暗部）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.0:1（相差 0.0 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（字幕/bottom）：抖音号: GeekDirector / 抖音号:GeekDirector
- 文字轨（字幕/bottom）：Q杜导来啦 / Q 杜导来啦
- 文字轨（字幕/middle）：穿越漩涡，冲破迷障 / 穿越漩满，冲破速障

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 46%，3D 渲染 27%，AI 生成视频 14%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.72、用色 49 种、平坦块 0%
  - 时域噪声 1.65、逐像素不变比例 17%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#30 00:38.760–00:41.840 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏暖
- 画面里物体上的字（不是后期字幕）：抖音、小抖音、方向
- 文字轨（字幕/bottom）：抖音 / 小抖音 / 方向
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q杜导来啦
- 文字轨（文字/bottom）：Rega

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 43%，AI 生成视频 20%，实拍 16%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#31 00:41.840–00:42.880 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、标题）</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（字幕/bottom）：Regardless / d / irection / Regardle
- 文字轨（字幕/bottom）：方向 / 抖音 / 方
- 文字轨（字幕/bottom）：A FILMBY / 抖音号: GeekDirector / GeekDirector / A FILM BY
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 29%，3D 渲染 22%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.33、用色 66 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#32 00:42.880–00:44.240 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光画面左侧（侧光）；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（字幕/bottom）：Q杜导来啦 / Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 31%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.45、用色 73 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#33 00:44.240–00:48.400 · 代码/模板渲染</summary>

![shot_033](shots/shot_033.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q 杜导来啦
- 文字轨（画面内容文字/bottom）：Q 杜导来啦
- 文字轨（画面内容文字/middle）：近处有光 / There / nearby

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 88%，屏幕录制/截图 6%，3D 渲染 2%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 3%，每百个亮像素 15 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 92%、95% 像素仅用 1 种颜色、横竖直边 17%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#34 00:48.400–00:52.240 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、花字）</summary>

![shot_034](shots/shot_034.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：大特写；居中；运镜摇/移；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号：GeekDirector / GeekDirector / AFILMBY
- 文字轨（字幕/bottom）：Q 杜导来啦 / Q杜导来啦
- 文字轨（文字/middle）：在指间

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.39、用色 173 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#35 00:52.240–00:53.320 · 实拍 + 代码/剪辑叠加（文字标注、字幕）；引入真实素材（实拍视频素材）</summary>

![shot_035](shots/shot_035.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.9:1（相差 0.9 档）；中等柔度
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q 杜导来啦
- 文字轨（文字/middle）：在脚下
- [QwenWork(抽样看图复核10/62) 看图] 工装裤劳保鞋沾水泥灰走工地木板特写，金句「在脚下」，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 80%，AI 生成视频 5%，3D 渲染 4%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.38、用色 90 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#36 00:53.320–00:54.080 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_036](shots/shot_036.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/bottom）：卜抖音
- 文字轨（文字/middle）：在掌心

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 30%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.13、用色 99 种、平坦块 18%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#37 00:54.080–00:55.120 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_037](shots/shot_037.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜摇/移；主光画面右侧偏前方；硬光（明暗分界清楚）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（文字/middle）：在肩上

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 33%，AI 生成视频 29%，实拍 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#38 00:55.120–00:56.320 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、花字）</summary>

![shot_038](shots/shot_038.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光画面左侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（字幕/bottom）：YAMAHA / 抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / AFILM BY
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/middle）：在街头

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 40%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.59、用色 207 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#39 00:56.320–00:57.400 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、静态贴纸）</summary>

![shot_039](shots/shot_039.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM / 抖音号: GeekDirector / GeekDirect / GeekDirecto
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（文字/middle）：在巷尾

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.42、用色 170 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#40 00:57.400–00:58.640 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、花字、静态贴纸）</summary>

![shot_040](shots/shot_040.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；色调中性
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（字幕/bottom）：A FILMBY / 抖音号: GeekDirector / GeekDirector / Q 杜导来啦
- 文字轨（字幕/bottom）：Q杜导来啦 / Q 杜导来啦
- 文字轨（文字/middle）：在路边

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.42、用色 231 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#41 00:58.640–00:59.480 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_041](shots/shot_041.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（文字/middle）：在缝隙

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 58%，代码/模板渲染 15%，AI 生成视频 11%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 30%、95% 像素仅用 27 种颜色、横竖直边 26%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#42 00:59.480–01:03.640 · 静态图 + 推拉动效（设计/渲染图形） + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_042](shots/shot_042.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q 杜导来啦
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（字幕/middle）：是每一个平凡而又热爱的我们 / one of

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 76%，AI 生成视频 13%，屏幕录制/截图 5%（deterministic）
- 静帧来源：graphic
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 94%，残差 0.12px，无局部运动）→ 静态图推拉：缩放 +2.3%/s，平移 7px/s
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 3%，每百个亮像素 14 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 90%、95% 像素仅用 2 种颜色、横竖直边 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#43 01:03.640–01:04.040 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕、图形贴片、花字）</summary>

![shot_043](shots/shot_043.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/middle）：我可以

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 37%，AI 生成视频 26%，实拍 22%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#44 01:04.040–01:04.440 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、花字）</summary>

![shot_044](shots/shot_044.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：小抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（文字/middle）：我可以

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，3D 渲染 28%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 139 种、平坦块 18%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#45 01:04.440–01:04.840 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_045](shots/shot_045.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/middle）：我可以

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，实拍 27%，影视片段 19%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 102 种、平坦块 11%
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容
  - 画面嵌在黑边里（画面框 x0% y5% 宽100% 高90%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#46 01:04.840–01:05.240 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_046](shots/shot_046.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（文字/middle）：我可以

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 41%，实拍 34%，3D 渲染 14%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.38、用色 79 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#47 01:05.240–01:06.280 · 实拍 + 代码/剪辑叠加（字幕、文字标注、图形贴片、花字、动态贴纸/GIF）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_047](shots/shot_047.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 画面里物体上的字（不是后期字幕）：抖音
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / AFILM BY
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/middle）：我可以

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 52%，AI 生成视频 37%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.49、用色 150 种、平坦块 0%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#48 01:06.280–01:07.560 · 实拍 + 代码/剪辑叠加（字幕、文字标注、动态贴纸/GIF）；引入真实素材（实拍视频素材）</summary>

![shot_048](shots/shot_048.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.0:1（相差 0.1 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirettor / GeekDirector
- 文字轨（字幕/bottom）：Q 杜导来啦 / Q杜导来啦
- 文字轨（文字/middle）：去解码时光
- [QwenWork(抽样看图复核10/62) 看图] 俯拍围棋黑白子特写浅景深，金句「去解时代题」，实拍摆拍静物

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 77%，3D 渲染 6%，AI 生成视频 5%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.44、用色 42 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#49 01:07.560–01:08.680 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_049](shots/shot_049.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（字幕/bottom）：Q杜导来啦 / Q 杜导来啦
- 文字轨（文字/middle）：去穿透

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，实拍 38%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 102 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#50 01:08.680–01:09.360 · 实拍 + 代码/剪辑叠加（文字标注、字幕、图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_050](shots/shot_050.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：特写；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/middle）：去折射

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 45%，AI 生成视频 42%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.82、用色 127 种、平坦块 0%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#51 01:09.360–01:10.360 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_051](shots/shot_051.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/bottom）：卜抖音
- 文字轨（字幕/middle）：共创造 / 去创造

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 38%，AI 生成视频 25%，实拍 21%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#52 01:10.360–01:11.280 · 实拍 + 代码/剪辑叠加（文字标注、字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_052](shots/shot_052.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A.FILMB / 抖音号: GeekDirector / GeekDirecto / A FILM BY
- 文字轨（字幕/bottom）：Q杜导来啦 / 杜导来啦
- 文字轨（文字/middle）：去冒险

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 70%，AI 生成视频 19%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=3.34、用色 147 种、平坦块 1%
  - 时域噪声 1.66、逐像素不变比例 15%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#53 01:11.280–01:12.200 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_053](shots/shot_053.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/middle）：去眺望

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 40%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.39、用色 142 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#54 01:12.200–01:12.960 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_054](shots/shot_054.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/middle）：去追逐

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 37%，AI 生成视频 24%，实拍 20%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#55 01:12.960–01:14.320 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、图形贴片）</summary>

![shot_055](shots/shot_055.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/middle）：去发光

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 43%，实拍 36%，3D 渲染 11%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.39、用色 128 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#56 01:14.320–01:15.800 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注、花字）</summary>

![shot_056](shots/shot_056.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜摇/移；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏暖
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q杜导来啦
- 文字轨（字幕/bottom）：Q杜导来啦 / Q 杜导来啦
- 文字轨（文字/middle）：去迎接

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 57%，代码/模板渲染 14%，AI 生成视频 12%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 37%、95% 像素仅用 50 种颜色、横竖直边 23%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#57 01:15.800–01:18.200 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_057](shots/shot_057.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光画面左侧偏前方；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：AFILMBY / 抖音号：GeekDirector / GeekDirector / Q杜导来啦
- 文字轨（文字/middle）：去照亮褶皱
- 文字轨（文字/middle）：To illuminate the folds

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 40%，代码/模板渲染 24%，AI 生成视频 17%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#58 01:18.200–01:20.480 · 实拍 + 代码/剪辑叠加（文字标注、字幕、花字）；引入真实素材（实拍视频素材）</summary>

![shot_058](shots/shot_058.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.4 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q 杜导来啦
- 文字轨（字幕/bottom）：Q 杜导来啦 / Q杜导来啦
- 文字轨（文字/middle）：去温暖寒凉
- [QwenWork(抽样看图复核10/62) 看图] 逆光剪影持枪士兵侧影冷青调，金句逐字动画「去看眼寒冬」，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 70%，3D 渲染 10%，2D 动画 5%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 54%、95% 像素仅用 19 种颜色、横竖直边 20%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#59 01:20.480–01:22.360 · 实拍 + 代码/剪辑叠加（文字标注、字幕、花字）；引入真实素材（实拍视频素材）</summary>

![shot_059](shots/shot_059.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号： GeekDirector / GeekDirector / 抖音号: GeekDirector
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（文字/middle）：去温暖寒凉
- [QwenWork(抽样看图复核10/62) 看图] 纺织车间纱锭+蓝工装女工查设备，金句排比渐显，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 79%，AI 生成视频 5%，3D 渲染 4%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.45、用色 72 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#60 01:22.360–01:25.240 · 实拍 + 代码/剪辑叠加（文字标注、字幕、花字）；引入真实素材（实拍视频素材）</summary>

![shot_060](shots/shot_060.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；固定机位（三脚架/支架/放在桌上）；逆光/背景比主体亮；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：A FILM BY / 抖音号: GeekDirector / GeekDirector / Q 杜导来啦
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（字幕/middle）：与你 / 一起追光同行 / 与你一起追光同行
- [QwenWork(抽样看图复核10/62) 看图] 金色夕照两人西装背影并肩走向阳光长影，金句「与你一起披光同行」逐字动画，情绪收尾，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 79%，AI 生成视频 5%，3D 渲染 5%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.37、用色 70 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#61 01:25.240–01:27.440 · 代码/模板渲染</summary>

![shot_061](shots/shot_061.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音 / 小抖音
- 文字轨（画面内容文字/bottom）：抖音号: GeekDirector
- 文字轨（画面内容文字/bottom）：Q杜导来啦 / Q 杜导来啦
- 文字轨（画面内容文字/middle）：杜导来啦
- [QwenWork(抽样看图复核10/62) 看图] 自制落版卡：黑底白字「杜导来啦」渐亮，2.20s——非平台卡

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 91%，2D 动画 2%，屏幕录制/截图 2%（fused_agent）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（亮部平滑过渡只占 2%，每百个亮像素 16 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 画面由暗底上的饱和辉光构成、几乎没有材质纹理（细纹理像素 3%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 86%、95% 像素仅用 1 种颜色、横竖直边 23%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#62 01:27.440–01:30.440 · 代码/模板渲染</summary>

![shot_062](shots/shot_062.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：来抖音 发现更多创作者
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/middle）：抖音号: GeekDirector
- 文字轨（画面内容文字/middle）：抖音搜索 / 杜导来啦 / Q
- [QwenWork(抽样看图复核10/62) 看图] 抖音平台片尾卡：深蓝黑渐变底+圆形头像+抖音号GeekDirector+搜索框「抖音搜索 杜导来啦」+来抖音发现更多创作者，静态3.00s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 80%，AI 生成视频 10%，屏幕录制/截图 7%（fused_agent）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 4%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 76%、95% 像素仅用 8 种颜色、横竖直边 29%
  - 平坦底色上有大量细小高频细节（小字号文字/界面），像截图或文档画面
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（20%，周期 5）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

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
