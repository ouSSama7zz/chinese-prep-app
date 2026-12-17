"""Turn hanzi (+ optional displayed pinyin) into exact syllables for both TTS models."""
import re, unicodedata
from pypinyin import lazy_pinyin, pinyin, Style

TM = {'ā':'a1','á':'a2','ǎ':'a3','à':'a4','ē':'e1','é':'e2','ě':'e3','è':'e4','ī':'i1','í':'i2','ǐ':'i3','ì':'i4',
      'ō':'o1','ó':'o2','ǒ':'o3','ò':'o4','ū':'u1','ú':'u2','ǔ':'u3','ù':'u4','ǖ':'v1','ǘ':'v2','ǚ':'v3','ǜ':'v4','ü':'v0'}
isH = lambda c: '一' <= c <= '鿿'

def plain_marked(p):
    """'xuésheng' -> ('xuesheng', [0,0,2,0,0,0,0,0]) letters + tone at each position"""
    s = ''; t = []
    for ch in p.lower():
        if ch in TM:
            b, n = TM[ch][0], int(TM[ch][1]); s += b; t.append(n)
        elif 'a' <= ch <= 'z':
            s += ch; t.append(0)
    return s, t

def norm(sy):  # pypinyin NORMAL uses 'v' for ü only with v_to_u False -> we use 'v'
    return sy.replace('ü', 'v')

def align(h, p):
    """hanzi clause + displayed pinyin -> list of (syllable, tone) per hanzi; tone 5 = neutral. None on failure."""
    hz = [c for c in h if isH(c)]
    exp = [norm(x) for x in lazy_pinyin(''.join(hz), style=Style.NORMAL, v_to_u=False)]
    alts = [[norm(a) for a in pinyin(c, style=Style.NORMAL, heteronym=True, v_to_u=False)[0]] for c in hz]
    s, t = plain_marked(p.replace('ü', 'v'))
    s2 = s.replace('u:', 'v')
    i = 0; out = []
    for k, c in enumerate(hz):
        cands = [exp[k]] + [a for a in alts[k] if a != exp[k]]
        if c == '儿' and k > 0 and s2[i:i+1] == 'r' and not s2[i:i+2] == 'ri':
            out.append(('r', 0)); i += 1; continue  # erhua written as -r
        hit = None
        for cd in sorted(set(cands), key=lambda x: (x != exp[k], -len(x))):
            cdv = cd
            if s2.startswith(cdv, i): hit = cdv; break
        if not hit: return None
        tone = max(t[i:i+len(hit)]) or 5
        out.append((hit, tone)); i += len(hit)
    return out

NUMC = set('零一二三四五六七八九十两第')
def rules(h):
    """fallback when no pinyin is shown: pypinyin + 一/不 sandhi, underlying 3rd tones kept"""
    hz = ''.join(c for c in h if isH(c))
    py = lazy_pinyin(hz, style=Style.TONE3, neutral_tone_with_five=True, v_to_u=False)
    out = [(re.sub(r'\d', '', x), int(x[-1]) if x[-1].isdigit() else 5) for x in py]
    for k, c in enumerate(hz):
        nxt = out[k+1][1] if k+1 < len(hz) else None
        if c == '不' and nxt is not None:
            out[k] = ('bu', 2 if nxt == 4 else 4)
        if c == '一':
            prev = hz[k-1] if k else ''; nc = hz[k+1] if k+1 < len(hz) else ''
            if nc == '' or prev in NUMC or nc in '零一二三四五六七八九十月号日' or (prev == '期'):
                out[k] = ('yi', 1)
            elif k and k+1 < len(hz) and hz[k-1] == hz[k+1]:
                out[k] = ('yi', 5)
            else:
                out[k] = ('yi', 2 if nxt in (4, 5) else 4)
    return out

def syls(h, p=None):
    if p:
        a = align(h, p)
        if a: return a, 'pinyin'
    return rules(h), 'rules'

# ---------- Baker (matcha) tokens ----------
BT = None
def baker_tokens(sy):
    global BT
    if BT is None: BT = set(l.split()[0] for l in open('/home/claude/tts/matcha-icefall-zh-baker/tokens.txt', encoding='utf8') if l.split())
    out = []
    for s, t in sy:
        if s == 'r':
            out.append('er'); continue
        tok = s + ('' if t == 5 else str(t))
        if tok not in BT:
            tok = s + '1' if s + '1' in BT else tok
        if tok not in BT: return None
        out.append(tok)
    return out

# ---------- Kokoro tokens (bopomofo-like) built from single-char lexicon entries ----------
KM = None
def kok_map():
    global KM
    if KM is not None: return KM
    KM = {}
    for l in open('/home/claude/tts/kokoro-multi-lang-v1_1/lexicon-zh.txt', encoding='utf8'):
        f = l.split()
        if len(f) < 2 or len(f[0]) != 1 or not isH(f[0]): continue
        het = pinyin(f[0], style=Style.TONE3, heteronym=True, v_to_u=False, neutral_tone_with_five=True)[0]
        if len(het) != 1: continue
        sy = re.sub(r'\d', '', het[0]); toks = f[1:]
        if not toks[-1].isdigit(): continue
        body = toks[:-1]
        if 'R' in body: continue
        KM.setdefault(sy, body)
    KM.setdefault('r', ['R'])
    return KM

def kok_tokens(sy):
    km = kok_map(); out = []
    for s, t in sy:
        if s == 'r':
            if not out: return None
            out.insert(len(out) - 1, 'R'); continue   # before last tone digit
        if s not in km: return None
        out += km[s] + [str(t)]
    return out
