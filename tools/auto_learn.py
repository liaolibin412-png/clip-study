#!/usr/bin/env python3
"""一键自动学习管道（用户只管发链接/视频，其余由 AI 自动执行）。

把一次 rea-video 逐镜拆解的产出串成完整闭环：
  1. archive_case.py  -> cases/<case_id>/facts.json + 轻量证据（自动脱敏）
  2. notes.md         -> 脱敏后落库；同时双写到 autoclip 运行时知识库 demo/kb/
  3. INDEX.md         -> 局部插入案例行（数字来自 facts.json，不手写）
  4. git commit/push  -> 同步到公开 GitHub 仓库

用法：
  python auto_learn.py --out-dir <rea-video输出> --case-id <id> \\
      --title "<作者+标题>" --source "<原片路径>" \\
      --status "<拆解与复核状态>" --reviewed-by "<复核方式>" --notes "<notes.md>"
"""
import argparse
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
TOOLS = ROOT / "tools"
KB_DIR = Path(r"F:\workbuddy\2026-10-29-15-40-59\demo\kb")
sys.path.insert(0, str(TOOLS))
from archive_case import sanitize_path  # noqa: E402


def run(cmd, check=True, capture=False, cwd=None):
    r = subprocess.run(cmd, text=True, encoding="utf-8", errors="replace",
                       capture_output=capture, cwd=cwd)
    if check and r.returncode != 0:
        raise RuntimeError(f"命令失败({r.returncode}): {' '.join(map(str, cmd))}\n{r.stdout}\n{r.stderr}")
    return r


def sanitize_text(s: str) -> str:
    """公开仓库脱敏；本机绝对路径统一替换为 <WORKSPACE>/... 或本地原片占位。"""
    s = re.sub(r"[A-Za-z]:[/\\]workbuddy[/\\][^/\\]+[/\\][^/\\]+[/\\]", "<WORKSPACE>/", s)
    s = re.sub(r"[A-Za-z]:[/\\]([^/\s\\\"'）)，,。]+)", r"用户本地原片（不入库）/\1", s)
    return s


def sync_kb(case_id: str, notes_path: Path, force: bool = False) -> str:
    """双写到运行时知识库；不覆盖外部 AI 已写的同名笔记。"""
    if not KB_DIR.exists():
        return "SKIP(运行时知识库目录不存在)"
    slug = case_id.split("_", 1)[-1]
    day = case_id.split("_", 1)[0].replace("-", "")
    target = KB_DIR / f"拉片笔记_{slug}_{day}.md"
    if target.exists() and not force:
        return f"SKIP(已存在，不覆盖外部写入): {target.name}"
    body = notes_path.read_text(encoding="utf-8")
    header = (f"> 自动学习管道同步 · 案例 `{case_id}` · 原始证据见 "
              f"`clip-study/cases/{case_id}/` 与公开仓库\n\n")
    target.write_text(header + body, encoding="utf-8")
    return f"WRITTEN: {target.name}"


def update_index(case_id: str):
    row = run([sys.executable, str(TOOLS / "maintain.py"), "index-row", case_id],
              check=True, capture=True).stdout.strip()
    idx = ROOT / "INDEX.md"
    txt = idx.read_text(encoding="utf-8")
    # 精确匹配案例链接键，避免 '2026-12-25_mask-reverse' 被 '2026-12-25_mask-reverse-intro' 子串误命中
    if f"[{case_id}](" in txt:
        return "INDEX 已含该案例，跳过"
    lines = txt.splitlines()
    # 找「## 已归档案例」后的表格最后一行，局部插入
    start = next(i for i, l in enumerate(lines) if l.strip() == "## 已归档案例")
    end = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("## "))
    insert_at = max(i for i in range(start, end) if lines[i].startswith("|"))
    lines.insert(insert_at + 1, row)
    idx.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return "INDEX 已局部插入一行"


def _git_exe():
    r"""PATH 里的 Git\cmd 在本机是空壳；找真实 git，找不到返回 None（归档照常，仅跳过推送）。"""
    import shutil
    g = shutil.which("git")
    if g:
        return g
    for cand in (r"C:\Users\Administrator\.qoderworkcn\bin\git\bin\git.exe",):
        if Path(cand).exists():
            return cand
    return None


