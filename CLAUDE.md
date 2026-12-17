# CLAUDE.md — 中文 Exam prep (JUFE elementary Chinese)

A revision web app for one class of JUFE (Jiangxi University of Finance and Economics) beginner Chinese students, for their December 2026 exams:
Listening Thu 17 Dec · Speaking Interview Mon 21 Dec / Presentation Mon 28 Dec · Comprehensive (HSK 1–2) Tue 29 Dec · Reading Wed 30 Dec.
Owner: Oussama Ziane (study commissioner). Made by Harbil Abdelghafour, Oussama Ziane, Ayoub Akacha, Islame Chahboune and Hafasa Mounji.

Users are beginners, mostly on phones, many inside the WeChat browser in mainland China. Keep English simple. Phone layout matters most.

## How updates reach everyone

```
edit src/  →  python build/build.py  →  test  →  git commit + git push (branch main)  →  Vercel deploys in ~1 min
```
- Live site: https://chinese-prep-app.vercel.app (admin: /admin). GitHub: ouSSama7zz/chinese-prep-app (PUBLIC repo).
- **Never edit `index.html` or `lib/help.js` by hand** — they are generated. Edit `src/`, then build.
- Commit the generated `index.html` (and `lib/help.js`) together with the `src/` change: Vercel serves the committed files, it does not run the build.
- There is also a Claude artifact copy of the app (claude.ai). It can only be republished from a Claude chat (it needs `dist/artifact/index.html` + `src/data/*.json` + `audio/*.mp3` uploaded with the artifact tools). The website is the main version.

## Layout

```
index.html            GENERATED website (everything inlined except audio)
admin.html            admin dashboard (hand-written, not generated)
audio/                64 MP3 bundles (teacher-style voice, female f / male m; words, slow words, sentences, slow sentences)
api/*.js              Vercel serverless backend: register, login, track, progress, feedback, chat, admin
lib/db.js             Supabase REST helper, rate limits, token hashing
lib/help.js           GENERATED from src/app/help_guide.md (the AI assistant's knowledge)
supabase/schema.sql   database schema + SQL functions (run in the Supabase SQL Editor)
vercel.json           headers/caching.   .vercelignore keeps src/ build/ tools/ tests/ out of the deployment
src/app/base.html     the original app core (HTML + CSS + JS): Listening subject, write practice, quizzes, lesson check, mocks
src/app/subj.js       everything added later: subject hub (Speaking/Reading/Comprehensive), plan + time tracking, calendar,
                      notebook, tracker, memorize, feedback, hide-pinyin switch, phone tab bar, Next-part button,
                      lesson-check resume, AI assistant 小助 …  (inserted into base.html by build/patch.py)
src/app/subj.css      styles for subj.js (phone rules inside @media (max-width:600px))
src/app/views.css     styles for older views
src/app/gate.js/.css  WEBSITE ONLY: sign-up/log-in page, usage tracking, progress sync, feedback sender
src/app/help_guide.md the app guide the AI assistant answers from — UPDATE IT when you change a feature
src/data/data.json    Listening: LIB (words), SENT, NOTES, TITLES, MOCK, IDX (audio index)
src/data/data_S/R/C.json  Speaking / Reading / Comprehensive: LIB, SENT, NOTES, TITLES, BANK, DLG
src/data/strokes.json Hanzi stroke data for Hanzi Writer.  nbdict.json pinyin→Hanzi notebook dictionary.  chars.json per-character meanings (CC-CEDICT)
src/vendor/           hw.js (Hanzi Writer 3.7.3), icons.js, fonts/ (Figtree + Noto Sans SC subset)
build/build.py        runs patch.py then build_web.py
build/patch.py        base.html + R() replacements + subj.js/subj.css → dist/artifact/index.html, lib/help.js
build/build_web.py    dist/artifact/index.html → index.html: inline data/fonts/libs, website replacements, add gate
tools/                historical scripts that CREATED the data and audio (absolute sandbox paths, need textbooks/TTS models
                      that are not in this repo). Reference only — normal updates never need them.
tests/server/         local backend: mock.js (Supabase stand-in on Postgres) + app2.js (Vercel-like server) + fakeai.js
tests/browser/        example Playwright test scripts (paths inside may need adjusting)
```

## Build rules (read before editing)

- `build/patch.py` uses `R(old, new, count)`: each `old` must appear in `base.html` exactly `count` times, or the build stops.
  If you edit `base.html`, re-run the build and fix any failing `R()`.
