
/* ================= LEARN: know a word = hear it, read the hanzi, know the pinyin and the meaning (no handwriting) =================
   prog[h].q = skills already right: 1 listening, 2 meaning, 4 pinyin. All three (7) → the word is memorized (prog[h].v). */
const LSK={l:1,e:2,p:4},LSKN={l:'Listening',e:'Meaning',p:'Pinyin'};
const lnRec=h=>prog[h]||(prog[h]={r:0,m:0,x:0});
function lnWords(l){const s=new Set();return LIB.filter(w=>w.l==l&&w.c!='ex'&&!s.has(w.h)&&s.add(w.h))}
const lnFind=h=>LIB.find(w=>w.h==h&&w.c!='ex')||LIB.find(w=>w.h==h);
const lnMiss=()=>(prog['#miss']||[]).filter(h=>lnFind(h));
/* learned = the word went through Learn (all 3 questions right, "I know it", or looked at in the "you already know" list). A quiz or a lesson check never asks another word.
   A word that was only written, or marked by hand in the library, still has to be looked at once in Learn. */
const lnOK=h=>{const p=prog[h];return!!(p&&(p.t||(p.v&&p.q==7)))};
const lnNew=l=>lnWords(l).filter(w=>!lnOK(w.h)&&W.some(x=>x.l==l&&x.h==w.h));
/* a word that was wrong goes back to Learn */
function lnForget(h,q){const p=lnRec(h);if(lnOK(h))p.t=1;delete p.v;delete p.va;p.vm=1;p.q=q||0}
/* words written ×10 (older versions of the app asked for it) or marked as known count as memorized, once per word */
function lnMigrate(){let n=0;for(const h in prog){if(h[0]=='#')continue;const p=prog[h];if(p&&!p.v&&!p.vm&&isDone(h)){p.v=Date.now();p.va=1;p.vm=1;n++}}if(n)save()}

/* ---- answer choices: words of this lesson or words already learned, same kind of word, never two right answers (no homophones, no synonyms) ---- */
const lnSense=w=>String(w.e0||w.e).toLowerCase().replace(/\([^)]*\)/g,' ').split(/[;,\/·—]/).map(s=>s.replace(/^\s*(to be|to|a|an|the)\s+/,'').trim()).filter(Boolean);
// words with nearly the same meaning are never two choices of one question
const LNSYN='爱 喜欢|上班 工作|中文 汉语 普通话|美 漂亮 好看 美丽|说 说话 告诉 讲|看 看见 见 看到|听 听见 听到|上午 早上 早晨|几 多 多少|怎么 怎么样|回 回来 回去|来 过来|去 过去|爸爸 父亲|妈妈 母亲|太 很 非常 特别 十分 真|知道 认识 了解|饭馆 饭店 餐厅 酒店|旅游 旅行|帮助 帮忙 帮|能 会 可以|想 要 觉得|学习 学|休息 睡觉|高兴 快乐 开心|现在 刚才|一起 一块儿|孩子 儿童|房间 房子 屋子 家|但是 可是 不过|因为 由于|刚 刚才 刚刚|已经 都|商店 超市 店|衣服 衣|往 向|给 送|开始 出发|便宜 打折|天天 每天|太阳 阳光|经常 常常 常 总是|应该 该|突然 忽然|机会 时候|明白 懂 清楚'.split('|').map(g=>g.split(' '));
const lnNear=(a,b)=>LNSYN.some(g=>g.includes(a)&&g.includes(b));
const lnPy=w=>String(w.p).toLowerCase().replace(/[^a-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]/g,'');
const lnLen=h=>[...h].filter(isH).length;
// characters with a second tone in common use: never shown with a changed tone
const LN2T=new Set([...'不一好长种发假教空中为得地着当少数应将相倒分背便更觉量只几重看干间难传转处号结冲盛系过了都还的要曲挑没兴喜切正累']);
function lnTone(w){const sy=pySyl(w.h,w.p),cs=[...w.h].filter(isH),out=[];if(!sy||sy.length!=cs.length)return null;
 sy.forEach((s,i)=>{const t=(pyRead(s).T[0]||[0,0])[1];if(!t||LN2T.has(cs[i]))return;for(let k=1;k<=4;k++)if(k!=t){const v=w.p.replace(s,pyTone(s,k));if(v!==w.p)out.push(v)}});
 return out.length?out[Math.floor(Math.random()*out.length)]:null}
function mkOpts(w,key,n=4){
 const s0=lnSense(w),py=lnPy(w),L=lnLen(w.h),seen=new Set([w.h]),lab=o=>typeof o=='string'?o:o[key];
 const all=LIB.filter(x=>x.c!='ex'&&x.e&&!seen.has(x.h)&&seen.add(x.h)&&lnPy(x)!==py&&!lnNear(x.h,w.h)&&!lnSense(x).some(s=>s0.includes(s)));
 const P=all.map(x=>[(x.l==w.l||lnOK(x.h)?20:0)+(x.l==w.l?2:0)+(lnLen(x.h)==L?3:0)+(key=='h'&&[...x.h].some(c=>w.h.includes(c))?2:0)+(key=='e'&&x.k&&x.k==w.k?1.5:0)+Math.random()*3,x]).sort((a,b)=>b[0]-a[0]);
 const out=[key=='p'?w.p:w],labs=new Set([lab(out[0])]);
 if(key=='p'){const v=lnTone(w);if(v){out.push(v);labs.add(v)}}
 for(const [,x] of P){if(out.length>=n)break;const o=key=='p'?x.p:x;if(labs.has(lab(o)))continue;labs.add(lab(o));out.push(o)}
 const a=out[0],list=shuffle(out);return{key,list,a:list.indexOf(a)}}
function optHtml(O,st){return `<div class="opts ln-o ${O.key}">${O.list.map((o,i)=>`<button type="button" class="opt${O.key=='h'?' zh':O.key=='p'?' py':''}${st!=null?(i==O.a?' ok':i==st?' no':''):''}" data-lo="${i}"${st!=null?' disabled':''}>${esc(typeof o=='string'?o:o[O.key])}</button>`).join('')}</div>`}
/* quizzes use the same choices */
function opts(w,key){const x=lnFind(w.h)||w,O=mkOpts(x,key);return O.list.map(o=>typeof o=='string'?o:o[key])}

