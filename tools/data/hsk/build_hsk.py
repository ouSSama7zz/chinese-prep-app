"""Step 4: build the HSK 1–4 sections of the app → hsk/data_H1..4.json + hsk/strokes.json (repo root, served as static files).
Inputs (this folder): words.json (merge_words.py + topics.py + pick_sent.py), sent_pick.tsv + sent_en_*.tsv (reviewed English;
lines with X = our own sentence), content_hsk.py (guide, grammar, dialogues).
Stroke data: hanzi-writer-data (Arphic Public License) — npm install hanzi-writer-data in /tmp/hw.
Run:  python tools/data/hsk/build_hsk.py   (needs: pip install pypinyin jieba)"""
import json, os, re, random, glob, sys
import jieba, pypinyin
from pypinyin import Style
jieba.setLogLevel(60)
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(os.path.dirname(H)))
sys.path.insert(0, H)
from content_hsk import GUIDE, GRAMMAR, DLG
OUT = os.path.join(ROOT, 'hsk'); os.makedirs(OUT, exist_ok=True)
W = json.load(open(f'{H}/words.json', encoding='utf-8'))
isH = lambda c: '\u4e00' <= c <= '\u9fff'
PUN = {'，': ',', '。': '.', '？': '?', '！': '!', '：': ':', '；': ';', '、': ',', '“': '"', '”': '"', '「': '"', '」': '"', '（': '(', '）': ')', '…': '…', '—': '—'}
FIXPY = {'一下': 'yíxià', '一会儿': 'yíhuìr', '一样': 'yíyàng', '一共': 'yígòng', '一定': 'yídìng', '一半': 'yíbàn', '一起': 'yìqǐ', '一点儿': 'yìdiǎnr',
         '一些': 'yìxiē', '一直': 'yìzhí', '一般': 'yìbān', '一切': 'yíqiè', '一生': 'yìshēng', '一块儿': 'yíkuàir', '不客气': 'bú kèqi', '不错': 'búcuò', '不用': 'búyòng'}
NAMES = {'大卫': 'Dàwèi', '玛丽': 'Mǎlì', '王方': 'Wáng Fāng', '小王': 'Xiǎo Wáng', '小李': 'Xiǎo Lǐ', '小张': 'Xiǎo Zhāng', '小刘': 'Xiǎo Liú', '小陈': 'Xiǎo Chén',
         '安娜': 'Ānnà', '李文': 'Lǐ Wén', '小周': 'Xiǎo Zhōu', '小马': 'Xiǎo Mǎ', '老张': 'Lǎo Zhāng', '南希': 'Nánxī', '小明': 'Xiǎomíng', '北京': 'Běijīng', '上海': 'Shànghǎi',
         '东京': 'Dōngjīng', '日本': 'Rìběn', '中国': 'Zhōngguó', '美国': 'Měiguó', '加拿大': 'Jiānádà', '北海道': 'Běihǎidào', '西班牙': 'Xībānyá', '印度': 'Yìndù', '亚洲': 'Yàzhōu'}
for h in list(W) + list(NAMES): jieba.add_word(h, 200000)
for x in ('把门', '一斤', '几斤', '十斤', '两斤', '五斤', '电子邮箱'): jieba.del_word(x)
TONE = {c: t for t, cs in enumerate(['āēīōūǖ', 'áéíóúǘ', 'ǎěǐǒǔǚ', 'àèìòùǜ'], 1) for c in cs}
def tone(p): return next((TONE[c] for c in p if c in TONE), 0)
NEUTRAL = {'的': 'de', '了': 'le', '吗': 'ma', '呢': 'ne', '吧': 'ba', '们': 'men', '着': 'zhe', '过': 'guo', '么': 'me', '子': 'zi', '个': 'ge'}
def syl(tok):
    if tok in NAMES: return [NAMES[tok]]
    if tok in FIXPY: return [FIXPY[tok]]
    if tok in W and W[tok].get('p') and len(tok) > 1: return [W[tok]['p']]
    return [x[0] for x in pypinyin.pinyin(tok, style=Style.TONE, errors='ignore')]
