"""The penguin film and the penguin page's pictures. usage: penguin.py sheet t1,t2,.. | render [seconds] | art"""
from whale import *
import film
from penguin_timeline import AT, END, at, SONG
INK, OR = '#26303d', '#f39a2d'      # penguin back, beak and feet

# ---- birds seen from the side. One set of numbers per bird, so one can turn into another.
def bird_(X, Y, R, L, C, S, beak, bh, tail, back, wing, tip, belly, bill, cheek=0., legs=OR): return dict(X=X, Y=Y, R=R, L=L, C=C, S=S, beak=beak, bh=bh, tail=tail, back=back, wing=wing, tip=tip, belly=belly, bill=bill, cheek=cheek, legs=legs)
XB = [-118, -78, -10, 52, 88, 116]; YB = [4, 2, 0, -4, -14, -18]
ICH = bird_(XB, YB, [7, 24, 38, 33, 24, 22], 190, 62, 70, 66, 15, 52, '#93a4b5', '#7f92a5', '#39434f', '#ffffff', '#d9a03c')
SEA = bird_(XB, YB, [7, 25, 40, 35, 25, 23], 200, 60, 74, 44, 15, 50, '#56677a', '#47576a', '#2c3743', '#ffffff', '#e39a3b')
PEN = bird_([-150, -96, -16, 66, 114, 146], [6, 4, 0, -2, -4, -6], [9, 38, 58, 50, 33, 27], 112, 44, 34, 42, 13, 22, INK, '#3b4a5f', '#3b4a5f', '#ffffff', OR, 1.)
ALB = bird_(XB, YB, [8, 26, 41, 36, 26, 25], 330, 58, 90, 58, 17, 40, '#ffffff', '#4b5563', '#262e38', '#ffffff', '#f2ad86')
GULL = bird_(XB, YB, [7, 24, 37, 32, 24, 22], 195, 58, 70, 38, 12, 46, '#c3ccd6', '#aeb9c5', '#39434f', '#ffffff', '#f0b429')
def blend(a, b, x): return {k: pt(a[k], b[k], x) if isinstance(a[k], list) else hexmix(a[k], b[k], x) if isinstance(a[k], str) else mix(a[k], b[k], x) for k in a}
def cub(P, a, b):
    """The part a..b of a cubic curve, as its four control points."""
    B = lambda u, v, w: tuple(sum(c * p[i] for c, p in zip(((1-u)*(1-v)*(1-w), u*(1-v)*(1-w)+v*(1-u)*(1-w)+w*(1-u)*(1-v), u*v*(1-w)+u*w*(1-v)+v*w*(1-u), u*v*w), P)) for i in (0, 1)); return B(a, a, a), B(a, a, b), B(a, b, b), B(b, b, b)
def wing(b, k, c, tip, x=18, y=-12, fold=0.):
    """k: 1 raised, 0 level (seen edge on), -1 lowered."""
    L, C, S = b['L'], b['C'], b['S']; k = k if abs(k) > .1 else (.1 if k >= 0 else -.1); q = lambda p: (x + p[0], y - p[1] * k)
    A = [q((C * .6, -4)), q((C * .85, L * .4)), q((C * .3 - S * .2, L * .78)), q((-S, L))]; Z = [q((-S, L)), q((-S - C * .3, L * .74)), q((-C * .85, L * .42)), q((-C * .75, -4))]
    p, r = cub(A, .72, 1), cub(Z, 0, .26); j = lambda P: ' '.join(map(f1, P[1:]))
    return f'<path d="M{f1(A[0])}C{j(A)}C{j(Z)}Q{x-C*.1:.1f} {y+(26 if k>0 else -26):.1f} {f1(A[0])}Z" fill="{c}"/><path d="M{f1(p[0])}C{j(p)}C{j(r)}Z" fill="{tip}"/>'
def bird(t, b, k=None, k2=None, gape=0., teeth=0., feet=0., wave=6.):
    """Facing right, about 300 long, centred on 0,0. k is the near wing, k2 the far one."""
    k = sin(t * 7) if k is None else k; k2 = k if k2 is None else k2; s, top, low, cap = spine(b['X'], b['Y'], b['R'], wave, -t * 4); n = len(s) - 1
    a, e, h = s[0], s[int(.885 * n)], s[-1]; r = h[2]; ta = math.degrees(math.atan2(s[4][1] - a[1], s[4][0] - a[0])); bx, by = h[0] + r * .72, h[1] + 3; Lb, bh = b['beak'], b['bh']; d = hexmix(b['back'], '#101820', .25)
    tail = g(f'<path d="M14 -9L{-b["tail"]:.0f} -13L{-b["tail"]*.86:.0f} 0L{-b["tail"]:.0f} 13L14 9Z" fill="{d}"/>', a[0], a[1], rot=ta)
    legs = g(f'<path d="M20 0C-10 -8 -44 -14 -66 -4C-50 6 -20 12 20 10Z" fill="{b["legs"]}"/>', a[0] + 22, a[1] + 16, .8 * feet, rot=ta + 6) if feet > .03 else ''
    up, dn = -9 * gape, 24 * gape; nt = 7
    t1 = ''.join(f'<path d="M{Lb*(.12+.11*i):.1f} {bh*.12:.1f}l4 {9*teeth:.1f}l4 {-9*teeth:.1f}Z" fill="#fff" stroke="#b9b09a" stroke-width=".8"/>' for i in range(nt)) if teeth else ''; t2 = ''.join(f'<path d="M{Lb*(.14+.1*i):.1f} {-bh*.05:.1f}l4 {-8*teeth:.1f}l4 {8*teeth:.1f}Z" fill="#fff" stroke="#b9b09a" stroke-width=".8"/>' for i in range(nt - 1)) if teeth else ''
    gap = f'<path d="M{bx-6:.1f} {by-2:.1f}L{bx+Lb*.8:.1f} {by-4:.1f}L{bx+Lb*.7:.1f} {by+26*gape:.1f}Z" fill="#a8455a"/>' if gape > .05 else ''
    beak = gap + g(f'{t2}<path d="M-8 0H{Lb*.86:.1f}Q{Lb*.5:.1f} {bh*.62:.1f} -8 {bh*.7:.1f}Z" fill="{hexmix(b["bill"],"#7a4a10",.22)}"/>', bx, by, rot=dn) + g(f'{t1}<path d="M-10 {-bh*.75:.1f}C{Lb*.4:.1f} {-bh*.8:.1f} {Lb*.85:.1f} {-bh*.5:.1f} {Lb} {bh*.28:.1f}C{Lb*.8:.1f} {bh*.12:.1f} {Lb*.3:.1f} {bh*.14:.1f} -10 {bh*.14:.1f}Z" fill="{b["bill"]}"/>', bx, by, rot=up)
    ck = s[int(.8 * n)]; cheek = f'<ellipse cx="{ck[0]:.1f}" cy="{ck[1]+7:.1f}" rx="15" ry="19" fill="#ffc83a" opacity="{b["cheek"]:.2f}"/>' if b['cheek'] > .03 else ''
    ec = '#fff' if b['cheek'] > .5 else K; w = wing(b, k, b['wing'], b['tip'])
    return f'<g stroke-linejoin="round">{wing(b, k2, hexmix(b["wing"], "#ffffff", .22), hexmix(b["tip"], "#ffffff", .18), 32, -14)}{legs}{tail}{beak}<path d="{poly(top+cap+low[::-1])}" fill="{b["back"]}"/><path d="{bellyshape(s,low,.1,.86 if b["cheek"]>.5 else 1.,.2)}" fill="{b["belly"]}"/>{cheek}{eyes(e[0]+4,e[1]-5,5.5,t)}{w}</g>'
