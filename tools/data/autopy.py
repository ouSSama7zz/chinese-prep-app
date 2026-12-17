import re, sys, unicodedata
sys.path.insert(0, '/home/claude/tts')
import jieba
from pypinyin import pinyin, Style, load_phrases_dict
jieba.setLogLevel(60)
import json as _json, os as _os
VOCAB = set()
for _f in ('data.json', 'data_S.json', 'data_R.json', 'data_C.json'):
    for _p in ('/home/claude/new/site/' + _f, '/home/claude/new/' + _f):
        if _os.path.exists(_p):
            try: VOCAB |= {w['h'] for w in _json.load(open(_p))['LIB']}
            except Exception: pass
            break
for _w in VOCAB:
    if len(_w) > 1: jieba.add_word(_w, 2000)
NUMC = set('零一二三四五六七八九十百千万两几')
def _split(w):
    if len(w) > 1 and w[-1] in '人' and w[:-1] in ('中国', '美国', '英国', '法国', '日本', '韩国', '摩洛哥', '北京', '外国'):
        return [w[:-1], w[-1]]
    if len(w) > 1 and w[-1] in '岁块点口个本次天年号月分' and all(c in NUMC for c in w[:-1]) and w not in VOCAB:
        return [w[:-1], w[-1]]
    if len(w) > 1 and w not in VOCAB and w[0] in '很我你他她也都不在' and (w[1:] in VOCAB or len(w[1:]) == 1):
        return [w[0]] + _split(w[1:])
    return [w]
MARK = {'a': 'āáǎà', 'e': 'ēéěè', 'i': 'īíǐì', 'o': 'ōóǒò', 'u': 'ūúǔù', 'v': 'ǖǘǚǜ'}
FIX = {'谁': 'shei2', '东西': 'dong1 xi5', '先生': 'xian1 sheng5', '认识': 'ren4 shi5', '朋友': 'peng2 you5', '衣服': 'yi1 fu5', '漂亮': 'piao4 liang5',
       '喜欢': 'xi3 huan5', '时候': 'shi2 hou5', '名字': 'ming2 zi5', '学生': 'xue2 sheng5', '休息': 'xiu1 xi5', '知道': 'zhi1 dao5', '告诉': 'gao4 su5',
       '事情': 'shi4 qing5', '意思': 'yi4 si5', '丈夫': 'zhang4 fu5', '妻子': 'qi1 zi5', '眼睛': 'yan3 jing5', '便宜': 'pian2 yi5', '觉得': 'jue2 de5',
       '回来': 'hui2 lai5', '东边': 'dong1 bian5', '左边': 'zuo3 bian5', '右边': 'you4 bian5', '外边': 'wai4 bian5', '旁边': 'pang2 bian1', '早上': 'zao3 shang5',
       '晚上': 'wan3 shang5', '哥哥': 'ge1 ge5', '弟弟': 'di4 di5', '姐姐': 'jie3 jie5', '妹妹': 'mei4 mei5', '爸爸': 'ba4 ba5', '妈妈': 'ma1 ma5', '儿子': 'er2 zi5',
       '桌子': 'zhuo1 zi5', '椅子': 'yi3 zi5', '杯子': 'bei1 zi5', '孩子': 'hai2 zi5', '怎么': 'zen3 me5', '什么': 'shen2 me5', '多少': 'duo1 shao5', '对不起': 'dui4 bu5 qi3',
       '没关系': 'mei2 guan1 xi5', '谢谢': 'xie4 xie5', '不客气': 'bu2 ke4 qi5', '客气': 'ke4 qi5', '这儿': 'zher4', '那儿': 'nar4', '哪儿': 'nar3', '一点儿': 'yi4 dianr3',
       '玩儿': 'wanr2', '前边': 'qian2 bian5', '后边': 'hou4 bian5', '西边': 'xi1 bian5', '南边': 'nan2 bian5', '北边': 'bei3 bian5', '里边': 'li3 bian5', '上边': 'shang4 bian5', '下边': 'xia4 bian5', '地方': 'di4 fang5', '奶奶': 'nai3 nai5', '月亮': 'yue4 liang5', '出来': 'chu1 lai5', '出去': 'chu1 qu5', '聪明': 'cong1 ming5', '星星': 'xing1 xing5', '还是': 'hai2 shi5', '回去': 'hui2 qu5', '进来': 'jin4 lai5', '进去': 'jin4 qu5', '起来': 'qi3 lai5', '路上': 'lu4 shang5', '晚上': 'wan3 shang5', '早上': 'zao3 shang5', '家里': 'jia1 li5', '天上': 'tian1 shang5', '山上': 'shan1 shang5', '身上': 'shen1 shang5', '头发': 'tou2 fa5', '生日': 'sheng1 ri4', '关系': 'guan1 xi5', '豆腐': 'dou4 fu5', '哦': 'o4', '睡觉': 'shui4 jiao4', '一下': 'yi2 xia4', '一共': 'yi2 gong4', '一起': 'yi4 qi3', '一样': 'yi2 yang4', '留学生': 'liu2 xue2 sheng1', '大学生': 'da4 xue2 sheng1', '那边': 'na4 bian5', '这边': 'zhe4 bian5', '时间': 'shi2 jian1', '舒服': 'shu1 fu5', '打算': 'da3 suan5', '明白': 'ming2 bai5', '下面': 'xia4 mian4', '后面': 'hou4 mian4', '前面': 'qian2 mian4', '个子': 'ge4 zi5', '日子': 'ri4 zi5', '房子': 'fang2 zi5', '饺子': 'jiao3 zi5', '包子': 'bao1 zi5', '橘子': 'ju2 zi5', '鞋子': 'xie2 zi5', '一会儿': 'yi2 huir4', '长': None, '还': None, '得': None, '觉': None}
