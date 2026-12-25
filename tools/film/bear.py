"""The bear film and the bear page's pictures. usage: bear.py sheet t1,t2,.. | render [seconds] | art"""
from penguin import *
import film
from bear_timeline import AT, END, D, at, SONG
#        fur, shade, belly, snout
FUR = dict(brown=('#8d5c36', '#6d4527', '#a9774a', '#d3a877'), cub=('#a06c42', '#7d5130', '#b98656', '#e0ba8b'), polar=('#f4f1e6', '#d8d3c2', '#ffffff', '#fffdf6'), sun=('#2f2d33', '#1f1d22', '#3a373f', '#dca45c'), panda=('#ffffff', '#2a2930', '#f3f2ee', '#ffffff'))
bulge = lambda f: 1 + .42 * f

# ---- bears
def snoutface(t, x, y, r, kind, asleep=0., mouth=0., look=0.):
    """A bear's face from the front: head of radius r at x,y."""
    c, d, l, n = FUR[kind]; e = '#2a2930' if kind == 'panda' else d if kind != 'polar' else c; h = look * r * .16; er = .3 if kind == 'sun' else .38
    ears = ''.join(f'<circle cx="{x+s*r*.74:.1f}" cy="{y-r*.74:.1f}" r="{r*er:.1f}" fill="{e if kind=="panda" else c}"/><circle cx="{x+s*r*.74:.1f}" cy="{y-r*.72:.1f}" r="{r*er*.55:.1f}" fill="{"#45434d" if kind=="panda" else d}"/>' for s in (-1, 1))
    patch = ''.join(f'<ellipse cx="{x+h+s*r*.4:.1f}" cy="{y-r*.08:.1f}" rx="{r*.22:.1f}" ry="{r*.3:.1f}" fill="#2a2930" transform="rotate({s*28} {x+h+s*r*.4:.1f} {y-r*.08:.1f})"/>' for s in (-1, 1)) if kind == 'panda' else ''
    ey = [f'<path d="M{x+h+s*r*.38-r*.13:.1f} {y-r*.08:.1f}q{r*.13:.1f} {r*.12:.1f} {r*.26:.1f} 0" stroke="{"#fff" if kind=="panda" else K}" stroke-width="{r*.07:.1f}" fill="none" stroke-linecap="round"/>' if asleep else eyes(x + h + s * r * .38, y - r * .1, r * .1, t) for s in (-1, 1)]
    o = r * .3 * mouth; m = f'<path d="M{x+h-r*.2:.1f} {y+r*.5:.1f}Q{x+h:.1f} {y+r*.5+o*2.2:.1f} {x+h+r*.2:.1f} {y+r*.5:.1f}Z" fill="#8c3344"/>' if mouth > .05 else ''
    return f'{ears}<ellipse cx="{x}" cy="{y}" rx="{r*1.06:.1f}" ry="{r*.95:.1f}" fill="{c}"/>{patch}<ellipse cx="{x+h:.1f}" cy="{y+r*.36:.1f}" rx="{r*.42:.1f}" ry="{r*.34:.1f}" fill="{n}"/>{m}<path d="M{x+h-r*.17:.1f} {y+r*.16:.1f}Q{x+h:.1f} {y+r*.06:.1f} {x+h+r*.17:.1f} {y+r*.16:.1f}Q{x+h:.1f} {y+r*.42:.1f} {x+h-r*.17:.1f} {y+r*.16:.1f}Z" fill="{K}"/><path d="M{x+h:.1f} {y+r*.3:.1f}v{r*.14:.1f}M{x+h-r*.18:.1f} {y+r*.46:.1f}q{r*.09:.1f} {r*.08:.1f} {r*.18:.1f} -{r*.02:.1f}q{r*.09:.1f} {r*.1:.1f} {r*.18:.1f} {r*.02:.1f}" stroke="{K}" stroke-width="{r*.05:.1f}" fill="none" stroke-linecap="round"/>{"".join(ey)}'
def sit(t, kind='brown', fat=0., wave_=0., hold='', mouth=0., look=0., asleep=0):
    """Sitting, from the front, about 310 tall, feet on y=0. wave_ lifts the right arm."""
    c, d, l, n = FUR[kind]; k = bulge(fat); limb = d if kind == 'panda' else c; pad = '#45434d' if kind == 'panda' else l if kind != 'sun' else '#55515c'
    foot = ''.join(f'<g transform="rotate({s*14} {s*78*k:.1f} -30)"><ellipse cx="{s*78*k:.1f}" cy="-32" rx="34" ry="40" fill="{limb}"/><ellipse cx="{s*78*k:.1f}" cy="-26" rx="19" ry="21" fill="{pad}"/>' + ''.join(f'<circle cx="{s*78*k+q:.1f}" cy="{-54+abs(q)*.25:.1f}" r="6.5" fill="{pad}"/>' for q in (-17, 0, 17)) + '</g>' for s in (-1, 1))
    a = 118 * wave_ + (12 * sin(t * 8) if wave_ > .5 else 0); arm = lambda s, r: g(f'<path d="M0 0C16 24 18 66 6 96" stroke="{limb}" stroke-width="46" fill="none" stroke-linecap="round"/><path d="M-6 102v8M6 104v8M18 100v8" stroke="{d if kind!="panda" else "#55515c"}" stroke-width="4" stroke-linecap="round"/>', s * 66 * k, -172, 1, s, rot=r)
    yoke = f'<path d="M-86 -150C-70 -196 70 -196 86 -150C60 -132 -60 -132 -86 -150Z" fill="{d}"/>' if kind == 'panda' else f'<path d="M-46 -166Q0 -112 46 -166Q30 -128 0 -124Q-30 -128 -46 -166Z" fill="#f2b04e"/>' if kind == 'sun' else ''
    return f'<ellipse cx="0" cy="-96" rx="{94*k:.1f}" ry="98" fill="{c}"/><ellipse cx="0" cy="-86" rx="{62*k:.1f}" ry="74" fill="{l}"/>{yoke}{foot}{arm(-1, 0)}{snoutface(t, 0, -232, 72, kind, asleep, mouth, look)}{hold}{arm(1, -a)}'
