"""Timing of the rabbit film. rabbit_timing.json holds the length of every spoken breath; rabbit_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rabbit_timing.json')))
PAUSE = .6      # between breaths of one clip
# (clip, breath): a longer rest after it, where the picture needs time
LONG = {(1301, 1): 1.35, (1301, 2): 1.45, (1301, 3): 1.45, (1302, 1): 1.15, (1302, 2): 1.05, (1302, 3): 1.05, (1302, 4): 1.65, (1303, 0): 1.55, (1303, 1): 0.95, (1303, 2): 1.15, (1303, 3): 1.55, (1304, 1): 1.25, (1304, 2): 0.95, (1304, 3): 1.85, (1305, 0): 1.55, (1305, 1): 1.35, (1305, 2): 1.65, (1306, 0): 1.35, (1306, 1): 1.45, (1306, 2): 1.85, (1306, 3): 1.55, (1307, 0): 1.15, (1307, 1): 1.05, (1307, 2): 1.15, (1307, 3): 4.25, (1308, 0): 1.15, (1308, 1): 1.15, (1308, 2): 2.15, (1309, 0): 1.15, (1309, 1): 1.15, (1309, 2): 1.15}
START, AT, t = {}, {}, 3.6
for k in range(1301, 1310):
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
    t += .5
END = round(t + 2.6, 2)
AT['song'] = END    # no call of its own: the music only quietens at the very end
at = lambda k, i: START[k, i]
