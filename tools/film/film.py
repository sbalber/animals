"""The camel film: every frame is a pure function of time. usage: film.py sheet t1,t2,.. | film.py render"""
import os
for v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[v] = '1'
import io, json, math, subprocess, sys
from functools import lru_cache
from multiprocessing import Pool
import cairosvg
from PIL import Image, ImageDraw, ImageFont
from timeline import *
W, H, FPS = 1280, 720, 24
F, D, L, K = '#cf9350', '#a96f34', '#e6b878', '#2e1d10'
sin, cos, pi = math.sin, math.cos, math.pi
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ez(t, a, b): x = cl((t - a) / (b - a)); return x * x * (3 - 2 * x)
def mix(a, b, x): return a + (b - a) * x
def g(body, x=0, y=0, s=1, flip=1, o=1, rot=0): return f'<g transform="translate({x:.2f} {y:.2f}) rotate({rot:.2f}) scale({s * flip:.4f} {s:.4f})"' + (f' opacity="{o:.3f}"' if o < 1 else '') + f'>{body}</g>'
def pop(t, a): x = cl((t - a) / .5); return 0 if x <= 0 else 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2

# ---- animals. All face right with feet on y=0 and are centred near x=0.
def leg(x, y, h, c, a):
    lift = max(0, sin(a + pi / 2)) * 14
    b = f'<path d="M{x-28} {y-10}C{x-24} {y+h*.45} {x-19} {y+h*.5} {x-16} {y+h*.55}L{x-14} {y+h-14}H{x+14}L{x+16} {y+h*.55}C{x+20} {y+h*.5} {x+28} {y+h*.4} {x+30} {y-10}Z" fill="{c}"/><path d="M{x-24} {y+h}C{x-26} {y+h-24} {x+22} {y+h-26} {x+34} {y+h}Z" fill="{c}"/><path d="M{x+8} {y+h-9}V{y+h}" stroke="#7d4f22" stroke-width="3"/>'
    return f'<g transform="translate(0 {-lift:.1f}) rotate({-15*sin(a):.2f} {x} {y})">{b}</g>'
def camel(t, humps=1, walk=0., mouth=0., tone=None, fat=0., look=0.):
    c, d, l = tone or (F, D, L); a = walk * 2 * pi; st = 0 if walk == 0 else 1
    A = lambda p: st * (a + p)
    top = {1: 'C400 430 440 415 462 385C490 315 520 292 545 292C575 292 598 330 618 392C640 425 690 430 725 440', 2: 'C375 425 392 405 408 375C425 325 445 312 462 312C485 312 497 345 512 398C530 415 548 412 562 392C578 335 598 315 616 315C640 315 655 350 668 405C685 430 705 436 725 440'}[humps]
    tuft = ''.join(f'<path d="M{x-14} {y+10}Q{x-6} {y-16} {x+4} {y-18}Q{x+2} {y-4} {x+14} {y+10}Z" fill="{d}"/>' for x, y in {1: [(520, 300), (545, 292), (570, 303)], 2: [(445, 320), (464, 313), (600, 322), (618, 316)]}[humps])
    blink = (t % 3.4) < .14
    eye = f'<path d="M910 264Q922 270 936 262" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>' if blink else f'<circle cx="922" cy="262" r="10" fill="{K}"/><circle cx="{925+look:.1f}" cy="258" r="3.4" fill="#fff"/><path d="M908 254Q921 243 936 253M912 250L905 242M920 247L917 237M929 248L931 238" fill="none" stroke="{K}" stroke-width="3.6" stroke-linecap="round"/>'
    m = 26 * mouth
    jaw = f'<path d="M1008 298C985 304 962 302 944 294L950 {300+m*.6:.1f}C965 {318+m:.1f} 992 {316+m:.1f} 1004 {304+m*.8:.1f}Z" fill="#6b2b2b"/><path d="M948 {300+m*.6:.1f}C962 {326+m:.1f} 996 {324+m:.1f} 1006 {302+m*.8:.1f}C992 {314+m*.8:.1f} 966 {314+m*.8:.1f} 948 {300+m*.6:.1f}Z" fill="{c}"/>' if mouth > .02 else '<path d="M1006 300C985 306 965 304 950 296" fill="none" stroke="#6e4319" stroke-width="4" stroke-linecap="round"/>'
    fatp = f'<g opacity="{fat:.3f}"><path d="M470 395C492 335 520 312 545 312C570 312 590 345 606 398C570 420 510 420 470 395Z" fill="#fff0a8" stroke="#e0a92e" stroke-width="7" stroke-dasharray="16 10"/></g>' if fat > 0 else ''
    bob = st * 5 * sin(2 * a); nod = st * 2.2 * sin(2 * a + 1); tail = 7 * sin(t * 2.6)
    head = f'<g transform="rotate({nod - 7*mouth:.2f} 800 440)"><path d="M700 470C775 448 806 400 818 335C824 290 836 252 868 236C900 222 938 232 962 254L1002 274C1022 288 1016 316 990 318L940 320C906 324 896 345 890 385C880 460 862 520 815 552C760 560 690 520 700 470Z" fill="{c}"/><path d="M838 420C850 470 838 510 812 540C842 524 868 480 880 430C868 440 850 436 838 420Z" fill="{d}" opacity=".55"/><path d="M866 240C850 222 850 200 862 190C882 200 888 220 884 236Z" fill="{d}"/><path d="M880 234C888 226 908 222 920 232C908 240 892 242 880 234Z" fill="{d}"/>{eye}<path d="M990 280q8 0 10 6" fill="none" stroke="#6e4319" stroke-width="4" stroke-linecap="round"/>{jaw}</g>'
    body = f'<path d="M330 505C328 455 350 440 370 432{top}C775 450 800 470 812 500C815 545 800 566 775 575C700 602 450 604 385 582C345 566 332 545 330 505Z" fill="{c}"/><path d="M385 582C450 604 700 602 775 575C808 562 831 541 838 515C800 548 720 560 610 560C500 560 420 556 345 540C352 562 365 575 385 582Z" fill="{l}" opacity=".7"/>'
    return f'<g transform="translate(-640 -796)" stroke-linejoin="round">{leg(430,560,235,d,A(pi))}{leg(725,545,250,d,A(pi))}<g transform="translate(0 {bob:.2f})"><g transform="rotate({tail:.1f} 338 490)"><path d="M338 490C300 505 296 570 304 612" fill="none" stroke="{d}" stroke-width="13" stroke-linecap="round"/><path d="M304 605C290 625 292 650 306 662C320 648 320 625 304 605Z" fill="#6e4319"/></g>{body}{tuft}{fatp}</g>{leg(385,555,240,c,A(0))}{leg(770,540,255,c,A(0))}<g transform="translate(0 {bob:.2f})">{head}</g></g>'
