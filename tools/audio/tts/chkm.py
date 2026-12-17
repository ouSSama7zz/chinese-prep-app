import json,subprocess,re,io,sys
import numpy as np,soundfile as sf,sherpa_onnx as so
from pypinyin import pinyin,Style
P='sherpa-onnx-paraformer-zh-small-2024-03-09/'
rec=so.OfflineRecognizer.from_paraformer(paraformer=P+'model.int8.onnx',tokens=P+'tokens.txt',num_threads=1)
D=json.load(open('/home/claude/new/site/data.json'));I=D['IDX']
isH=lambda c:'一'<=c<='鿿';han=lambda s:''.join(c for c in s if isH(c))
tp=lambda s:[x[0] for x in pinyin(han(s),style=Style.TONE3,neutral_tone_with_five=True)]
tl=lambda s:[re.sub(r'\d','',x) for x in tp(s)]
def dec(b):
    r=subprocess.run(['ffmpeg','-v','error','-i','-','-ac','1','-ar','16000','-f','wav','-'],input=b,capture_output=True);y,sr=sf.read(io.BytesIO(r.stdout),dtype='float32');return y
def asr(y):
    y=np.concatenate([np.zeros(4000,np.float32),y,np.zeros(4000,np.float32)]);s=rec.create_stream();s.accept_waveform(16000,y);rec.decode_stream(s);return s.result.text
bad={'w':[],'s':[]}
for k,fn in [('w','words_m.mp3'),('s','sent_m.mp3')]:
    B=open('/home/claude/new/site/'+fn,'rb').read()
    for key,(o,l) in I[k]['m'].items():
        g=asr(dec(B[o:o+l]));g2=re.sub(r'\s','',g)
        if han(g2): ok= tp(g2)==tp(key)
        else: ok= g2==''.join(tl(key))  # spelled pinyin, no tone info
        if not ok: bad[k].append([key,g])
json.dump(bad,open('badm.json','w'),ensure_ascii=False)
print(len(bad['w']),len(bad['s']));print(bad['w'][:30]);print(bad['s'][:20])
