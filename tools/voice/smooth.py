"""Takes the roughness out of converted speech. The vocoder redraws pitch every 20 ms, which is heard as jitter; here the voiced periods are laid again on a smooth pitch contour. Also adds the treble the 16 kHz conversion lacks."""
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.ndimage import binary_closing, binary_opening, gaussian_filter1d as gauss
from scipy.signal import butter, resample_poly, sosfiltfilt
def band(x, sr, lo=None, hi=None, n=4): return sosfiltfilt(butter(n, (lo, hi) if lo and hi else lo or hi, 'band' if lo and hi else 'high' if lo else 'low', fs=sr, output='sos'), x)
def pitch(x, sr=16000, hop=160, win=640, lo=60, hi=350):
    """Pitch, periodicity 0..1 and level for every hop: normalised cross-correlation with the best path through 8 candidates."""
    x = band(x, sr, hi=900); L = sr // lo; a = sliding_window_view(np.pad(x, (win // 2, win // 2 + L + hop)), win + L)[::hop]; A = a[:, :win]; l0 = sr // hi
    n = np.array([(A * a[:, l:l + win]).sum(1) / np.sqrt((A ** 2).sum(1) * (a[:, l:l + win] ** 2).sum(1) + 1e-9) for l in range(l0, L)]).T
    c = n - .0004 * np.arange(l0, L); lg = np.log(np.arange(l0, L)); top = np.argsort(-c, 1)[:, :8]; s = c[0, top[0]]; back = []
    for t in range(1, len(c)):
        q = s[None] - .6 * np.minimum(np.abs(lg[top[t]][:, None] - lg[top[t - 1]][None]), .7); b = q.argmax(1); back.append(b); s = q[np.arange(8), b] + c[t, top[t]]
    k = int(s.argmax()); P = [top[-1, k]]
    for t in range(len(c) - 2, -1, -1): k = back[t][k]; P.append(top[t, k])
    P = np.array(P[::-1]); f = np.empty(len(P))
    for t, p in enumerate(P):
        d = 0
        if 0 < p < n.shape[1] - 1: u, v, w = n[t, p - 1:p + 2]; d = np.clip(.5 * (u - w) / (u - 2 * v + w - 1e-9), -.5, .5)
        f[t] = sr / (l0 + p + d)
    return f, n[np.arange(len(P)), P], np.sqrt((A ** 2).mean(1))
