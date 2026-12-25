"""The jaguar film and the page's pictures. Run inside video-work/: python3.11 ../tools/film/jaguar.py sheet 2,10,30 | render | art
All drawings are original; the maps use Natural Earth land outlines (public domain)."""
from kangaroo import *
from jaguar_timeline import D as DUR, at, END, LONG, PAUSE
D_ = lambda k, i: DUR[str(k)][i]
# ---- the jaguar. Coat: back, shade, belly, inside of a rosette, spots, nose, eyes.
coat = lambda *v, K='jag': dict(zip('cdliSne', v), K=K)
GOLD = coat('#eba943', '#cb8729', '#fff4df', '#c87f27', '#3b2413', '#d8776b', '#ffe06a')
MUM = coat('#f0b65a', '#d0923a', '#fff6e6', '#cf8c35', '#452a17', '#dd8478', '#ffe06a')
CUB = coat('#f4c172', '#d9a14d', '#fff8ea', '#d79a48', '#55351e', '#e08f83', '#ffe68a')
SHADE, SUNNY = coat('#2b2836', '#201d29', '#363243', '#282532', '#24212d', '#5d5468', '#f6d44e'), coat('#6b5a5c', '#4d4045', '#80706e', '#544548', '#1f1920', '#86707a', '#ffdf5e')
def tint(a, b, x): return {k: v if k == 'K' else hexmix(v, b[k] if isinstance(b, dict) else b, x) for k, v in a.items()}
black = lambda x: tint(SHADE, SUNNY, x)
TIGER = coat('#ee9038', '#c96f24', '#fff6e6', '#ee9038', '#33251f', '#d8776b', '#ffe06a', K='tiger')
LION = coat('#e6b566', '#c7924a', '#fbeccb', '#e6b566', '#6a4324', '#8a4a3a', '#ffd35a', K='lion')
PUSS = coat('#9aa4b2', '#7b8696', '#f3f6f8', '#8b96a5', '#4a5360', '#e59a9a', '#b9e07a', K='cat')
OLDCAT = coat('#d9b98e', '#b3946b', '#f4ead8', '#bd9c70', '#7a5c40', '#b97a6c', '#ffe06a')     # the big cat of long ago
rnd_ = lambda i: sin(i * 12.9898 + 4.1) * 43758.5453 % 1
def ros(x, y, r, k, m, dots=0):
    """A broken ring with a dot or two inside, which a leopard does not have. k picks its shape."""
    n = 4 + k % 2; a0 = k * 1.7; o = ''; w = r * .42
    for i in range(n):
        a, b, q = a0 + i * 2 * pi / n, pi / n * (.5 + .1 * ((k * 3 + i * 5) % 4)), r * (.92 + .07 * ((k + i * 2) % 3)); o += f'M{x+q*cos(a-b):.1f} {y+q*sin(a-b):.1f}A{q:.1f} {q:.1f} 0 0 1 {x+q*cos(a+b):.1f} {y+q*sin(a+b):.1f}'
    n = dots or 1 + (k * 7 % 5 > 2); d = ''.join(f'M{x+r*.3*(n>1)*cos(a0+i*2*pi/n):.1f} {y+r*.3*(n>1)*sin(a0+i*2*pi/n):.1f}h.1' for i in range(n))
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*.95:.1f}" fill="{m["i"]}"/><path d="{o}" stroke="{m["S"]}" stroke-width="{w:.1f}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{m["S"]}" stroke-width="{r*(.4 if n==1 else .33):.1f}" stroke-linecap="round"/>'
def spots(P, m, w=8):
    if m['K'] == 'lion': return ''
    if m['K'] in ('tiger', 'cat'): return f'<path d="{"".join(f"M{x-9:.1f} {y-1:.1f}q9 5 17 -1" for x, y in P)}" stroke="{m["S"]}" stroke-width="{w*(.8 if m["K"]=="tiger" else .55):.1f}" fill="none" stroke-linecap="round"/>'
    return f'<path d="{"".join(f"M{x:.1f} {y:.1f}l{(i%3-1)*3} {2+i%2*2}" for i, (x, y) in enumerate(P))}" stroke="{m["S"]}" stroke-width="{w}" stroke-linecap="round"/>'
def face(t, m, h=0., mouth=0., shut=None, wink=0., wide=0., look=0., up=0., ear=0.):
    """The big round head, about 135 wide, 0,0 is its middle. h turns it: 0 looks at us, 1 to the right. ear moves the ears back."""
    c, d, l, S = m['c'], m['d'], m['l'], m['S']; q = h * 30; bl = (t % 3.9) < .13 if shut is None else shut; e = 5 * sin(t * 1.9) * ((t % 6) < 1) + 22 * ear; o = 26 * mouth
    er = lambda s, r: g(f'<circle r="22" fill="{d}"/><circle r="22" cy="2" fill="{c}"/><circle cy="4" r="13.5" fill="{hexmix(S, "#d98f7c", .35)}"/><path d="M-9 12Q-4 -2 3 12M0 13Q6 1 11 13" stroke="{l}" stroke-width="4" fill="none" stroke-linecap="round"/>', s * 47 - h * (12 if s > 0 else 2), -47 + 5 * ear, rot=s * (18 + r))
    if m['K'] == 'cat': er = lambda s, r: g(f'<path d="M-25 20C-24 -8 -10 -34 2 -46C16 -34 24 -8 25 20Z" fill="{c}"/><path d="M-13 14C-12 -4 -6 -20 2 -28C10 -20 13 -4 14 14Z" fill="{m["n"]}" opacity=".7"/>', s * 40 - h * 6, -46 + 7 * ear, rot=s * (14 + r))
    def eye(s):
        x, y, k = q * .8 + s * 28, -11 - up * 3, 1 - .28 * h * (s > 0) ; r = 11.5 * (1 + .18 * wide)
        if bl or wink > .5 and s > 0: return f'<path d="M{x-11*k:.1f} {y}q{11*k:.1f} 10 {22*k:.1f} 0" stroke="{m.get("W", S)}" stroke-width="5" fill="none" stroke-linecap="round"/>'
        return g(f'<path d="M-15 1C-12 -13 8 -17 15 -5C13 11 -7 15 -15 1Z" fill="{S}" transform="scale({-s} 1)"/><circle r="{r:.1f}" fill="{S}"/><circle r="{r-2.6:.1f}" fill="{m["e"]}"/><circle cx="{look*3.4:.1f}" cy="{-up*3:.1f}" r="{r*.58:.1f}" fill="#1c130d"/><circle cx="{look*3.4+2.6:.1f}" cy="{-up*3-3.2:.1f}" r="2.9" fill="#fff"/>', x, y).replace(f'scale(1.0000', f'scale({k:.3f}', 1)
    fr = [(-30, -40), (-12, -50), (12, -50), (30, -40), (-15, -36), (15, -36), (0, -41), (0, -28)]; ck = [(-54, -4), (-57, 11), (-50, 25), (54, -4), (57, 11), (50, 25)]
    sp = spots([(x + q * .55, y) for x, y in fr], m, 7) + spots([(x + (q * .5 if x < 0 else -q * .1), y) for x, y in ck if x < 0 or h < .6], m, 6.5)
    if m['K'] in ('tiger', 'cat') and 1: sp = f'<path d="M{q*.5-9:.1f} -56L{q*.5:.1f} -32L{q*.5+9:.1f} -56M{q*.5-28:.1f} -52L{q*.5-15:.1f} -38M{q*.5+28:.1f} -52L{q*.5+15:.1f} -38M-66 0L-46 6M-66 17L-48 19M-60 34L-46 31M66 0L{52+4*h:.1f} 6M66 17L{54+4*h:.1f} 19" stroke="{S}" stroke-width="{7.5 if m["K"]=="tiger" else 5}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    if m['K'] == 'lion': sp = ''
    chin = f'<path d="M{q-22:.1f} 28C{q-24:.1f} {54+o:.1f} {q+24:.1f} {54+o:.1f} {q+22:.1f} 28Z" fill="{l}"/>'; mo = f'<path d="M{q-17:.1f} 27C{q-14:.1f} {31+o*1.25:.1f} {q+14:.1f} {31+o*1.25:.1f} {q+17:.1f} 27Z" fill="#7a2f35"/><ellipse cx="{q}" cy="{27+o*.72:.1f}" rx="{9:.1f}" ry="{o*.24:.1f}" fill="#ef9a96"/>' if mouth > .04 else ''
    wh = ''.join(f'<path d="M{q+s*24:.1f} {17+i*7}q{s*20} {-7+i*5} {s*40} {-6+i*9}" stroke="{hexmix(l, "#ffffff", .5)}" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".85"/>' for s in (-1, 1) for i in range(3))
    mane = ''.join(f'<circle cx="{(76+4*(i%2))*cos(i*.483)-8*h:.1f}" cy="{6+(74+4*(i%2))*sin(i*.483):.1f}" r="27" fill="{("#9a5a2a", "#8a4c22")[i%2]}"/>' for i in range(13)) + f'<circle cx="{-6*h:.1f}" cy="6" r="74" fill="#9a5a2a"/>' if m['K'] == 'lion' else ''
    return mane + er(1, e) + er(-1, e) + f'<path d="M-68 8C-74 -36 -42 -63 0 -63S74 -36 68 8C64 40 38 58 0 58S-64 40 -68 8Z" fill="{c}"/><ellipse cx="{q*.72:.1f}" cy="31" rx="48" ry="25" fill="{l}"/><ellipse cx="{q*.8-26:.1f}" cy="-25" rx="13" ry="8" fill="{l}" opacity=".85"/><ellipse cx="{q*.8+26:.1f}" cy="-25" rx="{13-4*h:.1f}" ry="8" fill="{l}" opacity=".85"/>{sp}{eye(-1)}{eye(1)}' + chin + mo + f'<path d="M{q*.8-11:.1f} -16L{q-15:.1f} 9H{q+15:.1f}L{q*.8+11:.1f} -16Z" fill="{hexmix(c, l, .3)}"/><ellipse cx="{q-17:.1f}" cy="20" rx="21" ry="15.5" fill="{l}"/><ellipse cx="{q+17:.1f}" cy="20" rx="21" ry="15.5" fill="{l}"/><path d="M{q-24:.1f} 15h.1M{q-18:.1f} 21h.1M{q-28:.1f} 22h.1M{q+24:.1f} 15h.1M{q+18:.1f} 21h.1M{q+28:.1f} 22h.1" stroke="{S}" stroke-width="3.6" stroke-linecap="round"/><path d="M{q} 14V22M{q-19:.1f} 27Q{q-6:.1f} 34 {q} 22Q{q+6:.1f} 34 {q+19:.1f} 27" stroke="{S}" stroke-width="3.8" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M{q-15:.1f} 3C{q-13:.1f} -4 {q+13:.1f} -4 {q+15:.1f} 3C{q+12:.1f} 11 {q+4:.1f} 16 {q} 16S{q-12:.1f} 11 {q-15:.1f} 3Z" fill="{m["n"]}" stroke="{S}" stroke-width="2.6"/>' + wh
def ik(a, b, p, q, s):
    """The joint between a and b, with bones p and q long; s says to which side it bends."""
    d = cl(math.hypot(b[0] - a[0], b[1] - a[1]), abs(p - q) + 1, p + q - .5); r = math.atan2(b[1] - a[1], b[0] - a[0]) + s * math.acos(cl((p * p + d * d - q * q) / (2 * p * d), -1, 1)); return a[0] + p * cos(r), a[1] + p * sin(r)
def under(q, low, a, b, up):
    """The pale belly between a and b of the body; it starts at the lower edge and climbs to up."""
    i0, i1 = int(a * (len(q) - 1)), int(b * (len(q) - 1)); v = lambda i: 1 - (1 - up) * min(1, (i - i0) / 11); return poly([(mix(q[i][0], low[i][0], v(i)), mix(q[i][1], low[i][1], v(i))) for i in range(i0, i1 + 1)] + low[i0:i1 + 1][::-1])
# A pose: the line of the body from the rump to the neck with its thickness, the feet (near and far hind, near and far fore) with the tilt of each, the head from the end of the neck, the tail from the rump.
POSE = {
 'stand': ([-128, -96, -24, 56, 108, 134], [-126, -132, -126, -134, -146, -160], [40, 57, 55, 60, 55, 46], [(-112, 0, 0), (-66, 0, 0), (84, 0, 0), (124, 0, 0)], (36, -34), [(-6, -8), (-60, 26), (-104, 40), (-140, 14), (-150, -34)]),
 'stalk': ([-132, -100, -28, 54, 110, 142], [-104, -108, -92, -100, -98, -98], [38, 56, 52, 55, 47, 40], [(-112, 0, 0), (-66, 0, 0), (84, 0, 0), (130, 0, 0)], (48, -8), [(-6, -8), (-64, 10), (-118, 24), (-164, 8), (-196, -20)]),
 'sit':   ([-70, -58, -28, 14, 38, 46], [-44, -58, -98, -142, -170, -190], [42, 58, 62, 56, 48, 42], [(2, 0, 0), (26, -2, 0), (62, 0, 0), (84, -2, 0)], (18, -34), [(-10, 18), (-70, 30), (-120, 26), (-150, 0), (-146, -36)]),
 'lie':   ([-130, -98, -26, 54, 100, 122], [-46, -54, -50, -58, -76, -94], [38, 48, 48, 52, 48, 42], [(6, -1, 0), (30, -4, 0), (168, -2, 0), (190, -6, 0)], (24, -36), [(-8, 10), (-64, 28), (-116, 32), (-160, 22), (-196, 4)]),
 'crouch':([-126, -98, -30, 46, 96, 126], [-96, -92, -70, -72, -82, -92], [38, 54, 52, 54, 48, 40], [(-92, 0, 0), (-60, -2, 0), (110, 0, 0), (140, -2, 0)], (42, -16), [(-6, -10), (-52, -30), (-92, -60), (-114, -100), (-96, -132)]),
 'leap':  ([-134, -100, -24, 56, 108, 136], [-120, -128, -138, -152, -166, -180], [38, 54, 52, 57, 51, 43], [(-222, -44, 60), (-196, -34, 60), (196, -150, -50), (216, -128, -50)], (42, -26), [(-6, -8), (-60, -14), (-112, -8), (-158, -24), (-196, -52)]),
 'land':  ([-124, -96, -24, 54, 104, 130], [-170, -160, -130, -118, -118, -124], [38, 54, 52, 57, 51, 43], [(-128, -84, 40), (-100, -76, 40), (150, 0, 0), (180, -4, 0)], (44, -16), [(-6, -8), (-50, -36), (-96, -60), (-142, -66), (-180, -50)])}