/* ---- session ---- */
let LQ=null,lnT=0;
const LN_G=5;
function lnGroups(L){const out=[];for(let i=0;i<L.length;i+=LN_G)out.push(L.slice(i,i+LN_G));if(out.length>1&&out[out.length-1].length==1)out[out.length-2].push(out.pop()[0]);return out}
function lnStart(o){  // {l} one lesson · {q:[hanzi]} a list · again: all words from the start
 const all=o.q?o.q.map(lnFind).filter(Boolean):lnWords(o.l),todo=o.q||o.again?all:all.filter(w=>!isMem(w.h));
 const kn=o.q||o.again?[]:all.filter(w=>isMem(w.h));
 LQ={s:SUBJ,l:o.q?0:o.l,q:o.q||null,all,kn,n:todo.length,G:lnGroups(todo),g:0,sk:{},miss:new Set(),t0:Date.now(),ph:'end'};
 todo.forEach(w=>LQ.sk[w.h]=o.q||o.again||lnRec(w.h).q==7?0:(lnRec(w.h).q||0));
 if(!todo.length)LQ.ph='known';else if(kn.length)LQ.ph='kn';else lnGroup()}
function lnGroup(){const G=LQ.G[LQ.g];LQ.see=G.filter(w=>!LQ.sk[w.h]);LQ.i=0;LQ.ph=LQ.see.length?'see':'test';lnTests()}
function lnTests(){const G=LQ.G[LQ.g],T=[];
 for(const k of ['e','l','p']){let R=shuffle(G.filter(w=>!(LQ.sk[w.h]&LSK[k])));if(R.length>1&&T.length&&T[T.length-1].w===R[0])R.push(R.shift());R.forEach(w=>T.push({w,k}))}
 LQ.T=T;LQ.TN=T.length;LQ.cur=null}
const lnLeft=()=>LQ.G.slice(LQ.g).flat().filter(w=>LQ.sk[w.h]!=7).length;
function learnQueue(hs,label){const L=[...new Set(hs)].filter(lnFind);if(!L.length)return;queue=L;TQ=label?{q:queue,label}:null;cur=null;LQ=null;qz=null;mk=null;setView('learn');render()}
function lnTitle(){return LQ.q?(TQ&&TQ.q===LQ.q?TQ.label:'Words you missed'):LN(LQ.l)}
function lnBar(){const d=LQ.n-lnLeft();return `<div class="ln-top"><button type="button" class="linkbtn" data-ln="home">‹ All lessons</button><b>${esc(lnTitle())}</b><span>${d}/${LQ.n}</span></div><div class="prog"><i style="width:${LQ.n?d/LQ.n*100:0}%"></i></div>`}
const lnSay=(h,big)=>`<div class="row ln-say"><button type="button" class="btn${big?'':' alt'}" data-say="${esc(h)}">▶ Listen</button><button type="button" class="btn alt" data-say="${esc(h)}" data-slow="1">Slow</button></div>`;
function renderLearn(){
 if(queue){if(!LQ||LQ.q!==queue)lnStart({q:queue})}
 else if(!lesson){LQ=null;return RV&&RV.s===SUBJ?rvDraw():lnHome()}
 else if(!LQ||LQ.q||LQ.l!==lesson||LQ.s!==SUBJ)lnStart({l:lesson});
 lnDraw()}
/* the lesson to start with: the next one of the plan, or the first that is not finished */
function lnFirst(P){try{const d=prog[planKeyOf(SUBJ)]||{};for(const x of planList()){const m=/^learn:(\d+)/.exec(x.go),q=m&&P.find(y=>y.l==m[1]);if(q&&q.m<q.n&&!d[x.pk])return q}}catch(e){}return P.find(x=>x.m<x.n)}
function lnHome(){
 const P=LS().map(l=>{const w=lnWords(l);return{l,n:w.length,m:w.filter(x=>isMem(x.h)).length,b:(prog[LCK(l)]||{}).b}}),N=P.reduce((a,x)=>a+x.n,0),M=P.reduce((a,x)=>a+x.m,0),nx=lnFirst(P),ms=lnMiss();
 $('main').innerHTML=`<section class="hero ln-hero"><div><p class="eyebrow">Learn · 学习 · ${esc(SUBJ_INFO[SUBJ].e)}</p><h2>Hear it, read it, know it</h2>
 <p>For each word you learn the <b>sound</b>, the <b>hanzi</b>, the <b>pinyin</b> and the <b>meaning</b>. First you see 5 words, then you answer short questions. No handwriting here.</p>
 <div class="ln-sum"><b>${M}</b> of ${N} words memorized</div><i class="bar2"><i style="width:${N?M/N*100:0}%"></i></i>
 <div class="row" style="margin-top:14px">${nx?`<button type="button" class="btn big" data-ln="l:${nx.l}">${M?'Continue':'Start'}: ${LN(nx.l)}</button>`:'<b>You know every word. 很好！</b>'}${ms.length?`<button type="button" class="btn alt" data-ln="miss">Words you missed (${ms.length})</button>`:''}</div></div></section>
 <section class="panel rv-c"><div><h3>Quick revision</h3><p>All ${N} words in one list: hanzi, pinyin and English. Hide one of them and test yourself.</p></div><button type="button" class="btn" data-ln="rv">Revise all words</button></section>
 <section class="panel"><h3 style="margin-top:0">Choose a ${HS(SUBJ)?'unit':'lesson'}</h3><div class="lgrid ln-grid">${P.map(x=>`<button type="button" class="lcard${x.m==x.n?' full':''}" data-ln="l:${x.l}"><b>${LN(x.l)}${x.m==x.n?' ✓':''}</b><span class="zh">${esc(TITLES[x.l][0])}</span><i class="bar2"><i style="width:${x.n?x.m/x.n*100:0}%"></i></i><small>${x.m}/${x.n} memorized${x.b!=null?' · check '+x.b+'/'+W.filter(w=>w.l==x.l).length:''}</small></button>`).join('')}</div></section>`;
 lnBind()}
