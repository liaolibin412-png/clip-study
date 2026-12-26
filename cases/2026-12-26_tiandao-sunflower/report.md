# 这条视频是怎么做的：douyin_7690134312708082979.mp4

**怎么做的**：混合制作：实拍还是 AI 待确认 55% + 3D 渲染 31% + 代码/模板渲染 14%

- 0:22 · 横屏 4:3 · 28 个镜头，平均 0.8 秒一个
- 判断可靠度 48%，依据：工具测量
- ⚠️ **画面还没经过看图模型**：实拍 / AI / 3D / 代码渲染只靠像素统计，平台转码后经常整体判错。先开 VLM 或让 agent 看图复核，再按这份报告去复刻
- ⚠️ 有 27 处拿不准，见「不确定点」

![storyboard](storyboard.jpg)

# 第一部分 · 拆解：这条视频的结构

## 制作链路速览

| 环节 | 本片实际构成 | 复刻要点 |
|---|---|---|
| **底层画面** | AI 生成视频 14 镜（46%），待确认、3D 渲染 10 镜（31%）、代码/模板渲染 2 镜（14%）、实拍 2 镜（8%），待确认；含真实素材 2 镜（8%） | 分 1 个场景拍；AI 分 7 次生成；录屏 / 代码做动效 |
| **后期包装** | 花字 4 处（字号大、倾斜、橙色字、多色/渐变、棕色字、弹出入场）：「家园利店」、「头屏干内面」、「牙料」、「制载杂置米线15」；文字标注 33 处（其中 1 个跟着物体移动）：「抖音」、「抖音号: laym1478 」、「Q田导」、「Q田导」、「抖音」、「抖音号: laym1478」等；可能的音效卡点（信号候选，待确认）：文字标注出现 17 处、切镜 3 处、花字出现 1 处；常驻图层 3 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–19.6s（2 段）、文字标注「抖音号: laym1478 」 0.0–19.6s（3 段）、文字标注「Q田导」 5.0–12.1s（2 段） | 导出 `packaging/overlays.ass` 对齐时间轴 |
| **声音配置** | 背景音乐（178 BPM、待确认）、音效 22 处 | 配乐：按节奏和情绪找同类曲；音效：按时间点从音效库加 |

## 内容与结构

- 这次没有分析整片内容（要开 AI 看图）；字幕原文见「剪辑包装层」

- 这次没有整理出叙事线（每个镜头在讲什么，要开 AI 看图）；可以先看分镜表的「画面」列

## 分镜表

