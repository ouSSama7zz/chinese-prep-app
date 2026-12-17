import sys;exec(open('tw4.py').read().split("if __name__")[0])
def trim(x):
    nz=np.where(np.abs(x)>0.02*np.abs(x).max())[0];return x[max(0,nz[0]-1200):nz[-1]+1900]
words=['三','四','书','钱','甜','你','买','叫','姓','也','那','二']
res=[]
for sid in list(range(3,58,3))+list(range(58,103,3)):
    ok=0
    for w in words:
        a=tts.generate(w+'。',sid=sid,speed=0.9);t=asr(trim(np.asarray(a.samples,dtype=np.float32)),a.sample_rate);ok+=(t==w)
    res.append((ok,sid));print(sid,ok,flush=True)
print(sorted(res,reverse=True)[:8])
