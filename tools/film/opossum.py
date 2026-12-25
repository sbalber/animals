"""The opossum film and the page's pictures. Run inside video-work/: python3.11 ../tools/film/opossum.py sheet 2,10,30 | render | art
All drawings are original; the maps use Natural Earth land outlines (public domain), moved by hand to show old seas and joined continents."""
from kangaroo import *
from kangaroo import _near
from opossum_timeline import D as DUR, at, END
D_ = lambda k, i: DUR[str(k)][i]
GREY, GREYD, GREYL = '#a9a7b2', '#797784', '#cfced6'      # the shaggy coat: middle, guard hairs, under-fur
FACE, SKN, SKND, DARK = '#fbf8f4', '#f0b5ab', '#d88f88', '#4a454f'
BROWN_ = ('#a58560', '#7a5f42', '#c7a982', '#ead9ba')     # the early relatives: the same animal in brown, without the white face
rnd = lambda i, k=12.9898: sin(i * k + 4.1) * 43758.5453 % 1
def over(im, b):      # like film.over, but a drawing that fills the page has no transparency, and that must not matter
    p = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{b}</svg>'.encode()))).convert('RGBA'); im.paste(p, (0, 0), p); return im
line = lambda d, c, w: f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" {OUT}/>'

# ---- the opossum, facing right, feet on y=0, about 330 long without the tail. A pose: the line of the back (x, y, thickness, tail first), four legs (hip, knee, foot), the head (x, y, turn), the tail and how far the body is rolled on its side.
STAND = dict(b=([-128, -92, -40, 20, 66, 94], [-88, -100, -108, -104, -104, -108], [26, 48, 60, 54, 42, 32]), hn=[-86, -74, -66, -40, -84, -8], fn=[54, -76, 62, -42, 56, -8], hf=[-58, -74, -36, -40, -52, -8], ff=[76, -78, 86, -44, 82, -8], head=[108, -116, 4], tail=[-142, -84, -196, -66, -240, -34, -292, -22, -340, -44], roll=[0])
def pose(base=STAND, **k): return {**base, **{a: (v if isinstance(v, (list, tuple)) else [v]) for a, v in k.items()}}
POSES = {'stand': STAND,
 'alert': pose(b=([-128, -92, -40, 20, 62, 84], [-86, -98, -108, -112, -124, -138], [26, 48, 58, 52, 40, 32]), head=[96, -152, -12], tail=[-142, -82, -190, -84, -226, -118, -272, -138, -312, -112]),
 'sniff': pose(b=([-128, -92, -40, 20, 66, 92], [-90, -104, -112, -98, -84, -76], [26, 48, 60, 54, 42, 32]), head=[104, -70, 26]),
 'crouch': pose(b=([-128, -92, -40, 20, 66, 94], [-54, -66, -72, -66, -62, -64], [26, 48, 58, 52, 40, 30]), hn=[-86, -48, -58, -34, -88, -7], fn=[54, -48, 76, -28, 62, -7], hf=[-58, -48, -30, -32, -54, -7], ff=[76, -48, 96, -30, 88, -7], head=[108, -72, 0]),
 'stiff': pose(b=([-128, -92, -40, 20, 66, 94], [-94, -106, -114, -112, -112, -116], [28, 50, 60, 55, 44, 34]), hn=[-86, -80, -96, -44, -104, -8], hf=[-58, -80, -62, -44, -68, -8], fn=[54, -82, 64, -44, 76, -8], ff=[76, -82, 90, -46, 102, -8], head=[106, -126, -10], tail=[-142, -90, -200, -112, -254, -128, -306, -138, -354, -142]),
 'dead': pose(b=([-128, -92, -40, 20, 66, 96], [-38, -50, -58, -54, -42, -36], [26, 46, 56, 52, 40, 30]), hn=[-84, -62, -62, -108, -30, -100], hf=[-52, -70, -26, -112, 6, -106], fn=[42, -62, 66, -98, 94, -86], ff=[62, -58, 92, -84, 118, -66], head=[106, -38, 13], tail=[-140, -34, -190, -18, -240, -10, -294, -9, -344, -8], roll=112),
 'ride': pose(b=([-96, -66, -22, 28, 62, 82], [-40, -46, -54, -54, -58, -66], [22, 36, 44, 40, 34, 28]), hn=[-58, -34, -30, -16, -56, 2], hf=[-40, -34, -14, -16, -38, 2], fn=[46, -36, 66, -14, 50, 4], ff=[62, -36, 82, -14, 68, 4], head=[92, -78, -8], tail=[-108, -34, -140, -14, -166, 2, -190, -14, -178, -36]),
 'climb': pose(b=([-128, -92, -40, 20, 66, 94], [-60, -72, -82, -82, -86, -94], [26, 46, 56, 52, 42, 32]), hn=[-84, -50, -44, -34, -74, -6], hf=[-54, -50, -14, -34, -40, -6], fn=[56, -58, 98, -52, 108, -8], ff=[78, -60, 124, -56, 140, -8], head=[108, -104, -20])}
def blend(a, b, x):
    A, B_ = (POSES[p] if isinstance(p, str) else p for p in (a, b))
    if x <= 0 or A is B_: return A
    return {k: tuple(pt(p, q, x) for p, q in zip(A[k], B_[k])) if k == 'b' else pt(A[k], B_[k], x) for k in A}
def shaggy(side, mid, amp, seed=0.):
    """One edge of the coat, tail first: locks of hair that lean back."""
    o = []
    for i, (p, q) in enumerate(zip(side, side[1:])):
        m = mid[i]; k = math.hypot(p[0] - m[0], p[1] - m[1]) or 1; a = amp * (.55 + .75 * rnd(i + seed)); o += [p, (p[0] + (p[0] - m[0]) / k * a + (p[0] - q[0]) * .9, p[1] + (p[1] - m[1]) / k * a + (p[1] - q[1]) * .9)] if i % 2 == 0 else [p]
    return o + side[-1:]
def tail_(P, c=SKN, d=SKND, base=GREYD, w=1.):
    """Long and bare, thick at the root, where the coat ends in a dark fringe."""
    X, Y = P[::2], P[1::2]; n = 30; q = [(spl(X, i / n), spl(Y, i / n)) for i in range(n + 1)]; r = [mix(12.5, 4, (i / n) ** .8) * w for i in range(n + 1)]; l, h = [], []
    for i, (x, y) in enumerate(q):
        a, b = q[max(0, i - 1)], q[min(n, i + 1)]; k = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = (b[1] - a[1]) / k, -(b[0] - a[0]) / k; l.append((x + nx * r[i], y + ny * r[i])); h.append((x - nx * r[i], y - ny * r[i]))
    dk = l[:6] + [(q[8][0], q[8][1])] + h[:6][::-1]
    return f'<path d="{poly(l + h[::-1])}" fill="{c}"/><circle cx="{q[-1][0]:.1f}" cy="{q[-1][1]:.1f}" r="{r[-1]:.1f}" fill="{c}"/>' + line(''.join(f'M{f1(l[i])}L{f1(h[i])}' for i in range(9, n - 1, 2)), d, 1.6).replace('/>', ' opacity=".55"/>') + f'<path d="{poly(dk)}" fill="{base}"/>'
def eye_(x, y, r, t, shut=None, wide=0., look=0., c=K):
    """Black and shiny. wide: a fright. shut: None blinks by itself."""
    if (t % 3.7) < .13 if shut is None else shut > .5: return line(f'M{x-r} {y}q{r} {r*.8:.1f} {2*r} 0', c, r * .5)
    if wide > .1: return f'<circle cx="{x}" cy="{y}" r="{r*(1+.55*wide):.1f}" fill="#fff" stroke="{c}" stroke-width="2.5"/><circle cx="{x+look:.1f}" cy="{y}" r="{r*(1-.4*wide):.1f}" fill="{c}"/><circle cx="{x+look+r*.2:.1f}" cy="{y-r*.25:.1f}" r="{r*.2:.1f}" fill="#fff"/>'
    k = 1 if shut is None else 1 - shut; return g(f'<circle r="{r}" fill="{c}"/><circle cx="{look+r*.34:.1f}" cy="{-r*.36:.1f}" r="{r*.36:.1f}" fill="#fff"/><circle cx="{look-r*.3:.1f}" cy="{r*.36:.1f}" r="{r*.17:.1f}" fill="#fff" opacity=".8"/>', x, y).replace('scale(1.0000 1.0000)', f'scale(1 {max(.1, k):.2f})')
def ear_(x, y, r, rot, s=1., c=DARK, tip='#f6e3d8'): return g(f'<ellipse cy="{-r*.72:.1f}" rx="{r}" ry="{r*1.02:.1f}" fill="{c}"/><path d="M{-r*.82:.1f} {-r*1.28:.1f}C{-r*.6:.1f} {-r*1.98:.1f} {r*.6:.1f} {-r*1.98:.1f} {r*.82:.1f} {-r*1.28:.1f}C{r*.4:.1f} {-r*1.56:.1f} {-r*.4:.1f} {-r*1.56:.1f} {-r*.82:.1f} {-r*1.28:.1f}Z" fill="{tip}"/><ellipse cx="{r*.06:.1f}" cy="{-r*.62:.1f}" rx="{r*.56:.1f}" ry="{r*.62:.1f}" fill="#6d6470"/>', x, y, s, rot=rot)
def ohead(t, mouth=0., shut=None, tongue=0., wide=0., look=0., ear=0., tone=None, grin=0.):
    """From the side, facing right; 0,0 is where the neck ends. A long white face, a pink nose, round black ears with pale tips."""
    c, d, f = (tone[0], tone[1], tone[3]) if tone else (GREY, GREYD, FACE); w = 7 * sin(t * 1.9) * (1 if (t % 5) < 1.1 else .12) + ear; m = 17 * mouth
    jaw = f'<path d="M58 22L112 11C116 {16+m:.1f} 104 {24+m*1.15:.1f} 88 {25+m:.1f}C74 {28+m*.7:.1f} 62 28 58 22Z" fill="#8c3b45"/><path d="M50 22C62 {27+m*.8:.1f} 88 {25+m:.1f} 106 {15+m:.1f}C104 {27+m:.1f} 84 {34+m:.1f} 64 {32+m*.5:.1f}Z" fill="{f}"/>' if mouth > .04 else ''
    if tongue > .02: jaw += g('<path d="M-8 -4C-10 14 -10 30 0 38C12 40 18 26 14 -4Z" fill="#ee7f8d"/><path d="M3 2V22" stroke="#cf5f70" stroke-width="3" stroke-linecap="round"/>', 92, 16, 1, rot=-18).replace('scale(1.0000 1.0000)', f'scale(1 {tongue:.2f})')
    if grin: jaw += '<path d="M60 20Q92 26 118 9L116 18Q92 34 62 27Z" fill="#fff" stroke="#b9aea6" stroke-width="2"/>' + line(''.join(f'M{66+i*6.6:.1f} {21.6-i*i*.12+1.5:.1f}v7' for i in range(8)), '#b9aea6', 1.8)
    ruff = f'<path d="M34 -52C10 -58 -16 -40 -20 -20L-32 -14L-21 -7L-32 4L-19 8L-26 20L-11 19L-12 31L2 26L8 38L18 29L30 38L36 28L58 26Z" fill="{f}"/>'
    whisk = '<g opacity=".75">' + line(f'M104 6q16 10 30 {12+2*sin(t*5):.1f}M101 9q10 12 22 {18+2*sin(t*5+1):.1f}M96 10q2 12 8 {21+sin(t*5+2):.1f}', '#8d8a94' if not tone else d, 2) + '</g>'
    return ear_(34, -50, 22, 20 + w * .6, c=hexmix(DARK, '#2a262c', .4) if not tone else d, tip='#cfc0bb' if not tone else c) + jaw + ruff + f'<path d="M-6 -6C-10 -40 12 -62 40 -61C64 -60 78 -40 98 -23L122 -11C132 -5 130 8 119 11C98 14 80 24 58 26C24 30 0 20 -6 -6Z" fill="{f}"/><path d="M-4 -22C2 -48 18 -62 40 -61C56 -60 66 -51 77 -41C62 -46 50 -44 42 -34C30 -22 8 -34 -4 -22Z" fill="{c}"/><path d="M48 -33C56 -42 76 -37 92 -20C78 -19 60 -14 53 -18C47 -22 45 -28 48 -33Z" fill="{hexmix(f, d, .55)}"/>' + ear_(6, -46, 25, -14 - w, c=DARK if not tone else d, tip='#f6e3d8' if not tone else c) + eye_(64, -27, 9.5, t, shut, wide, look) + f'<path d="M111 -16C122 -19 133 -10 130 0C124 6 112 0 110 -8Z" fill="{SKN if tone else "#ee8797"}"/><circle cx="123" cy="-11" r="2.6" fill="#fff" opacity=".8"/>' + ('' if mouth > .04 or grin else line('M118 11C104 13 92 20 78 18q-6 -1 -8 -6', '#7d6f72', 3)) + f'<circle cx="74" cy="4" r="8" fill="#f2a0a4" opacity=".4"/>' + whisk