def toned(b, **k): return {**b, **k}
def glider(t, L=1., tilt=0.):
    """An albatross from the front, gliding: 1200 across when L is 1."""
    f = 5 * sin(t * 1.3); x = 600 * L; w = f'<path d="M20 -34C{x*.25:.0f} {-84-f:.0f} {x*.5:.0f} {-74-f:.0f} {x:.0f} {-8+f*2:.0f}C{x*.62:.0f} {-34-f:.0f} {x*.3:.0f} {-22-f:.0f} 20 20Z"'
    side = lambda s: f'<g transform="scale({s} 1)">{w} fill="#3f4956"/><path d="M20 -6C{x*.25:.0f} {-46-f:.0f} {x*.5:.0f} {-48-f:.0f} {x*.84:.0f} {-22+f:.0f}C{x*.6:.0f} {-34-f:.0f} {x*.3:.0f} {-22-f:.0f} 20 20Z" fill="#fff"/></g>'
    return g(f'{side(1)}{side(-1)}<ellipse cy="14" rx="66" ry="60" fill="#fff"/><ellipse cy="40" rx="48" ry="30" fill="#e4eaf0"/><circle cy="-26" r="44" fill="#fff"/><path d="M-34 -42q12 -12 26 -4M34 -42q-12 -12 -26 -4" stroke="#59636f" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M-13 -22C-10 -34 10 -34 13 -22C14 0 8 26 0 34C-8 26 -14 0 -13 -22Z" fill="#f2ad86"/><path d="M-6 24Q0 40 6 24Z" fill="#c9774f"/>{eyes(-22, -28, 6.5, t)}{eyes(22, -28, 6.5, t)}', rot=tilt)

# ---- penguins standing, feet on y=0
def stand(t, step=0., flap=0., egg=0., look=0., open_=0., tilt=0.):
    """An emperor penguin from the front, 300 tall. step counts waddles, flap 0..1 lifts the flippers, look turns the head -1..1."""
    w = sin(step * 2 * pi) if step else 0; lf = lambda s: max(0, s * w) * 16; h = look * 11
    feet = ''.join(f'<path d="M{s*34-30} {-lf(s):.1f}q-2 -20 30 -22q32 2 30 22q-10 -7 -15 0q-8 -7 -15 0q-8 -7 -15 0q-8 -7 -15 0Z" fill="{OR}"/>' for s in (-1, 1))
    flip = lambda s: g(f'<path d="M0 -6C26 -2 34 40 26 84C22 108 10 124 2 128C-10 100 -18 40 -14 4Z" fill="{INK}"/><path d="M4 14C14 40 14 84 4 112" stroke="#50607a" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"/>', s * 82, -198, 1, s, rot=-s * (8 + 92 * flap))
    face = f'<ellipse cx="{h-46:.1f}" cy="-226" rx="17" ry="27" fill="#ffc83a" transform="rotate(14 {h-46:.1f} -226)"/><ellipse cx="{h+46:.1f}" cy="-226" rx="17" ry="27" fill="#ffc83a" transform="rotate(-14 {h+46:.1f} -226)"/>'
    o = 17 * open_; beak = f'<path d="M{h*1.9-15:.1f} -250Q{h*2.6:.1f} {-240+o*2:.1f} {h*1.9+15:.1f} -250Z" fill="#b9472f"/>' * (o > 1) + f'<path d="M{h*1.9-17:.1f} -254Q{h*1.9:.1f} -270 {h*1.9+17:.1f} -254Q{h*2.6:.1f} {-226-o*.4:.1f} {h*1.9-17:.1f} -254Z" fill="{OR}"/>'
    e = f'<ellipse cx="0" cy="-34" rx="38" ry="45" fill="#fffaf0" stroke="#d9cfba" stroke-width="3"/><path d="M-60 -74Q0 -34 60 -74L58 -96H-58Z" fill="#fff"/><path d="M-56 -72Q0 -34 56 -72" stroke="#cdd6e0" stroke-width="5" fill="none" stroke-linecap="round"/>' if egg else ''
    return g(f'{flip(-1)}{flip(1)}{feet if not egg else ""}<path d="M0 -306C52 -306 72 -274 70 -238C112 -198 122 -70 86 -20C64 2 -64 2 -86 -20C-122 -70 -112 -198 -70 -238C-72 -274 -52 -306 0 -306Z" fill="{INK}"/><path d="M0 -222C52 -222 82 -160 82 -96C82 -34 54 -9 0 -9C-54 -9 -82 -34 -82 -96C-82 -160 -52 -222 0 -222Z" fill="#fff"/><path d="M-50 -200Q0 -170 50 -200Q30 -222 0 -222Q-30 -222 -50 -200Z" fill="#ffe08a" opacity=".85"/>{face}{feet if egg else ""}{e}{eyes(h-24, -268, 6.5, t)}{eyes(h+24, -268, 6.5, t)}{beak}', rot=6 * w + tilt)
