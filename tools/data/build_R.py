import json, sys, random, re
sys.path.insert(0, '/home/claude/new')
from read_words import W, TITLES
from read_sent import S as RS
from pypinyin import pinyin, lazy_pinyin, Style
random.seed(7)
L = json.load(open('/home/claude/new/site/data.json')); SS = json.load(open('/home/claude/new/data_S.json'))
SN = {k: [x.replace('点2', '点').replace('|', ' / ') for x in v] for k, v in json.load(open('/tmp/strokenames.json')).items() if v}
HW = '/tmp/hw/node_modules/hanzi-writer-data/'
def nstrokes(c): return len(json.load(open(HW + c + '.json'))['strokes'])

LIB = []; seen = {}
for h, p, e, l, c in W:
    if h in seen: seen[h]['also'].append(l); continue
    w = {'h': h, 'p': p, 'e': e, 'l': l, 'c': c, 'pos': '', 'ic': None, 'also': []}; seen[h] = w; LIB.append(w)
SENT = {}
for w in LIB:
    s = RS.get(w['h']) or L['SENT'].get(w['h']) or SS['SENT'].get(w['h'])
    if s: SENT[w['h']] = [list(x) for x in s]

NOTES = {
 '1': [['6 basic strokes', '横 héng (—) · 竖 shù (|) · 撇 piě (丿) · 捺 nà (㇏) · 点 diǎn (丶) · 提 tí (㇀) — plus 钩 gōu, the hook.'],
       ['7 stroke-order rules', '先横后竖 十 · 先撇后捺 人 · 从上到下 三 · 从左到右 川 · 从外到内 月 · 先里头后封口 日/国 · 先中间后两边 小/水'],
       ['Numbers', '一 二 三 四 五 六 七 八 九 十 · 百 bǎi 100 · 千 qiān 1,000 · 万 wàn 10,000']],
 '2': [['Derived strokes', 'A basic stroke + turns or hooks: 横钩 买 · 横撇 又 · 横折 五 · 横折钩 习 · 横折提 课 · 横折弯 朵 · 横折弯钩 九 · 斜钩 我 · 横斜钩 飞 · 弯钩 子 · 横撇弯钩 那 · 竖钩 水 · 竖提 很 · 竖弯 四 · 竖弯钩 儿 · 竖折 山 · 竖折折钩 马 · 竖折撇 专 · 撇折 么 · 撇点 妈 · 卧钩 心'],
       ['Counting strokes', 'Each turn without lifting the pen is ONE stroke: 口 = 3, 五 = 4, 四 = 5, 好 = 6, 弟 = 7, 虎 = 8, 很 = 9, 课 = 10.']],
 '3': [['象形字 pictographs', 'Characters that started as drawings: 日 sun · 月 moon · 人 person · 子 child · 火 fire · 水 water · 牛 ox · 雨 rain · 女 woman · 心 heart · 瓜 melon · 果 fruit · 车 cart · 鱼 fish.']],
 '4': [['指事字 indicative', 'A picture or line + a pointing mark: 上 / 下 (a mark above / below a line) · 本 (mark at the root of 木) · 末 (mark at the top of 木) · 刃 (dot on the blade of 刀).']],
 '5': [['会意字 associative', 'Two or more parts combine their meanings: 木+木 = 林 woods · 林+木 = 森 forest · 人+木 = 休 rest · 日+月 = 明 bright · 女+子 = 好 good · 手+目 = 看 look.']],
 '6': [['形声字 sound + meaning', 'One part gives the meaning, one gives the sound: 女 + 马(mǎ) = 妈 mā · 口 + 马 = 吗 ma · 马 + 奇(qí) = 骑 qí. Over 80% of characters work this way.'],
       ['Radicals 亻口女氵日', '亻 person (你 他 们 做 休) · 口 mouth (吃 叫 喝 唱) · 女 woman (妈 姐 妹 她 姓) · 氵 water (汉 没 酒 洗 海 游) · 日 sun / time (早 晚 昨 明 时)']],
 '7': [['Radicals 讠月目木雨', '讠 speech (说 读 语 词 请 谢) · 月 moon / time (期 朝 望) · 目 eye (看 睡 眼 眉) · 木 tree / wood (林 床 杯 桌 树 机) · 雨 weather (雪 零 雾 雷)']],
 '8': [['形近字 look-alikes', '人 rén / 入 rù · 休 xiū / 体 tǐ · 字 zì / 学 xué · 高 gāo / 商 shāng · 住 zhù / 往 wǎng · 常 cháng / 堂 táng · 谁 shéi / 准 zhǔn'],
       ['同音字 same sound', '衣服 / 医生 (yī) · 是 / 考试 (shì) · 工作 / 公司 (gōng) · 飞机 / 咖啡 (fēi) · 蓝色 / 篮球 (lán) · 长城 / 常常 (cháng)'],
       ['多音字 two readings', '长 cháng 长城 / zhǎng 长大 · 觉 jiào 睡觉 / jué 觉得 · 好 hǎo / hào 爱好 · 便 biàn 方便 / pián 便宜 · 乐 lè 快乐 / yuè 音乐 · 教 jiāo 教汉语 / jiào 教室']],
 '9': [['From characters to words', 'One character builds many words: 学 学生 数学 · 手 手表 · 菜 生菜 菜单 · 电 电话 电脑 · 色 颜色 白色 红色 · 鞋 运动鞋 · 球 足球 羽毛球 · 肉 鸡肉 · 面 面包 面条儿 · 语 英语 · 现 现在 现金 · 员 服务员 演员']],
}