/* ---- quick revision: every word in one list, hanzi + pinyin + English. Only reading: it never marks a word as learned or memorized ---- */
let RV=null,RVH={};   // RV = {s: subject, f: which words} · RVH = what is hidden: h hanzi, p pinyin, e English
const rvKey=()=>'w15-rv'+SUBJ;
function rvHard(){try{const a=JSON.parse(localStorage.getItem(rvKey())||'[]');return Array.isArray(a)?a:[]}catch(e){return[]}}
function rvStar(h){const a=rvHard(),i=a.indexOf(h);if(i<0)a.push(h);else a.splice(i,1);try{localStorage.setItem(rvKey(),JSON.stringify(a))}catch(e){}return i<0}
const rvLev=l=>SUBJ=='C'?(l>15?2:1):0;
function rvDraw(){const ls=LS(),hd=new Set(rvHard()),f=RV.f,ok=(w,l)=>f=='all'||(f=='hard'?hd.has(w.h):f[0]=='v'?rvLev(l)==+f.slice(1):f=='l'+l);
 const G=ls.map(l=>[l,lnWords(l).filter(w=>ok(w,l))]).filter(x=>x[1].length),n=G.reduce((a,x)=>a+x[1].length,0),o=(v,t)=>`<option value="${v}"${v==f?' selected':''}>${esc(t)}</option>`;
 $('main').innerHTML=`<div class="q panel ln rvp"><div class="ln-top"><button type="button" class="linkbtn" data-ln="home">‹ All lessons</button><b>Quick revision</b><span>${n} word${n==1?'':'s'}</span></div>
 <label class="rv-f">Words <select id="rvf">${o('all','All words')}${rvLev(1)?o('v1','HSK 1')+o('v2','HSK 2'):''}${o('hard','☆ My hard words')}${ls.map(l=>o('l'+l,LN(l)+' · '+TITLES[l][0])).join('')}</select></label>
 <div class="rv-bar"><span>Hide</span><div class="seg">${[['h','汉字'],['p','Pinyin'],['e','English']].map(([k,t])=>`<button type="button" data-rvh="${k}" aria-pressed="${!!RVH[k]}">${t}</button>`).join('')}</div></div>
 <p class="tip rv-t">Tap a hidden word to see it. Tap ☆ to keep a hard word for later.</p>
 <div class="rv-l${'hpe'.split('').map(k=>RVH[k]?' x'+k:'').join('')}">${G.map(([l,L])=>`<h3>${LN(l)} <span class="zh">${esc(TITLES[l][0])}</span></h3>${L.map(w=>`<div class="rv-w"><button type="button" class="ib" data-say="${esc(w.h)}" aria-label="Listen">▶</button><button type="button" class="rv-b"><span class="zh">${esc(w.h)}</span><span class="py2">${esc(w.p)}</span><span class="we">${esc(w.e)}</span></button><button type="button" class="rv-s" data-rvs="${esc(w.h)}" aria-pressed="${hd.has(w.h)}" aria-label="Hard word">${hd.has(w.h)?'★':'☆'}</button></div>`).join('')}`).join('')||'<p>No words here yet. Tap ☆ next to a word to add it.</p>'}</div>
 <div class="row rv-e">${f!='hard'?'<button type="button" class="btn" data-rvf="hard">Revise my hard words</button>':'<button type="button" class="btn" data-rvf="all">Back to all words</button>'}<button type="button" class="btn alt" data-rvtop>Back to the top</button></div></div>`;
 lnBind();const base=$('main').onclick,L=$('main').querySelector('.rv-l'),go=v=>{RV.f=v;rvDraw();window.scrollTo(0,0)};
 {const nv=document.querySelector('nav');if(innerWidth>600&&nv&&getComputedStyle(nv).position=='sticky')$('main').querySelector('.rv-bar').style.top=nv.offsetHeight+'px'}   // computer: under the menu
 $('rvf').onchange=e=>go(e.target.value);
 $('main').onclick=e=>{const b=e.target.closest('button');if(!b)return;const d=b.dataset;
  if(d.rvh){const k=d.rvh;RVH[k]=!RVH[k];if(RVH.h&&RVH.p&&RVH.e)for(const x of ['e','p','h'])if(x!=k){RVH[x]=false;break}   // one of the three always stays visible
   L.querySelectorAll('.see').forEach(x=>x.classList.remove('see'));'hpe'.split('').forEach(x=>{L.classList.toggle('x'+x,!!RVH[x]);$('main').querySelector(`[data-rvh=${x}]`).setAttribute('aria-pressed',!!RVH[x])});return}
  if(d.rvs){const on=rvStar(d.rvs);b.textContent=on?'★':'☆';b.setAttribute('aria-pressed',on);return}
  if(d.rvf){go(d.rvf);return}
  if('rvtop' in d){window.scrollTo(0,0);return}
  if(b.classList.contains('rv-b')){b.classList.toggle('see');return}
  base(e)}}
function lnBind(){$('main').onclick=e=>{const b=e.target.closest('button');if(!b||b.disabled)return;const d=b.dataset;
  if(d.say){speak(d.say,!!d.slow);return}
  if(d.sh){playSent(d.sh,!!d.slow);return}
  if(d.lo!=null){lnAnswer(+d.lo);return}
  const [a,x]=(d.ln||'').split(':');if(!a)return;
  if(a=='rv'){queue=null;RV={s:SUBJ,f:'all'};render();window.scrollTo(0,0);return}
  if(a=='home'){RV=null;queue=null;lesson=0;LQ=null;render();return}
  if(a=='l'){queue=null;lesson=+x;LQ=null;render();return}
  if(a=='miss'){learnQueue(lnMiss());return}
  if(a=='lc'){startLC(+x);return}
  if(a=='lib'){setView('lib');render();return}
  if(a=='wr'){goWrite(+x);return}
  if(a=='again'){lnStart(LQ.q?{q:LQ.q}:{l:LQ.l,again:1});lnDraw();return}
  if(a=='know'){lnKnow();return}
  if(a=='re'){setMem(x,false);lnStart({l:LQ.l});lnDraw();return}
  if(a=='spk'){spkWord(LQ.see[LQ.i].h);return}
  if(a=='prev'){LQ.i--;lnDraw();return}
  if(a=='next')lnNext()}}
