exec(open('ev.py').read().split("if __name__")[0])
import random
LIB=json.load(open('/home/claude/new/site/data.json'))['LIB']
random.seed(2);WS=random.sample([w['h'] for w in LIB if len(han(w['h']))==len(w['h'])],40)
def baker():
    d='matcha-icefall-zh-baker/'
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(matcha=so.OfflineTtsMatchaModelConfig(acoustic_model=d+'model-steps-3.onnx',vocoder='vocos-22khz-univ.onnx',lexicon=d+'lexicon.txt',tokens=d+'tokens.txt',dict_dir=d+'dict'),num_threads=2),rule_fsts=f'{d}phone.fst,{d}date.fst,{d}number.fst',max_num_sentences=1))
def wrun(t,sid,speed,tag,fmt='{}。'):
    ok=0;bad=[]
    for w in WS:
        a=t.generate(fmt.format(w),sid=sid,speed=speed);y=np.asarray(a.samples,np.float32)
        g=asr(y,a.sample_rate)
        if py(g)==py(w): ok+=1
        else: bad.append(w+'→'+g)
    print(tag,sid,ok,'/',len(WS),bad[:12],flush=True)
def crun(t,sid,speed,tag,car='请跟我读，'):
    ok=0;bad=[]
    for w in WS:
        a=t.generate(car+w+'。',sid=sid,speed=speed);y=np.asarray(a.samples,np.float32)
        g=py(asr(y,a.sample_rate));tw=py(w)
        if g[-len(tw):]==tw: ok+=1
        else: bad.append(w+'→'+''.join(g))
    print(tag,sid,ok,'/',len(WS),bad[:10],flush=True)
