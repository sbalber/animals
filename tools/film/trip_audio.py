"""The big trip's sounds: the spoken breaths of tools/voice/trip_lines.py -> assets/audio/trip-*.m4a, and TRIP_CUES in data/trip.js (when each answer, and each sentence of the eruption, begins). Run inside video-work/."""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from whale_audio import *
import whale_audio
sys.path.insert(0, '../tools/voice')
from trip_lines import D, LINES, QUESTIONS, WHY
whale_audio.V = 'voice/lines2/'
def together(k, gaps):
    """Breaths of k one after the other, each followed by its gap; and where each begins, in seconds."""
    o, at, n = [np.zeros(R // 20)], [], R // 20
    for i, g in enumerate(gaps): b = breath(f'{k}-{i}'); at.append(round(n / R, 2)); z = np.zeros(int(g * R)); o += [b, z]; n += len(b) + len(z)
    return np.concatenate(o), at
if __name__ == '__main__':
    J, cues = [], {}; js = open('../data/trip.js').read()
    for k, q in enumerate(QUESTIONS, 701):
        block = js[js.index(f"{{ id: '{q}',"):]; answers = block[:block.index(']] }') + 1].split('answers: [')[1].count('['); n = len(D[str(k)])
        y, at = together(k, [.3] * (n - answers - 1) + [.75] + [.6] * (answers - 1) + [.1]); cues[q] = at[-answers:]; J.append((f'trip-ask-{q}', y))
    for k, q in enumerate(WHY, 751): J.append((f'trip-why-{q}', joined(k)))
    for k in D:
        if 600 < int(k) < 700: J.append((f'trip-stop-{int(k) - 600}', joined(k, .25)))
    for k, n in enumerate(LINES, 801):
        y, at = together(k, [1. if n == 'boom' else .3] * (len(D[str(k)]) - 1) + [.1]); J.append((f'trip-{n}', y))
        if n == 'boom': cues[n] = at
        if n == 'x': J.append(('trip-up', np.concatenate([np.zeros(R // 20), breath(f'{k}-1'), np.zeros(R // 10)])))
    with ThreadPoolExecutor(8) as p: list(p.map(lambda j: m4a(*j), J))
    open('../data/trip.js', 'w').write(js[:js.index('window.TRIP_CUES')] + 'window.TRIP_CUES = ' + json.dumps(cues) + ';\n'); print(len(J), 'files, %.0f seconds' % sum(len(y) / R for _, y in J))
