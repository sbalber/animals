"""Soundtrack of the pyramids film and the page's sounds. Run from video-work/ after tools/voice/make.py lines pyramids_lines."""
from whale_audio import *
import whale_audio
whale_audio.V = 'voice/lines2/'
if __name__ == '__main__':
    soundtrack('pyramids', 201, 209, np.zeros(0))
    for k, n in enumerate(('tomb', 'tallest', 'hieroglyphs', 'sphinx', 'workers', 'maya'), 211): m4a('fact-pyramids-' + n, joined(k))
    m4a('pyramids-build', joined(221, .3)); m4a('pyramids-done', joined(222, .3)); m4a('pyramids-hello', joined(223, .35)); m4a('pyramids-hint', joined(224))