def paw(x, y, r=0., c=SKN, s=1.): return g(f'<path d="M-13 3C-14 -9 0 -12 10 -8C20 -6 27 0 25 5C20 9 -8 9 -13 3Z" fill="{c}"/>' + line('M12 5l12 1M11 0l14 -1M8 -5l12 -4', c, 5) + line('M15 3h6M14 -2h6', SKND, 1.6), x, y, s, rot=r)
def oposs(t, p='stand', walk=None, tone=None, hs=1., tail=None, wag=1., legw=1., neck=0., hairs=70, seg=44, **face):
    """The whole animal. walk: the phase of the steps. hs: the size of the head, larger for the young. face: passed on to the head."""
    q = blend(p, p, 0); X, Y, R_ = (list(v) for v in q['b']); c, d, l, f = tone or (GREY, GREYD, GREYL, FACE); br = 1.4 * sin(t * 2.3); roll = q['roll'][0]; bob = 0
    if walk is not None: bob = 3 * sin(2 * walk); Y = [y + bob + (3 * sin(walk + i)) * .4 for i, y in enumerate(Y)]
    R_ = [r + (br if i in (2, 3) else 0) for i, r in enumerate(R_)]; s, top, low, cap = spine(X, Y, R_, n=seg); n = len(s) - 1
    def leg3(k, ph, col):
        a, b_, x, y, u, v = q[k]; b_ += bob
        if walk is not None: sw, li = 27 * sin(walk + ph), max(0, cos(walk + ph)) * 15; u += sw; v -= li; x += sw * .5 + li * .5; y -= li * .5
        W_ = [44 * legw, 27 * legw, 17] if k[0] == 'h' else [34 * legw, 24 * legw, 16]; a2 = math.degrees(math.atan2(v - y, u - x)) - 90 if roll > 40 else 0
        return limb([(a, b_), (x, y), (u, v)], W_, col) + paw(u, v, a2 * .8 + (25 if roll > 40 else 0) - (max(0, cos(walk + ph)) * -18 if walk is not None else 0), SKN if not tone else hexmix(d, SKN, .5))
    P = list(tail or q['tail']); m = len(P) // 2; P = [v + (0 if i < 2 else (i // 2) / m * (4 * sin(t * 1.7 - i * .4) if i % 2 else 0) * wag * (roll < 40)) for i, v in enumerate(P)]
    far, near = (hexmix(DARK, '#26222a', .35), DARK) if not tone else (hexmix(d, '#3a2a1a', .35), d); hx, hy, hr = q['head']
    body = f'<path d="{poly(shaggy(top, s, 11) + cap + shaggy(low, s, 9, 50)[::-1])}" fill="{c}"/><circle cx="{X[0]:.1f}" cy="{Y[0]:.1f}" r="{R_[0]:.1f}" fill="{c}"/>'
    # the paler belly turns to the viewer when the animal rolls over
    k = cos(math.radians(roll)); a, b_ = max(-1, k - .62), min(1, k + .5); i0, i1 = int(.1 * n), int(.93 * n); bl = lambda v: [(mix(s[i][0], (low if v > 0 else top)[i][0], abs(v) * (sin(pi * (i - i0) / (i1 - i0)) ** .4 if abs(v) < 1 else 1)), mix(s[i][1], (low if v > 0 else top)[i][1], abs(v) * (sin(pi * (i - i0) / (i1 - i0)) ** .4 if abs(v) < 1 else 1))) for i in range(i0, i1 + 1)]
    body += f'<path d="{poly(bl(b_) + bl(a)[::-1])}" fill="{hexmix(l, f, .55)}" opacity=".9"/>'
    hair = {GREYD if not tone else d: '', l: ''}
    for j in range(hairs):      # single dark and pale hairs
        i = int(n * (.05 + .88 * rnd(j))); v = -.92 + 1.5 * rnd(j, 78.233)
        if a - .1 < v < b_ + .1: continue
        z = low if v > 0 else top; x, y = mix(s[i][0], z[i][0], abs(v)), mix(s[i][1], z[i][1], abs(v)); g_ = s[max(0, i - 2)]; h = s[min(n, i + 2)]; w = math.hypot(h[0] - g_[0], h[1] - g_[1]) or 1; e = (13 + 9 * rnd(j, 5.1)); hair[list(hair)[j % 3 == 0]] += f'M{x:.1f} {y:.1f}l{-(h[0]-g_[0])/w*e:.1f} {-(h[1]-g_[1])/w*e+4:.1f}'
    body += ''.join(line(v, k_, 3.4) for k_, v in hair.items() if v)
    hd = g(ohead(t, tone=tone, **face), hx, hy + bob * .6, hs, rot=hr + neck)
    legs = [leg3('hf', pi, far), leg3('ff', 0, far), leg3('hn', 0, near), leg3('fn', pi, near)]; tl = tail_(P, *((SKN, SKND, GREYD) if not tone else (hexmix(l, SKN, .4), d, d)))
    return tl + (legs[0] + legs[1] + body + legs[2] + legs[3] + hd if roll < 40 else body + legs[0] + legs[1] + legs[2] + legs[3] + hd)
STRIDE = 27 * 4 / (2 * pi)       # ground covered for one radian of walking, at scale 1
def young(t, p='ride', **k): return oposs(t, p, hs=k.pop('hs', 1.12), legw=.85, **k)
def ofront(t, mouth=0., shut=None, wide=0., look=0., grin=0., tone=None, ear=0.):
    """The head from the front, about 190 wide; 0,0 is the middle of the face."""
    c, d, f = (tone[0], tone[1], tone[3]) if tone else (GREY, GREYD, FACE); w = 6 * sin(t * 1.9) * (1 if (t % 5) < 1.1 else .15) + ear; m = 20 * mouth
    ruff = 'M-84 -14L-100 0L-86 8L-98 26L-80 28L-86 48L-66 44L-62 62L-44 54L-30 70L0 62L30 70L44 54L62 62L66 44L86 48L80 28L98 26L86 8L100 0L84 -14Z'
    o = ear_(-52, -44, 28, -24 - w, c=DARK if not tone else d, tip='#f6e3d8' if not tone else c) + ear_(52, -44, 28, 24 + w, c=DARK if not tone else d, tip='#f6e3d8' if not tone else c) + f'<path d="{ruff}" fill="{f}"/>'
    o += f'<path d="M-86 -18C-84 -66 -40 -82 0 -82S84 -66 86 -18C86 14 56 34 38 54C26 72 -26 72 -38 54C-56 34 -86 14 -86 -18Z" fill="{f}"/><path d="M-84 -26C-80 -68 -38 -82 0 -82S80 -68 84 -26C66 -52 32 -58 18 -40L0 -8L-18 -40C-32 -58 -66 -52 -84 -26Z" fill="{c}"/><path d="M-62 -26C-58 -44 -28 -40 -18 -14C-22 2 -44 6 -54 -6C-60 -12 -64 -18 -62 -26ZM62 -26C58 -44 28 -40 18 -14C22 2 44 6 54 -6C60 -12 64 -18 62 -26Z" fill="{hexmix(f, d, .5)}"/>'
    if grin:     # a wide friendly smile with two rows of small teeth
        P = lambda u, k: (mix(-47, 47, u), 45 + 11 * (1 - (2 * u - 1) ** 2) ** .8 + k * sin(pi * u) ** .5); n = 12; L_ = lambda k: 'L'.join(f1(P(i / 24, k)) for i in range(25))
        o += f'<path d="M-44 44C-30 {70+18*grin:.0f} 30 {70+18*grin:.0f} 44 44Z" fill="{f}"/><path d="M{L_(0)}L{"L".join(f1(P(1 - i / 24, 25 * grin)) for i in range(25))}Z" fill="#fff" stroke="#7d5a60" stroke-width="3.4" stroke-linejoin="round"/>' + line(f'M{f1(P(0,-4))}q-8 -2 -11 -9M{f1(P(1,-4))}q8 -2 11 -9', '#7d5a60', 3.4) + line(f'M{L_(12.5*grin)}' + ''.join(f'M{f1(P(i/n, 1))}L{f1(P(i/n, 24*grin))}' for i in range(1, n)), '#b9a9ab', 2)
    o += eye_(-36, -17, 11.5, t, shut, wide, look) + eye_(36, -17, 11.5, t, shut, wide, look) + f'<path d="M-15 30C-17 20 17 20 15 30C14 41 6 45 0 45S-14 41 -15 30Z" fill="{SKN if tone else "#ee8797"}"/><ellipse cx="-4" cy="28" rx="5" ry="2.8" fill="#fff" opacity=".7"/><circle cx="-54" cy="16" r="10" fill="#f2a0a4" opacity=".4"/><circle cx="54" cy="16" r="10" fill="#f2a0a4" opacity=".4"/>'
    if mouth > .04: o += f'<path d="M-40 46C-36 {66+m*1.5:.0f} 36 {66+m*1.5:.0f} 40 46Z" fill="{f}"/><path d="M-22 52Q0 47 22 52C22 {58+m*1.5:.0f} -22 {58+m*1.5:.0f} -22 52Z" fill="#8c3b45"/><path d="M-11 {54+m*.8:.1f}Q0 {48+m*.7:.1f} 11 {54+m*.8:.1f}Q0 {58+m*1.05:.1f} -11 {54+m*.8:.1f}Z" fill="#ee7f8d"/>'
    if not grin: o += line('M0 45V51' + ('M-20 54Q-8 62 0 52Q8 62 20 54' if mouth <= .04 else ''), '#7d6f72', 3.2)
    return o + '<g opacity=".7">' + line(''.join(f'M{q*24} {36+i*5}q{q*26} {i*5-4+sin(t*5+i):.1f} {q*(52-i*5)} {i*9-5+2*sin(t*5+i):.1f}' for q in (-1, 1) for i in range(3)), '#8d8a94' if not tone else d, 2) + '</g>'
def ositting(t, arms=(38, 38), pouch=0., inside='', tone=None, head='', turn=0., lean=0., tailside=1, hs=1., **face):
    """Sitting up and facing us, about 300 tall. arms: degrees away from the body, 180 points up. pouch: how full it is; inside is drawn behind its edge."""
    c, d, l, f = tone or (GREY, GREYD, GREYL, FACE); dk = DARK if not tone else d; br = 1 + .012 * sin(t * 2.3); foot = SKN if not tone else hexmix(d, SKN, .5)
    side = [(-84, -4), (-98, -34), (-98, -70), (-90, -108), (-74, -142), (-54, -170), (-30, -186)]; pts = [(x, y) for x, y in side] + [(-x, y) for x, y in side[::-1]]; fine = []
    for (a, b), (e, h) in zip(pts, pts[1:]): fine += [(mix(a, e, u), mix(b, h, u)) for u in (0, .34, .67)]
    out = shaggy(fine[:18], [(0, -80)] * 18, 11) + shaggy(fine[18:][::-1], [(0, -80)] * 20, 11, 30)[::-1]
    def arm(q, a):
        r = math.radians(a); S_ = (q * 58, -150); E = (S_[0] + q * 44 * sin(r * .75), S_[1] + 44 * cos(r * .75)); H_ = (E[0] + q * 46 * sin(r * 1.0), E[1] + 46 * cos(r)); return limb([S_, E, H_], [38, 28, 19], dk) + g(paw(4, 0, 0, foot), *H_, 1, 1, rot=90 - a if q > 0 else 90 + a)
    leg_ = lambda q: f'<ellipse cx="{q*66}" cy="-26" rx="36" ry="27" fill="{dk}"/>' + g(f'<ellipse cy="2" rx="17" ry="24" fill="{foot}"/>' + line('M-11 -14v-10M-4 -18v-11M4 -18v-11M11 -14v-10', foot, 7) + f'<ellipse cy="6" rx="9" ry="12" fill="{hexmix(foot, "#d88f88", .4)}"/>', q * 74, -20, 1, rot=q * 22)
    q = tailside; tl = tail_([q * 60, -22, q * 130, -4, q * 190, -12, q * 226, -48, q * (206 + 6 * sin(t * 1.6)), -84, q * 180, -70], *((SKN, SKND, GREYD) if not tone else (hexmix(l, SKN, .4), d, d)))
    b = 1 + .22 * pouch; pc = '' if pouch < 0 else f'<path d="M{-44*b:.0f} -92C-20 {-92-min(1,pouch)*22:.0f} 20 {-92-min(1,pouch)*22:.0f} {44*b:.0f} -92C{24*b:.0f} -74 {-24*b:.0f} -74 {-44*b:.0f} -92Z" fill="#a8636a"/>{inside}<path d="M{-48*b:.0f} -92C{-24*b:.0f} -74 {24*b:.0f} -74 {48*b:.0f} -92C{58*b:.0f} -50 {40*b:.0f} {-18+10*pouch:.0f} 0 {-14+12*pouch:.0f}C{-40*b:.0f} {-18+10*pouch:.0f} {-58*b:.0f} -50 {-48*b:.0f} -92Z" fill="{hexmix(f, l, .55)}"/>' + line(f'M{-48*b:.0f} -92C{-24*b:.0f} -74 {24*b:.0f} -74 {48*b:.0f} -92', hexmix(l, d, .6), 5)
    return tl + g(f'<path d="{poly(out)}" fill="{c}"/><path d="M-62 -10C-78 -80 -52 -170 0 -172S78 -80 62 -10Z" fill="{hexmix(l, f, .6)}"/>', 0, 0, 1).replace('scale(1.0000 1.0000)', f'scale({br:.4f} 1)') + pc + leg_(-1) + leg_(1) + arm(-1, arms[0]) + arm(1, arms[1]) + g(head or ofront(t, tone=tone, **face), 0, -224, hs, rot=lean + turn)
def ocurl(t, tone=None, breath=1.):
    """Asleep, curled up in its own tail; about 300 wide, lying on y=0."""
    c, d, l, f = tone or (GREY, GREYD, GREYL, FACE); k = 1 + .025 * sin(t * 1.7) * breath; q = [(142 * cos(a) * (1 if a < pi / 2 else 1), -62 - 84 * sin(a) * k) for a in (pi * (1.12 - 1.24 * i / 30) for i in range(31))]
    hr = {GREYD if not tone else d: '', l: ''}
    for j in range(44): a = pi * (.12 + .8 * rnd(j)); r = .5 + .42 * rnd(j, 78.2); x, y = 142 * cos(a) * r, -62 - 84 * sin(a) * r * k; hr[list(hr)[j % 3 == 0]] += f'M{x:.1f} {y:.1f}q-9 2 -18 9'
    body = f'<path d="{poly(shaggy(q, [(0, -50)] * 31, 11) + [(120, -4), (60, 0), (-70, 0), (-128, -6)])}" fill="{c}"/>' + ''.join(line(v, a, 3.6) for a, v in hr.items())
    return body + tail_([-118, -36, -90, -6, -20, 2, 60, 2, 120, -10, 138, -34]) + g(ohead(t, shut=1, tone=tone), 6, -44, 1.0, rot=14) + paw(48, -8, 0)
def bee(t, f=1):
    k = 26 * sin(t * 40); wing = lambda r: g('<ellipse cy="-26" rx="14" ry="27" fill="#e8f6ff" opacity=".85" stroke="#b9d6e6" stroke-width="2"/>', -4, -20, rot=r)
    return wing(-30 + k * .4) + f'<path d="M-46 0L-62 3L-46 7Z" fill="#3b2c25"/><ellipse rx="48" ry="29" fill="#f6bf35"/><path d="M-26 -24C-20 -10 -20 10 -26 24L-12 28C-6 12 -6 -12 -12 -28ZM2 -29C8 -12 8 12 2 29L16 27C22 12 22 -12 16 -27Z" fill="#4a3426"/><circle cx="42" cy="-3" r="22" fill="#f6bf35"/>' + eye_(48, -7, 6.5, t, 0) + line('M44 7q7 5 13 0M40 -23q2 -14 14 -18M50 -22q6 -11 16 -11', '#4a3426', 3.4) + wing(14 + k * .4)
FOX, FOXD, FOXL = '#e58140', '#bd5c25', '#fdf3e4'
FOXP = {'stand': dict(b=([-120, -84, -30, 30, 72, 98], [-116, -120, -120, -118, -128, -146], [30, 40, 42, 44, 36, 26]), head=[112, -168, 0], hn=[-84, -100, -96, -56, -84, -7], hf=[-58, -100, -66, -56, -54, -7], fn=[62, -100, 64, -52, 62, -7], ff=[86, -100, 92, -52, 90, -7], tail=[0]),
 'sniff': dict(b=([-120, -84, -30, 30, 76, 106], [-122, -126, -122, -106, -96, -90], [30, 40, 42, 44, 36, 24]), head=[122, -80, 34], hn=[-84, -104, -96, -58, -84, -7], hf=[-58, -104, -66, -58, -54, -7], fn=[62, -84, 82, -46, 70, -7], ff=[86, -84, 108, -46, 100, -7], tail=[14])}