def between(a, b, x):
    A, B_ = (POSE[k] if isinstance(k, str) else k for k in (a, b)); return tuple([tuple(pt(u, v, x)) for u, v in zip(p, q)] if isinstance(p[0], (tuple, list)) else pt(p, q, x) for p, q in zip(A, B_))
STEP = 62; STRIDE = 2 * STEP / .64       # half of a step, and the way made in one turn of the legs
def gait(p, u, high=18):
    """The feet of pose p at u of a walk: each one rests on the ground while the body passes over it."""
    P = POSE[p] if isinstance(p, str) else p; F_ = []
    for (x, y, r), o in zip(((-92, 0, 0), (-84, 0, 0), (98, 0, 0), (106, 0, 0)), (0, .5, .22, .72)):
        v = (u + o) % 1; F_.append((x + STEP * (1 - 2 * v / .64), y, 26 * ez(v, .5, .64)) if v < .64 else (x + STEP * (2 * ez(v, .64, 1) - 1), y - high * sin(pi * (v - .64) / .36), 26 * (1 - ez(v, .7, .95))))
    return P[:3] + ([(x, y - 13 * sin(math.radians(r)), r) for x, y, r in F_],) + P[4:]
def jag(t, p='stand', m=GOLD, walk=None, h=.75, hs=1., nod=0., tail=1., k=0, front=None, **f):
    """The jaguar from the side, facing right, feet on y=0; about 260 tall and 460 long. walk counts turns of the legs; front replaces the near fore foot; k gives each one its own spots."""
    P = gait(p, walk) if walk is not None else POSE[p] if isinstance(p, str) else p; X, Y, R_, F_, H_, T_ = P; F_ = list(F_); c, d, l = m['c'], m['d'], m['l']; b = 2.6 * sin(walk * 4 * pi) if walk is not None else 0; br = 1.3 * sin(t * 2.1)
    if front: F_[2] = front
    s, top, low, cap = spine(X, [y + b for y in Y], [r + br * (i in (2, 3)) for i, r in enumerate(R_)], 0, 0); n = len(s) - 1; at_ = lambda u, v: (mix(top[int(u * n)][0], low[int(u * n)][0], v), mix(top[int(u * n)][1], low[int(u * n)][1], v)); far = hexmix(c, d, .75)
    def paw(x, y, r, col): return g(f'<path d="M-20 2C-24 -18 -6 -24 8 -21C24 -18 32 -8 30 0C28 7 -16 7 -20 2Z" fill="{col}"/><path d="M10 4q-1 -7 1 -10M20 4q0 -6 2 -8" stroke="{m["S"]}" stroke-width="2.8" fill="none" stroke-linecap="round" opacity=".7"/>', x, y - 5, rot=r)
    turn = lambda x, y, r: (x * cos(math.radians(r)) - y * sin(math.radians(r)), x * sin(math.radians(r)) + y * cos(math.radians(r)))
    def hind(i, col):
        x, y, r = F_[i]; a = at_(.13, .55); a = (a[0] + 14 * i, a[1]); q = turn(-20, -40, r); k_ = (x + q[0], y - 6 + q[1]); j = ik(a, k_, 56, 52, -1); o = limb([a, j, k_, (x - 4, y - 12)], [84, 52, 26, 25], col)
        return (g(limb([a, j], [88, 55], d), -3, -3, o=.5) if i == 0 else '') + o + spots([(mix(a[0], j[0], .95) - 6, mix(a[1], j[1], .95) - 2), (mix(j[0], k_[0], .3) - 5, mix(j[1], k_[1], .3)), (mix(j[0], k_[0], .62) + 2, mix(j[1], k_[1], .62)), (k_[0] + 2, k_[1] + 8)], m, 7.5) + (ros(a[0] - 10, a[1] - 14, 15, k + 3, m) + ros(a[0] + 18, a[1] + 8, 12, k + 6, m) if i == 0 and m['K'] == 'jag' else '') + paw(x, y, r, col)
    def fore(i, col):
        x, y, r = F_[i]; a = at_(.8, .62); a = (a[0] + 16 * (i - 2), a[1]); q = turn(-7, -26, r); k_ = (x + q[0], y - 5 + q[1]); j = ik(a, k_, 52, 54, 1); o = limb([a, j, k_, (x - 1, y - 12)], [64, 41, 30, 28], col)
        return (g(limb([a, j], [68, 44], d), -3, -2, o=.45) if i == 2 else '') + o + spots([(mix(a[0], j[0], .5) + 5, mix(a[1], j[1], .5)), (mix(a[0], j[0], .9) - 6, mix(a[1], j[1], .9)), (mix(j[0], k_[0], .35) + 5, mix(j[1], k_[1], .35)), (mix(j[0], k_[0], .7) - 3, mix(j[1], k_[1], .7))], m, 7.5) + paw(x, y, r, col)
    w = lambda i: 9 * sin(t * 1.8 - i * .8) * i / 4 * tail; r0 = s[0]; TP = [(r0[0] + x - 18 * (i == 0), r0[1] + y + w(i)) for i, (x, y) in enumerate(T_)]; V = [spline(TP, i / 20.01) for i in range(21)]; ln = lambda a, b_: 'M' + 'L'.join(f1(q) for q in V[a:b_])
    tl = f'<path d="{ln(0, 21)}" stroke="{c}" stroke-width="21" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="{ln(19, 21)}" stroke="{m["S"]}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="{ln(16, 18)}{ln(13, 15)}" stroke="{m["S"] if m["K"]!="lion" else c}" stroke-width="20" fill="none"/>' + spots([V[i] for i in (3, 6, 9, 11)], m, 7)
    co = ''; K_ = m['K']
    if K_ in ('tiger', 'cat'):     # stripes from the back down, each a thin wedge
        for i in range(11):
            u = .07 + i * .086; A, B_ = at_(u - .014, .02), at_(u + .014, .02); E = at_(min(.99, u + (.03 if i % 2 else -.02)), .74 if i % 2 else .56); M_ = at_(u + (.012 if i % 2 else .02), .36); co += f'<path d="M{f1(A)}Q{f1(M_)} {f1(E)}Q{M_[0]+7:.1f} {M_[1]:.1f} {f1(B_)}Z" fill="{m["S"]}" stroke="{m["S"]}" stroke-width="{3 if K_=="tiger" else 1}" stroke-linejoin="round" opacity="{1 if K_=="tiger" else .7}"/>'
    for a, v in enumerate((.17, .39, .6) if K_ == 'jag' else ()):
        for i in range(8):
            u = .06 + i * .118 + (a % 2) * .055; z = int(k * 31 + a * 11 + i * 3); u += .02 * (rnd_(z) - .5)
            if u < .97 and not (a == 2 and (u < .2 or .68 < u)) and not (a == 1 and u > .9): x, y = at_(u, v + .05 * (rnd_(z + 1) - .5)); co += ros(x, y, (12.5, 15.5, 12)[a] * (.92 + .2 * rnd_(z + 2)), z, m)
    e = s[-1]; hx, hy = e[0] + H_[0], e[1] + H_[1] + 1.5 * sin(t * 2.1 + 1)
    hd = g(face(t, m, h, **f), hx, hy, hs, rot=nod)
    return tl + hind(1, far) + fore(3, far) + f'<circle cx="{r0[0]:.1f}" cy="{r0[1]:.1f}" r="{r0[2]:.1f}" fill="{c}"/>' + f'<path d="{poly(top + cap + low[::-1])}" fill="{c}"/><path d="{under(s, low, .24, .93, .5)}" fill="{l}"/>' + co + hind(0, c) + fore(2, c) + hd
def front(t, m=GOLD, wave=0., hs=1., h=0., k=0, tail=1., nod=0., **f):
    """Sitting and looking at us, about 300 tall. wave lifts the paw on the right."""
    c, d, l, S = m['c'], m['d'], m['l'], m['S']; br = 1 + .012 * sin(t * 2.1); w = [14 * sin(t * 1.7 - i * .7) * i / 4 * tail for i in range(5)]; V = [spline([(60 + x, y + w[i] * .6) for i, (x, y) in enumerate(((0, -20), (56, -12), (96, -34), (100, -84), (76, -118)))], i / 20.01) for i in range(21)]; ln = lambda a, b: 'M' + 'L'.join(f1(q) for q in V[a:b])
    tl = f'<path d="{ln(0, 21)}" stroke="{c}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="{ln(19, 21)}" stroke="{S}" stroke-width="21" fill="none" stroke-linecap="round"/><path d="{ln(16, 18)}{ln(13, 15)}" stroke="{S}" stroke-width="21" fill="none"/>' + spots([V[i] for i in (4, 7, 10)], m, 7)
    toes = lambda x, y: f'<path d="M{x-24} {y}C{x-28} {y-24} {x+28} {y-24} {x+24} {y}C{x+20} {y+6} {x-20} {y+6} {x-24} {y}Z" fill="{c}"/><path d="M{x-7} {y+2}v-9M{x+7} {y+2}v-9" stroke="{S}" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
    haunch = ''.join(g(f'<ellipse cx="60" cy="-44" rx="42" ry="46" fill="{c}"/><path d="M30 -70C52 -88 88 -78 98 -44" stroke="{d}" stroke-width="4" fill="none" opacity=".5"/>' + ros(66, -58, 14, k + s + 2, m) + ros(86, -32, 11, k + s + 5, m) + ros(50, -30, 10, k + s + 8, m) + toes(70, -3), 0, 0, 1, s) for s in (-1, 1))
    leg_ = lambda s: f'<path d="M{s*30} -128C{s*36} -80 {s*31} -40 {s*30} -14" stroke="{d}" stroke-width="49" fill="none" stroke-linecap="round" opacity=".55"/><path d="M{s*30} -128C{s*36} -80 {s*31} -40 {s*30} -14" stroke="{c}" stroke-width="44" fill="none" stroke-linecap="round"/>' + spots([(s * 36, -116), (s * 24, -96), (s * 40, -84), (s * 28, -66), (s * 38, -50), (s * 24, -38)], m, 7.5) + toes(s * 30, -2)
    up = ''
    if wave:
        a = (68, -96); b = (mix(62, 118, wave), mix(-40, -196, wave)); b = (b[0] + 12 * sin(t * 8) * (wave > .8), b[1]); s0 = (46, -138); j = (mix(50, 98, wave), mix(-80, -128, wave)); up = limb([s0, j, b], [50, 44, 34], c) + spots([(mix(s0[0], j[0], .5), mix(s0[1], j[1], .5)), (j[0] - 4, j[1]), (mix(j[0], b[0], .55), mix(j[1], b[1], .55))], m, 7.5) + g(f'<circle r="25" fill="{c}"/><ellipse cy="6" rx="11" ry="9" fill="{m["n"]}"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{m["n"]}"/>' for x, y in ((-14, -5), (-5, -13), (6, -13), (15, -5))), b[0], b[1] - 8, rot=8 + 10 * sin(t * 8) * (wave > .8))
    body = f'<path d="M-58 -150C-86 -110 -92 -50 -76 -8H76C92 -50 86 -110 58 -150C40 -176 -40 -176 -58 -150Z" fill="{c}"/><path d="M-34 -160C-52 -100 -46 -30 -30 -6H30C46 -30 52 -100 34 -160Z" fill="{l}"/>' + ''.join(ros(s * x, y, r, k + int(x) + s, m) for s in (-1, 1) for x, y, r in ((60, -122, 12), (72, -94, 12)))
    return tl + g(body, 0, 0, 1).replace('scale(1.0000 1.0000)', f'scale({br:.4f} 1)', 1) + haunch + leg_(-1) + (up or leg_(1)) + g(face(t, m, h, **f), 0, -204 + 1.5 * sin(t * 2.1 + 1), 1.12 * hs, rot=nod)
def go(t, x, y, s, f=1, p='stand', sh=1, **k): return (shadow(x + 10 * s * f, y + 3, 170 * s) if sh else '') + g(jag(t, p, walk=f * x / (STRIDE * s), **k), x, y, s, f)
def on(body, x, y, s=1., f=1, w=170, **k): return shadow(x + 10 * s * f, y + 3, w * s) + g(body, x, y, s, f, **k)

