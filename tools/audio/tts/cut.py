import sherpa_onnx,numpy as np,librosa,json,sys,re
d='kokoro-multi-lang-v1_1/';m='sherpa-onnx-paraformer-zh-small-2024-03-09/'
def mk(ex): return sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon=ex+'extra.txt,'+d+'lexicon-us-en.txt,'+d+'lexicon-zh.txt'),num_threads=2),max_num_sentences=1))
rec=sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=m+'model.int8.onnx',tokens=m+'tokens.txt',num_threads=2)
from pypinyin import lazy_pinyin
def asr16(y):
    y=np.concatenate([np.zeros(4000,np.float32),y,np.zeros(4000,np.float32)])
    s=rec.create_stream();s.accept_waveform(16000,y);rec.decode_stream(s);return s.result.text
def same(got,w):
    if got==w: return True
    g=re.sub(r'\s','',got)
    if g and lazy_pinyin(g)==lazy_pinyin(w): return True   # homophone or pinyin spelled out
    return g==''.join(lazy_pinyin(w))
def extract(tts,w,sid,car='请跟我读，'):
    a=tts.generate(car+w+'。',sid=sid,speed=0.9);x=np.asarray(a.samples,dtype=np.float32);sr=a.sample_rate
    y16=librosa.resample(x,orig_sr=sr,target_sr=16000)
    f=160;e=np.array([np.sqrt(np.mean(y16[i:i+f]**2)) for i in range(0,len(y16)-f,f)]);mx=e.max()
    # candidate cuts: local energy minima after 35% of the clip
    c=[i for i in range(int(len(e)*.35),len(e)-8) if e[i]<=e[i-1] and e[i]<=e[i+1] and e[i]<0.35*mx]
    for i in c:
        if same(asr16(y16[i*f:]),w):
            cut=int(i*f*sr/16000);z=x[cut:]
            nz=np.where(np.abs(z)>0.02*np.abs(z).max())[0];z=z[max(0,nz[0]-int(.02*sr)):nz[-1]+int(.1*sr)]
            return z,sr,True
    return None,sr,False
if __name__=='__main__':
    tts=mk('')
    words=['三','四','书','钱','甜','你','买','上课','什么','他们','一','不','呢','叫','西瓜','姓','二','八','也','那','我们','咖啡','便宜','留学生','朋友']
    ok=0;fail=[]
    for w in words:
        for sid in (3,60):
            z,sr,good=extract(tts,w,sid);ok+=good
            if not good: fail.append((w,sid))
    print(ok,'/',2*len(words),fail)
