# 这条视频是怎么做的：douyin_7700606295727967538.mp4

**一句话**：剪映四分屏 vlog 开场教程：屏幕录制实操为主，教用蒙版把4路视频裁成2x2网格+关键帧做依次入场动画，做城市/vlog开场。
**怎么做的**：混合制作：实拍还是 AI 待确认 58% + 代码/模板渲染 42%（其中 41% 时长有影视片段线索（黑边版式），可能是影视解说或混剪，需看图确认）

- 4:16 · 横屏 16:9 · 49 个镜头，平均 5.2 秒一个
- 判断可靠度 54%，依据：工具测量
- ⚠️ **画面还没经过看图模型**：实拍 / AI / 3D / 代码渲染只靠像素统计，平台转码后经常整体判错。先开 VLM 或让 agent 看图复核，再按这份报告去复刻
- ⚠️ 有 57 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 核心看点

- **开头怎么抓人**：成品先行(#1-6展示四分屏效果)再教步骤
- 四分屏=2x2蒙版裁剪4路同风格素材
- 关键帧控制蒙版位置/透明度实现依次显现入场
- 适合city walk/vlog/活动集锦/对比类开场

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | AI 生成视频 27 镜（53%），待确认、代码/模板渲染 14 镜（42%）、实拍 8 镜（5%），待确认；含真实素材 8 镜（5%） | 分 2 个场景拍；AI 分 18 次生成；录屏 / 代码做动效 |
| **后期包装** | 另有 6 处疑似贴纸（画面里一块突然变了，可能只是画面内容），需要看图确认；贴纸/动图 动态贴纸/GIF 1 处；可能的音效卡点（信号候选，待确认）：贴纸出现 3 处、切镜 1 处；常驻图层 1 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：动态贴纸/GIF 250.6–256.1s | 导出 `packaging/timeline.json` 对齐时间轴 |
| **声音配置** | 人声（TTS 配音）、背景音乐（185 BPM、待确认）、音效 13 处 | 人声：TTS 配音；配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 2.3s | — | 平滑运镜 | 实拍 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:02.3 · 0.7s | — | 平滑运镜 | 实拍 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:03.0 · 0.7s | — | 平滑运镜 | 实拍 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:03.7 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:04.3 · 2.8s | — | 固定 | AI 生成视频 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:07.2 · 2.6s | — | 固定 | 实拍 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:09.8 · 2.4s | — | 平滑运镜 | AI 生成视频 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:12.2 · 3.8s | — | 固定 | AI 生成视频 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:15.9 · 1.1s | — | 固定 | 代码/模板渲染 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:17.0 · 11.4s | — | 固定 | 代码/模板渲染 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:28.4 · 1.1s | — | 固定 | 代码/模板渲染 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:29.5 · 2.3s | — | 固定 | AI 生成视频 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:31.8 · 23.8s | — | 固定 | 代码/模板渲染 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:55.6 · 3.8s | — | 固定 | AI 生成视频 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:59.4 · 30.0s | — | 固定 | 代码/模板渲染 |
| 16 | ![#16](shots/shot_016_first.jpg) | 1:29.4 · 2.9s | — | 固定 | 代码/模板渲染 |
| 17 | ![#17](shots/shot_017_first.jpg) | 1:32.3 · 4.2s | — | 固定 | 代码/模板渲染 |
| 18 | ![#18](shots/shot_018_first.jpg) | 1:36.5 · 6.6s | — | 固定 | AI 生成视频 |
| 19 | ![#19](shots/shot_019_first.jpg) | 1:43.2 · 7.7s | — | 固定 | AI 生成视频 |
| 20 | ![#20](shots/shot_020_first.jpg) | 1:50.8 · 23.1s | — | 固定 | 代码/模板渲染 |
| 21 | ![#21](shots/shot_021_first.jpg) | 2:14.0 · 14.2s | — | 固定 | AI 生成视频 |
| 22 | ![#22](shots/shot_022_first.jpg) | 2:28.2 · 7.5s | — | 固定 | AI 生成视频 |
| 23 | ![#23](shots/shot_023_first.jpg) | 2:35.6 · 6.7s | — | 固定 | AI 生成视频 |
| 24 | ![#24](shots/shot_024_first.jpg) | 2:42.4 · 1.6s | — | 固定 | AI 生成视频 |
| 25 | ![#25](shots/shot_025_first.jpg) | 2:44.0 · 7.7s | — | 固定 | AI 生成视频 |
| 26 | ![#26](shots/shot_026_first.jpg) | 2:51.7 · 12.4s | — | 固定 | AI 生成视频 |
| 27 | ![#27](shots/shot_027_first.jpg) | 3:04.1 · 11.9s | — | 固定 | AI 生成视频 |
| 28 | ![#28](shots/shot_028_first.jpg) | 3:16.0 · 0.3s | — | 固定 | AI 生成视频 |
| 29 | ![#29](shots/shot_029_first.jpg) | 3:16.3 · 0.4s | — | 固定 | 代码/模板渲染 |
| 30 | ![#30](shots/shot_030_first.jpg) | 3:16.7 · 3.6s | — | 固定 | AI 生成视频 |
| 31 | ![#31](shots/shot_031_first.jpg) | 3:20.3 · 0.7s | — | 固定 | 代码/模板渲染 |
| 32 | ![#32](shots/shot_032_first.jpg) | 3:21.0 · 1.2s | — | 固定 | 代码/模板渲染 |
| 33 | ![#33](shots/shot_033_first.jpg) | 3:22.2 · 12.1s | — | 固定 | AI 生成视频 |
| 34 | ![#34](shots/shot_034_first.jpg) | 3:34.4 · 4.2s | — | 固定 | 代码/模板渲染 |
| 35 | ![#35](shots/shot_035_first.jpg) | 3:38.6 · 1.7s | — | 固定 | AI 生成视频 |
| 36 | ![#36](shots/shot_036_first.jpg) | 3:40.3 · 0.9s | — | 固定 | AI 生成视频 |
| 37 | ![#37](shots/shot_037_first.jpg) | 3:41.2 · 0.5s | — | 固定 | AI 生成视频 |
| 38 | ![#38](shots/shot_038_first.jpg) | 3:41.7 · 0.8s | — | 固定 | 代码/模板渲染 |
| 39 | ![#39](shots/shot_039_first.jpg) | 3:42.5 · 15.9s | — | 固定 | AI 生成视频 |
| 40 | ![#40](shots/shot_040_first.jpg) | 3:58.4 · 0.7s | — | 固定 | AI 生成视频 |
| 41 | ![#41](shots/shot_041_first.jpg) | 3:59.1 · 3.0s | — | 固定 | AI 生成视频 |
| 42 | ![#42](shots/shot_042_first.jpg) | 4:02.0 · 1.3s | — | 固定 | AI 生成视频 |
| 43 | ![#43](shots/shot_043_first.jpg) | 4:03.3 · 2.3s | — | 平滑运镜 | 实拍 |
| 44 | ![#44](shots/shot_044_first.jpg) | 4:05.7 · 0.7s | — | 平滑运镜 | 实拍 |
| 45 | ![#45](shots/shot_045_first.jpg) | 4:06.3 · 0.7s | — | 平滑运镜 | 实拍 |
| 46 | ![#46](shots/shot_046_first.jpg) | 4:07.0 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 47 | ![#47](shots/shot_047_first.jpg) | 4:07.7 · 2.8s | — | 固定 | AI 生成视频 |
| 48 | ![#48](shots/shot_048_first.jpg) | 4:10.5 · 2.6s | — | 固定 | 实拍 |
| 49 | ![#49](shots/shot_049_first.jpg) | 4:13.1 · 3.0s | — | 固定（主体在动） | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）

## 拍法与打光

- 取景：景别 中景 100%；主体是画面清晰区域（没有人脸，景别为估算）
- 机位：移动机位（稳定器/手持平移） 58%、固定机位（三脚架/支架/放在桌上） 42%；常见运镜 推
- 打光：正面柔光（平光）。主光 正面（光从镜头方向来，主体两侧亮度接近），从下往上（屏幕/桌面反光/低位光源）；光比 约 1.1:1（相差 0.1 档）；柔光（明暗过渡宽）；色温偏冷（日光/冷白 LED）；主体下半部偏亮：可能有来自下方的光（屏幕、桌面反光）；背景略虚
- 调色：自然（接近原色）；饱和度正常、对比正常、黑位正常、整体中性

<details class="ref"><summary>逐项测量与看图结果（6 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 中景 | 测量 |
| 机位 | 拍摄方式 | 混合：移动机位（稳定器/手持平移） 58%、固定机位（三脚架/支架/放在桌上） 42% | 测量 |
| 打光 | 软硬 | 柔光（明暗过渡宽） | 测量 |
| 打光 | 色温 | 偏冷（日光/冷白 LED） | 测量 |
| 调色 | 调色风格 | 自然（接近原色） | 测量 |
| 剪辑 | 剪辑手法 | 教程(屏幕录制为主)，教四分屏开场包装；非成片逐镜 | 看图 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 另有 6 处疑似贴纸（画面里一块突然变了，可能只是画面内容），需要看图确认
- 贴纸/动图 动态贴纸/GIF 1 处
- 可能的音效卡点（信号候选，待确认）：贴纸出现 3 处、切镜 1 处
- 常驻图层 1 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：动态贴纸/GIF 250.6–256.1s

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 97.90–103.02s | 静态贴纸/图片 | x60% y9% 宽15% 高46% | 静止 | 低 | ![sticker_04](packaging/sticker_04.jpg) |
| 165.92–171.61s | 静态贴纸/图片 | x50% y9% 宽10% 高18% | 静止 | 低 | ![sticker_07](packaging/sticker_07.jpg) |
| 165.92–171.61s | 静态贴纸/图片 | x50% y36% 宽10% 高18% | 静止 | 低 | ![sticker_08](packaging/sticker_08.jpg) |
| 191.96–195.80s | 静态贴纸/图片 | x30% y9% 宽15% 高46% | 静止 | 低 | ![sticker_09](packaging/sticker_09.jpg) |
| 193.67–195.80s | 静态贴纸/图片 | x40% y9% 宽15% 高46% | 静止 | 低 | ![sticker_10](packaging/sticker_10.jpg) |
| 194.66–195.80s | 静态贴纸/图片 | x55% y9% 宽10% 高46% | 静止 | 低 | ![sticker_11](packaging/sticker_11.jpg) |
| 250.58–256.13s | 动态贴纸/GIF | x40% y64% 宽15% 高18% | 在动 | 中（跨切镜不变） | ![sticker_12](packaging/sticker_12.jpg) |
- 另有 5 处画面里突然出现的东西没算作贴纸（3D/动画/版式画面里元素本来就会出现）

- 复刻：贴纸和动图去素材库找同款

## 声音

**人声**

- 偏女声
- 来源：TTS 配音
- 复刻：TTS 配音：剪映「文本朗读」或其他配音工具，选相近的音色和语速

**配乐**

- 节奏：185 BPM；F major；片尾提前结束
- 来源：待确认
- 复刻：原曲倾向现成曲库配乐：按 BPM/情绪/调性在曲库检索同类曲，或用 AI 生成相近风格的免版权曲

**音效**（13 处）

<details class="ref"><summary>全部 13 处音效</summary>

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 52.11s | [试听](sfx/sfx_01.wav) | ding | 静态贴纸/图片消失 | — |
| 70.44s | [试听](sfx/sfx_02.wav) | pop | — | — |
| 119.29s | [试听](sfx/sfx_03.wav) | pop | 画中画小窗出现 | — |
| 131.11s | [试听](sfx/sfx_04.wav) | pop | 静态贴纸/图片消失 | — |
| 166.01s | [试听](sfx/sfx_05.wav) | hit | 静态贴纸/图片出现 | 静态贴纸/图片出现 |
| 191.94s | [试听](sfx/sfx_06.wav) | whoosh | 静态贴纸/图片出现 | 静态贴纸/图片出现 |
| 193.71s | [试听](sfx/sfx_07.wav) | whoosh | 静态贴纸/图片出现 | 静态贴纸/图片出现 |
| 223.64s | [试听](sfx/sfx_08.wav) | ding | — | — |
| 226.80s | [试听](sfx/sfx_09.wav) | whoosh | — | — |
| 243.65s | [试听](sfx/sfx_10.wav) | ding | — | — |
| 251.61s | [试听](sfx/sfx_11.wav) | pop | — | — |
| 251.94s | [试听](sfx/sfx_12.wav) | pop | — | — |
| 252.96s | [试听](sfx/sfx_13.wav) | pop | — | 切镜 |

</details>

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -19.8 dBFS，峰值 -0.4 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 6.7dB，镜头内 6.0dB）
- 人声占 82% 时长，基频约 294.0Hz
- 人声来源：TTS 配音（TTS 配音 64%，真人录音 27%，AI 视频原生对白（随画面生成） 9%）
  - 人声和背景声跨切点连续：整条旁白是后期单独配上去的（TTS 或真人配音）
- 速度也可能是 92.3/369.1 BPM；配乐占 91% 时长（0.0–251.11s）；段落变化点 5.5s, 24.5s, 117.0s, 121.0s, 126.5s, 132.5s, 244.0s, 248.0s；44% 的切点落在节拍上（随机约 39%）
- 配乐来源：待确认（现成曲库配乐 60%，AI 生成音乐 20%，现成知名歌曲 20%）
  - 音乐是给画面垫底的配乐：普通视频的配乐大概率来自现成曲库（先验）
  - 人声是说话/旁白而不是唱歌（持续音高占比 0.12）：属于「旁白 + BGM」的普通视频形式
  - 除了视频形式的先验和片尾形状这类弱证据，没有关于这段音乐本身的证据（没听出来源、没有平台音乐信息）：来源待确认，AI 生成的配乐在这里和曲库配乐分不开
  - 确认方法：在抖音/小红书原视频页面看音乐标签：显示歌名 → 现成曲目；显示「@作者创作的原声」→ 作者自己上传（MV 类多为 AI 歌）
  - 确认方法：用汽水音乐/QQ 音乐「听歌识曲」或 ACRCloud 识别：识别得到就是现成歌曲
- 音效来源：音效库/剪辑软件后期添加（音效库/剪辑软件后期添加 57%，AI 视频模型随画面生成（原生音频） 29%，实拍同期声 14%）

</details>

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL 等）时，设置 REA_VLM_BASE_URL、REA_VLM_API_KEY、REA_VLM_MODEL。配好后加 --vlm 重跑）：实拍 / AI / 3D 的区分只靠信号取证，建议配置多模态模型后加 --vlm 重跑，或由 agent 看图复核
- 镜头 #1（0.0–2.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #2（2.3–3.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #3（3.0–3.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #4（3.7–4.3s）：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 镜头 #5（4.3–7.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（7.2–9.8s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #7（9.8–12.2s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #8（12.2–15.9s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #9（15.9–17.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #10（17.0–28.4s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #11（28.4–29.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #12（29.5–31.8s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #13（31.8–55.6s）：代码/模板渲染 只有 59% 置信，次选 AI 生成视频
- 镜头 #13（31.8–55.6s）：嵌入视频片段、照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #14（55.6–59.4s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #15（59.4–89.4s）：代码/模板渲染 只有 55% 置信，次选 AI 生成视频
- 镜头 #15（59.4–89.4s）：嵌入视频片段、照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #16（89.4–92.3s）：代码/模板渲染 只有 40% 置信，次选 AI 生成视频
- 镜头 #16（89.4–92.3s）：嵌入视频片段、照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #17（92.3–96.5s）：代码/模板渲染 只有 34% 置信，次选 AI 生成视频
- 镜头 #17（92.3–96.5s）：嵌入视频片段、照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #18（96.5–103.2s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #19（103.2–110.8s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #20（110.8–134.0s）：代码/模板渲染 只有 56% 置信，次选 AI 生成视频
- 镜头 #20（110.8–134.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #21（134.0–148.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #22（148.2–155.6s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #23（155.6–162.4s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #24（162.4–164.0s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #25（164.0–171.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #26（171.7–184.1s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #27（184.1–196.0s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #28（196.0–196.3s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #29（196.3–196.7s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #30（196.7–200.3s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #31（200.3–201.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #32（201.0–202.2s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #33（202.2–214.4s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #35（218.6–220.3s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #36（220.3–221.2s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #37（221.2–221.7s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #38（221.7–222.5s）：代码/模板渲染 只有 31% 置信，次选 AI 生成视频
- 镜头 #38（221.7–222.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #39（222.5–238.4s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #40（238.4–239.1s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #41（239.1–242.0s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #42（242.0–243.3s）：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 镜头 #43（243.3–245.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #44（245.7–246.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #45（246.3–247.0s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #46（247.0–247.7s）：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 镜头 #47（247.7–250.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #48（250.5–253.1s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 声音没有 AI 听过：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（60%），确认方法见「声音」
- 贴纸 / 动图 6 处需要看图确认是不是后期贴的（截图在 packaging/）：sticker_04 97.9s、sticker_07 165.9s、sticker_08 165.9s、sticker_09 192.0s、sticker_10 193.7s、sticker_11 194.7s

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「AI 剧情短片」。按下面的顺序做，每步要的细节在后面对应的小节里。另有 42% 的时长是「动效科普 / 数据动画」，步骤里一起列了。

1. **写内容**：照分镜表的 49 个镜头逐镜写自己的画面
2. **备素材**：画面里的真实素材（实拍视频素材）要拿到原文件，清单见「要准备的素材」
3. **补提示词**：这次没开看图，生成单元里的镜头描述是空的；先让 agent 看图补写
4. **AI 生成**：18 次生成（共 136 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
5. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
6. **实拍镜头**：8 个镜头要自己拍，机位和布光见下方「拍摄」
7. **动效画面**：让 agent 出一版能改的工程，在它上面换文字和画面，不要从零写；第一版只是起点，和原片差在哪见「代码合成」
8. **配音**：原片是 TTS 配音；自己录或用 TTS 配
9. **剪辑**：按分镜表的顺序和时长剪，原片 49 个镜头、平均 5.2 秒一刀；44 处转场在「剪辑」
10. **字幕和花字**：贴纸/动图 1 处；时间和样式在「剪辑包装层」
11. **配乐**：找同速度、同情绪的曲子（来源待确认，约 185 BPM，F 大调）
12. **音效**：13 处，按「声音」里的时间点从音效库找同类的放上
13. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #1–#3、#43–#45（成片 7.33s）
- 布光：侧前方主光 + 补光（标准布光），主光画面左侧偏前方，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 固定/拉/推：镜头 #1–#3、#43–#45，成片 7.33s，建议拍 19.3s

**S2**：镜头 #6、#48（成片 5.27s）
- 布光：正面柔光（平光），主光正面，偏冷（日光/冷白 LED）
- 机位 中景 · 固定机位（三脚架/支架/放在桌上） · 固定：镜头 #6、#48，成片 5.27s，建议拍 9.3s

器材（按测得的光线推的）：
- 桌面正上方/镜头后方放一盏大柔光灯（或两盏左右对称 45°）
- 白色桌面或白卡反光，阴影会更淡

### AI 生成

**分 18 次生成，共 136 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8、G9、G10、G11、G12、G13、G14、G15、G16、G17 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #4、#5 | 3.7–7.2s | 生成 4s，剪到 3.5s | 参考图 |
| G2 | #7、#8、#12 | 9.8–15.9s、29.5–31.8s | 生成 9s，剪到 8.4s | 参考图 |
| G3 | #14 | 55.6–59.4s | 3.8s | 参考图 |
| G4 | #18 | 96.5–103.2s | 6.6s | 参考图 |
| G5 | #19 | 103.2–110.8s | 7.7s | 参考图 |
| G6 | #21 | 134.0–148.2s | 生成 15s，剪到 14.2s | 参考图 |
| G7 | #22 | 148.2–155.6s | 生成 8s，剪到 7.5s | 参考图 |
| G8 | #23、#24 | 155.6–164.0s | 生成 9s，剪到 8.4s | 参考图 |
| G9 | #25 | 164.0–171.7s | 7.7s | 参考图 |
| G10 | #26 | 171.7–184.1s | 生成 13s，剪到 12.4s | 参考图 |
| G11 | #27 | 184.1–196.0s | 11.9s | 参考图 |
| G12 | #28、#30 | 196.0–196.3s、196.7–200.3s | 3.9s | 参考图 |
| G13 | #33 | 202.2–214.4s | 生成 13s，剪到 12.1s | 参考图 |
| G14 | #35–#37 | 218.6–221.7s | 生成 4s，剪到 3.1s | 参考图 |
| G15 | #39 | 222.5–238.4s | 15.9s（2 次） | 参考图 |
| G16 | #40–#42 | 238.4–243.3s | 4.9s | 参考图 |
| G17 | #46、#47 | 247.0–250.5s | 生成 4s，剪到 3.5s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播建议单独 TTS 再混进去，方便改文案和卡时间

</details>

<details><summary>先做的图（27 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #4 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_004_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot004.png` |
| #5 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_005_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot005.png` |
| #7 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
| #8 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_008_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot008.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #14 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_014_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot014.png` |
| #18 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_018_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot018.png` |
| #19 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_019_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot019.png` |
| #21 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_021_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot021.png` |
| #22 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_022_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot022.png` |
| #23 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_023_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot023.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |
| #25 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_025_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot025.png` |
| #26 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_026_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot026.png` |
| #27 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_027_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot027.png` |
| #28 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_028_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot028.png` |
| #30 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_030_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot030.png` |
| #33 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_033_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot033.png` |
| #35 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_035_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot035.png` |
| #36 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_036_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot036.png` |
| #37 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_037_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot037.png` |
| #39 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_039_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot039.png` |
| #40 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_040_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot040.png` |
| #41 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_041_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot041.png` |
| #42 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_042_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot042.png` |
| #46 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_046_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot046.png` |
| #47 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_047_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot047.png` |

- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部右侧，镜头拉
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#7 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面左侧，镜头推
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中
- **#14 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中
- **#18 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#19 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#21 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#22 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#23 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#25 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中
- **#26 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中
- **#27 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#28 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#30 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#33 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#35 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#36 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#37 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#39 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#40 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#41 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#42 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#46 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部右侧，镜头拉
- **#47 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧

</details>

<details><summary>G1 · 镜头 #4、#5 · 3.5s</summary>

- 参考图：原片镜头 #4、#5 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.667, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #7、#8、#12 · 8.4s</summary>

- 参考图：原片镜头 #7、#8、#12 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.367, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:06.134, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #14 · 3.8s</summary>

- 参考图：原片镜头 #14 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #18 · 6.6s</summary>

- 参考图：原片镜头 #18 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #19 · 7.7s</summary>

- 参考图：原片镜头 #19 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #21 · 14.2s</summary>

- 参考图：原片镜头 #21 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #22 · 7.5s</summary>

- 参考图：原片镜头 #22 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #23、#24 · 8.4s</summary>

- 参考图：原片镜头 #23、#24 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:06.733, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · 镜头 #25 · 7.7s</summary>

- 参考图：原片镜头 #25 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G10 · 镜头 #26 · 12.4s</summary>

- 参考图：原片镜头 #26 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G11 · 镜头 #27 · 11.9s</summary>

- 参考图：原片镜头 #27 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G12 · 镜头 #28、#30 · 3.9s</summary>

- 参考图：原片镜头 #28、#30 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.333, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G13 · 镜头 #33 · 12.1s</summary>

- 参考图：原片镜头 #33 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G14 · 镜头 #35–#37 · 3.1s</summary>

- 参考图：原片镜头 #35、#36、#37 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.733, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.666, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G15 · 镜头 #39 · 15.9s</summary>

- 参考图：原片镜头 #39 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G16 · 镜头 #40–#42 · 4.9s</summary>

- 参考图：原片镜头 #40、#41、#42 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.667, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.634, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G17 · 镜头 #46、#47 · 3.5s</summary>

- 参考图：原片镜头 #46、#47 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, neutral tones, background slightly soft.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.667, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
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

- 段1：镜头 #9–#11（15.9–29.5s）
- 段2：镜头 #13（31.8–55.6s）
- 段3：镜头 #15–#17（59.4–96.5s）
- 段4：镜头 #20（110.8–134.0s）
- 段5：镜头 #29（196.3–196.7s）
- 段6：镜头 #31、#32（200.3–202.2s）
- 段7：镜头 #34（214.4–218.6s）
- 段8：镜头 #38（221.7–222.5s）
- 段9：镜头 #49（253.1–256.1s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 矢量图形：SVG 图形 + interpolate()/spring() 关键帧，按画面量出位置和节奏
- 粒子/点云：Three.js 粒子系统（点按目标形状采样，形状间插值变形，加辉光后期），用 @remotion/three 逐帧渲染

粒子类镜头：每一镜粒子拼成什么形状、怎么动是复刻好坏的关键，章节牌、标注、数字等 HUD 文字用 HTML 层叠在上面，按下表逐镜做，不要所有镜头共用一个背景。

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #9 | 15.9–17.0s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #070508 · #252426 #2e2c2e #424242 #1d1b1d · 前景 #aa9980 #666058 #d1c7b1 #4d8da6 | — |
| #10 | 17.0–28.4s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #000204 · #242324 #2b2c30 #333d44 #4d4d4d · 前景 #3a3b3c #6d6b66 #1f6f92 #a6a9aa | — |
| #11 | 28.4–29.5s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #000204 · #242324 #2b2a2d #38393a #4f5150 · 前景 #877968 #484849 #cabca3 #1b7298 | — |
| #13 | 31.8–55.6s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #020305 · #242425 #353638 #435156 #706757 · 前景 #5d5a53 #9d8b76 #d1c3a9 #1e6f91 | — |
| #15 | 59.4–89.4s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #020305 · #242324 #2f2e30 #434543 #3e5d6c · 前景 #4b4b48 #8b7f71 #c1baab #1f7295 | — |
| #16 | 89.4–92.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、橙 | — |
| #17 | 92.3–96.5s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、青、蓝 | — |
| #20 | 110.8–134.0s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #09060a · #252426 #373737 #3f4f54 #6c6b64 · 前景 #5a5753 #958a7c #1f6e8f #cec6b7 | — |
| #29 | 196.3–196.7s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #000204 · #242526 #343536 #194858 #495250 · 前景 #706d65 #3c3e3d #1e6a89 #aaa9a7 | — |
| #31 | 200.3–201.0s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #000204 · #232425 #2f3031 #2d464f #4b5a58 · 前景 #6e6c67 #3b3b3b #1f6b88 #a7a7a6 | — |
| #32 | 201.0–202.2s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #000204 · #262527 #2d323b #1b1a1c #424c4b · 前景 #72706a #3e3e3d #1f6b88 #abaaa9 | — |
| #34 | 214.4–218.6s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #040205 · #0d0f13 #141a1d #1f2325 #2f3031 · 前景 #363738 #535456 #9d9ca0 | — |
| #38 | 221.7–222.5s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、青 | — |
| #49 | 253.1–256.1s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0a0f1c · #151525 #191d30 #2c2f3e #4f4e5a · 前景 #f9f6f6 #92898d #615f69 #c9bbb5 | — |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #9 | 15.9–17.0s | #070605 | #454a43，中心 (0.49, 0.57)，半径 0.29 | #525652 #728685 #c5c4be | 207 | 0.02 0.05 0.97 0.95 | 基本不动 |
| scene_02 | #10 | 17.0–28.4s | #080705 | #43484a，中心 (0.47, 0.63)，半径 0.32 | #487580 #3d3f3c #babab2 | 239 | 0.02 0.05 0.97 0.94 | 基本不动 |
| scene_03 | #11 | 28.4–29.5s | #070605 | #484c45，中心 (0.45, 0.59)，半径 0.29 | #2c4342 #687876 #bfc0bb | 251 | 0.02 0.05 0.97 0.94 | 基本不动 |
| scene_04 | #13 | 31.8–49.3s | #070605 | #978063，中心 (0.54, 0.43)，半径 0.19 | #746c5d #c7bb9f #267486 | 375 | 0.06 0.06 0.95 0.90 | 基本不动 |
| scene_05 | #13 | 49.3–55.6s | #070605 | #786d58，中心 (0.44, 0.47)，半径 0.18 | #595d54 #bdb39c #257f96 | 317 | 0.03 0.06 0.96 0.93 | 从上一场景变形过来 |
| scene_06 | #15 | 59.4–89.4s | #080705 | #615747，中心 (0.38, 0.55)，半径 0.24 | #575951 #b7b09f #267e96 | 323 | 0.03 0.05 0.97 0.94 | 基本不动 |
| scene_07 | #16 | 89.4–92.3s | #070605 | #987f62，中心 (0.54, 0.42)，半径 0.19 | #4d6665 #a49176 #d6cbaf | 338 | 0.05 0.06 0.95 0.90 | 基本不动 |
| scene_08 | #17 | 92.3–96.5s | #070605 | #978064，中心 (0.54, 0.43)，半径 0.18 | #736b5e #c8bca0 #277888 | 408 | 0.05 0.06 0.95 0.90 | 基本不动 |
| scene_09 | #20 | 110.8–134.0s | #070605 | #675e4e，中心 (0.40, 0.51)，半径 0.24 | #3c5e64 #8a8371 #cdc9ba | 365 | 0.03 0.05 0.96 0.94 | 基本不动 |
| scene_10 | #29 | 196.3–196.7s | #070605 | #424a4d，中心 (0.43, 0.65)，半径 0.32 | #50534c #277385 #afafa7 | 305 | 0.02 0.05 0.96 0.97 | — |
| scene_11 | #31 | 200.3–201.0s | #070605 | #434b4e，中心 (0.43, 0.66)，半径 0.32 | #4d534d #a7a7a1 #2b7d8f | 358 | 0.03 0.05 0.97 0.97 | 基本不动 |
| scene_12 | #32 | 201.0–202.2s | #0a0605 | #424b4f，中心 (0.42, 0.67)，半径 0.30 | #557779 #384240 #b5b6b0 | 345 | 0.03 0.05 0.97 0.97 | 基本不动 |
| scene_13 | #34 | 214.4–218.6s | #070605 | #353838，中心 (0.64, 0.65)，半径 0.20 | #3b403e #678281 #c4c9c9 | 469 | 0.05 0.06 0.96 0.96 | 基本不动 |
| scene_14 | #38 | 221.7–222.5s | #070605 | #848484，中心 (0.55, 0.45)，半径 0.19 | #999a98 #5f6761 #cccccb | 391 | 0.05 0.06 0.95 0.93 | 基本不动 |
| scene_15 | #49 | 253.1–256.1s | #0d1019 | #7a7b82，中心 (0.40, 0.42)，半径 0.12 | #f7f6f4 #b4adab #72676c | 49 | 0.26 0.12 0.71 0.90 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #9 15.9–17.0s · 2 个</summary>

![#9 15.9–17.0s](shots/shot_009_strip.jpg)

- 背景 #070508；其他主色 #252426 #2e2c2e #424242 #1d1b1d；前景（画上去的那层）#aa9980 #666058 #d1c7b1 #4d8da6
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#9 15.9–17.0s](shots/shot_009_elements.jpg)

1. 16.07–16.40s · 中（x 13%–87%，y 12%–88%） · 消失，向左移动，缓入缓出 · #5d5a4b · [截图](shots/shot_009_el_01.jpg)
2. 16.67–16.73s · 中（x 9%–69%，y 20%–96%） · 变化，瞬间 · #252322 · [截图](shots/shot_009_el_02.jpg)

</details>

<details class="ref"><summary>动效 #10 17.0–28.4s · 7 个</summary>

![#10 17.0–28.4s](shots/shot_010_strip.jpg)

- 背景 #000204；其他主色 #242324 #2b2c30 #333d44 #4d4d4d；前景（画上去的那层）#3a3b3c #6d6b66 #1f6f92 #a6a9aa
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#10 17.0–28.4s](shots/shot_010_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–29%，y 3%–99% · #3a3939 · [截图](shots/shot_010_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 29%–100%，y 3%–84% · #262426 · [截图](shots/shot_010_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 44%–50%，y 4%–7% · #6a6766 · [截图](shots/shot_010_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 36%–53%，y 56%–60% · #262426 · [截图](shots/shot_010_st_04.jpg)
- S5. 整镜不动：横线 · x 29%–100%，y 84%–99% · #262324 · [截图](shots/shot_010_st_05.jpg)
1. 17.53–17.60s · 中（x 29%–93%，y 8%–60%） · 变化，向上展开（描线/生长/擦除），瞬间 · #262426 · [截图](shots/shot_010_el_01.jpg)
2. 17.53–17.60s · 上（x 49%–60%，y 24%–40%） · 消失，瞬间 · #1e1c1e · [截图](shots/shot_010_el_02.jpg)
3. 23.87–23.93s · 上右（x 80%–98%，y 8%–56%） · 变化，瞬间 · #2b2a2c · [截图](shots/shot_010_el_03.jpg)
4. 23.87–23.93s · 中右（x 93%–100%，y 56%–60%） · 消失，瞬间 · #454345 · [截图](shots/shot_010_el_04.jpg)
5. 23.87–23.93s · 下（x 9%–96%，y 60%–92%） · 变化，瞬间 · #334850 · [截图](shots/shot_010_el_05.jpg)
6. 27.20–27.27s · 中（x 36%–64%，y 60%–68%） · 消失，瞬间 · #656365 · [截图](shots/shot_010_el_06.jpg)
7. 28.20–28.33s · 下（x 18%–91%，y 72%–88%） · 变化，由小放大，瞬间 · #2b292a · [截图](shots/shot_010_el_07.jpg)

</details>

<details class="ref"><summary>动效 #11 28.4–29.5s · 4 个</summary>

![#11 28.4–29.5s](shots/shot_011_strip.jpg)

- 背景 #000204；其他主色 #242324 #2b2a2d #38393a #4f5150；前景（画上去的那层）#877968 #484849 #cabca3 #1b7298
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#11 28.4–29.5s](shots/shot_011_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 44%–50%，y 4%–7% · #6a6766 · [截图](shots/shot_011_st_01.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 28.43–28.57s · 中（x 29%–80%，y 8%–60%） · 消失，瞬间 · #675c4d · [截图](shots/shot_011_el_01.jpg)
2. 28.57–28.97s · 中左（x 11%–22%，y 24%–56%） · 变化，向下移动，缓入缓出 · #867a5f · [截图](shots/shot_011_el_02.jpg)
3. 28.57–28.63s · 中（x 36%–64%，y 60%–68%） · 出现，瞬间 · #676567 · [截图](shots/shot_011_el_03.jpg)
4. 28.97–29.03s · 下（x 0%–98%，y 76%–92%） · 变化，瞬间 · #133739 · [截图](shots/shot_011_el_04.jpg)

</details>

<details class="ref"><summary>动效 #13 31.8–55.6s · 7 个</summary>

![#13 31.8–55.6s](shots/shot_013_strip.jpg)

- 背景 #020305；其他主色 #242425 #353638 #435156 #706757；前景（画上去的那层）#5d5a53 #9d8b76 #d1c3a9 #1e6f91
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#13 31.8–55.6s](shots/shot_013_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–38%，y 3%–60% · #262426 · [截图](shots/shot_013_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 71%–100%，y 3%–44% · #2e3434 · [截图](shots/shot_013_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 16%–100%，y 56%–84% · #262426 · [截图](shots/shot_013_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 40%–44%，y 56%–60% · #262426 · [截图](shots/shot_013_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 47%–64%，y 56%–60% · #262426 · [截图](shots/shot_013_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 0%–9%，y 64%–84% · #262426 · [截图](shots/shot_013_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–9%，y 84%–99% · #262324 · [截图](shots/shot_013_st_07.jpg)
- S8. 整镜不动：横线 · x 16%–100%，y 84%–99% · #262324 · [截图](shots/shot_013_st_08.jpg)
1. 34.13–52.13s · 上右（x 71%–76%，y 12%–52%） · 变化，先快后慢 · #091013 · [截图](shots/shot_013_el_01.jpg)
2. 39.27–39.33s · 上左（x 4%–27%，y 16%–48%） · 变化，瞬间 · #485350 · [截图](shots/shot_013_el_02.jpg)
3. 44.93–45.07s · 下左（x 11%–16%，y 60%–100%） · 变化，瞬间 · #26363a · [截图](shots/shot_013_el_03.jpg)
4. 51.27–51.33s · 中右（x 80%–100%，y 12%–60%） · 变化，瞬间 · #262426 · [截图](shots/shot_013_el_04.jpg)
5. 51.93–52.60s · 上（x 29%–82%，y 8%–56%） · 变化，向左移动，缓入缓出 · #3c3e37 · [截图](shots/shot_013_el_05.jpg)
6. 53.47–53.60s · 中（x 36%–64%，y 44%–68%） · 变化，瞬间 · #504e50 · [截图](shots/shot_013_el_06.jpg)
7. 54.07–54.13s · 中（x 33%–56%，y 20%–52%） · 变化，瞬间 · #8d795e · [截图](shots/shot_013_el_07.jpg)

</details>

<details class="ref"><summary>动效 #15 59.4–89.4s · 9 个</summary>

![#15 59.4–89.4s](shots/shot_015_strip.jpg)

- 背景 #020305；其他主色 #242324 #2f2e30 #434543 #3e5d6c；前景（画上去的那层）#4b4b48 #8b7f71 #c1baab #1f7295
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#15 59.4–89.4s](shots/shot_015_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–36%，y 3%–99% · #383b3b · [截图](shots/shot_015_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 16%–18%，y 64%–72% · #262426 · [截图](shots/shot_015_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 24%–27%，y 64%–72% · #262426 · [截图](shots/shot_015_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 16%–18%，y 88%–99% · #262324 · [截图](shots/shot_015_st_04.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 60.10–81.03s · 中右（x 80%–100%，y 8%–60%） · 变化，向下移动，缓入缓出 · #323032 · [截图](shots/shot_015_el_01.jpg)
2. 61.23–80.97s · 中右（x 80%–87%，y 40%–56%） · 出现，向左移入，缓入缓出 · #3a393c · [截图](shots/shot_015_el_02.jpg)
3. 62.70–80.97s · 中右（x 80%–100%，y 12%–60%） · 变化，缓入缓出 · #2c2a2c · [截图](shots/shot_015_el_03.jpg)
4. 68.30–68.37s · 上（x 53%–56%，y 12%–52%） · 消失，瞬间 · #494b45 · [截图](shots/shot_015_el_04.jpg)
5. 70.57–70.63s · 上（x 64%–67%，y 12%–52%） · 消失，瞬间 · #110f11 · [截图](shots/shot_015_el_05.jpg)
6. 85.90–85.97s · 中（x 33%–67%，y 60%–68%） · 出现，瞬间 · #686668 · [截图](shots/shot_015_el_06.jpg)
7. 85.97–89.23s · 下右（x 69%–80%，y 64%–88%） · 变化，由小放大，缓入缓出 · #423e40 · [截图](shots/shot_015_el_07.jpg)
8. 87.10–87.17s · 上（x 62%–64%，y 12%–52%） · 出现，瞬间 · #131113 · [截图](shots/shot_015_el_08.jpg)
9. 87.90–87.97s · 上（x 33%–51%，y 8%–56%） · 变化，瞬间 · #6b5a48 · [截图](shots/shot_015_el_09.jpg)

</details>

<details class="ref"><summary>动效 #16 89.4–92.3s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #17 92.3–96.5s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #20 110.8–134.0s · 10 个</summary>

![#20 110.8–134.0s](shots/shot_020_strip.jpg)

- 背景 #09060a；其他主色 #252426 #373737 #3f4f54 #6c6b64；前景（画上去的那层）#5a5753 #958a7c #1f6e8f #cec6b7
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#20 110.8–134.0s](shots/shot_020_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–38%，y 3%–99% · #3c4141 · [截图](shots/shot_020_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 71%–100%，y 3%–12% · #546c6b · [截图](shots/shot_020_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 93%–98%，y 36%–40% · #262426 · [截图](shots/shot_020_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 40%–100%，y 44%–72% · #262426 · [截图](shots/shot_020_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 24%–36%，y 80%–84% · #85735f · [截图](shots/shot_020_st_05.jpg)
- S6. 整镜不动：横线 · x 24%–100%，y 84%–99% · #262324 · [截图](shots/shot_020_st_06.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 118.43–133.17s · 上（x 42%–73%，y 8%–52%） · 变化，向左展开（描线/生长/擦除），缓入缓出 · #473f3e · [截图](shots/shot_020_el_01.jpg)
2. 119.23–133.10s · 中（x 60%–71%，y 20%–52%） · 变化，缓入缓出 · #413c3c · [截图](shots/shot_020_el_02.jpg)
3. 131.03–131.43s · 上左（x 31%–33%，y 8%–52%） · 变化，先快后慢 · #262426 · [截图](shots/shot_020_el_03.jpg)
4. 131.30–131.43s · 上左（x 29%–31%，y 8%–52%） · 变化，瞬间 · #373737 · [截图](shots/shot_020_el_04.jpg)
5. 132.37–132.43s · 上右（x 76%–100%，y 8%–56%） · 变化，瞬间 · #2d2b2d · [截图](shots/shot_020_el_05.jpg)
6. 132.37–132.57s · 下（x 13%–69%，y 56%–80%） · 变化，向右展开（描线/生长/擦除），缓入缓出 · #38484c · [截图](shots/shot_020_el_06.jpg)
7. 132.37–132.43s · 中右（x 93%–100%，y 56%–60%） · 出现，瞬间 · #444244 · [截图](shots/shot_020_el_07.jpg)
8. 133.10–133.17s · 上右（x 62%–76%，y 8%–12%） · 消失，瞬间 · #9e856c · [截图](shots/shot_020_el_08.jpg)
9. 133.17–133.83s · 下（x 0%–100%，y 60%–92%） · 变化，向右移动，缓入缓出 · #343235 · [截图](shots/shot_020_el_09.jpg)
10. 133.43–133.50s · 下右（x 93%–100%，y 72%–76%） · 出现，瞬间 · #353335 · [截图](shots/shot_020_el_10.jpg)

</details>

<details class="ref"><summary>动效 #29 196.3–196.7s · 1 个</summary>

![#29 196.3–196.7s](shots/shot_029_strip.jpg)

- 背景 #000204；其他主色 #242526 #343536 #194858 #495250；前景（画上去的那层）#706d65 #3c3e3d #1e6a89 #aaa9a7
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#29 196.3–196.7s](shots/shot_029_elements.jpg)

1. 196.40–196.47s · 中左（x 18%–40%，y 56%–64%） · 变化，瞬间 · #262426 · [截图](shots/shot_029_el_01.jpg)

</details>

<details class="ref"><summary>动效 #31 200.3–201.0s · 1 个</summary>

![#31 200.3–201.0s](shots/shot_031_strip.jpg)

- 背景 #000204；其他主色 #232425 #2f3031 #2d464f #4b5a58；前景（画上去的那层）#6e6c67 #3b3b3b #1f6b88 #a7a7a6
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#31 200.3–201.0s](shots/shot_031_elements.jpg)

- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 200.90–200.97s · 上（x 33%–76%，y 8%–56%） · 出现，瞬间 · #50606c · [截图](shots/shot_031_el_01.jpg)

</details>

<details class="ref"><summary>动效 #32 201.0–202.2s · 2 个</summary>

![#32 201.0–202.2s](shots/shot_032_strip.jpg)

- 背景 #000204；其他主色 #262527 #2d323b #1b1a1c #424c4b；前景（画上去的那层）#72706a #3e3e3d #1f6b88 #abaaa9
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#32 201.0–202.2s](shots/shot_032_elements.jpg)

- 持续运动层：3% 的画面整镜都在动（x 38%–98%，y 60%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 201.07–201.13s · 中（x 31%–38%，y 60%–68%） · 消失，瞬间 · #6a686a · [截图](shots/shot_032_el_01.jpg)
2. 201.07–201.13s · 中（x 62%–69%，y 60%–68%） · 消失，瞬间 · #5e5c5e · [截图](shots/shot_032_el_02.jpg)

</details>

<details class="ref"><summary>动效 #34 214.4–218.6s · 3 个</summary>

![#34 214.4–218.6s](shots/shot_034_strip.jpg)

- 背景 #040205；其他主色 #0d0f13 #141a1d #1f2325 #2f3031；前景（画上去的那层）#363738 #535456 #9d9ca0
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#34 214.4–218.6s](shots/shot_034_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 75%–95%，y 3%–11% · #2e3130 · [截图](shots/shot_034_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–27%，y 4%–49% · #373538 · [截图](shots/shot_034_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 16%–26%，y 7%–15% · #252325 · [截图](shots/shot_034_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 58%–76%，y 10%–76% · #444244 · [截图](shots/shot_034_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 7%–61%，y 22%–99% · #272d2e · [截图](shots/shot_034_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 94%–100%，y 22%–29% · #16474b · [截图](shots/shot_034_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 81%–93%，y 26%–47% · #2c2c2e · [截图](shots/shot_034_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 60%–99%，y 84%–99% · #4c5254 · [截图](shots/shot_034_st_08.jpg)
- 持续运动层：2% 的画面整镜都在动（x 40%–100%，y 32%–92%），如漂移的渐变、粒子流、辉光呼吸
1. 215.70–215.77s · 中（x 40%–60%，y 12%–88%） · 变化，瞬间 · #252325 · [截图](shots/shot_034_el_01.jpg)
2. 216.43–216.57s · 中（x 38%–62%，y 24%–96%） · 变化，向下移动，瞬间 · #4e4f53 · [截图](shots/shot_034_el_02.jpg)
3. 218.43–218.50s · 下（x 40%–51%，y 84%–88%） · 消失，瞬间 · #2c6c6f · [截图](shots/shot_034_el_03.jpg)

</details>

<details class="ref"><summary>动效 #38 221.7–222.5s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #49 253.1–256.1s · 0 个</summary>

![#49 253.1–256.1s](shots/shot_049_strip.jpg)

- 背景 #0a0f1c；其他主色 #151525 #191d30 #2c2f3e #4f4e5a；前景（画上去的那层）#f9f6f6 #92898d #615f69 #c9bbb5
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#49 253.1–256.1s](shots/shot_049_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #f2dfd6 · [截图](shots/shot_049_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 48%–64%，y 47%–55% · #9394a0 · [截图](shots/shot_049_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #74747e · [截图](shots/shot_049_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 剪辑

- 按「分镜表」的顺序和时长剪
- 手法：教程(屏幕录制为主)，教四分屏开场包装；非成片逐镜
- 节奏：每分钟 11.2 刀，实拍镜头平均 1.58s；机位/场景 4 个；同机位跳切 0 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 95%；100% 的切点落在说话停顿处（剪气口）；转场 模糊转场×3、硬切×4、跳剪×41

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 7.2–7.2s | #6 | 模糊转场 |
| 9.8–10.1s | #7 | 模糊转场，0.3 秒 |
| 250.5–250.5s | #48 | 模糊转场 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:02.333 · 实拍；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.6:1（相差 0.7 档）；柔光（明暗过渡宽）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 67%，AI 生成视频 21%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.62、用色 249 种、平坦块 0%
  - 时域噪声 1.33、逐像素不变比例 22%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#2 00:02.333–00:03.000 · 实拍 + 代码/剪辑叠加（图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.0:1（相差 0.0 档）；柔光（几乎没有明暗分界）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 50%，AI 生成视频 38%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=2.17、用色 281 种、平坦块 2%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#3 00:03.000–00:03.667 · 实拍 + 代码/剪辑叠加（图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.3 档）；柔光（几乎没有明暗分界）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 47%，AI 生成视频 39%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.51、用色 279 种、平坦块 3%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#4 00:03.667–00:04.333 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 34%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.01、用色 172 种、平坦块 4%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#5 00:04.333–00:07.167 · AI 生成视频</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 33%，3D 渲染 14%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.67、用色 123 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#6 00:07.167–00:09.800 · 实拍 + 代码/剪辑叠加（图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；固定机位（三脚架/支架/放在桌上）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（明暗过渡宽）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 44%，AI 生成视频 44%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=2.13、用色 335 种、平坦块 0%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#7 00:09.800–00:12.167 · AI 生成视频</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 39%，实拍 32%，影视片段 11%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.71、用色 176 种、平坦块 12%
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#8 00:12.167–00:15.933 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 22%，影视片段 12%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.10、用色 224 种、平坦块 11%
  - 背景 96% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#9 00:15.933–00:17.000 · 代码/模板渲染</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 69%，3D 渲染 14%，AI 生成视频 5%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 49%、95% 像素仅用 14 种颜色、横竖直边 33%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#10 00:17.000–00:28.367 · 代码/模板渲染</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 84%，3D 渲染 8%，AI 生成视频 2%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 44%、95% 像素仅用 30 种颜色、横竖直边 43%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#11 00:28.367–00:29.500 · 代码/模板渲染</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 82%，3D 渲染 9%，AI 生成视频 2%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 43%、95% 像素仅用 26 种颜色、横竖直边 38%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#12 00:29.500–00:31.800 · AI 生成视频</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，代码/模板渲染 28%，影视片段 11%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（22%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#13 00:31.800–00:55.633 · 代码/模板渲染</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：38.37s、52.13s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 59%，AI 生成视频 20%，3D 渲染 13%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：嵌入视频片段、照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 41%、95% 像素仅用 42 种颜色、横竖直边 29%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（16%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#14 00:55.633–00:59.433 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：56.60s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，代码/模板渲染 29%，影视片段 11%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（19%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#15 00:59.433–01:29.400 · 代码/模板渲染</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 55%，AI 生成视频 16%，实拍 13%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：嵌入视频片段、照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 36%、95% 像素仅用 86 种颜色、横竖直边 34%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#16 01:29.400–01:32.300 · 代码/模板渲染</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 40%，AI 生成视频 25%，实拍 20%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：嵌入视频片段、照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#17 01:32.300–01:36.533 · 代码/模板渲染</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：94.30s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 34%，AI 生成视频 29%，实拍 24%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：嵌入视频片段、照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#18 01:36.533–01:43.167 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面左侧偏前方；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 55%，代码/模板渲染 21%，影视片段 13%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 151 种、平坦块 23%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（20%，周期 4）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#19 01:43.167–01:50.833 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面左侧偏前方；中等柔度；色调偏冷
- 镜头内动效节拍：107.67s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 45%，代码/模板渲染 32%，影视片段 10%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（17%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#20 01:50.833–02:13.967 · 代码/模板渲染</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：118.97s、130.73s、132.37s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 56%，AI 生成视频 24%，3D 渲染 13%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 34%、95% 像素仅用 51 种颜色、横竖直边 30%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（16%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#21 02:13.967–02:28.167 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：134.77s、135.83s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，代码/模板渲染 28%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.28、用色 170 种、平坦块 21%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#22 02:28.167–02:35.633 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 50%，代码/模板渲染 25%，影视片段 12%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（16%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#23 02:35.633–02:42.367 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：158.30s、160.63s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 53%，代码/模板渲染 23%，影视片段 12%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 182 种、平坦块 24%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（21%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#24 02:42.367–02:44.000 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 53%，代码/模板渲染 22%，影视片段 12%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 177 种、平坦块 25%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（14%，周期 4）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#25 02:44.000–02:51.733 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：164.70s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，代码/模板渲染 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.37、用色 197 种、平坦块 20%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#26 02:51.733–03:04.100 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：176.93s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 55%，代码/模板渲染 20%，影视片段 13%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 175 种、平坦块 23%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（19%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#27 03:04.100–03:16.000 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：185.10s、193.40s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 54%，代码/模板渲染 21%，影视片段 13%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 173 种、平坦块 24%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（14%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#28 03:16.000–03:16.333 · AI 生成视频</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，实拍 25%，代码/模板渲染 14%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.17、用色 130 种、平坦块 20%
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#29 03:16.333–03:16.700 · 代码/模板渲染</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 68%，3D 渲染 12%，AI 生成视频 7%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 41%、95% 像素仅用 56 种颜色、横竖直边 36%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#30 03:16.700–03:20.300 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；中等柔度；色调偏冷
- 镜头内动效节拍：198.17s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 54%，代码/模板渲染 22%，影视片段 13%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.21、用色 130 种、平坦块 23%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（20%，周期 4）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#31 03:20.300–03:21.000 · 代码/模板渲染</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 64%，AI 生成视频 11%，3D 渲染 10%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 37%、95% 像素仅用 69 种颜色、横竖直边 35%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#32 03:21.000–03:22.233 · 代码/模板渲染</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 65%，AI 生成视频 10%，3D 渲染 10%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 36%、95% 像素仅用 68 种颜色、横竖直边 36%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#33 03:22.233–03:34.367 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_033](shots/shot_033.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 60%，代码/模板渲染 15%，影视片段 14%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 128 种、平坦块 17%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（21%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#34 03:34.367–03:38.567 · 代码/模板渲染</summary>

![shot_034](shots/shot_034.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 70%，AI 生成视频 19%，3D 渲染 5%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 28%，每百个亮像素 13 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 25%、95% 像素仅用 23 种颜色、横竖直边 33%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（22%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#35 03:38.567–03:40.300 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_035](shots/shot_035.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，实拍 25%，代码/模板渲染 23%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 110 种、平坦块 19%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#36 03:40.300–03:41.233 · AI 生成视频</summary>

![shot_036](shots/shot_036.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 55%，代码/模板渲染 30%，3D 渲染 7%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（22%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#37 03:41.233–03:41.700 · AI 生成视频</summary>

![shot_037](shots/shot_037.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面左侧（侧光）；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 43%，代码/模板渲染 20%，实拍 16%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.01、用色 152 种、平坦块 19%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#38 03:41.700–03:42.467 · 代码/模板渲染</summary>

![shot_038](shots/shot_038.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 31%，AI 生成视频 30%，实拍 25%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 79 种、平坦块 17%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#39 03:42.467–03:58.400 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_039](shots/shot_039.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：223.30s、229.03s、236.27s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 66%，影视片段 15%，代码/模板渲染 10%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.64、用色 181 种、平坦块 16%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（21%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）、素材是 24/25fps 源（电影、电视剧的帧率；AI 视频也常是这个帧率）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#40 03:58.400–03:59.067 · AI 生成视频</summary>

![shot_040](shots/shot_040.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面左侧（侧光）；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，实拍 26%，代码/模板渲染 21%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.89、用色 135 种、平坦块 20%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#41 03:59.067–04:02.033 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_041](shots/shot_041.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧（侧光）；中等柔度；色调偏冷
- 镜头内动效节拍：239.70s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 33%，实拍 27%，代码/模板渲染 19%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.90、用色 154 种、平坦块 18%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#42 04:02.033–04:03.333 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_042](shots/shot_042.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 29%，代码/模板渲染 26%，实拍 24%（deterministic）
- ⚠️ 待确认：AI 生成视频还是影视片段待确认：画面嵌在上下或左右的黑边里（影视解说常见的版式）；剪进来的影视剧画面和AI 生成视频在像素上分不开，需要看图（认得出的演员或剧集、台标、群演和布景的规模）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.48、用色 109 种、平坦块 20%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 影视片段线索：画面嵌在上下或左右的黑边里（影视解说常见的版式）。这些只说明可能是剪进来的影视剧画面，和 AI 视频、自己拍的实拍在像素上分不开，要看图确认
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容
  - 画面嵌在黑边里（画面框 x0% y7% 宽100% 高91%），画面统计只在框内测量

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#43 04:03.333–04:05.667 · 实拍；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_043](shots/shot_043.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面左侧偏前方；光比约 1.5:1（相差 0.6 档）；硬光（明暗分界清楚）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 68%，AI 生成视频 21%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.65、用色 250 种、平坦块 0%
  - 时域噪声 1.33、逐像素不变比例 23%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#44 04:05.667–04:06.333 · 实拍 + 代码/剪辑叠加（图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_044](shots/shot_044.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.0:1（相差 0.0 档）；柔光（几乎没有明暗分界）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 49%，AI 生成视频 38%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=2.05、用色 280 种、平坦块 4%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#45 04:06.333–04:07.000 · 实拍 + 代码/剪辑叠加（图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_045](shots/shot_045.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.3 档）；柔光（几乎没有明暗分界）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 45%，AI 生成视频 40%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.41、用色 278 种、平坦块 5%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#46 04:07.000–04:07.667 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_046](shots/shot_046.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 53%，实拍 30%，3D 渲染 7%（deterministic）
- ⚠️ 待确认：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.92、用色 172 种、平坦块 5%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#47 04:07.667–04:10.500 · AI 生成视频</summary>

![shot_047](shots/shot_047.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 33%，3D 渲染 14%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.67、用色 119 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#48 04:10.500–04:13.133 · 实拍 + 代码/剪辑叠加（图形贴片、动态贴纸/GIF）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_048](shots/shot_048.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；固定机位（三脚架/支架/放在桌上）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（明暗过渡宽）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 44%，AI 生成视频 44%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=2.14、用色 335 种、平坦块 0%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#49 04:13.133–04:16.133 · 代码/模板渲染 + 代码/剪辑叠加（动态贴纸/GIF）</summary>

![shot_049](shots/shot_049.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 79%，AI 生成视频 9%，屏幕录制/截图 7%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（亮部平滑过渡只占 29%，每百个亮像素 16 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 4%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 76%、95% 像素仅用 9 种颜色、横竖直边 29%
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
