"""Build everything:  python build/build.py
  1. build/patch.py     src/app/* -> dist/artifact/index.html + lib/help.js
  2. build/build_web.py dist/artifact/index.html -> index.html (the website)
Then commit and push to GitHub: Vercel deploys the new version in about a minute."""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
for step in ('patch.py', 'build_web.py'):
    r = subprocess.run([sys.executable, os.path.join(here, step)])
    if r.returncode: sys.exit(f'Build failed in {step}')
print('Build OK -> index.html. Test it, then: git add -A && git commit -m "..." && git push')
