import json,sys
sys.path.insert(0,'/home/claude/new')
import speak
from pypinyin import lazy_pinyin,Style
L=json.load(open('/home/claude/new/site/data.json'))
LS=L['SENT']
TP={6:['这些苹果上有字','Zhèxiē píngguǒ shang yǒu zì','Characters on the apples'],7:['这儿的水能喝吗','Zhèr de shuǐ néng hē ma','Can I drink the water here?'],
    8:['你哪天来北京','Nǐ nǎ tiān lái Běijīng','Which day will you come to Beijing?'],9:['你怎么了','Nǐ zěnme le','What\'s wrong with you?']}
LIB=[];seen={}
for h,p,e,pos,l,c in speak.W:
    if h in seen: seen[h]['also'].append(l);continue
    w={'h':h,'p':p,'e':e,'l':l,'c':c,'pos':pos,'ic':None,'also':[]};seen[h]=w;LIB.append(w)
SENT={}
for w in LIB:
    s=speak.SENT.get(w['h']) or LS.get(w['h'])
    if s: SENT[w['h']]=[list(x) for x in s]
miss=[w['h'] for w in LIB if w['h'] not in SENT];print('no sentences:',miss)
BANK={'TEXTS':{str(k):v for k,v in speak.TEXTS.items()},'QA':speak.QA,'PIC':speak.PIC,'DIA':speak.DIA,'TALK':speak.TALK}
D={'LIB':LIB,'SENT':SENT,'NOTES':{str(k):v for k,v in speak.NOTES.items()},'TITLES':{str(k):v for k,v in TP.items()},'BANK':BANK}
json.dump(D,open('/home/claude/new/data_S.json','w'),ensure_ascii=False,separators=(',',':'))
# audio jobs: pinyin per text
P={}
def ad(h,p):
    if h not in P or not P[h]: P[h]=p
jw={};js={}
for w in LIB: jw[w['h']]=w['p']
for v in SENT.values():
    for h,p,e in v: js[h]=p
for v in speak.TEXTS.values():
    for s,h,p,e in v: js[h]=p
for q in speak.QA: js[q[0]]=q[1]; js[q[2]]=q[3]
for q in speak.PIC: js[q[1]]=q[2]
for q in speak.DIA: js[q[0]]=q[1]; js[q[2]]=q[3]
for t in speak.TALK:
    for h,p,e in t[3]: js[h]=p
json.dump({'w':jw,'s':js},open('/home/claude/tts/jobs_S_all.json','w'),ensure_ascii=False)
print(len(LIB),'words',len(jw),'sent jobs',len(js))