# ---- the forest and what lives in it
def leaf(x, y, s, r, i=0, flat_=0):
    c, d = (('#3f8f4b', '#2f7a3e'), ('#57a85c', '#3f8f4b'), ('#2f7a45', '#215f35'), ('#6cbb68', '#4c9b50'), ('#1f5a38', '#17482c'))[i % 5]; v = ''.join(f'M0 {-y_}Q{26*k} {-y_-14} {w*k} {-y_-44}' for y_, w in ((40, 46), (90, 60), (140, 60), (190, 48), (236, 28)) for k in (-1, 1))
    return g(f'<path d="M0 0C-78 -50 -92 -190 0 -310C92 -190 78 -50 0 0Z" fill="{c}"/><path d="M0 14V-282{v}" stroke="{d}" stroke-width="7" fill="none" stroke-linecap="round"/>', x, y, s, rot=r)
def frond(x, y, s, r, c='#3f8f4b'): return g(f'<path d="M0 0Q34 -150 0 -320" stroke="{c}" stroke-width="10" fill="none" stroke-linecap="round"/>' + '<path d="' + ''.join(f'M{17-abs(i-5)*2.4:.0f} {-20-i*29}q{k*46} {-40} {k*(96-i*6)} {-14-i*2}q{-k*50} 34 {-k*(96-i*6)} 14Z' for i in range(10) for k in (-1, 1)) + f'" fill="{c}"/>', x, y, s, rot=r)
LEAVES = [(470, 1010, 1.75, -4, 4, -1), (820, 1010, 1.75, 5, 4, 1), (640, 1030, 1.7, 0, 0, 1), (250, 560, 1.1, 62, 4, -1), (1030, 560, 1.1, -62, 4, 1), (560, -60, 1.0, 172, 4, -1), (730, -60, 1.0, 188, 4, 1), (-30, 760, 1.5, 24, 0, -1), (150, 800, 1.35, 6, 2, -1), (330, 830, 1.2, -8, 1, -1), (520, 850, 1.05, 10, 3, -1), (700, 850, 1.05, -12, 0, 1), (880, 830, 1.2, 8, 2, 1), (1080, 800, 1.35, -6, 1, 1), (1300, 760, 1.5, -22, 3, 1), (-60, 420, 1.5, 78, 2, -1), (1340, 420, 1.5, -78, 0, 1), (-20, 180, 1.4, 104, 1, -1), (1300, 190, 1.4, -104, 2, 1), (180, -70, 1.4, 158, 0, -1), (430, -90, 1.25, 186, 3, -1), (640, -110, 1.1, 180, 2, 1), (850, -90, 1.25, 174, 1, 1), (1090, -70, 1.4, 202, 0, 1)]
def curtain(t, o=0., shake=1.):
    """Leaves all around the picture; o opens them like a curtain."""
    return ''.join(leaf(x + e * 560 * o, y, s, r + e * 34 * o + shake * 2.6 * sin(t * 1.6 + i * 1.3), i_) for i, (x, y, s, r, i_, e) in enumerate(LEAVES)) if o < .98 else ''
def toucan(t, fly_=0., b=0.):
    """About 170 tall, facing right, perched with its feet at 0,0, or in the air. b opens the beak."""
    w = 34 * sin(t * 9) * fly_; hd = g(f'<path d="M20 -6C60 -34 120 -26 134 8C104 2 60 4 22 10Z" fill="#f59a23"/><path d="M112 -12C126 -6 132 2 134 8C124 4 116 4 108 4Z" fill="#33251f"/>', 0, 0, rot=-10 * b) + g('<path d="M22 8C60 2 100 4 124 10C100 26 60 26 24 20Z" fill="#e8643c"/>', 0, 0, rot=12 * b)
    return ('' if fly_ else '<path d="M-6 -14V0M10 -14V0" stroke="#5b86b5" stroke-width="7" stroke-linecap="round"/>') + f'<path d="M-30 -36L-74 {34-40*fly_:.0f}L-46 {42-40*fly_:.0f}L-8 -20Z" fill="#1f242e"/><path d="M-40 -60C-40 -110 0 -132 34 -118C54 -84 44 -20 6 -12C-26 -10 -40 -30 -40 -60Z" fill="#262c38"/>' + g(hd + f'<circle r="34" fill="#262c38"/><path d="M-12 30C-24 10 -6 -4 14 2C34 8 34 34 20 52C4 60 -8 48 -12 30Z" fill="#fff3c0"/><circle cx="8" cy="-8" r="13" fill="#6fc4e0"/>' + (f'<path d="M0 -8q8 6 16 0" stroke="{K}" stroke-width="4" fill="none" stroke-linecap="round"/>' if (t % 3.1) < .13 else f'<circle cx="9" cy="-8" r="7" fill="{K}"/><circle cx="11.500" cy="-10.500" r="2.400" fill="#fff"/>'), 24, -130) + g('<path d="M-10 -30C-40 -30 -78 0 -92 44C-52 44 0 20 14 -14Z" fill="#11151c"/>', 0, -66, 1, 1, rot=(-60 + w * 2.2) * fly_ - 4)
trunk = lambda x, w, c, d: f'<path d="M{x-w} 720C{x-w*.7:.0f} 500 {x-w*.8:.0f} 200 {x-w*.6:.0f} -10H{x+w*.6:.0f}C{x+w*.8:.0f} 200 {x+w*.7:.0f} 500 {x+w} 720C{x+w*1.7:.0f} 760 {x+w*2:.0f} 770 {x+w*2.4:.0f} 776H{x-w*2.4:.0f}C{x-w*2:.0f} 770 {x-w*1.7:.0f} 760 {x-w} 720Z" fill="{c}"/><path d="M{x-w*.2:.0f} 80q10 90 0 180M{x+w*.25:.0f} 300q-12 90 0 200M{x-w*.35:.0f} 480q8 60 0 120" stroke="{d}" stroke-width="7" fill="none" stroke-linecap="round"/>'
liana = lambda x, x2, h, c='#4c7f3f': f'<path d="M{x} -10C{x+10} {h} {x2-10} {h} {x2} -10" stroke="{c}" stroke-width="9" fill="none"/>' + ''.join(f'<ellipse cx="{x+(x2-x)*u:.0f}" cy="{h*3*u*(1-u):.0f}" rx="17" ry="9" fill="{c}" transform="rotate({40-80*u:.0f} {x+(x2-x)*u:.0f} {h*3*u*(1-u):.0f})"/>' for u in (.15, .3, .42, .55, .7, .84))
canopy = lambda y, c, k=0: ''.join(f'<circle cx="{i*120-30+(i*k*37)%50}" cy="{y+((i*53+k*31)%60)-30}" r="{110+(i*41)%40}" fill="{c}"/>' for i in range(15))
SHAFT = lambda o: ''.join(f'<path d="M{x} -10H{x+w}L{x+w-230} 900H{x-330}Z" fill="#fff7c0" opacity="{o}"/>' for x, w in ((420, 90), (760, 60), (1040, 120), (1420, 80)))
FLOOR = lambda a, b, c: f'<path d="M0 650C300 616 700 668 1000 640S1450 622 1600 648V900H0Z" fill="{a}"/><path d="M0 748C360 712 800 772 1100 738S1500 726 1600 748V900H0Z" fill="{b}"/><path d="M0 850C420 818 900 872 1600 834V900H0Z" fill="{c}"/>'
WOODS = lambda sky, far, mid, near, fl, sh: grad(*sky) + canopy(150, far[0], 1) + ''.join(trunk(x, 24, far[1], far[1]) for x in (130, 470, 690, 980, 1290)) + '<path d="M0 640C300 590 700 640 1000 610S1450 600 1600 630V760H0Z" fill="%s"/>' % far[0] + canopy(60, mid[0], 2) + ''.join(trunk(x, 44, mid[1], mid[2]) for x in (300, 1130)) + SHAFT(sh) + FLOOR(*fl) + canopy(-30, near[0], 3) + liana(380, 760, 260, near[1]) + liana(820, 1240, 200, near[1]) + ''.join(trunk(x, 70, near[2], near[3]) for x in (40, 1560)) + ''.join(frond(x, y, s, r, c) for x, y, s, r, c in ((170, 800, .55, -36, near[1]), (180, 800, .6, 4, near[4]), (190, 800, .5, 42, near[1]), (1390, 806, .55, -40, near[4]), (1400, 806, .6, -2, near[1]), (1410, 806, .5, 38, near[4]), (640, 700, .28, -30, near[4]), (646, 700, .28, 20, near[1])))
snowcap = lambda y: ''.join(f'<circle cx="{(i*397)%1600}" cy="{y+(i*61)%(890-y)}" r="{2+i%3}" fill="#fff" opacity=".7"/>' for i in range(60))
film.SCENES.update({
 'rain': WOODS(('#d8f2cf', '#a9dcb0'), ('#a5d8a4', '#93c79a'), ('#78bd7c', '#8a9a68', '#76875a'), ('#3f8f4b', '#2f7a3e', '#7b5a36', '#5f4427', '#4c9b50'), ('#79bb66', '#5fa655', '#4a9148'), .3),
 'shade': WOODS(('#35624e', '#28513f'), ('#2f5c47', '#2a5240'), ('#244c39', '#2f4636', '#28392d'), ('#183a2a', '#12301f', '#26382b', '#1b2a20', '#1d4430'), ('#2c5a40', '#244c36', '#1d402c'), .0),
 'stream': grad('#bfe8e0', '#e4f6d6') + canopy(230, '#a5d8a4', 1) + ''.join(trunk(x, 26, '#93b98a', '#93b98a') for x in (200, 520, 860, 1220)) + '<path d="M0 500C300 470 800 520 1100 490S1500 480 1600 500V640H0Z" fill="#7dc26a"/>' + canopy(40, '#5fab5c', 2) + liana(500, 960, 240, '#3f8f4b') + '<path d="M0 560H1600V900H0Z" fill="#4fb0c4"/><path d="M0 560H1600V596H0Z" fill="#86d0d8"/>' + ''.join(frond(x, 560, .42, r, c) for x, r, c in ((90, -30, '#3f8f4b'), (100, 16, '#4c9b50'), (700, -20, '#4c9b50'), (712, 24, '#3f8f4b'), (1480, -26, '#3f8f4b'), (1490, 20, '#4c9b50'))),
 'below': grad('#8fd6cf', '#2f7f8c') + RAYS + '<path d="M0 790C300 750 700 810 1000 780S1500 760 1600 790V900H0Z" fill="#a9935f"/><ellipse cx="300" cy="826" rx="90" ry="34" fill="#8a8272"/><ellipse cx="1250" cy="834" rx="120" ry="40" fill="#97907e"/>' + weed(120, 840, 250, '#3f8a50') + weed(1480, 840, 270, '#3f8a50') + weed(560, 850, 130, '#4f9a5c') + weed(930, 846, 100, '#4f9a5c'),
 'snow': grad('#a9cfe6', '#eef6fa') + '<path d="M0 560L180 350L330 480L540 280L780 520L980 340L1190 500L1390 310L1600 470V680H0Z" fill="#9db6cc"/><path d="M180 350L236 408L188 424L132 406ZM540 280L610 358L548 380L478 346ZM980 340L1040 398L986 418L926 396ZM1390 310L1456 374L1396 396L1332 370Z" fill="#fff"/><path d="M0 600C300 560 800 620 1100 590S1500 570 1600 600V900H0Z" fill="#dfeaf2"/><path d="M0 720C300 684 800 746 1100 712S1500 700 1600 724V900H0Z" fill="#f4f9fc"/><path d="M0 840C420 806 900 860 1600 822V900H0Z" fill="#e3edf4"/>' + snowcap(620),
 'isthmus': grad('#9fc8e6', '#f3e6d8') + cloud(330, 150, .9) + cloud(1200, 110, .8) + '<path d="M0 470H1600V900H0Z" fill="#4a9ac4"/><path d="M0 470H1600V500H0Z" fill="#7fbfdc"/><path d="M90 540h110M330 590h140M1180 548h150M1400 600h90M60 660h90M1440 700h120" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".6"/><path d="M0 640C260 590 500 566 800 566S1340 590 1600 640V900H0Z" fill="#cfd9a6"/><path d="M0 700C300 654 520 640 800 640S1300 654 1600 700V900H0Z" fill="#e9f1ee"/><path d="M0 820C420 780 1100 780 1600 820V900H0Z" fill="#f7fbfb"/>' + ''.join(TUFT(x, y, .6, '#9aa86a') for x, y in ((210, 650), (470, 616), (800, 604), (1120, 616), (1400, 650))),
 'yard': grad('#a9dcf0', '#f3f8e2') + cloud(300, 130, .9) + cloud(1100, 90, .8) + tree(180, 600, 1.1, '#7dbb77') + tree(1440, 600, 1.2, '#7dbb77') + ''.join(f'<path d="M{x} 640V470L{x+28} 440L{x+56} 470V640Z" fill="#fff8ea" stroke="#d9c7a6" stroke-width="4"/>' for x in range(-20, 1620, 72)) + '<path d="M0 520H1600V538H0ZM0 600H1600V616H0Z" fill="#efe0c0"/><path d="M0 626C300 610 1100 640 1600 620V900H0Z" fill="#8cc152"/><path d="M0 720C400 690 1100 740 1600 706V900H0Z" fill="#e2cfa6"/><path d="M0 860C400 840 1100 876 1600 850V900H0Z" fill="#74ad3f"/>' + ''.join(f'<path d="M{x} {y}v-26" stroke="#4f8f3d" stroke-width="5"/><circle cx="{x}" cy="{y-32}" r="12" fill="{c}"/><circle cx="{x}" cy="{y-32}" r="5" fill="#ffd93b"/>' for x, y, c in ((120, 690, '#e0566b'), (330, 678, '#fff'), (1250, 684, '#b57edc'), (1460, 690, '#e0566b'))),
 'coat': f'<rect width="1600" height="900" fill="#eba943"/>' + ''.join(f'<path d="M{rnd_(i)*1640-20:.0f} {rnd_(i+900)*960-40:.0f}q{6+i%7} 22 {(i%5)*4-6} 50" stroke="{("#db9634","#f3bb5e","#e29f3a","#f7c670")[i%4]}" stroke-width="{6+i%4}" fill="none" stroke-linecap="round"/>' for i in range(560)),
 'glade': grad('#8fae5a', '#b9a548') + canopy(90, '#5d8440', 1) + ''.join(trunk(x, 34, '#6f6a3a', '#5d582f') for x in (150, 520, 1010, 1400)) + canopy(-10, '#456b33', 2) + FLOOR('#a89a44', '#97883a', '#7d7431') + SHAFT(.22),
 'vista': grad('#8fd0ea', '#fdf3d0') + SUN + cloud(330, 130, 1) + cloud(820, 90, .8) + '<path d="M0 520H1600V900H0Z" fill="#5aa55c"/><path d="M0 420L240 300L480 400L760 270L1050 400L1320 300L1600 410V560H0Z" fill="#a4c9b4"/>' + ''.join(f'<circle cx="{(i*97)%1660-30}" cy="{470+(i*61)%300}" r="{44+(i*61)%300*.12:.0f}" fill="{("#6fb56c","#5aa55c","#7fc277","#4f9a55")[i%4]}"/>' for i in sorted(range(110), key=lambda i: (i * 61) % 300)) + '<path d="M880 470C980 500 800 540 900 580S1180 640 1040 700S760 780 860 900H1160C1080 800 1330 740 1290 660S1010 590 1000 550S1020 500 920 468Z" fill="#5fbcd2"/><path d="M930 540q40 6 60 20M1100 650q70 10 90 30M960 770q30 30 40 70" stroke="#fff" stroke-width="7" stroke-linecap="round" fill="none" opacity=".6"/>'})
