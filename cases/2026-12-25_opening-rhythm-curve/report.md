# 这条视频是怎么做的：douyin_7719495712387435816.mp4

**怎么做的**：混合制作：代码/模板渲染 53% + 3D 渲染 29% + AI 生成视频 17% + 实拍 1%

- 1:20 · 横屏 16:9 · 47 个镜头，平均 1.7 秒一个
- 判断可靠度 54%，依据：工具测量
- ⚠️ **画面还没经过看图模型**：实拍 / AI / 3D / 代码渲染只靠像素统计，平台转码后经常整体判错。先开 VLM 或让 agent 看图复核，再按这份报告去复刻
- ⚠️ 有 44 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | 代码/模板渲染 17 镜（53%）、3D 渲染 13 镜（29%）、AI 生成视频 15 镜（17%），待确认、实拍 2 镜（<1%），待确认；含真实素材 2 镜（1%） | 分 2 个场景拍；AI 分 8 次生成；录屏 / 代码做动效 |
| **后期包装** | 另有 1 处疑似贴纸（画面里一块突然变了，可能只是画面内容），需要看图确认；贴纸/动图 动态贴纸/GIF 2 处；可能的音效卡点（信号候选，待确认）：切镜 9 处、贴纸出现 1 处 | 导出 `packaging/timeline.json` 对齐时间轴 |
| **声音配置** | 人声（TTS 配音）、音效 21 处 | 人声：TTS 配音；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.4 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:01.1 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:01.9 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:02.3 · 1.7s | — | 平滑运镜 | 代码/模板渲染 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:03.9 · 3.1s | — | 固定（主体在动） | 代码/模板渲染 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:07.0 · 0.4s | — | 手持晃动 | AI 生成视频 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:07.4 · 0.3s | — | 固定 | AI 生成视频 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:07.7 · 0.8s | — | 固定（主体在动） | AI 生成视频 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:08.5 · 1.2s | — | 固定（主体在动） | 代码/模板渲染 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:09.7 · 0.5s | — | 平滑运镜 | 代码/模板渲染 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:10.2 · 2.0s | — | 固定 | 代码/模板渲染 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:12.2 · 1.6s | — | 固定 | 3D 渲染 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:13.8 · 2.5s | — | 固定 | 代码/模板渲染 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:16.2 · 1.7s | — | 固定 | 3D 渲染 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:17.9 · 0.4s | — | 平滑运镜 | 3D 渲染 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:18.3 · 0.5s | — | 平滑运镜 | 3D 渲染 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:18.8 · 0.9s | — | 平滑运镜 | AI 生成视频 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:19.7 · 2.2s | — | 平滑运镜 | 3D 渲染 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:21.9 · 1.7s | — | 固定 | 3D 渲染 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:23.6 · 6.7s | — | 固定 | 代码/模板渲染 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:30.3 · 0.5s | — | 手持晃动 | 实拍 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:30.8 · 0.2s | — | 手持晃动 | 实拍 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:31.0 · 0.7s | — | 平滑运镜 | 3D 渲染 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:31.7 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:32.0 · 0.4s | — | 手持晃动 | AI 生成视频 |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:32.4 · 1.5s | — | 固定 | AI 生成视频 |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:33.9 · 5.4s | — | 固定 | 代码/模板渲染 |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:39.3 · 4.4s | — | 固定 | 代码/模板渲染 |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:43.8 · 1.5s | — | 固定 | 3D 渲染 |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:45.2 · 3.5s | — | 固定 | 代码/模板渲染 |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:48.7 · 2.6s | — | 固定 | 代码/模板渲染 |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:51.3 · 2.0s | — | 固定 | 3D 渲染 |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:53.3 · 3.7s | — | 固定 | 3D 渲染 |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:57.0 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:57.4 · 2.8s | — | 平滑运镜 | 3D 渲染 |
| 37 | ![#37](shots/shot_037_first.jpg) | 1:00.1 · 1.0s | — | 固定 | 3D 渲染 |
| 38 | ![#38](shots/shot_038_first.jpg) | 1:01.2 · 1.4s | — | 固定 | 代码/模板渲染 |
| 39 | ![#39](shots/shot_039_first.jpg) | 1:02.6 · 1.8s | — | 固定 | AI 生成视频 |
| 40 | ![#40](shots/shot_040_first.jpg) | 1:04.4 · 0.3s | — | 固定 | 代码/模板渲染 |
| 41 | ![#41](shots/shot_041_first.jpg) | 1:04.7 · 0.3s | — | 固定 | 代码/模板渲染 |
| 42 | ![#42](shots/shot_042_first.jpg) | 1:05.0 · 0.4s | — | 固定 | AI 生成视频 |
| 43 | ![#43](shots/shot_043_first.jpg) | 1:05.4 · 0.7s | — | 固定 | 代码/模板渲染 |
| 44 | ![#44](shots/shot_044_first.jpg) | 1:06.1 · 3.9s | — | 固定 | AI 生成视频 |
| 45 | ![#45](shots/shot_045_first.jpg) | 1:10.0 · 3.8s | — | 固定 | 代码/模板渲染 |
| 46 | ![#46](shots/shot_046_first.jpg) | 1:13.8 · 3.6s | — | 平滑运镜 | 3D 渲染 |
| 47 | ![#47](shots/shot_047_first.jpg) | 1:17.4 · 3.0s | — | 固定（主体在动） | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）；人脸检测器在这些镜头看到脸（真人或角色）：#7、#10、#18、#22、#25、#26

## 拍法与打光

- 取景：景别 中景 100%；主体是画面清晰区域（没有人脸，景别为估算）
- 机位：手持 100%；常见运镜 摇/移
- 打光：单侧主光，补光很弱（明暗对比强）。主光 画面右侧（侧光），与主体同高；光比 约 3.2:1（相差 1.7 档）；中等柔度；色温偏冷（日光/冷白 LED）；背景明显虚化（浅景深/人像模式）
- 调色：自然（接近原色）；饱和度正常、对比正常、黑位正常、整体中性

<details class="ref"><summary>逐项测量与看图结果（5 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 中景 | 测量 |
| 机位 | 拍摄方式 | 手持 | 测量 |
| 打光 | 软硬 | 中等柔度 | 测量 |
| 打光 | 色温 | 偏冷（日光/冷白 LED） | 测量 |
| 调色 | 调色风格 | 自然（接近原色） | 测量 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 另有 1 处疑似贴纸（画面里一块突然变了，可能只是画面内容），需要看图确认
- 贴纸/动图 动态贴纸/GIF 2 处
- 可能的音效卡点（信号候选，待确认）：切镜 9 处、贴纸出现 1 处

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 2.00–3.80s | 动态贴纸/GIF | x80% y36% 宽10% 高18% | 在动 | 中（跨切镜不变） | ![sticker_01](packaging/sticker_01.jpg) |
| 64.80–65.30s | 动态贴纸/GIF | x35% y64% 宽10% 高18% | 在动 | 中（跨切镜不变） | ![sticker_02](packaging/sticker_02.jpg) |
| 66.70–69.90s | 静态贴纸/图片 | x45% y9% 宽40% 高46% | 静止 | 低 | ![sticker_03](packaging/sticker_03.jpg) |

- 复刻：贴纸和动图去素材库找同款

## 声音

**人声**

- 偏女声
- 来源：TTS 配音
- 复刻：TTS 配音：剪映「文本朗读」或其他配音工具，选相近的音色和语速

**音效**（21 处）

<details class="ref"><summary>全部 21 处音效</summary>

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 7.01s | [试听](sfx/sfx_01.wav) | hit | — | 切镜 |
| 7.51s | [试听](sfx/sfx_02.wav) | whoosh | — | 切镜 |
| 15.23s | [试听](sfx/sfx_03.wav) | hit | — | — |
| 17.83s | [试听](sfx/sfx_04.wav) | ding | — | 切镜 |
| 21.99s | [试听](sfx/sfx_05.wav) | pop | — | 切镜 |
| 22.15s | [试听](sfx/sfx_06.wav) | pop | — | — |
| 22.93s | [试听](sfx/sfx_07.wav) | hit | — | — |
| 25.36s | [试听](sfx/sfx_08.wav) | pop | — | — |
| 31.82s | [试听](sfx/sfx_09.wav) | whoosh | — | 切镜 |
| 42.85s | [试听](sfx/sfx_10.wav) | hit | — | — |
| 45.26s | [试听](sfx/sfx_11.wav) | whoosh | — | 切镜 |
| 51.29s | [试听](sfx/sfx_12.wav) | whoosh | — | 切镜 |
| 51.94s | [试听](sfx/sfx_13.wav) | ding | — | — |
| 55.46s | [试听](sfx/sfx_14.wav) | hit | — | — |
| 55.67s | [试听](sfx/sfx_15.wav) | hit | — | — |
| 56.17s | [试听](sfx/sfx_16.wav) | pop | — | — |
| 56.82s | [试听](sfx/sfx_17.wav) | ding | — | — |
| 57.13s | [试听](sfx/sfx_18.wav) | ding | — | 切镜 |
| 64.75s | [试听](sfx/sfx_19.wav) | pop | 动态贴纸/GIF出现 | 动态贴纸/GIF出现 |
| 72.62s | [试听](sfx/sfx_20.wav) | pop | — | — |
| 73.82s | [试听](sfx/sfx_21.wav) | ding | — | 切镜 |

</details>

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -16.1 dBFS，峰值 0.0 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 7.7dB，镜头内 6.1dB）
- 人声占 32% 时长，基频约 265.7Hz
- 人声来源：TTS 配音（TTS 配音 64%，真人录音 27%，AI 视频原生对白（随画面生成） 9%）
  - 人声和背景声跨切点连续：整条旁白是后期单独配上去的（TTS 或真人配音）
- 音效来源：音效库/剪辑软件后期添加（音效库/剪辑软件后期添加 57%，AI 视频模型随画面生成（原生音频） 29%，实拍同期声 14%）
  - 3D/动画类视频的卡通音效也常由程序合成或音效库添加（例如 capsule-cinema plush 配方用程序合成）

</details>

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL 等）时，设置 REA_VLM_BASE_URL、REA_VLM_API_KEY、REA_VLM_MODEL。配好后加 --vlm 重跑）：实拍 / AI / 3D 的区分只靠信号取证，建议配置多模态模型后加 --vlm 重跑，或由 agent 看图复核
- 镜头 #1（0.0–0.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #2（0.4–1.1s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #3（1.1–1.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #4（1.9–2.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（3.9–7.0s）：代码/模板渲染 只有 60% 置信，次选 3D 渲染
- 镜头 #6（3.9–7.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #7（7.0–7.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #8（7.4–7.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #9（7.7–8.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #10（8.5–9.7s）：代码/模板渲染 只有 33% 置信，次选 3D 渲染
- 镜头 #11（9.7–10.2s）：嵌入视频片段 是真实素材还是生成的，待确认
- 镜头 #12（10.2–12.2s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #13（12.2–13.8s）：3D 渲染 只有 43% 置信，次选 AI 生成视频
- 镜头 #14（13.8–16.2s）：代码/模板渲染 只有 36% 置信，次选 3D 渲染
- 镜头 #15（16.2–17.9s）：3D 渲染 只有 37% 置信，次选 AI 生成视频
- 镜头 #16（17.9–18.3s）：3D 渲染 只有 57% 置信，次选 代码/模板渲染
- 镜头 #17（18.3–18.8s）：3D 渲染 只有 47% 置信，次选 AI 生成视频
- 镜头 #18（18.8–19.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #19（19.7–21.9s）：3D 渲染 只有 43% 置信，次选 AI 生成视频
- 镜头 #20（21.9–23.6s）：3D 渲染 只有 46% 置信，次选 AI 生成视频
- 镜头 #21（23.6–30.3s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #22（30.3–30.8s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #23（30.8–31.0s）：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 镜头 #24（31.0–31.7s）：3D 渲染 只有 31% 置信，次选 AI 生成视频
- 镜头 #25（31.7–32.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #26（32.0–32.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #27（32.4–33.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #28（33.9–39.3s）：代码/模板渲染 只有 36% 置信，次选 3D 渲染
- 镜头 #29（39.3–43.8s）：代码/模板渲染 只有 40% 置信，次选 3D 渲染
- 镜头 #30（43.8–45.2s）：3D 渲染 只有 47% 置信，次选 AI 生成视频
- 镜头 #33（51.3–53.3s）：3D 渲染 只有 40% 置信，次选 AI 生成视频
- 镜头 #34（53.3–57.0s）：3D 渲染 只有 35% 置信，次选 AI 生成视频
- 镜头 #35（57.0–57.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #36（57.4–60.1s）：3D 渲染 只有 60% 置信，次选 代码/模板渲染
- 镜头 #37（60.1–61.2s）：3D 渲染 只有 50% 置信，次选 AI 生成视频
- 镜头 #39（62.6–64.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #40（64.4–64.7s）：代码/模板渲染 只有 30% 置信，次选 3D 渲染
- 镜头 #41（64.7–65.0s）：代码/模板渲染 只有 49% 置信，次选 3D 渲染
- 镜头 #42（65.0–65.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #44（66.1–70.0s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #46（73.8–77.4s）：3D 渲染 只有 35% 置信，次选 AI 生成视频
- 声音没有 AI 听过：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对
- 贴纸 / 动图 1 处需要看图确认是不是后期贴的（截图在 packaging/）：sticker_03 66.7s

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「动效科普 / 数据动画」。按下面的顺序做，每步要的细节在后面对应的小节里。另有 29% 的时长是「3D / 动画」，步骤里一起列了。

1. **写内容**：照分镜表的 47 个镜头逐镜写自己的画面
2. **备素材**：画面里的真实素材（实拍视频素材）要拿到原文件，清单见「要准备的素材」
3. **补提示词**：这次没开看图，生成单元里的镜头描述是空的；先让 agent 看图补写
4. **AI 生成**：8 次生成（共 37 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
5. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
6. **实拍镜头**：2 个镜头要自己拍，机位和布光见下方「拍摄」
7. **动效画面**：让 agent 出一版能改的工程，在它上面换文字和画面，不要从零写；第一版只是起点，和原片差在哪见「代码合成」
8. **配音**：原片是 TTS 配音；自己录或用 TTS 配
9. **剪辑**：按分镜表的顺序和时长剪，原片 47 个镜头、平均 1.7 秒一刀；11 处转场在「剪辑」
10. **字幕和花字**：贴纸/动图 2 处；时间和样式在「剪辑包装层」
11. **音效**：21 处，按「声音」里的时间点从音效库找同类的放上
12. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #22（成片 0.53s）
- 布光：单侧主光，补光很弱（明暗对比强），主光画面右侧，偏冷（日光/冷白 LED）
- 机位 中景 · 手持 · 摇/移：镜头 #22，成片 0.53s，建议拍 2.5s

**S2**：镜头 #23（成片 0.17s）
- 布光：夜景/弱光环境光，没有专门补光，主光画面右侧，中性（约 5000K）
- 机位 中景 · 手持 · 拉：镜头 #23，成片 0.17s，建议拍 2.2s

器材（按测得的光线推的）：
- 一盏灯从侧面低角度打，制造长影子
- 另一侧不补光或用黑卡吸光

### AI 生成

**分 8 次生成，共 37 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1–#4 | 0.0–2.3s | 生成 4s，剪到 2.3s | 参考图 |
| G2 | #7–#9、#13 | 7.0–8.5s、12.2–13.8s | 生成 4s，剪到 3.1s | 参考图 |
| G3 | #15–#18 | 16.2–19.7s | 生成 4s，剪到 3.5s | 参考图 |
| G4 | #19、#20 | 19.7–23.6s | 3.9s | 参考图 |
| G5 | #24–#27 | 31.0–33.9s | 生成 4s，剪到 2.9s | 参考图 |
| G6 | #30、#33–#35 | 43.8–45.2s、51.3–57.4s | 7.5s | 参考图 |
| G7 | #36、#37、#39、#42 | 57.4–61.2s、62.6–64.4s、65.0–65.4s | 6.0s | 参考图 |
| G8 | #44、#46 | 66.1–70.0s、73.8–77.4s | 生成 8s，剪到 7.5s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播建议单独 TTS 再混进去，方便改文案和卡时间
- 包装层：生成镜头上的贴纸属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（28 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #1 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_001_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot001.png` |
| #2 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_002_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot002.png` |
| #3 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_003_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot003.png` |
| #4 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_004_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot004.png` |
| #7 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
| #8 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_008_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot008.png` |
| #9 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #13 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_013_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot013.png` |
| #15 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_015_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot015.png` |
| #16 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_016_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot016.png` |
| #17 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_017_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot017.png` |
| #18 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_018_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot018.png` |
| #19 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_019_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot019.png` |
| #20 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_020_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot020.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |
| #25 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_025_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot025.png` |
| #26 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_026_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot026.png` |
| #27 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_027_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot027.png` |
| #30 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_030_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot030.png` |
| #33 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_033_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot033.png` |
| #34 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_034_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot034.png` |
| #35 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_035_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot035.png` |
| #36 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_036_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot036.png` |
| #37 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_037_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot037.png` |
| #39 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_039_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot039.png` |
| #42 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_042_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot042.png` |
| #44 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_044_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot044.png` |
| #46 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_046_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot046.png` |

- **#1 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧，镜头推
- **#2 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧，镜头推
- **#3 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧，镜头推
- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面左侧，镜头推
- **#7 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。大特写，主体在画面正中，镜头推
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面右侧
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#13 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#15 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中
- **#16 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#17 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中，镜头推
- **#18 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#19 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头推
- **#20 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头拉
- **#25 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面上部右侧
- **#26 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面上部右侧，镜头推
- **#27 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#30 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中
- **#33 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#34 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中
- **#35 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部正中，镜头拉
- **#36 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#37 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#39 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#42 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中
- **#44 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#46 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中，镜头拉

</details>

<details><summary>G1 · 镜头 #1–#4 · 2.3s</summary>

- 参考图：原片镜头 #1、#2、#3、#4 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.433, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.100, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.867, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #7–#9、#13 · 3.1s</summary>

- 参考图：原片镜头 #7、#8、#9、#13 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.400, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.733, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.533, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #15–#18 · 3.5s</summary>

- 参考图：原片镜头 #15、#16、#17、#18 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.667, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.034, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.567, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #19、#20 · 3.9s</summary>

- 参考图：原片镜头 #19、#20 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.200, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #24–#27 · 2.9s</summary>

- 参考图：原片镜头 #24、#25、#26、#27 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.700, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.033, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.433, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #30、#33–#35 · 7.5s</summary>

- 参考图：原片镜头 #30、#33、#34、#35 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.467, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.467, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:07.200, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #36、#37、#39、#42 · 6.0s</summary>

- 参考图：原片镜头 #36、#37、#39、#42 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.767, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.800, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:05.600, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #44、#46 · 7.5s</summary>

- 参考图：原片镜头 #44、#46 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:03.900, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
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

- 段1：镜头 #5、#6（2.3–7.0s）
- 段2：镜头 #10–#12（8.5–12.2s）
- 段3：镜头 #14（13.8–16.2s）
- 段4：镜头 #21（23.6–30.3s）
- 段5：镜头 #28、#29（33.9–43.8s）
- 段6：镜头 #31、#32（45.2–51.3s）
- 段7：镜头 #38（61.2–62.6s）
- 段8：镜头 #40、#41（64.4–65.0s）
- 段9：镜头 #43（65.4–66.1s）
- 段10：镜头 #45（70.0–73.8s）
- 段11：镜头 #47（77.4–80.4s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 粒子/点云：Three.js 粒子系统（点按目标形状采样，形状间插值变形，加辉光后期），用 @remotion/three 逐帧渲染
- 矢量图形：SVG 图形 + interpolate()/spring() 关键帧，按画面量出位置和节奏
- 线稿/点阵：SVG 路径用 stroke-dashoffset 逐帧描线，或 Canvas 按噪声场画流线 / 按目标形状排点；线宽、颜色、密度按画面量
- 界面/文档：HTML/CSS 按截图还原卡片和版式（圆角、阴影、字号），元素用 spring() 进场；真界面可直接录屏

粒子类镜头：每一镜粒子拼成什么形状、怎么动是复刻好坏的关键，章节牌、标注、数字等 HUD 文字用 HTML 层叠在上面，按下表逐镜做，不要所有镜头共用一个背景。

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #5 | 2.3–3.9s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 拉远 13%/s，旋转 | 底 #030e17 · #031421 #051929 #082334 #103244 · 前景 #233d4c #979b9f #5b6c75 #d8d8db | — |
| #6 | 3.9–7.0s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #06131b · #0a242d #1f363d #445353 #687671 · 前景 #697d75 #385454 #a6ab9e #f7f8f9 | — |
| #10 | 8.5–9.7s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #080c11 · #00568d #00467a #071528 #22202a · 前景 #085b8c #9ab0bb #628a9f #30455a | — |
| #11 | 9.7–10.2s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #040205 · #6e6c6e #171517 #525153 #908e90 · 前景 #8c898b #585658 #f1eff1 #bdbbbd | — |
| #12 | 10.2–12.2s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #070508 · #211f21 #151415 #313032 #6a6b6c · 前景 #f1f0f1 #8e8c8e #bbbabb #656365 | — |
| #14 | 13.8–16.2s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #060306 · #1d1515 #34231d #c2aa93 #59504d · 前景 #bfa690 #977e6c #503f38 #e5e2e2 | — |
| #21 | 23.6–30.3s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #040205 · #291a17 #655246 #522d1a #3d3634 · 前景 #777770 #4f4338 #afaea9 #edebea | — |
| #28 | 33.9–39.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #060306 · #34160a #512006 #b66b19 #864106 · 前景 #c47504 #5e3325 #c1a876 #f4f2f3 | — |
| #29 | 39.3–43.8s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #040205 · #1f1a1d #738892 #545659 #30343e · 前景 #c47508 #637e8b #d7cebf #46342a | — |
| #31 | 45.2–48.7s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #09060a · #030208 · 前景 #5f2f10 #7e7a7c #c07402 #c5c3c5 | — |
| #32 | 48.7–51.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #090a10 · #518699 #3e7893 #0d1e34 #0d3152 · 前景 #548294 #33708c #25425c | — |
| #38 | 61.2–62.6s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #09060a · #0c0d15 #10131e #4f4e50 · 前景 #817e7f #aba9a9 #504d4f #eaeaeb | — |
| #40 | 64.4–64.7s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #160d0b · #321c10 #523016 #8b5a24 #a2a28a · 前景 #704820 #f6f1ec #789a90 #b38544 | — |
| #41 | 64.7–65.0s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #140a12 · #33171b #621f16 #952712 #534949 · 前景 #cec4b6 #8a7a71 #692e19 #ce6a1a | — |
| #43 | 65.4–66.1s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #0a0912 · #0f1538 #0d0e22 #192e40 #444c54 · 前景 #91a3a1 #d1d8d4 #6d7777 #3a4855 | — |
| #45 | 70.0–73.8s | 线稿/点阵 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #d2d2d2 · #fcfdff #e4e2e5 #eeeff1 #bcbdbe · 前景 #a5a3a4 #7d7a7c #fffdfe #eecb6b | — |
| #47 | 77.4–80.4s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0b0f1b · #111322 #181d2f #2e303d #4f4e5a · 前景 #a5958e #faf8fb #65636c #c9c6c7 | — |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #5 | 2.3–3.9s | #0b1217 | #4d696d，中心 (0.91, 0.12)，半径 0.10 | #2a4650 #6e7d82 #c3cbcc | 108 | 0.02 0.03 0.98 0.82 | 推近 3%/s、逆时针转 1.4°/s、平移 (+0.9%, -1.0%)/s |
| scene_02 | #6 | 3.9–7.0s | #07151a | #3f4e4a，中心 (0.74, 0.55)，半径 0.20 | #38524f #79847b #c1c7c1 | 511 | 0.08 0.03 0.97 0.96 | 基本不动 |
| scene_03 | #10 | 8.5–9.7s | #0c0d0e | #0a5f8a，中心 (0.39, 0.34)，半径 0.21 | #0d587f #545f68 #c4c4c4 | 44 | 0.14 0.07 0.97 0.96 | 基本不动 |
| scene_04 | #11 | 9.7–10.2s | #060402 | #2b2d2e，中心 (0.58, 0.54)，半径 0.21 | #5b4432 #94bc9d #292e92 | 109 | 0.24 0.22 0.96 0.94 | — |
| scene_05 | #12 | 10.2–12.2s | #070606 | #555554，中心 (0.51, 0.51)，半径 0.27 | #f0f2f0 #b3b4b3 #6d6d6c | 63 | 0.19 0.22 0.96 0.96 | 基本不动 |
| scene_06 | #14 | 13.8–16.2s | #060403 | #aa957e，中心 (0.30, 0.56)，半径 0.16 | #b69f86 #665348 #edecea | 66 | 0.10 0.12 0.94 0.89 | 基本不动 |
| scene_07 | #21 | 23.6–30.3s | #070603 | #434845，中心 (0.56, 0.52)，半径 0.26 | #848c84 #46504a #e8ebe6 | 133 | 0.04 0.03 0.96 0.96 | 基本不动 |
| scene_08 | #28 | 33.9–36.6s | #060403 | #a69f9f，中心 (0.52, 0.49)，半径 0.15 | #f7f7f7 #5a1c1d #a09c9c | 143 | 0.09 0.09 0.96 0.96 | 基本不动 |
| scene_09 | #28 | 36.6–39.3s | #060403 | #a58331，中心 (0.59, 0.45)，半径 0.18 | #c57f08 #7e4913 #d4c58d | 70 | 0.10 0.13 0.93 0.94 | 从上一场景变形过来 |
| scene_10 | #29 | 39.3–41.8s | #060404 | #683d0a，中心 (0.36, 0.48)，半径 0.17 | #bc770d #433a34 #d5d1c2 | 133 | 0.05 0.06 0.97 0.96 | 基本不动 |
| scene_11 | #29 | 41.8–43.8s | #060403 | #385a65，中心 (0.48, 0.44)，半径 0.20 | #5c828c #895b18 #e4e0d2 | 128 | 0.09 0.06 0.95 0.95 | 从上一场景变形过来 |
| scene_12 | #31 | 45.2–48.7s | #0a0806 | #2f2e2c，中心 (0.93, 0.90)，半径 0.08 | #999a9a #d9dede #575353 | 16 | 0.36 0.54 0.98 0.96 | 基本不动 |
| scene_13 | #32 | 48.7–51.3s | #0d0b0c | #598b95，中心 (0.49, 0.27)，半径 0.24 | #4d8491 #27546b | 99 | 0.12 0.07 0.94 0.90 | 基本不动 |
| scene_14 | #38 | 61.2–62.6s | #0c0b09 | #31302e，中心 (0.93, 0.90)，半径 0.08 | #a0a09e #595655 #dfdfdd | 16 | 0.49 0.53 0.98 0.96 | 基本不动 |
| scene_15 | #40 | 64.4–64.7s | #110b09 | #766142，中心 (0.47, 0.49)，半径 0.16 | #745125 #8a9a77 #e2dbcc | 144 | 0.18 0.10 0.96 0.94 | — |
| scene_16 | #41 | 64.7–65.0s | #12090e | #886451，中心 (0.44, 0.31)，半径 0.17 | #d8d5c6 #a17955 #6a2f1a | 45 | 0.20 0.06 0.96 0.94 | — |
| scene_17 | #43 | 65.4–66.1s | #0e0b16 | #5f7f7e，中心 (0.49, 0.50)，半径 0.13 | #89a096 #dde5dd #46585d | 67 | 0.23 0.05 0.96 0.94 | 基本不动 |
| scene_18 | #45 | 70.0–71.5s | #dddcdc | #ffffff，中心 (0.57, 0.48)，半径 0.32 | #9c9d9c #646463 #e9cf6e | 359 | 0.02 0.02 0.62 0.97 | 基本不动 |
| scene_19 | #45 | 71.5–73.8s | #dddbdc | #ffffff，中心 (0.59, 0.47)，半径 0.30 | #a8a495 #6a6968 #fefefe | 457 | 0.02 0.01 0.81 0.97 | 从上一场景变形过来 |
| scene_20 | #47 | 77.4–80.4s | #0d1019 | #7a7b82，中心 (0.38, 0.45)，半径 0.11 | #f5f6f6 #b1a6a0 #6a6668 | 49 | 0.26 0.12 0.71 0.90 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #5 2.3–3.9s · 0 个</summary>

![#5 2.3–3.9s](shots/shot_005_strip.jpg)

- 背景 #030e17；其他主色 #031421 #051929 #082334 #103244；前景（画上去的那层）#233d4c #979b9f #5b6c75 #d8d8db
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#5 2.3–3.9s](shots/shot_005_elements.jpg)

- [截图 L1](shots/shot_005_ly_01.jpg) [截图 L2](shots/shot_005_ly_02.jpg) · 持续运动层：16% 的画面整镜都在动（x 0%–100%，y 0%–92%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #6 3.9–7.0s · 4 个</summary>

![#6 3.9–7.0s](shots/shot_006_strip.jpg)

- 背景 #06131b；其他主色 #0a242d #1f363d #445353 #687671；前景（画上去的那层）#697d75 #385454 #a6ab9e #f7f8f9
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#6 3.9–7.0s](shots/shot_006_elements.jpg)

- [截图 L1](shots/shot_006_ly_01.jpg) [截图 L2](shots/shot_006_ly_02.jpg) · 持续运动层：79% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 4.87–5.73s · 下左（x 11%–40%，y 68%–92%） · 变化，向下移动，缓入缓出 · #041d27 · [截图](shots/shot_006_el_01.jpg)
2. 5.40–5.73s · 下左（x 0%–9%，y 80%–100%） · 出现，向上移入，匀速 · #0f181f · [截图](shots/shot_006_el_02.jpg)
3. 5.73–5.80s · 下（x 33%–67%，y 92%–100%） · 消失，瞬间 · #6d6d70 · [截图](shots/shot_006_el_03.jpg)
4. 6.20–6.33s · 中（x 38%–44%，y 44%–56%） · 出现，向下移入，瞬间 · #bec3c4 · [截图](shots/shot_006_el_04.jpg)

</details>

<details class="ref"><summary>动效 #10 8.5–9.7s · 4 个</summary>

![#10 8.5–9.7s](shots/shot_010_strip.jpg)

- 背景 #080c11；其他主色 #00568d #00467a #071528 #22202a；前景（画上去的那层）#085b8c #9ab0bb #628a9f #30455a
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#10 8.5–9.7s](shots/shot_010_elements.jpg)

- [截图 L1](shots/shot_010_ly_01.jpg) [截图 L2](shots/shot_010_ly_02.jpg) · 持续运动层：56% 的画面整镜都在动（x 11%–98%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 8.60–8.67s · 上（x 49%–62%，y 0%–16%） · 变化，瞬间 · #04467b · [截图](shots/shot_010_el_01.jpg)
2. 8.60–8.80s · 下右（x 71%–87%，y 64%–76%） · 消失，先快后慢 · #03263e · [截图](shots/shot_010_el_02.jpg)
3. 8.60–9.27s · 下左（x 16%–27%，y 76%–88%） · 消失，向上移动，缓入缓出 · #104c72 · [截图](shots/shot_010_el_03.jpg)
4. 9.07–9.20s · 中右（x 82%–87%，y 60%–72%） · 出现，向下移入，瞬间 · #00172f · [截图](shots/shot_010_el_04.jpg)

</details>

<details class="ref"><summary>动效 #11 9.7–10.2s · 5 个</summary>

![#11 9.7–10.2s](shots/shot_011_strip.jpg)

- 背景 #040205；其他主色 #6e6c6e #171517 #525153 #908e90；前景（画上去的那层）#8c898b #585658 #f1eff1 #bdbbbd
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#11 9.7–10.2s](shots/shot_011_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 78%–99%，y 86%–98% · #878385 · [截图](shots/shot_011_st_01.jpg)
- [截图 L1](shots/shot_011_ly_01.jpg) [截图 L2](shots/shot_011_ly_02.jpg) · 持续运动层：23% 的画面整镜都在动（x 16%–93%，y 20%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 9.80–10.20s · 中（x 22%–62%，y 28%–48%） · 变化，向左移动，先慢后快 · #1c2022 · [截图](shots/shot_011_el_01.jpg)
2. 9.93–10.20s · 中右（x 56%–87%，y 44%–64%） · 变化，向左移动，先快后慢 · #2a4237 · [截图](shots/shot_011_el_02.jpg)
3. 9.93–10.13s · 中（x 42%–47%，y 52%–64%） · 出现，向上移入，匀速 · #0e0b21 · [截图](shots/shot_011_el_03.jpg)
4. 10.00–10.20s · 上左（x 24%–36%，y 12%–16%） · 出现，向右移入，先慢后快 · #131510 · [截图](shots/shot_011_el_04.jpg)
5. 10.00–10.20s · 上右（x 71%–89%，y 20%–36%） · 出现，向右移入，先慢后快 · #0c0e0f · [截图](shots/shot_011_el_05.jpg)

</details>

<details class="ref"><summary>动效 #12 10.2–12.2s · 1 个</summary>

![#12 10.2–12.2s](shots/shot_012_strip.jpg)

- 背景 #070508；其他主色 #211f21 #151415 #313032 #6a6b6c；前景（画上去的那层）#f1f0f1 #8e8c8e #bbbabb #656365
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#12 10.2–12.2s](shots/shot_012_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 16%–84%，y 5%–92% · #3d3b3d · [截图](shots/shot_012_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 77%–99%，y 86%–98% · #868485 · [截图](shots/shot_012_st_02.jpg)
- 持续运动层：2% 的画面整镜都在动（x 42%–100%，y 76%–96%），如漂移的渐变、粒子流、辉光呼吸
1. 12.17–12.23s · 上（x 31%–53%，y 28%–36%） · 变化，瞬间 · #ab9c9d · [截图](shots/shot_012_el_01.jpg)

</details>

<details class="ref"><summary>动效 #14 13.8–16.2s · 2 个</summary>

![#14 13.8–16.2s](shots/shot_014_strip.jpg)

- 背景 #060306；其他主色 #1d1515 #34231d #c2aa93 #59504d；前景（画上去的那层）#bfa690 #977e6c #503f38 #e5e2e2
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#14 13.8–16.2s](shots/shot_014_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 8%–11%，y 8%–35% · #333133 · [截图](shots/shot_014_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 0%–3%，y 32%–50% · #282628 · [截图](shots/shot_014_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 97%–100%，y 48%–59% · #211f21 · [截图](shots/shot_014_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 90%–94%，y 56%–76% · #2a282a · [截图](shots/shot_014_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 89%–99%，y 84%–100% · #939091 · [截图](shots/shot_014_st_05.jpg)
- [截图 L1](shots/shot_014_ly_01.jpg) [截图 L2](shots/shot_014_ly_02.jpg) · 持续运动层：9% 的画面整镜都在动（x 0%–100%，y 4%–96%），如漂移的渐变、粒子流、辉光呼吸
1. 13.83–14.30s · 中（x 11%–89%，y 0%–96%） · 出现，向下移入，缓入缓出 · #4d3327 · [截图](shots/shot_014_el_01.jpg)
2. 15.37–15.43s · 下（x 42%–58%，y 92%–100%） · 出现，瞬间 · #757272 · [截图](shots/shot_014_el_02.jpg)

</details>

<details class="ref"><summary>动效 #21 23.6–30.3s（模糊切入） · 3 个</summary>

![#21 23.6–30.3s（模糊切入）](shots/shot_021_strip.jpg)

- 背景 #040205；其他主色 #291a17 #655246 #522d1a #3d3634；前景（画上去的那层）#777770 #4f4338 #afaea9 #edebea
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#21 23.6–30.3s（模糊切入）](shots/shot_021_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 9%–11%，y 0%–20% · #393637 · [截图](shots/shot_021_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 18%–22%，y 0%–16% · #302d2d · [截图](shots/shot_021_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 26%–30%，y 0%–16% · #282626 · [截图](shots/shot_021_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 33%–38%，y 1%–14% · #221f20 · [截图](shots/shot_021_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 72%–76%，y 84%–100% · #2c2929 · [截图](shots/shot_021_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 78%–99%，y 84%–100% · #837f81 · [截图](shots/shot_021_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 64%–68%，y 85%–100% · #262324 · [截图](shots/shot_021_st_07.jpg)
- [截图 L1](shots/shot_021_ly_01.jpg) [截图 L2](shots/shot_021_ly_02.jpg) · 持续运动层：6% 的画面整镜都在动（x 0%–100%，y 12%–96%），如漂移的渐变、粒子流、辉光呼吸
1. 24.00–28.87s · 中左（x 2%–11%，y 48%–72%） · 变化，先慢后快 · #010001 · [截图](shots/shot_021_el_01.jpg)
2. 28.40–28.87s · 中（x 16%–84%，y 16%–84%） · 变化，向上移动，先慢后快 · #50311f · [截图](shots/shot_021_el_02.jpg)
3. 29.20–29.27s · 下（x 38%–62%，y 92%–100%） · 出现，瞬间 · #706d6e · [截图](shots/shot_021_el_03.jpg)

</details>

<details class="ref"><summary>动效 #28 33.9–39.3s（模糊切入） · 3 个</summary>

![#28 33.9–39.3s（模糊切入）](shots/shot_028_strip.jpg)

- 背景 #060306；其他主色 #34160a #512006 #b66b19 #864106；前景（画上去的那层）#c47504 #5e3325 #c1a876 #f4f2f3
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#28 33.9–39.3s（模糊切入）](shots/shot_028_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 27%–31%，y 0%–12% · #2b2829 · [截图](shots/shot_028_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 34%–38%，y 1%–12% · #242022 · [截图](shots/shot_028_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 90%–94%，y 57%–76% · #282628 · [截图](shots/shot_028_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 73%–76%，y 84%–96% · #2a2728 · [截图](shots/shot_028_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 78%–84%，y 84%–100% · #797678 · [截图](shots/shot_028_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 85%–99%，y 84%–100% · #858384 · [截图](shots/shot_028_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 64%–68%，y 85%–100% · #262324 · [截图](shots/shot_028_st_07.jpg)
- [截图 L1](shots/shot_028_ly_01.jpg) [截图 L2](shots/shot_028_ly_02.jpg) · 持续运动层：12% 的画面整镜都在动（x 2%–100%，y 8%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 35.90–36.63s · 中（x 0%–78%，y 16%–76%） · 变化，向左移动，缓入缓出 · #4e1d04 · [截图](shots/shot_028_el_01.jpg)
2. 35.90–36.03s · 下左（x 0%–9%，y 56%–80%） · 变化，向右移动，瞬间 · #020002 · [截图](shots/shot_028_el_02.jpg)
3. 38.37–38.43s · 下（x 36%–64%，y 92%–100%） · 变化，瞬间 · #646161 · [截图](shots/shot_028_el_03.jpg)

</details>

<details class="ref"><summary>动效 #29 39.3–43.8s（划像切入） · 0 个</summary>

![#29 39.3–43.8s（划像切入）](shots/shot_029_strip.jpg)

- 背景 #040205；其他主色 #1f1a1d #738892 #545659 #30343e；前景（画上去的那层）#c47508 #637e8b #d7cebf #46342a
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#29 39.3–43.8s（划像切入）](shots/shot_029_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–3%，y 32%–50% · #2b2624 · [截图](shots/shot_029_st_01.jpg)
- 持续运动层：3% 的画面整镜都在动（x 0%–100%，y 4%–100%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #31 45.2–48.7s · 2 个</summary>

![#31 45.2–48.7s](shots/shot_031_strip.jpg)

- 背景 #09060a；其他主色 #030208；前景（画上去的那层）#5f2f10 #7e7a7c #c07402 #c5c3c5
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#31 45.2–48.7s](shots/shot_031_elements.jpg)

- 持续运动层：1% 的画面整镜都在动（x 87%–100%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 45.30–45.37s · 中（x 0%–100%，y 0%–100%） · 消失，瞬间 · #3a1505 · [截图](shots/shot_031_el_01.jpg)
2. 47.57–47.63s · 中（x 36%–64%，y 32%–76%） · 变化，瞬间 · #312f31 · [截图](shots/shot_031_el_02.jpg)

</details>

<details class="ref"><summary>动效 #32 48.7–51.3s · 1 个</summary>

![#32 48.7–51.3s](shots/shot_032_strip.jpg)

- 背景 #090a10；其他主色 #518699 #3e7893 #0d1e34 #0d3152；前景（画上去的那层）#548294 #33708c #25425c
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#32 48.7–51.3s](shots/shot_032_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 11%–92%，y 5%–75% · #518598 · [截图](shots/shot_032_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 92%–94%，y 6%–21% · #171f2b · [截图](shots/shot_032_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 93%–94%，y 29%–39% · #171d25 · [截图](shots/shot_032_st_03.jpg)
- S4. 整镜不动：横线 · x 11%–37%，y 76%–79% · #091e38 · [截图](shots/shot_032_st_04.jpg)
- S5. 整镜不动：横线 · x 71%–87%，y 76%–79% · #0a2140 · [截图](shots/shot_032_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 78%–99%，y 86%–98% · #898689 · [截图](shots/shot_032_st_06.jpg)
- [截图 L1](shots/shot_032_ly_01.jpg) [截图 L2](shots/shot_032_ly_02.jpg) · 持续运动层：4% 的画面整镜都在动（x 36%–100%，y 36%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 50.70–51.23s · 中（x 36%–73%，y 20%–80%） · 变化，向上移动，缓入缓出 · #08060a · [截图](shots/shot_032_el_01.jpg)

</details>

<details class="ref"><summary>动效 #38 61.2–62.6s · 0 个</summary>

![#38 61.2–62.6s](shots/shot_038_strip.jpg)

- 背景 #09060a；其他主色 #0c0d15 #10131e #4f4e50；前景（画上去的那层）#817e7f #aba9a9 #504d4f #eaeaeb
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#38 61.2–62.6s](shots/shot_038_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 47%–53%，y 44%–52% · #151a27 · [截图](shots/shot_038_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 78%–99%，y 86%–98% · #8a8889 · [截图](shots/shot_038_st_02.jpg)
- [截图 L1](shots/shot_038_ly_01.jpg) [截图 L2](shots/shot_038_ly_02.jpg) · 持续运动层：4% 的画面整镜都在动（x 22%–100%，y 4%–100%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #40 64.4–64.7s · 1 个</summary>

![#40 64.4–64.7s](shots/shot_040_strip.jpg)

- 背景 #160d0b；其他主色 #321c10 #523016 #8b5a24 #a2a28a；前景（画上去的那层）#704820 #f6f1ec #789a90 #b38544
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#40 64.4–64.7s](shots/shot_040_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 6%–13%，y 24%–31% · #44463f · [截图](shots/shot_040_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 3%–9%，y 37%–44% · #292825 · [截图](shots/shot_040_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 41%–61%，y 56%–79% · #51502f · [截图](shots/shot_040_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 21%–27%，y 57%–63% · #360d03 · [截图](shots/shot_040_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 31%–41%，y 64%–71% · #ba9a3b · [截图](shots/shot_040_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 9%–24%，y 80%–99% · #9c640e · [截图](shots/shot_040_st_06.jpg)
- 持续运动层：1% 的画面整镜都在动（x 47%–100%，y 56%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 64.50–64.57s · 中（x 27%–73%，y 36%–64%） · 变化，瞬间 · #857359 · [截图](shots/shot_040_el_01.jpg)

</details>

<details class="ref"><summary>动效 #41 64.7–65.0s · 0 个</summary>

![#41 64.7–65.0s](shots/shot_041_strip.jpg)

- 背景 #140a12；其他主色 #33171b #621f16 #952712 #534949；前景（画上去的那层）#cec4b6 #8a7a71 #692e19 #ce6a1a
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#41 64.7–65.0s](shots/shot_041_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 91%–99%，y 34%–49% · #500d11 · [截图](shots/shot_041_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 19%–25%，y 57%–63% · #2c0906 · [截图](shots/shot_041_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 11%–42%，y 73%–100% · #623313 · [截图](shots/shot_041_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 77%–99%，y 86%–98% · #8b878a · [截图](shots/shot_041_st_04.jpg)

</details>

<details class="ref"><summary>动效 #43 65.4–66.1s · 1 个</summary>

![#43 65.4–66.1s](shots/shot_043_strip.jpg)

- 背景 #0a0912；其他主色 #0f1538 #0d0e22 #192e40 #444c54；前景（画上去的那层）#91a3a1 #d1d8d4 #6d7777 #3a4855
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#43 65.4–66.1s](shots/shot_043_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 86%–100%，y 34%–54% · #0e1233 · [截图](shots/shot_043_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 81%–85%，y 37%–43% · #090935 · [截图](shots/shot_043_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 75%–99%，y 84%–100% · #807d81 · [截图](shots/shot_043_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 62%–74%，y 86%–93% · #1c2540 · [截图](shots/shot_043_st_04.jpg)
- 持续运动层：2% 的画面整镜都在动（x 44%–93%，y 76%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 65.60–66.00s · 下（x 40%–58%，y 68%–92%） · 变化，向上移动，先慢后快 · #4c5d59 · [截图](shots/shot_043_el_01.jpg)

</details>

<details class="ref"><summary>动效 #45 70.0–73.8s · 10 个</summary>

![#45 70.0–73.8s](shots/shot_045_strip.jpg)

- 背景 #d2d2d2；其他主色 #fcfdff #e4e2e5 #eeeff1 #bcbdbe；前景（画上去的那层）#a5a3a4 #7d7a7c #fffdfe #eecb6b
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#45 70.0–73.8s](shots/shot_045_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 9%–100%，y 52%–77% · #fffdff · [截图](shots/shot_045_st_01.jpg)
- [截图 L1](shots/shot_045_ly_01.jpg) [截图 L2](shots/shot_045_ly_02.jpg) · 持续运动层：22% 的画面整镜都在动（x 0%–91%，y 0%–96%），如漂移的渐变、粒子流、辉光呼吸
1. 70.37–70.63s · 中右（x 87%–100%，y 44%–52%） · 变化，缓入缓出 · #fffdff · [截图](shots/shot_045_el_01.jpg)
2. 71.23–71.30s · 中（x 27%–42%，y 36%–60%） · 变化，瞬间 · #fffdff · [截图](shots/shot_045_el_02.jpg)
3. 71.23–71.30s · 下左（x 4%–42%，y 68%–96%） · 变化，瞬间 · #d8d6d7 · [截图](shots/shot_045_el_03.jpg)
4. 71.70–71.77s · 下（x 0%–71%，y 72%–100%） · 变化，瞬间 · #bbb9b6 · [截图](shots/shot_045_el_04.jpg)
5. 71.77–71.83s · 中（x 51%–58%，y 40%–44%） · 消失，瞬间 · #d4d4d5 · [截图](shots/shot_045_el_05.jpg)
6. 71.77–71.83s · 中左（x 24%–38%，y 64%–68%） · 消失，瞬间 · #bfbfbe · [截图](shots/shot_045_el_06.jpg)
7. 71.77–71.83s · 下（x 51%–60%，y 76%–80%） · 消失，瞬间 · #c6c4c7 · [截图](shots/shot_045_el_07.jpg)
8. 73.03–73.10s · 下（x 49%–82%，y 84%–100%） · 变化，瞬间 · #cfcccb · [截图](shots/shot_045_el_08.jpg)
9. 73.50–73.70s · 上（x 0%–100%，y 0%–40%） · 变化，向上展开（描线/生长/擦除），先快后慢 · #e3f1fc · [截图](shots/shot_045_el_09.jpg)
10. 73.70–73.77s · 下（x 0%–82%，y 44%–100%） · 变化，向下展开（描线/生长/擦除），瞬间 · #e2e1e2 · [截图](shots/shot_045_el_10.jpg)

</details>

<details class="ref"><summary>动效 #47 77.4–80.4s · 0 个</summary>

![#47 77.4–80.4s](shots/shot_047_strip.jpg)

- 背景 #0b0f1b；其他主色 #111322 #181d2f #2e303d #4f4e5a；前景（画上去的那层）#a5958e #faf8fb #65636c #c9c6c7
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#47 77.4–80.4s](shots/shot_047_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #d8cacd · [截图](shots/shot_047_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 48%–64%，y 47%–55% · #9697a0 · [截图](shots/shot_047_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #73747e · [截图](shots/shot_047_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：每分钟 34.3 刀，实拍镜头平均 0.35s；机位/场景 2 个；同机位跳切 0 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 99%；转场 模糊转场×5、硬切×35、叠化×1、跳剪×2、划像×2、缩放转场×1

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 12.2–12.8s | #13 | 模糊转场，0.6 秒 |
| 16.2–16.3s | #15 | 缩放转场，0.1 秒 |
| 17.9–18.3s | #17 | 模糊转场，0.3 秒 |
| 21.9–22.8s | #20 | 模糊转场，0.9 秒 |
| 23.6–24.0s | #21 | 模糊转场，0.4 秒 |
| 33.9–34.8s | #28 | 模糊转场，0.9 秒 |
| 39.2–39.5s | #29 | 划像，向左，0.3 秒 |
| 43.4–44.1s | #30 | 叠化，0.7 秒 |
| 51.3–52.0s | #33 | 划像，向下，0.7 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:00.433 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜推；主光画面左侧偏前方；硬光（明暗分界清楚）；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，实拍 26%，3D 渲染 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.17、用色 95 种、平坦块 7%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#2 00:00.433–00:01.100 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 83%，3D 渲染 7%，代码/模板渲染 2%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 125 种、平坦块 5%
  - 重复帧呈 24→30 规律（20%，周期 5）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#3 00:01.100–00:01.867 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜推；主光画面左侧（侧光）；中等柔度；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 40%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 222 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#4 00:01.867–00:02.267 · AI 生成视频 + 代码/剪辑叠加（动态贴纸/GIF）</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；偏左；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，3D 渲染 29%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 40 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#5 00:02.267–00:03.933 · 代码/模板渲染 + 代码/剪辑叠加（动态贴纸/GIF）</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 74%，3D 渲染 17%，AI 生成视频 2%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 13%，每百个亮像素 10 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 24%、95% 像素仅用 13 种颜色、横竖直边 13%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#6 00:03.933–00:07.000 · 代码/模板渲染</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 60%，3D 渲染 22%，AI 生成视频 7%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 8%，每百个亮像素 14 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 8%、95% 像素仅用 45 种颜色、横竖直边 13%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#7 00:07.000–00:07.400 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：大特写；居中；运镜推；主光画面右侧（侧光）；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 41%，数字人口播 6%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：58% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 3%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.11、用色 58 种、平坦块 28%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#8 00:07.400–00:07.733 · AI 生成视频</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，3D 渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.16、用色 62 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#9 00:07.733–00:08.533 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光画面左侧偏前方；中等柔度；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 144 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#10 00:08.533–00:09.733 · 代码/模板渲染</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 33%，3D 渲染 26%，AI 生成视频 19%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：63% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 15%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 29%，每百个亮像素 10 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#11 00:09.733–00:10.233 · 代码/模板渲染</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 77%，3D 渲染 15%，屏幕录制/截图 1%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：嵌入视频片段
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 3%，每百个亮像素 10 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 59%、95% 像素仅用 162 种颜色、横竖直边 22%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#12 00:10.233–00:12.200 · 代码/模板渲染</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 78%，AI 生成视频 13%，3D 渲染 4%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 6%，每百个亮像素 21 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 18%、95% 像素仅用 13 种颜色、横竖直边 29%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（22%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#13 00:12.200–00:13.767 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 43%，AI 生成视频 36%，代码/模板渲染 14%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 重复帧呈 25→30? 规律（10%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#14 00:13.767–00:16.233 · 代码/模板渲染</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 36%，3D 渲染 22%，AI 生成视频 19%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#15 00:16.233–00:17.900 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光画面右侧偏前方；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 37%，AI 生成视频 34%，代码/模板渲染 23%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 21%、95% 像素仅用 56 种颜色、横竖直边 35%
  - 重复帧呈 25→30? 规律（9%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#16 00:17.900–00:18.267 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 57%，代码/模板渲染 14%，AI 生成视频 13%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 28%、95% 像素仅用 24 种颜色、横竖直边 12%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#17 00:18.267–00:18.800 · 3D 渲染</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光画面右侧偏前方；中等柔度；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 47%，AI 生成视频 20%，实拍 16%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#18 00:18.800–00:19.733 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：22% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 5%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 41 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#19 00:19.733–00:21.933 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 43%，AI 生成视频 22%，实拍 18%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#20 00:21.933–00:23.600 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 46%，AI 生成视频 37%，代码/模板渲染 11%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 重复帧呈 25→30? 规律（9%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#21 00:23.600–00:30.267 · 代码/模板渲染</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：27.37s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 64%，3D 渲染 18%，AI 生成视频 12%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（亮部平滑过渡只占 21%，每百个亮像素 10 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 13%、95% 像素仅用 72 种颜色、横竖直边 38%
  - 重复帧呈 25→30? 规律（9%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#22 00:30.267–00:30.800 · 实拍；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；手持；单侧主光，补光很弱（明暗对比强）；主光画面右侧（侧光）；光比约 3.2:1（相差 1.7 档）；中等柔度

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 44%，AI 生成视频 41%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 111 种、平坦块 5%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#23 00:30.800–00:30.967 · 实拍 + 代码/剪辑叠加（图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；手持；夜景/弱光环境光，没有专门补光；主光画面右侧（侧光）；光比约 3.8:1（相差 1.9 档）；中等柔度

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 41%，AI 生成视频 35%，3D 渲染 13%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待确认：平台转码抹掉了噪声证据，这一镜没有 24fps 源的重复帧，但整片不是原生 30fps，需要看图确认
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 83 种、平坦块 6%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#24 00:30.967–00:31.667 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 31%，AI 生成视频 28%，实拍 23%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#25 00:31.667–00:32.000 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，实拍 38%，数字人口播 6%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：50% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 1%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.17、用色 194 种、平坦块 21%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#26 00:32.000–00:32.400 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，实拍 38%，数字人口播 7%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：42% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 0%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 255 种、平坦块 15%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#27 00:32.400–00:33.900 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 35%，3D 渲染 11%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.39、用色 101 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#28 00:33.900–00:39.333 · 代码/模板渲染</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：35.90s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 36%，3D 渲染 30%，AI 生成视频 15%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 14%、95% 像素仅用 42 种颜色、横竖直边 41%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#29 00:39.333–00:43.767 · 代码/模板渲染</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 40%，3D 渲染 31%，AI 生成视频 13%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 20%、95% 像素仅用 37 种颜色、横竖直边 38%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#30 00:43.767–00:45.233 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 47%，AI 生成视频 19%，实拍 16%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#31 00:45.233–00:48.700 · 代码/模板渲染</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 93%，屏幕录制/截图 2%，3D 渲染 1%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 2%，每百个亮像素 15 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 2%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 91%、95% 像素仅用 1 种颜色、横竖直边 18%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（23%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#32 00:48.700–00:51.300 · 代码/模板渲染</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 61%，3D 渲染 30%，AI 生成视频 4%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 36%、95% 像素仅用 29 种颜色、横竖直边 46%
  - 重复帧呈 25→30? 规律（10%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#33 00:51.300–00:53.300 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_033](shots/shot_033.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 40%，AI 生成视频 38%，代码/模板渲染 15%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 重复帧呈 25→30? 规律（9%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#34 00:53.300–00:57.033 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_034](shots/shot_034.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 35%，AI 生成视频 25%，实拍 20%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#35 00:57.033–00:57.367 · AI 生成视频</summary>

![shot_035](shots/shot_035.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，3D 渲染 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.13、用色 64 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#36 00:57.367–01:00.133 · 3D 渲染</summary>

![shot_036](shots/shot_036.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 60%，代码/模板渲染 14%，AI 生成视频 11%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 33%、95% 像素仅用 31 种颜色、横竖直边 14%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#37 01:00.133–01:01.167 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_037](shots/shot_037.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 50%，AI 生成视频 17%，实拍 14%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 22%、95% 像素仅用 28 种颜色、横竖直边 26%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#38 01:01.167–01:02.567 · 代码/模板渲染</summary>

![shot_038](shots/shot_038.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 82%，3D 渲染 12%，屏幕录制/截图 1%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 2%，每百个亮像素 14 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 67%、95% 像素仅用 5 种颜色、横竖直边 15%
  - 重复帧呈 24→30 规律（16%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#39 01:02.567–01:04.367 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_039](shots/shot_039.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 45%，实拍 37%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.67、用色 114 种、平坦块 8%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#40 01:04.367–01:04.667 · 代码/模板渲染</summary>

![shot_040](shots/shot_040.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 30%，3D 渲染 26%，AI 生成视频 21%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 28%，每百个亮像素 9 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#41 01:04.667–01:05.000 · 代码/模板渲染 + 代码/剪辑叠加（动态贴纸/GIF）</summary>

![shot_041](shots/shot_041.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 49%，3D 渲染 19%，AI 生成视频 14%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 27%，每百个亮像素 12 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 14%、95% 像素仅用 104 种颜色、横竖直边 29%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#42 01:05.000–01:05.400 · AI 生成视频 + 代码/剪辑叠加（动态贴纸/GIF）</summary>

![shot_042](shots/shot_042.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 40%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.75、用色 215 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#43 01:05.400–01:06.067 · 代码/模板渲染</summary>

![shot_043](shots/shot_043.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 69%，3D 渲染 18%，AI 生成视频 4%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（亮部平滑过渡只占 18%，每百个亮像素 9 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 17%、95% 像素仅用 67 种颜色、横竖直边 27%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#44 01:06.067–01:09.967 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_044](shots/shot_044.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 63%，代码/模板渲染 22%，3D 渲染 8%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.52、用色 163 种、平坦块 9%
  - 背景 96% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（12%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#45 01:09.967–01:13.767 · 代码/模板渲染</summary>

![shot_045](shots/shot_045.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 93%，3D 渲染 3%，屏幕录制/截图 1%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 69% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 浅色底上的深色部分几乎全是细线/细点（平滑过渡只占 5%）：线稿、生成式线条或点阵图形，不是有明暗的实拍或 3D 表面
  - 纹理呈渲染特征：平坦色块 34%、95% 像素仅用 14 种颜色、横竖直边 16%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#46 01:13.767–01:17.367 · 3D 渲染 + 代码/剪辑叠加（图形贴片）</summary>

![shot_046](shots/shot_046.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜拉；主光画面左侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 35%，AI 生成视频 25%，实拍 21%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#47 01:17.367–01:20.367 · 代码/模板渲染</summary>

![shot_047](shots/shot_047.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 78%，AI 生成视频 11%，屏幕录制/截图 7%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 4%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 76%、95% 像素仅用 9 种颜色、横竖直边 27%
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
