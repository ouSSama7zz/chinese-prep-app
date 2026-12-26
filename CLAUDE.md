# CLAUDE.md — 中文 Exam prep (JUFE elementary Chinese)

A revision web app for one class of JUFE (Jiangxi University of Finance and Economics) beginner Chinese students, for their December 2026 exams:
Listening Thu 17 Dec · Speaking Interview Mon 21 Dec / Presentation Mon 28 Dec · Introduction to China Fri 25 Dec (calendar only, no content) · Comprehensive (HSK 1–2) Tue 29 Dec · Reading Thu 31 Dec.
Owner: Oussama Ziane (study commissioner). Made by Harbil Abdelghafour, Oussama Ziane, Ayoub Akacha, Islame Chahboune and Hafasa Mounji.

Users are beginners, mostly on phones, many inside the WeChat browser in mainland China. Keep English simple. Phone layout matters most.

## How updates reach everyone

```
edit src/  →  python build/build.py  →  test  →  git commit + git push (branch main)  →  Vercel deploys in ~1 min
```
- Live site: https://chinese-prep-app.vercel.app (admin: /admin). GitHub: ouSSama7zz/chinese-prep-app (PUBLIC repo).
- **Never edit `index.html` by hand** — they are generated. Edit `src/`, then build.
- Commit the generated `index.html` together with the `src/` change: Vercel serves the committed files, it does not run the build.
- There is also a Claude artifact copy of the app (claude.ai). It can only be republished from a Claude chat (it needs `dist/artifact/index.html` + `src/data/*.json` + `audio/*.mp3` uploaded with the artifact tools). The website is the main version.

## Layout

```
index.html            GENERATED website (everything inlined except audio)
admin.html            admin dashboard (hand-written, not generated)
audio/                141 MP3 bundles (teacher-style voice, female f / male m; words, slow words, sentences, slow sentences)
api/*.js              Vercel serverless backend: register, login, track, progress, feedback, admin
lib/db.js             Supabase REST helper, rate limits, token hashing
supabase/schema.sql   database schema + SQL functions (run in the Supabase SQL Editor)
vercel.json           headers/caching.   .vercelignore keeps src/ build/ tools/ tests/ out of the deployment
src/app/base.html     the original app core (HTML + CSS + JS): Listening subject, write practice, quizzes, mocks
src/app/learn.js      Learn (listen, hanzi, pinyin, meaning), the lesson check, and the separate optional Writing section (inserted after subj.js by patch.py)
src/app/subj.js       everything added later: subject hub (Speaking/Reading/Comprehensive), plan + time tracking, calendar,
                      notebook, tracker, memorize, feedback, hide-pinyin switch, phone tab bar, Next-part button,
                      lesson-check resume …  (inserted into base.html by build/patch.py)
src/app/subj.css      styles for subj.js (phone rules inside @media (max-width:600px))
src/app/views.css     styles for older views
src/app/gate.js/.css  WEBSITE ONLY: sign-up/log-in page, usage tracking, progress sync, feedback sender
src/data/data.json    Listening: LIB (words), SENT, NOTES, TITLES, MOCK, IDX (audio index)
src/data/data_S/R/C.json  Speaking / Reading / Comprehensive: LIB, SENT, NOTES, TITLES, BANK, DLG
src/data/strokes.json Hanzi stroke data for Hanzi Writer.  nbdict.json pinyin→Hanzi notebook dictionary.  chars.json per-character meanings (CC-CEDICT)
src/vendor/           hw.js (Hanzi Writer 3.7.3), icons.js, fonts/ (Figtree + Noto Sans SC subset)
build/build.py        runs patch.py then build_web.py
build/patch.py        base.html + R() replacements + subj.js/subj.css → dist/artifact/index.html
build/build_web.py    dist/artifact/index.html → index.html: inline data/fonts/libs, website replacements, add gate
tools/                historical scripts that CREATED the data and audio (absolute sandbox paths, need textbooks/TTS models
                      that are not in this repo). Reference only — normal updates never need them.
tests/server/         local backend: mock.js (Supabase stand-in on Postgres) + app2.js (Vercel-like server)
tests/browser/        check.py = run before every push; reading_mock.py = plays the Reading mock; helper.py = shared setup
```