def snowfall(t, n=60): return ''.join(f'<circle cx="{(rnd_(i)*1400+60*sin(t*.8+i)-t*70*(.6+i%3*.3))%1340-30:.0f}" cy="{(rnd_(i+70)*760+t*(90+i%4*34))%760-20:.0f}" r="{4+i%4*1.6:.1f}" fill="#fff" opacity=".9"/>' for i in range(n))
def steam(t, x, y, f=1): return ''.join(f'<circle cx="{x+f*110*u:.0f}" cy="{y-30*u:.0f}" r="{8+22*u:.0f}" fill="#fff" opacity="{.75*(1-u):.2f}"/>' for u in ((t * .7 + i / 4) % 1 for i in range(4)))
def dapple(t, n, o, seed=0, light='#ffe48a', dark='#6f7f35', y0=60, y1=720): return ''.join(f'<ellipse cx="{rnd_(i+seed)*1320-20:.0f}" cy="{mix(y0,y1,rnd_(i+seed+300)):.0f}" rx="{(22+30*rnd_(i+seed+500))*(1+.06*sin(t*2+i)):.0f}" ry="{12+16*rnd_(i+seed+700):.0f}" fill="{light if i%2 else dark}" opacity="{o*(.5+.4*rnd_(i+seed+800)):.2f}" transform="rotate({-18+rnd_(i)*30:.0f} {rnd_(i+seed)*1320-20:.0f} {mix(y0,y1,rnd_(i+seed+300)):.0f})"/>' for i in range(n))
flowr = lambda r, c='#e8517a', o='#ffd93b': ''.join(f'<ellipse cy="{-r*.66:.1f}" rx="{r*.36:.1f}" ry="{r*.44:.1f}" fill="{c}" transform="rotate({i*72})"/>' for i in range(5)) + f'<circle r="{r*.3:.1f}" fill="{o}"/>'
CROWN = '<path d="M-44 0L-52 -46L-22 -22L0 -58L22 -22L52 -46L44 0Z" fill="#ffc93f" stroke="#c98a1c" stroke-width="5" stroke-linejoin="round"/>'
def clockface(x, y, r, h, s): return g(f'<circle r="50" fill="#ffd36b"/><circle r="41" fill="#fff8ea"/>' + ''.join(f'<path d="M0 -36V-31" stroke="#7a3b10" stroke-width="4" transform="rotate({i*30})"/>' for i in range(12)) + f'<path d="M0 0V-20" stroke="{K}" stroke-width="7" stroke-linecap="round" transform="rotate({h:.0f})"/><path d="M0 0V-31" stroke="#d2452f" stroke-width="5" stroke-linecap="round" transform="rotate({h*12:.0f})"/>', x, y, r, o=s) if s > .02 else ''
burst = lambda x, y, s: g('<path d="M0 -70L16 -26L62 -38L30 0L62 38L16 26L0 70L-16 26L-62 38L-30 0L-62 -38L-16 -26Z" fill="#ffd93b" stroke="#e8643c" stroke-width="7" stroke-linejoin="round"/>', x, y, s) if s > .03 else ''
BR_ = '#7a3b10'

# ---- shots
def j_title(t):
    p = pop(t, .3); x, y = 1010 - 60 * t + 60 * sin(t * 1.3), 250 + 40 * sin(t * 2.4); im = over(view('rain', .5, .8, 1 + .012 * t), on(front(t, look=cl((x - 930) / 130, -1, 1), up=.6), 930, 660, 1.35, w=120) + g(CROWN, 930, 660 - 1.35 * 278 - 40 * (1 - p), 1.0 * p + .001, rot=3 * sin(t * 2)) + g(fly(t), x, y, .6))
    T(im, 'הַיָּגוּאָר', 390, 220, max(8, int(120 * p)), 1, '#c8553d'); T(im, 'הַמֶּלֶךְ הַמְנֻמָּר', 390, 370, 66, ez(t, .8, 1.4), BR_); return im
def j_hello(t):
    a = t - at(1101, 0) + .3; im = over(view('rain', .2 + .05 * a, .3, 1.35), '<path d="M-20 500C300 470 700 540 1320 480" stroke="#7b5a36" stroke-width="44" fill="none"/>' + leaf(180, 500, .6, -40, 0) + leaf(960, 520, .6, 30, 1) + leaf(1120, 500, .7, -20, 3) + g(toucan(t, b=.6 * abs(sin(t * 8)) * (a < 1.6)), 560, 484, 2.0) + g(toucan(t, 1), 1400 - 330 * a, 130 + 26 * sin(t * 2), .8, -1)); return im
def j_map(t):
    a = t - at(1101, 1) + Z; p = mp(-64, -4); im, tf = mapview((mix(mp(-90, 0)[0], p[0], ez(a, 0, 2)), mix(mp(0, 20)[1], p[1] + 8, ez(a, 0, 2)), mix(1.5, 2.6, ez(a, 0, 2)))); L_ = ((-91, 16), (-84, 10), (-76, 1), (-70, -7), (-62, -2), (-60, -10), (-53, -4), (-66, -14), (-54, -14), (-68, 4), (-56, 3))
    b = ''.join(g(tree(0, 0, .34, ('#3f8f4b', '#57a85c', '#2f7a3e')[i % 3]), *tf(*mp(*q)), 1.0 * pop(t, at(1101, 1) + .5 + i * .09) + .001) for i, q in enumerate(sorted(L_, key=lambda q: -q[1]))); im = over(im, b); x, y = tf(*mp(-64, -4)); T(im, 'אָמֶרִיקָה', 300, 150, 84, ez(a, 1.0, 1.4), BR_); T(im, 'יַעֲרוֹת הַגֶּשֶׁם', 300, 270, 58, ez(a, 1.3, 1.7), '#2f7a3e'); return im
def j_hide(t):
    a, o = t - at(1101, 2) + Z, ez(t, at(1101, 4) - .15, at(1101, 4) + .75); e = pop(t, at(1101, 2) + .5); q = ez(t, at(1101, 3) + .1, at(1101, 3) + .5); im = Image.blend(view('shade', .5, .8, 1.1), view('rain', .5, .8, 1.1), max(o, .28)); m = tint(GOLD, '#23523a', 1 - o) | ({'e': '#ffe06a', 'W': '#ffe06a'} if o < .5 else {})
    look = sin(a * 1.4) * (o < .3); x = 640; s = 2.0; b = shadow(640, 704, 200, .25 * o); j = front(t, m, h=.25 * look, look=look, shut=(e < .4) or None, mouth=.8 * ez(o, .6, 1)); b += g(j, x, 716, s)
    peek = ''
    if q > 0 and o < .4:       # first a shoulder, then a paw and the tail show between the leaves
        L = D_(1101, 3)
        for i, (X, Y, r, k, S) in enumerate(((506, 590, -64, .3, 1.5), (720, 760, 10, .0, .9), (925, 610, 14, .62, 1.35))):
            u = pop(t, at(1101, 3) + L * k + .05) * (1 - ez(o, 0, .3)); lf = f'<path d="M0 {60*u:.1f}C{-62*u:.1f} {24*u:.1f} {-66*u:.1f} {-50*u:.1f} 0 {-112*u:.1f}C{66*u:.1f} {-50*u:.1f} {62*u:.1f} {24*u:.1f} 0 {60*u:.1f}Z" transform="translate({X} {Y}) rotate({r+2*sin(t*2+i):.1f}) scale({S})"'
            if u > .03: peek += f'<clipPath id="gap{i}">{lf}/></clipPath><g clip-path="url(#gap{i})"><rect width="1280" height="720" fill="#3d7a4c"/>{g(front(t, GOLD), x, 716, s)}</g>{lf} fill="none" stroke="#17482c" stroke-width="7"/>'
    im = over(im, b + curtain(t, o, 1 + .8 * abs(look)) + peek)
    p = pop(t, at(1101, 4) + .45); T(im, 'יָגוּאָר!', 1010, 200, int(104 * p), 1, '#c8553d') if p > .05 else 0; return im
def j_big(t):
    a = t - at(1102, 0) + .4; x = mix(-260, 560, ez(a, 0, 2.7)); w = a < 2.6; st = pop(t, at(1102, 0) + 2.4); s = 1.75; im = view('rain', .3, .85, 1.12); k = mix(1330, 1060, ez(a, 1.2, 2.5)); b = shadow(x, 664, 280)
    b += g(jag(t, walk=x / (STRIDE * s)) if w else jag(t, mouth=.5 * sin(pi * cl((a - 2.7) / .8)), nod=-8 * sin(pi * cl((a - 2.6) / 1.2))), x, 660, s) + g(CROWN, x + 170 * s, 660 - 266 * s - 30 * (1 - st), .95 * st + .001)
    b += on(jag(t, 'stand' if a < 2.4 else 'sit', PUSS, walk=-k / (STRIDE * .42) if a < 2.4 else None, hs=1.2, wide=.6 * (a > 2.5), up=1 if a > 2.4 else 0), k, 672, .42, -1); return over(im, b)
RANK = ((TIGER, 'טִיגְרִיס', 206, 1.42), (LION, 'אַרְיֵה', 540, 1.34), (GOLD, 'יָגוּאָר', 838, 1.06), (PUSS, 'חָתוּל בַּיִת', 1100, .42))
def j_rank(t):
    a = t - at(1102, 1) + Z; T0 = at(1102, 2); L = D_(1102, 2); on_ = (T0 + L * .16, T0 + L * .46, T0 + L * .72, T0 + L * .72); im = view('warm', .5, .8, 1.0); b = '<path d="M0 640H1280V720H0Z" fill="#e39a6c"/><path d="M0 640H1280" stroke="#c97b4e" stroke-width="8"/>'; lab = []
    for i, (m, n, x, s) in enumerate(RANK):
        q = ez(t, on_[i], on_[i] + .3); u = ez(a, i * .14 - .2, i * .14 + .3); Y = 664 + 420 * (1 - u); jg = jag(t + i, 'sit', m, hs=1.2 if m is PUSS else 1, mouth=.4 * sin(pi * cl((t - on_[i]) / .9)) if i < 3 else 0)
        b += shadow(x, 668, 150 * s, .22 * u) + (g(flat(jg, '#8d5a4a'), x + 20 * s, Y, s) if q < 1 else '') + (g(jg, x + 20 * s, Y - 14 * s * sin(pi * q), s, o=q) if q > .02 else ''); lab.append((n, x + 14 * s, Y - 332 * s - (28 if m is LION else 0) - (24 if i == 3 else 0), q))
    im = over(im, b); [T(im, n, x + (10 if i == 3 else 0), max(46, y), 52 if i < 3 else 38, q, BR_) for i, (n, x, y, q) in enumerate(lab)]
    for i in range(3):
        if lab[i][3] > .3: put(im, str(i + 1), RANK[i][2] + 10, 688, 38, lab[i][3], '#ffffff', '#c8553d')
    return im
