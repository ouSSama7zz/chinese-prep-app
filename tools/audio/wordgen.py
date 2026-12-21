"""Beginner word audio: slow, clear, textbook tones.

usage: NT=1 python3 wordgen.py words.json f|m outdir      (words.json = {hanzi: displayed pinyin})
Per word: synthesize with forced pinyin (slower speed) -> set every syllable's pitch to the textbook tone shape
(1 = 55, 2 = 35, 3 = 214 at the end / 21 before another syllable, 4 = 51, neutral = short) -> check:
  (a) ASR hears the word after a carrier "请跟我读" (tone-aware: the recognised characters must have the same tones),
  (b) tonecheck: every syllable's pitch has the right shape.
Tries several speeds/voices; the first clip that passes both wins. Slow version = rubberband 0.72 of the winner, checked too.
Writes outdir/map.json {word: {n, ns, asr, tone, how}}.
"""
import sys, os, json, re, subprocess, time
import numpy as np, soundfile as sf, parselmouth, sherpa_onnx as so
from parselmouth.praat import call
sys.path.insert(0, '/home/claude/tts'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pron, tonecheck as tc
from pypinyin import pinyin, Style

W = json.load(open(sys.argv[1], encoding='utf-8')); V = sys.argv[2]; OUT = sys.argv[3]; os.makedirs(OUT, exist_ok=True)
NT = int(os.environ.get('NT', '1')); MALE = V == 'm'
REF = 0.95 if MALE else 15.9          # the voice's normal pitch (semitones re 100 Hz), measured on the old clips
STEP = 2.0 if MALE else 2.6           # semitones per Chao level (exaggerated a little for learners)
T = '/home/claude/tts/'
pron.kok_map(); pron.KM.update({'shei': ['ㄕ', 'ㄟ'], 'gei': ['ㄍ', 'ㄟ'], 'o': ['ㄛ']})
isH = pron.isH
CAR = '请跟我读'; CAR2 = '这个词是'
bx = {}; kx = {}; NOB = set(); SY = {}
for h, p in list(W.items()) + [(CAR, None), (CAR2, None)]:
    sy, how = pron.syls(h, p)
    hz = ''.join(c for c in h if isH(c))
    if len(hz) != len(sy): continue
    SY[h] = sy
    b = pron.baker_tokens(sy); k = pron.kok_tokens(sy)
    if not b: NOB.add(h)
    if b: bx[hz] = b
    if k: kx[hz] = k
BX = OUT + '/bx.txt'; KX = OUT + '/kx.txt'
open(BX, 'w').write(''.join(f'{k} {" ".join(v)}\n' for k, v in bx.items()))
open(KX, 'w').write(''.join(f'{k} {" ".join(v)}\n' for k, v in kx.items()))
B = T + 'matcha-icefall-zh-baker/'; K = T + 'kokoro-multi-lang-v1_1/'; P = T + 'sherpa-onnx-paraformer-zh-small-2024-03-09/'
MB = None if MALE else so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(matcha=so.OfflineTtsMatchaModelConfig(
    acoustic_model=B + 'model-steps-3.onnx', vocoder=T + 'vocos-22khz-univ.onnx', lexicon=B + 'lexicon.txt,' + BX,
    tokens=B + 'tokens.txt', dict_dir=B + 'dict'), num_threads=NT), max_num_sentences=1))
MK = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(
    model=K + 'model.onnx', voices=K + 'voices.bin', tokens=K + 'tokens.txt', data_dir=K + 'espeak-ng-data', dict_dir=K + 'dict',
    lexicon=T + 'extra.txt,' + K + 'lexicon-us-en.txt,' + K + 'lexicon-zh.txt,' + KX), num_threads=NT), max_num_sentences=1))
REC = so.OfflineRecognizer.from_paraformer(paraformer=P + 'model.int8.onnx', tokens=P + 'tokens.txt', num_threads=NT)
CANDS = ([(MB, 0, 0.8), (MB, 0, 0.9), (MB, 0, 0.72), (MK, 6, 0.8), (MK, 10, 0.8), (MK, 19, 0.8)] if not MALE else
         [(MK, 60, 0.8), (MK, 60, 0.9), (MK, 58, 0.8), (MK, 59, 0.8), (MK, 61, 0.8), (MK, 64, 0.8)])

def synth(m, sid, sp, text):
    a = m.generate(text, sid=sid, speed=sp); return np.asarray(a.samples, np.float32), a.sample_rate
