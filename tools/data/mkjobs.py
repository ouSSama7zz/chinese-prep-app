import json,sys
D=json.load(open('site/data.json'));I=D['IDX'];M=D['MOCK']
P={}
def ad(h,p):
    if h and p and h not in P: P[h]=p
for w in D['LIB']: ad(w['h'],w['p'])
for v in D['SENT'].values():
    for h,p,e in v: ad(h,p)
for a in M['T2']:
    for h,p in a[1]: ad(h,p)
for a in M['T4']: ad(a[0],a[1])
for a,b in M['T5']: ad(*a);ad(*b)
for q,p,ans in M['T6']:
    ad(q,p)
    for x in ans: ad(x[0],x[1])
for d in M['T7']:
    for l in d['lines']: ad(l[1],l[2])
    for a,b,c in d['q']:
        ad(a,b)
        for o in c: ad(o[0],o[1])
for t in M['T1']: ad(t[0],t[1])
J={v:{'w':{},'s':{}} for v in 'fm'}
for v in 'fm':
    for k in I['w'][v]: J[v]['w'][k]=P.get(k)
    for k in I['s'][v]: J[v]['s'][k]=P.get(k)
for v in 'fm':
    json.dump(J[v],open(f'/home/claude/tts/jobs_{v}.json','w'),ensure_ascii=False)
    print(v,len(J[v]['w']),len(J[v]['s']),'no pinyin w',sum(x is None for x in J[v]['w'].values()),'s',sum(x is None for x in J[v]['s'].values()))
