# 新视频标准处理流程（INTAKE）

> 每次拿到新参考视频，按这 5 步走，产出直接落进 `cases/`，保证可复用、可回查。

## 1. 下载 / 准备原片

**抖音分享短链**（无需 cookie，已实测）：
```bash
python clip-study/tools/dy_share_download.py "https://v.douyin.com/xxxxxx/"
```
- 脚本解析 `iesdouyin.com/share/video/<id>/` 的 `window._ROUTER_DATA` → `play_addr.url_list`，
  输出作者、文案、点赞/收藏/分享数和 `samples/douyin_<id>.mp4`。
- 其他站点可用 `yt-dlp`（本机已装最新版 2026.12.12）；抖音直连 `yt-dlp` 需要 `s_v_web_id` 签名 cookie，
  浏览器运行中会锁住 Cookies 文件，所以优先用上面的分享页脚本。
- 用户直接给本地 mp4 时，跳过此步，记下绝对路径。

## 2. 逐镜头逆向拆解

```bash
cd "<WORKSPACE>/rea-video-test/rea-video-main"
"<WORKSPACE>/rea-video-venv/Scripts/python.exe" -u -m rea_video -v decompose \
  "<原片绝对路径>" -o "<WORKSPACE>/rea-video-test/out_<slug>" \
  --no-vlm --no-stems --no-asr --no-speakers --no-moments --workers 2 --lang zh \
  > "<WORKSPACE>/rea-video-test/decompose_<slug>.log" 2>&1
```

### 本机已修的两个 `rea-video` bug（仅改了测试目录源码）
| 文件 | 问题 | 修法 |
|---|---|---|
| `rea_video/audio.py` `_median_filter` | `axis=1` 分支转置后仍用 `chunk=600`，长片一次申请 815MiB 触发 `ArrayMemoryError` | 改 `min(chunk, 64)` |
| `rea_video/stems.py` `cut_sfx` | `subprocess.run(capture_output=True)` 高并发打满 Windows 线程上限 | 改 `DEVNULL` + `--workers 2` |

⚠️ 若仍遇 OCR `bad allocation`，加 `--no-ocr` 补跑。
⚠️ 4 分多钟长片约需 14 分钟，建议后台运行并看 `progress.json`；不要因为等待超时误判为中断。

## 3. 看图复核（不可跳过）

```bash
# 生成复核任务与答案模板
python -m rea_video review "<WORKSPACE>/rea-video-test/out_<slug>"
python -m rea_video summary "<WORKSPACE>/rea-video-test/out_<slug>/breakdown.json"
```
- 先看 `storyboard.jpg`，再抽查原尺寸镜头（`shots/shot_XXX_first.jpg`）。
- **真看图再填 `review_answers.json`**，然后 `python -m rea_video apply-review <out_dir> --by "研数(看图复核)"`。
- 没做全量复核就如实写「抽样看图 / 未全量并入」，不要编造结论。
- 若遇到快速卡点片，另做独立 OpenCV 帧差 + 节拍网格搜索（见 `patterns/beat-grid.md`）。

## 4. 一键归档 + 双写 + 推送（自动学习管道）

先写好 `cases/<case_id>/notes.md`（它是什么、工具实测、人工看图结论、可学、别学/避坑），然后只跑一条命令：

```bash
python clip-study/tools/auto_learn.py \
  --out-dir "<WORKSPACE>/rea-video-test/out_<slug>" \
  --case-id "YYYY-MM-DD_<slug>" \
  --title "<作者+标题>" --source "<原片绝对路径>" \
  --status "<拆解与复核状态>" --reviewed-by "<复核方式>" \
  --notes "cases/YYYY-MM-DD_<slug>/notes.md"
```

它会自动完成四件事，**用户无需参与**：
1. `archive_case.py` 脱敏生成 `facts.json` 并复制 `VIDEO.md` / `report.html` / `report.md` / `storyboard.jpg` /
   `sfx_check.md` / **已填写**的 `review_answers.json`（空模板不复制）；
2. 把 `notes.md` 脱敏后**双写到 `autoclip` 运行时知识库**
   `F:\workbuddy\2026-10-29-15-40-59\demo\kb\拉片笔记_<slug>_<日期>.md`
   （生效源，不覆盖外部 AI 已写的同名文件；换机时需改 `tools/auto_learn.py` 的 `KB_DIR`）；
3. 用 `maintain.py index-row` 从 `facts.json` 生成表格行，局部插入 `INDEX.md`（不手写数字）；
4. `git commit && git push` 同步到公开 GitHub 仓库。

## 5. 规律沉淀（按需）

