import re
P='/home/claude/hw/site/'
t=open(P+'index.html').read()
def R(a,b,cnt=1):
    global t
    assert t.count(a)==cnt,(a[:90],t.count(a)); t=t.replace(a,b)
# progress model with extra tries
R("const reps=h=>Math.min(TOTAL,(prog[h]&&prog[h].r)||0);",
  "const EXMAX=15;const extra=h=>Math.min(EXMAX,(prog[h]&&prog[h].x)||0);const tgt=h=>TOTAL+extra(h);const reps=h=>Math.min(tgt(h),(prog[h]&&prog[h].r)||0);const isDone=h=>reps(h)>=tgt(h);")
R("const n=W.filter(w=>reps(w.h)>=TOTAL).length","const n=W.filter(w=>isDone(w.h)).length")
# speed
R("let VOICE='f';","let VOICE='f',SLOW=false;try{SLOW=localStorage.getItem('w15-slow')==='1'}catch(e){}\n")
R("const v=VOICE,e=IDX[kind][v][key];","slow=slow||SLOW;const v=VOICE,e=IDX[kind][v][key];")
R('<button data-voice="m" aria-pressed="false">Male</button></div>','<button data-voice="m" aria-pressed="false">Male</button><span style="margin-left:8px">Speed</span> <button data-speed="0" aria-pressed="false">Normal</button><button data-speed="1" aria-pressed="false">Slow</button></div>')
R("setVoice(VOICE);\nfunction render(){","setVoice(VOICE);\nfunction setSpeed(s){SLOW=s;try{localStorage.setItem('w15-slow',s?'1':'0')}catch(e){}document.querySelectorAll('[data-speed]').forEach(b=>b.setAttribute('aria-pressed',(b.dataset.speed=='1')==s))}\ndocument.querySelector('.vsw').addEventListener('click',e=>{const b=e.target.closest('[data-speed]');if(!b)return;setSpeed(b.dataset.speed=='1');const w=W.find(x=>x.h==cur);if(view=='write'&&w)speak(w.h)});setSpeed(SLOW);\nfunction render(){")
R(".vsw button[aria-pressed=true]",".vsw{flex-wrap:wrap}.vsw button[aria-pressed=true]")
# write view using targets
R("if(!cur||!P.find(w=>w.h==cur))cur=(P.find(w=>reps(w.h)<TOTAL)||P[0]).h;\n const w=W.find(x=>x.h==cur),r=reps(w.h),done=r>=TOTAL,",
  "if(!cur||!P.find(w=>w.h==cur))cur=(P.find(w=>!isDone(w.h))||P[0]).h;\n const w=W.find(x=>x.h==cur),r=reps(w.h),T=tgt(w.h),X=extra(w.h),done=r>=T,")
R("""const k=reps(x.h);return `<button class="wb${x.h==cur?' on':''}${k>=TOTAL?' done':''}" data-h="${esc(x.h)}"><span class="zh">${esc(x.h)}</span><small>${k>=TOTAL?'✓ 15':k+'/15'}</small></button>`""",
  """const k=reps(x.h),T2=tgt(x.h);return `<button class="wb${x.h==cur?' on':''}${k>=T2?' done':''}" data-h="${esc(x.h)}"><span class="zh">${esc(x.h)}</span><small>${k>=T2?'✓ '+T2:k+'/'+T2}</small></button>`""")
