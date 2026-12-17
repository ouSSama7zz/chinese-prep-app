exec(open('tw6.py').read().split("print('aishell3")[0])
import json
males=[]
for sid in range(174):
    a=A.generate('我想买一个西瓜，一共多少钱？',sid=sid);x=np.asarray(a.samples,dtype=np.float32)
    f0=librosa.yin(x,fmin=60,fmax=400,sr=a.sample_rate);e=librosa.feature.rms(y=x)[0];k=min(len(e),len(f0));m=float(np.median(f0[:k][e[:k]>0.3*e.max()]))
    if m<165: males.append(sid)
print('males',males,flush=True)
words=['三','四','书','钱','甜','你','买','叫','姓','也','那','二','上课','西瓜','什么','个','七','八','九','十','五','六','一','不']
res=[]
for sid in males:
    ok=0
    for w in words:
        a=A.generate(w+'。',sid=sid,speed=0.9);r=asr(trim(np.asarray(a.samples,dtype=np.float32)),a.sample_rate);ok+=(r==w)
    res.append((ok,sid));print(sid,ok,flush=True)
print(sorted(res,reverse=True)[:6])
