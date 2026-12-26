# 这条视频是怎么做的：douyin_7644556433376042170.mp4

**怎么做的**：混合制作：实拍还是 AI 待确认 56% + 实拍 13% + 3D 渲染 12% + 代码/模板渲染 12% + 静态图 + 推拉动效 7%

- 0:59 · 横屏 16:9 · 52 个镜头，平均 1.1 秒一个
- 判断可靠度 54%，依据：工具测量 + AI 助手看图复核 9 镜
- ⚠️ 有 40 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | AI 生成视频 32 镜（56%），待确认、实拍 7 镜（13%）、3D 渲染 4 镜（12%）、代码/模板渲染 5 镜（12%）、静态图 + 推拉动效 4 镜（7%）；含真实素材 7 镜（13%） | 分 4 个场景拍；AI 分 13 次生成；录屏 / 代码做动效；一张图做静帧或推拉 |
| **后期包装** | 花字 2 处（字号大、多色/渐变、青色字、粗描边）：「平饭店」、「安贵产」；文字标注 22 处（其中 2 个跟着物体移动）：「抖音」、「抖音号: DirectorD」、「Q 杜导来啦」、「Q杜导来啦」、「TORDU」、「BY」等；贴纸/动图 静态贴纸/图片 1 处；音效卡点：切镜 4 处、文字标注出现 2 处；常驻图层 3 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–56.3s（2 段）、文字标注「抖音号: DirectorD」 0.0–56.1s（2 段）、文字标注「Q杜导来啦」 42.0–45.1s | 导出 `packaging/overlays.ass` 对齐时间轴 |
| **声音配置** | 背景音乐（152 BPM、待确认）、音效 5 种（共 9 处） | 配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.8s | — | 固定 | 实拍 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.8 · 0.4s | — | 固定 | AI 生成视频 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:01.2 · 0.6s | — | 手持晃动 | AI 生成视频 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:01.8 · 1.8s | — | 平滑运镜 | 实拍 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:03.5 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:04.2 · 1.4s | — | 平滑运镜 | AI 生成视频 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:05.6 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:06.3 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:07.0 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:07.7 · 0.8s | — | 平滑运镜 | 实拍 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:08.5 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:09.6 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:10.4 · 1.7s | — | 平滑运镜 | AI 生成视频 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:12.1 · 0.7s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:12.8 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:13.6 · 1.0s | — | 平滑运镜 | 3D 渲染 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:14.6 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:15.7 · 1.6s | — | 固定 | AI 生成视频 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:17.3 · 0.6s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:17.9 · 0.5s | — | 固定 | 实拍 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:18.4 · 2.3s | — | 平滑运镜 | 3D 渲染 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:20.7 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:21.7 · 1.7s | — | 平滑运镜 | 3D 渲染 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:23.4 · 1.8s | — | 平滑运镜 | AI 生成视频 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:25.2 · 0.6s | — | 平滑运镜 | AI 生成视频 |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:25.8 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:26.2 · 0.8s | — | 平滑运镜 | 实拍 |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:27.0 · 0.1s | — | 固定 | 代码/模板渲染 |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:27.1 · 1.6s | — | 固定 | AI 生成视频 |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:28.7 · 1.2s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:29.9 · 0.9s | — | 平滑运镜 | AI 生成视频 |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:30.8 · 0.5s | — | 固定 | 代码/模板渲染 |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:31.3 · 3.1s | — | 平滑运镜 | 实拍 |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:34.4 · 2.2s | — | 平滑运镜 | AI 生成视频 |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:36.6 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:37.3 · 0.6s | — | 平滑运镜 | AI 生成视频 |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:37.9 · 0.4s | — | 固定 | 代码/模板渲染 |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:38.3 · 1.8s | — | 平滑运镜 | AI 生成视频 |
| 39 | ![#39](shots/shot_039_first.jpg) | 0:40.1 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 40 | ![#40](shots/shot_040_first.jpg) | 0:41.2 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 41 | ![#41](shots/shot_041_first.jpg) | 0:41.9 · 2.0s | — | 平滑运镜 | 3D 渲染 |
| 42 | ![#42](shots/shot_042_first.jpg) | 0:43.9 · 1.9s | — | 平滑运镜 | AI 生成视频 |
| 43 | ![#43](shots/shot_043_first.jpg) | 0:45.8 · 0.6s | — | 平滑运镜 | AI 生成视频 |
| 44 | ![#44](shots/shot_044_first.jpg) | 0:46.4 · 0.2s | — | 平滑运镜 | 实拍 |
| 45 | ![#45](shots/shot_045_first.jpg) | 0:46.6 · 0.1s | — | 平滑运镜 | AI 生成视频 |
| 46 | ![#46](shots/shot_046_first.jpg) | 0:46.7 · 0.2s | — | 平滑运镜 | AI 生成视频 |
| 47 | ![#47](shots/shot_047_first.jpg) | 0:46.8 · 2.0s | — | 平滑运镜 | AI 生成视频 |
| 48 | ![#48](shots/shot_048_first.jpg) | 0:48.8 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 49 | ![#49](shots/shot_049_first.jpg) | 0:49.8 · 1.6s | — | 平滑运镜 | AI 生成视频 |
| 50 | ![#50](shots/shot_050_first.jpg) | 0:51.4 · 1.8s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 51 | ![#51](shots/shot_051_first.jpg) | 0:53.2 · 3.0s | — | 固定 | 代码/模板渲染 |
| 52 | ![#52](shots/shot_052_first.jpg) | 0:56.2 · 3.0s | — | 固定（主体在动） | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）；人脸检测器在这些镜头看到脸（真人或角色）：#4、#33、#42、#43

## 拍法与打光

- 取景：景别 特写 39%、中景 36%、大特写 22%；主体是人脸（按脸高算景别）
- 机位：移动机位（稳定器/手持平移） 84%、固定机位（三脚架/支架/放在桌上） 16%；常见运镜 拉
- 打光：侧前方主光 + 补光（标准布光）。主光 画面左侧偏前方，从下往上（屏幕/桌面反光/低位光源）；光比 约 1.7:1（相差 0.8 档）；中等柔度；色温中性（约 5000K）；主体下半部偏亮：可能有来自下方的光（屏幕、桌面反光）；主体和背景色温不一致：混合光源（例如暖色灯 + 冷色窗光/屏幕）；背景明显虚化（浅景深/人像模式）
- 调色：自然（接近原色）；饱和度正常、对比正常、黑位正常、整体中性

<details class="ref"><summary>逐项测量与看图结果（5 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 特写 | 测量 |
| 机位 | 拍摄方式 | 移动机位（稳定器/手持平移） | 测量 |
| 打光 | 软硬 | 中等柔度 | 测量 |
| 打光 | 色温 | 中性（约 5000K） | 测量 |
| 调色 | 调色风格 | 自然（接近原色） | 测量 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 花字 2 处（字号大、多色/渐变、青色字、粗描边）：「平饭店」、「安贵产」
- 文字标注 22 处（其中 2 个跟着物体移动）：「抖音」、「抖音号: DirectorD」、「Q 杜导来啦」、「Q杜导来啦」、「TORDU」、「BY」等
- 贴纸/动图 静态贴纸/图片 1 处
- 音效卡点：切镜 4 处、文字标注出现 2 处
- 常驻图层 3 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–56.3s（2 段）、文字标注「抖音号: DirectorD」 0.0–56.1s（2 段）、文字标注「Q杜导来啦」 42.0–45.1s

<details class="ref"><summary>文字时间轴（24 条）</summary>

| 时间 | 类型 | 文字 | 样式 | 入场 / 出场 | 音效 |
|---|---|---|---|---|---|
| 0.00–5.00s | 文字标注 | 抖音 | 白字、字高 8.1%（约 58px） | 直接消失 | ding |
| 0.00–4.60s | 文字标注 | 抖音号: DirectorDu ⏎ Q 杜导来啦 | 黑字、白描边、字高 4.9%（约 35px） | 滑出 | — |
| 0.00–1.60s | 文字标注 | Q 杜导来啦 | 黑字、白描边、粗体、字高 4.6%（约 33px） | — | — |
| 2.50–4.10s | 文字标注 | Q杜导来啦 | 灰字、粗体、字高 4.6%（约 33px） | 直接出现 / 直接消失 | — |
| 5.00–5.10s | 文字标注 | TORDU | 灰字、灰描边、字高 4.6%（约 33px） | 直接出现 / 直接消失 | ding |
| 5.00–5.10s | 文字标注 | BY | 灰字、字高 3.9%（约 28px） | 直接出现 / 直接消失 | — |
| 5.00–56.30s | 文字标注 | 抖音 | 白字、字高 8.1%（约 58px） | 直接出现 / 直接消失 | — |
| 5.00–56.10s | 文字标注 | 抖音号: DirectorDu ⏎ Q杜导来啦 | 黑字、白描边、字高 4.9%（约 35px） | 直接出现 / 滑出 | — |
| 13.00–14.60s | 文字标注 | Q 杜导来啦 | 黑字、白描边、粗体、字高 5.0%（约 36px） | — | — |
| 16.00–17.60s | 文字标注 | Q杜导来啦 | 黑字、白描边、粗体、字高 5.0%（约 36px） | — | — |
| 26.00–26.10s | 文字标注 | Q杜导来啦 | 灰字、白描边、字高 5.6%（约 40px） | 直接出现 / 直接消失 | — |
| 29.00–29.60s | 文字标注 | OMEGA | 黄字、字高 3.6%（约 26px） | 淡入 / 直接消失 | — |
| 29.00–29.60s | 文字标注 | Bund 19 | 黄字、字高 2.7%（约 20px） | 淡入 / 淡出 | — |
| 30.00–30.90s | 花字 | 平饭店 | 灰字、灰描边、关键词灰色高亮、字高 14.1%（约 102px） | 直接出现 / 直接消失 | — |
| 30.00–30.60s | 文字标注·跟随物体 | PEACE HOTEL | 棕字、灰描边、字高 5.1%（约 37px） | 逐字 / 淡出 | — |
| 36.50–38.10s | 文字标注 | Q杜导来啦 | 灰字、白描边、粗体、字高 5.0%（约 36px） | — | — |
| 37.00–37.10s | 文字标注 | swatcbu | 灰字、字高 8.6%（约 62px） | 直接出现 / 直接消失 | — |
| 39.50–41.10s | 文字标注 | Q杜导来啦 | 黑字、白描边、字高 4.6%（约 33px） | 直接出现 | — |
| 42.00–45.10s | 文字标注 | Q杜导来啦 | 黑字、白描边、粗体、字高 5.0%（约 36px） | 直接出现 | — |
| 51.40–51.60s | 文字标注 | 亞银行 | 橙字、棕描边、粗体、字高 2.2%（约 16px） | 直接出现 | — |
| 51.50–53.10s | 文字标注·跟随物体 | 震旦 | 橙字、棕描边、关键词绿色高亮、字高 6.0%（约 43px） | 缩小消失 | — |
| 51.80–53.30s | 文字标注 | A東亞銀行 | 橙字、黑描边、粗体、字高 3.5%（约 25px） | 直接出现 / 直接消失 | — |
| 52.00–53.10s | 文字标注 | AURORA贵产 | 橙字、红描边、关键词青色高亮、字高 4.9%（约 35px） | 逐字 / 直接消失 | — |
| 53.00–53.10s | 花字 | 安贵产 | 青字、青描边、粗体、字高 2.9%（约 21px） | 直接出现 | — |

</details>

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 12.90–14.50s | 静态贴纸/图片 | x75% y55% 宽10% 高18% | 静止 | 中（跨切镜不变） | ![sticker_01](packaging/sticker_01.jpg) |

- 复刻：带样式的字幕/花字版本在 `packaging/overlays.ass`；贴纸和动图去素材库找同款

## 声音

**配乐**

- 节奏：152 BPM；A minor；片尾提前结束
- 来源：待确认
- 复刻：原曲倾向现成曲库配乐：按 BPM/情绪/调性在曲库检索同类曲，或用 AI 生成相近风格的免版权曲

**音效**（9 处，5 种声音）

| 声音 | 试听 | 类型 | 次数 | 出现在 | 对应画面 |
|---|---|---|---|---|---|
| F1 | [试听](sfx/sfx_01.wav) | ding | 1 | 0.1s | 文字标注「抖音」出现 |
| F2 | [试听](sfx/sfx_02.wav) | ding | 5 | 5.0s、33.5s、37.8s、42.7s、50.4s | 文字标注「TORDU」出现；切镜 |
| F3 | [试听](sfx/sfx_03.wav) | ding | 1 | 17.4s | 切镜 |
| F4 | [试听](sfx/sfx_04.wav) | pop | 1 | 25.2s | 切镜 |
| F5 | [试听](sfx/sfx_05.wav) | ding | 1 | 30.9s | 切镜 |

- 复刻：听一下每种声音，到剪辑软件的音效库找同类的，放到「出现在」的时间点

**听分轨**

- 配乐：[stems/music.wav](stems/music.wav)

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -33.1 dBFS，峰值 -8.6 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 3.9dB，镜头内 3.6dB）
- 速度也可能是 76.0/304.0 BPM；配乐占 79% 时长（3.0–55.41s）；段落变化点 21.5s, 25.5s, 54.5s；22% 的切点落在节拍上（随机约 28%）
- 配乐来源：待确认（现成曲库配乐 60%，AI 生成音乐 20%，现成知名歌曲 20%）
  - 音乐是给画面垫底的配乐：普通视频的配乐大概率来自现成曲库（先验）
  - 除了视频形式的先验和片尾形状这类弱证据，没有关于这段音乐本身的证据（没听出来源、没有平台音乐信息）：来源待确认，AI 生成的配乐在这里和曲库配乐分不开
  - 确认方法：在抖音/小红书原视频页面看音乐标签：显示歌名 → 现成曲目；显示「@作者创作的原声」→ 作者自己上传（MV 类多为 AI 歌）
  - 确认方法：用汽水音乐/QQ 音乐「听歌识曲」或 ACRCloud 识别：识别得到就是现成歌曲

</details>

## 不确定点

- 镜头 #2（0.8–1.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #3（1.2–1.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #5（3.5–4.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（4.2–5.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #7（5.6–6.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #8（6.3–7.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #9（7.0–7.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #11（8.5–9.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #12（9.6–10.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #13（10.4–12.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #14（12.1–12.8s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #15（12.8–13.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #17（14.6–15.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #18（15.7–17.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #19（17.3–17.9s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #21（18.4–20.7s）：3D 渲染 只有 42% 置信，次选 代码/模板渲染
- 镜头 #22（20.7–21.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #24（23.4–25.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #25（25.2–25.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #26（25.8–26.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #29（27.1–28.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #30（28.7–29.9s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #31（29.9–30.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #34（34.4–36.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #35（36.6–37.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #36（37.3–37.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #38（38.3–40.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #39（40.1–41.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #40（41.2–41.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #41（41.9–43.9s）：3D 渲染 只有 40% 置信，次选 AI 生成视频
- 镜头 #42（43.9–45.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #43（45.8–46.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #45（46.6–46.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #46（46.7–46.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #47（46.8–48.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #48（48.8–49.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #49（49.8–51.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #50（51.4–53.2s）：照片/图片素材 是真实素材还是生成的，待确认
- 声音没有 AI 听过（复核只看了画面）：人声是真人还是 TTS 是按波形推断的；音效是从单独分离出的音效轨里找的，类型是按声音特征估的。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（60%），确认方法见「声音」

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「卡点混剪」。按下面的顺序做，每步要的细节在后面对应的小节里。

1. **配乐**：找同速度、同情绪的曲子（来源待确认，约 152 BPM，A 小调）
2. **备素材**：画面里的真实素材（实拍视频素材）要拿到原文件，清单见「要准备的素材」
3. **剪辑**：按分镜表的顺序和时长剪，原片 52 个镜头、平均 1.1 秒一刀；8 处转场在「剪辑」
4. **字幕和花字**：花字 2 处、贴纸/动图 1 处；时间和样式在「剪辑包装层」
5. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #1、#4（成片 2.52s）
- 布光：侧前方主光 + 补光（标准布光），主光画面左侧偏前方，中性（约 5000K）
- 机位 中景 · 固定机位（三脚架/支架/放在桌上） · 推：镜头 #1，成片 0.76s，建议拍 2.8s
- 机位 大特写 · 移动机位（稳定器/手持平移） · 摇/移：镜头 #4，成片 1.76s，建议拍 3.8s

**S2**：镜头 #10、#20（成片 1.32s）
- 布光：侧前方主光 + 补光（标准布光），主光画面右侧偏前方，中性（约 5000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 推：镜头 #10，成片 0.84s，建议拍 2.8s
- 机位 中景 · 固定机位（三脚架/支架/放在桌上） · 拉：镜头 #20，成片 0.48s，建议拍 2.5s

**S3**：镜头 #27（成片 0.8s）
- 布光：逆光/背景比主体亮，主光画面右侧，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 固定：镜头 #27，成片 0.8s，建议拍 2.8s

**S4**：镜头 #33、#44（成片 3.24s）
- 机位 近景 · 移动机位（稳定器/手持平移） · 推：镜头 #44，成片 0.16s，建议拍 2.2s
- 机位 特写 · 移动机位（稳定器/手持平移） · 拉：镜头 #33，成片 3.08s，建议拍 5.1s

器材（按测得的光线推的）：
- 主光：LED + 柔光箱从桌面一侧 45° 斜上方打
- 另一侧白卡/反光板补光
- 可选：后方加一盏轮廓灯勾边

### AI 生成

**分 13 次生成，共 40 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8、G9、G10、G11、G12、G13 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #2、#3 | 0.8–1.8s | 生成 4s，剪到 1.0s | 参考图 |
| G2 | #5–#8 | 3.5–7.0s | 生成 4s，剪到 3.4s | 参考图 |
| G3 | #9 | 7.0–7.7s | 生成 4s，剪到 0.7s | 参考图 |
| G4 | #11–#13 | 8.5–12.1s | 3.6s | 参考图 |
| G5 | #15–#18 | 12.8–17.3s | 4.5s | 参考图 |
| G6 | #21、#22 | 18.4–21.7s | 生成 4s，剪到 3.3s | 参考图 |
| G7 | #23–#26 | 21.7–26.2s | 4.5s | 参考图 |
| G8 | #29、#31 | 27.1–28.7s、29.9–30.8s | 生成 4s，剪到 2.5s | 参考图 |
| G9 | #34–#36 | 34.4–37.9s | 3.5s | 参考图 |
| G10 | #38–#40 | 38.3–41.9s | 3.6s | 参考图 |
| G11 | #41–#43 | 41.9–46.4s | 生成 5s，剪到 4.5s | 参考图 |
| G12 | #45、#46 | 46.6–46.8s | 生成 4s，剪到 0.3s | 参考图 |
| G13 | #47–#49 | 46.8–51.4s | 4.6s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声
- 包装层：生成镜头上的文字标注、贴纸、花字属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（36 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #2 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_002_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot002.png` |
| #3 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_003_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot003.png` |
| #5 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_005_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot005.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #7 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
| #8 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_008_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot008.png` |
| #9 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #11 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_011_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot011.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_013_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot013.png` |
| #15 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_015_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot015.png` |
| #16 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_016_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot016.png` |
| #17 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_017_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot017.png` |
| #18 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_018_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot018.png` |
| #21 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_021_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot021.png` |
| #22 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_022_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot022.png` |
| #23 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_023_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot023.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |
| #25 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_025_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot025.png` |
| #26 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_026_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot026.png` |
| #29 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_029_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot029.png` |
| #31 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_031_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot031.png` |
| #34 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_034_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot034.png` |
| #35 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_035_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot035.png` |
| #36 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_036_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot036.png` |
| #38 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_038_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot038.png` |
| #39 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_039_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot039.png` |
| #40 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_040_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot040.png` |
| #41 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_041_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot041.png` |
| #42 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_042_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot042.png` |
| #43 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_043_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot043.png` |
| #45 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_045_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot045.png` |
| #46 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_046_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot046.png` |
| #47 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_047_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot047.png` |
| #48 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_048_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot048.png` |
| #49 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_049_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot049.png` |

- **#2 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧，镜头推
- **#3 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面右侧，镜头推
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头拉
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面上部左侧，镜头拉
- **#7 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中，镜头拉
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头推
- **#11 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#13 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#15 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#16 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头拉
- **#17 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头拉
- **#18 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#21 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头拉
- **#22 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中，镜头推
- **#23 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头拉
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧，镜头拉
- **#25 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中，镜头推
- **#26 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中，镜头推
- **#29 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面右侧
- **#31 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部右侧，镜头拉
- **#34 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头拉
- **#35 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#36 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧，镜头推
- **#38 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头摇/移
- **#39 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#40 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中，镜头推
- **#41 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面右侧，镜头摇/移
- **#42 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面正中，镜头摇/移
- **#43 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。大特写，主体在画面上部左侧
- **#45 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头摇/移
- **#46 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中，镜头拉
- **#47 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面右侧，镜头推
- **#48 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#49 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中，镜头推

</details>

<details><summary>G1 · 镜头 #2、#3 · 1.0s</summary>

- 参考图：原片镜头 #2、#3 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.440, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #5–#8 · 3.4s</summary>

- 参考图：原片镜头 #5、#6、#7、#8 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.720, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.080, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.760, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #9 · 0.7s</summary>

- 参考图：原片镜头 #9 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #11–#13 · 3.6s</summary>

- 参考图：原片镜头 #11、#12、#13 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.120, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.880, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #15–#18 · 4.5s</summary>

- 参考图：原片镜头 #15、#16、#17、#18 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.840, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.840, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.880, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #21、#22 · 3.3s</summary>

- 参考图：原片镜头 #21、#22 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.320, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #23–#26 · 4.5s</summary>

- 参考图：原片镜头 #23、#24、#25、#26 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.720, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.520, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:04.160, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #29、#31 · 2.5s</summary>

- 参考图：原片镜头 #29、#31 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.560, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · 镜头 #34–#36 · 3.5s</summary>

- 参考图：原片镜头 #34、#35、#36 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.160, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.920, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G10 · 镜头 #38–#40 · 3.6s</summary>

- 参考图：原片镜头 #38、#39、#40 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.800, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.920, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G11 · 镜头 #41–#43 · 4.5s</summary>

- 参考图：原片镜头 #41、#42、#43 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.000, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.920, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G12 · 镜头 #45、#46 · 0.3s</summary>

- 参考图：原片镜头 #45、#46 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.120, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G13 · 镜头 #47–#49 · 4.6s</summary>

- 参考图：原片镜头 #47、#48、#49 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, medium-soft, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.000, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.000, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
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

- 段1：镜头 #28（27.0–27.1s）
- 段2：镜头 #32（30.8–31.3s）
- 段3：镜头 #37（37.9–38.3s）
- 段4：镜头 #51、#52（53.2–59.2s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 粒子/点云：Three.js 粒子系统（点按目标形状采样，形状间插值变形，加辉光后期），用 @remotion/three 逐帧渲染
- 程序生成色场：GLSL 片元着色器（分形/噪声/plasma），Three.js ShaderMaterial 或 WebGL canvas，时间作 uniform 逐帧驱动
- 界面/文档：HTML/CSS 按截图还原卡片和版式（圆角、阴影、字号），元素用 spring() 进场；真界面可直接录屏

粒子类镜头：每一镜粒子拼成什么形状、怎么动是复刻好坏的关键，章节牌、标注、数字等 HUD 文字用 HTML 层叠在上面，按下表逐镜做，不要所有镜头共用一个背景。

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #28 | 27.0–27.1s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #040002 · #000100 · 前景 #837f80 #565152 #b0afb0 #efeff2 | 抖音 / 抖音号: DirectorDu / Q杜导来啦 |
| #32 | 30.8–31.3s | 程序生成色场 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #1d5968 · #7d5d3d #654831 #95734a #483123 · 前景 #b18e67 #34241b #388ea2 #d3cbc6 | 抖音 |
| #37 | 37.9–38.3s | 程序生成色场 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #145a65 · #2c808e #267581 #246874 #3b8c9a #4399a9 · 前景 #90afb7 #7599a0 #adc7cf #e5f2f7 | 抖音 / 抖音号: DirectorDu / Q 杜导来啦 |
| #51 | 53.2–56.2s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #000002 · #19181a · 前景 #787779 #444244 #aaaaab #e6e7e8 | 抖音 / 抖音号: DirectorDu / Q杜导来啦 |
| #52 | 56.2–59.2s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0a0f1c · #171b2c #292b3c #f1f0f4 #424654 · 前景 #f6f5f8 #bbb8bf #5e5f6a #8a8a94 | 来抖音 发现更多创作者 / 抖音 / 抖音号: DirectorDu |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #28 | 27.0–27.1s | #050302 | #282725，中心 (0.93, 0.89)，半径 0.08 | — | — | — | — |
| scene_02 | #32 | 30.8–31.3s | #468790 | #5da8b5，中心 (0.31, 0.48)，半径 0.27 | #795a3f #685746 #4f463f | 12 | 0.78 0.13 1.00 1.00 | — |
| scene_03 | #37 | 37.9–38.3s | #24585a | #3dabad，中心 (0.59, 0.50)，半径 0.26 | #020a0b #081415 #072526 | 1 | 0.01 0.63 0.30 0.70 | — |
| scene_04 | #51 | 53.2–56.2s | #060402 | #282726，中心 (0.86, 0.84)，半径 0.09 | — | — | — | — |
| scene_05 | #52 | 56.2–59.2s | #0d1019 | #797b82，中心 (0.40, 0.40)，半径 0.12 | #b2b1b7 #eef0f2 #846170 | 3 | 0.25 0.10 0.74 0.91 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #28 27.0–27.1s · 0 个</summary>

![#28 27.0–27.1s](shots/shot_028_strip.jpg)

- 背景 #040002；其他主色 #000100；前景（画上去的那层）#837f80 #565152 #b0afb0 #efeff2
- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #32 30.8–31.3s · 1 个</summary>

![#32 30.8–31.3s](shots/shot_032_strip.jpg)

- 背景 #1d5968；其他主色 #7d5d3d #654831 #95734a #483123；前景（画上去的那层）#b18e67 #34241b #388ea2 #d3cbc6
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#32 30.8–31.3s](shots/shot_032_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 40%–58%，y 30%–73% · #3d9db3 · [截图](shots/shot_032_st_01.jpg)
- [截图 L1](shots/shot_032_ly_01.jpg) [截图 L2](shots/shot_032_ly_02.jpg) · 持续运动层：16% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 31.24–31.31s · 下左（x 4%–44%，y 44%–96%） · 变化，瞬间 · #4e96ab · [截图](shots/shot_032_el_01.jpg)

</details>

<details class="ref"><summary>动效 #37 37.9–38.3s · 4 个</summary>

![#37 37.9–38.3s](shots/shot_037_strip.jpg)

- 背景 #145a65；其他主色 #2c808e #267581 #246874 #3b8c9a #4399a9；前景（画上去的那层）#90afb7 #7599a0 #adc7cf #e5f2f7
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#37 37.9–38.3s](shots/shot_037_elements.jpg)

- [截图 L1](shots/shot_037_ly_01.jpg) [截图 L2](shots/shot_037_ly_02.jpg) · 持续运动层：76% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 37.99–38.19s · 上（x 33%–98%，y 0%–44%） · 变化，向右移动，缓入缓出 · #164c56 · [截图](shots/shot_037_el_01.jpg)
2. 37.99–38.19s · 下（x 18%–49%，y 84%–100%） · 变化，向左移动，先慢后快 · #1a4750 · [截图](shots/shot_037_el_02.jpg)
3. 37.99–38.19s · 下右（x 87%–100%，y 84%–100%） · 变化，缓入缓出 · #11353c · 文字「抖音号: DirectorDu / Q 杜导来啦」 · [截图](shots/shot_037_el_03.jpg)
4. 38.05–38.19s · 下（x 33%–84%，y 44%–100%） · 变化，向下移动，瞬间 · #1d5864 · [截图](shots/shot_037_el_04.jpg)

</details>

<details class="ref"><summary>动效 #51 53.2–56.2s · 0 个</summary>

![#51 53.2–56.2s](shots/shot_051_strip.jpg)

- 背景 #000002；其他主色 #19181a；前景（画上去的那层）#787779 #444244 #aaaaab #e6e7e8
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#51 53.2–56.2s](shots/shot_051_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 33%–50%，y 46%–57% · #babbbc · 文字「DIRECTORDU」 · [截图](shots/shot_051_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 53%–73%，y 46%–52% · #595759 · 文字「杜导来啦我的人生我导演」 · [截图](shots/shot_051_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 81%–100%，y 86%–98% · #7f7d7e · 文字「抖音号: DirectorDu / Q杜导来啦」 · [截图](shots/shot_051_st_03.jpg)

</details>

<details class="ref"><summary>动效 #52 56.2–59.2s · 0 个</summary>

![#52 56.2–59.2s](shots/shot_052_strip.jpg)

- 背景 #0a0f1c；其他主色 #171b2c #292b3c #f1f0f4 #424654；前景（画上去的那层）#f6f5f8 #bbb8bf #5e5f6a #8a8a94
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#52 56.2–59.2s](shots/shot_052_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #e7e6ec · 文字「抖音号: DirectorDu / 抖音搜索 / 杜导来啦」 · [截图](shots/shot_052_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 50%–62%，y 48%–55% · #848491 · 文字「杜导来啦」 · [截图](shots/shot_052_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #73747d · 文字「来抖音 发现更多创作者」 · [截图](shots/shot_052_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 本地重建

- #14 静态图 + 推拉动效 0.7s；#19 静态图 + 推拉动效 0.6s；#30 静态图 + 推拉动效 1.2s；#50 静态图 + 推拉动效 1.8s：一张图 + 测得的缩放/平移参数，ffmpeg 直接出

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：每分钟 51.7 刀，实拍镜头平均 1.13s；机位/场景 5 个；同机位跳切 0 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 87%；转场 模糊转场×3、硬切×43、叠化×2、闪亮切×2、故障转场×1

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 1.6–2.0s | #4 | 闪亮切，0.4 秒 |
| 24.8–25.2s | #25 | 模糊转场，0.4 秒 |
| 25.8–26.0s | #26 | 闪亮切，0.1 秒 |
| 33.0–35.8s | #34 | 叠化，2.9 秒 |
| 36.0–37.0s | #35 | 叠化，1.0 秒 |
| 38.0–38.4s | #38 | 模糊转场，0.4 秒 |
| 40.8–41.2s | #40 | 模糊转场，0.4 秒 |
| 45.8–46.2s | #43 | 故障转场，0.3 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:00.760 · 实拍 + 代码/剪辑叠加（标题）；引入真实素材（实拍视频素材）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；固定机位（三脚架/支架/放在桌上）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 2.4:1（相差 1.2 档）；中等柔度
- 画面里物体上的字（不是后期字幕）：抖音
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号: DirectorDu / Q 杜导来啦
- [QwenWork(抽样看图复核9/52) 看图] 暖调浅景深手部动作特写，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 80%，AI 生成视频 5%，3D 渲染 3%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.14、用色 96 种、平坦块 7%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#2 00:00.760–00:01.200 · AI 生成视频 + 代码/剪辑叠加（标题）</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜推；主光画面左侧（侧光）；中等柔度；色调中性
- 文字轨（标题/top）：抖音号: DirectorDu / Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 33%，3D 渲染 16%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 75 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#3 00:01.200–00:01.760 · AI 生成视频 + 代码/剪辑叠加（标题）</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜推；主光画面左侧（侧光）；柔光（明暗过渡宽）；色调偏冷
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号: DirectorDu / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，实拍 28%，3D 渲染 27%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.20、用色 89 种、平坦块 19%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#4 00:01.760–00:03.520 · 实拍 + 代码/剪辑叠加（字幕、标题）；引入真实素材（实拍视频素材）</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：大特写；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.6:1（相差 0.7 档）；硬光（明暗分界清楚）
- 文字轨（字幕/middle）：TOR / A FILM BY DIRECTORDU
- 文字轨（标题/top）：抖音 / 小抖音
- 文字轨（标题/top）：抖音号: DirectorDu / Q杜导来啦 / 抖音号:DirectorDu
- 文字轨（标题/top）：Q 杜导来啦
- [QwenWork(抽样看图复核9/52) 看图] 仰拍电线鸟群+老屋顶空镜，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 78%，3D 渲染 5%，AI 生成视频 5%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 66 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#5 00:03.520–00:04.240 · AI 生成视频 + 代码/剪辑叠加（文字标注、标题、图形贴片）</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/middle）：A FILMBY DIRECTORDU
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号: DirectorDu / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 39%，实拍 32%，3D 渲染 17%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 73 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#6 00:04.240–00:05.600 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、标题）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏左；运镜拉；主光画面左侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号： DirectorDu / 抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（字幕/middle）：AFILMBDIRECTORDU / BY / TORDU

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，3D 渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 60 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#7 00:05.600–00:06.280 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/bottom）：卜抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 43%，实拍 35%，3D 渲染 11%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.31、用色 92 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#8 00:06.280–00:06.960 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 34%，3D 渲染 13%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 80 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#9 00:06.960–00:07.680 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q杜导来啦 / Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 40%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 166 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#10 00:07.680–00:08.520 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.7:1（相差 0.8 档）；中等柔度
- 画面里物体上的字（不是后期字幕）：抖音
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q 杜导来啦
- 文字轨（文字/bottom）：Q杜导来啦
- [QwenWork(抽样看图复核9/52) 看图] 桥梁钢结构剪影+城市天际线夜景，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 77%，3D 渲染 6%，AI 生成视频 5%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.19、用色 84 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#11 00:08.520–00:09.640 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧（侧光）；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q 杜导来啦
- 文字轨（文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 33%，3D 渲染 16%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.19、用色 89 种、平坦块 12%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#12 00:09.640–00:10.400 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 33%，实拍 27%，3D 渲染 24%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.21、用色 97 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#13 00:10.400–00:12.120 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧（侧光）；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q 杜导来啦
- 文字轨（文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 31%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.21、用色 72 种、平坦块 9%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#14 00:12.120–00:12.800 · 静态图 + 推拉动效 + 代码/剪辑叠加（文字标注）</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 83%，AI 生成视频 10%，屏幕录制/截图 3%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 98%，残差 0.03px，无局部运动）→ 静态图推拉：缩放 +0.2%/s，平移 2px/s
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 84 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#15 00:12.800–00:13.640 · AI 生成视频 + 代码/剪辑叠加（文字标注、静态贴纸）</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 38%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 111 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#16 00:13.640–00:14.640 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注、静态贴纸）</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜拉；主光画面右侧（侧光）；中等柔度；色调中性
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 61%，代码/模板渲染 16%，AI 生成视频 9%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 43%、95% 像素仅用 25 种颜色、横竖直边 24%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#17 00:14.640–00:15.680 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q 杜导来啦
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，实拍 31%，3D 渲染 19%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 70 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#18 00:15.680–00:17.320 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（字幕/bottom）：Q杜导来啦 / Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，3D 渲染 28%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 52 种、平坦块 8%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#19 00:17.320–00:17.920 · 静态图 + 推拉动效 + 代码/剪辑叠加（文字标注）</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 78%，AI 生成视频 14%，屏幕录制/截图 2%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 93%，残差 0.13px，无局部运动）→ 静态图推拉：缩放 +1.3%/s，平移 8px/s
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 74 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#20 00:17.920–00:18.400 · 实拍 + 代码/剪辑叠加（文字标注）；引入真实素材（实拍视频素材）</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；固定机位（三脚架/支架/放在桌上）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 2.2:1（相差 1.2 档）；中等柔度
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦
- [QwenWork(抽样看图复核9/52) 看图] 隔窗暖橙调女性侧脸，画面带A FILM BY DIRECTORDU署名，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 79%，AI 生成视频 5%，3D 渲染 4%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 75 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#21 00:18.400–00:20.720 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q杜导来啦
- 文字轨（字幕/bottom）：Q杜导来啦 / Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 42%，代码/模板渲染 32%，AI 生成视频 11%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 44%、95% 像素仅用 44 种颜色、横竖直边 9%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#22 00:20.720–00:21.680 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调中性
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，3D 渲染 28%，实拍 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 89 种、平坦块 7%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#23 00:21.680–00:23.400 · 3D 渲染 + 代码/剪辑叠加（文字标注）</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜拉；主光画面右侧偏前方；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 64%，代码/模板渲染 23%，AI 生成视频 4%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 38%、95% 像素仅用 54 种颜色、横竖直边 48%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#24 00:23.400–00:25.200 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜拉；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 画面里物体上的字（不是后期字幕）：抖音
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 29%，3D 渲染 22%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.33、用色 62 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#25 00:25.200–00:25.840 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：小抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 31%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.31、用色 67 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#26 00:25.840–00:26.200 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 35%，3D 渲染 12%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 83 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#27 00:26.200–00:27.000 · 实拍 + 代码/剪辑叠加（文字标注）；引入真实素材（实拍视频素材）</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光画面右侧（侧光）；光比约 3.2:1（相差 1.7 档）；中等柔度
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦
- [QwenWork(抽样看图复核9/52) 看图] 百叶窗前女性剪影→暖调室内虚焦转场，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 80%，AI 生成视频 5%，3D 渲染 4%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.18、用色 92 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#28 00:27.000–00:27.120 · 代码/模板渲染</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号: DirectorDu
- 文字轨（画面内容文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 92%，3D 渲染 2%，屏幕录制/截图 2%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 1%，每百个亮像素 14 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 画面由暗底上的饱和辉光构成、几乎没有材质纹理（细纹理像素 3%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 88%、95% 像素仅用 1 种颜色、横竖直边 18%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#29 00:27.120–00:28.680 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 32%，3D 渲染 19%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.61、用色 142 种、平坦块 0%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#30 00:28.680–00:29.920 · 静态图 + 推拉动效 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q 杜导来啦
- 文字轨（字幕/middle）：OMEGA / Bund 19

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 79%，AI 生成视频 14%，屏幕录制/截图 1%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 98%，残差 0.04px，无局部运动）→ 静态图推拉：缩放 +1.1%/s，平移 8px/s
  - 纹理呈照片/视频特征：噪声 σ=1.07、用色 121 种、平坦块 0%
  - 时域噪声 1.12、逐像素不变比例 35%：存在传感器噪声，符合实拍

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#31 00:29.920–00:30.840 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（字幕/bottom）：Q 杜导来啦 / Q杜导来啦
- 文字轨（字幕/middle）：PEA / PEACE HOTEL

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 33%，3D 渲染 15%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.42、用色 133 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#32 00:30.840–00:31.320 · 代码/模板渲染</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号: DirectorDu / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 73%，3D 渲染 17%，AI 生成视频 3%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由程序生成的彩虹色场（分形/着色器）构成、几乎没有材质纹理（细纹理像素 10%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 30%、95% 像素仅用 30 种颜色、横竖直边 19%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#33 00:31.320–00:34.400 · 实拍 + 代码/剪辑叠加（字幕）；引入真实素材（实拍视频素材）</summary>

![shot_033](shots/shot_033.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：特写；移动机位（稳定器/手持平移）
- 文字轨（字幕/bottom）：小抖音 / 卜抖音 / 抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q 杜导来啦
- 文字轨（字幕/bottom）：Q 杜导来啦 / Q杜导来啦
- [QwenWork(抽样看图复核9/52) 看图] 相机机身特写→灯泡虚焦电影感空镜，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 82%，AI 生成视频 5%，数字人口播 3%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：26% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 2%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 76 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#34 00:34.400–00:36.560 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_034](shots/shot_034.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（字幕/bottom）：Q杜导来啦 / Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 41%，实拍 34%，3D 渲染 14%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.31、用色 78 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#35 00:36.560–00:37.320 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_035](shots/shot_035.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（字幕/bottom）：swatcbu / 抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，3D 渲染 29%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 39 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#36 00:37.320–00:37.920 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_036](shots/shot_036.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜推；主光画面左侧（侧光）；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.27、用色 115 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#37 00:37.920–00:38.280 · 代码/模板渲染</summary>

![shot_037](shots/shot_037.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号: DirectorDu
- 文字轨（画面内容文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 78%，3D 渲染 15%，屏幕录制/截图 1%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由程序生成的彩虹色场（分形/着色器）构成、几乎没有材质纹理（细纹理像素 3%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 10%、95% 像素仅用 28 种颜色、横竖直边 18%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#38 00:38.280–00:40.080 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_038](shots/shot_038.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 画面里物体上的字（不是后期字幕）：抖音
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q 杜导来啦 / Q杜导来啦
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，3D 渲染 27%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.44、用色 84 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#39 00:40.080–00:41.200 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_039](shots/shot_039.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（字幕/bottom）：Q杜导来啦 / Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 136 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#40 00:41.200–00:41.920 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_040](shots/shot_040.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光画面左侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，实拍 26%，3D 渲染 19%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.21、用色 62 种、平坦块 9%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#41 00:41.920–00:43.920 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_041](shots/shot_041.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜摇/移；主光画面左侧偏前方；硬光（明暗分界清楚）；色调偏冷
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q杜导来啦
- 文字轨（文字/bottom）：Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 41%，AI 生成视频 22%，实拍 18%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#42 00:43.920–00:45.840 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_042](shots/shot_042.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏暖
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（字幕/bottom）：Q 杜导来啦 / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：15% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 0%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 126 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#43 00:45.840–00:46.400 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_043](shots/shot_043.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：大特写；偏左；主光画面左侧偏前方；硬光（明暗分界清楚）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 30%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 65 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#44 00:46.400–00:46.560 · 实拍 + 代码/剪辑叠加（文字标注）；引入真实素材（实拍视频素材）</summary>

![shot_044](shots/shot_044.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；夜景/弱光环境光，没有专门补光；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦
- [QwenWork(抽样看图复核9/52) 看图] 外滩天际线剪影逆光，虚焦前景遮挡，实拍

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 79%，AI 生成视频 5%，3D 渲染 5%（fused_agent）
- 素材来源：用户真实素材：实拍视频素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 69 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（整个画面）

</details>

<details class="ref"><summary>#45 00:46.560–00:46.680 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_045](shots/shot_045.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜摇/移；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 40%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.28、用色 160 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#46 00:46.680–00:46.840 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_046](shots/shot_046.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 41%，实拍 33%，3D 渲染 15%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.27、用色 95 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#47 00:46.840–00:48.840 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_047](shots/shot_047.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调中性
- 文字轨（字幕/bottom）：抖音 / 卜抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（字幕/bottom）：Q 杜导来啦 / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 40%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 319 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#48 00:48.840–00:49.840 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_048](shots/shot_048.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（文字/bottom）：Q 杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 33%，3D 渲染 15%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.44、用色 74 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#49 00:49.840–00:51.400 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_049](shots/shot_049.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: DirectorDu
- 文字轨（字幕/bottom）：Q 杜导来啦 / Q杜导来啦

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 33%，实拍 27%，3D 渲染 19%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.21、用色 57 种、平坦块 7%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#50 00:51.400–00:53.240 · 静态图 + 推拉动效 + 代码/剪辑叠加（文字标注、字幕、图形贴片、花字）</summary>

![shot_050](shots/shot_050.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: DirectorDu / 抖音号： DirectorDu
- 文字轨（文字/bottom）：Q杜导来啦
- 文字轨（字幕/middle）：AURORA来资产 / AURORA / AURORA贵产 / 安贵产

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 78%，AI 生成视频 14%，屏幕录制/截图 1%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 99%，残差 0.11px，无局部运动）→ 静态图推拉：缩放 +1.4%/s，平移 4px/s
  - 纹理呈照片/视频特征：噪声 σ=0.55、用色 291 种、平坦块 9%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#51 00:53.240–00:56.240 · 代码/模板渲染</summary>

![shot_051](shots/shot_051.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号: DirectorDu
- 文字轨（画面内容文字/bottom）：Q杜导来啦
- 文字轨（画面内容文字/middle）：杜导来啦我的人生我导演 / DIRECTORDU
- [QwenWork(抽样看图复核9/52) 看图] 创作者自制落版卡：黑底白字「杜导来啦|我的人生参考答案」+DIRECTORDU，静态3.00s——非平台卡但同为3.00s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 91%，2D 动画 2%，屏幕录制/截图 2%（fused_agent）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 3%，每百个亮像素 17 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 画面由暗底上的饱和辉光构成、几乎没有材质纹理（细纹理像素 3%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 84%、95% 像素仅用 1 种颜色、横竖直边 19%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#52 00:56.240–00:59.240 · 代码/模板渲染</summary>

![shot_052](shots/shot_052.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：来抖音 发现更多创作者
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/middle）：抖音号: DirectorDu
- 文字轨（画面内容文字/middle）：抖音搜索 / 杜导来啦 / Q
- [QwenWork(抽样看图复核9/52) 看图] 抖音平台片尾卡：深色渐变底+圆形头像+抖音号DirectorDu+搜索框「抖音搜索 杜导来啦」+来抖音发现更多创作者，静态3.00s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 80%，AI 生成视频 9%，屏幕录制/截图 6%（fused_agent）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 4%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 76%、95% 像素仅用 8 种颜色、横竖直边 30%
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
