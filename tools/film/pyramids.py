"""The pyramids film and the pyramids page's pictures. usage: pyramids.py sheet t1,t2,.. | render [seconds] | art"""
from penguin import *
import film
from PIL import ImageChops
from pyramids_timeline import AT, END, at, D as DUR
D_ = lambda k, i: DUR[str(k)][i]
SL, SD, SK = '#f0cd8b', '#d2a45c', '#a97c3c'      # stone: lit side, shaded side, joints
SKIN, BROWN = '#b9794a', '#8f5a33'
OUT = 'stroke-linecap="round" stroke-linejoin="round"'

# ---- buildings. The ground line is y.
def pyr(x, y, w, h, a=SL, b=SD, line=SK, o=.45, n=13):
    """A smooth pyramid seen a little from the side: a lit face and a shaded one."""
    r = x + w * .17; low = y + h * .055; L_ = lambda u: (mix(x, x - w / 2, u), mix(y - h, y, u)); R_ = lambda u: (mix(x, x + w / 2, u), mix(y - h, y, u)); M_ = lambda u: (mix(x, r, u), mix(y - h, low, u))
    rows = ''.join(f'M{f1(L_(i / n))}L{f1(M_(i / n))}L{f1(R_(i / n))}' for i in range(1, n)); return f'<path d="M{x} {y-h}L{f1(L_(1))}L{f1(M_(1))}Z" fill="{a}"/><path d="M{x} {y-h}L{f1(M_(1))}L{f1(R_(1))}Z" fill="{b}"/><path d="{rows}" fill="none" stroke="{line}" stroke-width="{max(1.5, h/190):.1f}" opacity="{o}"/>'
def rows(x, y, w, h, n, k):
    """The same pyramid while it is built: k of n rows are laid, the next stones land one after another."""
    o = ''; rh = h / n
    for i in range(min(n, int(math.ceil(k)))):
        part = cl(k - i); W_ = w * (1 - i / n); c = max(1, n - i); bw = W_ / c; yy = y - (i + 1) * rh
        for j in range(c):
            p = cl(part * (c + 2) / 2.5 - j / 2.5) if part < 1 else 1
            if p > 0: o += f'<rect x="{x-W_/2+j*bw:.1f}" y="{yy-26*(1-p):.1f}" width="{bw:.1f}" height="{rh:.1f}" fill="{hexmix(SL, SD, .18*((i*7+j*5)%4)+.4*(j/c>.62))}" stroke="{SK}" stroke-width="2" opacity="{p:.2f}"/>'
    return o
def maya(x, y, s, n=8., o=1.):
    """A stepped pyramid with stairs in the middle and a temple on top; n of eight steps are standing."""
    b = ''
    for i in range(8):
        p = cl(n - i)
        if p > 0: w = 330 - i * 34; yy = -(i + 1) * 40; b += f'<g opacity="{p:.2f}"><path d="M{-w} {yy+40}L{-w+14} {yy}H{w-14}L{w} {yy+40}Z" fill="{hexmix("#c9c3a4", "#b3ad8d", (i%2)*.6)}"/><path d="M{w*.35:.0f} {yy+40}V{yy}H{w-14}L{w} {yy+40}Z" fill="#8f8a6c" opacity=".35"/><path d="M{-w+14} {yy}H{w-14}" stroke="#e3dec3" stroke-width="6"/></g>'
    k = min(8, n); b += f'<path d="M{-62} 0L{-62+k*2.6:.0f} {-k*40:.0f}H{62-k*2.6:.0f}L62 0Z" fill="#ded8ba"/>' + ''.join(f'<path d="M{-60+i*.9:.0f} {-i*13.3:.0f}H{60-i*.9:.0f}" stroke="#a39d7c" stroke-width="3"/>' for i in range(1, int(k * 3)))
    t = cl(n - 8); return g(b + (g(f'<path d="M-62 0V-62H62V0Z" fill="#d3ccab"/><path d="M-74 -62H74L62 -92H-62Z" fill="#b65b43"/><path d="M-50 -92H50V-112H-50Z" fill="#d3ccab"/><path d="M-36 -98h14M-7 -98h14M22 -98h14" stroke="#b65b43" stroke-width="7"/><path d="M-44 0V-42H-22V0ZM-11 0V-46H11V0ZM22 0V-42H44V0Z" fill="#5a4a35"/>', 0, -320, t) if t > .02 else ''), x, y, s, o=o)
def headdress(a, b, w=9): return f'<path d="M-40 -14C-42 -58 42 -58 40 -14L62 58C50 72 34 74 24 70L30 6H-30L-24 70C-34 74 -50 72 -62 58Z" fill="{a}"/><path d="M-43 6L-55 50M-34 14L-40 66M43 6L55 50M34 14L40 66M-22 -44L-34 -20M0 -48V-34M22 -44L34 -20" stroke="{b}" stroke-width="{w}" {OUT}/>'
def face(t, skin, ink=K, wink=0., mood=1., look=0.):
    """A round friendly face at 0,0 (radius about 30). mood 1 smiles, -1 is cross."""
    bl = (t % 3.3) < .13 and wink < .5; e = ''
    for x, w in ((-11, 0), (12, wink)):
        e += f'<path d="M{x-6} -2q6 5 12 0" stroke="{ink}" stroke-width="3.6" fill="none" {OUT}/>' if bl or w > .5 else f'<circle cx="{x+look*2:.1f}" cy="-3" r="4.6" fill="{ink}"/><circle cx="{x+1.6+look*2:.1f}" cy="-4.8" r="1.6" fill="#fff"/>'
    if -.9 < mood < 0: e += f'<path d="M-19 -11L-8 -16M20 -11L9 -16" stroke="{ink}" stroke-width="3.4" {OUT}/>'     # tired and sad
    elif mood < 0: e += f'<path d="M-20 -15L-6 -9M20 -15L6 -9" stroke="{ink}" stroke-width="4" {OUT}/>'
    m = f'M-9 {11-3*min(0,mood):.0f}Q0 {11+10*mood:.0f} 9 {11-3*min(0,mood):.0f}'; return f'<ellipse rx="29" ry="31" fill="{skin}"/>{e}<path d="{m}" stroke="{ink}" stroke-width="3.6" fill="none" {OUT}/><circle cx="-19" cy="8" r="5" fill="#e8517a" opacity=".22"/><circle cx="20" cy="8" r="5" fill="#e8517a" opacity=".22"/>'
def sphinx(t, wink=0., a='#e9bd72', b='#c18d47', c='#94682c', ink='#6b4a20'):
    """Lying lion with a king's head, facing right, about 620 wide."""
    body = f'<path d="M-292 -30C-350 -20 -350 -80 -306 -86" stroke="{b}" stroke-width="20" fill="none" {OUT}/><path d="M60 -58H292C322 -58 326 -6 296 -4H40Z" fill="{b}"/><path d="M-306 0C-332 -96 -262 -152 -186 -142C-110 -132 -20 -140 40 -170L132 -170C146 -120 142 -70 132 -40V0Z" fill="{a}"/><path d="M-120 0C-104 -70 -150 -112 -206 -108C-262 -104 -292 -62 -286 0Z" fill="{b}" opacity=".55"/><path d="M-250 0C-256 -34 -150 -40 -128 -2V0Z" fill="{a}"/><path d="M20 0V-50H262C296 -50 300 0 266 0Z" fill="{a}"/><path d="M236 0V-18M254 0V-18M-160 0V-14M-176 0V-14M20 -50H262" stroke="{c}" stroke-width="5" fill="none" {OUT}/><path d="M56 -58C78 -86 110 -90 126 -66" stroke="{c}" stroke-width="5" fill="none" {OUT}/>'
    layers = f'<path d="M-250 -122Q-90 -128 20 -128M-110 -92Q0 -98 126 -100" stroke="{c}" stroke-width="4" fill="none" opacity=".45"/>'
    return body + layers + g(headdress(hexmix(a, b, .35), c, 5) + face(t, a, ink, wink), 86, -214, 1.5)
def rock(s=1., a=SL, b=SD, c=SK): return g(f'<path d="M-340 0C-350 -90 -300 -190 -190 -200C-90 -210 -40 -260 60 -300C140 -320 230 -260 250 -170C270 -110 340 -70 338 0Z" fill="{a}"/><path d="M338 0C340 -70 270 -110 250 -170C240 -220 210 -260 170 -284C200 -200 150 -110 180 0Z" fill="{b}"/><path d="M-300 -90Q-120 -110 40 -100T300 -70M-250 -160Q-100 -170 20 -190T230 -190" stroke="{c}" stroke-width="5" fill="none" opacity=".5"/>', s=s)
def puffs(t, x, y, w, h, o=1., n=16): return f'<g opacity="{o:.2f}">' + ''.join(f'<circle cx="{x+((i*.618)%1-.5)*w+14*sin(t*2+i):.0f}" cy="{y-((t*.6+i*.37)%1)*h:.0f}" r="{18+((i*7)%5)*7:.0f}" fill="#fbecc8" opacity="{.75*(1-((t*.6+i*.37)%1)):.2f}"/>' for i in range(n)) + '</g>' if o > .02 else ''