## My-Laoshi: HSK 1–4 (from 1 Jan 2027)

- After the class exams (from 1 Jan 2027) the app shows **My-Laoshi** (我的老师): subjects HSK 1–4 (`H1`–`H4` in SUBJ_INFO), class exams behind a
  "Class exams" button. Only ONE group is ever on the page (subjKeys: HSK levels or class exams; the button switches). Before that date HSK is hidden for everyone.
  Owner preview: `?preview=laoshi` (this tab only, `?preview=off` to undo). The old synced flag w15-preview is ignored and removed.
- Data: `hsk/data_H1..4.json` (LIB with per-word Arabic `ar`, SENT, NOTES = key grammar, TITLES = units by topic, DLG, BANK mock, GUIDE = exam format/counts/
  tips/grammar/handwriting characters, PYM) and `hsk/strokes_H1..4.json` (extra Hanzi Writer data). They are NOT inlined: loaded from /hsk/ when a level opens.
- Rebuild the HSK data: `tools/data/hsk/` — merge_words.py → topics.py → pick_sent.py → build_hsk.py, then `cd tools/data/emoji && python build_emoji.py`
  (pictures), then `python build/build.py`. Translations: tr_*.tsv (English + Arabic), sentences: sent_pick.tsv + sent_en_*.tsv (reviewed English; X = own sentence).
  Hand-written guide, grammar and dialogues: content_hsk.py. Sources: hsk30 (MIT), complete-hsk-vocabulary (MIT), Tatoeba (CC BY 2.0 FR), hanzi-writer-data (Arphic PL).
- HSK plan is self-paced (planH: 1–3 units a day, always continues from today, finished units disappear); audio = device voice (no recordings), via auPlay/sayEnd.

## Personal plan and reminders (24 Dec 2026)

- Speaking / Comprehensive / Reading plans are made for each student each day (planAdapt in subj.js): always start today, no past days, unfinished work is
  spread over the days left, by priority (`p` in planTasks: 1 most important … 4 only with spare time; what does not fit goes to "If you have more time").
  One study time a day for all exams (prog['#pbAll'], default 4 h) is shared by planShare. Today's list is frozen once a day in prog['#pd'+subject].
  Steps are also done without a tick when the app knows it (planKnown: study time, check ≥80%, 90% of the words known, coach stars).
- Exam dates are in FOUR places: SUBJ_INFO/SOPT_INFO/calEvents (subj.js), EXAMS (admin.html), lib/exams.js (emails), exams.ics (phone calendar). Change all of them.
- Writing: a mistake adds 1 extra try, once per word (EXMAX in patch.py).
- Email (…@gmail.com / …@outlook.com only) is required at sign-up and log-in, and must match the account. Old accounts are asked once (api/email.js, gate.js askMail).
- Reminders: card in the app once a day (remOpen, exams ≤4 days away), exams.ics with alarms, emails by api/cron.js (Vercel cron, 08:00–09:00 China, at most one
  email a day per student: 4 days before, 1 day before, or a plan reminder after a day without opening the app). Texts and rules: lib/mail.js. Unsubscribe: api/unsub.js.
- Everything works without the new SQL functions (NO_SCHEMA fallback): emails are then checked but not stored.

### Presentation: My information (24 Dec 2026)

- Form (renderMeForm in subj.js) with name, gender, age, birthday, country, city, languages, hobbies, major, family, food… → meVal(topic, gap) fills the talks of
  topics 1, 2, 3, 5, 7, 10; pcLines adds the extra sentences. Order: choice in step 2 > My information > example (dotted).
- Saved in localStorage `cpa-me` ONLY (personal data: never sync it, never send it to the server; cleared at log out).
- Names, countries, cities, languages, jobs with checked pinyin: tools/data/speaking/profile.py → BANK.ME. Add new ones there (check the printed pinyin by eye).
- Audio: talkPlay plays the whole recording, else the recorded parts (split at ，。), else the device voice. Voice follows the gender.
  Recorded parts (24 Dec 2026): 我叫+name, 我是+country+人, ages 16–35, 我家在+city, majors, time in China, birthday (month + day). Not recorded because the check failed: 突尼斯, 的黎波里, 拉各斯.