function lnKnow(){const w=LQ.see[LQ.i];setMem(w.h,true);lnRec(w.h).q=7;save();lnRec(w.h).t=1;save();LQ.sk[w.h]=7;LQ.see.splice(LQ.i,1);LQ.T=LQ.T.filter(t=>t.w!==w);LQ.TN=LQ.T.length;meter();if(LQ.i>=LQ.see.length){LQ.ph='test'}lnDraw()}
function lnNext(){lnT++;
 if(LQ.ph=='kn'){lnSeen(LQ.kn);lnGroup()}
 else if(LQ.ph=='see'){LQ.i++;if(LQ.i>=LQ.see.length)LQ.ph='test'}
 else if(LQ.ph=='test')LQ.cur=null;
 else if(LQ.ph=='mid'){LQ.g++;lnGroup()}
 lnDraw()}
function lnDraw(){lnT++;
 if(LQ.ph=='test'&&!LQ.cur&&!LQ.T.length){if(LQ.g+1<LQ.G.length)LQ.ph='mid';else{LQ.ph='end';lnEnd()}}
 ({kn:lnKn,see:lnSee,test:lnTest,mid:lnMid,end:lnDone,known:lnDone})[LQ.ph]();lnBind();window.scrollTo(0,0)}
function lnSee(){const w=LQ.see[LQ.i],n=LQ.see.length,s=(SENT[w.h]||[])[0],cm=[...w.h].length>1?charMeans(w).map((m,i)=>m&&[...w.h].indexOf([...w.h][i])==i?`<span><b class="zh">${esc([...w.h][i])}</b> ${esc(m)}</span>`:'').join(''):'',pic=PIC(w);
 $('main').innerHTML=`<div class="q panel ln">${lnBar()}<p class="ln-k">New word ${LQ.i+1} of ${n}</p>
 <div class="ln-card">${pic?`<div class="ln-pic">${pic}</div>`:''}<div class="big zh">${esc(w.h)}</div><div class="py ln-py">${esc(w.p)}</div><div class="ln-en">${esc(w.e)}</div>${cm?`<div class="ln-cm">${cm}</div>`:''}</div>
 <div class="row ln-say"><button type="button" class="btn alt" data-say="${esc(w.h)}">▶ Listen</button><button type="button" class="btn alt" data-say="${esc(w.h)}" data-slow="1">Slow</button><button type="button" class="btn alt" data-ln="spk">${MIC_SVG} Say it</button></div>
 ${s?`<div class="sent ln-s"><div class="st"><div class="zh sh">${mark(s[0],w.h)}</div><div class="sp">${esc(s[1])}</div><div class="se">${esc(s[2])}</div></div><button type="button" class="ib" data-sh="${esc(s[0])}" aria-label="Listen to the sentence">▶</button></div>`:''}
 <div class="ln-nav">${LQ.i?'<button type="button" class="btn alt" data-ln="prev" aria-label="Previous word">‹</button>':''}<button type="button" class="btn alt" data-ln="know">I know it</button><button type="button" class="btn ln-go" data-ln="next">${LQ.i+1<n?'Next word':'Start the questions'}</button></div></div>`;
 if(autoSay)speak(w.h,false,true)}
const LNASK={l:'Listen. Which word is it?',e:'What does it mean?',p:'What is the pinyin?'};
function lnTest(){
 if(!LQ.cur){const t=LQ.T.shift();LQ.cur={...t,O:mkOpts(t.w,t.k=='l'?'h':t.k),st:null}}
 const {w,k,O,st}=LQ.cur,ok=st===O.a,dn=LQ.TN-LQ.T.length;
 $('main').innerHTML=`<div class="q panel ln">${lnBar()}<p class="ln-k">Question ${Math.min(dn,LQ.TN)} of ${LQ.TN}</p><p class="ask">${LNASK[k]}</p>
 ${k=='l'?lnSay(w.h,1):`<div class="big zh">${esc(w.h)}</div>`}${optHtml(O,st)}${st==null?'<div id="hb"></div>':''}
 <div id="aft" aria-live="polite">${st==null?'<button type="button" class="linkbtn ln-idk" data-lo="-1">I don’t know</button>':`<div class="after ln-a ${ok?'y':'n'}"><b>${ok?(LQ.cur.hint?'💡 Correct, with a hint. You will see it again.':'✓ Correct'):'✗ Not this time'}</b><div><span class="zh">${esc(w.h)}</span> <span class="py">${esc(w.p)}</span> <span class="ln-ae">${esc(w.e)}</span></div>${ok?'':`<div class="row"><button type="button" class="btn alt" data-say="${esc(w.h)}">▶ Listen</button><button type="button" class="btn ln-go" data-ln="next">Next</button></div>`}</div>`}</div></div>`;
 if(st==null){hintUI(hWord(w,k=='l'?'l':k),{a:O.a,used:()=>{LQ.cur.hint=1},say:()=>speak(w.h)});if(k=='l')speak(w.h)}}
function lnAnswer(i){const c=LQ&&LQ.cur;if(!c||c.st!=null)return;c.st=i;const ok=i===c.O.a,h=c.w.h,p=lnRec(h);
 if(ok&&c.hint){LQ.miss.add(h);LQ.T.splice(Math.min(3,LQ.T.length),0,{w:c.w,k:c.k});LQ.TN++}
 else if(ok){LQ.sk[h]|=LSK[c.k];if(!LQ.miss.has(h)||LQ.sk[h]==7)p.q=(p.q||0)|LSK[c.k];if(LQ.sk[h]==7){p.q=7;if(!p.v){p.v=Date.now();p.va=1}}}
 else{LQ.miss.add(h);LQ.sk[h]&=~LSK[c.k];lnForget(h,(p.q||0)&~LSK[c.k]);LQ.T.splice(Math.min(3,LQ.T.length),0,{w:c.w,k:c.k});LQ.TN++}
 save();meter();const y=scrollY;lnTest();lnBind();window.scrollTo(0,y);
 if(ok){const d=$('aft').getBoundingClientRect().bottom-(innerHeight-(innerWidth>600?20:80));if(d>0)window.scrollBy(0,d);if(c.k!='l')speak(h,false,true);const t=++lnT;setTimeout(()=>{if(t===lnT&&view=='learn'&&LQ&&LQ.cur===c)lnNext()},c.hint?2000:c.k=='l'?1100:1300)}
 else{speak(h,false,true);const a=$('aft');if(a.getBoundingClientRect().bottom>innerHeight-90)try{a.scrollIntoView({block:'center',behavior:'smooth'})}catch(e){}}}
