# 这条视频是怎么做的：douyin_7704996922104286464.mp4

**一句话**：剪映『蒙版+倒放做Vlog片头』教程(屏幕录制为主)：蒙版动画倒放产生元素'涌现/揭示'感，倒放自带时光倒流暗示，契合RECAP回顾主题，适合旅行vlog片头。
**怎么做的**：混合制作：代码/模板渲染 57% + AI 生成视频 38% + 3D 渲染 4% + 实拍 1%（其中 35% 时长实拍还是 AI 待确认：平台转码抹掉了噪声证据，需开 VLM 或让 agent 看图复核）

- 4:34 · 横屏 16:9 · 70 个镜头，平均 3.9 秒一个
- 判断可靠度 52%，依据：工具测量
- ⚠️ **画面还没经过看图模型**：实拍 / AI / 3D / 代码渲染只靠像素统计，平台转码后经常整体判错。先开 VLM 或让 agent 看图复核，再按这份报告去复刻
- ⚠️ 有 87 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 核心看点

- **开头怎么抓人**：『1min学会』低门槛承诺
- 蒙版动画倒放=揭示/涌现效果(比淡入滑入更抓眼)
- 倒放=时光倒流心理暗示，配回顾/回忆主题
- 大场景干净素材(海面/城市天际线)最适合蒙版切割+文字叠加

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | 代码/模板渲染 34 镜（57%）、AI 生成视频 26 镜（38%），待确认、3D 渲染 8 镜（4%）、实拍 2 镜（1%），待确认；含真实素材 2 镜（2%） | 分 2 个场景拍；AI 分 17 次生成；录屏 / 代码做动效 |
| **后期包装** | 另有 1 处疑似贴纸（画面里一块突然变了，可能只是画面内容），需要看图确认；贴纸/动图 动态贴纸/GIF 2 处；可能的音效卡点（信号候选，待确认）：切镜 4 处；常驻图层 2 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：动态贴纸/GIF 12.2–15.4s、动态贴纸/GIF 12.2–15.4s | 导出 `packaging/timeline.json` 对齐时间轴 |
| **声音配置** | 人声（TTS 配音）、背景音乐（108 BPM、待确认）、音效 35 处 | 人声：TTS 配音；配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.8s | — | 固定 | 代码/模板渲染 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.8 · 0.3s | — | 平滑运镜 | 3D 渲染 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:01.1 · 0.5s | — | 平滑运镜 | 代码/模板渲染 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:01.6 · 2.9s | — | 平滑运镜 | 实拍 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:04.5 · 2.2s | — | 平滑运镜 | AI 生成视频 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:06.7 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:07.6 · 1.1s | — | 平滑运镜 | 实拍 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:08.6 · 1.2s | — | 平滑运镜 | AI 生成视频 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:09.9 · 1.3s | — | 平滑运镜 | 3D 渲染 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:11.2 · 0.9s | — | 固定 | AI 生成视频 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:12.1 · 2.2s | — | 固定 | 3D 渲染 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:14.3 · 1.3s | — | 平滑运镜 | 3D 渲染 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:15.6 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:16.7 · 1.0s | — | 固定 | 代码/模板渲染 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:17.7 · 17.6s | — | 固定 | 代码/模板渲染 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:35.3 · 4.2s | — | 固定 | 代码/模板渲染 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:39.5 · 1.4s | — | 固定 | 代码/模板渲染 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:40.9 · 5.3s | — | 固定 | 代码/模板渲染 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:46.2 · 10.4s | — | 固定 | 代码/模板渲染 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:56.6 · 7.7s | — | 固定 | 代码/模板渲染 |
| 21 | ![#21](shots/shot_021_first.jpg) | 1:04.3 · 1.7s | — | 固定 | 代码/模板渲染 |
| 22 | ![#22](shots/shot_022_first.jpg) | 1:06.0 · 0.6s | — | 固定 | 代码/模板渲染 |
| 23 | ![#23](shots/shot_023_first.jpg) | 1:06.6 · 12.6s | — | 固定 | 代码/模板渲染 |
| 24 | ![#24](shots/shot_024_first.jpg) | 1:19.2 · 1.3s | — | 固定 | 代码/模板渲染 |
| 25 | ![#25](shots/shot_025_first.jpg) | 1:20.5 · 0.6s | — | 固定 | 代码/模板渲染 |
| 26 | ![#26](shots/shot_026_first.jpg) | 1:21.1 · 0.6s | — | 固定 | 代码/模板渲染 |
| 27 | ![#27](shots/shot_027_first.jpg) | 1:21.6 · 0.4s | — | 固定 | 代码/模板渲染 |
| 28 | ![#28](shots/shot_028_first.jpg) | 1:22.0 · 6.0s | — | 固定 | 代码/模板渲染 |
| 29 | ![#29](shots/shot_029_first.jpg) | 1:28.1 · 12.8s | — | 固定 | 代码/模板渲染 |
| 30 | ![#30](shots/shot_030_first.jpg) | 1:40.9 · 4.7s | — | 固定 | 代码/模板渲染 |
| 31 | ![#31](shots/shot_031_first.jpg) | 1:45.6 · 15.3s | — | 固定 | 代码/模板渲染 |
| 32 | ![#32](shots/shot_032_first.jpg) | 2:00.8 · 1.7s | — | 固定 | 代码/模板渲染 |
| 33 | ![#33](shots/shot_033_first.jpg) | 2:02.5 · 15.4s | — | 固定 | AI 生成视频 |
| 34 | ![#34](shots/shot_034_first.jpg) | 2:17.9 · 5.7s | — | 固定 | AI 生成视频 |
| 35 | ![#35](shots/shot_035_first.jpg) | 2:23.6 · 0.7s | — | 固定 | 代码/模板渲染 |
| 36 | ![#36](shots/shot_036_first.jpg) | 2:24.2 · 24.6s | — | 固定 | AI 生成视频 |
| 37 | ![#37](shots/shot_037_first.jpg) | 2:48.8 · 8.3s | — | 固定 | AI 生成视频 |
| 38 | ![#38](shots/shot_038_first.jpg) | 2:57.1 · 1.9s | — | 固定 | AI 生成视频 |
| 39 | ![#39](shots/shot_039_first.jpg) | 2:59.1 · 2.1s | — | 固定 | 代码/模板渲染 |
| 40 | ![#40](shots/shot_040_first.jpg) | 3:01.1 · 4.1s | — | 固定 | 代码/模板渲染 |
| 41 | ![#41](shots/shot_041_first.jpg) | 3:05.2 · 2.7s | — | 固定 | 代码/模板渲染 |
| 42 | ![#42](shots/shot_042_first.jpg) | 3:08.0 · 3.1s | — | 固定 | 代码/模板渲染 |
| 43 | ![#43](shots/shot_043_first.jpg) | 3:11.1 · 2.3s | — | 固定 | AI 生成视频 |
| 44 | ![#44](shots/shot_044_first.jpg) | 3:13.4 · 2.9s | — | 固定 | 代码/模板渲染 |
| 45 | ![#45](shots/shot_045_first.jpg) | 3:16.3 · 1.0s | — | 固定 | 代码/模板渲染 |
| 46 | ![#46](shots/shot_046_first.jpg) | 3:17.3 · 0.6s | — | 固定 | AI 生成视频 |
| 47 | ![#47](shots/shot_047_first.jpg) | 3:17.9 · 3.9s | — | 固定 | AI 生成视频 |
| 48 | ![#48](shots/shot_048_first.jpg) | 3:21.8 · 4.6s | — | 固定 | AI 生成视频 |
| 49 | ![#49](shots/shot_049_first.jpg) | 3:26.5 · 0.8s | — | 固定 | 3D 渲染 |
| 50 | ![#50](shots/shot_050_first.jpg) | 3:27.3 · 7.4s | — | 固定 | AI 生成视频 |
| 51 | ![#51](shots/shot_051_first.jpg) | 3:34.7 · 25.1s | — | 固定 | 代码/模板渲染 |
| 52 | ![#52](shots/shot_052_first.jpg) | 3:59.9 · 1.2s | — | 固定 | 代码/模板渲染 |
| 53 | ![#53](shots/shot_053_first.jpg) | 4:01.1 · 2.9s | — | 固定 | AI 生成视频 |
| 54 | ![#54](shots/shot_054_first.jpg) | 4:04.0 · 2.2s | — | 固定 | AI 生成视频 |
| 55 | ![#55](shots/shot_055_first.jpg) | 4:06.2 · 0.4s | — | 固定 | 代码/模板渲染 |
| 56 | ![#56](shots/shot_056_first.jpg) | 4:06.7 · 1.3s | — | 固定 | 代码/模板渲染 |
| 57 | ![#57](shots/shot_057_first.jpg) | 4:08.0 · 2.9s | — | 固定 | AI 生成视频 |
| 58 | ![#58](shots/shot_058_first.jpg) | 4:10.9 · 2.2s | — | 固定 | AI 生成视频 |
| 59 | ![#59](shots/shot_059_first.jpg) | 4:13.1 · 0.8s | — | 固定 | AI 生成视频 |
| 60 | ![#60](shots/shot_060_first.jpg) | 4:14.0 · 3.6s | — | 固定 | AI 生成视频 |
| 61 | ![#61](shots/shot_061_first.jpg) | 4:17.6 · 0.9s | — | 固定 | 3D 渲染 |
| 62 | ![#62](shots/shot_062_first.jpg) | 4:18.5 · 2.2s | — | 固定 | 3D 渲染 |
| 63 | ![#63](shots/shot_063_first.jpg) | 4:20.7 · 1.3s | — | 固定 | AI 生成视频 |
| 64 | ![#64](shots/shot_064_first.jpg) | 4:22.0 · 1.1s | — | 固定 | AI 生成视频 |
| 65 | ![#65](shots/shot_065_first.jpg) | 4:23.1 · 1.2s | — | 固定 | AI 生成视频 |
| 66 | ![#66](shots/shot_066_first.jpg) | 4:24.2 · 1.1s | — | 固定 | 3D 渲染 |
| 67 | ![#67](shots/shot_067_first.jpg) | 4:25.3 · 2.1s | — | 固定 | AI 生成视频 |
| 68 | ![#68](shots/shot_068_first.jpg) | 4:27.4 · 3.1s | — | 固定 | AI 生成视频 |
| 69 | ![#69](shots/shot_069_first.jpg) | 4:30.5 · 0.5s | — | 固定 | 代码/模板渲染 |
| 70 | ![#70](shots/shot_070_first.jpg) | 4:31.0 · 3.0s | — | 平滑运镜 | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）

## 拍法与打光

- 取景：景别 中景 73%、近景 27%；主体是画面清晰区域（没有人脸，景别为估算）
- 机位：移动机位（稳定器/手持平移） 100%；常见运镜 推
- 打光：侧前方主光 + 补光（标准布光）。主光 画面左侧偏前方，从上往下（顶灯/路灯/高位光源）；光比 约 1.4:1（相差 0.4 档）；硬光（明暗分界清楚）；色温中性（约 5000K）；主体和背景色温不一致：混合光源（例如暖色灯 + 冷色窗光/屏幕）；背景略虚
- 调色：自然（接近原色）；饱和度正常、对比正常、黑位抬高（发灰的暗部）、整体偏冷

<details class="ref"><summary>逐项测量与看图结果（6 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 中景 | 测量 |
| 机位 | 拍摄方式 | 移动机位（稳定器/手持平移） | 测量 |
| 打光 | 软硬 | 硬光（明暗分界清楚） | 测量 |
| 打光 | 色温 | 中性（约 5000K） | 测量 |
| 调色 | 调色风格 | 自然（接近原色） | 测量 |
| 剪辑 | 剪辑手法 | 教程(屏幕录制为主)，教蒙版+倒放片头技法 | 看图 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 另有 1 处疑似贴纸（画面里一块突然变了，可能只是画面内容），需要看图确认
- 贴纸/动图 动态贴纸/GIF 2 处
- 可能的音效卡点（信号候选，待确认）：切镜 4 处
- 常驻图层 2 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：动态贴纸/GIF 12.2–15.4s、动态贴纸/GIF 12.2–15.4s

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 12.18–15.37s | 动态贴纸/GIF | x60% y27% 宽10% 高27% | 在动 | 中（跨切镜不变） | ![sticker_01](packaging/sticker_01.jpg) |
| 12.18–15.37s | 动态贴纸/GIF | x45% y36% 宽10% 高18% | 在动 | 中（跨切镜不变） | ![sticker_02](packaging/sticker_02.jpg) |
| 146.74–168.66s | 静态贴纸/图片 | x35% y9% 宽45% 高46% | 静止 | 低 | ![sticker_10](packaging/sticker_10.jpg) |
- 另有 8 处画面里突然出现的东西没算作贴纸（3D/动画/版式画面里元素本来就会出现）

- 复刻：贴纸和动图去素材库找同款

## 声音

**人声**

- 来源：TTS 配音
- 复刻：TTS 配音：剪映「文本朗读」或其他配音工具，选相近的音色和语速

**配乐**

- 节奏：108 BPM；F major；片尾ends_with_video
- 来源：待确认
- 复刻：原曲倾向现成曲库配乐：按 BPM/情绪/调性在曲库检索同类曲，或用 AI 生成相近风格的免版权曲

**音效**（35 处）

<details class="ref"><summary>全部 35 处音效</summary>

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 7.55s | [试听](sfx/sfx_01.wav) | pop | — | 切镜 |
| 30.81s | [试听](sfx/sfx_02.wav) | pop | — | — |
| 36.11s | [试听](sfx/sfx_03.wav) | pop | — | — |
| 36.23s | [试听](sfx/sfx_04.wav) | pop | — | — |
| 37.26s | [试听](sfx/sfx_05.wav) | pop | — | — |
| 42.59s | [试听](sfx/sfx_06.wav) | pop | — | — |
| 50.14s | [试听](sfx/sfx_07.wav) | pop | — | — |
| 65.91s | [试听](sfx/sfx_08.wav) | whoosh | — | 切镜 |
| 69.08s | [试听](sfx/sfx_09.wav) | pop | 静态贴纸/图片出现 | — |
| 69.71s | [试听](sfx/sfx_10.wav) | whoosh | 静态贴纸/图片出现 | — |
| 76.77s | [试听](sfx/sfx_11.wav) | whoosh | 静态贴纸/图片出现 | — |
| 94.55s | [试听](sfx/sfx_12.wav) | pop | — | — |
| 95.77s | [试听](sfx/sfx_13.wav) | pop | — | — |
| 97.30s | [试听](sfx/sfx_14.wav) | ding | — | — |
| 106.15s | [试听](sfx/sfx_15.wav) | pop | — | — |
| 107.87s | [试听](sfx/sfx_16.wav) | ding | 静态贴纸/图片出现 | — |
| 119.29s | [试听](sfx/sfx_17.wav) | pop | 静态贴纸/图片出现 | — |
| 122.81s | [试听](sfx/sfx_18.wav) | pop | — | — |
| 122.98s | [试听](sfx/sfx_19.wav) | whoosh | — | — |
| 123.28s | [试听](sfx/sfx_20.wav) | ding | — | — |
| 128.88s | [试听](sfx/sfx_21.wav) | ding | — | — |
| 129.03s | [试听](sfx/sfx_22.wav) | pop | — | — |
| 129.43s | [试听](sfx/sfx_23.wav) | ding | — | — |
| 153.51s | [试听](sfx/sfx_24.wav) | ding | — | — |
| 153.73s | [试听](sfx/sfx_25.wav) | ding | — | — |
| 154.05s | [试听](sfx/sfx_26.wav) | whoosh | — | — |
| 168.67s | [试听](sfx/sfx_27.wav) | whoosh | — | 切镜 |
| 171.07s | [试听](sfx/sfx_28.wav) | ding | — | — |
| 175.17s | [试听](sfx/sfx_29.wav) | pop | — | — |
| 175.67s | [试听](sfx/sfx_30.wav) | pop | — | — |
| 183.18s | [试听](sfx/sfx_31.wav) | pop | — | — |
| 198.48s | [试听](sfx/sfx_32.wav) | pop | — | — |
| 199.09s | [试听](sfx/sfx_33.wav) | ding | — | — |
| 240.66s | [试听](sfx/sfx_34.wav) | pop | — | — |
| 247.99s | [试听](sfx/sfx_35.wav) | pop | — | 切镜 |

</details>

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -16.0 dBFS，峰值 0.0 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 5.8dB，镜头内 5.2dB）
- 人声占 63% 时长，基频约 154.2Hz
- 人声来源：TTS 配音（TTS 配音 64%，真人录音 27%，AI 视频原生对白（随画面生成） 9%）
  - 人声和背景声跨切点连续：整条旁白是后期单独配上去的（TTS 或真人配音）
- 速度也可能是 53.8/215.3 BPM；配乐占 43% 时长（0.0–272.08s）；段落变化点 6.0s, 10.5s, 16.5s, 121.0s, 125.0s, 158.0s, 186.0s, 203.0s；16% 的切点落在节拍上（随机约 11%）
- 配乐来源：待确认（现成曲库配乐 52%，AI 生成音乐 30%，现成知名歌曲 17%）
  - 音乐是给画面垫底的配乐：普通视频的配乐大概率来自现成曲库（先验）
  - 人声是说话/旁白而不是唱歌（持续音高占比 0.10）：属于「旁白 + BGM」的普通视频形式
  - 音乐与视频同时收尾：按片长剪辑或定制过（两种来源都可能，弱证据）
  - 除了视频形式的先验和片尾形状这类弱证据，没有关于这段音乐本身的证据（没听出来源、没有平台音乐信息）：来源待确认，AI 生成的配乐在这里和曲库配乐分不开
  - 确认方法：在抖音/小红书原视频页面看音乐标签：显示歌名 → 现成曲目；显示「@作者创作的原声」→ 作者自己上传（MV 类多为 AI 歌）
  - 确认方法：用汽水音乐/QQ 音乐「听歌识曲」或 ACRCloud 识别：识别得到就是现成歌曲
- 音效来源：音效库/剪辑软件后期添加（音效库/剪辑软件后期添加 57%，AI 视频模型随画面生成（原生音频） 29%，实拍同期声 14%）
  - 3D/动画类视频的卡通音效也常由程序合成或音效库添加（例如 capsule-cinema plush 配方用程序合成）

</details>

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL 等）时，设置 REA_VLM_BASE_URL、REA_VLM_API_KEY、REA_VLM_MODEL。配好后加 --vlm 重跑）：实拍 / AI / 3D 的区分只靠信号取证，建议配置多模态模型后加 --vlm 重跑，或由 agent 看图复核
- 镜头 #2（0.8–1.1s）：3D 渲染 只有 42% 置信，次选 AI 生成视频
- 镜头 #3（1.1–1.6s）：代码/模板渲染 只有 60% 置信，次选 3D 渲染
- 镜头 #4（1.6–4.5s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #5（4.5–6.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（6.7–7.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #7（7.6–8.6s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #8（8.6–9.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #9（9.9–11.2s）：3D 渲染 只有 40% 置信，次选 AI 生成视频
- 镜头 #10（11.2–12.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #11（12.1–14.3s）：3D 渲染 只有 34% 置信，次选 AI 生成视频
- 镜头 #12（14.3–15.6s）：3D 渲染 只有 32% 置信，次选 AI 生成视频
- 镜头 #13（15.6–16.7s）：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 镜头 #14（16.7–17.7s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #15（17.7–35.3s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #16（35.3–39.5s）：代码/模板渲染 只有 45% 置信，次选 AI 生成视频
- 镜头 #17（39.5–40.9s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #18（40.9–46.2s）：代码/模板渲染 只有 58% 置信，次选 AI 生成视频
- 镜头 #19（46.2–56.6s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #20（56.6–64.3s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #21（64.3–66.0s）：代码/模板渲染 只有 35% 置信，次选 AI 生成视频
- 镜头 #21（64.3–66.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #22（66.0–66.6s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #23（66.6–79.2s）：代码/模板渲染 只有 59% 置信，次选 AI 生成视频
- 镜头 #23（66.6–79.2s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #24（79.2–80.5s）：代码/模板渲染 只有 54% 置信，次选 AI 生成视频
- 镜头 #24（79.2–80.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #25（80.5–81.1s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #26（81.1–81.6s）：代码/模板渲染 只有 58% 置信，次选 AI 生成视频
- 镜头 #26（81.1–81.6s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #27（81.6–82.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #28（82.0–88.1s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #29（88.1–100.9s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #30（100.9–105.6s）：代码/模板渲染 只有 48% 置信，次选 AI 生成视频
- 镜头 #30（100.9–105.6s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #31（105.6–120.8s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #32（120.8–122.5s）：代码/模板渲染 只有 55% 置信，次选 3D 渲染
- 镜头 #32（120.8–122.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #33（122.5–137.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #34（137.9–143.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #35（143.6–144.2s）：代码/模板渲染 只有 53% 置信，次选 AI 生成视频
- 镜头 #35（143.6–144.2s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #36（144.2–168.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #37（168.8–177.1s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #38（177.1–179.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #39（179.1–181.1s）：代码/模板渲染 只有 55% 置信，次选 AI 生成视频
- 镜头 #39（179.1–181.1s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #41（185.2–188.0s）：代码/模板渲染 只有 58% 置信，次选 AI 生成视频
- 镜头 #41（185.2–188.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #42（188.0–191.1s）：代码/模板渲染 只有 45% 置信，次选 AI 生成视频
- 镜头 #42（188.0–191.1s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #43（191.1–193.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #44（193.4–196.3s）：代码/模板渲染 只有 41% 置信，次选 AI 生成视频
- 镜头 #44（193.4–196.3s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #45（196.3–197.3s）：代码/模板渲染 只有 50% 置信，次选 AI 生成视频
- 镜头 #45（196.3–197.3s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #46（197.3–197.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #47（197.9–201.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #48（201.8–206.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #49（206.5–207.3s）：3D 渲染 只有 31% 置信，次选 AI 生成视频
- 镜头 #50（207.3–214.7s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #51（214.7–239.9s）：代码/模板渲染 只有 31% 置信，次选 AI 生成视频
- 镜头 #51（214.7–239.9s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #52（239.9–241.1s）：代码/模板渲染 只有 55% 置信，次选 AI 生成视频
- 镜头 #52（239.9–241.1s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #53（241.1–244.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #54（244.0–246.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #55（246.2–246.7s）：代码/模板渲染 只有 53% 置信，次选 3D 渲染
- 镜头 #55（246.2–246.7s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #56（246.7–248.0s）：代码/模板渲染 只有 40% 置信，次选 3D 渲染
- 镜头 #56（246.7–248.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #57（248.0–250.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #58（250.9–253.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #59（253.1–254.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #60（254.0–257.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #61（257.6–258.5s）：3D 渲染 只有 32% 置信，次选 AI 生成视频
- 镜头 #62（258.5–260.7s）：3D 渲染 只有 28% 置信，次选 AI 生成视频
- 镜头 #63（260.7–262.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #64（262.0–263.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #65（263.1–264.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #66（264.2–265.3s）：3D 渲染 只有 34% 置信，次选 AI 生成视频
- 镜头 #67（265.3–267.4s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #68（267.4–270.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #69（270.5–271.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 声音没有 AI 听过：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（52%），确认方法见「声音」
- 贴纸 / 动图 1 处需要看图确认是不是后期贴的（截图在 packaging/）：sticker_10 146.7s

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「动效科普 / 数据动画」。按下面的顺序做，每步要的细节在后面对应的小节里。另有 38% 的时长是「AI 剧情短片」，步骤里一起列了。

1. **写内容**：照分镜表的 70 个镜头逐镜写自己的画面
2. **备素材**：画面里的真实素材（实拍视频素材）要拿到原文件，清单见「要准备的素材」
3. **补提示词**：这次没开看图，生成单元里的镜头描述是空的；先让 agent 看图补写
4. **AI 生成**：17 次生成（共 115 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
5. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
6. **实拍镜头**：2 个镜头要自己拍，机位和布光见下方「拍摄」
7. **动效画面**：让 agent 出一版能改的工程，在它上面换文字和画面，不要从零写；第一版只是起点，和原片差在哪见「代码合成」
8. **配音**：原片是 TTS 配音；自己录或用 TTS 配
9. **剪辑**：按分镜表的顺序和时长剪，原片 70 个镜头、平均 3.9 秒一刀；50 处转场在「剪辑」
10. **字幕和花字**：贴纸/动图 2 处；时间和样式在「剪辑包装层」
11. **配乐**：找同速度、同情绪的曲子（来源待确认，约 108 BPM，F 大调）
12. **音效**：35 处，按「声音」里的时间点从音效库找同类的放上
13. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #4（成片 2.93s）
- 布光：侧前方主光 + 补光（标准布光），主光画面左侧偏前方，中性（约 5000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 推：镜头 #4，成片 2.93s，建议拍 4.9s

**S2**：镜头 #7（成片 1.07s）
- 布光：正面柔光（平光），主光正面，偏冷（日光/冷白 LED）
- 机位 近景 · 移动机位（稳定器/手持平移） · 拉：镜头 #7，成片 1.07s，建议拍 3.1s

器材（按测得的光线推的）：
- 主光：LED + 柔光箱从桌面一侧 45° 斜上方打
- 另一侧白卡/反光板补光
- 可选：后方加一盏轮廓灯勾边

### AI 生成

**分 17 次生成，共 115 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8、G9、G10、G11、G12、G13、G14、G15 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #2 | 0.8–1.1s | 生成 4s，剪到 0.3s | 参考图 |
| G2 | #5、#6 | 4.5–7.6s | 生成 4s，剪到 3.1s | 参考图 |
| G3 | #8–#10 | 8.6–12.1s | 生成 4s，剪到 3.4s | 参考图 |
| G4 | #11–#13 | 12.1–16.7s | 4.6s | 参考图 |
| G5 | #33 | 122.5–137.9s | 15.4s（2 次） | 参考图 |
| G6 | #34 | 137.9–143.6s | 5.7s | 参考图 |
| G7 | #36 | 144.2–168.8s | 生成 13s，剪到 12.3s（2 次） | 参考图 |
| G8 | #37 | 168.8–177.1s | 生成 9s，剪到 8.3s | 参考图 |
| G9 | #38、#43、#46、#47 | 177.1–179.1s、191.1–193.4s、197.3–201.8s | 8.8s | 参考图 |
| G10 | #48、#49 | 201.8–207.3s | 生成 6s，剪到 5.5s | 参考图 |
| G11 | #50 | 207.3–214.7s | 生成 8s，剪到 7.4s | 参考图 |
| G12 | #53、#54、#57 | 241.1–246.2s、248.0–250.9s | 生成 9s，剪到 8.1s | 参考图 |
| G13 | #58–#61 | 250.9–258.5s | 7.6s | 参考图 |
| G14 | #62–#65 | 258.5–264.2s | 5.8s | 参考图 |
| G15 | #66–#68 | 264.2–270.5s | 生成 7s，剪到 6.3s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播建议单独 TTS 再混进去，方便改文案和卡时间
- 包装层：生成镜头上的贴纸属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（34 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #2 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_002_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot002.png` |
| #5 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_005_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot005.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #8 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_008_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot008.png` |
| #9 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #10 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #11 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_011_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot011.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_013_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot013.png` |
| #33 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_033_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot033.png` |
| #34 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_034_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot034.png` |
| #36 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_036_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot036.png` |
| #37 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_037_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot037.png` |
| #38 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_038_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot038.png` |
| #43 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_043_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot043.png` |
| #46 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_046_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot046.png` |
| #47 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_047_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot047.png` |
| #48 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_048_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot048.png` |
| #49 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_049_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot049.png` |
| #50 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_050_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot050.png` |
| #53 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_053_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot053.png` |
| #54 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_054_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot054.png` |
| #57 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_057_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot057.png` |
| #58 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_058_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot058.png` |
| #59 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_059_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot059.png` |
| #60 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_060_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot060.png` |
| #61 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_061_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot061.png` |
| #62 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_062_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot062.png` |
| #63 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_063_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot063.png` |
| #64 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_064_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot064.png` |
| #65 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_065_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot065.png` |
| #66 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_066_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot066.png` |
| #67 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_067_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot067.png` |
| #68 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_068_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot068.png` |

- **#2 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧，镜头拉
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头推
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部左侧，镜头拉
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部左侧，镜头拉
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中
- **#11 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头拉
- **#13 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#33 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#34 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#36 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#37 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#38 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#43 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#46 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中
- **#47 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#48 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#49 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#50 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#53 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#54 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#57 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中，镜头推
- **#58 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#59 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#60 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#61 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#62 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#63 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#64 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#65 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#66 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#67 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#68 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧

</details>

<details><summary>G1 · 镜头 #2 · 0.3s</summary>

- 参考图：原片镜头 #2 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #5、#6 · 3.1s</summary>

- 参考图：原片镜头 #5、#6 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.233, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #8–#10 · 3.4s</summary>

- 参考图：原片镜头 #8、#9、#10 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.233, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.566, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #11–#13 · 4.6s</summary>

- 参考图：原片镜头 #11、#12、#13 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.233, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.500, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #33 · 15.4s</summary>

- 参考图：原片镜头 #33 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #34 · 5.7s</summary>

- 参考图：原片镜头 #34 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #36 · 24.6s</summary>

- 参考图：原片镜头 #36 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #37 · 8.3s</summary>

- 参考图：原片镜头 #37 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · 镜头 #38、#43、#46、#47 · 8.8s</summary>

- 参考图：原片镜头 #38、#43、#46、#47 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.933, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:04.200, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:04.833, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G10 · 镜头 #48、#49 · 5.5s</summary>

- 参考图：原片镜头 #48、#49 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:04.633, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G11 · 镜头 #50 · 7.4s</summary>

- 参考图：原片镜头 #50 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G12 · 镜头 #53、#54、#57 · 8.1s</summary>

- 参考图：原片镜头 #53、#54、#57 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.933, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:05.166, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G13 · 镜头 #58–#61 · 7.6s</summary>

- 参考图：原片镜头 #58、#59、#60、#61 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.233, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.066, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:06.699, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G14 · 镜头 #62–#65 · 5.8s</summary>

- 参考图：原片镜头 #62、#63、#64、#65 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.233, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.500, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:04.600, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G15 · 镜头 #66–#68 · 6.3s</summary>

- 参考图：原片镜头 #66、#67、#68 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.100, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.200, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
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

- 段1：镜头 #1（0.0–0.8s）
- 段2：镜头 #3（1.1–1.6s）
- 段3：镜头 #14–#32（16.7–122.5s）
- 段4：镜头 #35（143.6–144.2s）
- 段5：镜头 #39–#42（179.1–191.1s）
- 段6：镜头 #44、#45（193.4–197.3s）
- 段7：镜头 #51、#52（214.7–241.1s）
- 段8：镜头 #55、#56（246.2–248.0s）
- 段9：镜头 #69、#70（270.5–274.0s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 渐变/色块：CSS 线性/径向渐变，或几个大圆加 filter: blur() 慢速漂移；毛玻璃卡片用 backdrop-filter
- 矢量图形：SVG 图形 + interpolate()/spring() 关键帧，按画面量出位置和节奏
- 粒子/点云：Three.js 粒子系统（点按目标形状采样，形状间插值变形，加辉光后期），用 @remotion/three 逐帧渲染
- 界面/文档：HTML/CSS 按截图还原卡片和版式（圆角、阴影、字号），元素用 spring() 进场；真界面可直接录屏

粒子类镜头：每一镜粒子拼成什么形状、怎么动是复刻好坏的关键，章节牌、标注、数字等 HUD 文字用 HTML 层叠在上面，按下表逐镜做，不要所有镜头共用一个背景。

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #1 | 0.0–0.8s | 渐变/色块 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #871314 · #961416 #377092 #575065 #b28b84 · 前景 #3b6c8c #831316 #ac8986 #e5d0c5 | — |
| #3 | 1.1–1.6s | 渐变/色块 | （待看图补：画面元素拼成什么、怎么动） | 推近 1%/s | 底 #871314 · #961416 #8b4340 #6d5c56 #481614 · 前景 #1d1210 #655953 #8c6b62 #d59f9f | — |
| #14 | 16.7–17.7s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #1d1b1d · #252426 #2f2f32 #404347 #595f65 · 前景 #616162 #8e959a #dadedc #286c8e | — |
| #15 | 17.7–35.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #000204 #2c323a #424446 #1d5574 · 前景 #848a8d #4b545a #1b7299 #d1d6d4 | — |
| #16 | 35.3–39.5s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242425 · #020305 #2c2c2f #373b42 #62676b · 前景 #747576 #040304 #a1a2a3 #3b5466 | — |
| #17 | 39.5–40.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #000204 #37393c #5d6163 #0f375c · 前景 #7c8285 #3f4c54 #17719a #c6caca | — |
| #18 | 40.9–46.2s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #e4d9e0 · #fdf9fe #f7f1f6 #eae6e9 #dac8d3 · 前景 #6e7173 #9e9fa3 #355062 #060506 | — |
| #19 | 46.2–56.6s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242426 · #020104 #323437 #3f4b51 #677077 · 前景 #666669 #1a6488 #acb3b5 #741a1b | — |
| #20 | 56.6–64.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #232326 · #921316 #302b2c #1e3c48 #464b51 · 前景 #921517 #686b6e #186584 #b2b7b9 | — |
| #21 | 64.3–66.0s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、青 | — |
| #22 | 66.0–66.6s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242425 · #921316 #383032 #524a49 #173650 · 前景 #931b1a #676c6f #afb6b7 #1f6d8a | — |
| #23 | 66.6–79.2s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242426 · #901517 #332f35 #25414c #5e4b4b · 前景 #901d1c #839095 #416576 #d7ddcd | — |
| #24 | 79.2–80.5s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242425 · #383435 #716d67 #465359 #847e71 · 前景 #7d786e #8a2824 #236c8d #bdc2c4 | — |
| #25 | 80.5–81.1s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242425 · #921316 #393131 #4b5353 #143651 · 前景 #921b1b #6c6b6a #b2b9bb #1a6f95 | — |
| #26 | 81.1–81.6s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242425 · #7a756a #312e30 #404142 #143651 · 前景 #7e796f #8b2522 #226b8d #bec3c5 | — |
| #27 | 81.6–82.0s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242425 · #921316 #342d2f #173650 #504241 · 前景 #921a1a #696e72 #b6bbbd #186d95 | — |
| #28 | 82.0–88.1s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #433838 #716d65 #867f70 #193851 · 前景 #7e786f #8b2421 #1f6a8d #bac1c3 | — |
| #29 | 88.1–100.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242526 · #921316 #372e2f #4a4142 #495e6d · 前景 #901b1b #696e71 #b6b9bb #186c93 | — |
| #30 | 100.9–105.6s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242526 · #7a776b #343234 #4d3d3c #465b6a · 前景 #7d776d #8a2522 #226c8c #bac0c0 | — |
| #31 | 105.6–120.8s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #020104 #423636 #17374f #435764 · 前景 #901c1c #3d6475 #85888b #d2d4d3 | — |
| #32 | 120.8–122.5s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #262527 · #911618 #47312f #1a374d #484749 · 前景 #921a1a #6d7073 #236d8d #b7babd | — |
| #35 | 143.6–144.2s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #921316 #373134 #374f5d #123752 · 前景 #911315 #6b6f73 #1f6c8b #b7bcbd | — |
| #39 | 179.1–181.1s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #222123 · #871314 #302d2f #383f43 #12354e · 前景 #8a1214 #676a6c #216783 #acb1b2 | — |
| #40 | 181.1–185.2s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #100f10 · #390a0a #12161c #171f25 #262c2f · 前景 #2a363c #5c5c5d #97979a | — |
| #41 | 185.2–188.0s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #921316 #353033 #3d474b #49616f · 前景 #921315 #6a6f73 #1f6c8b #b8bcbd | — |
| #42 | 188.0–191.1s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #931515 #32373b #38525f #606e74 · 前景 #7d8b90 #931315 #3c6677 #cccccb | — |
| #44 | 193.4–196.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、红、青 | — |
| #45 | 196.3–197.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242425 · #921316 #312b2e #304045 #3d5968 · 前景 #921315 #6a6f72 #246e89 #b5b9b9 | — |
| #51 | 214.7–239.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、红、青 | — |
| #52 | 239.9–241.1s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #262527 · #921316 #2f3337 #456170 #40484d · 前景 #646e71 #921214 #1d6c8d #b0b7ba | — |
| #55 | 246.2–246.7s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242627 · #000204 #30373f #375461 #69747b · 前景 #5f6162 #851617 #2b6e86 #aab2b4 | — |
| #56 | 246.7–248.0s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #901515 #333133 #37515b #61747c · 前景 #931516 #3b6676 #81888d #d1d1d0 | — |
| #69 | 270.5–271.0s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #000002 #2b333b #35484e #3f6173 · 前景 #3a6373 #7f878b #811e1d #c7cdcd | — |
| #70 | 271.0–274.0s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0a0f1c · #151525 #1a1d2e #2b2e3d #4d4e58 · 前景 #f7f6f9 #74737b #a19fa6 #4f4b4f | — |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #1 | 0.0–0.8s | #7b0915 | #794551，中心 (0.40, 0.42)，半径 0.19 | #43758d #d8c2b6 | 41 | 0.04 0.08 0.82 0.97 | 顺时针转 5.1°/s、平移 (-0.2%, +1.0%)/s、粒子各自漂动 |
| scene_02 | #3 | 1.1–1.6s | #7b0815 | #95303b，中心 (0.30, 0.25)，半径 0.11 | #75675d #19130f #dbbcbc | 35 | 0.04 0.08 0.82 0.97 | 基本不动 |
| scene_03 | #14 | 16.7–17.7s | #191818 | #545e5f，中心 (0.31, 0.40)，半径 0.17 | #57686c #8d999a #d6dcd8 | 231 | 0.03 0.01 0.97 0.96 | 基本不动 |
| scene_04 | #15 | 17.7–35.3s | #191718 | #545e5f，中心 (0.36, 0.44)，半径 0.18 | #3b6a78 #808888 #cdd3cf | 298 | 0.05 0.01 0.97 0.96 | 基本不动 |
| scene_05 | #16 | 35.3–39.5s | #282d2c | #6b7474，中心 (0.25, 0.35)，半径 0.13 | #5c696d #040504 #b5b9b8 | 258 | 0.06 0.11 0.94 1.00 | 基本不动 |
| scene_06 | #17 | 39.5–40.9s | #191718 | #545e5f，中心 (0.35, 0.43)，半径 0.18 | #686e6e #20718b #bec6c4 | 277 | 0.04 0.01 0.97 0.96 | 基本不动 |
| scene_07 | #18 | 40.9–46.2s | #292c2c | #6c7676，中心 (0.30, 0.29)，半径 0.15 | #526369 #a7abaa #060706 | 198 | 0.05 0.10 0.95 1.00 | 基本不动 |
| scene_08 | #19 | 46.2–56.6s | #181717 | #50595a，中心 (0.37, 0.46)，半径 0.19 | #4c727d #632c2f #b8c1bf | 336 | 0.05 0.01 0.96 0.96 | 基本不动 |
| scene_09 | #20 | 56.6–64.3s | #191818 | #535a5b，中心 (0.36, 0.44)，半径 0.19 | #466d74 #870917 #b7bfbd | 342 | 0.05 0.04 0.95 0.96 | 基本不动 |
| scene_10 | #21 | 64.3–66.0s | #191818 | #b1b5a5，中心 (0.51, 0.21)，半径 0.18 | #d3dec9 #5b7c81 #872527 | 435 | 0.06 0.06 0.94 0.94 | 基本不动 |
| scene_11 | #22 | 66.0–66.6s | #191818 | #535a5b，中心 (0.39, 0.46)，半径 0.19 | #4b7078 #88131d #b8c0bf | 365 | 0.05 0.04 0.96 0.96 | 基本不动 |
| scene_12 | #23 | 66.6–69.8s | #191818 | #b1b5a5，中心 (0.51, 0.21)，半径 0.18 | #d4dec9 #587b80 #852326 | 427 | 0.06 0.06 0.94 0.94 | 基本不动 |
| scene_13 | #23 | 69.8–79.2s | #191818 | #896669，中心 (0.46, 0.35)，半径 0.18 | #53767d #88151e #b8c5be | 384 | 0.05 0.04 0.96 0.96 | 从上一场景变形过来 |
| scene_14 | #24 | 79.2–80.5s | #1a1819 | #7e7061，中心 (0.52, 0.32)，半径 0.25 | #6e7972 #892125 #c0c7c5 | 464 | 0.05 0.06 0.95 0.95 | 基本不动 |
| scene_15 | #25 | 80.5–81.1s | #1a1819 | #535a5b，中心 (0.39, 0.46)，半径 0.19 | #496e76 #89131d #b7bfbd | 304 | 0.05 0.04 0.95 0.96 | 基本不动 |
| scene_16 | #26 | 81.1–81.6s | #1a1819 | #7e7061，中心 (0.51, 0.30)，半径 0.25 | #697872 #882025 #bdc5c4 | 458 | 0.05 0.04 0.94 0.95 | 基本不动 |
| scene_17 | #27 | 81.6–82.0s | #1a1819 | #535a5b，中心 (0.39, 0.46)，半径 0.19 | #496f77 #89131d #b7bfbd | 300 | 0.05 0.04 0.95 0.96 | — |
| scene_18 | #28 | 82.0–88.1s | #1a1819 | #7e7061，中心 (0.52, 0.30)，半径 0.25 | #8a897e #2e6771 #881f24 | 466 | 0.05 0.06 0.94 0.94 | 基本不动 |
| scene_19 | #29 | 88.1–100.9s | #1a1819 | #535a5b，中心 (0.39, 0.46)，半径 0.19 | #88131d #466e77 #b4bdbb | 294 | 0.05 0.04 0.95 0.96 | 基本不动 |
| scene_20 | #30 | 100.9–105.6s | #191818 | #74574f，中心 (0.50, 0.34)，半径 0.29 | #6d7870 #852124 #bfc8c5 | 386 | 0.06 0.06 0.95 0.94 | 基本不动 |
| scene_21 | #31 | 105.6–120.8s | #1a1819 | #525b5c，中心 (0.41, 0.39)，半径 0.24 | #4c6e75 #8a141e #b9c1bf | 429 | 0.05 0.04 0.95 0.96 | 基本不动 |
| scene_22 | #32 | 120.8–122.5s | #191718 | #525b5c，中心 (0.41, 0.39)，半径 0.25 | #496d74 #89141e #b7bfbe | 417 | 0.05 0.04 0.95 0.94 | 基本不动 |
| scene_23 | #35 | 143.6–144.2s | #1a1818 | #535a5b，中心 (0.38, 0.47)，半径 0.19 | #4b7078 #880916 #bac1be | 394 | 0.05 0.04 0.96 0.96 | 基本不动 |
| scene_24 | #39 | 179.1–181.1s | #171616 | #4d5454，中心 (0.42, 0.52)，半径 0.21 | #4e6e74 #7e0815 #b5bcb9 | 375 | 0.05 0.04 0.95 0.96 | 基本不动 |
| scene_25 | #40 | 181.1–185.2s | #0f0d0e | #313333，中心 (0.78, 0.85)，半径 0.12 | #2a3839 #5c5f5d #b9bebe | 342 | 0.05 0.04 0.96 1.00 | 基本不动 |
| scene_26 | #41 | 185.2–188.0s | #191818 | #535a5b，中心 (0.38, 0.46)，半径 0.19 | #4c7279 #880716 #b5bdbb | 340 | 0.05 0.04 0.96 0.96 | 基本不动 |
| scene_27 | #42 | 188.0–191.1s | #191718 | #586266，中心 (0.51, 0.37)，半径 0.20 | #4b6f77 #9aabab #890715 | 423 | 0.05 0.04 0.95 0.96 | 基本不动 |
| scene_28 | #44 | 193.4–196.3s | #191718 | #715c64，中心 (0.46, 0.40)，半径 0.20 | #4b7178 #9daeae #890715 | 414 | 0.05 0.04 0.95 0.95 | 基本不动 |
| scene_29 | #45 | 196.3–197.3s | #191718 | #535a5b，中心 (0.42, 0.52)，半径 0.22 | #50747b #890715 #bbc3c0 | 387 | 0.05 0.04 0.96 0.95 | 基本不动 |
| scene_30 | #51 | 214.7–217.7s | #191818 | #535a5b，中心 (0.38, 0.52)，半径 0.23 | #5b7476 #870715 #bac4c2 | 368 | 0.05 0.04 0.95 0.96 | 基本不动 |
| scene_31 | #51 | 217.7–222.7s | #191818 | #696252，中心 (0.51, 0.31)，半径 0.25 | #77665b #327380 #b1bebc | 517 | 0.05 0.06 0.94 0.95 | 从上一场景变形过来 |
| scene_32 | #51 | 222.7–227.2s | #191718 | #535a5a，中心 (0.39, 0.51)，半径 0.21 | #4f7177 #870715 #b2bdba | 413 | 0.05 0.04 0.95 0.96 | 从上一场景变形过来 |
| scene_33 | #51 | 227.2–239.9s | #1a1819 | #686252，中心 (0.52, 0.34)，半径 0.26 | #68726a #b4c0be #820714 | 496 | 0.05 0.06 0.93 0.95 | 从上一场景变形过来 |
| scene_34 | #52 | 239.9–241.1s | #191818 | #535a5b，中心 (0.37, 0.51)，半径 0.21 | #4f7279 #870815 #b4bebd | 401 | 0.05 0.04 0.95 0.96 | 基本不动 |
| scene_35 | #55 | 246.2–246.7s | #191818 | #4f5555，中心 (0.41, 0.56)，半径 0.26 | #52757b #880a17 #c1cbc5 | 366 | 0.05 0.05 0.95 0.94 | — |
| scene_36 | #56 | 246.7–248.0s | #191818 | #4e5556，中心 (0.42, 0.47)，半径 0.30 | #4e7076 #880b18 #bbc4c1 | 428 | 0.05 0.04 0.96 0.95 | 基本不动 |
| scene_37 | #69 | 270.5–271.0s | #191718 | #4e5555，中心 (0.40, 0.63)，半径 0.22 | #4e7379 #bdc6c3 #7c171f | 334 | 0.05 0.03 0.96 0.95 | 基本不动 |
| scene_38 | #70 | 271.0–274.0s | #0d1019 | #7b7c83，中心 (0.36, 0.50)，半径 0.10 | #f8f9f9 #a3a8ad #625a5c | 51 | 0.26 0.16 0.72 0.90 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #1 0.0–0.8s · 2 个</summary>

![#1 0.0–0.8s](shots/shot_001_strip.jpg)

- 背景 #871314；其他主色 #961416 #377092 #575065 #b28b84；前景（画上去的那层）#3b6c8c #831316 #ac8986 #e5d0c5
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#1 0.0–0.8s](shots/shot_001_elements.jpg)

- [截图 L1](shots/shot_001_ly_01.jpg) [截图 L2](shots/shot_001_ly_02.jpg) · 持续运动层：8% 的画面整镜都在动（x 0%–84%，y 0%–60%），如漂移的渐变、粒子流、辉光呼吸
1. 0.07–0.67s · 中（x 0%–100%，y 0%–100%） · 出现，先快后慢 · #921214 · [截图](shots/shot_001_el_01.jpg)
2. 0.53–0.67s · 中（x 27%–84%，y 44%–64%） · 变化，瞬间 · #593e4e · [截图](shots/shot_001_el_02.jpg)

</details>

<details class="ref"><summary>动效 #3 1.1–1.6s · 1 个</summary>

![#3 1.1–1.6s](shots/shot_003_strip.jpg)

- 背景 #871314；其他主色 #961416 #8b4340 #6d5c56 #481614；前景（画上去的那层）#1d1210 #655953 #8c6b62 #d59f9f
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#3 1.1–1.6s](shots/shot_003_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 1%–23%，y 12%–17% · #ca7b7d · [截图](shots/shot_003_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 1%–27%，y 18%–24% · #d38c8a · [截图](shots/shot_003_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 16%–22%，y 38%–50% · #867a65 · [截图](shots/shot_003_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 29%–60%，y 38%–62% · #0b100c · [截图](shots/shot_003_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 23%–27%，y 45%–53% · #221817 · [截图](shots/shot_003_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 24%–27%，y 54%–62% · #130e0d · [截图](shots/shot_003_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 42%–58%，y 93%–100% · #7d6f70 · [截图](shots/shot_003_st_07.jpg)
- [截图 L1](shots/shot_003_ly_01.jpg) [截图 L2](shots/shot_003_ly_02.jpg) · 持续运动层：3% 的画面整镜都在动（x 0%–82%，y 0%–60%），如漂移的渐变、粒子流、辉光呼吸
1. 1.17–1.50s · 中（x 18%–84%，y 36%–64%） · 变化，向右移动，匀速 · #663f3c · [截图](shots/shot_003_el_01.jpg)

</details>

<details class="ref"><summary>动效 #14 16.7–17.7s（闪亮切入：切进来时整幅画面先变亮，0.0s 内回落） · 3 个</summary>

![#14 16.7–17.7s（闪亮切入：切进来时整幅画面先变亮，0.0s 内回落）](shots/shot_014_strip.jpg)

- 背景 #1d1b1d；其他主色 #252426 #2f2f32 #404347 #595f65；前景（画上去的那层）#616162 #8e959a #dadedc #286c8e
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#14 16.7–17.7s（闪亮切入：切进来时整幅画面先变亮，0.0s 内回落）](shots/shot_014_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #727985 · [截图](shots/shot_014_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 45%–52%，y 0%–3% · #555353 · [截图](shots/shot_014_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 78%–99%，y 0%–6% · #515f61 · [截图](shots/shot_014_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 85%–97%，y 5%–32% · #494749 · [截图](shots/shot_014_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 81%–84%，y 17%–25% · #393739 · [截图](shots/shot_014_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 81%–93%，y 57%–60% · #585858 · [截图](shots/shot_014_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 72%–100%，y 86%–98% · #828083 · [截图](shots/shot_014_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 44%–56%，y 94%–99% · #8e8b8b · [截图](shots/shot_014_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 16.77–16.83s · 下左（x 2%–18%，y 60%–84%） · 变化，瞬间 · #343234 · [截图](shots/shot_014_el_01.jpg)
2. 16.83–16.97s · 下左（x 13%–44%，y 92%–96%） · 变化，瞬间 · #252224 · [截图](shots/shot_014_el_02.jpg)
3. 17.17–17.50s · 下左（x 7%–40%，y 80%–84%） · 出现，向左移入，先快后慢 · #0f2b50 · [截图](shots/shot_014_el_03.jpg)

</details>

<details class="ref"><summary>动效 #15 17.7–35.3s · 7 个</summary>

![#15 17.7–35.3s](shots/shot_015_strip.jpg)

- 背景 #252426；其他主色 #000204 #2c323a #424446 #1d5574；前景（画上去的那层）#848a8d #4b545a #1b7299 #d1d6d4
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#15 17.7–35.3s](shots/shot_015_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #737983 · [截图](shots/shot_015_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 45%–52%，y 0%–3% · #565254 · [截图](shots/shot_015_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 93%–99%，y 0%–3% · #34a4aa · [截图](shots/shot_015_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 32%–80%，y 2%–51% · #000000 · [截图](shots/shot_015_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 72%–100%，y 88%–98% · #817e7f · [截图](shots/shot_015_st_05.jpg)
1. 17.80–17.87s · 上右（x 80%–98%，y 0%–48%） · 变化，瞬间 · #323335 · [截图](shots/shot_015_el_01.jpg)
2. 17.80–17.87s · 中（x 31%–38%，y 52%–56%） · 出现，瞬间 · #313c3f · [截图](shots/shot_015_el_02.jpg)
3. 17.80–17.87s · 下（x 0%–100%，y 56%–88%） · 变化，瞬间 · #2c5162 · [截图](shots/shot_015_el_03.jpg)
4. 27.73–29.53s · 中右（x 51%–89%，y 56%–72%） · 变化，向右展开（描线/生长/擦除），先快后慢 · #353335 · [截图](shots/shot_015_el_04.jpg)
5. 32.47–32.53s · 中右（x 71%–73%，y 60%–72%） · 出现，瞬间 · #333133 · [截图](shots/shot_015_el_05.jpg)
6. 33.40–33.47s · 下（x 42%–58%，y 92%–100%） · 变化，瞬间 · #5f5b5d · [截图](shots/shot_015_el_06.jpg)
7. 34.60–35.13s · 下（x 4%–100%，y 76%–88%） · 变化，向左移动，缓入缓出 · #2c516f · [截图](shots/shot_015_el_07.jpg)

</details>

<details class="ref"><summary>动效 #16 35.3–39.5s · 1 个</summary>

![#16 35.3–39.5s](shots/shot_016_strip.jpg)

- 背景 #242425；其他主色 #020305 #2c2c2f #373b42 #62676b；前景（画上去的那层）#747576 #040304 #a1a2a3 #3b5466
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#16 35.3–39.5s](shots/shot_016_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 83%–97%，y 0%–6% · #3a5051 · [截图](shots/shot_016_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–84%，y 6%–63% · #4c575d · [截图](shots/shot_016_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 63%–72%，y 57%–63% · #7c7a7d · [截图](shots/shot_016_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 73%–82%，y 57%–63% · #807f82 · [截图](shots/shot_016_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 52%–61%，y 68%–74% · #7d7b79 · [截图](shots/shot_016_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 63%–72%，y 68%–74% · #848082 · [截图](shots/shot_016_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 7%–100%，y 78%–100% · #365972 · [截图](shots/shot_016_st_07.jpg)
- S8. 整镜不动：横线 · x 0%–42%，y 96%–100% · #73706f · [截图](shots/shot_016_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 44%–100%，y 76%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 38.50–38.57s · 下（x 44%–56%，y 92%–96%） · 消失，瞬间 · #131010 · [截图](shots/shot_016_el_01.jpg)

</details>

<details class="ref"><summary>动效 #17 39.5–40.9s · 1 个</summary>

![#17 39.5–40.9s](shots/shot_017_strip.jpg)

- 背景 #252426；其他主色 #000204 #37393c #5d6163 #0f375c；前景（画上去的那层）#7c8285 #3f4c54 #17719a #c6caca
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#17 39.5–40.9s](shots/shot_017_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–31%，y 0%–60% · #737a86 · [截图](shots/shot_017_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 78%–99%，y 0%–6% · #4f5e61 · [截图](shots/shot_017_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 32%–80%，y 2%–51% · #000000 · [截图](shots/shot_017_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 85%–97%，y 5%–34% · #464445 · [截图](shots/shot_017_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 75%–81%，y 52%–56% · #514f51 · [截图](shots/shot_017_st_05.jpg)
- S6. 整镜不动：横线 · x 81%–96%，y 57%–60% · #57575c · [截图](shots/shot_017_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 6%–100%，y 64%–98% · #197283 · [截图](shots/shot_017_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 0%–6%，y 79%–87% · #3b393b · [截图](shots/shot_017_st_08.jpg)
1. 40.83–40.90s · 下（x 40%–60%，y 92%–100%） · 变化，瞬间 · #5b5759 · [截图](shots/shot_017_el_01.jpg)

</details>

<details class="ref"><summary>动效 #18 40.9–46.2s · 1 个</summary>

![#18 40.9–46.2s](shots/shot_018_strip.jpg)

- 背景 #e4d9e0；其他主色 #fdf9fe #f7f1f6 #eae6e9 #dac8d3；前景（画上去的那层）#6e7173 #9e9fa3 #355062 #060506
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#18 40.9–46.2s](shots/shot_018_elements.jpg)

1. 40.93–46.13s · 下右（x 93%–100%，y 76%–84%） · 消失，缓入缓出 · #2b3039 · [截图](shots/shot_018_el_01.jpg)

</details>

<details class="ref"><summary>动效 #19 46.2–56.6s（闪亮切入：切进来时整幅画面先变亮，0.0s 内回落） · 3 个</summary>

![#19 46.2–56.6s（闪亮切入：切进来时整幅画面先变亮，0.0s 内回落）](shots/shot_019_strip.jpg)

- 背景 #242426；其他主色 #020104 #323437 #3f4b51 #677077；前景（画上去的那层）#666669 #1a6488 #acb3b5 #741a1b
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#19 46.2–56.6s（闪亮切入：切进来时整幅画面先变亮，0.0s 内回落）](shots/shot_019_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–36% · #7c8695 · [截图](shots/shot_019_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 78%–99%，y 0%–6% · #505e61 · [截图](shots/shot_019_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 32%–80%，y 2%–51% · #000000 · [截图](shots/shot_019_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 85%–97%，y 5%–34% · #464446 · [截图](shots/shot_019_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 42%–71%，y 24%–32% · #7b1216 · [截图](shots/shot_019_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 0%–11%，y 44%–60% · #0f3c5d · [截图](shots/shot_019_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–6%，y 75%–90% · #3f3d3f · [截图](shots/shot_019_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 70%–100%，y 88%–98% · #7d7e80 · [截图](shots/shot_019_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 48.90–48.97s · 下（x 4%–100%，y 72%–76%） · 消失，瞬间 · #504e50 · [截图](shots/shot_019_el_01.jpg)
2. 55.23–55.30s · 上（x 40%–73%，y 20%–36%） · 变化，瞬间 · #000000 · [截图](shots/shot_019_el_02.jpg)
3. 55.23–55.97s · 下（x 7%–100%，y 56%–88%） · 变化，向下移动，缓入缓出 · #1a373f · [截图](shots/shot_019_el_03.jpg)

</details>

<details class="ref"><summary>动效 #20 56.6–64.3s · 5 个</summary>

![#20 56.6–64.3s](shots/shot_020_strip.jpg)

- 背景 #232326；其他主色 #921316 #302b2c #1e3c48 #464b51；前景（画上去的那层）#921517 #686b6e #186584 #b2b7b9
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#20 56.6–64.3s](shots/shot_020_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #6f7780 · [截图](shots/shot_020_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 45%–52%，y 0%–3% · #565253 · [截图](shots/shot_020_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 89%–99%，y 0%–3% · #526e70 · [截图](shots/shot_020_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 36%–80%，y 8%–48% · #971114 · [截图](shots/shot_020_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 81%–93%，y 57%–60% · #58575c · [截图](shots/shot_020_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 0%–6%，y 75%–83% · #3a383a · [截图](shots/shot_020_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 89%–96%，y 88%–98% · #7a7678 · [截图](shots/shot_020_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 80%–87%，y 92%–98% · #908e8e · [截图](shots/shot_020_st_08.jpg)
- 持续运动层：2% 的画面整镜都在动（x 27%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 56.63–62.43s · 上（x 33%–100%，y 0%–56%） · 变化，向右展开（描线/生长/擦除），缓入缓出 · #343234 · [截图](shots/shot_020_el_01.jpg)
2. 62.17–62.23s · 下（x 4%–87%，y 80%–92%） · 变化，瞬间 · #1d3951 · [截图](shots/shot_020_el_02.jpg)
3. 62.63–62.77s · 下（x 2%–100%，y 72%–88%） · 变化，向右移动，瞬间 · #0c374a · [截图](shots/shot_020_el_03.jpg)
4. 63.03–63.10s · 下（x 9%–87%，y 76%–80%） · 变化，瞬间 · #57282c · [截图](shots/shot_020_el_04.jpg)
5. 64.03–64.10s · 下（x 44%–56%，y 92%–100%） · 消失，瞬间 · #413e3d · [截图](shots/shot_020_el_05.jpg)

</details>

<details class="ref"><summary>动效 #21 64.3–66.0s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #22 66.0–66.6s · 2 个</summary>

![#22 66.0–66.6s](shots/shot_022_strip.jpg)

- 背景 #242425；其他主色 #921316 #383032 #524a49 #173650；前景（画上去的那层）#931b1a #676c6f #afb6b7 #1f6d8a
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#22 66.0–66.6s](shots/shot_022_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–68% · #717881 · [截图](shots/shot_022_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 78%–99%，y 0%–9% · #4e4e51 · [截图](shots/shot_022_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 32%–87%，y 8%–56% · #971114 · [截图](shots/shot_022_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 81%–93%，y 10%–40% · #4f4d4f · [截图](shots/shot_022_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 95%–100%，y 13%–22% · #20565b · [截图](shots/shot_022_st_05.jpg)
- S6. 整镜不动：横线 · x 81%–96%，y 57%–60% · #58575c · [截图](shots/shot_022_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 6%–100%，y 70%–98% · #1a656e · [截图](shots/shot_022_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 41%–60%，y 94%–99% · #8b8789 · [截图](shots/shot_022_st_08.jpg)
1. 66.07–66.13s · 上（x 33%–80%，y 4%–52%） · 变化，瞬间 · #5d1c1e · [截图](shots/shot_022_el_01.jpg)
2. 66.07–66.13s · 下（x 9%–100%，y 72%–84%） · 变化，瞬间 · #2d2c2d · [截图](shots/shot_022_el_02.jpg)

</details>

<details class="ref"><summary>动效 #23 66.6–79.2s · 9 个</summary>

![#23 66.6–79.2s](shots/shot_023_strip.jpg)

- 背景 #242426；其他主色 #901517 #332f35 #25414c #5e4b4b；前景（画上去的那层）#901d1c #839095 #416576 #d7ddcd
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#23 66.6–79.2s](shots/shot_023_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #737984 · [截图](shots/shot_023_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 45%–52%，y 0%–3% · #565254 · [截图](shots/shot_023_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 78%–84%，y 0%–3% · #4f4d51 · [截图](shots/shot_023_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 51%–62%，y 24%–32% · #811d22 · [截图](shots/shot_023_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 75%–81%，y 52%–56% · #514f51 · [截图](shots/shot_023_st_05.jpg)
- S6. 整镜不动：横线 · x 81%–96%，y 57%–60% · #58575b · [截图](shots/shot_023_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 11%–25%，y 88%–92% · #163053 · [截图](shots/shot_023_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 68%–99%，y 88%–98% · #7a7c7f · [截图](shots/shot_023_st_08.jpg)
1. 68.73–68.80s · 中右（x 82%–100%，y 20%–56%） · 消失，瞬间 · #3f3d3f · [截图](shots/shot_023_el_01.jpg)
2. 69.73–69.80s · 上（x 33%–80%，y 4%–52%） · 变化，瞬间 · #961214 · [截图](shots/shot_023_el_02.jpg)
3. 69.80–79.13s · 中右（x 91%–100%，y 48%–56%） · 出现，向下移入，缓入缓出 · #454345 · [截图](shots/shot_023_el_03.jpg)
4. 76.60–76.67s · 上（x 40%–73%，y 12%–44%） · 变化，瞬间 · #951214 · [截图](shots/shot_023_el_04.jpg)
5. 77.33–77.40s · 上右（x 40%–100%，y 12%–52%） · 变化，瞬间 · #262426 · [截图](shots/shot_023_el_05.jpg)
6. 77.33–78.87s · 中左（x 18%–29%，y 44%–64%） · 变化，先快后慢 · #3a383a · [截图](shots/shot_023_el_06.jpg)
7. 77.40–77.60s · 下（x 40%–60%，y 92%–100%） · 变化，缓入缓出 · #262324 · [截图](shots/shot_023_el_07.jpg)
8. 78.60–79.20s · 下（x 9%–100%，y 56%–88%） · 变化，向上展开（描线/生长/擦除），缓入缓出 · #153e52 · [截图](shots/shot_023_el_08.jpg)
9. 79.13–79.20s · 上右（x 80%–98%，y 0%–36%） · 变化，瞬间 · #3a3839 · [截图](shots/shot_023_el_09.jpg)

</details>

<details class="ref"><summary>动效 #24 79.2–80.5s · 3 个</summary>

![#24 79.2–80.5s](shots/shot_024_strip.jpg)

- 背景 #242425；其他主色 #383435 #716d67 #465359 #847e71；前景（画上去的那层）#7d786e #8a2824 #236c8d #bdc2c4
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#24 79.2–80.5s](shots/shot_024_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #727882 · [截图](shots/shot_024_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 45%–52%，y 0%–3% · #565254 · [截图](shots/shot_024_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 78%–84%，y 0%–3% · #4f4d51 · [截图](shots/shot_024_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 32%–81%，y 2%–56% · #8a7d6c · [截图](shots/shot_024_st_04.jpg)
- S5. 整镜不动：横线 · x 81%–96%，y 57%–60% · #58585c · [截图](shots/shot_024_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 6%–100%，y 70%–98% · #1b666e · [截图](shots/shot_024_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–6%，y 71%–77% · #454345 · [截图](shots/shot_024_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 0%–6%，y 83%–86% · #444242 · [截图](shots/shot_024_st_08.jpg)
- [截图 L1](shots/shot_024_ly_01.jpg) [截图 L2](shots/shot_024_ly_02.jpg) · 持续运动层：5% 的画面整镜都在动（x 9%–100%，y 4%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 79.30–79.37s · 下（x 42%–58%，y 92%–100%） · 出现，瞬间 · #4c494a · [截图](shots/shot_024_el_01.jpg)
2. 80.23–80.30s · 上右（x 78%–98%，y 0%–36%） · 变化，瞬间 · #262426 · [截图](shots/shot_024_el_02.jpg)
3. 80.23–80.30s · 下（x 9%–76%，y 72%–80%） · 变化，瞬间 · #484c4e · [截图](shots/shot_024_el_03.jpg)

</details>

<details class="ref"><summary>动效 #25 80.5–81.1s · 2 个</summary>

![#25 80.5–81.1s](shots/shot_025_strip.jpg)

- 背景 #242425；其他主色 #921316 #393131 #4b5353 #143651；前景（画上去的那层）#921b1b #6c6b6a #b2b9bb #1a6f95
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#25 80.5–81.1s](shots/shot_025_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–68% · #727882 · [截图](shots/shot_025_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 45%–52%，y 0%–3% · #565254 · [截图](shots/shot_025_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 78%–99%，y 0%–12% · #4e4e51 · [截图](shots/shot_025_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 32%–81%，y 8%–56% · #971114 · [截图](shots/shot_025_st_04.jpg)
- S5. 整镜不动：横线 · x 81%–96%，y 57%–60% · #58585c · [截图](shots/shot_025_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 6%–100%，y 70%–98% · #1b666e · [截图](shots/shot_025_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–6%，y 71%–77% · #454345 · [截图](shots/shot_025_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 42%–58%，y 94%–99% · #918d8f · [截图](shots/shot_025_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 80.57–80.63s · 上（x 33%–80%，y 4%–52%） · 变化，瞬间 · #5a1d1e · [截图](shots/shot_025_el_01.jpg)
2. 80.57–80.63s · 下（x 11%–100%，y 68%–80%） · 变化，瞬间 · #2d2c2d · [截图](shots/shot_025_el_02.jpg)

</details>

<details class="ref"><summary>动效 #26 81.1–81.6s · 1 个</summary>

![#26 81.1–81.6s](shots/shot_026_strip.jpg)

- 背景 #242425；其他主色 #7a756a #312e30 #404142 #143651；前景（画上去的那层）#7e796f #8b2522 #226b8d #bec3c5
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#26 81.1–81.6s](shots/shot_026_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #727882 · [截图](shots/shot_026_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 78%–99%，y 0%–12% · #4e4e51 · [截图](shots/shot_026_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 32%–81%，y 4%–56% · #8a7e6c · [截图](shots/shot_026_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 14%–30%，y 56%–60% · #59585a · [截图](shots/shot_026_st_04.jpg)
- S5. 整镜不动：横线 · x 81%–96%，y 57%–60% · #58585c · [截图](shots/shot_026_st_05.jpg)
- S6. 整镜不动：横线 · x 6%–89%，y 70%–88% · #554738 · [截图](shots/shot_026_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–6%，y 71%–77% · #454345 · [截图](shots/shot_026_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 13%–100%，y 76%–98% · #704d65 · [截图](shots/shot_026_st_08.jpg)
1. 81.60–81.67s · 下（x 42%–58%，y 92%–100%） · 消失，瞬间 · #4c494a · [截图](shots/shot_026_el_01.jpg)

</details>

<details class="ref"><summary>动效 #27 81.6–82.0s · 1 个</summary>

![#27 81.6–82.0s](shots/shot_027_strip.jpg)

- 背景 #242425；其他主色 #921316 #342d2f #173650 #504241；前景（画上去的那层）#921a1a #696e72 #b6bbbd #186d95
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#27 81.6–82.0s](shots/shot_027_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 45%–52%，y 0%–3% · #565254 · [截图](shots/shot_027_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 78%–99%，y 0%–12% · #4e4e51 · [截图](shots/shot_027_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 32%–81%，y 2%–56% · #971114 · [截图](shots/shot_027_st_03.jpg)
- S4. 整镜不动：横线 · x 81%–96%，y 57%–60% · #58585c · [截图](shots/shot_027_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 0%–6%，y 71%–77% · #454345 · [截图](shots/shot_027_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 0%–6%，y 83%–86% · #444242 · [截图](shots/shot_027_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–6%，y 87%–90% · #424042 · [截图](shots/shot_027_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 0%–6%，y 91%–94% · #403f3e · [截图](shots/shot_027_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 81.70–81.77s · 下（x 38%–62%，y 92%–100%） · 出现，瞬间 · #4e4b4c · [截图](shots/shot_027_el_01.jpg)

</details>

<details class="ref"><summary>动效 #28 82.0–88.1s · 4 个</summary>

![#28 82.0–88.1s](shots/shot_028_strip.jpg)

- 背景 #252426；其他主色 #433838 #716d65 #867f70 #193851；前景（画上去的那层）#7e786f #8b2421 #1f6a8d #bac1c3
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#28 82.0–88.1s](shots/shot_028_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #727883 · [截图](shots/shot_028_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 45%–52%，y 0%–3% · #565254 · [截图](shots/shot_028_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 32%–81%，y 2%–56% · #8a7e6c · [截图](shots/shot_028_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 18%–24%，y 57%–60% · #62615c · [截图](shots/shot_028_st_04.jpg)
- S5. 整镜不动：横线 · x 81%–96%，y 57%–60% · #57585c · [截图](shots/shot_028_st_05.jpg)
- S6. 整镜不动：横线 · x 13%–89%，y 70%–75% · #4e322d · [截图](shots/shot_028_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–6%，y 71%–77% · #454345 · [截图](shots/shot_028_st_07.jpg)
- S8. 整镜不动：横线 · x 11%–100%，y 84%–98% · #357396 · [截图](shots/shot_028_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 82.10–82.17s · 中左（x 11%–13%，y 60%–72%） · 消失，瞬间 · #363436 · [截图](shots/shot_028_el_01.jpg)
2. 83.57–83.63s · 上右（x 80%–96%，y 0%–8%） · 变化，瞬间 · #2f2d2e · [截图](shots/shot_028_el_02.jpg)
3. 83.57–83.63s · 下（x 11%–87%，y 56%–84%） · 变化，瞬间 · #274244 · [截图](shots/shot_028_el_03.jpg)
4. 87.57–87.63s · 下（x 40%–60%，y 92%–100%） · 变化，瞬间 · #535051 · [截图](shots/shot_028_el_04.jpg)

</details>

<details class="ref"><summary>动效 #29 88.1–100.9s · 7 个</summary>

![#29 88.1–100.9s](shots/shot_029_strip.jpg)

- 背景 #242526；其他主色 #921316 #372e2f #4a4142 #495e6d；前景（画上去的那层）#901b1b #696e71 #b6b9bb #186c93
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#29 88.1–100.9s](shots/shot_029_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–31%，y 0%–60% · #737984 · [截图](shots/shot_029_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 45%–52%，y 0%–3% · #565252 · [截图](shots/shot_029_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 91%–97%，y 0%–3% · #5e8d92 · [截图](shots/shot_029_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 33%–81%，y 8%–56% · #971114 · [截图](shots/shot_029_st_04.jpg)
- S5. 整镜不动：横线 · x 81%–96%，y 57%–60% · #58575b · [截图](shots/shot_029_st_05.jpg)
- S6. 整镜不动：横线 · x 6%–100%，y 80%–98% · #217394 · [截图](shots/shot_029_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–6%，y 83%–86% · #434142 · [截图](shots/shot_029_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 0%–6%，y 87%–90% · #424042 · [截图](shots/shot_029_st_08.jpg)
1. 89.80–89.87s · 下（x 40%–60%，y 92%–100%） · 消失，瞬间 · #4e4a4c · [截图](shots/shot_029_el_01.jpg)
2. 91.87–91.93s · 上（x 33%–80%，y 4%–52%） · 变化，瞬间 · #5a1d1d · [截图](shots/shot_029_el_02.jpg)
3. 91.87–91.93s · 下（x 13%–87%，y 80%–84%） · 变化，瞬间 · #0b3b42 · [截图](shots/shot_029_el_03.jpg)
4. 95.73–95.80s · 下（x 0%–89%，y 64%–84%） · 变化，瞬间 · #292628 · [截图](shots/shot_029_el_04.jpg)
5. 96.60–96.67s · 下（x 42%–58%，y 92%–100%） · 消失，瞬间 · #444142 · [截图](shots/shot_029_el_05.jpg)
6. 99.20–99.27s · 上右（x 80%–100%，y 8%–44%） · 出现，瞬间 · #404042 · [截图](shots/shot_029_el_06.jpg)
7. 99.27–99.33s · 中右（x 82%–100%，y 48%–56%） · 出现，瞬间 · #3a383a · [截图](shots/shot_029_el_07.jpg)

</details>

<details class="ref"><summary>动效 #30 100.9–105.6s · 4 个</summary>

![#30 100.9–105.6s](shots/shot_030_strip.jpg)

- 背景 #242526；其他主色 #7a776b #343234 #4d3d3c #465b6a；前景（画上去的那层）#7d776d #8a2522 #226c8c #bac0c0
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#30 100.9–105.6s](shots/shot_030_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–31%，y 0%–60% · #727883 · [截图](shots/shot_030_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 78%–99%，y 0%–45% · #545557 · [截图](shots/shot_030_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 32%–100%，y 2%–56% · #8d806d · [截图](shots/shot_030_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 51%–62%，y 24%–32% · #971114 · [截图](shots/shot_030_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 95%–99%，y 28%–46% · #4c4a4c · [截图](shots/shot_030_st_05.jpg)
- S6. 整镜不动：横线 · x 81%–96%，y 57%–60% · #58585c · [截图](shots/shot_030_st_06.jpg)
- S7. 整镜不动：横线 · x 13%–89%，y 66%–71% · #9b483a · [截图](shots/shot_030_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 6%–100%，y 72%–98% · #6f4e67 · [截图](shots/shot_030_st_08.jpg)
- 持续运动层：2% 的画面整镜都在动（x 40%–100%，y 16%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 101.13–101.20s · 上左（x 31%–33%，y 8%–56%） · 变化，瞬间 · #262426 · [截图](shots/shot_030_el_01.jpg)
2. 101.20–101.67s · 上（x 42%–71%，y 24%–32%） · 变化，向右移动，先快后慢 · #971114 · [截图](shots/shot_030_el_02.jpg)
3. 103.67–103.73s · 上（x 42%–71%，y 16%–40%） · 变化，瞬间 · #7a7468 · [截图](shots/shot_030_el_03.jpg)
4. 105.53–105.60s · 下（x 44%–56%，y 92%–100%） · 消失，瞬间 · #403c3e · [截图](shots/shot_030_el_04.jpg)

</details>

<details class="ref"><summary>动效 #31 105.6–120.8s · 3 个</summary>

![#31 105.6–120.8s](shots/shot_031_strip.jpg)

- 背景 #252426；其他主色 #020104 #423636 #17374f #435764；前景（画上去的那层）#901c1c #3d6475 #85888b #d2d4d3
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#31 105.6–120.8s](shots/shot_031_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #727883 · [截图](shots/shot_031_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 78%–99%，y 0%–6% · #505f61 · [截图](shots/shot_031_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 85%–97%，y 5%–34% · #464446 · [截图](shots/shot_031_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 75%–81%，y 52%–56% · #514f51 · [截图](shots/shot_031_st_04.jpg)
- S5. 整镜不动：横线 · x 81%–96%，y 57%–60% · #57585b · [截图](shots/shot_031_st_05.jpg)
- S6. 整镜不动：横线 · x 31%–89%，y 66%–71% · #8f4438 · [截图](shots/shot_031_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 11%–16%，y 72%–92% · #1e6873 · [截图](shots/shot_031_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 31%–100%，y 72%–98% · #705068 · [截图](shots/shot_031_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 111.03–119.03s · 下左（x 18%–24%，y 56%–100%） · 变化，向下移动，先快后慢 · #262628 · [截图](shots/shot_031_el_01.jpg)
2. 114.43–118.97s · 下左（x 24%–31%，y 56%–100%） · 变化，向右展开（描线/生长/擦除），先快后慢 · #262426 · [截图](shots/shot_031_el_02.jpg)
3. 120.63–120.77s · 上（x 33%–80%，y 4%–52%） · 变化，瞬间 · #807267 · [截图](shots/shot_031_el_03.jpg)

</details>

<details class="ref"><summary>动效 #32 120.8–122.5s · 3 个</summary>

![#32 120.8–122.5s](shots/shot_032_strip.jpg)

- 背景 #262527；其他主色 #911618 #47312f #1a374d #484749；前景（画上去的那层）#921a1a #6d7073 #236d8d #b7babd
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#32 120.8–122.5s](shots/shot_032_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #727883 · [截图](shots/shot_032_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 78%–97%，y 0%–6% · #516062 · [截图](shots/shot_032_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 85%–97%，y 5%–34% · #464446 · [截图](shots/shot_032_st_03.jpg)
- S4. 整镜不动：横线 · x 81%–96%，y 57%–60% · #58585c · [截图](shots/shot_032_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 6%–13%，y 66%–92% · #4f5b6a · [截图](shots/shot_032_st_05.jpg)
- S6. 整镜不动：横线 · x 42%–89%，y 66%–71% · #8e4436 · [截图](shots/shot_032_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 40%–100%，y 76%–98% · #79666b · [截图](shots/shot_032_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 18%–22%，y 80%–92% · #18638b · [截图](shots/shot_032_st_08.jpg)
- [截图 L1](shots/shot_032_ly_01.jpg) [截图 L2](shots/shot_032_ly_02.jpg) · 持续运动层：4% 的画面整镜都在动（x 42%–100%，y 24%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 120.90–122.17s · 下左（x 11%–42%，y 56%–100%） · 变化，向右展开（描线/生长/擦除），匀速 · #363437 · [截图](shots/shot_032_el_01.jpg)
2. 121.43–121.70s · 上（x 33%–80%，y 4%–52%） · 变化，缓入缓出 · #6c2828 · [截图](shots/shot_032_el_02.jpg)
3. 122.10–122.17s · 上（x 40%–73%，y 20%–36%） · 变化，瞬间 · #971114 · [截图](shots/shot_032_el_03.jpg)

</details>

<details class="ref"><summary>动效 #35 143.6–144.2s · 2 个</summary>

![#35 143.6–144.2s](shots/shot_035_strip.jpg)

- 背景 #252426；其他主色 #921316 #373134 #374f5d #123752；前景（画上去的那层）#911315 #6b6f73 #1f6c8b #b7bcbd
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#35 143.6–144.2s](shots/shot_035_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #717881 · [截图](shots/shot_035_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 78%–99%，y 0%–9% · #4e4e51 · [截图](shots/shot_035_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 32%–87%，y 8%–56% · #971114 · [截图](shots/shot_035_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 81%–93%，y 10%–40% · #4f4e50 · [截图](shots/shot_035_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 95%–100%，y 13%–22% · #1f5659 · [截图](shots/shot_035_st_05.jpg)
- S6. 整镜不动：横线 · x 81%–96%，y 57%–60% · #57575b · [截图](shots/shot_035_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–100%，y 66%–98% · #64596b · [截图](shots/shot_035_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 42%–58%，y 94%–99% · #938f90 · [截图](shots/shot_035_st_08.jpg)
1. 143.63–143.70s · 上（x 33%–80%，y 4%–52%） · 变化，瞬间 · #5d1e21 · [截图](shots/shot_035_el_01.jpg)
2. 143.63–143.70s · 下（x 49%–62%，y 72%–80%） · 变化，瞬间 · #2d2b2d · [截图](shots/shot_035_el_02.jpg)

</details>

<details class="ref"><summary>动效 #39 179.1–181.1s · 4 个</summary>

![#39 179.1–181.1s](shots/shot_039_strip.jpg)

- 背景 #222123；其他主色 #871314 #302d2f #383f43 #12354e；前景（画上去的那层）#8a1214 #676a6c #216783 #acb1b2
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#39 179.1–181.1s](shots/shot_039_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #67696e · [截图](shots/shot_039_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 78%–95%，y 0%–12% · #504d4f · [截图](shots/shot_039_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 32%–80%，y 8%–55% · #971114 · [截图](shots/shot_039_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 24%–31%，y 56%–60% · #4b4a4c · [截图](shots/shot_039_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 14%–23%，y 57%–60% · #595759 · [截图](shots/shot_039_st_05.jpg)
- S6. 整镜不动：横线 · x 81%–96%，y 57%–60% · #59585b · [截图](shots/shot_039_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–71%，y 67%–94% · #664b60 · [截图](shots/shot_039_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 80%–100%，y 80%–98% · #797683 · [截图](shots/shot_039_st_08.jpg)
1. 179.13–179.20s · 上（x 33%–80%，y 4%–52%） · 变化，瞬间 · #5c1d1c · [截图](shots/shot_039_el_01.jpg)
2. 179.13–179.20s · 下右（x 80%–100%，y 72%–80%） · 变化，瞬间 · #2d2b2d · [截图](shots/shot_039_el_02.jpg)
3. 179.13–179.20s · 下（x 42%–58%，y 92%–100%） · 变化，瞬间 · #797577 · [截图](shots/shot_039_el_03.jpg)
4. 179.47–181.07s · 中右（x 69%–80%，y 28%–64%） · 变化，缓入缓出 · #9f2f30 · [截图](shots/shot_039_el_04.jpg)

</details>

<details class="ref"><summary>动效 #40 181.1–185.2s · 2 个</summary>

![#40 181.1–185.2s](shots/shot_040_strip.jpg)

- 背景 #100f10；其他主色 #390a0a #12161c #171f25 #262c2f；前景（画上去的那层）#2a363c #5c5c5d #97979a
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#40 181.1–185.2s](shots/shot_040_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 88%–96%，y 0%–5% · #293a3d · [截图](shots/shot_040_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 34%–80%，y 4%–51% · #3b0607 · [截图](shots/shot_040_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 4%–31%，y 9%–56% · #3a3c42 · [截图](shots/shot_040_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 1%–3%，y 15%–24% · #2d2b2d · [截图](shots/shot_040_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 4%–9%，y 52%–58% · #082330 · [截图](shots/shot_040_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 5%–15%，y 67%–70% · #311916 · [截图](shots/shot_040_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 5%–100%，y 70%–98% · #3b3440 · [截图](shots/shot_040_st_07.jpg)
1. 181.20–181.27s · 中（x 36%–64%，y 32%–68%） · 变化，瞬间 · #121012 · [截图](shots/shot_040_el_01.jpg)
2. 181.93–182.00s · 下（x 40%–60%，y 92%–100%） · 变化，瞬间 · #625e60 · [截图](shots/shot_040_el_02.jpg)

</details>

<details class="ref"><summary>动效 #41 185.2–188.0s · 2 个</summary>

![#41 185.2–188.0s](shots/shot_041_strip.jpg)

- 背景 #252426；其他主色 #921316 #353033 #3d474b #49616f；前景（画上去的那层）#921315 #6a6f73 #1f6c8b #b8bcbd
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#41 185.2–188.0s](shots/shot_041_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #727882 · [截图](shots/shot_041_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 32%–81%，y 2%–56% · #971114 · [截图](shots/shot_041_st_02.jpg)
- S3. 整镜不动：横线 · x 81%–96%，y 57%–60% · #595759 · [截图](shots/shot_041_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 7%–31%，y 76%–88% · #4c2b32 · [截图](shots/shot_041_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 49%–60%，y 76%–84% · #4d2c2e · [截图](shots/shot_041_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 76%–87%，y 76%–84% · #1b3e42 · [截图](shots/shot_041_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 33%–44%，y 80%–88% · #4c2c32 · [截图](shots/shot_041_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 80%–99%，y 88%–98% · #817d7f · [截图](shots/shot_041_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–98%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 185.30–185.37s · 上右（x 80%–100%，y 0%–36%） · 变化，瞬间 · #262426 · [截图](shots/shot_041_el_01.jpg)
2. 185.30–185.63s · 中（x 4%–100%，y 32%–100%） · 变化，向下展开（描线/生长/擦除），匀速 · #971114 · [截图](shots/shot_041_el_02.jpg)

</details>

<details class="ref"><summary>动效 #42 188.0–191.1s · 5 个</summary>

![#42 188.0–191.1s](shots/shot_042_strip.jpg)

- 背景 #252426；其他主色 #931515 #32373b #38525f #606e74；前景（画上去的那层）#7d8b90 #931315 #3c6677 #cccccb
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#42 188.0–191.1s](shots/shot_042_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–62% · #717781 · [截图](shots/shot_042_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 45%–52%，y 0%–3% · #555153 · [截图](shots/shot_042_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 78%–99%，y 0%–9% · #4d4e50 · [截图](shots/shot_042_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 32%–87%，y 2%–56% · #971114 · [截图](shots/shot_042_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 81%–93%，y 10%–40% · #504e50 · [截图](shots/shot_042_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 95%–100%，y 13%–22% · #205659 · [截图](shots/shot_042_st_06.jpg)
- S7. 整镜不动：横线 · x 81%–96%，y 57%–60% · #58585c · [截图](shots/shot_042_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 78%–100%，y 88%–98% · #837f81 · [截图](shots/shot_042_st_08.jpg)
- 持续运动层：2% 的画面整镜都在动（x 62%–98%，y 16%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 188.10–188.17s · 下右（x 40%–100%，y 80%–100%） · 变化，瞬间 · #6f5e61 · [截图](shots/shot_042_el_01.jpg)
2. 188.57–188.63s · 下（x 0%–100%，y 64%–96%） · 变化，瞬间 · #263742 · [截图](shots/shot_042_el_02.jpg)
3. 189.17–189.77s · 下右（x 62%–80%，y 60%–96%） · 变化，向右展开（描线/生长/擦除），匀速 · #283235 · [截图](shots/shot_042_el_03.jpg)
4. 190.63–190.70s · 上右（x 58%–80%，y 4%–28%） · 变化，瞬间 · #911214 · [截图](shots/shot_042_el_04.jpg)
5. 190.63–190.70s · 下右（x 78%–96%，y 72%–80%） · 变化，瞬间 · #2d2b2d · [截图](shots/shot_042_el_05.jpg)

</details>

<details class="ref"><summary>动效 #44 193.4–196.3s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #45 196.3–197.3s · 4 个</summary>

![#45 196.3–197.3s](shots/shot_045_strip.jpg)

- 背景 #242425；其他主色 #921316 #312b2e #304045 #3d5968；前景（画上去的那层）#921315 #6a6f72 #246e89 #b5b9b9
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#45 196.3–197.3s](shots/shot_045_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–60% · #737983 · [截图](shots/shot_045_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 36%–58%，y 8%–48% · #971114 · [截图](shots/shot_045_st_02.jpg)
- S3. 整镜不动：横线 · x 81%–96%，y 57%–60% · #5a595b · [截图](shots/shot_045_st_03.jpg)
- S4. 整镜不动：横线 · x 2%–62%，y 68%–80% · #335f61 · [截图](shots/shot_045_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 62%–78%，y 72%–80% · #0f3f43 · [截图](shots/shot_045_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 57%–71%，y 88%–95% · #184566 · [截图](shots/shot_045_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 72%–100%，y 88%–98% · #827e80 · [截图](shots/shot_045_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 44%–56%，y 94%–99% · #8c888a · [截图](shots/shot_045_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–98%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 196.37–196.43s · 上（x 33%–58%，y 4%–48%） · 变化，瞬间 · #57201f · [截图](shots/shot_045_el_01.jpg)
2. 196.83–197.17s · 上（x 33%–100%，y 0%–56%） · 变化，向右移动，匀速 · #6b6d76 · [截图](shots/shot_045_el_02.jpg)
3. 196.83–197.17s · 中（x 40%–53%，y 16%–52%） · 变化，向下展开（描线/生长/擦除），先快后慢 · #971114 · [截图](shots/shot_045_el_03.jpg)
4. 197.17–197.23s · 下（x 0%–100%，y 64%–88%） · 变化，瞬间 · #0d3340 · [截图](shots/shot_045_el_04.jpg)

</details>

<details class="ref"><summary>动效 #51 214.7–239.9s（闪亮切入：切进来时整幅画面先变亮，0.0s 内回落） · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #52 239.9–241.1s · 2 个</summary>

![#52 239.9–241.1s](shots/shot_052_strip.jpg)

- 背景 #262527；其他主色 #921316 #2f3337 #456170 #40484d；前景（画上去的那层）#646e71 #921214 #1d6c8d #b0b7ba
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#52 239.9–241.1s](shots/shot_052_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–62% · #707780 · [截图](shots/shot_052_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 81%–99%，y 0%–9% · #4b4c4e · [截图](shots/shot_052_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 32%–87%，y 8%–56% · #971114 · [截图](shots/shot_052_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 81%–93%，y 10%–40% · #4f4e50 · [截图](shots/shot_052_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 95%–100%，y 13%–22% · #205659 · [截图](shots/shot_052_st_05.jpg)
- S6. 整镜不动：横线 · x 81%–95%，y 57%–60% · #57575c · [截图](shots/shot_052_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 47%–49%，y 59%–76% · #383638 · [截图](shots/shot_052_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 0%–99%，y 60%–100% · #726b7c · [截图](shots/shot_052_st_08.jpg)
- 持续运动层：2% 的画面整镜都在动（x 40%–98%，y 76%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 239.93–240.00s · 上（x 33%–80%，y 4%–52%） · 变化，瞬间 · #561d1f · [截图](shots/shot_052_el_01.jpg)
2. 239.93–240.00s · 下（x 47%–87%，y 76%–84%） · 变化，瞬间 · #2d2c2d · [截图](shots/shot_052_el_02.jpg)

</details>

<details class="ref"><summary>动效 #55 246.2–246.7s · 1 个</summary>

![#55 246.2–246.7s](shots/shot_055_strip.jpg)

- 背景 #242627；其他主色 #000204 #30373f #375461 #69747b；前景（画上去的那层）#5f6162 #851617 #2b6e86 #aab2b4
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#55 246.2–246.7s](shots/shot_055_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–26%，y 0%–69% · #787f8c · [截图](shots/shot_055_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 82%–99%，y 0%–6% · #4e6063 · [截图](shots/shot_055_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 90%–99%，y 5%–35% · #484648 · [截图](shots/shot_055_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 81%–89%，y 65%–69% · #3e3e40 · [截图](shots/shot_055_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 43%–53%，y 69%–75% · #83483d · [截图](shots/shot_055_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 0%–6%，y 70%–85% · #413f41 · [截图](shots/shot_055_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 7%–24%，y 71%–78% · #834135 · [截图](shots/shot_055_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 6%–99%，y 73%–99% · #626472 · [截图](shots/shot_055_st_08.jpg)
1. 246.43–246.57s · 中（x 27%–82%，y 4%–64%） · 出现，瞬间 · #807367 · [截图](shots/shot_055_el_01.jpg)

</details>

<details class="ref"><summary>动效 #56 246.7–248.0s · 1 个</summary>

![#56 246.7–248.0s](shots/shot_056_strip.jpg)

- 背景 #252426；其他主色 #901515 #333133 #37515b #61747c；前景（画上去的那层）#931516 #3b6676 #81888d #d1d1d0
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#56 246.7–248.0s](shots/shot_056_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–26%，y 0%–69% · #787f8c · [截图](shots/shot_056_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 82%–99%，y 0%–6% · #4e6063 · [截图](shots/shot_056_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 90%–99%，y 5%–35% · #484648 · [截图](shots/shot_056_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 81%–89%，y 65%–69% · #3e3e40 · [截图](shots/shot_056_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 43%–53%，y 69%–75% · #83483d · [截图](shots/shot_056_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 0%–6%，y 70%–85% · #413f41 · [截图](shots/shot_056_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 13%–24%，y 71%–75% · #7e4133 · [截图](shots/shot_056_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 11%–99%，y 73%–99% · #636675 · [截图](shots/shot_056_st_08.jpg)
- [截图 L1](shots/shot_056_ly_01.jpg) [截图 L2](shots/shot_056_ly_02.jpg) · 持续运动层：6% 的画面整镜都在动（x 36%–98%，y 24%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 247.27–247.53s · 上（x 27%–82%，y 4%–60%） · 变化，缓入缓出 · #6b2d2b · [截图](shots/shot_056_el_01.jpg)

</details>

<details class="ref"><summary>动效 #69 270.5–271.0s · 0 个</summary>

![#69 270.5–271.0s](shots/shot_069_strip.jpg)

- 背景 #252426；其他主色 #000002 #2b333b #35484e #3f6173；前景（画上去的那层）#3a6373 #7f878b #811e1d #c7cdcd
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#69 270.5–271.0s](shots/shot_069_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–26%，y 0%–69% · #797f8d · [截图](shots/shot_069_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 82%–99%，y 0%–6% · #4e6063 · [截图](shots/shot_069_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 27%–81%，y 5%–59% · #000000 · [截图](shots/shot_069_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 90%–99%，y 5%–35% · #474547 · [截图](shots/shot_069_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 43%–53%，y 69%–75% · #834a3e · [截图](shots/shot_069_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 0%–6%，y 70%–85% · #413f41 · [截图](shots/shot_069_st_06.jpg)
- S7. 整镜不动：横线 · x 6%–24%，y 71%–75% · #844137 · [截图](shots/shot_069_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 6%–96%，y 73%–99% · #616372 · [截图](shots/shot_069_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #70 271.0–274.0s · 0 个</summary>

![#70 271.0–274.0s](shots/shot_070_strip.jpg)

- 背景 #0a0f1c；其他主色 #151525 #1a1d2e #2b2e3d #4d4e58；前景（画上去的那层）#f7f6f9 #74737b #a19fa6 #4f4b4f
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#70 271.0–274.0s](shots/shot_070_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #cbcace · [截图](shots/shot_070_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 58%–68%，y 48%–55% · #797986 · [截图](shots/shot_070_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #74757e · [截图](shots/shot_070_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 剪辑

- 按「分镜表」的顺序和时长剪
- 手法：教程(屏幕录制为主)，教蒙版+倒放片头技法
- 节奏：每分钟 15.1 刀，实拍镜头平均 2.0s；机位/场景 2 个；同机位跳切 0 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 98%；转场 模糊转场×1、硬切×19、闪亮切×4、故障转场×1、跳剪×44

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 8.6–8.9s | #8 | 故障转场，0.3 秒 |
| 12.0–12.6s | #11 | 模糊转场，0.6 秒 |
| 16.2–16.7s | #14 | 闪亮切，0.5 秒 |
| 45.7–46.2s | #19 | 闪亮切，0.5 秒 |
| 122.5–122.9s | #33 | 闪亮切，0.4 秒 |
| 214.3–214.7s | #51 | 闪亮切，0.4 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:00.833 · 代码/模板渲染</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 61%，3D 渲染 16%，屏幕录制/截图 7%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由大块饱和纯色构成、几乎没有材质纹理（细纹理像素 11%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 72%、95% 像素仅用 39 种颜色、横竖直边 30%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#2 00:00.833–00:01.100 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜拉；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 42%，AI 生成视频 23%，实拍 19%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#3 00:01.100–00:01.567 · 代码/模板渲染</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 60%，3D 渲染 20%，屏幕录制/截图 7%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由大块饱和纯色构成、几乎没有材质纹理（细纹理像素 11%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 72%、95% 像素仅用 21 种颜色、横竖直边 32%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#4 00:01.567–00:04.500 · 实拍 + 代码/剪辑叠加（图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.4:1（相差 0.4 档）；硬光（明暗分界清楚）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 69%，AI 生成视频 20%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=2.19、用色 156 种、平坦块 0%
  - 时域噪声 1.60、逐像素不变比例 22%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#5 00:04.500–00:06.733 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面左侧偏前方；中等柔度；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.38、用色 116 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#6 00:06.733–00:07.567 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 45%，实拍 37%，3D 渲染 8%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.21、用色 99 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#7 00:07.567–00:08.633 · 实拍；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.2 档）；中等柔度

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 51%，AI 生成视频 27%，3D 渲染 12%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.05、用色 83 种、平坦块 0%
  - 时域噪声 2.22、逐像素不变比例 8%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#8 00:08.633–00:09.867 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；运镜拉；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 29%，3D 渲染 22%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.42、用色 81 种、平坦块 15%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#9 00:09.867–00:11.200 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜拉；主光画面右侧偏前方；硬光（明暗分界清楚）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 40%，AI 生成视频 24%，实拍 20%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#10 00:11.200–00:12.067 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光画面左侧偏前方；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，3D 渲染 24%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.42、用色 137 种、平坦块 21%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#11 00:12.067–00:14.300 · 3D 渲染 + 代码/剪辑叠加（动态贴纸/GIF）</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 34%，AI 生成视频 27%，实拍 22%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#12 00:14.300–00:15.567 · 3D 渲染 + 代码/剪辑叠加（图形贴片、动态贴纸/GIF）</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 32%，AI 生成视频 30%，实拍 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#13 00:15.567–00:16.700 · AI 生成视频</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 44%，实拍 42%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.93、用色 140 种、平坦块 7%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#14 00:16.700–00:17.733 · 代码/模板渲染</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 66%，3D 渲染 18%，AI 生成视频 9%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 46%、95% 像素仅用 33 种颜色、横竖直边 35%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（23%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#15 00:17.733–00:35.300 · 代码/模板渲染</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 82%，3D 渲染 8%，AI 生成视频 3%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 39%、95% 像素仅用 44 种颜色、横竖直边 39%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#16 00:35.300–00:39.500 · 代码/模板渲染</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 45%，AI 生成视频 22%，实拍 18%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#17 00:39.500–00:40.867 · 代码/模板渲染</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 83%，3D 渲染 8%，AI 生成视频 2%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 42%、95% 像素仅用 42 种颜色、横竖直边 41%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#18 00:40.867–00:46.167 · 代码/模板渲染</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 58%，AI 生成视频 14%，实拍 12%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 28%、95% 像素仅用 45 种颜色、横竖直边 17%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#19 00:46.167–00:56.567 · 代码/模板渲染</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 77%，3D 渲染 8%，AI 生成视频 6%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 33%、95% 像素仅用 62 种颜色、横竖直边 42%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#20 00:56.567–01:04.267 · 代码/模板渲染</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 75%，3D 渲染 8%，AI 生成视频 6%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 34%、95% 像素仅用 64 种颜色、横竖直边 39%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#21 01:04.267–01:06.000 · 代码/模板渲染</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 35%，AI 生成视频 29%，实拍 24%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.45、用色 146 种、平坦块 14%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#22 01:06.000–01:06.600 · 代码/模板渲染</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 75%，3D 渲染 9%，AI 生成视频 6%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 34%、95% 像素仅用 64 种颜色、横竖直边 40%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#23 01:06.600–01:19.233 · 代码/模板渲染</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：69.70s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 59%，AI 生成视频 16%，实拍 13%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#24 01:19.233–01:20.500 · 代码/模板渲染</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 54%，AI 生成视频 19%，实拍 15%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#25 01:20.500–01:21.067 · 代码/模板渲染</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 78%，3D 渲染 8%，AI 生成视频 5%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 38%、95% 像素仅用 60 种颜色、横竖直边 40%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#26 01:21.067–01:21.633 · 代码/模板渲染</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 58%，AI 生成视频 14%，实拍 12%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#27 01:21.633–01:22.033 · 代码/模板渲染</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 78%，3D 渲染 8%，AI 生成视频 5%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 38%、95% 像素仅用 61 种颜色、横竖直边 40%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#28 01:22.033–01:28.067 · 代码/模板渲染</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 61%，AI 生成视频 14%，实拍 12%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#29 01:28.067–01:40.867 · 代码/模板渲染</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 77%，3D 渲染 8%，AI 生成视频 5%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 38%、95% 像素仅用 63 种颜色、横竖直边 41%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#30 01:40.867–01:45.567 · 代码/模板渲染</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 48%，AI 生成视频 22%，实拍 18%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#31 01:45.567–02:00.833 · 代码/模板渲染</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 63%，AI 生成视频 13%，实拍 11%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 28%、95% 像素仅用 91 种颜色、横竖直边 39%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#32 02:00.833–02:02.500 · 代码/模板渲染</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 55%，3D 渲染 15%，AI 生成视频 14%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 27%、95% 像素仅用 89 种颜色、横竖直边 40%
  - 背景 96% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#33 02:02.500–02:17.867 · AI 生成视频</summary>

![shot_033](shots/shot_033.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 33%，代码/模板渲染 15%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.53、用色 141 种、平坦块 11%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#34 02:17.867–02:23.567 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_034](shots/shot_034.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：139.67s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 34%，代码/模板渲染 12%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.47、用色 117 种、平坦块 11%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#35 02:23.567–02:24.233 · 代码/模板渲染</summary>

![shot_035](shots/shot_035.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 53%，AI 生成视频 16%，实拍 13%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 29%、95% 像素仅用 75 种颜色、横竖直边 34%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#36 02:24.233–02:48.833 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_036](shots/shot_036.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：146.73s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 29%，代码/模板渲染 22%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 103 种、平坦块 10%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#37 02:48.833–02:57.133 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_037](shots/shot_037.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：174.70s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 66%，代码/模板渲染 21%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.18、用色 104 种、平坦块 16%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（19%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#38 02:57.133–02:59.067 · AI 生成视频</summary>

![shot_038](shots/shot_038.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，代码/模板渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 143 种、平坦块 15%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#39 02:59.067–03:01.133 · 代码/模板渲染</summary>

![shot_039](shots/shot_039.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 55%，AI 生成视频 16%，实拍 13%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 32%、95% 像素仅用 74 种颜色、横竖直边 32%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#40 03:01.133–03:05.233 · 代码/模板渲染</summary>

![shot_040](shots/shot_040.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 87%，AI 生成视频 5%，3D 渲染 3%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（亮部平滑过渡只占 17%，每百个亮像素 15 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 33%、95% 像素仅用 22 种颜色、横竖直边 34%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（22%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#41 03:05.233–03:07.967 · 代码/模板渲染</summary>

![shot_041](shots/shot_041.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 58%，AI 生成视频 14%，实拍 11%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 32%、95% 像素仅用 75 种颜色、横竖直边 35%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#42 03:07.967–03:11.100 · 代码/模板渲染</summary>

![shot_042](shots/shot_042.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 45%，AI 生成视频 22%，实拍 18%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#43 03:11.100–03:13.367 · AI 生成视频</summary>

![shot_043](shots/shot_043.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，代码/模板渲染 24%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 111 种、平坦块 11%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#44 03:13.367–03:16.300 · 代码/模板渲染</summary>

![shot_044](shots/shot_044.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 41%，AI 生成视频 25%，实拍 20%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#45 03:16.300–03:17.267 · 代码/模板渲染</summary>

![shot_045](shots/shot_045.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 50%，AI 生成视频 19%，实拍 16%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#46 03:17.267–03:17.900 · AI 生成视频</summary>

![shot_046](shots/shot_046.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，实拍 31%，代码/模板渲染 19%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.46、用色 102 种、平坦块 10%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#47 03:17.900–03:21.833 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_047](shots/shot_047.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 30%，代码/模板渲染 21%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 149 种、平坦块 15%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#48 03:21.833–03:26.467 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_048](shots/shot_048.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：203.07s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 30%，3D 渲染 21%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 155 种、平坦块 18%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#49 03:26.467–03:27.300 · 3D 渲染</summary>

![shot_049](shots/shot_049.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 31%，AI 生成视频 29%，实拍 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.15、用色 124 种、平坦块 20%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#50 03:27.300–03:34.733 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_050](shots/shot_050.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：210.93s、211.80s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 54%，3D 渲染 23%，代码/模板渲染 16%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 重复帧呈 25→30? 规律（6%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#51 03:34.733–03:59.867 · 代码/模板渲染</summary>

![shot_051](shots/shot_051.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：233.53s、234.13s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 31%，AI 生成视频 30%，实拍 25%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 92 种、平坦块 17%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#52 03:59.867–04:01.067 · 代码/模板渲染</summary>

![shot_052](shots/shot_052.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 55%，AI 生成视频 16%，实拍 14%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 32%、95% 像素仅用 79 种颜色、横竖直边 32%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#53 04:01.067–04:04.000 · AI 生成视频</summary>

![shot_053](shots/shot_053.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 33%，实拍 27%，代码/模板渲染 27%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.31、用色 90 种、平坦块 15%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#54 04:04.000–04:06.233 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_054](shots/shot_054.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 33%，实拍 27%，代码/模板渲染 27%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 90 种、平坦块 14%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#55 04:06.233–04:06.667 · 代码/模板渲染</summary>

![shot_055](shots/shot_055.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 53%，3D 渲染 15%，AI 生成视频 14%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 36%、95% 像素仅用 85 种颜色、横竖直边 37%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#56 04:06.667–04:07.967 · 代码/模板渲染</summary>

![shot_056](shots/shot_056.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 40%，3D 渲染 19%，AI 生成视频 19%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 96% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#57 04:07.967–04:10.900 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_057](shots/shot_057.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 31%，3D 渲染 19%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.68、用色 156 种、平坦块 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#58 04:10.900–04:13.133 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_058](shots/shot_058.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，实拍 31%，3D 渲染 18%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 158 种、平坦块 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#59 04:13.133–04:13.967 · AI 生成视频</summary>

![shot_059](shots/shot_059.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 30%，3D 渲染 30%，实拍 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.19、用色 128 种、平坦块 20%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#60 04:13.967–04:17.600 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_060](shots/shot_060.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，3D 渲染 24%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 119 种、平坦块 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#61 04:17.600–04:18.467 · 3D 渲染</summary>

![shot_061](shots/shot_061.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；中等柔度；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 32%，AI 生成视频 27%，实拍 22%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#62 04:18.467–04:20.700 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_062](shots/shot_062.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 28%，AI 生成视频 28%，实拍 23%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#63 04:20.700–04:21.967 · AI 生成视频</summary>

![shot_063](shots/shot_063.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，3D 渲染 29%，实拍 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.34、用色 95 种、平坦块 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#64 04:21.967–04:23.067 · AI 生成视频</summary>

![shot_064](shots/shot_064.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 30%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.42、用色 147 种、平坦块 16%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#65 04:23.067–04:24.233 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_065](shots/shot_065.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 33%，实拍 27%，3D 渲染 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.66、用色 84 种、平坦块 16%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#66 04:24.233–04:25.333 · 3D 渲染</summary>

![shot_066](shots/shot_066.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 33%，AI 生成视频 28%，实拍 23%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#67 04:25.333–04:27.433 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_067](shots/shot_067.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 54%，3D 渲染 32%，代码/模板渲染 7%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 重复帧呈 25→30? 规律（7%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#68 04:27.433–04:30.500 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_068](shots/shot_068.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 33%，实拍 27%，3D 渲染 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.51、用色 109 种、平坦块 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#69 04:30.500–04:31.000 · 代码/模板渲染</summary>

![shot_069](shots/shot_069.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 65%，AI 生成视频 11%，3D 渲染 10%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 42%、95% 像素仅用 75 种颜色、横竖直边 37%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#70 04:31.000–04:34.000 · 代码/模板渲染</summary>

![shot_070](shots/shot_070.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 78%，AI 生成视频 10%，屏幕录制/截图 7%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 5%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 75%、95% 像素仅用 8 种颜色、横竖直边 28%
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
