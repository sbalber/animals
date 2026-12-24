"""Timing of the penguin film. penguin_timing.json holds the length of every spoken breath; penguin_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'penguin_timing.json')))
SONG = 5.2      # the real penguin calls
PAUSE = .42     # between breaths of one clip
LONG = {(61, 1): .55, (61, 3): .7, (61, 4): .6, (62, 0): .8, (62, 1): .2, (62, 2): .6, (62, 4): .9, (62, 5): .15, (63, 0): .6, (64, 1): .6, (65, 0): .6, (65, 1): .9, (65, 3): 1.0, (65, 4): .6, (66, 0): .7, (66, 2): .6, (67, 0): .5, (67, 1): .8, (69, 0): .8, (69, 1): .7, (69, 2): .6, (69, 3): .7, (69, 4): .8}
START, AT, t = {}, {}, 3.6
for k in range(61, 70):
    if k == 69: AT['song'] = t; t += SONG + .3
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
    t += {67: .9, 68: .1, 69: 0}.get(k, .75)
END = round(t + 2.6, 2)
at = lambda k, i: START[k, i]
