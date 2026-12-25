# 这条视频是怎么做的：douyin_7722689953997540651.mp4

**怎么做的**：混合制作：AI 生成视频 40% + 3D 渲染 40% + 代码/模板渲染 19%（其中 40% 时长实拍还是 AI 待确认：平台转码抹掉了噪声证据，需开 VLM 或让 agent 看图复核）

- 0:33 · 横屏 16:9 · 25 个镜头，平均 1.3 秒一个
- 判断可靠度 45%，依据：工具测量
- ⚠️ **画面还没经过看图模型**：实拍 / AI / 3D / 代码渲染只靠像素统计，平台转码后经常整体判错。先开 VLM 或让 agent 看图复核，再按这份报告去复刻
- ⚠️ 有 25 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | AI 生成视频 12 镜（40%），待确认、3D 渲染 10 镜（40%）、代码/模板渲染 3 镜（19%） | AI 分 6 次生成；录屏 / 代码做动效 |
| **后期包装** | 花字 1 处（字号大、弹出入场）：「Q Apple」；文字标注 17 处（其中 1 个跟着物体移动）：「抖音」、「抖音号: Apple Q A」、「小抖音」、「06:56」、「抖音」、「抖音号: Apple Q A」等；可能的音效卡点（信号候选，待确认）：文字标注出现 5 处、切镜 4 处、花字出现 1 处；常驻图层 4 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–30.0s（2 段）、文字标注「抖音号: Apple Q A」 0.0–29.6s（2 段）、花字「Q Apple」 2.5–28.6s（3 段）、文字标注「需要使用 iPhone 11」 26.7–30.0s | 导出 `packaging/overlays.ass` 对齐时间轴 |
| **声音配置** | 音效 18 处 | 音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 2.4s | — | 平滑运镜 | 3D 渲染 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:02.4 · 1.1s | — | 平滑运镜 | 3D 渲染 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:03.5 · 1.4s | — | 平滑运镜 | AI 生成视频 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:04.9 · 1.4s | — | 平滑运镜 | 3D 渲染 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:06.3 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:07.4 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:08.2 · 0.9s | — | 平滑运镜 | 3D 渲染 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:09.1 · 1.8s | — | 平滑运镜 | 3D 渲染 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:10.9 · 0.6s | — | 平滑运镜 | AI 生成视频 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:11.6 · 1.2s | — | 平滑运镜 | 3D 渲染 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:12.7 · 0.8s | — | 固定（主体在动） | 3D 渲染 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:13.5 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:14.5 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:15.4 · 1.0s | — | 平滑运镜 | 代码/模板渲染 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:16.3 · 0.9s | — | 平滑运镜 | 3D 渲染 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:17.2 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:18.3 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:19.3 · 1.2s | — | 平滑运镜 | AI 生成视频 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:20.6 · 1.5s | — | 平滑运镜 | 3D 渲染 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:22.1 · 2.4s | — | 平滑运镜 | 代码/模板渲染 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:24.5 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:25.6 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:26.3 · 2.4s | — | 平滑运镜 | AI 生成视频 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:28.7 · 1.3s | — | 平滑运镜 | 3D 渲染 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:30.0 · 3.0s | — | 固定（主体在动） | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）；人脸检测器在这些镜头看到脸（真人或角色）：#3、#6、#9、#23

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 花字 1 处（字号大、弹出入场）：「Q Apple」
- 文字标注 17 处（其中 1 个跟着物体移动）：「抖音」、「抖音号: Apple Q A」、「小抖音」、「06:56」、「抖音」、「抖音号: Apple Q A」等
- 可能的音效卡点（信号候选，待确认）：文字标注出现 5 处、切镜 4 处、花字出现 1 处
- 常驻图层 4 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–30.0s（2 段）、文字标注「抖音号: Apple Q A」 0.0–29.6s（2 段）、花字「Q Apple」 2.5–28.6s（3 段）、文字标注「需要使用 iPhone 11」 26.7–30.0s

<details class="ref"><summary>文字时间轴（18 条）</summary>

