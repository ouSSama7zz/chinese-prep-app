---
name: release
description: Build, test, review and publish the app to the live website. Use when the owner says release, ship, deploy, publish, push or "put it online".
---
A push to main is live for real students in about one minute.
1. `git fetch`, then `git log HEAD..origin/main`. If someone pushed, `git pull --rebase` first.
2. `python build/build.py`, then `python tests/browser/check.py`. It must print ALL OK. Also run `learn.py` or `reading_mock.py` if that part changed. Fix problems; never skip the check.
3. Look at real screenshots of what changed: iPhone SE, Pixel 7, 1280 px computer, light and dark theme. For a bigger change, let the `student-tester` agent use it like a student; for new or changed meanings, ask `translation-checker`.
4. Review: `git add -A -N`, then `git diff HEAD --output=dist/review.diff -- . ":(exclude)index.html"`, and ask the `reviewer` agent to review `dist/review.diff`. Fix what it marks BLOCKER. If `api/`, `lib/`, `build/`, `.claude/hooks/` or a script changed, run `code-reviewer` and `qa` at the same time as `reviewer`, and fix what is Blocking or failed. Skip this only for a text or date change of a few lines.
5. `git diff --stat`: only expected files? No keys, student data, textbook scans or slides?
6. If the owner's message did not already ask to publish, show him what will go live and ask.
7. Commit `src/` and `index.html` together, with a message that says what changed for the students. Push. The hook `check_push.py` stops the push if `check.py` has not passed for this version, if index.html is not up to date or if a private file is in it.
8. Wait about 80 s, then check the deployment:
   `gh api repos/ouSSama7zz/chinese-prep-app/commits/$(git rev-parse HEAD)/status --jq .state` must say `success`. Without `gh`, use the Vercel MCP server or open the live site and look for the change.
   Also look at the GitHub check of this commit: `gh run list --workflow check.yml --limit 1`. If it failed, read `gh run view <id> --log-failed`.
9. Tell the owner in 3 to 6 short lines: what changed, what was checked, what is not done, and that the Claude artifact copy is behind. Offer a short WeChat message if students will notice the change.

If the live site is broken: `git revert HEAD`, build, commit, push. Then find the cause.
