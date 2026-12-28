"""Remembers which version of the website passed check.py. check.py writes the stamp, .claude/hooks/check_push.py reads it before a push."""
import hashlib, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FILES = ['index.html', 'admin.html', 'lib/exams.js', 'exams.ics', 'api/track.js']  # everything check.py looks at
STAMP = os.path.join(ROOT, 'dist', 'check-ok.txt')
def digest():
    h = hashlib.sha256()
    for f in FILES: h.update(open(os.path.join(ROOT, f), 'rb').read().replace(b'\r\n', b'\n') + b'\0')
    return h.hexdigest()
def save(d):
    os.makedirs(os.path.dirname(STAMP), exist_ok=True); open(STAMP, 'w').write(d)
def clear():
    if os.path.isfile(STAMP): os.remove(STAMP)
def passed():
    return os.path.isfile(STAMP) and open(STAMP).read().strip() == digest()