| 时间 | 类型 | 文字 | 样式 | 入场 / 出场 | 音效 |
|---|---|---|---|---|---|
| 0.00–3.50s | 文字标注 | 抖音 | 白字、橙描边、字高 10.9%（约 78px） | 直接消失 | — |
| 0.00–4.60s | 文字标注 | 抖音号: Apple ⏎ Q Apple | 黑字、白描边、字高 5.4%（约 39px） | — | — |
| 2.50–4.60s | 花字 | Q Apple | 黑字、白描边、粗体、字高 5.1%（约 37px） | 弹出 | whoosh |
| 3.50–4.60s | 文字标注 | 小抖音 | 白字、灰描边、字高 11.4%（约 82px） | 直接出现 / 直接消失 | pop |
| 5.00–6.10s | 文字标注·跟随物体 | 06:56 | 黑字、灰描边、字高 5.0%（约 36px） | 直接出现 / 淡出（中途有弹跳/变色） | — |
| 5.00–30.00s | 文字标注 | 抖音 | 白字、字高 7.9%（约 57px） | 直接出现 / 直接消失 | — |
| 5.00–29.60s | 文字标注 | 抖音号: Apple ⏎ Q Apple | 黑字、白描边、字高 5.8%（约 41px） | 直接出现 / 滑出 | — |
| 7.00–8.60s | 文字标注 | Q Apple | 黑字、白描边、字高 6.1%（约 44px） | — | pop |
| 9.00–10.60s | 文字标注 | Q Apple | 黑字、白描边、字高 6.2%（约 45px） | 直接出现 | — |
| 11.50–13.10s | 文字标注 | Q Apple | 黑字、白描边、字高 6.0%（约 43px） | — | — |
| 13.50–15.10s | 文字标注 | Q Apple | 黑字、白描边、字高 6.1%（约 44px） | 直接出现 | pop |
| 15.50–17.60s | 文字标注 | Q Apple | 黑字、白描边、字高 5.6%（约 40px） | 逐字 | pop |
| 19.00–20.60s | 文字标注 | Q Apple | 黑字、白描边、字高 6.1%（约 44px） | 直接出现 | — |
| 24.50–24.60s | 文字标注 | 下一个 | 黑字、字高 9.2%（约 66px） | 直接出现 / 直接消失 | ding |
| 24.50–24.60s | 文字标注 | 加快步伐 | 蓝字、黑描边、字高 15.6%（约 112px） | 直接出现 / 直接消失 | — |
| 25.00–28.60s | 文字标注 | Q Apple | 黑字、白描边、字高 5.9%（约 42px） | 逐字 / 缩小消失 | — |
| 26.70–30.00s | 文字标注 | 需要使用 iPhone 11 或后续机型 | 黑字、字高 2.6%（约 19px） | 直接出现 / 滑出 | — |
| 28.70–30.00s | 文字标注 | WATCH | 白字、字高 7.8%（约 56px） | 直接出现 / 直接消失 | — |

</details>

- 复刻：带样式的字幕/花字版本在 `packaging/overlays.ass`

## 声音

**音效**（18 处）