def syl_pinyin(text):
    """list of (hanzi_word, [toned syllables like 'ni3'])"""
    out = []
    for w in [x for y in jieba.cut(text, HMM=False) for x in _split(y)]:
        if not any('一' <= c <= '鿿' for c in w):
            out.append((w, None)); continue
        if FIX.get(w):
            out.append((w, FIX[w].split())); continue
        py = [x[0] for x in pinyin(w, style=Style.TONE3, neutral_tone_with_five=True)]
        out.append((w, py))
    # dictionary fixes inside longer words, and neutral 个
    for i, (w, p) in enumerate(out):
        if not p or len(p) != sum(1 for c in w if '\u4e00' <= c <= '\u9fff'): continue
        hz = [c for c in w if '\u4e00' <= c <= '\u9fff']; ws = ''.join(hz)
        for key, val in sorted(FIX.items(), key=lambda kv: len(kv[0])):
            if not val or len(key) < 2: continue
            st = ws.find(key)
            while st >= 0:
                vv = val.split()
                if len(vv) == len(key): p[st:st + len(key)] = vv
                st = ws.find(key, st + 1)
        for j, c in enumerate(hz):
            if c == '个' and p[j].startswith('ge') and ws != '个子': p[j] = 'ge5'
            if c == '得' and p[j].startswith('de') and ws not in ('得到',): p[j] = 'de5'
    for i, (w, p) in enumerate(out):
        if p and w in ('上', '里') and i and out[i - 1][1]:
            p[0] = 'shang5' if w == '上' else 'li5'
    # 一 / 不 sandhi across the whole sentence
    flat = [(i, j) for i, (w, p) in enumerate(out) if p for j in range(len(p))]
    chars = []
    for i, (w, p) in enumerate(out):
        if p:
            hz = [c for c in w if '一' <= c <= '鿿']
            if len(hz) != len(p):  # erhua merged
                hz = hz[:len(p)]
            chars += [(c, i, j) for j, c in enumerate(hz)]
    for k, (c, i, j) in enumerate(chars):
        nxt = None
        if k + 1 < len(chars):
            ni, nj = chars[k + 1][1], chars[k + 1][2]; nxt = out[ni][1][nj]
        tone_next = int(nxt[-1]) if nxt and nxt[-1].isdigit() else None
        prev = chars[k - 1][0] if k else ''; nc = chars[k + 1][0] if k + 1 < len(chars) else ''
        if c == '不' and out[i][1][j] in ('bu4', 'bu2') and tone_next:
            out[i][1][j] = 'bu2' if tone_next == 4 else 'bu4'
        if c == '一' and out[i][1][j].startswith('yi'):
            if not nc or (prev and prev in '第零一二三四五六七八九十') or nc in '零一二三四五六七八九十月号日点' or prev == '期':
                out[i][1][j] = 'yi1'
            elif k and nc and prev == nc and prev:
                out[i][1][j] = 'yi5'
            elif tone_next:
                out[i][1][j] = 'yi2' if tone_next in (4, 5) else 'yi4'
    return out
def mark(s):
    m = re.match(r'([a-z]+?)(r?)([1-5])$', s)
    if not m: return s
    base, r, t = m.group(1), m.group(2), int(m.group(3))
    base = base.replace('v', 'ü')
    if t == 5: return base + r
    b2 = base.replace('ü', 'v')
    for ch in ('a', 'e'):
        if ch in b2: idx = b2.index(ch); break
    else:
        idx = b2.index('ou') if 'ou' in b2 else max(i for i, c in enumerate(b2) if c in 'iouv')
    c = b2[idx]; res = list(base); res[idx] = MARK[c][t - 1]
    return ''.join(res) + r
def to_pinyin(text, names=()):
    parts = []
    for w, p in syl_pinyin(text):
        if p is None:
            parts.append(('p', w))
        else:
            s = ''
            for k, x in enumerate(p):
                y = mark(x)
                if k and y[0] in 'aeoāáǎàēéěèōóǒò': s += "'"
                s += y
            if w in names or w in ('中国', '北京', '美国', '英国', '法国', '日本', '韩国', '非洲', '摩洛哥', '南昌', '丹吉尔', '汉语', '汉字', '英国', '法国', '日本', '上海', '大卫', '王方', '李月', '张欢', '谢朋', '杨笑笑', '小王', '小李', '小张'):
                s = s[0].upper() + s[1:]
            parts.append(('w', s))
    out = ''; prev = None
    for t, x in parts:
        x = x.replace('，', ',').replace('。', '.').replace('？', '?').replace('！', '!').replace('：', ':').replace('、', ',').replace('“', '“').replace('”', '”').replace('；', ';')
        if t == 'w':
            if prev == 'w' or (prev == 'p' and out and out[-1] in ',.?!:;”'): out += ' '
            out += x
        else:
            out += x.strip() if x.strip() else ''
        prev = t
    out = out.strip()
    out = re.sub(r'([.!?] )([a-zāáǎàēéěèīíǐìōóǒòūúǔù])', lambda m: m.group(1) + m.group(2).upper(), out)
    return out[0].upper() + out[1:] if out else out
if __name__ == '__main__':
    for s in ['我是坐飞机来的。', '你看见张先生了吗？', '我们一起去吧，不太远。', '他比我大三岁。', '这件衣服一百块，不贵。', '星期一我去学校。', '你想想再告诉我。']:
        print(s, '→', to_pinyin(s))
