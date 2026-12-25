"""The hippo film and the hippo page's pictures. usage: hippo.py sheet t1,t2,.. | render [seconds] | art"""
from bear import *
import film
from hippo_timeline import AT, END, D, at, SONG
HC, HD, HL, HP = '#94838f', '#74646f', '#d9aaa5', '#c98a90'      # skin, shade, belly and muzzle, lips
EC, ED, EL = '#8a6a4a', '#6a4f36', '#b99a74'                       # Elomeryx
GUM, IN, TOOTH = '#d9707c', '#8c3344', '#fff6da'
cap_ = 'stroke-linecap="round" stroke-linejoin="round"'

# ---- hippos
def ivory(x, y, L, w, rot=0., c=TOOTH): return f'<path d="M{-w} 0C{-w} {-L*.6:.1f} {-w*.4:.1f} {-L} {w*.3:.1f} {-L}C{w} {-L*.8:.1f} {w} {-L*.4:.1f} {w} 0Z" fill="{c}" stroke="#d8c79c" stroke-width="2.5" transform="translate({x} {y}) rotate({rot})"/>'
def hhead(t, m=0., asleep=0, fish_=''):
    """A hippo's head from the side, looking right. The jaw hinge is 0,0; m opens the mouth, 1 is as wide as it goes."""
    a, b = -50 * m, 36 * m; P = lambda x, y, r: (x * cos(math.radians(r)) - y * sin(math.radians(r)), x * sin(math.radians(r)) + y * cos(math.radians(r))); u, v = P(150, 8, a), P(136, 16, b)
    inside = f'<path d="M-14 4L{u[0]:.1f} {u[1]:.1f}Q{(u[0]+v[0])/2-46*m:.1f} {(u[1]+v[1])/2:.1f} {v[0]:.1f} {v[1]:.1f}Z" fill="{IN}"/>' if m > .03 else ''
    low = g(ivory(116, 14, 46, 9, 8) + ivory(92, 14, 22, 7, 4) + f'<path d="M0 12C40 -4 86 0 104 14Z" fill="{GUM}"/>' * (m > .1) + f'<path d="M-46 0L136 10C156 16 152 46 118 50C80 54 30 52 -6 50C-44 46 -58 26 -46 0Z" fill="{HL}"/><path d="M-46 0L30 4L20 51C-10 52 -50 44 -46 0Z" fill="{HC}"/>', 0, 0, 1, rot=b)
    e = f'<path d="M22 -52q9 8 18 0" stroke="{K}" stroke-width="4.5" fill="none" stroke-linecap="round"/>' if asleep else eyes(31, -56, 6.5, t); w = 8 * sin(t * 5) * (sin(t * .9) > .6)
    ear = f'<ellipse cx="-22" cy="-72" rx="10" ry="16" fill="{HD}" transform="rotate({-24+w:.1f} -22 -60)"/><ellipse cx="-21" cy="-71" rx="5" ry="9" fill="{HP}" transform="rotate({-24+w:.1f} -22 -60)"/>'
    up = g((ivory(112, 10, -24, 7) + ivory(84, 10, -16, 6)) * (m > .06) + ear + f'<circle cx="28" cy="-56" r="19" fill="{HC}"/><path d="M-56 22C-74 -30 -34 -74 14 -64C52 -58 70 -46 104 -50C146 -56 172 -34 168 -8C166 14 146 20 126 16L-10 14Z" fill="{HC}"/><path d="M86 -47C140 -60 172 -36 168 -8C166 14 146 20 126 16L84 14C72 -6 72 -32 86 -47Z" fill="{HL}"/><ellipse cx="146" cy="-38" rx="9" ry="6" fill="{HD}" transform="rotate(24 146 -38)"/><circle cx="112" cy="-6" r="2.6" fill="{HD}"/><circle cx="126" cy="-12" r="2.6" fill="{HD}"/><circle cx="122" cy="2" r="2.6" fill="{HD}"/>{e}', 0, 0, 1, rot=a)
    return f'{inside}{low}{fish_}{up}' + (f'<path d="M20 14Q86 24 140 14" stroke="{HD}" stroke-width="4" fill="none" stroke-linecap="round"/>' if m <= .03 else '')
def hippo(t, step=0., mv=0., m=0., nod=0., asleep=0, red=0., belly=0.):
    """The whole hippo from the side, facing right, about 440 long and 230 tall, feet on y=0."""
    b = 4 * sin(step * 4 * pi) * mv; s, top, low, cap = spine([-168, -128, -50, 40, 96, 130], [-118 + b, -126 + b, -122 + b + belly * 6, -124 + b + belly * 6, -134 + b, -138 + b], [34, 72, 90, 88, 72, 52])
    def leg_(x, ph, col):
        a = 20 * sin(step * 2 * pi + ph) * mv; lift = max(0, cos(step * 2 * pi + ph)) * 13 * mv; fx = x + sin(math.radians(a)) * 66
        return f'<path d="M{x} {-74+b:.1f}L{fx:.1f} {-20-lift:.1f}" stroke="{col}" stroke-width="50" stroke-linecap="round"/><path d="M{fx-27:.1f} {-lift:.1f}V{-20-lift:.1f}H{fx+27:.1f}V{-lift:.1f}Z" fill="{col}"/>' + ''.join(f'<path d="M{fx+q-6:.1f} {-lift:.1f}q6 -14 12 0Z" fill="#e9d6cf"/>' for q in (-14, 2, 18))
    drops = ''.join(f'<path d="M{x} {y+((t*14+i*9)%22):.1f}q-7 11 0 15q7 -4 0 -15Z" fill="#d2452f" opacity="{red*(.9-((t*14+i*9)%22)/40):.2f}"/>' for i, (x, y) in enumerate(((-120, -176), (-84, -196), (-40, -190), (0, -198), (44, -192), (-100, -140), (-56, -150), (-10, -152), (36, -146), (-130, -120)))) if red > .02 else ''
    return f'<g stroke-linejoin="round">{leg_(-84, pi, HD)}{leg_(70, 0, HD)}<path d="M-196 -126q-16 14 -10 36" stroke="{HD}" stroke-width="11" fill="none" stroke-linecap="round"/><path d="{poly(top+cap+low[::-1])}" fill="{HC}"/><path d="{bellyshape(s, low, .1, .86, .5)}" fill="{HL}" opacity=".7"/>{leg_(-118, 0, HC)}{leg_(38, pi, HC)}<path d="M118 -176C126 -150 126 -120 112 -96" stroke="{HD}" stroke-width="4" fill="none" opacity=".5" stroke-linecap="round"/>{drops}{g(hhead(t, m, asleep), 146, -138 + b, .98, rot=nod)}</g>'