<details class="ref"><summary>全部 18 处音效</summary>

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 2.61s | [试听](sfx/sfx_01.wav) | whoosh | 花字「Q Apple」出现 | 花字「Q Apple」出现 |
| 3.61s | [试听](sfx/sfx_02.wav) | pop | 文字标注「小抖音」出现 | 文字标注「小抖音」出现 |
| 6.99s | [试听](sfx/sfx_03.wav) | pop | 文字标注「Q Apple」出现 | 文字标注「Q Apple」出现 |
| 7.58s | [试听](sfx/sfx_04.wav) | pop | — | 切镜 |
| 8.23s | [试听](sfx/sfx_05.wav) | pop | — | 切镜 |
| 13.58s | [试听](sfx/sfx_06.wav) | pop | 文字标注「Q Apple」出现 | 文字标注「Q Apple」出现 |
| 15.35s | [试听](sfx/sfx_07.wav) | pop | 文字标注「152」出现 | 文字标注「Q Apple」出现 |
| 21.35s | [试听](sfx/sfx_08.wav) | typing | — | — |
| 21.57s | [试听](sfx/sfx_09.wav) | typing | — | — |
| 21.68s | [试听](sfx/sfx_10.wav) | typing | — | — |
| 21.90s | [试听](sfx/sfx_11.wav) | typing | — | 切镜 |
| 23.18s | [试听](sfx/sfx_12.wav) | ding | — | — |
| 23.39s | [试听](sfx/sfx_13.wav) | ding | — | — |
| 23.50s | [试听](sfx/sfx_14.wav) | ding | — | — |
| 23.59s | [试听](sfx/sfx_15.wav) | ding | — | — |
| 24.53s | [试听](sfx/sfx_16.wav) | ding | 文字标注「07:22」出现 | 文字标注「下一个」出现 |
| 29.40s | [试听](sfx/sfx_17.wav) | hit | — | — |
| 29.88s | [试听](sfx/sfx_18.wav) | pop | — | 切镜 |

</details>

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -18.1 dBFS，峰值 -1.5 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 3.2dB，镜头内 2.6dB）
- 音效来源：音效库/剪辑软件后期添加（音效库/剪辑软件后期添加 57%，AI 视频模型随画面生成（原生音频） 29%，实拍同期声 14%）
  - 3D/动画类视频的卡通音效也常由程序合成或音效库添加（例如 capsule-cinema plush 配方用程序合成）

</details>

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL 等）时，设置 REA_VLM_BASE_URL、REA_VLM_API_KEY、REA_VLM_MODEL。配好后加 --vlm 重跑）：实拍 / AI / 3D 的区分只靠信号取证，建议配置多模态模型后加 --vlm 重跑，或由 agent 看图复核
- 镜头 #1（0.0–2.4s）：3D 渲染 只有 43% 置信，次选 AI 生成视频
- 镜头 #2（2.4–3.5s）：3D 渲染 只有 45% 置信，次选 AI 生成视频
- 镜头 #3（3.5–4.9s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #4（4.9–6.3s）：3D 渲染 只有 58% 置信，次选 代码/模板渲染
- 镜头 #5（6.3–7.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #6（7.4–8.2s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #7（8.2–9.1s）：3D 渲染 只有 31% 置信，次选 AI 生成视频
- 镜头 #8（9.1–10.9s）：3D 渲染 只有 45% 置信，次选 AI 生成视频
- 镜头 #9（10.9–11.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #10（11.6–12.7s）：3D 渲染 只有 42% 置信，次选 AI 生成视频
- 镜头 #11（12.7–13.5s）：3D 渲染 只有 45% 置信，次选 AI 生成视频
- 镜头 #12（13.5–14.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #13（14.5–15.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #14（15.4–16.3s）：代码/模板渲染 只有 31% 置信，次选 3D 渲染
- 镜头 #15（16.3–17.2s）：3D 渲染 只有 34% 置信，次选 AI 生成视频
- 镜头 #16（17.2–18.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #17（18.3–19.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #18（19.3–20.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #19（20.6–22.1s）：3D 渲染 只有 30% 置信，次选 AI 生成视频
- 镜头 #21（24.5–25.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #22（25.6–26.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #23（26.3–28.7s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #24（28.7–30.0s）：3D 渲染 只有 33% 置信，次选 AI 生成视频
- 声音没有 AI 听过：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「AI 视觉短片 / 主题混剪」。按下面的顺序做，每步要的细节在后面对应的小节里。另有 40% 的时长是「3D / 动画」，步骤里一起列了。

