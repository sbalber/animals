"""The jaguar film: spoken lines + music -> jaguar-sound.wav, jaguar_timing.json and the page's sounds (whale_audio.py does the work). Run inside video-work/ before jaguar.py render."""
from whale_audio import *
import whale_audio
whale_audio.V = 'voice/lines2/'
if __name__ == '__main__':
    soundtrack('jaguar', 1101, 1109, np.zeros(0))
    for k, n in enumerate(['biggest', 'bridge', 'spots', 'swim', 'black', 'cubs'], 1111): m4a('fact-jaguar-' + n, joined(k))
    m4a('jaguar-pairs', joined(1121, .3))
    for i, n in enumerate(['jaguar-pair-jaguar', 'jaguar-pair-zebra', 'jaguar-pair-giraffe', 'jaguar-pair-tiger', 'jaguar-pair-ladybug', 'jaguar-pair-peacock']): m4a(n, np.concatenate([np.zeros(R // 20), breath(f'1122-{i}'), np.zeros(R // 10)]))
    m4a('jaguar-done', joined(1128, .3))
    m4a('jaguar-hello', joined(1129, .3))
