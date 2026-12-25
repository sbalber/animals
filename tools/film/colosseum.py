"""The colosseum film and the page's pictures. Run inside video-work/: python3.11 ../tools/film/colosseum.py sheet 2,10,30 | render | art
All drawings are original; the map uses Natural Earth land outlines (public domain)."""
import re
from pyramids import *
from colosseum_timeline import D as DUR, at, END
D_ = lambda k, i: DUR[str(k)][i]
rad = math.radians
def over(im, b):
    """film.over, also when the drawing covers the whole frame: then the PNG comes without transparency."""
    p = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=alone(W, H, b).encode()))).convert('RGBA'); im.paste(p, (0, 0), p); return im
LIT, WALL, SHADE, EDGE, DARK = '#f3dfb4', '#e6ca96', '#c9a36c', '#a87f4c', '#5e412c'    # travertine: ledges, wall, shaded side, lines, the inside of an arch
MARBLE = dict(LIT='#fdf3dc', WALL='#f2dfba', SHADE='#d6b98b', EDGE='#b3905f', DARK='#6b4a33')   # when it was new
BRICKC, WOOD, WOODD, ROPE = '#cd7f55', '#a9764a', '#7a5230', '#d8b878'
line = lambda p: 'M' + 'L'.join(map(f1, p))

# ---- the building seen from the ground: a drum of radius 500; y is up from the ground, the eye is at the height of the first storey
HS = [0, 106, 206, 304, 402]; BAYS = 22
def on(th, h, R=500.): return R * sin(th), -h + 48 * (1 - h / 120) * cos(th) * R / 500
def arc(a, b, h, R=500., n=None): n = n or max(2, int(abs(b - a) / .12)); return [on(mix(a, b, i / n), h, R) for i in range(n + 1)]
def opening(a, b, lo, spring, top, R):
    m, w, k = (a + b) / 2, (b - a) / 2, .552; q = lambda x, y: f1(on(m + x * w, y, R)); r = top - spring
    return f'M{q(-1, lo)}L{q(-1, spring)}C{q(-1, spring+k*r)} {q(-k, top)} {q(0, top)}C{q(k, top)} {q(1, spring+k*r)} {q(1, spring)}L{q(1, lo)}Z'
def ring_(s, a, b, R, c, statue=0, seed=0):
    """One storey between two angles of the drum: wall, arches or small windows, half-columns, ledges."""
    lo, hi = HS[s], HS[s + 1]; h = hi - lo; d = pi / BAYS; first, last = math.ceil((a + pi / 2) / d - .01), int((b + pi / 2) / d + .01); jamb, dark, col, cap, stat = '', '', '', '', ''
    for i in range(first, last):
        u = -pi / 2 + i * d; v = u + d; m = (u + v) / 2
        if abs(m) > 1.5: continue
        if s < 3:
            p, q = u + .23 * d, v - .23 * d; k = .2 * d * sin(m); jamb += opening(p, q, lo + 4, lo + .5 * h, lo + .76 * h, R); dark += opening(p + max(0, -k) , q - max(0, k), lo + 4, lo + .5 * h, lo + .74 * h, R)
            if statue and s: x, y = on(m, lo + 6, R); e = cos(m); stat += f'M{x-9*e:.1f} {y:.1f}L{x-7*e:.1f} {y-30:.1f}Q{x:.1f} {y-40:.1f} {x+7*e:.1f} {y-30:.1f}L{x+9*e:.1f} {y:.1f}ZM{x-5.5*e:.1f} {y-43:.1f}a{5.5*e:.1f} 6 0 1 0 {11*e:.1f} 0a{5.5*e:.1f} 6 0 1 0 {-11*e:.1f} 0Z'
        elif i % 2 == seed % 2: p, q = m - .16 * d, m + .16 * d; dark += 'M' + 'L'.join(f1(on(x, y, R)) for x, y in ((p, lo + 34), (p, lo + 60), (q, lo + 60), (q, lo + 34))) + 'Z'
    for i in range(first, last + 1):
        u = -pi / 2 + i * d
        if abs(u) > 1.5: continue
        w = cos(u); col += f'<path d="M{f1(on(u, lo + 3, R))}L{f1(on(u, hi - 15, R))}" stroke-width="{(7.5 if s < 3 else 5) * w + .6:.1f}"/>'; cap += f'<path d="M{f1(on(u, hi - 17, R))}L{f1(on(u, hi - 12, R))}M{f1(on(u, lo + 1, R))}L{f1(on(u, lo + 7, R))}" stroke-width="{(13 if s < 3 else 9) * w + .6:.1f}"/>'
    e = arc(a, b, hi - 6, R); f = arc(a, b, hi - 12, R); o = f'<path d="{poly(arc(a, b, lo, R) + arc(a, b, hi, R)[::-1])}" fill="url(#cw)"/>'
    o += f'<path d="{jamb}" fill="{c["SHADE"]}"/><path d="{dark}" fill="{c["DARK"]}"/>' + (f'<path d="{stat}" fill="{c["LIT"]}" opacity=".85"/>' if stat else '')
    if s == 3: o += f'<path d="{line(arc(a, b, lo + 70, R))}" stroke="{c["EDGE"]}" stroke-width="5" stroke-dasharray="5 9" fill="none" opacity=".7"/>'
    return o + f'<g stroke="{c["LIT"]}">{col}</g><g stroke="{c["LIT"]}">{cap}</g><path d="{line(f)}" stroke="{c["EDGE"]}" stroke-width="4" fill="none" opacity=".55"/><path d="{line(e)}" stroke="{c["LIT"]}" stroke-width="{10 if s < 3 else 13}" fill="none"/>'
def drumfill(c, k=1.): return f'<defs><linearGradient id="cw" gradientUnits="userSpaceOnUse" x1="-500" x2="500" y1="0" y2="0"><stop offset="0" stop-color="{hexmix(c["WALL"], c["SHADE"], .55*k)}"/><stop offset=".25" stop-color="{c["WALL"]}"/><stop offset=".6" stop-color="{c["WALL"]}"/><stop offset="1" stop-color="{c["SHADE"]}"/></linearGradient></defs>'
NOW = dict(LIT=LIT, WALL=WALL, SHADE=SHADE, EDGE=EDGE, DARK=DARK)
def whole(n=4., masts=1., statue=1, c=MARBLE):
    """The Colosseum when it was new, 1000 wide; n of its four storeys stand and the next one goes round."""
    o = drumfill(c); a = -pi / 2
    if n >= 4 and masts: o += ''.join(f'<path d="M{f1(on(-pi/2+i*pi/BAYS, 396))}L{f1(on(-pi/2+i*pi/BAYS, 396+44*masts))}" stroke="{WOODD}" stroke-width="{1.6+3*cos(-pi/2+i*pi/BAYS):.1f}" stroke-linecap="round"/>' for i in range(1, BAYS))
    for s in range(4):
        q = cl(n - s)
        if int(q * BAYS): o += ring_(s, a, a + pi * int(q * BAYS) / BAYS, 500, c, statue)
    return o
CUT = [(.44, .40), (.34, .30), (.22, .20), (.12, .10)]      # where the outer wall ends today, storey by storey
@lru_cache(None)
def ruin():
    """The Colosseum today: on the right the outer wall fell, and the lower wall behind it is seen."""
    a = -pi / 2; b = pi / 2; R = 440; o = drumfill(NOW, .4); inner = dict(NOW, WALL='#dcbc88'); top = arc(-.1, b, 226, R, 22); jag = [6, 20, 14, 30, 22, 8, 16, 2, 12, 26, 10, 18, 4, 14, 6, 20, 8, 0, 10, -8, 2, -14, -20]
    o += f'<path d="{poly(arc(-.1, b, 200, R, 22) + [(x, y - j) for (x, y), j in zip(top, jag)][::-1])}" fill="#d3b07c"/>' + ring_(0, -.1, b, R, inner) + ring_(1, -.1, b, R, inner)
    o += ''.join(ring_(s, a, a + pi * round((CUT[s][0] + pi / 2) / pi * BAYS) / BAYS, 500, NOW, 0) for s in range(4))
    x, y = zip(*[on(a + pi * round((CUT[s][0] + pi / 2) / pi * BAYS) / BAYS, h) for s, h in ((3, 402), (3, 304), (2, 304), (2, 206), (1, 206), (1, 106), (0, 106), (0, 0))])
    e = lambda v: mix(x[0] + 8, x[7] + 92, (v - y[0]) / (y[7] - y[0])); left = lambda v: next(x[i] for i in (0, 2, 4, 6) if v <= y[i + 1] + 1)     # the brick wall of today that holds the broken edge
    slope = 'M' + 'L'.join(f'{x[i]-3:.0f} {y[i]:.0f}' for i in range(8)) + f'L{e(y[7]):.0f} {y[7]-5:.0f}L{e(y[0]):.0f} {y[0]:.0f}Z'; v = [y[0] + 24 + k * 24 for k in range(int((y[7] - y[0]) / 24) - 1)]
    rows_ = ''.join(f'M{left(q)+4:.0f} {q:.0f}H{e(q)-4:.0f}' + f'M{mix(left(q), e(q), .35 + .3 * (k % 2)):.0f} {q:.0f}v22' for k, q in enumerate(v)); return o + f'<path d="{slope}" fill="{BRICKC}" stroke="#a9603d" stroke-width="3" stroke-linejoin="round"/><path d="{rows_}" stroke="#a9603d" stroke-width="2.5" opacity=".55"/>'
new_ = lru_cache(None)(whole)

# ---- the cat, grey with a white chest. Feet on y=0, about 110 tall when it sits
CG, CD, CW, CP = '#7f8796', '#5b6270', '#f7f3ea', '#f0a3a8'
def cathead(t, eye=1., yawn=0., look=0., wide=0., tilt=0.):
    """Seen from the front, 0,0 is the middle. eye 0 closes the eyes, wide makes them big."""
    tw = 7 * sin(t * 9) * ((t % 4.1) < .4); eye = 0 if (t % 3.9) < .13 else eye
    er = lambda f: g(f'<path d="M-15 8L-7 -27C-3 -31 14 -12 17 2Z" fill="{CG}"/><path d="M-8 2L-4 -18C2 -14 8 -6 9 0Z" fill="{CP}"/>', f * 17, -17, 1, f, rot=-f * 6 + tw * (f > 0))
    e = ''.join(f'<path d="M{x-7} -2q7 7 14 0" stroke="{K}" stroke-width="3.4" fill="none" {OUT}/>' if eye < .3 or yawn > .3 else f'<ellipse cx="{x}" cy="-3" rx="{7+1.5*wide:.1f}" ry="{(7.5+2*wide)*eye:.1f}" fill="#d8e36b"/><ellipse cx="{x+look*2.6:.1f}" cy="-3" rx="{3+1.8*wide:.1f}" ry="{(6+2*wide)*eye:.1f}" fill="{K}"/><circle cx="{x+1.5+look*2.6:.1f}" cy="-6" r="1.7" fill="#fff"/>' for x in (-12, 12))
    m = f'<path d="M-9 13C-11 {16+20*yawn:.0f} 11 {16+20*yawn:.0f} 9 13Z" fill="#8f3f46"/><ellipse cy="{16+11*yawn:.0f}" rx="{5*yawn:.1f}" ry="{4*yawn:.1f}" fill="{CP}"/>' if yawn > .05 else f'<path d="M-7 13q3.5 5 7 0q3.5 5 7 0" stroke="{K}" stroke-width="2.6" fill="none" {OUT}/>'
    return g(er(-1) + er(1) + f'<path d="M-32 2C-32 -34 32 -34 32 2C32 22 18 28 0 28S-32 22 -32 2Z" fill="{CG}"/><path d="M-7 -25L-5 -13M0 -26V-12M7 -25L5 -13M-31 4L-22 3M-29 12L-21 9M31 4L22 3M29 12L21 9" stroke="{CD}" stroke-width="3.6" {OUT}/><path d="M-3 -4C-8 4 -19 8 -16 17C-13 27 13 27 16 17C19 8 8 4 3 -4Z" fill="{CW}"/>{e}{m}<path d="M-4 7H4L0 11.5Z" fill="#d9707a" stroke="#d9707a" stroke-width="2" stroke-linejoin="round"/><path d="M-20 13L-40 10M-20 17L-39 20M20 13L40 10M20 17L39 20" stroke="#fff" stroke-width="1.7" {OUT} opacity=".9"/>', rot=tilt)
def cat(t, pose='sit', eye=1., yawn=0., look=0., wide=0., walk=0.):
    tl = 9 * sin(t * 1.9)
    if pose == 'sit':       # turned a little to the right, the tail round its side
        h = 1.4 * sin(t * 2.2); return f'<path d="M-26 -8C-58 0 -74 -22 {-66+tl*.4:.1f} {-46+tl:.1f}" stroke="{CG}" stroke-width="12" fill="none" {OUT}/><path d="M{-66+tl*.4:.1f} {-46+tl:.1f}l0 1" stroke="{CD}" stroke-width="12" {OUT}/><path d="M-36 0C-46 -34 -28 -66 -14 -76H18C32 -64 40 -30 34 0Z" fill="{CG}"/><path d="M-37 -30L-24 -26M-33 -44L-21 -39M36 -30L26 -27" stroke="{CD}" stroke-width="5" {OUT}/><path d="M-9 -76H15C24 -52 20 -26 16 -14H-8C-14 -30 -16 -54 -9 -76Z" fill="{CW}"/><path d="M-6 -40V-4M12 -40V-4" stroke="{CG}" stroke-width="14" {OUT}/><path d="M-9 -4h7M10 -4h7" stroke="{CW}" stroke-width="10" {OUT}/><path d="M-34 -4h10" stroke="{CW}" stroke-width="9" {OUT}/>' + g(cathead(t, eye, yawn, look, wide, -14 * yawn), 4, -88 + h - 3 * yawn)
    if pose == 'sleep':     # curled on its side, the head on the paws
        h = 2.6 * sin(t * 1.6); return f'<path d="M-66 -4C-84 -56 -30 {-68-h:.1f} 12 {-58-h:.1f}C52 {-50-h:.1f} 62 -24 54 0H-58Z" fill="{CG}"/><path d="M-46 {-46-h*.6:.1f}l7 14M-26 {-57-h:.1f}l5 16M-6 {-60-h:.1f}l3 16M14 {-57-h:.1f}l0 14" stroke="{CD}" stroke-width="5.5" {OUT}/><path d="M-62 -6C-52 4 10 2 34 -4" stroke="{CG}" stroke-width="13" fill="none" {OUT}/><path d="M20 -4H34" stroke="{CD}" stroke-width="13" {OUT}/>' + g(cathead(t + 50, eye if eye < .9 else 0., 0, look), 52, -25 + h * .3, .98, rot=7) + f'<path d="M36 -3h16M58 -3h14" stroke="{CW}" stroke-width="10" {OUT}/>'
    if pose == 'flop':      # on its back, all four paws in the air
        k = lambda i: 5 * sin(t * 2.4 + i); return f'<path d="M-62 -10C-88 -2 -98 {-14+tl:.1f} -90 {-28+tl:.1f}" stroke="{CG}" stroke-width="12" fill="none" {OUT}/><path d="M-70 -2C-80 -44 -30 -52 6 -46C36 -44 48 -20 40 0Z" fill="{CG}"/><path d="M-60 -22C-50 -44 0 -46 30 -34C10 -22 -34 -16 -60 -22Z" fill="{CW}"/>' + ''.join(f'<path d="M{x} -36L{x+dx+k(i):.1f} -66" stroke="{CG}" stroke-width="13" {OUT}/><path d="M{x+dx+k(i):.1f} -66l.1 -1" stroke="{CW}" stroke-width="14" {OUT}/>' for i, (x, dx) in enumerate(((-48, -10), (-30, 2), (6, -4), (20, 8)))) + g(cathead(t + 50, eye if eye < .9 else 0., yawn), 58, -22, .98, rot=74 + 3 * sin(t * 2))
    a = walk * 2 * pi; bob = 2.2 * abs(sin(a)); up = lambda p: max(0, cos(a + p)) * 7   # walking to the right
    lg = lambda x, p, c: f'<path d="M{x} -40Q{x+4+9*sin(a+p):.1f} {-22-up(p):.1f} {x+17*sin(a+p):.1f} {-5-up(p):.1f}" stroke="{c}" stroke-width="13" fill="none" {OUT}/><path d="M{x+17*sin(a+p):.1f} {-5-up(p):.1f}h5" stroke="{CW}" stroke-width="10" {OUT}/>'
    return lg(-38, 2.2, CD) + lg(34, .6, CD) + f'<path d="M-46 {-54-bob:.1f}C-76 -60 -74 -96 {-84+tl*.8:.1f} {-108+tl*.4:.1f}" stroke="{CG}" stroke-width="11" fill="none" {OUT}/><path d="M-52 {-34-bob:.1f}C-58 {-66-bob:.1f} -20 {-72-bob:.1f} 14 {-68-bob:.1f}C44 {-66-bob:.1f} 54 {-50-bob:.1f} 46 {-32-bob:.1f}C20 -22 -30 -24 -52 {-34-bob:.1f}Z" fill="{CG}"/><path d="M-32 {-66-bob:.1f}l3 14M-14 {-69-bob:.1f}l2 14M4 {-69-bob:.1f}l1 14" stroke="{CD}" stroke-width="5" {OUT}/>' + lg(-30, 0, CG) + lg(42, 3.4, CG) + g(cathead(t, eye, yawn, look or .5, wide), 58, -78 - bob, .95)