def walkb(t, kind='brown', step=0., fat=0., head=0., mouth=0., mv=1., spin=0.):
    """On four legs, facing right, about 340 long and 215 tall, feet on y=0. step counts strides, head 1 is down to the ground, -1 up."""
    c, d, l, n = FUR[kind]; k = bulge(fat); long_ = 26 if kind == 'polar' else 0; b = 5 * sin(step * 4 * pi) * mv
    X = [-138, -104, -34, 40, 92, 124 + long_]; Y = [-116, -122, -120 + 6 * fat, -132 + 5 * fat, -138, -138]; R = [30, 54 * k, 62 * k, 60 * (1 + .25 * fat), 46, 36]
    s, top, low, cap = spine(X, [y + b for y in Y], R); hx, hy = 164 + long_ - 10 * max(0, head), -146 + b + 92 * max(0, head) + 34 * min(0, head)
    def leg_(x, ph, col):
        a = 24 * sin(step * 2 * pi + ph) * mv; lift = max(0, cos(step * 2 * pi + ph)) * 14 * mv; fx = x + sin(math.radians(a)) * 92; return f'<path d="M{x} {-92+b:.1f}Q{x+4} -46 {fx:.1f} {-22-lift:.1f}" stroke="{col}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M{fx-20:.1f} {-lift:.1f}C{fx-24:.1f} {-26-lift:.1f} {fx+18:.1f} {-28-lift:.1f} {fx+30:.1f} {-lift:.1f}Z" fill="{col}"/><path d="M{fx+10:.1f} {-lift-1:.1f}v-6M{fx+20:.1f} {-lift-1:.1f}v-5" stroke="{K}" stroke-opacity=".5" stroke-width="3" stroke-linecap="round"/>'
    o = 20 * mouth; ear = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/><circle cx="{x}" cy="{y+1}" r="{r*.55}" fill="{d}"/>'
    hd = f'<path d="M34 6L78 {10+o*.4:.1f}L66 {20+o:.1f}L30 24Z" fill="#8c3344"/><path d="M24 14L70 {20+o:.1f}Q66 {32+o:.1f} 48 {32+o*.8:.1f}L18 30Z" fill="{n}"/>' * (mouth > .05) + f'{ear(-20, -40, 16)}<ellipse rx="48" ry="42" fill="{c}"/><path d="M16 -20C48 -22 84 -14 88 4C88 20 60 {24-6*(mouth>.05):.0f} 22 26Z" fill="{n}"/><path d="M74 -10Q92 -12 92 0Q86 10 76 4Z" fill="{K}"/>{ear(6, -44, 17)}{eyes(22, -14, 5.5, t)}' + (f'<path d="M50 14q14 6 26 0" stroke="{K}" stroke-width="3.5" fill="none" stroke-linecap="round" opacity=".7"/>' if mouth <= .05 else '')
    return f'<circle cx="-153" cy="{-126+b:.1f}" r="17" fill="{d}"/>{leg_(-74, pi, d)}{leg_(84, 0, d)}<path d="M{96:.0f} {-168+b:.1f}L{hx-6:.1f} {hy-34:.1f}L{hx+8:.1f} {hy+34:.1f}L100 {-94+b:.1f}Z" fill="{c}" stroke="{c}" stroke-width="16" stroke-linejoin="round"/><path d="{poly(top+cap+low[::-1])}" fill="{c}"/><path d="{bellyshape(s, low, .15, .8, .45)}" fill="{l}" opacity=".75"/>{leg_(-104, 0, c)}{leg_(54, pi, c)}{g(hd, hx, hy, 1, rot=26*max(0,head)+14*min(0,head))}'
def curl(t, cubs=0., milk=0.):
    """Asleep in the den, about 380 wide, on y=0. cubs 0..2 grow out of nothing beside her belly."""
    c, d, l, n = FUR['brown']; b = 1 + .025 * sin(t * 1.5); o = f'<g transform="scale(1 {b:.4f})"><path d="M-190 -20C-206 -120 -110 -176 -10 -172C100 -168 178 -112 176 -40C174 0 120 0 60 0H-130C-170 0 -186 -4 -190 -20Z" fill="{c}"/><path d="M-96 -20C-90 -84 -20 -104 60 -84C96 -74 104 -20 70 -8H-80C-92 -8 -98 -12 -96 -20Z" fill="{l}"/></g>'
    o += f'<path d="M-150 -14C-120 -40 -60 -36 -40 -14C-60 4 -140 4 -150 -14Z" fill="{d}"/>' + g(snoutface(t, 0, 0, 58, 'brown', 1), 128, -58, 1, rot=14) + f'<path d="M66 -10C90 -30 150 -30 176 -8C160 6 80 6 66 -10Z" fill="{c}"/><path d="M160 -14v8M150 -16v9" stroke="{d}" stroke-width="4" stroke-linecap="round"/>'
    for i, x in ((0, -58), (1, 24)):
        s = cl(cubs - i)
        if s > .02: o += g(f'<ellipse cx="-14" cy="-17" rx="32" ry="18" fill="{FUR["cub"][0]}"/><path d="M-30 -2q8 -6 14 0M-4 -2q8 -6 14 0" stroke="{FUR["cub"][1]}" stroke-width="7" stroke-linecap="round"/>' + snoutface(t, 20, -24, 17, 'cub', 1), x, -8 + 2 * sin(t * 2.4 + i), 1.05 * s)
    return o
