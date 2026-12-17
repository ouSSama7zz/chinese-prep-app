import sherpa_onnx,numpy as np,json,subprocess
m='sherpa-onnx-paraformer-zh-small-2024-03-09/'
rec=sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=m+'model.int8.onnx',tokens=m+'tokens.txt',num_threads=2)
idx=json.load(open('/home/claude/hw/aidx.json'));b=open('/home/claude/hw/site/words.mp3','rb').read()
ok=0;outs=[]
for w in ['三','四','书','钱','西瓜','甜','你','买','老师','苹果','便宜','一共']:
    o,l=idx[w];open('/tmp/b.mp3','wb').write(b[o:o+l])
    pcm=subprocess.run(['ffmpeg','-v','error','-i','/tmp/b.mp3','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    x=np.frombuffer(pcm,np.int16).astype(np.float32)/32768;x=np.concatenate([np.zeros(4000,np.float32),x,np.zeros(4000,np.float32)])
    s=rec.create_stream();s.accept_waveform(16000,x);rec.decode_stream(s);outs.append((w,s.result.text));ok+=w in s.result.text
print(ok,outs)