def peek(t, up=0., smile=0.):
    """From the front, rising out of the water. up 0 shows ears and eyes only; the muzzle comes with 1. The water line is y=0."""
    y = mix(8, -150, up); w = 8 * sin(t * 6) * (sin(t * 1.3) > .4); o = ''.join(f'<ellipse cx="{q*66}" cy="-66" rx="15" ry="21" fill="{HD}" transform="rotate({q*(28+w):.1f} {q*66} -52)"/><ellipse cx="{q*66}" cy="-64" rx="8" ry="12" fill="{HP}" transform="rotate({q*(28+w):.1f} {q*66} -52)"/><circle cx="{q*44}" cy="-40" r="24" fill="{HC}"/>{eyes(q*46, -44, 9, t)}' for q in (-1, 1))
    f = f'<path d="M-78 -20C-80 -60 80 -60 78 -20C84 40 96 70 104 110H-104C-96 70 -84 40 -78 -20Z" fill="{HC}"/><path d="M-112 108C-122 40 -60 34 0 40C60 34 122 40 112 108C108 160 -108 160 -112 108Z" fill="{HL}"/><ellipse cx="-46" cy="66" rx="13" ry="9" fill="{HD}"/><ellipse cx="46" cy="66" rx="13" ry="9" fill="{HD}"/><path d="M-70 {112-10*smile:.0f}Q0 {124+26*smile:.0f} 70 {112-10*smile:.0f}" stroke="{HD}" stroke-width="6" fill="none" stroke-linecap="round"/>' + ivory(-52, 112, -18, 7) + ivory(52, 112, -18, 7)
    return g(f + o, 0, y)
def calf(t, step=0., mv=0., asleep=0): return g(hippo(t, step, mv, 0, 0, asleep), 0, 0, .46)
def elo(t, step=0., mv=0., nod=0.):
    """Elomeryx, facing right, about 400 long: long head, sturdy body, wide feet."""
    b = 4 * sin(step * 4 * pi) * mv; X = [-190, -140, -96, -40, 30, 84, 122, 160, 206, 254]; Y = [-108, -138, -142, -138, -138, -150, -172, -188, -176, -156]; R = [6, 34, 52, 56, 54, 46, 33, 31, 22, 14]
    for i, w in ((6, .3), (7, .6), (8, .9), (9, 1.2)): Y[i] += nod * 60 * w
    s, top, low, cap = spine(X, [y + b for y in Y], R, 5, -t * 2); at_ = lambda u: s[int(u * 44)]; e, z, h = at_(.8), s[-1], top[int(.77 * 44)]
    def leg_(x, ph, col):
        a = 22 * sin(step * 2 * pi + ph) * mv; lift = max(0, cos(step * 2 * pi + ph)) * 15 * mv; fx = x + sin(math.radians(a)) * 88
        return f'<path d="M{x} {-104+b:.1f}Q{x+6} -52 {fx:.1f} {-16-lift:.1f}" stroke="{col}" stroke-width="29" fill="none" stroke-linecap="round"/><path d="M{fx-26:.1f} {-lift:.1f}C{fx-28:.1f} {-24-lift:.1f} {fx+26:.1f} {-26-lift:.1f} {fx+38:.1f} {-lift:.1f}Z" fill="{col}"/>' + ''.join(f'<path d="M{fx+q:.1f} {-lift:.1f}q5 -12 11 0Z" fill="{K}" opacity=".55"/>' for q in (-6, 8, 22))
    return f'<g stroke-linejoin="round">{leg_(-86, pi, ED)}{leg_(66, 0, ED)}<path d="{poly(top+cap+low[::-1])}" fill="{EC}"/><path d="{bellyshape(s, low, .16, .97, .45)}" fill="{EL}" opacity=".8"/>' + ''.join(f'<path d="M{at_(u)[0]:.0f} {at_(u)[1]-34:.0f}v26" stroke="{ED}" stroke-width="7" stroke-linecap="round" opacity=".5"/>' for u in (.34, .4, .46, .52, .58)) + f'{leg_(-112, 0, EC)}{leg_(44, pi, EC)}<path d="M{h[0]-14:.1f} {h[1]+10:.1f}q-12 -30 4 -42q20 14 20 42Z" fill="{ED}" transform="rotate({-14+5*sin(t*3):.1f} {h[0]:.1f} {h[1]:.1f})"/><circle cx="{z[0]+6:.1f}" cy="{z[1]-5:.1f}" r="4.5" fill="{K}"/><path d="M{z[0]+10:.1f} {z[1]+6:.1f}q-26 10 -52 -2" stroke="{ED}" stroke-width="4" fill="none" stroke-linecap="round"/>{eyes(e[0], e[1]-9, 6.5, t)}</g>'