def chick(t, up=0.):
    """A grey downy chick, 130 tall."""
    b = 3 * sin(t * 5); return f'<path d="M-32 0q-2 -14 16 -14t16 14ZM2 0q-2 -14 16 -14t16 14Z" fill="#59636f"/>' + g(f'<path d="M0 0C10 14 6 40 -8 46C-16 30 -14 10 -8 -2Z" fill="#8c98a5"/>', -40, -72, 1, 1, rot=30 + 60 * up + b) + g(f'<path d="M0 0C10 14 6 40 -8 46C-16 30 -14 10 -8 -2Z" fill="#8c98a5"/>', 40, -72, 1, -1, rot=-30 - 60 * up - b) + f'<path d="M0 -96C36 -96 50 -60 46 -34C42 -8 26 -4 0 -4C-26 -4 -42 -8 -46 -34C-50 -60 -36 -96 0 -96Z" fill="#aab5c1"/><path d="M0 -76C24 -76 32 -52 30 -34C28 -14 16 -10 0 -10C-16 -10 -28 -14 -30 -34C-32 -52 -24 -76 0 -76Z" fill="#cdd5dd"/><circle cy="-100" r="37" fill="{INK}"/><path d="M0 -92C8 -116 34 -116 33 -94C32 -74 14 -70 0 -70C-14 -70 -32 -74 -33 -94C-34 -116 -8 -116 0 -92Z" fill="#fff"/>{eyes(-15, -94, 5, t)}{eyes(15, -94, 5, t)}<path d="M-8 -86Q0 -92 8 -86L0 {-72+2*up:.0f}Z" fill="{INK}"/>'
def snow(t, n=70, wind=60, s=1.): return ''.join(f'<circle cx="{(sin(i*12.99)*4375.5%1*1500+t*wind*(1+i%3*.4))%1500-100:.0f}" cy="{(sin(i*78.2)*4375.5%1*800+t*(70+20*(i%4)))%800-40:.0f}" r="{(3+i%4)*s:.1f}" fill="#fff" opacity=".85"/>' for i in range(n))
def gust(t, x, y, n=4): return ''.join(f'<path d="M{(x+i*310-t*240)%1700-300:.0f} {y+i*63%190}q60 -26 120 0t120 0q34 -18 22 -40q-16 -18 -30 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".75"/>' for i in range(n))
def volcano(x, y, s): return g('<path d="M-190 0L-52 -210Q0 -190 52 -210L190 0Z" fill="#8d6b62"/><path d="M-52 -210Q0 -190 52 -210L70 -182Q46 -150 30 -176Q8 -130 -12 -172Q-40 -140 -70 -182Z" fill="#e8643c"/><circle cx="6" cy="-244" r="34" fill="#fff" opacity=".6"/><circle cx="44" cy="-284" r="44" fill="#fff" opacity=".5"/>', x, y, s)
def path_(p, o=1., c='#fff', w=12): return f'<path d="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="2 26" stroke-linecap="round" opacity="{o:.2f}"/>'

# ---- backgrounds
berg = lambda x, y, s, c='#d3ecf6': g(f'<path d="M-150 0L-108 -92L-46 -128L8 -84L62 -112L148 0Z" fill="{c}"/><path d="M-108 -92L-46 -128L-60 -40L-96 0H-150ZM62 -112L148 0H70L40 -52Z" fill="#fff" opacity=".6"/>', x, y, s)
PEAKS = '<path d="M0 500L130 380L230 440L390 320L520 430L640 370L790 470L930 360L1080 450L1240 340L1400 440L1600 370V600H0Z" fill="#c4dcec"/><path d="M390 320L452 372L410 390L380 366L340 392L322 372ZM1240 340L1310 386L1260 398L1220 380L1180 396ZM130 380L172 404L130 414L100 408Z" fill="#fff" opacity=".85"/>'
ICE = '<path d="M0 560C260 530 620 580 900 552S1400 540 1600 560V900H0Z" fill="#eef8fd"/><path d="M0 690C300 660 700 720 1000 690S1450 680 1600 700V900H0Z" fill="#fff"/><path d="M80 640q90 -14 180 0M1080 620q120 -14 230 2M520 800q120 -16 240 0" stroke="#cfe6f2" stroke-width="8" fill="none" stroke-linecap="round"/>'
SHELF = '<path d="M0 0H1600V92C1500 120 1440 88 1340 112S1180 150 1080 108S860 96 760 128S560 92 440 118S200 140 110 104S30 110 0 100Z" fill="#eaf7fd"/><path d="M0 60H1600V92C1500 120 1440 88 1340 112S1180 150 1080 108S860 96 760 128S560 92 440 118S200 140 110 104S30 110 0 100Z" fill="#bfe2f2"/>'
film.SCENES.update({
 'ice': grad('#8fc9ea', '#eef6f6') + cloud(330, 130, 1) + cloud(980, 90, .8) + PEAKS + ICE,
 'edge': grad('#8fc9ea', '#eef6f6') + cloud(300, 120, 1) + PEAKS + '<path d="M0 520H1600V900H0Z" fill="#3f93bf"/><path d="M0 520H1600V552H0Z" fill="#7cc0dc"/>' + berg(1180, 540, .9) + '<path d="M0 560C240 540 520 560 760 566L820 610L800 760L850 900H0Z" fill="#f7fcff"/><path d="M760 566L820 610L800 760L850 900H760L722 760L744 620Z" fill="#b8dcec"/>',
 'cold': grad('#4aa9d0', '#0e3f6e') + RAYS + SHELF + '<path d="M0 820C260 770 520 830 820 800S1360 770 1600 820V900H0Z" fill="#0b365f" opacity=".7"/>',
 'dive': grad('#7fd0e6', '#1f6ea4') + RAYS + '<path d="M0 800C260 750 520 820 820 780S1360 750 1600 800V900H0Z" fill="#dcd3b4"/>' + weed(110, 850, 170, '#3f9f7a') + weed(1500, 850, 190, '#3f9f7a') + coral(330, 830, .8, '#f39bb0') + coral(1290, 830, .9, '#f7a65a'),
 'storm': grad('#39517f', '#a9bfdc') + PEAKS.replace('#c4dcec', '#8ea9cb') + ICE.replace('#eef8fd', '#d3e2f2').replace('fill="#fff"', 'fill="#e6eff9"'),
 'dinosea': grad('#f7c98b', '#fdf0cf') + '<circle cx="1180" cy="190" r="96" fill="#ffe9a3" opacity=".7"/><circle cx="1180" cy="190" r="64" fill="#ffc93f"/>' + cloud(420, 130, .9) + volcano(230, 480, 1.1) + '<path d="M0 480H1600V900H0Z" fill="#3f9db5"/><path d="M0 480H1600V512H0Z" fill="#86c9cf"/><path d="M0 470C140 440 380 452 520 484C420 520 200 540 0 540Z" fill="#8cbf62"/><path d="M0 520C160 540 330 528 470 494L520 484C440 530 200 580 0 580Z" fill="#e6cf96"/>' + fern(70, 480, .9) + fern(400, 482, .6),
 'half': grad('#8ad0f0', '#dff3f7') + SUN + cloud(330, 120, 1) + cloud(860, 170, .7) + '<path d="M0 450H1600V900H0Z" fill="#2f86b5"/><path d="M0 640H1600V900H0Z" fill="#1c669b" opacity=".6"/><path d="M300 450L160 900H330L420 450ZM900 450L800 900H960L1010 450Z" fill="#fff" opacity=".07"/>',
})