def py(s):
    toks = list(jieba.cut(s, HMM=False)); seq = []  # [(token, [syllables])]
    for t in toks:
        if any(isH(c) for c in t):
            sy = syl(t)
            if len(t) == 1 and t in NEUTRAL and seq and t != '个': sy = [NEUTRAL[t]]
            if t == '个' and seq: sy = ['ge']
            seq.append([t, sy])
        else: seq.append([t, None])
    flat = [(i, j) for i, (t, sy) in enumerate(seq) if sy and len(sy) == len(t) for j in range(len(sy))]
    for n, (i, j) in enumerate(flat):  # tone change of 一 and 不
        c = seq[i][0][j]
        if c not in '一不' or n + 1 >= len(flat): continue
        i2, j2 = flat[n + 1]; nt = tone(seq[i2][1][j2])
        if c == '不' and nt == 4: seq[i][1][j] = 'bú'
        elif c == '一' and seq[i][1][j] == 'yī' and not (j > 0 and seq[i][0][j-1] in '第十'):
            if nt == 4: seq[i][1][j] = 'yí'
            elif nt in (1, 2, 3): seq[i][1][j] = 'yì'
    out, cap = [], True
    for t, sy in seq:
        if sy is not None:
            w = ''.join(sy)
            if cap: w = w[:1].upper() + w[1:]
            out.append(w); cap = False
        else:
            x = ''.join(PUN.get(c, c) for c in t).strip()
            if not x: continue
            if out and x[0] in ',.?!:;…)': out[-1] += x
            else: out.append(x)
            if any(c in x for c in '.?!'): cap = True
    return ' '.join(out).replace('( ', '(')
def tsv(n):
    return [r.split('\t') for r in open(f'{H}/{n}', encoding='utf-8').read().splitlines() if r and not r.startswith('#')][1:]

# ---- sentences: reviewed English, our own replacements
pick = {int(r.split('\t')[0]): r.split('\t') for r in open(f'{H}/sent_pick.tsv', encoding='utf-8').read().splitlines() if r.strip()}
rev = {}
for f in sorted(glob.glob(f'{H}/sent_en_*.tsv')):
    for r in open(f, encoding='utf-8').read().splitlines():
        if not r.strip(): continue
        c = r.split('\t'); rev[int(c[0])] = c[1:]
SNT, bad = {}, []
for i, c in pick.items():
    h = c[1]; r = rev.get(i)
    if not r: bad.append(f'{i} {h} (no review)'); continue
    if r[0] == 'X': zh, en, src = r[1], r[2], 'own'
    else: zh, en, src = c[2], r[0], 'tatoeba'
    if h not in zh and not (len(h) == 1 and h in zh): bad.append(f'{i} {h} not in {zh}')
    SNT[h] = [[zh, py(zh), en]]
if bad: sys.exit('Sentence problems:\n' + '\n'.join(bad))

TOP_ORDER = 'gr name ppl pro q num mw mon time dir plc ctry fruit food clo obj home trans ani nat body feel hob job cls net soc adj verb abs gram chars'.split()
TOP = {'gr': ('问候·礼貌', 'Greetings'), 'name': ('名字·介绍', 'Names'), 'ppl': ('人·家人', 'People & family'), 'pro': ('代词', 'Pronouns'), 'q': ('疑问词', 'Question words'),
       'num': ('数字', 'Numbers'), 'mw': ('量词', 'Measure words'), 'mon': ('钱·购物', 'Money & shopping'), 'time': ('时间·日期', 'Time & dates'), 'dir': ('方向·方位', 'Directions'),
       'plc': ('地点', 'Places'), 'ctry': ('国家·语言', 'Countries & languages'), 'fruit': ('水果·植物', 'Fruit & plants'), 'food': ('食物·饮料', 'Food & drinks'), 'clo': ('衣服', 'Clothes'),
       'obj': ('东西', 'Things'), 'home': ('家·日常生活', 'Home & daily life'), 'trans': ('交通·旅游', 'Transport & travel'), 'ani': ('动物', 'Animals'), 'nat': ('天气·自然', 'Weather & nature'),
       'body': ('身体·健康', 'Body & health'), 'feel': ('感情·性格', 'Feelings & character'), 'hob': ('爱好·运动', 'Hobbies & sports'), 'job': ('职业·工作', 'Jobs & work'),
       'cls': ('课堂·学习', 'Study & school'), 'net': ('手机·网络', 'Phone & internet'), 'soc': ('社会·文化', 'Society & culture'), 'adj': ('形容词', 'Describing words'),
       'verb': ('动词', 'Action words'), 'abs': ('抽象词', 'Ideas & abstract words'), 'gram': ('语法词', 'Grammar words'), 'chars': ('汉字', 'Characters')}