const lnList=(L,re)=>`<div class="ln-list">${L.map(w=>`<div class="${LQ.miss.has(w.h)?'m':''}${re?' re':''}"><button type="button" class="ib" data-say="${esc(w.h)}" aria-label="Listen to ${esc(w.h)}">▶</button><span class="zh">${esc(w.h)}</span><span class="py2">${esc(w.p)}</span><span class="we">${esc(w.e)}</span>${re?`<button type="button" class="btn alt sm" data-ln="re:${esc(w.h)}">Learn again</button>`:''}</div>`).join('')}</div>`;
/* first screen of a lesson: the words that are already memorized (here or in another subject). They are never skipped without a word */
function lnSeen(L){L.forEach(w=>{lnRec(w.h).t=1});save()}
function lnKn(){const k=LQ.kn.length;
 $('main').innerHTML=`<div class="q panel ln">${lnBar()}<h2>You already know ${k} of the ${LQ.all.length} words</h2><p>You memorized ${k==1?'it':'them'} here or in another subject. The lesson check asks ${k==1?'it':'them'} too, so listen once. Not sure about a word? Tap <b>Learn again</b>.</p>${lnList(LQ.kn,1)}<div class="ln-nav"><button type="button" class="btn ln-go" data-ln="next">Learn the other ${LQ.n} word${LQ.n==1?'':'s'}</button></div></div>`}
function lnMid(){const G=LQ.G[LQ.g],nx=LQ.G[LQ.g+1].length;
 $('main').innerHTML=`<div class="q panel ln">${lnBar()}<h2>${G.length} words done 👍</h2><p>${lnLeft()} left in ${esc(lnTitle())}. Your progress is saved, you can stop here and continue later.</p>${lnList(G)}<div class="ln-nav"><button type="button" class="btn alt" data-ln="home">Stop here</button><button type="button" class="btn ln-go" data-ln="next">Next ${nx} words</button></div></div>`}
function lnEnd(){const done=LQ.G.flat().map(w=>w.h);prog['#miss']=(prog['#miss']||[]).filter(h=>!done.includes(h)||!isMem(h));save();
 planDoneKey(LQ.q?SUBJ+':review':SUBJ+':learn:'+LQ.l)}
function lnDone(){const l=LQ.l,ls=LS(),nl=ls.slice(ls.indexOf(l)+1).concat(ls).find(x=>x!=l&&lnWords(x).some(w=>!isMem(w.h))),kn=LQ.ph=='known',ms=LQ.miss.size;
 $('main').innerHTML=`<div class="q panel ln">${lnBar()}<h2>${kn?`You know all ${LQ.all.length} words`:`${LQ.n} word${LQ.n==1?'':'s'} learned 🎉`}</h2>
 <p>${kn?`${esc(lnTitle())} is finished. Take the lesson check to be sure, or repeat the words.`:ms?`${ms} word${ms==1?' was':'s were'} difficult (marked below). Repeat ${ms==1?'it':'them'} tomorrow.`:'No mistakes. 很好！'}</p>
 <div class="row ln-end">${l?`<button type="button" class="btn" data-ln="lc:${l}">Lesson check</button>`:''}${nl?`<button type="button" class="btn alt" data-ln="l:${nl}">Learn ${LN(nl)}</button>`:''}<button type="button" class="btn alt" data-ln="again">Repeat these words</button>${l?`<button type="button" class="linkbtn" data-ln="wr:${l}">Optional: practise writing these characters</button>`:''}</div>
 ${lnList(LQ.all,kn)}<div class="row"></div></div>`;
 if(kn)lnSeen(LQ.all);
 if(l&&!kn)addFb(SUBJ+':learn:'+l,SUBJ_INFO[SUBJ].e+' · '+LN(l)+' learn')}

/* ================= LESSON CHECK: every word once — listening, pinyin, meaning (Reading: type the pinyin, as in the exam) ================= */
const lcSteps=()=>SUBJ=='R'?['t','e']:['l','p','e'];
function startLC(l,fresh){view='quiz';lesson=l;queue=null;document.querySelectorAll('nav button').forEach(x=>x.setAttribute('aria-current',x.dataset.v=='quiz'));qz=null;
 if(lnNew(l).length)return lcFirst(l);
 if(!fresh&&lcAsk(l))return;const s=new Set();qz={lc:l,list:shuffle(W.filter(w=>w.l==l&&!s.has(w.h)&&s.add(w.h))),i:0,res:[]};lcStore();tok++;chips();renderLC();window.scrollTo(0,0)}
/* some words were not in Learn yet: learn them first, then the check */
function lcFirst(l){const L=lnNew(l),n=L.length,N=lnWords(l).length,run=lcGet(),half=run&&run.s===SUBJ&&run.l==l&&(run.res||[]).length;tok++;chips();
 $('main').innerHTML=`<div class="q panel ln"><h2>Learn ${n==N?`the ${n}`:n} word${n==1?'':'s'} first</h2><p>The ${LN(l)} check only asks words that you saw in <b>Learn</b>. ${n==N?'You did not start this lesson yet.':`You learned ${N-n} of ${N} words.`}${half?' Your answers in the check are saved.':''}</p>
 <div class="row ln-end"><button type="button" class="btn ln-go" id="lcl">Learn ${n==1?'it':'them'} now</button><button type="button" class="btn alt" id="lcb">All quizzes</button></div>
 <div class="ln-list">${L.map(w=>`<div><button type="button" class="ib" data-say="${esc(w.h)}" aria-label="Listen to ${esc(w.h)}">▶</button><span class="zh">${esc(w.h)}</span><span class="py2">${esc(w.p)}</span><span class="we">${esc(w.e)}</span></div>`).join('')}</div></div>`;
 $('main').onclick=e=>{const b=e.target.closest('[data-say]');if(b)speak(b.dataset.say)};
 $('lcl').onclick=()=>{queue=null;TQ=null;LQ=null;setView('learn');lesson=l;render()};$('lcb').onclick=()=>{lesson=0;render()};window.scrollTo(0,0)}
