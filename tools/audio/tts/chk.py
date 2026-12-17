import re,json,sys
sys.path.insert(0,'/home/claude/hw'); from sent import S
from pypinyin import lazy_pinyin,Style
lex={}
for l in open('kokoro-multi-lang-v1_1/lexicon-zh.txt',encoding='utf8'):
    p=l.split()
    if p and p[0] not in lex: lex[p[0]]=[int(x) for x in p[1:] if x.isdigit()]
extra={}
try:
    for l in open('extra.txt',encoding='utf8'):
        p=l.split();extra[p[0]]=[int(x) for x in p[1:] if x.isdigit()]
except FileNotFoundError: pass
L={**lex,**extra}; ML=max(len(k) for k in L)
def model_tones(s):
    out=[];i=0
    while i<len(s):
        for n in range(min(ML,len(s)-i),0,-1):
            if s[i:i+n] in L and len(L[s[i:i+n]])==n: out+=L[s[i:i+n]]; i+=n; break
        else: out.append(None); i+=1
    return out
def ref(s,py):
    # tones from my pinyin text: syllables via pypinyin alignment fallback
    return [int(x[-1]) if x[-1].isdigit() else 5 for x in lazy_pinyin(s,style=Style.TONE3,neutral_tone_with_five=True,tone_sandhi=True)]
W=json.load(open('/home/claude/hw/words.json'))
items=[(w['h'],w['p']) for w in W]+[(h,p) for v in S.values() for h,p,e in v]
seen=set();bad=[]
for h,p in items:
    s=re.sub(r'[^一-鿿]','',h)
    if s in seen: continue
    seen.add(s)
    m=model_tones(s); r=ref(s,p)
    if m!=r: bad.append((s,p,m,r))
for b in bad: print(b)
print(len(bad),'of',len(seen))
