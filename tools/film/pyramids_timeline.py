"""Timing of the pyramids film. pyramids_timing.json holds the length of every spoken breath; pyramids_audio.py writes it."""
import json, os
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pyramids_timing.json')))
PAUSE = .42     # between breaths of one clip
LONG = {(201, 0): .7, (201, 1): .7, (201, 2): .9, (202, 0): .3, (202, 1): .3, (202, 2): .7, (202, 3): .7, (203, 0): .55, (203, 1): .7, (203, 2): .9, (204, 0): .8, (204, 1): .5, (204, 2): .5, (204, 3): 1.0, (204, 4): .2, (205, 0): 1.0, (205, 1): .25, (206, 0): .9, (206, 1): .9, (207, 0): .8, (207, 1): .3, (207, 2): .35, (207, 3): .8, (207, 4): .8, (208, 0): .9, (208, 1): .3, (208, 2): .9, (209, 0): .4, (209, 1): .8, (209, 2): .9}
START, AT, t = {}, {}, 3.6
for k in range(201, 210):
    for i, d in enumerate(D[str(k)]):
        START[k, i] = t; t += d + LONG.get((k, i), PAUSE)
    t += {209: 0}.get(k, .75)
END = round(t + 2.6, 2)
AT['song'] = END    # a pyramid makes no sound: nothing is played, and the music only quietens at the very end
at = lambda k, i: START[k, i]