function renderLC(){const n=qz.list.length;if(qz.i>=n)return endLC();
 const w=qz.list[qz.i],full=lnFind(w.h)||w,ST=lcSteps();if(!qz.c||qz.c.w!==w)qz.c={w,k:0,a:{},O:null};
 const c=qz.c,k=ST[c.k],nx=()=>{qz.i++;qz.c=null;tok++;renderLC();window.scrollTo(0,0)};
 if(k&&k!='t'&&!c.O)c.O=mkOpts(full,k=='l'?'h':k);
 const show=c.k>0||k!='l',mk1=s=>c.a[s]==null?'':`<span class="${c.a[s]===1?'y':'n'}">${c.a[s]===1?'✓':c.a[s]?'💡':'✗'} ${s=='l'?'Listening':s=='e'?'Meaning':'Pinyin'}</span>`;
 const py=c.a.p!=null||c.a.t!=null,en=c.a.e!=null,all=!k,ok=all&&ST.every(s=>c.a[s]===1),hn=all&&!ok&&ST.every(s=>c.a[s]);
 $('main').innerHTML=`<div class="q panel ln lcq"><div class="ln-top"><button type="button" class="linkbtn" id="lcx">‹ Stop</button><b>${LN(qz.lc)} check</b><span>word ${qz.i+1}/${n}</span></div><div class="prog"><i style="width:${qz.i/n*100}%"></i></div>
 <div class="lcw">${show?`<div class="big zh">${esc(w.h)}</div>`:''}${py?`<div class="py ln-py">${esc(w.p)}</div>`:''}${en?`<div class="ln-en">${esc(w.e)}</div>`:''}<div class="lcm">${ST.map(mk1).join('')}</div></div>
 ${all?`<div class="after ln-a ${ok?'y':'n'}"><b>${ok?'✓ Remembered':hn?'💡 Right, but with a hint. The word stays in Learn.':'✗ This word goes back to Learn'}</b><div class="row"><button type="button" class="btn alt" data-say="${esc(w.h)}">▶ Listen</button><button type="button" class="btn ln-go" id="nx">${qz.i+1<n?'Next word':'See the result'}</button></div></div>`
 :k=='t'?`<p class="ask">Type the pinyin, with the tones</p><form class="pyrow" id="pf"><input id="pin" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="hǎo or hao3" aria-label="Pinyin"><button class="btn">Check</button></form><div class="row lcton">${['ā 1','á 2','ǎ 3','à 4'].map((t,i)=>`<button type="button" class="btn alt sm" data-tn="${i+1}">${t}</button>`).join('')}</div><div class="msg" id="msg"></div>`
 :`<p class="ask">${LNASK[k]}</p>${k=='l'?lnSay(w.h,1):''}${optHtml(c.O)}`}
 ${all?'':'<div id="hb"></div><button type="button" class="linkbtn ln-idk" data-idk="1">I don’t know</button>'}</div>`;
 const put=v=>{c.a[k]=v?(c.hint?2:1):0;c.hint=0;c.k++;c.O=null;
  if(c.k>=ST.length){const r={w,ok:ST.every(s=>c.a[s]===1)};ST.forEach(s=>r[s]=c.a[s]===1);qz.res.push(r);lcSave(w,r)}
  renderLC();const y=c.k>=ST.length;if(y||k=='l')speak(w.h,false,true);
  if(y&&qz.res[qz.res.length-1].ok){const t=tok;setTimeout(()=>{if(t===tok&&view=='quiz'&&qz&&qz.c===c)nx()},1200)}};
 const wrongPause=(b)=>{$('main').querySelectorAll('[data-lo]').forEach(x=>{x.disabled=true;if(+x.dataset.lo==c.O.a)x.classList.add('ok')});if(b)b.classList.add('no')};
 $('main').onclick=e=>{const b=e.target.closest('button');if(!b||b.disabled)return;const d=b.dataset;
  if(d.say){speak(d.say,!!d.slow);return}
  if(b.id=='nx'){nx();return}
  if(b.id=='lcx'){qz=null;render();return}
  if(d.tn){const I=$('pin');I.value=pyTone(I.value,+d.tn);I.focus();return}
  if(c.busy||!k)return;
  if(d.idk||d.lo!=null){const good=!d.idk&&+d.lo===c.O.a;if(k=='t'){put(false);return}
   c.busy=1;wrongPause(good||d.idk?null:b);const t=tok;setTimeout(()=>{c.busy=0;if(t===tok&&qz&&qz.c===c)put(good)},good?350:1100)}};
 if($('pf')){$('pf').onsubmit=e=>{e.preventDefault();const r=pyCheck($('pin').value,pySyl(w.h,w.p));if(r.empty){say('Type the pinyin first.','no');return}put(!!r.ok)};$('main').querySelectorAll('[data-tn]').forEach(b=>b.onpointerdown=e=>e.preventDefault());if(!matchMedia('(max-width:600px)').matches||c.typed)$('pin').focus()}
 if(k){const sy=pySyl(w.h,w.p);hintUI(k=='t'?[sy&&sy.length?()=>({t:hTones(sy).t.replace(' Listen again.','')}):null,()=>({t:'Listen to the word.',say:1})]:hWord(full,k),{a:c.O?c.O.a:-1,used:()=>{c.hint=1},say:()=>speak(w.h)})}
 if($('nx'))$('nx').focus({preventScroll:true});
 if(k=='l')speak(w.h)}
function endLC(){
 const R=qz.res,n=R.length,ok=R.filter(r=>r.ok).length,l=qz.lc,miss=R.filter(r=>!r.ok).map(r=>r.w.h),ST=lcSteps(),nm={l:'Listening',p:'Pinyin',t:'Pinyin',e:'Meaning'};
 lcClear();planDoneKey(SUBJ+':lc:'+l);
 const key=LCK(l),pb=prog[key]||{};pb.b=Math.max(pb.b||0,ok);pb.last=ok;prog[key]=pb;save();meter();
 $('main').innerHTML=`<div class="q panel ln"><h2>${LN(l)} check</h2><div class="score">${ok}/${n}</div><p>${ok==n?'You remember every word in this lesson. 很好！':`${n-ok} word${n-ok>1?'s go':' goes'} back to Learn.`}</p>
 <div class="row ln-end">${miss.length?`<button class="btn" id="fix">Learn the missed words (${miss.length})</button>`:''}<button class="btn alt" id="again">Take the check again</button><button class="btn alt" id="back">All quizzes</button><button type="button" class="linkbtn" id="wt">Optional: write these words from memory</button></div>
 <div style="overflow-x:auto"><table class="lct"><thead><tr><th>Word</th>${ST.map(s=>`<th>${nm[s]}</th>`).join('')}</tr></thead><tbody>${R.slice().sort((a,b)=>a.ok-b.ok).map(r=>`<tr><td><span class="zh">${esc(r.w.h)}</span> <span class="py2">${esc(r.w.p)}</span><small>${esc(r.w.e)}</small></td>${ST.map(s=>`<td style="color:var(${r[s]?'--ok':'--bad'})">${r[s]?'✓':'✗'}</td>`).join('')}</tr>`).join('')}</tbody></table></div><div class="row"></div></div>`;
 addFb(SUBJ+':lc:'+l,SUBJ_INFO[SUBJ].e+' · '+LN(l)+' lesson check');$('main').onclick=null;
 $('again').onclick=()=>startLC(l,true);$('back').onclick=()=>{qz=null;renderQuiz()};$('wt').onclick=()=>startWT(l);
 if($('fix'))$('fix').onclick=()=>learnQueue(miss)}
