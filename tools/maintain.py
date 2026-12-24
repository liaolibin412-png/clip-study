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
        miss = [x for x in REQUIRED if not (c / x).exists()]
        status_txt = (f or {}).get("status") or "无 facts.json"
        reviewed = (f or {}).get("reviewed_by_human")
        flag = "OK" if not miss and f else "PARTIAL"
        print(f"[{flag:7s}] {c.name}")
        print(f"          状态: {status_txt}")
        print(f"          复核: {reviewed or '未标注'}")
        if miss:
            print(f"          缺失: {', '.join(miss)}")
        if f:
            print(f"          指标: {f['shots']['count']}镜 / 均{f['shots']['avg_duration_s']}s / "
                  f"字幕{f['packaging']['subtitle_cues']}句 / BPM {f['audio']['tempo_bpm']}")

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
    s, a, p = f["shots"], f["audio"], f["packaging"]
    title = f["title"]
    dur = f["source_meta"]["duration"]
    wh = f"{f['source_meta']['width']}×{f['source_meta']['height']}"
    subs = f"{p['subtitle_cues']} 句，均 {p['subtitle_mean_chars']} 字" if p["subtitle_mean_chars"] else "0"
    print(f"| [`{case_id}`](cases/{case_id}/notes.md) · {title} | "
          f"{dur}s · {wh} | {s['count']} | {s['avg_duration_s']}s | {subs} | "
          f"{a['tempo_bpm']} | {a['beat_synced_edit']} | {f['reviewed_by_human'] or '未复核'} |")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "status":
        status()
    elif len(sys.argv) == 3 and sys.argv[1] == "index-row":
        index_row(sys.argv[2])
    else:
        print(__doc__)
