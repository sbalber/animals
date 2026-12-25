"""Timing of the continents film. continents_timing.json holds the length of every spoken breath; continents_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'continents_timing.json')))
PAUSE = .42     # between breaths of one clip
LONG = {(501, 0): .7, (501, 1): .7, (501, 2): .8, (501, 3): .9, (502, 0): .5, (502, 1): .9, (502, 2): .5, (502, 3): .9, (503, 0): .7, (503, 1): .3, (504, 0): .8, (504, 1): .5, (504, 2): .9, (504, 3): .35, (505, 0): .4, (505, 1): .9, (505, 2): .8, (505, 3): .5, (506, 0): .35, (506, 1): .7, (506, 2): .9, (506, 3): .25, (507, 0): .6, (507, 1): .8, (507, 2): .25, (507, 3): .9, (508, 0): .7, (508, 1): .9, (508, 2): .35, (509, 0): .4, (509, 1): .9}
START, AT, t = {}, {}, 3.6
for k in range(501, 510):
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
    t += {509: 0}.get(k, .75)
END = round(t + 2.6, 2)
AT['song'] = END    # continents make no sound: nothing is played, and the music only quietens at the very end
at = lambda k, i: START[k, i]
