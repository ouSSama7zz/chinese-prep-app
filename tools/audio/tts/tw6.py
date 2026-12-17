import sherpa_onnx,numpy as np,librosa,sys
m='sherpa-onnx-paraformer-zh-small-2024-03-09/'
rec=sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=m+'model.int8.onnx',tokens=m+'tokens.txt',num_threads=2)
def asr(x,sr):
    y=librosa.resample(np.asarray(x,dtype=np.float32),orig_sr=sr,target_sr=16000)
    y=np.concatenate([np.zeros(4000,np.float32),y,np.zeros(4000,np.float32)])
    s=rec.create_stream();s.accept_waveform(16000,y);rec.decode_stream(s);return s.result.text
def trim(x):
    nz=np.where(np.abs(x)>0.02*np.abs(x).max())[0];return x[max(0,nz[0]-1200):nz[-1]+1900]
a3='vits-zh-aishell3/';mb='matcha-icefall-zh-baker/'
A=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=a3+'vits-aishell3.onnx',lexicon=a3+'lexicon.txt',tokens=a3+'tokens.txt'),num_threads=2),rule_fsts=a3+'phone.fst,'+a3+'date.fst,'+a3+'number.fst,'+a3+'new_heteronym.fst',max_num_sentences=1))
M=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(matcha=sherpa_onnx.OfflineTtsMatchaModelConfig(acoustic_model=mb+'model-steps-3.onnx',vocoder='vocos-22khz-univ.onnx',lexicon=mb+'lexicon.txt',tokens=mb+'tokens.txt',dict_dir=mb+'dict'),num_threads=2),rule_fsts=mb+'phone.fst,'+mb+'date.fst,'+mb+'number.fst',max_num_sentences=1))
print('aishell3 speakers',A.num_speakers)
words=['三','四','书','钱','甜','你','买','叫','姓','也','那','二','上课','西瓜','什么','个']
def run(t,sid,name):
    ok=0;outs=[];f0s=[]
    for w in words:
        a=t.generate(w+'。',sid=sid,speed=0.9);x=trim(np.asarray(a.samples,dtype=np.float32));r=asr(x,a.sample_rate);outs.append(r);ok+=(r==w)
    a=t.generate('我想买一个西瓜，一共多少钱？',sid=sid);x=np.asarray(a.samples,dtype=np.float32)
    f0,_,_=librosa.pyin(x,fmin=60,fmax=400,sr=a.sample_rate)
    print(name,sid,'ok',ok,'/',len(words),'F0',round(float(np.nanmedian(f0))),outs,flush=True)
run(M,0,'matcha')
for sid in [0,10,20,30,40,50,60,70,80,90,100,110,120,130,140,150,160,170]: run(A,sid,'aishell3')
