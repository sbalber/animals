"""The kangaroo film and the page's pictures. Run inside video-work/: python3.11 ../tools/film/kangaroo.py sheet 2,10,30 | render | art
All drawings are original; the map uses Natural Earth land outlines (public domain), moved by hand to show joined continents."""
import re
from pyramids import *
from kangaroo_timeline import D as DUR, at, END
D_ = lambda k, i: DUR[str(k)][i]
RED, REDD, CREAM = '#c8733f', '#a05328', '#f5dfc0'       # the red kangaroo: back, shade, belly
DOE, DOED = '#c98d68', '#a26a48'                          # the mother, a little paler
JOE, JOED = '#dba077', '#b67a54'
GIANT, GIANTD = '#9a7a58', '#73583d'
# ---- the kangaroo. A pose is the line of the body from the tail's tip to the neck, the near hind leg (hip, knee, ankle, toe), the near arm (shoulder, elbow, paw) and the turn of the head.
RAD = [5, 12, 22, 50, 48, 33, 21, 18]
POSE = {
 'stand': ([-222, -165, -108, -42, -6, 24, 42, 54], [-6, -13, -42, -92, -140, -196, -236, -262], [-28, -82, 34, -66, -36, -17, 62, -7], [34, -192, 62, -150, 92, -168], 0),
 'low':   ([-226, -176, -118, -44, 6, 52, 82, 100], [-62, -58, -66, -88, -116, -150, -178, -200], [-30, -78, 40, -46, -34, -16, 64, -7], [50, -140, 66, -98, 98, -104], 6),
 'push':  ([-236, -182, -120, -46, 8, 60, 96, 118], [-16, -40, -68, -98, -130, -166, -194, -214], [-40, -88, -26, -26, -92, 12, -62, 82], [58, -156, 58, -110, 92, -110], 0),
 'air':   ([-246, -188, -122, -46, 8, 60, 96, 118], [-122, -108, -98, -98, -122, -156, -184, -204], [-34, -80, 40, -44, -48, -10, 34, 30], [58, -146, 60, -102, 94, -104], 4),
 'reach': ([-230, -180, -120, -46, 2, 46, 76, 94], [-28, -48, -72, -96, -126, -166, -196, -218], [-26, -80, 58, -58, 34, 6, 122, -8], [46, -156, 66, -116, 98, -124], -2),
 'graze': ([-214, -160, -104, -40, 26, 84, 122, 146], [-8, -20, -52, -96, -108, -96, -74, -58], [-28, -80, 36, -58, -34, -16, 64, -7], [84, -80, 92, -40, 96, -8], 26),
 'four':  ([-196, -150, -104, -52, 8, 62, 92, 108], [-60, -46, -48, -60, -64, -66, -76, -86], [-44, -48, -14, -30, -46, -12, -4, -6], [54, -52, 50, -26, 60, -6], 4)}
def among(a, b, x):
    if x <= 0 or a == b: return POSE[a] if isinstance(a, str) else a
    A, B = (POSE[k] if isinstance(k, str) else k for k in (a, b)); return tuple(pt(p, q, x) if isinstance(p, list) else mix(p, q, x) for p, q in zip(A, B))
CYCLE = ((0, 'low'), (.17, 'push'), (.48, 'air'), (.8, 'reach'), (1, 'low'))
def hop(u):
    """The pose at u of one hop, 0 and 1 being on the ground."""
    u %= 1
    for (a, p), (b, q) in zip(CYCLE, CYCLE[1:]):
        if u <= b: return among(p, q, ez(u, a, b))
rise_ = lambda u, h: h * sin(pi * (u % 1)) ** .8        # height above the ground during a hop
def limb(P, W_, c):
    """A tapering leg or arm through points; W_ holds its width at each."""
    o = ''
    for i, ((x, y), (z, w)) in enumerate(zip(P, P[1:])):
        a, b = W_[i] / 2, W_[i + 1] / 2; k = math.hypot(z - x, w - y) or 1; nx, ny = (w - y) / k, -(z - x) / k
        o += f'<path d="M{x+nx*a:.1f} {y+ny*a:.1f}L{z+nx*b:.1f} {w+ny*b:.1f}L{z-nx*b:.1f} {w-ny*b:.1f}L{x-nx*a:.1f} {y-ny*a:.1f}Z" fill="{c}"/>'
    return o + ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w/2:.1f}" fill="{c}"/>' for (x, y), w in zip(P, W_))
def head_(t, c, d, l, short=0., ears=1., shut=None, ear=0., mouth=0.):
    """Facing right; 0,0 is where the neck ends. short makes the giant's flat face."""
    L = mix(1, .66, short); q = lambda x: x if x < 20 else 20 + (x - 20) * L; blink = (t % 3.7) < .13 if shut is None else shut; e = 6 * sin(t * 1.7) * (1 if (t % 5) < 1.2 else .15) + ear
    er = lambda x, r, a, b: g(f'<path d="M-13 6C-24 -30 -16 -66 2 -86C20 -62 22 -26 13 6Z" fill="{a}"/><path d="M-6 0C-13 -28 -8 -54 2 -70C11 -50 12 -24 7 0Z" fill="{b}"/>', x, -30, ears, rot=r)
    eye = f'<path d="M17 -18q9 7 18 0" stroke="{K}" stroke-width="4" fill="none" stroke-linecap="round"/>' if blink else f'<circle cx="26" cy="-19" r="8" fill="{K}"/><circle cx="29" cy="-22" r="2.8" fill="#fff"/><path d="M15 -27q10 -9 21 -1" stroke="{d}" stroke-width="3.6" fill="none" stroke-linecap="round"/>'
    jaw = f'<path d="M{q(40):.0f} 14C{q(56):.0f} {16+16*mouth:.0f} {q(72):.0f} {14+14*mouth:.0f} {q(80):.0f} 6L{q(44):.0f} 6Z" fill="#7a3030"/>' if mouth > .03 else ''
    return er(8, 18 + e * .6, d, d) + er(-10, -12 - e, c, '#efb9a0') + jaw + f'<path d="M-24 10C-32 -20 -14 -44 12 -44C34 -44 48 -34 {q(60):.0f} -20L{q(84):.0f} -10C{q(94):.0f} -4 {q(92):.0f} 9 {q(80):.0f} 11C{q(60):.0f} 14 48 18 34 22C14 30 -18 32 -24 10Z" fill="{c}"/><path d="M{q(88):.0f} 6C{q(84):.0f} 11 {q(76):.0f} 11 {q(66):.0f} 13C54 15 40 20 28 23C36 12 {q(50):.0f} 2 {q(66):.0f} 1Z" fill="{l}"/><path d="M{q(76):.0f} -13C{q(86):.0f} -15 {q(95):.0f} -8 {q(91):.0f} 0C{q(84):.0f} 1 {q(77):.0f} -4 {q(76):.0f} -13Z" fill="#4a2c22"/>{eye}<path d="M{q(88):.0f} 5C{q(80):.0f} 10 {q(70):.0f} 9 {q(62):.0f} 5" stroke="#6b3b24" stroke-width="3" fill="none" stroke-linecap="round"/>'
def joeyhead(t, up=1., s=.62, look=0., rot=0): return g(head_(t + 1.3, JOE, JOED, CREAM, .35, 1.0), 0, 0, s, rot=rot)
def kang(t, p='stand', c=RED, d=REDD, l=CREAM, arm=None, arm2=None, short=0., ears=1., pouch=0, joey=0., head=0., shut=None, thick=1., walk=None, tail=0., mouth=0., legs=1.):
    """A kangaroo facing right, feet on y=0, about 330 tall when it stands. pouch draws the mother's pocket and joey 0..1 lifts a small head out of it. arm: (elbow, paw) turns in degrees."""
    X, Y, leg_, a_, hr = POSE[p] if isinstance(p, str) else p; X, Y = list(X), list(Y); br = 1.2 * sin(t * 2.2)
    for i, w in enumerate((1, .6, .2)): Y[i] += w * (5 * sin(t * 1.9) - tail)
    R_ = [r * (1 + (thick - 1) * (i > 1)) + (br if i in (4, 5) else 0) for i, r in enumerate(RAD)]
    s, top, low, cap = spine(X, Y, R_, 0, 0); n = len(s) - 1; h = s[-1]
    def leg2(dx, col, ph=None):
        P = [(leg_[i], leg_[i + 1]) for i in (0, 2, 4, 6)]
        if ph is not None:     # one leg after the other, for the giant that walked
            st, li = 46 * sin(ph), max(0, cos(ph)) * 26; P = [P[0], (P[1][0] + st * .55, P[1][1] - li * .5), (P[2][0] + st, P[2][1] - li), (P[3][0] + st, P[3][1] - li * .6)]
        P = [(x + dx, y) for x, y in P]; x, y = P[3]; k, m = P[2]; a = math.degrees(math.atan2(y - m, x - k))
        return (g(limb(P[:2], [92 * legs, 47 * legs], d), 4, -4, o=.45) if col == c else '') + limb(P[:3], [90 * legs, 44 * legs, 20], col) + g(f'<path d="M-12 -9C10 -17 60 -14 92 -10C108 -8 108 8 92 8H-8C-18 6 -18 -6 -12 -9Z" fill="{col}"/>' + (f'<path d="M84 7l4 -9M96 6l3 -8" stroke="{d}" stroke-width="3" stroke-linecap="round"/>' if col == c else ''), k, m, math.hypot(x - k, y - m) / 100, rot=a)
    def arm_(dx, dy, col, tw):
        S_ = (a_[0] + dx, a_[1] + dy); e, w = (a_[2] - a_[0], a_[3] - a_[1]), (a_[4] - a_[2], a_[5] - a_[3])
        if tw is not None:
            q1, q2 = math.radians(tw[0]), math.radians(tw[1]); e, w = (50 * sin(q1), 50 * cos(q1)), (42 * sin(q2), 42 * cos(q2))
        E = (S_[0] + e[0], S_[1] + e[1]); H_ = (E[0] + w[0], E[1] + w[1]); return limb([S_, E, H_], [26 * thick, 19 * thick, 13], col) + g(f'<circle r="9.5" fill="{col}"/><path d="M4 -5l9 -3M6 0h10M4 5l9 3" stroke="{hexmix(col, "#3a2416", .45)}" stroke-width="3.6" stroke-linecap="round"/>', *H_, rot=math.degrees(math.atan2(w[1], w[0])))
    far = hexmix(d, '#3a2416', .12); hd = g(head_(t, c, d, l, short, ears, shut, mouth=mouth), h[0] + 2, h[1] - 2, rot=hr + head)
    body = f'<circle cx="{s[0][0]:.1f}" cy="{s[0][1]:.1f}" r="{s[0][2]:.1f}" fill="{c}"/><path d="{poly(top + cap + low[::-1])}" fill="{c}"/><path d="{bellyshape(s, low, .56, .97, .1)}" fill="{l}"/>'
    o = leg2(14, far, walk + pi if walk is not None else None) + arm_(12, -4, far, arm2) + body
    if pouch:
        i = int(.655 * n); f = low[i]; k = low[int(.5 * n)]; a = math.degrees(math.atan2(f[1] - k[1], f[0] - k[0])) + 62
        jh = g(head_(t + 1.3, JOE, JOED, CREAM, .4, .95), -8, mix(34, -20, joey), .6) if joey > .02 else ''
        o += g(f'<path d="M-46 6C-40 -8 34 -10 44 4L40 20H-42Z" fill="#8a4a30"/>{jh}<path d="M-48 4C-30 18 24 18 46 2C50 40 34 70 0 74C-34 70 -52 44 -48 4Z" fill="{hexmix(l, c, .22)}"/><path d="M-48 4C-30 18 24 18 46 2" stroke="{hexmix(l, d, .6)}" stroke-width="5" fill="none" stroke-linecap="round"/>', f[0] - 20, f[1] + 6, .92, rot=a * .5)
    return o + hd + leg2(0, c, walk) + arm_(0, 0, c, arm)