### Reminder emails: on/off — currently OFF (paused by the owner, 24 Dec 2026; turn on only when he asks)

To turn on: `MAIL_ON = true` in lib/mail.js, `MAILON=true` in src/app/gate.js, and add to vercel.json
`"functions":{"api/cron.js":{"maxDuration":60}},"crons":[{"path":"/api/cron","schedule":"0 0 * * *"}]`; then build and push.
Needs the latest schema.sql and BREVO_API_KEY, MAIL_FROM, CRON_SECRET. Students who sign up while it is off did NOT agree to reminder emails
(the consent text is different): ask them before sending. The email field at sign-up / log-in, the reminder card and exams.ics stay on.

## Build rules (read before editing)

- `build/patch.py` uses `R(old, new, count)`: each `old` must appear in `base.html` exactly `count` times, or the build stops.
  If you edit `base.html`, re-run the build and fix any failing `R()`.
- `subj.js` is inserted AFTER the `R()` replacements run, so code in subj.js is NOT seen by `R()`. To change subj.js, edit subj.js directly.
- New `R()` patches go before the line `# --- time done per step` in patch.py.
- App code runs inside one block `{ ... }`: `let`/`const` are block-scoped, not on `window`. Hooks for outside scripts: `window.__trk`, `window.__fb`.
- `build_web.py` asserts: no `window.claude` left (artifact-only features are replaced with web versions) and no external URLs (everything is inlined because external CDNs are slow/blocked in China). Add new `R()` lines there when you add artifact-only code.
- **No `light-dark()` in CSS** (old WeChat/iOS browsers). Use variables in `:root` + `@media (prefers-color-scheme:dark)`.
- Watch for class-name collisions with base.html (e.g. `.pulse`, `.prog` already exist).
- Fixed-position elements have `offsetParent === null`; check visibility with `getClientRects().length`.
- Phone breakpoint: `max-width:600px`. Bottom tab bar is 58px; floating buttons on the right: notebook (70px), Next part (130px). (The AI assistant was removed on request, 18 Dec 2026.) Writing boxes keep a free strip on the right for them.

- Fonts: Figtree everywhere; the Writing pages (.lay, .nohint, .bxen) show English letters in Atkinson Hyperlegible Next (OFL, embedded by patch.py `ATK`; digits stay in Figtree).
  Pinyin (.py .sp .bxpy .syl …) uses `Pinyin` = src/vendor/fonts/pinyin-tones-*.woff2, a renamed subset of Andika (OFL) with all tone letters: give every new pinyin element one of these classes.

## App state (localStorage)

