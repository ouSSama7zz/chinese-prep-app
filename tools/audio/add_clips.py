"""Put clips made by repair.py into the app WITHOUT rewriting the existing audio bundles.

usage: python3 tools/audio/add_clips.py old_check.json DIR:voice [DIR:voice ...]
  old_check.json = output of verify_clips.py for the existing clips (errors per key/kind/voice), may be '-'
  DIR = a repair.py output folder (map.json inside), voice = f or m
Rules (per text, voice):
  normal: new clip with 0 errors -> used.  Male with errors -> male entry removed (the app plays the female clip).
          Female with errors -> used only if it has fewer errors than the old clip (or there is no old clip and errors <= 1).
  slow:   new slow with 0 errors -> used; otherwise the slow entry is removed (the app plays the normal clip at 0.75 speed).
New clips go into NEW bundle files after the existing ones; IDX in src/data/data.json is updated.
"""
import json, os, sys
T = '/home/claude/tts/'
F = lambda f: f if f.startswith('/') else T + f
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DJ = os.path.join(REPO, 'src/data/data.json')
D = json.load(open(DJ, encoding='utf-8')); IDX = D['IDX']
OLD = {}
if sys.argv[1] != '-':
    for h, k, v, g, e, n in json.load(open(sys.argv[1], encoding='utf-8')): OLD[(h, k, v)] = e
NAME = {'s': 'a2_sent_', 'ss': 'a2_sslow_', 'w': 'a2_words_', 'ws': 'a2_wslow_'}
LIM = {'s': 2_600_000, 'ss': 2_600_000, 'w': 500_000, 'ws': 500_000}
add = {}   # (kind, v) -> [(key, bytes)]
rep = {}
def cnt(x): rep[x] = rep.get(x, 0) + 1
for arg in sys.argv[2:]:
    d, v = arg.rsplit(':', 1)
    mp = json.load(open(os.path.join(d, 'map.json'), encoding='utf-8'))
    for mk, x in mp.items():
        p, h = mk.split('|', 1); k, ks = (p, p + 's')
        if not x.get('n'): cnt('failed-to-make'); continue
        e = x['e']; had = h in IDX[k][v]; olde = OLD.get((h, k, v), 0 if had else None)
        if e == 0: use = True
        elif v == 'm': use = False
        else: use = (olde is None and e <= 1) or (olde is not None and e < olde)
        if use:
            add.setdefault((k, v), []).append((h, open(F(x['n']), 'rb').read())); cnt(f'{k}{v} new' if not had else f'{k}{v} replaced')
        elif v == 'm' and had and (olde is None or olde > 0):
            IDX[k][v].pop(h, None); IDX[ks][v].pop(h, None); cnt(f'{k}m removed (female plays)'); continue
        else: cnt(f'{k}{v} kept old / none')
        if use:
            if x.get('ns') and x.get('es') == 0:
                add.setdefault((ks, v), []).append((h, open(F(x['ns']), 'rb').read())); cnt(f'{ks}{v} slow')
            elif IDX[ks][v].pop(h, None): cnt(f'{ks}{v} slow removed (normal x0.75)')
        elif had and OLD.get((h, ks, v), 0) > 0:
            IDX[ks][v].pop(h, None); cnt(f'{ks}{v} bad old slow removed')
sizes = {}
for (k, v), its in add.items():
    n0 = IDX['n'].get(k + v, 0); chunks = [bytearray()]
    for h, data in its:
        if len(chunks[-1]) + len(data) > LIM[k] and len(chunks[-1]): chunks.append(bytearray())
        IDX[k][v][h] = [len(chunks[-1]), len(data), n0 + len(chunks) - 1]; chunks[-1] += data
    for i, c in enumerate(chunks):
        open(os.path.join(REPO, 'audio', f'{NAME[k]}{v}_{n0 + i}.mp3'), 'wb').write(c)
    IDX['n'][k + v] = n0 + len(chunks); sizes[k + v] = (len(chunks), round(sum(map(len, chunks)) / 1e6, 2))
D['IDX'] = IDX
json.dump(D, open(DJ, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(json.dumps(rep, ensure_ascii=False, indent=1)); print('new files', sizes)
