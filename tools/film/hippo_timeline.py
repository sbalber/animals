"""Timing of the hippo film. hippo_timing.json holds the length of every spoken breath; hippo_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hippo_timing.json')))
SONG = 3.4      # the call, made by hippo_audio.py
PAUSE = .42     # between breaths of one clip
LONG = {(301, 0): .6, (301, 1): .6, (301, 2): .6, (301, 3): .6, (302, 0): .7, (302, 1): .7, (303, 0): .7, (303, 2): .7, (303, 3): .8, (303, 4): 1.0, (304, 0): .8, (304, 1): 1.0, (304, 2): .6, (305, 0): .6, (305, 1): .6, (305, 2): 1.2, (306, 0): 2.0, (306, 1): .8, (306, 2): .8, (306, 3): .8, (307, 0): .8, (307, 1): .7, (308, 0): .6, (308, 2): .9, (308, 3): .7, (309, 0): .9}
START, AT, t = {}, {}, 3.6
for k in range(301, 311):
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
        if (k, i) == (310, 0): AT['song'] = t; t += SONG + .3
    t += {303: .5, 306: .9, 310: 0}.get(k, .75)
END = round(t + 2.6, 2)
at = lambda k, i: START[k, i]