def zzz(t, x, y): return ''.join(f'<path d="M-12 -12H12L-12 12H12" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="{1-u:.2f}" transform="translate({x+60*u+14*sin(u*6):.1f} {y-130*u:.1f}) scale({.5+.9*u:.2f})"/>' for u in ((t * .3 + i / 3) % 1 for i in range(3)))
def ringed(t, kind='red', step=0., mv=0.):
    """A red panda or a raccoon, facing right, about 330 long with the tail, 140 tall."""
    c, d, leg_, l = ('#c8552b', '#8c3517', '#3a211b', '#fff3df') if kind == 'red' else ('#8d939c', '#5b616a', '#4a4f57', '#eef0f2'); r2 = '#eaa066' if kind == 'red' else '#33373d'; b = 3 * sin(step * 4 * pi) * mv; w = 8 * sin(t * 2)
    tail = f'M-78 -70C-130 -60 -176 {-90+w:.0f} -206 {-138+w:.0f}'; L = lambda x, ph: f'<path d="M{x} -48L{x+12*sin(step*2*pi+ph)*mv:.1f} -9" stroke="{leg_}" stroke-width="25" stroke-linecap="round"/>'
    face = f'<path d="M-40 -22L-50 -60Q-26 -60 -10 -40ZM40 -22L50 -60Q26 -60 10 -40Z" fill="{l}"/><path d="M-34 -28L-41 -50Q-26 -50 -16 -38ZM34 -28L41 -50Q26 -50 16 -38Z" fill="{leg_}"/><ellipse rx="48" ry="42" fill="{c}"/>' + (f'<path d="M-44 6C-40 -14 -22 -16 -14 0C-10 20 -26 34 -38 26ZM44 6C40 -14 22 -16 14 0C10 20 26 34 38 26Z" fill="{l}"/><path d="M-22 -2C-30 10 -32 20 -34 30M22 -2C30 10 32 20 34 30" stroke="{d}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M-30 -24q8 -8 14 -2M30 -24q-8 -8 -14 -2" stroke="{l}" stroke-width="7" stroke-linecap="round" fill="none"/>' if kind == 'red' else f'<path d="M-46 -4C-34 -24 34 -24 46 -4C36 14 14 12 0 4C-14 12 -36 14 -46 -4Z" fill="#2b2f35"/><path d="M-34 -20Q0 -36 34 -20" stroke="{l}" stroke-width="7" fill="none" stroke-linecap="round"/>') + f'<ellipse cy="18" rx="21" ry="17" fill="{l}"/><path d="M-9 8Q0 3 9 8Q0 20 -9 8Z" fill="{K}"/><path d="M-8 24q4 4 8 0q4 4 8 0" stroke="{K}" stroke-width="3" fill="none" stroke-linecap="round"/>{eyes(-18, -4, 5.5, t)}{eyes(18, -4, 5.5, t)}'
    return f'<path d="{tail}" stroke="{c}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="{tail}" stroke="{r2}" stroke-width="44" fill="none" stroke-dasharray="15 21"/>{L(-52, pi)}{L(50, 0)}<path d="M-88 -66C-92 -112 -30 -120 20 -114C70 -112 84 -84 74 -56C60 -34 -70 -32 -88 -66Z" fill="{c}" transform="translate(0 {b:.1f})"/>{L(-68, 0)}{L(34, pi)}{g(face, 78, -112 + b)}'
def salmon(t, s=1., flip=1, rot=0., x=0., y=0.): return g(fish(t, '#e0654f', '#93403f'), x, y, s, flip, rot=rot)

# ---- the wheel of the year: winter, spring, summer, autumn
SEA4 = (('#bfe0f2', '#2f6f9f'), ('#c9ecb4', '#e0566b'), ('#ffe08a', '#f39a2d'), ('#f2b07a', '#b5532c'))
def icon(i, s=1.):
    c = SEA4[i][1]
    if i == 0: b = ''.join(f'<path d="M0 0V-34M0 -22L-9 -31M0 -22L9 -31" stroke="{c}" stroke-width="6" stroke-linecap="round" fill="none" transform="rotate({k*60})"/>' for k in range(6))
    elif i == 1: b = ''.join(f'<ellipse cy="-20" rx="11" ry="15" fill="{c}" transform="rotate({k*72})"/>' for k in range(5)) + '<circle r="10" fill="#ffd93b"/>'
    elif i == 2: b = f'<circle r="18" fill="{c}"/>' + ''.join(f'<path d="M0 -25V-35" stroke="{c}" stroke-width="6" stroke-linecap="round" transform="rotate({k*45})"/>' for k in range(8))
    else: b = f'<path d="M0 34C-34 10 -28 -26 0 -36C28 -26 34 10 0 34Z" fill="{c}"/><path d="M0 40V-22M0 6L-14 -6M0 6L14 -6" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return g(b, 0, 0, s)
def wheel(p, r=62):
    """p is the season at the top, 0 winter .. 3 autumn; it may run on past 4."""
    o = f'<circle r="{r*1.09:.1f}" fill="#fff"/>'
    for i, (a, _) in enumerate(SEA4):
        m = math.radians((i - p) * 90 - 90); u, v = m - pi / 4, m + pi / 4; big = max(0, 1 - 2 * abs((i - p + 2) % 4 - 2)); o += f'<path d="M0 0L{r*cos(u):.1f} {r*sin(u):.1f}A{r} {r} 0 0 1 {r*cos(v):.1f} {r*sin(v):.1f}Z" fill="{a}" stroke="#fff" stroke-width="{r*.05:.1f}"/>' + g(icon(i), .6 * r * cos(m), .6 * r * sin(m), r / 125 * (1 + .3 * big))
    return o + f'<circle r="{r*.13:.1f}" fill="#8d5c36"/><path d="M{-r*.16:.1f} {-r*1.3:.1f}H{r*.16:.1f}L0 {-r*.98:.1f}Z" fill="#d2452f"/>'
def corner(p): return g(wheel(p), 1185, 108)

# ---- backgrounds
F0 = film.SCENES['forest']
def recolour(s, **k):
    for a, b in k.items(): s = s.replace('#' + a[1:], b)
    return s
