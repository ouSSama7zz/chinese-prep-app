---
paths:
  - "tests/browser/**"
---

# Browser tests

- `check.py` must print ALL OK before every push: translations complete, exam dates equal in all places, `index.html` built, every page on phone and computer without errors or sideways scrolling. A new page must be added to its `VIEWS` list, to `VIEWS` in `api/track.js` and to `SEC` in `admin.html`. When all is OK it writes `dist/check-ok.txt`; the push hook needs it (`stamp.py`).
- `helper.py`: `page(browser, device, js, time='2026-12-31T09:00:00+08:00')` opens the app with a fake date and settings. For a new feature, write a small script with `from helper import *` and look at the screenshots. Example: `learn.py`.
- Devices: Playwright "iPhone SE" (very small), "Pixel 7", and a computer. Also dark mode and one other language.
- Quick look: open `index.html` directly in a browser (no login on `file://`).
- Test like a student: click the buttons, give wrong answers, reload in the middle, use an account with old progress.
- `tests/qa/`: tests of scripts and endpoints with fake servers. `node --test tests/qa/track.test.js` after a change to `api/track.js` or `lib/db.js`; `python tests/qa/test_session_start.py` (75 s) after a change to that hook.