def sitter(h=150., c='#2f6f9f', o=1., dash=0):
    """A grown-up sitting, side view facing right; h is the height from the seat to the top of the head."""
    k = h / 150; st = f'fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="12 8"' if dash else ''
    f = lambda col: st or f'fill="{col}"'
    return g(f'<path d="M-28 0C-34 -50 -30 -98 0 -100C26 -98 28 -50 24 -26L78 -40C92 -42 96 -28 92 -18L88 0Z" {f(c)}/><path d="M6 -84L52 -56" stroke="{c if not dash else "#fff"}" stroke-width="{15 if not dash else 5}" stroke-linecap="round"/><circle cx="4" cy="-125" r="25" {f("#e8b48a")}/>' + ('' if dash else f'<path d="M-23 -126C-24 -156 32 -158 28 -130C14 -140 -6 -140 -12 -120C-18 -112 -22 -118 -23 -126Z" fill="#5b3a22"/>{eyes(15, -124, 3.4, 1)}<path d="M12 -112q7 5 12 0" stroke="{K}" stroke-width="3" fill="none" stroke-linecap="round"/>'), 0, 0, k, o=o)

# ---- backgrounds
acacia = lambda x, y, s: g('<path d="M-8 0C-4 -70 -10 -110 -40 -160M-6 -90C10 -120 30 -140 50 -164" stroke="#7a5836" stroke-width="15" fill="none" stroke-linecap="round"/><ellipse cx="-46" cy="-176" rx="96" ry="28" fill="#6f9c45"/><ellipse cx="50" cy="-186" rx="92" ry="30" fill="#7fae4d"/><ellipse cx="0" cy="-204" rx="86" ry="26" fill="#8bbb56"/>', x, y, s)
tuft = lambda x, y, c='#c9a043': f'<path d="M{x-16} {y}q2 -26 -8 -40M{x-6} {y}q0 -30 -2 -52M{x+6} {y}q0 -28 8 -48M{x+16} {y}q0 -20 14 -34" stroke="{c}" stroke-width="6" fill="none" stroke-linecap="round"/>'
SAV = grad('#8fd3ee', '#fdeec2') + SUN + cloud(330, 130, 1) + cloud(860, 90, .8) + '<path d="M0 560C300 520 700 560 1000 530S1500 540 1600 560V900H0Z" fill="#e8c66a"/>' + acacia(270, 610, 1.1) + acacia(1330, 600, 1.3) + acacia(760, 570, .55) + '<path d="M0 660C300 630 800 680 1100 650S1500 650 1600 660V900H0Z" fill="#d8b153"/>'
SWAMP = grad('#b7dcb8', '#eef3cf') + cloud(340, 130, .9) + '<path d="M0 520C200 440 420 480 640 460S1200 430 1600 500V900H0Z" fill="#8fb76a"/>' + fern(180, 640, 1.5) + fern(1400, 640, 1.6) + fern(900, 560, .9) + '<path d="M0 620C300 590 800 640 1100 610S1500 600 1600 620V900H0Z" fill="#8a6b46"/><ellipse cx="420" cy="740" rx="260" ry="26" fill="#6f5436"/><ellipse cx="1150" cy="800" rx="320" ry="32" fill="#6f5436"/><ellipse cx="1300" cy="690" rx="180" ry="18" fill="#7fb7c4"/>'
film.SCENES.update({
 'savanna': SAV + ''.join(tuft(x, y) for x, y in ((140, 740), (420, 820), (700, 760), (1010, 830), (1260, 750), (1480, 820))),
 'swamp': SWAMP + ''.join(reed(x, 660, h) for x, h in ((60, 230), (110, 180), (1500, 240), (1550, 190), (1440, 160))),
 'nile': SAV.split('<path d="M0 660')[0] + '<path d="M0 620C300 600 800 640 1100 612S1500 610 1600 622V900H0Z" fill="#4f9fb4"/>' + ''.join(reed(x, 660, h) for x, h in ((50, 210), (104, 160), (1520, 230), (1566, 180))),
 'bed': grad('#8fd6cf', '#2f7f8c') + RAYS + '<path d="M0 740C300 700 700 760 1000 730S1500 710 1600 740V900H0Z" fill="#b99a63"/><path d="M0 810C300 780 700 830 1000 800S1500 790 1600 810V900H0Z" fill="#a5864f"/>' + weed(140, 780, 260, '#3f8f5f') + weed(1440, 790, 300, '#3f8f5f') + weed(1290, 770, 180, '#58a86a') + weed(330, 770, 150, '#58a86a') + '<ellipse cx="560" cy="780" rx="44" ry="22" fill="#8d9aa0"/><ellipse cx="1110" cy="800" rx="58" ry="28" fill="#7f8c93"/>',
 'savnight': recolour(SAV.replace(SUN, '<path d="M1290 90a78 78 0 1 0 62 126a64 64 0 1 1 -62 -126Z" fill="#fff3c4"/>'), _8fd3ee='#1c2756', _fdeec2='#4a4f8a', _e8c66a='#5d6a5a', _d8b153='#4c5b49', _6f9c45='#30484a', _7fae4d='#365250', _8bbb56='#3d5b56', _7a5836='#2f2f3c') + ''.join(f'<circle cx="{(i*397)%1600}" cy="{(i*151)%430}" r="{1.5+i%3}" fill="#fff" opacity=".7"/>' for i in range(46)) + ''.join(tuft(x, y, '#7f9c5a') for x, y in ((140, 740), (420, 820), (700, 760), (1010, 830), (1260, 750), (1480, 820))),
})
sea_ = lambda y, t, o=.86: sea(y, t, '#4f9fb4', o, 7)
def H_(im, s, x, y, size, o=1., fill='#5d4450'): put(im, s, x, y, size, o, fill, '#ffffff')

