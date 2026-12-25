# 这条视频是怎么做的：douyin_7716488672724538747.mp4

**怎么做的**：混合制作：AI 生成视频 82% + 代码/模板渲染 10% + 静态图 + 推拉动效 8%（其中 69% 时长实拍还是 AI 待确认：平台转码抹掉了噪声证据，需开 VLM 或让 agent 看图复核）

- 0:36 · 横屏 16:9 · 38 个镜头，平均 0.9 秒一个
- 判断可靠度 50%，依据：工具测量
- ⚠️ **画面还没经过看图模型**：实拍 / AI / 3D / 代码渲染只靠像素统计，平台转码后经常整体判错。先开 VLM 或让 agent 看图复核，再按这份报告去复刻
- ⚠️ 有 40 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | AI 生成视频 32 镜（82%）、代码/模板渲染 2 镜（10%）、静态图 + 推拉动效 4 镜（8%） | AI 分 8 次生成；录屏 / 代码做动效；一张图做静帧或推拉 |
| **后期包装** | 贴纸/动图 动态贴纸/GIF 4 处；可能的音效卡点（信号候选，待确认）：切镜 4 处、贴纸出现 3 处；常驻图层 2 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：动态贴纸/GIF 28.6–30.6s、动态贴纸/GIF 29.3–31.5s | 导出 `packaging/timeline.json` 对齐时间轴 |
| **声音配置** | 背景音乐（123 BPM、待确认）、音效 13 处 | 配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:00.8 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:01.7 · 0.9s | — | 平滑运镜 | AI 生成视频 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:02.5 · 1.6s | — | 固定 | AI 生成视频 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:04.2 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:04.5 · 1.0s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:05.5 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:05.8 · 0.4s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:06.2 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:06.5 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:07.0 · 0.4s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:07.4 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:08.5 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:09.5 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:10.3 · 0.6s | — | 平滑运镜 | 代码/模板渲染 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:10.8 · 0.8s | — | 固定（主体在动） | AI 生成视频 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:11.6 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:12.2 · 0.9s | — | 平滑运镜 | AI 生成视频 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:13.1 · 2.3s | — | 平滑运镜 | AI 生成视频 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:15.4 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:15.8 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:16.6 · 0.6s | — | 固定 | AI 生成视频 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:17.2 · 3.0s | — | 平滑运镜 | AI 生成视频 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:20.2 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:21.3 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:22.1 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:22.8 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:23.2 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 29 | ![#29](shots/shot_029_first.jpg) | 0:23.7 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 30 | ![#30](shots/shot_030_first.jpg) | 0:24.1 · 1.4s | — | 平滑运镜 | AI 生成视频 |
| 31 | ![#31](shots/shot_031_first.jpg) | 0:25.4 · 0.4s | — | 固定 | AI 生成视频 |
| 32 | ![#32](shots/shot_032_first.jpg) | 0:25.8 · 1.2s | — | 整图推拉/平移 | 静态图 + 推拉动效 |
| 33 | ![#33](shots/shot_033_first.jpg) | 0:27.0 · 1.5s | — | 固定 | AI 生成视频 |
| 34 | ![#34](shots/shot_034_first.jpg) | 0:28.5 · 0.7s | — | 手持晃动 | AI 生成视频 |
| 35 | ![#35](shots/shot_035_first.jpg) | 0:29.2 · 1.5s | — | 平滑运镜 | AI 生成视频 |
| 36 | ![#36](shots/shot_036_first.jpg) | 0:30.7 · 0.9s | — | 平滑运镜 | AI 生成视频 |
| 37 | ![#37](shots/shot_037_first.jpg) | 0:31.6 · 1.6s | — | 固定 | AI 生成视频 |
| 38 | ![#38](shots/shot_038_first.jpg) | 0:33.2 · 3.0s | — | 平滑运镜 | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）；人脸检测器在这些镜头看到脸（真人或角色）：#1、#6、#14、#23、#32、#36

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 贴纸/动图 动态贴纸/GIF 4 处
- 可能的音效卡点（信号候选，待确认）：切镜 4 处、贴纸出现 3 处
- 常驻图层 2 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：动态贴纸/GIF 28.6–30.6s、动态贴纸/GIF 29.3–31.5s

**贴纸 / 动图 / 画中画**

| 时间 | 类型 | 位置 | 动态 | 置信 | 截图 |
|---|---|---|---|---|---|
| 4.30–5.40s | 动态贴纸/GIF | x0% y82% 宽15% 高18% | 在动 | 中（跨切镜不变） | ![sticker_01](packaging/sticker_01.jpg) |
| 5.90–6.40s | 动态贴纸/GIF | x65% y55% 宽15% 高46% | 在动 | 中（跨切镜不变） | ![sticker_02](packaging/sticker_02.jpg) |
| 28.60–30.60s | 动态贴纸/GIF | x25% y36% 宽10% 高27% | 在动 | 中（跨切镜不变） | ![sticker_03](packaging/sticker_03.jpg) |
| 29.30–31.50s | 动态贴纸/GIF | x20% y82% 宽30% 高18% | 在动 | 中（跨切镜不变） | ![sticker_04](packaging/sticker_04.jpg) |

- 复刻：贴纸和动图去素材库找同款

## 声音

**配乐**

- 节奏：123 BPM；C major；片尾提前结束
- 来源：待确认
- 复刻：原曲倾向现成曲库配乐：按 BPM/情绪/调性在曲库检索同类曲，或用 AI 生成相近风格的免版权曲

**音效**（13 处）

<details class="ref"><summary>全部 13 处音效</summary>

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 2.60s | [试听](sfx/sfx_01.wav) | whoosh | — | 切镜 |
| 5.58s | [试听](sfx/sfx_02.wav) | pop | — | 切镜 |
| 5.97s | [试听](sfx/sfx_03.wav) | pop | 动态贴纸/GIF出现 | 动态贴纸/GIF出现 |
| 7.70s | [试听](sfx/sfx_04.wav) | pop | — | — |
| 13.19s | [试听](sfx/sfx_05.wav) | whoosh | — | 切镜 |
| 14.48s | [试听](sfx/sfx_06.wav) | pop | — | — |
| 17.61s | [试听](sfx/sfx_07.wav) | whoosh | — | — |
| 18.12s | [试听](sfx/sfx_08.wav) | ding | — | — |
| 22.84s | [试听](sfx/sfx_09.wav) | ding | — | 切镜 |
| 28.63s | [试听](sfx/sfx_10.wav) | pop | 动态贴纸/GIF出现 | 动态贴纸/GIF出现 |
| 29.22s | [试听](sfx/sfx_11.wav) | pop | 动态贴纸/GIF出现 | 动态贴纸/GIF出现 |
| 34.26s | [试听](sfx/sfx_12.wav) | ding | — | — |
| 34.47s | [试听](sfx/sfx_13.wav) | ding | — | — |

</details>

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -14.2 dBFS，峰值 0.0 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 3.0dB，镜头内 2.7dB）
- 速度也可能是 61.5/246.1 BPM；配乐占 36% 时长（0.0–31.95s）；段落变化点 4.5s, 31.5s；8% 的切点落在节拍上（随机约 11%）
- 配乐来源：待确认（现成曲库配乐 52%，AI 生成音乐 30%，现成知名歌曲 17%）
  - 音乐是给画面垫底的配乐：普通视频的配乐大概率来自现成曲库（先验）
  - 文件带 AIGC 隐式标识（整片声明含 AI 生成内容，音乐可能也在其中，弱证据）
  - 除了视频形式的先验和片尾形状这类弱证据，没有关于这段音乐本身的证据（没听出来源、没有平台音乐信息）：来源待确认，AI 生成的配乐在这里和曲库配乐分不开
  - 确认方法：在抖音/小红书原视频页面看音乐标签：显示歌名 → 现成曲目；显示「@作者创作的原声」→ 作者自己上传（MV 类多为 AI 歌）
  - 确认方法：用汽水音乐/QQ 音乐「听歌识曲」或 ACRCloud 识别：识别得到就是现成歌曲
- 音效来源：音效库/剪辑软件后期添加（音效库/剪辑软件后期添加 57%，AI 视频模型随画面生成（原生音频） 29%，实拍同期声 14%）

</details>

## 不确定点

- VLM 没有生效（未开 VLM；实拍/AI/3D 的区分只靠像素统计，可信度有限。能看图的 agent：运行 rea-video review 逐镜看图并 apply-review 并入；否则建议配置 VLM：设置 GEMINI_API_KEY 直接用 Gemini；用其他多模态模型（GPT-4o、豆包、Qwen-VL 等）时，设置 REA_VLM_BASE_URL、REA_VLM_API_KEY、REA_VLM_MODEL。配好后加 --vlm 重跑）：实拍 / AI / 3D 的区分只靠信号取证，建议配置多模态模型后加 --vlm 重跑，或由 agent 看图复核
- 镜头 #1（0.0–0.8s）：AI 生成视频 只有 50% 置信，次选 3D 渲染
- 镜头 #3（1.7–2.5s）：AI 生成视频 只有 49% 置信，次选 实拍
- 镜头 #4（2.5–4.2s）：AI 生成视频 只有 39% 置信，次选 实拍
- 镜头 #5（4.2–4.5s）：AI 生成视频 只有 46% 置信，次选 实拍
- 镜头 #6（4.5–5.5s）：静态图 + 推拉动效 只有 50% 置信，次选 AI 生成视频
- 镜头 #6（4.5–5.5s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #7（5.5–5.8s）：AI 生成视频 只有 35% 置信，次选 3D 渲染
- 镜头 #8（5.8–6.2s）：静态图 + 推拉动效 只有 54% 置信，次选 AI 生成视频
- 镜头 #8（5.8–6.2s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #9（6.2–6.5s）：AI 生成视频 只有 46% 置信，次选 3D 渲染
- 镜头 #10（6.5–7.0s）：AI 生成视频 只有 46% 置信，次选 3D 渲染
- 镜头 #11（7.0–7.4s）：静态图 + 推拉动效 只有 47% 置信，次选 AI 生成视频
- 镜头 #11（7.0–7.4s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #12（7.4–8.5s）：AI 生成视频 只有 42% 置信，次选 实拍
- 镜头 #13（8.5–9.5s）：AI 生成视频 只有 43% 置信，次选 实拍
- 镜头 #14（9.5–10.3s）：AI 生成视频 只有 50% 置信，次选 实拍
- 镜头 #15（10.3–10.8s）：代码/模板渲染 只有 34% 置信，次选 AI 生成视频
- 镜头 #16（10.8–11.6s）：AI 生成视频 只有 49% 置信，次选 3D 渲染
- 镜头 #17（11.6–12.2s）：AI 生成视频 只有 40% 置信，次选 实拍
- 镜头 #18（12.2–13.1s）：AI 生成视频 只有 41% 置信，次选 实拍
- 镜头 #19（13.1–15.4s）：AI 生成视频 只有 49% 置信，次选 实拍
- 镜头 #20（15.4–15.8s）：AI 生成视频 只有 46% 置信，次选 实拍
- 镜头 #21（15.8–16.6s）：AI 生成视频 只有 42% 置信，次选 实拍
- 镜头 #22（16.6–17.2s）：AI 生成视频 只有 40% 置信，次选 实拍
- 镜头 #24（20.2–21.3s）：AI 生成视频 只有 55% 置信，次选 3D 渲染
- 镜头 #25（21.3–22.1s）：AI 生成视频 只有 47% 置信，次选 实拍
- 镜头 #26（22.1–22.8s）：AI 生成视频 只有 47% 置信，次选 实拍
- 镜头 #27（22.8–23.2s）：AI 生成视频 只有 46% 置信，次选 3D 渲染
- 镜头 #28（23.2–23.7s）：AI 生成视频 只有 42% 置信，次选 实拍
- 镜头 #29（23.7–24.1s）：AI 生成视频 只有 42% 置信，次选 3D 渲染
- 镜头 #31（25.4–25.8s）：AI 生成视频 只有 49% 置信，次选 3D 渲染
- 镜头 #32（25.8–27.0s）：静态图 + 推拉动效 只有 55% 置信，次选 AI 生成视频
- 镜头 #32（25.8–27.0s）：照片/图片素材 是真实素材还是生成的，待确认
- 镜头 #33（27.0–28.5s）：AI 生成视频 只有 38% 置信，次选 代码/模板渲染
- 镜头 #35（29.2–30.7s）：AI 生成视频 只有 45% 置信，次选 实拍
- 镜头 #37（31.6–33.2s）：AI 生成视频 只有 40% 置信，次选 3D 渲染
- 镜头 #38（33.2–36.2s）：代码/模板渲染 只有 58% 置信，次选 AI 生成视频
- 声音没有 AI 听过：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（52%），确认方法见「声音」

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「卡点混剪」。按下面的顺序做，每步要的细节在后面对应的小节里。

1. **配乐**：找同速度、同情绪的曲子（来源待确认，约 123 BPM，C 大调）
2. **剪辑**：按分镜表的顺序和时长剪，原片 38 个镜头、平均 0.9 秒一刀；5 处转场在「剪辑」
3. **字幕和花字**：贴纸/动图 4 处；时间和样式在「剪辑包装层」
4. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### AI 生成

**分 8 次生成，共 30 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7、G8 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1–#4 | 0.0–4.2s | 生成 5s，剪到 4.2s | 参考图 |
| G2 | #5、#7、#9、#10 | 4.2–4.5s、5.5–5.8s、6.2–7.0s | 生成 4s，剪到 1.4s | 参考图 |
| G3 | #12–#14、#16 | 7.4–10.3s、10.8–11.6s | 3.7s | 参考图 |
| G4 | #17–#20 | 11.6–15.8s | 生成 5s，剪到 4.2s | 参考图 |
| G5 | #21–#24 | 15.8–21.3s | 生成 6s，剪到 5.5s | 参考图 |
| G6 | #25–#28 | 21.3–23.7s | 生成 4s，剪到 2.4s | 参考图 |
| G7 | #29–#31、#33 | 23.7–25.8s、27.0–28.5s | 3.6s | 参考图 |
| G8 | #34–#37 | 28.5–33.2s | 4.8s | 参考图 |

<details class="ref"><summary>这样分段的原因</summary>

- 分组：连着的镜头尽量放进同一次生成，单次 ≤10 秒、≤4 个镜头；段太长时优先在换场景处切开
- 输入：这个模型也能吃参考视频，这里用多张关键帧图：每个镜头给一张关键帧图定构图和外观，换进去的东西各给参考图
- 声音：模型可以同时生成动作音效和环境声
- 包装层：生成镜头上的贴纸属于后期包装，不写进提示词；原片参考上带着的已擦掉，生成后按「剪辑包装层」的时间轴叠回

</details>

<details><summary>先做的图（32 张）</summary>

要换人、换物或改成逐镜图生视频时，按下表准备每个镜头的首帧图：

| 镜头 | 用途 | 怎么做 | 参考图 | 存成 |
|---|---|---|---|---|
| #1 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_001_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot001.png` |
| #2 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_002_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot002.png` |
| #3 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_003_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot003.png` |
| #4 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_004_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot004.png` |
| #5 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_005_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot005.png` |
| #7 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
| #9 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #10 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_013_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot013.png` |
| #14 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_014_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot014.png` |
| #16 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_016_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot016.png` |
| #17 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_017_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot017.png` |
| #18 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_018_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot018.png` |
| #19 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_019_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot019.png` |
| #20 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_020_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot020.png` |
| #21 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_021_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot021.png` |
| #22 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_022_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot022.png` |
| #23 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_023_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot023.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |
| #25 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_025_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot025.png` |
| #26 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_026_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot026.png` |
| #27 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_027_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot027.png` |
| #28 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_028_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot028.png` |
| #29 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_029_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot029.png` |
| #30 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_030_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot030.png` |
| #31 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_031_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot031.png` |
| #33 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_033_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot033.png` |
| #34 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_034_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot034.png` |
| #35 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_035_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot035.png` |
| #36 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_036_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot036.png` |
| #37 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_037_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot037.png` |

- **#1 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧，镜头拉
- **#2 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧，镜头拉
- **#3 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面上部左侧，镜头拉
- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部左侧
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#7 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头拉
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部左侧，镜头推
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中，镜头推
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头拉
- **#13 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#14 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。大特写，主体在画面上部左侧，镜头推
- **#16 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#17 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#18 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部正中，镜头摇/移
- **#19 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头拉
- **#20 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#21 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面正中，镜头拉
- **#22 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#23 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面正中，镜头推
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。特写，主体在画面正中，镜头拉
- **#25 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中，镜头推
- **#26 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。近景，主体在画面上部正中，镜头推
- **#27 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头摇/移
- **#28 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#29 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头摇/移
- **#30 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#31 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧
- **#33 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#34 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。全景，主体在画面下部右侧，镜头推
- **#35 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面下部右侧，镜头推
- **#36 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。大特写，主体在画面正中
- **#37 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 16:9。中景，主体在画面上部右侧

</details>

<details><summary>G1 · 镜头 #1–#4 · 4.2s</summary>

- 参考图：原片镜头 #1、#2、#3、#4 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.833, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.666, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.533, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #5、#7、#9、#10 · 1.4s</summary>

- 参考图：原片镜头 #5、#7、#9、#10 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.333, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.600, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:00.967, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #12–#14、#16 · 3.7s</summary>

- 参考图：原片镜头 #12、#13、#14、#16 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.133, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.166, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.899, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #17–#20 · 4.2s</summary>

- 参考图：原片镜头 #17、#18、#19、#20 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.517, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.434, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:03.767, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #21–#24 · 5.5s</summary>

- 参考图：原片镜头 #21、#22、#23、#24 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.800, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.383, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:04.416, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #25–#28 · 2.4s</summary>

- 参考图：原片镜头 #25、#26、#27、#28 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.833, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.500, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.967, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #29–#31、#33 · 3.6s</summary>

- 参考图：原片镜头 #29、#30、#31、#33 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.333, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.733, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.100, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G8 · 镜头 #34–#37 · 4.8s</summary>

- 参考图：原片镜头 #34、#35、#36、#37 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 16:9; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.700, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.200, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:03.133, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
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

- 段1：镜头 #15（10.3–10.8s）
- 段2：镜头 #38（33.2–36.2s）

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
| #15 | 10.3–10.8s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 画面向下移 | 底 #060d0f · #0f171b #1c2225 #313233 #4b4c4c · 前景 #434746 #757574 #b5ada8 #902e28 | — |
| #38 | 33.2–36.2s | 界面/文档 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0b0f1b · #121423 #191d2e #2e303d #4f515c · 前景 #f6f4f7 #777680 #514f58 #a4a3ac | — |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #15 | 10.3–10.8s | #0a0d0e | #2d3f46，中心 (0.68, 0.56)，半径 0.26 | #4c4743 #7f7a75 #bdb6af | 102 | 0.03 0.15 0.99 0.96 | 平移 (-0.6%, +0.4%)/s、粒子各自漂动 |
| scene_02 | #38 | 33.2–36.2s | #0d1019 | #797b82，中心 (0.35, 0.50)，半径 0.09 | #f7f8f8 #a3a9af #635c63 | 59 | 0.26 0.12 0.71 0.90 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #15 10.3–10.8s · 1 个</summary>

![#15 10.3–10.8s](shots/shot_015_strip.jpg)

- 背景 #060d0f；其他主色 #0f171b #1c2225 #313233 #4b4c4c；前景（画上去的那层）#434746 #757574 #b5ada8 #902e28
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#15 10.3–10.8s](shots/shot_015_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 71%–95%，y 4%–32% · #072239 · [截图](shots/shot_015_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 33%–37%，y 14%–20% · #0c1e2b · [截图](shots/shot_015_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 38%–40%，y 20%–28% · #2a3134 · [截图](shots/shot_015_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 59%–62%，y 20%–28% · #242a2c · [截图](shots/shot_015_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 84%–96%，y 20%–36% · #2c4451 · [截图](shots/shot_015_st_05.jpg)
- S6. 整镜不动：图形/文字块 · x 27%–31%，y 26%–32% · #0f2533 · [截图](shots/shot_015_st_06.jpg)
- S7. 整镜不动：图形/文字块 · x 33%–67%，y 69%–92% · #222528 · [截图](shots/shot_015_st_07.jpg)
- S8. 整镜不动：图形/文字块 · x 81%–98%，y 86%–98% · #717274 · [截图](shots/shot_015_st_08.jpg)
- [截图 L1](shots/shot_015_ly_01.jpg) [截图 L2](shots/shot_015_ly_02.jpg) · 持续运动层：24% 的画面整镜都在动（x 0%–100%，y 0%–100%），如漂移的渐变、粒子流、辉光呼吸
1. 10.53–10.60s · 下左（x 24%–27%，y 84%–100%） · 消失，瞬间 · #1b1c1f · [截图](shots/shot_015_el_01.jpg)

</details>

<details class="ref"><summary>动效 #38 33.2–36.2s · 0 个</summary>

![#38 33.2–36.2s](shots/shot_038_strip.jpg)

- 背景 #0b0f1b；其他主色 #121423 #191d2e #2e303d #4f515c；前景（画上去的那层）#f6f4f7 #777680 #514f58 #a4a3ac
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#38 33.2–36.2s](shots/shot_038_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 24%–76%，y 8%–59% · #d9d7dc · [截图](shots/shot_038_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 46%–66%，y 47%–55% · #80828d · [截图](shots/shot_038_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 33%–67%，y 67%–75% · #74757e · [截图](shots/shot_038_st_03.jpg)
- 持续运动层：1% 的画面整镜都在动（x 42%–58%，y 80%–96%），如漂移的渐变、粒子流、辉光呼吸

</details>

### 本地重建

- #6 静态图 + 推拉动效 1.0s；#8 静态图 + 推拉动效 0.4s；#11 静态图 + 推拉动效 0.4s；#32 静态图 + 推拉动效 1.2s：一张图 + 测得的缩放/平移参数，ffmpeg 直接出

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：平均 0.9 秒一刀；转场 硬切×32、闪亮切×3、缩放转场×2

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 7.4–7.6s | #12 | 闪亮切，0.2 秒 |
| 11.0–11.7s | #17 | 缩放转场，0.8 秒 |
| 12.0–12.2s | #18 | 闪亮切，0.2 秒 |
| 16.6–16.9s | #22 | 缩放转场，0.3 秒 |
| 30.4–30.7s | #36 | 闪亮切，0.3 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:00.833 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 50%，3D 渲染 24%，数字人口播 10%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#2 00:00.833–00:01.667 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 73%，数字人口播 11%，3D 渲染 7%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.28、用色 90 种、平坦块 8%
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#3 00:01.667–00:02.533 · AI 生成视频</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏左；运镜拉；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 26%，数字人口播 10%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.21、用色 90 种、平坦块 12%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.04、逐像素不变比例 37%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#4 00:02.533–00:04.167 · AI 生成视频</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；主光画面左侧偏前方；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 39%，实拍 20%，3D 渲染 15%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.53、逐像素不变比例 24%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#5 00:04.167–00:04.500 · AI 生成视频 + 代码/剪辑叠加（图形贴片、动态贴纸/GIF）</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，实拍 30%，数字人口播 10%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.32、用色 79 种、平坦块 3%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.10、逐像素不变比例 36%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#6 00:04.500–00:05.533 · 静态图 + 推拉动效 + 代码/剪辑叠加（图形贴片、动态贴纸/GIF）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 镜头内动效节拍：5.00s

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 50%，AI 生成视频 37%，数字人口播 9%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 100%，残差 0.06px，无局部运动）→ 静态图推拉：缩放 +4.4%/s，平移 9px/s
  - 低照度画面：21% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 1%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.39、用色 102 种、平坦块 6%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#7 00:05.533–00:05.800 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，3D 渲染 33%，实拍 12%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 25%、95% 像素仅用 29 种颜色、横竖直边 11%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.28、逐像素不变比例 30%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#8 00:05.800–00:06.167 · 静态图 + 推拉动效 + 代码/剪辑叠加（图形贴片、动态贴纸/GIF）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 54%，AI 生成视频 34%，数字人口播 8%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 98%，残差 0.15px，无局部运动）→ 静态图推拉：缩放 +3.6%/s，平移 8px/s
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 39 种、平坦块 8%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 0.91、逐像素不变比例 53%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#9 00:06.167–00:06.533 · AI 生成视频 + 代码/剪辑叠加（图形贴片、动态贴纸/GIF）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜推；主光画面右侧（侧光）；硬光（明暗分界清楚）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，3D 渲染 19%，实拍 17%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#10 00:06.533–00:06.967 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，3D 渲染 19%，实拍 15%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#11 00:06.967–00:07.367 · 静态图 + 推拉动效 + 代码/剪辑叠加（图形贴片）</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 47%，AI 生成视频 39%，数字人口播 9%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 94%，残差 0.09px，无局部运动）→ 静态图推拉：缩放 +5.2%/s，平移 31px/s
  - 纹理呈照片/视频特征：噪声 σ=0.24、用色 81 种、平坦块 7%
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#12 00:07.367–00:08.500 · AI 生成视频</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 23%，3D 渲染 18%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.20、用色 44 种、平坦块 7%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.17、逐像素不变比例 33%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#13 00:08.500–00:09.533 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧（侧光）；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 43%，实拍 22%，3D 渲染 17%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 46 种、平坦块 6%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 0.99、逐像素不变比例 41%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#14 00:09.533–00:10.267 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：大特写；偏左；运镜推；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 33%，数字人口播 11%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：17% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 2%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.43、用色 92 种、平坦块 4%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 0.95、逐像素不变比例 42%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#15 00:10.267–00:10.833 · 代码/模板渲染</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 34%，AI 生成视频 34%，3D 渲染 14%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 19%，每百个亮像素 6 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 20%、95% 像素仅用 48 种颜色、横竖直边 16%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#16 00:10.833–00:11.633 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧（侧光）；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，3D 渲染 33%，数字人口播 9%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 22%、95% 像素仅用 18 种颜色、横竖直边 17%
  - 重复帧呈 25→30? 规律（7%，周期 5）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#17 00:11.633–00:12.150 · AI 生成视频</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏暖

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 41%，实拍 25%，3D 渲染 17%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.33、用色 44 种、平坦块 1%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 2.59、逐像素不变比例 5%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#18 00:12.150–00:13.067 · AI 生成视频</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜摇/移；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 41%，实拍 22%，3D 渲染 19%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.27、逐像素不变比例 37%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#19 00:13.067–00:15.400 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，实拍 17%，3D 渲染 16%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.20、用色 57 种、平坦块 9%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#20 00:15.400–00:15.800 · AI 生成视频</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，实拍 36%，数字人口播 11%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 101 种、平坦块 1%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 2.46、逐像素不变比例 7%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#21 00:15.800–00:16.600 · AI 生成视频</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜拉；主光画面左侧（侧光）；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 20%，3D 渲染 20%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.68、逐像素不变比例 23%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#22 00:16.600–00:17.183 · AI 生成视频</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 23%，3D 渲染 19%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.25、用色 49 种、平坦块 11%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.47、逐像素不变比例 24%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#23 00:17.183–00:20.217 · AI 生成视频</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 66%，实拍 11%，数字人口播 11%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.33、用色 93 种、平坦块 10%
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#24 00:20.217–00:21.283 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜拉；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 55%，3D 渲染 17%，数字人口播 10%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.30、用色 44 种、平坦块 5%
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#25 00:21.283–00:22.117 · AI 生成视频</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光画面右侧偏前方；硬光（明暗分界清楚）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 30%，数字人口播 10%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.41、用色 82 种、平坦块 3%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.75、逐像素不变比例 16%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#26 00:22.117–00:22.783 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜推；主光画面左侧偏前方；硬光（明暗分界清楚）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 25%，3D 渲染 11%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 71 种、平坦块 7%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 0.92、逐像素不变比例 44%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#27 00:22.783–00:23.250 · AI 生成视频</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜摇/移；主光画面右侧偏前方；无法判断；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 46%，3D 渲染 20%，实拍 16%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#28 00:23.250–00:23.717 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，实拍 28%，3D 渲染 12%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.41、用色 62 种、平坦块 2%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.69、逐像素不变比例 17%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#29 00:23.717–00:24.050 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_029](shots/shot_029.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 42%，3D 渲染 20%，实拍 19%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 0.97、逐像素不变比例 43%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#30 00:24.050–00:25.450 · AI 生成视频</summary>

![shot_030](shots/shot_030.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面左侧偏前方；中等柔度；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 63%，实拍 15%，数字人口播 11%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 88 种、平坦块 4%
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#31 00:25.450–00:25.817 · AI 生成视频</summary>

![shot_031](shots/shot_031.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧偏前方；中等柔度；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 49%，3D 渲染 24%，数字人口播 10%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#32 00:25.817–00:27.017 · 静态图 + 推拉动效 + 代码/剪辑叠加（图形贴片）</summary>

![shot_032](shots/shot_032.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：静态图 + 推拉动效 55%，AI 生成视频 34%，数字人口播 8%（deterministic）
- 静帧来源：unknown
- 素材来源：待确认；待确认是否真实：照片/图片素材
- 判断依据（工具测量，肉眼不一定看得出）：
  - 整帧按单一刚体变换运动（拟合内点 100%，残差 0.07px，无局部运动）→ 静态图推拉：缩放 +0.0%/s，平移 3px/s
  - 低照度画面：64% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 0%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.14、用色 23 种、平坦块 20%
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：静态图推拉：用一张图 + 测得的缩放/平移参数在本地 ffmpeg 精确复刻

</details>

<details class="ref"><summary>#33 00:27.017–00:28.483 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_033](shots/shot_033.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧（侧光）；硬光（明暗分界清楚）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，代码/模板渲染 28%，3D 渲染 21%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 25%，每百个亮像素 5 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 47%、95% 像素仅用 20 种颜色、横竖直边 25%
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#34 00:28.483–00:29.183 · AI 生成视频 + 代码/剪辑叠加（图形贴片、动态贴纸/GIF）</summary>

![shot_034](shots/shot_034.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 62%，实拍 13%，数字人口播 11%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.28、用色 76 种、平坦块 2%
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#35 00:29.183–00:30.683 · AI 生成视频 + 代码/剪辑叠加（动态贴纸/GIF）</summary>

![shot_035](shots/shot_035.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 45%，实拍 23%，3D 渲染 15%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.29、用色 57 种、平坦块 4%
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 时域噪声 1.10、逐像素不变比例 36%：存在传感器噪声，符合实拍
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#36 00:30.683–00:31.617 · AI 生成视频 + 代码/剪辑叠加（动态贴纸/GIF）</summary>

![shot_036](shots/shot_036.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：大特写；居中；色调中性

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 78%，数字人口播 12%，3D 渲染 3%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：65% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 0%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.16、用色 43 种、平坦块 24%
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#37 00:31.617–00:33.233 · AI 生成视频 + 代码/剪辑叠加（图形贴片）</summary>

![shot_037](shots/shot_037.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；主光画面右侧（侧光）；柔光（明暗过渡宽）；色调偏冷

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，3D 渲染 21%，代码/模板渲染 17%（deterministic）
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 原生 58fps 且几乎无重复帧：生成模型通常输出 24/30fps，高帧率原生素材多为手机/相机拍摄
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#38 00:33.233–00:36.183 · 代码/模板渲染</summary>

![shot_038](shots/shot_038.jpg)

**画面里看得到的**（可以对照截图核实）
- 没有看图描述（这次没开 VLM，也没有 agent 看图）

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 58%，AI 生成视频 28%，数字人口播 6%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 5%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 76%、95% 像素仅用 7 种颜色、横竖直边 28%
  - 平坦底色上有大量细小高频细节（小字号文字/界面），像截图或文档画面
  - 背景 99% 像素逐帧完全不变、只有局部元素在动：2D 合成/代码动效特征
  - 重复帧呈 24→30 规律（16%，周期 6）：原始素材为 24/25fps 后转码，常见于 AI 生成视频、3D/动画渲染或电影素材
  - 容器元数据包含生成式工具/AIGC 标识：AIGC 标识（属于 AI 生成合成内容）

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

### 元数据线索

- 编码器：`Lavf58.76.100`
- generator：AIGC 标识（属于 AI 生成合成内容）
- platform：Douyin/TikTok

### 说明

- 确定性取证对「是否在动、是否整图推拉、是否渲染纹理、是否 24→30 帧率转换」很可靠；对实拍 / AI / 3D 的区分要靠看图（看图模型或 AI 助手复核），最好再自己对照截图看一眼。
- 元数据经平台转码常被清除，缺失不代表没有。
- 完整数据在 `breakdown.json`；给模型读的拆片包从 `VIDEO.md` 开始。

---

由 [REA-VIDEO](https://github.com/JuneYaooo/rea-video) 生成 · https://github.com/JuneYaooo/rea-video
