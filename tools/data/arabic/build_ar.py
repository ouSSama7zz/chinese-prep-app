"""Build src/data/ar.json (Arabic meanings) from the translation files in this folder.
  words_en.tsv / sents_en.tsv : id <TAB> Chinese <TAB> English   (export of every English meaning in src/data)
  words_ar_*.tsv / sents_ar_*.tsv : id <TAB> Arabic
Run:  python tools/data/arabic/build_ar.py   — it stops if any id has no Arabic.
The app shows "English · العربية" when a student turns on Meanings: English + العربية."""
import glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
def tsv(p): return [l.rstrip('\n').split('\t') for l in open(p, encoding='utf-8') if l.strip()]
out = {}
for kind in ('words', 'sents'):
    en = {int(r[0]): r[2] for r in tsv(os.path.join(HERE, kind + '_en.tsv'))}
    ar = {}
    for p in sorted(glob.glob(os.path.join(HERE, kind + '_ar_*.tsv'))):
        for r in tsv(p):
            if len(r) < 2 or not r[1].strip(): sys.exit(f'empty line in {p}: {r}')
            ar[int(r[0])] = r[1].strip()
    missing = sorted(set(en) - set(ar)); extra = sorted(set(ar) - set(en))
    if missing or extra: sys.exit(f'{kind}: missing {missing[:20]} extra {extra[:20]}')
    out['w' if kind == 'words' else 's'] = {en[i]: ar[i] for i in sorted(en)}
    print(kind, len(en), 'translated')
json.dump(out, open(os.path.join(ROOT, 'src', 'data', 'ar.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('wrote src/data/ar.json')
