#!/usr/bin/env python3
"""GitHub git 协议不可用时的 API 降级推送通道。

当本地代理对 github.com 的 CONNECT 返回 502、而 api.github.com 正常时，
用 REST Git Data API 把本地 HEAD 相对 origin/main 的变更同步到远端，
再把本地分支对齐到远端，避免历史分叉。

用法：python gh_api_push.py [repo_root]
"""
import base64
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
OWNER, REPO = "liaolibin412-png", "clip-study"
API = "https://api.github.com"


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, check=True,
                          text=True, encoding="utf-8", capture_output=True).stdout.strip()


def token():
    p = subprocess.run(["git", "credential", "fill"],
                       input="protocol=https\nhost=github.com\n\n",
                       text=True, capture_output=True)
    d = dict(l.split("=", 1) for l in p.stdout.splitlines() if "=" in l)
    if not d.get("password"):
        raise RuntimeError("未找到 GitHub 凭据")
    return d["password"]


def api(method, path, body, tok):
    req = urllib.request.Request(
        API + path, data=json.dumps(body).encode("utf-8") if body is not None else None,
        headers={"Authorization": "Bearer " + tok, "Accept": "application/vnd.github+json",
                 "User-Agent": "clip-study-auto-learn", "Content-Type": "application/json"},
        method=method)
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.load(r)


def main():
    if git("status", "--porcelain"):
        raise RuntimeError("工作区有未提交改动，请先 commit")
    head = git("rev-parse", "HEAD")
    parent = git("rev-parse", "origin/main")
    if head == parent:
        print("ALREADY_SYNCED")
        return
    changed = [p for p in git("diff", "--name-only", parent, head).splitlines() if p]
    message = git("log", "-1", "--format=%B", head)
    tok = token()

    base_tree = api("GET", f"/repos/{OWNER}/{REPO}/git/commits/{parent}", None, tok)["tree"]["sha"]
    entries = []
    for rel in changed:
        data = (ROOT / rel).read_bytes()
        blob = api("POST", f"/repos/{OWNER}/{REPO}/git/blobs",
                   {"content": base64.b64encode(data).decode("ascii"), "encoding": "base64"}, tok)
        entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    tree = api("POST", f"/repos/{OWNER}/{REPO}/git/trees",
               {"base_tree": base_tree, "tree": entries}, tok)
    commit = api("POST", f"/repos/{OWNER}/{REPO}/git/commits",
                 {"message": message, "tree": tree["sha"], "parents": [parent]}, tok)
    api("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/main",
       {"sha": commit["sha"], "force": False}, tok)

    # 本地对齐到远端（内容完全一致，避免分叉）
    git("fetch", "-q", "origin", "main")
    git("reset", "--hard", "-q", "origin/main")
    print(f"API_PUSH_OK files={len(changed)} commit={commit['sha'][:8]}")


if __name__ == "__main__":
    main()
