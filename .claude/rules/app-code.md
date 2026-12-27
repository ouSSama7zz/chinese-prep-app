---
paths:
  - "src/app/**"
  - "src/vendor/**"
  - "build/**"
---

# App code (src/app, build)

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

## Files in detail

```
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
```
