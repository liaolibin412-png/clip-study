# 这条视频是怎么做的：douyin_7705380603218201865.mp4

**怎么做的**：混合制作：代码/模板渲染 59% + AI 生成视频 24% + 3D 渲染 15% + 实拍 2%

- 2:54 · 横屏 16:9 · 63 个镜头，平均 2.8 秒一个
- 判断可靠度 52%，依据：工具测量
- ⚠️ **画面还没经过看图模型**：实拍 / AI / 3D / 代码渲染只靠像素统计，平台转码后经常整体判错。先开 VLM 或让 agent 看图复核，再按这份报告去复刻
- ⚠️ 有 56 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | 代码/模板渲染 25 镜（59%）、AI 生成视频 19 镜（24%），待确认、3D 渲染 16 镜（15%）、实拍 3 镜（2%），待确认；含真实素材 3 镜（2%） | 分 3 个场景拍；AI 分 13 次生成；录屏 / 代码做动效 |
| **后期包装** | 贴纸/动图 动态贴纸/GIF 1 处；可能的音效卡点（信号候选，待确认）：切镜 5 处 | 导出 `packaging/timeline.json` 对齐时间轴 |
| **声音配置** | 人声（TTS 配音）、音效 25 处 | 人声：TTS 配音；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 2.2s | — | 固定（主体在动） | 3D 渲染 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:02.2 · 1.7s | — | 固定（主体在动） | 3D 渲染 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:03.9 · 1.2s | — | 平滑运镜 | 实拍 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:05.2 · 0.9s | — | 固定（主体在动） | AI 生成视频 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:06.0 · 2.0s | — | 固定 | 代码/模板渲染 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:08.0 · 1.6s | — | 平滑运镜 | AI 生成视频 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:09.6 · 1.3s | — | 平滑运镜 | 实拍 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:10.9 · 1.5s | — | 固定 | AI 生成视频 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:12.4 · 1.0s | — | 固定 | 3D 渲染 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:13.4 · 0.4s | — | 固定 | AI 生成视频 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:13.8 · 0.5s | — | 固定 | AI 生成视频 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:14.3 · 0.5s | — | 固定（主体在动） | AI 生成视频 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:14.8 · 1.6s | — | 平滑运镜 | 3D 渲染 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:16.4 · 0.7s | — | 平滑运镜 | 代码/模板渲染 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:17.1 · 0.8s | — | 固定 | 3D 渲染 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:17.9 · 0.6s | — | 平滑运镜 | AI 生成视频 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:18.5 · 0.5s | — | 固定 | 3D 渲染 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:19.0 · 0.3s | — | 固定（主体在动） | AI 生成视频 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:19.3 · 0.5s | — | 固定 | 3D 渲染 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:19.8 · 0.5s | — | 固定 | 代码/模板渲染 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:20.3 · 1.9s | — | 固定（主体在动） | AI 生成视频 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:22.2 · 0.7s | — | 固定 | 代码/模板渲染 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:22.8 · 0.2s | — | 固定 | AI 生成视频 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:23.1 · 0.7s | — | 固定 | AI 生成视频 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:23.8 · 1.7s | — | 固定 | 代码/模板渲染 |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:25.5 · 3.5s | — | 固定 | 代码/模板渲染 |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:29.0 · 12.6s | — | 固定 | 代码/模板渲染 |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:41.6 · 10.0s | — | 固定 | 代码/模板渲染 |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:51.6 · 9.0s | — | 固定 | 代码/模板渲染 |
| 30 | ![#30](shots/shot_030_first.jpg) | 1:00.7 · 2.9s | — | 平滑运镜 | 3D 渲染 |
| 31 | ![#31](shots/shot_031_first.jpg) | 1:03.6 · 0.6s | — | 固定（主体在动） | 3D 渲染 |
| 32 | ![#32](shots/shot_032_first.jpg) | 1:04.1 · 0.7s | — | 平滑运镜 | 3D 渲染 |
| 33 | ![#33](shots/shot_033_first.jpg) | 1:04.8 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 34 | ![#34](shots/shot_034_first.jpg) | 1:05.3 · 0.8s | — | 固定（主体在动） | AI 生成视频 |
| 35 | ![#35](shots/shot_035_first.jpg) | 1:06.1 · 0.6s | — | 固定 | 3D 渲染 |
| 36 | ![#36](shots/shot_036_first.jpg) | 1:06.7 · 0.6s | — | 固定 | 3D 渲染 |
| 37 | ![#37](shots/shot_037_first.jpg) | 1:07.3 · 1.6s | — | 固定（主体在动） | 代码/模板渲染 |
| 38 | ![#38](shots/shot_038_first.jpg) | 1:08.9 · 2.0s | — | 固定 | 代码/模板渲染 |
| 39 | ![#39](shots/shot_039_first.jpg) | 1:10.9 · 1.9s | — | 固定 | 代码/模板渲染 |
| 40 | ![#40](shots/shot_040_first.jpg) | 1:12.8 · 1.5s | — | 固定 | 代码/模板渲染 |
| 41 | ![#41](shots/shot_041_first.jpg) | 1:14.3 · 4.0s | — | 固定 | 代码/模板渲染 |
| 42 | ![#42](shots/shot_042_first.jpg) | 1:18.3 · 5.3s | — | 平滑运镜 | 代码/模板渲染 |
| 43 | ![#43](shots/shot_043_first.jpg) | 1:23.5 · 3.1s | — | 固定（主体在动） | AI 生成视频 |
| 44 | ![#44](shots/shot_044_first.jpg) | 1:26.7 · 3.2s | — | 固定 | 代码/模板渲染 |
| 45 | ![#45](shots/shot_045_first.jpg) | 1:29.9 · 2.3s | — | 手持晃动 | 代码/模板渲染 |
| 46 | ![#46](shots/shot_046_first.jpg) | 1:32.2 · 1.2s | — | 平滑运镜 | 实拍 |
| 47 | ![#47](shots/shot_047_first.jpg) | 1:33.3 · 1.3s | — | 固定 | 代码/模板渲染 |
| 48 | ![#48](shots/shot_048_first.jpg) | 1:34.7 · 17.4s | — | 固定 | 代码/模板渲染 |
| 49 | ![#49](shots/shot_049_first.jpg) | 1:52.1 · 2.4s | — | 固定 | 代码/模板渲染 |
| 50 | ![#50](shots/shot_050_first.jpg) | 1:54.5 · 10.8s | — | 固定 | 代码/模板渲染 |
| 51 | ![#51](shots/shot_051_first.jpg) | 2:05.2 · 1.6s | — | 平滑运镜 | AI 生成视频 |
| 52 | ![#52](shots/shot_052_first.jpg) | 2:06.9 · 4.9s | — | 固定 | 3D 渲染 |
| 53 | ![#53](shots/shot_053_first.jpg) | 2:11.7 · 0.6s | — | 平滑运镜 | AI 生成视频 |
| 54 | ![#54](shots/shot_054_first.jpg) | 2:12.3 · 0.5s | — | 平滑运镜 | 代码/模板渲染 |
| 55 | ![#55](shots/shot_055_first.jpg) | 2:12.8 · 6.6s | — | 平滑运镜 | AI 生成视频 |
| 56 | ![#56](shots/shot_056_first.jpg) | 2:19.4 · 1.8s | — | 固定 | 代码/模板渲染 |
| 57 | ![#57](shots/shot_057_first.jpg) | 2:21.2 · 0.6s | — | 固定 | 3D 渲染 |
| 58 | ![#58](shots/shot_058_first.jpg) | 2:21.8 · 2.8s | — | 固定 | 代码/模板渲染 |
| 59 | ![#59](shots/shot_059_first.jpg) | 2:24.6 · 5.9s | — | 固定 | 3D 渲染 |
| 60 | ![#60](shots/shot_060_first.jpg) | 2:30.5 · 3.0s | — | 固定 | AI 生成视频 |
| 61 | ![#61](shots/shot_061_first.jpg) | 2:33.5 · 0.5s | — | 平滑运镜 | 3D 渲染 |
| 62 | ![#62](shots/shot_062_first.jpg) | 2:34.0 · 17.0s | — | 手持晃动 | AI 生成视频 |
| 63 | ![#63](shots/shot_063_first.jpg) | 2:51.0 · 3.0s | — | 平滑运镜 | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）；人脸检测器在这些镜头看到脸（真人或角色）：#30、#53、#56–#59

## 拍法与打光

- 取景：景别 中景 100%；主体是画面清晰区域（没有人脸，景别为估算）
- 机位：移动机位（稳定器/手持平移） 100%；常见运镜 推
- 打光：正面柔光（平光）。主光 正面（光从镜头方向来，主体两侧亮度接近），与主体同高；光比 约 1.2:1（相差 0.3 档）；中等柔度；色温中性（约 5000K）；背景略虚
- 调色：高饱和鲜艳；高饱和、对比正常、黑位正常、整体中性

<details class="ref"><summary>逐项测量与看图结果（5 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 中景 | 测量 |
| 机位 | 拍摄方式 | 移动机位（稳定器/手持平移） | 测量 |
| 打光 | 软硬 | 中等柔度 | 测量 |
| 打光 | 色温 | 中性（约 5000K） | 测量 |
| 调色 | 调色风格 | 高饱和鲜艳 | 测量 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 贴纸/动图 动态贴纸/GIF 1 处
- 可能的音效卡点（信号候选，待确认）：切镜 5 处

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 12.50–13.70s | 动态贴纸/GIF | x0% y55% 宽20% 高18% | 在动 | 中（跨切镜不变） | ![sticker_01](packaging/sticker_01.jpg) |
- 另有 11 处画面里突然出现的东西没算作贴纸（3D/动画/版式画面里元素本来就会出现）

- 复刻：贴纸和动图去素材库找同款

## 声音

**人声**

- 偏女声
- 来源：TTS 配音
- 复刻：TTS 配音：剪映「文本朗读」或其他配音工具，选相近的音色和语速

**音效**（25 处）

<details class="ref"><summary>全部 25 处音效</summary>

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 10.90s | [试听](sfx/sfx_01.wav) | ding | — | 切镜 |
| 11.30s | [试听](sfx/sfx_02.wav) | pop | — | — |
| 18.69s | [试听](sfx/sfx_03.wav) | whoosh | — | 切镜 |
| 25.94s | [试听](sfx/sfx_04.wav) | ding | — | — |
| 27.60s | [试听](sfx/sfx_05.wav) | pop | — | — |
| 36.03s | [试听](sfx/sfx_06.wav) | ding | — | — |
| 36.13s | [试听](sfx/sfx_07.wav) | ding | — | — |
| 44.62s | [试听](sfx/sfx_08.wav) | click | 静态贴纸/图片出现 | — |
| 70.00s | [试听](sfx/sfx_09.wav) | whoosh | 静态贴纸/图片出现 | — |
| 74.39s | [试听](sfx/sfx_10.wav) | pop | — | 切镜 |
| 79.01s | [试听](sfx/sfx_11.wav) | pop | — | — |
| 104.33s | [试听](sfx/sfx_12.wav) | whoosh | — | — |
| 113.25s | [试听](sfx/sfx_13.wav) | pop | — | — |
| 115.02s | [试听](sfx/sfx_14.wav) | pop | 静态贴纸/图片出现 | — |
| 115.61s | [试听](sfx/sfx_15.wav) | pop | — | — |
| 123.96s | [试听](sfx/sfx_16.wav) | pop | — | — |
| 141.10s | [试听](sfx/sfx_17.wav) | ding | — | 切镜 |
| 141.32s | [试听](sfx/sfx_18.wav) | hit | — | 切镜 |
| 156.78s | [试听](sfx/sfx_19.wav) | hit | — | — |
| 159.92s | [试听](sfx/sfx_20.wav) | pop | — | — |
| 162.05s | [试听](sfx/sfx_21.wav) | pop | — | — |
| 169.37s | [试听](sfx/sfx_22.wav) | pop | — | — |
| 170.26s | [试听](sfx/sfx_23.wav) | pop | — | — |
| 172.07s | [试听](sfx/sfx_24.wav) | ding | — | — |
| 172.29s | [试听](sfx/sfx_25.wav) | ding | — | — |

</details>

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -17.0 dBFS，峰值 0.0 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 5.9dB，镜头内 7.4dB）
- 人声占 52% 时长，基频约 257.9Hz
- 人声来源：TTS 配音（TTS 配音 64%，真人录音 27%，AI 视频原生对白（随画面生成） 9%）
  - 人声和背景声跨切点连续：整条旁白是后期单独配上去的（TTS 或真人配音）
- 音效来源：音效库/剪辑软件后期添加（音效库/剪辑软件后期添加 57%，AI 视频模型随画面生成（原生音频） 29%，实拍同期声 14%）
  - 3D/动画类视频的卡通音效也常由程序合成或音效库添加（例如 capsule-cinema plush 配方用程序合成）

</details>

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL 等）时，设置 REA_VLM_BASE_URL、REA_VLM_API_KEY、REA_VLM_MODEL。配好后加 --vlm 重跑）：实拍 / AI / 3D 的区分只靠信号取证，建议配置多模态模型后加 --vlm 重跑，或由 agent 看图复核
- 镜头 #1（0.0–2.2s）：3D 渲染 只有 59% 置信，次选 代码/模板渲染
- 镜头 #2（2.2–3.9s）：3D 渲染 只有 56% 置信，次选 代码/模板渲染
- 镜头 #3（3.9–5.2s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #4（5.2–6.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（8.0–9.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #7（9.6–10.9s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #8（10.9–12.4s）：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 镜头 #9（12.4–13.4s）：3D 渲染 只有 29% 置信，次选 AI 生成视频
- 镜头 #10（13.4–13.8s）：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 镜头 #11（13.8–14.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #12（14.3–14.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #13（14.8–16.4s）：3D 渲染 只有 28% 置信，次选 代码/模板渲染
- 镜头 #14（16.4–17.1s）：代码/模板渲染 只有 42% 置信，次选 3D 渲染
- 镜头 #15（17.1–17.9s）：3D 渲染 只有 33% 置信，次选 AI 生成视频
- 镜头 #16（17.9–18.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #17（18.5–19.0s）：3D 渲染 只有 29% 置信，次选 AI 生成视频
- 镜头 #18（19.0–19.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #19（19.3–19.8s）：3D 渲染 只有 50% 置信，次选 AI 生成视频
- 镜头 #20（19.8–20.3s）：代码/模板渲染 只有 57% 置信，次选 3D 渲染
- 镜头 #21（20.3–22.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #23（22.8–23.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #24（23.1–23.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #25（23.8–25.5s）：代码/模板渲染 只有 32% 置信，次选 AI 生成视频
- 镜头 #25（23.8–25.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #26（25.5–29.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #28（41.6–51.6s）：代码/模板渲染 只有 45% 置信，次选 AI 生成视频
- 镜头 #30（60.7–63.6s）：3D 渲染 只有 43% 置信，次选 AI 生成视频
- 镜头 #31（63.6–64.1s）：3D 渲染 只有 47% 置信，次选 AI 生成视频
- 镜头 #32（64.1–64.8s）：3D 渲染 只有 31% 置信，次选 AI 生成视频
- 镜头 #33（64.8–65.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #34（65.3–66.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #35（66.1–66.7s）：3D 渲染 只有 32% 置信，次选 AI 生成视频
- 镜头 #36（66.7–67.3s）：3D 渲染 只有 29% 置信，次选 AI 生成视频
- 镜头 #37（67.3–68.9s）：代码/模板渲染 只有 50% 置信，次选 3D 渲染
- 镜头 #41（74.3–78.3s）：代码/模板渲染 只有 53% 置信，次选 3D 渲染
- 镜头 #42（78.3–83.5s）：代码/模板渲染 只有 38% 置信，次选 3D 渲染
- 镜头 #42（78.3–83.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #43（83.5–86.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #44（86.7–89.9s）：代码/模板渲染 只有 42% 置信，次选 AI 生成视频
- 镜头 #46（92.2–93.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #48（94.7–112.1s）：代码/模板渲染 只有 53% 置信，次选 AI 生成视频
- 镜头 #48（94.7–112.1s）：嵌入视频片段 是真实素材还是生成的，待确认
- 镜头 #51（125.2–126.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #52（126.9–131.7s）：3D 渲染 只有 44% 置信，次选 AI 生成视频
- 镜头 #53（131.7–132.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #54（132.3–132.8s）：代码/模板渲染 只有 58% 置信，次选 3D 渲染
- 镜头 #55（132.8–139.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #56（139.4–141.2s）：代码/模板渲染 只有 38% 置信，次选 AI 生成视频
- 镜头 #57（141.2–141.8s）：3D 渲染 只有 37% 置信，次选 AI 生成视频
- 镜头 #58（141.8–144.6s）：代码/模板渲染 只有 37% 置信，次选 AI 生成视频
- 镜头 #59（144.6–150.5s）：3D 渲染 只有 54% 置信，次选 AI 生成视频
- 镜头 #60（150.5–153.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #61（153.5–154.0s）：3D 渲染 只有 41% 置信，次选 AI 生成视频
- 镜头 #62（154.0–171.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 声音没有 AI 听过：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「动效科普 / 数据动画」。按下面的顺序做，每步要的细节在后面对应的小节里。

1. **写内容**：照分镜表的 63 个镜头逐镜写自己的画面
2. **备素材**：画面里的真实素材（实拍视频素材）要拿到原文件，清单见「要准备的素材」
3. **配音**：原片是 TTS 配音；自己录或用 TTS 配
4. **动效画面**：让 agent 出一版能改的工程，在它上面换文字和画面，不要从零写；第一版只是起点，和原片差在哪见「代码合成」
5. **字幕和花字**：贴纸/动图 1 处；时间和样式在「剪辑包装层」
6. **音效**：25 处，按「声音」里的时间点从音效库找同类的放上
7. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #3（成片 1.23s）
- 布光：逆光/背景比主体亮，主光正面，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 摇/移：镜头 #3，成片 1.23s，建议拍 3.2s

**S2**：镜头 #7（成片 1.33s）
- 布光：夜景/弱光环境光，没有专门补光，主光画面左侧偏前方，中性（约 5000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 推：镜头 #7，成片 1.33s，建议拍 3.3s

**S3**：镜头 #46（成片 1.17s）
- 布光：正面柔光（平光），主光正面，中性（约 5000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 固定：镜头 #46，成片 1.17s，建议拍 3.2s

器材（按测得的光线推的）：
- 桌面正上方/镜头后方放一盏大柔光灯（或两盏左右对称 45°）
- 白色桌面或白卡反光，阴影会更淡

### AI 生成

**分 13 次生成，共 68 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8、G9、G10、G11、G12 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1、#2 | 0.0–3.9s | 3.9s | 参考图 |
| G2 | #4、#6 | 5.2–6.0s、8.0–9.6s | 生成 4s，剪到 2.4s | 参考图 |
| G3 | #8–#11 | 10.9–14.3s | 生成 4s，剪到 3.4s | 参考图 |
| G4 | #12、#13、#15、#16 | 14.3–16.4s、17.1–18.5s | 生成 4s，剪到 3.4s | 参考图 |
| G5 | #17–#19、#21 | 18.5–19.8s、20.3–22.2s | 生成 4s，剪到 3.2s | 参考图 |
| G6 | #23、#24 | 22.8–23.8s | 生成 4s，剪到 0.9s | 参考图 |
| G7 | #30–#33 | 60.7–65.3s | 4.6s | 参考图 |
| G8 | #34–#36、#43 | 65.3–67.3s、83.5–86.7s | 生成 6s，剪到 5.1s | 参考图 |
| G9 | #51、#52 | 125.2–131.7s | 生成 7s，剪到 6.5s | 参考图 |
| G10 | #53、#55、#57 | 131.7–132.3s、132.8–139.4s、141.2–141.8s | 7.8s | 参考图 |
| G11 | #59–#61 | 144.6–154.0s | 生成 10s，剪到 9.4s | 参考图 |
| G12 | #62 | 154.0–171.0s | 生成 9s，剪到 8.5s（2 次） | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播建议单独 TTS 再混进去，方便改文案和卡时间
- 包装层：生成镜头上的贴纸属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（35 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #1 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_001_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot001.png` |
| #2 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_002_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot002.png` |
| #4 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_004_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot004.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #8 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_008_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot008.png` |
| #9 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #10 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #11 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_011_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot011.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_013_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot013.png` |
| #15 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_015_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot015.png` |
| #16 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_016_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot016.png` |
| #17 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_017_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot017.png` |
| #18 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_018_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot018.png` |
| #19 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_019_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot019.png` |
| #21 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_021_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot021.png` |
| #23 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_023_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot023.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |
| #30 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_030_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot030.png` |
| #31 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_031_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot031.png` |
| #32 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_032_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot032.png` |
| #33 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_033_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot033.png` |
| #34 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_034_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot034.png` |
| #35 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_035_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot035.png` |
| #36 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_036_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot036.png` |
| #43 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_043_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot043.png` |
| #51 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_051_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot051.png` |
| #52 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_052_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot052.png` |
| #53 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_053_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot053.png` |
| #55 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_055_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot055.png` |
| #57 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_057_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot057.png` |
| #59 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_059_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot059.png` |
| #60 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_060_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot060.png` |
| #61 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_061_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot061.png` |
| #62 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_062_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot062.png` |

- **#1 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中
- **#2 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中
- **#11 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中，镜头推
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中
- **#13 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#15 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#16 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中
- **#17 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#18 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#19 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中
- **#21 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中
- **#23 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#30 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#31 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#32 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中，镜头推
- **#33 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头拉
- **#34 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#35 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#36 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#43 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#51 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#52 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中
- **#53 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#55 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#57 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#59 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#60 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面左侧
- **#61 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中，镜头摇/移
- **#62 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中，镜头推

</details>

<details><summary>G1 · 镜头 #1、#2 · 3.9s</summary>

- 参考图：原片镜头 #1、#2 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.233, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #4、#6 · 2.4s</summary>

- 参考图：原片镜头 #4、#6 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.867, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #8–#11 · 3.4s</summary>

- 参考图：原片镜头 #8、#9、#10、#11 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.500, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.467, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.900, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #12、#13、#15、#16 · 3.4s</summary>

- 参考图：原片镜头 #12、#13、#15、#16 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.500, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.067, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.867, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #17–#19、#21 · 3.2s</summary>

- 参考图：原片镜头 #17、#18、#19、#21 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.467, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.800, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.300, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #23、#24 · 0.9s</summary>

- 参考图：原片镜头 #23、#24 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.233, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #30–#33 · 4.6s</summary>

- 参考图：原片镜头 #30、#31、#32、#33 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.900, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.467, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:04.167, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #34–#36、#43 · 5.1s</summary>

- 参考图：原片镜头 #34、#35、#36、#43 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.800, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.367, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.000, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · 镜头 #51、#52 · 6.5s</summary>

- 参考图：原片镜头 #51、#52 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.633, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G10 · 镜头 #53、#55、#57 · 7.8s</summary>

- 参考图：原片镜头 #53、#55、#57 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.567, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:07.167, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G11 · 镜头 #59–#61 · 9.4s</summary>

- 参考图：原片镜头 #59、#60、#61 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:05.900, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:08.867, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G12 · 镜头 #62 · 17.0s</summary>

- 参考图：原片镜头 #62 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; soft frontal light, cool tones, background clearly blurred.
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

- 段1：镜头 #5（6.0–8.0s）
- 段2：镜头 #14（16.4–17.1s）
- 段3：镜头 #20（19.8–20.3s）
- 段4：镜头 #22（22.2–22.8s）
- 段5：镜头 #25–#29（23.8–60.7s）
- 段6：镜头 #37–#42（67.3–83.5s）
- 段7：镜头 #44、#45（86.7–92.2s）
- 段8：镜头 #47–#50（93.3–125.2s）
- 段9：镜头 #54（132.3–132.8s）
- 段10：镜头 #56（139.4–141.2s）
- 段11：镜头 #58（141.8–144.6s）
- 段12：镜头 #63（171.0–174.0s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 矢量图形：SVG 图形 + interpolate()/spring() 关键帧，按画面量出位置和节奏
- 粒子/点云：Three.js 粒子系统（点按目标形状采样，形状间插值变形，加辉光后期），用 @remotion/three 逐帧渲染
- 程序生成色场：GLSL 片元着色器（分形/噪声/plasma），Three.js ShaderMaterial 或 WebGL canvas，时间作 uniform 逐帧驱动
- 界面/文档：HTML/CSS 按截图还原卡片和版式（圆角、阴影、字号），元素用 spring() 进场；真界面可直接录屏

粒子类镜头：每一镜粒子拼成什么形状、怎么动是复刻好坏的关键，章节牌、标注、数字等 HUD 文字用 HTML 层叠在上面，按下表逐镜做，不要所有镜头共用一个背景。

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #5 | 6.0–8.0s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #101013 · #323132 #282729 #1e1d1f #535254 · 前景 #fdfbfd #9d9a9c #6f6c6e #cbcacb | — |
| #14 | 16.4–17.1s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 推近 2%/s | 底 #0f0f13 · #271317 #3b1316 #2b2b2d #384344 · 前景 #454b4d #706e6f #a29f9d #d6d8d4 | — |
| #20 | 19.8–20.3s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #331e16 · #080506 #19100f #271713 #492b1b · 前景 #6d3d22 #b5794e #d5af8e #020001 | — |
| #22 | 22.2–22.8s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #09080d · #121215 #211d1e #3b312c #5b4c44 · 前景 #543f32 #866f5e #b7a08e #e5d4c6 | — |
| #25 | 23.8–25.5s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、橙、黄 | — |
| #26 | 25.5–29.0s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #10161a · #262828 #424439 #4e6a4b #83522e · 前景 #425242 #6d7e63 #aaad97 #be6d36 | — |
| #27 | 29.0–41.6s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #101013 · #302f31 #222123 #2b456e #5a5c64 · 前景 #98989f #4f5a71 #5074b8 #d7d6d8 | — |
| #28 | 41.6–51.6s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #110f12 · #332f30 #232224 #63442f #c25e15 · 前景 #f6f4f5 #bd5b0f #b7b2b0 #7d7878 | — |
| #29 | 51.6–60.7s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #0e0c0f · #302f31 #252426 #38383b #1a191b · 前景 #7e7f81 #575759 #a7a5a6 | — |
| #37 | 67.3–68.9s | 程序生成色场 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #004463 · #004e70 #045b7c #206a8a #287c95 · 前景 #9ec4c5 #030f1a #7097a3 #4881b0 | — |
| #38 | 68.9–70.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #0f0d10 · #313032 #222123 #474849 #5b5b5d · 前景 #505658 #838182 #b2afaf #fbf9fb | — |
| #39 | 70.9–72.8s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #0d0a0d · #242425 #19181a #2d2c2e #353436 · 前景 #817f7f #515355 #a4a1a0 #cbcacb | — |
| #40 | 72.8–74.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #0d0a0d · #3a393a #2f2e30 #262527 #19181a · 前景 #545557 #828080 #a7a5a3 #cfd0d1 | — |
| #41 | 74.3–78.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #110f12 · #302f31 #3b3a3c #222123 #525355 · 前景 #8a888a #626062 #a7a7a9 #d7e1e7 | — |
| #42 | 78.3–83.5s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 拉远 39%/s，画面向右移 | 底 #06090d · #151318 #222228 #38363c #4e5058 · 前景 #808d96 #545860 #c0c7cc #131419 | — |
| #44 | 86.7–89.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #0d0a0d · #343234 #282729 #19181a #626060 · 前景 #cccccd #a09ea1 #f7f6f8 #807262 | — |
| #45 | 89.9–92.2s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0d1318 · #13191c #1d2624 #28322e #5d635e · 前景 #87938c #656d68 #3b4847 #b7b5ac | — |
| #47 | 93.3–94.7s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #10141b · #171c20 #262a2c #404344 #575d5a · 前景 #38413c #5f6461 #8b8c89 #c2c0c3 | — |
| #48 | 94.7–112.1s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #0f0d10 · #2f2d2f #1e1d1f #304670 #464649 · 前景 #a2a0a3 #67676e #dedddf #5076bd | — |
| #49 | 112.1–114.5s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #101013 · #2f2e30 #222123 #2e4771 #6b6f7b · 前景 #4f76be #90939e #cdccd1 #575c6c | — |
| #50 | 114.5–125.2s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #101013 · #302f31 #222123 #89888a #4d4c4e · 前景 #7a716f #f6f4f6 #b4b3b5 #117fb0 | — |
| #54 | 132.3–132.8s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 推近 7%/s，画面向左移，旋转 | 底 #090c0b · #262a27 #1b1a19 #323630 #464940 · 前景 #414648 #556682 #969795 #ced0d0 | — |
| #56 | 139.4–141.2s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #2c2824 · #120d0a #1e1916 #3c3931 #1c3554 · 前景 #858489 #36638f #454544 #c1c1c5 | — |
| #58 | 141.8–144.6s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #0c0806 · #1f1d1c #181310 #272826 #3d3a32 · 前景 #7a8089 #b4b6bb #494d51 #3b638c | — |
| #63 | 171.0–174.0s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0a0f1c · #151525 #191d30 #2c2f3e #4b4d58 · 前景 #f6f5f8 #787881 #55555d #a5a6af | — |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #5 | 6.0–8.0s | #201e1d | #686868，中心 (0.51, 0.51)，半径 0.15 | #fbfcfb #bfc0be #787574 | 29 | 0.33 0.36 0.97 0.95 | 基本不动 |
| scene_02 | #14 | 16.4–17.1s | #261013 | #407150，中心 (0.58, 0.70)，半径 0.13 | #515651 #c5d9c4 #86a189 | 136 | 0.18 0.30 0.96 0.95 | 基本不动 |
| scene_03 | #20 | 19.8–20.3s | #2c1c17 | #665148，中心 (0.82, 0.91)，半径 0.09 | #84553c #050203 #d3b398 | 209 | 0.02 0.11 0.97 0.95 | 基本不动 |
| scene_04 | #22 | 22.2–22.8s | #0e0d0a | #4c453f，中心 (0.80, 0.84)，半径 0.11 | #5b4637 #a28a74 #dcd2c3 | 335 | 0.11 0.02 0.98 0.98 | 基本不动 |
| scene_05 | #25 | 23.8–25.5s | #232a23 | #c7d3d2，中心 (0.53, 0.20)，半径 0.15 | #748053 #d4dfdc #0a1612 | 119 | 0.01 0.05 0.98 0.96 | 基本不动 |
| scene_06 | #26 | 25.5–29.0s | #121619 | #6b6861，中心 (0.66, 0.64)，半径 0.17 | #425b43 #798b6c #b4b8a2 | 352 | 0.03 0.00 0.97 0.95 | 基本不动 |
| scene_07 | #27 | 29.0–41.6s | #201e1d | #575757，中心 (0.51, 0.48)，半径 0.23 | #6d83ab #d4d5d6 #4e5a6f | 52 | 0.21 0.16 0.96 0.95 | 基本不动 |
| scene_08 | #28 | 41.6–43.6s | #201e1c | #4f4f4f，中心 (0.55, 0.53)，半径 0.19 | #f1f1f1 #b3b3b3 #706e6e | 33 | 0.15 0.44 0.97 0.95 | 推近 26%/s、平移 (+3.8%, +0.7%)/s |
| scene_09 | #28 | 43.6–47.6s | #201e1c | #6b6b6b，中心 (0.48, 0.51)，半径 0.18 | #f9f9f9 #bfbfbf #7a7979 | 37 | 0.15 0.39 0.96 0.94 | 从上一场景变形过来 |
| scene_10 | #28 | 47.6–51.6s | #201e1c | #916f54，中心 (0.47, 0.50)，半径 0.20 | #b55813 #f6f5f3 #a49e99 | 37 | 0.14 0.29 0.95 0.90 | 从上一场景变形过来 |
| scene_11 | #29 | 51.6–60.7s | #201e1d | #4a4947，中心 (0.53, 0.54)，半径 0.31 | #656968 #959594 #cccdcc | 119 | 0.15 0.16 0.97 0.95 | 基本不动 |
| scene_12 | #37 | 67.3–68.9s | #0c5264 | #93bdb5，中心 (0.08, 0.62)，半径 0.15 | #5b90ab #a8cdc9 #042334 | 47 | 0.02 0.24 0.97 0.95 | 基本不动 |
| scene_13 | #38 | 68.9–70.9s | #201e1d | #4f4f4c，中心 (0.52, 0.69)，半径 0.24 | #565b59 #919591 #cecdcb | 193 | 0.12 0.06 0.96 0.95 | 基本不动 |
| scene_14 | #39 | 70.9–72.8s | #201e1d | #4f4f4c，中心 (0.54, 0.68)，半径 0.29 | #5b5e5c #989892 #cdcecc | 176 | 0.12 0.06 0.96 0.95 | 基本不动 |
| scene_15 | #40 | 72.8–74.3s | #201e1d | #51504e，中心 (0.54, 0.61)，半径 0.30 | #5b5e5c #999993 #cdcecc | 144 | 0.12 0.06 0.96 0.95 | 基本不动 |
| scene_16 | #41 | 74.3–75.8s | #201e1d | #444444，中心 (0.48, 0.57)，半径 0.26 | #5b5b5b #9b9b9b #d2d2d2 | 60 | 0.07 0.34 0.97 0.96 | 基本不动 |
| scene_17 | #41 | 75.8–78.3s | #201e1d | #5c6060，中心 (0.53, 0.50)，半径 0.32 | #d1d7d8 #9ea09f #626362 | 143 | 0.08 0.13 0.96 0.94 | 从上一场景变形过来 |
| scene_18 | #42 | 78.3–83.5s | #1b2022 | #9f7482，中心 (0.53, 0.51)，半径 0.12 | #c5c4cb #51676c #a18c96 | 95 | 0.01 0.14 0.99 0.98 | 基本不动 |
| scene_19 | #44 | 86.7–89.9s | #201e1d | #b5b8b6，中心 (0.71, 0.60)，半径 0.11 | #c0c2c1 #f1f2f1 #8a8274 | 63 | 0.15 0.28 0.95 0.94 | 基本不动 |
| scene_20 | #45 | 89.9–92.2s | #121717 | #545750，中心 (0.47, 0.66)，半径 0.21 | #385554 #7d8174 #bdbeb3 | 171 | 0.17 0.06 0.97 0.96 | 推近 1%/s、顺时针转 0.5°/s、平移 (-0.3%, -0.8%)/s |
| scene_21 | #47 | 93.3–94.7s | #131717 | #373838，中心 (0.69, 0.73)，半径 0.15 | #3f4c40 #7c837b #c7c9c7 | 103 | 0.09 0.01 0.96 0.95 | 基本不动 |
| scene_22 | #48 | 94.7–97.7s | #201e1d | #616161，中心 (0.50, 0.47)，半径 0.15 | #f1f1f1 #b4b5b5 #767575 | 30 | 0.26 0.42 0.97 0.95 | 基本不动 |
| scene_23 | #48 | 97.7–101.4s | #201e1d | #504f4d，中心 (0.55, 0.63)，半径 0.21 | #d9d9d8 #a7a6a6 #6a6a69 | 50 | 0.17 0.46 0.97 0.95 | 从上一场景变形过来 |
| scene_24 | #48 | 101.4–105.7s | #201e1d | #616261，中心 (0.51, 0.43)，半径 0.14 | #acabab #e6e7e6 #737373 | 28 | 0.30 0.31 0.97 0.95 | 从上一场景变形过来 |
| scene_25 | #48 | 105.7–112.1s | #201e1d | #485978，中心 (0.52, 0.57)，半径 0.26 | #c9cccd #72747b #5478ba | 47 | 0.27 0.25 0.96 0.94 | 从上一场景变形过来 |
| scene_26 | #49 | 112.1–114.5s | #201e1d | #485a7c，中心 (0.49, 0.57)，半径 0.28 | #5478bb #cacdcf #6e7078 | 43 | 0.13 0.26 0.95 0.94 | 基本不动 |
| scene_27 | #50 | 114.5–117.7s | #201e1d | #515354，中心 (0.50, 0.55)，半径 0.25 | #1c8cae #d2d4d4 #7c7b7d | 44 | 0.25 0.25 0.96 0.94 | 基本不动 |
| scene_28 | #50 | 117.7–125.2s | #201e1d | #737373，中心 (0.48, 0.51)，半径 0.17 | #f7f7f6 #b8b7b6 #747473 | 46 | 0.16 0.39 0.96 0.95 | 从上一场景变形过来 |
| scene_29 | #54 | 132.3–132.8s | #100f0c | #4e5343，中心 (0.60, 0.63)，半径 0.20 | #454d4c #6e7c8d #c9ccc6 | 147 | 0.05 0.02 0.97 0.94 | 推近 2%/s、逆时针转 4.7°/s、平移 (-1.4%, +4.4%)/s、粒子各自漂动 |
| scene_30 | #56 | 139.4–141.2s | #1c1c17 | #384049，中心 (0.71, 0.66)，半径 0.21 | #567590 #cacbca #474a49 | 49 | 0.17 0.17 0.97 0.96 | 基本不动 |
| scene_31 | #58 | 141.8–144.6s | #191916 | #3d4142，中心 (0.69, 0.66)，半径 0.22 | #59768e #cacccb #444643 | 56 | 0.17 0.14 0.97 0.96 | 基本不动 |
| scene_32 | #63 | 171.0–174.0s | #0d1019 | #797b82，中心 (0.35, 0.50)，半径 0.09 | #f7f8f8 #646165 #a3abb2 | 57 | 0.26 0.13 0.71 0.90 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #5 6.0–8.0s · 0 个</summary>

![#5 6.0–8.0s](shots/shot_005_strip.jpg)

- 背景 #101013；其他主色 #323132 #282729 #1e1d1f #535254；前景（画上去的那层）#fdfbfd #9d9a9c #6f6c6e #cbcacb
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#5 6.0–8.0s](shots/shot_005_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 29%–71%，y 1%–70% · #dddbdd · [截图](shots/shot_005_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–7%，y 28%–56% · #030103 · [截图](shots/shot_005_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 93%–100%，y 28%–56% · #030103 · [截图](shots/shot_005_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 44%–64%，y 72%–88% · #323035 · [截图](shots/shot_005_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 38%–42%，y 73%–85% · #323035 · [截图](shots/shot_005_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 33%–37%，y 79%–85% · #312f34 · [截图](shots/shot_005_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 61%–70%，y 86%–94% · #332f34 · [截图](shots/shot_005_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #878786 · [截图](shots/shot_005_st_08.jpg)
- 持续运动层：3% 的画面整镜都在动（x 40%–100%，y 76%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #14 16.4–17.1s · 0 个</summary>

![#14 16.4–17.1s](shots/shot_014_strip.jpg)

- 背景 #0f0f13；其他主色 #271317 #3b1316 #2b2b2d #384344；前景（画上去的那层）#454b4d #706e6f #a29f9d #d6d8d4
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#14 16.4–17.1s](shots/shot_014_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 3%–11%，y 0%–27% · #431113 · [截图](shots/shot_014_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 57%–60%，y 11%–19% · #45161a · [截图](shots/shot_014_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 26%–29%，y 30%–69% · #0f1013 · [截图](shots/shot_014_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 13%–22%，y 37%–50% · #4f1419 · [截图](shots/shot_014_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 7%–12%，y 47%–52% · #544141 · [截图](shots/shot_014_st_05.jpg)
- [截图 L1](shots/shot_014_ly_01.jpg) [截图 L2](shots/shot_014_ly_02.jpg) · 持续运动层：4% 的画面整镜都在动（x 31%–93%，y 28%–88%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #20 19.8–20.3s · 3 个</summary>

![#20 19.8–20.3s](shots/shot_020_strip.jpg)

- 背景 #331e16；其他主色 #080506 #19100f #271713 #492b1b；前景（画上去的那层）#6d3d22 #b5794e #d5af8e #020001
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#20 19.8–20.3s](shots/shot_020_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–82%，y 0%–38% · #040103 · [截图](shots/shot_020_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 69%–100%，y 0%–27% · #090206 · [截图](shots/shot_020_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 0%–100%，y 28%–51% · #080205 · [截图](shots/shot_020_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 46%–100%，y 51%–64% · #080104 · [截图](shots/shot_020_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 16%–31%，y 52%–63% · #010001 · [截图](shots/shot_020_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 0%–42%，y 62%–74% · #030003 · [截图](shots/shot_020_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–29%，y 74%–86% · #070306 · [截图](shots/shot_020_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 73%–93%，y 79%–98% · #7c6c6a · [截图](shots/shot_020_st_08.jpg)
- 持续运动层：2% 的画面整镜都在动（x 4%–100%，y 52%–96%），如漂移的渐变、粒子流、辉光呼吸
1. 19.87–20.20s · 下（x 29%–100%，y 48%–100%） · 变化，向右移动，匀速 · #59392a · [截图](shots/shot_020_el_01.jpg)
2. 20.00–20.20s · 上（x 58%–71%，y 16%–24%） · 出现，先慢后快 · #35241f · [截图](shots/shot_020_el_02.jpg)
3. 20.13–20.20s · 上右（x 76%–91%，y 0%–20%） · 变化，瞬间 · #603323 · [截图](shots/shot_020_el_03.jpg)

</details>

<details class="ref"><summary>动效 #22 22.2–22.8s · 3 个</summary>

![#22 22.2–22.8s](shots/shot_022_strip.jpg)

- 背景 #09080d；其他主色 #121215 #211d1e #3b312c #5b4c44；前景（画上去的那层）#543f32 #866f5e #b7a08e #e5d4c6
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#22 22.2–22.8s](shots/shot_022_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 62%–76%，y 15%–24% · #c0966c · [截图](shots/shot_022_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 38%–44%，y 20%–34% · #cbb18f · [截图](shots/shot_022_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 27%–32%，y 35%–54% · #958b77 · [截图](shots/shot_022_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 96%–100%，y 35%–54% · #e2d8c5 · [截图](shots/shot_022_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 91%–99%，y 58%–73% · #b9a598 · [截图](shots/shot_022_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 27%–34%，y 72%–87% · #956b5f · [截图](shots/shot_022_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 37%–63%，y 81%–100% · #a7a5a3 · [截图](shots/shot_022_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 93%–100%，y 84%–98% · #b0a895 · [截图](shots/shot_022_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 22.23–22.70s · 上右（x 40%–98%，y 0%–32%） · 变化，缓入缓出 · #1f1612 · [截图](shots/shot_022_el_01.jpg)
2. 22.23–22.70s · 中右（x 82%–100%，y 36%–56%） · 变化，向左移动，缓入缓出 · #281f12 · [截图](shots/shot_022_el_02.jpg)
3. 22.30–22.63s · 下右（x 82%–100%，y 60%–80%） · 变化，向上展开（描线/生长/擦除），缓入缓出 · #110c0d · [截图](shots/shot_022_el_03.jpg)

</details>

<details class="ref"><summary>动效 #25 23.8–25.5s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #26 25.5–29.0s · 6 个</summary>

![#26 25.5–29.0s](shots/shot_026_strip.jpg)

- 背景 #10161a；其他主色 #262828 #424439 #4e6a4b #83522e；前景（画上去的那层）#425242 #6d7e63 #aaad97 #be6d36
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#26 25.5–29.0s](shots/shot_026_elements.jpg)

- S1. 整镜不动：横线 · x 0%–39%，y 0%–8% · #878578 · [截图](shots/shot_026_st_01.jpg)
- S2. 整镜不动：横线 · x 58%–100%，y 0%–5% · #979487 · [截图](shots/shot_026_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 1%–10%，y 23%–53% · #464b4a · [截图](shots/shot_026_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 26%–47%，y 66%–94% · #839772 · [截图](shots/shot_026_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 1%–7%，y 67%–84% · #444b4a · [截图](shots/shot_026_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 11%–24%，y 76%–100% · #444946 · [截图](shots/shot_026_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 73%–91%，y 80%–98% · #909f84 · [截图](shots/shot_026_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 26%–43%，y 93%–99% · #393f3c · [截图](shots/shot_026_st_08.jpg)
- [截图 L1](shots/shot_026_ly_01.jpg) [截图 L2](shots/shot_026_ly_02.jpg) · 持续运动层：15% 的画面整镜都在动（x 42%–98%，y 8%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 26.27–26.47s · 下右（x 47%–100%，y 72%–100%） · 变化，向右移动，先慢后快 · #477949 · [截图](shots/shot_026_el_01.jpg)
2. 27.00–28.00s · 中（x 13%–100%，y 36%–88%） · 变化，向左移动，先慢后快 · #714c25 · [截图](shots/shot_026_el_02.jpg)
3. 27.60–27.87s · 上左（x 13%–42%，y 16%–28%） · 变化，先慢后快 · #11171b · [截图](shots/shot_026_el_03.jpg)
4. 27.60–27.87s · 下左（x 18%–42%，y 76%–84%） · 变化，向左移动，缓入缓出 · #3f6232 · [截图](shots/shot_026_el_04.jpg)
5. 28.53–28.87s · 上右（x 64%–76%，y 4%–12%） · 出现，向左移入，缓入缓出 · #304223 · [截图](shots/shot_026_el_05.jpg)
6. 28.53–28.93s · 中右（x 51%–100%，y 20%–80%） · 变化，向下移动，先快后慢 · #5d6f64 · [截图](shots/shot_026_el_06.jpg)

</details>

<details class="ref"><summary>动效 #27 29.0–41.6s · 6 个</summary>

![#27 29.0–41.6s](shots/shot_027_strip.jpg)

- 背景 #101013；其他主色 #302f31 #222123 #2b456e #5a5c64；前景（画上去的那层）#98989f #4f5a71 #5074b8 #d7d6d8
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#27 29.0–41.6s](shots/shot_027_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 39%–61%，y 6%–28% · #373537 · [截图](shots/shot_027_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–7%，y 29%–56% · #030103 · [截图](shots/shot_027_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 93%–100%，y 29%–56% · #030103 · [截图](shots/shot_027_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 71%–82%，y 60%–64% · #2d446d · [截图](shots/shot_027_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #8a8688 · [截图](shots/shot_027_st_05.jpg)
1. 29.20–29.53s · 上（x 29%–71%，y 12%–32%） · 出现，向上移入，匀速 · #7e7c7e · [截图](shots/shot_027_el_01.jpg)
2. 32.80–32.87s · 中右（x 71%–84%，y 56%–72%） · 变化，瞬间 · #657e91 · [截图](shots/shot_027_el_02.jpg)
3. 36.13–38.13s · 中（x 20%–47%，y 44%–72%） · 变化，向右展开（描线/生长/擦除），缓入缓出 · #8d8d91 · [截图](shots/shot_027_el_03.jpg)
4. 38.53–40.67s · 中（x 47%–71%，y 32%–72%） · 变化，向右展开（描线/生长/擦除），缓入缓出 · #8d8d8f · [截图](shots/shot_027_el_04.jpg)
5. 38.53–40.07s · 中（x 47%–64%，y 40%–48%） · 变化，向右展开（描线/生长/擦除），匀速 · #4c4a4c · [截图](shots/shot_027_el_05.jpg)
6. 39.47–39.53s · 下（x 31%–69%，y 88%–96%） · 出现，瞬间 · #898686 · [截图](shots/shot_027_el_06.jpg)

</details>

<details class="ref"><summary>动效 #28 41.6–51.6s（模糊切入） · 3 个</summary>

![#28 41.6–51.6s（模糊切入）](shots/shot_028_strip.jpg)

- 背景 #110f12；其他主色 #332f30 #232224 #63442f #c25e15；前景（画上去的那层）#f6f4f5 #bd5b0f #b7b2b0 #7d7878
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#28 41.6–51.6s（模糊切入）](shots/shot_028_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 37%–63%，y 6%–32% · #373537 · [截图](shots/shot_028_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–7%，y 29%–56% · #030103 · [截图](shots/shot_028_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 93%–100%，y 29%–56% · #030103 · [截图](shots/shot_028_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #898687 · [截图](shots/shot_028_st_04.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 44.63–45.17s · 中（x 11%–89%，y 36%–64%） · 变化，向右移动，缓入缓出 · #585658 · [截图](shots/shot_028_el_01.jpg)
2. 47.43–47.50s · 中（x 11%–87%，y 24%–80%） · 变化，瞬间 · #894c1a · [截图](shots/shot_028_el_02.jpg)
3. 49.90–49.97s · 下（x 36%–64%，y 88%–96%） · 出现，瞬间 · #8f8e8d · [截图](shots/shot_028_el_03.jpg)

</details>

<details class="ref"><summary>动效 #29 51.6–60.7s（旋转切入） · 6 个</summary>

![#29 51.6–60.7s（旋转切入）](shots/shot_029_strip.jpg)

- 背景 #0e0c0f；其他主色 #302f31 #252426 #38383b #1a191b；前景（画上去的那层）#7e7f81 #575759 #a7a5a6
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#29 51.6–60.7s（旋转切入）](shots/shot_029_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 39%–61%，y 6%–16% · #373537 · [截图](shots/shot_029_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–7%，y 29%–56% · #030103 · [截图](shots/shot_029_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #898587 · [截图](shots/shot_029_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
- 依次出现：3 个同样大小的元素，间隔 1.60s，每个用时约 0.06s（下面第 3、4、5 条）
1. 51.77–52.37s · 中右（x 91%–100%，y 16%–76%） · 变化，向左移动，匀速 · #0d0b0d · [截图](shots/shot_029_el_01.jpg)
2. 51.83–52.63s · 中（x 13%–87%，y 16%–76%） · 出现，向左移入，匀速 · #3b393b · [截图](shots/shot_029_el_02.jpg)
3. 55.97–56.03s · 中（x 36%–84%，y 44%–76%） · 变化，瞬间 · #3b393b · [截图](shots/shot_029_el_03.jpg)
4. 58.03–58.10s · 中（x 27%–82%，y 32%–76%） · 变化，瞬间 · #717072 · [截图](shots/shot_029_el_04.jpg)
5. 59.17–59.23s · 中（x 27%–84%，y 28%–76%） · 变化，瞬间 · #504f50 · [截图](shots/shot_029_el_05.jpg)
6. 59.23–59.30s · 下（x 38%–62%，y 88%–96%） · 变化，瞬间 · #636061 · [截图](shots/shot_029_el_06.jpg)

</details>

<details class="ref"><summary>动效 #37 67.3–68.9s · 0 个</summary>

![#37 67.3–68.9s](shots/shot_037_strip.jpg)

- 背景 #004463；其他主色 #004e70 #045b7c #206a8a #287c95；前景（画上去的那层）#9ec4c5 #030f1a #7097a3 #4881b0
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#37 67.3–68.9s](shots/shot_037_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 33%–43%，y 10%–26% · #136e8a · [截图](shots/shot_037_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 18%–28%，y 12%–28% · #187691 · [截图](shots/shot_037_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 82%–91%，y 36%–40% · #4a5b7f · [截图](shots/shot_037_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 64%–82%，y 44%–48% · #354a72 · [截图](shots/shot_037_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 0%–2%，y 52%–60% · #7bb4b7 · [截图](shots/shot_037_st_05.jpg)
- S6. 整镜不动：横线 · x 64%–93%，y 52%–56% · #2e456e · [截图](shots/shot_037_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 16%–22%，y 64%–68% · #0f6e8b · [截图](shots/shot_037_st_07.jpg)
- 持续运动层：2% 的画面整镜都在动（x 0%–100%，y 20%–88%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #38 68.9–70.9s · 0 个</summary>

![#38 68.9–70.9s](shots/shot_038_strip.jpg)

- 背景 #0f0d10；其他主色 #313032 #222123 #474849 #5b5b5d；前景（画上去的那层）#505658 #838182 #b2afaf #fbf9fb
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#38 68.9–70.9s](shots/shot_038_elements.jpg)

- S1. 整镜不动：横线 · x 24%–83%，y 17%–29% · #000000 · [截图](shots/shot_038_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 24%–44%，y 24%–41% · #535153 · [截图](shots/shot_038_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 0%–7%，y 29%–56% · #030103 · [截图](shots/shot_038_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 93%–100%，y 29%–56% · #030103 · [截图](shots/shot_038_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 26%–34%，y 42%–52% · #626061 · [截图](shots/shot_038_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 26%–42%，y 54%–62% · #207881 · [截图](shots/shot_038_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 24%–55%，y 66%–76% · #3a383a · [截图](shots/shot_038_st_07.jpg)
- S8. 整镜不动：横线 · x 27%–73%，y 89%–97% · #a6a3a3 · [截图](shots/shot_038_st_08.jpg)
- [截图 L1](shots/shot_038_ly_01.jpg) [截图 L2](shots/shot_038_ly_02.jpg) · 持续运动层：6% 的画面整镜都在动（x 31%–98%，y 20%–88%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #39 70.9–72.8s · 3 个</summary>

![#39 70.9–72.8s](shots/shot_039_strip.jpg)

- 背景 #0d0a0d；其他主色 #242425 #19181a #2d2c2e #353436；前景（画上去的那层）#817f7f #515355 #a4a1a0 #cbcacb
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#39 70.9–72.8s](shots/shot_039_elements.jpg)

- [截图 L1](shots/shot_039_ly_01.jpg) [截图 L2](shots/shot_039_ly_02.jpg) · 持续运动层：50% 的画面整镜都在动（x 13%–100%，y 16%–96%），如漂移的渐变、粒子流、辉光呼吸
1. 71.90–71.97s · 中左（x 13%–20%，y 48%–64%） · 消失，瞬间 · #335b5d · [截图](shots/shot_039_el_01.jpg)
2. 71.90–71.97s · 下左（x 13%–18%，y 68%–76%） · 消失，瞬间 · #848285 · [截图](shots/shot_039_el_02.jpg)
3. 71.90–71.97s · 下左（x 13%–20%，y 80%–88%） · 消失，瞬间 · #888685 · [截图](shots/shot_039_el_03.jpg)

</details>

<details class="ref"><summary>动效 #40 72.8–74.3s · 0 个</summary>

![#40 72.8–74.3s](shots/shot_040_strip.jpg)

- 背景 #0d0a0d；其他主色 #3a393a #2f2e30 #262527 #19181a；前景（画上去的那层）#545557 #828080 #a7a5a3 #cfd0d1
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#40 72.8–74.3s](shots/shot_040_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–55%，y 24%–35% · #3b393b · [截图](shots/shot_040_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–7%，y 29%–56% · #030103 · [截图](shots/shot_040_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 93%–100%，y 29%–56% · #030103 · [截图](shots/shot_040_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 24%–55%，y 36%–47% · #3b393b · [截图](shots/shot_040_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 24%–55%，y 48%–59% · #3b393b · [截图](shots/shot_040_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 24%–55%，y 60%–71% · #3b393b · [截图](shots/shot_040_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 24%–55%，y 72%–83% · #393739 · [截图](shots/shot_040_st_07.jpg)
- S8. 整镜不动：横线 · x 31%–69%，y 89%–97% · #a8a6a6 · [截图](shots/shot_040_st_08.jpg)
- 持续运动层：2% 的画面整镜都在动（x 13%–98%，y 16%–88%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #41 74.3–78.3s（模糊切入） · 5 个</summary>

![#41 74.3–78.3s（模糊切入）](shots/shot_041_strip.jpg)

- 背景 #110f12；其他主色 #302f31 #3b3a3c #222123 #525355；前景（画上去的那层）#8a888a #626062 #a7a7a9 #d7e1e7
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#41 74.3–78.3s（模糊切入）](shots/shot_041_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 35%–63%，y 6%–32% · #353335 · [截图](shots/shot_041_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–7%，y 29%–56% · #030103 · [截图](shots/shot_041_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 96%–100%，y 29%–56% · #030103 · [截图](shots/shot_041_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 44%–60%，y 36%–43% · #3b393b · [截图](shots/shot_041_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 38%–63%，y 68%–76% · #3a383a · [截图](shots/shot_041_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #898688 · [截图](shots/shot_041_st_06.jpg)
- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 74.50–76.37s · 中（x 7%–96%，y 32%–80%） · 出现，向右展开（描线/生长/擦除），匀速 · #3b393b · [截图](shots/shot_041_el_01.jpg)
2. 75.03–75.50s · 上左（x 18%–27%，y 12%–24%） · 出现，向上移入，匀速 · #9fa8ae · [截图](shots/shot_041_el_02.jpg)
3. 75.57–76.10s · 上（x 42%–60%，y 12%–28%） · 出现，向右移入，缓入缓出 · #979da1 · [截图](shots/shot_041_el_03.jpg)
4. 76.03–76.63s · 上右（x 69%–87%，y 8%–28%） · 出现，向右移入，缓入缓出 · #86878b · [截图](shots/shot_041_el_04.jpg)
5. 76.70–76.77s · 下（x 33%–67%，y 88%–96%） · 出现，瞬间 · #8f8c8c · [截图](shots/shot_041_el_05.jpg)

</details>

<details class="ref"><summary>动效 #42 78.3–83.5s · 0 个</summary>

![#42 78.3–83.5s](shots/shot_042_strip.jpg)

- 背景 #06090d；其他主色 #151318 #222228 #38363c #4e5058；前景（画上去的那层）#808d96 #545860 #c0c7cc #131419
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#42 78.3–83.5s](shots/shot_042_elements.jpg)

- [截图 L1](shots/shot_042_ly_01.jpg) [截图 L2](shots/shot_042_ly_02.jpg) · 持续运动层：100% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #44 86.7–89.9s · 2 个</summary>

![#44 86.7–89.9s](shots/shot_044_strip.jpg)

- 背景 #0d0a0d；其他主色 #343234 #282729 #19181a #626060；前景（画上去的那层）#cccccd #a09ea1 #f7f6f8 #807262
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#44 86.7–89.9s](shots/shot_044_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 37%–63%，y 6%–34% · #373537 · [截图](shots/shot_044_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 55%–99%，y 24%–98% · #cfced0 · [截图](shots/shot_044_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 0%–7%，y 29%–55% · #030103 · [截图](shots/shot_044_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 93%–100%，y 29%–55% · #030103 · [截图](shots/shot_044_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 83%–88%，y 44%–52% · #69676c · [截图](shots/shot_044_st_05.jpg)
1. 86.80–87.07s · 中左（x 11%–51%，y 24%–76%） · 出现，向右展开（描线/生长/擦除），匀速 · #9f9d9f · [截图](shots/shot_044_el_01.jpg)
2. 88.07–88.13s · 下（x 36%–64%，y 88%–96%） · 变化，瞬间 · #7d7b7b · [截图](shots/shot_044_el_02.jpg)

</details>

<details class="ref"><summary>动效 #45 89.9–92.2s · 14 个</summary>

![#45 89.9–92.2s](shots/shot_045_strip.jpg)

- 背景 #0d1318；其他主色 #13191c #1d2624 #28322e #5d635e；前景（画上去的那层）#87938c #656d68 #3b4847 #b7b5ac
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#45 89.9–92.2s](shots/shot_045_elements.jpg)

- [截图 L1](shots/shot_045_ly_01.jpg) [截图 L2](shots/shot_045_ly_02.jpg) · 持续运动层：46% 的画面整镜都在动（x 11%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 90.03–91.77s · 下左（x 24%–31%，y 64%–72%） · 消失，先慢后快 · #43494b · [截图](shots/shot_045_el_01.jpg)
2. 90.03–92.03s · 下（x 20%–51%，y 80%–88%） · 消失，向右移动，缓入缓出 · #6d6e67 · [截图](shots/shot_045_el_02.jpg)
3. 90.90–92.03s · 上（x 42%–55%，y 0%–12%） · 消失，向上移动，缓入缓出 · #8d9083 · [截图](shots/shot_045_el_03.jpg)
4. 90.90–91.23s · 上右（x 60%–100%，y 0%–28%） · 消失，向上展开（描线/生长/擦除），匀速 · #373f3f · [截图](shots/shot_045_el_04.jpg)
5. 90.90–92.03s · 上（x 27%–49%，y 16%–24%） · 消失，向上移动，先快后慢 · #444a3f · [截图](shots/shot_045_el_05.jpg)
6. 90.90–91.37s · 下（x 33%–58%，y 96%–100%） · 消失，缓入缓出 · #34393b · [截图](shots/shot_045_el_06.jpg)
7. 90.97–91.63s · 中右（x 93%–100%，y 28%–44%） · 出现，向上移入，先快后慢 · #19201f · [截图](shots/shot_045_el_07.jpg)
8. 91.03–91.50s · 下（x 49%–71%，y 60%–76%） · 出现，向上移入，缓入缓出 · #575850 · [截图](shots/shot_045_el_08.jpg)
9. 91.17–91.30s · 中右（x 91%–100%，y 56%–76%） · 变化，向上移动，瞬间 · #121517 · [截图](shots/shot_045_el_09.jpg)
10. 91.83–92.10s · 上左（x 20%–29%，y 0%–20%） · 消失，向左移动，匀速 · #8c8073 · [截图](shots/shot_045_el_10.jpg)
11. 91.90–92.10s · 中左（x 0%–13%，y 0%–100%） · 变化，向左移动，匀速 · #14181d · [截图](shots/shot_045_el_11.jpg)
12. 91.90–92.03s · 下（x 29%–71%，y 88%–96%） · 变化，向右移动，瞬间 · #454445 · [截图](shots/shot_045_el_12.jpg)
13. 92.10–92.17s · 上右（x 67%–89%，y 16%–40%） · 变化，瞬间 · #192425 · [截图](shots/shot_045_el_13.jpg)
14. 92.10–92.17s · 下右（x 76%–87%，y 52%–84%） · 变化，瞬间 · #202927 · [截图](shots/shot_045_el_14.jpg)

</details>

<details class="ref"><summary>动效 #47 93.3–94.7s · 1 个</summary>

![#47 93.3–94.7s](shots/shot_047_strip.jpg)

- 背景 #10141b；其他主色 #171c20 #262a2c #404344 #575d5a；前景（画上去的那层）#38413c #5f6461 #8b8c89 #c2c0c3
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#47 93.3–94.7s](shots/shot_047_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 11%–29%，y 0%–39% · #565b5b · [截图](shots/shot_047_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 30%–89%，y 0%–100% · #636b5e · [截图](shots/shot_047_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 31%–37%，y 14%–24% · #445c60 · [截图](shots/shot_047_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 52%–55%，y 19%–34% · #626564 · [截图](shots/shot_047_st_04.jpg)
- S5. 整镜不动：竖线 · x 8%–10%，y 22%–86% · #282d32 · [截图](shots/shot_047_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 13%–20%，y 53%–57% · #6a7070 · [截图](shots/shot_047_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #838085 · [截图](shots/shot_047_st_07.jpg)
- S8. 整镜不动：横线 · x 28%–72%，y 89%–97% · #a4a2a3 · [截图](shots/shot_047_st_08.jpg)
- 持续运动层：1% 的画面整镜都在动（x 31%–98%，y 40%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 93.60–94.20s · 中（x 40%–56%，y 48%–60%） · 变化，向右移动，缓入缓出 · #474a4a · [截图](shots/shot_047_el_01.jpg)

</details>

<details class="ref"><summary>动效 #48 94.7–112.1s · 6 个</summary>

![#48 94.7–112.1s](shots/shot_048_strip.jpg)

- 背景 #0f0d10；其他主色 #2f2d2f #1e1d1f #304670 #464649；前景（画上去的那层）#a2a0a3 #67676e #dedddf #5076bd
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#48 94.7–112.1s](shots/shot_048_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 35%–63%，y 6%–24% · #373537 · [截图](shots/shot_048_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–7%，y 29%–56% · #030103 · [截图](shots/shot_048_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 93%–100%，y 29%–56% · #030103 · [截图](shots/shot_048_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #8a8688 · [截图](shots/shot_048_st_04.jpg)
1. 97.53–101.07s · 中左（x 13%–20%，y 40%–56%） · 变化，向下移动，先快后慢 · #131113 · [截图](shots/shot_048_el_01.jpg)
2. 97.53–101.07s · 中右（x 80%–87%，y 40%–56%） · 变化，向下移动，先快后慢 · #131113 · [截图](shots/shot_048_el_02.jpg)
3. 105.60–105.67s · 中（x 27%–73%，y 48%–60%） · 变化，瞬间 · #2e456e · [截图](shots/shot_048_el_03.jpg)
4. 110.27–110.80s · 上（x 22%–78%，y 24%–36%） · 变化，缓入缓出 · #757375 · [截图](shots/shot_048_el_04.jpg)
5. 110.27–110.33s · 中（x 24%–76%，y 44%–64%） · 变化，瞬间 · #4d5077 · [截图](shots/shot_048_el_05.jpg)
6. 110.27–110.33s · 下（x 38%–62%，y 88%–96%） · 变化，瞬间 · #706d6d · [截图](shots/shot_048_el_06.jpg)

</details>

<details class="ref"><summary>动效 #49 112.1–114.5s · 2 个</summary>

![#49 112.1–114.5s](shots/shot_049_strip.jpg)

- 背景 #101013；其他主色 #2f2e30 #222123 #2e4771 #6b6f7b；前景（画上去的那层）#4f76be #90939e #cdccd1 #575c6c
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#49 112.1–114.5s](shots/shot_049_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 35%–63%，y 6%–33% · #373537 · [截图](shots/shot_049_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–7%，y 29%–56% · #030103 · [截图](shots/shot_049_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 93%–100%，y 29%–56% · #030103 · [截图](shots/shot_049_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 11%–89%，y 42%–64% · #4e77c0 · [截图](shots/shot_049_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #8a8688 · [截图](shots/shot_049_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 39%–60%，y 89%–97% · #aaa9a8 · [截图](shots/shot_049_st_06.jpg)
- [截图 L1](shots/shot_049_ly_01.jpg) [截图 L2](shots/shot_049_ly_02.jpg) · 持续运动层：4% 的画面整镜都在动（x 27%–98%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 112.13–113.73s · 下（x 24%–42%，y 72%–84%） · 出现，向上移入，缓入缓出 · #a3a1a3 · [截图](shots/shot_049_el_01.jpg)
2. 112.20–112.60s · 上（x 29%–71%，y 24%–36%） · 出现，向右移入，缓入缓出 · #8b898b · [截图](shots/shot_049_el_02.jpg)

</details>

<details class="ref"><summary>动效 #50 114.5–125.2s · 4 个</summary>

![#50 114.5–125.2s](shots/shot_050_strip.jpg)

- 背景 #101013；其他主色 #302f31 #222123 #89888a #4d4c4e；前景（画上去的那层）#7a716f #f6f4f6 #b4b3b5 #117fb0
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#50 114.5–125.2s](shots/shot_050_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 37%–63%，y 6%–28% · #373537 · [截图](shots/shot_050_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–7%，y 29%–56% · #030103 · [截图](shots/shot_050_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 93%–100%，y 29%–56% · #030103 · [截图](shots/shot_050_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 78%–100%，y 86%–98% · #898587 · [截图](shots/shot_050_st_04.jpg)
1. 114.53–117.80s · 下（x 29%–73%，y 80%–84%） · 消失，向右展开（描线/生长/擦除），匀速 · #494749 · [截图](shots/shot_050_el_01.jpg)
2. 114.80–117.73s · 上（x 27%–73%，y 24%–28%） · 变化，向右移动，先快后慢 · #343234 · [截图](shots/shot_050_el_02.jpg)
3. 119.00–119.47s · 中（x 13%–87%，y 36%–64%） · 变化，匀速 · #747274 · [截图](shots/shot_050_el_03.jpg)
4. 123.40–123.47s · 下（x 36%–64%，y 88%–96%） · 变化，瞬间 · #7a7877 · [截图](shots/shot_050_el_04.jpg)

</details>

<details class="ref"><summary>动效 #54 132.3–132.8s · 0 个</summary>

![#54 132.3–132.8s](shots/shot_054_strip.jpg)

- 背景 #090c0b；其他主色 #262a27 #1b1a19 #323630 #464940；前景（画上去的那层）#414648 #556682 #969795 #ced0d0
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#54 132.3–132.8s](shots/shot_054_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 66%–97%，y 0%–52% · #2b2d29 · [截图](shots/shot_054_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 53%–56%，y 56%–64% · #262d2c · [截图](shots/shot_054_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 56%–100%，y 57%–98% · #48617e · [截图](shots/shot_054_st_03.jpg)
- [截图 L1](shots/shot_054_ly_01.jpg) [截图 L2](shots/shot_054_ly_02.jpg) · 持续运动层：17% 的画面整镜都在动（x 0%–100%，y 8%–92%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #56 139.4–141.2s · 3 个</summary>

![#56 139.4–141.2s](shots/shot_056_strip.jpg)

- 背景 #2c2824；其他主色 #120d0a #1e1916 #3c3931 #1c3554；前景（画上去的那层）#858489 #36638f #454544 #c1c1c5
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#56 139.4–141.2s](shots/shot_056_elements.jpg)

- [截图 L1](shots/shot_056_ly_01.jpg) [截图 L2](shots/shot_056_ly_02.jpg) · 持续运动层：90% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 139.70–139.90s · 下右（x 67%–87%，y 60%–88%） · 出现，向左移入，先慢后快 · #213855 · [截图](shots/shot_056_el_01.jpg)
2. 140.77–141.17s · 上（x 36%–47%，y 16%–36%） · 消失，向上移动，先慢后快 · #241a15 · [截图](shots/shot_056_el_02.jpg)
3. 140.83–141.17s · 中（x 38%–82%，y 44%–84%） · 变化，向左移动，先慢后快 · #232826 · [截图](shots/shot_056_el_03.jpg)

</details>

<details class="ref"><summary>动效 #58 141.8–144.6s · 0 个</summary>

![#58 141.8–144.6s](shots/shot_058_strip.jpg)

- 背景 #0c0806；其他主色 #1f1d1c #181310 #272826 #3d3a32；前景（画上去的那层）#7a8089 #b4b6bb #494d51 #3b638c
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#58 141.8–144.6s](shots/shot_058_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 69%–76%，y 60%–68% · #194464 · [截图](shots/shot_058_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 69%–82%，y 72%–76% · #112f51 · [截图](shots/shot_058_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 67%–87%，y 80%–88% · #466493 · [截图](shots/shot_058_st_03.jpg)
- [截图 L1](shots/shot_058_ly_01.jpg) [截图 L2](shots/shot_058_ly_02.jpg) · 持续运动层：27% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #63 171.0–174.0s · 0 个</summary>

![#63 171.0–174.0s](shots/shot_063_strip.jpg)

- 背景 #0a0f1c；其他主色 #151525 #191d30 #2c2f3e #4b4d58；前景（画上去的那层）#f6f5f8 #787881 #55555d #a5a6af
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#63 171.0–174.0s](shots/shot_063_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #c9c8cc · [截图](shots/shot_063_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 48%–64%，y 47%–55% · #90909c · [截图](shots/shot_063_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #73747e · [截图](shots/shot_063_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：每分钟 21.4 刀，实拍镜头平均 1.24s；机位/场景 3 个；同机位跳切 0 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 98%；转场 模糊转场×3、硬切×51、叠化×1、闪亮切×1、故障转场×1、跳剪×4、旋转转场×1

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 41.6–42.1s | #28 | 模糊转场，0.5 秒 |
| 51.6–51.9s | #29 | 旋转转场，0.3 秒 |
| 65.2–65.3s | #34 | 闪亮切，0.1 秒 |
| 74.3–74.7s | #41 | 模糊转场，0.4 秒 |
| 92.0–92.2s | #46 | 模糊转场，0.3 秒 |
| 126.4–127.2s | #52 | 叠化，0.7 秒 |
| 131.7–132.0s | #53 | 故障转场，0.3 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:02.233 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 59%，代码/模板渲染 22%，AI 生成视频 7%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 29%、95% 像素仅用 53 种颜色、横竖直边 39%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#2 00:02.233–00:03.933 · 3D 渲染</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 56%，代码/模板渲染 13%，AI 生成视频 13%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 30%、95% 像素仅用 46 种颜色、横竖直边 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#3 00:03.933–00:05.167 · 实拍；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.2:1（相差 0.3 档）；柔光（几乎没有明暗分界）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 60%，AI 生成视频 24%，3D 渲染 7%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=3.71、用色 95 种、平坦块 0%
  - 时域噪声 2.14、逐像素不变比例 8%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#4 00:05.167–00:06.033 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 30%，3D 渲染 30%，实拍 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 44 种、平坦块 7%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#5 00:06.033–00:08.033 · 代码/模板渲染</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 65%，AI 生成视频 10%，3D 渲染 10%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 25%、95% 像素仅用 9 种颜色、横竖直边 32%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#6 00:08.033–00:09.600 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 30%，3D 渲染 22%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 65 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#7 00:09.600–00:10.933 · 实拍 + 代码/剪辑叠加（图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；夜景/弱光环境光，没有专门补光；主光画面左侧偏前方；光比约 1.5:1（相差 0.6 档）；中等柔度

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 55%，AI 生成视频 18%，3D 渲染 15%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.47、用色 74 种、平坦块 0%
  - 时域噪声 1.89、逐像素不变比例 13%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#8 00:10.933–00:12.433 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 34%，代码/模板渲染 4%（deterministic）
- ⚠️ 待确认：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.79、用色 98 种、平坦块 1%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#9 00:12.433–00:13.400 · 3D 渲染 + 代码/剪辑叠加（动态贴纸/GIF）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 29%，AI 生成视频 25%，实拍 21%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#10 00:13.400–00:13.833 · AI 生成视频 + 代码/剪辑叠加（动态贴纸/GIF）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 51%，实拍 33%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：AI 还是实拍待确认：没有 24fps 源的重复帧、没有 AIGC 或生成工具标识，判 AI 主要靠画面干净、传感器噪声少；从平台下载、重新压缩过的实拍也会这样，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.42、用色 174 种、平坦块 1%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#11 00:13.833–00:14.333 · AI 生成视频</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 30%，3D 渲染 19%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.43、用色 119 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#12 00:14.333–00:14.833 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 44%，实拍 37%，3D 渲染 8%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.74、用色 105 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#13 00:14.833–00:16.400 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 28%，代码/模板渲染 27%，AI 生成视频 22%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#14 00:16.400–00:17.133 · 代码/模板渲染</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 42%，3D 渲染 25%，AI 生成视频 15%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 27%，每百个亮像素 10 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 24%、95% 像素仅用 55 种颜色、横竖直边 29%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#15 00:17.133–00:17.933 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 33%，AI 生成视频 27%，实拍 22%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#16 00:17.933–00:18.500 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面左侧偏前方；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，实拍 37%，3D 渲染 7%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.28、用色 111 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#17 00:18.500–00:18.967 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 29%，AI 生成视频 27%，实拍 22%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#18 00:18.967–00:19.300 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光画面右侧（侧光）；硬光（明暗分界清楚）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，实拍 31%，3D 渲染 18%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 73 种、平坦块 7%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#19 00:19.300–00:19.800 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 50%，AI 生成视频 16%，代码/模板渲染 14%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 38%、95% 像素仅用 72 种颜色、横竖直边 26%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#20 00:19.800–00:20.300 · 代码/模板渲染</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 57%，3D 渲染 22%，AI 生成视频 8%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 14%，每百个亮像素 10 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 1%、95% 像素仅用 46 种颜色、横竖直边 34%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#21 00:20.300–00:22.167 · AI 生成视频</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.45、用色 144 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#22 00:22.167–00:22.833 · 代码/模板渲染</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 77%，3D 渲染 15%，AI 生成视频 1%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 3%，每百个亮像素 11 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 1%、95% 像素仅用 73 种颜色、横竖直边 18%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#23 00:22.833–00:23.067 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；硬光（明暗分界清楚）；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.47、用色 144 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#24 00:23.067–00:23.767 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，3D 渲染 27%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 69 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#25 00:23.767–00:25.467 · 代码/模板渲染</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 32%，AI 生成视频 29%，实拍 24%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#26 00:25.467–00:29.000 · 代码/模板渲染</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 60%，3D 渲染 15%，AI 生成视频 11%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 26%，每百个亮像素 15 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 32%、95% 像素仅用 137 种颜色、横竖直边 44%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#27 00:29.000–00:41.633 · 代码/模板渲染</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 71%，AI 生成视频 9%，3D 渲染 8%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 20%、95% 像素仅用 26 种颜色、横竖直边 39%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#28 00:41.633–00:51.633 · 代码/模板渲染</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：44.63s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 45%，AI 生成视频 39%，3D 渲染 9%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（19%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#29 00:51.633–01:00.667 · 代码/模板渲染</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 70%，AI 生成视频 17%，3D 渲染 9%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 21%、95% 像素仅用 14 种颜色、横竖直边 41%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（21%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#30 01:00.667–01:03.567 · 3D 渲染</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 43%，AI 生成视频 20%，实拍 16%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#31 01:03.567–01:04.133 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 47%，AI 生成视频 19%，实拍 16%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#32 01:04.133–01:04.833 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 31%，AI 生成视频 30%，实拍 25%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.42、用色 28 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#33 01:04.833–01:05.300 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_033](shots/shot_033.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，3D 渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.19、用色 62 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#34 01:05.300–01:06.100 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_034](shots/shot_034.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 30%，3D 渲染 30%，实拍 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.17、用色 53 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#35 01:06.100–01:06.667 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_035](shots/shot_035.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 32%，AI 生成视频 29%，实拍 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#36 01:06.667–01:07.300 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_036](shots/shot_036.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 29%，AI 生成视频 24%，实拍 20%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#37 01:07.300–01:08.933 · 代码/模板渲染</summary>

![shot_037](shots/shot_037.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 50%，3D 渲染 22%，AI 生成视频 21%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由程序生成的彩虹色场（分形/着色器）构成、几乎没有材质纹理（细纹理像素 18%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 17%、95% 像素仅用 53 种颜色、横竖直边 28%
  - 重复帧呈 25→30? 规律（7%，周期 5）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#38 01:08.933–01:10.900 · 代码/模板渲染</summary>

![shot_038](shots/shot_038.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 64%，AI 生成视频 23%，3D 渲染 8%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 17%、95% 像素仅用 16 种颜色、横竖直边 44%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（28%，周期 4）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#39 01:10.900–01:12.800 · 代码/模板渲染</summary>

![shot_039](shots/shot_039.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 84%，3D 渲染 8%，AI 生成视频 2%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 33%、95% 像素仅用 14 种颜色、横竖直边 49%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#40 01:12.800–01:14.300 · 代码/模板渲染</summary>

![shot_040](shots/shot_040.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 69%，AI 生成视频 10%，实拍 8%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 17%、95% 像素仅用 15 种颜色、横竖直边 45%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#41 01:14.300–01:18.267 · 代码/模板渲染</summary>

![shot_041](shots/shot_041.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 53%，3D 渲染 26%，AI 生成视频 9%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 20%、95% 像素仅用 19 种颜色、横竖直边 49%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#42 01:18.267–01:23.533 · 代码/模板渲染</summary>

![shot_042](shots/shot_042.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 38%，3D 渲染 26%，AI 生成视频 16%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 21%，每百个亮像素 6 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 17%、95% 像素仅用 124 种颜色、横竖直边 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#43 01:23.533–01:26.667 · AI 生成视频</summary>

![shot_043](shots/shot_043.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，3D 渲染 16%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.38、用色 58 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#44 01:26.667–01:29.900 · 代码/模板渲染</summary>

![shot_044](shots/shot_044.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 42%，AI 生成视频 42%，3D 渲染 8%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（20%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#45 01:29.900–01:32.167 · 代码/模板渲染</summary>

![shot_045](shots/shot_045.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 76%，3D 渲染 16%，AI 生成视频 1%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 8%，每百个亮像素 11 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 31%、95% 像素仅用 45 种颜色、横竖直边 34%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#46 01:32.167–01:33.333 · 实拍 + 代码/剪辑叠加（图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_046](shots/shot_046.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.1:1（相差 0.1 档）；柔光（几乎没有明暗分界）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 44%，AI 生成视频 42%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.92、用色 186 种、平坦块 7%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#47 01:33.333–01:34.667 · 代码/模板渲染</summary>

![shot_047](shots/shot_047.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 87%，3D 渲染 7%，AI 生成视频 2%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 9%，每百个亮像素 17 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 56%、95% 像素仅用 19 种颜色、横竖直边 32%
  - 背景 95% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 25→30? 规律（9%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#48 01:34.667–01:52.067 · 代码/模板渲染</summary>

![shot_048](shots/shot_048.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 53%，AI 生成视频 30%，3D 渲染 10%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：嵌入视频片段
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 22%、95% 像素仅用 13 种颜色、横竖直边 30%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（15%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#49 01:52.067–01:54.467 · 代码/模板渲染</summary>

![shot_049](shots/shot_049.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 70%，3D 渲染 12%，AI 生成视频 7%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 22%、95% 像素仅用 26 种颜色、横竖直边 45%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#50 01:54.467–02:05.233 · 代码/模板渲染</summary>

![shot_050](shots/shot_050.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 73%，AI 生成视频 8%，3D 渲染 8%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 20%、95% 像素仅用 14 种颜色、横竖直边 39%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#51 02:05.233–02:06.867 · AI 生成视频</summary>

![shot_051](shots/shot_051.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，3D 渲染 29%，实拍 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 45 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#52 02:06.867–02:11.733 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_052](shots/shot_052.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 44%，AI 生成视频 39%，代码/模板渲染 10%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 重复帧呈 24→30 规律（16%，周期 5）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#53 02:11.733–02:12.300 · AI 生成视频</summary>

![shot_053](shots/shot_053.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：74% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 1%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.15、用色 39 种、平坦块 9%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#54 02:12.300–02:12.833 · 代码/模板渲染</summary>

![shot_054](shots/shot_054.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 58%，3D 渲染 22%，AI 生成视频 8%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 21%，每百个亮像素 9 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 30%、95% 像素仅用 39 种颜色、横竖直边 28%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#55 02:12.833–02:19.433 · AI 生成视频</summary>

![shot_055](shots/shot_055.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 34%，3D 渲染 10%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.37、用色 83 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#56 02:19.433–02:21.200 · 代码/模板渲染</summary>

![shot_056](shots/shot_056.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 38%，AI 生成视频 25%，3D 渲染 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：47% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 3%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 21%，每百个亮像素 12 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 3%、95% 像素仅用 26 种颜色、横竖直边 25%
  - 重复帧呈 25→30? 规律（6%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 100% 的采样帧有正脸且机位固定，音轨有人声

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#57 02:21.200–02:21.833 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_057](shots/shot_057.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光画面右侧（侧光）；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 37%，AI 生成视频 24%，实拍 20%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#58 02:21.833–02:24.633 · 代码/模板渲染</summary>

![shot_058](shots/shot_058.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 37%，AI 生成视频 26%，3D 渲染 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：46% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 2%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 20%，每百个亮像素 13 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 2%、95% 像素仅用 29 种颜色、横竖直边 26%
  - 重复帧呈 25→30? 规律（9%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 83% 的采样帧有正脸且机位固定，音轨有人声

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#59 02:24.633–02:30.533 · 3D 渲染</summary>

![shot_059](shots/shot_059.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 54%，AI 生成视频 14%，代码/模板渲染 13%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 29%、95% 像素仅用 51 种颜色、横竖直边 22%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#60 02:30.533–02:33.500 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_060](shots/shot_060.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 34%，代码/模板渲染 12%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.37、用色 104 种、平坦块 13%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#61 02:33.500–02:34.033 · 3D 渲染</summary>

![shot_061](shots/shot_061.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 41%，AI 生成视频 20%，实拍 17%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#62 02:34.033–02:51.033 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_062](shots/shot_062.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 39%，实拍 32%，3D 渲染 18%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 99 种、平坦块 16%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#63 02:51.033–02:54.033 · 代码/模板渲染</summary>

![shot_063](shots/shot_063.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 79%，AI 生成视频 10%，屏幕录制/截图 7%（deterministic）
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
