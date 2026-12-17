/* ---------- shared helpers for new views ---------- */
const PIC=w=>w&&w.ic&&IC[w.ic]?svgPic(w.ic):'';
const LBY=h=>LIB.find(x=>x.h==h);
const CAT={core:'Word',name:'Name',cls:'Classroom',num:'Number',pic:'Picture word'};
function optPic(o){if(o[0]=='clock')return svgPic(clockPic(o[1],o[2]));if(o[0]=='price')return svgPic(pricePic(o[1],o[2]));return svgPic(o[1])}
/* play and resolve when the clip has finished (for exam playback) */
function playEnd(kind,key,voice,slow){return new Promise(async res=>{let done=false;const fin=()=>{if(!done){done=true;clearTimeout(tm);res()}};const tm=setTimeout(fin,15000);
 const ok=await play(kind,key,slow,true,voice);if(!ok){fin();return}const a=AU.el;a.onended=fin;a.onerror=fin;a.onpause=()=>{if(a.ended||a.currentTime>0)setTimeout(()=>{if(a.paused)fin()},50)}})}
const wait=ms=>new Promise(r=>setTimeout(r,ms));

/* ---------- PLAN ---------- */
const EXAM=new Date(2026,11,17);
const PLAN=[
 {d:new Date(2026,11,14),t:"Mon 14 Dec",f:"Lessons 1–3 · greetings, countries, names (54 words)",items:[["lib:1", "Lesson 1: learn the words — tap each word, listen (normal + slow), read the meaning and the notes"], ["dlg:1", "Lesson 1: dialogues — \"Listen first\" mode, answer the question, then read the text"], ["write:1", "Lesson 1: write each word ×15 (Hanzi + pinyin)"], ["lc:1", "Lesson 1: lesson check (English → Hanzi + pinyin)"], ["lib:2", "Lesson 2: learn the words — tap each word, listen (normal + slow), read the meaning and the notes"], ["dlg:2", "Lesson 2: dialogues — \"Listen first\" mode, answer the question, then read the text"], ["write:2", "Lesson 2: write each word ×15 (Hanzi + pinyin)"], ["lc:2", "Lesson 2: lesson check (English → Hanzi + pinyin)"], ["lib:3", "Lesson 3: learn the words — tap each word, listen (normal + slow), read the meaning and the notes"], ["dlg:3", "Lesson 3: dialogues — \"Listen first\" mode, answer the question, then read the text"], ["write:3", "Lesson 3: write each word ×15 (Hanzi + pinyin)"], ["lc:3", "Lesson 3: lesson check (English → Hanzi + pinyin)"], ["part:1", "Mock Part 1: listen and choose the syllable"]]},
 {d:new Date(2026,11,15),t:"Tue 15 Dec",f:"Lessons 4–6 · objects, numbers, shopping (55 words)",items:[["lib:4", "Lesson 4: learn the words — tap each word, listen (normal + slow), read the meaning and the notes"], ["dlg:4", "Lesson 4: dialogues — \"Listen first\" mode, answer the question, then read the text"], ["write:4", "Lesson 4: write each word ×15 (Hanzi + pinyin)"], ["lc:4", "Lesson 4: lesson check (English → Hanzi + pinyin)"], ["lib:5", "Lesson 5: learn the words — tap each word, listen (normal + slow), read the meaning and the notes"], ["dlg:5", "Lesson 5: dialogues — \"Listen first\" mode, answer the question, then read the text"], ["write:5", "Lesson 5: write each word ×15 (Hanzi + pinyin)"], ["lc:5", "Lesson 5: lesson check (English → Hanzi + pinyin)"], ["lib:6", "Lesson 6: learn the words — tap each word, listen (normal + slow), read the meaning and the notes"], ["dlg:6", "Lesson 6: dialogues — \"Listen first\" mode, answer the question, then read the text"], ["write:6", "Lesson 6: write each word ×15 (Hanzi + pinyin)"], ["lc:6", "Lesson 6: lesson check (English → Hanzi + pinyin)"], ["part:2", "Mock Part 2: listen and choose the word"], ["part:3", "Mock Part 3: words → picture"]]},
 {d:new Date(2026,11,16),t:"Wed 16 Dec",f:"Lessons 7–9 · places, dates, time (99 words) + full mock",items:[["lib:7", "Lesson 7: learn the words — tap each word, listen (normal + slow), read the meaning and the notes"], ["dlg:7", "Lesson 7: dialogues — \"Listen first\" mode, answer the question, then read the text"], ["lc:7", "Lesson 7: lesson check (English → Hanzi + pinyin)"], ["lib:8", "Lesson 8: learn the words — tap each word, listen (normal + slow), read the meaning and the notes"], ["dlg:8", "Lesson 8: dialogues — \"Listen first\" mode, answer the question, then read the text"], ["lc:8", "Lesson 8: lesson check (English → Hanzi + pinyin)"], ["lib:9", "Lesson 9: learn the words — tap each word, listen (normal + slow), read the meaning and the notes"], ["dlg:9", "Lesson 9: dialogues — \"Listen first\" mode, answer the question, then read the text"], ["lc:9", "Lesson 9: lesson check (English → Hanzi + pinyin)"], ["review", "Write ×15 only the words you missed in the checks (My mistakes)"], ["part:4", "Mock Part 4: sentence → picture (times, prices, places)"], ["part:5", "Mock Part 5: which sentence did you hear?"], ["part:6", "Mock Part 6: question → best answer"], ["part:7", "Mock Part 7: dialogues"], ["full", "Full mock exam (exam mode) — then revise the weakest part"]]},
 {d:new Date(2026,11,17),t:"Thu 17 Dec",f:"Exam day · short warm-up only",items:[["review", "10 min: look again at the words you missed (My mistakes)"], ["part:4b", "10 min warm-up: Part 4 (numbers, prices, times)"], ["part:1b", "5 min warm-up: Part 1 syllables"]]}];
