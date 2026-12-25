"""The rabbit film and the page's pictures. Run inside video-work/: python3.11 ../tools/film/rabbit.py sheet 2,10,30 | render | art
All drawings are original; the map uses Natural Earth land outlines (public domain)."""
from kangaroo import *
from bear import butterfly, flower, bush
from rabbit_timeline import D as DUR, at, END
D_ = lambda k, i: DUR[str(k)][i]
# ---- the rabbit. k holds its colours and what changes in its family: length of the ears, of the tail (0 is a round tuft) and of the hind legs.
RAB = dict(c='#a98c6d', d='#7f664e', l='#f6eddc', nape='#bf8a55', ear=1., tail=0., hind=1., nose=0.)
KID = dict(RAB, c='#b99d7e', d='#8f755b')
DOE_ = dict(RAB, c='#b3927a', d='#886a55', nape='#c98f63')
GOM = dict(c='#b07a48', d='#80532e', l='#f2dcb4', nape='#8f5f35', ear=.36, tail=1., hind=1.16, nose=1.)
mixk = lambda a, b, x: {n: hexmix(a[n], b[n], x) if isinstance(a[n], str) else mix(a[n], b[n], x) for n in a}
PINK, NOSE = '#eab6a4', '#c9786c'
# A pose: the back's line from rump to neck, the near hind leg (hip, knee, ankle, toe), the near foreleg (shoulder, elbow, paw), the turn of the head.
RAD = [42, 60, 58, 46, 35]
POSE = {
 'sit':   ([-74, -50, -4, 42, 68], [-46, -66, -78, -86, -104], [-46, -54, 2, -40, -44, -13, 30, -9], [50, -66, 44, -34, 58, -7], 0),
 'alert': ([-62, -44, -6, 24, 38], [-44, -66, -98, -134, -160], [-38, -54, 12, -42, -36, -13, 38, -9], [32, -112, 40, -66, 48, -8], -4),
 'up':    ([-44, -34, -12, 6, 14], [-42, -68, -122, -168, -196], [-28, -56, 26, -46, -26, -13, 50, -9], [20, -156, 40, -126, 60, -132], -4),
 'low':   ([-78, -52, -4, 44, 76], [-44, -62, -68, -66, -70], [-46, -52, 4, -38, -44, -13, 30, -9], [52, -54, 44, -26, 64, -7], 4),
 'graze': ([-76, -50, -2, 44, 76], [-48, -68, -74, -62, -50], [-46, -54, 2, -40, -44, -13, 30, -9], [52, -56, 48, -28, 66, -7], 34),
 'thump': ([-70, -48, -4, 40, 64], [-78, -96, -96, -94, -112], [-44, -84, 6, -72, -40, -44, 28, -64], [50, -72, 46, -38, 60, -7], -2),
 'push':  ([-70, -44, 4, 52, 82], [-66, -86, -102, -122, -144], [-48, -72, -26, -40, -84, -32, -44, -4], [66, -104, 82, -76, 112, -72], -6),
 'air':   ([-88, -62, -8, 44, 80], [-92, -100, -108, -112, -124], [-70, -88, -62, -56, -122, -58, -176, -36], [64, -94, 94, -74, 130, -66], 2),
 'land':  ([-66, -46, 2, 46, 76], [-104, -112, -106, -92, -98], [-42, -100, 12, -78, -8, -44, 56, -34], [62, -78, 76, -44, 92, -7], 8)}
CYCLE = ((0, 'low'), (.16, 'push'), (.44, 'air'), (.8, 'land'), (1, 'low'))
def among(a, b, x):
    A, B = (POSE[k] if isinstance(k, str) else k for k in (a, b)); return tuple(pt(p, q, cl(x)) if isinstance(p, list) else mix(p, q, cl(x)) for p, q in zip(A, B))
def hop(u):
    u %= 1
    for (a, p), (b, q) in zip(CYCLE, CYCLE[1:]):
        if u <= b: return among(p, q, ez(u, a, b))
rise = lambda u, h: h * sin(pi * (u % 1)) ** .8
FOOT = lambda c, d, k=1.: f'<path d="M-15 -4C-12 -20 14 -17 48 -15C76 -13 84 -4 80 4C76 11 40 10 0 10C-14 10 -18 4 -15 -4Z" fill="{c}"/><path d="M66 6l4 -10M77 5l2 -8" stroke="{d}" stroke-width="3" stroke-linecap="round"/>'
def ear_(c, inner, L=1., tip=None): return f'<path d="M-13 8C-27 -28 -23 -84 -3 -106C19 -86 25 -28 13 8Z" fill="{c}"/><path d="M-6 0C-16 -30 -13 -72 -2 -90C12 -72 15 -30 7 0Z" fill="{inner}"/>'.join((f'<g transform="scale({mix(.9,1,cl(L))} {L:.3f})">', '</g>'))
def rhead(t, k=RAB, ear=(0, 0), shut=None, mouth=0., teeth=0., look=0., chew=0., wide=0.):
    """Facing right; 0,0 is where the neck ends. ear: how far each ear leans back (minus) or forward, in degrees."""
    c, d, l = k['c'], k['d'], k['l']; blink = (t % 3.4) < .13 if shut is None else shut; tw = 1.6 * sin(t * 13) * (sin(t * 1.3) > -.2); fl = 5 * sin(t * 1.9) * ((t % 4.6) < 1.1); n = 7 * k['nose']; m = max(mouth, .5 * abs(sin(chew)))
    e = f'<path d="M8 -15q11 9 23 0" stroke="{K}" stroke-width="4.5" fill="none" stroke-linecap="round"/>' if blink else f'<ellipse cx="20" cy="-17" rx="{15+2*wide:.1f}" ry="{15.5+2*wide:.1f}" fill="{hexmix(c, l, .7)}"/><ellipse cx="{20+look:.1f}" cy="-17" rx="{11.5+wide:.1f}" ry="{12+wide:.1f}" fill="{K}"/><circle cx="{24+look:.1f}" cy="-22" r="4.2" fill="#fff"/><circle cx="{16+look:.1f}" cy="-12" r="2" fill="#fff" opacity=".7"/>'
    jaw = f'<path d="M30 14C40 {26+12*m:.0f} 58 {22+12*m:.0f} {62+n} 8Z" fill="{hexmix(c, l, .75)}"/><path d="M42 12C48 {18+12*m:.0f} 56 {16+12*m:.0f} {60+n} 8Z" fill="#8a3f3c"/>' if m > .04 else ''
    tt = f'<path d="M{54+n} 7v{9*teeth:.0f}q4 3 8 0V5Z" fill="#fff" stroke="#c9c2b4" stroke-width="1.5"/>' if teeth > .05 else ''
    wh = ''.join(f'<path d="M{52+n} {3+i*4}q{-16+i*4} {4+i*7} {-34+i*6} {2+i*12}" stroke="{hexmix(d, "#ffffff", .25)}" stroke-width="2" fill="none" stroke-linecap="round" opacity=".75"/>' for i in range(3))
    return g(ear_(d, hexmix(d, PINK, .45), k['ear']), 6, -36, rot=13 + ear[1] - fl) + g(ear_(c, PINK, k['ear']), -12, -34, rot=-10 + ear[0] + fl) + jaw + tt + f'<path d="M-32 8C-42 -22 -24 -48 8 -48C34 -48 {50+n} -36 {64+n} -19C{74+n} -9 {74+n} 5 {62+n} 11C46 22 26 30 4 30C-16 30 -28 22 -32 8Z" fill="{c}"/><path d="M-6 14C2 -4 30 -4 38 6C46 0 {58+n} -8 {68+n} -8C{74+n} -2 {72+n} 7 {62+n} 11C46 22 26 30 6 29C-4 26 -8 20 -6 14Z" fill="{hexmix(c, l, .62)}"/>{e}{wh}<path d="M{62+n} {-19+tw:.1f}C{72+n} {-20+tw:.1f} {76+n} {-12+tw:.1f} {71+n} {-6+tw:.1f}C{65+n} {-6+tw:.1f} {62+n} {-12+tw:.1f} {62+n} {-19+tw:.1f}Z" fill="{NOSE}"/><path d="M{69+n} -5C{68+n} 3 {58+n} 8 48 5" stroke="{d}" stroke-width="3" fill="none" stroke-linecap="round"/>'
def tail_(t, q, x, y, k, up=0., wag=0.):
    """q=0: a white tuft with a dark top. q=1: a long tail that tapers."""
    if q < .12: s = 1 + .5 * q; w = 6 * sin(t * 12) * wag; return g(f'<circle cx="-6" cy="6" r="19" fill="{k["l"]}"/><circle cx="-18" cy="-4" r="17" fill="#fffdf6"/><circle cx="-4" cy="-10" r="18" fill="#fffdf6"/><path d="M-24 -16C-18 -36 12 -36 20 -12C6 -22 -10 -22 -24 -16Z" fill="{k["d"]}"/>', x, y, s * 1.05, rot=-10 + 24 * up + w)
    L = mix(50, 176, q); w = (10 * sin(t * 2.3) + 16 * sin(t * 9) * wag); X = [x - L, x - L * .72, x - L * .4, x + 12]; Y = [y - 2 - w - 26 * up - 34 * q, y + 10 - w * .7 - 10 * up - 10 * q, y + 12 - w * .3, y + 2]
    s, top, low, cap = spine(X, Y, [mix(12, 6, q), mix(18, 13, q), mix(22, 18, q), 26], n=24); return f'<circle cx="{s[0][0]:.1f}" cy="{s[0][1]:.1f}" r="{s[0][2]:.1f}" fill="{k["c"]}"/><path d="{poly(top + cap + low[::-1])}" fill="{k["c"]}"/><path d="{poly([(mix(a[0], b[0], .75 * sin(pi * i / 24) ** .6), mix(a[1], b[1], .75 * sin(pi * i / 24) ** .6)) for i, (a, b) in enumerate(zip(low, s))] + low[::-1])}" fill="{hexmix(k["c"], k["l"], .6)}"/>'
def rab(t, p='sit', k=RAB, ear=(0, 0), head=0., arm=None, up=0., wag=0., walk=None, glowleg=0, **h):
    """A rabbit facing right, feet on y=0: about 220 long and, with its ears, 230 tall when it sits. arm: the near foreleg's (elbow, paw) turns in degrees; walk: phase of tiptoe steps when it stands up."""
    X, Y, leg_, a_, hr = POSE[p] if isinstance(p, str) else p; c, d, l = k['c'], k['d'], k['l']; paw = hexmix(c, l, .28); b = 1.3 * sin(t * 2.6); far = hexmix(d, '#3a2416', .12)
    s, top, low, cap = spine(X, Y, [RAD[0], RAD[1] + b * .4, RAD[2] + b, RAD[3] + b * .6, RAD[4]]); H_ = s[-1]
    def hind(dx, col, ph=None):
        P = [(leg_[i] + dx, leg_[i + 1]) for i in (0, 2, 4, 6)]
        if ph is not None: st, li = 34 * sin(ph), max(0, cos(ph)) * 22; P = [P[0], (P[1][0] + st * .4, P[1][1] - li * .5), (P[2][0] + st + 10, P[2][1] - li - 26), (P[3][0] + st - 18, P[3][1] - li * .5 + 2)]
        (hx, hy), (kx, ky), (x, y), (u, v) = P; f = k['hind']; near = col == c; a = math.degrees(math.atan2(v - y, u - x))
        th = f'<path d="M{hx-36:.1f} {hy-22:.1f}C{hx-20:.1f} {hy-52:.1f} {kx+4:.1f} {hy-46:.1f} {kx+14:.1f} {ky-16:.1f}" stroke="{d}" stroke-width="4.5" fill="none" stroke-linecap="round" opacity=".55"/>' if near else ''
        return limb([(hx, hy), (kx, ky), (x, y)], [84 * f, 44 * f, 22], col) + th + g(FOOT(paw if near else col, hexmix(col, '#3a2416', .4)), x, y, max(.95, math.hypot(u - x, v - y) / 72) * f, rot=a)
    def fore(dx, col, tw=None):
        S_ = (a_[0] + dx, a_[1]); e, w = (a_[2] - a_[0], a_[3] - a_[1]), (a_[4] - a_[2], a_[5] - a_[3])
        if tw is not None: q1, q2 = math.radians(tw[0]), math.radians(tw[1]); e, w = (44 * sin(q1), 44 * cos(q1)), (38 * sin(q2), 38 * cos(q2))
        E = (S_[0] + e[0], S_[1] + e[1]); W_ = (E[0] + w[0], E[1] + w[1]); return limb([S_, E, W_], [40, 24, 18], col) + (g(f'<path d="M-10 -10C2 -14 22 -8 22 2C22 9 8 9 -8 8Z" fill="{col}"/>', *W_) if W_[1] > -14 else f'<circle cx="{W_[0]:.1f}" cy="{W_[1]:.1f}" r="12" fill="{col}"/>')
    arms = arm if arm and isinstance(arm[0], tuple) else (arm, None); body = f'<circle cx="{s[0][0]:.1f}" cy="{s[0][1]:.1f}" r="{s[0][2]:.1f}" fill="{c}"/><path d="{poly(top + cap + low[::-1])}" fill="{c}"/><path d="{bellyshape(s, low, .3, .97, .16)}" fill="{l}"/>'; i = int(.86 * 44); nx, ny = mix(top[i][0], s[i][0], .5), mix(top[i][1], s[i][1], .5)
    return hind(18, far, walk + pi if walk is not None else None) + fore(14, far, arms[1]) + tail_(t, k['tail'], X[0] - 36, Y[0] - 10, k, up, wag) + body + g(f'<ellipse rx="30" ry="15" fill="{k["nape"]}" opacity=".5"/>', nx, ny, rot=math.degrees(math.atan2(s[i][1] - s[i - 3][1], s[i][0] - s[i - 3][0]))) + g(rhead(t, k, ear, **h), H_[0] + 8, H_[1] - 14, rot=hr + head) + hind(0, c, walk) + fore(0, hexmix(c, d, .18), arms[0])
