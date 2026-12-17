import sherpa_onnx,json,subprocess,numpy as np
m='sherpa-onnx-paraformer-zh-small-2024-03-09/'
rec=sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=m+'model.int8.onnx',tokens=m+'tokens.txt',num_threads=2)
W=json.load(open('/home/claude/hw/words.json'));R={'f':[],'m':[]}
for n,w in enumerate(W):
    for v in 'fm':
        pcm=subprocess.run(['ffmpeg','-v','error','-i',f'wclips/{v}_{n}.mp3','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
        x=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
        f=160;e=np.array([np.sqrt(np.mean(x[i:i+f]**2)) for i in range(0,len(x)-f,f)])
        x=np.concatenate([np.zeros(4000,np.float32),x,np.zeros(4000,np.float32)])
        s=rec.create_stream();s.accept_waveform(16000,x);rec.decode_stream(s);R[v].append((w['h'],s.result.text,round(len(x)/16000-.5,2)))
for v in 'fm':
    ok=sum(a==b for a,b,_ in R[v]);inn=sum(a in b for a,b,_ in R[v])
    print(v,'exact',ok,'contains',inn,'of',len(W)); print([ (a,b) for a,b,_ in R[v] if a!=b])
