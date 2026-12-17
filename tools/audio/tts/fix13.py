import sys;sys.argv=['x'];exec(open('genS.py').read().split("keys=sorted")[0].split("while 'DONE'")[0]+open('genS.py').read().split("while 'DONE' not in open('genw3.log').read(): time.sleep(10)")[1].split("# extra single words")[0])
exec(open('genS.py').read().split("print('words done',flush=True)")[1].split("keys=sorted")[0])
m=json.load(open('sk3/map.json'))
ALT={'f':[9,6,5],'m':[59,61,64]}
for k,v in list(m['log'].items()):
    if v!='UNVERIFIED':continue
    vo,h=k.split('|',1);fn=m['idx'][h][vo]
    pcm=subprocess.run(['ffmpeg','-v','error','-i',fn,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    heard=asr16(np.frombuffer(pcm,np.int16).astype(np.float32)/32768)
    fixed=None
    for sid in ALT[vo]:
        a=tts.generate(h.replace('——','，'),sid=sid,speed=0.9);x=np.asarray(a.samples,dtype=np.float32);sr=a.sample_rate
        nz=np.where(np.abs(x)>0.01*np.abs(x).max())[0];x=x[max(0,nz[0]-1900):nz[-1]+1900]
        y,st=repair(x,h,sr)
        if y is not None: save(y,sr,fn);fixed=sid;break
    m['log'][k]=f'alt{fixed}' if fixed else 'UNVERIFIED'
    print(k,'| heard:',heard,'| fixed with',fixed,flush=True)
json.dump(m,open('sk3/map.json','w'),ensure_ascii=False)