def steady(y, sr=16000, smooth=2., avg=.5, lively=1., up=3, sure=.8):
    """smooth: contour smoothing in 10 ms steps. avg: how far each period is averaged with its neighbours. lively: widens the melody.
    Only clearly voiced stretches (periodicity above sure) are touched, and a period is averaged only with neighbours that look like it, so consonants stay crisp."""
    F, r, e = pitch(y, sr); v = binary_opening(binary_closing((r > sure) & (e > e.max() * .04), iterations=1), iterations=2)[:len(y) // 160 + 1]; F = F[:len(v)]
    if v.sum() < 8: return y
    mid = np.median(np.log(F[v])); y = resample_poly(y, up, 1); sr *= up; hop = 160 * up; o = y.astype(np.float64); lp = band(y, sr, hi=1000, n=3); i = 0; w5 = np.exp(-.5 * (np.arange(-2, 3) / avg) ** 2)
    while i < len(v):
        if not v[i]: i += 1; continue
        j = i
        while j < len(v) and v[j]: j += 1
        a, b = i * hop, min(len(y) - 1, (j - 1) * hop); l = np.log(F[i:j]); slow = gauss(l, 6, mode='nearest'); l = np.where(np.abs(l - slow) > .25, slow, l); at = np.arange(i, j) * hop; i = j
        raw = lambda t: sr / np.exp(np.interp(t, at, l)); aim = gauss(l, smooth, mode='nearest'); aim = aim + np.clip((lively - 1) * (gauss(aim, 4, mode='nearest') - mid), -.2, .2); per = lambda t: sr / np.exp(np.interp(t, at, aim))
        M = [int(a + np.argmax(np.abs(lp[a:a + int(raw(a)) + 1])))]  # one mark in every period
        while True:
            p = raw(M[-1]); c = int(M[-1] + p); w = int(p * .13) + 1; h = int(p * .6)
            if c + h + w >= min(b + int(p * .5), len(y) - 1) or M[-1] < h: break
            g = lp[M[-1] - h:M[-1] + h]; M.append(c - w + int(np.argmax([(g @ lp[c + d - h:c + d + h]) / np.sqrt((lp[c + d - h:c + d + h] ** 2).sum() + 1e-9) for d in range(-w, w + 1)])))
        if len(M) < 5: continue
        M = np.array(M); O = [float(M[0])]
        while O[-1] + per(O[-1]) <= M[-1] + 1: O.append(O[-1] + per(O[-1]))
        if len(O) < 4: continue
        O = M[0] + (np.array(O) - M[0]) * (M[-1] - M[0]) / (O[-1] - M[0]); acc, W = np.zeros(len(y)), np.zeros(len(y))
        for t in O:
            k = int(np.argmin(np.abs(M - t))); p = int(min(per(t), raw(t))); c = int(round(t)); h = np.hanning(2 * p + 1); s, z = np.zeros(2 * p + 1), 0
            if c < p or c + p + 1 > len(y): continue
            if M[k] < p or M[k] + p + 1 > len(y): continue
            own = y[M[k] - p:M[k] + p + 1]; nrg = np.sqrt((own ** 2).sum()) + 1e-9
            for d, q in zip(range(-2, 3), w5):
                if 0 <= k + d < len(M) and M[k + d] >= p and M[k + d] + p + 1 <= len(y):
                    n_ = y[M[k + d] - p:M[k + d] + p + 1]; q *= 1 if d == 0 else np.clip(((own @ n_) / nrg / (np.sqrt((n_ ** 2).sum()) + 1e-9) - .75) / .15, 0, 1); s += q * n_; z += q
            if z: acc[c - p:c + p + 1] += s / z * h; W[c - p:c + p + 1] += h
        f = np.zeros(len(y)); f[M[0]:M[-1]] = 1; n = int(.008 * sr); f = np.convolve(f, np.ones(n) / n, 'same') * (W > .05); o = o * (1 - f) + f * acc / np.maximum(W, .3)
    return resample_poly(o, 1, up).astype(np.float32)
def treble(y, x, voiced=-38., hiss=2.):
    """y at 16 kHz and the synthetic source x at 48 kHz -> 48 kHz. The top band comes from x, at the levels measured in the narrator's own recordings (dB): voiced against 0.2-4 kHz, hiss against 5-7 kHz."""
    S = 48000; F, r, e = pitch(y); v = gauss(((r > .7) & (e > e.max() * .05)).astype(float), 1.); y = resample_poly(y, 3, 1); n = min(len(y), len(x)); y, x = y[:n], x[:n]; env = lambda q: np.sqrt(np.convolve(q ** 2, np.ones(480) / 480, 'same'))[::480]
    a, b = env(band(y, S, 300, 6000)), env(band(x, S, 300, 6000)); a, b = np.log(a + a.max() * .01), np.log(b + b.max() * .01); m = min(len(a), len(b)); lag = max(range(-3, 4), key=lambda l: np.corrcoef(a[5:m - 5], np.roll(b, l)[5:m - 5])[0, 1])
    top = np.roll(band(x, S, lo=7300, n=6), lag * 480); T, A, M = env(top), env(band(y, S, 200, 4000)), env(band(y, S, 5000, 7000)); m = min(len(T), len(v)); T, A, M, v = T[:m], A[:m], M[:m], v[:m]; live = A + M > (A + M).max() * .02; db = lambda q: 20 * np.log10(q + 1e-7)
    on, off = live & (v > .8), live & (v < .2); gv = voiced + (db(A[on]) - db(T[on])).mean() if on.sum() > 3 else 0; gu = hiss + (db(M[off]) - db(T[off])).mean() if off.sum() > 3 else gv
    return y + top * 10 ** (np.interp(np.arange(n), np.arange(m) * 480, np.clip(v * gv + (1 - v) * gu, -30, 10)) / 20)
