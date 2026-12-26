# 这条视频是怎么做的：douyin_7717974031353367848.mp4

**怎么做的**：混合制作：实拍还是 AI 待确认 53% + 3D 渲染 19% + 实拍 15% + 静态图 + 推拉动效 9% + 代码/模板渲染 3% + 静帧停留 1%

- 2:05 · 横屏 4:3 · 88 个镜头，平均 1.4 秒一个
- 判断可靠度 54%，依据：工具测量 + AI 助手看图复核 10 镜
- ⚠️ 有 82 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | 实拍 51 镜（56%），待确认、3D 渲染 20 镜（19%）、AI 生成视频 5 镜（11%），待确认、静态图 + 推拉动效 7 镜（9%）、代码/模板渲染 3 镜（3%）、静帧停留 2 镜（1%）；含真实素材 51 镜（56%） | 分 12 个场景拍；AI 分 19 次生成；录屏 / 代码做动效；一张图做静帧或推拉 |
| **后期包装** | 字幕 3 句（中部，最多 1 行）：蓝字、字高 4.2%；入场：直接出现×3；花字 1 处（字号大、蓝色字）：「山中」；文字标注 38 处（其中 1 个跟着物体移动）：「抖音」、「抖音号: kk7889. Q」、「Q山明治」、「抖音号: kk7889. Q」、「抖音」、「抖音号: kk7889. Q」等；贴纸/动图 动态贴纸/GIF 4 处；音效卡点：文字标注出现 6 处、切镜 1 处；按台词定位 1 处（换文案时跟着这句话走，不按原秒数放）：花字「山中」 → 「All that un」开始后 0.0s；常驻图层 7 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–122.7s（2 段）、文字标注「抖音号: kk7889. Q」 0.0–122.8s（2 段）、文字标注「Q山明治」 0.0–118.4s（23 段）、动态贴纸/GIF 23.3–26.6s等 | 导出 `packaging/subtitles.srt` 对齐时间轴 |
| **声音配置** | 人声（真人录音）、背景音乐（129 BPM、待确认）、音效 8 种（共 13 处） | 人声：自己录；配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 2.0s | — | 整图推拉/平移 | 实拍 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:02.0 · 0.4s | — | 固定 | 3D 渲染 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:02.5 · 0.6s | — | 平滑运镜 | 实拍 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:03.1 · 0.5s | — | 手持晃动 | 3D 渲染 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:03.6 · 0.6s | — | 平滑运镜 | 实拍 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:04.2 · 3.6s | — | 固定 | AI 生成视频 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:07.8 · 1.3s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:09.1 · 1.7s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:10.8 · 1.2s | — | 平滑运镜 | 实拍 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:12.0 · 0.6s | — | 整图推拉/平移 | 实拍 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:12.6 · 0.5s | — | 固定 | 3D 渲染 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:13.2 · 2.9s | — | 整图推拉/平移 | AI 生成视频 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:16.1 · 2.4s | — | 平滑运镜 | 实拍 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:18.6 · 2.4s | — | 平滑运镜 | 实拍 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:21.0 · 1.1s | — | 平滑运镜 | 实拍 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:22.1 · 1.1s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:23.2 · 1.7s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:24.9 · 1.8s | — | 平滑运镜 | 实拍 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:26.7 · 3.1s | — | 平滑运镜 | 3D 渲染 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:29.8 · 1.6s | — | 平滑运镜 | 实拍 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:31.4 · 3.4s | — | 平滑运镜 | 实拍 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:34.8 · 0.5s | — | 平滑运镜 | 实拍 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:35.4 · 0.4s | — | 平滑运镜 | 实拍 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:35.7 · 0.5s | — | 平滑运镜 | 实拍 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:36.2 · 1.0s | — | 平滑运镜 | 实拍 |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:37.2 · 1.9s | — | 平滑运镜 | 实拍 |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:39.1 · 1.1s | — | 平滑运镜 | 3D 渲染 |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:40.2 · 1.1s | — | 平滑运镜 | 实拍 |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:41.3 · 1.2s | — | 平滑运镜 | 3D 渲染 |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:42.6 · 0.9s | — | 固定 | 静帧停留 |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:43.5 · 0.9s | — | 固定 | 静帧停留 |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:44.3 · 4.7s | — | 平滑运镜 | 实拍 |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:49.1 · 1.1s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:50.2 · 0.8s | — | 平滑运镜 | 3D 渲染 |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:51.1 · 0.9s | — | 平滑运镜 | 实拍 |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:52.0 · 0.6s | — | 手持晃动 | 实拍 |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:52.5 · 0.3s | — | 平滑运镜 | 实拍 |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:52.8 · 2.5s | — | 平滑运镜 | 3D 渲染 |
| 39 | ![#39](shots/shot_039_first.jpg) | 0:55.3 · 2.0s | — | 平滑运镜 | 实拍 |
| 40 | ![#40](shots/shot_040_first.jpg) | 0:57.3 · 0.5s | — | 固定 | 实拍 |
| 41 | ![#41](shots/shot_041_first.jpg) | 0:57.8 · 0.1s | — | 平滑运镜 | 3D 渲染 |
| 42 | ![#42](shots/shot_042_first.jpg) | 0:57.9 · 0.2s | — | 手持晃动 | 代码/模板渲染 |
| 43 | ![#43](shots/shot_043_first.jpg) | 0:58.1 · 0.6s | — | 手持晃动 | 实拍 |
| 44 | ![#44](shots/shot_044_first.jpg) | 0:58.7 · 1.3s | — | 平滑运镜 | 实拍 |
| 45 | ![#45](shots/shot_045_first.jpg) | 1:00.0 · 1.8s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 46 | ![#46](shots/shot_046_first.jpg) | 1:01.8 · 1.4s | — | 平滑运镜 | 实拍 |
| 47 | ![#47](shots/shot_047_first.jpg) | 1:03.1 · 1.8s | — | 平滑运镜 | 实拍 |
| 48 | ![#48](shots/shot_048_first.jpg) | 1:05.0 · 0.8s | — | 平滑运镜 | 实拍 |
| 49 | ![#49](shots/shot_049_first.jpg) | 1:05.7 · 0.8s | — | 平滑运镜 | 3D 渲染 |
| 50 | ![#50](shots/shot_050_first.jpg) | 1:06.5 · 1.4s | — | 平滑运镜 | 实拍 |
| 51 | ![#51](shots/shot_051_first.jpg) | 1:08.0 · 0.9s | — | 固定 | AI 生成视频 |
| 52 | ![#52](shots/shot_052_first.jpg) | 1:08.9 · 1.0s | — | 平滑运镜 | 实拍 |
| 53 | ![#53](shots/shot_053_first.jpg) | 1:09.9 · 2.9s | — | 平滑运镜 | 静态图 + 推拉动效 |
| 54 | ![#54](shots/shot_054_first.jpg) | 1:12.8 · 2.2s | — | 平滑运镜 | 实拍 |
| 55 | ![#55](shots/shot_055_first.jpg) | 1:15.0 · 0.5s | — | 平滑运镜 | 实拍 |
| 56 | ![#56](shots/shot_056_first.jpg) | 1:15.5 · 0.4s | — | 手持晃动 | 实拍 |
| 57 | ![#57](shots/shot_057_first.jpg) | 1:15.9 · 0.6s | — | 平滑运镜 | 实拍 |
| 58 | ![#58](shots/shot_058_first.jpg) | 1:16.5 · 0.4s | — | 固定 | 代码/模板渲染 |
| 59 | ![#59](shots/shot_059_first.jpg) | 1:16.9 · 0.4s | — | 平滑运镜 | 3D 渲染 |
| 60 | ![#60](shots/shot_060_first.jpg) | 1:17.3 · 0.6s | — | 平滑运镜 | 实拍 |
| 61 | ![#61](shots/shot_061_first.jpg) | 1:18.0 · 4.1s | — | 固定 | AI 生成视频 |
| 62 | ![#62](shots/shot_062_first.jpg) | 1:22.1 · 1.4s | — | 平滑运镜 | 实拍 |
| 63 | ![#63](shots/shot_063_first.jpg) | 1:23.5 · 0.8s | — | 平滑运镜 | 3D 渲染 |
| 64 | ![#64](shots/shot_064_first.jpg) | 1:24.3 · 1.1s | — | 平滑运镜 | 3D 渲染 |
| 65 | ![#65](shots/shot_065_first.jpg) | 1:25.4 · 0.5s | — | 平滑运镜 | 3D 渲染 |
| 66 | ![#66](shots/shot_066_first.jpg) | 1:25.8 · 0.5s | — | 平滑运镜 | 实拍 |
| 67 | ![#67](shots/shot_067_first.jpg) | 1:26.3 · 1.8s | — | 平滑运镜 | 3D 渲染 |
| 68 | ![#68](shots/shot_068_first.jpg) | 1:28.1 · 0.9s | — | 平滑运镜 | 实拍 |
| 69 | ![#69](shots/shot_069_first.jpg) | 1:29.0 · 1.0s | — | 平滑运镜 | 3D 渲染 |
| 70 | ![#70](shots/shot_070_first.jpg) | 1:30.0 · 0.8s | — | 平滑运镜 | 实拍 |
| 71 | ![#71](shots/shot_071_first.jpg) | 1:30.8 · 1.0s | — | 平滑运镜 | 实拍 |
| 72 | ![#72](shots/shot_072_first.jpg) | 1:31.8 · 2.2s | — | 平滑运镜 | 3D 渲染 |
| 73 | ![#73](shots/shot_073_first.jpg) | 1:34.0 · 0.7s | — | 平滑运镜 | 实拍 |
| 74 | ![#74](shots/shot_074_first.jpg) | 1:34.7 · 1.0s | — | 平滑运镜 | 实拍 |
| 75 | ![#75](shots/shot_075_first.jpg) | 1:35.8 · 0.7s | — | 平滑运镜 | 实拍 |
| 76 | ![#76](shots/shot_076_first.jpg) | 1:36.5 · 0.6s | — | 平滑运镜 | 实拍 |
| 77 | ![#77](shots/shot_077_first.jpg) | 1:37.1 · 2.0s | — | 平滑运镜 | 实拍 |
| 78 | ![#78](shots/shot_078_first.jpg) | 1:39.2 · 1.2s | — | 平滑运镜 | 实拍 |
| 79 | ![#79](shots/shot_079_first.jpg) | 1:40.4 · 0.6s | — | 平滑运镜 | 实拍 |
| 80 | ![#80](shots/shot_080_first.jpg) | 1:41.0 · 1.3s | — | 平滑运镜 | 实拍 |
| 81 | ![#81](shots/shot_081_first.jpg) | 1:42.3 · 0.7s | — | 平滑运镜 | 3D 渲染 |
| 82 | ![#82](shots/shot_082_first.jpg) | 1:42.9 · 1.0s | — | 平滑运镜 | 3D 渲染 |
| 83 | ![#83](shots/shot_083_first.jpg) | 1:44.0 · 3.3s | — | 平滑运镜 | 3D 渲染 |
| 84 | ![#84](shots/shot_084_first.jpg) | 1:47.3 · 2.2s | — | 整图推拉/平移 | AI 生成视频 |
| 85 | ![#85](shots/shot_085_first.jpg) | 1:49.5 · 6.0s | — | 整图推拉/平移 | 实拍 |
| 86 | ![#86](shots/shot_086_first.jpg) | 1:55.5 · 2.4s | — | 整图推拉/平移 | 实拍 |
| 87 | ![#87](shots/shot_087_first.jpg) | 1:58.0 · 4.7s | — | 平滑运镜 | 实拍 |
| 88 | ![#88](shots/shot_088_first.jpg) | 2:02.7 · 3.0s | — | 固定（主体在动） | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）；人脸检测器在这些镜头看到脸（真人或角色）：#9、#20、#28、#29、#47、#54、#62、#70

## 拍法与打光

- 取景：景别 近景 49%、中景 25%、全景 16%；主体是画面清晰区域（没有人脸，景别为估算）
- 机位：移动机位（稳定器/手持平移） 81%、固定机位（三脚架/支架/放在桌上） 16%、手持 2%；常见运镜 推
- 打光：侧前方主光 + 补光（标准布光）。主光 画面右侧偏前方，与主体同高；光比 约 1.4:1（相差 0.5 档）；柔光（明暗过渡宽）；色温中性（约 5000K）；背景明显虚化（浅景深/人像模式）
- 调色：暗调低饱和（电影感）；饱和度正常、对比正常、黑位正常、整体中性
- 形式：手持拍物品（开箱/带货/第一视角）（人脸为主体 17%、物品/手为主体 83%、手持 84%）

<details class="ref"><summary>逐项测量与看图结果（6 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 近景 | 测量 |
| 机位 | 拍摄方式 | 移动机位（稳定器/手持平移） | 测量 |
| 打光 | 软硬 | 柔光（明暗过渡宽） | 测量 |
| 打光 | 色温 | 中性（约 5000K） | 测量 |
| 调色 | 调色风格 | 暗调低饱和（电影感） | 测量 |
| 形式 | 视频形式 | 手持拍物品（开箱/带货/第一视角） | 测量 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 字幕 3 句（中部，最多 1 行）：蓝字、字高 4.2%；入场：直接出现×3
- 花字 1 处（字号大、蓝色字）：「山中」
- 文字标注 38 处（其中 1 个跟着物体移动）：「抖音」、「抖音号: kk7889. Q」、「Q山明治」、「抖音号: kk7889. Q」、「抖音」、「抖音号: kk7889. Q」等
- 贴纸/动图 动态贴纸/GIF 4 处
- 音效卡点：文字标注出现 6 处、切镜 1 处
- 按台词定位 1 处（换文案时跟着这句话走，不按原秒数放）：花字「山中」 → 「All that un」开始后 0.0s
- 常驻图层 7 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–122.7s（2 段）、文字标注「抖音号: kk7889. Q」 0.0–122.8s（2 段）、文字标注「Q山明治」 0.0–118.4s（23 段）、动态贴纸/GIF 23.3–26.6s等

<details class="ref"><summary>文字时间轴（42 条）</summary>

| 时间 | 类型 | 文字 | 样式 | 入场 / 出场 | 音效 |
|---|---|---|---|---|---|
| 0.00–5.10s | 文字标注 | 抖音 | 白字、字高 6.2%（约 45px） | 直接消失 | click |
| 0.00–3.20s | 文字标注 | 抖音号: kk7889. ⏎ Q山明治 | 黑字、白描边、字高 3.7%（约 26px） | 直接消失 | — |
| 0.00–2.50s | 文字标注 | Q山明治 | 蓝字、白描边、粗体、字高 3.8%（约 27px） | 直接消失 | — |
| 3.10–5.00s | 文字标注 | 抖音号: kk7889. ⏎ Q 山明治 | 黑字、白描边、字高 3.9%（约 28px） | 直接出现 / 滑出 | — |
| 5.10–122.80s | 文字标注 | 抖音号: kk7889. ⏎ Q 山明治 | 黑字、白描边、字高 3.9%（约 28px） | 直接出现 / 直接消失 | — |
| 5.20–122.70s | 文字标注 | 抖音 | 白字、字高 6.1%（约 44px） | 弹出 / 缩小消失 | — |
| 5.70–7.90s | 花字 | 山中 | 蓝字、白描边、字高 19.2%（约 138px） | 直接出现 / 直接消失 | — |
| 5.70–7.90s | 字幕 | All that un | 蓝字、字高 4.2%（约 30px） | 直接出现 / 直接消失 | — |
| 5.70–7.90s | 文字标注 | 万事 | 白字、青描边、关键词白色高亮、字高 17.4%（约 125px） | 直接出现 / 直接消失 | — |
| 5.70–7.90s | 文字标注 | 云南·景邁山 | 灰字、关键词灰色高亮、字高 3.8%（约 27px） | 直接出现 / 直接消失 | — |
| 10.10–12.60s | 文字标注 | Q山明治 | 灰字、粗体、字高 4.4%（约 32px） | — | — |
| 14.80–17.30s | 文字标注 | Q 山明治 | 黑字、白描边、粗体、字高 4.4%（约 32px） | — | — |
| 16.90–19.40s | 文字标注 | Q 山明治 | 灰字、字高 4.4%（约 32px） | — | — |
| 20.00–23.60s | 文字标注 | Q山明治 | 蓝字、白描边、粗体、字高 3.8%（约 27px） | — | — |
| 23.60–24.70s | 文字标注 | 树红茶 | 棕字、棕描边、字高 11.4%（约 82px） | 滑入 / 淡出（中途有弹跳/变色） | — |
| 24.20–28.30s | 文字标注 | Q山明治 | 黑字、字高 3.8%（约 27px） | — | — |
| 26.20–26.80s | 文字标注·跟随物体 | 依永茶坊欢 | 棕字、棕描边、字高 12.4%（约 89px） | 逐字 / 直接消失 | ding |
| 29.40–32.00s | 文字标注 | Q 山明治 | 黑字、白描边、粗体、字高 4.0%（约 29px） | — | — |
| 33.50–34.90s | 文字标注 | 5 | 白字、字高 8.8%（约 63px） | 直接出现 / 直接消失 | — |
| 35.30–37.20s | 文字标注 | Q山明治 | 青字、白描边、字高 4.4%（约 32px） | 直接出现 | — |
| 37.80–41.90s | 文字标注 | Q山明治 | 黑字、白描边、字高 4.2%（约 30px） | — | — |
| 42.60–43.50s | 字幕 | 4 | 灰字、字高 3.6%（约 26px） | 直接出现 / 直接消失 | — |
| 42.60–44.40s | 文字标注 | HUAWEI Mate90 Pro  XMAGE | 灰字、关键词白色高亮、字高 2.2%（约 16px） | 直接出现 / 直接消失 | — |
| 50.90–55.00s | 文字标注 | Q 山明治 | 黑字、白描边、字高 4.4%（约 32px） | — | — |
| 54.10–56.60s | 文字标注 | Q 山明治 | 黑字、白描边、字高 4.7%（约 34px） | — | — |
| 57.20–60.80s | 文字标注 | Q山明治 | 绿字、白描边、字高 4.3%（约 31px） | — | pop |
| 60.70–61.40s | 文字标注 | Q山明治 | 黑字、白描边、字高 4.4%（约 31px） | 逐字 / 滑出 | click |
| 62.50–63.20s | 文字标注 | Q山明治 | 灰字、字高 4.3%（约 31px） | 逐字 / 直接消失 | pop |
| 63.50–67.60s | 文字标注 | Q山明治 | 灰字、关键词黑色高亮、粗体、字高 4.2%（约 30px） | — | — |
| 66.60–70.20s | 文字标注 | Q山明治 | 棕字、白描边、粗体、字高 3.8%（约 27px） | — | — |
| 74.00–76.50s | 文字标注 | Q山明治 | 灰字、字高 4.4%（约 32px） | 直接出现 | — |
| 76.60–79.10s | 文字标注 | Q 山明治 | 黑字、白描边、字高 4.0%（约 29px） | — | — |
| 79.70–82.20s | 文字标注 | Q山明治 | 黑字、白描边、字高 3.8%（约 27px） | — | click |
| 81.30–84.30s | 文字标注 | Q山明治 | 黑字、白描边、字高 4.5%（约 32px） | — | — |
| 83.40–86.40s | 文字标注 | Q山明治 | 棕字、白描边、字高 4.7%（约 34px） | — | — |
| 88.60–91.20s | 文字标注 | Q山明治 | 黑字、白描边、粗体、字高 4.6%（约 33px） | — | — |
| 92.80–99.50s | 文字标注 | Q山明治 | 黑字、字高 4.4%（约 32px） | — | — |
| 99.10–103.70s | 文字标注 | Q山明治 | 黑字、白描边、字高 4.4%（约 32px） | — | — |
| 106.40–109.00s | 文字标注 | Q 山明治 | 灰字、白描边、字高 4.4%（约 32px） | — | — |
| 108.00–111.10s | 文字标注 | Q 山明治 | 灰字、白描边、粗体、字高 4.4%（约 32px） | — | — |
| 114.80–118.40s | 文字标注 | Q 山明治 | 黑字、白描边、粗体、字高 4.3%（约 31px） | — | — |
| 122.80–125.73s | 字幕 | 抖音号: kk7889. | 白字、字高 4.6%（约 33px） | 直接出现 | — |

</details>

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 23.30–26.60s | 动态贴纸/GIF | x65% y53% 宽15% 高13% | 在动 | 中（跨切镜不变） | ![sticker_01](packaging/sticker_01.jpg) |
| 60.10–63.00s | 动态贴纸/GIF | x5% y20% 宽10% 高20% | 在动 | 中（跨切镜不变） | ![sticker_02](packaging/sticker_02.jpg) |
| 63.20–65.60s | 动态贴纸/GIF | x35% y27% 宽10% 高13% | 在动 | 中（跨切镜不变） | ![sticker_03](packaging/sticker_03.jpg) |
| 86.40–88.90s | 动态贴纸/GIF | x20% y7% 宽10% 高13% | 在动 | 中（跨切镜不变） | ![sticker_04](packaging/sticker_04.jpg) |

| 时间 | 元素 | 跟哪句台词 |
|---|---|---|
| 5.70s | 花字「山中」 | 「All that un」开始后 0.0s |

- 复刻：字幕文件 `packaging/subtitles.srt` 可直接导入剪辑软件换成自己的话；带样式的字幕/花字版本在 `packaging/overlays.ass`；贴纸和动图去素材库找同款

## 声音

**人声**

- 偏女声；是唱的
- 来源：真人录音
- 复刻：自己录：手机或领夹麦贴近嘴，安静房间里录；台词照「内容与结构」的脚本表改写

**配乐**

- 节奏：129 BPM；F major；片尾提前结束
- 来源：待确认
- 复刻：原曲倾向现成曲库配乐：按 BPM/情绪/调性在曲库检索同类曲，或用 AI 生成相近风格的免版权曲

**音效**（13 处，8 种声音）

| 声音 | 试听 | 类型 | 次数 | 出现在 | 对应画面 |
|---|---|---|---|---|---|
| F1 | [试听](sfx/sfx_01.wav) | click | 1 | 0.1s | 文字标注「抖音」出现 |
| F2 | [试听](sfx/sfx_02.wav) | pop | 3 | 0.6s、49.0s、57.1s | 切镜；文字标注「Q山明治」出现 |
| F3 | [试听](sfx/sfx_03.wav) | ding | 1 | 26.3s | 文字标注「依永茶坊欢」出现 |
| F4 | [试听](sfx/sfx_04.wav) | click | 1 | 27.9s | — |
| F5 | [试听](sfx/sfx_05.wav) | click | 1 | 60.7s | 文字标注「Q山明治」出现 |
| F6 | [试听](sfx/sfx_06.wav) | pop | 4 | 61.1s、62.0s、62.5s、72.1s | 文字标注「Q山明治」出现 |
| F7 | [试听](sfx/sfx_07.wav) | pop | 1 | 61.6s | — |
| F8 | [试听](sfx/sfx_08.wav) | click | 1 | 79.8s | 文字标注「Q山明治」出现 |

- 复刻：听一下每种声音，到剪辑软件的音效库找同类的，放到「出现在」的时间点

**听分轨**

- 人声：[stems/vocals.wav](stems/vocals.wav)
- 配乐：[stems/music.wav](stems/music.wav)

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -13.3 dBFS，峰值 0.0 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 3.4dB，镜头内 3.6dB）
- 人声占 11% 时长，基频约 206.1Hz
- 人声来源：真人录音（真人录音 73%，TTS 配音 20%，AI 视频原生对白（随画面生成） 7%）
  - 56% 的画面偏实拍（还没看图确认）：人声多为同期录音或真人配音
- 速度也可能是 64.6/258.4 BPM；配乐占 60% 时长（10.48–112.33s）；段落变化点 5.0s, 10.0s, 31.5s, 44.5s, 84.5s, 107.5s, 112.0s, 116.5s；18% 的切点落在节拍上（随机约 18%）
- 配乐来源：待确认（现成曲库配乐 60%，AI 生成音乐 20%，现成知名歌曲 20%）
  - 音乐是给画面垫底的配乐：普通视频的配乐大概率来自现成曲库（先验）
  - 除了视频形式的先验和片尾形状这类弱证据，没有关于这段音乐本身的证据（没听出来源、没有平台音乐信息）：来源待确认，AI 生成的配乐在这里和曲库配乐分不开
  - 确认方法：在抖音/小红书原视频页面看音乐标签：显示歌名 → 现成曲目；显示「@作者创作的原声」→ 作者自己上传（MV 类多为 AI 歌）
  - 确认方法：用汽水音乐/QQ 音乐「听歌识曲」或 ACRCloud 识别：识别得到就是现成歌曲

</details>

## 不确定点

- 镜头 #1（0.0–2.0s）：实拍 只有 34% 置信，次选 静态图 + 推拉动效
- 镜头 #3（2.5–3.1s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #4（3.1–3.6s）：3D 渲染 只有 41% 置信，次选 实拍
- 镜头 #5（3.6–4.2s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #6（4.2–7.8s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #7（7.8–9.1s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #8（9.1–10.8s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #9（10.8–12.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #10（12.0–12.6s）：实拍 只有 33% 置信，次选 静态图 + 推拉动效
- 镜头 #11（12.6–13.2s）：3D 渲染 只有 34% 置信，次选 实拍
- 镜头 #12（13.2–16.1s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #13（16.1–18.6s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #14（18.6–21.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #15（21.0–22.1s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #16（22.1–23.2s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #17（23.2–24.9s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #18（24.9–26.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #19（26.7–29.8s）：3D 渲染 只有 34% 置信，次选 实拍
- 镜头 #20（29.8–31.4s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #21（31.4–34.8s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #22（34.8–35.4s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #23（35.4–35.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #24（35.7–36.2s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #26（37.2–39.1s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #27（39.1–40.2s）：3D 渲染 只有 31% 置信，次选 实拍
- 镜头 #28（40.2–41.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #29（41.3–42.6s）：3D 渲染 只有 30% 置信，次选 实拍
- 镜头 #30（42.6–43.5s）：静帧停留 只有 56% 置信，次选 代码/模板渲染
- 镜头 #30（42.6–43.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #31（43.5–44.3s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #32（44.3–49.1s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #33（49.1–50.2s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #34（50.2–51.1s）：3D 渲染 只有 35% 置信，次选 实拍
- 镜头 #35（51.1–52.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #36（52.0–52.5s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #37（52.5–52.8s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #38（52.8–55.3s）：3D 渲染 只有 31% 置信，次选 实拍
- 镜头 #39（55.3–57.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #41（57.8–57.9s）：3D 渲染 只有 51% 置信，次选 实拍
- 镜头 #42（57.9–58.1s）：代码/模板渲染 只有 48% 置信，次选 3D 渲染
- 镜头 #43（58.1–58.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #44（58.7–60.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #45（60.0–61.8s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #46（61.8–63.1s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #47（63.1–65.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #48（65.0–65.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #49（65.7–66.5s）：3D 渲染 只有 33% 置信，次选 实拍
- 镜头 #50（66.5–68.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #51（68.0–68.9s）：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 镜头 #52（68.9–69.9s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #53（69.9–72.8s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #54（72.8–75.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #56（75.5–75.9s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #57（75.9–76.5s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #59（76.9–77.3s）：3D 渲染 只有 52% 置信，次选 实拍
- 镜头 #60（77.3–78.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #61（78.0–82.1s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #62（82.1–83.5s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #63（83.5–84.3s）：3D 渲染 只有 35% 置信，次选 实拍
- 镜头 #64（84.3–85.4s）：3D 渲染 只有 51% 置信，次选 代码/模板渲染
- 镜头 #65（85.4–85.8s）：3D 渲染 只有 48% 置信，次选 实拍
- 镜头 #66（85.8–86.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #67（86.3–88.1s）：3D 渲染 只有 30% 置信，次选 实拍
- 镜头 #68（88.1–89.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #71（90.8–91.8s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #72（91.8–94.0s）：3D 渲染 只有 32% 置信，次选 实拍
- 镜头 #73（94.0–94.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #74（94.7–95.8s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #75（95.8–96.5s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #76（96.5–97.1s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #77（97.1–99.2s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #78（99.2–100.4s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #79（100.4–101.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #80（101.0–102.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #81（102.3–102.9s）：3D 渲染 只有 44% 置信，次选 实拍
- 镜头 #82（102.9–104.0s）：3D 渲染 只有 36% 置信，次选 实拍
- 镜头 #83（104.0–107.3s）：3D 渲染 只有 49% 置信，次选 代码/模板渲染
- 镜头 #84（107.3–109.5s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #85（109.5–115.5s）：实拍 只有 32% 置信，次选 静态图 + 推拉动效
- 镜头 #86（115.5–118.0s）：实拍 只有 33% 置信，次选 静态图 + 推拉动效
- 声音没有 AI 听过（复核只看了画面）：人声是真人还是 TTS 是按波形推断的；音效是从单独分离出的音效轨里找的，类型是按声音特征估的。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（60%），确认方法见「声音」

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「桌拍 / 开箱 / 带货」。按下面的顺序做，每步要的细节在后面对应的小节里。

1. **写内容**：照分镜表的 88 个镜头逐镜写自己的画面
2. **拍摄**：12 个场景，同一场景的镜头一起拍；以近景为主；光：侧前方主光 + 补光（标准布光），主光：LED + 柔光箱从桌面一侧 45° 斜上方打；调色暗调低饱和（电影感）（机位清单在「拍摄」）
3. **补提示词**：这次没开看图，生成单元里的镜头描述是空的；先让 agent 看图补写
4. **AI 生成**：19 次生成（共 38 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
5. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
6. **配音**：原片是真人录音；自己录或用 TTS 配
7. **剪辑**：按分镜表的顺序和时长剪，原片 88 个镜头、平均 1.4 秒一刀；5 处转场在「剪辑」
8. **字幕和花字**：字幕导入 `packaging/subtitles.srt` 换成自己的话，样式：蓝字；花字 1 处、贴纸/动图 4 处；时间和样式在「剪辑包装层」
9. **配乐**：找同速度、同情绪的曲子（来源待确认，约 129 BPM，F 大调）
10. **音效**：13 处，按「声音」里的时间点从音效库找同类的放上
11. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #1（成片 2.04s）
- 布光：逆光/背景比主体亮，主光正面，偏冷（日光/冷白 LED）
- 机位 中景 · 固定机位（三脚架/支架/放在桌上） · 推：镜头 #1，成片 2.04s，建议拍 4.0s

**S2**：镜头 #3、#5、#9、#14、#15、#18、#21–#26、#28、#32、#35–#37、#39、#50、#52、#54–#56、#60、#66、#70、#71、#73、#76、#79、#80、#85–#87（成片 49.98s）
- 布光：侧前方主光 + 补光（标准布光），主光画面左侧偏前方，中性（约 5000K）
- 机位 全景 · 移动机位（稳定器/手持平移） · 拉/推/摇/移：镜头 #5、#14、#21、#35、#66、#70、#76，成片 9.28s，建议拍 23.3s
- 机位 全景 · 手持 · 拉：镜头 #56，成片 0.4s，建议拍 2.4s
- 机位 中景 · 移动机位（稳定器/手持平移） · 拉/推/摇/移：镜头 #3、#15、#23、#32、#37、#50、#52、#55、#71、#73，成片 11.81s，建议拍 31.8s
- 机位 中景 · 手持 · 摇/移：镜头 #36，成片 0.57s，建议拍 2.6s
- 机位 近景 · 移动机位（稳定器/手持平移） · 拉/推/摇/移：镜头 #18、#22、#24–#26、#28、#39、#54、#60、#79、#80、#87，成片 18.28s，建议拍 42.3s
- 机位 近景 · 固定机位（三脚架/支架/放在桌上） · 推：镜头 #85、#86，成片 8.47s，建议拍 12.5s
- 机位 特写 · 移动机位（稳定器/手持平移） · 拉：镜头 #9，成片 1.17s，建议拍 3.2s

**S3**：镜头 #10（成片 0.63s）
- 布光：夜景/弱光环境光，没有专门补光，主光画面右侧偏前方，偏冷（日光/冷白 LED）
- 机位 全景 · 固定机位（三脚架/支架/放在桌上） · 推：镜头 #10，成片 0.63s，建议拍 2.6s

**S4**：镜头 #13、#74、#75、#77（成片 6.24s）
- 布光：正面柔光（平光），主光正面，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 拉：镜头 #74，成片 1.03s，建议拍 3.0s
- 机位 近景 · 移动机位（稳定器/手持平移） · 拉/推：镜头 #13、#75、#77，成片 5.21s，建议拍 11.2s

**S5**：镜头 #20（成片 1.6s）
- 布光：正面柔光（平光），主光正面，偏暖（约 3000–4000K）
- 机位 特写 · 移动机位（稳定器/手持平移） · 推：镜头 #20，成片 1.6s，建议拍 3.6s

**S6**：镜头 #40（成片 0.47s）
- 布光：夜景/弱光环境光，没有专门补光，主光画面右侧，偏冷（日光/冷白 LED）
- 机位 全景 · 固定机位（三脚架/支架/放在桌上） · 摇/移：镜头 #40，成片 0.47s，建议拍 2.5s

**S7**：镜头 #43（成片 0.63s）
- 布光：侧前方主光 + 补光（标准布光），主光画面右侧偏前方，中性（约 5000K）
- 机位 全景 · 手持 · 拉：镜头 #43，成片 0.63s，建议拍 2.6s

**S8**：镜头 #44、#46–#48（成片 5.27s）
- 布光：侧前方主光 + 补光（标准布光），主光画面右侧偏前方，中性（约 5000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 推：镜头 #44，成片 1.3s，建议拍 3.3s
- 机位 近景 · 移动机位（稳定器/手持平移） · 推：镜头 #48，成片 0.77s，建议拍 2.8s
- 机位 特写 · 移动机位（稳定器/手持平移） · 拉/摇/移：镜头 #46、#47，成片 3.2s，建议拍 7.2s

**S9**：镜头 #57（成片 0.63s）
- 布光：夜景/弱光环境光，没有专门补光，主光画面右侧偏前方，偏冷（日光/冷白 LED）
- 机位 近景 · 移动机位（稳定器/手持平移） · 推：镜头 #57，成片 0.63s，建议拍 2.6s

**S10**：镜头 #62（成片 1.4s）
- 布光：单侧主光，补光很弱（明暗对比强），主光画面左侧，偏冷（日光/冷白 LED）
- 机位 大特写 · 移动机位（稳定器/手持平移） · 拉：镜头 #62，成片 1.4s，建议拍 3.4s

**S11**：镜头 #68（成片 0.9s）
- 布光：逆光/背景比主体亮，主光正面，中性（约 5000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 推：镜头 #68，成片 0.9s，建议拍 2.9s

**S12**：镜头 #78（成片 1.24s）
- 布光：正面柔光（平光），主光正面，偏暖（约 3000–4000K）
- 机位 近景 · 移动机位（稳定器/手持平移） · 推：镜头 #78，成片 1.24s，建议拍 3.2s

器材（按测得的光线推的）：
- 主光：LED + 柔光箱从桌面一侧 45° 斜上方打
- 另一侧白卡/反光板补光
- 可选：后方加一盏轮廓灯勾边

### AI 生成

**分 19 次生成，共 38 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8、G9、G10、G11、G12、G13、G14、G15、G16、G17、G18、G19 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #2 | 2.0–2.5s | 生成 4s，剪到 0.4s | 参考图 |
| G2 | #4 | 3.1–3.6s | 生成 4s，剪到 0.5s | 参考图 |
| G3 | #6 | 4.2–7.8s | 3.6s | 参考图 |
| G4 | #11、#12 | 12.6–16.1s | 生成 4s，剪到 3.5s | 参考图 |
| G5 | #19 | 26.7–29.8s | 生成 4s，剪到 3.1s | 参考图 |
| G6 | #27 | 39.1–40.2s | 生成 4s，剪到 1.1s | 参考图 |
| G7 | #29 | 41.3–42.6s | 生成 4s，剪到 1.2s | 参考图 |
| G8 | #34 | 50.2–51.1s | 生成 4s，剪到 0.8s | 参考图 |
| G9 | #38 | 52.8–55.3s | 生成 4s，剪到 2.5s | 参考图 |
| G10 | #41 | 57.8–57.9s | 生成 4s，剪到 0.1s | 参考图 |
| G11 | #49 | 65.7–66.5s | 生成 4s，剪到 0.8s | 参考图 |
| G12 | #51 | 68.0–68.9s | 生成 4s，剪到 0.9s | 参考图 |
| G13 | #59 | 76.9–77.3s | 生成 4s，剪到 0.4s | 参考图 |
| G14 | #61 | 78.0–82.1s | 生成 5s，剪到 4.1s | 参考图 |
| G15 | #63–#65 | 83.5–85.8s | 生成 4s，剪到 2.3s | 参考图 |
| G16 | #67 | 86.3–88.1s | 生成 4s，剪到 1.8s | 参考图 |
| G17 | #69 | 89.0–90.0s | 生成 4s，剪到 1.0s | 参考图 |
| G18 | #72 | 91.8–94.0s | 生成 4s，剪到 2.2s | 参考图 |
| G19 | #81–#84 | 102.3–109.5s | 生成 8s，剪到 7.2s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播是真人录的：单独录好再混进去，不让视频模型生成，方便改文案和卡时间
- 包装层：生成镜头上的文字标注、花字、字幕、贴纸属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（25 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #2 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_002_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot002.png` |
| #4 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_004_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot004.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #11 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_011_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot011.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #19 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_019_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot019.png` |
| #27 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_027_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot027.png` |
| #29 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_029_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot029.png` |
| #34 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_034_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot034.png` |
| #38 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_038_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot038.png` |
| #41 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_041_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot041.png` |
| #49 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_049_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot049.png` |
| #51 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_051_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot051.png` |
| #59 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_059_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot059.png` |
| #61 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_061_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot061.png` |
| #63 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_063_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot063.png` |
| #64 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_064_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot064.png` |
| #65 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_065_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot065.png` |
| #67 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_067_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot067.png` |
| #69 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_069_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot069.png` |
| #72 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_072_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot072.png` |
| #81 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_081_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot081.png` |
| #82 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_082_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot082.png` |
| #83 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_083_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot083.png` |
| #84 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_084_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot084.png` |

- **#2 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面上部左侧，镜头推
- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面左侧，镜头拉
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面下部右侧
- **#11 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面下部右侧
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面上部正中，镜头推
- **#19 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面下部左侧，镜头摇/移
- **#27 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面下部右侧，镜头摇/移
- **#29 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面右侧，镜头摇/移
- **#34 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面下部右侧，镜头拉
- **#38 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面上部右侧，镜头推
- **#41 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面下部右侧，镜头拉
- **#49 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面右侧，镜头推
- **#51 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面左侧
- **#59 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面下部右侧，镜头推
- **#61 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面下部正中
- **#63 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面下部右侧，镜头拉
- **#64 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面下部右侧，镜头推
- **#65 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面下部右侧，镜头推
- **#67 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面下部右侧，镜头拉
- **#69 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面右侧，镜头拉
- **#72 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面下部右侧，镜头摇/移
- **#81 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面下部右侧，镜头推
- **#82 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面下部右侧，镜头拉
- **#83 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面下部右侧，镜头摇/移
- **#84 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面下部右侧

</details>

<details><summary>G1 · 镜头 #2 · 0.4s</summary>

- 参考图：原片镜头 #2 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #4 · 0.5s</summary>

- 参考图：原片镜头 #4 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #6 · 3.6s</summary>

- 参考图：原片镜头 #6 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #11、#12 · 3.5s</summary>

- 参考图：原片镜头 #11、#12 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.534, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #19 · 3.1s</summary>

- 参考图：原片镜头 #19 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #27 · 1.1s</summary>

- 参考图：原片镜头 #27 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #29 · 1.2s</summary>

- 参考图：原片镜头 #29 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #34 · 0.8s</summary>

- 参考图：原片镜头 #34 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · 镜头 #38 · 2.5s</summary>

- 参考图：原片镜头 #38 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G10 · 镜头 #41 · 0.1s</summary>

- 参考图：原片镜头 #41 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G11 · 镜头 #49 · 0.8s</summary>

- 参考图：原片镜头 #49 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G12 · 镜头 #51 · 0.9s</summary>

- 参考图：原片镜头 #51 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G13 · 镜头 #59 · 0.4s</summary>

- 参考图：原片镜头 #59 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G14 · 镜头 #61 · 4.1s</summary>

- 参考图：原片镜头 #61 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G15 · 镜头 #63–#65 · 2.3s</summary>

- 参考图：原片镜头 #63、#64、#65 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.767, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.835, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G16 · 镜头 #67 · 1.8s</summary>

- 参考图：原片镜头 #67 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G17 · 镜头 #69 · 1.0s</summary>

- 参考图：原片镜头 #69 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G18 · 镜头 #72 · 2.2s</summary>

- 参考图：原片镜头 #72 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G19 · 镜头 #81–#84 · 7.2s</summary>

- 参考图：原片镜头 #81、#82、#83、#84 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, medium-soft, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.667, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.701, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:05.004, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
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

- 段1：镜头 #42（57.9–58.1s）
- 段2：镜头 #58（76.5–76.9s）
- 段3：镜头 #88（122.7–125.7s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 粒子/点云：Three.js 粒子系统（点按目标形状采样，形状间插值变形，加辉光后期），用 @remotion/three 逐帧渲染
- 程序生成色场：GLSL 片元着色器（分形/噪声/plasma），Three.js ShaderMaterial 或 WebGL canvas，时间作 uniform 逐帧驱动
- 渐变/色块：CSS 线性/径向渐变，或几个大圆加 filter: blur() 慢速漂移；毛玻璃卡片用 backdrop-filter

粒子类镜头：每一镜粒子拼成什么形状、怎么动是复刻好坏的关键，章节牌、标注、数字等 HUD 文字用 HTML 层叠在上面，按下表逐镜做，不要所有镜头共用一个背景。

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #42 | 57.9–58.1s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 拉远 11%/s，画面向下移，旋转 | 底 #0e0c0f · #111214 #1a1b1e #262a2f #38404b · 前景 #353d49 #566377 #8393a8 #bbccdd | Q 山明治 |
| #58 | 76.5–76.9s | 程序生成色场 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #4e591d · #384a0f #3f5112 #455811 #58641d · 前景 #bebfa1 #979877 #f1f3e9 #3b4017 | Q 山明治 |
| #88 | 122.7–125.7s | 渐变/色块 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0a0f1c · #141424 #1b1d30 #303442 #4b505d · 前景 #f8f7fa #6b7b8b #4b4e5b #a4a6af | 来抖音 发现更多创作者 / 抖音号: kk7889. |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_02 | #42 | 57.9–58.1s | #111210 | #394953，中心 (0.69, 0.33)，半径 0.14 | #444d55 #748ba0 #bad0e0 | 84 | 0.00 0.01 0.99 0.74 | — |
| scene_03 | #58 | 76.5–76.9s | #4c601d | #7f8b40，中心 (0.54, 0.23)，半径 0.21 | #808c44 #2b4111 #a2a95d | 30 | 0.20 0.02 0.86 0.78 | — |
| scene_04 | #88 | 122.7–125.7s | #0d1019 | #72747a，中心 (0.35, 0.63)，半径 0.09 | #597b8c #fafbfb #a5abb0 | 13 | 0.25 0.33 0.73 0.68 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #42 57.9–58.1s · 10 个</summary>

![#42 57.9–58.1s](shots/shot_042_strip.jpg)

- 背景 #0e0c0f；其他主色 #111214 #1a1b1e #262a2f #38404b；前景（画上去的那层）#353d49 #566377 #8393a8 #bbccdd
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#42 57.9–58.1s](shots/shot_042_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 83%–91%，y 90%–94% · #979395 · 文字「抖音号： kk7889.」 · [截图](shots/shot_042_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 89%–98%，y 96%–98% · #716d6f · 文字「Q 山明治」 · [截图](shots/shot_042_st_02.jpg)
- [截图 L1](shots/shot_042_ly_01.jpg) [截图 L2](shots/shot_042_ly_02.jpg) · 持续运动层：13% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 57.96–58.02s · 中右（x 60%–96%，y 0%–100%） · 变化，瞬间 · #100d0f · 文字「抖音 / 抖音号： kk7889. / Q 山明治」 · [截图](shots/shot_042_el_01.jpg)
2. 57.96–58.02s · 中左（x 16%–49%，y 6%–64%） · 变化，瞬间 · #1e1f20 · [截图](shots/shot_042_el_02.jpg)
3. 57.96–58.02s · 上右（x 87%–100%，y 12%–30%） · 出现，瞬间 · #1d2834 · [截图](shots/shot_042_el_03.jpg)
4. 57.96–58.02s · 下左（x 16%–33%，y 48%–88%） · 消失，瞬间 · #202229 · [截图](shots/shot_042_el_04.jpg)
5. 57.96–58.02s · 中右（x 89%–98%，y 61%–73%） · 消失，瞬间 · #1f2934 · [截图](shots/shot_042_el_05.jpg)
6. 57.96–58.02s · 下右（x 93%–100%，y 76%–82%） · 出现，瞬间 · #23262f · [截图](shots/shot_042_el_06.jpg)
7. 57.96–58.02s · 下左（x 20%–33%，y 91%–100%） · 消失，瞬间 · #1f1f24 · [截图](shots/shot_042_el_07.jpg)
8. 58.02–58.09s · 中左（x 18%–20%，y 33%–42%） · 出现，瞬间 · #29344b · [截图](shots/shot_042_el_08.jpg)
9. 58.02–58.09s · 中右（x 93%–100%，y 48%–58%） · 出现，瞬间 · #1a2226 · [截图](shots/shot_042_el_09.jpg)
10. 58.02–58.09s · 下左（x 0%–4%，y 67%–85%） · 出现，瞬间 · #20212a · [截图](shots/shot_042_el_10.jpg)

</details>

<details class="ref"><summary>动效 #58 76.5–76.9s（模糊切入） · 3 个</summary>

![#58 76.5–76.9s（模糊切入）](shots/shot_058_strip.jpg)

- 背景 #4e591d；其他主色 #384a0f #3f5112 #455811 #58641d；前景（画上去的那层）#bebfa1 #979877 #f1f3e9 #3b4017
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#58 76.5–76.9s（模糊切入）](shots/shot_058_elements.jpg)

- [截图 L1](shots/shot_058_ly_01.jpg) [截图 L2](shots/shot_058_ly_02.jpg) · 持续运动层：74% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 76.61–76.88s · 中左（x 0%–58%，y 0%–73%） · 变化，向上移动，缓入缓出 · #60692c · [截图](shots/shot_058_el_01.jpg)
2. 76.61–76.88s · 下右（x 47%–96%，y 61%–79%） · 变化，向右移动，匀速 · #5b662a · [截图](shots/shot_058_el_02.jpg)
3. 76.61–76.88s · 下右（x 60%–87%，y 88%–100%） · 变化，向左移动，缓入缓出 · #74763b · [截图](shots/shot_058_el_03.jpg)

</details>

<details class="ref"><summary>动效 #88 122.7–125.7s · 0 个</summary>

![#88 122.7–125.7s](shots/shot_088_strip.jpg)

- 背景 #0a0f1c；其他主色 #141424 #1b1d30 #303442 #4b505d；前景（画上去的那层）#f8f7fa #6b7b8b #4b4e5b #a4a6af
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#88 122.7–125.7s](shots/shot_088_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 40%–60%，y 16%–48% · #242b3d · [截图](shots/shot_088_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 40%–60%，y 50%–55% · #6b6c7a · 文字「抖音号: kk7889.」 · [截图](shots/shot_088_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 24%–76%，y 57%–69% · #fcfafc · 文字「抖音搜索 / 山明治」 · [截图](shots/shot_088_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 51%–60%，y 60%–66% · #84858e · 文字「山明治」 · [截图](shots/shot_088_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 33%–67%，y 75%–81% · #72737c · 文字「来抖音 发现更多创作者」 · [截图](shots/shot_088_st_05.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 88%–97%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 本地重建

- #7 静态图 + 推拉动效 1.3s；#8 静态图 + 推拉动效 1.7s；#16 静态图 + 推拉动效 1.1s；#17 静态图 + 推拉动效 1.7s；#30 静帧停留 0.9s；#31 静帧停留 0.9s；#33 静态图 + 推拉动效 1.1s；#45 静态图 + 推拉动效 1.8s；#53 静态图 + 推拉动效 2.9s：一张图 + 测得的缩放/平移参数，ffmpeg 直接出

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：每分钟 41.5 刀，实拍镜头平均 1.39s；机位/场景 2 个；同机位跳切 1 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 44%；96% 的切点落在说话停顿处（剪气口）；转场 模糊转场×2、硬切×82、闪亮切×1、跳剪×1、划像×1

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 2.5–2.5s | #3 | 闪亮切，几帧 |
| 41.1–41.5s | #29 | 划像，向上，0.4 秒 |
| 66.5–66.5s | #50 | 模糊转场 |
| 76.5–76.7s | #58 | 模糊转场，0.2 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:02.035 · 实拍 + 代码/剪辑叠加（标题）；引入真实素材（实拍视频素材）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；固定机位（三脚架/支架/放在桌上）；逆光/背景比主体亮；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.0:1（相差 0.0 档）；柔光（几乎没有明暗分界）
- 文字轨（标题/top）：抖音 / 抖音号: kk7889.
- 文字轨（标题/top）：Q 山明治 / Q山明治
- [QwenWork(抽样看图复核10/88) 看图] 草帽姑娘倚木屋阳台栏杆远眺景迈山灰瓦村落，暖调晨光，实拍开场

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 31%，静态图 + 推拉动效 25%，AI 生成视频 14%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 96%，残差 0.10px，无局部运动）→ 静态图推拉：缩放 +9.7%/s，平移 18px/s
  - 纹理呈照片/视频特征：噪声 σ=0.54、用色 123 种、平坦块 2%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#2 00:02.035–00:02.469 · 3D 渲染 + 代码/剪辑叠加（标题）</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜推；主光画面左侧（侧光）；中等柔度；色调中性
- 文字轨（标题/top）：抖音 / 抖音号: kk7889.
- 文字轨（标题/top）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 63%，代码/模板渲染 15%，实拍 8%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 38%、95% 像素仅用 7 种颜色、横竖直边 26%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#3 00:02.469–00:03.103 · 实拍 + 代码/剪辑叠加（标题）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.7:1（相差 0.7 档）；中等柔度
- 文字轨（标题/top）：抖音 / 抖音号: kk7889.
- 文字轨（标题/top）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 35%，AI 生成视频 33%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 87 种、平坦块 14%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#4 00:03.103–00:03.570 · 3D 渲染 + 代码/剪辑叠加（标题）</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；运镜拉；主光画面左侧偏前方；硬光（明暗分界清楚）；色调偏暖
- 文字轨（标题/top）：抖音 / 抖音号: kk7889.
- 文字轨（标题/top）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 41%，实拍 28%，代码/模板渲染 14%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.94、逐像素不变比例 13%：存在传感器噪声，符合实拍

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#5 00:03.570–00:04.204 · 实拍 + 代码/剪辑叠加（标题）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；移动机位（稳定器/手持平移）；夜景/弱光环境光，没有专门补光；主光画面左侧偏前方；光比约 2.0:1（相差 1.0 档）；中等柔度
- 文字轨（标题/top）：抖音 / 抖音号: kk7889.
- 文字轨（标题/top）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 45%，AI 生成视频 41%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.41、用色 140 种、平坦块 7%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#6 00:04.204–00:07.841 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、标题、花字）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光画面左侧（侧光）；中等柔度；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / 云南·景邁山
- 文字轨（文字/middle）：山中
- 文字轨（文字/middle）：All that un

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 68%，3D 渲染 19%，代码/模板渲染 5%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.58、用色 83 种、平坦块 14%
  - 重复帧呈 24→30 规律（12%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#7 00:07.841–00:09.142 · 静态图 + 推拉动效 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 79%，AI 生成视频 13%，屏幕录制/截图 2%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 92%，残差 0.07px，无局部运动）→ 静态图推拉：缩放 +0.0%/s，平移 5px/s
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 109 种、平坦块 5%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#8 00:09.142–00:10.844 · 静态图 + 推拉动效 + 代码/剪辑叠加（字幕、图形贴片）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 82%，AI 生成视频 11%，屏幕录制/截图 2%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 97%，残差 0.07px，无局部运动）→ 静态图推拉：缩放 +0.1%/s，平移 3px/s
  - 纹理呈照片/视频特征：噪声 σ=0.40、用色 115 种、平坦块 8%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#9 00:10.844–00:12.012 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：特写；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.5:1（相差 0.6 档）；中等柔度
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q山明治 / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 41%，AI 生成视频 38%，3D 渲染 8%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 96 种、平坦块 4%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#10 00:12.012–00:12.646 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；固定机位（三脚架/支架/放在桌上）；夜景/弱光环境光，没有专门补光；主光画面右侧偏前方；光比约 2.4:1（相差 1.3 档）；中等柔度
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治
- [QwenWork(抽样看图复核10/88) 看图] 暗调特写细草茎风中摇曳+牛仔布边缘，极简空镜，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 30%，静态图 + 推拉动效 21%，AI 生成视频 14%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 92%，残差 0.14px，无局部运动）→ 静态图推拉：缩放 +5.3%/s，平移 36px/s
  - 暗底上的亮部几乎全是细碎亮点/细线（亮部平滑过渡只占 8%，每百个亮像素 13 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 69%、95% 像素仅用 7 种颜色、横竖直边 12%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#11 00:12.646–00:13.180 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧（侧光）；中等柔度；色调偏暖
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 34%，实拍 26%，AI 生成视频 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#12 00:13.180–00:16.116 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 60%，静态图 + 推拉动效 34%，屏幕录制/截图 1%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 98%，残差 0.10px，无局部运动）→ 静态图推拉：缩放 +3.2%/s，平移 12px/s
  - 纹理呈照片/视频特征：噪声 σ=1.11、用色 90 种、平坦块 0%
  - 重复帧呈 24→30 规律（13%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 但运动带有 24fps 源的帧率转换痕迹：更像生成视频里的缓慢推镜，而不是剪辑软件对静图做推拉

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#13 00:16.116–00:18.552 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q山明治 / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 54%，AI 生成视频 22%，3D 渲染 13%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.98、用色 80 种、平坦块 0%
  - 时域噪声 2.03、逐像素不变比例 13%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#14 00:18.552–00:20.954 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.3 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q山明治 / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 80%，AI 生成视频 9%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.58、用色 123 种、平坦块 1%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.78、逐像素不变比例 15%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#15 00:20.954–00:22.055 · 实拍 + 代码/剪辑叠加（文字标注、字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.4:1（相差 0.5 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: kk7889. / Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 45%，AI 生成视频 42%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.42、用色 122 种、平坦块 2%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#16 00:22.055–00:23.190 · 静态图 + 推拉动效 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 83%，AI 生成视频 11%，屏幕录制/截图 1%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 98%，残差 0.06px，无局部运动）→ 静态图推拉：缩放 +0.5%/s，平移 13px/s
  - 纹理呈照片/视频特征：噪声 σ=1.98、用色 79 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.67、逐像素不变比例 20%：存在传感器噪声，符合实拍

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#17 00:23.190–00:24.892 · 静态图 + 推拉动效 + 代码/剪辑叠加（字幕、文字标注、动态贴纸/GIF）</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治
- 文字轨（文字/middle）：树红茶

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 83%，AI 生成视频 11%，屏幕录制/截图 1%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 98%，残差 0.06px，无局部运动）→ 静态图推拉：缩放 +0.3%/s，平移 4px/s
  - 纹理呈照片/视频特征：噪声 σ=1.15、用色 135 种、平坦块 1%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 0.88、逐像素不变比例 46%：存在传感器噪声，符合实拍

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#18 00:24.892–00:26.727 · 实拍 + 代码/剪辑叠加（字幕、文字标注、动态贴纸/GIF）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.4 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治
- 文字轨（文字/middle）：依永茶坊
- 文字轨（文字/middle）：依永茶坊欢

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 78%，AI 生成视频 9%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.51、用色 116 种、平坦块 1%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.97、逐像素不变比例 11%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#19 00:26.727–00:29.796 · 3D 渲染 + 代码/剪辑叠加（字幕）</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜摇/移；主光画面左侧偏前方；中等柔度；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q山明治 / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 34%，实拍 26%，AI 生成视频 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#20 00:29.796–00:31.398 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：特写；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q山明治 / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 34%，AI 生成视频 32%，3D 渲染 19%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.24、用色 69 种、平坦块 5%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#21 00:31.398–00:34.835 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.3 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 5
- 文字轨（字幕/bottom）：抖音号: kk7889. / Q山明治 / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 49%，AI 生成视频 40%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.46、用色 148 种、平坦块 1%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#22 00:34.835–00:35.369 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.6:1（相差 0.6 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 54%，AI 生成视频 35%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.66、用色 270 种、平坦块 1%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 2.13、逐像素不变比例 8%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#23 00:35.369–00:35.736 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 49%，AI 生成视频 39%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.46、用色 264 种、平坦块 3%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#24 00:35.736–00:36.203 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.9:1（相差 0.9 档）；硬光（明暗分界清楚）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 46%，AI 生成视频 42%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.39、用色 138 种、平坦块 2%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#25 00:36.203–00:37.171 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材）</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治
- [QwenWork(抽样看图复核10/88) 看图] 傣族/布朗族妇女传统木织机手工织布，彩色线团虚化前景，非遗场景，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 79%，影视片段 5%，AI 生成视频 4%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.69、用色 189 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.57、逐像素不变比例 21%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#26 00:37.171–00:39.106 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889. / 抖音号:kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 52%，AI 生成视频 37%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.58、用色 159 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#27 00:39.106–00:40.207 · 3D 渲染 + 代码/剪辑叠加（字幕）</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 31%，实拍 29%，AI 生成视频 26%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 37 种、平坦块 5%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#28 00:40.207–00:41.341 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 38%，AI 生成视频 35%，3D 渲染 12%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：27% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 12%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.20、用色 57 种、平坦块 20%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#29 00:41.341–00:42.576 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜摇/移；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 30%，实拍 27%，AI 生成视频 25%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.20、用色 66 种、平坦块 16%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#30 00:42.576–00:43.477 · 静帧停留 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：抖音 / HUAWEI Mate90 Pro  XMAGE / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治
- 文字轨（文字/middle）：4

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静帧停留 56%，代码/模板渲染 36%，屏幕录制/截图 4%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面几乎完全静止：100% 的相邻帧逐像素重复，首尾帧差 0.05
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：静帧：一张图定格即可

</details>

<details class="ref"><summary>#31 00:43.477–00:44.344 · 静帧停留 + 代码/剪辑叠加（字幕）</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：抖音 / HUAWEI Mate90 Pro  XMAGE / 抖音号: kk7889.
- 文字轨（字幕/bottom）：抖音号: kk7889. / Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静帧停留 93%，代码/模板渲染 2%，屏幕录制/截图 1%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面几乎完全静止：95% 的相邻帧逐像素重复，首尾帧差 0.14
  - 纹理呈照片/视频特征：噪声 σ=0.83、用色 162 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：静帧：一张图定格即可

</details>

<details class="ref"><summary>#32 00:44.344–00:49.082 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；夜景/弱光环境光，没有专门补光；主光画面左侧（侧光）；光比约 2.6:1（相差 1.4 档）；中等柔度
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 38%，AI 生成视频 35%，3D 渲染 16%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.37、用色 84 种、平坦块 9%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#33 00:49.082–00:50.217 · 静态图 + 推拉动效 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_033](shots/shot_033.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 84%，AI 生成视频 10%，屏幕录制/截图 2%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 96%，残差 0.05px，无局部运动）→ 静态图推拉：缩放 +0.3%/s，平移 5px/s
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#34 00:50.217–00:51.051 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_034](shots/shot_034.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜拉；主光画面右侧（侧光）；中等柔度；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 35%，实拍 26%，AI 生成视频 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#35 00:51.051–00:51.952 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_035](shots/shot_035.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 2.2:1（相差 1.1 档）；中等柔度
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 34%，AI 生成视频 32%，3D 渲染 21%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.33、用色 65 种、平坦块 3%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#36 00:51.952–00:52.519 · 实拍 + 代码/剪辑叠加（文字标注、字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_036](shots/shot_036.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；手持；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.6:1（相差 0.7 档）；硬光（明暗分界清楚）
- 文字轨（文字/bottom）：小抖音
- 文字轨（字幕/bottom）：抖音号: kk7889. / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 61%，AI 生成视频 22%，3D 渲染 7%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.28、用色 101 种、平坦块 6%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.85、逐像素不变比例 17%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#37 00:52.519–00:52.786 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_037](shots/shot_037.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）
- 文字轨（字幕/bottom）：抖音 / 抖音号： kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 43%，AI 生成视频 39%，3D 渲染 8%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.38、用色 96 种、平坦块 4%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#38 00:52.786–00:55.289 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_038](shots/shot_038.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面左侧偏前方；硬光（明暗分界清楚）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 31%，实拍 27%，AI 生成视频 25%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#39 00:55.289–00:57.291 · 实拍 + 代码/剪辑叠加（文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_039](shots/shot_039.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 画面里物体上的字（不是后期字幕）：小抖音、抖音号: kk7889.、抖音
- 文字轨（字幕/bottom）：小抖音 / 抖音号: kk7889. / 抖音
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 45%，AI 生成视频 42%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 143 种、平坦块 5%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#40 00:57.291–00:57.758 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材）</summary>

![shot_040](shots/shot_040.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；固定机位（三脚架/支架/放在桌上）；夜景/弱光环境光，没有专门补光；主光画面右侧（侧光）；光比约 5.8:1（相差 2.5 档）；中等柔度
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治
- [QwenWork(抽样看图复核10/88) 看图] 夜间树影灯光光斑横掠强动态模糊穿梭镜，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 69%，代码/模板渲染 9%，3D 渲染 7%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 9%，每百个亮像素 6 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 58%、95% 像素仅用 15 种颜色、横竖直边 14%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#41 00:57.758–00:57.891 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_041](shots/shot_041.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜拉；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 51%，实拍 15%，代码/模板渲染 15%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 41%、95% 像素仅用 66 种颜色、横竖直边 10%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#42 00:57.891–00:58.058 · 代码/模板渲染</summary>

![shot_042](shots/shot_042.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音 / 抖音号： kk7889.
- 文字轨（画面内容文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 48%，3D 渲染 29%，实拍 11%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 8%，每百个亮像素 5 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 58%、95% 像素仅用 22 种颜色、横竖直边 12%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.16、逐像素不变比例 34%：存在传感器噪声，符合实拍

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#43 00:58.058–00:58.692 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_043](shots/shot_043.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；手持；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 2.2:1（相差 1.2 档）；硬光（明暗分界清楚）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 64%，AI 生成视频 24%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 122 种、平坦块 3%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.40、逐像素不变比例 23%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#44 00:58.692–00:59.993 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_044](shots/shot_044.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 2.5:1（相差 1.3 档）；中等柔度
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 81%，AI 生成视频 8%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=3.08、用色 140 种、平坦块 1%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.85、逐像素不变比例 18%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#45 00:59.993–01:01.762 · 静态图 + 推拉动效 + 代码/剪辑叠加（字幕、文字标注、动态贴纸/GIF）</summary>

![shot_045](shots/shot_045.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 81%，AI 生成视频 12%，屏幕录制/截图 1%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 99%，残差 0.05px，无局部运动）→ 静态图推拉：缩放 +0.1%/s，平移 6px/s
  - 纹理呈照片/视频特征：噪声 σ=6.36、用色 109 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.95、逐像素不变比例 15%：存在传感器噪声，符合实拍

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#46 01:01.762–01:03.130 · 实拍 + 代码/剪辑叠加（字幕、文字标注、动态贴纸/GIF）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_046](shots/shot_046.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：特写；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.8:1（相差 0.8 档）；硬光（明暗分界清楚）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 53%，AI 生成视频 36%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.63、用色 159 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 2.09、逐像素不变比例 10%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#47 01:03.130–01:04.965 · 实拍 + 代码/剪辑叠加（字幕、文字标注、动态贴纸/GIF）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_047](shots/shot_047.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：特写；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.4 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 64%，AI 生成视频 23%，数字人口播 4%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.95、用色 276 种、平坦块 1%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.59、逐像素不变比例 22%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#48 01:04.965–01:05.732 · 实拍 + 代码/剪辑叠加（文字标注、字幕、动态贴纸/GIF）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_048](shots/shot_048.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 2.0:1（相差 1.0 档）；中等柔度
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: kk7889. / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 46%，AI 生成视频 43%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.41、用色 144 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#49 01:05.732–01:06.533 · 3D 渲染 + 代码/剪辑叠加（字幕）</summary>

![shot_049](shots/shot_049.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调偏暖
- 文字轨（字幕/bottom）：小抖音 / 抖音号: kk7889. / 抖音
- 文字轨（字幕/bottom）：Q山明治 / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 33%，实拍 27%，AI 生成视频 25%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#50 01:06.533–01:07.968 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_050](shots/shot_050.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.3 档）；硬光（明暗分界清楚）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 45%，AI 生成视频 42%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.41、用色 139 种、平坦块 5%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#51 01:07.968–01:08.902 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_051](shots/shot_051.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏暖
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 44%，实拍 43%，数字人口播 3%（deterministic）
- ⚠️ 待确认：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.04、用色 139 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#52 01:08.902–01:09.937 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_052](shots/shot_052.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.3 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 79%，AI 生成视频 11%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.36、用色 144 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 2.32、逐像素不变比例 6%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#53 01:09.937–01:12.840 · 静态图 + 推拉动效 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_053](shots/shot_053.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 75%，AI 生成视频 16%，屏幕录制/截图 2%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 95%，残差 0.08px，无局部运动）→ 静态图推拉：缩放 +0.1%/s，平移 21px/s
  - 纹理呈照片/视频特征：噪声 σ=0.46、用色 121 种、平坦块 3%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#54 01:12.840–01:15.008 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_054](shots/shot_054.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.4 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 33%，AI 生成视频 30%，3D 渲染 21%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：16% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 16%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 76 种、平坦块 19%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#55 01:15.008–01:15.509 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材）</summary>

![shot_055](shots/shot_055.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.3 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治
- [QwenWork(抽样看图复核10/88) 看图] 手指捻绕棉纱线特写+糖果色织物散景背景，非遗叙事，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 78%，影视片段 5%，AI 生成视频 5%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 152 种、平坦块 2%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#56 01:15.509–01:15.909 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_056](shots/shot_056.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；手持；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.6:1（相差 0.7 档）；硬光（明暗分界清楚）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：kk7889. / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 57%，AI 生成视频 28%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 167 种、平坦块 3%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 0.97、逐像素不变比例 34%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#57 01:15.909–01:16.543 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_057](shots/shot_057.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；夜景/弱光环境光，没有专门补光；主光画面右侧偏前方；光比约 2.0:1（相差 1.0 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q山明治 / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 59%，3D 渲染 15%，AI 生成视频 14%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.09、用色 76 种、平坦块 3%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 2.29、逐像素不变比例 3%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#58 01:16.543–01:16.910 · 代码/模板渲染</summary>

![shot_058](shots/shot_058.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音 / 抖音号： kk7889.
- 文字轨（画面内容文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 73%，3D 渲染 17%，AI 生成视频 2%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由程序生成的彩虹色场（分形/着色器）构成、几乎没有材质纹理（细纹理像素 21%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 19%、95% 像素仅用 23 种颜色、横竖直边 19%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#59 01:16.910–01:17.344 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_059](shots/shot_059.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 52%，实拍 15%，AI 生成视频 14%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 27%、95% 像素仅用 52 种颜色、横竖直边 15%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#60 01:17.344–01:17.978 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_060](shots/shot_060.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 49%，AI 生成视频 40%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.43、用色 193 种、平坦块 1%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#61 01:17.978–01:22.115 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_061](shots/shot_061.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；硬光（明暗分界清楚）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 75%，代码/模板渲染 11%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.46、用色 76 种、平坦块 7%
  - 背景 96% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（25%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#62 01:22.115–01:23.517 · 实拍 + 代码/剪辑叠加（文字标注、字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_062](shots/shot_062.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：大特写；移动机位（稳定器/手持平移）；单侧主光，补光很弱（明暗对比强）；主光画面左侧（侧光）；光比约 2.8:1（相差 1.5 档）；中等柔度
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: kk7889. / Q山明治 / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 32%，AI 生成视频 30%，3D 渲染 22%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.20、用色 64 种、平坦块 8%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#63 01:23.517–01:24.284 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_063](shots/shot_063.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光画面右侧偏前方；硬光（明暗分界清楚）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 35%，实拍 26%，AI 生成视频 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#64 01:24.284–01:25.352 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_064](shots/shot_064.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜推；主光画面左侧偏前方；硬光（明暗分界清楚）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 51%，代码/模板渲染 17%，实拍 13%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 28%、95% 像素仅用 56 种颜色、横竖直边 30%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#65 01:25.352–01:25.819 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_065](shots/shot_065.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面左侧偏前方；硬光（明暗分界清楚）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 48%，实拍 18%，AI 生成视频 16%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#66 01:25.819–01:26.286 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_066](shots/shot_066.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光画面右侧偏前方；光比约 2.4:1（相差 1.2 档）；中等柔度
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 37%，AI 生成视频 34%，3D 渲染 17%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 83 种、平坦块 10%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#67 01:26.286–01:28.055 · 3D 渲染 + 代码/剪辑叠加（字幕、动态贴纸/GIF）</summary>

![shot_067](shots/shot_067.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 30%，实拍 29%，AI 生成视频 27%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.17、用色 77 种、平坦块 19%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#68 01:28.055–01:28.956 · 实拍 + 代码/剪辑叠加（字幕、文字标注、动态贴纸/GIF）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_068](shots/shot_068.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 37%，AI 生成视频 35%，3D 渲染 17%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.45、用色 73 种、平坦块 1%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#69 01:28.956–01:29.990 · 3D 渲染 + 代码/剪辑叠加（字幕）</summary>

![shot_069](shots/shot_069.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜拉；主光画面右侧（侧光）；中等柔度；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 抖音号： kk7889. / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 69%，代码/模板渲染 19%，实拍 3%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 65%、95% 像素仅用 14 种颜色、横竖直边 36%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#70 01:29.990–01:30.791 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材）</summary>

![shot_070](shots/shot_070.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；移动机位（稳定器/手持平移）；夜景/弱光环境光，没有专门补光；主光画面右侧偏前方；光比约 2.1:1（相差 1.1 档）；中等柔度
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治
- [QwenWork(抽样看图复核10/88) 看图] 女主仰头侧脸逆光金色发丝光晕，情绪松弛，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 78%，影视片段 5%，AI 生成视频 5%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：42% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 1%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.19、用色 44 种、平坦块 22%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#71 01:30.791–01:31.825 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_071](shots/shot_071.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；夜景/弱光环境光，没有专门补光；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.4 档）；硬光（明暗分界清楚）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 31%，AI 生成视频 29%，3D 渲染 27%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 81 种、平坦块 16%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#72 01:31.825–01:34.027 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_072](shots/shot_072.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜摇/移；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 32%，实拍 28%，AI 生成视频 26%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#73 01:34.027–01:34.728 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_073](shots/shot_073.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.4:1（相差 0.5 档）；硬光（明暗分界清楚）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 50%，AI 生成视频 34%，3D 渲染 7%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.61、用色 99 种、平坦块 3%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#74 01:34.728–01:35.762 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_074](shots/shot_074.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 81%，AI 生成视频 7%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=3.98、用色 134 种、平坦块 1%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.95、逐像素不变比例 11%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#75 01:35.762–01:36.496 · 实拍 + 代码/剪辑叠加（文字标注、字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_075](shots/shot_075.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 2.4:1（相差 1.2 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: kk7889. / Q山明治 / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 79%，AI 生成视频 9%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.45、用色 133 种、平坦块 1%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 2.41、逐像素不变比例 4%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#76 01:36.496–01:37.130 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_076](shots/shot_076.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：全景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.6:1（相差 0.7 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 42%，AI 生成视频 39%，3D 渲染 9%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.33、用色 90 种、平坦块 2%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#77 01:37.130–01:39.166 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_077](shots/shot_077.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；夜景/弱光环境光，没有专门补光；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.0:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q山明治 / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 81%，AI 生成视频 8%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.86、用色 130 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 2.11、逐像素不变比例 8%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#78 01:39.166–01:40.400 · 实拍 + 代码/剪辑叠加（字幕、图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_078](shots/shot_078.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：抖音号: kk7889. / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 57%，AI 生成视频 19%，3D 渲染 13%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.37、用色 80 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 0.82、逐像素不变比例 46%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#79 01:40.400–01:40.968 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_079](shots/shot_079.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.4:1（相差 0.5 档）；无法判断
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 77%，AI 生成视频 7%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.78、用色 99 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 2.49、逐像素不变比例 4%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#80 01:40.968–01:42.269 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_080](shots/shot_080.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q山明治 / 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 82%，AI 生成视频 7%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=2.59、用色 153 种、平坦块 0%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 时域噪声 1.87、逐像素不变比例 16%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#81 01:42.269–01:42.936 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_081](shots/shot_081.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: kk7889. / Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 44%，实拍 20%，AI 生成视频 19%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#82 01:42.936–01:43.971 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_082](shots/shot_082.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜拉；主光画面右侧偏前方；硬光（明暗分界清楚）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 36%，实拍 25%，AI 生成视频 23%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#83 01:43.971–01:47.274 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_083](shots/shot_083.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 49%，代码/模板渲染 18%，AI 生成视频 15%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 25%、95% 像素仅用 24 种颜色、横竖直边 16%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#84 01:47.274–01:49.510 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_084](shots/shot_084.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 55%，静态图 + 推拉动效 27%，屏幕录制/截图 12%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 95%，残差 0.10px，无局部运动）→ 静态图推拉：缩放 +0.1%/s，平移 4px/s
  - 纹理呈渲染特征：平坦色块 25%、95% 像素仅用 38 种颜色、横竖直边 15%
  - 重复帧呈 25→30? 规律（10%，周期 5）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 但运动带有 24fps 源的帧率转换痕迹：更像生成视频里的缓慢推镜，而不是剪辑软件对静图做推拉

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#85 01:49.510–01:55.549 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材）</summary>

![shot_085](shots/shot_085.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；固定机位（三脚架/支架/放在桌上）；夜景/弱光环境光，没有专门补光；主光画面右侧（侧光）；光比约 7.5:1（相差 2.9 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治
- [QwenWork(抽样看图复核10/88) 看图] 仰拍木屋三角坡顶黄灯笼+男生单膝跪地求婚动作，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 29%，静态图 + 推拉动效 27%，AI 生成视频 13%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 98%，残差 0.06px，无局部运动）→ 静态图推拉：缩放 +3.3%/s，平移 11px/s
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#86 01:55.549–01:57.985 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材）</summary>

![shot_086](shots/shot_086.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；固定机位（三脚架/支架/放在桌上）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 2.0:1（相差 1.0 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（字幕/bottom）：Q 山明治 / Q山明治
- 镜头内动效节拍：116.95s
- [QwenWork(抽样看图复核10/88) 看图] 女主双手掩面惊喜动容+男生背影递戒指，求婚情绪反应，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 30%，静态图 + 推拉动效 28%，AI 生成视频 13%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 96%，残差 0.07px，无局部运动）→ 静态图推拉：缩放 +5.7%/s，平移 18px/s
  - 纹理呈照片/视频特征：噪声 σ=0.40、用色 175 种、平坦块 6%
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#87 01:57.985–02:02.723 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材）</summary>

![shot_087](shots/shot_087.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；夜景/弱光环境光，没有专门补光；主光画面右侧（侧光）；光比约 7.0:1（相差 2.8 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 抖音号: kk7889.
- 文字轨（文字/bottom）：Q 山明治
- [QwenWork(抽样看图复核10/88) 看图] 固定全景两人相拥背影面向景迈山暮色山峦，电影感落幅收尾，实拍（4.74s）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 76%，3D 渲染 7%，AI 生成视频 4%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整片是原生 30fps、实拍类镜头没有 24fps 源的重复帧（84% 时长）：手机直出常见，但生成模型也能出 30fps、插帧也不留重复帧，只算弱证据
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了；但整片和这一镜都是原生 30fps、没有 24fps 源的重复帧，略偏手机实拍（生成模型也能出 30fps，插帧也不留重复帧）

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#88 02:02.723–02:05.726 · 代码/模板渲染</summary>

![shot_088](shots/shot_088.jpg)

**画面里看得到的**（可以对照截图核实）
- 画面里物体上的字（不是后期字幕）：山明治
- 文字轨（画面内容文字/bottom）：来抖音 发现更多创作者
- 文字轨（画面内容文字/bottom）：抖音 / 卜抖音
- 文字轨（画面内容文字/middle）：抖音号: kk7889.
- 文字轨（画面内容文字/middle）：抖音搜索 / 山明治 / Q
- [QwenWork(抽样看图复核10/88) 看图] 抖音平台片尾卡：深蓝紫渐变底+圆形头像+抖音号hl475803+搜索框「抖音搜索 山明治」+来抖音发现更多创作者，静态3.00s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 82%，AI 生成视频 8%，屏幕录制/截图 5%（fused_agent）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 3%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 81%、95% 像素仅用 7 种颜色、横竖直边 32%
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
