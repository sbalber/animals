"""The tarantula film and the page's pictures. Run inside video-work/: python3.11 ../tools/film/tarantula.py sheet 2,10,30 | render | art
All drawings are original. She is a small model in three dimensions, so she can turn, roll on her back and walk with her feet planted; the maps come from continents.py."""
import re
from kangaroo import *
import film, continents as co
from PIL import ImageFilter
from tarantula_timeline import D as DUR, at, END
D_ = lambda k, i: DUR[str(k)][i]
rad = math.radians
under = lambda x, y, rx, o=.24: f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{rx*.24:.1f}" fill="#4a2c12" opacity="{o:.2f}"/>'
# ---- the tarantula. x forward, y to her left, z up, feet at z=0. yaw 0 faces right, -90 faces us; pitch 0 looks from the side and 90 from above.
FUR = dict(c='#8d5a3b', d='#6e452e', l='#b98359', o='#f0903c')
NEW = dict(c='#a8602f', d='#84471f', l='#d08a4e', o='#ffa02e')      # her new coat
OLD_ = dict(c='#d9c6ab', d='#c2ab8c', l='#eadbc4', o='#e3bf95')     # the empty shell
HIP = (52, 82, 110, 138); REST = ((41, 172), (66, 190), (100, 212), (131, 292)); LEG = ((84, 134), (86, 142), (92, 156), (108, 206))
EYES = ((22, 4, 23), (-22, 4, 23), (51, 23, 7), (-51, 23, 7), (36, 42, 8), (-36, 42, 8), (12, 46, 7.5), (-12, 46, 7.5))      # two big ones and six small ones around them
def rot2(x, y, a): c, s = cos(rad(a)), sin(rad(a)); return x * c - y * s, x * s + y * c
def tuft(q, n, dep, lean=.55):
    """A soft furry outline round an ellipse q = (cx, cy, rx, ry, turn)."""
    cx, cy, rx, ry, rot = q; o = ''; P = lambda a, k: (lambda p: f'{cx+p[0]:.1f} {cy+p[1]:.1f}')(rot2((rx + k) * cos(a), (ry + k) * sin(a), rot)); w = 2 * pi / n
    for i in range(n): a = i * w; o += ('M' + P(a, 0) if not i else '') + f'Q{P(a + w * .25, dep * .4)} {P(a + w * lean, dep * (.45 + .9 * (sin(i * 12.99) * 437.5 % 1)))}Q{P(a + w * .8, dep * .2)} {P(a + w, 0)}'
    return o + 'Z'
def spider(t, yaw=-62., pitch=16., look=0., nod=0., dist=0., go=None, way=0., reach=1., h=76., roll=0., feet=None, tone=FUR, only=None, bare=False, mouth=0., mood=1., gaze=(0., 0.), wide=1., lids=None, buzz=0., fat=1., dy=0., no=(), shut=False, eyesonly=False):
    """go: she walks, and dist is the way walked so far in her own units, in the direction `way` of the ground (0 is right). feet: {leg: (x, y, z)} replaces the place of a foot; legs 0-3 are her left ones from the front, 4-7 the right ones.
    only: draw nothing but these legs. no: leave these legs out. bare: an empty shell, without a face. eyesonly: just her eyes, for the dark. lids: 0 open .. 1 closed."""
    cp, sp = cos(rad(pitch)), sin(rad(pitch)); h += 1.6 * sin(t * 2.1) * (not bare); face_ = lambda v: -v[1] * cp + v[2] * sp; XY = lambda v: (v[0], -(v[1] * sp + v[2] * cp) + dy)
    def world(v, vec=False):
        x, y, z = v
        if roll: y, z = rot2(y, z - (0 if vec else h), roll); z += 0 if vec else h
        return (*rot2(x, y, yaw), z)
    def skull(v, vec=False):
        x, y, z = v; x, z = rot2(x, z, nod); x, y = rot2(x, y, look); return world((x + (0 if vec else 48), y, z + (0 if vec else h + 9)), vec)
    def ell(turn_, mid, ax):       # the outline of a rounded body on the page
        A = [(lambda p: (p[0], -(p[1] * sp + p[2] * cp)))(turn_(e, True)) for e in ((ax[0], 0, 0), (0, ax[1], 0), (0, 0, ax[2]))]; xx, yy, xy = (sum(u[i] * u[j] for u in A) for i, j in ((0, 0), (1, 1), (0, 1))); m, d = (xx + yy) / 2, math.hypot((xx - yy) / 2, xy); c = XY(mid); return c[0], c[1], math.sqrt(m + d), math.sqrt(max(1, m - d)), math.degrees(.5 * math.atan2(2 * xy, xx - yy))
    def on(turn_, ax, az, el): n = (cos(rad(el)) * cos(rad(az)), cos(rad(el)) * sin(rad(az)), sin(rad(el))); N = turn_(n, True); return turn_(tuple(a * b for a, b in zip(ax, n))), N, face_(N)
    def disc(turn_, ax, az, el, r, c, o=1.):
        p, N, f = on(turn_, ax, az, el)
        if f < .04: return ''
        x, y = XY(p); nx, ny = N[0], -(N[1] * sp + N[2] * cp); return f'<ellipse rx="{r*f:.1f}" ry="{r:.1f}" transform="translate({x:.1f} {y:.1f}) rotate({math.degrees(math.atan2(ny, nx)):.0f})" fill="{c}"' + (f' opacity="{o:.2f}"' if o < 1 else '') + '/>'
    # -- legs
    legs = []
    for i in range(8):
        if (only is not None and i not in only) or i in no: continue
        k, s = i % 4, 1 if i < 4 else -1; a, r = REST[k]; hip = (48 + 40 * cos(rad(HIP[k])) - 6, s * 44 * sin(rad(HIP[k])), h - 16); f = (r * reach * cos(rad(a)) + 14, s * r * reach * sin(rad(a)), 0)
        W_ = world(f) if not roll else None
        if feet and i in feet: F_ = world(feet[i])
        elif roll: F_ = world((f[0], f[1], h - 74))
        elif go:
            p = (dist * .56 / 84 + (.5 if (k + (i > 3)) % 2 else 0) + k * .03) % 1; u = (p - .56) / .44; off = 84 * (.5 - p / .56) if p < .56 else 84 * (u * u * (3 - 2 * u) - .5); lift = 34 * sin(pi * u) if u > 0 else 0; F_ = (W_[0] + off * cos(rad(way)) * go, W_[1] + off * sin(rad(way)) * go, lift * go)
        else: F_ = W_
        H_ = world(hip); up = world((.25 * cos(rad(a)), .35 * s, 1), True); D3 = [q - p for p, q in zip(H_, F_)]; d = math.sqrt(sum(v * v for v in D3)) or 1; U = [v / d for v in D3]; L1, L2 = LEG[k]
        if d > L1 + L2 - 3: L1, L2 = L1 * (d + 3) / (L1 + L2), L2 * (d + 3) / (L1 + L2)
        q = (L1 * L1 - L2 * L2 + d * d) / (2 * d); kk = math.sqrt(max(0, L1 * L1 - q * q)); dt = sum(a_ * b for a_, b in zip(up, U)); n = [a_ - dt * b for a_, b in zip(up, U)]; m = math.sqrt(sum(v * v for v in n)) or 1; K_ = [H_[j] + U[j] * q + n[j] / m * kk for j in range(3)]
        A, B_, C = XY(H_), XY(K_), XY(F_); side = face_(world((0, s, 0), True)); legs.append((2 if feet and i in feet and feet[i][2] > 90 and not roll else side > .3, face_(F_), leg_(A, B_, C, tone, side < -.3, t, i, buzz)))
    legs.sort(key=lambda v: v[1]); back = ''.join(v[2] for v in legs if not v[0]); raised, front = (''.join(v[2] for v in legs if v[0] == q and type(v[0]) is type(q)) for q in (2, True))
    if only is not None: return back + raised + front
    # -- body
    AX, HX = (86 * fat, 84 * fat, 78 * fat), (68, 72, 63); tail = lambda v, vec=False: world((v[0] - (0 if vec else 74 + 60 * (fat - 1)), v[1], v[2] + (0 if vec else h + 16 + 40 * (fat - 1))), vec); a_, b_ = tail((0, 0, 0)), skull((0, 0, 0)); E, Q = ell(tail, a_, AX), ell(skull, b_, HX); c, d, l, o_ = (tone[k] for k in 'cdlo'); e = hexmix(c, d, .75)
    def hairs(turn_, ax, n, col, seed, w=3.4, front_=0):
        o = ''
        for i in range(n):
            az, el = (i * 137.5 + seed) % 360 - 180, math.degrees(math.asin(cl(1 - 2 * (i + .5) / n, -1, 1))); p, N, f = on(turn_, ax, az, el)
            if f < .12 or front_ and abs(az) < front_ and -40 < el < 62: continue
            q, _, _ = on(turn_, ax, az, el - 13); (x, y), (u, v) = XY(p), XY(q); o += f'M{x:.0f} {y:.0f}l{u-x:.1f} {v-y:.1f}'
        return f'<path d="{o}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    ab = f'<path d="{tuft(E, 54, 13)}" fill="{e}" stroke="{e}" stroke-width="5" stroke-linejoin="round"/><ellipse rx="{E[2]*.93:.1f}" ry="{E[3]*.93:.1f}" transform="translate({E[0]:.1f} {E[1]-2:.1f}) rotate({E[4]:.0f})" fill="{c}"/>' + ''.join(disc(tail, AX, *v, o_, .9) for v in ((180, 74, 20), (180, 36, 24), (180, 2, 17), (128, 44, 13), (-128, 44, 13), (52, 62, 12), (-52, 62, 12))) + hairs(tail, AX, 46, l, 20) + hairs(tail, AX, 34, d, 75)
    hd = f'<path d="{tuft(Q, 48, 11)}" fill="{e}" stroke="{e}" stroke-width="5" stroke-linejoin="round"/><ellipse rx="{Q[2]*.94:.1f}" ry="{Q[3]*.94:.1f}" transform="translate({Q[0]:.1f} {Q[1]-1:.1f}) rotate({Q[4]:.0f})" fill="{c}"/>' + hairs(skull, HX, 44, l, 10, 3, 66) + ('' if bare else disc(skull, HX, 0, 3, 54, l, .8))
    def eye(az, el, r):
        p, N, f = on(skull, HX, az, el)
        if f < .02: return ''
        x, y = XY(p); nx, ny = N[0], -(N[1] * sp + N[2] * cp); a = math.degrees(math.atan2(ny, nx)); bg = r > 10; r *= wide if bg else 1 + .3 * (wide - 1); sq = max(.45, min(1., f * 1.12)); lid = lids if lids is not None else float(t % 3.9 < .13)
        if lid > .8 or shut:
            w = r * (.9 if bg else 1.); b = r * (.62 if mood > .7 and lids is None else -.5) * (1 if not shut else -1); return g(f'<path d="M{-w*max(sq,.6):.1f} 0Q0 {b:.1f} {w*max(sq,.6):.1f} 0" stroke="{"#8a6a54" if eyesonly else K}" stroke-width="{5 if bg else 3}" fill="none" stroke-linecap="round"/>', x, y)
        wh = f'<ellipse rx="{r*sq:.1f}" ry="{r:.1f}" transform="rotate({a:.0f})" fill="{"#fff" if bg else K}"/>'
        if not bg: return g(wh + f'<circle cx="{-r*.2:.1f}" cy="{-r*.36:.1f}" r="{r*.34:.1f}" fill="#fff"/>', x, y)
        gx, gy = gaze[0] * r * .3, -gaze[1] * r * .3; pu = f'<ellipse rx="{r*.68*sq:.1f}" ry="{r*.68:.1f}" transform="translate({gx+nx*r*.12:.1f} {gy+ny*r*.1:.1f}) rotate({a:.0f})" fill="{K}"/><circle cx="{gx-r*.2:.1f}" cy="{gy-r*.26:.1f}" r="{r*.25:.1f}" fill="#fff"/><circle cx="{gx+r*.22:.1f}" cy="{gy+r*.24:.1f}" r="{r*.12:.1f}" fill="#fff"/>'
        lidp = f'<path d="M{-r*1.08:.1f} {r*(-1.1+1.9*lid):.1f}Q0 {r*(-1.5+2.3*lid):.1f} {r*1.08:.1f} {r*(-1.1+1.9*lid):.1f}L{r*1.1:.1f} {-r*1.15:.1f}H{-r*1.1:.1f}Z" fill="{"#3a261b" if eyesonly else l}"/>' if lid > .1 else ''
        return g(wh + pu + lidp, x, y)
    if eyesonly: return ''.join(eye(*e) for e in EYES[::-1])
    if not bare:
        hd += disc(skull, HX, 47, -19, 11, '#f0836a', .6) + disc(skull, HX, -47, -19, 11, '#f0836a', .6) + ''.join(eye(*e) for e in EYES[::-1])
        lip = [XY(on(skull, tuple(v * 1.01 for v in HX), az, -31 + mood * 8 * (az / 19) ** 2)[0]) for az in (-19, -12, -5, 5, 12, 19)]; vis = on(skull, HX, 0, -31)[2]
        if vis > .1:
            if mouth > .04: low = [XY(on(skull, HX, az, -31 + 6 * mood - 26 * mouth * (1 - (az / 19) ** 2))[0]) for az in (16, 8, 0, -8, -16)]; hd += f'<path d="{poly(lip + low)}" fill="#7c2f35" stroke="{K}" stroke-width="3" stroke-linejoin="round"/>'
            else: hd += '<path d="M' + 'L'.join(map(f1, lip)) + f'" stroke="{K}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return back + (ab + raised + hd if face_(b_) >= face_(a_) - 1 else raised + hd + ab) + front
