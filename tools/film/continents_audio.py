#!/usr/bin/env python3.11
"""Sound of the continents film and page. Works like pyramids_audio.py. Run from video-work/."""
from whale_audio import *
import whale_audio
whale_audio.V = 'voice/lines2/'

if __name__ == '__main__':
    soundtrack('continents', 501, 509, np.zeros(0))
    for k, n in enumerate(('pangaea', 'coasts', 'mesosaurus', 'himalaya', 'nails', 'atlantic'), 511): m4a('fact-continents-' + n, joined(k))
    m4a('continents-join', joined(521, .3))
    for k, n in enumerate(('north', 'south', 'africa', 'eurasia', 'india', 'antarctica', 'australia'), 522): m4a('continents-name-' + n, joined(k))
    m4a('continents-hint', joined(529, .25)); m4a('continents-done', joined(530, .3)); m4a('continents-hello', joined(531, .35))
