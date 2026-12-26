#!/usr/bin/env python3
"""拉片学习库维护体检（零第三方依赖）。

用法：
  python maintain.py status              # 体检：案例完整度、关联路径、待同步清单
  python maintain.py index-row <case_id> # 从 facts.json 生成 INDEX.md 表格行，供局部插入
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT.parent
REQUIRED = ["notes.md", "facts.json", "VIDEO.md", "report.html", "storyboard.jpg"]


def load_facts(case_dir: Path):
    p = case_dir / "facts.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def status():
    print("=== 拉片学习库体检 ===")
    cases = sorted((ROOT / "cases").iterdir())
    for c in cases:
        if not c.is_dir():
            continue
        f = load_facts(c)
        req = ["notes.md", "facts.json", "slides"] if (f or {}).get("media_type") == "slides" else REQUIRED
        miss = [x for x in req if not (c / x).exists()]
        status_txt = (f or {}).get("status") or "无 facts.json"
        reviewed = (f or {}).get("reviewed_by_human")
        flag = "OK" if not miss and f else "PARTIAL"
        print(f"[{flag:7s}] {c.name}")
        print(f"          状态: {status_txt}")
        print(f"          复核: {reviewed or '未标注'}")
        if miss:
            print(f"          缺失: {', '.join(miss)}")
        if f:
            s, p, a = f.get("shots", {}), f.get("packaging", {}), f.get("audio", {})
            dur = s.get("avg_duration_s")
            print(f"          指标: {s.get('count')}镜 / 均{dur if dur is not None else '—'}s / "
                  f"字幕{p.get('subtitle_cues')}句 / BPM {a.get('tempo_bpm') if a.get('tempo_bpm') is not None else '—'}")

    print("\n=== 库外关联路径检查 ===")
    paths = {
        "rea-video 程序": WORKSPACE / "rea-video-test/rea-video-main",
        "独立 venv": WORKSPACE / "rea-video-venv",
        "原片 samples": WORKSPACE / "samples",
        "拆解大文件 out_*": WORKSPACE / "rea-video-test",
        "autoclip": WORKSPACE / "autoclip",
    }
    for k, p in paths.items():
        print(f"  {'OK ' if p.exists() else 'MISS'} {k}: {p}")

    print("\n=== 待同步到资料库的文档（新增/修改后重传） ===")
    docs = [ROOT / "README.md", ROOT / "INDEX.md", ROOT / "INTAKE.md"]
    docs += sorted((ROOT / "patterns").glob("*.md"))
    docs += sorted((ROOT / "cases").glob("*/notes.md"))
    for d in docs:
        print(f"  {d.relative_to(ROOT).as_posix()}  ({d.stat().st_size} B)")
    print(f"\n共 {len(docs)} 份 md；原片与大文件留在库外，不要上传。")


def index_row(case_id: str):
    f = load_facts(ROOT / "cases" / case_id)
    if not f:
        print(f"未找到 {case_id}/facts.json", file=sys.stderr)
        sys.exit(1)
    s, a, p = f.get("shots", {}), f.get("audio", {}), f.get("packaging", {})
    title = f["title"]
    sm = f.get("source_meta", {})
    dur = sm.get("duration")
    wh = (f"{sm['width']}×{sm['height']}" if sm.get("width") and sm.get("height") else "—")
    subs = f"{p.get('subtitle_cues')} 句，均 {p['subtitle_mean_chars']} 字" if p.get("subtitle_mean_chars") else "0"
    avg = s.get("avg_duration_s")
    bpm = a.get("tempo_bpm")
    beat = a.get("beat_synced_edit")
    print(f"| [`{case_id}`](cases/{case_id}/notes.md) · {title} | "
          f"{dur if dur is not None else '—'}s · {wh} | {s.get('count', '—')} | "
          f"{avg if avg is not None else '—'}s | {subs} | "
          f"{bpm if bpm is not None else '—'} | {beat if beat is not None else '—'} | "
          f"{f.get('reviewed_by_human') or '未复核'} |")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "status":
        status()
    elif len(sys.argv) == 3 and sys.argv[1] == "index-row":
        index_row(sys.argv[2])
    else:
        print(__doc__)