# ---- people, about 175 tall, feet on y=0, facing right
def person(t, walk=0., arms=(12, -12), skin=SKIN, cloth='#ffffff', hair='#241a17', look='egypt', mood=1., lean=0., extra='', trim='#2f7fa8'):
    """arms: angles in degrees, 0 hangs down and 90 points forward (right), for the near and the far arm."""
    a = walk * 2 * pi; sw = lambda p: (17 * sin(a + p), max(0, cos(a + p)) * 7) if walk else (0, 0)
    leg_ = lambda x, p, c: f'<path d="M{x} -48L{x+sw(p)[0]:.1f} {-6-sw(p)[1]:.1f}l8 0" stroke="{c}" stroke-width="13" fill="none" {OUT}/>'
    def arm(x, d, c): r = math.radians(d); return f'<path d="M{x} -104L{x+46*sin(r):.1f} {-104+46*cos(r):.1f}" stroke="{c}" stroke-width="12" fill="none" {OUT}/>'
    far = hexmix(skin, '#3a2416', .22); hd = face(t, skin, mood=mood, look=.6)
    if look == 'egypt':     # bare chest, white kilt, collar, black bob
        body = f'<path d="M-20 -112H20L18 -70H-18Z" fill="{skin}" stroke="{skin}" stroke-width="6" {OUT}/><path d="M-22 -78H22L29 -34H-29Z" fill="{cloth}"/><path d="M-22 -78H22L23 -70H-23Z" fill="{trim}"/><path d="M-20 -113C-12 -98 12 -98 20 -113Z" fill="{trim}"/>'; H_ = f'<path d="M-36 24C-42 -46 42 -46 36 24L22 20C26 -8 18 -20 0 -20S-26 -8 -22 20Z" fill="{hair}"/><path d="M-31 -14C-20 -26 20 -26 31 -14" stroke="{trim}" stroke-width="5" fill="none"/>'
    elif look == 'dress':
        body = f'<path d="M-19 -114H19L30 -26H-30Z" fill="{cloth}" stroke="{cloth}" stroke-width="5" {OUT}/><path d="M-21 -114C-12 -98 12 -98 21 -114Z" fill="{trim}"/>'; H_ = f'<path d="M-37 44C-46 -46 46 -46 37 44L22 40C28 -8 18 -20 0 -20S-28 -8 -22 40Z" fill="{hair}"/>'
    elif look == 'robe':    # long robe and headscarf, for the story in the book
        body = f'<path d="M-20 -114H20L32 -14H-32Z" fill="{cloth}" stroke="{cloth}" stroke-width="5" {OUT}/><path d="M-26 -74H26" stroke="{trim}" stroke-width="6"/>'; H_ = f'<path d="M-36 38C-44 -48 44 -48 36 38L25 30C28 -6 20 -17 0 -17S-28 -6 -25 30Z" fill="{hair}"/><path d="M-32 -13C-20 -25 20 -25 32 -13" stroke="{trim}" stroke-width="6" fill="none"/>'
    else:                   # today: shirt and trousers
        body = f'<path d="M-15 -58V-10M15 -58V-10" stroke="{trim}" stroke-width="17" {OUT}/><path d="M-19 -112H19L20 -58H-20Z" fill="{cloth}" stroke="{cloth}" stroke-width="7" {OUT}/>'; H_ = {'today': f'<path d="M-32 -4C-34 -44 34 -44 32 -4C22 -22 -10 -26 -32 -4Z" fill="{hair}"/>', 'girl': f'<path d="M-34 34C-46 -48 46 -48 34 34L25 12C26 -10 6 -22 -8 -20S-28 -6 -25 12Z" fill="{hair}"/>', 'hat': f'<path d="M-32 -4C-34 -30 34 -30 32 -4C20 -16 -20 -16 -32 -4Z" fill="{hair}"/><path d="M-46 -14H46C40 -24 26 -24 24 -26C22 -50 -22 -50 -24 -26C-26 -24 -40 -24 -46 -14Z" fill="#f3e2b8"/><path d="M-25 -25H25" stroke="#c8553d" stroke-width="6"/>'}[look]
    sway = 2.5 * sin(2 * a) if walk else 0; return f'<g transform="rotate({lean:.1f})">{leg_(-9, pi, far)}{arm(-16 if look != "egypt" else -18, arms[1], far)}{leg_(9, 0, skin)}<g transform="translate(0 {sway:.1f})">{body}{g(hd + H_, 0, -142)}{arm(17, arms[0], skin)}{extra}</g></g>'
HAND = lambda d, x=17: (x + 46 * sin(math.radians(d)), -104 + 46 * cos(math.radians(d)))
def pharaoh(t, mood=1., gold='#f2b632', blue='#2f6fb0', skin=SKIN, ink=K, robe='#ffffff'):
    """The king on his chair, seen from the front, about 330 tall."""
    wood = hexmix(gold, '#7a3b10', .5); chair = f'<path d="M-92 0V-250C-92 -272 92 -272 92 -250V0H66V-60H-66V0Z" fill="{wood}"/><path d="M-70 -76V-236H70V-76Z" fill="{hexmix(wood, "#3a1d10", .4)}"/><path d="M-92 -250C-92 -272 92 -272 92 -250" stroke="{gold}" stroke-width="10" fill="none"/><path d="M-118 -118H-78M78 -118H118" stroke="{gold}" stroke-width="22" {OUT}/><path d="M-108 -110V0M108 -110V0" stroke="{gold}" stroke-width="18" {OUT}/><path d="M-60 -10H60V8H-60Z" fill="{hexmix(gold, "#7a3b10", .45)}"/>'
    legs = f'<path d="M-24 -88V-14h-10M24 -88V-14h10" stroke="{skin}" stroke-width="24" fill="none" {OUT}/><path d="M-46 -128H46L54 -56H-54Z" fill="{robe}"/><path d="M-10 -128H10L16 -52H-16Z" fill="{gold}"/><path d="M-46 -134H46V-120H-46Z" fill="{blue}"/>'
    top = f'<path d="M-42 -200H42L36 -132H-36Z" fill="{skin}" stroke="{skin}" stroke-width="8" {OUT}/><path d="M-50 -204C-40 -160 40 -160 50 -204Z" fill="{gold}"/><path d="M-42 -192C-30 -170 30 -170 42 -192" stroke="{blue}" stroke-width="7" fill="none"/>'
    arms = f'<path d="M-46 -192L-70 -140L-92 -132M46 -192L70 -140L92 -150" stroke="{skin}" stroke-width="17" fill="none" {OUT}/><path d="M96 -92V-226C96 -258 132 -258 130 -226" stroke="{gold}" stroke-width="11" fill="none" {OUT}/><path d="M96 -120V-134M96 -170V-184" stroke="{blue}" stroke-width="11"/>'
    hd = g(headdress(gold, blue, 8) + f'<path d="M-6 28H6L9 62H-9Z" fill="{blue}"/>' + face(t, skin, ink, mood=mood) + f'<path d="M-31 -22C-20 -34 20 -34 31 -22" stroke="{gold}" stroke-width="9" fill="none"/><path d="M0 -26C-14 -40 12 -44 2 -58" stroke="{gold}" stroke-width="7" fill="none" {OUT}/>', 0, -250, 1.12); return chair + legs + top + hd + arms
def plane(t):
    """A small plane facing right, about 230 long."""
    return g(f'<path d="M-96 -14L-128 -62H-98L-62 -18Z" fill="#d2452f"/><path d="M-116 -10C-90 -36 40 -46 92 -22C116 -8 112 18 84 24C20 36 -80 22 -116 -10Z" fill="#fff8ea"/><path d="M-116 -10C-60 22 40 34 108 6C104 18 96 22 84 24C20 36 -80 22 -116 -10Z" fill="#f2b632"/><path d="M36 -34C64 -36 84 -28 92 -20L54 -14C44 -18 38 -26 36 -34Z" fill="#6cc3e6"/><circle cx="10" cy="-14" r="9" fill="#6cc3e6"/><circle cx="-20" cy="-13" r="9" fill="#6cc3e6"/><circle cx="-50" cy="-10" r="9" fill="#6cc3e6"/><path d="M14 4L-44 58H-14L52 8Z" fill="#d2452f"/><ellipse cx="116" cy="0" rx="5" ry="{12+26*abs(sin(t*31)):.0f}" fill="#7a5230" opacity=".7"/><circle cx="110" r="8" fill="#7a5230"/>', 0, 5 * sin(t * 2.3), rot=2 * sin(t * 1.7))
def felucca(t, s=1., x=0, y=0, f=1): return g(f'<path d="M-14 -34V-176" stroke="#7a5230" stroke-width="8" {OUT}/><path d="M-60 -52C-50 -120 0 -190 44 -214C46 -140 40 -80 26 -46Z" fill="#fff8ea"/><path d="M-60 -52C-50 -120 0 -190 44 -214" stroke="#7a5230" stroke-width="7" fill="none" {OUT}/><path d="M-104 -40C-60 -26 50 -26 108 -46C100 -6 70 8 0 8S-90 -4 -104 -40Z" fill="#a5652f"/><path d="M-96 -24C-50 -12 50 -12 100 -28" stroke="#f2b632" stroke-width="6" fill="none"/>', x, y + 4 * sin(t * 1.6 + x), s, f, rot=1.6 * sin(t * 1.2 + x))

