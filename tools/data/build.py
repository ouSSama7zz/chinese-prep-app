import json, os, re, sys
sys.path.insert(0, '/home/claude/new'); sys.path.insert(0, '/home/claude/hw')
import lib, mock, notes
from sent import S as S1
from sent2 import S2
OUT = '/home/claude/new/site/'; os.makedirs(OUT, exist_ok=True)
TTS = '/home/claude/tts/'
HW = '/home/claude/hw/'

S1 = dict(S1); S1['一'] = S1['一']  # keep original
SENT = {**{k: [list(x) for x in v] for k, v in S1.items()}, **{k: [list(x) for x in v] for k, v in S2.items()}}

LIB = []
for w in lib.WORDS:
    LIB.append({k: w[k] for k in ('h', 'p', 'e', 'l', 'c', 'pos', 'ic', 'also')})

# ---- strokes for every Hanzi in writable words (core/name/cls/num) ----
chars = {}
base = '/tmp/hw/node_modules/hanzi-writer-data/'
for w in LIB:
    if w['c'] == 'pic': continue
    for ch in w['h']:
        if '一' <= ch <= '鿿':
            chars[ch] = json.load(open(base + ch + '.json'))
json.dump(chars, open(OUT + 'strokes.json', 'w'), ensure_ascii=False, separators=(',', ':'))

# ---- audio bundles ----
old = json.load(open(HW + 'idx2.json'))
IDX = {'w': {'f': {}, 'm': {}}, 's': {'f': {}, 'm': {}}}
def bundle(kind, v, items, name):
    out = bytearray()
    for key, data in items:
        IDX[kind][v][key] = [len(out), len(data)]; out += data
    open(OUT + name, 'wb').write(out); return len(out)
sizes = {}
for v in 'fm':
    ow = open(HW + 'site/words_%s.mp3' % v, 'rb').read()
    items = [(k, ow[o:o + l]) for k, (o, l) in old['w'][v].items()]
    have = set(old['w'][v])
    for f in sorted(os.listdir(TTS + 'wk3')):
        if f.startswith(v + '_') and f.endswith('.mp3'):
            k = f[2:-4]
            if k not in have: items.append((k, open(TTS + 'wk3/' + f, 'rb').read())); have.add(k)
    sizes['words_' + v] = bundle('w', v, items, 'words_%s.mp3' % v)
    osb = open(HW + 'site/sent_%s.mp3' % v, 'rb').read()
    items = [(k, osb[o:o + l]) for k, (o, l) in old['s'][v].items()]
    have = set(old['s'][v])
    mp = json.load(open(TTS + 'sk3/map.json'))['idx'] if os.path.exists(TTS + 'sk3/map.json') else {}
    for k, vv in mp.items():
        if v in vv and k not in have:
            items.append((k, open(TTS + vv[v], 'rb').read())); have.add(k)
    sizes['sent_' + v] = bundle('s', v, items, 'sent_%s.mp3' % v)

# ---- mock bank to JSON ----
from pypinyin import pinyin, Style
def pyof(t):
    from pypinyin import lazy_pinyin
    r=' '.join(x for x in lazy_pinyin(t, style=Style.TONE, tone_sandhi=True) if x.strip(' ，,'))
    return r.replace('yī kuài','yí kuài').replace(' gè',' ge')

MOCK = {'T1': [list(x) for x in mock.T1], 'T2': [[a, [list(o) for o in b]] for a, b in mock.T2],
        'T4': [[a, b, c, [list(o) for o in d], e] for a, b, c, d, e in mock.T4],
        'T5': [[list(a), list(b)] for a, b in mock.T5],
        'T6': [[q, p, [list(x) for x in ans]] for q, p, ans in mock.T6],
        'T7': [{'t': d['t'], 'lines': [list(x) for x in d['lines']], 'q': [[a, b, [[o, pyof(o)] for o in c]] for a, b, c in d['q']]} for d in mock.T7]}

data = {'LIB': LIB, 'SENT': SENT, 'NOTES': {str(k): v for k, v in notes.NOTES.items()},
        'TITLES': {str(k): v for k, v in lib.TITLES.items()}, 'MOCK': MOCK, 'IDX': IDX}
json.dump(data, open(OUT + 'data.json', 'w'), ensure_ascii=False, separators=(',', ':'))

# ---- coverage report ----
miss_w = [w['h'] for w in LIB if w['h'] not in IDX['w']['f'] or w['h'] not in IDX['w']['m']]
need_s = {h for v in SENT.values() for h, p, e in v}
miss_s = [h for h in need_s if h not in IDX['s']['f'] or h not in IDX['s']['m']]
mock_utts = set(json.load(open('/home/claude/new/jobs.json'))['utt'])
miss_m = [h for h in mock_utts if h not in IDX['s']['f'] and h not in IDX['s']['m']]
mock_words = [x[0] for x in mock.T1] + [x[0] for x in mock.T2]
miss_mw = [h for h in mock_words if h not in IDX['w']['f']]
print('sizes', {k: round(v / 1e6, 2) for k, v in sizes.items()}, 'data.json', round(os.path.getsize(OUT + 'data.json') / 1e6, 2), 'strokes', round(os.path.getsize(OUT + 'strokes.json') / 1e6, 2))
print('missing word audio', len(miss_w), miss_w[:20])
print('missing sentence audio', len(miss_s), list(miss_s)[:10])
print('missing mock audio', len(miss_m), list(miss_m)[:10], 'mock words', miss_mw)
