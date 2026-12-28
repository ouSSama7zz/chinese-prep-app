"""Runs when a Claude Code session starts. Prints the state of the project for Claude: GitHub, next exam, WeChat QR code. It changes no files."""
import json, os, re, subprocess
from datetime import date, datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TODAY = datetime.now(timezone(timedelta(hours=8))).date()  # China time


def git(*a, timeout=10):
    try:
        # fetch: no pipes, or Windows waits for git's helper process after the time limit
        out = {"stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL} if a[0] == "fetch" else {"capture_output": True, "text": True, "encoding": "utf-8", "errors": "replace"}
        r = subprocess.run(["git", "-C", ROOT, *a], **out, timeout=timeout,
                           stdin=subprocess.DEVNULL, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"})
        return (r.stdout or "").strip() if r.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def read(p):
    return open(os.path.join(ROOT, p), encoding="utf-8").read()


def days(d):
    n = (d - TODAY).days
    return "today" if n == 0 else "tomorrow" if n == 1 else f"in {n} days"


out = [f"Project status, {TODAY} (China time):"]
online = git("fetch", "--quiet") is not None
n = (git("rev-list", "--left-right", "--count", "HEAD...@{u}") or "").split()
if not online:
    out.append("- GitHub could not be reached: run `git pull` before you change files.")
if len(n) == 2:
    if n[1] != "0":
        out.append(f"- {n[1]} new commit(s) on GitHub: run `git pull` before you change files.")
    if n[0] != "0":
        out.append(f"- {n[0]} local commit(s) not pushed yet.")
    if n == ["0", "0"] and online:
        out.append("- Same version as GitHub.")
dirty = (git("status", "--porcelain") or "").splitlines()
if dirty:
    out.append(f"- {len(dirty)} changed file(s) not committed.")
try:
    exams = sorted((date.fromisoformat(d), name) for name, d in re.findall(r"n: '([^']+)'.*?d: '(\d{4}-\d\d-\d\d)'", read("lib/exams.js")))
    nxt = [f"{name} {d} ({days(d)})" for d, name in exams if d >= TODAY]
    out.append("- Next exams: " + ", ".join(nxt) + ". Small, tested changes only." if nxt else "- No class exam left in lib/exams.js.")
except (OSError, ValueError):
    pass
try:
    u = date.fromisoformat(json.loads(read("wechat/group.json"))["until"])
    if u < TODAY:
        out.append(f"- The WeChat group QR code expired on {u}: ask the owner for a new one.")
    elif (u - TODAY).days <= 2:
        out.append(f"- The WeChat group QR code expires {days(u)} ({u}): remind the owner to send a new one.")
except (OSError, ValueError, KeyError, TypeError):
    pass
print("\n".join(out))