1. **写内容**：照分镜表的 25 个镜头逐镜写自己的画面
2. **补提示词**：这次没开看图，生成单元里的镜头描述是空的；先让 agent 看图补写
3. **AI 生成**：6 次生成（共 27 秒），每次连着出几个镜头。每个镜头给一张原片画面定构图（已擦掉字幕，在 `remake/refs/`），换进去的人、动物、商品各给一张参考图，提示词按镜头顺序写动作
4. **按模型改提示词**：每段的草稿已按 MiniMax H3 / H3 Max 的分镜、素材标签和声音字段排好；生成前对照它的提示词指南细化，也可以让 agent 按指南自动重写
5. **动效画面**：让 agent 出一版能改的工程，在它上面换文字和画面，不要从零写；第一版只是起点，和原片差在哪见「代码合成」
6. **剪辑**：按分镜表的顺序和时长剪，原片 25 个镜头、平均 1.3 秒一刀；1 处转场在「剪辑」
7. **字幕和花字**：花字 1 处；时间和样式在「剪辑包装层」
8. **音效**：18 处，按「声音」里的时间点从音效库找同类的放上
9. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### AI 生成

**分 6 次生成，共 27 秒**

> ⚠️ G1、G2、G3、G4、G5、G6 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1–#3 | 0.0–4.9s | 4.9s | 参考图 |
| G2 | #4–#7 | 4.9–9.1s | 生成 5s，剪到 4.2s | 参考图 |
| G3 | #8–#11 | 9.1–13.5s | 生成 5s，剪到 4.4s | 参考图 |
| G4 | #12、#13、#15、#16 | 13.5–15.4s、16.3–18.3s | 3.9s | 参考图 |
| G5 | #17–#19 | 18.3–22.1s | 3.8s | 参考图 |
| G6 | #21–#24 | 24.5–30.0s | 生成 6s，剪到 5.5s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声
- 包装层：生成镜头上的文字标注、花字属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（22 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #1 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_001_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot001.png` |
| #2 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_002_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot002.png` |
| #3 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_003_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot003.png` |
| #4 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_004_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot004.png` |
| #5 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_005_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot005.png` |
| #6 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_006_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot006.png` |
| #7 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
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
| #22 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_022_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot022.png` |
| #23 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_023_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot023.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |

- **#1 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中，镜头拉
- **#2 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面上部左侧，镜头摇/移
- **#3 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头推
- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面右侧，镜头推
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面左侧，镜头拉
- **#7 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头推
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#11 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头摇/移
- **#13 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面右侧，镜头拉
- **#15 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面右侧，镜头推
- **#16 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#17 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面左侧，镜头推
- **#18 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头拉
- **#19 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#21 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面右侧，镜头推
- **#22 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面左侧，镜头推
- **#23 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中，镜头拉
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头拉

</details>

<details><summary>G1 · 镜头 #1–#3 · 4.9s</summary>

- 参考图：原片镜头 #1、#2、#3 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:02.400, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:03.480, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #4–#7 · 4.2s</summary>

- 参考图：原片镜头 #4、#5、#6、#7 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.400, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.520, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:03.280, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #8–#11 · 4.4s</summary>

- 参考图：原片镜头 #8、#9、#10、#11 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.840, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.480, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:03.640, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #12、#13、#15、#16 · 3.9s</summary>

- 参考图：原片镜头 #12、#13、#15、#16 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.040, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.880, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.800, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #17–#19 · 3.8s</summary>

- 参考图：原片镜头 #17、#18、#19 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.000, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.240, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #21–#24 · 5.5s</summary>

- 参考图：原片镜头 #21、#22、#23、#24 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.040, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.800, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:04.160, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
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

- 段1：镜头 #14（15.4–16.3s）
- 段2：镜头 #20（22.1–24.5s）
- 段3：镜头 #25（30.0–33.0s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 文字动效：逐词/逐字 spring() 进场（位移+缩放+透明度），强调词加色块；字体、字号、行距按画面量
- 粒子/点云：Three.js 粒子系统（点按目标形状采样，形状间插值变形，加辉光后期），用 @remotion/three 逐帧渲染
- 界面/文档：HTML/CSS 按截图还原卡片和版式（圆角、阴影、字号），元素用 spring() 进场；真界面可直接录屏