def fhead_(t, shut=None, brow=0., mouth=0., look=0.):
    e = 5 * sin(t * 2.1); er = lambda x, r, c: g(f'<path d="M-15 4C-17 -28 -6 -52 4 -62C14 -46 20 -20 16 4Z" fill="{c}"/><path d="M-3 -34C0 -46 2 -54 4 -62C10 -52 13 -44 15 -34Z" fill="#4a3426"/>', x, -34, rot=r)
    jaw = f'<path d="M50 14L98 4C94 {14+16*mouth:.0f} 72 {24+16*mouth:.0f} 48 22Z" fill="#8c3b45"/><path d="M40 22C60 {24+20*mouth:.0f} 84 {20+16*mouth:.0f} 94 {8+14*mouth:.0f}C84 {30+14*mouth:.0f} 60 {34+10*mouth:.0f} 40 30Z" fill="{FOXL}"/>' if mouth > .04 else ''
    return er(26, 12, FOXD) + jaw + f'<path d="M-26 12C-34 -22 -12 -48 20 -48C44 -48 56 -34 74 -20L104 -8C114 -2 110 8 100 10C78 14 62 22 40 28C14 36 -20 34 -26 12Z" fill="{FOX}"/><path d="M106 3C80 4 62 -2 48 6C38 14 30 22 -22 14L-36 24L-22 28L-26 42L-8 36L0 48L14 36C30 36 50 26 66 19C80 14 100 14 106 3Z" fill="{FOXL}"/>' + er(2, -8 - e, FOX) + eye_(44, -16, 8, t, shut, 0, look) + line(f'M34 {-31-6*brow:.0f}q10 -6 20 {2-3*brow:.0f}', FOXD, 4) + '<ellipse cx="104" cy="-3" rx="10" ry="8" fill="#3b2c25"/><circle cx="102" cy="-6" r="2.4" fill="#fff"/>' + ('' if mouth > .04 else line('M98 8C86 14 72 16 60 12', FOXD, 3))
def brush_(t, w=1.): k = 5 * sin(t * 2.2) * w; return f'<path d="M0 12C-40 {22+k:.0f} -70 {48+k:.0f} -118 {52+k:.0f}C-168 {54+k:.0f} -196 {20+k:.0f} -200 {-4+k:.0f}C-170 {-2+k:.0f} -150 {-22+k:.0f} -104 {-22+k:.0f}C-60 {-22+k:.0f} -30 -22 4 -14Z" fill="{FOX}"/><path d="M-140 {51+k:.0f}C-176 {46+k:.0f} -196 {20+k:.0f} -200 {-4+k:.0f}C-178 {-2+k:.0f} -164 {-10+k:.0f} -146 {-16+k:.0f}L-152 {4+k:.0f}L-134 {14+k:.0f}L-150 {30+k:.0f}Z" fill="{FOXL}"/>'
def fox(t, p='stand', walk=None, **face):
    """Facing right, about 230 long without the tail."""
    A, B_ = (FOXP[k] for k in (p if isinstance(p, tuple) else (p, p, 0))[:2]); u = p[2] if isinstance(p, tuple) else 0; q = {k: tuple(pt(a, b, u) for a, b in zip(A[k], B_[k])) if k == 'b' else pt(A[k], B_[k], u) for k in A}
    X, Y, R_ = (list(v) for v in q['b']); Y = [y + (3 * sin(2 * walk) if walk is not None else 1.2 * sin(t * 2.2)) for y in Y]; s, top, low, cap = spine(X, Y, R_)
    def leg4(k, ph, col):
        a, b, x, y, v, w = q[k]
        if walk is not None: sw, li = 34 * sin(walk + ph), max(0, cos(walk + ph)) * 18; v += sw; w -= li; x += sw * .5; y -= li * .5
        return limb([(a, b), (x, y), (v, w)], [42, 23, 17], col) + limb([(mix(x, v, .35), mix(y, w, .35)), (v, w)], [21, 18], '#4a3426') + g('<path d="M-11 4C-13 -8 6 -11 14 -6C22 -3 22 7 14 7H-6Z" fill="#4a3426"/>', v, w)
    return g(brush_(t), X[0] + 6, Y[0] - 4, 1, rot=q['tail'][0] - 8) + leg4('hf', pi, FOXD) + leg4('ff', 0, FOXD) + f'<path d="{poly(shaggy(top, s, 5) + cap + low[::-1])}" fill="{FOX}"/><circle cx="{X[0]}" cy="{Y[0]:.1f}" r="{R_[0]}" fill="{FOX}"/><path d="{bellyshape(s, low, .3, 1., .2)}" fill="{FOXL}"/>' + leg4('hn', 0, FOX) + leg4('fn', pi, FOX) + g(fhead_(t, **face), q['head'][0], q['head'][1] + (3 * sin(2 * walk) if walk is not None else 0), 1.0, rot=q['head'][2])
def foxfront(t, shrug=0., look=0., mouth=0.):
    """Sitting and facing us, about 290 tall; shrug lifts the shoulders and opens the paws."""
    k = 1 + .01 * sin(t * 2.2); y = -20 * shrug
    ar = lambda q: limb([(q * 40, -132 + y), (q * mix(44, 92, shrug), mix(-70, -104, shrug) + y * .3), (q * mix(26, 132, shrug), mix(-12, -150, shrug))], [34, 25, 18], FOX) + limb([(q * mix(35, 112, shrug), mix(-40, -127, shrug)), (q * mix(26, 132, shrug), mix(-12, -150, shrug))], [22, 19], '#4a3426') + g('<ellipse rx="16" ry="11" fill="#4a3426"/>' + (line('M-7 -8l-3 -8M0 -9v-9M7 -8l3 -8', '#4a3426', 7) if shrug > .5 else ''), q * mix(24, 136, shrug), mix(-8, -154, shrug), rot=q * 40 * shrug)
    er = lambda q: g('<path d="M-24 8C-26 -26 -14 -56 -4 -70C10 -54 24 -26 24 4Z" fill="%s"/><path d="M-12 -2C-12 -24 -8 -40 -3 -50C6 -38 12 -20 12 -4Z" fill="#4a3426"/>' % FOX, q * 46, -34, 1, q, rot=q * 14)
    hd = er(-1) + er(1) + f'<path d="M-84 -6C-80 -52 -40 -62 0 -62S80 -52 84 -6L98 12L74 20C54 40 34 62 0 66C-34 62 -54 40 -74 20L-98 12Z" fill="{FOX}"/><path d="M-98 12C-60 6 -40 -4 -26 14C-18 26 -8 24 0 24S18 26 26 14C40 -4 60 6 98 12L74 22C54 42 34 62 0 66C-34 62 -54 42 -74 22Z" fill="{FOXL}"/>' + eye_(-32, -8, 9, t, None, 0, look) + eye_(32, -8, 9, t, None, 0, look) + line(f'M-46 {-28-10*shrug:.0f}q14 -8 26 0M46 {-28-10*shrug:.0f}q-14 -8 -26 0', FOXD, 5) + '<ellipse cy="28" rx="13" ry="9.5" fill="#3b2c25"/><circle cx="-4" cy="25" r="2.8" fill="#fff"/>' + (line('M0 38V43M-14 46Q-5 50 0 43Q5 50 14 46' if shrug < .3 else 'M0 38V43M-13 51Q0 43 13 51', '#7d4a2c', 3.4))
    return g(brush_(t), -20, -40, 1.0, 1, rot=-6) + g(f'<path d="M-62 0C-80 -60 -60 -150 0 -166C60 -150 80 -60 62 0Z" fill="{FOX}"/><path d="M-34 -8C-44 -60 -34 -140 0 -160C34 -140 44 -60 34 -8Z" fill="{FOXL}"/><ellipse cx="-48" cy="-10" rx="30" ry="14" fill="{FOXD}"/><ellipse cx="48" cy="-10" rx="30" ry="14" fill="{FOXD}"/>') + ar(-1) + ar(1) + g(hd, 0, -204 + y * .5, 1, rot=8 * shrug)

# ---- places
MOONC = '#fdf3cf'
moon = lambda x, y, r=62: f'<circle cx="{x}" cy="{y}" r="{r*2.6:.0f}" fill="{MOONC}" opacity=".08"/><circle cx="{x}" cy="{y}" r="{r*1.7:.0f}" fill="{MOONC}" opacity=".13"/><circle cx="{x}" cy="{y}" r="{r}" fill="{MOONC}"/><circle cx="{x-r*.3:.0f}" cy="{y-r*.2:.0f}" r="{r*.2:.0f}" fill="#e8dab0" opacity=".7"/><circle cx="{x+r*.28:.0f}" cy="{y+r*.3:.0f}" r="{r*.27:.0f}" fill="#e8dab0" opacity=".6"/><circle cx="{x+r*.3:.0f}" cy="{y-r*.42:.0f}" r="{r*.12:.0f}" fill="#e8dab0" opacity=".6"/>'
def ntree(x, y, s, c, k, h=300): return g(f'<path d="M-30 0C-16 -90 -18 -200 -14 -{h}H14C18 -200 18 -90 32 0Z" fill="{k}"/>' + line(f'M0 -{h*.55:.0f}L-52 -{h*.86:.0f}M4 -{h*.62:.0f}L56 -{h*.95:.0f}', k, 13) + ''.join(f'<circle cx="{a}" cy="{-h-b}" r="{r}" fill="{c}"/>' for a, b, r in ((-70, -10, 64), (68, -14, 60), (-34, 56, 70), (42, 60, 68), (0, 10, 78))), x, y, s)
def shroom(x, y, s, c='#d9605a'): return g(f'<path d="M-9 0C-6 -14 -7 -24 -8 -34H8C7 -24 6 -14 9 0Z" fill="#e9dfd2"/><path d="M-32 -30C-30 -62 30 -62 32 -30C16 -24 -16 -24 -32 -30Z" fill="{c}"/><circle cx="-12" cy="-42" r="5" fill="#fff" opacity=".85"/><circle cx="8" cy="-46" r="4" fill="#fff" opacity=".85"/><circle cx="18" cy="-36" r="4" fill="#fff" opacity=".85"/>', x, y, s)
def fernc(x, y, s, a, b, c): return g(''.join(f'<path d="M0 0Q{dx*.4:.0f} {-h} {dx} {-h*.7:.0f}Q{dx*.5:.0f} {-h*.6:.0f} 0 0Z" fill="{k}"/>' for dx, h, k in ((-90, 60, a), (90, 60, a), (-60, 110, b), (60, 110, b), (-20, 140, c), (24, 135, c))), x, y, s)
NF = ('#1f5a55', '#2a7065', '#37867a')
nfern = lambda x, y, s: fernc(x, y, s, *NF)
def treefern(x, y, s, lean=0): return g(f'<path d="M-16 0C-10 -120 {lean-14} -220 {lean-10} -330H{lean+12}C{lean+14} -220 14 -120 18 0Z" fill="#8a6a45"/>' + line(''.join(f'M{lean*i/9-13:.0f} {-30-i*32}h26' for i in range(9)), '#6b4f33', 4) + ''.join(f'<path d="M{lean} -330Q{lean+dx*.5:.0f} {-330-u} {lean+dx} {-330+v}Q{lean+dx*.5:.0f} {-330-u+34} {lean} -322Z" fill="{c}"/>' for dx, u, v, c in ((-170, 60, 40, '#5f9f52'), (170, 60, 40, '#5f9f52'), (-120, 110, -40, '#79b562'), (120, 110, -40, '#79b562'), (-60, 100, 70, '#4f8c48'), (60, 100, 70, '#4f8c48'))), x, y, s)
WAVY = lambda y, a, c: f'<path d="M0 {y}C300 {y-a} 700 {y+a*.5:.0f} 1000 {y-a*.4:.0f}S1450 {y-a*.7:.0f} 1600 {y}V900H0Z" fill="{c}"/>'
GFUR = FUR
for a_, b_ in zip(('#b57a56', '#d9a27f', '#bd8260', '#e0ae8c'), ('#8f8d99', '#c3c1cb', '#9a98a4', '#d2d1d9')): GFUR = GFUR.replace(a_, b_)
film.SCENES.update({
 'nightwood': grad('#141c46', '#4a7b98') + stars(100) + moon(1240, 190) + ''.join(ntree(x, 640, s, '#2b4d6c', '#24405c') for x, s in ((60, 1.1), (300, .9), (520, 1.05), (760, .86), (980, 1.0), (1230, .8), (1480, 1.1))) + WAVY(590, 34, '#2c6265') + ntree(150, 720, 1.5, '#1c3a55', '#172f46') + ntree(1500, 710, 1.55, '#1c3a55', '#172f46') + WAVY(700, 36, '#24565a') + nfern(330, 740, .9) + nfern(1300, 750, 1.1) + nfern(1060, 716, .7) + shroom(420, 746, .9) + shroom(1210, 768, 1.1, '#c98a4a') + WAVY(836, 34, '#1d484f'),
 'deepnight': grad('#0a1030', '#1a2c50') + stars(60) + ''.join(ntree(x, 680, s, '#14233f', '#101c34') for x, s in ((80, 1.3), (380, 1.1), (700, 1.2), (1020, 1.0), (1330, 1.3), (1560, 1.1))) + WAVY(650, 34, '#12263a') + WAVY(780, 30, '#0e1e30'),
 'oldwood': grad('#bfe6da', '#fbf3cc') + '<circle cx="1180" cy="180" r="120" fill="#fff6cf" opacity=".7"/><circle cx="1180" cy="180" r="74" fill="#ffe08a"/>' + ''.join(tree(x, 610, s, c) for x, s, c in ((80, 1.4, '#a6cf9a'), (380, 1.1, '#b5d8a6'), (700, 1.3, '#a6cf9a'), (1010, 1.0, '#b5d8a6'), (1330, 1.3, '#a6cf9a'))) + WAVY(590, 34, '#a7c96c') + treefern(170, 720, 1.25, 20) + treefern(1440, 710, 1.35, -26) + treefern(620, 640, .7, 10) + WAVY(700, 34, '#8fb955') + fern(330, 760, .8) + fern(1220, 770, 1) + WAVY(836, 34, '#79a648'),
 'dawnwood': grad('#7a6fb0', '#ffd9a0') + '<circle cx="800" cy="560" r="300" fill="#ffe9ad" opacity=".45"/><circle cx="800" cy="560" r="150" fill="#ffedb8"/>' + ''.join(ntree(x, 640, s, '#8f86b4', '#7b739f') for x, s in ((60, 1.1), (300, .9), (1000, .9), (1280, 1.0), (1540, 1.1))) + WAVY(590, 34, '#a3b27a') + WAVY(690, 36, '#87a366') + fern(420, 750, .8) + fern(1240, 760, 1) + shroom(520, 740, .8) + WAVY(836, 34, '#6f9055'),
 'gfur': f'<rect width="1600" height="900" fill="#aeacb7"/>{GFUR}'})