def fface(t, k=RAB, ear=(0, 0), shut=None, mouth=0., teeth=.6, look=0., wink=0., chew=0., wide=0., brow=0., long=0., ears=True):
    """The face from the front, about 130 wide around 0,0. teeth: how much of the front teeth shows; long lets them grow by that many pixels."""
    c, d, l = k['c'], k['d'], k['l']; blink = (t % 3.4) < .13 if shut is None else shut; tw = 1.8 * sin(t * 13) * (sin(t * 1.3) > -.2); fl = 5 * sin(t * 1.9) * ((t % 4.6) < 1.1); m = max(mouth, .35 * abs(sin(chew))); j = 5 * sin(chew) if chew else 0
    E = lambda x, sh: f'<path d="M{x-12} -11q12 10 24 0" stroke="{K}" stroke-width="5" fill="none" stroke-linecap="round"/>' if sh else f'<ellipse cx="{x}" cy="-12" rx="{16+2*wide:.1f}" ry="{17+2*wide:.1f}" fill="{hexmix(c, l, .75)}"/><ellipse cx="{x+look:.1f}" cy="-12" rx="{12+wide:.1f}" ry="{13+wide:.1f}" fill="{K}"/><circle cx="{x+4+look:.1f}" cy="-18" r="4.6" fill="#fff"/><circle cx="{x-4+look:.1f}" cy="-7" r="2.2" fill="#fff" opacity=".7"/>'
    br = ''.join(f'<path d="M{x-10*f} {-40-6*brow:.0f}L{x+10*f} {-38-14*brow:.0f}" stroke="{d}" stroke-width="5" stroke-linecap="round"/>' for x, f in ((-34, 1), (34, -1))) if brow else ''
    er = (g(ear_(c, PINK, k['ear'] * 1.08), -30, -44, rot=-12 + ear[0] - fl) + g(ear_(c, PINK, k['ear'] * 1.08), 30, -44, rot=12 + ear[1] + fl)) if ears else ''
    tt = f'<path d="M-11 21H11V{27+9*teeth+long:.1f}Q6 {31+9*teeth+long:.1f} 0 {28+9*teeth+long:.1f}Q-6 {31+9*teeth+long:.1f} -11 {27+9*teeth+long:.1f}Z" fill="#fffef8" stroke="#bfb5a2" stroke-width="2"/><path d="M0 22V{28+9*teeth+long:.1f}" stroke="#bfb5a2" stroke-width="2"/>' if teeth > .05 else ''
    wh = ''.join(f'<path d="M{f*32} {16+i*6}q{f*22} {-3+i*5} {f*46} {-6+i*11}" stroke="{hexmix(d, "#ffffff", .25)}" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".7"/>' for f in (-1, 1) for i in range(3))
    return er + f'<path d="M-64 6C-70 -40 -38 -62 0 -62S70 -40 64 6C60 40 32 54 0 54S-60 40 -64 6Z" fill="{c}"/><path d="M-10 -60C-6 -30 -4 -14 0 -2C4 -14 6 -30 10 -60Z" fill="{hexmix(c, d, .3)}" opacity=".6"/>' + (f'<path d="M{-17+j:.1f} 20C{-17+j:.1f} {44+18*m:.0f} {17+j:.1f} {44+18*m:.0f} {17+j:.1f} 20Z" fill="#8a3f3c"/><path d="M{-9+j:.1f} {30+13*m:.0f}q9 -8 18 0q-9 10 -18 0Z" fill="#e98a86"/>' if m > .04 else '') + tt + f'<path d="M0 12C-6 -2 -46 0 -48 20C-46 40 -14 40 0 22C14 40 46 40 48 20C46 0 6 -2 0 12Z" fill="{hexmix(c, l, .8)}"/>{E(-34, blink)}{E(34, blink or wink)}{br}<circle cx="-46" cy="14" r="9" fill="#eea08f" opacity=".35"/><circle cx="46" cy="14" r="9" fill="#eea08f" opacity=".35"/>{wh}<path d="M-10 {3+tw:.1f}Q0 {-3+tw:.1f} 10 {3+tw:.1f}Q7 {13+tw:.1f} 0 {14+tw:.1f}Q-7 {13+tw:.1f} -10 {3+tw:.1f}Z" fill="{NOSE}"/><path d="M0 14V21M0 21q-8 9 -17 4M0 21q8 9 17 4" stroke="{d}" stroke-width="3.2" fill="none" stroke-linecap="round"/>'
def rfront(t, k=RAB, arms=(None, None), tall=0., tilt=0., **h):
    """Sitting and facing us, feet on y=0, about 330 tall with the ears; tall 0..1 stands it up. arms: (elbow, paw) turns for the left and the right one, 0 hanging down, 180 straight up."""
    c, d, l = k['c'], k['d'], k['l']; b = 2 * sin(t * 2.6); y = 70 * tall; far = hexmix(c, d, .35)
    def arm(f, a):
        S_ = (f * 34, -122 - y); 
        if a is None: return limb([S_, (f * 34, -66 - y), (f * 24, (-16 if tall < .3 else -58 - y))], [36, 27, 22], hexmix(c, d, .2)) + g(f'<ellipse rx="17" ry="12" fill="{hexmix(c, d, .2)}"/><path d="M-6 9v-7M4 9v-7" stroke="{d}" stroke-width="3" stroke-linecap="round"/>', f * 23, -12 if tall < .3 else -56 - y)
        p, q = math.radians(a[0]), math.radians(a[1]); E = (S_[0] + f * 46 * sin(p), S_[1] + 46 * cos(p)); return limb([S_, E, (E[0] + f * 42 * sin(q), E[1] + 42 * cos(q))], [36, 27, 25], hexmix(c, d, .2))
    ft = lambda f: g(f'<ellipse rx="38" ry="17" fill="{far}"/><path d="M-14 11v-9M0 13v-10M14 11v-9" stroke="{hexmix(d, "#3a2416", .3)}" stroke-width="3.4" stroke-linecap="round"/>', f * 54, -14)
    return g(f'<circle r="20" fill="#fffdf6"/>', 78, -34) + f'<path d="M-84 -20C-104 -84 {-62+8*tall:.0f} {-150-y:.0f} 0 {-150-y:.0f}S104 -84 84 -20C60 0 -60 0 -84 -20Z" fill="{c}"/><path d="M-44 -16C-62 {-70-y*.4:.0f} -40 {-134-y:.0f} 0 {-134-y:.0f}S62 {-70-y*.4:.0f} 44 -16C24 -4 -24 -4 -44 -16Z" fill="{l}"/><path d="M-82 -28C-90 -66 -66 -84 -46 -74M82 -28C90 -66 66 -84 46 -74" stroke="{d}" stroke-width="4.5" fill="none" stroke-linecap="round" opacity=".5"/>' + ft(-1) + ft(1) + (arm(-1, arms[0]) if arms[0] is None else '') + (arm(1, arms[1]) if arms[1] is None else '') + g(fface(t, k, **h), 0, -178 - y + b, 1.06, rot=tilt) + ''.join(arm(f, a) for f, a in zip((-1, 1), arms) if a is not None)
def rback(t, k=RAB, ear=(0, 0), wag=0., tilt=0.):
    """From behind: ears, a round back and the white tail."""
    c, d = k['c'], k['d']; w = 5 * sin(t * 12) * wag; return f'<ellipse cx="-50" cy="-12" rx="34" ry="15" fill="{d}"/><ellipse cx="50" cy="-12" rx="34" ry="15" fill="{d}"/>' + g(g(ear_(c, hexmix(c, d, .35), k['ear'] * 1.08), -28, -40, rot=-10 + ear[0]) + g(ear_(c, hexmix(c, d, .35), k['ear'] * 1.08), 28, -40, rot=10 + ear[1]) + f'<path d="M-60 6C-66 -40 -36 -58 0 -58S66 -40 60 6C56 40 -56 40 -60 6Z" fill="{c}"/>', 0, -168, 1, rot=tilt) + f'<path d="M-86 -18C-108 -84 -62 -152 0 -152S108 -84 86 -18C60 2 -60 2 -86 -18Z" fill="{c}"/><path d="M-22 -146C-14 -120 14 -120 22 -146Z" fill="{k["nape"]}" opacity=".8"/>' + g(''.join(f'<circle cx="{17*cos(i*1.05):.0f}" cy="{15*sin(i*1.05):.0f}" r="15" fill="#fffdf6"/>' for i in range(6)) + '<circle r="20" fill="#fffdf6"/>', w, -40)
# ---- the others
FOX, FOXD, FOXL = '#dd7a35', '#4a2f26', '#fff3e2'
def fhead(t, look=0., sad=0., shut=None):
    """The fox's face, three quarters, about 130 wide."""
    blink = (t % 3.9) < .13 if shut is None else shut; er = lambda x, r: g(f'<path d="M-24 10C-22 -24 -10 -50 0 -58C12 -48 24 -20 24 10Z" fill="{FOX}"/><path d="M-9 -38C-6 -48 -2 -54 0 -58C5 -54 10 -46 13 -36Z" fill="{FOXD}"/><path d="M-12 6C-10 -14 -4 -26 1 -32C8 -24 12 -10 12 6Z" fill="{FOXL}"/>', x, -34, rot=r + 3 * sin(t * 1.7))
    e = ''.join(f'<path d="M{x-10} -4q10 8 20 0" stroke="{K}" stroke-width="4.5" fill="none" stroke-linecap="round"/>' if blink else f'<ellipse cx="{x+look*4:.1f}" cy="-5" rx="8.5" ry="10" fill="{K}"/><circle cx="{x+3+look*4:.1f}" cy="-9" r="3.2" fill="#fff"/>' for x in (-26, 26))
    br = f'<path d="M-38 {-22+4*sad:.0f}L-18 {-22-7*sad:.0f}M38 {-22+4*sad:.0f}L18 {-22-7*sad:.0f}" stroke="{FOXD}" stroke-width="5" stroke-linecap="round"/>'; mo = f'<path d="M-13 42q13 {mix(9,-9,sad):.0f} 26 0" stroke="{FOXD}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return er(-38, -14) + er(38, 14) + f'<path d="M-68 -6C-66 -42 -34 -52 0 -52S66 -42 68 -6C64 14 40 28 24 42C10 56 -10 56 -24 42C-40 28 -64 14 -68 -6Z" fill="{FOX}"/><path d="M-68 -6C-50 -2 -26 4 -14 22C-6 30 6 30 14 22C26 4 50 -2 68 -6C64 14 40 28 24 42C10 56 -10 56 -24 42C-40 28 -64 14 -68 -6Z" fill="{FOXL}"/>{e}{br}<path d="M-11 21Q0 14 11 21Q8 33 0 34Q-8 33 -11 21Z" fill="{K}"/>{mo}'
