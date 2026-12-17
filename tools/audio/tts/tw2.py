import sherpa_onnx,numpy as np,librosa
d='kokoro-multi-lang-v1_1/';m='sherpa-onnx-paraformer-zh-small-2024-03-09/'
tts=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon='extra.txt,'+d+'lexicon-us-en.txt,'+d+'lexicon-zh.txt'),num_threads=2),max_num_sentences=1))
rec=sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=m+'model.int8.onnx',tokens=m+'tokens.txt',num_threads=2)
def asr(x,sr):
    y=librosa.resample(np.asarray(x,dtype=np.float32),orig_sr=sr,target_sr=16000)
    y=np.concatenate([np.zeros(4000,np.float32),y,np.zeros(4000,np.float32)])
    s=rec.create_stream();s.accept_waveform(16000,y);rec.decode_stream(s);return s.result.text
def second(x,sr):
    # energy envelope in 10 ms frames; find the longest quiet run in the middle 20-80 %
    f=int(sr*0.01);e=np.array([np.sqrt(np.mean(x[i:i+f]**2)) for i in range(0,len(x)-f,f)]);thr=0.03*e.max()
    q=e<thr;best=(0,0);i=int(len(e)*.2)
    while i<int(len(e)*.85):
        if q[i]:
            j=i
            while j<len(e) and q[j]:j+=1
            if j-i>best[1]-best[0]:best=(i,j)
            i=j
        else:i+=1
    cut=(best[0]+best[1])//2*f
    y=x[cut:];nz=np.where(np.abs(y)>0.01*np.abs(y).max())[0]
    return y[max(0,nz[0]-1900):nz[-1]+1900]
words=['三','四','书','钱','西瓜','甜','你','买','上课','什么','他们','你们','一','不','个','呢']
for fmt in ['{w}。{w}。','{w}，{w}。','{w}。 {w}。 {w}。']:
    ok=0;outs=[]
    for w in words:
        for sid in (3,60):
            a=tts.generate(fmt.format(w=w),sid=sid,speed=0.9);x=np.asarray(a.samples,dtype=np.float32)
            y=second(x,a.sample_rate) if fmt.count('{w}')==2 else second(second(x,a.sample_rate),a.sample_rate)
            t=asr(y,a.sample_rate);outs.append(t);ok+=(t==w)
    print(fmt,ok,'/',2*len(words),outs)