# ---- shots
def T(im, s, x, y, size, o=1., fill='#1d4f7a'): put(im, s, x, y, size, o, fill, '#ffffff')
def big(im, p, x, y, n=150):
    if p > .05: T(im, '?', x, y, int(n * p), 1, '#d2452f')
    return im
def p_title(t):
    im = over(view('ice', .5, 1, 1 + .01 * t), shadow(900, 640, 90) + g(stand(t + 1, look=-.6, flap=.12 + .1 * sin(t * 4)), 900, 640, .95) + shadow(1070, 652, 50) + g(chick(t), 1070, 652, .8) + g(bird(t, GULL, k=sin(t * 5)), 180 + t * 30, 330, .34) + snow(t, 40, 30))
    T(im, 'הַמַּסָּע הַמֻּפְלָא', 440, 120, 76, ez(t, .3, 1)); T(im, 'שֶׁל הַפִּינְגְּוִין', 440, 235, 76, ez(t, .7, 1.4)); return im
def p_meet(t):
    a = t - at(61, 0); x = mix(-140, 640, ez(a, .1, 3.2)); mv = a < 3.1; return over(view('ice', .3 + .2 * ez(a, 0, 4), 1), shadow(x, 645, 130) + g(stand(t, x / 90 if mv else 0, .15 if mv else .5 + .35 * sin(t * 9), look=.5 if mv else 0), x, 645, 1.45) + snow(t, 40, 30))
def p_parts(t):
    a = t - at(61, 2); L = D_(61, 2); u = [ez(a, L * p, L * p + .25) * (1 - ez(a, L * q - .15, L * q + .1)) for p, q in ((.05, .3), (.33, .6), (.66, 1.3))]; f = .1 + .75 * u[2] * (.75 + .25 * sin(t * 8))
    return over(view('ice', .5, 1, 1.15), g(stand(t, 0, f, open_=.5 * u[0]), 640, 730, 2.15) + glow(640, 200, 92, 64, u[0]) + glow(640, 480, 150, 160, u[1]) + glow(330, 330 - 40 * f, 150, 110, u[2]) + glow(950, 330 - 40 * f, 150, 110, u[2]))
def D_(k, i): from penguin_timeline import D; return D[str(k)][i]
def p_bird(t):
    a = t - at(61, 3); return over(view('ice', .5, 1, 1.05), shadow(640, 650, 140) + g(stand(t, 0, .5 + .4 * sin(t * 10)), 640, 650 - 40 * abs(sin(a * 5)), 1.5) + ''.join(g(heart(), x, y - 16 * sin(t * 3 + x), .8 * pop(t, at(61, 3) + .2 + i * .12) + .001) for i, (x, y) in enumerate(((380, 260), (900, 230), (960, 420)))))
def p_noair(t):
    a = t - at(61, 4); h = max(0, sin(a * 3.4)) * 70; return over(view('ice', .5 + .02 * a, .85, 1.0), ''.join(g(bird(t + i * .7, GULL, k=sin(t * 6 + i * 2)), -160 + a * 210 + i * 230, 170 + (i * 83) % 130, .55) for i in range(4)) + shadow(640, 660, 110 - h * .5) + g(stand(t, 0, .5 + .48 * sin(t * 15), look=mix(-.8, .8, ez(a, .2, 3))), 640, 660 - h, 1.15))
def p_where(t):
    a = t - at(61, 5); return big(over(view('edge', .3, 1), shadow(430, 560, 100) + g(stand(t, 0, .1, look=.9 * sin(a * 2.4)), 430, 560, 1.15)), pop(t, at(61, 5) + .4), 430, 120, 140)
def p_clock(t): return s_clock(t - at(62, 0) + .2)
def shoredinos(t, o=1): return g(dino(150, 455 , .5 ) + dino(330, 470, .32), 0, 3 * sin(t * 1.2))
def p_dino(t):
    a = t - at(62, 0) - 2.3; return over(view('dinosea', 0, .5, 1 + .01 * a), shoredinos(t) + g(bird(t, ICH, k=sin(t * 5)), 760 + a * 60, 250, .5) + g(bird(t + 1, ICH, k=sin(t * 5 + 2)), 940 + a * 60, 170, .36))
def p_ich(t):
    a = t - at(62, 1); x = mix(-260, 640, ez(a, 0, 2.6)); im = over(view('dinosea', .15 + .3 * ez(a, 0, 5), .4), g(bird(t, ICH, k=.15 + .85 * sin(t * 5)), x, 390 + 14 * sin(t * 2), 1.45) + sea(640, t, '#3f9db5', .8, 9))
    T(im, 'אִיכְתִּיאוֹרְנִיס', 640, 95, 74, ez(t, at(62, 2) + .3, at(62, 2) + .8), '#7a3b10'); return im
def p_gull(t):
    p = pop(t, at(62, 3) + .5); im = view('dinosea', .4, .3); return over(im, g(bird(t, ICH, k=.2 + .7 * sin(t * 4)), 330, 380, 1.15) + (g(bird(t + .5, GULL, k=.2 + .7 * sin(t * 4 + 1)), 930, 380, 1.15 * p, -1) if p > .02 else ''))
