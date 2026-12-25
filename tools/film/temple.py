"""The Temple film and the page's pictures. Run inside video-work/: python3.11 ../tools/film/temple.py sheet 2,10,30 | render | art
A family goes up to Jerusalem at Sukkot. All drawings are original. The Temple is always marked "for illustration": nobody knows exactly how it looked."""
import re
from pyramids import *
from PIL import ImageFilter
from temple_timeline import AT, END, TUNE, BEAT, at, D as DUR
BLUR = ImageFilter.GaussianBlur(3)
D_ = lambda k, i: DUR[str(k)][i]
WHITE, SHADE, GOLD, GOLDD = '#fdf8ec', '#e3d7bb', '#f2bf45', '#c98f22'      # the building
LIME, LIMED, JOINT = '#ecdcb4', '#d3bd8a', '#b39a66'                       # Jerusalem stone
C_ = lambda *p: ' '.join(f'{v:.1f}' for v in p)
def line(p, c, w, o=1.): return f'<path d="M{"L".join(C_(*q) for q in p)}" stroke="{c}" stroke-width="{w:.1f}" fill="none" {OUT}' + (f' opacity="{o:.2f}"' if o < 1 else '') + '/>'

# ---- people. Feet on y=0, turned a little to the right. sh, hem: height of the shoulders and of the hem; sw, hw: half widths there; hs: size of the head
def who(robe, trim, hair, hairc='#3a2418', skin='#e0a878', sh=178, hem=26, sw=27, hw=41, hs=1., belt=None, mantle=None, beard=None, shoe='#8a5a33', legs=None, n=0.):
    return dict(robe=robe, trim=trim, hair=hair, hairc=hairc, skin=skin, sh=sh, hem=hem, sw=sw, hw=hw, hs=hs, belt=belt or trim, mantle=mantle, beard=beard, shoe=shoe, legs=legs, n=n)
KID = dict(sh=108, hem=32, sw=21, hw=33, hs=.95)
GIRL = who('#2fa39a', '#f4c95d', 'braids', '#4a2a18', n=.4, **KID)
BOY = who('#e9a03b', '#fff1cf', 'curls', '#5b3a22', n=1.7, sh=84, hem=26, sw=18, hw=28, hs=.88)
GRAN = who('#a8576f', '#f3d9b8', 'scarf', '#f1e4d2', '#d99e72', sh=160, hw=45, sw=28, n=2.3, mantle='#7d3f58')
DAD = who('#5c7fb0', '#f3e2b8', 'wrap', '#f3e2b8', '#d2955f', sh=182, sw=31, hw=43, beard='#3a2418', mantle='#c9b58c', n=3.1)
GIRL2 = {**GIRL, 'robe': '#2f9bb3', 'trim': '#ffffff', 'hem': 46, 'legs': '#4a4f7a', 'shoe': '#e0566b'}       # the same family's children today
BOY2 = {**BOY, 'robe': '#e9713b', 'trim': '#ffffff', 'hem': 40, 'hw': 21, 'legs': '#3f6f9a', 'shoe': '#ffffff'}
GRAN2 = {**GRAN, 'robe': '#a8576f', 'trim': '#f3d9b8', 'hair': 'bun', 'hairc': '#d8d3d0', 'mantle': None, 'belt': None, 'hw': 39, 'shoe': '#5b3a22'}
def levite(n, beard='#3a2418', hairc='#3a2418', skin='#d99e6b', hair='cap', belt='#d9cfb8', sh=172, robe='#ffffff'): return who(robe, '#e6dcc4', hair, hairc, skin, sh=sh, sw=28, hw=42, beard=beard, belt=belt, n=n)
LEV = [levite(.3), levite(1.1, None, '#5b3a22', '#e8b98f', sh=160), levite(2.2, '#8a8580', '#8a8580', '#c98f5f'), levite(2.9, '#5b3a22', '#5b3a22', '#e0a878'), levite(3.7, None, '#241a17', '#a9683c', sh=164), levite(4.4, '#241a17', '#241a17', '#c98553')]
PRIEST = [levite(5.1, '#3a2418', '#3a2418', '#d99e6b', 'turban', '#c8483f', 176), levite(5.9, '#8a8580', '#8a8580', '#c98f5f', 'turban', '#c8483f', 176)]
def visage(t, c, look, mood, sing, shut, gaze=0.):
    """A round face, 0,0 is its middle; look turns it from -1 to 1."""
    s = c['skin']; d = hexmix(s, '#6b2f14', .34); x0 = look * 10; q = 10.8 * (1 - .13 * abs(look)); blink = ((t + c['n']) % 3.6) < .13 if shut is None else shut; e = ''
    for k in (-1, 1):
        x = x0 + k * q; e += f'<path d="M{x-6:.1f} -2q6 {-6.5 if shut else 4} 12 0" stroke="{K}" stroke-width="3.4" fill="none" {OUT}/>' if blink else f'<circle cx="{x:.1f}" cy="{-3+gaze:.1f}" r="4.7" fill="{K}"/><circle cx="{x+1.7:.1f}" cy="{-5+gaze:.1f}" r="1.7" fill="#fff"/>'
        e += f'<path d="M{x-6:.1f} {-13-(k*3 if mood<0 else 0):.1f}q6 {-4 if mood>=0 else -1} 12 {k*6 if mood<0 else 0}" stroke="{hexmix(c["hairc"], K, .4) if c["hair"] not in ("scarf","wrap") else "#5b3a22"}" stroke-width="2.6" fill="none" {OUT}/>'
    m = f'<path d="M{x0-7-sing:.1f} 12Q{x0:.1f} {9-sing:.1f} {x0+7+sing:.1f} 12Q{x0+5:.1f} {17+13*sing:.1f} {x0:.1f} {17+13*sing:.1f}T{x0-7-sing:.1f} 12Z" fill="#7c2f35"/><path d="M{x0-4:.1f} {15+10*sing:.1f}Q{x0:.1f} {11+8*sing:.1f} {x0+4:.1f} {15+10*sing:.1f}Q{x0:.1f} {18+11*sing:.1f} {x0-4:.1f} {15+10*sing:.1f}Z" fill="#e8718a"/>' if sing > .06 else f'<path d="M{x0-8:.1f} {12 if mood>0 else 17}Q{x0:.1f} {12+9*mood:.1f} {x0+8:.1f} {12 if mood>0 else 17}" stroke="{K}" stroke-width="3.2" fill="none" {OUT}/>'
    b = ''
    if c['beard']: b = f'<path d="M-29 0C-33 30 {-16+x0*.5:.0f} 48 {x0*.8:.0f} 48S33 30 29 0C26 12 {x0+15:.0f} 7 {x0:.0f} 7S-26 12 -29 0Z" fill="{c["beard"]}"/>'; m = f'<ellipse cx="{x0:.1f}" cy="15" rx="11" ry="{6+4*sing:.1f}" fill="{hexmix(c["beard"], "#ffffff", .1)}"/>' + m
    return f'<circle cx="{-29-look*4:.1f}" cy="1" r="7" fill="{d}"/><circle cx="{29-look*4:.1f}" cy="1" r="7" fill="{s}"/><ellipse rx="30" ry="31" fill="{s}"/>{b}{e}<path d="M{x0+look*4-2:.1f} 1q{4+look*3:.1f} 5 -1 6" stroke="{d}" stroke-width="2.8" fill="none" {OUT}/>{m}' + ''.join(f'<ellipse cx="{x0+k*18:.1f}" cy="8" rx="5.5" ry="4" fill="#e8517a" opacity=".25"/>' for k in (-1, 1) if not c['beard'])
def hairdo(t, c, back, sway=0.):
    """What is behind the head and what is on it."""
    h, k, d = c['hair'], c['hairc'], hexmix(c['hairc'], '#20120c', .35); lo = hi = ''
    if h == 'braids':
        for s in (-1, 1): p = f'M{s*24} 2C{s*36} 14 {s*33+sway:.1f} 34 {s*31+sway*2:.1f} 52'; hi += f'<path d="{p}" stroke="{k}" stroke-width="13" fill="none" {OUT}/><path d="{p}" stroke="{d}" stroke-width="13" stroke-dasharray="3 9" fill="none"/><path d="M{s*31+sway*2-7:.1f} 50h14" stroke="#e0483f" stroke-width="7" {OUT}/><path d="M{s*31+sway*2:.1f} 56l-5 9M{s*31+sway*2:.1f} 56l5 9" stroke="{k}" stroke-width="5" {OUT}/>'
        hi += f'<path d="M-33 8C-40 -46 40 -46 33 8C34 -10 22 -21 2 -25C-18 -22 -33 -10 -33 8Z" fill="{k}"/><path d="M2 -35V-23" stroke="{d}" stroke-width="2.5"/>'
    elif h == 'curls': hi = ''.join(f'<circle cx="{31*cos(a):.1f}" cy="{-5-27*sin(a):.1f}" r="11" fill="{k}"/>' for a in (i * pi / 7 for i in range(8))) + f'<path d="M-27 -10C-24 -38 24 -38 27 -10C14 -20 -14 -20 -27 -10Z" fill="{k}"/>'
    elif h in ('scarf', 'wrap'):
        lo = f'<path d="M-35 -4C-42 40 -40 52 -30 60H30C40 52 42 40 35 -4Z" fill="{hexmix(k, "#6b4a3a", .22)}"/>'; hi = f'<path d="M-34 10C-42 -48 42 -48 34 10C40 30 36 44 30 54C28 30 31 14 26 -4C18 -20 -18 -20 -26 -4C-31 14 -28 30 -30 54C-36 44 -40 30 -34 10Z" fill="{k}"/>' + (f'<path d="M-31 -14C-20 -27 20 -27 31 -14" stroke="{c["trim"] if h == "scarf" else "#a8443c"}" stroke-width="6" fill="none" {OUT}/>' if h == 'wrap' else f'<path d="M-27 -3C-19 -21 19 -21 27 -3" stroke="#cfc6c0" stroke-width="6" fill="none"/>')
    elif h in ('cap', 'turban'):
        hi = f'<path d="M-30 4C-34 -20 -27 -28 -20 -28H20C27 -28 34 -20 30 4L24 -10C12 -17 -12 -17 -24 -10Z" fill="{k}"/>'; w = '#fbf7ec'; e = '#d8cfba'
        hi += f'<path d="M-33 -13C-33 -40 33 -40 33 -13C14 -21 -14 -21 -33 -13Z" fill="{w}" stroke="{e}" stroke-width="2.5"/>' if h == 'cap' else f'<path d="M-34 -12C-44 -44 -14 -58 0 -58S44 -44 34 -12C14 -21 -14 -21 -34 -12Z" fill="{w}" stroke="{e}" stroke-width="2.5"/><path d="M-36 -24Q4 -34 34 -50M-30 -42Q10 -44 37 -28" stroke="{e}" stroke-width="3" fill="none"/>'
    elif h == 'crown': hi = f'<path d="M-31 6C-38 -40 38 -40 31 6L24 -10C12 -19 -12 -19 -24 -10Z" fill="{k}"/><path d="M-30 -16L-34 -48L-17 -34L0 -54L17 -34L34 -48L30 -16C14 -23 -14 -23 -30 -16Z" fill="{GOLD}" stroke="{GOLDD}" stroke-width="3" {OUT}/><circle cx="0" cy="-31" r="4" fill="#c8483f"/>'
    elif h == 'bun': lo = f'<circle cy="-36" r="15" fill="{hexmix(k, "#8a8580", .2)}"/>'; hi = f'<path d="M-32 8C-40 -44 40 -44 32 8C30 -14 18 -22 0 -20S-30 -14 -32 8Z" fill="{k}"/>'
    elif h == 'afro': lo = f'<circle cy="-8" r="42" fill="{k}"/>'; hi = f'<path d="M-32 2C-40 -44 40 -44 32 2C26 -16 14 -22 0 -21S-26 -16 -32 2Z" fill="{k}"/>'
    elif h == 'hat': hi = f'<path d="M-31 2C-35 -26 35 -26 31 2L25 -11H-25Z" fill="{k}"/><path d="M-47 -14Q0 -4 47 -14C38 -24 27 -22 25 -26C22 -50 -22 -50 -25 -26C-27 -22 -38 -24 -47 -14Z" fill="{c["mantle"] or "#f3e2b8"}"/><path d="M-26 -25Q0 -18 26 -25" stroke="{c["trim"]}" stroke-width="6" fill="none"/>'
    elif h in ('short', 'kippah', 'long'):
        if h == 'long': lo = f'<path d="M-34 -8C-42 30 -36 48 -30 54H30C36 48 42 30 34 -8Z" fill="{k}"/>'
        hi = f'<path d="M-32 2C-38 -44 38 -44 32 2C28 -14 18 -21 0 -20S-28 -14 -32 2Z" fill="{k}"/>' + (f'<path d="M-20 -30C-16 -43 16 -43 20 -30C8 -35 -8 -35 -20 -30Z" fill="{c["trim"]}"/>' if h == 'kippah' else '')
    if back:       # the same head from behind
        full = f'<ellipse rx="32" ry="33" fill="{k}"/>'
        if h in ('scarf', 'wrap'): return lo, f'<path d="M-34 0C-38 -46 38 -46 34 0C40 34 38 52 30 60Q0 68 -30 60C-38 52 -40 34 -34 0Z" fill="{k}"/><path d="M-8 -30C-12 0 -12 30 -14 56M12 -28C16 4 14 30 16 56" stroke="{d}" stroke-width="3" opacity=".35" fill="none"/>' + (f'<path d="M-33 -12Q0 -4 33 -12" stroke="#a8443c" stroke-width="6" fill="none"/>' if h == 'wrap' else '')
        return lo, full + (hi if h in ('braids', 'cap', 'turban', 'hat', 'crown', 'kippah', 'bun') else hi)
    return lo, hi
def elbow(s, h, l1, l2, out):
    """Where the elbow goes: outwards and down; the hand is pulled in when it is out of reach."""
    dx, dy = h[0] - s[0], h[1] - s[1]; k = math.hypot(dx, dy) or 1; r = min(k, (l1 + l2) * .995); h = (s[0] + dx * r / k, s[1] + dy * r / k); a = (l1 * l1 - l2 * l2 + r * r) / (2 * r); q = math.sqrt(max(0, l1 * l1 - a * a)); ux, uy = dx / k, dy / k
    return max(((s[0] + ux * a - uy * q * j, s[1] + uy * a + ux * q * j) for j in (-1, 1)), key=lambda p: p[1] + p[0] * out), h
def folk(t, c, walk=None, near=None, far=None, look=.5, mood=1., sing=0., shut=None, back=0, low='', mid='', held='', heldfar='', lean=0., nod=0., both=0, gaze=0., drop=0.):
    """near, far: where the hands are; held, heldfar: things in them, drawn round the hand; mid: a thing in front of the body and behind the arms; both: the far arm is in front of the body too.
    low: '' stands or walks, 'sit' on a seat 60 high, 'floor' cross-legged, 'ride' on a back."""
    a = (walk or 0) * 2 * pi; mv = walk is not None; k = c['sh'] / 178; w0 = .55 + .45 * k; br = 1.1 * sin(t * 2.1 + c['n']); hip = {'': 0, 'sit': c['sh'] * .56 - 62 * w0, 'floor': c['sh'] * .56 - 20, 'ride': c['sh'] * .56 - 14}[low]
    bob = -4 * w0 * abs(cos(a)) if mv else 0; S = -c['sh'] + hip + drop + bob - br * .5; M = -c['hem']; sw, hw = c['sw'], c['hw']; robe, dark = c['robe'], hexmix(c['robe'], '#3a2418', .26); al = 45 * k + 5; lg = c['legs'] or c['skin']; W_ = 13 * w0
    lift = lambda p: max(0, cos(a + p)) * 12 * w0 if mv else 0; st = lambda p: 25 * w0 * sin(a + p) if mv else 0
    def foot(x, p, col): X, Y = x + st(p), -5 - lift(p); return line([(x, M - 16), (X, Y)], col, W_ * (1.5 if c['legs'] else 1)) + f'<path d="M{X-8*w0:.1f} {Y+5:.1f}C{X-11*w0:.1f} {Y-6*w0:.1f} {X+6*w0:.1f} {Y-9*w0:.1f} {X+17*w0:.1f} {Y+5:.1f}Z" fill="{c["shoe"]}"/>'
    def arm(side, h, thing):
        s = (side * (sw - 4), S + 15 * w0); h = h or ({'sit': (44 if side > 0 else 22, S + 56 * w0), 'floor': (side * 30, -32), 'ride': (side * 9 + 22, S + 42 * w0)}.get(low)) or (side * (sw + 9) - (st(0) * side * .8 if mv else 0), S + 15 * w0 + al * 1.93); e, h = elbow(s, h, al, al, side * (1.5 if both else .45)); f = (mix(e[0], h[0], .3), mix(e[1], h[1], .3)); sk = c['skin'] if side > 0 or both or back else hexmix(c['skin'], '#3a2416', .16); rb = robe if side > 0 or both or back else dark
        return line([f, h], sk, 12.5 * w0) + g(thing, *h) + f'<circle cx="{h[0]:.1f}" cy="{h[1]:.1f}" r="{8.6*w0:.1f}" fill="{sk}"/>' + line([s, e, f], dark, 26 * w0) + line([s, e, f], rb, 22 * w0) + f'<path d="M{C_(mix(e[0], h[0], .2), mix(e[1], h[1], .2))}L{C_(mix(e[0], h[0], .36), mix(e[1], h[1], .36))}" stroke="{c["trim"]}" stroke-width="{23*w0:.1f}"/>'
    q1, q2 = (.5 * st(0), .5 * st(pi)) if mv else (1.5 * sin(t * 1.3 + c['n']), 1.5 * sin(t * 1.3 + c['n'] + .6)); e1, e2 = max(q1, q2), min(q1, q2); y1 = S * .54
    if low: M = {'sit': -56 * w0, 'floor': -12, 'ride': 6}[low]; y1 = mix(S, M, .5); e1 = e2 = 0; hw = {'sit': sw + 6, 'floor': sw + 12, 'ride': sw + 8}[low]
    body = f'<path d="M{C_(-sw, S+11)}C{C_(-sw, S-3, -11, S-6, 0, S-6)}S{C_(sw, S-3, sw, S+11)}C{C_(sw+3, S*.62+M*.3, hw-4, M-26, hw+e1, M)}Q{C_((e1+e2)/2, M+9, -hw+e2, M)}C{C_(-hw+4, M-26, -sw-3, S*.62+M*.3, -sw, S+11)}Z" fill="{robe}"/>'
    body += f'<path d="M{C_(-sw, S+11)}C{C_(-sw, S-3, -11, S-6, -4, S-6)}C{C_(-sw*.5, S*.5, -hw*.5, M-20, -hw*.42+e2, M+4)}L{C_(-hw+e2, M)}C{C_(-hw+4, M-26, -sw-3, S*.62+M*.3, -sw, S+11)}Z" fill="{dark}" opacity=".38"/>'
    if not low: body += f'<path d="M{C_(5, y1+8)}Q{C_(9, M*.6+y1*.4, 11+e1*.6, M-1)}M{C_(17, y1+8)}Q{C_(23, M*.6+y1*.4, 26+e1*.8, M-2)}" stroke="{dark}" stroke-width="3" fill="none" opacity=".45" {OUT}/><path d="M{C_(-hw+e2+2, M-4)}Q{C_((e1+e2)/2, M+5, hw+e1-2, M-4)}" stroke="{c["trim"]}" stroke-width="{6*w0:.1f}" fill="none"/>'
    if c['belt'] and not c['legs']: body += f'<path d="M{C_(-sw-3.5, y1)}Q{C_(0, y1+8, sw+4.5, y1)}" stroke="{c["belt"]}" stroke-width="{8*w0:.1f}" fill="none" {OUT}/>' + (f'<path d="M{C_(8, y1+5)}q3 16 0 30M{C_(14, y1+5)}q5 13 4 25" stroke="{c["belt"]}" stroke-width="5" fill="none" {OUT}/>' if not low and not back else '')
    body += f'<path d="M-10 {S-5:.1f}Q0 {S+10:.1f} 10 {S-5:.1f}" stroke="{c["trim"]}" stroke-width="5" fill="none"/>' if not back else ''
    if c['mantle'] and c['hair'] != 'hat': m = c['mantle']; body += f'<path d="M{C_(-sw-3, S+9)}C{C_(-sw, S-9, -8, S-9, 2, S-5)}C{C_(-4, S*.75, -8, y1, -14, M*.4+y1*.6)}Q{C_(-sw-8, M*.5+y1*.5, -hw-1, M*.62+y1*.38)}C{C_(-sw-8, S*.7, -sw-6, S*.9, -sw-3, S+9)}Z" fill="{m}"/><path d="M{C_(-14, M*.4+y1*.6)}Q{C_(-sw-8, M*.5+y1*.5, -hw-1, M*.62+y1*.38)}" stroke="{c["trim"]}" stroke-width="5" fill="none"/>' if not back else f'<path d="M{C_(-sw-4, S+8)}C{C_(-sw, S-9, sw, S-9, sw+4, S+8)}C{C_(sw+6, S*.7, hw, y1, hw+e1*.5, M*.4+y1*.6)}Q{C_(0, M*.6+y1*.4, -hw+e2*.5, M*.4+y1*.6)}C{C_(-hw, y1, -sw-6, S*.7, -sw-4, S+8)}Z" fill="{m}"/><path d="M{C_(-10, S+10)}Q{C_(-14, y1, -14, M*.45+y1*.55)}M{C_(12, S+10)}Q{C_(16, y1, 16, M*.45+y1*.55)}" stroke="{hexmix(m, K, .3)}" stroke-width="3" fill="none" opacity=".5"/>'
    if low == 'sit': legs = f'<path d="M{C_(20, M+4)}L{C_(56*w0, M+2)}L{C_(58*w0, -6)}" stroke="{lg}" stroke-width="{W_*1.2:.1f}" fill="none" {OUT}/><path d="M{52*w0:.1f} 0C{50*w0:.1f} {-12*w0:.1f} {66*w0:.1f} {-14*w0:.1f} {76*w0:.1f} 0Z" fill="{c["shoe"]}"/>'; lap = f'<path d="M{C_(-sw-7, M-26)}C{C_(-sw-14, M+16, -10, M+20, 20, M+18)}L{C_(38*w0, M+18, 36*w0, -16*w0, 74*w0, -16*w0)}C{C_(78*w0, M, 72*w0, M-24, 44*w0, M-28)}Z" fill="{robe}"/><path d="M{C_(36*w0, -18*w0, 74*w0, -18*w0)}" stroke="{c["trim"]}" stroke-width="6"/><path d="M{C_(-4, M-14)}Q{C_(30, M-20, 52*w0, M-6)}" stroke="{dark}" stroke-width="3" fill="none" opacity=".5" {OUT}/>'
    elif low == 'floor': legs = ''; lap = f'<path d="M{-hw-14} 0C{-hw-20} -26 -20 -34 0 -34S{hw+20} -26 {hw+14} 0Z" fill="{lg if c["legs"] else robe}"/><path d="M{-hw*.6:.0f} -5Q0 -22 {hw*.7:.0f} -6" stroke="{hexmix(lg, K, .3) if c["legs"] else dark}" stroke-width="4" fill="none" opacity=".6" {OUT}/><path d="M{hw*.3:.0f} 0q4 -12 22 -8q8 4 6 8Z" fill="{c["shoe"]}"/>'
    elif low == 'ride': lap = ''; legs = '' if back else line([(6, -2), (15, 24), (13, 40)], lg, W_ * 1.1) + f'<path d="M6 46q-2 -12 8 -12q12 2 18 12Z" fill="{c["shoe"]}"/>'
    else: legs = foot(-10 * w0, pi, hexmix(lg, '#3a2416', .2)) + foot(10 * w0, 0, lg); lap = ''
    lo, hi = hairdo(t, c, back, (3 * sin(2 * a) if mv else 1.2 * sin(t * 1.7 + c['n']))); hy = S - 37 * c['hs']; head = g(lo + ('' if back else visage(t, c, look, mood, sing, shut, gaze)) + hi, 2 * look, hy, c['hs'], rot=nod + (1.5 * sin(2 * a) if mv else 1.2 * sin(t * 1.4 + c['n'])))
    neck = f'<path d="M-9 {S+2:.1f}V{S-14:.1f}H9V{S+2:.1f}Q0 {S+8:.1f} -9 {S+2:.1f}Z" fill="{hexmix(c["skin"], "#6b2f14", .2)}"/>'; f_ = arm(-1, far, heldfar); n_ = arm(1, near, held)
    if back: return f'<g transform="rotate({lean:.1f})">{f_ if far else ""}{n_ if near else ""}{legs}{body}{"" if far else f_}{"" if near else n_}{neck}{head}</g>'
    return f'<g transform="rotate({lean:.1f})">{"" if both else f_}{legs}{body}{lap}{neck}{head}{mid}{f_ if both else ""}{n_}</g>'

