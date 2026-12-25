"""The temple film: spoken lines + music -> temple-sound.wav, temple_timing.json and the page's sounds (whale_audio.py does the work). Run inside video-work/ before temple.py render.
The four instruments are made here by the computer, for illustration only: nobody knows how they really sounded. All are in C major, like the film's music."""
from whale_audio import *
import whale_audio
from temple_timeline import TUNE, SONG
whale_audio.V = 'voice/lines2/'
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def pluck(m, dur, bright, decay, seed=5, soft=.5):
    """A plucked string (Karplus-Strong): a burst of noise goes round a loop that slowly takes its edge off (soft: how fast)."""
    f = hz(m); p = R / f; n = int(p - soft); a = p - soft - n; e = np.random.default_rng(seed).uniform(-1, 1, n); e = uniform_filter1d(e - e.mean(), max(1, int(n * (1 - bright) * .3)), mode='wrap')
    x = np.zeros(int(dur * R)); x[:n] = e * np.sin(np.pi * np.arange(n) / n) ** .3; g = 10 ** (-3 / (f * decay))     # the loop: a delay of p samples, its last part between two samples, and a two-point mean
    den = np.zeros(n + 3); den[0] = 1; den[n:n + 3] -= g * np.convolve([1 - soft, soft], [1 - a, a]); y = lfilter([1.], den, x); k = int(.05 * R); y[-k:] *= np.linspace(1, 0, k)
    return sosfilt(butter(1, 45, 'high', fs=R, output='sos'), y) / np.abs(y).max()
def shaped(y, a=.004, r=.12): n, k = int(a * R), int(r * R); y = y.copy(); y[:n] *= np.linspace(0, 1, n); y[-k:] *= np.linspace(1, 0, k) ** 1.5; return y
def harp(m=48, d=1.): return shaped(pluck(m, d, .35, 2.6) + .55 * pluck(m + 12, d, .5, 1.8, 6) + .22 * np.roll(pluck(m + 19, d, .5, 1.2, 7), 900)) / 1.6      # large: low, round, long
def lyre(m=76, d=.8): return shaped(pluck(m, d, .8, 1.8, 8, .12) + .35 * np.concatenate([np.zeros(2600), pluck(m, d, .8, 1.5, 9, .12)])[:int(d * R)]) / 1.35       # small: high and quick, the string is touched twice
def cymbals(d=.9):
    """Small bronze plates that meet softly."""
    s = np.arange(int(d * R)) / R; y = sum(v * np.sin(2 * np.pi * f * s * (1 + .0006 * np.sin(2 * np.pi * 5 * s)) + i) * np.exp(-q * s) for i, (f, v, q) in enumerate(((2093, .8, 5), (2107, .6, 5.5), (3140, .45, 7), (4710, .4, 9), (5990, .28, 12), (7430, .18, 16)))); w = sosfilt(butter(2, (4200, 11000), 'band', fs=R, output='sos'), np.random.default_rng(3).standard_normal(len(s))) * np.exp(-16 * s) * .9
    return shaped((y + w) * np.minimum(1, s / .006), .003, .2) / 2.6
def trumpet(m=67, d=.75):
    """A long straight tube, blown gently: the tone opens and closes with the breath."""
    s = np.arange(int(d * R)) / R; f = hz(m) * (1 - .03 * np.exp(-s * 38)) * (1 + .003 * np.sin(2 * np.pi * 5.2 * s) * np.minimum(1, s / .35)); ph = 2 * np.pi * np.cumsum(f) / R; e = np.interp(s, [0, .05, .14, d - .16, d], [0, 1, .84, .72, 0])
    y = sum(np.sin(k * ph) * v * e ** (1 + .45 * k) for k, v in enumerate((1, .8, .62, .4, .25, .15, .09, .05), 1)); b = sosfilt(butter(2, (900, 3000), 'band', fs=R, output='sos'), np.random.default_rng(4).standard_normal(len(s))) * .03 * e
    return shaped((y + b) / 2.6, .004, .06)
def even(y, level=.13): e = np.sqrt(uniform_filter1d(y ** 2, R // 8)).max(); y = y * level / e; return np.tanh(y * 1.2) / 1.2
NOTES = {'harp': (harp, .15), 'lyre': (lyre, .12), 'cymbals': (cymbals, .075), 'trumpet': (trumpet, .13)}      # and how loud each is
def tune():
    """The Levites' tune under the end of clip 1505, with a little of the court's echo."""
    y = np.zeros(int(SONG * R))
    for at_, n, m, d in TUNE:
        f, v = NOTES[n]; s = even(f(d=d) if n == 'cymbals' else f(m, d), v); i = int(at_ * R); s = s[:len(y) - i]; y[i:i + len(s)] += s
    ir = np.random.default_rng(2).standard_normal(R // 2) * np.exp(-np.arange(R // 2) / R * 9); ir /= np.sqrt((ir ** 2).sum()); return np.tanh(1.25 * (y + .14 * fftconvolve(y, ir)[:len(y)])) * np.interp(np.arange(len(y)) / R, [0, SONG - .5, SONG], [1, 1, 0])
def notes():
    for n, (f, v) in NOTES.items(): m4a('temple-note-' + n, even(f(), v * 1.35))
if __name__ == '__main__':
    soundtrack('temple', 1501, 1509, tune()); notes()
    for k, n in enumerate(['first', 'herod', 'trip', 'music', 'menorah', 'wall'], 1511): m4a('fact-temple-' + n, joined(k))
    m4a('temple-band', joined(1521, .3))
    m4a('temple-turn', joined(1522, .3))
    m4a('temple-miss', joined(1523, .3))
    m4a('temple-more', joined(1524, .3))
    m4a('temple-done', joined(1525, .3))
    m4a('temple-hello', joined(1526, .3))