def units(words):
    by = {}
    for h in words: by.setdefault(W[h]['k'], []).append(h)
    chunks = []
    for k in TOP_ORDER:
        hs = by.get(k, [])
        if not hs: continue
        n = max(1, round(len(hs) / 22)); size = -(-len(hs) // n)
        for j in range(0, len(hs), size): chunks.append([hs[j:j + size], [k]])
    merged = []
    for c in chunks:  # join small neighbours (≤ 26 words)
        if merged and len(merged[-1][0]) + len(c[0]) <= 26 and (len(merged[-1][0]) < 12 or len(c[0]) < 12):
            merged[-1][0] += c[0]; merged[-1][1] += [k for k in c[1] if k not in merged[-1][1]]
        else: merged.append([list(c[0]), list(c[1])])
    out = []  # a very small unit joins its neighbour
    for c in merged:
        if out and len(c[0]) < 8: out[-1][0] += c[0]; out[-1][1] += [k for k in c[1] if k not in out[-1][1]]
        elif out and len(out[-1][0]) < 8: out[-1][0] += c[0]; out[-1][1] += [k for k in c[1] if k not in out[-1][1]]
        else: out.append(c)
    return out

WCH = {}
for c, l in tsv('hsk2025_writing_chars.tsv'): WCH.setdefault(int(re.sub(r'\D.*', '', l) or 9), []).append(c)
rnd = random.Random(7)
def tone_variants(p):
    base = {'ā': 'a', 'á': 'a', 'ǎ': 'a', 'à': 'a', 'ē': 'e', 'é': 'e', 'ě': 'e', 'è': 'e', 'ī': 'i', 'í': 'i', 'ǐ': 'i', 'ì': 'i', 'ō': 'o', 'ó': 'o', 'ǒ': 'o', 'ò': 'o',
            'ū': 'u', 'ú': 'u', 'ǔ': 'u', 'ù': 'u', 'ǖ': 'ü', 'ǘ': 'ü', 'ǚ': 'ü', 'ǜ': 'ü'}
    T = {'a': 'āáǎà', 'e': 'ēéěè', 'i': 'īíǐì', 'o': 'ōóǒò', 'u': 'ūúǔù', 'ü': 'ǖǘǚǜ'}
    idx = [i for i, ch in enumerate(p) if ch in base]
    out = set()
    for _ in range(40):
        q = list(p)
        for i in idx:
            if rnd.random() < .6 or len(idx) == 1: q[i] = rnd.choice(T[base[p[i]]])
        s = ''.join(q)
        if s != p: out.add(s)
        if len(out) >= 3: break
    return list(out)[:3]

STR = {}
HWD = '/tmp/hw/node_modules/hanzi-writer-data/'
have = set(json.load(open(f'{ROOT}/src/data/strokes.json', encoding='utf-8')))
stats = []
for L in (1, 2, 3, 4):
    words = [h for h in W if W[h]['l'] == L]
    U = units(words)
    LIB, SENT, NOTES, TITLES, MC = [], {}, {}, {}, []
    G = GRAMMAR[L]
    for u, (hs, ks) in enumerate(U, 1):
        zh = '·'.join(TOP[k][0] for k in ks[:2]); en = ' · '.join(TOP[k][1] for k in ks[:2])
        TITLES[str(u)] = [zh, py(zh.replace('·', '，')).replace(',', ' ·'), f'HSK {L} · Unit {u} · {en}']
        for h in hs:
            w = W[h]
            p = FIXPY.get(h, w['p'])
            LIB.append({'h': h, 'p': p, 'e': w['e'], 'l': u, 'c': 'core', 'pos': '', 'ic': w.get('ic'), 'also': [], 'k': w['k'], 'ar': w.get('ar', '')})
            s = w.get('sent') or SNT.get(h)
            if s: SENT[h] = [list(x[:3]) for x in s[:2]]
        NOTES[str(u)] = []
    # grammar notes spread over the units
    nU = len(U)
    for j, g in enumerate(G):
        u = 1 + (j * nU) // len(G)
        NOTES[str(u)].append([f'语法 · {g[0]}', f'{g[1]} Example: {g[2]} {py(g[2])} — {g[3]}'])
    for u in range(1, nU + 1):
        ks = U[u - 1][1]
        if not NOTES[str(u)]: NOTES[str(u)].append(['Topic', f"These words are about: {', '.join(TOP[k][1].lower() for k in ks)}. Learn them with the example sentence, then write them."])
    # dialogues: one every few units
    DL = {}
    for j, (t, roles, lines, q) in enumerate(DLG[L]):
        u = 1 + (j * nU) // len(DLG[L])
        DL.setdefault(str(u), []).append({'t': t, 'src': 'Original dialogue', 'roles': roles, 'lines': [[r, zh, py(zh), en] for r, zh, en in lines],
                                          'q': [[q[0], py(q[0]), q[1], [[o, py(o)] for o in q[2]]]]})
    # mock bank (HSK 3.0 style: listening, reading, pinyin)
    byLen = {}
    for x in LIB: byLen.setdefault(len(x['h']), []).append(x)
    def others(x, key, n=3, same=None):
        pool = [y for y in (same or LIB) if y['h'] != x['h'] and y[key] != x[key]]
        if len(pool) < n: pool = [y for y in LIB if y['h'] != x['h'] and y[key] != x[key]]
        seen, out = {x[key]}, []
        rnd.shuffle(pool)
        for y in pool:
            if y[key] in seen: continue
            seen.add(y[key]); out.append(y)
            if len(out) == n: break
        return out
    def mc(p, u, q, right, wrong, x, w, au=None, tx=None):
        o = [right] + wrong; rnd.shuffle(o)
        d = {'p': p, 'l': u, 'q': q, 'o': o, 'a': o.index(right), 'x': x, 'w': w}
        if au: d['au'] = au
        if tx: d['tx'] = tx
        MC.append(d)
    gloss = lambda e: e.split(';')[0].strip()
    for u in range(1, nU + 1):
        X = [x for x in LIB if x['l'] == u]; rnd.shuffle(X)
        withS = [x for x in X if x['h'] in SENT]
        for x in X[:3]:  # 1 hear a word
            ws = others(x, 'h', 3, [y for y in byLen.get(len(x['h']), []) if y['h'] not in x['h'] and x['h'] not in y['h']])
            mc(1, u, 'Listen and choose the word you hear.', x['h'], [y['h'] for y in ws], f"{x['h']} {x['p']} — {gloss(x['e'])}", x['h'], [['w', x['h'], 'f']], f"{x['h']} {x['p']}")
        for x in withS[:2]:  # 2 hear a sentence
            s = SENT[x['h']][0]; pool = [SENT[y['h']][0][2] for y in LIB if y['h'] in SENT and y['h'] != x['h']]
            wr = [];
            for e in rnd.sample(pool, min(12, len(pool))):
                if e != s[2] and e not in wr: wr.append(e)
                if len(wr) == 3: break
            mc(2, u, 'Listen to the sentence. What does it mean?', s[2], wr, f'{s[0]} — {s[1]}', x['h'], [['s', s[0], 'f']], f'{s[0]} {s[1]}')
        for x in X[3:6]:  # 4 word meaning
            ws = others(x, 'e', 3, [y for y in LIB if y['k'] == x['k']])
            mc(4, u, f'What does this mean?<span class="zh bigc">{x["h"]}</span>', gloss(x['e']), [gloss(y['e']) for y in ws], f"{x['h']} {x['p']}", x['h'])
        for x in withS[2:4] or withS[:1]:  # 5 fill the blank
            s = SENT[x['h']][0]
            if x['h'] not in s[0]: continue
            ws = [y for y in others(x, 'h', 8, byLen.get(len(x['h']))) if y['h'] not in s[0]][:3]
            if len(ws) < 3: continue
            mc(5, u, f'Choose the word for the blank:<span class="zh bigc">{s[0].replace(x["h"], "（　）", 1)}</span>', x['h'], [y['h'] for y in ws], f'{s[0]} — {s[2]}', x['h'])
        for x in X[6:8]:  # 6 pinyin and tones
            tv = tone_variants(x['p'])
            if len(tv) < 3: continue
            mc(6, u, f'Choose the correct pinyin (tones!)<span class="zh bigc">{x["h"]}</span>', x['p'], tv, f"{x['h']} {x['p']} — {gloss(x['e'])}", x['h'], [['w', x['h'], 'f']])
    for u, ds in DL.items():  # 3 dialogues
        for d in ds:
            q = d['q'][0]; R = d['roles']
            au = [['s', zh, R[r][1]] for r, zh, _, _ in d['lines']] + [['s', q[0], 'f']]
            right = q[3][0][0]; wrong = [o[0] for o in q[3][1:]]
            mc(3, int(u), f'Listen to the dialogue, then answer:<span class="zh bigc">{q[0]}</span><span class="tip">{q[2]}</span>', right, wrong,
               ' / '.join(l[1] for l in d['lines']), '', au, ' / '.join(l[1] for l in d['lines']))
    PARTS = [{'n': '听力 · 词语', 'e': 'Listening: hear a word, choose it', 'k': 5}, {'n': '听力 · 句子', 'e': 'Listening: hear a sentence, choose its meaning', 'k': 5},
             {'n': '听力 · 对话', 'e': 'Listening: hear a dialogue, answer the question', 'k': min(4, len(DLG[L]))}, {'n': '阅读 · 词义', 'e': 'Reading: word meaning', 'k': 5},
             {'n': '阅读 · 选词填空', 'e': 'Reading: choose the word for the blank', 'k': 5}, {'n': '拼音 · 声调', 'e': 'Pinyin and tones', 'k': 5}]
    g = GUIDE[L]
    GUIDE_OUT = dict(g, level=L, hw=''.join(WCH.get(L, [])), grammar=[[x[0], x[1], x[2], py(x[2]), x[3]] for x in G], units=nU)
    PYM0 = json.load(open(f'{ROOT}/src/data/data.json', encoding='utf-8')).get('PYM', {})
    PYM = {}
    for x in LIB:
        for c in x['h']:
            if isH(c) and c not in PYM0 and c not in PYM:
                PYM[c] = list(dict.fromkeys(pypinyin.pinyin(c, style=Style.NORMAL, heteronym=True)[0]))
    D = {'PYM': PYM, 'LIB': LIB, 'SENT': SENT, 'NOTES': NOTES, 'TITLES': TITLES, 'DLG': DL,
         'BANK': {'MC': MC, 'PARTS': PARTS, 'INTRO': f'Practice modelled on the HSK {L} exam (HSK 3.0): listening (words, sentences, dialogues), reading (meaning, fill in the blank) and pinyin/tones. The real exam is longer — see the level guide. Audio uses your device voice.'},
         'GUIDE': GUIDE_OUT}
    json.dump(D, open(f'{OUT}/data_H{L}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    STR = {}
    for x in LIB:
        for c in x['h']:
            if isH(c) and c not in have and c not in STR and os.path.exists(HWD + c + '.json'):
                STR[c] = json.load(open(HWD + c + '.json', encoding='utf-8'))
    json.dump(STR, open(f'{OUT}/strokes_H{L}.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    stats.append(f'  strokes_H{L}: {len(STR)} characters, {os.path.getsize(f"{OUT}/strokes_H{L}.json")//1024} KB')
    stats.append(f'HSK{L}: {len(LIB)} words, {nU} units, {len(SENT)} with sentences, {len(MC)} mock questions, {os.path.getsize(f"{OUT}/data_H{L}.json")//1024} KB')
print('\n'.join(stats))