# ---- people of Rome. Feet on y=0, a grown-up is about 178 tall, facing right; the hands go to the points they are given
SKINS = ['#e3b088', '#c98f63', '#f0c6a0', '#a96f45', '#8f5a33']
def reach(S_, H_, a, b, f):
    """Elbow and hand of an arm from the shoulder S_ towards H_; f says to which side the elbow bends."""
    dx, dy = H_[0] - S_[0], H_[1] - S_[1]; d = max(6, math.hypot(dx, dy)); k = min(1, (a + b - .5) / d); dx, dy, d = dx * k, dy * k, d * k; c = cl((a * a + d * d - b * b) / (2 * a * d), -1, 1); q = math.atan2(dy, dx) + f * math.acos(c)
    return (S_[0] + a * cos(q), S_[1] + a * sin(q)), (S_[0] + dx, S_[1] + dy)
def hair_(k, c, trim):
    curl = ''.join(f'<circle cx="{31*cos(rad(v)):.1f}" cy="{-3+30*sin(rad(v)):.1f}" r="8.5" fill="{c}"/>' for v in range(188, 356, 21)); cap = f'<path d="M-33 0C-36 -46 36 -46 33 0C24 -18 -24 -18 -33 0Z" fill="{c}"/>'
    if k == 'girl': return f'<circle cx="-30" cy="-26" r="13" fill="{c}"/><circle cx="30" cy="-26" r="13" fill="{c}"/>' + cap + f'<path d="M-24 -20l-7 -7M24 -20l7 -7" stroke="{trim}" stroke-width="6" {OUT}/>'
    if k == 'woman': return f'<circle cx="-26" cy="-28" r="17" fill="{c}"/><path d="M-34 14C-40 -46 36 -48 33 -2C16 -22 -14 -20 -26 14Z" fill="{c}"/><path d="M-33 -10C-20 -30 18 -34 31 -13" stroke="{trim}" stroke-width="5" fill="none"/>'
    if k == 'laurel': return cap + curl + ''.join(f'<ellipse cx="{f*31*cos(rad(v)):.1f}" cy="{-8+22*sin(rad(v))*-1:.1f}" rx="10" ry="4.6" fill="{"#5f9d4e" if v%2 else "#7fbb5e"}" transform="rotate({-f*(v+50)} {f*31*cos(rad(v)):.1f} {-8-22*sin(rad(v)):.1f})"/>' for f in (-1, 1) for v in (5, 28, 51, 74)) + '<circle cy="-31" r="4.5" fill="#f2b632"/>'
    if k == 'sailor': return f'<path d="M-33 -4C-36 -46 36 -46 33 -4C18 -16 -18 -16 -33 -4Z" fill="{trim}"/><path d="M-32 -12C-46 -14 -50 -2 -52 8C-42 8 -36 0 -31 -6Z" fill="{trim}"/><path d="M-31 -11C-16 -22 16 -22 31 -11" stroke="#fff" stroke-width="5" fill="none"/>'
    if k == 'straw': return cap + f'<path d="M-48 -12C-30 -26 30 -26 48 -12C30 -6 -30 -6 -48 -12Z" fill="#f0d489"/><path d="M-26 -18C-24 -50 24 -50 26 -18Z" fill="#f0d489"/><path d="M-26 -20C-10 -26 10 -26 26 -20" stroke="{trim}" stroke-width="6" fill="none"/>'
    return cap + curl
def roman(t, h1=None, h2=None, walk=0., kind='man', skin=SKINS[0], cloth='#fff8ea', trim='#c8553d', hair='#3b281c', mood=1., look=.6, lean=0., kid=0, held='', wink=0., bend=(1, 1), sweat=0.):
    """held is drawn at the near hand. kid makes a child: the same head on a smaller body."""
    b = .7 if kid else 1.; a = walk * 2 * pi; Y = -104 * b - 2; far = hexmix(skin, '#3a2416', .2); long_ = kind in ('woman', 'laurel'); hem = -20 if long_ else -44 * b
    def leg_(x, p, c): s, l = (17 * b * sin(a + p), max(0, cos(a + p)) * 8) if walk else (0, 0); return f'<path d="M{x} {-50*b:.0f}L{x+s:.1f} {-7-l:.1f}" stroke="{c}" stroke-width="12.5" {OUT}/><path d="M{x+s:.1f} {-6-l:.1f}h9" stroke="#8a5a34" stroke-width="11" {OUT}/><path d="M{x+s-1:.1f} {-15-l:.1f}h2" stroke="#8a5a34" stroke-width="13"/>'
    def arm(x, H_, c, f):
        H_ = H_ or (x + 7 + (9 * sin(a + (pi if x > 0 else 0)) if walk else 1.5 * sin(t * 2 + x)), Y + 51 * b); E, h = reach((x, Y + 4), H_, 26 * b, 27 * b, f); return f'<path d="M{x} {Y+4:.0f}L{f1(E)}L{f1(h)}" stroke="{c}" stroke-width="{11.5*b+1:.1f}" fill="none" {OUT}/><path d="M{x} {Y+4:.0f}L{(x+E[0])/2:.1f} {(Y+4+E[1])/2:.1f}" stroke="{cloth if c == skin else hexmix(cloth, "#7a5230", .2)}" stroke-width="{17*b+1:.1f}" {OUT}/><circle cx="{h[0]:.1f}" cy="{h[1]:.1f}" r="{6.8*b+1:.1f}" fill="{c}"/>', h
    A2, _ = arm(-17 * b, h2, far, bend[1]); A1, P = arm(17 * b, h1, skin, bend[0]); flare = 4 * sin(a) if walk else 0
    body = f'<path d="M{-19*b:.0f} {Y-3:.0f}H{19*b:.0f}L{29*b+flare:.0f} {hem:.0f}H{-29*b+flare:.0f}Z" fill="{cloth}" stroke="{cloth}" stroke-width="6" {OUT}/><path d="M{-29*b+flare:.0f} {hem:.0f}H{29*b+flare:.0f}" stroke="{trim}" stroke-width="6" {OUT}/>'
    if kind == 'laurel': body += f'<path d="M-20 {Y-3}L22 {hem-6}L30 {hem-34}L4 {Y-4}Z" fill="{trim}"/>'
    else: body += f'<path d="M{-23*b:.0f} {Y+40*b:.0f}H{23*b:.0f}" stroke="{trim}" stroke-width="6" {OUT}/><path d="M-10 {Y-5:.0f}Q0 {Y+9:.0f} 10 {Y-5:.0f}" fill="{skin}"/>'
    hd = face(t, skin, wink=wink, mood=mood, look=look) + hair_(kind, hair, trim)
    if sweat: hd += ''.join(f'<path d="M{x} {-14+30*((t*.8+x*.03)%1):.0f}q-5 9 0 11q5 -2 0 -11Z" fill="#6cc3e6" opacity="{sweat*(1-((t*.8+x*.03)%1)):.2f}"/>' for x in (-26, 25))
    return f'<g transform="rotate({lean:.1f})">{leg_(-9*b, pi, far)}{leg_(9*b, 0, skin)}{A2}{body}{g(hd, 0, Y - 34 + (1.2*sin(t*2.1)))}{A1}{g(held, *P) if held else ""}</g>'
CLOTHS = [('#fff3dc', '#c8553d'), ('#e58a5a', '#fff3dc'), ('#7fb3c9', '#fff3dc'), ('#f2c24f', '#b8503a'), ('#9bbf72', '#fff3dc'), ('#c98bb4', '#fff3dc'), ('#fff8ea', '#2f7fa8')]
HAIRS = ['#3b281c', '#5b3a22', '#241a17', '#8a5a2e', '#b9803f']
def someone(i, t, **k): c = CLOTHS[(i * 3) % 7]; return roman(t + i * .7, **{**dict(kind=('man', 'woman', 'man', 'girl', 'woman', 'man', 'boy')[i % 7], kid=i % 7 in (3, 6), skin=SKINS[(i * 2) % 5], cloth=c[0], trim=c[1], hair=HAIRS[(i * 3) % 5]), **k})
GIRL = dict(kind='girl', kid=1, skin='#f0c6a0', cloth='#f2c24f', trim='#c8553d', hair='#6b3f22')
BOY = dict(kind='boy', kid=1, skin='#c98f63', cloth='#7fb3c9', trim='#fff3dc', hair='#241a17')

# ---- things
def pine(x, y, s, c='#5f9d5a', d='#4a8450'): return g(f'<path d="M-9 0C-4 -80 -14 -130 -8 -190H8C4 -130 10 -70 11 0Z" fill="#8a5f3d"/><path d="M-4 -150L-52 -206M4 -150L56 -208" stroke="#8a5f3d" stroke-width="8" {OUT}/><path d="M-130 -196C-150 -236 -96 -262 -66 -256C-40 -290 44 -292 66 -258C104 -266 150 -236 128 -196C80 -182 -80 -182 -130 -196Z" fill="{c}"/><path d="M-130 -196C-120 -214 120 -214 128 -196C80 -182 -80 -182 -130 -196Z" fill="{d}"/>', x, y, s)
def cypress(x, y, s, c='#4f8d5a'): return g(f'<path d="M-6 0V-30H6V0Z" fill="#8a5f3d"/><path d="M0 -270C34 -190 40 -60 22 -22H-22C-40 -60 -34 -190 0 -270Z" fill="{c}"/><path d="M8 -236C30 -170 34 -70 20 -22H4C14 -90 14 -170 8 -236Z" fill="#3f7a4c"/>', x, y, s)
def block(w=120, h=70, c=WALL, d=SHADE, l=LIT, k=18): return f'<path d="M{-w/2} 0V{-h}H{w/2}V0Z" fill="{c}"/><path d="M{w/2} 0V{-h}L{w/2+k} {-h-k*.7:.0f}V{-k*.7:.0f}Z" fill="{d}"/><path d="M{-w/2} {-h}L{-w/2+k} {-h-k*.7:.0f}H{w/2+k}L{w/2} {-h}Z" fill="{l}"/><path d="M{-w/2+12} {-h*.45:.0f}h18M{w*.12:.0f} {-h*.25:.0f}h22M{w*.05:.0f} {-h*.7:.0f}h14" stroke="{d}" stroke-width="4" {OUT}/>'
STONE = block(230, 74) + '<path d="M-115 0C-120 -10 -108 -16 -104 -6ZM104 0C108 -14 122 -12 124 0Z" fill="#7fb552"/>'      # a fallen stone, the cat's bed
GLYPH = {'I': (32, 'M0 -50V0M-9 -50H9M-9 0H9'), 'V': (48, 'M-17 -50L0 0L17 -50M-24 -50H-10M10 -50H24'), 'X': (56, 'M-17 -50L17 0M17 -50L-17 0M-24 -50H-10M10 -50H24M-24 0H-10M10 0H24'), 'L': (46, 'M-10 -50V0H16V-10M-18 -50H-2')}
def number(s, x=0, y=0, k=1., c='#a03a2c', w=8, o=1.):
    """A Roman number drawn with strokes, so the pictures need no font; x,y is its middle."""
    n = sum(GLYPH[l][0] for l in s); q = -n / 2; b = ''
    for l in s: b += f'<path transform="translate({q+GLYPH[l][0]/2:.0f} 25)" d="{GLYPH[l][1]}"/>'; q += GLYPH[l][0]
    return g(f'<g stroke="{c}" stroke-width="{w}" fill="none" {OUT}>{b}</g>', x, y, k, o=o)
def shard(n='LII'): return f'<path d="M-92 -34C-60 -66 -10 -56 30 -64C66 -70 96 -40 88 -8C98 26 66 40 40 58C6 66 -40 52 -66 58C-98 40 -84 4 -92 -34Z" fill="#c8693d"/><path d="M-82 -30C-56 -56 -10 -46 28 -54C58 -58 84 -36 78 -8C84 18 60 30 36 46C6 54 -38 42 -60 46C-86 30 -74 4 -82 -30Z" fill="#dd8a58"/>' + number(n, 0, -4, 1.15, '#5b2f1c', 8)
COIN = '<circle r="46" fill="#f2b632" stroke="#c98a1c" stroke-width="7"/><path d="M-14 -18C6 -30 24 -12 14 4C10 16 -4 20 -16 16" stroke="#c98a1c" stroke-width="7" fill="none" stroke-linecap="round"/>'
def gate(num, open_=0., c=MARBLE):
    """One arch of the ground floor from near by, 300 wide and 520 high, its number painted above it."""
    o = f'<path d="M-150 0V-520H150V0Z" fill="{c["WALL"]}"/><path d="M-98 0V-250C-98 -390 98 -390 98 -250V0Z" fill="{c["SHADE"]}"/><path d="M-80 0V-250C-80 -366 98 -384 98 -250V0Z" fill="{c["DARK"]}"/>'
    if open_: o += f'<path d="M-66 0V-240C-66 -340 84 -352 84 -240V0Z" fill="#ffd98a" opacity="{.75*open_:.2f}"/><path d="M-58 0h136l-14 -26h-108ZM-44 -26h108l-12 -24h-84Z" fill="#fff3d6" opacity="{.8*open_:.2f}"/>'
    o += ''.join(f'<path d="M{102*cos(rad(v)):.0f} {-252-104*sin(rad(v))-6:.0f}L{140*cos(rad(v)):.0f} {-252-146*sin(rad(v)):.0f}" stroke="{c["EDGE"]}" stroke-width="3" opacity=".45"/>' for v in range(12, 170, 24))
    return o + ''.join(f'<path d="M{x-17} 0V-446H{x+17}V0Z" fill="{c["LIT"]}"/><path d="M{x+6} 0V-446H{x+17}V0Z" fill="{c["SHADE"]}" opacity=".55"/><path d="M{x-25} 0V-22H{x+25}V0ZM{x-25} -446V-468H{x+25}V-446Z" fill="{c["LIT"]}"/>' for x in (-150, 150)) + number(num, 0, -418, .95) + f'<path d="M-150 -470H150V-520H-150Z" fill="{c["LIT"]}"/><path d="M-150 -474H150M-150 -500H150" stroke="{c["SHADE"]}" stroke-width="6"/>'
def crane(t, load, L=170, turn=0., s=1.):
    """A wooden crane; a man walks inside its wheel. The load hangs L below the tip."""
    tip = (170 + turn, -330); w = ''.join(f'<path d="M0 0L{62*cos(t*1.2+i*pi/4):.1f} {62*sin(t*1.2+i*pi/4):.1f}" stroke="{WOOD}" stroke-width="6"/>' for i in range(8)); sw = 5 * sin(t * 2.1)
    return g(f'<path d="M-150 -6H70" stroke="{WOODD}" stroke-width="16" {OUT}/><path d="M20 -6L{tip[0]} {tip[1]}M60 -6L{tip[0]} {tip[1]}" stroke="{WOOD}" stroke-width="13" {OUT}/><path d="M-130 -6L{tip[0]} {tip[1]}" stroke="{ROPE}" stroke-width="4"/><path d="M-60 -140L{tip[0]} {tip[1]}L{tip[0]+sw*.6:.1f} {tip[1]+L}" stroke="{ROPE}" stroke-width="5" fill="none"/><circle cx="-60" cy="-76" r="66" fill="none" stroke="{WOODD}" stroke-width="13"/>' + g(w, -60, -76) + g(roman(t, None, None, t * 1.2, kind='straw', cloth='#e58a5a', lean=6), -64, -16, .52) + f'<path d="M-96 -6L-60 -76L-24 -6" stroke="{WOODD}" stroke-width="9" fill="none" {OUT}/><circle cx="{tip[0]}" cy="{tip[1]}" r="12" fill="{WOODD}"/><path d="M{tip[0]+sw*.6:.1f} {tip[1]+L}l-34 26M{tip[0]+sw*.6:.1f} {tip[1]+L}l34 26" stroke="{ROPE}" stroke-width="4"/>' + g(load, tip[0] + sw * .6, tip[1] + L + 26 + 60, .85), s=s)
