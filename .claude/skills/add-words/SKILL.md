---
name: add-words
description: Add words, sentences or lessons to a subject. Use when the owner sends class slides, a word list or new lessons.
---
Copyright: from slides and textbooks take only the word lists and the facts. Write our own example sentences. Never copy their sentences, pictures or files into the repo.
1. Read the material. List the words that are missing in `src/data/data*.json` (field `h`). Look at one existing entry to copy its fields. Check every pinyin by eye: pypinyin is often wrong for names and for characters with two readings (长 还 教 只 一 不).
2. Reading: edit `tools/data/reading/class_words.py`. Other subjects: add to the LIB and SENT of their data file in the same format.
3. Add the topic in `tools/data/categories.py`.
4. Translations, in Arabic, French AND Mongolian: append a row to `tools/data/arabic/words_en.tsv` / `sents_en.tsv` (id, Chinese, English) and the matching line in each language's files, in the same order. For French and Mongolian that means the end of words_fr / words_mn and of the last sentence file.
5. Rebuild in this order: class_words.py → arabic/build_ar.py, french/build_fr.py, mongolian/build_mn.py → categories.py → reading/exam_bank.py → reading/fill_chars.py (needs npm `hanzi-writer-data` and the pip package `pinyin` for CC-CEDICT) → emoji/build_emoji.py (`npm install` first) → build/build.py. Skip the Reading steps for other subjects.
6. New words have no recording: the app uses the device voice. The voice models are not in the repo. Tell the owner.
7. Check: every exam question has exactly one right answer, the plan still fits, `python tests/browser/check.py`, `python tests/browser/reading_mock.py` for Reading.
