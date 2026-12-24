"""Soundtrack: cleaned narration, a synthesised camel call and quiet synthesised music."""
import os, subprocess, wave
os.environ.setdefault('OMP_NUM_THREADS', '2'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '2')
import numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, sosfilt, sosfiltfilt, iirpeak, lfilter, fftconvolve
from timeline import *
R = 48000; rng = np.random.default_rng(7)
def load(name):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'recordings/{name}.m4a', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-'], capture_output=True, check=True).stdout
    return sosfiltfilt(butter(2, 75, 'high', fs=R, output='sos'), np.frombuffer(raw, np.float32))
def clip(x, a, b, level=-17.5):
    y = x[int(a * R):int(b * R)].copy(); n = int(.03 * R); y[:n] *= np.linspace(0, 1, n); y[-3 * n:] *= np.linspace(1, 0, 3 * n)
    e = np.sqrt((y[:len(y) // 960 * 960].reshape(-1, 960) ** 2).mean(1)); loud = e[e > e.max() * .1]
    y *= 10 ** (level / 20) / np.sqrt((loud ** 2).mean())
    return np.tanh(y * 1.1) / 1.1
def camel_call():
    """Two groans: a buzzy low source with fluttering roughness, shaped by moving throat and nose resonances."""
    out = np.zeros(int(CALL * R))
    for start, dur, f0, f1, f2 in ((.05, 1.15, 128, 172, 118), (1.35, 1.5, 120, 192, 92)):
        n = int(dur * R); u = np.linspace(0, 1, n)
        f = np.interp(u, [0, .3, .6, 1], [f0, f1, f1 * .93, f2]) * (1 + .025 * np.sin(2 * np.pi * 5.5 * u * dur))
        f *= 1 + .03 * np.interp(np.arange(n), np.arange(0, n, 480), rng.standard_normal(len(np.arange(0, n, 480))))
        ph = np.cumsum(f) / R
        src = sum(np.sin(2 * np.pi * k * ph) / k ** 1.05 for k in range(1, 32)) + .45 * np.sin(np.pi * ph)
        flutter = 1 - np.interp(u, [0, .5, 1], [.35, .45, .75]) * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(np.interp(u, [0, 1], [27, 19])) / R)) ** 2
        src = src * flutter + .16 * rng.standard_normal(n) * flutter
        y = np.zeros(n); B = 960
        for freq0, freq1, q, g in ((330, 520, 5, 1.), (820, 1050, 7, .7), (1900, 2300, 8, .3), (2900, 3100, 8, .12)):
            zi = np.zeros(2); o = np.empty(n)
            for i in range(0, n, B):
                w = np.sin(np.pi * i / n); b, a = iirpeak(freq0 + (freq1 - freq0) * w, q, fs=R); o[i:i + B], zi = lfilter(b, a, src[i:i + B], zi=zi)
            y += g * o
        y = (y + .1 * src) * np.interp(u, [0, .08, .6, 1], [0, 1, .85, 0]) ** 1.2
        i = int(start * R); out[i:i + n] += y[:len(out) - i]
    ir = rng.standard_normal(R // 3) * np.exp(-np.arange(R // 3) / R * 14); ir /= np.sqrt((ir ** 2).sum())
    out += .16 * fftconvolve(out, ir)[:len(out)]
    return np.tanh(out / np.abs(out).max() * 1.4) * .5
def music(n):
    """Soft plucked notes on a slow four-chord loop."""
    y = np.zeros(n + 4 * R); beat = .62
    chords = [(48, 64, 67, 72, 76), (45, 60, 64, 69, 72), (41, 60, 65, 69, 72), (43, 59, 62, 67, 74)]
    for b in range(int(n / R / beat)):
        c = chords[b // 8 % 4]; notes = [(c[1 + [0, 2, 1, 3, 2, 1, 3, 2][b % 8]], .5)] + ([(c[0], .8)] if b % 8 == 0 else [])
        for m, g in notes:
            L = int(2.6 * R); s = np.arange(L) / R; f = 440 * 2 ** ((m - 69) / 12)
            y[int(b * beat * R):][:L] += g * (np.sin(2 * np.pi * f * s) + .25 * np.sin(4 * np.pi * f * s) * np.exp(-4 * s)) * np.exp(-2.1 * s) * np.minimum(1, s / .012)
    return y[:n] / np.abs(y).max()
def save(path, y):
    with wave.open(path, 'wb') as w: w.setparams((1, 2, R, 0, 'NONE', '')); w.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
if __name__ == '__main__':
    os.makedirs('out', exist_ok=True); N = int(END * R); voice = np.zeros(N)
    for k, (a, b) in CUT.items():
        y = clip(load(k), a, b); i = int(AT[k] * R); voice[i:i + len(y)] += y
    call = camel_call(); i = int(AT['call'] * R); voice[i:i + len(call)] += call; save('out/camel-call.wav', call)
    active = uniform_filter1d((np.abs(voice) > .01).astype(float), R // 2) > .02
    duck = uniform_filter1d(np.where(active, .055, .16), R)
    tt = np.arange(N) / R; fade = np.interp(tt, [0, 1, END - 2.5, END], [0, 1, 1, 0])
    mix = voice + music(N) * duck * fade; print('film %.1fs peak %.2f' % (END, np.abs(mix).max())); save('out/sound.wav', mix * .89 / np.abs(mix).max())
    x = load('facts-all'); os.makedirs('out/audio', exist_ok=True)
    for name, a, b in FACTS:
        save(f'out/{name}.wav', clip(x, a, b)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'out/{name}.wav', '-c:a', 'aac', '-b:a', '80k', '-movflags', '+faststart', f'out/audio/fact-{name}.m4a'], check=True); os.remove(f'out/{name}.wav')