def flies(t, n=16, o=1.): return ''.join(f'<circle cx="{(i*211)%1240+20+34*sin(t*.7+i*2):.0f}" cy="{250+(i*137)%380+26*sin(t*.9+i*1.3):.0f}" r="{3+i%3}" fill="#f7f3a0" opacity="{o*max(0,sin(t*1.6+i*1.9))**2:.2f}"/>' for i in range(n))
def notes(t, x, y, n=3): return ''.join(g('<ellipse cx="-6" cy="8" rx="9" ry="7" fill="#fff3c4"/><path d="M2 8V-24Q14 -20 14 -8" stroke="#fff3c4" stroke-width="4" fill="none" stroke-linecap="round"/>', x + 70 * u + 12 * sin(t * 4 + i), y - 90 * u, .6 + .5 * u, o=sin(pi * u)) for i in range(n) for u in ((t * .6 + i / n) % 1,))
def hearts(t, x, y, n=3, s=.6): return ''.join(g(heart(), x + 60 * (i - (n - 1) / 2) + 12 * sin(t * 2 + i), y - 90 * u, s * (.6 + .5 * u), o=sin(pi * u)) for i in range(n) for u in ((t * .5 + i / n) % 1,))
def dust(x, y, u, s=1.): return ''.join(f'<ellipse cx="{x+q*(60+150*u)*(1+.2*i)*s:.0f}" cy="{y-26*sin(pi*u)*(1+i*.5):.0f}" rx="{(26-6*i)*s:.0f}" ry="{(17-4*i)*s:.0f}" fill="#d7dfe0" opacity="{.7*(1-u):.2f}"/>' for q in (-1, 1) for i in range(3)) if 0 < u < 1 else ''
def zz(t, x, y, c='#ffffff'): return ''.join(g(line('M-12 -12H12L-12 12H12', c, 6), x + 60 * u + 14 * sin(u * 6), y - 130 * u, .5 + .9 * u, o=1 - u) for i in range(3) for u in ((t * .3 + i / 3) % 1,))
BUSH = lambda x, y, s, c=NF: g(f'<path d="M-140 0C-160 -50 -120 -84 -92 -80C-84 -124 -28 -140 -4 -116C24 -146 80 -130 90 -86C130 -90 160 -46 140 0Z" fill="{c[0]}"/><path d="M-112 0C-120 -40 -92 -62 -66 -56C-54 -92 -10 -98 8 -76C34 -92 72 -76 74 -46C98 -46 112 -22 104 0Z" fill="{c[1]}"/>' + line('M-40 -30q10 -14 22 -4M20 -44q12 -12 22 0M-10 -14q10 -12 20 -2M58 -18q10 -10 18 0', c[2], 6), x, y, s)

# ---- the family: mother with the young on her back
SLOT = [(64, -146), (16, -156), (-34, -160), (-82, -148), (40, -124), (-10, -130), (-60, -128)]      # four along the back, three lower on her side
def rider(t, i, **k): return young(t + i * 1.7, 'ride', look=1.5 * sin(t + i), hairs=18, seg=22, **k)
def family(t, p='stand', walk=None, n=7, off={}, tone=None, once=False, **k):
    """off: {number: svg or ''} replaces a rider. once: the riders share one drawing, for smaller files."""
    dy = 3 * sin(2 * walk) if walk is not None else 0; b = (f'<defs><g id="y">{rider(t, 0)}</g></defs>' if once else '') + oposs(t, p, walk=walk, tone=tone, **k)
    for i, (x, y) in enumerate(SLOT[:n]): b += off[i] if i in off else g('<use href="#y" xlink:href="#y"/>' if once else rider(t, i), x, y + dy + 1.5 * sin(t * 3 + i), .37, rot=-4 + 3 * sin(t * 2 + i))
    return b
def steps(x, s): return x / (STRIDE * s)      # the phase of the walk at place x, so that the feet do not slide

# ---- maps. The Americas today, cut where the sea once was; the middle piece rises from the water.
AK = .062; AM = _near((-86, 14), AK)
def am(lon, lat): x, y = AM((lon, lat)); return x + 640, y + 360
@lru_cache(None)
def americas(step=1.8):
    P = {'n': [], 'b': [], 's': []}; SOUTH = lambda q: q[1] < 7.2 or q[0] > -77.6 and q[1] < 12.8; MID = lambda q: not SOUTH(q) and q[0] > -85.6 and q[1] < 11.4
    for f in json.load(open('map/land50.json'))['features']:
        c = f['geometry']['coordinates']
        for p in ([c] if f['geometry']['type'] == 'Polygon' else c):
            r = p[0]; x, y = (sum(q[i] for q in r) / len(r) for i in (0, 1))
            if not (-172 < x < -28) or y < -56: continue
            if len(r) > 400 and x < -60: P['n'].append([q for q in r if not SOUTH(q) and not MID(q)]); P['b'].append([q for q in r if MID(q)]); P['s'].append([q for q in r if SOUTH(q)])
            elif len(r) > 18: P['n' if y > 11 else 's'].append(r)
    o = {}
    for k, rs in P.items():
        o[k] = ''
        for r in rs:
            q, last = [], None
            for p in r:
                z = am(*p)
                if last is None or math.hypot(z[0] - last[0], z[1] - last[1]) > (1.0 if k == 'b' else step): q.append(z); last = z
            if len(q) > 4: o[k] += poly(q)
    return o
NAM, SAM, MUD = ('#f2b661', '#c98a35'), ('#8cc47a', '#5f9a52'), ('#d9b26a', '#a97c3c')
def amer(t, rise=0., glow_='', dim=0., step=1.8):
    A = americas(step); b = ''.join(f'<path d="{A[k]}" fill="none" stroke="#bfe6f5" stroke-width="16" stroke-linejoin="round"/>' for k in 'ns')
    if rise > 0: b += f'<g opacity="{cl(rise*1.6):.2f}"><path d="{A["b"]}" fill="none" stroke="#bfe6f5" stroke-width="16" stroke-linejoin="round"/><path d="{A["b"]}" fill="{hexmix("#8a6a4a", MUD[0], rise)}" stroke="{"#ffd93b" if "b" in glow_ else MUD[1]}" stroke-width="{6 if "b" in glow_ else 4}" stroke-linejoin="round"/></g>'
    for k, (c, e) in (('n', NAM), ('s', SAM)): b += f'<path d="{A[k]}" fill="{hexmix(c, "#e9dcc0", dim) if k == "n" else c}" stroke="{"#ffd93b" if k in glow_ else e}" stroke-width="{3.6 if k in glow_ else 2.2}" stroke-linejoin="round"/>'
    return b