# ---------- question bank ----------
MC = []
def q(p, l, qhtml, right, wrong, x='', w=None):
    opts = [right] + [o for o in dict.fromkeys(wrong) if o != right][:3]
    random.shuffle(opts)
    MC.append({'p': p, 'l': l, 'q': qhtml, 'o': opts, 'a': opts.index(right), 'x': x, **({'w': w} if w else {})})
ZH = lambda s: f'<span class="zh">{s}</span>'
BIG = lambda s: f'<span class="zh bigc">{s}</span>'
SPY = lambda n: ''.join(lazy_pinyin(n, style=Style.TONE))
SNAME = lambda n: f'{n} {SPY(n)}'
DER = [('横钩','买'),('横撇','又'),('横折','五'),('横折钩','习'),('横折提','课'),('横折弯','朵'),('横折弯钩','九'),('斜钩','我'),('横斜钩','飞'),('弯钩','子'),('横撇弯钩','那'),
       ('竖钩','水'),('竖提','很'),('竖弯','四'),('竖弯钩','儿'),('竖折','山'),('竖折折钩','马'),('竖折撇','专'),('撇折','么'),('撇点','妈'),('卧钩','心'),('横折折撇','及'),('竖折折','鼎')]
names = [d[0] for d in DER]
for n, c in DER:
    q(1, 2, f'Which special stroke is in this character?{BIG(c)}', SNAME(n), [SNAME(x) for x in random.sample([y for y in names if y != n], 3)], f'{c} is the textbook example of {n} ({SPY(n)}).', c if any(w['h'] == c and w['c'] == 'core' for w in LIB) else None)
BASIC = ['横','竖','撇','捺','点','提']
ALLN = sorted(set(n for v in SN.values() for n in v if ' / ' not in n))
pool_chars = [w['h'] for w in LIB if len(w['h']) == 1 and w['c'] == 'core']
ordn = lambda k: '1st 2nd 3rd 4th 5th 6th 7th 8th 9th 10th'.split()[k]
cnt = 0
for c in pool_chars:
    v = SN.get(c)
    if not v: continue
    v = [x.replace('点2', '点') for x in v]
    good = [i for i, x in enumerate(v) if ' / ' not in x and i < 10]
    if not good: continue
    i = random.choice(good); n = v[i]
    wrong = random.sample([x for x in ALLN if x != n and x != '点2'], 3)
    lw = next(w['l'] for w in LIB if w['h'] == c)
    q(1, lw, f'What is the {ordn(i)} stroke of this character?{BIG(c)}', SNAME(n), [SNAME(x) for x in wrong], f'{c}: ' + ' → '.join(v), c); cnt += 1