function today0(){const d=new Date();return new Date(d.getFullYear(),d.getMonth(),d.getDate())}
function renderPlan(){
 const t0=today0(),days=Math.round((EXAM-t0)/864e5),pd=prog['#plan2']||{},hist=(prog['#mock']||[]);
 const total=PLAN.reduce((a,d)=>a+d.items.length,0),done=PLAN.reduce((a,d,i)=>a+d.items.filter((x,j)=>pd[i+'.'+j]).length,0);
 const lessonsDone=[1,2,3,4,5,6,7,8,9].map(l=>{const P=W.filter(w=>w.l==l);return{l,n:P.length,d:P.filter(w=>isDone(w.h)).length,b:(prog['#lc'+l]||{}).b}});
 $('main').innerHTML=`<section class="hero"><div><p class="eyebrow">Listening exam · Lessons 1–9</p><h2>${days>0?`${days} day${days>1?'s':''} to the exam`:days==0?'Exam day — you are ready':'Exam finished'}</h2><p class="tip">Thursday 17 December. Start today with Lesson 1 and follow one day at a time — each step opens the right practice.</p></div>
 <div class="stats"><div><b>${done}/${total}</b><span>plan steps</span></div><div><b>${W.filter(w=>isDone(w.h)).length}/${W.length}</b><span>words written ×15</span></div><div><b>${hist.length?Math.round(hist[hist.length-1].p)+'%':'—'}</b><span>last mock</span></div></div></section>
 <div class="days">${PLAN.map((d,i)=>{const isT=+d.d==+t0,past=d.d<t0;return `<section class="day${isT?' today':''}${past?' past':''}"><h3>${d.t}${isT?' <span class="tag">Today</span>':''}</h3><p class="tip">${d.f}</p>${d.items.map((it,j)=>`<label class="step"><input type="checkbox" data-pk="${i}.${j}"${pd[i+'.'+j]?' checked':''}><span>${esc(it[1])}</span><button class="btn sm alt" data-go="${it[0]}">Open</button></label>`).join('')}</section>`}).join('')}</div>
 <section class="panel" style="margin-top:18px"><h3 style="margin-top:0">Your lessons</h3><div class="lgrid">${lessonsDone.map(x=>`<button class="lcard" data-go="lib:${x.l}"><b>Lesson ${x.l}</b><span class="zh">${esc(TITLES[x.l][0])}</span><i class="bar2"><i style="width:${x.d/x.n*100}%"></i></i><small>${x.d}/${x.n} written · check ${x.b!=null?x.b+'/'+x.n:'not taken'}</small></button>`).join('')}</div></section>
 ${hist.length?`<section class="panel" style="margin-top:18px"><h3 style="margin-top:0">Mock exam history</h3>${hist.slice(-6).reverse().map(h=>`<div class="hrow"><span>${esc(h.d)}</span><b>${Math.round(h.p)}%</b><span class="tip">${h.s}/${h.n} · ${esc(h.m)}</span></div>`).join('')}</section>`:''}`;
 $('main').querySelectorAll('[data-pk]').forEach(c=>c.onchange=()=>{const p=prog['#plan2']||{};p[c.dataset.pk]=c.checked;prog['#plan2']=p;save();renderPlan()});
 $('main').querySelectorAll('[data-go]').forEach(b=>b.onclick=e=>{e.preventDefault();go(b.dataset.go)});
}
function setView(v){view=v;document.querySelectorAll('nav button').forEach(x=>x.setAttribute('aria-current',x.dataset.v==v))}
function go(a){const [k,x]=a.split(':');qz=null;mk=null;
 if(k=='lib'){setView('lib');lesson=+x;queue=null;render();return}
 if(k=='write'){setView('write');lesson=+x;queue=null;cur=null;render();return}
 if(k=='lc'){startLC(+x);return}
 if(k=='dlg'){setView('dlg');lesson=+x;queue=null;render();return}
 if(k=='lcall'){setView('quiz');lesson=0;render();return}
 if(k=='part'){setView('mock');startMock('part',parseInt(x),false);return}
 if(k=='full'||k=='full2'){setView('mock');startMock('full',0,true);return}
 if(k=='review'){const m=(prog['#miss']||[]).filter(h=>W.find(w=>w.h==h));setView('write');if(m.length){queue=m;cur=m[0]}else{queue=null;lesson=0}render();return}
}

