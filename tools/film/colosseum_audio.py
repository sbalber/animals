"""The colosseum film: spoken lines + music -> colosseum-sound.wav, colosseum_timing.json and the page's sounds (whale_audio.py does the work). Run inside video-work/ before colosseum.py render."""
from whale_audio import *
import whale_audio
whale_audio.V = 'voice/lines2/'
if __name__ == '__main__':
    soundtrack('colosseum', 1401, 1409, np.zeros(0))
    for k, n in enumerate(['old', 'seats', 'ticket', 'shade', 'lift', 'arch'], 1411): m4a('fact-colosseum-' + n, joined(k))
    m4a('colosseum-mosaic', joined(1421, .3))
    for i, n in enumerate(['colosseum-picture-1', 'colosseum-picture-2', 'colosseum-picture-3']): m4a(n, np.concatenate([np.zeros(R // 20), breath(f'1422-{i}'), np.zeros(R // 10)]))
    m4a('colosseum-done', joined(1425, .3))
    m4a('colosseum-hello', joined(1426, .3))
