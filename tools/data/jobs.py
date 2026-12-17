import json,sys,re
sys.path.insert(0,'/home/claude/new'); import lib,mock
from sent2 import S2
have=set(json.load(open('/home/claude/hw/idx2.json'))['w']['f'])|{w['h'] for w in lib.WORDS}
words=set()
for c,_,_ in mock.T1:
    if c not in have: words.add(c)
for w,_ in mock.T2:
    if w not in have: words.add(w)
utt={}  # text -> set(voices)
def add(t,v): utt.setdefault(t,set()).update(v)
for v in S2.values():
    for h,p,e in v: add(h,'fm')
for i,x in enumerate(mock.T4): add(x[0],'f' if i%2==0 else 'm')
for i,(a,b) in enumerate(mock.T5): vv='m' if i%2 else 'f'; add(a[0],vv); add(b[0],vv)
for i,x in enumerate(mock.T6): add(x[0],'f' if i%2==0 else 'm')
for i,d in enumerate(mock.T7):
    for sp,h,p in d['lines']: add(h,sp)
    for q in d['q']: add(q[0],'f' if i%2 else 'm')
json.dump({'words':sorted(words),'utt':{k:sorted(v) for k,v in utt.items()}},open('jobs.json','w'),ensure_ascii=False,indent=0)
print('extra words',sorted(words)); print('utterances',len(utt),'clips',sum(len(v) for v in utt.values()))
