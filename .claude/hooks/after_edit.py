"""Runs after Claude Code edits a file. src/ or build/: builds index.html (2 s) and checks its JavaScript. api/, lib/ or admin.html: checks the JavaScript only.
Exit code 2 shows the problem to Claude at once; the edit itself stays."""
import json, os, re, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NODE = shutil.which("node")
LOCK = os.path.join(ROOT, "dist", "build.lock")


def stop(msg):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    print("After this edit (.claude/hooks/after_edit.py): " + msg, file=sys.stderr)
    sys.exit(2)


def syntax(code, name):
    if not NODE:
        return
    r = subprocess.run([NODE, "--check", "-"], input=code.encode("utf-8"), capture_output=True)
    if r.returncode:
        lines = [l.strip()[:200] for l in r.stderr.decode("utf-8", "replace").splitlines() if l.strip()]
        stop(f"JavaScript error in {name}: " + " | ".join(lines[:4]))


def page(name):
    t = open(os.path.join(ROOT, name), encoding="utf-8").read()
    for attrs, code in re.findall(r"<script\b([^>]*)>(.*?)</script>", t, re.S):
        if "json" not in attrs and code.strip():
            syntax(code, name)


def build():
    """One build at a time: two edits can finish in the same second."""
    os.makedirs(os.path.dirname(LOCK), exist_ok=True)
    end = time.time() + 30
    while True:
        try:
            os.close(os.open(LOCK, os.O_CREAT | os.O_EXCL))
            break
        except OSError:
            try:
                if time.time() - os.path.getmtime(LOCK) > 60:  # left over from a build that was stopped
                    os.remove(LOCK)
                    continue
            except OSError:
                pass
            if time.time() > end:
                stop("another build is still running (dist/build.lock). Build again in a minute.")
            time.sleep(0.2)
    try:
        r = subprocess.run([sys.executable, os.path.join(ROOT, "build", "build.py")], cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode:
            stop("the build fails (normal if a second edit must follow): " + (r.stderr or r.stdout)[-700:])
        page("index.html")
    finally:
        os.remove(LOCK)


path = json.loads(sys.stdin.buffer.read().decode("utf-8")).get("tool_input", {}).get("file_path", "")  # bytes: Windows would read Chinese or Arabic text wrongly
try:
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/") if path else ""
except ValueError:  # a file on another drive
    sys.exit(0)
if rel.startswith(("src/", "build/")):
    build()
elif rel == "admin.html":
    page(rel)
elif re.match(r"(api|lib)/.*\.js$", rel):
    syntax(open(os.path.join(ROOT, rel), encoding="utf-8").read(), rel)