def acam(z, cx, cy, body): return f'<g transform="translate({640-cx*z:.1f} {360-cy*z:.1f}) scale({z:.3f})">{body}</g>'
def at_cam(z, cx, cy, p): return 640 + (p[0] - cx) * z, 360 + (p[1] - cy) * z
DOWN = [am(*p) for p in ((-101, 41), (-102, 30), (-97, 19), (-88, 14), (-82, 10), (-76, 6), (-69, -3), (-62, -12), (-59, -19))]
UP = DOWN[::-1]
ISLES = ''.join(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="6" ry="4" fill="#d9c27a" stroke="#bfe6f5" stroke-width="3"/>' for x, y in (am(*p) for p in ((-83.6, 10.4), (-81.6, 9.2), (-79.6, 8.6), (-78.2, 7.8))))
def old(t, p='stand', walk=None, **k): return oposs(t, p, walk=walk, tone=BROWN_, hs=1.06, **k)

# ---- shots
Z = .35
def N(im, s, x, y, size, o=1., fill='#fff3c4', edge='#17254a'): put(im, s, x, y, size, o, fill, edge, 9); return im
def o_title(t):
    x = 330 + 52 * t; im = over(view('nightwood', .5, 1, 1 + .008 * t), flies(t) + shadow(x, 664, 170) + g(family(t, walk=steps(x, 1.3)), x, 660, 1.3) + nfern(1090, 700, 1.2)); p = pop(t, .3)
    if p > .05: N(im, 'הָאוֹפּוֹסוּם', 560, 96, int(92 * p)); N(im, 'שֶׁחָזַר הַבַּיְתָה', 560, 214, int(62 * p), 1, '#ffd98a')
    return im
def glint(t, x, y, d=54, r=17, look=0.):
    return '' if (t % 2.9) < .14 else ''.join(f'<circle cx="{x+q*d}" cy="{y}" r="{r*2:.0f}" fill="#ffe9a0" opacity=".13"/><circle cx="{x+q*d}" cy="{y}" r="{r}" fill="#ffe9a0"/><circle cx="{x+q*d+look*5:.1f}" cy="{y+1}" r="{r*.55:.1f}" fill="#20264a"/><circle cx="{x+q*d+look*5+3:.1f}" cy="{y-4}" r="{r*.2:.1f}" fill="#fff"/>' for q in (-1, 1))
def owl(t, turn=0.):
    c, d, l = '#8b6d5a', '#6a5042', '#d9c2a6'; e = lambda q: f'<circle cx="{q*27+turn*12:.0f}" cy="-150" r="25" fill="{l}"/>' + eye_(q * 27 + turn * 14, -150, 14, t, None, 0, turn * 3)
    return line('M-16 -4v12M16 -4v12', '#e0a63a', 12) + f'<path d="M-58 -20C-74 -90 -50 -130 0 -132S74 -90 58 -20C30 4 -30 4 -58 -20Z" fill="{c}"/><path d="M-34 -14C-44 -70 -26 -104 0 -104S44 -70 34 -14C14 0 -14 0 -34 -14Z" fill="{l}"/>' + line('M-16 -78q8 8 16 0M2 -78q8 8 16 0M-24 -56q8 8 16 0M-6 -56q8 8 16 0M12 -56q8 8 16 0M-14 -34q8 8 16 0M4 -34q8 8 16 0', d, 4) + f'<path d="M-60 -98C-84 -60 -76 -20 -52 -8C-46 -50 -46 -80 -60 -98ZM60 -98C84 -60 76 -20 52 -8C46 -50 46 -80 60 -98Z" fill="{d}"/><path d="M-60 -146C-62 -170 -60 -190 -56 -204C-40 -196 40 -196 56 -204C60 -190 62 -170 60 -146C54 -108 -54 -108 -60 -146Z" fill="{c}"/>{e(-1)}{e(1)}<path d="M{-9+turn*15:.0f} -138L{9+turn*15:.0f} -138L{turn*17:.0f} -120Z" fill="#e0a63a"/>'
def o_hello(t):
    a = t - at(1001, 0) + .3; x = 930 - 60 * a; return over(view('nightwood', .1 + .11 * a, .25 + .1 * a, 1.25), flies(t, 22) + line(f'M{x-300:.0f} 480C{x-100:.0f} 440 {x+140:.0f} 470 {x+700:.0f} 420', '#1a2c42', 34) + g(owl(t, mix(1, -1, ez(a, .7, 1.1))), x, 446, 1.25) + leaves_(x - 300, 480, 1.2, NF) + leaves_(x + 250, 450, 1.4, NF))
def o_eyes(t):
    a = t - at(1001, 1) + Z; b = ''; q = ez(a, 1.5, 1.8)
    for i, (x, y, s, w) in enumerate(((250, 330, .55, .9), (1050, 270, .5, 1.4), (640, 430, 1.1, .4))):
        if a > w: b += g(glint(t + i, 0, 0, look=1.2 * sin(a * 2 + i)), x, y, s * min(1, pop(a, w)))
    return over(view('deepnight', .5, .8, 1.06), BUSH(640, 610, 1.9, ('#0e1e30', '#14293c', '#1c3449')) + BUSH(230, 560, 1.2, ('#0e1e30', '#14293c', '#1c3449')) + b + flies(t, 8, .7))
def o_who(t):
    """A dark shape walks past: first only the pink nose lights up, then the long tail."""
    a = t - at(1001, 2) + Z; n = D_(1001, 2); x = 600 + 30 * a; s = 1.75; w = steps(x, s); tl = list(STAND['tail']); im = view('deepnight', .5, 1, 1.1); f1_, f2_ = ez(a, n * .5, n * .5 + .3), ez(a, n * .76, n * .76 + .4)
    b = flat(oposs(t, walk=w, tail=tl, wag=0, shut=1), '#0b1430') + g(glint(t, 64, -27, 0, 10).replace('opacity=".13"', 'opacity=".2"'), 108, -116, rot=4)
    hot = g(f'<circle cx="122" cy="-4" r="{34+4*sin(t*6):.0f}" fill="#ffb3c0" opacity=".28"/><path d="M111 -16C122 -19 133 -10 130 0C124 6 112 0 110 -8Z" fill="#ff8fa0"/>', 108, -116, rot=4, o=f1_) + (f'<g opacity="{f2_:.2f}">' + line('M' + 'L'.join(f1(p) for p in zip(tl[2::2], tl[3::2])), '#ffb3c0', 46).replace('/>', ' opacity=".25"/>') + tail_(tl, '#ffb7ab', '#e08f8a', '#0b1430') + '</g>')
    return big(over(im, g(b + hot, x, 640, s)), pop(t, at(1001, 2) + n * .9), 1050, 170, 150)
def o_reveal(t):
    a = t - at(1001, 3) + .15; s = mix(1.5, 1.62, ez(a, 0, 2.5)); im = over(view('nightwood', .5, .9, 1.1), f'<circle cx="640" cy="400" r="{420*ez(a,0,.5):.0f}" fill="{MOONC}" opacity=".12"/>' + flies(t) + shadow(640, 672, 190) + g(ositting(t, (30, 140 + 22 * sin(t * 9)), mouth=.7 * abs(sin(a * 7)) * (a < 1.3) + .3, ear=4 * sin(t * 6)), 640, 670, s))
    p = pop(t, at(1001, 3) + .3); return N(im, 'הָאוֹפּוֹסוּם!', 640, 92, int(88 * p)) if p > .05 else im
def o_cousin(t):
    a = t - at(1001, 4) + Z; h = ez(a, .3, .9); im = over(view('nightwood', .4, 1, 1.0), flies(t) + shadow(400, 668, 150) + g(ositting(t, (30, mix(38, 118 + 8 * sin(t * 7), h)), pouch=.4, inside=g(ofront(t + 1), 0, -92, .34)), 400, 666, 1.2) + shadow(880, 668, 170) + g(kang(t, 'stand', DOE, DOED, pouch=1, joey=1, arm2=(84, 128 + 14 * sin(t * 7)), arm=(80, 120)), 900, 664, 1.42, -1) + hearts(t, 640, 260, 3, .8)); return im
def o_clock(t): return s_clock(t - at(1002, 0) + .3)
def o_north(t):
    a = t - at(1002, 0) - D_(1002, 0) * .48; z = mix(1.05, 2.0, ez(a, .1, 1.7)); c = am(-100, 42); cx, cy = mix(640, c[0], ez(a, .1, 1.7)), mix(360, c[1] + 6, ez(a, .1, 1.7)); im = ocean(); over(im, acam(z, cx, cy, amer(t, 0, 'n') + g(old(t), *am(-101, 37), .2 * pop(t, at(1002, 0) + D_(1002, 0) * .8)))); x, y = at_cam(z, cx, cy, am(-98, 52)); label(im, 'צְפוֹן אָמֶרִיקָה', x, y, ez(a, .5, 1), 50); return stamp(im)
def o_small(t):
    a = t - at(1002, 1) + Z; x = 180 + 120 * a; x2 = 1240 - 90 * a; y3 = 300 + 8 * sin(t * 2); b = '<path d="M900 -20C880 200 900 420 876 640H1010C990 420 996 200 1010 -20Z" fill="#8a6a45"/>' + line('M930 80q12 90 0 190M968 300q-12 90 4 200', '#6b4f33', 9) + line('M940 330C820 300 700 330 610 306', '#8a6a45', 38) + leaves_(560, 300, 1.0, ('#5f9f52', '#79b562', '#4f8c48')) + leaves_(760, 330, .8, ('#5f9f52', '#79b562', '#4f8c48'))
    b += g(old(t, 'crouch', neck=10 * sin(t * 1.4)), 770, 304, .62, -1) + shadow(x, 650, 110) + g(old(t, walk=steps(x, .85)), x, 648, .85) + shadow(x2, 690, 90) + g(old(t + 2, walk=steps(-x2, .66)), x2, 688, .66, -1) + fern(1130, 740, 1.4) + fern(110, 730, 1.3); return over(view('oldwood', .5, 1, 1.02), b)
def o_ancestor(t):
    a = t - at(1002, 2) + Z; k = lambda i: pop(t, at(1002, 2) + D_(1002, 2) * (.35 + .17 * i)); up = [mix(-60, -96, k(i)) for i in range(3)]
    b = shadow(640, 672, 180) + g(ositting(t, (24, 24), pouch=.7, tone=BROWN_, inside=''.join(g(ofront(t + i * 1.3, tone=BROWN_), x, up[i], .3) for i, x in enumerate((-32, 32, 0))), turn=3 * sin(t * 1.5)), 640, 670, 1.6) + (hearts(t, 900, 330, 3, .8) if a > 1.3 else ''); return over(view('oldwood', .5, .9, 1.15), b)
def o_leave(t):
    a = t - at(1002, 3) + Z; b = shadow(170, 650, 90) + g(ositting(t, (30, 140 + 24 * sin(t * 9)), pouch=-1, tone=BROWN_, look=2), 170, 650, .62)
    for i, (x, y, s) in enumerate(((350, 636, .55), (640, 664, .66), (980, 690, .78))): X = x + 105 * a; b += shadow(X, y + 3, 120 * s) + g(old(t + i, walk=steps(X, s) + i), X, y, s)
    return over(view('oldwood', .2 + .1 * a, 1, 1.12), b)
def arrow_way(pts, u): return route(pts, u, lambda x, y: (x, y))
def o_down(t):
    a = t - at(1002, 4) + Z; u = ez(a, .1, 3.0); z = 1.0 + .25 * sin(pi * ez(a, 0, 3.4)); p = spline(DOWN, min(.999, u)); cy = mix(300, 410, u); s, q = arrow_way(DOWN, u); im = ocean(); b = amer(t, 0, 's' if u > .8 else '') + ISLES + s
    for i, v in enumerate((.12, .06, 0)):
        if u - v > 0 or i == 2: w = spline(DOWN, cl(u - v, 0, .999)); b += g(old(t + i, walk=t * 9 + i if u < .98 else None), w[0], w[1] + 6, .2)
    over(im, acam(z, 640, cy, b)); L_ = [at_cam(z, 640, cy, am(*c)) for c in ((-126, 46), (-88, -26))]
    label(im, 'צְפוֹן אָמֶרִיקָה', L_[0][0] - 130, L_[0][1], 1 - ez(u, .5, .8), 44); label(im, 'דְּרוֹם אָמֶרִיקָה', L_[1][0] - 130, L_[1][1], ez(u, .45, .8), 44); return stamp(im)
HERD = [(-104, 46), (-90, 40), (-116, 40), (-98, 34), (-82, 36), (-106, 55)]
def o_gone(t):
    a = t - at(1003, 0) + .4; z = 1.9; c = am(-98, 38); im = ocean(); b = amer(t, 0, '', ez(a, .8, 2.6))
    for i, p in enumerate(HERD):
        k = 1 - ez(a, .7 + .28 * i, 1.1 + .28 * i); x, y = am(*p); b += (g(old(t + i), x, y + 10, .2, o=max(.01, k)) if k > .02 else '') + (f'<g opacity="{.45*(1-k):.2f}">' + g(flat(old(0), '#b7a98c'), x, y + 10, .2) + '</g>' if k < .98 else '')
    over(im, acam(z, c[0], c[1], b)); label(im, 'צְפוֹן אָמֶרִיקָה', 250, 610, 1, 44); return stamp(big(im, pop(t, at(1003, 0) + D_(1003, 0) + .1), 640, 230, 170))
CROWD = [(-64, -8), (-54, -4), (-72, -2), (-58, -16), (-46, -8), (-66, -18), (-62, 4), (-52, -23), (-64, -30), (-42, -14)]
def o_grow(t):
    a = t - at(1003, 1) + Z; z = 1.75; c = am(-62, -13); im = ocean(); b = amer(t, 0, 's')
    for i, p in enumerate(CROWD):
        k = pop(a, .35 + .3 * i); x, y = am(*p); b += g(old(t + i * .7), x, y + 8 - 5 * abs(sin(t * 4 + i)), .185 * k, 1 if i % 2 else -1) if k > .03 else ''
    over(im, acam(z, c[0], c[1], b)); label(im, 'דְּרוֹם אָמֶרִיקָה', 330, 560, 1, 44); return stamp(im)
def o_austral(t):
    a = t - at(1003, 2) + Z; u = ez(a, .15, 2.7) * .985; im = ocean(); s, q = arrow_way(WAY, u) if u > 0 else ('', way(0)); b = s
    for i, v in enumerate((.1, 0)): w = way(max(0, u - v)); b += g(old(t + i, walk=t * 9 + i if u < .98 else None), w[0], w[1] + 14, .3)
    over(im, gmap(t, mix(1.0, 1.06, ez(a, 0, 3)), 640, 350, glow_='aus' if u > .8 else None) + b + '</g>'); label(im, 'דְּרוֹם אָמֶרִיקָה', 240, 160, 1, 40); label(im, 'אוֹסְטְרַלְיָה', 1040, 120, ez(a, .8, 1.4), 40); return stamp(im)
def o_kanga(t):
    """Something small walks behind a bush, and a kangaroo comes out."""
    a = t - at(1003, 3) + Z; im = view('outback', .5, 1, 1.05); x = 90 + 300 * a; b = ''; sh = 5 * sin(t * 26) * (.95 < a < 1.55)
    if a < 1.25: b += shadow(x, 650, 90) + g(old(t, walk=steps(x, .75)), x, 648, .75)
    u = max(0, a - 1.45) / .8; k = 470 + 340 * max(0, a - 1.45)
    if u: b += shadow(k, 656, 120) + g(kang(t, hop(u)), k, 652 - rise_(u, 170), 1.15)
    return over(im, b + BUSH(500 + sh, 690, 1.75, ('#8f8a3c', '#a9a24a', '#c4bb5e')))
def o_became(t):
    a = t - at(1003, 4) + Z; n = D_(1003, 4); k = ez(a, n * .5, n * .5 + 1.0); tn = tuple(hexmix(p, q, k) for p, q in zip(BROWN_, (GREY, GREYD, GREYL, FACE))) if k < 1 else None; x = mix(260, 640, ez(a, -.6, n * .5)); w = steps(x, 1.4) if a < n * .5 else None
    st = ''.join(g('<path d="M0 -26L6 -6L26 0L6 6L0 26L-6 6L-26 0L-6 -6Z" fill="#ffe27a"/>', 640 + 330 * cos(i * .9 + t), 480 + 190 * sin(i * .9 + t), sin(pi * k) * (.7 + .3 * sin(i * 2))) for i in range(7)) if 0 < k < 1 else ''
    im = over(view('jungle', .5, 1, 1.05), shadow(x, 664, 190) + g(oposs(t, blend('stand', 'alert', ez(a, n * .5 + .8, n * .5 + 1.2)), walk=w, tone=tn), x, 660, 1.4) + st + fern(1130, 720, 1.5)); p = pop(t, at(1003, 4) + n * .8); T(im, 'אוֹפּוֹסוּם', 640, 110, int(84 * p), 1, '#4a454f') if p > .05 else 0; return im

# ---- the bridge: two shores and the sea between them; days and nights fly by while the land rises
def rib(x): return 500 - 46 * sin(pi * cl((x - 250) / 780)) ** .8       # the height of the ground at x
def skyday(d):
    """d counts days. The sun and the moon cross the sky one after the other."""
    c = .5 + .5 * cos(2 * pi * (d - .25)); a, b = (hexmix(p, q, ez(c, .2, .8)) for p, q in (('#1b2658', '#6fc3ea'), ('#4a6a9c', '#fdf0d0'))); o = f'<defs><linearGradient id="k" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#k)"/>'
    u = (d % 1) * 2; return o + (g('<circle r="86" fill="#ffe9a3" opacity=".5"/><circle r="56" fill="#ffc93f"/>', 60 + 1160 * u, 400 - 300 * sin(pi * u)) if u < 1 else ''), c
def coast(t, r, green=1., day=.0):
    """r: how far the bridge has risen; green: how much grows on it."""
    d = 250 * (1 - r) ** 1.4; sky, c = skyday(day); dark = .4 * (1 - ez(c, .15, .7)); u = ((day + .5) % 1) * 2; sh = 3 * sin(t * 38) * (0 < r < 1); top = [(x, rib(x) + d + sh + (7 * sin(x * .05) * (1 - green * .7))) for x in range(236, 1050, 12)]
    land = lambda x0, x1: f'<path d="M{x0} 500C{mix(x0,x1,.3):.0f} 480 {mix(x0,x1,.7):.0f} 480 {x1} 502L{x1+(24 if x1<640 else 0)} 720H{x0-(24 if x0>640 else 0)}Z" fill="#6f5438"/><path d="M{x0} 500C{mix(x0,x1,.3):.0f} 480 {mix(x0,x1,.7):.0f} 480 {x1} 502V528C{mix(x0,x1,.7):.0f} 512 {mix(x0,x1,.3):.0f} 516 {x0} 530Z" fill="#6fb552"/>'
    b = sky + f'<path d="M0 420H{W}V{H}H0Z" fill="#3f97c0"/><path d="M0 420H{W}V442H0Z" fill="#6fbfdc"/>' + ''.join(line(f'M{x+18*sin(t+i):.0f} {y}h{70+i%3*30}', '#ffffff', 5).replace('/>', ' opacity=".35"/>') for i, (x, y) in enumerate(((380, 460), (700, 476), (520, 520), (840, 530), (420, 556))))
    b += f'<path d="{poly(top + [(1048, 740), (236, 740)])}" fill="{hexmix("#5f4a38", "#7a5c3e", r)}"/>'
    if r > 0: b += line('M' + 'L'.join(map(f1, top)), hexmix('#8a6a4a', '#6fb552', green), 26) + (''.join(line(f'M{x} {rib(x)+d+20:.0f}v{26+40*((t*1.4+i*.37)%1):.0f}', '#bfe9f7', 6).replace('/>', f' opacity="{(1-green)*(1-((t*1.4+i*.37)%1)):.2f}"/>') for i, x in enumerate(range(280, 1010, 46))) if green < 1 and r > .3 else '')
    b += land(-40, 250) + land(1034, 1330) + palm(70, 250, .8) + ntree(1210, 492, .74, '#4f9d5c', '#7b5129') + ntree(1110, 494, .5, '#63b06b', '#7b5129')
    for i, (x, k, f) in enumerate(((330, .55, 0), (450, .5, 1), (560, .42, 0), (700, .5, 1), (840, .45, 0), (930, .55, 1))):      # what sprouts on the new land
        q = pop(green * 2, .25 + .22 * i); b += (g(palm(0, -300, 1), x, rib(x) + 4, k * q) if f == 0 else fern(x, rib(x) + 6, .7 * q)) if q > .03 else ''
    night = (f'<rect width="{W}" height="{H}" fill="#101a46" opacity="{dark:.2f}"/>' if dark > .02 else '') + (g(f'<circle r="80" fill="{MOONC}" opacity=".15"/><circle r="46" fill="{MOONC}"/>', 60 + 1160 * u, 400 - 300 * sin(pi * u), 1, o=ez(u, .1, .18) * (1 - ez(u, .78, .86))) if .1 < u < .86 else '')
    return b, night
def shoresea(t, night): return sea(592, t, '#3f97c0', .9, 6, 170) + night
def onland(t, x, s=.62, p='stand', walk=True, f=1, **k): return shadow(x, rib(x) + 2, 105 * s) + g(oposs(t, p, walk=steps(x * f, s) if walk else None, **k), x, rib(x), s, f)
def o_sea(t):
    a = t - at(1004, 0) + .4; x = mix(20, 176, ez(a, 0, 1.3)); b, d = coast(t, 0, 0, .2 + .012 * a); q = ez(a, 1.7, 2.0) - ez(a, 2.5, 2.8)
    im = over(Image.new('RGB', (W, H)), b + onland(t, x, .66, 'stand' if a < 1.3 else blend('alert', 'sniff', q), a < 1.3, look=2) + shoresea(t, d) + ''.join(g(fish(t + i, c, e), 420 + i * 230 + 30 * sin(t + i), 640 + 22 * i % 40, .8, f) for i, (c, e, f) in enumerate((('#f28c3a', '#c9641b', 1), ('#f2c33a', '#c9961b', -1), ('#ef7d8d', '#c9546b', 1))))); return label(im, 'יָם', 640, 520, ez(a, .6, 1.0), 66)
def o_rise(t):
    a = t - at(1004, 1) + Z; n = at(1004, 2) - at(1004, 1); r = .12 * ez(a, .5, 1.2) + .88 * ez(a, 1.0, n - .2); day = .25 + 2.95 * ez(a, 0, n + .3); b, d = coast(t, r, 0, day); j = 3 * sin(t * 31) * sin(pi * r) if r < 1 else 0
    f_ = lambda i, x: g(fish(t * 2, ('#f28c3a', '#f2c33a', '#ef7d8d')[i], '#b95f2b'), x + (1 if i else -1) * 190 * max(0, a - 1 - .3 * i), 640 - 190 * max(0, sin(pi * cl((a - 1 - .3 * i) / .9))), .9, 1 if i else -1, rot=-40 * (1 if i else -1) * cos(pi * cl((a - 1 - .3 * i) / .9)))
    b += onland(t, 176, .66, blend('alert', 'stiff', .5 * (1 - ez(a, 1.8, 2.6))), False, wide=ez(a, .7, 1.0) * (1 - ez(a, 2.2, 2.8)), look=2.5) + shoresea(t, d) + bubbles(t * 1.6, 520, 640, 7, 90) + bubbles(t * 1.6 + 1, 780, 640, 7, 90) + ''.join(f_(i, x) for i, x in enumerate((520, 660, 800)) if a > 1 + .3 * i) + (splash(300, 600, t, .8) + splash(960, 600, t + .4, .8) if .1 < r < .97 else '')
    return over(Image.new('RGB', (W, H)), g(b, 0, j))
def o_bridge(t):
    a = t - at(1004, 2) + .1; b, d = coast(t, 1, ez(a, 0, 1.5), .2); jump = 60 * abs(sin(a * 6)) * (a < 1.6)
    b += shadow(176, 502, 60) + g(oposs(t, 'alert', mouth=.8, shut=1 if a < 1.6 else None), 176, rib(176) - jump, .66) + shoresea(t, d) + ''.join(g('<path d="M0 -26L6 -6L26 0L6 6L0 26L-6 6L-26 0L-6 -6Z" fill="#ffe27a"/>', 300 + i * 84, 380 - 40 * sin(i * 2), max(0, sin(pi * cl((a - .1 * i) / 1.1))) * .9) for i in range(9)); im = over(Image.new('RGB', (W, H)), b); p = pop(t, at(1004, 2) + .25); T(im, 'גֶּשֶׁר!', 860, 150, int(120 * p), 1, '#b8452a') if p > .05 else 0; return im
def o_cross(t):
    a = t - at(1004, 3) + Z; x = 190 + 250 * a; b, d = coast(t, 1, 1, .2 + .012 * a); z = mix(1.0, 1.55, ez(a, 0, 1.4)); return over(Image.new('RGB', (W, H)), f'<g transform="translate({-(z-1)*cl(x,0,900):.1f} {-(z-1)*470:.1f}) scale({z:.3f})">' + b + onland(t, x, .66, mouth=.3) + shoresea(t, d) + '</g>')
def o_home_map(t):
    a = t - at(1004, 3) - D_(1004, 3) * .5; m = at(1004, 4) - at(1004, 3) - D_(1004, 3) * .5; u = ez(a, .1, m - .35); z = mix(2.1, 1.75, u); p = spline(UP[3:], min(.999, u)); cx, cy = p[0] + 10, mix(p[1], am(-98, 34)[1], ez(u, .5, 1)); s, q = arrow_way(UP[3:], u) if u > 0 else ('', p); im = ocean()
    over(im, acam(z, cx, cy, amer(t, 1, 'b' if u < .6 else 'bn') + s + g(oposs(t, walk=t * 10 if u < .97 else None), p[0], p[1] + 6, .2, -1))); x, y = at_cam(z, cx, cy, am(-100, 50)); label(im, 'צְפוֹן אָמֶרִיקָה', x, y, ez(u, .55, .8), 48); return stamp(im)
def o_return(t):
    """Back in the first forest; for a moment the small ancestors can be seen there again."""
    a = t - at(1004, 4) + Z; x = mix(-170, 520, ez(a, -.3, 1.4)); w = steps(x, 1.2) if a < 1.35 else None; m = ez(a, 1.2, 1.8); gh = ''.join(g(flat(old(t + i, walk=t * 2 + i), '#cfe4ff'), X + 14 * a, y, s) for i, (X, y, s) in enumerate(((800, 610, .55), (960, 650, .7), (1130, 616, .5))))
    im = over(view('nightwood', .5, 1, 1.0), flies(t, 20) + f'<g opacity="{.5*m:.2f}">{gh}</g>' + shadow(x, 664, 165) + g(oposs(t, blend('stand', 'alert', m), walk=w, mouth=.5 * m), x, 660, 1.2) + (hearts(t, 700, 380, 3, .9) if a > 1.4 else '') + nfern(1160, 710, 1.3)); return im

# ---- the young
LEAF = '<path d="M-420 40C-300 -90 160 -130 430 -10C300 130 -200 170 -420 40Z" fill="#6fb552"/><path d="M-420 40C-200 10 160 0 430 -10M-220 22l60 -72M-60 10l60 -84M110 2l60 -76M-200 26l80 66M-40 14l84 70M130 4l70 60" stroke="#4f8f3f" stroke-width="8" fill="none" stroke-linecap="round"/>'
def o_bee(t):
    a = t - at(1005, 0) + .4; n = D_(1005, 0); k = ez(a, n * .5, n * .5 + .9); x, y = mix(1180, 830, k), mix(120, 392, k) + 8 * sin(t * 5); eq = pop(t, at(1005, 0) + n + .1)
    b = g(LEAF, 640, 470, 1.35, rot=1.2 * sin(t)) + shadow(450, 474, 120, .3) + g(newborn(t, .4), 450, 420, 1.55) + shadow(x, 478, 90 * k, .25) + g(bee(t), x, y, 2.15, -1); im = over(view('nightwood', .5, .55, 1.7), b)
    return N(im, '=', 648, 390, int(130 * eq)) if eq > .05 else im
OP = [(120, 660), (260, 610), (330, 520), (460, 470), (560, 390), (690, 330), (800, 280)]
def pocket_(x, y, s, jo=''):
    e = [(-262, -14), (-268, 60), (-244, 150), (-190, 222), (-110, 270), (0, 288), (110, 270), (190, 222), (244, 150), (268, 60), (262, -14)]; q = [(spl([p[0] for p in e], i / 44), spl([p[1] for p in e], i / 44)) for i in range(45)]
    return g(f'<path d="M-250 -6C-200 -76 200 -76 250 -8L226 60H-226Z" fill="#9c5a62"/>{jo}<path d="{poly(shaggy(q, [(0, 60)] * 45, 20) + [(150, 34), (0, 46), (-150, 34)])}" fill="#d3d1d9"/>' + line('M-262 -14C-150 52 150 54 262 -14', '#f1eff3', 24) + line('M-250 8C-150 66 150 68 250 8', '#b3b1bc', 6) + line(''.join(f'M{-210+i*36} {90+(i*61)%130-abs(i-6)*6}q8 18 2 40' for i in range(13)), '#b9b7c3', 7) + line(''.join(f'M{-190+i*36} {70+(i*47)%120-abs(i-5)*6}q8 18 2 36' for i in range(12)), '#ebe9ee', 6), x, y, s)
def o_crawl(t):
    a = t - at(1005, 1) + Z; m = D_(1005, 1) + 1.1; back = front = ''; S_ = 1 / 1.05
    for i in range(4):
        u = (a + .55 - i * .42) / m * 1.12
        if u <= 0: continue
        v = min(.999, u); x, y = spline(OP, v); x2, y2 = spline(OP, min(.999, v + .02)); r = math.degrees(math.atan2(y2 - y, x2 - x)) if v < .97 else 20; inn = ez(u, 1, 1.16); n = g(newborn(t + i * .3, 1), x + 60 * inn + 10 * i * inn, y + 130 * inn, .62, rot=r)
        if u >= 1: back += g(n, -930 * S_, -330 * S_, S_) if inn < 1 else ''
        else: front += n
    return over(view('gfur', .5, .5, 1.05), pocket_(930, 330, 1.05, back) + front)
def o_milk(t):
    a = t - at(1005, 2) + Z; k = ez(a, .5, 2.4); b = '<path d="M210 150C400 60 880 60 1070 150C1160 420 1000 680 640 690C280 680 120 420 210 150Z" fill="#8d8b97"/><path d="M252 180C430 96 850 96 1028 180C1100 420 950 640 640 648C330 640 180 420 252 180Z" fill="#b9727a"/><path d="M300 236C460 166 820 166 980 236C1030 420 890 596 640 602C390 596 250 420 300 236Z" fill="#cf8f92"/>'
    for i, (x, y) in enumerate(((420, 330), (640, 300), (860, 330), (520, 480), (760, 480))):      # pink at birth, then with a coat
        s = mix(.62, 1.0, k) * (1 + .02 * sin(t * 3 + i)); b += g(newborn(t + i, .1), x, y, s * 1.05, 1 if i % 2 else -1, o=1 - k) if k < .98 else ''; b += g(ocurl(t + i), x, y + 50, .66 * s, 1 if i % 2 else -1, o=cl(k * 1.4 - .3)) if k > .22 else ''
    return over(view('gfur', .5, .5, 1.05), b + hearts(t, 640, 190, 4, .8))
def o_tight(t):
    a = t - at(1006, 0) + .4; n = D_(1006, 0); H_ = [(-46, .35), (46, .55), (0, .8), (-24, 1.15), (26, 1.35)]; j = ''; wob = 4 * sin(t * 9) * ez(a, n * .5, n * .7)
    for i, (x, w) in enumerate(H_): k = pop(a, w); j += g(ofront(t + i * 1.4, wide=.5 * (a > n * .7) if i == 2 else 0), x + 2 * sin(t * 7 + i), mix(-40, (-100, -98, -106, -132, -134)[i], k), .32, rot=5 * sin(t * 6 + i)) if k > .05 else ''
    im = over(view('nightwood', .5, .95, 1.1), flies(t, 10) + shadow(640, 672, 220) + g(ositting(t, (26, 26), pouch=1.35, inside=j, wide=.6 * ez(a, n * .75, n * .85), look=0, turn=wob), 640, 670, 1.7, rot=wob * .4)); return im
def climbpath(i, u):
    """From the ground behind the mother, up the tail like a ramp, to a place on her back."""
    x, y = SLOT[i]; return spline([(-560, 0), (-400, -6), (-300, -34), (-200, -78), (-140, -126), ((-110 + x) / 2, -162), (x, y)], u)
def o_climb(t):
    a = t - at(1006, 1) + Z; m = at(1006, 2) - at(1006, 1) - .1; off = {}; late = ''; order = [0, 1, 4, 2, 5, 3, 6]
    for j, i in enumerate(order):
        u = (a - .1 - j * .32) / (m - 2.3)
        if u >= 1: continue
        off[i] = ''; 
        if u > 0: x, y = climbpath(i, u); x2, y2 = climbpath(i, min(.999, u + .03)); late += g(young(t + i, 'stand', walk=t * 16 + i), x, y - 8 * abs(sin(t * 12 + i)), .34, rot=math.degrees(math.atan2(y2 - y, x2 - x)) * .8)
    return over(view('nightwood', .5, 1, 1.02), flies(t, 12) + shadow(740, 664, 200) + g(family(t, 'stand', off=off, tail=[-142, -84, -196, -64, -250, -34, -310, -14, -370, -6], wag=.2, neck=-8, look=-2) + late, 740, 660, 1.5) + nfern(150, 716, 1.2))
def o_branch(t):
    a = t - at(1006, 2) + Z; n = D_(1006, 2); x = 470 + 62 * a; s = 1.35; w = steps(x, s); f = ez(a, n * .62, n * .62 + .35) - ez(a, n + .9, n + 2.0); off = {}
    if f > .02: off[3] = g(rider(t, 3, wide=ez(f, .3, .8)), mix(-82, -160, f), mix(-148, -44, f) + 5 * sin(t * 7) * f, .37, rot=-4 - 62 * f)      # one slips, holds on to the tail and climbs back
    b = line('M-40 560C300 520 900 580 1330 520', '#4b3a35', 62) + line('M-40 546C300 506 900 566 1330 506', '#6a5247', 14) + line('M930 552C1010 480 1080 440 1130 360', '#4b3a35', 30) + leaves_(1130, 350, 1.5, NF) + leaves_(180, 560, 1.2, NF) + leaves_(700, 580, 1.1, NF)
    y = 534 + 8 * sin(x / 160); return over(view('nightwood', .3 + .05 * a, .2, 1.3), flies(t, 18) + b + g(family(t, walk=w, off=off, look=-2 * (f > .3), neck=-6 * f), x, y, s) + (big_mark(x - 232, 206) if .5 < f and a < n + .9 else '') + leaves_(80, 30, 2.0, NF) + leaves_(1210, 60, 1.8, NF))

# ---- the show
def o_scare(t):
    a = t - at(1007, 0) + .4; n = D_(1007, 0); x = mix(60, 430, ez(a, -.5, 1.4)); w = steps(x, 1.25) if a < 1.35 else None; k = ez(a, 1.45, 1.6); fx = mix(1500, 1070, ez(a, .7, 1.7)); jump = 46 * max(0, sin(pi * cl((a - 1.45) / .35)))
    b = flies(t, 8) + BUSH(1160, 640, 1.5) + shadow(fx, 666, 170) + g(fox(t, walk=-steps(fx, 1.35) if a < 1.7 else None, brow=1 if a > 1.7 else 0), fx, 662, 1.35, -1) + shadow(x, 666, 165) + g(oposs(t, blend('stand', 'stiff', k), walk=w, wide=k, shut=0 if k > .1 else None, mouth=.35 * k), x + 2.5 * sin(t * 50) * k, 662 - jump, 1.25) + (big_mark(590, 250) if k > .5 else '')
    im = over(view('nightwood', .5, 1, 1.05), b); return im
def o_fall(t):
    a = t - at(1007, 1) + Z; n = D_(1007, 1); s0 = n * .3; k = cl((a - s0) / .42) ** 2; sway = 6 * sin(a * 9) * (a < s0); bump = 26 * sin(pi * cl((a - s0 - .42) / .25)); tw = 10 * max(0, sin(a * 14)) * (s0 + 1.3 < a < s0 + 1.75); tg = ez(a, s0 + .7, s0 + .9)
    q = blend('stiff', 'dead', k); q = {**q, 'fn': [v - (tw if i == 5 else 0) for i, v in enumerate(q['fn'])]}
    b = flies(t, 8) + shadow(470, 666, 200) + dust(470, 654, (a - s0 - .36) / .8, 1.6) + shadow(1070, 666, 150) + g(fox(t, brow=1.5, look=-1, mouth=.4 * ez(a, s0 + .4, s0 + .6)), 1070, 662, 1.25, -1) + g(oposs(t, q, wide=(1 - ez(a, s0, s0 + .3)), shut=1 if a > s0 + .3 else 0, mouth=.3 + .5 * k, tongue=tg), 470, 660 - bump, 1.45, rot=sway)
    im = over(view('nightwood', .5, 1, 1.05), b); return im
def deadone(t, x, y, s, shut=1., look=0., **k): return shadow(x, y + 5, 160 * s) + g(oposs(t, 'dead', shut=shut, mouth=.75, tongue=1, look=look, **k), x, y, s)
def o_sniffed(t):
    a = t - at(1007, 2) + Z; n = D_(1007, 2); s1 = n * .56; im = view('nightwood', .5, 1, 1.05)
    if a < s1:      # a long careful sniff, up and down along the opossum
        k = ez(a, 0, .4); fx = 1045 + 30 * sin(a * 2.6); b = deadone(t, 470, 660, 1.45) + shadow(fx, 666, 160) + g(fox(t, ('stand', 'sniff', k), look=.5), fx, 662 + 2 * sin(t * 22) * k, 1.4, -1) + ''.join(line(f'M{fx-250-i*18:.0f} {560-i*16-8*sin(t*9):.0f}q-10 -12 -2 -24', '#dfeaf2', 5).replace('/>', f' opacity="{max(0, sin(t*9+i)):.2f}"/>') for i in range(3))
    elif a < s1 + 1.75: c = a - s1; sh = ez(c, .35, .6) - ez(c, 1.3, 1.55); b = deadone(t, 380, 660, 1.35) + shadow(910, 666, 130) + g(foxfront(t, sh, look=1.5 if c < .3 else 0), 930, 664, 1.4, -1)
    else: c = a - s1 - 1.75; x = 1020 + 190 * c; b = deadone(t, 380, 660, 1.35) + shadow(x, 666, 160) + g(fox(t, walk=steps(x, 1.35), shut=1 if c < .5 else None), x, 662, 1.35)
    return over(im, flies(t, 8) + b)
def o_wait(t):
    """The moon moves on, a cricket sings; then one eye opens and looks around."""
    a = t - at(1007, 3) + Z; n = D_(1007, 3); z = ez(a, n * .3, n * .3 + .9); u = ez(a, 0, 2.6); o = ez(a, n + .45, n + .6); lk = 4 * sin((a - n - .6) * 3.4) * o; x, y, s = mix(560, 40, z), mix(660, 800, z), mix(1.3, 3.6, z)
    im = Image.blend(view('nightwood', .5, 1, 1.05), view('nightwood', .5, .8, 1.5), z) if 0 < z < 1 else view('nightwood', .5, 1 - .2 * z, 1.05 + .45 * z)
    b = flies(t, 14) + deadone(t, x, y, s, shut=1 - o, look=lk, ear=8 * sin(t * 12) * o); return over(im, b)
def hollow(x, y, s, lit=1.): return g('<path d="M-180 0C-146 -60 -144 -300 -150 -640H150C146 -300 150 -60 186 0Z" fill="#4b3a35"/>' + line('M-126 -70q10 -110 -2 -230M130 -90q-10 -120 2 -250M-60 -360q8 -80 -4 -170M70 -380q-10 -80 2 -150', '#382a28', 10) + f'<path d="M-104 0C-116 -150 -66 -232 4 -232C72 -232 116 -140 106 0Z" fill="{hexmix("#241a1c", "#7a5232", lit*.7)}"/>' + (f'<path d="M-78 0C-86 -120 -46 -192 4 -192C54 -192 86 -110 80 0Z" fill="#ffd98a" opacity="{.35*lit:.2f}"/>' if lit > .02 else ''), x, y, s)
def o_walkhome(t):
    a = t - at(1007, 4) + Z; up = cl(a / .55); shk = ez(a, .55, .65) - ez(a, 1.0, 1.1); x = 330 + 200 * max(0, a - 1.15); s = 1.3; w = steps(x, s) if a > 1.15 else None; q = blend('dead', 'stand', ez(up, 0, 1)); y = 662 - 24 * abs(sin(a * 6)) * (a > 1.15) * .35
    b = flies(t, 14) + hollow(1130, 668, 1.15) + shadow(x, 666, 165) + g(oposs(t, q if a < 1.15 else 'stand', walk=w, shut=0 if .3 < a < .55 else 1 if a > 1.15 and (a % 1.3) > .9 else None, mouth=.5 * (1 - up), tongue=1 - up, neck=-10 * (a > 1.15)), x + 7 * sin(t * 60) * shk, y, s) + (notes(t, x + 210, 420) if a > 1.3 else ''); return over(view('nightwood', .5, 1, 1.02), b)

# ---- teeth and tail
def o_teeth(t):
    a = t - at(1008, 0) + .4; n = D_(1008, 0); k = ez(a, .25, .6); c = int(50 * ez(a, .5, n + .3)); u = (t * .9) % 1; im = over(view('nightwood', .5, .6, 1.6), f'<circle cx="640" cy="350" r="330" fill="{MOONC}" opacity=".1"/>' + g(ofront(t, grin=.25 + .7 * k, shut=0, ear=6 * sin(t * 5)), 560, 350, 3.3, rot=3 * sin(t * 1.6)) + g('<path d="M0 -26L6 -6L26 0L6 6L0 26L-6 6L-26 0L-6 -6Z" fill="#fff"/>', 470 + 180 * u, 512, 1.2 * sin(pi * u))); return N(im, str(c), 1060, 330, 170 if a < n + .4 else int(170 * (1 + .12 * sin(pi * cl((a - n - .4) / .3)))), ez(a, .4, .6)) if c else im
def o_most(t):
    a = t - at(1008, 1) + Z; n = D_(1008, 1); cr = pop(t, at(1008, 1) + .5); m = ez(a, .9, 1.2); b = flies(t, 10) + shadow(250, 668, 120) + g(foxfront(t, 0, look=1.6, mouth=0), 250, 664, 1.18) + shadow(1030, 668, 150) + g(bearsit(t), 1030, 664, 1.12)
    b += shadow(640, 676, 150) + g(ositting(t, (62, 62), head=ofront(t, grin=1.1)), 640, 674, 1.45) + (g('<path d="M-58 0L-70 -58L-32 -28L0 -76L32 -28L70 -58L58 0Z" fill="#ffd23f" stroke="#d99a1c" stroke-width="6" stroke-linejoin="round"/><circle cy="-16" r="8" fill="#e8517a"/>', 640, 676 - 1.45 * 300, cr) if cr > .05 else '')
    return over(view('nightwood', .5, 1, 1.0), b)
def bearsit(t):
    c, d, l = '#8a5f42', '#6a452e', '#c99e74'; e = lambda q: f'<circle cx="{q*62}" cy="-262" r="26" fill="{c}"/><circle cx="{q*62}" cy="-262" r="13" fill="{l}"/>'
    return f'<path d="M-104 0C-128 -90 -90 -170 0 -172S128 -90 104 0Z" fill="{c}"/><path d="M-62 -6C-76 -80 -48 -136 0 -138S76 -80 62 -6Z" fill="{l}" opacity=".6"/><ellipse cx="-84" cy="-14" rx="44" ry="24" fill="{d}"/><ellipse cx="84" cy="-14" rx="44" ry="24" fill="{d}"/>' + limb([(-82, -132), (-108, -80), (-74, -52)], [48, 40, 34], d) + limb([(82, -132), (108, -80), (74, -52)], [48, 40, 34], d) + g(e(-1) + e(1) + f'<ellipse cy="-206" rx="86" ry="72" fill="{c}"/><ellipse cy="-184" rx="40" ry="30" fill="{l}"/><ellipse cy="-198" rx="16" ry="11" fill="#33241c"/>' + line('M0 -188v10M-14 -176q14 12 28 0', '#5a3a26', 4) + eye_(-34, -220, 9, t + 1, None, .0, -3) + eye_(34, -220, 9, t + 1, None, .0, -3), 0, 2 * sin(t * 2), rot=-4)
FRUIT = lambda x, y, s=1.: g('<circle r="24" fill="#f28c3a"/><path d="M-13 -19L0 -10L13 -19L6 -27H-6Z" fill="#5f9a52"/><circle cx="-8" cy="-4" r="5" fill="#ffc48a"/>', x, y, s)
def o_climbtail(t):
    """Up the trunk; then the tail holds the branch while a paw reaches for the fruit."""
    a = t - at(1008, 2) + Z; n = D_(1008, 2); k = ez(a, 0, n * .5); r = ez(a, n * .55, n * .55 + .9); got = a > n * .55 + 1.0; y = mix(760, 420, k); b = '<path d="M330 -20C356 240 344 480 300 740H470C446 480 440 240 456 -20Z" fill="#4b3a35"/>' + line('M370 60q14 120 -4 240M420 260q-10 120 6 260', '#382a28', 10) + (BR_ := line('M400 342C600 304 900 344 1190 290', '#4b3a35', 46) + line('M400 330C600 292 900 332 1190 278', '#6a5247', 11))
    f = ez(a, n * .5, n * .5 + .25)
    if f < 1: b += g(oposs(t, 'climb', walk=t * 9, tail=[-140, -60, -190, -66, -230, -96, -280, -106, -320, -84]), 453, y + 40, 1.0, -1, 1 - f, rot=84)
    if f:
        q = blend('stand', pose(b=([-128, -92, -40, 20, 66, 94], [-84, -92, -98, -92, -86, -82], [26, 48, 60, 54, 42, 32]), head=[108, -84, 16], fn=[60, -66, 104, -40, 150, 2]), r); curl_ = [(-142, -84), (-190, -70), (-214, -20), (-196, 34), (-150, 40), (-134, 6), (-158, -30), (-206, -28), (-228, 14)]; X = 700; Y = 302
        b += g(oposs(t, q, tail=[v for p in curl_ for v in p], wag=0, mouth=.6 * r * (not got), look=1.5, shut=1 if got and (a % 1.4) > .6 else None), X, Y + 6, 1.15, o=f)
        ring_ = [(x * 1.15 + X, y_ * 1.15 + Y + 6) for x, y_ in curl_]; b += f'<clipPath id="r"><path d="M{ring_[3][0]+26:.0f} 0h70v{H}h-70Z"/></clipPath><g clip-path="url(#r)">{BR_}</g>' + glow(ring_[3][0] + 26, ring_[3][1] - 30, 92, 74, ez(a, n * .55, n * .55 + .3) * (.7 + .3 * sin(t * 6)))
    fx, fy = (700 + 1.15 * 158, 308 + 1.15 * 10) if got else (885, 352 + 3 * sin(t * 2)); b += (line(f'M886 308V{fy-24:.0f}', '#5f9a52', 5) if not got else '') + FRUIT(fx, fy, 1.05) + leaves_(1150, 280, 1.4, NF) + FRUIT(1080, 360) + line('M1080 304V336', '#5f9a52', 5) + leaves_(330, 20, 1.8, NF)
    return over(view('nightwood', .4, .15, 1.2), flies(t, 14) + b)
def o_dawn(t):
    a = t - at(1009, 0) + .4; x = 180 + 165 * a; y = 662; yw = sin(pi * cl((a - 1.2) / 1.2)); im = view('dawnwood', .5, mix(.72, 1, ez(a, 0, 2.4)), 1.12); b = hollow(1100, 668, 1.2, .5) + shadow(x, 666, 150); return over(im, b + g(oposs(t, walk=steps(x, 1.2), mouth=yw, shut=1 if yw > .25 else .45, neck=-14 * yw), x, y, 1.2))
def den():
    return f'<rect width="{W}" height="{H}" fill="#4b3a35"/>' + line(''.join(f'M{60+i*150} {-20+(i*83)%60}q30 180 -10 {340+(i*57)%120}' for i in range(9)), '#382a28', 16) + '<path d="M120 720C60 300 300 60 640 60S1220 300 1160 720Z" fill="#7a5a42"/><path d="M170 720C120 330 330 110 640 110S1160 330 1110 720Z" fill="#5f4433"/>' + '<ellipse cx="640" cy="690" rx="560" ry="70" fill="#c79a52"/>' + line(''.join(f'M{230+i*41} {650+(i*37)%50}l{36-(i*29)%60} {-14+(i*17)%22}' for i in range(21)), '#e2bd72', 7)
def o_sleep(t):
    a = t - at(1009, 1) + Z; z = 1 + .03 * a; b = den() + g(ocurl(t), 640, 650, 2.0) + g(ocurl(t + 1), 300, 690, .72) + g(ocurl(t + 2), 1000, 694, .72, -1); return over(Image.new('RGB', (W, H)), f'<g transform="translate({640*(1-z):.1f} {500*(1-z):.1f}) scale({z:.3f})">{b}{zz(t, 840, 330)}</g>')
def o_bye(t):
    """Everyone sleeps; one of the young waves to us, yawns and drops off."""
    a = t - at(1009, 2) + Z; n = END - at(1009, 2); sl = ez(a, n - 1.7, n - 1.2); up = 1 - sl; b = den() + g(ocurl(t), 560, 650, 1.9) + g(ocurl(t + 1), 250, 690, .7) + g(ositting(t, (30, mix(30, 142 + 24 * sin(t * 9), up)), pouch=-1, shut=1 if sl > .5 or .9 < a % 2.2 < 1.05 else 0, mouth=.7 * max(0, sin(a * 5)) * (a < 1.6) + sin(pi * cl((a - n + 2.4) / .9)), lean=14 * sl, hs=1.12), 940, 660, .82, rot=5 * sl) + zz(t, 760, 340)
    im = over(Image.new('RGB', (W, H)), b); return N(im, 'לְהִתְרָאוֹת!', 640, 84, 84, ez(a, .1, .7))
c0 = lambda k, i, q: at(k, i) + D_(k, i) * q
SHOTS = [(0, o_title), (at(1001, 0) - .3, o_hello), (at(1001, 1) - Z, o_eyes), (at(1001, 2) - Z, o_who), (at(1001, 3) - .15, o_reveal), (at(1001, 4) - Z, o_cousin), (at(1002, 0) - .3, o_clock), (c0(1002, 0, .48), o_north), (at(1002, 1) - Z, o_small), (at(1002, 2) - Z, o_ancestor), (at(1002, 3) - Z, o_leave), (at(1002, 4) - Z, o_down), (at(1003, 0) - .4, o_gone), (at(1003, 1) - Z, o_grow), (at(1003, 2) - Z, o_austral), (at(1003, 3) - Z, o_kanga), (at(1003, 4) - Z, o_became),
         (at(1004, 0) - .4, o_sea), (at(1004, 1) - Z, o_rise), (at(1004, 2) - .1, o_bridge), (at(1004, 3) - Z, o_cross), (c0(1004, 3, .5), o_home_map), (at(1004, 4) - Z, o_return), (at(1005, 0) - .4, o_bee), (at(1005, 1) - Z, o_crawl), (at(1005, 2) - Z, o_milk), (at(1006, 0) - .4, o_tight), (at(1006, 1) - Z, o_climb), (at(1006, 2) - Z, o_branch),
         (at(1007, 0) - .4, o_scare), (at(1007, 1) - Z, o_fall), (at(1007, 2) - Z, o_sniffed), (at(1007, 3) - Z, o_wait), (at(1007, 4) - Z, o_walkhome), (at(1008, 0) - .4, o_teeth), (at(1008, 1) - Z, o_most), (at(1008, 2) - Z, o_climbtail), (at(1009, 0) - .4, o_dawn), (at(1009, 1) - Z, o_sleep), (at(1009, 2) - Z, o_bye)]
# ---- pictures for the page. js/lamp.js places the game's pictures on a board of 1000 x 1300.
TWIG = ('#2f6f5a', '#3f8a6a', '#57a37b')
HIDE = {     # what stands in front of a hidden young one, each in a box of 240 x 240; the young one looks out over y = 120
 'leaves': ''.join(g(f'<path d="M0 0C24 -34 70 -34 96 0C70 28 24 28 0 0Z" fill="{TWIG[i%3]}"/>' + line('M10 0H78', '#24584a', 3), x, y, 1, rot=r_) for i, (x, y, r_) in enumerate(((120, 168, -158), (120, 168, -22), (112, 178, 170), (128, 178, 10), (118, 184, 128), (124, 184, 52), (120, 186, 90)))),
 'nest': '<path d="M22 134C40 118 200 118 218 134C214 196 172 214 120 214S26 196 22 134Z" fill="#8a6442"/>' + line(''.join(f'M{26+i*14} {142+(i*23)%44}l{30-(i*17)%52} {14-(i*11)%22}' for i in range(13)), '#b48a5c', 6) + line(''.join(f'M{34+i*15} {150+(i*31)%46}l{24-(i*13)%44} {-12+(i*7)%20}' for i in range(12)), '#66472e', 5),
 'hollow': '<path d="M30 136C60 166 180 166 210 136C216 190 190 226 120 228S24 190 30 136Z" fill="#5a4540"/>' + line('M34 138C62 166 178 166 206 138', '#7d6157', 11) + line('M70 186q4 18 0 30M120 190v28M168 184q-4 18 2 30', '#43322f', 7),
 'bush': g(BUSH(0, 0, .82, TWIG), 120, 226),
 'fern': g(fernc(0, 0, 1.0, *TWIG) + fernc(-34, 4, .8, *TWIG) + fernc(36, 4, .8, *TWIG), 120, 222),
 'rock': '<path d="M14 224C10 166 46 122 98 128C128 108 188 120 206 162C226 178 230 204 226 224Z" fill="#6f7d92"/><path d="M34 200C36 164 62 142 96 146" stroke="#97a4b6" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M130 224C120 190 150 160 206 166C224 182 230 204 226 224Z" fill="#59677c"/>',
 'mushroom': '<path d="M92 226C102 196 100 176 98 158H144C140 180 140 200 150 226Z" fill="#e9dfd2"/><path d="M18 170C16 108 224 108 222 170C180 186 60 186 18 170Z" fill="#cf5a55"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{a*.7:.0f}" fill="#f7ece2"/>' for x, y, a in ((66, 150, 14), (112, 138, 12), (160, 152, 15), (196, 162, 8), (36, 164, 7))),
 'log': '<path d="M16 138H196C228 138 228 226 196 226H16Z" fill="#6b4f41"/><ellipse cx="198" cy="182" rx="26" ry="44" fill="#c7a27a"/><ellipse cx="198" cy="182" rx="16" ry="28" fill="none" stroke="#9a7650" stroke-width="5"/><ellipse cx="198" cy="182" rx="5" ry="10" fill="#9a7650"/>' + line('M36 164h70M126 172h34M28 194h44M92 200h66', '#523a30', 7) + '<path d="M10 146C30 122 66 126 84 142C76 152 30 156 10 146Z" fill="#4f9a6a"/>',
 'flowers': line(''.join(f'M{x} 226Q{x+(x-120)*.1:.0f} 196 {x+(x-120)*.2:.0f} {y+8}' for x, y in ((36, 168), (78, 146), (120, 160), (162, 144), (204, 166))), '#3f8a6a', 9) + '<path d="M10 226C20 176 40 196 56 210C64 176 90 178 100 208C112 178 140 178 148 208C160 178 184 178 192 208C206 190 226 186 232 226Z" fill="#2f6f5a"/>' + ''.join(g(''.join(f'<circle cx="{17*cos(k*1.257):.1f}" cy="{17*sin(k*1.257):.1f}" r="13" fill="{c}"/>' for k in range(5)) + '<circle r="10" fill="#ffd95a"/>', x + (x - 120) * .2, y) for x, y, c in ((36, 168, '#c79be6'), (78, 146, '#f29cb7'), (120, 160, '#eef0ff'), (162, 144, '#c79be6'), (204, 166, '#f29cb7')))}
