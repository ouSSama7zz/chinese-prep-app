import re,json,sys,subprocess,os,tempfile
sys.path.insert(0,'/home/claude/hw'); from sent import S
t=open('/home/claude/src/trainer.html').read()
idx=json.loads(re.search(r'AUDIO_INDEX=(\{.*?\});',t).group(1))
idx={k:v for k,v in idx.items() if v[0]!='an.mp3'}
B={n:open('/home/claude/src/'+n,'rb').read() for n in ['aw.mp3','as.mp3','ap.mp3']}
W=json.load(open('/home/claude/hw/words.json'))
han=lambda s:re.sub(r'[^一-鿿]','',s)
ML=max(map(len,idx))
plan={}
for w in W:
  for h,p,e in S[w['h']]:
    k=han(h)
    if h in plan: continue
    if k in idx: plan[h]=[k]; continue
    st=k.find(w['h']); en=st+len(w['h'])
    INF=1e9; best=[INF]*(len(k)+1); prev=[None]*(len(k)+1); best[0]=0
    for i in range(len(k)):
      if best[i]>=INF: continue
      for L in range(1,min(ML,len(k)-i)+1):
        seg=k[i:i+L]
        if seg not in idx: continue
        j=i+L; c=best[i]+1+(0.6 if st<j<en else 0)+(0.6 if st<i<en else 0)
        if c<best[j]: best[j]=c; prev[j]=i
    if best[-1]>=INF: print('UNCOVERED',h); continue
    segs=[];j=len(k)
    while j: i=prev[j]; segs.append(k[i:j]); j=i
    plan[h]=segs[::-1]
td=tempfile.mkdtemp(); out=bytearray(); six={}; full=0
def clip(s):
    n,o,l=idx[s]; f=f'{td}/{abs(hash(s))}.mp3'; open(f,'wb').write(B[n][o:o+l]); return f
for n,(h,segs) in enumerate(plan.items()):
    if len(segs)==1:
        b=B[idx[segs[0]][0]][idx[segs[0]][1]:idx[segs[0]][1]+idx[segs[0]][2]]; full+=1
    else:
        fs=[clip(s) for s in segs]
        inp=[];filt=''
        for i,f in enumerate(fs): inp+=['-i',f]
        # trim leading/trailing silence of each clip, then join with 90 ms gaps
        parts=[]
        for i in range(len(fs)):
            filt+=f'[{i}:a]aresample=24000,aformat=channel_layouts=mono,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.09[a{i}];'
            parts.append(f'[a{i}]')
        filt+=''.join(parts)+f'concat=n={len(fs)}:v=0:a=1,adelay=60[o]'
        of=f'{td}/s{n}.mp3'
        r=subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',filt,'-map','[o]','-ac','1','-ar','24000','-b:a','40k',of],capture_output=True,text=True)
        if r.returncode: print(h,r.stderr[:300]); sys.exit(1)
        b=open(of,'rb').read()
    six[h]=[len(out),len(b)]; out+=b
open('/home/claude/hw/site/sentences.mp3','wb').write(out)
json.dump(six,open('/home/claude/hw/sidx.json','w'),ensure_ascii=False,separators=(',',':'))
print('sentences',len(plan),'full',full,'bytes',len(out))
