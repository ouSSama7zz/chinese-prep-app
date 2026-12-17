import parselmouth, numpy as np
from parselmouth.praat import call
def enhance(inp, out, k=1.25, male=False, sr_out=24000):
    snd = parselmouth.Sound(inp)
    lo, hi = (60, 300) if male else (110, 500)
    man = call(snd, "To Manipulation", 0.01, lo, hi)
    pt = call(man, "Extract pitch tier")
    n = call(pt, "Get number of points")
    if n < 3:
        snd.save(out, "WAV"); return 0
    ts = [call(pt, "Get time from index", i + 1) for i in range(n)]
    fs = np.array([call(pt, "Get value at index", i + 1) for i in range(n)])
    st = 12 * np.log2(fs); ref = np.median(st)
    new = 2 ** ((ref + (st - ref) * k) / 12)
    new = np.clip(new, lo * 0.9, hi * 1.1)
    call(pt, "Remove points between", 0, snd.duration)
    for t, f in zip(ts, new): call(pt, "Add point", t, float(f))
    call([pt, man], "Replace pitch tier")
    res = call(man, "Get resynthesis (overlap-add)")
    v = res.values[0]; pk = np.abs(v).max()
    if pk > 0.97: res.values[0] = v / pk * 0.95
    res.save(out, "WAV"); return n
