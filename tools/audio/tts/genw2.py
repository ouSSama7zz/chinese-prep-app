import sys;sys.argv=['x'];exec(open('cut.py').read().split("if __name__")[0])
import soundfile as sf,subprocess,os
tts=mk('');tge=mk('extra_ge.txt,')
W=json.load(open('/home/claude/hw/words.json'));os.makedirs('wk',exist_ok=True);log={}
cars=['请跟我读，','我说，','这个词是，','好，']
alts={'f':[3,9,6,5],'m':[60,59,61,64]}
for n,w in enumerate(W):
    t=tge if w['h']=='个' else tts
    for v in 'fm':
        done=False
        for sid in alts[v]:
            for car in cars:
                z,sr,good=extract(t,w['h'],sid,car)
                if good: done=True;break
            if done: break
        if not done: log[f'{v}{n}']=(w['h'],'FAIL');continue
        log[f'{v}{n}']=(w['h'],sid,car)
        sf.write('/tmp/k.wav',z,sr);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/k.wav','-ac','1','-ar','24000','-b:a','48k',f'wk/{v}_{n}.mp3'],check=True)
    print(n,log.get(f'f{n}'),log.get(f'm{n}'),flush=True)
json.dump(log,open('wk/log.json','w'),ensure_ascii=False)