def leg_(A, B_, C, tone, far, t, i, buzz=0.):
    """One leg on the page: hip, knee, foot; orange at the knee and the toe, with soft hair on both sides."""
    c = tone['d'] if far else tone['c']; o_ = hexmix(tone['o'], tone['d'], .3) if far else tone['o']; L = []
    a, b = pt(A, B_, .6), pt(B_, C, .3); m = pt(b, C, .5); dx, dy = C[0] - b[0], C[1] - b[1]; bow = (-dy * .07, dx * .07) if (B_[0] - A[0]) * dy - (B_[1] - A[1]) * dx < 0 else (dy * .07, -dx * .07); m = (m[0] + bow[0], m[1] + bow[1])
    L += [pt(A, a, u / 3) for u in range(3)] + [pt(pt(a, B_, u / 6), pt(B_, b, u / 6), u / 6) for u in range(6)] + [pt(pt(b, m, u / 7), pt(m, C, u / 7), u / 7) for u in range(8)]
    n = len(L) - 1; w = [spl([12, 13.5, 14, 12.5, 11, 9.5, 8.5], j / n) for j in range(n + 1)]; N = []
    for j in range(n + 1): p, q = L[max(0, j - 1)], L[min(n, j + 1)]; k = math.hypot(q[0] - p[0], q[1] - p[1]) or 1; N.append(((q[1] - p[1]) / k, -(q[0] - p[0]) / k))
    band = lambda i0, i1, col: f'<path d="{poly([(L[j][0]+N[j][0]*w[j], L[j][1]+N[j][1]*w[j]) for j in range(i0, i1)] + [(L[j][0]-N[j][0]*w[j], L[j][1]-N[j][1]*w[j]) for j in range(i1 - 1, i0 - 1, -1)])}" fill="{col}"/>'
    hair = ['', '']
    for j in range(2, n):
        for s in (-1, 1):
            for v in (0, .5)[:1 + (j * 3 + s + i) % 2]:
                x, y = pt(L[j], L[j + 1], v); nx, ny = N[j][0] * s, N[j][1] * s; tx, ty = -N[j][1], N[j][0]; k = 6 + (j * 7 + i * 3 + int(v * 4)) % 4; z = buzz * 5 * sin(t * 55 + j * 1.7 + s + v * 9); lx, ly = nx * k + tx * (k * .75 + z), ny * k + ty * (k * .75 + z); r = w[j] * .86; hair[5 <= j <= 9] += f'M{x+nx*r:.1f} {y+ny*r:.1f}l{lx*(1+.5*buzz):.1f} {ly*(1+.5*buzz):.1f}'
    return f'<path d="{hair[0]}" stroke="{c}" stroke-width="3.6" stroke-linecap="round"/><path d="{hair[1]}" stroke="{o_}" stroke-width="3.6" stroke-linecap="round"/>' + band(0, n + 1, c) + band(5, 10, o_) + f'<circle cx="{C[0]:.1f}" cy="{C[1]-2:.1f}" r="8.4" fill="{o_}"/>'

def she(t, x, y, s, f=0., **k):      # with her shadow; f: height above the ground
    return under(x, y - 8 * s, 215 * s * k.get('reach', 1.) * (1 - .3 * cl(f / 200)), .24 * (1 - .5 * cl(f / 200))) + g(spider(t, **k), x, y - f, s)
def walk(t, x0, x1, t0, t1, s, soft=.3):
    """Her place on the page and the settings of her legs while she walks from x0 to x1."""
    x = mix(x0, x1, ez(t, t0, t1)); return x, dict(dist=abs(x - x0) / s, way=0 if x1 > x0 else 180, go=cl(min((t - t0) / soft, (t1 + soft - t) / soft)) or None)
WAVE = lambda t, side=1, up=1.: (mix(140, 60, up), side * mix(110, 215 + 22 * sin(t * 9), up), mix(0, 235 + 10 * cos(t * 9), up))      # where a waving foot is, in front view
def tones(a, b, x): return {k: hexmix(a[k], b[k], x) for k in a}
MOONLIT = tones(FUR, dict.fromkeys(FUR, '#3a4690'), .2)

# ---- the others in the story, all facing right with feet on y=0
def cricket(t, u=0., c='#8fb04a', d='#688735', happy=1.):
    """u: 0 sitting .. 1 stretched in a jump. About 170 long without the feelers."""
    w = 6 * sin(t * 5); hop_ = f'<path d="M-30 {-40-6*u:.0f}L{mix(-62,-96,u):.0f} {mix(-98,-44,u):.0f}L{mix(-84,-150,u):.0f} {mix(-4,-2,u):.0f}h{mix(20,10,u):.0f}" stroke="COL" stroke-width="WID" fill="none" {OUT}/>'
    far, near = (hop_.replace('COL', x).replace('WID', str(q)) for x, q in ((d, 11), (hexmix(c, '#ffffff', .12), 13)))
    return f'<g transform="translate(12 0)">{far}</g><path d="M10 -34L22 -4h12M40 -36L58 -4h12M-6 -32L-10 -4h12" stroke="{d}" stroke-width="8" fill="none" {OUT}/><path d="M-96 -46C-70 -70 0 -76 44 -62C60 -40 40 -24 0 -22C-40 -20 -80 -28 -96 -46Z" fill="{c}"/><path d="M-104 -56C-60 -80 0 -80 34 -66C10 -48 -50 -40 -104 -56Z" fill="{d}"/><path d="M-70 -62Q-30 -70 10 -66" stroke="{c}" stroke-width="3" fill="none"/>{near}<circle cx="62" cy="-58" r="30" fill="{c}"/><path d="M70 -84C90 {-130+w:.0f} 130 {-150+w:.0f} 170 {-140+w*2:.0f}M58 -86C64 {-140-w:.0f} 90 {-170-w:.0f} 130 {-176-w*2:.0f}" stroke="{d}" stroke-width="4.5" fill="none" {OUT}/>{eyes(72, -64, 8, t)}<path d="M66 {-46 if happy > 0 else -42}Q76 {-46 + 9 * happy:.0f} 86 -48" stroke="{K}" stroke-width="3.4" fill="none" {OUT}/><circle cx="58" cy="-48" r="6" fill="#f0836a" opacity=".45"/>'
def lizard(t, step=None, c='#4fae7a', d='#35875a', l='#d9f0b0', head=0.):
    """About 420 long with the tail."""
    a = 0 if step is None else step * 2 * pi; mv = step is not None; q, top, low, cap = spine([-250, -190, -120, -50, 20, 80, 118, 160], [-14, -30, -46, -52, -54, -64 - head * 14, -76 - head * 24, -76 - head * 24], [3, 8, 15, 27, 28, 19, 25, 15], 26 if mv else 8, -t * (11 if mv else 2))
    def lg(x, p, col): r = 20 * sin(a + p) * mv; f = max(0, cos(a + p)) * 12 * mv; return f'<path d="M{x} -44L{x+16+r*.5:.1f} -24L{x+r:.1f} {-5-f:.1f}h16" stroke="{col}" stroke-width="12" fill="none" {OUT}/>'
    sp_ = ''.join(f'<circle cx="{q[i][0]:.1f}" cy="{q[i][1]-9:.1f}" r="{5.5 if i%4 else 7.5}" fill="{d}" opacity=".75"/>' for i in range(12, 34, 3)); z = q[-1]; e = q[-5]
    return f'{lg(-52, pi, d)}{lg(62, 0, d)}<path d="{poly(top+cap+low[::-1])}" fill="{c}"/><path d="{bellyshape(q, low, .3, 1., .45)}" fill="{l}"/>{sp_}{lg(-40, 0, c)}{lg(74, pi, c)}{eyes(e[0], e[1]-11, 7.5, t)}<path d="M{e[0]+2:.1f} {e[1]+8:.1f}Q{z[0]-6:.1f} {z[1]+13:.1f} {z[0]+9:.1f} {z[1]+3:.1f}" stroke="{d}" stroke-width="3.6" fill="none" {OUT}/>'
BEETLE = lambda t, c='#d2452f': '<path d="M-26 -8l-12 8M-6 -6l-6 8M14 -6l6 8M30 -10l12 8" stroke="#3a2416" stroke-width="5" stroke-linecap="round"/>' + f'<circle cx="38" cy="-20" r="15" fill="#3a2416"/><path d="M-40 -6C-44 -52 32 -56 34 -6Z" fill="{c}"/><circle cx="-16" cy="-24" r="6" fill="#3a2416"/><circle cx="8" cy="-30" r="6" fill="#3a2416"/><circle cx="2" cy="-13" r="5" fill="#3a2416"/><path d="M44 -33q8 -14 18 -12" stroke="#3a2416" stroke-width="3.5" fill="none"/><circle cx="43" cy="-22" r="4.5" fill="#fff"/><circle cx="44.5" cy="-22" r="2.4" fill="#1b120c"/>'
def grub(t, c='#9ccc5a', d='#74a53c'): return ''.join(f'<circle cx="{-44+i*20}" cy="{-15-6*max(0,sin(t*6+i)):.1f}" r="15" fill="{(c,d)[i%2]}"/>' for i in range(5)) + f'<circle cx="54" cy="-20" r="18" fill="{c}"/>' + eyes(60, -23, 4.5, t) + f'<path d="M52 -12q8 6 14 0" stroke="{K}" stroke-width="2.6" fill="none" {OUT}/>'
def sauro(t, x, y, s, c='#7fa9a0', d='#5f8a83', l='#c9dfc9', bend=0.):
    """A huge friendly plant eater; only its front fits the page. Its head comes down on a long neck."""
    hx, hy = 330 + 10 * sin(t * 1.3), -190 - 260 * (1 - bend) + 6 * sin(t * 1.7); nk = [(-60, -560), (110, -690), (290, -640 + 130 * bend), (hx + 30, hy - 60), (hx - 6, hy)]; tl = lambda px, col: f'<path d="M{px-78} -300C{px-70} -200 {px-74} -90 {px-84} -4H{px+84}C{px+76} -100 {px+70} -200 {px+80} -300Z" fill="{col}"/>' + ''.join(f'<path d="M{px+v-18} -2C{px+v-18} -34 {px+v+18} -34 {px+v+18} -2Z" fill="#f3ead2"/>' for v in (-52, -8, 36))
    neck = ''.join(f'<circle cx="{(p := spline(nk, u / 40))[0]:.1f}" cy="{p[1]:.1f}" r="{mix(128, 40, (u / 40) ** .7):.1f}" fill="{c}"/>' for u in range(41))
    hd = f'<path d="M-46 6C-54 -48 10 -66 46 -40C84 -30 116 -16 118 10C116 38 40 46 0 42C-26 40 -44 30 -46 6Z" fill="{c}"/><path d="M118 14C100 34 40 46 0 42C-20 40 -34 34 -40 24C10 32 70 30 118 14Z" fill="{l}"/><path d="M20 24Q70 34 108 14" stroke="{d}" stroke-width="5" fill="none" {OUT}/><circle cx="100" cy="-6" r="4" fill="{d}"/><circle cx="6" cy="16" r="10" fill="#f0836a" opacity=".45"/>' + eyes(26, -20, 13, t)
    return g(tl(-500, d) + tl(-52, d) + f'<path d="M-900 -330C-700 -640 -240 -720 20 -600C120 -520 120 -330 40 -270C-200 -220 -560 -220 -900 -200Z" fill="{c}"/><path d="M-620 -262C-360 -200 -100 -230 60 -300C30 -250 -20 -240 -60 -236C-260 -200 -480 -214 -620 -262Z" fill="{l}" opacity=".7"/>{neck}' + tl(-390, c) + tl(-150, c) + g(hd, hx, hy, 1.25), x, y, s)

