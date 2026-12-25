# 这条视频是怎么做的：douyin_7647223026865523974.mp4

**一句话**：剪映『万能旅拍快切转场』教程：核心教遮挡转场(occlusion cut)——借前景物体(行人/柱子/墙)挡满镜头的瞬间硬切，无缝衔接两个不相干场景，配合关键帧缩放+卡鼓点。开头成片演示、中段软件界面录屏。
**怎么做的**：混合制作：代码/模板渲染 59% + AI 生成视频 41%（其中 39% 时长实拍还是 AI 待确认：平台转码抹掉了噪声证据，需开 VLM 或让 agent 看图复核）

- 1:40 · 横屏 16:9 · 53 个镜头，平均 1.9 秒一个
- 判断可靠度 52%，依据：工具测量
- ⚠️ **画面还没经过看图模型**：实拍 / AI / 3D / 代码渲染只靠像素统计，平台转码后经常整体判错。先开 VLM 或让 agent 看图复核，再按这份报告去复刻
- ⚠️ 有 55 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 核心看点

- **开头怎么抓人**：『万能』『一分钟学会』——低门槛高实用承诺
- 遮挡转场：前景物挡住镜头瞬间切，隐形转场
- 关键帧缩放增强冲击
- 卡重音鼓点

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | 代码/模板渲染 20 镜（59%）、AI 生成视频 33 镜（41%），待确认 | AI 分 9 次生成；录屏 / 代码做动效 |
| **后期包装** | 另有 2 处疑似贴纸（画面里一块突然变了，可能只是画面内容），需要看图确认；可能的音效卡点（信号候选，待确认）：切镜 1 处、贴纸出现 1 处 | 导出 `packaging/timeline.json` 对齐时间轴 |
| **声音配置** | 人声（TTS 配音）、背景音乐（118 BPM、待确认）、音效 16 处 | 人声：TTS 配音；配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.5s | — | 固定 | AI 生成视频 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.5 · 1.3s | — | 固定 | AI 生成视频 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:01.8 · 0.1s | — | 固定 | AI 生成视频 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:01.9 · 0.3s | — | 固定 | AI 生成视频 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:02.3 · 0.2s | — | 固定 | AI 生成视频 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:02.5 · 1.1s | — | 固定 | AI 生成视频 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:03.5 · 0.8s | — | 固定 | 代码/模板渲染 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:04.4 · 0.9s | — | 固定 | AI 生成视频 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:05.2 · 0.9s | — | 固定 | AI 生成视频 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:06.1 · 1.7s | — | 固定 | AI 生成视频 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:07.7 · 1.8s | — | 固定 | AI 生成视频 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:09.5 · 0.7s | — | 平滑运镜 | 代码/模板渲染 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:10.2 · 1.7s | — | 固定 | 代码/模板渲染 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:11.9 · 0.5s | — | 固定 | 代码/模板渲染 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:12.4 · 4.9s | — | 固定 | 代码/模板渲染 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:17.3 · 3.0s | — | 固定 | 代码/模板渲染 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:20.3 · 6.6s | — | 固定 | 代码/模板渲染 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:26.9 · 1.9s | — | 固定 | 代码/模板渲染 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:28.9 · 0.8s | — | 固定 | AI 生成视频 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:29.7 · 1.7s | — | 固定 | AI 生成视频 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:31.4 · 0.5s | — | 固定 | AI 生成视频 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:31.9 · 0.4s | — | 固定 | AI 生成视频 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:32.3 · 0.6s | — | 固定 | 代码/模板渲染 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:32.9 · 3.9s | — | 固定 | AI 生成视频 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:36.7 · 0.6s | — | 固定 | 代码/模板渲染 |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:37.3 · 3.6s | — | 固定 | 代码/模板渲染 |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:40.9 · 13.8s | — | 固定 | 代码/模板渲染 |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:54.6 · 1.8s | — | 固定 | AI 生成视频 |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:56.4 · 0.4s | — | 固定 | 代码/模板渲染 |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:56.8 · 1.0s | — | 固定 | AI 生成视频 |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:57.7 · 4.8s | — | 固定 | 代码/模板渲染 |
| 32 | ![#32](shots/shot_032_first.jpg) | 1:02.6 · 4.1s | — | 固定 | 代码/模板渲染 |
| 33 | ![#33](shots/shot_033_first.jpg) | 1:06.7 · 3.8s | — | 固定 | AI 生成视频 |
| 34 | ![#34](shots/shot_034_first.jpg) | 1:10.5 · 0.5s | — | 固定 | AI 生成视频 |
| 35 | ![#35](shots/shot_035_first.jpg) | 1:10.9 · 0.6s | — | 固定 | AI 生成视频 |
| 36 | ![#36](shots/shot_036_first.jpg) | 1:11.5 · 1.3s | — | 固定 | AI 生成视频 |
| 37 | ![#37](shots/shot_037_first.jpg) | 1:12.8 · 1.1s | — | 固定 | 代码/模板渲染 |
| 38 | ![#38](shots/shot_038_first.jpg) | 1:13.9 · 5.7s | — | 固定 | 代码/模板渲染 |
| 39 | ![#39](shots/shot_039_first.jpg) | 1:19.6 · 0.6s | — | 固定 | 代码/模板渲染 |
| 40 | ![#40](shots/shot_040_first.jpg) | 1:20.2 · 1.1s | — | 固定 | AI 生成视频 |
| 41 | ![#41](shots/shot_041_first.jpg) | 1:21.2 · 4.8s | — | 固定 | AI 生成视频 |
| 42 | ![#42](shots/shot_042_first.jpg) | 1:26.0 · 1.1s | — | 固定 | AI 生成视频 |
| 43 | ![#43](shots/shot_043_first.jpg) | 1:27.1 · 1.0s | — | 固定 | AI 生成视频 |
| 44 | ![#44](shots/shot_044_first.jpg) | 1:28.1 · 0.8s | — | 固定 | AI 生成视频 |
| 45 | ![#45](shots/shot_045_first.jpg) | 1:28.8 · 1.0s | — | 固定 | AI 生成视频 |
| 46 | ![#46](shots/shot_046_first.jpg) | 1:29.8 · 0.6s | — | 固定 | AI 生成视频 |
| 47 | ![#47](shots/shot_047_first.jpg) | 1:30.4 · 1.1s | — | 固定 | AI 生成视频 |
| 48 | ![#48](shots/shot_048_first.jpg) | 1:31.5 · 0.8s | — | 固定 | 代码/模板渲染 |
| 49 | ![#49](shots/shot_049_first.jpg) | 1:32.4 · 0.9s | — | 固定 | AI 生成视频 |
| 50 | ![#50](shots/shot_050_first.jpg) | 1:33.2 · 0.8s | — | 固定 | AI 生成视频 |
| 51 | ![#51](shots/shot_051_first.jpg) | 1:34.0 · 1.7s | — | 固定 | AI 生成视频 |
| 52 | ![#52](shots/shot_052_first.jpg) | 1:35.8 · 2.2s | — | 固定 | AI 生成视频 |
| 53 | ![#53](shots/shot_053_first.jpg) | 1:37.9 · 3.0s | — | 平滑运镜 | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 另有 2 处疑似贴纸（画面里一块突然变了，可能只是画面内容），需要看图确认
- 可能的音效卡点（信号候选，待确认）：切镜 1 处、贴纸出现 1 处

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 67.30–70.40s | 静态贴纸/图片 | x45% y9% 宽35% 高55% | 静止 | 低 | ![sticker_07](packaging/sticker_07.jpg) |
| 83.50–85.50s | 动态贴纸/GIF | x35% y0% 宽65% 高55% | 在动 | 低（镜头中途出现又消失） | ![sticker_08](packaging/sticker_08.jpg) |
- 另有 6 处画面里突然出现的东西没算作贴纸（3D/动画/版式画面里元素本来就会出现）

- 复刻：贴纸和动图去素材库找同款

## 声音

**人声**

- 偏女声
- 来源：TTS 配音
- 复刻：TTS 配音：剪映「文本朗读」或其他配音工具，选相近的音色和语速

**配乐**

- 节奏：118 BPM；F major；片尾ends_with_video
- 来源：待确认
- 复刻：原曲倾向现成曲库配乐：按 BPM/情绪/调性在曲库检索同类曲，或用 AI 生成相近风格的免版权曲

**音效**（16 处）

<details class="ref"><summary>全部 16 处音效</summary>

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 0.06s | [试听](sfx/sfx_01.wav) | whoosh | — | — |
| 4.31s | [试听](sfx/sfx_02.wav) | pop | — | 切镜 |
| 12.90s | [试听](sfx/sfx_03.wav) | pop | 静态贴纸/图片出现 | — |
| 13.72s | [试听](sfx/sfx_04.wav) | ding | 静态贴纸/图片出现 | — |
| 14.15s | [试听](sfx/sfx_05.wav) | pop | 静态贴纸/图片出现 | — |
| 15.52s | [试听](sfx/sfx_06.wav) | whoosh | — | — |
| 15.59s | [试听](sfx/sfx_07.wav) | whoosh | — | — |
| 15.91s | [试听](sfx/sfx_08.wav) | ding | 静态贴纸/图片出现 | — |
| 47.81s | [试听](sfx/sfx_09.wav) | whoosh | 静态贴纸/图片出现 | — |
| 52.78s | [试听](sfx/sfx_10.wav) | ding | 静态贴纸/图片出现 | — |
| 81.58s | [试听](sfx/sfx_11.wav) | pop | — | — |
| 81.72s | [试听](sfx/sfx_12.wav) | hit | — | — |
| 82.25s | [试听](sfx/sfx_13.wav) | pop | — | — |
| 83.52s | [试听](sfx/sfx_14.wav) | whoosh | 动态贴纸/GIF出现 | 动态贴纸/GIF出现 |
| 99.00s | [试听](sfx/sfx_15.wav) | ding | — | — |
| 99.22s | [试听](sfx/sfx_16.wav) | ding | — | — |

</details>

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -19.6 dBFS，峰值 -0.1 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 5.8dB，镜头内 4.9dB）
- 人声占 74% 时长，基频约 324.3Hz
- 人声来源：TTS 配音（TTS 配音 64%，真人录音 27%，AI 视频原生对白（随画面生成） 9%）
  - 人声和背景声跨切点连续：整条旁白是后期单独配上去的（TTS 或真人配音）
- 速度也可能是 58.7/234.9 BPM；配乐占 48% 时长（1.5–98.35s）；段落变化点 7.0s, 33.5s, 90.5s, 96.5s；17% 的切点落在节拍上（随机约 13%）
- 配乐来源：待确认（现成曲库配乐 52%，AI 生成音乐 30%，现成知名歌曲 17%）
  - 音乐是给画面垫底的配乐：普通视频的配乐大概率来自现成曲库（先验）
  - 人声是说话/旁白而不是唱歌（持续音高占比 0.11）：属于「旁白 + BGM」的普通视频形式
  - 音乐与视频同时收尾：按片长剪辑或定制过（两种来源都可能，弱证据）
  - 除了视频形式的先验和片尾形状这类弱证据，没有关于这段音乐本身的证据（没听出来源、没有平台音乐信息）：来源待确认，AI 生成的配乐在这里和曲库配乐分不开
  - 确认方法：在抖音/小红书原视频页面看音乐标签：显示歌名 → 现成曲目；显示「@作者创作的原声」→ 作者自己上传（MV 类多为 AI 歌）
  - 确认方法：用汽水音乐/QQ 音乐「听歌识曲」或 ACRCloud 识别：识别得到就是现成歌曲
- 音效来源：音效库/剪辑软件后期添加（音效库/剪辑软件后期添加 57%，AI 视频模型随画面生成（原生音频） 29%，实拍同期声 14%）

</details>

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL 等）时，设置 REA_VLM_BASE_URL、REA_VLM_API_KEY、REA_VLM_MODEL。配好后加 --vlm 重跑）：实拍 / AI / 3D 的区分只靠信号取证，建议配置多模态模型后加 --vlm 重跑，或由 agent 看图复核
- 镜头 #1（0.0–0.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #2（0.5–1.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #3（1.8–1.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #4（1.9–2.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #5（2.3–2.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（2.5–3.5s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #7（3.5–4.4s）：代码/模板渲染 只有 36% 置信，次选 AI 生成视频
- 镜头 #7（3.5–4.4s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #8（4.4–5.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #9（5.2–6.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #10（6.1–7.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #11（7.7–9.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #12（9.5–10.2s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #13（10.2–11.9s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #14（11.9–12.4s）：代码/模板渲染 只有 48% 置信，次选 屏幕录制/截图
- 镜头 #18（26.9–28.9s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #19（28.9–29.7s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #20（29.7–31.4s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #21（31.4–31.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #22（31.9–32.3s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #23（32.3–32.9s）：代码/模板渲染 只有 38% 置信，次选 AI 生成视频
- 镜头 #23（32.3–32.9s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #24（32.9–36.7s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #25（36.7–37.3s）：代码/模板渲染 只有 29% 置信，次选 AI 生成视频
- 镜头 #25（36.7–37.3s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #26（37.3–40.9s）：代码/模板渲染 只有 36% 置信，次选 AI 生成视频
- 镜头 #26（37.3–40.9s）：嵌入视频片段、照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #27（40.9–54.6s）：代码/模板渲染 只有 36% 置信，次选 AI 生成视频
- 镜头 #27（40.9–54.6s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #28（54.6–56.4s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #29（56.4–56.8s）：代码/模板渲染 只有 43% 置信，次选 AI 生成视频
- 镜头 #30（56.8–57.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #32（62.6–66.7s）：代码/模板渲染 只有 51% 置信，次选 AI 生成视频
- 镜头 #33（66.7–70.5s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #34（70.5–70.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #35（70.9–71.5s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #36（71.5–72.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #37（72.8–73.9s）：代码/模板渲染 只有 52% 置信，次选 AI 生成视频
- 镜头 #40（80.2–81.2s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #41（81.2–86.0s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #42（86.0–87.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #43（87.1–88.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #44（88.1–88.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #45（88.8–89.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #46（89.8–90.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #47（90.4–91.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #48（91.5–92.4s）：代码/模板渲染 只有 43% 置信，次选 AI 生成视频
- 镜头 #49（92.4–93.2s）：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 镜头 #50（93.2–94.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #51（94.0–95.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #52（95.8–97.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 声音没有 AI 听过：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（52%），确认方法见「声音」
- 贴纸 / 动图 2 处需要看图确认是不是后期贴的（截图在 packaging/）：sticker_07 67.3s、sticker_08 83.5s

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「动效科普 / 数据动画」。按下面的顺序做，每步要的细节在后面对应的小节里。另有 41% 的时长是「AI 剧情短片」，步骤里一起列了。

1. **写内容**：照分镜表的 53 个镜头逐镜写自己的画面
2. **补提示词**：这次没开看图，生成单元里的镜头描述是空的；先让 agent 看图补写
3. **AI 生成**：9 次生成（共 42 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
4. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
5. **动效画面**：让 agent 出一版能改的工程，在它上面换文字和画面，不要从零写；第一版只是起点，和原片差在哪见「代码合成」
6. **配音**：原片是 TTS 配音；自己录或用 TTS 配
7. **剪辑**：按分镜表的顺序和时长剪，原片 53 个镜头、平均 1.9 秒一刀；39 处转场在「剪辑」
8. **字幕和花字**：时间和样式在「剪辑包装层」
9. **配乐**：找同速度、同情绪的曲子（来源待确认，约 118 BPM，F 大调）
10. **音效**：16 处，按「声音」里的时间点从音效库找同类的放上
11. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### AI 生成

**分 9 次生成，共 42 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8、G9 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1–#4 | 0.0–2.3s | 生成 4s，剪到 2.3s | 参考图 |
| G2 | #5、#6、#8、#9 | 2.3–3.5s、4.4–6.1s | 生成 4s，剪到 3.0s | 参考图 |
| G3 | #10、#11、#19、#20 | 6.1–9.5s、28.9–31.4s | 6.0s | 参考图 |
| G4 | #21、#22、#24、#28 | 31.4–32.3s、32.9–36.7s、54.6–56.4s | 生成 7s，剪到 6.5s | 参考图 |
| G5 | #30、#33–#35 | 56.8–57.7s、66.7–71.5s | 5.8s | 参考图 |
| G6 | #36、#40、#41 | 71.5–72.8s、80.2–86.0s | 生成 8s，剪到 7.1s | 参考图 |
| G7 | #42–#45 | 86.0–89.8s | 3.8s | 参考图 |
| G8 | #46、#47、#49、#50 | 89.8–91.5s、92.4–94.0s | 生成 4s，剪到 3.4s | 参考图 |
| G9 | #51、#52 | 94.0–97.9s | 3.9s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声；口播建议单独 TTS 再混进去，方便改文案和卡时间

</details>

<details><summary>先做的图（33 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #1 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_001_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot001.png` |
| #2 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_002_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot002.png` |
| #3 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_003_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot003.png` |
| #4 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_004_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot004.png` |
| #5 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_005_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot005.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #8 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_008_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot008.png` |
| #9 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #10 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #11 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_011_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot011.png` |
| #19 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_019_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot019.png` |
| #20 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_020_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot020.png` |
| #21 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_021_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot021.png` |
| #22 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_022_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot022.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |
| #28 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_028_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot028.png` |
| #30 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_030_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot030.png` |
| #33 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_033_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot033.png` |
| #34 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_034_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot034.png` |
| #35 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_035_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot035.png` |
| #36 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_036_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot036.png` |
| #40 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_040_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot040.png` |
| #41 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_041_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot041.png` |
| #42 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_042_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot042.png` |
| #43 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_043_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot043.png` |
| #44 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_044_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot044.png` |
| #45 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_045_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot045.png` |
| #46 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_046_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot046.png` |
| #47 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_047_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot047.png` |
| #49 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_049_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot049.png` |
| #50 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_050_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot050.png` |
| #51 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_051_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot051.png` |
| #52 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_052_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot052.png` |

- **#1 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部正中
- **#2 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#3 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面左侧
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面上部左侧
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部左侧
- **#11 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#19 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中
- **#20 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#21 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#22 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部左侧
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部正中
- **#28 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#30 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#33 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部左侧
- **#34 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#35 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#36 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#40 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#41 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#42 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧
- **#43 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中
- **#44 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#45 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#46 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#47 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#49 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#50 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#51 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#52 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中

</details>

<details><summary>G1 · 镜头 #1–#4 · 2.3s</summary>

- 参考图：原片镜头 #1、#2、#3、#4 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.501, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.786, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.903, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #5、#6、#8、#9 · 3.0s</summary>

- 参考图：原片镜头 #5、#6、#8、#9 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.200, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.268, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.119, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #10、#11、#19、#20 · 6.0s</summary>

- 参考图：原片镜头 #10、#11、#19、#20 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.685, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.437, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:04.254, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #21、#22、#24、#28 · 6.5s</summary>

- 参考图：原片镜头 #21、#22、#24、#28 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.450, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.867, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:04.721, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #30、#33–#35 · 5.8s</summary>

- 参考图：原片镜头 #30、#33、#34、#35 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.951, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:04.721, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:05.188, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #36、#40、#41 · 7.1s</summary>

- 参考图：原片镜头 #36、#40、#41 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.285, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.336, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #42–#45 · 3.8s</summary>

- 参考图：原片镜头 #42、#43、#44、#45 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.101, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.069, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.836, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #46、#47、#49、#50 · 3.4s</summary>

- 参考图：原片镜头 #46、#47、#49、#50 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.584, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.718, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.569, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G9 · 镜头 #51、#52 · 3.9s</summary>

- 参考图：原片镜头 #51、#52 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; three-quarter key + fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.718, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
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

- 段1：镜头 #7（3.5–4.4s）
- 段2：镜头 #12–#18（9.5–28.9s）
- 段3：镜头 #23（32.3–32.9s）
- 段4：镜头 #25–#27（36.7–54.6s）
- 段5：镜头 #29（56.4–56.8s）
- 段6：镜头 #31、#32（57.7–66.7s）
- 段7：镜头 #37–#39（72.8–80.2s）
- 段8：镜头 #48（91.5–92.4s）
- 段9：镜头 #53（97.9–100.9s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 矢量图形：SVG 图形 + interpolate()/spring() 关键帧，按画面量出位置和节奏
- 粒子/点云：Three.js 粒子系统（点按目标形状采样，形状间插值变形，加辉光后期），用 @remotion/three 逐帧渲染
- 界面/文档：HTML/CSS 按截图还原卡片和版式（圆角、阴影、字号），元素用 spring() 进场；真界面可直接录屏

粒子类镜头：每一镜粒子拼成什么形状、怎么动是复刻好坏的关键，章节牌、标注、数字等 HUD 文字用 HTML 层叠在上面，按下表逐镜做，不要所有镜头共用一个背景。

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #7 | 3.5–4.4s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白 | — |
| #12 | 9.5–10.2s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 推近 12%/s，画面向左移 | 底 #000002 · #242324 #373535 #171618 · 前景 #4c4948 #787575 #a29f9f #d3d0d2 | — |
| #13 | 10.2–11.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #1b191b · #252426 #373638 #4d4b4f #6c6a61 · 前景 #5c5c5f #919191 #cfd1ce #a8994a | — |
| #14 | 11.9–12.4s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #1a191b · #242425 #2c2b2d #353638 #454648 · 前景 #4e4d4f #9a999b #6c7274 #cfcecf | — |
| #15 | 12.4–17.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #191719 · #242425 #2c2b2d #393a3b #343234 · 前景 #595859 #a1a1a2 #e7ce23 #917d12 | — |
| #16 | 17.3–20.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #1a191b · #242425 #2d2c2e #000002 #39393c · 前景 #4a4c4c #686a6c #8e9191 #c8c6c7 | — |
| #17 | 20.3–26.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #000204 #353436 #434445 #2d4265 · 前景 #4f5157 #888587 #c4c2c4 #466998 | — |
| #18 | 26.9–28.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #19181a · #222426 #000002 #2f2e31 #363f42 · 前景 #4b5254 #707575 #9b9a97 #cac8c6 | — |
| #23 | 32.3–32.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #19191b · #242425 #2f2d2f #423c3a #495856 · 前景 #605751 #888278 #35647a #beb6a5 | — |
| #25 | 36.7–37.3s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 白、青、蓝 | — |
| #26 | 37.3–40.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242425 · #363d45 #445558 #86a1a3 #606c6f · 前景 #7d9598 #56646a #b4afa1 #dddacb | — |
| #27 | 40.9–54.6s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242425 · #353739 #445052 #a8aca0 #7c9496 · 前景 #72919b #abaca0 #545c60 #ddddce | — |
| #29 | 56.4–56.8s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #363739 #444e4d #5f6866 #354a71 · 前景 #818982 #515f6c #aab5a9 #e2e6d6 | — |
| #31 | 57.7–62.6s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #19181a · #252426 #000002 #343638 #414f51 · 前景 #4e5356 #838485 #bcbec0 #456f9d | — |
| #32 | 62.6–66.7s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242425 · #020305 #353436 #47555b #898386 · 前景 #4f6365 #9a908f #dad6ca #aa3d2b | — |
| #37 | 72.8–73.9s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #030406 #39393c #4a575e #8d8384 · 前景 #506566 #9e9390 #a93b2b #ddd9cc | — |
| #38 | 73.9–79.6s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252426 · #020305 #383a3d #2e4669 #565b68 · 前景 #4d555c #938e90 #d2d3d7 #4974a8 | — |
| #39 | 79.6–80.2s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #242324 · #000204 #2d2c2e #3c4040 #193659 · 前景 #464545 #7b7a77 #b8b8b6 #2f7197 | — |
| #48 | 91.5–92.4s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #252427 · #30353a #919186 #454d4a #656e6a · 前景 #97978b #506367 | — |
| #53 | 97.9–100.9s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0a0f1c · #151525 #1a1d2e #2d2f3c #4e505b · 前景 #f8f6f9 #605d66 #8c8b94 #c8c4c8 | — |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #7 | 3.5–4.3s | #6f746a | #262e30，中心 (0.41, 0.28)，半径 0.27 | #212728 #adab96 #3d423d | 288 | 0.02 0.01 0.98 0.84 | 推近 3%/s、顺时针转 1.9°/s、平移 (+0.6%, +2.1%)/s、粒子各自漂动 |
| scene_02 | #12 | 9.5–10.2s | #050303 | #464640，中心 (0.40, 0.46)，半径 0.24 | #4f504c #888981 #cdcdc9 | 225 | 0.10 0.10 0.97 0.98 | 基本不动 |
| scene_03 | #13 | 10.2–11.9s | #161615 | #595752，中心 (0.27, 0.62)，半径 0.26 | #60615f #9b9d82 #d1d7d1 | 318 | 0.02 0.02 0.97 0.97 | 基本不动 |
| scene_04 | #14 | 11.9–12.4s | #171615 | #474645，中心 (0.70, 0.83)，半径 0.13 | #555757 #878f8d #d2d3d2 | 170 | 0.01 0.01 0.97 0.98 | 基本不动 |
| scene_05 | #15 | 12.4–17.3s | #161616 | #555217，中心 (0.39, 0.59)，半径 0.32 | #616153 #e2d818 #adb1b0 | 361 | 0.02 0.02 0.97 0.97 | 基本不动 |
| scene_06 | #16 | 17.3–20.3s | #161615 | #425540，中心 (0.35, 0.63)，半径 0.24 | #4e5751 #848a88 #d0d2d0 | 319 | 0.03 0.01 0.97 0.98 | 基本不动 |
| scene_07 | #17 | 20.3–26.9s | #161515 | #53565d，中心 (0.45, 0.70)，半径 0.20 | #767f8a #4e5356 #cfcfcd | 303 | 0.03 0.01 0.97 0.98 | 基本不动 |
| scene_08 | #18 | 26.9–28.9s | #171616 | #4d585c，中心 (0.45, 0.65)，半径 0.21 | #535d58 #858e86 #cfcec9 | 327 | 0.03 0.02 0.97 0.98 | 基本不动 |
| scene_09 | #23 | 32.3–32.9s | #161515 | #716859，中心 (0.56, 0.66)，半径 0.21 | #53615f #8c8b7e #c8c4b5 | 476 | 0.07 0.05 0.96 0.97 | 基本不动 |
| scene_10 | #25 | 36.7–37.3s | #161616 | #6c7a73，中心 (0.64, 0.52)，半径 0.18 | #556b6d #99a69a #d9dacc | 397 | 0.06 0.04 0.96 0.96 | — |
| scene_11 | #26 | 37.3–40.9s | #161615 | #acb4a3，中心 (0.59, 0.33)，半径 0.16 | #8aa19b #596c6d #d2d4c3 | 398 | 0.07 0.05 0.94 0.97 | 基本不动 |
| scene_12 | #27 | 40.9–54.6s | #161515 | #acb4a2，中心 (0.59, 0.33)，半径 0.16 | #88a19c #58676e #d1d2bf | 378 | 0.07 0.05 0.95 0.96 | 基本不动 |
| scene_13 | #29 | 56.4–56.8s | #171515 | #6c7a73，中心 (0.64, 0.40)，半径 0.16 | #667b87 #b0baad #4d5b5c | 370 | 0.07 0.04 0.96 0.98 | 基本不动 |
| scene_14 | #31 | 57.7–62.6s | #161615 | #4e555d，中心 (0.42, 0.75)，半径 0.22 | #717f8a #4b5859 #c9cbca | 334 | 0.03 0.01 0.97 0.98 | 基本不动 |
| scene_15 | #32 | 62.6–66.7s | #171615 | #565b5b，中心 (0.38, 0.67)，半径 0.26 | #5d746e #cdc8c0 #a93c31 | 305 | 0.04 0.02 0.96 0.97 | 基本不动 |
| scene_16 | #37 | 72.8–73.9s | #161615 | #4f5d5b，中心 (0.35, 0.64)，半径 0.22 | #5d7671 #cdc7bc #a73d30 | 359 | 0.04 0.02 0.96 0.97 | 基本不动 |
| scene_17 | #38 | 73.9–79.6s | #171616 | #4e5965，中心 (0.36, 0.64)，半径 0.25 | #475d64 #79879a #d6d7d7 | 313 | 0.04 0.02 0.97 0.98 | 基本不动 |
| scene_18 | #39 | 79.6–80.2s | #161616 | #505864，中心 (0.39, 0.65)，半径 0.23 | #434946 #778180 #c8c9c3 | 345 | 0.03 0.02 0.96 0.98 | — |
| scene_19 | #48 | 91.5–92.4s | #171616 | #888979，中心 (0.56, 0.40)，半径 0.17 | #999985 #4e6767 #e0e1dd | 370 | 0.07 0.05 0.94 0.95 | 基本不动 |
| scene_20 | #53 | 98.0–100.9s | #0d1019 | #797b82，中心 (0.36, 0.50)，半径 0.10 | #f4f4f5 #a5aab0 #665e64 | 54 | 0.26 0.15 0.71 0.90 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #7 3.5–4.4s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #12 9.5–10.2s · 0 个</summary>

![#12 9.5–10.2s](shots/shot_012_strip.jpg)

- 背景 #000002；其他主色 #242324 #373535 #171618；前景（画上去的那层）#4c4948 #787575 #a29f9f #d3d0d2
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#12 9.5–10.2s](shots/shot_012_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 81%–99%，y 86%–98% · #858183 · [截图](shots/shot_012_st_01.jpg)
- S2. 整镜不动：横线 · x 33%–62%，y 96%–100% · #9a9798 · [截图](shots/shot_012_st_02.jpg)
- [截图 L1](shots/shot_012_ly_01.jpg) [截图 L2](shots/shot_012_ly_02.jpg) · 持续运动层：9% 的画面整镜都在动（x 9%–98%，y 8%–88%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #13 10.2–11.9s · 1 个</summary>

![#13 10.2–11.9s](shots/shot_013_strip.jpg)

- 背景 #1b191b；其他主色 #252426 #373638 #4d4b4f #6c6a61；前景（画上去的那层）#5c5c5f #919191 #cfd1ce #a8994a
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#13 10.2–11.9s](shots/shot_013_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 31%–38%，y 3%–8% · #2f2c2b · [截图](shots/shot_013_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 44%–98%，y 3%–27% · #2f2c2b · [截图](shots/shot_013_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 89%–98%，y 9%–15% · #3e3c3e · [截图](shots/shot_013_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 10%–22%，y 13%–99% · #3b393b · [截图](shots/shot_013_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 25%–39%，y 13%–98% · #3b393b · [截图](shots/shot_013_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 82%–86%，y 28%–41% · #3b393b · [截图](shots/shot_013_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 40%–58%，y 74%–80% · #343234 · [截图](shots/shot_013_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 81%–91%，y 86%–96% · #8a8788 · [截图](shots/shot_013_st_08.jpg)
1. 10.28–10.34s · 上右（x 80%–100%，y 0%–28%） · 变化，瞬间 · #2e2f31 · [截图](shots/shot_013_el_01.jpg)

</details>

<details class="ref"><summary>动效 #14 11.9–12.4s · 1 个</summary>

![#14 11.9–12.4s](shots/shot_014_strip.jpg)

- 背景 #1a191b；其他主色 #242425 #2c2b2d #353638 #454648；前景（画上去的那层）#4e4d4f #9a999b #6c7274 #cfcecf
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#14 11.9–12.4s](shots/shot_014_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–100%，y 0%–27% · #3f4042 · [截图](shots/shot_014_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 82%–86%，y 28%–41% · #3b393b · [截图](shots/shot_014_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 87%–92%，y 28%–41% · #4d4b4d · [截图](shots/shot_014_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 38%–62%，y 70%–80% · #454749 · [截图](shots/shot_014_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 70%–100%，y 70%–80% · #434345 · [截图](shots/shot_014_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 81%–99%，y 85%–100% · #8c888a · [截图](shots/shot_014_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 43%–56%，y 87%–91% · #615f61 · [截图](shots/shot_014_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 38%–57%，y 93%–100% · #aba8a8 · [截图](shots/shot_014_st_08.jpg)
1. 12.08–12.15s · 中左（x 0%–4%，y 24%–88%） · 出现，瞬间 · #4d4b49 · [截图](shots/shot_014_el_01.jpg)

</details>

<details class="ref"><summary>动效 #15 12.4–17.3s · 5 个</summary>

![#15 12.4–17.3s](shots/shot_015_strip.jpg)

- 背景 #191719；其他主色 #242425 #2c2b2d #393a3b #343234；前景（画上去的那层）#595859 #a1a1a2 #e7ce23 #917d12
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#15 12.4–17.3s](shots/shot_015_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–100%，y 0%–27% · #414143 · [截图](shots/shot_015_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 82%–86%，y 28%–41% · #3d3b3d · [截图](shots/shot_015_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 87%–92%，y 28%–41% · #4f4d4f · [截图](shots/shot_015_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 70%–100%，y 70%–80% · #444345 · [截图](shots/shot_015_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 81%–99%，y 85%–98% · #8b8789 · [截图](shots/shot_015_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 43%–56%，y 88%–91% · #666264 · [截图](shots/shot_015_st_06.jpg)
- 持续运动层：2% 的画面整镜都在动（x 36%–98%，y 36%–100%），如漂移的渐变、粒子流、辉光呼吸
- 依次出现：3 个同样大小的元素，间隔 0.67s，每个用时约 2.20s（下面第 1、2、3 条）
1. 12.90–15.83s · 上（x 42%–58%，y 16%–32%） · 变化，缓入缓出 · #262426 · [截图](shots/shot_015_el_01.jpg)
2. 13.63–15.83s · 中（x 42%–64%，y 36%–52%） · 变化，缓入缓出 · #262426 · [截图](shots/shot_015_el_02.jpg)
3. 14.23–15.83s · 中（x 42%–62%，y 52%–68%） · 变化，缓入缓出 · #262426 · [截图](shots/shot_015_el_03.jpg)
4. 14.70–15.83s · 下（x 42%–62%，y 72%–84%） · 变化，缓入缓出 · #252325 · [截图](shots/shot_015_el_04.jpg)
5. 16.56–17.16s · 中左（x 0%–42%，y 8%–100%） · 变化，向下移动，先慢后快 · #262426 · [截图](shots/shot_015_el_05.jpg)

</details>

<details class="ref"><summary>动效 #16 17.3–20.3s · 7 个</summary>

![#16 17.3–20.3s](shots/shot_016_strip.jpg)

- 背景 #1a191b；其他主色 #242425 #2d2c2e #000002 #39393c；前景（画上去的那层）#4a4c4c #686a6c #8e9191 #c8c6c7
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#16 17.3–20.3s](shots/shot_016_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–42%，y 0%–99% · #3b393b · [截图](shots/shot_016_st_01.jpg)
- S2. 整镜不动：横线 · x 46%–84%，y 0%–8% · #2f2c2b · [截图](shots/shot_016_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 84%–95%，y 0%–4% · #40828a · [截图](shots/shot_016_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 97%–100%，y 0%–8% · #2f2c2c · [截图](shots/shot_016_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 81%–93%，y 86%–98% · #8b8788 · [截图](shots/shot_016_st_05.jpg)
- 持续运动层：2% 的画面整镜都在动（x 36%–100%，y 76%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 18.78–18.85s · 下（x 36%–56%，y 92%–100%） · 变化，瞬间 · #767473 · [截图](shots/shot_016_el_01.jpg)
2. 19.32–19.72s · 上右（x 82%–100%，y 4%–44%） · 变化，向下移动，缓入缓出 · #272527 · [截图](shots/shot_016_el_02.jpg)
3. 19.32–19.38s · 上左（x 4%–22%，y 16%–24%） · 变化，瞬间 · #2f2e30 · [截图](shots/shot_016_el_03.jpg)
4. 19.32–19.72s · 中右（x 73%–87%，y 48%–80%） · 变化，向上移动，缓入缓出 · #45484a · [截图](shots/shot_016_el_04.jpg)
5. 19.32–19.58s · 下（x 38%–64%，y 68%–100%） · 变化，向右移动，缓入缓出 · #343d4c · [截图](shots/shot_016_el_05.jpg)
6. 19.32–19.38s · 下左（x 7%–27%，y 92%–100%） · 变化，瞬间 · #373335 · [截图](shots/shot_016_el_06.jpg)
7. 19.52–19.58s · 下右（x 96%–100%，y 68%–76%） · 消失，瞬间 · #555355 · [截图](shots/shot_016_el_07.jpg)

</details>

<details class="ref"><summary>动效 #17 20.3–26.9s · 5 个</summary>

![#17 20.3–26.9s](shots/shot_017_strip.jpg)

- 背景 #252426；其他主色 #000204 #353436 #434445 #2d4265；前景（画上去的那层）#4f5157 #888587 #c4c2c4 #466998
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#17 20.3–26.9s](shots/shot_017_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–78%，y 0%–74% · #3b393b · [截图](shots/shot_017_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 84%–95%，y 0%–4% · #45848b · [截图](shots/shot_017_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 96%–100%，y 0%–8% · #2f2c2b · [截图](shots/shot_017_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 71%–79%，y 66%–75% · #585658 · [截图](shots/shot_017_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 1%–6%，y 70%–74% · #525052 · [截图](shots/shot_017_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 77%–93%，y 70%–76% · #494a4c · [截图](shots/shot_017_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 81%–99%，y 86%–98% · #8d898b · [截图](shots/shot_017_st_07.jpg)
1. 25.24–25.30s · 下（x 31%–60%，y 96%–100%） · 变化，瞬间 · #676564 · [截图](shots/shot_017_el_01.jpg)
2. 25.30–26.50s · 下（x 20%–56%，y 68%–80%） · 变化，向右移动，缓入缓出 · #292729 · [截图](shots/shot_017_el_02.jpg)
3. 25.57–25.90s · 下（x 2%–71%，y 84%–96%） · 变化，向左移动，先慢后快 · #3d557f · [截图](shots/shot_017_el_03.jpg)
4. 25.90–26.44s · 上右（x 78%–100%，y 4%–44%） · 变化，先慢后快 · #403e40 · [截图](shots/shot_017_el_04.jpg)
5. 26.30–26.77s · 下（x 9%–76%，y 72%–100%） · 变化，向右展开（描线/生长/擦除），先快后慢 · #3e4d69 · [截图](shots/shot_017_el_05.jpg)

</details>

<details class="ref"><summary>动效 #18 26.9–28.9s · 2 个</summary>

![#18 26.9–28.9s](shots/shot_018_strip.jpg)

- 背景 #19181a；其他主色 #222426 #000002 #2f2e31 #363f42；前景（画上去的那层）#4b5254 #707575 #9b9a97 #cac8c6
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#18 26.9–28.9s](shots/shot_018_elements.jpg)

- [截图 L1](shots/shot_018_ly_01.jpg) [截图 L2](shots/shot_018_ly_02.jpg) · 持续运动层：22% 的画面整镜都在动（x 0%–100%，y 12%–96%），如漂移的渐变、粒子流、辉光呼吸
1. 27.34–27.41s · 中左（x 13%–31%，y 28%–56%） · 变化，瞬间 · #262d2d · [截图](shots/shot_018_el_01.jpg)
2. 27.68–27.94s · 中左（x 4%–36%，y 12%–80%） · 变化，向下展开（描线/生长/擦除），先快后慢 · #302f30 · [截图](shots/shot_018_el_02.jpg)

</details>

<details class="ref"><summary>动效 #23 32.3–32.9s · 2 个</summary>

![#23 32.3–32.9s](shots/shot_023_strip.jpg)

- 背景 #19191b；其他主色 #242425 #2f2d2f #423c3a #495856；前景（画上去的那层）#605751 #888278 #35647a #beb6a5
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#23 32.3–32.9s](shots/shot_023_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–100%，y 0%–59% · #776d63 · [截图](shots/shot_023_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 84%–89%，y 31%–44% · #525052 · [截图](shots/shot_023_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 36%–45%，y 66%–70% · #383f44 · [截图](shots/shot_023_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 71%–100%，y 66%–76% · #413f41 · [截图](shots/shot_023_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 9%–25%，y 69%–76% · #49494b · [截图](shots/shot_023_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 1%–6%，y 70%–74% · #535153 · [截图](shots/shot_023_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 1%–36%，y 80%–95% · #42616a · [截图](shots/shot_023_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 40%–100%，y 80%–98% · #5f6f74 · [截图](shots/shot_023_st_08.jpg)
1. 32.63–32.70s · 下（x 27%–69%，y 72%–100%） · 变化，瞬间 · #7b787b · [截图](shots/shot_023_el_01.jpg)
2. 32.70–32.77s · 中（x 53%–67%，y 32%–60%） · 变化，瞬间 · #8c745b · [截图](shots/shot_023_el_02.jpg)

</details>

<details class="ref"><summary>动效 #25 36.7–37.3s · 0 个</summary>

- 没有测到元素运动（静止画面或只有细微变化）

</details>

<details class="ref"><summary>动效 #26 37.3–40.9s · 6 个</summary>

![#26 37.3–40.9s](shots/shot_026_strip.jpg)

- 背景 #242425；其他主色 #363d45 #445558 #86a1a3 #606c6f；前景（画上去的那层）#7d9598 #56646a #b4afa1 #dddacb
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#26 37.3–40.9s](shots/shot_026_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–35%，y 0%–36% · #686c68 · [截图](shots/shot_026_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 76%–95%，y 0%–8% · #456a6b · [截图](shots/shot_026_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 36%–42%，y 3%–8% · #6d6a69 · [截图](shots/shot_026_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 6%–19%，y 70%–76% · #424042 · [截图](shots/shot_026_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 84%–93%，y 70%–74% · #5e5c5e · [截图](shots/shot_026_st_05.jpg)
- S6. 整镜不动：横线 · x 7%–64%，y 80%–92% · #3b6568 · [截图](shots/shot_026_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 78%–87%，y 84%–88% · #8c9186 · [截图](shots/shot_026_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 91%–99%，y 86%–98% · #908c8e · [截图](shots/shot_026_st_08.jpg)
- 持续运动层：2% 的画面整镜都在动（x 73%–98%，y 76%–96%），如漂移的渐变、粒子流、辉光呼吸
1. 37.37–37.64s · 中（x 36%–78%，y 12%–56%） · 变化，向左移动，先快后慢 · #869d99 · [截图](shots/shot_026_el_01.jpg)
2. 37.84–37.90s · 下（x 27%–69%，y 92%–100%） · 变化，瞬间 · #838080 · [截图](shots/shot_026_el_02.jpg)
3. 38.37–38.44s · 中（x 36%–78%，y 16%–60%） · 变化，瞬间 · #8f9081 · [截图](shots/shot_026_el_03.jpg)
4. 38.70–38.84s · 中右（x 36%–100%，y 4%–68%） · 变化，向下移动，瞬间 · #2a3336 · [截图](shots/shot_026_el_04.jpg)
5. 38.70–38.77s · 下（x 9%–87%，y 80%–96%） · 变化，瞬间 · #51678d · [截图](shots/shot_026_el_05.jpg)
6. 38.77–38.84s · 下左（x 20%–40%，y 68%–76%） · 消失，瞬间 · #424244 · [截图](shots/shot_026_el_06.jpg)

</details>

<details class="ref"><summary>动效 #27 40.9–54.6s · 11 个</summary>

![#27 40.9–54.6s](shots/shot_027_strip.jpg)

- 背景 #242425；其他主色 #353739 #445052 #a8aca0 #7c9496；前景（画上去的那层）#72919b #abaca0 #545c60 #ddddce
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#27 40.9–54.6s](shots/shot_027_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–36%，y 0%–24% · #4e5151 · [截图](shots/shot_027_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 44%–78%，y 0%–8% · #2f2c2b · [截图](shots/shot_027_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 84%–95%，y 0%–4% · #3c838a · [截图](shots/shot_027_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 96%–100%，y 0%–8% · #2f2c2b · [截图](shots/shot_027_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 36%–79%，y 12%–59% · #b1b2ab · [截图](shots/shot_027_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 36%–42%，y 66%–70% · #294043 · [截图](shots/shot_027_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 71%–76%，y 66%–70% · #595759 · [截图](shots/shot_027_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 78%–90%，y 70%–76% · #4b4f51 · [截图](shots/shot_027_st_08.jpg)
1. 41.99–42.19s · 中左（x 0%–42%，y 8%–72%） · 消失，向下移动，先慢后快 · #3b393b · [截图](shots/shot_027_el_01.jpg)
2. 42.52–42.59s · 中左（x 4%–36%，y 12%–68%） · 出现，瞬间 · #3b393b · [截图](shots/shot_027_el_02.jpg)
3. 44.86–45.19s · 中左（x 4%–33%，y 28%–72%） · 变化，向左移动，先慢后快 · #353335 · [截图](shots/shot_027_el_03.jpg)
4. 47.59–47.86s · 中左（x 7%–51%，y 8%–100%） · 变化，向上移动，先慢后快 · #3c4e62 · [截图](shots/shot_027_el_04.jpg)
5. 48.46–48.52s · 下左（x 13%–38%，y 64%–96%） · 变化，瞬间 · #35486b · [截图](shots/shot_027_el_05.jpg)
6. 49.66–49.99s · 中左（x 7%–36%，y 12%–76%） · 变化，向上移动，先慢后快 · #353335 · [截图](shots/shot_027_el_06.jpg)
7. 49.99–50.12s · 上右（x 78%–100%，y 4%–44%） · 变化，向下移动，瞬间 · #262526 · [截图](shots/shot_027_el_07.jpg)
8. 49.99–50.12s · 中右（x 78%–84%，y 48%–68%） · 出现，向下移入，瞬间 · #505052 · [截图](shots/shot_027_el_08.jpg)
9. 49.99–50.06s · 下右（x 93%–100%，y 64%–72%） · 消失，瞬间 · #403e40 · [截图](shots/shot_027_el_09.jpg)
10. 49.99–53.46s · 下（x 0%–89%，y 72%–100%） · 变化，向下展开（描线/生长/擦除），缓入缓出 · #272527 · [截图](shots/shot_027_el_10.jpg)
11. 53.86–54.19s · 下（x 38%–91%，y 92%–100%） · 变化，向右移动，先慢后快 · #3d465a · [截图](shots/shot_027_el_11.jpg)

</details>

<details class="ref"><summary>动效 #29 56.4–56.8s · 2 个</summary>

![#29 56.4–56.8s](shots/shot_029_strip.jpg)

- 背景 #252426；其他主色 #363739 #444e4d #5f6866 #354a71；前景（画上去的那层）#818982 #515f6c #aab5a9 #e2e6d6
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#29 56.4–56.8s](shots/shot_029_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–45%，y 0%–95% · #3b3f43 · [截图](shots/shot_029_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 42%–100%，y 0%–24% · #2f2c2c · [截图](shots/shot_029_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 80%–84%，y 16%–23% · #605e60 · [截图](shots/shot_029_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 71%–85%，y 62%–75% · #57575a · [截图](shots/shot_029_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 77%–93%，y 70%–76% · #525557 · [截图](shots/shot_029_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 94%–100%，y 70%–76% · #383638 · [截图](shots/shot_029_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 36%–100%，y 73%–100% · #596781 · [截图](shots/shot_029_st_07.jpg)
- S8. 整镜不动：横线 · x 9%–29%，y 97%–100% · #2f2d2c · [截图](shots/shot_029_st_08.jpg)
- [截图 L1](shots/shot_029_ly_01.jpg) [截图 L2](shots/shot_029_ly_02.jpg) · 持续运动层：20% 的画面整镜都在动（x 36%–100%，y 12%–88%），如漂移的渐变、粒子流、辉光呼吸
1. 56.46–56.72s · 上（x 49%–73%，y 12%–24%） · 消失，缓入缓出 · #82968f · [截图](shots/shot_029_el_01.jpg)
2. 56.46–56.72s · 下左（x 29%–36%，y 72%–100%） · 变化，向上移动，缓入缓出 · #2c3b3d · [截图](shots/shot_029_el_02.jpg)

</details>

<details class="ref"><summary>动效 #31 57.7–62.6s · 4 个</summary>

![#31 57.7–62.6s](shots/shot_031_strip.jpg)

- 背景 #19181a；其他主色 #252426 #000002 #343638 #414f51；前景（画上去的那层）#4e5356 #838485 #bcbec0 #456f9d
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#31 57.7–62.6s](shots/shot_031_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–32%，y 0%–8% · #686968 · [截图](shots/shot_031_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 76%–99%，y 0%–24% · #546163 · [截图](shots/shot_031_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 71%–85%，y 62%–75% · #5a595c · [截图](shots/shot_031_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 36%–42%，y 66%–70% · #284044 · [截图](shots/shot_031_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 77%–93%，y 70%–76% · #535557 · [截图](shots/shot_031_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 1%–49%，y 73%–95% · #3f5871 · [截图](shots/shot_031_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 60%–99%，y 86%–100% · #6f7079 · [截图](shots/shot_031_st_07.jpg)
- S8. 整镜不动：横线 · x 9%–33%，y 97%–100% · #2f2d2c · [截图](shots/shot_031_st_08.jpg)
1. 58.26–58.32s · 下（x 56%–58%，y 72%–92%） · 出现，瞬间 · #3d3b3c · [截图](shots/shot_031_el_01.jpg)
2. 60.66–60.72s · 下（x 33%–60%，y 92%–100%） · 变化，瞬间 · #7c7d85 · [截图](shots/shot_031_el_02.jpg)
3. 61.12–61.19s · 中左（x 2%–36%，y 4%–72%） · 变化，瞬间 · #262426 · [截图](shots/shot_031_el_03.jpg)
4. 62.32–62.39s · 上左（x 0%–36%，y 8%–36%） · 消失，瞬间 · #454847 · [截图](shots/shot_031_el_04.jpg)

</details>

<details class="ref"><summary>动效 #32 62.6–66.7s · 10 个</summary>

![#32 62.6–66.7s](shots/shot_032_strip.jpg)

- 背景 #242425；其他主色 #020305 #353436 #47555b #898386；前景（画上去的那层）#4f6365 #9a908f #dad6ca #aa3d2b
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#32 62.6–66.7s](shots/shot_032_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–36%，y 0%–74% · #a17d79 · [截图](shots/shot_032_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 44%–78%，y 0%–8% · #2f2c2b · [截图](shots/shot_032_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 84%–95%，y 0%–4% · #40828a · [截图](shots/shot_032_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 97%–100%，y 0%–8% · #2f2c2c · [截图](shots/shot_032_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 1%–6%，y 70%–74% · #535153 · [截图](shots/shot_032_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 82%–93%，y 70%–76% · #555355 · [截图](shots/shot_032_st_06.jpg)
- [截图 L1](shots/shot_032_ly_01.jpg) [截图 L2](shots/shot_032_ly_02.jpg) · 持续运动层：8% 的画面整镜都在动（x 0%–100%，y 76%–92%），如漂移的渐变、粒子流、辉光呼吸
1. 63.10–66.36s · 中（x 38%–47%，y 48%–68%） · 变化，向下展开（描线/生长/擦除），先快后慢 · #141517 · [截图](shots/shot_032_el_01.jpg)
2. 63.43–64.83s · 下右（x 62%–87%，y 76%–84%） · 变化，缓入缓出 · #282628 · [截图](shots/shot_032_el_02.jpg)
3. 64.30–64.83s · 下左（x 7%–40%，y 76%–84%） · 消失，先快后慢 · #264947 · [截图](shots/shot_032_el_03.jpg)
4. 64.30–64.83s · 下（x 7%–91%，y 88%–100%） · 变化，向左移动，先快后慢 · #354c57 · [截图](shots/shot_032_el_04.jpg)
5. 64.63–64.96s · 下左（x 4%–40%，y 68%–80%） · 变化，向右展开（描线/生长/擦除），先慢后快 · #252326 · [截图](shots/shot_032_el_05.jpg)
6. 64.90–65.03s · 上右（x 78%–100%，y 4%–56%） · 变化，向下展开（描线/生长/擦除），瞬间 · #333536 · [截图](shots/shot_032_el_06.jpg)
7. 64.90–66.36s · 上（x 49%–73%，y 12%–16%） · 变化，缓入缓出 · #060506 · [截图](shots/shot_032_el_07.jpg)
8. 64.90–66.36s · 中（x 36%–71%，y 56%–64%） · 变化，缓入缓出 · #262426 · [截图](shots/shot_032_el_08.jpg)
9. 64.90–64.96s · 下右（x 93%–100%，y 64%–72%） · 消失，瞬间 · #3d3b3d · [截图](shots/shot_032_el_09.jpg)
10. 65.03–65.10s · 中右（x 80%–84%，y 60%–68%） · 出现，瞬间 · #4b5355 · [截图](shots/shot_032_el_10.jpg)

</details>

<details class="ref"><summary>动效 #37 72.8–73.9s · 2 个</summary>

![#37 72.8–73.9s](shots/shot_037_strip.jpg)

- 背景 #252426；其他主色 #030406 #39393c #4a575e #8d8384；前景（画上去的那层）#506566 #9e9390 #a93b2b #ddd9cc
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#37 72.8–73.9s](shots/shot_037_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–43%，y 0%–76% · #a68278 · [截图](shots/shot_037_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 76%–100%，y 0%–12% · #506163 · [截图](shots/shot_037_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 93%–99%，y 13%–25% · #2d8c91 · [截图](shots/shot_037_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 80%–96%，y 25%–36% · #504e50 · [截图](shots/shot_037_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 80%–99%，y 37%–49% · #3b393b · [截图](shots/shot_037_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 71%–93%，y 66%–76% · #585b5d · [截图](shots/shot_037_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 0%–51%，y 79%–100% · #45636d · [截图](shots/shot_037_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 81%–99%，y 86%–98% · #8c888a · [截图](shots/shot_037_st_08.jpg)
1. 73.14–73.21s · 中（x 36%–80%，y 12%–64%） · 变化，瞬间 · #0b090b · [截图](shots/shot_037_el_01.jpg)
2. 73.41–73.47s · 下（x 56%–58%，y 72%–100%） · 出现，瞬间 · #383537 · [截图](shots/shot_037_el_02.jpg)

</details>

<details class="ref"><summary>动效 #38 73.9–79.6s · 7 个</summary>

![#38 73.9–79.6s](shots/shot_038_strip.jpg)

- 背景 #252426；其他主色 #020305 #383a3d #2e4669 #565b68；前景（画上去的那层）#4d555c #938e90 #d2d3d7 #4974a8
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#38 73.9–79.6s](shots/shot_038_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–36%，y 0%–74% · #605f65 · [截图](shots/shot_038_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 44%–78%，y 0%–8% · #2f2c2b · [截图](shots/shot_038_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 84%–95%，y 0%–4% · #40828a · [截图](shots/shot_038_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 96%–100%，y 0%–8% · #2f2c2b · [截图](shots/shot_038_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 23%–33%，y 16%–20% · #3a383a · [截图](shots/shot_038_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 36%–44%，y 66%–70% · #2f4242 · [截图](shots/shot_038_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 1%–6%，y 70%–74% · #525052 · [截图](shots/shot_038_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 78%–90%，y 70%–76% · #4c4f51 · [截图](shots/shot_038_st_08.jpg)
- [截图 L1](shots/shot_038_ly_01.jpg) [截图 L2](shots/shot_038_ly_02.jpg) · 持续运动层：9% 的画面整镜都在动（x 4%–100%，y 76%–96%），如漂移的渐变、粒子流、辉光呼吸
1. 74.49–74.56s · 上左（x 20%–36%，y 12%–24%） · 变化，瞬间 · #2c2a2c · [截图](shots/shot_038_el_01.jpg)
2. 74.49–74.56s · 下左（x 4%–36%，y 64%–76%） · 变化，瞬间 · #2f3138 · [截图](shots/shot_038_el_02.jpg)
3. 74.82–74.89s · 上（x 31%–36%，y 16%–24%） · 消失，瞬间 · #3a5254 · [截图](shots/shot_038_el_03.jpg)
4. 74.82–74.89s · 下左（x 2%–27%，y 76%–100%） · 变化，瞬间 · #282e38 · [截图](shots/shot_038_el_04.jpg)
5. 76.36–76.42s · 下（x 9%–98%，y 88%–100%） · 变化，瞬间 · #2b3a54 · [截图](shots/shot_038_el_05.jpg)
6. 79.09–79.29s · 上右（x 78%–100%，y 4%–44%） · 变化，向下移动，缓入缓出 · #262426 · [截图](shots/shot_038_el_06.jpg)
7. 79.09–79.36s · 下（x 2%–100%，y 68%–100%） · 变化，向下展开（描线/生长/擦除），先快后慢 · #344c65 · [截图](shots/shot_038_el_07.jpg)

</details>

<details class="ref"><summary>动效 #39 79.6–80.2s · 4 个</summary>

![#39 79.6–80.2s](shots/shot_039_strip.jpg)

- 背景 #242324；其他主色 #000204 #2d2c2e #3c4040 #193659；前景（画上去的那层）#464545 #7b7a77 #b8b8b6 #2f7197
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#39 79.6–80.2s](shots/shot_039_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–78%，y 0%–57% · #64605a · [截图](shots/shot_039_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 84%–95%，y 0%–4% · #3d838a · [截图](shots/shot_039_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 96%–100%，y 0%–8% · #2f2c2c · [截图](shots/shot_039_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 71%–79%，y 55%–63% · #5a585a · [截图](shots/shot_039_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 77%–93%，y 55%–63% · #2f2d2f · [截图](shots/shot_039_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 0%–7%，y 72%–83% · #353335 · [截图](shots/shot_039_st_06.jpg)
- S7. 整镜不动：横线 · x 28%–67%，y 92%–100% · #a8a7a9 · [截图](shots/shot_039_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 81%–99%，y 92%–98% · #959193 · [截图](shots/shot_039_st_08.jpg)
1. 79.63–79.96s · 下（x 0%–100%，y 56%–96%） · 变化，向左移动，先慢后快 · #333335 · [截图](shots/shot_039_el_01.jpg)
2. 79.76–79.83s · 上右（x 78%–100%，y 4%–48%） · 变化，瞬间 · #262426 · [截图](shots/shot_039_el_02.jpg)
3. 79.76–79.83s · 中右（x 80%–84%，y 52%–60%） · 消失，瞬间 · #585658 · [截图](shots/shot_039_el_03.jpg)
4. 79.76–79.83s · 中右（x 93%–100%，y 56%–60%） · 出现，瞬间 · #454345 · [截图](shots/shot_039_el_04.jpg)

</details>

<details class="ref"><summary>动效 #48 91.5–92.4s · 0 个</summary>

![#48 91.5–92.4s](shots/shot_048_strip.jpg)

- 背景 #252427；其他主色 #30353a #919186 #454d4a #656e6a；前景（画上去的那层）#97978b #506367
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#48 91.5–92.4s](shots/shot_048_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–40%，y 0%–75% · #5d5e53 · [截图](shots/shot_048_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 79%–84%，y 0%–30% · #3f3d3f · [截图](shots/shot_048_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 84%–96%，y 8%–30% · #434143 · [截图](shots/shot_048_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 84%–89%，y 31%–44% · #525052 · [截图](shots/shot_048_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 62%–100%，y 58%–72% · #c98c2f · [截图](shots/shot_048_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 1%–40%，y 70%–100% · #3c5770 · [截图](shots/shot_048_st_06.jpg)
- S7. 整镜不动：横线 · x 49%–87%，y 75%–83% · #416667 · [截图](shots/shot_048_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 49%–100%，y 86%–100% · #5d677a · [截图](shots/shot_048_st_08.jpg)
- [截图 L1](shots/shot_048_ly_01.jpg) [截图 L2](shots/shot_048_ly_02.jpg) · 持续运动层：6% 的画面整镜都在动（x 42%–96%，y 8%–88%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #53 97.9–100.9s · 0 个</summary>

![#53 97.9–100.9s](shots/shot_053_strip.jpg)

- 背景 #0a0f1c；其他主色 #151525 #1a1d2e #2d2f3c #4e505b；前景（画上去的那层）#f8f6f9 #605d66 #8c8b94 #c8c4c8
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#53 97.9–100.9s](shots/shot_053_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #e6e1e3 · [截图](shots/shot_053_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 46%–67%，y 48%–55% · #8e9099 · [截图](shots/shot_053_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #74757d · [截图](shots/shot_053_st_03.jpg)
- 持续运动层：2% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 剪辑

- 按「分镜表」的顺序和时长剪
- 手法：教程(成片演示+界面录屏)，教遮挡转场技法
- 节奏：平均 1.9 秒一刀；转场 硬切×13、跳剪×39

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:00.501 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 34%，代码/模板渲染 10%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.64、用色 95 种、平坦块 1%
  - 背景 96% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#2 00:00.501–00:01.785 · AI 生成视频</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 45%，实拍 37%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.48、用色 109 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#3 00:01.785–00:01.902 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 29%，代码/模板渲染 14%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.43、用色 94 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#4 00:01.902–00:02.252 · AI 生成视频</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；主光画面右侧（侧光）；硬光（明暗分界清楚）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 31%，3D 渲染 19%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.47、用色 83 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#5 00:02.252–00:02.452 · AI 生成视频</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 45%，实拍 37%，3D 渲染 7%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.27、用色 102 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#6 00:02.452–00:03.520 · AI 生成视频</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面左侧偏前方；中等柔度；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 82%，3D 渲染 7%，数字人口播 3%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 119 种、平坦块 3%
  - 重复帧呈 24→30 规律（19%，周期 4）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#7 00:03.520–00:04.354 · 代码/模板渲染</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 36%，AI 生成视频 26%，实拍 21%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#8 00:04.354–00:05.205 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏左；主光画面左侧偏前方；中等柔度；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，实拍 38%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.44、用色 109 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#9 00:05.205–00:06.056 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 44%，实拍 36%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.51、用色 107 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#10 00:06.056–00:07.741 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，实拍 31%，代码/模板渲染 17%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.62、用色 112 种、平坦块 16%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#11 00:07.741–00:09.493 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 35%，3D 渲染 8%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.72、用色 96 种、平坦块 4%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#12 00:09.493–00:10.210 · 代码/模板渲染</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 75%，屏幕录制/截图 9%，3D 渲染 7%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 6%，每百个亮像素 13 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 60%、95% 像素仅用 10 种颜色、横竖直边 24%
  - 平坦底色上有大量细小高频细节（小字号文字/界面），像截图或文档画面
  - 原生 59fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 0.28、逐像素不变比例 79%：存在传感器噪声，符合实拍

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#13 00:10.210–00:11.945 · 代码/模板渲染</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 67%，3D 渲染 12%，AI 生成视频 11%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 56% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈渲染特征：平坦色块 41%、95% 像素仅用 52 种颜色、横竖直边 30%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（56%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#14 00:11.945–00:12.429 · 代码/模板渲染</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 48%，屏幕录制/截图 34%，AI 生成视频 7%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 62% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈渲染特征：平坦色块 60%、95% 像素仅用 4 种颜色、横竖直边 28%
  - 平坦底色上有大量细小高频细节（小字号文字/界面），像截图或文档画面
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（62%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#15 00:12.429–00:17.317 · 代码/模板渲染</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 76%，3D 渲染 13%，AI 生成视频 4%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 57% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈渲染特征：平坦色块 37%、95% 像素仅用 10 种颜色、横竖直边 35%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（57%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#16 00:17.317–00:20.304 · 代码/模板渲染</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 78%，3D 渲染 13%，AI 生成视频 2%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 60% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈渲染特征：平坦色块 42%、95% 像素仅用 10 种颜色、横竖直边 38%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（60%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#17 00:20.304–00:26.944 · 代码/模板渲染</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 77%，3D 渲染 13%，AI 生成视频 3%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 64% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈渲染特征：平坦色块 33%、95% 像素仅用 14 种颜色、横竖直边 39%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（64%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#18 00:26.944–00:28.879 · 代码/模板渲染</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 72%，3D 渲染 12%，AI 生成视频 8%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 52% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈渲染特征：平坦色块 40%、95% 像素仅用 42 种颜色、横竖直边 32%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（52%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#19 00:28.879–00:29.696 · AI 生成视频</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 43%，代码/模板渲染 26%，静帧停留 20%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 55% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈照片/视频特征：噪声 σ=0.39、用色 128 种、平坦块 17%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（55%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#20 00:29.696–00:31.431 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，代码/模板渲染 27%，静帧停留 19%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 59% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈照片/视频特征：噪声 σ=0.38、用色 103 种、平坦块 17%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（59%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#21 00:31.431–00:31.882 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 29%，代码/模板渲染 21%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 112 种、平坦块 17%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#22 00:31.882–00:32.299 · AI 生成视频</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，代码/模板渲染 29%，静帧停留 19%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 55% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈照片/视频特征：噪声 σ=0.34、用色 111 种、平坦块 17%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（55%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#23 00:32.299–00:32.850 · 代码/模板渲染</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 38%，AI 生成视频 27%，静帧停留 17%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 68% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 103 种、平坦块 22%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#24 00:32.850–00:36.703 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，代码/模板渲染 35%，静帧停留 17%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 50% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 124 种、平坦块 22%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（50%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#25 00:36.703–00:37.304 · 代码/模板渲染</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 29%，AI 生成视频 27%，实拍 23%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 96% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#26 00:37.304–00:40.858 · 代码/模板渲染</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 36%，AI 生成视频 36%，静帧停留 16%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：嵌入视频片段、照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 57% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈照片/视频特征：噪声 σ=0.20、用色 115 种、平坦块 22%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（57%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#27 00:40.858–00:54.638 · 代码/模板渲染</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 36%，AI 生成视频 36%，静帧停留 16%（deterministic）
- 素材来源：制作方渲染；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 60% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈照片/视频特征：噪声 σ=0.21、用色 100 种、平坦块 18%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（60%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#28 00:54.638–00:56.390 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：55.24s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 53%，代码/模板渲染 32%，3D 渲染 8%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（50%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#29 00:56.390–00:56.773 · 代码/模板渲染</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 43%，AI 生成视频 22%，实拍 18%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#30 00:56.773–00:57.724 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 28%，代码/模板渲染 26%，实拍 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 96% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#31 00:57.724–01:02.563 · 代码/模板渲染</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：61.11s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 78%，3D 渲染 13%，AI 生成视频 3%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 64% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈渲染特征：平坦色块 36%、95% 像素仅用 27 种颜色、横竖直边 39%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（64%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#32 01:02.563–01:06.700 · 代码/模板渲染</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：63.85s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 51%，AI 生成视频 24%，静帧停留 11%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 51% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（51%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#33 01:06.700–01:10.470 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_033](shots/shot_033.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性
- 镜头内动效节拍：67.27s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，代码/模板渲染 30%，静帧停留 19%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 62% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈照片/视频特征：噪声 σ=0.15、用色 271 种、平坦块 15%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（62%，周期 1）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#34 01:10.470–01:10.938 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_034](shots/shot_034.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 39%，实拍 32%，代码/模板渲染 15%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.31、用色 279 种、平坦块 14%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#35 01:10.938–01:11.522 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_035](shots/shot_035.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 71%，代码/模板渲染 16%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.27、用色 250 种、平坦块 14%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（50%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#36 01:11.522–01:12.806 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_036](shots/shot_036.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 36%，实拍 30%，3D 渲染 21%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 298 种、平坦块 14%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#37 01:12.806–01:13.891 · 代码/模板渲染</summary>

![shot_037](shots/shot_037.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 53%，AI 生成视频 23%，静帧停留 11%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 62% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（62%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#38 01:13.891–01:19.563 · 代码/模板渲染</summary>

![shot_038](shots/shot_038.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：74.42s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 73%，3D 渲染 13%，AI 生成视频 6%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 59% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈渲染特征：平坦色块 33%、95% 像素仅用 45 种颜色、横竖直边 36%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（59%，周期 1）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#39 01:19.563–01:20.180 · 代码/模板渲染</summary>

![shot_039](shots/shot_039.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 62%，AI 生成视频 11%，3D 渲染 11%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 33%、95% 像素仅用 55 种颜色、横竖直边 31%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#40 01:20.180–01:21.231 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_040](shots/shot_040.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，静帧停留 22%，代码/模板渲染 19%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 55% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 110 种、平坦块 14%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（55%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#41 01:21.231–01:25.986 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_041](shots/shot_041.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏冷
- 镜头内动效节拍：83.47s、84.85s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 44%，代码/模板渲染 24%，静帧停留 20%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 60% 的相邻帧完全重复，只有局部元素在动（典型的模板/MG 动画或定格后局部动效）
  - 纹理呈照片/视频特征：噪声 σ=0.24、用色 122 种、平坦块 16%
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（60%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#42 01:25.986–01:27.087 · AI 生成视频</summary>

![shot_042](shots/shot_042.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，代码/模板渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 118 种、平坦块 19%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#43 01:27.087–01:28.055 · AI 生成视频</summary>

![shot_043](shots/shot_043.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，代码/模板渲染 24%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 108 种、平坦块 19%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#44 01:28.055–01:28.822 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_044](shots/shot_044.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 33%，实拍 27%，代码/模板渲染 22%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.31、用色 105 种、平坦块 16%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#45 01:28.822–01:29.806 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_045](shots/shot_045.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，代码/模板渲染 22%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 124 种、平坦块 16%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#46 01:29.806–01:30.390 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_046](shots/shot_046.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，实拍 26%，3D 渲染 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 121 种、平坦块 16%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#47 01:30.390–01:31.525 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_047](shots/shot_047.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；中等柔度；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，实拍 26%，3D 渲染 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 159 种、平坦块 16%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#48 01:31.525–01:32.359 · 代码/模板渲染</summary>

![shot_048](shots/shot_048.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 43%，AI 生成视频 24%，实拍 20%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#49 01:32.359–01:33.210 · AI 生成视频</summary>

![shot_049](shots/shot_049.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 71%，代码/模板渲染 15%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：AI 还是 24p 相机实拍 / 影视片段待确认：只有帧率证据（24fps 源，电影和电视剧也是这个帧率）、没有 AIGC 标识，需要看图确认
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 121 种、平坦块 16%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→60 规律（50%，周期 2）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#50 01:33.210–01:34.044 · AI 生成视频</summary>

![shot_050](shots/shot_050.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，代码/模板渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 113 种、平坦块 16%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#51 01:34.044–01:35.762 · AI 生成视频</summary>

![shot_051](shots/shot_051.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，代码/模板渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.27、用色 116 种、平坦块 17%
  - 背景 98% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#52 01:35.762–01:37.948 · AI 生成视频</summary>

![shot_052](shots/shot_052.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 33%，实拍 27%，代码/模板渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.28、用色 107 种、平坦块 16%
  - 背景 97% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#53 01:37.948–01:40.901 · 代码/模板渲染</summary>

![shot_053](shots/shot_053.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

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
- platform：Douyin/TikTok

### 说明

- 确定性取证对「是否在动、是否整图推拉、是否渲染纹理、是否 24→30 帧率转换」很可靠；对实拍 / AI / 3D 的区分要靠看图（看图模型或 AI 助手复核），最好再自己对照截图看一眼。
- 元数据经平台转码常被清除，缺失不代表没有。
- 完整数据在 `breakdown.json`；给模型读的拆片包从 `VIDEO.md` 开始。

---

由 [REA-VIDEO](https://github.com/JuneYaooo/rea-video) 生成 · https://github.com/JuneYaooo/rea-video
