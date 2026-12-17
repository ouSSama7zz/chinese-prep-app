import sys;sys.argv=['x'];exec(open('cut.py').read().split("if __name__")[0])
import soundfile as sf,subprocess,os
from pypinyin import lazy_pinyin
han=lambda s:re.sub(r'[^一-鿿]','',s)
def ok(g,h): return lazy_pinyin(han(g))==lazy_pinyin(han(h))
tts=mk('');items=json.load(open('items.json'));os.makedirs('sk',exist_ok=True);log={}
def load(fn):
    pcm=subprocess.run(['ffmpeg','-v','error','-i',fn,'-f','s16le','-ac','1','-ar','24000','-'],capture_output=True).stdout
    return np.frombuffer(pcm,np.int16).astype(np.float32)/32768
def save(x,fn):
    sf.write('/tmp/s.wav',x,24000);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/s.wav','-ac','1','-ar','24000','-b:a','48k',fn],check=True)
def a16(x): return asr16(librosa.resample(x,orig_sr=24000,target_sr=16000))
def mins(x,lo,hi):
    f=240;e=np.array([np.sqrt(np.mean(x[i:i+f]**2)) for i in range(0,len(x)-f,f)]);mx=e.max()
    return [i*f for i in range(max(1,int(len(e)*lo)),min(len(e)-1,int(len(e)*hi))) if e[i]<=e[i-1] and e[i]<=e[i+1] and e[i]<0.3*mx]
def repair(x,h):
    if ok(a16(x),h): return x,'ok'
    for c in sorted(mins(x,.6,1.0),reverse=True):      # trim tail: keep as much as possible
        if ok(a16(x[:c]),h): return x[:c+int(.06*24000)],'tail'
    for c in mins(x,0,.3):                              # trim head
        if ok(a16(x[c:]),h): return x[max(0,c-int(.02*24000)):],'head'
    return None,'bad'
for n,(k,h) in enumerate(items):
    if k!='s':continue
    for v,sid in (('f',3),('m',60)):
        fn=f'clips/s_{v}_{n}.mp3'
        if h=='今天是一号。' : fn=None
        tries=[('file',None)] if fn else []
        tries+=[('gen',0.9),('gen',1.0),('gen',0.85)]
        res=None
        for kind,sp in tries:
            if kind=='file': x=load(fn)
            else:
                a=tts.generate(h,sid=sid,speed=sp);x=np.asarray(a.samples,dtype=np.float32)
                nz=np.where(np.abs(x)>0.01*np.abs(x).max())[0];x=x[max(0,nz[0]-1900):nz[-1]+1900]
            y,st=repair(x,h)
            if y is not None: res=(y,f'{kind}{sp or ""}:{st}');break
        if res is None: res=(x,'KEPT-UNVERIFIED');
        save(res[0],f'sk/{v}_{n}.mp3');log[f'{v}{n}']=(h,res[1])
    if n%25==0: print(n,flush=True)
json.dump(log,open('sk/log.json','w'),ensure_ascii=False)
from collections import Counter
print(Counter(v[1] for v in log.values()))
print([v for v in log.values() if v[1]!='file:ok'])