GUEST = {     # who may sit in an empty place, each in a box of 160 x 160
 'frog': '<ellipse cx="80" cy="112" rx="52" ry="38" fill="#69b35a"/><circle cx="52" cy="66" r="22" fill="#69b35a"/><circle cx="108" cy="66" r="22" fill="#69b35a"/>' + eye_(52, 64, 12, 1, 0) + eye_(108, 64, 12, 1, 0) + line('M48 108Q80 132 112 108', '#3f7a38', 6) + '<circle cx="42" cy="104" r="8" fill="#f2a0a4" opacity=".6"/><circle cx="118" cy="104" r="8" fill="#f2a0a4" opacity=".6"/>',
 'snail': '<path d="M20 138C24 112 60 122 96 122C110 112 108 92 118 84C136 80 146 96 142 110C138 130 120 140 96 140Z" fill="#d9b48a"/><circle cx="70" cy="86" r="42" fill="#c9764f"/>' + line('M70 86c0 -10 16 -8 14 6c-4 18 -34 14 -32 -10c4 -28 50 -28 52 6', '#8f4a30', 6) + line('M122 86L116 58M134 86L142 60', '#d9b48a', 6) + eye_(116, 56, 7, 1, 0) + eye_(143, 58, 7, 1, 0) + line('M122 112q8 6 14 -2', '#8f6a48', 4),
 'ladybug': '<circle cx="80" cy="60" r="26" fill="#33262b"/>' + line('M70 38L58 22M90 38L102 22', '#33262b', 6) + '<ellipse cx="80" cy="102" rx="50" ry="44" fill="#d9463e"/>' + line('M80 60V144', '#33262b', 6) + ''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="#33262b"/>' for x, y in ((56, 88), (104, 88), (52, 116), (108, 116), (68, 134), (92, 134))) + '<circle cx="69" cy="58" r="8" fill="#fff"/><circle cx="91" cy="58" r="8" fill="#fff"/><circle cx="70" cy="59" r="4" fill="#111"/><circle cx="90" cy="59" r="4" fill="#111"/>',
 'moth': '<path d="M80 84C50 30 6 40 14 76C20 104 56 106 80 94C104 106 140 104 146 76C154 40 110 30 80 84Z" fill="#c9b8dc"/><path d="M80 92C56 96 34 116 48 134C62 146 78 122 80 100C82 122 98 146 112 134C126 116 104 96 80 92Z" fill="#a994c4"/><circle cx="42" cy="70" r="9" fill="#fff3c4"/><circle cx="118" cy="70" r="9" fill="#fff3c4"/><ellipse cx="80" cy="96" rx="9" ry="28" fill="#6b5a80"/>' + line('M76 68Q66 48 54 46M84 68Q94 48 106 46', '#6b5a80', 5) + '<circle cx="75" cy="78" r="4" fill="#fff"/><circle cx="85" cy="78" r="4" fill="#fff"/>',
 'cricket': line('M58 110L34 66L22 134M74 114L60 142M96 114L104 142', '#4f8a3f', 8) + '<path d="M26 112C40 84 96 82 122 92C142 98 142 122 122 124C90 130 48 126 26 112Z" fill="#7cbf5a"/><path d="M34 110C56 90 90 92 104 104C86 112 58 114 34 110Z" fill="#5f9f45"/>' + line('M126 92Q134 62 114 46M132 94Q150 70 144 50', '#4f8a3f', 4.5) + eye_(124, 104, 7, 1, 0) + line('M126 118q6 2 10 -4', '#3f7032', 4)}
