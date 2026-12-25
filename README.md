# 拉片学习库（clip-study）

> 用途：把每次拿来的参考视频（抖音爆款 / 同行成片 / 自家 `autoclip` 产出）做**逐镜头逆向拆解**，
> 把「实测数据 + 可复用规律 + 避坑记录」沉淀到一个稳定、自包含、可被人和 AI 直接读取的地方。
>
> 建立日期：2026-12-24 ｜ 维护人：研数 ｜ 服务对象：`autoclip` 剪辑系统及任何后续 AI 会话

## 目录约定

```
clip-study/
├── README.md          ← 本文件：入口与规则
├── INDEX.md           ← 案例总表（指标来自各 case/facts.json）
├── INTAKE.md          ← 新视频标准处理流程与归档命令
├── patterns/          ← 从多个案例提炼、可写进代码的可复用规律
│   ├── narrative-thread.md
│   ├── subtitle-short.md
│   ├── beat-grid.md
│   └── evidence-first.md
├── cases/             ← 一个视频一个目录，自包含
│   └── YYYY-MM-DD_<slug>/
│       ├── notes.md            ← 人/AI 可读：结论、可复用点、避坑
│       ├── facts.json          ← 机器可读：全部实测字段（脚本生成，不编造）
│       ├── VIDEO.md            ← rea-video 分层拆片包入口
│       ├── report.html / .md   ← 完整逐镜报告
│       ├── storyboard.jpg      ← 全片分镜总览
│       └── sfx_check.md 等      ← 专项核对清单（按需）
└── tools/
    ├── archive_case.py         ← 从 rea-video 输出提取 facts.json + 脱敏复制证据
    ├── auto_learn.py           ← 一键管道：归档 + 双写运行时知识库 + 索引 + 推送
    ├── dy_share_download.py    ← 抖音分享短链无 cookie 下载
    ├── maintain.py             ← 全库体检 / 从 facts.json 生成索引行
    └── gh_api_push.py          ← git push 遇代理 502 时的 GitHub REST 降级推送
```

## 三条铁律（写给后续每一次学习的自己）

1. **实测与推断分离**：数字必须能回答「从哪个文件哪个字段算出来的」。
   `facts.json` 由 `tools/archive_case.py` 从 `breakdown.json` 直接提取，不手写；
   人工看图结论单独记在 `notes.md` 并注明「人工看图」，绝不冒充工具实测。
2. **不确定就标未测量**：`rea-video` 离线对「实拍还是 AI」的像素判定在抖音转码 + 电影感调色片上有过多次误判
   （见 `2026-12-24_shanxi-arch` 与 `2026-12-24_autoclip-baseline`），未看图不回答画面来源，
   不做全量 `apply-review` 就不写「已复核」。
3. **规律要带边界**：`patterns/` 每条规律都写明实测来源、适用视频类型、不适用情形，避免把单条片子的做法当成通则。

## 给其他 AI / 其他人怎么用

- **接手即执行**：先读仓库根目录的 `AGENTS.md`（面向任何 AI agent 的总规则，说明用户只发链接/视频、自动跑完整闭环）。
- **给用户直接复制的提示词**：见 PROMPT.md，整段贴给任何 agent 即可自动照做，无需解释背景。
- **快速了解结论**：先读 `INDEX.md` → `patterns/*.md` → 对应 `cases/<id>/notes.md`。
- **要逐镜证据**：打开对应 case 的 `report.html` 或 `VIDEO.md`；要原始全量字段用 `facts.json` 或工作区
  `rea-video-test/out_*/breakdown.json`（大文件不复制入库）。
- **接入 `autoclip`**：`patterns/` 中的每条都标了对应的落地模块与优先级，可作为改造清单直接引用。
- **追加新学习**：按 `INTAKE.md` 执行，最后调用 `tools/auto_learn.py` 一键完成归档、双写到运行时知识库与推送。

## 用户无需维护（自动学习）

**你只管发抖音链接或本地视频**，不用记命令、不用选库、不用管 GitHub。
AI 自动完成：下载 → 逐镜拆解 → 真看图复核 → 提炼结论 → **双写到 `autoclip` 运行时知识库（生效）** → 归档本库 → 推送公开仓库，最后只回报结论与实测数字。
完整自动流程已固化为项目常驻指令，任何新会话都会照此执行。

**想自己检查时**，跑一条命令即可看到全库状态、缺失项、库外关联路径和待同步清单：
```bash
python clip-study/tools/maintain.py status
```
新增案例要往 `INDEX.md` 加一行时，用 `index-row` 从 `facts.json` 生成（不要手写数字）：
```bash
python clip-study/tools/maintain.py index-row YYYY-MM-DD_<slug>
```

**同步到公开 GitHub 仓库**（本目录即 git 仓库，已绑定 `origin`）：
```bash
cd clip-study
git add -A && git commit -m "new case: <案例名>" && git push
```
推送前无需手动脱敏：`tools/archive_case.py` 会自动把本机绝对路径改写成 `<WORKSPACE>/...`，
`.gitignore` 会拦住原片、全量 `breakdown.json`、切片图与虚拟环境。

**三条维护约定**：
1. 规律（`patterns/`）只有**跨 2 条以上案例复现**才新增，单条片子的做法只写在对应 `notes.md`，避免把个例当通则。
2. `INDEX.md` 的数字一律来自 `facts.json`，新增时局部插入，不重写已有内容。
3. 资料库在线版只同步 `*.md`；原片与重型拆解产物留在库外，不上传。

## 公开仓库与本地工作区

- 公开仓库：https://github.com/liaolibin412-png/clip-study （任何人可直接读取、复用规律与工具）
- 下文 `<WORKSPACE>` 指你本机的上级工作区目录；本库默认位于 `<WORKSPACE>/clip-study/`。
  本地维护时把 `<WORKSPACE>` 换成实际路径即可，库内文档不放任何个人绝对路径。

## 关联位置（不在本库内的重型资产）

| 资产 | 位置 |
|---|---|
| `rea-video` 程序（含本机内存/线程修复） | `<WORKSPACE>/rea-video-test/rea-video-main/` |
| 独立 Python 虚拟环境 | `<WORKSPACE>/rea-video-venv/` |
| 原始拆解大文件（含全量 `breakdown.json`、切片图） | `<WORKSPACE>/rea-video-test/out_*/` |
| 下载的参考原片 | `<WORKSPACE>/samples/` |
| `autoclip` 主项目 | `<WORKSPACE>/autoclip/` |