def j_asia(t):
    a = t - at(1103, 0) + .4; b = ''.join(TUFT(x, y, s, '#b9b27c') for x, y, s in ((120, 610, .8), (1130, 616, .9))); im = over(view('steppe', .25 + .02 * a, 1, 1.05), b + ''.join(go(t + i, x0 + a * 74 * s / .8, y, s, m=OLDCAT, k=i, h=.75 + .1 * i, hs=(1, 1, 1.25)[i]) for i, (x0, y, s) in enumerate(((560, 604, .8), (160, 640, 1.05), (-60, 676, .5))))); T(im, 'אַסְיָה', 1040, 120, 88, ez(a, .8, 1.2), BR_); T(im, 'לִפְנֵי זְמַן רַב', 330, 100, 56, ez(a, .3, .7), '#1d4f7a'); return im
def j_cold(t):
    a = t - at(1103, 1) + Z; sh = 5 * sin(t * 46) * (a < 1.7) ; r = ez(a, 1.7, 1.9) * (1 - ez(a, 2.5, 2.7)); b = on(g(jag(t, 'sit', OLDCAT, h=mix(.7, .2, ez(a, .2, .6)) + .5 * r * sin(t * 24), shut=True if r > .3 else None, wide=.4), 0, 0, 1), 560 + sh + 6 * r * sin(t * 50), 668, 1.75, w=130)
    cap = 1 - ez(a, 1.75, 1.95); b += g('<path d="M-64 10C-60 -26 -30 -34 0 -34S60 -26 64 10C40 -4 20 12 0 2S-44 8 -64 10Z" fill="#fff"/>', 560 + 64 * 1.75 + sh, 668 - 266 * 1.75, 1.5 * cl(a / 1.0) + .01, o=cap) if cap > .02 else ''
    if r > 0: b += ''.join(f'<circle cx="{672+cos(i*.63)*(90+260*((a-1.7)*1.3)):.0f}" cy="{250+sin(i*.63)*(80+200*((a-1.7)*1.3)):.0f}" r="{12-i%4*2}" fill="#fff" opacity="{r:.2f}"/>' for i in range(14))
    return over(view('snow', .5, .9, 1.06), b + steam(t, 800, 340) + snowfall(t, 70))
def cat_(t, x, y, s=.42, f=1, w=True, m=OLDCAT, **k): return shadow(x, y + 2, 60 * s * 2) + g(jag(t, m=m, walk=t * 1.25 if w else None, **k), x, y, s, f)
SEAM = mp(190, 64)     # where the two continents were joined
def j_bridge(t):
    a = t - at(1103, 2) + Z; up = ez(a, .7, 2.3); im, tf = mapview((SEAM[0], SEAM[1] + 14, mix(2.6, 3.8, ez(a, 0, 1.6))), bridge=up); X, Y = tf(*mp(-172, 64)); im = over(im, waves(tf, t, ((186, 61), (191.5, 65.8), (193, 60.5), (189, 68.5), (180, 58.5), (198, 57)), 1 - up) + waves(tf, t + 1, ((176, 57), (196, 54.5)), up) + glow(X, Y, 150, 118, ez(a, 1.8, 2.3) * (1 - ez(a, 3.6, 4)) * (.75 + .25 * sin(t * 6))))
    T(im, 'אַסְיָה', 210, 250, 76, 1, BR_); T(im, 'אָמֶרִיקָה', 1060, 270, 76, 1, BR_); T(im, 'גֶּשֶׁר שֶׁל אֲדָמָה', X, 610, 62, ez(a, 1.9, 2.3), '#c8553d'); return stamp(im)
OVER = R_ASIA[::-1]
def j_cross(t):
    a = t - at(1103, 3) + Z; n = D_(1103, 3) + LONG.get((1103, 3), PAUSE) + .5; u = mix(.02, .9, ez(a, .1, n)); p = spline(OVER, u); im, tf = mapview((mix(p[0], SEAM[0] + 10, .35), mix(p[1], SEAM[1] + 20, .5), 2.7), bridge=1); r, e = route(OVER, u, tf); q = tf(*spline(OVER, max(0, u - .13))); im = over(im, waves(tf, t, ((176, 56), (196, 54), (186, 74))) + r + cat_(t + .4, q[0], q[1] + 20, .27, hs=1.25) + cat_(t, e[0] + 26, e[1] + 14, .44) + snowfall(t, 34)); return stamp(im)
def j_familiar(t):
    a = t - at(1104, 0) + .4; x = mix(180, 560, ez(a, -.3, 1.0)); st = a > 1.0; p = pop(t, at(1104, 0) + .75); b = shadow(x, 664, 260) + g(jag(t, m=OLDCAT, walk=x / (STRIDE * 1.6) if not st else None, h=mix(.75, .05, ez(a, .9, 1.2)), wide=ez(a, .9, 1.2), nod=-10 * sin(pi * ez(a, 1.0, 1.9)), mouth=.35 * ez(a, 1.0, 1.2)), x, 660, 1.6)
    return big(over(view('isthmus', .5, .8, 1.08), b + snowfall(t, 26)), p, 1040, 260, 230)
def two_ways(t, u1, u2, z=2.7, both=1):
    im, tf = mapview((SEAM[0] + 6, SEAM[1] + 26, z), bridge=1); r1, e1 = route(OVER, u1, tf, '#e08a1e'); o = lambda px, py: (tf(px, py)[0], tf(px, py)[1] + 34); r2, e2 = route(R_ASIA, u2, o); b = waves(tf, t, ((176, 56), (196, 54), (186, 74))) + r1 + r2
    if e2: b += shadow(e2[0], e2[1] + 34, 60) + g(camel(t, walk=t * 1.2 if 0 < u2 < 1 else 0), e2[0], e2[1] + 34, .3, -1)
    if e1 and both: b += cat_(t, e1[0], e1[1] - 4, .46, w=0 < u1 < 1)
    return over(im, b), tf
def j_camelway(t):
    a = t - at(1104, 1) + Z; n = D_(1104, 1) + D_(1104, 2) + LONG.get((1104, 1), PAUSE) + .6; im, tf = two_ways(t, 0, mix(.1, .9, ez(a, .2, n))); q = ez(t, at(1104, 2) - .1, at(1104, 2) + .3); T(im, 'אָמֶרִיקָה', 1050, 520, 70, 1, BR_); T(im, 'אַסְיָה', 200, 520, 70, 1, BR_)
    if q > 0: im = over(im, f'<g opacity="{q:.2f}"><path d="M900 616H400" stroke="#fff" stroke-width="34" stroke-linecap="round"/><path d="M{900} 616H{mix(860,400,q):.0f}" stroke="#d2452f" stroke-width="20" stroke-linecap="round"/><path d="M{mix(870,420,q):.0f} 584L{mix(810,350,q):.0f} 616L{mix(870,420,q):.0f} 648Z" fill="#d2452f" stroke="#fff" stroke-width="7" stroke-linejoin="round"/></g>')
    return stamp(im)
turned = lambda q: max(.08, abs(cos(pi * q)))       # turning round, seen as a narrowing and a widening
def j_meet(t):
    """The two walk towards each other on the same bridge, pass, turn round and wave. It never happened: each has its own clock."""
    a = t - at(1104, 3) + .9; X, Y = mix(-170, 880, ez(a, 0, 3.6)), mix(1430, 330, ez(a, 0, 3.6)); q = ez(a, 3.5, 4.1); up = ez(a, 4.1, 4.5); hop_ = 16 * abs(sin(a * 5)) * up; s = 1.18; wide = lambda b, x, y: f'<g transform="translate({x:.1f} {y:.1f}) scale({turned(q):.3f} 1)">{b}</g>'
    ca = wide(g(camel(t, walk=a * 1.15 if a < 3.55 else 0, mouth=.7 * abs(sin(t * 7)) * (up > .5)), 0, 0, .66, -1 if q < .5 else 1), Y, 640 - hop_ * .5)
    ja = g(jag(t, m=OLDCAT, walk=X / (STRIDE * s), h=mix(.75, -.1, ez(a, 1.2, 1.9) * (1 - ez(a, 2.4, 3)))), 0, 0, s) if q < .5 else g(front(t, OLDCAT, wave=up, mouth=.7 * up), 0, 0, s * 1.05)
    im = over(view('isthmus', .5, .9, 1.02), shadow(Y, 643, 130) + ca + shadow(X, 692, 200) + wide(ja, X, 690 - hop_) + snowfall(t, 24) + clockface(690, 236, 1.05, 60 + t * 14, up) + clockface(1130, 420, 1.05, 230 + t * 14, up)); T(im, 'בִּזְמַנִּים שׁוֹנִים', 640, 76, 72, ez(a, .5, .9), '#c8553d'); return im
PATCH = ''.join(ros(x, y, r, i, GOLD, 2 if i in (0, 2, 5) else 1) for i, (x, y, r) in enumerate(((360, 300, 104), (690, 210, 88), (940, 420, 110), (620, 530, 96), (240, 590, 72), (1140, 150, 76), (110, 170, 70), (1200, 640, 70), (420, 60, 60), (860, 680, 60))))
def j_flowers(t):
    a = t - at(1105, 0) + .4; q = ez(a, D_(1105, 0) * .62, D_(1105, 0) * .62 + .5) ; b = PATCH + ''.join(g(flowr(r, c), x, y, pop(t, at(1105, 0) + D_(1105, 0) * .55 + i * .18) + .001, rot=8 * sin(t * 2 + i)) for i, (x, y, r, c) in enumerate(((500, 400, 92, '#e8517a'), (810, 316, 84, '#fff8ea'), (1100, 480, 90, '#b57edc'), (250, 420, 74, '#fff8ea')))); return over(view('coat', .5, .5, 1.05 + .02 * a), b)
def j_dots(t):
    a = t - at(1105, 1) + Z; z = mix(1.0, 1.9, ez(a, 0, 1.4)); c = (940, 420); f = lambda b: f'<g transform="translate(640 372) scale({z:.3f}) translate({-mix(640,c[0],ez(a,0,1.4)):.1f} {-mix(372,c[1],ez(a,0,1.4)):.1f})">{b}</g>'; o = ez(a, .9, 1.3) * (.7 + .3 * sin(t * 7)); return over(view('coat', .6, .5, 1.1 * mix(1, 1.6, ez(a, 0, 1.4))), f(PATCH) + f(glow(c[0], c[1], 54, 54, o)))
def j_own(t):
    a = t - at(1105, 2) + Z; b = ''
    for i, (x, m) in enumerate(((210, GOLD), (640, MUM), (1070, CUB))):
        p = pop(t, at(1105, 2) + .2 + i * .5); b += on(front(t + i * .7, m, k=i * 5 + 1, h=(.5, 0, -.5)[i] * (1 - ez(a, 2.2, 2.6)), mouth=.4 * (i == 1)), x, 690, 1.12, w=120)
        if p > .03: b += g(f'<circle r="104" fill="#fff" stroke="#c29a4b" stroke-width="9"/><circle r="94" fill="{m["c"]}"/>' + ''.join(ros(X, Y, r, i * 7 + j * 3 + 1, m, 1 + (i + j) % 3) for j, (X, Y, r) in enumerate(((((-34, -30, 34), (40, -14, 28), (-10, 46, 30), (56, 48, 18))), ((0, -44, 30), (-46, 16, 32), (44, 26, 34), (-2, 66, 17)), ((-42, -8, 30), (22, -46, 28), (34, 28, 36), (-26, 56, 20)))[i])), x, 148, .98 * p)
    return over(view('rain', .5, .9, 1.1), b)
def j_dapple(t):
    a = t - at(1105, 3) + Z; T0 = at(1105, 4); q = ez(t, at(1105, 3) + 1.0, T0 + .6); wk = a < 1.35; x = mix(380, 640, ez(a, -.6, 1.4)); ly = ez(a, 1.35, 2.0); im = Image.blend(view('rain', .5, .9, 1.15), view('glade', .5, .9, 1.15), .25 + .75 * ez(a, .2, 1.8)); s = 1.6; lt = ('#f0c255', '#4a4420'); back = dapple(t, 110, .8, 7, *lt, 330, 720)
    m = tint(GOLD, '#a08f3c', .5 * q); eye = pop(t, T0 + D_(1105, 4) + .2); sh = True if q > .5 and eye < .4 else None
    body = g(jag(t, m=m, walk=x / (STRIDE * s)) if wk else jag(t, between('stand', 'lie', ly), m, shut=sh, tail=1.6 if eye else .3, h=mix(.75, .2, ly)), x, 664, s)
    im = over(im, ''.join(g('<circle cx="-60" cy="-40" r="70" fill="#5d7036"/><circle cx="50" cy="-60" r="86" fill="#667a3a"/><circle cx="130" cy="-30" r="60" fill="#566930"/>', X, 600, S, o=ez(a, .4, 1.6) + .001) for X, S in ((120, 1.3), (430, 1.0), (760, 1.5), (1130, 1.35))) + back + shadow(x, 668, 260, .2 * (1 - q)) + g(body, 0, 0, 1, o=1 - .16 * q) + dapple(t, 110, .7 * q * (1 - .4 * ez(eye, .3, 1)), 60, *lt, 325, 710) + ''.join(leaf(X, Y, S, r + 2 * sin(t * 1.4 + X), i) for X, Y, S, r, i in ((90, 760, .9, 20, 0), (250, 780, .8, -14, 3), (1010, 780, .8, 14, 1), (1190, 760, .95, -20, 2)))); return big(im, pop(t, T0 + .3) * (1 - ez(t, T0 + D_(1105, 4), T0 + D_(1105, 4) + .2)), 640, 190, 150)
