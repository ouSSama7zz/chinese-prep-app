"""Check the SHIPPED audio: cut each clip out of audio/*.mp3 via IDX, run Chinese ASR, compare with the text (tone-aware pinyin).

usage: python3 tools/audio/verify_clips.py keys.json out.json   (keys.json = list of Chinese strings)
needs the local models in /home/claude/tts (paraformer-zh-small).
"""
import json, os, re, subprocess, sys
import numpy as np, sherpa_onnx as so
from pypinyin import pinyin, Style
from multiprocessing import Pool
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = '/home/claude/tts/sherpa-onnx-paraformer-zh-small-2024-03-09/'
IDX = json.load(open(os.path.join(REPO, 'src/data/data.json'), encoding='utf-8'))['IDX']
NAME = {'s': 'a2_sent_', 'ss': 'a2_sslow_', 'w': 'a2_words_', 'ws': 'a2_wslow_'}
isH = lambda c: '一' <= c <= '鿿'
han = lambda s: ''.join(c for c in s if isH(c))
def tp(s): return [x[0] for x in pinyin(han(s), style=Style.TONE3, neutral_tone_with_five=True)]
def ed(a, b):
    D = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p = D[:]; D[0] = i
        for j in range(1, len(b) + 1): D[j] = min(p[j] + 1, D[j - 1] + 1, p[j - 1] + (a[i - 1] != b[j - 1]))
    return D[-1]
BUF = {}
def clip(kind, v, e):
    fn = os.path.join(REPO, 'audio', f'{NAME[kind]}{v}_{e[2]}.mp3')
    if fn not in BUF: BUF[fn] = open(fn, 'rb').read()
    return BUF[fn][e[0]:e[0] + e[1]]
REC = None
def job(a):
    global REC
    if REC is None: REC = so.OfflineRecognizer.from_paraformer(paraformer=P + 'model.int8.onnx', tokens=P + 'tokens.txt', num_threads=1)
    h, kind, v, e = a
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', '-', '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], input=clip(kind, v, e), capture_output=True).stdout
    x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    x = np.concatenate([np.zeros(4000, np.float32), x, np.zeros(4000, np.float32)])
    s = REC.create_stream(); s.accept_waveform(16000, x); REC.decode_stream(s)
    g = s.result.text
    return h, kind, v, g, ed(tp(g), tp(h)), len(tp(h))
if __name__ == '__main__':
    keys = json.load(open(sys.argv[1], encoding='utf-8'))
    todo = []
    for h in keys:
        for kind in ('s', 'ss', 'w', 'ws'):
            for v in 'fm':
                e = IDX.get(kind, {}).get(v, {}).get(h)
                if e: todo.append((h, kind, v, e))
    out = []
    with Pool(int(os.environ.get('NP', '2'))) as pool:
        for n, r in enumerate(pool.imap_unordered(job, todo, chunksize=16)):
            out.append(r)
            if n % 200 == 0: print(n, len(todo), flush=True)
    json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False)
    bad = [r for r in out if r[4] > 0]
    print('checked', len(out), 'with errors', len(bad))
    for r in sorted(bad, key=lambda r: -r[4] / max(1, r[5]))[:40]: print(r[4], r[1], r[2], r[0], '->', r[3])
