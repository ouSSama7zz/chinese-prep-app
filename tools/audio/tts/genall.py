import sherpa_onnx,json,sys,re,subprocess,os,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/hw'); from sent import S
d='kokoro-multi-lang-v1_1/'
open('extra_ge.txt','w',encoding='utf8').write('个 ㄍ ㄜ 4\n')
def mk(extra):
    cfg=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon=extra+d+'lexicon-us-en.txt,'+d+'lexicon-zh.txt'),num_threads=2),max_num_sentences=1)
    return sherpa_onnx.OfflineTts(cfg)
tts=mk('extra.txt,'); tge=None
W=json.load(open('/home/claude/hw/words.json'))
items=[('w',w['h'],w['h']+'。') for w in W]
seen=set()
for v in S.values():
    for h,p,e in v:
        if h not in seen: seen.add(h); items.append(('s',h,h.replace('——','，')))
V={'f':3,'m':60}
os.makedirs('clips',exist_ok=True)
for n,(kind,key,text) in enumerate(items):
    for vk,sid in V.items():
        fn=f'clips/{kind}_{vk}_{n}.mp3'
        if os.path.exists(fn): continue
        t=tts
        if key=='个':
            tge=tge or mk('extra_ge.txt,extra.txt,'); t=tge
        a=t.generate(text,sid=sid,speed=0.9)
        x=np.array(a.samples,dtype=np.float32)
        # trim silence, keep 80 ms margins
        thr=0.01*np.max(np.abs(x)); nz=np.where(np.abs(x)>thr)[0]
        x=x[max(0,nz[0]-1900):nz[-1]+1900]
        sf.write('/tmp/c.wav',x,a.sample_rate)
        subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/c.wav','-ac','1','-ar','24000','-b:a','48k',fn],check=True)
    if n%20==0: print(n,len(items),flush=True)
json.dump([[k,key] for k,key,_ in items],open('items.json','w'),ensure_ascii=False)
print('DONE',flush=True)
