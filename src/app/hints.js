
/* ================= HINTS: tricks to find the word, one step at a time (quiz, Learn, lesson check, mocks) =================
   Asked for by the owner (29 Dec 2026): students cannot always hear the word well. A hint gives parts of the answer, never the whole answer.
   An answer with a hint is counted as right in quizzes and mocks (and marked "with a hint"), but the word is not memorized yet. */
const HT=/*TRICKS*/{};   // src/data/tricks.json: parts of a character (meaning part, sound part) or its picture
/* raise the volume of a computer-voice clip by g x 1.5 dB in its MP3 frames (MPEG-2 mono) */
function louder(b,g){if(!g)return b;try{const u=new Uint8Array(b),BR=[0,8,16,24,32,40,48,56,64,80,96,112,128,144,160,0],SR=[22050,24000,16000,0];let i=0;if(u[0]==73&&u[1]==68&&u[2]==51)i=10+(u[6]<<21|u[7]<<14|u[8]<<7|u[9]);
 while(i+13<u.length&&u[i]==255&&u[i+1]==0xF3&&u[i+3]>>6==3){const n=Math.floor(72000*BR[u[i+2]>>4]/SR[u[i+2]>>2&3])+(u[i+2]>>1&1),s=i+4;if(!(n>20))break;
  if((u[s+1]&127)<<5|u[s+2]>>3){const q=Math.min(255,((u[s+3]&3)<<6|u[s+4]>>2)+g);u[s+3]=u[s+3]&252|q>>6;u[s+4]=u[s+4]&3|(q&63)<<2}i+=n}
 return u}catch(e){return b}}
const HTONE=['light and short','ˉ high and flat','ˊ going up','ˇ down, then up','ˋ falling'];
const hZh=s=>`<span class="zh">${esc(s)}</span>`,hPyS=s=>`<span class="py2 hpy">${esc(s)}</span>`;
const hTones=sy=>({t:`${sy.length} syllable${sy.length>1?'s':''}: ${sy.map(s=>`<b>${HTONE[(pyRead(s).T[0]||[0,0])[1]]}</b>`).join(' + ')}. Listen again.`,say:1});
const hWordTones=w=>{const sy=pySyl(w.h,w.p);return sy&&sy.length&&sy.every(Boolean)?()=>hTones(sy):null};
const hPin=(w,say)=>()=>({t:`Pinyin: ${hPyS(w.p)}`,say});
/* the parts of the word: meaning of each character, then the parts of the characters */
function hTrick(w){const cs=[...w.h].filter(isH),L=[];
 if(cs.length>1){const own=lnSense(w),m=charMeans(w).map(s=>String(s||'').split(/[;,]/).map(a=>a.trim()).filter(a=>a&&!own.includes(a.replace(/^(to be|to|a|an|the)\s+/i,'').toLowerCase())).slice(0,2).join(', ')),x=[...w.h].map((c,i)=>isH(c)&&m[i]?`${hZh(c)} ${esc(m[i])}`:'').filter(Boolean);if(x.length>1)L.push(x.join(' + '))}
 [...new Set(cs)].filter(c=>HT[c]).slice(0,L.length?1:2).forEach(c=>L.push(`${hZh(c)}: ${esc(HT[c])}`));
 if(!L.length&&w.k&&TOPIC[w.k])L.push('Topic: '+esc(TOPIC[w.k][2]));
 return L.length?()=>({t:L.join('<br>')}):null}
const hCut={cut:1};
/* a question word tells you what kind of answer to look for */
const HQW=[['多少钱','how much money','a price: 块 or 元'],['什么时候','when','a time or a day'],['几点','what time','a time: … 点'],['几岁|多大','how old','an age: … 岁'],['为什么','why','a reason, often with 因为'],['怎么样','how is it','an opinion, for example 很好 or 不错'],['怎么','how','the way to do it'],['多少|几','how many','a number'],['谁','who','a person'],['哪儿|哪里','where','a place, often with 在 or 去'],['哪','which','one of a group, for example a country or a day'],['什么','what','a thing or a name'],['对不起','sorry','没关系 (it doesn’t matter)'],['谢谢','thank you','不客气 (you’re welcome)'],['吗','yes or no?','the same verb again, or 不 / 没'],['呢','and …?','the same information about another person']];
function hQWord(s){for(const [k,e,a] of HQW)for(const x of k.split('|'))if(s.includes(x))return()=>({t:`${hZh(x)} = ${esc(e)}. Look for ${esc(a)}.`});return null}
/* the 3 most useful words of a sentence, with pinyin and meaning */
const HSTOP=new Set([...'我你他她它您的是了在有不很也都吗呢吧这那和个一啊着过'].concat(['我们','你们','他们','这个','那个']));
let HWM=null;
function hWords(){if(HWM&&HWM.n===LIB)return HWM.m;const m=new Map();for(const k of [SUBJ,'C','R','S','L'])((DATA[k]||{}).LIB||[]).forEach(w=>{if(w.c!='ex'&&w.p&&!m.has(w.h))m.set(w.h,w)});HWM={n:LIB,m};return m}
function hKeys(s,not){const M=hWords(),out=[];for(let i=0;i<s.length;){let n=0;for(let l=Math.min(5,s.length-i);l>0;l--)if(M.has(s.slice(i,i+l))){n=l;break}if(n){const h=s.slice(i,i+n);if(!HSTOP.has(h)&&h!==not&&!out.some(w=>w.h==h))out.push(M.get(h))}i+=n||1}
 out.sort((a,b)=>b.h.length-a.h.length);return out.length?()=>({t:'Key words: '+out.slice(0,3).map(w=>`${hZh(w.h)} ${hPyS(w.p)} ${esc(w.e)}`).join(' · ')}):null}