def j_puss(t):
    a = t - at(1106, 0) + .4; x = mix(180, 372, ez(a, -.2, 1.1)); u = ez(a, 1.9, 2.25); s = 1.15; jump = 130 * sin(pi * cl((a - 1.95) / .55)); touch = ez(a, 1.15, 1.45) * (1 - ez(a, 1.75, 1.85)); X = x - 150 * u
    b = '<ellipse cx="800" cy="668" rx="230" ry="34" fill="#7fc6dc"/><ellipse cx="780" cy="662" rx="180" ry="20" fill="#b5e2ee"/>' + ''.join(f'<ellipse cx="650" cy="664" rx="{40+110*v:.0f}" ry="{7+15*v:.0f}" fill="none" stroke="#fff" stroke-width="5" opacity="{(1-v)*(a>1.3):.2f}"/>' for v in (((a - 1.3) * .9 + i / 2) % 1 for i in range(2)))
    arch = ([-100, -84, -26, 34, 70, 92], [-150, -166, -206, -196, -160, -150], [38, 48, 48, 50, 46, 40], [(-70, 0, 0), (-40, -2, 0), (46, 0, 0), (74, -2, 0)], (30, -30), [(-6, -8), (-34, -40), (-50, -90), (-46, -140), (-60, -190)])
    j = jag(t, m=PUSS, walk=x / (STRIDE * s), hs=1.2) if a < 1.05 else jag(t, between('stand', 'crouch', .4), PUSS, front=(120 + 90 * touch, -30 * sin(pi * touch), 0), hs=1.2, up=-1) if a < 1.9 else jag(t, between('stand', arch, u), PUSS, hs=1.2, wide=1, ear=1, mouth=.5 * (a < 3), h=.6)
    b += shadow(X, 672, 180 * (1 - .4 * jump / 130)) + g(j, X, 668 - jump, s)
    if a > 2.1: b += ''.join(f'<path d="M{690+d*46} {640-abs(d)*8}q{d*14} -34 {d*30} -20" stroke="#9fd6e8" stroke-width="9" fill="none" stroke-linecap="round" opacity="{1-ez(a,2.3,2.8):.2f}"/>' for d in (-2, -1, 1, 2)) + g(big_mark(0, 0), X + 270, 300, 1.2)
    return over(view('yard', .5, .9, 1.05), b)
POOL = 520
def j_jump(t):
    a = t - at(1106, 1) + Z; c = 1.25; u = cl((a - c) / .85); s = 1.25; b0 = '<path d="M-20 560C160 540 330 552 420 580C470 600 470 640 440 740H-20Z" fill="#7dc26a"/><path d="M-20 610C140 596 300 604 440 640V740H-20Z" fill="#8a6a42"/>' + frond(60, 580, .4, -20) + frond(76, 580, .4, 20, '#4c9b50')
    if a < c: y, r = 562, 0; p = between('stand', 'crouch', ez(a, .2, .7)); x = 230; w = 10 * sin(t * 14) * ez(a, .7, .9); j = g(jag(t, p, wide=.6), x + w * .4, y, s)
    elif u < 1: x, y = mix(230, 850, u), mix(562, 690, u * u) - 240 * 4 * u * (1 - u) * .8; r = mix(-20, 34, u); j = g(jag(t, between('crouch', 'leap', ez(u, 0, .25)) if u < .6 else between('leap', 'land', ez(u, .6, 1)), mouth=.7), x, y, s, rot=r)
    else: v = a - c - .85; x = 850 + 60 * ez(v, 0, 1); y = mix(860, 716, ez(v, .25, .8)) + 5 * sin(t * 3); j = g(jag(t, 'stand', walk=t * 1.1, mouth=.6, shut=True if v < .7 else None, h=.3), x, y, s)
    sp = splash(850, 560, t, 2.0) + splash(760, 570, t + .3, 1.5) + splash(950, 570, t + .5, 1.6) if 1 <= u and a < c + 1.75 else ''; return over(view('stream', .45, .85, 1.0), (j if u >= .55 else '') + sp + sea(560, t, '#3fa3ba', .84, 7, 170) + b0 + (j if u < .55 else '') + (''.join(f'<ellipse cx="{x:.0f}" cy="572" rx="{150+90*v:.0f}" ry="{14+8*v:.0f}" fill="none" stroke="#fff" stroke-width="6" opacity="{(1-v)*.8:.2f}"/>' for v in ((t * .7 + i / 2) % 1 for i in range(2))) if u >= 1 else ''))
def swimmer(t, x, y, s, **k):
    """Half in the water: the head and back above, the legs working below."""
    F_ = [(-104 + 34 * sin(t * 5 + o), 4 + 18 * cos(t * 5 + o), 30) for o in (0, pi)] + [(112 + 44 * sin(t * 5 + o), -8 + 26 * cos(t * 5 + o), 20 - 30 * sin(t * 5 + o)) for o in (pi / 2, 3 * pi / 2)]; P = POSE['stand']; Y = [y_ + d + 5 * sin(t * 2.5) for y_, d in zip(P[1], (26, 18, 8, 0, -4, -8))]; return g(jag(t, (P[0], Y, P[2], F_, (34, -36), [(-6, -8), (-70, 0), (-130, -10), (-180, -4), (-230, -18)]), tail=1.8, **k), x, y, s)
def j_swim(t):
    a = t - at(1106, 2) + Z; x = 260 + 150 * a; y0 = 300; im = view('below', .3 + .05 * a, .7, 1.1).copy(); im.paste(view('stream', .3 + .05 * a, 0, 1.3).crop((0, 60, W, y0 + 60)), (0, 0)); s = 1.5; w = f'<path d="M0 {y0}' + ''.join(f'L{X} {y0+8*sin(X/60+t*2.2):.1f}' for X in range(0, W + 21, 20)) + f'V{H}H0Z" fill="#8fd6cf" opacity=".34"/><path d="M0 {y0}' + ''.join(f'L{X} {y0+8*sin(X/60+t*2.2):.1f}' for X in range(0, W + 21, 20)) + '" stroke="#fff" stroke-width="7" fill="none" opacity=".85"/>'
    fs = ''.join(g(fish(t + i, *(('#f2b632', '#c98a1c'), ('#e0654f', '#93403f'), ('#7fb7e0', '#4a86b5'))[i % 3]), 900 + 90 * (i % 3) + a * 60 + 20 * sin(t + i), 500 + i * 34 + 10 * sin(t * 2 + i), .9 + .15 * (i % 2)) for i in range(5)); return over(im, fs + swimmer(t, x, y0 + 214, s, h=.8, mouth=.2) + w + bubbles(t, x + 120, 640, 7, 260) + f'<path d="M{x+300:.0f} {y0-6}q40 -26 90 -6M{x-240:.0f} {y0-2}q-60 -20 -110 0" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8"/>')
def j_fish(t):
    a = t - at(1106, 3) + Z; n = D_(1106, 3); s0 = n * .5; x = 250 + 120 * min(a, s0 + 1.2); y0 = 330; got = a > s0 + .55; im = view('below', .5 + .04 * a, .7, 1.1).copy(); im.paste(view('stream', .5 + .04 * a, 0, 1.3).crop((0, 30, W, y0 + 30)), (0, 0)); s = 1.45; dv = sin(pi * cl((a - s0) / 1.0)); hx, hy = x + 170 * s, y0 + 200 - 200 * s + 90 * dv
    wv = lambda: 'M0 ' + str(y0) + ''.join(f'L{X} {y0+8*sin(X/60+t*2.2):.1f}' for X in range(0, W + 21, 20)); b = ''
    for i in range(8):        # they scatter in every direction when he comes near
        X, Y = 760 + (i * 97) % 300, 430 + (i * 53) % 230; e = ez(a, s0 - .5 + i * .05, s0 + .7 + i * .05); q = i * .8 - 1.1; b += g(fish(t * (1 + e) + i, *(('#f2b632', '#c98a1c'), ('#e0654f', '#93403f'), ('#7fb7e0', '#4a86b5'))[i % 3]), X + 14 * sin(t * 2 + i) + 640 * e * cos(q), max(y0 + 44, Y + 8 * sin(t * 3 + i) + 420 * e * abs(sin(q))), 1.0, 1 if cos(q) > 0 or e < .05 else -1)
    m = swimmer(t, x, y0 + 200 + 90 * dv, s, h=.6 if not got else .35, mouth=.9 * dv * (not got), wide=.4)
    if got: m += g(fish(t, '#e0654f', '#93403f'), hx + 24, hy + 34, 1.35, rot=6 * sin(t * 8))
    im = over(im, b + m + f'<path d="{wv()}V{H}H0Z" fill="#8fd6cf" opacity=".3"/><path d="{wv()}" stroke="#fff" stroke-width="7" fill="none" opacity=".85"/>' + bubbles(t, x + 200, 660, 8, 300) + (splash(x + 250, y0, t, 1.3) if s0 + .4 < a < s0 + 1.5 else '')); return im
def j_mum(t):
    a = t - at(1107, 0) + .4; j = 24 * abs(sin(t * 5)); c = g(fly(t), 930 + 40 * sin(t * 1.7), 330 + 30 * sin(t * 2.3), .6); return over(view('rain', .4, .9, 1.12), on(jag(t, 'lie', MUM, h=.55, tail=1.8, nod=4 * sin(t * 1.3), look=.6), 420, 664, 1.6, w=200) + on(front(t, CUB, hs=1.28, wave=.6 + .4 * sin(t * 5), up=1, mouth=.5), 910, 672 - j, .72, w=110) + on(jag(t, 'crouch', CUB, hs=1.3, tail=3, k=4, wide=.5), 330, 664 - 1.6 * 96, .5, w=1) + c + heart_(640, 190 - 10 * sin(t * 2), .8 * pop(t, at(1107, 0) + .9)))
def j_years(t):
    a = t - at(1107, 0) - D_(1107, 0) * .54; T1 = at(1107, 1); q = .7 * ez(a, .1, 1.4) + .3 * ez(t, T1 + .1, T1 + 1.0); s = mix(.46, 1.02, q); b = shadow(430, 664, 130) + g(front(t, MUM, h=.35, look=.6, up=-.4 + .6 * q), 430, 660, 1.45) + on(front(t + 1, tint(CUB, GOLD, q), hs=mix(1.34, 1.06, q), h=-.35, k=4, mouth=.4), 850, 664, s * 1.35, w=110)
    im = over(view('rain', .4, .9, 1.12), b + g(wheel_(q), 1120, 170)); T(im, 'שָׁנָה וָחֵצִי', 640, 80, 70, ez(a, .5, .9) * (1 - ez(t, T1, T1 + .25)), BR_); T(im, 'שְׁנָתַיִם', 640, 80, 76, ez(t, T1 + .15, T1 + .45), BR_); return im
def wheel_(q):
    """A round calendar: it fills in once for a year, and then again."""
    v = q / .7 * 1.5 if q <= .7 else 1.5 + (q - .7) / .3 * .5; o = '<circle r="96" fill="#fff8ea" stroke="#c29a4b" stroke-width="9"/>'
    for k, c in ((0, '#8cc152'), (1, '#f2a62e')):
        u = cl(v - k)
        if u > .01: r = 82 - k * 26; o += f'<circle r="{r}" fill="{c}"/>' if u > .995 else f'<path d="M0 0V{-r}A{r} {r} 0 {int(u>.5)} 1 {r*sin(2*pi*u):.1f} {-r*cos(2*pi*u):.1f}Z" fill="{c}"/>'
    return o + ''.join(f'<path d="M0 -92V-80" stroke="#7a3b10" stroke-width="5" transform="rotate({i*30})"/>' for i in range(12)) + '<circle r="10" fill="#7a3b10"/>'
def j_sneak(t):
    a, T1 = t - at(1107, 2) + Z, at(1107, 3); L = D_(1107, 3); T2 = T1 + L + .1; run = min(t, T2) - at(1107, 2) + Z; d = 60 * run; fr = t > T2; q = pop(t, T2); im = view('rain', .25 + .012 * run * 2, .92, 1.08); b = ''; X = (600 + d, 285 + d, 10 + d); sh = 3 * sin(t * 50) * (T2 < t < T2 + .4)
    b += g('<path d="M-110 -4L-20 -10L40 2L120 -8" stroke="#6b4a2c" stroke-width="17" fill="none" stroke-linecap="round"/>' if not fr else '<path d="M-110 -4L-20 -12L6 -40M16 -32L40 0L120 -8" stroke="#6b4a2c" stroke-width="17" fill="none" stroke-linecap="round"/>', 10 + 60 * (T2 - at(1107, 2) + Z) + 62, 690)
    b += shadow(X[0], 648, 230) + g(jag(t, 'stalk' if not fr else gait('stalk', X[0] / (STRIDE * 1.12)), MUM, walk=X[0] / (STRIDE * 1.12) if not fr else None, h=.8 if not fr else mix(.8, -.9, ez(t, T2 + .5, T2 + .8)), look=0 if not fr else -1, wide=.6 * fr, ear=-.2), X[0], 645, 1.12)
    for i, (x, k) in enumerate(((X[1], 2), (X[2], 4))): s = .6; me = i == 1; b += shadow(x, 688, 130) + g(jag(t + i, 'stalk' if not fr else gait('stalk', x / (STRIDE * s)), CUB, walk=x / (STRIDE * s) if not fr else None, hs=1.3, k=k, wide=fr, ear=.9 * fr * me, look=(.6 if not me else 0) * (not fr) - (.9 if fr and not me else 0), h=.75 if not fr else (.1 if me else -.6), mouth=.3 * (fr and me)), x + sh * me, 685 - 14 * sin(pi * cl((t - T2) / .3)) * me, s)
    if fr: b += burst(X[2] + 62, 686, .55 * min(1, q)) + ''.join(g(toucan(t + i, 1, .5), 700 + i * 130 + 230 * (t - T2), 300 - i * 60 - 170 * (t - T2), .55) for i in range(2))
    b += ''.join(leaf(x, 770, .62, r + 2 * sin(t * 1.4 + x), i) for x, r, i in ((-10, 24, 0), (1190, -10, 3), (1250, -18, 2))); im = over(im, b)
    if fr: T(im, 'קְרָאק!', 380, 330, max(8, int(120 * q)), 1, '#d2452f')
    return im
