# 这条视频是怎么做的：douyin_7717363023375728546.mp4

**怎么做的**：混合制作：实拍还是 AI 待确认 77% + 代码/模板渲染 12% + 3D 渲染 7% + 静态图 + 推拉动效 3%

- 0:30 · 横屏 16:9 · 32 个镜头，平均 0.9 秒一个
- 判断可靠度 51%，依据：工具测量
- ⚠️ **画面还没经过看图模型**：实拍 / AI / 3D / 代码渲染只靠像素统计，平台转码后经常整体判错。先开 VLM 或让 agent 看图复核，再按这份报告去复刻
- ⚠️ 有 34 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | AI 生成视频 20 镜（63%），待确认、实拍 5 镜（14%），待确认、代码/模板渲染 2 镜（12%）、3D 渲染 4 镜（7%）、静态图 + 推拉动效 1 镜（3%）；含真实素材 5 镜（14%） | 分 2 个场景拍；AI 分 8 次生成；录屏 / 代码做动效；一张图做静帧或推拉 |
| **后期包装** | 花字 3 处（字号大、多色/渐变、粗描边、倾斜、橙色字）：「抖音号:9862473203」、「Q Outier局外人」、「KHUNGCO GLOUY 」；文字标注 18 处（其中 3 个跟着物体移动）：「抖音」、「抖音号：9862473203」、「抖音号：9862473203」、「XE.D」、「18888」、「MA」等；可能的音效卡点（信号候选，待确认）：文字标注出现 5 处；常驻图层 3 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–26.6s（2 段）、花字「抖音号:9862473203」 1.0–26.6s（3 段）、文字标注「抖音号:9862473203」 9.5–12.1s | 导出 `packaging/overlays.ass` 对齐时间轴 |
| **声音配置** | 背景音乐（167 BPM、待确认）、音效 7 处 | 配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.2s | — | 平滑运镜 | AI 生成视频 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.2 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:00.5 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:01.5 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:02.4 · 1.8s | — | 固定 | AI 生成视频 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:04.1 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:04.6 · 0.6s | — | 固定 | 代码/模板渲染 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:05.2 · 2.0s | — | 平滑运镜 | AI 生成视频 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:07.2 · 0.2s | — | 固定 | 3D 渲染 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:07.4 · 0.2s | — | 平滑运镜 | 3D 渲染 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:07.5 · 0.1s | — | 平滑运镜 | AI 生成视频 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:07.6 · 1.2s | — | 固定（主体在动） | AI 生成视频 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:08.8 · 0.8s | — | 手持晃动 | 3D 渲染 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:09.6 · 0.9s | — | 平滑运镜 | 实拍 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:10.5 · 0.9s | — | 平滑运镜 | 实拍 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:11.4 · 0.9s | — | 平滑运镜 | AI 生成视频 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:12.3 · 1.0s | — | 固定 | 3D 渲染 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:13.3 · 1.2s | — | 平滑运镜 | 实拍 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:14.5 · 1.4s | — | 平滑运镜 | AI 生成视频 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:15.9 · 0.6s | — | 平滑运镜 | 实拍 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:16.4 · 0.6s | — | 固定（主体在动） | 实拍 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:17.1 · 1.1s | — | 固定 | AI 生成视频 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:18.2 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:19.2 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:20.2 · 0.9s | — | 固定 | AI 生成视频 |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:21.2 · 1.0s | — | 平滑运镜 | 静态图 + 推拉动效 |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:22.2 · 1.0s | — | 固定 | AI 生成视频 |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:23.2 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:23.7 · 0.6s | — | 固定 | AI 生成视频 |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:24.3 · 1.2s | — | 固定 | AI 生成视频 |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:25.6 · 1.4s | — | 平滑运镜 | AI 生成视频 |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:27.0 · 3.0s | — | 手持晃动 | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）；人脸检测器在这些镜头看到脸（真人或角色）：#4、#13、#16、#19、#24、#28

## 拍法与打光

