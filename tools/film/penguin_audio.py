"""Soundtrack of the penguin film and the penguin page's sounds. Run from video-work/ after tools/voice/make.py lines penguin_lines."""
from whale_audio import *
import whale_audio
whale_audio.V = 'voice/lines2/'
def penguin_call():
    """Two real calls (Leipzig Zoo), repeated as a short exchange. The calls themselves are not altered."""
    c = []
    for i in '12':
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'recordings/penguin-leipzig-{i}.ogg', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-'], capture_output=True, check=True).stdout, np.float32).copy()
        n = R // 100; x[:n] *= np.linspace(0, 1, n); x[-3 * n:] *= np.linspace(1, 0, 3 * n); c.append(x / np.abs(x).max() * .6)
    o = np.zeros(int(5.0 * R))
    for s, k, v in ((.15, 0, 1), (.95, 1, .8), (1.95, 0, .9), (2.5, 0, 1), (3.3, 1, .85), (3.95, 1, 1)): i = int(s * R); o[i:i + len(c[k])] += v * c[k]
    return o
if __name__ == '__main__':
    call = penguin_call(); soundtrack('penguin', 61, 69, call); m4a('penguin-call', call)
    for k, n in enumerate(('bird', 'albatross', 'ichthyornis', 'egg', 'huddle', 'giant'), 71): m4a('fact-penguin-' + n, joined(k))
    m4a('penguin-dive', joined(81, .3)); m4a('penguin-done', joined(82, .3))
    for i in range(10): m4a(f'penguin-count-{i + 1}', np.concatenate([breath(f'83-{i}'), np.zeros(R // 10)]))
