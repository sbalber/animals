"""Timing of the opossum film. opossum_timing.json holds the length of every spoken breath; opossum_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'opossum_timing.json')))
PAUSE = .55     # between breaths of one clip
LONG = {     # (clip, breath): a longer rest after it, where the picture needs time
    (1001, 1): .9, (1001, 2): .9, (1001, 3): 1.2, (1001, 4): .9, (1002, 1): 1.3, (1002, 2): .9, (1002, 3): .9, (1002, 4): 1.0, (1003, 0): 1.2, (1003, 1): .9, (1003, 2): 1.0, (1003, 3): 1.3, (1003, 4): 1.3,
    (1004, 0): 1.3, (1004, 1): 2.4, (1004, 2): 1.6, (1004, 3): 1.5, (1004, 4): 1.5, (1005, 0): 1.0, (1005, 1): 1.3, (1005, 2): 1.1, (1006, 0): .9, (1006, 1): 1.8, (1006, 2): 2.6,
    (1007, 0): .9, (1007, 1): 2.2, (1007, 2): 2.4, (1007, 3): 2.4, (1007, 4): 1.8, (1008, 0): 1.0, (1008, 1): .9, (1008, 2): 1.4, (1009, 0): 1.2, (1009, 1): 1.2}
START, AT, t = {}, {}, 3.6
for k in range(1001, 1010):
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
    t += .85
END = round(t + 2.8, 2)
AT['song'] = END    # no call of its own: the music only quietens at the very end
at = lambda k, i: START[k, i]