# ---- picture writing, each sign in a box of 100 around 0,0
def sign(n, c='#7a3b10', w=7, t=0., live=0.):
    st = f'stroke="{c}" stroke-width="{w}" fill="none" {OUT}'; k = live
    if n == 'bird': return f'<path d="M-40 16C-26 14 -20 2 -14 -14C-10 -34 12 -40 22 -26L38 -20L22 -14C22 8 6 24 -14 24L-40 16Z" fill="{c}" {st.replace("fill=" + chr(34) + "none" + chr(34), "")}/><path d="M-6 24V42h12M6 22V42h12" {st}/><path d="M-22 14C-12 14 0 6 4 -8" stroke="#fff3d6" stroke-width="{w*.6:.1f}" fill="none" {OUT}/><circle cx="14" cy="-24" r="3.4" fill="#fff3d6"/>'
    if n == 'eye': h = 26 * (1 - k * (abs(sin(t * 2.4)) > .96)); return f'<path d="M-42 0Q0 {-h*1.3:.0f} 42 0Q0 {h*1.3:.0f} -42 0Z" {st}/><circle cx="{7*k*sin(t*2):.1f}" r="{min(12, h*.5):.1f}" fill="{c}"/><path d="M-44 -22Q0 -52 44 -22M-6 20L-16 42M14 17C16 36 36 40 40 28" {st}/>'
    wide = st.replace(f'width="{w}"', f'width="{w * 1.5}"')
    if n == 'snake': p = 'L'.join(f'{-46+i*4.4:.1f} {24+9*sin(i*.9+t*6*k)*(1-i/17):.1f}' for i in range(15)); return f'<path d="M{p}C28 18 14 2 22 -18C26 -30 40 -30 42 -20" {wide}/><circle cx="35" cy="-22" r="7.5" fill="{c}"/><circle cx="37" cy="-24" r="2.4" fill="#fff3d6"/><path d="M44 -18l10 4" stroke="#d2452f" stroke-width="{w*.5:.1f}" {OUT}/>'
    if n == 'water': return ''.join('<path d="M' + 'L'.join(f'{-44+i*11} {y+(7 if i%2 else -7)*(1+.5*k*sin(t*7+i)):.1f}' for i in range(9)) + f'" {st}/>' for y in (-24, 0, 24))
    if n == 'sun': return f'<circle r="30" {st}/><circle r="9" fill="{c}"/>'
    if n == 'reed': return f'<path d="M0 44V-10M0 -8C-20 -14 -16 -40 6 -46C14 -30 12 -14 0 -8ZM-14 44H16" {st}/>'
    if n == 'house': return f'<path d="M-10 30H-36V-28H36V30H10" {st}/>'
SIGNS = ['bird', 'eye', 'snake', 'water', 'sun', 'reed', 'house']
def mayasign(i, c='#6a7f5a'):
    """Rounded blocks with faces, dots and bars, in the manner of Maya writing."""
    st = f'stroke="{c}" stroke-width="7" fill="none" {OUT}'; k = i % 4; o = f'<rect x="-44" y="-44" width="88" height="88" rx="26" fill="#efe7c8" {st.replace("fill=" + chr(34) + "none" + chr(34), "")}/>'
    return o + [f'<circle cx="-6" cy="-10" r="9" {st}/><path d="M18 -22C36 -8 34 8 18 10M-24 20H18M-30 -30Q0 -40 24 -32" {st}/>', f'<circle r="20" {st}/><circle r="6" fill="{c}"/><path d="M-30 -28l10 8M30 -28l-10 8M-30 28l10 -8M30 28l-10 -8" {st}/>', f'<path d="M-26 -16H26M-26 2H26" {st}/>' + ''.join(f'<circle cx="{x}" cy="24" r="6.5" fill="{c}"/>' for x in (-22, 0, 22)), f'<path d="M-24 22C-30 -30 26 -36 26 -6C26 14 -4 16 -4 -2" {st}/><path d="M4 26H26" {st}/>'][k]

# ---- backgrounds
DUNE = lambda a, b, c: f'<path d="M0 640C260 570 520 640 800 600S1350 560 1600 620V900H0Z" fill="{a}"/><path d="M0 720C360 660 700 760 1040 700S1450 680 1600 720V900H0Z" fill="{b}"/><path d="M0 830C400 780 900 860 1600 800V900H0Z" fill="{c}"/>'
def blocks(c, d): return ''.join(f'<path d="M0 {y}H1600" stroke="{c}" stroke-width="5"/>' + ''.join(f'<path d="M{x+(i%2)*130} {y}V{y+150}" stroke="{c}" stroke-width="5"/>' for x in range(20, 1600, 260)) for i, y in enumerate(range(0, 760, 150))) + f'<path d="M0 750H1600V900H0Z" fill="{d}"/>'
stars = lambda n: ''.join(f'<circle cx="{(i*397)%1600}" cy="{(i*251)%520}" r="{1.5+i%3}" fill="#fff" opacity="{.35+.15*(i%4)}"/>' for i in range(n))
FIELD = ''.join(f'<path d="M{x} 640L{x+70} 590H{x+190}L{x+130} 640Z" fill="{c}"/>' for x, c in zip(range(-40, 1640, 150), ['#8fc25a', '#a9cf62', '#d9c65a', '#7fb552'] * 4))
film.SCENES.update({
 'giza': grad('#74c4ea', '#fdf1d2') + SUN + cloud(300, 150, 1) + cloud(820, 110, .8) + DUNE('#f3d592', '#eec981', '#e4b96b'),
 'sky': grad('#74c4ea', '#fdf1d2') + DUNE('#f3d592', '#eec981', '#e4b96b'),
 'night': grad('#1d2350', '#6a5a9c') + stars(90) + DUNE('#8d7da0', '#7f7096', '#6f628a'),
 'dawn': grad('#47408a', '#ffb870') + stars(24) + '<circle cx="800" cy="560" r="230" fill="#ffd98a" opacity=".55"/><circle cx="800" cy="560" r="120" fill="#ffe9a8"/>' + DUNE('#8a5f7d', '#74506f', '#5c4061'),
 'dusk': grad('#f28c5a', '#ffe0a0') + '<circle cx="330" cy="470" r="190" fill="#fff0b8" opacity=".5"/><circle cx="330" cy="470" r="104" fill="#fff3c4"/>' + DUNE('#e2a55e', '#d5924e', '#c27f42'),
 'nile': grad('#7fcbea', '#eef8e6') + SUN + cloud(420, 140, .9) + '<path d="M0 560C300 500 520 540 800 510S1300 480 1600 530V700H0Z" fill="#f0d08d"/><path d="M0 590H1600V660H0Z" fill="#8fc25a"/>' + FIELD + palm(170, 420, .75) + palm(1210, 400, .85) + palm(1330, 440, .6) + '<path d="M0 640C400 628 1200 652 1600 636V900H0Z" fill="#4fb3d9"/><path d="M80 690h120M420 724h160M880 688h140M1240 730h170M640 776h150" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".5"/><path d="M0 830C420 800 1100 840 1600 806V900H0Z" fill="#7fb552"/>' + reed(110, 850, 130) + reed(1490, 846, 150) + reed(1430, 850, 100),
 'village': grad('#7fcbea', '#fdf1d2') + SUN + cloud(420, 140, .9) + '<path d="M0 520C300 470 520 500 800 480S1300 460 1600 500V700H0Z" fill="#f0d08d"/><path d="M0 560H1600V600H0Z" fill="#4fb3d9"/><path d="M0 596H1600V640H0Z" fill="#8fc25a"/>' + palm(110, 330, 1.05) + palm(1500, 320, 1.1) + ''.join(g('<path d="M-110 0V-130H110V0Z" fill="#e0b676"/><path d="M-118 -130H118V-148H-118Z" fill="#c8995a"/><path d="M-20 0V-74H28V0Z" fill="#8a5a2e"/><path d="M-84 -92h34v30h-34ZM56 -92h30v30h-30Z" fill="#8a5a2e"/>', x, 640, s) for x, s in ((360, 1), (640, .8), (1240, 1.05))) + '<path d="M0 630C360 610 1100 650 1600 622V900H0Z" fill="#eec981"/><path d="M0 790C400 750 900 830 1600 770V900H0Z" fill="#e4b96b"/>',
 'hall': grad('#d99a5b', '#f0c78a') + ''.join(f'<path d="M{x-46} 760V170H{x+46}V760Z" fill="#e9bd7c"/><path d="M{x+14} 760V170H{x+46}V760Z" fill="#c98f4e" opacity=".5"/><path d="M{x-46} 200C{x-90} 150 {x-86} 110 {x-70} 90H{x+70}C{x+86} 110 {x+90} 150 {x+46} 200Z" fill="#4f9d74"/><path d="M{x-46} 214H{x+46}M{x-46} 690H{x+46}" stroke="#2f7fa8" stroke-width="14"/><path d="M{x-46} 236H{x+46}M{x-46} 668H{x+46}" stroke="#c8553d" stroke-width="10"/>' for x in (190, 500, 1100, 1410)) + '<path d="M0 0H1600V92H0Z" fill="#b87a42"/><path d="M0 760H1600V900H0Z" fill="#b87a42"/><path d="M560 800H1040L1130 900H470Z" fill="#b8413a"/><path d="M0 760H1600" stroke="#8a5a2e" stroke-width="8"/>',
 'wall': '<rect width="1600" height="900" fill="#f1d6a0"/>' + blocks('#dcb876', '#c99a58'),
 'quarry': grad('#74c4ea', '#fdf1d2') + SUN + cloud(1000, 110, .8) + '<path d="M0 260H420V340H640V430H820V520H980V640H0Z" fill="#f0d9a4"/><path d="M0 340H420M0 430H640M0 520H820M120 260V340M280 260V340M60 340V430M230 340V430M400 340V430M560 340V430M140 430V520M320 430V520M500 430V520M680 430V520M80 520V620M260 520V620M440 520V620M620 520V620M800 520V620M900 520V620" stroke="#cfa964" stroke-width="6" fill="none"/><path d="M0 620C360 600 1100 650 1600 610V900H0Z" fill="#eec981"/><path d="M0 800C400 760 900 840 1600 780V900H0Z" fill="#e4b96b"/>',
 'table': grad('#4a3a78', '#7a5aa0') + stars(30) + '<path d="M0 760H1600V900H0Z" fill="#8a5a3a"/><path d="M0 760H1600" stroke="#a9764a" stroke-width="12"/>',
 'jungle': grad('#8fd6e0', '#e6f7d6') + cloud(1200, 120, .8) + ''.join(tree(x, 620, s, c) for x, s, c in ((40, 1.7, '#4f9d5c'), (260, 1.4, '#63b06b'), (480, 1.5, '#4f9d5c'), (1120, 1.5, '#4f9d5c'), (1340, 1.4, '#63b06b'), (1560, 1.8, '#4f9d5c'))) + '<path d="M0 610C360 580 1100 640 1600 600V900H0Z" fill="#7dc26a"/><path d="M0 760C400 720 900 800 1600 740V900H0Z" fill="#5fab58"/>' + fern(130, 850, 1.3) + fern(1480, 850, 1.4) + fern(330, 880, .9),
 'stela': '<rect width="1600" height="900" fill="#a9b592"/>' + blocks('#8f9c78', '#5fab58') + fern(90, 860, 1.5) + fern(1520, 860, 1.5),
})

