"""python tests/qa/test_session_start.py  -  runs a COPY of the hook in small git repos under dist/qa/.
QA_HOOK=<file> tests another copy of the hook."""
import json, os, re, shutil, socket, subprocess, sys, threading, time, unittest, uuid
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
HOOK = Path(os.environ.get("QA_HOOK") or REPO / ".claude/hooks/session_start.py").resolve()
BASE = REPO / "dist/qa" / ("ss-" + uuid.uuid4().hex[:8])
TODAY = datetime.now(timezone(timedelta(hours=8))).date()
ENV = {**os.environ, "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_TERMINAL_PROMPT": "0",
       "GIT_AUTHOR_NAME": "Test", "GIT_AUTHOR_EMAIL": "t@example.invalid", "GIT_COMMITTER_NAME": "Test", "GIT_COMMITTER_EMAIL": "t@example.invalid",
       "NO_PROXY": "127.0.0.1", "no_proxy": "127.0.0.1"}


def git(cwd, *a):
    subprocess.run(["git", "-C", str(cwd), *a], check=True, capture_output=True, env=ENV, timeout=20)


def commit(repo, name):
    (repo / name).write_text("x", encoding="utf-8")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", name)


def make():
    d = BASE / uuid.uuid4().hex[:6]
    seed, work = d / "remote", d / "work"
    for f in ("lib/exams.js", "wechat/group.json"):
        (seed / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO / f, seed / f)
    (seed / ".claude/hooks").mkdir(parents=True)
    shutil.copy(HOOK, seed / ".claude/hooks/session_start.py")
    git(seed, "init", "-q", "-b", "main")
    commit(seed, "first")
    git(d, "clone", "-q", str(seed), str(work))
    return seed, work


class T(unittest.TestCase):
    def run_hook(self, work):
        r = subprocess.run([sys.executable, str(work / ".claude/hooks/session_start.py")], capture_output=True, text=True,
                           encoding="utf-8", env=ENV, timeout=60, stdin=subprocess.DEVNULL)
        self.assertNotIn("Traceback", r.stderr, r.stderr[-600:])
        self.assertEqual(r.returncode, 0, r.stderr[-600:])
        return r.stdout

    def until(self, work, value):
        (work / "wechat/group.json").write_text(json.dumps({"until": value}), encoding="utf-8")

    def test_normal_real_files(self):
        out = self.run_hook(make()[1])
        self.assertIn("Same version as GitHub", out)
        real = re.findall(r"n: '([^']+)'.*?d: '([\d-]+)'", (REPO / "lib/exams.js").read_text(encoding="utf-8"))
        for name, d in real:
            (self.assertIn if date.fromisoformat(d) >= TODAY else self.assertNotIn)(f"{name} {d}", out)
        left = (date.fromisoformat(json.loads((REPO / "wechat/group.json").read_text(encoding="utf-8"))["until"]) - TODAY).days
        self.assertEqual("QR code" in out, left <= 2, out)

    def test_qr_dates(self):
        work = make()[1]
        for n, want in ((-1, "expired on"), (0, "expires today"), (1, "expires tomorrow"), (2, "expires in 2 days"), (3, None)):
            self.until(work, str(TODAY + timedelta(n)))
            out = self.run_hook(work)
            if want:
                self.assertIn(want, out, n)
            else:
                self.assertNotIn("QR code", out)

    def test_behind_ahead_dirty(self):
        seed, work = make()
        commit(seed, "theirs")
        commit(work, "mine")
        (work / "new.txt").write_text("x", encoding="utf-8")
        out = self.run_hook(work)
        for want in ("1 new commit(s) on GitHub", "1 local commit(s) not pushed", "1 changed file(s)"):
            self.assertIn(want, out)

    def test_remote_missing(self):
        work = make()[1]
        git(work, "remote", "set-url", "origin", str(BASE / "nothing-here"))
        out = self.run_hook(work)
        self.assertIn("could not be reached", out)
        self.assertNotIn("Same version", out)

    def test_network_refused(self):
        work = make()[1]
        git(work, "remote", "set-url", "origin", "http://127.0.0.1:1/x.git")
        self.assertIn("could not be reached", self.run_hook(work))

    def test_network_hangs_finishes_inside_hook_timeout(self):
        s = socket.socket()
        s.bind(("127.0.0.1", 0))
        s.listen(5)
        held = []

        def serve():
            try:
                while True:
                    held.append(s.accept()[0])
            except OSError:
                pass
        threading.Thread(target=serve, daemon=True).start()

        def drop():
            for c in [s, *held]:
                c.close()
        timer = threading.Timer(35, drop)  # a server that stays silent for 35 s
        timer.start()
        try:
            work = make()[1]
            git(work, "remote", "set-url", "origin", f"http://127.0.0.1:{s.getsockname()[1]}/x.git")
            t = time.time()
            out = self.run_hook(work)
            t = time.time() - t
            self.assertIn("could not be reached", out)
            self.assertLess(t, 30, f"took {t:.1f} s; .claude/settings.json kills the hook at 30 s")
        finally:
            timer.cancel()
            drop()

    def test_no_upstream(self):
        work = make()[1]
        git(work, "checkout", "-q", "-b", "side")
        out = self.run_hook(work)
        self.assertIn("Project status", out)
        self.assertNotIn("Same version", out)

    def test_group_json_missing_or_not_json(self):
        work = make()[1]
        for text in ("{broken", "", "{}", '{"until":"soon"}'):
            (work / "wechat/group.json").write_text(text, encoding="utf-8")
            self.assertIn("Project status", self.run_hook(work), text)
        (work / "wechat/group.json").unlink()
        self.assertIn("Project status", self.run_hook(work))

    def test_group_json_wrong_types(self):
        work = make()[1]
        for text in ('{"until":null}', '{"until":20270102}', "[]", '"2027-01-02"', "null"):
            with self.subTest(group_json=text):
                (work / "wechat/group.json").write_text(text, encoding="utf-8")
                self.run_hook(work)

    def test_exams_js_missing_or_broken(self):
        work = make()[1]
        p = work / "lib/exams.js"
        for data in (b"garbage", b"\xff\xfe\x00", b"{ n: 'X', d: '2027-13-45' }"):
            p.write_bytes(data)
            self.assertIn("Project status", self.run_hook(work), data)
        p.unlink()
        self.assertNotIn("Next exams", self.run_hook(work))


if __name__ == "__main__":
    def clear(fn, path, _):
        os.chmod(path, 0o700)
        fn(path)
    try:
        unittest.main(verbosity=1)
    finally:
        shutil.rmtree(BASE, onerror=clear)