def hexmix(a, b, x): return '#' + ''.join(f'{round(mix(int(a[i:i+2],16), int(b[i:i+2],16), x)):02x}' for i in (1, 3, 5))
def ancestor(t, q, walk=0.):
    """One creature that grows from a hare-sized early relative (q=0) towards a camel shape (q=1)."""
    lg, a, b = mix(62, 235, q), mix(78, 215, q), mix(40, 92, q); cy = -(lg + b * .62); hs = mix(27, 50, q); nl = mix(40, 235, q)
    c, d, l = hexmix('#a5713f', F, q), hexmix('#7d5128', D, q), hexmix('#e2c08f', L, q); ang = walk * 2 * pi; lw = mix(13, 40, q)
    def lgp(x, ph, col):
        s = sin(ang + ph) * mix(17, 34, q); lf = max(0, cos(ang + ph)) * mix(7, 16, q)
        return f'<path d="M{x:.1f} {cy+b*.3:.1f}Q{x+s*.2:.1f} {-lg*.45:.1f} {x+s:.1f} {-lw*.35-lf:.1f}" stroke="{col}" stroke-width="{lw:.1f}" fill="none" stroke-linecap="round"/><ellipse cx="{x+s+lw*.2:.1f}" cy="{-lw*.3-lf:.1f}" rx="{lw*.68:.1f}" ry="{lw*.34:.1f}" fill="{d}"/>'
    nx, ny = a * .72, cy - b * .15; hx, hy = nx + nl * mix(.72, .42, q) + hs * .5, ny - nl * mix(.72, .95, q) - hs * .2
    spots = ''.join(f'<ellipse cx="{a*u:.1f}" cy="{cy+b*v:.1f}" rx="7" ry="5" fill="#f3dfbd"/>' for u, v in ((-.6, -.3), (-.3, -.5), (0, -.45), (.3, -.4), (-.45, .1), (-.1, 0), (.2, .05)))
    hump = f'<path d="M{-a*.55:.1f} {cy-b*.6:.1f}Q{-a*.1:.1f} {cy-b*.8-mix(0,190,ez(q,.45,1)):.1f} {a*.4:.1f} {cy-b*.6:.1f}Z" fill="{c}"/>'
    er = mix(23, 30, q); blink = (t % 2.9) < .13
    eye = f'<path d="M{hx+hs*.05:.1f} {hy-hs*.1:.1f}h{hs*.35:.1f}" stroke="{K}" stroke-width="4" stroke-linecap="round"/>' if blink else f'<circle cx="{hx+hs*.2:.1f}" cy="{hy-hs*.12:.1f}" r="{mix(6,9,q):.1f}" fill="{K}"/><circle cx="{hx+hs*.27:.1f}" cy="{hy-hs*.2:.1f}" r="{mix(2.2,3,q):.1f}" fill="#fff"/>'
    ear = lambda dx, r: f'<ellipse cx="{hx-hs*.5+dx:.1f}" cy="{hy-hs*.85:.1f}" rx="{er*.32:.1f}" ry="{er*.8:.1f}" fill="{d}" transform="rotate({r} {hx-hs*.5+dx:.1f} {hy-hs*.5:.1f})"/>'
    return f'{lgp(-a*.5,pi,d)}{lgp(a*.58,pi,d)}<path d="M{-a*.95:.1f} {cy-b*.2:.1f}q{-a*.22:.1f} {b*.3:.1f} {-a*.16:.1f} {b*mix(.7,1.4,q):.1f}" stroke="{d}" stroke-width="{mix(8,12,q):.1f}" fill="none" stroke-linecap="round"/>{hump}<path d="M{nx-a*.18:.1f} {ny+b*.3:.1f}Q{nx+nl*.35:.1f} {ny:.1f} {hx-hs*.3:.1f} {hy+hs*.1:.1f}" stroke="{c}" stroke-width="{mix(34,74,q):.1f}" fill="none" stroke-linecap="round"/><ellipse cy="{cy:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{c}"/><ellipse cy="{cy+b*.5:.1f}" rx="{a*.75:.1f}" ry="{b*.42:.1f}" fill="{l}" opacity=".75"/><g opacity="{1-ez(q,0,.4):.2f}">{spots}</g>{ear(0,-14)}{ear(hs*.35,12)}<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="{hs:.1f}" ry="{hs*.72:.1f}" fill="{c}"/><ellipse cx="{hx+hs*.85:.1f}" cy="{hy+hs*.18:.1f}" rx="{hs*.6:.1f}" ry="{hs*.42:.1f}" fill="{c}"/><circle cx="{hx+hs*1.3:.1f}" cy="{hy+hs*.05:.1f}" r="{hs*.1:.1f}" fill="{K}"/>{eye}{lgp(-a*.62,0,c)}{lgp(a*.7,0,c)}'
