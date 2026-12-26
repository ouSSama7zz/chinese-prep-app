---
name: fix-translation
description: Correct Arabic, French, Mongolian or English meanings. Use when someone reports a wrong translation or sends back a "translation check" Excel file.
---
Always compare with the CHINESE, not only with the English. A correction from a native speaker wins on style; if it changes the meaning, check the Chinese and tell the owner.
- Excel file with a "Correction" column (sheets Presentation, Words, Sentences): take only the rows where Correction is filled. The sheets Words and Sentences are in the order of words_en.tsv / sents_en.tsv; Presentation = pres_en.txt, then the labels file. Match by the English text.
- Arabic: `tools/data/arabic/*_ar_*.tsv` (by id). Presentation: `tools/data/speaking/pres_ar.txt` (same line order as pres_en.txt) AND BANK.PRESAR in `src/data/data_S.json`. HSK words: field `ar` in `hsk/data_H*.json` and `tools/data/hsk/tr_*.tsv`.
- French: `tools/data/french/` (words_fr, s1–s4, pres_fr, labels_fr). Write normal spaces before ? ! : ; — the build makes them no-break.
- Mongolian: `tools/data/mongolian/` (words_mn, s1–s3, pres_mn, labels_mn).
- English: the English text is the key of the translations. Change it in `src/data/*.json`, `sents_en.tsv` / `words_en.tsv` (and `pres_en.txt`, `hsk/*.json` where it appears), then rebuild all three languages.
Rebuild: build_ar.py, build_fr.py, build_mn.py, then build/build.py. New checking list for a native speaker: `python tools/data/french/build_fr.py --review out.tsv` (same for Mongolian).
Style: tu / чи for 你, vous / та for 您 and teachers. Terms already used must stay the same everywhere (search first).
