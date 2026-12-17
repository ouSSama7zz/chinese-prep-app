import json, os, sys
from pypinyin import pinyin, Style
SITE = '/home/claude/new/site/'; T = '/home/claude/tts/'; os.chdir(T)
D = json.load(open(SITE + 'data.json'))         # Listening data (LIB, SENT, NOTES, TITLES, MOCK, IDX old)
DS = json.load(open('/home/claude/new/data_S.json')); DR = json.load(open('/home/claude/new/data_R.json')); DC = json.load(open('/home/claude/new/data_C.json'))
OLD = D['IDX']
oldb = {(k, v): open('/home/claude/new/old_audio/' + ('words_' if k == 'w' else 'sent_') + v + '.mp3', 'rb').read() for k in 'ws' for v in 'fm'}
OLD = json.load(open('/home/claude/new/old_audio/idx.json'))
DLG = json.load(open('/home/claude/new/dlg.json'))
mf = json.load(open(T + 'v2/f/map.json')); mm = json.load(open(T + 'v2/m/map.json')) if os.path.exists(T + 'v2/m/map.json') else {}
KIND = {'w': 'w', 'wS': 'ws', 's': 's', 'sS': 'ss'}
items = {(k, v): [] for k in ('w', 'ws', 's', 'ss') for v in 'fm'}
have = set()
def addf(kind, v, key, data):
    if (kind, v, key) in have: return
    have.add((kind, v, key)); items[(kind, v)].append((key, data))
for mk, x in mf.items():
    p, key = mk.split('|', 1); addf(KIND[p], 'f', key, open(x['f'], 'rb').read())
DROP = set(json.load(open(T + 'male_drop.json')))
for mk, x in mm.items():
    p, key = mk.split('|', 1); kind = KIND[p]
    if key in DROP: continue
    if x['e'] > 0 or (kind in ('ws', 'ss') and mm.get(p[0] + '|' + key, {}).get('e', 0) > 0): continue   # keep only tone-clean male clips
    addf(kind, 'm', key, open(x['f'], 'rb').read())
for k in 'ws':
    for v in 'fm':
        for key, (o, l) in OLD[k][v].items():
            if v == 'm' and key in DROP: continue
            addf(k, v, key, oldb[(k, v)][o:o + l])
IDX = {k: {'f': {}, 'm': {}} for k in ('w', 'ws', 's', 'ss')}; IDX['n'] = {}
NAME = {'w': 'a2_words_', 'ws': 'a2_wslow_', 's': 'a2_sent_', 'ss': 'a2_sslow_'}
sizes = {}; CH = 2_600_000
for f in os.listdir(SITE):
    if f.startswith('a2_') and f.endswith('.mp3'): os.remove(SITE + f)
IDX['nL'] = {}
for (k, v), its in items.items():
    if not its: continue
    kk = k if k in ('w', 's') else k[0]
    LK = set(OLD[kk]['f']) | set(OLD[kk]['m'])
    its.sort(key=lambda x: x[0] not in LK)
    chunks = [bytearray()]
    for key, data in its:
        lim = 500_000 if k in ('w', 'ws') else CH  # small word bundles: the first word plays sooner
        if len(chunks[-1]) + len(data) > lim and len(chunks[-1]): chunks.append(bytearray())
        IDX[k][v][key] = [len(chunks[-1]), len(data), len(chunks) - 1]; chunks[-1] += data
    IDX['n'][k + v] = len(chunks)
    IDX['nL'][k + v] = 1 + max([IDX[k][v][key][2] for key, _ in its if key in LK] or [0])
    for i, c in enumerate(chunks):
        open(SITE + NAME[k] + v + '_' + str(i) + '.mp3', 'wb').write(c)
    sizes[NAME[k] + v] = (len(chunks), round(sum(map(len, chunks)) / 1e6, 2))
D['IDX'] = IDX
# pinyin map for speech scoring
chars = set()
def walk(o):
    if isinstance(o, str): chars.update(c for c in o if '一' <= c <= '鿿')
    elif isinstance(o, dict): [walk(x) for x in o.values()]
    elif isinstance(o, list): [walk(x) for x in o]
for X in (D, DS, DR, DC, DLG): walk({k: v for k, v in X.items() if k != 'IDX'})
D['PYM'] = {c: list(dict.fromkeys(pinyin(c, style=Style.NORMAL, heteronym=True)[0])) for c in sorted(chars)}
D['DLG'] = DLG['L']; DS['DLG'] = DLG['S']; DR['DLG'] = DLG['R']
json.dump(DS, open(SITE + 'data_S.json', 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(DR, open(SITE + 'data_R.json', 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(DC, open(SITE + 'data_C.json', 'w'), ensure_ascii=False, separators=(',', ':'))
DLG['C'] = DC['DLG']
miss = [(k, x[1]) for k, X in DLG.items() for ds in X.values() for d in ds for x in d['lines'] if x[1] not in IDX['s'][d['roles'][x[0]][1]]]
print('dialogue audio missing', len(miss), miss[:5])
json.dump(D, open(SITE + 'data.json', 'w'), ensure_ascii=False, separators=(',', ':'))
# strokes for every writable character of all subjects
base = '/tmp/hw/node_modules/hanzi-writer-data/'; st = {}; miss = []
for X in (D, DS, DR, DC):
    for w in X['LIB']:
        if w['c'] == 'pic': continue
        for ch in w['h']:
            if '一' <= ch <= '鿿' and ch not in st:
                if os.path.exists(base + ch + '.json'): st[ch] = json.load(open(base + ch + '.json'))
                else: miss.append(ch)
json.dump(st, open(SITE + 'strokes.json', 'w'), ensure_ascii=False, separators=(',', ':'))
# coverage
def cov(X, name, need_m=True):
    mw = [w['h'] for w in X['LIB'] if w['h'] not in IDX['w']['f']]
    ms = [h for v in X['SENT'].values() for h, p, e in v if h not in IDX['s']['f']]
    print(name, 'missing word audio', len(mw), mw[:8], '| sentence audio', len(ms), ms[:5])
cov(D, 'L'); cov(DS, 'S'); cov(DR, 'R'); cov(DC, 'C')
B = DS['BANK']; need = [q[0] for q in B['QA']] + [q[2] for q in B['QA']] + [q[1] for q in B['PIC']] + [q[0] for q in B['DIA']] + [q[2] for q in B['DIA']] + [x[0] for t in B['TALK'] for x in t[3]] + [x[1] for v in B['TEXTS'].values() for x in v]
print('S bank audio missing', [h for h in need if h not in IDX['s']['f']][:10])
print('sizes', sizes, 'strokes', len(st), 'missing strokes', miss, 'data.json', round(os.path.getsize(SITE + 'data.json') / 1e6, 2))
print('counts', {k: {v: len(IDX[k][v]) for v in 'fm'} for k in IDX if k not in ('n', 'nL')})
