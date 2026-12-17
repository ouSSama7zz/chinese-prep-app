exec(open('tw6.py').read().split("print('aishell3")[0])
words=['三','四','书','钱','甜','你','买','叫','姓','也','那','二','上课','西瓜','什么','个','七','八','九','十','五','六','一','不']
def sc(t,sid):
    ok=0;o=[]
    for w in words:
        a=t.generate(w+'。',sid=sid,speed=0.9);r=asr(trim(np.asarray(a.samples,dtype=np.float32)),a.sample_rate);ok+=(r==w);o.append(r)
    return ok,o
print('matcha',sc(M,0),flush=True)
for s in (70,130,167,156,25): print('a3',s,sc(A,s),flush=True)