def poppy(x, y, s=1.): return g('<path d="M0 0Q3 -18 0 -34" stroke="#5f9d4e" stroke-width="3" fill="none"/><circle cx="-6" cy="-36" r="8" fill="#e2503f"/><circle cx="6" cy="-37" r="8" fill="#e2503f"/><circle cy="-42" r="8" fill="#ee6a52"/><circle cy="-37" r="3.4" fill="#3b281c"/>', x, y, s)
def swift(t, x, y, s=1., c='#4a4f63'): k = 12 * sin(t * 11 + x * .01); return g(f'<path d="M-44 {-8-k:.1f}Q-20 -14 0 0Q20 -14 44 {-8-k:.1f}Q18 2 6 8L12 22L0 14L-12 22L-6 8Q-18 2 -44 {-8-k:.1f}Z" fill="{c}"/>', x, y, s)
def loc(p, X, Y, s, lean=0., f=1):
    """A point of the picture in the units of a person who stands at X,Y."""
    x, y = (p[0] - X) / s * f, (p[1] - Y) / s; a = rad(-lean); return x * cos(a) - y * sin(a), x * sin(a) + y * cos(a)

# ---- the inside: rows of seats around the stage, each spectator a head and shoulders of colour
def tier(k, a, j=0.): return 640 + mix(262, 660, k) * cos(a), mix(436, 386, k) - mix(92, 322, k) * sin(a) - j
TUNICS = ['#e2694c', '#f2c24f', '#5f9fc9', '#fff3dc', '#8fbf6b', '#c98bb4', '#f0986a']
@lru_cache(None)
def seats():
    out = []
    for r in range(13):
        k = .1 + r * .069; n = int(mix(70, 176, k))
        for i in range(n):
            a = (i + .5 * (r % 2)) / n * 2 * pi; x, y = tier(k, a); h = (sin(i * 12.99 + r * 78.2) * 43758.5) % 1
            if min(abs((a - q + pi) % (2 * pi) - pi) for q in AISLES) * mix(262, 660, k) < 13 or any(abs((a - q + pi) % (2 * pi) - pi) < .05 and abs(k - w) < .08 for w in (.38, .72) for q in DOORS): continue
            out.append((x, y, mix(4.1, 5.6, k) * (1.0 + .35 * (y > 436)), h, (sin(i * 4.7 + r * 3.1) * 9973) % 1, a, k))
    return sorted(out, key=lambda q: q[1])
AISLES = [i * pi / 8 for i in range(16)]; DOORS = [i * pi / 8 + pi / 16 for i in range(16)]
@lru_cache(None)
def bowl_picture(sand='#ecca8b'):
    ell = lambda k: f'cx="640" cy="{mix(436, 386, k):.0f}" rx="{mix(262, 660, k):.0f}" ry="{mix(92, 322, k):.0f}"'; c = MARBLE; o = f'<ellipse cx="640" cy="372" rx="712" ry="356" fill="{c["SHADE"]}"/>'
    far = [(640 + 690 * cos(rad(v)), 340 - 330 * sin(rad(v)), v) for v in range(12, 170, 6)]; o += ''.join(f'<path d="M{x-9:.0f} {y+26:.0f}v-20q9 -14 18 0v20Z" fill="{c["DARK"]}" transform="rotate({(90-v)*.55:.0f} {x:.0f} {y+20:.0f})"/>' for x, y, v in far)
    for i in range(13): o += f'<ellipse {ell(1 - i * .069 - .02)} fill="{hexmix(c["WALL"], c["SHADE"], (.0, .3)[i % 2] + .02 * i)}"/>'
    o += ''.join(f'<path d="M{f1(tier(.03, a))}L{f1(tier(1, a))}" stroke="{c["LIT"]}" stroke-width="13"/>' for a in AISLES); o += ''.join(g(f'<path d="M-15 12V-6Q0 -22 15 -6V12Z" fill="{c["DARK"]}"/><path d="M-19 12V-8Q0 -28 19 -8V12" stroke="{c["LIT"]}" stroke-width="5" fill="none"/>', *tier(k, a), mix(.8, 1.1, k)) for k in (.38, .72) for a in DOORS)
    return o + f'<ellipse {ell(.05)} fill="#b8553f"/><ellipse {ell(.02)} fill="{c["LIT"]}"/><ellipse cx="640" cy="446" rx="252" ry="84" fill="{sand}"/><path d="M470 420h60M620 396h80M760 440h70M560 474h90M690 500h50" stroke="#d9b06a" stroke-width="5" stroke-linecap="round"/>'
def crowd(t, fill=1., hop=0.):
    """Everybody whose turn has come sits; hop makes them jump for joy."""
    W_ = {}
    for x, y, r, h, h2, a, k in seats():
        if h2 > fill * 1.02: continue
        j = hop * 6 * max(0, sin(t * 9 + h * 6.3)) + .8 * sin(t * 2 + h * 6.3); b = f'M{x:.0f} {y-j+r*.4:.1f}h.1'; w = int(r * 2 + .5); W_.setdefault((TUNICS[int(h * 7)], w * 1.15), []).append(b); W_.setdefault((SKINS[int(h2 * 97) % 5], w * .8), []).append(f'M{x:.0f} {y-j-r*.8:.1f}h.1')
    return ''.join(f'<path d="{"".join(v)}" stroke="{c}" stroke-width="{w:.1f}" stroke-linecap="round"/>' for (c, w), v in sorted(W_.items(), key=lambda q: q[0][0] in SKINS))

