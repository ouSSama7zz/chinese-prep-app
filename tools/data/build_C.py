import json, sys, random, re, unicodedata
sys.path.insert(0, '/home/claude/new'); sys.path.insert(0, '/home/claude/tts')
from comp_words import W, TITLES
from comp_sent import S as CS
from comp_dlg import parse
from autopy import to_pinyin
import pron
random.seed(21)
L = json.load(open('/home/claude/new/site/data.json')); SS = json.load(open('/home/claude/new/data_S.json')); RR = json.load(open('/home/claude/new/data_R.json'))
LIB = []; seen = {}
for h, p, e, l, c in W:
    if h in seen: seen[h]['also'].append(l); seen[h]['e'] += ' / ' + e; continue
    w = {'h': h, 'p': p, 'e': e, 'l': l, 'c': c, 'pos': '', 'ic': None, 'also': []}; seen[h] = w; LIB.append(w)
SENT = {}; bad = []
for w in LIB:
    h = w['h']
    if h in CS: SENT[h] = [[x[0], to_pinyin(x[0]), x[1]] for x in CS[h]]
    else:
        s = L['SENT'].get(h) or SS['SENT'].get(h) or RR['SENT'].get(h)
        if s: SENT[h] = [list(x) for x in s]
for v in SENT.values():
    for h, p, e in v:
        if not pron.align(h, p): bad.append((h, p))
print('no sentences', [w['h'] for w in LIB if w['h'] not in SENT], 'align bad', bad[:10])
DL = parse(); DLG = {}
for l, ds in DL.items():
    out = []
    for d in ds:
        lines = [[sp, h, to_pinyin(h, names=[r[0] for r in d['roles'].values()]), e] for sp, h, e in d['lines']]
        q = [[qh, to_pinyin(qh), qe, [[o, to_pinyin(o)] for o in opts]] for qh, qe, opts in d['q']]
        out.append({'t': d['t'], 'src': d['src'], 'roles': d['roles'], 'lines': lines, 'q': q})
    DLG[str(l)] = out
