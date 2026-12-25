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


def local_tree():
    """本地 HEAD 的 {path: blob_sha}。用默认 ls-tree 输出（mode type sha\\tpath），
    不依赖 --format 的转义行为。"""
    out = git("ls-tree", "-r", "HEAD")
    m = {}
    for ln in out.splitlines():
        head, _, pth = ln.partition("\t")
        parts = head.split()
        if len(parts) == 3 and pth:
            m[pth.strip('"')] = parts[2]
    return m


def remote_tree_paths(sha):
    """远端 commit 的 tree（递归），返回 ({path: blob_sha}, tree_sha, 是否被截断)。"""
    commit = api("GET", f"/repos/{OWNER}/{REPO}/git/commits/{sha}", None, TOKEN)
    tree_sha = commit["tree"]["sha"]
    t = api("GET", f"/repos/{OWNER}/{REPO}/git/trees/{tree_sha}?recursive=1", None, TOKEN)
    m = {e["path"]: e["sha"] for e in t.get("tree", []) if e.get("type") == "blob"}
    return m, tree_sha, bool(t.get("truncated"))


TOKEN = None


def main():
    global TOKEN
    if git("status", "--porcelain"):
        raise RuntimeError("工作区有未提交改动，请先 commit")
    TOKEN = token()

    # 关键修复：以远端 head 的 tree 为 base_tree，只上传内容确实不同的路径，且不做删除。
    # 旧实现当远端 commit 不在本地历史时会 base_tree=None 全量重建 tree，
    # 从而静默丢弃「远端有、本地无」的文件（并发协作者的新案例会被抹掉）。
    parent = api("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/main", None, TOKEN)["object"]["sha"]
    message = git("log", "-1", "--format=%B")

    rmap, base_tree, truncated = remote_tree_paths(parent)
    lmap = local_tree()
    if not lmap:
        raise RuntimeError("本地 HEAD 文件表为空（ls-tree 解析失败），拒绝推送以免误报成功")
    if not rmap:
        raise RuntimeError("远端 tree 表为空，拒绝推送")
    if truncated:
        raise RuntimeError("远端 tree 递归结果被截断，差异集不可靠，拒绝推送（请改用 git 协议或先 fetch）")

    changed = [p for p, s in lmap.items() if rmap.get(p) != s]
    remote_only = [p for p in rmap if p not in lmap]
    print(f"远端 {len(rmap)} 文件 / 本地 {len(lmap)} / 待上传 {len(changed)} / 远端独有(保留不动) {len(remote_only)}")
    if len(changed) > 150:
        raise RuntimeError(f"差异文件过多({len(changed)})，疑似本地历史落后，先 fetch/rebase 再推")

    entries = []
    for rel in changed:
        # 必须上传 HEAD 里已归一化的 blob，而不是工作区原始字节：
        # 读盘会把 CRLF 原样推上去，绕开 git 的换行归一化，
        # 导致远端 blob sha 与本地提交永远不一致（表现为大量假差异）。
        data = subprocess.run([_git_exe(), "cat-file", "blob", "HEAD:" + rel],
                              cwd=ROOT, capture_output=True).stdout
        if not data and (ROOT / rel).stat().st_size > 0:
            continue
        blob = api("POST", f"/repos/{OWNER}/{REPO}/git/blobs",
                   {"content": base64.b64encode(data).decode("ascii"),
                    "encoding": "base64"}, TOKEN)
        entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    if not entries:
        print("API_PUSH_OK files=0（远端已与本地一致）")
        return
    tree = api("POST", f"/repos/{OWNER}/{REPO}/git/trees",
               {"tree": entries, "base_tree": base_tree}, TOKEN)
    commit = api("POST", f"/repos/{OWNER}/{REPO}/git/commits",
                 {"message": message, "tree": tree["sha"], "parents": [parent]}, TOKEN)
    api("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/main",
        {"sha": commit["sha"], "force": False}, TOKEN)

    # 尝试对齐本地 remote-tracking ref；git 协议不可用时跳过，不影响远端结果
    if has_object(commit["sha"]):
        git("update-ref", "refs/remotes/origin/main", commit["sha"])
    print(f"API_PUSH_OK files={len(changed)} commit={commit['sha'][:8]}")


if __name__ == "__main__":
    main()
