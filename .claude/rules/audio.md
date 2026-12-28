---
paths:
  - "audio/**"
  - "tools/audio/**"
---

# Audio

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
- **Human word recordings (29 Dec 2026)**: `IDX.w.h` → `audio/a2_words_h_N.mp3`, 1714 words from Audio-CMN 64k/hsk (Yue Tan, Nicolas Vion, Hugo Lopez; CC BY-SA 4.0, credit in Settings → About must stay).
  Checked by computer (tone shape of each syllable + speech recognition), not by a native speaker; 50 doubtful ones were left out (得 地 着 长 上 …). Rebuild: `tools/audio/human_words.py AUDIO_CMN_DIR ok.json`.
  play() uses it when the voice is not "male". Slow = the same clip at 0.7. HSK 1–4 words use it too; words without it use the device voice.
- **Volume**: the computer voice was about 7 dB quieter. The 4th value of an IDX entry = steps of 1.5 dB; `louder()` in hints.js adds them to the MP3 frames when the clip is played. New computer-voice clips need this value: run human_words.py again.
