"""After add_words.py: every word's clip in audio/*.mp3 (via IDX) must be byte-identical to the checked clip in the wordgen maps.

usage: python3 tools/audio/check_bundle.py DIR:f DIR:m ...
"""
import json, os, sys, hashlib
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TTS = '/home/claude/tts/'; F = lambda f: f if f.startswith('/') else TTS + f
IDX = json.load(open(os.path.join(REPO, 'src/data/data.json'), encoding='utf-8'))['IDX']
NAME = {'w': 'a2_words_', 'ws': 'a2_wslow_'}; BUF = {}
def clip(k, v, e):
    fn = os.path.join(REPO, 'audio', f'{NAME[k]}{v}_{e[2]}.mp3')
    if fn not in BUF: BUF[fn] = open(fn, 'rb').read()
    return BUF[fn][e[0]:e[0] + e[1]]
ok = bad = 0; miss = []
for arg in sys.argv[1:]:
    d, v = arg.rsplit(':', 1)
    for h, x in json.load(open(os.path.join(d, 'map.json'), encoding='utf-8')).items():
        e = IDX['w'][v].get(h)
        if not e or not x.get('n'): continue
        same = hashlib.md5(clip('w', v, e)).digest() == hashlib.md5(open(F(x['n']), 'rb').read()).digest()
        if same: ok += 1
        elif x['err'] == 0: bad += 1; miss.append((v, h))
print('word clips identical to the checked file:', ok, '| passing clips NOT in the app:', bad, miss[:20])
