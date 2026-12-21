"""Put beginner word clips made by wordgen.py into the app (new bundle files; old bundles untouched).

usage: python3 tools/audio/add_words.py words_extra.json DIR:f DIR:m
  words_extra.json: short Speaking items that are played as sentences -> their sentence entry gets the word clip too.
Rules: clip passes both checks -> used (normal -> 'w', slow -> 'ws' if it passes, else the slow entry is removed and
the app slows the normal clip). Female clip that only fails the pitch check but is heard right -> used.
Male clip that fails -> the male entry is removed (the app plays the female clip).
"""
import json, os, re, sys
TTS = '/home/claude/tts/'
F = lambda f: f if f.startswith('/') else TTS + f
from pypinyin import lazy_pinyin
def heard_ok(h, x):
    """pitch shape correct + the recogniser heard the same syllables (tone mistakes on lone syllables are common ASR guesses)"""
    if x.get('err', 9) - x.get('asr_err', 9) != 0: return False
    g = re.sub(r'^.{0,1}跟我读', '', x.get('heard') or '')
    hz = ''.join(ch for ch in g if '一' <= ch <= '鿿')
    if not hz: return True
    return lazy_pinyin(hz) == lazy_pinyin(h)
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DJ = os.path.join(REPO, 'src/data/data.json'); D = json.load(open(DJ, encoding='utf-8')); IDX = D['IDX']
EXTRA = set(json.load(open(sys.argv[1], encoding='utf-8')))
NAME = {'s': 'a2_sent_', 'ss': 'a2_sslow_', 'w': 'a2_words_', 'ws': 'a2_wslow_'}
LIM = {'s': 2_600_000, 'ss': 2_600_000, 'w': 500_000, 'ws': 500_000}
add = {}; rep = {}
def cnt(x): rep[x] = rep.get(x, 0) + 1
for arg in sys.argv[2:]:
    d, v = arg.rsplit(':', 1)
    for h, x in json.load(open(os.path.join(d, 'map.json'), encoding='utf-8')).items():
        kinds = [('w', 'ws')] + ([('s', 'ss')] if h in EXTRA or h in IDX['s'][v] and len(h) <= 4 else [])
        good = x.get('n') and (x['err'] == 0 or (v == 'f' and heard_ok(h, x)))
        for k, ks in kinds:
            if good:
                add.setdefault((k, v), []).append((h, open(F(x['n']), 'rb').read())); cnt(f'{k}{v} beginner clip')
                if x.get('serr') == 0: add.setdefault((ks, v), []).append((h, open(F(x['ns']), 'rb').read())); cnt(f'{ks}{v} slow')
                elif IDX[ks][v].pop(h, None) is not None: cnt(f'{ks}{v} slow removed')
            elif v == 'm':
                if IDX[k][v].pop(h, None) is not None: cnt(f'{k}m removed (female plays)')
                IDX[ks][v].pop(h, None)
            else: cnt(f'{k}f kept old')
sizes = {}
for (k, v), its in add.items():
    n0 = IDX['n'].get(k + v, 0); chunks = [bytearray()]
    for h, data in its:
        if len(chunks[-1]) + len(data) > LIM[k] and len(chunks[-1]): chunks.append(bytearray())
        IDX[k][v][h] = [len(chunks[-1]), len(data), n0 + len(chunks) - 1]; chunks[-1] += data
    for i, c in enumerate(chunks): open(os.path.join(REPO, 'audio', f'{NAME[k]}{v}_{n0 + i}.mp3'), 'wb').write(c)
    IDX['n'][k + v] = n0 + len(chunks); sizes[k + v] = (len(chunks), round(sum(map(len, chunks)) / 1e6, 2))
json.dump(D, open(DJ, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(json.dumps(rep, ensure_ascii=False, indent=1)); print('new files', sizes)