TORCH = '<path d="M38 58H82L76 96H44Z" fill="#d2452f"/><path d="M26 24C26 14 94 14 94 24L84 60H36Z" fill="#ffc93f"/><ellipse cx="60" cy="23" rx="34" ry="10" fill="#fff8d6"/><path d="M44 94H76V176C76 192 44 192 44 176Z" fill="#d2452f"/><path d="M44 94H54V186C46 184 44 180 44 176Z" fill="#ef7a5f"/><rect x="54" y="112" width="13" height="26" rx="6" fill="#fff3d6"/>'
def woods():
    """The scene of the game, 1000 x 1300: branches and hollow trees above, ferns and stones below."""
    bark = lambda x0, x1, f: f'<path d="M{x0} 0C{x0+16} 260 {x0+10} 520 {x0-30} 760H{x1+34}C{x1-8} 520 {x1-14} 260 {x1} 0Z" fill="#5a4540"/>' + line(f'M{x0+34} 40q12 90 0 180M{x1-34} 70q-12 100 2 190M{x0+30} 520q12 80 -6 180M{x1-36} 500q-8 90 10 210', '#43322f', 8) + f'<ellipse cx="{f}" cy="372" rx="84" ry="86" fill="#1c1420"/>'
    return '<defs><linearGradient id="n" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#1a2558"/><stop offset="1" stop-color="#4f86a0"/></linearGradient></defs><rect width="1000" height="1300" fill="url(#n)"/>' + ''.join(f'<circle cx="{(i*397)%1000}" cy="{(i*251)%500}" r="{2+i%3}" fill="#fff" opacity="{.4+.15*(i%4)}"/>' for i in range(36)) + moon(620, 330, 46) + ''.join(ntree(x, 640, s, '#335c7c', '#2a4b68') for x, s in ((300, 1.15), (690, 1.05), (480, .8))) + '<path d="M0 560C260 520 600 590 1000 540V1300H0Z" fill="#2f6b68"/>' + line('M160 250C250 262 330 236 420 214M850 236C760 262 640 262 440 244', '#5a4540', 34) + line('M160 240C250 252 330 226 420 204M850 226C760 252 640 252 440 234', '#7d6157', 8) + bark(36, 214, 125) + bark(782, 960, 872) + '<path d="M478 640C484 560 482 520 480 470H506C504 520 504 560 512 640Z" fill="#5a4540"/><path d="M0 700C300 660 640 740 1000 690V1300H0Z" fill="#285f5e"/>' + nfern(420, 720, .8) + nfern(690, 740, .7) + '<path d="M0 900C300 860 640 940 1000 890V1300H0Z" fill="#225355"/>' + shroom(330, 930, .9, '#c98a4a') + nfern(650, 940, .8) + '<path d="M0 1060C300 1030 640 1080 1000 1040V1300H0Z" fill="#1d484c"/>'
