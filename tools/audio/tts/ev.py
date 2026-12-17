import sherpa_onnx as so, numpy as np, librosa, json, sys, re, time
import speechmos.dnsmos as dm
from pypinyin import pinyin, Style
P='sherpa-onnx-paraformer-zh-small-2024-03-09/'
rec=so.OfflineRecognizer.from_paraformer(paraformer=P+'model.int8.onnx',tokens=P+'tokens.txt',num_threads=2)
def asr(y,sr):
    y=librosa.resample(y,orig_sr=sr,target_sr=16000)
    y=np.concatenate([np.zeros(4000,np.float32),y,np.zeros(4000,np.float32)])
    s=rec.create_stream();s.accept_waveform(16000,y);rec.decode_stream(s);return s.result.text
han=lambda s:re.sub(r'[^一-鿿]','',s)
def py(s): return [x[0] for x in pinyin(han(s),style=Style.TONE3,neutral_tone_with_five=True)]
def ed(a,b):
    D=list(range(len(b)+1))
    for i in range(1,len(a)+1):
        p=D[:];D[0]=i
        for j in range(1,len(b)+1): D[j]=min(p[j]+1,D[j-1]+1,p[j-1]+(a[i-1]!=b[j-1]))
    return D[-1]
def score(y,sr,text):
    g=asr(y,sr);t=py(text);e=ed(py(g),t)/max(1,len(t))
    m=dm.run(librosa.resample(y,orig_sr=sr,target_sr=16000),16000)
    return 1-e,m['ovrl_mos'],m['sig_mos']
SENT=json.load(open('/home/claude/new/site/data.json'))['SENT']
allS=[s[0] for v in SENT.values() for s in v]
import random;random.seed(1);TEST=random.sample(allS,int(sys.argv[2]) if len(sys.argv)>2 else 10)
D='kokoro-multi-lang-v1_1/'
def kok():
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=D+'model.onnx',voices=D+'voices.bin',tokens=D+'tokens.txt',data_dir=D+'espeak-ng-data',dict_dir=D+'dict',lexicon='extra.txt,'+D+'lexicon-us-en.txt,'+D+'lexicon-zh.txt'),num_threads=2),max_num_sentences=1))
def vits(d,m,lex='lexicon.txt'):
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=d+m,lexicon=d+lex,tokens=d+'tokens.txt',dict_dir=d+'dict'),num_threads=2),rule_fsts=f'{d}phone.fst,{d}date.fst,{d}number.fst',max_num_sentences=1))
def run(tts,sid,speed=0.9,tag=''):
    R=[]
    for t in TEST:
        a=tts.generate(t,sid=sid,speed=speed);y=np.asarray(a.samples,np.float32)
        R.append(score(y,a.sample_rate,t))
    R=np.array(R);print(tag,sid,'acc %.3f ovrl %.2f sig %.2f'%tuple(R.mean(0)),flush=True)
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='kok':
        t=kok()
        for sid in range(int(sys.argv[3]),103): run(t,sid,tag='kok')
    elif mode=='other':
        run(kok(),3,tag='kok');run(kok(),60,tag='kok')
        run(vits('vits-melo-tts-zh_en/','model.onnx'),0,1.0,'melo')
        run(vits('vits-zh-hf-fanchen-C/','vits-zh-hf-fanchen-C.onnx'),0,1.0,'fanC')
        run(vits('vits-zh-hf-fanchen-wnj/','vits-zh-hf-fanchen-wnj.onnx'),0,1.0,'wnj')
        d='matcha-icefall-zh-baker/'
        t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(matcha=so.OfflineTtsMatchaModelConfig(acoustic_model=d+'model-steps-3.onnx',vocoder='vocos-22khz-univ.onnx',lexicon=d+'lexicon.txt',tokens=d+'tokens.txt',dict_dir=d+'dict'),num_threads=2),rule_fsts=f'{d}phone.fst,{d}date.fst,{d}number.fst',max_num_sentences=1))
        run(t,0,1.0,'baker')