def finish(y, sr, pre=.08, post=.12):
    nz = np.where(np.abs(y) > 0.015 * np.abs(y).max())[0]
    y = y[max(0, nz[0] - int(.03 * sr)): nz[-1] + int(.10 * sr)].copy()
    f = int(.008 * sr); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    rms = np.sqrt(np.mean(y[np.abs(y) > .02 * np.abs(y).max()] ** 2)) + 1e-9
    y = y * (0.1 / rms); pk = np.abs(y).max()
    if pk > .95: y = np.tanh(y / pk * 1.2) / np.tanh(1.2) * .95
    return np.concatenate([np.zeros(int(pre * sr), np.float32), y, np.zeros(int(post * sr), np.float32)]).astype(np.float32)

NEUT = {1: 2, 2: 3, 3: 4, 4: 1}
def shape(tone, last, prev):
    """Chao levels at 0, .25, .5, .75, 1 of the syllable"""
    if tone == 1: return [5, 5, 5, 5, 5]
    if tone == 2: return [3, 3, 3.6, 4.4, 5]
    if tone == 3: return [2, 1.4, 1, 2.2, 4] if last else [2, 1.6, 1.2, 1, 1]
    if tone == 4: return [5, 4.6, 3.6, 2.2, 1]
    lv = NEUT.get(prev, 3); return [lv, lv, lv, lv, lv]
def impose(wav_in, wav_out, tones):
    snd = parselmouth.Sound(wav_in)
    t, f, iv = tc.contour(wav_in, MALE)
    seg = tc.segments(f, iv, len(tones))
    if seg is None: return False
    lo, hi = (60, 300) if MALE else (100, 500)
    man = call(snd, "To Manipulation", 0.01, lo, hi)
    pt = call(man, "Extract pitch tier"); call(pt, "Remove points between", 0, snd.duration)
    prev = None
    for k, ((a, b), tn) in enumerate(zip(seg, tones)):
        ta, tb = t[a], t[b]
        lv = shape(tn, k == len(tones) - 1, prev)
        for x, L in zip(np.linspace(0, 1, 5), lv):
            st = REF + (L - 3) * STEP; hz = 100 * 2 ** (st / 12)
            call(pt, "Add point", float(ta + x * (tb - ta)), float(hz))
        if tn != 5: prev = tn
    call([pt, man], "Replace pitch tier")
    res = call(man, "Get resynthesis (overlap-add)")
    v = res.values[0]; pk = np.abs(v).max()
    if pk > .97: res.values[0] = v / pk * .95
    res.save(wav_out, "WAV"); return True

han = lambda s: ''.join(c for c in s if isH(c))
def tp(s): return [x[0] for x in pinyin(han(s), style=Style.TONE3, neutral_tone_with_five=True)]
def tl(s): return [re.sub(r'\d', '', x) for x in tp(s)]
def load16(fn):
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', fn, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
def asr(x):
    x = np.concatenate([np.zeros(4000, np.float32), x, np.zeros(4000, np.float32)])
    s = REC.create_stream(); s.accept_waveform(16000, x); REC.decode_stream(s); return s.result.text
WANT = {}
for _h, _p in W.items():
    _sy = pron.align(_h, _p) if _p else None
    if _sy and len(_sy) == len(han(_h)) and all(s != 'r' for s, t in _sy): WANT[_h] = [s + str(t) for s, t in _sy]
CARW = {}
def carrier(m, sid, text=None):
    text = text or CAR
    if (id(m), sid, text) not in CARW:
        y, sr = synth(m, sid, 0.9, text + '，'); sf.write('/tmp/wg_car.wav', finish(y, sr, 0, .05), sr)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '/tmp/wg_car.wav', '-ac', '1', '-ar', '16000', '/tmp/wg_car16.wav'], check=True)
        CARW[(id(m), sid, text)] = (sf.read('/tmp/wg_car16.wav')[0].astype(np.float32), text)
    return CARW[(id(m), sid, text)]
