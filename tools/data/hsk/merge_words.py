"""Step 1: merge HSK 3.0 word list + pinyin/meanings + the English/Arabic written in tr_*.tsv into words.json."""
import json, os, re, glob, unicodedata
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(H)))
base = json.load(open(f'{H}/hsk14_base.json', encoding='utf-8'))
reuse = json.load(open(f'{H}/reuse_app.json', encoding='utf-8'))
todo = {int(r.split('\t')[0]): r.split('\t') for r in open(f'{H}/words_todo.tsv', encoding='utf-8').read().splitlines() if r.strip()}
tr = {}
for f in sorted(glob.glob(f'{H}/tr_*.tsv')):
    for r in open(f, encoding='utf-8').read().splitlines():
        c = r.split('\t')
        if len(c) >= 3: tr[int(c[0])] = c
assert len(tr) == len(todo), (len(tr), len(todo))
app = {}
for f in ('data.json', 'data_S.json', 'data_R.json', 'data_C.json'):
    for w in json.load(open(f'{ROOT}/src/data/{f}', encoding='utf-8'))['LIB']:
        if w.get('c') in ('pic', 'ex'): continue
        app.setdefault(w['h'], w)
def lower1(p):  # surnames from the dictionary are capitalised: use lower case for ordinary words
    return p[:1].lower() + p[1:] if p else p
out = {}
for h, b in base.items():
    w = {'l': b['l'], 'pos': b.get('pos', [])}
    if h in reuse:
        a = app.get(h)
        w['p'] = (a or {}).get('p') or b['p'].replace(' ', '')
        w['e'], w['ar'] = reuse[h]
        if a and a.get('ic'): w['ic'] = a['ic']
        if a and a.get('k'): w['k'] = a['k']
        w['src'] = 'app'
    out[h] = w
for i, c in todo.items():
    h = c[1]; t = tr[i]; w = out[h]
    w['e'], w['ar'] = t[1].strip(), t[2].strip()
    p = t[3].strip() if len(t) > 3 and t[3].strip() else lower1(c[2].replace(' ', ''))
    w['p'] = p
missing = [h for h, w in out.items() if not w.get('p') or not w.get('e')]
print('words', len(out), 'missing', missing)
json.dump(out, open(f'{H}/words.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
