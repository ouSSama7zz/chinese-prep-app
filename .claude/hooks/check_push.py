"""Runs before every shell command of Claude Code; only looks at `git push`.
Stops the push (exit code 2) when it is a force push, when a private file or a key is in the commits, when index.html was not built and committed, or when this version did not pass tests/browser/check.py."""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PRIVATE = re.compile(r"(^|/)(CLAUDE\.local\.md|START-HERE\.md|SETUP-CLAUDE-CODE\.md|settings\.local\.json|\.env(\..*)?)$|\.(pdf|pptx?|docx?|xlsx?|csv|sql|sql\.gz|dump)$", re.I)
ALLOWED = {"supabase/schema.sql"}  # the only .sql file: no student data in it
KEYS = re.compile(r"sb_secret_[A-Za-z0-9_-]{10,}|xkeysib-[A-Za-z0-9-]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{30,}"
                  r"|eyJ[A-Za-z0-9_-]{15,}\.eyJ[A-Za-z0-9_-]{15,}\.|postgres(ql)?://[^\s:@/]+:[^\s@]{6,}@|-----BEGIN [A-Z ]*PRIVATE KEY-----")


def stop(msg):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    print("Push stopped by .claude/hooks/check_push.py: " + msg, file=sys.stderr)
    sys.exit(2)


def git(*a, need=True):
    r = subprocess.run(["git", "-C", ROOT, "-c", "core.quotePath=false", *a], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode and need:
        stop("git " + a[0] + " failed, so the commits could not be checked: " + r.stderr[-300:])
    return r.stdout if r.returncode == 0 else ""


def pushes(cmd):
    """Looks at every push in the command. Returns True when at least one is real (not a dry run)."""
    real = False
    for m in re.finditer(r"\bgit\b(?:\s+-[cC]\s+(?:\"[^\"]*\"|'[^']*'|\S+)|\s+--?[\w-]+(?:=\S+)?)*\s+push\b([^\n;|&]*)", cmd):
        args = m.group(1)
        if re.search(r"(^|\s)(--force\S*|--mirror|--delete|--prune|-[a-zA-Z]*[fd][a-zA-Z]*|\+\S+|:\S+)(\s|$)", args):
            stop("it would overwrite or delete commits online. Use a normal push; if it is refused, run `git pull --rebase` first.")
        if "--dry-run" in args:
            continue
        if re.search(r"\bgit\b[^\n]*\b(add|commit|pull|merge|rebase|cherry-pick|revert)\b", cmd[:m.start()]):
            stop("the same command changes the commits first (commit, pull, merge ...). Do that first, then push in a second command, so that the commits can be checked.")
        real = True
    return real


def check():
    files = []
    base = "origin/main" if git("rev-parse", "--verify", "origin/main", need=False) else ""
    if base:
        files = [f.strip('"') for f in git("log", "--format=", "--name-only", "--diff-filter=AMR", base + "..HEAD").splitlines() if f]
        bad = sorted({f for f in files if PRIVATE.search(f) and f not in ALLOWED})
        if bad:
            stop("private or copyrighted files in the commits: " + ", ".join(bad[:8]) + ". The repo is public: remove them from the commits, not only with a new commit.")
        added = "\n".join(l for l in git("log", "-p", "--format=", base + "..HEAD", "--", ".", ":(exclude)index.html").splitlines() if l.startswith("+"))
        if KEYS.search(added):
            stop("something that looks like a key or password is in the commits. Do not print it. Remove it from the commits and tell the owner to replace that key.")
    if git("status", "--porcelain", "--", "src", "build", "index.html", "admin.html", "api", "lib", "exams.ics").strip():
        stop("src/, build/, api/, lib/, index.html, admin.html or exams.ics has changes that are not committed. Commit them first, or stash them if they are not part of this release.")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "build", "build.py")], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        stop("the build fails: " + (r.stderr or r.stdout)[-600:])
    if git("status", "--porcelain", "--", "index.html").strip():
        stop("index.html was not up to date. It is built now: test it, commit it, then push again.")
    sys.path.insert(0, os.path.join(ROOT, "tests", "browser"))
    import stamp
    if (not base or set(files) & set(stamp.FILES)) and not stamp.passed():
        stop("this version of the website has not passed the check. Run `python tests/browser/check.py`; it must print ALL OK. Then push again.")


raw = sys.stdin.buffer.read()  # bytes: Windows would read Chinese or Arabic text with the wrong alphabet
try:
    if pushes(json.loads(raw.decode("utf-8")).get("tool_input", {}).get("command", "")):
        check()
except Exception as e:  # never let a push through because this script has a problem
    if b"push" in raw:
        stop("the check itself failed (" + type(e).__name__ + ": " + str(e)[:200] + "). Repair the hook first.")