for c in pool_chars:
    try: n = nstrokes(c)
    except Exception: continue
    lw = next(w['l'] for w in LIB if w['h'] == c)
    q(1, lw, f'How many strokes does this character have?{BIG(c)}', str(n), [str(x) for x in (n - 1, n + 1, n + 2, n - 2) if x > 0], f'{c} has {n} strokes: ' + ' → '.join(SN.get(c) or []), c)
RULES = [('先横后竖','xiān héng hòu shù','horizontal before vertical','十'),('先撇后捺','xiān piě hòu nà','left-falling before right-falling','人'),
         ('从上到下','cóng shàng dào xià','top to bottom','三'),('从左到右','cóng zuǒ dào yòu','left to right','川'),('从外到内','cóng wài dào nèi','outside before inside','月'),
         ('先里头后封口','xiān lǐtou hòu fēngkǒu','inside first, then close the box','日'),('先中间后两边','xiān zhōngjiān hòu liǎngbiān','middle before the two sides','小')]
EX = {'先横后竖':['十','干','王'],'先撇后捺':['人','八','大'],'从上到下':['三','二','六'],'从左到右':['川','你','好'],'从外到内':['月','同','问'],'先里头后封口':['日','国','四'],'先中间后两边':['小','水','山']}
for r, rp, re_, c in RULES:
    for ch in EX[r]:
        q(2, 1, f'Which stroke-order rule do you use first here?{BIG(ch)}', f'{r} {rp}', [f'{a} {b}' for a, b, _, _ in RULES if a != r], f'{r} = {re_} (textbook example {c}).')
    q(2, 1, f'{ZH(r)} <span class="tip">{rp}</span> means…', re_, [x[2] for x in RULES if x[0] != r], f'Example: {c}')
FIRST = [('十','横'),('干','横'),('人','撇'),('八','撇'),('小','竖钩'),('水','竖钩'),('月','撇'),('日','竖'),('四','竖'),('口','竖'),('川','撇'),('三','横')]
for ch, n in FIRST:
    q(2, 1, f'Which stroke do you write first in this character?{BIG(ch)}', SNAME(n), [SNAME(x) for x in ['横','竖','撇','点','竖钩','捺'] if x != n], '', ch if ch in pool_chars else None)
TYPES = {'象形字': ('xiàngxíngzì', 'pictograph (a drawing of the thing)', 3, list('日月人子火水牛雨女心瓜果车鱼')),
         '指事字': ('zhǐshìzì', 'indicative (a picture + a pointing mark)', 4, list('上下本末刃')),
         '会意字': ('huìyìzì', 'associative (parts combine meanings)', 5, list('林森休明好看步奔')),
         '形声字': ('xíngshēngzì', 'sound + meaning (one part hints the sound)', 6, list('妈吗骑姑晚唱洗海语桃期词'))}
tn = list(TYPES)
for t, (tp, te, l, cs) in TYPES.items():
    for c in cs:
        q(3, l, f'What kind of character is this?{BIG(c)}', f'{t} {tp}', [f'{a} {TYPES[a][0]}' for a in tn if a != t], f'{t} = {te}.', c if c in pool_chars else None)
    q(3, l, f'{ZH(t)} <span class="tip">{tp}</span> means…', te, [TYPES[a][1] for a in tn if a != t])
COMB = [('木 + 木','林','woods'),('林 + 木','森','forest'),('人 + 木','休','rest'),('日 + 月','明','bright'),('女 + 子','好','good'),('手 + 目','看','look'),('女 + 马 (sound mǎ)','妈','mom'),('口 + 马 (sound mǎ)','吗','question particle'),('马 + 奇 (sound qí)','骑','to ride')]
for parts, c, e in COMB:
    q(3, 5 if '+' in parts and 'sound' not in parts else 6, f'{ZH(parts)} = ?', c, [x[1] for x in COMB if x[1] != c], f'{parts} = {c} ({e}).', c)
RAD = {'亻': ('person', 6, '你他们做休体作信'), '口': ('mouth', 6, '吃叫哪吧呢吗喝唱'), '女': ('woman', 6, '妈妹姐她姓姑婚'), '氵': ('water', 6, '汉没漂酒油汁洗海游'),
       '日': ('sun / time', 6, '早晚昨时景星'), '讠': ('speech, words', 7, '读课谢语谁请说词'), '目': ('eye', 7, '看睡眼眉盲'), '木': ('tree, wood', 7, '林床杯桌楼树梯桃机'), '雨': ('rain, weather', 7, '零雪雾雷')}