NOTES = {
 '1': [['Greetings', '你好 / 您好 (polite) / 你们好 (plural). Reply with the same words.'], ['Third-tone change', '你好 nǐ hǎo is said ní hǎo: two 3rd tones → the first becomes 2nd.']],
 '2': [['Thanks and goodbye', '谢谢 — 不客气 / 不谢. 再见 = goodbye.'], ['不 tone change', '不 bù becomes bú before a 4th tone: 不客气 bú kèqi, 不是 bú shì.']],
 '3': [['是 sentences', 'A 是 B: 我是学生. Negative: 不是.'], ['吗 questions', 'Add 吗 to make a yes/no question: 你是老师吗？'], ['叫 + name', '你叫什么名字？— 我叫李月。']],
 '4': [['的 = \'s', '我的老师, 他的朋友. With close family/friends 的 can drop: 我妈妈.'], ['哪国人', 'Which country: 你是哪国人？— 我是美国人。'], ['呢', '你呢？ = and you?']],
 '5': [['几 vs 多', '几 for small numbers (<10): 几口人, 几岁. 多大 = how old (adults).'], ['了 (change)', '她今年四岁了 = she is four now.'], ['Family measure word', '我家有三口人 (口 for family members).']],
 '6': [['会 + verb', 'Can (learned skill): 我会说汉语. Negative: 不会.'], ['怎么 + verb', 'How to: 这个字怎么读/写？'], ['Adjective sentences', '中国菜很好吃 — use 很, no 是.']],
 '7': [['Dates', 'Big → small: 二〇二六年十二月二十九号 星期二.'], ['星期几', '星期一 … 星期六, 星期天/星期日.'], ['Purpose', '去 + place + do: 我去学校看书。']],
 '8': [['想 + verb', 'Would like to: 我想喝茶.'], ['Money', '多少钱？— 二十八块 (块 = yuan). 一共 = altogether.'], ['这/那 + 个 + noun', '这个杯子, 那个杯子 (measure word needed).']],
 '9': [['在 + place', '小猫在那儿. 在哪儿？ = where?'], ['在 + place + verb', '我在医院工作.'], ['哪儿 nǎr vs 那儿 nàr', 'Question = 3rd tone; answer = 4th tone.']],
 '10': [['Place + 有 + thing', '桌子上有一本书. Negative: 没有.'], ['能 + verb', 'May / can: 我能坐这儿吗？'], ['前面 / 后面', '前面那个人, 后面那个人.']],
 '11': [['Time', '十点十分, 两点 (not 二点), 半 = half.'], ['Time before verb', '我星期一去北京 — time comes before the verb.'], ['什么时候', 'When: 你什么时候回家？']],
 '12': [['怎么样', 'How is …? 天气怎么样？身体怎么样？'], ['太…了', '太热了! = too hot!'], ['会 (likely)', '明天会下雨吗？ — 会 also means "will (probably)".']],
 '13': [['在 + verb + 呢', 'Action in progress: 我在看书呢.'], ['给 + person + verb', '我给她打电话.'], ['吧', 'Suggestion: 你下午打吧.']],
 '14': [['了 (completed)', '我买了一点儿苹果. Question: …了吗？Negative: 没 + verb (no 了).'], ['……后', '四十分钟后回来 = back in 40 minutes.'], ['都', '这些都是她的东西 — 都 before the verb.']],
 '15': [['是……的', 'Stress how/when/where a past action happened: 我是坐飞机来的。我们是在学校认识的。'], ['Year reading', 'Read digit by digit: 二〇一一年 èr líng yī yī nián.']],
 '16': [['要 (want / will)', '我要去北京旅游.'], ['最', 'Most: 九月去北京最好.'], ['一起', 'Together: 我们一起去吧.']],
 '17': [['每…都…', '我每天早上都跑步.'], ['多 + adjective?', '他多高？你多大？'], ['几 (some)', '二十多岁, 一米八几 = 1.8-something.']],
 '18': [['的 + noun omitted', '左边那个红色的是我的 (的 = the one).'], ['一下', 'Do briefly: 我看一下.'], ['真', 'Really: 真漂亮!']],
 '19': [['是……的 (who did it)', '这本书是我写的。这个工作是他帮我介绍的。'], ['已经…了', '我已经踢了十年了.'], ['……的时候', '我十一岁的时候.']],
 '20': [['就', 'Just, simply: 就买这件吧.'], ['还', 'Fairly (还可以) / still / also.'], ['有点儿 + adj.', 'A bit (negative feeling): 有点儿大.']],
 '21': [['因为…所以…', 'Because … so …: 因为下雨，所以没去.'], ['怎么 = why', '你怎么不吃了？ (surprise)'], ['来 + amount', '来一点儿面条吧 = I\'ll have …']],
 '22': [['离', 'A 离 B 远/近: 我家离公司很远.'], ['还 + verb + 呢', 'Still: 他还在学习呢.'], ['Time duration', '一个多小时 = over an hour.']],
 '23': [['让', 'Let / ask someone to: 让我想想.'], ['Verb doubling', '想想, 看看, 等等 = do it a little.'], ['再', 'Then / again (future): 想想再告诉你.']],
 '24': [['Result complements', '听懂, 做完, 打错 — verb + result.'], ['从…开始', '从下个星期一开始.'], ['第一', 'Ordinal: 第一次 = the first time.']],
 '25': [['别 / 不要', 'Don\'t: 别找了，不要看电视了.'], ['正在…呢', 'Right now: 我正在准备呢.'], ['…在桌子上呢', '呢 at the end confirms the state.']],
 '26': [['比', 'A 比 B + adj (+ amount): 他比我大三岁. Never use 很 with 比.'], ['一些 / 一点儿', '比昨天便宜一些.'], ['可能', 'Maybe: 明天可能下雨.']],
 '27': [['Verb + 得 + comment', '你穿得太少了. With an object: 做饭做得很好.'], ['Temperature', '零下十度 = minus ten degrees.']],
 '28': [['Verb + 着', 'Ongoing state: 门开着呢, 手里拿着铅笔.'], ['Directions', '一直往前走, 往右/左走, 路口.']],
 '29': [['Verb + 过', 'Experience: 我去过中国. Negative: 没 + verb + 过.'], ['虽然…但是…', 'Although … (but) …'], ['次', 'Times: 去过好几次.']],
 '30': [['要…了 / 就要…了', 'About to happen: 新年就要到了.'], ['更', 'Even more: 你们的汉语会更好.']],
}
# ---------- HSK-style question bank ----------
MC = []
def q(p, l, qhtml, right, wrong, x='', w=None, au=None, tx=None):
    wrong = [o for o in dict.fromkeys(wrong) if o != right][:3]
    if len(wrong) < 2: return
    opts = [right] + wrong; random.shuffle(opts)
    it = {'p': p, 'l': l, 'q': qhtml, 'o': opts, 'a': opts.index(right), 'x': x}
    if w: it['w'] = w
    if au: it['au'] = au
    if tx: it['tx'] = tx
    MC.append(it)
ZH = lambda s: f'<span class="zh">{s}</span>'; BIG = lambda s: f'<span class="zh bigc">{s}</span>'
book = lambda l: 1 if l <= 15 else 2
core = LIB
def same_book(w, n=3, key='h', pool=None):
    P = [x for x in (pool or core) if book(x['l']) == book(w['l']) and x['h'] != w['h'] and x['e'] != w['e']]
    near = [x for x in P if abs(x['l'] - w['l']) <= 3] or P
    return [x[key] for x in random.sample(near, min(n + 2, len(near)))]
