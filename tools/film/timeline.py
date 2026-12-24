"""Shared timing. CUT trims clicks and silence from each recording; AT is where it starts in the film."""
CUT = {'01': (2.2, 20.3), '02': (.5, 18.65), '03': (1.18, 21.2), '04': (1.5, 16.1), '05': (.76, 18.1), '06': (.74, 2.32), '07': (.44, 2.02), '08': (.54, 12.85)}
FACTS = [('humps', 3.08, 16.2), ('hump', 17.4, 21.6), ('eyelashes', 22.62, 29.25), ('feet', 30.72, 36.3), ('water', 37.5, 45.6), ('llama', 47.94, 58.9)]
CALL = 3.0
AT, t = {}, 3.6
for k, gap in (('01', .9), ('02', .9), ('03', .9), ('04', .9), ('05', 1.0), ('06', .5)):
    AT[k] = t; t += CUT[k][1] - CUT[k][0] + gap
AT['call'] = t; t += CALL + .35
AT['07'] = t; t += CUT['07'][1] - CUT['07'][0] + .6
AT['08'] = t; t += CUT['08'][1] - CUT['08'][0]
END = round(t + 3.2, 2)
def cue(clip, sec):
    """Film time of a moment given in the original recording's seconds."""
    return AT[clip] + sec - CUT[clip][0]
