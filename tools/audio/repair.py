"""Make or repair clips so the FINAL file (as shipped) passes a tone-aware ASR check.

usage: NT=1 python3 repair.py jobs.json f|m outdir
jobs.json: {"s": {text: pinyin|null}, "w": {word: pinyin|null}}
For each text: candidates = gen2 raw clip (if any) + other model/speaker/speed settings;
each is finished (normalise, tone-enhanced and plain), encoded to MP3 and checked with ASR.
First passing file wins. Slow: rubberband 0.75 of the winner, then slower synthesis; checked too.
Writes outdir/map.json: {text: {"n": file|null, "ns": slow file|null, "e": errors of normal, "es": errors of slow, "how": ...}}
"""
import sys, os, json, re, subprocess, time
import numpy as np, librosa, soundfile as sf, sherpa_onnx as so
sys.path.insert(0, '/home/claude/tts')
import pron
from tone import enhance
from pypinyin import pinyin, Style

JOBS = json.load(open(sys.argv[1], encoding='utf-8')); V = sys.argv[2]; OUT = sys.argv[3]
T = '/home/claude/tts/'; os.makedirs(OUT, exist_ok=True)
NT = int(os.environ.get('NT', '1'))
pron.kok_map(); pron.KM.update({'shei': ['ㄕ', 'ㄟ'], 'gei': ['ㄍ', 'ㄟ'], 'o': ['ㄛ']})
isH = pron.isH
PUNCT = r'[\s，。！？、：；,.!?:;“”"‘’（）()…—\-·]'

def runs(h, sy):
    out = []; cur = ''; cs = []; k = 0
    for c in h:
        if isH(c): cur += c; cs.append(sy[k]); k += 1
        else:
            if cur: out.append((cur, cs))
            cur = ''; cs = []
            if not re.match(PUNCT, c): out.append((None, None))
    if cur: out.append((cur, cs))
    return out
bx = {}; kx = {}; NOB = set()
for kind in ('s', 'w'):
    for h, p in JOBS.get(kind, {}).items():
        sy, how = pron.syls(h, p)
        if len([c for c in h if isH(c)]) != len(sy): continue
        for r, cs in runs(h, sy):
            if not r: continue
            b = pron.baker_tokens(cs); k = pron.kok_tokens(cs)
            if not b: NOB.add(h)
            if b and r not in bx: bx[r] = b
            if k and r not in kx: kx[r] = k
BX = OUT + '/bx.txt'; KX = OUT + '/kx.txt'
open(BX, 'w').write(''.join(f'{k} {" ".join(v)}\n' for k, v in bx.items()))
open(KX, 'w').write(''.join(f'{k} {" ".join(v)}\n' for k, v in kx.items()))

B = T + 'matcha-icefall-zh-baker/'; K = T + 'kokoro-multi-lang-v1_1/'; P = T + 'sherpa-onnx-paraformer-zh-small-2024-03-09/'
MB = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(matcha=so.OfflineTtsMatchaModelConfig(
    acoustic_model=B + 'model-steps-3.onnx', vocoder=T + 'vocos-22khz-univ.onnx', lexicon=B + 'lexicon.txt,' + BX,
    tokens=B + 'tokens.txt', dict_dir=B + 'dict'), num_threads=NT), max_num_sentences=1)) if V == 'f' else None
MK = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(
    model=K + 'model.onnx', voices=K + 'voices.bin', tokens=K + 'tokens.txt', data_dir=K + 'espeak-ng-data', dict_dir=K + 'dict',
    lexicon=KX + ',' + T + 'extra.txt,' + K + 'lexicon-us-en.txt,' + K + 'lexicon-zh.txt'), num_threads=NT), max_num_sentences=1))
REC = so.OfflineRecognizer.from_paraformer(paraformer=P + 'model.int8.onnx', tokens=P + 'tokens.txt', num_threads=NT)
CANDS = {'f': [(MB, 0, 0.9), (MB, 0, 0.85), (MB, 0, 1.0), (MK, 6, 0.9), (MK, 10, 0.9), (MK, 19, 0.9), (MK, 3, 0.9)],
         'm': [(MK, 60, 0.9), (MK, 60, 0.85), (MK, 58, 0.9), (MK, 59, 0.9), (MK, 61, 0.9), (MK, 64, 0.9)]}[V]
GMAP = json.load(open(T + f'v2/{V}/map.json', encoding='utf-8'))

han = lambda s: ''.join(c for c in s if isH(c))
def tp(s): return [x[0] for x in pinyin(han(s), style=Style.TONE3, neutral_tone_with_five=True)]
def ed(a, b):
    D = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p = D[:]; D[0] = i
        for j in range(1, len(b) + 1): D[j] = min(p[j] + 1, D[j - 1] + 1, p[j - 1] + (a[i - 1] != b[j - 1]))
    return D[-1]
def mp3_asr(fn):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
    x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    x = np.concatenate([np.zeros(4000, np.float32), x, np.zeros(4000, np.float32)])
    s = REC.create_stream(); s.accept_waveform(16000, x); REC.decode_stream(s); return s.result.text
