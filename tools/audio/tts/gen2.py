"""Teacher-quality audio v2: exact displayed pinyin -> model tokens, tone-strict ASR check, normal + slow.
usage: python3 gen2.py jobs.json f|m outdir
jobs.json: {"w": {key: pinyin|null}, "s": {key: pinyin|null}}
"""
import sys, os, json, re, subprocess, time
import numpy as np, librosa, soundfile as sf, sherpa_onnx as so
sys.path.insert(0, '/home/claude/tts')
import pron
from pypinyin import pinyin, Style

JOBS = json.load(open(sys.argv[1])); V = sys.argv[2]; OUT = sys.argv[3]
SLOW = os.environ.get('SLOW', '1') == '1'
T = '/home/claude/tts/'
os.makedirs(OUT, exist_ok=True)
pron.kok_map(); pron.KM.update({'shei': ['ㄕ', 'ㄟ'], 'gei': ['ㄍ', 'ㄟ'], 'o': ['ㄛ']})
isH = pron.isH
CAR = ['请跟我读', '我说', '这个词是']
CAR_SY = {c: pron.rules(c) for c in CAR}

# ---------- lexicon files: one entry per hanzi run ----------
def runs(h, sy):
    """split aligned syllables into hanzi runs (between punctuation)."""
    out = []; cur = ''; cs = []; k = 0; i = 0
    chars = list(h)
    while i < len(chars):
        c = chars[i]
        if isH(c):
            cur += c; cs.append(sy[k]); k += 1
            if c != '儿' and k < len(sy) and sy[k][0] == 'r':  # erhua syllable follows this char
                pass
        else:
            if cur: out.append((cur, cs))
            cur = ''; cs = []
            if not re.match(r'[\s，。！？、：；,.!?:;“”"‘’（）()…—\-·]', c):
                out.append((None, None))  # non-hanzi glyph inside -> unsafe
        i += 1
    if cur: out.append((cur, cs))
    return out

SY = {}
NOB = set()  # texts the broadcaster voice cannot say as shown (e.g. shéi)
bx = {}; kx = {}; bad = []
def add(h, p):
    sy, how = pron.syls(h, p)
    if len([c for c in h if isH(c)]) != len(sy): bad.append(h); return
    SY[h] = (sy, how)
    for r, cs in runs(h, sy):
        if r is None or len(r) < 1: continue
        b = pron.baker_tokens(cs); k = pron.kok_tokens(cs)
        if not b: NOB.add(h)
        if b and r not in bx: bx[r] = b
        if k and r not in kx: kx[r] = k
for kind in 'ws':
    for h, p in JOBS[kind].items(): add(h, p)
for c in CAR:
    bx[c] = pron.baker_tokens(CAR_SY[c]); kx[c] = pron.kok_tokens(CAR_SY[c])
BX = OUT + '/bx.txt'; KX = OUT + '/kx.txt'
open(BX, 'w').write(''.join(f'{k} {" ".join(v)}\n' for k, v in bx.items()))
open(KX, 'w').write(''.join(f'{k} {" ".join(v)}\n' for k, v in kx.items()))

# ---------- models ----------
B = T + 'matcha-icefall-zh-baker/'; K = T + 'kokoro-multi-lang-v1_1/'; P = T + 'sherpa-onnx-paraformer-zh-small-2024-03-09/'
NT = int(os.environ.get("NT","1"))
def baker():
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(matcha=so.OfflineTtsMatchaModelConfig(
        acoustic_model=B + 'model-steps-3.onnx', vocoder=T + 'vocos-22khz-univ.onnx', lexicon=B + 'lexicon.txt,' + BX,
        tokens=B + 'tokens.txt', dict_dir=B + 'dict'), num_threads=NT), max_num_sentences=1))
def kok():
    return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(
        model=K + 'model.onnx', voices=K + 'voices.bin', tokens=K + 'tokens.txt', data_dir=K + 'espeak-ng-data', dict_dir=K + 'dict',
        lexicon=KX + ',' + T + 'extra.txt,' + K + 'lexicon-us-en.txt,' + K + 'lexicon-zh.txt'), num_threads=NT), max_num_sentences=1))
rec = so.OfflineRecognizer.from_paraformer(paraformer=P + 'model.int8.onnx', tokens=P + 'tokens.txt', num_threads=NT)
MB = baker() if V == 'f' else None; MK = kok()
# candidate (model, sid, speed-normal) list, best first
CANDS = {'f': [(MB, 0, 0.9), (MB, 0, 0.85), (MB, 0, 1.0), (MK, 6, 0.9), (MK, 10, 0.9), (MK, 19, 0.9), (MK, 3, 0.9)],
         'm': [(MK, 60, 0.9), (MK, 60, 0.85), (MK, 58, 0.9), (MK, 59, 0.9), (MK, 61, 0.9), (MK, 64, 0.9)]}[V]
SLOWF = 0.62   # slow = normal speed * this

def asr(y, sr):
    y = librosa.resample(y, orig_sr=sr, target_sr=16000)
    y = np.concatenate([np.zeros(4000, np.float32), y, np.zeros(4000, np.float32)])
    s = rec.create_stream(); s.accept_waveform(16000, y); rec.decode_stream(s); return s.result.text