def art():
    A = HERE + '/../../assets/'; t = 1.0; hid = lambda b: alone(240, 240, b); M = 1.15
    mum_ = lambda **k: alone(1000, 300, g(f'<ellipse cx="0" cy="4" rx="400" ry="30" fill="#cfe6c4" opacity=".28"/>' + oposs(t, 'stand', **k), 480, 262, M))
    P = {'opossum': doc(1200, 800, 'nightwood', shadow(640, 742, 250) + g(family(1.3, walk=.6, once=True), 640, 736, 2.0), 150),
         'opossum-forest': alone(1000, 1300, woods()), 'opossum-mother': mum_(shut=0), 'opossum-mother-glad': mum_(shut=1, mouth=.6),
         'opossum-baby': hid(g(ofront(t, shut=0), 120, 104, .78)), 'opossum-rider': alone(240, 120, g(young(t, 'ride', shut=0, hairs=30, seg=26), 106, 114, .54)), 'opossum-torch': alone(120, 200, TORCH),
         **{f'opossum-hide-{n}': hid(b) for n, b in HIDE.items()}, **{f'opossum-guest-{n}': alone(160, 160, b) for n, b in GUEST.items()},
         'fact-opossum-kangaroo': doc(800, 600, 'nightwood', shadow(210, 566, 130) + g(ositting(t, (30, 118), pouch=.6, inside=g(ofront(t + 1), 0, -92, .36)), 220, 562, 1.12) + shadow(560, 566, 170) + g(kang(t, 'stand', DOE, DOED, pouch=1, joey=1, arm2=(84, 132), arm=(80, 120)), 560, 562, 1.28, -1) + g(heart(), 372, 190, 1.0), 260),
         'fact-opossum-bridge': alone(800, 600, f'<rect width="800" height="600" fill="{SEA_C}"/><g transform="translate({400-am(-80,12)[0]*2.2:.0f} {330-am(-80,12)[1]*2.2:.0f}) scale(2.2)">' + amer(t, 1, 'b', step=5.) + arrow_way(UP[2:], .8)[0] + g(oposs(t, walk=1.), am(-81.5, 9)[0], am(-81.5, 9)[1] - 1, .3, -1) + '</g><text x="640" y="566" text-anchor="middle" direction="rtl" font-family="Arial, sans-serif" font-weight="bold" font-size="30" fill="#6d4527" stroke="#fff8ea" stroke-width="6" paint-order="stroke" stroke-linejoin="round">מַפָּה לְהַמְחָשָׁה</text>'),
         'fact-opossum-bee': alone(800, 600, '<rect width="800" height="600" fill="#cfe9f0"/>' + g(LEAF, 400, 380, .94) + shadow(230, 372, 120, .25) + g(newborn(t, .4), 236, 318, 1.45) + g(bee(t), 580, 300, 2.0, -1)),
         'fact-opossum-back': doc(800, 600, 'nightwood', line('M-40 480C200 450 560 500 840 450', '#4b3a35', 56) + line('M-40 467C200 437 560 487 840 437', '#6a5247', 12) + g(family(1.3, walk=.6, once=True), 400, 452, 1.22) + leaves_(90, 500, 1.2, NF) + leaves_(740, 480, 1.2, NF), 230),
         'fact-opossum-play': doc(800, 600, 'nightwood', shadow(290, 556, 190) + g(oposs(t, 'dead', shut=1, mouth=.75, tongue=1), 250, 552, 1.08) + shadow(652, 556, 110) + g(foxfront(t, .0, look=1.6), 652, 552, 1.2, -1), 260),
         'fact-opossum-teeth': doc(800, 600, 'nightwood', g(ofront(t, grin=.95, shut=0), 400, 300, 2.7), 200)}
    whole = lambda s: re.sub(r' d="[^"]*"', lambda m: re.sub(r'-?\d+\.\d+', lambda v: f' {float(v[0]):.0f}', m[0]), s)      # the crowded pictures do without fractions
    P = {n: (whole(s) if len(s) > 40000 else s).replace('<svg ', '<svg xmlns:xlink="http://www.w3.org/1999/xlink" ' if 'xlink' in s else '<svg ') for n, s in P.items()}
    for n, s in P.items(): open(A + n + '.svg', 'w').write(s)
    c = 6; sh = Image.new('RGB', (c * 320, -(-len(P) // c) * 260), '#6f94a8')
    for i, (n, s) in enumerate(P.items()):
        w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); W_ = min(312, 252 * w // h); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W_, output_height=W_ * h // w))).convert('RGBA'); sh.paste(im, (i % c * 320, i // c * 260), im); print(n, len(s) // 1024, 'KB')
    sh.save('out/opossum-art.png')
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__':
    if sys.argv[1] == 'art': art()
    else: world(); lands(); americas(); film.main(still, raw, END, 'opossum')
