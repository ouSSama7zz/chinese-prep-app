import json,sys,subprocess,os
V=sys.argv[1];D=f'v2/{V}';mp=json.load(open(f'{D}/map.json'))
os.makedirs(f'{D}/slow',exist_ok=True)
RB='rubberband=tempo={t}:transients=mixed:detector=soft:pitchq=quality:formant=preserved'
n=0
for k,x in list(mp.items()):
    p,h=k.split('|',1)
    if p not in ('w','s'): continue
    if mp.get(p+'S|'+h,{}).get('how')=='stretch': continue
    out=f'{D}/slow/{abs(hash(k))%10**9}_{n}.mp3'
    t=0.68 if p=='w' else 0.75
    subprocess.run(['ffmpeg','-v','error','-y','-i',x['f'],'-af',RB.format(t=t)+',apad=pad_dur=0.1','-ac','1','-ar','24000','-b:a','40k',out],check=True)
    mp[p+'S|'+h]={'f':out,'e':0,'sid':x['sid'],'how':'stretch'};n+=1
json.dump(mp,open(f'{D}/map.json','w'),ensure_ascii=False);print(V,'slow',n)
