import json,sys
sys.path.insert(0,'/home/claude/new');sys.path.insert(0,'/home/claude/tts')
import speak2
from autopy import to_pinyin
import pron
D=json.load(open('data_S.json'));B=D['BANK']
P=lambda h:to_pinyin(h,names=['大卫','尼克','南昌','丹吉尔','摩洛哥','英国','美国'])
B['SHORT']=B['QA']+[[q,P(q),m,P(m),e,k] for q,m,e,k in speak2.SHORT_EXTRA]
B['LONG']=[[q,P(q),e,hint,[[h,P(h),en] for h,en in lines],kw] for q,e,hint,lines,kw in speak2.LONG]
B['PRES']=[]  # waiting for the teacher's 10 official topics
json.dump(D,open('data_S.json','w'),ensure_ascii=False,separators=(',',':'))
bad=[];J={'w':{},'s':{}}
I=json.load(open('site/data.json'))['IDX']
def add(h,p):
    if not pron.align(h,p): bad.append((h,p))
    if h not in I['s']['f']: J['s'][h]=p
for x in B['SHORT']: add(x[0],x[1]);add(x[2],x[3])
for x in B['LONG']:
    add(x[0],x[1])
    for h,p,e in x[4]: add(h,p)
for x in B['PRES']:
    add(x[0],x[1])
    for h,p,e in x[4]: add(h,p)
json.dump(J,open('/home/claude/tts/jobs_S2.json','w'),ensure_ascii=False)
print('bad',bad,'new audio',len(J['s']))
for x in B['PRES'][5][4][:3]: print(x)
