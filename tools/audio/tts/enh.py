import json,sys,subprocess,os
from multiprocessing import Pool
sys.path.insert(0,'/home/claude/tts');from tone import enhance
V=sys.argv[1];D=f'v2/{V}';mp=json.load(open(f'{D}/map.json'));os.makedirs(f'{D}/enh',exist_ok=True)
RB='rubberband=tempo={t}:transients=mixed:detector=soft:pitchq=quality:formant=preserved'
def job(a):
    i,k,src=a;p,h=k.split('|',1)
    kk=1.3 if p=='w' else 1.25
    w1=f'/tmp/enh_{V}_{i}.wav';w2=f'/tmp/enh_{V}_{i}o.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-ac','1','-ar','24000',w1],check=True)
    enhance(w1,w2,kk,V=='m')
    o1=f'{D}/enh/{i}.mp3';o2=f'{D}/enh/{i}s.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-i',w2,'-af','highpass=f=70','-ac','1','-ar','24000','-b:a','48k',o1],check=True)
    t=0.68 if p=='w' else 0.75
    subprocess.run(['ffmpeg','-v','error','-y','-i',w2,'-af',RB.format(t=t)+',apad=pad_dur=0.1','-ac','1','-ar','24000','-b:a','48k',o2],check=True)
    os.remove(w1);os.remove(w2);return k,o1,o2
todo=[(i,k,x.get('orig',x['f'])) for i,(k,x) in enumerate(mp.items()) if k.split('|')[0] in ('w','s') and 'orig' not in x]
with Pool(2) as P:
    for n,(k,o1,o2) in enumerate(P.imap_unordered(job,todo,chunksize=8)):
        x=mp[k];x.setdefault('orig',x['f']);x['f']=o1;p,h=k.split('|',1);mp[p+'S|'+h]={'f':o2,'e':0,'sid':x['sid'],'how':'enh-stretch'}
        if n%300==0:print(V,n,len(todo),flush=True)
json.dump(mp,open(f'{D}/map.json','w'),ensure_ascii=False);print(V,'done',len(todo))
