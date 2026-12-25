"""Timing of the jaguar film. jaguar_timing.json holds the length of every spoken breath; jaguar_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jaguar_timing.json')))
PAUSE = .75     # between breaths of one clip
# (clip, breath): a longer rest after it, where the picture needs time
LONG = {(1101, 0): .9, (1101, 1): 1.1, (1101, 2): 1.2, (1101, 3): .7, (1101, 4): 1.7, (1102, 0): 1.6, (1102, 1): .4, (1102, 2): 1.6, (1103, 0): 1.3, (1103, 1): 1.9, (1103, 2): 1.6, (1103, 3): 1.6, (1104, 0): 1.2, (1104, 1): .6, (1104, 2): 2.6, (1104, 3): 3.4, (1105, 0): 1.0, (1105, 1): 1.6, (1105, 2): 1.3, (1105, 3): .6, (1105, 4): 1.9, (1106, 0): 1.6, (1106, 1): 1.9, (1106, 2): 1.6, (1106, 3): 1.6, (1107, 0): .7, (1107, 1): 1.3, (1107, 2): 1.3, (1107, 3): 2.3, (1108, 0): 1.0, (1108, 1): 1.0, (1108, 2): 1.9, (1109, 0): 1.5, (1109, 1): 1.5, (1109, 2): 1.4, (1109, 3): 1.0}
START, AT, t = {}, {}, 3.6
for k in range(1101, 1110):
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
    t += .85
END = round(t + 2.8, 2)
AT['song'] = END    # no call of its own: the music only quietens at the very end
at = lambda k, i: START[k, i]