rk = list(RAD)
for r, (m, l, cs) in RAD.items():
    for c in cs:
        q(4, l, f'Which radical (部首) does this character have?{BIG(c)}', r, random.sample([x for x in rk if x != r], 3), f'{r} = {m}.', c if c in pool_chars else None)
    q(4, l, f'Characters with {BIG(r)} are usually about…', m, [RAD[x][0] for x in rk if x != r])
# pinyin / meaning
core = [w for w in LIB if w['c'] == 'core']
def pyd(p):
    p0 = p
    import unicodedata
    base = unicodedata.normalize('NFD', p)
    marks = ['̄', '́', '̌', '̀']
    out = set()
    for m in marks:
        t = re.sub('[̄́̌̀]', m, base, count=1)
        out.add(unicodedata.normalize('NFC', t))
    out.discard(p0)
    return list(out)
for w in core:
    if len(w['h']) <= 2:
        d = pyd(w['p'])
        if len(d) >= 3: q(5, w['l'], f'Choose the pinyin of {BIG(w["h"])}', w['p'], random.sample(d, 3), f'{w["h"]} {w["p"]} — {w["e"]}', w['h'])
    same = [x['e'] for x in core if x['h'] != w['h'] and x['e'] != w['e']]
    q(5, w['l'], f'What does this mean?{BIG(w["h"])}', w['e'], random.sample(same, 3), f'{w["h"]} {w["p"]}', w['h'])
# look-alike / homophone / polyphone (L8)
FILL = [('我的名___叫李明。','字',['学','子','宇'],'名字 míngzi = name'),('我在中国___习汉语。','学',['字','觉','李'],'学习 xuéxí = study'),('今天我很___兴。','高',['商','亮','京'],'高兴 gāoxìng = happy'),
        ('我去___店买东西。','商',['高','亮','京'],'商店 shāngdiàn = shop'),('你___在哪儿？','住',['往','注','主'],'住 zhù = live'),('一直___前走。','往',['住','注','主'],'往 wǎng = towards'),
        ('我累了，想___息一下。','休',['体','本','你'],'休息 xiūxi = rest'),('祝你身___健康！','体',['休','本','你'],'身体 shēntǐ = body, health'),('我非___喜欢中国。','常',['堂','党','赏'],'非常 fēicháng = very'),
        ('我们去食___吃饭。','堂',['常','党','赏'],'食堂 shítáng = canteen'),('你___备好了吗？','准',['谁','难','维'],'准备 zhǔnbèi = prepare'),('他是___？','谁',['准','难','维'],'谁 shéi = who'),
        ('请进___教室。','入',['人','八','大'],'进入 jìnrù = enter'),('我爸爸是医___。','生',['星','升','声'],'医生 yīshēng = doctor'),
        ('她是___生。','医',['衣','依','一'],'医生 yīshēng — 医 = medicine (同音: 衣 clothes)'),('这件___服很漂亮。','衣',['医','依','一'],'衣服 yīfu — 衣 = clothes (同音: 医)'),
        ('明天有考___。','试',['是','事','市'],'考试 kǎoshì (同音: 是)'),('他___我的老师。','是',['试','事','市'],'是 shì = to be (同音: 试)'),
        ('我爸爸在___司工作。','公',['工','功','共'],'公司 gōngsī (同音: 工)'),('你在哪儿___作？','工',['公','功','共'],'工作 gōngzuò (同音: 公)'),
        ('我坐___机去北京。','飞',['啡','非','菲'],'飞机 fēijī (同音: 啡)'),('我想喝咖___。','啡',['飞','非','菲'],'咖啡 kāfēi (同音: 飞)'),
        ('天是___色的。','蓝',['篮','兰','栏'],'蓝色 lánsè (同音: 篮)'),('我们去打___球。','篮',['蓝','兰','栏'],'篮球 lánqiú (同音: 蓝)'),
        ('我想去___城。','长',['常','场','厂'],'长城 Chángchéng (同音: 常)'),('我___常去图书馆。','常',['长','场','厂'],'常常 chángcháng (同音: 长)')]
