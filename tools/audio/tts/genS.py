import sys,time,os
while 'DONE' not in open('genw3.log').read(): time.sleep(10)
sys.argv=['x'];exec(open('cut.py').read().split("if __name__")[0])
import soundfile as sf,subprocess
from pypinyin import lazy_pinyin
han=lambda s:re.sub(r'[^一-鿿]','',s)
def ok(g,h): return lazy_pinyin(han(g))==lazy_pinyin(han(h))
J=json.load(open('/home/claude/new/jobs.json'))
tts=mk('');os.makedirs('sk3',exist_ok=True);os.makedirs('wk3',exist_ok=True)
def save(x,sr,fn):
    sf.write('/tmp/s3.wav',x,sr);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/s3.wav','-ac','1','-ar','24000','-b:a','48k',fn],check=True)
SID={'f':3,'m':60}
# extra single words for the mock (carrier cut)
for h in J['words']:
    for v in 'fm':
        fn=f'wk3/{v}_{h}.mp3'
        if os.path.exists(fn):continue
        for car in ['请跟我读，','我说，','这个词是，']:
            z,sr,good=extract(tts,h,SID[v],car)
            if good:break
        if not good:
            a=tts.generate(h+'。',sid=SID[v],speed=0.9);z=np.asarray(a.samples,dtype=np.float32);sr=a.sample_rate
        save(z,sr,fn)
print('words done',flush=True)
def a16(x,sr): return asr16(librosa.resample(x,orig_sr=sr,target_sr=16000))
def mins(x,lo,hi):
    f=240;e=np.array([np.sqrt(np.mean(x[i:i+f]**2)) for i in range(0,len(x)-f,f)]);mx=e.max()
    return [i*f for i in range(max(1,int(len(e)*lo)),min(len(e)-1,int(len(e)*hi))) if e[i]<=e[i-1] and e[i]<=e[i+1] and e[i]<0.3*mx]
def repair(x,h,sr):
    if ok(a16(x,sr),h): return x,'ok'
    for c in sorted(mins(x,.6,1.0),reverse=True):
        if ok(a16(x[:c],sr),h): return x[:c+int(.06*sr)],'tail'
    for c in mins(x,0,.3):
        if ok(a16(x[c:],sr),h): return x[max(0,c-int(.02*sr)):],'head'
    return None,'bad'
keys=sorted(J['utt']);idx={};log={}
for n,h in enumerate(keys):
    text=h.replace('——','，').replace('：','，')
    for v in J['utt'][h]:
        fn=f'sk3/{v}_{n}.mp3';idx.setdefault(h,{})[v]=fn
        if os.path.exists(fn):continue
        res=None
        for sp in (0.9,1.0,0.85):
            a=tts.generate(text,sid=SID[v],speed=sp);x=np.asarray(a.samples,dtype=np.float32);sr=a.sample_rate
            nz=np.where(np.abs(x)>0.01*np.abs(x).max())[0];x=x[max(0,nz[0]-1900):nz[-1]+1900]
            y,st=repair(x,h,sr)
            if y is not None: res=(y,f'{sp}:{st}');break
        if res is None: res=(x,'UNVERIFIED')
        save(res[0],sr,fn);log[f'{v}|{h}']=res[1]
    if n%25==0: print(n,len(keys),flush=True)
json.dump({'idx':idx,'log':log},open('sk3/map.json','w'),ensure_ascii=False)
print('ALLDONE',flush=True)
