"""Speech in the narrator's own voice, with their consent. Everything runs on this computer. Run from video-work/ with VOICE_MODELS set (get_models.sh).
usage: make.py learn RECORDING..   collect the voice from recordings/*.m4a into voice/pool.npy (stays local, never commit it)
       make.py lines whale_lines [KEY..] [--takes N] [--to DIR]   say every breath, or only the given ones (31-0 34-3), into voice/DIR/*.flac (default lines2)
Each breath is said several times; the take a speech recogniser understands best, in the closest and least rough voice, is kept.
The whale film was made by an earlier version, without smooth.py; its breaths are in voice/lines, as .npz."""
import os, sys
os.environ['OMP_NUM_THREADS'] = os.environ['OPENBLAS_NUM_THREADS'] = '4'; os.environ.setdefault('VOICE_MODELS', 'voice/models')
import difflib, importlib, re, subprocess, numpy as np
from multiprocessing import get_context
def wav(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'recordings/{f}.m4a', '-f', 'f32le', '-ar', '16000', '-ac', '1', '-'], capture_output=True, check=True).stdout, np.float32)
def learn(f):
    import convert, check, smooth; convert.init(); x = wav(f); P = []; H = []
    for i in range(0, len(x) - 16000, 320000):
        y = x[i:i + 320000]; F = convert.features(y); e = np.array([np.sqrt((y[k * 320:k * 320 + 400] ** 2).mean()) for k in range(len(F))]); p, c, _ = smooth.pitch(y, hop=320); m = e > e.max() * .02; P.append(F[m]); H.append(np.stack([p, c], 1)[:len(F)][m])
    return np.concatenate(P), check.speaker(x), np.concatenate(H)
plain = lambda s: re.sub('יי', 'י', re.sub('וו', 'ו', re.sub('[^א-ת]', '', s)))
def rough(y):
    """Median pitch jitter in cents; the narrator's own recordings give 6 to 9."""
    import smooth; f, r, e = smooth.pitch(y); v = (r > .75) & (e > e.max() * .06); d = np.diff(1200 * np.log2(f), 2)[v[2:] & v[1:-1] & v[:-2]]; return float(np.median(np.abs(d))) if len(d) else 99.
def line(job):
    """One breath. A '|' in both its phonemes and its text marks where a hard one is said in two parts, which are then joined with a short gap."""
    name, (ph, text), takes, to = job; from scipy.ndimage import uniform_filter1d; B = [speak(name, a, b, takes) for a, b in zip(ph.split('|'), text.split('|'))]; out, out48 = [], []
    for _, _, _, w, y, _, _, z in B:
        if len(B) > 1: e = np.sqrt(uniform_filter1d(y.astype(float) ** 2, 320)); i = np.flatnonzero(e > e.max() * .035); a, b = max(0, i[0] - 500), i[-1] + 900; y, z = y[a:b], z[3 * a:3 * b]
        out += [y, np.zeros(1600, np.float32)]; out48 += [z, np.zeros(4800, np.float32)]
    # 24 bits without loss: half the size, and the difference from the original is one part in ten million.
    y = np.concatenate(out48[:-1]).astype(np.float32); y /= max(1, np.abs(y).max() * 1.001); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', '-', '-c:a', 'flac', '-sample_fmt', 's32', '-bits_per_raw_sample', '24', '-compression_level', '12', f'voice/{to}/{name}.flac'], input=y.tobytes(), check=True); return '\n'.join(f'{name} heard {b[1]:.2f} voice {b[2]:.2f} jitter {b[6]:.1f} | {b[5]} | {q}' for b, q in zip(B, text.split('|')))
def speak(name, ph, text, takes):
    import convert, check, hebrew, smooth; from scipy.signal import resample_poly
    if not convert.W: convert.init()
    pool, tune, ref = np.load('voice/pool.npy'), np.load('voice/pitch.npy'), np.load('voice/ref.npy'); st = hebrew.voice('male1'); r = []
    score = lambda x: (lambda h: (difflib.SequenceMatcher(None, plain(h), plain(text), autojunk=False).ratio(), h))(check.hear(x))
    for s in range(1, takes + 1):
        # The source is higher than the narrator: say it faster, then stretch, so it comes down to the narrator's pitch.
        low = (120, 110, 125, 100)[s % 4]; w = hebrew.say(ph, st, speed=.95 * low / 100, seed=s * 100 + int(name[-1]), steps=24); w = resample_poly(w, 160 * low // 5, 147 * 20); x = resample_poly(w, 1, 3).astype(np.float32); r.append((score(x)[0], s, w, x))
    r.sort(key=lambda a: -a[0]); best = None
    for a, s, w, x in r[:max(3, takes // 2)]:
        F = convert.features(x); p, c, _ = smooth.pitch(x, hop=320); n = min(len(F), len(p)); y = convert.vocode(convert.match_pitch(F[:n], np.stack([p, c], 1)[:n], pool, tune)); y = smooth.steady(y, lively=1.2)
        b, h = score(y); near = float(ref @ check.speaker(y)); j = rough(y); v = b + .3 * near - .01 * max(0, j - 6)
        if best is None or v > best[0]: best = (v, b, near, w, y, h, j)
    return best + (smooth.treble(best[4], best[3]).astype(np.float32),)
if __name__ == '__main__':
    os.nice(10); a = sys.argv[2:]; to = a.pop(a.index('--to') + 1) if '--to' in a else 'lines2'; os.makedirs('voice/' + to, exist_ok=True)
    with get_context('spawn').Pool(10) as p:
        if sys.argv[1] == 'learn':
            r = p.map(learn, a); v = sum(x[1] for x in r); np.save('voice/pool.npy', np.concatenate([x[0] for x in r])); np.save('voice/pitch.npy', np.concatenate([x[2] for x in r])); np.save('voice/ref.npy', v / np.linalg.norm(v)); print('%.0f seconds of voice' % (sum(len(x[0]) for x in r) / 50))
        else:
            n = int(a.pop(a.index('--takes') + 1)) if '--takes' in a else 4; a = [x for x in a if x not in ('--takes', '--to')]; D = importlib.import_module(a[0]).D
            for s in p.imap_unordered(line, [(f'{k}-{i}', b, n, to) for k in D for i, b in enumerate(D[k]) if not a[1:] or f'{k}-{i}' in a[1:]]): print(s, flush=True)
