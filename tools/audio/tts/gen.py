import sherpa_onnx,sys,soundfile as sf,numpy as np
d='kokoro-multi-lang-v1_1/'
cfg=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(kokoro=sherpa_onnx.OfflineTtsKokoroModelConfig(model=d+'model.onnx',voices=d+'voices.bin',tokens=d+'tokens.txt',data_dir=d+'espeak-ng-data',dict_dir=d+'dict',lexicon=d+'lexicon-us-en.txt,'+d+'lexicon-zh.txt'),num_threads=2),rule_fsts=d+'date-zh.fst,'+d+'phone-zh.fst,'+d+'number-zh.fst',max_num_sentences=1)
tts=sherpa_onnx.OfflineTts(cfg)
print('speakers',tts.num_speakers,'sr',tts.sample_rate)
import librosa
for sid in [3,10,40,58,60,80,102]:
    a=tts.generate('我想买一个西瓜，一共多少钱？',sid=sid,speed=1.0)
    x=np.array(a.samples); sf.write(f'/tmp/v{sid}.wav',x,a.sample_rate)
    f0,_,_=librosa.pyin(x,fmin=60,fmax=400,sr=a.sample_rate)
    print(sid,round(len(x)/a.sample_rate,2),'F0',round(float(np.nanmedian(f0)),1))