def llama(t, walk=0., alpaca=False):
    m, s2, hoof = ('#c98f5c', '#a87243', '#5d3f24') if alpaca else ('#fff6e6', '#d9c7ae', '#8a6a4a'); a = walk * 2 * pi; st = 1 if walk else 0
    def lg(x, c, p):
        r = st * 13 * sin(a + p); return f'<g transform="rotate({r:.1f} {x} 250)"><path d="M{x-16} 235H{x+16}V345H{x-16}Z" fill="{c}"/><path d="M{x-17} 334H{x+17}V348H{x-17}Z" fill="{hoof}"/></g>'
    blink = (t % 3.1) < .13
    eye = '<path d="M278 55h12" stroke="#2e1d10" stroke-width="4" stroke-linecap="round"/>' if blink else '<circle cx="284" cy="54" r="6" fill="#2e1d10"/><circle cx="286" cy="52" r="2" fill="#fff"/>'
    neck = 'M60 215C56 165 110 150 160 156C200 160 225 150 232 120L238 60C240 34 262 26 286 34L318 50C332 60 326 78 310 80L286 82C282 130 290 190 268 236C250 280 100 284 74 256C64 244 60 232 60 215Z'
    fluff = f'<circle cx="256" cy="34" r="22" fill="{m}"/><circle cx="276" cy="28" r="18" fill="{m}"/><circle cx="240" cy="50" r="17" fill="{m}"/>' if alpaca else ''
    return f'<g transform="translate(-175 -348)">{lg(112,s2,pi)}{lg(238,s2,pi)}<path d="M70 170C40 170 30 200 48 214C60 206 66 200 78 196Z" fill="{m}"/><path d="M244 42C234 18 238 0 250 -8C262 4 262 22 258 38ZM264 36C262 14 270 0 280 -4C288 10 284 26 276 38Z" fill="{s2}"/><path d="{neck}" fill="{m}"/>{fluff}{lg(88,m,0)}{lg(262,m,0)}{eye}<path d="M316 58l5 4M314 70q-10 3 -18 0" stroke="#6e4319" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M90 200q10 -12 20 0t20 0t20 0M110 230q10 -12 20 0t20 0t20 0M170 190q10 -12 20 0t20 0M190 220q10 -12 20 0t20 0" stroke="{s2}" stroke-width="5" fill="none" stroke-linecap="round"/></g>'
def heart(s=1): return f'<path transform="scale({s})" d="M0 30C-60 -10 -40 -55 0 -25C40 -55 60 -10 0 30Z" fill="#e8517a"/>'
def shadow(x, y, rx, o=.25): return f'<ellipse cx="{x:.1f}" cy="{y}" rx="{rx:.1f}" ry="{rx*.09:.1f}" fill="#5a3a10" opacity="{o}"/>'

# ---- backgrounds, drawn once per process
def sv(b, w=1600, h=900): return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{b}</svg>'.encode()))).convert('RGB')
def grad(a, b): return f'<defs><linearGradient id="s" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="1600" height="900" fill="url(#s)"/>'
def cloud(x, y, s): return g('<ellipse rx="80" ry="26" fill="#fff"/><circle cx="-30" cy="-18" r="30" fill="#fff"/><circle cx="18" cy="-26" r="38" fill="#fff"/>', x, y, s)
def palm(x, y, s):
    lv = ''.join(f'<path d="M0 0C{a} {b} {c} {d} {e} {f}C{c*.8:.0f} {d+34} {a*.7:.0f} {b+34} 0 0Z" fill="{col}"/>' for a, b, c, d, e, f, col in [(-40,-60,-110,-60,-150,10,'#3f8f4b'),(40,-60,110,-60,150,10,'#3f8f4b'),(-50,-90,-90,-110,-130,-70,'#57a85c'),(50,-90,90,-110,130,-70,'#57a85c'),(-20,-20,-80,10,-100,80,'#2f7a3e'),(20,-20,80,10,100,80,'#2f7a3e')])
    return g(f'<path d="M-10 0C-4 100 -30 210 -24 300H18C10 210 22 100 10 0Z" fill="#9a6a3a"/>{lv}<circle cx="-12" cy="14" r="12" fill="#b5532c"/><circle cx="12" cy="16" r="12" fill="#c9652f"/>', x, y, s)