- `subj.js` is inserted AFTER the `R()` replacements run, so code in subj.js is NOT seen by `R()`. To change subj.js, edit subj.js directly.
- New `R()` patches go before the line `# --- time done per step` in patch.py.
- App code runs inside one block `{ ... }`: `let`/`const` are block-scoped, not on `window`. Hooks for outside scripts: `window.__trk`, `window.__fb`.
- `build_web.py` asserts: no `window.claude` left (artifact-only features are replaced with web versions) and no external URLs (everything is inlined because external CDNs are slow/blocked in China). Add new `R()` lines there when you add artifact-only code.
- **No `light-dark()` in CSS** (old WeChat/iOS browsers). Use variables in `:root` + `@media (prefers-color-scheme:dark)` — see the top of the 小助 block in subj.css.
- Watch for class-name collisions with base.html (e.g. `.pulse`, `.prog` already exist).
- Fixed-position elements have `offsetParent === null`; check visibility with `getClientRects().length`.
- Phone breakpoint: `max-width:600px`. Bottom tab bar is 58px; floating buttons on the right: notebook (70px), Next part (130px), 小助 (130/194px). Writing boxes keep a free strip on the right for them.

## App state (localStorage)

- `write15-v1` = `prog` (per-word writing progress `{r,m,x,v(memorized time)}`, plan ticks `#plan2` (Listening) / `#planS|R|C`, lesson checks `#lc<l>` / `#lc<S><l>`, mocks…)
- Keys starting `w15-` or `write15-` sync to the student's account via /api/progress (except w15-tok, w15-name, w15-pend, w15-savedAt).
  e.g. `w15-time` (study seconds per part), `w15-tday`, `w15-stats`, `w15-pstep` (current plan step), `w15-lcrun` (lesson check in progress), `w15-sopt` (speaking option).
- `cai-hist` (assistant chat, sessionStorage), `cai-hi` (greeting count), `cfb-queue` (offline feedback) are not synced.

## Backend (Vercel + Supabase)

- Env vars (Vercel → Settings → Environment Variables): `SUPABASE_URL`, `SUPABASE_SECRET_KEY` (from the Vercel–Supabase integration), `ADMIN_KEY` (admin password, ≥12 chars),
  AI assistant: `ANTHROPIC_API_KEY` (recommended, model `claude-haiku-5-5`) or `GEMINI_API_KEY`; optional `CHAT_MODEL`, `CHAT_PER_DAY` (default 40), `CHAT_ALL_PER_DAY` (1500).
  Env var changes only apply after a new deployment (push a commit).
- Database: private schema `app` (students, tokens (sha256 only), events, rate_limits, progress, feedback), RLS on; only SECURITY DEFINER functions `app_*`
  callable by service_role. Change `supabase/schema.sql` and re-run it in the Supabase SQL Editor (it is idempotent).
- Students: sign up with name + WeChat ID (+ consent), log in with WeChat ID; token valid 365 days. No passwords by design.
- /api/chat: logged-in students only; limits 6/min, 40/day per student, 1500/day total; sends no name/WeChat ID to the AI.

## Testing

- Quick: open `index.html` directly in a browser (no login gate on file://; the assistant answers from the guide).
- Full backend locally: Postgres with `supabase/schema.sql` loaded into a database `t2` (user postgres / pw), then
  `cd tests/server && npm install && node mock.js` and `ANTHROPIC_API_KEY=test node -r ./fakeai.js app2.js` → http://127.0.0.1:8080 (admin key `test-admin-key-123`).
- Check phones (Playwright devices "Pixel 7", "iPhone SE"), dark mode, and desktop. Look for page errors.

## Content & audio

- Words/sentences/dialogues live in `src/data/*.json`. Each Library word has a topic in field `k` (Library → Sort by Topic);
  after adding words run `python tools/data/categories.py` (add the new word to a topic list there first).
- Arabic meanings (optional, "English + العربية"): `src/data/ar.json` = {w:{English meaning: Arabic}, s:{English sentence: Arabic}}, built by
  `python tools/data/arabic/build_ar.py` from the TSV files there (export words_en.tsv/sents_en.tsv, translate into *_ar_*.tsv). New words/sentences
  without a translation simply show English only. Runtime: arData() in subj.js keeps the original in w.e0 / sentence[3].
- Pictures & emoji: Microsoft Fluent Emoji Flat (MIT) + Twemoji flags (CC BY 4.0), embedded as SVG in src/vendor/icons.js by
  `cd tools/data/emoji && npm install && python build_emoji.py` (PIC = old picture keys → emoji, WORD_PIC = word → emoji, UI = interface emoji;
  draw UI emoji with emo('name')). Keys without an emoji keep the original hand-drawn SVG in icons.js.
- Plans close automatically the day after each exam (examOver/renderPlanClosed in subj.js).
- Audio for them is in `audio/` bundles indexed by `IDX` in data.json; new text has no recording
  unless audio is generated (the original pipeline in tools/audio used local TTS models, not included — 3.4 GB). Without a recording the app falls back to the device voice.
- Copyright: the official textbooks are the main reference; do NOT add textbook scans/PDFs to this PUBLIC repo. The supervisor asked that the link not be posted in the official class group.
- Pending ideas: Speaking presentation topics (waiting for the teacher's 10 topics: part-split sentences with hanzi + pinyin + English + audio);
  possibly remove the textbook dialogues (promised to the supervisor); run the latest schema.sql (feedback + progress stats in admin).

## Secrets

Never commit keys or passwords. Never print env var values. The admin password and API keys are typed by the owner in Vercel only.