# ---- shots
def h_title(t):
    im = over(view('nile', .4, 1, 1 + .01 * t), g(peek(t, ez(t, .6, 1.6), 1), 860, 470, 1.35) + sea_(560, t)); H_(im, 'הַהִיפּוֹפּוֹטָם', 370, 170, 88, ez(t, .3, 1)); H_(im, 'וּבֶן הַדּוֹד מֵהַבֹּץ', 370, 290, 66, ez(t, .8, 1.5)); return im
def h_hello(t):
    a = t - at(301, 0); return over(view('nile', .5, 1), g(peek(t, .9, 1), 640 + 14 * sin(a * 1.4), 500, 1.6) + sea_(570, t) + splash(640, 566, t, .7))
def h_paki(t):
    a = t - at(301, 1); im = over(view('bank', .45, 1), shadow(560, 624, 170) + g(creature(t, 0, 0, 0, .3 * (sin(a * 2) > .7)), 555, 626, 1.45) + (splash(700, 640, t, .9) if t > at(301, 2) else '')); H_(im, 'פָּקִיצֶטוּס', 640, 110, 80, ez(a, .5, 1), '#1d4f7a'); return im
def h_cousin(t):
    a = t - at(301, 3); x = mix(1520, 860, ez(a, .3, 2.0)); im = over(view('swamp', .4, 1), shadow(330, 640, 150) + g(creature(t), 330, 642, 1.15) + shadow(x, 648, 170) + g(elo(t, -a * .9, float(a < 2.0)), x, 650, 1.2, -1) + g(heart(), 610, 300 - 14 * sin(t * 3), 1.1 * pop(a, 2.1) + .001)); H_(im, 'אֱלוֹמֶרִיקְס', 640, 100, 88, ez(t, at(301, 4), at(301, 4) + .4), '#6a4f36'); return im
def h_clock(t): a = t - at(302, 0); return over(view('time', .5, .5, 1 + .03 * a), clockface(a))
def clockface(a):
    n = -a * 260; tick = ''.join(f'<path d="M0 -188V-164" stroke="#6b4a1e" stroke-width="{9 if i%3==0 else 5}" stroke-linecap="round" transform="rotate({i*30})"/>' for i in range(12)); return g(f'<circle r="222" fill="#ffd977"/><circle r="204" fill="#fff8ea"/>{tick}<path d="M0 18V-112" stroke="{K}" stroke-width="13" stroke-linecap="round" transform="rotate({n/6:.1f})"/><path d="M0 24V-164" stroke="#d2452f" stroke-width="7" stroke-linecap="round" transform="rotate({n:.1f})"/><circle r="13" fill="{K}"/>', 640, 360)
def h_head(t):
    a = t - at(302, 1); hx = 860; return over(view('swamp', .5, 1, 1.05), shadow(420, 650, 210) + g(elo(t, 0, 0, .15 * sin(a * 1.6)), 420, 652, 1.6) + glow(735, 392, 150, 92, ez(a, .6, 1.0)))
def h_mud(t):
    a = t - at(302, 2); x = mix(180, 900, cl(a / 6.2)); pr = ''.join(f'<g opacity=".8"><ellipse cx="{q}" cy="{668+8*(i%2)}" rx="30" ry="9" fill="#5a4329"/>' + ''.join(f'<circle cx="{q+24}" cy="{662+8*(i%2)+k}" r="5" fill="#5a4329"/>' for k in (-3, 4, 11)) + '</g>' for i, q in enumerate(range(120, int(x) - 60, 88))); return over(view('swamp', .55, 1, 1.05), pr + g(elo(t, x / 210, 1), x, 672, 1.35) + f'<path d="M0 668C200 660 420 676 640 668S1100 660 1280 668V720H0Z" fill="#7a5c3b" opacity=".85"/>')
def h_family(t):
    a = t - at(303, 0); return over(view('swamp', .4, 1), ''.join(shadow(x, y, 150 * s) + g(elo(t + i, 0, 0, .5 + .5 * sin(t * 1.1 + i * 2) if i != 1 else 0), x, y + 2, s, f) for i, (x, y, s, f) in enumerate(((300, 600, .8, 1), (960, 610, .9, -1), (520, 662, 1.15, 1)))) + shadow(860, 684, 80) + g(elo(t + 2, 0, 0), 860, 686, .5, -1))
ROAD = [[(105, 25), (80, 34), (48, 40), (20, 46), (6, 46)], [(48, 40), (38, 30), (32, 18), (36, 2)]]
def h_map(t):
    a = t - at(303, 1); im, tf = mapview((mp(52, 24)[0], mp(52, 24)[1], mix(1.9, 1.7, ez(a, 0, 5)))); b = ''
    for i, r in enumerate(ROAD):
        p = [tf(*mp(*q)) for q in r]; u = ez(a, .3, 2.6) if i == 0 else ez(t, at(303, 2) - .3, at(303, 2) + 1.6); n = u * (len(p) - 1); k = int(n)
        if u <= 0: continue
        pts = p[:k + 1] + ([(mix(p[k][0], p[k + 1][0], n - k), mix(p[k][1], p[k + 1][1], n - k))] if k < len(p) - 1 else []); b += f'<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + f'" stroke="#d2452f" stroke-width="9" stroke-dasharray="4 18" {cap_} fill="none"/>'; x, y = pts[-1]; b += shadow(x, y + 6, 50) + g(elo(t, a * 1.2, 1), x, y + 8, .36, -1 if i == 0 else 1)
    return over(im, b)
