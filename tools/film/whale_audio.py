"""Soundtrack of the whale film and the whale page's sounds. Run from video-work/ after tools/voice/make.py made the breaths in voice/."""
import importlib, json, sys
from audio import *
from scipy.signal import resample_poly, correlate
HERE = os.path.dirname(os.path.abspath(__file__)); V = 'voice/lines/'
def said(name):
    """The file of a breath: newer ones are .flac (48 kHz, 24 bits, half the size), the whale's are .npz. None when there is no such breath."""
    return next((V + name + e for e in ('.flac', '.npz') if os.path.exists(V + name + e)), None)
def breath(name, level=-17.5):
    """One spoken breath. Older lines: the converted voice (16 kHz) with a little of the source speech above 7.4 kHz, so s and sh stay crisp. Trimmed, levelled."""
    f = said(name) or V + name
    if not f.endswith('.npz'):  # newer lines come with their own treble (tools/voice/smooth.py)
        v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32); v = sosfiltfilt(butter(4, 85, 'high', fs=R, output='sos'), v); e = np.sqrt(uniform_filter1d(v ** 2, 960)); i = np.flatnonzero(e > e.max() * .035); return clip(v, max(0, i[0] - 1900) / R, min(len(v), i[-1] + 3600) / R, level)
    z = np.load(f); v = resample_poly(z['out'], 3, 1); s = resample_poly(z['src'], 160, 147); n = min(len(v), len(s)); v, s = v[:n], s[:n]
    e = lambda x: uniform_filter1d(np.abs(x), 480)[::48]
    a, b = e(v), e(s); lag = (int(np.argmax(correlate(a - a.mean(), b - b.mean()))) - len(b) + 1) * 48; lag = lag if abs(lag) < 2400 else 0; s = np.roll(s, lag)
    hi = lambda x, f, to=None: sosfiltfilt(butter(6, f if to is None else (f, to), 'high' if to is None else 'band', fs=R, output='sos'), x)
    k = np.sqrt((hi(v, 5000, 7200) ** 2).mean() / max(1e-12, (hi(s, 5000, 7200) ** 2).mean())); v = hi(v, 85) + .8 * min(k, 3) * hi(s, 7400)
    e = np.sqrt(uniform_filter1d(v ** 2, 960)); i = np.flatnonzero(e > e.max() * .035); a, b = max(0, i[0] - 1900), min(len(v), i[-1] + 3600)
    return clip(v, a / R, b / R, level)
def whale_call():
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'recordings/nps-humpback-glba.mp3', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-'], capture_output=True, check=True).stdout
    x = sosfiltfilt(butter(3, (95, 5000), 'band', fs=R, output='sos'), np.frombuffer(raw, np.float32)); n = R // 5; x[:n] *= np.linspace(0, 1, n); x[-2 * n:] *= np.linspace(1, 0, 2 * n)
    return np.tanh(x / np.abs(x).max() * 1.6) * .62
def m4a(name, y): tmp = f'out/tmp-{name}.wav'; save(tmp, y); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-c:a', 'aac', '-b:a', '80k', '-movflags', '+faststart', f'../assets/audio/{name}.m4a'], check=True); os.remove(tmp)
def joined(k, gap=.42):
    o = []
    for i in range(20):
        if not said(f'{k}-{i}'): break
        o += [breath(f'{k}-{i}'), np.zeros(int(gap * R))]
    return np.concatenate([np.zeros(R // 20)] + o[:-1] + [np.zeros(R // 10)])
def soundtrack(name, first, last, call):
    """Lay every breath, the animal's call and the music into out/<name>-sound.wav; also writes <name>_timing.json."""
    B = {(k, i): breath(f'{k}-{i}') for k in range(first, last + 1) for i in range(20) if said(f'{k}-{i}')}
    json.dump({str(k): [round(len(B[j]) / R, 3) for j in B if j[0] == k] for k in range(first, last + 1)}, open(f'{HERE}/{name}_timing.json', 'w'))
    T = importlib.reload(importlib.import_module(name + '_timeline'))  # read again: the caller may have loaded it with the old lengths
    N = int(T.END * R); voice = np.zeros(N)
    for j, y in B.items(): i = int(T.START[j] * R); voice[i:i + len(y)] += y
    i = int(T.AT['song'] * R); voice[i:i + len(call)] += call; quiet = np.zeros(N); quiet[i - R // 2:i + len(call)] = 1
    active = uniform_filter1d((np.abs(voice) > .01).astype(float), R // 2) > .02
    duck = uniform_filter1d(np.where(active, .05, .15) * (1 - .85 * quiet), R); tt = np.arange(N) / R; fade = np.interp(tt, [0, 1, T.END - 2.5, T.END], [0, 1, 1, 0])
    mix = voice + music(N) * duck * fade; print('film %.1fs peak %.2f' % (T.END, np.abs(mix).max())); save(f'out/{name}-sound.wav', mix * .89 / np.abs(mix).max())
if __name__ == '__main__':
    call = whale_call(); soundtrack('whale', 31, 39, call); m4a('whale-call', call)
    for k, n in ((41, 'whale-biggest'), (42, 'whale-mammal'), (43, 'whale-breath'), (44, 'whale-baleen'), (45, 'whale-dolphin'), (46, 'whale-pakicetus')): m4a('fact-' + n, joined(k))
    m4a('whale-dots', joined(51, .3)); m4a('whale-done', joined(52, .3))