FTAIL = lambda w: g(f'<path d="M0 0C-40 6 -92 -4 -120 -44C-148 -84 -128 -120 -112 -132C-104 -92 -66 -58 0 -36Z" fill="{FOX}"/><path d="M-137 -92C-134 -114 -122 -126 -112 -132C-108 -110 -100 -94 -88 -80C-104 -72 -122 -78 -137 -92Z" fill="{FOXL}"/>', 0, 0, rot=w)
def fwalk(t, ph=None, **h):
    """A fox walking right, feet on y=0, about 330 long."""
    def lg(x, p, c):
        a = 20 * sin(ph + p) if ph is not None else 0; li = max(0, cos(ph + p)) * 9 if ph is not None else 0; return g(f'<path d="M-15 -8C-13 26 -9 50 -8 78H12C12 50 14 24 17 -8Z" fill="{FOX if c else hexmix(FOX, FOXD, .35)}"/><path d="M-9 44C-9 60 -9 70 -9 86H20C20 76 12 74 11 66V44Z" fill="{FOXD}"/>', x, -86 - li, rot=-a)
    b = 3 * sin(2 * ph) if ph is not None else 1.5 * sin(t * 2.4)
    return lg(-66, pi, 0) + lg(74, 0, 0) + g(g(FTAIL(8 * sin(t * 3)), -92, -98) + f'<path d="M-112 -106C-112 -150 -66 -152 -10 -146C50 -146 84 -162 110 -150C128 -130 118 -84 96 -72C50 -62 -50 -64 -84 -70C-104 -76 -112 -88 -112 -106Z" fill="{FOX}"/><path d="M-60 -72C0 -84 60 -84 104 -108C112 -90 104 -76 94 -71C50 -62 -30 -64 -60 -72Z" fill="{FOXL}"/>', 0, b) + lg(-88, 0, 1) + lg(92, pi, 1) + g(fhead(t, **h), 128, -176 + b, .92, rot=4 * sin(t * 1.4))
def fsit(t, **h):
    """The fox sitting and facing us, about 290 tall."""
    b = 2 * sin(t * 2.2); return g(FTAIL(6 * sin(t * 2.6)), -30, -10, 1.15) + f'<path d="M-66 -10C-84 -60 -52 -170 0 -170S84 -60 66 -10C44 2 -44 2 -66 -10Z" fill="{FOX}"/><path d="M-34 -168C-60 -120 -42 -78 -22 -92C-14 -66 -6 -60 0 -52C6 -60 14 -66 22 -92C42 -78 60 -120 34 -168Z" fill="{FOXL}"/>' + ''.join(f'<path d="M{x} -92V-16" stroke="{FOX}" stroke-width="29" stroke-linecap="round"/><path d="M{x-13} -50C{x-13} -30 {x-16} -14 {x-17} -4Q{x} 6 {x+17} -4C{x+16} -14 {x+13} -30 {x+13} -50Z" fill="{FOXD}"/>' for x in (-19, 19)) + g(fhead(t, **h), 0, -196 + b, 1.08, rot=5 * sin(t * 1.1))
def mouse(t, wave=0., look=0., shake=0.):
    """A house mouse sitting up and facing right, about 150 tall."""
    c, d = '#a3a6b2', '#7f8290'; blink = (t % 2.9) < .13; ww = 12 * sin(t * 2.2)
    return f'<path d="M-34 -10C-80 0 -112 -22 {-104+ww*.4:.0f} -58S-148 {-92-ww:.0f} -160 -66" stroke="#e3a8a4" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M-50 -8C-66 -60 -34 -104 6 -102C40 -100 50 -50 40 -8C20 2 -30 2 -50 -8Z" fill="{c}"/><path d="M4 -8C-10 -40 0 -86 24 -92C46 -76 48 -40 40 -8Z" fill="#e7e6ea"/><ellipse cx="-8" cy="-6" rx="30" ry="9" fill="#e3a8a4"/><ellipse cx="34" cy="-6" rx="20" ry="8" fill="#e3a8a4"/>' + g(f'<circle cx="-14" cy="-38" r="33" fill="{d}"/><circle cx="-13" cy="-37" r="22" fill="#e9b9b6"/><path d="M-34 0C-36 -34 -8 -44 18 -34C40 -26 60 -8 68 2C58 14 30 24 4 24C-20 24 -32 14 -34 0Z" fill="{c}"/><circle cx="-30" cy="-32" r="31" fill="{c}"/><circle cx="-29" cy="-31" r="21" fill="#f0c4c0"/><path d="M10 14C26 0 48 -2 66 2C56 14 30 24 6 24Z" fill="#e7e6ea"/>' + (f'<path d="M12 -12q8 7 16 0" stroke="{K}" stroke-width="4" fill="none" stroke-linecap="round"/>' if blink else f'<circle cx="21" cy="-13" r="8" fill="{K}"/><circle cx="24" cy="-16" r="2.8" fill="#fff"/>') + f'<circle cx="68" cy="1" r="6.5" fill="#d9807c"/><path d="M58 9q-10 8 -20 3" stroke="{d}" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M50 8l-26 10M52 11l-20 16" stroke="{d}" stroke-width="1.8" opacity=".7"/>', 14, -122 + 2 * sin(t * 3), rot=shake) + limb([(8, -74), (32, -62), (46 + 6 * wave, -70 - 26 * wave)], [17, 12, 10], d) + f'<circle cx="{46+6*wave:.0f}" cy="{-70-26*wave:.0f}" r="7" fill="#e3a8a4"/>'
SKN, SKND = '#f6c2b1', '#e8a392'
def kit(t, yawn=0., k=0.):
    """A newborn: bare, soft and asleep, about 170 long. k 0..1 gives it its first fur."""
    c, d = hexmix(SKN, KID['c'], k), hexmix(SKND, KID['d'], k); b = 1 + .025 * sin(t * 2.4); return g(f'<path d="M-84 0C-92 -40 -56 -58 -14 -52C26 -50 50 -34 50 0Z" fill="{c}"/>', 0, 0, 1).replace('scale(1.0000 1.0000)', f'scale(1 {b:.3f})') + f'<path d="M-64 -36Q-40 -50 -14 -46" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".45"/><ellipse cx="-50" cy="-3" rx="25" ry="9" fill="{d}"/><circle cx="-88" cy="-14" r="9" fill="{c}"/>' + g(f'<path d="M-12 -30C-34 -46 -56 -42 -62 -32C-52 -20 -30 -16 -10 -20Z" fill="{d}"/><path d="M-40 4C-46 -30 -18 -46 8 -42C34 -40 52 -18 52 0C50 18 26 26 2 26C-20 26 -36 20 -40 4Z" fill="{c}"/><path d="M-4 -34C-26 -52 -48 -50 -56 -42C-46 -28 -26 -22 -6 -24Z" fill="{c}"/><path d="M-12 -34C-26 -44 -40 -44 -47 -40C-38 -32 -24 -28 -12 -30Z" fill="#f0a698"/><path d="M2 -8q10 9 21 1" stroke="#9c5a4e" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="10" cy="9" r="9" fill="#f08f86" opacity=".45"/><ellipse cx="50" cy="-4" rx="6" ry="5" fill="#d9807c"/>' + (f'<ellipse cx="34" cy="{9+yawn:.1f}" rx="{6*yawn+2:.1f}" ry="{8*yawn+1:.1f}" fill="#b8625c"/>' if yawn > .05 else '<path d="M46 3q-8 8 -17 3" stroke="#9c5a4e" stroke-width="3.2" fill="none" stroke-linecap="round"/>'), 52, -24, 1, rot=6 + 2 * sin(t * 2.4)) + f'<ellipse cx="32" cy="-3" rx="17" ry="8" fill="{d}"/>'
# ---- places
HOLE = '#4a2f1f'
def hills(a, b, c, d): return f'<path d="M0 560C220 480 420 520 640 500S1100 440 1300 490S1540 500 1600 480V700H0Z" fill="{a}"/><path d="M0 610C300 560 700 620 1000 580S1450 560 1600 590V760H0Z" fill="{b}"/><path d="M0 680C260 640 700 710 1050 670S1450 660 1600 680V900H0Z" fill="{c}"/><path d="M0 800C300 760 800 830 1100 796S1500 790 1600 806V900H0Z" fill="{d}"/>'
tuft = lambda x, y, s, c='#5a9a3a': TUFT(x, y, s, c)
BLOOM = ''.join(flower(x, y, c) for x, y, c in ((120, 760, '#ffffff'), (300, 720, '#f7cf46'), (470, 790, '#e0566b'), (690, 740, '#ffffff'), (910, 780, '#b57edc'), (1090, 735, '#f7cf46'), (1330, 770, '#ffffff'), (1490, 730, '#e0566b'), (820, 860, '#f7cf46'), (220, 860, '#b57edc'), (1240, 860, '#ffffff')))
HEDGE = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in ((-10, 590, 60, '#5fa450'), (60, 600, 54, '#6fb35c'), (130, 612, 40, '#5fa450'), (1440, 582, 46, '#6fb35c'), (1510, 570, 62, '#5fa450'), (1590, 566, 66, '#6fb35c')))
# The warren, cut open: rooms (x, y, width, height), and the ways between them. The four doors are at the grass.
ROOM = dict(bed=(300, 440, 150, 92), eat=(800, 440, 160, 96), play=(560, 716, 190, 104), nest=(1230, 700, 175, 108), look=(1240, 390, 124, 78))
DOOR = [(140, 196), (560, 200), (1010, 196), (1470, 200)]
WAYS = dict(a=[(140, 170), (150, 300), (300, 450)], b=[(560, 170), (620, 310), (800, 450)], c=[(1010, 170), (960, 300), (800, 450)], d=[(1470, 170), (1420, 310), (1240, 400)], e=[(300, 450), (380, 600), (560, 730)], f=[(560, 730), (700, 600), (800, 450)], g=[(800, 450), (1010, 480), (1240, 400)], h=[(560, 730), (880, 780), (1230, 710)], i=[(1240, 400), (1330, 540), (1230, 710)])
curve = lambda P: 'M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in (spline(P, min(.9999, i / 14)) for i in range(15)))
def ground(x):
    """Height of the grass at x, along the curve that warren() draws."""
    P = ((0, 186), (300, 166), (700, 206), (1000, 186)) if x <= 1000 else ((1000, 186), (1300, 166), (1450, 180), (1600, 190)); u = x / 1000 if x <= 1000 else (x - 1000) / 600; return sum(c * p[1] for c, p in zip(((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3), P))
def warren(sky, grass, earth, rim, inside, lit):
    pebble = ''.join(f'<ellipse cx="{(i*397)%1600}" cy="{270+(i*251)%620}" rx="{8+i%9}" ry="{6+i%6}" fill="{rim}" opacity=".5"/>' for i in range(60))
    dig = lambda c, w: ''.join(f'<path d="{curve(P)}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"/>' for P in WAYS.values()); rooms = lambda c, e: ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a+e}" ry="{b+e}" fill="{c}"/>' for x, y, a, b in ROOM.values())
    return f'<path d="M0 186C300 166 700 206 1000 186S1450 180 1600 190V900H0Z" fill="{earth}"/>{pebble}' + dig(rim, 122) + rooms(rim, 13) + dig(inside, 100) + rooms(inside, 0) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a*.92:.0f}" ry="{b*.86:.0f}" fill="{lit}"/>' for x, y, a, b in ROOM.values()) + ''.join(f'<path d="M{x-a*.84:.0f} {y+b*.52:.0f}Q{x} {y+b*.4:.0f} {x+a*.84:.0f} {y+b*.52:.0f}C{x+a*.6:.0f} {y+b*1.02:.0f} {x-a*.6:.0f} {y+b*1.02:.0f} {x-a*.84:.0f} {y+b*.52:.0f}Z" fill="#c9a35c"/>' + ''.join(f'<path d="M{x-a*.6+i*a*.24:.0f} {y+b*(.6+.1*(i%2)):.0f}l22 {-5+i%3*5}" stroke="#e6c987" stroke-width="5" stroke-linecap="round"/>' for i in range(6)) for x, y, a, b in ROOM.values()) \
        + f'<clipPath id="air"><path d="M0 -9H1600V190C1450 180 1300 166 1000 186S300 166 0 186Z"/></clipPath><g clip-path="url(#air)">{sky}</g>' + ''.join(f'<path d="{poly([(x, ground(x) - 8) for x in range(a, b + 1, 16)] + [(b + 6, ground(b) + 10)] + [(x, ground(x) + 24) for x in range(b, a - 1, -16)] + [(a - 6, ground(a) + 10)])}" fill="{grass}"/>' for a, b in ((-10, 86), (194, 506), (614, 956), (1064, 1416), (1524, 1610))) + ''.join(tuft(x, ground(x), .62, hexmix(grass, '#2f5a20', .25)) for x in (24, 236, 330, 440, 660, 740, 860, 1110, 1220, 1350, 1560))
