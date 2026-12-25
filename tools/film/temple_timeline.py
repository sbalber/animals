"""Timing of the temple film. temple_timing.json holds the length of every spoken breath; temple_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'temple_timing.json')))
PAUSE = .6      # between breaths of one clip
LONG = {(1501, 0): 1.1, (1501, 1): .9, (1501, 2): 1.2, (1501, 3): 1.2, (1501, 4): 1.8, (1502, 0): .8, (1502, 1): 1.6, (1502, 2): 1.4, (1502, 3): 1.6, (1503, 0): .6, (1503, 1): 1.6, (1503, 2): 1.3, (1503, 3): 2.0, (1503, 4): 1.7, (1504, 0): .8, (1504, 1): 1.2, (1504, 2): .7, (1504, 3): 1.4, (1504, 4): 2.8, (1505, 0): 1.3, (1505, 1): 1.5, (1505, 2): .9, (1505, 3): .7, (1506, 0): 1.0, (1506, 1): 2.6, (1506, 2): 1.2, (1506, 3): 1.6, (1507, 0): 1.0, (1507, 1): 1.9, (1507, 2): 1.7, (1507, 3): 1.0, (1507, 4): 1.6, (1508, 0): 1.4, (1508, 1): 1.4, (1508, 2): 1.6, (1508, 3): 2.0, (1509, 0): 1.4, (1509, 1): 1.9, (1509, 2): .7, (1509, 3): .4}       # (clip, breath): a longer rest after it, where the picture needs time
# The Levites' tune after the last breath of 1505: seconds from its start, instrument, note (MIDI), length. temple_audio.py plays it and the picture follows it.
BEAT = .42
TUNE = [(b * BEAT, n, m, d) for b, n, m, d in ((0, 'harp', 48, 1), (1, 'lyre', 76, 1), (2, 'lyre', 79, 1), (3, 'cymbals', 0, 1), (4, 'harp', 45, 1), (5, 'lyre', 72, 1), (6, 'lyre', 76, 1), (7, 'cymbals', 0, 1), (8, 'trumpet', 67, .5), (9, 'trumpet', 67, .4), (10, 'trumpet', 72, 1.1), (10, 'harp', 48, 1.2), (10, 'lyre', 76, 1.2), (10, 'cymbals', 0, 1))]
SONG = 5.6
START, AT, t = {}, {}, 3.6
for k in range(1501, 1510):
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
        if (k, i) == (1505, 3): AT['song'] = t; t += SONG
    t += .4
END = round(t + 2.4, 2)
at = lambda k, i: START[k, i]
