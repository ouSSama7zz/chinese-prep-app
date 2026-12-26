# 中文 Exam prep — static website

Made by: Harbil Abdelghafour, Oussama Ziane, Ayoub Akacha, Islame Chahboune and Hafasa Mounji

JUFE: Jiangxi University of Finance and Economics

## Develop and update (with Claude Code or by hand)

```
git clone https://github.com/ouSSama7zz/chinese-prep-app.git
cd chinese-prep-app
# edit files in src/ (app code in src/app, words in src/data)
python build/build.py        # rebuilds index.html (needs Python 3, nothing to install)
# open index.html in a browser to test
python tests/browser/check.py # full check (once: pip install playwright && playwright install chromium)
git add -A && git commit -m "what changed" && git push   # Vercel updates the live site in ~1 minute
```

Read **CLAUDE.md** first: it explains the structure, the build rules and how to test. Claude Code reads it automatically.
Never edit `index.html` by hand — it is generated from `src/`.

## What is in this folder

```
index.html   GENERATED: the whole app (HTML, CSS, JS, fonts, icons, stroke data, words,
             sentences, dialogues, question banks) built from src/ by build/build.py
src/         the source you edit (src/app = code, src/data = words, src/vendor = fonts/libs)
build/       build scripts (python build/build.py)
tools/       scripts that originally created the data and audio (reference only)
tests/       local test servers and example browser tests
CLAUDE.md    guide for Claude Code / developers
audio/       MP3 files with all recordings (about 200 MB), loaded only when needed
admin.html   admin dashboard (open /admin) — password protected
api/         backend on Vercel: register.js, login.js, track.js, progress.js, admin.js
lib/db.js    shared backend code (Supabase calls, validation, rate limits)
supabase/    schema.sql — tables and functions to run once in Supabase
README.md    this file
vercel.json  Vercel settings (caching, security headers)
```

## Backend: sign-up + usage tracking

- First visit shows a login page: **Sign up** (name + WeChat ID + consent) or **Log in** (WeChat ID, for a new phone). The phone remembers them; "Log out" is in the footer.
- Each student's progress (words written, lesson checks, mock scores, settings) is saved to their account every 20 seconds and restored when they log in on another phone. Log out saves first, then clears the phone.
- The app records app opens and which section / subject is used. No IP addresses or passwords are stored.
- If the server can't be reached, the student can still use the app; the sign-up is sent again on the next visit.
- **Dashboard:** open `https://<your-site>/admin`, enter the admin password. Shows students, daily active students (30 days), most used sections and subjects, CSV export, and **Delete** to remove a student and their data on request.

### One-time setup (about 5 minutes)

1. **Create the database:** Vercel → your project → **Storage** → **Create Database** → **Supabase** (free plan) → connect it to this project. Vercel adds `SUPABASE_URL` and the secret key automatically.
   (Already have a Supabase project? Instead add `SUPABASE_URL` and `SUPABASE_SECRET_KEY` in Vercel → Settings → Environment Variables. Never put the secret key in the code.)
2. **Create the tables:** open the Supabase dashboard → **SQL Editor** → New query → paste all of `supabase/schema.sql` → **Run**.
3. **Admin password:** Vercel → Settings → Environment Variables → add `ADMIN_KEY` = a long password you choose (12+ characters).
4. **Deployments** → latest → **Redeploy**.

5. **Reminder emails (paused since 24 Dec 2026, see CLAUDE.md):** create a free account at brevo.com → verify a sender address → create an API key. In Vercel add `BREVO_API_KEY`, `MAIL_FROM` (the verified address) and `CRON_SECRET` (a long random text, 16+ characters), then **Redeploy**. The admin page shows what is missing and can send a test email.

Until steps 1–2 are done, students can still use the app (their sign-up waits on the phone and is sent later).

How the data is protected: tables live in a private `app` schema; the server reaches them only through SQL functions that the public key cannot call; login tokens are stored only as hashes; no IP addresses are stored.

### Limits to know
- Name + WeChat ID is identification, not real security: anyone can type any name.
- Supabase free plan: 500 MB database — years of usage for a class. Free projects pause after 7 days with no activity; open the dashboard to resume.
- The sign-up only exists on the website. The Claude artifact version has no sign-up.

## Deploy on Vercel

1. Push this repository to GitHub.
2. On vercel.com: **Add New → Project → Import** this repository.
3. Framework preset: **Other**. Leave the build command and output directory **empty** (it is a static site).
4. Click **Deploy**. Every new push to `main` redeploys automatically.

**Mainland China:** `*.vercel.app` addresses are often blocked or very slow inside mainland China. For students in China, add your own domain in Vercel (Settings → Domains), and test it from a Chinese phone network before sharing.

## Deploy on Tencent EdgeOne Pages

1. In the EdgeOne Pages console, create a project → **Upload** (direct upload, no Git needed).
2. Upload this whole folder. `index.html` must be at the root, with `audio/` next to it.
3. Choose the acceleration region:
   - **The students are in mainland China:** choose "Chinese mainland" or "Global (including Chinese mainland)". You **must bind your own domain name, and that domain needs ICP filing (备案)**. Without it, the platform address is only a preview link that expires after 3 hours.
   - **"Global (excluding Chinese mainland)":** this works without ICP filing, but visitors inside mainland China get a 401 error on the default address.
4. Open the site on a phone and check that audio plays and that the Write ×15 page draws characters.

To update the site later, upload the new files again with the same names.

## How it works without Claude

| Feature | How it works now |
|---|---|
| Recordings (words, sentences, dialogues, mocks) | The MP3 files in `audio/` (normal + slow) |
| Text with no recording | The phone or computer's built-in Chinese voice, if there is one |
| 🎙 Speech check (Speak, Role-play, Speaking mock) | The browser's own speech recognition. It works in Safari on iPhone and in desktop Chrome/Edge outside China. Chrome on Android uses Google's servers (blocked in China), and the WeChat in-app browser usually has no speech recognition. In those cases the app falls back to self-check: hear the model answer, then mark yourself. |
| Progress, scores, plans, mistakes | Saved in the browser (localStorage) |

## Progress saving — limitations

- Progress is saved **only in that browser on that phone or computer**. It does not move to another device or another browser.
- Clearing browser data, using private/incognito mode, or uninstalling the browser deletes it.
- Opening the link inside WeChat and in Safari/Chrome gives two separate progress records. Students should keep using the same one.
- iPhone Safari can delete data for sites that haven't been visited for several weeks.
- There is no account and no shared data: teachers cannot see students' scores.

## Tips for students

- On iPhone, tap once anywhere before audio is expected to play (iOS blocks sound until the first tap).
- For the best experience, open the link in Safari (iPhone) or Chrome (Android) rather than inside WeChat.