- **Revision style (owner's decision, 27 Dec 2026): a word is learned by recognition — hear it, read the hanzi, know the pinyin and the meaning. Never put handwriting in a plan step, lesson check or quiz.** Handwriting lives only in the Writing section. `prog[h].q` = skills right so far (1 listening, 2 meaning, 4 pinyin; 7 = learned), `prog[h].v` = memorized, `vm` = already migrated / changed by hand. A wrong answer in a check calls `lnForget` (the word goes back to Learn). Writing test scores: `#wt<S><l>`. Plan steps keep the old id `lib:<l>` but open `learn:<l>`.
- `write15-v1` = `prog` (per-word writing progress `{r,m,x,v(memorized time)}`, plan ticks `#plan2` (Listening) / `#ptS|R|C|H1..4` = {step id: day ticked}, lesson checks `#lc<l>` / `#lc<S><l>`, mocks…)
- Keys starting `w15-` or `write15-` sync to the student's account via /api/progress (except w15-tok, w15-name, w15-pend, w15-savedAt).
  e.g. `w15-time` (study seconds per part), `w15-tday`, `w15-stats`, `w15-pstep` (current plan step), `w15-lcrun2` (lesson check in progress), `w15-lcrun` (writing test in progress), `w15-sopt` (old speaking option — no longer used: everyone takes BOTH speaking exams; SOPT now follows the date: 'int' until 21 Dec, then 'pre'; the Speaking mock page has two tabs, SVIEW).
- `cfb-queue` (offline feedback) is not synced.

## Backend (Vercel + Supabase)

- Env vars (Vercel → Settings → Environment Variables): `SUPABASE_URL`, `SUPABASE_SECRET_KEY` (from the Vercel–Supabase integration), `ADMIN_KEY` (admin password, ≥12 chars),
  for emails: `BREVO_API_KEY`, `MAIL_FROM` (sender verified in Brevo), `CRON_SECRET` (≥16 chars; also signs unsubscribe links).
  Env var changes only apply after a new deployment (push a commit).
- Database: private schema `app` (students, tokens (sha256 only), events, rate_limits, progress, feedback), RLS on; only SECURITY DEFINER functions `app_*`
  callable by service_role. Change `supabase/schema.sql` and re-run it in the Supabase SQL Editor (it is idempotent).
- Students: sign up with name + WeChat ID + email (+ consent), log in with WeChat ID + email; token valid 365 days. No passwords by design.

## Testing

- **Before every push:** `python build/build.py` then `python tests/browser/check.py` (setup once: `pip install playwright && playwright install chromium`).
  It must print ALL OK: translations complete, exam dates equal in all places, index.html built, every page on phone + computer without errors or sideways scrolling.
  For a new feature, write a small script with `from helper import *` (page(browser, device, js, time='2026-12-31T09:00:00+08:00') can fake the date and the settings) and look at screenshots.
- Quick: open `index.html` directly in a browser (no login gate on file://).
- Full backend locally: Postgres with `supabase/schema.sql` loaded into a database `t2` (user postgres / pw), then
  `cd tests/server && npm install && node mock.js` and `node app2.js` → http://127.0.0.1:8080 (admin key `test-admin-key-123`).
- Check phones (Playwright devices "Pixel 7", "iPhone SE"), dark mode, and desktop. Look for page errors.

## Content & audio

- Words/sentences/dialogues live in `src/data/*.json`. Each Library word has a topic in field `k` (Library → Sort by Topic);
  after adding words run `python tools/data/categories.py` (add the new word to a topic list there first).
- Arabic meanings (optional, "English + العربية"): `src/data/ar.json` = {w:{English meaning: Arabic}, s:{English sentence: Arabic}}, built by
  `python tools/data/arabic/build_ar.py` from the TSV files there (export words_en.tsv/sents_en.tsv, translate into *_ar_*.tsv). New words/sentences
  without a translation simply show English only. Runtime: arData() in subj.js keeps the original in w.e0 / sentence[3].
- Mongolian meanings (optional, "English + Монгол", Cyrillic): `src/data/mn.json` = {w, s, p (presentation lines + form labels)}, built by
  `python tools/data/mongolian/build_mn.py` from words_mn.txt, s1/s2/s3.txt, pres_mn.txt, labels_mn.txt (one line per row of arabic/words_en.tsv, sents_en.tsv,
  speaking/pres_en.txt, same order). To correct a translation: edit the .txt line, run build_mn.py, then build/build.py. `--review FILE.tsv` writes all lines
  side by side for a native checker. HSK 1–4 (My-Laoshi) words have Arabic but no Mongolian yet: they show English only.
- French meanings ("English + Français"): `src/data/fr.json`, same system: `python tools/data/french/build_fr.py` from words_fr.txt, s1–s4.txt, pres_fr.txt, labels_fr.txt.
  When an English meaning/sentence changes, change it in src/data, sents_en.tsv / words_en.tsv, then rebuild ar, mn and fr. Arabic was read again against the Chinese on 26 Dec 2026.
  Runtime: `ML` in subj.js is '' | 'ar' | 'fr' | 'mn' (localStorage `w15-ar`: '0' | '1' = Arabic | 'fr' | 'mn'); a new language = one entry in MLANGS + its json + build_web.py list.
- Pictures & emoji: Microsoft Fluent Emoji Flat (MIT) + Twemoji flags (CC BY 4.0), embedded as SVG in src/vendor/icons.js by
  `cd tools/data/emoji && npm install && python build_emoji.py` (PIC = old picture keys → emoji, WORD_PIC = word → emoji, UI = interface emoji;
  draw UI emoji with emo('name')). Keys without an emoji keep the original hand-drawn SVG in icons.js.
- Settings panel (openSettings), header clock + study timer (openTimer, SESS in `w15-sess`, time in app per day in `w15-app`; >2 h plans get a
  10-min break after each hour; alerts = sound + vibration + Notification when hidden), Library 🎙 speak-and-score (spkWord, scores in prog['#spk']).
- Plans close automatically the day after each exam (examOver/renderPlanClosed in subj.js).
- Audio for them is in `audio/` bundles indexed by `IDX` in data.json; new text has no recording
  unless audio is generated (the original pipeline in tools/audio used local TTS models, not included — 3.4 GB). Without a recording the app falls back to the device voice.
- Audio quality pipeline (Dec 2026, needs the local models in /home/claude/tts — not in the repo):
  `tools/audio/verify_clips.py keys.json out.json` cuts the SHIPPED clips out of audio/*.mp3 and checks them with Chinese ASR (tone-aware pinyin);
  `tools/audio/repair.py jobs.json f|m outdir` makes clips whose FINAL mp3 passes that check (tries several voices/speeds, tone-enhanced then plain,
  slow = rubberband of the winner, also checked); `tools/audio/add_clips.py old_check.json outdir:f outdir:m` appends them as NEW bundle files
  (existing bundles untouched) and updates IDX. Male clips that never pass are removed (female plays); failing slow clips are removed (normal ×0.75 plays).
  Playback: play() also finds a clip in the other list (sentence ↔ word); playEnd() uses the device voice when there is no clip (was silent).
  Speaking now has recordings for the interview questions/answers, presentation topics, outline questions, model talks and every talk-builder sentence.
- Beginner word audio (all Library words of every subject + short Speaking items): `tools/audio/wordgen.py words.json f|m outdir` — slower voice,
  every syllable's pitch set to the textbook tone shape (1=55, 2=35, 3=214 at the end / 21 before another syllable, 4=51, neutral short) with
  parselmouth, then checked twice: `tools/audio/tonecheck.py` (pitch shape per syllable, against the voice's normal pitch) and ASR after the
  carriers 请跟我读 / 这个词是 (same character or same toned pinyin, no extra syllables). `tools/audio/add_words.py words_extra.json dir:f dir:m` adds them.
  IMPORTANT (sherpa-onnx): with several lexicon files the LAST one wins — put the forced-pinyin file (bx/kx) LAST, or polyphones (教 朝 长 还)
  get the model's default reading.
- Reading mock (real 7-part exam format, given 24 Dec 2026): questions in `tools/data/reading/exam_bank.py` → BANK (V:2) in data_R.json. After editing run it, then
  `cd tools/data/emoji && python build_emoji.py` (embeds the pictures it uses), then the build. Engine: renderRQ2/pickR/pyCheck/rOk in subj.js (types tf, py, or, pm, qa, cl, rd).
  Pinyin / English help on each question (RHELP, rQH, rOptH, rTog; localStorage 'cpa-rhelp', this device): on in practice, off at the start of the full mock (owner's request + like the real exam).
  Texts: hp/he per question and BANK.GL {option: [pinyin, English]}, all written by exam_bank.py. It must never show the answer (part 1 English, part 2 underlined pinyin, part 6 English sentence come after answering).
  Other subjects still use the plain multiple-choice engine (renderRMQ). Results: prog['#mockR2'], time keys R:mock:q1–q7 / R:mock:full2, plan steps: planTasks('R').
  The old character bank (strokes, radicals…) was removed; it is in git before 25 Dec 2026.
- Reading lessons 1–4 follow the teacher's class slides (25 Dec 2026): `tools/data/reading/class_words.py` holds the class words that were missing (70 to learn, 26 "recognise only"),
  our own example sentences, notes (word families, dates, how many, 四/十) and Arabic. The slides themselves and their sentences/pictures are NOT in the repo (publisher's copyright, public repo).
  Order after editing: class_words.py → arabic/build_ar.py → categories.py → reading/exam_bank.py → reading/fill_chars.py (strokes + meanings) → emoji/build_emoji.py → build.py.
  class_words.py only ADDS missing words; to change one that is already in data_R.json, edit it there too. 只 is taught as 几只 because HSK 1 has 只 zhǐ (same audio key).
- Copyright: the official textbooks are the main reference; do NOT add textbook scans/PDFs to this PUBLIC repo. The supervisor asked that the link not be posted in the official class group.
- Speaking presentation: the teacher's 10 topics + model talks, key words, sentence patterns and preparation tips are in data_S.json BANK.PRES / PRESG,
  written by `python tools/data/speaking/pres_topics.py` (edit the topics there). Arabic: pres_en.txt ↔ pres_ar.txt (same line order) → BANK.PRESAR,
  shown with the English + العربية switch. Audio = device voice.
  5-step coach (renderCoach/pcBind in subj.js; templates BUILD in pres_topics.py): listen & repeat → build my talk (slot choices, prog['#ptalk']) →
  memorize (fading text) → say it all (timer + speech score) → exam practice (startSM(9) scores against the student's own talk). Stars in prog['#pc'].
- WeChat group: put the group QR as `wechat/group.png` and `wechat/group.json` {"qr":"wechat/group.png","until":"YYYY-MM-DD","name":"…"}
  (repo root; also upload both to the artifact). No file or past `until` = hidden. Green 群 button above the notebook + welcome card (until the student taps
  "I joined", max once a day, 3 times; state in synced `w15-wx`; "I joined" is counted as section `wechat` in admin). WeChat group QR codes expire after 7 days.
  To update: crop the new QR screenshot to the code only (no member avatars) → wechat/group.png; check it scans (pip install zxing-cpp); set "until" in group.json. (No direct-join link — QR code only, on request.)
- Dashboard (view 'me', nav "Dashboard", header person button): account + sync, time in app (w15-app) 14-day chart + streak, study time by subject/activity
  (w15-time), tracker per subject (loads each subject's data), notes (the notebook is emptied each time the app opens: drafts in w15-notes move to the archive w15-notes-arch;
  Dashboard → My notes lists both by date, copy/delete/download), theme Auto/Light/Dark (w15-theme → html[data-theme]).
- Admin: per student time in app (w15-app), last opening + last 20 openings (events 'open'), next exam with days left (uses w15-sopt), Details row,
  opening-hours chart (D.hours). Needs the latest supabase/schema.sql (app_admin_stats returns app, sopt, savedAt, opensAt, hours).
- Brand: brand/ (logo.png, mark.png, mark-white.png = header mark (inlined in subj.css as data URI), icon-180/192/512.png full-bleed, favicon-32/64.png,
  icon-round-512.png, header-wide.jpg (computer header; the logo baked into the original artwork was painted out — the real logo is HTML),
  header-phone.jpg (≤900px header + footer background; owner's 'Footer' artwork), logo-white.png (footer)), manifest.webmanifest (home-screen app). Icons are added by a small block at the end of subj.js; gate shows brand/icon-192.png.
- Pending ideas: possibly remove the textbook dialogues (promised to the supervisor); run the latest schema.sql (feedback + progress stats in admin).

## Skills (.claude/skills)

ship (build, test, publish) · exam-date · wechat-qr · add-words · fix-translation. Use them for these jobs; keep them up to date when a procedure changes.

## Working rules (agreed with the owner)

- Start with `git pull`; never overwrite work pushed by another session. After a push, check that Vercel's deployment succeeded and open the live site.
- Two copies: the website (main) and the Claude artifact 5c9bfdf6-75a5-4c3c-b8db-bd12283903e0. Only a Claude chat with the artifact tools can update the artifact; tell the owner when it is behind.
- Keep these private: student data and backups (never in this public repo or in chat groups), the "My information" form (stays on the device).
- Ask before creating accounts, accepting terms or turning the reminder emails on.
- Do not promise "no mistakes" in translations: check them against the Chinese and say what was checked. New words need Arabic, French and Mongolian.

## Secrets

Never commit keys or passwords. Never print env var values. The admin password and API keys are typed by the owner in Vercel only.