flat = lambda s, col: re.sub(r'#[0-9a-fA-F]{6}|#fff(?=")', col, s)

# ---- its relatives and other things in the pictures
OLD, OLDD, OLDL = '#a08263', '#785f46', '#e6d3b4'
def poss(t, walk=None, shut=None, head=0., p='four', c=OLD, d=OLDD):
    """The small early pouch animal that lived in trees."""
    w = walk; a = 16 * sin(w) if w is not None else 0; b = 16 * sin(w + pi) if w is not None else 0
    return kang(t, p, c, d, OLDL, arm=(a - 4, a + 6), arm2=(b - 4, b + 6), short=.25, ears=.42, walk=None if w is None else w, legs=.8, head=head, shut=shut)
def giant(t, walk=None, **k): return kang(t, 'stand', GIANT, GIANTD, '#dcc7a4', short=1., ears=.62, thick=1.16, walk=walk, legs=1.12, **k)
def newborn(t, crawl=0.):
    """As big as a bean: pink, eyes closed, strong little arms. Facing right, about 150 long."""
    a = 24 * sin(t * 7) * crawl; b = -a
    lg = lambda x, y, r, c, w: g(f'<path d="M0 0L14 26" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/><path d="M14 26l10 3M14 26l7 8M14 26l0 10" stroke="{c}" stroke-width="5" stroke-linecap="round"/>', x, y, rot=r)
    return lg(26, 12, b - 20, '#d98585', 13) + lg(-44, 14, a * .4 + 10, '#d98585', 10) + '<path d="M-60 6Q-92 14 -92 -10" stroke="#f0a3a0" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M-72 0C-72 -34 -30 -40 2 -34C24 -56 74 -50 80 -14C84 12 52 24 26 18C0 34 -70 34 -72 0Z" fill="#f4b0ab"/><path d="M-50 -16Q-30 -30 -4 -24" stroke="#fbd3cd" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M44 -22q8 6 16 0" stroke="#a45a5a" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M62 4q8 0 12 -6" stroke="#a45a5a" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="26" cy="-32" r="7" fill="#e79490"/>' + lg(20, 14, a - 20, '#f0a3a0', 14) + lg(-50, 18, b * .4 + 10, '#f0a3a0', 11)
BEAN = '<path d="M-62 6C-66 -34 -22 -44 0 -26C22 -44 66 -34 62 8C58 44 14 46 0 26C-14 46 -56 44 -62 6Z" fill="#8f3f2f"/><path d="M-42 -10Q-30 -26 -12 -16" stroke="#c97a63" stroke-width="8" fill="none" stroke-linecap="round"/>'
def koala(t, shut=True, hug=True):
    """Sitting on a branch and hugging the trunk on its right; 0,0 is where it sits, about 300 tall."""
    b = 3 * sin(t * 1.8); c, d, l = '#9aa3ad', '#7b858f', '#eef1f3'
    fl = lambda x: g(''.join(f'<circle cx="{38*cos(i*.8):.0f}" cy="{38*sin(i*.8):.0f}" r="19" fill="{c}"/>' for i in range(8)) + f'<circle r="42" fill="{c}"/><circle r="26" fill="#e7c3c4"/>', x, -232)
    eye = ''.join(f'<path d="M{x-10} -196q10 8 20 0" stroke="{K}" stroke-width="5" fill="none" stroke-linecap="round"/>' if shut else f'<circle cx="{x}" cy="-196" r="8.5" fill="{K}"/><circle cx="{x+3}" cy="-199" r="3" fill="#fff"/>' for x in (-34, 34))
    return f'<path d="M-78 -8C-104 -90 -70 -160 0 -160S100 -90 78 -8C50 16 -50 16 -78 -8Z" fill="{c}"/><path d="M-44 -6C-60 -70 -40 -116 0 -116S60 -70 44 -6C24 8 -24 8 -44 -6Z" fill="{l}"/>' + f'<path d="M-52 -2q-30 14 -20 34h40q12 -24 0 -36Z" fill="{d}"/><path d="M52 -2q30 14 20 34h-40q-12 -24 0 -36Z" fill="{d}"/>' + g(fl(-66) + fl(66) + f'<path d="M-84 -186C-84 -250 84 -250 84 -186C84 -132 50 -112 0 -112S-84 -132 -84 -186Z" fill="{c}"/>{eye}<path d="M-19 -188C-19 -212 19 -212 19 -188C19 -162 10 -152 0 -152S-19 -162 -19 -188Z" fill="#3b3f46"/><path d="M-12 -138q12 9 24 0" stroke="#5b626b" stroke-width="4" fill="none" stroke-linecap="round"/>', 0, b, rot=b * .5) + (f'<path d="M66 -112C100 -124 130 -112 146 -96" stroke="{d}" stroke-width="32" fill="none" stroke-linecap="round"/>' if hug else f'<path d="M-66 -104Q-92 -76 -76 -48M66 -104Q92 -76 76 -48" stroke="{d}" stroke-width="30" fill="none" stroke-linecap="round"/>')
def wombat(t, dig=0., shut=None):
    """A stout digger facing right, feet on y=0, about 300 long."""
    c, d, l = '#8d6f58', '#6d5341', '#b3957c'; a = 26 * sin(t * 11) * dig; blink = (t % 3.3) < .13 if shut is None else shut
    lg = lambda x, r, c: g(f'<path d="M0 0V44" stroke="{c}" stroke-width="42" stroke-linecap="round"/><path d="M8 62h14M2 64h12M-8 64h8" stroke="#3f3027" stroke-width="6" stroke-linecap="round"/>', x, -66, rot=r)
    eye = f'<path d="M126 -124q9 7 18 0" stroke="{K}" stroke-width="4.5" fill="none" stroke-linecap="round"/>' if blink else f'<circle cx="135" cy="-124" r="8" fill="{K}"/><circle cx="138" cy="-127" r="2.8" fill="#fff"/>'
    return lg(-84, 0, d) + lg(72, -a, d) + f'<path d="M-150 -86C-154 -160 -80 -186 0 -182C56 -180 80 -170 100 -160C150 -168 186 -140 188 -112C190 -86 168 -76 140 -74C110 -44 60 -36 0 -36C-90 -36 -146 -40 -150 -86Z" fill="{c}"/><path d="M-120 -54C-60 -30 60 -28 126 -66C90 -44 40 -46 -10 -48C-60 -50 -100 -50 -120 -54Z" fill="{l}"/><path d="M96 -156C84 -184 98 -204 112 -200C126 -192 128 -172 122 -158Z" fill="{d}"/><path d="M104 -164q0 -18 8 -24q8 10 6 24Z" fill="#d9b3a0"/>{eye}<path d="M172 -128C184 -132 196 -120 192 -108C184 -98 170 -106 168 -114Z" fill="#3b2c25"/><path d="M182 -98q-14 8 -30 2" stroke="#3f3027" stroke-width="4" fill="none" stroke-linecap="round"/>' + lg(-108, 0, c) + lg(48, a, c)