film.SCENES.update({
 'meadow': grad('#86cdec', '#f1f8dc') + SUN + cloud(260, 150, .9) + cloud(780, 96, .8) + hills('#b7d79a', '#a3cf7c', '#8cc152', '#7ab745').replace('<path d="M0 680', HEDGE + tree(1210, 640, .55, '#7dbb77') + tree(420, 612, .42, '#8cc785') + '<path d="M0 680', 1) + BLOOM + ''.join(tuft(x, y, s) for x, y, s in ((60, 830, 1), (400, 850, .9), (600, 820, .7), (1010, 850, 1), (1420, 840, 1.1), (1560, 780, .8))),
 'dusk': grad('#6a4a86', '#ffc27a') + '<circle cx="800" cy="500" r="230" fill="#ffdc8a" opacity=".35"/><circle cx="800" cy="500" r="150" fill="#ffe3a0"/>' + hills('#a9788f', '#8b6a86', '#6d7a5c', '#5c6d4c') + ''.join(tuft(x, y, s, '#4a5c3e') for x, y, s in ((90, 760, 1.2), (380, 800, 1), (1180, 800, 1.1), (1500, 770, 1.2), (700, 850, .9))),
 'old': grad('#8fd2d6', '#fdf1cb') + SUN + cloud(420, 130, .8) + '<path d="M0 560L180 440L360 540L560 400L800 540L1000 430L1220 550L1420 420L1600 540V700H0Z" fill="#b4c79a"/><path d="M0 610C300 560 700 620 1000 590S1450 570 1600 600V760H0Z" fill="#c3cf83"/><path d="M640 640C760 610 1120 612 1240 640C1160 676 740 680 640 640Z" fill="#8fd0dc"/>' + tree(120, 680, 1.1, '#6fa05a') + tree(1490, 690, 1.25, '#7fae62') + tree(330, 650, .6, '#8dba6e') + '<path d="M0 700C260 660 700 730 1050 690S1450 680 1600 700V900H0Z" fill="#b3bd62"/><path d="M0 806C300 770 800 836 1100 800S1500 790 1600 810V900H0Z" fill="#a2ad54"/>' + ''.join(fern(x, y, s) for x, y, s in ((230, 760, .9), (1330, 780, 1.1), (60, 860, 1.3), (1560, 860, 1.2), (520, 740, .5), (1130, 730, .5))),
 'warren': warren(grad('#86cdec', '#f1f8dc').replace('height="900"', 'height="260"') + '<circle cx="1290" cy="70" r="42" fill="#ffc93f"/>' + cloud(330, 80, .6) + cloud(830, 60, .5), '#8cc152', '#a4774e', '#7d5636', '#5d3f2a', '#74513a'),
 'warrennight': warren(grad('#1d2350', '#4b3a86').replace('height="900"', 'height="260"') + stars(60).replace('cy="', 'cy="0') + '<circle cx="1290" cy="76" r="42" fill="#fff3c4"/><circle cx="1308" cy="66" r="36" fill="#2c2a62"/>', '#4f7a4a', '#6f4d38', '#4d3324', '#7a5530', '#f0b95a'),
 'nest': grad('#8a6245', '#5f412c') + ''.join(f'<ellipse cx="{(i*397)%1600}" cy="{(i*251)%900}" rx="{12+i%14}" ry="{9+i%10}" fill="#4d3324" opacity=".35"/>' for i in range(46)) + '<path d="M-20 -20C120 60 160 30 220 -20M700 -20C720 70 760 90 790 -20M1300 -20C1340 80 1420 60 1470 -20" stroke="#4d3324" stroke-width="14" fill="none" stroke-linecap="round" opacity=".6"/><ellipse cx="800" cy="520" rx="720" ry="420" fill="#a3785a" opacity=".5"/><path d="M0 720C400 690 1100 740 1600 710V900H0Z" fill="#7a5339"/>',
 'mint': grad('#d9f1cf', '#a9d99a') + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".28"/>' for x, y, r in ((220, 230, 150), (1400, 200, 190), (1240, 760, 120), (330, 760, 90)))})
def stage(n, b, x=.5, y=1., z=1.):
    """A background with things drawn in its own 1600 x 900 units, so that the camera moves over both together."""
    w = 1600 / 1.1 / z; k = W / w; return over(view(n, x, y, z), f'<g transform="scale({k:.4f}) translate({-(1600-w)*x:.2f} {-(900-w*9/16)*y:.2f})">{b}</g>')
def aim(cx, cy, z): w = 1600 / 1.1 / z; h = w * 9 / 16; return cl((cx - w / 2) / (1600 - w)), cl((cy - h / 2) / (900 - h)), z
def grass(t, x0=-40, x1=1320, y=760, h=300, c=('#5f9f3c', '#74b448', '#8cc152'), rx=None, amp=46, step=15):
    """A row of tall grass that sways; something hidden at rx pushes the blades aside."""
    o = ['', '', '']
    for i, x in enumerate(range(x0, x1, step)):
        r = sin(i * 12.99) * 43758.5 % 1; k = h * (.68 + .5 * r); s = 10 * sin(t * 1.6 + x * .012) + 26 * (r - .5) + (amp * math.exp(-((x - rx) / 90) ** 2) * (1 if x > rx else -1) * (.7 + .5 * sin(t * 15 + i)) if rx is not None else 0)
        o[i % 3] += f'M{x-9} {y}Q{x-4+s*.2:.0f} {y-k*.6:.0f} {x+s:.0f} {y-k:.0f}Q{x+10+s*.3:.0f} {y-k*.5:.0f} {x+11} {y}Z'
    return ''.join(f'<path d="{p}" fill="{f}"/>' for p, f in zip(o, c))
def hopper(t, x, y, s, per=.62, h=70, f=1, k=RAB, p=None, **q):
    """Hopping on the spot or along; per is the length of one hop."""
    u = t / per; r = rise(u, h); lean = -34 * sin(pi * (u % 1)); q.setdefault('ear', (lean, lean)); return shadow(x, y + 3, 100 * s * (1 - .35 * r / max(h, 1)), .22) + g(rab(t, p or hop(u), k, **q), x, y - r * s, s, f)
def burrow(x, y, s=1.): return g(f'<path d="M-150 14C-140 -56 -60 -92 10 -90C90 -88 140 -44 156 14Z" fill="#b07f52"/><path d="M-92 14C-92 -44 -50 -66 2 -66S96 -44 96 14Z" fill="{HOLE}"/>', x, y, s)
def lip(x, y, s=1.): return g('<path d="M-160 12C-100 -4 -60 14 0 16S110 -4 166 12C120 44 -110 46 -160 12Z" fill="#c4935f"/><path d="M-126 16q18 -9 34 0M40 24q20 -10 38 -2" stroke="#a2744a" stroke-width="5" fill="none" stroke-linecap="round"/>' + tuft(-140, 24, .6) + tuft(146, 24, .7), x, y, s)
def inhole(b, x, y, s=1., n='h'): return f'<clipPath id="{n}"><path d="M{x-900} -900H{x+900}V{y+20*s:.0f}H{x-900}Z"/></clipPath><g clip-path="url(#{n})">{b}</g>'
def spark(x, y, s, t=0.): return g('<path d="M0 -30C4 -8 8 -4 30 0C8 4 4 8 0 30C-4 8 -8 4 -30 0C-8 -4 -4 -8 0 -30Z" fill="#fff" stroke="#ffd93b" stroke-width="4"/>', x, y, s * (.8 + .3 * sin(t * 7)), rot=t * 40) if s > .03 else ''
def cap(im, s, x, y, size, p=1., c='#b8452a'):
    if p > .05: T(im, s, x, y, max(8, int(size * p)), 1, c)
    return im
def drawing(im): T(im, 'צִיּוּר לְהַמְחָשָׁה', 1100, 676, 28, 1, '#7a3b10'); return im
def fluff(P, r=22, seed=0):
    """Soft fur: one cloud through the points P, with a few hairs."""
    q = [(x + 9 * sin(i * 2.3 + seed), y + 6 * sin(i * 1.7 + seed), r * (.8 + .35 * abs(sin(i * 1.3 + seed)))) for i, (x, y) in enumerate(P)]; return '<g fill="#fbf4e6">' + ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{k:.0f}"/>' for x, y, k in q) + '</g>' + ''.join(f'<path d="M{x-10:.0f} {y+4:.0f}q{6+i%3*3} {-14-i%4*3} {20+i%3*4} {-8+i%2*6}" stroke="#dccdb2" stroke-width="3" fill="none" stroke-linecap="round"/>' for i, (x, y, k) in enumerate(q))
puff = lambda x, y, s, o=1.: g(fluff([(-26, 4), (-10, -8), (10, -6), (26, 4), (0, 8)], 15), x, y, s, o=o)
KITS = ((8, -66, 1.1, -1), (-168, -34, 1.22, -1), (176, -34, 1.22, 1), (-8, -8, 1.3, 1))
def litter(t, k=0., yawn=0.): return ''.join(g(kit(t + i * .7, yawn if i == 3 else 0, k), x, y + 2 * sin(t * 2.4 + i), s, f) for i, (x, y, s, f) in enumerate(KITS))
NEST = ('<path d="M-340 -10C-350 -90 -200 -116 0 -116S350 -90 340 -10C300 70 -300 70 -340 -10Z" fill="#a8834a"/>' + fluff([(-292 + i * 30, -56 - 34 * sin(pi * i / 19.5)) for i in range(20)], 26), fluff([(-300 + i * 26, -12 + 26 * sin(pi * i / 23)) for i in range(24)], 21, 1) + '<path d="M-350 -4C-240 58 240 58 350 -4C338 96 -338 96 -350 -4Z" fill="#c9a35c"/>' + ''.join(f'<path d="M{-300+i*47} {36+(i*17)%22}q26 {-12+i%4*7} 52 2" stroke="{("#e6c987","#a8834a")[i%2]}" stroke-width="6" fill="none" stroke-linecap="round"/>' for i in range(12)))
nestbed = lambda body: NEST[0] + body + NEST[1]

# ---- shots. a is the time since the shot began.
Z = .35
def r_title(t):
    x = -160 + 330 * t; b = tuft(300, 690, .8) + hopper(t, x, 640, .95, .62, 80) if x < 1010 else ''; im = over(view('meadow', .5, 1, 1 + .006 * t), b + butterfly(t, 300 + 60 * t, 400 + 26 * sin(t * 2)) + grass(t, 800, 1340, 740, 260, rx=1040 if x > 960 else None)); p = pop(t, .25); cap(im, 'הָאַרְנָבוֹן', 640, 96, 96, p); return cap(im, 'עִם הָאָזְנַיִם הַגְּדוֹלוֹת', 640, 206, 60, p, '#7a3b10')
EARS = lambda t, x, y, s, turn=0., up=1., bend=0.: f'<g transform="translate({x:.0f} {y+130*s*(1-up):.0f}) scale({s*(cos(turn)*.72+.28):.3f} {s:.3f})">' + g(ear_(RAB['c'], PINK), -22, 0, rot=-9 + 5 * sin(t * 2.3) + bend) + g(ear_(RAB['c'], PINK), 22, 0, rot=9 + 5 * sin(t * 1.9 + 1) - bend) + '</g>'
def r_grass(t):
    a = t - at(1301, 0) + .3; m = at(1301, 1) - at(1301, 0) + .3; x = mix(1060, 420, ez(a, .3, m + .2)) + mix(0, 420, ez(a, m + 1.5, m + 2.6)); q = ez(a, m + .2, m + .5) * (1 - ez(a, m + 1.3, m + 1.6)); im = over(view('meadow', .5, .95, 1.18), butterfly(t, 700 - 60 * a, 250 + 40 * sin(t * 1.7), 1.2) + (EARS(t, x, 505, 1.5, .5, q) if q > .02 else '') + grass(t, y=770, h=340, rx=x)); return big(im, pop(t, at(1301, 1) + D_(1301, 1) * .6), 960, 180, 150)
def r_ears(t):
    a = t - at(1301, 2) + Z; u = pop(t, at(1301, 2)); return over(view('meadow', .5, .9, 1.35), EARS(t, 640, 520, 3.4, 1.15 * sin(a * 2.4) * ez(a, .7, 1.1), u) + (spark(420, 200, ez(a, .8, 1.1), t) + spark(870, 150, .8 * ez(a, 1.1, 1.4), t + 1)) + grass(t, y=790, h=330, rx=640, amp=60))
def r_reveal(t):
    a = t - at(1301, 3) + Z; u = pop(t, at(1301, 3) + D_(1301, 3) * .35); im = over(view('meadow', .5, .9, 1.35), g(rfront(t, tall=1, arms=(None, (102, 152 + 20 * sin(t * 9))), mouth=.7 * abs(sin(t * 7)) * (a < 2.2), tilt=4 * sin(t * 2)), 470, mix(1010, 800, u), 1.75) + grass(t, y=790, h=270, rx=470, amp=40)); return cap(im, 'אַרְנָבוֹן!', 930, 210, 100, pop(t, at(1301, 3) + D_(1301, 3) * .5))
def r_clock(t): return s_clock(t - at(1302, 0) + .4)
def r_map(t):
    a = t - at(1302, 1) + Z; p = mp(103, 46.5); im, tf = mapview((mix(p[0] - 60, p[0], ez(a, 0, 1.6)), mix(p[1] + 40, p[1], ez(a, 0, 1.6)), mix(1.6, 3.7, ez(a, 0, 1.7)))); x, y = tf(*p); over(im, ring(x, y, t) + hopper(a, x, y, .62, .62, 70, k=GOM)); label(im, 'מוֹנְגּוֹלְיָה', x, y + 58, ez(a, .5, 1.0), 48); return stamp(im)
def r_gom(t):
    a = t - at(1302, 1) - D_(1302, 1) * .55; u = ez(a, .3, .8); im = over(view('old', .45, .95, mix(1.15, 1.3, ez(a, 0, 3))), shadow(560, 640, 190) + g(rab(t, among('sit', 'up', u), GOM, ear=(8 * sin(t * 5), 0), head=6 * sin(t * 2.2)), 560, 636, 1.75) + fern(980, 700, 1.0) + butterfly(t, 880 + 30 * sin(t * 1.3), 330 + 24 * sin(t * 2), .9, '#f7cf46')); cap(im, 'גּוֹמְפוֹס', 940, 150, 96, pop(t, at(1302, 1) + D_(1302, 1) * .74), '#7a3b10'); return drawing(im)
def r_gtail(t):
    a = t - at(1302, 2) + Z; im = over(view('old', .2, 1, 1.5), shadow(830, 650, 300) + glow(370, 530, 230, 120, ez(a, .3, .7) * (.75 + .25 * sin(t * 6))) + g(rab(t, 'alert', GOM, wag=1.1, head=-4 + 4 * sin(t * 2)), 800, 646, 2.5) + butterfly(t, 330 + 90 * sin(a * 2.2), 300 - 26 * abs(sin(a * 4)), 1.2, '#f7cf46')); return drawing(im)
def r_glegs(t):
    a = t - at(1302, 3) + Z; u = .5 - .5 * cos(a * 4.6); im = over(view('old', .7, 1, 1.5), shadow(600, 652, 280) + g(rab(t, among('low', 'push', u * .95), GOM, ear=(-10 * u, -10 * u)), 610, 648, 2.5) + glow(490, 540, 170, 128, ez(a, .3, .7) * (.75 + .25 * sin(t * 6)))); return drawing(im)
def arcs(x, y, per, h, n, c='#fff'): return f'<path d="' + ''.join(f'M{x+i*per:.0f} {y}Q{x+(i+.5)*per:.0f} {y-2*h:.0f} {x+(i+1)*per:.0f} {y}' for i in range(n)) + f'" stroke="{c}" stroke-width="9" fill="none" stroke-dasharray="3 20" stroke-linecap="round"/>'
def r_ghop(t):
    a = t - at(1302, 4) + Z; per = max(.72, (at(1303, 0) - .4 - at(1302, 4) + Z) / 4.3); u = a / per; x = -260 + 380 * u; n = int(cl(u - .3, 0, 9)); im = over(view('old', .3 + .06 * a, 1, 1.1), arcs(-260, 560, 380, 170, n + (u % 1 > .5)) + hopper(a, x, 650, 1.35, per, 150, k=GOM) + hopper(a + .25, x - 360, 610, .8, .5, 90, k=mixk(GOM, KID, .2)) + fern(1120, 716, .9)); return drawing(im)
SILH = '#33243f'
def r_row(t):
    a = t - at(1303, 0) + .4; b = ''
    for i in range(5):
        q = i / 4; o = ez(a, .15 + i * .32, .5 + i * .32); u = (a + i * .16) / .8; b += g(flat(g(rab(t, hop(u), mixk(GOM, RAB, q)), 0, -rise(u, 80), 1), SILH), 150 + i * 243, 640, mix(.54, .8, q), o=max(.001, o))
    im = over(view('dusk', .5, 1, 1.02 + .01 * a), f'<path d="M80 676H{mix(80,960,ez(a,.1,2)):.0f}" stroke="#ffe3a0" stroke-width="8" stroke-dasharray="3 22" stroke-linecap="round"/>' + b); return drawing(im)
def r_morph(t):
    a = t - at(1303, 1) + Z; q = 1 - ez(t, at(1303, 1) + D_(1303, 1) * .35, at(1303, 1) + D_(1303, 1) + .1); e = ez(t, at(1303, 2) + .05, at(1303, 2) + D_(1303, 2) * .8); k = {**mixk(GOM, RAB, .55 * (1 - q) + .45 * e), 'tail': q, 'ear': mix(.36, 1, e) + .12 * sin(pi * e)}
    bob = 10 * abs(sin(t * 3)) * (0 < e < 1); im = over(view('mint', .5, .5, 1.05), shadow(620, 640, 280) + glow(330, 510, 190, 105, ez(a, .3, .6) * (1 - ez(t, at(1303, 2) - .3, at(1303, 2))) * (.7 + .3 * sin(t * 6))) + g(rab(t, 'alert', k, wag=.6, head=mix(-4, 6, e) + 5 * sin(t * 2)), 640, 636 - bob, 2.2) + spark(520, 130, e * (1 - ez(e, .9, 1)), t) + spark(900, 170, e * (1 - ez(e, .9, 1)), t + 2) + spark(280, 420, (1 - q) * q * 4, t)); return drawing(im)
def r_same(t):
    a = t - at(1303, 3) + Z; o = Image.new('RGB', (W, H)); per = .78
    for i, (n, k) in enumerate((('old', GOM), ('meadow', RAB))): im = over(view(n, (.1 + .12 * a) % 1, 1, 1.15), hopper(a, 640, 640, .98, per, 80, k=k) + ''.join(tuft((900 + j * 430 - a * 420) % 1720 - 200, 690, 1, '#7f9a3e') for j in range(4))); o.paste(im.crop((0, 336, W, 696)), (0, 360 * i))
    over(o, f'<path d="M0 360H1280" stroke="#fff" stroke-width="12"/>'); T(o, 'גּוֹמְפוֹס', 1120, 56, 46, 1, '#7a3b10'); T(o, 'אַרְנָבוֹן', 1120, 416, 46, 1, '#7a3b10'); T(o, 'צִיּוּר לְהַמְחָשָׁה', 160, 332, 26, 1, '#7a3b10'); return o
def r_mouse(t):
    a = t - at(1304, 0) + .4; no = t - at(1304, 1); s = ez(a, .6, 1.5) * (1 - ez(no, -.1, .3)); w = 14 * sin(no * 13) * (0 < no < 1.2); X = 40 * s
    link = f'<path d="M560 214C600 150 700 150 740 214" stroke="#e8517a" stroke-width="13" fill="none" stroke-dasharray="3 24" stroke-linecap="round"/>' + g(heart(), 650, 156, .9 + .06 * sin(t * 5)); x = pop(t, at(1304, 1) + .05)
    im = over(view('meadow', .5, 1, 1.2), shadow(410, 650, 210) + shadow(890, 650, 130) + g(rab(t, 'alert', head=w, mouth=.25 * s), 370 + X, 646, 1.75) + g(mouse(t, wave=s * (.6 + .4 * sin(t * 8)), shake=w), 900 - X, 646, 1.7, -1) + (g(link, 0, 40, 1, o=ez(a, .8, 1.3)) if a > .8 else '') + (g('<path d="M-60 -60L60 60M60 -60L-60 60" stroke="#d2452f" stroke-width="26" stroke-linecap="round"/>', 650, 200, x) if x > .03 else '')); return im
def r_face(t):
    a = t - at(1304, 2) + Z; u = ez(a, .3, .9); y = mix(300, 190, u); s = mix(3.3, 4.6, u); return over(view('mint', .5, .5, 1.05), g(rfront(t), 640, y + 178 * s, s).split('<circle cx="-46"')[0] and g(f'<path d="M-104 190C-100 80 -60 40 0 40S100 80 104 190Z" fill="{RAB["c"]}"/><path d="M-60 190C-60 90 -40 56 0 56S60 90 60 190Z" fill="{RAB["l"]}"/>' + fface(t, teeth=mix(.6, 1.7, u), mouth=.75 * u, ear=(-14 * u, 14 * u)), 640, y, s) + spark(560, 330, u * .9, t) + spark(735, 370, ez(a, 1, 1.4), t + 1.4))
TOOTH = lambda w, h, c='#fffef8': f'<path d="M{-w/2} -14C{-w*.56:.0f} {h*.4:.0f} {-w*.3:.0f} {h*.8:.0f} {-w*.1:.0f} {h}Q{w*.42:.0f} {h*.96:.0f} {w*.5:.0f} {h*.8:.0f}C{w*.62:.0f} {h*.4:.0f} {w*.56:.0f} {h*.1:.0f} {w/2} -14Z" fill="{c}" stroke="#bfb5a2" stroke-width="5" stroke-linejoin="round"/>'
def bite(t, p=1.):
    """The front of the upper jaw from the side: two big teeth and, behind them, two small ones that slide out."""
    small = lambda x, y, c: g(TOOTH(42, 84, c), x, y - 84 * (1 - p)); return '<rect x="-300" y="-300" width="600" height="600" fill="#a8504c"/><path d="M-300 170C-160 120 60 130 120 190V300H-300Z" fill="#e98a86"/>' + small(-74, 22, '#e6dcc8') + small(-104, 30, '#fffef8') + g(TOOTH(86, 168, '#e6dcc8'), 54, 4) + g(TOOTH(90, 178), 18, 14) + '<path d="M-300 -300H300C260 -120 190 -10 112 26C70 44 0 40 -26 34C-40 54 -120 60 -146 44C-200 36 -260 30 -300 20Z" fill="#f2aba2"/><path d="M-292 14C-240 30 -190 30 -146 38C-120 52 -46 48 -28 28C0 36 70 38 106 20" stroke="#d98279" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>'
def lens(t, body, x, y, r, s=1.): return g(f'<path d="M{r*.72:.0f} {r*.72:.0f}L{r*1.3:.0f} {r*1.3:.0f}" stroke="#7a5230" stroke-width="40" stroke-linecap="round"/><clipPath id="L"><circle r="{r}"/></clipPath><circle r="{r}" fill="#fff8ea"/><g clip-path="url(#L)">{body}</g><circle r="{r}" fill="none" stroke="#f2b632" stroke-width="20"/><path d="M{-r*.62:.0f} {-r*.5:.0f}Q{-r*.4:.0f} {-r*.74:.0f} {-r*.1:.0f} {-r*.8:.0f}" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>', x, y, s)
def r_peek(t):
    a = t - at(1304, 3) + Z; p = pop(t, at(1304, 3) + D_(1304, 3) * .28); u = ez(a, 0, .5); im = over(view('mint', .5, .5, 1.05), g(rab(t, 'alert', mouth=1, teeth=1.3, ear=(-12, -12)), 230, 850, 2.3) + f'<path d="M548 420L700 300" stroke="#f2b632" stroke-width="9" stroke-dasharray="3 20" stroke-linecap="round"/>' + lens(t, g(bite(t, cl(p, 0, 1.12)), 24, -30, 1.15), 900, 350, 226, mix(.5, 1, u)) + spark(744, 412, cl(p) * .9, t) + spark(876, 466, cl(p) * .8, t + 1)); return cap(im, 'הַפְתָּעָה!', 700, 656, 84, pop(t, at(1304, 3) + D_(1304, 3) * .66))
def along(name, u, back=False): P = WAYS[name][::-1] if back else WAYS[name]; x, y = spline(P, cl(u, 0, .999)); z, w = spline(P, cl(u + .04, 0, .9999)) if u < .95 else spline(P, .9999); q, v = spline(P, cl(u - .04, 0, .99)); return x, y, z - q, w - v
def runner(t, way, k=RAB, s=.42, speed=.5):
    """A rabbit running through one tunnel after another, feet on its floor. way: names; a minus in front goes through it backwards."""
    u = (t * speed) % len(way); i = int(u); n = way[i]; x, y, dx, dy = along(n.strip('-'), u - i, n[0] == '-'); f = 1 if dx >= 0 else -1; r = cl(math.degrees(math.atan2(dy, abs(dx) + 1e-6)), -62, 62); return g(rab(t, hop(t * 2.4), k, ear=(-58, -58)), x - 26 * sin(math.radians(r)) * f, y + 38 * cos(math.radians(r)) - rise(t * 2.4, 12), s, f, rot=r * f)
def dweller(t, room, dx, p, s=.5, f=1, k=RAB, y=.62, **h): x, y0, a, b = ROOM[room]; return g(rab(t + x * .01, p, k, **h), x + dx, y0 + b * y, s, f)
CLOVER = g(''.join(f'<path d="M0 0Q{dx*.3:.0f} -30 {dx} -52" stroke="#5a9a3a" stroke-width="7" fill="none"/>' + ''.join(f'<circle cx="{dx+12*cos(k*2.1+.5):.0f}" cy="{-56+12*sin(k*2.1+.5):.0f}" r="11" fill="#74b448"/>' for k in range(3)) for dx in (-40, -8, 30)), 0, 0)
def folk(t, awake=1.):
    n = ROOM['nest']; e = ROOM['eat']; x, y, _, _ = ROOM['bed']; b = g(rab(t, 'low', shut=True, ear=(-70, -70), head=10), x - 10, y + 56, .62) + dweller(t, 'eat', -86, 'graze', .56, 1, chew=t * 9) + g(CLOVER, e[0] + 26, e[1] + 62, .72) + dweller(t + .7, 'eat', 116, 'graze', .5, -1, KID, chew=t * 9 + 1)
    j = lambda i: 34 * abs(sin(t * 3.4 + i)); b += dweller(t, 'look', 0, 'alert', .52, 1, head=8 * sin(t * 1.4)) + g(rab(t, 'up', KID), 480, 780 - j(0), .44) + g(rab(t + 1, 'up', KID), 640, 780 - j(1.5), .44, -1) + g(f'<circle r="20" fill="#e0566b"/><path d="M-20 0Q0 -12 20 0" stroke="#fff" stroke-width="5" fill="none"/>', 560 + 46 * sin(t * 3.4), 720 - 60 * abs(cos(t * 3.4)), 1, rot=t * 200)
    return b + g(nestbed(litter(t)), n[0] + 14, n[1] + 52, .4)
def doors(t, p, wave=1., last=4):
    """A rabbit looks out of every door, one after the other."""
    o = ''
    for i, (x, y) in enumerate(DOOR[:last]):
        u = cl(p * 4 - i); u = u * u * (3 - 2 * u)
        if u > .02: o += f'<clipPath id="d{i}"><path d="M{x-90} -40H{x+90}V{y+30}H{x-90}Z"/></clipPath><g clip-path="url(#d{i})">' + g(rfront(t + i, KID if i % 2 else RAB, arms=(None, (102, 152 + 20 * sin(t * 8 + i))) if wave and i % 2 else (None, None)), x, y + 34 + 150 * (1 - u), .52) + '</g>'
    return o
def r_city(t):
    """Down a hole behind a running rabbit, and then the whole warren."""
    a = t - at(1305, 0) + .4; n = D_(1305, 0); T1 = at(1305, 1) - at(1305, 0) + .4; u = cl((a - 1.0) / (n * .75)); c = cam(a, [(0, (560, 170, 2.0)), (1.0, (560, 200, 2.0)), (1.0 + n * .75, (720, 430, 1.9)), (T1 + .1, (800, 450, 1.0))]); x, y, z = aim(*c)
    if u <= 0: v = cl(a / .95); r = hopper(a, mix(330, 540, v), 196, .5, .48, 50) if v < 1 else ''
    else: r = runner(u * .99, ['b'], speed=1.) if u < 1 else dweller(t, 'eat', 0, 'alert', .5)
    f = folk(t).replace(g(CLOVER, ROOM['eat'][0] + 26, ROOM['eat'][1] + 62, .72), ''); return stage('warren', f + r, x, y, z)
def r_rooms(t):
    a = t - at(1305, 1) + Z; n = D_(1305, 1) / 3; g_ = lambda i: ez(a, Z + n * i, Z + n * i + .3) * (1 - ez(a, Z + n * (i + 1), Z + n * (i + 1) + .3) * (i < 2)) * (.75 + .25 * sin(t * 6)); b = runner(a, ['a', 'e', '-e', '-a'], speed=.8) + runner(a + .4, ['d', 'i', '-h', 'f'], KID, speed=.7) + runner(a, ['g', '-g'], KID, speed=.6) + folk(t)
    b += ''.join(glow(x, y, w + 18, h + 18, g_(0)) for x, y, w, h in ROOM.values()) + (''.join(f'<path d="{curve(P)}" stroke="#ffd93b" stroke-width="9" fill="none" stroke-dasharray="4 22" stroke-linecap="round" opacity="{g_(1):.2f}"/>' for P in WAYS.values()) if g_(1) > .02 else '') + doors(t, ez(a, Z + n * 2, Z + n * 3 + .4)) + (''.join(glow(x, y - 40, 84, 78, g_(2)) for x, y in DOOR)); return stage('warren', b, .5, .5, 1.0)
LAMP = '<path d="M0 0V-26" stroke="#4d3324" stroke-width="4"/><circle r="26" fill="#fff3a0" opacity=".45"/><circle r="12" fill="#ffe26a"/>'
def r_town(t):
    a = t - at(1305, 2) + Z; b = ''.join(g(LAMP, x, y - h * .62, 1.2) for x, y, w, h in ROOM.values()) + runner(a, ['a', 'e'], speed=.6) + runner(a + .4, ['-i', '-d'], KID, speed=.6) + folk(t) + doors(t, 1); im = stage('warrennight', b, .5, .3, mix(1.08, 1.0, ez(a, 0, 2))); return cap(im, 'עִיר קְטַנָּה', 626, 60, 58, pop(t, at(1305, 2) + D_(1305, 2) * .4), '#5b2a5e')
def r_kits(t):
    a = t - at(1306, 0) + .4; im = over(view('nest', .5, .8, 1.05 + .02 * a), g(nestbed(litter(t, yawn=max(0, sin((a - 1.6) * 2.2)) * (1.6 < a < 3.1))), 640, 520, mix(1.45, 1.6, ez(a, 0, 4)))); return zzz(im, t, 980, 250)
MA = dict(k=DOE_)
def r_line(t):
    """The mother pulls soft fur from her chest and lays it around the young."""
    a = t - at(1306, 1) + Z; q = a * 2.1; dip = max(0, sin(q)) ; b = ''
    u = (q / (2 * pi) - .25) % 1; b = puff(mix(480, 900, ez(u, 0, .85)), mix(430, 486, u) - 460 * u * (1 - u), 1.25, o=1 if u < .88 else max(.02, (1 - u) / .12))
    return over(view('nest', .5, .8, 1.05), shadow(330, 640, 230) + g(nestbed(litter(t)), 880, 560, 1.08) + g(rab(t, among('up', 'alert', .5 + .3 * dip), DOE_, head=8 + 48 * dip, ear=(-24 * dip, -24 * dip), arm=((66 + 20 * dip, 118), (70, 126))), 330, 636, 1.7) + b)
def tiptoe(t, x, y, s, f=1, k=DOE_, hush=False): return shadow(x, y + 4, 80 * s) + g(rab(t, 'up', k, walk=t * 5.2, ear=(-14, -14), arm=((88, 158), (60, 128)) if hush else ((70, 100), (62, 104)), head=2 + 5 * sin(t * 2.6)), x, y - 5 * abs(sin(t * 5.2)), s, f)
def r_nurse(t):
    a = t - at(1306, 2) + Z; m = Z + D_(1306, 2) * .58; out = ez(a, m, m + 2.4); ht = ''.join(g(heart(), 360 + i * 110, 200 - 70 * ((a * .6 + i * .3) % 1), .7, o=max(.01, 1 - ((a * .6 + i * .3) % 1))) for i in range(3)) if a < m else ''
    x, y, s = 600, 580, 1.2; dip = .5 + .5 * sin(a * 2.2); ma = g(rab(t, 'graze', DOE_, head=-6 + 8 * dip, shut=True, ear=(-34, -34)), x - 40, y - 62, 1.8) if a < m else ''
    return over(view('nest', .5, .8, 1.05), g(NEST[0], x, y, s) + ma + g(litter(t) + NEST[1], x, y, s) + (tiptoe(t, mix(700, 1420, out), 668, 1.45) if a >= m else '') + ht)
def r_hide(t):
    a = t - at(1306, 3) + Z; p = '<path d="M-150 14C-130 -30 -60 -46 10 -44C90 -42 140 -20 156 14Z" fill="#6b4a38"/>' + ''.join(tuft(x, 14 - 26 * cos(x / 90), .7, '#4a5c3e') for x in (-100, -50, 0, 50, 100)) + ''.join(g('<path d="M0 0C10 -10 26 -10 34 0C26 9 10 9 0 0Z" fill="#8a7a4a"/>', x, -14 + (x * 7) % 20, 1, rot=x) for x in (-80, -20, 40, 90))
    im = over(view('dusk', .4, 1, 1.25), g(p, 330, 640, 1.3) + tiptoe(t, 560 + 95 * a, 652, 1.5, hush=True)); o = pop(t, at(1306, 3) + .4); return cap(im, 'שְׁשְׁשׁ...', 330, 330, 74, o, '#5b2a5e')
SEEN = ((330, 604, .62, 1, RAB), (560, 640, .8, -1, KID), (800, 600, .6, 1, RAB), (1010, 660, .9, -1, DOE_))
def r_fox(t):
    a = t - at(1307, 0) + .4; e = ez(a, .35, .6); up = ez(a, .15, .7); b = g(fhead(t, look=.8), 1110, mix(540, 336, up), 1.05) + g(bush(0, 0, 1.9), 1110, 566); b = ''.join(burrow(x, y, s) + lip(x, y, s) for x, y, s in ((200, 560, .6), (690, 552, .55))) + b
    for i, (x, y, s, f, k) in enumerate(SEEN): b += shadow(x, y + 3, 100 * s) + g(rab(t + i, among('graze', 'alert', ez(a, .5 + i * .05, .75 + i * .05)), k, chew=t * 9 if a < .5 else 0, wide=2 * e, ear=(-30 * (1 - e), -30 * (1 - e))), x, y - 40 * sin(pi * cl((a - .5 - i * .05) / .3)), s, f)
    return cap(over(view('meadow', .5, 1, 1.05), b), '!', 985, 190, 130, pop(t, at(1307, 0) + .5), '#d2452f')
def r_ready(t):
    a = t - at(1307, 1) + Z; n = D_(1307, 1); u = ez(a, n * .45, n * .45 + .5); b = g(fwalk(t, t * 3, look=1), mix(1330, 1130, ez(a, 0, n + .6)), 470, .55, -1) + shadow(560, 652, 230) + g(rab(t, among('sit', 'thump', u), wide=2.5, ear=(4 * sin(t * 18), 4 * sin(t * 18)), head=3 * sin(t * 3)), 560, 648 + 2 * sin(t * 26) * u, 2.0); return over(view('meadow', .4, 1, mix(1.15, 1.3, ez(a, 0, n))), b)
def r_boom(t):
    """Three blows, one in each third of the breath; the ground is cut open, so we see who hears them."""
    a = t - at(1307, 2); n = D_(1307, 2) / 3; i = int(cl(a // n, 0, 2)) if a >= 0 else 0; q = cl((a - i * n) / n) if a >= 0 else 0; end = a > 3 * n; hit = max(0, 1 - q * 1.6) if a >= 0 and not end else 0; lift = 1 if a < 0 else ez(q, .55, .95) if i < 2 else 0; shake = 13 * hit * sin(a * 75); gy = 396
    b = f'<path d="M-40 {gy}C300 {gy-12} 900 {gy+10} 1340 {gy-4}V760H-40Z" fill="#a4774e"/>' + ''.join(f'<ellipse cx="{(j*397)%1280}" cy="{gy+40+(j*151)%280}" rx="{9+j%9}" ry="{7+j%6}" fill="#7d5636" opacity=".5"/>' for j in range(30)) + f'<path d="M-40 {gy-4}C300 {gy-16} 900 {gy+6} 1340 {gy-8}V{gy+22}C900 {gy+36} 300 {gy+14} -40 {gy+26}Z" fill="#7ab745"/>'
    for x, w in ((250, 230), (1010, 240)): b += f'<ellipse cx="{x}" cy="600" rx="{w+12}" ry="104" fill="#7d5636"/><ellipse cx="{x}" cy="600" rx="{w}" ry="92" fill="#5d3f2a"/>'
    j = 46 * sin(pi * cl(q * 2)) * (a >= 0 and not end); b += g(rab(t, among('low', 'alert', cl(i * .5 + q) if a >= 0 else 0), KID, wide=2 * cl(a * 3), shut=None if a > .05 else True, ear=(-60 * (1 - cl(a * 3)),) * 2), 225, 670 - j, .7) + g(rab(t + 1, among('graze', 'alert', cl(i * .5 + q) if a >= 0 else 0), DOE_, wide=2 * cl(a * 3)), 1035, 670 - j * .8, .7, -1)
    for r_ in range(3):      # waves in the earth
        for m in range(i + 1):
            d = a - m * n - r_ * .1
            if 0 < d < .9 and a >= 0: r = 60 + 620 * d; b += f'<path d="M{620-r:.0f} {gy+20}A{r:.0f} {r*.62:.0f} 0 0 0 {620+r:.0f} {gy+20}" fill="none" stroke="#ffe08a" stroke-width="{13-9*d:.1f}" opacity="{1-d/.9:.2f}"/>'
    dust = ''.join(f'<circle cx="{620+s_*(70+150*q*(.6+.2*(m%3))):.0f}" cy="{gy-14-70*q*(m%3)*.5:.0f}" r="{(14-m*2)*(1-q)+2:.1f}" fill="#e6cfa6" opacity="{hit:.2f}"/>' for s_ in (-1, 1) for m in range(4)) if hit else ''
    b += g(rab(t, among('sit', 'thump', lift), wide=2.5, ear=(-16 * hit, -16 * hit)), 590, gy - 6 * hit, 1.45) + dust; im = over(view('meadow', .5, .62, 1.1), f'<g transform="translate({shake*.4:.1f} {shake:.1f})">{b}</g>')
    for m in range(3): cap(im, 'בּוּם!', (210, 1020, 1000)[m], (190, 110, 262)[m], (92, 104, 136)[m], pop(t, at(1307, 2) + m * n) if a >= m * n else 0, '#d2452f')
    return im
HOLES = ((250, 610, 1.0), (1010, 600, .95), (640, 556, .74))
def r_run(t):
    """Everyone runs home. Each runner: hole, start, when it leaves, size, colours."""
    a = t - at(1307, 3) + Z; b = ''; runs = ((2, 330, .3, .62, KID), (2, 930, .95, .66, RAB), (0, 640, .1, .95, RAB), (1, 760, .2, .9, DOE_), (0, -120, .55, .9, DOE_), (1, 1400, .6, .95, RAB), (0, 560, .95, .62, KID), (1, -160, .5, .85, KID))
    for i, (h, x0, t0, s, k) in enumerate(runs):
        if i == 0: b += burrow(*HOLES[2]); front = ''
        if i == 2: b += front + lip(*HOLES[2]) + burrow(*HOLES[0]) + burrow(*HOLES[1]); front = ''     # the far hole is finished before the near ones begin
        X, Y, hs = HOLES[h]; f = 1 if X > x0 else -1; d = abs(X - x0) - 60; v = 640; T_ = d / v; u = a - t0
        if u < 0: b += shadow(x0, Y + 38 * hs, 90 * s) + g(rab(t + i, 'alert', k, wide=2.5, ear=(5 * sin(t * 20), 5 * sin(t * 20))), x0, Y + 35 * hs, s, f)
        elif u < T_: b += hopper(u + i * .1, x0 + f * v * u, Y + 34 * hs, s, .4, 44, f, k, up=1, ear=(-62, -62))
        elif u < T_ + .6:      # it turns into the hole, and the white tail is the last to go
            w = (u - T_) / .6; o = 1 - ez(w, .45, .8); front += inhole(g(rback(t, k, wag=1, ear=(-30 * w, 30 * w)), X, Y + (22 - 26 * sin(pi * cl(w * 2)) + 40 * w) * hs, hs * mix(.62, .4, w), o=max(.01, o)) + g('<circle r="24" fill="#fffdf6"/>', X + 6 * sin(t * 26), Y + (10 + 20 * w) * hs, hs * mix(.6, .4, w), o=max(.01, 1 - ez(w, .8, 1))), X, Y, hs, f'r{i}')
        if T_ < u < T_ + .7: w = (u - T_) / .7; front += ''.join(f'<circle cx="{X+m*(120+50*w)*hs:.0f}" cy="{Y+6-34*w*(1+abs(m)%.7):.0f}" r="{15*(1-w)+2:.0f}" fill="#e6cfa6" opacity="{1-w:.2f}"/>' for m in (-1, -.8, .8, 1))
    return over(view('meadow', .5, 1, 1.1), b + front + lip(*HOLES[0]) + lip(*HOLES[1]))
def r_alone(t):
    """The fox arrives, and nobody is there. Behind his back two ears come out, and go in when he turns."""
    a = t - at(1307, 3) - D_(1307, 3) - .1; b = ''.join(burrow(x, y, s) for x, y, s in HOLES); x = mix(1420, 640, ez(a, 0, 1.0)); ear = lambda X, Y, s, u, i: inhole(g(rfront(t + i, KID if i else RAB), X, Y + 20 * s + 190 * s * (1 - u), .78 * s), X, Y, s, f'e{i}') if u > .02 else ''
    look = -1 * ez(a, 1.5, 1.7) + 2 * ez(a, 2.2, 2.5) - ez(a, 3.0, 3.2); b += ear(*HOLES[0], ez(a, 1.9, 2.1) * (1 - ez(a, 2.75, 2.9)), 0) + ear(*HOLES[1], ez(a, 1.2, 1.4) * (1 - ez(a, 2.1, 2.25)) + ez(a, 3.1, 3.3), 1) + ''.join(lip(X, Y, s) for X, Y, s in HOLES)
    b += shadow(x, 688, 150) + (g(fwalk(t, t * 9), x, 684, 1.25, -1) if a < 1.0 else g(fsit(t, look=2 * look, sad=1), 640, 684, 1.3)); return big(over(view('meadow', .5, 1, 1.1), b), pop(t, at(1307, 3) + D_(1307, 3) + 1.5), 800, 270, 120)
def r_grow(t):
    """Small, bigger, big, and the front teeth are always growing."""
    a = t - at(1308, 0) + .4; n = D_(1308, 0); b = ''
    for i, (x, s, k) in enumerate(((230, .8, KID), (590, 1.35, mixk(KID, RAB, .5)), (1030, 1.9, RAB))):
        p = pop(t, at(1308, 0) - .2 + i * n * .3)
        if p > .03: b += shadow(x, 660, 100 * s) + g(rfront(t + i * .8, k, teeth=.9, long=5 * abs(sin(a * 1.6 + i)), mouth=.45), x, 656, s * p)
    b += ''.join(f'<path d="M{x} 596l34 0m-14 -14l14 14l-14 14" stroke="#4f8f3d" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{ez(a, .4+i*n*.3, .8+i*n*.3):.2f}"/>' for i, x in enumerate((350, 762))); return over(view('meadow', .5, 1, 1.15), b)
def r_chew(t):
    a = t - at(1308, 1) + Z; q = a * 11; L = 1 - ((a * .55) % 1); m = abs(sin(q)); blade = lambda r, h: g(f'<path d="M-9 0C-8 {-h*.5:.0f} -2 {-h*.8:.0f} 6 {-h}C10 {-h*.7:.0f} 12 {-h*.4:.0f} 9 0Z" fill="#74b448"/><path d="M0 0L4 {-h*.86:.0f}" stroke="#5f9f3c" stroke-width="3"/>', 0, 0, 1, rot=r)
    bits = ''.join(f'<circle cx="{640+((i*53)%160-80)*(1+((a*1.4+i*.17)%1)):.0f}" cy="{450+190*((a*1.4+i*.17)%1):.0f}" r="{4+i%3*2}" fill="#74b448" opacity="{1-((a*1.4+i*.17)%1):.2f}"/>' for i in range(10)); s = 3.0
    f = g(f'<path d="M-104 190C-100 80 -60 40 0 40S100 80 104 190Z" fill="{RAB["c"]}"/><path d="M-60 190C-60 90 -40 56 0 56S60 90 60 190Z" fill="{RAB["l"]}"/>' + fface(t, chew=q, teeth=mix(1.2, .8, ez(a, 0, 3)), ear=(4 * sin(q), 4 * sin(q)), look=0), 640, 330 + 3 * sin(q), s); st = g(blade(112 + 7 * sin(q), 92 * L + 12) + blade(142 - 6 * sin(q), 70 * L + 12) + blade(-118 - 7 * sin(q), 80 * L + 12) + blade(-150, 60 * L + 8), 640 + 14 * sin(q), 408 + 3 * sin(q), 2.0)
    return over(view('meadow', .5, .8, 1.5), f + st + bits + grass(t, -40, 330, 780, 250) + grass(t + 1, 960, 1320, 780, 250))
def r_long(t):
    """For a moment we imagine teeth down to the ground."""
    a = t - at(1308, 2) + Z; n = D_(1308, 2); u = ez(a, .2, .9) * (1 - ez(a, n + .5, n + .75)); back = ez(a, n + .5, n + .75); L = 300 * u; dream = f'<ellipse cx="640" cy="400" rx="520" ry="380" fill="#fff" opacity="{.3*u:.2f}"/>'; w = 5 * sin(t * 8) * u
    b = dream + shadow(640, 664, 200) + g(rfront(t, tall=1, teeth=.9, long=L / 1.62 / 1.06, wide=3 * u, brow=u, arms=((60, 118 + 8 * sin(t * 9)), (60, 118 - 8 * sin(t * 9))) if u > .3 else (None, None), mouth=.5 + .3 * back), 640, 660, 1.62, rot=w * .4) + spark(500, 250, back * (1 - ez(a, n + 1.6, n + 1.9)), t) + spark(800, 280, back * (1 - ez(a, n + 1.6, n + 1.9)), t + 1); im = over(view('mint', .5, .5, 1.05), b); return cap(im, '!', 960, 220, 150, cl(u * 1.3) if u > .3 else 0, '#d2452f')
def r_how(t):
    a = t - at(1309, 0) + .4; x = 640 + 300 * sin(a * 1.0 - .9); b = EARS(t, x, 520, 1.7, .9 * sin(a * 2), ez(a, .3, .8)); return big(over(view('dusk', .5, .9, 1.2), g(grass(t, -40, 1320, 700, 210, ('#5d7348', '#6a8152', '#7a8f5c')), 0, -40) + b + grass(t, y=780, h=320, c=('#4d6a3c', '#5f7f48', '#74935a'), rx=x)), pop(t, at(1309, 0) + D_(1309, 0) * .6), 1010, 190, 140)
def r_byears(t):
    a = t - at(1309, 1) + Z; b = g(rfront(t, tall=1, arms=((100, 150 + 16 * sin(t * 7)), (100, 150 - 16 * sin(t * 7))), mouth=.6 * abs(sin(t * 7)), ear=(-6 * sin(t * 7), 6 * sin(t * 7))), 640, 900, 2.0) + ''.join(spark(x, y, ez(a, .4 + i * .15, .7 + i * .15), t + i) for i, (x, y) in enumerate(((420, 130), (860, 110), (350, 270), (930, 260)))); return over(view('dusk', .5, .9, 1.2), b + grass(t, y=790, h=210, c=('#4d6a3c', '#5f7f48', '#74935a'), rx=640))
def r_bye(t):
    a = t - at(1309, 2) + Z; w = lambda i: (102, 152 + 22 * sin(t * 9 + i)); b = ''.join(shadow(x, y + 4, 100 * s) + g(rfront(t + i * .7, k, arms=((None, w(i)) if f > 0 else (w(i), None)), mouth=.6 * abs(sin(t * 6 + i))), x, y - 16 * abs(sin(t * 4 + i)) * (s < 1), s) for i, (x, y, s, f, k) in enumerate(((330, 640, 1.25, -1, DOE_), (930, 640, 1.35, 1, RAB), (560, 668, .8, -1, KID), (730, 672, .72, 1, KID)))); return cap(over(view('dusk', .5, .95, 1.05), b), 'לְהִתְרָאוֹת!', 640, 110, 84, pop(t, at(1309, 2) + .1), '#5b2a5e')
def r_off(t):
    """Everyone jumps: three hops towards the sun, the young ones too, and the ears are the last to be seen."""
    a = t - at(1309, 3) - .2; n = (D_(1309, 3) + 1) / 3; b = ''; dark = ('#4d6a3c', '#5f7f48', '#74935a')
    for i, (x0, x1, late, k0, k) in enumerate(((330, 500, .12, .6, KID), (960, 790, .22, .55, KID), (640, 640, 0, 1, RAB))):
        c = a - late; u = cl(c / n, 0, 3); v = ez(c, 3 * n, 3 * n + 1.1); s = mix(1.5, .82, u / 3) * k0; y = mix(690, 560, u / 3); hp = sin(pi * (u % 1)) * 120 * s if 0 < u < 3 else 0; w = 9 * sin(t * 5 + i); x = mix(x0, x1, u / 3)
        b += shadow(x, y + 3, 90 * s, .25 * (1 - v)) + g(rback(t, k, wag=1, ear=(w, -w)), x, y - hp + mix(120, 205, (k0 - .55) / .45) * v, s)
    return over(view('dusk', .5, .82, 1.12), b + grass(t, y=790, h=215, c=dark, rx=640 if a < 3 * n else None, amp=26) + grass(t + 5, y=800, h=190, c=('#4d6a3c', '#5f7f48', '#6a8a52')))
SHOTS = [(0, r_title), (at(1301, 0) - .3, r_grass), (at(1301, 2) - Z, r_ears), (at(1301, 3) - Z, r_reveal), (at(1302, 0) - .4, r_clock), (at(1302, 1) - Z, r_map), (at(1302, 1) + D_(1302, 1) * .55, r_gom), (at(1302, 2) - Z, r_gtail), (at(1302, 3) - Z, r_glegs), (at(1302, 4) - Z, r_ghop), (at(1303, 0) - .4, r_row), (at(1303, 1) - Z, r_morph), (at(1303, 3) - Z, r_same), (at(1304, 0) - .4, r_mouse), (at(1304, 2) - Z, r_face), (at(1304, 3) - Z, r_peek), (at(1305, 0) - .4, r_city), (at(1305, 1) - Z, r_rooms), (at(1305, 2) - Z, r_town), (at(1306, 0) - .4, r_kits), (at(1306, 1) - Z, r_line), (at(1306, 2) - Z, r_nurse), (at(1306, 3) - Z, r_hide), (at(1307, 0) - .4, r_fox), (at(1307, 1) - Z, r_ready), (at(1307, 2) - .6, r_boom), (at(1307, 3) - Z, r_run), (at(1307, 3) + D_(1307, 3) + .1, r_alone), (at(1308, 0) - .4, r_grow), (at(1308, 1) - Z, r_chew), (at(1308, 2) - Z, r_long), (at(1309, 0) - .4, r_how), (at(1309, 1) - Z, r_byears), (at(1309, 2) - Z, r_bye), (at(1309, 3) - .3, r_off)]
# ---- pictures for the page. js/listen.js places the game's pictures on a board of 1000 x 1150.
def art():
    A = HERE + '/../../assets/'; t = 1.0; up = (None, (102, 152)); say = lambda s, x, y, n: ''.join(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{n}" font-weight="bold" text-anchor="middle" {f}>{s}</text>' for f in ('stroke="#fff" stroke-width="8" stroke-linejoin="round"', 'fill="#7a3b10"'))
    face = f'<path d="M-104 190C-100 80 -60 40 0 40S100 80 104 190Z" fill="{RAB["c"]}"/><path d="M-60 190C-60 90 -40 56 0 56S60 90 60 190Z" fill="{RAB["l"]}"/>'; blade = lambda r, h: g(f'<path d="M-9 0C-8 {-h*.5:.0f} -2 {-h*.8:.0f} 6 {-h}C10 {-h*.7:.0f} 12 {-h*.4:.0f} 9 0Z" fill="#74b448"/>', 0, 0, rot=r)
    P = {'rabbit': doc(1200, 800, 'meadow', shadow(600, 742, 210) + g(rfront(t, arms=up, mouth=.5), 600, 738, 2.05) + butterfly(t, 900, 330, 1.4) + tuft(330, 780, 1.4) + tuft(880, 784, 1.2), 110),
         'fact-rabbit-old': doc(800, 600, 'old', shadow(400, 562, 190) + g(rab(t, 'up', GOM), 440, 558, 1.75) + say('גומפוס', 190, 96, 60) + say('ציור להמחשה', 660, 584, 26), 160),
         'fact-rabbit-teeth': alone(800, 600, f'<rect width="800" height="600" fill="#cdebc0"/>' + g(rab(t, 'alert', mouth=1, teeth=1.3, ear=(-12, -12)), 120, 740, 1.95) + '<path d="M392 356L440 330" stroke="#f2b632" stroke-width="9" stroke-dasharray="3 20" stroke-linecap="round"/>' + lens(t, g(bite(t), 24, -30, 1.1), 580, 270, 196) + spark(442, 326, .8, 1)),
         'fact-rabbit-grow': doc(800, 600, 'meadow', g(face + fface(t, teeth=1.3, mouth=.4), 400, 330, 2.5) + g(blade(112, 96) + blade(142, 76) + blade(-118, 84) + blade(-150, 62), 400, 398, 1.7) + grass(1, -40, 180, 640, 200, step=22) + grass(2, 620, 840, 640, 200, step=22), 330, .9),
         'fact-rabbit-city': alone(800, 600, f'<g transform="translate(-60 0) scale(.6667)">{SCENES["warren"]}' + folk(t) + doors(t, 1, last=3) + '</g>'),
         'fact-rabbit-thump': doc(800, 600, 'meadow', g(fhead(t, look=-.8), 690, 248, .85) + g(bush(0, 0, 1.4), 700, 440) + ''.join(f'<path d="M{300-r} 528A{r} {r*.3:.0f} 0 0 0 {300+r} 528" stroke="#fff3a0" stroke-width="10" fill="none" stroke-linecap="round" opacity="{o}"/>' for r, o in ((150, 1), (215, .8), (280, .55))) + shadow(300, 512, 170) + g(rab(t, 'thump', wide=2), 290, 508, 1.7), 200),
         'fact-rabbit-kits': alone(800, 600, '<rect width="800" height="600" fill="#8a6245"/><ellipse cx="400" cy="330" rx="380" ry="270" fill="#a3785a"/>' + g(nestbed(litter(t)), 400, 390, 1.1)),
         'rabbit-body': alone(400, 480, g(rfront(t, ears=False), 200, 470, 1.85)), 'rabbit-ear': alone(60, 122, g(ear_(RAB['c'], PINK), 30, 112)),
         'rabbit-field': alone(1000, 1150, '<rect width="1000" height="1150" fill="#bfe6f3"/>' + cloud(170, 110, .9) + cloud(850, 90, .8) + '<path d="M0 560C200 480 420 540 620 500S900 470 1000 500V1150H0Z" fill="#b7d79a"/><path d="M0 680C300 630 640 700 1000 650V1150H0Z" fill="#a3cf7c"/><path d="M0 830C340 790 640 850 1000 806V1150H0Z" fill="#8cc152"/>' + tree(90, 660, .7, '#8cc785') + tree(920, 640, .8, '#7dbb77') + ''.join(flower(x, y, c) for x, y, c in ((90, 800, '#f7cf46'), (210, 860, '#ffffff'), (800, 850, '#e0566b'), (930, 790, '#ffffff'))) + ''.join(tuft(x, y, s) for x, y, s in ((150, 780, .9), (850, 780, 1), (260, 740, .6), (740, 745, .6))))}
    small = lambda s: re.sub(r'<path[^>]*stroke-width="(2|2\.4|3|3\.2|3\.4|4\.5)"[^>]*/>|<circle[^>]*r="2\.?2?"[^>]*/>', '', re.sub(r'( stroke-linecap="round")(?=[^>]*stroke-linecap)', '', s))     # details nobody sees in the small rabbits
    for n, s in P.items(): s = re.sub(r' d="([^"]*)"', lambda m: ' d="' + re.sub(r'-?\d+\.\d+', lambda q: str(round(float(q[0]))), m[1]) + '"', small(s)) if n == 'fact-rabbit-city' else s; open(A + n + '.svg', 'w').write(s); print(n, len(s) // 1024, 'KB')
    c = 4; sh = Image.new('RGB', (c * 480, -(-len(P) // c) * 370), '#88aacc')
    for i, (n, s) in enumerate(P.items()):
        w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); W_ = min(470, 360 * w // h); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W_, output_height=W_ * h // w))).convert('RGBA'); sh.paste(im, (i % c * 480, i // c * 370), im)
    sh.save('out/rabbit-art.png')
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__':
    if sys.argv[1] == 'art': art()
    else: world(); film.main(still, raw, END, 'rabbit')
