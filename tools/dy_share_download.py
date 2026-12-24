#!/usr/bin/env python3
"""从抖音分享短链/长链解析公开视频并下载（无需登录 cookie）。

原理：请求 iesdouyin.com/share/video/<aweme_id>/ 的移动端页面，
解析内嵌 window._ROUTER_DATA 中的 play_addr.url_list，再带 Android UA + Referer 下载。
仅用于用户提供的公开参考视频做拉片学习；若站点改版或返回风控页会明确报错。

用法：
  python dy_share_download.py "https://v.douyin.com/TOSu1wtSSNY/" [--out-dir <dir>]
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.request import Request, urlopen

UA = ("Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36")


def fetch(url: str, referer: str = "") -> bytes:
    headers = {"User-Agent": UA}
    if referer:
        headers["Referer"] = referer
    with urlopen(Request(url, headers=headers), timeout=30) as r:
        return r.read()


def resolve_id(short_url: str) -> str:
    req = Request(short_url, headers={"User-Agent": UA}, method="HEAD")
    with urlopen(req, timeout=20) as r:
        final = r.geturl()
    m = re.search(r"/video/(\d+)", final)
    if not m:
        raise RuntimeError(f"未能从重定向结果解析视频 ID：{final}")
    return m.group(1)


def parse_router(aweme_id: str) -> dict:
    html = fetch(f"https://www.iesdouyin.com/share/video/{aweme_id}/").decode("utf-8", "replace")
    i = html.find("window._ROUTER_DATA = ")
    if i < 0:
        raise RuntimeError("分享页未包含 window._ROUTER_DATA（可能触发风控或页面改版）")
    router, _ = json.JSONDecoder().raw_decode(html[html.find("{", i):])
    found = []

    def walk(o):
        if isinstance(o, dict):
            if "desc" in o and "video" in o:
                found.append(o)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(router)
    if not found:
        raise RuntimeError("router 数据中未找到视频对象")
    return found[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--out-dir", default="samples")
    args = ap.parse_args()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    aweme_id = (re.search(r"/video/(\d+)", args.url).group(1)
                if re.search(r"/video/(\d+)", args.url) else resolve_id(args.url))
    print(f"AWEME_ID={aweme_id}")
    info = parse_router(aweme_id)
    author = (info.get("author") or {}).get("nickname")
    desc = (info.get("desc") or "").replace("\n", " ")[:120]
    stats = info.get("statistics") or {}
    print(f"AUTHOR={author} | DESC={desc}")
    print(f"STATS={json.dumps(stats, ensure_ascii=False)}")
    urls = ((info.get("video") or {}).get("play_addr") or {}).get("url_list") or []
    if not urls:
        raise RuntimeError("play_addr.url_list 为空")
    play_url = urls[0]
    out = out_dir / f"douyin_{aweme_id}.mp4"
    r = subprocess.run([
        "curl", "-fL", "-m", "300", "-A", UA, "-e", "https://www.iesdouyin.com/",
        play_url, "-o", str(out), "-s", "-w", "HTTP:%{http_code} SIZE:%{size_download}\n"
    ], capture_output=True, text=True)
    print(r.stdout.strip() or r.stderr.strip())
    if r.returncode != 0:
        sys.exit(r.returncode)
    print(f"SAVED={out}")


if __name__ == "__main__":
    main()