def h_who(t):
    a = t - at(303, 3); q = t > at(303, 4) - .2; im = over(view('nile', .5, 1, 1.1), g(peek(t, .06 * ez(t, at(303, 4), at(303, 4) + .6)), mix(500, 640, ez(a, 0, 3)), 590, 1.8) + ''.join(f'<ellipse cx="640" cy="600" rx="{r:.0f}" ry="{r*.13:.0f}" fill="none" stroke="#fff" stroke-width="4" opacity="{1-r/420:.2f}"/>' for r in ((a * 90 + i * 130) % 400 + 20 for i in range(3))) + sea_(598, t, .92)); return big(im, pop(t, at(303, 4) + .3), 940, 230, 190) if q else im
def h_wow(t):
    a = t - at(304, 0); im = over(view('nile', .5, 1), g(peek(t, 1.0 * pop(a, .1), 1), 640, 540, 1.5) + sea_(590, t) + (splash(420, 590, a, 1.4) + splash(860, 590, a + .3, 1.4) if a < 1.6 else '')); H_(im, 'הַהִיפּוֹפּוֹטָם!', 640, 96, 92, ez(a, .1, .5)); return im
def h_guess(t):
    a = t - at(304, 1); no = lambda k: pop(t, at(304, 2) + k); x_ = lambda x, y, p: g('<circle r="46" fill="#d2452f"/><path d="M-19 -19L19 19M19 -19L-19 19" stroke="#fff" stroke-width="12" stroke-linecap="round"/>', x, y, p) if p > .02 else ''
    return big(over(view('savanna', .5, 1), shadow(640, 660, 200) + g(hippo(t), 580, 662, .95) + shadow(180, 640, 130) + g(horse(t), 180, 642, 1.0) + shadow(1110, 640, 150) + g(elephant(t), 1110, 642, .95, -1) + x_(190, 330, no(.3)) + x_(1100, 310, no(1.1))), pop(a, .4) * (t < at(304, 2) + .2), 640, 200, 170)
def horse(t): c, d = '#a5683a', '#7d4c28'; return f'<path d="M-60 -92V-6M-34 -90V-6M46 -92V-6M70 -96V-6" stroke="{d}" stroke-width="17" stroke-linecap="round"/><path d="M-92 -130C-122 -120 -124 -80 -116 -54" stroke="#4a2c18" stroke-width="17" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-122" rx="96" ry="46" fill="{c}"/><path d="M50 -130C70 -170 92 -206 112 -222L146 -196C130 -170 110 -130 84 -104Z" fill="{c}"/><path d="M98 -214C116 -240 142 -232 154 -212L184 -176C190 -160 172 -150 158 -158L124 -176C104 -184 90 -196 98 -214Z" fill="{c}"/><path d="M52 -140C66 -186 90 -224 112 -236C104 -210 86 -170 68 -132Z" fill="#4a2c18"/><path d="M112 -228l2 -22l16 16Z" fill="{d}"/>{eyes(138, -202, 5.5, t)}<circle cx="176" cy="-168" r="3.5" fill="{K}"/>'
def elephant(t): c, d = '#9aa3ad', '#7d8791'; w = 6 * sin(t * 2); return f'<path d="M-70 -90V-14M-30 -86V-14M40 -86V-14M78 -90V-14" stroke="{d}" stroke-width="38" stroke-linecap="round"/><ellipse cx="0" cy="-140" rx="122" ry="82" fill="{c}"/><path d="M168 -168C196 -130 190 -70 {176+w:.0f} -34" stroke="{c}" stroke-width="30" fill="none" stroke-linecap="round"/><circle cx="130" cy="-186" r="58" fill="{c}"/><path d="M150 -140q26 14 44 0" stroke="#fff6da" stroke-width="11" fill="none" stroke-linecap="round"/><ellipse cx="92" cy="-184" rx="{40+w*.5:.0f}" ry="56" fill="{d}"/>{eyes(150, -198, 6, t)}'
def h_kin(t):
    a = t - at(304, 3); return over(view('deep', .4, .4), g(whale(t), 760, 270, .62, -1) + g(dolphin(t, -20 * sin(t * 1.4)), 1040, 520, .9, -1) + g(dolphin(t + 1, 16 * sin(t * 1.4)), 830, 610, .7, -1) + g(hippo(t, a * .4, .6), 290, 610, 1.05) + ''.join(g(heart(), 560 + i * 60, 420 - 60 * ((a * .45 + i * .33) % 1), .7, o=1 - ((a * .45 + i * .33) % 1)) for i in range(3)) + bubbles(t, 480, 440, 5, 260))
def h_rest(t):
    a = t - at(305, 0); return over(view('nile', .4, 1), g(hippo(t, 0, 0, 0, -6 + 3 * sin(a)), 400, 700, 1.3) + g(hippo(t + 1, asleep=1), 1070, 672, .85, -1) + sea_(545, t, .8))
def h_walk(t):
    a = t - at(305, 1); x = mix(150, 1000, cl(a / (at(305, 3) - at(305, 1)))); hop = abs(sin(a * 2.0)); return over(view('bed', .2 + .4 * ez(a, 0, 6), 1), shadow(x, 662, 170 * (1 - .4 * hop), .3) + g(hippo(t, a * .5, 1), x, 660 - 95 * hop, 1.15, rot=-5 + 10 * (cos(a * 2.0) * (1 if sin(a * 2.0) > 0 else -1) < 0)) + bubbles(t, x + 190, 420, 6, 300) + ''.join(salmon_(t + i, 300 + (i * 260 + a * 60) % 1000, 200 + 60 * i) for i in range(3)) + ''.join(f'<circle cx="{x-130-i*34:.0f}" cy="{662-6*i}" r="{12+4*i}" fill="#e2cf9f" opacity="{.5*(1-hop):.2f}"/>' for i in range(3)))