/* ---------- LIBRARY ---------- */
let libQ='',libOpen=null;
function renderLib(){
 const ls=lesson?[lesson]:[1,2,3,4,5,6,7,8,9],q=libQ.trim().toLowerCase();
 const match=w=>!q||w.h.includes(libQ.trim())||w.p.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').includes(q.normalize('NFD').replace(/[̀-ͯ]/g,''))||w.e.toLowerCase().includes(q);
 const card=w=>{const k=W.find(x=>x.h==w.h),r=k?reps(w.h):null,T=k?tgt(w.h):null;return `<article class="wc2${libOpen==w.h?' open':''}" data-w="${esc(w.h)}"><div class="pic">${PIC(w)||`<span class="zh ph">${esc(w.h)}</span>`}</div><div class="wt"><div class="zh wh">${esc(w.h)}</div><div class="py2">${esc(w.p)}</div><div class="we">${esc(w.e)}</div><div class="wm"><span class="tag2 ${w.c}">${CAT[w.c]}${w.pos?' · '+esc(w.pos):''}</span>${k?`<span class="tag2 ${r>=T?'okt':''}">${r>=T?'✓ written':r+'/'+T}</span>`:''}</div></div><div class="wa"><button class="ib" data-say="${esc(w.h)}" aria-label="Listen to ${esc(w.h)}">▶</button>${k?`<button class="ib" data-wr="${esc(w.h)}" aria-label="Write ${esc(w.h)}">✎</button>`:''}</div>${libOpen==w.h?detail(w):''}</article>`};
 const detail=w=>{const S2=SENT[w.h]||[];return `<div class="det">${w.also&&w.also.length?`<p class="tip">Also appears in Lesson ${w.also.join(', ')}.</p>`:''}${S2.length?S2.map(s=>`<div class="sent"><div class="st"><div class="zh sh">${mark(s[0],w.h)}</div><div class="sp">${esc(s[1])}</div><div class="se">${esc(s[2])}</div></div><div class="row"><button class="btn sm alt" data-sh="${esc(s[0])}">Listen</button><button class="btn sm alt" data-sh="${esc(s[0])}" data-slow="1">Slow</button></div></div>`).join(''):'<p class="tip">A picture word from the “I know it too” section: learn to recognise it when you hear it.</p>'}</div>`};
 let html=`<div class="libbar"><input id="lq" type="search" placeholder="Search Hanzi, pinyin or English" value="${esc(libQ)}" aria-label="Search the library"><span class="tip">${LIB.filter(match).length} of ${LIB.length} entries</span></div>`;
 for(const l of ls){
  const P=LIB.filter(w=>w.l==l&&match(w));if(!P.length&&q)continue;const T=TITLES[l],N=NOTES[l]||[];
  const grp=(c,title,sub)=>{const G=P.filter(w=>c.includes(w.c));return G.length?`<h4>${title} <span class="tip">${sub}</span></h4><div class="wgrid">${G.map(card).join('')}</div>`:''};
  html+=`<section class="lesson"><div class="lhead"><span class="lnum">${l}</span><div><h2 class="zh">${esc(T[0])}</h2><p class="py2">${esc(T[1])} · ${esc(T[2])}</p></div><div class="row"><button class="btn sm" data-go="write:${l}">Write ×15</button><button class="btn sm alt" data-lc="${l}">Lesson check</button></div></div>
  ${!q&&N.length?`<details class="notes"${lesson?' open':''}><summary>How this lesson is tested — grammar and listening traps</summary>${N.map(n=>`<div class="note"><b>${esc(n[0])}</b><p>${esc(n[1])}</p></div>`).join('')}</details>`:''}
  ${grp(['core','num'],'New words','生词 · learn to hear, read and write')}${grp(['name','cls'],'Names and classroom phrases','专名 · 课堂用语')}${grp(['pic'],'Picture words','我也知道 · recognise these by sound')}</section>`}
 html+=`<section class="panel" style="margin-top:18px"><p class="tip">Progress is saved in this browser only.</p><button class="btn alt" id="reset">Reset all progress</button> <span id="rc"></span></section>`;
 $('main').innerHTML=html;
 const lq=$('lq');lq.oninput=()=>{libQ=lq.value;const p=lq.selectionStart;renderLib();const n=$('lq');n.focus();try{n.setSelectionRange(p,p)}catch(e){}};
 $('main').onclick=e=>{const s=e.target.closest('[data-say]');if(s){speak(s.dataset.say);return}
  const sh=e.target.closest('[data-sh]');if(sh){playSent(sh.dataset.sh,!!sh.dataset.slow);return}
  const wr=e.target.closest('[data-wr]');if(wr){setView('write');queue=null;cur=wr.dataset.wr;const w=W.find(x=>x.h==cur);lesson=w?w.l:0;render();return}
  const g=e.target.closest('[data-go]');if(g){go(g.dataset.go);return}
  const lc=e.target.closest('[data-lc]');if(lc){startLC(+lc.dataset.lc);return}
  const c=e.target.closest('[data-w]');if(c&&!e.target.closest('.det')){libOpen=libOpen==c.dataset.w?null:c.dataset.w;const y=window.scrollY;renderLib();window.scrollTo(0,y);if(libOpen)speak(libOpen,false,true)}};
 $('reset').onclick=()=>{$('rc').innerHTML='Sure? <button class="btn" id="rcy">Yes, reset</button>';$('rcy').onclick=()=>{prog={};save();meter();render()}};
}

