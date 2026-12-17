# Per-character English glosses for every word in the app (CC-CEDICT, CC BY-SA 4.0), reading chosen from the word's context.
import gzip, json, re
from pypinyin import lazy_pinyin, Style
ced = {}
for line in gzip.open('/tmp/pp/pinyin-0.4.0/pinyin/cedict.txt.gz', 'rt', encoding='utf-8'):
    if line.startswith('#'): continue
    m = re.match(r'(\S+) (\S+) \[([^\]]+)\] /(.*)/\s*$', line)
    if not m or len(m.group(2)) != 1: continue
    ced.setdefault(m.group(2), []).append((m.group(3).lower().replace('u:', 'v'), m.group(4).split('/')))
SKIP = re.compile(r'^(surname|variant of|old variant|archaic variant|used in|see |CL:|abbr\.|Japanese variant|\(Cantonese\)|\(dialect\)|radical|Kangxi|\(archaic\)|\(old\)|\(literary\))', re.I)
def gloss(ch, read):
    E = ced.get(ch) or []
    E = sorted(E, key=lambda e: (e[0] != read, e[0].rstrip('12345') != read.rstrip('12345')))
    for py, defs in E:
        good = []
        for d in defs:
            d = re.sub(r'\([^)]*\)', '', d).replace('  ', ' ').strip(' ;,')
            if not d or SKIP.match(d) or len(d) > 40: continue
            good.append(d)
            if len(good) == 2: break
        if good:
            g = '; '.join(good)
            return g if len(g) <= 28 else good[0][:28]
    return ''
words = {}
for f in ['data.json', 'data_S.json', 'data_R.json', 'data_C.json']:
    for w in json.load(open('/home/claude/new/site/' + f))['LIB']:
        h = w.get('h', '')
        if len(h) > 1 and all('一' <= c <= '鿿' for c in h): words[h] = None
out, empty = {}, 0
for h in words:
    reads = [r if r[-1].isdigit() else r + '5' for r in lazy_pinyin(h, style=Style.TONE3, neutral_tone_with_five=True)]
    g = [gloss(c, r) for c, r in zip(h, reads)]
    empty += g.count('')
    out[h] = g
s = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
open('/home/claude/new/site/chars.json', 'w').write(s)
print(len(out), 'multi-character words;', sum(len(v) for v in out.values()), 'characters;', empty, 'without a meaning;', len(s.encode()), 'bytes')
for k in ['你好', '谢谢', '中国人', '学生', '朋友', '对不起', '没关系', '飞机', '电脑', '喜欢']:
    if k in out: print(k, out[k])