R("""<p class="tip">${done?'You finished all 15.""","""${lessonBanner()}<p class="tip">${done?'You finished all your tries.""")
R("""<div class="dots">${Array.from({length:TOTAL},""","""<div class="dots">${Array.from({length:T},""")
R("""<div style="font-weight:800">${done?'15 of 15 done':`Write ${r+1} of 15`}</div>""","""<div style="font-weight:800">${done?`${T} of ${T} done`:`Write ${r+1} of ${T}`}${X?` <span class="xtra">15 + ${X} extra for mistakes</span>`:''}</div>""")
R("A try counts when both the characters and the pinyin are right.","A try counts when both the characters and the pinyin are right. Every wrong stroke adds one more try (up to 15 extra).")
R("const t=++tok,w=W.find(x=>x.h==cur),r=reps(w.h),st=stage(r>=TOTAL?10:r),box=$('bx');","const t=++tok,w=W.find(x=>x.h==cur),r=reps(w.h),st=stage(r>=tgt(w.h)?10:r),box=$('bx');")
R("rs={w:w.h,h:false,p:keepPy,miss:0,n,end:0};","rs={w:w.h,h:false,p:keepPy,miss:0,mh:0,n,end:0};")
R("onMistake:()=>{if(t===tok)rs.miss++},onComplete:()=>{if(--left===0&&t===tok){rs.h=true;","onMistake:()=>{if(t===tok){rs.miss++;rs.mh++}},onComplete:()=>{if(--left===0&&t===tok){rs.h=true;")
R("if(rs.h&&rs.p&&!rs.end){rs.end=1;repDone(w,rs.miss,rs.n)}","if(rs.h&&rs.p&&!rs.end){rs.end=1;repDone(w,rs.miss,rs.n,rs.mh)}")
L=t.split('\n');s=next(i for i,l in enumerate(L) if l.startswith('function repDone('));e=next(i for i,l in enumerate(L) if l.startswith('/* ---------- QUIZ'))
L[s:e]=r'''function repDone(w,miss,n,mh){
 const p=prog[w.h]||{r:0,m:0,x:0};const was=p.r||0,wasDone=isDone(w.h);
 let added=0;if(!wasDone){p.r=was+1;const before=extra(w.h);p.x=(p.x||0)+mh;prog[w.h]=p;added=extra(w.h)-before}
 p.m=(p.m||0)+miss;prog[w.h]=p;save();meter();
 const T=tgt(w.h),nowDone=!wasDone&&isDone(w.h),good=miss<=n;
 say((miss?`${miss} mistake${miss>1?'s':''}. `:'Perfect! ')+(added?`+${added} extra tr${added>1?'ies':'y'}. `:'')+(nowDone?`${T} of ${T} — word mastered!`:(good?'Next try…':'Watch it once more…')),good?'ok':'no');
 const t=tok;
 setTimeout(()=>{if(t!==tok)return;
  if(nowDone){const P=pool(),nx=P.find(x=>!isDone(x.h));if(nx)cur=nx.h;render();return}
  rs=null;tok++;chips();renderWrite(!good)},1300);
}
function lessonBanner(){if(queue||!lesson)return'';const P=W.filter(w=>w.l==lesson);if(!P.every(w=>isDone(w.h)))return'';
 return `<div class="banner">Lesson ${lesson} finished! Check what you remember: <button class="btn" data-lc="${lesson}">Take the Lesson ${lesson} check</button></div>`}'''.split('\n')
t='\n'.join(L)
R("""const on=document.querySelector('.wb.on');
 if(on){""","""$('main').querySelectorAll('[data-lc]').forEach(b=>b.onclick=()=>startLC(+b.dataset.lc));
 const on=document.querySelector('.wb.on');
 if(on){""")
R("""if(p&&p.r>=TOTAL)p.r=10""","""if(p&&isDone(h))p.r=Math.max(0,tgt(h)-5)""")
R("""Words you miss go into a "My mistakes" list to write 15 times.</p><button class="btn" id="go">Start quiz</button></div>`;$('go').onclick=()=>{newQuiz();renderQuiz()};return}""",
  """Words you miss go into a "My mistakes" list to write 15 times.</p><button class="btn" id="go">Start quiz</button></div>
 <div class="q panel" style="margin-top:16px"><h2>Lesson check</h2><p>Every word in the lesson, one by one. You see only the English: write the characters and type the pinyin from memory, with no hints. A word counts as remembered if you write it with at most one wrong stroke per character and get the pinyin right on the first try.</p><div class="row">${[1,2,3,4,5,6].map(l=>`<button class="btn alt" data-lc="${l}">Lesson ${l}${lcBest(l)}</button>`).join('')}</div></div>`;
 $('go').onclick=()=>{newQuiz();renderQuiz()};$('main').querySelectorAll('[data-lc]').forEach(b=>b.onclick=()=>startLC(+b.dataset.lc));return}""")
R("if(qz.i>=qz.list.length)return endQuiz();","if(qz.lc)return renderLC();\n if(qz.i>=qz.list.length)return endQuiz();")
R("/* ---------- LIST ---------- */",open('/home/claude/hw/lc.js').read()+"\n/* ---------- LIST ---------- */")
R(".msg.ok{color:var(--ok)}.msg.no{color:var(--bad)}",".msg.ok{color:var(--ok)}.msg.no{color:var(--bad)}\n.xtra{font-size:13px;font-weight:700;color:var(--bad);background:var(--badbg);border-radius:6px;padding:2px 8px;margin-left:6px}\n.banner{background:var(--okbg);border:2px solid var(--ok);border-radius:12px;padding:12px;margin:10px 0;font-weight:700;display:flex;flex-wrap:wrap;gap:10px;align-items:center}\n.pyrow input.badin{border-color:var(--bad);background:var(--badbg)}")
R("three everyday example sentences in a natural Mandarin voice, female or male","three everyday example sentences in a natural Mandarin voice, female or male, at normal or slow speed. Wrong strokes add extra tries, and each lesson ends with a no-hints check: English shown, write the Hanzi and pinyin")
open(P+'index.html','w').write(t)
open(P+'test.html','w').write(t.replace("https://cdn.jsdelivr.net/npm/hanzi-writer@3.7.3/dist/hanzi-writer.min.js","hw.js"))
print('patched')