def finish(y, sr):
    nz = np.where(np.abs(y) > 0.015 * np.abs(y).max())[0]
    y = y[max(0, nz[0] - int(.03 * sr)): nz[-1] + int(.12 * sr)].copy()
    f = int(.008 * sr); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    rms = np.sqrt(np.mean(y[np.abs(y) > .02 * np.abs(y).max()] ** 2)) + 1e-9
    y = y * (0.1 / rms); pk = np.abs(y).max()
    if pk > .95: y = np.tanh(y / pk * 1.2) / np.tanh(1.2) * .95
    return np.concatenate([np.zeros(int(.06 * sr), np.float32), y, np.zeros(int(.08 * sr), np.float32)]).astype(np.float32)
W1 = f'/tmp/rp_{V}_{os.getpid()}_a.wav'; W2 = f'/tmp/rp_{V}_{os.getpid()}_b.wav'
def encode(wav, fn, af='highpass=f=70'):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-af', af, '-ac', '1', '-ar', '24000', '-b:a', '48k', fn], check=True)
def variants(y, sr, word):
    """yield (label, wav path) : tone-enhanced first, then plain"""
    sf.write(W1, finish(y, sr), sr)
    enhance(W1, W2, 1.3 if word else 1.25, V == 'm'); yield 'enh', W2
    yield 'plain', W1
def raw_from_file(fn):
    y, sr = librosa.load(fn, sr=None, mono=True); return y.astype(np.float32), sr
def synth(m, sid, sp, text):
    a = m.generate(text, sid=sid, speed=sp); return np.asarray(a.samples, np.float32), a.sample_rate

MAP = OUT + '/map.json'
mp = json.load(open(MAP, encoding='utf-8')) if os.path.exists(MAP) else {}
def fname(h, slow): return f'{OUT}/{abs(hash((h, slow))) % 10**9}_{len(mp)}{"s" if slow else ""}.mp3'

def make(h, word):
    want = tp(h); text = (h + '。') if word else h.replace('——', '，').replace('：', '，').replace('…', '，')
    tries = []
    g = GMAP.get(('w|' if word else 's|') + h)
    if g: tries.append(('gen2', lambda g=g: raw_from_file(T + g.get('orig', g['f']) if not g.get('orig', g['f']).startswith('/') else g.get('orig', g['f']))))
    for m, sid, sp in CANDS:
        if m is None or (m is MB and h in NOB): continue
        tries.append((f'{"B" if m is MB else "K"}{sid}@{sp}', lambda m=m, sid=sid, sp=sp: synth(m, sid, sp, text)))
    best = None; out = fname(h, 0)
    for lab, fn in tries:
        y, sr = fn()
        for vl, wav in variants(y, sr, word):
            encode(wav, out + '.tmp.mp3'); e = ed(tp(mp3_asr(out + '.tmp.mp3')), want)
            if best is None or e < best[0]:
                best = (e, lab + ':' + vl); os.replace(out + '.tmp.mp3', out)
                sf.write(out + '.wav', sf.read(wav)[0], sr)
            if e == 0: break
        if best[0] == 0: break
    # slow version from the winning wav
    wav = out + '.wav'; sl = fname(h, 1); bs = None
    for t in ((0.75, 0.8) if not word else (0.68, 0.75)):
        encode(wav, sl + '.tmp.mp3', af=f'rubberband=tempo={t}:transients=mixed:detector=soft:pitchq=quality:formant=preserved,apad=pad_dur=0.1,highpass=f=70')
        e = ed(tp(mp3_asr(sl + '.tmp.mp3')), want)
        if bs is None or e < bs[0]: bs = (e, f'rb{t}'); os.replace(sl + '.tmp.mp3', sl)
        if e == 0: break
    os.remove(wav)
    return {'n': out, 'e': best[0], 'how': best[1], 'ns': sl, 'es': bs[0], 'hows': bs[1]}

t0 = time.time(); todo = [(h, False) for h in JOBS.get('s', {})] + [(h, True) for h in JOBS.get('w', {})]
n = 0
for h, word in todo:
    k = ('w|' if word else 's|') + h
    if k in mp: continue
    try: mp[k] = make(h, word)
    except Exception as ex: mp[k] = {'n': None, 'e': 99, 'err': str(ex)[:200]}
    n += 1
    if n % 20 == 0:
        json.dump(mp, open(MAP, 'w', encoding='utf-8'), ensure_ascii=False)
        bad = sum(1 for x in mp.values() if x.get('e', 0) > 0)
        print(n, len(todo), round(time.time() - t0), 'bad', bad, flush=True)
json.dump(mp, open(MAP, 'w', encoding='utf-8'), ensure_ascii=False)
print('DONE', len(mp), 'bad normal', sum(1 for x in mp.values() if x.get('e', 0) > 0), 'bad slow', sum(1 for x in mp.values() if x.get('es', 0) > 0), flush=True)