flower = lambda x, y, c: f'<path d="M{x} {y}v-26" stroke="#4f8f3d" stroke-width="5"/>' + ''.join(f'<circle cx="{x+9*cos(k*1.257):.1f}" cy="{y-32+9*sin(k*1.257):.1f}" r="7" fill="{c}"/>' for k in range(5)) + f'<circle cx="{x}" cy="{y-32}" r="6" fill="#ffd93b"/>'
bush = lambda x, y, s: g('<circle cx="-46" cy="-34" r="44" fill="#3f8f4b"/><circle cx="46" cy="-34" r="44" fill="#3f8f4b"/><circle cy="-56" r="56" fill="#4a9b55"/>' + ''.join(f'<circle cx="{a}" cy="{b}" r="9" fill="{c}"/>' for a, b, c in ((-56, -40, '#c0344f'), (-30, -70, '#5a3d8f'), (-8, -38, '#c0344f'), (16, -84, '#5a3d8f'), (34, -50, '#c0344f'), (60, -34, '#5a3d8f'), (-20, -100, '#c0344f'))), x, y, s)
mound = '<path d="M-60 900C-40 560 120 430 330 440C560 450 640 640 660 900Z" fill="{0}"/><path d="M170 900C160 700 230 610 330 612C430 612 500 700 490 900Z" fill="#33241a"/>'
SNOWY = recolour(F0, _a9e0ea='#b9d3e6', _eaf7dd='#eef5fa', _7dbb77='#dfeaf2', _8cc785='#cfdfea', _3f8f4b='#f3f8fb', _8cc152='#f2f8fc', _74ad3f='#ffffff', _2f7a3e='#dbe8f0', _57a85c='#cddde8', _6cbb68='#e6eff5')
FALL = recolour(F0, _a9e0ea='#bcd9e6', _eaf7dd='#fbeed6', _7dbb77='#e8a04c', _8cc785='#d9793a', _3f8f4b='#c9552f', _8cc152='#cfae5a', _74ad3f='#b9913f')
film.SCENES.update({
 'spring': F0 + ''.join(flower(x, y, c) for x, y, c in ((180, 800, '#e0566b'), (330, 850, '#ffffff'), (520, 800, '#b57edc'), (700, 860, '#e0566b'), (890, 810, '#ffffff'), (1060, 850, '#b57edc'), (1250, 830, '#e0566b'), (1430, 860, '#ffffff'))),
 'summer': recolour(F0, _a9e0ea='#7cc7ea') + SUN + bush(1130, 780, 1.5) + bush(1350, 820, 1.2) + bush(130, 800, 1.1),
 'autumn': FALL, 'winter': SNOWY,
 'springden': F0 + mound.format('#6fa24a') + flower(560, 840, '#e0566b') + flower(610, 870, '#ffffff'),
 'winterden': SNOWY + mound.format('#ffffff'),
 'den': grad('#7a5a3e', '#4a3424') + '<path d="M0 0H1600V150C1500 176 1380 130 1240 160S960 190 800 150S420 190 260 150S60 176 0 150Z" fill="#fff"/><path d="M1130 120C1180 260 1130 330 1040 420L1220 460C1330 360 1370 240 1330 110Z" fill="#a9cfe6"/><ellipse cx="800" cy="620" rx="560" ry="250" fill="#2d2018"/><path d="M1040 400L1230 440L1190 560L980 500Z" fill="#2d2018"/><path d="M300 700C460 770 1140 770 1300 700C1240 830 1010 870 800 870S360 830 300 700Z" fill="#5a412c"/>' + ''.join(f'<path d="M{x} {y}q14 -12 30 -2" stroke="#c9a75f" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((430, 770), (520, 800), (650, 790), (900, 810), (1040, 780), (1150, 760))) + '<circle cx="180" cy="330" r="26" fill="#8f7054"/><circle cx="260" cy="520" r="17" fill="#8f7054"/><circle cx="1450" cy="600" r="30" fill="#8f7054"/><circle cx="560" cy="250" r="19" fill="#8f7054"/>',
 'falls': FALL.split('<path d="M0 740C300 700')[0] + '<path d="M0 470H1600V900H0Z" fill="#7a8794"/><path d="M0 470H1600V500H0Z" fill="#94a1ad"/><path d="M160 470H1440V760H160Z" fill="#8fd0ea"/>' + ''.join(f'<path d="M{x} 474V{700+i*37%50}" stroke="#fff" stroke-width="{10+i%3*6}" opacity=".55" stroke-linecap="round"/>' for i, x in enumerate(range(190, 1430, 62))) + '<path d="M0 730C200 700 420 740 700 722S1300 706 1600 730V900H0Z" fill="#4a9dc2"/><path d="M0 700C70 620 170 640 200 760H0ZM1600 700C1530 610 1410 640 1390 770H1600Z" fill="#69757f"/>',
 'jungle': grad('#4f9a63', '#a5d487') + ''.join(f'<path d="M{x} 900C{x+16} 600 {x-14} 300 {x+6} 0H{x+w}C{x+w-14} 300 {x+w+12} 600 {x+w+10} 900Z" fill="{c}"/>' for x, w, c in ((120, 90, '#6e5a3c'), (420, 60, '#5f7f4a'), (1080, 70, '#5f7f4a'), (1390, 100, '#6e5a3c'))) + ''.join(g('<path d="M0 0C40 -70 130 -80 200 -30C130 -20 60 10 0 0Z" fill="{}"/>'.format(c), x, y, s, f, rot=r) for x, y, s, f, r, c in ((0, 180, 1.6, 1, 10, '#2f7a3e'), (1600, 160, 1.7, -1, -12, '#2f7a3e'), (240, 60, 1.3, 1, 40, '#3f8f4b'), (1330, 40, 1.4, -1, -36, '#3f8f4b'), (0, 420, 1.3, 1, -6, '#3f8f4b'), (1600, 430, 1.2, -1, 4, '#3f8f4b'))) + '<path d="M0 780C300 740 800 800 1100 770S1500 760 1600 780V900H0Z" fill="#3f8f4b"/>' + fern(180, 850, 1.4) + fern(1440, 860, 1.5) + fern(640, 880, .9),
 'bamboo': grad('#d5efc4', '#f3f8dc') + ''.join(f'<path d="M{x} 900V0" stroke="{c}" stroke-width="{w}"/>' + ''.join(f'<path d="M{x-w/2-4} {y}H{x+w/2+4}" stroke="#5c8f3a" stroke-width="7" stroke-linecap="round"/>' for y in range(60 + x % 70, 900, 150)) + ''.join(f'<path d="M{x} {y}q{s*50} -34 {s*104} -8q-46 24 {-s*104} 8Z" fill="#6fae4a"/>' for y, s in ((120 + x % 90, 1), (330 + x % 60, -1), (560 + x % 80, 1))) for x, w, c in ((70, 34, '#8cc152'), (190, 26, '#a5cf6e'), (320, 36, '#7db046'), (460, 22, '#b5d98a'), (1120, 24, '#b5d98a'), (1240, 36, '#7db046'), (1380, 28, '#a5cf6e'), (1510, 36, '#8cc152'))) + '<path d="M0 760C300 730 800 780 1100 750S1500 740 1600 760V900H0Z" fill="#9cc95f"/>',
})

# ---- shots
def T_(im, s, x, y, size, o=1., fill='#6d4527'): put(im, s, x, y, size, o, fill, '#ffffff')
def butterfly(t, x, y, s=1., c='#b57edc'): k = abs(sin(t * 9)) * .8 + .2; return g(f'<path d="M0 0C{-34*k:.1f} -40 {-60*k:.1f} -16 {-40*k:.1f} 4C{-54*k:.1f} 26 {-22*k:.1f} 34 0 6C{22*k:.1f} 34 {54*k:.1f} 26 {40*k:.1f} 4C{60*k:.1f} -16 {34*k:.1f} -40 0 0Z" fill="{c}"/><path d="M0 -10V18M0 -10L-8 -24M0 -10L8 -24" stroke="{K}" stroke-width="4" stroke-linecap="round"/>', x, y, s)
def b_title(t):
    im = over(view('spring', .5, 1, 1 + .01 * t), g(wheel(t * .55, 190), 905, 380) + shadow(905, 668, 130) + g(sit(t, wave_=1), 905, 670, 1.02)); T_(im, 'שָׁנָה שְׁלֵמָה', 385, 190, 84, ez(t, .3, 1)); T_(im, 'עִם הַדֹּב', 385, 310, 84, ez(t, .7, 1.4)); return im
def b_meet(t):
    a = t - at(101, 0); x = mix(-260, 600, ez(a, 0, 3.0)); st = a > 3.1
    return over(view('spring', .3 + .1 * ez(a, 0, 4), 1), shadow(x, 648, 190) + (g(sit(t, wave_=ez(a, 3.1, 3.6), mouth=.6 * abs(sin(t * 5))), x, 650, 1.3 * (1 + .12 * (pop(a, 3.05) - 1))) if st else g(walkb(t, step=x / 190), x, 650, 1.3)))
def b_year(t):
    a = t - at(101, 2); return over(view('time', .5, .5), g(wheel(ez(a, .6, 5.6) * 4, 300), 640, 380) + '<circle cx="640" cy="380" r="142" fill="#fff8ea"/>' + g(sit(t, wave_=ez(a, 4.4, 4.9)), 640, 500, .78))
def b_snow(t):
    a = t - at(102, 0); x = mix(-200, 760, cl(a / (at(102, 3) - at(102, 0)))); return over(view('winter', .2 + .3 * ez(a, 0, 7), 1), shadow(x, 640, 190, .14) + g(walkb(t, step=x / 190, fat=.9, head=.25 + .2 * sin(a)), x, 642, 1.25) + snow(t, 90, 70, 1.2) + corner(ez(a, -.4, .5) - 1))
def moonsun(t, x=1010, y=150): u = t * .55; return ''.join(f'<g opacity="{cl(1.2-abs(((u+k)%2)-1)*1.6):.2f}">' + (f'<circle cx="{x-90+90*((u+k)%2):.0f}" cy="{y-30*sin(((u+k)%2)*pi/2):.0f}" r="30" fill="#ffc93f"/>' if k == 0 else f'<path d="M{x-90+90*((u+k)%2):.0f} {y-60:.0f}a34 34 0 1 0 26 54a28 28 0 1 1 -26 -54Z" fill="#fff3c4"/>') + '</g>' for k in (0, 1))
def b_den(t):
    a = t - at(102, 3); return over(view('den', .5, .85, 1 + .02 * a), g(curl(t), 640, 610, 1.3) + zzz(t, 850, 480) + (moonsun(t - at(102, 5)) if t > at(102, 5) - .3 else '') + corner(0))
def b_born(t):
    a = t - at(103, 0); n = 2 * ez(t, at(103, 1) + .1, at(103, 1) + 1.1); return over(view('den', .5, .9, 1.15 + .03 * cl(a, 0, 8)), g(curl(t, n), 640, 640, 1.65) + (''.join(g(heart(), x, y - 12 * sin(t * 2 + x), .7 * pop(t, at(103, 1) + .6 + i * .15) + .001) for i, (x, y) in enumerate(((420, 260), (560, 210), (700, 250))))) + corner(0))
def b_tiny(t):
    a = t - at(103, 2); z = ez(a, 0, 1.4); c = lambda x, i: g(f'<ellipse cx="-14" cy="-17" rx="32" ry="18" fill="{FUR["cub"][0]}"/>' + snoutface(t, 20, -24, 17, 'cub', 1), x, 560 + 5 * sin(t * 2.2 + i), 5.2); return over(view('den', .5, 1, 1.5), c(330, 0) + c(800, 1) + corner(0))
def b_milk(t):
    a = t - at(103, 3); return over(view('den', .5, .9, 1.2), g(curl(t, 2), 640, 640, 1.8) + ''.join(g(heart(), 380 + i * 130, 270 - 46 * ((a * .5 + i * .27) % 1), .6, o=1 - ((a * .5 + i * .27) % 1)) for i in range(4)) + corner(0))
def b_out(t):
    a = t - at(104, 0); p = ez(a, .9, 1.6); q = ez(a, 2.4, 4.2); im = view('springden', 0, 1); c1 = g(sit(t, 'cub', look=sin(t * 2)), mix(300, 640, q), mix(690, 655, q), .5 * p + .001); mom = g(walkb(t, step=q * 1.5, mv=q < 1), mix(230, 420, q), 660, 1.05) if q > 0 else ''
    return over(im, mom + (shadow(640, 655, 60) if q >= 1 else '') + c1 + (g(sit(t + 1, 'cub', look=-sin(t * 2)), mix(300, 800, ez(a, 3.0, 4.6)), 665, .46 * ez(a, 2.9, 3.3) + .001)) + corner(mix(0, 1, ez(a, -.4, .5))))
def b_see(t):
    a = t - at(104, 2); x, y = 640 + 150 * cos(a * 1.5) * (1 - ez(a, 1.8, 2.8)), 330 + 70 * sin(a * 2.4) * (1 - ez(a, 1.8, 2.8)); return over(view('spring', .4, 1, 1.35), g(sit(t, 'cub', look=(x - 640) / 160, mouth=.5 * ez(a, 2.8, 3.1)), 640, 850, 2.1) + butterfly(t if a < 2.8 else a * .4, x, mix(y, 355, ez(a, 1.8, 2.8)), 1.3) + corner(1))
def b_hungry(t):
    a = t - at(104, 3); r = ez(a, .9, 1.3); return over(view('spring', .6, 1), shadow(560, 650, 150) + g(sit(t, mouth=.8 * r * abs(sin(t * 4))), 560, 652 + 2 * sin(t * 30) * r, 1.45) + ''.join(f'<path d="M{560+s*(120+i*34)} {500-i*8}q{s*22} 26 0 54" stroke="#d2452f" stroke-width="9" fill="none" stroke-linecap="round" opacity="{r*(.5+.5*sin(t*9-i)):.2f}"/>' for s in (-1, 1) for i in range(2)) + shadow(900, 655, 60) + g(sit(t, 'cub', look=-1), 900, 656, .55) + shadow(1030, 662, 55) + g(sit(t + 1, 'cub', look=-1), 1030, 662, .5) + corner(1))
def b_eat(t):
    a = t - at(105, 0); n = .5 + .5 * sin(a * 3.4); return over(view('summer', .75, 1), shadow(560, 650, 200) + g(walkb(t, step=0, mv=0, fat=.15 + .1 * ez(a, 0, 5), head=.35 + .5 * n, mouth=n), 560, 652, 1.35) + shadow(200, 670, 70) + g(walkb(t + 1, 'cub', step=0, mv=0, head=.6 + .4 * sin(a * 4)), 200, 672, .55) + ''.join(f'<circle cx="{830+i*12+30*sin(a*3+i):.0f}" cy="{560+((a*120+i*47)%90):.0f}" r="8" fill="{("#c0344f","#5a3d8f")[i%2]}" opacity=".9"/>' for i in range(4)) + corner(mix(1, 2, ez(a, -.4, .5))))
def b_fat(t):
    f = ez(t, at(105, 2) + .6, at(105, 3) + 2.4); return over(view('summer', .45, 1), shadow(640, 652, 150 * bulge(f)) + g(sit(t, fat=1.15 * f, mouth=.7 * abs(sin(t * 6)) * (f < 1), wave_=0), 640, 652, 1.5 + .06 * sin(t * 6) * (f < 1)) + corner(2))
def b_store(t):
    a = t - at(105, 4); p = pop(t, at(105, 4) + .5); return over(view('summer', .45, 1), shadow(480, 652, 215) + g(sit(t, fat=1.15, look=.6), 480, 652, 1.5) + glow(480, 520, 190, 130, ez(a, .1, .5)) + (g('<circle cx="-150" cy="130" r="14" fill="#fff"/><circle cx="-118" cy="96" r="22" fill="#fff"/><ellipse rx="190" ry="120" fill="#fff"/>' + icon(0, 2.0), 890, 260, p) if p > .02 else '') + corner(2))
LX, LY = 640, 330   # top of the falls in the falls shots
def fall(t): return ''.join(f'<path d="M{150+i*66} {330+((t*330+i*97)%230):.0f}v34" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".7"/>' for i in range(16)) + ''.join(f'<circle cx="{(i*83)%1200+40}" cy="{560+10*sin(t*4+i):.0f}" r="{16+i%4*5}" fill="#fff" opacity=".6"/>' for i in range(16))
def jumper(t, x, t0, d=1.25, h=420, dx=60, s=1.25):
    u = (t - t0) / d; return salmon(t * 2, s, 1, mix(-75, 60, cl(u)), x + dx * u, 620 - h * sin(pi * cl(u))) if 0 < u < 1 else ''
def hunter(t, look=0., mouth=0., s=1.25): return shadow(330, 334, 170) + g(walkb(t, step=0, mv=0, fat=.7, head=look, mouth=mouth), 330, 338, s)
def b_wait(t):
    a = t - at(106, 0); return over(view('falls', .5, .6), fall(t) + hunter(t, .35 + .12 * sin(a * 1.2)) + g(sea(610, t, '#4a9dc2', .75, 8)) + corner(mix(2, 3, ez(a, -.4, .5))))
def b_why(t): return big(over(view('falls', .5, .6), fall(t) + hunter(t, .2 + .1 * sin(t * 2)) + g(sea(610, t, '#4a9dc2', .75, 8)) + corner(3)), pop(t, at(106, 3) + .3), 880, 190, 190)
def b_salmon(t):
    a = t - at(106, 4); n = int(a / .62); return over(view('falls', .55, .6), fall(t) + ''.join(jumper(t, 560 + (i * 211) % 520, at(106, 4) + i * .62, h=300 + (i * 67) % 110, dx=70) for i in range(0, 12)) + hunter(t, .3 + .2 * sin(a * 3), .5 * (sin(a * 3) > .3)) + g(sea(610, t, '#4a9dc2', .75, 8)) + corner(3))
def b_catch(t):
    a = t - at(106, 6); hop = at(106, 7) + .25; c = t > hop; jt = hop - .62; m = 1 if jt < t < hop else .0; miss = jumper(t, 640, at(106, 6) - .2, 1.2, 330)
    f = '' if c else (salmon(t * 2, 1.2, 1, mix(-80, -10, cl((t - jt) / .62)), mix(690, 590, cl((t - jt) / .62)), mix(620, 215, sin(pi / 2 * cl((t - jt) / .62)))) if t > jt else '')
    return over(view('falls', .5, .6, 1.0), fall(t) + miss + hunter(t, -.35 * ez(t, jt, hop) * (1 - ez(t, hop + .6, hop + 1.4)), m) + f + (salmon(t * 1.5, 1.0, 1, 62 + 10 * sin(t * 12) * (t < hop + 1.2), 330 + 1.25 * 232, mix(196, 222, ez(t, hop + .6, hop + 1.4))) if c else '') + g(sea(610, t, '#4a9dc2', .75, 8)) + (''.join(g(heart(), 640 + i * 90, 170 - 30 * sin(t * 2 + i), .55 * pop(t, hop + .5 + i * .15) + .001) for i in range(2)) if c else '') + corner(3))
def b_back(t):
    a = t - at(107, 0); w = ez(a, .8, 2.6); im = Image.blend(view('autumn', 0, 1), view('winterden', 0, 1), w); x = mix(1000, 330, ez(a, .2, 3.4)); return over(im, shadow(x, 655, 170, .15) + g(walkb(t, step=-x / 190, fat=1), x, 660, 1.1, -1) + snow(t, int(80 * w), 60) + corner(mix(3, 4, ez(a, 1.2, 2.6))))
def b_cycle(t):
    a = t - at(107, 1); L = at(107, 2) - at(107, 1); p = ez(a, 0, L) * 4 if t < at(107, 2) else 4 + (min(3, sum(ez(t, at(107, 2) + D['107'][2] * u, at(107, 2) + D['107'][2] * u + .3) for u in (.24, .5, .74)))); i = int(round(p)) % 4
    im = view(('winter', 'spring', 'summer', 'autumn')[i], .5, 1); return over(im, g(wheel(p, 235), 640, 345) + '<circle cx="640" cy="345" r="104" fill="#fff8ea"/>' + (g(curl(t), 640, 392, .46) if i == 0 else g(sit(t, fat=(0, 0, .6, 1.1)[i], wave_=float(i == 1)), 640, 428, .55)))
PIN = [((-150, 61), 'brown', 125), ((114, 1), 'sun', 60), ((100, 75), 'polar', -112), ((104, 31), 'panda', -75)]  # place, bear, which way its picture leans
def b_world(t):
    a = t - at(108, 0); im, tf = mapview((mp(150, 40)[0], mp(150, 52)[1], mix(1.25, 1.0, ez(a, 0, 2.4)))); b = ''
    for i, ((lo, la), k, lean) in enumerate(PIN):
        x, y = tf(*mp(lo, la)); p = pop(t, at(108, 0) + .5 + .35 * i); r = math.radians(lean)
        if p > .02: b += ring(x, y, t) + g(f'<path d="M0 0L-26 -50H26Z" fill="#fff" transform="rotate({lean})"/>' + g(f'<circle r="64" fill="#fff"/><circle r="56" fill="{("#cfe3b0","#a5d487","#bfe0f2","#d5efc4")[i]}"/>' + snoutface(t + i, 0, 2, 36, k), 96 * sin(r), -96 * cos(r)), x, y, 1.05 * p)
    return over(im, b)
def b_sunbear(t):
    a = t - at(108, 1); y = mix(520, 380, ez(a, .3, 3.6)); return over(view('jungle', .5, .6), '<path d="M590 -10C606 240 580 480 596 730H706C692 480 716 240 700 -10Z" fill="#7b5a38"/><path d="M640 60C560 20 470 30 400 70M660 180C760 130 860 140 930 190" stroke="#7b5a38" stroke-width="34" fill="none" stroke-linecap="round"/>' + g('<path d="M0 0C-60 -50 -140 -40 -170 10C-110 20 -40 30 0 0Z" fill="#2f7a3e"/>', 420, 66) + g('<path d="M0 0C-60 -50 -140 -40 -170 10C-110 20 -40 30 0 0Z" fill="#3f8f4b"/>', 910, 186, 1, -1) + g(walkb(t, 'sun', step=a * .9), 622, y, .95, rot=-86) + snowless(t))
def snowless(t): return butterfly(t, 960 + 60 * sin(t), 470 + 30 * sin(t * 2.1), .8, '#f7cf46')
def b_polar(t):
    a = t - at(108, 2); x = mix(250, 900, cl(a / 4.2)); return over(view('ice', .2 + .03 * a, 1), berg(1050, 440, .9) + shadow(x, 640, 200, .14) + g(walkb(t, 'polar', step=x / 190, head=.12), x, 642, 1.35) + shadow(x - 330, 655, 90, .14) + g(walkb(t + 1, 'polar', step=x / 105), x - 330, 656, .6) + snow(t, 60, 60))
def shoot(t): return g('<path d="M-8 60L6 -90" stroke="#7db046" stroke-width="17" stroke-linecap="round"/><path d="M4 -70q46 -34 86 -14q-36 24 -86 14ZM0 -40q-46 -30 -80 -8q34 22 80 8Z" fill="#6fae4a"/><path d="M-12 -10h20M-10 24h20" stroke="#5c8f3a" stroke-width="5"/>', 92, -128, .95, rot=34 + 5 * sin(t * 7))
def b_panda(t): return over(view('bamboo', .5, 1), shadow(640, 652, 150) + g(sit(t, 'panda', fat=.35, hold=shoot(t), mouth=.35 * abs(sin(t * 6))), 640, 654, 1.6))
def b_who(t):
    a = t - at(109, 0); hid = t < at(109, 1); x = mix(1420, 740, ez(a, .1, 1.7)); im = over(view('bamboo', .5, 1), shadow(x, 652, 170) + g(ringed(t, 'red', a * 1.6, float(a < 1.7)), x, 654, 2.0, -1) + glow(x + 330, 460, 150, 130, ez(a, 1.7, 2.1) * hid)); T_(im, 'הַפַּנְדָּה הָאֲדֻמָּה', 640, 90, 74, ez(t, at(109, 1), at(109, 1) + .4), '#8c3517'); return im
def b_red(t): return over(view('bamboo', .6, 1, 1.05), shadow(590, 652, 170) + g(ringed(t, 'red'), 590, 654, 2.1) + g('<path d="M-60 30L70 -46" stroke="#7db046" stroke-width="15" stroke-linecap="round"/><path d="M50 -34q46 -34 86 -14q-36 24 -86 14ZM30 -20q-10 -50 24 -74q16 40 -24 74Z" fill="#6fae4a"/>', 800 + 5 * sin(t * 9), 480, 1.1, rot=5 * sin(t * 7)))
def b_photo(t):
    a = t - at(109, 3); x = mix(1500, 1150, ez(a, -.2, .8)) + 260 * ez(a, 1.9, 3.0); no = pop(t, at(109, 3) + 1.0); fr = '<rect x="60" y="150" width="880" height="500" rx="18" fill="#fff"/><rect x="82" y="172" width="836" height="456" fill="#d9ecc4"/><path d="M82 540H918V628H82Z" fill="#9cc95f"/>'
    return over(view('spring', .5, .6), fr + ''.join(g(sit(t + i, k, look=.5), 190 + i * 208, 606, .82) for i, k in enumerate(('brown', 'sun', 'polar', 'panda'))) + shadow(x, 660, 130) + g(ringed(t, 'red', a * 1.4, float(a < .8 or a > 1.9)), x, 662, 1.35, -1 if a < 1.9 else 1) + (g('<circle r="52" fill="#d2452f"/><path d="M-22 -22L22 22M22 -22L-22 22" stroke="#fff" stroke-width="13" stroke-linecap="round"/>', 1060, 330, no) if no > .02 else ''))
def b_raccoon(t):
    a = t - at(109, 4); return over(view('spring', .3, 1), shadow(400, 652, 150) + g(ringed(t, 'red'), 400, 654 - 10 * abs(sin(a * 5)), 1.5) + shadow(880, 652, 150) + g(ringed(t + 1, 'raccoon'), 880, 654 - 10 * abs(sin(a * 5 + 1)), 1.5, -1) + g(heart(), 640, 330 - 14 * sin(t * 3), 1.1 * pop(t, at(109, 4) + .8) + .001))
def b_listen(t): return over(view('spring', .45, 1), shadow(420, 650, 180) + g(sit(t, look=.7), 420, 652, 1.35) + ''.join(shadow(x, 656, 70) + g(sit(t + i, 'cub', look=.6 * sin(t * 1.4 + i)), x, 656, .7) for i, x in enumerate((760, 980))))
def b_call(t):
    a = t - AT['song']; k = ez(a, -.3, .1) * (1 - ez(a, SONG - .6, SONG)); o = [max(0, sin(a * 5.2 + i * 2.2)) * k for i in (0, 1)]; b = shadow(420, 650, 180) + g(sit(t, look=.7), 420, 652, 1.35)
    for i, x in enumerate((760, 980)): b += (f'<g opacity="{o[i]:.2f}">' + rings(x, 470, t, -150, -30, '#fff', 3, 45) + '</g>' if o[i] > .03 else '') + shadow(x, 656, 70) + g(sit(t + i, 'cub', mouth=o[i], look=(-.5, .5)[i]), x, 656 - 8 * o[i], .7)
    im = over(view('spring', .45, 1), b); T_(im, 'הקלטה אמיתית של אימא דובה וגורים, פארק דנאלי, אלסקה · NPS', 640, 694, 23, k); return im
def b_bye(t):
    a = t - at(110, 1); im = over(view('spring', .45, 1), g(wheel(t * .5, 105), 1085, 190) + shadow(420, 650, 180) + g(sit(t, wave_=1, mouth=.4), 420, 652, 1.35) + ''.join(shadow(x, 656, 70) + g(sit(t + i, 'cub', wave_=1), x, 656 - 14 * abs(sin(a * 5 + i)), .7) for i, x in enumerate((760, 980))) + ''.join(g(heart(), x, 330 - 40 * ((a * .5 + k * .3) % 1), .5, o=1 - ((a * .5 + k * .3) % 1)) for k, x in enumerate((640, 800, 900)))); T_(im, 'לְהִתְרָאוֹת!', 560, 110, 84, ez(a, .1, .7)); return im
Z = .35
SHOTS = [(0, b_title), (at(101, 0) - .3, b_meet), (at(101, 2) - Z, b_year), (at(102, 0) - .4, b_snow), (at(102, 3) - Z, b_den), (at(103, 0) - .4, b_born), (at(103, 2) - Z, b_tiny), (at(103, 3) - Z, b_milk), (at(104, 0) - .4, b_out), (at(104, 2) - Z, b_see), (at(104, 3) - Z, b_hungry), (at(105, 0) - .4, b_eat), (at(105, 2) + .3, b_fat), (at(105, 4) - Z, b_store), (at(106, 0) - .4, b_wait), (at(106, 3) - Z, b_why), (at(106, 4) - .2, b_salmon), (at(106, 6) - .3, b_catch), (at(107, 0) - .4, b_back), (at(107, 1) - Z, b_cycle), (at(108, 0) - .4, b_world), (at(108, 1) - Z, b_sunbear), (at(108, 2) - Z, b_polar), (at(108, 3) - Z, b_panda), (at(109, 0) - .4, b_who), (at(109, 2) - Z, b_red), (at(109, 3) - Z, b_photo), (at(109, 4) - .3, b_raccoon), (at(110, 0) - .4, b_listen), (AT['song'] - .2, b_call), (at(110, 1) - .3, b_bye)]

# ---- pictures for the page
def card(c, body): return alone(300, 300, f'<rect width="300" height="300" fill="{c}"/><ellipse cx="150" cy="272" rx="120" ry="16" fill="#000" opacity=".1"/>{body}')
def art():
    A = HERE + '/../../assets/'; t = 1.0
    P = {'bear': doc(1200, 800, 'spring', shadow(480, 720, 230) + g(sit(t, wave_=1), 480, 722, 1.9) + shadow(850, 735, 90) + g(sit(t, 'cub', look=-.6), 850, 735, .95) + shadow(1040, 742, 80) + g(sit(t + 1, 'cub', look=-.6), 1040, 742, .85) + butterfly(1.3, 900, 330, 1.3), 200),
         'fact-bear-winter': doc(800, 600, 'den', g(curl(t), 400, 510, 1.35) + zzz(1.7, 610, 380), 135),
         'fact-bear-cubs': doc(800, 600, 'den', g(curl(t, 2), 390, 540, 1.75) + g(heart(), 180, 200, .8) + g(heart(), 270, 160, .5), 135),
         'fact-bear-salmon': doc(800, 600, 'falls', shadow(270, 318, 150) + g(walkb(t, step=0, mv=0, fat=.6, head=-.2, mouth=1), 250, 322, 1.2) + salmon(1, 1.1, -1, 30, 620, 150) + salmon(2, 1.0, 1, -60, 560, 400) + ''.join(f'<path d="M{60+i*74} {350+i*53%90}v40" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity=".7"/>' for i in range(10)), 260),
         'fact-bear-polar': alone(800, 600, f'<svg width="800" height="298" viewBox="0 0 800 298"><g transform="translate(-160 -90) scale(.66)">{SCENES["ice"].replace(chr(34)+"s"+chr(34), chr(34)+"s1"+chr(34)).replace("url(#s)", "url(#s1)")}</g>{g(walkb(t, "polar", step=.2), 400, 276, 1.05)}</svg><svg y="302" width="800" height="298" viewBox="0 0 800 298"><g transform="translate(-160 -90) scale(.66)">{SCENES["ice"]}</g>{g(stand(t, 0, .4), 330, 282, .8)}{g(stand(t, 0, .1), 480, 284, .72)}{g(chick(t), 580, 284, .7)}</svg><rect y="296" width="800" height="8" fill="#fff"/>'),
         'fact-bear-panda': doc(800, 600, 'bamboo', shadow(400, 566, 170) + g(sit(t, 'panda', fat=.35, hold=shoot(t)), 400, 568, 1.7), 260),
         'fact-bear-redpanda': doc(800, 600, 'bamboo', shadow(460, 566, 170) + g(ringed(t, 'red'), 465, 568, 2.0), 260),
         'card-camel': card('#ffe3a8', g(film.camel(t), 146, 276, .33)), 'card-bear': card('#cfe3b0', g(sit(t), 150, 278, .82)), 'card-penguin': card('#bfe0f2', g(stand(t, 0, .3), 150, 278, .84)), 'card-panda': card('#e4d5f2', g(sit(t, 'panda', fat=.2), 150, 278, .82)), 'card-whale': card('#a9d8ee', g(whale(t), 158, 170, .29) + bubbles(t, 250, 110, 3, 60, .7))}
    for n, s in P.items(): open(A + n + '.svg', 'w').write(s)
    c = 4; sh = Image.new('RGB', (c * 480, 1080), '#88aacc')
    for i, (n, s) in enumerate(P.items()):
        w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); W_ = min(470, 350 * w // h); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W_, output_height=W_ * h // w))).convert('RGBA'); sh.paste(im, (i % c * 480, i // c * 360), im)
    sh.save('out/bear-art.png')
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__': art() if sys.argv[1] == 'art' else film.main(still, raw, END, 'bear')