- 取景：景别 中景 85%、近景 15%；主体是画面清晰区域（没有人脸，景别为估算）
- 机位：移动机位（稳定器/手持平移） 85%、固定机位（三脚架/支架/放在桌上） 15%；常见运镜 拉
- 打光：侧前方主光 + 补光（标准布光）。主光 画面右侧偏前方，与主体同高；光比 约 1.6:1（相差 0.7 档）；中等柔度；色温中性（约 5000K）；背景略虚
- 调色：自然（接近原色）；饱和度正常、对比正常、黑位正常、整体中性

<details class="ref"><summary>逐项测量与看图结果（5 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 中景 | 测量 |
| 机位 | 拍摄方式 | 移动机位（稳定器/手持平移） | 测量 |
| 打光 | 软硬 | 中等柔度 | 测量 |
| 打光 | 色温 | 中性（约 5000K） | 测量 |
| 调色 | 调色风格 | 自然（接近原色） | 测量 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 花字 3 处（字号大、多色/渐变、粗描边、倾斜、橙色字）：「抖音号:9862473203」、「Q Outier局外人」、「KHUNGCO GLOUY 」
- 文字标注 18 处（其中 3 个跟着物体移动）：「抖音」、「抖音号：9862473203」、「抖音号：9862473203」、「XE.D」、「18888」、「MA」等
- 可能的音效卡点（信号候选，待确认）：文字标注出现 5 处
- 常驻图层 3 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–26.6s（2 段）、花字「抖音号:9862473203」 1.0–26.6s（3 段）、文字标注「抖音号:9862473203」 9.5–12.1s

<details class="ref"><summary>文字时间轴（21 条）</summary>

| 时间 | 类型 | 文字 | 样式 | 入场 / 出场 | 音效 |
|---|---|---|---|---|---|
| 0.00–5.00s | 文字标注 | 抖音 | 白字、关键词灰色高亮、字高 7.7%（约 55px） | 直接消失 | — |
| 0.00–0.60s | 文字标注 | 抖音号：98624732030 ⏎ QOutier局外人（第九期线上课报名中） | 灰字、白描边、关键词黄色高亮、字高 5.0%（约 36px） | 直接消失 | — |
| 1.00–2.60s | 文字标注 | 抖音号：98624732030 | 棕字、白描边、字高 4.7%（约 33px） | 直接出现 / 直接消失 | pop |
| 1.00–4.60s | 花字 | 抖音号:98624732030 ⏎ QOutier局外人（第九期线上课报名中） | 黑字、白描边、关键词棕色高亮、字高 4.8%（约 34px） | — | — |
| 4.20–4.60s | 文字标注 | XE.D | 青字、白描边、字高 4.0%（约 29px） | 直接出现 / 直接消失 | pop |
| 4.20–4.60s | 文字标注 | 18888 | 橙字、关键词棕色高亮、字高 8.1%（约 58px） | 直接出现 / 直接消失 | — |
| 4.40–4.60s | 文字标注 | MA | 白字、字高 3.9%（约 28px） | 直接出现 / 直接消失 | ding |
| 5.00–26.60s | 文字标注 | 抖音 | 白字、字高 7.8%（约 56px） | 直接出现 / 淡出 | ding |
| 5.00–6.10s | 文字标注·跟随物体 | 抖音号:98624732030 | 灰字、白描边、字高 5.0%（约 36px） | 直接出现 / 淡出 | — |
| 5.50–26.60s | 文字标注·跟随物体 | 抖音号:98624732030 ⏎ QOutier局外人（第九期线上课报名中） | 灰字、白描边、字高 4.7%（约 34px） | 直接出现 | — |
| 9.50–12.10s | 文字标注 | 抖音号:98624732030 | 黑字、白描边、字高 4.6%（约 33px） | 直接出现 | — |
| 9.50–10.70s | 花字 | Q Outier局外人 | 黑字、白描边、粗体、字高 4.6%（约 33px） | 直接出现 / 滑出 | — |
| 10.00–10.60s | 文字标注·跟随物体 | ARENA | 红字、黑描边、渐变、关键词灰色高亮、字高 8.5%（约 61px） | 直接出现 / 直接消失 | — |
| 12.50–14.00s | 文字标注 | 抖音号: 98624732030 | 黑字、白描边、字高 5.0%（约 36px） | 直接出现 / 淡出 | — |
| 12.50–13.30s | 文字标注 | Q Outier局外人 | 黑字、白描边、粗体、字高 4.6%（约 33px） | 直接出现 / 淡出 | — |
| 16.00–17.10s | 文字标注 | 抖音号:98624732030 | 黑字、白描边、字高 4.6%（约 33px） | 弹出 / 直接消失 | — |
| 16.50–17.10s | 花字 | KHUNGCO GLOUY HUNDOCLAP-TU | 橙字、棕描边、关键词棕色高亮、字高 18.2%（约 130px） | 直接出现 / 直接消失 | — |
| 18.50–20.30s | 文字标注 | 抖音号:98624732030 | 灰字、白描边、字高 5.0%（约 36px） | 直接出现 / 直接消失 | — |
| 18.50–19.20s | 文字标注 | Q Outier局外人 | 黑字、白描边、粗体、字高 4.6%（约 33px） | 直接消失 | — |
| 21.50–23.10s | 文字标注 | 抖音号:98624732030 | 白字、字高 4.6%（约 33px） | 直接出现 | pop |
| 24.50–26.60s | 文字标注 | 抖音号:98624732030 ⏎ (第九期线上课报名中) | 黑字、白描边、字高 4.6%（约 33px） | 逐字 | — |