# ---- a map with the Atlantic in the middle
A_ = lambda lon, lat: ((lon + 180) % 360 * film.S, mp(0, lat)[1])
@lru_cache(None)
def atlantic(): im = world()[0]; return ImageChops.offset(im, int((180 - 25) * film.S * MR), 0)
def amap(c):
    cx, cy, z = c; w, h = W / z, H / z; x = cl(cx - w / 2, 0, W - w); y = cl(cy - h / 2, 0, H - h); return atlantic().resize((W, H), Image.BILINEAR, box=tuple(v * MR for v in (x, y, x + w, y + h)), reducing_gap=2.), lambda px, py: ((px - x) * z, (py - y) * z)

# ---- shots
def y_title(t):
    im = over(view('giza', .5, 1, 1 + .012 * t), pyr(250, 590, 380, 242) + pyr(1090, 600, 300, 190) + pyr(700, 622, 560, 356) + shadow(1070, 672, 84) + g(camel(t), 1070, 672, .29) + g(plane(t), 150 + t * 34, 300, .5))
    T(im, 'הַסּוֹד', 640, 82, 78, ez(t, .3, 1)); T(im, 'שֶׁל הַפִּירָמִידוֹת', 640, 190, 78, ez(t, .7, 1.4)); return im
FLY = [A_(*p) for p in ((35.2, 31.6), (33.6, 34.2), (28.5, 35), (25.6, 33), (27.2, 30.4), (31.1, 29.9))]
def y_map(t):
    a = t - at(201, 0); u = ez(a, .3, at(201, 2) - at(201, 0) - .5); eg = A_(31, 29); im, tf = amap(cam(t, [(at(201, 0) - .3, (eg[0], eg[1] + 40, 2.2)), (at(201, 1) + .4, (eg[0] - 4, eg[1] - 6, 7.4)), (999, (eg[0] - 4, eg[1] - 6, 7.4))]))
    r, e = route(FLY, u, tf); x, y = e or tf(*FLY[0]); p, q = tf(*spline(FLY, max(0, u - .02))), tf(*spline(FLY, min(1, u + .02))); f = -1 if q[0] < p[0] else 1; ro = cl(math.degrees(math.atan2(q[1] - p[1], (q[0] - p[0]) * f)), -40, 40) * f; X, Y = tf(*FLY[-1])
    im = over(im, r + g(pyr(0, 16, 74, 48), X, Y, 1.25 * pop(t, at(201, 1) + 1.6) + .001) + g(plane(t), x, y - 22, .62, f, rot=ro))
    T(im, 'אַפְרִיקָה', *tf(*A_(20, 8)), 74, ez(t, at(201, 0) + 1.5, at(201, 0) + 1.9) * (1 - ez(t, at(201, 1) + .3, at(201, 1) + .8)), '#7a3b10'); T(im, 'מִצְרַיִם', X - 20, Y + 130, 80, ez(t, at(201, 1) + 1.6, at(201, 1) + 2.0), '#7a3b10'); return im
def y_what(t):
    a = t - at(201, 2); return big(over(view('dawn', .5, .9, 1 + .02 * a), pyr(640, 590, 500, 320, '#3d2c55', '#33254a', '#33254a', 0) + g(plane(t), -120 + a * 260, 180 + a * 34, .7, rot=8)), pop(t, at(201, 2) + 1.2), 640, 180, 150)
def y_pyramid(t):
    a = t - at(201, 3); im = Image.blend(view('dawn', .5, .9, 1.06), view('giza', .5, .9, 1.06), ez(a, .5, 1.2)); q = ez(a, .5, 1.2); x = mix(-240, 300, ez(a, .2, 2.1)); mv = .2 < a < 2.05
    im = over(im, pyr(700, 600, 560, 356, hexmix('#3d2c55', SL, q), hexmix('#33254a', SD, q), hexmix('#33254a', SK, q), .45 * q) + shadow(x, 660, 125) + g(camel(t, walk=x / 150 if mv else 0, mouth=.35 * max(0, sin(t * 8)) * (a > 2.05)), x, 660, .5))
    T(im, 'פִּירָמִידָה', 700, 130, 84, ez(a, 1.0, 1.4)); return im
def y_clock(t): return s_clock(t - at(202, 0) + .2)
EG = [dict(), dict(look='dress', cloth='#fff3d6', trim='#c8553d', skin='#a96a3f'), dict(trim='#4f9d74', skin='#9c6238')]
def y_people(t):
    a = t - at(202, 1); jar = '<path d="M-20 0C-34 -26 -24 -46 -10 -52V-64H10V-52C24 -46 34 -26 20 0Z" fill="#c8693d"/><path d="M-26 -26H26" stroke="#fff3d6" stroke-width="6"/>'; w = 1 - ez(a, 2.2, 2.4)
    im = over(view('village', .4, 1), ''.join(shadow(x, y, 62 * s) + g(person(t + i, (a * 1.3 + i * .3 + .01) * (w > .02), ar, **EG[i]) + e, x, y, s) for i, (x, y, s, ar, e) in enumerate(((mix(60, 330, ez(a, -.3, 2.4)), 610, 1.55, (130 + 22 * sin(t * 7), -10), ''), (mix(370, 640, ez(a, -.3, 2.4)), 640, 1.65, (165, -165), g(jar, 0, -170)), (mix(680, 950, ez(a, -.3, 2.4)), 612, 1.55, (75, 55), g('<path d="M0 0H56V-40H0Z" fill="#f7e9c2" stroke="#c29a4b" stroke-width="4"/>' + g(sign('eye', w=9), 28, -20, .32), 30, -84))))))
    T(im, 'הַמִּצְרִים הַקְּדוּמִים', 640, 110, 74, ez(t, at(202, 2), at(202, 2) + .4)); return im
def y_nile(t):
    a = t - at(202, 3); im = over(view('nile', .35 + .03 * a, .9), felucca(t, .72, 940 - a * 26, 540, -1) + felucca(t + 1, 1.15, 250 + a * 52, 610)); T(im, 'הַנִּילוּס', 640, 120, 84, ez(a, 1.8, 2.2)); return im
def y_king(t):
    a = t - at(202, 4); fan = lambda f: g(person(t, 0, (125 + 12 * sin(t * 3), 100 + 12 * sin(t * 3)), trim='#4f9d74') + g('<path d="M0 0V-120" stroke="#8a5a2e" stroke-width="8"/><path d="M-46 -120C-50 -190 50 -190 46 -120Z" fill="#6cbb68"/><path d="M0 -120V-168M-20 -122L-28 -160M20 -122L28 -160" stroke="#2f7a3e" stroke-width="5"/>', 48, -90, rot=10 * sin(t * 3)), 640 - f * 390, 632, 1.35, f)
    im = over(view('hall', .5, .9, 1.02 + .015 * a), fan(1) + fan(-1) + g(pharaoh(t), 640, 640, 1.45)); T(im, 'פַּרְעֹה', 640, 74, 84, ez(a, 1.2, 1.6)); return im
def scribe(t, x, y, s, f=1, up=1.): return shadow(x, y, 62 * s) + g(person(t, 0, (118 + 9 * sin(t * 6) * up, 30)) + g('<path d="M0 0L34 -30" stroke="#5b3a22" stroke-width="6" stroke-linecap="round"/><circle cx="35" cy="-31" r="5" fill="#d2452f"/>', *HAND(118 + 9 * sin(t * 6) * up)), x, y, s, f)
def y_scribe(t):
    a = t - at(203, 0); return over(view('wall', .4, .6), ''.join(g(sign(n), 640 + i * 165, 300, 1.35 * pop(t, at(203, 0) + .3 + i * .5) + .001) for i, n in enumerate(('reed', 'sun', 'house'))) + scribe(t, 400, 655, 1.9))