/* Enter / → = the main button in Learn */
document.addEventListener('keydown',e=>{if(view!='learn'||!LQ||e.target.closest('input,textarea,button,#xs'))return;
 if(LQ.ph=='test'&&LQ.cur&&LQ.cur.st==null){const i='1234'.indexOf(e.key);const b=$('main').querySelector(`[data-lo="${i}"]`);if(i>=0&&b&&!b.disabled)lnAnswer(i);return}
 if(e.key=='Enter'||e.key=='ArrowRight'){const b=$('main').querySelector('.ln-go');if(b)b.click()}});

/* ================= WRITING · 写字: a separate, optional section to master the hanzi by hand ================= */
let WMODE='hub';   // 'hub' = overview · 'go' = practice; the test runs in qz.wt
const WTK=l=>'#wt'+SUBJ+l;
function goWrite(l,h){qz=null;mk=null;queue=null;TQ=null;lesson=l;cur=h||null;setView('write');render()}
const WRULE=[['十','Horizontal first, then vertical'],['人','Left-falling first, then right-falling'],['三','From top to bottom'],['你','From left to right'],['月','Outside first, then inside'],['国','Fill the box, then close it'],['小','Middle first, then the two sides'],['中','A line that cuts through comes last']];
function renderWriteHub(){
 const P=LS().map(l=>{const w=W.filter(x=>x.l==l);return{l,n:w.length,d:w.filter(x=>isDone(x.h)).length,b:(prog[WTK(l)]||{}).b}}),N=P.reduce((a,x)=>a+x.n,0),D=P.reduce((a,x)=>a+x.d,0),nx=P.find(x=>x.d<x.n);
 const ch=[...new Set(W.flatMap(w=>[...w.h].filter(isH)))],cd=new Set(W.filter(w=>isDone(w.h)).flatMap(w=>[...w.h].filter(isH))),G=HS(SUBJ)&&(DATA[SUBJ]||{}).GUIDE,hw=G&&G.write&&G.write[1];
 const tp=TOPICS.map(t=>[t,LIB.filter(w=>w.k==t[0]&&W.some(x=>x.h==w.h)).length]).filter(x=>x[1]);
 $('main').innerHTML=`<section class="hero wh-hero"><div><p class="eyebrow">Writing · 写字 · ${esc(SUBJ_INFO[SUBJ].e)}</p><h2>Master the hanzi by hand</h2>
 <p>${hw?`HSK ${G.level} asks for <b>${G.write[1]} characters</b> by hand. The other words you only need to recognise.`:'This section is <b>optional</b>. Your revision plan does not need it: use <b>Learn</b> for listening, hanzi, pinyin and meaning. Come here when you want to write the characters well.'}</p>
 <div class="ln-sum"><b>${cd.size}</b> of ${ch.length} characters · <b>${D}</b> of ${N} words written</div><i class="bar2"><i style="width:${N?D/N*100:0}%"></i></i>
 <div class="row" style="margin-top:14px">${nx?`<button type="button" class="btn big" data-wh="p:${nx.l}">${D?'Continue':'Start'}: ${LN(nx.l)}</button>`:'<b>You wrote every word. 太棒了！</b>'}</div></div></section>
 <section class="panel"><h3 style="margin-top:0">3 steps for each word</h3><ol class="wh-st"><li><b>Watch</b><span>The strokes are drawn in the right order.</span></li><li><b>Trace</b><span>Write over the grey guide, stroke by stroke.</span></li><li><b>From memory</b><span>The guide disappears for the last 2 tries.</span></li></ol>${repsBar()}</section>
 <section class="panel"><h3 style="margin-top:0">Choose a ${HS(SUBJ)?'unit':'lesson'}</h3><div class="whg">${P.map(x=>`<div class="whc${x.d==x.n?' full':''}"><b>${LN(x.l)}${x.d==x.n?' ✓':''}</b><span class="zh">${esc(TITLES[x.l][0])}</span><i class="bar2"><i style="width:${x.n?x.d/x.n*100:0}%"></i></i><small>${x.d}/${x.n} written${x.b!=null?' · from memory '+x.b+'/'+x.n:''}</small><div class="row"><button type="button" class="btn sm" data-wh="p:${x.l}">Practise</button><button type="button" class="btn sm alt" data-wh="t:${x.l}">From memory</button></div></div>`).join('')}</div></section>
 ${tp.length?`<section class="panel"><h3 style="margin-top:0">Or choose a topic</h3><div class="tchips">${tp.map(([t,n])=>`<button type="button" class="tchip" data-wh="k:${t[0]}">${emo(t[1])} ${esc(t[2])} <b>${n}</b></button>`).join('')}</div></section>`:''}
 <section class="panel"><h3 style="margin-top:0">Stroke order: 8 rules</h3><p class="tip">Tap a character to see its strokes.</p><div class="whr">${WRULE.map(([c,t],i)=>S[c]?`<button type="button" data-wh="r:${i}"><i id="whr${i}"></i><span>${t}</span></button>`:'').join('')}</div></section>`;
 const wr={};WRULE.forEach(([c],i)=>{const d=$('whr'+i);if(d)wr[i]=HanziWriter.create(d,c,{width:84,height:84,padding:6,charDataLoader:(x,f)=>f(S[x]),strokeColor:color('--ink'),outlineColor:color('--ghost'),delayBetweenStrokes:250,showCharacter:true})});
 $('main').onclick=e=>{const b=e.target.closest('[data-wh]');if(!b)return;const [a,x]=b.dataset.wh.split(':');
  if(a=='p')goWrite(+x);else if(a=='t')startWT(+x);else if(a=='k')tWrite(x);else if(a=='r'&&wr[x])wr[x].animateCharacter()}}