| # | 截图 | 时间 | 画面 | 运镜 | 制作方式 |
|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 1.4s | — | 平滑运镜 | AI 生成视频 |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:01.4 · 1.0s | — | 平滑运镜 | 3D 渲染 |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:02.4 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:02.8 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:03.6 · 0.8s | — | 平滑运镜 | 3D 渲染 |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:04.4 · 1.1s | — | 平滑运镜 | AI 生成视频 |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:05.5 · 0.6s | — | 平滑运镜 | 3D 渲染 |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:06.1 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:06.8 · 1.2s | — | 平滑运镜 | AI 生成视频 |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:08.0 · 0.7s | — | 平滑运镜 | AI 生成视频 |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:08.6 · 0.4s | — | 平滑运镜 | AI 生成视频 |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:09.0 · 0.6s | — | 平滑运镜 | 3D 渲染 |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:09.6 · 0.8s | — | 平滑运镜 | AI 生成视频 |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:10.3 · 0.3s | — | 平滑运镜 | AI 生成视频 |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:10.6 · 1.0s | — | 平滑运镜 | 3D 渲染 |
| 16 | ![#16](shots/shot_016_first.jpg) | 0:11.6 · 1.1s | — | 平滑运镜 | 实拍 |
| 17 | ![#17](shots/shot_017_first.jpg) | 0:12.7 · 0.4s | — | 平滑运镜 | 3D 渲染 |
| 18 | ![#18](shots/shot_018_first.jpg) | 0:13.2 · 0.5s | — | 平滑运镜 | AI 生成视频 |
| 19 | ![#19](shots/shot_019_first.jpg) | 0:13.6 · 0.3s | — | 平滑运镜 | 代码/模板渲染 |
| 20 | ![#20](shots/shot_020_first.jpg) | 0:13.9 · 0.6s | — | 平滑运镜 | 3D 渲染 |
| 21 | ![#21](shots/shot_021_first.jpg) | 0:14.5 · 0.6s | — | 平滑运镜 | AI 生成视频 |
| 22 | ![#22](shots/shot_022_first.jpg) | 0:15.1 · 1.0s | — | 平滑运镜 | AI 生成视频 |
| 23 | ![#23](shots/shot_023_first.jpg) | 0:16.1 · 0.8s | — | 平滑运镜 | 实拍 |
| 24 | ![#24](shots/shot_024_first.jpg) | 0:16.9 · 0.9s | — | 平滑运镜 | AI 生成视频 |
| 25 | ![#25](shots/shot_025_first.jpg) | 0:17.8 · 0.5s | — | 平滑运镜 | 3D 渲染 |
| 26 | ![#26](shots/shot_026_first.jpg) | 0:18.3 · 0.4s | — | 平滑运镜 | 3D 渲染 |
| 27 | ![#27](shots/shot_027_first.jpg) | 0:18.7 · 1.2s | — | 平滑运镜 | 3D 渲染 |
| 28 | ![#28](shots/shot_028_first.jpg) | 0:19.9 · 3.0s | — | 固定（主体在动） | 代码/模板渲染 |

## 角色、场景与道具

- 这次没有整理出角色（要开 AI 看图）；人脸检测器在这些镜头看到脸（真人或角色）：#18、#21

## 拍法与打光

- 取景：景别 中景 57%、特写 43%；主体是画面清晰区域（没有人脸，景别为估算）
- 机位：移动机位（稳定器/手持平移） 100%；常见运镜 摇/移
- 打光：侧前方主光 + 补光（标准布光）。主光 画面右侧偏前方，与主体同高；光比 约 1.6:1（相差 0.7 档）；柔光（明暗过渡宽）；色温偏冷（日光/冷白 LED）；背景略虚
- 调色：自然（接近原色）；饱和度正常、对比正常、黑位抬高（发灰的暗部）、整体中性

<details class="ref"><summary>逐项测量与看图结果（5 项）</summary>

| 维度 | 项目 | 结论 | 来源 |
|---|---|---|---|
| 取景 | 景别 | 中景 | 测量 |
| 机位 | 拍摄方式 | 移动机位（稳定器/手持平移） | 测量 |
| 打光 | 软硬 | 柔光（明暗过渡宽） | 测量 |
| 打光 | 色温 | 偏冷（日光/冷白 LED） | 测量 |
| 调色 | 调色风格 | 自然（接近原色） | 测量 |

- 说明：光比、软硬、色温、景别由主体像素测得（有人脸用人脸，没有用画面清晰区域，后者是估算）；平台转码会压暗部，软硬和补光偏保守；机位角度、光源种类、眼神光、轮廓光以看图结果为准。测量和看图不一致时两者都列出。

</details>

## 剪辑包装层（字幕 / 花字 / 贴纸 / 音效卡点）

- 花字 4 处（字号大、倾斜、橙色字、多色/渐变、棕色字、弹出入场）：「家园利店」、「头屏干内面」、「牙料」、「制载杂置米线15」
- 文字标注 33 处（其中 1 个跟着物体移动）：「抖音」、「抖音号: laym1478 」、「Q田导」、「Q田导」、「抖音」、「抖音号: laym1478」等
- 可能的音效卡点（信号候选，待确认）：文字标注出现 17 处、切镜 3 处、花字出现 1 处
- 常驻图层 3 个（跨切镜不变，复刻时整段叠一次，不进逐镜生成）：文字标注「抖音」 0.0–19.6s（2 段）、文字标注「抖音号: laym1478 」 0.0–19.6s（3 段）、文字标注「Q田导」 5.0–12.1s（2 段）

<details class="ref"><summary>文字时间轴（37 条）</summary>

| 时间 | 类型 | 文字 | 样式 | 入场 / 出场 | 音效 |
|---|---|---|---|---|---|
| 0.00–5.00s | 文字标注 | 抖音 | 白字、字高 6.2%（约 45px） | 直接消失 | — |
| 0.00–4.60s | 文字标注 | 抖音号: laym1478 ⏎ Q田导 | 黑字、白描边、字高 3.7%（约 26px） | 直接消失 | — |
| 0.00–1.50s | 文字标注 | Q田导 | 黑字、白描边、粗体、字高 4.2%（约 30px） | 滑出 | — |
| 3.50–3.60s | 文字标注 | Q田导 | 黑字、白描边、字高 4.2%（约 30px） | 直接出现 / 直接消失 | ding |
| 5.00–19.60s | 文字标注 | 抖音 | 白字、字高 6.0%（约 43px） | 直接出现 / 淡出 | ding |
| 5.00–15.60s | 文字标注 | 抖音号: laym1478 | 灰字、关键词白色高亮、字高 3.6%（约 26px） | 直接出现 / 滑出（中途有弹跳/变色） | — |
| 5.00–9.10s | 文字标注 | Q田导 | 灰字、白描边、字高 4.7%（约 34px） | 直接出现 / 直接消失 | — |
| 8.00–8.10s | 花字 | 家园利店 | 黑字、字高 19.7%（约 142px） | 直接出现 / 直接消失 | whoosh |
| 8.00–8.10s | 花字 | 头屏干内面 | 橙字、红描边、渐变、字高 10.8%（约 78px） | 直接出现 / 直接消失 | — |
| 8.00–8.10s | 花字 | 牙料 | 棕字、字高 13.1%（约 94px） | 直接出现 / 直接消失 | — |
| 8.30–8.60s | 文字标注 | 杂连面 ⏎ 牛肉面 ⏎ 肥肠面 | 棕字、字高 1.8%（约 13px） | 弹出 / 直接消失 | ding |
| 8.40–8.60s | 文字标注 | 啤牛肉面 | 棕字、灰描边、字高 6.8%（约 49px） | 淡入 / 直接消失 | — |
| 8.40–8.60s | 文字标注 | 15 | 灰字、字高 1.7%（约 12px） | 直接消失 | — |
| 8.40–8.60s | 文字标注 | 泡椒牛杂面20 25 | 棕字、字高 2.4%（约 17px） | 弹出 / 直接消失 | — |
| 8.40–8.60s | 文字标注 | 泡椒鸡杂面15 18 | 棕字、粗体、字高 1.8%（约 13px） | 直接消失 | — |
| 8.40–8.60s | 文字标注 | 色米线 | 棕字、字高 4.0%（约 29px） | 滑入 / 直接消失 | — |
| 8.40–8.60s | 花字 | 制载杂置米线15 | 棕字、粗体、字高 1.9%（约 14px） | 弹出 / 直接消失 | — |
| 8.50–8.60s | 文字标注 | 13 | 棕字、字高 1.2%（约 9px） | 直接出现 / 直接消失 | whoosh |
| 9.50–9.60s | 文字标注 | 抖音号: laym1478 ⏎ Q田导 | 黑字、白描边、字高 4.6%（约 33px） | 直接出现 / 直接消失 | whoosh |
| 10.00–12.10s | 文字标注·跟随物体 | Q田导 | 黑字、白描边、字高 4.7%（约 34px） | 直接消失 | whoosh |
| 12.50–12.60s | 文字标注 | 抖音号: laym1478 ⏎ Q田导 | 灰字、字高 4.4%（约 32px） | 直接出现 / 直接消失 | ding |
| 13.00–13.60s | 文字标注 | Q田导 | 黑字、字高 4.7%（约 34px） | 弹出 / 直接消失 | ding |
| 14.00–14.10s | 文字标注 | 抖音号: laym1478 ⏎ Q田导 | 黑字、白描边、字高 4.7%（约 34px） | 直接出现 / 直接消失 | whoosh |
| 14.50–14.70s | 文字标注 | 火锅·江景火锅花 | 白字、黄描边、粗体、字高 6.9%（约 50px） | 直接出现 / 淡出 | ding |
| 14.50–14.70s | 文字标注 | 长红之！ | 黄字、灰描边、粗体、字高 6.4%（约 46px） | 直接出现 / 直接消失 | — |
| 14.50–15.60s | 文字标注 | Q田导 | 灰字、白描边、字高 4.7%（约 34px） | 直接出现 / 直接消失 | — |
| 15.00–15.10s | 文字标注 | 小江眉大锅花 ⏎ 红之 | 蓝字、蓝描边、粗体、字高 6.5%（约 47px） | 直接出现 / 直接消失 | ding |
| 16.00–19.60s | 文字标注 | 抖音号: laym1478 | 黑字、字高 4.2%（约 30px） | 直接出现 / 直接消失（中途有弹跳/变色） | pop |
| 16.40–16.60s | 文字标注 | 号线 | 灰字、关键词灰色高亮、字高 3.5%（约 25px） | 直接出现 / 直接消失 | pop |
| 16.40–16.60s | 文字标注 | 大剧院 | 灰字、关键词灰色高亮、字高 4.3%（约 31px） | 直接出现 / 直接消失 | — |
| 16.40–16.60s | 文字标注 | 出入口 | 白字、字高 3.3%（约 24px） | 直接出现 / 直接消失 | — |
| 16.40–16.60s | 文字标注 | Line | 灰字、字高 2.1%（约 15px） | 直接出现 / 直接消失 | — |
| 16.40–16.60s | 文字标注 | Entrance | 灰字、关键词灰色高亮、字高 1.9%（约 14px） | 直接出现 / 直接消失 | — |
| 16.40–16.60s | 文字标注 | Grand Theater | 灰字、关键词灰色高亮、字高 2.1%（约 15px） | 直接出现 / 直接消失 | — |
| 17.00–18.10s | 文字标注 | Q田导 | 黑字、白描边、字高 4.7%（约 34px） | 弹出 | — |
| 18.00–18.10s | 文字标注 | 小 | 白字、字高 7.2%（约 52px） | 直接出现 / 直接消失 | ding |
| 19.50–19.60s | 文字标注 | Q田导 | 黑字、白描边、字高 4.9%（约 35px） | 直接出现 / 直接消失 | whoosh、pop、ding |

</details>

- 复刻：带样式的字幕/花字版本在 `packaging/overlays.ass`

## 声音

**配乐**

- 节奏：178 BPM；A minor；片尾提前结束
- 来源：待确认
- 复刻：原曲倾向现成曲库配乐：按 BPM/情绪/调性在曲库检索同类曲，或用 AI 生成相近风格的免版权曲

**音效**（22 处）

<details class="ref"><summary>全部 22 处音效</summary>

| 时间 | 试听 | 类型 | 描述 | 对应画面 |
|---|---|---|---|---|
| 3.62s | [试听](sfx/sfx_01.wav) | ding | 文字标注「Q田导」出现 | 文字标注「Q田导」出现 |
| 4.96s | [试听](sfx/sfx_02.wav) | ding | 文字标注「抖音」出现 | 文字标注「抖音」出现 |
| 6.28s | [试听](sfx/sfx_03.wav) | ding | — | 切镜 |
| 7.96s | [试听](sfx/sfx_04.wav) | whoosh | 花字「家园利店」出现 | 花字「家园利店」出现 |
| 8.29s | [试听](sfx/sfx_05.wav) | ding | 文字标注「杂连面 牛肉面 肥肠面」出现 | 文字标注「杂连面 牛肉面 肥肠面」出现 |
| 8.63s | [试听](sfx/sfx_06.wav) | whoosh | 文字标注「13」出现 | 文字标注「13」出现 |
| 9.62s | [试听](sfx/sfx_07.wav) | whoosh | 文字标注「抖音号: laym1478 Q田」出现 | 文字标注「抖音号: laym1478 Q田」出现 |
| 9.93s | [试听](sfx/sfx_08.wav) | whoosh | 文字标注「Q田导」出现 | 文字标注「Q田导」出现 |
| 12.53s | [试听](sfx/sfx_09.wav) | ding | 文字标注「抖音号: laym1478 Q田」出现 | 文字标注「抖音号: laym1478 Q田」出现 |
| 12.96s | [试听](sfx/sfx_10.wav) | ding | — | 文字标注「Q田导」出现 |
| 14.07s | [试听](sfx/sfx_11.wav) | whoosh | 文字标注「抖音号: laym1478 Q田」出现 | 文字标注「抖音号: laym1478 Q田」出现 |
| 14.29s | [试听](sfx/sfx_12.wav) | ding | — | 切镜 |
| 14.63s | [试听](sfx/sfx_13.wav) | ding | 文字标注「火锅·江景火锅花」出现 | 文字标注「火锅·江景火锅花」出现 |
| 15.13s | [试听](sfx/sfx_14.wav) | ding | 文字标注「小江眉大锅花 红之」出现 | 文字标注「小江眉大锅花 红之」出现 |
| 15.96s | [试听](sfx/sfx_15.wav) | pop | 文字标注「抖音号: laym1478」出现 | 文字标注「抖音号: laym1478」出现 |
| 16.28s | [试听](sfx/sfx_16.wav) | pop | — | 文字标注「号线」出现 |
| 18.12s | [试听](sfx/sfx_17.wav) | ding | 文字标注「小」出现 | 文字标注「小」出现 |
| 18.29s | [试听](sfx/sfx_18.wav) | ding | — | 切镜 |
| 19.42s | [试听](sfx/sfx_19.wav) | whoosh | — | 文字标注「Q田导」出现 |
| 19.56s | [试听](sfx/sfx_20.wav) | pop | — | 文字标注「Q田导」出现 |
| 19.63s | [试听](sfx/sfx_21.wav) | ding | — | 文字标注「Q田导」出现 |
| 21.13s | [试听](sfx/sfx_22.wav) | ding | — | — |

</details>

- 复刻：到剪辑软件的音效库找同类音效，按时间点放

<details class="ref"><summary>声音的测量和判断依据</summary>

![audio](audio.png)

- 响度 -16.1 dBFS，峰值 -4.8 dBFS
- 声音跨切点连续，是后期整体铺的（切点处背景声变化 4.6dB，镜头内 50.8dB）
- 速度也可能是 89.1/356.4 BPM；配乐占 46% 时长（0.0–11.98s）；段落变化点 18.0s；30% 的切点落在节拍上（随机约 20%）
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
- 镜头 #1（0.0–1.4s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #2（1.4–2.4s）：3D 渲染 只有 34% 置信，次选 AI 生成视频
- 镜头 #3（2.4–2.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #4（2.8–3.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #5（3.6–4.4s）：3D 渲染 只有 46% 置信，次选 AI 生成视频
- 镜头 #6（4.4–5.5s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #7（5.5–6.1s）：3D 渲染 只有 48% 置信，次选 AI 生成视频
- 镜头 #8（6.1–6.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #9（6.8–8.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #10（8.0–8.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #11（8.6–9.0s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #13（9.6–10.3s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #14（10.3–10.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #16（11.6–12.7s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #17（12.7–13.2s）：3D 渲染 只有 58% 置信，次选 代码/模板渲染
- 镜头 #18（13.2–13.6s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #19（13.6–13.9s）：代码/模板渲染 只有 45% 置信，次选 3D 渲染
- 镜头 #21（14.5–15.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #22（15.1–16.1s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #23（16.1–16.9s）：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 镜头 #24（16.9–17.8s）：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 镜头 #25（17.8–18.3s）：3D 渲染 只有 31% 置信，次选 AI 生成视频
- 镜头 #26（18.3–18.7s）：3D 渲染 只有 48% 置信，次选 AI 生成视频
- 镜头 #27（18.7–19.9s）：3D 渲染 只有 37% 置信，次选 AI 生成视频
- 声音没有 AI 听过：人声是真人还是 TTS 是按波形推断的；音效是从混音里按突然变响的点找的，人声的爆破音、配乐的鼓点也可能被算进去。可以在「声音」里试听分轨和每处音效核对
- 背景音乐来源待确认：更像现成曲库配乐（60%），确认方法见「声音」

# 第二部分 · 复刻方案

按 **MiniMax H3 / H3 Max** 排：单次 ≤15 秒，一次可出多个镜头，能吃参考视频（3 段，总长 ≤15 秒），参考图 ≤9 张，首尾帧，能直接出声。想用别的模型直接说，分段、时长和提示词会按那个模型重排。

## 自己复刻：按这个顺序做

复刻的是做法和节奏，不是照抄画面：保留每一段在讲什么，换成自己的内容和素材。

这条属于「卡点混剪」。按下面的顺序做，每步要的细节在后面对应的小节里。

1. **配乐**：找同速度、同情绪的曲子（来源待确认，约 178 BPM，A 小调）
2. **备素材**：画面里的真实素材（实拍视频素材）要拿到原文件，清单见「要准备的素材」
3. **剪辑**：按分镜表的顺序和时长剪，原片 28 个镜头、平均 0.8 秒一刀；5 处转场在「剪辑」
4. **字幕和花字**：花字 4 处；时间和样式在「剪辑包装层」
5. **拼回对照**：做好的镜头交给 agent 拼回原时间线（没做的先用原片占位），出一条和原片并排的对比片

### 拍摄

同一场景的镜头集中拍完再换场景；场景内先拍大景别再拍特写，不用重新布光。每条前后多留约 1s 余量。

**S1**：镜头 #16、#23（成片 1.88s）
- 布光：侧前方主光 + 补光（标准布光），主光画面右侧偏前方，偏冷（日光/冷白 LED）
- 机位 中景 · 移动机位（稳定器/手持平移） · 摇/移：镜头 #16，成片 1.08s，建议拍 3.1s
- 机位 特写 · 移动机位（稳定器/手持平移） · 摇/移：镜头 #23，成片 0.8s，建议拍 2.8s

器材（按测得的光线推的）：
- 主光：LED + 柔光箱从桌面一侧 45° 斜上方打
- 另一侧白卡/反光板补光
- 可选：后方加一盏轮廓灯勾边

### AI 生成

**分 7 次生成，共 18 秒**

> ⚠️ G1、G2、G3、G4、G5、G6、G7 的提示词是工具草稿，已按 MiniMax H3 / H3 Max 的格式排好。生成前对照它的写法和同类优质提示词核对、改好，放进 `remake/prompts.json`；写好后让 agent 再检查一遍格式。

- **生成方式**：关键帧参考，一次出多个镜头

| 段 | 镜头 | 时间 | 时长 | 要准备 |
|---|---|---|---|---|
| G1 | #1–#4 | 0.0–3.6s | 3.6s | 参考图 |
| G2 | #5–#8 | 3.6–6.8s | 生成 4s，剪到 3.2s | 参考图 |
| G3 | #9–#11 | 6.8–9.0s | 生成 4s，剪到 2.2s | 参考图 |
| G4 | #12–#15 | 9.0–11.6s | 生成 4s，剪到 2.6s | 参考图 |
| G5 | #17、#18、#20、#21 | 12.7–13.6s、13.9–15.1s | 生成 4s，剪到 2.1s | 参考图 |
| G6 | #22 | 15.1–16.1s | 生成 4s，剪到 1.0s | 参考图 |
| G7 | #24–#27 | 16.9–19.9s | 生成 4s，剪到 3.0s | 参考图 |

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
| #7 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_007_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot007.png` |
| #8 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_008_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot008.png` |
| #9 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_009_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot009.png` |
| #10 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_010_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot010.png` |
| #11 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_011_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot011.png` |
| #12 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_012_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot012.png` |
| #13 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_013_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot013.png` |
| #14 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_014_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot014.png` |
| #15 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_015_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot015.png` |
| #17 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_017_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot017.png` |
| #18 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_018_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot018.png` |
| #20 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_020_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot020.png` |
| #21 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_021_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot021.png` |
| #22 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_022_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot022.png` |
| #24 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_024_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot024.png` |
| #25 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_025_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot025.png` |
| #26 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_026_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot026.png` |
| #27 | 首帧图 | 文生图（或垫原片首帧做构图参考图生图） | `shots/shot_027_first.jpg`（原片首帧：构图与画风对照） | `remake/redrawn/shot027.png` |

- **#1 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面下部正中，镜头摇/移
- **#2 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面上部左侧，镜头推
- **#3 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面上部左侧，镜头拉
- **#4 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面上部左侧，镜头摇/移
- **#5 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面上部左侧，镜头推
- **#6 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面上部右侧，镜头推
- **#7 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面下部正中，镜头推
- **#8 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面正中，镜头摇/移
- **#9 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面下部右侧，镜头摇/移
- **#10 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面右侧，镜头摇/移
- **#11 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面下部右侧，镜头摇/移
- **#12 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面下部右侧，镜头拉
- **#13 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。中景，主体在画面下部右侧，镜头摇/移
- **#14 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面右侧，镜头摇/移
- **#15 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面下部右侧，镜头摇/移
- **#17 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面下部右侧，镜头推
- **#18 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。特写，主体在画面正中，镜头拉
- **#20 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。全景，主体在画面下部右侧，镜头摇/移
- **#21 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。特写，主体在画面正中，镜头摇/移
- **#22 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面左侧，镜头摇/移
- **#24 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。近景，主体在画面左侧，镜头摇/移
- **#25 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。特写，主体在画面下部正中，镜头拉
- **#26 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。特写，主体在画面下部正中，镜头拉
- **#27 首帧图（文生图（或垫原片首帧做构图参考图生图））**
  - 图片提示词：横屏 4:3。特写，主体在画面正中

</details>

<details><summary>G1 · 镜头 #1–#4 · 3.6s</summary>

- 参考图：原片镜头 #1、#2、#3、#4 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.360, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:02.360, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.840, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G2 · 镜头 #5–#8 · 3.2s</summary>

- 参考图：原片镜头 #5、#6、#7、#8 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.800, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.880, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:02.480, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G3 · 镜头 #9–#11 · 2.2s</summary>

- 参考图：原片镜头 #9、#10、#11 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:01.160, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.840, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G4 · 镜头 #12–#15 · 2.6s</summary>

- 参考图：原片镜头 #12、#13、#14、#15 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.560, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.320, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.600, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G5 · 镜头 #17、#18、#20、#21 · 2.1s</summary>

- 参考图：原片镜头 #17、#18、#20、#21 的画面（擦掉字幕）

- 这几镜在成片里被插入画面隔开：连着生成，剪辑时把插入画面放回去

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.440, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:00.920, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.480, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G6 · 镜头 #22 · 1.0s</summary>

- 参考图：原片镜头 #22 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
overall_soundscape: Only the natural sounds of the actions on screen.
non_diegetic_music: N/A
```

</details>

<details><summary>G7 · 镜头 #24–#27 · 3.0s</summary>

- 参考图：原片镜头 #24、#25、#26、#27 的画面（擦掉字幕）

提示词草稿（已按 MiniMax H3 / H3 Max 的格式排好，生成前核对后写进 remake/prompts.json）：

```text
integrated_multimodal_description: Generate the shots below in order in one go, hard cuts between them; each shot takes composition, size and camera from its source frame image. Horizontal 4:3; night / low-light ambient, no dedicated fill, soft light, cool tones, background clearly blurred.
[Shot 1] (no description: write one in the image review) (composition: <Picture 1>)
[Shot 2] At 00:00.920, the camera cuts to: (no description: write one in the image review) (composition: <Picture 2>)
[Shot 3] At 00:01.440, the camera cuts to: (no description: write one in the image review) (composition: <Picture 3>)
[Shot 4] At 00:01.800, the camera cuts to: (no description: write one in the image review) (composition: <Picture 4>)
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

- 段1：镜头 #19（13.6–13.9s）
- 段2：镜头 #28（19.9–22.9s）

复刻资产（都在报告目录里，复刻时和下面的数据一起交给写代码的人或 LLM）：
- `shots/shot_XXX_first.jpg` / `_last.jpg`：每镜首尾帧原分辨率，对版式、字号、留白
- `shots/shot_XXX_strip.jpg`：约每 0.5 秒一张的关键帧条，看动画过程
- `shots/shot_XXX_elements.jpg` 和 `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`：每个元素停稳后的原分辨率截图，编号对应动效时间轴；图形照着重画，图标、Logo、插画这类画不出来的可以直接抠图用
- `packaging/overlays.ass`、`packaging/timeline.json`：文字的时间、位置、颜色

画面做法（按工具测得的画面类型）：
- 粒子/点云：Three.js 粒子系统（点按目标形状采样，形状间插值变形，加辉光后期），用 @remotion/three 逐帧渲染
- 渐变/色块：CSS 线性/径向渐变，或几个大圆加 filter: blur() 慢速漂移；毛玻璃卡片用 backdrop-filter

粒子类镜头：每一镜粒子拼成什么形状、怎么动是复刻好坏的关键，章节牌、标注、数字等 HUD 文字用 HTML 层叠在上面，按下表逐镜做，不要所有镜头共用一个背景。

| 镜头 | 时间 | 做法 | 画面 | 运镜 | 主色 | 画面文字 |
|---|---|---|---|---|---|---|
| #19 | 13.6–13.9s | 粒子/点云 | （待看图补：画面元素拼成什么、怎么动） | 推近 10%/s，画面向左移，旋转 | 底 #06050a · #2a3c4e #131419 #282f3a #1e2026 · 前景 #7f6c53 #5b4b3b #a28f6f | Q田导 / CHONG QING |
| #28 | 19.9–22.9s | 渐变/色块 | （待看图补：画面元素拼成什么、怎么动） | 固定机位，画面内元素在动 | 底 #0b0f1b · #151525 #1c1e31 #363945 #62616a · 前景 #fdfbfe #4e4e57 #83828a #bfbcbe | 来抖音 发现更多创作者 / 抖音 / 抖音号: laym1478 |

**画面场景**（镜头内画上去的东西整体换了位置或形状就算新场景。`frames/` 里每个场景有首 / 中 / 尾原尺寸帧，`scene_XX_layer.png` 是中间帧画上去的那一层（背景和文字已去掉，透明度按突出程度），`frames/points/scene_XX.json` 是从这一层取的采样点，每行 `x y r g b a`，x、y 是 0–1 坐标；按这些摆粒子、描线或重画图形，不用照文字描述去猜形状。`frames/scenes.json` 的 `track` 是这一层的重心和散开程度随时间的变化）

| 场景 | 镜头 | 时间 | 底色 | 背景光 | 前景颜色 | 块数 | 范围 (x0 y0 x1 y1) | 运动 |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #19 | 13.6–13.9s | #15151a | #5e5c51，中心 (0.35, 0.16)，半径 0.20 | #7d6e52 #988a65 #584f3f | 24 | 0.35 0.04 0.53 0.62 | — |
| scene_02 | #28 | 19.9–22.9s | #0d1019 | #73757b，中心 (0.35, 0.63)，半径 0.09 | #fbfbfc #b3b4b3 #5c5754 | 6 | 0.25 0.34 0.74 0.68 | 基本不动 |

逐镜动效时间轴（工具测量：位置是占画面宽高的百分比，颜色是元素稳定后的取色；配合关键帧条看）

<details class="ref"><summary>动效 #19 13.6–13.9s · 1 个</summary>

![#19 13.6–13.9s](shots/shot_019_strip.jpg)

- 背景 #06050a；其他主色 #2a3c4e #131419 #282f3a #1e2026；前景（画上去的那层）#7f6c53 #5b4b3b #a28f6f
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#19 13.6–13.9s](shots/shot_019_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 0%–38%，y 0%–54% · #2c4053 · [截图](shots/shot_019_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 42%–51%，y 0%–12% · #767163 · [截图](shots/shot_019_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 53%–100%，y 0%–35% · #293c4d · [截图](shots/shot_019_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 82%–99%，y 90%–99% · #787878 · 文字「抖音号： laym1478 / Q田导」 · [截图](shots/shot_019_st_04.jpg)
- [截图 L1](shots/shot_019_ly_01.jpg) [截图 L2](shots/shot_019_ly_02.jpg) · 持续运动层：6% 的画面整镜都在动（x 36%–93%，y 6%–91%），如漂移的渐变、粒子流、辉光呼吸
1. 13.71–13.84s · 上（x 33%–58%，y 0%–46%） · 变化，向左移动，瞬间 · #48413a · 文字「CHONG QING」 · [截图](shots/shot_019_el_01.jpg)

</details>

<details class="ref"><summary>动效 #28 19.9–22.9s（闪亮切入：切进来时整幅画面先变亮，0.0s 内回落） · 0 个</summary>

![#28 19.9–22.9s（闪亮切入：切进来时整幅画面先变亮，0.0s 内回落）](shots/shot_028_strip.jpg)

- 背景 #0b0f1b；其他主色 #151525 #1c1e31 #363945 #62616a；前景（画上去的那层）#fdfbfe #4e4e57 #83828a #bfbcbe
元素截图（编号对应下面的动效；L 是持续运动层的镜头中段和结尾，S 是整镜不动的元素），原分辨率单张在 `shots/` 里：

![#28 19.9–22.9s（闪亮切入：切进来时整幅画面先变亮，0.0s 内回落）](shots/shot_028_elements.jpg)

- S1. 整镜不动：图形/文字块 · x 39%–60%，y 15%–48% · #232439 · [截图](shots/shot_028_st_01.jpg)
- S2. 整镜不动：图形/文字块 · x 39%–61%，y 50%–55% · #6a6b78 · 文字「抖音号: laym1478」 · [截图](shots/shot_028_st_02.jpg)
- S3. 整镜不动：图形/文字块 · x 24%–76%，y 57%–69% · #fffdff · 文字「抖音搜索 / 田导」 · [截图](shots/shot_028_st_03.jpg)
- S4. 整镜不动：图形/文字块 · x 53%–60%，y 60%–66% · #898a92 · 文字「田导」 · [截图](shots/shot_028_st_04.jpg)
- S5. 整镜不动：图形/文字块 · x 33%–67%，y 75%–81% · #72737b · 文字「来抖音 发现更多创作者」 · [截图](shots/shot_028_st_05.jpg)

</details>

### 剪辑

- 按「分镜表」的顺序和时长剪
- 节奏：每分钟 70.8 刀，实拍镜头平均 0.94s；机位/场景 2 个；同机位跳切 0 处、推近切 0 处；插入画面（截图/录屏/卡片/素材）占 92%；转场 模糊转场×3、硬切×22、闪亮切×1、划像×1

**转场**

| 时间 | 进入镜头 | 转场 |
|---|---|---|
| 1.4–1.4s | #2 | 模糊转场 |
| 9.0–9.1s | #12 | 划像，向左，0.1 秒 |
| 12.7–12.8s | #17 | 模糊转场，几帧 |
| 16.9–16.9s | #24 | 模糊转场 |
| 19.8–19.9s | #28 | 闪亮切，0.1 秒 |

## 附录

### 逐镜取证

每个镜头分两块：画面里看得到的，和工具推断的制作方式（附判断依据）；最后是复刻提示词。默认折叠，点开看。

<details class="ref"><summary>#1 00:00.000–00:01.360 · AI 生成视频 + 代码/剪辑叠加（标题）</summary>

![shot_001](shots/shot_001.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；居中；运镜摇/移；主光画面左侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（标题/top）：抖音 / 抖音号: laym1478
- 文字轨（标题/top）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 47%，实拍 39%，3D 渲染 5%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 114 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#2 00:01.360–00:02.360 · 3D 渲染 + 代码/剪辑叠加（标题）</summary>

![shot_002](shots/shot_002.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏左；运镜推；主光画面右侧（侧光）；中等柔度；色调偏冷
- 文字轨（标题/top）：抖音 / 抖音号：laym1478 / 抖音号: laym1478
- 文字轨（标题/top）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 34%，AI 生成视频 28%，实拍 23%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#3 00:02.360–00:02.840 · AI 生成视频 + 代码/剪辑叠加（标题）</summary>

![shot_003](shots/shot_003.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏左；运镜拉；主光画面左侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（标题/top）：小抖音
- 文字轨（标题/top）：抖音号: laym1478 / Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 31%，3D 渲染 20%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 78 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#4 00:02.840–00:03.640 · AI 生成视频 + 代码/剪辑叠加（标题）</summary>

![shot_004](shots/shot_004.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；中等柔度；色调中性
- 文字轨（标题/top）：抖音 / 抖音号: laym1478
- 文字轨（标题/top）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 40%，实拍 33%，3D 渲染 15%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 88 种、平坦块 11%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#5 00:03.640–00:04.440 · 3D 渲染 + 代码/剪辑叠加（标题）</summary>

![shot_005](shots/shot_005.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏左；运镜推；主光画面左侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（标题/top）：抖音 / 抖音号: laym1478
- 文字轨（标题/top）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 46%，AI 生成视频 17%，代码/模板渲染 17%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 23%、95% 像素仅用 34 种颜色、横竖直边 20%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#6 00:04.440–00:05.520 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、标题）</summary>

![shot_006](shots/shot_006.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜推；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导
- 文字轨（标题/top）：抖音 / 抖音号: laym1478
- 文字轨（标题/top）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，3D 渲染 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.28、用色 63 种、平坦块 8%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#7 00:05.520–00:06.120 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_007](shots/shot_007.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜推；主光画面右侧偏前方；中等柔度；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 48%，AI 生成视频 19%，实拍 16%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#8 00:06.120–00:06.800 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_008](shots/shot_008.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；居中；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 38%，实拍 31%，3D 渲染 19%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 80 种、平坦块 3%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#9 00:06.800–00:07.960 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_009](shots/shot_009.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜摇/移；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478 / 小抖音 / 抖音号:laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 34%，实拍 28%，3D 渲染 24%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.24、用色 98 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#10 00:07.960–00:08.640 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注、花字）</summary>

![shot_010](shots/shot_010.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜摇/移；主光画面右侧偏前方；硬光（明暗分界清楚）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478 / 制载杂置米线15 / 牛肉米线
- 文字轨（文字/bottom）：Q田导
- 文字轨（字幕/bottom）：泡椒鸡杂面15 18 / 色米线
- 文字轨（文字/middle）：头屏干内面

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 32%，3D 渲染 28%，实拍 27%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.59、用色 64 种、平坦块 9%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#11 00:08.640–00:09.000 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_011](shots/shot_011.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜摇/移；主光画面右侧（侧光）；硬光（明暗分界清楚）；色调偏暖
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号： laym1478 / Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 33%，实拍 28%，3D 渲染 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.19、用色 60 种、平坦块 9%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#12 00:09.000–00:09.560 · 3D 渲染 + 代码/剪辑叠加（文字标注）</summary>

![shot_012](shots/shot_012.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜拉；主光画面右侧（侧光）；硬光（明暗分界清楚）；色调中性
- 画面里物体上的字（不是后期字幕）：抖音、抖音号: laym1478
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 65%，代码/模板渲染 23%，AI 生成视频 4%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 32%、95% 像素仅用 35 种颜色、横竖直边 42%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#13 00:09.560–00:10.320 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕、图形贴片）</summary>

![shot_013](shots/shot_013.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：中景；偏右；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: laym1478 / Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 30%，3D 渲染 30%，实拍 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.71、用色 49 种、平坦块 10%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#14 00:10.320–00:10.600 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_014](shots/shot_014.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏右；运镜摇/移；主光画面右侧偏前方；柔光（明暗过渡宽）；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 31%，3D 渲染 29%，实拍 26%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.36、用色 57 种、平坦块 11%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#15 00:10.600–00:11.640 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_015](shots/shot_015.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜摇/移；主光画面右侧（侧光）；中等柔度；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 64%，代码/模板渲染 16%，AI 生成视频 8%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 42%、95% 像素仅用 25 种颜色、横竖直边 30%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#16 00:11.640–00:12.720 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_016](shots/shot_016.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：中景；移动机位（稳定器/手持平移）；侧前方主光 + 补光（标准布光）；主光画面右侧偏前方；光比约 1.6:1（相差 0.7 档）；柔光（明暗过渡宽）
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 54%，AI 生成视频 34%，3D 渲染 3%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.96、用色 125 种、平坦块 1%
  - 时域噪声 2.07、逐像素不变比例 6%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#17 00:12.720–00:13.160 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_017](shots/shot_017.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜推；主光画面右侧（侧光）；中等柔度；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 58%，代码/模板渲染 20%，AI 生成视频 9%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 21%、95% 像素仅用 17 种颜色、横竖直边 43%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#18 00:13.160–00:13.640 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_018](shots/shot_018.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜拉；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 33%，实拍 28%，3D 渲染 25%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 低照度画面：19% 的区域接近全黑但带颗粒（不是纯色底），亮部平坦块只有 11%、且有人脸：平坦块/少色是暗部被压缩造成的，不按渲染特征算
  - 纹理呈照片/视频特征：噪声 σ=0.19、用色 43 种、平坦块 15%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#19 00:13.640–00:13.920 · 代码/模板渲染</summary>

![shot_019](shots/shot_019.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：抖音 / 抖音号： laym1478
- 文字轨（画面内容文字/bottom）：Q田导
- 文字轨（画面内容文字/middle）：CHONG QING
- 文字轨（画面内容文字/middle）：压重

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 45%，3D 渲染 32%，AI 生成视频 9%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 暗底上的亮部几乎全是细碎亮点/细线（去掉平滑背景后，亮部平滑过渡只占 26%，每百个亮像素 6 个亮峰）：粒子/点云/线框类图形，不是有明暗过渡的实拍、3D 表面或 AI 画面
  - 纹理呈渲染特征：平坦色块 45%、95% 像素仅用 26 种颜色、横竖直边 17%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：代码渲染：让编程能力强的模型（如 Claude Opus 5.5 及以上、Gemini 4 系列）按节奏表、关键帧和版式写代码重建，可以参考 HyperFrames、Remotion 这类 HTML 视频框架；100% 可控，不需要视频模型

</details>

<details class="ref"><summary>#20 00:13.920–00:14.480 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_020](shots/shot_020.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：全景；偏右；运镜摇/移；主光画面右侧（侧光）；中等柔度；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 60%，代码/模板渲染 15%，AI 生成视频 10%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈渲染特征：平坦色块 51%、95% 像素仅用 46 种颜色、横竖直边 27%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#21 00:14.480–00:15.080 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_021](shots/shot_021.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜摇/移；色调偏冷
- 文字轨（文字/bottom）：长红之！
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导
- 文字轨（字幕/middle）：火锅·江景火锅花 / 小江眉大锅花 / 红之

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 37%，实拍 31%，3D 渲染 18%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.26、用色 71 种、平坦块 5%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#22 00:15.080–00:16.080 · AI 生成视频 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_022](shots/shot_022.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；运镜摇/移；主光画面左侧（侧光）；柔光（明暗过渡宽）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: laym1478 / Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 35%，实拍 29%，3D 渲染 23%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.49、用色 74 种、平坦块 0%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#23 00:16.080–00:16.880 · 实拍 + 代码/剪辑叠加（字幕、文字标注）；引入真实素材（实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认））</summary>

![shot_023](shots/shot_023.jpg)

**画面里看得到的**（可以对照截图核实）
- 拍法/打光：特写；移动机位（稳定器/手持平移）；正面柔光（平光）；主光正面（光从镜头方向来，主体两侧亮度接近）；光比约 1.0:1（相差 0.0 档）；柔光（几乎没有明暗分界）
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导
- 文字轨（字幕/middle）：号线 / 大剧院 / 出入口 / Line

**工具推断的制作方式**（是推断，不是看到的）
- 推断：实拍 54%，AI 生成视频 28%，3D 渲染 8%（deterministic）
- ⚠️ 待确认：实拍还是 AI 待看图确认：还没有看图模型（VLM 或能看图的 agent）看过画面，帧率、噪声和设备信息都能被插帧、转码、手机导出改掉
- 素材来源：用户真实素材（是不是实拍、自己拍的还是影视片段，都要看图确认）：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=1.10、用色 120 种、平坦块 0%
  - 时域噪声 1.32、逐像素不变比例 30%：存在传感器噪声，符合实拍

- 复刻：原片为实拍：按拍摄方案（景别/机位/打光）重新拍摄；也可以改用 AI 生成；需要用户提供真实素材：实拍视频素材（是不是实拍、自己拍的还是影视片段，都要看图确认）（整个画面）

</details>

<details class="ref"><summary>#24 00:16.880–00:17.800 · AI 生成视频 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_024](shots/shot_024.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：近景；偏左；运镜摇/移；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（明暗过渡宽）；色调偏冷
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：AI 生成视频 39%，实拍 32%，3D 渲染 17%（deterministic）
- ⚠️ 待确认：实拍 / 定格还是 AI 待确认：没有 AIGC 标识；24fps 源痕迹在 AI、定格动画、电影机拍摄里都会出现
- 素材来源：AI 生成
- 判断依据（工具测量，肉眼不一定看得出）：
  - 纹理呈照片/视频特征：噪声 σ=0.35、用色 88 种、平坦块 2%
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：原片为 AI 生成：用视频模型重做；和哪些镜头一起生成、喂什么（参考原片、关键帧或首尾帧）按所选模型排，见复刻方案的生成单元

</details>

<details class="ref"><summary>#25 00:17.800–00:18.320 · 3D 渲染 + 代码/剪辑叠加（字幕）</summary>

![shot_025](shots/shot_025.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜拉；主光画面右侧偏前方；柔光（明暗过渡宽）；色调偏冷
- 文字轨（字幕/bottom）：小 / 抖音
- 文字轨（字幕/bottom）：抖音号: laym1478 / Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 31%，AI 生成视频 30%，实拍 24%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#26 00:18.320–00:18.680 · 3D 渲染 + 代码/剪辑叠加（字幕、文字标注）</summary>

![shot_026](shots/shot_026.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；运镜拉；主光画面右侧偏前方；中等柔度；色调中性
- 文字轨（字幕/bottom）：抖音 / 抖音号: laym1478
- 文字轨（文字/bottom）：Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 48%，AI 生成视频 19%，实拍 16%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#27 00:18.680–00:19.880 · 3D 渲染 + 代码/剪辑叠加（文字标注、字幕）</summary>

![shot_027](shots/shot_027.jpg)

**画面里看得到的**（可以对照截图核实）
- 构图/光影：特写；居中；主光正面（光从镜头方向来，主体两侧亮度接近）；柔光（几乎没有明暗分界）；色调中性
- 文字轨（文字/bottom）：抖音
- 文字轨（字幕/bottom）：抖音号: laym1478 / Q田导

**工具推断的制作方式**（是推断，不是看到的）
- 推断：3D 渲染 37%，AI 生成视频 26%，实拍 22%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 经过平台二次转码（Douyin/TikTok），传感器噪声被压没了：噪声类证据失效，实拍还是 AI 主要看帧率和画面内容

- 复刻：3D 渲染：可以用视频模型近似（见复刻方案的生成单元）；需要精确多角度时走 3D 建模 + Blender 渲染

</details>

<details class="ref"><summary>#28 00:19.880–00:22.880 · 代码/模板渲染</summary>

![shot_028](shots/shot_028.jpg)

**画面里看得到的**（可以对照截图核实）
- 文字轨（画面内容文字/bottom）：来抖音 发现更多创作者
- 文字轨（画面内容文字/bottom）：抖音
- 文字轨（画面内容文字/middle）：抖音号: laym1478
- 文字轨（画面内容文字/middle）：抖音搜索 / 田导 / Q

**工具推断的制作方式**（是推断，不是看到的）
- 推断：代码/模板渲染 81%，AI 生成视频 10%，屏幕录制/截图 5%（deterministic）
- 素材来源：制作方渲染
- 判断依据（工具测量，肉眼不一定看得出）：
  - 画面由平滑彩色渐变构成、几乎没有材质纹理（细纹理像素 4%；实拍、AI 和 3D 渲染的布料/皮肤/噪点都会留下纹理）：代码绘制的矢量/渐变图形
  - 纹理呈渲染特征：平坦色块 81%、95% 像素仅用 7 种颜色、横竖直边 31%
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
