---
name: ship
description: Build, test, commit and publish the app to the live website. Use when the owner says ship, deploy, publish, push or "put it online".
---
1. `git fetch`, then `git log HEAD..origin/main`. If someone pushed, `git pull --rebase` first.
2. `python build/build.py`, then `python tests/browser/check.py`. It must print ALL OK. Fix problems; never skip the check.
3. Look at real screenshots of what changed: iPhone SE, Pixel 7, 1280 px computer, light and dark theme.
4. `git diff --stat`: only expected files? No keys, student data, textbook scans or slides?
5. If this message did not already ask to publish, show the owner what will go live and ask. A push to main is live in about one minute.
6. Commit with a clear message (what changed for the students), push, wait about 80 s, then check the deployment:
   `gh api repos/ouSSama7zz/chinese-prep-app/commits/$(git rev-parse HEAD)/status --jq .state` must say `success`. Without `gh`, open the live site and look for the change.
7. Tell the owner in 3–6 short lines: what changed, what was checked, what is not done. Mention that the Claude artifact copy is now behind.
