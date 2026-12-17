import sherpa_onnx,numpy as np,re,sys
d='kokoro-multi-lang-v1_1/';m='sherpa-onnx-paraformer-zh-small-2024-03-09/'
tts=sherpa_onnx.OfflineTts(sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon='extra.txt,'+d+'lexicon-us-en.txt,'+d+'lexicon-zh.txt'),num_threads=2),max_num_sentences=1))
rec=sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=m+'model.int8.onnx',tokens=m+'tokens.txt',num_threads=2)
import librosa
def asr(x,sr):
    y=librosa.resample(np.array(x,dtype=np.float32),orig_sr=sr,target_sr=16000)
    y=np.concatenate([np.zeros(4000,np.float32),y,np.zeros(4000,np.float32)])
    s=rec.create_stream();s.accept_waveform(16000,y);rec.decode_stream(s);return s.result.text
words=['三','四','书','钱','西瓜','甜','你','买']
for fmt in ['{w}。','{w}','{w}，{w}。','{w}！']:
    ok=0;outs=[]
    for w in words:
        for sid in (3,60):
            a=tts.generate(fmt.format(w=w),sid=sid,speed=0.9)
            t=asr(a.samples,a.sample_rate); outs.append(t); ok+= (w in t)
    print(fmt,ok,'/',2*len(words),outs)
