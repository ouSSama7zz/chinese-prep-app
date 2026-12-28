
/* ================= SUBJECT HUB ================= */
const SUBJ_INFO={L:{n:'听力',e:'Listening',d:new Date(2026,11,17),f:null,lt:'初级听力 I · Lessons 1–9'},
 S:{n:'口语',e:'Speaking',d:new Date(2026,11,21),f:'data_S.json',lt:'HSK 1 conversation · Lessons 6–9'},
 R:{n:'阅读',e:'Reading',d:new Date(2026,11,31),f:'data_R.json',lt:'乐读 Book 1 · Lessons 1–9'},
 C:{n:'综合',e:'Comprehensive',d:new Date(2026,11,29),f:'data_C.json',lt:'HSK Standard Course 1–2 · 30 lessons'},
 H1:{n:'HSK 1',e:'HSK 1',d:null,f:'hsk/data_H1.json',lt:'HSK 3.0 · Level 1 · 300 words',hl:1,nw:300},
 H2:{n:'HSK 2',e:'HSK 2',d:null,f:'hsk/data_H2.json',lt:'HSK 3.0 · Level 2 · 197 new words (500 in total)',hl:2,nw:197},
 H3:{n:'HSK 3',e:'HSK 3',d:null,f:'hsk/data_H3.json',lt:'HSK 3.0 · Level 3 · 491 new words (1,000 in total)',hl:3,nw:491},
 H4:{n:'HSK 4',e:'HSK 4',d:null,f:'hsk/data_H4.json',lt:'HSK 3.0 · Level 4 · 990 new words (2,000 in total)',hl:4,nw:990}};
/* My-Laoshi: from 1 Jan 2027, the day after the last exam, the app becomes an HSK 1–4 study app. Before that HSK is hidden for everyone.
   Owner preview: open the site with ?preview=laoshi (this tab only, ?preview=off to stop). */
const HS=k=>!!(k&&k[0]=='H'),EXAM_END=new Date(2027,0,1);
var LAOSHI=false;
try{const q=new URLSearchParams(location.search).get('preview');if(q=='laoshi')sessionStorage.setItem('cpa-preview','1');if(q=='off')sessionStorage.removeItem('cpa-preview');localStorage.removeItem('w15-preview');LAOSHI=new Date()>=EXAM_END||sessionStorage.getItem('cpa-preview')=='1'}catch(e){LAOSHI=new Date()>=EXAM_END}
var APPNAME=LAOSHI?'My-Laoshi':'中文 Exam prep';
try{if(LAOSHI&&!localStorage.getItem('w15-hsk-seen')){localStorage.setItem('w15-hsk-seen','1');localStorage.setItem('w15-subj','H1')}}catch(e){}
if(LAOSHI)try{document.title='My-Laoshi — HSK 1–4 · 我的老师'}catch(e){}
let SUBJ='L',DATA={},SB=null;
const SOPT_INFO={int:{n:'面试',e:'Interview',d:new Date(2026,11,21),x:'3 short questions + 2 long questions'},pre:{n:'演讲',e:'Presentation',d:new Date(2026,11,28),x:'choose 1 of 10 topics and talk about it'}};
/* Everyone takes BOTH speaking exams: interview Mon 21 Dec, presentation Mon 28 Dec. SOPT = the next one (by date). */
let SOPT=(new Date()<new Date(2026,11,22))?'int':'pre',SVIEW='';
function sDate(){return SOPT?SOPT_INFO[SOPT].d:new Date(2026,11,21)}
function setSopt(v){SOPT=v;try{localStorage.setItem('w15-sopt',v)}catch(e){}SUBJ_INFO.S.d=sDate();subjBar()}
const LS=()=>Object.keys(TITLES).map(Number).sort((a,b)=>a-b);
const CHL=l=>SUBJ=='C'?(l>15?'2·'+(l-15):'1·'+l):HS(SUBJ)?'U'+l:l;
const LN=l=>SUBJ=='C'?(l>15?'HSK 2 L'+(l-15):'HSK 1 L'+l):HS(SUBJ)?'Unit '+l:'L'+l;
const lnOf=(k,l)=>k=='C'?(l>15?'HSK 2 L'+(l-15):'HSK 1 L'+l):HS(k)?SUBJ_INFO[k].n+' Unit '+l:'L'+l;
const LCK=l=>(SUBJ=='L'?'#lc':'#lc'+SUBJ)+l;
const mockKey=k=>k=='L'?'#mock':k=='R'?'#mockR2':'#mock'+k,MKEY=()=>mockKey(SUBJ);  /* R2: Reading mock in the real 7-part format */
const daysTo=d=>d?Math.round((d-today0())/864e5):null;
// only one group is on the page: the HSK levels or the class exams
function subjKeys(){return LAOSHI&&HS(SUBJ)?['H1','H2','H3','H4']:['L','S','C','R']}
function subjBar(){SUBJ_INFO.S.d=sDate();
 $('subj').innerHTML=subjKeys().map(k=>{const s=SUBJ_INFO[k],n=daysTo(s.d);return `<button data-s="${k}" aria-pressed="${SUBJ==k}"${HS(k)?' class="hsk"':''}><span class="zh">${s.n}</span> <span class="en">${HS(k)?'Level '+s.hl:s.e}</span><small>${HS(k)?s.nw+' words':s.d?(n==1?'tomorrow':n>0?n+' days':n==0?'today':'done'):'date TBA'}</small></button>`}).join('')+(LAOSHI?`<button type="button" class="exbtn" data-ex="1"><span class="en">${HS(SUBJ)?'Class exams':'HSK 1–4'}</span><small>${HS(SUBJ)?'Dec 2026':'My-Laoshi'}</small></button>`:'');
 const I=SUBJ_INFO[SUBJ];
 if(HS(SUBJ)){document.querySelector('header h1').innerHTML=`<span class="zh">${I.n}</span> <span class="nw">My-Laoshi</span> <span class="h1zh zh">我的老师</span>`;document.querySelector('header .sub').textContent=I.lt}
 else{document.querySelector('header h1').innerHTML=`<span class="zh">${I.n}</span>${I.e} exam prep`;
 document.querySelector('header .sub').textContent=I.lt+(SUBJ=='S'?' · Interview 21 Dec + Presentation 28 Dec':'')+(I.d?' · exam '+I.d.toLocaleDateString(undefined,{weekday:'long',day:'numeric',month:'long'}):' · exam date not set yet')}
 document.querySelectorAll('nav [data-only]').forEach(b=>b.hidden=!(b.dataset.only.includes(SUBJ)||(HS(SUBJ)&&b.dataset.only.includes('H'))));const a=$('subj').querySelector('[aria-pressed="true"]');if(a)try{a.scrollIntoView({block:'nearest',inline:'nearest'})}catch(e){}
}
async function setSubj(k){
 if(k==SUBJ&&DATA[k])return;tok++;try{AU.el.pause()}catch(x){}
 SUBJ=k;try{localStorage.setItem('w15-subj',k)}catch(e){}
 qz=null;mk=null;SM=null;RM=null;queue=null;cur=null;LQ=null;lesson=HS(k)&&view!='learn'&&view!='write'?1:0;if(view=='speak'&&k!='S')view='plan';
 if(!DATA[k]){$('main').innerHTML='<p>Loading…</p>';try{const j=v=>fetch(v).then(r=>{if(!r.ok)throw 0;return r.json()});
  const [D,st]=await Promise.all([j(SUBJ_INFO[k].f),HS(k)?j('hsk/strokes_'+k+'.json').catch(()=>({})):Promise.resolve(null)]);
  if(st&&S)Object.assign(S,st);if(D.PYM)Object.assign(PYM,D.PYM);DATA[k]=D}catch(e){$('main').innerHTML='<div class="panel"><b>This subject could not load.</b> Check your connection and reload.</div>';return}}
 const D=DATA[k];if(D){arData(D);LIB=D.LIB;SENT=D.SENT;NOTES=D.NOTES;TITLES=D.TITLES;SB=D.BANK||null;if(k=='L')MOCK=D.MOCK;W=LIB.filter(w=>w.c!='pic'&&w.c!='ex').map(w=>({l:w.l,h:w.h,p:w.p,e:w.e}));meter()}
 subjBar();setView(view);WMODE='hub';render();
}
$('subj').addEventListener('click',e=>{const x=e.target.closest('[data-ex]');if(x){const h=HS(SUBJ);let to=h?'C':'H1';try{to=sessionStorage.getItem(h?'cpa-ex':'cpa-hs')||to;sessionStorage.setItem(h?'cpa-hs':'cpa-ex',SUBJ)}catch(y){}setView('plan');setSubj(to);return}const b=e.target.closest('[data-s]');if(b)setSubj(b.dataset.s)});

/* ---------- pinyin helpers for speech scoring ---------- */
const isH=c=>c>='一'&&c<='鿿';
const sylOf=s=>[...s].filter(isH).map(c=>(PYM[c]||[c])[0]);
function lcsMark(tg,got){const a=sylOf(tg),b=sylOf(got),A=[...tg].filter(isH);
 const D=Array.from({length:a.length+1},()=>new Array(b.length+1).fill(0));
 for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++)D[i][j]=a[i-1]==b[j-1]||(PYM[A[i-1]]||[]).includes(b[j-1])?D[i-1][j-1]+1:Math.max(D[i-1][j],D[i][j-1]);
 const ok=new Array(a.length).fill(false);let i=a.length,j=b.length;
 while(i&&j){if((a[i-1]==b[j-1]||(PYM[A[i-1]]||[]).includes(b[j-1]))&&D[i][j]==D[i-1][j-1]+1){ok[i-1]=true;i--;j--}else if(D[i-1][j]>=D[i][j-1])i--;else j--}
 return {r:a.length?D[a.length][b.length]/a.length:0,ok,extra:Math.max(0,b.length-D[a.length][b.length])}}
function markHTML(tg,ok){let k=0;return [...tg].map(c=>isH(c)?`<span class="${ok[k++]?'hit':'miss'}">${esc(c)}</span>`:esc(c)).join('')}
const has=(got,kw)=>{const g=sylOf(got).join(' ');return kw.split(' ').filter(Boolean).filter(w=>(' '+g+' ').includes(' '+sylOf(w).join(' ')+' '))};

/* ---------- dictation (speech → text) ---------- */
let DICT=null;(async()=>{try{DICT=window.claude&&window.claude.use?await window.claude.use('dictation'):null}catch(e){DICT=null}document.querySelectorAll('.needmic').forEach(x=>x.hidden=!DICT)})();
let REC_USER=false;
function recBtn(btn,out,cb,limit){
 if(DICT&&DICT.active()){REC_USER=true;DICT.stop().catch(()=>{});return}
 if(!DICT){cb(null,'none');return}
 const D=DICT;REC_USER=false;let txt='',done=false,tm=null,wd=null,live=false,t0=0;
 const fin=(t,r)=>{if(done)return;done=true;clearTimeout(tm);clearTimeout(wd);offs.forEach(f=>{try{f()}catch(e){}});btn.classList.remove('rec');btn.textContent=btn.dataset.lab||'🎙 Speak';cb(t,r)};
 const dead=r=>{if(DICT===D)DICT=null;document.querySelectorAll('.needmic').forEach(x=>x.hidden=true);fin(null,r)};
 const offs=[D.onFinal(e=>{txt+=e.text;if(out)out.textContent=txt.trim()}),D.onPartial(e=>{if(out)out.textContent=(txt+e.text).trim()}),
  D.onState(e=>{
   if(e.state=='listening'){clearTimeout(wd);btn.classList.add('rec');btn.textContent='■ Stop';if(!live){live=true;t0=Date.now();if(limit)tm=setTimeout(()=>{REC_USER=true;D.stop().catch(()=>{})},limit*1000)}}
   if(e.state=='idle'){const r=e.reason,t=txt.trim();
    if(!live||r=='not_granted'||r=='unavailable'){if(!t)return dead(r=='not_granted'?'not_granted':'unavailable')}
    /* long answers: some phones stop listening after a pause, so keep listening until the time is up or the student taps Stop */
    if(!REC_USER&&limit>=30&&r=='stopped'&&Date.now()-t0<limit*1000-3000){D.start({language:'zh-CN'}).catch(()=>fin(t,r));return}
    if(!t&&r=='upstream_error')return fin(null,'upstream_error');
    fin(t,r)}})];
 btn.dataset.lab=btn.dataset.lab||btn.textContent;btn.textContent='…';
 /* if the speech service never starts (no connection), fall back to self-check instead of waiting forever */
 wd=setTimeout(()=>{if(!live){try{D.stop().catch(()=>{})}catch(e){}dead('unavailable')}},6000);
 D.start({language:'zh-CN'}).catch(err=>{const c=err&&err.code;if(c=='not_granted'||c=='unavailable')dead(c);else fin(null,c||'error')});
}
const micNote=r=>r=='not_granted'?'Microphone not allowed — use self-check instead.':r=='rate_limited'?'Busy — try again in a moment.':r=='none'?'Speech recognition works in Chrome/Edge or the Claude desktop app. Use self-check here.':'';

function preL(){return Promise.all((mkSet.slow?['ssf','ssm','wsf','wsm']:['sf','sm','wf','wm']).flatMap(x=>Array.from({length:(IDX.nL&&IDX.nL[x])||(IDX.n&&IDX.n[x])||0},(_,i)=>loadB(x.slice(0,-1),x.slice(-1),i))))}
/* ---------- teacher playback: slow, pause, normal ---------- */
async function teach(kind,key){const t=++tok;await playEnd(kind,key,VOICE,true);if(t!==tok)return;await wait(500);if(t!==tok)return;await playEnd(kind,key,VOICE,false)}

/* ================= SPEAK (practice) ================= */
function renderSpeak(){
 const ls=lesson?[lesson]:LS(),T=SB.TEXTS,sp=prog['#sp']||{};
 let h=`<section class="hero"><div><p class="eyebrow">Speaking practice · listen → repeat → check</p><h2>Say it like the teacher</h2><p>Tap <b>Teacher</b> to hear it slowly, then at normal speed. Then press <b>🎙 Speak</b> and say it. Green characters were heard correctly; red ones were missed — listen again and repeat.</p><p class="tip needmic" ${DICT?'':'hidden'}>The checker hears words, not perfect tones: always compare your voice with the teacher.</p><p class="tip">${DICT?'':'Speech recognition is not available in this view (it works in Chrome/Edge and the Claude desktop app). You can still practise with self-check.'}</p></div></section>`;
 for(const l of ls){
  const words=W.filter(w=>w.l==l);
  h+=`<section class="lesson"><div class="lhead"><span class="lnum">${l}</span><div><h2 class="zh">${esc(TITLES[l][0])}</h2><p class="py2">${esc(TITLES[l][1])} · ${esc(TITLES[l][2])}</p></div></div>
  <h4>Text — read each line aloud <span class="tip">课文 · shadowing</span></h4>${(T[l]||[]).map((x,i)=>spLine(x[1],x[2],x[3],'t'+l+'.'+i,sp)).join('')}
  <h4>Words — say each word <span class="tip">生词</span></h4><div class="spw">${words.map(w=>spLine(w.h,w.p,w.e,'w'+w.h,sp,true)).join('')}</div></section>`}
 $('main').innerHTML=h;
 $('main').onclick=e=>{const b=e.target.closest('button');if(!b)return;const row=b.closest('[data-k]');if(!row)return;const k=row.dataset.k,tg=row.dataset.t,kind=row.dataset.kind;
  if(b.dataset.a=='teach')teach(kind,tg);
  else if(b.dataset.a=='play')play(kind,tg,false);
  else if(b.dataset.a=='slow')play(kind,tg,true);
  else if(b.dataset.a=='rec'){const out=row.querySelector('.heard');recBtn(b,out,(got,r)=>{
    if(got==null){row.querySelector('.res').innerHTML=`<span class="tip">${micNote(r)}</span> <button class="btn sm alt" data-a="self" data-v="2">I said it right</button><button class="btn sm alt" data-a="self" data-v="0">Not yet</button>`;return}
    const m=lcsMark(tg,got),sc=m.r>=.9&&m.extra<=1?2:m.r>=.6?1:0;out.innerHTML=got?esc(got):'(nothing heard)';
    row.querySelector('.tg').innerHTML=markHTML(tg,m.ok);
    row.querySelector('.res').innerHTML=`<b class="${sc==2?'okt':sc?'mid':'badt'}">${sc==2?'✓ Clear — 很好！':sc?'Almost — repeat after the teacher':'Not clear yet — listen and try again'} (${Math.round(m.r*100)}%)</b>`;
    const P=prog['#sp']||{};P[k]=Math.max(P[k]||0,sc);prog['#sp']=P;save();row.querySelector('.st2').textContent=['','●','●●'][P[k]]||'';
   },12)}
  else if(b.dataset.a=='self'){const P=prog['#sp']||{};P[k]=Math.max(P[k]||0,+b.dataset.v);prog['#sp']=P;save();row.querySelector('.res').innerHTML=+b.dataset.v?'<b class="okt">Saved ✓</b>':'<span class="tip">Listen to the teacher a few more times, then try again.</span>'}
 };
}
function spLine(h,p,e,k,sp,word){const kind=word?'w':'s';return `<div class="spl${word?' w':''}" data-k="${esc(k)}" data-t="${esc(h)}" data-kind="${kind}"><div class="stx"><div class="zh tg">${esc(h)}</div><div class="sp">${esc(p)}</div><div class="se">${esc(e)}</div><div class="heard zh"></div><div class="res"></div></div><div class="row"><button class="btn sm" data-a="teach">Teacher</button><button class="btn sm alt" data-a="play" aria-label="Play">▶</button><button class="btn sm alt" data-a="slow">Slow</button><button class="btn sm rb" data-a="rec">🎙 Speak</button><span class="st2" title="best score">${['','●','●●'][sp[k]||0]||''}</span></div></div>`}

/* ================= SPEAKING MOCK ================= */
const SPARTS=[null,{n:'朗读词语',e:'Read the words aloud',k:8,t:5,pts:2},{n:'朗读句子',e:'Read the sentences aloud',k:4,t:15,pts:2},{n:'听后回答',e:'Listen to the question and answer it',k:4,t:20,pts:2},
 {n:'看图说话',e:'Look at the picture and say one sentence',k:3,t:20,pts:2},{n:'完成对话',e:'Reply to your partner (role play)',k:3,t:20,pts:2},{n:'成段表达',e:'Talk about a topic for about one minute',k:1,t:75,pts:6},
 {n:'简短回答',e:'Interview · short question — answer in one full sentence',k:3,t:20,pts:2},{n:'详细回答',e:'Interview · long question — answer in 4–5 sentences',k:2,t:90,pts:6},{n:'主题演讲',e:'Presentation — talk about your topic (about 1–2 minutes)',k:1,t:150,pts:6}];
const BIGP=p=>p==6||p==8||p==9;
let SM=null;
function spItems(part,topic){const B=SB,lines=Object.values(B.TEXTS).flat(),it=[];
 const QEN={"苹果在哪儿？": "Where are the apples?", "你们学校里有医院吗？": "Is there a hospital in your school?", "医院在哪儿？": "Where is the hospital?", "你喜欢吃什么水果？": "What fruit do you like to eat?", "这儿的水能喝吗？": "Can you drink the water here?", "你喜欢喝热水还是冷水？": "Do you like to drink hot water or cold water?", "你妈妈什么时候来北京？": "When is your mother coming to Beijing?", "你能在北京住几天？": "How many days can you stay in Beijing?", "你哪天来北京？": "Which day are you coming to Beijing?", "你坐几点的飞机？": "What time is your flight?", "现在几点？": "What time is it now?", "你吃饭了吗？": "Have you eaten?", "你是几号？": "What number are you? (e.g. your number in the queue)", "你怎么了？": "What’s wrong with you?", "他在中国工作几年了？": "How many years has he worked in China?", "你几点睡觉？": "What time do you go to bed?", "你叫什么名字？": "What is your name?", "你是哪国人？": "What country are you from?", "你今年多大？": "How old are you this year?", "你家有几口人？": "How many people are in your family?", "你住在哪儿？": "Where do you live?", "你喜欢喝什么？": "What do you like to drink?", "你每天几点起床？": "What time do you get up every day?", "你什么时候回国？": "When are you going back to your country?"};
 const shortIt=q=>({part:7,audio:q[0],qshow:[q[0],q[1]],qe:QEN[q[0]]||'',model:[q[2],q[3],q[4]],kw:q[5],kind:'s'});
 const longIt=q=>({part:8,audio:q[0],qshow:[q[0],q[1]],qe:q[2],hint:q[3],lines:q[4],model:q[4][0],kw:q[5],kind:'s'});
 if(part=='int'){shuffle(B.SHORT).slice(0,3).forEach(q=>it.push(shortIt(q)));shuffle(B.LONG).slice(0,2).forEach(q=>it.push(longIt(q)));return it}
 if(part==7){shuffle(B.SHORT).slice(0,6).forEach(q=>it.push(shortIt(q)));return it}
 if(part==8){shuffle(B.LONG).slice(0,3).forEach(q=>it.push(longIt(q)));return it}
 if(part==9){const T=B.PRES[topic||0],ML=myTalk(topic||0,true)||T[4];it.push({part:9,topic:T,model:[ML[0][0],ML[0][1],ML[0][2]],lines:ML,kind:'s'});return it}
 const pick=(a,n)=>shuffle(a).slice(0,n);
 if(!part||part==1)pick(W.filter(w=>!/[A-Za-z]/.test(w.h)),8).forEach(w=>it.push({part:1,show:w.h,tg:w.h,model:[w.h,w.p,w.e],kind:'w',kw:w.h}));
 if(!part||part==2)pick(lines.filter(x=>x[1].length>=6),4).forEach(x=>it.push({part:2,show:x[1],tg:x[1],model:[x[1],x[2],x[3]],kind:'s'}));
 if(!part||part==3)pick(B.QA,4).forEach(q=>it.push({part:3,audio:q[0],qshow:[q[0],q[1]],model:[q[2],q[3],q[4]],kw:q[5],kind:'s'}));
 if(!part||part==4)pick(B.PIC,3).forEach(q=>it.push({part:4,pic:q[0],model:[q[1],q[2],q[3]],kw:q[4],kind:'s'}));
 if(!part||part==5)pick(B.DIA,3).forEach(q=>it.push({part:5,audio:q[0],qshow:[q[0],q[1]],model:[q[2],q[3],q[4]],kw:q[5],kind:'s'}));
 if(!part||part==6)pick(B.TALK,1).forEach(q=>it.push({part:6,topic:q,model:null,kind:'s'}));
 return it}
function startSM(part,exam,topic){SM={part,exam,topic,items:spItems(part,topic),i:0,sc:[],got:[]};renderSMQ()}
function picHTML(p){if(Array.isArray(p)){if(p[0]=='clock')return svgPic(clockPic(p[1],p[2]));if(p[0]=='cal')return svgPic(calPage(p[1]+'月',String(p[2]),p[2]+' '+['','Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][p[1]]))}return svgPic(p)}
function renderMockS(){
 if(SM)return renderSMQ();if(PC&&SUBJ=='S'&&(SVIEW||SOPT)=='pre')return renderCoach();const hist=prog[MKEY()]||[],pb=prog['#pres']||{},B=SB;
 const sav=()=>{try{localStorage.setItem('w15-mk',JSON.stringify(mkSet))}catch(x){}};
 const generic=`<div class="pgrid">${SPARTS.slice(1,7).map((p,i)=>`<article class="pcard"><span class="pn">${i+1}</span><div><b class="zh">${p.n}</b><p>${p.e}</p><p class="tip">${p.k} item${p.k>1?'s':''} · ${p.t}s to answer · ${p.pts} pts each</p></div><div class="row"><button class="btn sm" data-sp="${i+1}">Practise</button></div></article>`).join('')}</div>`;
 const slw=`<label class="auto"><input type="checkbox" id="slw"${mkSet.slow?' checked':''}> Slow teacher voice for the questions</label>`;
 const mic=DICT?'Your speech is checked automatically, and you can hear the model answer.':'Speech recognition is not available here, so you will mark yourself after hearing the model answer — be strict.';
 let h='';
 const SV=SVIEW||SOPT,tab=k=>{const o=SOPT_INFO[k],n=daysTo(o.d);return `<button class="btn ${SV==k?'':'alt'}" data-sv="${k}">${k=='int'?'① ':'② '}<span class="zh">${o.n}</span> ${o.e} · ${o.d.toLocaleDateString(undefined,{weekday:'short',day:'numeric',month:'short'})} · ${n==1?'tomorrow':n>0?n+' days':n==0?'today':'done'}</button>`};
 h=`<div class="row" style="margin:0 0 12px">${tab('int')}${tab('pre')}</div>`;
 if(SV=='int'){
  const o=SOPT_INFO.int,n=daysTo(o.d);
  h+=`<section class="hero"><div><p class="eyebrow">Speaking exam 1 of 2: <span class="zh">面试</span> Interview · ${o.d.toLocaleDateString(undefined,{weekday:'long',day:'numeric',month:'long'})} · ${n>0?n+' days left':n==0?'today':'done'}</p><h2>Interview mock exam</h2>
  <p><b>3 short questions</b> (one full sentence each, 20 s) + <b>2 long questions</b> (4–5 sentences, 90 s). The question is played; you answer out loud. Short answers score 0–2, long answers 0–6: <b>18 points</b>. ${mic}</p>
  <div class="row"><button class="btn" id="intx">Start interview mock (exam mode)</button><button class="btn alt" data-sp="7">Practise short questions</button><button class="btn alt" data-sp="8">Practise long questions</button></div>${slw}
  <p class="tip">Long questions in your bank: ${B.LONG.map(q=>`<span class="zh">${esc(q[0])}</span>`).join(' · ')}</p></div></section>
  <details class="panel"><summary><b>More practice</b> — the 6 general speaking parts</summary>${generic}</details>`;
 } else {
  const o=SOPT_INFO.pre,n=daysTo(o.d);
  h+=`<section class="hero"><div><p class="eyebrow">Speaking exam 2 of 2: <span class="zh">演讲</span> Presentation · ${o.d.toLocaleDateString(undefined,{weekday:'long',day:'numeric',month:'long'})} · ${n>0?n+' days left':n==0?'today':'done'}</p><h2>Prepare your presentation</h2>
  <p>Pick your topic and follow the <b>5-step coach</b>: listen → build your own talk → memorize → say it all → exam practice. In the exam you get 60 s to prepare, then up to 2½ minutes to talk. Scored 0–6 on length, words from your lessons, and covering the topic. ${mic}</p>
  ${B.PRES.length?'':`<div class="panel warn"><b>The 10 presentation topics are coming soon.</b> They will be added here as soon as the teacher gives them. Until then, practise <b>Part 6 · 成段表达</b> (one-minute talk) below — it trains the same skill.</div>`}</div></section>
  ${B.PRES.length?'':`<div class="row" style="margin:12px 0"><button class="btn" data-sp="6">Practise a one-minute talk (Part 6)</button></div>`}${B.PRES.length?presHelp(B,pb):''}
  <details class="panel"><summary><b>More practice</b> — the 6 general speaking parts</summary>${generic}</details>`;
 }
 $('main').innerHTML=h+histHTML(hist);
 $('main').querySelectorAll('[data-sv]').forEach(b=>b.onclick=()=>{SVIEW=b.dataset.sv;PC=null;renderMockS();window.scrollTo(0,0)});
 if($('intx'))$('intx').onclick=()=>startSM('int',true);
 if($('slw'))$('slw').onchange=e=>{mkSet.slow=e.target.checked;sav()};
 $('main').querySelectorAll('[data-tp]').forEach(b=>b.onclick=()=>startSM(9,false,+b.dataset.tp));
 presBind();
 $('main').querySelectorAll('[data-sp]').forEach(b=>b.onclick=()=>startSM(+b.dataset.sp,false));
}
function histHTML(hist){return hist.length?`<section class="panel"><h3>Your results</h3>${hist.slice().reverse().slice(0,8).map(x=>`<div class="hrow"><span>${esc(x.d)}</span><span>${esc(x.m)}</span><b>${Math.round(x.p)}%</b></div>`).join('')}</section>`:''}
async function renderSMQ(){
 const it=SM.items[SM.i],P=SPARTS[it.part],n=SM.items.length,t=++tok;
 let prompt='';
 if(it.part<=2)prompt=`<div class="zh big2">${esc(it.show)}</div>`;
 if(it.part==3||it.part==5||it.part==7||it.part==8)prompt=`<p class="tip">${it.part==8?'Listen to the question. Answer in 4–5 full sentences.':it.part==5?'Your partner says this. Reply.':'Listen to the question. Answer in a full sentence.'}</p>${it.part>=7?`<div class="zh big3" id="qtx">${esc(it.qshow[0])}</div><div class="sp">${esc(it.qshow[1])}</div>${it.qe?`<div class="se">${esc(it.qe)}</div>`:''}${it.part==8&&!SM.exam?`<p class="tip">Ideas: <span class="zh">${esc(it.hint)}</span></p>`:''}`:`<div class="zh big3" id="qtx">${SM.exam?'🔊 …':esc(it.qshow[0])}</div>${SM.exam?'':`<div class="sp">${esc(it.qshow[1])}</div>`}`}<button class="btn sm alt" id="rpl">▶ Play again</button>`;
 if(it.part==4)prompt=`<div class="bigpic">${picHTML(it.pic)}</div><p class="tip">Say one full sentence about the picture.</p>`;
 if(it.part==9){const T=it.topic;prompt=`<div class="zh big3">${esc(T[0])}</div><p>${esc(T[2])}</p><p class="tip">Outline — say 1–2 sentences for each point:</p><ol class="outl">${T[3].map(x=>`<li class="zh">${esc(x)}</li>`).join('')}</ol><p class="tip">Start with <span class="zh">大家好！</span> and finish with <span class="zh">谢谢大家！</span></p><div class="row"><button class="btn sm alt" id="prep">Start 60 s preparation</button><span id="ptm" class="tmr"></span></div>`}
 if(it.part==6){const T=it.topic;prompt=`<div class="zh big3">${esc(T[0])}</div><p>${esc(T[1])}</p><p class="tip">Ideas: <span class="zh">${esc(T[2])}</span> — say 4–6 sentences.</p>`}
 $('main').innerHTML=`<div class="q panel"><div class="qtop"><span class="tag2">Part ${it.part} · <span class="zh">${P.n}</span></span><span>${SM.i+1} / ${n}</span></div><p class="eyebrow">${esc(P.e)}</p>${prompt}
 <div class="recbox"><button class="btn rb big" id="rec">🎙 Answer</button><span id="tmr" class="tmr"></span><div class="heard zh" id="heard"></div></div><div id="fb"></div>
 <div class="row" style="margin-top:12px"><button class="btn alt" id="skip">${DICT?'Skip':'I answered — show the model'}</button><button class="btn alt" id="quit">Quit</button></div></div>`;
 $('quit').onclick=()=>{SM=null;tok++;renderMockS()};
 const doneItem=(sc,got)=>{SM.sc[SM.i]=sc;SM.got[SM.i]=got;if(SM.exam){next()}else showFb(it,sc,got)};
 const next=()=>{tok++;try{DICT&&DICT.active()&&DICT.stop()}catch(e){}SM.i++;if(SM.i>=n)endSM();else renderSMQ()};
 const selfMark=()=>{$('rec').hidden=true;$('skip').hidden=true;$('fb').innerHTML=modelHTML(it)+`<p><b>Mark yourself:</b></p><div class="row">${[0,1,2].map(v=>`<button class="btn sm alt" data-m="${v}">${v} — ${['missed it','partly right','fully right, clear'][v]}</button>`).join('')}${BIGP(it.part)?'<p class="tip">For long answers your mark is ×3 (0, 3 or 6).</p>':''}</div>`;
  $('fb').querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{const v=+b.dataset.m*(BIGP(it.part)?3:1);SM.sc[SM.i]=v;SM.got[SM.i]=null;next()});playModel(it)};
 $('skip').onclick=()=>{if(DICT){SM.sc[SM.i]=0;SM.got[SM.i]='';if(SM.exam)next();else showFb(it,0,'')}else selfMark()};
 let left=P.t,iv=null;const tick=()=>{if($('tmr'))$('tmr').textContent=left+'s'};
 if($('prep'))$('prep').onclick=()=>{let pl=60;const pt=$('ptm');$('prep').disabled=true;const ti=setInterval(()=>{if(!$('ptm')){clearInterval(ti);return}pl--;pt.textContent='Prepare: '+pl+'s';if(pl<=0){clearInterval(ti);pt.textContent='Time to speak — press Answer';}},1000)};
 $('rec').onclick=()=>{const b=$('rec');if(!(DICT&&DICT.active())){tok++;try{AU.el.pause()}catch(x){}try{speechSynthesis.cancel()}catch(x){}}recBtn(b,$('heard'),(got,r)=>{clearInterval(iv);if($('tmr'))$('tmr').textContent='';if(got==null){$('heard').innerHTML=`<span class="tip">${micNote(r)||'Speech check did not work — mark yourself.'}</span>`;selfMark();return}if(!got){$('heard').innerHTML='<span class="tip">I did not hear anything. Tap Answer and speak clearly, or tap Skip.</span>';return}doneItem(scoreS(it,got),got)},P.t);
  if(DICT){left=P.t;tick();clearInterval(iv);iv=setInterval(()=>{left--;tick();if(left<=0)clearInterval(iv)},1000)}};
 if(it.audio){const pl=async()=>{const tt=++tok;await playEnd('s',it.audio,'f',mkSet.slow);if(SM.exam&&tt===tok){await wait(700);if(tt===tok)await playEnd('s',it.audio,'f',mkSet.slow)}};if($('rpl'))$('rpl').onclick=pl;await wait(300);if(t!==tok)return;await pl();}
}
function playModel(it){if(it.part==8||it.part==9){(async()=>{const tt=++tok;for(const x of it.lines){if(tt!==tok)return;await auPlay('s',x[0],VOICE);await wait(250)}})();return}if(it.part==6){(async()=>{const tt=++tok;for(const x of it.topic[3]){if(tt!==tok)return;await playEnd('s',x[0],VOICE);await wait(250)}})()}else auPlay(it.kind,it.model[0],VOICE)}
function modelHTML(it){if(it.part==8||it.part==9)return `<div class="model"><b>${it.part==9?'Model presentation':'Model answer'}</b>${it.lines.map(x=>`<div class="zh">${esc(x[0])}</div><div class="sp">${esc(x[1])}</div><div class="se">${esc(x[2])}</div>`).join('')}<button class="btn sm alt" data-pm="1">▶ Listen</button></div>`;if(it.part==6)return `<div class="model"><b>Model talk</b>${it.topic[3].map(x=>`<div class="zh">${esc(x[0])}</div><div class="sp">${esc(x[1])}</div><div class="se">${esc(x[2])}</div>`).join('')}<button class="btn sm alt" data-pm="1">▶ Listen</button></div>`;
 return `<div class="model"><b>${it.part<=2?'Teacher reading':'Model answer'}</b><div class="zh big3">${esc(it.model[0])}</div><div class="sp">${esc(it.model[1])}</div><div class="se">${esc(it.model[2])}</div><button class="btn sm alt" data-pm="1">▶ Listen</button> <button class="btn sm alt" data-pm="2">Slow</button></div>`}
function scoreS(it,got){
 if(!got)return 0;const hz=[...got].filter(isH).length;
 if(it.part<=2){const m=lcsMark(it.tg,got);return m.r>=.9&&m.extra<=2?2:m.r>=.6?1:0}
 if(it.part==6||it.part==8||it.part==9){const all=(it.part==6?it.topic[3]:it.lines).map(x=>x[0]).join('');const big=it.part==9;const L=hz>=(big?60:30)?2:hz>=(big?30:15)?1:0;const used=W.filter(w=>w.h.length>1&&got.includes(w.h)).length+W.filter(w=>w.h.length==1&&got.includes(w.h)).length/3;const V=used>=6?2:used>=3?1:0;const m=lcsMark(all,got);const C=m.r>=.3?2:m.r>=.15?1:0;return L+V+C}
 const k=it.kw.split(' ').filter(Boolean),hit=has(got,it.kw).length,m=lcsMark(it.model[0],got);
 if(hit==k.length&&hz>=3)return 2;if(hit*2>=k.length||m.r>=.5)return 1;return 0}
function showFb(it,sc,got){const mx=BIGP(it.part)?6:2;$('rec').hidden=true;$('skip').hidden=true;
 const tgt=it.part<=2?it.tg:it.model[0];const m=got?lcsMark(tgt,got):null;
 $('fb').innerHTML=`<p class="score2 ${sc==mx?'okt':sc?'mid':'badt'}">${sc} / ${mx}</p>${got&&it.part<=2?`<div class="zh big3">${markHTML(tgt,m.ok)}</div><p class="tip">Red = not heard clearly.</p>`:''}${modelHTML(it)}<button class="btn" id="nx">Next</button>`;
 $('fb').querySelectorAll('[data-pm]').forEach(b=>b.onclick=()=>b.dataset.pm=='2'?auPlay(it.kind,it.model[0],VOICE,true):playModel(it));
 $('nx').onclick=()=>{tok++;SM.i++;if(SM.i>=SM.items.length)endSM();else renderSMQ()}}
function endSM(){
 const R=SM.items.map((it,i)=>({it,s:SM.sc[i]||0,mx:BIGP(it.part)?6:2,got:SM.got[i]})),S=R.reduce((a,r)=>a+r.s,0),M=R.reduce((a,r)=>a+r.mx,0),pc=S/M*100;
 const byPart=[1,2,3,4,5,6,7,8,9].map(p=>{const X=R.filter(r=>r.it.part==p);return X.length?{p,n:X.reduce((a,r)=>a+r.mx,0),s:X.reduce((a,r)=>a+r.s,0)}:null}).filter(Boolean);
 const hist=prog[MKEY()]||[];hist.push({d:new Date().toLocaleDateString(undefined,{weekday:'short',day:'numeric',month:'short'}),s:S,n:M,p:pc,m:SM.part=='int'?'Interview mock':SM.part==9?'Presentation: '+SM.items[0].topic[0]:SM.part?'Part '+SM.part:'Full mock',pt:byPart});if(SM.part==9){const P9=prog['#pres']||{};P9[SM.topic||0]=Math.max(P9[SM.topic||0]||0,S);prog['#pres']=P9}prog[MKEY()]=hist.slice(-30);
 const missW=[...new Set(R.filter(r=>r.s<r.mx&&r.it.part==1).map(r=>r.it.tg))];const old=prog['#miss']||[];prog['#miss']=[...new Set([...old,...missW])].slice(-60);save();
 const weak=byPart.slice().sort((a,b)=>a.s/a.n-b.s/b.n).filter(b=>b.s/b.n<.8);
 $('main').innerHTML=`<div class="q panel"><p class="eyebrow">${SM.part=='int'?'Interview mock':SM.part==9?'Presentation mock':SM.part?'Part '+SM.part:'Full speaking mock'} · results</p><div class="score">${S} / ${M}</div><p>${Math.round(pc)}% — ${pc>=85?'Excellent. Keep it fresh with one practice a day.':pc>=65?'Good base. Fix the weak parts below.':'Needs work: start with the weakest part below.'}</p>
 <div class="pbars">${byPart.map(b=>`<div class="pb"><span title="${SPARTS[b.p].e}">Part ${b.p}</span><i class="bar2"><i style="width:${b.s/b.n*100}%;background:var(${b.s/b.n>=.8?'--ok':b.s/b.n>=.6?'--gold':'--bad'})"></i></i><b>${b.s}/${b.n}</b><button class="btn sm alt" data-pp="${b.p}">Practise</button></div>`).join('')}</div>
 ${weak.length?`<div class="panel warn"><b>Revise first:</b> ${weak.map(b=>`Part ${b.p} (${SPARTS[b.p].e}, ${Math.round(b.s/b.n*100)}%)`).join(' → ')}</div>`:''}
 <h3>Your answers</h3>${R.map((r,i)=>`<div class="rv"><div><span class="tag2">P${r.it.part}</span> <span class="zh">${esc(r.it.part==6||r.it.part==9?r.it.topic[0]:r.it.part==8?r.it.qshow[0]:r.it.model[0])}</span> <b class="${r.s==r.mx?'okt':r.s?'mid':'badt'}">${r.s}/${r.mx}</b>${r.got!=null?`<div class="tip">Heard: <span class="zh">${esc(r.got||'—')}</span></div>`:''}</div><button class="btn sm alt" data-ri="${i}">▶ Model</button></div>`).join('')}
 <div class="row" style="margin-top:14px">${missW.length?`<button class="btn" id="wr">Learn the missed words again (${missW.length})</button>`:''}<button class="btn alt" id="again">Try again</button><button class="btn alt" id="back">All parts</button><button class="btn alt" id="spk">Practise speaking</button></div></div>`;
 addFb('S:mock:'+(SM.part||'full'),SM.part=='int'?'Speaking interview mock':SM.part==9?'Speaking presentation mock':SM.part?'Speaking mock part '+SM.part:'Speaking full mock');
 const its=SM.items,part=SM.part,ex=SM.exam,tp=SM.topic;SM=null;
 $('main').querySelectorAll('[data-ri]').forEach(b=>b.onclick=()=>playModel(its[+b.dataset.ri]));
 $('main').querySelectorAll('[data-pp]').forEach(b=>b.onclick=()=>startSM(+b.dataset.pp,false));
 $('again').onclick=()=>startSM(part,ex,tp);$('back').onclick=()=>renderMockS();$('spk').onclick=()=>{setView('speak');render()};
 if($('wr'))$('wr').onclick=()=>learnQueue(missW);
}

/* ================= READING MOCK (multiple choice bank) ================= */
let RM=null;
const rmKey=p=>SUBJ=='R'?(p?'q'+p:'full2'):(p?'p'+p:'full');
/* --- Reading exam format (BANK.V=2). Item types: tf picture true/false · py write pinyin · or order words · pm sentence→picture · qa question↔response · cl word bank · rd reading --- */
const PYV={a:'āáǎà',e:'ēéěè',i:'īíǐì',o:'ōóǒò',u:'ūúǔù','ü':'ǖǘǚǜ'},PYR={};for(const v in PYV)[...PYV[v]].forEach((x,i)=>PYR[x]=[v,i+1]);
// letters without tones + the tone of each letter position; accepts "mèimei", "mei4mei", "nv3'er2"
function pyRead(s){let L='',T=[];for(let ch of String(s).normalize('NFC').toLowerCase().replace(/u:/g,'ü').replace(/v/g,'ü')){
  if(PYR[ch]){L+=PYR[ch][0];T.push([L.length-1,PYR[ch][1]])}else if(/[a-zü]/.test(ch))L+=ch;else if(/[1-4]/.test(ch)&&L)T.push([L.length-1,+ch])}
 return{L,T}}
function pyCheck(inp,sy){const A=pyRead(inp),W0=sy.map(pyRead),L=W0.map(x=>x.L).join('');if(!A.L)return{empty:true};if(A.L!==L)return{ok:false,why:'letters'};
 let at=0;const bad=[];W0.forEach((w,i)=>{const t=(w.T[0]||[0,0])[1],g=A.T.filter(x=>x[0]>=at&&x[0]<at+w.L.length).map(x=>x[1]);if(t?g.length!=1||g[0]!=t:g.length)bad.push(sy[i]);at+=w.L.length});
 return bad.length?{ok:false,why:'tones',bad}:{ok:true}}
// put a tone mark on the last syllable typed
function pyTone(s,t){const b=[...s].map(ch=>ch),low=b.map(ch=>PYR[ch]?PYR[ch][0]:ch.toLowerCase()=='v'?'ü':ch);let e=low.length-1;while(e>=0&&!/[aeiouü]/.test(low[e]))e--;if(e<0)return s;let st=e;while(st>0&&/[aeiouü]/.test(low[st-1]))st--;
 for(let i=st;i<=e;i++)b[i]=low[i];const g=low.slice(st,e+1).join('');let k=g.search(/[ae]/);if(k<0)k=g.indexOf('ou')>=0?g.indexOf('o'):g.length-1;b[st+k]=PYV[low[st+k]][t-1];return b.join('')}
function rSets(pool,n){const by={};pool.forEach(q=>(by[q.set]=by[q.set]||[]).push(q));return shuffle(Object.values(by)).slice(0,n).map(a=>a.slice())}
// n items whose tags never overlap, plus one extra as a wrong option
function rGroup(pool,n,used){const out=[],tags=new Set();for(const q of shuffle(pool.filter(q=>!used.has(q.h)))){if(q.g.some(t=>tags.has(t)))continue;q.g.forEach(t=>tags.add(t));out.push(q);if(out.length==n+1)break}out.slice(0,n).forEach(q=>used.add(q.h));return out}
function pickR(p,full){const B=SB.MC.filter(q=>q.p==p),k=SB.PARTS[p-1].k,sh=q=>{const o=shuffle(q.o.map((x,j)=>[x,j]));return{...q,o:o.map(x=>x[0]),a:o.findIndex(x=>x[1]==q.a)}};
 if(p==1){const n=full?k:10,ws=shuffle([...new Set(B.map(q=>q.h))]).slice(0,n),no=Math.floor(n/2)+(Math.random()<.5&&n%2?1:0);return shuffle(ws.map((h,i)=>shuffle(B.filter(q=>q.h==h&&q.a==(i<no?1:0)))[0]))}
 if(p==2||p==3)return shuffle(B).slice(0,full?k:p==2?10:8);
 if(p==4||p==5){const used=new Set();let out=[];for(let r=0;r<(full?1:2);r++){const G=rGroup(B,k,used),flip=p==5&&r%2==(full?+(Math.random()<.5):1),O=shuffle(G),v=q=>p==4?q.pic:flip?q.h:q.r;out=out.concat(G.slice(0,k).map(q=>({...q,flip,q0:flip?q.r:q.h,o:O.map(v),a:O.indexOf(q)})))}return out}
 if(p==6)return rSets(B,full?1:2).flatMap(s=>{const O=shuffle(s[0].ws);return shuffle(s).map(q=>({...q,o:O,a:O.indexOf(q.r)}))});
 const S3=rSets(B,99),a=S3.filter(s=>s.length==3),b=S3.filter(s=>s.length==2);return (full?[a[0],b[0]]:[a[0],b[0],a[1],b[1]]).flat().map(sh)}
const rText=q=>q.t=='py'?`${esc(q.s[0])}<u class="pyu">${esc(q.s[1])}</u>${esc(q.s[2])}`:q.t=='pm'?esc(q.h):q.t=='qa'?esc(q.q0):esc(q.h||'');
const rRight=q=>q.t=='tf'?(q.a?'✗ 错 (no)':'✓ 对 (yes)'):q.t=='py'?q.sy.map((s,i)=>i&&/^[aeoāáǎàēéěèōóǒò]/.test(s)?"'"+s:s).join(''):q.t=='or'?q.tk.join('')+q.end:q.t=='pm'?'ABCDEF'[q.a]:String(q.o[q.a]);
function rChose(q,v){if(v==null||v==='')return'Skipped';return q.t=='tf'?(v?'✗ 错':'✓ 对'):q.t=='pm'?'ABCDEF'[v]:q.t=='py'||q.t=='or'?String(v):String(q.o[v])}
function rOk(q,v){if(v==null||v==='')return false;if(q.t=='py')return !!pyCheck(v,q.sy).ok;if(q.t=='or'){const s=q.tk.join('');return v===s||q.alt.includes(v)}return v==q.a}
const RTASK={tf:'Does the word match the picture?',py:'Write the pinyin of the underlined characters, with tones.',or:'Tap the words in the right order.',pm:'Which picture matches the sentence?',cl:'Choose the right word for the blank.',rd:'Read the text and answer the question.'};
/* Pinyin / English help on the question. Practice: on at the start; full mock: off, like the real exam. Remembered for each on this device.
   It never shows the answer: part 1 keeps the English, part 2 the underlined pinyin, part 6 the English sentence until the student has answered. */
let RHELP={p:[1,1],m:[0,0]};try{RHELP=Object.assign(RHELP,JSON.parse(localStorage.getItem('cpa-rhelp')||'{}'))}catch(e){}
const rhOn=()=>RHELP[RM&&RM.exam?'m':'p'],rGL=s=>(SB.GL||{})[s]||['',''];
const rOptH=o=>{const g=rGL(o);return `<small class="rh"><i class="rh-p">${esc(g[0])}</i><i class="rh-e">${esc(g[1])}</i></small>`};
function rQH(q){let p=q.hp||'',e=q.he||'';if(q.t=='tf')p=q.x.split(' — ')[0].replace(q.h,'').trim();else if(q.t=='qa')[p,e]=rGL(q.q0);
 return `<div class="rh rh-q">${p?`<i class="rh-p">${esc(p)}</i>`:''}${e?`<i class="rh-e">${q.t=='or'?'Say this: ':''}${esc(e)}</i>`:q.t=='tf'?'<i class="rh-e rh-n">English: after you answer</i>':q.t=='cl'?'<i class="rh-e rh-n">English sentence: after you answer</i>':''}</div>`}
const rTog=()=>`<div class="rtog" role="group" aria-label="Help on the question"><button type="button" data-rh="0" aria-pressed="${!!rhOn()[0]}">拼 Pinyin</button><button type="button" data-rh="1" aria-pressed="${!!rhOn()[1]}">EN English</button></div>`;
function rTogBind(){const box=$('main').querySelector('.r2'),set=()=>{box.classList.toggle('no-p',!rhOn()[0]);box.classList.toggle('no-e',!rhOn()[1]);if(RM.exam&&(rhOn()[0]||rhOn()[1]))RM.help=true};set();
 box.querySelectorAll('[data-rh]').forEach(b=>b.onclick=()=>{const k=+b.dataset.rh,v=rhOn();v[k]=v[k]?0:1;b.setAttribute('aria-pressed',!!v[k]);try{localStorage.setItem('cpa-rhelp',JSON.stringify(RHELP))}catch(e){}set()})}
const RZH=s=>/[\u4e00-\u9fff]/.test(s)?'zh':'';
// show the question from its top
function rTop(){const q=$('main').querySelector('.q');if(!q)return;const y=q.getBoundingClientRect().top,nav=document.querySelector('nav'),off=nav&&/sticky|fixed/.test(getComputedStyle(nav).position)&&innerWidth>600?nav.offsetHeight:0;if(y<off||y>off+160)window.scrollTo(0,Math.max(0,scrollY+y-off-10))}
function renderRQ2(){const it=RM.items[RM.i],n=RM.items.length,P=SB.PARTS[it.p-1],ex=RM.exam;++tok;let body='',pick=[];
 const opts=it.o&&it.t!='tf'&&it.t!='pm'?`<div class="opts${it.t=='cl'?' bank':''}">${it.o.map((o,j)=>`<button class="opt oh" data-o="${j}"><b>${'ABCDEF'[j]}</b> <span class="${RZH(o)}">${esc(o)}</span>${rOptH(o)}</button>`).join('')}</div>`:'';
 if(it.t=='tf')body=`<div class="bigpic">${picHTML(it.pic)}</div><div class="zh big3">${esc(it.h)}</div>${rQH(it)}<div class="opts two"><button class="opt" data-o="0"><b>✓</b> <span class="zh">对</span> Yes</button><button class="opt" data-o="1"><b>✗</b> <span class="zh">错</span> No</button></div>`;
 else if(it.t=='py')body=`<div class="zh rsent">${rText(it)}</div>${rQH(it)}<input id="pyin" class="pyin" lang="en" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="done" placeholder="pinyin" aria-label="Pinyin"><div class="tones" role="group" aria-label="Tone of the last syllable">${['ā','á','ǎ','à'].map((x,i)=>`<button class="btn alt" data-tn="${i+1}" aria-label="Tone ${i+1}">${x}</button>`).join('')}<button class="btn alt" data-tn="u">ü</button></div><p class="tip">Type a syllable, then tap its tone. Or use numbers: <b>mei4mei</b>. No mark for the light tone.</p>`;
 else if(it.t=='or'){pick=it.sf||(it.sf=(()=>{let s;do{s=shuffle(it.tk.map((x,i)=>i))}while(s.every((x,i)=>x==i));return s})());body=`${rQH(it)}<div class="orow zh" id="orow" aria-live="polite"></div><div class="obank zh" id="obank"></div>`}
 else if(it.t=='pm')body=`<div class="zh rsent">${rText(it)}</div>${rQH(it)}<div class="picopts">${it.o.map((o,j)=>`<button class="opt pic" data-o="${j}" aria-label="Picture ${'ABCDEF'[j]}"><b>${'ABCDEF'[j]}</b>${picHTML(o)}</button>`).join('')}</div>`;
 else if(it.t=='rd')body=`<div class="rtext zh">${esc(it.tx)}</div><div class="rh rh-t"><i class="rh-p">${esc(it.py)}</i><i class="rh-e">${esc(it.e)}</i></div><div class="zh rsent">${rText(it)}</div>${rQH(it)}${opts}`;
 else body=`<div class="zh rsent">${rText(it)}</div>${rQH(it)}${opts}`;
 $('main').innerHTML=`<div class="q panel r2"><div class="qtop"><span class="tag2">Part ${it.p} · <span class="zh">${esc(P.n)}</span> ${esc(P.py||'')}</span><span>${RM.i+1} / ${n}</span></div>${rTog()}<p class="eyebrow">${it.t=='qa'?(it.flip?'This is the answer. Choose its question.':'Choose the right response.'):RTASK[it.t]}</p>${body}<div id="hb"></div><div id="fb"></div>
 <div class="row" id="rbtn" style="margin-top:12px">${it.t=='py'||it.t=='or'?`<button class="btn" id="chk">${ex?'Next':'Check'}</button>`:''}${ex?'<button class="btn alt" id="skp">Skip</button>':''}<button class="btn alt" id="quit">Quit</button></div></div>`;
 rTogBind();const next=()=>{tok++;RM.i++;RM.i>=n?(endRM(),rTop()):renderRQ2()};
 rTop();
 hintUI(hintsR(it),{a:it.a,sel:'[data-o]',used:()=>{(RM.hn=RM.hn||{})[RM.i]=1},say:()=>{const s=it.t=='tf'?it.h:it.w;if(s)speak(s,false,true)}});
 const done=v=>{if(RM.ans[RM.i]!==undefined)return;hintOff();RM.ans[RM.i]=v;if(ex)return next();const ok=rOk(it,v),pc=it.t=='py'?pyCheck(v,it.sy):null;
  $('main').querySelectorAll('[data-o]').forEach(x=>{const k=+x.dataset.o;if(k==it.a)x.classList.add('ok');else if(k==v)x.classList.add('no')});
  if($('chk'))$('chk').remove();if($('pyin')){$('pyin').readOnly=true;$('pyin').classList.add(ok?'ok':'no')}
  $('fb').innerHTML=`<p class="${ok?'okt':'badt'}"><b>${ok?'✓ Correct':'✗ Answer: <span class="'+RZH(rRight(it))+'">'+esc(rRight(it))+'</span>'}</b></p>${pc&&pc.why=='tones'?'<p>The letters are right. Check the tones.</p>':''}<p>${esc(it.x)}</p>${it.t=='qa'?`<p class="tip">${esc(it.e)}</p>`:''}${it.t=='rd'?`<details><summary>Pinyin and English of the text</summary><p>${esc(it.py)}</p><p class="tip">${esc(it.e)}</p></details>`:''}${it.w?`<button class="btn sm alt" data-say="${esc(it.w)}">▶ ${esc(it.w)}</button> `:''}<button class="btn" id="nx">Next</button>`;
  const sb=$('fb').querySelector('[data-say]');if(sb)sb.onclick=()=>play('w',sb.dataset.say,false);$('nx').onclick=next;try{$('nx').scrollIntoView({block:'nearest'})}catch(e){}};
 $('quit').onclick=()=>{RM=null;tok++;renderMockR()};if($('skp'))$('skp').onclick=()=>done(null);
 $('main').querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>done(+b.dataset.o));
 if(it.t=='py'){const I=$('pyin'),sub=()=>{const v=I.value.trim();if(/[\u4e00-\u9fff]/.test(v)){$('fb').innerHTML='<p class="badt">Write pinyin with English letters, not Chinese characters.</p>';return}if(!pyRead(v).L){I.focus();return}done(v)};
  $('main').querySelectorAll('[data-tn]').forEach(b=>{b.onpointerdown=e=>e.preventDefault();b.onclick=()=>{if(I.readOnly)return;I.value=b.dataset.tn=='u'?I.value+'ü':pyTone(I.value,+b.dataset.tn);I.focus()}});
  I.onkeydown=e=>{if(e.key=='Enter'&&!e.isComposing){e.preventDefault();sub()}};$('chk').onclick=sub;if(matchMedia('(min-width:900px)').matches)I.focus()}
 if(it.t=='or'){let sel=[];const draw=()=>{const off=RM.ans[RM.i]!==undefined;$('orow').innerHTML=sel.map(i=>`<button class="chipw" data-rm="${i}">${esc(it.tk[i])}<small class="rh-p">${esc(rGL(it.tk[i])[0])}</small></button>`).join('')+(sel.length?`<span class="oend">${it.end}</span>`:'<span class="tip">Your sentence</span>');$('obank').innerHTML=pick.map(i=>`<button class="chipw" data-ad="${i}"${sel.includes(i)?' disabled':''}>${esc(it.tk[i])}<small class="rh-p">${esc(rGL(it.tk[i])[0])}</small></button>`).join('');$('chk').disabled=sel.length<it.tk.length;
   $('orow').querySelectorAll('[data-rm]').forEach(b=>b.onclick=()=>{if($('chk')){sel=sel.filter(x=>x!=+b.dataset.rm);draw()}});$('obank').querySelectorAll('[data-ad]').forEach(b=>b.onclick=()=>{if($('chk')){sel.push(+b.dataset.ad);draw()}})};draw();$('chk').onclick=()=>done(sel.map(i=>it.tk[i]).join(''))}
}
function balanceMC(items){const out=items.map(q=>{const o=q.o.map((x,j)=>[x,j]);return{...q,_o:shuffle(o)}});const by={};out.forEach(q=>(by[q._o.length]=by[q._o.length]||[]).push(q));
 for(const k in by){const L=by[k],K=+k;let seq=[];while(seq.length<L.length){let b=shuffle([...Array(K).keys()]);if(seq.length&&b[0]==seq[seq.length-1])b.push(b.shift());seq=seq.concat(b)}
  L.forEach((q,i)=>{let ci=q._o.findIndex(x=>x[1]==q.a);const t=seq[i];[q._o[ci],q._o[t]]=[q._o[t],q._o[ci]];q.o=q._o.map(x=>x[0]);q.a=t;delete q._o})}
 return out}
function startRM(part,exam){const B=SB.MC,P=SB.PARTS;let it=[];
 if(SB.V==2){for(const p of part?[part]:P.map((x,i)=>i+1))it=it.concat(pickR(p,!part));RM={part,exam,items:it,i:0,ans:[]};return renderRQ2()}
 const parts=part?[part]:P.map((p,i)=>i+1);
 for(const p of parts){const pool=B.filter(q=>q.p==p);it=it.concat(shuffle(pool).slice(0,part?Math.min(12,pool.length):P[p-1].k))}
 RM={part,exam,items:balanceMC(it),i:0,ans:[]};renderRMQ()}
function renderMockR(){
 if(RM)return SB.V==2?renderRQ2():renderRMQ();const hist=prog[MKEY()]||[],P=SB.PARTS;
 $('main').innerHTML=`<section class="hero"><div><p class="eyebrow">${SUBJ=='R'?'Reading':SUBJ_INFO[SUBJ].e} mock exam · ${P.length} parts</p><h2>Practise the ${SUBJ=='R'?'reading':SUBJ_INFO[SUBJ].e} exam</h2><p>${esc(SB.INTRO)}</p><div class="row"><button class="btn" data-rf="1">Full mock (${P.reduce((a,p)=>a+p.k,0)} questions)</button></div>${SB.MC.some(q=>q.au)?`<label class="auto"><input type="checkbox" id="slw"${mkSet.slow?' checked':''}> Slow teacher voice for listening questions</label>`:''}</div></section>
 <div class="pgrid">${P.map((p,i)=>`<article class="pcard"><span class="pn">${i+1}</span><div><b class="zh">${esc(p.n)}</b>${p.py?`<small class="sp">${esc(p.py)}</small>`:''}<p>${esc(p.e)}</p><p class="tip">${SB.V==2&&i==0?new Set(SB.MC.filter(q=>q.p==1).map(q=>q.h)).size:SB.MC.filter(q=>q.p==i+1).length} questions in the bank · ${p.k} in the full mock</p></div><div class="row"><button class="btn sm" data-rp="${i+1}">Practise</button></div></article>`).join('')}</div>${histHTML(hist)}`;
 if($('slw'))$('slw').onchange=e=>{mkSet.slow=e.target.checked;try{localStorage.setItem('w15-mk',JSON.stringify(mkSet))}catch(x){}};
 $('main').querySelectorAll('[data-rp]').forEach(b=>b.onclick=()=>startRM(+b.dataset.rp,false));$('main').querySelector('[data-rf]').onclick=()=>startRM(0,true);
}
function renderRMQ(){const it=RM.items[RM.i],n=RM.items.length,P=SB.PARTS[it.p-1];const t=++tok;
 $('main').innerHTML=`<div class="q panel"><div class="qtop"><span class="tag2">Part ${it.p} · <span class="zh">${esc(P.n)}</span></span><span>${RM.i+1} / ${n}</span></div><p class="eyebrow">${esc(P.e)}</p>
 ${it.au?`<div class="row"><button class="btn" id="pl">▶ Play again</button><button class="btn alt" id="pls">${mkSet.slow?'Normal speed':'Slow'}</button></div>`:''}
 <div class="rq">${it.q}</div><div class="opts">${it.o.map((o,j)=>`<button class="opt" data-o="${j}"><b>${'ABCD'[j]}</b> <span class="${/[\u4e00-\u9fff]/.test(o)?'zh':''}">${esc(o)}</span></button>`).join('')}</div><div id="hb"></div><div id="fb"></div>
 <div class="row" style="margin-top:12px"><button class="btn alt" id="quit">Quit</button></div></div>`;
 $('quit').onclick=()=>{RM=null;tok++;renderMockR()};
 const playAu=async(slow,times)=>{const tt=++tok;for(let r=0;r<times;r++){for(const a of it.au){if(tt!==tok)return;await auPlay(a[0],a[1],a[2],slow);await wait(350)}if(r<times-1)await wait(900)}};
 if(it.au){$('pl').onclick=()=>playAu(mkSet.slow,1);$('pls').onclick=()=>playAu(!mkSet.slow,1);setTimeout(()=>{if(RM&&RM.items[RM.i]===it)playAu(mkSet.slow,RM.exam?2:1)},250)}
 rTop();hintUI(hintsMC(it),{a:it.a,used:()=>{(RM.hn=RM.hn||{})[RM.i]=1},say:()=>it.au?playAu(mkSet.slow,1):it.w&&speak(it.w,false,true)});
 $('main').querySelectorAll('[data-o]').forEach(b=>b.onclick=()=>{if(RM.ans[RM.i]!=null)return;hintOff();const j=+b.dataset.o;RM.ans[RM.i]=j;
  if(RM.exam){tok++;RM.i++;RM.i>=n?endRM():renderRMQ();return}
  $('main').querySelectorAll('[data-o]').forEach(x=>{const k=+x.dataset.o;if(k==it.a)x.classList.add('ok');else if(k==j)x.classList.add('no')});
  $('fb').innerHTML=`<p class="${j==it.a?'okt':'badt'}"><b>${j==it.a?'✓ Correct':'✗ Answer: '+'ABCD'[it.a]}</b></p>${it.tx?`<p class="zh">${esc(it.tx)}</p>`:''}${it.x&&it.x!==it.tx?`<p class="tip">${esc(it.x)}</p>`:''}${it.w?`<button class="btn sm alt" data-say="${esc(it.w)}">▶ ${esc(it.w)}</button> `:''}<button class="btn" id="nx">Next</button>`;
  const sb=$('fb').querySelector('[data-say]');if(sb)sb.onclick=()=>play('w',sb.dataset.say,false);$('nx').onclick=()=>{tok++;RM.i++;RM.i>=n?endRM():renderRMQ()}});
}
// a question in the results list
function rvQ(q){const s=`<span class="tag2">P${q.p}</span> `;if(q.t=='tf')return s+`<span class="rvp">${picHTML(q.pic)}</span> <span class="zh">${esc(q.h)}</span>`;if(q.t=='pm')return s+`<span class="zh">${esc(q.h)}</span> <span class="rvp">${picHTML(q.pic)}</span>`;if(q.t=='or')return s+`<span class="zh">${(q.sf||[]).map(i=>esc(q.tk[i])).join(' / ')}</span>`;return s+`<span class="zh">${rText(q)}</span>`}
function endRM(){const V2=SB.V==2,R=RM.items.map((it,i)=>({it,ok:V2?rOk(it,RM.ans[i]):RM.ans[i]==it.a,ans:RM.ans[i]})),s=R.filter(r=>r.ok).length,n=R.length,pc=s/n*100,P=SB.PARTS;
 const byPart=P.map((p,i)=>{const X=R.filter(r=>r.it.p==i+1);return X.length?{p:i+1,n:X.length,s:X.filter(r=>r.ok).length}:null}).filter(Boolean);
 const hist=prog[MKEY()]||[];hist.push({d:new Date().toLocaleDateString(undefined,{weekday:'short',day:'numeric',month:'short'}),s,n,p:pc,m:RM.part?'Part '+RM.part:'Full mock'+(RM.help||RM.hn?' (with help)':''),pt:byPart});prog[MKEY()]=hist.slice(-30);
 const missW=[...new Set(R.filter(r=>!r.ok&&r.it.w).map(r=>r.it.w).filter(h=>W.find(w=>w.h==h)))];const old=prog['#miss']||[];prog['#miss']=[...new Set([...old,...missW])].slice(-60);save();
 const weak=byPart.slice().sort((a,b)=>a.s/a.n-b.s/b.n).filter(b=>b.s/b.n<.8);
 $('main').innerHTML=`<div class="q panel"><p class="eyebrow">${RM.part?'Part '+RM.part:'Full reading mock'} · results</p><div class="score">${Math.round(pc)}%</div><p>${s} of ${n} correct.${RM.hn?` 💡 ${Object.keys(RM.hn).length} question${Object.keys(RM.hn).length==1?'':'s'} with a hint.`:''}</p>
 <div class="pbars">${byPart.map(b=>`<div class="pb"><span title="${esc(P[b.p-1].e)}">Part ${b.p}</span><i class="bar2"><i style="width:${b.s/b.n*100}%;background:var(${b.s/b.n>=.8?'--ok':b.s/b.n>=.6?'--gold':'--bad'})"></i></i><b>${b.s}/${b.n}</b><button class="btn sm alt" data-pp="${b.p}">Practise</button></div>`).join('')}</div>
 ${weak.length?`<div class="panel warn"><b>Revise first:</b> ${weak.map(b=>`Part ${b.p} — ${esc(P[b.p-1].e)} (${Math.round(b.s/b.n*100)}%)`).join(' → ')}</div>`:''}
 <h3>Review your mistakes</h3>${R.filter(r=>!r.ok).map(r=>`<div class="rv"><div><div class="rq sm">${V2?rvQ(r.it):r.it.q}</div><div class="tip">${V2?'You: <span class="zh">'+esc(rChose(r.it,r.ans))+'</span> · answer <b class="zh">'+esc(rRight(r.it))+'</b> — '+esc(r.it.x)+(r.it.t=='qa'?' '+esc(r.it.e):'')+'</div>':(r.ans==null?'Skipped':'You chose '+esc(r.it.o[r.ans]))+` · answer <b class="zh">${esc(r.it.o[r.it.a])}</b>${r.it.x?' — '+esc(r.it.x):''}</div>`}${r.it.au?`<button class="btn sm alt" data-rau="${R.indexOf(r)}">▶ Listen</button>`:''}</div></div>`).join('')||'<p>No mistakes. 很好！</p>'}
 <div class="row" style="margin-top:14px">${missW.length?`<button class="btn" id="wr">Learn the missed words again (${missW.length})</button>`:''}<button class="btn alt" id="again">Try again</button><button class="btn alt" id="back">All parts</button></div></div>`;
 addFb(SUBJ+':mock:'+rmKey(RM.part),SUBJ_INFO[SUBJ].e+(RM.part?' mock part '+RM.part:' full mock'));
 const part=RM.part,ex=RM.exam;RM=null;
 $('main').querySelectorAll('[data-rau]').forEach(b=>b.onclick=async()=>{const it=R[+b.dataset.rau].it,tt=++tok;for(const a of it.au){if(tt!==tok)return;await auPlay(a[0],a[1],a[2]);await wait(300)}});
 $('main').querySelectorAll('[data-pp]').forEach(b=>b.onclick=()=>startRM(+b.dataset.pp,false));$('again').onclick=()=>startRM(part,ex);$('back').onclick=()=>renderMockR();
 if($('wr'))$('wr').onclick=()=>learnQueue(missW);
}

/* ================= PLAN for Speaking / Reading ================= */
/* ---- personal plan: always starts today, keeps only unfinished work, most important first ----
   Steps have fixed ids; prog['#pt'+subject] = {id: day it was ticked}. The list for today is frozen once a day (prog['#pd'+subject]) so it does not change while the student works. */
const planTicks=k=>prog[planKeyOf(k)]||{},doneBefore=(k,id)=>{const v=planTicks(k)[id];return !!v&&v!==dayKey()};
function planTick(k,id,on){const p=planTicks(k);if(on)p[id]=dayKey();else delete p[id];prog[planKeyOf(k)]=p;save()}
// one study time a day for all exams together; every exam that is still open gets a share, the nearest one the most
const PLAN_MIN=[120,180,240,360],planMin=()=>+prog['#pbAll']||240;
const planShare=(k,d)=>{const w=x=>{const n=Math.round((examDay(x)-d)/864e5);return n<=0?0:n==1?3:(x=='C'?1.5:1)*(n<=4?1.2:1)},all=['S','C','R'].reduce((a,x)=>a+w(x),0);return all?w(k)/all:0};
const REPGO=/^(full|weak|mock|review)(:|$)/;  // REPGO: steps that are done again and again, so old study time does not count
// p: 1 = most important … 4 = only if there is time
function planTasks(k){const ls=LS(),T=[],hasD=l=>DATA[k].DLG&&DATA[k].DLG[l],n=l=>W.filter(w=>w.l==l).length,add=(p,go,t,id)=>T.push({id:id||go,go,t,p,s:T.length});
 if(k=='S'){add(1,'mock','Fill in 👤 My information, pick your topic (📌) and build your talk: coach steps 1 and 2','mock#1');add(1,'mock','Memorize your talk: coach step 3','mock#2');add(1,'mock','Say it all, then exam practice: coach steps 4 and 5 (4/6 or more)','mock#3');
  ls.forEach(l=>{add(2,'learn:'+l,`${LN(l)}: learn the ${n(l)} words (listen, hanzi, pinyin, meaning) and say each one out loud`,'lib:'+l);add(3,'speak:'+l,`${LN(l)}: repeat the text line by line (Speak)`);add(3,'lc:'+l,`${LN(l)}: lesson check`);if(hasD(l))add(4,'dlg:'+l,`${LN(l)}: dialogues`)})}
 else if(k=='R'){const P=SB.PARTS,pt=i=>add(1,'mockp:'+i,`Mock part ${i}: ${P[i-1].e}`);
  add(1,'full','Full mock (35 questions): see the exam and find your weak parts','full#1');pt(1);pt(2);
  ls.forEach((l,i)=>{add(2,'learn:'+l,`${LN(l)}: learn the ${n(l)} words (listen, hanzi, pinyin, meaning)`,'lib:'+l);if(i%2==1&&3+(i>>1)<=7)pt(3+(i>>1))});if(ls.length<10)for(let i=3+(ls.length>>1);i<=7;i++)pt(i)}
 else{const two=l=>/HSK 2/.test(LN(l));  // short on time: the mock and the newer HSK 2 words come before the basic HSK 1 words
  add(1,'full','Full mock exam: find your weak parts first','full#1');
  ls.forEach(l=>{add(two(l)?1.2:1.5,'learn:'+l,`${LN(l)}: learn the ${n(l)} words (listen, hanzi, pinyin, meaning)`,'lib:'+l);add(2,'lc:'+l,`${LN(l)}: lesson check`);if(hasD(l))add(3,'dlg:'+l,`${LN(l)}: dialogues, listen first`)})}
 return T}
const planLast=k=>k=='S'?[{id:'mock#4',go:'mock',t:'Final rehearsal: hear the model once, then give your talk twice with the timer',p:1,s:900}]:
 [{id:'full#2',go:'full',t:'Final full mock: aim for 85% or more',p:1,s:900},{id:'weak#1',go:'weak',t:'Check Weak areas and repeat your lowest part',p:1,s:901},{id:'review#1',go:'review',t:'Learn again the words you missed',p:2,s:902}];
const planExamDay=k=>k=='S'?[{id:'x#1',go:'mock',t:'Warm-up: say your talk once or twice out loud, slowly'},{id:'x#2',go:'mock',t:'Speaking exam today: presentation. Speak slowly and clearly. 加油！'}]:
 [{id:'x#1',go:'weak',t:'Short warm-up: your weakest part once'},{id:'x#2',go:'mock',t:`${SUBJ_INFO[k].e} exam today. Read every question carefully. 加油！`}];
const recMin=x=>{const r=estMin(x.go,x.t);return r?Math.max(5,Math.round(r/5)*5):0};
const leftMin=x=>REPGO.test(x.go)?recMin(x):Math.max(0,recMin(x)-mins(stepSec(x.go,x.t)));
// already done without a tick: enough study time, lesson check passed, words known, coach stars
function planKnown(k,x){const [g,l]=x.go.split(':');
 if(k=='S'&&g=='mock'){const my=prog['#myTopic'];if(my==null)return false;const d=n=>pcDone(my,n);return x.id=='mock#1'?d(1)&&d(2):x.id=='mock#2'?d(3):x.id=='mock#3'?d(4)&&d(5):false}
 if(x.id=='full#1')return (prog[mockKey(k)]||[]).some(h=>/^Full/.test(h.m||''));
 if(REPGO.test(x.go))return false;if(leftMin(x)<=0)return true;const L=W.filter(w=>w.l==l);
 if(g=='lc'){const b=(prog[LCK(+l)]||{}).b;return b!=null&&L.length>0&&b/L.length>=.8}
 if(g=='learn')return L.length>0&&L.filter(w=>isMem(w.h)).length/L.length>=.9;return false}
function planAdapt(k){const n=daysTo(examDay(k)),short=k=='C'&&n<=2,t0=today0(),D=i=>new Date(t0.getFullYear(),t0.getMonth(),t0.getDate()+i),tk=dayKey(),ticks=planTicks(k),all=planTasks(k),last=planLast(k).map(x=>short&&x.id=='full#2'?{...x,p:4}:x);
 const mk=(x,b0)=>({pk:x.id,go:x.go,t:x.t,p:x.p,b0:b0==null?(REPGO.test(x.go)?stepSec(x.go,x.t):0):b0}),out=[];out.all=[...all,...last];
 if(n<0){out.push({d:t0,items:out.all.map(x=>mk(x))});return out}
 const exam={d:D(n),items:planExamDay(k).map(x=>mk(x))};if(n==0){out.push(exam);return out}
 const B=planMin(k),busy=new Set(calEvents().map(v=>+v.d)),now=new Date(),tonight=Math.max(0,23*60-now.getHours()*60-now.getMinutes());
 let sn=prog['#pd'+k];if(sn&&(sn.day!==tk||sn.b!==B||sn.v!==2||!Array.isArray(sn.ids)))sn=null;const inS=new Set(sn?sn.ids:[]);
 const cap=[];for(let i=0;i<n;i++)cap.push(Math.min((busy.has(+D(i))?.5:1)*B,i==0&&!sn?tonight:1e4)*planShare(k,D(i)));if(!sn){cap[0]=Math.max(0,cap[0]-out.all.filter(x=>ticks[x.id]===tk).reduce((s,x)=>s+recMin(x),0));if(cap[0]<10&&n>1)cap[0]=0}
 const open=x=>!ticks[x.id]&&!inS.has(x.id)&&!planKnown(k,x),F=last.filter(x=>open(x)&&x.p<4),fin=[];let fs=0;
 for(const x of F){const m=recMin(x);if(!fin.length||fs+m<=cap[n-1]*1.15){fin.push(x);fs+=m}}
 const rest=cap.map((v,i)=>Math.max(0,v-(i==n-1?fs:0)));if(sn&&n>1)rest[0]=0;if(sn&&n==1)rest[0]=0;
 // choose what fits: priority first, then the order of the lessons
 let room=rest.reduce((a,b)=>a+b,0);const pool=all.filter(open).map(x=>({...x,m:Math.max(5,leftMin(x))})),pick=[];
 for(const x of pool.slice().sort((a,b)=>a.p-b.p||a.s-b.s)){if(x.m<=room){pick.push(x);room-=x.m}}
 pick.sort((a,b)=>a.s-b.s);const days=cap.map(()=>[]);let i=0,u=0;while(i<n&&!rest[i])i++;
 for(const x of pick){while(i<n&&(!rest[i]||(u>0&&u+x.m>rest[i]*1.1))){i++;u=0}if(i>=n)break;days[i].push(x);u+=x.m;x.in=1}
 if(!sn){const now0=[...days[0],...(n==1?fin:[])];
  if(cap[0]>0&&now0.length){const base={};now0.forEach(x=>{if(REPGO.test(x.go))base[x.id]=stepSec(x.go,x.t)});sn=prog['#pd'+k]={v:2,day:tk,b:B,ids:now0.map(x=>x.id),base};save()}}
 const by=Object.fromEntries(out.all.map(x=>[x.id,x])),ids=sn?sn.ids.filter(id=>by[id]):[],also=Object.keys(ticks).filter(id=>ticks[id]===tk&&by[id]&&!ids.includes(id));
 const today=[...ids,...also].map(id=>mk(by[id],REPGO.test(by[id].go)?(sn&&sn.base&&sn.base[id]!=null?sn.base[id]:0):0));if(today.length)out.push({d:t0,items:today});
 for(let j=1;j<n;j++){const it=[...days[j],...(j==n-1?fin.filter(x=>!inS.has(x.id)):[])];if(it.length)out.push({d:D(j),items:it.map(x=>mk(x))})}
 out.push(exam);const seen=new Set(out.flatMap(d=>d.items.map(x=>x.pk)));
 out.extra=[...pool,...F].filter(x=>!seen.has(x.id)).map(x=>mk(x));out.B=B;return out}
/* numbers for the progress card and the admin page */
function planScore(k,P,PS){const imp=P.all.filter(x=>x.p<=2),T=planTicks(k),ok=x=>!!T[x.id]||planKnown(k,x),sum=a=>a.reduce((s,x)=>s+recMin(x),0);
 const all=sum(imp),done=imp.reduce((s,x)=>s+(ok(x)?recMin(x):REPGO.test(x.go)?0:recMin(x)-leftMin(x)),0),miss=(P.extra||[]).filter(x=>x.p<=2),m1=sum(miss.filter(x=>x.p<2));
 PS.adapt=true;PS.overall=PS.rate=all?done/all:1;PS.missMin=sum(miss);PS.status=m1?'bad':PS.missMin?'warn':'good';PS.catchUp=[];PS.catchMin=0;
 try{const st=JSON.parse(localStorage.getItem('w15-stats')||'{}');st[k]={rate:Math.round(PS.rate*100),all:Math.round(PS.overall*100),catchUp:PS.missMin,status:PS.status,u:Date.now()};localStorage.setItem('w15-stats',JSON.stringify(st))}catch(e){}
 return PS}
function planCard(P,PS){const t=P.find(d=>+d.d==+today0()),i=P.indexOf(t),D=i>=0?PS.days[i]:null,rec=D?D.row.reduce((a,s)=>a+s.rec,0):0,T=planTicks(SUBJ),sp=D?D.row.reduce((a,s,j)=>a+(T[t.items[j].pk]?s.rec:Math.min(s.sp,s.rec)),0):0,nd=t?t.items.filter(x=>T[x.pk]).length:0,left=daysTo(examDay(SUBJ));
 const more=t&&left>1&&nd==t.items.length&&P.some(d=>+d.d>+today0()&&+d.d<+examDay(SUBJ)&&d.items.length);
 const msg=PS.status=='bad'?`There is not enough time for everything. The plan keeps the most important steps; the others are under “If you have more time”.`:PS.status=='warn'?'The most important steps fit. A few others are under “If you have more time”.':'All the important steps fit in the days you have left.';
 return `<section class="prog ${PS.status}"><div class="prog-top"><h3>Your plan</h3><span class="pstat ${PS.status}">${PS.status=='good'?'Everything fits':PS.status=='warn'?'Main steps fit':'Short on time'}</span></div>
 <div class="pgrid"><div><b>${t?nd+'/'+t.items.length:'—'}</b><span>steps done today</span></div><div><b>${rec?fmtMin2(Math.max(0,rec-sp)*60):'—'}</b><span>left for today</span></div><div><b>${Math.round(PS.overall*100)}%</b><span>of the important work</span></div><div><b>${left}</b><span>day${left==1?'':'s'} to the exam</span></div></div>
 <i class="bar2 pbar"><i style="width:${Math.min(100,Math.round(PS.overall*100))}%"></i></i><p class="tip">${msg}</p>
 <div class="hpace" role="group" aria-label="Study time a day"><span>My study time a day (all exams together)</span>${PLAN_MIN.map(m=>`<button type="button" data-pb="${m}" aria-pressed="${P.B==m}">${m/60} h</button>`).join('')}</div>
 ${more?'<p><button type="button" class="btn sm" data-more="1">Today is done. Give me the next steps</button></p>':''}</section>`}
function planBind(P){const m=$('main');m.querySelectorAll('[data-pb]').forEach(b=>b.onclick=()=>{prog['#pbAll']=+b.dataset.pb;delete prog['#pd'+SUBJ];save();renderPlanX()});
 const x=m.querySelector('[data-more]');if(x)x.onclick=()=>{const nx=P.find(d=>+d.d>+today0()&&+d.d<+examDay(SUBJ)),sn=prog['#pd'+SUBJ]||{v:2,day:dayKey(),b:planMin(SUBJ),ids:[],base:{}};if(!nx)return;nx.items.slice(0,2).forEach(i=>{sn.ids.push(i.pk);if(REPGO.test(i.go))(sn.base=sn.base||{})[i.pk]=stepSec(i.go,i.t)});prog['#pd'+SUBJ]=sn;save();renderPlanX()}}
const planX=()=>HS(SUBJ)?planH():planAdapt(SUBJ);
function renderPlanX(){
 const I=SUBJ_INFO[SUBJ],P=planX(),pk=planKeyOf(SUBJ),pd=prog[pk]||{},hist=prog[MKEY()]||[],days=daysTo(I.d),hk=HS(SUBJ),ad=!hk;
 const lessons=LS().map(l=>{const Q=W.filter(w=>w.l==l);return{l,n:Q.length,d:Q.filter(w=>isMem(w.h)).length,b:(prog[LCK(l)]||{}).b}});
 const t0=+today0(),PS=planStats(P.map(day=>({d:day.d,items:day.items})));if(ad)planScore(SUBJ,P,PS);
 $('main').innerHTML=(hk?hHero(P,hist):'')+(hk?'':`<section class="hero"><div><p class="eyebrow">${I.e} exam · ${esc(I.lt)}</p><h2>${days==1?'Exam tomorrow — 明天考试':days>0?days+' days to the exam':days==0?'Exam today — 加油！':'Exam finished'}</h2><p>${days==0?'':'This plan starts today and is made for you. Days you missed are not shown: the work that is still open is spread over the days you have left, most important first.'} ${hist.length?'Last mock: <b>'+Math.round(hist[hist.length-1].p)+'%</b>.':''}</p>${days==0?'':estNote()}</div></section>`)+`
 ${ad?(days>0?planCard(P,PS):''):progCard(PS)}
 <div class="days">${P.map((day,i)=>{const isT=+day.d==t0,past=+day.d<t0;return `<section class="day${isT?' today':''}${past?' past':''}"><h3>${day.d.toLocaleDateString(undefined,{weekday:'long',day:'numeric',month:'short'})}${isT?' <span class="tag">Today</span>':''}${dayHead(PS,i)}</h3>${catchUp(PS,i)}${day.items.map((x,j)=>`<label class="step"><input type="checkbox" data-pk="${esc(x.pk)}" ${pd[x.pk]?'checked':''}><span>${esc(x.t)}${stepTime(PS,i,j)}</span><button class="btn sm alt" data-go="${x.go}">Open</button></label>`).join('')}</section>`}).join('')}</div>
 ${P.extra&&P.extra.length?`<details class="panel pextra"><summary><b>If you have more time</b> <small>${P.extra.length} steps that are not in the plan</small></summary>${P.extra.map(x=>`<label class="step"><input type="checkbox" data-pk="${esc(x.pk)}"><span>${esc(x.t)}<small class="est">⏱ about ${fmtMin(recMin(x))}</small></span><button class="btn sm alt" data-go="${x.go}">Open</button></label>`).join('')}</details>`:''}
 <section class="panel" style="margin-top:18px"><h3 style="margin-top:0">Your ${hk?'units':'lessons'}</h3><div class="lgrid">${lessons.map(x=>`<button class="lcard" data-go="learn:${x.l}"><b>${SUBJ=='C'||hk?LN(x.l):'Lesson '+x.l}</b><span class="zh">${esc(TITLES[x.l][0])}</span><i class="bar2"><i style="width:${x.n?x.d/x.n*100:0}%"></i></i><small>${x.d}/${x.n} memorized · check ${x.b!=null?x.b+'/'+x.n:'not taken'}</small></button>`).join('')}</div></section>`;
 $('main').querySelectorAll('[data-pk]').forEach(c=>c.onchange=()=>{const y=scrollY;planTick(SUBJ,c.dataset.pk,c.checked);renderPlanX();window.scrollTo(0,y)});
 if(ad)planBind(P);
 $('main').querySelectorAll('[data-go]').forEach(b=>b.onclick=e=>{e.preventDefault();goX(b.dataset.go)});
 if(hk)hBind();
}
function goX(a){const [k,x]=a.split(':');
 if(k=='speak'){setView('speak');lesson=+x||0;render();return}
 if(k=='learn'){go(a);return}
 if(k=='dlg'){setView('dlg');lesson=+x||0;render();return}
 if(k=='lc'){startLC(+x);return}
 if(k=='weak'){setView('weak');render();return}
 if(k=='mock'){setView('mock');SM=null;RM=null;render();return}
 if(k=='mockp'||k=='full'){setView('mock');if(SUBJ=='S'){if(k=='full'&&(SOPT=='int'||x=='int'))startSM('int',true);else if(k=='full')render();else startSM(+x,false)}else if(SUBJ=='R'||HS(SUBJ))startRM(k=='full'?0:+x,k=='full');else go('full');return}
 go(a)}

/* ================= WEAK AREAS (all subjects) ================= */
function renderWeak(){
 const rows=[];
 for(const [k,I] of Object.entries(SUBJ_INFO)){if(!DATA[k]||HS(k)!=HS(SUBJ))continue;const D=DATA[k],TT=D.TITLES,WW=D.LIB.filter(w=>w.c!='pic'&&w.c!='ex');
  for(const l of Object.keys(TT)){const n=WW.filter((w,i,a)=>w.l==l&&a.findIndex(x=>x.l==l&&x.e==w.e)==i).length,key=(k=='L'?'#lc':'#lc'+k)+l,b=prog[key];
   const wr=WW.filter(w=>w.l==l),done=wr.filter(w=>isMem(w.h)).length;
   rows.push({k,what:`${lnOf(k,l)} lesson check`,v:b?b.last/n:null,sub:b?`last ${b.last}/${n}, best ${b.b}/${n}`:'not taken yet',go:k+'|lc:'+l});
   if(done)rows.push({k,what:`${lnOf(k,l)} words`,v:done/wr.length,sub:`${done}/${wr.length} words memorized`,go:k+'|learn:'+l})}
  const H=(prog[mockKey(k)]||[]).filter(h=>h.pt).slice(-3),acc={};
  H.forEach(h=>h.pt.forEach(p=>{acc[p.p]=acc[p.p]||{s:0,n:0};acc[p.p].s+=p.s;acc[p.p].n+=p.n}));
  for(const [p,a] of Object.entries(acc))rows.push({k,what:`Mock part ${p}`,v:a.s/a.n,sub:`${a.s}/${a.n} in your last mocks`,go:k+'|part:'+p})}
 const tried=rows.filter(r=>r.v!=null).sort((a,b)=>a.v-b.v),untested=rows.filter(r=>r.v==null);
 const miss=(prog['#miss']||[]).slice(-30).reverse();
 $('main').innerHTML=`<section class="hero"><div><p class="eyebrow">Weak areas · all subjects</p><h2>Revise these first</h2><p>Ranked from your lowest scores in lesson checks, words and mock-exam parts. Open a subject once to include it here.</p></div></section>
 <section class="panel"><h3>Lowest scores</h3>${tried.slice(0,12).map(r=>`<div class="wkr"><div><span class="tag2">${SUBJ_INFO[r.k].e}</span> <b>${esc(r.what)}</b><div class="tip">${esc(r.sub)}</div></div><i class="bar2"><i style="width:${r.v*100}%;background:var(${r.v>=.8?'--ok':r.v>=.6?'--gold':'--bad'})"></i></i><b>${Math.round(r.v*100)}%</b><button class="btn sm alt" data-wk="${r.go}">Revise</button></div>`).join('')||'<p class="tip">No scores yet — take a lesson check or a mock.</p>'}</section>
 ${untested.length?`<section class="panel"><h3>Not tested yet</h3><div class="row">${untested.slice(0,24).map(r=>`<button class="btn sm alt" data-wk="${r.go}">${SUBJ_INFO[r.k].e}: ${esc(r.what)}</button>`).join('')}</div></section>`:''}
 ${miss.length?`<section class="panel"><h3>Words you missed recently</h3><div class="row zh">${miss.map(h=>`<span class="tag2 zh">${esc(h)}</span>`).join(' ')}</div><button class="btn" id="rvw" style="margin-top:10px">Learn them again</button></section>`:''}`;
 $('main').querySelectorAll('[data-wk]').forEach(b=>b.onclick=async()=>{const [k,a]=b.dataset.wk.split('|');await setSubj(k);const [x,y]=a.split(':');
  if(x=='part'){setView('mock');if(k=='L')go('part:'+y);else if(k=='S')startSM(+y,false);else startRM(+y,false)}else goX(a)});
 if($('rvw'))$('rvw').onclick=()=>go('review');
}

/* ================= COMPREHENSIVE (placeholder until the lesson range is known) ================= */
function renderComp(){
 $('main').innerHTML=`<section class="hero"><div><p class="eyebrow">Comprehensive Chinese · HSK Standard Course 1–2</p><h2>Coming next</h2><p>Your exam date is not set yet. This part will get the same tools — word library with audio and 3 sentences per word, writing ×15, lesson checks, a scored mock exam and a day-by-day plan — once the lesson range is confirmed.</p><p class="tip">Until then, the words of HSK 1 overlap a lot with your Listening and Speaking lessons: practising those now also prepares this exam.</p></div></section>`}

/* ================= DIALOGUES ================= */
let DLM='read';
function renderDlg(){
 const DD=(DATA[SUBJ]&&DATA[SUBJ].DLG)||{},ls=(lesson?[lesson]:LS()).filter(l=>DD[l]&&DD[l].length),dq=prog['#dq']||{};
 const modes=[['read','Read','text, pinyin and English shown'],['listen','Listen first','text hidden — listen, answer, then check'],['role','Role-play','you speak one part']];
 let h=`<section class="hero"><div><p class="eyebrow">Dialogues · 对话 · ${SUBJ_INFO[SUBJ].e}</p><h2>Hear the words in real conversations</h2><p>${HS(SUBJ)?'Short everyday dialogues written for this level.':"Textbook dialogues where your files have them, plus everyday practice dialogues that use each lesson's words."} Tap a line to hear it. Use <b>Listen first</b> to train your ears, and <b>Role-play</b> to speak one part yourself.</p>
 <div class="row" role="group" aria-label="Mode">${modes.map(m=>`<button class="btn sm ${DLM==m[0]?'':'alt'}" data-dm="${m[0]}" aria-pressed="${DLM==m[0]}" title="${m[2]}">${m[1]}</button>`).join('')}</div><p class="tip">${modes.find(m=>m[0]==DLM)[2]}</p></div></section>`;
 for(const l of ls){h+=`<section class="lesson"><div class="lhead"><span class="lnum">${l}</span><div><h2 class="zh">${esc(TITLES[l][0])}</h2><p class="py2">${esc(TITLES[l][1])} · ${esc(TITLES[l][2])}</p></div></div>`;
  DD[l].forEach((d,i)=>{const id=l+'.'+i,rs=Object.entries(d.roles);
   h+=`<article class="dlg${DLM=='listen'?' hid':''}" data-d="${id}"><div class="dtop"><div><b>${esc(d.t)}</b> <span class="tag2">${esc(d.src)}</span>${dq[SUBJ+id]!=null?` <span class="tip">quiz ${dq[SUBJ+id]}/${d.q.length}</span>`:''}</div><div class="row">
   <button class="btn sm" data-da="all">▶ Play all</button><button class="btn sm alt" data-da="slow">Slow</button>${DLM=='listen'?'<button class="btn sm alt" data-da="show">Show text</button>':''}
   ${DLM=='role'?rs.length>1?rs.map(([k,r])=>`<button class="btn sm rb" data-da="be" data-r="${k}">Be ${k} · <span class="zh">${esc(r[0])}</span></button>`).join(''):'<button class="btn sm rb" data-da="be" data-r="A">Read it aloud</button>':''}</div></div>
   <div class="dlines">${d.lines.map((x,j)=>`<div class="dl r${x[0]}" data-j="${j}"><span class="who zh">${esc(d.roles[x[0]][0])}</span><div class="dtx"><div class="zh">${esc(x[1])}</div><div class="sp">${esc(x[2])}</div><div class="se">${esc(x[3])}</div><div class="heard zh"></div><div class="res"></div></div><button class="btn sm alt" data-da="line" aria-label="Play this line">▶</button></div>`).join('')}</div>
   ${d.q.length?`<div class="dq"><p class="eyebrow">Check: answer from what you heard</p>${d.q.map((q,k)=>{const o=shuffle(q[3].map((x,n)=>[x,n]));return `<div class="dqq" data-k="${k}"><div><span class="zh">${esc(q[0])}</span> <button class="btn sm alt" data-da="q" aria-label="Play question">▶</button></div><div class="sp">${esc(q[1])}</div><div class="se">${esc(q[2])}</div><div class="row">${o.map(([x,n])=>`<button class="opt sm" data-n="${n}"><span class="zh">${esc(x[0])}</span> <small>${esc(x[1])}</small></button>`).join('')}</div></div>`}).join('')}</div>`:''}</article>`});
  h+='</section>'}
 if(!ls.length)h+='<p class="panel">No dialogues for this lesson yet.</p>';
 $('main').innerHTML=h;
 $('main').querySelectorAll('[data-dm]').forEach(b=>b.onclick=()=>{DLM=b.dataset.dm;tok++;renderDlg()});
 $('main').onclick=e=>{const b=e.target.closest('button');if(!b)return;const art=b.closest('[data-d]');if(!art)return;const [l,i]=art.dataset.d.split('.'),d=DD[l][+i],a=b.dataset.da;
  if(a=='all'||a=='slow')dlgPlay(art,d,a=='slow');
  else if(a=='line'){const j=+b.closest('[data-j]').dataset.j,x=d.lines[j];tok++;hl(art,j);playEnd('s',x[1],d.roles[x[0]][1],SLOW).then(()=>hl(art,-1))}
  else if(a=='show')art.classList.remove('hid');
  else if(a=='q'){const q=d.q[+b.closest('[data-k]').dataset.k];play('s',q[0],false,false,'f')}
  else if(a=='be')rolePlay(art,d,b.dataset.r);
  else if(b.dataset.n!=null){const box=b.closest('.dqq');if(box.dataset.done)return;box.dataset.done=1;const ok=b.dataset.n=='0';b.classList.add(ok?'ok':'no');if(!ok)box.querySelector('[data-n="0"]').classList.add('ok');
   const all=[...art.querySelectorAll('.dqq')];if(all.every(x=>x.dataset.done)){const sc=all.filter(x=>x.querySelector('.ok[data-n="0"]')&&!x.querySelector('.no')).length;const P=prog['#dq']||{};P[SUBJ+art.dataset.d]=sc;prog['#dq']=P;save();art.classList.remove('hid')}}
 };
}
function shuffleIn(a,seed){let s=0;for(const c of String(seed))s=(s*31+c.charCodeAt(0))>>>0;for(let i=a.length-1;i>0;i--){s=(s*1103515245+12345)>>>0;const j=s%(i+1);[a[i],a[j]]=[a[j],a[i]]}}
function hl(art,j){art.querySelectorAll('.dl').forEach((x,k)=>x.classList.toggle('now',k==j))}
async function dlgPlay(art,d,slow){const t=++tok;for(let j=0;j<d.lines.length;j++){if(t!==tok)return;hl(art,j);const x=d.lines[j];await playEnd('s',x[1],d.roles[x[0]][1],slow||SLOW);if(t!==tok)return;await wait(slow?650:400)}hl(art,-1)}
async function rolePlay(art,d,me){const t=++tok;art.classList.remove('hid');art.classList.add('roleon');
 for(let j=0;j<d.lines.length;j++){if(t!==tok)return;const x=d.lines[j],row=art.querySelectorAll('.dl')[j];hl(art,j);
  if(x[0]!=me){await playEnd('s',x[1],d.roles[x[0]][1],SLOW);await wait(350);continue}
  row.classList.add('mine');const res=row.querySelector('.res'),out=row.querySelector('.heard');
  await new Promise(go=>{res.innerHTML=`<span class="tip">Your line — say it.</span> <button class="btn sm rb">🎙 Speak</button> <button class="btn sm alt" data-skip>${DICT?'Skip':'I said it ▶'}</button>`;
   const rb=res.querySelector('.rb'),sk=res.querySelector('[data-skip]');
   if(!DICT)rb.hidden=true;
   rb.onclick=()=>recBtn(rb,out,(got,r)=>{if(got==null){res.querySelector('.tip').textContent=micNote(r);rb.hidden=true;return}const m=lcsMark(x[1],got);row.querySelector('.dtx .zh').innerHTML=markHTML(x[1],m.ok);
    res.innerHTML=`<b class="${m.r>=.9?'okt':m.r>=.6?'mid':'badt'}">${m.r>=.9?'✓ 很好！':m.r>=.6?'Almost':'Not clear yet'} (${Math.round(m.r*100)}%)</b>`;setTimeout(go,900)},15);
   sk.onclick=()=>{res.innerHTML='';go()};
  });
  if(t!==tok)return;await wait(250)}
 hl(art,-1);art.classList.remove('roleon');art.querySelectorAll('.mine').forEach(x=>x.classList.remove('mine'));
}

/* ---------- exam calendar ---------- */
const WD=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'],MO=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
function calEvents(){
 const ev=[{k:'L',d:SUBJ_INFO.L.d,n:'听力',e:'Listening',x:'初级听力 I · Lessons 1–9'},
  {k:'S',d:SOPT_INFO.int.d,n:'口语 · 面试',e:'Speaking — Interview',x:'3 short + 2 long questions',o:'int'},
  {k:'S',d:SOPT_INFO.pre.d,n:'口语 · 演讲',e:'Speaking — Presentation',x:'choose 1 of the teacher’s 10 topics',o:'pre'},
  {k:'C',d:SUBJ_INFO.C.d,n:'综合',e:'Comprehensive',x:'HSK 1 & HSK 2 · 30 lessons'},
  {k:'R',d:SUBJ_INFO.R.d,n:'阅读',e:'Reading',x:'7 parts · words, pinyin, sentences, reading'},
  {k:'I',d:new Date(2026,11,25),n:'中国概况',e:'Introduction to China',x:'Class exam · no revision section in this app',only:1}];
 return ev.sort((a,b)=>a.d-b.d)}
function renderCal(){
 const E=calEvents(),t0=today0(),nx=E.find(v=>daysTo(v.d)>=0);
 const ds=d=>`${WD[d.getDay()]} ${d.getDate()} ${MO[d.getMonth()]}`;
 const left=n=>n>1?n+' days left':n==1?'tomorrow':n==0?'today':'done';
 // month grid, weeks start on Monday
 const grid=(y,m)=>{const first=new Date(y,m,1),pad=(first.getDay()+6)%7,nd=new Date(y,m+1,0).getDate();
 let cells='';for(let i=0;i<pad;i++)cells+='<div class="cd empty"></div>';
 for(let d=1;d<=nd;d++){const D=new Date(y,m,d),ev=E.filter(v=>v.d.getTime()==D.getTime()),past=D<t0,today=D.getTime()==t0.getTime();
  cells+=`<div class="cd${past?' past':''}${today?' today':''}${ev.length?' has':''}"><b>${d}</b>${today?'<i class="tdy">today</i>':''}${ev.map(v=>`<button class="ev ev${v.k}"${v.only?'':` data-cal="${v.k}"`} title="${esc(v.e)} exam"><span class="zh">${v.n.split(' · ')[0]}</span><span class="en">${v.e.split(' — ')[0]}</span></button>`).join('')}</div>`}
 return cells};
 const rows=E.map(v=>{const n=daysTo(v.d);return `<div class="cal-row${n<0?' past':''}"><div class="cal-date ev${v.k}"><b>${v.d.getDate()}</b><small>${WD[v.d.getDay()]}</small></div><div class="cal-main"><b><span class="zh">${v.n}</span> ${esc(v.e)}</b><div class="tip">${esc(v.x)}</div></div><div class="cal-side"><span class="cal-left${n>=0&&n<=3?' soon':''}">${left(n)}</span>${v.only?'':`<button class="btn sm alt" data-cal="${v.k}">Open</button>`}</div></div>`}).join('');
 $('main').innerHTML=`<section class="hero"><div><p class="eyebrow">Calendar · 考试日历</p><h2>${nx?`Next exam: ${esc(nx.e)} — ${ds(nx.d)}`:'All exams are done'}</h2><p>${nx?`${left(daysTo(nx.d))[0].toUpperCase()+left(daysTo(nx.d)).slice(1)}. Tap an exam to open its revision plan.`:'Well done.'}</p></div></section>
 <section class="panel">${[[2026,11,'December 2026'],[2027,0,'January 2027']].filter(([y,m])=>E.some(v=>v.d.getFullYear()==y&&v.d.getMonth()==m)).map(([y,m,t],i)=>`<h3${i?' style="margin-top:20px"':''}>${t}</h3><div class="cal"><div class="cw">Mon</div><div class="cw">Tue</div><div class="cw">Wed</div><div class="cw">Thu</div><div class="cw">Fri</div><div class="cw">Sat</div><div class="cw">Sun</div>${grid(y,m)}</div>`).join('')}
 <div class="cal-key">${['L','S','C','R'].map(k=>`<span><i class="dot ev${k}"></i>${SUBJ_INFO[k].e}</span>`).join('')}<span><i class="dot evI"></i>Introduction to China</span></div></section>
 <section class="panel"><h3>All exam dates</h3>${rows}
 <p class="tip">Speaking has <b>two exams</b> and everyone takes both: the <b>Interview</b> on ${ds(SOPT_INFO.int.d)} and the <b>Presentation</b> on ${ds(SOPT_INFO.pre.d)}.</p>${icsLink()}</section>`;
 $('main').querySelectorAll('[data-cal]').forEach(b=>b.onclick=async()=>{await setSubj(b.dataset.cal);setView('plan');render()});
}

/* ---------- how many times to write each character ---------- */
const REPS_OPT=[5,10,15,20,30];
function repsBar(){
 return `<div class="reps" role="group" aria-label="Times to write each character"><span>Write each character</span>${REPS_OPT.map(n=>`<button class="chip${n==10?' rec':''}" data-reps="${n}" aria-pressed="${TOTAL==n}">×${n}${n==10?' <em>Recommended</em>':''}</button>`).join('')}<label class="reps-own">or<input id="repsn" type="number" inputmode="numeric" min="1" max="50" value="${REPS_OPT.includes(TOTAL)?'':TOTAL}" placeholder="…" aria-label="Your own number (1–50)">times</label><p class="reps-tip">${TOTAL==10?'10 times is the recommended amount: enough to remember the character without taking too long.':'Recommended: <b>10 times</b> per character. You chose '+TOTAL+'.'}</p></div>`}
function setReps(n){n=Math.round(+n);if(!(n>=1&&n<=50))return;TOTAL=n;try{localStorage.setItem('w15-reps',String(n))}catch(e){}repsLabels();render()}
document.addEventListener('click',e=>{const b=e.target.closest('[data-reps]');if(b)setReps(b.dataset.reps)});
document.addEventListener('change',e=>{if(e.target&&e.target.id=='repsn')setReps(e.target.value)});
// every "×15" label in the app follows the chosen number
function fixX(root){if(TOTAL==15)return;const tw=document.createTreeWalker(root,NodeFilter.SHOW_TEXT);let n;const L=[];while(n=tw.nextNode())if(n.nodeValue.indexOf('×15')>=0&&!(n.parentNode&&n.parentNode.closest&&n.parentNode.closest('.reps')))L.push(n);L.forEach(x=>x.nodeValue=x.nodeValue.replace(/×15(?!\d)/g,'×'+TOTAL))}
function repsLabels(){fixX(document.body)}
try{new MutationObserver(ms=>{if(TOTAL==15)return;for(const m of ms)for(const x of m.addedNodes)if(x.nodeType==1)fixX(x);else if(x.nodeType==3&&x.nodeValue.indexOf('×15')>=0)x.nodeValue=x.nodeValue.replace(/×15(?!\d)/g,'×'+TOTAL)}).observe(document.body,{childList:true,subtree:true})}catch(e){}
setTimeout(repsLabels,0);


/* ---------- recommended study time per plan step ---------- */
const isHz=c=>c>='\u4e00'&&c<='\u9fff';
function lessonWords(l){return W.filter(w=>w.l==l)}
function lessonChars(l){return lessonWords(l).filter(w=>!isKnown(w.h)).reduce((a,w)=>a+[...w.h].filter(isHz).length,0)}
// minutes, from the real workload: words in the lesson, characters × chosen writing count (~8 s per character per try)
function estMin(go,t){const [k,x]=String(go).split(':'),l=parseInt(x,10)||0,n=l?lessonWords(l).length:0;t=String(t||'');
 const wr=l?Math.round(lessonChars(l)*TOTAL*8/60):0;
 switch(k){
  case 'lib':return Math.max(10,Math.round(n*(SUBJ=='R'?.6:1.2)))+(/write/i.test(t)?wr:0);
  case 'write':return wr?Math.max(5,wr):0; // 0 = every word already known
  case 'learn':return Math.max(5,Math.round((l?lnWords(l).length:0)*(SUBJ=='S'?1.1:.9))); // see the word + 3 short questions
  case 'dlg':return /check/i.test(t)?25:15;
  case 'lc':return Math.max(5,Math.round(n*0.35));
  case 'speak':return 20;
  case 'part':case 'mockp':return SUBJ=='R'?10:15;
  case 'full':case 'full2':return SUBJ=='L'?40:SUBJ=='S'?(SOPT=='pre'?25:20):SUBJ=='R'?30:60;
  case 'weak':return 15;
  case 'mock':return /choose/i.test(t)?2:30;
  case 'review':return 20;
 }return 15}
function fmtMin(m){m=Math.max(5,Math.round(m/5)*5);const h=Math.floor(m/60),r=m%60;return h?h+' h'+(r?' '+r+' min':''):m+' min'}
const estTag=(go,t)=>`<small class="est">⏱ about ${fmtMin(estMin(go,t))}</small>`;
const dayTag=a=>`<span class="daytot">⏱ about ${fmtMin(a.reduce((s,x)=>s+x,0))}</span>`;
const estNote=()=>`<p class="estnote">⏱ Each step shows the recommended time to finish it, and each day shows its total. You don’t need to write the characters by hand: that is in the optional <b>Writing</b> section.</p>`;

/* ---------- rate this part: stars + problem tags + comment (sent to the team's dashboard) ---------- */
const FB_TAGS=[['audio','Audio / pronunciation'],['content','Wrong pinyin or meaning'],['confusing','Confusing'],['bug','Something broke'],['hard','Too hard'],['easy','Too easy']];
function fbDone(){try{return JSON.parse(localStorage.getItem('w15-fb'))||{}}catch(e){return{}}}
function fbCard(ctx,label){
 if(typeof window.__fb!='function')return''; // only on the website, where answers can be sent
 const d=fbDone()[ctx];
 if(d)return `<section class="fbk sent" data-fbctx="${esc(ctx)}" data-fblabel="${esc(label)}"><p>Thanks — you rated this part ${'★'.repeat(d)}${'☆'.repeat(5-d)}. <button class="linkbtn" data-fbagain>Send another note</button></p></section>`;
 return `<section class="fbk" data-fbctx="${esc(ctx)}" data-fblabel="${esc(label)}" data-r="0">
 <h3>How was this part?</h3><p class="tip">Rate it and tell us any problem before you go on. The team reads every note and uses it to fix the app.</p>
 <div class="stars" role="radiogroup" aria-label="Your rating">${[1,2,3,4,5].map(n=>`<button type="button" data-star="${n}" role="radio" aria-checked="false" aria-label="${n} star${n>1?'s':''}">★</button>`).join('')}<span class="starlab"></span></div>
 <div class="fbtags">${FB_TAGS.map(([k,t])=>`<button type="button" class="chip" data-fbtag="${k}" aria-pressed="false">${t}</button>`).join('')}</div>
 <textarea maxlength="500" rows="3" placeholder="What was the problem? What should we improve? (optional)" aria-label="Your comment"></textarea>
 <div class="row"><button type="button" class="btn" data-fbsend>Send</button><span class="fbmsg" role="status"></span></div></section>`}
function addFb(ctx,label){const h=fbCard(ctx,label);if(!h)return;const rows=$('main').querySelectorAll('.q.panel > .row');const row=rows[rows.length-1];
 if(row)row.insertAdjacentHTML('beforebegin',h);else $('main').insertAdjacentHTML('beforeend',h)}
const STARLAB=['','Poor','Needs work','OK','Good','Excellent'];
document.addEventListener('click',e=>{
 const box=e.target.closest&&e.target.closest('.fbk');if(!box)return;
 const st=e.target.closest('[data-star]');
 if(st){const n=+st.dataset.star;box.dataset.r=n;box.querySelectorAll('[data-star]').forEach(b=>{const on=+b.dataset.star<=n;b.classList.toggle('on',on);b.setAttribute('aria-checked',String(+b.dataset.star==n))});box.querySelector('.starlab').textContent=STARLAB[n];return}
 const tg=e.target.closest('[data-fbtag]');if(tg){tg.setAttribute('aria-pressed',String(tg.getAttribute('aria-pressed')!='true'));return}
 if(e.target.closest('[data-fbagain]')){const d=fbDone();delete d[box.dataset.fbctx];try{localStorage.setItem('w15-fb',JSON.stringify(d))}catch(x){}box.outerHTML=fbCard(box.dataset.fbctx,box.dataset.fblabel);return}
 const sb=e.target.closest('[data-fbsend]');if(!sb)return;
 const r=+box.dataset.r,msg=box.querySelector('.fbmsg');if(!r){msg.textContent='Choose 1–5 stars first.';return}
 const data={ctx:box.dataset.fbctx,label:box.dataset.fblabel,subject:SUBJ,rating:r,tags:[...box.querySelectorAll('[data-fbtag][aria-pressed=true]')].map(b=>b.dataset.fbtag),comment:box.querySelector('textarea').value.trim()};
 sb.disabled=true;msg.textContent='Sending…';
 window.__fb(data).then(ok=>{const d=fbDone();d[data.ctx]=r;try{localStorage.setItem('w15-fb',JSON.stringify(d))}catch(x){}
  box.className='fbk sent';box.innerHTML=`<p>${ok?'Thank you! Your note was sent to the team':'Saved — it will be sent when you are back online'} ${'★'.repeat(r)}${'☆'.repeat(5-r)}</p>`});
});

/* ---------- notebook: one note per part, pinyin → Hanzi, save as .txt ---------- */
const NB_VIEW={plan:'Plan',learn:'Learn',lib:'Library',write:'Writing',quiz:'Quizzes',speak:'Speak',dlg:'Dialogues',mock:'Mock exam',weak:'Weak areas',cal:'Calendar'};
const NB_TM={'ā':'a1','á':'a2','ǎ':'a3','à':'a4','ē':'e1','é':'e2','ě':'e3','è':'e4','ī':'i1','í':'i2','ǐ':'i3','ì':'i4','ō':'o1','ó':'o2','ǒ':'o3','ò':'o4','ū':'u1','ú':'u2','ǔ':'u3','ù':'u4','ǖ':'v1','ǘ':'v2','ǚ':'v3','ǜ':'v4','ü':'v0'};
const NB_TOK=/[A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜüÜ'1-5]+$/, NB_HAS_TONE=/[1-5āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ]/;
let NBD=null,NBSYL=null,nbLoading=null,nbCtx='',nbLabel='',nbAuto=true,NBAPP=null,NBAPPn=-1,nbTimer=null;
try{nbAuto=localStorage.getItem('w15-nbauto')!=='0'}catch(e){}
function nbAll(){try{return JSON.parse(localStorage.getItem('w15-notes'))||{}}catch(e){return{}}}
function nbPut(ctx,label,text){const a=nbAll();if(text.trim())a[ctx]={l:label,t:text,u:Date.now()};else delete a[ctx];try{localStorage.setItem('w15-notes',JSON.stringify(a))}catch(e){}}
function nbHere(){const lv=['learn','lib','write','quiz','dlg','speak'].includes(view)&&lesson;
 return{c:SUBJ+':'+view+(lv?':'+lesson:''),l:SUBJ_INFO[SUBJ].e+' · '+(NB_VIEW[view]||view)+(lv?' · '+(SUBJ=='C'?LN(lesson):'Lesson '+lesson):'')}}
function nbLoad(){if(NBD)return Promise.resolve(true);if(nbLoading)return nbLoading;
 nbLoading=fetch('nbdict.json').then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>{NBSYL=new Set(d._syl.split(' '));delete d._syl;NBD=d;return true}).catch(()=>{nbLoading=null;return false});return nbLoading}
// split pinyin into syllables: longest first, backtrack, at most one tone mark per syllable
function nbSeg(s,p){const go=i=>{if(i==s.length)return[];for(let L=Math.min(6,s.length-i);L>=1;L--){const b=s.slice(i,i+L);if(!NBSYL.has(b))continue;let m=0;for(let j=i;j<i+L;j++)if(p[j].t)m++;if(m>1)continue;const r=go(i+L);if(r)return[[i,i+L],...r]}return null};return go(0)}
// "nǐhǎo" / "ni3hao3" / "ni3 hao" → [{b:'ni',t:3,s,e},{b:'hao',t:3,s,e}]  (t=0: no tone given; s/e = positions in the token)
function nbParse(tok){
 const chunks=[];let cur=[];
 for(let i=0;i<tok.length;i++){const ch=tok[i],lo=ch.toLowerCase();
  if(/[1-5]/.test(ch)){if(!cur.length)return null;chunks.push({p:cur,d:+ch,end:i+1});cur=[];continue}
  if(ch=="'"){if(cur.length){chunks.push({p:cur,d:0,end:i});cur=[]}continue}
  if(NB_TM[lo]){cur.push({c:NB_TM[lo][0],t:+NB_TM[lo][1],i});continue}
  if(/[a-z]/.test(lo)){cur.push({c:lo,t:0,i});continue}
  return null}
 if(cur.length)chunks.push({p:cur,d:0,end:tok.length});
 const out=[];
 for(const ch of chunks){const s=ch.p.map(x=>x.c).join(''),seg=nbSeg(s,ch.p);if(!seg)return null;
  seg.forEach((g,k)=>{let t=0;for(let j=g[0];j<g[1];j++)if(ch.p[j].t)t=ch.p[j].t;const last=k==seg.length-1;if(!t&&last&&ch.d)t=ch.d;
   out.push({b:s.slice(g[0],g[1]),t,s:ch.p[g[0]].i,e:last?ch.end:ch.p[g[1]-1].i+1})})}
 return out.length?out:null}
// the app's own lesson words come first (they use the textbook's pinyin)
function nbAppWords(){const ks=Object.keys(DATA).filter(k=>DATA[k]&&DATA[k].LIB);if(NBAPP&&NBAPPn==ks.length)return NBAPP;NBAPP={};NBAPPn=ks.length;
 for(const k of ks)for(const w of DATA[k].LIB){const h=String(w.h||'');if(!h||![...h].every(isHz))continue;
  const sy=nbParse(String(w.p||'').trim().replace(/[\s·\-]+/g,"'").replace(/[^A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü'1-5]/g,''));
  if(!sy||sy.length!=[...h].length)continue;const key=sy.map(x=>x.b).join('');const L=NBAPP[key]||(NBAPP[key]=[]);if(!L.some(x=>x.h==h))L.push({h,t:sy.map(x=>x.t||5).join('')})}
 return NBAPP}
function nbCands(sy){const key=sy.map(x=>x.b).join(''),out=[],seen=new Set();
 const ok=t=>sy.every((x,i)=>!x.t||+t[i]==x.t);
 for(const w of nbAppWords()[key]||[])if(ok(w.t)&&!seen.has(w.h)){seen.add(w.h);out.push(w.h)}
 const v=NBD&&NBD[key];if(v)for(const e of v.split(',')){const m=/^([一-鿿]+)(\d+)$/.exec(e);if(m&&m[2].length==sy.length&&ok(m[2])&&!seen.has(m[1])){seen.add(m[1]);out.push(m[1])}}
 return out}
// pinyin just before the cursor → the longest start of it that has words
function nbLookup(text,caret){
 const m=NB_TOK.exec(text.slice(0,caret));if(!m||!NBD)return null;let tok=m[0],start=m.index;
 while(tok[0]=="'"){tok=tok.slice(1);start++}
 if(!tok||!NB_HAS_TONE.test(tok))return null;
 const sy=nbParse(tok);if(!sy)return null;
 for(let j=sy.length;j>=1;j--){const part=sy.slice(0,j);if(!part.some(x=>x.t))continue;const c=nbCands(part);
  if(c.length)return{from:start+part[0].s,to:start+part[j-1].e,py:tok.slice(part[0].s,part[j-1].e),c}}
 return null}
function nbReplace(ta,from,to,h,keepAfter){const v=ta.value;ta.value=v.slice(0,from)+h+v.slice(to);const p=from+h.length;ta.setSelectionRange(p,p);nbChanged()}
function nbCandBar(){const ta=$('nbta'),bar=$('nbcand');if(!ta||!bar)return;
 const r=ta.selectionStart==ta.selectionEnd?nbLookup(ta.value,ta.selectionStart):null;
 if(!r){bar.innerHTML=`<span class="nbhint">${NBD?'Type pinyin with tones — <b>nǐ hǎo</b> or <b>ni3 hao3</b> — then tap a word'+(nbAuto?' or press space':''):'Loading the pinyin dictionary…'}</span>`;bar.dataset.from='';return}
 bar.dataset.from=r.from;bar.dataset.to=r.to;
 bar.innerHTML=`<span class="nbpy">${esc(r.py)}</span>`+r.c.slice(0,30).map((h,i)=>`<button type="button" data-nbh="${esc(h)}"${i==0?' class="first"':''}>${esc(h)}</button>`).join('')}
function nbAutoSpace(ta){ // space after toned pinyin → first word(s), the space is removed
 const c=ta.selectionStart;if(c<2||ta.value[c-1]!=' ')return false;
 let text=ta.value.slice(0,c-1),pos=c-1,did=false,guard=0,out='';
 let r=nbLookup(text,pos);if(!r)return false;
 const m=NB_TOK.exec(text);const tokStart=m.index+(m[0].match(/^'*/)[0].length);
 // convert the whole pinyin run, piece by piece
 let rest=text.slice(tokStart);
 while(rest&&guard++<20){const rr=nbLookup(rest,rest.length);if(!rr)break;
  // rr.from is relative to rest; only take pieces that start at the beginning
  if(rr.from!==0){const sy=nbParse(rest);if(!sy)break;let ok=false;for(let j=sy.length;j>=1;j--){const part=sy.slice(0,j);if(!part.some(x=>x.t))continue;const cc=nbCands(part);if(cc.length){out+=cc[0];rest=rest.slice(part[j-1].e);ok=true;break}}if(!ok)break;continue}
  out+=rr.c[0];rest=rest.slice(rr.to)}
 if(!out)return false;
 ta.value=ta.value.slice(0,tokStart)+out+rest+ta.value.slice(c);const p=tokStart+out.length+rest.length;ta.setSelectionRange(p,p);return true}
function nbChanged(){clearTimeout(nbTimer);const s=$('nbsaved');if(s)s.textContent='…';nbTimer=setTimeout(()=>{const ta=$('nbta');if(!ta)return;nbPut(nbCtx,nbLabel,ta.value);if(s)s.textContent='Saved ✓';nbFab()},400)}
function nbFab(){const f=$('nbfab');if(!f)return;const n=Object.keys(nbAll()).length;f.querySelector('.nbcount').textContent=n||'';f.querySelector('.nbcount').hidden=!n}
function nbOptions(){const a=nbAll(),here=nbHere(),seen=new Set([nbCtx]);
 const opts=[[nbCtx,nbLabel+(nbCtx==here.c?' (this part)':'')]];if(here.c!=nbCtx){opts.push([here.c,here.l+' (this part)']);seen.add(here.c)}
 Object.entries(a).sort((x,y)=>y[1].u-x[1].u).forEach(([k,v])=>{if(!seen.has(k)){seen.add(k);opts.push([k,v.l])}});
 $('nbsel').innerHTML=opts.map(([k,l])=>`<option value="${esc(k)}"${k==nbCtx?' selected':''}>${esc(l)}</option>`).join('')}
function nbSwitch(ctx,label){const ta=$('nbta');if(ta&&nbCtx)nbPut(nbCtx,nbLabel,ta.value);nbCtx=ctx;nbLabel=label||(nbAll()[ctx]||{}).l||ctx;ta.value=(nbAll()[ctx]||{}).t||'';$('nbsaved').textContent='';nbOptions();nbCandBar()}
function nbText(all){const a=nbAll(),cur=$('nbta')?$('nbta').value:'';if(nbCtx){nbPut(nbCtx,nbLabel,cur);a[nbCtx]={l:nbLabel,t:cur,u:Date.now()}}
 const L=(all?Object.values(a).sort((x,y)=>x.l.localeCompare(y.l)):[a[nbCtx]]).filter(x=>x&&x.t.trim());
 return '中文 Exam prep — my notes\n'+new Date().toLocaleString()+'\n\n'+L.map(x=>'■ '+x.l+'\n'+x.t.trim()).join('\n\n')+'\n'}
function nbMsg(t){const s=$('nbsaved');if(s)s.textContent=t}
async function nbCopy(all){const txt=nbText(all);try{await navigator.clipboard.writeText(txt);nbMsg('Copied ✓ — paste it anywhere');return}catch(e){}
 const t=document.createElement('textarea');t.value=txt;t.setAttribute('readonly','');t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();try{document.execCommand('copy');nbMsg('Copied ✓ — paste it anywhere')}catch(e){nbMsg('Copy failed — select the text and copy it')}t.remove()}
async function nbSave(all){
 const a=nbAll();if(!all)a[nbCtx]={t:$('nbta').value};if(!Object.values(a).some(x=>x&&x.t&&x.t.trim()))return nbMsg('Nothing to save yet');
 const txt=nbText(all),d=new Date().toISOString().slice(0,10),name=(all?'chinese-notes-'+d:'notes-'+nbLabel.replace(/[^A-Za-z0-9 ]+/g,' ').trim().replace(/\s+/g,'-').toLowerCase()+'-'+d)+'.txt';
 // inside Claude: the platform's save dialog
 try{const dl=window.claude&&window.claude.use?await Promise.race([window.claude.use('downloads'),new Promise(r=>setTimeout(()=>r(null),2500))]):null;
  if(dl){try{await dl.save({filename:name,data:txt});nbMsg('Saved ✓')}catch(e){nbMsg(e&&e.code=='declined'?'Not saved':'Saving is not available here — use Copy')}return}}catch(e){}
 if(/MicroMessenger/i.test(navigator.userAgent)){await nbCopy(all);nbMsg('WeChat can’t save files: copied instead. To save a file, open the site in your browser (••• → Open in browser).');return}
 const file=new Blob([txt],{type:'text/plain;charset=utf-8'});
 if(/Android|iPhone|iPad/i.test(navigator.userAgent)&&navigator.canShare){try{const f=new File([file],name,{type:'text/plain'});if(navigator.canShare({files:[f]})){await navigator.share({files:[f],title:'My Chinese notes'});nbMsg('Saved ✓');return}}catch(e){if(e&&e.name=='AbortError')return}}
 const u=URL.createObjectURL(file),l=document.createElement('a');l.href=u;l.download=name;document.body.appendChild(l);l.click();setTimeout(()=>{URL.revokeObjectURL(u);l.remove()},1000);nbMsg('Saved to your downloads ✓')}
function nbOpen(){
 let p=$('nb');
 if(!p){p=document.createElement('section');p.id='nb';p.setAttribute('role','dialog');p.setAttribute('aria-label','Notebook');
  p.innerHTML=`<div class="nbhead"><b>${emo('notebook')} Notebook</b><select id="nbsel" aria-label="Which note"></select><button type="button" class="nbx" id="nbclose" aria-label="Close notebook">✕</button></div>
  <div class="nbcand" id="nbcand" aria-live="polite"></div>
  <textarea id="nbta" spellcheck="false" autocapitalize="off" placeholder="Write your notes for this part…&#10;Type pinyin with tones (nǐ hǎo or ni3 hao3) to get Hanzi."></textarea>
  <div class="nbfoot"><label class="nbauto"><input type="checkbox" id="nbautoc"${nbAuto?' checked':''}> Pinyin → Hanzi</label><span id="nbsaved" class="nbsaved" role="status"></span></div>
  <p class="nbkeep">Fresh page each visit — your notes are kept in <button type="button" class="linkbtn" id="nbtome">Dashboard → My notes</button>, sorted by date.</p>
  <div class="nbbtns"><button type="button" class="btn sm" id="nbsave1">Save this note (.txt)</button><button type="button" class="btn sm alt" id="nbsaveall">Save all notes</button><button type="button" class="btn sm alt" id="nbcopy">Copy</button></div>`;
  document.body.appendChild(p);
  $('nbtome').onclick=()=>{nbClose();const b=document.querySelector('nav [data-v="me"]');if(b)b.click()};
  const ta=$('nbta');
  ta.addEventListener('input',()=>{if(nbAuto&&NBD)nbAutoSpace(ta);nbChanged();nbCandBar()});
  ['click','keyup','select'].forEach(ev=>ta.addEventListener(ev,()=>{if(ev!='keyup'||1)nbCandBar()}));
  ta.addEventListener('keydown',e=>{const bar=$('nbcand');if(e.key=='Enter'&&nbAuto&&bar.dataset.from!==''&&bar.querySelector('[data-nbh]')&&!e.shiftKey){e.preventDefault();bar.querySelector('[data-nbh]').click()}if(e.key=='Escape')nbClose()});
  $('nbcand').addEventListener('mousedown',e=>e.preventDefault()); // keep the keyboard open
  $('nbcand').addEventListener('click',e=>{const b=e.target.closest('[data-nbh]');if(!b)return;const bar=$('nbcand');nbReplace(ta,+bar.dataset.from,+bar.dataset.to,b.dataset.nbh);ta.focus();nbCandBar()});
  $('nbsel').onchange=e=>{const o=e.target.selectedOptions[0];nbSwitch(e.target.value,o.textContent.replace(/ \(this part\)$/,''))};
  $('nbautoc').onchange=e=>{nbAuto=e.target.checked;try{localStorage.setItem('w15-nbauto',nbAuto?'1':'0')}catch(x){}nbCandBar()};
  $('nbclose').onclick=nbClose;$('nbsave1').onclick=()=>nbSave(false);$('nbsaveall').onclick=()=>nbSave(true);$('nbcopy').onclick=()=>nbCopy(true);
 }
 const h=nbHere();nbCtx='';nbSwitch(h.c,h.l);p.hidden=false;$('nbfab').setAttribute('aria-expanded','true');document.documentElement.classList.add('nb-open');
 nbLoad().then(()=>nbCandBar());setTimeout(()=>{try{$('nbta').focus({preventScroll:true})}catch(e){}},60)}
function nbClose(){const p=$('nb');if(!p)return;const ta=$('nbta');if(nbCtx)nbPut(nbCtx,nbLabel,ta.value);p.hidden=true;$('nbfab').setAttribute('aria-expanded','false');document.documentElement.classList.remove('nb-open');nbFab()}
(function(){const f=document.createElement('button');f.id='nbfab';f.type='button';f.setAttribute('aria-label','Open notebook');f.setAttribute('aria-expanded','false');
 f.innerHTML='<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path fill="currentColor" d="M6 2h11a2 2 0 0 1 2 2v16a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-1H3v-2h1v-3H3v-2h1V9H3V7h1V4a2 2 0 0 1 2-2zm1 2v16h10V4H7zm2 3h6v2H9V7zm0 4h6v2H9v-2z"/></svg><span class="nbcount" hidden></span>';
 f.onclick=()=>{const p=$('nb');p&&!p.hidden?nbClose():nbOpen()};document.body.appendChild(f);nbFab()})();

/* ---------- study-time tracking: active time per part (pauses after 90 s without touching the app) ---------- */
let TIME={},TDAY={},tLastAct=Date.now(),tDirty=false;
try{TIME=JSON.parse(localStorage.getItem('w15-time'))||{};TDAY=JSON.parse(localStorage.getItem('w15-tday'))||{}}catch(e){}
['pointerdown','keydown','touchstart','scroll','input','wheel'].forEach(ev=>document.addEventListener(ev,()=>{tLastAct=Date.now()},{passive:true,capture:true}));
function actKey(){
 if(view=='quiz'&&qz&&qz.lc)return SUBJ+':lc:'+qz.lc;
 if(view=='write')return SUBJ+':write:'+(qz&&qz.wt?qz.lc:queue?0:lesson||0);
 if(view=='learn')return queue?SUBJ+':review':SUBJ+':learn:'+(lesson||0);
 if(view=='mock'){if(SUBJ=='L'&&mk)return 'L:mock:'+(mk.mode=='full'?'full':'p'+mk.part);
  if(SUBJ=='S'&&SM)return 'S:mock:'+(SM.part=='int'?'int':SM.part?'p'+SM.part:'full');
  if(SUBJ!='L'&&SUBJ!='S'&&RM)return SUBJ+':mock:'+rmKey(RM.part);return SUBJ+':mock'}
 if(['lib','dlg','speak','quiz'].includes(view))return SUBJ+':'+view+':'+(lesson||0);
 return SUBJ+':'+view}
const dayKey=(t=Date.now())=>{const d=new Date(t);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')};
function tSave(){if(!tDirty)return;tDirty=false;try{localStorage.setItem('w15-time',JSON.stringify(TIME));
 const keep={};Object.keys(TDAY).sort().slice(-60).forEach(k=>keep[k]=TDAY[k]);TDAY=keep;localStorage.setItem('w15-tday',JSON.stringify(TDAY))}catch(e){}}
setInterval(()=>{
 if(document.hidden||document.documentElement.classList.contains('gated'))return;
 const playing=AU&&AU.el&&!AU.el.paused;if(!playing&&Date.now()-tLastAct>90000)return;
 const k=actKey();TIME[k]=(TIME[k]||0)+5;const dk=dayKey();TDAY[dk]=(TDAY[dk]||0)+5;tDirty=true},5000);
setInterval(tSave,30000);document.addEventListener('visibilitychange',()=>{if(document.hidden)tSave()});window.addEventListener('pagehide',tSave);
// which tracked parts count for a plan step (a trailing * = every key that starts with it)
function stepKeys(go,t){const [k,x]=String(go).split(':'),l=parseInt(x,10)||0,S=SUBJ;t=String(t||'');
 switch(k){case 'lib':return /write/i.test(t)?[S+':lib:'+l,S+':write:'+l]:[S+':lib:'+l];
  case 'learn':return[S+':learn:'+l,S+':lib:'+l];
  case 'write':return[S+':write:'+l];case 'dlg':return /check/i.test(t)?[S+':dlg:'+l,S+':lc:'+l]:[S+':dlg:'+l];
  case 'lc':return[S+':lc:'+l];case 'speak':return[S+':speak:'+l];
  case 'part':return['L:mock:p'+l];case 'mockp':return[S=='R'?'R:mock:q'+l:S+':mock:p'+l];
  case 'full':case 'full2':return S=='S'?['S:mock:full','S:mock:int','S:mock:p9']:[S=='R'?'R:mock:full2':S+':mock:full'];
  case 'mock':return[S+':mock:*'];case 'weak':return[S+':weak'];case 'review':return[S+':review']}
 return[]}
function stepSec(go,t){let s=0;for(const k of stepKeys(go,t)){if(k.endsWith('*')){const p=k.slice(0,-1);for(const [kk,v] of Object.entries(TIME))if(kk.startsWith(p))s+=v}else s+=TIME[k]||0}return s}
const mins=s=>Math.floor(s/60);
// plan days [{d:Date, items:[{go,t}]}] → per-step time, catch-up, progress rate
function planStats(days){
 const t0=+today0(),o={days:[],due:0,dueDone:0,all:0,allDone:0,catchUp:[],catchMin:0};
 days.forEach((day,i)=>{const past=+day.d<t0,due=+day.d<=t0,row=[];
  day.items.forEach((it,j)=>{const raw=estMin(it.go,it.t),rec=raw?Math.max(5,Math.round(raw/5)*5):0,sp=mins(Math.max(0,stepSec(it.go,it.t)-(it.b0||0))),cr=Math.min(sp,rec),left=Math.max(0,rec-sp);
   const s={rec,sp,left,done:left==0,warn:past&&left>0,go:it.go,t:it.t,i,j};row.push(s);
   o.all+=rec;o.allDone+=cr;if(due){o.due+=rec;o.dueDone+=cr}if(s.warn){o.catchUp.push(s);o.catchMin+=left}});
  o.days.push({row,past,isT:+day.d==t0})});
 o.rate=o.due?o.dueDone/o.due:null;o.overall=o.all?o.allDone/o.all:0;
 o.status=o.rate==null?'wait':o.catchMin==0?'good':o.catchMin<=60?'warn':'bad';
 // keep a summary for the account / admin dashboard
 try{const st=JSON.parse(localStorage.getItem('w15-stats')||'{}');st[SUBJ]={rate:o.rate==null?null:Math.round(o.rate*100),all:Math.round(o.overall*100),catchUp:o.catchMin,status:o.status,u:Date.now()};localStorage.setItem('w15-stats',JSON.stringify(st))}catch(e){}
 return o}
function stepTime(PS,i,j){const s=PS.days[i].row[j],rec=`⏱ about ${fmtMin(s.rec)}`;
 if(!s.rec)return `<small class="est"><span class="ok">✓ done — all words already known</span></small>`;
 if(s.done&&s.sp>0)return `<small class="est"><span class="ok">✓ done · you: ${fmtMin(s.sp)}</span> · ${rec}</small>`;
 const you=s.sp?` · you: ${s.sp} min`:'';
 if(s.warn)return `<small class="est">${rec}${you} · <b class="late">!! ${s.left} min left</b></small>`;
 if(PS.days[i].isT&&s.sp)return `<small class="est">${rec}${you} · <b class="left">${s.left} min left</b></small>`;
 return `<small class="est">${rec}${you}</small>`}
function dayHead(PS,i){const D=PS.days[i],rec=D.row.reduce((a,s)=>a+s.rec,0),cr=D.row.reduce((a,s)=>a+Math.min(s.sp,s.rec),0),pc=rec?Math.round(cr/rec*100):0;
 const extra=D.isT&&PS.catchMin?` + ${fmtMin(PS.catchMin)} catch-up`:'';
 return `<span class="daytot">⏱ about ${fmtMin(rec)}${extra}</span>${(D.past||D.isT)&&cr?`<span class="daypc ${pc>=100?'ok':D.past?'bad':''}">${pc}% done</span>`:''}`}
function catchUp(PS,i){if(PS.adapt||!PS.days[i].isT||!PS.catchUp.length)return'';
 return `<div class="catch"><b>!! Catch up first — ${fmtMin(PS.catchMin)} left from earlier days</b>${PS.catchUp.map(s=>`<div class="step catchstep"><span>${esc(s.t)}<small class="est">recommended ${fmtMin(s.rec)} · you: ${s.sp} min · <b class="late">!! ${s.left} min left</b></small></span><button class="btn sm" data-go="${s.go}">Open</button></div>`).join('')}</div>`}
function progCard(PS){
 const tt=TDAY[dayKey()]||0;let wk=0;for(let k=0;k<7;k++)wk+=TDAY[dayKey(Date.now()-k*864e5)]||0;
 const st={good:['On track','You are keeping up with the plan. Keep going!'],warn:['A bit behind',`Catch up ${fmtMin(PS.catchMin)} from earlier days.`],bad:['Behind',`You have ${fmtMin(PS.catchMin)} to catch up. Start with the !! steps today.`],wait:['Not started yet','Your plan starts soon.']}[PS.status];
 const rate=PS.rate==null?'—':Math.round(PS.rate*100)+'%';
 return `<section class="prog ${PS.status}"><div class="prog-top"><h3>My progress</h3><span class="pstat ${PS.status}">${st[0]}</span></div>
 <div class="pgrid"><div><b>${rate}</b><span>progress rate<br><small>time done ÷ time planned until today</small></span></div><div><b>${Math.round(PS.overall*100)}%</b><span>of the whole plan</span></div><div><b>${fmtMin2(tt)}</b><span>studied today</span></div><div><b>${fmtMin2(wk)}</b><span>last 7 days</span></div></div>
 <i class="bar2 pbar"><i style="width:${Math.min(100,Math.round(PS.overall*100))}%"></i></i><p class="tip">${st[1]} Time counts only while you use the app (it pauses after 90 seconds without activity).</p></section>`}
const fmtMin2=s=>{const m=Math.floor(s/60);return m<60?m+' min':Math.floor(m/60)+' h '+(m%60?m%60+' min':'')};

/* ---------- "I already know this word" ---------- */
function knowBtn(h,done){
 if(isKnown(h))return `<div class="knowrow known"><span>✓ You can write this word.</span><button type="button" class="linkbtn" data-unknow="${esc(h)}">Undo</button></div>`;
 if(done)return'';
 return `<div class="knowrow"><button type="button" class="btn sm alt" data-know="${esc(h)}">✓ I can already write this word, skip it</button></div>`}
document.addEventListener('click',e=>{
 const k=e.target.closest&&e.target.closest('[data-know],[data-unknow]');if(!k||view!='write')return;
 const h=k.dataset.know||k.dataset.unknow,p=prog[h]||{r:0,m:0,x:0};
 if(k.dataset.know!=null){p.k=1;if(!p.v&&!p.vm){p.v=Date.now();p.va=1;p.vm=1}prog[h]=p;save();meter();
  const P=pool(),nx=P.find(x=>!isDone(x.h));if(nx)cur=nx.h;
  try{say('Marked as known. '+(nx?'Next word…':'All words in this list are done!'),'ok')}catch(x){}}
 else{delete p.k;prog[h]=p;save();meter();cur=h}
 tok++;render()});

/* ---------- plan step bar: finish a part from the plan, then go to the next one ---------- */
let PSTEP=null,pbConfirm=false;
try{PSTEP=JSON.parse(localStorage.getItem('w15-pstep'))||null;if(PSTEP&&/^(write|lib):/.test(PSTEP.go))PSTEP=null}catch(e){}  // steps of the older plans
const planKeyOf=s=>s=='L'?'#plan2':'#pt'+s;  /* {step id: day it was ticked} */
function planList(){
 if(SUBJ=='L')return PLAN.flatMap((d,i)=>d.items.map((it,j)=>({pk:i+'.'+j,go:it[0],t:it[1]})));
 const P=planX();return [...P.flatMap(d=>d.items),...(P.extra||[])]}
const stepDone=(s,it)=>!!((prog[planKeyOf(s)]||{})[it.pk]);
function setPstep(it){PSTEP=it?{s:SUBJ,pk:it.pk,go:it.go,t:it.t,b0:it.b0||0}:null;pbConfirm=false;try{PSTEP?localStorage.setItem('w15-pstep',JSON.stringify(PSTEP)):localStorage.removeItem('w15-pstep')}catch(e){}pbar()}
// remember which plan step the student opened
document.addEventListener('click',e=>{
 if(view!='plan')return;const b=e.target.closest&&e.target.closest('[data-go]');if(!b||!$('main').contains(b))return;
 const L=planList(),inp=b.closest('.step')&&b.closest('.step').querySelector('input[data-pk]');
 const it=inp?L.find(x=>x.pk==inp.dataset.pk):(L.find(x=>x.go==b.dataset.go&&!stepDone(SUBJ,x))||L.find(x=>x.go==b.dataset.go));
 if(it)setPstep(it)},true);
function pbNext(){
 const s=PSTEP.s,L=planList(),i=L.findIndex(x=>x.pk==PSTEP.pk);
 const p=prog[planKeyOf(s)]||{};p[PSTEP.pk]=dayKey();prog[planKeyOf(s)]=p;save();
 const nx=L.slice(i+1).find(x=>!stepDone(s,x))||L.slice(0,Math.max(0,i)).find(x=>!stepDone(s,x));
 if(!nx){setPstep(null);setView('plan');render();try{say('Every step of your plan is done — well done! 🎉','ok')}catch(x){}return}
 setPstep(nx);qz=null;mk=null;(s=='L'?go:goX)(nx.go)}
function pbar(){
 let bar=$('pbar');
 const show=PSTEP&&PSTEP.s==SUBJ&&view!='plan'&&!examOver(SUBJ)&&!document.documentElement.classList.contains('gated');
 document.body.classList.toggle('pstep-on',!!show);
 if(!show){if(bar)bar.hidden=true;return}
 if(!bar){bar=document.createElement('div');bar.id='pbar';bar.setAttribute('role','region');bar.setAttribute('aria-label','Plan step');document.body.appendChild(bar);
  bar.addEventListener('click',e=>{const a=e.target.closest('[data-pb]');if(!a)return;const k=a.dataset.pb;
   if(k=='x'){setPstep(null);return}
   if(k=='plan'){setView('plan');render();pbar();return}
   if(k=='keep'){pbConfirm=false;pbar();return}
   if(k=='done'){const rec=pbRec(),sp=mins(Math.max(0,stepSec(PSTEP.go,PSTEP.t)-(PSTEP.b0||0)));if(sp<rec&&!pbConfirm){pbConfirm=true;pbar();return}pbNext();return}})}
 bar.hidden=false;
 const rec=pbRec(),sp=mins(Math.max(0,stepSec(PSTEP.go,PSTEP.t)-(PSTEP.b0||0))),ok=sp>=rec,L=planList(),idx=L.findIndex(x=>x.pk==PSTEP.pk);
 const doneAlready=stepDone(SUBJ,PSTEP);
 if(window.matchMedia&&matchMedia('(max-width:600px)').matches){
  /* phone: one small button above the notebook; the !! check opens as a small card above it */
  bar.className='one'+(ok?' ok':'')+(pbConfirm?' warn':'');
  bar.innerHTML=(pbConfirm?`<div class="pb-pop" role="alertdialog" aria-label="Next part"><b>!! You studied ${sp} of ${rec} min for this part.</b><span>Go to the next part anyway?</span><div class="pb-b"><button class="btn sm alt" data-pb="keep">Keep studying</button><button class="btn sm" data-pb="done">Yes, next →</button></div></div>`:'')+
   `<div class="pb-one"><button type="button" class="pbx" data-pb="x" aria-label="Hide the next part button">✕</button><button type="button" class="pb-go" data-pb="done" style="--p:${rec?Math.min(100,Math.round(sp/rec*100)):100}" title="Done — next part (${rec?sp+' of '+rec+' min':'step '+(idx+1)+' of '+L.length})" aria-label="Done, go to the next part. Plan step ${idx+1} of ${L.length}${rec?`, you studied ${sp} of ${rec} minutes`:''}"><span class="pb-in"><span class="pb-ic" aria-hidden="true">${ok?'✓':'→'}</span><small>Next</small></span></button></div>`;
  return}
 if(pbConfirm){bar.className='warn';bar.innerHTML=`<div class="pb-t"><b>!! You studied ${sp} of ${rec} min for this part.</b><span>Mark it as done and go to the next part anyway?</span></div><div class="pb-b"><button class="btn sm alt" data-pb="keep">Keep studying</button><button class="btn sm" data-pb="done">Yes — next part →</button></div>`;return}
 bar.className=ok?'ok':'';
 bar.innerHTML=`<div class="pb-t"><small>Plan step ${idx+1} of ${L.length}${doneAlready?' · ✓ marked done':''} · <button type="button" class="linkbtn" data-pb="plan">see plan</button></small><b>${esc(PSTEP.t)}</b><span>⏱ you: ${sp} min / recommended ${rec} min ${ok?'<i class="okk">✓ time complete</i>':`<i class="lft">${rec-sp} min left</i>`}</span></div>
 <div class="pb-b"><button class="btn sm" data-pb="done">✓ Done — next part →</button><button type="button" class="pbx" data-pb="x" aria-label="Hide the plan bar">✕</button></div>`}
function pbRec(){const raw=estMin(PSTEP.go,PSTEP.t);return raw?Math.max(5,Math.round(raw/5)*5):0}
setInterval(()=>{if(PSTEP&&!pbConfirm)pbar()},5000);
document.addEventListener('click',()=>setTimeout(pbar,50));
setTimeout(pbar,500);
window.addEventListener('resize',()=>{clearTimeout(window.__pbrz);window.__pbrz=setTimeout(pbar,200)});

/* ---------- show / hide pinyin and English on the study screens (floating switch, tap blurred text to peek) ---------- */
let SHOW={py:1,en:1};try{SHOW=Object.assign(SHOW,JSON.parse(localStorage.getItem('w15-show'))||{})}catch(e){}
const SF_VIEWS=['lib','dlg','speak'];
const EYE='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M12 5c5 0 9 4.5 10 7-1 2.5-5 7-10 7S3 14.5 2 12c1-2.5 5-7 10-7zm0 2.5A4.5 4.5 0 1 0 12 16.5 4.5 4.5 0 0 0 12 7.5zm0 2a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5z"/></svg>';
const EYEOFF='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M3.3 2 22 20.7 20.7 22l-3.2-3.2A11 11 0 0 1 12 19c-5 0-9-4.5-10-7a14 14 0 0 1 4.1-5.2L2 3.3 3.3 2zm4.2 6.2A12 12 0 0 0 4.2 12C5.3 14.3 8.4 17 12 17c1.2 0 2.3-.3 3.4-.7l-2-2A2.5 2.5 0 0 1 9.7 10.6l-2.2-2.4zM12 5c5 0 9 4.5 10 7-.5 1.2-1.6 2.9-3.2 4.3l-1.4-1.4A11 11 0 0 0 19.8 12C18.7 9.7 15.6 7 12 7c-.7 0-1.4.1-2 .3L8.4 5.7C9.5 5.3 10.7 5 12 5z"/></svg>';
function showApply(){const r=document.documentElement;r.classList.toggle('hide-py',!SHOW.py);r.classList.toggle('hide-en',!SHOW.en);
 document.querySelectorAll('.peek').forEach(x=>x.classList.remove('peek'));
 document.querySelectorAll('#showfab [data-show]').forEach(b=>{const hid=!SHOW[b.dataset.show];b.setAttribute('aria-checked',String(hid));b.querySelector('.sf-ic').innerHTML=hid?EYEOFF:EYE})}
function showToggle(k){SHOW[k]=SHOW[k]?0:1;try{localStorage.setItem('w15-show',JSON.stringify(SHOW))}catch(x){}showApply();
 if(!SHOW[k]){const t=$('sftip');if(t){t.textContent=(k=='py'?'Pinyin':'English')+' hidden — tap any blurred line to peek';t.classList.add('on');clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove('on'),2600)}}}
(function(){const g=document.createElement('div');g.id='showfab';g.setAttribute('role','group');g.setAttribute('aria-label','Hide pinyin or English to practise memorising');
 g.innerHTML='<span class="sf-lab">Hide</span><button type="button" role="switch" data-show="py" aria-checked="false" title="Hide pinyin (P)"><span class="sf-ic"></span><span class="sf-t">Pinyin</span></button><button type="button" role="switch" data-show="en" aria-checked="false" title="Hide English (E)"><span class="sf-ic"></span><span class="sf-t">English</span></button><span id="sftip" role="status"></span>';
 document.body.appendChild(g);g.addEventListener('click',e=>{const b=e.target.closest('[data-show]');if(b)showToggle(b.dataset.show)});
 let lastV='';setInterval(()=>{const on=SF_VIEWS.includes(view)&&!document.documentElement.classList.contains('gated');if(on+view!==lastV){lastV=on+view;g.hidden=!on}},300);
 document.addEventListener('keydown',e=>{if(!SF_VIEWS.includes(view)||e.ctrlKey||e.metaKey||e.altKey||(e.target.closest&&e.target.closest('input,textarea,select,[contenteditable]')))return;
  if(e.key=='p'||e.key=='P')showToggle('py');else if(e.key=='e'||e.key=='E')showToggle('en')});
 showApply()})();
document.addEventListener('click',e=>{const r=document.documentElement;if(!r.classList.contains('hide-py')&&!r.classList.contains('hide-en'))return;
 const x=e.target.closest&&e.target.closest('.sp,.py2,.se,.we');if(!x||x.classList.contains('peek'))return;
 const isPy=x.classList.contains('sp')||x.classList.contains('py2');if(isPy?SHOW.py:SHOW.en)return;
 x.classList.add('peek');e.stopPropagation();e.preventDefault()},true);

/* ---------- pinyin of each character (for the writing boxes) ---------- */
function pySyl(word,p){const n=[...word].length;p=String(p||'').trim();
 const toks=p.split(/[\s\-·]+/).filter(Boolean);if(toks.length==n)return toks;
 if(NBSYL){const c=p.replace(/[\s\-·]+/g,"'").replace(/[^A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜüÜ'1-5]/g,'');const sy=nbParse(c);
  if(sy&&sy.length==n)return sy.map(x=>c.slice(x.s,x.e).replace(/'/g,''))}
 return [...word].map(ch=>(PYM[ch]||[''])[0])}
function bxPyShow(){document.querySelectorAll('#bx .bxpy.hid').forEach(x=>{x.classList.remove('hid');x.textContent=x.dataset.py})}
setTimeout(()=>nbLoad().then(bxRefresh),1500); // the syllable list makes the split exact — update labels in place (a redraw would cut the audio)

/* ---------- meaning of each character (CC-CEDICT) for the writing boxes ---------- */
let CHARS={};
fetch('chars.json').then(r=>r.ok?r.json():{}).then(d=>{CHARS=d||{};bxRefresh()}).catch(()=>{});
function charMeans(w){const cs=[...w.h];if(cs.length==1)return[w.e];return CHARS[w.h]||cs.map(()=>'')}

// refresh the pinyin / meaning labels above the writing boxes without redrawing (keeps the sound playing)
function bxRefresh(){if(view!='write')return;const w=W.find(x=>x.h==cur);if(!w)return;
 const py=pySyl(w.h,w.p),me=charMeans(w);
 document.querySelectorAll('#bx .bx').forEach((b,i)=>{const p=b.querySelector('.bxpy');if(p){p.dataset.py=py[i]||'';p.textContent=py[i]||''}const m=b.querySelector('.bxen');if(m)m.textContent=me[i]||''})}
// download the word audio in the background so the first sound is not late
/* audio loads on demand (one small bundle per clip played); the old background preload of every bundle was ~80 MB */

/* ---------- vocabulary tracker: memorized + Hanzi writing, per word and per lesson ---------- */
let TRF='all',TRQ='';
const isMem=h=>!!(prog[h]&&prog[h].v);
const MEM_OFF='<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2.2"/></svg>',MEM_ON='<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="currentColor" opacity=".25"/><path d="M7 12.5l3.2 3.2L17 9" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
function memBtn(h,small){const on=isMem(h);return `<button type="button" class="memb${small?' sm':''}" data-mem="${esc(h)}" aria-pressed="${on}" title="${on?'Memorized — tap to unmark':'Mark as memorized'}">${on?MEM_ON:MEM_OFF}<span>${on?'Memorized':'Memorize'}</span></button>`}
function setMem(h,on){const p=prog[h]||{r:0,m:0,x:0};p.vm=1;if(on){p.v=Date.now();delete p.va}else{delete p.v;delete p.va;p.q=0}prog[h]=p;save();meter()}
function ring(pc,label,sub,cls){const r=34,c=2*Math.PI*r,off=c*(1-pc);
 return `<div class="ring ${cls}"><svg viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="${r}" class="rb"/><circle cx="42" cy="42" r="${r}" class="rf" stroke-dasharray="${c.toFixed(1)}" stroke-dashoffset="${off.toFixed(1)}"/></svg><b>${Math.round(pc*100)}%</b><div><strong>${label}</strong><span>${sub}</span></div></div>`}
function trWords(){const seen=new Set();return LIB.filter(w=>w&&w.h&&w.l).map(w=>({l:w.l,h:w.h,p:w.p||'',e:w.e||'',c:w.c})).filter(w=>{const k=w.l+'|'+w.h;if(seen.has(k))return false;seen.add(k);return true})}
function renderTrack(){
 const all=trWords(),uniq=[...new Set(all.map(w=>w.h))],N=uniq.length,q7=h=>isMem(h)?7:((prog[h]||{}).q||0);
 const mem=uniq.filter(isMem).length,go1=uniq.filter(h=>!isMem(h)&&q7(h)).length,ms=lnMiss();
 const ls=LS(),per=ls.map(l=>{const P=all.filter(w=>w.l==l);return{l,n:P.length,m:P.filter(w=>isMem(w.h)).length}});
 const flt={all:['All',()=>true],todo:['To memorize',w=>!isMem(w.h)],mem:['Memorized',w=>isMem(w.h)]};if(!flt[TRF])TRF='all';
 const q=TRQ.trim().toLowerCase(),norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
 const list=all.filter(w=>(!lesson||w.l==lesson)&&flt[TRF][1](w)&&(!q||w.h.includes(TRQ.trim())||norm(w.p).includes(norm(q))||w.e.toLowerCase().includes(q)));
 const row=w=>{const k=q7(w.h);return `<div class="trow${isMem(w.h)?' is-mem':''}" data-h="${esc(w.h)}"><button class="ib" data-say="${esc(w.h)}" aria-label="Listen to ${esc(w.h)}">▶</button>
  <div class="tw"><span class="zh">${esc(w.h)}</span><span class="py2">${esc(w.p)}</span><span class="we">${esc(w.e)}</span></div>
  <div class="tst"><div class="tsk">${['l','p','e'].map(s=>`<span class="${k&LSK[s]?'y':''}">${k&LSK[s]?'✓ ':''}${LSKN[s]}</span>`).join('')}</div>${memBtn(w.h)}</div></div>`};
 const groups=lesson?[lesson]:ls;
 $('main').innerHTML=`<section class="hero trhero"><div><p class="eyebrow">Tracker · 词汇追踪 · ${esc(SUBJ_INFO[SUBJ].e)}</p><h2>Your vocabulary</h2>
  <div class="rings two">${ring(N?mem/N:0,'Memorized',`${mem} of ${N} words`,'r1')}${ring(N?go1/N:0,'In progress',`${go1} word${go1==1?'':'s'} started`,'r3')}</div>
  <p class="tip">A word is <b>memorized</b> when you get its sound, pinyin and meaning right in Learn or in a lesson check. You can also tap <b>Memorize</b> yourself. Handwriting is in the Writing section.</p>${ms.length?`<button type="button" class="btn sm" id="trms">Learn the words you missed (${ms.length})</button>`:''}</div></section>
 <section class="panel"><h3 style="margin-top:0">By lesson</h3><div class="trl">${per.map(x=>`<button class="trlc${lesson==x.l?' on':''}" data-trl="${x.l}"><b>${SUBJ=='C'?LN(x.l):'Lesson '+x.l}</b><span class="zh">${esc((TITLES[x.l]||[''])[0])}</span>
  <div class="mini one"><i class="bar2 b1"><i style="width:${x.n?x.m/x.n*100:0}%"></i></i><small>${x.m}/${x.n}</small></div></button>`).join('')}</div></section>
 <section class="panel trlist"><div class="trtools"><div class="seg" role="group" aria-label="Show">${Object.entries(flt).map(([k,v])=>`<button data-trf="${k}" aria-pressed="${TRF==k}">${v[0]}</button>`).join('')}</div>
  <input type="search" id="trq" placeholder="Search Hanzi, pinyin or English" value="${esc(TRQ)}" aria-label="Search words"></div>
  <div class="trbulk"><span>${list.length} word${list.length==1?'':'s'}${lesson?' · '+(SUBJ=='C'?LN(lesson):'Lesson '+lesson):''}</span>${lesson&&list.some(w=>!isMem(w.h))?`<button class="linkbtn" id="trln">Learn this lesson</button>`:''}${list.some(w=>!isMem(w.h))?`<button class="linkbtn" id="trall">Mark all ${list.filter(w=>!isMem(w.h)).length} shown as memorized</button>`:''}</div>
  ${groups.map(l=>{const L=list.filter(w=>w.l==l);return L.length?`<h4 class="trg">${SUBJ=='C'?LN(l):'Lesson '+l} <span class="zh">${esc((TITLES[l]||[''])[0])}</span></h4>${L.map(row).join('')}`:''}).join('')||'<p class="empty">No words match.</p>'}</section>`;
 const m=$('main');
 m.querySelectorAll('[data-trf]').forEach(b=>b.onclick=()=>{TRF=b.dataset.trf;renderKeep()});
 m.querySelectorAll('[data-trl]').forEach(b=>b.onclick=()=>{lesson=lesson==+b.dataset.trl?0:+b.dataset.trl;chips();renderKeep()});
 const qi=$('trq');qi.oninput=()=>{TRQ=qi.value;renderKeep();const n=$('trq');n.focus();n.setSelectionRange(n.value.length,n.value.length)};
 m.querySelectorAll('[data-say]').forEach(b=>b.onclick=()=>speak(b.dataset.say));
 if($('trms'))$('trms').onclick=()=>learnQueue(ms);if($('trln'))$('trln').onclick=()=>go('learn:'+lesson);
 if($('trall'))$('trall').onclick=()=>{const L=list.filter(w=>!isMem(w.h));if(!confirm(`Mark ${L.length} word${L.length==1?'':'s'} as memorized?`))return;L.forEach(w=>setMem(w.h,true));renderKeep()};
}
function renderKeep(){const y=window.scrollY;renderTrack();window.scrollTo(0,y)}
// memorized toggle (tracker rows and Library cards): update without jumping to the top
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-mem]');if(!b)return;e.stopPropagation();e.preventDefault();
 const h=b.dataset.mem,on=!isMem(h);setMem(h,on);
 if(view=='track'){renderKeep();return}
 document.querySelectorAll('[data-mem]').forEach(x=>{if(x.dataset.mem===h)x.outerHTML=memBtn(h,x.classList.contains('sm'))})},true);
NB_VIEW.track='Tracker';SF_VIEWS.push('track');

/* ---------- phone writing: one big box at a time ---------- */
const bxOne=n=>n>1&&window.matchMedia&&matchMedia('(max-width:600px)').matches;
let BXN=0,BXDONE=[];
function bxSetup(n){const box=$('bx');if(!box)return;let st=$('bxsteps');BXN=n;BXDONE=new Array(n).fill(false);
 if(!bxOne(n)){box.classList.remove('one');if(st)st.remove();return}
 box.classList.add('one');
 if(!st){st=document.createElement('div');st.id='bxsteps';st.setAttribute('role','tablist');st.setAttribute('aria-label','Characters');box.parentNode.insertBefore(st,box);
  st.addEventListener('click',e=>{const b=e.target.closest('[data-bxi]');if(b)bxShow(+b.dataset.bxi)})}
 bxShow(0)}
function bxShow(i){const box=$('bx');if(!box||!box.classList.contains('one'))return;const bs=box.querySelectorAll('.bx');
 bs.forEach((b,k)=>b.classList.toggle('cur',k==i));
 const st=$('bxsteps');if(st)st.innerHTML=`<span class="bxlab">Character ${i+1} of ${BXN}</span>`+[...bs].map((b,k)=>{const py=b.querySelector('.bxpy');const lab=py&&!py.classList.contains('hid')?py.textContent:'';return `<button type="button" role="tab" data-bxi="${k}" aria-selected="${k==i}" class="${BXDONE[k]?'done':''}">${BXDONE[k]?'✓':k+1}${lab?`<small>${esc(lab)}</small>`:''}</button>`}).join('')}
function bxDone(i){BXDONE[i]=true;const box=$('bx');if(!box||!box.classList.contains('one'))return;
 const nx=BXDONE.findIndex(d=>!d);setTimeout(()=>bxShow(nx<0?i:nx),nx<0?0:450)}

/* pinyin spacing hint: show the right answer with one space per syllable, using the student's own style (marks or numbers) */
function SPACE_MSG(w){const v=($('pin')&&$('pin').value)||'';const num=/[1-5]/.test(v);
 let ex=pySyl(w.h,w.p);if(num){ex=ex.map(s=>{const m={'ā':'a1','á':'a2','ǎ':'a3','à':'a4','ē':'e1','é':'e2','ě':'e3','è':'e4','ī':'i1','í':'i2','ǐ':'i3','ì':'i4','ō':'o1','ó':'o2','ǒ':'o3','ò':'o4','ū':'u1','ú':'u2','ǔ':'u3','ù':'u4','ǖ':'v1','ǘ':'v2','ǚ':'v3','ǜ':'v4'};let t='';let base='';for(const c of s.toLowerCase()){if(m[c]){base+=m[c][0];t=m[c][1]}else base+=c}return base+(t||'')})}
 return `Almost! Put a space between each syllable: ${ex.join(' ')}`}

/* ---------- stroke-order numbers at the start of each stroke (shown with the guide) ---------- */
function strokeNums(d,med,size){
 const pad=Math.round(size*.07),sc=(size-2*pad)/1024,fs=Math.max(9,Math.round(size*.05)),X=x=>pad+x*sc,Y=y=>pad+(900-y)*sc;
 const pts=[];
 const svg=med.map((m,i)=>{
  // start of the stroke and the direction it goes
  const [x0,y0]=m[0],[x1,y1]=m[Math.min(m.length-1,2)]||m[0];let dx=x1-x0,dy=y1-y0;const L=Math.hypot(dx,dy)||1;dx/=L;dy/=L;
  // put the number just before the start, a little to the side — next to the stroke, not on it
  let nx=x0-dx*95-dy*35,ny=y0-dy*95+dx*35;
  let x=X(nx),y=Y(ny);
  for(const q of pts){if(Math.hypot(q[0]-x,q[1]-y)<fs*1.1){x+=fs*.9;y-=fs*.3}}
  x=Math.min(size-fs*.6,Math.max(fs*.6,x));y=Math.min(size-fs*.5,Math.max(fs*.9,y));pts.push([x,y]);
  return `<text class="sn" data-sn="${i}" x="${x.toFixed(1)}" y="${(y+fs*.35).toFixed(1)}" font-size="${fs}">${i+1}</text>`}).join('');
 const o=document.createElementNS('http://www.w3.org/2000/svg','svg');o.setAttribute('class','snum');o.setAttribute('width',size);o.setAttribute('height',size);o.setAttribute('aria-hidden','true');o.innerHTML=svg;
 d.style.position='relative';d.appendChild(o)}
function strokeDone(xi,k){const b=document.querySelectorAll('#bx .bx')[xi];if(!b)return;const g=b.querySelector(`.snum [data-sn="${k}"]`);if(g)g.classList.add('done')}

/* ---------- phone layout: bottom tab bar + "More" sheet ---------- */
(function(){
 const IC={plan:'<path d="M7 3v2M17 3v2M4 8h16M5 5h14a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm3 7h3m-3 4h6"/>',
  learn:'<path d="M12 3a6 6 0 0 1 3.6 10.8c-.7.6-1.1 1.3-1.1 2.2h-5c0-.9-.4-1.6-1.1-2.2A6 6 0 0 1 12 3zM10 20h4"/>',
  lib:'<path d="M5 4h4v16H5zM10 4h4v16h-4zM15.5 4.5l3.8 1 -3.6 15 -3.8-1z"/>',
  write:'<path d="M4 20h4L19 9l-4-4L4 16v4zM14 6l4 4"/>',
  track:'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  more:'<circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/>',
  quiz:'<path d="M9 9a3 3 0 1 1 4 2.8c-.7.3-1 .9-1 1.6V14M12 18h.01M12 22a10 10 0 1 1 0-20 10 10 0 0 1 0 20z"/>',
  dlg:'<path d="M4 5h11v8H8l-4 3V5zM15 9h5v9l-3-2h-6v-3"/>',
  speak:'<path d="M12 3a3 3 0 0 1 3 3v6a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM5 11a7 7 0 0 0 14 0M12 18v3"/>',
  mock:'<path d="M6 3h9l4 4v14H6zM14 3v5h5M9 13h7M9 17h5"/>',
  weak:'<path d="M12 3l10 18H2L12 3zM12 10v5M12 18h.01"/>',
  cal:'<path d="M4 6h16v15H4zM4 10h16M8 3v4M16 3v4"/>',me:'<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>'};
 const ico=k=>`<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IC[k]}</svg>`;
 const MAIN=[['plan','Plan'],['learn','Learn'],['lib','Library'],['write','Writing']];
 const MORE=[['quiz','Quizzes','Lesson checks and quick quizzes'],['track','Tracker','Every word: memorized or not'],['dlg','Dialogues','Listen to real conversations'],['speak','Speak','Repeat after the teacher'],['mock','Mock exam','Practise the real exam'],['weak','Weak areas','What to revise first'],['cal','Calendar','All exam dates'],['me','Dashboard','Your time, progress, notes and account']];
 const go=v=>{const b=document.querySelector(`nav [data-v="${v}"]`);if(b)b.click()};
 const bar=document.createElement('nav');bar.id='tabbar';bar.setAttribute('aria-label','Sections');
 bar.innerHTML=MAIN.map(([v,l])=>`<button type="button" data-tv="${v}">${ico(v)}<span>${l}</span></button>`).join('')+`<button type="button" data-tv="more" aria-haspopup="dialog">${ico('more')}<span>More</span></button>`;
 document.body.appendChild(bar);
 const sh=document.createElement('div');sh.id='moresheet';sh.hidden=true;sh.setAttribute('role','dialog');sh.setAttribute('aria-label','More sections');
 document.body.appendChild(sh);
 function openMore(){
  const vb=document.querySelector('[data-voice][aria-pressed="true"]'),sb=document.querySelector('[data-speed][aria-pressed="true"]');
  sh.innerHTML=`<div class="ms-back" data-ms="close"></div><div class="ms-card"><div class="ms-grip"></div><h3>More</h3>
  <div class="ms-grid">${MORE.filter(([v])=>{const b=document.querySelector(`nav [data-v="${v}"]`);return b&&!b.hidden}).map(([v,l,d])=>`<button type="button" data-ms="${v}" class="${view==v?'on':''}">${ico(v)}<b>${l}</b><small>${d}</small></button>`).join('')}</div>
  <div class="ms-tools"><button type="button" data-ms="timer">${ICO.clock}<span><b>Study timer</b><small>${SESS?'Session running — open':'Plan a study session'}</small></span></button><button type="button" data-ms="settings">${ICO.gear}<span><b>Settings</b><small>Sound, Arabic, pinyin, account, about</small></span></button></div>
  <button class="btn alt ms-close" data-ms="close">Close</button></div>`;
  sh.hidden=false;document.documentElement.classList.add('ms-open')}
 function closeMore(){sh.hidden=true;document.documentElement.classList.remove('ms-open')}
 bar.addEventListener('click',e=>{const b=e.target.closest('[data-tv]');if(!b)return;const v=b.dataset.tv;if(v=='more'){sh.hidden?openMore():closeMore();return}closeMore();go(v)});
 sh.addEventListener('click',e=>{const b=e.target.closest('[data-ms]');if(!b)return;const a=b.dataset.ms;
  if(a=='close'){closeMore();return}
  if(a=='timer'){closeMore();openTimer();return}
  if(a=='settings'){closeMore();openSettings();return}
  if(a.startsWith('voice:')){const x=document.querySelector(`[data-voice="${a.slice(6)}"]`);if(x)x.click();openMore();return}
  if(a.startsWith('speed:')){const x=document.querySelector(`[data-speed="${a.slice(6)}"]`);if(x)x.click();openMore();return}
  closeMore();go(a)});
 document.addEventListener('keydown',e=>{if(e.key=='Escape'&&!sh.hidden)closeMore()});
 let last='';setInterval(()=>{const k=view+'|'+SUBJ;if(k===last)return;last=k;const inMain=MAIN.some(([v])=>v==view);
  bar.querySelectorAll('[data-tv]').forEach(b=>b.setAttribute('aria-current',String(b.dataset.tv==view||(b.dataset.tv=='more'&&!inMain))))},250);
 // the textbook note: one short line on phones, can be closed
 const rn=document.querySelector('.refnote .wrap');
 if(rn){let off=false;try{off=localStorage.getItem('w15-refnote')=='0'}catch(e){}
  const x=document.createElement('button');x.type='button';x.className='rnx';x.setAttribute('aria-label','Hide this note');x.textContent='✕';
  x.onclick=()=>{document.querySelector('.refnote').classList.add('closed');try{localStorage.setItem('w15-refnote','0')}catch(e){}};rn.appendChild(x);
  if(off)document.querySelector('.refnote').classList.add('closed')}
})();

/* ---------- lesson check: save after every word, resume later, tick the plan step when finished ---------- */
/* two runs can wait at the same time: the lesson check (w15-lcrun2) and the writing test (w15-lcrun) */
const lcrun=wt=>wt?'w15-lcrun':'w15-lcrun2';
function lcGet(wt){try{return JSON.parse(localStorage.getItem(lcrun(wt))||'null')}catch(e){return null}}
function lcClear(wt){try{localStorage.removeItem(lcrun(wt))}catch(e){}}
function lcStore(){if(!qz||!qz.lc)return;try{localStorage.setItem(lcrun(qz.wt),JSON.stringify({s:SUBJ,l:qz.lc,list:qz.list.map(w=>w.h),res:qz.res.map(r=>({...r,w:0,h:r.w.h})),at:Date.now()}))}catch(e){}}
function lcW(l,h){return W.find(w=>w.l==l&&w.h==h)||W.find(w=>w.h==h)}
/* after each word of the lesson check: right = memorized, wrong = back to Learn (keeping the parts that were right); then keep the run */
function lcSave(w,r){let q=0;for(const s of ['l','e','p'])if(r[s]||(s=='p'&&r.t))q|=LSK[s];
 if(r.ok){const p=lnRec(w.h);p.q=7;if(!p.v){p.v=Date.now();p.va=1}}else lnForget(w.h,q);save();lcStore();meter()}
/* a check left halfway: ask to continue or start again */
function lcAsk(l,wt){const r=lcGet(wt);if(!r||r.s!==SUBJ||r.l!=l||!r.res||!r.res.length||r.res.length>=r.list.length||typeof r.list[0]!='string')return false;
 const ok=r.res.filter(x=>x.ok).length,n=r.list.length,done=r.res.length,again=()=>{lcClear(wt);(wt?startWT:startLC)(l,true)};
 $('main').innerHTML=`<div class="q panel lcres"><h2>${LN(l)} ${wt?'writing test':'lesson check'}</h2><p>You stopped at <b>word ${done+1} of ${n}</b>. Your ${done} answer${done==1?' is':'s are'} saved (${ok} right).</p><div class="prog"><i style="width:${done/n*100}%"></i></div><div class="row" style="margin-top:14px"><button class="btn" id="lcgo">Continue from word ${done+1}</button><button class="btn alt" id="lcnew">Start again</button></div></div>`;$('main').onclick=null;chips();
 $('lcgo').onclick=()=>{const list=r.list.map(h=>lcW(l,h)).filter(Boolean);if(list.length!==r.list.length){again();return}
  qz={lc:l,list,i:r.res.length,res:r.res.map(x=>({...x,w:lcW(l,x.h)}))};if(wt)qz.wt=1;tok++;chips();(wt?renderWT:renderLC)()};
 $('lcnew').onclick=again;
 return true}
/* finishing a part ticks every plan step that is this part */
function planDoneKey(key){try{const L=planList(),pk=planKeyOf(SUBJ),p=prog[pk]||{};let n=0;
 L.forEach(it=>{if(stepKeys(it.go,it.t).includes(key)&&!p[it.pk]){p[it.pk]=dayKey();n++}});
 if(n){prog[pk]=p;save()}return n}catch(e){return 0}}

/* ---------- Library: sort by topic (fruit & vegetables, directions…) — topics are in src/data (field "k"), made by tools/data/categories.py ---------- */
const TOPICS=[
 ['gr','waving-hand','Greetings & polite words','问候·礼貌'],['name','name-badge','Names & introductions','名字·介绍'],['ppl','people-hugging','People & family','人·家人'],
 ['pro','person-raising-hand','Pronouns: I, you, this…','代词'],['q','red-question-mark','Question words','疑问词'],['num','input-numbers','Numbers','数字'],['mw','straight-ruler','Measure words & amounts','量词'],
 ['mon','money-bag','Money & shopping','钱·购物'],['time','alarm-clock','Time & dates','时间·日期'],['dir','compass','Directions & positions','方向·方位'],['plc','cityscape','Places','地点'],
 ['ctry','globe-showing-asia-australia','Countries & languages','国家·语言'],['fruit','red-apple','Fruit & vegetables','水果·蔬菜'],['food','steaming-bowl','Food & drinks','食物·饮料'],['clo','t-shirt','Clothes','衣服'],
 ['obj','backpack','Things & objects','东西'],['trans','bus','Transport & travel','交通·旅游'],['ani','panda','Animals','动物'],['nat','sun-behind-rain-cloud','Weather & nature','天气·自然'],
 ['body','red-heart','Body, health & rest','身体·健康'],['hob','soccer-ball','Hobbies & sports','爱好·运动'],['job','briefcase','Jobs & work','职业·工作'],['cls','graduation-cap','Classroom & study','课堂·学习'],
 ['adj','artist-palette','Describing words & colours','形容词·颜色'],['verb','person-running','Action words (verbs)','动词'],['gram','link','Grammar words','语法词'],['chars','writing-hand','Characters & strokes','汉字·笔画']];
const TOPIC={};TOPICS.forEach(t=>TOPIC[t[0]]=t);
var LIBBY='lesson',LIBT='',TQ=null,TP=null;
try{LIBBY=localStorage.getItem('w15-libby')==='topic'?'topic':'lesson'}catch(e){}
function libByBar(){return `<div class="libby" role="group" aria-label="Sort the words by"><span>Sort by</span><button type="button" data-libby="lesson" aria-pressed="${LIBBY=='lesson'}">${emo('open-book')} Lesson</button><button type="button" data-libby="topic" aria-pressed="${LIBBY=='topic'}">${emo('card-index-dividers')} Topic</button><span class="arqs">${Object.keys(MLANGS).map(k=>`<button type="button" class="arq" data-arq="${k}" aria-pressed="${ML==k}" lang="${k}" title="${MLANGS[k].t}">${emo('globe-with-meridians')} ${MLANGS[k].s} ${ML==k?'✓':''}</button>`).join('')}</span></div>`}
function topicLib(ls,match,card){
 const P=LIB.filter(w=>ls.includes(w.l)&&match(w)&&w.k),by={};P.forEach(w=>(by[w.k]=by[w.k]||[]).push(w));
 const list=TOPICS.filter(t=>by[t[0]]);if(LIBT&&!by[LIBT])LIBT='';
 let h=`<div class="tchips" role="group" aria-label="Choose a topic"><button type="button" class="tchip" data-tcat="" aria-pressed="${!LIBT}">All topics <b>${P.length}</b></button>${list.map(t=>`<button type="button" class="tchip" data-tcat="${t[0]}" aria-pressed="${LIBT==t[0]}">${emo(t[1])} ${esc(t[2])} <b>${by[t[0]].length}</b></button>`).join('')}</div>`;
 if(!list.length)return h+'<p class="tip" style="margin:18px 0">No words match your search.</p>';
 for(const t of list){if(LIBT&&LIBT!=t[0])continue;
  const G=by[t[0]],mem=G.filter(w=>isMem(w.h)).length,pct=Math.round(mem/G.length*100),wr=G.filter(w=>w.c!='ex').length,on=TP&&TP.k==t[0];
  h+=`<section class="tsec" id="tsec-${t[0]}"><div class="thead"><span class="tic" aria-hidden="true">${emo(t[1])}</span><div class="ttl"><h2>${esc(t[2])} <span class="zh">${t[3]}</span></h2><p class="tip">${G.length} word${G.length==1?'':'s'}${lesson?' · '+LN(lesson):''} · ${mem} memorized</p></div><div class="tring${pct==100?' full':''}" style="--p:${pct}" role="img" aria-label="${pct}% memorized"><span>${pct==100?'✓':pct+'%'}</span></div></div>
  <div class="tact"><button type="button" class="btn sm${on?' on':''}" data-tplay="${t[0]}" aria-pressed="${!!on}">${on?'■ Stop':'▶ Listen to all'}</button>${wr?`<button type="button" class="btn sm alt" data-twr="${t[0]}">Learn these (${wr})</button>`:''}</div>
  <div class="wgrid">${G.map(card).join('')}</div></section>`}
 return h}
function tMark(h,k){document.querySelectorAll('.wc2.playing').forEach(x=>x.classList.remove('playing'));if(!h)return;
 const c=document.querySelector(`#tsec-${k} [data-w="${CSS.escape(h)}"]`);if(c){c.classList.add('playing');try{c.scrollIntoView({block:'nearest',behavior:'smooth'})}catch(e){}}}
function tWait(me){return new Promise(res=>{const t0=Date.now(),iv=setInterval(()=>{const a=AU.el,busy=(a&&!a.paused&&!a.ended)||(window.speechSynthesis&&speechSynthesis.speaking);
 if(me.stop||(Date.now()-t0>450&&!busy)||Date.now()-t0>7000){clearInterval(iv);res()}},120)})}
function tBtn(){document.querySelectorAll('[data-tplay]').forEach(b=>{const on=TP&&TP.k==b.dataset.tplay;b.textContent=on?'■ Stop':'▶ Listen to all';b.classList.toggle('on',!!on);b.setAttribute('aria-pressed',!!on)})}
/* play every word of a topic, one after another, highlighting the card */
async function tPlayAll(k){if(TP){const same=TP.k==k;TP.stop=true;TP=null;tMark(null);tBtn();if(same)return}
 const hs=[...document.querySelectorAll(`#tsec-${k} .wc2[data-w]`)].map(x=>x.dataset.w),me={k,stop:false,t:tok};TP=me;tBtn();
 for(const h of hs){if(me.stop||me.t!==tok||view!='lib')break;tMark(h,k);await speak(h);await tWait(me);if(me.stop)break;await new Promise(r=>setTimeout(r,550))}
 tMark(null);if(TP===me){TP=null;tBtn()}}
/* learn only the words of one topic that are on the page */
function tLearn(k){const sec=document.getElementById('tsec-'+k);if(!sec)return;if(TP){TP.stop=true;TP=null}learnQueue([...sec.querySelectorAll('.wc2[data-w]')].map(x=>x.dataset.w),TOPIC[k][2])}
function libTopicClick(e){const sp=e.target.closest('[data-spk]');if(sp){spkWord(sp.dataset.spk);return true}const b=e.target.closest('[data-libby],[data-tcat],[data-tplay],[data-twr]');if(!b)return false;
 if(b.dataset.libby){if(LIBBY!=b.dataset.libby){LIBBY=b.dataset.libby;try{localStorage.setItem('w15-libby',LIBBY)}catch(x){}if(TP){TP.stop=true;TP=null}renderLib()}return true}
 if(b.dataset.tcat!==undefined){LIBT=b.dataset.tcat;if(TP&&LIBT&&TP.k!=LIBT){TP.stop=true;TP=null}const y=window.scrollY;renderLib();window.scrollTo(0,y);
  const c=document.querySelector(`.tchip[data-tcat="${LIBT}"]`);if(c)try{c.scrollIntoView({block:'nearest',inline:'center'})}catch(x){}return true}
 if(b.dataset.tplay){tPlayAll(b.dataset.tplay);return true}
 if(b.dataset.twr){tLearn(b.dataset.twr);return true}
 return false}

/* ---------- plan closes when the exam is over (from the day after the exam) ---------- */
function examDay(k){return k=='S'?SOPT_INFO.pre.d:SUBJ_INFO[k].d}  /* Speaking ends with the presentation (28 Dec) */
function examOver(k){const d=examDay(k);if(!d)return false;return new Date()>=new Date(d.getFullYear(),d.getMonth(),d.getDate()+1)}
function renderPlanClosed(){const I=SUBJ_INFO[SUBJ],d=examDay(SUBJ),L=(()=>{try{return planList()}catch(e){return[]}})(),pk=planKeyOf(SUBJ),done=L.filter(it=>(prog[pk]||{})[it.pk]).length;
 const mem=LIB.filter(w=>isMem(w.h)).length,wr=W.filter(w=>isDone(w.h)).length;
 const next=['L','S','C','R'].filter(k=>k!=SUBJ&&!examOver(k)).map(k=>({k,d:examDay(k)})).sort((a,b)=>a.d-b.d);
 const days=x=>Math.max(0,Math.round((new Date(x.getFullYear(),x.getMonth(),x.getDate())-today0())/864e5));
 $('main').innerHTML=`<section class="pclosed panel"><div class="pc-ic" aria-hidden="true">✓</div><h2>The ${I.e} exam is over</h2><p class="pc-d"><span class="zh">${I.n}</span> · ${d.toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long'})}</p>
 <p>The study plan for ${I.e} is <b>closed</b>. Well done for your work — 辛苦了 xīnkǔ le!</p>
 <div class="pc-stats"><div><b>${done}/${L.length}</b><span>plan steps done</span></div><div><b>${mem}</b><span>words memorized</span></div>${wr?`<div><b>${wr}/${W.length}</b><span>words written by hand</span></div>`:''}</div>
 ${next.length?`<h3>Your next exam${next.length>1?'s':''}</h3><div class="pc-next">${next.map(x=>`<button type="button" class="pc-sub" data-pcs="${x.k}"><span class="zh">${SUBJ_INFO[x.k].n}</span><b>${SUBJ_INFO[x.k].e}</b><small>${x.d.toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short'})} · ${days(x.d)==0?'today':days(x.d)==1?'tomorrow':'in '+days(x.d)+' days'}</small><span class="pc-go">Open its plan →</span></button>`).join('')}</div>`:'<p class="tip">All exams are finished. 祝你们放假愉快!</p>'}
 <p class="tip pc-rev">You can still review the ${I.e} words in <b>Learn</b>, <b>Library</b> and <b>Tracker</b>.</p></section>`;
 $('main').onclick=e=>{const b=e.target.closest('[data-pcs]');if(b){setView('plan');setSubj(b.dataset.pcs)}}}
/* a plan step of a finished exam can't stay as the "Next part" step */
try{if(PSTEP&&PSTEP.s&&examOver(PSTEP.s))setPstep(null)}catch(e){}

/* ---------- Second language for the meanings (optional): English + العربية / Français / Монгол ---------- */
const MLANGS={ar:{n:'العربية',s:'عربي',f:'ar.json',t:'Show Arabic meanings'},fr:{n:'Français',s:'Français',f:'fr.json',t:'Show French meanings'},mn:{n:'Монгол',s:'Монгол',f:'mn.json',t:'Show Mongolian meanings'}};
var ML='',TR={};try{const v=localStorage.getItem('w15-ar');ML=v==='1'?'ar':MLANGS[v]?v:''}catch(e){}   // '1' = Arabic (older versions), 'fr' = French, 'mn' = Mongolian
const RLI='\u2067',PDI='\u2069',mlWrap=a=>ML=='ar'?RLI+a+PDI:a;
function arData(D){if(!D||!D.LIB)return;const T=ML&&TR[ML];
 D.LIB.forEach(w=>{if(w.e0==null)w.e0=w.e;const a=T&&((ML=='ar'&&w.ar)||T.w[w.e0]);w.e=a?w.e0+' · '+mlWrap(a):w.e0});
 const S=D.SENT||{};Object.keys(S).forEach(h=>S[h].forEach(x=>{if(x.length<3)return;if(x[3]==null)x[3]=x[2];const a=T&&T.s[x[3]];x[2]=a?x[3]+'\n'+mlWrap(a):x[3]}))}
function arAll(){Object.keys(DATA).forEach(k=>arData(DATA[k]));try{W.forEach(x=>{const l=LIB.find(w=>w.h==x.h&&w.l==x.l)||LIB.find(w=>w.h==x.h);if(l)x.e=l.e})}catch(e){}
 const C=document.documentElement.classList;C.toggle('ar-on',!!(ML=='ar'&&TR.ar));C.toggle('ltr2-on',!!(ML&&ML!='ar'&&TR[ML]));C.toggle('mn-on',!!(ML=='mn'&&TR.mn));document.querySelectorAll('[data-arset]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.arset==(ML||'0'))))}
function arLoad(){const k=ML;if(!k||TR[k])return Promise.resolve(TR[k]);return fetch(MLANGS[k].f).then(r=>{if(!r.ok)throw 0;return r.json()}).then(j=>TR[k]=j).catch(()=>null)}
async function setAr(k){ML=MLANGS[k]?k:'';try{localStorage.setItem('w15-ar',ML=='ar'?'1':ML||'0')}catch(e){}const want=ML;if(ML)await arLoad();if(ML!==want)return;arAll();const y=window.scrollY;render();window.scrollTo(0,y)}
if(ML)arLoad().then(()=>{arAll();if(DATA[SUBJ]){const y=window.scrollY;render();window.scrollTo(0,y)}});
/* one translated line under an English line (presentation, My information) */
const MAKEIT='Make it yours: change the names, numbers, places and food to your real life. Keep the same sentence patterns.';
const MAKEIT_AR='اجعله خاصًّا بك: غيّر الأسماء والأرقام والأماكن والطعام حسب حياتك الحقيقية، واحتفظ بنفس أنماط الجمل.';
function mlOf(e){return ML=='ar'?(e==MAKEIT?MAKEIT_AR:((SB||{}).PRESAR||{})[e]):ML&&TR[ML]?TR[ML].p[e]:''}
function mlSmall(e){const a=mlOf(e);return a?ML=='ar'?`<small class="pr-ar" dir="rtl" lang="ar">${esc(a)}</small>`:`<small class="pr-l2" lang="${ML}">${esc(a)}</small>`:''}
function mlBtns(){return `<button type="button" data-arset="0" aria-pressed="${!ML}">English</button>${Object.keys(MLANGS).map(k=>`<button type="button" data-arset="${k}" aria-pressed="${ML==k}" lang="${k}">English + ${MLANGS[k].n}</button>`).join('')}`}
function arSwitch(cls){return `<div class="arsw ${cls||''}" role="group" aria-label="Meanings language"><span>Meanings</span>${mlBtns()}</div>`}
document.addEventListener('click',e=>{const q=e.target.closest('[data-arq]');if(q){e.preventDefault();e.stopPropagation();setAr(ML==q.dataset.arq?'':q.dataset.arq);return}const b=e.target.closest('[data-arset]');if(!b)return;e.preventDefault();e.stopPropagation();setAr(b.dataset.arset)},true);
/* computer: next to Voice / Speed in the header */
(function(){const v=document.querySelector('header .vsw');if(v&&!document.querySelector('header .arsw')){const d=document.createElement('div');d.innerHTML=arSwitch('hdr');v.parentNode.insertBefore(d.firstChild,v.nextSibling)}})();

/* =====================================================================
   SETTINGS · CLOCK · STUDY TIMER · SPEAK & SCORE
   ===================================================================== */
const ICO={clock:'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 gear:'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>'};
const MIC_SVG='<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>';
const pad2=n=>String(n).padStart(2,'0');
const dkey=d=>d.getFullYear()+'-'+pad2(d.getMonth()+1)+'-'+pad2(d.getDate());
function fmtDur(sec){sec=Math.max(0,Math.round(sec));const h=Math.floor(sec/3600),m=Math.floor(sec%3600/60);return h?h+' h '+(m?m+' min':''):m?m+' min':sec+' s'}
const mmss=sec=>{sec=Math.max(0,Math.ceil(sec));const h=Math.floor(sec/3600),m=Math.floor(sec%3600/60),s=sec%60;return (h?h+':'+pad2(m):m)+':'+pad2(s)};
const hhmm=d=>pad2(d.getHours())+':'+pad2(d.getMinutes());

/* ---- shared sheet (phone: bottom sheet, computer: centred dialog) ---- */
function xsOpen(kind,html,onClick){let s=$('xs');
 if(!s){s=document.createElement('div');s.id='xs';s.setAttribute('role','dialog');s.setAttribute('aria-modal','true');document.body.appendChild(s);
  s.addEventListener('click',e=>{if(e.target.closest('[data-xs="close"]')){xsClose();return}if(s._h)s._h(e)});
  document.addEventListener('keydown',e=>{if(e.key=='Escape'&&!s.hidden)xsClose()})}
 s.dataset.kind=kind;s.innerHTML=`<div class="xs-back" data-xs="close"></div><div class="xs-card">${html}</div>`;s._h=onClick;s.hidden=false;
 document.documentElement.classList.add('xs-open');const f=s.querySelector('.xs-card button,.xs-card input');if(f&&!matchMedia('(max-width:600px)').matches)try{f.focus({preventScroll:true})}catch(e){}}
function xsClose(){const s=$('xs');if(s){if(s.dataset.kind=='spk'&&typeof spkStop=='function')spkStop();s.hidden=true;s.dataset.kind=''}document.documentElement.classList.remove('xs-open')}
const xsKind=()=>{const s=$('xs');return s&&!s.hidden?s.dataset.kind:''};
const xsHead=(ic,t)=>`<div class="xs-head"><span class="xs-ic" aria-hidden="true">${ic}</span><h3>${t}</h3><button type="button" class="xs-x" data-xs="close" aria-label="Close">✕</button></div>`;
const seg=(items,cur,attr)=>`<div class="xs-seg">${items.map(([v,l])=>`<button type="button" ${attr}="${v}" aria-pressed="${String(v)===String(cur)}">${l}</button>`).join('')}</div>`;

/* ---- time spent in the app (counted only while the page is open and you are active) ---- */
var APPT={};try{APPT=JSON.parse(localStorage.getItem('w15-app'))||{}}catch(e){APPT={}}
let lastAct=Date.now(),apptDirty=0;
['pointerdown','keydown','scroll','touchstart','input'].forEach(ev=>addEventListener(ev,()=>{lastAct=Date.now()},{passive:true,capture:true}));
function apptSave(){try{const keys=Object.keys(APPT).sort();keys.slice(0,Math.max(0,keys.length-60)).forEach(k=>delete APPT[k]);localStorage.setItem('w15-app',JSON.stringify(APPT))}catch(e){}}
setInterval(()=>{const busy=SESS&&!SESS.pausedAt;if(document.visibilityState!='visible'||(!busy&&Date.now()-lastAct>180000))return;const k=dkey(new Date());APPT[k]=(APPT[k]||0)+5;if(++apptDirty>=6){apptDirty=0;apptSave()}},5000);
addEventListener('pagehide',apptSave);document.addEventListener('visibilitychange',()=>{if(document.hidden)apptSave()});
const apptToday=()=>APPT[dkey(new Date())]||0;
function apptWeek(){let s=0;for(let i=0;i<7;i++){const d=new Date();d.setDate(d.getDate()-i);s+=APPT[dkey(d)]||0}return s}

/* ---- study session: chosen length, alert at the end, 10-min break after each hour when longer than 2 h ---- */
var SESS=null;try{SESS=JSON.parse(localStorage.getItem('w15-sess'))}catch(e){SESS=null}
const sessSave=()=>{try{SESS?localStorage.setItem('w15-sess',JSON.stringify(SESS)):localStorage.removeItem('w15-sess')}catch(e){}};
function sessPhases(plan){const ph=[];if(plan>120){let left=plan,h=0;while(left>0){const m=Math.min(60,left);ph.push({k:'study',m,n:++h});left-=m;if(left>0)ph.push({k:'break',m:10})}}else ph.push({k:'study',m:plan,n:1});return ph}
function sessState(){if(!SESS)return null;const ph=sessPhases(SESS.plan),now=SESS.pausedAt||Date.now(),el=(now-SESS.t0-SESS.pz)/1000;let acc=0;
 for(let i=0;i<ph.length;i++){const d=ph[i].m*60;if(el<acc+d)return{i,ph,cur:ph[i],left:acc+d-el,inPhase:el-acc,el,total:ph.reduce((a,p)=>a+p.m*60,0)};acc+=d}
 return{i:ph.length,ph,done:true,el,total:acc}}
function sessStart(min){min=Math.round(+min);if(!(min>=5&&min<=480))return false;SESS={t0:Date.now(),plan:min,pz:0,pausedAt:0,ai:0};sessSave();
 try{if(window.Notification&&Notification.permission=='default')Notification.requestPermission().catch(()=>{})}catch(e){}tickClock();return true}
function sessPause(){if(!SESS)return;if(SESS.pausedAt){SESS.pz+=Date.now()-SESS.pausedAt;SESS.pausedAt=0}else SESS.pausedAt=Date.now();sessSave();tickClock()}
function sessStop(){SESS=null;sessSave();tickClock()}
function sessSkipBreak(){const st=sessState();if(!st||st.done||st.cur.k!='break')return;SESS.pz-=Math.ceil(st.left)*1000;SESS.ai=st.i+1;sessSave();tickClock()}
let audioCtx=null;
function chime(n){try{audioCtx=audioCtx||new (window.AudioContext||window.webkitAudioContext)();const c=audioCtx;if(c.state=='suspended')c.resume();
 for(let i=0;i<n;i++)[880,1175].forEach((f,j)=>{const o=c.createOscillator(),g=c.createGain(),t=c.currentTime+i*.7+j*.18;o.type='sine';o.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.35,t+.02);g.gain.exponentialRampToValueAtTime(.001,t+.6);o.connect(g).connect(c.destination);o.start(t);o.stop(t+.65)})}catch(e){}}
addEventListener('pointerdown',()=>{try{audioCtx=audioCtx||new (window.AudioContext||window.webkitAudioContext)();if(audioCtx.state=='suspended')audioCtx.resume()}catch(e){}},{once:true,capture:true});
let titleBlink=null;const baseTitle=document.title;
function sessAlert(kind,st){const msg=kind=='end'?{ic:'🎉',t:'Time is over!',p:`You studied <b>${fmtDur(SESS.plan*60)}</b>. Great work — 辛苦了 xīnkǔ le! Take a rest.`,b:'Done'}
 :kind=='break'?{ic:'☕',t:'Break time — 10 minutes',p:`You finished hour ${st.ph[st.i-1].n}. Stand up, drink water and rest your eyes. The timer will call you back.`,b:'OK, take a break',x:'<button type="button" class="btn alt" data-al="skip">Skip the break</button>'}
 :{ic:'📚',t:'Break is over',p:`Back to study — hour ${st.cur.n} of ${st.ph.filter(p=>p.k=='study').length}. 加油 jiāyóu!`,b:"Let's go"};
 chime(kind=='end'?3:2);try{navigator.vibrate&&navigator.vibrate([300,150,300,150,300])}catch(e){}
 try{if(document.hidden&&window.Notification&&Notification.permission=='granted')new Notification(msg.t,{body:msg.p.replace(/<[^>]+>/g,''),tag:'study-timer',renotify:true})}catch(e){}
 if(document.hidden&&!titleBlink){let on=0;titleBlink=setInterval(()=>{document.title=(on=!on)?'⏰ '+msg.t:baseTitle},900);
  const stop=()=>{if(!document.hidden){clearInterval(titleBlink);titleBlink=null;document.title=baseTitle;document.removeEventListener('visibilitychange',stop)}};document.addEventListener('visibilitychange',stop)}
 xsOpen('alert',`<div class="al ${kind}" role="alertdialog" aria-live="assertive"><div class="al-ic" aria-hidden="true">${msg.ic}</div><h3>${msg.t}</h3><p>${msg.p}</p><div class="row"><button type="button" class="btn" data-al="ok">${msg.b}</button>${msg.x||''}</div></div>`,e=>{const b=e.target.closest('[data-al]');if(!b)return;if(b.dataset.al=='skip')sessSkipBreak();xsClose()});
 if(kind=='end'){SESS=null;sessSave()}}
function sessCheck(){const st=sessState();if(!st||SESS.pausedAt)return st;
 if(st.i>SESS.ai){SESS.ai=st.i;sessSave();if(st.done)sessAlert('end',st);else sessAlert(st.cur.k=='break'?'break':'back',st);return sessState()}
 return st}

/* ---- header: clock + today's time + settings ---- */
(function(){const w=document.querySelector('header .wrap');if(!w||$('htools'))return;const d=document.createElement('div');d.id='htools';d.className='htools';
 d.innerHTML=`<button type="button" class="hclk" id="hclk" aria-label="Clock and study timer">${ICO.clock}<span><b id="hclk-t">--:--</b><small id="hclk-s">today 0 min</small></span></button><button type="button" class="hset hme" id="hme" aria-label="My dashboard"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg></button><button type="button" class="hset" id="hset" aria-label="Settings">${ICO.gear}</button>`;
 w.appendChild(d);$('hclk').onclick=openTimer;$('hset').onclick=openSettings;$('hme').onclick=()=>{const b=document.querySelector('nav [data-v="me"]');if(b)b.click()};
 const p=document.createElement('button');p.type='button';p.id='tpill';p.hidden=true;p.onclick=openTimer;document.body.appendChild(p);
 try{const io=new IntersectionObserver(es=>{document.documentElement.classList.toggle('hdr-off',!es[0].isIntersecting)});io.observe(document.querySelector('header'))}catch(e){}})();
function tickClock(){const st=sessCheck(),now=new Date(),t=$('hclk-t'),s=$('hclk-s'),p=$('tpill'),c=$('hclk');if(!t)return;
 if(st&&!st.done){const brk=st.cur.k=='break';t.textContent=mmss(st.left);s.textContent=SESS.pausedAt?'paused':brk?'break':'study · ends '+hhmm(new Date(Date.now()+(st.total-st.el)*1000));
  c.classList.toggle('run',!brk);c.classList.toggle('brk',brk);c.classList.toggle('pz',!!SESS.pausedAt);
  p.hidden=false;p.className=brk?'brk':SESS.pausedAt?'pz':'run';p.innerHTML=`${ICO.clock}<b>${mmss(st.left)}</b><small>${SESS.pausedAt?'paused':brk?'break':'study'}</small>`;p.setAttribute('aria-label','Study timer: '+mmss(st.left)+' left')}
 else{t.textContent=hhmm(now);s.textContent='today '+fmtDur(apptToday());c.classList.remove('run','brk','pz');p.hidden=true}
 if(xsKind()=='timer')timerLive(st)}
setInterval(tickClock,1000);setTimeout(tickClock,50);

/* ---- timer panel ---- */
const PRESETS=[[25,'25 min'],[45,'45 min'],[60,'1 h'],[90,'1 h 30'],[120,'2 h'],[150,'2 h 30'],[180,'3 h'],[240,'4 h']];
let tSel=60;
function planText(m){const ph=sessPhases(m),b=ph.filter(p=>p.k=='break').length;return b?`${fmtDur(m*60)} of study + ${b} break${b>1?'s':''} of 10 min (after each hour) · ends about ${hhmm(new Date(Date.now()+(m+b*10)*60000))}`:`${fmtDur(m*60)} of study · ends at ${hhmm(new Date(Date.now()+m*60000))}`}
function openTimer(){const st=sessState(),notif=window.Notification?Notification.permission:'none';
 const body=st&&!st.done?`<div class="tm-run"><div class="tm-ring" id="tm-ring" style="--p:0"><div><b id="tm-left">--:--</b><small id="tm-ph">…</small></div></div>
  <div class="tm-meta" id="tm-meta"></div><div class="tm-steps" id="tm-steps"></div>
  <div class="row tm-btns"><button type="button" class="btn alt" data-tm="pause" id="tm-pause">${SESS.pausedAt?'▶ Resume':'❚❚ Pause'}</button><button type="button" class="btn alt" data-tm="skip" id="tm-skip" hidden>Skip break</button><button type="button" class="btn alt danger" data-tm="stop">■ Stop</button></div></div>`
 :`<h4>Start a revision session</h4><p class="tip">How long do you want to study? You will get an alert when the time is over.</p>
  <div class="tm-chips" role="group" aria-label="Session length">${PRESETS.map(([m,l])=>`<button type="button" data-tmset="${m}" aria-pressed="${tSel==m}">${l}</button>`).join('')}</div>
  <label class="tm-own">Or your own time: <input id="tm-min" type="number" inputmode="numeric" min="5" max="480" step="5" value="${PRESETS.some(p=>p[0]==tSel)?'':tSel}" placeholder="minutes"> min</label>
  <p class="tm-plan" id="tm-plan">${planText(tSel)}</p>
  <p class="tip">More than 2 hours? A <b>10-minute break</b> is added after every hour of study.</p>
  <button type="button" class="btn big tm-start" data-tm="start">▶ Start studying</button>`;
 xsOpen('timer',`${xsHead(ICO.clock,'Clock & study timer')}
 <div class="tm-now"><b id="tm-now">${hhmm(new Date())}</b><span>${new Date().toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long'})}</span></div>
 <div class="tm-stats"><div><b id="tm-today">${fmtDur(apptToday())}</b><span>in the app today</span></div><div><b>${fmtDur(apptWeek())}</b><span>last 7 days</span></div></div>
 ${body}
 <p class="tip tm-note">${notif=='granted'?'Alerts: sound, vibration and a notification.':notif=='default'?'Alerts come with sound and vibration. <button type="button" class="linkbtn" data-tm="notif">Also allow notifications</button> so you see them when the app is in the background.':'Alerts come with sound and vibration while the app is open.'} Keep the app open: phones pause apps when the screen is locked, so a late alert shows when you come back.</p>`,e=>{
  const b=e.target.closest('[data-tm],[data-tmset]');if(!b)return;
  if(b.dataset.tmset){tSel=+b.dataset.tmset;openTimer();return}
  const a=b.dataset.tm;
  if(a=='start'){const own=$('tm-min')&&+$('tm-min').value;if(own){if(!(own>=5&&own<=480)){$('tm-plan').textContent='Choose between 5 and 480 minutes.';return}tSel=own}sessStart(tSel);openTimer();return}
  if(a=='pause'){sessPause();openTimer();return}if(a=='skip'){sessSkipBreak();openTimer();return}
  if(a=='stop'){if(b.dataset.sure){sessStop();openTimer()}else{b.dataset.sure=1;b.textContent='Sure? Tap again'}return}
  if(a=='notif'){try{Notification.requestPermission().then(()=>openTimer())}catch(x){}}});
 const mi=$('tm-min');if(mi)mi.oninput=()=>{const v=+mi.value;document.querySelectorAll('[data-tmset]').forEach(x=>x.setAttribute('aria-pressed','false'));if(v>=5&&v<=480){tSel=v;$('tm-plan').textContent=planText(v)}else $('tm-plan').textContent='Choose between 5 and 480 minutes.'};
 timerLive(st)}
function timerLive(st){const n=$('tm-now');if(n)n.textContent=new Date().toLocaleTimeString('en-GB');const td=$('tm-today');if(td)td.textContent=fmtDur(apptToday());
 if(!st||st.done||!$('tm-left'))return;const d=st.cur.m*60,brk=st.cur.k=='break',studyN=st.ph.filter(p=>p.k=='study').length;
 $('tm-left').textContent=mmss(st.left);$('tm-ph').textContent=SESS.pausedAt?'paused':brk?'break':studyN>1?'study · hour '+st.cur.n+'/'+studyN:'study';
 const r=$('tm-ring');r.style.setProperty('--p',Math.min(100,st.inPhase/d*100).toFixed(1));r.classList.toggle('brk',brk);
 $('tm-meta').textContent=`Plan: ${fmtDur(SESS.plan*60)} of study · started ${hhmm(new Date(SESS.t0))} · ends about ${hhmm(new Date(Date.now()+(st.total-st.el)*1000))}`;
 $('tm-steps').innerHTML=st.ph.map((p,i)=>`<span class="${p.k}${i<st.i?' done':i==st.i?' cur':''}" style="flex:${p.m}" title="${p.k=='break'?'Break 10 min':'Study '+p.m+' min'}"></span>`).join('');
 $('tm-skip').hidden=!brk;$('tm-pause').textContent=SESS.pausedAt?'▶ Resume':'❚❚ Pause'}

/* ---- settings panel ---- */
function openSettings(){const vb=document.querySelector('[data-voice][aria-pressed="true"]'),sb=document.querySelector('[data-speed][aria-pressed="true"]'),who=document.querySelector('footer.credits .who');
 xsOpen('settings',`${xsHead(ICO.gear,'Settings')}
 <section class="xs-sec"><h4>Study time</h4><div class="xs-row"><span>In the app today</span><b>${fmtDur(apptToday())}</b></div><div class="xs-row"><span>Last 7 days</span><b>${fmtDur(apptWeek())}</b></div>
  <button type="button" class="btn sm" data-st="timer">${ICO.clock} ${SESS?'Open the running session':'Plan a study session'}</button></section>
 <section class="xs-sec"><h4>Sound</h4><div class="xs-row"><span>Voice</span>${seg([['f','Female'],['m','Male']],vb?vb.dataset.voice:'f','data-st-voice')}</div><div class="xs-row"><span>Speed</span>${seg([['0','Normal'],['1','Slow']],sb?sb.dataset.speed:'0','data-st-speed')}</div><p class="tip">Female: most words are spoken by a real person. Sentences, and all of the male voice, are a computer voice.</p></section>
 <section class="xs-sec"><h4>Meanings</h4><div class="xs-row wrap"><span>Language</span><div class="xs-seg ml-seg">${mlBtns()}</div></div></section>
 <section class="xs-sec"><h4>Show while studying</h4><div class="xs-row"><span>Pinyin</span>${seg([[1,'Show'],[0,'Hide']],SHOW.py?1:0,'data-st-py')}</div><div class="xs-row"><span>English</span>${seg([[1,'Show'],[0,'Hide']],SHOW.en?1:0,'data-st-en')}</div><p class="tip">Hidden text is blurred — tap it to peek.</p></section>
 <section class="xs-sec"><h4>Writing practice</h4><div class="xs-row wrap"><span>Write each character</span>${seg([[5,'×5'],[10,'×10'],[15,'×15'],[20,'×20'],[30,'×30']],TOTAL,'data-st-reps')}</div><p class="tip">×10 is recommended.</p></section>
 ${who?`<section class="xs-sec"><h4>Account</h4><div class="xs-row"><span>${who.innerHTML.replace(/ · <button[\s\S]*$/,'')}</span><button type="button" class="btn sm alt" data-st="logout">Log out</button></div><p class="tip">Your progress is saved to your account and works on any phone after logging in.</p></section>`:''}
 <section class="xs-sec about"><h4>About</h4><p><b>${typeof APPNAME!='undefined'?APPNAME:'中文 Exam prep'}</b> — a free revision app for our class at JUFE (Jiangxi University of Finance and Economics · 江西财经大学). The official textbooks and your teacher are the main reference.</p>
  <p>Made by Harbil Abdelghafour, Oussama Ziane, Ayoub Akacha, Islame Chahboune and Hafasa Mounji.</p>
  <p class="tip">Character meanings: CC-CEDICT (CC BY-SA 4.0). Pictures and emoji: Microsoft Fluent Emoji (MIT); flags: Twemoji (CC BY 4.0). HSK 1–4 word list: HSK 3.0 syllabus (via hsk30, MIT; complete-hsk-vocabulary, MIT). Some example sentences: Tatoeba (CC BY 2.0 FR), English checked by us. Stroke order: Hanzi Writer data (Arphic Public License). Word recordings by a real speaker: Audio-CMN (github.com/hugolpz/audio-cmn) (CC BY-SA 4.0, 2015), Yue Tan, Nicolas Vion, Hugo Pierre Lopez. Character parts in the hints: Make Me a Hanzi (Unihan, CJKlib).</p></section>`,e=>{
  const b=e.target.closest('button');if(!b)return;const ds=b.dataset;
  if(ds.st=='timer'){openTimer();return}
  if(ds.st=='logout'){const lb=document.querySelector('footer.credits .who button');xsClose();if(lb)lb.click();return}
  if(ds.stVoice){const x=document.querySelector(`[data-voice="${ds.stVoice}"]`);if(x)x.click()}
  else if(ds.stSpeed){const x=document.querySelector(`[data-speed="${ds.stSpeed}"]`);if(x)x.click()}
  else if(ds.stPy!=null){if(String(SHOW.py?1:0)!=ds.stPy)showToggle('py')}
  else if(ds.stEn!=null){if(String(SHOW.en?1:0)!=ds.stEn)showToggle('en')}
  else if(ds.stReps){setReps(+ds.stReps)}
  else if(ds.arset!=null){setTimeout(openSettings,60);return}
  else return;
  const y=document.querySelector('#xs .xs-card').scrollTop;openSettings();document.querySelector('#xs .xs-card').scrollTop=y})}

/* ---- Library: say the word, get a score ---- */
let SPKREC=null;
function spkStop(){try{if(DICT&&DICT.active())DICT.stop().catch(()=>{})}catch(e){}try{if(SPKREC&&SPKREC.state=='recording')SPKREC.stop()}catch(e){}}
function spkScore(h,got){got=String(got||'').replace(/[\s，。？！,.?!、]/g,'');if(!got)return{s:0,m:"I didn't hear anything. Hold the phone closer and try again."};
 if(got.includes(h))return{s:100,m:'Perfect — I understood exactly '+h+'!'};
 const r=lcsMark(h,got);if(r.r>=1)return{s:85,m:'The sounds are right, but I understood other characters. Check your tones.',ok:r.ok};
 return{s:Math.round(r.r*70),m:r.r>=.5?'Close — some syllables were not clear. Listen again and repeat.':'Not yet — listen to the teacher and try again slowly.',ok:r.ok}}
function spkWord(h){const w=LIB.find(x=>x.h==h)||{h,p:'',e:''},best=((prog['#spk']||{})[h]||{}).b,canRec=!DICT&&navigator.mediaDevices&&window.MediaRecorder;
 xsOpen('spk',`${xsHead(MIC_SVG,'Say the word')}
 <div class="spk-w"><div class="zh spk-h">${esc(h)}</div><div class="py2">${esc(w.p)}</div><div class="tip">${esc(w.e)}</div></div>
 <div class="row spk-btns"><button type="button" class="btn alt" data-sp="listen">▶ Listen</button><button type="button" class="btn alt" data-sp="slow">▶ Slow</button>
 ${DICT?`<button type="button" class="btn rb" data-sp="rec" id="spk-rec">${MIC_SVG} Speak</button>`:canRec?`<button type="button" class="btn rb" data-sp="rec2" id="spk-rec">${MIC_SVG} Record my voice</button>`:''}</div>
 <div class="spk-heard zh" id="spk-heard"></div><div id="spk-res" class="spk-res">${best!=null?`<p class="tip">Your best score: <b>${best}%</b></p>`:''}</div>
 ${!DICT?`<p class="tip">${canRec?'Speech recognition is not available in this browser, so the app cannot score you automatically. Record yourself, then compare your voice with the teacher and rate yourself honestly.':'This browser cannot use the microphone. Listen and repeat aloud.'} Automatic scores work in Safari on iPhone and in Chrome/Edge on a computer.</p>`:'<p class="tip">Tap Speak, say the word once, and wait. The score shows how well the app understood each syllable.</p>'}`,e=>{
  const b=e.target.closest('[data-sp]');if(!b)return;const a=b.dataset.sp;
  if(a=='listen'||a=='slow'){speak(h,a=='slow');return}
  if(a=='rec'){recBtn(b,$('spk-heard'),(t,r)=>{if(t==null){$('spk-res').innerHTML=`<p class="tip">${esc(micNote(r)||'Could not listen. Try again.')}</p>`;return}spkShow(h,spkScore(h,t))},5);return}
  if(a=='rec2'){spkRecord(b,h);return}
  if(a=='me'){const u=b.dataset.u;if(u){try{AU.el.pause()}catch(x){}const au=new Audio(u);au.play().catch(()=>{})}return}
  if(a=='good'||a=='again'){spkSave(h,a=='good'?80:40);$('spk-res').innerHTML=`<p class="tip">${a=='good'?'Saved — well done! 很好!':'Saved. Listen again and try once more.'}</p>`}})}
function spkSave(h,s){const P=prog['#spk']||{},x=P[h]||{b:0,n:0};x.n++;x.b=Math.max(x.b,s);x.last=s;P[h]=x;prog['#spk']=P;save()}
function spkShow(h,R){spkSave(h,R.s);const col=R.s>=85?'ok':R.s>=50?'mid':'low';
 $('spk-res').innerHTML=`<div class="spk-score ${col}" style="--p:${R.s}"><b>${R.s}%</b></div><div><p class="zh spk-mark">${R.ok?markHTML(h,R.ok):R.s==100?`<span class="hit">${esc(h)}</span>`:esc(h)}</p><p>${esc(R.m)}</p><p class="tip">Best: ${((prog['#spk']||{})[h]||{}).b}% · tries: ${((prog['#spk']||{})[h]||{}).n}</p></div>`}
async function spkRecord(btn,h){if(SPKREC&&SPKREC.state=='recording'){SPKREC.stop();return}
 try{const st=await navigator.mediaDevices.getUserMedia({audio:true}),ch=[];SPKREC=new MediaRecorder(st);SPKREC.ondataavailable=e=>ch.push(e.data);
  SPKREC.onstop=()=>{st.getTracks().forEach(t=>t.stop());btn.classList.remove('rec');btn.innerHTML=MIC_SVG+' Record again';const u=URL.createObjectURL(new Blob(ch,{type:SPKREC.mimeType||'audio/webm'}));
   $('spk-res').innerHTML=`<div class="row"><button type="button" class="btn sm alt" data-sp="me" data-u="${u}">▶ My voice</button><button type="button" class="btn sm alt" data-sp="listen">▶ Teacher</button></div><p>Do they sound the same — same tones?</p><div class="row"><button type="button" class="btn sm" data-sp="good">👍 Yes, good</button><button type="button" class="btn sm alt" data-sp="again">🔁 Not yet</button></div>`};
  SPKREC.start();btn.classList.add('rec');btn.textContent='■ Stop (or wait 4 s)';setTimeout(()=>{if(SPKREC&&SPKREC.state=='recording')SPKREC.stop()},4000)}
 catch(e){$('spk-res').innerHTML='<p class="tip">The microphone is not allowed. Allow it in your browser settings and try again.</p>'}}


/* ================= My-Laoshi: HSK 1–4 (self-paced plan, level guide, device-voice audio) ================= */
function hPace(){return Math.max(1,Math.min(4,+(prog['#hp'+SUBJ]||1)))}
function planH(){const ls=LS(),pace=hPace(),RPH=[1,4,6,2,5,3],t0=today0(),U=[],k=SUBJ;
 ls.forEach((l,i)=>{const n=W.filter(w=>w.l==l).length,T=[],hasD=DATA[k].DLG&&DATA[k].DLG[l],add=(go,t,pk)=>T.push({pk:pk||go,go,t,b0:0});
  add('learn:'+l,`${LN(l)}: learn the ${n} words (listen, hanzi, pinyin, meaning)`,'lib:'+l);
  if(hasD)add('dlg:'+l,`${LN(l)}: dialogue — listen first, then role-play`);
  if(i%2==1&&SB){const p=RPH[(i>>1)%6];T.push({pk:'mockp:'+p+'#'+l,go:'mockp:'+p,t:`Mock part ${p}: ${SB.PARTS[p-1].n} (${SB.PARTS[p-1].e})`,b0:0})}
  add('lc:'+l,`${LN(l)}: lesson check (no hints)`);U.push(T)});
 const end=[[['full#1','full',`Full ${SUBJ_INFO[k].n} practice mock`],['weak#1','weak','Check Weak areas and revise the lowest part'],['review#1','review','Learn again the words you missed']],[['full#2','full','Final full mock — aim for 85%+']]].map(a=>a.map(([pk,go,t])=>({pk,go,t,b0:0})));
 // steps finished on earlier days disappear, everything else moves up to today
 const left=a=>a.map(T=>T.filter(x=>!doneBefore(k,x.pk))).filter(T=>T.length),R1=left(U),out=[],day=i=>new Date(t0.getFullYear(),t0.getMonth(),t0.getDate()+i);
 for(let i=0;i<R1.length;i+=pace)out.push(R1.slice(i,i+pace).flat());left(end).forEach(T=>out.push(T));
 return out.map((items,i)=>({d:day(i),items}))}
function guideCard(){const G=(DATA[SUBJ]||{}).GUIDE;if(!G)return'';const f=a=>a[0]==a[1]?a[1]:`${a[0]} new · ${a[1]} total`;
 return `<details class="panel hguide"${prog['#hg'+SUBJ]?'':' open'}><summary><span class="hg-ic" aria-hidden="true">${emo('open-book')}</span><b>HSK ${G.level} level guide</b><small>exam format · word counts · key grammar${G.hw?' · characters to write':''}</small></summary>
 <p>${esc(G.about)}</p>
 <div class="hg-grid"><div><b>${f(G.words)}</b><span>words</span></div><div><b>${f(G.read)}</b><span>characters to read</span></div><div><b>${G.write[1]?f(G.write):'—'}</b><span>characters to write by hand</span></div><div><b>${f(G.gram)}</b><span>grammar points</span></div></div>
 <h4>The exam (HSK 3.0)</h4><table class="hg-t"><thead><tr><th>Part</th><th>Questions</th><th>Time</th></tr></thead><tbody>${G.parts.map(p=>`<tr><td>${esc(p[0])}</td><td>${esc(p[1])}</td><td>${esc(p[2])}</td></tr>`).join('')}<tr class="tot"><td>Total</td><td></td><td>${esc(G.total)}</td></tr></tbody></table>
 <p class="tip">From HSK 3.0 (2025 syllabus). The exact number of items can change — check the official notice of your test centre (chinesetest.cn) before you register.</p>
 <h4>Tips</h4><ul class="hg-tips">${G.tips.map(t=>`<li>${esc(t)}</li>`).join('')}</ul>
 <h4>Key grammar (${G.grammar.length} patterns — also in the unit notes)</h4><div class="hg-gram">${G.grammar.map(g=>`<div class="hg-g"><b class="zh">${esc(g[0])}</b><span>${esc(g[1])}</span><span class="zh hg-ex">${esc(g[2])} <button type="button" class="ib" data-say="${esc(g[2])}" aria-label="Listen">▶</button></span><small>${esc(g[3])} — ${esc(g[4])}</small></div>`).join('')}</div>
 ${G.hw?`<h4>Characters to write by hand at HSK ${G.level} (${[...G.hw].length})</h4><p class="zh hg-hw" lang="zh">${[...G.hw].map(c=>`<span>${c}</span>`).join('')}</p><p class="tip">Practise them in the Writing section: every word that uses them is in this level or the levels before.</p>`:''}
 </details>`}
function hHero(P,hist){const I=SUBJ_INFO[SUBJ],pace=hPace(),end=P.length?P[P.length-1].d:today0(),nU=LS().length;
 return `<section class="hero hhero"><div><p class="eyebrow">My-Laoshi · 我的老师 · ${esc(I.lt)}</p><h2>${I.n} — your study plan</h2>
 <p>${nU} units · ${W.length} words. Each unit: learn → ${DATA[SUBJ].DLG&&Object.keys(DATA[SUBJ].DLG).length?'dialogue → ':''}lesson check. A mock part every 2 units, full mock tests at the end. ${hist.length?'Last mock: <b>'+Math.round(hist[hist.length-1].p)+'%</b>.':''}</p>
 <div class="hpace" role="group" aria-label="Units per day"><span>Speed</span>${[1,2,3].map(n=>`<button type="button" data-hp="${n}" aria-pressed="${pace==n}">${n} unit${n>1?'s':''} a day</button>`).join('')}<button type="button" class="linkbtn" data-hrestart="1">Start from Unit 1 again</button></div>
 <p class="tip">Finish: <b>${end.toLocaleDateString(undefined,{weekday:'short',day:'numeric',month:'short'})}</b> · missed days are not lost: the plan always continues from today.</p></div></section>${guideCard()}`}
function hBind(){const m=$('main');
 m.querySelectorAll('[data-hp]').forEach(b=>b.onclick=()=>{prog['#hp'+SUBJ]=+b.dataset.hp;save();renderPlanX()});
 const r=m.querySelector('[data-hrestart]');if(r)r.onclick=()=>{if(!confirm('Clear the ticks of this plan and start again from Unit 1? Your words and scores stay.'))return;prog[planKeyOf(SUBJ)]={};save();renderPlanX()};
 const d=m.querySelector('.hguide');if(d)d.addEventListener('toggle',()=>{prog['#hg'+SUBJ]=d.open?0:1;save()});
 m.querySelectorAll('.hguide [data-say]').forEach(b=>b.onclick=e=>{e.preventDefault();sayEnd(b.dataset.say)})}
/* audio: a recording if there is one, otherwise the device voice (HSK sections have no recordings) */
function hasRec(k,t){try{const h=x=>!!(IDX&&IDX[x]&&((IDX[x].f||{})[t]||(IDX[x].m||{})[t]||(IDX[x].h||{})[t]));return h(k)||(k=='s'&&h('w'))||(k=='w'&&h('s'))}catch(e){return false}}
function sayEnd(t,slow){return new Promise(async res=>{let done=false;const fin=()=>{if(!done){done=true;clearTimeout(tm);clearInterval(iv);res()}};let iv=0;const tm=setTimeout(fin,Math.max(4000,[...t].length*650));
 try{if(typeof TT!='undefined'&&TT){await TT.speak(t,{language:'zh-CN',rate:slow?0.7:0.9});fin();return}}catch(e){}
 try{if(!speakDev(t,slow)){fin();return}let seen=false;iv=setInterval(()=>{const sp=speechSynthesis.speaking||speechSynthesis.pending;if(sp)seen=true;else if(seen)setTimeout(fin,120)},150);setTimeout(()=>{if(!seen)fin()},2500)}catch(e){fin()}})}
function auPlay(k,t,v,slow){return hasRec(k,t)?playEnd(k,t,v,slow):sayEnd(t,slow)}
/* after the exams: the closed plan page points to the HSK levels */
const _rpc=renderPlanClosed;renderPlanClosed=function(){_rpc();if(!LAOSHI)return;const sec=document.querySelector('.pclosed');if(!sec)return;
 const d=document.createElement('div');d.className='pc-hsk';d.innerHTML=`<h3>Keep going with My-Laoshi · HSK 1–4</h3><p>Library, plan, writing, dialogues, mock tests and weak areas for each HSK level.</p><div class="pc-next">${['H1','H2','H3','H4'].map(k=>`<button type="button" class="pc-sub" data-pcs="${k}"><span class="zh">${SUBJ_INFO[k].n}</span><b>${SUBJ_INFO[k].nw} words</b><small>HSK 3.0</small></button>`).join('')}</div>`;
 sec.insertBefore(d,sec.querySelector('.pc-rev'))};


/* ================= Speaking · presentation: the teacher's 10 topics with preparation help ================= */
function presHelp(B,pb){const G=B.PRESG||{},op=prog['#presOpen'];
 const A=mlSmall;const say=(t,l)=>`<button type="button" class="ib" data-psay="${esc(t)}" aria-label="Listen${l?' to '+esc(l):''}">▶</button>`;
 const gen=G.structure?`<details class="panel pr-gen"><summary><b>How to prepare</b> <small>structure · linking words · steps · on the exam day</small></summary>
  <h4>Structure of your talk (1–2 minutes)</h4><div class="pr-st">${G.structure.map(x=>`<div><b>${esc(x[0])}</b><span class="zh">${esc(x[1])}</span>${x[2]?`<span class="sp">${esc(x[2])}</span>`:''}<small>${esc(x[3])}</small>${A(x[0])}${A(x[3])}</div>`).join('')}</div>
  <h4>Linking words</h4><div class="pr-w">${G.links.map(w=>`<span class="pr-chip"><b class="zh">${esc(w[0])}</b> ${esc(w[1])} · ${esc(w[2])}${A(w[2])}</span>`).join('')}</div>
  <h4>6 steps to prepare</h4><ol class="pr-ol">${G.steps.map(x=>`<li>${esc(x)}${A(x)}</li>`).join('')}</ol>
  <h4>On the exam day</h4><ul class="pr-ol">${G.day.map(x=>`<li>${esc(x)}${A(x)}</li>`).join('')}</ul></details>`:'';
 return pcPlan()+meCard()+gen+`<h3 class="pr-h">The 10 topics <small>— the presentation is in Chinese. Open a topic to prepare, then press 🎙 Practise.</small></h3><div class="pr-trans" role="group" aria-label="Translation"><span>Translation</span>${mlBtns()}</div><div class="pr-list">${B.PRES.map((t,i)=>{const X=t[5]||{};return `<details class="panel pr-t" data-pi="${i}"${op===i?' open':''}><summary><span class="tn">${i+1}</span><span class="pr-ti"><b class="zh">${esc(t[0])}${prog['#myTopic']===i?' <span class="pr-pin">📌 my topic</span>':''}</b><small>${esc(t[2])}${X.ls?' · '+esc(X.ls):''}</small>${A(t[2])}</span><span class="pr-stars" aria-label="${pcStars(i).n} of 5 steps done">${pcStars(i).html}</span></summary>
  <div class="pr-start"><button class="btn" data-coach="${i}">${pcStars(i).n?'▶ Continue':'▶ Start'} the 5-step coach</button><button type="button" class="linkbtn" data-pin="${i}">${prog['#myTopic']===i?'Unpin':'📌 This is my topic'}</button></div>
  <h4>What to say — the 5 points</h4><ol class="pr-ol pr-pts">${(X.ol||t[3].map(x=>[x,'',''])).map(o=>`<li><span class="zh">${esc(o[0])}</span> ${say(o[0])}${o[1]?`<span class="sp">${esc(o[1])}</span>`:''}${o[2]?`<small>${esc(o[2])}</small>`:''}${A(o[2])}</li>`).join('')}</ol>
  ${X.w?`<h4>Key words</h4><div class="pr-w">${X.w.map(w=>`<button type="button" class="pr-chip" data-psay="${esc(w[0])}"><b class="zh">${esc(w[0])}</b> ${esc(w[1])} · ${esc(w[2])}${A(w[2])}</button>`).join('')}</div>`:''}
  ${X.f?`<h4>Sentence patterns — fill in your own information</h4><div class="pr-f">${X.f.map(f=>`<div><span class="zh">${esc(f[0])}</span><span class="sp">${esc(f[1])}</span><small>${esc(f[2])}</small>${A(f[2])}</div>`).join('')}</div>`:''}
  <h4>Model talk <button type="button" class="btn sm alt" data-pall="${i}">▶ Listen to all</button></h4><div class="pr-m">${t[4].map(x=>`<div class="pr-l"><div><span class="zh">${esc(x[0])}</span><span class="sp">${esc(x[1])}</span><small>${esc(x[2])}</small>${A(x[2])}</div>${say(x[0])}</div>`).join('')}</div>
  ${X.tip?`<p class="tip pr-tip">💡 ${esc(X.tip)}${A(X.tip)}</p>`:''}
  <p class="tip">${MAKEIT}${mlSmall(MAKEIT)}</p>
  <div class="row"><button class="btn" data-coach="${i}">${pcStars(i).n?'Continue':'Start'} the 5-step coach</button><button class="btn alt" data-tp="${i}">🎙 Exam practice (scored)</button></div></details>`}).join('')}</div>`}
function presBind(){const m=$('main');
 m.querySelectorAll('[data-me]').forEach(b=>b.onclick=()=>meOpen(null));
 m.querySelectorAll('[data-coach]').forEach(b=>b.onclick=e=>{e.preventDefault();const i=+b.dataset.coach;PC={i,s:pcNext(i),k:0};renderCoach();window.scrollTo(0,0)});
 m.querySelectorAll('[data-pin]').forEach(b=>b.onclick=e=>{e.preventDefault();const i=+b.dataset.pin;prog['#myTopic']=prog['#myTopic']===i?null:i;save();const y=window.scrollY;renderMockS();window.scrollTo(0,y)});
 m.querySelectorAll('[data-psay]').forEach(b=>b.onclick=e=>{e.preventDefault();e.stopPropagation();++tok;auPlay('s',b.dataset.psay,VOICE)});
 m.querySelectorAll('[data-pall]').forEach(b=>b.onclick=e=>{e.preventDefault();const t=SB.PRES[+b.dataset.pall];(async()=>{const tt=++tok;for(const x of t[4]){if(tt!==tok)return;await auPlay('s',x[0],VOICE);await wait(250)}})()});
 m.querySelectorAll('.pr-t').forEach(d=>d.addEventListener('toggle',()=>{if(d.open){prog['#presOpen']=+d.dataset.pi;save();m.querySelectorAll('.pr-t').forEach(o=>{if(o!==d)o.open=false})}}))}


/* ================= Presentation coach: 5 steps for beginners (listen → build → memorize → say → exam) ================= */
var PC=null;
/* ================= My information: one form, then every talk is about the student =================
   Saved only on this device (localStorage 'cpa-me', NOT synced): age, birthday and family details are personal. Data: BANK.ME (tools/data/speaking/profile.py). */
let ME={};try{ME=JSON.parse(localStorage.getItem('cpa-me')||'{}')||{}}catch(e){}
const meSave=()=>{try{localStorage.setItem('cpa-me',JSON.stringify(ME))}catch(e){}},MD=()=>(DATA.S&&DATA.S.BANK&&DATA.S.BANK.ME)||(SB&&SB.ME)||null;
const isZh=s=>/[\u4e00-\u9fff]/.test(s||''),plain=s=>String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z]/g,'');
function meNum(n){const Z='零一二三四五六七八九十',P=['líng','yī','èr','sān','sì','wǔ','liù','qī','bā','jiǔ','shí'];if(n<=10)return [Z[n],P[n],String(n)];const t=n/10|0,u=n%10;
 return [(t>1?Z[t]:'')+'十'+(u?Z[u]:''),(t>1?P[t]:'')+'shí'+(u?(u==2?"'":'')+P[u]:''),String(n)]}
let CHPY=null;function zhPy(z,person){if(!CHPY){CHPY={};(MD().CH||'').split(' ').forEach(x=>CHPY[x[0]]=x.slice(1))}const a=[...z].map(c=>CHPY[c]);if(!a.length||a.some(x=>!x))return'';
 const join=x=>x.reduce((o,s)=>o+(o&&/^[aāáǎàoōóǒòeēéěè]/.test(s)?"'":'')+s,''),cap=s=>s?s[0].toUpperCase()+s.slice(1):s;return person&&a.length>1&&a.length<4&&MD().SUR.includes(z[0])?cap(a[0])+' '+cap(join(a.slice(1))):cap(join(a))}
/* a name in any alphabet -> [Chinese, pinyin, as typed] */
function meName(t,g){t=String(t||'').trim();if(!t)return null;const M=MD();if(isZh(t)){const y=[...M.NM,...M.NW].find(n=>n[0]==t),q=y?y[1]:zhPy(t,true)||t;return [t,q,y?y[2][0]:q]}const L=g=='f'?[...M.NW,...M.NM]:[...M.NM,...M.NW],tr=[t,t.split(/[\s-]+/)[0]].map(plain);
 for(const q of tr){if(!q)continue;const x=L.find(n=>n[2].some(e=>plain(e)==q));if(x)return [x[0],x[1],t]}return [t,t,t]}
const mePick=(k,L)=>{const v=ME[k];if(v==null||v==='')return null;if(v==='o'){const t=(ME[k+'o']||'').trim();if(!t)return null;const x=meWord(t);return x||[t,isZh(t)?zhPy(t)||t:t,t]}return L[+v]||null};
// a word typed by hand (Chinese or English) that the app knows
function meWord(t){const M=MD(),n=s=>s.toLowerCase().replace(/^(a|an|the) /,'').trim(),all=[...M.JOB,...M.MAJ,...Object.values(SB.PRES).flatMap(p=>((p[5]||{}).b||[]).flatMap(l=>Object.values(l[3]||{}).flat()))];return all.find(x=>x[0]==t||n(x[2])==n(t))||null}
const meOpt=(i,k)=>(((SB.PRES[i][5]||{}).b||[]).map(l=>(l[3]||{})[k]).find(Boolean))||[];
const meCity=()=>{const t=(ME.ct||'').trim();if(!t)return null;if(isZh(t)){const y=MD().CITY.find(c=>c[0]==t);return [t,y?y[1]:zhPy(t)||t,y?y[2][0]:t]}const x=MD().CITY.find(c=>c[2].some(e=>plain(e)==plain(t)));return x?[x[0],x[1],t]:[t,t,t]};
const meCtry=()=>{if(ME.c==='o'){const t=(ME.co||'').trim();return t?[t,zhPy(t)||t,t]:null}const x=ME.c!=null&&ME.c!==''?MD().C[+ME.c]:null;return x?[x[0],x[1],x[3]]:null};
const TIMES=[['一个月','yí ge yuè','one month'],['两个月','liǎng ge yuè','two months'],['三个月','sān ge yuè','three months'],['四个月','sì ge yuè','four months'],['半年','bàn nián','half a year'],['一年','yì nián','one year'],['两年','liǎng nián','two years'],['三年','sān nián','three years']];
const SIBS=[['ob','哥哥','gēge','older brother'],['os','姐姐','jiějie','older sister'],['yb','弟弟','dìdi','younger brother'],['ys','妹妹','mèimei','younger sister']],MON=['January','February','March','April','May','June','July','August','September','October','November','December'];
const sibSet=()=>SIBS.some(s=>ME[s[0]]!=null&&ME[s[0]]!==''),sibSum=()=>SIBS.reduce((a,s)=>a+(+ME[s[0]]||0),0);
function andList(L,sep){const j=(x,a,b)=>x.length<2?x.join(''):x.slice(0,-1).join(a)+b+x[x.length-1];return [j(L.map(x=>x[0]),'、','和'),j(L.map(x=>x[1]),', ',' hé '),j(L.map(x=>x[2]),', ',' and ')]}
function meVal(i,k){const M=MD();if(!M)return null;const age=v=>v>0&&v<100?meNum(+v):null;
 switch(i+k){
  case'0n':{const z=(ME.zh||'').trim();if(z){const y=meName(z);return [z,y[1],(ME.nm||'').trim()||y[2]]}return meName(ME.nm,ME.g)}
  case'0c':return meCtry();case'0a':return age(ME.a);case'0h':return meCity();
  case'0b':{const m=+ME.bm;if(!m)return null;const n=meNum(m);return [n[0]+'月',(m==1?'yī':n[1])+' yuè',MON[m-1]]}
  case'0d':{const d=+ME.bd;if(!d)return null;const n=meNum(d);return [n[0]+'号',n[1]+' hào',String(d)]}
  case'0t':return ME.t!=null&&ME.t!==''?TIMES[+ME.t]:null;case'0j':return mePick('mj',M.MAJ);
  case'0x':return mePick('h1',meOpt(0,'x'));case'0y':return mePick('h2',meOpt(0,'x'));
  case'0l':{const L=(ME.lg||[]).map(n=>M.L[n]).filter(Boolean);return L.length?andList(L):null}
  case'1n':{const n=+ME.fam||(sibSet()?3+sibSum():0);return n?(n==2?['两','liǎng','2']:meNum(n)):null}
  case'1s':{const L=SIBS.filter(s=>+ME[s[0]]).map(s=>{const n=+ME[s[0]],q=n==1?['一个','yí ge',/^o/.test(s[3])?'an':'a']:n==2?['两个','liǎng ge','two']:[meNum(n)[0]+'个',meNum(n)[1]+' ge',String(n)];return [q[0]+s[1],q[1]+' '+s[2],q[2]+' '+s[3]+(n>1?'s':'')]});return L.length?andList(L):null}
  case'1f':return meName(ME.fn,'m');case'1m':return meName(ME.mn,'f');case'1a':return age(ME.fa);case'1b':return age(ME.ma);
  case'1j':return mePick('fj',M.JOB);case'1k':return mePick('mk',M.JOB);
  case'2t':return mePick('ts',meOpt(2,'t'));case'2k':return mePick('ts',meOpt(2,'t'))?['口语','kǒuyǔ','speaking']:null;
  case'4f':return mePick('fd',meOpt(4,'f'));case'4d':return mePick('dr',meOpt(4,'d'));case'4x':case'9x':return mePick('ds',meOpt(4,'x'));
  case'4c':case'9c':{const x=meCtry();return x?[x[0]+'菜',x[1]+' cài',x[2]+' food']:null}
  case'6w':{const x=meName(ME.fr,'');return x?['我的朋友'+x[0],'wǒ de péngyou '+x[1],'my friend '+x[2]]:null}}return null}
/* extra sentences for the self-introduction: on when filled in (gender: only if the student wants it) */
const XTRA=[['h','City','我家在{h}。','Wǒ jiā zài {h}.','My home is in {h}.',1],['g','Gender','','','',1],['b','Birthday','我的生日是{b}{d}。','Wǒ de shēngrì shì {b} {d}.','My birthday is {d} {b}.',2],['t','Time in China','我来中国{t}了。','Wǒ lái Zhōngguó {t} le.','I have been in China for {t}.',4],['j','Major','我以后想学习{j}。','Wǒ yǐhòu xiǎng xuéxí {j}.','In the future I want to study {j}.',4]];
const xHas=k=>k=='g'?!!ME.g:k=='b'?!!(+ME.bm&&+ME.bd):!!meVal(0,k),xOn=k=>xHas(k)&&(((ME.x||{})[k])??(k=='g'?0:1));
function pcLines(i){const b=((SB.PRES[i][5]||{}).b||[]).slice();if(!MD())return b;
 if(i==0){const o=[];b.forEach((l,n)=>{o.push(l);XTRA.forEach(x=>{if(x[5]==n&&xOn(x[0]))o.push(x[0]=='g'?(ME.g=='f'?['我是女生。','Wǒ shì nǚshēng.','I am a girl.']:['我是男生。','Wǒ shì nánshēng.','I am a boy.']):[x[2],x[3],x[4]])})});return o}
 if(i==1){if(sibSet()&&!sibSum())b[2]=['我没有兄弟姐妹。','Wǒ méiyǒu xiōngdì jiěmèi.','I have no brothers or sisters.'];
  if(ME.fo||ME.mo){b[3]=ME.fo&&ME.mo?null:ME.fo?['我妈妈叫{m}。','Wǒ māma jiào {m}.','My mum is called {m}.']:['我爸爸叫{f}。','Wǒ bàba jiào {f}.','My dad is called {f}.'];if(ME.fo)b[4]=null;if(ME.mo)b[5]=null}}
 return b.filter(Boolean)}
/* play a sentence: whole recording, else part by part (recorded parts + device voice). Voice = the student's gender. */
const talkVoice=()=>ME.g=='m'?'m':ME.g=='f'?'f':VOICE;
async function talkPlay(t,tt){tt=tt??tok;if(hasRec('s',t))return auPlay('s',t,talkVoice());const P=t.match(/[^，。！？]+[，。！？]?/g)||[t],K=P.map(x=>x.replace(/[，。！？]$/,'')+'。');
 const bd=t.match(/^(我的生日是.{1,2}月)(.{1,3}号)。$/);if(bd&&hasRec('s',bd[1]+'。')&&hasRec('s',bd[2]+'。')){await auPlay('s',bd[1]+'。',talkVoice());if(tt===tok)await auPlay('s',bd[2]+'。',talkVoice());return}
 if(!K.some(k=>hasRec('s',k)))return sayEnd(t);let V=talkVoice();if(K.some(k=>hasRec('s',k)&&!((IDX.s||{})[V]||{})[k]))V='f';  // one voice for the whole sentence
 for(let n=0;n<P.length;n++){if(tt!==tok)return;await(hasRec('s',K[n])?auPlay('s',K[n],V):sayEnd(P[n]))}}
const meCount=()=>{const v=k=>ME[k]!=null&&ME[k]!=='',L=[v('nm')||v('zh'),v('g'),v('a'),v('bm')&&v('bd'),v('c'),v('ct'),v('t'),(ME.lg||[]).length>0,v('mj'),v('h1'),v('h2'),sibSet()||v('fam'),v('fn')||ME.fo,v('fj')||ME.fo,v('mn')||ME.mo,v('mk')||ME.mo,v('fd'),v('dr'),v('ds')];return [L.filter(Boolean).length,L.length]};
const meAr=mlSmall;
function meCard(small){if(!MD())return'';const [n,t]=meCount(),nm=n?meVal(0,'n'):null;
 return `<section class="panel me-card${small?' sm':''}"><span class="me-ic" aria-hidden="true">👤</span><div><b>My information <span class="zh">我的信息</span></b><small>${n?`${nm?esc(nm[0])+' · ':''}${n} of ${t} filled in. Your talks use it.`:'Fill in your name, age, country, family… once. The app puts them in your talks.'}</small>${n?'':meAr('Fill in your name, age, country, family… once. The app puts them in your talks.')}</div><button type="button" class="btn${n?' alt':''}" data-me="1">${n?'✎ Edit':'Fill in (2 min)'}</button></section>`}
/* a field of the form that also exists as a choice in step 2: the newest answer wins */
const MEMAP={nm:['0n'],zh:['0n'],zp:['0n'],a:['0a'],c:['0c','4c','9c'],co:['0c','4c','9c'],h1:['0x'],h2:['0y'],lg:['0l'],fam:['1n'],ob:['1n','1s'],os:['1n','1s'],yb:['1n','1s'],ys:['1n','1s'],fn:['1f'],mn:['1m'],fa:['1a'],ma:['1b'],fj:['1j'],fjo:['1j'],mk:['1k'],mko:['1k'],ts:['2t','2k'],fd:['4f'],dr:['4d'],ds:['4x','9x'],fr:['6w']};
function meSet(k,v){ME[k]=v;meSave();const V=prog['#ptalk'];let ch=false;(MEMAP[k]||[]).forEach(x=>{if(V&&V[x[0]]&&V[x[0]][x[1]]!=null){delete V[x[0]][x[1]];ch=true}});if(ch)save()}
let MEB=null,MEP=0;
function meOpen(back){MEB=back;const my=prog['#myTopic'];MEP=back??(my!=null&&[0,1,2,4,6,9].includes(my)?my:0);renderMeForm();window.scrollTo(0,0)}
function meLangs(){const M=MD(),C=ME.c!=null&&ME.c!==''&&ME.c!=='o'?M.C[+ME.c][4]:[],lg=ME.lg||[],top=[...new Set([...C,...lg,0,2,1])],ch=n=>`<button type="button" class="pc-op" data-ml="${n}" aria-pressed="${lg.includes(n)}"><b class="zh">${M.L[n][0]}</b><small>${M.L[n][2]}</small></button>`;
 return `<div class="pc-opts">${top.map(ch).join('')}</div><details class="me-more"><summary>More languages</summary><div class="pc-opts">${M.L.map((_,n)=>n).filter(n=>!top.includes(n)).map(ch).join('')}</div></details>`}
function meTalk(){const i=MEP,b=pcLines(i),T=[0,1,2,4,6,9],ex=new Set();b.forEach(l=>[...l[0].matchAll(/\{(\w)\}/g)].forEach(m=>{if(!pcOwn(i,m[1]))ex.add(m[1])}));
 return `<h3>Your talk now</h3><div class="pr-trans" role="group" aria-label="Topic">${T.map(n=>`<button type="button" data-mt="${n}" aria-pressed="${n==i}">${n+1} · ${esc(SB.PRES[n][2])}</button>`).join('')}</div>
 ${i==0&&XTRA.some(x=>xHas(x[0]))?`<p class="tip">Extra sentences: tap to add or remove.</p><div class="me-x">${XTRA.filter(x=>xHas(x[0])).map(x=>`<button type="button" data-mx="${x[0]}" aria-pressed="${!!xOn(x[0])}">${xOn(x[0])?'✓':'＋'} ${x[1]}</button>`).join('')}</div>`:''}
 <p class="tip pc-leg"><mark>Yellow</mark> = your words. ${ex.size?'<mark class="ex">Dotted</mark> = still an example: fill it in above, or choose it in the coach.':'No examples left ✓'}</p>
 <div class="pr-m">${b.map(l=>{const f=pcFill(i,l,true);return `<div class="pr-l"><div><span class="zh">${pcHL(f[0])}</span><span class="sp">${pcHL(f[1])}</span><small>${pcHL(f[2])}</small></div><button type="button" class="ib" data-msay="${esc(pcFill(i,l)[0])}" aria-label="Listen">▶</button></div>`}).join('')}</div>
 <div class="row" style="margin-top:12px"><button type="button" class="btn alt" data-mall="1">▶ Listen to all</button><button type="button" class="btn" data-mgo="1">Practise this talk with the coach ›</button></div>`}
function meNameHint(k){const v=k=='nm'?((ME.zh||'').trim()?null:meName(ME.nm,ME.g)):meName(ME[k],k=='mn'?'f':k=='fn'?'m':'');if(!v)return'';return isZh(v[0])?`In Chinese: <b class="zh">${esc(v[0])}</b> ${esc(v[1])}`:'No Chinese version in the app. Your talk uses the name as you typed it. You can type a Chinese name instead.'}
function renderMeForm(){const M=MD(),sel=(k,L,o={})=>`<select data-mk="${k}">${`<option value="">—</option>`}${L.map((x,n)=>`<option value="${o.v?o.v(x,n):n}"${String(ME[k]??'')===String(o.v?o.v(x,n):n)?' selected':''}>${esc(o.t?o.t(x):x[0]+' · '+x[2])}</option>`).join('')}${o.other?`<option value="o"${ME[k]==='o'?' selected':''}>Other…</option>`:''}</select>${o.other?`<input data-mk="${k}o" class="me-o" maxlength="20" value="${esc(ME[k+'o']||'')}" placeholder="Write it in Chinese" ${ME[k]==='o'?'':'hidden'}>`:''}`,
  inp=(k,a='')=>`<input data-mk="${k}" maxlength="30" autocomplete="off" value="${esc(ME[k]??'')}" ${a}>`,num=(k,a,b)=>`<input data-mk="${k}" type="number" inputmode="numeric" min="${a}" max="${b}" value="${esc(ME[k]??'')}">`,
  f=(l,z,ctl,h='')=>`<label class="me-f"><span>${l} <i class="zh">${z}</i>${meAr(l)}</span>${ctl}${h}</label>`,hint=k=>`<small class="me-h" data-mh="${k}">${meNameHint(k)}</small>`,
  N=(a,b)=>Array.from({length:b-a+1},(_,n)=>[String(a+n)]),sib=s=>f(s[3][0].toUpperCase()+s[3].slice(1)+'s',s[1],sel(s[0],N(0,6),{v:x=>x[0],t:x=>x[0]}));
 const par=(who,z,n,a,j,x)=>`<fieldset class="me-g"${ME[x]?' data-off="1"':''}><legend>${who} <span class="zh">${z}</span></legend><label class="me-chk"><input type="checkbox" data-mc="${x}"${ME[x]?' checked':''}> Do not talk about ${who=='My father'?'him':'her'} in my talk</label><div class="me-r" ${ME[x]?'hidden':''}>${f('Name','名字',inp(n,'placeholder="e.g. '+(n=='fn'?'Karim':'Fatima')+'"'),hint(n))}${f('Age','年龄',num(a,25,99))}${f('Job','工作',sel(j,M.JOB,{other:1}))}</div></fieldset>`;
 $('main').innerHTML=`<section class="pc-wrap me-form"><button type="button" class="linkbtn" data-mb="1">‹ Back</button>
 <h2>👤 My information <span class="zh">我的信息</span></h2><p class="tip">Fill in what you want, you can leave fields empty. The app writes the sentences in Chinese for you and saves as you type.${meAr('Fill in what you want, you can leave fields empty.')}</p>
 <p class="tip me-priv">🔒 Saved only on this device. It is not sent to the website or to the admin.${meAr('Saved only on this device.')}</p>
 <fieldset class="me-g"><legend>About me <span class="zh">我</span></legend><div class="me-r">
  ${f('First name','名字',inp('nm','placeholder="e.g. Oussama" autocapitalize="words"'),hint('nm'))}
  ${f('Chinese name (if you have one)','中文名字',inp('zh','lang="zh" placeholder="e.g. 王明"'))}
  ${f('Gender','性别',sel('g',[['m','男 · Male'],['f','女 · Female']],{v:x=>x[0],t:x=>x[1]}),'<small class="me-h">Also chooses a male or female voice for your talk.</small>')}
  ${f('Age','年龄',num('a',10,80))}
  <div class="me-f"><span>Birthday <i class="zh">生日</i>${meAr('Birthday')}</span><div class="me-2">${sel('bm',MON.map((m,n)=>[String(n+1),m]),{v:x=>x[0],t:x=>x[1]}).replace('<select','<select aria-label="Month"')}${sel('bd',N(1,31),{v:x=>x[0],t:x=>x[0]}).replace('<select','<select aria-label="Day"')}</div></div>
  ${f('Country','国家',sel('c',M.C,{t:x=>x[2]+' · '+x[0],other:1}))}
  ${f('City (home)','家在哪儿',inp('ct','list="me-cities" placeholder="e.g. Tangier"')+`<datalist id="me-cities">${M.CITY.map(x=>`<option value="${esc(x[2][0])}">${x[0]}</option>`).join('')}</datalist>`,'<small class="me-h" data-mh="ct"></small>')}
  ${f('Time in China','来中国多久',sel('t',TIMES))}</div></fieldset>
 <fieldset class="me-g"><legend>Languages I speak <span class="zh">语言</span></legend>${meAr('Languages I speak')}<div id="me-lang">${meLangs()}</div></fieldset>
 <fieldset class="me-g"><legend>Study and hobbies <span class="zh">学习和爱好</span></legend><div class="me-r">
  ${f('Future major','专业',sel('mj',M.MAJ,{other:1}))}${f('Hobby 1','爱好',sel('h1',meOpt(0,'x'),{other:1}))}${f('Hobby 2','爱好',sel('h2',meOpt(0,'x'),{other:1}))}
  ${f('Speaking teacher (surname)','口语老师',sel('ts',meOpt(2,'t'),{t:x=>x[0]+' · '+x[1],other:1}))}${f('A good friend (name)','好朋友',inp('fr','placeholder="e.g. David"'),hint('fr'))}</div></fieldset>
 <fieldset class="me-g"><legend>My family <span class="zh">我的家</span></legend><div class="me-r me-4">${SIBS.map(sib).join('')}${f('People in my family','几口人',sel('fam',N(2,15),{v:x=>x[0],t:x=>x[0]}),'<small class="me-h">Empty = you + parents + brothers and sisters.</small>')}</div></fieldset>
 ${par('My father','爸爸','fn','fa','fj','fo')}${par('My mother','妈妈','mn','ma','mk','mo')}
 <fieldset class="me-g"><legend>Food and drink <span class="zh">吃和喝</span></legend><div class="me-r">${f('Favourite food','最喜欢吃',sel('fd',meOpt(4,'f'),{other:1}))}${f('Favourite drink','最喜欢喝',sel('dr',meOpt(4,'d'),{other:1}))}${f('A dish I can cook','我会做',sel('ds',meOpt(4,'x'),{other:1}))}</div></fieldset>
 <section class="panel" id="me-talk">${meTalk()}</section>
 <p style="margin-top:16px"><button type="button" class="linkbtn" data-mdel="1">Delete my information from this device</button></p></section>`;
 const m=$('main'),q=s=>m.querySelector(s);
 const live=()=>{const t=q('#me-talk');if(!t)return;t.innerHTML=meTalk();bindTalk();['nm','fn','mn','fr'].forEach(k=>{const h=q(`[data-mh="${k}"]`);if(h)h.innerHTML=meNameHint(k)});const h=q('[data-mh="ct"]'),v=meCity();if(h)h.innerHTML=v?(isZh(v[0])?`In Chinese: <b class="zh">${esc(v[0])}</b> ${esc(v[1])}`:'Not in the list. You can write it in Chinese.'):''};
 const bindTalk=()=>{m.querySelectorAll('[data-mt]').forEach(b=>b.onclick=()=>{++tok;MEP=+b.dataset.mt;live()});m.querySelectorAll('[data-mx]').forEach(b=>b.onclick=()=>{const k=b.dataset.mx;ME.x=Object.assign({},ME.x,{[k]:xOn(k)?0:1});meSave();live()});
  m.querySelectorAll('[data-msay]').forEach(b=>b.onclick=()=>{++tok;talkPlay(b.dataset.msay)});
  q('[data-mall]').onclick=()=>{const tt=++tok;(async()=>{for(const l of pcLines(MEP)){if(tt!==tok)return;await talkPlay(pcFill(MEP,l)[0],tt);await wait(250)}})()};
  q('[data-mgo]').onclick=()=>{++tok;PC={i:MEP,s:2,k:0};renderCoach();window.scrollTo(0,0)}};
 const langs=()=>{const el=q('#me-lang');el.innerHTML=meLangs();el.querySelectorAll('[data-ml]').forEach(b=>b.onclick=()=>{const n=+b.dataset.ml,L=(ME.lg||[]).slice(),j=L.indexOf(n);j<0?L.push(n):L.splice(j,1);meSet('lg',L);const op=el.querySelector('details').open;langs();el.querySelector('details').open=op;live()})};
 m.querySelectorAll('[data-mk]').forEach(e=>{const k=e.dataset.mk;e.addEventListener(e.tagName=='SELECT'?'change':'input',()=>{let v=e.value;if(e.type=='number'){v=v===''?'':Math.max(0,Math.min(99,Math.round(+v)||0))}
   meSet(k,v);if(e.tagName=='SELECT'){const o=e.parentNode.querySelector(`[data-mk="${k}o"]`);if(o){o.hidden=v!=='o';if(v==='o')o.focus()}}if(k=='c')langs();live()})});
 m.querySelectorAll('[data-mc]').forEach(e=>e.onchange=()=>{meSet(e.dataset.mc,e.checked);const g=e.closest('fieldset');g.toggleAttribute('data-off',e.checked);g.querySelector('.me-r').hidden=e.checked;live()});
 q('[data-mb]').onclick=()=>{++tok;if(MEB!=null){PC={i:MEB,s:2,k:0};renderCoach()}else{PC=null;renderMockS()}window.scrollTo(0,0)};
 q('[data-mdel]').onclick=()=>{if(!confirm('Delete your information from this device?'))return;ME={};try{localStorage.removeItem('cpa-me')}catch(e){}renderMeForm();window.scrollTo(0,0)};
 langs();live()}
const PSTEPS=[null,{z:'听',n:'Listen & repeat',d:'Hear each sentence of the model talk and say it after the voice.'},{z:'编',n:'Build my talk',d:'Tap choices to turn the model into YOUR talk — your name, family, food, city…'},
 {z:'记',n:'Memorize',d:'Read your talk aloud while the text slowly disappears.'},{z:'说',n:'Say it all',d:'Say your whole talk with only the 5 questions in front of you.'},{z:'考',n:'Exam practice',d:'Like the real exam: 60 s to prepare, then talk. Scored 0–6.'}];
const pcStrip=t=>String(t).replace(/[\s，。？！、：；“”‘’,.?!:;"'（）()…—]/g,'');
function pcData(i){const P=prog['#pc']||{};return P[i]||(P[i]={st:[0,0,0,0,0,0],ln:{},reads:0,say:0})}
function pcSave(i,d){const P=prog['#pc']||{};P[i]=d;prog['#pc']=P;save()}
function pcDone(i,n){const d=pcData(i);if(n==5)return (prog['#pres']||{})[i]>=4;return !!d.st[n]}
function pcStars(i){let n=0,h='';for(let k=1;k<=5;k++){const ok=pcDone(i,k);n+=ok?1:0;h+=`<span class="${ok?'on':''}">★</span>`}return {n,html:h}}
function pcNext(i){for(let k=1;k<=5;k++)if(!pcDone(i,k))return k;return 4}
function pcStar(i,n){const d=pcData(i);if(!d.st[n]){d.st[n]=1;pcSave(i,d);pcToast(`★ Step ${n} done — ${PSTEPS[n].n}!`)}else pcSave(i,d)}
function pcToast(t){let el=document.getElementById('pc-toast');if(!el){el=document.createElement('div');el.id='pc-toast';el.setAttribute('role','status');document.body.appendChild(el)}el.textContent=t;el.className='show';clearTimeout(el._t);el._t=setTimeout(()=>el.className='',2600)}
function pcSlots(i){const b=(SB.PRES[i][5]||{}).b||[],S={};b.forEach(l=>Object.entries(l[3]||{}).forEach(([k,v])=>{if(!S[k])S[k]=v}));return S}
function pcVals(i){const V=prog['#ptalk']||{};return V[i]||{}}
// value of one gap: the student's choice in step 2, else My information, else the example (first option)
function pcVal(i,k){const S=pcSlots(i),v=pcVals(i)[k];if(v&&typeof v=='object')return [v.z,v.p||'',v.p||v.z];if(v==null){const m=meVal(i,k);if(m)return m;
  const o=PAIR[i+k];if(o){const a=pcVal(i,o)[0];if(a==((S[k]||[])[0]||[])[0])return S[k][1]||S[k][0]}}return (S[k]||[])[+v||0]||['','','']}
const PAIR={'0y':'x','4e':'d','5b':'a'};  // two gaps that must not be the same
const pcOwn=(i,k)=>pcVals(i)[k]!=null||!!meVal(i,k);
function pcFill(i,line,hl){const f=(t,j)=>t.replace(/\{(\w)\}/g,(m,k)=>{const v=pcVal(i,k)[j];return hl?`${pcOwn(i,k)?'\u0001':'\u0003'}${v}\u0002`:v});return [f(line[0],0),f(line[1],1),f(line[2],2)]}
function myTalk(i,onlyIfBuilt){const b=pcLines(i);if(!b.length)return null;if(onlyIfBuilt&&!pcData(i).st[2])return null;return b.map(l=>pcFill(i,l))}
const pcHL=t=>esc(t).replace(/\u0003/g,'<mark class="ex">').replace(/\u0001/g,'<mark>').replace(/\u0002/g,'</mark>');
function pcPlan(){const n=daysTo(SOPT_INFO.pre.d);if(n==null||n<0)return'';
 const rows=n>=8?[['Day 1','①听 Listen & repeat + ②编 Build my talk'],['Days 2–4','③记 Memorize — 10 min, twice a day'],['Days 5–7','④说 Say it all — 3 times a day'],['Last days','⑤考 Exam practice — morning and evening']]:
  n>=3?[['Today','①听 + ②编 — build your talk'],['Next day','③记 Memorize'],['Then','④说 Say it all, 3 times a day'],['Last day','⑤考 Exam practice twice']]:[['Today','②编 Build → ③记 Memorize → ④说 Say it all'],['Tomorrow','⑤考 Exam practice twice, then rest']];
 const my=prog['#myTopic'];
 return `<section class="panel pc-plan"><div class="pc-plan-h"><span class="pc-big">${n}</span><div><b>${n==1?'day':'days'} to your presentation</b><small>10 minutes a day is enough if you follow the 5 steps.</small></div></div>
 <ol class="pc-days">${rows.map(r=>`<li><b>${r[0]}</b><span>${r[1]}</span></li>`).join('')}</ol>
 ${my!=null&&SB.PRES[my]?`<button class="btn" data-coach="${my}">▶ Continue my topic: <span class="zh">${esc(SB.PRES[my][0])}</span> ${pcStars(my).html}</button>`:'<p class="tip">Open a topic below and tap <b>📌 This is my topic</b>, so the app remembers it.</p>'}</section>`}
function renderCoach(){const i=PC.i,T=SB.PRES[i],X=T[5]||{},st=PC.s,A=mlSmall;
 let body='';
 if(st==1){const L=T[4],k=Math.min(PC.k,L.length-1),x=L[k],best=pcData(i).ln[k];
  body=`<div class="pc-dots">${L.map((_,j)=>`<button type="button" class="${j==k?'cur':''} ${pcData(i).ln[j]!=null?'done':''}" data-ck="${j}" aria-label="Sentence ${j+1}"></button>`).join('')}</div>
  <div class="pc-card"><p class="eyebrow">Sentence ${k+1} of ${L.length}</p><div class="zh pc-zh" id="pc-zh">${esc(x[0])}</div><div class="sp">${esc(x[1])}</div><small>${esc(x[2])}</small>${A(x[2])}
  <div class="row pc-btns"><button type="button" class="btn alt" data-pa="play">▶ Listen</button><button type="button" class="btn alt" data-pa="slow">🐢 Slow</button>
  ${DICT?`<button type="button" class="btn rb" id="pc-rec">🎙 Repeat</button>`:`<button type="button" class="btn" data-pa="self">✓ I said it</button>`}</div>
  <div class="zh pc-heard" id="pc-heard"></div><div id="pc-res">${best!=null?`<p class="tip">Best: <b>${best}%</b></p>`:''}</div>
  <p class="tip">Tip: listen once, then say it <b>with</b> the voice (shadowing), then alone.</p></div>
  <div class="row pc-nav"><button type="button" class="btn alt" data-pk="${k-1}" ${k?'':'disabled'}>‹ Back</button>${k<L.length-1?`<button type="button" class="btn" data-pk="${k+1}">Next sentence ›</button>`:`<button type="button" class="btn" data-pfin="1">Done — go to step 2 ›</button>`}</div>`}
 if(st==2){const b=pcLines(i),seen={},ex=new Set();b.forEach(l=>[...l[0].matchAll(/\{(\w)\}/g)].forEach(m=>{if(!pcOwn(i,m[1]))ex.add(m[1])}));
  body=`${meCard(true)}<p class="tip pc-leg"><mark>Yellow</mark> = your words. <mark class="ex">Dotted</mark> = still an example${ex.size?` (<b>${ex.size}</b> left)`:' (none left ✓)'}. Tap your answer, or <b>✎ My own</b> to type it in Chinese.</p>
  <div class="pc-build">${b.map((l,j)=>{const f=pcFill(i,l,true),ks=[...new Set([...l[0].matchAll(/\{(\w)\}/g)].map(m=>m[1]))].filter(k=>!seen[k]&&(seen[k]=1)&&pcSlots(i)[k]);
   return `<div class="pc-bl"><div class="pc-bs"><span class="pc-n">${j+1}</span><div><div class="zh pc-zh2">${pcHL(f[0])}</div><div class="sp">${pcHL(f[1])}</div><small>${pcHL(f[2])}</small></div><button type="button" class="ib" data-psay="${esc(pcFill(i,l)[0])}" aria-label="Listen">▶</button></div>
   ${ks.map(k=>{const S=pcSlots(i)[k],v=pcVals(i)[k],cust=v&&typeof v=='object',mv=meVal(i,k);return `<div class="pc-opts" role="group">${mv?`<button type="button" class="pc-op" data-sme="${k}" aria-pressed="${v==null}"><b class="zh">👤 ${esc(mv[0])}</b><small>${esc(mv[2])}</small></button>`:''}${S.filter(o=>!mv||o[0]!=mv[0]).map(o=>[o,S.indexOf(o)]).map(([o,n])=>`<button type="button" class="pc-op" data-sk="${k}" data-sv="${n}" aria-pressed="${v!=null&&!cust&&+v==n}"><b class="zh">${esc(o[0])}</b><small>${esc(o[2])}</small></button>`).join('')}<button type="button" class="pc-op own" data-own="${k}" aria-pressed="${!!cust}">✎ My own</button>
    <div class="pc-ownf" id="pc-own-${k}" ${cust?'':'hidden'}><input class="zh" id="pc-oz-${k}" placeholder="中文 (Chinese)" value="${cust?esc(v.z):''}" lang="zh"><input id="pc-op-${k}" placeholder="pinyin (optional)" value="${cust?esc(v.p||''):''}"><button type="button" class="btn sm" data-ownok="${k}">OK</button></div></div>`}).join('')}</div>`}).join('')}</div>
  <div class="row pc-nav"><button type="button" class="btn alt" data-pall2="1">▶ Listen to my whole talk</button><button type="button" class="btn" data-pfin="2">Save my talk — go to step 3 ›</button></div>`}
 if(st==3){const L=myTalk(i)||T[4],lv=PC.lv||1,d=pcData(i),cues=X.ol||[];
  const hint=t=>{let c=0;return [...t].map(ch=>/[\u4e00-\u9fff]/.test(ch)?(c++<2?ch:'＿'):(c=0,ch)).join('')};
  body=`<div class="pc-lv" role="group" aria-label="How much text">${['Full text','No pinyin','Hints only','Questions only'].map((n,j)=>`<button type="button" data-lv="${j+1}" aria-pressed="${lv==j+1}">${j+1} · ${n}</button>`).join('')}</div>
  <p class="tip">Read aloud from level 1 to level 4. Stuck? Tap a line to see it for 3 seconds.</p>
  ${lv<4?`<div class="pc-mem">${L.map((x,j)=>`<button type="button" class="pc-ml" data-rv="${j}"><span class="zh">${esc(lv>=3?hint(x[0]):x[0])}</span>${lv==1?`<span class="sp">${esc(x[1])}</span>`:''}</button>`).join('')}</div>`
   :`<ol class="pc-cues">${cues.map(o=>`<li class="zh">${esc(o[0])}</li>`).join('')}</ol><p class="tip">Start with 大家好！ — answer each question with 1–2 sentences — finish with 谢谢大家！</p>`}
  <div class="pc-count"><button type="button" class="btn" data-read="1">✓ I said it aloud (${d.reads||0})</button><small>Goal: 3 times at level 3 or 4</small></div>
  <div class="row pc-nav"><button type="button" class="btn alt" data-pall2="1">▶ Listen to my talk</button><button type="button" class="btn ${pcDone(i,3)?'':'alt'}" data-go4="1">Go to step 4 ›</button></div>`}
 if(st==4){const L=myTalk(i)||T[4],d=pcData(i),cues=X.ol||[],canRec=navigator.mediaDevices&&window.MediaRecorder;
  body=`<ol class="pc-cues">${cues.map(o=>`<li><span class="zh">${esc(o[0])}</span><small>${esc(o[2])}</small></li>`).join('')}</ol>
  <div class="pc-say"><div class="pc-clock" id="pc-clock" style="--p:0"><b id="pc-sec">0:00</b><small>aim 1:00–2:00</small></div>
  <div>${DICT?`<button type="button" class="btn rb big" id="pc-rec4">🎙 Start my talk</button>`:canRec?`<button type="button" class="btn rb big" id="pc-rec4b">🎙 Record my talk</button>`:`<button type="button" class="btn big" id="pc-t4">⏱ Start the clock</button>`}
  <p class="tip">${d.say?`Best: <b>${d.say}%</b> · `:''}Say the whole talk without looking at the text. Don't stop — if you forget, say something simpler.</p></div></div>
  <div class="zh pc-heard" id="pc-heard"></div><div id="pc-res"></div>
  <div class="row pc-nav"><button type="button" class="btn alt" data-ps="3">‹ Memorize more</button><button type="button" class="btn ${pcDone(i,4)?'':'alt'}" data-ps="5">Go to step 5 ›</button></div>`}
 if(st==5){const best=(prog['#pres']||{})[i];
  body=`<div class="pc-card"><p>${esc(PSTEPS[5].d)}</p><ul class="pr-ol"><li>Score: length 0–2, words from your lessons 0–2, covering your talk 0–2.</li><li>Goal: <b>4/6 or more</b> — then this star is yours.</li><li>Do it once in the morning and once in the evening in the last days.</li></ul>
  ${best!=null?`<p>Your best: <b>${best}/6</b></p>`:''}<div class="row"><button type="button" class="btn big" data-tp5="1">🎙 Start exam practice</button></div></div>
  <div class="row pc-nav"><button type="button" class="btn alt" data-ps="4">‹ Say it all again</button></div>`}
 $('main').innerHTML=`<section class="pc-wrap"><button type="button" class="linkbtn" data-pback="1">‹ All topics</button>
 <div class="pc-head"><span class="tn">${i+1}</span><div><h2 class="zh">${esc(T[0])}</h2><p>${esc(T[2])}${A(T[2])}</p></div><span class="pr-stars">${pcStars(i).html}</span></div>
 <div class="pc-steps" role="tablist">${[1,2,3,4,5].map(n=>`<button type="button" role="tab" data-ps="${n}" aria-selected="${n==st}" class="${pcDone(i,n)?'ok':''}"><b class="zh">${PSTEPS[n].z}</b><span>${n} · ${PSTEPS[n].n}</span></button>`).join('')}</div>
 <p class="pc-sd"><b>Step ${st}: ${PSTEPS[st].n}.</b> ${esc(PSTEPS[st].d)}</p>${body}</section>`;
 pcBind()}
function pcBind(){const m=$('main'),i=PC.i,T=SB.PRES[i],q=s=>m.querySelector(s);
 const rr=()=>{const y=window.scrollY;renderCoach();window.scrollTo(0,y)};
 const playAll=()=>{const L=myTalk(i)||T[4];(async()=>{const tt=++tok;for(const x of L){if(tt!==tok)return;await talkPlay(x[0],tt);await wait(250)}})()};
 m.querySelectorAll('[data-pback]').forEach(b=>b.onclick=()=>{++tok;PC=null;renderMockS();window.scrollTo(0,0)});
 m.querySelectorAll('[data-ps]').forEach(b=>b.onclick=()=>{++tok;PC.s=+b.dataset.ps;PC.k=0;renderCoach();window.scrollTo(0,0)});
 m.querySelectorAll('[data-psay]').forEach(b=>b.onclick=()=>{++tok;talkPlay(b.dataset.psay)});
 m.querySelectorAll('[data-me]').forEach(b=>b.onclick=()=>{++tok;meOpen(i)});
 m.querySelectorAll('[data-pall2]').forEach(b=>b.onclick=playAll);
 if(PC.s==1){const L=T[4],k=Math.min(PC.k,L.length-1),x=L[k],d=pcData(i);
  const res=(sc,html)=>{d.ln[k]=Math.max(d.ln[k]||0,sc);pcSave(i,d);m.querySelector('#pc-res').innerHTML=html;m.querySelectorAll('.pc-dots button')[k].classList.add('done')};
  m.querySelectorAll('[data-pa]').forEach(b=>b.onclick=()=>{const a=b.dataset.pa;if(a=='play'||a=='slow'){++tok;auPlay('s',x[0],VOICE,a=='slow')}if(a=='self')res(70,'<p class="tip">Good! Say it twice more, then go to the next sentence.</p>')});
  const rb=q('#pc-rec');if(rb)rb.onclick=()=>recBtn(rb,q('#pc-heard'),(t,r)=>{if(t==null){q('#pc-res').innerHTML=`<p class="tip">${esc(micNote(r)||'Could not listen. Try again.')}</p>`;return}
   const R=spkScore(pcStrip(x[0]),t),col=R.s>=85?'ok':R.s>=50?'mid':'low';q('#pc-zh').innerHTML=R.ok?markHTML(x[0],R.ok):esc(x[0]);
   res(R.s,`<div class="pc-sc ${col}"><b>${R.s}%</b> <span>${esc(R.m)}</span></div>`)},20);
  m.querySelectorAll('[data-ck],[data-pk]').forEach(b=>b.onclick=()=>{++tok;PC.k=+(b.dataset.ck??b.dataset.pk);renderCoach()});
  const f=q('[data-pfin="1"]');if(f)f.onclick=()=>{pcStar(i,1);PC.s=2;PC.k=0;renderCoach();window.scrollTo(0,0)}}
 if(PC.s==2){const set=(k,v)=>{const V=prog['#ptalk']||{};V[i]=Object.assign({},V[i]||{},{[k]:v});prog['#ptalk']=V;save();rr()};
  m.querySelectorAll('[data-sk]').forEach(b=>b.onclick=()=>set(b.dataset.sk,+b.dataset.sv));
  m.querySelectorAll('[data-sme]').forEach(b=>b.onclick=()=>{const V=prog['#ptalk']||{};if(V[i])delete V[i][b.dataset.sme];prog['#ptalk']=V;save();rr()});
  m.querySelectorAll('[data-own]').forEach(b=>b.onclick=()=>{const f=q('#pc-own-'+b.dataset.own);f.hidden=false;f.querySelector('input').focus()});
  m.querySelectorAll('[data-ownok]').forEach(b=>b.onclick=()=>{const k=b.dataset.ownok,z=q('#pc-oz-'+k).value.trim(),p=q('#pc-op-'+k).value.trim();if(!z){q('#pc-oz-'+k).focus();return}set(k,{z,p})});
  const f=q('[data-pfin="2"]');if(f)f.onclick=()=>{pcStar(i,2);PC.s=3;PC.lv=1;renderCoach();window.scrollTo(0,0)}}
 if(PC.s==3){m.querySelectorAll('[data-lv]').forEach(b=>b.onclick=()=>{PC.lv=+b.dataset.lv;rr()});
  const L=myTalk(i)||T[4];
  m.querySelectorAll('[data-rv]').forEach(b=>b.onclick=()=>{const x=L[+b.dataset.rv];const old=b.innerHTML;b.innerHTML=`<span class="zh">${esc(x[0])}</span><span class="sp">${esc(x[1])}</span>`;b.classList.add('rv');setTimeout(()=>{b.innerHTML=old;b.classList.remove('rv')},3000)});
  q('[data-read]').onclick=()=>{const d=pcData(i);d.reads=(d.reads||0)+1;if((PC.lv||1)>=3)d.hard=(d.hard||0)+1;pcSave(i,d);if((d.hard||0)>=3)pcStar(i,3);else pcToast(`${d.reads} × — ${(PC.lv||1)<3?'now try level 3':'keep going!'}`);rr()};
  q('[data-go4]').onclick=()=>{PC.s=4;renderCoach();window.scrollTo(0,0)}}
 if(PC.s==4){const L=myTalk(i)||T[4],all=L.map(x=>x[0]).join(''),d=pcData(i);let t0=0,iv=0;
  const clock=on=>{clearInterval(iv);if(on){t0=Date.now();iv=setInterval(()=>{const s=Math.round((Date.now()-t0)/1000);const c=q('#pc-clock');if(!c){clearInterval(iv);return}q('#pc-sec').textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0');c.style.setProperty('--p',Math.min(100,s/1.2));c.classList.toggle('good',s>=60&&s<=150);c.classList.toggle('long',s>150)},250)}return Math.round((Date.now()-t0)/1000)};
  const tnote=s=>s<45?'A bit short — add 1–2 sentences for each question.':s<=150?'Good length!':'A bit long — the exam gives about 2½ minutes.';
  const rb=q('#pc-rec4');if(rb)rb.onclick=()=>{if(!(DICT&&DICT.active()))clock(true);recBtn(rb,q('#pc-heard'),(t,r)=>{const sec=clock(false);if(t==null){q('#pc-res').innerHTML=`<p class="tip">${esc(micNote(r)||'Could not listen. Try again.')}</p>`;return}
   const R=spkScore(pcStrip(all),t),sc=Math.round(R.s*0.8+(sec>=45&&sec<=150?20:sec>=30?10:0));d.say=Math.max(d.say||0,sc);pcSave(i,d);if(sc>=60)pcStar(i,4);
   q('#pc-res').innerHTML=`<div class="pc-sc ${sc>=75?'ok':sc>=50?'mid':'low'}"><b>${sc}%</b><span>${esc(tnote(sec))} ${R.s>=70?'You said most of your talk.':'Some parts were missing or unclear — see the red characters.'}</span></div><div class="zh pc-markt">${R.ok?markHTML(all,R.ok):esc(all)}</div><p class="tip">Green = I heard it · red = missing or unclear.</p>`},150)};
  const rb2=q('#pc-rec4b');let REC=null;if(rb2)rb2.onclick=async()=>{if(REC&&REC.state=='recording'){REC.stop();return}
   try{const stm=await navigator.mediaDevices.getUserMedia({audio:true}),ch=[];REC=new MediaRecorder(stm);REC.ondataavailable=e=>ch.push(e.data);
    REC.onstop=()=>{const sec=clock(false);stm.getTracks().forEach(t=>t.stop());rb2.textContent='🎙 Record again';rb2.classList.remove('rec');const u=URL.createObjectURL(new Blob(ch,{type:REC.mimeType||'audio/webm'}));
     q('#pc-res').innerHTML=`<p><b>${Math.floor(sec/60)}:${String(sec%60).padStart(2,'0')}</b> — ${esc(tnote(sec))}</p><div class="row"><button type="button" class="btn sm alt" id="pc-me">▶ My voice</button><button type="button" class="btn sm alt" data-pall2="1">▶ Model</button></div>
     <p>Check yourself:</p><div class="pc-chk">${['I answered all 5 questions','I spoke for 1 minute or more','I did not stop for long','My tones sounded like the model'].map((c,j)=>`<label><input type="checkbox" data-chk="${j}"> ${c}</label>`).join('')}</div>`;
     q('#pc-me').onclick=()=>{try{AU.el.pause()}catch(x){}new Audio(u).play().catch(()=>{})};q('#pc-res [data-pall2]').onclick=playAll;
     m.querySelectorAll('[data-chk]').forEach(c=>c.onchange=()=>{const n=m.querySelectorAll('[data-chk]:checked').length;if(n>=3){d.say=Math.max(d.say||0,n*25);pcSave(i,d);pcStar(i,4)}})};
    REC.start();clock(true);rb2.textContent='■ Stop';rb2.classList.add('rec');setTimeout(()=>{if(REC&&REC.state=='recording')REC.stop()},180000)}catch(e){q('#pc-res').innerHTML='<p class="tip">The microphone is not allowed. Use ⏱ and say it aloud.</p>'}};
  const tb=q('#pc-t4');if(tb)tb.onclick=()=>{if(tb.dataset.on){const sec=clock(false);delete tb.dataset.on;tb.textContent='⏱ Start again';q('#pc-res').innerHTML=`<p>${esc(tnote(sec))}</p>`;if(sec>=45){pcStar(i,4)}}else{tb.dataset.on=1;tb.textContent='■ Stop';clock(true)}}}
 if(PC.s==5){const b=q('[data-tp5]');if(b)b.onclick=()=>startSM(9,false,i)}}

/* ================= WeChat group: floating button above the notebook + a one-time welcome card =================
   Turned on by the file wechat/group.json: {"qr":"wechat/group.png","link":"","until":"YYYY-MM-DD","name":"…"}.
   No file (or past "until") = the feature stays hidden. Group QR codes from WeChat expire after 7 days: replace the image and "until". */
var WX=null;
function wxState(){try{return JSON.parse(localStorage.getItem('w15-wx')||'{}')}catch(e){return {}}}
function wxSet(o){try{localStorage.setItem('w15-wx',JSON.stringify(Object.assign(wxState(),o)))}catch(e){}}
const inWeChat=/MicroMessenger/i.test(navigator.userAgent||'');
function wxOpen(auto){if(!WX)return;const st=wxState();
 xsOpen('wx',`${xsHead('💬','Join our WeChat group')}
 <div class="wx-body"><p>${auto?'Welcome! ':''}Join the class group for <b>${esc(WX.name||'My-Laoshi / 中文 Exam prep')}</b>: news about the app, exam tips, and help from classmates.</p>
 <img class="wx-qr" src="${esc(WX.qr)}" alt="QR code of the WeChat group" width="240" height="240">
 <ol class="wx-how">${inWeChat?'<li><b>Press and hold</b> the QR code → <span class="zh">识别图中二维码</span> (Identify QR code) → <b>Join</b>.</li>':'<li>Open <b>WeChat → ＋ → Scan</b> and scan this code (or show it on another phone).</li><li>On this phone: take a screenshot, then WeChat → Scan → <b>Album</b> (picture icon) → choose the screenshot.</li>'}</ol>
 <div class="row wx-btns"><a class="btn alt" href="${esc(WX.qr)}" download="wechat-group-qr.png" data-wx="save">Save the QR image</a></div>
 ${WX.until?`<p class="tip">This QR code works until ${esc(new Date(WX.until+'T23:59:00').toLocaleDateString(undefined,{day:'numeric',month:'long'}))}.</p>`:''}
 <div class="row wx-end"><button type="button" class="btn" data-wx="joined">${st.j?'✓ I am in the group':'✓ I joined the group'}</button><button type="button" class="btn alt" data-xs="close">${auto?'Later':'Close'}</button></div></div>`,
 e=>{const b=e.target.closest('[data-wx]');if(!b)return;const a=b.dataset.wx;
  if(a=='joined'){wxSet({j:Date.now()});try{window.__trk&&window.__trk('wechat')}catch(x){}xsClose();wxFab();if(typeof pcToast=='function')pcToast('Thank you — see you in the group! 👋')}})}
function wxFab(){let f=$('wxfab');if(!WX){if(f)f.hidden=true;return}
 if(!f){f=document.createElement('button');f.id='wxfab';f.type='button';f.setAttribute('aria-label','WeChat group — QR code');f.title='WeChat group';f.innerHTML='<svg viewBox="0 0 32 32" width="34" height="34" aria-hidden="true"><path d="M5 7.5A4.5 4.5 0 0 1 9.5 3h13A4.5 4.5 0 0 1 27 7.5v9a4.5 4.5 0 0 1-4.5 4.5H15l-5.6 4.6c-.7.6-1.7.1-1.7-.8V21h0A3.7 3.7 0 0 1 5 17.3z" fill="#fff"/><circle cx="12.4" cy="10.3" r="2.3" fill="#07a650"/><path d="M8.3 17.2c.4-2.3 2.1-3.7 4.1-3.7s3.7 1.4 4.1 3.7" stroke="#07a650" stroke-width="2.2" fill="none" stroke-linecap="round"/><circle cx="20" cy="9.6" r="2" fill="#07a650" opacity=".75"/><path d="M17.6 13.9c.7-.6 1.5-.9 2.4-.9 1.8 0 3.3 1.3 3.6 3.4" stroke="#07a650" stroke-width="2" fill="none" stroke-linecap="round" opacity=".75"/></svg><i class="wx-dot" aria-hidden="true"></i>';f.onclick=()=>wxOpen(false);document.body.appendChild(f)}
 f.hidden=false;f.classList.toggle('done',!!wxState().j)}
(async()=>{try{const c=await fetch('wechat/group.json',{cache:'no-store'}).then(r=>r.ok?r.json():null);
  if(!c||!c.qr)return;if(c.until&&new Date()>new Date(c.until+'T23:59:59'))return;WX=c;wxFab();
  const st=wxState(),today=new Date().toDateString();
  /* the welcome card: until the student says they joined — at most once a day, 3 times in total */
  if(!st.j&&(st.n||0)<3&&st.d!==today){const tryShow=()=>{const g=document.querySelector('.gate-page');if((g&&g.getClientRects().length)||($('xs')&&!$('xs').hidden)){setTimeout(tryShow,3000);return}
   const s2=wxState();if(s2.j||s2.d===today)return;wxSet({n:(s2.n||0)+1,d:today});wxOpen(true)};setTimeout(tryShow,1800)}}catch(e){}})();

/* ================= Reminders: a card once a day (exams in 4 days or less), phone calendar file, emails (website only) ================= */
const ONWEB=/^http/.test(location.protocol)&&!/claude|claudeusercontent/.test(location.hostname);
const icsLink=()=>ONWEB?`<a class="btn sm alt" href="exams.ics" download="exams.ics">📅 Add the exams to my phone calendar</a>`:'';
function remOpen(){const E=calEvents().map(v=>({...v,n0:daysTo(v.d)})).filter(v=>v.n0>=0);if(!E.length)return false;
 const near=E.filter(v=>v.n0<=4),L=near.length?near:E.slice(0,1),x=L[0],w=n=>n==0?'today':n==1?'tomorrow':'in '+n+' days',first=E.find(v=>!v.only);
 xsOpen('rem',`${xsHead('🔔',x.n0<=1?`${esc(x.e)} exam ${w(x.n0)}`:'Your exams are close')}
 <div class="rem-l">${L.map(v=>`<div class="rem-i${v.n0<=1?' hot':''}"><i class="dot ev${v.k}"></i><div><b>${esc(v.e)}</b> <span class="zh">${v.n}</span><small>${v.d.toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long'})}</small></div><strong>${w(v.n0)}</strong></div>`).join('')}</div>
 <p>${first?'Your plan is ready for today. It starts from now and puts the most important steps first.':'Look at your class notes today.'}</p>
 <div class="row">${first?`<button type="button" class="btn" data-rem="${first.k}">Open today’s ${esc(SUBJ_INFO[first.k].e)} plan</button>`:''}<button type="button" class="btn alt" data-xs="close">Later</button></div>${ONWEB?`<p class="rem-cal">${icsLink()}</p>`:''}`,
 e=>{const b=e.target.closest('[data-rem]');if(b){xsClose();setView('plan');if(b.dataset.rem==SUBJ)render();else setSubj(b.dataset.rem)}});return true}
(()=>{if(LAOSHI)return;let last='';try{last=localStorage.getItem('w15-rem')||''}catch(e){}if(last===dayKey())return;
 const go=()=>{if(document.documentElement.classList.contains('gated')||($('xs')&&!$('xs').hidden)||document.hidden){setTimeout(go,2500);return}if(remOpen())try{localStorage.setItem('w15-rem',dayKey())}catch(e){}};setTimeout(go,1500)})();
/* Dashboard → Reminders */
async function meMail(){const el=$('me-mail');if(!el)return;const M=window.__mail;let s=null;if(M&&M.on)try{s=await M.state()}catch(e){}if(!el.isConnected)return;
 const cal=`<h4>Phone calendar</h4><p class="tip">Your phone reminds you 4 days and 1 day before each exam, even when the app is closed. In WeChat, first open the app in your browser (··· → Open in browser).</p>${icsLink()}`;
 el.innerHTML=`<h3>Reminders</h3>${s&&s.ready?`<form class="me-mf"><label>Email for reminders<input type="email" name="email" value="${esc(s.email||'')}" autocomplete="email" autocapitalize="off" spellcheck="false" placeholder="name@gmail.com or name@outlook.com"></label><button class="btn sm">Save</button></form>
 <label class="me-chk"><input type="checkbox"${s.off?'':' checked'}> Send me exam and study reminders by email</label><p class="tip" role="status"></p>`:''}${ONWEB?cal:''}`;
 el.hidden=!ONWEB;const f=el.querySelector('form'),st=el.querySelector('[role=status]'),say2=t=>{if(st)st.textContent=t};
 if(f)f.onsubmit=async e=>{e.preventDefault();say2('Saving…');const r=await M.set(f.email.value).catch(()=>({error:'No connection. Try again.'}));say2(r.ok?'Saved ✓':r.error||'Could not save. Try again.')};
 const k=el.querySelector('.me-chk input');if(k)k.onchange=async()=>{const r=await M.off(!k.checked).catch(()=>({}));if(!r.ok){k.checked=!k.checked;say2('Could not save. Try again.')}else say2(k.checked?'Reminders are on ✓':'Reminders are off')}}

/* ================= Brand icons: browser tab, phone home screen ================= */
(function(){try{const h=document.head,add=(rel,href,x)=>{const l=document.createElement('link');l.rel=rel;l.href=href;if(x)Object.assign(l,x);h.appendChild(l)};
 h.querySelectorAll('link[rel~="icon"],link[rel="apple-touch-icon"]').forEach(l=>l.remove());
 add('icon','data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAAUCElEQVR42qWbeZBlVX3HP79z733r9DLd0z0Ns/QwwzpQVBGjlVTiCoOyRFNiQxwVLQKSUuMSA8YlhRsoi8HExFiRQtEYRUrFKkIiEJZEJcGQEJBhn4Fhhu7pnu5ZennbPeeXP9597917333dPeWrmpme1++ed85v/f6+v98RUq8fTkx4F99xhwXYc80NY5Wf/vjCxsHZHbbe2K6iw07xADCAI+MlgEL77+Y7K75i62U9pyuu03xKRKyozHq5YFdu7eC97u0Td53xuaun0mcja286MeHJHXfYfbt2DS/+6VVXVXfvfq9fqY6JKg3AJnannZ+7tpp1EOk8l/wYiKCqK8poJYFoUwAYIAAwQlgoTBW2br2t/LUbb9y4ffusMuEJHSG013jg9a/33/jQQ+GzV39yh73n/luCA9ObjzZCGiJORDTauiQfbGlakrrX+Pain6W31qKdA4oqSPSMLiOA7LUERBBQUFVEAudMvx9QHxvd65+34/KTv/SFe1tnba/Z0vyzH/7YzvCe+79bO3DQ1H0vRMRrbj1llKrZm5OUZpdVZWtZjekzJjiJ5BhptSWctDBaolIk8V7rOW0+aPPW+cHIOmfOeeN7Tvu7m/+pdWZp+cXzn/j0m2p33nVfZXpGbS6noup1NKQZek9KXjKMvrkpXYX/Zhh2x5wS3ytpSWt3zGjbpbSCCyBivUZDCqMjkn/bBeeceP219/9wYsKTa8B87KXHB/a+9fIn7Uv7jmvkcxZVL3nw5CY16dUZapeVD7iiEDrHSuq34y5pL+p8mphS2lIDEZtrNDzZuHFy/B+/efrNZ555xHtI0Hc9tvuzpRdffsuCIRTFTx4obZ5NrSZFILE/3bpIvh/fakockrVmPIxmuErqfxIdXLIVYUKRcKBSHZh95FEu2fvCvfLstdeOHPmH7z7tLS6uDY2AInGjlWMw4NXovBWpM60r9b5mhBXJtEB6uk3694po4BxuTflQ/xXvOdW7bGb+Xfkj8xdXUBUwxMxNVp/FV5W6oiAdd+bU4TK0KnH76sQbyXQWusy/y35FxAlatK60uGfvc8YemjsXVKOTt6Wbma66fCpbPpr1c2xHmpFJkmk1+luibRsQTxGjie/LPnxXrs6ySRVFOTx3ru/qdrtFxYGRXilMTMpkNVMumuH9vQJ8J0d077MVvMUIakGrBhsKEjhMXpEINWoMV2XCMc3QkYITTCgqWrfbfcEN2WSM7d6UdqeeXlrXZexHNO7rSc1J6lda93B1wRQd5dOrFLfWWXwqT3VPDlszmLxDAtcy2669Sy/7lQh1qwJmyG+qN+49rOwCy1YAy0eNpta0l4hABQ2F/FiDgdcsMfCaJQrjNSQPdkmo7s5x5D/LHHm0ROOgh/ja9YW9LLGJ+iTShAF1xsco6rLSVnwZ19vhewU9kSYSU024j2TE+DYwdILXZ9l86RyDv7+EFsAtAEuCqwrqKaUzavS9psbxR+eYu7+PV743iNYl5V7ZWSP9AQX8eJEimszDHRGYVVtB8+MGbTRw1SqSz2NyOdS5lI40FVQFMWCXDAd+MsDCswWKp1ZZc1KN/DqLRfGB2pRP5ZkCdtKnMuPhljxM3qGulwVKMpWqoi2vMeB36pA0uk7bhKwu6xsPV6kQjI5QOu0Ulp55jvrkFF6p2AxKxrRsMRUOOymvsi9HZabAhuNCjjyYQ/KKPxwSzgSIgG3A4f/up3xaNYqWbsU6RFLBsfWGTyJAJQ8vq44A0cvz0GqNwolbOeXH36cwPk51/36eefsfUX/mecjnCA8dgsga2gFLY3FWwFkhf7xh5K2LuFBZeCpHOBVQOrNCaXudcMrnyCMNcIvQyEPRi7C/LpuZsl4+TiOD1K5PdwPiZcKcgBgPu7jIwLnnUBgfJ1xapLBhA/oH53P00S8yWDqOgZ2XkBsdaQohCvnxvO2cIp5H45lnmbrldvrPgdKJVfwzq4SLsPQMHL7bUjrjnXjHDRCM3E3j8GEkl8vUVGaKlQ7K9TtMjLRRmsZqeFlmSTHSTCLQDnYS/R+niPFAlXmEfbbKWdd9nqH37VwdhLaOV776Jqb/+af4uh9hCeuKkN9G//mXMPrHlwDQ95YLefainfgZJfpyrtrCk36v87WiZxJKJg/vlpZw9RDU4a1ZgxSLHfRhpMP2WAf4DOx4AxqGuHodPC8DywviNYUmvseGj78fp+8nnJ7HLlXxygWC0T4EsPUagtD3uteyd2Qdm6YPEuRyq2KW4vjaZKtZetRjrcMb3OIS5d/7HU76wXc44e//Gn/dENQb0A5ysdDgexgazPz4J4jv45VKePk8Jv0nl0M8D/H9tqaMQG59H8UTRshFhwfwcs3P7//Zfczs2081FxxT1dJSrJ+uGDRmJNmVqiCNEG9wgG23foPCcccDEJZK7L78AxSMiWWUFoxwOC/Pvutu4qWHfs6RoUGc0ya6EPBEsI0GhXXreO11n8cPcoBwePcefvWF6wiNQVUxIk23a3oYtlJl77/dT94TSkiE7lZ/+CYOcCkY1+GhujNL9KS1IbnhIYLBtbgwREQIN29kj4FTwu5NOFWsCr7nE/7LfSzYGg2igys4EaRaRU46Eb74uYjNEyqzszz17dsYzhfJRdpRwCoYmp/ZUF7DUKGMdwwxIJ6F/SxcQg/Tb/NzRsAqai2mWGy6SmipqLblmf2lSjDQzwm+j4YhxlpAcCJovkppcBAjkkiruXIfJ63po6CCRXEqYAxe4CPW4myIPaYA2IUDUrlPZAVCQ7NRvwimB/lrAB/BAS602MNHYaAfKa/BQzCeEAYBjXwRtIMYjTGU+gcx5TKhczjXDLBSqVKfOQj9a3qEsB6ESwYW9bMaEr0FpnSTxJoImj0ramkWQTassemzn2T4HW9H1pSQyK9Vm9YluVybBV53+nYmHn8ET4jAU9MH3MISB3/4I/ZffxMmyGVsWHtXpC3QG+3dXw2V1WJi1cXqBenOGCrZIlDAeQZdWGTjp69mw9V/tgo6VfCCgMK64RTnB4zCxr/4OFaEqc9eh7e2Hxfa7EZJulqNwVtB2tm6d8CQGAEVZ4IyyPFO7pRuLi60SH8/w5e8A6xFwxBVl6BTe8UOE/u9qmIbDbCOgXdOsL+/hAvDBMWmPSxRMhgjX1dsaGgiPXYHzRhEklRHI34I5zCFPAQ+eF4zNVrL3gcfIFxYRBG8Yp4tO87GM01Wfmlujpcf/Hf8IMDZEFMuM/6G12E8vxkI8zlmcwGjS1UKvmniO4l6Qr0Ii3ijStvl8DIS0ERmjJlPhoR1uWWaRIS0cLgxzL+wh7svvAhsSD609G07gc1P/g8mZxARDj+/m7svmmAgKNJwFvF8Lv6/Rxg89ZROoogwgUQQXnt2F2LBMRbK/Lj9So/I32awJOn7ktktypaAijZjRMw9Go06QanI9lKJXK1OcXhdIg2awGfN4BCnldcQOEFcSM66hHtqq2nbMjzt0Ylo1zid80gbB6Arlo+dyt30zhHL1eMKkkKIIoJzDmMtnnXYCBd0grnirAXrEBcVXKmopUrPwCsr0fRK12my8bR0JKxohHS1m8uX3lagkv2+tKj4iEJbqZeqWesmWPpUwy62rmQQuAa3Whqlo2VdJtpmUquqyxYqrejeu4OumSAt3SbsjXo0s9SLF62sRAa3Nig9Wh/xYCN+kFjGho3euUk7Zqws14wVMo1Iu6UhK4CiOKY1uoqxA+2CdDG7i6XDZjRW/DXlpAAWK210l20BuowBxoxaeyhXuw8rPUw+HfQNRlesnGQVptVqejgEb3htwmQrhw7hi1m2ab7cBuIWInJM7YpuFBnPZC5OisYKCF2us9LCAZ4Bz0TlsMHPBQSqqAF//Ug71wPMH5jG8/0eXKJkhK94N7flJ5LZ5YkLWldJ5GqqUOvRNOie02k1NcX3aRw8SOPgLF4QYHyPuWefw1Xr5Pr6KWwZby7n+7hGg8rkJH4uQDPHyrQdV7Rnz01imtceQkphlx5DVImYYEgVQ5ru12i3H2mTtbVH53n+0isovv8yjs7M8vBNN1LwPYrHb6Jw4oltUmN+cpL65BT9uRzqNBNmt/5N24BqvPyO0plK1yFXyjDpOBB/xm9L0WmXBHvGT+eQUonKo4+x79LLmbRK/2Af69VROGs7XqGArdXx8jmmHn+cyuxBykMjveGVZk8jSMQa4XlNnO9cpmuupmGXnlVqdez8NJCS2BRHuomZ+ELnoFRkfbnMelF88agv1Rj8wwsTn97/4H9gQocvJhqB696ayPJb5+g8YWhBTFRyr4wE46fRiD5rm79Gla0BX45Bnl1W4RwhDvF97Pw85Ve/mqE3n4s6hwkCbK3G/nsfZF25jGcdLl1Cq0YFUqzqjAnJidCoVhj9wAdZe/YbcAKFbVva7sUypW/WhhNIU5odNb89t6KpelG19/BCDJ+ayKEa1Spjn/oYJpfD1WqYfJ7dP7uHmV8/wVmjo2jokqkzskFtz1VKNx1Xr5PfvJlNX7mWnOe3Q6ULQ4wYXKWKq1SibKM9Oax0OZudBdIAZ0XfilJXkMNOTrP+Q1cwdN6bURtCxOs/+tWv4fuGkniRxC2SC9rf5+fzqHM4Oi2yuAwMUMgXm/V/M/ggCJ4fIJ7H0z+4g8bhwwRBkAJ8yXa5tM6mmmicqAGD6x6EXDGoRLs0vtCYnGRo5wQn3HBd8zBOMZ7Hc7f/iFce+DmbB4fwrQPfJ5w7xNSt34nI0ZAnb/k2rlLFizSYToMmn2f+uWfYe+NfsTQ9Q/XoPLUjR1ncP8mjN/8ND197Hf39feSdZo/kZEDfBHxwII+Mjh/wRUZD55JTPLIMjo5grT06z+iVl7Hlpi9jPK85A2AMBx9/gjvOPo+idZxZLKHWgkhTOLUatTPOYE91iclfP86mch+n5AqEtQr5bVs5/ZcPYIIAEeGVR/+XO19/Nr9lAg6vHWIy8HCquMUlKtMHGOjvY1uQp4jgZHWNkAgNqi8iVnXa7y5pJN6xzyyuRQS7WGHzjV/i+A9dmRp+gPmX9+EXAjZMH8KoYIsFEIMRxZSL+E88wXrnGB0Yoj+iy9vfq8mBH8HAmjKjCwvkwhCHIp4hNzpKwSlGU7PZWf1G1QSnodpxEV8MPcbee5AERnC1GvnxTYx94HJco9EZfgS0EbL1wvN53xOPMXfb95j+3vep7XoaanVMPo8W8kipyDoRxDpCIcoOTYDVbKY2U57nG4xp9hKc5zMQ+O0Gi4smQtyKkzua3RiNzuLHWzmJqWztzRFKEBDOzbL03POsOeWUzI/l1g4y9tEPsu7Kyzj6i4epP/IYR3/5CxaefwEOL2DDBk5iUcd4hEeP4pzDzzW5/vrCIlqrQ7EPddpGktomYjU5fRkbu2//d5nzg+JdUR68yoiUXYu21B6ju4no1OwOL/7yv1gIfKaef4GDTz7F7NNPM/P4E9hqjdLYemythl8sUtx6ArPiqG/ZRP+p2ymMjdFYXMDOzTVnCKK6wc4cojZ1ANm6hUMv7OGhT3yK2uQUm/LF7BK5NeDWY2Cjd+NbMCKiwqL8anT8gCcy2oiCoKx2rtsIUqkxu7TIy84hohg/YKF2hFd99Cp+9ytfBhEa1SoP/smHeeI736JkcvQVyuTzAWXP0I8h36KrJMpL84vMFAL21muErsHmcj8b8LFGj2VYZ/mrPCIaiEgoOu2DuubsnCTmhGSliSOnaLHAulKRdS1+zfepH/TYePI2xBiWXpnirnddygsP3s/JIxvYYgyhajMbKM2ZnsSVGYcM9DESWgZLAeIJQejaMeJYD9qmW5RENSmtNhzqfDBznjDWcOlp6zgfrtlxxTlczFqsNg82+KrfZmbXLu5+2wSHd7/Iaes3ssFqEyK3Cpyo05QuUdWFzeCkgLU4kWM8sPagHDqTWNFUODiZM5LzdvmISrwtm8k3rVRyCoQhDA+y9POH+cUFFzH90oucPjLKuNVmXyBGgGnr8L2YUHFRHyErkvWaMo2GM1QS8EdTrS0B5wsqudwu4w2vu0dFmpN2PYHPKpvuxoC1vPi5L8KhQ5w1NMKQczQkBkc7M2mZi3fY5lUUO137dEl+LmviTaQ5UCeeeMND95jyxTvvrBRyc4GquF6OfwzuJ06hWOC4fIG1TgkTDdYU6JLsUluWmU/qSdaiGSPj0sUHKmjgVCr53Fz54p13mpM/85GZ0rZt3xzwfUGx/CYvpR1MjUYTxnEfjiGyNsWtuqyRyQoaWGESICOdqx0IAils2/rNkz/zkRlzjWK23/r165fG1k/mG6GPiP2N7oi0h6N1lVYkq5gv716g/ZSTmN9LN1EYJ1ZEbK5h/cWx9ZObbv369dcoxpw+MSEyPn6odMEF786PrVfTaIgaY1e3uWMQSOZSErsZspKApLv7pNKpWdJNv9SaKmK9ekNyY+u19Nbz3j04Pn7o9IkJSV2c/POd4T33fbc+PWNqvh8KeKjKMQ0NSzcP1/vSa/rSnyQpIV0hImtWSzvV6DWiqmpzjdDPj405/y073nPyzdd3Lk6Svjr7yb/cYf/1vluCyanNR8MGoTHNq7Oq4hCRaIMJpBi/+po5btlpcckKEFN7XNzQ5JXQjL5hvDrQqEelEihmIPCpHze21zv/zZef/IVruq/Odl2e3rdvePG9V15V2b37vUG1NoYqoSo2q2XSorMldZ2tPUukiVn95M0GSfQGVHtc/Flm+iRpAU0RGKRJdoqhUSxNFbdtua38rW/cuHHjxtnWGXtm+MT1+Rv+dqxy++0X1memd9hqbbvCMOBp4vCxyatubrmjU03eS4iP5kiUu9O0ddf8snZa4kYjB5Ou+8IWZTYo5HcFI8P3Fi/ZedcJV3+o5/X5/wd/T4pT9jbYYQAAAABJRU5ErkJggg==',{type:'image/png'});add('apple-touch-icon','brand/icon-180.png');
 if(location.protocol.startsWith('http')&&!/claude|claudeusercontent/.test(location.hostname))add('manifest','manifest.webmanifest');
 let m=h.querySelector('meta[name="theme-color"]');if(m)m.content='#c8161d';
 let t=h.querySelector('meta[name="apple-mobile-web-app-title"]');if(!t){t=document.createElement('meta');t.name='apple-mobile-web-app-title';h.appendChild(t)}t.content='My-Laoshi'}catch(e){}})();


/* ================= Dashboard (我的): account, time, tracker, notes, appearance ================= */
function themeGet(){try{return localStorage.getItem('w15-theme')||'auto'}catch(e){return 'auto'}}
function themeSet(t){try{localStorage.setItem('w15-theme',t)}catch(e){}themeApply()}
function themeApply(){const t=themeGet(),r=document.documentElement;if(t=='auto')r.removeAttribute('data-theme');else r.setAttribute('data-theme',t)}
themeApply();
const meFmt=s=>{s=Math.round(s||0);if(s<60)return s+' s';const m=Math.round(s/60);if(m<60)return m+' min';const h=Math.floor(m/60),r=m%60;return h+' h'+(r?' '+r+' min':'')};
async function meData(k){if(DATA[k])return DATA[k];try{const D=await fetch(SUBJ_INFO[k].f).then(r=>{if(!r.ok)throw 0;return r.json()});if(D.PYM)Object.assign(PYM,D.PYM);DATA[k]=D;return D}catch(e){return null}}
function meAgo(t){if(!t)return 'never';const s=(Date.now()-t)/1000;if(s<60)return 'just now';if(s<3600)return Math.round(s/60)+' min ago';if(s<86400)return Math.round(s/3600)+' h ago';return new Date(t).toLocaleDateString(undefined,{day:'numeric',month:'short'})}
async function renderMe(){const t0=tok;
 const name=(()=>{try{return localStorage.getItem('w15-name')||''}catch(e){return ''}})(),logged=(()=>{try{return !!localStorage.getItem('w15-tok')}catch(e){return false}})(),saved=(()=>{try{return +localStorage.getItem('w15-savedAt')||0}catch(e){return 0}})();
 const days=[],today=dkey(new Date());for(let i=13;i>=0;i--){const d=new Date(Date.now()-i*864e5);days.push({k:dkey(d),d,s:APPT[dkey(d)]||0})}
 const total=Object.values(APPT).reduce((a,b)=>a+b,0),week=days.slice(-7).reduce((a,x)=>a+x.s,0),todayS=APPT[today]||0,mx=Math.max(600,...days.map(x=>x.s));
 let streak=0;for(let i=0;;i++){const v=APPT[dkey(new Date(Date.now()-i*864e5))]||0;if(v>=60)streak++;else if(i>0||v>=60)break;else continue;if(i>400)break}
 const bySub={},byAct={};Object.entries(TIME).forEach(([k,v])=>{const [sb,ac]=k.split(':');bySub[sb]=(bySub[sb]||0)+v;const a={learn:'Learn',lib:'Library',write:'Writing',review:'Learn',quiz:'Quizzes',lc:'Lesson checks',mock:'Mock exams',dlg:'Dialogues',speak:'Speaking',plan:'Plan',track:'Tracker'}[ac]||'Other';byAct[a]=(byAct[a]||0)+v});
 const studyTot=Object.values(bySub).reduce((a,b)=>a+b,0)||1;
 
 const subs=subjKeys();
 const th=themeGet(),init=(name||'?').trim().charAt(0).toUpperCase();
 const bar=(lab,v,max,extra)=>`<div class="me-bar"><span>${lab}</span><div><i style="width:${Math.max(2,Math.round(v/max*100))}%"></i></div><b>${extra}</b></div>`;
 $('main').innerHTML=`<section class="me">
 <div class="me-head panel"><div class="me-av" aria-hidden="true">${esc(init)}</div><div class="me-id"><p class="eyebrow">Dashboard · 我的</p><h2>${name?esc(name):'My dashboard'}</h2>
  <p>${logged?`Signed in with your WeChat ID · progress saved to your account <b>${meAgo(saved)}</b>`:'Not signed in on this copy — your progress is saved on this device only.'}</p></div>
  <div class="me-acts">${logged?'<button type="button" class="btn alt sm" data-me="logout">Log out</button>':''}<button type="button" class="btn alt sm" data-me="settings">${ICO.gear} Settings</button></div></div>

 <div class="me-stats"><div><b>${meFmt(todayS)}</b><span>today in the app</span></div><div><b>${meFmt(week)}</b><span>last 7 days</span></div><div><b>${meFmt(total)}</b><span>total (last 60 days)</span></div><div><b>${streak} ${streak==1?'day':'days'}</b><span>streak 🔥</span></div></div>

 <section class="panel"><h3>Time in the app · last 14 days</h3><div class="me-chart" role="img" aria-label="Minutes in the app per day">${days.map(x=>`<div class="me-col${x.k==today?' on':''}" title="${x.d.toLocaleDateString(undefined,{weekday:'short',day:'numeric',month:'short'})}: ${meFmt(x.s)}"><small>${x.s>=60?Math.round(x.s/60):''}</small><i style="height:${Math.max(2,Math.round(x.s/mx*100))}%"></i><span>${x.d.toLocaleDateString(undefined,{weekday:'narrow'})}</span></div>`).join('')}</div><p class="tip">Minutes per day. Time counts while the app is open and you are active.</p></section>

 <div class="me-two"><section class="panel"><h3>Study time by subject</h3>${Object.keys(bySub).length?subs.filter(k=>bySub[k]).map(k=>bar(`<span class="zh">${SUBJ_INFO[k].n}</span> ${HS(k)?'':SUBJ_INFO[k].e}`,bySub[k],Math.max(...Object.values(bySub)),meFmt(bySub[k]))).join(''):'<p class="tip">No study time yet — open a plan step to start.</p>'}</section>
 <section class="panel"><h3>What you spend time on</h3>${Object.keys(byAct).length?Object.entries(byAct).sort((a,b)=>b[1]-a[1]).slice(0,7).map(([a,v])=>bar(a,v,Math.max(...Object.values(byAct)),Math.round(v/studyTot*100)+'%')).join(''):'<p class="tip">Nothing yet.</p>'}</section></div>

 <section class="panel"><h3>Tracker · all subjects</h3><div class="me-subs" id="me-subs">${subs.map(k=>`<div class="me-sub" data-k="${k}"><p class="zh">${SUBJ_INFO[k].n}</p><small>${HS(k)?'HSK 3.0':SUBJ_INFO[k].e}</small><div class="me-ld">…</div></div>`).join('')}</div></section>

 <section class="panel" id="me-notes"></section>

 <section class="panel" id="me-mail" hidden></section>

 <section class="panel"><h3>Appearance</h3><div class="me-theme" role="group" aria-label="Theme">${[['auto','Auto','Follows your phone'],['light','Light','Always light'],['dark','Dark','Easier at night']].map(([v,l,d])=>`<button type="button" data-theme-set="${v}" aria-pressed="${th==v}"><span class="me-sw ${v}"></span><b>${l}</b><small>${d}</small></button>`).join('')}</div>
  <p class="tip">Sound, Arabic, French or Mongolian meanings, pinyin and writing repetitions are in <button type="button" class="linkbtn" data-me="settings">Settings</button>.</p></section>
 </section>`;
 const m=$('main');
 m.querySelectorAll('[data-theme-set]').forEach(b=>b.onclick=()=>{themeSet(b.dataset.themeSet);m.querySelectorAll('[data-theme-set]').forEach(x=>x.setAttribute('aria-pressed',x===b))});
 m.querySelectorAll('[data-me]').forEach(b=>b.onclick=()=>{const a=b.dataset.me;
  if(a=='settings')openSettings();
  if(a=='logout'){const lo=document.querySelector('footer .who .linkbtn, footer .who button');if(lo)lo.click()}});
 meNotes();meMail();
 // tracker per subject (loads each subject's word list)
 const stats=(()=>{try{return JSON.parse(localStorage.getItem('w15-stats')||'{}')}catch(e){return {}}})();
 for(const k of subs){const D=await meData(k);if(t0!==tok||view!='me')return;const el=m.querySelector(`.me-sub[data-k="${k}"] .me-ld`);if(!el)continue;
  if(!D){el.innerHTML='<small>Could not load</small>';continue}
  const ws=[...new Set((D.LIB||[]).filter(w=>w.c!='pic'&&w.c!='ex').map(w=>w.h))],N=ws.length,mem=ws.filter(isMem).length,wr=ws.filter(h=>isDone(h)).length;
  const hist=prog[mockKey(k)]||[],best=hist.length?Math.round(Math.max(...hist.map(x=>x.p||0))):null,pl=stats[k]&&stats[k].all;
  el.innerHTML=`${bar('Memorized',mem,N||1,mem+'/'+N)}${wr?bar('Written',wr,N||1,wr+'/'+N):''}<div class="me-mini">${pl!=null?`<span>Plan <b>${pl}%</b></span>`:''}${best!=null?`<span>Best mock <b>${best}%</b></span>`:''}<button type="button" class="linkbtn" data-open="${k}">Open ›</button></div>`;
  el.querySelector('[data-open]').onclick=()=>{setSubj(k);setTimeout(()=>{const b=document.querySelector('nav [data-v="track"]');if(b)b.click()},400)}}
}


/* ================= Notes archive: the notebook starts empty on every visit; old notes are kept here, by date ================= */
const NBA='w15-notes-arch';
function nbArch(){try{return JSON.parse(localStorage.getItem(NBA))||[]}catch(e){return []}}
function nbArchSave(a){try{localStorage.setItem(NBA,JSON.stringify(a.slice(-600)))}catch(e){}}
(function nbRollover(){/* runs when the app opens: move last visit's notes into the archive, then clear the notebook */
 const cur=nbAll(),A=nbArch(),ids=new Set(A.map(x=>x.id));let moved=0;
 Object.entries(cur).forEach(([c,n])=>{if(!n||!(n.t||'').trim())return;const id=c+'@'+(n.u||0);if(!ids.has(id)){A.push({id,c,l:n.l||c,t:n.t,u:n.u||Date.now()});moved++}});
 if(moved)nbArchSave(A);try{localStorage.setItem('w15-notes','{}')}catch(e){}
 try{nbFab()}catch(e){}})();
function meNoteList(){const out=nbArch().map(x=>Object.assign({k:'a'},x));Object.entries(nbAll()).forEach(([c,n])=>{if(n&&(n.t||'').trim())out.push({k:'d',id:c,c,l:n.l||c,t:n.t,u:n.u||Date.now()})});return out.sort((a,b)=>(b.u||0)-(a.u||0))}
let ME_NMAX=20;
function meNotes(){const box=$('me-notes');if(!box)return;const L=meNoteList(),today=new Date().toDateString(),yest=new Date(Date.now()-864e5).toDateString();
 const day=u=>{const d=new Date(u),s=d.toDateString();return s==today?'Today':s==yest?'Yesterday':d.toLocaleDateString(undefined,{weekday:'long',day:'numeric',month:'long'})};
 let last='',html='';L.slice(0,ME_NMAX).forEach((n,i)=>{const d=day(n.u);if(d!==last){html+=`${last?'</div>':''}<h4 class="me-day">${d}</h4><div class="me-notes">`;last=d}
  html+=`<article class="me-note" data-i="${i}"><div class="me-nt"><b>${esc(n.l)}</b><small>${new Date(n.u).toLocaleTimeString(undefined,{hour:'2-digit',minute:'2-digit'})}${n.k=='d'?' · this visit':''}</small></div><p class="zh">${esc(n.t)}</p>
  <div class="me-na"><button type="button" class="linkbtn" data-na="more">Show all</button><button type="button" class="linkbtn" data-na="copy">Copy</button><button type="button" class="linkbtn" data-na="del">Delete</button></div></article>`});
 if(last)html+='</div>';
 box.innerHTML=`<div class="me-nh"><h3>My notes (${L.length})</h3><div class="row"><button type="button" class="btn sm" data-mn="nb">✎ New note</button>${L.length?'<button type="button" class="btn alt sm" data-mn="dl">Download all (.txt)</button>':''}</div></div>
 <p class="tip">The notebook starts empty each time you open the app. Everything you wrote is kept here, newest first.</p>
 ${L.length?html+(L.length>ME_NMAX?`<div class="row"><button type="button" class="btn alt sm" data-mn="more">Show older notes (${L.length-ME_NMAX})</button></div>`:''):'<p class="tip">No notes yet. Tap the red notebook button on any page to write notes for that part.</p>'}`;
 box.querySelectorAll('[data-mn]').forEach(b=>b.onclick=()=>{const a=b.dataset.mn;if(a=='nb')nbOpen();if(a=='more'){ME_NMAX+=30;meNotes()}
  if(a=='dl'){const txt=L.map(n=>`== ${n.l} ==\n${new Date(n.u).toLocaleString()}\n\n${n.t}\n`).join('\n');const u=URL.createObjectURL(new Blob(['\ufeff'+txt],{type:'text/plain;charset=utf-8'}));const l=document.createElement('a');l.href=u;l.download='my-notes.txt';document.body.appendChild(l);l.click();setTimeout(()=>{URL.revokeObjectURL(u);l.remove()},1000)}});
 box.querySelectorAll('.me-note').forEach(el=>{const n=L[+el.dataset.i];
  el.querySelectorAll('[data-na]').forEach(b=>b.onclick=()=>{const a=b.dataset.na;
   if(a=='more'){el.classList.toggle('open');b.textContent=el.classList.contains('open')?'Show less':'Show all'}
   if(a=='copy'){try{navigator.clipboard.writeText(n.t).then(()=>{b.textContent='Copied ✓';setTimeout(()=>b.textContent='Copy',1500)})}catch(e){}}
   if(a=='del'){if(b.dataset.sure!=='1'){b.dataset.sure='1';b.textContent='Tap again to delete';setTimeout(()=>{if(b.isConnected){b.dataset.sure='';b.textContent='Delete'}},3000);return}
    if(n.k=='a')nbArchSave(nbArch().filter(x=>x.id!==n.id));else nbPut(n.c,'','');nbFab();meNotes()}})})}
