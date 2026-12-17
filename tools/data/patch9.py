import re
src='/home/claude/hw/site/index.html'
t=open(src).read()
def R(a,b,cnt=1):
    global t
    assert t.count(a)==cnt,(a[:100],t.count(a)); t=t.replace(a,b)
L=t.split('\n')
# data lines -> declarations
i=next(i for i,l in enumerate(L) if l.startswith('const W=['));L[i]='let W=[],LIB=[],NOTES={},TITLES={},MOCK=null;'
i=next(i for i,l in enumerate(L) if l.startswith('const IDX='));L[i]="let IDX={w:{f:{},m:{}},s:{f:{},m:{}}},SENT={};"
t='\n'.join(L)
R('<title>Write it 15 times — Lessons 1–6</title>','<title>听力 Exam prep — Lessons 1–9</title>')
t=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="A Chinese listening exam trainer for an elementary listening course, Lessons 1–9: a day-by-day revision plan, an illustrated word library with audio, notes and example sentences, write-each-word-15-times practice with stroke order and pinyin, lesson checks, and a 7-part mock listening exam with syllables, words, pictures, sentences, questions and dialogues in a female and male Mandarin voice. Red-and-white study app.">',t,count=1)
R('''<div><h1><span class="zh">写字</span>Write it 15 times</h1><div class="sub">Lessons 1–6 · 94 words · write the characters, type the pinyin</div></div>''',
  '''<div><h1><span class="zh">听力</span>Exam prep</h1><div class="sub">初级听力 I · Lessons 1–9 · listening exam Thursday 17 December</div></div>''')
R(''' <button data-v="write" aria-current="true">Write ×15</button>
 <button data-v="quiz" aria-current="false">Quiz</button>
 <button data-v="list" aria-current="false">Word list</button>''',''' <button data-v="plan" aria-current="true">Plan</button>
 <button data-v="lib" aria-current="false">Library</button>
 <button data-v="write" aria-current="false">Write ×15</button>
 <button data-v="quiz" aria-current="false">Quizzes</button>
 <button data-v="mock" aria-current="false">Mock exam</button>''')
R("let S=null,prog={},lesson=0,view='write',","let S=null,prog={},lesson=0,view='plan',")
# play with voice + fallback
R("async function play(kind,key,slow,quiet){slow=slow||SLOW;const v=VOICE,e=IDX[kind][v][key];if(!e||!AU.el)return false;",
  "async function play(kind,key,slow,quiet,voice){slow=slow||SLOW;let v=voice||VOICE,e=IDX[kind][v][key];if(!e){v=v=='f'?'m':'f';e=IDX[kind][v][key]}if(!e||!AU.el)return false;")
R("loadB('w',VOICE);loadB('s',VOICE);","")
# chips: 1..9, hidden on plan/mock
R(" const ls=[0,1,2,3,4,5,6];"," const ls=[0,1,2,3,4,5,6,7,8,9];$('chips').parentElement.hidden=(view=='plan'||view=='mock');")
R("Lessons 1–6'}: pick the meaning","Lessons 1–9'}: pick the meaning")
R("${[1,2,3,4,5,6].map(l=>`<button class=\"btn alt\" data-lc=","${[1,2,3,4,5,6,7,8,9].map(l=>`<button class=\"btn alt\" data-lc=")
R("Lessons 1–6'}: ${P.length} words","Lessons 1–9'}: ${P.length} words")
R("document.querySelector('nav').addEventListener('click',e=>{const b=e.target.closest('[data-v]');if(!b)return;view=b.dataset.v;document.querySelectorAll('nav button').forEach(x=>x.setAttribute('aria-current',x==b));qz=null;render()});",
  "document.querySelector('nav').addEventListener('click',e=>{const b=e.target.closest('[data-v]');if(!b)return;tok++;try{AU.el.pause()}catch(x){}view=b.dataset.v;document.querySelectorAll('nav button').forEach(x=>x.setAttribute('aria-current',x==b));qz=null;mk=null;render()});")
R("function render(){tok++;chips();if(view=='write')renderWrite();else if(view=='quiz')renderQuiz();else renderList()}",
  open('/home/claude/new/views.js').read()+"\nfunction render(){tok++;chips();if(view=='write')renderWrite();else if(view=='quiz')renderQuiz();else if(view=='lib')renderLib();else if(view=='mock')renderMock();else renderPlan();window.scrollTo(0,0)}")
R("fetch('strokes.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{S=d;if(!window.HanziWriter)throw 1;meter();render()})",
  "Promise.all([fetch('strokes.json').then(r=>{if(!r.ok)throw 0;return r.json()}),fetch('data.json').then(r=>{if(!r.ok)throw 0;return r.json()})]).then(([d,D])=>{S=d;LIB=D.LIB;SENT=D.SENT;NOTES=D.NOTES;TITLES=D.TITLES;MOCK=D.MOCK;IDX=D.IDX;W=LIB.filter(w=>w.c!='pic').map(w=>({l:w.l,h:w.h,p:w.p,e:w.e}));loadB('w',VOICE);if(!window.HanziWriter)throw 1;meter();render()})")
R("<main class=\"wrap\" id=\"main\"><p>Loading stroke data…</p></main>","<main class=\"wrap\" id=\"main\"><p>Loading the word library…</p></main>")
R('<script src="https://cdn.jsdelivr.net/npm/hanzi-writer@3.7.3/dist/hanzi-writer.min.js"></script>','<style>\n'+open('/home/claude/new/views.css').read()+'\n</style>\n<script src="https://cdn.jsdelivr.net/npm/hanzi-writer@3.7.3/dist/hanzi-writer.min.js"></script>\n<script src="icons.js"></script>')
R("qz={lc:l,list:shuffle(W.filter(w=>w.l==l)),i:0,res:[]};","qz={lc:l,list:shuffle(W.filter((w,i,a)=>w.l==l&&a.findIndex(x=>x.l==l&&x.e==w.e)==i)),i:0,res:[]};")
R("localStorage.setItem('w15-voice',v)}catch(e){}loadB('w',v);loadB('s',v);","localStorage.setItem('w15-voice',v)}catch(e){}loadB('w',v);")
open('/home/claude/new/site/index.html','w').write(t)
print('ok')
