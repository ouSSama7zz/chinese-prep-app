import sys;sys.argv=['x'];exec(open('cut.py').read().split("if __name__")[0])
import soundfile as sf,subprocess,os
sys.path.insert(0,'/home/claude/new'); import lib
old=set(json.load(open('/home/claude/hw/idx2.json'))['w']['f'])
tts=mk('')
todo=[w['h'] for w in lib.WORDS if w['h'] not in old]
os.makedirs('wk3',exist_ok=True);log={}
cars=['请跟我读，','我说，','这个词是，','好，']
alts={'f':[3,9,6,5],'m':[60,59,61,64]}
def direct(t,text,sid):
    a=t.generate(text+'。',sid=sid,speed=0.9);x=np.asarray(a.samples,dtype=np.float32)
    nz=np.where(np.abs(x)>0.01*np.abs(x).max())[0];return x[max(0,nz[0]-1200):nz[-1]+2400],a.sample_rate
for n,h in enumerate(todo):
    text=re.sub(r'[^一-鿿T]','',h)
    for v in 'fm':
        fn=f'wk3/{v}_{h}.mp3'
        if os.path.exists(fn): continue
        z=None
        for sid in alts[v]:
            for car in cars:
                z,sr,good=extract(tts,text,sid,car)
                if good: break
            if good: break
        how=f'{sid}:{car}'
        if not good:
            z,sr=direct(tts,text,alts[v][0]);how='direct'
        log[f'{v}{h}']=how
        sf.write('/tmp/k3.wav',z,sr);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/k3.wav','-ac','1','-ar','24000','-b:a','48k',fn],check=True)
    print(n,len(todo),h,log.get('f'+h),log.get('m'+h),flush=True)
json.dump(log,open('wk3/log.json','w'),ensure_ascii=False)
print('DONE',flush=True)
