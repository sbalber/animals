"""Timing of the tarantula film. tarantula_timing.json holds the length of every spoken breath; tarantula_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tarantula_timing.json')))
PAUSE = .55     # between breaths of one clip
LONG = {(1201, 0): 1.0, (1201, 1): 1.3, (1201, 2): 1.3, (1201, 3): 1.7, (1202, 0): 1.6, (1202, 1): 1.4, (1202, 2): 1.6, (1203, 0): 1.2, (1203, 1): 1.6, (1203, 2): 1.4, (1204, 0): 1.1, (1204, 1): 1.2, (1204, 2): 1.6, (1204, 3): 1.6,
        (1205, 0): 2.3, (1205, 1): 1.6, (1205, 2): 1.5, (1206, 0): 1.3, (1206, 1): 1.3, (1206, 2): 1.7, (1206, 3): 2.0, (1207, 0): 1.2, (1207, 1): 1.6, (1207, 2): .5, (1207, 3): 1.6, (1208, 0): 1.4, (1208, 1): .8, (1208, 2): 1.4, (1208, 3): 1.8, (1209, 0): 1.0, (1209, 1): .6, (1209, 2): .5, (1209, 3): 1.0, (1209, 4): .6}
# (clip, breath): a longer rest after it, where the picture needs time
START, AT, t = {}, {}, 3.6
for k in range(1201, 1210):
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
    t += .85
END = round(t + 2.8, 2)
AT['song'] = END    # no call of its own: the music only quietens at the very end
at = lambda k, i: START[k, i]
