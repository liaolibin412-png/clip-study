# AGENTS.md — 给接手这个项目的任何 AI Agent

> 放置于仓库根目录，供 Codex / Claude Code / WorkBuddy / 其他 AI 工具自动读取。
> 你不需要向用户解释这套流程，照做即可。

## 用户的工作方式（最重要）

用户**只发抖音分享链接、其他视频链接或本地视频/截图文件**，不会记命令、不会选库、不会管 GitHub，也不会逐步确认流程。
收到这类素材时，**默认自动跑完下面闭环**，完成后只回报一句结论 + 关键实测数字，不反问"要不要我拆解""用哪个库"。

## 收到参考视频后的自动闭环

完整命令与参数见 [INTAKE.md](INTAKE.md)，按顺序执行：

1. **下载**：抖音短链用 `tools/dy_share_download.py`（无需 cookie）；其他站点用 `yt-dlp`；本地文件跳过。原片存 `samples/`，不入库。
2. **逐镜拆解**：用 `rea-video-venv` 跑 `rea-video-test/rea-video-main` 的 `rea_video decompose`，固定参数 `--no-vlm --no-stems --no-asr --no-speakers --no-moments --workers 2 --lang zh`，输出 `rea-video-test/out_<slug>`，后台运行并看 `progress.json`，不要因等待超时误判中断。
   - 本机已修两个 bug：`audio.py` `_median_filter` chunk→64、`stems.py` `cut_sfx` 改 `DEVNULL`；仍遇 OCR `bad allocation` 时加 `--no-ocr`。
3. **看图复核（不可跳过）**：真看 `storyboard.jpg` 与原尺寸抽样帧，再填 `review_answers.json` 并 `apply-review`。未全量复核就如实写"抽样看图 / 未全量并入"，**绝不编造复核结论**。
4. **一键归档 + 双写 + 推送**：写好 `cases/<case_id>/notes.md` 后调用
   `python clip-study/tools/auto_learn.py --out-dir <拆解输出> --case-id <id> --title <标题> --source <原片> --status <状态> --reviewed-by <复核方式> --notes <notes.md>`
   它自动完成：脱敏归档 `facts.json` 与证据 → 双写运行时知识库（生效源）→ 局部更新 `INDEX.md` → commit & push 到公开仓库。
5. **规律提炼**：只有**跨 2 条以上案例复现**才新增 `patterns/*.md`；单条做法只留案例 `notes.md`。

## 两个库的职责（内部遵守，不用向用户解释）

- **生效源**：剪辑系统的运行时知识库 `demo/kb/`，实际路径以 `tools/auto_learn.py` 中的 `KB_DIR` 为准（换机时只改这一行；目录不存在时脚本自动跳过双写，不报错）。学习与参数变更必须落这里才会影响剪辑产出。
- **公开档案**：本仓库 `clip-study/` + GitHub，给人和其他 AI 读的证据与规律，**不是运行时依赖**。
- `autoclip/` 主项目可能有其他 AI 并行升级，不要擅自改它的代码。

## 双 AI 协作（QwenWork + WorkBuddy 共同维护本库）

知识库与案例库由两个智能体一起更新，铁律：
1. **动手前先 pull**（git 不在 PATH，用 `C:\Users\Administrator\.qoderworkcn\bin\git\bin\git.exe`，或临时把它注入 PATH），写完即 commit + push，不留长尾未提交状态。
2. **只做局部修改**：Edit 插入/替换，禁整文件重写；`registry.json` 等结构化文件用 python 读-改-写，防并发覆盖。
3. 同一字段两方都改过：以后提交时间戳为准，先 pull 遇冲突时逐条比对、合并而非覆盖，分歧在 notes 里留痕。
4. 对方刚写的内容（拉片笔记/INDEX 行）默认可信其存在，未经对质不删除。

## 数据铁律

- **实测与推断分栏**：所有统计数字必须能回答"从哪个文件哪个字段算出来的"，取自 `breakdown.json` / `facts.json`；缺失写 `None`；**严禁手写或凭印象填数字**。
- **不确定就标未测量**：离线对"实拍 / AI 生成"的像素判定有过误判，未看图不回答画面来源，未全量 `apply-review` 不写"已复核"。
- **规律带边界**：每条写清实测来源、适用视频类型、不适用情形。
- **已有文档只做局部修改**：用 Edit 在指定位置插入/替换，不重写整个文件，避免内容丢失。

## 快速读结论的顺序

`INDEX.md` → `patterns/*.md` → 对应 `cases/<id>/notes.md`；要逐镜证据看该案例的 `report.html` / `VIDEO.md`，要全量字段看 `facts.json`。