/* ---------- MOCK EXAM ---------- */
const PARTS=[null,
 {n:'第一部分',t:'Listen and choose the syllable',zh:'听录音，选择你听到的音节',k:'T1'},
 {n:'第二部分',t:'Listen and choose the correct word',zh:'听录音，选择正确的词语',k:'T2'},
 {n:'第三部分',t:'Listen to the word and choose the picture',zh:'听词语，选择正确的图片',k:'T3'},
 {n:'第四部分',t:'Listen to the sentence and choose the picture',zh:'听句子，选择正确的图片',k:'T4'},
 {n:'第五部分',t:'Listen and identify the sentence you hear',zh:'听录音，判断你听到的是A还是B',k:'T5'},
 {n:'第六部分',t:'Listen to the question and choose the best answer',zh:'听问题，选择最好的回答',k:'T6'},
 {n:'第七部分',t:'Listen to the dialogue and answer the questions',zh:'听对话，回答问题',k:'T7'}];
let mk=null,mkSet={twice:true,pin:true,slow:true};try{Object.assign(mkSet,JSON.parse(localStorage.getItem('w15-mk')||'{}'))}catch(e){}
const T3GROUPS=[['apple','pear','watermelon','banana','mango','pineapple','strawberry','grapes','peach','orange','tomato','lychee','kiwi','papaya','pomegranate','cucumber'],
 ['bread','milk','egg','dumpling','baozi','mantou','rice','zongzi','meat','biscuit','cake','choc','coffee','tea','cola','wine'],
 ['shoes','tshirt','sweater','shirt','jacket','trousers','shorts','skirt','socks','cap','scarf','tie','towel'],
 ['book','dict','car','pen','paper','newspaper','map','painting','card','cd','table','bed','plate','bowl','chopsticks'],
 ['bank','market','mall','library','bookshop','gym','classroom','building','road','river'],
 ['horse','tiger','goose','fish'],['fl_cn','fl_us','fl_uk','fl_jp','fl_de','fl_vn','fl_kr','fl_ca'],
 ['wd1','wd2','wd3','wd4','wd5','wd6','wd7'],['teacher','student','mother','man','woman','friends'],['laptop','study','getup','eat','music','film','sun','night']];