def p_teeth(t):
    a = t - at(62, 4); m = ez(a, .7, 1.3) * (.85 + .15 * sin(t * 6)); return over(view('dinosea', .7, .2, 1.2), g(bird(t, ICH, k=.5 + .1 * sin(t * 2), gape=m, teeth=1, wave=0), 90, 470, 4.2, rot=4) + glow(870, 440, 210, 130, ez(a, 1.5, 1.9)))
KIN = [toned(GULL), toned(SEA, back='#3f8f5f', wing='#2f7a4e', tip='#235c3b', belly='#ffe08a', bill='#e8643c', beak=26, bh=20), toned(ALB, L=250), toned(SEA, back='#e0566b', wing='#c23f56', tip='#8f2c3f', belly='#fbd0b5', bill='#ffc93f', beak=28), toned(SEA, back='#4a80ab', wing='#35658c', tip='#274b68', belly='#ffe9d0', bill='#39434f', beak=30), toned(SEA, back='#7b5129', wing='#65401d', tip='#432a12', belly='#e6c99a', bill='#ffc93f', beak=30)]
def p_kin(t):
    a = t - at(62, 5); P = [(230, 190), (640, 130), (1050, 190), (230, 560), (640, 610), (1050, 560)]; b = ''.join(f'<path d="M640 370L{x} {y}" stroke="#fff" stroke-width="10" stroke-dasharray="4 22" stroke-linecap="round" opacity="{ez(a, .6 + i * .28, 1 + i * .28):.2f}"/>' for i, (x, y) in enumerate(P))
    b += ''.join(g(bird(t + i, KIN[i], k=.5 + .4 * sin(t * 5 + i)), x, y, .52 * pop(t, at(62, 5) + .7 + i * .28) + .001, -1 if x < 640 else 1) for i, (x, y) in enumerate(P)); return over(view('top', .5, 0, 1.1), b + g('<circle r="128" fill="#fff8ea" opacity=".85"/>' + g(bird(t, ICH, k=.55 + .25 * sin(t * 3)), 0, 16, .74), 640, 370))
def p_years(t): return s_clock(t - at(63, 0) + .2)
def p_split(t):
    a = t - at(63, 1); u = ez(a, .3, 2.4); v = ez(a, .3, 2.6); up, dn = (((140, 372), (420, 372), (520, 372), (640, 372 + 72 * d), (760, 372 + 144 * d), (860, 368 + 197 * d), (1010, 368 + 200 * d)) for d in (-1, 1))
    def line(p, u):
        q = 'M' + 'L'.join(f1(cub(p[:4], v * 2, v * 2)[0] if v < .5 else cub(p[3:], v * 2 - 1, v * 2 - 1)[0]) for v in (u * i / 40 for i in range(41))); return ''.join(f'<path d="{q}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>' for c, w in (('#fff', 40), ('#c98a3a', 24)))
    two = pop(t, at(63, 2) + .9); w = 1 + .06 * sin(t * 5) * (two > .9); return over(view('half', .5, .35, 1.05), line(up, u) + line(dn, v) + g('<circle r="104" fill="#fff8ea"/>' + g(bird(t, SEA, k=.5 + .3 * sin(t * 5)), 0, 12, .6), 170, 372) + g('<circle r="126" fill="#eaf7fd"/>' + g(bird(t, toned(ALB, L=230), k=.5 + .2 * sin(t * 2)), -6, 24, .68), 1050, 160, two * w + .001) + g('<circle r="126" fill="#9fd9ef"/>' + g(bird(t, blend(SEA, PEN, .55), k=.7 * sin(t * 6), feet=.5), -6, 6, .7), 1050, 570, two * w + .001))
def p_alb(t):
    a = t - at(64, 0); im = over(view('top', .4 + .02 * a, .55), g(bird(t, ALB, k=.75 + .1 * sin(t * 1.5), k2=.95), mix(-260, 600, ez(a, 0, 2.4)), 400 + 12 * sin(t * 1.4), 1.25, rot=-3) + sea(610, t, '#3f9cc9', .9, 14)); T(im, 'אַלְבַּטְרוֹס', 830, 110, 80, ez(a, 1.7, 2.2)); return im
def p_long(t):
    a = t - at(64, 1); L = mix(.38, 1.03, ez(a, .5, D_(64, 1) + .2)); return over(view('top', .5, .5 , 1.05), g(glider(t, L, 3 * sin(t * 1.1)), 640, 360, 1) + sea(610, t, '#3f9cc9', .9, 14))
def p_glide(t):
    a = t - at(64, 2); x = mix(180, 1010, cl(a / 6)); y = 330 + 95 * sin(a * 1.15); return over(view('top', .3 + .03 * a, .55), gust(t, 900, 120) + sea(520, t, '#5fb2d6', .9, 22, 420) + g(bird(t, ALB, k=.42 + .05 * sin(t * 1.3), k2=.9, wave=2), x, y, .95, rot=20 * cos(a * 1.15)) + sea(590, t + 1, '#3f9cc9', .95, 26, 360) + gust(t + 2, 200, 330, 3))
def p_dive(t):
    a = t - at(65, 0); u = cl((a - 1.0) / 1.5); x = mix(-160, 640, cl(a / 2.5)); y = 210 + 520 * u ** 2; b = g(bird(t, SEA, k=mix(.8 * sin(t * 6), .35, ez(u, 0, .4)), wave=4), x, y, 1.05, rot=66 * ez(u, 0, .7)); return over(view('top', .4, .8), b + sea(500, t, '#3f9cc9', .93, 12) + (splash(650, 500, a, 1.7) if 2.1 < a < 3.6 else ''))
def p_catch(t):
    a = t - at(65, 1); x = mix(-150, 760, ez(a, .2, 3.6)); y = mix(180, 430, ez(a, .2, 2.4)); got = a > 3.0; F = ''.join(g(fish(t + i), 700 + i * 105 + (a > 2) * 60 * (a - 2) * (i != 1), 400 + (i * 97) % 190, 1.0) for i in range(5) if not (i == 1 and got)); return over(view('dive', .3 + .05 * a, .5), F + g(bird(t, SEA, k=.75 * sin(t * 6), gape=.8 * ez(a, 1.8, 2.6) * (1 - ez(a, 3, 3.3)), feet=.6), x, y, 1.15, rot=14 * (1 - ez(a, 2, 3.4))) + (g(fish(t), x + 175, y - 10, .7, rot=80) if got else '') + bubbles(t, x - 60, y - 40, 7, 260))