# ---- the donkey, facing right, back about 150 high
GREY_, GREYD, PALE = '#a5988c', '#7d7067', '#f1e8dc'
def donkey(t, walk=None, down=0., chew=0., ears=0., pack=1, shut=None, bray=0.):
    """down lowers the head to the ground; ears 1 turns them back; chew moves the jaw."""
    a = (walk or 0) * 2 * pi; mv = walk is not None; bob = 2.5 * abs(sin(a)) if mv else 1.2 * sin(t * 2)
    def leg_(x, p, c, hind=0):
        s, l = (20 * sin(a + p), max(0, cos(a + p)) * 12) if mv else (0, 0); kx = x + s * .45 + (5 if not hind else -7); return line([(x, -96), (kx, -50 - l * .6), (x + s, -10 - l)], c, 19) + line([(kx, -50 - l * .6), (x + s, -9 - l)], c, 15) + f'<path d="M{x+s-9:.1f} {-l:.1f}l3 -13h13l5 13Z" fill="#4a3f3a"/>'
    r = mix(0, 74, down) + (2 * sin(2 * a) if mv else 1.5 * sin(t * 1.6)); hx, hy = 78 + 66 * cos(math.radians(-62 + r)), -128 + 66 * sin(math.radians(-62 + r)); hr = mix(14, 58, down) - 26 * bray + 2 * sin(t * 1.6)
    blink = ((t + 1.1) % 4.1) < .14 if shut is None else shut; j = 6 * chew * (.5 + .5 * sin(t * 11)) + 15 * bray; ea = 7 * sin(t * 2.3) * ((t % 4) < 1.1) + 46 * ears
    ear = lambda x, r, c, i: g(f'<path d="M-10 4C-19 -30 -12 -62 2 -78C15 -58 18 -26 9 4Z" fill="{c}"/>' + (f'<path d="M-5 -2C-10 -28 -5 -50 2 -62C9 -46 10 -24 5 -2Z" fill="#e6b8a6"/>' if i else ''), x, -24, rot=r)
    head = ear(6, 20 - ea * .6, GREYD, 0) + (f'<path d="M22 14L70 {14+j:.1f}Q80 {20+j:.1f} 66 {26+j:.1f}C48 {28+j:.1f} 30 28 18 24Z" fill="{PALE}"/><path d="M34 14L72 {15+j:.1f}L70 12Z" fill="#7c3b4d"/>' if j > 1 else '') + f'<path d="M-26 6C-32 -20 -12 -36 10 -34C32 -32 52 -20 74 -12C90 -6 92 14 78 19C58 24 40 20 22 26C2 32 -20 28 -26 6Z" fill="{GREY_}"/><path d="M58 -17C70 -12 92 -8 88 10C84 22 66 20 54 21C48 8 50 -6 58 -17Z" fill="{PALE}"/><circle cx="80" cy="0" r="3.6" fill="#5a4a44"/>' + (f'<path d="M62 14q10 3 19 -2" stroke="#8a7a70" stroke-width="3" fill="none" {OUT}/>' if j <= 1 else '') + f'<ellipse cx="22" cy="-12" rx="13" ry="12" fill="{PALE}"/>' + (f'<path d="M14 -11q8 6 16 0" stroke="{K}" stroke-width="4" fill="none" {OUT}/>' if blink else f'<circle cx="24" cy="-12" r="7" fill="{K}"/><circle cx="26.5" cy="-14.5" r="2.5" fill="#fff"/>') + ear(-8, -8 - ea, GREY_, 1) + f'<path d="M-6 -36C2 -46 16 -44 20 -34C12 -30 2 -30 -6 -36Z" fill="#5e534c"/><path d="M40 -26L46 20M-14 20Q14 8 44 2" stroke="#b5432f" stroke-width="5" fill="none"/>'
    neck = f'<path d="M50 -146C70 -156 {hx-26:.1f} {hy-6:.1f} {hx-16:.1f} {hy-14:.1f}L{hx+10:.1f} {hy+16:.1f}C{hx-4:.1f} {hy+40:.1f} 104 -96 84 -84C64 -80 44 -110 50 -146Z" fill="{GREY_}"/><path d="M54 -148C70 -160 {hx-32:.1f} {hy-4:.1f} {hx-18:.1f} {hy-20:.1f}" stroke="#5e534c" stroke-width="11" fill="none" {OUT}/>'
    tail = f'<path d="M-92 -136C-112 {-120+4*sin(t*3):.0f} -108 -90 {-104+7*sin(t*2.4):.0f} -74" stroke="{GREYD}" stroke-width="7" fill="none" {OUT}/><ellipse cx="{-104+7*sin(t*2.4):.1f}" cy="-66" rx="7" ry="13" fill="#5e534c"/>'
    body = f'<path d="M-96 -118C-98 -152 -62 -154 -30 -148C0 -143 34 -146 60 -152C92 -156 98 -116 90 -94C80 -72 40 -74 0 -70C-40 -66 -92 -78 -96 -118Z" fill="{GREY_}"/><path d="M-70 -80C-30 -92 36 -92 74 -84C50 -72 20 -72 0 -70C-28 -67 -52 -70 -70 -80Z" fill="{PALE}"/>'
    load = f'<path d="M-44 -151Q0 -140 34 -150L42 -100Q0 -90 -50 -100Z" fill="#c8483f"/><path d="M-46 -138Q0 -126 36 -137M-48 -116Q0 -105 40 -116" stroke="#f4c95d" stroke-width="5" fill="none"/><path d="M-50 -100l-2 8M-34 -97l-1 8M-18 -95v8M-2 -94v8M14 -95v8M30 -97l1 8" stroke="#f4c95d" stroke-width="3"/>' if pack else ''
    return tail + leg_(-66, pi, GREYD, 1) + leg_(66, pi * 1.5, GREYD) + g(neck + body + load + g(head, hx, hy, rot=hr), 0, -bob) + leg_(-78, pi / 2, GREY_, 1) + leg_(54, 0, GREY_)
