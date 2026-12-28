/* ---------- sign-up gate + usage tracking (website only) ---------- */
(function(){
 var API='/api/',TK='w15-tok',NM='w15-name',PD='w15-pend';
 var ls={g:function(k){try{return localStorage.getItem(k)}catch(e){return null}},s:function(k,v){try{localStorage.setItem(k,v)}catch(e){}},d:function(k){try{localStorage.removeItem(k)}catch(e){}}};
 var live=location.protocol=='https:'||location.protocol=='http:';
 function post(path,data,beacon){
  var b=JSON.stringify(data);
  if(beacon&&navigator.sendBeacon){try{if(navigator.sendBeacon(API+path,new Blob([b],{type:'text/plain'})))return Promise.resolve({status:204})}catch(e){}}
  return fetch(API+path,{method:'POST',headers:{'Content-Type':'application/json'},body:b,keepalive:true,credentials:'same-origin'})
   .then(function(r){return r.json().catch(function(){return{}}).then(function(j){j.status=r.status;return j})});
 }
 var last='';
 function track(ev,v,s){
  var t=ls.g(TK);if(!t||!live)return;
  v=v||'plan';s=s||ls.g('w15-subj')||'L';
  var k=v+'|'+s;if(ev=='view'&&k==last)return;last=k;
  post('track',{token:t,ev:ev,v:v,s:s},ev=='view').then(function(r){if(r.status==401){ls.d(TK);show('up')}}).catch(function(){});
 }
 // the app calls this from render() with its current section and subject
 window.__trk=function(v,s){track('view',v,s)};
 var MAILON=false; // reminder emails paused (24 Dec 2026), see CLAUDE.md
 // email for reminders: used by Dashboard → Reminders
 var MAILRE=/^[a-z0-9](?:[a-z0-9._%+-]{0,62}[a-z0-9])?@(gmail|outlook)\.com$/,MAILBAD='Please enter your Gmail or Outlook address. It must end with @gmail.com or @outlook.com.';
 function mailState(){var t=ls.g(TK);if(!t||!live)return Promise.resolve(null);return fetch(API+'email',{headers:{'x-token':t},cache:'no-store'}).then(function(r){return r.ok?r.json():null})}
 window.__mail={on:MAILON,state:mailState,set:function(v){v=String(v).trim().toLowerCase();if(!MAILRE.test(v))return Promise.resolve({error:MAILBAD});return post('email',{token:ls.g(TK),email:v})},off:function(o){return post('email',{token:ls.g(TK),off:!!o})}};
 // students who signed up before emails were needed: ask once. If the server does not answer, never block the app.
 function askMail(){if(!MAILON)return;mailState().then(function(s){if(s&&s.ready&&!s.has&&!box)show('mail')}).catch(function(){})}


 /* ---------- progress sync: the account remembers the student's progress on every phone ---------- */
 var SKIP={'w15-tok':1,'w15-name':1,'w15-pend':1,'w15-savedAt':1},lastSent=null,syncOn=false;
 function snap(){var o={};try{for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(/^(write15-|w15-)/.test(k)&&!SKIP[k])o[k]=localStorage.getItem(k)}}catch(e){}return o}
 function localAt(){return +ls.g('w15-savedAt')||0}
 function mergeProg(a,b,bNewer){var A,B;try{A=JSON.parse(a)||{};B=JSON.parse(b)||{}}catch(e){return bNewer?b:a}
  var o={},k;for(k in A)o[k]=A[k];
  for(k in B){var x=o[k],y=B[k];if(x===undefined){o[k]=y;continue}
   if(k.indexOf('#pt')==0&&x&&y&&typeof x=='object'&&typeof y=='object'){o[k]=bNewer?Object.assign({},x,y):Object.assign({},y,x);continue} // plan ticks: keep both
   if(x&&y&&typeof x=='object'&&typeof y=='object'&&!Array.isArray(x)&&!Array.isArray(y)&&('r' in x||'r' in y)){var w=(+y.r||0)>(+x.r||0)?y:x,z=w===y?x:y,m={},j;for(j in w)m[j]=w[j];if(!m.v&&z.v){m.v=z.v;if(z.va)m.va=z.va}if(z.k)m.k=z.k;if(z.vm)m.vm=z.vm;if(z.t)m.t=1;if(z.q)m.q=(m.q||0)|z.q;o[k]=m;continue} // words: keep the most writing tries, and everything that was learned on either phone
   if(Array.isArray(x)&&Array.isArray(y)){o[k]=y.length!=x.length?(y.length>x.length?y:x):(bNewer?y:x);continue} // mock history: keep the longer
   o[k]=bNewer?y:x}
  return JSON.stringify(o)}
 function merge(loc,srv,srvNewer){var out={},k;for(k in loc)out[k]=loc[k];
  for(k in srv){if(!(k in out)){out[k]=srv[k];continue}if(out[k]===srv[k])continue;
   out[k]=k=='write15-v1'?mergeProg(out[k],srv[k],srvNewer):(srvNewer?srv[k]:out[k])}
  return out}
 function push(beacon){
  var t=ls.g(TK);if(!t||!live||!syncOn)return Promise.resolve(false);var s=snap(),j=JSON.stringify(s);if(j===lastSent)return Promise.resolve(true);
  var at=Date.now();ls.s('w15-savedAt',String(at));var b=JSON.stringify({token:t,data:s,savedAt:at});
  if(beacon&&navigator.sendBeacon&&b.length<60000){try{if(navigator.sendBeacon(API+'progress',new Blob([b],{type:'text/plain'}))){lastSent=j;return Promise.resolve(true)}}catch(e){}}
  return fetch(API+'progress',{method:'POST',headers:{'Content-Type':'application/json'},body:b,keepalive:b.length<60000})
   .then(function(r){if(r.status==204){lastSent=j;return true}if(r.status==401){ls.d(TK);show('in')}return false}).catch(function(){return false});
 }
 function pull(){
  var t=ls.g(TK);if(!t||!live)return Promise.resolve();
  return fetch(API+'progress',{headers:{'x-token':t},cache:'no-store'}).then(function(r){
   if(r.status==401){ls.d(TK);show('in');return}
   if(!r.ok)throw 0;
   return r.json().then(function(d){
    var loc=snap(),srv=d&&d.data;
    if(srv&&typeof srv=='object'){
     var srvNewer=(d.savedAt||0)>localAt(),m=merge(loc,srv,srvNewer),changed=JSON.stringify(m)!==JSON.stringify(loc);
     if(changed){for(var k in m)ls.s(k,m[k])}
     if(srvNewer)ls.s('w15-savedAt',String(d.savedAt));
     lastSent=JSON.stringify(srv); // anything this phone has that the account lacks is sent next
     var key='w15-pulled-'+d.savedAt,seen=false;try{seen=sessionStorage.getItem(key)}catch(e){}
     if(changed&&!seen){try{sessionStorage.setItem(key,'1');sessionStorage.setItem('w15-restored','1')}catch(e){}location.reload();return}
    }
   });
  }).catch(function(){}).then(function(){if(!syncOn){syncOn=true;setInterval(function(){push(false)},20000);push(false)}});
 }
 document.addEventListener('visibilitychange',function(){if(document.visibilityState=='hidden')push(true)});
 window.addEventListener('pagehide',function(){push(true)});
 function toast(msg){var d=document.createElement('div');d.className='gate-toast';d.setAttribute('role','status');d.textContent=msg;document.body.appendChild(d);setTimeout(function(){d.remove()},4000)}
 try{if(sessionStorage.getItem('w15-restored')){sessionStorage.removeItem('w15-restored');setTimeout(function(){toast('Your saved progress is back ✓')},800)}}catch(e){}

 /* ---------- "How was this part?" — send to /api/feedback, queue when offline ---------- */
 var FQ='cfb-queue';
 function fbSend(d){var t=ls.g(TK);if(!t||!live)return Promise.resolve(false);
  return fetch(API+'feedback',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(Object.assign({token:t},d))})
   .then(function(r){if(r.status==204)return true;if(r.status==400)return true; /* invalid: drop it */ throw 0})}
 function fbQueue(){var q=[];try{q=JSON.parse(ls.g(FQ))||[]}catch(e){}return q}
 window.__fb=function(d){return fbSend(d).catch(function(){var q=fbQueue();q.push(d);ls.s(FQ,JSON.stringify(q.slice(-20)));return false})};
 function fbFlush(){var q=fbQueue();if(!q.length)return;ls.d(FQ);q.forEach(function(d){window.__fb(d)})}
 var box=null,mode='up';
 function esc(s){return String(s).replace(/[&<>"']/g,function(c){return'&#'+c.charCodeAt(0)+';'})}
 var WXRE=/^[A-Za-z0-9_\-.+]{3,40}$/;
 function show(m){
  if(m)mode=m;
  if(!box){box=document.createElement('div');box.className='gate';box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');box.setAttribute('aria-labelledby','gt-h');document.body.appendChild(box);document.documentElement.classList.add('gated')}
  var up=mode=='up',ml=mode=='mail';
  var LAO=new Date()>=new Date(2027,0,1);try{if(sessionStorage.getItem('cpa-preview')=='1')LAO=true}catch(e){}
  box.innerHTML='<div class="gate-page"><div class="gate-brand"><img class="gate-logo" src="brand/icon-192.png" alt="My-Laoshi" width="56" height="56"><div>'+(LAO?'<b>My-Laoshi</b><small>我的老师 · HSK 1–4 · Library · Plan · Mock tests</small>':'<b>中文 Exam prep</b><small>Listening · Speaking · Reading · Comprehensive</small>')+'</div></div>'+
   '<form class="gate-card" novalidate>'+(ml?'':'<div class="gate-tabs" role="tablist"><button type="button" role="tab" data-m="up" aria-selected="'+up+'">Sign up</button><button type="button" role="tab" data-m="in" aria-selected="'+!up+'">Log in</button></div>')+
   (ml?'<h2 id="gt-h">Add your email</h2><p class="gate-sub">Hi '+esc(ls.g(NM)||'')+'! The app can now remind you of your exams: 4 days before, 1 day before, and when you miss your plan.</p>'
   :up?'<h2 id="gt-h">Create your account</h2><p class="gate-sub">First time here? Enter your name, WeChat ID and email once.</p>'+
    '<label>Your name<input name="name" autocomplete="name" maxlength="40" placeholder="e.g. Oussama Ziane" value="'+esc(ls.g(NM)||'')+'"></label>'
   :'<h2 id="gt-h">Welcome back</h2><p class="gate-sub">Already signed up, on this or another phone? Enter your WeChat ID and email.</p>')+
   (ml?'':'<label>WeChat ID<input name="wechat" autocomplete="username" autocapitalize="off" spellcheck="false" maxlength="40" placeholder="e.g. oussama_2007"></label>'+
   '<p class="gate-help">Find it in WeChat → Me → under your name (微信号).</p>')+
   '<label>Email<input name="email" type="email" inputmode="email" autocomplete="email" autocapitalize="off" spellcheck="false" maxlength="80" required placeholder="name@gmail.com"></label>'+
   '<p class="gate-help">Only <b>@gmail.com</b> or <b>@outlook.com</b>. '+(up||ml?'Check the spelling: you need it to log in on a new phone.':'No email in your account yet? The one you enter here is saved.')+'</p>'+
   (up?'<label class="gate-ok"><input type="checkbox" name="consent"> <span>I agree that the app saves my name, WeChat ID, email, study progress, notes and study time, '+(MAILON?'to keep my progress, to see how the app is used, and to send me exam and study reminders (sent with the email service Brevo). They are not used for anything else. I can turn the emails off in the Dashboard.':'to log me in, to keep my progress and to see how the app is used. They are not used for anything else.')+' To delete my data, I message the class study commissioner.</span></label>'
   :ml?'<p class="gate-help">Used only for reminders and to log in. Emails are sent with the service Brevo. Turn them off any time in Dashboard → Reminders.</p>':'')+
   '<p class="gate-err" role="alert" hidden></p><button class="btn" type="submit">'+(ml?'Save my email':up?'Create account':'Log in')+'</button>'+
   (ml?'':'<p class="gate-switch">'+(up?'Already have an account? <button type="button" class="linkbtn" data-m="in">Log in</button>':'New here? <button type="button" class="linkbtn" data-m="up">Sign up</button>')+'</p>')+'</form>'+
   '<p class="gate-foot">JUFE · Jiangxi University of Finance and Economics</p></div>';
  var f=box.querySelector('form'),err=box.querySelector('.gate-err'),btn=f.querySelector('button[type=submit]');
  box.querySelectorAll('[data-m]').forEach(function(x){x.onclick=function(){if(x.dataset.m!=mode)show(x.dataset.m)}});
  setTimeout(function(){try{(ml?f.email:up?f.elements.name:f.wechat).focus()}catch(e){}},50);
  f.addEventListener('submit',function(e){
   e.preventDefault();err.hidden=true;
   var mail=f.email.value.trim().toLowerCase();
   if(ml){
    if(!MAILRE.test(mail)){err.textContent=MAILBAD;err.hidden=false;return}
    btn.disabled=true;btn.textContent='Saving…';
    window.__mail.set(mail).then(function(r){if(r.ok){done();toast('Email saved ✓ Reminders are on');return}if(r.status==400||r.status==429){err.textContent=r.error;err.hidden=false;btn.disabled=false;btn.textContent='Save my email';return}throw 0}).catch(function(){done()}); // server problem: ask again at the next visit
    return}
   var d={wechat:f.wechat.value.replace(/\s+/g,''),email:mail},bad='';
   if(up){d.name=f.elements.name.value.trim();d.consent=f.consent.checked;bad=d.name.length<2?'Please enter your name.':''}
   if(!bad&&!WXRE.test(d.wechat))bad='Please enter a valid WeChat ID (letters, numbers, _ or -).';
   if(!bad&&!MAILRE.test(mail))bad=MAILBAD;
   if(!bad&&up&&!d.consent)bad='Please tick the box to agree.';
   if(bad){err.textContent=bad;err.hidden=false;return}
   var label=btn.textContent;btn.disabled=true;btn.textContent=up?'Creating…':'Logging in…';
   post(up?'register':'login',d).then(function(r){
    if(r.status==200&&r.token){ls.s(TK,r.token);ls.s(NM,r.name);ls.d(PD);done();track('open');pull();return}
    if(r.status==400||r.status==404||r.status==409||r.status==429){err.textContent=r.error||'Please check your details.';err.hidden=false;btn.disabled=false;btn.textContent=label;return}
    throw 0;
   }).catch(function(){ // server unreachable: never lock a student out, finish it on the next visit
    ls.s(PD,JSON.stringify({m:up?'register':'login',d:d}));if(d.name)ls.s(NM,d.name);done();
   });
  });
 }
 function done(){if(box){box.remove();box=null}document.documentElement.classList.remove('gated');who()}
 function who(){
  var c=document.querySelector('footer.credits');if(!c)return;var w=c.querySelector('.who');
  var n=ls.g(NM);if(!n||!(ls.g(TK)||ls.g(PD))){if(w)w.remove();return}
  if(!w){w=document.createElement('p');w.className='who';c.insertBefore(w,c.firstChild)}
  w.innerHTML='Logged in as <b>'+esc(n)+'</b> · <button type="button" class="linkbtn">Log out</button>';
  w.querySelector('button').onclick=function(){
   var btn=this;btn.disabled=true;btn.textContent='Saving…';
   (syncOn?push(false):Promise.resolve(false)).then(function(ok){
    if(!ok&&!confirm('Your latest progress could not be saved online (no connection?). Log out anyway? It will be removed from this phone.')){btn.disabled=false;btn.textContent='Log out';return}
    var s=snap();for(var k in s)ls.d(k);ls.d('w15-savedAt');ls.d('cpa-me');ls.d(TK);ls.d(PD);ls.d(NM);location.reload()});
  };
 }
 if(!live)return; // opened as a local file: no server, no sign-up
 if(ls.g(TK)){who();track('open');pull();askMail();setTimeout(fbFlush,3000)}
 else if(ls.g(PD)){ // signed up / logged in while offline: retry quietly
  who();var p=null;try{p=JSON.parse(ls.g(PD))}catch(e){}
  if(p&&!p.m)p={m:'register',d:p};
  if(p)post(p.m,p.d).then(function(r){if(r.status==200&&r.token){ls.s(TK,r.token);ls.s(NM,r.name);ls.d(PD);who();track('open');pull()}else if(r.status==400||r.status==404||r.status==409){ls.d(PD);show(p.m=='login'||r.status==409?'in':'up')}}).catch(function(){});
 }
 else show();
})();