function t3items(n){const out=[],used=new Set();
 const cand=shuffle(LIB.filter(w=>w.ic&&T3GROUPS.some(g=>g.includes(w.ic))&&LIB.filter(x=>x.ic==w.ic).length==1&&IDX.w.f[w.h]));
 for(const w of cand){if(out.length>=n)break;if(used.has(w.ic))continue;used.add(w.ic);const g=T3GROUPS.find(g=>g.includes(w.ic));
  const ds=shuffle(g.filter(i=>i!=w.ic&&LIB.some(x=>x.ic==i))).slice(0,3);if(ds.length<3)continue;
  const opts=shuffle([w.ic,...ds]);out.push({type:3,audio:['w',w.h],opts:opts.map(i=>({pic:['pic',i]})),a:opts.indexOf(w.ic),tr:[w.h,w.p,w.e]})}
 return out}
function balancePos(items){const by={};items.forEach(it=>{if(it.opts&&it.a>=0){(by[it.opts.length]=by[it.opts.length]||[]).push(it)}});
 for(const k in by){const L=by[k],K=+k;let seq=[];while(seq.length<L.length){let b=shuffle([...Array(K).keys()]);if(seq.length&&b[0]==seq[seq.length-1])b.push(b.shift());seq=seq.concat(b)}
  L.forEach((it,i)=>{const t=seq[i];if(t===it.a)return;const o=it.opts;[o[it.a],o[t]]=[o[t],o[it.a]];it.a=t;if(o[0]&&o[0].lab)o.forEach((x,j)=>x.lab='ABCD'[j])})}
 return items}
function buildPart(p,n){const M=MOCK,V=i=>i%2?'m':'f';
 if(p==1)return shuffle(M.T1).slice(0,n).map((x,i)=>{const o=shuffle(x[2]);return{type:1,audio:['w',x[0],V(i)],opts:o.map(s=>({t:s})),a:o.indexOf(x[1]),tr:[x[0],x[1],'']}});
 if(p==2)return shuffle(M.T2).slice(0,n).map((x,i)=>{const o=shuffle(x[1]);const L=LBY(x[0]);return{type:2,audio:['w',x[0],V(i)],opts:o.map(s=>({h:s[0],p:s[1]})),a:o.findIndex(s=>s[0]==x[0]),tr:[x[0],o.find(s=>s[0]==x[0])[1],L?L.e:'']}});
 if(p==3)return t3items(n);
 if(p==4)return shuffle(M.T4).slice(0,n).map(x=>{const idx=shuffle(x[3].map((_,j)=>j));return{type:4,audio:['s',x[0]],opts:idx.map(j=>({pic:x[3][j]})),a:idx.indexOf(x[4]),tr:[x[0],x[1],x[2]]}});
 if(p==5)return shuffle(M.T5).slice(0,n).map(x=>{const k=Math.random()<.5?0:1;return{type:5,audio:['s',x[k][0]],opts:x.map((s,j)=>({h:s[0],p:s[1],lab:'AB'[j]})),a:k,tr:[x[k][0],x[k][1],'']}});
 if(p==6)return shuffle(M.T6).slice(0,n).map(x=>{const idx=shuffle([0,1,2]);return{type:6,audio:['s',x[0]],opts:idx.map(j=>({h:x[2][j][0],p:x[2][j][1],e:x[2][j][2]})),a:idx.indexOf(0),tr:[x[0],x[1],'']}});
 if(p==7){const out=[];for(const d of shuffle(M.T7).slice(0,n)){d.q.forEach((q,qi)=>{const idx=shuffle([0,1,2]);out.push({type:7,dlg:d,first:qi==0,qn:qi+1,qt:d.q.length,audio:['s',q[0]],opts:idx.map(j=>({h:q[2][j][0],p:q[2][j][1]})),a:idx.indexOf(0),tr:[q[0],q[1],'']})})}return out}
 return[]}
