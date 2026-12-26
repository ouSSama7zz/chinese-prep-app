"""Build src/data/fr.json (French) from the translation files in this folder.
  words_fr.txt      : one line per row of ../arabic/words_en.tsv (same order)
  s1+s2+s3+s4.txt   : one line per row of ../arabic/sents_en.tsv (ids 0-379, 380-759, 760-1129, 1130-1479)
  pres_fr.txt       : one line per line of ../speaking/pres_en.txt
  labels_fr.txt     : English=French (the "My information" form and other single lines)
Write a normal space before ? ! : ; and inside « »: it becomes a no-break space here.
Run:  python tools/data/french/build_fr.py   then build/build.py. It stops if a line is missing.  --review FILE.tsv writes all lines side by side."""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(H); ROOT = os.path.dirname(os.path.dirname(T))
rd = lambda *p: open(os.path.join(*p), encoding='utf-8').read().rstrip('\n').split('\n')
tsv = lambda f: [l.split('\t') for l in rd(T, 'arabic', f)]
def pair(name, zh, en, mn):
    if len(en) != len(mn): sys.exit(f'{name}: {len(en)} English lines, {len(mn)} Mongolian lines')
    for i, (e, m) in enumerate(zip(en, mn)):
        if not m.strip(): sys.exit(f'{name} {i}: empty ({e})')
        if m != m.strip(): sys.exit(f'{name} {i}: spaces at the ends')
        if e.count('＿＿') != m.count('＿＿'): print('CHECK blanks', name, i, e, '|', m)
        if re.search(r'[^ \u2026(][?!;]|\w:(?!\d)| {2}', m.replace('？','').replace('！','')): print('CHECK French spacing', name, i, m)
    fx = lambda m: re.sub(r' (?=[?!:;»])|(?<=«) ', '\u00a0', m)
    return [(z, e, fx(m)) for z, e, m in zip(zh, en, mn)]
W = tsv('words_en.tsv'); S = tsv('sents_en.tsv'); P = rd(T, 'speaking', 'pres_en.txt'); L = [x.split('=', 1) for x in rd(H, 'labels_fr.txt')]
w = pair('words', [r[1] for r in W], [r[2] for r in W], rd(H, 'words_fr.txt'))
s = pair('sents', [r[1] for r in S], [r[2] for r in S], sum((rd(H, f's{n}.txt') for n in (1, 2, 3, 4)), []))
p = pair('pres', [''] * len(P), P, rd(H, 'pres_fr.txt')) + pair('labels', [''] * len(L), [x[0] for x in L], [x[1] for x in L])
out = {k: {e: m for _, e, m in v} for k, v in (('w', w), ('s', s), ('p', p))}
json.dump(out, open(os.path.join(ROOT, 'src', 'data', 'fr.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
if '--review' in sys.argv:
    with open(sys.argv[sys.argv.index('--review') + 1], 'w', encoding='utf-8') as f:
        for k, v in (('word', w), ('sentence', s), ('presentation', p)):
            for i, (z, e, m) in enumerate(v): f.write(f'{k} {i}\t{z}\t{e}\t{m}\n')
print({k: len(v) for k, v in out.items()}, 'wrote src/data/fr.json')
