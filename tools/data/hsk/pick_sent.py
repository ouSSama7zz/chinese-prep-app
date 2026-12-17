"""Step 3: one example sentence per HSK word.
1) a sentence from the class app (already checked), else 2) a short Tatoeba sentence (CC BY 2.0 FR) whose characters
are all in the HSK character list up to the word's level. Writes sent_pick.tsv (id, word, zh, en-from-source) for review;
the reviewed English goes in sent_en_*.tsv."""
import json, os, re, sys, csv
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(H)))
W = json.load(open(f'{H}/words.json', encoding='utf-8'))
def tsv(n):
    return [r.split('\t') for r in open(f'{H}/{n}', encoding='utf-8').read().splitlines() if r and not r.startswith('#')][1:]
lvl = lambda v: int(re.sub(r'\D.*', '', v) or 9)
CH = {}
for c, l in tsv('hsk2025_chars.tsv'): CH[c] = min(CH.get(c, 9), lvl(l))
APP = {}
for f in ('data.json', 'data_S.json', 'data_R.json', 'data_C.json'):
    for h, ss in json.load(open(f'{ROOT}/src/data/{f}', encoding='utf-8'))['SENT'].items():
        for s in ss:
            if len(s) >= 3 and s[0] and s[2]: APP.setdefault(h, []).append(s[:3])
TS = [r.split('\t') for r in open('/home/claude/hsk/ces/Chinese Example Sentences/cmn_sen_db_2.tsv', encoding='utf-8').read().splitlines()]
TS = [(r[1], r[4]) for r in TS if len(r) >= 5]
isH = lambda c: '\u4e00' <= c <= '\u9fff'
used = set(); out = []
order = sorted(W, key=lambda h: (W[h]['l'], -len(h)))
for h in order:
    w = W[h]; L = w['l']
    if h in APP: w['sent'] = APP[h][:2]; continue
    best = None
    for zh, en in TS:
        if h not in zh or zh in used: continue
        n = sum(1 for c in zh if isH(c))
        if n < len(h) + 2 or n > 14: continue
        if re.search(r'[A-Za-z0-9０-９]', zh): continue
        if any(isH(c) and CH.get(c, 9) > max(L, 2) for c in zh): continue
        sc = abs(n - 8) + (3 if '他' in zh and '她' in zh else 0)
        if best is None or sc < best[0]: best = (sc, zh, en)
    if best: used.add(best[1]); out.append((h, best[1], best[2]))
    else: out.append((h, '', ''))
json.dump(W, open(f'{H}/words.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
with open(f'{H}/sent_pick.tsv', 'w', encoding='utf-8') as f:
    for i, (h, zh, en) in enumerate(out): f.write(f'{i}\t{h}\t{zh}\t{en}\n')
print('from app', sum(1 for w in W.values() if w.get('sent')), 'tatoeba', sum(1 for o in out if o[1]), 'none', [o[0] for o in out if not o[1]])