def salmon_(t, x, y, c='#f7cf46', d='#d9a521', s=.8): return g(fish(t, c, d), x, y, s)
def h_sleep(t):
    a = t - at(305, 3); up = ez(a, 2.0, 3.2) * (1 - ez(a, 4.0, 5.2)); y = mix(660, 455, up); return over(view('bed', .5, .8), '<path d="M0 0H1280V150H0Z" fill="#bfe6ee"/>' + sea(150, t, '#5fb3bd', .35, 7) + shadow(600, 664, 190 * (1 - .4 * up), .3) + g(hippo(t, 0, 0, 0, -26 * up, 1), 600, y, 1.2) + zzz(t, 900, y - 230) + (bubbles(t, 880, 260, 6, 120, 1.2) if up > .8 else ''))
def ruler(x, y0, y1, k): h = (y0 - y1) * k; return f'<rect x="{x-17}" y="{y0-h:.1f}" width="34" height="{h:.1f}" rx="6" fill="#ffd977" stroke="#6b4a1e" stroke-width="4"/>' + ''.join(f'<path d="M{x-17} {y0-(y0-y1)/12*i:.1f}h{20 if i%5==0 else 12}" stroke="#6b4a1e" stroke-width="4"/>' for i in range(1, 12) if (y0 - y1) / 12 * i < h)
def h_mouth(t):
    m = ez(t, at(306, 0) + .9, at(306, 1) + .9) * (1 - ez(t, at(307, 0) + 9, at(307, 0) + 10)); off = 1 - ez(t, at(306, 4) - .1, at(306, 4) + .3); sit_ = pop(t, at(306, 2) + .3) * off; no = pop(t, at(306, 3) + .2) * off; arm = ez(t, at(306, 4) + .3, at(306, 4) + .9)
    X, Y, S_ = 330, 430, 2.3; r = lambda x, y, a: (X + S_ * (x * cos(math.radians(a)) - y * sin(math.radians(a))), Y + S_ * (x * sin(math.radians(a)) + y * cos(math.radians(a)))); tp, lw = r(158, 14, -50), r(140, 12, 36); im = over(view('nile', .5, .6), f'<path d="M-40 760C-60 420 60 260 250 300C330 330 380 440 360 760Z" fill="{HC}"/>' + g(hhead(t, m), X, Y, S_) + sea_(664, t))
    b = ''; h = lw[1] - tp[1]
    if t > at(306, 1) - .2: k = ez(t, at(306, 1), at(306, 1) + .9); b += ruler(800, lw[1], tp[1], k)
    if sit_ > .02: b += g(sitter(h * .75), 566, lw[1] + 4, sit_)
    if no > .02: b += g('<circle r="58" fill="#d2452f"/><path d="M-24 -24L24 24M24 -24L-24 24" stroke="#fff" stroke-width="15" stroke-linecap="round"/>', 700, 215, no)
    if arm > .02: p = r(116, 14, 36); b += glow(p[0] + 34, p[1] - 44, 58, 76, arm) + f'<g opacity="{arm:.2f}" transform="translate(720 640)"><path d="M0 0C-4 -60 -4 -110 0 -150" stroke="#e8b48a" stroke-width="34" fill="none" stroke-linecap="round"/><path d="M-16 -150V-184M-5 -154V-196M7 -154V-194M17 -150V-180M20 -136L38 -156" stroke="#e8b48a" stroke-width="10" stroke-linecap="round"/><path d="M-22 6V-58H22V6Z" fill="#2f9e8f"/></g>'
    im = over(im, b)
    if t > at(306, 1) + .8: H_(im, 'יוֹתֵר מִמֶּטֶר', 1040, 260, 62, ez(t, at(306, 1) + .8, at(306, 1) + 1.2) * (1 - ez(t, at(306, 4), at(306, 4) + .4)))
    return im
