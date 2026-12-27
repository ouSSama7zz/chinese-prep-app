"""Runs before every shell command of Claude Code; only looks at `git push`.
Stops the push (exit code 2) when it is a force push, when a private file or a key is in the commits, or when index.html was not built and committed."""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PRIVATE = re.compile(r"(^|/)(CLAUDE\.local\.md|START-HERE\.md|SETUP-CLAUDE-CODE\.md|settings\.local\.json|\.env(\..*)?)$|\.(pdf|pptx?|docx?|xlsx?|sql\.gz|dump)$", re.I)
KEYS = re.compile(r"sb_secret_[A-Za-z0-9_-]{10,}|xkeysib-[A-Za-z0-9-]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}"
                  r"|eyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.|postgres(ql)?://[^\s:@/]+:[^\s@]{6,}@|-----BEGIN [A-Z ]*PRIVATE KEY-----")


def git(*a):
    r = subprocess.run(["git", "-C", ROOT, *a], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.stdout if r.returncode == 0 else ""


def stop(msg):
    print("Push stopped by .claude/hooks/check_push.py: " + msg, file=sys.stderr)
    sys.exit(2)


try:
    cmd = json.load(sys.stdin).get("tool_input", {}).get("command", "")
except Exception:
    sys.exit(0)
m = re.search(r"\bgit\b(?:\s+-[cC]\s+(?:\"[^\"]*\"|'[^']*'|\S+)|\s+--?[\w-]+(?:=\S+)?)*\s+push\b([^\n;|&]*)", cmd)
if not m:
    sys.exit(0)
args = m.group(1)
if re.search(r"(^|\s)(--force\S*|-[a-zA-Z]*f[a-zA-Z]*|\+\S+)(\s|$)", args):
    stop("force push. Use a normal push; if it is refused, run `git pull --rebase` first.")
if "--dry-run" in args:
    sys.exit(0)
if re.search(r"\bgit\b[^\n]*\b(add|commit)\b", cmd[:m.start()]):
    stop("commit and push are in one command. Commit first, then push in a second command, so that the commit can be checked.")

base = "origin/main" if git("rev-parse", "--verify", "origin/main") else ""
if base:
    files = [f for f in git("log", "--format=", "--name-only", "--diff-filter=AMR", base + "..HEAD").splitlines() if f]
    bad = sorted({f for f in files if PRIVATE.search(f)})
    if bad:
        stop("private or copyrighted files in the commits: " + ", ".join(bad[:8]) + ". The repo is public: remove them from the commits, not only with a new commit.")
    added = "\n".join(l for l in git("log", "-p", "--format=", base + "..HEAD", "--", ".", ":(exclude)index.html").splitlines() if l.startswith("+"))
    if KEYS.search(added):
        stop("something that looks like a key or password is in the commits. Do not print it. Remove it from the commits and tell the owner to replace that key.")
if git("status", "--porcelain", "--", "src", "build", "index.html").strip():
    stop("src/, build/ or index.html has changes that are not committed. Commit them first, or stash them if they are not part of this release.")
r = subprocess.run([sys.executable, os.path.join(ROOT, "build", "build.py")], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
if r.returncode:
    stop("the build fails: " + (r.stderr or r.stdout)[-600:])
if git("status", "--porcelain", "--", "index.html").strip():
    stop("index.html was not up to date. It is built now: test it, commit it, then push again.")
