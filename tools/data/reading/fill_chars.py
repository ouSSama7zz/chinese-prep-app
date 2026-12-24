"""After adding Library words: stroke data (src/data/strokes.json) and per-character meanings (src/data/chars.json) for the new characters.
usage: python3 tools/data/reading/fill_chars.py HANZI_WRITER_DATA_DIR CEDICT_GZ
  HANZI_WRITER_DATA_DIR = node_modules/hanzi-writer-data (npm, Arphic PL) · CEDICT_GZ = CC-CEDICT (CC BY-SA 4.0), e.g. from the pip package "pinyin" """
import gzip, json, os, re, sys
from pypinyin import lazy_pinyin, Style
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); S = os.path.join(ROOT, 'src/data')
L = lambda f: json.load(open(f'{S}/{f}', encoding='utf-8'))
def D(f, x): open(f'{S}/{f}', 'w', encoding='utf-8').write(json.dumps(x, ensure_ascii=False, separators=(',', ':')))
isH = lambda c: '一' <= c <= '鿿'
libs = [w for f in ('data.json', 'data_S.json', 'data_R.json', 'data_C.json') for w in L(f)['LIB']]
wr = [w for w in libs if w['c'] != 'ex']  # example characters are not written
st = L('strokes.json'); n = 0
for c in sorted({c for w in wr for c in w['h'] if isH(c)} - set(st)):
    x = json.load(open(f'{sys.argv[1]}/{c}.json', encoding='utf-8')); st[c] = {k: x[k] for k in ('strokes', 'medians')}; n += 1
D('strokes.json', st)
src = open(os.path.join(ROOT, 'tools/notebook/build_chars.py'), encoding='utf-8').read()
g = {}; a = src.index('SKIP ='); b = src.index('words = {}'); ced = {}
for line in gzip.open(sys.argv[2], 'rt', encoding='utf-8'):
    m = re.match(r'(\S+) (\S+) \[([^\]]+)\] /(.*)/\s*$', line)
    if m and len(m.group(2)) == 1: ced.setdefault(m.group(2), []).append((m.group(3).lower().replace('u:', 'v'), m.group(4).split('/')))
g.update(ced=ced, re=re); exec(src[a:b], g)
FIX = {'几只': ['how many', '(counting word)'], '叔叔': ['uncle', 'uncle'], '阿姨': ['(before a name)', 'aunt'], '开心果': ['open', 'heart', 'fruit; nut'], '女朋友': ['woman', 'friend', 'friend'], '冰水': ['ice', 'water'], '奶奶': ['grandma', 'grandma'], '爷爷': ['grandpa', 'grandpa'], '果酱': ['fruit', 'sauce'], '火山': ['fire', 'mountain'], '三文鱼': ['(sound: sal-)', '(sound: -mon)', 'fish'], '王后': ['king', 'king\'s wife'], '王子': ['king', 'son'], '国王': ['country', 'king'], '南瓜': ['south', 'melon; gourd'], '燕子': ['swallow', '(noun ending)'], '下班': ['to finish', 'work shift'], '家人': ['family; home', 'person'], '中文': ['China; middle', 'language; writing'], '开车': ['to drive; to open', 'car'], '期末': ['term; period', 'end'], '火腿': ['fire', 'leg'], '开心': ['open', 'heart']}
ch = L('chars.json'); new = []
for w in libs:
    h = w['h']
    if len(h) < 2 or not all(map(isH, h)) or (h in ch and h not in FIX): continue
    r = [x if x[-1].isdigit() else x + '5' for x in lazy_pinyin(h, style=Style.TONE3, neutral_tone_with_five=True)]
    ch[h] = FIX.get(h) or [g['gloss'](c, p) for c, p in zip(h, r)]; new.append((h, ch[h]))
D('chars.json', ch); print('strokes added', n, '| meanings', new)