粒子类镜头：每一镜粒子拼成什么形状、怎么动是复刻好坏的关键，章节牌、标注、数字等 HUD 文字用 HTML 层叠在上面，按下表逐镜做，不要所有镜头共用一个背景。

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #14 | 15.4–16.3s | 文字动效 | （待看图补：画面元素拼成什么、怎么动） | 拉远 6%/s，画面向下移 | 底 #09080d · #10151d #463f42 #232021 #44322b · 前景 #334251 #587482 #4f5d10 #c1bec1 | 抖音 / Q Apple / 141次/分 / 07:13 |
| #20 | 22.1–24.5s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 推近 5%/s，画面向左移，旋转 | 底 #020104 · #080c11 #132634 #131e29 #131419 · 前景 #1f3549 #636267 #9a989b #e2e6e9 | 抖音 / 抖音号: Apple / Q Apple / 0.40公里 |
| #25 | 30.0–33.0s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0b0f1b · #111322 #181d2f #292d3e #f5f4f9 · 前景 #fbfafc #5d5d68 #8a8a94 #c3c2c9 | 来抖音 发现更多创作者 / 抖音 / 抖音号: Apple |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #14 | 15.4–16.3s | #060505 | #503e3b，中心 (0.78, 0.48)，半径 0.28 | #434651 #313837 #597983 | 24 | 0.22 0.06 0.79 0.70 | 拉远 8%/s、顺时针转 3.3°/s、平移 (-0.5%, +9.7%)/s |
| scene_02 | #20 | 22.1–24.5s | #060505 | #2a3238，中心 (0.55, 0.46)，半径 0.24 | #213540 #182a2d #265977 | 18 | 0.12 0.07 0.61 0.94 | 推近 38%/s、逆时针转 3.6°/s、平移 (-0.6%, +4.5%)/s |
| scene_03 | #25 | 30.0–33.0s | #0d1019 | #797b81，中心 (0.41, 0.38)，半径 0.12 | #fbfcfc #9ea2a9 | 3 | 0.25 0.10 0.74 0.86 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #14 15.4–16.3s · 0 个</summary>

