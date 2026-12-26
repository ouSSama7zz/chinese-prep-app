"""Step 1 of the build: src/app/* -> dist/artifact/index.html (the Claude-artifact version).
Run from anywhere:  python build/patch.py   (or just: python build/build.py)
Every R(a, b) replaces an exact piece of src/app/base.html and checks how many times it was found,
so a change in base.html that breaks a replacement stops the build with a clear error."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(ROOT, 'src', 'app') + os.sep
os.makedirs(os.path.join(ROOT, 'dist', 'artifact'), exist_ok=True)
import re
t = open(APP + 'base.html', encoding='utf-8').read()
def R(a, b, cnt=1):
    global t
    assert t.count(a) == cnt, (a[:120], t.count(a)); t = t.replace(a, b)

R('<title>听力 Exam prep — Lessons 1–9</title>', '<title>中文 Exam prep — Listening · Speaking · Reading · Comprehensive</title>')
t = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="A Chinese exam trainer for four subjects — listening, speaking, reading and comprehensive Chinese: day-by-day revision plans by exam date, illustrated word libraries with teacher-voice audio (normal and slow) and three everyday sentences per word, write-each-word-15-times practice, lesson checks, speaking practice with speech checking, scored mock exams for each subject and a weak-areas report.">', t)
R('</div></header>', '</div><div class="wrap"><div class="subj" id="subj" role="group" aria-label="Subject"></div></div></header>')
R(' <button data-v="mock" aria-current="false">Mock exam</button>',
  ' <button data-v="track" aria-current="false">Tracker</button>\n <button data-v="speak" data-only="S" aria-current="false" hidden>Speak</button>\n <button data-v="dlg" data-only="LSRCH" aria-current="false">Dialogues</button>\n <button data-v="mock" aria-current="false">Mock exam</button>\n <button data-v="weak" aria-current="false">Weak areas</button>\n <button data-v="cal" aria-current="false">Calendar</button>\n <button data-v="me" aria-current="false">Dashboard</button>')
# audio: true slow clips + new bundle names
R("function loadB(kind,v){const k=kind+v;if(!AU.buf[k])AU.buf[k]=fetch((kind=='w'?'words_':'sent_')+v+'.mp3')",
  "const BN={w:'a2_words_',ws:'a2_wslow_',s:'a2_sent_',ss:'a2_sslow_'};\nfunction loadB(kind,v,c){if(c==null){const n=(IDX.n&&IDX.n[kind+v])||0;return Promise.all(Array.from({length:n},(_,i)=>loadB(kind,v,i))).then(a=>a.every(Boolean)?a:null)}const k=kind+v+c;if(!AU.buf[k])AU.buf[k]=fetch(BN[kind]+v+'_'+c+'.mp3')")
R("async function play(kind,key,slow,quiet,voice){slow=slow||SLOW;let v=voice||VOICE,e=IDX[kind][v][key];if(!e){v=v=='f'?'m':'f';e=IDX[kind][v][key]}if(!e||!AU.el)return false;",
  "async function play(kind,key,slow,quiet,voice){slow=slow||SLOW;let v=voice||VOICE;const lk=(k,vv)=>IDX[k]&&IDX[k][vv]&&IDX[k][vv][key];let e=null,r=1;\n {const o=kind=='s'?'w':kind=='w'?'s':'';if(o&&!lk(kind,'f')&&!lk(kind,'m')&&(lk(o,'f')||lk(o,'m')))kind=o}\n if(slow&&lk(kind+'s',v)){e=lk(kind+'s',v);kind=kind+'s'}else{e=lk(kind,v);if(!e){v=v=='f'?'m':'f';if(slow&&lk(kind+'s',v)){e=lk(kind+'s',v);kind=kind+'s'}else e=lk(kind,v)}if(e&&slow&&kind.length==1)r=0.75}\n if(!e||!AU.el)return false;")
R(" const b=await loadB(kind,v);if(!b)"," const b=await loadB(kind,v,e[2]||0);if(!b)")
R("const a=AU.el;try{a.pause()}catch(x){}a.src=AU.url[k];const r=slow?0.7:1;", "const a=AU.el;try{a.pause()}catch(x){}a.src=AU.url[k];")
# chips from the subject's lessons
R(" const ls=[0,1,2,3,4,5,6,7,8,9];$('chips').parentElement.hidden=(view=='plan'||view=='mock');",
  " const ls=[0,...LS()];$('chips').parentElement.hidden=(view=='plan'||view=='mock'||view=='weak'||view=='cal'||view=='me');")
R("aria-pressed=\"${!queue&&lesson==l}\">${l?l:'All'}</button>", "aria-pressed=\"${!queue&&lesson==l}\">${l?CHL(l):'All'}</button>")
R("lesson?'Lesson '+lesson:'Lessons 1–9'}: pick the meaning", "lesson?'Lesson '+lesson:'all lessons'}: pick the meaning")
R("${[1,2,3,4,5,6,7,8,9].map(l=>`<button class=\"btn alt\" data-lc=", "${LS().map(l=>`<button class=\"btn alt\" data-lc=")
R("lesson?'Lesson '+lesson:'Lessons 1–9'}: ${P.length} words", "lesson?'Lesson '+lesson:'All lessons'}: ${P.length} words")
R("const ls=lesson?[lesson]:[1,2,3,4,5,6,7,8,9],q=libQ", "const ls=lesson?[lesson]:LS(),q=libQ")
t = t.replace("prog['#lc'+l]", "prog[LCK(l)]")
R("const key='#lc'+l,pb=prog[key]", "const key=LCK(l),pb=prog[key]")
R("m:mk.mode=='full'?'Full mock':'Part '+mk.part+(mk.exam?' exam':' practice')});prog['#mock']",
  "m:mk.mode=='full'?'Full mock':'Part '+mk.part+(mk.exam?' exam':' practice'),pt:[1,2,3,4,5,6,7].map(p=>{const X=R.filter(r=>r.it.part==p);return X.length?{p,n:X.length,s:X.filter(r=>r.ok).length}:null}).filter(Boolean)});prog['#mock']")
t=t.replace("Promise.all([loadB('s','f'),loadB('s','m'),loadB('w','f'),loadB('w','m')])","preL()")
R("const CAT={core:'Word',", "const CAT={extra:'Text word',ex:'Example character',core:'Word',")
R("'<p class=\"tip\">A picture word from the “I know it too” section: learn to recognise it when you hear it.</p>'", "(SUBJ=='L'?'<p class=\"tip\">A picture word from the “I know it too” section: learn to recognise it when you hear it.</p>':'<p class=\"tip\">An example character for this lesson — learn to recognise it.</p>')")
R("${grp(['name','cls'],'Names and classroom phrases','专名 · 课堂用语')}",
  "${grp(['extra'],'Also in the texts','课文词语')}${grp(['ex'],'Example characters','例字 · recognise these')}${grp(['name','cls'],'Names and classroom phrases','专名 · 课堂用语')}")
R("${!q&&N.length?`<details class=\"notes\"${lesson?' open':''}><summary>How this lesson is tested — grammar and listening traps</summary>",
  "${!q&&N.length?`<details class=\"notes\"${lesson?' open':''}><summary>${SUBJ=='L'?'How this lesson is tested — grammar and listening traps':SUBJ=='S'?'Speaking patterns and pronunciation traps':'Key points of this lesson'}</summary>")
# --- adjustable writing count (default 15, 1–50, saved per phone and synced with the account) ---
R("const TOTAL=15,KEY='write15-v1';", "let TOTAL=10;try{const n=parseInt(localStorage.getItem('w15-reps'),10);if(n>=1&&n<=50)TOTAL=n}catch(e){}\nconst KEY='write15-v1';")
R("function stage(r){\n if(r<5)return{n:'Trace'", "function stage(r,T){T=T||TOTAL;const A=Math.max(1,T-2),B=A; // guide shown until the last 2 tries\n if(r<A)return{n:'Trace'")
R(" if(r<10)return{n:'Guided'", " if(r<B)return{n:'Guided'")
R("st=stage(done?10:r)", "st=stage(done?T:r,T)")
R("${lessonBanner()}<p class=\"tip\">${done?'You finished all your tries.", "${repsBar()}${lessonBanner()}<p class=\"tip\">${done?'You finished all your tries.")
# --- recommended study time on every plan step + a total per day ---
R("""<h3>${d.t}${isT?' <span class="tag">Today</span>':''}</h3><p class="tip">${d.f}</p>""",
  """<h3>${d.t}${isT?' <span class="tag">Today</span>':''}${dayTag(d.items.map(it=>estMin(it[0],it[1])))}</h3><p class="tip">${d.f}</p>""")
R("""<span>${esc(it[1])}</span><button class="btn sm alt" data-go="${it[0]}">Open</button>""",
  """<span>${esc(it[1])}${estTag(it[0],it[1])}</span><button class="btn sm alt" data-go="${it[0]}">Open</button>""")
R("""<p class="tip">Thursday 17 December. Start today with Lesson 1 and follow one day at a time — each step opens the right practice.</p>""",
  """<p class="tip">Thursday 17 December. Start today with Lesson 1 and follow one day at a time — each step opens the right practice.</p>${estNote()}""")
# --- mistakes: a mistake adds 1 extra try, once per word (owner's request, 24 Dec 2026; it was 5) ---
R("const EXMAX=15;const extra=h=>Math.min(EXMAX,(prog[h]&&prog[h].x)||0);", "const EXMAX=1;const extra=h=>((prog[h]&&prog[h].x)||0)>0?EXMAX:0;")
R("Every wrong stroke adds one more try (up to 15 extra).", "If you make a mistake, you write the word 1 more time — only once.")
R('<span class="xtra">15 + ${X} extra for mistakes</span>', '<span class="xtra">${TOTAL} + ${X} extra for a mistake</span>')
# --- "I already know this word": mark as mastered without writing it (undo available) ---
R("const isDone=h=>reps(h)>=tgt(h);", "const isKnown=h=>!!(prog[h]&&prog[h].k);const isDone=h=>isKnown(h)||reps(h)>=tgt(h);")
R("done=r>=T,", "done=isDone(w.h),")
R("${k>=T2?' done':''}", "${isDone(x.h)?' done':''}")
R("${k>=T2?'✓ '+T2:k+'/'+T2}", "${isKnown(x.h)?'✓ known':k>=T2?'✓ '+T2:k+'/'+T2}")
R("<span class=\"stage\">${done?'Mastered · extra practice':st.n}</span></div>", "<span class=\"stage\">${isKnown(w.h)?'Already known':done?'Mastered · extra practice':st.n}</span></div>${knowBtn(w.h,done)}")
# --- pinyin over each writing box (practice only; hidden as "?" in recall stages until shown or answered) ---
R("  const sm=document.createElement('small');sm.textContent=S[ch].strokes.length+' strokes';\n  wrap.append(d,sm);box.appendChild(wrap);",
  "  const sm=document.createElement('small');sm.textContent=S[ch].strokes.length+(S[ch].strokes.length==1?' stroke':' strokes');\n  if(opt.py){const lb=document.createElement('span');lb.className='bxpy'+(opt.pyHide?' hid':'');lb.dataset.py=opt.py[wi]||'';lb.textContent=opt.pyHide?'?':(opt.py[wi]||'');wrap.append(lb)}wi++;\n  wrap.append(d,sm);box.appendChild(wrap);")
R(" return [...word].map(ch=>{\n  const wrap=document.createElement('div');wrap.className='bx';", " let wi=0;return [...word].map(ch=>{\n  const wrap=document.createElement('div');wrap.className='bx';")
R(" const t=++tok,w=W.find(x=>x.h==cur),r=reps(w.h),st=stage(r>=tgt(w.h)?10:r),box=$('bx');\n const n=[...w.h].length,ws=makeWriters(box,w.h,boxSize(box,n),{outline:st.o||anim});",
  " const t=++tok,w=W.find(x=>x.h==cur),r=reps(w.h),st=stage(isDone(w.h)?tgt(w.h):r,tgt(w.h)),box=$('bx');\n const n=[...w.h].length,ws=makeWriters(box,w.h,boxSize(box,n),{outline:st.o||anim,py:pySyl(w.h,w.p),pyHide:st.n!='Trace'&&!(rs&&rs.w===w.h&&rs.p)&&!$('pyshow').querySelector('.py')});")
R("$('pyshow').innerHTML=`<span class=\"py\">${esc(w.p)}</span>`", "$('pyshow').innerHTML=`<span class=\"py\">${esc(w.p)}</span>`;bxPyShow()", 2)
# --- writing boxes: pinyin + English meaning of each character above its box ---
R("if(opt.py){const lb=document.createElement('span');lb.className='bxpy'+(opt.pyHide?' hid':'');lb.dataset.py=opt.py[wi]||'';lb.textContent=opt.pyHide?'?':(opt.py[wi]||'');wrap.append(lb)}wi++;",
  "if(opt.py){const lb=document.createElement('span');lb.className='bxpy'+(opt.pyHide?' hid':'');lb.dataset.py=opt.py[wi]||'';lb.textContent=opt.py[wi]||'';if(opt.pyHide){lb.title='Tap to show the pinyin';lb.onclick=()=>{lb.classList.remove('hid')}}wrap.append(lb)}\n  if(opt.mean){const me=document.createElement('span');me.className='bxen';me.textContent=opt.mean[wi]||'';me.style.maxWidth=size+'px';wrap.append(me)}wi++;")
R("pyHide:st.n!='Trace'&&!(rs&&rs.w===w.h&&rs.p)&&!$('pyshow').querySelector('.py')});",
  "pyHide:st.n!='Trace'&&!(rs&&rs.w===w.h&&rs.p)&&!$('pyshow').querySelector('.py'),mean:charMeans(w)});")
# --- audio: never restart a word that is already playing; replay the same clip without reloading it ---
R("const a=AU.el;try{a.pause()}catch(x){}a.src=AU.url[k];",
  "const a=AU.el;if(quiet&&a.src===AU.url[k]&&!a.paused&&!a.ended)return true;try{a.pause()}catch(x){}if(a.src!==AU.url[k])a.src=AU.url[k];else{try{a.currentTime=0}catch(x){}}")
# --- vocabulary tracker: memorized toggle on Library cards; correct lesson-check words become memorized ---
R("${CAT[w.c]}${w.pos?' · '+esc(w.pos):''}</span>${k?`<span class=\"tag2 ${r>=T?'okt':''}\">${r>=T?'✓ written':r+'/'+T}</span>`:''}</div>",
  "${CAT[w.c]}${w.pos?' · '+esc(w.pos):''}</span>${k?`<span class=\"tag2 ${r>=T?'okt':''}\">${r>=T?'✓ written':r+'/'+T}</span>`:''}${memBtn(w.h,true)}</div>")
R("const R=qz.res,n=R.length,ok=R.filter(r=>r.ok).length,l=qz.lc,miss=R.filter(r=>!r.ok).map(r=>r.w.h);",
  "const R=qz.res,n=R.length,ok=R.filter(r=>r.ok).length,l=qz.lc,miss=R.filter(r=>!r.ok).map(r=>r.w.h);\n R.forEach(r=>{if(r.ok){const p=prog[r.w.h]||{r:0,m:0,x:0};if(!p.v){p.v=Date.now();p.va=1}prog[r.w.h]=p}});")
# --- phone: one big writing box at a time for words of 2+ characters, auto-advance ---
R("makeWriters(box,w.h,boxSize(box,n),{outline:st.o||anim", "makeWriters(box,w.h,boxSize(box,bxOne(n)?1:n),{outline:st.o||anim")
R(" const keepPy=rs&&rs.w===w.h&&rs.p;", " bxSetup(n);\n const keepPy=rs&&rs.w===w.h&&rs.p;")
R("async function animateAll(ws,t){for(const w of ws){if(t!==tok)return;", "async function animateAll(ws,t){for(const [wi,w] of ws.entries()){if(t!==tok)return;bxShow(wi);")
R("if(anim){await animateAll(ws,t);", "if(anim){await animateAll(ws,t);bxShow(0);")
R("ws.forEach(x=>x.quiz({showHintAfterMisses:st.h,highlightOnComplete:true,onMistake:()=>{if(t===tok){rs.miss++;rs.mh++}},onComplete:()=>{if(--left===0&&t===tok)",
  "ws.forEach((x,xi)=>x.quiz({showHintAfterMisses:st.h,highlightOnComplete:true,onCorrectStroke:s=>{if(t===tok)strokeDone(xi,s.strokeNum)},onMistake:()=>{if(t===tok){rs.miss++;rs.mh++}},onComplete:()=>{if(t===tok)bxDone(xi);if(--left===0&&t===tok)")
R("function boxSize(box,n){const cw=box.clientWidth||320;return Math.max(90,Math.min(230,", "function boxSize(box,n){const cw=box.clientWidth||320;if(window.matchMedia&&matchMedia('(max-width:600px)').matches){const L=box.getBoundingClientRect().left||16;const room=Math.floor(innerWidth-L-76);if(n==1)return Math.max(200,Math.min(320,room));return Math.max(90,Math.min(230,Math.floor((Math.min(cw,room+60)-(n-1)*10)/n)))}return Math.max(90,Math.min(230,")
# --- pinyin must be typed with a space between syllables (ni3 hao3, not ni3hao3) ---
R(" if(u.L!==a.L)return'letters';\n const base=a.T.slice();", " if(u.L!==a.L)return'letters';\n const nSyl=[...w.h].filter(c=>c>='\\u4e00'&&c<='\\u9fff').length,toks=String(input).trim().split(/\\s+/).filter(Boolean).length;\n const base=a.T.slice();")
R(" return same(a.T)||same(base)?'ok':'tones';", " const good=same(a.T)||same(base);\n if(good&&nSyl>1&&toks!==nSyl)return'spaces';\n return good?'ok':'tones';")
R("if(v=='ok')return pyOk(w);if(v=='empty'){say('Type the pinyin first.','no');return}rs.miss++;", "if(v=='ok')return pyOk(w);if(v=='empty'){say('Type the pinyin first.','no');return}if(v=='spaces'){say(SPACE_MSG(w),'no');$('pin').focus();return}rs.miss++;")
R("const v=checkPy($('pin').value,w);if(v=='empty'){say('Type the pinyin first.','no');return}\n  st.p=v=='ok';", "const v=checkPy($('pin').value,w);if(v=='empty'){say('Type the pinyin first.','no');return}if(v=='spaces'){say(SPACE_MSG(w),'no');$('pin').focus();return}\n  st.p=v=='ok';")
R('placeholder="nǐ hǎo or ni3 hao3"', 'placeholder="nǐ hǎo or ni3 hao3 — a space between syllables"')
# --- stroke-order numbers on the guide ---
R("const d=document.createElement('div');d.style.width=d.style.height=size+'px';d.style.backgroundImage=bg;", "const d=document.createElement('div');d.style.width=d.style.height=size+'px';d.style.backgroundImage=bg;if(opt.outline&&S[ch]&&S[ch].medians)strokeNums(d,S[ch].medians,size);")
R("function say(t,c){const m=$('msg');m.className", "function say(t,c){const m=$('msg');if(!m)return;m.className")
# --- quiz + lesson check: one big box at a time on phones (same as Write practice) ---
R("ws=makeWriters(box,w.h,boxSize(box,k),{outline:false});let left=k,miss=0,over=false;const tk=++tok;",
  "ws=makeWriters(box,w.h,boxSize(box,bxOne(k)?1:k),{outline:false});bxSetup(k);let left=k,miss=0,over=false;const tk=++tok;")
R("ws.forEach(x=>x.quiz({showHintAfterMisses:3,highlightOnComplete:true,onMistake:()=>miss++,onComplete:()=>{if(--left===0",
  "ws.forEach((x,xi)=>x.quiz({showHintAfterMisses:3,highlightOnComplete:true,onMistake:()=>miss++,onComplete:()=>{if(tk===tok)bxDone(xi);if(--left===0")
R("const w2=makeWriters(box,w.h,boxSize(box,k),{outline:true});await animateAll(w2,tok)",
  "const w2=makeWriters(box,w.h,boxSize(box,bxOne(k)?1:k),{outline:true});bxSetup(k);await animateAll(w2,tok);bxShow(0)")
R("const t=++tok,box=$('bx'),ws=makeWriters(box,w.h,boxSize(box,k),{outline:false});",
  "const t=++tok,box=$('bx'),ws=makeWriters(box,w.h,boxSize(box,bxOne(k)?1:k),{outline:false});bxSetup(k);")
R("ws.forEach(x=>x.quiz({showHintAfterMisses:false,highlightOnComplete:true,onMistake:()=>{if(t===tok)st.mh++},onComplete:()=>{if(--left===0",
  "ws.forEach((x,xi)=>x.quiz({showHintAfterMisses:false,highlightOnComplete:true,onMistake:()=>{if(t===tok)st.mh++},onComplete:()=>{if(t===tok)bxDone(xi);if(--left===0")
R("const w2=makeWriters(box,w.h,boxSize(box,k),{outline:true});fin();await animateAll(w2,tok)",
  "const w2=makeWriters(box,w.h,boxSize(box,bxOne(k)?1:k),{outline:true});bxSetup(k);fin();await animateAll(w2,tok);bxShow(0)")

# --- lesson check: save after each word, resume, plan step done ---
R("function startLC(l){", "function startLC(l,fresh){")
R("qz={lc:l,list:shuffle(", "if(!fresh&&lcAsk(l))return;qz={lc:l,list:shuffle(")
R("i:0,res:[]};tok++;chips();renderLC()}", "i:0,res:[]};lcStore();tok++;chips();renderLC()}")
R("qz.res.push({w,ok,hok,pok,mh:st.mh});", "qz.res.push({w,ok,hok,pok,mh:st.mh});lcSave(w,ok);")
R(" R.forEach(r=>{if(r.ok){const p=prog[r.w.h]||{r:0,m:0,x:0};if(!p.v){p.v=Date.now();p.va=1}prog[r.w.h]=p}});",
  " R.forEach(r=>{if(r.ok){const p=prog[r.w.h]||{r:0,m:0,x:0};if(!p.v){p.v=Date.now();p.va=1}prog[r.w.h]=p}});lcClear();const lcPD=lcPlanDone(l);")

# --- Library: sort by topic (TOPICS, topicLib, libTopicClick in subj.js) ---
R("for(const l of ls){\n  const P=LIB.filter(w=>w.l==l&&match(w));", "if(LIBBY=='topic')html+=topicLib(ls,match,card);else for(const l of ls){\n  const P=LIB.filter(w=>w.l==l&&match(w));")
R("<span class=\"tip\">${LIB.filter(match).length} of ${LIB.length} entries</span></div>`;", "<span class=\"tip\">${LIB.filter(match).length} of ${LIB.length} entries</span></div>${libByBar()}`;")
R("$('main').onclick=e=>{const s=e.target.closest('[data-say]');if(s){speak(s.dataset.say);return}", "$('main').onclick=e=>{if(libTopicClick(e))return;const s=e.target.closest('[data-say]');if(s){speak(s.dataset.say);return}")
R("data-l=\"q\">My mistakes (${queue.length})</button>", "data-l=\"q\">${TQ&&TQ.q===queue?esc(TQ.label):'My mistakes'} (${queue.length})</button>")

# --- pictures: also accept the embedded Fluent emoji keys (EMOK in src/vendor/icons.js) ---
R("const PIC=w=>w&&w.ic&&IC[w.ic]?svgPic(w.ic):'';", "const PIC=w=>w&&w.ic&&(IC[w.ic]||(typeof EMOK!='undefined'&&EMOK[w.ic]!=null))?svgPic(w.ic):'';")

# --- Library: speak-and-score button on every word card (spkWord in subj.js) ---
R('<div class="wa"><button class="ib" data-say="${esc(w.h)}" aria-label="Listen to ${esc(w.h)}">▶</button>', '<div class="wa"><button class="ib" data-say="${esc(w.h)}" aria-label="Listen to ${esc(w.h)}">▶</button><button class="ib mic" data-spk="${esc(w.h)}" aria-label="Say ${esc(w.h)} and get a score">${MIC_SVG}</button>')

# --- time done per step, !! catch-up, progress card (Listening plan) ---
R("function renderPlan(){\n const t0=today0(),", "function renderPlan(){\n const PS=planStats(PLAN.map(d=>({d:d.d,items:d.items.map(it=>({go:it[0],t:it[1]}))}))),t0=today0(),")
R("""${dayTag(d.items.map(it=>estMin(it[0],it[1])))}</h3><p class="tip">${d.f}</p>""", """${dayHead(PS,i)}</h3><p class="tip">${d.f}</p>${catchUp(PS,i)}""")
R("""<span>${esc(it[1])}${estTag(it[0],it[1])}</span>""", """<span>${esc(it[1])}${stepTime(PS,i,j)}</span>""")
R(""" <div class="days">${PLAN.map((d,i)=>""", """ ${progCard(PS)}\n <div class="days">${PLAN.map((d,i)=>""")
# --- "How was this part?" feedback card at the end of each part ---
R(" const items=mk.items,mode=mk.mode,part=mk.part,ex=mk.exam;", " addFb('L:mock:'+(mk.mode=='full'?'full':'p'+mk.part),mk.mode=='full'?'Listening full mock':'Listening mock part '+mk.part);\n const items=mk.items,mode=mk.mode,part=mk.part,ex=mk.exam;")
R(" $('again').onclick=()=>startLC(l);", " addFb(SUBJ+':lc:'+l,SUBJ_INFO[SUBJ].e+' · '+LN(l)+' lesson check');\n $('again').onclick=()=>startLC(l);")
R('<button class="btn" data-lc="${lesson}">Take the Lesson ${lesson} check</button></div>`}', '<button class="btn" data-lc="${lesson}">Take the Lesson ${lesson} check</button></div>${fbCard(SUBJ+\':write:\'+lesson,SUBJ_INFO[SUBJ].e+\' · \'+LN(lesson)+\' writing\')}`}')
# render + subject code
R("function render(){tok++;chips();if(view=='write')renderWrite();else if(view=='quiz')renderQuiz();else if(view=='lib')renderLib();else if(view=='mock')renderMock();else renderPlan();window.scrollTo(0,0)}",
  "let PYM={};\n" + open(APP + 'subj.js', encoding='utf-8').read() +
  "\nfunction render(){tok++;chips();if(view=='write')renderWrite();else if(view=='quiz')renderQuiz();else if(view=='lib')renderLib();else if(view=='mock')(SUBJ=='L'?renderMock:SUBJ=='S'?renderMockS:renderMockR)();else if(view=='speak'&&SUBJ=='S')renderSpeak();else if(view=='dlg')renderDlg();else if(view=='weak')renderWeak();else if(view=='cal')renderCal();else if(view=='track')renderTrack();else if(view=='me')renderMe();else (examOver(SUBJ)?renderPlanClosed:SUBJ=='L'?renderPlan:renderPlanX)();window.scrollTo(0,0)}")
R("then(([d,D])=>{S=d;LIB=D.LIB;SENT=D.SENT;NOTES=D.NOTES;TITLES=D.TITLES;MOCK=D.MOCK;IDX=D.IDX;",
  "then(([d,D])=>{S=d;DATA.L=D;PYM=D.PYM||{};arData(D);LIB=D.LIB;SENT=D.SENT;NOTES=D.NOTES;TITLES=D.TITLES;MOCK=D.MOCK;IDX=D.IDX;")
m = re.search(r"if\(!window\.HanziWriter\)throw 1;meter\(\);render\(\)\}\)", t)
assert m
t = t[:m.start()] + "if(!window.HanziWriter)throw 1;meter();subjBar();let s0='L';try{s0=localStorage.getItem('w15-subj')||''}catch(e){}if(!SUBJ_INFO[s0]||(HS(s0)&&!LAOSHI))s0=((calEvents().find(v=>!v.only&&daysTo(v.d)>=0))||{k:'L'}).k;if(s0!='L'&&SUBJ_INFO[s0])setSubj(s0);else render()})" + t[m.end():]
# Atkinson Hyperlegible Next (SIL OFL): the clear font of the English text in the Writing pages (letters only: digits have a slashed zero, so they and the pinyin stay in Figtree)
import base64 as _b
ATK = ''.join("@font-face{font-family:Atkinson;font-weight:%s;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:U+20-2F,U+3A-FF,U+152-153,U+2013-2014,U+2018-201D,U+2026}\n" % (w, _b.b64encode(
    open(os.path.join(APP, '..', 'vendor', 'fonts', f'atkinson-hyperlegible-next-latin-{f}-normal.woff2'), 'rb').read()).decode()) for w, f in (('400', '400'), ('600 900', '700')))
# Pinyin Tones = subset of Andika (SIL OFL, renamed): every tone letter, big clear marks. Figtree has no ǎ ǐ ǒ ǔ ǖ ǘ ǚ ǜ.
ATK += ''.join("@font-face{font-family:Pinyin;font-weight:%s;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}\n" % (w, _b.b64encode(
    open(os.path.join(APP, '..', 'vendor', 'fonts', f'pinyin-tones-{f}.woff2'), 'rb').read()).decode()) for w, f in (('400 500', '400'), ('600 900', '700')))
R("<style>\n" + open(APP + 'views.css', encoding='utf-8').read() + "\n</style>", "<style>\n" + open(APP + 'views.css', encoding='utf-8').read() + "\n" + ATK + open(APP + 'subj.css', encoding='utf-8').read() + "\n</style>")
R('</nav>', '</nav>\n<div class="refnote"><div class="wrap">📘 A revision tool only — the <b>official textbooks are the main reference</b>. If something here looks different, follow the textbook and your teacher.</div></div>')
R('</body>', '<footer class="credits"><img class="ft-logo" src="brand/logo-white.png" alt="My-Laoshi 我的老师" width="224" height="70" loading="lazy"><p class="uni">This app is a revision aid. The official textbooks are the main reference for the exams.</p><p class="uni">Character meanings: CC-CEDICT (CC BY-SA 4.0). Pictures and emoji: Microsoft Fluent Emoji (MIT); flags: Twemoji by Twitter (CC BY 4.0).</p><p>Made by: <b>Harbil Abdelghafour</b>, <b>Oussama Ziane</b>, <b>Ayoub Akacha</b>, <b>Islame Chahboune</b> and <b>Hafasa Mounji</b></p><p class="uni"><b>JUFE</b>: Jiangxi University of Finance and Economics <span style="white-space:nowrap">· 江西财经大学</span></p></footer>\n</body>')

# old phone browsers (WeChat, iOS < 17.5) don't support light-dark(): use plain colours + a dark-mode media query
_i = t.index(':root{color-scheme:light dark;'); _j = t.index('}', _i)
_body = t[_i + len(':root{'):_j]
_light, _dark = [], []
for _d in _body.split(';'):
    _m = re.match(r'\s*(--[\w-]+):light-dark\(([^,]+),([^)]+)\)\s*$', _d)
    if _m: _light.append(f'{_m.group(1)}:{_m.group(2)}'); _dark.append(f'{_m.group(1)}:{_m.group(3)}')
    elif _d.strip(): _light.append(_d.strip())
_new = ':root{' + ';'.join(_light) + '}\n@media (prefers-color-scheme:dark){:root:not([data-theme=light]){' + ';'.join(_dark) + '}}\n:root[data-theme=dark]{' + ';'.join(_dark) + '}'
t = t[:_i] + _new + t[_j + 1:]
assert 'light-dark(' not in t
open(os.path.join(ROOT, 'dist', 'artifact', 'index.html'), 'w', encoding='utf-8').write(t)
print('ok', len(t))
