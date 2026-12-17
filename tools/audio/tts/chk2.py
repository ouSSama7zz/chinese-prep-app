import re,json,sys,unicodedata
sys.path.insert(0,'/home/claude/hw'); from sent import S
from pypinyin import lazy_pinyin,Style
exec(open('chk.py').read().split("def ref")[0])  # reuse lexicon + model_tones
MK={'ā':1,'á':2,'ǎ':3,'à':4,'ē':1,'é':2,'ě':3,'è':4,'ī':1,'í':2,'ǐ':3,'ì':4,'ō':1,'ó':2,'ǒ':3,'ò':4,'ū':1,'ú':2,'ǔ':3,'ù':4,'ǖ':1,'ǘ':2,'ǚ':3,'ǜ':4}
def strip(c):
    d=unicodedata.normalize('NFD',c); return ''.join(x for x in d if not unicodedata.combining(x)).replace('ü','v')
def mine(s,py):
    syl=lazy_pinyin(s,style=Style.NORMAL,v_to_u=False)
    syl=[x.replace('ü','v') for x in syl]
    letters=[];tones=[]
    for c in py.lower():
        b=strip(c)
        if b.isalpha(): letters.append(b); tones.append(MK.get(c,0))
    L=''.join(letters); i=0; out=[]
    for y in syl:
        j=L.find(y,i)
        if j<0 or j-i>1: return None
        t=[x for x in tones[j:j+len(y)] if x]; out.append(t[0] if t else 5); i=j+len(y)
    return out
W=json.load(open('/home/claude/hw/words.json'))
items=[(w['h'],w['p']) for w in W]+[(h,p) for v in S.values() for h,p,e in v]
seen=set();bad=[]
for h,p in items:
    s=re.sub(r'[^一-鿿]','',h)
    if s in seen: continue
    seen.add(s); r=mine(s,p.split('—')[0] if '—' in p and '——' in h else p)
    if r is None: print('ALIGN?',h,p); continue
    m=model_tones(s)
    if m!=r: bad.append((s,p,m,r))
for b in bad: print(b)
print(len(bad))