</details>

- 复刻：带样式的字幕/花字版本在 `packaging/overlays.ass`

## 声音

**配乐**

- 节奏：167 BPM；D minor；片尾提前结束
- 来源：待确认
- 复刻：原曲倾向现成曲库配乐：按 BPM/情绪/调性在曲库检索同类曲，或用 AI 生成相近风格的免版权曲

**音效**（7 处）

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 1.01s | [试听](sfx/sfx_01.wav) | pop | 文字标注「抖音号：98624732030」出现 | 文字标注「抖音号：98624732030」出现 |
| 4.14s | [试听](sfx/sfx_02.wav) | pop | 文字标注「XE.D」出现 | 文字标注「XE.D」出现 |
| 4.53s | [试听](sfx/sfx_03.wav) | ding | 文字标注「MA」出现 | 文字标注「MA」出现 |
| 5.00s | [试听](sfx/sfx_04.wav) | ding | 文字标注「抖音」出现 | 文字标注「抖音」出现 |
| 21.57s | [试听](sfx/sfx_05.wav) | pop | 文字标注「抖音号:98624732030」出现 | 文字标注「抖音号:98624732030」出现 |
| 28.11s | [试听](sfx/sfx_06.wav) | ding | — | — |
| 28.32s | [试听](sfx/sfx_07.wav) | ding | — | — |

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -17.8 dBFS，峰值 -3.5 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 4.4dB，镜头内 2.8dB）
- 速度也可能是 83.4/333.4 BPM；配乐占 85% 时长（0.0–25.46s）；段落变化点 4.0s, 25.5s；40% 的切点落在节拍上（随机约 33%）
- 配乐来源：待确认（现成曲库配乐 60%，AI 生成音乐 20%，现成知名歌曲 20%）
  - 音乐是给画面垫底的配乐：普通视频的配乐大概率来自现成曲库（先验）
  - 除了视频形式的先验和片尾形状这类弱证据，没有关于这段音乐本身的证据（没听出来源、没有平台音乐信息）：来源待确认，AI 生成的配乐在这里和曲库配乐分不开
  - 确认方法：在抖音/小红书原视频页面看音乐标签：显示歌名 → 现成曲目；显示「@作者创作的原声」→ 作者自己上传（MV 类多为 AI 歌）
  - 确认方法：用汽水音乐/QQ 音乐「听歌识曲」或 ACRCloud 识别：识别得到就是现成歌曲