function startMock(mode,part,exam){
 let items=[];
 if(mode=='full'){for(let p=1;p<=7;p++)items=items.concat(buildPart(p,p==7?3:6).map(x=>({...x,part:p})))}
 else items=buildPart(part,part==7?4:10).map(x=>({...x,part}));
 items=balancePos(items);
 mk={mode,part,exam:!!exam||mode=='full',items,i:-1,ans:[],t0:Date.now(),intro:true,curPart:0,ready:false};const M0=mk;Promise.all([loadB('s','f'),loadB('s','m'),loadB('w','f'),loadB('w','m')]).then(r=>{M0.ready=r.every(Boolean)?true:'fail';if(mk===M0&&mk.intro)renderMockQ()});tok++;chips();renderMockQ()}
function renderMock(){
 if(mk)return renderMockQ();
 const hist=prog['#mock']||[];
 $('main').innerHTML=`<section class="hero"><div><p class="eyebrow">Mock exam · 7 parts · Lessons 1–9</p><h2>Practise the listening exam</h2><p class="tip">Each recording plays twice, then you choose. Exam mode is timed like the real test (10 seconds to answer after each recording) and shows results only at the end. Practice mode shows the answer and transcript after every question.</p></div><div class="row"><button class="btn big2" id="full">Start full mock exam</button><span class="tip">7 parts · about 43 questions · about 15 minutes</span></div></section>
 <div class="row" style="margin:14px 0"><label class="auto"><input type="checkbox" id="tw"${mkSet.twice?' checked':''}> Play each recording twice</label><label class="auto"><input type="checkbox" id="pin"${mkSet.pin?' checked':''}> Show pinyin under answer choices</label><label class="auto"><input type="checkbox" id="slw"${mkSet.slow?' checked':''}> Slow teacher voice</label></div>
 <div class="pgrid">${PARTS.slice(1).map((p,i)=>`<article class="pcard"><span class="pn">${i+1}</span><div><b>${p.t}</b><p class="zh tip">${p.n}　${p.zh}</p></div><div class="row"><button class="btn sm" data-pp="${i+1}">Practice</button><button class="btn sm alt" data-pe="${i+1}">Exam mode</button></div></article>`).join('')}</div>
 ${hist.length?`<section class="panel" style="margin-top:18px"><h3 style="margin-top:0">History</h3>${hist.slice(-8).reverse().map(h=>`<div class="hrow"><span>${esc(h.d)}</span><b>${Math.round(h.p)}%</b><span class="tip">${h.s}/${h.n} · ${esc(h.m)}</span></div>`).join('')}</section>`:''}`;
 $('full').onclick=()=>startMock('full',0,true);
 $('tw').onchange=e=>{mkSet.twice=e.target.checked;try{localStorage.setItem('w15-mk',JSON.stringify(mkSet))}catch(x){}};
 $('pin').onchange=e=>{mkSet.pin=e.target.checked;try{localStorage.setItem('w15-mk',JSON.stringify(mkSet))}catch(x){}};
 $('main').querySelectorAll('[data-pp]').forEach(b=>b.onclick=()=>startMock('part',+b.dataset.pp,false));
 $('main').querySelectorAll('[data-pe]').forEach(b=>b.onclick=()=>startMock('part',+b.dataset.pe,true));
}
function optHTML(it,o,j){const L=o.lab||'ABCD'[j];
 if(o.pic)return `<button class="mopt pic" data-j="${j}"><kbd>${L}</kbd>${optPic(o.pic)}</button>`;
 if(o.t)return `<button class="mopt" data-j="${j}"><kbd>${L}</kbd><span class="syl">${esc(o.t)}</span></button>`;
 return `<button class="mopt" data-j="${j}"><kbd>${L}</kbd><span><span class="zh mh">${esc(o.h)}</span>${o.p&&mkSet.pin?`<small class="py2">${esc(o.p)}</small>`:''}${o.e&&!mk.exam&&mk.shown?`<small>${esc(o.e)}</small>`:''}</span></button>`}
async function playItem(it,t){const rr=mkSet.twice?2:1;
 if(it.type==7&&it.first){for(let r=0;r<rr;r++){for(const ln of it.dlg.lines){if(t!==tok)return;setNow(ln[0]=='f'?'Woman':'Man');await playEnd('s',ln[1],ln[0],mkSet.slow);await wait(350)}if(r<rr-1)await wait(1200)}await wait(900)}
 for(let r=0;r<rr;r++){if(t!==tok)return;setNow(r?'Again':'Listen');await playEnd(it.audio[0],it.audio[1],it.audio[2],mkSet.slow);if(r<rr-1)await wait(1100)}
 if(t===tok)setNow('Choose your answer')}