# ---- places
def tint(s, col, k): return re.sub(r'#[0-9a-fA-F]{6}\b|#fff(?=")', lambda m: hexmix('#ffffff' if m[0] == '#fff' else m[0], col, k), s)
LEAF = lambda x, y, s, r=0., c='#3f9a55', d='#2c7a41': g(f'<path d="M0 0C-64 -60 -70 -170 0 -260C70 -170 64 -60 0 0Z" fill="{c}"/><path d="M0 0V-236M0 -60L-36 -96M0 -60L36 -96M0 -118L-40 -156M0 -118L40 -156M0 -172L-26 -202M0 -172L26 -202" stroke="{d}" stroke-width="6" fill="none" {OUT}/>', x, y, s, rot=r)
CLUMP = lambda x, y, s: g(LEAF(-20, 0, .9, -52) + LEAF(20, 0, .9, 52, '#3a9150') + LEAF(-8, 0, 1.05, -24, '#4bab60') + LEAF(10, 0, 1.0, 26, '#46a45b') + LEAF(0, 0, 1.15, 1, '#57b86a', '#35894a'), x, y, s)
LIT = ''.join(f'<path d="M0 0C10 -12 30 -12 42 0C30 11 10 11 0 0Z" fill="{("#c98a45","#a86c35","#d9a55a","#8f9a48")[i%4]}" transform="translate({(i*233)%1600} {690+(i*97)%200}) rotate({i*47%180})"/>' for i in range(34))
VINE = lambda x, h: f'<path d="M{x} -10q-16 {h*.5:.0f} 0 {h}" stroke="#4f8a4a" stroke-width="9" fill="none"/>' + ''.join(f'<path d="M0 0q22 -14 34 6q-20 12 -34 -6Z" fill="#63b06b" transform="translate({x-6} {v}) rotate({20 if (v//50)%2 else 150})"/>' for v in range(40, h, 50))
TRUNKS = ''.join(f'<path d="M{x-w} 0C{x-w+8} 300 {x-w} 500 {x-w-24} 640H{x+w+24}C{x+w} 500 {x+w-8} 300 {x+w} 0Z" fill="{c}"/>' for x, w, c in ((210, 30, '#9fbf9a'), (560, 22, '#a9c8a2'), (1010, 26, '#a9c8a2'), (1390, 34, '#9fbf9a')))
CROWN = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in ((60, 40, 150, '#6cb878'), (270, 10, 130, '#7dc487'), (480, -10, 120, '#6cb878'), (1120, -10, 120, '#7dc487'), (1330, 20, 140, '#6cb878'), (1540, 40, 160, '#7dc487')))
GLADE = grad('#9adbea', '#f2f8dc') + TRUNKS + CROWN + VINE(330, 300) + VINE(1270, 260) + '<path d="M0 600C260 566 620 612 900 590S1400 570 1600 598V900H0Z" fill="#8fbf62"/>' + CLUMP(110, 640, .9) + CLUMP(1500, 640, .95) + CLUMP(420, 612, .45) + CLUMP(1190, 610, .5) + '<path d="M0 690C300 650 700 706 1040 676S1450 664 1600 690V900H0Z" fill="#b98f58"/><path d="M0 800C360 764 860 826 1600 776V900H0Z" fill="#a87c48"/>' + LIT
NIGHT = tint(GLADE.replace('#9adbea', '#26346e').replace('#f2f8dc', '#5a63a6'), '#1f2a66', .62)
EARTH_ = '#8a5b38'
def strata(w=1600, h=900): return f'<rect width="{w}" height="{h}" fill="{EARTH_}"/>' + ''.join(f'<path d="M0 {y}q200 -40 400 0t400 0t400 0t400 0V{y+90}H0Z" fill="{c}" opacity=".5"/>' for y, c in ((150, '#96653f'), (330, '#7d5131'), (520, '#94623c'), (700, '#75492b'))) + ''.join(f'<ellipse cx="{(i*317)%w}" cy="{60+(i*191)%(h-60)}" rx="{16+i%4*7}" ry="{11+i%3*5}" fill="{("#a99078","#b89f86","#93795f")[i%3]}" transform="rotate({i*31%60-30} {(i*317)%w} {60+(i*191)%(h-60)})"/>' for i in range(30)) + ''.join(f'<path d="M{x} -10q{a} 90 {-a} 190t{a} 150" stroke="#b98a5c" stroke-width="{b}" fill="none" stroke-linecap="round" opacity=".8"/>' for x, a, b in ((90, 30, 12), (1370, -26, 14), (1490, 22, 9)))
WEB = lambda n, r0, r1, o=.5: ''.join(f'<path d="M0 0L{r1*1.5*cos(i*2*pi/n):.0f} {r1*sin(i*2*pi/n):.0f}" stroke="#fff" stroke-width="4" opacity="{o}"/>' for i in range(n)) + ''.join('<path d="' + ''.join((lambda a, b, r: f'M{r*1.5*cos(a):.0f} {r*sin(a):.0f}Q{r*1.36*cos((a+b)/2):.0f} {r*.9*sin((a+b)/2):.0f} {r*1.5*cos(b):.0f} {r*sin(b):.0f}')(i * 2 * pi / n, (i + 1) * 2 * pi / n, r) for i in range(n)) + f'" stroke="#fff" stroke-width="4" fill="none" opacity="{o}"/>' for r in (mix(r0, r1, k / 4) for k in range(5)))
ROOM = f'<rect width="1600" height="900" fill="#5c3b26"/>' + strata().replace(EARTH_, '#6b4529') + '<ellipse cx="800" cy="440" rx="720" ry="430" fill="#a8764c"/><ellipse cx="800" cy="440" rx="650" ry="380" fill="#c08f62"/>' + g(WEB(14, 90, 390, .42), 800, 430) + '<path d="M150 700C400 640 1200 640 1450 700C1400 850 1100 900 800 900S200 850 150 700Z" fill="#efe6dc"/><path d="M230 730q90 -22 180 0t180 0t180 0t180 0t180 0t180 0M300 790q90 -22 180 0t180 0t180 0t180 0t180 0M420 850q90 -20 180 0t180 0t180 0t180 0" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>'
film.SCENES.update({'glade': GLADE, 'night': NIGHT, 'dusk': tint(GLADE.replace('#9adbea', '#f0896a').replace('#f2f8dc', '#ffe3a0'), '#a8485a', .3), 'dawn': tint(GLADE.replace('#9adbea', '#f6b8a0').replace('#f2f8dc', '#fff0c4'), '#f0a070', .22), 'soil': strata(), 'room': ROOM,
 'old': grad('#a9dcc8', '#f6f3cf') + volcano(1230, 560, .9) + '<path d="M0 560C300 500 520 560 820 530S1380 500 1600 540V900H0Z" fill="#93c27a"/>' + ''.join(palm(x, y, s) for x, y, s in ((120, 330, 1), (1480, 330, 1.05), (1360, 420, .7))) + '<path d="M0 660C360 620 1100 690 1600 640V900H0Z" fill="#b59a5c"/>' + fern(330, 720, 1.2) + fern(1180, 730, 1.1) + '<path d="M0 800C400 760 900 830 1600 780V900H0Z" fill="#9f8448"/>' + fern(60, 850, 1.5) + fern(1540, 850, 1.5)})
STARS = lambda t: ''.join(f'<circle cx="{(i*197)%1280}" cy="{(i*89)%300}" r="{1.6+i%3}" fill="#fff" opacity="{.35+.35*sin(t*2+i)**2:.2f}"/>' for i in range(26))
MOON = lambda x=1090, y=120, s=1.: g('<circle r="92" fill="#fff3c4" opacity=".16"/><path d="M14 -58A60 60 0 1 0 14 58A68 68 0 0 1 14 -58Z" fill="#fff3c4"/>', x, y, s)
# ---- the way into her home: a little hill with a dark door and a soft rim of silk. The middle of the doorstep is 0,0.
DOOR = 'M-190 0C-206 -160 -120 -258 0 -258S206 -160 190 0C130 24 -130 24 -190 0Z'
RIM = ''.join(f'M{x:.0f} {y:.0f}q{12*cos(i):.0f} {-16+8*sin(i*2):.0f} {26*cos(a):.0f} {26*sin(a):.0f}' for i in range(24) for a in [pi + (i + .5) * pi / 24] for x, y in [(198 * cos(a), -20 + 240 * sin(a))])
HILL = '<path d="M-560 44C-500 -150 -300 -356 0 -366S500 -150 560 44C380 100 -380 100 -560 44Z" fill="#a9794a"/><path d="M-560 44C-500 -150 -300 -356 0 -366C-160 -330 -330 -190 -380 60C-460 62 -520 56 -560 44Z" fill="#b98a58"/><path d="M-230 -330q-8 -44 -26 -56M-222 -334q2 -44 6 -66M-212 -338q12 -36 30 -48M210 -336q-8 -40 -24 -52M220 -332q4 -42 12 -58M230 -328q14 -30 30 -38" stroke="#6fae4a" stroke-width="9" fill="none" stroke-linecap="round"/><ellipse cx="-300" cy="10" rx="46" ry="28" fill="#b7a48f"/><ellipse cx="-352" cy="26" rx="30" ry="18" fill="#9c8872"/><ellipse cx="330" cy="18" rx="40" ry="24" fill="#b7a48f"/>'
def den(x, y, s, inside='', outside='', dark='#2a1a12'):
    """inside is seen only through the door."""
    return g(f'{HILL}<path d="{DOOR}" fill="{dark}"/><clipPath id="door"><path d="{DOOR}"/></clipPath><g clip-path="url(#door)">{inside}</g><path d="{RIM}M-192 0C-208 -162 -122 -260 0 -260S208 -162 192 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".88"/>{outside}', x, y, s)
SHADE = lambda o: f'<path d="{DOOR}" fill="#2a1a12" opacity="{o:.2f}"/>' if o > .01 else ''
HOLE = '<radialGradient id="gl"><stop offset="0" stop-color="#2a1a12"/><stop offset=".62" stop-color="#2a1a12"/><stop offset="1" stop-color="#2a1a12" stop-opacity="0"/></radialGradient>'
def resident(t, out, dark=.8, eyes_=True, **k):
    """She sits behind the door, and each leg i is out[i] of the way outside (0..1)."""
    R_ = 1.1; feet = {}
    for i in range(8):
        a, r = REST[i % 4]; s = 1 if i < 4 else -1; u = out[i]; f = lambda q: (r * q * cos(rad(a)) + 14, s * r * q * sin(rad(a))); p, q = f(.42), f(R_); feet[i] = (mix(p[0], q[0], u), mix(p[1], q[1], u), 66 * sin(pi * u) ** .8 if u < 1 else 0)
    feet.update(k.pop('feet', {})); far = [i for i in range(8) if out[i] > .3]; S_ = .98; sit_ = g(spider(t, -90, feet=feet, no=far, **k), 0, -26, S_); legs = g(spider(t, -90, feet=feet, only=far, **k), 0, -26, S_) if far else ''
    return sit_ + SHADE(dark), legs + (HOLE + f'<ellipse cx="0" cy="-112" rx="112" ry="112" fill="url(#gl)" opacity="{cl(dark*1.1):.2f}"/>' if dark > .05 else '') + (g(spider(t, -90, eyesonly=True, **k), 0, -26, S_, o=cl(dark * 20)) if dark > .02 and eyes_ else '')

# ---- the film
T0 = lambda k, i, z=.35: at(k, i) - z
def label_(im, s, x, y, o=1., size=70, c='#8a4a1c'): T(im, s, x, y, size, o, c); return im
def a_title(t):
    im = over(view('glade', .5, 1, 1 + .01 * t), den(640, 676, 1.02, *resident(t, [0] * 8, .86, gaze=(.9 * sin(t * 1.6), .1), lids=1. if 1.5 < t < 1.65 or 2.7 < t < 2.82 else 0.))); label_(im, 'טָרַנְטוּלָה', 640, 82, ez(t, .3, 1), 84); return label_(im, 'הָעֲנָקִית הָעֲדִינָה', 640, 196, ez(t, .8, 1.5), 62)
