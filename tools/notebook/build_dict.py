# Pinyin -> Hanzi dictionary for the notebook: common words + characters, ordered by frequency.
# Format: {"nihao": "你好33,拟好33", ...}  key = toneless pinyin (ü -> v), entries = hanzi + one tone digit per character (5 = neutral)
import json, os, re, jieba
from pypinyin import pinyin, lazy_pinyin, Style
path = os.path.join(os.path.dirname(jieba.__file__), 'dict.txt')
rows = []
for line in open(path, encoding='utf-8'):
    p = line.split()
    if len(p) >= 2 and re.fullmatch(r'[一-鿿]{1,4}', p[0]): rows.append((p[0], int(p[1])))
rows.sort(key=lambda r: -r[1])
# common characters: GB2312 level 1 (3755 most common)
lvl1 = set()
for hi in range(0xB0, 0xD8):
    for lo in range(0xA1, 0xFF):
        try: lvl1.add(bytes([hi, lo]).decode('gb2312'))
        except Exception: pass
words = [w for w, f in rows if len(w) >= 2 and all(c in lvl1 for c in w)][:14000]
chars = [w for w, f in rows if len(w) == 1 and w in lvl1]
chars += sorted(lvl1 - set(chars))
def t3(s):
    m = re.fullmatch(r'([a-zü]+)([1-5])', s.replace('v', 'ü'))
    return (m.group(1).replace('ü', 'v'), m.group(2)) if m else None
D = {}
def add(h, sy):
    if not sy or None in sy: return
    k = ''.join(b for b, t in sy); e = h + ''.join(t for b, t in sy)
    L = D.setdefault(k, [])
    if e not in L: L.append(e)
for c in chars:  # every reading of a character
    for r in pinyin(c, style=Style.TONE3, heteronym=True, neutral_tone_with_five=True)[0]:
        add(c, [t3(r)])
for w in words:
    add(w, [t3(x) for x in lazy_pinyin(w, style=Style.TONE3, neutral_tone_with_five=True)])
out = {k: ','.join(v) for k, v in D.items()}
s = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
open('/home/claude/new/site/nbdict.json', 'w').write(s)
print('keys', len(out), 'entries', sum(len(v) for v in D.values()), 'bytes', len(s.encode()))
print(out['nihao'][:60], '|', out['shi'][:80], '|', out.get('zhongguo'), '|', out.get('xiexie'), '|', out.get('lv')[:40])
