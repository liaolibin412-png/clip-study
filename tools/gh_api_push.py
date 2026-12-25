#!/usr/bin/env python3
"""GitHub git 协议不可用时的 API 降级推送通道。

当本地代理对 github.com 的 CONNECT 返回 502、而 api.github.com 正常时，
用 REST Git Data API 把本地 HEAD 的内容同步到远端 main。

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


def _git_exe():
    r"""PATH 里的 Git\cmd 在本机是空壳（which 能命中但无法执行）；逐个候选实测。"""
    import os
    import shutil
    cands = []
    g = shutil.which("git")
    if g:
        cands.append(g)
    cands += [
        r"C:\Users\Administrator\.qoderworkcn\bin\git\bin\git.exe",
        r"C:\Users\Administrator\.workbuddy\binaries\git\bin\git.exe",
        r"C:\Program Files\Git\bin\git.exe",
    ]
    for cand in cands:
        if not Path(cand).is_file():
            continue
        try:
            subprocess.run([cand, "--version"], capture_output=True, check=True)
        except OSError:
            continue
        return cand
    raise RuntimeError("git 不可用：无法执行 API 降级推送所需的本地 git 命令")



def git(*args, check=True):
    return subprocess.run([_git_exe(), *args], cwd=ROOT, check=check,
                          text=True, encoding="utf-8", capture_output=True).stdout.strip()


def token():
    p = subprocess.run([_git_exe(), "credential", "fill"],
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


def has_object(sha):
    return subprocess.run([_git_exe(), "cat-file", "-e", sha + "^{commit}"],
                          cwd=ROOT, capture_output=True).returncode == 0


def main():
    if git("status", "--porcelain"):
        raise RuntimeError("工作区有未提交改动，请先 commit")
    tok = token()
    parent = api("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/main", None, tok)["object"]["sha"]
    message = git("log", "-1", "--format=%B")

    # 本地有该对象则只推增量；否则全量同步（保证内容一致，不依赖 git 网络）
    if has_object(parent):
        changed = [p for p in git("diff", "--name-only", parent, "HEAD").splitlines() if p]
        base_tree = api("GET", f"/repos/{OWNER}/{REPO}/git/commits/{parent}", None, tok)["tree"]["sha"]
    else:
        changed = [p for p in git("ls-tree", "-r", "--name-only", "HEAD").splitlines() if p]
        base_tree = None

    entries = []
    for rel in changed:
        data = (ROOT / rel).read_bytes()
        blob = api("POST", f"/repos/{OWNER}/{REPO}/git/blobs",
                   {"content": base64.b64encode(data).decode("ascii"), "encoding": "base64"}, tok)
        entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    body = {"tree": entries}
    if base_tree:
        body["base_tree"] = base_tree
    tree = api("POST", f"/repos/{OWNER}/{REPO}/git/trees", body, tok)
    commit = api("POST", f"/repos/{OWNER}/{REPO}/git/commits",
                 {"message": message, "tree": tree["sha"], "parents": [parent]}, tok)
    api("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/main",
       {"sha": commit["sha"], "force": False}, tok)

    # 尝试对齐本地 remote-tracking ref；git 协议不可用时跳过，不影响远端结果
    if has_object(commit["sha"]):
        git("update-ref", "refs/remotes/origin/main", commit["sha"])
    print(f"API_PUSH_OK files={len(changed)} commit={commit['sha'][:8]}")


if __name__ == "__main__":
    main()
