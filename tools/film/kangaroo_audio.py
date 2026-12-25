"""Kangaroo film: spoken lines + music -> kangaroo-sound.wav, kangaroo_timing.json and the page's sounds (whale_audio.py does the work). Run inside video-work/ before kangaroo.py render."""
from whale_audio import *
import whale_audio
whale_audio.V = 'voice/lines2/'
SHAPES = 'circle triangle square star heart moon'.split()
if __name__ == '__main__':
    soundtrack('kangaroo', 401, 409, np.zeros(0))
    for k, n in enumerate(('journey', 'jump', 'bean', 'pouch', 'giant', 'family'), 411): m4a('fact-kangaroo-' + n, joined(k))
    m4a('kangaroo-hop', joined(421, .3)); m4a('kangaroo-miss', joined(428)); m4a('kangaroo-done', joined(429, .3)); m4a('kangaroo-hello', joined(430, .3))
    for k, n in enumerate(SHAPES, 422): m4a('kangaroo-hop-' + n, joined(k))