PEEK = (5, 1, 6, 0, 3, 4, 7, 2)
def a_peek(t):
    b1, b2 = at(1201, 1), at(1201, 2); shy = ez(t, b1 + D_(1201, 1) * .72, b1 + D_(1201, 1) * .72 + .3) * (1 - ez(t, b2 - .1, b2 + .1)); when = [at(1201, 0) + .1, at(1201, 0) + 1.1, b1 + .3, b1 + 1.1] + [b2 + .1 + i * .24 for i in range(4)]; out = [0.] * 8
    for n, i in enumerate(PEEK): out[i] = ez(t, when[n], when[n] + .55) * (1 - shy)
    k = ez(t, b2, b2 + D_(1201, 2)); return over(view('glade', .5, 1, 1.03), den(640, mix(676, 640, ez(t, 3.2, b2)), mix(1.02, 1.12, ez(t, 3.2, b2)), *resident(t, out, .86 - .25 * k, gaze=(.7 * sin(t * 1.3), .1 - .8 * shy), lids=.45 * shy + (1. if t % 3.1 < .12 else 0.), wide=1 + .06 * k)))
def a_meet(t):
    a = t - at(1201, 3) + .1; u = ez(a, .1, 1.7); w = ez(a, 1.7, 2.1); go = cl(min(a / .3, (1.9 - a) / .3)) or None; f = {0: tuple(mix(p, q, w) for p, q in zip((144, 125, 0), WAVE(t)))} if w > 0 else None
    im = over(view('glade', .5, 1, 1.03), den(640, 640, 1.12, SHADE(.6 * (1 - u))) + she(t, 640, mix(611, 648, u), mix(1.1, 1.5, u), yaw=-90, dist=a * 190, way=-90, go=go, reach=1.05, feet=f, mouth=.5 * w)); return label_(im, 'טָרַנְטוּלָה', 640, 92, ez(a, 1.2, 1.7), 92)
def b_web(t):
    a = t - T0(1202, 0, .4); fall = 2.0; sag = 36 + 250 * ez(a, .35, 1.7) + 10 * sin(a * 9) * (1 - ez(a, 0, 1.6)) if a < fall else 286 * math.exp(-3.4 * (a - fall)) * cos(15 * (a - fall)) + 10; C = (640, 292)
    P = lambda r, g_: (lambda x, y: (x, y + sag * math.exp(-((x - C[0]) / 150) ** 2) * (1 - cl(abs(y - C[1]) / 330) ** 2)))(C[0] + r * 318 * cos(g_), C[1] + r * 215 * sin(g_)); A = [i * 2 * pi / 14 + .2 for i in range(14)]
    web = ''.join('<path d="M' + 'L'.join(f1(P(q / 8 * 1.1, g_)) for q in range(9)) + '" stroke="#fff" stroke-width="4" fill="none"/>' for g_ in A) + ''.join('<path d="M' + 'L'.join(f1(P(r * (1 - .05 * (q % 4 in (1, 3)) - .08 * (q % 4 == 2)), 2 * pi * q / 56 + .2)) for q in range(57)) + '" stroke="#fff" stroke-width="3.4" fill="none" stroke-linejoin="round"/>' for r in (.2, .38, .56, .74, .92))
    tr = lambda x, f: g('<path d="M-40 -60C-26 200 -30 420 -62 700H64C34 420 34 200 44 -60Z" fill="#8a6038"/><path d="M-10 0q-12 200 -6 420" stroke="#6f4a29" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M20 110C90 70 150 60 210 10" stroke="#8a6038" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M20 440C80 440 110 450 150 470" stroke="#8a6038" stroke-width="20" fill="none" stroke-linecap="round"/>' + leaves_(200, 20, .8), x, 0, 1, f)
    y = min(C[1] + sag + 62, 640) if a < fall else 640; sh = cl((a - 2.7) / .2) * (1 - ez(a, 3.7, 4.0)); no_ = 24 * sin((a - 2.7) * 9) * sh
    return over(view('glade', .5, 1, 1.0), tr(262, 1) + tr(1018, -1) + web + under(640, 636, 230, .24 * ez(y, 380, 640)) + g(spider(t, -90 + no_ * .5, look=no_, reach=mix(.78, 1., ez(a, 1.9, 2.2)), wide=1.18 if a < 2.6 else 1., mood=-.6 if a < 2.6 else 1., gaze=(0, -.8 if a < 1.8 else 0)), 640, y, 1.08) + (f'<clipPath id="low"><path d="M0 {y-12:.0f}H1280V720H0Z"/></clipPath><g clip-path="url(#low)">{web}</g>' if a < fall else ''))
# her home cut open: sky, tunnel and room, in the page's own units
TUN = [(400, 150), (404, 290), (470, 392), (590, 440), (700, 500), (830, 556)]; ROOM_ = (870, 540, 270, 142)
def cut(t, u=1., silk=0., body='', sun=None, pile=1.):
    im = view('glade', .5, .72, 1.06).copy(); soil = view('soil', .5, .6, 1.0); q = [spline(TUN, cl(u) * i / 60 * .999) for i in range(61)]; path = 'M' + 'L'.join(map(f1, q)); r = ez(u, .86, 1.); x, y, w, h = ROOM_
    top = 'M0 190C200 172 420 196 640 184S1080 176 1280 192'; mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).polygon([(i * 20, 186 + 6 * sin(i * .35)) for i in range(65)] + [(W, H), (0, H)], fill=255); b = sun or ''
    im = over(im, b); im.paste(soil, (0, 0), mask); b = f'<path d="{top}" stroke="#6fae4a" stroke-width="24" fill="none" stroke-linecap="round"/>' + ''.join(f'<path d="M{i*47} 188q{-8+i*7%16} -20 {-10+i*11%22} -34" stroke="#7fbf55" stroke-width="7" fill="none" stroke-linecap="round"/>' for i in range(28) if abs(i * 47 - 400) > 70)
    hole = lambda c, d: f'<g CUT><path d="{path}" stroke="{c}" stroke-width="{118+d}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + (f'<ellipse cx="{x}" cy="{y}" rx="{(w+d/2)*r:.0f}" ry="{(h+d/2)*r:.0f}" fill="{c}"/>' if r > .01 else '') + '</g>'
    b += hole('#5a3a24', 16) + hole('#b98a5e', -10)
    if silk > 0: b += f'<g opacity="{silk:.2f}" CUT><path d="{path}" stroke="#fff" stroke-width="104" fill="none" opacity=".28" stroke-linecap="round"/><path d="M{x-w+26} {y+52}C{x-120} {y+22} {x+120} {y+22} {x+w-26} {y+52}C{x+w*.6:.0f} {y+h+4} {x-w*.6:.0f} {y+h+4} {x-w+26} {y+52}Z" fill="#f3ece4"/>' + g(WEB(12, 26, 78, .6), x + 30, y - 46, 1.) + f'<path d="M{x-170} {y+76}q40 -14 80 0t80 0t80 0t80 0M{x-120} {y+104}q40 -12 80 0t80 0t80 0" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/></g>'
    b += g(f'<path d="M-90 8C-70 -40 -30 -62 4 -58S70 -30 92 8Z" fill="#a9794a"/><circle cx="-30" cy="-22" r="9" fill="#c49763"/><circle cx="26" cy="-30" r="7" fill="#c49763"/>', 256, 184, max(.01, pile)); return over(im, '<clipPath id="soil"><path d="M0 178H1280V720H0Z"/></clipPath>' + b.replace('CUT', 'clip-path="url(#soil)"') + body)
def b_dig(t):
    a = t - T0(1202, 1); n = D_(1202, 1) + .9; u = .06 + .94 * ez(a, .0, n) * .5 + .47 * cl(a / n); u = min(1., u); p = spline(TUN, min(.999, u * .985)); q = spline(TUN, min(.999, u + .01)); r = math.degrees(math.atan2(-(q[1] - p[1]), q[0] - p[0])) if u < .97 else -90; e = ez(a, n, n + .35)
    clods = ''.join(f'<circle cx="{400-(i%5*26+30)*4*v:.0f}" cy="{170-430*v*(1-v)*(.6+i%3*.3):.0f}" r="{8+i%3*4}" fill="{("#8a5a34","#a4703f","#6f4526")[i%3]}" opacity="{1-ez(v,.8,1):.2f}"/>' for i in range(12) for v in [(t * 1.3 + i * .17) % 1]) if a < n else ''
    if e < .5: body = g(spider(t, r + 9 * sin(t * 10), pitch=78, go=1, dist=a * 420, way=r, reach=.62), p[0], p[1] + 8, .42)
    else: body = g(spider(t, -90, reach=.85, feet={0: WAVE(t)}, mouth=.5), 900, 640, .74)
    return cut(t, u, 0, body + clods, pile=.25 + .8 * u)
def b_silk(t):
    a = t - T0(1202, 2); n = D_(1202, 2) + .7; x, k = walk(t, 235, 1010, t - a - .2, t - a + n, 1.05); e = ez(a, n + .1, n + .4); im = view('bare', .5, 1, 1.0).copy(); full = view('room', .5, 1, 1.0); m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m); d.rectangle((0, 0, int(mix(x - 50, W, e)), H), fill=255); im.paste(full, (0, 0), m.filter(ImageFilter.GaussianBlur(26)))
    th = ''.join(f'<path d="M{x-110} {500+i*8}Q{x-240} {560+i*30} {x-340+i*20} {600+i*24}" stroke="#fff" stroke-width="4.5" fill="none" stroke-linecap="round" opacity="{1-e:.2f}"/>' for i in range(4)); hop_ = 34 * abs(sin((a - n) * 8)) * ez(a, n + .2, n + .4) * (1 - ez(a, n + 1.2, n + 1.4))
    return over(im, th + she(t, x, 616, 1.05, hop_, yaw=-72, look=-4, **k))
def sun_(x, y, t): return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{78+4*sin(t*3):.0f}" fill="#ffe9a3" opacity=".6"/><circle cx="{x:.0f}" cy="{y:.0f}" r="50" fill="#ffc93f"/>'
def c_hot(t):
    a = t - T0(1203, 0, .4); u = a / (D_(1203, 0) + 1.7); sx = mix(80, 1200, u); return zzz(cut(t, 1, 1, g(spider(t * .8, -72, reach=.74, h=56 + 3 * sin(t * 1.7), shut=True, nod=-8), 860, 652, .8), sun_(sx, 96 - 40 * sin(pi * u), t)), t, 960, 500)
FLY_ = lambda t: bird(t, KIN[1], k=.2 + .8 * sin(t * 8))
def c_pass(t):
    a = t - T0(1203, 1); n = D_(1203, 1); bx = mix(1500, -260, a / (n * .5 + 1.0)); l0 = n * .5 + .2; lx = -300 + 560 * max(0, a - l0); look_ = cl((bx - 640) / 400, -1, 1) if a < l0 else cl((lx - 640) / 400, -1, 1); y = .25 if a < l0 else -.5; duck = max(ez(abs(bx - 640), 360, 160), ez(abs(lx - 640), 420, 200)) if a > .2 else 0
    im = over(view('glade', .5, 1, 1.03), sun_(1110, 110, t) + den(640, 660, 1.08, *resident(t, [0] * 8, .84, gaze=(look_, y), lids=.5 * duck, wide=1.05)) + g(FLY_(t), bx, 170 + 24 * sin(t * 2), .72, -1) + under(lx, 684, 170) + g(lizard(t, a * 2.6), lx, 686, 1.05)); return im
def c_wait(t):
    a = t - T0(1203, 2); k = ez(a, 1.7, 3.9); im = Image.blend(view('glade', .5, 1, 1.03), view('dusk', .5, 1, 1.03), k); u = ez(a, .15, .5) * (1 - ez(a, 1.0, 1.15)); out = [0.] * 8; out[0] = u
    st_ = ''.join(f'<path d="M{178+i*20} -4q-10 -14 0 -26t0 -26" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity="{.9*ez(a,.55,.7)*(1-ez(a,1.3,1.6)):.2f}"/>' for i in range(3)); hot = ez(a, .75, .9) * (1 - ez(a, 1.5, 1.8)); sy = mix(120, 640, ez(a, .3, 4.0))
    return over(im, sun_(1130, sy, t) + '<path d="M0 456C230 430 540 468 790 450S1200 432 1280 454V560H0Z" fill="%s"/>' % hexmix('#8fbf62', '#97925f', k) * (sy > 380) + den(640, 660, 1.08, *resident(t, out, .84, gaze=(.8, -.3 + .5 * k), wide=1 + .25 * hot, lids=.42 * ez(a, 2.2, 2.8) + (1. if t % 2.6 < .13 else 0.)), ) + g(st_, 640, 660, 1.08))