def car(c, d, t=0.):
    """Four metres long: 380 wide and about 145 tall, wheels on y=0, facing right."""
    wh = lambda x: f'<circle cx="{x}" cy="-30" r="31" fill="#2f3540"/><circle cx="{x}" cy="-30" r="15" fill="#cfd6de"/>'
    return f'<path d="M-188 -34V-72C-186 -90 -160 -94 -128 -96L-88 -138C-80 -146 -70 -148 -58 -148H40C54 -148 62 -144 72 -134L108 -98C150 -94 184 -88 188 -66V-34Z" fill="{c}"/><path d="M-188 -50H188V-34H-188Z" fill="{d}"/><path d="M-110 -98L-78 -132H-16V-98ZM0 -98V-132H42C50 -132 54 -130 60 -124L86 -98Z" fill="#d6f0fa"/><path d="M-6 -96V-40" stroke="{d}" stroke-width="4"/><path d="M6 -82h20" stroke="{d}" stroke-width="6" stroke-linecap="round"/><circle cx="180" cy="-72" r="9" fill="#fff3a0"/><path d="M-188 -78h10v14h-10Z" fill="#e0463a"/>{wh(-112)}{wh(112)}'
def gum(x, y, s, lean=0, c='#e9e0cf', h=520):
    """A eucalyptus: pale smooth trunk, thin hanging leaves."""
    lv = lambda X, Y, r, n=9: ''.join(g(f'<path d="M0 0C10 22 10 50 0 74C-10 50 -10 22 0 0Z" fill="{("#6f9f73", "#5a8a66", "#86b184")[i%3]}"/>', X + (i * 37 % 100 - 50) * r, Y + (i * 53 % 60 - 30) * r, 1.15, rot=(i * 47 % 90) - 45) for i in range(n))
    return g(f'<path d="M-26 0C-16 -160 -34 -300 {lean-16} {-h}H{lean+14}C{6} -300 20 -150 34 0Z" fill="{c}"/><path d="M-10 -60q8 -40 0 -90M8 -210q6 -40 -2 -80M-8 -330q6 -30 0 -60" stroke="#cbbba0" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M0 {-h*.62:.0f}Q70 {-h*.75:.0f} 130 {-h*.9:.0f}M{lean*.6:.0f} {-h*.76:.0f}Q-80 {-h*.86:.0f} -130 {-h:.0f}" stroke="{c}" stroke-width="18" fill="none" stroke-linecap="round"/>' + lv(136, -h * .95, 1.5, 14) + lv(-136, -h * 1.05, 1.5, 14) + lv(lean, -h * 1.12, 1.9, 20) + lv(40, -h * 1.0, 1.4, 10), x, y, s)
def fly(t, c='#f2b632', d='#d2452f'):
    k = .35 + .65 * abs(sin(t * 9)); return g(f'<path d="M0 0C-30 -44 -64 -40 -58 -8C-54 8 -30 10 0 4C-26 14 -40 34 -24 42C-10 44 -2 24 0 8Z" fill="{c}"/><circle cx="-36" cy="-14" r="8" fill="{d}"/>', 0, 0, 1).replace('scale(1.0000 1.0000)', f'scale({k:.3f} 1)') + g(f'<path d="M0 0C-30 -44 -64 -40 -58 -8C-54 8 -30 10 0 4C-26 14 -40 34 -24 42C-10 44 -2 24 0 8Z" fill="{c}"/><circle cx="-36" cy="-14" r="8" fill="{d}"/>', 0, 0, 1, -1).replace('scale(-1.0000 1.0000)', f'scale({-k:.3f} 1)') + '<path d="M0 -14V22M0 -14L-10 -30M0 -14L10 -30" stroke="#4a2c22" stroke-width="6" stroke-linecap="round"/>'
TUFT = lambda x, y, s, c='#c9a94e': g(''.join(f'<path d="M0 0Q{dx*.4:.0f} {-h*.7:.0f} {dx} {-h}" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>' for dx, h in ((-46, 40), (-28, 62), (-8, 76), (14, 72), (34, 58), (50, 36))), x, y, s)
SAND = lambda a, b, c: f'<path d="M0 600C300 566 700 616 1040 588S1450 574 1600 598V900H0Z" fill="{a}"/><path d="M0 700C360 660 760 730 1080 694S1460 676 1600 706V900H0Z" fill="{b}"/><path d="M0 830C420 790 900 860 1600 806V900H0Z" fill="{c}"/>'
# Rounded boulders, on purpose not the outline of a real, sacred rock.
ROCK = lambda a, b: f'<path d="M620 604C612 540 650 492 716 496C776 500 806 548 800 604Z" fill="{b}"/><path d="M740 604C736 520 790 462 868 470C946 478 976 540 968 604Z" fill="{a}"/><path d="M930 604C928 560 962 530 1006 536C1048 542 1066 574 1062 604Z" fill="{b}"/><path d="M800 520q22 -26 60 -22" stroke="#e79a5c" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>'
FUR = ''.join(f'<path d="M{sin(i*12.99)*43758.5%1*1640-20:.0f} {sin(i*78.23)*24634.6%1*960-40:.0f}q{8+i%9} 26 {(i%5)*5-8} 58" stroke="{("#b57a56","#d9a27f","#bd8260","#e0ae8c")[i%4]}" stroke-width="{7+i%4}" fill="none" stroke-linecap="round"/>' for i in range(620))
film.SCENES.update({
 'outback': grad('#63b7e6', '#fdebcf') + SUN + cloud(300, 140, .9) + cloud(820, 96, .7) + ROCK('#c8693f', '#a34f2d') + SAND('#e79a5c', '#dd8448', '#cf7239') + gum(150, 640, .5) + gum(1480, 630, .42, 20) + TUFT(420, 690, .9) + TUFT(1240, 720, 1.1) + TUFT(760, 670, .7) + TUFT(90, 790, 1.3) + TUFT(1500, 830, 1.3),
 'sunset': grad('#5b2a5e', '#ff9b45') + '<circle cx="800" cy="520" r="250" fill="#ffd267" opacity=".35"/><circle cx="800" cy="520" r="180" fill="#ffd98a"/>' + '<path d="M0 640C300 600 700 650 1040 624S1450 610 1600 632V900H0Z" fill="#8f3a35"/><path d="M0 740C360 700 760 770 1080 734S1460 716 1600 746V900H0Z" fill="#74292e"/>' + flat(gum(170, 660, .8), '#5a2130') + flat(gum(1450, 655, .66, 20), '#5a2130') + ''.join(TUFT(x, y, s, '#5a2130') for x, y, s in ((400, 730, 1), (1180, 745, 1.2), (980, 660, .6))),
 'gum': grad('#a5dbe8', '#eef6da') + ''.join(gum(x, 660, s, l) for x, s, l in ((90, .8, 10), (420, .66, -14), (1180, .7, 12), (1500, .84, -10))) + '<path d="M0 640C300 610 700 660 1040 634S1450 620 1600 642V900H0Z" fill="#b9bf6d"/><path d="M0 760C360 720 760 790 1080 754S1460 736 1600 766V900H0Z" fill="#a4a955"/>' + TUFT(300, 740, 1, '#8c9142') + TUFT(1330, 770, 1.2, '#8c9142'),
 'dry': grad('#8fcdea', '#fdf0cf') + SUN + cloud(420, 130, .8) + '<path d="M0 620C300 580 800 630 1100 610S1500 590 1600 620V900H0Z" fill="#e2c768"/>' + gum(1290, 660, .5) + '<path d="M0 740C300 700 800 760 1100 730S1500 720 1600 740V900H0Z" fill="#d3b352"/>' + ''.join(TUFT(x, y, s, '#b8963c') for x, y, s in ((200, 740, 1.2), (520, 700, .9), (900, 760, 1.2), (1420, 800, 1.3), (700, 830, 1.4))),
 'fur': f'<rect width="1600" height="900" fill="#cb9370"/>{FUR}',
 'warm': grad('#ffe3b8', '#f6b98a')})

# ---- the joined continents, each drawn flat around its own middle and then moved by hand
def _near(c, k=.066):
    la, lo = map(math.radians, (c[1], c[0]))
    def f(p):
        a, o = math.radians(p[1]), math.radians(p[0]) - lo; q = sin(la) * sin(a) + cos(la) * cos(a) * cos(o); r = math.acos(cl(q, -1, 1)); m = (r / sin(r) if r > 1e-6 else 1) * 6371 * k
        return m * cos(a) * sin(o), -m * (cos(la) * sin(a) - sin(la) * cos(a) * cos(o))
    return f
@lru_cache(None)
def lands():
    P = {'sam': [], 'ant': [], 'aus': []}
    for f in json.load(open('map/land50.json'))['features']:
        c = f['geometry']['coordinates']
        for p in ([c] if f['geometry']['type'] == 'Polygon' else c):
            r = p[0]; x, y = (sum(q[i] for q in r) / len(r) for i in (0, 1))
            if y < -60: P['ant'].append([q for q in r if q[1] > -89.9])
            elif 110 < x < 155 and -45 < y < -10 and len(r) > 40: P['aus'].append(r)
            elif len(r) > 400 and x < -60: r = [q for q in r if q[0] > -77.9 and q[1] < 12.8]; P['sam'].append(r) if len(r) > 60 else 0
            elif -76 < x < -63 and -56 < y < -50 and len(r) > 25: P['sam'].append(r)
    o = {}
    for n, c in (('sam', (-60, -20)), ('ant', (0, -89.99)), ('aus', (134, -27))):
        f = _near(c); s = ''
        for r in P[n]:
            q, last = [], None
            for p in r:
                z = f(p)
                if last is None or math.hypot(z[0] - last[0], z[1] - last[1]) > 1.6: q.append(z); last = z
            if len(q) > 6: s += poly(q)
        o[n] = s
    return o