def q_(t): return .75 * ez(t, at(65, 2) + .3, at(65, 3) + D_(65, 3)) + .25 * ez(t, at(65, 3) + 1.4, at(65, 4) - .2)
def p_morph(t):
    q = q_(t); b = blend(SEA, PEN, q); x, y = 640, 390 + 14 * sin(t * 1.6); k = (.62 + .28 * sin(t * 4)) if q < .98 else .8 * sin(t * 6); s = 2.0; o = ez(t, at(65, 3) - .1, at(65, 3) + .3) * (1 - ez(t, at(65, 3) + 2.9, at(65, 3) + 3.3))
    return over(Image.blend(view('dive', .4, .5), view('cold', .4, .5), ez(q, .2, .9)), bubbles(t, 1130, 500, 8, 380) + bubbles(t + 1, 160, 560, 6, 330) + g(bird(t, b, k=k, feet=.6 + .4 * q), x, y, s) + glow(x + 10, y - 24 - b['L'] * .5 * s * .7, 150, b['L'] * .55 * s * .72 + 40, o))
def p_nofly(t):
    a = t - at(65, 4); u = cl((a - .2) / 1.9); x = mix(330, 900, u); y = 540 - 330 * sin(pi * u); return over(view('top', .5, .9), g(bird(t, PEN, k=sin(t * 17), feet=1), x, y, .95, rot=mix(-48, 62, u)) + sea(520, t, '#3f9cc9', .93, 10) + (splash(330, 520, a, 1.3) if a < 1 else '') + (splash(905, 520, a - 2, 1.7) if 1.9 < a < 3.4 else ''))
def p_under(t):
    a = t - at(65, 5); return over(view('cold', .3 + .06 * a, .3), ''.join(bubbles(t * 1.6 + i, x - 130 * s, y - 10, 6, 120, .8) + g(bird(t + i * .35, PEN, k=.9 * sin(t * 6 + i), feet=1), x, y, s, rot=-10 * cos(a * 1.4 + i)) for i, (x, y, s) in enumerate(((-120 + a * 270, 250 + 40 * sin(a * 1.4 + 1), .62), (-420 + a * 290, 420 + 40 * sin(a * 1.4 + 3), .72), (-60 + a * 250, 520 + 60 * sin(a * 1.4), 1.25)))))
def p_arrive(t):
    a = t - at(66, 0); u = cl(a / 1.0); st = a > 1.05; x, y = mix(1040, 560, u), 640 - 330 * sin(pi * min(u, .8)) - 80 * u; return over(view('edge', .35, 1), (shadow(560, 566, 100) + g(stand(t, 0, .45 + .4 * sin(t * 10), look=.3), 560, 566 - 30 * abs(sin((a - 1.05) * 6)) * (a < 2.6), 1.25) if st else g(bird(t, PEN, k=-.4, feet=1), x, y, .85, -1, rot=mix(56, -10, u))) + (splash(1040, 600, a, 1.3) if a < 1.3 else ''))
def p_fast(t):
    a = t - at(66, 1); f = lambda s: (640 + 420 * sin(s * 1.9 - 1.2), 380 + 170 * sin(s * 3.8 - .6)); x, y = f(a); u, v = f(a + .04); r = math.degrees(math.atan2(v - y, u - x)); fl = -1 if abs(r) > 90 else 1; r = r if fl == 1 else (r - 180 if r > 0 else r + 180)
    tr = ''.join(f'<circle cx="{f(a-i*.045)[0]+6*sin(i*2.4):.1f}" cy="{f(a-i*.045)[1]+9*sin(i*1.7):.1f}" r="{12-i*.35:.1f}" fill="#fff" opacity="{.5*(1-i/30):.2f}"/>' for i in range(3, 30)); return over(view('cold', .4, .35, 1.05), tr + g(bird(t, PEN, k=.95 * sin(t * 13), feet=1), x, y, .95, fl, rot=r))
def p_land(t):
    a = t - at(66, 2); b = ''.join(shadow(x, y, 90 * s) + g(stand(t + i, a * 1.5 + i * .27 + .01, .22, look=.5), x, y, s) for i, (x, y, s) in sorted(enumerate(((-60 + a * 105, 560, .72), (170 + a * 105, 580, .8), (400 + a * 105, 650, 1.12), (30 + a * 105, 690, 1.0))), key=lambda p: p[1][1])); return over(view('ice', .3 + .03 * a, 1), b + snow(t, 30, 20))
def p_slide(t):
    a = t - at(66, 4); x = mix(-250, 1000, ez(a, -.2, 3.2)); y = mix(430, 610, ez(a, 0, 1.4)); sp = 1 - ez(a, 1.8, 3.2); r = 15 * (1 - ez(a, .6, 1.5)); hill = '<path d="M-10 420C240 440 420 640 760 652H1290V730H-10Z" fill="#fff"/><path d="M-10 420C240 440 420 640 760 652" stroke="#cfe6f2" stroke-width="7" fill="none"/>'
    y = 452 + 168 * ez(x, 60, 760); puff = ''.join(f'<circle cx="{x-190-i*26:.0f}" cy="{y+22-((a*3+i*.31)%1)*46:.0f}" r="{11-i*.6:.1f}" fill="#fff" stroke="#d3e8f3" stroke-width="2" opacity="{sp:.2f}"/>' for i in range(9)); return over(view('ice', .5, .8), hill + puff + g(bird(t, PEN, k=-.12 + .25 * sin(t * 9) * (1 - sp), k2=.3, feet=1, wave=2), x, y - 34, 1.1, rot=r if x > 0 else 6))
def p_south(t):
    a = t - at(67, 0); return over(view('ice', .2 + .03 * a, 1, 1.0 + .02 * a), berg(1080, 470, .8) + shadow(560, 660, 140) + g(stand(t, 0, .08, look=.5 * sin(a)), 560, 660, 1.55) + snow(t, 90, 90, 1.2))
