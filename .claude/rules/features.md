---
paths:
  - "src/app/subj.js"
  - "src/app/subj.css"
  - "src/app/learn.js"
  - "src/app/gate.js"
  - "brand/**"
  - "wechat/**"
  - "exams.ics"
  - "lib/mail.js"
  - "api/cron.js"
  - "tools/data/reading/**"
  - "tools/data/speaking/**"
---

# How the features work

## Personal plan and reminders (24 Dec 2026)

- Speaking / Comprehensive / Reading plans are made for each student each day (planAdapt in subj.js): always start today, no past days, unfinished work is
  spread over the days left, by priority (`p` in planTasks: 1 most important … 4 only with spare time; what does not fit goes to "If you have more time").
  One study time a day for all exams (prog['#pbAll'], default 4 h) is shared by planShare. Today's list is frozen once a day in prog['#pd'+subject].
  Steps are also done without a tick when the app knows it (planKnown: study time, check ≥80%, every word of the lesson seen in Learn, coach stars).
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

## Reading mock and presentation coach

- Reading mock (real 7-part exam format, given 24 Dec 2026): questions in `tools/data/reading/exam_bank.py` → BANK (V:2) in data_R.json. After editing run it, then
  `cd tools/data/emoji && python build_emoji.py` (embeds the pictures it uses), then the build. Engine: renderRQ2/pickR/pyCheck/rOk in subj.js (types tf, py, or, pm, qa, cl, rd).
  Pinyin / English help on each question (RHELP, rQH, rOptH, rTog; localStorage 'cpa-rhelp', this device): on in practice, off at the start of the full mock (owner's request + like the real exam).
  Texts: hp/he per question and BANK.GL {option: [pinyin, English]}, all written by exam_bank.py. It must never show the answer (part 1 English, part 2 underlined pinyin, part 6 English sentence come after answering).
  Other subjects still use the plain multiple-choice engine (renderRMQ). Results: prog['#mockR2'], time keys R:mock:q1–q7 / R:mock:full2, plan steps: planTasks('R').
  The old character bank (strokes, radicals…) was removed; it is in git before 25 Dec 2026.
- Speaking presentation: the teacher's 10 topics + model talks, key words, sentence patterns and preparation tips are in data_S.json BANK.PRES / PRESG,
  written by `python tools/data/speaking/pres_topics.py` (edit the topics there). Arabic: pres_en.txt ↔ pres_ar.txt (same line order) → BANK.PRESAR,
  shown with the English + العربية switch. Audio = device voice.
  5-step coach (renderCoach/pcBind in subj.js; templates BUILD in pres_topics.py): listen & repeat → build my talk (slot choices, prog['#ptalk']) →
  memorize (fading text) → say it all (timer + speech score) → exam practice (startSM(9) scores against the student's own talk). Stars in prog['#pc'].

## Interface

- Pictures & emoji: Microsoft Fluent Emoji Flat (MIT) + Twemoji flags (CC BY 4.0), embedded as SVG in src/vendor/icons.js by
  `cd tools/data/emoji && npm install && python build_emoji.py` (PIC = old picture keys → emoji, WORD_PIC = word → emoji, UI = interface emoji;
  draw UI emoji with emo('name')). Keys without an emoji keep the original hand-drawn SVG in icons.js.
- Settings panel (openSettings), header clock + study timer (openTimer, SESS in `w15-sess`, time in app per day in `w15-app`; >2 h plans get a
  10-min break after each hour; alerts = sound + vibration + Notification when hidden), Library 🎙 speak-and-score (spkWord, scores in prog['#spk']).
- Plans close automatically the day after each exam (examOver/renderPlanClosed in subj.js).
- WeChat group: put the group QR as `wechat/group.png` and `wechat/group.json` {"qr":"wechat/group.png","until":"YYYY-MM-DD","name":"…"}
  (repo root; also upload both to the artifact). No file or past `until` = hidden. Green 群 button above the notebook + welcome card (until the student taps
  "I joined", max once a day, 3 times; state in synced `w15-wx`; "I joined" is counted as section `wechat` in admin). WeChat group QR codes expire after 7 days.
  To update: crop the new QR screenshot to the code only (no member avatars) → wechat/group.png; check it scans (pip install zxing-cpp); set "until" in group.json. (No direct-join link — QR code only, on request.)
- Dashboard (view 'me', nav "Dashboard", header person button): account + sync, time in app (w15-app) 14-day chart + streak, study time by subject/activity
  (w15-time), tracker per subject (loads each subject's data), notes (the notebook is emptied each time the app opens: drafts in w15-notes move to the archive w15-notes-arch;
  Dashboard → My notes lists both by date, copy/delete/download), theme Auto/Light/Dark (w15-theme → html[data-theme]).
- Brand: brand/ (logo.png, mark.png, mark-white.png = header mark (inlined in subj.css as data URI), icon-180/192/512.png full-bleed, favicon-32/64.png,
  icon-round-512.png, header-wide.jpg (computer header; the logo baked into the original artwork was painted out — the real logo is HTML),
  header-phone.jpg (≤900px header + footer background; owner's 'Footer' artwork), logo-white.png (footer)), manifest.webmanifest (home-screen app). Icons are added by a small block at the end of subj.js; gate shows brand/icon-192.png.
