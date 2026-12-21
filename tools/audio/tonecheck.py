"""Tone check for single words: measure the pitch of each syllable and compare its shape with the expected tone.

expected(pinyin_display, hanzi) -> list of surface tones (1-4, 5 = neutral), with 3-3 sandhi applied.
check(wav, tones, male, ref) -> (mismatches, details)
Tone shapes (semitones, relative to the speaker's reference pitch `ref`):
  1 high and level · 2 rising · 3 low or dipping · 4 high-falling · 5 neutral (not checked)
"""
import numpy as np, parselmouth, re, sys
sys.path.insert(0, '/home/claude/tts')
import pron

def expected(h, p):
    sy = pron.align(h, p) if p else None
    if not sy: sy = pron.rules(h)
    t = [s[1] if s[0] != 'r' else None for s in sy]
    t = [x for x in t if x is not None]
    # 3-3 sandhi inside a word: every 3rd tone before another 3rd tone becomes 2nd
    for i in range(len(t) - 1):
        if t[i] == 3 and t[i + 1] == 3: t[i] = 2
    return t

def st(f): return 12 * np.log2(np.maximum(f, 1) / 100.0)

def contour(wav, male):
    snd = parselmouth.Sound(wav)
    p = snd.to_pitch_ac(time_step=0.01, pitch_floor=60 if male else 100, pitch_ceiling=300 if male else 500)
    f = p.selected_array['frequency']; t = p.xs()
    it = snd.to_intensity(time_step=0.01); iv = np.interp(t, it.xs(), it.values[0])
    return t, f, iv

def segments(f, iv, n):
    """split the voiced part into n syllables at the deepest intensity dips"""
    v = np.where(f > 0)[0]
    if len(v) < 3 * n: return None
    a, b = v[0], v[-1]
    if n == 1: return [(a, b)]
    sm = np.convolve(iv, np.ones(3) / 3, 'same')
    cand = [i for i in range(a + 4, b - 4) if sm[i] <= sm[i - 1] and sm[i] <= sm[i + 1]]
    # also unvoiced gaps inside the span are natural boundaries
    gaps = [i for i in range(a + 1, b) if f[i] == 0 and f[i - 1] > 0]
    cand = sorted(set(cand + gaps), key=lambda i: (f[i] > 0, sm[i]))
    cuts = []
    minlen = max(4, (b - a) // (n * 3))
    for c in cand:
        if all(abs(c - x) >= minlen for x in cuts + [a, b]): cuts.append(c)
        if len(cuts) == n - 1: break
    if len(cuts) < n - 1:  # fall back to equal parts
        cuts = [a + (b - a) * k // n for k in range(1, n)]
    bounds = [a] + sorted(cuts) + [b]
    return [(bounds[k], bounds[k + 1]) for k in range(n)]

def shape(fs):
    x = st(fs[fs > 0])
    if len(x) < 4: return None
    k = max(1, len(x) // 6); x = x[k:len(x) - k] if len(x) > 2 * k + 3 else x
    q = max(1, len(x) // 4)
    return dict(start=float(np.mean(x[:q])), end=float(np.mean(x[-q:])), lo=float(np.min(x)), hi=float(np.max(x)), mean=float(np.mean(x)),
                lo_at=float(np.argmin(x) / max(1, len(x) - 1)))

def ok(tone, s, ref, last):
    """lenient shape rules (ref = the voice's normal speaking pitch)"""
    if tone == 5 or s is None: return True
    d = s['end'] - s['start']
    if tone == 1: return abs(d) < 3.5 and s['mean'] > ref - 2.5
    if tone == 2: return d >= 1.5 and s['end'] >= s['lo'] + 1.5
    if tone == 3: return s['lo'] <= ref - 2.5 or s['mean'] < ref - 1.5
    if tone == 4: return -d >= (3.0 if last else 2.0) and s['start'] > ref - 2.0
    return True

def check(wav, tones, male=False, ref=None):
    t, f, iv = contour(wav, male)
    seg = segments(f, iv, len(tones))
    if seg is None: return len([x for x in tones if x != 5]), 'no pitch'
    sh = [shape(f[a:b + 1]) for a, b in seg]
    if ref is None:
        allv = st(f[f > 0]); ref = float(np.median(allv))
    bad = 0; det = []
    for k, (tn, s) in enumerate(zip(tones, sh)):
        g = ok(tn, s, ref, k == len(tones) - 1)
        bad += 0 if g else 1
        det.append(f"{tn}{'' if g else '✗'}" + (f"({s['start']:.0f}>{s['end']:.0f}, lo {s['lo']:.0f}, m {s['mean']:.0f})" if s else '(-)'))
    return bad, ' '.join(det) + f' ref {ref:.0f}'