def asr_err(mp3, h, car, m=None, sid=None):
    """ASR of carrier + clip must be exactly carrier + word: same character, or same toned pinyin; no extra syllables.
    Two carriers (different context) - the word passes if either hears it right."""
    x = load16(mp3); want_h = han(h); want = WANT.get(h) or tp(h); best = None
    cars = [car] + ([carrier(m, sid, CAR2)] if m is not None else [])
    for cw, ctext in cars:
        g = asr(np.concatenate([cw, np.zeros(2400, np.float32), x]))
        gh = han(g); gp = tp(g); n0 = len(han(ctext))
        if gh[:2] == ctext[:2] or gp[:2] == tp(ctext)[:2]: rh, rp = gh[n0:], gp[n0:]
        else: rh, rp = gh[-len(want):], gp[-len(want):]
        D = list(range(len(want) + 1))
        for i in range(1, len(rp) + 1):
            pv = D[:]; D[0] = i
            for j in range(1, len(want) + 1):
                same = rh[i - 1] == want_h[j - 1] or rp[i - 1] == want[j - 1]
                D[j] = min(pv[j] + 1, D[j - 1] + 1, pv[j - 1] + (0 if same else 1))
        if best is None or D[-1] < best[0]: best = (D[-1], g)
        if D[-1] == 0: break
    return best
def tone_err(mp3, tones):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp3, '-ac', '1', '-ar', '16000', f'/tmp/wg_{V}_t.wav'], check=True)
    return tc.check(f'/tmp/wg_{V}_t.wav', tones, MALE, REF)
def enc(wav, mp3, af='highpass=f=70'):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-af', af, '-ac', '1', '-ar', '24000', '-b:a', '48k', mp3], check=True)

MAP = OUT + '/map.json'; mp = json.load(open(MAP, encoding='utf-8')) if os.path.exists(MAP) else {}
W1, W2 = f'/tmp/wg_{V}_{os.getpid()}_a.wav', f'/tmp/wg_{V}_{os.getpid()}_b.wav'
def make(h, p):
    tones = tc.expected(h, p); best = None; idx = f'{os.getpid()}_{len(mp)}_{abs(hash(h)) % 10**8}'  # unique: reruns must not overwrite other words' files
    out = f'{OUT}/{idx}.mp3'; tmp = out + '.tmp.mp3'
    for m, sid, sp in CANDS:
        if m is None or (m is MB and h in NOB): continue
        car = carrier(m, sid)
        y, sr = synth(m, sid, sp, h + '。'); sf.write(W1, finish(y, sr), sr)
        for mode in ('tones', 'natural'):
            if mode == 'tones':
                if not impose(W1, W2, tones): continue
                src = W2
            else: src = W1
            enc(src, tmp); ea, g = asr_err(tmp, h, car, m, sid); et, det = tone_err(tmp, tones)
            score = (ea + et, ea, mode != 'tones')
            if best is None or score < best[0]:
                best = (score, f'{"B" if m is MB else "K"}{sid}@{sp}:{mode}', g, det); os.replace(tmp, out); sf.write(out + '.wav', sf.read(src)[0], sr)
            if ea == 0 and et == 0: break
        if best[0][0] == 0: break
    # slow
    sl = f'{OUT}/{idx}s.mp3'; bs = None
    for tt in (0.72, 0.8):
        enc(out + '.wav', tmp, af=f'rubberband=tempo={tt}:transients=mixed:detector=soft:pitchq=quality:formant=preserved,apad=pad_dur=0.1,highpass=f=70')
        mm, ss = ((MB, 0) if not MALE else (MK, 60)); ea, g = asr_err(tmp, h, carrier(mm, ss), mm, ss); et, det = tone_err(tmp, tones)
        if bs is None or (ea + et) < bs[0]: bs = (ea + et, tt); os.replace(tmp, sl)
        if ea + et == 0: break
    os.remove(out + '.wav')
    return {'n': out, 'err': best[0][0], 'asr_err': best[0][1], 'how': best[1], 'heard': best[2], 'tones': best[3], 'ns': sl, 'serr': bs[0]}

t0 = time.time(); n = 0
for h, p in W.items():
    if h in mp: continue
    try: mp[h] = make(h, p)
    except Exception as ex: mp[h] = {'n': None, 'err': 99, 'x': str(ex)[:200]}
    n += 1
    if n % 20 == 0:
        json.dump(mp, open(MAP, 'w', encoding='utf-8'), ensure_ascii=False)
        print(n, len(W), round(time.time() - t0), 'bad', sum(1 for x in mp.values() if x['err'] > 0), flush=True)
json.dump(mp, open(MAP, 'w', encoding='utf-8'), ensure_ascii=False)
print('DONE', len(mp), 'bad', sum(1 for x in mp.values() if x['err'] > 0), 'slow bad', sum(1 for x in mp.values() if x.get('serr', 0) > 0), flush=True)
