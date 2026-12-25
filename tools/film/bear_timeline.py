"""Timing of the bear film. bear_timing.json holds the length of every spoken breath; bear_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bear_timing.json')))
SONG = 5.6      # the real recording of a mother bear and cubs
PAUSE = .42     # between breaths of one clip
LONG = {(101, 1): .6, (102, 0): .7, (102, 2): .7, (102, 4): .6, (103, 0): .6, (103, 1): 1.0, (103, 2): .6, (104, 0): .7, (104, 1): .7, (104, 2): .7, (104, 3): .7, (105, 0): .7, (105, 2): .7, (105, 3): .7, (106, 0): .7, (106, 1): .9, (106, 2): 1.0, (106, 3): .7, (106, 4): .8, (106, 5): .6, (106, 6): .9, (107, 0): .7, (107, 1): .5, (108, 0): .8, (108, 1): .7, (108, 2): .7, (109, 0): .8, (109, 1): .7, (109, 3): .7}
START, AT, t = {}, {}, 3.6
for k in range(101, 111):
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
        if (k, i) == (110, 0): AT['song'] = t; t += SONG + .3
    t += {106: 1.0, 109: .8, 110: 0}.get(k, .75)
END = round(t + 2.6, 2)
at = lambda k, i: START[k, i]
