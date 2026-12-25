"""Timing of the colosseum film. colosseum_timing.json holds the length of every spoken breath; colosseum_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'colosseum_timing.json')))
PAUSE = .55     # between breaths of one clip
# (clip, breath): a longer rest after it, where the picture needs time
LONG = {(1401, 1): .8, (1401, 2): .9, (1401, 3): 1.1, (1402, 0): 1.7, (1402, 1): 1.0, (1402, 2): 2.2, (1402, 3): 1.0, (1403, 1): 1.7, (1403, 2): 2.3, (1403, 3): 1.3, (1404, 0): 1.2, (1404, 1): .8, (1404, 2): 1.0, (1404, 3): 1.0, (1405, 0): 1.3, (1405, 1): 1.1, (1405, 3): 1.4,
        (1406, 0): 1.4, (1406, 1): 3.4, (1406, 2): 2.2, (1407, 0): .9, (1407, 1): 1.7, (1407, 2): 1.0, (1407, 3): 2.4, (1408, 1): 1.1, (1408, 3): 1.6, (1408, 4): .9, (1409, 1): .8, (1409, 2): 1.6}
START, AT, t = {}, {}, 3.6
for k in range(1401, 1410):
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
    t += .85
END = round(t + 2.8, 2)
AT['song'] = END    # no call of its own: the music only quietens at the very end
at = lambda k, i: START[k, i]
