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

## 4. 归档到本库

```bash
python clip-study/tools/archive_case.py \
  "<WORKSPACE>/rea-video-test/out_<slug>" \
  "YYYY-MM-DD_<slug>" \
  --title "<作者+标题>" --source "<原片绝对路径>" \
  --status "<拆解与复核状态>" --reviewed-by "<复核方式>"
```
脚本自动生成 `facts.json` 并复制 `VIDEO.md` / `report.html` / `report.md` / `storyboard.jpg` /
`sfx_check.md` / **已填写**的 `review_answers.json`（空模板不复制）。

然后手写 `cases/YYYY-MM-DD_<slug>/notes.md`：它是什么、工具实测、人工看图结论、可学、别学/避坑。

## 5. 更新索引与规律

- 用 `python clip-study/tools/maintain.py index-row "YYYY-MM-DD_<slug>"` 生成表格行，局部插入 `INDEX.md`（不手写数字）；
- 若出现**跨 2 条以上案例复现**的新规律，在 `patterns/` 新增一条，写明实测来源、适用边界、落地模块与优先级；
- 跑 `python clip-study/tools/maintain.py status` 体检，确认无缺失；
- 把新增/修改的 `*.md` 同步到资料库文件夹「拉片学习库」，原片与大文件不上传。

## 命名约定
- 案例目录：`YYYY-MM-DD_<slug>`，`slug` 用简短英文标识（如 `shanxi-arch`、`xinjiang-86cuts`）。
- 原片：`samples/douyin_<aweme_id>.mp4` 或 `samples/<slug>.mp4`。
- 拆解输出：`rea-video-test/out_<slug>`。
