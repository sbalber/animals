"""The rabbit film: spoken lines + music -> rabbit-sound.wav, rabbit_timing.json and the page's sounds (whale_audio.py does the work). Run inside video-work/ before rabbit.py render."""
from whale_audio import *
import whale_audio
whale_audio.V = 'voice/lines2/'
def thump():
    """Three soft, low blows of a foot on earth in 1.6 s, one at the start of each third, as rabbit.py draws them. Made up here, for illustration only, and always labelled so."""
    rng = np.random.default_rng(13); o = np.zeros(int(1.6 * R)); low = lambda x, f: sosfiltfilt(butter(2, f, 'low', fs=R, output='sos'), x)
    for start, v in ((.02, .85), (.553, .92), (1.087, 1.)):
        n = int(.5 * R); u = np.arange(n) / R; ph = np.cumsum(62 + 95 * np.exp(-u * 26)) / R     # the pitch falls quickly, like a drum
        y = np.sin(2 * np.pi * ph) * np.exp(-u * 11) + .45 * np.sin(4 * np.pi * ph + .4) * np.exp(-u * 17) + .22 * np.sin(6 * np.pi * ph) * np.exp(-u * 24)     # the overtones are what a small loudspeaker plays
        hiss = low(rng.standard_normal(n), 900); y += .5 * hiss / np.abs(hiss).max() * np.exp(-u * 38); i = int(start * R); o[i:i + n] += v * y * np.minimum(1, u / .004) * np.minimum(1, (.5 - u) / .05)
    return np.tanh(o / np.abs(o).max() * 1.3) * .7
spoken = whale_audio.breath
def breath(name, *a): return thump() if name == '1307-2' else spoken(name, *a)     # the alarm is a made-up thump, whole, so that its three beats fall on the thirds that the picture uses
if __name__ == '__main__':
    whale_audio.breath = breath
    m4a('rabbit-thump', thump())
    soundtrack('rabbit', 1301, 1309, np.zeros(0))
    for k, n in enumerate(['old', 'teeth', 'grow', 'city', 'thump', 'kits'], 1311): m4a('fact-rabbit-' + n, joined(k))
    m4a('rabbit-listen', joined(1321, .3))
    for i, n in enumerate(['rabbit-right-camel', 'rabbit-right-whale', 'rabbit-right-penguin', 'rabbit-right-bear', 'rabbit-right-hippo', 'rabbit-right-rabbit']): m4a(n, np.concatenate([np.zeros(R // 20), breath(f'1322-{i}'), np.zeros(R // 10)]))
    m4a('rabbit-miss', joined(1328, .3))
    m4a('rabbit-done', joined(1329, .3))
    m4a('rabbit-hello', joined(1330, .3))
