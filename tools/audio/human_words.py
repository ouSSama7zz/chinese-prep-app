"""Human word recordings (kind 'w', voice 'h') + louder playback values for the computer voice.
usage: python3 tools/audio/human_words.py AUDIO_CMN_DIR ok.json    (ok.json = list of words whose recording passed the check)
1) Audio-CMN by Yue Tan, Nicolas Vion, Hugo Lopez (CC BY-SA 4.0, github.com/hugolpz/audio-cmn), 64k/hsk: copied without re-encoding into audio/a2_words_h_N.mp3.
   Check before use: tone shape of every syllable + speech recognition against the pinyin of the app (Dec 2026: 1714 of 1764 kept).
2) IDX entry [offset, length, file, g]: the app raises the volume of a computer-voice clip by g x 1.5 dB when it plays it
   (global_gain in the MP3 frames, no new files). g keeps the peak under -1 dB."""
import json, os, subprocess, sys
import numpy as np
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
DJ = REPO + 'src/data/data.json'; D = json.load(open(DJ, encoding='utf-8')); IDX = D['IDX']
NAME = {'s': 'a2_sent_', 'ss': 'a2_sslow_', 'w': 'a2_words_', 'ws': 'a2_wslow_'}
from multiprocessing import Pool
def gain(a):
    f, off, n = a
    with open(f, 'rb') as fh: fh.seek(off); b = fh.read(n)
    y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '-', '-f', 'f32le', '-ac', '1', '-'], input=b, capture_output=True).stdout, np.float32)
    pk = 20 * np.log10(np.abs(y).max() + 1e-6); fr = y[:len(y) // 480 * 480].reshape(-1, 480); r = np.sqrt((fr ** 2).mean(1)); r = r[r > r.max() * .1]
    return int(max(0, min((-1 - pk) // 1.5, (-14 - 20 * np.log10(np.sqrt((r ** 2).mean()) + 1e-6)) // 1.5)))
hist = {}; J = [(k + v, e, (f'{REPO}audio/{NAME[k]}{v}_{e[2]}.mp3', e[0], e[1])) for k in NAME for v in 'fm' for e in IDX[k][v].values()]
with Pool(2) as pool: G = pool.map(gain, [j[2] for j in J], chunksize=50)
for (kv, e, _), g in zip(J, G):
    hist[(kv, g)] = hist.get((kv, g), 0) + 1; del e[3:]
    if g: e.append(g)
print('gain steps', sorted(hist.items()))
src = sys.argv[1]; ok = json.load(open(sys.argv[2], encoding='utf-8')); H = {}; ch = [bytearray()]
for w in ok:
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{src}/64k/hsk/cmn-{w}.mp3', '-map', '0:a', '-c', 'copy', '-write_xing', '0', '-id3v2_version', '0', '-f', 'mp3', '-'], capture_output=True).stdout
    assert b[0] == 255, w
    if len(ch[-1]) + len(b) > 500_000: ch.append(bytearray())
    H[w] = [len(ch[-1]), len(b), len(ch) - 1]; ch[-1] += b
for f in os.listdir(REPO + 'audio'):
    if f.startswith('a2_words_h_'): os.remove(REPO + 'audio/' + f)
for i, c in enumerate(ch): open(f'{REPO}audio/a2_words_h_{i}.mp3', 'wb').write(c)
IDX['w']['h'] = H; IDX['n']['wh'] = len(ch)
json.dump(D, open(DJ, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(H), 'human words,', len(ch), 'files,', round(sum(map(len, ch)) / 1e6, 1), 'MB')