for s, a, wr, x in FILL:
    q(6, 8, f'Choose the right character: {ZH(s)}', a, wr, x, a if a in [w['h'] for w in LIB] else None)
POLY = [('长','长城','cháng',['zhǎng','chǎng','zhàng']),('长','长大','zhǎng',['cháng','chāng','zhàng']),('觉','睡觉','jiào',['jué','jiāo','jiǎo']),('觉','觉得','jué',['jiào','juě','jiāo']),
        ('好','好人','hǎo',['hào','hāo','háo']),('好','爱好','hào',['hǎo','hāo','háo']),('便','方便','biàn',['pián','piàn','biān']),('便','便宜','pián',['biàn','piān','bián']),
        ('乐','快乐','lè',['yuè','lē','yuē']),('乐','音乐','yuè',['lè','yuē','lé']),('教','教汉语','jiāo',['jiào','jiǎo','qiāo']),('教','教室','jiào',['jiāo','jiǎo','qiào'])]
for c, wd, r, wr in POLY:
    q(6, 8, f'How do you read {ZH(c)} in this word?{BIG(wd)}', r, wr, f'多音字 {c}: see Lesson 8.', wd if wd in [w['h'] for w in LIB] else None)
# word building (L9)
WB = [('___表','手','wristwatch',['电','菜','面']),('___脑','电','computer',['手','面','学']),('___话','电','telephone',['手','说','面']),('生___','菜','lettuce',['手','面','学']),
      ('___单','菜','menu',['手','面','电']),('颜___','色','colour',['面','语','员']),('运动___','鞋','sneakers',['球','肉','面']),('足___','球','football',['鞋','肉','面']),
      ('鸡___','肉','chicken (meat)',['球','面','菜']),('___包','面','bread',['肉','手','学']),('英___','语','English',['员','色','现']),('___在','现','now',['语','员','电']),
      ('服务___','员','waiter',['语','现','色']),('数___','学','maths',['字','手','面']),('演___','员','actor',['语','现','色']),('___金','现','cash',['语','员','电'])]
for pat, a, e, wr in WB:
    q(7, 9, f'Complete the word: {ZH(pat)} <span class="tip">({e})</span>', a, wr, pat.replace('___', a) + f' = {e}', a)
for w in [w for w in core if w['l'] == 9 and len(w['h']) > 1]:
    q(7, 9, f'What does this mean?{BIG(w["h"])}', w['e'], random.sample([x['e'] for x in core if x['l'] == 9 and x['h'] != w['h']], 3), f'{w["h"]} {w["p"]}', w['h'])
PARTS = [{'n': '笔画', 'e': 'Strokes: names, order and counts', 'k': 5}, {'n': '笔顺', 'e': 'Stroke-order rules', 'k': 4},
         {'n': '造字法', 'e': 'How characters are made (4 types)', 'k': 5}, {'n': '部首', 'e': 'Radicals and their meaning', 'k': 5},
         {'n': '字音字义', 'e': 'Pinyin and meaning', 'k': 6}, {'n': '形近·同音·多音', 'e': 'Look-alike, same-sound and two-reading characters', 'k': 6},
         {'n': '组词', 'e': 'Build words from characters', 'k': 5}]
from collections import Counter
print('bank', len(MC), Counter(x['p'] for x in MC))
BANK = {'MC': MC, 'PARTS': PARTS, 'INTRO': 'Questions are modelled on the exercises in your 乐读 slides (no official exam format was given). Practice mode shows the answer and an explanation after each question; the full mock gives results at the end.'}
D = {'LIB': LIB, 'SENT': SENT, 'NOTES': NOTES, 'TITLES': {str(k): v for k, v in TITLES.items()}, 'BANK': BANK}
json.dump(D, open('/home/claude/new/data_R.json', 'w'), ensure_ascii=False, separators=(',', ':'))
jw = {w['h']: w['p'] for w in LIB}; js = {h: p for v in SENT.values() for h, p, e in v}
json.dump({'w': jw, 's': js}, open('/home/claude/tts/jobs_R_all.json', 'w'), ensure_ascii=False)
print('words', len(LIB), 'sent', len(js), 'no-sent core', [w['h'] for w in LIB if w['c'] == 'core' and w['h'] not in SENT])