han = lambda s: ''.join(c for c in s if isH(c))
def tp(s): return [x[0] for x in pinyin(han(s), style=Style.TONE3, neutral_tone_with_five=True)]
def tl(s): return [re.sub(r'\d', '', x) for x in tp(s)]
def ed(a, b):
    D = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        p = D[:]; D[0] = i
        for j in range(1, len(b) + 1): D[j] = min(p[j] + 1, D[j - 1] + 1, p[j - 1] + (a[i - 1] != b[j - 1]))
    return D[-1]
def err(got, want):  # tone-strict, char-level via pinyin
    return ed(tp(got), tp(want))

def synth(m, sid, sp, text):
    a = m.generate(text, sid=sid, speed=sp); return np.asarray(a.samples, np.float32), a.sample_rate

def finish(y, sr):
    nz = np.where(np.abs(y) > 0.015 * np.abs(y).max())[0]
    y = y[max(0, nz[0] - int(.03 * sr)): nz[-1] + int(.12 * sr)]
    f = int(.008 * sr); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    rms = np.sqrt(np.mean(y[np.abs(y) > .02 * np.abs(y).max()] ** 2)) + 1e-9
    y = y * (0.1 / rms); pk = np.abs(y).max()
    if pk > .95: y = np.tanh(y / pk * 1.2) / np.tanh(1.2) * .95
    return np.concatenate([np.zeros(int(.06 * sr), np.float32), y, np.zeros(int(.08 * sr), np.float32)])

def sentence(h, slow):
    text = h.replace('——', '，').replace('：', '，').replace('…', '，')
    best = None
    for m, sid, sp in (CANDS if not slow else [c for c in CANDS if not (c[0] is MB and h in NOB)][:1]):
        if m is MB and h in NOB: continue
        if slow: sp *= SLOWF
        y, sr = synth(m, sid, sp, text); e = err(asr(y, sr), h)
        if best is None or e < best[0]: best = (e, y, sr, sid)
        if e == 0: break
    return best

def mins(e, lo, hi, mx):
    return [i for i in range(max(1, int(len(e) * lo)), min(len(e) - 1, int(len(e) * hi))) if e[i] <= e[i - 1] and e[i] <= e[i + 1] and e[i] < 0.35 * mx]

CARLEN = {}
def word(h, slow):
    best = None
    wp = tp(h)
    for m, sid, sp in (CANDS if not slow else [c for c in CANDS if not (c[0] is MB and h in NOB)][:1]):
        if m is MB and h in NOB: continue
        if slow: sp *= SLOWF
        for car in (CAR[:2] if not slow else CAR[:1]):
            ck = (id(m), sid, round(sp, 3), car)
            if ck not in CARLEN:
                yc, src = synth(m, sid, sp, car + '，'); nz = np.where(np.abs(yc) > .015 * np.abs(yc).max())[0]
                CARLEN[ck] = nz[-1] / src
            y, sr = synth(m, sid, sp, car + '，' + h + '。')
            g = asr(y, sr); gp = tp(g)
            ctx_ok = gp[-len(wp):] == wp
            y16 = librosa.resample(y, orig_sr=sr, target_sr=16000); f = 160
            e = np.array([np.sqrt(np.mean(y16[i:i + f] ** 2)) for i in range(0, len(y16) - f, f)]); mx = e.max()
            tgt = CARLEN[ck] * 100  # frames
            cand = sorted(mins(e, .2, .95, mx), key=lambda i: abs(i - tgt))[:3]
            cut = None
            for i in cand:
                if abs(i - tgt) > 40: break
                g2 = re.sub(r'\s', '', asr(y16[i * f:], 16000))
                if g2 and (tl(g2) == tl(h) or g2 == ''.join(tl(h))):
                    cut = int(i * f * sr / 16000); break
            score = (0 if ctx_ok else 2) + (0 if cut is not None else 1)
            if cut is None and ctx_ok and cand:  # trust the boundary nearest the carrier length
                cut = int(cand[0] * f * sr / 16000)
            if cut is not None and (best is None or score < best[0]): best = (score, y[cut:], sr, sid)
            if score == 0: return best
        if best is not None and best[0] <= 1: return best
    if best is None:
        m, sid, sp = CANDS[0] if h not in NOB else CANDS[3]
        y, sr = synth(m, sid, sp * (SLOWF if slow else 1), h + '。'); best = (9, y, sr, sid)
    return best

MAP = OUT + '/map.json'
mp = json.load(open(MAP)) if os.path.exists(MAP) else {}
def save(key, y, sr):
    fn = f'{OUT}/{len(mp)}_{abs(hash(key)) % 99999}.mp3'
    sf.write('/tmp/g2_%s.wav' % V, finish(y, sr), sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/g2_%s.wav' % V, '-af', 'highpass=f=70', '-ac', '1', '-ar', '24000', '-b:a', '40k', fn], check=True)
    return fn
t0 = time.time(); n = 0
todo = [(k, h) for k in 'ws' for h in JOBS[k]]
for kind, h in todo:
    for slow in ([0, 1] if SLOW else [0]):
        key = f'{kind}{"S" if slow else ""}|{h}'
        if key in mp: continue
        e, y, sr, sid = (word if kind == 'w' else sentence)(h, slow)
        mp[key] = {'f': save(key, y, sr), 'e': int(e), 'sid': sid, 'how': SY.get(h, (0, '?'))[1]}
        n += 1
        if n % 20 == 0:
            json.dump(mp, open(MAP, 'w'), ensure_ascii=False)
            print(n, len(todo) * (2 if SLOW else 1), round(time.time() - t0), flush=True)
json.dump(mp, open(MAP, 'w'), ensure_ascii=False)
print('DONE', 'bad-align', bad, flush=True)
