import sherpa_onnx,numpy as np,librosa,json,sys
d='kokoro-multi-lang-v1_1/';m='sherpa-onnx-paraformer-zh-small-2024-03-09/'
def mk(ex): return sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon=ex+'extra.txt,'+d+'lexicon-us-en.txt,'+d+'lexicon-zh.txt'),num_threads=2),max_num_sentences=1))
tts=mk('')
rec=sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=m+'model.int8.onnx',tokens=m+'tokens.txt',num_threads=2)
def asr(x,sr):
    y=librosa.resample(np.asarray(x,dtype=np.float32),orig_sr=sr,target_sr=16000)
    y=np.concatenate([np.zeros(4000,np.float32),y,np.zeros(4000,np.float32)])
    s=rec.create_stream();s.accept_waveform(16000,y);rec.decode_stream(s);return s.result.text
def cutlast(x,sr,carrier_len):
    f=int(sr*.01);e=np.array([np.sqrt(np.mean(x[i:i+f]**2)) for i in range(0,len(x)-f,f)]);thr=0.04*e.max()
    q=e<thr;runs=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]:j+=1
            runs.append((i,j));i=j
        else:i+=1
    # the comma pause: longest quiet run that starts after the carrier's expected end region
    lo=int(carrier_len*0.6/ (f/sr)) ; cand=[r for r in runs if r[0]>=lo and r[1]<len(q)-3]
    if not cand: return None
    a,b=max(cand,key=lambda r:r[1]-r[0])
    y=x[max(0,b*f-int(.03*sr)):]
    nz=np.where(np.abs(y)>0.01*np.abs(y).max())[0];return y[:nz[-1]+int(.08*sr)]
car='请跟我读，'
if __name__=='__main__':
    c=tts.generate('请跟我读。',sid=3,speed=0.9);cl=len(c.samples)/c.sample_rate
    words=['三','四','书','钱','甜','你','买','上课','什么','他们','一','不','呢','叫','西瓜','姓','二','八','也','那']
    ok=0;outs=[]
    for w in words:
        for sid in (3,60):
            a=tts.generate(car+w+'。',sid=sid,speed=0.9);x=np.asarray(a.samples,dtype=np.float32)
            y=cutlast(x,a.sample_rate,cl);t=asr(y,a.sample_rate) if y is not None else 'NONE';outs.append((w,t));ok+=(t==w)
    print(ok,'/',2*len(words),outs)