def d_night(t):
    a = t - T0(1204, 0, .4); x, k = walk(t, 330, 700, t - a + .2, t - a + 2.2, .9); im = Image.blend(view('dusk', .5, 1, 1.0), view('night', .5, 1, 1.0), ez(a, 0, .8)); s = mix(.62, 1.05, ez(a, .1, 1.6)); q = ez(a, 0, .8); k['dist'] = a * 170
    im = over(im, f'<g opacity="{q:.2f}">{STARS(t)}{MOON(1090, mix(260, 130, ez(a, 0, 1.6)))}</g>' + tint(den(300, 604, .72), '#1f2a66', .5 * q) + she(t, x, mix(596, 640, ez(a, .1, 1.6)), s, yaw=-72, tone=tones(FUR, MOONLIT, q), mouth=.4 * ez(a, 1.2, 1.5) * (1 - ez(a, 2, 2.2)), **k)); return im
def eyeat(i):       # the middle of one of her eyes in front view
    az, el, _ = EYES[i]; f = 68 * cos(rad(el)) * cos(rad(az)) + 48; z = 85 + 63 * sin(rad(el)); return 72 * cos(rad(el)) * sin(rad(az)), f * sin(rad(16)) - z * cos(rad(16))
def d_eyes(t):
    a = t - T0(1204, 1); n = D_(1204, 1); c = n * .44 + .35
    if a < c:
        im = over(view('night', .55, 1, 1.25), MOON(1000, 130) + CLUMP(300, 640, .9) + g(cricket(t), 800, 610, 1.7) + g('<path d="M0 0V-150" stroke="#4f8f3d" stroke-width="12"/>' + ''.join(f'<circle cx="{44*cos(i*1.257):.0f}" cy="{-170+44*sin(i*1.257):.0f}" r="34" fill="#ff9ab5"/>' for i in range(5)) + '<circle cy="-170" r="24" fill="#ffd95a"/>', 520, 650, 1.2)); im = im.filter(ImageFilter.GaussianBlur(17 + 5 * sin(a * 5))); return big(im, pop(a, .5), 1060, 330, 170)
    s = mix(3.3, 3.5, ez(a, c, n)); y = 620; b = g(spider(t, -90, tone=MOONLIT, lids=.36 if a < c + .5 else 0., gaze=(.5 * sin(t * 2), 0)), 640, y, s); im = over(view('night', .5, .8, 1.5), b)
    for m, i in enumerate((3, 5, 7, 6, 4, 2, 1, 0)):
        p = pop(a, c + .35 + m * .19); ex, ey = eyeat(i); X, Y = 640 + ex * s, y + ey * s
        if p > .05: X += (X - 640) * (.34 if m < 6 else 1.15); Y += (-74 if m < 6 else 96) - (12 if m in (1, 4) else 0); T(im, str(m + 1), X, Y, max(8, int(62 * p)), 1, '#d2622a')
    return im
def d_hair(t):
    a = t - T0(1204, 2); on = ez(a, .4, .9); A, B_ = (-60, 640), (1340, 190); n = 74; o = ''; dx, dy = B_[0] - A[0], B_[1] - A[1]; L_ = math.hypot(dx, dy); ux, uy = dx / L_, dy / L_; w = 108; cl_ = lambda u: hexmix('#8d5a3b' if not .34 < u < .6 else '#f0903c', '#3a4690', .2); w_ = lambda u: w * (1 - .3 * u + .12 * math.exp(-((u - .47) / .12) ** 2))
    for i in range(n):
        for side in (-1, 1):
            u = (i + .5) / n; r = w_(u) * .92; x, y = A[0] + dx * u + uy * side * r * -1, A[1] + dy * u + ux * side * r; h = 96 + 46 * (sin(i * 12.99 + side) * 437.5 % 1); v = on * math.exp(-((u - ((a * .75 + .1) % 1.3)) / .16) ** 2) * 40 * sin(t * 46 + i * .8) + 4 * sin(t * 2 + i); nx, ny = -uy * side, ux * side; o += f'<path d="M{x:.0f} {y:.0f}Q{x+nx*h*.5+ux*26:.0f} {y+ny*h*.5+uy*26:.0f} {x+nx*h+ux*(54+v):.0f} {y+ny*h+uy*(54+v):.0f}" stroke="{cl_(u)}" stroke-width="{11-i%3}" fill="none" stroke-linecap="round"/>'
    seg = [(A[0] + dx * i / 40 - uy * w_(i / 40) * q, A[1] + dy * i / 40 + ux * w_(i / 40) * q) for q, R_ in ((1, range(41)), (-1, range(40, -1, -1))) for i in R_]; body = f'<path d="{poly(seg)}" fill="{cl_(0)}"/>'; mid_ = [(A[0] + dx * i / 40 - uy * w_(i / 40) * q, A[1] + dy * i / 40 + ux * w_(i / 40) * q) for q, R_ in ((1, range(14, 25)), (-1, range(24, 13, -1))) for i in R_]; body += f'<path d="{poly(mid_)}" fill="{cl_(.5)}"/>'
    body += ''.join(f'<path d="M{A[0]+dx*u+k_*-uy:.0f} {A[1]+dy*u+k_*ux:.0f}l{ux*46:.0f} {uy*46+8:.0f}" stroke="{hexmix("#b98359","#3a4690",.2)}" stroke-width="7" stroke-linecap="round" opacity=".8"/>' for u, k_ in ((i / 26, (i * 53 % 130) - 65) for i in range(1, 26)))
    r_ = ''.join(f'<ellipse cx="60" cy="700" rx="{r:.0f}" ry="{r*.62:.0f}" fill="none" stroke="#ffe08a" stroke-width="{20*(1-r/1500):.1f}" opacity="{on*(1-r/1300):.2f}"/>' for r in ((a * 520 + j * 325) % 1300 for j in range(4))); return over(view('night', .5, .3, 1.7).filter(ImageFilter.GaussianBlur(6)), r_ + o + body)
CR = (985, 622)
def ripples(x, y, t, o, n=4, R_=640): return ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r:.0f}" ry="{r*.2:.0f}" fill="none" stroke="#ffe08a" stroke-width="7" opacity="{o*(1-r/R_)*.95:.2f}"/>' for r in ((t * 300 + j * R_ / n) % R_ for j in range(n)))
def d_move(t):
    a = t - T0(1204, 3); on = ez(a, .3, .7); j = 26 * abs(sin(t * 7)) * (a > .4); b = STARS(t) + MOON() + ripples(CR[0], CR[1], t, on) + g(cricket(t), CR[0] + 24, CR[1] - 4 - j, .92, -1) + tint(CLUMP(CR[0] + 70, CR[1] + 50, .52), '#1f2a66', .5)
    return over(view('night', .5, 1, mix(1.0, 1.1, ez(a, 0, 2.6))), b + she(t, 370 + 1.6 * sin(t * 50) * on, 646, 1.22, yaw=-62, look=14 * on, tone=MOONLIT, wide=1 + .22 * on, mood=1 - 1.5 * on, buzz=on, gaze=(.9 * on, 0), lids=0.) + (big_mark(470, 300) if a > .7 else ''))
def e_hop(t):
    a = t - at(1205, 0)
    if a < 0: return d_move(t)      # the same picture, so that the leap falls on the word
    v = view('night', .5, 1, 1.1); sky = STARS(t) + MOON(); u = cl(a / .5); X = mix(370, CR[0] - 70, u)
    if a < .62:
        f = 250 * 4 * u * (1 - u); fly_ = {i: (REST[i % 4][1] * .95 * cos(rad(REST[i % 4][0])) + 30, (1 if i < 4 else -1) * REST[i % 4][1] * .95 * sin(rad(REST[i % 4][0])), -46 * sin(pi * u)) for i in range(8)} if 0 < u < 1 else None
        return over(v, sky + g(cricket(t), CR[0] + 24, CR[1] - 4 - 60 * ez(a, .3, .5), .92, -1) + tint(CLUMP(CR[0] + 70, CR[1] + 50, .52), '#1f2a66', .5) + she(t, X, 646, 1.22, f, yaw=-62, feet=fly_, tone=MOONLIT, wide=1.2, mood=1, mouth=.5, lids=0., pitch=16 - 10 * sin(pi * u)))
    c = 1 - ez(a, 1.05, 1.75); L_ = 1 - ez(a, 1.6, 2.7); sw = 6 * sin(t * 13) * (L_ > 0); gulp = ez(a, 2.7, 2.85) * (1 - ez(a, 2.95, 3.15)); x = CR[0] - 70 - 200 * ez(a, .9, 1.2); mx, my = 0, -24
    fe = ''.join(f'<path d="M{mx+q*9} {my}C{mx+q*30} {my-10-40*L_:.0f} {mx+q*(60+sw):.0f} {my-20-70*L_:.0f} {mx+q*(96+sw*2)*(.35+.65*L_):.0f} {my-10-(96+sw)*L_:.0f}" stroke="#a6c95a" stroke-width="5.5" fill="none" stroke-linecap="round"/>' for q in (-1, 1)) if L_ > .02 else ''
    b = she(t, x, 650, 1.36, 14 * gulp, yaw=-90, tone=MOONLIT, mood=1, mouth=.35 * ez(a, 3.2, 3.3) * (1 - ez(a, 3.7, 3.9)), lids=1. if gulp > .5 else 0., wide=1.1) + g(fe, x, 650, 1.36) if a > .95 else she(t, X, 646, 1.22, yaw=-62, tone=MOONLIT, wide=1.2, lids=0., pitch=mix(16, 30, ez(a, .62, .8)))
    dust = ''.join(f'<circle cx="{CR[0]-80+(170+70*(i%3))*cos(i*.7)*q:.0f}" cy="{CR[1]-70+(110+40*(i%2))*sin(i*.7)*q:.0f}" r="{(92-9*(i%4))*(1-.45*ez(a,1.0,1.7)):.0f}" fill="#8f86b8" opacity="{c:.2f}"/>' for i in range(20) for q in [ez(a, .5, 1.0) * .8 + .2]) + ''.join(f'<path d="M0 0C10 -12 30 -12 42 0C30 11 10 11 0 0Z" fill="{("#c98a45","#8f9a48","#5fa35c")[i%3]}" transform="translate({CR[0]-60+(120+i%4*60)*cos(i*1.1)*(a-.4)*1.6:.0f} {CR[1]-90-(210*sin(pi*cl((a-.5)/1.3)))*(.5+i%3*.3)+60*(a-.5):.0f}) rotate({t*260+i*50:.0f})" opacity="{c:.2f}"/>' for i in range(14)) if c > .02 else ''
    return over(v, sky + tint(CLUMP(CR[0] + 170, CR[1] + 40, .62), '#1f2a66', .5) + b + dust)
