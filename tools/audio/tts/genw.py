import sherpa_onnx,numpy as np,json,subprocess,soundfile as sf,os
mb='mb2/';a3='a32/'
A=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=a3+'vits-aishell3.onnx',lexicon=a3+'lexicon.txt',tokens=a3+'tokens.txt'),num_threads=2),rule_fsts=a3+'phone.fst,'+a3+'date.fst,'+a3+'number.fst,'+a3+'new_heteronym.fst',max_num_sentences=1))
M=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(matcha=sherpa_onnx.OfflineTtsMatchaModelConfig(acoustic_model=mb+'model-steps-3.onnx',vocoder='vocos-22khz-univ.onnx',lexicon=mb+'lexicon.txt',tokens=mb+'tokens.txt',dict_dir=mb+'dict'),num_threads=2),rule_fsts=mb+'phone.fst,'+mb+'date.fst,'+mb+'number.fst',max_num_sentences=1))
W=json.load(open('/home/claude/hw/words.json'));os.makedirs('wclips',exist_ok=True)
for n,w in enumerate(W):
    for v,(t,sid) in {'f':(M,0),'m':(A,167)}.items():
        a=t.generate(w['h']+'。',sid=sid,speed=0.85);x=np.asarray(a.samples,dtype=np.float32)
        nz=np.where(np.abs(x)>0.02*np.abs(x).max())[0];x=x[max(0,nz[0]-int(.05*a.sample_rate)):nz[-1]+int(.1*a.sample_rate)]
        x=x/np.abs(x).max()*0.89
        sf.write('/tmp/w.wav',x,a.sample_rate)
        subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/w.wav','-af','loudnorm=I=-18:TP=-2','-ac','1','-ar','24000','-b:a','48k',f'wclips/{v}_{n}.mp3'],check=True)
print('done')