function setNow(s){const e=$('now');if(e)e.textContent=s}
function renderMockQ(){
 const n=mk.items.length;
 if(mk.i>=n)return endMock();
 if(mk.i<0||mk.intro){const it=mk.items[Math.max(0,mk.i)]||mk.items[0];const p=mk.i<0?it.part:mk.items[mk.i].part,P=PARTS[p];
  $('main').innerHTML=`<div class="q panel exam"><p class="eyebrow">${mk.mode=='full'?'Full mock exam':'Part '+p+(mk.exam?' · exam mode':' · practice')}</p><h2 class="zh">${P.n}</h2><p class="ask">${P.t}</p><p class="zh tip" style="text-align:center">${P.zh}</p><p class="tip" style="text-align:center">${mkSet.twice?'Each recording is played twice':'Each recording is played once'}${mkSet.slow?', in the slow teacher voice.':'.'} ${p==7?'You hear the dialogue first, then each question.':''}</p><div class="row" style="justify-content:center"><button class="btn big2" id="go"${mk.ready===true?'':' disabled'}>${mk.ready===true?'Start '+P.n:mk.ready=='fail'?'Audio did not load — reload the page':'Loading the recordings…'}</button><button class="btn alt" id="quit">Leave</button></div></div>`;
  $('go').onclick=()=>{if(mk.i<0)mk.i=0;mk.intro=false;renderMockQ()};$('quit').onclick=()=>{mk=null;tok++;render()};return}
 const it=mk.items[mk.i],t=++tok;mk.shown=false;
 const pIdx=mk.items.filter(x=>x.part==it.part).indexOf(it)+1,pN=mk.items.filter(x=>x.part==it.part).length;
 $('main').innerHTML=`<div class="q panel exam"><div class="qh"><span>${PARTS[it.part].n} · ${it.type==7?`dialogue question ${it.qn}/${it.qt}`:`question ${pIdx} of ${pN}`}</span><span>${mk.i+1} / ${n}</span></div><div class="prog"><i style="width:${mk.i/n*100}%"></i></div>
 <div class="now"><span class="pulse"></span><b id="now">Listen</b></div>
 <div class="mopts t${it.type}">${it.opts.map((o,j)=>optHTML(it,o,j)).join('')}</div><div id="aft"></div>
 <div class="row" style="justify-content:space-between;margin-top:14px"><div class="row">${mk.exam?'':'<button class="btn alt" id="rep">Play again</button>'}</div><div class="row"><button class="btn alt" id="skip">${mk.exam?'Next':'Skip'}</button><button class="btn alt" id="quit">Leave</button></div></div></div>`;
 const pick=j=>{if(mk.ans[mk.i]!=null)return;mk.ans[mk.i]=j;const ok=j==it.a;
  document.querySelectorAll('.mopt').forEach((b,k)=>{if(mk.exam){b.classList.toggle('sel',k==j)}else{if(k==it.a)b.classList.add('ok');if(k==j&&!ok)b.classList.add('no')}});
  if(mk.exam){setTimeout(()=>{if(t===tok)next()},500);return}
  mk.shown=true;const L=LBY(it.tr[0]);
  $('aft').innerHTML=`<div class="after"><b style="color:var(${ok?'--ok':'--bad'})">${ok?'Correct.':'Not this time.'}</b> You heard: <span class="zh" style="font-size:22px">${esc(it.type==7?it.tr[0]:it.tr[0])}</span> <span class="py">${esc(it.tr[1])}</span> ${it.tr[2]?'— '+esc(it.tr[2]):''}
   ${it.type==7?`<details style="margin-top:6px"><summary>Dialogue transcript</summary>${it.dlg.lines.map(l=>`<p class="zh" style="margin:4px 0">${l[0]=='f'?'女':'男'}：${esc(l[1])}<br><small class="py2">${esc(l[2])}</small></p>`).join('')}</details>`:''}
   <div class="row" style="margin-top:8px"><button class="btn" id="nx">${mk.i+1<n?'Next question':'See results'}</button></div></div>`;
  $('nx').onclick=next;$('nx').focus()};
 const next=()=>{tok++;try{AU.el.pause()}catch(e){}mk.i++;if(mk.i<n&&mk.items[mk.i].part!=it.part){mk.intro=true}renderMockQ()};
 document.querySelectorAll('.mopt').forEach(b=>b.onclick=()=>pick(+b.dataset.j));
 $('skip').onclick=()=>{if(mk.ans[mk.i]==null)mk.ans[mk.i]=-1;next()};
 $('quit').onclick=()=>{tok++;try{AU.el.pause()}catch(e){}mk=null;render()};
 if($('rep'))$('rep').onclick=()=>{const t2=++tok;playItem({...it,first:false},t2)};
 playItem(it,t).then(()=>{if(t!==tok||!mk||!mk.exam||mk.ans[mk.i]!=null)return;let s=it.type==7?15:10;const tick=()=>{if(t!==tok||!mk||mk.ans[mk.i]!=null)return;if(s<=0){mk.ans[mk.i]=-1;next();return}setNow('Choose your answer · '+s+' s');s--;setTimeout(tick,1000)};tick()});
}
function endMock(){
 const n=mk.items.length,R=mk.items.map((it,i)=>({it,ok:mk.ans[i]==it.a,ans:mk.ans[i]})),s=R.filter(r=>r.ok).length,pc=s/n*100;
 const hist=prog['#mock']||[];hist.push({d:new Date().toLocaleDateString(undefined,{weekday:'short',day:'numeric',month:'short'}),s,n,p:pc,m:mk.mode=='full'?'Full mock':'Part '+mk.part+(mk.exam?' exam':' practice')});prog['#mock']=hist.slice(-30);
 const missW=[...new Set(R.filter(r=>!r.ok).map(r=>r.it.tr[0]).filter(h=>W.find(w=>w.h==h)))];const old=prog['#miss']||[];prog['#miss']=[...new Set([...old,...missW])].slice(-60);save();
 const byPart=[1,2,3,4,5,6,7].map(p=>{const X=R.filter(r=>r.it.part==p);return X.length?{p,n:X.length,s:X.filter(r=>r.ok).length}:null}).filter(Boolean);
 $('main').innerHTML=`<div class="q panel"><p class="eyebrow">${mk.mode=='full'?'Full mock exam':'Part '+mk.part} · results</p><div class="score">${Math.round(pc)}%</div><p>${s} of ${n} correct. ${pc>=85?'Excellent — keep this level.':pc>=70?'Good. Review the mistakes below, then try again.':'Practise the weak parts below, then take the mock again.'}</p>
 <div class="pbars">${byPart.map(b=>`<div class="pb"><span>Part ${b.p}</span><i class="bar2"><i style="width:${b.s/b.n*100}%;background:var(${b.s/b.n>=.8?'--ok':b.s/b.n>=.6?'--gold':'--bad'})"></i></i><b>${b.s}/${b.n}</b><button class="btn sm alt" data-pp="${b.p}">Practise</button></div>`).join('')}</div>
 <h3>Review your mistakes</h3>${R.filter(r=>!r.ok).map(r=>`<div class="rv"><div><span class="tag2">${PARTS[r.it.part].n}</span> <span class="zh" style="font-size:20px">${esc(r.it.tr[0])}</span> <span class="py">${esc(r.it.tr[1])}</span> ${r.it.tr[2]?'<span class="tip">'+esc(r.it.tr[2])+'</span>':''}<div class="tip">${r.ans==-1||r.ans==null?'Skipped':'You chose '+'ABCD'[r.ans]}; answer ${'ABCD'[r.it.a]}</div></div><button class="btn sm alt" data-rp="${mk.items.indexOf(r.it)}">Listen</button></div>`).join('')||'<p>No mistakes. 很好！</p>'}
 <div class="row" style="margin-top:14px">${missW.length?`<button class="btn" id="wr">Write the missed words ×15 (${missW.length})</button>`:''}<button class="btn alt" id="again">Try again</button><button class="btn alt" id="back">All parts</button></div></div>`;
 const items=mk.items,mode=mk.mode,part=mk.part,ex=mk.exam;
 $('main').querySelectorAll('[data-rp]').forEach(b=>b.onclick=()=>{const it=items[+b.dataset.rp];if(it.type==7){(async()=>{const t=++tok;for(const ln of it.dlg.lines){if(t!==tok)return;await playEnd('s',ln[1],ln[0]);await wait(300)}await playEnd('s',it.audio[1],it.audio[2])})()}else play(it.audio[0],it.audio[1],false,false,it.audio[2])});
 $('main').querySelectorAll('[data-pp]').forEach(b=>b.onclick=()=>startMock('part',+b.dataset.pp,false));
 $('again').onclick=()=>startMock(mode,part,ex);$('back').onclick=()=>{mk=null;render()};
 if($('wr'))$('wr').onclick=()=>{mk=null;queue=missW.slice();cur=queue[0];setView('write');render()};
}
