---
paths:
  - "src/data/**"
  - "hsk/**"
  - "tools/data/**"
---

# Words, sentences, translations, HSK data

- Copyright: the repo is public. Never add textbook scans, PDFs, class slides or their sentences. Word lists and our own sentences only.
- New words need Arabic, French and Mongolian. Compare a translation with the Chinese, not only with the English.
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
- Reading lessons 1–4 follow the teacher's class slides (25 Dec 2026): `tools/data/reading/class_words.py` holds the class words that were missing (70 to learn, 26 "recognise only"),
  our own example sentences, notes (word families, dates, how many, 四/十) and Arabic. The slides themselves and their sentences/pictures are NOT in the repo (publisher's copyright, public repo).
  Order after editing: class_words.py → arabic/build_ar.py → categories.py → reading/exam_bank.py → reading/fill_chars.py (strokes + meanings) → emoji/build_emoji.py → build.py.
  class_words.py only ADDS missing words; to change one that is already in data_R.json, edit it there too. 只 is taught as 几只 because HSK 1 has 只 zhǐ (same audio key).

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
- Character tricks for the hints: `src/data/tricks.json`, made by `tools/data/tricks/build_tricks.py` from Make Me a Hanzi (dictionary.txt, not in this repo). After adding words run it again.