- 音效来源：音效库/剪辑软件后期添加（音效库/剪辑软件后期添加 57%，AI 视频模型随画面生成（原生音频） 29%，实拍同期声 14%）
  - 3D/动画类视频的卡通音效也常由程序合成或音效库添加（例如 capsule-cinema plush 配方用程序合成）

</details>

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL 等）时，设置 REA_VLM_BASE_URL、REA_VLM_API_KEY、REA_VLM_MODEL。配好后加 --vlm 重跑）：实拍 / AI / 3D 的区分只靠信号取证，建议配置多模态模型后加 --vlm 重跑，或由 agent 看图复核
- 镜头 #1（0.0–0.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #2（0.2–0.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #3（0.5–1.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #4（1.5–2.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #5（2.4–4.1s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #6（4.1–4.6s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #7（4.6–5.2s）：代码/模板渲染 只有 38% 置信，次选 AI 生成视频
- 镜头 #8（5.2–7.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #9（7.2–7.4s）：3D 渲染 只有 43% 置信，次选 代码/模板渲染
- 镜头 #10（7.4–7.5s）：3D 渲染 只有 41% 置信，次选 AI 生成视频
- 镜头 #11（7.5–7.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #12（7.6–8.8s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #13（8.8–9.6s）：3D 渲染 只有 36% 置信，次选 实拍
- 镜头 #14（9.6–10.5s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #15（10.5–11.4s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #16（11.4–12.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #17（12.3–13.3s）：3D 渲染 只有 35% 置信，次选 AI 生成视频
- 镜头 #18（13.3–14.5s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #19（14.5–15.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #20（15.9–16.4s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #21（16.4–17.1s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #22（17.1–18.2s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #23（18.2–19.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #24（19.2–20.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #25（20.2–21.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #26（21.2–22.2s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #27（22.2–23.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #28（23.2–23.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #29（23.7–24.3s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #30（24.3–25.6s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #31（25.6–27.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 声音没有 AI 听过：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（60%），确认方法见「声音」

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「卡点混剪」。按下面的顺序做，每步要的细节在后面对应的小节里。

1. **配乐**：找同速度、同情绪的曲子（来源待确认，约 167 BPM，D 小调）
2. **备素材**：画面里的真实素材（实拍视频素材）要拿到原文件，清单见「要准备的素材」
3. **剪辑**：按分镜表的顺序和时长剪，原片 32 个镜头、平均 0.9 秒一刀；2 处转场在「剪辑」
4. **字幕和花字**：花字 3 处；时间和样式在「剪辑包装层」
5. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #14、#15、#20、#21（成片 2.96s）
- 布光：正面柔光（平光），主光正面，中性（约 5000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 固定/拉/摇/移：镜头 #14、#15、#20，成片 2.32s，建议拍 8.3s
- 机位 近景 · 固定机位（三脚架/支架/放在桌上） · 固定：镜头 #21，成片 0.64s，建议拍 2.6s

**S2**：镜头 #18（成片 1.24s）
- 布光：侧前方主光 + 补光（标准布光），主光画面右侧偏前方，偏暖（约 3000–4000K）
- 机位 中景 · 移动机位（稳定器/手持平移） · 固定：镜头 #18，成片 1.24s，建议拍 3.2s

器材（按测得的光线推的）：
- 主光：LED + 柔光箱从桌面一侧 45° 斜上方打
- 另一侧白卡/反光板补光
- 可选：后方加一盏轮廓灯勾边

### AI 生成

