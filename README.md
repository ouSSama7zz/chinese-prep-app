# 中文 Exam prep — static website

Made by: Harbil Abdelghafour, Oussama Ziane, Ayoub Akacha, Islame Chahboune and Hafasa Mounji

JUFE: Jiangxi University of Finance and Economics

## What is in this folder

```
index.html   the whole app: HTML, CSS, JavaScript, fonts, icons, stroke data,
             all words, sentences, dialogues and question banks (3.7 MB)
audio/       40 MP3 files with all recordings (about 97 MB), loaded only when needed
README.md    this file
vercel.json  Vercel settings (audio caching)
```

No server, database, API key, or sign-in is needed. Every file is static.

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
