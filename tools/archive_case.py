#!/usr/bin/env python3
"""把一次 rea-video 逐镜头逆向拆解的产出归档到 clip-study/cases/<case_id>/。

只提取真实字段生成 facts.json（机器可读），并复制轻量证据文件；
不编造任何统计数字，缺失字段一律写 None。

用法：
  python archive_case.py <rea_video_out_dir> <case_id> [--title "..."] [--source "..."] [--status "..."]
"""
import argparse
import json
import shutil
import statistics as st
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIGHT_FILES = ["VIDEO.md", "report.html", "report.md", "storyboard.jpg", "sfx_check.md", "review_answers.json"]


def num(v):
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def sanitize_path(s):
    """公开仓库脱敏：本机绝对路径统一替换成 <WORKSPACE>/...，不泄露个人目录。"""
    if not s:
        return s
    s = str(s).replace("\\", "/")
    # 匹配盘符开头的路径，如 <盘符>:/workbuddy/<session>/clip-study/... 或 <盘符>:/<原片>.mp4
    import re
    m = re.match(r"^[A-Za-z]:/workbuddy/[^/]+/[^/]+/(.*)$", s)
    if m:
        return "<WORKSPACE>/" + m.group(1)
    m = re.match(r"^[A-Za-z]:/(.*)$", s)
    if m:
        return "用户本地原片（不入库）/" + m.group(1)
    return s


def extract(out_dir: Path, case_id: str, title: str, source: str, status: str, reviewed_by: str = None) -> dict:
    bd_path = out_dir / "breakdown.json"
    if not bd_path.exists():
        raise FileNotFoundError(f"缺少 breakdown.json：{bd_path}")
    b = json.loads(bd_path.read_text(encoding="utf-8"))
    src = b.get("source") or {}
    summ = b.get("summary") or {}
    a = b.get("audio") or {}
    pk = b.get("packaging") or {}
    shots = b.get("shots") or []
    durs = [num(s.get("duration")) for s in shots]
    durs = [d for d in durs if d is not None and d > 0]
    cues = pk.get("text_cues") or []
    subs = [c for c in cues if c.get("kind_zh") == "字幕"]
    sub_lens = [len((c.get("text") or "").strip()) for c in subs]
    def _tk(s):
        t = s.get("transition_in")
        if isinstance(t, dict):
            return t.get("kind_zh") or t.get("kind") or str(t)
        return t if isinstance(t, str) else None
    trans = Counter(_tk(s) for s in shots)

    facts = {
        "case_id": case_id,
        "title": title,
        "source": sanitize_path(source or src.get("path")),
        "status": status,
        "archived_from": sanitize_path(out_dir),
        "source_meta": {
            "filename": src.get("filename"),
            "sha256_head": src.get("sha256_head"),
            "width": src.get("width"),
            "height": src.get("height"),
            "fps": src.get("fps"),
            "duration": num(src.get("duration")),
            "aspect_ratio": src.get("aspect_ratio"),
            "has_audio": src.get("has_audio"),
        },
        "verdict": summ.get("verdict"),
        "confidence": num(summ.get("confidence")),
        "reviewed_by_human": reviewed_by,  # 不传则是 None，脚本不推断
        "shots": {
            "count": len(shots),
            "avg_duration_s": round(st.mean(durs), 3) if durs else None,
            "median_duration_s": round(st.median(durs), 3) if durs else None,
            "min_duration_s": round(min(durs), 3) if durs else None,
            "max_duration_s": round(max(durs), 3) if durs else None,
            "transitions": dict(trans),
        },
        "audio": {
            "tempo_bpm": num(a.get("tempo_bpm")),
            "tempo_alternatives": (a.get("music") or {}).get("tempo_alternatives"),
            "rms_dbfs": num(a.get("rms_dbfs")),
            "peak_dbfs": num(a.get("peak_dbfs")),
            "silence_ratio": num(a.get("silence_ratio")),
            "cuts_on_onset_ratio": num(a.get("cuts_on_onset_ratio")),
            "cuts_on_onset_chance": num(a.get("cuts_on_onset_chance")),
            "cuts_on_beat_ratio": num(a.get("cuts_on_beat_ratio")),
            "cuts_on_beat_chance": num(a.get("cuts_on_beat_chance")),
            "beat_synced_edit": a.get("beat_synced_edit"),
            "sfx_count": num((a.get("sfx") or {}).get("count")),
        },
        "packaging": {
            "summary_zh": pk.get("summary_zh"),
            "counts": pk.get("counts"),
            "subtitle_cues": len(subs),
            "subtitle_mean_chars": round(st.mean(sub_lens), 1) if sub_lens else None,
            "subtitle_median_chars": st.median(sub_lens) if sub_lens else None,
            "subtitle_max_chars": max(sub_lens) if sub_lens else None,
            "sfx_anchored_count": len(pk.get("sfx_anchored") or []),
            "audio_sfx_event_count": len((a.get("sfx") or {}).get("events") or []),
        },
        "evidence_files": {},
    }
    return facts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("case_id")
    ap.add_argument("--title", default="")
    ap.add_argument("--source", default="")
    ap.add_argument("--status", default="完整拆解")
    ap.add_argument("--reviewed-by", default=None)
    args = ap.parse_args()

    dest = ROOT / "cases" / args.case_id
    dest.mkdir(parents=True, exist_ok=True)
    facts = extract(args.out_dir, args.case_id, args.title or args.case_id,
                    args.source, args.status, args.reviewed_by)
    for name in LIGHT_FILES:
        p = args.out_dir / name
        if not p.exists():
            continue
        if name == "review_answers.json":
            # 只归档真正填写过的复核答案，避免空模板被误当成已复核
            try:
                ans = json.loads(p.read_text(encoding="utf-8"))
                shots = ans.get("shots") or []
                filled = any(s.get("label_probs") or s.get("evidence") for s in shots)
                if not ans.get("by") or not filled:
                    continue
            except Exception:
                continue
        shutil.copy2(p, dest / name)
        facts["evidence_files"][name] = name
    (dest / "facts.json").write_text(json.dumps(facts, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"OK {args.case_id} shots={facts['shots']['count']} "
          f"avg={facts['shots']['avg_duration_s']}s bpm={facts['audio']['tempo_bpm']} "
          f"files={len(facts['evidence_files'])}")


if __name__ == "__main__":
    main()
