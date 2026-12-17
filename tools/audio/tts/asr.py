import sherpa_onnx,json,re,subprocess,numpy as np,difflib,sys
m='sherpa-onnx-paraformer-zh-small-2024-03-09/'
rec=sherpa_onnx.OfflineRecognizer.from_paraformer(paraformer=m+'model.int8.onnx',tokens=m+'tokens.txt',num_threads=2)
items=json.load(open('items.json'))
han=lambda s:re.sub(r'[^一-鿿]','',s)
res=[]
for n,(k,key) in enumerate(items):
    for v in 'fm':
        fn=f'clips2/{k}_{v}_{n}.mp3'
        pcm=subprocess.run(['ffmpeg','-v','error','-i',fn,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
        x=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
        x=np.concatenate([np.zeros(4000,np.float32),x,np.zeros(4000,np.float32)])
        s=rec.create_stream(); s.accept_waveform(16000,x); rec.decode_stream(s)
        got=han(s.result.text); want=han(key)
        r=difflib.SequenceMatcher(None,got,want).ratio()
        res.append((r,k,v,key,got,len(x)/16000))
json.dump(res,open('asr2.json','w'),ensure_ascii=False)
res.sort()
print('exact',sum(1 for r in res if r[4]==han(r[3])),'of',len(res))
for r in res[:60]: print(round(r[0],2),r[1],r[2],r[3],'->',r[4],round(r[5],1))
