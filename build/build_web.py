"""Step 2 of the build: dist/artifact/index.html -> index.html at the repo root (the website Vercel serves).
It inlines the data files, Hanzi Writer, icons and fonts, swaps Claude-only features for web ones,
adds the sign-up gate (src/app/gate.js/.css), and points audio at /audio (already in the repo).
Run:  python build/build_web.py   (or just: python build/build.py)"""
import base64, json, os, re, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + os.sep
D = ROOT + 'src/data/'; V = ROOT + 'src/vendor/'; APP = ROOT + 'src/app/'
t = open(ROOT + 'dist/artifact/index.html', encoding='utf-8').read()
def R(a, b, n=1):
    global t
    c = t.count(a); assert c == n, (a[:80], c); t = t.replace(a, b)

# 1) fonts: remove Google Fonts, embed local subsets
t = re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*', '', t)
t = re.sub(r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\s*', '', t)
t = re.sub(r'<link href="https://fonts\.googleapis\.com/css2[^"]*" rel="stylesheet">\s*', '', t)
assert 'fonts.googleapis' not in t
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
F = V + 'fonts/'
ff = ''
for w in ('400', '600', '800'):
    ff += f"@font-face{{font-family:Figtree;font-style:normal;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b64(F + f'figtree-latin-{w}-normal.woff2')}) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}}\n"
    ff += f"@font-face{{font-family:Figtree;font-style:normal;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b64(F + f'figtree-latin-ext-{w}-normal.woff2')}) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}}\n"
for w in ('400', '500', '700'):
    ff += f"@font-face{{font-family:'Noto Sans SC';font-style:normal;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b64(F + f'notosc-{w}.woff2')}) format('woff2')}}\n"
R('<style>', '<style>\n' + ff, 1) if t.count('<style>') == 1 else None
if ff not in t:
    i = t.index('<style>'); t = t[:i] + '<style>\n' + ff + '</style>\n' + t[i:]

# 2) Hanzi Writer + icons inline
hw = open(V + 'hw.js', encoding='utf-8').read()
R('<script src="https://cdn.jsdelivr.net/npm/hanzi-writer@3.7.3/dist/hanzi-writer.min.js"></script>', '<script>\n' + hw.replace('</script', '<\\/script') + '\n</script>')
ic = open(V + 'icons.js', encoding='utf-8').read()
m = re.search(r'<script src="icons\.js"[^>]*></script>', t); assert m
t = t[:m.start()] + '<script>\n' + ic.replace('</script', '<\\/script') + '\n</script>' + t[m.end():]

# 3) data inline + fetch shim (data files only; audio still loads from /audio)
data = {n: open(D + n, encoding='utf-8').read() for n in ('data.json', 'data_S.json', 'data_R.json', 'data_C.json', 'strokes.json', 'nbdict.json', 'chars.json', 'ar.json')}
blobs = ''.join(f'<script type="application/json" id="inl-{n.replace(".", "_")}">{v.replace("</", "<\\/")}</script>\n' for n, v in data.items())
shim = '''<script>
(function(){var names=%s;var _f=window.fetch?window.fetch.bind(window):null;
 window.fetch=function(u,o){var k=String(u).split('?')[0].replace(/^\\.?\\//,'');if(names.indexOf(k)>=0){var el=document.getElementById('inl-'+k.replace('.','_'));
  return Promise.resolve(new Response(el.textContent,{status:200,headers:{'Content-Type':'application/json'}}))}return _f(u,o)};
})();
</script>
''' % json.dumps(list(data))
i = t.index('<script>\n' + hw[:20].replace('</script', '<\\/script')) if False else t.index('<script>')
t = t[:i] + blobs + shim + t[i:]

# 4) audio from /audio folder
R("const BN={w:'a2_words_',ws:'a2_wslow_',s:'a2_sent_',ss:'a2_sslow_'};", "const BN={w:'audio/a2_words_',ws:'audio/a2_wslow_',s:'audio/a2_sent_',ss:'audio/a2_sslow_'};")

# 5) speech check: Claude dictation -> browser Web Speech API (same interface), self-check fallback
webdict = r'''function webDict(){const SR=window.SpeechRecognition||window.webkitSpeechRecognition;if(!SR)return null;
 let r=null,st='idle',stopRes=null;const subs={p:[],f:[],s:[]};
 const emit=(k,e)=>subs[k].slice().forEach(h=>{try{h(e)}catch(x){}});
 const on=k=>h=>{subs[k].push(h);if(k=='s'&&st!='idle')setTimeout(()=>h({state:st}),0);return()=>{subs[k]=subs[k].filter(x=>x!==h)}};
 const set=(s,reason)=>{st=s;emit('s',reason?{state:s,reason}:{state:s})};
 return {active:()=>st!='idle',onPartial:on('p'),onFinal:on('f'),onState:on('s'),
  start(o){return new Promise((res,rej)=>{let err=null,started=false;
   try{r=new SR();r.lang=(o&&o.language)||'zh-CN';r.interimResults=true;r.continuous=true;r.maxAlternatives=1;
    r.onstart=()=>{started=true;set('listening');res()};
    r.onresult=e=>{let interim='';for(let i=e.resultIndex;i<e.results.length;i++){const tx=e.results[i][0].transcript;if(e.results[i].isFinal)emit('f',{text:tx});else interim+=tx}emit('p',{text:interim})};
    r.onerror=e=>{err=e.error};
    r.onend=()=>{const reason=(err=='not-allowed'||err=='service-not-allowed')?'not_granted':(err=='network'||err=='language-not-supported'||err=='audio-capture')?'unavailable':err&&err!='no-speech'&&err!='aborted'?'upstream_error':'stopped';
     set('idle',reason);if(!started)rej({code:reason=='stopped'?'unavailable':reason});if(stopRes){stopRes();stopRes=null}};
    set('starting');r.start()}catch(x){set('idle','unavailable');rej({code:'unavailable'})}})},
  stop(){return new Promise(res=>{if(!r||st=='idle')return res();stopRes=res;set('finishing');try{r.stop()}catch(x){stopRes=null;res()}})}}}
let DICT=webDict();setTimeout(()=>document.querySelectorAll('.needmic').forEach(x=>x.hidden=!DICT),0);'''
R("let DICT=null;(async()=>{try{DICT=window.claude&&window.claude.use?await window.claude.use('dictation'):null}catch(e){DICT=null}document.querySelectorAll('.needmic').forEach(x=>x.hidden=!DICT)})();", webdict)
R("const micNote=r=>r=='not_granted'?'Microphone not allowed — use self-check instead.':r=='rate_limited'?'Busy — try again in a moment.':r=='none'?'Speech recognition works in Chrome/Edge or the Claude desktop app. Use self-check here.':'';",
  "const micNote=r=>r=='not_granted'?'Microphone not allowed — use self-check instead.':r=='rate_limited'?'Busy — try again in a moment.':r=='none'||r=='unavailable'?'Speech recognition is not available in this browser or network (it works in Safari on iPhone and in desktop Chrome/Edge outside China). Use self-check here.':r=='upstream_error'?'The speech service did not answer — use self-check.':'';")
t = t.replace("Speech recognition is not available in this view (it works in Chrome/Edge and the Claude desktop app). You can still practise with self-check.",
              "Speech recognition is not available in this browser (it works in Safari on iPhone and in desktop Chrome/Edge outside China). You can still practise with self-check.")
t = t.replace("Speech recognition is not available here, so you will mark yourself after hearing the model answer — be strict.",
              "Speech recognition is not available in this browser, so you will mark yourself after hearing the model answer — be strict.")
R("let TT=null;(async()=>{try{TT=window.claude&&window.claude.use?await window.claude.use('tts'):null}catch(e){TT=null}})();", "let TT=null; /* Claude voice service not available outside Claude: text without a recording uses the device voice */")
R("const dl=window.claude&&window.claude.use?await Promise.race([window.claude.use('downloads'),new Promise(r=>setTimeout(()=>r(null),2500))]):null;", "const dl=null; /* website: no Claude save dialog */")
R(" if(window.claude&&window.claude.use){\n  if(!AIsampleTried){AIsampleTried=true;try{AIsample=await window.claude.use('sample')}catch(e){AIsample=null}}", " if(false){ /* website: the assistant uses /api/chat */\n  if(!AIsampleTried){AIsampleTried=true;AIsample=null}")
assert 'window.claude' not in t, 'claude runtime left'

# 6) iPhone/Android audio unlock on first touch + PWA-ish meta
unlock = '''<script>
(function(){var done=false;function u(){if(done)return;done=true;try{var a=window.__AUEL||null;
 var s='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA=';
 if(a&&(!a.src||a.paused)){a.muted=true;a.src=s;var p=a.play();var fin=function(){if(a.src===s){a.pause();}a.muted=false;};if(p&&p.then)p.then(fin).catch(function(){a.muted=false;});else fin();}
 }catch(e){}document.removeEventListener('touchstart',u,true);document.removeEventListener('pointerdown',u,true)}
 document.addEventListener('touchstart',u,true);document.addEventListener('pointerdown',u,true);})();
</script>
'''
R("const AU={el:null,buf:{},url:{}};try{AU.el=new Audio();AU.el.preload='auto'}catch(e){}", "const AU={el:null,buf:{},url:{}};try{AU.el=new Audio();AU.el.preload='auto';AU.el.setAttribute('playsinline','');window.__AUEL=AU.el}catch(e){}")
t = t.replace('</body>', unlock + '</body>', 1)
R('function render(){tok++;', 'function render(){tok++;try{window.__trk&&window.__trk(view,SUBJ)}catch(e){}')
# website only: sign-up gate + usage tracking (runs after the app script so it can wrap render)
t = t.replace('</body>', '<style>\n' + open(APP + 'gate.css', encoding='utf-8').read() + '\n</style>\n<script>\n' + open(APP + 'gate.js', encoding='utf-8').read() + '\n</script>\n</body>', 1)
t = t.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
              '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<meta name="theme-color" content="#c8102e">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="format-detection" content="telephone=no">')
# no external URLs left (except the SVG namespace)
ext = [u for u in re.findall(r'https?://[^"\'\s)]+', t) if 'w3.org' not in u and 'chanind.github.io' not in u and 'hanzi-writer-data@' not in u]
assert not ext, ext
open(ROOT + 'index.html', 'w', encoding='utf-8').write(t)
A = ROOT + 'audio/'
print('index.html', round(os.path.getsize(ROOT + 'index.html') / 1e6, 2), 'MB; audio files in audio/:', len([f for f in os.listdir(A) if f.endswith('.mp3')]))