**分 8 次生成，共 21 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1–#4 | 0.0–2.4s | 生成 4s，剪到 2.4s | 参考图 |
| G2 | #5、#6、#8、#9 | 2.4–4.6s、5.2–7.4s | 生成 5s，剪到 4.4s | 参考图 |
| G3 | #10–#13 | 7.4–9.6s | 生成 4s，剪到 2.3s | 参考图 |
| G4 | #16、#17 | 11.4–13.3s | 生成 4s，剪到 1.9s | 参考图 |
| G5 | #19 | 14.5–15.9s | 生成 4s，剪到 1.4s | 参考图 |
| G6 | #22 | 17.1–18.2s | 生成 4s，剪到 1.1s | 参考图 |
| G7 | #23–#25、#27 | 18.2–21.2s、22.2–23.2s | 4.0s | 参考图 |
| G8 | #28–#31 | 23.2–27.0s | 3.8s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声
- 包装层：生成镜头上的文字标注、花字属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（24 张）</summary>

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
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_013_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot013.png` |
| #16 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_016_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot016.png` |
| #17 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_017_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot017.png` |
| #19 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_019_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot019.png` |
| #22 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_022_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot022.png` |
| #23 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_023_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot023.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |
| #25 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_025_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot025.png` |
| #27 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_027_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot027.png` |
| #28 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_028_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot028.png` |
| #29 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_029_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot029.png` |
| #30 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_030_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot030.png` |
| #31 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_031_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot031.png` |

- **#1 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#2 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧，镜头推
- **#3 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面上部正中，镜头推
- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面正中，镜头推
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面右侧
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#11 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧，镜头摇/移
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部左侧
- **#13 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面正中，镜头推
- **#16 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面下部正中，镜头拉
- **#17 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头拉
- **#19 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面上部左侧
- **#22 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#23 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头拉
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。大特写，主体在画面正中
- **#25 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面左侧
- **#27 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#28 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面正中，镜头摇/移
- **#29 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧
- **#30 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部右侧
- **#31 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面下部右侧，镜头拉

</details>

<details><summary>G1 · 镜头 #1–#4 · 2.4s</summary>

- 参考图：原片镜头 #1、#2、#3、#4 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; backlit / background brighter than subject, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.160, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.480, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.520, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #5、#6、#8、#9 · 4.4s</summary>

- 参考图：原片镜头 #5、#6、#8、#9 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; backlit / background brighter than subject, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.760, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.200, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:04.240, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #10–#13 · 2.3s</summary>

- 参考图：原片镜头 #10、#11、#12、#13 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; backlit / background brighter than subject, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.160, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.280, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.440, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #16、#17 · 1.9s</summary>

- 参考图：原片镜头 #16、#17 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; backlit / background brighter than subject, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.880, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #19 · 1.4s</summary>

- 参考图：原片镜头 #19 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; backlit / background brighter than subject, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #22 · 1.1s</summary>

- 参考图：原片镜头 #22 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; backlit / background brighter than subject, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #23–#25、#27 · 4.0s</summary>

- 参考图：原片镜头 #23、#24、#25、#27 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; backlit / background brighter than subject, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.960, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.040, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.960, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #28–#31 · 3.8s</summary>

- 参考图：原片镜头 #28、#29、#30、#31 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; backlit / background brighter than subject, soft light, neutral tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.480, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.120, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.360, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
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

- 段1：镜头 #7（4.6–5.2s）
- 段2：镜头 #32（27.0–30.0s）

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
| #7 | 4.6–5.2s | 矢量图形 | （待看图补：画面元素拼成什么、怎么动） | 固定 | 底 #847b74 · #6f665e #9c918a #5a5349 #3f3f35 · 前景 #3c3c32 #b4b5b7 #1c241d #565148 | 抖音 / 抖音号：98624732030 / QOutier局外人（第九期线上课报名中） |
| #32 | 27.0–30.0s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0a0f1c · #151525 #191e31 #2d313e #4c4e56 · 前景 #f6f5f7 #4f5152 #75767a #9c9ca5 | 来抖音 发现更多创作者 / 抖音 / 抖音号: 98624732030 |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #7 | 4.6–5.2s | #a0958f | #3f382c，中心 (0.48, 0.80)，半径 0.10 | #29271a #c6bbb3 #8d0e12 | 22 | 0.37 0.23 0.60 0.98 | — |
| scene_02 | #32 | 27.0–30.0s | #0d1019 | #7b7d83，中心 (0.35, 0.50)，半径 0.09 | #5c604e #f9fafa #a2a09d | 4 | 0.25 0.10 0.73 0.91 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #7 4.6–5.2s · 0 个</summary>