def push_github(case_id: str):
    git = _git_exe()
    if not git:
        return "WARN: git 不可用——归档与双写已完成，本地未提交未推送"
    r = run([git, "status", "--porcelain"], cwd=ROOT, capture=True)
    if not r.stdout.strip():
        return "无变更，未推送"
    run([git, "add", "-A"], cwd=ROOT)
    run([git, "commit", "-q", "-m", f"learn: 自动归档 {case_id}"], cwd=ROOT)
    # 优先 git 协议；代理不支持 github.com CONNECT 时自动降级到 API 通道
    p = run([git, "push", "-q", "origin", "main"], cwd=ROOT, check=False, capture=True)
    if p.returncode == 0:
        return "已推送公开仓库(git)"
    fb = run([sys.executable, str(TOOLS / "gh_api_push.py"), str(ROOT)],
             cwd=ROOT, check=False, capture=True)
    if fb.returncode == 0:
        # 若 git 协议恢复，顺手对齐本地 remote-tracking ref（失败不影响远端）
        run([git, "fetch", "-q", "origin", "main"], cwd=ROOT, check=False, capture=True)
        return "已推送公开仓库(API降级)"
    return f"WARN: 推送失败，本地已提交，下次自动学习会补推 ({fb.stderr.strip()[:120]})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", help="rea-video 拆解输出目录（视频案例用）")
    ap.add_argument("--slides-dir", help="图文 slides 图片目录（非视频案例用，含 slide_*.webp 与 meta.json）")
    ap.add_argument("--case-id", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--source", default="")
    ap.add_argument("--status", default="完整拆解")
    ap.add_argument("--reviewed-by", default="")
    ap.add_argument("--notes", help="本人/AI 写好的 notes.md 路径；会脱敏后落库")
    ap.add_argument("--force-kb", action="store_true", help="允许覆盖运行时知识库同名笔记")
    ap.add_argument("--no-push", action="store_true")
    args = ap.parse_args()

    if not args.out_dir and not args.slides_dir:
        ap.error("需提供 --out-dir 或 --slides-dir")
    case_id = args.case_id
    dest_dir = ROOT / "cases" / case_id
    dest_dir.mkdir(parents=True, exist_ok=True)
    # 1. 归档事实与证据
    if args.slides_dir:
        # 图文 slides 无 breakdown.json：写同 schema 的 facts.json，缺失指标一律 None，不编造统计
        import json
        import shutil
        sd = Path(args.slides_dir)
        slides = sorted(sd.glob("slide_*"))
        meta = json.loads((sd / "meta.json").read_text(encoding="utf-8")) if (sd / "meta.json").exists() else {}
        (dest_dir / "slides").mkdir(exist_ok=True)
        for p in slides:
            shutil.copy2(p, dest_dir / "slides" / p.name)
        facts = {
            "case_id": case_id,
            "title": args.title or case_id,
            "source": sanitize_path(args.source or "抖音图文 slides"),
            "status": args.status,
            "archived_from": "抖音图文 slides（非视频，无 rea-video breakdown）",
            "media_type": "slides",
            "source_meta": {"filename": None, "duration": None, "width": None, "height": None},
            "shots": {"count": len(slides), "avg_duration_s": None},
            "packaging": {"subtitle_cues": 0, "subtitle_mean_chars": 0},
            "audio": {"tempo_bpm": None, "beat_synced_edit": None},
            "reviewed_by_human": args.reviewed_by or "未标注",
            "slides_meta": {"author": meta.get("author"), "desc": meta.get("desc"),
                            "stats": meta.get("stats"), "images": len(slides)},
        }
        (dest_dir / "facts.json").write_text(json.dumps(facts, ensure_ascii=False, indent=2), encoding="utf-8")
        arch_msg = f"OK {case_id} slides={len(slides)} files={len(slides)}"
    else:
        out_dir = Path(args.out_dir)
        cmd = [sys.executable, str(TOOLS / "archive_case.py"), str(out_dir), case_id,
               "--title", args.title or case_id,
               "--source", sanitize_path(args.source),
               "--status", args.status,
               "--reviewed-by", args.reviewed_by or "未标注"]
        arch_msg = run(cmd, capture=True).stdout.strip()
    print("[1/4] 归档:", arch_msg)

    # 2. notes 脱敏落库 + 双写运行时知识库
    kb_msg = "SKIP(未提供 notes)"
    if args.notes:
        src = Path(args.notes)
        # 相对路径按 cwd 找不到时回退到 clip-study 根（INTAKE 示例默认在该目录执行）
        if not src.exists() and not src.is_absolute():
            alt = ROOT / args.notes
            if alt.exists():
                src = alt
        if src.exists():
            dest = ROOT / "cases" / case_id / "notes.md"
            body = sanitize_text(src.read_text(encoding="utf-8"))
            # 固定五问法验收守卫（STANDARD.md v1.0）：缺项只告警不阻断，如实暴露不装做成
            missing = [q for q, pat in (
                ("一、为什么使用", r"一、为什么(?:使用|这么用)"),
                ("二、什么情况下适合", r"二、什么情况下(?:适合|使用)"),
                ("三、观众感受", r"三、(?:观众感受|能给观众带来什么感受)"),
                ("四、什么时候不该用", r"四、什么时候(?:不该用|不应该使用)"),
                ("五、实际案例", r"五、(?:实际案例|有哪些优秀的实际案例)"),
            ) if not re.search(pat, body)]
            tags = [t for t in ("✅", "🔸", "❌") if t in body]
            if missing or not tags:
                print(f"[WARN] 五问法验收未通过: 缺问={missing or '无'} 三档标注={tags or '无'}（见 STANDARD.md）")
            dest.write_text(body, encoding="utf-8")
            kb_msg = sync_kb(case_id, dest, force=args.force_kb)
        else:
            kb_msg = f"WARN(notes 不存在): {src}"
    print("[2/4] 运行时知识库双写:", kb_msg)

    # 3. 索引
    print("[3/4] 索引:", update_index(case_id))

    # 4. GitHub 推送
    msg = "SKIP(--no-push)" if args.no_push else push_github(case_id)
    print("[4/4] GitHub:", msg)
    print(f"DONE {case_id} | 运行时生效={'WRITTEN' in kb_msg} | 公开档案={'已推送' in msg}")


if __name__ == "__main__":
    main()
