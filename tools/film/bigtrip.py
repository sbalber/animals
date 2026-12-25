"""Sketch of the big trip's board (docs/big-trip-game.md), made from the app's own pictures. Run from video-work/: python3.11 ../tools/film/bigtrip.py -> docs/big-trip-map.png and assets/big-trip-sketch.webp (the same sketch, for the page)."""
import base64, io, json, math, os
import cairosvg
from PIL import Image
from film import words
HERE = os.path.dirname(os.path.abspath(__file__)); A = HERE + '/../../assets/'
W, TOP, MH, STRIP = 1600, 96, 850, 500; H = TOP + MH + STRIP; K = '#3a2a1c'
def xy(lon, lat): return (lon + 172) * W / 360, TOP + (84 - lat) * 5.2
def rings():
    for f in json.load(open('map/land50.json'))['features']:
        c = f['geometry']['coordinates']
        for p in ([c] if f['geometry']['type'] == 'Polygon' else c):
            r = p[0]; m = sum(q[0] for q in r) / len(r); yield [(x + (360 if m < -172 else 0), y) for x, y in r]
def pic(name, x, y, r, box):
    """Part of one of the app's pictures in a round frame; box is x, y, width as parts of the picture's width."""
    s = open(A + name + '.svg').read(); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=900))); a, b, w = (int(v * 900) for v in box); im = im.crop((a, b, a + w, b + w)).resize((int(r * 4),) * 2, Image.LANCZOS)
    o = io.BytesIO(); im.save(o, 'PNG'); i = f'c{int(x)}_{int(y)}'
    return f'<circle cx="{x:.0f}" cy="{y+4:.0f}" r="{r+6}" fill="#000" opacity=".22"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r+6}" fill="#fff"/><clipPath id="{i}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}"/></clipPath><g clip-path="url(#{i})"><image x="{x-r:.0f}" y="{y-r:.0f}" width="{2*r}" height="{2*r}" href="data:image/png;base64,{base64.b64encode(o.getvalue()).decode()}"/></g>'
# The squares in order: longitude, latitude, then for a stop its kind, label, picture, the part of the picture, and where the label stands (d under, u over, l left).
# Kinds: s start, e end, c continent, p place, h habitat, q question. A stop stands where it really is.
SQ = [(-68, -46, 's', 'יוצאים לדרך'), (-60, -26), (-58, -6, 'c', 'דרום אמריקה', 'fact-llama', (.2, .02, .6), 'd'), (-76, 6), (-90, 18, 'p', 'בני המאיה', 'fact-pyramids-maya', (.2, .08, .62), 'l'), (-109, 29, 'q'), (-96, 44, 'c', 'צפון אמריקה', 'bear', (.15, .04, .6), 'r'), (-124, 52), (-152, 64, 'p', 'אלסקה', 'fact-bear-salmon', (.2, .1, .6), 'd'), (-118, 70), (-84, 66), (-42, 73, 'h', 'אזורי הקוטב', 'fact-bear-polar', (.4, .0, .48), 'd'), (-32, 48, 'p', 'האוקיינוס האטלנטי', 'whale', (.2, .05, .6), 'd'), (10, 51, 'c', 'אירופה', 'fact-hippo-elomeryx', (.42, .1, .58), 'u'), (30, 43), (31, 28, 'p', 'הפירמידות', 'pyramids', (.2, .05, .55), 'd'), (4, 23, 'h', 'מדבר', 'camel', (.2, .04, .6), 'u'), (-3, 9, 'q'), (21, 0, 'c', 'אפריקה', 'fact-pyramids-sphinx', (.2, .1, .6), 'r'), (34, -15, 'h', 'סוואנה', 'hippo', (.42, .22, .36), 'd'), (50, -30), (70, -18, 'h', 'ים', 'fact-whale-dolphin', (.2, .08, .6), 'd'), (78, 14, 'p', 'הודו', 'fact-whale-pakicetus', (.36, .1, .56), 'r'), (87, 33, 'h', 'הרי ההימלאיה', 'fact-continents-himalaya', (.2, .05, .6), 'l'), (76, 54, 'c', 'אסיה', 'fact-humps', (.1, .1, .5), 'u'), (103, 58, 'q'), (114, 36, 'h', 'יער', 'fact-bear-panda', (.2, .1, .6), 'r'), (116, 8), (134, -24, 'c', 'אוסטרליה', 'kangaroo', (.2, .05, .6), 'u'), (118, -50, 'q'), (84, -68, 'e', 'אנטארקטיקה', 'penguin', (.25, .06, .5), 'l')]
WAY = [q[:2] for q in SQ]; ST = {i: q[2:] for i, q in enumerate(SQ) if len(q) > 2}; PLAYER = 20
COL = {'h': '#5fa053', 'p': '#d9842b', 'c': '#7a5bb0', 'q': '#d2452f', 's': '#2f9e8f', 'e': '#2f6fb0'}
def curve(P, n=14):
    o = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for k in range(n): t = k / n; o.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return o + [P[-1]]
