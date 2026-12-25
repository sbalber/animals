"""The tarantula film: spoken lines + music -> tarantula-sound.wav, tarantula_timing.json and the page's sounds (whale_audio.py does the work). Run inside video-work/ before tarantula.py render."""
from whale_audio import *
import whale_audio
whale_audio.V = 'voice/lines2/'
if __name__ == '__main__':
    soundtrack('tarantula', 1201, 1209, np.zeros(0))
    for k, n in enumerate(['legs', 'burrow', 'hair', 'molt', 'old', 'giant'], 1211): m4a('fact-tarantula-' + n, joined(k))
    m4a('tarantula-maze', joined(1221, .3))
    for i, n in enumerate(['tarantula-next-1', 'tarantula-next-2']): m4a(n, np.concatenate([np.zeros(R // 20), breath(f'1222-{i}'), np.zeros(R // 10)]))
    m4a('tarantula-done', joined(1224, .3))
    m4a('tarantula-hello', joined(1225, .3))
