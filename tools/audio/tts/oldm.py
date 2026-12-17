import json,os
mp=json.load(open('v2/m/map.json'));OLD=json.load(open('/home/claude/new/old_audio/idx.json'))
os.makedirs('v2/m/old',exist_ok=True);n=0
for k in 'ws':
    B=open(f'/home/claude/new/old_audio/{"words_" if k=="w" else "sent_"}m.mp3','rb').read()
    for key,(o,l) in OLD[k]['m'].items():
        mk=f'{k}|{key}'
        if mk in mp and mp[mk]['e']==0: continue
        fn=f'v2/m/old/{k}_{n}.mp3';open(fn,'wb').write(B[o:o+l]);mp[mk]={'f':fn,'e':0,'sid':-1,'how':'old'};n+=1
json.dump(mp,open('v2/m/map.json','w'),ensure_ascii=False);print('old male kept',n)
