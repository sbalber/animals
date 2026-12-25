"""Timing of the kangaroo film. kangaroo_timing.json holds the length of every spoken breath; kangaroo_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kangaroo_timing.json')))
PAUSE = .42     # between breaths of one clip
LONG = {(401, 0): .7, (401, 1): .7, (401, 2): .9, (402, 0): .25, (402, 1): .7, (402, 2): .9, (402, 3): .3, (402, 4): .8, (402, 5): .8, (403, 0): 1.0, (403, 1): .8, (403, 2): .8, (403, 3): .9, (404, 0): .8, (404, 1): .9, (404, 2): .9, (405, 0): .7, (405, 1): 1.2, (405, 2): .8, (405, 3): .9, (406, 0): .8, (406, 1): .6, (406, 2): 1.0, (407, 0): .8, (407, 1): .5, (407, 2): .7, (407, 3): .6, (407, 4): 1.0, (408, 0): .5, (408, 1): .7, (408, 2): .7, (408, 3): .8, (409, 0): 1.1, (409, 1): .8, (409, 2): .6}
START, AT, t = {}, {}, 3.6
for k in range(401, 410):
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
    t += {409: 0}.get(k, .75)
END = round(t + 2.8, 2)
AT['song'] = END    # no recording of a kangaroo was found: nothing is played, and the music only quietens at the very end
at = lambda k, i: START[k, i]