- 只有**跨 2 条以上案例复现**的新规律才在 `patterns/` 新增一条，写明实测来源、适用边界、落地模块与优先级；
- 若涉及剪辑参数/审计阈值变化，必须同步写到运行时知识库（生效源），仅写公开档案不生效；
- 跑 `python clip-study/tools/maintain.py status` 体检，确认无缺失。

## 命名约定
- 案例目录：`YYYY-MM-DD_<slug>`，`slug` 用简短英文标识（如 `shanxi-arch`、`xinjiang-86cuts`）。
- 原片：`samples/douyin_<aweme_id>.mp4` 或 `samples/<slug>.mp4`。
- 拆解输出：`rea-video-test/out_<slug>`。

### ⚠️ 抖音成片统计前置核查：平台片尾卡

分享链下载的**成片**，时间轴末段可能自带抖音自动生成的「关注引导片尾卡」（黑底 + 圆形头像 + 「抖音搜索」+「来抖音 发现更多创作者」，实测约 3.0s）。

做均镜长 / 节奏曲线 / 最长镜等统计前**必须先看图确认最后一镜**：
若属平台卡，**整镜剔除后再算**，否则会凭空多出一个超长收尾镜，把曲线结论带偏。
实例：`cases/2026-12-25_annual-bgm`（44 镜→内容 43 镜，最长镜 3.00s→0.96s）。

> **预警信号（2026-12-26 补）**：两次独立观测（`2026-12-25_annual-bgm` 末镜 22.08–25.08、`2026-12-25_three-openings` 末镜 96.10–99.10）**四次观测末镜均 ≈ exactly 3.00s**。
> 故：**末镜时长恰好 ≈ 3.00s 时优先怀疑平台片尾卡**，看图确认后剔除再统计。
> 验证进度：已连续 **4 例命中且 0 误报**（annual-bgm 3.00 / three-openings 3.00 / jianghu-mashup 2.95 / apple-watch-ad 3.00），前四例均经看图逐字确认为平台卡。
> 最新进度（2026-12-29）：已累计 **25 次触发**；**25/25 全部经看图逐字确认为平台卡、0 误报**（含 acepro3-hk 3.003s，曾因网关 429 待补，后已补齐确认；`2026-12-25_chongqing-77` 末镜 227.06–230.02 = 2.960s、`2026-12-25_free-soul` 末镜漏并 3.233s、`2026-12-26_chongqing-night` 末镜 46.533–49.533 = 3.000s、`2026-12-26_footsteps-journey` 末镜 26.833–29.783 = 2.950s、`2026-12-27_travel-template` 末镜 74.983–77.933 = 2.950s、`2026-12-27_chazelle-whip` 末镜 47.067–50.067 = 3.000s、`2026-12-27_shenzhen-utopia` 末镜内 19.880–22.880 = 3.000s、`2026-12-27_yudao-vlog-tips` 末镜内 152.200–155.200 = 3.000s、`2026-12-28_shijing-ai` 53.367–56.367 = 3.000s、`2026-12-28_seaside-daze` 27.411–30.364 = 2.953s、`2026-12-28_dali-slow` 末镜内 84.100–87.100 = 3.000s、`2026-12-28_genie-memories` 145.260–148.220 = 2.960s、`2026-12-28_mangshi-coffee` 29.600–32.600 = 3.000s、`2026-12-28_qilian-highland` 241.700–244.700 = 3.000s、`2026-12-29_chuxue-autumn-travel` 35.917–38.867 = 2.950s、`2026-12-29_ace-leica-cam` 23.500–26.500 = 3.000s、`2026-12-29_outier-rural-memory` 27.000–30.000 = 3.000s 均经看图逐字确认）。
> **漏并第 3 例（`2026-12-25_simple-clear` 补）**：末镜 14.767–18.167s = 3.400s，前 0.383s（色散实拍 + 黑场横纹过渡）与后 15.15–18.167s = 3.017s 平台关注卡被漏并；RGB 均值在 15.15s 阶跃至 `[26.8,29.8,39.6]` 并恒定至片尾，`text_cues` 15.2–18.1667s 逐字确认为「抖音号：And1992zhc / 抖音搜索 失控的土豆 / 来抖音 发现更多创作者」。三例漏并前置实拍时长分别 0.233s / 0.25s / 0.383s，故末镜 **3.00–3.45s** 都应优先怀疑平台卡并逐帧定位 3.00s 起点。
> **漏并变体（`2026-12-25_free-soul` 补）**：末镜算法时长 3.233s（略大于 3.00s），因切点检测漏掉 12.90s 硬切，把前 0.233s 运动模糊实拍与后 12.90–15.90s = 3.000s 平台卡并为一镜；故末镜 **3.00–3.30s 区间** 也应优先怀疑平台卡，逐帧定位 3.00s 起点后按 12.90s 截断内容再统计。
> **漏并第 7 例（`2026-12-28_dali-slow` 补）**：末镜算法时长 83.867–87.100s = 3.233s，前 0.233s 苍山洱海航拍淡出与后 84.100–87.100s = 3.000s 平台关注卡被漏并；RGB 均值在 84.100s 恒定阶跃 `[39.6,26.3,25.8]` 至片尾，`text_cues` 逐字确认为「抖音号: wyx1093589495 / 抖音搜索 universe阿星 / 来抖音 发现更多创作者」。按 3.000s 起点截断内容。
> **低内存串行重跑（`2026-12-28` 实测）**：同时并行 3–4 个 `rea_video decompose` 会触发本机内存耗尽（OpenCV `OutOfMemoryError`、numpy `ArrayMemoryError`、ffmpeg `Failed to allocate packet`）；改为**串行 + `--workers 1 --no-ocr`** 后 6 条全部拆解成功。代价是 `--no-ocr` 下 `packaging/counts` 的文字项为 None（未测），写结论必须标注未测，不可写成 0。
> **漏并第 6 例（`2026-12-27_yudao-vlog-tips` 补）**：末镜算法时长 152.120–155.200s = 3.080s，前 0.080s 黑场淡出（RGB 均值 24.3→3.2）与后 152.200–155.200s = 3.000s 平台关注卡被漏并；RGB 均值在 152.200s 恒定阶跃 `[40.8,27.7,27.3]` 至片尾，`text_cues` 152.2–155.2s 逐字确认为「抖音号: YuP1984 / 抖音搜索 余导爱拍片 / 来抖音 发现更多创作者」。按 3.000s 起点截断内容，前置淡出仅 0.080s 时同样不可整镜剔除 3.080s。
> **漏并第 5 例（`2026-12-27_shenzhen-utopia` 补）**：末镜算法时长 19.640–22.880s = 3.240s，前 0.240s 同机位航拍淡出（RGB 均值 62.1→15.2）与后 19.880–22.880s = 3.000s 平台关注卡被漏并；RGB 均值在 19.880s 恒定阶跃 `[39.9,27.3,27.4]` 至片尾，`text_cues` 19.9–22.88s 逐字确认为「抖音号: 21611084375 / 抖音搜索 三颗板笠 / 来抖音 发现更多创作者」。按 3.000s 起点截断内容，不可整镜剔除 3.240s，也不可把 3.240s 当真实收尾长镜。
> **带搜索词变体（`2026-12-25_mask-reverse` 补）**：末镜 23.00–26.267s = 3.267s，前 0.25s 实拍淡出与后 23.25–26.267s = 3.017s 平台关注卡被漏并；卡面除「大家都在抖音 / 截图保存到相册 / 抖音搜索页扫一扫」外还带作者设置或平台推荐的**搜索词「蒙版卡点高级感视频教程」**（`text_cues` 23.3–26.2667s 逐字记录）。**不要因出现中文搜索词就误判为作者内容字幕**，以 RGB 均值在 23.25s 恒定阶跃 `[38.2,44.5,56.1]` 与卡面固定版式为准。