![#7 4.6–5.2s](shots/shot_007_strip.jpg)

- 背景 #847b74；其他主色 #6f665e #9c918a #5a5349 #3f3f35；前景（画上去的那层）#3c3c32 #b4b5b7 #1c241d #565148
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#7 4.6–5.2s](shots/shot_007_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 7%–18%，y 0%–4% · #847871 · [截图](shots/shot_007_st_01.jpg)
- 持续运动层：2% 的画面整镜都在动（x 0%–60%，y 0%–36%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #32 27.0–30.0s · 0 个</summary>

![#32 27.0–30.0s](shots/shot_032_strip.jpg)

- 背景 #0a0f1c；其他主色 #151525 #191e31 #2d313e #4c4e56；前景（画上去的那层）#f6f5f7 #4f5152 #75767a #9c9ca5
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#32 27.0–30.0s](shots/shot_032_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #cecccf · 文字「抖音号: 98624732030 / 抖音搜索 / Outier局外人（.…Q」 · [截图](shots/shot_032_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 44%–62%，y 48%–55% · #81818e · 文字「Outier局外人（.…Q」 · [截图](shots/shot_032_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 63%–67%，y 48%–55% · #5f606d · [截图](shots/shot_032_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #75767f · 文字「来抖音 发现更多创作者」 · [截图](shots/shot_032_st_04.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 本地重建

- #26 静态图 + 推拉动效 1.0s：一张图 + 测得的缩放/平移参数，ffmpeg 直接出

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：每分钟 62.0 刀，实拍镜头平均 0.84s；机位/场景 5 个；同机位跳切 0 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 86%；转场 模糊转场×1、硬切×29、缩放转场×1

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 2.4–2.6s | #5 | 模糊转场，0.3 秒 |
| 8.8–9.0s | #13 | 缩放转场，0.2 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:00.160 · AI 生成视频 + 代码/剪辑叠加（标题、图形贴片）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面左侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号：98624732030 / QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 40%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 150 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#2 00:00.160–00:00.480 · AI 生成视频 + 代码/剪辑叠加（标题）</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（标题/top）：小抖音
- 文字轨（标题/top）：抖音号：98624732030 / QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.43、用色 119 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#3 00:00.480–00:01.520 · AI 生成视频 + 代码/剪辑叠加（花字）</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜推；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏暖
- 文字轨（标题/top）：抖音 / 小抖音
- 文字轨（标题/top）：抖音号：98624732030 / QOutier局外人（第九期线上课报名中） / Q Outier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，3D 渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.79、用色 58 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#4 00:01.520–00:02.360 · AI 生成视频 + 代码/剪辑叠加（图形贴片、花字）</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏暖
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号:98624732030 / Q Outier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.53、用色 377 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#5 00:02.360–00:04.120 · AI 生成视频 + 代码/剪辑叠加（花字）</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面左侧偏前方；中等柔度；色调偏暖
- 画面里物体上的字（不是后期字幕）：抖音
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号：98624732030 / 抖音号:98624732030
- 文字轨（标题/top）：QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 54%，实拍 35%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.11、用色 143 种、平坦块 0%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#6 00:04.120–00:04.560 · AI 生成视频 + 代码/剪辑叠加（字幕、花字）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（字幕/middle）：XE.D / 18888 / MA
- 文字轨（标题/top）：抖音
- 文字轨（标题/top）：抖音号：98624732030 / QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 52%，实拍 37%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.12、用色 207 种、平坦块 1%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#7 00:04.560–00:05.160 · 代码/模板渲染</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号：98624732030
- 文字轨（画面内容文字/bottom）：QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 38%，AI 生成视频 22%，实拍 18%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 背景 96% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#8 00:05.160–00:07.200 · AI 生成视频 + 代码/剪辑叠加（字幕）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（字幕/bottom）：抖音号：98624732030 / 抖音号:98624732030
- 文字轨（字幕/bottom）：QOutier局外人（第九期线上课报名中） / Q Outier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，3D 渲染 24%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.18、用色 80 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#9 00:07.200–00:07.360 · 3D 渲染 + 代码/剪辑叠加（文字标注）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；偏右；主光画面左侧（侧光）；中等柔度；色调偏冷
- 文字轨（文字/bottom）：小抖音
- 文字轨（文字/bottom）：抖音号：98624732030
- 文字轨（文字/bottom）：QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 43%，代码/模板渲染 30%，AI 生成视频 11%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 37%、95% 像素仅用 40 种颜色、横竖直边 16%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#10 00:07.360–00:07.520 · 3D 渲染 + 代码/剪辑叠加（文字标注）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调偏暖
- 文字轨（文字/bottom）：抖音号:98624732030
- 文字轨（文字/bottom）：QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 41%，AI 生成视频 24%，实拍 19%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#11 00:07.520–00:07.640 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜摇/移；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号：98624732030
- 文字轨（文字/bottom）：QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 40%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.61、用色 219 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#12 00:07.640–00:08.800 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；主光画面左侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号：98624732030
- 文字轨（文字/bottom）：QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 50%，实拍 34%，3D 渲染 6%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.98、用色 102 种、平坦块 1%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#13 00:08.800–00:09.640 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕、花字）</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号:98624732030 / 抖音号: 98624732030
- 文字轨（字幕/bottom）：QOutier局外人（第九期线上课报名中） / Q Outier局外人 / (第九期线上课报名中)

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 36%，实拍 25%，AI 生成视频 22%（deterministic）
- 素材来源：制作方渲染

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#14 00:09.640–00:10.520 · 实拍 + 代码/剪辑叠加（文字标注、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.4 档）；硬光（明暗分界清楚）
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号:98624732030
- 文字轨（文字/bottom）：QOutier局外人（第九期线上课报名中）
- 文字轨（标题/top）：ARENA / ABERA

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 69%，AI 生成视频 20%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.71、用色 191 种、平坦块 0%
  - 时域噪声 1.58、逐像素不变比例 16%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#15 00:10.520–00:11.400 · 实拍 + 代码/剪辑叠加（文字标注、字幕、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.6:1（相差 0.7 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: 98624732030 / QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 64%，AI 生成视频 26%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.22、用色 277 种、平坦块 0%
  - 时域噪声 1.53、逐像素不变比例 20%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#16 00:11.400–00:12.280 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜拉；主光画面左侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音号:98624732030
- 文字轨（文字/bottom）：QOutier局外人（第九期线上课报名中）
- 文字轨（文字/bottom）：抖音

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：30% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 1%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.20、用色 86 种、平坦块 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#17 00:12.280–00:13.280 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: 98624732030 / 抖音号：98624732030
- 文字轨（字幕/bottom）：Q Outier局外人 / (第九期线上课报名中) / QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 35%，AI 生成视频 27%，实拍 23%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#18 00:13.280–00:14.520 · 实拍 + 代码/剪辑叠加（文字标注、字幕）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.6:1（相差 0.7 档）；中等柔度
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：98624732030 / 抖音号:98624732030
- 文字轨（字幕/bottom）：QOutier局外人（第九期线上课报名中） / Q Outier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 55%，AI 生成视频 27%，3D 渲染 8%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.51、用色 93 种、平坦块 0%
  - 时域噪声 0.95、逐像素不变比例 47%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#19 00:14.520–00:15.880 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；偏左；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号:98624732030
- 文字轨（文字/bottom）：Q Outier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.33、用色 140 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#20 00:15.880–00:16.440 · 实拍 + 代码/剪辑叠加（文字标注、图形贴片）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；逆光/背景比主体亮；主光画面右侧偏前方；光比约 1.6:1（相差 0.6 档）；柔光（明暗过渡宽）
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: 98624732030
- 文字轨（文字/bottom）：Q Outier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 48%，AI 生成视频 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.48、用色 257 种、平坦块 0%

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#21 00:16.440–00:17.080 · 实拍 + 代码/剪辑叠加（文字标注、字幕、花字）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：近景；固定机位（三脚架/支架/放在桌上）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.3:1（相差 0.3 档）；柔光（几乎没有明暗分界）
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号:98624732030
- 文字轨（文字/bottom）：QOutier局外人（第九期线上课报名中）
- 文字轨（字幕/middle）：KHUNGCO GLOUY HUNDOCLAP-TU / KHUNG CO GLOUY MUN DC LAP-Ty

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 54%，AI 生成视频 35%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.27、用色 414 种、平坦块 0%
  - 时域噪声 0.85、逐像素不变比例 46%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#22 00:17.080–00:18.200 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：98624732030 / Q Outier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 45%，实拍 43%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=2.38、用色 197 种、平坦块 0%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#23 00:18.200–00:19.160 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: 98624732030 / 抖音号:98624732030
- 文字轨（字幕/bottom）：Q Outier局外人 / (第九期线上课报名中) / QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 40%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.28、用色 142 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#24 00:19.160–00:20.240 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：大特写；居中；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号:98624732030
- 文字轨（文字/bottom）：QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 131 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#25 00:20.240–00:21.160 · AI 生成视频 + 代码/剪辑叠加（文字标注）</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号：98624732030
- 文字轨（文字/bottom）：QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 39%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.53、用色 121 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#26 00:21.160–00:22.200 · 静态图 + 推拉动效 + 代码/剪辑叠加（字幕）</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（字幕/bottom）：抖音号:98624732030 / QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 75%，AI 生成视频 16%，屏幕录制/截图 2%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 95%，残差 0.18px，无局部运动）→ 静态图推拉：缩放 +3.8%/s，平移 15px/s
  - 纹理呈照片/视频特征：噪声 σ=0.78、用色 71 种、平坦块 0%

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#27 00:22.200–00:23.200 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧（侧光）；中等柔度；色调偏暖
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号:98624732030 / QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 40%，3D 渲染 2%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.48、用色 179 种、平坦块 1%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#28 00:23.200–00:23.680 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜摇/移；色调偏暖
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号:98624732030
- 文字轨（文字/bottom）：QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 48%，实拍 40%，数字人口播 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.61、用色 310 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#29 00:23.680–00:24.320 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光画面右侧（侧光）；硬光（明暗分界清楚）；色调偏暖
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号:98624732030 / QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 22%，3D 渲染 21%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.14、用色 40 种、平坦块 0%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#30 00:24.320–00:25.560 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号：98624732030 / QOutier局外人（第九期线上课报名中） / 抖音号:98624732030
- 文字轨（文字/bottom）：QOutier局外人（第九期线上课报名中）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 45%，实拍 42%，3D 渲染 4%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.95、用色 116 种、平坦块 1%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#31 00:25.560–00:27.000 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜拉；主光画面左侧偏前方；硬光（明暗分界清楚）；色调中性
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（文字/bottom）：抖音号:98624732030
- 文字轨（字幕/bottom）：Q Outier局外人（第九期线上课报名中） / Q Outier局外人 / (第九期线上课报名中)

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 40%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 151 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#32 00:27.000–00:30.000 · 代码/模板渲染</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：来抖音 发现更多创作者
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/middle）：抖音号: 98624732030
- 文字轨（画面内容文字/middle）：抖音搜索 / Outier局外人（.…Q

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 80%，AI 生成视频 8%，屏幕录制/截图 7%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（亮部平滑过渡只占 26%，每百个亮像素 17 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 5%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 72%、95% 像素仅用 8 种颜色、横竖直边 28%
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