BEAM = lambda o: f'<path d="M700 -20H1010L960 720H560Z" fill="#ffe9a0" opacity="{o:.2f}"/><path d="M780 -20H930L880 720H660Z" fill="#fff3c0" opacity="{o*.7:.2f}"/><ellipse cx="760" cy="668" rx="230" ry="26" fill="#ffe9a0" opacity="{o*1.2:.2f}"/>'
MOTES = lambda t: ''.join(f'<circle cx="{620+rnd_(i)*320+14*sin(t+i):.0f}" cy="{(rnd_(i+40)*640-t*16)%640+20:.0f}" r="{2+i%3}" fill="#fffbe0" opacity="{.4+.3*sin(t*2+i):.2f}"/>' for i in range(22))
def j_black(t):
    a, T1 = t - at(1108, 0) + .4, at(1108, 1); x = mix(40, 330, ez(a, -.2, T1 - at(1108, 0) + .2)) + 400 * ez(t, T1 + .1, T1 + D_(1108, 1) + .5); q = ez(x, 430, 720); m = black(q); s = 1.6; mv = t < T1 + D_(1108, 1) + .45; im = view('shade', .5, .9, 1.08); im = over(im, BEAM(.42) + shadow(x, 668, 270, .4) + g(jag(t, m=m, walk=x / (STRIDE * s) if mv else None, h=.75, k=3), x, 664, s) + BEAM(.1) + MOTES(t)); return im
def j_black2(t):
    a = t - at(1108, 2) + Z; q = .55 + .45 * ez(a, .1, 1.0); s = 1.5; b = shadow(420, 684, 150, .4) + g(front(t, black(q), k=3, h=.5 * ez(a, 1.7, 2.1), look=ez(a, 1.7, 2.1), mouth=.3 * ez(a, 1.8, 2.2)), 420, 680, s) + shadow(870, 684, 150, .4) + g(front(t + .8, GOLD, k=3, h=-.5 * ez(a, 1.7, 2.1), look=-ez(a, 1.7, 2.1), mouth=.3 * ez(a, 1.8, 2.2)), 870, 680, s)
    o = ez(a, .8, 1.2) * (.75 + .25 * sin(t * 6)); b += ''.join(glow(X, 680 - 46 * s, 74, 78, o) for X in (420 - 66 * s, 420 + 66 * s, 870 - 66 * s, 870 + 66 * s)); return over(view('rain', .5, .9, 1.15), b + MOTES(t))
def j_vista(t):
    a = t - at(1109, 0) + .4; b = ''.join(g(toucan(t + i, 1), 1360 - 150 * a - i * 130, 150 + i * 54 + 20 * sin(t * 2 + i), .5, -1) for i in range(3)) + '<path d="M-20 740V520C60 470 260 460 400 490C500 512 540 580 560 740Z" fill="#8a8f86"/><path d="M-20 520C60 470 260 460 400 490C500 512 520 540 530 566C380 520 160 520 -20 560Z" fill="#a4aa9e"/>' + shadow(270, 506, 170) + g(jag(t, 'sit', h=mix(.9, .3, ez(a, 2.6, 3)), tail=1.6), 250, 504, 1.35) + leaf(30, 760, .8, 24, 0) + leaf(560, 780, .7, -10, 3); im = over(view('vista', .5 + .02 * a, .9, 1.03), b); return im
def j_guard(t):
    a = t - at(1109, 1) + Z; q = ez(a, .5, 2.0); w = (108 + 8 * sin(t * 4), 60); can = g('<path d="M-22 0V-30H22V0Z" fill="#4a86b5"/><path d="M20 -8L46 -30" stroke="#4a86b5" stroke-width="9" stroke-linecap="round"/><path d="M-14 -30C-14 -48 14 -48 14 -30" stroke="#35658c" stroke-width="6" fill="none"/>', *HAND(w[0]), rot=22)
    drops = ''.join(f'<path d="M0 0q-6 10 0 14q6 -4 0 -14Z" fill="#6fc4e0" transform="translate({520+i*13-18*((t*1.6+i*.3)%1):.0f} {486+130*((t*1.6+i*.3)%1):.0f})"/>' for i in range(5)); b = on(jag(t, 'sit', h=-.2, mouth=.35, look=-1, tail=1.6), 965, 664, 1.35, -1, w=130) + g('<path d="M-46 0C-40 -20 40 -20 46 0Z" fill="#7b5129"/>', 560, 672, 1.4) + g(tree(0, 0, 1, '#3f8f4b'), 560, 660, mix(.22, 1.05, q)) + on(person(t, 0, w, **TO[3]) + can, 370, 670, 1.5, w=60) + on(person(t + 1, 0, (92 + 20 * sin(t * 5), 60), **TO[2]), 190, 676, 1.3, w=60) + (drops if a < 2.4 else '')
    b += ''.join(heart_(x, 220 - 26 * ((a * .5 + k * .3) % 1), .7 * pop(t, at(1109, 1) + D_(1109, 1) * .5 + k * .2)) for k, x in enumerate((720, 800, 1190))); return over(view('rain', .5, .92, 1.1), b)
def j_bye(t):
    a = t - at(1109, 2) + Z; im = over(view('rain', .5, .9, 1.1), on(front(t, wave=ez(a, .1, .5) + .001, mouth=.7 * ez(a, .1, .5)), 640, 690, 1.55, w=120) + on(front(t + .6, CUB, hs=1.28, wave=ez(a, .4, .8) + .001, k=5, mouth=.6), 1010, 696, .9, w=110) + on(front(t + 1.1, CUB, hs=1.28, wave=ez(a, .6, 1.) + .001, k=2, mouth=.6), 270, 696, .9, w=110)); T(im, 'לְהִתְרָאוֹת!', 640, 90, 92, ez(a, .2, .6), '#c8553d'); return im
def j_quiet(t):
    """He steps back among the leaves; the last thing we see is a wink."""
    a = t - at(1109, 3) + Z; c = ez(a, .3, 1.9); d = ez(a, 1.2, 2.4); T1 = END - 2.4; w = 1. if T1 < t < T1 + .8 else 0.; m = tint(GOLD, '#1d4a30', d) | ({'e': '#ffe06a', 'W': '#ffe06a'} if d > .4 else {}); im = Image.blend(view('rain', .5, .8, 1.1), view('shade', .5, .8, 1.1), .72 * d); s = mix(1.55, 2.0, c); j = front(t, m, wink=w, look=.6 * sin(a * 1.6) * (a < 3), mouth=.3 * (1 - d), tail=1 - d)
    im = over(im, shadow(640, 704, 200, .25 * (1 - d)) + g(j, 640, mix(690, 716, c), s) + curtain(t, 1 - c, .7)); return im
Z = .35
SHOTS = [(0, j_title), (at(1101, 0) - .3, j_hello), (at(1101, 1) - Z, j_map), (at(1101, 2) - Z, j_hide), (at(1102, 0) - .4, j_big), (at(1102, 1) - Z, j_rank), (at(1103, 0) - .4, j_asia), (at(1103, 1) - Z, j_cold), (at(1103, 2) - Z, j_bridge), (at(1103, 3) - Z, j_cross), (at(1104, 0) - .4, j_familiar), (at(1104, 1) - Z, j_camelway), (at(1104, 3) - .9, j_meet), (at(1105, 0) - .4, j_flowers), (at(1105, 1) - Z, j_dots), (at(1105, 2) - Z, j_own), (at(1105, 3) - Z, j_dapple), (at(1106, 0) - .4, j_puss), (at(1106, 1) - Z, j_jump), (at(1106, 2) - Z, j_swim), (at(1106, 3) - Z, j_fish), (at(1107, 0) - .4, j_mum), (at(1107, 0) + D_(1107, 0) * .54, j_years), (at(1107, 2) - Z, j_sneak), (at(1108, 0) - .4, j_black), (at(1108, 2) - Z, j_black2), (at(1109, 0) - .4, j_vista), (at(1109, 1) - Z, j_guard), (at(1109, 2) - Z, j_bye), (at(1109, 3) - Z, j_quiet)]
# ---- pictures for the page. A card of js/pairs.js is 300 x 300: the coat fills it, and its owner looks out of a round window in the corner.
def zebra():
    st = lambda d, w=9: f'<path d="{d}" stroke="#2b2a30" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    return '<path d="M-34 -48C-52 -70 -50 -92 -40 -98C-24 -92 -18 -72 -18 -56ZM34 -48C52 -70 50 -92 40 -98C24 -92 18 -72 18 -56Z" fill="#fff" stroke="#2b2a30" stroke-width="5"/><path d="M-12 -52C-16 -96 -6 -104 0 -104S16 -96 12 -52Z" fill="#2b2a30"/><path d="M-44 -30C-46 -66 46 -66 44 -30C42 4 34 30 32 54C30 86 -30 86 -32 54C-34 30 -42 4 -44 -30Z" fill="#fff" stroke="#d9d6de" stroke-width="3"/>' + st('M-9 -54L-4 -28M9 -54L4 -28M-26 -48L-12 -22M26 -48L12 -22M-41 -8L-24 -2M41 -8L24 -2M-38 12L-20 14M38 12L20 14M-34 30L-18 29M34 30L18 29') + '<path d="M-33 52C-34 88 34 88 33 52C20 40 -20 40 -33 52Z" fill="#4a4650"/><circle cx="-12" cy="58" r="4.5" fill="#1d1b20"/><circle cx="12" cy="58" r="4.5" fill="#1d1b20"/><path d="M-13 71q13 8 26 0" stroke="#1d1b20" stroke-width="4" fill="none" stroke-linecap="round"/>' + eyes(-27, -20, 7, 1) + eyes(27, -20, 7, 1)
def giraffe():
    return '<path d="M-20 -52L-24 -92M20 -52L24 -92" stroke="#c98a3c" stroke-width="11" stroke-linecap="round"/><circle cx="-24" cy="-95" r="10" fill="#5b3a22"/><circle cx="24" cy="-95" r="10" fill="#5b3a22"/><path d="M-34 -40C-70 -66 -88 -50 -90 -38C-76 -24 -52 -22 -36 -24ZM34 -40C70 -66 88 -50 90 -38C76 -24 52 -22 36 -24Z" fill="#edc06a"/><path d="M-42 -26C-44 -66 44 -66 42 -26C40 4 32 24 36 48C36 84 -36 84 -36 48C-32 24 -40 4 -42 -26Z" fill="#f2cb7c"/><path d="M-8 -52L12 -54L16 -38L0 -30L-12 -38ZM-34 -2L-20 -6L-16 10L-30 14ZM34 -2L20 -6L16 10L30 14Z" fill="#a9622c"/><path d="M-37 46C-38 86 38 86 37 46C22 32 -22 32 -37 46Z" fill="#fbe6bd"/><path d="M-13 50v5M13 50v5" stroke="#7a4a20" stroke-width="7" stroke-linecap="round"/><path d="M-16 66q16 10 32 0" stroke="#7a4a20" stroke-width="4.500" fill="none" stroke-linecap="round"/>' + eyes(-28, -20, 7.5, 1) + eyes(28, -20, 7.5, 1)
def ladybug():
    return '<path d="M-40 -10L-66 -26M-44 16L-72 16M-38 42L-60 60M40 -10L66 -26M44 16L72 16M38 42L60 60" stroke="#26232a" stroke-width="7" stroke-linecap="round"/><path d="M-14 -64C-20 -84 -30 -90 -36 -90M14 -64C20 -84 30 -90 36 -90" stroke="#26232a" stroke-width="5" fill="none" stroke-linecap="round"/><circle cy="-42" r="30" fill="#26232a"/><path d="M0 -38C-58 -38 -60 72 0 74C60 72 58 -38 0 -38Z" fill="#dd3b32"/><path d="M0 -38V74" stroke="#26232a" stroke-width="5"/><circle cx="-24" cy="-6" r="10" fill="#26232a"/><circle cx="24" cy="-6" r="10" fill="#26232a"/><circle cx="-22" cy="34" r="11" fill="#26232a"/><circle cx="22" cy="34" r="11" fill="#26232a"/>' + ''.join(f'<circle cx="{x}" cy="-52" r="8.500" fill="#fff"/><circle cx="{x*.9:.0f}" cy="-54" r="4.500" fill="#26232a"/>' for x in (-13, 13))
