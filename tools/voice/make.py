"""Speech in the narrator's own voice, with their consent. Everything runs on this computer. Run from video-work/ with VOICE_MODELS set (get_models.sh).
usage: make.py learn RECORDING..   collect the voice from recordings/*.m4a into voice/pool.npy (stays local, never commit it)
       make.py lines whale_lines [KEY..] [--takes N]   say every breath, or only the given ones (31-0 34-3), into voice/lines/*.npz
Each breath is said several times; the take a speech recogniser understands best, in the closest voice, is kept."""
import os, sys
os.environ['OMP_NUM_THREADS'] = os.environ['OPENBLAS_NUM_THREADS'] = '4'; os.environ.setdefault('VOICE_MODELS', 'voice/models')
import difflib, importlib, re, subprocess, numpy as np
from multiprocessing import get_context
def wav(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'recordings/{f}.m4a', '-f', 'f32le', '-ar', '16000', '-ac', '1', '-'], capture_output=True, check=True).stdout, np.float32)
def learn(f):
    import convert, check; convert.init(); x = wav(f); P = []
    for i in range(0, len(x) - 16000, 320000):
        y = x[i:i + 320000]; F = convert.features(y); e = np.array([np.sqrt((y[k * 320:k * 320 + 400] ** 2).mean()) for k in range(len(F))]); P.append(F[e > e.max() * .02])
    return np.concatenate(P), check.speaker(x)
plain = lambda s: re.sub('יי', 'י', re.sub('וו', 'ו', re.sub('[^א-ת]', '', s)))
def line(job):
    name, (ph, text), takes = job; import convert, check, hebrew; from scipy.signal import resample_poly
    if not convert.W: convert.init()
    pool, ref = np.load('voice/pool.npy'), np.load('voice/ref.npy'); st = hebrew.voice('male1'); r = []
    score = lambda x: (lambda h: (difflib.SequenceMatcher(None, plain(h), plain(text), autojunk=False).ratio(), h))(check.hear(x))
    for s in range(1, takes + 1):
        w = hebrew.say(ph, st, speed=.95, seed=s * 100 + int(name[-1]), steps=20); x = resample_poly(w, 160, 441).astype(np.float32); r.append((score(x)[0], s, w, x))
    r.sort(key=lambda a: -a[0]); best = None
    for a, s, w, x in r[:max(2, takes // 3)]:
        y = convert.vocode(convert.match(convert.features(x), pool)); b, h = score(y); near = float(ref @ check.speaker(y))
        if best is None or b + .3 * near > best[0]: best = (b + .3 * near, b, near, w, y, h)
    np.savez(f'voice/lines/{name}.npz', src=best[3], out=best[4]); return f'{name} heard {best[1]:.2f} voice {best[2]:.2f} | {best[5]} | {text}'
if __name__ == '__main__':
    os.nice(10); a = sys.argv[2:]; os.makedirs('voice/lines', exist_ok=True)
    with get_context('spawn').Pool(10) as p:
        if sys.argv[1] == 'learn':
            r = p.map(learn, a); v = sum(x[1] for x in r); np.save('voice/pool.npy', np.concatenate([x[0] for x in r])); np.save('voice/ref.npy', v / np.linalg.norm(v)); print('%.0f seconds of voice' % (sum(len(x[0]) for x in r) / 50))
        else:
            n = int(a.pop(a.index('--takes') + 1)) if '--takes' in a else 4; a = [x for x in a if x != '--takes']; D = importlib.import_module(a[0]).D
            for s in p.imap_unordered(line, [(f'{k}-{i}', b, n) for k in D for i, b in enumerate(D[k]) if not a[1:] or f'{k}-{i}' in a[1:]]): print(s, flush=True)