![#14 15.4–16.3s](shots/shot_014_strip.jpg)

- 背景 #09080d；其他主色 #10151d #463f42 #232021 #44322b；前景（画上去的那层）#334251 #587482 #4f5d10 #c1bec1
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#14 15.4–16.3s](shots/shot_014_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–36%，y 5%–20% · #091523 · [截图](shots/shot_014_st_01.jpg)
- S2. 整镜不动：横线 · x 43%–62%，y 5%–8% · #0b1927 · [截图](shots/shot_014_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 7%–11%，y 20%–24% · #0c1421 · [截图](shots/shot_014_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 0%–14%，y 36%–75% · #0f1921 · [截图](shots/shot_014_st_04.jpg)
- [截图 L1](shots/shot_014_ly_01.jpg) [截图 L2](shots/shot_014_ly_02.jpg) · 持续运动层：12% 的画面整镜都在动（x 31%–100%，y 16%–88%），如漂移的渐变、粒子流、辉光呼吸

</details>

<details class="ref"><summary>动效 #20 22.1–24.5s · 5 个</summary>

![#20 22.1–24.5s](shots/shot_020_strip.jpg)

- 背景 #020104；其他主色 #080c11 #132634 #131e29 #131419；前景（画上去的那层）#1f3549 #636267 #9a989b #e2e6e9
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#20 22.1–24.5s](shots/shot_020_elements.jpg)

- [截图 L1](shots/shot_020_ly_01.jpg) [截图 L2](shots/shot_020_ly_02.jpg) · 持续运动层：52% 的画面整镜都在动（x 0%–100%，y 4%–96%），如漂移的渐变、粒子流、辉光呼吸
1. 22.15–22.88s · 中（x 27%–89%，y 4%–80%） · 变化，向上展开（描线/生长/擦除），缓入缓出 · #122231 · 文字「26:39.26 / 536 / 4:34」 · [截图](shots/shot_020_el_01.jpg)
2. 22.28–23.08s · 下右（x 78%–96%，y 80%–96%） · 变化，向右移动，匀速 · #171d27 · 文字「抖音 / 抖音号: Apple / Q Apple」 · [截图](shots/shot_020_el_02.jpg)
3. 22.41–23.28s · 下左（x 11%–53%，y 44%–96%） · 变化，向左移动，缓入缓出 · #111f29 · 文字「26:39.26 / 536 / 4:34」 · [截图](shots/shot_020_el_03.jpg)
4. 22.88–23.28s · 中右（x 91%–100%，y 24%–48%） · 出现，向下移入，先快后慢 · #0f1724 · [截图](shots/shot_020_el_04.jpg)
5. 24.21–24.35s · 下（x 36%–42%，y 64%–76%） · 出现，瞬间 · #092843 · 文字「加快步伐 / 0.40公里」 · [截图](shots/shot_020_el_05.jpg)

</details>

<details class="ref"><summary>动效 #25 30.0–33.0s · 0 个</summary>

![#25 30.0–33.0s](shots/shot_025_strip.jpg)

- 背景 #0b0f1b；其他主色 #111322 #181d2f #292d3e #f5f4f9；前景（画上去的那层）#fbfafc #5d5d68 #8a8a94 #c3c2c9
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#25 30.0–33.0s](shots/shot_025_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #fcfafc · 文字「抖音号: Apple / 抖音搜索 / Apple」 · [截图](shots/shot_025_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 52%–61%，y 48%–55% · #81828e · 文字「Apple」 · [截图](shots/shot_025_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #74757e · 文字「来抖音 发现更多创作者」 · [截图](shots/shot_025_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：平均 1.3 秒一刀；转场 硬切×23、缩放转场×1

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 20.4–21.0s | #19 | 缩放转场，0.6 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:02.400 · 3D 渲染 + 代码/剪辑叠加（标题）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏冷
- 文字轨（标题/top）：抖音 / 小抖音
- 文字轨（标题/top）：抖音号: Apple
- 文字轨（标题/top）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 43%，AI 生成视频 20%，实拍 16%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#2 00:02.400–00:03.480 · 3D 渲染 + 代码/剪辑叠加（标题、图形贴片、花字）</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏左；运镜摇/移；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（标题/top）：抖音号: Apple
- 文字轨（标题/top）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 45%，AI 生成视频 18%，代码/模板渲染 16%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#3 00:03.480–00:04.920 · AI 生成视频 + 代码/剪辑叠加（标题、图形贴片、花字）</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（标题/top）：抖音 / 小抖音
- 文字轨（标题/top）：抖音号: Apple / 抖音号:Apple
- 文字轨（标题/top）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 30%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：39% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 1%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.31、用色 43 种、平坦块 8%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#4 00:04.920–00:06.320 · 3D 渲染 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧偏前方；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple
- 文字轨（文字/middle）：06:56

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 58%，代码/模板渲染 21%，AI 生成视频 8%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 22%、95% 像素仅用 29 种颜色、横竖直边 42%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#5 00:06.320–00:07.440 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、图形贴片）</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（字幕/bottom）：抖音号: Apple / 抖音号： Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，3D 渲染 30%，实拍 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.28、用色 67 种、平坦块 7%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#6 00:07.440–00:08.200 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；运镜拉；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：小抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，实拍 31%，3D 渲染 17%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：60% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 1%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.22、用色 40 种、平坦块 10%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#7 00:08.200–00:09.080 · 3D 渲染 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 31%，AI 生成视频 30%，实拍 25%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.42、用色 63 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#8 00:09.080–00:10.920 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple
- 文字轨（字幕/bottom）：小抖音 / 抖音

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 45%，AI 生成视频 19%，代码/模板渲染 16%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#9 00:10.920–00:11.560 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 41%，实拍 34%，3D 渲染 13%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：61% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 1%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.18、用色 44 种、平坦块 18%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#10 00:11.560–00:12.720 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注、图形贴片）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；硬光（明暗分界清楚）；色调偏冷
- 文字轨（字幕/bottom）：小抖音 / 抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 42%，AI 生成视频 20%，实拍 17%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#11 00:12.720–00:13.480 · 3D 渲染 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 45%，AI 生成视频 18%，代码/模板渲染 15%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#12 00:13.480–00:14.520 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，3D 渲染 27%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 50 种、平坦块 7%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#13 00:14.520–00:15.360 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，实拍 26%，3D 渲染 24%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 52 种、平坦块 7%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#14 00:15.360–00:16.320 · 代码/模板渲染</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号: Apple / 所示功能不具备医疗器械功能,仅用于健康生活目的。
- 文字轨（画面内容文字/bottom）：Q Apple
- 文字轨（画面内容文字/middle）：17:30.04 / 区间3 / 17:30.58

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 31%，3D 渲染 30%，AI 生成视频 18%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#15 00:16.320–00:17.240 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注、图形贴片）</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜推；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 34%，AI 生成视频 28%，实拍 23%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#16 00:17.240–00:18.320 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、图形贴片）</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧偏前方；硬光（明暗分界清楚）；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 小抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，3D 渲染 27%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.23、用色 59 种、平坦块 11%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#17 00:18.320–00:19.320 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；运镜推；主光画面左侧（侧光）；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，3D 渲染 24%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.64、用色 66 种、平坦块 7%

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#18 00:19.320–00:20.560 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple
- 文字轨（文字/bottom）：抖音

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 31%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.31、用色 75 种、平坦块 7%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#19 00:20.560–00:22.080 · 3D 渲染 + 代码/剪辑叠加（文字标注、图形贴片、花字）</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 30%，AI 生成视频 30%，实拍 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.27、用色 54 种、平坦块 10%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#20 00:22.080–00:24.520 · 代码/模板渲染</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/bottom）：抖音号: Apple
- 文字轨（画面内容文字/bottom）：Q Apple
- 文字轨（画面内容文字/middle）：26:39.26 / 536 / 4:34 / 153

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 76%，3D 渲染 16%，AI 生成视频 2%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（亮部平滑过渡只占 10%，每百个亮像素 14 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 29%、95% 像素仅用 11 种颜色、横竖直边 32%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#21 00:24.520–00:25.560 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜推；主光画面左侧偏前方；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，3D 渲染 28%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.45、用色 68 种、平坦块 7%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#22 00:25.560–00:26.320 · AI 生成视频 + 代码/剪辑叠加（文字标注、图形贴片）</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜推；主光画面左侧（侧光）；硬光（明暗分界清楚）；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（文字/bottom）：抖音号: Apple
- 文字轨（文字/bottom）：Q Apple

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，3D 渲染 28%，实拍 27%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.41、用色 55 种、平坦块 6%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#23 00:26.320–00:28.680 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、图形贴片）</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 广抖音
- 文字轨（字幕/bottom）：抖音号: Apple / 需要使用 iPhone 11 或后续机型 / Q Apple / 需要使用iPhone 11 或后续机型
- 文字轨（文字/bottom）：Q Apple
- 文字轨（字幕/middle）：偷懒当然舒服。 / 偷懒当然舒服。别让懒拖后腿。

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 44%，实拍 37%，3D 渲染 7%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：30% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 3%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 53 种、平坦块 9%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#24 00:28.680–00:30.000 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕、图形贴片）</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光画面左侧偏前方；中等柔度；色调偏冷
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: Apple / 需要使用 iPhone 11 或后续机型 / 需要使用iPhone 11 或后续机型
- 文字轨（文字/bottom）：Q Apple
- 文字轨（文字/middle）：WATCH

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 33%，AI 生成视频 29%，实拍 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#25 00:30.000–00:33.000 · 代码/模板渲染</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：来抖音 发现更多创作者
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/middle）：抖音号: Apple
- 文字轨（画面内容文字/middle）：抖音搜索 / Apple / Q

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 81%，AI 生成视频 9%，屏幕录制/截图 6%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 4%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 77%、95% 像素仅用 6 种颜色、横竖直边 30%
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