PLACE = {'sam': (300, 306, -52), 'ant': (676, 470, -50), 'aus': (952, 296, 62)}
JOIN = (('M452 478L474 512L508 536', 34), ('M822 418L868 406L912 384', 46))
def gond(t, drift=0., o=1., glow_=None):
    b = ''; mv = {'aus': (drift * 150, -drift * 120)}
    if o > 0 and drift < .5: b += f'<g opacity="{o*(1-drift*2):.2f}">' + ''.join(f'<path d="{p}" stroke="{c}" stroke-width="{w+e}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for c, e in (('#bfe6f5', 20), ('#7fbf72', 0)) for p, w in JOIN) + '</g>'
    for n, c, e in (('sam', '#8cc47a', '#5f9a52'), ('ant', '#7fbf72', '#55934c'), ('aus', '#a9cc74', '#7aa04a')):
        x, y, r = PLACE[n]; dx, dy = mv.get(n, (0, 0)); hot = glow_ == n; b = g(f'<path d="{lands()[n]}" fill="none" stroke="#bfe6f5" stroke-width="22" stroke-linejoin="round"/>', x + dx, y + dy, rot=r) + b + g(f'<path d="{lands()[n]}" fill="{c}" stroke="{"#ffd93b" if hot else e}" stroke-width="{7 if hot else 3}" stroke-linejoin="round"/>', x + dx, y + dy, rot=r)
    return b
def gmap(t, z=1., cx=640, cy=360, **k): return f'<g transform="translate({640-cx*z:.1f} {360-cy*z:.1f}) scale({z:.3f})">{gond(t, **k)}'
def ocean(): return Image.new('RGB', (W, H), SEA_C)
SEA_C = '#76c1e4'
WAY = [(320, 240), (390, 366), (452, 474), (510, 540), (600, 510), (720, 460), (830, 408), (900, 350), (952, 296)]
way = lambda u: spline(WAY, cl(u, 0, .999))
def stamp(im): T(im, 'מַפָּה לְהַמְחָשָׁה', 1090, 672, 30, 1, '#7a3b10'); return im
def label(im, s, x, y, o=1., size=44): T(im, s, x, y, size, o, '#1d4f7a'); return im

# ---- shots
def hopper(t, x, y, s, per=.95, h=120, f=1, x0=None, **k):
    """A kangaroo hopping on the spot or along; per is the length of one hop."""
    u = t / per; r = rise_(u, h); return shadow(x, y + 4, 120 * s * (1 - .35 * r / max(h, 1)), .22) + g(kang(t, hop(u), **k), x, y - r * s, s, f)
def k_title(t):
    im = over(view('outback', .5, 1, 1 + .008 * t), hopper(t, 330 + 30 * t, 660, .82, 1.05, 90) + shadow(1010, 664, 110) + g(kang(t, 'stand', DOE, DOED, pouch=1, joey=.55 + .45 * sin(t * 1.5), arm2=(80, 118 + 24 * sin(t * 6))), 1010, 660, .88, -1)); p = pop(t, .3)
    if p > .05: T(im, 'קְפִיצָה גְּדוֹלָה', 640, 92, int(92 * p), 1, '#b8452a'); T(im, 'הַקֶּנְגּוּרוּ', 640, 196, int(62 * p), 1, '#7a3b10')
    return im
SIL = '#3d1626'
def k_sunset(t):
    a = t - at(401, 0) + .3; return over(view('sunset', .5, .95, 1.02), flat(hopper(a, 160 + a * 250, 610, .8, .82, 170), SIL))
def k_fly(t):
    a = t - at(401, 1) + Z; P = [mp(*p) for p in ((35, 31.5), (78, 20), (104, 8), (133, -24))]; u = ez(a, .3, .3 + D_(401, 1) * .8) * 3; i = min(2, int(u)); x = u - i; p = tuple(mix(P[i][k], P[i + 1][k], x) for k in (0, 1))
    im, tf = mapview((mix(p[0], P[3][0], .2), mix(p[1], P[3][1], .14) - 26 * (1 - ez(u, 2, 3)), mix(2.3, 2.9, ez(a, 0, 3)))); q = tf(*p); e = tf(*P[3]); h = 4 * x * (1 - x) if u < 3 else 0
    b = ring(*e, t) + ''.join(f'<ellipse cx="{tf(*c)[0]:.0f}" cy="{tf(*c)[1]:.0f}" rx="16" ry="8" fill="#fff" opacity=".9"/>' for c in P[:i + 1]) + shadow(q[0], q[1], 60 * (1 - .4 * h)) + g(kang(t, hop(x) if u < 3 else 'low'), q[0], q[1] - 130 * h, .52); im = over(im, b); label(im, 'אוֹסְטְרַלְיָה', e[0] + 10, e[1] + 78, ez(a, .6, 1.2)); return im
def k_riddle(t):
    a = t - at(401, 2) + Z; im = over(view('sunset', .5, .95, 1.35), flat(hopper(a, 640, 640, 1.35, .85, 130), SIL)); return big(im, pop(t, at(401, 3) - .2), 1020, 230, 190)
def k_reveal(t):
    a = t - at(401, 3); w = 116 + 26 * sin(t * 9) * ez(a, .6, .9); im = over(view('outback', .55, 1, 1.12), shadow(480, 666, 170) + g(kang(t, among('low', 'stand', ez(a, .2, .7)), arm2=(80, w), mouth=.5), 480, 662, 1.5)); p = pop(t, at(401, 3) + D_(401, 3) * .5); T(im, 'קֶנְגּוּרוּ', 960, 200, int(96 * p), 1, '#b8452a') if p > .05 else 0; return im
def k_clock(t): return s_clock(t - at(402, 0) + .2)
def k_south(t):
    a = t - at(402, 1) + Z; z = mix(1.75, 1.55, ez(a, 0, 4)); w = way(.02 + .1 * ez(a, .6, 3.4)); im = ocean(); over(im, gmap(t, z, 390, 300, glow_='sam') + g(poss(t, t * 7), w[0], w[1] + 20, .42) + '</g>'); label(im, 'דְּרוֹם אָמֶרִיקָה', 640 + (270 - 390) * z, 360 + (206 - 300) * z, ez(a, .3, .8)); return stamp(im)
def k_joined(t):
    a = t - at(402, 2) + Z; p = sin(t * 5) * .5 + .5; im = ocean(); over(im, gmap(t) + ''.join(glow(x, y, 74, 62, p * ez(a, .2, .7)) for x, y in ((480, 510), (866, 388))) + '</g>'); label(im, 'דְּרוֹם אָמֶרִיקָה', 262, 236, 1, 38); label(im, 'אַנְטַאַרְקְטִיקָה', 690, 470, 1, 38); label(im, 'אוֹסְטְרַלְיָה', 968, 270, 1, 38); return stamp(im)
def k_cross(t):
    a = t - at(402, 3) + Z; u = mix(.16, .6, ez(a, .2, 2.6)); im = ocean(); s, q = route(WAY, u, lambda x, y: (x, y)); over(im, gmap(t, mix(1, 1.5, ez(a, 0, 2.4)), mix(640, 600, ez(a, 0, 2.4)), mix(360, 440, ez(a, 0, 2.4)), glow_='ant') + s + g(poss(t, t * 9), q[0], q[1] + 8, .38) + '</g>'); return stamp(im)
def k_green(t):
    a = t - at(402, 4) + Z; im = over(view('forest', .2 + .06 * a, 1, 1.1), fern(140, 690, 1.3) + fern(1130, 700, 1.5) + ''.join(shadow(x + a * 95, 640 + y, 80 * s) + g(poss(t + i, t * 8 + i), x + a * 95, 638 + y, s) for i, (x, y, s) in enumerate(((560, -20, .75), (300, 14, 1.0)))) + fern(720, 726, 1.1)); return im
def k_arrive(t):
    a = t - at(402, 5) + Z; u = mix(.6, .985, ez(a, .1, 1.9)); im = ocean(); s, q = route(WAY, u, lambda x, y: (x, y)); over(im, gmap(t, 1.3, 760, 350, glow_='aus') + s + g(poss(t, t * 9 if u < .97 else None), q[0], q[1] + 8, .42) + (heart_(q[0] + 50, q[1] - 70, pop(t, at(402, 5) + 1.7) * .6)) + '</g>'); label(im, 'אוֹסְטְרַלְיָה', 640 + (980 - 760) * 1.3, 66, 1); return stamp(im)
def heart_(x, y, s): return g(heart(), x, y, s) if s > .03 else ''
def k_drift(t):
    a = t - at(403, 0) + .4; d = ez(a, .5, 3.6); im = ocean(); x, y = PLACE['aus'][0] + 150 * d, PLACE['aus'][1] - 120 * d; over(im, gmap(t, 1.12, 740, 330, drift=d) + g(poss(t), x, y + 14, .36) + ''.join(f'<path d="M{880+i*60+30*sin(t*1.5+i):.0f} {430-i*44}q14 -12 28 0t28 0" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity="{ez(d,.45,.8):.2f}"/>' for i in range(3)) + '</g>'); return stamp(im)
BR = '<path d="M-60 -40C300 0 700 -30 1010 34" stroke="#7b5129" stroke-width="46" fill="none" stroke-linecap="round"/>'
def leaves_(x, y, s, c=('#3f8f4b', '#57a85c', '#6cbb68')): return g(''.join(f'<path d="M0 0C24 -26 62 -26 84 0C62 22 24 22 0 0Z" fill="{c[i%3]}" transform="rotate({i*52-140})"/>' for i in range(6)), x, y, s)
def k_trees(t):
    a = t - at(403, 1) + Z; j = ez(a, 1.7, 2.5); x, y = mix(240, 500, j), 408 - 120 * 4 * j * (1 - j) + 14 * j; im = over(view('forest', .5, .35, 1.25), g(BR, 0, 440) + '<path d="M1120 -20C1090 240 1110 480 1130 740H1300V-20Z" fill="#7b5129"/><path d="M1160 40q14 90 0 190M1210 300q-14 90 4 200" stroke="#5f3d1d" stroke-width="9" fill="none" stroke-linecap="round"/>' + leaves_(150, 470, 1.1) + leaves_(980, 500, 1.2) + leaves_(520, 480, .9) + g(poss(t, p=among('four', 'air', sin(pi * j) * .8)), x, y + 8, .95) + g(poss(t + 1.4), 930, 448, .8, -1) + leaves_(60, 90, 1.6) + leaves_(1080, 60, 1.7) + leaves_(560, 20, 1.3)); return im
def k_down(t):
    a = t - at(403, 2) + Z; c = ez(a, .1, 1.1); gr = .45 * ez(a, 1.1, 2.0); im = view('forest', .4, 1, 1.05); b = '<path d="M150 -20C176 240 164 480 130 690H262C240 480 236 240 246 -20Z" fill="#7b5129"/>' + leaves_(120, 60, 1.6) + leaves_(300, 30, 1.4)
    if a < 1.1: b += g(poss(t, t * 8), 262, mix(130, 560, c), .8, 1, rot=86)
    else:
        u = max(0, a - 1.5) / .8; x = 360 + 330 * max(0, a - 1.5); r = rise_(u, 150) if a > 1.5 else 0; c_ = [hexmix(p, q, gr) for p, q in ((OLD, RED), (OLDD, REDD))]; q = among('four', hop(u) if a > 1.5 else 'low', gr); b += shadow(x, 650, 100) + g(kang(t, q, *c_, short=.25 * (1 - gr), ears=mix(.42, 1, gr), legs=mix(.8, 1, gr)), x, 646 - r * .9, mix(.8, 1.0, gr))
    return over(im, b)
def k_dry(t):
    a = t - at(403, 3) + Z; d = ez(a, .5, 2.9); im = Image.blend(view('forest', .5, 1, 1), view('dry', .5, 1, 1), d); T_ = ((170, 650, 1.5, 0), (420, 640, 1.2, .3), (640, 660, 1.4, .1), (880, 640, 1.2, .4), (1120, 655, 1.5, .2)); b = ''
    for i, (x, y, s, w) in enumerate(T_):
        k = 1 - ez(d, w, w + .55); b += g(tree(0, 0, 1, hexmix('#c99a45', '#3f8f4b', k)), x, y, s * k) if k > .03 else TUFT(x, y, s * .8, '#b8963c')
    b += ''.join(f'<path d="M0 0C10 -10 26 -10 34 0C26 9 10 9 0 0Z" fill="{("#d9a441","#c9813a","#e2c768")[i%3]}" transform="translate({(i*173)%1280+40*sin(t*2+i):.0f} {((i*89)+t*150)%760-20:.0f}) rotate({t*120+i*40:.0f})" opacity="{sin(pi*cl(d)):.2f}"/>' for i in range(26))
    u = max(0, a - 2.2) / .8; x = -200 + 420 * max(0, a - 2.2)      # the kangaroo of today crosses the open plain
    if u: b += shadow(x, 676, 110) + g(kang(t, hop(u), RED, REDD), x, 672 - rise_(u, 170), 1.05)
    return over(im, b)
def k_giant(t):
    a = t - at(404, 0) + .4; x = mix(-160, 560, ez(a, -.8, 3.2)); w = a * 4.2 if a < 3.4 else None; im = over(view('outback', .3 + .03 * a, 1, 1.05), shadow(x, 664, 230) + g(giant(t, w, arm=(40, 95), arm2=(50, 100)), x, 660 + (3 * sin(a * 8.4) if w else 0), 1.72)); T(im, 'פְּרוֹקוֹפְּטוֹדוֹן', 960, 130, 62, ez(a, 2.2, 2.7), '#7a3b10'); return im
PX = 212        # pixels to one metre when they stand side by side
def k_tall(t):
    a = t - at(404, 1) + Z; y = 668; m = (120, 1200); im = view('outback', .7, 1, 1.0); f = lambda h, x0, x1, c, p: f'<path d="M{x0} {y-h*PX:.0f}H{mix(x0,x1,p):.0f}" stroke="{c}" stroke-width="7" stroke-dasharray="4 16" stroke-linecap="round"/>' if p > .02 else ''
    b = shadow(990, y + 4, 250) + g(giant(t, arm=(40, 95), arm2=(50, 100)), 960, y, 2.3 * PX / 350) + shadow(130, y + 4, 60) + g(person(t, 0, (150 + 12 * sin(t * 5), -12), **TO[4]), 130, y, 1.74 * PX / 185) + shadow(280, y + 4, 60) + g(person(t + 1, 0, (12, -14), **TO[1]), 280, y, 1.64 * PX / 185) + shadow(520, y + 4, 130) + g(kang(t), 500, y, 1.5 * PX / 378)
    return over(im, b + f(2.3, 1160, 100, '#d2452f', ez(a, .6, 1.8)))
def k_toe(t):
    a = t - at(404, 2) + Z; P = [(210, 560), (470, 500), (730, 560), (990, 500)]; n = a / .62; pr = lambda x, y, o: g('<path d="M-120 0C-122 -24 -84 -30 -30 -24C20 -34 70 -30 82 -4C84 18 40 32 -20 24C-84 30 -118 24 -120 0Z" fill="#a4532a"/><path d="M-104 -4C-80 -18 -20 -18 60 -14" stroke="#86401f" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/><path d="M96 -15L140 -1L96 13C104 4 104 -6 96 -15Z" fill="#7d3b1c"/>', x, y, 1.0, o=o)
    im = view('outback', .5, 1, 1.9); b = ''.join(pr(x, y + 60, cl(n - i)) for i, (x, y) in enumerate(P)) + (glow(P[1][0] + 12, P[1][1] + 60, 165, 62, ez(a, 2.0, 2.4) * (sin(t * 6) * .3 + .7)))
    x = 120 + a * 215; w = a * 4; b += g(limb([(0, -420), (40, -250), (-30, -60)], [190, 130, 62], GIANT) + f'<path d="M-52 -40C-20 -74 70 -56 140 -40C168 -30 168 0 140 0H-40C-66 0 -66 -30 -52 -40Z" fill="{GIANT}"/><path d="M128 -38L176 -10L132 0C146 -12 142 -28 128 -38Z" fill="#4a3626"/>', x, 480 - 70 * abs(sin(w)), .9); im = over(im, b); big_ = pop(t, at(404, 2) + 1.7); T(im, 'אֶצְבַּע אַחַת', 240, 120, max(8, int(66 * big_)), 1, '#7a3b10') if big_ > .05 else 0; return im
def spring(h, w=62, n=6): return '<path d="M' + 'L'.join(f'{w*(1 if i%2 else -1)} {-h*i/(2*n):.1f}' for i in range(2 * n + 1)) + '" stroke="#7d8794" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + f'<path d="M{-w-14} {-h:.1f}H{w+14}" stroke="#d2452f" stroke-width="20" stroke-linecap="round"/><path d="M{-w-14} 0H{w+14}" stroke="#d2452f" stroke-width="20" stroke-linecap="round"/>'
def k_spring(t):
    a = t - at(405, 0) + .4; u = (a / .9) % 1; r = sin(pi * u) ** .8; sq = 1 - r; return over(view('outback', .4, 1, 1.05), shadow(930, 664, 100 * (1 - .4 * r)) + g(spring(mix(230, 96, max(0, 1 - 5 * min(u, 1 - u)))), 930, 654 - 190 * r) + hopper(a, 450, 656, 1.15, .9, 165))
def ruler(x0, y, m, n, p=1., cur=None):
    o = f'<rect x="{x0-26}" y="{y}" width="{m*n+52}" height="56" rx="12" fill="#ffe08a" stroke="#c98a1c" stroke-width="5"/>'; return o + ''.join(f'<path d="M{x0+i*m} {y+3}v{24}" stroke="#7a3b10" stroke-width="6" stroke-linecap="round"/>' + (f'<path d="M{x0+(i+.5)*m} {y+3}v13" stroke="#7a3b10" stroke-width="4" stroke-linecap="round"/>' if i < n else '') for i in range(n + 1))
M_, X0, GR = 118, 168, 560       # pixels to a metre, start and ground of the leap
def arc(u): return X0 + 8 * M_ * u, GR - 2.35 * M_ * (1 - abs(2 * u - 1) ** 2.9)
def two(o=1.): return g(car('#3f8fc4', '#2c6a96'), X0 + 2.0 * M_, GR + 6, M_ * 3.86 / 380, o=o) + g(car('#e0566b', '#b23a50'), X0 + 6.0 * M_, GR + 6, M_ * 3.86 / 380, o=o)
def trail(u, c='#fff'):
    q = [arc(u * i / 50) for i in range(51)]; return f'<path d="M' + 'L'.join(f'{x:.1f} {y-60:.1f}' for x, y in q) + f'" fill="none" stroke="{c}" stroke-width="9" stroke-dasharray="3 20" stroke-linecap="round"/>' if u > .01 else ''
def k_leap(t):
    a = t - at(405, 1) + Z; u = .5 * ez(a, .5, 1.7) + .5 * ez(a, 1.9, 3.3) if a < 9 else 1; u = ez(a, .55, 3.0) * .35 + cl((a - .55) / 2.45) * .65; x, y = arc(u); z = mix(1.12, 1.0, ez(a, 0, 1)); p = hop(spl([.02, .3, .4, .46, .5, .54, .6, .78, .98], u)) if 0 < u < 1 else 'low'; sc = 1.5 * M_ / 400 * 1.12
    b = two() + ruler(X0, GR + 44, M_, 8) + trail(u) + (shadow(x, GR + 8, 80 * (1 - .5 * sin(pi * u))) if u in (0, 1) else '') + g(kang(t if u in (0, 1) else at(405, 1), p), x, y + 4, sc); im = over(view('outback', .5, .7, 1.0), b)
    for i in range(9): T(im, str(i), X0 + i * M_, GR + 84, 26 if i < 8 else 34, 1 if u >= i / 8 - .01 else .35, '#7a3b10' if i < 8 else '#d2452f')
    s = pop(t, at(405, 1) + max(1.5, D_(405, 1) * .72)); T(im, '8 מֶטְרִים!', 640, 84, max(8, int(84 * s)), 1, '#d2452f') if s > .05 else 0; return im
def k_cars(t):
    a = t - at(405, 2) + Z; h = [pop(t, at(405, 2) + D_(405, 2) * q) for q in (.36, .72)]; c = [('#3f8fc4', '#2c6a96'), ('#e0566b', '#b23a50')]; xs = [mix(-300, X0 + 2 * M_, ez(a, 0, .9)), mix(-900, X0 + 6 * M_, ez(a, 0, .9))]
    b = trail(1) + ''.join(g(car(*c[i]), xs[i], GR + 6 - 26 * max(0, sin(pi * min(1, h[i]))) * (h[i] < .98), M_ * 3.86 / 380) for i in (0, 1)) + ruler(X0, GR + 44, M_, 8) + g(kang(t, 'stand', arm=(80, 160 + 12 * sin(t * 8))), 1190, GR + 6, .5, -1); im = over(view('outback', .5, .7, 1.0), b)
    for i in range(9): T(im, str(i), X0 + i * M_, GR + 84, 26, 1, '#7a3b10')
    for i in (0, 1):
        if h[i] > .05: T(im, str(i + 1), X0 + (2 + 4 * i) * M_, GR - 210, int(110 * h[i]), 1, c[i][1])
    return im
def k_tail(t):
    a = t - at(405, 3) + Z; w = 9 * sin(a * 3.2) * (1 - .75 * ez(a, 1.6, 2.6)); p = [list(q) if isinstance(q, list) else q for q in among('air', 'low', .35)]; k = 46 * sin(a * 3.2 - .5) * (1 - .6 * ez(a, 1.6, 2.6)); p[1] = [y + k * v for y, v in zip(p[1], (1, .7, .3, 0, 0, 0, 0, 0))]
    b = shadow(640, 664, 150) + '<path d="M640 660L590 560H690Z" fill="#8c6a4a"/><path d="M640 660L590 560H690Z" fill="none" stroke="#6b4a2f" stroke-width="6" stroke-linejoin="round"/>' + g(kang(t, p, tail=0), 0, 0, 1.45).join((f'<g transform="translate(640 522) rotate({w:.1f}) translate(-10 0)">', glow(-262, -150 + k, 150, 62, ez(a, .3, .8) * (.75 + .25 * sin(t * 6))) + '</g>'))
    return over(view('outback', .5, 1, 1.05), b)
def openhand(c='#e3b088', d='#c48b62'):
    """An open hand from above, fingers up; the palm is about 420 wide around 0,0."""
    F_ = ((-165, -90, -236, -270), (-62, -120, -84, -356), (48, -120, 52, -366), (152, -100, 186, -310)); return f'<path d="M-140 160C-150 260 -160 340 -170 460H170C160 340 160 260 150 150Z" fill="{c}"/>' + ''.join(f'<path d="M{a} {b}L{x} {y}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for (a, b, x, y), w in zip(F_, (82, 92, 94, 88))) + f'<path d="M150 120L330 -10" stroke="{c}" stroke-width="100" stroke-linecap="round"/><path d="M-212 -60C-216 -150 -140 -160 0 -160S206 -150 204 -60C214 60 210 210 0 226C-200 220 -214 60 -212 -60Z" fill="{c}"/><path d="M-196 -66C-100 -36 40 -40 120 -96M-120 190C-90 120 0 40 190 60" stroke="{d}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".55"/><path d="M-110 -150V-190M-6 -158V-196M100 -150V-190" stroke="{d}" stroke-width="7" stroke-linecap="round" opacity=".6"/>'
def k_bean(t):
    a = t - at(406, 0) + .4; b = pop(t, at(406, 0) + max(1.2, D_(406, 0) * .74)); im = over(view('warm', .5, .5, 1.05), g(openhand(), 640, 440, 1.06) + g(newborn(t, .35), 545, 440, 1.12) + g(BEAN, 752, 446, .92 * b)); return im
def k_whatdo(t):
    a = t - at(406, 1) + Z; im = over(view('fur', .5, .8, 1.2), shadow(640, 520, 150, .3) + g(newborn(t, .5), 640, 470, mix(1.9, 2.1, ez(a, 0, 1.4)))); return big(im, pop(t, at(406, 1) + .5), 960, 230, 190)
CL = [(210, 690), (380, 600), (330, 470), (520, 400), (650, 300), (800, 236)]
def pocket(x, y, s, jo=''): return g(f'<path d="M-230 -6C-200 -60 200 -60 230 -8L220 40H-220Z" fill="#7d3f2a"/>{jo}<path d="M-240 -10C-150 50 150 52 240 -14C262 180 150 270 0 276C-160 270 -262 180 -240 -10Z" fill="#e2b08c"/><path d="M-240 -10C-150 50 150 52 240 -14" stroke="#a26a48" stroke-width="15" fill="none" stroke-linecap="round"/>' + ''.join(f'<path d="M{-190+i*54} {70+(i*61)%110}q8 18 2 40" stroke="#cf9873" stroke-width="7" fill="none" stroke-linecap="round"/>' for i in range(8)), x, y, s)
def k_climb(t):
    a = t - at(406, 2) + Z; u = ez(a, 0, D_(406, 2) + .5) ; x, y = spline(CL, min(.999, u)); x2, y2 = spline(CL, min(.999, u + .02)); r = math.degrees(math.atan2(y2 - y, x2 - x)) if u < .97 else 10; inn = ez(a, D_(406, 2) + .35, D_(406, 2) + .95); s, q = route(CL, u, lambda x, y: (x, y), '#fff3d6')
    n = g(newborn(t, 1), x + 90 * inn, y + 100 * inn, .8, rot=r); P = (930, 300, 1.05); im = view('fur', .5, .5, 1.05); return over(im, s + (n if inn <= 0 else '') + pocket(*P, jo=g(n, -P[0] / P[2], -P[1] / P[2], 1 / P[2]) if inn > 0 else ''))
def ball(t, s=1.):
    """A sleeping young one, curled up."""
    b = 1 + .02 * sin(t * 2); return g(f'<path d="M-150 60C-210 40 -200 -40 -150 -50" stroke="{JOED}" stroke-width="26" fill="none" stroke-linecap="round"/><ellipse rx="150" ry="{104*b:.1f}" fill="{JOE}"/><path d="M-70 84C-20 104 70 100 120 66L150 84C90 126 -40 128 -90 108Z" fill="{JOED}"/>', 0, 0, s) + g(head_(t, JOE, JOED, CREAM, .35, .9, True), 90 * s, -20 * s, 1.7 * s, rot=12)
def k_pouch(t):
    a = t - at(407, 0) + .4; o = ez(a, D_(407, 0) * .55, D_(407, 0) * .55 + .4); im = over(view('fur', .5, .5, 1.05), '<path d="M250 170C420 80 860 80 1030 170C1120 420 960 660 640 670C320 660 160 420 250 170Z" fill="#a26a48"/><path d="M290 196C440 120 840 120 990 196C1060 410 920 620 640 628C360 620 220 410 290 196Z" fill="#8a4332"/><path d="M340 250C480 190 800 190 940 250C980 420 860 580 640 586C420 580 300 420 340 250Z" fill="#a8583f"/>' + g(ball(t, 1.1), 540, 440) + heart_(560, 254 - 10 * sin(t * 2), .9) + heart_(400, 260 + 10 * sin(t * 2), .6) + (g('<path d="M0 -64C34 -20 46 4 46 26C46 54 26 70 0 70S-46 54 -46 26C-46 4 -34 -20 0 -64Z" fill="#fffdf6" stroke="#d9e3ea" stroke-width="6"/><path d="M-22 26q2 20 18 24" stroke="#d9e3ea" stroke-width="7" fill="none" stroke-linecap="round"/>', 858, 330 + 8 * sin(t * 3), 1.0 * o) if o > .03 else '')); return im
def k_grow(t):
    a = t - at(407, 1) + Z; n = D_(407, 1); j = .35 * ez(a, .4, .9) + .25 * ez(a, 1.1, 1.6) if a < n * .66 else mix(.0, 1., ez(a, n * .66, n * .66 + .6)); k = 1.0; j = j if a >= n * .66 else 0; bump = 1 + .1 * ez(a, .3, .8) + .1 * ez(a, 1.0, 1.5)
    s = 1.5; b = shadow(610, 672, 200) + g(kang(t, 'stand', DOE, DOED, pouch=1, joey=j, arm=(80, 120), arm2=(84, 120), head=14, thick=bump), 610, 668, s); return over(view('outback', .5, 1, mix(1.0, 1.12, ez(a, 0, n))), b)
def k_hello(t):
    a = t - at(407, 2) + Z; im = over(view('fur', .5, .5, 1.0), pocket(560, 380, 1.5, g(head_(t, JOE, JOED, CREAM, .35, 1., False, mouth=.6 * abs(sin(t * 9)) * (a < 1.4)), -80, mix(120, -70, ez(a, 0, .35)), 2.1) + g(limb([(0, 30), (14, -58)], [34, 24], JOED) + f'<path d="M4 -70L-6 -92M16 -76V-100M28 -70L40 -90" stroke="{JOED}" stroke-width="11" stroke-linecap="round"/><circle cx="16" cy="-64" r="19" fill="{JOED}"/>', 176, 0, 1.25, rot=8 + 20 * sin(t * 9)))); p = pop(t, at(407, 2) + .1); T(im, 'שָׁלוֹם, עוֹלָם!', 960, 120, int(74 * p), 1, '#b8452a') if p > .05 else 0; return im
def mum(t, x, joey=0., f=1, y=660, s=1.25, **k): return shadow(x, y + 4, 170) + g(kang(t, 'stand', DOE, DOED, pouch=1, joey=joey, arm=k.pop('arm', (84, 125)), arm2=k.pop('arm2', (90, 125)), **k), x, y, s, f)
def small(t, x, y, s=.55, per=.6, h=90, f=1, **k): return hopper(t, x, y, s, per, h, f, c=JOE, d=JOED, short=.3, ears=1.05, **k)
def k_out(t):
    a = t - at(407, 3) + Z; x = 640 + 430 * abs(((a / 3.2) % 2) - 1) * 1 if False else 620 + 190 * a; return over(view('outback', .5, 1, 1.05), mum(t, 330, head=8) + small(a, x, 670) + TUFT(1130, 690, 1.0))
POUCHX, POUCHY = 330 + 1.25 * 12, 660 - 1.25 * 140
def k_back(t):
    a = t - at(407, 4) + Z; n = D_(407, 4); s0, s1 = n * .5, n * .5 + .75; fx, fy = mix(1240, 880, ez(a, 0, 1.0)) + 20 * sin(t * 3), 380 + 26 * sin(t * 4) - 60 * ez(a, s1, s1 + 1); u = cl((a - s0) / (s1 - s0)); b = ''
    if u < 1:
        x, y = mix(760, POUCHX + 40, u), mix(668, POUCHY + 10, u) - 60 * 4 * u * (1 - u)
        jump = 46 * max(0, sin(pi * cl((a - .9) / .35))) * (a < 1.3); b = g(kang(t, 'stand' if u == 0 else 'air', JOE, JOED, short=.3, ears=1.05, arm=(110, 170) if a > .9 and u == 0 else None, arm2=(120, 165) if a > .9 and u == 0 else None, mouth=.8 if a > .9 else 0), x, y - jump, mix(.55, .46, u), 1 if u == 0 else -1, rot=-22 * u * 1)
        m = mum(t, 330, head=8)
    else:
        k = ez(a, s1 + .45, s1 + .8); m = mum(t, 330, joey=k * (1 if a < s1 + 1.4 else 1), head=16); f = 1 - ez(a, s1 + .3, s1 + .45)
        if f > .02: m += g(limb([(0, 20), (-6, -40)], [20, 14], JOED) + limb([(22, 20), (34, -44)], [20, 14], JOE) + g('<path d="M-8 8C-14 -22 -8 -50 4 -54C16 -48 14 -16 12 8Z" fill="%s"/>' % JOED, -6, -36, rot=-10) + g('<path d="M-8 8C-14 -22 -8 -50 4 -54C16 -48 14 -16 12 8Z" fill="%s"/>' % JOE, 34, -42, rot=14 + 8 * sin(t * 20)), POUCHX + 26, POUCHY + 6, 1.1 * f)
    return over(view('outback', .5, 1, 1.05), m + b + g(fly(t), fx, fy, .9) + (big_mark(760, 380) if .95 < a < s0 else ''))
def big_mark(x, y): return f'<path d="M{x} {y}v52" stroke="#d2452f" stroke-width="20" stroke-linecap="round"/><circle cx="{x}" cy="{y+86}" r="12" fill="#d2452f"/>'
def k_friends(t):
    a = t - at(408, 0) + .4; im = over(view('gum', .5, 1, 1.0), flat(g(koala(t, hug=False), 800, 634, .95), '#5c7a52') + flat(g(wombat(t), 1060, 660, .95), '#5c7a52') + mum(t, 330, joey=1)); im = big(im, pop(t, at(408, 0) + .8), 800, 280, 110); return big(im, pop(t, at(408, 0) + 1.1), 1060, 400, 110)
def zzz(im, t, x, y):
    for i in range(3):
        u = (t * .4 + i / 3) % 1; T(im, 'z', x + 70 * u + 10 * sin(t * 2 + i), y - 130 * u, int(30 + 40 * u), sin(pi * u), '#5b6f8a')
    return im
def k_koala(t):
    a = t - at(408, 1) + Z; b = '<path d="M770 -40C740 200 800 460 780 760H930C900 460 900 200 900 -40Z" fill="#e9e0cf"/><path d="M810 80q10 90 0 180M860 330q12 90 -2 190M816 560q8 60 0 130" stroke="#cbbba0" stroke-width="11" fill="none" stroke-linecap="round"/><path d="M820 560C660 520 420 540 260 500" stroke="#dccfb6" stroke-width="52" fill="none" stroke-linecap="round"/>' + ''.join(g('<path d="M0 0C16 34 16 80 0 118C-16 80 -16 34 0 0Z" fill="%s"/>' % ('#6f9f73', '#5a8a66', '#86b184')[i % 3], 60 + (i * 137) % 640, -30 + (i * 71) % 130, 1.3, rot=(i * 47 % 80) - 40 + 4 * sin(t * 1.5 + i)) for i in range(26)) + ''.join(g('<path d="M0 0C16 34 16 80 0 118C-16 80 -16 34 0 0Z" fill="%s"/>' % ('#6f9f73', '#5a8a66', '#86b184')[i % 3], 230 + i * 22, 500, 1, rot=60 - i * 30) for i in range(5))
    im = over(view('gum', .8, .8, 1.25), b + g(koala(t), 640, 512, 1.35)); label(im, 'קוֹאָלָה', 1080, 150, ez(a, .3, .8), 66); return zzz(im, t, 730, 160)
def k_wombat(t):
    a = t - at(408, 2) + Z; d = ''.join(f'<circle cx="{700-((t*1.6+i*.13)%1)*(330+i%4*50):.0f}" cy="{610-260*4*((t*1.6+i*.13)%1)*(1-((t*1.6+i*.13)%1))*(.5+i%3*.25):.0f}" r="{9+i%3*5}" fill="{("#8a5a34","#a4703f","#6f4526")[i%3]}"/>' for i in range(14)); im = over(view('gum', .4, 1, 1.15), '<path d="M640 680C660 470 860 360 1040 380C1200 400 1290 520 1300 690V740H640Z" fill="#a4703f"/><path d="M700 690C700 560 790 490 880 500C970 512 1010 590 1010 690Z" fill="#4a2d1a"/>' + d + g(wombat(t, 1), 600, 668, 1.5)); label(im, 'ווֹמְבָּט', 260, 170, ez(a, .3, .8), 66); return im
def k_all(t):
    a = t - at(408, 3) + Z; j = lambda i: 26 * abs(sin(t * 4 + i)); im = over(view('gum', .5, 1, 1.0), mum(t, 300, joey=1) + shadow(730, 660, 110) + g(koala(t, False, False), 730, 634 - j(1), .98) + shadow(1050, 660, 150) + g(wombat(t), 1040, 656 - j(2), .95) + heart_(520, 220, pop(t, at(408, 3) + .5)) + heart_(890, 260, pop(t, at(408, 3) + .8) * .8)); T(im, 'חַיּוֹת כִּיס', 700, 100, 84, ez(a, .3, .7), '#b8452a'); return im
def k_box(t):
    a = t - at(409, 0) + .4; f = ez(a, D_(409, 0) * .62, D_(409, 0) * .62 + .3); q = a * 7; P = lambda s: ((62 + 34 * max(0, sin(q + s)) * f, 96 + 10 * max(0, sin(q + s)) * f), (62 + 34 * max(0, sin(q + s + pi)) * f, 100)); d = 12 * sin(a * 3.5) * f; A, B_ = P(0), P(1.6)
    b = shadow(430, 668, 180) + shadow(850, 668, 180) + g(kang(t, 'stand', arm=A[0], arm2=A[1], thick=1.1), 440 + d, 664, 1.4, rot=-3 + 2 * sin(a * 3.5)) + g(kang(t + 1, 'stand', '#b5623a', '#8a4526', arm=B_[0], arm2=B_[1], thick=1.1), 840 + d, 664, 1.4, -1, rot=3 + 2 * sin(a * 3.5)); h = max(0, sin(q)) ** 6 * f
    if h > .05: b += g('<path d="M0 -60L14 -20L56 -30L26 4L50 40L8 24L-10 62L-20 22L-60 30L-32 -2L-54 -36L-14 -22Z" fill="#ffd93b" stroke="#e8643c" stroke-width="6" stroke-linejoin="round"/>', 640 + d, 372, .9 * h)
    return over(view('outback', .5, 1, 1.05), b)
def k_strong(t):
    a = t - at(409, 1) + Z; u = ez(a, .3, .9); b = shadow(520, 668, 190) + g(kang(t, 'stand', arm=(mix(62, -48, u), mix(96, 62, u)), arm2=(mix(62, 20, u), mix(100, 96, u)), thick=1.14, mouth=.4 * u, head=-10 * u), 520, 664, mix(1.4, 1.62, u)) + shadow(mix(850, 1010, u), 668, 170) + g(kang(t + 1, among('stand', 'low', u), '#b5623a', '#8a4526'), mix(850, 1010, u), 664, 1.3, -1); return over(view('outback', .5, 1, 1.05), b)
def k_bye(t):
    a = t - at(409, 2) + Z; w = lambda i: (80, 116 + 26 * sin(t * 9 + i)); return over(view('sunset', .5, .95, 1.0), shadow(330, 656, 160) + g(kang(t, 'stand', arm2=w(0), mouth=.5), 330, 652, 1.2) + shadow(960, 656, 150) + g(kang(t + .7, 'stand', DOE, DOED, pouch=1, joey=1, arm2=w(1), arm=(80, 140)), 960, 652, 1.12, -1) + shadow(640, 676, 80) + g(kang(t + .3, 'stand', JOE, JOED, short=.3, ears=1.05, arm2=w(2)), 610, 672, .66))
def k_hopall(t):
    a = t - at(409, 3) + Z; n = END - at(409, 3) + Z; b = ''; x = lambda i: -60 + 118 * a + i
    b += hopper(a + .2, x(690), 610, .98, .9, 150) + g(koala(t, False, False), x(60), 604 - 70 * abs(sin(a * 3.6 + 1)), .6) + hopper(a + .5, x(330), 636, .9, .9, 140, c=DOE, d=DOED, pouch=1, joey=1) + g(wombat(t), x(-180), 646 - 50 * abs(sin(a * 4 + 2)), .6) + small(a, x(930), 660, .55, .62, 120) + small(a + .3, x(-400), 664, .55, .58, 130)
    return over(view('sunset', .5, .95, 1.0), b)
Z = .35
SHOTS = [(0, k_title), (at(401, 0) - .3, k_sunset), (at(401, 1) - Z, k_fly), (at(401, 2) - Z, k_riddle), (at(401, 3) + D_(401, 3) * .42, k_reveal), (at(402, 0) - .4, k_clock), (at(402, 1) - Z, k_south), (at(402, 2) - Z, k_joined), (at(402, 3) - .2, k_cross), (at(402, 4) - .1, k_green), (at(402, 5) - Z, k_arrive), (at(403, 0) - .4, k_drift), (at(403, 1) - Z, k_trees), (at(403, 2) - Z, k_down), (at(403, 3) - Z, k_dry), (at(404, 0) - .4, k_giant), (at(404, 1) - Z, k_tall), (at(404, 2) - Z, k_toe), (at(405, 0) - .4, k_spring), (at(405, 1) - Z, k_leap), (at(405, 2) - Z, k_cars), (at(405, 3) - Z, k_tail), (at(406, 0) - .4, k_bean), (at(406, 1) - Z, k_whatdo), (at(406, 2) - Z, k_climb), (at(407, 0) - .4, k_pouch), (at(407, 1) - Z, k_grow), (at(407, 2) - Z, k_hello), (at(407, 3) - Z, k_out), (at(407, 4) - Z, k_back), (at(408, 0) - .4, k_friends), (at(408, 1) - Z, k_koala), (at(408, 2) - Z, k_wombat), (at(408, 3) - Z, k_all), (at(409, 0) - .4, k_box), (at(409, 1) - Z, k_strong), (at(409, 2) - Z, k_bye), (at(409, 3) - Z, k_hopall)]
# ---- pictures for the page. js/hop.js places the game's pictures on a board of 1000 x 1150.
SHAPE = {'circle': ('#2f86c9', '<circle r="58" fill="C"/>'), 'triangle': ('#3f9a4f', '<path d="M0 -62L66 50H-66Z" fill="C" stroke="C" stroke-width="10" stroke-linejoin="round"/>'), 'square': ('#8a55b8', '<path d="M-52 -52H52V52H-52Z" fill="C" stroke="C" stroke-width="8" stroke-linejoin="round"/>'),
         'star': ('#e39a12', '<path d="M' + 'L'.join(f'{(70 if i%2==0 else 31)*sin(i*pi/5):.1f} {4-(70 if i%2==0 else 31)*cos(i*pi/5):.1f}' for i in range(10)) + 'Z" fill="C" stroke="C" stroke-width="7" stroke-linejoin="round"/>'), 'heart': ('#dc3f63', '<path d="M0 60C-104 -4 -72 -78 -34 -66C-14 -62 -2 -46 0 -34C2 -46 14 -62 34 -66C72 -78 104 -4 0 60Z" fill="C"/>'),
         'moon': ('#4a5aa8', '<path d="M18 -64C-34 -62 -62 -26 -62 4C-62 40 -30 68 8 68C36 68 56 52 64 34C20 48 -14 26 -14 -12C-14 -34 0 -54 18 -64Z" fill="C"/>')}
SHAPE = {n: b.replace('C"', c + '"') for n, (c, b) in SHAPE.items()}
STONE = '<path d="M14 118C4 60 50 14 132 12C220 8 262 54 258 112C256 176 214 206 136 208C60 210 20 180 14 118Z" fill="#a08a78"/><path d="M14 104C6 52 52 12 132 10C218 8 262 48 258 100C254 152 212 178 136 180C60 182 20 156 14 104Z" fill="#efe4d2"/><path d="M40 84C50 46 90 30 138 30" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".9"/>'
def art():
    A = HERE + '/../../assets/'; t = 1.0; gs = lambda b: alone(420, 420, g(b, 238, 372, .82)); hi = dict(arm2=(80, 124))
    P = {'kangaroo': doc(1200, 800, 'outback', shadow(480, 742, 190) + g(kang(t, 'stand', DOE, DOED, pouch=1, joey=1, **hi), 480, 738, 1.55) + hopper(.42, 880, 744, .7, .95, 60, c=JOE, d=JOED, short=.3, ears=1.05), 120),
         'kangaroo-sit': gs(kang(t, 'low', DOE, DOED, pouch=1)), 'kangaroo-air': gs(kang(t, 'air', DOE, DOED, pouch=1)), 'kangaroo-home': gs(kang(t, 'stand', DOE, DOED, pouch=1, joey=1, **hi)), 'kangaroo-joey': gs(kang(t, 'stand', JOE, JOED, short=.3, ears=1.05, **hi)),
         'kangaroo-ground': alone(1000, 1150, '<rect width="1000" height="1150" fill="#e3935a"/>' + ''.join(f'<path d="M{x} {y}q50 -16 100 0t100 0" stroke="#d27d44" stroke-width="9" fill="none" stroke-linecap="round" opacity=".7"/>' for x, y in ((60, 120), (640, 90), (320, 330), (760, 420), (90, 560), (480, 700), (720, 860), (120, 900), (420, 1060))) + ''.join(TUFT(x, y, s, '#b98a2f') for x, y, s in ((90, 330, 1.1), (920, 250, 1), (940, 690, 1.2), (70, 780, .9), (880, 1080, 1.1), (110, 1110, 1)))),
         'kangaroo-stone': alone(272, 218, STONE), **{f'kangaroo-shape-{n}': alone(160, 160, g(b, 80, 80)) for n, b in SHAPE.items()},
         'fact-kangaroo-journey': alone(800, 600, f'<rect width="800" height="600" fill="{SEA_C}"/>' + f'<g transform="translate(-70 40) scale(.745)">{gond(t)}' + route(WAY, .985, lambda x, y: (x, y))[0] + g(poss(t), 952, 306, .52) + '</g>'),
         'fact-kangaroo-jump': doc(800, 600, 'outback', '<g transform="translate(-36 60) scale(.68)">' + two() + trail(1) + g(kang(t, 'air'), *arc(.5), .62) + '</g>' + ''.join(f'<path d="M{78+i*80.2:.0f} 500v{26 if i%8 else 40}" stroke="#7a3b10" stroke-width="7" stroke-linecap="round"/>' for i in range(9)) + '<path d="M78 500H720" stroke="#7a3b10" stroke-width="7" stroke-linecap="round"/>', 120),
         'fact-kangaroo-bean': alone(800, 600, '<rect width="800" height="600" fill="#ffe3b8"/>' + g(openhand(), 400, 380, .92) + g(newborn(t, .3), 315, 380, 1.0) + g(BEAN, 500, 386, .82)),
         'fact-kangaroo-pouch': alone(800, 600, f'<g transform="scale(.667)">{SCENES["fur"]}</g>' + g(pocket(0, 0, 1.12, g(head_(t, JOE, JOED, CREAM, .35, 1.), -60, -70, 2.0)), 410, 330)),
         'fact-kangaroo-giant': doc(800, 600, 'outback', shadow(520, 564, 210) + g(giant(t, arm=(40, 95), arm2=(50, 100)), 490, 560, 1.42) + shadow(130, 564, 60) + g(person(t, 0, (150, -12), **TO[4]), 130, 560, 1.95), 200),
         'fact-kangaroo-family': doc(800, 600, 'gum', shadow(180, 560, 130) + g(kang(t, 'stand', DOE, DOED, pouch=1, joey=1), 180, 556, .98) + shadow(420, 560, 80) + g(koala(t, False, False), 420, 536, .86) + shadow(650, 560, 120) + g(wombat(t), 636, 556, .74), 130)}
    for n, s in P.items(): open(A + n + '.svg', 'w').write(s)
    c = 5; sh = Image.new('RGB', (c * 384, -(-len(P) // c) * 300), '#88aacc')
    for i, (n, s) in enumerate(P.items()):
        w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); W_ = min(376, 292 * w // h); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W_, output_height=W_ * h // w))).convert('RGBA'); sh.paste(im, (i % c * 384, i // c * 300), im); print(n, len(s) // 1024, 'KB')
    sh.save('out/kangaroo-art.png')
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__':
    if sys.argv[1] == 'art': art()
    else: world(); lands(); film.main(still, raw, END, 'kangaroo')