for w in core:
    q(1, w['l'], 'Listen and choose the word you hear.', w['h'], same_book(w), f'{w["h"]} {w["p"]} — {w["e"]}', w['h'], [['w', w['h'], 'f']], f'{w["h"]} {w["p"]}')
    q(4, w['l'], f'What does this mean?{BIG(w["h"])}', w['e'], same_book(w, key='e'), f'{w["h"]} {w["p"]}', w['h'])
    import unicodedata as U
    base = U.normalize('NFD', w['p']); alt = set()
    for m in ['̄', '́', '̌', '̀']:
        alt.add(U.normalize('NFC', re.sub('[̄́̌̀]', m, base, count=1)))
    alt.discard(w['p'])
    if len(alt) >= 3: q(7, w['l'], f'Choose the correct pinyin (tones!){BIG(w["h"])}', w['p'], random.sample(sorted(alt), 3), f'{w["h"]} {w["p"]} — {w["e"]}', w['h'], [['w', w['h'], 'f']])
# sentences: listening meaning + fill the blank
for w in core:
    for h, p, e in SENT.get(w['h'], [])[:2]:
        others = [x[2] for v in random.sample(list(SENT.values()), 8) for x in v[:1] if x[2] != e]
        q(2, w['l'], 'Listen to the sentence. What does it mean?', e, others, f'{h} — {p}', w['h'], [['s', h, 'f']], f'{h} {p}')
        if w['h'] in h and len(h) - len(w['h']) >= 3:
            blank = h.replace(w['h'], '（　）', 1)
            q(5, w['l'], f'Choose the word for the blank:{BIG(blank)}', w['h'], same_book(w), f'{h} — {e}', w['h'])
# dialogues: listening comprehension + choose the reply
ALLB = []
for l, ds in DLG.items():
    for d in ds:
        for a, b in zip(d['lines'], d['lines'][1:]):
            if a[0] != b[0] and a[1].endswith('？'): ALLB.append((int(l), a, b))
for l, ds in DLG.items():
    for d in ds:
        au = [['s', x[1], d['roles'][x[0]][1]] for x in d['lines']]
        tx = ' / '.join(x[1] for x in d['lines'])
        for qq in d['q']:
            right = qq[3][0][0]; wrong = [o[0] for o in qq[3][1:]]
            q(3, int(l), f'Listen to the dialogue, then answer:{BIG(qq[0])}<span class="tip">{qq[2]}</span>', right, wrong, tx, None, au + [['s', qq[0], 'f']], tx)
for l, a, b in ALLB:
    others = [x[2][1] for x in random.sample(ALLB, 8) if x[2][1] != b[1] and x[1][1] != a[1]]
    q(6, l, f'Choose the best reply:{BIG(a[1])}', b[1], others, f'{a[1]} — {b[1]} ({b[3]})')
PARTS = [{'n': '听力 · 词语', 'e': 'Listening: hear a word, choose it', 'k': 5}, {'n': '听力 · 句子', 'e': 'Listening: hear a sentence, choose its meaning', 'k': 5},
         {'n': '听力 · 对话', 'e': 'Listening: hear a dialogue, answer the question', 'k': 5}, {'n': '阅读 · 词义', 'e': 'Reading: word meaning', 'k': 5},
         {'n': '阅读 · 选词填空', 'e': 'Reading: choose the word for the blank', 'k': 5}, {'n': '阅读 · 问答', 'e': 'Reading: choose the best reply', 'k': 5},
         {'n': '拼音 · 声调', 'e': 'Pinyin and tones', 'k': 5}]
from collections import Counter
print('bank', len(MC), sorted(Counter(x['p'] for x in MC).items()))
BANK = {'MC': MC, 'PARTS': PARTS, 'INTRO': 'Modelled on the HSK 1–2 exam: listening (words, sentences, dialogues), reading (meaning, fill in the blank, replies) and pinyin/tones. Listening items play the audio automatically — the text appears only after you answer.'}
D = {'LIB': LIB, 'SENT': SENT, 'NOTES': NOTES, 'TITLES': {str(k): v for k, v in TITLES.items()}, 'BANK': BANK, 'DLG': DLG}
json.dump(D, open('/home/claude/new/data_C.json', 'w'), ensure_ascii=False, separators=(',', ':'))
# audio jobs
I = L['IDX']; J = {'f': {'w': {}, 's': {}}, 'm': {'w': {}, 's': {}}}
for w in LIB:
    if w['h'] not in I['w']['f']: J['f']['w'][w['h']] = w['p']
    if w['h'] not in I['w']['m']: J['m']['w'][w['h']] = w['p']
for v in SENT.values():
    for h, p, e in v:
        if h not in I['s']['f']: J['f']['s'][h] = p
for ds in DLG.values():
    for d in ds:
        for sp, h, p, e in d['lines']:
            vv = d['roles'][sp][1]
            if h not in I['s'][vv]: J[vv]['s'][h] = p
        for qq in d['q']:
            if qq[0] not in I['s']['f']: J['f']['s'][qq[0]] = qq[1]
for v in 'fm':
    json.dump(J[v], open(f'/home/claude/tts/jobs_C_{v}.json', 'w'), ensure_ascii=False)
    print(v, 'new words', len(J[v]['w']), 'new sentences', len(J[v]['s']))
print('dialogues', sum(len(x) for x in DLG.values()), 'words', len(LIB))