def p_egg(t):
    a = t - at(67, 1); z = ez(a, .2, 1.6); s = mix(1.6, 2.7, z); return over(view('ice', .5, 1, 1.1), g(stand(t, 0, .03, egg=1, look=.15 * sin(t)), 640, mix(665, 690, z), s) + glow(640, mix(665, 690, z) - 36 * s, 66 * s, 58 * s, ez(a, 1.5, 1.9) * (1 - ez(a, 4.2, 4.6))) + g(heart(), 960, 260 - 12 * sin(t * 3), .9 * pop(t, at(67, 1) + 2.6) + .001) + snow(t, 60, 70, 1.2))
def p_cold(t):
    a = t - at(67, 2); return over(view('storm', .4, 1), ''.join(shadow(x, 650, 90) + g(stand(t + i, 0, .02, egg=1, tilt=1.5 * sin(t * 24 + i)), x, 650, 1.1) for i, x in enumerate((260, 660, 1040))) + snow(t * 1.6, 170, 420, 1.3) + gust(t * 1.5, 900, 120, 3))
def p_huddle(t):
    a = t - at(67, 3); k = ez(a, -.2, 1.8); P = [(-2.6, 0), (-1.55, 0), (-.5, 0), (.5, 0), (1.55, 0), (2.6, 0), (-2.05, 1), (-1, 1), (0, 1), (1, 1), (2.05, 1), (-1.5, 2), (-.5, 2), (.5, 2), (1.5, 2)]; w = mix(215, 128, k); b = f'<ellipse cx="640" cy="560" rx="{470*k:.0f}" ry="{210*k:.0f}" fill="#ffb347" opacity="{.28*k:.2f}"/>'
    for i, (c, r) in enumerate(P):
        x, y, s = 640 + c * w, 540 + r * 72, .82 + .1 * r; b += shadow(x, y, 80 * s) + g(stand(t + i * .6, 0, .02, look=-cl(c / 2, -1, 1) * k, tilt=2 * sin(t * 2 + i)), x, y, s)
        if (c, r) == (.5, 2): b += g(chick(t), 640, y + 14, .72 * pop(t, at(67, 3) + 2.0) + .001)
    return over(view('storm', .5, 1), b + snow(t, 110, 200, 1.2))
def p_listen(t):
    a = t - at(68, 0); return over(view('ice', .5, 1, 1.05), shadow(640, 660, 140) + g(stand(t, 0, .08, look=.7 * sin(a * 1.6)), 640, 660, 1.5) + shadow(900, 672, 60) + g(chick(t), 900, 672, 1.0))
HITS = ((.15, 0), (.95, 1), (1.95, 0), (2.5, 0), (3.3, 1), (3.95, 1))
def p_call(t):
    a = t - AT['song']; o = [max([sin(pi * cl((a - s) / .5)) for s, k in HITS if k == j]) for j in (0, 1)]; k = ez(a, -.3, .1) * (1 - ez(a, SONG - .6, SONG)); b = ''
    for j, (x, f) in enumerate(((400, 1), (880, -1))): b += shadow(x, 655, 130) + (f'<g opacity="{o[j]:.2f}">' + rings(x + f * 40, 270, t, -42 if f > 0 else 138, 42 if f > 0 else 222, '#fff', 3, 60) + '</g>' if o[j] > .03 else '') + g(stand(t + j, 0, .1 + .5 * o[j], look=.8 * f * (1 - .4 * o[j]), open_=o[j]), x, 655 - 18 * o[j], 1.38)
    im = over(view('ice', .5, 1, 1.05), b); T(im, 'הקלטה אמיתית של פינגווינים, גן החיות לייפציג · Bidone, Freesound', 640, 695, 22, k); return im
def p_funny(t):
    a = t - at(69, 0); return over(view('ice', .5, 1, 1.05), ''.join(shadow(x, 655, 130 * s) + g(stand(t + x, 0, .5 + .4 * sin(t * 12 + x), look=f * .3, open_=.6 + .4 * sin(t * 12)), x, 655 - 34 * abs(sin(a * 6 + x)), 1.38 * s) for x, f, s in ((400, 1, 1), (880, -1, 1))) + shadow(640, 670, 50) + g(chick(t, .5 + .5 * sin(t * 11)), 640, 670 - 24 * abs(sin(a * 7)), .95))
def p_who(t):
    a = t - at(69, 1); A = t > at(69, 2) - .1; B = t > at(69, 4) - .1; hi = lambda on: 1.12 + .05 * sin(t * 6) if on else 1; x = 330 + a * 62; b = g(bird(t, ALB, k=.5 + .06 * sin(t * 1.4), k2=.92, wave=2), x, 230 + 10 * sin(t * 1.5), .92 * hi(A and not B)) + sea(405, t, '#2f86b5', .0, 8) + bubbles(t * 1.4, x - 150, 560, 6, 130) + g(bird(t, PEN, k=.85 * sin(t * 5), feet=1), x, 565 + 10 * sin(t * 1.5 + 1), .92 * hi(B)); im = over(view('half', .3 + .02 * a, .3), b)
    pa, pb = pop(t, at(69, 1) + .4) * (1 - ez(t, at(69, 2) - .3, at(69, 2))), pop(t, at(69, 3) + .3) * (1 - ez(t, at(69, 4) - .3, at(69, 4))); big(im, pa, 1130, 150, 130); big(im, pb, 1130, 560, 130)
    if A: T(im, 'אַלְבַּטְרוֹס', 300, 80, 58, ez(t, at(69, 2) - .1, at(69, 2) + .3))
    if B: T(im, 'פִּינְגְּוִין', 300, 660, 58, ez(t, at(69, 4) - .1, at(69, 4) + .3))
    return im