def y_letters(t):
    a = t - at(203, 1); q = [ez(a, 1.75 + i * .25, 2.1 + i * .25) for i in range(3)]; X = (900, 640, 380); im = view('wall', .5, .4)
    b = ''.join(g('<rect x="-105" y="-125" width="210" height="250" rx="24" fill="#fff8ea" stroke="#c29a4b" stroke-width="8"/>' + (g(sign(n), 0, 0, 1.6) if q[i] > .5 else ''), X[i], 350, 1) .replace('scale(1.0000', f'scale({max(.02, abs(1-2*q[i])):.4f}', 1) for i, n in enumerate(('sun', 'reed', 'bird'))); im = over(im, b)
    for i, l in enumerate('אבג'):
        if q[i] < .3: T(im, l, X[i], 350, int(150 * (1 - 2 * q[i]) + 8), 1, '#2f6fb0')
    return im
def y_alive(t):
    a = t - at(203, 2); L = D_(203, 2); W_ = (.02, .25, .45, .66); b = ''
    for i, (n, c) in enumerate(zip(('bird', 'eye', 'snake', 'water'), ('#c8553d', '#2f6fb0', '#3f8f4b', '#2f86b5'))):
        s0 = at(203, 2) + L * W_[i]; p = pop(t, s0) + .001; q = ez(t, s0 + .35, s0 + .8); x, y = ((1060, 190), (780, 190), (490, 190), (200, 190))[i]
        if n == 'bird' and q > .02: b += g(bird(t, KIN[3], k=.3 + .7 * sin(t * 8)), x + 20 * sin(t), mix(y, y - 34, q) + 14 * sin(t * 3), .62 * q, -1) + g(sign(n), x, y + 220, 1.1)
        else: b += g(sign(n, hexmix('#7a3b10', c, q), 7, t, q), x, y + 12 * q * sin(t * 4 + i), 2.0 * p)
        if n != 'bird' and q > .02: b += g(sign(n), x, y + 220, 1.1, o=q)
    return over(view('wall', .5, .3), b + shadow(0, 0, 0) + scribe(t, 640, 716, 1.25, -1 if a < L * .4 else 1))
def y_wall(t):
    a = t - at(203, 3); b = ''.join(g(sign(SIGNS[(c * 3 + r * 2) % 7], ('#7a3b10', '#2f6fb0', '#c8553d', '#3f8f4b')[(c + r) % 4]), 130 + c * 146, 290 + r * 150, 1.05 * pop(t, at(203, 3) - .2 + (7 - c) * .09 + r * .12) + .001) for r in range(3) for c in range(8)); im = over(view('wall', .5, .4), b); T(im, 'הִירוֹגְלִיפִים', 640, 110, 84, ez(a, 1.2, 1.6), '#1d4f7a'); return im
def y_tomb(t):
    a = t - at(204, 0); o = ez(a, .9, 1.6); box = f'<path d="M560 430L640 384L720 430V520H560Z" fill="#5a3f2a"/><path d="M700 520L900 604" stroke="#5a3f2a" stroke-width="26"/><path d="M560 430L640 384L720 430V520H560Z" fill="#ffd36b" opacity="{.12+.06*sin(t*3):.2f}"/>'
    coffin = '<path d="M-56 0V-26C-56 -34 -40 -40 -26 -38C-10 -46 30 -42 50 -34C60 -30 60 0 56 0Z" fill="#f2b632"/><path d="M-20 -40V0M6 -42V0M30 -39V0" stroke="#2f6fb0" stroke-width="6"/><circle cx="-42" cy="-24" r="8" fill="#b9794a"/><path d="M-62 0H62V8H-62Z" fill="#c98f4e"/>'
    return over(view('giza', .5, .9, 1 + .012 * a), pyr(640, 640, 800, 508) + f'<g opacity="{o:.2f}">{box}{g(coffin, 640, 508, 1.15)}</g>' + shadow(200, 676, 62) + g(person(t, 0, (100, 10)), 200, 676, 1.0) + shadow(1090, 676, 62) + g(person(t + 1, 0, (100, 10), **EG[2]), 1090, 676, 1.0, -1))
CUBE = f'<path d="M-62 0V-74H46V0Z" fill="{SL}"/><path d="M46 0V-74L74 -92V-20Z" fill="{SD}"/><path d="M-62 -74L-32 -92H74L46 -74Z" fill="#fbe3b0"/><path d="M-62 0V-74H46V0Z" fill="none" stroke="{SK}" stroke-width="3"/>'
def y_cut(t):
    a = t - at(204, 1); b = ''
    for i, (x, y, s, f) in enumerate(((330, 590, 1.3, 1), (700, 620, 1.45, 1), (1130, 600, 1.35, -1))):
        k = sin(t * 5 + i * 2); r = 80 + 45 * k; hit = max(0, -k) ** 6; b += g(CUBE, x + f * 150, y + 22, 1.35) + shadow(x, y, 60 * s) + g(person(t + i, 0, (r, 70), **EG[(0, 2, 0)[i]]) + g('<path d="M0 0V-34" stroke="#8a5a2e" stroke-width="8"/><path d="M-18 -34H18V-58H-18Z" fill="#a9764a"/>', 17 + 46 * sin(math.radians(r)), -104 + 46 * cos(math.radians(r)), rot=r - 20), x, y, s, f)
        b += ''.join(f'<path d="M{x+f*66:.0f} {y-90}l{f*18*cos(j):.0f} {-26*abs(sin(j+1)):.0f}" stroke="#fff3d6" stroke-width="7" stroke-linecap="round" opacity="{hit:.2f}"/>' for j in range(5))
    return over(view('quarry', .3 + .02 * a, 1), b)
def y_drag(t):
    a = t - at(204, 2); d = a * 58; X = 330 + d; ox = sin(t * 3); b = shadow(X, 640, 190) + f'<path d="M{X-150} 634H{X+130}Q{X+160} 634 {X+170} 606" stroke="#8a5a2e" stroke-width="18" fill="none" stroke-linecap="round"/>' + g(CUBE, X - 20, 622, 2.0) + f'<path d="M{X+160:.0f} 600L{X+640:.0f} 512" stroke="#c9a468" stroke-width="8"/>'
    b += ''.join(shadow(X + 270 + i * 130, 640, 60) + g(person(t + i, t * .9 + i * .25 + .01, (-70, -52), lean=11, **EG[(0, 2, 0)[i]]), X + 270 + i * 130, 640, 1.3) for i in range(3)); b += shadow(X - 250, 646, 60) + g(person(t + 2, t * .9 + .01, (82, 74), lean=9, **EG[2]), X - 210, 646, 1.3)
    return over(view('sky', .2 + .03 * a, 1), pyr(1090, 560, 300, 190, n=8) + b)
def y_build(t):
    t0 = at(204, 3); a = t - t0; e = at(204, 5) + D_(204, 5); n = 12; k = 5.2 * ez(t, t0 - .4, t0 + 3.4) + 6.8 * ez(t, t0 + 3.2, e - .5); d = a * .62 + .2; u = d % 1; dark = ez(u, .72, .82) * (1 - ez(u, .93, 1))
    im = Image.blend(view('sky', .5, .95), view('night', .5, .95), dark) if dark > 0 else view('sky', .5, .95).copy(); v = cl(u / .78); sx, sy = mix(-90, 1370, v), 420 - 340 * sin(pi * v); m = cl((u - .74) / .24)
    sky = f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="84" fill="#ffe9a3" opacity=".6"/><circle cx="{sx:.0f}" cy="{sy:.0f}" r="56" fill="#ffc93f"/>' if u < .78 else g('<path d="M10 -46A46 46 0 1 0 10 46A36 36 0 1 1 10 -46Z" fill="#fff3c4"/>', mix(300, 980, m), 150)
    done = k > n - .02; b = sky + rows(640, 640, 820, 520, n, k) + ''.join(shadow(x, 684, 44) + g(person(t + i, t * 1.1 + i * .3 + .01 if not done else 0, (90, 75) if not done else (150 + 20 * sin(t * 9 + i), -150), **EG[i % 3]) + ('' if done else g(CUBE, 52, -62, .42)), x, 684 - 14 * abs(sin(t * 6 + i)) * done, .82, f) for i, (x, f) in enumerate(((90 + (a * 40) % 90, 1), (215, 1), (1070, -1), (1195 - (a * 40) % 90, -1))))
    im = over(im, b); yr = int(cl(20 * ez(t, at(204, 4), at(204, 5) + .9), 0, 20))
    if t > at(204, 4) and yr: im = over(im, g('<circle r="84" fill="#fff8ea" stroke="#c29a4b" stroke-width="9"/>', 160, 150, 1)); T(im, str(yr), 160, 134, 74, 1, '#7a3b10'); T(im, 'שָׁנָה' if yr < 11 else 'שָׁנָה', 160, 196, 30, 1, '#7a3b10')
    if t > at(204, 5) + .7: T(im, 'יוֹתֵר מֵעֶשְׂרִים שָׁנָה!', 700, 74, 60, ez(t, at(204, 5) + .7, at(204, 5) + 1.1), '#7a3b10')
    return im
def tower(x, y, n, w=118, fh=12.2, t=0.):
    o = f'<rect x="{x}" y="{y-n*fh:.1f}" width="{w}" height="{n*fh:.1f}" fill="#8fb4d6"/><rect x="{x+w*.72:.0f}" y="{y-n*fh:.1f}" width="{w*.28:.0f}" height="{n*fh:.1f}" fill="#6f95ba"/>'; return o + ''.join(f'<rect x="{x+9+j*18:.0f}" y="{y-(i+1)*fh+3:.1f}" width="11" height="7" fill="{"#ffe08a" if (i*7+j*3)%5 else "#eaf5fb"}"/>' for i in range(int(n)) for j in range(6))