def basket(fruit=1): return (''.join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>' for x, y, c in ((-17, -34, '#c8483f'), (0, -39, '#f2b632'), (17, -34, '#7a3f8a'), (-8, -30, '#6fae4a'), (9, -30, '#c8483f'))) if fruit else '') + '<path d="M-30 -30H30L22 4H-22Z" fill="#c58f4c"/><path d="M-28 -21H28M-26 -11H26M-23 -1H23M-15 -30l3 34M0 -30v34M15 -30l-3 34" stroke="#94652c" stroke-width="3"/><path d="M-32 -30H32" stroke="#94652c" stroke-width="7" stroke-linecap="round"/>'
def lulav(s=1., t=0., bite=0.): return g('<path d="M0 26V-20" stroke="#8a9a3f" stroke-width="7" stroke-linecap="round"/>' + ''.join(f'<path d="M0 {y}C{k*8} {y-24} {k*12} {y-44} {k*w} {y-62*(1-bite)+4*sin(t*2+k)*0:.1f}" stroke="{c}" stroke-width="6" fill="none" {OUT}/>' for k, w, y, c in ((-1, 22, -8, '#6fae4a'), (1, 22, -8, '#6fae4a'), (-1, 12, -18, '#8cc152'), (1, 12, -18, '#8cc152'), (0, 0, -20, '#a5cf5f'))), s=s, rot=3 * sin(t * 1.9))
def elephant(t, walk=None, push=0., look=0.):
    """Facing right, 150 high at the shoulder; push stretches the trunk forward."""
    c, d = '#a9b1bd', '#838c9a'; a = (walk or 0) * 2 * pi; mv = walk is not None
    leg_ = lambda x, p, q: line([(x, -70), (x + (13 * sin(a + p) if mv else 0), -16 - (max(0, cos(a + p)) * 9 if mv else 0))], q, 33) + f'<path d="M{x+(13*sin(a+p) if mv else 0)-14:.0f} {-3-(max(0, cos(a+p))*9 if mv else 0):.0f}h28" stroke="#e9e4d8" stroke-width="6" stroke-dasharray="6 5"/>'
    tr = f'<path d="M116 -92C136 {-70-26*push:.0f} {130+34*push:.0f} {-36-44*push:.0f} {126+60*push+3*sin(t*2):.0f} {-14-74*push:.0f}" stroke="{c}" stroke-width="21" fill="none" {OUT}/>'; blink = (t % 3.9) < .14
    return f'<path d="M-92 -112Q-112 -90 -106 -62" stroke="{d}" stroke-width="6" fill="none" {OUT}/>' + leg_(-44, pi, d) + leg_(50, pi * 1.5, d) + f'<path d="M-96 -92C-102 -150 -40 -160 0 -154C40 -160 74 -150 78 -106C76 -60 40 -46 0 -44S-90 -50 -96 -92Z" fill="{c}"/>' + leg_(-64, pi / 2, c) + leg_(30, 0, c) + tr + f'<circle cx="92" cy="-116" r="39" fill="{c}"/><path d="M112 -86q18 8 26 -4" stroke="#fffaf0" stroke-width="9" fill="none" {OUT}/><path d="M82 -148C50 -164 34 -132 42 -104C48 -82 70 -78 80 -94C86 -112 90 -134 82 -148Z" fill="{d}" transform="rotate({4*sin(t*2.6):.1f} 80 -120)"/>' + (f'<path d="M100 -124h12" stroke="{K}" stroke-width="4" {OUT}/>' if blink else f'<circle cx="106" cy="{-124+look:.0f}" r="5.5" fill="{K}"/><circle cx="108" cy="{-126+look:.0f}" r="2" fill="#fff"/>')
def dove(t, flap=1.):
    """Flying to the right, about 130 long."""
    k = sin(t * 8) if flap else .1; w = lambda c: f'<path d="M-6 -6C-18 {-34*k-10:.0f} -34 {-66*k-8:.0f} -54 {-72*k:.0f}C-38 {-40*k:.0f} -10 {-20*k+8:.0f} 26 -2Z" fill="{c}"/>'
    return g(w('#dfe6ec'), 10, -2) + '<path d="M-40 4L-74 -8L-70 6L-76 16Z" fill="#eef2f5"/><path d="M-46 4C-28 -16 14 -18 34 -12C44 -24 62 -20 62 -8C62 2 50 6 42 8C22 24 -24 20 -46 4Z" fill="#fff"/><path d="M60 -10l13 5l-12 3Z" fill="#f0a03c"/><circle cx="53" cy="-11" r="3" fill="#2e1d10"/>' + w('#ffffff')
def perched(t, s=1): h = 8 * (sin(t * 1.3) > .6); return f'<path d="M-26 -14L-54 -2L-28 -4Z" fill="#dfe6ec"/><path d="M-32 -16C-20 -34 0 -40 12 -44C12 -58 32 -62 36 -48C38 -30 22 -6 -4 -5C-18 -5 -28 -8 -32 -16Z" fill="#fff"/><path d="M-26 -16C-12 -30 4 -28 10 -22C0 -8 -16 -8 -26 -16Z" fill="#dfe6ec"/><path d="M35 {-50+h*.3:.1f}l11 4l-10 3Z" fill="#f0a03c"/><circle cx="27" cy="-50" r="3" fill="#2e1d10"/><path d="M-4 -5v6M4 -6v7" stroke="#e8785a" stroke-width="3"/>'

# ---- the four instruments. on 0..1: how strongly it sounds now
def strings(p, q, n, t, on, c='#8a5a2e', w=2):
    """n strings from the line p to the line q, trembling when they sound."""
    o = ''
    for i in range(n):
        u = i / (n - 1); a, b = pt(p[0], p[1], u), pt(q[0], q[1], u); k = 5 * on * sin(t * 47 + i * 2); o += f'<path d="M{C_(*a)}Q{C_((a[0]+b[0])/2+k, (a[1]+b[1])/2, *b)}"/>'
    return f'<g stroke="{c}" stroke-width="{w}" fill="none">{o}</g>'
def harp(t, on=0.):
    """The nevel: large, 0,0 is the foot of its sounding box, about 190 tall."""
    return f'<path d="M-8 0C-34 -8 -46 -50 -40 -104C-38 -130 -30 -152 -22 -164L-6 -158C-20 -110 -16 -50 14 -16Z" fill="#b9743a"/><path d="M-26 -22C-34 -50 -32 -100 -20 -140" stroke="#e2a868" stroke-width="5" fill="none" {OUT}/>' + strings(((-6, -168), (80, -184)), ((-13, -132), (24, -12)), 9, t, on) + f'<path d="M-24 -156C0 -190 44 -166 82 -188" stroke="#8a4f22" stroke-width="13" fill="none" {OUT}/><path d="M82 -188C98 -196 106 -178 92 -172" stroke="{GOLD}" stroke-width="8" fill="none" {OUT}/><path d="M-4 -4Q18 -10 34 -18" stroke="#8a4f22" stroke-width="13" {OUT}/>' + ''.join(f'<circle cx="{-10+i*13}" cy="{-171-(i%2)*2+(3 if 1<i<5 else 0)}" r="3.4" fill="{GOLD}"/>' for i in range(7))
def lyre(t, on=0.):
    """The kinor of that time: a small hand lyre, 0,0 is its middle, about 100 tall."""
    return f'<path d="M-27 18C-50 -12 -40 -40 -47 -54" stroke="#8a4f22" stroke-width="9" fill="none" {OUT}/><path d="M27 18C50 -12 40 -40 47 -54" stroke="#8a4f22" stroke-width="9" fill="none" {OUT}/><path d="M-54 -52H54" stroke="#a5652f" stroke-width="9" {OUT}/><path d="M-34 14C-40 44 -20 54 0 54S40 44 34 14C16 22 -16 22 -34 14Z" fill="#c98343"/><path d="M-26 28C-24 42 -12 46 0 46" stroke="#eab678" stroke-width="4" fill="none" {OUT}/><circle cy="34" r="6" fill="#7a4520"/>' + strings(((-22, -52), (22, -52)), ((-14, 24), (14, 24)), 6, t, on) + f'<path d="M-16 25H16" stroke="#7a4520" stroke-width="5" {OUT}/><circle cx="-55" cy="-52" r="6" fill="{GOLD}"/><circle cx="55" cy="-52" r="6" fill="{GOLD}"/>'
CYM = f'<ellipse rx="11" ry="30" fill="{GOLDD}"/><ellipse cx="-3" rx="11" ry="30" fill="{GOLD}"/><ellipse cx="-4" rx="4.5" ry="12" fill="#ffe08a"/><path d="M-6 -20Q-10 0 -6 20" stroke="#fff3c4" stroke-width="2.5" fill="none"/>'
TRUMPET = '<path d="M0 -4.5L150 -7C164 -9 174 -14 182 -21V21C174 14 164 9 150 7L0 4.5Z" fill="#dbe2ea"/><path d="M0 0L150 1C164 3 174 10 182 21C174 14 164 9 150 7L0 4.5Z" fill="#9fabb9"/><ellipse cx="182" rx="5.5" ry="21" fill="#b9c3cf"/><ellipse cx="183" rx="3" ry="15" fill="#6f7c8c"/><path d="M44 -7V7M104 -8V8" stroke="#8d99a8" stroke-width="5"/><path d="M12 -2.5L146 -4" stroke="#fff" stroke-width="2.6"/><path d="M-3 -6V6" stroke="#8d99a8" stroke-width="6" stroke-linecap="round"/>'
def player(t, tool, on=0., c=None, sing=0., look=None, sway=0.):
    """A Levite who plays; 0,0 between the feet. The hands really touch the instrument, and move when it sounds."""
    q = sin(t * 13) * on
    if tool == 'harp': c = c or LEV[0]; return folk(t, c, near=(66 + 9 * q, -116 + 7 * q), far=(33 - 8 * q, -96 + 8 * q), look=.55, both=1, sing=sing, shut=1 if on > .5 else None, lean=-3 + sway, nod=5 * on, mid=g(harp(t, on), 36, -20, 1.12, rot=4))
    if tool == 'lyre': c = c or LEV[1]; return folk(t, c, near=(26 + 12 * q, -98 + 5 * q), far=(-20, -76), look=-.35, both=1, sing=sing, shut=1 if on > .5 else None, lean=2 + sway, nod=-6 * on, mid=g(lyre(t, on), 12, -98, 1.08, rot=12))
    if tool == 'cymbals':
        c = c or LEV[3]; w = mix(46, 7, on); y = -118 - 26 * (1 - on) * .3; return folk(t, c, near=(8 + w, y), far=(8 - w, y), look=.15, both=1, sing=sing, lean=sway, nod=4 * sin(t * 6) * on, held=g(CYM, -9, -4, 1, -1, rot=8), heldfar=g(CYM, 9, -4, 1, 1, rot=-8))
    c = c or PRIEST[0]; r = -14 - 8 * on; m = (19, -c['sh'] - 23); u = lambda d: (m[0] + d * cos(math.radians(r)), m[1] + d * sin(math.radians(r)) + 4)
    return folk(t, c, near=u(70), far=u(38), look=1., both=1, sing=0, lean=-3 + sway, nod=-6 - 4 * on, mid=g(TRUMPET, *m, 1.02, rot=r))
def tune(t, tool):
    """How strongly the instrument sounds at t, from the notes of the film's tune."""
    return max([0.] + [math.exp(-4.5 * (t - AT['song'] - s)) * cl((t - AT['song'] - s) / .04) for s, n, *_ in TUNE if n == tool and t >= AT['song'] + s])
NOTE = lambda c: f'<ellipse cx="-9" cy="16" rx="12" ry="9" fill="{c}" transform="rotate(-18 -9 16)"/><path d="M2 13V-30C8 -20 22 -20 20 -4" stroke="{c}" stroke-width="5.5" fill="none" {OUT}/>'
def notes(t, x, y, w=300, h=240, n=7, o=1.):
    """Notes that rise from x,y."""
    b = ''
    for i in range(n): p = (t * .34 + i / n) % 1; b += g(NOTE(('#c8483f', '#2f86b5', '#7a3f8a', '#3f8f4b', '#c98f22')[i % 5]), x + (((i * .618) % 1) - .5) * w + 18 * sin(t * 2 + i * 2), y - h * p, .8 + .3 * (i % 3) * .5, o=o * sin(pi * p) ** .6, rot=12 * sin(t * 2.4 + i))
    return b if o > .02 else ''

# ---- buildings
def ashlar(x, y, w, h, c=LIME, d=LIMED, j=JOINT, m=None):
    """One dressed stone with a drafted margin, as in Herod's walls."""
    m = m or min(w, h) * .11; return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{d}" stroke="{j}" stroke-width="{max(1.2, h*.03):.1f}"/><path d="M{C_(x+m, y+m)}H{x+w-m:.1f}V{y+h-m:.1f}H{x+m:.1f}Z" fill="{c}"/>'
def courses(x, y, w, rows_, avg, seed=0, c=LIME, d=LIMED, j=JOINT):
    """A wall of such stones from the top y down; rows_ holds the heights."""
    o = f'<clipPath id="w{seed}"><rect x="{x}" y="{y}" width="{w}" height="{sum(rows_)}"/></clipPath><g clip-path="url(#w{seed})">'
    for r, h in enumerate(rows_):
        X = x - avg * ((r * .43 + seed * .17) % 1); i = 0
        while X < x + w: q = avg * (.72 + .56 * ((sin(r * 7.3 + i * 3.1 + seed) * 43.7) % 1)); u = (r * 5 + i * 3 + seed) % 4 * .2; o += ashlar(X, y, q, h, hexmix(c, d, u), hexmix(d, j, u * .3), j); X += q; i += 1
        y += h
    return o + '</g>'
STEPS = ''.join(f'<path d="M{-270-i*13} {-45+i*9}H{270+i*13}V{-36+i*9}H{-270-i*13}Z" fill="{hexmix("#f3ead2", "#d9c9a0", i*.16)}" stroke="#c4b184" stroke-width="1.5"/>' for i in range(5))
def bayit(x=0, y=0, s=1., o=1., white=WHITE, gold=GOLD, plain=0):
    """The front of the Second Temple as Herod's builders may have left it, 540 wide and 500 tall. plain: the modest building before him."""
    gd, sh = hexmix(gold, '#7a4a10', .32), hexmix(white, '#b89f62', .34); ln = f'stroke="{gd}" stroke-width="2.5"'
    if plain: return g(STEPS + f'<path d="M-150 -45V-270H150V-45Z" fill="{sh}"/><path d="M-120 -45V-270H150V-45Z" fill="{white}"/><path d="M-160 -270H160V-292H-160Z" fill="{hexmix(white, gold, .35)}" {ln}/><path d="M-104 -45V-226h26V-45ZM78 -45V-226h26V-45Z" fill="#fffdf6" stroke="{sh}" stroke-width="3"/><path d="M-110 -226h38v-13h-38ZM72 -226h38v-13h-38Z" fill="{gold}"/><path d="M-40 -45V-190H40V-45Z" fill="#8a5a34"/><path d="M-48 -45V-198H48V-45H38V-188H-38V-45Z" fill="{gold}"/><path d="M0 -188V-45" stroke="{gd}" stroke-width="3"/>', x, y, s, o=o)
    b = f'<path d="M226 -430L262 -414V-45H226Z" fill="{sh}"/><path d="M-226 -45V-430H226V-45Z" fill="{white}"/><path d="M-226 -45V-430H-186V-45Z" fill="{sh}" opacity=".45"/>'
    b += f'<path d="M226 -370L262 -356M226 -120L262 -112" stroke="{gd}" stroke-width="3" opacity=".6"/>' + ''.join(f'<path d="M-226 {y_}H226" stroke="{sh}" stroke-width="2" opacity=".7"/>' for y_ in range(-330, -60, 38))
    b += '<path d="' + ''.join(f'M{X-15} -448V-464H{X-9}V-480H{X-3}V-494H{X+3}V-480H{X+9}V-464H{X+15}V-448Z' for X in range(-216, 217, 48)) + f'" fill="{gold}" {ln}/>'
    b += f'<path d="M232 -450L268 -433V-412L232 -426Z" fill="{gd}"/><path d="M-236 -426V-450H232V-426Z" fill="{gold}" {ln}/><path d="M-226 -372H226V-360H-226Z" fill="{gold}"/>' + ''.join(f'<circle cx="{X}" cy="-398" r="9" fill="none" stroke="{gold}" stroke-width="5"/><circle cx="{X}" cy="-398" r="2.6" fill="{gd}"/>' for X in range(-198, 199, 36))
    for X in (-188, -112, 112, 188): b += f'<path d="M{X-19} -62V-326H{X+19}V-62Z" fill="#fffdf6" stroke="{sh}" stroke-width="3"/><path d="M{X-9} -66V-322M{X} -66V-322M{X+9} -66V-322" stroke="{sh}" stroke-width="2.4" opacity=".8"/><path d="M{X-24} -45V-60H{X+24}V-45Z" fill="{gold}" {ln}/><path d="M{X-19} -324C{X-20} -340 {X-30} -344 {X-29} -358H{X+29}C{X+30} -344 {X+20} -340 {X+19} -324Z" fill="{gold}" {ln}/><path d="M{X-12} -328Q{X-10} -344 {X-20} -352M{X} -328V-352M{X+12} -328Q{X+10} -344 {X+20} -352" stroke="{gd}" stroke-width="2.4" fill="none"/>'
    b += f'<path d="M-68 -45V-292H68V-45Z" fill="{gold}" {ln}/><path d="M-54 -45V-278H54V-45Z" fill="#5b3f8c"/><path d="M-54 -45V-278H-34V-45ZM-14 -45V-278H4V-45ZM26 -45V-278H42V-45Z" fill="#7a3f7f"/><path d="M-54 -236H54M-54 -150H54M-54 -70H54" stroke="#3d6fae" stroke-width="9"/><path d="M-54 -226H54M-54 -140H54M-54 -60H54" stroke="#c8483f" stroke-width="4"/>' + ''.join(f'<circle cx="{X}" cy="{Y}" r="3.6" fill="#ffe08a"/>' for Y in (-258, -200, -174, -108) for X in (-36, -12, 12, 36))
    vine = f'<path d="M-66 -304C-40 -330 -20 -296 0 -318C20 -296 40 -330 66 -304" stroke="{gd}" stroke-width="4.5" fill="none" {OUT}/>' + ''.join(f'<circle cx="{X+a_}" cy="{Y+b_}" r="3.4" fill="{gold}" stroke="{gd}" stroke-width="1"/>' for X, Y in ((-42, -306), (0, -304), (42, -306)) for a_, b_ in ((-4, 0), (4, 0), (0, 6)))
    return g(STEPS + b + vine, x, y, s, o=o)
def rishon(x=0, y=0, s=1., o=1., k=1.):
    """The First Temple as the Bible describes it: a long house, side rooms, and two pillars in front. k of it is standing."""
    w, w2, tr = '#f4e6c3', '#d9c391', '#b3945a'
    b = f'<path d="M-40 0V-190L330 -168V0Z" fill="{w2}"/><path d="M20 0V-84L350 -74V0Z" fill="{w}" stroke="{tr}" stroke-width="3"/><path d="M20 -56L350 -50M20 -28L350 -25" stroke="{tr}" stroke-width="3"/>' + ''.join(f'<path d="M{X} {-140+(X-60)*.06:.0f}h16v24h-16Z" fill="#7a5a34"/><path d="M{X+10} -46h9v12h-9ZM{X+10} -20h9v12h-9ZM{X+10} -73h9v12h-9Z" fill="#8a6a3c"/>' for X in range(50, 330, 46))
    b += f'<path d="M-46 -190L336 -168V-182L-46 -206Z" fill="{tr}"/><path d="M-190 0V-206H-40V0Z" fill="{w}" stroke="{tr}" stroke-width="3"/><path d="M-200 -206H-30V-222H-200Z" fill="{GOLD}" stroke="{GOLDD}" stroke-width="3"/><path d="M-146 0V-150H-84V0Z" fill="#8a4f22"/><path d="M-152 0V-156H-78V0H-88V-146H-142V0Z" fill="{GOLD}"/><path d="M-115 -146V0" stroke="{GOLDD}" stroke-width="3"/><path d="M-130 -96c-8 -12 0 -22 6 -14c6 -8 14 2 6 14ZM-104 -96c-8 -12 0 -22 6 -14c6 -8 14 2 6 14Z" fill="{GOLD}"/>'
    for X in (-206, -24): b += f'<path d="M{X-13} 10V-128H{X+13}V10Z" fill="#c98343"/><path d="M{X+3} 10V-128H{X+13}V10Z" fill="#9a5b28"/><path d="M{X-20} 16V4H{X+20}V16Z" fill="#9a5b28"/><path d="M{X-13} -126C{X-32} -140 {X-20} -166 {X} -166S{X+32} -140 {X+13} -126Z" fill="#e0a052"/><path d="M{X-20} -140H{X+20}M{X-16} -150H{X+16}" stroke="#9a5b28" stroke-width="4" stroke-dasharray="4 5"/>'
    if k < 1: b = f'<clipPath id="rs"><rect x="-260" y="{-232*k:.1f}" width="640" height="{232*k+30:.1f}"/></clipPath><g clip-path="url(#rs)">{b}</g>'
    return g(b, x, y, s, o=o)
def stoa(x, y, n, s=1., gap=44, roof='#c8784f'):
    """A row of columns under a roof."""
    w = n * gap; return g(f'<path d="M0 -112H{w}V0H0Z" fill="#b79f6c"/>' + '<path d="' + ''.join(f'M{i*gap+gap/2-7:.0f} 0V-96h14V0Z' for i in range(n)) + '" fill="#fbf4e2"/><path d="' + ''.join(f'M{i*gap+gap/2-11:.0f} -96h22v-9h-22Z' for i in range(n)) + '" fill="#eadcb8"/>' + f'<path d="M-6 -105H{w+6}V-119H-6Z" fill="#f3e8cb"/><path d="M-12 -119H{w+12}L{w-2} -138H2Z" fill="{roof}"/><path d="M-4 4H{w+4}V-4H-4Z" fill="#eadcb8"/>', x, y, s)
def mount(x, y, w, h, s=.4, temple=1., n=7):
    """The great platform with its walls; y is its top. Without the Temple: temple=0."""
    m = min(6, int(w * .27 / 24.2)); b = stoa(x + 14, y, int((w - 28) / 22), .5) + (bayit(x + w * .52, y + 2, s, temple) if temple > .01 else '') + stoa(x + 6, y + 14, m, .55) + stoa(x + w - 6 - m * 24.2, y + 14, m, .55)
    b += courses(x, y + 10, w, [h / n] * n, h / n * 3.1, int(x) % 50) + f'<path d="M{x-8} {y+4}H{x+w+8}V{y+16}H{x-8}Z" fill="#f7ecd0" stroke="{JOINT}" stroke-width="2"/>' + '<path d="' + ''.join(f'M{x+20+i*46:.0f} {y+16}v{h*.36:.0f}h13v{-h*.36:.0f}Z' for i in range(int((w - 20) / 46))) + '" fill="#f5e9ca" opacity=".75"/>'
    return b
def home(x, y, w=120, h=90, c='#e3cb97', s=1., door=.3, up=0):
    d = hexmix(c, '#6b4a2a', .3); return g(f'<path d="M0 0V{-h}H{w}V0Z" fill="{c}"/><path d="M{w*.72:.0f} 0V{-h}H{w}V0Z" fill="{d}" opacity=".45"/><path d="M-5 {-h}H{w+5}V{-h-11}H-5Z" fill="{hexmix(c, "#ffffff", .3)}"/><path d="M{w*door:.0f} 0V-46q12 -14 26 0V0Z" fill="#7a4f2c"/><path d="M{w*.62:.0f} {-h*.72:.0f}h17v20h-17ZM{w*.1:.0f} {-h*.76:.0f}h15v18h-15Z" fill="#7a5a3a"/><path d="M8 {-h*.4:.0f}h20M{w*.5:.0f} -20h22M{w*.4:.0f} {-h*.86:.0f}h24" stroke="{d}" stroke-width="3" opacity=".6"/>' + (f'<path d="M{w*.2:.0f} {-h-11}v{-up}h{w*.55:.0f}v{up}Z" fill="{hexmix(c, "#ffffff", .15)}"/><path d="M{w*.42:.0f} {-h-14-up*.3:.0f}h14v{-up*.42:.0f}h-14Z" fill="#7a5a3a"/>' if up else ''), x, y, s)
olive = lambda x, y, s=1., c='#8fa06a': g(f'<path d="M-9 0C-4 -34 -20 -50 -30 -66M7 0C6 -34 14 -50 30 -70M0 0V-60" stroke="#7a6248" stroke-width="12" fill="none" {OUT}/><circle cx="-34" cy="-84" r="34" fill="{c}"/><circle cx="34" cy="-86" r="36" fill="{hexmix(c, "#5a7046", .25)}"/><circle cy="-108" r="40" fill="{hexmix(c, "#ffffff", .1)}"/>' + ''.join(f'<path d="M{a_} {b_}l12 -7" stroke="#dfe6c0" stroke-width="4" {OUT} opacity=".6"/>' for a_, b_ in ((-46, -84), (-16, -116), (18, -104), (32, -80), (-26, -72), (6, -128))), x, y, s)
cyp = lambda x, y, s=1., c='#4f7a4f': g(f'<path d="M-4 0V-20H4V0Z" fill="#6b4a2a"/><path d="M0 -190C22 -130 26 -50 14 -14H-14C-26 -50 -22 -130 0 -190Z" fill="{c}"/><path d="M4 -180C22 -120 24 -50 14 -14H2C12 -60 12 -120 4 -180Z" fill="#2f5a3a" opacity=".35"/>', x, y, s)
def sukkah(x, y, s=1., t=0.):
    """A booth of poles and cloth with a roof of branches."""
    b = '<path d="M-104 0V-150H104V0Z" fill="#f7ecd0"/><path d="M-104 -150H-60V0H-104ZM-16 -150H28V0H-16ZM72 -150H104V0H72Z" fill="#e8b98a"/><path d="M-46 0V-112Q0 -138 46 -112V0Z" fill="#7a5238"/><path d="M-110 4V-156M110 4V-156M-50 0V-114M50 0V-114" stroke="#8a5a2e" stroke-width="10" stroke-linecap="round"/>'
    b += ''.join(f'<path d="M{X} -150q{4*sin(t*2+X):.1f} 12 0 22" stroke="#8a5a2e" stroke-width="2.5" fill="none"/><circle cx="{X}" cy="-120" r="8" fill="{c}"/>' for X, c in ((-84, '#c8483f'), (84, '#c8483f'), (-28, '#f2b632'), (0, '#7a3f8a'), (28, '#f2b632'))) + ''.join(f'<path d="M{X} -154q{k*30} -30 {k*70} -14q-34 2 -70 20ZM{X} -154q{k*16} -36 {k*48} -40q-18 16 -40 44Z" fill="{c}"/>' for X, k, c in ((-90, -1, '#5f9a45'), (-60, 1, '#6fae4a'), (-20, -1, '#6fae4a'), (10, 1, '#5f9a45'), (40, -1, '#7dbb57'), (60, 1, '#6fae4a'), (90, 1, '#5f9a45'), (-30, 1, '#7dbb57')))
    return g(b + '<path d="M-126 -152H126" stroke="#8a5a2e" stroke-width="9" stroke-linecap="round"/>', x, y, s)
HILL = lambda a, b, c: f'<path d="M0 470C180 400 340 450 520 420S860 380 1060 430S1420 390 1600 440V700H0Z" fill="{a}"/><path d="M0 560C260 490 520 570 800 530S1320 490 1600 560V800H0Z" fill="{b}"/><path d="M0 690C300 640 700 720 1000 680S1440 650 1600 690V900H0Z" fill="{c}"/>'
TERR = lambda c, o=.5: f'<g stroke="{c}" stroke-width="6" fill="none" opacity="{o}" stroke-linecap="round" stroke-dasharray="26 7"><path d="M40 540C200 500 330 530 470 520M90 590C260 555 420 590 560 572M1130 540C1280 512 1430 520 1560 548M1060 588C1240 556 1420 570 1580 604"/></g>'
JU = ('#c3c48a', '#d8cb8c', '#e2cc8c')
ISLE = '<path d="M430 640C470 560 560 540 640 520H1220C1300 540 1380 580 1430 660V760H430Z" fill="#d3bd84"/>'
CITY = ''.join(home(x, y, w, h, c, s, d, u) for x, y, w, h, c, s, d, u in ((470, 640, 120, 84, '#e6d0a0', .8, .3, 26), (560, 668, 110, 74, '#dcc290', .8, .5, 0), (640, 650, 130, 90, '#ead7aa', .72, .3, 30), (735, 676, 120, 80, '#dfc796', .76, .2, 0), (830, 660, 110, 84, '#e6d0a0', .74, .4, 24), (915, 684, 130, 78, '#dcc290', .76, .3, 0), (1015, 664, 120, 88, '#ead7aa', .74, .5, 26), (1105, 688, 120, 78, '#e0c998', .78, .2, 0), (1200, 668, 120, 84, '#e6d0a0', .78, .35, 22), (1290, 690, 100, 70, '#dcc290', .8, .3, 0)))
def left():
    """What stayed: the lower rows of the great wall, with an uneven top."""
    return courses(620, 494, 640, [21.4] * 4, 66, 20) + courses(620, 472, 210, [21.4], 66, 21) + courses(980, 472, 130, [21.4], 66, 22) + ''.join(ashlar(x, y, w, 20) for x, y, w in ((880, 474, 44), (1196, 474, 50), (660, 452, 52))) + ''.join(f'<path d="M{x} {y}q-8 -18 -16 -20M{x} {y}q0 -20 2 -26M{x} {y}q8 -14 16 -18" stroke="#7a9a4a" stroke-width="4" fill="none" {OUT}/>' for x, y in ((850, 494), (960, 494), (1140, 494), (1180, 494)))
def zion(temple): return grad('#7cc6ea', '#fdf0d0') + SUN + cloud(330, 150, 1) + cloud(980, 100, .7) + HILL('#b9bf8c', '#cfc58a', '#cfc58a') + TERR('#a99c62') + ISLE + (mount(620, 420, 640, 150, .5) if temple else left()) + CITY + '<path d="M0 760C300 700 700 770 1000 730S1440 720 1600 750V900H0Z" fill="#c9c07a"/>' + ''.join(olive(*p) for p in ((90, 760, .8), (250, 748, .65), (1480, 752, .8), (1360, 748, .6), (430, 752, .5))) + cyp(560, 742, .5) + cyp(1180, 736, .5) + cyp(1215, 742, .42) + '<path d="M0 840C400 790 900 860 1600 810V900H0Z" fill="#b8b069"/>'
SR = lambda i: (300 + i * 29, 60 + i * 19)       # the fifteen steps: half ellipses round 800,452
def stairs(): return ''.join(f'<path d="M{800-SR(i)[0]} 452A{SR(i)[0]} {SR(i)[1]} 0 0 0 {800+SR(i)[0]} 452V466A{SR(i)[0]} {SR(i)[1]} 0 0 1 {800-SR(i)[0]} 466Z" fill="#c9b27c"/><path d="M{800-SR(i)[0]} 452A{SR(i)[0]} {SR(i)[1]} 0 0 0 {800+SR(i)[0]} 452Z" fill="{("#f1e4c2", "#eadbb4")[i%2]}"/>' for i in range(14, -1, -1))
def tread(i, a):
    """A place on step i; a from -1 (left) to 1 (right). In the scene's own units."""
    r = math.radians(90 - a * 78); return 800 + SR(i)[0] * cos(r), 452 + SR(i)[1] * sin(r) - 7
def paving(y, h, n=6): return f'<path d="M0 {y}H1600V{y+h}H0Z" fill="#e9dab3"/>' + ''.join(f'<path d="M0 {y+h*(i/n)**1.5:.0f}H1600" stroke="#c9b27c" stroke-width="4"/>' for i in range(1, n)) + ''.join(f'<path d="M{800+i*95} {y}L{800+i*190} {y+h}" stroke="#c9b27c" stroke-width="4"/>' for i in range(-9, 10))
def crack(x, y, s=1.): return g(''.join(f'<path d="M0 0Q{dx*.5} {dy*1.1:.0f} {dx} {dy}" stroke="#5f8f45" stroke-width="5" fill="none" {OUT}/>' + ''.join(f'<ellipse cx="{dx*u+k*7:.0f}" cy="{dy*u:.0f}" rx="9" ry="5" fill="{c}" transform="rotate({k*35} {dx*u+k*7:.0f} {dy*u:.0f})"/>' for u in (.4, .7, 1) for k, c in ((-1, '#7dae57'), (1, '#6a9c4a'))) for dx, dy in ((-34, 30), (-14, 52), (12, 58), (32, 36), (2, 24))), x, y, s)
WALL = courses(0, -40, 1600, [58] * 6, 130, 3, '#eadab4', '#d8c494', '#b39c68') + courses(0, 308, 1600, [118] * 4, 330, 8, '#efe0ba', '#dcc897', '#ad955f')
ROADS = [((-20, 880), (200, 640), (420, 760), (700, 470)), ((330, 940), (420, 760), (640, 700), (745, 480)), ((860, 940), (960, 780), (760, 660), (800, 482)), ((1330, 940), (1250, 740), (930, 720), (860, 480)), ((1640, 800), (1330, 640), (1190, 700), (905, 470)), ((-20, 560), (240, 500), (420, 590), (690, 452)), ((1640, 540), (1380, 480), (1180, 590), (915, 450))]
way = lambda R, u: tuple((1-u)**3 * R[0][k] + 3*u*(1-u)**2 * R[1][k] + 3*u*u*(1-u) * R[2][k] + u**3 * R[3][k] for k in (0, 1))
def road(R):
    p = [way(R, i / 24) for i in range(25)]; L_ = [(x - mix(26, 7, i / 24), y) for i, (x, y) in enumerate(p)] + [(x + mix(26, 7, i / 24), y + 3) for i, (x, y) in enumerate(p)][::-1]; return f'<path d="{poly(L_)}" fill="#f6e8c2" stroke="#d6bd84" stroke-width="3"/>'
WAYS_ = grad('#7cc6ea', '#fdf0d0') + cloud(260, 110, .9) + cloud(1300, 90, 1) + '<path d="M0 400C240 330 420 380 620 350S1300 320 1600 390V900H0Z" fill="#b9bf8c"/><path d="M0 480C260 420 460 450 700 420S1330 430 1600 470V900H0Z" fill="#cbc98a"/><path d="M0 640C300 560 600 650 900 600S1400 570 1600 620V900H0Z" fill="#d8cb8c"/><path d="M0 790C300 720 700 800 1000 760S1440 740 1600 780V900H0Z" fill="#c9c07a"/><path d="M560 500C620 400 720 380 800 380S980 400 1040 500C940 540 660 540 560 500Z" fill="#dcc68c"/>' + mount(655, 372, 290, 74, .27) + ''.join(home(x, y, 130, 96, c, .38, .3, 26) for x, y, c in ((600, 476, '#e6d0a0'), (650, 486, '#dcc290'), (706, 480, '#ead7aa'), (846, 484, '#e6d0a0'), (900, 482, '#dcc290'), (952, 474, '#ead7aa'))) + ''.join(road(R) for R in ROADS) + ''.join(olive(x, y, s_) for x, y, s_ in ((120, 690, .7), (560, 640, .5), (1080, 640, .5), (1470, 640, .6), (70, 520, .4), (1530, 500, .4), (640, 860, .9), (1090, 880, .9), (230, 860, .8), (1530, 890, .8))) + cyp(470, 610, .5) + cyp(1010, 590, .45) + cyp(1210, 640, .55)
film.SCENES.update({
 'hamlet': grad('#7cc6ea', '#fdf0d0') + SUN + cloud(330, 140, 1) + cloud(860, 100, .7) + HILL(*JU) + TERR('#b3a566') + olive(560, 566, .8) + olive(1010, 560, .7) + olive(1270, 570, .9) + home(60, 650, 190, 150, '#e6d0a0', 1.1, .5, 44) + home(1290, 660, 200, 140, '#ead7aa', 1.1, .25, 0) + cyp(40, 660, 1.1) + cyp(1560, 672, 1.2) + '<path d="M0 640C360 612 1100 656 1600 626V900H0Z" fill="#e8d296"/><path d="M0 800C400 760 900 830 1600 780V900H0Z" fill="#dcc27c"/>',
 'road': grad('#7cc6ea', '#fdf0d0') + SUN + cloud(420, 130, .9) + cloud(1050, 90, .7) + HILL(*JU) + TERR('#b3a566') + ''.join(olive(*p) for p in ((130, 640, .9), (420, 600, .6), (760, 590, .55), (1080, 610, .7), (1430, 640, 1))) + cyp(600, 612, .7) + cyp(650, 618, .55) + cyp(1260, 616, .7) + '<path d="M0 700C300 670 800 720 1600 680V900H0Z" fill="#efdcab"/><path d="M0 704C300 674 800 724 1600 684" stroke="#fff6dc" stroke-width="8" fill="none"/><path d="M0 860C400 830 1000 880 1600 840V900H0Z" fill="#c9c07a"/>',
 'zion': zion(1.), 'zion0': zion(0.), 'ways': WAYS_,
 'hills': grad('#7cc6ea', '#fdf0d0') + SUN + cloud(330, 140, 1) + HILL(*JU) + olive(130, 610, .9) + olive(1450, 600, .9),
 'site': grad('#8ccbe8', '#fdf0d0') + cloud(300, 130, .9) + cloud(1200, 110, 1) + HILL(*JU) + olive(120, 600, .8) + olive(1500, 600, .9) + '<path d="M0 640C300 610 1300 610 1600 640V900H0Z" fill="#e2cc93"/><path d="M0 780C400 750 1100 800 1600 760V900H0Z" fill="#d6bb7c"/>',
 'court': grad('#5fb4e2', '#e6f4f2') + cloud(250, 140, 1) + cloud(1350, 110, .9) + stoa(-30, 640, 10, 1.05) + stoa(1090, 640, 11, 1.05) + f'<path d="M0 632H1600V660H0Z" fill="#f3e8cb"/>' + paving(656, 244),
 'steps': grad('#5fb4e2', '#fdf0d0') + cloud(200, 110, .9) + cloud(1390, 90, .9) + bayit(800, 446, .78) + courses(0, 262, 560, [48] * 4, 120, 5, '#f3e6c4', '#e0cda0', '#c4ad78') + courses(1040, 262, 560, [48] * 4, 120, 6, '#f3e6c4', '#e0cda0', '#c4ad78') + '<path d="M-10 250H566V268H-10ZM1034 250H1610V268H1034Z" fill="#fbf4e2" stroke="#c4ad78" stroke-width="2"/><path d="M556 230H604V460H556ZM996 230H1044V460H996Z" fill="#fbf4e2" stroke="#c4ad78" stroke-width="3"/>' + f'<path d="M548 214H612V234H548ZM988 214H1052V234H988Z" fill="{GOLD}" stroke="{GOLDD}" stroke-width="2.5"/>' + stoa(0, 452, 11, 1.06) + stoa(1090, 452, 11, 1.06) + paving(448, 452, 7) + stairs() + ''.join(f'<path d="M{x} {y}Q{x+68} {y+44} {x+136} {y}" stroke="#5f9a45" stroke-width="13" fill="none" {OUT}/><path d="M{x} {y}Q{x+68} {y+44} {x+136} {y}" stroke="#8cc152" stroke-width="7" stroke-dasharray="3 12" fill="none" {OUT}/><circle cx="{x+68}" cy="{y+25}" r="9" fill="#f2b632"/>' for x, y in ((10, 276), (146, 276), (282, 276), (418, 276), (1046, 276), (1182, 276), (1318, 276), (1454, 276))),
 'holy': grad('#4a2c1c', '#8a5a30') + ''.join(f'<path d="M{x} 700V250Q{x+80} 150 {x+160} 250V700Z" fill="#6b4022" stroke="{GOLDD}" stroke-width="6"/><path d="M{x+80} 690V430M{x+80} 440C{x+50} 390 {x+20} 400 {x+14} 440M{x+80} 440C{x+110} 390 {x+140} 400 {x+146} 440M{x+80} 436C{x+56} 350 {x+30} 350 {x+20} 372M{x+80} 436C{x+104} 350 {x+130} 350 {x+140} 372M{x+80} 436V340" stroke="#a8752f" stroke-width="9" fill="none" {OUT}/>' for x in (30, 230, 430, 1010, 1210, 1410)) + f'<path d="M0 0H1600V96H0Z" fill="#5a3520"/><path d="M0 96H1600V112H0Z" fill="{GOLDD}"/><path d="M0 700H1600V900H0Z" fill="#a9794a"/><path d="M0 700H1600" stroke="{GOLDD}" stroke-width="10"/>' + ''.join(f'<path d="M{800+i*110} 704L{800+i*230} 900" stroke="#8a5a30" stroke-width="4"/>' for i in range(-7, 8)) + '<path d="M0 770H1600M0 845H1600" stroke="#8a5a30" stroke-width="4"/>',
 'quiet': grad('#a9b4bd', '#e3e2d6') + cloud(300, 150, 1.1).replace('#fff', '#d6dbde') + cloud(1100, 110, 1.3).replace('#fff', '#d0d6da') + HILL('#a9ad96', '#bdb795', '#c6bd96') + '<path d="M0 800C400 760 900 830 1600 780V900H0Z" fill="#b3ab84"/>',
 'evening': grad('#33305f', '#c9785f') + ''.join(f'<circle cx="{(sin(i*12.99)*4375.5)%1*1600:.0f}" cy="{(sin(i*78.2)*4375.5)%1*420:.0f}" r="{1.5+i%3}" fill="#fff" opacity="{.4+.15*(i%4)}"/>' for i in range(60)) + HILL('#5c5577', '#6d5a72', '#7d6070') + home(1180, 700, 230, 170, '#a97a62', 1.15, .3, 0) + cyp(1140, 700, 1.2, '#3a4a55') + cyp(130, 700, 1.3, '#3a4a55') + olive(300, 690, 1., '#5f6a62') + '<path d="M0 690C400 660 1000 710 1600 680V900H0Z" fill="#8a6a68"/>',
 'room': '<rect width="1600" height="900" fill="#f7dfb5"/>' + ''.join(f'<path d="M{x} 0V700" stroke="#f1d29c" stroke-width="26"/>' for x in range(40, 1600, 110)) + '<path d="M1040 130H1330V430H1040Z" fill="#33305f"/><path d="M1026 116H1344V444H1026ZM1040 130V430H1330V130Z" fill="#fff8ea" fill-rule="evenodd"/><path d="M1185 130V430M1040 280H1330" stroke="#fff8ea" stroke-width="10"/><circle cx="1262" cy="200" r="26" fill="#fff3c4"/><path d="M150 330H420V350H150ZM150 470H420V490H150Z" fill="#a5652f"/><path d="M170 330V262h26V330ZM200 330V250h22V330ZM226 330V270h30V330ZM330 330V256h24V330ZM170 470V400h30V470ZM206 470V390h24V470ZM300 470V404h34V470ZM340 470V394h22V470Z" fill="#c8483f"/><path d="M262 330V258h20V330ZM300 330V266h26V330ZM236 470V398h28V470ZM270 470V408h24V470Z" fill="#2f86b5"/><path d="M0 700H1600V900H0Z" fill="#c98f5c"/><path d="M0 700H1600" stroke="#fff8ea" stroke-width="18"/><ellipse cx="700" cy="800" rx="560" ry="70" fill="#4f9d9a"/><ellipse cx="700" cy="800" rx="500" ry="56" fill="none" stroke="#f4d89c" stroke-width="9"/>',
 'kotel': WALL + crack(240, 300, 1.2) + crack(1010, 306, 1.4) + crack(1400, 190, 1.) + crack(620, 134, .9) + crack(1290, 424, 1.) + crack(420, 542, .8) + '<path d="M0 776H1600V900H0Z" fill="#efe3c6"/><path d="M0 776H1600" stroke="#b39c68" stroke-width="7"/><path d="M0 832H1600M200 776L120 900M520 776L480 900M840 776V900M1160 776L1200 900M1440 776L1520 900" stroke="#d3c193" stroke-width="4"/>',
 'near': courses(0, -60, 1600, [320, 320, 320], 900, 11, '#efe0ba', '#dcc897', '#ad955f') + crack(300, 262, 2.2) + crack(1330, 262, 1.7) + crack(1050, 584, 1.6),
 'today': grad('#f0905e', '#ffe7b0') + '<circle cx="1180" cy="430" r="190" fill="#fff0b8" opacity=".5"/><circle cx="1180" cy="430" r="104" fill="#fff3c4"/>' + HILL('#c98f78', '#d6a06f', '#c99a62') + ''.join(home(x, y, w, h, c, 1, d, 0) + f'<path d="M{x-8} {y-h-8}L{x+w*.5:.0f} {y-h-44}L{x+w+8} {y-h-8}Z" fill="#b8553f"/>' for x, y, w, h, c, d in ((40, 590, 120, 80, '#e9c08a', .3), (180, 606, 110, 90, '#dcae7a', .5), (1330, 600, 130, 84, '#e9c08a', .3), (1480, 612, 120, 90, '#dcae7a', .2))) + ''.join(f'<path d="M{x} {y}V{y-h}H{x+w}V{y}Z" fill="{c}"/>' + ''.join(f'<path d="M{x+14+i*30} {y-h+16+j*32}h14v18h-14Z" fill="#fff0b8" opacity=".85"/>' for i in range(int((w - 12) // 30)) for j in range(int((h - 20) // 32))) for x, y, w, h, c in ((330, 560, 100, 130, '#d9a878'), (450, 570, 74, 170, '#cf9a70'), (1100, 560, 110, 120, '#d9a878'), (1226, 566, 80, 150, '#cf9a70'))) + g('<path d="M-46 0L-34 -130H34L46 0Z" fill="#fff3da"/><path d="M-40 -130H40L0 -178Z" fill="#8a4f3f"/><path d="M-14 0V-40H14V0ZM-8 -84h16v22h-16Z" fill="#8a4f3f"/><path d="M0 -136L-78 -190M0 -136L54 -214M0 -136L78 -82M0 -136L-54 -58" stroke="#6b4a3a" stroke-width="7"/><path d="M-20 -140L-74 -178L-66 -190L-12 -152ZM4 -160L42 -214L54 -206L16 -150ZM20 -132L74 -94L66 -82L12 -120ZM-4 -112L-42 -58L-54 -66L-16 -122Z" fill="#fff8ea" opacity=".85"/>', 640, 590, 1.1) + courses(0, 600, 1600, [34] * 4, 90, 9, '#eac795', '#d6aa74', '#b98a5a') + ''.join(f'<path d="M{x} 602v-24h26v24Z" fill="#e3ba84" stroke="#b98a5a" stroke-width="2"/>' for x in range(0, 1600, 48)) + cyp(300, 612, .9, '#5b6a4a') + cyp(990, 610, 1., '#5b6a4a') + cyp(1040, 612, .8, '#5b6a4a') + '<path d="M0 730C400 700 1000 750 1600 720V900H0Z" fill="#b98a5a"/>' + olive(110, 800, .9, '#7f7f55') + olive(1520, 800, 1., '#7f7f55'),
})

# ---- helpers of the shots
def win(x=.5, y=1., z=1.):
    """From a scene's own units to the screen, for the same x, y, z as view(); and the scale."""
    w = 1600 / 1.1 / z; h = w * 9 / 16; a, b = (1600 - w) * x, (900 - h) * y; return (lambda px, py: ((px - a) * W / w, (py - b) * W / w)), W / w
def who_(t, c, x, y, s, f=1, **k): return shadow(x, y, 44 * s) + g(folk(t, c, **k), x, y, s, f)
def ridden(t, x, y, s, f=1, walk=None, kid=None, rider=BOY, **k):
    b = 2.5 * abs(sin(walk * 2 * pi)) if walk is not None else 0; return shadow(x, y, 120 * s) + g(donkey(t, walk, **k) + (g(folk(t, rider, low='ride', **(kid or {})), -4, -146 - b, .98) if rider else ''), x, y, s, f)
def sparks(t, pts, s=1.): return ''.join(g('<path d="M0 -26L5 -5L26 0L5 5L0 26L-5 5L-26 0L-5 -5Z" fill="#fff8d0" stroke="#ffd35a" stroke-width="2"/>', x, y, s * max(.01, sin(t * 2.6 + i * 1.9)) ** 2, rot=20 * sin(t + i)) for i, (x, y) in enumerate(pts))
SHOW = [(-216, -470), (120, -470), (216, -440), (-188, -340), (188, -345), (0, -304), (-60, -200), (112, -340), (-120, -400), (62, -120)]      # where the building glitters
BROWN_ = '#7a3b10'
def mark(im, o=1., s='צִיּוּר לְהַמְחָשָׁה', x=1120): T(im, s, x, 688, 27, o, BROWN_); return im
WAVE = lambda t, c, d=0.: (c['sw'] + 26 + 13 * sin(t * 7 + d), -c['sh'] * 1.42)
STICK = f'<path d="M0 -44V92" stroke="#7a5230" stroke-width="8" {OUT}/><path d="M0 -44q2 -16 16 -12" stroke="#7a5230" stroke-width="8" fill="none" {OUT}/>'
def walkers(t, w, x, y, s, sing=0., bite=0., gap=1.):
    """The family on the road: father in front, the boy on the donkey, the girl, and grandmother with her stick."""
    m = lambda i: sing * (.35 + .65 * abs(sin(t * 5 + i))); X = lambda d: x + d * s * gap
    b = who_(t, GRAN, X(-300), y, s, walk=w * 1.02, near=(46, -96), held=g(STICK, 0, 0), sing=m(0), look=.7)
    b += ridden(t, X(60), y, s, walk=w * .9 + .3, kid=dict(sing=m(1), near=(34 + 6 * sin(t * 6), -70) if sing else None), chew=1 if bite > .02 else 0, ears=.2 * sin(t * 3) * (sing > 0))
    b += who_(t, GIRL, X(-150), y + 14 * s, s, walk=w * 1.3 + .4, near=(38, -112 + 5 * sin(t * 6)), held=lulav(.9, t), sing=m(2), look=.8)
    return b + who_(t, DAD, X(330), y, s, walk=w + .15, near=(44, -74), held=g(basket(), 0, 26, .9), sing=m(3), look=.7 if (t % 5) < 3.4 else -.7)

# ---- shots
def b_title(t):
    im = view('zion', .42, .0, 1 + .012 * t); tf, k = win(.42, .0, 1 + .012 * t); x, y = tf(620 + 640 * .52, 422); s = .5 * k
    im = over(im, sparks(t, [(x + p * s, y + q * s) for p, q in SHOW], .8) + walkers(t, t * 1.0, 190 + t * 42, 694, .62))
    T(im, 'עוֹלִים לִירוּשָׁלַיִם', 640, 82, 80, ez(t, .3, 1), BROWN_); return mark(im)
def b_hello(t):
    a = t - at(1501, 0); im = view('hamlet', .45 + .015 * a, 1); hop = abs(sin(t * 5)) * 16
    return over(im, sukkah(210, 640, 1.5, t) + ridden(t, 500, 652, 1.2, -1, rider=None, chew=1, ears=.3 * sin(t * 2)) + g('<path d="M0 0C12 -10 30 -8 44 4C28 10 12 10 0 0Z" fill="#6fae4a"/><path d="M4 2C10 14 26 20 40 18C30 6 18 0 4 2Z" fill="#8cc152"/>', 392, 440, 1, -1, rot=8 * sin(t * 11))
      + who_(t, GRAN, 1160, 640, 1.4, near=(46, -96), held=STICK, look=-.2) + who_(t, DAD, 992, 652, 1.4, -1, near=(30, -98), far=(-26, -98), both=1, mid=g(basket(), 2, -84, 1.1), look=.4) + who_(t, GIRL, 665, 668, 1.85, near=WAVE(t, GIRL), look=.1) + g(folk(t, BOY, near=WAVE(t, BOY, 1), far=(-44, -118 + 10 * sin(t * 7)), look=-.1, sing=.5 * (hop > 4)), 828, 672 - hop, 1.7) + shadow(828, 672, 60 - hop * .8))
def badge(i):
    """What the wheel of time shows, from now back to then; each about 110 across, 0,0 in the middle."""
    return ['<path d="M-50 14L-34 -10H-16L-4 -28H22L36 -8L50 -4V14Z" fill="#e0566b"/><path d="M-12 -10L0 -22H16L26 -10Z" fill="#dff3fb"/><circle cx="-24" cy="16" r="10" fill="#39434f"/><circle cx="28" cy="16" r="10" fill="#39434f"/>',
     g('<path d="M-116 -10C-90 -36 40 -46 92 -22C116 -8 112 18 84 24C20 36 -80 22 -116 -10Z" fill="#fff8ea"/><path d="M-96 -14L-128 -62H-98L-62 -18Z" fill="#d2452f"/><path d="M14 4L-44 58H-14L52 8Z" fill="#d2452f"/><circle cx="50" cy="-16" r="12" fill="#6cc3e6"/>', 0, 0, .46),
     '<path d="M-48 14V-14H4V-36H36V14Z" fill="#3f8f6a"/><path d="M-40 -14V-34H-28V-14Z" fill="#39434f"/><path d="M12 -28h16v16h-16Z" fill="#dff3fb"/><circle cx="-34" cy="18" r="11" fill="#39434f"/><circle cx="-6" cy="18" r="11" fill="#39434f"/><circle cx="24" cy="18" r="11" fill="#39434f"/><circle cx="-34" cy="-44" r="9" fill="#fff" opacity=".8"/><circle cx="-20" cy="-54" r="12" fill="#fff" opacity=".7"/>',
     '<path d="M-46 8H46L32 30H-32Z" fill="#a5652f"/><path d="M0 8V-46" stroke="#7a5230" stroke-width="6"/><path d="M6 -44C40 -34 40 -8 6 0ZM-6 -40C-34 -30 -34 -8 -6 0Z" fill="#fff8ea"/>',
     '<path d="M-44 30V-24H-30V-14H-14V-24H0V-40H14V-24V-14H30V-24H44V30Z" fill="#a9a3b5"/><path d="M-10 30V8q10 -14 20 0V30Z" fill="#5a4a55"/><path d="M7 -40V-58L26 -50L7 -44" fill="#d2452f"/>',
     g(camel(0), 0, 40, .17), g('<path d="M-60 40H60M-46 30V-20M-16 30V-20M16 30V-20M46 30V-20" stroke="#fffdf6" stroke-width="13"/><path d="M-64 -22H64L0 -56Z" fill="#e9dcc0"/>', 0, 4, .8), g(bayit(), 0, 40, .2)][i]
def b_wheel(t):
    a = t - at(1501, 1); L = at(1501, 3) - at(1501, 1) - .4; q = ez(a, -.5, L - 1.0)
    c = ('#8fd0ea', '#ffd98a', '#a9d9a0', '#f7b49a', '#c9b6e8', '#f4c95d', '#9fd9d0', '#ffe9a8')
    seg = ''.join(f'<g transform="rotate({i*45})"><path d="M0 0L-112 -271A293 293 0 0 1 112 -271Z" fill="{c[i]}" stroke="#fff8ea" stroke-width="7"/>{g(badge(i), 0, -196, 1.05)}</g>' for i in range(8))
    im = view('time', .5, .5, 1 + .03 * a); sw = ''.join(f'<circle cx="{(330+i*13)*cos(-q*9+i*.7):.1f}" cy="{(330+i*13)*sin(-q*9+i*.7):.1f}" r="{5+i%5}" fill="{("#ffd95a","#8fd0ea","#ff9ab5")[i%3]}"/>' for i in range(30))
    b = g(sw, 640, 340) + g(f'<circle r="312" fill="{GOLDD}"/>' + f'<g transform="rotate({765*q:.1f})">{seg}<circle r="54" fill="#fff8ea" stroke="{GOLDD}" stroke-width="8"/></g><path d="M0 26V-30M-14 -14L0 -32L14 -14" stroke="#d2452f" stroke-width="10" fill="none" {OUT}/>', 640, 340, .86) + g('<path d="M-30 -34H30L0 26Z" fill="#d2452f" stroke="#fff8ea" stroke-width="7" stroke-linejoin="round"/>', 640, 66)
    im = over(im, b); T(im, 'אַלְפַּיִם שָׁנָה', 640, 662, 74, ez(t, at(1501, 2), at(1501, 2) + .4), BROWN_); return im
def b_leave(t):
    a = t - at(1501, 3); im = over(view('road', .1 + .09 * a, 1), walkers(t, a * 1.05, 560 + 14 * a, 664, 1.22)); return big(im, pop(t, at(1501, 3) + D_(1501, 3) * .72), 640, 130, 150)
def b_reveal(t):
    a = t - at(1501, 4); z = mix(1.0, 1.16, ez(a, -.4, 3)); im = view('zion', .62, .22, z); tf, k = win(.62, .22, z); x, y = tf(620 + 640 * .52, 422); s = .5 * k
    b = sparks(t, [(x + p * s, y + q * s) for p, q in SHOW], 1.) + g(dove(t), 200 + a * 90, 226 + 14 * sin(t * 2), .5) + '<path d="M0 640C300 600 900 600 1280 650V720H0Z" fill="#b8b069"/>'
    b += who_(t, GRAN, 120, 708, 1.3, back=1) + shadow(300, 712, 60) + g(folk(t, DAD, back=1, near=(25, -168), far=(-25, -168)), 300, 712, 1.3) + g(folk(t, BOY, back=1, near=(40, -110 + 4 * sin(t * 6)), low='ride'), 300, 712 - 168 * 1.3, 1.25) + who_(t, GIRL, 440, 712, 1.35, back=1, near=(WAVE(t, GIRL)), far=(-50, -140)) + ridden(t, 1120, 706, 1.05, -1, rider=None, ears=-.2 * abs(sin(t * 3)))
    im = over(im, b); T(im, 'בֵּית הַמִּקְדָּשׁ', 330, 120, 74, ez(t, at(1501, 4) + .3, at(1501, 4) + .7), BROWN_); return mark(im, x=760)
SOL = who('#6a4a9a', GOLD, 'crown', '#4a2a18', '#d2955f', sh=180, sw=31, hw=46, beard='#4a2a18', mantle='#c8483f', belt=GOLD)
HER = who('#a8443c', GOLD, 'crown', '#241a17', '#d2a077', sh=182, sw=33, hw=48, beard='#241a17', mantle='#3f5f8a', belt=GOLD)
WORK = [who('#d9a05c', '#fff1cf', 'wrap', '#f3e2b8', '#c98553', hem=58, beard='#3a2418'), who('#7fa37a', '#fff1cf', 'curls', '#3a2418', '#b9794a', hem=58, n=1.3), who('#c9786a', '#fff1cf', 'wrap', '#cfd8dc', '#d99e6b', hem=58, beard='#8a8580', n=2.1), who('#8fa3c4', '#fff1cf', 'curls', '#241a17', '#a9683c', hem=58, beard='#241a17', n=.7), who('#e2b65c', '#fff1cf', 'wrap', '#f3e2b8', '#d99e6b', hem=58, n=2.9)]
SCROLL = '<path d="M-34 -24H34V24H-34Z" fill="#fff6dc" stroke="#c9a468" stroke-width="3"/><path d="M-20 14V-6H20V14M-12 14V0M0 14V0M12 14V0M-24 -8H24" stroke="#8a5a2e" stroke-width="3" fill="none"/><path d="M-36 -30V30M36 -30V30" stroke="#a5652f" stroke-width="8" stroke-linecap="round"/>'
PAGE = '<path d="M126 548C360 530 900 566 1154 540V610H126Z" fill="#ead29a"/><path d="M126 548C360 530 900 566 1154 540" stroke="#c9a468" stroke-width="4" fill="none"/>'
def leafed(t, k, page, o=1.):
    im = over(view('table', .5, .8), book(t, k, page)); T(im, 'בַּתָּנָ"ךְ כָּתוּב', 640, 50, 56, o, RED_); return mark(im, o)
def b_bible(t):
    a = t - at(1502, 0); up = ez(t, at(1502, 0) + 1.5, at(1502, 1) + D_(1502, 1) + .3); w = 1 - ez(a, 6, 6.6)
    plan = who_(t, SOL, 300, 578, 1.55, near=(52, -112 + 3 * sin(t * 2)), far=(-10, -98), both=1, mid=g(SCROLL, 24, -106, 1.05), look=.8 if a > 1.6 else .2)
    men = ''.join(who_(t + i, WORK[i], 470 + i * 46 + 0 * w, 590 + i * 8, .8, near=(36, -122 - 12 * abs(sin(t * 5 + i))), look=.8, held=g('<path d="M-10 6L22 -16" stroke="#8a5a2e" stroke-width="7"/><path d="M14 -28L34 -10L26 -2L6 -20Z" fill="#a9764a"/>', 0, 0)) for i in range(2))
    return leafed(t, ez(a, .2, 1.3), PAGE + rishon(842, 560, .87, 1, .06 + .94 * up) + plan + men + sparks(t, ((740, 400), (860, 420), (690, 470)), .8 * up), ez(a, .7, 1.1))
def b_gone(t):
    a = t - at(1502, 2); q = ez(a, .7, D_(1502, 2) + 1.0); ghost = f'<g opacity="{.12+.1*q:.2f}">{rishon(842, 560, .87)}</g>'; lv = ''.join(g('<path d="M-12 0Q0 -12 12 0Q0 10 -12 0Z" fill="#c9a468"/>', 240 + ((i * 173 + a * 60) % 900), 190 + ((i * 97 + a * 70) % 340), .9, rot=a * 60 + i * 40, o=.8 * q) for i in range(9))
    im = leafed(t, 1, PAGE + ghost + rishon(842, 560, .87, 1 - q) + who_(t, WORK[0], 300, 584, 1.25, mood=mix(.6, -.5, q), look=.7) + who_(t, {**GIRL, 'robe': '#c9786a'}, 400, 588, 1.2, mood=mix(.6, -.5, q), look=.7) + who_(t, WORK[2], 206, 586, 1.2, mood=mix(.6, -.5, q), look=.7) + lv); return Image.blend(im, im.convert('L').convert('RGB'), .55 * q)
POLES = f'<path d="M-190 0V-300M-150 0V-300M150 0V-300M190 0V-300M-200 -100H-140M-200 -200H-140M140 -100H200M140 -200H200M-190 -100L-150 -200M190 -100L150 -200" stroke="#8a5a2e" stroke-width="8" {OUT}/>'
def b_back(t):
    a = t - at(1502, 3); up = ez(a, .3, D_(1502, 3) + .9); w = a * 1.0; h = 300 * up + 45; im = view('site', .5, 1, 1.02)
    b = f'<clipPath id="bk"><rect x="-200" y="{-h:.1f}" width="400" height="{h:.1f}"/></clipPath>'; b = g(POLES + b + f'<g clip-path="url(#bk)">{bayit(plain=1)}</g>', 720, 628, 1.42)
    for i, x in enumerate((60, 230, 400)): b += who_(t + i, WORK[i], x + a * 34, 660 + 8 * (i % 2), 1.1, walk=w + i * .33, near=(30, -243), far=(-28, -243), look=.8, sing=.25) + g(ashlar(-34, -40, 68, 38), x + a * 34 + 4, 660 + 8 * (i % 2) - 248 * 1.1, 1.0)
    b += who_(t, WORK[3], 975, 668, 1.15, -1, near=(44, -120 - 30 * abs(sin(t * 5))), held='<path d="M-8 6L20 -18" stroke="#8a5a2e" stroke-width="7"/><path d="M12 -32L34 -12L24 -2L2 -22Z" fill="#7d7067"/>') + who_(t, {**GIRL, 'robe': '#c9786a'}, 1096, 676, 1.2, -1, near=WAVE(t, GIRL)) + who_(t, WORK[4], 1212, 662, 1.1, -1, near=(26, -90), look=.8)
    im = over(im, b); T(im, 'הַבַּיִת הַשֵּׁנִי', 260, 110, 70, ez(a, D_(1502, 3) - .5, D_(1502, 3) - .1), BROWN_); return mark(im, x=640)
def b_herod(t):
    a = t - at(1503, 0); q = ez(t, at(1503, 1) + .2, at(1503, 1) + D_(1503, 1) + .7); im = Image.blend(view('site', .5, 1), view('court', .5, 1), q); tf, k = win(.5, 1)
    x, y = tf(860, 660); b = (g(bayit(plain=1), x, y, .62 + .25 * q, o=1 - ez(q, .3, .7)) if q < .7 else '') + (g(bayit(), x, y, mix(.5, .95, q), o=ez(q, .2, .6)) if q > .2 else '') + puffs(t, x, y, 640, 120, sin(pi * q), 14)
    arm_ = (62, -150 - 14 * q + 4 * sin(t * 4)); b += who_(t, HER, 240, 690, 2.0, near=arm_, far=(-20, -104), look=.85 if a > .9 else .1, both=1, mid=g(SCROLL, -12, -100, .95, rot=-6)) + who_(t, WORK[3], 1130, 684, 1.45, -1, near=(40, -100), look=.6, mood=1, sing=.7 * q)
    im = over(im, b); T(im, 'הַמֶּלֶךְ הוֹרְדוֹס', 400, 84, 64, ez(a, 1., 1.4) * (1 - ez(q, .1, .4)), BROWN_); return mark(im)
STN = [(0, 0, 300), (300, 0, 360), (660, 0, 330), (990, 0, 330), (-130, 1, 310), (180, 1, 350), (530, 1, 320), (850, 1, 370), (1220, 1, 200), (-20, 2, 330), (310, 2, 300), (610, 2, 360), (970, 2, 340), (-160, 3, 360), (200, 3, 310), (510, 3, 340), (850, 3, 310), (1160, 3, 240)]
def b_walls(t):
    a = t - at(1503, 2); L = D_(1503, 2) + 1.0; im = view('site', .5, 1, 1.05); b = ''; hh = 124
    for i, (x, r, w) in enumerate(STN): p = 1 if i < 4 else ez(a, -.3 + (i - 4) / 14 * L * .85, -.3 + (i - 4) / 14 * L * .85 + .42); b += g(ashlar(0, 0, w, hh, hexmix(LIME, LIMED, (i * 3 % 4) * .2)), x, 640 - (r + 1) * hh - 240 * (1 - p), 1, o=min(1, p * 3)) + (''.join(f'<path d="M{x+w*v:.0f} -10V{640-(r+1)*hh-240*(1-p):.0f}" stroke="#c9a468" stroke-width="7"/>' for v in (.2, .8)) if p < 1 else '') if p > 0 else ''
    b += ''.join(who_(t + i, WORK[i], x, 690, .92, f, near=(62, -226 - 12 * sin(t * 4 + i)), look=.7, gaze=-1.8, sing=.4 * (sin(t * 3 + i * 2) > .2)) for i, (x, f) in enumerate(((140, 1), (420, 1), (720, -1), (1120, -1)))) + who_(t, WORK[4], 930, 692, .92, walk=a * .9, near=(30, -90), far=(-10, -90), both=1, mid=g(ashlar(-22, -16, 44, 28), 10, -92))
    im = over(im, b); T(im, 'קִירוֹת עֲנָקִיִּים!', 640, 74, 66, ez(a, .6, 1), BROWN_); return im
def b_drag(t):
    a = t - at(1503, 3); d = a * 26; X = 215 + d; im = view('site', .3 + .02 * a, 1, 1.28); y = 652; roll = ''.join(g(f'<circle r="17" fill="#a5652f" stroke="#7a4a20" stroke-width="4"/><path d="M-10 0H10" stroke="#7a4a20" stroke-width="4"/>', X + 40 + i * 78, y - 14, rot=d * 3) for i in range(8))
    b = shadow(X + 320, y + 4, 340) + roll + ashlar(X, y - 190, 640, 160) + f'<path d="M{X+640} {y-110}L{X+960} {y-128}" stroke="#c9a468" stroke-width="9"/>' + ''.join(who_(t + i, WORK[i], X + 730 + i * 105, y + 8, 1.12, walk=a * .8 + i * .27, near=(-34, -118), far=(-44, -110), lean=13, look=.8, mood=.3, sing=.25 * (sin(t * 5 + i) > 0), shut=(i == 1) or None) for i in range(3))
    return over(im, g(b + shadow(X - 120, y + 6, 100) + g(elephant(t, walk=a * .8, push=.75, look=0), X - 138, y + 6, 1.05), 0, 652 * .12, .88))
def b_seesaw(t):
    a = t - at(1503, 3) - D_(1503, 3) - .1; r = -13 * ez(a, .1, .5) + 1.6 * sin(a * 7) * math.exp(-a * 1.6); im = view('site', .6, 1, 1.02)
    b = shadow(640, 668, 480) + '<path d="M640 500L710 664H570Z" fill="#a5652f" stroke="#7a4a20" stroke-width="6" stroke-linejoin="round"/>' + g('<path d="M-520 -12H520V14H-520Z" fill="#c58f4c" stroke="#7a4a20" stroke-width="5"/>' + ashlar(-520, -152, 400, 138) + g(elephant(t, look=2 * sin(t * 4)), 390, -12, 1.12, -1), 640, 502, rot=r) + g('<circle r="13" fill="#7a4a20"/>', 640, 502)
    return over(im, b)
def b_shine(t):
    a = t - at(1503, 4); z = mix(1.5, 1.0, ez(a, -.3, 2.8)); im = view('court', .5, mix(.55, .85, ez(a, -.3, 2.8)), z); tf, k = win(.5, mix(.55, .85, ez(a, -.3, 2.8)), z); x, y = tf(800, 660); s = 1.04 * k; u = ez(a, .2, 3.4)
    sun = f'<g transform="translate({mix(120, 330, u):.0f} {mix(210, 110, u):.0f}) rotate({t*14:.0f})"><circle r="112" fill="#ffe9a3" opacity=".6"/>' + ''.join(f'<path d="M0 -84V-112" stroke="#ffc93f" stroke-width="10" {OUT} transform="rotate({i*30})"/>' for i in range(12)) + '<circle r="66" fill="#ffc93f"/></g>'
    sx = x + mix(-330, 330, (a * .42) % 1) * s; beam = f'<clipPath id="fr"><path d="M{x-226*s:.0f} {y-45*s:.0f}V{y-450*s:.0f}H{x+226*s:.0f}V{y-45*s:.0f}Z"/></clipPath><g clip-path="url(#fr)"><path d="M{sx-30:.0f} {y}L{sx+110:.0f} {y-520*s:.0f}H{sx+210:.0f}L{sx+70:.0f} {y}Z" fill="#fff" opacity=".5"/></g>'
    b = sun + g(bayit(), x, y, s) + beam + sparks(t, [(x + p * s, y + q * s) for p, q in SHOW], 1.5 * k) + ''.join(g(dove(t + i * .7), 1180 - a * 90 + i * 90, 190 + i * 46 + 12 * sin(t * 2 + i), .5, -1) for i in range(3))
    b += who_(t, GRAN, *tf(560, 800), .85 * k, back=1) + who_(t, GIRL, *tf(640, 806), .9 * k, back=1, near=(40, -140), far=(-40, -140)) + who_(t, LEV[2], *tf(1040, 790), .82 * k, -1, near=(40, -90)) + who_(t, LEV[1], *tf(1110, 800), .82 * k, -1); return mark(over(im, b))
WHEAT = lambda x, y, s=1., r=0.: g('<path d="M0 0Q2 -50 0 -92" stroke="#c9942f" stroke-width="4" fill="none"/>' + ''.join(f'<ellipse cx="{k*7}" cy="{-84-i*12}" rx="5" ry="9" fill="#f2bf45" transform="rotate({k*24} {k*7} {-84-i*12})"/>' for i in range(4) for k in (-1, 1)) + '<ellipse cy="-134" rx="5" ry="10" fill="#f2bf45"/>', x, y, s, rot=r)
def season(i, t):
    """Pesach in spring, Shavuot at the wheat harvest, Sukkot in autumn. A picture of 340 x 400 round 0,0."""
    box = lambda a, b: f'<rect x="-170" y="-200" width="340" height="400" fill="{a}"/><path d="M-170 60C-80 20 60 70 170 30V200H-170Z" fill="{b}"/>'
    if i == 0: return box('#a9e0ea', '#8cc152') + g(tree(0, 0, 1, '#f7c6d6'), -96, 80, .8) + ''.join(g('<path d="M0 0V-22" stroke="#4f8f45" stroke-width="4"/><circle cx="-7" cy="-26" r="7" fill="#d2452f"/><circle cx="7" cy="-26" r="7" fill="#d2452f"/><circle cy="-34" r="7" fill="#d2452f"/><circle cy="-26" r="4.5" fill="#2e1d10"/>', x, y, 1.1, rot=6 * sin(t * 2 + x)) for x, y in ((-140, 130), (-60, 176), (-110, 190), (130, 120), (150, 186))) + g('<ellipse rx="70" ry="62" fill="#e8c78a" stroke="#c99a56" stroke-width="5"/>' + ''.join(f'<circle cx="{sin(k*2.4)*(8+k*2.6):.0f}" cy="{cos(k*2.4)*(7+k*2.3):.0f}" r="{4+k%3}" fill="#b9793a" opacity=".7"/>' for k in range(20)), 58, 92 + 4 * sin(t * 2), 1.05, rot=4 * sin(t * 1.7))
    if i == 1: return box('#ffe3a0', '#e9b949') + '<circle cx="110" cy="-140" r="34" fill="#ffc93f"/>' + ''.join(WHEAT(-158 + k * 29, 130 + 22 * (k % 3), 1.05, 5 * sin(t * 2 + k * .6)) for k in range(12)) + g(basket(), 10, 170, 2.3, rot=2 * sin(t * 2)) + ''.join(g('<path d="M0 0C-26 -14 -30 -40 -8 -54C16 -40 22 -14 0 0Z" fill="#6fae4a"/>', x, 104, .8, rot=r) for x, r in ((-44, -34), (66, 34)))
    return box('#5c5a9a', '#c9a05c') + stars(0) + ''.join(f'<circle cx="{(k*97)%320-160}" cy="{(k*61)%150-190}" r="{2+k%2}" fill="#fff"/>' for k in range(16)) + '<circle cx="-110" cy="-140" r="30" fill="#fff3c4"/>' + sukkah(0, 150, 1.32, t) + '<ellipse cx="0" cy="96" rx="40" ry="46" fill="#ffd36b" opacity=".35"/>' + g(lulav(1.1, t), 142, 150, 1.2)
def b_feasts(t):
    a = t - at(1504, 0); im = view('sky', .5, .4).copy(); X = (1058, 640, 222); L = D_(1504, 1); b = ''; q = [ez(t, at(1504, 1) + L * u - .1, at(1504, 1) + L * u + .35) for u in (.02, .36, .74)]
    for i, x in enumerate(X):
        p = pop(t, at(1504, 0) + .1 + i * D_(1504, 0) * .24); y = 330 - 12 * q[i] * abs(sin(t * 4)) * (1 if q[i] < 1 or i == 2 else 0)
        if p > .02: b += g(f'<rect x="-186" y="-216" width="372" height="432" rx="40" fill="{GOLD if q[i]>.5 else "#e3cfa0"}"/><clipPath id="s{i}"><rect x="-170" y="-200" width="340" height="400" rx="28"/></clipPath><g clip-path="url(#s{i})"><rect x="-170" y="-200" width="340" height="400" fill="#fff8ea"/>' + (f'<g opacity="{q[i]:.2f}">{season(i, t)}</g>' if q[i] > 0 else '') + '</g>', x, y, p * (.96 + .06 * q[i]))
    im = over(im, b)
    for i, x in enumerate(X):
        if q[i] < 1: T(im, str(i + 1), x, 320, int(150 * min(1, pop(t, at(1504, 0) + .1 + i * D_(1504, 0) * .24)) + 6), 1 - q[i], '#c98f22')
        T(im, ('פֶּסַח', 'שָׁבוּעוֹת', 'סֻכּוֹת')[i], x, 618, 66, q[i], BROWN_)
    return im
CROWD = [GRAN, GIRL, DAD, BOY] + WORK + [who('#c77fa0', '#f4e3c2', 'scarf', '#f4e3c2', '#c98553', sh=164), who('#5f9a8a', '#f4e3c2', 'scarf', '#dce6ea', '#e0a878', sh=160, n=1.), who('#8a6fb0', '#f4c95d', 'long', '#3a2418', '#b9794a', sh=158, n=2.)]
def b_ways(t):
    a = t - at(1504, 2); z = mix(1.0, 1.1, ez(a, -.3, 5)); im = view('ways', .5, .6, z); tf, k = win(.5, .6, z); P = []
    for j, R in enumerate(ROADS):
        for i in range(6): u = ((i / 6 + j * .13 + a * .045) % 1) * .93; x, y = way(R, u); P.append((y, x, i * 7 + j * 5, u, way(R, u + .02)[0] < x))
    b = ''
    for y, x, i, u, f in sorted(P): X, Y = tf(x, y); s = mix(.13, .5, cl((y - 440) / 440)) * k; b += (g(donkey(t + i, t * 1.2 + i * .3), X, Y, s, -1 if f else 1) if i % 9 == 4 else g(folk(t + i, {**CROWD[i % len(CROWD)], 'sh': 170} if u > .7 else CROWD[i % len(CROWD)], walk=t * 1.3 + i * .37, look=.4, sing=.4 * (i % 3 == 0), near=(30, -196) if i % 5 == 0 else None, held=lulav(1.2, t) if i % 5 == 0 else ''), X, Y, s, -1 if f else 1)) + ''
    x, y = tf(655 + 290 * .52, 374); im = over(im, b + sparks(t, [(x + p * .27 * k, y + q * .27 * k) for p, q in SHOW[:6]], .6) + notes(t, *tf(340, 640), 300, 160, 4, .8 * ez(a, 3, 4)) + notes(t + 1, *tf(1260, 640), 300, 160, 4, .8 * ez(a, 3, 4))); return mark(im)
def b_sing(t):
    a = t - at(1504, 4); e = D_(1504, 4); bite = ez(a, e * .6, e + .8); see = a > e + 1.1; w = a * 1.05; y, s = 676, 1.55; im = view('road', .3 + .085 * a, 1, 1.05); m = lambda i: .35 + .65 * abs(sin(t * 5 + i))
    b = who_(t, GRAN, 130, y - 10, s, walk=w, near=(46, -96), held=STICK, sing=m(0), look=.7) + ridden(t, 470, y - 4, s * .95, walk=w * .9, kid=dict(sing=m(1), near=(34, -96 + 14 * sin(t * 8)), far=(-26, -96 - 14 * sin(t * 8))), chew=bite * (a < e + 2.6), down=.1 * sin(pi * cl((a - e * .5) / 2)))
    b += who_(t, GIRL, 812, y + 8, s * 1.05, walk=w * 1.25, near=(30, -92), far=(-46, -136), both=0, heldfar=lulav(1.15, t, .85 * bite), sing=0 if see else m(2), look=-.95 if see else .6, mood=.5) + who_(t, DAD, 1090, y - 6, s, walk=w + .1, near=(52, -150 + 12 * sin(t * 8)), far=(-46, -140 - 12 * sin(t * 8)), sing=m(3), look=.6)
    if see: b += f'<path d="M{880} {330}v-34" stroke="#d2452f" stroke-width="11" {OUT}/><circle cx="880" cy="352" r="7" fill="#d2452f"/>'
    return over(im, notes(t, 640, 330, 1100, 230, 9) + b)
def b_arrive(t):
    a = t - at(1505, 0); z = 1.05 + .03 * a; im = view('steps', .5, .4, z); tf, k = win(.5, .4, z); up = a * 1.0
    P = [(DAD, 560, 0, dict(near=(25, -168), far=(-25, -168))), (GRAN, 700, .4, {}), (GIRL, 840, .7, dict(near=(44, -138), far=(-44, -138)))]; b = ''
    for c, x, d, h in P: X, Y = tf(x, 868 - 26 * a); b += who_(t, c, X, Y, 1.12 * k, back=1, walk=up + d, **h); b += g(folk(t, BOY, back=1, low='ride', near=(40, -112)), X, Y - 168 * 1.12 * k, 1.05 * k) if c is DAD else ''
    x, y = tf(800, 446); return mark(over(im, sparks(t, [(x + p * .78 * k, y + q * .78 * k) for p, q in SHOW], 1.1) + seated(t, tf, k, .4) + b), x=170)
PARAPET = courses(960, 480, 320, [80, 80, 80], 190, 31) + '<path d="M946 460H1290V486H946Z" fill="#fbf4e2" stroke="#b39c68" stroke-width="3"/>'      # the donkey waits behind it
def b_hear(t):
    a = t - at(1505, 0) - D_(1505, 0) * .5; im = view('court', .1, .9, 1.35).filter(BLUR)
    b = g(donkey(t, ears=-.3 + .5 * abs(sin(t * 5)), pack=0), 1225, 722, 1.5, -1) + PARAPET
    im = over(im, b + who_(t, GIRL, 380, 900, 3.4, near=(37, -146), look=.35, gaze=-1.5, sing=.35, both=1) + who_(t, BOY, 730, 880, 3.2, -1, near=(34, -117), look=.2, gaze=-1.5, sing=.2, both=1)); return mark(over(im, ''.join(f'<path d="M{x+f*r*.5:.0f} {y-r*.6:.0f}A{r} {r} 0 0 {1 if f>0 else 0} {x+f*r*.5:.0f} {y+r*.6:.0f}" stroke="#c98f22" stroke-width="9" fill="none" {OUT} opacity="{.9-.5*((t*1.6+i*.33)%1):.2f}"/>' for f, x, y in ((1, 560, 330), ) for i, r in enumerate((34, 62, 90))))) 
ROWS = [(2, 5, 0), (6, 6, .5)]
def seated(t, tf, k, sing=1., band=None):
    """The Levites on the steps: two rows of singers, then the instruments and the trumpets on both sides. band tells how strongly each instrument sounds."""
    b = ''; band = band or (lambda n: .25 + .25 * sin(t * 5))
    for r, n, d in ROWS:
        for i in range(n): X, Y = tf(*tread(r, (i - (n - 1) / 2) * (.24 if r == 2 else .2))); c = LEV[(i * 2 + r) % 6]; b += shadow(X, Y, 30 * k) + g(folk(t + i * .1, c, sing=sing * (.3 + .7 * abs(sin(t * 3.7 + i * .5))), near=(24, -88), far=(-6, -84), both=1, look=.5 * (1 if i < n / 2 else -1) * .5, lean=2.5 * sin(t * 3.7), shut=1 if (i + r) % 4 == 1 and sing > .3 else None), X, Y, .62 * k)
    for n, x, f, c in (('harp', -.62, 1, None), ('lyre', -.36, 1, None), ('cymbals', -.1, 1, None), ('cymbals', .13, -1, LEV[5]), ('lyre', .38, -1, LEV[4]), ('harp', .64, -1, LEV[2])): X, Y = tf(*tread(12, x)); b += shadow(X, Y, 40 * k) + g(player(t + (f < 0) * .2, n, band(n), c, sing=.4 * sing * abs(sin(t * 3.7 + x)), sway=2 * sin(t * 3.7)), X, Y, .78 * k, f)
    for x, f, c in ((-.98, 1, PRIEST[0]), (.98, -1, PRIEST[1])): X, Y = tf(*tread(9, x)); b += shadow(X, Y, 40 * k) + g(player(t, 'trumpet', band('trumpet'), c), X, Y, .78 * k, f)
    return b
def b_choir(t):
    a = t - at(1505, 1); z = mix(1.12, 1.3, ez(a, -.3, 4)); im = view('steps', .5, .55, z); tf, k = win(.5, .55, z); im = over(im, seated(t, tf, k) + notes(t, 640, 250, 1000, 200, 8)); return mark(im)
LABEL = {'harp': 'נֵבֶל', 'lyre': 'כִּנּוֹר', 'cymbals': 'מְצִלְתַּיִם'}
def b_three(t):
    a = t - at(1505, 2); L = D_(1505, 2); im = view('steps', .5, .75, 1.7); im = Image.blend(im, Image.new('RGB', (W, H), '#fff3d6'), .25); b = ''; T_ = []
    for n, x, u in (('harp', 1010, .1), ('lyre', 640, .42), ('cymbals', 260, .72)):
        s0 = at(1505, 2) + L * u; p = ez(t, s0 - .25, s0 + .2); on = p * abs(sin((t - s0) * 5.5)) ** .5 if t > s0 else 0; b += (f'<ellipse cx="{x+(60 if n=="harp" else 0)*-1}" cy="430" rx="200" ry="270" fill="#fff3a0" opacity="{.6*p:.2f}"/>' if p > .02 else '') + shadow(x, 668, 90) + g(player(t, n, on, sing=.4 * p), x - (50 if n == 'harp' else 0), 668 - 14 * p, mix(1.72, 1.95, p)); T_.append((n, x, p))
    im = over(im, b + notes(t, 640, 300, 1100, 230, 7, ez(a, .3, 1)))
    for n, x, p in T_: T(im, LABEL[n], x, 84, 66, p, BROWN_)
    return mark(im)
def b_trump(t):
    a = t - at(1505, 3); on = ez(a, .2, .5); im = view('steps', .5, .0, 1.25); b = ''
    for x, f, c in ((380, -1, PRIEST[0]), (900, 1, PRIEST[1])):
        mx, my = x + f * 420, 236; b += shadow(x, 690, 110) + g(player(t, 'trumpet', on * (.7 + .3 * sin(t * 9)), c), x, 700, 2.05, f) + ''.join(f'<path d="M{mx+f*r*.2:.0f} {my-r:.0f}Q{mx+f*r*1.1:.0f} {my-r*.4:.0f} {mx+f*r*.9:.0f} {my+r*.45:.0f}" stroke="#c98f22" stroke-width="9" fill="none" {OUT} opacity="{on*(1-((t*1.5+i*.33)%1)):.2f}"/>' for i in range(3) for r in (24 + 70 * ((t * 1.5 + i * .33) % 1),))
    im = over(im, b); T(im, 'חֲצוֹצְרוֹת', 640, 80, 74, ez(a, .3, .7), BROWN_); return mark(im, x=640)
def b_dance(t):
    """The high point: the family feels the beat of the Levites' tune."""
    a = t - AT['song']; u = a / BEAT; w = sin(pi * u); hop = abs(w) * 20; im = view('steps', .5, .9, 1.55); im = Image.blend(im, Image.new('RGB', (W, H), '#ffe9b8'), .3)
    clap = lambda c, k=1.: dict(near=(8 + 13 * abs(w) * k, -c['sh'] * .72), far=(-6 - 13 * abs(w) * k, -c['sh'] * .72), both=1)
    b = g(donkey(t, ears=.45 * w, bray=.35 * max(0, w), pack=0), 1220, 722 - 8 * abs(w), 1.5, -1) + PARAPET + who_(t, GRAN, 190, 690, 1.95, **clap(GRAN), lean=3 * w, look=.5, sing=.3)
    kid = g(folk(t, BOY, low='ride', back=0, look=.2, sing=.8, near=(12 + 14 * abs(w), -84), far=(-6 - 14 * abs(w), -84), both=1), 6 * w, -224, .95); feet = ''.join(line([(k * 15, -188), (k * 20, -146)], BOY['skin'], 14) + f'<path d="M{k*20-10} -136q0 -12 10 -12t11 12Z" fill="{BOY["shoe"]}"/>' for k in (-1, 1))
    b += shadow(470, 700, 90) + g(f'<g transform="rotate({-3*w:.1f})">' + kid + folk(t, DAD, near=(27, -152), far=(-27, -152), look=.3, sing=.5, both=1, mid=feet) + '</g>', 470, 700, 1.62)
    b += shadow(765, 706, 90 - hop) + g(folk(t, GIRL, near=(38 + 20 * w, -164), far=(-34 + 20 * w, -92), look=.25 * w, sing=.6, lean=5 * w, both=1), 765, 706 - hop, 2.35); return mark(over(im, notes(t, 640, 320, 1150, 280, 9) + b))
def b_band(t):
    a = t - AT['song']; z = mix(1.3, 1.12, ez(a, 2, 5)); im = view('steps', .5, mix(.6, .5, ez(a, 2, 5)), z); tf, k = win(.5, mix(.6, .5, ez(a, 2, 5)), z); w = sin(pi * a / BEAT); fin = ez(a, 4.1, 4.5); rays = ''.join(f'<path d="M0 0L-60 -900H60Z" fill="#fff3a0" opacity="{.26*fin:.2f}" transform="rotate({i*24+t*9:.1f})"/>' for i in range(15))
    x, y = tf(800, 446); b = g(rays, x, y - 200) + g(bayit(), x, y, .78 * k) + sparks(t, [(x + p * .78 * k, y + q * .78 * k) for p, q in SHOW], 1.3) + notes(t, 640, 330, 1200, 280, 10) + seated(t, tf, k, .8, lambda n: tune(t, n)) + ''.join(g(dove(t + i * .6), -80 + (a - 2) * 300 - i * 110, 150 + 40 * (i % 3) + 16 * sin(t * 2 + i), .55) for i in range(5))
    for c, X, s, h in ((GRAN, 250, 1.35, dict(near=(30, -170 + 8 * w), far=(-30, -170 - 8 * w))), (GIRL, 400, 1.45, dict(near=(40 + 18 * w, -170), far=(-46 + 18 * w, -160))), (DAD, 900, 1.35, dict(near=(25, -168), far=(-25, -168)))): b += g(folk(t, c, back=1, lean=3 * w, **h), X, 760, s) + (g(folk(t, BOY, back=1, low='ride', near=(42, -120 + 10 * w), far=(-42, -120 - 10 * w)), X, 760 - 168 * s, 1.25) if c is DAD else '')
    im = over(im, b); return mark(im, s='מוּזִיקָה וְצִיּוּר לְהַמְחָשָׁה', x=1010)
def flame(t, i, s=1., o=1.): return g(f'<circle cy="-20" r="46" fill="#ffd36b" opacity=".22"/><circle cy="-20" r="28" fill="#ffe08a" opacity=".4"/><path d="M-10 0C-20 -18 -4 -28 {3*sin(t*9+i*2):.1f} -50C6 -30 20 -18 10 0Z" fill="#ff9d2e"/><path d="M-5 -1C-9 -12 0 -18 {2*sin(t*9+i*2):.1f} -30C3 -18 9 -11 5 -1Z" fill="#fff3a0"/>', 0, 0, s, o=o) if s > .02 else ''
def menorah(t=0., lit=(1,) * 7, c=GOLD, d=GOLDD, hi='#ffe9a3', flat=0):
    """Seven branches on a stand, about 420 tall and 340 wide; 0,0 is the middle of its foot. lit: the size of each flame, from left to right."""
    b = f'<path d="M-92 0V-20H92V0ZM-70 -20V-38H70V-20ZM-46 -38V-54H46V-38Z" fill="{c}" stroke="{d}" stroke-width="3"/><path d="M-26 -54C-10 -70 -9 -84 -9 -100H9C9 -84 10 -70 26 -54Z" fill="{c}"/>'
    b += ''.join(f'<path d="M{-R} -336A{R} {R*1.16:.0f} 0 0 0 {R} -336" stroke="{d}" stroke-width="19" fill="none"/><path d="M{-R} -336A{R} {R*1.16:.0f} 0 0 0 {R} -336" stroke="{c}" stroke-width="14" fill="none"/>' + ('' if flat else f'<path d="M{-R-3} -330A{R+3} {R*1.16+3:.0f} 0 0 0 {-R*.5:.0f} {-336+R*1.03:.0f}" stroke="{hi}" stroke-width="4" fill="none" {OUT} opacity=".8"/>') for R in (150, 100, 50)) + f'<path d="M0 -60V-336" stroke="{d}" stroke-width="19"/><path d="M0 -58V-336" stroke="{c}" stroke-width="14"/>'
    if not flat: b += ''.join(f'<ellipse cx="0" cy="{y}" rx="16" ry="9" fill="{c}" stroke="{d}" stroke-width="2.5"/>' for y in (-104, -162, -220, -278)) + ''.join(f'<circle cx="{R*cos(q):.0f}" cy="{-336+R*1.16*sin(q):.0f}" r="11.5" fill="{c}" stroke="{d}" stroke-width="2.5"/>' for R in (150, 100, 50) for q in ((pi * .22, pi * .78) if R > 50 else ()))
    b += ''.join(f'<path d="M{x-21} -352H{x+21}C{x+18} -334 {x+8} -328 {x} -328S{x-18} -334 {x-21} -352Z" fill="{c}" stroke="{d}" stroke-width="2.5"/>' for x in range(-150, 151, 50)); return b + ''.join(g(flame(t, i, v), x, -352) for i, (x, v) in enumerate(zip(range(-150, 151, 50), lit)))
def b_menorah(t):
    a = t - at(1506, 0); t1 = at(1506, 1); span = D_(1506, 1) + 1.7; lit = [pop(t, t1 + .1 + i * span / 7) for i in range(7)]; n = sum(min(1, v) for v in lit) / 7; z = mix(1.0, 1.16, ez(a, 0, 5)); im = view('holy', .5, .75, z); dark = .5 * (1 - n)
    im = Image.blend(im, Image.new('RGB', (W, H), '#1d1017'), dark); y, s = 672, 1.42; r = 1 + .02 * sin(t * 8); warm = ez(t, at(1506, 2) - .2, at(1506, 2) + .8)
    b = ''.join(f'<ellipse cx="640" cy="180" rx="{R*r*(1+.25*warm):.0f}" ry="{R*.72*r*(1+.25*warm):.0f}" fill="#ffb84a" opacity="{v*n:.3f}"/>' for R, v in ((640, .10), (470, .12), (320, .14))) + '<path d="M430 690H850V716H430ZM470 664H810V692H470Z" fill="#e9dab3" stroke="#a98f58" stroke-width="3"/>' + g(menorah(t, lit), 640, y - 6, s)
    b += sparks(t, ((640, 420), (500, 300), (780, 300), (430, 250), (850, 250), (640, 590)), .9 * n) + (''.join(f'<circle cx="{640+420*sin(i*2.4+t*.2):.0f}" cy="{600-((t*26+i*53)%560):.0f}" r="{2+i%3}" fill="#ffe08a" opacity="{.7*warm*sin(pi*((t*26+i*53)%560)/560):.2f}"/>' for i in range(22)) if warm else ''); im = over(im, b); k = sum(v > .1 for v in lit)
    if k: p = lit[k - 1]; im = over(im, g(f'<circle r="66" fill="#fff8ea" stroke="{GOLDD}" stroke-width="8"/>', 1100, 330)); T(im, str(k), 1100, 326, int(70 * min(1.15, .5 + .5 * p)), 1, BROWN_)
    return mark(im, x=170)
def branch(t, k, c='#7fa86a'):
    """An olive branch that grows from its foot; k 0..1."""
    P = [(0, 0), (34, -60), (56, -130), (58, -206), (40, -280)]; o = ''; q = [spline(P, u / 20 * k) for u in range(21)]; o += line(q, '#7a6248', 7)
    for i in range(9):
        u = (i + 1) / 10
        if k > u: x, y = spline(P, u); p = cl((k - u) * 6); o += ''.join(g(f'<path d="M0 0C14 -14 42 -16 60 -4C42 10 16 10 0 0Z" fill="{hexmix(c, "#ffffff", .18*(i%2))}"/>', x, y, p, rot=r) for r in (-22 - i * 6, -142 - i * 5)) + (g('<ellipse rx="8" ry="11" fill="#5f6f3f"/>', x + 14, y + 12, p) if i % 3 == 1 else '')
    return o
def emblem(t, k=1., lit=1): return f'<circle r="250" fill="#f7efda"/><circle r="250" fill="none" stroke="{GOLD}" stroke-width="12"/><circle r="230" fill="#3f73a8"/>' + g(menorah(t, (0,) * 7, '#fff8e6', '#d9c48f', flat=1), 0, 168, .86) + g(branch(t, k), 86, 176, 1.14) + g(branch(t, k), -86, 176, 1.14, -1)
def b_emblem(t):
    a = t - at(1506, 3); q = ez(a, .3, D_(1506, 3)); im = view('sky', .5, .1); w = sin(t * 3)
    b = ''.join(f'<path d="M0 0L-46 -900H46Z" fill="#fff" opacity=".25" transform="translate(640 330) rotate({i*30+t*7:.1f})"/>' for i in range(12)) + g(emblem(t, q), 640, 330, 1.18 * min(1, pop(t, at(1506, 3) - .3) + .001)) + who_(t, GIRL2, 210, 690, 1.95, near=(46, -148 + 5 * w), look=.8, sing=.3) + who_(t, BOY2, 1080, 690, 2.0, -1, near=(46, -118 + 5 * w), look=.8, sing=.3); return over(im, b)
def ashen(im, q): return Image.blend(im, Image.blend(im.convert('L').convert('RGB'), Image.new('RGB', im.size, '#8d97a3'), .3), q)
def b_fade(t):
    a = t - at(1507, 0); q = ez(a, .3, D_(1507, 0) + .8); go = ez(t, at(1507, 1) + .5, at(1507, 1) + D_(1507, 1) + 1.3); z = 1.12 + .02 * a; im = view('zion', .62, .3, z)
    if go > 0: im = Image.blend(im, view('zion0', .62, .3, z), go)
    im = ashen(im, .85 * q); tf, k = win(.62, .3, z); x, y = tf(940, 420); mist = sin(pi * cl(go * .92)); b = ''.join(g(cloud(0, 0, 1).replace('#fff', '#b9c1c9'), mix(-260, 170 + i * 300, q) + 14 * sin(t * .6 + i), 90 + 46 * (i % 2), 1.7 + .3 * (i % 3), o=.9 * q) for i in range(5))
    b += ''.join(f'<ellipse cx="{x+(i-4)*74*k+20*sin(t+i):.0f}" cy="{y-60*k+30*(i%3)*k:.0f}" rx="{120*k:.0f}" ry="{44*k:.0f}" fill="#dfe3e4" opacity="{.42*mist:.2f}"/>' for i in range(9)) + ''.join(f'<circle cx="{x+((i*61)%300-150)*k:.0f}" cy="{y-(30+(t*46+i*47)%330)*k:.0f}" r="{2.5+i%3}" fill="#ffe9a3" opacity="{mist*sin(pi*((t*46+i*47)%330)/330):.2f}"/>' for i in range(24)); return mark(over(im, b), 1 - go)
def b_stone(t):
    a = t - at(1507, 2); im = view('quiet', .5, .8, 1.1 + .015 * a); gr = ez(a, .8, 2.6); f = f'<path d="M0 0Q-4 {-34*gr:.0f} 2 {-64*gr:.0f}" stroke="#5f8f45" stroke-width="7" fill="none" {OUT}/><path d="M-1 {-24*gr:.0f}q-22 -14 -34 -4q14 14 34 4ZM1 {-36*gr:.0f}q22 -14 34 -4q-14 14 -34 4Z" fill="#7dae57" opacity="{gr:.2f}"/>' + (g(''.join(f'<ellipse cy="-13" rx="8" ry="13" fill="#e0566b" transform="rotate({i*72+6*sin(t*2):.0f})"/>' for i in range(5)) + '<circle r="7" fill="#ffc93f"/>', 2, -66 * gr, 1.15 * ez(a, 1.8, 2.6)) if a > 1.8 else '')
    b = shadow(620, 640, 330) + ashlar(330, 408, 560, 228, '#d9d2bb', '#c2b999', '#94896a') + '<path d="M360 440l40 22l-10 30M820 600l-36 -14" stroke="#a59a7a" stroke-width="5" fill="none"/>' + ''.join(f'<path d="M{x} 646q-10 -30 -24 -36M{x} 646q0 -36 4 -46M{x} 646q10 -26 24 -32" stroke="#8a9a5f" stroke-width="6" fill="none" {OUT}/>' for x in (310, 560, 900, 960)) + g(f, 760, 652, 1.5) + g(perched(t), 470, 412, 1.5)
    b += ''.join(f'<path d="M{(i*137+a*20)%1300:.0f} {(i*89+a*330)%760-30:.0f}l-4 20" stroke="#eef4f7" stroke-width="4" {OUT} opacity="{.7*(1-ez(a,1.4,2.6)):.2f}"/>' for i in range(26)); return over(im, b)
def b_tell(t):
    a = t - at(1507, 3); q = ez(t, at(1507, 4) + .1, at(1507, 4) + .9); hand = (62 + 8 * sin(t * 3), -122 + 10 * sin(t * 2.2)); talk = .15 + .5 * abs(sin(t * 6)) * (a % 1.9 < 1.5); im = Image.blend(view('evening', .5, 1), view('room', .2, 1), q); y = 676
    seat = lambda s: ashlar(258, y - 108, 150, 106, '#c9a88a', '#a98a70', '#7a5f50') if s else f'<path d="M190 {y-300}C190 {y-350} 270 {y-350} 276 {y-300}V{y-120}H430V{y-14}H190Z" fill="#c98343"/><path d="M276 {y-140}H420C444 {y-140} 444 {y-96} 420 {y-96}H276Z" fill="#e0a052"/><path d="M206 {y-14}v14M414 {y-14}v14" stroke="#7a4a20" stroke-width="12"/>'
    def set_(new):
        G_, Q, B_ = (GRAN2, GIRL2, BOY2) if new else (GRAN, GIRL, BOY); lamp = f'<path d="M-30 0C-34 -22 30 -26 44 -10L30 0Z" fill="#c8693d"/>' + g(flame(t, 1, .9), 40, -10) if not new else ''
        return seat(not new) + shadow(340, y, 120) + g(folk(t, G_, low='sit', near=hand, look=.8, sing=talk), 330, y, 1.8) + shadow(640, y + 14, 90) + g(folk(t, Q, low='floor', look=-.7, gaze=-1, sing=.15, near=(26, -44)), 640, y + 14, 1.9, 1) + shadow(830, y + 6, 80) + g(folk(t, B_, low='floor', look=-.7, gaze=-1.4, sing=.3 * (sin(t * 1.4) > .3)), 830, y + 6, 1.95) + g(lamp, 505, y + 18, 1.3)
    r = 1 + .015 * sin(t * 2); cl_ = ''.join(f'<ellipse cx="{x}" cy="{yy}" rx="{rx*r:.0f}" ry="{ry*r:.0f}" fill="#fff8e6"/>' for x, yy, rx, ry in ((0, 0, 210, 150), (-150, 30, 110, 90), (150, 26, 116, 94), (-80, -84, 120, 80), (84, -88, 126, 82))) + ''.join(f'<circle cx="{x}" cy="{yy}" r="{R}" fill="#fff8e6"/>' for x, yy, R in ((-228, 128, 24), (-290, 158, 15))) + '<ellipse rx="190" ry="130" fill="#ffe9a8" opacity=".8"/>' + bayit(0, 124, .5) + sparks(t, [(p * .5, 124 + v * .5) for p, v in SHOW], .8)
    im = over(im, (f'<g opacity="{1-q:.2f}">{set_(0)}</g>' if q < 1 else '') + (f'<g opacity="{q:.2f}">{set_(1)}</g>' if q > 0 else '') + g(cl_, 800, 220, .98 * min(1, pop(t, at(1507, 3) + .3) + .001))); return mark(im)
def b_left(t):
    a = t - at(1508, 0); q = 1 - ez(a, .1, 1.3); z = mix(1.12, 1.75, ez(a, .3, 2.6)); im = ashen(view('zion0', .5, .52, z), .85 * q); tf, k = win(.5, .52, z); x, y = tf(620, 494); w, h = 300 * k, 66 * k; p = ez(a, 1.5, 2.1); pu = .5 + .5 * sin(t * 4)
    b = f'<rect x="{x-6:.0f}" y="{y-8:.0f}" width="{w+12:.0f}" height="{h+14:.0f}" rx="12" fill="#fff3a0" fill-opacity="{(.18+.16*pu)*p:.2f}" stroke="#ffc93f" stroke-width="11" opacity="{p:.2f}"/>' + sparks(t, ((x, y), (x + w, y), (x + w * .5, y - 6), (x + w * .3, y + h)), 1.3 * p) + g(dove(t), 200 + a * 210, 210 + 20 * sin(t * 2), .75); return over(im, b)
MEN = [who('#3a3f4f', '#ffffff', 'hat', '#3a2418', '#e8b98f', sh=178, mantle='#2b2e38', beard='#5b3a22', belt=None), who('#4f86c6', '#ffffff', 'kippah', '#5b3a22', '#e0a878', hem=80, hw=30, legs='#4a4f5f', shoe='#5b3a22', n=1.), who('#ffffff', '#c98f22', 'kippah', '#241a17', '#6f4427', hem=30, hw=36, belt=None, n=2.), who('#e9a03b', '#ffffff', 'hat', '#c98a3a', '#f2c49b', hem=80, hw=30, legs='#7a6248', mantle='#f3e2b8', shoe='#8a5a33', n=3.)]
WOM = [who('#c77fa0', '#ffffff', 'scarf', '#e9e2f4', '#e0a878', sh=162, belt=None, n=.5), who('#ffffff', '#3f8f4b', 'scarf', '#ffffff', '#6f4427', sh=166, belt=None, n=1.5), who('#3f8f8a', '#f4e3c2', 'long', '#c98a3a', '#f7d3b0', sh=164, belt=None, n=2.5), who('#d9693f', '#f4e3c2', 'long', '#241a17', '#f0c79a', sh=158, hem=30, hw=40, belt=None, n=3.5)]
PAIR = [{**BOY2, 'hair': 'kippah', 'trim': '#3f73a8', 'n': .8}, {**GIRL2, 'robe': '#c8483f', 'n': 1.9}]
def pray(t, c, i): return [dict(near=(c['sw'] + 34, -c['sh'] * 1.12), far=(-c['sw'] - 34, -c['sh'] * 1.12)), dict(), dict(near=(c['sw'] + 34, -c['sh'] * 1.1)), dict(far=(-c['sw'] - 34, -c['sh'] * 1.1))][i % 4]
def tucked(pts, k): return ''.join(g(f'<path d="M-9 -5L8 -7L10 4L-7 6Z" fill="{("#ffffff", "#fff3c4", "#e8f3fb")[i%3]}" stroke="#c9b27c" stroke-width="1.2"/>', x, y, k * (1 + .2 * (i % 3)), rot=(i * 47) % 60 - 30) for i, (x, y) in enumerate(pts))
NOTES_ = [(x, y) for i in range(13) for x, y in (((i * 131 + 40) % 1600, 426 if i % 2 else 544), ((i * 193 + 90) % 1600, 662))]
def b_kotel(t):
    a = t - at(1508, 1); v = mix(.05, 1., ez(a, -.4, 2.6)); z = 1.12; im = view('kotel', .5, v, z); tf, k = win(.5, v, z); b = tucked([tf(*p) for p in NOTES_], .7)
    P = [(MEN[0], 236), (PAIR[0], 322), (MEN[1], 410), (MEN[2], 520), (MEN[3], 650), (WOM[0], 900), (WOM[1], 1030), (PAIR[1], 1110), (WOM[2], 1210), (WOM[3], 1350)]
    for i, (c, x) in enumerate(P): X, Y = tf(x, 800 + 14 * (i % 3)); b += who_(t + i, c, X, Y, 1.0 * k, back=1, nod=3 * sin(t * 1.3 + i) * (i % 2), **pray(t, c, i))
    b += ''.join(g(dove(t + i * .8), 1360 - a * 190 + i * 160, 236 + 60 * i + 20 * sin(t * 1.7 + i), .62, -1) for i in range(3)) + g(perched(t), *tf(1420, 308), 1.0); im = over(im, b); T(im, 'הַכֹּתֶל הַמַּעֲרָבִי', 640, 96, 76, ez(a, .3, .7), BROWN_); return im
def b_people(t):
    a = t - at(1508, 2); z = 1.3 + .02 * a; im = view('kotel', .5, 1, z); tf, k = win(.5, 1, z); b = tucked([tf(*p) for p in NOTES_], .8)
    for i, (c, x0, x1) in enumerate(((MEN[2], -80, 320), (MEN[3], -260, 480), (MEN[1], -160, 160), (WOM[1], 1360, 960), (WOM[3], 1540, 1120), (WOM[2], 1430, 800))):
        e = 2.2 + .3 * (i % 3); u = ez(a, -.5, e); go = a < e - .15; f = 1 if x1 > x0 else -1; x = mix(x0, x1, u); y = 660 + 18 * (i % 3); b += who_(t + i, c, x, y, 1.55, f, walk=x / 190 * f if go else None, near=None if go else WAVE(t, c, i) if i % 3 == 0 else None, look=.6 if go else .1, sing=.3 * (i % 2))
    kids = who_(t, PAIR[0], mix(-20, 640, ez(a, -.4, 2.4)), 696, 1.6, walk=a * 1.5 if a < 2.2 else None, look=.5); return over(im, b + kids + g(dove(t), 1300 - a * 250, 170 + 20 * sin(t * 2), .7, -1))
def b_note(t):
    a = t - at(1508, 3); z = 1.12; im = view('near', .3, .52, z); tf, k = win(.3, .52, z); q = ez(a, .3, D_(1508, 3) * .8); cx, cy = tf(800, 579); X, s = cx - 160, 2.5; Y = 742 - 10 * q; c = {**GIRL2, 'hem': 50}; hand = (mix(34, (cx - X) / s - 6, q), mix(-96, (cy - Y) / s + 6, q)); back = ez(a, D_(1508, 3) + .5, D_(1508, 3) + 1.1); hand = (mix(hand[0], 44, back), mix(hand[1], -112, back))
    pap = '<path d="M-10 -12L12 -14L14 3L-8 5Z" fill="#fff" stroke="#c9b27c" stroke-width="1.5"/>'; pts = [tf(*p) for p in ((560, 262), (630, 264), (980, 260), (1130, 263), (420, 578), (900, 581), (960, 579), (1190, 581), (466, 330), (466, 470), (330, 581))]
    b = tucked(pts, 1.9) + (g(pap, cx + 6, cy - 2, 1.6 * 1.2) if back > 0 else '') + g(perched(t), *tf(1080, 262), 1.9, -1) + who_(t, GRAN2, 260, 770, 2.15, look=.7, near=(30, -98), far=(-8, -92), both=1) + who_(t, c, X, Y, s, near=hand, held=pap if back == 0 else '', look=.75, gaze=-1.6 * q, sing=.12); return over(im, b)
def b_wish(t):
    a = t - at(1509, 0); im = view('kotel', .35, .8, 1.5).filter(BLUR); w = ez(t, at(1509, 1) - .1, at(1509, 1) + .4); fold = ez(t, at(1509, 1) + D_(1509, 1) + .1, at(1509, 1) + D_(1509, 1) + 1.3); rise = ez(t, at(1509, 1) + D_(1509, 1) + 1.0, at(1509, 2) - .1); p = pop(t, at(1509, 0) + .3)
    th = '<path d="M0 -120C70 -170 200 -150 226 -80C320 -80 350 30 280 76C280 150 160 176 100 132C40 180 -80 160 -100 96C-190 90 -210 -20 -130 -60C-120 -130 -40 -150 0 -120Z" fill="#fff" opacity=".95"/><circle cx="-150" cy="140" r="22" fill="#fff" opacity=".95"/><circle cx="-196" cy="176" r="13" fill="#fff" opacity=".95"/>' + g(heart(), 60, 6 - 5 * sin(t * 4), 1.25 + .1 * sin(t * 5)) + g(SMILE, -60, -4, .62, rot=8 * sin(t * 2)) + g('<path d="M-34 0C-20 -30 20 -30 34 0" stroke="#d2452f" stroke-width="8" fill="none"/><path d="M-26 2C-14 -20 14 -20 26 2" stroke="#ffc93f" stroke-width="8" fill="none"/><path d="M-18 4C-8 -10 8 -10 18 4" stroke="#4fb3d9" stroke-width="8" fill="none"/>', 186, 12, 1.4)
    nx, ny = mix(560, 720, rise), mix(486, -80, rise); im = over(im, f'<circle cx="{nx:.0f}" cy="{ny:.0f}" r="{190+14*sin(t*4):.0f}" fill="#fff3a0" opacity="{.6*w:.2f}"/>' + who_(t, GIRL2, 400, 912, 3.6, near=(43, -112), far=(20, -104), look=.45, gaze=-1.8 if fold < .5 else -2.4, sing=.25 + .4 * fold, both=1) + who_(t, BOY2, 1080, 900, 3.0, -1, near=(6, -70), look=.6, gaze=-1.5, sing=.5 * fold) + (g(th, 800, 200, .95 * p * (1 - .98 * ez(fold, 0, .35)), o=1 - ez(fold, 0, .35)) if fold < .34 and p > 0 else ''))
    return over(im, g(paper(t, fold, w), nx, ny, 1.5, rot=-8 * (1 - fold) - 14 * rise))
SMILE = '<circle r="52" fill="#ffc93f"/>' + ''.join(f'<path d="M0 -64V-80" stroke="#ffc93f" stroke-width="9" stroke-linecap="round" transform="rotate({i*30})"/>' for i in range(12)) + f'<circle cx="-17" cy="-8" r="6" fill="{K}"/><circle cx="17" cy="-8" r="6" fill="{K}"/><path d="M-20 12Q0 32 20 12" stroke="{K}" stroke-width="6" fill="none" {OUT}/>'
def paper(t, k, w=1.):
    """The note: k 0 is a sheet with a drawn heart, .5 is folded in two, 1 is a paper bird that flaps."""
    if k < .45: u = 1 - .9 * ez(k, .1, .45); return g(f'<path d="M-52 {-40*u:.1f}H52V{40*u:.1f}H-52Z" fill="#fff" stroke="#c9b27c" stroke-width="3"/>' + (f'<g transform="scale(1 {u:.2f})" opacity="{w:.2f}">{g(heart(), 0, 4, .62)}</g>' if u > .2 else ''), 0, 0)
    q = ez(k, .45, 1); f = sin(t * 7) * q; wy = -58 * (.35 + .65 * f) * q
    return f'<path d="M-6 -4L{24*q-8:.0f} {wy*.9-6:.1f}L34 2Z" fill="#dfe8ef" stroke="#c3ccd6" stroke-width="2" {OUT}/><path d="M-60 {8-26*q:.0f}L-14 14L30 4L-10 -6Z" fill="#f4f7fa" stroke="#c3ccd6" stroke-width="2" {OUT}/><path d="M24 4L{40+20*q:.0f} {4-34*q:.0f}L{44+36*q:.0f} {4-24*q:.0f}L{46+16*q:.0f} {4-22*q:.0f}L34 12Z" fill="#fff" stroke="#c3ccd6" stroke-width="2" {OUT}/><path d="M-22 2L{-36*q-10:.0f} {wy*1.25-4:.1f}L26 4L0 16Z" fill="#fff" stroke="#c3ccd6" stroke-width="2" {OUT}/>' + g(heart(), -6, 4 + wy * .3, .22 * w)
DAD2 = {**DAD, 'robe': '#5c7fb0', 'trim': '#ffffff', 'hair': 'kippah', 'hairc': '#3a2418', 'mantle': None, 'belt': None, 'hem': 84, 'hw': 32, 'legs': '#4a4f5f'}
def b_bye(t):
    a = t - at(1509, 2); im = view('today', .35 + .03 * a, .7, 1.06); u = ez(a, -.4, END - at(1509, 2) - .4); x, y = mix(120, 1000, u), 250 - 24 * sin(pi * u * 1.1) + 14 * sin(t * 2.4); trail = ''.join(f'<circle cx="{x-60-i*30:.0f}" cy="{y+20+8*sin(t*3+i)+i*5:.0f}" r="{5-.4*i:.1f}" fill="#fff8d0" opacity="{.9-.09*i:.2f}"/>' for i in range(9))
    toy = g(donkey(t, pack=1), 4, 10, .22); b = '<path d="M0 668H1280V720H0Z" fill="#e9c793"/><path d="M0 662H1280V676H0Z" fill="#fbe9c4"/>'; hop = 12 * abs(sin(t * 5))
    f = who_(t, DAD2, 330, 700, 1.55, near=WAVE(t, DAD2), look=.3) + who_(t, GIRL2, 500, 704, 1.75, near=WAVE(t, GIRL2, 1), far=(-46, -146), look=.4, sing=.4) + g(folk(t, BOY2, near=(42, -136 + 8 * sin(t * 6)), held=toy, far=(-WAVE(t, BOY2, 2)[0], WAVE(t, BOY2)[1]), look=.3, sing=.5), 670, 704 - hop, 1.75) + who_(t, GRAN2, 875, 700, 1.55, near=WAVE(t, GRAN2, 3), look=-.1)
    im = over(im, trail + g(paper(t, 1), x, y, 1.25, rot=-6 + 6 * sin(t * 1.7)) + b + f); T(im, 'לְהִתְרָאוֹת!', 640, 84, 78, ez(a, .1, .6) * (1 - ez(t, at(1509, 3) - .3, at(1509, 3))), BROWN_); T(im, 'שָׁלוֹם מִירוּשָׁלַיִם!', 640, 84, 78, ez(t, at(1509, 3), at(1509, 3) + .4), BROWN_); return im
Z = .35
after = lambda k, i: at(k, i) + D_(k, i)
SHOTS = [(0, b_title), (at(1501, 0) - .3, b_hello), (at(1501, 1) - Z, b_wheel), (at(1501, 3) - Z, b_leave), (at(1501, 4) - Z, b_reveal), (at(1502, 0) - .4, b_bible), (at(1502, 2) - Z, b_gone), (at(1502, 3) - Z, b_back), (at(1503, 0) - .4, b_herod), (at(1503, 2) - Z, b_walls), (at(1503, 3) - Z, b_drag), (after(1503, 3) - .1, b_seesaw), (at(1503, 4) - Z, b_shine), (at(1504, 0) - .4, b_feasts), (at(1504, 2) - Z, b_ways), (at(1504, 4) - Z, b_sing), (at(1505, 0) - .4, b_arrive), (at(1505, 0) + D_(1505, 0) * .5, b_hear), (at(1505, 1) - Z, b_choir), (at(1505, 2) - Z, b_three), (at(1505, 3) - Z, b_trump), (AT['song'] - .2, b_dance), (AT['song'] + 7.6 * BEAT, b_band), (at(1506, 0) - .4, b_menorah), (at(1506, 3) - Z, b_emblem), (at(1507, 0) - .4, b_fade), (at(1507, 2) - Z, b_stone), (at(1507, 3) - Z, b_tell), (at(1508, 0) - .4, b_left), (at(1508, 1) - Z, b_kotel), (at(1508, 2) - Z, b_people), (at(1508, 3) - Z, b_note), (at(1509, 0) - .4, b_wish), (at(1509, 2) - Z, b_bye)]
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
# ---- pictures for the page
LEGEND = lambda x, y: f'<text x="{x}" y="{y}" direction="rtl" text-anchor="middle" font-family="Arial, sans-serif" font-size="26" font-weight="bold" fill="{BROWN_}" stroke="#fff" stroke-width="6" paint-order="stroke" stroke-linejoin="round">ציור להמחשה</text>'
SHORT = lambda s: re.sub(r'(\d+)\.0(?=\D)', r'\1', s)
TOOLS = {'harp': (-66, 1.5, .28), 'lyre': (-6, 1.62, .28), 'cymbals': (0, 1.6, .28), 'trumpet': (-104, 1.42, .28)}      # shift, size
def tool_picture(n, on):
    x, s, _ = TOOLS[n]; t = 1.0 if on else .5; ring_ = {'harp': (262, 120), 'lyre': (204, 96), 'cymbals': (200, 92), 'trumpet': (392, 112)}[n]
    air = ''.join(f'<path d="M{ring_[0]+cos(a)*r1:.0f} {ring_[1]+sin(a)*r1:.0f}L{ring_[0]+cos(a)*r2:.0f} {ring_[1]+sin(a)*r2:.0f}" stroke="#c98f22" stroke-width="9" {OUT}/>' for a, r1, r2 in ({'cymbals': [(-pi * v, 128, 156) for v in (.1, .24, .76, .9)]}.get(n, []))) if on else ''
    return alone(440, 440, shadow(220 + x, 428, 80) + g(player(t, n, on, sing=.55 * on), 220 + x, 426, s) + g(air, 20, 132))
def stage():
    """The board of the game, 1000 x 1200: the steps before the Temple."""
    arc = lambda i: f'<path d="M{500-300-i*42} 372A{300+i*42} {70+i*62} 0 0 0 {800+i*42} 372V386A{300+i*42} {70+i*62} 0 0 1 {200-i*42} 386Z" fill="#c9b27c"/><path d="M{200-i*42} 372A{300+i*42} {70+i*62} 0 0 0 {800+i*42} 372Z" fill="{("#f1e4c2", "#eadbb4")[i%2]}"/>'
    garland = ''.join(f'<path d="M{x} 236Q{x+58} 274 {x+116} 236" stroke="#5f9a45" stroke-width="13" fill="none" {OUT}/><circle cx="{x+58}" cy="257" r="9" fill="#f2b632"/>' for x in (-10, 106, 222, 662, 778, 894))
    return alone(1000, 1200, '<path d="M0 0H1000V380H0Z" fill="#8fd0ee"/>' + cloud(140, 110, 1) + cloud(880, 90, .9) + '<path d="M0 222H340V380H0ZM660 222H1000V380H660Z" fill="#efe0ba"/><path d="M-10 208H346V228H-10ZM654 208H1010V228H654Z" fill="#fbf4e2" stroke="#c4ad78" stroke-width="3"/>' + stoa(-6, 376, 7, .98) + stoa(704, 376, 7, .98) + garland + bayit(500, 374, .7) + '<path d="M0 372H1000V1200H0Z" fill="#e9dab3"/>' + ''.join(arc(i) for i in range(13, -1, -1)))
def art():
    A = HERE + '/../../assets/'; t = 1.0; sit = lambda x, y, s: g('<path d="M0 26C-60 -10 -220 -12 -290 14V-150C-220 -176 -60 -170 0 -132C60 -170 220 -176 290 -150V14C220 -12 60 -10 0 26Z" fill="#fbf3df"/><path d="M-306 24V-142H-290V14C-220 -12 -60 -10 0 26C60 -10 220 -12 290 14V-142H306V24C220 4 70 6 0 46C-70 6 -220 4 -306 24Z" fill="#b8413a"/><path d="M0 26V-132" stroke="#d9c8a0" stroke-width="6"/>' + ''.join(f'<path d="M{k*40} {-104+i*28}C{k*110} {-124+i*28} {k*200} {-128+i*28} {k*256} {-118+i*28}" stroke="#c9b48a" stroke-width="6" fill="none" {OUT}/>' for k in (-1, 1) for i in range(4)), x, y, s)
    tf = lambda n, m: ''.join(who_(t + i, WORK[i], x, 578, 1.3, f, near=(60, -222), look=.6, sing=.3 * (i % 2)) for i, (x, f) in enumerate(((120, 1), (400, 1), (690, -1)))); wall = courses(-10, 326, 820, [112, 112], 330, 41)
    P = {'temple': doc(1200, 800, 'hills', mount(270, 372, 740, 230, .66, n=5) + g(CITY, -130, 50, .92) + '<path d="M0 690C300 650 800 700 1200 660V800H0Z" fill="#c9c07a"/>' + walkers(t, .12, 480, 782, .8) + LEGEND(1080, 772), 60),
         'fact-temple-first': doc(800, 600, 'hills', '<ellipse cx="400" cy="250" rx="380" ry="230" fill="#fff6d8" opacity=".75"/>' + rishon(470, 414, .92) + who_(t, SOL, 150, 424, 1.42, near=(60, -140), look=.8) + sit(400, 566, 1.05) + LEGEND(470, 44), 160),
         'fact-temple-herod': doc(800, 600, 'hills', stoa(0, 330, 5, .9) + stoa(620, 330, 5, .9) + bayit(400, 330, .6) + wall + '<path d="M0 316H800V332H0Z" fill="#fbf4e2" stroke="#b39c68" stroke-width="2.5"/><path d="M0 548H800V600H0Z" fill="#e2cc93"/>' + tf(0, 0) + LEGEND(545, 588), 100),
         'fact-temple-trip': doc(800, 600, 'hills', mount(250, 226, 320, 96, .32, n=4) + g(CITY, -130, 30, .6) + '<path d="M0 470C200 430 560 480 800 440V600H0Z" fill="#efdcab"/><path d="M330 460C390 410 420 390 410 352L440 352C470 400 440 430 470 462Z" fill="#efdcab"/>' + walkers(t, .12, 385, 572, .94, .8) + LEGEND(130, 40), 130),
         'fact-temple-music': doc(800, 600, 'hills', '<path d="M0 0H800V330H0Z" fill="#8fd0ee"/>' + cloud(110, 90, .9) + stoa(-10, 322, 5, 1.15) + stoa(560, 322, 6, 1.15) + bayit(400, 324, .56) + '<path d="M0 318H800V600H0Z" fill="#eadbb4"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#c9b27c" stroke-width="9"/>' for y in (352, 398, 452, 516)) + ''.join(shadow(x, 566, 70) + g(player(t, n, .6, c, sing=.6), x, 566, 1.62) for n, x, c in (('harp', 110, None), ('lyre', 430, None), ('cymbals', 665, None))) + g(NOTE('#c8483f'), 330, 120, 1.3) + g(NOTE('#2f86b5'), 560, 90, 1.2) + g(NOTE('#7a3f8a'), 720, 170, 1.) + LEGEND(690, 40)),
         'fact-temple-menorah': alone(800, 600, '<rect width="800" height="600" fill="#5f3a22"/>' + ''.join(f'<path d="M{x} 480V170Q{x+60} 90 {x+120} 170V480Z" fill="#6b4022" stroke="{GOLDD}" stroke-width="5"/>' for x in (20, 160, 520, 660)) + ''.join(f'<ellipse cx="400" cy="130" rx="{r}" ry="{r*.8:.0f}" fill="#ffb84a" opacity=".14"/>' for r in (420, 310, 210)) + f'<path d="M0 480H800V600H0Z" fill="#a9794a"/><path d="M0 480H800" stroke="{GOLDD}" stroke-width="8"/><path d="M240 566H560V590H240ZM270 546H530V568H270Z" fill="#e9dab3" stroke="#a98f58" stroke-width="3"/>' + g(menorah(t), 400, 548, 1.18) + LEGEND(690, 580)),
         'fact-temple-wall': alone(800, 600, courses(0, 0, 800, [62] * 2, 140, 3, '#eadab4', '#d8c494', '#b39c68') + courses(0, 124, 800, [152] * 3, 400, 18, '#efe0ba', '#dcc897', '#ad955f') + '<path d="M0 560H800V600H0Z" fill="#efe3c6"/>' + crack(640, 120, 1.5) + crack(180, 272, 1.7) + crack(700, 424, 1.) + tucked([(330, 276), (400, 274), (470, 277), (560, 275), (90, 428), (260, 427), (330, 429), (600, 427)], 1.5) + g(perched(t), 400, 125, 1.8) + who_(t, PAIR[0], 330, 588, 1.55, back=1, near=(28, -150)) + who_(t, GRAN2, 480, 588, 1.35, back=1)),
         'temple-stage': stage(), **{f'temple-tool-{n}{"-play" if on else ""}': tool_picture(n, on) for n in TOOLS for on in (0, 1)}}
    P = {n: SHORT(s) for n, s in P.items()}
    for n, s in P.items(): open(A + n + '.svg', 'w').write(s)
    c = 4; sh = Image.new('RGB', (c * 480, 4 * 400), '#88aacc')
    for i, (n, s) in enumerate(P.items()):
        w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); W_ = min(470, 392 * w // h); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W_, output_height=W_ * h // w))).convert('RGBA'); sh.paste(im, (i % c * 480, i // c * 400), im)
    sh.save('out/temple-art.png'); print({n: len(s) // 1024 for n, s in P.items()})
if __name__ == '__main__':
    if sys.argv[1] == 'art': art()
    else: film.main(still, raw, END, 'temple')