def bib(): return '<path d="M-36 -22C-20 -8 20 -8 36 -22L42 22C22 46 -22 46 -42 22Z" fill="#fff8ea" stroke="#d2452f" stroke-width="5" stroke-linejoin="round"/>' + g(heart(), 0, 14, .32)
def e_menu(t):
    a = t - T0(1205, 1); n = D_(1205, 1); it = (BEETLE(t), g(fly(t), 0, -34, 1.1), grub(t), g(cricket(t), -8, 0, .62)); hic = n + .55; bu = max(0, 1 - abs(a - hic - .2) / .26); w = ez(a, hic + .2, hic + .5); rub = lambda s: (190, s * 50 + 20 * sin(t * 7), 16 + 8 * cos(t * 7)); f = {0: tuple(mix(p, q, w) for p, q in zip((144, 113, 0), rub(1))), 4: tuple(mix(p, q, w) for p, q in zip((144, -113, 0), rub(-1)))} if w > 0 else None
    X = 430; b = STARS(t) + she(t, X, 640, 1.5, 22 * bu, yaw=-90, tone=MOONLIT, feet=f, gaze=(.7 - .7 * w, .5 * (1 - w)), mouth=.75 * bu, lids=.0 if bu or not w else (1. if t % 1.9 > .5 else 0), wide=1 + .2 * bu) + g(bib(), X, 640 + 13 * 1.5 - 22 * bu, 1.2)
    b += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".94"/>' for x, y, r in ((612, 420, 13), (648, 386, 21))) + '<path d="M690 90C800 50 1100 50 1180 100C1240 190 1240 330 1170 400C1060 450 800 450 700 400C640 330 640 180 690 90Z" fill="#fff" opacity=".94"/>'
    for i, s in enumerate(it):
        p = pop(a, .35 + i * .5); c = pop(a, .75 + i * .5); x, y = 800 + (i % 2) * 250, 215 + (i // 2) * 160
        if p > .02: b += g(s, x, y, 1.35 * p)
        if c > .02: b += g(f'<path d="M-20 0L-4 18L26 -22" stroke="#3f9a4f" stroke-width="13" fill="none" {OUT}/>', x + 86, y - 66, .9 * c)
    if bu > 0: b += ''.join(f'<circle cx="{X+60+i*46}" cy="{560-i*20}" r="{(12+i*7)*min(1,bu*1.5):.0f}" fill="#d8efc0" opacity="{.8*bu:.2f}"/>' for i in range(3))
    return over(view('night', .4, 1, 1.05), b)
def plant(x, y, s, u, c, t):
    """u: 0 nibbled and tired .. 1 upright and in flower."""
    r = 58 * (1 - u); lf = lambda px, py, f, k: g(f'<path d="M0 0C30 -46 90 -46 130 -10C90 22 30 24 0 0Z" fill="{hexmix("#a9b04e", "#57b04f", u)}"/>' + ''.join(f'<circle cx="{q}" cy="{v}" r="{12*(1-u):.1f}" fill="HOLE"/>' for q, v in ((44, -30), (84, -34), (70, 6))) + '<path d="M8 -2Q60 -16 118 -10" stroke="#3b7f3a" stroke-width="4" fill="none"/>', px, py, k, f, rot=f * (26 * (1 - u) - 14 * u)); st_ = f'<path d="M0 0C0 -80 {r*.1:.0f} -160 {r:.0f} {-226+r:.0f}" stroke="#4f8f3d" stroke-width="13" fill="none" stroke-linecap="round"/>'
    fl = ''.join(f'<ellipse cx="0" cy="-34" rx="19" ry="30" fill="{c}" transform="rotate({i*60})"/>' for i in range(6)) + '<circle r="19" fill="#ffd95a"/>'; return g(st_ + lf(0, -54, 1, .95) + lf(0, -84, -1, .9) + lf(r * .15, -140, 1, .75) + g(fl, r, -226 + r, .25 + .85 * u, rot=r + 5 * sin(t * 2 + x)), x, y, s)
def e_help(t):
    a = t - T0(1205, 2); n = D_(1205, 2); im = view('dawn', .55, 1, 1.05); P = ((230, 640, 1.15, '#ff8fae', .5), (478, 624, 1.0, '#c78fe8', .8), (1090, 640, 1.2, '#ffb14a', 1.1)); b = ''
    for i, (x, y, s, c, d) in enumerate(P):
        u = ez(a, d, d + 1.1); b += plant(x, y, s, u, c, t).replace('HOLE', '#d9c79a'); go = ez(a, d - .1, d + .8)
        if go < 1: b += g((BEETLE(t), grub(t), BEETLE(t, '#4c78c8'))[i], x + 40 + (-1 if i < 2 else 1) * 500 * go, y - 6 - 120 * abs(sin(go * 9)) * (go > 0), .95, 1 if i == 2 or go <= 0 else -1)
    k = ez(a, 1.9, 2.4); return over(im, b + she(t, 800, 652, 1.2, 26 * abs(sin(t * 6)) * k * (1 - ez(a, n + 1.0, n + 1.3)), yaw=-90, feet={0: WAVE(t), 4: WAVE(t + .2, -1)} if k > .5 else None, mouth=.6 * k, gaze=(sin(t * 2) * (1 - k), .3)) + ''.join(heart_(x, y - 40 * ((a * .5 + i * .3) % 1), .5 * k * (1 - (a * .5 + i * .3) % 1)) for i, (x, y) in enumerate(((370, 300), (690, 240), (980, 280)))))
def lamp_(t, x, y): return f'<path d="M{x} -10V{y-60}" stroke="#7b5129" stroke-width="6"/>' + g(f'<circle r="130" fill="#ffe9a3" opacity="{.2+.04*sin(t*3):.2f}"/><path d="M-34 -52H34L40 40C40 62 -40 62 -40 40Z" fill="#fff8dc" opacity=".75" stroke="#c98a1c" stroke-width="5"/><path d="M-38 -66H38V-50H-38Z" fill="#c98a1c"/>' + g(f'<ellipse rx="13" ry="8" fill="#3a2416"/><circle cx="-12" cy="2" r="10" fill="#ffe14a"/>', 6 * sin(t * 1.7), 6 * cos(t * 2.3)), x, y)
def seam(t, o): return f'<g opacity="{o:.2f}">' + ''.join(f'<path d="M{x} {y}l{d} 14l{-d} 14l{d} 14" stroke="#ffe0b8" stroke-width="5.5" fill="none" {OUT}/>' for x, y, d in ((-66, -176, 12), (58, -180, -12), (0, -214, 11))) + '</g>'
def f_tight(t):
    a = t - T0(1206, 0, .4); n = D_(1206, 0); u = ez(a, .3, n * .8); puff = 1 + .24 * u + .03 * sin(t * 9) * u; s = 1.32; q = cl((a - n * .8) / .4); st_ = ''.join(g('<path d="M0 -20L5 -5L20 0L5 5L0 20L-5 5L-20 0L-5 -5Z" fill="#ffe14a"/>', 640 + (230 + 90 * q) * cos(v), 420 - (190 + 80 * q) * sin(v), 1.3 * (1 - q)) for v in (.5, 1.1, 2.0, 2.6)) if 0 < q < 1 else ''
    return over(view('room', .5, 1, 1.05), lamp_(t, 1060, 180) + she(t, 640, 640, s, yaw=-90, fat=puff, wide=1 + .2 * u, mood=1 - 1.7 * u, gaze=(0, -.4 * u), h=76 + 8 * u) + g(seam(t, ez(u, .5, 1)), 640, 640, s) + st_)
def f_back(t):
    a = t - T0(1206, 1); r = 180 * ez(a, .4, 1.5); w = lambda i: 26 * sin(t * 5 + i * 1.4) * ez(a, 1.6, 1.9); feet = {i: (REST[i % 4][1] * .8 * cos(rad(REST[i % 4][0])) + w(i), (1 if i < 4 else -1) * REST[i % 4][1] * .8 * sin(rad(REST[i % 4][0])) + w(i + 3), 0) for i in range(8)} if r > 0 else None
    return over(view('room', .5, 1, 1.05), lamp_(t, 1060, 180) + under(640, 636, 250) + g(spider(t, -64, roll=r, feet=feet, lids=0., fat=1.12, reach=mix(1, .8, ez(a, 0, .4)), wide=1.1 if a > 1.2 else 1, mood=1), 640, 640 - 26 * sin(pi * r / 180) - 6 * r / 180, 1.32))
CURL = lambda q, k=.8, ph=0., m=0.: {i: (REST[i % 4][1] * k * cos(rad(REST[i % 4][0])) + m * sin(ph + i), (1 if i < 4 else -1) * REST[i % 4][1] * k * sin(rad(REST[i % 4][0])), q) for i in range(8)}
def f_out(t):
    a = t - T0(1206, 2); n = D_(1206, 2); u = ez(a, .3, n + .3); r = 180 * (1 - ez(a, n + .2, n + 1.0)); c = ez(a, 0, .5); x = mix(500, 850, u); feet = CURL(0, .8, t * 6, 22 * (u < 1)) if r > 1 else None; sh_ = under(480, 636, 250) + g(spider(0, -64, roll=180, feet=CURL(0, .74), tone=tones(FUR, OLD_, c), bare=True, fat=1.12), 480, 634, 1.32, o=mix(1, .86, u))
    new = under(x + 20, 640, 240 * ez(u, .3, .7)) + g(spider(t, -64, roll=r, feet=feet, tone=tones(FUR, NEW, c), mood=1, wide=1.05), x, 636 - 40 * sin(pi * r / 180), mix(1.0, 1.24, u)); return over(view('room', .5, 1, 1.05), lamp_(t, 1060, 180) + new + sh_)
def f_new(t):
    a = t - T0(1206, 3); y = 360 * ez(a, .5, 2.5); yaw = -128 - y; s = 1.2; M = (330, 372); refl = g(spider(t, 180 - yaw, tone=NEW, mouth=.4 * ez(a, 2.5, 2.8)), M[0] + 6, 560, .92)
    mir = f'<path d="M{M[0]-120} 640L{M[0]-80} 560M{M[0]+120} 640L{M[0]+80} 560" stroke="#a5652f" stroke-width="20" stroke-linecap="round"/><ellipse cx="{M[0]}" cy="{M[1]}" rx="196" ry="244" fill="#c98a3c"/><clipPath id="mir"><ellipse cx="{M[0]}" cy="{M[1]}" rx="174" ry="222"/></clipPath><g clip-path="url(#mir)"><rect x="100" y="100" width="480" height="560" fill="#dff0f2"/><path d="M100 520H600V700H100Z" fill="#f3ece4"/>{refl}<path d="M210 230L300 150M200 320L390 150" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".6"/></g>'
    hang = g('<path d="M0 -150V-120M0 -120C24 -112 20 -96 0 -96L-90 -56H90L0 -96" stroke="#7b5129" stroke-width="9" fill="none" stroke-linejoin="round" stroke-linecap="round"/>' + g(spider(0, -90, tone=OLD_, bare=True, reach=.72, h=110), 0, 92, .66, rot=2 * sin(t * 1.6)), 1090, 230); sp_ = ''.join(g('<path d="M0 -26L6 -6L26 0L6 6L0 26L-6 6L-26 0L-6 -6Z" fill="#ffe14a"/>', 830 + 250 * cos(i * 1.05 + .4), 420 - 190 * abs(sin(i * 1.05 + .4)) - 20, (.6 + .5 * sin(t * 5 + i * 2)) * ez(a, 1.2, 1.6)) for i in range(6))
    hop_ = 20 * abs(sin(t * 7)) * ez(a, 2.6, 2.8); return over(view('room', .5, 1, 1.05), mir + hang + she(t, 810, 652, s, hop_, yaw=yaw, tone=NEW, mouth=.4 * ez(a, 2.5, 2.8), go=1 if 0 < y < 360 else None, dist=a * 260) + sp_)
def frame_(x, y, w, h, body, o=1.): return f'<path d="M{x} {y-h/2-46}V{y-h/2}" stroke="#7b5129" stroke-width="5"/><circle cx="{x}" cy="{y-h/2-48}" r="7" fill="#5a3a24"/>' + f'<rect x="{x-w/2-18}" y="{y-h/2-18}" width="{w+36}" height="{h+36}" rx="14" fill="#c98a3c"/><rect x="{x-w/2-8}" y="{y-h/2-8}" width="{w+16}" height="{h+16}" rx="8" fill="#8a5a2e"/><rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" fill="#f3e6c8"/>{body}'
GLASS = '<g fill="#ffffff" fill-opacity=".25" stroke="#5a3a24" stroke-width="6"><circle cx="-28" cy="-72" r="29"/><circle cx="28" cy="-72" r="29"/></g>'; TASH = '<path d="M0 -30C-14 -44 -38 -42 -56 -20C-38 -17 -14 -17 0 -27C14 -17 38 -17 56 -20C38 -42 14 -44 0 -30Z" fill="#e9dfd0"/>'; HATP = '<path d="M-62 -122H62V-134H-62ZM-40 -134L-36 -190H36L40 -134Z" fill="#4a3a35"/><path d="M-40 -136H40V-148H-39Z" fill="#c8553d"/>'; SKUL = '<path d="M-52 -118C-60 -150 -30 -166 0 -164S60 -150 52 -118C30 -132 -30 -132 -52 -118Z" fill="#6fae4a"/><path d="M-6 -160C-14 -196 -30 -200 -44 -204C-36 -180 -20 -166 -6 -160ZM4 -160C10 -200 30 -206 44 -212C40 -184 20 -166 4 -160Z" fill="#57a85c"/>'
def g_family(t):
    a = t - T0(1207, 0, .4); X = 560 * ez(a, .4, D_(1207, 0) + .6); SE = [tones(FUR, dict(c='#a98e6c', d='#8a7252', l='#cbb491', o='#c9a56e'), k) for k in (.25, .55, .8, 1.)]; b = ''
    for i, (ex, y, w) in enumerate(((GLASS, 300, 270), (HATP + TASH, 270, 280), (SKUL, 306, 270), ('', 276, 290))): x = 230 + i * 390 - X; b += f'<clipPath id="fr{i}"><rect x="{x-w/2:.1f}" y="{y-w*.47:.1f}" width="{w}" height="{w*.94:.1f}"/></clipPath>' + frame_(x, y, w, w * .94, f'<g clip-path="url(#fr{i})">' + g(spider(t + i * 1.3, -90, tone=SE[i], reach=.72), x, y + 88, .98) + g(ex, x, y + 88, .98) + '</g>') + (g(LEAF(-36, 0, .3, -40, '#a9b070', '#7f8a4e') + LEAF(36, 0, .3, 40, '#a9b070', '#7f8a4e'), x, y + 126, 1) if i == 3 else '')
    sx, k = walk(t, 250, 640, t - a + .4, t - a + D_(1207, 0) + .6, .92); return over(view('wall_', .3 + .25 * ez(a, .4, 3), 1, 1.1), b + she(t, sx, 676, .86, yaw=-60, look=-10, nod=-14, gaze=(.2, .9), **k))
def g_dino(t):
    a = t - T0(1207, 1); q = ez(a, .2, 1.8); im = over(view('old', .4 + .02 * a, 1, 1.0), sauro(t, 330, 676, .92, bend=.12 + .74 * q) + she(t, 890, 660, .78, 40 * abs(sin(t * 6)) * ez(a, 2.0, 2.2) * (1 - ez(a, 2.9, 3.1)), yaw=mix(-70, -110, q), look=-14 * q, nod=-10, gaze=(-.8 * q, .7), wide=1 + .15 * q, feet={4: WAVE(t, -1)} if a > 2.0 else None)); return im
CASE = '<path d="M-16 -62C-16 -82 16 -82 16 -62" stroke="#5a3a24" stroke-width="8" fill="none"/><rect x="-46" y="-62" width="92" height="62" rx="10" fill="#d2622a"/><path d="M-26 -62V0M26 -62V0" stroke="#8a3d18" stroke-width="7"/><rect x="-13" y="-42" width="26" height="20" rx="4" fill="#ffe08a"/>'
RIDE = (('SA', -58, -14), ('AF', 22, 4), ('IN', 79, 19), ('AU', 134, -26)); VW = (24., 2., 1.24)
def rider(t, i, x, y, s, wave_=1): return under(x, y, 180 * s, .3) + g(spider(t + i * .8, -90, feet={0: WAVE(t + i)} if wave_ else None, mood=1, mouth=.3 * wave_), x, y, s) + g(CASE, x - 225 * s, y + 4 * s, 1.25 * s)
def g_drift(t):
    a = t - T0(1207, 2); age = 122 - 74 * ez(a, .4, D_(1207, 2) + 1.0); im = co.paint(age, *VW, glow={p: .4 * (1 - ez(a, .3, 1.2)) for p in ('africa', 'south', 'india', 'australia')}); return co.note(over(im, ''.join(rider(t, i, *(lambda q: (q[0], q[1] + 24))(co.spot(lon, lat, b, age, VW)), .27 * max(.02, pop(a, .1 + i * .14)), a > .8 + i * .2) for i, (b, lon, lat) in enumerate(RIDE))))
def g_boats(t):
    a = t - T0(1207, 3); age = 48 * (1 - ez(a, 0, D_(1207, 3) + 1.3)); v = tuple(mix(p, q, ez(a, 0, 1.4)) for p, q in zip(VW, (20., -6., 1.42))); im = co.paint(age, *v); b = ''
    for i, (bk_, lon, lat) in enumerate(RIDE):
        sea_ = (((-250, 40), (130, 80)), ((-210, 60), (130, 120)), ((-130, 90), (70, 100)), ((-200, 40), (30, 130)))[i]
        x, y = co.spot(lon, lat, bk_, age, v); y += 24; r = 5 * sin(t * 2.4 + i); k = max(.02, pop(a, .3 + i * .16)); sail = f'<path d="M0 0V-190" stroke="#7a5230" stroke-width="11" stroke-linecap="round"/><path d="M10 -184C70 -160 {104+10*sin(t*3+i):.0f} -110 {96+8*sin(t*3+i):.0f} -56L10 -48Z" fill="{("#fff3d6","#ffd9b0","#dff0ff","#ffe0ea")[i]}" stroke="#7a5230" stroke-width="4"/><path d="M0 -190l-44 -14l44 -16Z" fill="#d2452f"/>'
        b += ''.join(f'<path d="M{x+sea_[j//2][0]+j%2*34+9*sin(t*2+j+i):.0f} {y+sea_[j//2][1]+j%2*24}q14 -13 28 0t28 0" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"/>' for j in range(4)) + g(g(sail, 52, 6, .74 * k) + rider(t, i, 0, 0, .31), x, y, 1, rot=r)
    return co.note(over(im, b))
def h_flee(t):
    a = t - T0(1208, 0, .4); run = ez(a, 1.5, 3.1); lx = mix(-260, 290, ez(a, .1, 1.3)); x = mix(640, 1110, run); s = mix(1.0, .5, run); y = mix(650, 560, run); hid = run >= 1; j = 60 * sin(pi * cl((a - 1.15) / .3)); D__ = (1100, 560, .56)
    puff = ''.join(f'<circle cx="{mix(640,1110,cl(run-.07-i*.06))-20:.0f}" cy="{mix(640,556,cl(run-.07-i*.06))-10:.0f}" r="{(16+i*5)*s*1.6:.0f}" fill="#e9d6b0" opacity="{.8*(1-i/7)*(run>.05)*(run<.99):.2f}"/>' for i in range(7))
    d_ = den(*D__, *resident(t, [0.] * 8, .8, wide=1.1, gaze=(-.8, 0)) if hid else ('', '')); sp_ = '' if hid else she(t, x, y, s, j, yaw=-118 if a < 1.35 else -52, wide=1.25 if 1.0 < a < 1.5 else 1, mood=-.5 if a > 1.0 else 1, gaze=(-.9 if a < 1.4 else .5, 0), go=1 if run > 0 else None, dist=run * 1300, lids=0. if a > .9 else None)
    return over(view('glade', .5, 1, 1.0), d_ + puff + sp_ + (big_mark(700, 330) if 1.0 < a < 1.6 else '') + under(lx, 664, 180) + g(lizard(t, a * 2 if a < 1.3 else None, head=ez(a, 3.2, 3.5)), lx, 666, 1.1) + (g(f'<path d="M-24 -30C-24 -66 30 -66 28 -30C26 -8 2 -8 2 16" stroke="#d2452f" stroke-width="15" fill="none" {OUT}/><circle cx="2" cy="44" r="10" fill="#d2452f"/>', 520, 500, pop(a, 3.3)) if a > 3.3 else ''))
KID_ = dict(look='hat', cloth='#4fa3c8', trim='#7a5230', skin='#e3b088', hair='#5b3a22'); BINO = g('<rect x="-20" y="-13" width="32" height="26" rx="6" fill="#39434f"/><circle cx="16" cy="0" r="13" fill="#5b6a7a"/><circle cx="16" cy="0" r="8" fill="#8fd0ea"/>', 24, -146)
BOULDER = g('<path d="M-210 20C-230 -90 -170 -230 -40 -262C90 -290 190 -190 214 -70C226 -10 214 20 190 24Z" fill="#a39a92"/><path d="M190 24C214 20 226 -10 214 -70C190 -190 90 -290 -20 -266C90 -220 130 -90 100 24Z" fill="#877e77"/><path d="M-130 -110q30 -60 84 -84M-60 -40q30 -20 70 -20" stroke="#c4bcb4" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M-200 20C-180 -20 -120 -22 -96 20Z" fill="#6fae4a"/><path d="M120 24C130 -8 180 -10 196 24Z" fill="#5f9a40"/>')
def kid(t, x, y, s, f=1, w=0., arms=(12, -12), extra='', **k): return under(x, y, 50 * s) + g(person(t, w, arms, extra=extra, **{**KID_, **k}), x, y, s, f)
def h_meet(t):
    a = t - T0(1208, 1); x = mix(-90, 300, ez(a, 0, 1.6)); w = (x + 90) / 95 if a < 1.6 else 0; see = ez(a, 1.5, 1.7); return over(view('glade', .45 + .05 * ez(a, 0, 2), 1, 1.05), kid(t, x, 660 - 24 * sin(pi * cl((a - 1.5) / .35)), 2.0, 1, w, (mix(12, 150, see), mix(-12, -150, see)), PACK) + CLUMP(700, 670, .5) + she(t, 980, 652, .95, 30 * sin(pi * cl((a - 1.65) / .35)), yaw=-116, gaze=(-.8 * see, .2), wide=1 + .18 * see, mood=1 - 1.2 * see))
def h_far(t):
    a = t - T0(1208, 2); n = D_(1208, 2); no = pop(a, n * .55 + .2); p = ez(a, .4, 1.3); dots_ = f'<path d="M330 420H{mix(330, 830, p):.0f}" stroke="#fff" stroke-width="13" stroke-dasharray="3 27" stroke-linecap="round"/>' + (f'<path d="M352 394L324 420L352 446M808 394L836 420L808 446" stroke="#fff" stroke-width="12" fill="none" {OUT}/>' if p > .98 else '')
    hand_ = '<circle r="104" fill="#fff8ea" stroke="#c29a4b" stroke-width="8"/>' + g(openhand(), 0, 18, .19) + '<path d="M-62 -62L62 62" stroke="#d2452f" stroke-width="17" stroke-linecap="round"/>'
    return over(view('glade', .5, 1, 1.05), kid(t, 190, 664, 1.9, 1, 0, (138, 134), PACK + BINO) + she(t, 1010, 652, 1.0, yaw=-108, gaze=(-.7, .1), look=6 * sin(t * 1.5)) + dots_ + (g(hand_, 580, 230, no) if no > .02 else ''))
def h_wave(t):
    a = t - T0(1208, 3); pk = ez(a, .1, .5) * (1 - ez(a, .95, 1.1)) + ez(a, 1.7, 2.2); w = ez(a, 2.2, 2.5); X = mix(560, 395, pk); S = mix(720, 930, pk); f = {0: WAVE(t)} if w > .5 else None; sc = ez(a, .7, .85) * (1 - ez(a, 1.8, 2.1))
    im = over(view('glade', .5, 1, 1.05), kid(t, X, 664, 1.95, 1, 0, (12 if w < .5 else 148 + 18 * sin(t * 9), -12), PACK, mood=1 if sc < .5 else .1) + she(t, S, 656, 1.02, yaw=-90, gaze=(-.8 * (1 - w), .3), wide=1 + .25 * sc, mood=1 - 1.4 * sc, feet=f, mouth=.4 * w) + g(BOULDER, 640, 664, 1.0) + (big_mark(420, 220) + big_mark(900, 330) if .7 < a < 1.15 else '') + heart_(640, 290 - 10 * sin(t * 3), ez(a, 2.4, 2.8) * .8)); return im
def i_dawn(t):
    a = t - T0(1209, 0, .4); n = D_(1209, 0); x, k = walk(t, 170, 560, t - a, t - a + n + .3, 1.0); im = Image.blend(view('night', .5, 1, 1.0), view('dawn', .5, 1, 1.0), ez(a, 0, 1.4)); y_ = sin(pi * cl((a - 1.0) / 1.2)); return over(im, sun_(1010, mix(520, 210, ez(a, 0, n + 1)), t) + '<path d="M0 456C230 430 540 468 790 450S1200 432 1280 454V560H0Z" fill="#a3a964"/>' + den(960, 610, .82) + she(t, x, 660, 1.0, yaw=-72, mouth=.95 * y_, lids=.9 * y_ if y_ > .05 else None, tone=tones(MOONLIT, FUR, ez(a, 0, 1.4)), **k))
GOES = (3, 2, 1, 0, 4, 5, 6, 7)       # which leg goes in on each number, from the right side of the page to the left
COUNT = lambda n: at(1209, 2 + n // 4) + D_(1209, 2 + n // 4) * (n % 4) / 4
def i_count(t):
    a = t - T0(1209, 1); out = [1.] * 8; X, Y, S = 640, 690, 1.2
    for n, i in enumerate(GOES): out[i] = 1 - ez(t, COUNT(n) - .04, COUNT(n) + min(.42, D_(1209, 2 + n // 4) / 4 + .05))
    dark = .1 + .7 * ez(t, COUNT(0), COUNT(7) + .3); n0 = sum(t >= COUNT(n) - .04 for n in range(8)); jo = 7 * max(0, 1 - abs(t - COUNT(max(0, n0 - 1)) - .15) / .15); im = over(view('dawn', .5, 1, 1.03), den(X, Y, S, *resident(t, out, dark, mood=1, gaze=(0, .1), dy=jo, lids=0. if a > .3 else None, mouth=.3 * (t < at(1209, 2)))))
    for n in range(8):
        p = pop(t, COUNT(n) - .04)
        if p > .05: v = rad(9 + n * 23.2); T(im, str(n + 1), X + 330 * cos(v), Y - 60 - 318 * sin(v), max(8, int((104 if n == n0 - 1 else 72) * p)), 1, '#d2622a' if n == n0 - 1 else '#8a4a1c')
    return im
def i_bye(t):
    a = t - T0(1209, 4); u = ez(a, .3, .7); out = [0.] * 8; w = {0: (60, 226 + 26 * sin(t * 9), 205)} if u > .5 else {}; out[0] = u; im = over(view('dawn', .5, 1, 1.03), den(640, 690, mix(1.2, 1.12, ez(a, 0, 2)), *resident(t, out, .76, feet=w, gaze=(.1, .2), lids=1. if (a * 1.0) % 1.7 > 1.55 else 0.)) + ''.join(heart_(x, 330 - 50 * ((a * .5 + i * .33) % 1), .55 * (1 - (a * .5 + i * .33) % 1)) for i, x in enumerate((230, 1040, 1120)))); return label_(im, 'לְהִתְרָאוֹת!', 640, 100, ez(a, .1, .6), 88)
film.SCENES.update({'bare': ROOM.split('<g transform')[0] + '<path d="M150 700C400 640 1200 640 1450 700C1400 850 1100 900 800 900S200 850 150 700Z" fill="#96693f"/>', 'wall_': '<rect width="1600" height="900" fill="#b98a5e"/>' + ''.join(f'<path d="M0 {y}q200 -30 400 0t400 0t400 0t400 0" stroke="#a87a50" stroke-width="16" fill="none" opacity=".7"/>' for y in (120, 300, 480)) + '<path d="M0 700C400 670 1200 670 1600 700V900H0Z" fill="#efe6dc"/><path d="M80 770q90 -22 180 0t180 0t180 0t180 0t180 0t180 0t180 0t180 0" stroke="#fff" stroke-width="9" fill="none"/>'})
# ---- pictures for the page. js/maze.js lays the game's pictures on a board of 600 x 900.
def section():
    """The burrow of the film cut open, as a drawing of 800 x 600."""
    p = 'M' + 'L'.join(f1(spline(TUN, i / 24 * .999)) for i in range(25)); w = lambda c, d: f'<g clip-path="url(#s2)"><path d="{p}" stroke="{c}" stroke-width="{118+d}" fill="none" stroke-linecap="round"/><ellipse cx="870" cy="540" rx="{270+d/2}" ry="{142+d/2}" fill="{c}"/></g>'
    return f'<g transform="scale(.6667)">{GLADE}</g><g transform="translate(-196 -16) scale(.86)"><clipPath id="s2"><path d="M0 178H1280V760H0Z"/></clipPath><g clip-path="url(#s2)">{strata(1280, 760)}</g><path d="M200 186H1200" stroke="#6fae4a" stroke-width="24"/>{w("#5a3a24", 16)}{w("#b98a5e", -10)}<path d="{p}" stroke="#fff" stroke-width="100" fill="none" opacity=".28" clip-path="url(#s2)"/><path d="M632 592C750 562 990 562 1108 592C1030 690 710 690 632 592Z" fill="#f3ece4"/>{g(WEB(12, 26, 78, .6), 780, 484)}<path d="M700 616q40 -14 80 0t80 0t80 0t80 0" stroke="#fff" stroke-width="6" fill="none"/><path d="M175 190C195 142 235 120 269 124S335 152 357 190Z" fill="#a9794a"/>{g(spider(1., -90, feet={0: WAVE(1.)}, reach=.9), 890, 640, .86)}</g>'
def number(n, x, y, s=50): return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" font-family="Arial, sans-serif" font-weight="bold" font-size="{s}" fill="#d2622a" stroke="#fff" stroke-width="9" paint-order="stroke" stroke-linejoin="round">{n}</text>'
def bed(asleep=False):
    """The soft round room at the end of the maze: a nest of silk, a pillow and a blanket."""
    her = g(spider(1., -90, pitch=8, reach=.5, h=66, shut=True), 0, 26, .74) if asleep else ''; return '<circle r="146" fill="#f3ece4"/>' + ''.join(f'<path d="M{r} 0A{r} {r*.94:.0f} 0 1 1 {r*cos(1.9):.0f} {r*.94*sin(1.9)*-1:.0f}" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" transform="rotate({r*3})"/>' for r in (132, 108)) + '<ellipse cx="0" cy="-34" rx="86" ry="46" fill="#ffd3dc"/><ellipse cx="0" cy="-40" rx="72" ry="33" fill="#ffe6eb"/>' + her + '<path d="M-104 22C-60 4 60 4 104 22C110 92 60 124 0 124S-110 92 -104 22Z" fill="#7fb7d8"/><path d="M-104 22C-60 4 60 4 104 22L102 46C60 28 -60 28 -102 46Z" fill="#fff8ea"/>' + g(heart(), 0, 82, .5)
def art():
    A = HERE + '/../../assets/'; t = 1.; sprite = lambda y, d, p, r, w: alone(320, 300, g(spider(1., yaw=y, pitch=p, reach=r, h=70, go=1 if d else None, dist=d, way=w), 160, 170, .7))
    plate = '<ellipse cx="400" cy="420" rx="330" ry="150" fill="#fff"/><ellipse cx="400" cy="416" rx="318" ry="141" fill="#eef4f7"/><ellipse cx="400" cy="412" rx="236" ry="98" fill="#fff"/>' + ''.join(f'<circle cx="{400+278*cos(i*pi/12):.0f}" cy="{414+120*sin(i*pi/12):.0f}" r="8" fill="#6fa8d8"/>' for i in range(24)); cloth = '<rect width="800" height="600" fill="#ffe9b8"/><path d="M0 190H800V600H0Z" fill="#e8604f"/>' + ''.join(f'<path d="M{x} 190h80v410h-80Z" fill="#fff" opacity=".35"/>' for x in range(0, 800, 160)) + ''.join(f'<path d="M0 {y}H800v82H0Z" fill="#fff" opacity=".35"/>' for y in (190, 354, 518))
    tag = ''.join(number(n + 1, x, y) for n, (x, y) in enumerate(((690, 420), (712, 488), (640, 560), (530, 590), (270, 590), (160, 560), (88, 488), (110, 420))))
    P = {'tarantula': doc(1200, 800, 'glade', den(830, 700, 1.0) + she(t, 480, 728, 1.45, yaw=-78, feet={4: WAVE(t, -1)}, mouth=.5), 110),
         **{'tarantula-maze-' + n: sprite(*v) for n, v in dict(down=(-90, 100, 46, .8, -90), down2=(-90, 25, 46, .8, -90), up=(90, 25, 60, .9, 90), up2=(90, 125, 60, .9, 90), side=(-78, 0, 40, .76, 0), side2=(-78, 100, 40, .76, 0)).items()},
         'tarantula-maze-bed': alone(300, 300, g(bed(), 150, 150)), 'tarantula-maze-home': alone(300, 300, g(bed(True), 150, 150)),
         'tarantula-maze-firefly': alone(120, 120, '<circle cx="60" cy="60" r="58" fill="#ffe14a" opacity=".3"/><circle cx="60" cy="60" r="38" fill="#ffe14a" opacity=".45"/><path d="M58 44C40 14 18 20 26 38C32 50 46 52 58 50ZM62 44C80 14 102 20 94 38C88 50 74 52 62 50Z" fill="#eef8ff"/><ellipse cx="60" cy="76" rx="15" ry="19" fill="#ffd21f"/><ellipse cx="60" cy="54" rx="13" ry="14" fill="#4a3322"/><circle cx="60" cy="38" r="13" fill="#4a3322"/><circle cx="55" cy="37" r="4.4" fill="#fff"/><circle cx="65" cy="37" r="4.4" fill="#fff"/><circle cx="55.6" cy="37.6" r="2.2" fill="#1b120c"/><circle cx="65.6" cy="37.6" r="2.2" fill="#1b120c"/>'),
         'tarantula-maze-ground': alone(600, 900, strata(600, 900) + '<rect width="600" height="74" fill="#9adbea"/>' + CLUMP(60, 80, .26) + CLUMP(540, 80, .3) + '<path d="M0 74H600V92H0Z" fill="#6fae4a"/>' + ''.join(f'<path d="M{x} 78q{-6+x%5*3} -14 {-4+x%7*2} -26" stroke="#7fbf55" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in range(12, 600, 31))),
         'fact-tarantula-legs': doc(800, 600, 'glade', she(t, 400, 510, 1.18, yaw=-90, pitch=22) + tag, 130),
         'fact-tarantula-burrow': alone(800, 600, section()),
         'fact-tarantula-hair': doc(800, 600, 'night', MOON(690, 90, .8) + ''.join(f'<path d="M{400+s*(310+i*36)} {200-i*26}q{s*34} {90+i*20} 0 {180+i*52}" stroke="#ffe08a" stroke-width="10" fill="none" stroke-linecap="round" opacity="{1-i*.28:.2f}"/>' for s in (-1, 1) for i in range(2)) + g(spider(t, -90, buzz=.8, reach=.82), 400, 470, 1.62), 130),
         'fact-tarantula-molt': doc(800, 600, 'room', under(225, 480, 165) + g(spider(0, -70, tone=OLD_, bare=True), 225, 480, .8) + she(t, 545, 545, 1.02, yaw=-106, tone=NEW), 130),
         'fact-tarantula-old': doc(800, 600, 'old', sauro(t, 215, 560, .72, bend=.7) + she(t, 590, 556, .6, yaw=-105, feet={4: WAVE(t, -1)}, gaze=(-.6, .6)), 130),
         'fact-tarantula-giant': alone(800, 600, cloth + plate + g(spider(t, -90, pitch=36, reach=1.12), 400, 392, 1.28))}
    P = {n: re.sub(r' d="([^"A]*)"', lambda m: ' d="' + re.sub(r'-?\d+\.\d+', lambda v: str(round(float(v[0]))), m[1]) + '"', s) for n, s in P.items()}      # whole units are fine enough, and the files stay small
    for n, s in P.items(): open(A + n + '.svg', 'w').write(s)
    c = 5; sh = Image.new('RGB', (c * 384, -(-len(P) // c) * 300), '#88aacc')
    for i, (n, s) in enumerate(P.items()):
        w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); W_ = min(376, 292 * w // h); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W_, output_height=W_ * h // w))).convert('RGBA'); sh.paste(im, (i % c * 384, i // c * 300), im); print(n, len(s) // 1024, 'KB')
    sh.save('out/tarantula-art.png')
SHOTS = [(0, a_title), (at(1201, 0) - .3, a_peek), (at(1201, 3) - .1, a_meet), (T0(1202, 0, .4), b_web), (T0(1202, 1), b_dig), (T0(1202, 2), b_silk), (T0(1203, 0, .4), c_hot), (T0(1203, 1), c_pass), (T0(1203, 2), c_wait), (T0(1204, 0, .4), d_night), (T0(1204, 1), d_eyes), (T0(1204, 2), d_hair), (T0(1204, 3), d_move), (at(1205, 0) - .5, e_hop), (T0(1205, 1), e_menu), (T0(1205, 2), e_help),
         (T0(1206, 0, .4), f_tight), (T0(1206, 1), f_back), (T0(1206, 2), f_out), (T0(1206, 3), f_new), (T0(1207, 0, .4), g_family), (T0(1207, 1), g_dino), (T0(1207, 2), g_drift), (T0(1207, 3), g_boats), (T0(1208, 0, .4), h_flee), (T0(1208, 1), h_meet), (T0(1208, 2), h_far), (T0(1208, 3), h_wave), (T0(1209, 0, .4), i_dawn), (T0(1209, 1), i_count), (T0(1209, 4), i_bye)]
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__':
    if sys.argv[1] == 'art': art()
    else: co.masks(); film.main(still, raw, END, 'tarantula')