const wBack=()=>`<p class="wback"><button type="button" class="linkbtn" data-wback>‹ All writing</button> <b>${esc(queue?(TQ&&TQ.q===queue?TQ.label:'My mistakes'):lesson?LN(lesson):'All words')}</b></p>`;
document.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('[data-wback]')){qz=null;queue=null;lesson=0;WMODE='hub';view='write';render()}});
/* writing practice with only the words of one topic */
function tWrite(k){const hs=[...new Set(LIB.filter(w=>w.k==k&&W.some(x=>x.h==w.h)).map(w=>w.h))];if(!hs.length)return;queue=hs;TQ={q:queue,label:TOPIC[k][2]};cur=hs[0];setView('write');render()}
/* test: see the meaning and the pinyin, write the characters with no help */
function startWT(l,fresh){setView('write');lesson=l;queue=null;qz=null;chips();if(!fresh&&lcAsk(l,1))return;const s=new Set();
 qz={lc:l,wt:1,list:shuffle(W.filter(w=>w.l==l&&!s.has(w.h)&&s.add(w.h))),i:0,res:[]};lcStore();tok++;renderWT();window.scrollTo(0,0)}
function renderWT(){const n=qz.list.length;if(qz.i>=n)return endWT();
 const w=qz.list[qz.i],k=[...w.h].length;
 $('main').innerHTML=`<div class="q panel nohint ln wt"><div class="ln-top"><button type="button" class="linkbtn" data-wback>‹ Stop</button><b>${LN(qz.lc)} from memory</b><span>word ${qz.i+1}/${n}</span></div><div class="prog"><i style="width:${qz.i/n*100}%"></i></div>
 <p class="ask">Write this word:</p><div class="en wt-en">${esc(w.e)}</div><div class="py ln-py">${esc(w.p)}</div>${lnSay(w.h)}
 <p class="lab">${k} character${k>1?'s':''}</p><div class="boxes" id="bx"></div>
 <div class="msg" id="msg"></div><div class="row" style="justify-content:center"><button class="btn alt" id="idk">I don’t know, show me</button></div><div id="aft"></div></div>`;
 const t=++tok,box=$('bx'),mkW=o=>{const x=makeWriters(box,w.h,boxSize(box,bxOne(k)?1:k),{outline:o});bxSetup(k);return x},ws=mkW(false);let left=k,mh=0,end=false;
 const fin=gave=>{if(end)return;end=true;const ok=!gave&&mh<=k;qz.res.push({w,ok,mh});if(ok){const p=lnRec(w.h);p.k=1;if(!p.v&&!p.vm){p.v=Date.now();p.va=1;p.vm=1}save()}lcStore();$('idk').hidden=true;
  $('aft').innerHTML=`<div class="after ln-a ${ok?'y':'n'}"><b>${ok?'✓ Written from memory':'✗ Practise this word again'}</b><div>${gave?'':mh+' wrong stroke'+(mh==1?'':'s')+' · '}<span class="zh">${esc(w.h)}</span></div><div class="row"><button class="btn ln-go" id="nx">${qz.i+1<n?'Next word':'See the result'}</button></div></div>`;
  $('nx').onclick=()=>{qz.i++;renderWT();window.scrollTo(0,0)};$('nx').focus()};
 ws.forEach((x,xi)=>x.quiz({showHintAfterMisses:false,highlightOnComplete:true,onMistake:()=>{if(t===tok)mh++},onComplete:()=>{if(t!==tok)return;bxDone(xi);if(--left===0)fin(false)}}));
 $('main').onclick=e=>{const b=e.target.closest('[data-say]');if(b)speak(b.dataset.say,!!b.dataset.slow)};
 $('idk').onclick=async()=>{if(end)return;ws.forEach(x=>{try{x.cancelQuiz()}catch(e){}});fin(true);const w2=mkW(true);await animateAll(w2,tok);bxShow(0)}}
function endWT(){const R=qz.res,n=R.length,ok=R.filter(r=>r.ok).length,l=qz.lc,miss=R.filter(r=>!r.ok).map(r=>r.w.h),pb=prog[WTK(l)]||{};lcClear(1);pb.b=Math.max(pb.b||0,ok);pb.last=ok;prog[WTK(l)]=pb;save();
 $('main').innerHTML=`${wBack()}<div class="q panel ln"><h2>${LN(l)} · written from memory</h2><div class="score">${ok}/${n}</div><p>${ok==n?'You can write every word of this lesson. 太棒了！':`${n-ok} word${n-ok>1?'s':''} to practise again.`}</p>
 <div class="row ln-end">${miss.length?`<button class="btn" id="fix">Practise writing the missed words (${miss.length})</button>`:''}<button class="btn alt" id="again">Try again</button></div>
 <div class="ln-list">${R.map(r=>`<div class="${r.ok?'':'m'}"><span class="${r.ok?'y':'n'}">${r.ok?'✓':'✗'}</span><span class="zh">${esc(r.w.h)}</span><span class="py2">${esc(r.w.p)}</span><span class="we">${esc(r.w.e)}</span></div>`).join('')}</div><div class="row"></div></div>`;
 addFb(SUBJ+':write:'+l,SUBJ_INFO[SUBJ].e+' · '+LN(l)+' writing test');$('main').onclick=null;
 $('again').onclick=()=>startWT(l,true);
 if($('fix'))$('fix').onclick=()=>{miss.forEach(h=>{const p=prog[h];if(p){delete p.k;if(isDone(h))p.r=Math.max(0,tgt(h)-3)}});save();queue=miss.slice();TQ={q:queue,label:'To write again'};cur=queue[0];qz=null;setView('write');render()}}
/* while studying: no banner, no lesson chips, and on phones no header, so that the whole word fits on the screen */
new MutationObserver(()=>{const m=$('main'),c=document.body.classList;c.toggle('focus',!!m.querySelector('.ln,.lay,.q .opts,.r2'));c.toggle('focus-q',!!m.querySelector('.ln')&&!m.querySelector('.ln-end'))}).observe($('main'),{childList:true});
lnMigrate();
