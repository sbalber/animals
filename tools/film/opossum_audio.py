"""The opossum film: spoken lines + music -> opossum-sound.wav, opossum_timing.json and the page's sounds (whale_audio.py does the work). Run inside video-work/ before opossum.py render."""
from whale_audio import *
import whale_audio
whale_audio.V = 'voice/lines2/'
if __name__ == '__main__':
    soundtrack('opossum', 1001, 1009, np.zeros(0))
    for k, n in enumerate(['kangaroo', 'bridge', 'bee', 'back', 'play', 'teeth'], 1011): m4a('fact-opossum-' + n, joined(k))
    m4a('opossum-lamp', joined(1021, .3))
    for i, n in enumerate(['opossum-count-1', 'opossum-count-2', 'opossum-count-3', 'opossum-count-4', 'opossum-count-5', 'opossum-count-6', 'opossum-count-7']): m4a(n, np.concatenate([np.zeros(R // 20), breath(f'1022-{i}'), np.zeros(R // 10)]))
    m4a('opossum-done', joined(1029, .3))
    m4a('opossum-hello', joined(1030, .3))
