"""Soundtrack of the bear film and the bear page's sounds. Run from video-work/ after tools/voice/make.py lines bear_lines."""
from penguin_audio import *
def bear_call():
    """A mother bear and her cubs in Denali (US National Park Service, public domain). Cut and set in level only."""
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'recordings/nps-bear-with-cubs.mp3', '-f', 'f32le', '-ar', str(R), '-ac', '1', '-'], capture_output=True, check=True).stdout, np.float32)[:int(5.4 * R)].astype(float)
    n = R // 50; x[:n] *= np.linspace(0, 1, n); x[-20 * n:] *= np.linspace(1, 0, 20 * n)
    return x / np.abs(x).max() * .6
if __name__ == '__main__':
    call = bear_call(); soundtrack('bear', 101, 110, call); m4a('bear-call', call)
    for k, n in enumerate(('winter', 'cubs', 'salmon', 'polar', 'panda', 'redpanda'), 111): m4a('fact-bear-' + n, joined(k))
    one = lambda n: np.concatenate([breath(n), np.zeros(R // 10)])
    m4a('bear-sums', joined(121, .3)); m4a('bear-miss', joined(124, .3)); m4a('bear-done', np.concatenate([one('123-4'), np.zeros(R // 4), joined(125, .3)]))
    for i in range(5): m4a(f'bear-ask-{i + 1}', one(f'122-{i}'))
    for i in range(4): m4a(f'bear-right-{i + 1}', one(f'123-{i}'))
