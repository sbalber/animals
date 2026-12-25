"""Soundtrack of the hippo film and the hippo page's sounds. Run from video-work/ after tools/voice/make.py lines hippo_lines."""
from penguin_audio import *
from hippo_timeline import SONG
def hippo_call():
    """A made-up wheeze-honk: one breathy honk and three falling grunts. For illustration only, and always labelled so."""
    rng = np.random.default_rng(7); o = np.zeros(int(SONG * R))
    for start, dur, f0, f1, v in ((.05, 1.0, 190, 120, 1.), (1.25, .5, 105, 82, .9), (1.85, .45, 100, 78, .8), (2.4, .7, 96, 66, .75)):
        n = int(dur * R); u = np.linspace(0, 1, n); f = np.interp(u, [0, .15, 1], [f0 * .8, f0, f1]) * (1 + .02 * np.sin(2 * np.pi * 7 * u * dur)); ph = np.cumsum(f) / R
        s = sum(np.sin(2 * np.pi * k * ph + k) / k ** .9 for k in range(1, 28)) * (1 - .45 * (.5 + .5 * np.sin(2 * np.pi * 24 * u * dur))) + .7 * rng.standard_normal(n) * np.interp(u, [0, .2, 1], [1, .5, .3])
        y = sum(g * sosfiltfilt(butter(2, (c * .8, c * 1.2), 'band', fs=R, output='sos'), s) for c, g in ((210, 1.), (480, .8), (900, .4), (1900, .12))); e = np.interp(u, [0, .06, .5, 1], [0, 1, .8, 0]) ** 1.3; i = int(start * R); o[i:i + n] += v * y / np.abs(y).max() * e
    return o / np.abs(o).max() * .6
if __name__ == '__main__':
    call = hippo_call(); soundtrack('hippo', 301, 310, call); m4a('hippo-call', call)
    for k, n in enumerate(('elomeryx', 'whale', 'walk', 'mouth', 'fish', 'sunscreen'), 311): m4a('fact-hippo-' + n, joined(k))
    m4a('hippo-brush', joined(321, .3)); m4a('hippo-done', joined(323, .3))
    for i in range(7): m4a(f'hippo-count-{i + 1}', np.concatenate([breath(f'322-{i}'), np.zeros(R // 10)]))