/* steps for a word question: l = hear → hanzi, e = hanzi → meaning, h = meaning → hanzi, p = hanzi → pinyin */
function hWord(w,k){w=lnFind(w.h)||w;const sy=pySyl(w.h,w.p),py2=w.p&&sy;
 if(k=='l')return[hWordTones(w),hPin(w,1),hCut];
 if(k=='e')return[hPin(w,1),hTrick(w),hCut];
 if(k=='h')return[hPin(w,0),hTrick(w),hCut];
 return[py2&&sy.length&&sy[0]?()=>({t:`The first letter is <b>${esc([...sy[0]][0])}</b>. The tone mark is what you must hear.`}):null,()=>({t:'Listen to the word.',say:1}),hCut]}
/* show the button. steps: functions → {t: text, say: play the word} or hCut (removes wrong choices) */
function hintUI(steps,o){const host=$('hb');if(!host)return;steps=steps.filter(Boolean);let n=0;if(!steps.length)return;
 host.className='hint';host.innerHTML='<ol class="hl" aria-live="polite" hidden></ol><button type="button" class="hb"></button>';const B=host.lastChild,L=host.firstChild,lab=()=>{B.innerHTML=`<span aria-hidden="true">💡</span> ${n?'Another hint':'Hint'} <small>${steps.length-n} left</small>`};lab();
 B.onclick=e=>{e.stopPropagation();const s=steps[n++];o.used();let x;
  if(s===hCut){const W=[...$('main').querySelectorAll(o.sel||'.opt')].filter((b,i)=>i!==o.a&&!b.disabled),k=Math.floor(W.length*2/3)||1;shuffle(W).slice(0,k).forEach(b=>{b.disabled=true;b.classList.add('cut')});x={t:`${k} wrong answer${k>1?'s':''} removed.`}}
  else x=s();
  const li=document.createElement('li');li.innerHTML=x.t;L.hidden=false;L.appendChild(li);if(x.say&&o.say)o.say();
  const y=li.getBoundingClientRect().bottom-(innerHeight-(innerWidth>600?20:130));if(y>0)window.scrollBy(0,y);
  if(n>=steps.length)B.remove();else lab()}}
const hintOff=()=>{const b=$('hb');if(b){const x=b.querySelector('.hb');if(x)x.remove()}};
/* Comprehensive mock (BANK.MC) */
function hintsMC(it){const w=it.w&&lnFind(it.w),zh=(/bigc">([^<]*)</.exec(it.q)||[])[1]||'',au=(it.au||[]).map(a=>a[1]);
 if(it.p==1&&w)return hWord(w,'l');
 if(it.p==2){const py=(it.tx||'').replace(au[0]||'','').trim();return[hKeys(au[0]||''),py?()=>({t:'Pinyin: '+hPyS(py),say:1}):null,hCut]}
 if(it.p==3)return[hQWord(zh),it.tx?()=>({t:'They say: '+hZh(it.tx),say:1}):null,hCut];
 if(it.p==4&&w)return hWord(w,'e');
 if(it.p==5){const en=(it.x||'').split(' — ')[1];return[hKeys(zh,it.w),en?()=>({t:'The sentence means: '+esc(en)}):null,hCut]}
 if(it.p==6)return[hQWord(zh)||hKeys(zh),hCut];
 if(it.p==7&&w)return[()=>({t:'Listen to the word again.',say:1}),hCut];
 return[hCut]}
/* Reading mock (7 parts) */
function hintsR(it){const w=it.w&&lnFind(it.w);
 if(it.t=='tf'){const x=lnFind(it.h);return x?[hPin(x,1),hTrick(x)]:[()=>({t:'Pinyin: '+hPyS(it.x.split(' — ')[0].replace(it.h,'').trim())}),hKeys(it.h)]}
 if(it.t=='py')return[()=>({t:hTones(it.sy).t.replace(' Listen again.','')}),()=>({t:'It starts with: '+it.sy.map(s=>`<b>${esc([...s][0])}</b>…`).join(' ')})];
 if(it.t=='or')return[()=>({t:'Usual order: <b>who + when + where + verb + thing</b>. A question word stays in the place of its answer.'}),()=>({t:'The first word is '+hZh(it.tk[0])+'.'})];
 if(it.t=='pm')return[hKeys(it.h),hCut];
 if(it.t=='qa')return[it.flip?hKeys(it.q0):hQWord(it.q0)||hKeys(it.q0),hCut];
 if(it.t=='cl')return[hKeys(it.h,it.r),hCut];
 if(it.t=='rd'){const c=new Set([...(it.h+it.o[it.a])].filter(isH)),S=(it.tx.match(/[^。？！]+[。？！]?/g)||[it.tx]).map(s=>[s,[...new Set(s)].filter(x=>c.has(x)).length]).sort((a,b)=>b[1]-a[1])[0];return[hQWord(it.h)||hKeys(it.h),S?()=>({t:'Read this sentence again: '+hZh(S[0])}):null,hCut]}
 return[]}
