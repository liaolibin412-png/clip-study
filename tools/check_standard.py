#!/usr/bin/env python3
"""固定五问法验收抽检（只读，不改写任何原文）。

用法：
  python clip-study/tools/check_standard.py [--kb <kb目录>] [--sample 5] [--json <报告路径>]

检查项（对应 STANDARD.md 第六/七节）：
  1. 五问齐全率（Why / When / Effect / When NOT / Examples）
  2. 第 4 问非空且具体（含数字或反例）
  3. 可执行性三档标注（✅/🔸/❌）覆盖
  4. 句子级雷同检测（跨文件重复句、整节相同数）
  5. 出处抽验（随机 N 篇，核查第 5 问是否带案例 ID / 证据路径 / 链接）
"""
import argparse
import json
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

DEFAULT_KB = Path(r"F:\workbuddy\2026-10-29-15-40-59\demo\kb")

Q_PATTERNS = {
    "why": r"一、为什么(?:使用|这么用)",
    "when": r"二、什么情况下(?:适合|使用)",
    "effect": r"三、(?:观众感受|能给观众带来什么感受)",
    "when_not": r"四、什么时候(?:不该用|不应该使用)",
    "examples": r"五、(?:实际案例|有哪些优秀的实际案例)",
}


def split_sentences(text: str):
    # 只统计正文结论句：排除 Markdown 标题行、表格分隔行与表头行
    body_lines = []
    for line in text.splitlines():
        st = line.strip()
        if not st or st.startswith("#") or st.startswith("|---") or st.startswith("| 指标") or st.startswith("| 段"):
            continue
        body_lines.append(line)
    # 按中文句末标点与换行切句，去掉 Markdown 表格排版符号与空白
    parts = re.split(r"[。！？\n]+", "\n".join(body_lines))
    out = []
    for p in parts:
        s = re.sub(r"[\s|`*>#\-]+", "", p).strip()
        if len(s) >= 12:  # 仅统计有信息量的句子，避免表头/短标签噪声
            out.append(s)
    return out


def extract_section(text: str, start_pat: str, end_pat: str | None) -> str:
    m = re.search(start_pat, text)
    if not m:
        return ""
    start = m.end()
    if end_pat:
        m2 = re.search(end_pat, text[start:])
        if m2:
            return text[start:start + m2.start()]
    return text[start:start + 1200]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kb", type=Path, default=DEFAULT_KB)
    ap.add_argument("--sample", type=int, default=5)
    ap.add_argument("--json", type=Path, default=None)
    args = ap.parse_args()

    files = sorted(args.kb.glob("拉片笔记_*.md"))
    if not files:
        raise SystemExit(f"未找到拉片笔记: {args.kb}")

    five_q_ok = 0
    when_not_specific = 0
    tag_counts = Counter()
    any_tag = 0
    sentence_owners = defaultdict(list)
    section_owners = defaultdict(list)
    sample_candidates = []
    missing_q = []

    for f in files:
        t = f.read_text(encoding="utf-8")
        hits = {k: bool(re.search(p, t)) for k, p in Q_PATTERNS.items()}
        if all(hits.values()):
            five_q_ok += 1
            sample_candidates.append(f.name)
        else:
            missing_q.append({"file": f.name, "missing": [k for k, v in hits.items() if not v]})

        wn = extract_section(t, Q_PATTERNS["when_not"], Q_PATTERNS["examples"])
        # 具体性：有数字（含小数/百分比）或有具体反例指代（末镜/平台卡/误读/勿/不要/不是）
        if re.search(r"\d", wn) or re.search(r"不要|勿|不能|不是|误|避坑|反例", wn):
            when_not_specific += 1

        for tag in ("✅", "🔸", "❌"):
            n = t.count(tag)
            if n:
                tag_counts[tag] += 1
        if any(tag in t for tag in ("✅", "🔸", "❌")):
            any_tag += 1

        for s in set(split_sentences(t)):
            sentence_owners[s].append(f.name)

        # 整节级查重：按 ## 标题切块
        for block in re.split(r"(?=^##\s)", t, flags=re.M):
            key = re.sub(r"[\s|`*>#\-]+", "", block)
            if len(key) >= 80:
                section_owners[key].append(f.name)

    dup_sentences = {s: fs for s, fs in sentence_owners.items() if len(fs) > 1}
    dup_sections = {s[:80]: fs for s, fs in section_owners.items() if len(fs) > 1}

    rng = random.Random(20261229)
    picked = rng.sample(sample_candidates, min(args.sample, len(sample_candidates)))
    src_audit = []
    for name in picked:
        t = (args.kb / name).read_text(encoding="utf-8")
        ex = extract_section(t, Q_PATTERNS["examples"], r"^---\s*$")
        src_audit.append({
            "file": name,
            "has_case_id": bool(re.search(r"20\d\d-\d\d-\d\d_[a-z0-9-]+", ex)),
            "has_evidence_path": bool(re.search(r"cases/|breakdown\.json|storyboard|shots/", ex)),
            "has_url_or_id": bool(re.search(r"https?://|抖音号|aweme|[A-Za-z0-9_-]{8,}", ex)),
            "excerpt": ex.strip().replace("\n", " ")[:220],
        })

    total = len(files)
    report = {
        "kb": str(args.kb),
        "total_notes": total,
        "five_q_complete": five_q_ok,
        "five_q_missing": missing_q,
        "when_not_specific": when_not_specific,
        "tag_notes_count": dict(tag_counts),
        "any_tag": any_tag,
        "cross_file_duplicate_sentences": len(dup_sentences),
        "duplicate_sentence_examples": [
            {"sentence": s[:100], "files": fs} for s, fs in list(dup_sentences.items())[:10]
        ],
        "identical_section_blocks": len(dup_sections),
        "source_audit_sample": src_audit,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
