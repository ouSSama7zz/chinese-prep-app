import json,subprocess,numpy as np,soundfile as sf,os
items=json.load(open('items.json'));os.makedirs('clips2',exist_ok=True);log=[]
for n,(k,key) in enumerate(items):
    for v in 'fm':
        src=f'clips/{k}_{v}_{n}.mp3';dst=f'clips2/{k}_{v}_{n}.mp3'
        if k!='w': subprocess.run(['cp',src,dst]);continue
        pcm=subprocess.run(['ffmpeg','-v','error','-i',src,'-f','s16le','-ac','1','-ar','24000','-'],capture_output=True).stdout
        x=np.frombuffer(pcm,np.int16).astype(np.float32)/32768;sr=24000;f=240
        e=np.array([np.sqrt(np.mean(x[i:i+f]**2)) for i in range(0,len(x)-f,f)]);m=e.max();on=e>0.08*m
        # first voiced run
        idx=np.where(on)[0];cut=None
        if len(idx):
            s=idx[0];j=s
            while j<len(on) and on[j]:j+=1
            g=j
            while g<len(on) and not on[g]:g+=1
            dur=(j-s)*f/sr;gap=(g-j)*f/sr
            if dur<0.3 and gap>=0.03 and e[s:j].max()<0.75*m and g<len(on): cut=g
        y=x[max(0,cut*f-int(0.04*sr)):] if cut else x
        nz=np.where(np.abs(y)>0.01*np.abs(y).max())[0];y=y[max(0,nz[0]-int(.05*sr)):nz[-1]+int(.08*sr)]
        sf.write('/tmp/w.wav',y,sr);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/w.wav','-ac','1','-ar','24000','-b:a','48k',dst],check=True)
        log.append((key,v,bool(cut)))
print('cut',sum(c for *_,c in log),'of',len(log),[ (a,b) for a,b,c in log if not c])
