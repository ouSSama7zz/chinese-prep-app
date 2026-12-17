import re,sys
sys.path.insert(0,'/home/claude/new'); from sent2 import S2
exec(open('chk3.py').read().split("for w in lib.WORDS")[0])
bad=0
for k,v in S2.items():
    assert len(v)==3,k
    for h,p,e in v:
        if k not in h: print('MISSING WORD',k,h);bad+=1
        s=re.sub(r'[^一-鿿]','',h)
        r=mine(s,p)
        if r is None: print('ALIGN',h,p);bad+=1;continue
        m=model_tones(s)
        if m!=r: print('TONE',h,p,m,r)
print('bad',bad,'sentences',sum(len(v) for v in S2.values()))