# ---- backgrounds
HILLS = lambda a, b: f'<path d="M0 560C200 500 420 520 640 545S1150 480 1600 540V700H0Z" fill="{a}"/><path d="M0 610C260 570 560 600 800 590S1340 570 1600 606V760H0Z" fill="{b}"/>'
HOUSES = lambda o='1': f'<g opacity="{o}">' + ''.join(g(f'<path d="M-46 0V-52H46V0Z" fill="{c}"/><path d="M-56 -52L0 -80L56 -52Z" fill="#c8664a"/><path d="M-26 -36h12v16h-12ZM12 -36h12v16h-12Z" fill="#8a5a3a" opacity=".7"/>', x, y, s) for x, y, s, c in ((60, 566, 1, '#f3d9b0'), (150, 574, .8, '#eec9a0'), (1370, 562, .9, '#f3d9b0'), (1460, 566, 1.1, '#eec9a0'), (1560, 570, .9, '#f7e3c2'))) + '</g>'
TREES = pine(250, 640, .95) + cypress(1330, 640, .72) + cypress(1386, 646, .86) + pine(1500, 652, 1.05) + cypress(90, 640, .8)
PLAZA = '<path d="M0 676C420 650 1180 650 1600 676V900H0Z" fill="#eadcc0"/><path d="M0 740C400 716 1200 716 1600 740M0 820C400 794 1200 794 1600 820M520 668L380 900M1080 668L1220 900M800 662V900M260 678L20 900M1340 678L1580 900" stroke="#d8c6a2" stroke-width="5" fill="none"/>'
LAWN = '<path d="M0 640C400 610 1200 614 1600 640V900H0Z" fill="#9cc96f"/>'
SUNNY = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r*1.5:.0f}" fill="#ffe9a3" opacity=".55"/><circle cx="{x}" cy="{y}" r="{r}" fill="#ffc93f"/>'
film.SCENES.update({
 'roma': grad('#7cc6ec', '#fdeedd') + cloud(330, 210, 1) + cloud(1240, 190, .9) + cloud(1480, 290, .6) + HILLS('#b9cfae', '#a9c98a') + HOUSES() + LAWN + TREES + PLAZA,
 'eve': grad('#8f86c9', '#ffc9a0') + '<circle cx="1210" cy="430" r="200" fill="#ffe3a8" opacity=".5"/><circle cx="1210" cy="430" r="96" fill="#fff0c0"/>' + HILLS('#b48aa8', '#a68a92') + '<path d="M0 640C400 610 1200 614 1600 640V900H0Z" fill="#8fa368"/>' + pine(250, 640, .95, '#5a7f5c', '#486a50') + cypress(1330, 640, .72, '#4d7358') + cypress(1386, 646, .86, '#4d7358') + pine(1500, 652, 1.05, '#5a7f5c', '#486a50') + '<path d="M0 676C420 650 1180 650 1600 676V900H0Z" fill="#dcbfa4"/><path d="M0 740C400 716 1200 716 1600 740M0 820C400 794 1200 794 1600 820M520 668L380 900M1080 668L1220 900M800 662V900" stroke="#c9a88c" stroke-width="5" fill="none"/>',
 'morn': grad('#f7b58f', '#fff1cf') + SUNNY(250, 380, 76) + cloud(620, 170, .8) + cloud(1240, 220, 1) + HILLS('#dcb79a', '#c4c48a') + HOUSES() + '<path d="M0 640C400 610 1200 614 1600 640V900H0Z" fill="#b9cc78"/>' + cypress(1330, 640, .72) + cypress(1386, 646, .86) + pine(1500, 652, 1.05) + cypress(90, 640, .8) + PLAZA,
 'dig': grad('#8fd0ec', '#fdf0d8') + cloud(330, 190, 1) + cloud(1240, 170, .9) + HILLS('#b9cfae', '#a9c98a') + HOUSES() + '<path d="M0 640C400 610 1200 614 1600 640V900H0Z" fill="#b3c47c"/><path d="M100 700C380 640 1220 640 1500 700V900H100Z" fill="#dcb98a"/><path d="M0 800C400 760 1200 760 1600 800V900H0Z" fill="#cfa673"/>',
 'field': grad('#7cc6ec', '#fdeedd') + cloud(330, 210, 1) + cloud(1240, 190, .9) + cloud(1480, 290, .6) + HILLS('#b9cfae', '#a9c98a') + '<path d="M0 640C400 610 1200 614 1600 640V900H0Z" fill="#9cc96f"/><path d="M0 760C400 720 1200 730 1600 770V900H0Z" fill="#8bbb5e"/>' + TREES,
 'palace': '<rect width="1600" height="900" fill="#b8493c"/>' + ''.join(f'<rect x="{x}" y="150" width="300" height="430" fill="#cf6a4c" stroke="#f2c24f" stroke-width="7"/><rect x="{x+26}" y="176" width="248" height="378" fill="none" stroke="#f7dca0" stroke-width="3"/>' for x in (110, 480, 850, 1220)) + '<path d="M0 0H1600V70H0Z" fill="#f2dfba"/><path d="M0 84H1600" stroke="#f2c24f" stroke-width="8"/><path d="M0 620H1600V690H0Z" fill="#7d2f2a"/>' + ''.join(f'<path d="M{x-30} 690V90H{x+30}V690Z" fill="#fdf3dc"/><path d="M{x+8} 690V90H{x+30}V690Z" fill="#dcc7a0"/><path d="M{x-46} 90V60H{x+46}V90ZM{x-42} 690V660H{x+42}V690Z" fill="#fdf3dc"/>' for x in (445, 815, 1185, 60, 1545)) + '<path d="M0 690H1600V900H0Z" fill="#e9d3ac"/>' + ''.join(f'<path d="M{x} 690L{x*1.5-400:.0f} 900" stroke="#cdb184" stroke-width="5"/>' for x in range(0, 1700, 160)) + '<path d="M0 770H1600" stroke="#cdb184" stroke-width="5"/>',
 'yard': grad('#8fd0ec', '#fdf0d8') + cloud(250, 170, .9) + cloud(1300, 150, .8) + '<path d="M0 270H1600V700H0Z" fill="#e6ca96"/>' + ''.join(f'<path d="M{x-70} 700V500C{x-70} 400 {x+70} 400 {x+70} 500V700Z" fill="#c9a36c"/><path d="M{x-56} 700V500C{x-56} 416 {x+70} 404 {x+70} 500V700Z" fill="#8a6444"/>' for x in range(110, 1600, 230)) + '<path d="M0 270H1600V300H0Z" fill="#f3dfb4"/><path d="M0 306H1600" stroke="#c9a36c" stroke-width="7"/>' + ''.join(f'<path d="M{x} 700V220" stroke="#a9764a" stroke-width="13"/>' for x in (226, 686, 1146, 1500)) + '<path d="M140 380H1600" stroke="#c08a58" stroke-width="16"/><path d="M0 700H1600V900H0Z" fill="#dcb98a"/><path d="M0 780C400 760 1200 800 1600 776V900H0Z" fill="#cfa673"/>',
 'blue': grad('#4fb4ea', '#d5f0fa'), 'hot': grad('#f7b04a', '#fdf0c4') + ''.join(f'<path d="M1240 170L{1240+1500*cos(rad(v)):.0f} {170+1500*sin(rad(v)):.0f}L{1240+1500*cos(rad(v+7)):.0f} {170+1500*sin(rad(v+7)):.0f}Z" fill="#fff" opacity=".22"/>' for v in range(0, 360, 20)),
 'under14': '<rect width="1600" height="900" fill="#7a4b35"/>' + ''.join(f'<path d="M{x} {y}h62v24h-62Z" fill="{("#8f5a3f", "#86523a", "#99634a")[(x // 74 + y // 34) % 3]}"/>' for y in range(6, 900, 34) for x in range(-40 + (y // 34 % 2) * 37, 1600, 74)),
 'lane': grad('#8ecdf0', '#fdeedd') + cloud(300, 160, .8) + '<path d="M0 220H560V760H0Z" fill="#f2c79a"/><path d="M1040 200H1600V760H1040Z" fill="#eab58c"/><path d="M0 220H580V190H0ZM1020 200H1600V170H1020Z" fill="#c8664a"/>' + ''.join(f'<path d="M{x-34} {y+110}V{y}H{x+34}V{y+110}Z" fill="#6f8fa5"/><path d="M{x-66} {y+112}V{y-2}H{x-36}V{y+112}ZM{x+36} {y+112}V{y-2}H{x+66}V{y+112}Z" fill="#5f9d72"/><path d="M{x-50} {y+116}h100" stroke="#c8664a" stroke-width="12"/>' + ''.join(f'<circle cx="{x-40+i*20}" cy="{y+104}" r="9" fill="{("#e2503f", "#f2a0b0")[i%2]}"/>' for i in range(5)) for x, y in ((130, 290), (400, 290), (1180, 280), (1450, 280))) + '<path d="M0 740H1600V900H0Z" fill="#e6d6ba"/><path d="M0 800H1600M200 740L80 900M560 740L500 900M1040 740L1100 900M1400 740L1520 900" stroke="#cfbb96" stroke-width="5"/>',
})

# ---- shots
Q1 = lambda t, k, i, d=.4: ez(t, at(k, i), at(k, i) + d)
folk = lambda t, L: ''.join(shadow(x, y, 46 * s) + g(someone(i, t, **k), x, y, s, f) for i, x, y, s, f, k in L)
tiny = lambda t, L, walk=1.: ''.join(g(someone(i, t, walk=(t * 1.3 + i * .37) * walk if walk else 0), x, y, s, f) for i, x, y, s, f in L)     # people far away, beside the building
visitor = lambda t, i, ar, x, y, s, f=1, e='', **k: shadow(x, y, 55 * s) + g(person(t + i * .8, 0, ar, **{**TO[i % 5], **k}) + e, x, y, s, f)
def c_title(t):
    im = over(view('roma', .5, 1, 1 + .01 * t), g(ruin(), 660, 604, .74) + tiny(t, [(0, 420, 640, .16, 1), (1, 520, 646, .17, -1), (3, 548, 648, .17, -1), (2, 930, 640, .16, 1), (5, 800, 646, .17, 1)]) + shadow(250, 690, 150) + g(STONE, 240, 690, 1.05) + g(cat(t, 'sleep'), 226, 607, 1.2) + swift(t, 900 + 40 * t, 210 - 14 * t, .7))
    T(im, 'יוֹם בַּקּוֹלוֹסֵיאוּם', 640, 92, 88, ez(t, .3, 1.1), '#b8413a'); return im
WAY = [A_(*p) for p in ((34.9, 32), (30.5, 34.4), (24.2, 35.4), (18.6, 38.2), (12.5, 41.9))]
def c_map(t):
    t0, t1 = at(1401, 0), at(1401, 1); a = t - t0; u = ez(a, .1, t1 - t0 + 1.0); R_ = WAY[-1]; im, tf = amap(cam(t, [(t0 - .3, (A_(22, 38)[0], A_(0, 38)[1], 6.2)), (t1 + .3, (A_(21, 38)[0], A_(0, 38)[1], 6.8)), (t1 + 2.2, (R_[0] + 6, R_[1] + 3, 11)), (999, (R_[0] + 6, R_[1] + 3, 11.2))]))
    r, e = route(WAY, u, tf); x, y = e or tf(*WAY[0]); p, q = tf(*spline(WAY, max(0, u - .02))), tf(*spline(WAY, min(1, u + .02))); ro = cl(math.degrees(math.atan2(q[1] - p[1], p[0] - q[0])), -40, 40); X, Y = tf(*R_); pin = pop(t, t1 + .9) + .001
    im = over(im, r + ring(X, Y, t) + g(new_(), X, Y - 6, .2 * pin) + g(plane(t), x + 30, y - 70 * ez(u, .7, 1) - 24, .72, -1, rot=-ro, o=1 - ez(t, t1 + .9, t1 + 1.3)))
    X, Y = tf(*A_(16.6, 39.4)); T(im, 'אִיטַלְיָה', X + 20, Y + 40, 64, ez(t, t1 + 1.5, t1 + 1.9), '#7a3b10'); X, Y = tf(*R_); T(im, 'רוֹמָא', X - 10, Y + 52, 66, ez(t, t1 + .8, t1 + 1.2), '#b8413a'); return im
def c_look(t):
    """The camera climbs from the visitors' feet up the wall."""
    a = t - at(1401, 2); u = ez(a, .2, D_(1401, 2) + .5); y = mix(560, 1180, u); im = view('roma', .5, mix(1, .1, u), 1.06)
    im = over(im, g(ruin(), 760, y, 1.9)); im = over(im, visitor(t, 1, (40, -150), 260, y + 120, 1.35, 1) + visitor(t, 0, (150, 20), 420, y + 130, 1.6, 1) + shadow(560, y + 140, 50) + g(cat(t, 'sit', look=.5, wide=1), 560, y + 140, 1.1)); return big(im, pop(t, at(1401, 2) + 1.0), 210, 190, 170)
def c_name(t):
    a = t - at(1401, 3); s = mix(1.5, .76, ez(a, -.4, 1.1)); im = over(view('roma', .5, 1, mix(1.25, 1.02, ez(a, -.4, 1.1))), g(ruin(), 660, 622, s) + visitor(t, 1, (150 + 18 * sin(t * 7), -20), 190, 690, .95) + visitor(t, 0, (20, -150 - 16 * sin(t * 7)), 1010, 692, 1.05) + visitor(t, 3, (150 + 18 * sin(t * 6), -20), 1120, 694, .85, -1) + shadow(330, 694, 46) + g(cat(t, 'sit', look=.4), 330, 694, .82)); T(im, 'הַקּוֹלוֹסֵיאוּם', 640, 88, 96, ez(a, .4, .9), '#b8413a'); return im
def c_back(t):
    """Time runs back: day and night fly by, the old walls are whole again, and then they are not there yet."""
    t0 = at(1402, 0); L = D_(1402, 0) + 1.7; a = t - t0; u = ez(a, .1, L - .1); d = u * 5; v = 1 - d % 1; dark = ez(abs(v - .5), .36, .48); im = Image.blend(view('field', .5, 1, 1.02), Image.new('RGB', (W, H), '#3f3f86'), dark * .55)
    X, Y = mix(-60, 1340, v), 430 - 330 * sin(pi * v); n = 4 - 4.05 * ez(u, .42, .98); fix = ez(u, .2, .36); im = over(im, SUNNY(f'{X:.0f}', f'{Y:.0f}', 48))
    im = over(im, (g(ruin(), 680, 610, .78) if fix < 1 else '') + (g(new_() if n > 3.99 else whole(n, 0), 680, 610, .78, o=fix) if n > .02 and fix > .02 else '') + puffs(t * 1.4, 680, 640, 760, 150, sin(pi * ez(u, .1, .95)) * .8, 14) + shadow(170, 700, 60) + g(cat(t, 'sit', look=1 - 2 * v, wide=1), 170, 700, 1.15)); T(im, 'לִפְנֵי כִּמְעַט אַלְפַּיִם שָׁנָה', 640, 74, 60, ez(a, .2, .7), '#7a3b10'); return im
def c_emperor(t):
    """The emperor points at the plan, a small model stands on the table, and the cat has already moved in."""
    a = t - at(1402, 1); L = D_(1402, 1); p = pop(t, at(1402, 1) + .8) + .001; TX, TY = 660, 500; tb = '<path d="M-250 0H250L262 26H-262Z" fill="#a9764a"/><path d="M-262 26H262V44H-262Z" fill="#7a5230"/><path d="M-220 44C-236 100 -190 130 -214 190M220 44C236 100 190 130 214 190" stroke="#7a5230" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M-196 -2H150L172 18H-214Z" fill="#fdf3dc"/><path d="M-150 9H120" stroke="#5f9fc9" stroke-width="4" stroke-dasharray="16 9"/>'
    up = ez(a, L * .72, L * .92); at_ = lambda p, x, k, f=1: loc(p, x, 692, k, 0, f)
    b = shadow(TX, 694, 270, .2) + g(tb, TX, TY) + (f'<clipPath id="em"><path d="M0 0H{W}V{TY}H0Z"/></clipPath><g clip-path="url(#em)">{g(cat(t, "sit", look=.3 * sin(t * 1.4), wide=up), TX, TY + mix(90, -14, up), .92)}</g>' if up > .01 else '') + g(whole(2, 0), TX, TY + 2, .29 * p)
    b += shadow(330, 696, 90) + g(roman(t, at_((455, 420 + 8 * sin(t * 4)), 320, 1.86), at_((250, 560), 320, 1.86), kind='laurel', cloth='#ffffff', trim='#7a4a9c', skin='#e3b088', hair='#5b3a22', look=.9), 320, 692, 1.86) + shadow(980, 696, 80) + g(roman(t + 1, at_((860, 470 + 6 * sin(t * 5)), 985, 1.7, -1), at_((900, 560), 985, 1.7, -1), skin='#a96f45', cloth='#7fb3c9', trim='#fff3dc', hair='#241a17', look=.8), 985, 692, 1.7, -1)
    front = over(view('palace', .5, .9, 1.04), f'<g transform="translate(-100 -112) scale(1.16)">{b}</g>')
    T(front, 'הַקֵּיסָר', 270, 84, 72, ez(a, .1, .5), '#7a4a9c'); return front
def c_build(t):
    t0 = at(1402, 2); a = t - t0; E_ = D_(1402, 2) + 2.2; u = cl(a / E_); n = .5 + 3.55 * ez(u, 0, .96); d = u * 5; v = d % 1; dark = ez(abs(v - .5), .4, .49); im = Image.blend(view('dig', .5, 1, 1.02), Image.new('RGB', (W, H), '#3f3f86'), .45 * dark); X, Y = mix(-60, 1340, v), 380 - 300 * sin(pi * v); hop = 10 * abs(sin(t * 6)) * (n > 3.98)
    im = over(im, SUNNY(f'{X:.0f}', f'{Y:.0f}', 46) + g(whole(n, ez(u, .93, 1)), 640, 600, .76) + puffs(t, 640, 640, 800, 110, .5 * (1 - ez(u, .9, 1)), 10) + g(crane(t, block(110, 64), 170 + 70 * sin(t * 1.1), 14 * sin(t * .7)), 150, 676, 1.02) + g(crane(t + 2, block(110, 64), 160 + 70 * sin(t * 1.1 + 2), 14 * sin(t * .7 + 1)), 1130, 676, 1.02, -1)
        + ''.join(shadow(x, 694 + i % 2 * 6, 36) + g(roman(t + i, (40, -148), (-40, -148), (t * 1.2 + i * .3) if not hop else 0, kind=('man', 'straw')[i % 2], skin=SKINS[(i * 2) % 5], cloth=CLOTHS[(i * 3 + 1) % 7][0], trim=CLOTHS[(i * 3 + 1) % 7][1], hair=HAIRS[i % 5], held=g(block(84, 38, k=10), -35, -22)), x, 694 + i % 2 * 6 - hop, .8, f) for i, (x, f) in enumerate(((300 + (a * 42) % 640 / 2, 1), (420 + a * 30, 1), (930 - a * 34, -1), (1010 - a * 26, -1)))))
    yr = int(cl(1 + 9.6 * u, 1, 10)); im = over(im, g('<circle r="74" fill="#fff8ea" stroke="#c29a4b" stroke-width="8"/>', 640, 96)); T(im, str(yr), 640, 82, 62, 1, '#7a3b10'); T(im, 'שָׁנִים' if yr > 1 else 'שָׁנָה', 640, 136, 28, 1, '#7a3b10'); return im
def c_mater(t):
    a = t - at(1402, 3); L = D_(1402, 3); im = view('yard', .5, .9, 1.02); P = [pop(t, at(1402, 3) + L * w - .1) + .001 for w in (.24, .5, .76)]; k = sin(t * 4.2)
    y = 420 - 60 + 40 * sin(t * 1.3); st = f'<path d="M1010 60V{y-70:.0f}M1010 {y-70:.0f}l-46 26M1010 {y-70:.0f}l46 26" stroke="{ROPE}" stroke-width="7" fill="none"/>' + g(block(140, 86), 1000, y + 46) + shadow(1120, 676, 60) + g(roman(t, loc((1064, y + 20), 1140, 676, 1.5, 0, -1), loc((1070, y - 10), 1140, 676, 1.5, 0, -1), kind='straw', skin='#c98f63', cloth='#e58a5a'), 1140, 676, 1.5, -1) + g(block(150, 80), 940, 690) + g(block(130, 74), 950, 616)
    row = int(3 + ez(a, 0, 4) * 2); wall = ''.join(f'<rect x="{560+i*56+(r%2)*28-14}" y="{650-r*28}" width="52" height="24" rx="3" fill="{("#cd7f55", "#d98f63", "#c07048")[(i+r)%3]}"/>' for r in range(5) for i in range(4) if r < row or i < 2)
    hx, hy = 590 + 26 * k, 498; br = shadow(660, 690, 130) + f'<path d="M540 676H790V520H540Z" fill="#e9dcc4"/>' + wall + shadow(470, 690, 56) + g(roman(t + 1, loc((hx, hy + 6), 470, 690, 1.5), loc((530, 540), 470, 690, 1.5), lean=4, skin='#e3b088', cloth='#9bbf72', trim='#fff3dc'), 470, 690, 1.5) + f'<path d="M{hx} {hy+8}l34 8l-6 12l-34 -4Z" fill="#aab3ba"/>'
    q = .5 + .5 * sin(t * 1.7); mould = '<path d="M90 690V570H330V690Z" fill="#a9764a"/><path d="M90 604H330M90 648H330" stroke="#7a5230" stroke-width="5"/><path d="M100 572C150 556 270 556 320 572V584H100Z" fill="#a7a9a6"/>' + ''.join(f'<circle cx="{120+i*23}" cy="{572+(i%2)*5}" r="6" fill="{("#8d8f8c", "#cfa673", "#c07048")[i%3]}"/>' for i in range(9)); bk = g('<path d="M-30 -20H30L22 28H-22Z" fill="#7a5230"/><path d="M-32 -20H32" stroke="#5b3a22" stroke-width="7"/><ellipse cy="-20" rx="28" ry="6" fill="#a7a9a6"/>', 262, 468, rot=-70 - 18 * q)
    cn = shadow(210, 694, 140) + mould + f'<path d="M238 470C222 500 {216+4*sin(t*9):.0f} 530 214 566" stroke="#a7a9a6" stroke-width="{16+5*sin(t*7):.0f}" fill="none" stroke-linecap="round"/>' + shadow(346, 692, 40) + g(roman(t + 2, loc((282, 470), 360, 692, 1.45, 0, -1), loc((268, 440), 360, 692, 1.45, 0, -1), kind='sailor', skin='#a96f45', cloth='#f2c24f', trim='#b8503a'), 360, 692, 1.45, -1) + bk
    im = over(im, g(cn, -64) + g(br, 44) + st)
    for s, x, p in zip(('אֶבֶן', 'לְבֵנִים', 'בֵּטוֹן'), (1040, 640, 190), P):
        if p > .1: T(im, s, x, 110, max(8, int(72 * p)), 1, '#7a3b10')
    return im
SP = pi / BAYS
def c_arches(t):
    """Along the wall from arch to arch, and then up: in every arch somebody appears."""
    t0, t1 = at(1403, 0), at(1403, 1); a = t - t0; L1 = D_(1403, 1); z = 2.5; u = ez(a, -.2, t1 - t0 + L1 * .5); v = ez(t, t1 + L1 * .45, t1 + L1 + .9); X = 640 - z * on(mix(-5.5, .5, u) * SP, 0)[0]; Y = mix(560, 1080, v); im = view('roma', .5, mix(.9, .1, v), 1.1); b = g(new_(), X, Y, z); fr = ''
    L = [(0, i, t0 + .1 + (i + 7) * (t1 - t0 + L1 * .5) / 9.5) for i in range(-7, 3)] + [(s, i, t1 + L1 * .5 + .3 * s + .12 * abs(i)) for s in (1, 2) for i in range(-2, 3)]
    for j, (s, i, w) in enumerate(L):
        p = pop(t, w)
        if p <= .01: continue
        lo, hi = HS[s], HS[s + 1]; h = hi - lo; o = opening((i + .23) * SP, (i + .77) * SP, lo + 4, lo + .5 * h, lo + .76 * h, 500); x, y = on((i + .5) * SP, lo + 4)
        fr += f'<clipPath id="k{j}"><path d="{o}"/></clipPath><path d="{o}" fill="#ffe08a"/><g clip-path="url(#k{j})">' + (g(cat(t + j, 'sit', look=.5), x + 2, y + 2, .42 * p) if j in (4, 14) else g(someone(j, t, h1=(40, -150 + 14 * sin(t * 8 + j)) if j % 3 == 0 and j % 7 not in (3, 6) else None), x, y + 60 * (1 - p) + 5, .33 if j % 7 not in (3, 6) else .36)) + f'</g><path d="{o}" fill="none" stroke="#fff3b0" stroke-width="{2.5+1.5*max(0, 1-(t-w)):.1f}"/>'
    return over(im, b + g(fr, X, Y, z))
VOUS = 11
def archway(k=1., form=1., glow_=0., c=NOW, cover=''):
    """A big stone arch of wedge stones around 640,470; k 0..1 lays them from both sides, the keystone last. form is the wooden frame under it."""
    cx, cy, r, R, y = 640, 400, 190, 296, 660; o = ''.join(g(block(118, 86, c['WALL'], c['SHADE'], c['LIT'], 0) + f'<path d="M-59 0V-86H59V0Z" fill="none" stroke="{c["EDGE"]}" stroke-width="4"/>', cx + f * 243, y - i * 86.7, 1) for f in (-1, 1) for i in range(3))
    if form > .02: o += f'<g opacity="{form:.2f}"><path d="M{cx-r+6} {cy}A{r-6} {r-6} 0 0 1 {cx+r-6} {cy}Z" fill="none" stroke="{WOOD}" stroke-width="16"/><path d="M{cx-r} {cy}H{cx+r}M{cx} {cy}V{cy-r}M{cx} {cy}L{cx-130} {cy-126}M{cx} {cy}L{cx+130} {cy-126}M{cx-150} {cy}V{y}M{cx+150} {cy}V{y}" stroke="{WOOD}" stroke-width="16" {OUT}/></g>'
    for i in range(VOUS):
        j = min(i, VOUS - 1 - i); key = i == VOUS // 2; s0 = j / 5.6 if not key else .87; q = ez(k, s0, s0 + .13)
        if q <= 0: continue
        A, B = pi - i * pi / VOUS, pi - (i + 1) * pi / VOUS; m = (A + B) / 2; e = 30 * key; off = (1 - q) * (150 if not key else 210); P_ = [(cx + (d + off) * cos(v), cy - (d + off) * sin(v)) for v, d in ((A, r - 8 * key), (A, R + e), (B, R + e), (B, r - 8 * key))]; f = hexmix(c['WALL'], c['LIT'], .5 * (i % 2)) if not key else hexmix('#f0b96a', '#ffd35a', glow_)
        o += (glow(cx, cy - (r + R) / 2 - 12, 92, 104, glow_) if key else '') + f'<path d="{poly(P_)}" fill="{f}" stroke="{c["EDGE"]}" stroke-width="5" stroke-linejoin="round" opacity="{min(1, q*3):.2f}"/>'
    return o + cover
def c_arch(t):
    t0 = at(1403, 2); L = D_(1403, 2) + 2.3; a = t - t0; k = ez(a, -.3, L - .7) * .35 + .65 * cl((a + .3) / (L - .7)); k = min(1, k); kq = cl((k - .87) / .13); hit = cl(1 - abs(a - (L - .75)) / .35); im = view('yard', .3, .9, 1.02)
    b = shadow(640, 668, 420) + g(archway(k), 0, 2 * hit) + (f'<path d="M640 0V{110-210*(1-kq):.0f}" stroke="{ROPE}" stroke-width="7"/>' if .87 < k < 1 else '')
    w = lambda x, f, i: shadow(x, 690, 58) + g(roman(t + i, (64, -150 + 8 * sin(t * 5 + i)) if k < 1 else (56, -166 + 12 * sin(t * 9)), (-56, -160) if k >= 1 else None, kind=('straw', 'man')[i], skin=SKINS[i * 3], cloth=('#e58a5a', '#7fb3c9')[i], trim=('#fff3dc', '#fff3dc')[i], look=.5), x, 690 - 12 * abs(sin(t * 6 + i)) * (k >= 1), 1.45, f)
    b += w(170, 1, 0) + w(1110, -1, 1) + ''.join(f'<path d="M{640+170*cos(rad(v)):.0f} {150-150*sin(rad(v)):.0f}l{34*cos(rad(v)):.0f} {-34*sin(rad(v)):.0f}" stroke="#ffd93b" stroke-width="10" stroke-linecap="round" opacity="{hit:.2f}"/>' for v in range(-10, 200, 26)); return over(im, b)
def c_hold(t):
    """A whole heavy wall lies on the arch, and a boy and the cat go through."""
    a = t - at(1403, 3); L = D_(1403, 3) + 1.3; im = view('yard', .3 + .02 * a, .9, 1.02); fill = f'<path d="M338 404H344A296 296 0 0 1 936 404H942V-20H338Z" fill="{WALL}"/>'; b = shadow(640, 668, 420); s_ = ''
    for r in range(4):
        for i in range(-3, 4):
            x, y = 640 + i * 150 + (r % 2) * 75, 100 - r * 84 + 170; p = pop(t, at(1403, 3) - .2 + r * .32 + abs(i) * .05); dy = (1 - min(1, p)) * -140
            if p > .01: s_ += f'<path d="M{x-73} {y+dy:.0f}V{y-82+dy:.0f}H{x+73}V{y+dy:.0f}Z" fill="{hexmix(WALL, SHADE, .16 * ((i * 5 + r * 3) % 4))}" stroke="{EDGE}" stroke-width="4" stroke-linejoin="round"/>'
    b += f'<clipPath id="o"><path d="M0 -60H1280V640H936V404A296 296 0 0 0 344 404V640H0Z"/></clipPath><g clip-path="url(#o)">{s_}</g>' + archway(1, 0, .35 + .3 * sin(t * 3)); out = lambda s0, s1: ez(a, s0, s1)
    u, v = out(.3, L * .75), out(.9, L * .95); wave = ez(a, L * .75, L * .8); boy = shadow(mix(640, 560, u), mix(600, 700, u), 52 * mix(.9, 1.7, u)) + g(roman(t, (50, -140 + 14 * sin(t * 8)) if wave > .5 else None, None, a * 1.25 if u < 1 else 0, **BOY, look=.2), mix(640, 560, u), mix(600, 700, u), mix(.9, 1.75, u))
    pet = shadow(mix(650, 780, v), mix(604, 706, v), 44 * mix(.5, 1.25, v)) + g(cat(t, 'walk' if v < 1 else 'sit', walk=a * 1.5, look=-.3), mix(650, 780, v), mix(604, 706, v), mix(.5, 1.25, v)); return over(im, b + pet + boy)
def c_morning(t):
    a = t - at(1404, 0); m = a * 46; b = g(new_(), 660, 596, .74) + tiny(t, [(i, 330 + (i * 97 + m * (.5 if i % 2 else -.5)) % 660, 622 + i % 3 * 6, .2, 1 if i % 2 else -1) for i in range(16)])
    F_ = [(4, 60, 1.35, dict(h1=(40, -150 + 10 * sin(t * 7)))), (6, 190, 1.35, {}), (0, 320, 1.4, {}), (3, 470, 1.35, dict(h1=(34, -108), held=g('<path d="M0 0Q4 -30 0 -52" stroke="#5f9d4e" stroke-width="5" fill="none"/><circle cy="-56" r="12" fill="#e2503f"/><circle cy="-56" r="4" fill="#ffd93b"/>'))), (1, 610, 1.4, {}), (5, 760, 1.4, dict(h2=(-44, -150 - 10 * sin(t * 6))))]
    b += ''.join(shadow(x + m, 700, 60) + g(someone(i, t, walk=t * 1.05 + i * .29, **k), x + m, 700, s) for i, x, s, k in F_) + shadow(1190 - m * 1.6, 706, 50) + g(cat(t, 'walk', walk=-a * 1.4, look=-.3), 1190 - m * 1.6, 706, .95, -1); im = over(view('morn', .5, 1, 1.02), b); T(im, 'בֹּקֶר שֶׁל חַג!', 640, 78, 74, Q1(t, 1404, 0), '#b8413a'); return im
def gates(names, x0, c=MARBLE, s=1., open_=None, y=640): return ''.join(g(gate(n, (open_ or {}).get(n, 0)), x0 + i * 300 * s, y, s) for i, n in enumerate(names))
def c_ticket(t):
    a = t - at(1404, 1); L = D_(1404, 1); im = over(view('roma', .5, .9, 1), gates(['XLVI', 'XLVII', 'XLVIII', 'XLIX', 'L'], -20 - a * 6, s=1.12, y=690) + f'<path d="M0 0H{W}V{H}H0Z" fill="#fff3dc" opacity=".35"/>'); p = pop(t, at(1404, 1) + L * .34) + .001; free = pop(t, at(1404, 1) + .1) * (1 - ez(a, L * .36, L * .44)); up = min(1, p); S_, X0, Y = 3.5, 255, 850; hx, hy = mix(400, 424, up), mix(720, 556, up) + 6 * sin(t * 2.4)
    b = g(roman(t, loc((hx, hy), X0, Y, S_), loc((120, 900), X0, Y, S_), **GIRL, look=.9), X0, Y, S_) + g(shard('LII'), hx + 150 * up, hy - 34, 1.75 * p, rot=3 * sin(t * 1.8)) + (f'<path d="M{hx+4:.0f} {hy-2:.0f}l26 -10" stroke="#f0c6a0" stroke-width="24" {OUT}/>' if p > .5 else '')
    q = ez(a, L * .55, L * .8); b += g(cat(t, 'sit', look=-1, wide=.7), 960, mix(1010, 770, q), 2.9); fr = f'<path d="M-62 -62L62 62" stroke="#d2452f" stroke-width="16" stroke-linecap="round"/>'; b += g(COIN + fr, 720, 250, 1.8 * free) if free > .02 else ''
    im = over(im, b); T(im, 'בְּחִנָּם!', 720, 430, 84, ez(a, .3, .6) * (1 - ez(a, L * .36, L * .44)), '#b8413a'); return im
def c_find(t):
    """The girl compares the number in her hand with the numbers above the arches; at LII they are the same."""
    t0, t1 = at(1404, 2), at(1404, 3); a = t - t0; e = t1 - t0; N = ['XLIX', 'L', 'LI', 'LII', 'LIII', 'LIV']; s = 1.06; gx = lambda i: 150 + i * 318; stops = [(0, 60), (.34, gx(1) - 20), (.42, gx(1) - 20), (.66, gx(2) - 20), (.74, gx(2) - 20), (1, gx(3) - 30)]; u = cl(a / (e - .45)); X = stops[-1][1]
    for (p, x), (q, y) in zip(stops, stops[1:]):
        if u <= q: X = mix(x, y, ez(u, p, q)); mv = x != y; break
    in_ = ez(t, t1, t1 + D_(1404, 3) + .75); cx = cl(X - 560, 0, 720); near = 1 - ez(u, .9, 1); found = ez(u, .93, 1); tick = pop(t, t0 + .05) * (1 - ez(t, t1 + .1, t1 + .4)) + .001; walk = X / 100 if mv and u < 1 else (t * 1.6 if 0 < in_ < 1 else 0)
    im = over(view('roma', .2 + .3 * u, 1, 1), g(gates(N, gx(0), s=s, open_={'LII': found}, y=628), -cx, 0) + (glow(gx(3) - cx, 628 - 418 * s, 120, 52, found) if found > .02 else ''))
    px, py, ps = mix(X, gx(3) + 8, in_) - cx, mix(690, 622, in_), mix(1.5, 1.05, in_); o = 1 - ez(in_, .75, 1); hop = 14 * abs(sin(t * 8)) * found * (in_ <= 0)
    b = shadow(px, py, 50 * ps, .25 * o) + g(roman(t, loc((px + 66, py - 150), px, py, ps) if in_ < .3 else None, None, walk, **GIRL, look=.9 if not found else .4), px, py - hop, ps, o=o); b += g(shard('LII'), px + 104, py - 180 - hop, .74 * tick, rot=4 * sin(t * 3)) if tick > .05 else ''
    cX = X - 190 - 60 * found; ci = ez(t, t1 + .5, t1 + D_(1404, 3) + 1.5); X2 = mix(cX, gx(3), ci) - cx; b += shadow(X2, mix(700, 634, ci), 46, .25 * (1 - ez(ci, .8, 1))) + g(cat(t, 'walk', walk=X2 / 58 + cx / 58), X2, mix(700, 634, ci), mix(.95, .7, ci), o=1 - ez(ci, .8, 1)); return over(im, b)
@lru_cache(None)
def layer(n):
    """Heavy pictures that do not move, drawn once per process."""
    f = {'bowl': bowl_picture, 'pitch': pitch}[n]; return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1280 720">{f()}</svg>'.encode()))).convert('RGBA')
def window(im, z=1., cx=640., cy=360.):
    """The part of a 1600-wide picture around cx,cy, z times nearer."""
    w, h = 1600 / z, 900 / z; x, y = cl(cx * 1.25 - w / 2, 0, 1600 - w), cl(cy * 1.25 - h / 2, 0, 900 - h); return im.resize((W, H), Image.BILINEAR, box=(x, y, x + w, y + h)), lambda b: f'<g transform="scale({z}) translate({-x/1.25:.2f} {-y/1.25:.2f})">{b}</g>'
def onblue(im): b = view('blue', .5, 0).copy(); b.paste(im, (0, 0), im); return b
def c_seats(t):
    a = t - at(1405, 0); L = D_(1405, 0); u = ez(a, -.2, L + .5); p, wr = window(layer('bowl'), 1.18 - .16 * ez(a, 0, L + 1.2), 640, 340); n = int(round(50000 * u, -3)); im = over(onblue(p), wr(crowd(t, u, .6 * ez(a, L + .3, L + .7)))); im = over(im, f'<rect x="475" y="386" width="330" height="106" rx="53" fill="#fff8ea" opacity=".94"/>'); T(im, f'{n:,}', 640, 438, 74, 1, '#b8413a'); return im
def pitch():
    c = ['#5fb364', '#6cc070']; s = f'<rect width="1280" height="720" fill="#5b6b80"/>'; ell = lambda k: f'cx="640" cy="{mix(436, 386, k):.0f}" rx="{mix(310, 660, k):.0f}" ry="{mix(128, 322, k):.0f}"'; s += ''.join(f'<ellipse {ell(1 - i * .08)} fill="{("#7f93ab", "#8ea2ba")[i % 2]}"/>' for i in range(12)); P = lambda x, y: (640 + x * (250 + 34 * y), 440 + y * 92)
    s += '<clipPath id="p"><path d="' + poly([P(-1, -1), P(1, -1), P(1, 1), P(-1, 1)]) + '"/></clipPath><g clip-path="url(#p)">' + ''.join(f'<path d="{poly([P(-1+i*.25, -1), P(-.75+i*.25, -1), P(-.75+i*.25, 1), P(-1+i*.25, 1)])}" fill="{c[i%2]}"/>' for i in range(8)) + '</g>'; return s + f'<path d="{poly([P(-.94, -.88), P(.94, -.88), P(.94, .88), P(-.94, .88)])}M{f1(P(0, -.88))}L{f1(P(0, .88))}M{f1(P(-.94, -.4))}L{f1(P(-.7, -.4))}L{f1(P(-.7, .4))}L{f1(P(-.94, .4))}M{f1(P(.94, -.4))}L{f1(P(.7, -.4))}L{f1(P(.7, .4))}L{f1(P(.94, .4))}" stroke="#fff" stroke-width="5" fill="none"/><ellipse cx="640" cy="440" rx="58" ry="24" stroke="#fff" stroke-width="5" fill="none"/>'
def c_stadium(t):
    """The Colosseum on the left, a football ground of today on the right."""
    a = t - at(1405, 1); x = ez(a, -.35, .45); sp = W * (1 - .5 * x); A_1, wa = window(layer('bowl'), 1.02, 640, 340); B1, wb = window(layer('pitch'), 1.02, 640, 340); im = over(onblue(A_1), wa(crowd(t, 1, .5))); B_ = over(onblue(B1), wb(crowd(t + 2, 1, .5))); out = Image.new('RGB', (W, H)); d = int(320 * x)
    out.paste(im.crop((d, 0, W, H)), (0, 0)); out.paste(B_.crop((320, 0, 960, H)), (int(sp), 0)); u = (a * .55) % 2; v = abs(u - 1); bx, by = sp + 320 + mix(-150, 150, v), 440 - 90 * abs(sin(pi * u * 1.5)); ball = f'<circle r="21" fill="#fff" stroke="{K}" stroke-width="3"/><path d="M0 -9L9 -2L5 8H-5L-9 -2Z" fill="{K}"/><path d="M0 -9V-20M9 -2L19 -6M5 8L12 17M-5 8L-12 17M-9 -2L-19 -6" stroke="{K}" stroke-width="3"/>'
    return over(out, f'<path d="M{sp:.0f} 0V{H}" stroke="#fff8ea" stroke-width="{12*x:.0f}"/><ellipse cx="{bx:.0f}" cy="466" rx="20" ry="6" fill="#2f6b3a" opacity=".5"/>' + g(ball, bx, by, 1, rot=a * 300) + g(cat(t, 'sit', look=1 if v > .5 else -.6, wide=.6), mix(640, 320, x), 470, .6))
STEPS = (150, 640, 1130)
def c_stairs(t):
    """The seats from near by: people pour out of the doorways, up the stairs and to their places, and go down again."""
    a = t - at(1405, 2); c = MARBLE; b = ''; rows = 7; y_ = lambda r: 690 - r * 92
    for r in range(rows - 1, -1, -1):
        y = y_(r); b += f'<path d="M0 {y-60}H{W}V{y+40}H0Z" fill="{hexmix(c["WALL"], c["SHADE"], .16 * (r % 2) + .05)}"/><path d="M0 {y-60}H{W}" stroke="{c["LIT"]}" stroke-width="12"/>'
    for x in STEPS: b += ''.join(f'<path d="M{x-54} {y+20}H{x+54}V{y+42}H{x-54}Z" fill="{c["LIT"]}"/><path d="M{x-54} {y+42}H{x+54}" stroke="{c["SHADE"]}" stroke-width="5"/>' for y in range(96, 760, 46))
    fill = ez(a, .2, 4.2)
    for r in range(rows - 1, -1, -1):
        for i in range(16):
            x = 20 + i * 82 + (r % 2) * 41; h = (sin(i * 12.9 + r * 78.2) * 43758.5) % 1
            if min(abs(x - q) for q in STEPS) < 88 or (min(abs(x - q) for q in (395, 885)) < 104 and r in (1, 2, 4, 5)): continue
            if h < .92 * fill: b += g(someone(i * 3 + r, t, look=.3 * sin(t + i)), x, y_(r) + 26, .5) + f'<path d="M{x-34} {y_(r)+2}h68v26h-68Z" fill="{hexmix(c["WALL"], c["SHADE"], .16 * (r % 2) + .05)}"/>'
    for dx in (395, 885):
        for r in (1, 4): y = y_(r) + 36; b += g(f'<path d="M-88 0V-104C-88 -176 88 -176 88 -104V0Z" fill="{c["LIT"]}"/><path d="M-66 0V-100C-66 -152 66 -152 66 -100V0Z" fill="{c["DARK"]}"/><path d="M-56 0H56L40 -24H-40Z" fill="{c["SHADE"]}"/>', dx, y)
    for k in range(22):      # each walker leaves a doorway, takes the nearest stairs and climbs or goes down
        w = ((a * .34 + k / 22) % 1); dx = (395, 885)[k % 2]; r = (1, 4)[(k // 2) % 2]; sx = (150, 640, 640, 1130)[(k % 2) * 2 + (k // 4) % 2]; up = -1 if k % 3 else 1; y0 = y_(r) + 34; o = min(1, ez(w, 0, .08), 1 - ez(w, .92, 1)); f = 1 if sx > dx else -1
        x, y = (mix(dx, sx + 22 * up, ez(w, .02, .5)), y0) if w < .5 else (sx + 22 * up, y0 + (-190 if up < 0 else 190) * (w - .5) * 2); b += g(someone(k, t, walk=a * 2.0 + k * .3), x, y, .56, f, o=o)
    z = 1.2 + .015 * a; return over(view('blue', .5, 0), f'<g transform="translate({640-640*z:.1f} {-60-30*a:.1f}) scale({z:.3f})">{b}</g>')
FANS = lambda t, i: g('<path d="M-3 0V-26H3V0Z" fill="#7a5230"/><path d="M0 -20C-34 -28 -34 -72 0 -78C34 -72 34 -28 0 -20Z" fill="#8fbf6b"/><path d="M0 -22V-72M-3 -30L-20 -56M3 -30L20 -56" stroke="#5f9d4e" stroke-width="4" fill="none"/>', 0, 0, rot=26 * sin(t * 7 + i))
def spectators(t, shade=0., relief=0.):
    """Three rows of people on the stone seats, near by. shade 0 roasts them in the sun; relief lets them breathe out."""
    b = ''; c = MARBLE; ah = max(0, sin(pi * cl(relief * 1.0))); L = [(210, 1.12, 9, -70), (420, 1.42, 7, -10), (650, 1.8, 6, 10)]
    for r, (y, s, n, x0) in enumerate(L):
        b += f'<path d="M0 {y-96*s:.0f}H{W}V{y+70}H0Z" fill="{hexmix(c["WALL"], c["SHADE"], .12 + .14 * r)}"/><path d="M0 {y-96*s:.0f}H{W}" stroke="{c["LIT"]}" stroke-width="14"/>'
        for i in range(n):
            j = r * 5 + i * 2 + (i // 4); x = x0 + 60 + i * (W + 120) / n; hot = 1 - shade
            if r == 2 and i == 3: continue
            fan = (i + r) % 3 == 0 and hot > .3; k = dict(mood=-.5 if hot > .5 else 1, sweat=hot if (i + r) % 2 else 0, look=.5 * sin(t * .8 + j), wink=0, lean=(3 * sin(t * 1.3 + j) * hot - 4 * ah))
            if fan: k.update(h1=(44, -112 + 5 * sin(t * 7)), held=FANS(t, j))
            elif hot > .5 and (i + r) % 3 == 1: k.update(h1=(26, -168 + 3 * sin(t * 5)))      # wipes the brow
            elif relief > .02 and (i + r) % 2: k.update(h1=(52, -160 - 10 * sin(t * 5 + j)), h2=(-52, -160 + 10 * sin(t * 5 + j)))
            b += g(someone(j, t, **k), x, y + 34 * s - 6 * ah, s)
            if ah > .02 and i % 2 == r % 2: b += f'<path d="M{x+44*s:.0f} {y-118*s-30*relief:.0f}q12 -12 24 0t24 0" stroke="#fff" stroke-width="6" fill="none" {OUT} opacity="{ah:.2f}"/>'
        b += f'<path d="M0 {y-4*s:.0f}H{W}V{y+80}H0Z" fill="{hexmix(c["WALL"], c["SHADE"], .02 + .14 * r)}"/><path d="M0 {y-4*s:.0f}H{W}" stroke="{c["LIT"]}" stroke-width="12"/>'
    return b
COOL = lambda o: f'<path d="M0 0H{W}V{H}H0Z" fill="#7fb0ff" opacity="{o:.2f}"/>'
def c_hot(t):
    a = t - at(1406, 0) + .6; im = over(view('hot', .8, .3), SUNNY(1010, 70, 54) + g(spectators(t), 0, 40)); x = 640 + 40 * sin(a * 1.2)      # the cat looks for shade behind a straw hat
    b = shadow(x, 712, 60) + g(cat(t, 'sit', eye=.5, look=sin(a * 2.4)), x, 710, 1.6) + g('<path d="M-66 0C-40 -20 40 -20 66 0C40 10 -40 10 -66 0Z" fill="#f0d489"/><path d="M-36 -8C-34 -54 34 -54 36 -8Z" fill="#f0d489"/><path d="M-36 -12C-14 -20 14 -20 36 -12" stroke="#c8553d" stroke-width="8" fill="none"/>', x + 7, 534 + 2 * sin(t * 4), 1.25, rot=-8 + 5 * sin(a * 2)); return over(im, b)
def c_pull(t):
    """On top of the wall: sailors heave together, and the edge of the great cloth creeps out along the ropes."""
    t0 = at(1406, 0); a = t - t0; h = a * 1.5; pull = max(0, sin(h * 2 * pi)) ** .7; went = int(h) + ez(h % 1, 0, .5); im = view('blue', .4, .1); b = SUNNY(1130, 90, 56); lean = -9 - 13 * pull; ry = 540
    b += ''.join(g(cloud(0, 0, s), x + a * 10, y) for x, y, s in ((300, 130, .8), (820, 220, .6)))
    P_ = [(1010, 470, 150), (760, 470, 110)]; mast = lambda x, top: f'<path d="M{x} 640V{top}" stroke="{WOODD}" stroke-width="26" {OUT}/><path d="M{x-24} 560h48M{x-24} {top+30}h48" stroke="{ROPE}" stroke-width="13" {OUT}/><circle cx="{x}" cy="{top}" r="19" fill="{WOOD}" stroke="{WOODD}" stroke-width="6"/>'
    far = 60 + went * 46; b += f'<path d="M1010 170L1280 {120:.0f}M1130 640L1010 170" stroke="{ROPE}" stroke-width="7"/>' + mast(1010, 170); ex = lambda k: 1290 - far * (1 + .15 * k)
    sail = 'M1300 60' + ''.join(f'L{1290-far*1.6*(k/6)-10*sin(t*5+k)*(k>0):.0f} {62+k*17+12*sin(t*4+k*1.4):.0f}' for k in range(7)) + f'L1300 {250+14*sin(t*4):.0f}Z'; b += f'<path d="{sail}" fill="#fff3dc" stroke="#d6b98b" stroke-width="5" stroke-linejoin="round"/>' + ''.join(f'<path d="M1300 {90+k*44}Q{1240-far*.4:.0f} {90+k*36+8*sin(t*4+k):.0f} {1290-far*(.5+.22*k):.0f} {96+k*24:.0f}" stroke="#c8553d" stroke-width="12" fill="none" opacity=".85"/>' for k in range(4))
    b += f'<path d="M0 620H{W}V{H}H0Z" fill="{MARBLE["WALL"]}"/><path d="M0 620H{W}" stroke="{MARBLE["LIT"]}" stroke-width="22"/><path d="M0 640H{W}" stroke="{MARBLE["SHADE"]}" stroke-width="7"/>' + ''.join(f'<path d="M{x} 660V720" stroke="{MARBLE["SHADE"]}" stroke-width="6"/>' for x in range(80, 1280, 170))
    rope = lambda x: mix(500, 172, ez(x, 560, 1010)) if x > 600 else 500 + 6 * sin(x * .02 + t * 5) * (1 - pull); S_ = 1.55; back = -26 * pull; b += f'<path d="M1010 152L{640+back:.0f} {500:.0f}' + ''.join(f'L{x} {rope(x):.0f}' for x in range(600, -20, -40)) + f'" stroke="{ROPE}" stroke-width="10" fill="none" stroke-linejoin="round"/><path d="M1010 152L{640+back:.0f} 500" stroke="#b8924e" stroke-width="3" stroke-dasharray="6 9"/>'
    for i, X in enumerate((158, 300, 441, 582)):
        X += back; l = lean + 2 * sin(i * 2); hx = [(X + 78 + 26 * f, rope(X + 78 + 26 * f)) for f in (0, 1)]; b += shadow(X, 624, 60) + g(roman(t + i, loc(hx[1], X, 622, S_, l), loc(hx[0], X, 622, S_, l), kind='sailor', skin=SKINS[(i * 3 + 1) % 5], cloth=('#fff8ea', '#7fb3c9')[i % 2], trim=('#2f6fb0', '#c8553d')[i % 2], lean=l, mood=1 if pull < .4 else .3, look=.9), X, 622, S_)
    b += ''.join(f'<path d="M{640+i*24} {430-i*18}l{12-i*2} -20" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity="{pull:.2f}"/>' for i in range(3)) + g(cat(t, 'sit', look=.8, wide=.4), 1150, 622, .95); return over(im, b)
RIM = lambda v: (640 + 860 * cos(v), 206 - 60 * (1 - sin(v)) * 2.2)
EYE = lambda v: (640 + 178 * cos(v), 84 - 30 * sin(v) + 30)
def tierline(k, x): return mix(420, 214, k) - 118 * (.35 + .65 * k) * ((x - 640) / 640) ** 2       # the rows of seats seen from the stage rise at both sides
@lru_cache(None)
def stands(cols=88):
    """The seats seen from the stage, with everybody in them; cols is how many sit in a row."""
    c = MARBLE; xs = range(-20, 1301, 40); band = lambda k0, k1, col: f'<path d="M' + 'L'.join(f'{x} {tierline(k1, x):.0f}' for x in xs) + 'L' + 'L'.join(f'{x} {tierline(k0, x):.0f}' for x in reversed(xs)) + f'Z" fill="{col}"/>'; b = band(-.6, 1.14, c['SHADE']) + ''.join(band(i / 11, (i + 1) / 11, hexmix(c['WALL'], c['SHADE'], .3 * (i % 2))) for i in range(11))
    b += ''.join(f'<path d="M{x-9} {tierline(1.02, x):.0f}v-14q9 -11 18 0v14Z" fill="{c["DARK"]}"/>' for x in range(20, 1280, 40)) + '<path d="M' + 'L'.join(f'{x} {tierline(1.14, x):.0f}' for x in xs) + f'" stroke="{c["LIT"]}" stroke-width="9" fill="none"/>'
    q = {}
    for r in range(11):
        k = (r + .35) / 11; n = int(mix(.7, 1, 1 - k) * cols); w = mix(9.5, 6.4, k) * (88 / cols) ** .5
        for i in range(n):
            x = (i + .5 * (r % 2)) * 1300 / n; h = (sin(i * 12.99 + r * 78.2) * 43758.5) % 1; h2 = (sin(i * 4.7 + r * 3.1) * 9973) % 1; y = tierline(k, x)
            if abs((x + 80) % 200 - 100) < 9: continue
            q.setdefault((TUNICS[int(h * 7)], f'{w*2.1:.1f}'), []).append(f'M{x:.0f} {y+w*.5:.0f}h.1'); q.setdefault((SKINS[int(h2 * 5)], f'{w*1.5:.1f}'), []).append(f'M{x:.0f} {y-w*.9:.0f}h.1')
    b += ''.join(f'<path d="M{x-6+(x-640)*.0} {tierline(1, x):.0f}L{x+(640-x)*.06:.0f} {tierline(0, x):.0f}" stroke="{c["LIT"]}" stroke-width="13"/>' for x in range(20, 1300, 200))
    b += ''.join(f'<path d="{"".join(v)}" stroke="{c_}" stroke-width="{w}" stroke-linecap="round"/>' for (c_, w), v in sorted(q.items(), key=lambda z: z[0][0] in SKINS))
    wall = lambda y0, y1: 'M' + 'L'.join(f'{x} {tierline(0, x)+y0:.0f}' for x in xs) + 'L' + 'L'.join(f'{x} {tierline(0, x)+y1:.0f}' for x in reversed(xs)) + 'Z'
    return b + f'<path d="{wall(6, 74)}" fill="#b8553f"/><path d="{wall(6, 18)}" fill="{c["LIT"]}"/><path d="{wall(66, 78)}" fill="{c["LIT"]}"/><path d="{wall(76, 520)}" fill="#ecca8b"/>'
@lru_cache(None)
def standing(): return sv(f'<g transform="scale(1.25)"><path d="M0 0H1280V720H0Z" fill="url(#s)"/>{stands()}</g>'.replace('<g ', '<defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#4fb4ea"/><stop offset=".5" stop-color="#d5f0fa"/></linearGradient></defs><g ', 1))
def awning(t, u, n=18):
    """The great cloth from below: strips slide along ropes from the rim to the ring in the middle; u 0..1."""
    vs = [pi * (-.1 + 1.2 * i / n) for i in range(n + 1)]; b = ''; edge = []
    for i in range(n):
        q = ez(u, .3 * abs(i - n / 2) / (n / 2), .62 + .38 * abs(i - n / 2) / (n / 2)) if u < 1 else 1
        if q <= .005: continue
        A_1, B_1, C_, D1 = RIM(vs[i]), RIM(vs[i + 1]), EYE(vs[i + 1]), EYE(vs[i]); fl = 7 * sin(t * 3.4 + i) * (1.15 - q); p, r = pt(A_1, D1, q), pt(B_1, C_, q); s = (1 - q) * 20 + 9; b += f'<path d="M{f1(A_1)}Q{(A_1[0]+p[0])/2:.0f} {(A_1[1]+p[1])/2+s+fl:.0f} {f1(p)}Q{(p[0]+r[0])/2:.0f} {(p[1]+r[1])/2+16*(1-q)+fl:.0f} {f1(r)}Q{(B_1[0]+r[0])/2:.0f} {(B_1[1]+r[1])/2+s+fl:.0f} {f1(B_1)}Z" fill="{("#fbe9c6", "#e8906a")[i % 2]}" stroke="#c9a06a" stroke-width="2"/>'
    ropes = ''.join(f'<path d="M{f1(RIM(v))}L{f1(EYE(v))}" stroke="#b8924e" stroke-width="3.4"/>' for v in vs); poles = ''.join(f'<path d="M{f1(RIM(v))}v34" stroke="{WOODD}" stroke-width="8" stroke-linecap="round"/>' for v in vs)
    return poles + b + ropes + f'<ellipse cx="640" cy="114" rx="178" ry="30" fill="none" stroke="{WOODD}" stroke-width="7"/>'
def c_open(t):
    """The high point: the cloth opens over everybody, and the shadow runs over the seats."""
    t0 = at(1406, 1); a = t - t0; L = D_(1406, 1) + 3.4; u = ez(a, .3, L - 1.3); z = 1.16 - .12 * ez(a, 0, L); im = standing(); w, h = 1600 / z, 900 / z; im = im.resize((W, H), Image.BILINEAR, box=(800 - w / 2, 0, 800 + w / 2, h)).copy(); tr = lambda b: f'<g transform="translate({640-640*z:.2f} 0) scale({z:.4f})">{b}</g>'; xs = range(-20, 1301, 40)
    beam = (1 - ez(a, 0, .8)); low = mix(1.2, -2.6, ez(u, .1, .95)); sh_ = 'M' + 'L'.join(f'{x} {tierline(1.2, x):.0f}' for x in xs) + 'L' + 'L'.join(f'{x} {tierline(low, x):.0f}' for x in reversed(xs)) + 'Z'
    sun = SUNNY(640, 74, 40) + ''.join(f'<path d="M640 74L{640+900*cos(rad(v+a*4)):.0f} {74+900*sin(rad(v+a*4)):.0f}L{640+900*cos(rad(v+9+a*4)):.0f} {74+900*sin(rad(v+9+a*4)):.0f}Z" fill="#fff6c8" opacity="{.34*(1-ez(u, .1, .7)):.2f}"/>' for v in range(6, 180, 24)); hop = ez(a, L - 1.5, L - 1.1)
    b = sun + f'<path d="{sh_}" fill="#4a6fc4" opacity="{.24*ez(u, .05, .4):.2f}"/>' + (f'<path d="M560 140L720 140L{860:.0f} 640L{420:.0f} 640Z" fill="#fff3b8" opacity="{.3*ez(u, .6, 1):.2f}"/><ellipse cx="640" cy="600" rx="230" ry="46" fill="#fff0b0" opacity="{.6*ez(u, .6, 1):.2f}"/>') + awning(t, u); im = over(im, tr(b))
    F_ = [(1, 250, 1.25, 1), (3, 410, 1.3, 1), (6, 880, 1.3, -1), (0, 1040, 1.25, -1)]; return over(im, ''.join(shadow(x, 700, 60) + g(someone(i, t, h1=(54, -176 + 14 * sin(t * 7 + i)) if hop else (46, -150), h2=(-54, -176 - 14 * sin(t * 7 + i)) if hop else None, look=0, wink=0), x, 700 - 16 * abs(sin(t * 6 + i)) * hop, s, f) for i, x, s, f in F_) + shadow(640, 706, 60) + g(cat(t, 'sit', look=.6 * sin(t * 1.3), wide=1), 640, 706, 1.15) + COOL(.1 * ez(u, .5, 1)))
def c_relief(t):
    t0 = at(1406, 2); a = t - t0; r = cl((a - .1) / 1.6); im = over(view('blue', .5, 0), f'<path d="M0 0H{W}V170H0Z" fill="#fbe9c6"/>' + ''.join(f'<path d="M{x} 0L{x*1.24-150:.0f} {150+12*sin(t*2+x):.0f}H{x*1.24-10:.0f}L{x+112} 0Z" fill="#e8906a"/>' for x in range(-10, 1280, 224)) + g(spectators(t, 1, r), 0, 40) + COOL(.17))
    return over(im, shadow(640, 712, 90) + g(cat(t, 'flop' if a > .5 else 'sit', eye=.5), 640, 714 if a > .5 else 710, 1.6) + ''.join(g(heart(), 700 + 60 * sin(i * 2 + t), 560 - 130 * ((a * .5 + i * .33) % 1), .42, o=(1 - ((a * .5 + i * .33) % 1)) * ez(a, .8, 1.2)) for i in range(3)))

# ---- under the floor. The picture is 1500 high: the stage lies at y=560 and the ground of the corridors at y=1180
LAMP = '<path d="M-16 0H16L10 12H-10Z" fill="#c98a1c"/><path d="M0 -2C-13 -16 -2 -22 0 -36C6 -22 13 -16 0 -2Z" fill="#ffb84a"/><path d="M0 -4C-6 -12 0 -16 0 -23C4 -15 6 -10 0 -4Z" fill="#fff0b0"/>'
SHAFT = 640
def olive(s=1.): return g(f'<path d="M-15 0C-6 -60 -22 -96 -12 -140H14C22 -96 6 -60 17 0Z" fill="#8a5f3d"/><path d="M-6 -120L-60 -184M6 -120L62 -190M0 -130V-220" stroke="#8a5f3d" stroke-width="12" {OUT}/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in ((-70, -196, 50, '#5f9d5a'), (72, -200, 52, '#5f9d5a'), (0, -262, 66, '#5f9d5a'), (-34, -226, 50, '#74b368'), (40, -240, 48, '#74b368'), (0, -190, 46, '#6aa862'))) + ''.join(f'<circle cx="{x}" cy="{y}" r="10" fill="#d9433a"/>' for x, y in ((-84, -206), (-20, -276), (34, -214), (82, -190), (-34, -196), (22, -290))) + '<path d="M-52 0C-44 -26 44 -26 52 0Z" fill="#7fb552"/>', s=s)
def lift(t, y, who=1, tree_=1.): return f'<path d="M{SHAFT-92} {y-10}V{y-210}M{SHAFT+92} {y-10}V{y-210}" stroke="{ROPE}" stroke-width="6"/><path d="M{SHAFT-108} {y-14}H{SHAFT+108}V{y+10}H{SHAFT-108}Z" fill="{WOOD}"/><path d="M{SHAFT-60} {y-14}v24M{SHAFT} {y-14}v24M{SHAFT+60} {y-14}v24" stroke="{WOODD}" stroke-width="5"/>' + g(olive(), SHAFT - 14, y - 14, .8 * tree_) + (g(cat(t, 'sit', look=.6 * sin(t * 1.6), wide=1), SHAFT + 62, y - 14, .62) if who else '')
def cellar(t, y, spin, door=0., walkers=True):
    """The whole cut: seats and stage above, brick corridors below, the lift at height y, the wheel that turns by spin."""
    b = ''
    for x0 in (30, 285, 760, 1015): b += f'<path d="M{x0} 1180V840C{x0} 710 {x0+225} 710 {x0+225} 840V1180Z" fill="#4a2f26"/><path d="M{x0} 840C{x0} 710 {x0+225} 710 {x0+225} 840" stroke="#b8785a" stroke-width="20" stroke-dasharray="17 5" fill="none"/>' + f'<circle cx="{x0+112}" cy="800" r="{74+5*sin(t*9+x0):.0f}" fill="#ffb84a" opacity=".22"/>' + g(LAMP, x0 + 112, 806, 1.15)
    b += f'<path d="M{SHAFT-122} 532V1200H{SHAFT+122}V532Z" fill="#3b2620"/><path d="M{SHAFT-122} 560V1200M{SHAFT+122} 560V1200" stroke="{WOOD}" stroke-width="17"/>' + ''.join(f'<path d="M{SHAFT-122} {yy}h22M{SHAFT+122} {yy}h-22" stroke="{WOODD}" stroke-width="9"/>' for yy in range(640, 1200, 80)) + (f'<path d="M{SHAFT-100} 560H{SHAFT+100}L{SHAFT+122} 900H{SHAFT-122}Z" fill="#ffe9a3" opacity="{.4*door:.2f}"/>' if door > .02 else '')
    b += lift(t, y) + f'<path d="M0 1180H{W}V1300H0Z" fill="#8a5f42"/><path d="M0 1180H{W}" stroke="#a9764a" stroke-width="12"/><path d="M0 536H{SHAFT-112}V572H0ZM{SHAFT+112} 536H{W}V572H{SHAFT+112}Z" fill="{WOOD}"/><path d="M0 524H{SHAFT-112}V540H0ZM{SHAFT+112} 524H{W}V540H{SHAFT+112}Z" fill="#ecca8b"/>'
    dw = 112 * cos(1.45 * door); dh = 112 * sin(1.45 * door); b += f'<path d="M{SHAFT-112} 530L{SHAFT-112+dw:.0f} {530-dh:.0f}M{SHAFT+112} 530L{SHAFT+112-dw:.0f} {530-dh:.0f}" stroke="{WOODD}" stroke-width="18" stroke-linecap="round"/>'
    return b + wheel(t, spin, 1010, 1176) + ((lambda x: g(roman(t, (40, -148), (-40, -148), t * 1.1, cloth='#e58a5a', held=g(block(80, 46, '#a9764a', '#7a5230', '#c99a63', 8), -35, -22)), x, 1178, 1.0))(110 + (t * 38) % 330) if walkers else '')
def wheel(t, spin, x, y, s=1.):
    """Four people walk round a post and push its bars; the rope of the lift winds on it."""
    R, Y = 124, -68; back, front = '', ''; drum = f'<path d="M-30 0V-190H30V0Z" fill="{WOODD}"/><path d="M8 0V-190H30V0Z" fill="#5b3a22"/><path d="M-44 -118H44V-186H-44Z" fill="{WOOD}"/>' + ''.join(f'<path d="M-44 {-128-i*12}q44 14 88 0" stroke="{ROPE}" stroke-width="8" fill="none"/>' for i in range(5)) + f'<path d="M-52 -190H52V-204H-52Z" fill="{WOODD}"/>'
    for d, ex, i in sorted((sin(spin + i * pi / 2), cos(spin + i * pi / 2), i) for i in range(4)):
        f = 1 if d < 0 else -1; px, py = R * ex, 20 * d; X = px - f * 44 * max(.35, abs(d)); at_ = lambda dx: loc((px + dx, Y + py), X, py, .92, 8, f); bar = f'<path d="M0 {Y+4*d:.0f}L{px*1.2:.0f} {Y+py:.0f}" stroke="{WOOD}" stroke-width="13" {OUT}/>'
        man = shadow(X, py, 40) + g(roman(t + i, at_(-3), at_(7), spin * .9 + i * .3, kind=('man', 'straw')[i % 2], skin=SKINS[(i * 2 + 1) % 5], cloth=('#fff3dc', '#e58a5a', '#9bbf72', '#7fb3c9')[i], trim='#b8503a' if i != 1 else '#fff3dc', lean=8, look=.8), X, py, .92, f)
        if d < 0: back += man + bar
        else: front += bar + man
    return g(back + drum + front, x, y, s)
@lru_cache(None)
def cut_back():
    """What never moves in the tall picture, 1.25 times its size: the seats above, the bricks below."""
    im = Image.new('RGB', (1600, 1625)); im.paste(scene('under14'), (0, 900)); im.paste(scene('under14'), (0, 675)); im.paste(standing().crop((0, 125, 1600, 800)), (0, 0)); return im
def deep(t, c, b):
    """A window on the tall picture: c is its middle and how near it is."""
    X, Y, z = c; w, h = 1600 / z, 900 / z; x, y = X * 1.25 - w / 2, Y * 1.25 - h / 2; im = cut_back().resize((W, H), Image.BILINEAR, box=(x, y, x + w, y + h)); return over(im, f'<g transform="translate(640 360) scale({z:.4f}) translate({-X:.2f} {-Y:.2f})">{b}</g>')
turned = lambda t: .15 * min(t, at(1407, 1) - .3) + 1.7 * max(0, t - at(1407, 1) + .3)     # how far the wheel went round
def c_down(t):
    a = t - at(1407, 0); L = D_(1407, 0) + .9; u = ez(a, .15, L * .5); return deep(t, (640, mix(361, 930, u), 1), cellar(t, 1172, turned(t)) + ''.join(g(someone(i, t, h1=(46, -90)), x, 526, .9, f) for i, x, f in ((0, 330, 1), (4, 940, -1))))
def c_wheel(t):
    a = t - at(1407, 1); L = D_(1407, 1) + 1.7; u = ez(a, -.3, .9); y = 1172 - 270 * ez(a, .4, L); return deep(t, (mix(640, 860, u), mix(930, 1010, u), mix(1, 1.6, u)), cellar(t, y, turned(t), 0, False))
def c_hatch(t):
    a = t - at(1407, 2); L = D_(1407, 2) + 1.0; u = ez(a, -.3, 1.0); y = 902 - 140 * ez(a, .15, L); return deep(t, (mix(860, 640, u), mix(1010, 640, u), mix(1.6, 1.25, u)), cellar(t, y, turned(t), ez(a, .5, D_(1407, 2) + .3), False))
def c_tree(t):
    t0 = at(1407, 3); a = t - t0; L = D_(1407, 3); u = ez(a, L * .1, L * .85); im = standing().resize((W, H), Image.BILINEAR, box=(70, 60, 1530, 881)).copy(); y = mix(640, 0, u); wow = ez(a, L * .8, L)
    hole = f'<ellipse cx="640" cy="628" rx="204" ry="40" fill="#3b2620"/>'; b = hole + f'<clipPath id="up"><path d="M0 -400H1280V628H844A204 40 0 0 1 436 628H0Z"/></clipPath><g clip-path="url(#up)">' + g(olive(), 632, 640 + y * .8, 1.62, rot=2.5 * sin(t * 6) * (1 - wow) + 1.2 * sin(t * 2)) + g(cat(t, 'sit', look=.5 * sin(t * 2), wide=1), 716, 646 + y * .8, 1.0) + '</g>'
    b += f'<path d="M434 634A206 40 0 0 0 846 634" stroke="{WOOD}" stroke-width="16" fill="none"/>' + puffs(t, 640, 650, 330, 90, .8 * sin(pi * ez(a, .1, L)), 10) + ''.join(f'<path d="M{640+250*cos(rad(v)):.0f} {330-250*sin(rad(v)):.0f}l{44*cos(rad(v)):.0f} {-44*sin(rad(v)):.0f}" stroke="#ffd93b" stroke-width="12" stroke-linecap="round" opacity="{wow*(.6+.4*sin(t*7+v)):.2f}"/>' for v in range(-20, 210, 23))
    F_ = [(3, 130, 1.5, 1), (0, 300, 1.4, 1), (6, 990, 1.5, -1), (1, 1150, 1.45, -1)]; b += ''.join(shadow(x, 704, 62) + g(someone(i, t, h1=mixp((40, -60), (52, -178 + 14 * sin(t * 8 + i)), wow), h2=mixp((-20, -60), (-52, -178 - 14 * sin(t * 8 + i)), wow), look=.8), x, 704 - 20 * abs(sin(t * 6 + i)) * wow, s, f) for i, x, s, f in F_); return over(im, b)
mixp = lambda a, b, x: (mix(a[0], b[0], x), mix(a[1], b[1], x))

# ---- today
@lru_cache(None)
def inside_now():
    """The building from within, today: quiet, broken, with grass and flowers between the stones."""
    c = NOW; ell = lambda k: f'cx="640" cy="{mix(450, 392, k):.0f}" rx="{mix(270, 690, k):.0f}" ry="{mix(88, 300, k):.0f}"'; top = lambda v: 372 - 262 * sin(v); o = ''
    for lev, (v0, v1) in enumerate(((.02, pi - .02), (.95, pi - .1), (1.5, pi - .22))):     # the far wall, highest on the left
        P_ = [(640 + 690 * cos(mix(v0, v1, i / 40)), top(mix(v0, v1, i / 40)) - lev * 62) for i in range(41)]; Q_ = [(x, y - 62 + (7 * ((i * 7) % 5) if (i < 5 and lev) or lev == 2 else 0)) for i, (x, y) in enumerate(P_)]; o += f'<path d="{poly(P_ + Q_[::-1])}" fill="{hexmix(c["WALL"], "#d99a72", .16 * lev + .05)}"/>'
        o += ''.join(f'<path d="M{x-13:.0f} {y-6:.0f}V{y-32:.0f}q13 -20 26 0V{y-6:.0f}Z" fill="{("#7a5a44", "#7a5a44", "#f7c4a0")[lev]}"/>' for i, (x, y) in enumerate(P_) if i % 2 and 1 < i < 40)
    o += ''.join(f'<ellipse {ell(1 - i * .125)} fill="{("#d8ab7c", "#caa070", "#dbb488", "#c4936a", "#d2a67a", "#bf8d66", "#d8b48a")[i]}"/>' for i in range(7)); o += ''.join(f'<path d="M{f1((640 + mix(290, 660, .1) * cos(v), mix(444, 396, .1) - 96 * sin(v)))}L{f1((640 + 676 * cos(v), 394 - 290 * sin(v)))}" stroke="#b07f58" stroke-width="9" opacity=".5"/>' for v in [i * pi / 9 + .16 for i in range(18)])
    o += ''.join(f'<path d="M{640+q*cos(v)-26:.0f} {y0-w*sin(v)+12:.0f}q26 -26 52 0q-26 14 -52 0Z" fill="{("#8fb562", "#7da653")[i%2]}"/>' for i, (v, q, y0, w) in enumerate((i * .7 + .2, 380 + (i * 83) % 240, 420, 140 + (i * 47) % 90) for i in range(16)))
    o += f'<path d="M930 250C1010 270 1080 304 1120 344L1064 372C1020 338 960 306 900 290Z" fill="#fdf3dc"/><path d="M922 262C1000 284 1064 316 1104 356M912 276C980 296 1040 326 1080 364" stroke="{SHADE}" stroke-width="4" fill="none"/>'      # some seats of white marble
    o += f'<ellipse {ell(.02)} fill="#8a5f45"/><clipPath id="hy"><ellipse cx="640" cy="452" rx="258" ry="82"/></clipPath><g clip-path="url(#hy)"><rect x="380" y="360" width="520" height="180" fill="#6b4837"/>' + ''.join(f'<path d="M{x0} {452-w}Q640 {452-w*1.9:.0f} {1280-x0} {452-w}" stroke="#dcb084" stroke-width="12" fill="none"/><path d="M{x0} {452+w}Q640 {452+w*1.9:.0f} {1280-x0} {452+w}" stroke="#dcb084" stroke-width="12" fill="none"/>' for x0, w in ((430, 14), (410, 32), (400, 50))) + ''.join(f'<path d="M{x} 380V530" stroke="#c4936a" stroke-width="8"/>' for x in range(440, 880, 50)) + '<path d="M380 360H900V416H380Z" fill="#ecca8b"/><path d="M380 416H900" stroke="#a9764a" stroke-width="7"/></g>' + f'<ellipse cx="640" cy="452" rx="262" ry="85" fill="none" stroke="{LIT}" stroke-width="8"/>'
    return sv(f'<g transform="scale(1.25)"><defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#a9a0dc"/><stop offset=".45" stop-color="#ffd3ae"/></linearGradient></defs><path d="M0 0H1280V720H0Z" fill="url(#s)"/><circle cx="1010" cy="150" r="52" fill="#fff3c8"/><circle cx="1010" cy="150" r="96" fill="#fff3c8" opacity=".35"/><path d="M0 560H1280V720H0Z" fill="#b98a63"/>{o}<path d="M-20 720V640C200 590 420 640 640 650S1100 600 1300 640V720Z" fill="#e6ca96"/><path d="M-20 640C200 590 420 640 640 650S1100 600 1300 640" stroke="{LIT}" stroke-width="12" fill="none"/></g>')
def c_quiet(t):
    a = t - at(1408, 0); z = 1.14 - .012 * a; w, h = 1600 / z, 900 / z; im = inside_now().resize((W, H), Image.BILINEAR, box=((1600 - w) * (.2 + .1 * a), 900 - h, (1600 - w) * (.2 + .1 * a) + w, 900)); b = ''.join(swift(t + i, 1180 - ((a * (54 + i * 7) + i * 230) % 1300), 110 + i * 34 + 22 * sin(t * 1.3 + i * 2), .55 + .06 * i, '#6a5f80') for i in range(5))
    b += ''.join(poppy(x + 3 * sin(t * 1.5 + x), y, s) for x, y, s in ((140, 660, 1.3), (190, 676, 1.0), (1010, 652, 1.2), (1060, 668, 1.4), (1110, 650, .9), (420, 676, 1.0))) + shadow(700, 690, 60) + g(cat(t, 'sit', look=.6 * sin(t * .9), eye=.8), 700, 690, 1.25)
    k = 16 * abs(sin(t * 9)); b += g(f'<path d="M0 0C{-k-6:.0f} -26 {-k-14:.0f} -8 0 2C{k+14:.0f} -8 {k+6:.0f} -26 0 0Z" fill="#7a9fe0"/><path d="M0 -4V6" stroke="{K}" stroke-width="3"/>', 760 + 90 * sin(t * .8), 520 + 30 * sin(t * 1.9), 1.2); return over(im, b)
def c_fell(t):
    """Years go by and some stones come down; they lie in the grass, and one becomes a bed."""
    t0 = at(1408, 2); t1 = at(1408, 3); a = t - t0; e = t1 + D_(1408, 3) + 1.6 - t0; s0 = t1 - t0 - .25; q = ez(a, s0 + .1, s0 + 1.2); B_ = (560, 612, .8); im = view('roma', .5, 1, 1.02); b = (g(new_(), *B_) if q < 1 else '') + (g(ruin(), *B_, o=q) if q > .01 else ''); fall = ''
    for i, (x0, y0, x1, y1, s, d) in enumerate(((730, 200, 930, 664, .62, 0), (800, 250, 1040, 650, .5, .12), (860, 330, 1130, 672, .66, .2), (780, 180, 860, 682, .5, .3), (900, 380, 1000, 690, .55, .38), (840, 240, 1210, 656, .46, .46))):
        u = cl((a - s0 - d) / .95); y = mix(y0, y1, u * u) if u < 1 else y1 - 26 * abs(sin(pi * min(1, (a - s0 - d - .95) / .4))) * (a - s0 - d < 1.35); p = cl((a - s0 - d) / .12)
        if p > 0: fall += (shadow(x1, y1, 60 * s, .22 * u)) + g(block(110, 70), mix(x0, x1, u), y, s, rot=(1 - u) * 200 * (1 if i % 2 else -1), o=p)
    b += puffs(t * 1.3, 960, 670, 420, 170, .9 * sin(pi * ez(a, s0 + .5, s0 + 2.4)), 16) + shadow(230, 694, 150) + g(STONE, 230, 694, 1.05); c0 = s0 + 1.5; w = ez(a, 0, c0 - .2); x = mix(620, 420, w) if a < c0 else mix(420, 236, ez(a, c0, c0 + .45)); j = 120 * sin(pi * ez(a, c0, c0 + .45)) if a < c0 + .45 else 0; on_ = a >= c0 + .45; y = mix(702, 616, ez(a, c0, c0 + .45))
    b += (shadow(x, 704, 50) if not on_ and a < c0 else '') + (g(cat(t, 'sleep' if a > c0 + 1.1 else 'sit', look=.5), 226 if a > c0 + 1.1 else x, 612, 1.12) if on_ else g(cat(t, 'walk', walk=-x / 62 if a < c0 else .2), x, y - j, 1.05, -1)); return over(im, b + fall)
SELFIE = g(CAM, 0, 0)
def c_visit(t):
    """Everybody photographs the building; the last one photographs the cat."""
    a = t - at(1408, 4); L = D_(1408, 4); fl = lambda s: max(0, 1 - abs(a - s) / .13); peek = max(ez(a, L * .72, L * .78) * (1 - ez(a, L + .3, L + .5)), 0)
    b = g(ruin(), 720, 606, .74) + tiny(t, [(i, 440 + i * 61 + 8 * sin(t + i), 640 + i % 3 * 5, .17, 1 if i % 2 else -1) for i in range(11)], 0) + ''.join(visitor(t, i, ar, x, 690 - 7 * abs(sin(t * 4 + i)), s, f, e) for i, ar, x, s, f, e in ((1, (150, -150), 620, 1.05, 1, ''), (2, (150 + 10 * sin(t * 5), -30), 760, 1.2, 1, ''), (3, (20, -150), 880, .85, 1, ''), (0, (128, 122), 1060, 1.3, -1, SELFIE)))
    b += shadow(280, 702, 160) + g(STONE, 280, 702, 1.12) + g(cat(t, 'sleep', eye=.95 * peek), 262, 614, 1.35) + visitor(t, 4, (112, 106), 520, 706, 1.45, -1, g(CAM, 4, 22)); k = (fl(L * .3), fl(L * .7)); b += ''.join(f'<circle cx="{x}" cy="{y}" r="{r*v:.0f}" fill="#fff" opacity="{.85*v:.2f}"/>' for x, y, r, v in ((996, 508, 110, k[0]), (430, 540, 130, k[1])) if v > 0); return over(view('roma', .5, 1, 1.02), b)
def lane_arch(glow_): return g(archway(1, 0, glow_, dict(NOW, WALL='#e9cfa4')), 640 - 640 * .82, 128, .82)
def c_seek(t):
    """At home, in any street: two children look up at an old gate."""
    a = t - at(1409, 0); b = '<path d="M330 -10H950V668H330Z" fill="#f3d9b0"/>' + ''.join(g('<path d="M-34 60V-60H34V60Z" fill="#6f8fa5"/><path d="M-66 62V-62H-36V62ZM36 62V-62H66V62Z" fill="#c8664a"/><path d="M-50 68h100" stroke="#a9764a" stroke-width="12"/>', x, 60) for x in (440, 840)) + lane_arch(0) + '<path d="M484 456A156 156 0 0 1 796 456V668H484Z" fill="#bfe2f4"/><path d="M484 590C580 560 700 566 796 590V668H484Z" fill="#9cc96f"/>' + cypress(560, 610, .5) + pine(720, 610, .55); im = over(view('lane', .5, .9, 1.02), b)
    return over(im, visitor(t, 1, (150 + 8 * sin(t * 4), -20), mix(150, 330, ez(a, -.3, 1.0)), 696, 1.45, 1) + visitor(t, 2, (128 + 8 * sin(t * 5), -20), mix(1130, 960, ez(a, -.3, 1.0)), 696, 1.2, -1) + shadow(640, 700, 50) + g(cat(t, 'sit', look=0, wide=ez(a, .6, 1)), 640, 700, 1.1))
def c_key(t):
    """The keystone shines; the cat has found the best place on it."""
    a = t - at(1409, 1); t2 = at(1409, 2); gl = ez(a, .5, 1.0); z = mix(1, 1.32, ez(a, -.2, 1.6)); sky = view('blue', .5, .3).copy(); y = ez(t, t2 + D_(1409, 2) + .1, t2 + D_(1409, 2) + .5) * (1 - ez(t, t2 + D_(1409, 2) + 1.5, t2 + D_(1409, 2) + 1.8))
    b = cloud(200 + 8 * a, 150, 1) + cloud(1120 + 6 * a, 90, .8) + g(archway(1, 0, gl * (.8 + .2 * sin(t * 4))), 0, 160) + ''.join(g('<path d="M0 -26L6 -6L26 0L6 6L0 26L-6 6L-26 0L-6 -6Z" fill="#ffd93b"/>', 640 + 150 * cos(i * 1.26 + .4), 330 + 120 * sin(i * 1.26 + .4), gl * (.75 + .45 * sin(t * 5 + i * 2)) + .001) for i in range(5)) + g(cat(t, 'sit', yawn=y, look=.3), 640, 232, .92)
    im = over(sky, f'<g transform="translate({640-640*z:.1f} {300-300*z+20:.1f}) scale({z:.3f})">{b}</g>'); T(im, 'אֶבֶן הָרֹאשׁ', 640, 620, 96, ez(t, t2 + .5, t2 + .9), '#b8413a'); return im
def c_bye(t):
    a = t - at(1409, 3); x = mix(850, 1340, cl(a / 6)); y = 236 - 120 * ez(a, .2, 5); im = over(view('eve', .5, 1, 1.02), g(ruin(), 640, 604, .7) + g(plane(t), x, y, .9, rot=-16) + shadow(230, 698, 150) + g(STONE, 230, 698, 1.05) + g(cat(t, 'sit', yawn=ez(a, 1.6, 2.1) * (1 - ez(a, 3.0, 3.4)), look=.6), 226, 616, 1.3) + ''.join(visitor(t, i, (150 + 22 * sin(t * 8 + i), -14), X, 698, s, f) for i, X, s, f in ((1, 760, 1.1, -1), (2, 900, 1.25, -1), (3, 1030, 1.0, -1), (0, 1150, 1.25, -1))))
    T(im, 'לְהִתְרָאוֹת!', 640, 92, 88, ez(a, .1, .7), '#b8413a'); return im
Z = .35
SHOTS = [(0, c_title), (at(1401, 0) - .3, c_map), (at(1401, 2) - Z, c_look), (at(1401, 3) - Z, c_name), (at(1402, 0) - .4, c_back), (at(1402, 1) - Z, c_emperor), (at(1402, 2) - Z, c_build), (at(1402, 3) - Z, c_mater), (at(1403, 0) - .4, c_arches), (at(1403, 2) - Z, c_arch), (at(1403, 3) - Z, c_hold), (at(1404, 0) - .4, c_morning), (at(1404, 1) - Z, c_ticket), (at(1404, 2) - Z, c_find), (at(1405, 0) - .4, c_seats), (at(1405, 1) - Z, c_stadium), (at(1405, 2) - Z, c_stairs),
         (at(1406, 0) - 1.3, c_hot), (at(1406, 0) + .75, c_pull), (at(1406, 1) - .2, c_open), (at(1406, 2) - .3, c_relief), (at(1407, 0) - .4, c_down), (at(1407, 1) - Z, c_wheel), (at(1407, 2) - Z, c_hatch), (at(1407, 3) - Z, c_tree), (at(1408, 0) - .4, c_quiet), (at(1408, 2) - Z, c_fell), (at(1408, 4) - Z, c_visit), (at(1409, 0) - .4, c_seek), (at(1409, 1) - Z, c_key), (at(1409, 3) - Z, c_bye)]
# ---- pictures for the page
def art():
    A = HERE + '/../../assets/'; t = 1.0; tidy = lambda b: re.sub(r'(?<=\d)\.0(?=\D)', '', b); wall = f'<rect width="800" height="600" fill="#7a4b35"/><path d="' + ''.join(f'M0 {y}H800' for y in range(20, 600, 40)) + ''.join(f'M{x} {y}v40' for i, y in enumerate(range(20, 600, 40)) for x in range(40 + i % 2 * 40, 800, 80)) + '" stroke="#8f5a3f" stroke-width="4"/>'
    fit = lambda b, x, y, k: f'<g transform="translate({x} {y}) scale({k})">{b}</g>'
    sailor = lambda x, y, s, l, h, i: shadow(x, y, 60 * s) + g(roman(t + i, loc(h[1], x, y, s, l), loc(h[0], x, y, s, l), kind='sailor', skin=SKINS[(i * 3 + 1) % 5], cloth=('#fff8ea', '#7fb3c9')[i % 2], trim=('#2f6fb0', '#c8553d')[i % 2], lean=l, look=.9), x, y, s); rope = lambda x: 476 if x < 350 else mix(476, 196, (x - 350) / 310)
    gate_ = lambda n, x: g(gate(n), x, 560, 1.02); hand = f'<path d="M-40 230C-60 130 -30 90 -10 60L40 70C70 120 60 180 70 230Z" fill="#f0c6a0"/>'
    P = {'colosseum': doc(1200, 800, 'roma', g(ruin(), 640, 640, .92) + shadow(250, 762, 190) + g(STONE, 240, 762, 1.35) + g(cat(t, 'sit', look=.6), 236, 654, 1.75) + poppy(410, 770, 1.3) + poppy(446, 780, 1.0) + swift(t, 1010, 130, .9) + swift(t + 1, 1090, 190, .6), 180),
         'fact-colosseum-old': doc(800, 600, 'dig', g(whole(2.5, 0), 420, 470, .6) + g(crane(.6, block(110, 64), 150), 120, 532, .95) + ''.join(shadow(x, 560, 50) + g(roman(t + i, (40, -148), (-40, -148), .15 + i * .4, kind=('man', 'straw')[i % 2], skin=SKINS[i * 2], cloth=('#e58a5a', '#9bbf72')[i], trim='#fff3dc', held=g(block(84, 38, k=10), -35, -22)), x, 560, 1.15) for i, x in enumerate((440, 600))), 260),
         'fact-colosseum-seats': alone(800, 600, '<rect width="800" height="600" fill="#8fd0f0"/>' + fit(bowl_picture() + crowd(t, .8), -112, -20, .8)),
         'fact-colosseum-ticket': doc(800, 600, 'roma', gate_('LI', 86) + gate_('LII', 392) + gate_('LIII', 698) + g(hand, 560, 420) + g(shard('LII'), 590, 420, 1.55, rot=-4) + f'<path d="M488 512l36 -20" stroke="#f0c6a0" stroke-width="32" {OUT}/>', 200),
         'fact-colosseum-shade': alone(800, 600, f'<rect width="800" height="600" fill="#8fd0f0"/>' + fit(SUNNY(640, 60, 40) + stands(48) + awning(t, .52), -240, 0, 1) + f'<path d="M660 540V180" stroke="{WOODD}" stroke-width="20" {OUT}/><path d="M0 476H350L660 196" stroke="{ROPE}" stroke-width="8" fill="none"/><path d="M0 540H800V600H0Z" fill="{MARBLE["WALL"]}"/><path d="M0 540H800" stroke="{MARBLE["LIT"]}" stroke-width="16"/>' + ''.join(sailor(x, 541, 1.35, -16, [(x + 64 + 24 * f, rope(x + 64 + 24 * f)) for f in (0, 1)], i) for i, x in enumerate((120, 262)))),
         'fact-colosseum-lift': alone(800, 600, wall + fit(cellar(.6, 1000, .9, .9, False), -326, -505, .88)),
         'fact-colosseum-arch': alone(800, 600, '<defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#7cc6ec"/><stop offset="1" stop-color="#fdeedd"/></linearGradient></defs><rect width="800" height="600" fill="url(#s)"/>' + cloud(130, 110, .9) + cloud(690, 80, .7) + '<path d="M0 520C200 490 600 490 800 520V600H0Z" fill="#9cc96f"/>' + fit(shadow(640, 662, 400) + archway(1, 0, 1), -112, 24, .8) + shadow(400, 566, 60) + g(cat(t, 'sit', look=.2), 400, 566, 1.3))}
    for n, s in P.items(): s = tidy(s); open(A + n + '.svg', 'w').write(s); print(n, len(s) // 1024, 'KB')
    sh = Image.new('RGB', (4 * 480, 2 * 360), '#fff')
    for i, (n, s) in enumerate(P.items()): w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=474, output_height=474 * h // w))).convert('RGB'); sh.paste(im, (i % 4 * 480, i // 4 * 360))
    sh.save('out/colosseum-art.png')
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__':
    if sys.argv[1] == 'art': art()
    else: world(); atlantic(); film.main(still, raw, END, 'colosseum')