def p_bye(t):
    a = t - at(69, 5); im = over(view('edge', .2, 1), g(bird(t, ALB, k=.6 + .1 * sin(t * 1.5), k2=.95), 1000 - a * 26, 250 + 10 * sin(t * 1.4), .72, -1) + ''.join(shadow(x, y, 90 * s) + g(stand(t + i, 0, f, look=.2), x, y - h, s) for i, (x, y, s, f, h) in enumerate(((180, 590, .95, .1, 0), (420, 600, 1.15, .5 + .4 * sin(t * 9), 16 * abs(sin(a * 5)))))) + shadow(610, 612, 44) + g(chick(t, .5 + .5 * sin(t * 9)), 610, 612 - 14 * abs(sin(a * 6)), .85) + g(bird(t, PEN, k=.6 * sin(t * 5), feet=1), 1010, 640, .6, -1, rot=8) + ''.join(g(heart(), x, 300 - 40 * ((a * .5 + k * .3) % 1), .5, o=1 - ((a * .5 + k * .3) % 1)) for k, x in enumerate((290, 560, 720))))
    T(im, 'לְהִתְרָאוֹת!', 640, 100, 84, ez(a, .1, .7)); return im
Z = .35
SHOTS = [(0, p_title), (at(61, 0) - .3, p_meet), (at(61, 2) - Z, p_parts), (at(61, 3) - .2, p_bird), (at(61, 4) - Z, p_noair), (at(61, 5) - Z, p_where), (at(62, 0) - .4, p_clock), (at(62, 0) + 2.3, p_dino), (at(62, 1) - Z, p_ich), (at(62, 3) - Z, p_gull), (at(62, 4) - Z, p_teeth), (at(62, 5) - Z, p_kin), (at(63, 0) - .4, p_years), (at(63, 1) - Z, p_split), (at(64, 0) - .4, p_alb), (at(64, 1) - Z, p_long), (at(64, 2) - Z, p_glide), (at(65, 0) - .4, p_dive), (at(65, 1) - .1, p_catch), (at(65, 2) - Z, p_morph), (at(65, 4) - Z, p_nofly), (at(65, 5) - Z, p_under), (at(66, 0) - .4, p_arrive), (at(66, 1) - Z, p_fast), (at(66, 2) - Z, p_land), (at(66, 4) - .3, p_slide), (at(67, 0) - .4, p_south), (at(67, 1) - Z, p_egg), (at(67, 2) - Z, p_cold), (at(67, 3) - .2, p_huddle), (at(68, 0) - .4, p_listen), (AT['song'] - .2, p_call), (at(69, 0) - .2, p_funny), (at(69, 1) - Z, p_who), (at(69, 5) - Z, p_bye)]

# ---- pictures for the page
def alone(w, h, body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
def art():
    A = HERE + '/../../assets/'; t = 1.0; still_ = dict(k=.5, wave=0)
    P = {'penguin': doc(1200, 800, 'ice', shadow(560, 720, 190) + g(stand(t, 0, .35, look=.2), 560, 720, 2.0) + shadow(860, 735, 80) + g(chick(t, .4), 860, 735, 1.5) + g(bird(t, GULL, k=.7), 190, 170, .5) + snow(t, 40, 0), 200),
         'penguin-dive': doc(1200, 900, 'dive', '<path d="M0 0H1200V170H0Z" fill="#bfe6f5"/><path d="M0 170q50 -16 100 0t100 0t100 0t100 0t100 0t100 0t100 0t100 0t100 0t100 0t100 0t100 0" fill="none" stroke="#fff" stroke-width="10"/><path d="M780 128C860 104 1080 100 1200 108V262C1130 300 1040 262 960 282S820 250 790 210Z" fill="#cfeaf6"/><path d="M770 128C860 100 1080 96 1200 104V196C1120 214 1000 190 900 200S790 180 770 128Z" fill="#fff"/>', 200),
         'penguin-swim': alone(400, 240, g(bird(t, PEN, k=-.62, k2=.5, feet=1, wave=0), 196, 116, 1.0)),
         'penguin-fish': alone(120, 80, g(fish(1), 66, 40, 1.0)),
         'penguin-stand': alone(300, 320, g(stand(t, 0, .45, look=.5), 150, 314)),
         'penguin-chick': alone(180, 150, g(chick(t, .5), 90, 146)),
         'fact-penguin-bird': doc(800, 600, 'cold', bubbles(t, 180, 420, 7, 280) + g(bird(t, PEN, k=-.8, k2=.6, feet=1), 410, 330, 1.75, rot=-8) + g(fish(1), 690, 480, 1.1) + g(fish(2), 610, 540, .9), 260),
         'fact-penguin-albatross': doc(800, 600, 'half', g(bird(t, ALB, k=.42, k2=.62), 400, 220, .95) + bubbles(t, 230, 450, 5, 100) + g(bird(t, PEN, k=-.7, k2=.5, feet=1), 410, 450, .95), 260),
         'fact-penguin-ichthyornis': doc(800, 600, 'dinosea', dino(150, 330, .36) + dino(262, 336, .22) + g(bird(t, ICH, k=.55, k2=.72, gape=.7, teeth=1, wave=0), 420, 330, 1.75), 0),
         'fact-penguin-egg': doc(800, 600, 'ice', shadow(400, 565, 170) + g(stand(t, 0, .05, egg=1), 400, 565, 1.72) + g(heart(), 640, 190, 1), 260),
         'fact-penguin-huddle': doc(800, 600, 'storm', ''.join(shadow(400 + c * 118, 400 + r * 80, 80) + g(stand(t + c, 0, .02, look=-cl(c / 2, -1, 1)), 400 + c * 118, 400 + r * 80, .84 + .1 * r) for c, r in ((-2.5, 0), (-1.5, 0), (-.5, 0), (.5, 0), (1.5, 0), (2.5, 0), (-2, 1), (-1, 1), (0, 1), (1, 1), (2, 1), (-1.5, 2), (-.5, 2), (.5, 2), (1.5, 2))) + snow(t, 80, 0), 260),
         'fact-penguin-giant': doc(800, 600, 'ice', shadow(290, 565, 150) + g(stand(t, 0, .1, look=.4), 290, 565, 1.72) + shadow(580, 565, 100) + g(stand(t, 0, .1, look=-.5), 580, 565, 1.12), 260)}
    for n, s in P.items(): open(A + n + '.svg', 'w').write(s)
    c = 4; sh = Image.new('RGB', (c * 480, 1080), '#88aacc')
    for i, (n, s) in enumerate(P.items()):
        w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); W_ = min(470, 350 * w // h); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W_, output_height=W_ * h // w))).convert("RGBA"); sh.paste(im, (i % c * 480, i // c * 360), im)
    sh.save('out/penguin-art.png')
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__': art() if sys.argv[1] == 'art' else film.main(still, raw, END, 'penguin')