def peahead():
    return ''.join(f'<path d="M4 -46L{x} {y}" stroke="#1f5f8a" stroke-width="4"/><circle cx="{x}" cy="{y}" r="8" fill="#2f9f8a"/>' for x, y in ((-34, -84), (-15, -94), (6, -97), (27, -92))) + '<path d="M-34 90C-40 30 -40 -10 -34 -24C-26 -56 34 -58 42 -22C46 0 30 14 26 34C22 60 34 74 40 90Z" fill="#2272b8"/><path d="M36 -30L74 -14L36 -4Z" fill="#8f8a80"/><path d="M2 -28C14 -40 32 -38 38 -28M4 -6C14 2 28 2 36 -4" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>' + eyes(20, -18, 7.5, 1)
def plume(x, y, s): return g(''.join(f'<path d="M0 {60-i*3}Q{k*(40+i*3)} {30-i*14} {k*(78-abs(i-4)*7)} {8-i*19}" stroke="{("#2f8f6a","#53b07a")[i%2]}" stroke-width="8" fill="none" stroke-linecap="round"/>' for i in range(9) for k in (-1, 1)) + '<path d="M0 0V150" stroke="#c9b46a" stroke-width="8" stroke-linecap="round"/><path d="M0 54C-74 40 -72 -84 0 -112C72 -84 74 40 0 54Z" fill="#7fc25a"/><path d="M0 44C-56 32 -56 -66 0 -88C56 -66 56 32 0 44Z" fill="#c98a2c"/><path d="M0 36C-44 26 -42 -48 0 -64C42 -48 44 26 0 36Z" fill="#23b0b0"/><path d="M0 30C-32 22 -32 -34 -8 -36Q0 -18 8 -36C32 -34 32 22 0 30Z" fill="#1f2f7a"/>', x, y, s)
CARDS = {
 'jaguar': ('#eba943', ''.join(ros(x, y, r, i, GOLD, 1 + i % 2) for i, (x, y, r) in enumerate(((66, 70, 40), (172, 56, 36), (262, 92, 36), (110, 176, 42), (40, 256, 34), (150, 270, 32), (212, 160, 30), (262, 262, 36), (12, 146, 24)))), lambda: face(1, GOLD), .72, '#cfe8b8'),
 'tiger': ('#ee9038', ''.join(f'<path d="M{x0} {y}C{x0+k*60} {y-16} {x0+k*(w-60)} {y+30} {x0+k*w} {y+14+i%3*6}C{x0+k*(w-60)} {y+48} {x0+k*60} {y+22} {x0} {y+30}Z" fill="#33251f"/>' for i, (x0, y, k, w) in enumerate(((0, 8, 1, 170), (300, 34, -1, 180), (0, 78, 1, 200), (300, 104, -1, 150), (0, 148, 1, 160), (300, 170, -1, 190), (0, 214, 1, 190), (300, 236, -1, 160), (0, 272, 1, 150)))), lambda: face(1, TIGER), .72, '#d9efc4'),
 'zebra': ('#ffffff', ''.join(f'<path d="M{x} -10C{x+44} 60 {x-36} 130 {x+10} 190S{x-20} 270 {x+16} 312" stroke="#2b2a30" stroke-width="{24-i%2*6}" fill="none"/>' for i, x in enumerate(range(14, 330, 50))), zebra, .56, '#f7dfa0'),
 'giraffe': ('#fbe3ad', ''.join(f'<path d="{d}" fill="#b5692f" stroke="#b5692f" stroke-width="10" stroke-linejoin="round"/>' for d in ('M8 8H72L82 58L44 84L8 66Z', 'M98 8H178L190 46L142 80L104 58Z', 'M206 8H292V62L246 78L214 48Z', 'M8 92L40 108L52 164L8 178Z', 'M66 100L100 82L142 104L136 158L76 164Z', 'M164 98L204 74L236 98L228 152L160 156Z', 'M260 100L292 86V166L252 158Z', 'M8 202L58 188L82 226L62 292H8Z', 'M86 188L150 182L168 222L132 256L104 232Z', 'M180 178L244 176L258 214L220 246L190 226Z', 'M86 262L104 254L134 280L128 292H82ZM154 272L190 246L232 266L236 292H152Z', 'M276 190L292 186V292H258L246 254Z')), giraffe, .56, '#bfe6f5'),
 'ladybug': ('#dd3b32', '<path d="M150 -4V304" stroke="#26232a" stroke-width="12"/><path d="M26 90C26 50 54 24 90 20" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".45"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#26232a"/>' for x, y, r in ((76, 92, 32), (222, 66, 32), (54, 196, 30), (120, 262, 24), (244, 170, 34), (112, 168, 18))), ladybug, .6, '#cfe8b8'),
 'peacock': ('#d9f0c8', plume(150, 150, 1.42) + plume(10, 236, .62) + plume(286, 60, .56), peahead, .58, '#fff0c0')}
def card(n):
    c, pat, who, s, o = CARDS[n]; y = {'zebra': 6, 'giraffe': 6, 'peacock': 4}.get(n, 2)
    return alone(300, 300, f'<clipPath id="a"><rect width="300" height="300" rx="28"/></clipPath><clipPath id="b"><circle cx="224" cy="224" r="62"/></clipPath><g clip-path="url(#a)"><rect width="300" height="300" fill="{c}"/>{pat}</g><circle cx="224" cy="224" r="70" fill="#fff"/><circle cx="224" cy="224" r="62" fill="{o}"/><g clip-path="url(#b)">{g(who(), 224, 224 + y, s)}</g>')
def back():
    return alone(300, 300, '<clipPath id="a"><rect width="300" height="300" rx="28"/></clipPath><g clip-path="url(#a)"><rect width="300" height="300" fill="#2f7a45"/>' + ''.join(leaf(150 + 48 * cos(q * pi / 6), 150 + 48 * sin(q * pi / 6), (.3, .4)[q % 2], q * 30 + 90, (0, 1, 3)[q % 3]) for q in range(12)) + '</g><rect x="7" y="7" width="286" height="286" rx="23" fill="none" stroke="#fff3d6" stroke-width="6"/><circle cx="150" cy="150" r="66" fill="#fff3d6"/><path d="M150 134C178 134 194 164 184 180C174 194 164 184 150 184S126 194 116 180C106 164 122 134 150 134Z" fill="#c8553d"/>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="11" ry="15" fill="#c8553d" transform="rotate({r} {x} {y})"/>' for x, y, r in ((106, 138, -30), (132, 114, -10), (168, 114, 10), (194, 138, 30))))
def seam():
    """The north of the map around the land bridge as a small drawing: 800 x 600."""
    k = 6.2; f = lambda lo, la: (((lo + 25) % 360 - 140) * k, 60 + (80 - la) * k * 1.7); o = ''
    for ft in json.load(open('map/land50.json'))['features']:
        c = ft['geometry']['coordinates']
        for p in ([c] if ft['geometry']['type'] == 'Polygon' else c):
            r = p[0]; q, last = [], None
            for x, y in r:
                z = f(x, y); z = (cl(z[0], -60, 860), cl(z[1], -60, 660))
                if last is None or math.hypot(z[0] - last[0], z[1] - last[1]) > 5: q.append(z); last = z
            if len(q) > 6 and max(x for x, _ in q) - min(x for x, _ in q) < 919: o += 'M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in q) + 'Z'
    b = poly([f(*p) for p in BRIDGE]); return f'<rect width="800" height="600" fill="{film.SEA}"/><defs><path id="land" d="{o}"/></defs><g fill="none" stroke="#a5d8ee" stroke-width="12" stroke-linejoin="round"><use href="#land"/></g><path d="{b}" fill="#cfd18a" stroke="#cfd18a" stroke-width="16" stroke-linejoin="round"/><g fill="{film.LAND}"><use href="#land"/></g>', f
def fingerprint(x, y, s):
    return g('<path d="M-84 20C-90 -80 -50 -120 0 -120S90 -80 84 20C80 90 50 124 0 124S-80 90 -84 20Z" fill="#fff8ea"/>' + ''.join(f'<path d="{d}" stroke="#7a5aa0" stroke-width="7.500" fill="none" stroke-linecap="round"/>' for d in ('M-64 40C-74 -60 -44 -98 0 -98S74 -60 64 40', 'M-46 72C-56 -40 -36 -76 0 -76S56 -40 46 72', 'M-28 90C-36 -20 -26 -54 0 -54S36 -20 28 90', 'M-10 98C-16 0 -14 -32 0 -32S16 0 10 60', 'M-60 66C-54 82 -48 90 -40 98M56 72C50 88 42 96 34 104')), x, y, s)
def art():
    A = HERE + '/../../assets/'; t = 1.0; mp_, f = seam(); way_ = [f(*p) for p in ((128, 62), (150, 65), (172, 65.5), (-172, 65), (-156, 64), (-138, 60), (-124, 55))]; ln, e = route(way_, .999, lambda x, y: (x, y)); wv = lambda y, c='#8fd6cf', o=.34: f'<path d="M0 {y}q50 -14 100 0t100 0t100 0t100 0t100 0t100 0t100 0t100 0V600H0Z" fill="{c}" opacity="{o}"/><path d="M0 {y}q50 -14 100 0t100 0t100 0t100 0t100 0t100 0t100 0t100 0" stroke="#fff" stroke-width="7" fill="none" opacity=".85"/>'
    P = {'jaguar': doc(1200, 800, 'rain', on(jag(t, tail=1.2), 556, 744, 1.86) + on(front(t, CUB, hs=1.28, wave=1, k=4, mouth=.6), 1062, 752, .74, w=110), 120),
         'fact-jaguar-biggest': doc(800, 600, 'rain', on(jag(t, 'sit'), 330, 566, 1.72, w=130) + on(jag(t, 'sit', PUSS, hs=1.2, up=1, look=-1, h=.6), 668, 572, .5, -1, w=130), 260),
         'fact-jaguar-bridge': alone(800, 600, mp_ + ln + shadow(430, 214, 100) + g(jag(t, m=OLDCAT, walk=.3), 420, 212, .66)),
         'fact-jaguar-spots': alone(800, 600, f'<rect width="800" height="600" fill="{GOLD["c"]}"/>' + ''.join(f'<path d="M{rnd_(i)*820-10:.0f} {rnd_(i+900)*620-20:.0f}q8 18 0 42" stroke="{("#db9634","#f3bb5e")[i%2]}" stroke-width="7" fill="none" stroke-linecap="round"/>' for i in range(110)) + ''.join(ros(x, y, r, i, GOLD, 1 + i % 2) for i, (x, y, r) in enumerate(((130, 130, 76), (330, 90, 62), (250, 300, 88), (90, 420, 66), (300, 510, 70), (480, 250, 54), (470, 440, 56), (560, 60, 50), (740, 60, 44), (10, 270, 40)))) + '<circle cx="640" cy="340" r="146" fill="#7fc6dc" stroke="#fff" stroke-width="12"/>' + fingerprint(640, 340, .98)),
         'fact-jaguar-swim': alone(800, 600, f'<g transform="translate(-60 -190) scale(.7)">{SCENES["stream"]}</g><g transform="translate(0 196)"><svg width="800" height="404" viewBox="100 250 1100 556">{SCENES["below"].replace(chr(34)+"s"+chr(34), chr(34)+"s2"+chr(34)).replace("url(#s)", "url(#s2)")}</svg></g>' + swimmer(t, 310, 380, 1.32, h=.7, mouth=.4) + ''.join(g(fish(t + i, *c), x, y, 1.15) for i, (x, y, c) in enumerate(((690, 330, ('#f2b632', '#c98a1c')), (610, 440, ('#e0654f', '#93403f')), (720, 500, ('#7fb7e0', '#4a86b5'))))) + wv(204)),
         'fact-jaguar-black': doc(800, 600, 'shade', f'<g transform="translate(-130 0) scale(.86)">{BEAM(.42)}</g>' + shadow(330, 566, 240, .4) + g(jag(t, m=black(.82), h=.6, k=3), 330, 562, 1.42), 260),
         'fact-jaguar-cubs': doc(800, 600, 'rain', on(jag(t, 'lie', MUM, h=.5), 290, 560, 1.36, w=190) + on(front(t, CUB, hs=1.28, h=-.3), 694, 566, .76, w=110) + on(jag(t, 'crouch', CUB, hs=1.3, k=4), 205, 560 - 1.36 * 96, .5, w=1), 260),
         **{f'jaguar-card-{n}': card(n) for n in CARDS}, 'jaguar-card-back': back()}
    P = {n: re.sub(r'(\d)\.0+(?=[^\d])', r'\1', s) for n, s in P.items()}      # 12.0 is 12
    for n, s in P.items(): open(A + n + '.svg', 'w').write(s)
    c = 5; sh = Image.new('RGB', (c * 384, -(-len(P) // c) * 300), '#88aacc')
    for i, (n, s) in enumerate(P.items()):
        w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); W_ = min(376, 292 * w // h); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W_, output_height=W_ * h // w))).convert('RGBA'); sh.paste(im, (i % c * 384, i // c * 300), im); print(n, len(s) // 1024, 'KB')
    sh.save('out/jaguar-art.png')
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__':
    if sys.argv[1] == 'art': art()
    else: world(); film.main(still, raw, END, 'jaguar')
