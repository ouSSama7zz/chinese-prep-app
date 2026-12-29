# CLAUDE.md: 中文 Exam prep / My-Laoshi

A revision web app for one class of beginner Chinese students at JUFE (Jiangxi University of Finance and Economics), Nanchang.
Exams, December 2026: Listening Thu 17 · Speaking Interview Mon 21 · Introduction to China Fri 25 (calendar only, no content) · Speaking Presentation Mon 28 · Comprehensive (HSK 1–2) Tue 29 · Reading Thu 31.
From 1 January 2027 the same app becomes **My-Laoshi** (HSK 1–4).
Owner: Oussama Ziane (study commissioner). Made by Harbil Abdelghafour, Oussama Ziane, Ayoub Akacha, Islame Chahboune and Hafasa Mounji.
Users: beginners, mostly on phones, many inside the WeChat browser in mainland China. Keep the English simple. The phone layout matters most.

## Commands

| Command | What it does |
|---|---|
| `python build/build.py` | builds `index.html` from `src/` (1 second, nothing to install) |
| `python tests/browser/check.py` | the check before every push (about 25 s). Must print ALL OK, or the push hook stops the push |
| `python tests/browser/learn.py` | uses Learn, the lesson check and Writing like a student. After a change to `learn.js` |
| `python tests/browser/learn_first.py` | checks that every word is in Learn before a quiz or a check asks it. After a change to Learn, quizzes or word lists |
| `python tests/browser/revision.py` | uses Quick revision in Learn |
| `python tests/browser/reading_mock.py` | plays the Reading mock. After a change to it or its questions |
| `python tests/browser/hints.py` | opens every kind of hint. After a change to `hints.js` or the questions |
| `/release` | build, test, review, push, check the live site |

On macOS and Linux write `python3`. Once, for the tests: `pip install playwright` and `playwright install chromium`.

## How a change reaches the students

```
edit src/  →  build  →  test, look at screenshots  →  commit src/ AND index.html  →  push main  →  live on Vercel in ~1 min
```

- Live: https://chinese-prep-app.vercel.app (admin: /admin). GitHub: ouSSama7zz/chinese-prep-app, a **PUBLIC** repo.
- A push to `main` is a release to real students. There is no staging site.
- Vercel does not run the build: it serves the committed `index.html`.
- A second copy is a Claude artifact (5c9bfdf6-75a5-4c3c-b8db-bd12283903e0). Only a claude.ai chat can update it. Tell the owner when it is behind.

## Map

```
index.html            GENERATED. Never edit it by hand
admin.html            admin dashboard, written by hand
src/app/base.html     original app core: Listening, writing practice, quizzes, mocks
src/app/subj.js .css  most features: subjects, plan, calendar, tracker, notebook, settings, dashboard
src/app/learn.js      Learn, lesson check, Writing section
src/app/hints.js      hints in quizzes, Learn, lesson checks and mocks; louder playback
src/app/gate.js .css  website only: sign-up, sync, usage tracking
src/app/views.css     styles of the older views
src/data/*.json       words, sentences, dialogues, questions, translations (ar, fr, mn), strokes
src/vendor/           Hanzi Writer, icons, fonts
build/                build.py runs patch.py (app) then build_web.py (website)
api/ lib/ supabase/   Vercel functions, shared code, database schema
audio/ hsk/ brand/ wechat/   recordings, HSK 1–4 data, logos, group QR code
tests/browser/ tests/server/ browser tests · local backend
tools/                scripts that made the data and audio. Some need files that are not in this repo
```

## Hooks and agents (`.claude/`)