def y_forty(t):
    a = t - at(205, 0); n = 40 * ez(a, .7, D_(205, 0) - .3); im = view('sky', .5, .97); b = pyr(470, 640, 780, 488) + tower(1010, 646, n) + (f'<path d="M470 152H1180" stroke="#d2452f" stroke-width="7" stroke-dasharray="4 18" stroke-linecap="round" opacity="{ez(a, 3, 3.5):.2f}"/>') + shadow(940, 684, 24) + g(person(t, 0, (150 + 15 * sin(t * 7), 10), look='today', cloth='#e0566b', trim='#35506f', skin='#f2c49b', hair='#5b3a22'), 930, 686, .42)
    im = over(im, b)
    if n >= 1: T(im, str(int(round(n))), 1069, max(74, 646 - n * 12.2 - 56), 62, 1, '#7a3b10')
    return im
def y_tallest(t):
    a = t - at(205, 1); P = lambda i: pop(t, at(205, 1) + .3 + i * .8) + .001; crown = '<path d="M-44 0L-52 -46L-22 -22L0 -58L22 -22L52 -46L44 0Z" fill="#ffc93f" stroke="#c98a1c" stroke-width="5" stroke-linejoin="round"/>'
    temple = '<path d="M-80 0V-14H80V0Z" fill="#fff8ea"/><path d="M-60 -14V-78M-20 -14V-78M20 -14V-78M60 -14V-78" stroke="#fff8ea" stroke-width="18"/><path d="M-80 -78H80L0 -122Z" fill="#e9dcc0"/>'; castle = '<path d="M-70 0V-120H-46V-104H-24V-120H0V-190H18V-176H34V-190H52V-120H70V0Z" fill="#a9a3b5"/><path d="M-20 0V-40C-20 -62 14 -62 14 -40V0Z" fill="#5a4a55"/><path d="M26 -190V-226L58 -212L26 -202" fill="#d2452f" stroke="#5a4a55" stroke-width="4"/>'; house = '<path d="M-44 0V-54H44V0Z" fill="#fff3d6"/><path d="M-56 -54L0 -98L56 -54Z" fill="#c8553d"/><path d="M-12 0V-32H12V0Z" fill="#8a5a2e"/>'
    return over(view('sky', .5, .97), f'<circle cx="610" cy="150" r="{230+10*sin(t*3):.0f}" fill="#fff3c4" opacity=".55"/>' + pyr(610, 640, 780, 488) + g(crown, 610, 150, 1.15 * pop(t, at(205, 2) + .5) + .001, rot=3 * sin(t * 4)) + g(house, 150, 668, P(0) * 1.15) + g(castle, 1190, 660, P(2) * 1.0) + g(temple, 1070, 690, P(1) * .8) + g(house, 260, 690, P(2) * .9))
SX, SY = 700, 640
def y_who(t):
    a = t - at(206, 0); sil = '#8a6a8f'; b = sphinx(t, 0, sil, sil, sil, sil).replace('#e8517a', sil).replace('#fff"', sil + '"'); return big(over(view('dawn', .5, .9, 1.02), pyr(300, 600, 420, 268, '#5a4470', '#4b3860', '#4b3860', 0) + g(b.replace(sil, '#3d2c55'), 790, 636, 1.0)), pop(t, at(206, 0) + .5), 900, 170, 150)
def y_sphinx(t):
    a = t - at(206, 1); L = D_(206, 1); im = over(view('giza', .45, .95, 1.02), pyr(250, 600, 400, 256) + shadow(SX, SY + 4, 430) + g(sphinx(t), SX, SY, 1.35) + glow(SX - 140, SY - 90, 290, 130, ez(a, 1.1, 1.4) * (1 - ez(a, L * .68, L * .72))) + glow(SX + 116, SY - 290, 118, 128, ez(a, L * .7, L * .76)))
    T(im, 'הַסְּפִינְקְס', 330, 110, 84, ez(a, .1, .5)); return im
def y_carve(t):
    a = t - at(206, 2); q = ez(a, 1.1, 2.7); c = lambda x, y, f, i: shadow(x, y, 50) + g(person(t + i, 0, (85 + 40 * sin(t * 6 + i), 60), **EG[i % 3]), x, y, 1.05, f); return over(view('giza', .45, .95, 1.02), pyr(250, 600, 400, 256) + shadow(SX, SY + 4, 430) + (g(sphinx(t, ez(a, 3.0, 3.1) * (1 - ez(a, 3.7, 3.8))), SX, SY, 1.35) if q > 0 else '') + (g(rock(), SX, SY, 1.38, o=1 - q) if q < 1 else '') + puffs(t, SX, SY, 860, 330, sin(pi * ez(a, .3, 3.2)), 22) + c(190, 678, 1, 0) + c(1180, 672, -1, 2))
# the tale inside a book: paper, two inks, no colours of the film
INK, PAPER, RED_, WASH = '#2f4a7a', '#fbf3df', '#b8413a', '#c9d3e4'
bk = dict(look='robe', skin='#fbf3df', cloth='#8fa3c4', hair=INK, trim=RED_)
def book(t, k, page):
    """An open book; k opens the cover, page is drawn on the double page."""
    if k <= .02: return g(f'<rect x="-190" y="-250" width="380" height="500" rx="16" fill="{RED_}"/><rect x="-160" y="-220" width="320" height="440" rx="10" fill="none" stroke="#f2b632" stroke-width="8"/><path d="M-190 -250h34v500h-34Z" fill="#8f2f2a"/>' + g('<path d="M-70 60C-74 -20 -40 -70 0 -84C40 -70 74 -20 70 60Z" fill="#f2b632"/><path d="M-34 60V6C-34 -22 34 -22 34 6V60Z" fill="#8f2f2a"/>', 0, 20), 640, 390)
    w = mix(200, 560, k); o = f'<rect x="{640-w-18:.0f}" y="96" width="{2*w+36:.0f}" height="588" rx="20" fill="{RED_}"/>'
    for f in (-1, 1): o += f'<path d="M640 128C{640+f*w*.3:.0f} 100 {640+f*w*.8:.0f} 104 {640+f*w:.0f} 118V650C{640+f*w*.8:.0f} 636 {640+f*w*.3:.0f} 634 640 662Z" fill="{PAPER}"/>'
    c = ez(k, .75, 1); return o + (f'<g opacity="{c:.2f}">{page}<rect x="112" y="134" width="1056" height="490" rx="12" fill="none" stroke="{INK}" stroke-width="4"/><rect x="124" y="146" width="1032" height="466" rx="8" fill="none" stroke="{RED_}" stroke-width="3" stroke-dasharray="14 9"/></g>' if c > 0 else '') + '<path d="M640 128V662" stroke="#d9c8a0" stroke-width="7"/>' + ''.join(f'<path d="M640 128C{640-d*.4:.0f} 117 {640-d*.8:.0f} 113 {640-d} 111V637C{640-d*.8:.0f} 639 {640-d*.4:.0f} 646 640 662Z" fill="#b59a63" opacity=".07"/>' for d in (14, 28, 44, 62))
GROUND = f'<path d="M126 560C360 540 900 580 1154 552V610H126Z" fill="{WASH}"/><path d="M126 560C360 540 900 580 1154 552" stroke="{INK}" stroke-width="4" fill="none"/>'
BRICK = lambda x, y, w=64, h=30, c='#e0b9a0': f'<rect x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}" fill="{c}" stroke="{INK}" stroke-width="3.5"/>'
def tale(t, k, page, cap=None, o=1.):
    im = over(view('table', .5, .8), book(t, k, page))
    if cap: T(im, cap, 640, 50, 54, o, RED_)
    return im
def y_open(t):
    a = t - at(207, 0); k = ez(a, 1.0, 2.3); im = tale(t, k, GROUND + g(f'<circle r="54" fill="none" stroke="{RED_}" stroke-width="7"/>' + ''.join(f'<path d="M0 -70V-92" stroke="{RED_}" stroke-width="7" stroke-linecap="round" transform="rotate({i*30})"/>' for i in range(12)), 890, 330) + ''.join(g(f'<path d="M-80 0V-90H80V0Z" fill="{PAPER}" stroke="{INK}" stroke-width="5"/><path d="M-18 0V-50H18V0" fill="none" stroke="{INK}" stroke-width="5"/>', x, y, s) for x, y, s in ((300, 556, 1.1), (470, 560, .8))), 'סִפּוּר פֶּסַח', ez(a, 1.6, 2.0)); return im
PH = dict(gold='#e9cf9a', blue=INK, skin=PAPER, ink=INK, robe='#fffaf0')
def y_cruel(t):
    a = t - at(207, 1); return tale(t, 1, GROUND + g(pharaoh(t, -1, **PH), 380, 566, 1.06) + ''.join(g(person(t + i, 0, (12, -12), mood=-.5, **bk), 780 + i * 130, 574 + (i % 2) * 12, 1.1, -1) for i in range(3)), 'סִפּוּר פֶּסַח')
