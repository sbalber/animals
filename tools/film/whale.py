"""The whale film and the whale page's pictures. usage: whale.py sheet t1,t2,.. | render [seconds] | art"""
from film import *
import film
HERE = os.path.dirname(os.path.abspath(__file__))
from whale_timeline import AT, END, at, SONG
B, BD, BL = '#4a80ab', '#35658c', '#cfe4ef'      # whale: body, shade, belly
P_, PD, PL = '#a9764a', '#7f5530', '#dfc09a'     # Pakicetus
f1 = lambda p: f'{p[0]:.1f} {p[1]:.1f}'

# ---- animals built from a spine and a thickness along it, so one can turn into another
def spl(v, u):
    n = len(v) - 1; i = min(int(u * n), n - 1); x = u * n - i; a, b, c, d = (v[max(0, min(n, i + k))] for k in (-1, 0, 1, 2))
    return .5 * (2 * b + (c - a) * x + (2 * a - 5 * b + 4 * c - d) * x * x + (3 * b - a - 3 * c + d) * x ** 3)
def spine(X, Y, R, wave=0., ph=0., n=44):
    """Points along the back and belly, tail first. wave bends the tail end up and down."""
    q = [(spl(X, i / n), spl(Y, i / n), max(1, spl(R, i / n))) for i in range(n + 1)]; x0, x1 = q[0][0], q[-1][0]
    q = [(x, y + wave * cl((x1 - x) / (x1 - x0)) ** 2 * sin(ph + 2.4 * (x - x0) / (x1 - x0)), r) for x, y, r in q]; top, low = [], []
    for i, (x, y, r) in enumerate(q):
        a, b = q[max(0, i - 1)], q[min(n, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; k = math.hypot(dx, dy) or 1; nx, ny = dy / k, -dx / k
        top.append((x + nx * r, y + ny * r)); low.append((x - nx * r, y - ny * r))
    a = math.atan2(q[-1][1] - q[-3][1], q[-1][0] - q[-3][0]); x, y, r = q[-1]
    cap = [(x + r * cos(a - pi / 2 + pi * k / 10), y + r * sin(a - pi / 2 + pi * k / 10)) for k in range(1, 10)]
    return q, top, low, cap
poly = lambda p: 'M' + 'L'.join(map(f1, p)) + 'Z'
def bellyshape(q, low, a=.12, b=1., up=.1):
    n = len(q) - 1; i0, i1 = int(a * n), int(b * n); m = [(mix(q[i][0], low[i][0], up), mix(q[i][1], low[i][1], up + .9 * (1 - min(1, (i - i0) / (.25 * n))))) for i in range(i0, i1 + 1)]
    return poly(m + low[i0:i1 + 1][::-1])
def eyes(x, y, r, t, col=K):
    if (t % 3.7) < .14: return f'<path d="M{x-r} {y}q{r} {r*.7:.1f} {2*r} 0" stroke="{col}" stroke-width="{r*.45:.1f}" fill="none" stroke-linecap="round"/>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*1.35:.1f}" fill="#fff" opacity=".85"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{col}"/><circle cx="{x+r*.35:.1f}" cy="{y-r*.35:.1f}" r="{r*.36:.1f}" fill="#fff"/>'
def fluke(x, y, s, c, d, tilt=0.): return g(f'<path d="M14 0C-6 -14 -30 -52 -74 -62C-60 -34 -52 -16 -40 0C-52 16 -60 34 -74 62C-30 52 -6 14 14 0Z" fill="{c}"/><path d="M8 0C-10 8 -30 26 -74 62C-30 52 -6 14 14 0Z" fill="{d}" opacity=".6"/>', x, y, s, rot=tilt)
def flipper(x, y, s, c, d, a): return g(f'<path d="M-24 -4C-20 40 -52 92 -96 122C-40 122 14 82 30 4Z" fill="{c}"/><path d="M4 6C0 50 -40 100 -96 122C-40 122 14 82 30 4Z" fill="{d}" opacity=".5"/>', x, y, s, rot=a)
def whale(t, tone=(B, BD, BL), mouth=0., swim=1.):
    """A baleen whale facing right, about 900 long, centred on 0,0."""
    c, d, l = tone; ph = -t * 2.2
    q, top, low, cap = spine([-430, -350, -230, -90, 60, 200, 320, 410], [0, 0, 0, 0, 4, 6, 4, 6], [15, 24, 58, 98, 118, 112, 86, 44], 34 * swim, ph)
    tail = math.degrees(math.atan2(q[3][1] - q[0][1], q[3][0] - q[0][0])); hd = q[36]; e = q[33]
    pl = ''.join('<path d="M' + 'L'.join(f1((mix(q[i][0], low[i][0], u), mix(q[i][1], low[i][1], u))) for i in range(20, 42 - j)) + f'" stroke="{d}" stroke-width="3" fill="none" opacity=".38" stroke-linecap="round"/>' for j, u in enumerate((.5, .63, .76, .89)))
    lip = [(mix(q[i][0], low[i][0], .3 - (i - 31) * .012), mix(q[i][1], low[i][1], .3 - (i - 31) * .012)) for i in range(31, 45)]
    m = ''
    if mouth > .02:
        k = 78 * mouth; a, z = lip[0], lip[-1]; mx, my = (a[0] + z[0]) / 2, (a[1] + z[1]) / 2; z = (z[0] + 26, z[1] - 4)
        m = f'<path d="M{f1(a)}Q{mx:.1f} {my-6:.1f} {f1(z)}L{z[0]-22:.1f} {z[1]+k:.1f}Q{mx:.1f} {my+k*1.5:.1f} {f1(a)}Z" fill="#7c3b4d"/>'
        m += ''.join(f'<path d="M{mix(a[0],z[0],v):.1f} {mix(a[1],z[1],v)-3:.1f}q-3 {k*.32*sin(pi*v)**.5:.1f} -2 {k*.62*sin(pi*v)**.5:.1f}" stroke="#f3e6c4" stroke-width="7" stroke-linecap="round" fill="none"/>' for v in (i / 13 for i in range(1, 13)))
        m += f'<path d="M{f1(a)}Q{mx:.1f} {my+k*1.5:.1f} {z[0]-22:.1f} {z[1]+k:.1f}L{z[0]-34:.1f} {z[1]+k+30:.1f}Q{mx:.1f} {my+k*1.5+44:.1f} {a[0]-30:.1f} {a[1]+34:.1f}Z" fill="{l}"/>'
    else: m = '<path d="M' + 'L'.join(map(f1, lip)) + f'" stroke="{d}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    fl = q[25]; fin = top[13]
    return f'<g stroke-linejoin="round">{fluke(q[0][0]+8, q[0][1], 1.5, c, d, tail)}{flipper(fl[0]+44, fl[1]+72, .82, d, d, 24+7*sin(t*1.6+1))}<path d="M{fin[0]-34:.1f} {fin[1]+8:.1f}q8 -32 -16 -46q48 6 72 44Z" fill="{d}"/><path d="{poly(top+cap+low[::-1])}" fill="{c}"/><path d="{bellyshape(q,low,.1,1.,.28)}" fill="{l}"/>{pl}{m}<circle cx="{q[24][0]:.1f}" cy="{q[24][1]-60:.1f}" r="9" fill="#fff" opacity=".18"/><circle cx="{q[19][0]:.1f}" cy="{q[19][1]-52:.1f}" r="13" fill="#fff" opacity=".14"/><circle cx="{q[15][0]:.1f}" cy="{q[15][1]-38:.1f}" r="7" fill="#fff" opacity=".18"/>{eyes(e[0]-8,e[1]+2,11,t)}{flipper(fl[0], fl[1]+76, 1, c, d, 6+9*sin(t*1.6))}<path d="M{hd[0]-60:.1f} {top[36][1]-1:.1f}q16 -9 34 1" stroke="{d}" stroke-width="7" fill="none" stroke-linecap="round"/></g>'
def sperm(t, mouth=0.):
    """A toothed whale with the big square head; same size and place as whale()."""
    c, d, l = '#6f7f91', '#546375', '#c3ccd6'; q, top, low, cap = spine([-430, -350, -230, -90, 60, 200, 320, 405], [0, 0, 0, 2, 4, -2, -8, -10], [14, 22, 50, 84, 100, 104, 104, 82], 34, -t * 2.2); k = 58 * mouth
    tail = math.degrees(math.atan2(q[3][1] - q[0][1], q[3][0] - q[0][0])); a = (q[29][0], q[29][1] + 78); z = (a[0] + 190, a[1] - 2); mx = (a[0] + z[0]) / 2
    jaw = f'<path d="M{f1(a)}L{f1(z)}L{z[0]-6:.1f} {z[1]+k:.1f}Q{mx:.1f} {a[1]+k*1.1:.1f} {f1(a)}Z" fill="#7c3b4d"/>' + ''.join(f'<path d="M{mix(a[0],z[0],v)-7:.1f} {a[1]+k*v+2:.1f}l7 {-8-16*mouth:.1f}l7 {8+16*mouth:.1f}Z" fill="#fff"/>' for v in (i / 9 for i in range(2, 10))) + f'<path d="M{a[0]-20:.1f} {a[1]+2:.1f}Q{mx:.1f} {a[1]+k*1.1:.1f} {z[0]:.1f} {z[1]+k:.1f}Q{z[0]+8:.1f} {z[1]+k+20:.1f} {z[0]-22:.1f} {z[1]+k+24:.1f}Q{mx-20:.1f} {a[1]+k+38:.1f} {a[0]-60:.1f} {a[1]+22:.1f}Z" fill="{l}"/>'
    fl = q[22]; wr = ''.join(f'<path d="M{q[i][0]:.1f} {q[i][1]-30+18*(i%3):.1f}q18 -7 36 0" stroke="{d}" stroke-width="5" fill="none" opacity=".5" stroke-linecap="round"/>' for i in range(8, 24, 2))
    return f'<g stroke-linejoin="round">{fluke(q[0][0]+8,q[0][1],1.45,c,d,tail)}{jaw}<path d="{poly(top+cap+low[::-1])}" fill="{c}"/>{wr}<path d="{bellyshape(q,low,.12,.62,.45)}" fill="{l}" opacity=".7"/>{eyes(q[28][0],q[28][1]+34,10,t)}{flipper(fl[0],fl[1]+72,.7,d,d,10+8*sin(t*1.6))}</g>'
def dolphin(t, bend=0., smile=1):
    """About 400 long, facing right, centred on 0,0."""
    c, d, l = '#7fa3bd', '#5d8199', '#e9f2f6'; Y = [0, 0, -2, -4, -2, 4, 12]; X = [-190, -140, -70, 10, 85, 140, 178]; Y = [y + bend * (x / 190) ** 2 for x, y in zip(X, Y)]
    q, top, low, cap = spine(X, Y, [6, 12, 34, 48, 42, 27, 8], 14 * (1 - min(1, abs(bend) / 40)), -t * 5); tail = math.degrees(math.atan2(q[3][1] - q[0][1], q[3][0] - q[0][0])); f = top[20]; e = q[34]; p = q[27]; a = q[36]; z = q[44]
    return f'<g stroke-linejoin="round">{fluke(q[0][0]+4,q[0][1],.72,c,d,tail)}<path d="M{f[0]-26:.1f} {f[1]+7:.1f}C{f[0]-8:.1f} {f[1]-14:.1f} {f[0]-18:.1f} {f[1]-40:.1f} {f[0]-36:.1f} {f[1]-56:.1f}C{f[0]+8:.1f} {f[1]-46:.1f} {f[0]+34:.1f} {f[1]-16:.1f} {f[0]+44:.1f} {f[1]+8:.1f}Z" fill="{d}"/><path d="{poly(top+cap+low[::-1])}" fill="{c}"/><path d="{bellyshape(q,low,.15,1.,.35)}" fill="{l}"/><path d="M{a[0]:.1f} {a[1]+9:.1f}Q{(a[0]+z[0])/2:.1f} {z[1]+9:.1f} {z[0]+5:.1f} {z[1]+1:.1f}" stroke="{d}" stroke-width="3.5" fill="none" stroke-linecap="round"/>{eyes(e[0]-3,e[1]-4,5.5,t)}{flipper(p[0],p[1]+28,.46,d,d,18+8*sin(t*3))}</g>'
def pt(a, b, x): return [mix(u, v, x) for u, v in zip(a, b)]
STAGE = [  # Pakicetus, a long-bodied swimmer, an early whale with tiny hind legs. X, Y, thickness, tail first
 ([-222, -165, -108, -55, 20, 88, 132, 172, 236], [-62, -112, -146, -150, -148, -154, -184, -206, -188], [5, 8, 15, 36, 38, 37, 25, 27, 9]),
 ([-262, -195, -125, -55, 25, 100, 150, 192, 262], [-112, -124, -136, -140, -140, -142, -150, -156, -148], [8, 14, 27, 43, 47, 42, 32, 29, 9]),
 ([-300, -220, -135, -50, 40, 118, 168, 212, 272], [-140, -140, -140, -140, -140, -140, -142, -144, -140], [9, 19, 39, 57, 62, 54, 43, 33, 9])]
def creature(t, q=0., walk=0., swim=0., head=0.):
    """q: 0 Pakicetus .. 1 early whale. Feet at y=0 while walking. head lowers the neck towards the ground."""
    i = 0 if q < .5 else 1; x = q * 2 - i; X, Y, R = (pt(STAGE[i][k], STAGE[i + 1][k], x) for k in range(3)); Y = [y + 9 * sin(walk * 4 * pi) * (1 - q) * .4 for y in Y]
    for k, w in ((6, .45), (7, .9), (8, 1.15)): Y[k] += head * 105 * w; X[k] += head * 14 * w
    c, d, l = (hexmix(a, b, ez(q, .15, 1)) for a, b in zip((P_, PD, PL), (B, BD, BL))); n = 44
    s, top, low, cap = spine(X, Y, R, 8 + 26 * swim, -t * 4.5 if swim else -t * 2.4, n); at_ = lambda u: s[int(u * n)]
    H, S = at_(.375), at_(.62); hl = mix(150, 24, cl((q - .3) / .5)); fl = mix(150, 80, ez(q, .1, .5)); back = swim * mix(38, 52, q)
    def limb(p, L, w, ph, col, ex=0.):
        a = math.radians(26 * sin(walk * 2 * pi + ph) * (1 - swim) - back - (12 + 10 * sin(t * 4 + ph)) * swim); lift = max(0, cos(walk * 2 * pi + ph)) * 12 * (walk != 0) * (1 - swim)
        kx, ky = p[0] + sin(a * .6) * L * .5, p[1] + 14 + cos(a * .6) * L * .5; fx, fy = p[0] + sin(a) * L, p[1] + 10 + cos(a) * L - lift - 8
        return f'<path d="M{p[0]:.1f} {p[1]+8:.1f}Q{kx:.1f} {ky:.1f} {fx:.1f} {fy:.1f}" stroke="{col}" stroke-width="{w:.1f}" fill="none" stroke-linecap="round"/><ellipse cx="{fx+w*.22*(1-swim):.1f}" cy="{fy+w*.12:.1f}" rx="{w*(.72+ex):.1f}" ry="{w*(.4+ex*.3):.1f}" fill="{col}" transform="rotate({-math.degrees(a)*swim+60*swim:.1f} {fx:.1f} {fy:.1f})"/>'
    fw, hw = mix(23, 34, ez(q, .1, .5)), mix(25, 11, cl((q - .3) / .5)); fo = 1 - ez(q, .3, .75)
    leg4 = limb((S[0] - 8, S[1]), fl, fw, pi, d, .3 * q); leg3 = limb((H[0] - 10, H[1]), hl, hw, 0, d); leg2 = limb((S[0] + 14, S[1] + 8), fl, fw, 0, c, .3 * q); leg1 = limb((H[0] + 6, H[1] + 6), hl, hw, pi, c)
    ta = math.degrees(math.atan2(s[3][1] - s[0][1], s[3][0] - s[0][0])); fk = ez(q, .45, 1); hd = at_(.875); e = at_(.86); z, m0 = s[-1], at_(.89); er = 1 - ez(q, .1, .7); tp = top[int(.835 * n)]
    ear = f'<path d="M{tp[0]-16:.1f} {tp[1]+8:.1f}q-10 -26 2 -40q20 8 24 38Z" fill="{d}" transform="rotate({-10+6*sin(t*3):.1f} {tp[0]:.1f} {tp[1]:.1f}) translate({tp[0]*(1-er):.1f} {tp[1]*(1-er):.1f}) scale({er:.3f})"/>' if er > .03 else ''
    spots = f'<g opacity="{fo*.55:.2f}">' + ''.join(f'<ellipse cx="{at_(u)[0]:.1f}" cy="{at_(u)[1]-v:.1f}" rx="9" ry="6" fill="{PD}"/>' for u, v in ((.36, 16), (.42, 24), (.47, 12), (.52, 24), (.57, 14))) + '</g>' if fo > .02 else ''
    return f'<g stroke-linejoin="round">{leg4}{leg3}{fluke(s[0][0]+5,s[0][1],fk*.8,c,d,ta) if fk>.03 else ""}<path d="{poly(top+cap+low[::-1])}" fill="{c}"/><path d="{bellyshape(s,low,.2,.98,.4)}" fill="{l}" opacity=".85"/>{spots}{ear}<circle cx="{z[0]+5:.1f}" cy="{z[1]-3:.1f}" r="5.5" fill="{K}" opacity="{1-.6*q:.2f}"/><path d="M{m0[0]:.1f} {m0[1]+11:.1f}Q{(m0[0]+z[0])/2:.1f} {(m0[1]+z[1])/2+12:.1f} {z[0]+3:.1f} {z[1]+5:.1f}" stroke="{PD if q<.5 else BD}" stroke-width="3.5" fill="none" stroke-linecap="round"/>{eyes(e[0],e[1]-8,6.5,t)}{leg1}{leg2}</g>'
def goat(t):
    b = '<path d="M-62 -78V-4M-34 -74V-4M42 -76V-4M66 -80V-4" stroke="#d9cdb8" stroke-width="15" stroke-linecap="round"/><path d="M-62 -4h3M-34 -4h3M42 -4h3M66 -4h3" stroke="#6b5842" stroke-width="16" stroke-linecap="round"/><path d="M-88 -120C-104 -128 -108 -146 -98 -152C-90 -142 -82 -138 -74 -136Z" fill="#f4ecdc"/><ellipse cx="0" cy="-108" rx="90" ry="42" fill="#f4ecdc"/><path d="M48 -120C66 -150 80 -176 92 -188L132 -170C122 -150 104 -118 84 -92Z" fill="#f4ecdc"/>'
    return b + '<path d="M96 -200C84 -226 66 -240 46 -240M108 -202C102 -230 88 -248 70 -254" stroke="#9a8465" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M80 -190C92 -212 124 -210 140 -192L166 -170C172 -158 160 -150 146 -152L112 -152C92 -156 78 -170 80 -190Z" fill="#f4ecdc"/><path d="M92 -190C74 -196 60 -190 54 -178C68 -172 84 -174 94 -180Z" fill="#d9cdb8"/><path d="M126 -152C128 -136 124 -126 118 -118C114 -130 114 -142 116 -152Z" fill="#d9cdb8"/><path d="M160 -160q-10 5 -20 2" stroke="#8a7355" stroke-width="3" fill="none" stroke-linecap="round"/>' + eyes(122, -184, 5.5, t)
def fish(t, c='#f28c3a', d='#c9641b'): w = 9 * sin(t * 9); return f'<path d="M-24 0L-50 {-18+w:.1f}Q-42 {w*.5:.1f} -50 {18+w:.1f}Z" fill="{d}"/><path d="M-6 -16Q4 -34 18 -14Z" fill="{d}"/><ellipse rx="34" ry="19" fill="{c}"/><path d="M4 -17Q-4 0 4 17" stroke="{d}" stroke-width="3" fill="none"/><path d="M-6 5q-8 10 -16 8q2 -8 6 -12Z" fill="{d}"/>' + eyes(18, -4, 4, t)
def boat(t, kid=0.):
    k = ''
    if kid > 0:
        a = 22 * sin(t * 6); k = g(f'<path d="M-17 0C-20 -34 -14 -52 0 -52C14 -52 20 -34 17 0Z" fill="#e0566b"/><g transform="rotate({a:.1f} 14 -42)"><path d="M12 -42L38 -84" stroke="#f2c49b" stroke-width="10" stroke-linecap="round"/></g><path d="M-13 -40L-30 -14" stroke="#f2c49b" stroke-width="10" stroke-linecap="round"/><circle cy="-74" r="22" fill="#f2c49b"/><path d="M-23 -76C-24 -104 24 -104 23 -76C10 -88 -10 -88 -23 -76Z" fill="#5b3a22"/><circle cx="-7" cy="-73" r="3" fill="{K}"/><circle cx="9" cy="-73" r="3" fill="{K}"/><path d="M-7 -64q8 8 16 0" stroke="{K}" stroke-width="3" fill="none" stroke-linecap="round"/>', -18, -30, kid)
    return g(f'{k}<path d="M34 -30V-128" stroke="#7a5230" stroke-width="7"/><path d="M40 -126L92 -48H40Z" fill="#fff3d6"/><path d="M-92 -36H108L84 6H-66Z" fill="#c8553d"/><path d="M-92 -36H108L103 -26H-86Z" fill="#fff3d6"/>', 0, 5 * sin(t * 1.7), 1, rot=2.4 * sin(t * 1.3))
def spout(t, s=1.):
    k = .8 + .2 * sin(t * 9); return g(''.join(f'<path d="M0 0C{x*.2:.0f} {-60*k:.0f} {x*.5:.0f} {-96*k:.0f} {x} {-88*k+abs(x)*.5:.0f}" stroke="#eefaff" stroke-width="13" fill="none" stroke-linecap="round" opacity=".9"/>' for x in (-62, -30, 0, 30, 62)) + ''.join(f'<circle cx="{x}" cy="{-104*k+abs(x)*.55+12*sin(t*7+x):.0f}" r="8" fill="#eefaff"/>' for x in (-76, -40, -8, 26, 74)), s=s)
def splash(x, y, t, s=1.):
    o = ''
    for i in range(14):
        p = (t * 1.5 + i * .37) % 1; a = -pi / 2 + (i - 6.5) * .17; v = 120 + 45 * (i % 3); o += f'<circle cx="{cos(a)*v*p*1.2:.1f}" cy="{sin(a)*v*p*1.7+230*p*p:.1f}" r="{8-4*p:.1f}" fill="#e6f8ff" opacity="{1-p:.2f}"/>'
    return g(o, x, y, s)
def bubbles(t, x, y, n=7, h=300, s=1.): return ''.join(f'<circle cx="{x+26*sin(t*1.4+i*2.1)*s:.1f}" cy="{y-h*((t*.32+i/n)%1):.1f}" r="{(5+3*(i%3))*s:.1f}" fill="#fff" fill-opacity=".25" stroke="#fff" stroke-width="2" opacity="{.9*(1-((t*.32+i/n)%1)):.2f}"/>' for i in range(n))
def krill(t, x, y, k=0.): return ''.join(g('<path d="M-8 0q8 -9 16 0" stroke="#ff8f73" stroke-width="5" fill="none" stroke-linecap="round"/>', x + (sin(i * 12.99) * 437.5 % 1) * 250 * (1 - k) + 8 * sin(t * 3 + i), y + ((sin(i * 78.2) * 437.5 % 1) * 170 - 85) * (1 - .8 * k) + 7 * sin(t * 2.3 + i * 1.7), .8 + .1 * (i % 4), o=1 - k * .9) for i in range(26))
def sea(y, t, c='#3f9cc9', o=.86, amp=9, ln=150, h=H):
    """Water in front of whatever was drawn before it."""
    p = ''.join(f'L{x} {y+amp*sin(x/ln*2*pi+t*1.8):.1f}' for x in range(0, W + 41, 20)); return f'<path d="M0 {y+amp*sin(t*1.8):.1f}{p}V{h}H0Z" fill="{c}" opacity="{o}"/><path d="M0 {y+amp*sin(t*1.8):.1f}{p}" fill="none" stroke="#fff" stroke-width="5" opacity=".7"/>'
def rings(x, y, t, a0, a1, c='#fff', n=3, step=70):
    """Sound arcs opening from x,y between two angles in degrees."""
    A, Z = math.radians(a0), math.radians(a1); o = ''
    for k in range(n):
        r = 40 + (t * 120 + k * step) % (n * step); o += f'<path d="M{x+r*cos(A):.0f} {y+r*sin(A):.0f}A{r:.0f} {r:.0f} 0 0 1 {x+r*cos(Z):.0f} {y+r*sin(Z):.0f}" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round" opacity="{cl(1-(r-40)/(n*step)):.2f}"/>'
    return o
def glow(x, y, rx, ry, o): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="#fff3a0" fill-opacity="{.22*o:.3f}" stroke="#ffd93b" stroke-width="8" stroke-dasharray="20 12" opacity="{o:.3f}"/>' if o > .02 else ''

# ---- backgrounds
RAYS = ''.join(f'<path d="M{x} 0L{x-260} 900H{x-90}L{x+70} 0Z" fill="#fff" opacity=".07"/>' for x in (300, 620, 900, 1240, 1560))
weed = lambda x, y, h, c: f'<path d="M{x} {y}q-22 {-h*.3:.0f} 0 {-h*.5:.0f}t0 {-h*.5:.0f}M{x+24} {y}q22 {-h*.25:.0f} 0 {-h*.42:.0f}t0 {-h*.4:.0f}" stroke="{c}" stroke-width="15" fill="none" stroke-linecap="round"/>'
coral = lambda x, y, s, c: g(f'<path d="M0 0V-70M0 -34L-34 -76M0 -26L32 -64M-34 -76V-104M32 -64V-96M0 -70L14 -104" stroke="{c}" stroke-width="19" fill="none" stroke-linecap="round"/>', x, y, s)
reed = lambda x, y, h: f'<path d="M{x} {y}q-4 {-h*.5:.0f} 6 {-h}M{x+16} {y}q6 {-h*.4:.0f} -4 {-h*.8:.0f}M{x-14} {y}q-10 {-h*.4:.0f} -16 {-h*.7:.0f}" stroke="#5f8f3d" stroke-width="7" fill="none" stroke-linecap="round"/><ellipse cx="{x+6}" cy="{y-h}" rx="9" ry="24" fill="#8a5a2e"/>'
film.SCENES.update({
 'deep': grad('#5fc0e2', '#0f4c80') + RAYS + '<path d="M0 800C260 740 520 800 820 770S1360 740 1600 790V900H0Z" fill="#0c3f6b" opacity=".75"/>' + weed(120, 860, 190, '#1d6f73') + weed(1450, 850, 220, '#1d6f73') + weed(1530, 870, 150, '#27808a'),
 'reef': grad('#8fdcee', '#2583b3') + RAYS + '<path d="M0 760C300 690 640 760 900 730S1380 700 1600 750V900H0Z" fill="#e8d29a"/><path d="M0 830C400 790 900 850 1600 810V900H0Z" fill="#d6b877"/>' + coral(180, 800, 1.3, '#ef7d8d') + coral(300, 830, .9, '#f7a65a') + coral(1390, 800, 1.4, '#b57edc') + coral(1500, 830, 1, '#ef7d8d') + weed(80, 830, 200, '#3f9f63') + weed(1290, 820, 150, '#3f9f63'),
 'bank': grad('#9fd9ef', '#f6f0d2') + SUN + cloud(330, 140, 1) + cloud(820, 90, .8) + '<path d="M0 520C240 420 480 470 700 500S1240 420 1600 500V700H0Z" fill="#a9c98a"/>' + tree(180, 600, 1, '#5fa35c') + tree(1450, 590, 1.15, '#5fa35c') + tree(1240, 580, .8, '#7dbb77') + '<path d="M0 590C300 560 800 610 1100 585S1500 570 1600 590V900H0Z" fill="#8cc152"/><path d="M0 700C300 670 700 720 1000 700S1500 690 1600 705V900H0Z" fill="#dcc283"/><path d="M0 830C360 800 760 850 1100 825S1480 815 1600 835V900H0Z" fill="#4fb0d4"/>' + fern(90, 720, .8) + fern(1520, 725, .9),
 'river': grad('#9fd9ef', '#f6f0d2') + cloud(300, 120, .9) + cloud(1180, 100, 1) + '<path d="M0 420C240 330 480 370 700 400S1240 330 1600 400V600H0Z" fill="#a9c98a"/>' + tree(150, 520, 1.05, '#5fa35c') + tree(420, 500, .7, '#7dbb77') + tree(1420, 510, 1.1, '#5fa35c') + '<path d="M0 500C300 470 800 520 1100 495S1500 480 1600 500V620H0Z" fill="#8cc152"/><path d="M0 560H1600V900H0Z" fill="#6fc4e0"/><path d="M0 560H1600V600H0Z" fill="#8fd4ea"/>' + reed(70, 640, 170) + reed(1500, 640, 190) + reed(1560, 660, 140),
 'under': grad('#a6e3dc', '#3c9aa0') + RAYS + '<path d="M0 780C300 740 700 800 1000 770S1500 750 1600 780V900H0Z" fill="#b99f6a"/><ellipse cx="300" cy="820" rx="90" ry="34" fill="#8f8674"/><ellipse cx="1330" cy="830" rx="120" ry="40" fill="#9c927e"/>' + weed(140, 830, 260, '#4f9a55') + weed(1480, 830, 280, '#4f9a55') + weed(560, 840, 120, '#5fae62'),
 'top': grad('#8ad0f0', '#eaf7f4') + SUN + cloud(300, 130, 1) + cloud(850, 90, .8) + '<path d="M0 430L130 400L260 420L400 392L520 430Z" fill="#a3b9a0"/><path d="M0 430H1600V900H0Z" fill="#4aa6cf"/><path d="M0 430H1600V470H0Z" fill="#7cc3e0"/>',
 'shore': grad('#8ad0f0', '#f6f2da') + SUN + cloud(260, 130, 1) + cloud(760, 90, .8) + '<path d="M0 470H1600V760H0Z" fill="#4aa6cf"/><path d="M0 470H1600V510H0Z" fill="#7cc3e0"/><path d="M0 660C200 640 420 650 640 700S1100 790 1600 780V900H0Z" fill="#fff" opacity=".8"/><path d="M0 680C200 660 420 670 620 720S1100 810 1600 800V900H0Z" fill="#f2d79b"/>' + fern(70, 720, .8),
})

# ---- shots
OCH = ('#7a3b10', '#ffffff')
def t_(im, s, x, y, size, o=1., edge='#ffffff', fill='#1d4f7a'): put(im, s, x, y, size, o, fill, edge)
def w_title(t):
    im = over(view('deep', .5, .35, 1 + .012 * t), bubbles(t, 1080, 640) + bubbles(t + 2, 200, 640, 5) + g(whale(t), 590, 470, .92) + g(whale(t + 1.2), 260, 640, .3))
    t_(im, 'הַמַּסָּע הַמֻּפְלָא', 640, 105, 76, ez(t, .3, 1)); t_(im, 'שֶׁל הַלִּוְיָתָן', 640, 220, 76, ez(t, .7, 1.4)); return im
def w_meet(t):
    a = t - at(31, 0); x = mix(-620, 660, ez(a, .2, 4.2)); return over(view('deep', .2 + .3 * ez(a, 0, 5), .4), bubbles(t, x + 420, 330, 6, 260) + g(whale(t), x, 370, 1.02) + ''.join(g(fish(t + i), x * .4 + 560 + i * 90 % 330, 560 + (i * 53) % 90, .7) for i in range(5)))
def w_big(t):
    a = t - at(31, 2); z = ez(a, 0, 2.6); k = mix(1.0, .84, z); im = view('top', .4, 1, 1.0)
    return over(im, g(boat(t), 1010, 262, .5) + g(boat(t + 2), 300, 262, .42) + sea(262, t, '#3a93c2', 1, 6) + f'<rect y="430" width="{W}" height="290" fill="#1c669b" opacity=".45"/>' + g(whale(t), 640, 480, 1.36 * k) + bubbles(t, 1170, 460, 6, 190) + ''.join(g(fish(t + i), 130 + i * 74, 640 + (i * 37) % 50, .5) for i in range(5)))
def w_time(t):
    a = t - at(31, 3) - .5; return s_clock(a)
def s_clock(a):
    sp = a * 260; ticks = ''.join(f'<path d="M0 -205V-{178 if i%3 else 165}" stroke="#7a3b10" stroke-width="{7 if i%3 else 12}" stroke-linecap="round" transform="rotate({i*30})"/>' for i in range(12))
    swirl = ''.join(f'<circle cx="{(290+i*13)*cos(-a*1.7+i*.7):.1f}" cy="{(290+i*13)*sin(-a*1.7+i*.7):.1f}" r="{5+i%5}" fill="{("#ffd95a","#8fd0ea","#ff9ab5")[i%3]}"/>' for i in range(26))
    clock = f'<circle r="240" fill="#ffd36b"/><circle r="218" fill="#fff8ea"/>{ticks}<path d="M0 20V-120" stroke="#2e1d10" stroke-width="16" stroke-linecap="round" transform="rotate({-sp/6:.1f})"/><path d="M0 26V-172" stroke="#d2452f" stroke-width="10" stroke-linecap="round" transform="rotate({-sp:.1f})"/><circle r="15" fill="#2e1d10"/>'
    return over(view('time', .5, .5, 1 + .03 * cl(a, 0, 9)), g(swirl, 640, 360, 1) + g(clock, 640, 360, mix(.85, 1.1, ez(a, 0, 6)), rot=4 * sin(a * 2)))
def w_land(t):
    a = t - at(31, 4); im = over(view('shore', .5, 1, 1), g(whale(t), mix(1190, 1010, ez(a, 0, 3)), 480, .4, -1) + sea(520, t, '#3f9cc9', .55, 6, h=560) + f'<path d="M430 590C330 540 250 470 300 380" fill="none" stroke="#fff" stroke-width="12" stroke-dasharray="2 26" stroke-linecap="round" opacity="{ez(a,.6,1.4):.2f}"/>')
    p = pop(t, at(31, 4) + .5)
    if p > .05: t_(im, '?', 330, 250, int(190 * p), 1, fill='#d2452f')
    return im
def w_paki(t):
    a = t - at(32, 0); x = mix(-300, 600, ez(a, .2, 3.6)); mv = .2 < a < 3.5; im = over(view('bank', .25 + .2 * ez(a, 0, 4), 1), shadow(x, 610, 200) + g(creature(t, 0, x / 175 if mv else 0), x, 612, 1.5))
    t_(im, 'פָּקִיצֶטוּס', 640, 90, 74, ez(t, at(32, 0) + 2.1, at(32, 0) + 2.6), fill='#7a3b10'); return im
def w_goat(t):
    p = pop(t, at(32, 1) + .5); im = view('bank', .5, 1); b = shadow(350, 612, 170) + g(creature(t), 350, 612, 1.25)
    if p > .02: b += shadow(960, 612, 130) + g(goat(t), 960, 612, 1.3 * p, -1)
    return over(im, b)
def w_legs(t):
    a = t - at(32, 2); b = shadow(610, 622, 230) + g(creature(t, 0, a * .9), 610, 622, 1.85); im = view('bank', .5 + .05 * a, 1, 1.05); n = [ez(a, .55 + i * .22, .75 + i * .22) for i in range(4)]
    for i, x in enumerate((455, 545, 740, 830)): b += g(f'<circle r="30" fill="#fff8ea" stroke="#c29a4b" stroke-width="6"/>', x, 655, n[i]) if n[i] > .02 else ''
    im = over(im, b)
    for i, x in enumerate((455, 545, 740, 830)):
        if n[i] > .4: put(im, str(i + 1), x, 655, int(38 * n[i]), 1, w=0)
    return im
def w_differ(t):
    a = t - at(32, 3); x = W * ez(a, -.3, .5) * .5; im = view('bank', .6, 1).copy(); im.paste(view('deep', .5, .4).crop((0, 0, int(x) or 1, H)), (0, 0)); b = f'<path d="M{x:.1f} 0V{H}" stroke="#fff" stroke-width="10"/>' + g(whale(t), x - 315, 380, .56) + shadow(985, 600, 160) + g(creature(t), 985, 602, 1.12, -1)
    im = over(im, b); p = pop(t, at(32, 3) + 1.5)
    if p > .05: t_(im, '?', 640, 130, int(130 * p), 1, fill='#d2452f')
    return im
def w_stream(t):
    a = t - at(32, 4); x = mix(330, 800, ez(a, 0, 4.4)); return over(view('bank', .1 + .5 * ez(a, 0, 5), 1), shadow(x, 598, 180) + g(creature(t, 0, x / 165 if a < 4.3 else 0), x, 600, 1.35) + shadow(x - 330, 618, 110) + g(creature(t + 1, 0, x / 110 if a < 4.3 else 0), x - 330, 620, .8))
def w_splash(t):
    a = t - at(33, 0); x = 610 + 60 * sin(a * 1.3); j = abs(sin(a * 4.2)) * 34; return over(view('river', .4, 1), g(creature(t, 0, a * 1.3), x, 640 - j, 1.6) + splash(x - 130, 575, t, 1.3) + splash(x + 150, 575, t + .4, 1.4) + sea(560, t, '#5fb8dc', .82, 12, 170) + g(creature(t + 1, 0, a * 1.6), 1080, 640 - abs(sin(a * 5)) * 22, .8, -1) + splash(1080, 600, t + .2, .9) + sea(620, t + 2, '#4aa6cf', .6, 10, 210))
def w_hunt(t):
    a = t - at(33, 1); x = mix(120, 520, ez(a, -.3, 2.2)); f = lambda i: (x + 420 + 60 * i + a * 40, 300 + 74 * ((i * 2) % 5) + 14 * sin(t * 3 + i)); return over(view('under', .3 + .1 * a, .6), ''.join(g(fish(t + i), *f(i), 1.05) for i in range(6)) + bubbles(t, x + 330, 360) + g(creature(t, .06, 0, 1), x, 610, 1.6, rot=-3 + 3 * sin(t * 2)))
def w_hear(t):
    a = t - at(33, 2); p = ez(a, .6, 1.2); return over(view('under', .5, .6, 1.1 + .02 * a), g(fish(t), 1130, 330, 1.3, -1) + g(fish(t + 1), 1180, 460, 1, -1) + f'<g opacity="{p:.2f}">' + rings(1060, 350, t, 140, 220) + '</g>' + g(creature(t, .06, 0, 1), 420, 760, 2.1) + bubbles(t, 910, 360, 5, 260))
def w_years(t):
    return s_clock(t - at(34, 0) + .2)
def w_morph(t):
    q = .06 + .22 * ez(t, at(34, 1) + .4, at(34, 2) + 2.4) + .2 * ez(t, at(34, 3) + .6, at(34, 4) - .3) + .32 * ez(t, at(34, 4) + .7, at(34, 6) - .4) + .2 * ez(t, at(34, 6) + .2, at(34, 6) + 2.2)
    im = Image.blend(view('under', .2 + .5 * q, .6), view('deep', .2 + .5 * q, .45), ez(q, .3, .85)); s = mix(1.75, 1.62, q); x, y = mix(640, 700, q), 640 + 10 * sin(t * 1.5); b = bubbles(t, 1130, 420, 7, 320) + g(creature(t, q, 0, 1), x, y, s)
    b += glow(x + 40 * s, y - 88 * s, 78 * s, 62 * s, ez(t, at(34, 3), at(34, 3) + .4) * (1 - ez(t, at(34, 4) - .5, at(34, 4) - .1)))
    b += glow(x - 100 * s, y - 100 * s, 66 * s, 58 * s, ez(t, at(34, 4), at(34, 4) + .4) * (1 - ez(t, at(34, 6) - .5, at(34, 6) - .1)))
    b += glow(x - 290 * s, y - 138 * s, 70 * s, 72 * s, ez(t, at(34, 6), at(34, 6) + .4) * (1 - ez(t, at(34, 6) + 3.0, at(34, 6) + 3.4)))
    return over(im, b)
def w_today(t):
    a = t - at(35, 0); return over(view('deep', .3 + .03 * a, .4), g(sperm(t + 1), 300 + a * 46, 220, .5) + g(whale(t), 700 + a * 34, 450, .8) + g(whale(t + 1.5, ('#5d6f86', '#43546a', '#dfe6ec')), 180 + a * 52, 610, .36) + bubbles(t, 1080, 420, 6, 260))
def w_teeth(t):
    a = t - at(35, 1); m = ez(a, .6, 1.2) * (.8 + .2 * sin(t * 5)); return over(view('deep', .7, .7), g(sperm(t, m), mix(420, 380, ez(a, 0, 2)), 360, 1.3) + glow(828, 482, 150, 78, ez(a, 1.1, 1.5)) + bubbles(t, 1080, 420, 5, 260))
def w_baleen(t):
    a = t - at(35, 2); m = ez(a, .8, 1.7); z = ez(a, 1.2, 2.8); return over(view('reef', .6, .2, 1.1), g(whale(t, mouth=m, swim=.5), mix(430, 260, z), mix(350, 290, z), mix(1.1, 1.75, z)) + krill(t, 1010, 420))
def w_filter(t):
    a = t - at(35, 3); k = ez(a, .2, 3.0); m = 1 - ez(a, 3.0, 3.6); return over(view('reef', .6 + .02 * a, .2, 1.1), krill(t, mix(1000, 860, k), 430, k) + g(whale(t, mouth=max(.03, m), swim=.5), 260, 290, 1.75) + ''.join(f'<path d="M{880+i*36} {470+i*22}q40 14 82 {8+6*sin(t*4+i):.0f}" stroke="#dff6ff" stroke-width="7" fill="none" stroke-linecap="round" opacity="{.8*ez(a,1.4,2.2)*m:.2f}"/>' for i in range(4)))
def w_guess(t):
    a = t - at(35, 4); y = 400 + 14 * sin(t * 2); sil = g(dolphin(t), 640, y, 1.6).replace('#7fa3bd', '#123f63').replace('#5d8199', '#123f63').replace('#e9f2f6', '#123f63').replace('fill="#fff"', 'fill="#123f63"').replace(K, '#123f63'); im = over(view('deep', .5, .3), sil + bubbles(t, 990, 420, 5, 240)); p = pop(t, at(35, 4) + .7)
    if p > .05: t_(im, '?', 640, y - 235, int(120 * p), 1, fill='#d2452f')
    return im
def leap(t, x, y, s, ph, f=1):
    u = ((t + ph) * .55) % 1; X = x + f * mix(-190, 190, u) * s * 1.5; Y = y - sin(pi * u) * 330 * s + 90 * s; return g(dolphin(t, 46), X, Y, s, f, rot=mix(-58, 58, u) * f) + (splash(X, y, t, .8 * s) if u < .16 or u > .84 else '')
def w_dolphins(t):
    return over(view('top', .5, 1, 1.05), leap(t, 420, 400, .95, .2) + leap(t, 860, 420, 1.05, .75) + sea(405, t, '#3f9cc9', 1) + leap(t, 640, 560, .9, 1.2) + sea(575, t + 1, '#2f86b5', 1, 11, 200))
def w_notfish(t):
    a = t - at(36, 0); no = pop(t, at(36, 0) + 2.5); b = g(whale(t), 480, 330, .86) + g(fish(t), 1080, 330, 2.0, -1)
    if no > .02: b += g('<circle r="118" fill="none" stroke="#d2452f" stroke-width="20"/><path d="M-82 -82L82 82" stroke="#d2452f" stroke-width="20"/>', 1080, 330, no)
    return over(view('deep', .5 + .02 * a, .35), b + bubbles(t, 930, 380, 5, 220))
def w_likeus(t):
    a = t - at(36, 1); return over(view('top', .5, 1), g(boat(t, 1), 900, 330, 1.35) + g(whale(t, swim=.3), 400, 420, .72, rot=-9) + sea(400, t, '#3f9cc9', .9) + g(heart(), 650, 200, pop(t, at(36, 1) + .8) * (1 + .08 * sin(t * 6)) + .001))
def w_breathe(t):
    a = t - at(36, 2); u = ez(a, .1, 1.6); y = mix(640, 395, u); x = 560; sp = ez(a, 1.5, 1.9) * (1 - ez(a, 4.2, 4.8)); return over(view('top', .45, 1), (g(spout(t, 1.5 * sp), x + 262, y - 92) if sp > .02 else '') + g(whale(t, swim=.4), x, y, .95, rot=mix(-10, -2, u)) + sea(405, t, '#3f9cc9', .84) + g(whale(t + 1, swim=.4), 230, y + 130, .3, rot=-4))
def w_nurse(t):
    a = t - at(36, 3); h = 1 + .08 * sin(t * 6); p = pop(t, at(36, 3) + 1.4); x = mix(330, 505, ez(a, 0, 1.8)); return over(view('deep', .5, .45, 1.05), g(whale(t, swim=.5), 640, 300, 1.15) + g(whale(t * 1.2 + 1, swim=.7), x, mix(590, 520, ez(a, 0, 1.8)), .37, rot=-14 * ez(a, .6, 1.8)) + (''.join(g(heart(), X, Y - 10 * sin(t * 2 + X), s * p * h) for X, Y, s in ((860, 560, .8), (960, 500, .5), (300, 500, .5))) if p > .02 else '') + bubbles(t, 1160, 320, 5, 200))
def w_sing(t):
    a = t - AT['song']; k = ez(a, -.3, .1) * (1 - ez(a, SONG - .6, SONG)); im = over(view('deep', .4, .4, 1.03 + .008 * cl(a, 0, 9)), (f'<g opacity="{k:.2f}">' + rings(1010, 380, t, -48, 48, '#fff', 4, 75) + '</g>' if k > .02 else '') + g(whale(t, swim=.6), 520, 370, 1.0) + bubbles(t, 180, 600, 5, 300))
    t_(im, 'הקלטה אמיתית של לוויתן גדול־סנפיר · NPS', 640, 685, 24, k, '#0f4c80', '#ffffff'); return im
def w_wow(t):
    a = t - at(38, 0); h = 1 + .08 * sin(t * 6); return over(view('deep', .4, .4, 1.1), g(whale(t, swim=.7), 520, 370 - 20 * sin(a * 3), 1.0) + ''.join(g(heart(), x, y - 40 * a, .7 * pop(t, at(38, 0) + i * .15) * h + .001) for i, (x, y) in enumerate(((1010, 330), (1090, 250), (950, 220)))))
def w_see(t):
    a = t - at(39, 0); y = 430 - 16 * sin(a * 2); return over(view('top', .5, 1), g(spout(t, 1.1), 640, y - 74) + g(whale(t, swim=.4), 400, y, .86, rot=-3) + sea(430, t, '#3f9cc9', .86) + leap(t, 1010, 500, .85, .4) + sea(520, t + 1, '#2f86b5', .95, 11, 200))
def w_story(t):
    a = t - at(39, 1); x = mix(250, 520, ez(a, 0, 2.6)); w = x / 160 if a < 2.6 else 0; sp = t > at(39, 2); j = abs(sin(a * 5)) * 26 if sp else 0
    if not sp: return over(view('river', .4, 1), g(creature(t, 0, w), x, 545, 1.25) + sea(560, t, '#6fc4e0', .3, 6))
    return over(view('river', .4, 1), g(creature(t, 0, t * 1.4), 560 + 40 * sin(a), 640 - j, 1.5) + splash(440, 580, t, 1.2) + splash(690, 580, t + .4, 1.2) + sea(565, t, '#5fb8dc', .82, 12, 170))
def w_bye(t):
    a = t - at(39, 3); im = over(view('shore', .45, 1), g(whale(t, swim=.4), 860, 455, .56, -1, rot=3) + g(spout(t, .8), 694, 408) + sea(480, t, '#3f9cc9', .8, 7, h=560) + leap(t, 1130, 540, .5, .3, -1) + sea(545, t + 1, '#3a93c2', .75, 8, 190, h=590) + shadow(290, 665, 170) + g(creature(t, 0), 290, 668 - abs(sin(a * 4.4)) * 18 * (1 - ez(a, 2.6, 3.4)), 1.2) + ''.join(g(heart(), x, 270 - 40 * ((a * .5 + k * .3) % 1), .5, o=1 - ((a * .5 + k * .3) % 1)) for k, x in enumerate((470, 700, 1040))))
    t_(im, 'לְהִתְרָאוֹת!', 640, 110, 84, ez(a, .1, .7)); return im
Z = .35
SHOTS = [(0, w_title), (at(31, 0) - .3, w_meet), (at(31, 2) - Z, w_big), (at(31, 3) + .5, w_time), (at(31, 4) - .1, w_land), (at(32, 0) - .4, w_paki), (at(32, 1) - Z, w_goat), (at(32, 2) - .1, w_legs), (at(32, 3) - Z, w_differ), (at(32, 4) - Z, w_stream), (at(33, 0) - .4, w_splash), (at(33, 1) - Z, w_hunt), (at(33, 2) - .1, w_hear), (at(34, 0) - .4, w_years), (at(34, 1) - Z, w_morph), (at(35, 0) - .4, w_today), (at(35, 1) - Z, w_teeth), (at(35, 2) - Z, w_baleen), (at(35, 3) - .1, w_filter), (at(35, 4) - Z, w_guess), (at(35, 5) - .1, w_dolphins), (at(36, 0) - .4, w_notfish), (at(36, 1) - Z, w_likeus), (at(36, 2) - Z, w_breathe), (at(36, 3) - .1, w_nurse), (at(37, 0) - .4, w_sing), (at(38, 0) - .2, w_wow), (at(39, 0) - .4, w_see), (at(39, 1) - Z, w_story), (at(39, 3) - Z, w_bye)]
# ---- pictures for the page
def doc(w, h, bg, body, x=0, scale=None):
    k = scale or h / 900; return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g transform="translate({-x} 0) scale({k:.4f})">{SCENES[bg]}</g>{body}</svg>'
def dotted(pts, sharp):
    """A smooth outline through the numbered dots; corners stay sharp."""
    n = len(pts); d = f'M{f1(pts[0])}'
    for i in range(n):
        a, b, c, e = (pts[(i + k) % n] for k in (-1, 0, 1, 2)); u = (0, 0) if i in sharp else ((c[0] - a[0]) / 6, (c[1] - a[1]) / 6); v = (0, 0) if (i + 1) % n in sharp else ((e[0] - b[0]) / 6, (e[1] - b[1]) / 6)
        d += f'C{b[0]+u[0]:.1f} {b[1]+u[1]:.1f} {c[0]-v[0]:.1f} {c[1]-v[1]:.1f} {f1(c)}'
    return d + 'Z'
def dots_picture():
    js = open(HERE + '/../../data/animals.js').read(); pts = json.loads(js[js.index('points: [') + 8:].split(' },')[0]); o = dotted(pts, {4, 5, 6, 11, 12, 13, 14}); fit = 'transform="translate(73.3 -20.6) scale(.9453 .9478)"'
    pleats = ''.join(f'<path d="M{560-i*8} {662-i*26}C{700} {700-i*30} {860} {690-i*34} {1012+i*8} {560-i*16}" stroke="{BD}" stroke-width="5" fill="none" opacity=".35" stroke-linecap="round"/>' for i in range(4))
    return doc(1200, 900, 'reef', f'{g(fish(1), 180, 640, 1.5)}{g(fish(1.3, "#f7cf46", "#d99a1c"), 330, 760, 1.2)}{g(fish(1.6), 1010, 180, 1.2, -1)}{bubbles(1, 1120, 420, 6, 260)}<clipPath id="w"><path d="{o}"/></clipPath><path d="{o}" fill="{B}"/><g clip-path="url(#w)"><g {fit}><path d="M300 560C480 600 760 590 1090 500V900H300Z" fill="{BL}"/><path d="M800 715L745 800L625 850L655 730Q730 650 800 715Z" fill="{BD}"/>{pleats}<circle cx="700" cy="430" r="15" fill="#fff" opacity=".18"/><circle cx="600" cy="450" r="22" fill="#fff" opacity=".14"/><circle cx="800" cy="400" r="11" fill="#fff" opacity=".18"/></g></g><g {fit}><path d="M790 520Q930 590 1060 492" stroke="{BD}" stroke-width="8" fill="none" stroke-linecap="round"/>{eyes(850, 480, 17, 1)}<path d="M858 334q22 -12 46 1" stroke="{BD}" stroke-width="10" fill="none" stroke-linecap="round"/></g><path d="{o}" fill="none" stroke="{BD}" stroke-width="7" stroke-linejoin="round"/>', 200, 1)
def dino(x, y, s): return g(f'<path d="M-250 -40C-170 -70 -130 -120 -60 -124C10 -128 50 -110 84 -140C130 -190 150 -260 190 -300C206 -318 246 -312 252 -296C254 -284 226 -280 214 -272C190 -230 170 -150 116 -84C96 -60 80 -52 60 -50L-70 -48C-140 -46 -190 -36 -250 -40Z" fill="#7fae5b"/><path d="M-66 -70V0M-30 -66V0M40 -66V0M74 -76V0" stroke="#6a9748" stroke-width="26" stroke-linecap="round"/><circle cx="214" cy="-298" r="5" fill="{K}"/>', x, y, s)
def art():
    A = HERE + '/../../assets/'; t = 1.0
    P = {'whale': doc(1200, 800, 'deep', g(whale(t), 600, 350, 1.12) + g(whale(t + 1.2), 330, 610, .42) + bubbles(t, 1130, 560, 6, 330), 110),
         'whale-dots': dots_picture(),
         'fact-whale-biggest': doc(800, 600, 'top', f'<rect y="300" width="800" height="300" fill="#2f86b5"/><path d="M0 300q50 -14 100 0t100 0t100 0t100 0t100 0t100 0t100 0t100 0V600H0Z" fill="#2f86b5"/>' + g(boat(t), 640, 296, .55) + '<path d="M0 300C80 262 250 262 330 300Z" fill="#8cc152"/><path d="M0 298H330L300 316H0Z" fill="#dcc283"/>' + dino(170, 276, .58) + g(whale(t), 425, 450, .73), 260),
         'fact-whale-mammal': doc(800, 600, 'deep', g(whale(t), 425, 230, .73) + g(whale(t + 1), 330, 420, .34, rot=-12) + g(heart(), 590, 430, .9) + g(heart(), 670, 380, .5), 260),
         'fact-whale-breath': doc(800, 600, 'top', g(spout(t, 1.5), 545, 268) + g(whale(t, swim=.4), 330, 350, .8, rot=-3) + f'<path d="M0 372q50 -14 100 0t100 0t100 0t100 0t100 0t100 0t100 0t100 0V600H0Z" fill="#3f9cc9" opacity=".84"/>', 260),
         'fact-whale-baleen': doc(800, 600, 'reef', g(whale(t, mouth=1, swim=.5), 40, 260, 1.3) + krill(t, 610, 380), 260),
         'fact-whale-dolphin': doc(800, 600, 'top', g(whale(t, swim=.4), 420, 350, .7) + f'<path d="M0 330q50 -12 100 0t100 0t100 0t100 0t100 0t100 0t100 0t100 0V600H0Z" fill="#3f9cc9" opacity=".84"/>' + g(dolphin(t, 46), 270, 250, 1.0, rot=-14) + g(dolphin(t + 1, 46), 560, 330, .85, rot=16) + f'<path d="M0 430q50 -12 100 0t100 0t100 0t100 0t100 0t100 0t100 0t100 0V600H0Z" fill="#2f86b5"/>', 260),
         'fact-whale-pakicetus': doc(800, 600, 'bank', shadow(400, 520, 170) + g(creature(t), 395, 522, 1.38), 260)}
    for n, s in P.items(): open(A + n + '.svg', 'w').write(s)
    c = 4; sh = Image.new('RGB', (c * 480, 720), '#fff')
    for i, (n, s) in enumerate(P.items()):
        w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=470, output_height=470 * h // w))).convert('RGB'); sh.paste(im, (i % c * 480, i // c * 360))
    sh.save('out/whale-art.png')
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__': art() if sys.argv[1] == 'art' else film.main(still, raw, END, 'whale')
