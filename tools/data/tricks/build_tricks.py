"""Memory tricks for characters -> src/data/tricks.json {char: text}.  usage: python tools/data/tricks/build_tricks.py path/to/makemeahanzi/dictionary.txt
Source: Make Me a Hanzi (dictionary.txt, github.com/skishore/makemeahanzi). Meaning part + sound part are used for every character;
picture/idea stories only for the list below, because many of the others are far-fetched. The sound part is named only if it still sounds alike today."""
import json, os, re, sys, unicodedata
from pypinyin import pinyin, Style
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))) + '/'
STORY = '好您见名字国她他友多大天月明看米上下坐住本果话出飞早床休息忙间手牛羊肉门鱼思汽走望男妻笔笑火二三心虎冰朵腿伞钓龟鹿木竹耳目网末甘寸林森安酒姑景娶眉盲雷入食音羽售香念甜山雨马人口女水日足晚帮语现歌先电鸟棉馆双'
OWN = {'去': '土 (earth) on top, 厶 below: you walk on the earth to go somewhere.', '体': 'A person 亻 and their root 本: the body.', '左': 'The hand that holds the work 工: left. (右 has a mouth 口: right.)', '右': 'The hand that puts food in the mouth 口: right. (左 has 工: left.)',
       '买': 'No 十 on top: you buy. (卖 has 十 on top: you sell.)', '习': 'Half of 羽 (feathers): a small bird that practises flying.'}
DROP = set('商医些系再每象盘特地条准就租题顺德鼠可别非')
D = {}
for l in open(sys.argv[1], encoding='utf-8'):
    d = json.loads(l); D[d['character']] = d
bare = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c) or c == '\u0308')
def rime(s): return re.sub(r'^(zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw])', '', s)
def near(c, ph):
    a = {bare(x) for x in D.get(c, {}).get('pinyin', [])}; b = {x for r in pinyin(ph, style=Style.NORMAL, heteronym=True) for x in r}
    return any(x == y or (rime(x) == rime(y) and len(rime(x)) > 1) or (rime(x) == rime(y) and x[0] == y[0]) for x in a for y in b)
chars = {}
for f in ['src/data/data_C.json', 'src/data/data_R.json', 'src/data/data_S.json', 'src/data/data.json'] + [f'hsk/data_H{i}.json' for i in (1, 2, 3, 4)]:
    for w in json.load(open(R + f, encoding='utf-8'))['LIB']:
        for c in w['h']:
            if '一' <= c <= '鿿': chars[c] = 1
out = {}
for c in chars:
    if c in OWN: out[c] = OWN[c]; continue
    e = D.get(c, {}).get('etymology')
    if not e or c in DROP: continue
    if e['type'] == 'pictophonetic' and e.get('hint'):
        t = f"{e.get('semantic', '')} = {e['hint'].split(';')[0].strip()}"
        ph = e.get('phonetic')
        if ph and near(c, ph): t += f" · {ph} {pinyin(ph)[0][0]} ≈ the sound"
        elif not e.get('semantic'): continue
        out[c] = t
    elif c in STORY and e.get('hint'):
        t = re.sub(r'\s+', ' ', e['hint']).strip()
        t = re.sub(r'[;,] ?(\S) (?:also )?provides the pronun\w*', r'. \1 also gives the sound', t)
        t = re.sub(r'^Simplified form of \S+[;,] ?', '', t); t = re.sub(r'[;,] compare.*$', '', t)
        out[c] = t[0].upper() + t[1:]
json.dump(out, open(R + 'src/data/tricks.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(out), 'of', len(chars), os.path.getsize(R + 'src/data/tricks.json'), 'bytes')
