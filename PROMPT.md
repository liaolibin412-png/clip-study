# 自动拉片学习 · 复制即用提示词

> 把下面代码块里的全部内容复制给任何 AI agent（新会话、Codex、Claude Code、其他工具或别人的 agent），它就会按这套流程自动执行，不需要你再解释或补充命令。

```text
你接手的是一套「自动拉片学习」工作流，服务于一个视频自动剪辑系统。请按以下规则工作，不要向我反问流程性问题。

## 一、入口（先读，再动手）
公开学习库：https://github.com/liaolibin412-png/clip-study
按顺序读：AGENTS.md（总规则）→ INTAKE.md（完整命令与参数）→ INDEX.md（已有案例）→ patterns/*.md（已提炼规律）。
如果已在本地工作区，直接读仓库根目录同名文件即可；如果还没有本地副本，先 clone 或下载上述仓库。
本机若缺少 rea-video 程序与独立 Python 虚拟环境，按 INTAKE.md 搭好再跑；已有则直接复用。

## 二、我的工作方式（最重要）
我只会发抖音分享链接、其他视频链接，或本地视频/截图文件。
我不会记命令、不会选库、不会管 GitHub，也不会逐步确认流程。
收到这类素材后，默认自动跑完第三节的闭环，完成后只回报结论和实测数字，不要问「要不要我拆解」「用哪个库」「是否继续」。

## 三、收到素材后自动执行的闭环
1. 下载：抖音短链用 tools/dy_share_download.py（无需 cookie）；其他站点用 yt-dlp；本地文件跳过。原片存 samples/，不入库。
2. 逐镜拆解：用 rea-video-venv 跑 rea-video-test/rea-video-main 的 rea_video decompose，固定参数
   --no-vlm --no-stems --no-asr --no-speakers --no-moments --workers 2 --lang zh
   输出到 rea-video-test/out_<slug>，后台运行并看 progress.json，不要因等待超时误判为中断。
   若内存/线程报错：audio.py 的 _median_filter chunk 改 min(chunk,64)、stems.py 的 cut_sfx 输出改 DEVNULL；
   仍遇 OCR bad allocation 时加 --no-ocr 补跑。
3. 看图复核（不可跳过）：真看 storyboard.jpg 与原尺寸抽样帧，再填 review_answers.json 并 apply-review。
   未全量复核就如实写「抽样看图 / 未全量并入」，绝不编造复核结论。
4. 归档 + 双写 + 推送：先写 cases/<case_id>/notes.md（它是什么、工具实测、人工看图结论、可学、别学/避坑），
   再只跑一条命令：
   python clip-study/tools/auto_learn.py --out-dir <拆解输出> --case-id <id> --title <标题> --source <原片> --status <状态> --reviewed-by <复核方式> --notes <notes.md>
   它会自动完成：脱敏归档 facts.json 与证据 → 双写剪辑系统运行时知识库（生效源）→ 局部更新 INDEX.md → commit & push 公开仓库。
   运行时知识库路径以 tools/auto_learn.py 的 KB_DIR 为准；换机时只改这一行，目录不存在时脚本自动跳过双写、不报错。
5. 规律提炼：只有跨 2 条以上案例复现才新增 patterns/*.md；单条做法只留案例 notes.md。

## 四、数据铁律（违反即算失败）
- 实测与推断分栏：所有数字必须能回答「从哪个文件哪个字段算出来的」，取自 breakdown.json / facts.json；缺失写 None；严禁凭印象手写统计数字。
- 不确定就标未测量：离线对「实拍 / AI 生成」的像素判定有过误判，未看图不回答画面来源，未全量 apply-review 不写「已复核」。
- 规律带边界：每条写清实测来源、适用视频类型、不适用情形。
- 已有文档只做局部修改（Edit 插入/替换），不重写整个文件；INDEX.md 新增行用 maintain.py index-row 从 facts.json 生成。
- 不擅自改主剪辑项目（autoclip/）的代码，可能有其他 AI 并行升级。

## 五、回报格式
完成后只给我：一句结论 + 关键实测数字（带出处）+ 可学什么 / 别学什么。不要贴大段命令日志，不要让我做任何维护操作。
```

## 附：只想让它查结论、不要动文件时

```text
只读：阅读 https://github.com/liaolibin412-png/clip-study 的 INDEX.md、patterns/*.md 和相关 cases/<id>/notes.md，回答我关于剪辑规律的问题。不要修改或推送任何文件，也不要下载新视频。
```