- Hooks run by themselves. `after_edit.py`: builds and checks the JavaScript after each edit. `check_push.py`: stops a push without a passed `check.py`, with private files or keys, or a force push. `session_start.py`: GitHub, next exams, QR code date.
- Agents for code: `code-reviewer` (correct, safe, simple), then or at the same time `qa` (writes and runs tests in `tests/qa/`).
- Agents for the app: `reviewer` (effect on students and the owner's decisions, before a release), `student-tester` (uses the pages like a student, looks at screenshots), `translation-checker` (compares meanings and pinyin with the Chinese).
- `researcher`: outside information with sources. It installs nothing.

## Rules with details

Claude loads these by itself when it reads a matching file. Before you plan a change, read the one that fits:

| File in `.claude/rules/` | For |
|---|---|
| `app-code.md` | build system, CSS limits, fonts, saved state (localStorage) |
| `features.md` | study plans, reminders, presentation coach, Reading mock, interface |
| `api.md` | backend, database, environment variables, emails, admin |
| `content.md` | words, translations, HSK data, copyright |
| `audio.md` | recordings and how they were checked |
| `tests.md` | how to test |

## Gotchas

- `build/patch.py` uses `R(old, new, count)`: `old` must be in `base.html` exactly `count` times or the build stops. Fix the pattern; do not remove the check. `R()` does not see `subj.js` and `learn.js`: edit those directly.
- Exam dates are in **four** places: `src/app/subj.js`, `admin.html`, `lib/exams.js`, `exams.ics`. Use `/exam-date`.
- Everything must work with no Google services and no foreign CDN. Fonts and libraries are inside the page.
- Old browsers: no `light-dark()`, and test new CSS or JS features before you use them.
- Class names like `.prog` and `.pulse` already exist in `base.html`. Search before you add one.
- The app code runs inside one block: its variables are not on `window`. Tests click the interface.
- pypinyin is often wrong for names and for 长 还 教 只 地. Check pinyin by eye.
- New saved keys that start with `w15-` or `write15-` are synced to the student's account. Do not use these prefixes for private data.
- No error in a test is not proof. Look at screenshots: iPhone SE first, then a normal phone, then a computer, light and dark.

## Decisions (do not undo without the owner)

- **Revision is recognition**: hear the word, read the hanzi, know the pinyin and the meaning. Never put handwriting in a plan, a lesson check or a quiz. It lives only in the optional Writing section (27 Dec 2026).
- **Hints (29 Dec 2026)**: every quiz and mock question has a 💡 Hint button with small steps (tones, pinyin, parts of the character, question words, remove wrong answers). It never removes the right answer. With a hint the word is not memorized yet, and results say "with a hint".
- **Learn first (29 Dec 2026)**: a quick quiz or a lesson check never asks a word that was not in Learn (`lnOK`, `lcFirst` in learn.js). Words memorized in another subject are listed at the start of the lesson, never skipped silently. Wrong answers to choose from come from the same lesson or from learned words.
- **Quick revision (29 Dec 2026)**: Learn → Revise all words (`rvDraw` in learn.js): one list with hanzi, pinyin and English, hide any of them, ☆ hard words (`w15-rv`+subject). It only reads: it never marks a word as learned.
- Words play a real person's recording first (Audio-CMN); the computer voice is only for the missing words, sentences and the male voice.
- One group of subjects at a time: class exams, or HSK 1–4. HSK stays hidden until 1 January 2027 (owner preview: `?preview=laoshi`).
- Plans are personal: they start today, show no past days and share one daily study time across the exams.
- No passwords for students: WeChat ID + email.
- The AI assistant was removed on request. Keep only the notebook.
- Reminder emails are OFF until the owner turns them on.
- The Reading mock never shows the answer in its pinyin or English help. The help is off when the full mock starts.
- WeChat group: QR code only, with no member photos in the picture and no direct join link.

## Working rules

- Start with `git pull`. Never overwrite work pushed by another session. After a push, check that Vercel succeeded.
- For student-facing changes, offer a short, simple message for the WeChat group.
- The official textbooks are the main reference. Never commit textbook scans, PDFs or class slides. The supervisor asked that the link is not posted in the official class group.
- Student data and backups never go into this repo or a chat group. The "My information" form (`cpa-me`) stays on the student's phone: never sync or send it.
- Never commit keys and never print environment variables. The owner types passwords and keys in Vercel himself.
- Ask before you create accounts, accept terms, run something on the live database or message students.
- Do not promise "no mistakes" in translations. Say what you checked.
- Pending: possibly remove the textbook dialogues (promised to the supervisor); run the latest `supabase/schema.sql` (feedback and progress numbers in admin).
- When a decision or a procedure changes, update this file, the rule or the skill in the same commit. Keep this file under 200 lines.
