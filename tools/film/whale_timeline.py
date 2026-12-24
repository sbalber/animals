"""Timing of the whale film. whale_timing.json holds the length of every spoken breath; whale_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'whale_timing.json')))
SONG = 7.4      # the real whale recording
PAUSE = .42     # between breaths of one clip
LONG = {(31, 0): .55, (32, 2): .6, (32, 3): .9, (34, 5): .6, (35, 4): 1.0, (36, 0): .7, (39, 0): .6, (39, 2): .7}
START, AT, t = {}, {}, 3.6
for k in range(31, 40):
    if k == 38: AT['song'] = t; t += SONG + .3
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
    t += {36: .7, 37: .1, 39: 0}.get(k, .75)
END = round(t + 2.6, 2)
at = lambda k, i: START[k, i]
