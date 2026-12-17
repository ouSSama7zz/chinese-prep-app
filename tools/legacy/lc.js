/* ---------- LESSON CHECK ---------- */
function lcBest(l){const b=(prog['#lc'+l]||{}).b;return b!=null?` · best ${b}/${W.filter(w=>w.l==l).length}`:''}
function startLC(l){view='quiz';document.querySelectorAll('nav button').forEach(x=>x.setAttribute('aria-current',x.dataset.v=='quiz'));
 qz={lc:l,list:shuffle(W.filter(w=>w.l==l)),i:0,res:[]};tok++;chips();renderLC()}
function renderLC(){
 const n=qz.list.length;if(qz.i>=n)return endLC();
 const w=qz.list[qz.i],k=[...w.h].length;
 $('main').innerHTML=`<div class="q panel"><div class="qh"><span>Lesson ${qz.lc} check · word ${qz.i+1} of ${n}</span><span>Remembered ${qz.res.filter(r=>r.ok).length}</span></div><div class="prog"><i style="width:${qz.i/n*100}%"></i></div>
 <p class="ask">Write this word in Chinese:</p><div class="en" style="font-size:30px;font-weight:800;text-align:center">${esc(w.e)}</div>
 <p class="lab">1. Characters (${k} character${k>1?'s':''})</p><div class="boxes" id="bx"></div>
 <p class="lab">2. Pinyin</p><form class="pyrow" id="pf"><input id="pin" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="pinyin with tones"><button class="btn" id="chk">Check</button></form>
 <div class="msg" id="msg"></div><div class="row" style="justify-content:center"><button class="btn alt" id="idk">I don't know — show me</button></div><div id="aft"></div></div>`;
 const t=++tok,box=$('bx'),ws=makeWriters(box,w.h,boxSize(box,k),{outline:false});
 const st={h:false,p:null,mh:0,gave:false,end:false};let left=k;
 const fin=()=>{if(st.end||!(st.h&&st.p!==null))return;st.end=true;
  const hok=!st.gave&&st.mh<=k,pok=st.p===true,ok=hok&&pok;qz.res.push({w,ok,hok,pok,mh:st.mh});
  $('aft').innerHTML=`<div class="after"><b style="color:var(${ok?'--ok':'--bad'})">${ok?'Remembered.':'Not yet.'}</b> Characters ${hok?'✓':'✗'} · Pinyin ${pok?'✓':'✗'}<div style="margin-top:6px"><span class="zh" style="font-size:28px">${esc(w.h)}</span> <span class="py" style="font-size:20px">${esc(w.p)}</span> — ${esc(w.e)}</div><div class="row" style="margin-top:10px"><button class="btn alt" id="ls">Listen</button><button class="btn alt" id="ls2">Slow</button><button class="btn" id="nx">${qz.i+1<n?'Next word':'See result'}</button></div></div>`;
  $('ls').onclick=()=>speak(w.h);$('ls2').onclick=()=>speak(w.h,true);speak(w.h,false,true);
  $('nx').onclick=()=>{qz.i++;renderLC()};$('nx').focus()};
 ws.forEach(x=>x.quiz({showHintAfterMisses:false,highlightOnComplete:true,onMistake:()=>{if(t===tok)st.mh++},onComplete:()=>{if(--left===0&&t===tok){st.h=true;st.p===null?say(`Characters done (${st.mh} wrong stroke${st.mh==1?'':'s'}). Now the pinyin.`,st.mh<=k?'ok':'no'):fin()}}}));
 $('pf').onsubmit=e=>{e.preventDefault();if(st.p!==null||st.end)return;const v=checkPy($('pin').value,w);if(v=='empty'){say('Type the pinyin first.','no');return}
  st.p=v=='ok';$('pin').readOnly=true;$('pin').classList.add(st.p?'good':'badin');if(!st.h)say(st.p?'Pinyin correct. Now finish the characters.':'Pinyin not right. Now finish the characters.',st.p?'ok':'no');fin()};
 $('idk').onclick=async()=>{if(st.end)return;st.gave=true;st.h=true;if(st.p===null)st.p=false;ws.forEach(x=>{try{x.cancelQuiz()}catch(e){}});const w2=makeWriters(box,w.h,boxSize(box,k),{outline:true});fin();await animateAll(w2,tok)};
}
function endLC(){
 const R=qz.res,n=R.length,ok=R.filter(r=>r.ok).length,l=qz.lc,miss=R.filter(r=>!r.ok).map(r=>r.w.h);
 const key='#lc'+l,pb=prog[key]||{};pb.b=Math.max(pb.b||0,ok);pb.last=ok;prog[key]=pb;save();
 $('main').innerHTML=`<div class="q panel"><h2>Lesson ${l} check</h2><div class="score">${ok}/${n}</div><p>${ok==n?'You remember every word in this lesson.':`${n-ok} word${n-ok>1?'s':''} to practise again.`}</p>
 <div style="overflow-x:auto"><table><thead><tr><th>English</th><th>Hanzi</th><th>Pinyin</th><th>Characters</th><th>Pinyin</th></tr></thead><tbody>${R.map(r=>`<tr><td>${esc(r.w.e)}</td><td class="zh">${esc(r.w.h)}</td><td class="py" style="font-size:17px">${esc(r.w.p)}</td><td style="color:var(${r.hok?'--ok':'--bad'})">${r.hok?'✓':'✗'}</td><td style="color:var(${r.pok?'--ok':'--bad'})">${r.pok?'✓':'✗'}</td></tr>`).join('')}</tbody></table></div>
 <div class="row" style="margin-top:12px">${miss.length?'<button class="btn" id="fix">Write the missed words again</button>':''}<button class="btn alt" id="again">Retake Lesson ${l} check</button><button class="btn alt" id="back">All quizzes</button></div></div>`;
 $('again').onclick=()=>startLC(l);$('back').onclick=()=>{qz=null;renderQuiz()};
 if($('fix'))$('fix').onclick=()=>{queue=miss.slice();miss.forEach(h=>{const p=prog[h];if(p&&isDone(h))p.r=Math.max(0,tgt(h)-5)});save();meter();cur=queue[0];view='write';qz=null;document.querySelectorAll('nav button').forEach(x=>x.setAttribute('aria-current',x.dataset.v=='write'));render()};
}