def y_hard(t):
    a = t - at(207, 2); d = a * 34; return tale(t, 1, GROUND + ''.join(BRICK(930 + j * 66 - (r % 2) * 33, 530 - r * 32) for r in range(5) for j in range(3 - r // 3)) + ''.join(g(person(t + i, t * .7 + i * .3 + .01, (100, 88), mood=-.6, lean=7, **bk) + BRICK(20, -146, 58, 28) + BRICK(24, -176, 58, 28), 220 + i * 200 + d, 572 + (i % 2) * 10, 1.12) for i in range(3)), 'סִפּוּר פֶּסַח')
def y_city(t):
    a = t - at(207, 3); c = lambda x, w, n, st: ''.join(BRICK(x + j * 44 - (r % 2) * 22 * 0, 526 - r * 28, 44, 28, '#ecd2bd' if (r + j) % 3 else '#e0b9a0') for r in range(n) for j in range(w) if a > st + r * .13); return tale(t, 1, GROUND + c(230, 4, 9, -.6) + c(406, 6, 5, -.4) + c(690, 4, 10, -.2) + c(866, 5, 6, 0) + f'<path d="M500 554V486C500 460 556 460 556 486V554Z" fill="{INK}"/>' + g(person(t, 0, (100, 80), mood=-.4, **bk), 190, 580, .9), 'סִפּוּר פֶּסַח')
def y_whatnext(t): return big(tale(t, 1, GROUND + ''.join(g(person(t + i, 0, (12, -12), mood=.2, **bk), 380 + i * 130, 574 + (i % 2) * 12, 1.1) for i in range(5)), 'סִפּוּר פֶּסַח'), pop(t, at(207, 4) + .3), 640, 270, 150)
def y_free(t):
    a = t - at(207, 5); d = a * 60; j = lambda i: 16 * abs(sin(t * 5 + i)); sun = g(f'<circle r="50" fill="#f2d28a" stroke="{RED_}" stroke-width="6"/>' + ''.join(f'<path d="M0 -66V-88" stroke="{RED_}" stroke-width="7" stroke-linecap="round" transform="rotate({i*30+t*14:.0f})"/>' for i in range(12)), 1040, 250)
    F_ = [(0, 1.12, (150, -140)), (130, .72, (120, -30)), (230, 1.05, (60, -30)), (350, 1.12, (150, -140)), (460, .7, (150, -150)), (560, 1.08, (40, -30))]; return tale(t, 1, GROUND + sun + ''.join(g(person(t + i, t * 1.1 + i * .27 + .01, ar, **{**bk, 'cloth': ('#8fa3c4', '#e0b9a0', '#c9d3e4')[i % 3]}), 200 + x + d, 578 + (i % 2) * 8 - j(i), s) for i, (x, s, ar) in enumerate(F_)) + ''.join(g(f'<path d="M-14 0Q-7 -12 0 0Q7 -12 14 0" stroke="{INK}" stroke-width="4" fill="none" {OUT}/>', 300 + i * 90 + a * 30, 230 + 26 * (i % 2)) for i in range(4)), 'סִפּוּר פֶּסַח')
SEA_ = [A_(*p) for p in ((31.1, 29.9), (8, 33), (-20, 32), (-50, 27), (-75, 23.5), (-89, 20.7))]
def y_ocean(t):
    a = t - at(208, 0); u = .88 * ez(a, .3, 3.3); im, tf = amap(cam(t, [(at(208, 0) - .4, (A_(10, 25)[0], A_(0, 22)[1], 2.6)), (at(208, 0) + 2.2, (A_(-28, 20)[0], A_(0, 18)[1], 2.35)), (at(208, 0) + 4, (A_(-55, 20)[0], A_(0, 18)[1], 2.6)), (999, (A_(-55, 20)[0], A_(0, 18)[1], 2.6))])); r, e = route(SEA_, u, tf); x, y = e or tf(*SEA_[0]); X, Y = tf(*SEA_[0]); M = tf(*SEA_[-1])
    im = over(im, r + g(pyr(0, 16, 80, 52), X, Y, 1.2) + g(maya(0, 0, .22, 9), M[0], M[1] + 24, pop(t, at(208, 0) + 3.0) + .001) + g(plane(t), x, y - 24, .52, -1)); T(im, 'אָמֶרִיקָה', M[0] + 20, M[1] - 130, 62, ez(a, 2.9, 3.3), '#7a3b10'); return im
def y_maya(t):
    a = t - at(208, 1); im = over(view('jungle', .5, .9), maya(640, 640, 1.02, 9 * ez(a, -.1, 2.6)) + g(bird(t, KIN[3], k=.2 + .8 * sin(t * 7)), 1240 - a * 130, 190 + 26 * sin(t * 2), .5, -1) + shadow(200, 670, 60) + g(person(t, 0, (140 + 18 * sin(t * 7), 10), cloth='#fff3d6', trim='#3f8f4b', skin='#b5713f'), 200, 670, 1.15)); T(im, 'בְּנֵי הַמָּאיָה', 640, 92, 70, ez(a, .5, .9)); return im
def y_temple(t):
    a = t - at(208, 2); return over(view('jungle', .5, .2, 1.25), maya(640, 1240, 2.2, 9) + glow(640, 440, 230, 190, ez(a, .1, .5)) + g(bird(t, KIN[3], k=.2 + .8 * sin(t * 7)), 250 + a * 40, 190, .62))
def y_glyphs(t):
    a = t - at(208, 3); b = ''.join(g(mayasign(c + r * 2, ('#5f7a4f', '#b65b43', '#2f7f7a')[(c + r) % 3]), 560 + c * 158, 170 + r * 158, 1.45 * pop(t, at(208, 3) + .2 + r * .5 + c * .16) + .001) for r in range(3) for c in range(4)); return over(view('stela', .5, .4), b + shadow(260, 676, 100) + g(person(t, 0, (112 + 9 * sin(t * 6), 20), cloth='#fff3d6', trim='#3f8f4b', skin='#b5713f') + g('<path d="M0 0L34 -30" stroke="#5b3a22" stroke-width="6" stroke-linecap="round"/><circle cx="35" cy="-31" r="5" fill="#b65b43"/>', *HAND(112 + 9 * sin(t * 6))), 260, 676, 2.0))
def y_today(t):
    a = t - at(209, 0); return over(view('giza', .3 + .05 * a, .95, 1.02), pyr(230, 580, 330, 210) + pyr(1090, 584, 300, 190) + pyr(640, 600, 520, 332) + shadow(850, 664, 200) + g(sphinx(t), 850, 662, .66) + shadow(260, 672, 100) + g(camel(t), 260, 672, .36))
TO = [dict(look='hat', cloth='#e0566b', trim='#35506f', skin='#f2c49b', hair='#5b3a22'), dict(look='girl', cloth='#4fb3a0', trim='#6b4a8a', skin='#8f5a33', hair='#241a17'), dict(look='today', cloth='#f2b632', trim='#2f6fb0', skin='#e3b088', hair='#c98a3a'), dict(look='girl', cloth='#8f6fc0', trim='#35506f', skin='#f7d3b0', hair='#d9a441'), dict(look='hat', cloth='#6cbb68', trim='#7a5230', skin='#c98f63', hair='#241a17')]
PACK = '<path d="M-46 -112C-56 -112 -56 -60 -46 -58H-22V-112Z" fill="#c8553d"/>'; CAM = '<path d="M34 -150H72V-124H34Z" fill="#39434f"/><circle cx="53" cy="-137" r="9" fill="#8fd0ea"/><path d="M42 -156h12v6h-12Z" fill="#39434f"/>'
def y_visit(t):
    a = t - at(209, 1); fl = max(0, 1 - abs(a - 1.6) / .12) + max(0, 1 - abs(a - 2.7) / .12); b = pyr(280, 590, 360, 230) + pyr(720, 610, 600, 384); P = [(380, 1.25, (150, -150)), (540, .85, (150, -20)), (690, 1.25, (20, -140)), (850, 1.15, (150, -150))]
    b += ''.join(shadow(x, 664, 62 * s) + g(person(t + i, 0, ar, **TO[i]), x, 664 - 10 * abs(sin(t * 4 + i)), s) for i, (x, s, ar) in enumerate(P)) + shadow(1130, 676, 74) + g(person(t, 0, (128, 122), extra='', **TO[4]) + g(CAM, 0, 0), 1130, 676, 1.35, -1) + (f'<circle cx="1050" cy="490" r="{120*fl:.0f}" fill="#fff" opacity="{.8*fl:.2f}"/>' if fl > 0 else ''); return over(view('giza', .5, .95, 1.02), b)
def y_you(t):
    a = t - at(209, 2); b = '<path d="M640 80C740 20 900 40 940 110C1080 90 1180 190 1130 300C1190 400 1060 480 950 440C880 500 720 490 680 430C540 470 430 370 490 280C430 170 530 80 640 80Z" fill="#fff" opacity=".93"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".93"/>' for x, y, r in ((520, 452, 26), (452, 500, 17), (404, 530, 10))); p = ez(a, .3, .9)
    b = f'<g opacity="{p:.2f}">{b}' + pyr(810, 390, 380, 242) + g(plane(t), 600 + a * 34, 170, .5) + '</g>'; return over(view('dusk', .7, .9, 1.02), b + ''.join(shadow(x, 676, 60 * s) + g(person(t + i, 0, (150 + 14 * sin(t * 5 + i), -14), **TO[i + 2]) , x, 676, s) for i, (x, s) in enumerate(((190, 1.35), (350, 1.2)))))
def y_bye(t):
    a = t - at(209, 3); x = mix(300, 1180, ez(a, 0, 4.4)); y = 600 - 420 * ez(a, .5, 4.2); im = over(view('dusk', .4, .95, 1), pyr(420, 590, 330, 210, '#e0a868', '#b87a4a', '#96603a') + pyr(860, 604, 480, 308, '#e0a868', '#b87a4a', '#96603a') + shadow(240, 676, 110) + g(camel(t, mouth=.3 * max(0, sin(t * 7))), 240, 676, .42) + g(plane(t), x, y, 1.0, rot=-20 * ez(a, .5, 1.6)) + ''.join(shadow(X, 684, 50) + g(person(t + i, 0, (150 + 22 * sin(t * 8 + i), -14), **TO[i + 1]), X, 684, .9) for i, X in enumerate((520, 620)))); T(im, 'לְהִתְרָאוֹת!', 640, 100, 84, ez(a, .1, .7)); return im
Z = .35
SHOTS = [(0, y_title), (at(201, 0) - .3, y_map), (at(201, 2) - Z, y_what), (at(201, 3) - Z, y_pyramid), (at(202, 0) - .4, y_clock), (at(202, 1) - Z, y_people), (at(202, 3) - Z, y_nile), (at(202, 4) - Z, y_king), (at(203, 0) - .4, y_scribe), (at(203, 1) - Z, y_letters), (at(203, 2) - Z, y_alive), (at(203, 3) - Z, y_wall), (at(204, 0) - .4, y_tomb), (at(204, 1) - Z, y_cut), (at(204, 2) - Z, y_drag), (at(204, 3) - Z, y_build), (at(205, 0) - .4, y_forty), (at(205, 1) - Z, y_tallest), (at(206, 0) - .4, y_who), (at(206, 1) - Z, y_sphinx), (at(206, 2) - Z, y_carve), (at(207, 0) - .4, y_open), (at(207, 1) - Z, y_cruel), (at(207, 2) - Z, y_hard), (at(207, 3) - Z, y_city), (at(207, 4) - Z, y_whatnext), (at(207, 5) - Z, y_free), (at(208, 0) - .4, y_ocean), (at(208, 1) - Z, y_maya), (at(208, 2) - Z, y_temple), (at(208, 3) - Z, y_glyphs), (at(209, 0) - .4, y_today), (at(209, 1) - Z, y_visit), (at(209, 2) - Z, y_you), (at(209, 3) - Z, y_bye)]
# ---- pictures for the page. The game's board is 1000 x 1300; js/build.js holds the same numbers.
SW, SH, BASE = 190, 176, 930
def stone_picture(n, i):
    f = hexmix(SL, SD, (.0, .22, .1, .3, .16, .06, .26)[i]); return alone(SW, SH, f'<rect x="3" y="3" width="184" height="170" rx="10" fill="{f}" stroke="{SK}" stroke-width="5"/><path d="M12 162V14H178" stroke="#fff3d6" stroke-width="6" fill="none" {OUT} opacity=".8"/><path d="M16 166H180V18" stroke="{SK}" stroke-width="6" fill="none" {OUT} opacity=".45"/>' + g(sign(n, '#7a4a18', 8), 95, 89, 1.12))
def cap_picture():
    """What turns four rows of blocks into a smooth pyramid: a wedge on each side of every row, and the tip."""
    b = ''
    for r in range(4):
        top, low, l, e = BASE - (r + 1) * SH, BASE - r * SH, 120 + 95 * r, 880 - 95 * r
        b += f'<path d="M{l} {top}V{low}H{l-95}Z" fill="{SL}" stroke="{SK}" stroke-width="4" stroke-linejoin="round"/><path d="M{e} {top}V{low}H{e+95}Z" fill="{SD}" stroke="{SK}" stroke-width="4" stroke-linejoin="round"/>'
    return alone(1000, 1300, b + f'<path d="M500 50L405 226H595Z" fill="#ffd35a" stroke="{SK}" stroke-width="4" stroke-linejoin="round"/><path d="M500 50L530 226H595Z" fill="#e9ae2f"/>')
def art():
    A = HERE + '/../../assets/'; t = 1.0; loaf = lambda x, y, s=1.: g('<path d="M-34 0C-44 -34 -22 -52 0 -52S44 -34 34 0Z" fill="#d9964a"/><path d="M-16 -40L-8 -24M2 -46L8 -28M20 -38L22 -22" stroke="#fbe3b0" stroke-width="5" stroke-linecap="round"/>', x, y, s)
    oven = '<path d="M-110 0V-70C-110 -170 110 -170 110 -70V0Z" fill="#c8794a"/><path d="M-50 0V-46C-50 -92 50 -92 50 -46V0Z" fill="#5a2f1d"/><path d="M-32 0C-36 -30 -12 -36 -10 -58C10 -44 30 -34 30 0Z" fill="#f7a62e"/><path d="M-14 0C-16 -18 0 -20 0 -34C12 -24 16 -16 14 0Z" fill="#ffe08a"/>'
    crown = '<path d="M-44 0L-52 -46L-22 -22L0 -58L22 -22L52 -46L44 0Z" fill="#ffc93f" stroke="#c98a1c" stroke-width="5" stroke-linejoin="round"/>'; house = '<path d="M-44 0V-54H44V0Z" fill="#fff3d6"/><path d="M-56 -54L0 -98L56 -54Z" fill="#c8553d"/><path d="M-12 0V-32H12V0Z" fill="#8a5a2e"/>'
    P = {'pyramids': doc(1200, 800, 'giza', pyr(230, 600, 400, 254) + pyr(640, 640, 720, 458) + shadow(800, 736, 260) + g(sphinx(t), 810, 734, .88) + shadow(260, 744, 110) + g(camel(t), 260, 744, .42), 60),
         'pyramids-ground': alone(1000, 1300, '<path d="M0 640C180 590 330 660 520 630S860 590 1000 640V1300H0Z" fill="#f3d592"/><path d="M0 760C260 720 520 800 1000 730V1300H0Z" fill="#eec981"/><path d="M0 880C300 850 700 900 1000 860V1300H0Z" fill="#e4b96b"/>'),
         'pyramids-sun': alone(240, 240, '<circle cx="120" cy="120" r="112" fill="#ffe9a3" opacity=".7"/>' + ''.join(f'<path d="M120 24V6" stroke="#ffc93f" stroke-width="12" stroke-linecap="round" transform="rotate({i*30} 120 120)"/>' for i in range(12)) + '<circle cx="120" cy="120" r="74" fill="#ffc93f"/>'),
         'pyramids-sphinx': alone(700, 320, g(sphinx(t), 352, 318)), 'pyramids-sphinx-wink': alone(700, 320, g(sphinx(t, 1.), 352, 318)), 'pyramids-cap': cap_picture(),
         **{f'pyramids-stone-{n}': stone_picture(n, i) for i, n in enumerate(SIGNS)},
         'fact-pyramids-tomb': doc(800, 600, 'giza', pyr(400, 520, 700, 444) + '<path d="M320 350L400 304L480 350V440H320Z" fill="#5a3f2a"/>' + g('<path d="M-56 0V-26C-56 -34 -40 -40 -26 -38C-10 -46 30 -42 50 -34C60 -30 60 0 56 0Z" fill="#f2b632"/><path d="M-20 -40V0M6 -42V0M30 -39V0" stroke="#2f6fb0" stroke-width="6"/><circle cx="-42" cy="-24" r="8" fill="#b9794a"/><path d="M-62 0H62V8H-62Z" fill="#c98f4e"/>', 400, 428, 1.15), 130),
         'fact-pyramids-tallest': doc(800, 600, 'giza', pyr(400, 530, 640, 406) + g(crown, 400, 120, 1.05) + g(house, 100, 566, .95) + g(house, 706, 566, 1.05), 130),
         'fact-pyramids-hieroglyphs': doc(800, 600, 'wall', ''.join(g(sign(n, c), x, y, 1.35) for n, c, x, y in (('bird', '#c8553d', 400, 130), ('eye', '#2f6fb0', 570, 130), ('snake', '#3f8f4b', 712, 130), ('water', '#2f86b5', 480, 300), ('sun', '#c98a1c', 650, 300))) + scribe(0.5, 190, 560, 2.0), 100),
         'fact-pyramids-sphinx': doc(800, 600, 'giza', pyr(170, 440, 300, 190) + shadow(400, 548, 360) + g(sphinx(t), 410, 545, 1.18), 130),
         'fact-pyramids-workers': doc(800, 600, 'village', shadow(570, 560, 130) + g(oven, 570, 560, 1.35) + ''.join(shadow(x, 566, 70) + g(person(t, 0, a, **EG[i]), x, 566, 1.7) + loaf(x + d, 566 - 168, 1.05) for i, x, a, d in ((0, 130, (84, 72), 92), (2, 320, (84, 72), 92))), 130),
         'fact-pyramids-maya': doc(800, 600, 'jungle', maya(400, 545, 1.04, 9) + g(bird(t, KIN[3], k=.8), 660, 130, .42, -1) + shadow(92, 566, 50) + g(person(t, 0, (150, 10), cloth='#fff3d6', trim='#3f8f4b', skin='#b5713f'), 92, 566, 1.15), 130)}
    for n, s in P.items(): open(A + n + '.svg', 'w').write(s)
    c = 5; sh = Image.new('RGB', (c * 384, 4 * 300), '#88aacc')
    for i, (n, s) in enumerate(P.items()):
        w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); W_ = min(376, 292 * w // h); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W_, output_height=W_ * h // w))).convert('RGBA'); sh.paste(im, (i % c * 384, i // c * 300), im)
    sh.save('out/pyramids-art.png')
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__':
    if sys.argv[1] == 'art': art()
    else: world(); atlantic(); film.main(still, raw, END, 'pyramids')