def tree(x, y, s, c='#3f8f4b'): return g(f'<path d="M-14 0L-8 -170H8L14 0Z" fill="#7b5129"/><circle cy="-210" r="80" fill="{c}"/><circle cx="-55" cy="-170" r="55" fill="{c}"/><circle cx="55" cy="-170" r="55" fill="{c}"/>', x, y, s)
def fern(x, y, s): return g(''.join(f'<path d="M0 0Q{dx*.4} {-h} {dx} {-h*.7}Q{dx*.5} {-h*.6} 0 0Z" fill="{c}"/>' for dx, h, c in ((-90, 60, '#2f7a3e'), (90, 60, '#2f7a3e'), (-60, 110, '#57a85c'), (60, 110, '#57a85c'), (-20, 140, '#6cbb68'), (24, 135, '#6cbb68'))), x, y, s)
SUN = '<circle cx="1330" cy="150" r="104" fill="#ffe9a3" opacity=".6"/><circle cx="1330" cy="150" r="70" fill="#ffc93f"/>'
SCENES = {
 'desert': grad('#6fc3e8', '#e6f4f2') + SUN + cloud(300, 150, 1) + cloud(760, 100, .8) + '<path d="M0 520L160 400L300 500L460 370L680 540V640H0Z" fill="#b99ac0"/><path d="M900 540L1090 410L1230 500L1390 380L1600 490V640H900Z" fill="#a98bb5"/><path d="M0 560C240 480 500 490 740 550S1260 610 1600 510V900H0Z" fill="#f6d58d"/>' + palm(1460, 420, .75) + palm(1530, 480, .55) + palm(90, 450, .65) + '<path d="M0 670C270 590 560 620 850 680S1330 730 1600 640V900H0Z" fill="#efc06c"/><path d="M0 800C300 760 640 790 930 810S1390 820 1600 780V900H0Z" fill="#e3a950"/>',
 'forest': grad('#a9e0ea', '#eaf7dd') + cloud(420, 120, .8) + cloud(1180, 90, .9) + ''.join(tree(x, 640, s, c) for x, s, c in ((60, 1.5, '#7dbb77'), (330, 1.2, '#8cc785'), (620, 1.35, '#7dbb77'), (930, 1.15, '#8cc785'), (1230, 1.4, '#7dbb77'), (1500, 1.3, '#8cc785'))) + '<path d="M0 600C300 560 700 620 1000 590S1450 570 1600 600V900H0Z" fill="#8cc152"/>' + tree(40, 760, 2, '#3f8f4b') + tree(1560, 760, 2.1, '#3f8f4b') + '<path d="M0 740C300 700 800 760 1100 730S1500 720 1600 740V900H0Z" fill="#74ad3f"/>' + fern(260, 790, 1) + fern(1330, 800, 1.1) + fern(1130, 760, .7) + fern(450, 760, .6),
 'plain': grad('#8fd0ea', '#fbf0d0') + SUN + cloud(380, 130, .9) + '<path d="M0 560L260 470L520 560L820 450L1120 560L1360 480L1600 550V700H0Z" fill="#a9b88a"/><path d="M0 610C300 570 800 620 1100 600S1500 580 1600 610V900H0Z" fill="#d9c56c"/>' + tree(1420, 640, .8, '#7fae4e') + tree(210, 650, .7, '#7fae4e') + '<path d="M0 740C300 700 800 760 1100 730S1500 720 1600 740V900H0Z" fill="#c4ad52"/>' + ''.join(f'<path d="M{x} {y}q-6 -34 -16 -44M{x} {y}q0 -36 2 -54M{x} {y}q8 -32 18 -42" stroke="#9a8736" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ((130, 790), (420, 850), (700, 800), (980, 860), (1260, 800), (1490, 850))),
 'steppe': grad('#9fc9e4', '#f0f4f2') + cloud(260, 130, .9) + cloud(1100, 110, 1) + '<path d="M0 540L200 330L360 470L560 260L800 500L1000 320L1200 480L1400 290L1600 460V660H0Z" fill="#8fa3b8"/><path d="M200 330L250 382L205 402L156 376ZM560 260L622 334L566 352L504 319ZM1000 320L1052 374L1004 392L956 372ZM1400 290L1460 348L1404 368L1346 341Z" fill="#fff"/><path d="M0 600C300 560 800 620 1100 590S1500 570 1600 600V900H0Z" fill="#c9bd83"/><path d="M0 740C300 700 800 760 1100 730S1500 720 1600 740V900H0Z" fill="#b3a566"/>',
 'andes': grad('#7cc7ea', '#e8f6f4') + SUN + cloud(300, 120, .8) + '<path d="M0 600L240 230L420 430L700 130L980 460L1180 250L1400 480L1600 330V700H0Z" fill="#8397b3"/><path d="M240 230L310 308L246 334L174 332ZM700 130L800 248L712 284L590 248ZM1180 250L1250 324L1184 350L1112 324Z" fill="#fff"/><path d="M0 620C300 540 800 600 1100 570S1500 540 1600 590V900H0Z" fill="#8cc152"/><path d="M0 760C300 710 800 780 1100 740S1500 730 1600 750V900H0Z" fill="#74ad3f"/>',
 'time': grad('#1d2350', '#4b3a86') + ''.join(f'<circle cx="{(i*397)%1600}" cy="{(i*251)%900}" r="{1.5+i%4}" fill="#fff" opacity="{.35+.15*(i%4)}"/>' for i in range(110)),
}
@lru_cache(None)
def scene(n): return sv(SCENES[n])
def view(n, x=.5, y=1., z=1.):
    """A 16:9 window on a background; z is zoom, x/y the position from 0 to 1."""
    w = 1600 / 1.1 / z; h = w * 9 / 16; im = scene(n); a, b = (1600 - w) * x, (900 - h) * y
    return im.resize((W, H), Image.BILINEAR, box=(a, b, a + w, b + h))

# ---- map. Pacific-centred, so Asia, the land bridge and the Americas are connected.
S = W / 360; MR = 5
def mp(lon, lat): return ((lon + 25) % 360) * S, 40 + (84 - lat) * S * 1.18
LAND, SEA = '#ecd394', '#76c1e4'
BRIDGE = [(174, 64), (180, 61.5), (187, 59.5), (195, 57.5), (202, 57.5), (204, 62), (200, 67), (196, 70.5), (188, 71.5), (181, 70), (176, 68)]
@lru_cache(None)
def world():
    im = Image.new('RGB', (W * MR, H * MR), SEA); masks = []
    polys = []
    for f in json.load(open('map/land50.json'))['features']:
        c = f['geometry']['coordinates']
        for p in ([c] if f['geometry']['type'] == 'Polygon' else c):
            r = p[0]; lat = sum(q[1] for q in r) / len(r)
            if lat < -60: continue
            sh = 360 if sum(q[0] for q in r) / len(r) < -25 else 0
            polys.append([((x + sh + 25) * S * MR, (40 + (84 - y) * S * 1.18) * MR) for x, y in r])
    d = ImageDraw.Draw(im)
    for p in polys: d.line(p + p[:1], fill='#a5d8ee', width=22, joint='curve')
    m = Image.new('L', im.size, 0); dm = ImageDraw.Draw(m)
    for p in polys: d.polygon(p, fill=LAND); d.line(p + p[:1], fill=LAND, width=4); dm.polygon(p, fill=255)
    b = im.copy(); db = ImageDraw.Draw(b); q = [(mp(*x)[0] * MR, mp(*x)[1] * MR) for x in BRIDGE]
    db.polygon(q, fill='#cfd18a'); db.line(q + q[:2], fill='#cfd18a', width=60, joint='curve')
    b.paste(Image.new('RGB', im.size, LAND), mask=m)
    n = im.copy(); y0 = int(mp(0, 8.5)[1] * MR); x0 = int(190 * S * MR); box = (x0, 0, int(335 * S * MR), y0)
    n.paste(Image.new('RGB', (box[2] - box[0], y0), '#f2a64d'), box[:2], m.crop(box))
    return im, b, n
def cam(t, keys):
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1: x = ez(t, t0, t1); return [mix(u, v, x) for u, v in zip(a, b)]
    return list(keys[-1][1])
def mapview(c, bridge=0., north=0.):
    cx, cy, z = c; w, h = W / z, H / z; x = cl(cx - w / 2, 0, W - w); y = cl(cy - h / 2, 0, H - h); box = tuple(v * MR for v in (x, y, x + w, y + h))
    im, b, n = world(); r = lambda i: i.resize((W, H), Image.BILINEAR, box=box, reducing_gap=2.)
    o = r(im)
    if bridge > 0: o = Image.blend(o, r(b), bridge)
    if north > 0: o = Image.blend(o, r(n), north)
    return o, lambda px, py: ((px - x) * z, (py - y) * z)
def spline(pts, u):
    n = len(pts) - 1; i = min(int(u * n), n - 1); x = u * n - i; P = [pts[max(0, min(n, i + k))] for k in (-1, 0, 1, 2)]
    return tuple(.5 * (2 * P[1][k] + (P[2][k] - P[0][k]) * x + (2 * P[0][k] - 5 * P[1][k] + 4 * P[2][k] - P[3][k]) * x * x + (3 * P[1][k] - P[0][k] - 3 * P[2][k] + P[3][k]) * x ** 3) for k in (0, 1))
R_ASIA = [mp(*p) for p in ((-103, 43), (-122, 54), (-150, 64.5), (-170, 65), (170, 65.5), (140, 61), (112, 52), (95, 46))]
R_WEST = [mp(*p) for p in ((95, 46), (72, 43), (55, 36), (44, 27), (28, 24), (8, 25))]
R_SOUTH = [mp(*p) for p in ((-103, 40), (-101, 24), (-92, 16), (-80, 7.5), (-76, -3), (-71, -16), (-68, -26))]
def route(pts, u, tf, c='#d2452f'):
    if u <= 0: return '', None
    q = [tf(*spline(pts, u * i / 60)) for i in range(61)]
    return '<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in q) + f'" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/><path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in q) + f'" fill="none" stroke="{c}" stroke-width="8" stroke-dasharray="4 16" stroke-linecap="round"/>', q[-1]
def ring(x, y, t, c='#d2452f'): r = 26 + 26 * (t * .9 % 1); return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="none" stroke="{c}" stroke-width="7" opacity="{1-(t*.9%1):.2f}"/>'
def waves(tf, t, pts, o=1): return f'<g opacity="{o:.2f}">' + ''.join('<path d="M{0:.1f} {1:.1f}q14 -12 28 0t28 0" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".75"/>'.format(tf(*mp(*p))[0] - 28 + 8 * sin(t * 1.6 + i), tf(*mp(*p))[1]) for i, p in enumerate(pts)) + '</g>'

# ---- text
@lru_cache(None)
def words(s, size, fill, edge='#ffffff', w=8):
    f = ImageFont.truetype('/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf', size, layout_engine=ImageFont.Layout.RAQM)
    b = f.getbbox(s, direction='rtl', language='he', stroke_width=w); im = Image.new('RGBA', (b[2] - b[0] + 8, b[3] - b[1] + 8))
    ImageDraw.Draw(im).text((4 - b[0], 4 - b[1]), s, font=f, fill=fill, direction='rtl', language='he', stroke_width=w, stroke_fill=edge); return im
def put(im, s, cx, cy, size, o=1., fill='#7a3b10', edge='#ffffff', w=8):
    if o <= 0: return
    p = words(s, size, fill, edge, w)
    if o < 1: p = p.copy(); p.putalpha(p.getchannel('A').point(lambda v: int(v * o)))
    im.paste(p, (int(cx - p.width / 2), int(cy - p.height / 2)), p)
def over(im, b):
    p = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{b}</svg>'.encode()))); im.paste(p, (0, 0), p); return im

# ---- shots
G = 660
def s_title(t):
    im = over(view('desert', .5, 1, 1 + .015 * t), shadow(400, G, 190) + g(camel(t), 400, G, .62) + shadow(740, G + 8, 90) + g(camel(t + 1.3), 740, G + 8, .3))
    put(im, 'הַמַּסָּע הַמֻּפְלָא', 850, 170, 78, ez(t, .3, 1)); put(im, 'שֶׁל הַגָּמָל', 850, 290, 78, ez(t, .7, 1.4)); return im
def s_hello(t):
    x = mix(-330, 610, ez(t, AT['01'] - .3, cue('01', 6.2))); mv = t < cue('01', 6.0); w = (x / 210) if mv else 0
    return over(view('desert', .2 + .3 * ez(t, 3, 12), 1), shadow(x, G, 210) + g(camel(t, walk=w), x, G, .74) + shadow(x - 330, G + 14, 95) + g(camel(t + 1, walk=w * 2.2 if mv else 0), x - 330, G + 14, .33))
def s_question(t):
    c = cam(t, [(cue('01', 8), (W * .2, 300, 1.9)), (cue('01', 11.2), (W / 2, H / 2, 1)), (99, (W / 2, H / 2, 1))]); n = ez(t, cue('01', 12.2), cue('01', 12.9))
    im, tf = mapview(c, north=n * (.75 + .25 * sin(t * 7))); x, y = tf(*mp(35, 25)); X, Y = tf(*mp(-100, 44)); b = shadow(x, y + 34, 60) + g(camel(t), x, y + 34, .24)
    p = pop(t, cue('01', 12.3))
    if p > 0: b += ring(X, Y, t) + g(ancestor(t, .35), X, Y + 45, .42 * p)
    im = over(im, b); q = pop(t, cue('01', 8.6)) * (1 - ez(t, cue('01', 12), cue('01', 12.4)))
    if q > .05: put(im, '?', x + 95, y - 105, int(110 * q), 1, '#d2452f')
    return im
def s_time(t):
    a = t - cue('01', 13.9); sp = a * 260
    ticks = ''.join(f'<path d="M0 -205V-{178 if i%3 else 165}" stroke="#7a3b10" stroke-width="{7 if i%3 else 12}" stroke-linecap="round" transform="rotate({i*30})"/>' for i in range(12))
    swirl = ''.join(f'<circle cx="{(290+i*13)*cos(-a*1.7+i*.7):.1f}" cy="{(290+i*13)*sin(-a*1.7+i*.7):.1f}" r="{5+i%5}" fill="{("#ffd95a","#8fd0ea","#ff9ab5")[i%3]}"/>' for i in range(26))
    clock = f'<circle r="240" fill="#ffd36b"/><circle r="218" fill="#fff8ea"/>{ticks}<path d="M0 20V-120" stroke="#2e1d10" stroke-width="16" stroke-linecap="round" transform="rotate({-sp/6:.1f})"/><path d="M0 26V-172" stroke="#d2452f" stroke-width="10" stroke-linecap="round" transform="rotate({-sp:.1f})"/><circle r="15" fill="#2e1d10"/>'
    return over(view('time', .5, .5, 1 + .03 * a), g(swirl, 640, 360, 1) + g(clock, 640, 360, mix(.85, 1.1, ez(a, 0, 6)), rot=4 * sin(a * 2)))
def s_small(t):
    a = t - AT['02']; x = mix(330, 720, ez(a, .3, 8.5)); mv = .3 < a < 8.3; hop = abs(sin(a * 5)) * 10 if mv else 0
    b = shadow(x, G - 10, 120) + g(ancestor(t, 0, x / 150 if mv else 0), x, G - 10 - hop, 1.55) + shadow(x - 260, G + 30, 80) + g(ancestor(t + 1.1, 0, x / 105 if mv else 0), x - 260, G + 30 - hop * .7, 1.0)
    return over(view('forest', .3 + .35 * ez(a, 0, 9), 1, 1 + .05 * ez(a, 0, 9)), b)
def s_compare(t):
    a = t - cue('02', 9.6); return over(view('forest', .65, 1, 1.05), shadow(800, G, 230) + g(camel(t), 800, G, .88 * pop(a, .5)) + shadow(330, G, 85) + g(ancestor(t, 0), 330, G, 1.0) if a > .5 else shadow(330, G, 85) + g(ancestor(t, 0), 330, G, 1.0))
def s_grow(t):
    a, b = cue('02', 13.8), cue('02', 18.3); q = ez(t, a, b); im = Image.blend(view('forest', .3 + .3 * q, 1), view('plain', .3 + .3 * q, 1), ez(t, a + .8, b - 1.6))
    return over(im, shadow(620, G, mix(110, 250, q)) + g(ancestor(t, q, (t - a) * mix(1.7, .85, q)), 620, G, mix(1.15, .95, q)))
BR = mp(190, 64)
def s_sea(t):
    c = cam(t, [(AT['03'], (W * .56, 250, 1.25)), (cue('03', 4.6), (BR[0], BR[1] + 14, 4.2)), (99, (BR[0], BR[1] + 14, 4.4))]); up = ez(t, cue('03', 6.0), cue('03', 8.4))
    im, tf = mapview(c, bridge=up); return over(im, waves(tf, t, ((186, 61), (191.5, 65.8), (193, 60.5), (189, 68.5), (180, 58.5), (198, 57)), 1 - up) + waves(tf, t + 1, ((176, 57), (196, 54.5)), up))
def s_cross(t):
    a, b = cue('03', 10.5), cue('03', 15.3); u = .2 + .8 * ez(t, a, b)
    im, tf = mapview(cam(t, [(a - .4, (BR[0], BR[1] + 14, 3.6)), (a + 1.6, (BR[0] - 20, BR[1] + 20, 2.6)), (b, (W * .46, 235, 1.75))]), bridge=1); r, (x, y) = route(R_ASIA, u, tf)
    return over(im, r + shadow(x, y + 12, 50) + g(camel(t, walk=t * 1.3), x, y + 12, .23, -1) + shadow(x + 88, y + 16, 38) + g(camel(t + 1, walk=t * 1.3 + .3), x + 88, y + 16, .17, -1))
GREY, DARK = ('#b98a62', '#8f6440', '#dcb890'), ('#a8683a', '#7c4722', '#cf9a69')
def s_asia(t):
    a = t - cue('03', 16.0); dx = a * 26; w = a * .8
    herd = [(310, G - 40, .5, 2, GREY), (980, G - 36, .5, 1, DARK), (640, G + 14, .74, 2, None)]
    return over(view('steppe', .25 + .03 * a, 1), ''.join(shadow(x - 60 + dx, y, 290 * s) + g(camel(t + i, h, w + i * .37, tone=c), x - 60 + dx, y, s) for i, (x, y, s, h, c) in enumerate(herd)))
def s_south(t):
    a, b = cue('04', 5.0), cue('04', 8.9); u = ez(t, a, b)
    im, tf = mapview(cam(t, [(AT['04'] - .6, (W * .74, 260, 1.5)), (a, (W * .77, 280, 1.8)), (b, (W * .8, 400, 1.6))]), bridge=0); r, e = route(R_SOUTH, u, tf, '#7a3bb5'); x, y = e or tf(*R_SOUTH[0])
    return over(im, ring(*tf(*R_SOUTH[0]), t, '#7a3bb5') * (u < .1) + r + shadow(x, y + 14, 46) + g(ancestor(t, .42, t * 1.6 if 0 < u < 1 else 0), x, y + 14, .42) + shadow(x - 84, y + 18, 36) + g(ancestor(t + 1, .42, t * 1.6 + .4 if 0 < u < 1 else 0), x - 84, y + 18, .3))
def s_llama(t):
    a = t - cue('04', 9.0); x = mix(-160, 500, ez(a, 0, 2.6)); X = mix(1440, 900, ez(a, 1.0, 3.2)); w1 = a * 1.5 if a < 2.4 else 0; w2 = a * 1.6 if a < 3.0 else 0
    return over(view('andes', .5, 1, 1 + .02 * a), shadow(x, G, 150) + g(llama(t, w1), x, G, 1.25) + shadow(X, G + 6, 130) + g(llama(t + 1, w2, True), X, G + 6, 1.05, -1))
def s_family(t):
    a = t - cue('04', 11.7); p = pop(t, cue('04', 13.5)); h = 1 + .08 * sin(t * 6)
    b = shadow(225, G, 130) + g(llama(t), 225, G, 1.1) + shadow(1085, G + 4, 115) + g(llama(t + 1, 0, True), 1085, G + 4, .95, -1)
    if p > 0: b += shadow(650, G - 14, 190) + g(camel(t), 640, G - 14, .66 * p) + ''.join(g(heart(), x, y, s * p * h) for x, y, s in ((440, 190, .9), (900, 200, .8), (560, 110, .6)))
    return over(view('andes', .5, 1, 1.12 + .01 * a), b)
def s_humps(t):
    s = cue('05', 5.3); x = ez(t, s - .5, s + .2); sp = W * (1 - .5 * x); L_ = view('desert', .75, 1, 1.05); im = L_.copy()
    if x > 0: im.paste(view('steppe', .4, 1, 1.05), (0, 0)); im.paste(L_.crop((int(W - sp), 0, W, H)), (int(W - sp), 0))
    b = shadow(mix(640, 965, x), G, 190) + g(camel(t), mix(640, 965, x), G, mix(.85, .66, x)); one = pop(t, cue('05', 1.9)) * (1 - 0)
    if x > 0: b += shadow(320, G, 190, .25 * x) + g(camel(t + 1, 2, tone=GREY), mix(-300, 320, x), G, .66) + f'<path d="M{W-sp:.1f} 0V{H}" stroke="#fff" stroke-width="{10*x:.1f}"/>'
    cx, cy = mix(640, 965, x), mix(95, 130, x); b += g('<circle r="62" fill="#fff8ea" stroke="#c29a4b" stroke-width="7"/>', cx, cy, one) if one > 0 else ''
    two = pop(t, cue('05', 6.4)); b += g('<circle r="62" fill="#fff8ea" stroke="#c29a4b" stroke-width="7"/>', 320, 130, two) if two > 0 else ''
    im = over(im, b)
    if one > .1: put(im, '1', cx, cy, max(8, int(76 * one)), 1, w=0)
    if two > .1: put(im, '2', 320, 130, max(8, int(76 * two)), 1, w=0)
    return im
def s_fat(t):
    a = t - cue('05', 10.0); z = ez(a, .1, 2.2); f = ez(t, cue('05', 14.2), cue('05', 14.9)); s = mix(.8, 1.75, z); x, y = mix(640, 800, z), mix(G, 990, z)
    b = g(camel(t, fat=f), x, y, s); no = pop(t, cue('05', 16.3)); q = pop(t, cue('05', 10.4)) * (1 - f)
    if f > 0: b += ''.join(g('<path d="M0 -26L6 -6L26 0L6 6L0 26L-6 6L-26 0L-6 -6Z" fill="#ffd93b"/>', px, py, f * (.8 + .4 * sin(t * 5 + i))) for i, (px, py) in enumerate(((470, 90), (790, 110), (420, 260), (840, 260))))
    if no > 0: b += g('<circle r="112" fill="#fff8ea" stroke="#c29a4b" stroke-width="8"/><path d="M0 -76C34 -26 52 -4 52 24A52 52 0 0 1 -52 24C-52 -4 -34 -26 0 -76Z" fill="#4fb3d9"/><path d="M-62 -58L62 66" stroke="#d2452f" stroke-width="17" stroke-linecap="round"/>', 170, 190, no)
    im = over(view('desert', .5, 1 - .3 * z, 1 + .25 * z), b)
    if q > .1 and t > cue('05', 12.6): put(im, '?', 640, 215, int(120 * min(1, q)), 1 - f, '#d2452f')
    return im
def s_call(t):
    a = t - AT['call']; m = 0
    for s, d in ((.05, 1.15), (1.35, 1.5)):
        if s < a < s + d: m = sin(pi * (a - s) / d) ** .5 * (.85 + .15 * sin(a * 40))
    z = ez(t, AT['06'] - .3, AT['call']); s = mix(.9, 1.45, z); x, y = mix(600, 270, z), mix(G, 1020, z); b = g(camel(t, mouth=m), x, y, s); mx, my = x + 372 * s, y - 490 * s
    if m > 0: b += ''.join(f'<path d="M{mx+r*.62:.0f} {my-r*.7:.0f}A{r:.0f} {r:.0f} 0 0 1 {mx+r*.62:.0f} {my+r*.7:.0f}" fill="none" stroke="#d2452f" stroke-width="13" stroke-linecap="round" opacity="{cl(1-(r-60)/230)*m:.2f}"/>' for r in (60 + (a * 190 + k * 75) % 225 for k in range(3)))
    im = over(view('desert', .35, 1 - .3 * z, 1 + .2 * z), b); put(im, 'קול להמחשה', 1130, 685, 24, ez(a, -.2, .2) * (1 - ez(a, 2.8, 3.2)), '#5a3a10', w=4); return im
def s_friends(t):
    a = t - AT['08']; return over(view('plain', .5, 1), shadow(430, G, 210) + g(camel(t), 430, G, .78) + shadow(940, G, 140) + g(llama(t + .8), 940, G, 1.3, -1) + (g(heart(), 700, 170, pop(a, 1.6) * (1 + .08 * sin(t * 6))) if a > 1.6 else ''))
def s_recap(t):
    a, b = cue('08', 5.2), cue('08', 10.0); im, tf = mapview((W / 2, H / 2, 1), bridge=.8); u = ez(t, a, b - .6); r1, e1 = route(R_ASIA + R_WEST[1:], u, tf); r2, e2 = route(R_SOUTH, u, tf, '#7a3bb5'); o = tf(*mp(-103, 41)); v = r1 + r2 + ring(*o, t)
    if e1: v += g(camel(t, 1 if u > .75 else 2, t * 1.3 if u < 1 else 0), e1[0], e1[1] + 14, .22, -1)
    if e2: v += g(llama(t, t * 1.6 if u < 1 else 0), e2[0], e2[1] + 14, .4)
    return over(im, v)
def s_bye(t):
    a = t - cue('08', 10.7); h = lambda i: abs(sin(a * 4.2 + i)) * 16 * (1 - ez(a, 2.4, 3.2))
    im = over(view('desert', .5, 1), ''.join(shadow(x, G, w) + g(b, x, G - h(i), s, f) for i, (x, w, b, s, f) in enumerate(((230, 150, camel(t, 2, tone=GREY), .5, 1), (560, 200, camel(t + .7), .68, 1), (860, 90, camel(t + 1.5), .32, -1), (1080, 120, llama(t), 1.1, -1)))) + ''.join(g(heart(), x, 250 - 40 * ((a * .5 + k * .3) % 1), .55, o=1 - ((a * .5 + k * .3) % 1)) for k, x in enumerate((330, 700, 960))))
    put(im, 'לְהִתְרָאוֹת!', 640, 110, 84, ez(a, .1, .7)); return im
SHOTS = [(0, s_title), (AT['01'] - .3, s_hello), (cue('01', 7.8), s_question), (cue('01', 13.8), s_time), (AT['02'] - .4, s_small), (cue('02', 9.5), s_compare), (cue('02', 13.4), s_grow), (AT['03'] - .4, s_sea), (cue('03', 10.1), s_cross), (cue('03', 15.9), s_asia), (AT['04'] - .4, s_south), (cue('04', 8.9), s_llama), (cue('04', 11.6), s_family), (AT['05'] - .4, s_humps), (cue('05', 9.9), s_fat), (AT['06'] - .4, s_call), (AT['08'] - .4, s_friends), (cue('08', 4.9), s_recap), (cue('08', 10.6), s_bye)]
def frame(t, shots=SHOTS, end=END):
    i = max(k for k, (s, _) in enumerate(shots) if s <= t); s, fn = shots[i]; im = fn(t)
    if i and t - s < .5: im = Image.blend(shots[i - 1][1](t), im, ez(t, s, s + .5))
    k = min(ez(t, 0, .6), 1 - ez(t, end - 1.2, end - .1)); return im if k >= 1 else Image.blend(Image.new('RGB', (W, H), '#fff8ea'), im, k)
def raw(n): return frame(n / FPS).tobytes()
def main(frame, raw, end, name):
    """Shared by all films: a contact sheet of some moments, or the whole film into out/<name>-film.webm."""
    os.nice(10)
    if sys.argv[1] == 'sheet':
        ts = [float(x) for x in sys.argv[2].split(',')]; os.path.exists('map/land50.json') and world()
        with Pool(12) as p: fr = p.map(frame, ts)
        c = 4; sh = Image.new('RGB', (c * 480, -(-len(ts) // c) * 270))
        for i, f in enumerate(fr): sh.paste(f.resize((476, 267)), (i % c * 480, i // c * 270))
        sh.save(f'out/{name}-sheet.png')
    else:
        name == 'camel' and world(); [scene(n) for n in SCENES]; N = int(float(sys.argv[2]) * FPS) if len(sys.argv) > 2 else int(end * FPS)
        pool = Pool(24)  # started before the encoder, so workers do not hold its input open
        enc = subprocess.Popen(['gst-launch-1.0', '-q', 'webmmux', 'name=m', '!', 'filesink', f'location=out/{name}-film.webm', 'fdsrc', 'fd=0', '!', 'rawvideoparse', f'width={W}', f'height={H}', 'format=rgb', f'framerate={FPS}/1', '!', 'queue', '!', 'videoconvert', '!', 'vp9enc', 'deadline=1', 'cpu-used=5', 'threads=8', 'keyframe-max-dist=96', 'end-usage=cq', 'cq-level=30', 'target-bitrate=3000000', '!', 'queue', '!', 'm.', 'filesrc', 'location=out/' + ('sound.wav' if name == 'camel' else f'{name}-sound.wav'), '!', 'wavparse', '!', 'audioconvert', '!', 'audioresample', '!', 'opusenc', 'bitrate=96000', '!', 'queue', '!', 'm.'], stdin=subprocess.PIPE)
        try:
            for b in pool.imap(raw, range(N), chunksize=6): enc.stdin.write(b)
            enc.stdin.close(); code = enc.wait(60)
        except BrokenPipeError: code = 1
        finally: pool.terminate()
        sys.exit(code)
if __name__ == '__main__': main(frame, raw, END, 'camel')