def h_fish(t):
    a = t - at(307, 0); X, Y, S_ = 250, 420, 2.7; F = ''
    for i in range(6): u = ez(a, .9 + i * .25, 2.2 + i * .25); px, py = 520 + (i % 3) * 66 + 20 * sin(t * 2 + i), 330 + (i // 3) * 170 + 16 * cos(t * 2.4 + i * 2); F += g(fish(t + i, '#f39a2d', '#c9641b'), mix(1380, px, u), mix(200 + 70 * i, py, u), .8, -1)
    sp = ''.join(g('<path d="M0 -18L5 -5L18 0L5 5L0 18L-5 5L-18 0L-5 -5Z" fill="#fff"/>', x, y, .6 + .6 * abs(sin(t * 4 + i))) for i, (x, y) in enumerate(((470, 520), (540, 556), (455, 250), (520, 214)))) if a > 4 else ''
    return over(view('bed', .5, .7), f'<path d="M-140 800C-160 380 -30 220 160 280C250 320 300 440 280 800Z" fill="{HC}"/>' + g(hhead(t, .92 + .03 * sin(t * 2)), X, Y, S_) + F + sp + bubbles(t, 1040, 640, 6, 420))
def h_sun(t):
    a = t - at(308, 0); r = ez(t, at(308, 1) + .8, at(308, 1) + 1.8); sun = ''.join(f'<path d="M0 -96V-132" stroke="#ffb02e" stroke-width="12" stroke-linecap="round" transform="rotate({i*30+a*14:.1f})"/>' for i in range(12)); im = over(view('savanna', .5, 1), g(sun + '<circle r="78" fill="#ffc93f"/>', 1096, 84, 1.05 + .05 * sin(t * 4)) + shadow(590, 660, 240) + g(hippo(t, red=r), 570, 662, 1.55) + (f'<path d="M250 470C300 200 860 180 960 420" stroke="#ff9f8f" stroke-width="12" stroke-dasharray="4 24" {cap_} fill="none" opacity="{r:.2f}"/>')); return im
def h_night(t):
    a = t - at(308, 3); n = ez(t, at(308, 4) - .2, at(308, 4) + 2.2); x = mix(-160, 440, ez(a, 0, 2.6)); nib = max(0, sin(a * 5)) * (a > 2.6); pile = 1 - .85 * n
    heap = ''.join(f'<path d="M{(i*37)%230-115} 0q{(i*13)%30-15} {-60*pile-(i*7)%40*pile:.0f} {(i*29)%60-30} {-110*pile-(i*17)%60*pile:.0f}" stroke="{("#7fb24a","#94c45a","#6a9c3e")[i%3]}" stroke-width="9" fill="none" stroke-linecap="round"/>' for i in range(46)); im = over(view('savnight', .5, 1), shadow(x, 660, 230, .4) + g(hippo(t, a * .8, float(a < 2.6), .28 * nib, 26 * (a > 2.6) * ez(a, 2.6, 3.2), belly=n), x, 662, 1.4) + g(heap, 890, 668, 1.15)); H_(im, '40 ק"ג', 1010, 250, 96, ez(t, at(308, 4), at(308, 4) + .4), '#3f6b2a'); return im
def h_nurse(t):
    a = t - at(309, 0); return over(view('bed', .45, .9), shadow(700, 640, 230, .3) + g(hippo(t), 700, 640, 1.45) + g(calf(t), 560, 640 - 6 * abs(sin(t * 2)), 1.2, rot=-8) + bubbles(t, 990, 380, 6, 260) + ''.join(g(heart(), 440 + i * 70, 330 - 70 * ((a * .4 + i * .33) % 1), .6, o=1 - ((a * .4 + i * .33) % 1)) for i in range(3)))
def h_back(t):
    a = t - at(309, 1); b = 6 * sin(t * 1.4); return over(view('nile', .5, 1), g(hippo(t), 560, 770 + b, 1.75) + g(calf(t, asleep=int(sin(t * .8) > .3)), 480, 420 + b, 1.5) + sea_(600, t, .88) + g(heart(), 860, 250 - 14 * sin(t * 3), 1.0 * pop(a, 1.2) + .001))
def h_call(t):
    a = t - at(310, 0); s = t - AT['song']; k = ez(s, -.2, .05) * (1 - ez(s, SONG - .5, SONG)); m = k * (.45 + .35 * max(0, sin(s * 7))); im = over(view('nile', .5, 1), (f'<g opacity="{k:.2f}">' + rings(700, 330, t, -60, 40, '#fff', 4, 70) + '</g>' if k > .03 else '') + g(hippo(t, m=m, nod=-14 * k), 380, 740, 1.5) + g(calf(t), 1090, 650, 1.3, -1) + sea_(610, t)); H_(im, 'קול להמחשה, נוצר במחשב', 640, 690, 26, k); return im
def h_bye(t):
    a = t - at(310, 1); im = over(view('nile', .5, 1), g(peek(t, .95, 1), 520, 510, 1.5) + g(peek(t + 1, .9 + .1 * sin(a * 4), 1), 880, 560, .8) + sea_(575, t) + ''.join(g(heart(), 640 + i * 90, 330 - 50 * ((a * .5 + i * .3) % 1), .6, o=1 - ((a * .5 + i * .3) % 1)) for i in range(3))); H_(im, 'לְהִתְרָאוֹת!', 640, 100, 88, ez(a, .1, .7)); return im
Z = .35
SHOTS = [(0, h_title), (at(301, 0) - .3, h_hello), (at(301, 1) - Z, h_paki), (at(301, 3) - Z, h_cousin), (at(302, 0) - .4, h_clock), (at(302, 1) - Z, h_head), (at(302, 2) - Z, h_mud), (at(303, 0) - .4, h_family), (at(303, 1) - Z, h_map), (at(303, 3) - Z, h_who), (at(304, 0) - .1, h_wow), (at(304, 1) - Z, h_guess), (at(304, 3) - .2, h_kin), (at(305, 0) - .4, h_rest), (at(305, 1) - Z, h_walk), (at(305, 3) - Z, h_sleep), (at(306, 0) - .4, h_mouth), (at(307, 0) - .4, h_fish), (at(308, 0) - .4, h_sun), (at(308, 3) - Z, h_night), (at(309, 0) - .4, h_nurse), (at(309, 1) - Z, h_back), (at(310, 0) - .4, h_call), (at(310, 1) - .3, h_bye)]

# ---- pictures for the page. The game's board is 1000 x 1000; js/brush.js holds the same places of the teeth.
TEETH = [(x, 372, 1) for x in (230, 410, 590, 770)] + [(x, 742, -1) for x in (230, 410, 590, 770)]
def mouth_front(teeth=0):
    ears = ''.join(f'<ellipse cx="{500+q*330}" cy="96" rx="50" ry="66" fill="{HD}" transform="rotate({q*26} {500+q*330} 120)"/><ellipse cx="{500+q*330}" cy="100" rx="27" ry="40" fill="{HP}" transform="rotate({q*26} {500+q*330} 120)"/><circle cx="{500+q*190}" cy="112" r="66" fill="{HC}"/>{eyes(500+q*192, 104, 24, 1)}' for q in (-1, 1))
    return f'<path d="M150 160C200 60 800 60 850 160C900 300 940 420 930 560C920 820 820 960 500 965C180 960 80 820 70 560C60 420 100 300 150 160Z" fill="{HC}"/>{ears}<path d="M88 262C120 160 340 176 500 190C660 176 880 160 912 262C940 330 920 380 880 392H120C80 380 60 330 88 262Z" fill="{HL}"/><ellipse cx="330" cy="236" rx="36" ry="21" fill="{HD}"/><ellipse cx="670" cy="236" rx="36" ry="21" fill="{HD}"/><path d="M80 700C90 900 260 975 500 975S910 900 920 700Z" fill="{HL}"/><path d="M128 356C300 326 700 326 872 356C900 470 900 640 872 762C700 830 300 830 128 762C100 640 100 470 128 356Z" fill="{IN}"/><path d="M128 356C300 326 700 326 872 356L866 408C700 380 300 380 134 408Z" fill="{GUM}"/><path d="M128 762C300 830 700 830 872 762L866 712C700 768 300 768 134 712Z" fill="{GUM}"/><path d="M300 690C330 560 670 560 700 690C690 770 310 770 300 690Z" fill="#e58a94"/><path d="M500 610V730" stroke="{GUM}" stroke-width="9" stroke-linecap="round"/>' + (''.join(g(TOOTHB, x, y, 1, 1, rot=0 if d == 1 else 180) for x, y, d in TEETH) if teeth else '')
TOOTHB = f'<path d="M-62 -14C-66 60 -46 132 0 134C46 132 66 60 62 -14C40 -26 -40 -26 -62 -14Z" fill="{TOOTH}" stroke="#d8c79c" stroke-width="6"/><path d="M-38 4C-40 50 -30 84 -16 100" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/>'
DIRT = '<path d="M-56 -6C-60 40 -44 100 -14 116C10 124 40 96 50 50C60 10 52 -14 30 -12C10 -26 -30 -20 -56 -6Z" fill="#7a5c3b" opacity=".93"/><path d="M-30 20q14 30 2 60M6 10q-8 40 10 74M34 14q-4 26 -10 44" stroke="#5f8f3d" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="-34" cy="66" r="9" fill="#5a4329"/><circle cx="24" cy="70" r="8" fill="#5a4329"/><circle cx="-6" cy="34" r="7" fill="#5a4329"/>'
def art():
    A = HERE + '/../../assets/'; t = 1.0; box = lambda w, h, vb, b: f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb}">{b}</svg>'
    S9 = lambda n, k: f'<g transform="scale({k})">{film.SCENES[n]}</g>'
    P = {'hippo': alone(1200, 800, S9('nile', .89).replace('<g ', '<g ', 1) + g(hippo(t, m=.32, nod=-6), 400, 760, 1.5) + g(calf(t), 1040, 700, 1.3, -1) + f'<svg width="1200" height="800" viewBox="0 0 1200 800">{sea(640, 1, "#4f9fb4", .84, 7, 150, 800)}</svg>'),
         'fact-hippo-elomeryx': doc(800, 600, 'swamp', shadow(390, 556, 190) + g(elo(t), 360, 558, 1.4), 200),
         'fact-hippo-whale': doc(800, 600, 'deep', g(whale(t), 500, 190, .52, -1) + g(dolphin(t, -14), 610, 400, .8, -1) + g(hippo(t), 240, 540, .95) + g(heart(), 330, 260, .9), 200),
         'fact-hippo-walk': doc(800, 600, 'bed', shadow(380, 566, 150, .3) + g(hippo(t, .2, 1), 360, 528, 1.4) + bubbles(t, 640, 330, 5, 220), 260),
         'fact-hippo-mouth': doc(800, 600, 'nile', f'<path d="M-150 760C-170 420 -60 250 120 290C200 320 250 430 230 760Z" fill="{HC}"/>' + g(hhead(t, 1), 200, 360, 2.0) + g(sitter(300), 402, 549, 1), 240),
         'fact-hippo-fish': doc(800, 600, 'bed', f'<path d="M-170 760C-190 400 -80 230 100 270C180 300 230 420 210 760Z" fill="{HC}"/>' + g(hhead(t, .95), 180, 340, 2.2) + ''.join(g(fish(1 + i, '#f39a2d', '#c9641b'), x, y, .85, -1) for i, (x, y) in enumerate(((400, 260), (470, 330), (420, 420), (560, 380), (640, 250), (690, 440)))) + ''.join(g('<path d="M0 -18L5 -5L18 0L5 5L0 18L-5 5L-18 0L-5 -5Z" fill="#fff"/>', x, y, 1.1) for x, y in ((372, 446), (392, 170))), 260),
         'fact-hippo-sunscreen': doc(800, 600, 'savanna', shadow(370, 556, 210) + g(hippo(t, red=1), 340, 558, 1.4), 240),
         'hippo-mouth': box(1000, 1000, '0 0 1000 1000', f'<rect width="1000" height="1000" fill="#7cc3cf"/><path d="M0 860C250 830 700 880 1000 850V1000H0Z" fill="#4f9fb4"/>{mouth_front()}'),
         'hippo-smile': box(1000, 1000, '0 0 1000 1000', f'<rect width="1000" height="1000" fill="#7cc3cf"/>{g(peek(1, 1, 1), 500, 800, 3.0)}<path d="M0 860C250 830 700 880 1000 850V1000H0Z" fill="#4f9fb4"/>'),
         'hippo-tooth': box(150, 170, '-75 -28 150 170', TOOTHB), 'hippo-dirt': box(150, 170, '-75 -28 150 170', DIRT), 'hippo-fish': box(160, 120, '-66 -50 132 100', g(fish(1, '#f39a2d', '#c9641b'), 6, 2, 1.25))}
    for n, s in P.items(): open(A + n + '.svg', 'w').write(s)
    c = 4; sh = Image.new('RGB', (c * 480, 1080), '#88aacc')
    for i, (n, s) in enumerate(P.items()):
        w, h = [int(v) for v in s.split('width="')[1].split('"')[0:1] + s.split('height="')[1].split('"')[0:1]]; W_ = min(470, 350 * w // h); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W_, output_height=W_ * h // w))).convert('RGBA'); sh.paste(im, (i % c * 480, i // c * 360), im)
    sh.save('out/hippo-art.png')
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__': art() if sys.argv[1] == 'art' else film.main(still, raw, END, 'hippo')