def squares(): return curve([xy(*p) for p in WAY]), [xy(*p) for p in WAY]
def volcano(x, y, s, n):
    """The volcano with n of its 5 stages full; 5 is the eruption. x, y is the middle of its foot."""
    lv = -20 - 38 * min(n, 5); b = ''; cone = 'M-150 0C-100 -40 -70 -150 -46 -220H46C70 -150 100 -40 150 0Z'
    if n >= 5: b += ''.join(f'<path d="M0 -210Q{q*.5} {-h} {q} {-h+70}" stroke="{c}" stroke-width="16" fill="none" stroke-linecap="round"/>' for q, h, c in ((-130, 380, '#f39a2d'), (-60, 420, '#e8542f'), (0, 440, '#ffc93f'), (66, 415, '#e8542f'), (136, 375, '#f39a2d')))
    b += ''.join(f'<circle cx="{a}" cy="{-240-28*i}" r="{16+6*i}" fill="#c9c3bd" opacity=".8"/>' for i, a in enumerate((0, 14, -8)[:(n + 1) // 2])) if n < 5 else ''
    b += f'<path d="{cone}" fill="#8a6350"/><clipPath id="v{int(x)}"><path d="M-96 -14C-66 -50 -44 -150 -28 -208H28C44 -150 66 -50 96 -14Z"/></clipPath><path d="M-96 -14C-66 -50 -44 -150 -28 -208H28C44 -150 66 -50 96 -14Z" fill="#5a3f36"/>'
    if n: b += f'<g clip-path="url(#v{int(x)})"><path d="M-120 0V{lv}q30 -14 60 0t60 0t60 0t60 0V0Z" fill="#f0592b"/><path d="M-120 0V{lv+26}q30 -12 60 0t60 0t60 0t60 0V0Z" fill="#ffb02e"/></g>'
    if n >= 5: b += '<path d="M-46 -220C-60 -120 -110 -60 -170 6H-90C-70 -40 -30 -120 -14 -214ZM46 -220C60 -120 110 -60 170 6H96C70 -40 34 -120 16 -214Z" fill="#f0592b"/>'
    b += '<ellipse cx="0" cy="-220" rx="46" ry="11" fill="#5a3f36"/>' + (f'<ellipse cx="0" cy="-220" rx="36" ry="7" fill="#ffb02e"/>' if n >= 4 else '')
    if n < 5: b += f'<circle cx="-26" cy="-96" r="9" fill="#fff"/><circle cx="26" cy="-96" r="9" fill="#fff"/><circle cx="-24" cy="-95" r="5" fill="{K}"/><circle cx="28" cy="-95" r="5" fill="{K}"/><path d="M-16 {-66 if n<4 else -58}Q0 {-54 if n<4 else -72} 16 {-66 if n<4 else -58}" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'
def die(x, y, s, face):
    dots = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, -1), (-1, 1), (1, 1)]}.get(face, []); c = {'?': '#d2452f', 'X': K}.get(face, '#2f6fb0')
    f = ''.join(f'<circle cx="{(q-(len(dots)-1)/2)*20}" cy="34" r="6" fill="{c}"/>' for q in range(len(dots))) or ('<path d="M-22 -22L22 22M22 -22L-22 22" stroke="%s" stroke-width="13" stroke-linecap="round"/>' % c if face == 'X' else f'<path d="M-16 -14C-16 -38 20 -36 18 -12C16 2 0 2 0 16" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round"/><circle cy="35" r="7.5" fill="{c}"/>')
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-50" y="-44" width="100" height="100" rx="20" fill="#000" opacity=".2"/><rect x="-50" y="-50" width="100" height="100" rx="20" fill="#fffdf6" stroke="{c}" stroke-width="5"/>{f}</g>'
EARS = {'cat': '<path d="M-27 -8L-24 -38L-4 -24ZM27 -8L24 -38L4 -24Z" fill="#e8963f"/><path d="M-22 -16L-21 -30L-11 -23ZM22 -16L21 -30L11 -23Z" fill="#f7c9b0"/>', 'dog': '', 'rabbit': '<ellipse cx="-12" cy="-44" rx="9" ry="27" fill="#e9e4df" transform="rotate(-8 -12 -44)"/><ellipse cx="12" cy="-44" rx="9" ry="27" fill="#e9e4df" transform="rotate(8 12 -44)"/><ellipse cx="-12" cy="-43" rx="4.5" ry="19" fill="#f3b6bd" transform="rotate(-8 -12 -44)"/><ellipse cx="12" cy="-43" rx="4.5" ry="19" fill="#f3b6bd" transform="rotate(8 12 -44)"/>', 'hedgehog': '<path d="' + 'M' + 'L'.join(f'{(44 if i % 2 else 31) * math.cos(math.radians(150 + i * 10)):.1f} {(44 if i % 2 else 31) * math.sin(math.radians(150 + i * 10)):.1f}' for i in range(25)) + 'Z" fill="#6d5140"/>'}
HEAD = {'cat': '#f2a950', 'dog': '#c89263', 'rabbit': '#f6f2ee', 'hedgehog': '#e9c9a4'}; COAT = {'cat': '#2f9e8f', 'dog': '#d2452f', 'rabbit': '#7a5bb0', 'hedgehog': '#2f6fb0'}
def pawn(k, x, y, s):
    """A player's piece: one of the four animals on a stand; x, y is the middle of its foot."""
    more = {'cat': '<path d="M-36 2L-18 4M-36 12L-18 9M36 2L18 4M36 12L18 9" stroke="#8a5a26" stroke-width="2.5" stroke-linecap="round"/>', 'dog': '<path d="M-24 -20C-42 -22 -44 6 -32 16C-22 14 -20 -4 -18 -18ZM24 -20C42 -22 44 6 32 16C22 14 20 -4 18 -18Z" fill="#8a5a3a"/>', 'rabbit': '<path d="M-5 13H5V21H-5Z" fill="#fff" stroke="#b9aea6" stroke-width="1.5"/>', 'hedgehog': ''}[k]
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({s})"><ellipse cx="0" cy="2" rx="38" ry="10" fill="#000" opacity=".25"/><path d="M-36 0C-34 -26 -22 -36 -18 -58H18C22 -36 34 -26 36 0Z" fill="{COAT[k]}" stroke="#fff" stroke-width="4" stroke-linejoin="round"/><g transform="translate(0 -78)">{EARS[k]}<circle r="29" fill="{HEAD[k]}"/>{more}<circle cx="-11" cy="-4" r="4.5" fill="{K}"/><circle cx="11" cy="-4" r="4.5" fill="{K}"/><circle cx="-9.5" cy="-5.5" r="1.5" fill="#fff"/><circle cx="12.5" cy="-5.5" r="1.5" fill="#fff"/><ellipse cx="0" cy="6" rx="5" ry="3.6" fill="{"#e2808c" if k == "rabbit" else K}"/><path d="M-8 12Q0 18 8 12" stroke="{K}" stroke-width="2.5" fill="none" stroke-linecap="round"/></g></g>'
def balloon(x, y, s): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 74L-20 116M34 74L20 116" stroke="{K}" stroke-width="4"/><path d="M0 -90C70 -90 92 -20 34 76H-34C-92 -20 -70 -90 0 -90Z" fill="#f2b33d"/><path d="M0 -90C30 -90 42 -20 14 76H-14C-42 -20 -30 -90 0 -90Z" fill="#d2452f"/><rect x="-26" y="112" width="52" height="36" rx="8" fill="#a5683a"/><circle cx="0" cy="104" r="15" fill="#ce925b"/><circle cx="-5" cy="102" r="2.4" fill="{K}"/><circle cx="6" cy="102" r="2.4" fill="{K}"/></g>'
def main():
    C, Q = squares(); T = []; land = ''.join('M' + 'L'.join('%.1f %.1f' % xy(*q) for q in r) + 'Z' for r in rings()); b = f'<rect width="{W}" height="{H}" fill="#fff6e6"/><svg x="0" y="{TOP}" width="{W}" height="{MH}" viewBox="0 {TOP} {W} {MH}"><rect y="{TOP}" width="{W}" height="{MH}" fill="#84c7e6"/><path d="{land}" fill="#ecd394" stroke="#d8b96f" stroke-width="2"/><rect y="{xy(0,-62)[1]:.0f}" width="{W}" height="200" fill="#fff" opacity=".6"/></svg>'
    way = 'M' + 'L'.join('%.1f %.1f' % p for p in C); b += f'<path d="{way}" stroke="#fff" stroke-width="26" fill="none" stroke-linejoin="round" stroke-linecap="round" opacity=".85"/><path d="{way}" stroke="#c29a4b" stroke-width="5" stroke-dasharray="3 14" fill="none" stroke-linecap="round"/>'
    for i, (x, y) in enumerate(Q):
        k = ST.get(i)
        if i == PLAYER: b += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="23" fill="#ffdf9b" stroke="#c29a4b" stroke-width="4"/>'; continue
        if not k: b += f'<circle cx="{x:.0f}" cy="{y+3:.0f}" r="23" fill="#000" opacity=".2"/><circle cx="{x:.0f}" cy="{y:.0f}" r="23" fill="#ffdf9b" stroke="#c29a4b" stroke-width="4"/>'; T.append((str(i), 22, x, y, K, '#ffdf9b', 1)); continue
        c = COL[k[0]]
        if k[0] in 'qs': b += f'<circle cx="{x:.0f}" cy="{y+4:.0f}" r="34" fill="#000" opacity=".22"/><circle cx="{x:.0f}" cy="{y:.0f}" r="34" fill="{c}" stroke="#fff" stroke-width="5"/>' + (f'<g transform="translate({x:.0f} {y-2:.0f}) scale(.72)"><path d="M-16 -14C-16 -38 20 -36 18 -12C16 2 0 2 0 16" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/><circle cy="35" r="7.5" fill="#fff"/></g>' if k[0] == 'q' else f'<path d="M{x-10:.0f} {y+18:.0f}V{y-20:.0f}L{x+18:.0f} {y-9:.0f}L{x-10:.0f} {y+2:.0f}" fill="#fff" stroke="#fff" stroke-width="5" stroke-linejoin="round"/>')
        else: b += pic(k[2], x, y, 38, k[3]) + f'<circle cx="{x:.0f}" cy="{y:.0f}" r="41" fill="none" stroke="{c}" stroke-width="6"/>'
        if len(k) > 1:
            m = words(k[1], 25, c, '#fff', 7).width / 2 + 40; w = k[4] if len(k) > 4 else 'd'; T.append((k[1], 25, x + {'l': -m, 'r': m}.get(w, 0), y + {'u': -60, 'd': 52 if k[0] == 's' else 60}.get(w, 0), c, '#fff', 7))
    # the player's piece stands on the savanna; the volcano is half full
    px, py = Q[PLAYER]; b += pawn('cat', px, py + 4, .84)
    b += f'<ellipse cx="170" cy="{TOP+712}" rx="172" ry="26" fill="#d8b96f"/>' + volcano(170, TOP + 712, 1.05, 2) + die(1510, TOP + 660, 1.3, 3) + balloon(1500, TOP + 330, .8); T += [('3', 76, 1510, TOP + 648, '#2f6fb0', '#fffdf6', 1), ('הר הגעש', 30, 170, TOP + 752, '#8a3b20', '#fff', 8), ('לחצו להטלה', 25, 1510, TOP + 750, '#2f6fb0', '#fff', 8)]
    y0 = TOP + MH; b += f'<rect y="{y0}" width="{W}" height="{STRIP}" fill="#fff6e6"/><path d="M0 {y0}H{W}" stroke="#e0a94a" stroke-width="6"/>'
    T.append(('הטיול הגדול', 58, W / 2, 46, '#2d5a3d', '#fff', 6)); T.append(('סקיצה', 24, 90, 48, '#8a7a5c', '#fff6e6', 1))
    T.append(('הקובייה', 30, 1385, y0 + 40, K, '#fff6e6', 1))
    for i, f in enumerate((1, 2, 3, 4, '?', 'X')): b += die(1525 - 140 * (i % 3), y0 + 108 + 122 * (i // 3), .8, f); T += [(str(f), 46, 1525 - 140 * (i % 3), y0 + 100, '#2f6fb0', '#fffdf6', 1)] if i < 3 else [('4', 46, 1525, y0 + 222, '#2f6fb0', '#fffdf6', 1)] if i == 3 else []
    T += [('שאלה', 21, 1385, y0 + 292, '#d2452f', '#fff6e6', 1), ('מפסידים תור,', 21, 1245, y0 + 289, K, '#fff6e6', 1), ('וההר עולה', 21, 1245, y0 + 313, K, '#fff6e6', 1)]
    T.append(('הר הגעש מתמלא', 30, 760, y0 + 40, K, '#fff6e6', 1))
    for i, s in enumerate(('שקט', 'שלב 1', 'שלב 2', 'שלב 3', 'שלב 4', 'התפרצות!')): x = 1095 - 134 * i; b += volcano(x, y0 + 232, .38 if i < 5 else .34, i); T.append((s, 22, x, y0 + 260, '#8a3b20', '#fff6e6', 1))
    b += balloon(265, y0 + 128, .82); T += [('ואז: כדור פורח', 30, 200, y0 + 40, K, '#fff6e6', 1), ('הלבה מתקררת,', 21, 120, y0 + 130, K, '#fff6e6', 1), ('ויוצאים לטיול חדש', 21, 120, y0 + 158, K, '#fff6e6', 1)]
    T.append(('בוחרים חייל:', 30, 1075, y0 + 410, K, '#fff6e6', 1))
    for i, (k, q) in enumerate((('cat', 'חתול'), ('dog', 'כלב'), ('rabbit', 'ארנב'), ('hedgehog', 'קיפוד'))): x = 900 - 150 * i; b += pawn(k, x, y0 + 452, .9); T.append((q, 23, x, y0 + 478, K, '#fff6e6', 1))
    im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{b}</svg>'.replace(' href=', ' xlink:href=').encode()))).convert('RGB')
    for s, z, x, y, c, e, w in T: p = words(s, z, c, e, w); im.paste(p, (int(x - p.width / 2), int(y - p.height / 2)), p)
    im.save(HERE + '/../../docs/big-trip-map.png', optimize=True); im.save(A + 'big-trip-sketch.webp', quality=86, method=6)
if __name__ == '__main__': main()