## 6. 笔记验收标准（v1.0，2026-12-29 挂入自动学习管道）

标准全文见 `STANDARD.md`（与运行时知识库 `kb/拉片学习标准_固定五问法.md` 一致），**追加不改写**。

- 每篇 `notes.md` 正文必须含「固定五问」：为什么使用 / 什么情况下适合 / 观众感受 / **什么时候不该用（不许空着，须带数字或反例）** / 可溯源实际案例（案例 ID + 证据路径或链接）。
- 每条结论标可执行性：`✅ 可执行`（须配执行函数/审计项 + 正负例回归）、`🔸 进提示词`（guide，写清判断依据给谁用）、`❌ 做不到`（明说缺什么，绝不标 hard）。标了 hard 却无代码读它 = 谎言。
- 抓不到原片就写「未看原片」，补不出就写 `❓ 待补`，**禁止编造片名、数字、链接**。
- 验收脚本（只读，不改写原文）：
  ```bash
  python clip-study/tools/check_standard.py --sample 5
  ```
  输出五问齐全率、第 4 问具体率、三档标注覆盖、跨文件重复句、整节相同数、随机 N 篇出处抽验。
- 验收基线（2026-12-29 实测 97 篇）：五问齐全 97/97、第 4 问具体 97/97、整节相同 0、跨文件重复句 5（剔除标题/表头后）；**三档逐条标注仅 1/97 篇真正落实（另 4 篇仅单点 ✅）**，此项为已知欠账，后续新笔记须逐条标注，存量 96 篇按「追加不改写」原则仅在新增条目中补标，不回改原文。
