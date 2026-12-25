#!/usr/bin/env python3.11
"""The film about the continents that were once one. Every frame is a pure function of time.
Run from video-work/: python3.11 ../tools/film/continents.py sheet 2,10,30   or   render   or   art

The map is not a drawing. Today's coastlines (Natural Earth, 1:50m) are cut into rigid blocks and turned about
poles on the globe, so today's map is exact and the past is today's coastlines moved back. Real coasts also changed
over time, which is why every picture of the past carries the words "a map for illustration".
"""
import json, os, sys
from functools import lru_cache
import numpy as np
from pyramids import *        # the people, and through them the helpers of all the earlier films
import film
from continents_timeline import START, END, at
from PIL import Image, ImageDraw, ImageFilter

# ---- 1. The blocks. A piece of the game may hold several blocks; each block turns as one rigid body.
PIECES = ('north', 'south', 'africa', 'eurasia', 'india', 'antarctica', 'australia')
BLOCKS = dict(EU='eurasia', NA='north', GR='north', SA='south', AF='africa', MD='africa', IN='india', AN='antarctica', AU='australia', NZ='australia', YOUNG='')     # YOUNG: islands of volcanoes that were not there yet
CUTS = {    # lines from sea to sea: the isthmus of Panama, the Taurus and Zagros mountains, and the edge of the Himalaya
    'panama': [(-79.5, 10.5), (-77.6, 8.9), (-77.3, 8.1), (-78.2, 6.6)],
    'arabia': [(34.6, 36.2), (36.6, 36.9), (39.5, 37.4), (43, 37), (46, 33.6), (48.2, 31), (48.7, 29.2)],
    'india': [(64.5, 24.2), (66.8, 25.6), (68, 28.5), (70, 32), (71.8, 34.4), (74.2, 34.6), (77, 32.4), (80, 30.4), (84, 28.7), (88, 27.7), (92, 27.6), (95.3, 27.8), (95.2, 26), (94, 23.6), (92.8, 21), (91.2, 20)]}

def area(r): x, y = np.asarray(r, float).T; return .5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))
def split(ring, cut):
    """Cut a ring in two along a line that starts and ends outside it. Only the longest stretch over land cuts."""
    r = np.asarray(ring, float)
    if np.allclose(r[0], r[-1]): r = r[:-1]
    n = len(r); a, b = r, np.roll(r, -1, 0); hits = []; along = 0.
    for p, q in zip(np.asarray(cut[:-1], float), np.asarray(cut[1:], float)):
        d = q - p; e = b - a; den = d[0] * e[:, 1] - d[1] * e[:, 0]; den = np.where(abs(den) < 1e-12, 1e-12, den); w = a - p
        u = (w[:, 0] * e[:, 1] - w[:, 1] * e[:, 0]) / den; v = (w[:, 0] * d[1] - w[:, 1] * d[0]) / den; L = float(np.hypot(*d))
        for i in np.nonzero((u >= 0) & (u < 1) & (v >= 0) & (v < 1))[0]: hits.append((along + u[i] * L, i + v[i], tuple(p + u[i] * d)))
        along += L
    hits.sort(); assert len(hits) % 2 == 0 and hits, len(hits)
    s, e = max(zip(hits[::2], hits[1::2]), key=lambda h: h[1][0] - h[0][0])
    dist = np.r_[0, np.cumsum(np.hypot(*np.diff(np.asarray(cut, float), axis=0).T))]
    mid = [tuple(c) for c, l in zip(cut, dist) if s[0] < l < e[0]]; walk = lambda i, j: [tuple(r[k % n]) for k in range(int(i) + 1, int(j) + 1 + (n if j < i else 0))]
    return [e[2]] + walk(e[1], s[1]) + [s[2]] + mid, [s[2]] + walk(s[1], e[1]) + [e[2]] + mid[::-1]

@lru_cache(None)
def blocks():
    """{block: [rings of longitude and latitude]}. The first ring of a block is its mainland."""
    rings = []
    for f in json.load(open('map/land50.json'))['features']:
        c = f['geometry']['coordinates']
        for p in ([c] if f['geometry']['type'] == 'Polygon' else c): rings.append(np.asarray(p[0], float))
    rings.sort(key=lambda r: -abs(area(r))); B = {k: [] for k in BLOCKS}
    for r in rings:
        x, y = r.mean(0); A = abs(area(r))
        if -25 < x < -13 and 63 < y < 67.5 or x < -150 and y < 25 or -40 < x < -12 and 12 < y < 41 or 45 < x < 80 and y < -45 or x < -88 and -3 < y < 3 or 54.8 < x < 60 and -22 < y < -18 or x > 163 and -23 < y < 12 or x < -165 and y < 0:
            if A < 40: B['YOUNG'].append(r); continue
        if len(r) > 9000 and x > 0:
            one, two = split(r, CUTS['arabia']); af, eu = sorted((one, two), key=lambda q: np.mean([p[1] for p in q])); one, two = split(eu, CUTS['india'])
            ind, eu = sorted((one, two), key=lambda q: abs(area(q))); B['AF'].insert(0, np.array(af)); B['EU'].insert(0, np.array(eu)); B['IN'].insert(0, np.array(ind))
        elif len(r) > 9000: so, no = sorted(split(r, CUTS['panama']), key=lambda q: np.mean([p[1] for p in q])); B['SA'].insert(0, np.array(so)); B['NA'].insert(0, np.array(no))
        elif y < -60: B['AN'].append(r)
        elif x < -169 and y > 60: B['EU'].append(r + (360, 0))
        elif -74 < x < -10 and 59.5 < y < 84 and A > 100: B['GR'].append(r)
        elif -170 <= x < -52 and y > 12 or x < -168 and y > 50: B['NA'].append(r)
        elif -92 < x < -30 and y <= 12: B['SA'].append(r)
        elif 43 < x < 50.6 and -26 < y < -11 and A > 5: B['MD'].append(r)
        elif 79 < x < 82.5 and 5 < y < 10: B['IN'].append(r)
        elif x > 165 and y < -30: B['NZ'].append(r)
        elif x > 110 and y < -10 or x > 129.5 and y < 0 or x > 150 and y < 5: B['AU'].append(r)
        elif x < 58 and y < 20 or -32 < x < -8 and y < 41: B['AF'].append(r)
        else: B['EU'].append(r)
    return B

# ---- 2. The motion: (parent, pole latitude, pole longitude, angle that closes the ocean, [(million years ago, how closed)])
MOVES = {
    'ALL': (None, 90., 0, -24., [(190, 1), (40, 0)]), 'AF': ('ALL', 0, 4., -36., [(190, 1), (30, 0)]),    # the whole world turns a little, so that the past also fits the page
    'YOUNG': (None, 0, 0, 0, [(0, 0)]), 'NZ': ('AU', 90., 0, -15., [(85, 1), (55, 0)]),
    'NA': ('AF', 66.95, -12.02, 75.55, [(190, 1), (0, 0)]),
    'EU': ('NA', 88., 27.7, -38., [(110, 1), (0, 0)]),
    'GR': ('NA', 70.5, -94.4, -17.8, [(90, 1), (35, 0)]),
    'SA': ('AF', 43.9, -30.6, 57., [(135, 1), (0, 0)]),
    'AN': ('AF', -7.78, -31.42, 58., [(170, 1), (0, 0)]),
    'MD': ('AF', -3.4, -81.7, 19.7, [(165, 1), (120, 0)]),
    'IN': ('AN', -4.44, 16.74, -89.5, [(132, 1), (85, .72), (50, .2), (0, 0)]),
    'AU': ('AN', 1., 37.7, -31., [(95, 1), (48, .82), (0, 0)])}
PANGAEA = 220.

def unit(lon, lat): lon, lat = np.radians(lon), np.radians(lat); return np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], -1)
def turn(lat, lon, deg):
    k = unit(lon, lat); c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg)); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); return np.eye(3) * c + s * K + (1 - c) * np.outer(k, k)
def closed(steps, age): a, v = zip(*sorted(steps)); return float(np.interp(age, a, v))
def pose(b, age, own=None):
    """own: {block: how closed}, to move one block by itself. The matrix that takes today's place of a block to its place `age` million years ago. Africa hardly moves, so a child can hold on to it."""
    up, lat, lon, deg, steps = MOVES[b]; return (pose(up, age, own) if up else np.eye(3)) @ turn(lat, lon, deg * (own[b] if own and b in own else closed(steps, age)))

# ---- 3. The projection (Robinson), in map units: x -180..180 from the middle meridian, y -90..90
LON0 = 11.
RX = np.array([1, .9986, .9954, .99, .9822, .973, .96, .9427, .9216, .8962, .8679, .835, .7986, .7597, .7186, .6732, .6213, .5722, .5322]); RY = np.array([0, .062, .124, .186, .248, .31, .372, .434, .4958, .5571, .6176, .6769, .7346, .7903, .8435, .8936, .9394, .9761, 1])
FIVE = np.arange(0, 91, 5.); TALL = 1.3523 / .8487 / np.pi * 180     # half the height of the map in the same units
def project(lon, lat): l = (np.asarray(lon) - LON0 + 180) % 360 - 180; return l * np.interp(np.abs(lat), FIVE, RX), np.sign(lat) * np.interp(np.abs(lat), FIVE, RY) * TALL
def unproject(x, y): a = np.interp(np.abs(y) / TALL, RY, FIVE); return x / np.interp(a, FIVE, RX) + LON0, a * np.sign(y)

# ---- 4. Painting: every pixel asks each block "were you here?", so no outline has to be cut at the map's edge
RES, BIG = 10, 2        # samples per degree in the stored masks, and how much larger they are drawn before shrinking
@lru_cache(None)
def masks():
    out = {}
    for k, rs in blocks().items():
        im = Image.new('L', (360 * RES * BIG, 180 * RES * BIG)); d = ImageDraw.Draw(im)
        for r in rs:
            for s in (0, -360, 360):
                if r[:, 0].max() + s > -180 and r[:, 0].min() + s < 180: d.polygon([((x + s + 180) * RES * BIG, (90 - y) * RES * BIG) for x, y in r], fill=255)
        im = im.resize((360 * RES, 180 * RES), Image.BOX); v = np.concatenate([unit(r[:, 0], r[:, 1]) for r in rs]); m = v.mean(0) if k != 'AN' else np.array([0, 0, -1.]); m /= np.linalg.norm(m)
        out[k] = (np.asarray(im), m, float(np.degrees(np.arccos((v @ m).min()))) + 2.5)
    return out
HUE = dict(north='#f09a4a', south='#7cbf5a', africa='#f3c74a', eurasia='#c58fd0', india='#e8655f', antarctica='#f4f9fc', australia='#3fb39d')
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
SEA_, SHORE, PAPER = rgb('#76c1e4'), rgb('#a9dbef'), rgb('#fff4dc')
@lru_cache(8)
def grid(cx, cy, z, w, h):
    """z: how many times the whole map (360 units wide in w pixels) is enlarged about map point cx, cy."""
    k = 360 / (w * z); x, y = np.meshgrid((np.arange(w) + .5 - w / 2) * k + cx, -(np.arange(h) + .5 - h / 2) * k + cy); lon, lat = unproject(x, y); ok = (abs(y) <= TALL) & (abs(lon - LON0) <= 180)
    return unit(lon, np.clip(lat, -90, 90)).astype(np.float32), ok
def sample(m, v):
    lon = (np.degrees(np.arctan2(v[:, 1], v[:, 0])) + 180) * RES - .5; lat = (90 - np.degrees(np.arcsin(np.clip(v[:, 2], -1, 1)))) * RES - .5; x0 = np.floor(lon).astype(np.int32); y0 = np.floor(lat).astype(np.int32); fx, fy = lon - x0, lat - y0; W_, H_ = 360 * RES, 180 * RES
    p = lambda i, j: m[np.clip(y0 + j, 0, H_ - 1), (x0 + i) % W_]; return ((p(0, 0) * (1 - fx) + p(1, 0) * fx) * (1 - fy) + (p(0, 1) * (1 - fx) + p(1, 1) * fx) * fy) / 255
def paint(age, cx=0., cy=0., z=1., w=1280, h=720, own=None, glow=None, dim=None):
    """The map at one moment. own: see pose; glow: {piece: 0..1}; dim: {piece: 0..1} towards grey."""
    V, ok = grid(cx, cy, z, w, h); im = np.empty((h, w, 3), np.float32); im[:] = SEA_; land = np.zeros((h, w), np.float32); layers = []
    for b, (m, mid, rad) in masks().items():
        if b == 'YOUNG' and age > 12: continue
        P = pose(b, age, own).astype(np.float32); near = ok & (V @ (P @ mid.astype(np.float32)) > np.cos(np.radians(min(rad, 179))))
        if not near.any(): continue
        a = np.zeros((h, w), np.float32); a[near] = sample(m, V[near] @ P); layers.append((b, a)); land = np.maximum(land, a)
    r = max(2, 5 * z * w / 1280); L = Image.fromarray((land * 255).astype(np.uint8)); halo = np.asarray(L.filter(ImageFilter.GaussianBlur(r)), np.float32)[..., None] / 255; im += (SHORE - SEA_) * np.clip(halo * 2.6, 0, 1)
    for b, a in layers:
        p = BLOCKS[b] or 'eurasia'; c = rgb(HUE[p]); g_ = (glow or {}).get(p, 0); q = (dim or {}).get(p, 0); c = c + (np.array([236, 230, 214], np.float32) - c) * q; soft = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r * .8)), np.float32) / 255
        edge = np.clip((1 - soft) * 1.5, 0, 1)[..., None]; col = c * (1 - .26 * edge); 
        if g_: col = col + (np.array([255, 250, 200], np.float32) - col) * (.45 * g_ * (.35 + edge))
        im += (col - im) * a[..., None]
    if not ok.all():
        o = np.asarray(Image.fromarray((ok * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)), np.float32)[..., None] / 255; im = PAPER + (im - PAPER) * o
    return Image.fromarray(np.clip(im, 0, 255).astype(np.uint8))

def spot(lon, lat, b=None, age=0., v=(0., 0., 1.), own=None, w=1280, h=720):
    """Where a place of today is on the page, after its block has moved. v: cx, cy, z of the view."""
    if b: q = pose(b, age, own) @ unit(lon, lat); lon, lat = np.degrees(np.arctan2(q[1], q[0])), np.degrees(np.arcsin(np.clip(q[2], -1, 1)))
    x, y = project(lon, lat); k = w * v[2] / 360; return float((x - v[0]) * k + w / 2), float((v[1] - y) * k + h / 2)
@lru_cache(4)
def ball(R):
    y, x = np.mgrid[-R - 3:R + 4, -R - 3:R + 4].astype(np.float32) / R; r2 = x * x + y * y; inn = r2 < 1; z = np.sqrt(np.clip(1 - r2, 0, 1)); return np.stack([z, x, -y], -1), inn, np.clip((1 - np.sqrt(r2)) * R + .5, 0, 1)
def globe(im, cx, cy, R, lon, lat=12., age=0., o=1.):
    """The round Earth seen from above lon, lat, pasted into im."""
    V, inn, al = ball(int(R)); view_ = (turn(90, 0, lon) @ turn(0, -90. + 0, 0) @ turn(0, 90, -lat)).astype(np.float32); v = V @ view_.T; c = np.empty(V.shape, np.float32); c[:] = SEA_; near = np.zeros(inn.shape, np.float32); L = []
    for b, (m, mid, rad) in masks().items():
        if b == 'YOUNG' and age > 12: continue
        a = np.zeros(inn.shape, np.float32); a[inn] = sample(m, v[inn] @ pose(b, age).astype(np.float32)); L.append((b, a)); near = np.maximum(near, a)
    halo = np.asarray(Image.fromarray((near * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(R / 60)), np.float32)[..., None] / 255; c += (SHORE - SEA_) * np.clip(halo * 2.6, 0, 1)
    for b, a in L: c += (rgb(HUE[BLOCKS[b] or 'eurasia']) - c) * a[..., None]
    lit = np.clip(V @ np.array([.72, -.42, .55], np.float32), 0, 1); c = c * (.66 + .34 * lit[..., None] ** .7); im.paste(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)), (int(cx - V.shape[1] / 2), int(cy - V.shape[0] / 2)), Image.fromarray((al * 255 * o).astype(np.uint8))); return im
def smile(cx, cy, R, t, wink=0.):
    """A face for the globe: eyes, cheeks and a smile."""
    k = R / 200; bl = 0.12 if (t % 3.7) < .14 else 1.; e = lambda x, s: f'<ellipse cx="{x}" cy="-22" rx="21" ry="{25*s:.1f}" fill="#fff"/><circle cx="{x+4*sin(t*.9):.1f}" cy="-19" r="{12*min(1,s+.1):.1f}" fill="{K}"/><circle cx="{x+5}" cy="-25" r="{4*s:.1f}" fill="#fff"/>'
    return g(e(-52, bl) + e(52, max(.1, bl * (1 - wink))) + '<ellipse cx="-92" cy="26" rx="20" ry="12" fill="#ff9d8a" opacity=".75"/><ellipse cx="92" cy="26" rx="20" ry="12" fill="#ff9d8a" opacity=".75"/>' + f'<path d="M-44 34C-26 {74+5*sin(t*3):.0f} 26 {74+5*sin(t*3):.0f} 44 34Z" fill="#8a2f3a" stroke="{K}" stroke-width="5" stroke-linejoin="round"/><path d="M-24 55C-10 48 10 48 24 55C12 66 -12 66 -24 55Z" fill="#ff8b8b"/>', cx, cy, k)

# ---- 5. Drawings of this film. Figures face right.
def over(im, b):      # like film.over, but a drawing that fills the page has no transparency, and that must not matter
    p = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{b}</svg>'.encode()))).convert('RGBA'); im.paste(p, (0, 0), p); return im
KID = [dict(look='girl', cloth='#e8655f', trim='#4c6fb3', hair='#5a3420', skin='#e0a878'), dict(look='today', cloth='#3fb39d', trim='#5b4a86', hair='#2a1c18', skin='#c98d5e'), dict(look='girl', cloth='#f2b632', trim='#7a4f9a', hair='#1f1613', skin='#8a5a3a'), dict(look='today', cloth='#5b9bd5', trim='#8a5a3a', hair='#c98a3c', skin='#f0c39a')]
_person = person
def person(t, walk=0., arms=(12, -12), **kw):
    """The people of the pyramids film, with whole trousers and shoes for standing still."""
    c = kw.get('trim', '#2f7fa8'); wear = f'<path d="M-22 -62H22L23 -9H2L0 -42L-2 -9H-23Z" fill="{c}"/><path d="M-26 2C-26 -14 2 -14 4 2ZM-1 2C1 -14 27 -14 31 2Z" fill="#4a3428"/>'; hat = f'<path d="M-34 -138C-37 -190 37 -190 34 -138C24 -164 -24 -164 -34 -138Z" fill="{kw.get("hair")}"/>' * (kw.get('look') == 'girl'); kw['extra'] = hat + wear * (not walk) + kw.get('extra', ''); return _person(t, walk, arms, **kw)
CAP = 'מַפָּה לְהַמְחָשָׁה'
def note(im, o=1., x=1122, y=688): put(im, CAP, x, y, 24, o, '#6d4527', '#fff8ea', 6); return im
def tag(im, s, x, y, size=44, o=1., c='#6d4527'): put(im, s, x, y, size, o, c, '#ffffff', 9); return im
def runner(t, walk=0., c='#d98a4a', d='#a8602c'):
    """A small early dinosaur on two legs, about 200 tall."""
    a = walk * 2 * pi; L = lambda p, col: f'<path d="M-6 -86L{-6+20*sin(a+p):.0f} -44L{-14+34*sin(a+p):.0f} {-4-max(0,cos(a+p))*14*(walk>0):.0f}l20 2" stroke="{col}" stroke-width="13" fill="none" {OUT}/>'
    w = 8 * sin(t * 3); return L(pi, d) + f'<path d="M-190 {-118+w:.0f}C-120 -112 -70 -122 -40 -124C-10 -130 20 -130 34 -146C48 -166 52 -186 70 -196C92 -206 124 -196 134 -184C138 -174 118 -170 100 -170C86 -168 84 -150 74 -124C62 -92 20 -70 -16 -74C-60 -78 -110 -100 -190 {-118+w:.0f}Z" fill="{c}"/><path d="M-20 -78C10 -72 48 -90 62 -118C44 -100 10 -92 -20 -78Z" fill="#f5cf9a"/><path d="M-110 -112l8 -12 8 12 8 -14 9 13 9 -15 9 14" stroke="{d}" stroke-width="5" fill="none"/>' + L(0, c) + f'<path d="M50 -112l20 14 -4 12" stroke="{d}" stroke-width="8" fill="none" {OUT}/>' + eyes(92, -184, 7, t) + f'<path d="M104 -174C114 -170 124 -174 130 -180" stroke="{K}" stroke-width="3" fill="none"/>'
def possum(t, wave_=0.):
    """A small early pouched animal, about 120 tall, standing on its hind legs; its raised arm waves."""
    b, d, l = '#b98a5e', '#8a6240', '#f0d8b4'; r = -132 + 24 * sin(t * 8)
    return f'<path d="M-24 -10C-70 0 -108 -14 -112 -46C-114 -66 -94 -70 -92 -54" stroke="{d}" stroke-width="10" fill="none" {OUT}/><path d="M-24 0C-46 -18 -40 -66 -12 -78C16 -82 32 -50 28 0Z" fill="{b}"/><path d="M-10 -4C-14 -34 4 -56 20 -50C28 -30 26 -14 24 -4Z" fill="{l}"/><path d="M-6 -24C2 -14 16 -14 23 -24" stroke="{d}" stroke-width="4" fill="none"/><ellipse cx="6" cy="-2" rx="26" ry="8" fill="{d}"/>' + g(f'<path d="M0 0L30 0" stroke="{b}" stroke-width="11" {OUT}/><circle cx="32" r="7" fill="{l}"/>', 14, -62, rot=40) + (g(f'<path d="M0 0L44 0" stroke="{b}" stroke-width="12" {OUT}/><circle cx="47" r="8" fill="{l}"/>', -20, -60, rot=r) if wave_ else '') + f'<circle cx="-16" cy="-122" r="15" fill="{d}"/><circle cx="-16" cy="-122" r="8" fill="#f2b9a8"/><circle cx="16" cy="-124" r="15" fill="{d}"/><circle cx="16" cy="-124" r="8" fill="#f2b9a8"/><path d="M-30 -92C-32 -122 24 -126 34 -102C44 -96 56 -92 60 -86C56 -74 30 -66 6 -68C-14 -68 -28 -76 -30 -92Z" fill="{b}"/><path d="M4 -70C24 -66 52 -74 60 -86C44 -88 20 -84 4 -70Z" fill="{l}"/><circle cx="60" cy="-87" r="6" fill="{K}"/>' + eyes(20, -98, 6.5, t)
def meso(t, c='#6fae8f', d='#3f7f68'):
    """Mesosaurus, a slim reptile that lived in the water, about 440 long."""
    s = lambda x: 12 * sin(t * 4 - x / 60); top = [(x, s(x) - 24 * math.exp(-((x - 20) / 95) ** 2) - 5) for x in range(-220, 111, 22)]; bot = [(x, s(x) + 24 * math.exp(-((x - 20) / 95) ** 2) + 5) for x in range(110, -221, -22)]; paddle = lambda x, a, col: g(f'<path d="M-7 0C-14 26 -26 40 -34 52L-18 54L-10 58L0 54C6 36 8 16 7 0Z" fill="{col}"/>', x, s(x) + 12, rot=a + 16 * sin(t * 4 + x)); y = s(110)
    return paddle(-40, 18, d) + paddle(70, 8, d) + '<path d="M' + 'L'.join(f'{x} {v:.1f}' for x, v in top + bot) + f'Z" fill="{c}" stroke="{c}" stroke-width="8" {OUT}/>' + ''.join(f'<path d="M{x} {s(x)-18*math.exp(-((x-20)/95)**2):.1f}v{12+22*math.exp(-((x-20)/95)**2):.1f}" stroke="{d}" stroke-width="5" stroke-linecap="round" opacity=".55"/>' for x in range(-160, 90, 24)) + paddle(-20, 4, c) + paddle(86, -6, c) + g(f'<path d="M-14 -13C6 -24 26 -18 40 -8L112 0C116 4 112 8 106 8L36 12C16 18 -4 16 -14 12Z" fill="{c}"/><path d="M34 4L108 4" stroke="{K}" stroke-width="3"/><path d="M44 4l3 6 4 -6 4 6 4 -6 4 6 4 -6 4 6 4 -6 4 6 4 -6" stroke="#fff" stroke-width="2.5" fill="none"/>' + eyes(16, -8, 6, t), 112, y)
def fossil(c='#5a4330'):
    """The same animal as bones in a stone, about 440 long."""
    y = lambda x: 26 * sin(x / 78); r = lambda x: 40 * math.exp(-((x - 20) / 62) ** 2)
    leg_ = lambda x, k: f'<path d="M{x} {y(x)+k*8:.0f}l-14 {k*34}l-12 {k*18}m0 0l-14 {k*4}m14 {-k*4}l-10 {k*12}m10 {-k*12}l0 {k*14}" stroke="{c}" stroke-width="6" fill="none" {OUT}/>'
    return '<path d="M' + 'L'.join(f'{x} {y(x):.1f}' for x in range(-220, 121, 10)) + f'" stroke="{c}" stroke-width="9" stroke-dasharray="9 5" fill="none"/>' + ''.join(f'<path d="M{x} {y(x):.0f}q-12 {k*r(x)*.5:.0f} -4 {k*r(x):.0f}" stroke="{c}" stroke-width="5" fill="none" stroke-linecap="round"/>' for x in range(-40, 85, 13) for k in (1, -1)) + leg_(-52, 1) + leg_(-52, -1) + leg_(88, 1) + leg_(88, -1) + g(f'<path d="M-6 -16C14 -24 30 -16 40 -8L118 -2V4L40 12C26 20 8 18 -6 14Z" fill="none" stroke="{c}" stroke-width="6" {OUT}/><circle cx="18" cy="-3" r="7" fill="none" stroke="{c}" stroke-width="5"/><path d="M50 2l4 6 5 -6 5 6 5 -6 5 6 5 -6 5 6 5 -6" stroke="{c}" stroke-width="3" fill="none"/>', 126, y(126))
def slab(x, y, s=1., rot=0.): return g('<path d="M-290 -96L-240 -128L-60 -120L120 -134L284 -108L306 20L270 112L60 128L-180 118L-296 84Z" fill="#c9a877"/><path d="M-290 -96L-240 -128L-60 -120L120 -134L284 -108L270 -92L110 -114L-60 -102L-232 -110Z" fill="#e2c799"/><path d="M-250 60l60 12M210 -60l50 6M-120 96l70 -4" stroke="#a9875a" stroke-width="5" stroke-linecap="round"/>' + g(fossil(), -30, 4, 1.05), x, y, s, rot=rot)
def loupe(x, y, s=1.): return g(f'<path d="M34 34L92 92" stroke="#7a4b26" stroke-width="20" {OUT}/><circle r="50" fill="#dff3fb" fill-opacity=".45" stroke="#c98a1c" stroke-width="11"/><path d="M-28 -14C-22 -28 -8 -34 6 -32" stroke="#fff" stroke-width="7" fill="none" {OUT}/>', x, y, s)
def wegener(t, arms, extra='', mood=1.): return person(t, 0, arms, skin='#efc7a2', cloth='#6b5a4a', trim='#3f3a48', hair='#4a3423', look='today', mood=mood, extra='<path d="M-8 -114L0 -98L8 -114Z" fill="#fff"/><path d="M0 -106L-5 -76L0 -68L5 -76Z" fill="#b5483a"/><path d="M-19 -112L-4 -84L-6 -58M19 -112L4 -84L6 -58" stroke="#4f4236" stroke-width="4" fill="none"/>' + extra)
def hand(u):
    """A child's finger whose nail grows with u, about 700 long, pointing up."""
    n = 1.5 + 62 * u; return f'<path d="M-104 420C-112 180 -112 -20 -92 -110C-74 -186 74 -186 92 -110C112 -20 112 180 104 420Z" fill="#f0c39a"/><path d="M-92 -110C-74 -186 74 -186 92 -110" stroke="#d9a274" stroke-width="7" fill="none"/><path d="M-60 210C-20 226 20 226 60 210M-56 236C-20 250 20 250 56 236" stroke="#d9a274" stroke-width="7" fill="none" {OUT}/><path d="M-66 -96C-68 -{136+n:.0f} -44 -{160+n:.0f} 0 -{162+n:.0f}S68 -{136+n:.0f} 66 -96Z" fill="#fffaf2" stroke="#d9b08c" stroke-width="5"/><path d="M-66 40C-70 -40 -70 -90 -62 -128C-36 -150 36 -150 62 -128C70 -90 70 -40 66 40C50 74 -50 74 -66 40Z" fill="#fbd3c4" stroke="#d9a274" stroke-width="5"/><path d="M-54 40C-34 18 34 18 54 40C40 62 -40 62 -54 40Z" fill="#fff" opacity=".75"/><path d="M-44 -96C-46 -60 -46 -30 -42 -10" stroke="#fff" stroke-width="9" opacity=".7" fill="none" {OUT}/>'
LAY = ('#8fbf5a', '#d9a765', '#b87a4a', '#d0905a', '#96603a')
def folds(u, snow=0., gap=0.):
    """Two lands seen from the side. gap: sea still between them, u: how far the ground has wrinkled like a carpet."""
    f = lambda x, i: 560 + i * 44 - u * (.94 ** i) * (310 * math.exp(-((x - 640) / 250) ** 2) + 92 * sin((x - 640) / 44 + .3) * math.exp(-((x - 640) / 330) ** 2) + 26 * sin((x - 640) / 21) * math.exp(-((x - 640) / 250) ** 2)); b = ''
    for lo, hi, dx in ((-140, 640, -gap), (640, 1420, gap)):
        xs = [lo + (hi - lo) * k / 90 for k in range(91)]
        for i, c in enumerate(LAY): b += '<path d="M' + 'L'.join(f'{x+dx:.0f} {f(x,i):.0f}' for x in xs) + f'L{hi+dx:.0f} 800H{lo+dx:.0f}Z" fill="{c}"/>'
        if snow > .02:
            top = [(x, f(x, 0)) for x in xs if f(x, 0) < 400]
            if len(top) > 2: b += f'<path opacity="{snow:.2f}" d="M' + 'L'.join(f'{x:.0f} {y-3:.0f}' for x, y in top) + 'L' + 'L'.join(f'{x:.0f} {min(412, y+34+13*(k%2)*2):.0f}' for k, (x, y) in enumerate(top[::-1])) + 'Z" fill="#fff"/>'
    return b
def arrow(x, y, s=1., rot=0., o=1., c='#d2452f'): return g(f'<path d="M-60 -13H14V-40L66 0L14 40V13H-60Z" fill="{c}" stroke="#fff" stroke-width="8" stroke-linejoin="round"/>', x, y, s, rot=rot, o=o)
SKY = lambda a='#8fd0ee', b='#fdf3d6': f'<defs><linearGradient id="k" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="1280" height="720" fill="url(#k)"/>'
blank = lambda c='#fff4dc': Image.new('RGB', (W, H), c)
def lerp(a, b, x): return tuple(mix(p, q, x) for p, q in zip(a, b))
FULL = (0., 0., 1.)

# ---- 6. Shots
def c_title(t):
    im = over(blank(), SKY('#2f3f7a', '#8a6bb0') + ''.join(f'<circle cx="{(i*397)%1280}" cy="{(i*251)%700}" r="{1.5+i%3}" fill="#fff" opacity="{.4+.3*abs(sin(t+i)):.2f}"/>' for i in range(46))); globe(im, 640, 452, 226, 30 - 14 * t, 14, PANGAEA * ez(t, .4, 3.2)); put(im, 'כְּשֶׁכָּל הַיַּבָּשׁוֹת', 640, 72, 66, ez(t, .3, .9)); put(im, 'הָיוּ בְּיַחַד', 640, 158, 66, ez(t, .6, 1.2)); return note(im, ez(t, 1., 1.6))
def c_hello(t):
    im = over(blank('#f6dfb4'), '<path d="M0 610H1280V720H0Z" fill="#c98f5a"/><path d="M0 610H1280" stroke="#a96f3c" stroke-width="8"/><rect x="230" y="50" width="820" height="470" rx="12" fill="#8a5a3a"/>'); m = paint(0, w=780, h=430); im.paste(m, (250, 70)); a = 130 + 22 * sin(t * 8)
    return over(im, ''.join(shadow(x, 690, 56) + g(person(t + i, 0, (a if i % 2 else 12, -a if not i % 2 else -12), **KID[i]), x, 690, 1.35, -1 if x > 640 else 1) for i, x in enumerate((150, 330, 960, 1130))))
V1 = (-26., 2., 1.75)
def c_look(t):
    u = ez(t, at(501, 1), at(501, 2) + .8); return paint(0, *lerp(FULL, V1, u))
def c_two(t):
    a = t - at(501, 2); k = lambda s: ez(a, s, s + .5) * (.7 + .3 * sin(a * 5)); im = paint(0, *V1, glow={'africa': k(.5), 'south': k(1.9)}, dim={p: .75 * ez(a, 0, .8) for p in PIECES if p not in ('africa', 'south')}); tag(im, 'אַפְרִיקָה', *spot(18, 8, v=V1), 46, ez(a, .6, 1.)); tag(im, 'דְּרוֹם אָמֶרִיקָה', *spot(-60, -12, v=V1), 40, ez(a, 2., 2.4)); return im
def c_fit(t):
    a = t - at(501, 3); u = ez(a, .3, 2.5) * (1 - ez(a, 4.3, 6.2)); x, y = spot(-37, -7, 'SA', 0, V1, {'SA': 1.}); im = paint(0, *V1, own={'SA': u}, glow={'africa': u * .8, 'south': u * .8}, dim={p: .75 for p in PIECES if p not in ('africa', 'south')})
    hit = ez(a, 2.5, 2.8) * (1 - ez(a, 3.6, 4.)); im = over(im, ''.join(f'<path d="M{x+30+cos(i*pi/5)*96:.0f} {y+30+sin(i*pi/5)*96:.0f}L{x+30+cos(i*pi/5)*140:.0f} {y+30+sin(i*pi/5)*140:.0f}" stroke="#fff" stroke-width="12" stroke-linecap="round"/>' for i in range(10)) if hit > .5 else ''); return note(im, u)
def c_how(t):
    a = t - at(501, 4); im = paint(0, *V1); im = Image.blend(im, blank('#fff4dc'), .55); q = pop(a, .5); return over(im, g(f'<text x="0" y="60" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="190" fill="#f2b632" stroke="#7a3b10" stroke-width="8">?</text>', 640, 210, max(.01, q), rot=8 * sin(t * 3)) + ''.join(shadow(x, 660, 80) + g(person(t + i, 0, (150, -8), mood=.3, **KID[i]), x, 660, 2.1, f) for i, x, f in ((0, 420, 1), (1, 860, -1))))
def years(im, age, o=1.):
    if age < 3: return im
    n = int(round(age / 10) * 10); put(im, f'לִפְנֵי {n} מִילְיוֹן שָׁנָה', 640, 684, 38, o, '#7a3b10', '#fff8ea', 9); return im
def c_back(t):
    a = PANGAEA * ez(t, at(502, 0) + .1, at(502, 1) + 1.6); im = years(paint(a), a); return note(im, ez(a, 4, 20))
def c_one(t):
    a = t - at(502, 2); v = lerp(FULL, (-10., 0., 1.12), ez(a, 0, 3)); b = .5 + .5 * sin(a * 3.4); return note(paint(PANGAEA, *v, glow={p: .7 * b * ez(a, .2, .8) for p in PIECES}))
def c_name(t):
    a = t - at(502, 3); v = (-10., 0., 1.12); im = paint(PANGAEA, *v); im = over(im, ''.join(shadow(x, 700, 60) + g(wegener(t, (118, 14)) if i == 0 else person(t, 0, (110, 10), look='girl', cloth='#7a4f9a', trim='#3f3a48', hair='#7a3a1c', skin='#d9a274'), x, 700, 1.5, f) for i, x, f in ((0, 120, 1), (1, 1130, -1)))); put(im, 'פַּנְגֵּאָה', 600, 330, int(max(4, 128 * pop(a, 1.3))), ez(a, 1.3, 1.5)); return note(im, 1, 1140, 34)
def c_sea(t):
    a = t - at(502, 4); im = paint(PANGAEA); pts = [(-150, 30), (-120, -20), (-140, -45), (146, 24), (150, -14), (118, -50), (-105, 55), (-95, 5)]; b = ''
    for i, (x, y) in enumerate(pts): X, Y = spot(x + LON0, y); b += g('<path d="M-46 0q15 -14 31 0t31 0t31 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>', X + 9 * sin(t * 1.7 + i), Y, 1, o=.85 * ez(a, .2 + i * .12, .7 + i * .12))
    b += g(fish(t), *spot(-140 + 8 * a + LON0, -30), .9) + g(fish(t + 1, '#ffd15c', '#d99a1f'), *spot(150 - 7 * a + LON0, -36), .9, -1); im = over(im, b); tag(im, 'יָם אֶחָד', 190, 330, 52, ez(a, 1.0, 1.4), '#1d4f7a'); tag(im, 'גָּדוֹל', 1120, 330, 52, ez(a, 1.6, 2.), '#1d4f7a'); return note(im)
def ground(t, far='#e3b877', near='#cf9350'): return SKY('#8fd0ee', '#fdeecb') + '<circle cx="1090" cy="120" r="64" fill="#ffe08a"/>' + f'<path d="M0 470C200 400 420 440 640 410S1080 380 1280 440V720H0Z" fill="{far}"/><path d="M0 560C300 520 700 580 1280 540V720H0Z" fill="{near}"/>'
def c_first(t):
    a = t - at(503, 0); im = over(blank(), ground(t) + fern(90, 600, .9) + fern(1190, 610, 1.1) + shadow(420, 640, 230) + dino(400 + 6 * sin(t), 640, .95) + shadow(860, 660, 120) + g(runner(t, 0), 860 - 30 * (1 - ez(a, 0, 1)), 660, 1.15, -1) + fern(1040, 690, .8) + shadow(1110, 672, 70) + g(runner(t + 1, 0, '#7fae8b', '#4f7f62'), 1110, 672, .62, -1)); return im
VD = (-26., 8., 2.1); PATH = [(26, 6), (10, 8), (-4, 8), (-14, 14)]
def trek(k):
    """Way from Africa over dry land to America: k in 0..1. Points are today's places on their blocks."""
    p = [('AF', 30, 12), ('AF', 14, 10), ('AF', 2, 4), ('SA', -46, -8), ('SA', -58, -12)]; q = [spot(x, y, b, PANGAEA, VD) for b, x, y in p]; j = min(len(q) - 2, int(k * (len(q) - 1))); f = k * (len(q) - 1) - j; return lerp(q[j], q[j + 1], f)
def c_trek(t):
    a = t - at(503, 1); im = paint(PANGAEA, *VD); k = lambda i: cl(ez(a, .2, 5.6) * 1.3 - i * .15); b = ''
    for i in range(26):
        u = i / 26
        if u < k(0): x, y = trek(u); b += f'<ellipse cx="{x+9*(-1)**i:.0f}" cy="{y+20+7*(-1)**i:.0f}" rx="6" ry="4" fill="#7a4b26" opacity=".6"/>'
    for i, fn in ((2, lambda: g(runner(t, t * 1.8 + .4, '#7fae8b', '#4f7f62'), 0, 0, .42, -1)), (1, lambda: g(runner(t, t * 1.8), 0, 0, .55, -1)), (0, lambda: g(dino(0, 0, .5).replace('#7fae5b', '#8a5fa8').replace('#6a9748', '#6d4588'), 0, 0, 1, -1))): x, y = trek(k(i)); b += shadow(x, y + 24, 40) + g(fn(), x, y + 22 - 4 * abs(sin(t * 6 + i)))
    im = over(im, b); tag(im, 'אַפְרִיקָה', *spot(4, 30, 'AF', PANGAEA, VD), 42, ez(a, .2, .6)); tag(im, 'אָמֶרִיקָה', *spot(-60, -25, 'SA', PANGAEA, VD), 42, ez(a, 1.8, 2.3)); return note(im)
def c_dry(t):
    a = t - at(503, 2); w = lambda y, c, s: f'<path d="M0 {y}' + ''.join(f'q40 {-14*(-1)**i} 80 0' for i in range(16)) + f'V720H0Z" fill="{c}" transform="translate({10*sin(t*1.4+s):.0f} 0)"/>'
    return over(blank(), SKY('#8fd0ee', '#fdeecb') + '<path d="M-20 600C200 560 900 548 1300 590V720H-20Z" fill="#e3b877"/>' + ''.join(f'<ellipse cx="{120+i*92}" cy="{640+14*(i%2)}" rx="17" ry="10" fill="#b8854a"/>' for i in range(4)) + shadow(560, 640, 230) + dino(540, 640 - 6 * abs(sin(t * 5)), 1.0) + shadow(950, 652, 120) + g(runner(t, t * 1.2), 950, 652, 1.2) + g(heart(.9), 800, 250 - 16 * a, .8 * pop(a, .5) + .01) + w(696, '#4fa9d6', 0))
def crack(u, seed=0):
    """A jagged crack in the ground, seen from the front; u: how wide it is."""
    L = [(640, 452), (606, 500), (668, 548), (612, 600), (676, 650), (630, 720)]; w = [10, 26, 44, 62, 84, 110]; l = [(x - w_ * u, y) for (x, y), w_ in zip(L, w)]; r_ = [(x + w_ * u, y) for (x, y), w_ in zip(L, w)][::-1]; p = lambda k: 'M' + 'L'.join(f'{640+(x-640)*1+(-k if i < len(L) else k):.0f} {y:.0f}' for i, (x, y) in enumerate(l + r_)) + 'Z'
    return f'<path d="{p(10)}" fill="#5a2f1d"/><path d="{p(0)}" fill="#f7862e"/><path d="{p(-8 * min(1, u * 2))}" fill="#ffd35a"/>' if u > .02 else ''
def c_crack(t):
    a = t - at(504, 0); u = ez(a, .9, 3.4); j = 5 * sin(t * 47) * ez(a, .7, 1.) * (1 - ez(a, 3., 3.6)); return over(blank(), g(ground(t) + crack(u * .8) + fern(150, 610, 1) + shadow(300, 650, 110) + g(runner(t, t * 1.6 * (a > 1.4)), 300 - 90 * ez(a, 1.4, 4), 650, 1., 1 if a < 1.2 else -1) + shadow(1000, 660, 190) + g(dino(0, 0, .78), 1000 + 60 * ez(a, 1.4, 4), 660, 1, -1 if a < 1.2 else 1) + g(puffs(t, 640, 520, 170, 150, .8 * u), 0, 0), j - 13, j * .6 - 8, 1.022))
def c_magma(t):
    a = t - at(504, 1); u = ez(a, 0, 2.4); y = mix(640, 190, u); b = SKY('#f2b27a', '#fde3b4') + '<path d="M0 230H1280V720H0Z" fill="#b87a4a"/><path d="M0 230H1280V290H0Z" fill="#8fbf5a"/><path d="M0 380H1280V470H0Z" fill="#a4683d"/><path d="M0 560H1280V720H0Z" fill="#e8622e"/><path d="M0 610C200 580 400 640 640 600S1080 580 1280 620V720H0Z" fill="#ffb13d"/>'
    n = 20; l = [(640 - mix(120, 26, k / n) - 16 * sin(k * .9 + t * 2), mix(740, y, k / n)) for k in range(n + 1)]; r_ = [(640 + mix(120, 26, k / n) + 16 * sin(k * .8 + t * 2.3), mix(740, y, k / n)) for k in range(n, -1, -1)]; path = lambda d: 'M' + 'L'.join(f'{x+(d if x < 640 else -d):.0f} {v:.0f}' for x, v in l + r_) + 'Z'
    b += f'<path d="{path(-10)}" fill="#7a3520"/><path d="{path(0)}" fill="#f7862e" stroke="#f7862e" stroke-width="8" {OUT}/><path d="{path(15)}" fill="#ffd35a"/>' + ''.join(f'<circle cx="{640+46*sin(i*2.1+t):.0f}" cy="{mix(640, y, ((i*.37+t*.5)%1)):.0f}" r="{5+i%4*2}" fill="#fff3c4" opacity=".8"/>' for i in range(9))
    if u > .8: b += ''.join(f'<circle cx="{640+(i-5)*34*((t*.9+i*.31)%1):.0f}" cy="{215-150*sin(pi*((t*.9+i*.31)%1)):.0f}" r="{7+i%3*3}" fill="{("#ffd35a","#f7862e")[i%2]}"/>' for i in range(11)) + g(puffs(t, 640, 190, 260, 170, .8), 0, 0)
    return over(blank(), b + ''.join(arrow(640 + d * 250, 330, .9, 0 if d > 0 else 180, ez(a, .8, 1.3)) for d in (-1, 1)))
RIFT = [('AF', -7, 35), ('AF', -13, 27), ('AF', -17, 21), ('AF', -18, 14), ('AF', -14, 9), ('SA', -50, 3), ('SA', -60, 10), ('SA', -72, 12), ('SA', -79, 7)]
def rift(age, v, u):
    """The glowing line between the northern lands and the southern ones, drawn along the coasts of the southern side."""
    q = [spot(x, y, b, age, v) for b, x, y in RIFT]; n = max(2, int(u * 40)); z = [lerp(q[int(s)], q[min(len(q) - 1, int(s) + 1)], s % 1) for s in (i / 40 * (len(q) - 1) for i in range(n + 1))]; d = 'M' + 'L'.join(f'{x+(7 if i%2 else -7):.0f} {y+(5 if i%3 else -8):.0f}' for i, (x, y) in enumerate(z)); return ''.join(f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" {OUT} opacity="{o}"/>' for c, w, o in (('#ffcf5a', 30, .45), ('#d2452f', 17, 1), ('#ffb13d', 10, 1), ('#fff3c4', 4, 1)))
VR = (-24., 22., 1.7)
def c_tear(t):
    a = t - at(504, 2); age = 190 - 34 * ez(a, 1.7, 4.4); im = paint(age, *VR); o = 1 - ez(a, 2.6, 4.2); im = over(im, f'<g opacity="{o:.2f}">{rift(age, VR, ez(a, .1, 1.7))}</g>') if o > .02 else im; return note(im)
NORTH, SOUTH = ('north', 'eurasia'), ('south', 'africa', 'india', 'antarctica', 'australia')
def c_parts(t):
    a = t - at(504, 3); b = t - at(504, 4) + .1; age = 156 - 12 * ez(a, 0, 5); v = lerp(VR, (-8., 0., 1.08), ez(a, 0, 1.5)); im = paint(age, *v, glow={**{p: ez(a, .1, .6) * (1 - ez(b, 0, .4)) for p in NORTH}, **{p: ez(b, 0, .5) for p in SOUTH}}); k = 12 * sin(t * 5)
    im = over(im, arrow(*(lambda q: (q[0], q[1] + k))(spot(-40, 40, 'EU', age, v)), 1.1, -90, ez(a, .3, .7))) if a > .3 else im; tag(im, 'צָפוֹן', 640, 60, 50, ez(a, .5, .9)); tag(im, 'דָּרוֹם', 640, 660, 50, ez(b, .3, .7)); return note(im)
VA = (-28., 2., 1.7)
def c_open(t): a = t - at(505, 0); age = 128 - 108 * ez(a, .3, 4.6); return note(years(paint(age, *VA, glow={p: .35 * (1 - ez(a, 1, 2)) for p in ('africa', 'south', 'north')}), age))
def c_atlantic(t):
    a = t - at(505, 1); im = paint(0, *VA); pts = [(-45, 30), (-30, 12), (-20, -12), (-28, -32), (-50, 42)]; b = ''.join(g('<path d="M-46 0q15 -14 31 0t31 0t31 0" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>', spot(x, y, v=VA)[0] + 9 * sin(t * 1.7 + i), spot(x, y, v=VA)[1], .8, o=.8) for i, (x, y) in enumerate(pts)); im = over(im, b); x, y = spot(-31, 20, v=VA); tag(im, 'הָאוֹקְיָנוֹס', x, y, 44, ez(a, .1, .5), '#1d4f7a'); x, y = spot(-23, -20, v=VA); tag(im, 'הָאַטְלַנְטִי', x, y, 44, ez(a, .8, 1.2), '#1d4f7a'); return im
VO = (76., -40., 1.8)
def c_aus(t): a = t - at(505, 2); age = 92 - 78 * ez(a, .3, 4.4); x, y = spot(134, -24, 'AU', age, VO); return note(years(tag(paint(age, *VO, glow={'australia': .25 + .2 * sin(t * 4)}, dim={p: .45 for p in PIECES if p not in ('australia', 'antarctica')}), 'אוֹסְטְרַלְיָה', x, y, 34, ez(a, .4, .8)), age))
VK = (118., -28., 4.2)
def c_rider(t):
    a = t - at(505, 3); w = t - at(505, 4) + .2; v = lerp((112., -34., 2.4), VK, ez(a, 0, 2)); age = 14 * (1 - ez(a, 0, 6)); im = paint(age, *v); x, y = spot(134, -29, 'AU', age, v); k = max(.01, pop(a, 1.3)); im = over(im, shadow(x, y + 4, 64) + g(possum(t, w > 0), x, y, 1.75 * k * v[2] / 4.2)); return note(im)
VI = (60., -6., 1.75)
def c_india(t):
    a = t - at(506, 0); age = 82 - 28 * ez(a, .5, 3.); im = paint(age, *VI, glow={'india': .4 + .3 * sin(t * 6)}, dim={p: .4 for p in PIECES if p not in ('india', 'eurasia')}); x, y = spot(78, 12, 'IN', age, VI)
    im = over(im, ''.join(f'<path d="M{x+(i-1)*34:.0f} {y+78+10*abs(i-1):.0f}v{46+14*sin(t*9+i):.0f}" stroke="#fff" stroke-width="9" stroke-linecap="round" opacity="{.9*ez(a,.6,1.1)*(1-ez(a,2.6,3)):.2f}"/>' for i in range(3)) + g(eyes(-17, 0, 9, t) + eyes(17, 0, 9, t) + f'<path d="M-15 17C-6 29 6 29 15 17" stroke="{K}" stroke-width="5" fill="none" stroke-linecap="round"/>', *spot(78.5, 23.5, 'IN', age, VI), 1.15)); tag(im, 'הוֹדוּ', x + 118, y + 20, 44, ez(a, .1, .5)); return note(years(im, age))
def c_hit(t):
    a = t - at(506, 1); age = 54 * (1 - ez(a, -.2, 1.15)); v = lerp(VI, (72., 26., 3.0), ez(a, 0, 1.2)); j = 7 * sin(t * 50) * ez(a, 1., 1.15) * (1 - ez(a, 1.6, 2.2)); im = paint(age, v[0] + j / 4, v[1] + j / 6, v[2], glow={'india': .4 * (1 - ez(a, 1, 2))}); q = [spot(x, y, 'IN', age, v) for x, y in ((74, 34), (79, 31), (84, 28.6), (89, 27.8), (94, 27.8))]; p = pop(a, 1.2) * 1.5
    b = ''.join(g('<path d="M-34 0L0 -58L34 0Z" fill="#a9764a"/><path d="M-12 -38L0 -58L12 -38L4 -32L-3 -38Z" fill="#fff"/>', x, y + 8, max(.01, p) * (1.15 - .1 * abs(i - 2))) for i, (x, y) in enumerate(q)) + ''.join(f'<path d="M{q[2][0]+cos(i*pi/6)*150:.0f} {q[2][1]-20+sin(i*pi/6)*110:.0f}l{cos(i*pi/6)*50:.0f} {sin(i*pi/6)*50:.0f}" stroke="#ffd35a" stroke-width="13" stroke-linecap="round" opacity="{(ez(a,1.05,1.15)*(1-ez(a,1.7,2.2))):.2f}"/>' for i in range(12)); return note(over(im, b))
def c_carpet(t):
    a = t - at(506, 2); u = ez(a, .3, 2.6); gap = 60 * (1 - ez(a, -.2, .5)); j = 6 * sin(t * 48) * ez(a, .3, .5) * (1 - ez(a, .9, 1.5)); im = over(blank(), SKY() + '<path d="M480 600H800V800H480Z" fill="#4fa9d6"/>' + g(folds(u * .8, 0, gap), j, abs(j) * .5) + arrow(150, 480, 1.15, 0, ez(a, .1, .5) * (1 - ez(a, 3.4, 3.9))) + arrow(1130, 480, 1.15, 180, ez(a, .1, .5) * (1 - ez(a, 3.4, 3.9))) + g(puffs(t, 640, 500, 420, 170, .7 * ez(a, .3, .8) * (1 - ez(a, 2.4, 3.2))), 0, 0)); tag(im, 'הוֹדוּ', 190, 640, 50, ez(a, .1, .5)); tag(im, 'אַסְיָה', 1090, 640, 50, ez(a, .1, .5)); return im
def c_rise(t):
    a = t - at(506, 3); return over(blank(), SKY() + cloud(250 + 12 * a, 150, .7) + cloud(1040 - 10 * a, 190, .6) + folds(.8 + .32 * ez(a, 0, 1.5), ez(a, .3, .9)))
PEAK = lambda x, y, w, h, c, d: f'<path d="M{x-w} {y}L{x-w*.3:.0f} {y-h*.62:.0f}L{x} {y-h}L{x+w*.36:.0f} {y-h*.56:.0f}L{x+w} {y}Z" fill="{c}"/><path d="M{x} {y-h}L{x+w*.36:.0f} {y-h*.56:.0f}L{x+w} {y}H{x+w*.1:.0f}L{x+w*.14:.0f} {y-h*.5:.0f}Z" fill="{d}"/><path d="M{x} {y-h}L{x-w*.3:.0f} {y-h*.62:.0f}L{x-w*.16:.0f} {y-h*.56:.0f}L{x-w*.06:.0f} {y-h*.66:.0f}L{x+w*.08:.0f} {y-h*.54:.0f}L{x+w*.2:.0f} {y-h*.64:.0f}L{x+w*.36:.0f} {y-h*.56:.0f}Z" fill="#fff"/>'
def himal(t): return SKY('#6cb8e6', '#eaf6fb') + PEAK(230, 640, 330, 380, '#8f9fc0', '#7384a8') + PEAK(1080, 640, 340, 410, '#8f9fc0', '#7384a8') + PEAK(640, 660, 430, 560, '#a9b6d2', '#8494b8') + cloud(260 + 14 * sin(t * .3), 250, .55) + cloud(1040 - 14 * sin(t * .3), 330, .6) + '<path d="M0 640C260 590 520 660 760 630S1120 600 1280 640V720H0Z" fill="#7fae5b"/>'
def c_himalaya(t):
    a = t - at(506, 4); im = over(blank(), himal(t) + ''.join(shadow(x, 694, 30) + g(person(t + i, 0, (150 + 20 * sin(t * 7 + i), -14), **KID[i]), x, 694, .62) for i, x in enumerate((410, 470)))); put(im, 'הַהִימָלָאיָה', 640, 70, 84, ez(a, 1.5, 2.)); return im
def desk(): return '<rect width="1280" height="720" fill="#efe0c0"/><path d="M0 560H1280V720H0Z" fill="#8a5a3a"/><path d="M0 560H1280" stroke="#a9764a" stroke-width="12"/>'
def c_clue(t):
    a = t - at(507, 0); im = over(blank(), desk() + '<rect x="330" y="70" width="620" height="366" rx="8" fill="#c9a877"/>'); im.paste(paint(0, w=584, h=330), (348, 88)); x = 640 + 170 * sin(a * 1.5 - .6); y = 250 + 50 * cos(a * 2.1); return over(im, loupe(x, y, 1.5) + ''.join(shadow(X, 690, 64) + g(person(t + i, 0, (40 if i else 120, -10), mood=.4, **KID[i]), X, 690, 1.75, f) for i, X, f in ((0, 160, 1), (1, 1120, -1))))
def c_wegener(t):
    a = t - at(507, 1); v = V1; im = over(blank(), desk() + '<rect x="560" y="60" width="650" height="440" rx="8" fill="#c9a877"/>'); im.paste(paint(0, *v, w=614, h=404), (578, 78)); p = ez(a, .4, 1.6); im = over(im, shadow(330, 700, 120) + g(wegener(t, (mix(40, 104, p), 20)), 330, 700, 2.9) + g(loupe(0, 0), 330 + 2.9 * HAND(mix(40, 104, p))[0] + 116, 700 + 2.9 * HAND(mix(40, 104, p))[1] - 116, 1.25, -1) + (g(f'<circle r="16" fill="#ffd35a" stroke="#c98a1c" stroke-width="5"/>', *(lambda q: (578 + q[0], 78 + q[1]))(spot(-48, -24, v=v, w=614, h=404)), pop(a, 1.7)) if a > 1.71 else '') + (g(f'<circle r="16" fill="#ffd35a" stroke="#c98a1c" stroke-width="5"/>', *(lambda q: (578 + q[0], 78 + q[1]))(spot(18, -26, v=v, w=614, h=404)), pop(a, 2.)) if a > 2.01 else '')); tag(im, 'אַלְפְרֵד וֵגֶנֶר', 860, 630, 58, ez(a, .5, .9)); return im
VF = (-20., -14., 2.2); FOS = (('SA', -50, -25), ('AF', 18, -27))
def stone_(x, y, s): return g('<path d="M-96 -34L-60 -56L40 -60L92 -38L100 26L60 52L-60 50L-98 28Z" fill="#c9a877" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>' + g(fossil(), -14, 0, .36), x, y, max(.01, s))
def c_where(t):
    a = t - at(507, 2); im = paint(0, *VF, dim={p: .7 for p in PIECES if p not in ('africa', 'south')}); im = over(im, stone_(*spot(*FOS[1][1:], v=VF), 1.05 * pop(a, .25)) + stone_(*spot(*FOS[0][1:], v=VF), 1.05 * pop(a, 1.3))); return im
def c_meso(t):
    a = t - at(507, 3); u = ez(a, 2., 2.8); im = over(blank('#d8c39a'), '<path d="M0 0H1280V720H0Z" fill="#b9986a"/>' + ''.join(f'<path d="M0 {90+i*130}C300 {60+i*130} 800 {130+i*130} 1280 {84+i*130}" stroke="#a5845a" stroke-width="9" fill="none"/>' for i in range(5)) + slab(620, 360, 1.45, -3) + (loupe(400 + 150 * a, 330 + 30 * sin(a * 3), 1.6) if a < 2.2 else ''))
    if u > 0:
        w = over(blank(), '<defs><linearGradient id="k" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#8fdcec"/><stop offset="1" stop-color="#2f86b5"/></linearGradient></defs><rect width="1280" height="720" fill="url(#k)"/><path d="M0 640C300 600 800 670 1280 620V720H0Z" fill="#d9c48a"/>' + ''.join(f'<path d="M{x} 660C{x-20+12*sin(t*2+x):.0f} 600 {x+20+12*sin(t*2+x):.0f} 560 {x+8*sin(t*2+x):.0f} 500" stroke="#3f8f6b" stroke-width="13" fill="none" {OUT}/>' for x in (120, 170, 1130, 1190)) + ''.join(f'<circle cx="{200+i*120}" cy="{640-((t*70+i*140)%600):.0f}" r="{6+i%3*4}" fill="#fff" opacity=".45"/>' for i in range(9)) + g(fish(t), 1010, 240, 1.0) + g(fish(t + 1, '#ffd15c', '#d99a1f'), 1100, 300, .8) + g(meso(t), 540 + 16 * sin(t), 380, 1.75)); tag(w, 'מֶזוֹזָאוּרוּס', 640, 110, 70, ez(a, 2.8, 3.2), '#1d4f7a'); im = Image.blend(im, w, u)
    return im
def c_joined(t):
    a = t - at(507, 4); u = ez(a, .2, 2.); own = {'SA': u}; im = paint(0, *VF, own=own, glow={'africa': .5 * u, 'south': .5 * u}, dim={p: .7 for p in PIECES if p not in ('africa', 'south')}); p, q = spot(*FOS[0][1:], 'SA', 0, VF, own), spot(*FOS[1][1:], v=VF)
    im = over(im, f'<path d="M{p[0]:.0f} {p[1]:.0f}L{q[0]:.0f} {q[1]:.0f}" stroke="#fff" stroke-width="22" stroke-linecap="round"/><path d="M{p[0]:.0f} {p[1]:.0f}L{q[0]:.0f} {q[1]:.0f}" stroke="#d2452f" stroke-width="10" stroke-dasharray="4 18" stroke-linecap="round"/>' + stone_(p[0] - 70 * u, p[1] - 12, .8) + stone_(q[0] + 34 * u, q[1] + 34 * u, .8) + g(heart(1.), (p[0] + q[0]) / 2, p[1] - 130, pop(a, 2.) * 1.1 + .01)); return note(im)
GO = [((-100, 45), 180), ((-58, -8), 180), ((22, 5), -45), ((90, 58), 0), ((134, -26), -60), ((79, 22), -70)]
def c_moving(t):
    a = t - at(508, 0); im = paint(0); w = 7 * sin(t * 4); return over(im, ''.join((lambda x, y: arrow(x + w * cos(math.radians(r)), y + w * sin(math.radians(r)), .82, r, ez(a, .3 + i * .15, .7 + i * .15)))(*spot(*p)) for i, (p, r) in enumerate(GO)))
def c_nail(t):
    a = t - at(508, 1); u = ez(a, .6, 5); im = over(blank('#f7e6c8'), '<circle cx="330" cy="380" r="300" fill="#fbf1dc"/>' + g(hand(u), 330, 480, .98)); m = paint(0, -20, 4, 1.95, w=600, h=500, own={'SA': -.016 * u, 'NA': -.012 * u}); im = over(im, '<rect x="626" y="96" width="628" height="528" rx="14" fill="#8a5a3a"/>'); im.paste(m, (640, 110)); return im
def c_maybe(t):
    a = t - at(508, 2); k = ez(a, .2, 1.4); im = over(blank(), SKY('#39427f', '#9a7fc0') + ''.join(f'<circle cx="{(i*397)%1280}" cy="{(i*251)%640}" r="{1.5+i%3}" fill="#fff" opacity="{.4+.3*abs(sin(t+i)):.2f}"/>' for i in range(40)) + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r_*1.3:.0f}" ry="{r_}" fill="#fff" opacity="{k:.2f}"/>' for x, y, r_ in ((640, 300, 226), (390, 270, 150), (890, 280, 156), (500, 190, 140), (770, 180, 140), (480, 400, 130), (800, 410, 130), (296, 528, 30), (236, 588, 18))) + shadow(170, 706, 80, .4) + g(person(t, 0, (14, -10), mood=.6, **KID[0]), 170, 706, 1.0))
    if k > .5: m = paint(PANGAEA * ez(a, 1., 4.4), 0, 0, 1, w=620, h=349); M = Image.new('L', m.size); ImageDraw.Draw(M).ellipse((10, 6, 610, 343), fill=int(255 * ez(k, .5, 1))); im.paste(m, (330, 130), M.filter(ImageFilter.GaussianBlur(9)))
    tag(im, 'אוּלַי...', 640, 640, 66, ez(a, .1, .5), '#5b3f8a'); return note(im, ez(a, .8, 1.2))
def c_mapwall(t):
    a = t - at(509, 0); im = over(blank('#cfe6d8'), '<path d="M0 600H1280V720H0Z" fill="#c98f5a"/><path d="M0 600H1280" stroke="#a96f3c" stroke-width="8"/><rect x="300" y="46" width="850" height="490" rx="12" fill="#8a5a3a"/>'); im.paste(paint(0, w=810, h=450), (320, 66)); return over(im, shadow(180, 696, 80) + g(person(t, 0, (112 + 6 * sin(t * 3), 6), **KID[2]), 180, 696, 2.0) + shadow(420, 700, 74) + g(person(t + 1, 0, (128, -8), **KID[3]), 420, 700, 1.7))
def c_together(t):
    a = t - at(509, 1); age = PANGAEA * ez(a, .5, 2.0) * (1 - ez(a, 3.4, 4.6)); im = over(blank(), SKY('#6cc3e6', '#fff1cf') + ''.join(g('<circle r="7" fill="#fff" opacity=".7"/>', (i * 331) % 1280, (i * 197) % 700) for i in range(18))); globe(im, 640, 372, 206, 18, 6, age); im = over(im, smile(640, 372, 206, t) + ''.join(g(person(t + i, 0, (100, -100), **KID[i % 4]), 640 + 216 * sin(math.radians(r)), 372 - 216 * cos(math.radians(r)), .78, rot=r) for i, r in enumerate((-125, -75, -25, 25, 75, 125)))); return note(im, ez(age, 4, 30))
def c_bye(t):
    a = t - at(509, 2); im = over(blank(), SKY('#6cc3e6', '#fff1cf') + cloud(170, 170, .8) + cloud(1110, 200, .8)); y = 420 + 8 * sin(t * 1.6); globe(im, 640, y, 216, 25 - 16 * a, 10); w = 130 + 24 * sin(t * 8); im = over(im, smile(640, y, 216, t, ez(a, 1.4, 1.6) * (1 - ez(a, 2., 2.2))) + ''.join(shadow(x, 700, 60) + g(person(t + i, 0, (w, -12), **KID[i]), x, 700, 1.45, f) for i, x, f in ((0, 170, 1), (1, 330, 1), (2, 950, -1), (3, 1110, -1)))); put(im, 'לְהִתְרָאוֹת!', 640, 100, 88, ez(a, .1, .7)); return im
Z = .35
SHOTS = [(0, c_title), (at(501, 0) - .3, c_hello), (at(501, 1) - Z, c_look), (at(501, 2) - Z, c_two), (at(501, 3) - Z, c_fit), (at(501, 4) + .9, c_how), (at(502, 0) - .4, c_back), (at(502, 2) - Z, c_one), (at(502, 3) - Z, c_name), (at(502, 4) - Z, c_sea), (at(503, 0) - .4, c_first), (at(503, 1) - Z, c_trek), (at(503, 2) - Z, c_dry), (at(504, 0) - .4, c_crack), (at(504, 1) - Z, c_magma), (at(504, 2) - Z, c_tear), (at(504, 3) - Z, c_parts), (at(505, 0) - .4, c_open), (at(505, 1) - .2, c_atlantic), (at(505, 2) - Z, c_aus), (at(505, 3) - Z, c_rider), (at(506, 0) - .4, c_india), (at(506, 1) - Z, c_hit), (at(506, 2) - Z, c_carpet), (at(506, 3) - Z, c_rise), (at(506, 4) - Z, c_himalaya), (at(507, 0) - .4, c_clue), (at(507, 1) - Z, c_wegener), (at(507, 2) - Z, c_where), (at(507, 3) - Z, c_meso), (at(507, 4) - Z, c_joined), (at(508, 0) - .4, c_moving), (at(508, 1) - Z, c_nail), (at(508, 2) - Z, c_maybe), (at(509, 0) - .4, c_mapwall), (at(509, 1) - Z, c_together), (at(509, 2) - Z, c_bye)]

# ---- 7. Pictures for the page, and the shapes of the game. js/drift.js draws the same shapes with the same turns.
def thin(ring, tol):
    """Douglas and Peucker on the globe: drop points that stay within tol degrees of the line without them."""
    v = unit(ring[:, 0], ring[:, 1]) * 180 / np.pi; keep = {0, len(v) - 1}; far = int(np.argmax(((v - v[0]) ** 2).sum(1))); todo = [(0, far), (far, len(v) - 1)]; keep.add(far)
    while todo:
        i, j = todo.pop()
        if j - i < 2: continue
        a, d = v[i], v[j] - v[i]; w = v[i + 1:j] - a; u = np.clip(w @ d / max(1e-9, d @ d), 0, 1); e = np.sqrt(((w - u[:, None] * d) ** 2).sum(1)); k = int(np.argmax(e))
        if e[k] > tol: keep.add(i + 1 + k); todo += [(i, i + 1 + k), (i + 1 + k, j)]
    return ring[sorted(keep)]
@lru_cache(None)
def shapes(tol=.4, least=5.):
    """{block: rings} for drawing: few points, no specks, and Antarctica without the edge that the flat map gave it."""
    out = {}
    for b, rs in blocks().items():
        if b == 'YOUNG': continue
        q = []
        for i, r in enumerate(rs):
            size = abs(area(r)) * math.cos(math.radians(float(r[:, 1].mean())))
            if i and size < least: continue
            if b == 'AN' and i == 0: r = r[(r[:, 1] > -89.5) & (abs(r[:, 0]) < 179.95)]
            if np.allclose(r[0], r[-1]): r = r[:-1]
            q.append(thin(r, tol))
        out[b] = q
    return out
def outline(b, age, v, w, h, own=None, tol=.4, least=5.):
    """SVG path of a block on a page of w by h; v: cx, cy, z of the view."""
    P = pose(b, age, own); k = w * v[2] / 360; d = ''
    for r in shapes(tol, least)[b]:
        q = unit(r[:, 0], r[:, 1]) @ P.T; lon = np.degrees(np.arctan2(q[:, 1], q[:, 0])) - LON0; lat = np.degrees(np.arcsin(np.clip(q[:, 2], -1, 1))); lon = np.degrees(np.unwrap(np.radians(lon))); turn_ = round((lon[-1] - lon[0]) / 360) if abs(lon[-1] - lon[0]) > 180 else 0
        if turn_: lon = np.r_[lon, lon[0] + 360 * turn_]; lat = np.r_[lat, lat[0]]; lon = np.r_[lon, lon[-1], lon[0]]; lat = np.r_[lat, -90, -90]     # it holds the pole: close it along the bottom of the map
        lon = lon - 360 * round(float(lon.mean()) / 360)
        for s_ in ((-360, 0, 360) if turn_ else (0,)):
            x = (lon + s_) * np.interp(np.abs(lat), FIVE, RX); y = np.sign(lat) * np.interp(np.abs(lat), FIVE, RY) * TALL; d += 'M' + 'L'.join(f'{(a - v[0]) * k + w / 2:.1f} {(v[1] - c) * k + h / 2:.1f}' for a, c in zip(x, y)) + 'Z'
    return d
def oval(v, w, h): k = w * v[2] / 360; e = [(180 * np.interp(abs(l), FIVE, RX), math.copysign(np.interp(abs(l), FIVE, RY) * TALL, l)) for l in range(-90, 91, 5)]; return 'M' + 'L'.join(f'{(x - v[0]) * k + w / 2:.1f} {(v[1] - y) * k + h / 2:.1f}' for x, y in e + [(-x, y) for x, y in e[::-1]]) + 'Z'
EDGE = dict(north='#b96a22', south='#4f8f35', africa='#b98a1c', eurasia='#8a5a98', india='#a83a36', antarctica='#8fb0c4', australia='#237f70')
def vmap(age, v, w, h, own=None, grey=(), tol=.4, id_='o'):
    """The whole map as a drawing, clipped to the oval of the world."""
    def seen(d): n = np.array([[float(c) for c in m.split()] for m in d[1:-1].replace('ZM', 'L').split('L')]); return ((n.max(0) > (0, 0)) & (n.min(0) < (w, h))).all()
    lines = {b: outline(b, age, v, w, h, own, tol) for b in BLOCKS if BLOCKS[b]}; lines = {b: d for b, d in lines.items() if seen(d)}; o = oval(v, w, h)
    use = ''.join(f'<use href="#{id_}{b}" xlink:href="#{id_}{b}" fill="{"#ece6d6" if BLOCKS[b] in grey else HUE[BLOCKS[b]]}" stroke="{"#cfc6b0" if BLOCKS[b] in grey else EDGE[BLOCKS[b]]}" stroke-width="2.5"/>' for b in lines); shore = ''.join(f'<use href="#{id_}{b}" xlink:href="#{id_}{b}"/>' for b in lines)
    return '<defs>' + ''.join(f'<path id="{id_}{b}" d="{d}" stroke-linejoin="round"/>' for b, d in lines.items()) + f'<clipPath id="{id_}"><path d="{o}"/></clipPath></defs><path d="{o}" fill="#76c1e4"/><g clip-path="url(#{id_})"><g fill="#a9dbef" stroke="#a9dbef" stroke-width="16">{shore}</g>{use}</g>'
def vglobe(cx, cy, R, lon, lat, age, tol=.5):
    """The round Earth as a drawing. Coast points behind the horizon are moved onto it."""
    b = f'<radialGradient id="q" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#9ad6ef"/><stop offset="1" stop-color="#4f9fca"/></radialGradient><circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#q)"/>'
    for k, rs in shapes(tol).items():
        p = BLOCKS[k]; d = ''
        for r in rs:
            q = unit(r[:, 0], r[:, 1]) @ pose(k, age).T @ (turn(90, 0, lon) @ turn(0, 90, -lat))
            if (q[:, 0] > 0).sum() < 2: continue
            f = np.where(q[:, 0] > 0, 1, 1 / np.maximum(1e-6, np.hypot(q[:, 1], q[:, 2]))); d += 'M' + 'L'.join(f'{cx + x * R:.1f} {cy - y * R:.1f}' for x, y in zip(q[:, 1] * f, q[:, 2] * f)) + 'Z'
        if d: b += f'<path d="{d}" fill="{HUE[p]}" stroke="{EDGE[p]}" stroke-width="2.5" stroke-linejoin="round"/>'
    return b + f'<path d="M{cx} {cy-R}A{R} {R} 0 0 1 {cx} {cy+R}A{R*1.25:.0f} {R*1.25:.0f} 0 0 0 {cx} {cy-R}Z" fill="#123a5a" opacity=".16"/>'
said = lambda x, y, size=26: f'<text x="{x}" y="{y}" text-anchor="middle" direction="rtl" font-family="Arial, \'DejaVu Sans\', sans-serif" font-weight="bold" font-size="{size}" fill="#6d4527" stroke="#fff8ea" stroke-width="6" paint-order="stroke" stroke-linejoin="round">{CAP}</text>'
def art():
    A = HERE + '/../../assets/'; t = 1.0; night = lambda w, h: f'<defs><linearGradient id="k" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#2f3f7a"/><stop offset="1" stop-color="#9a7fc0"/></linearGradient></defs><rect width="{w}" height="{h}" fill="url(#k)"/>' + ''.join(f'<circle cx="{(i*397)%w}" cy="{(i*251)%h}" r="{2+i%3}" fill="#fff" opacity="{.4+.15*(i%4)}"/>' for i in range(40))
    sky = lambda a, b: f'<defs><linearGradient id="k" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="800" height="600" fill="url(#k)"/>'; paper = '<rect width="800" height="600" fill="#fff4dc"/>'; v2 = (-22., -2., 2.3); q = lambda lon, lat, v=v2: spot(lon, lat, v=v, w=800, h=600); wv = lambda x, y, s=1.: g('<path d="M-46 0q15 -14 31 0t31 0t31 0" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>', x, y, s)
    fit = {'SA': .55}; va = (-16., -10., 2.5)
    P = {'continents': alone(1200, 800, night(1200, 800) + vglobe(600, 400, 316, 24, 0, PANGAEA) + smile(600, 420, 300, 1.) + said(1050, 770, 34)),
         'continents-globe': alone(400, 400, vglobe(200, 200, 190, 15, 10, 0) + smile(200, 208, 180, 1.)),
         'fact-continents-pangaea': alone(800, 600, paper + vmap(PANGAEA, (-10., 0., 1.3), 800, 600) + said(676, 584)),
         'fact-continents-coasts': alone(800, 600, paper + vmap(0, va, 800, 600, fit, [p for p in PIECES if p not in ('south', 'africa')]) + arrow(*spot(-46, -14, 'SA', 0, va, fit, 800, 600), .95, -12) + arrow(*q(21, 4, va), .95, 180) + said(676, 584)),
         'fact-continents-mesosaurus': alone(800, 600, sky('#8fdcec', '#2f86b5') + '<path d="M0 420C200 400 500 430 800 404V600H0Z" fill="#d9c48a"/>' + wv(140, 60) + wv(620, 46) + ''.join(f'<path d="M{x} 430C{x-22} 380 {x+22} 340 {x} 290" stroke="#3f8f6b" stroke-width="13" fill="none" {OUT}/>' for x in (60, 104, 744)) + g(meso(t), 372, 216, 1.45) + slab(400, 496, .74, -2)),
         'fact-continents-himalaya': alone(800, 600, sky('#6cb8e6', '#eaf6fb') + PEAK(150, 480, 230, 270, '#8f9fc0', '#7384a8') + PEAK(660, 480, 230, 290, '#8f9fc0', '#7384a8') + PEAK(400, 490, 300, 420, '#a9b6d2', '#8494b8') + cloud(180, 120, .6) + cloud(650, 110, .55) + '<path d="M0 470C200 440 330 480 400 480S640 440 800 470V600H0Z" fill="#7fae5b"/><path d="M0 520C200 496 600 496 800 520V600H0Z" fill="#b87a4a"/>' + arrow(130, 552, 1.05) + arrow(670, 552, 1.05, 180)),
         'fact-continents-nails': alone(800, 600, '<rect width="800" height="600" fill="#f7e6c8"/><circle cx="230" cy="320" r="236" fill="#fbf1dc"/>' + g(hand(.8), 230, 400, .84) + '<rect x="432" y="92" width="346" height="262" rx="12" fill="#8a5a3a"/>' + f'<svg x="444" y="104" width="322" height="238" viewBox="0 0 800 591"><rect width="800" height="591" fill="#76c1e4"/>{vmap(0, (-22., 4., 2.1), 800, 591)}</svg>' + arrow(520, 430, 1.0, 180) + arrow(690, 430, 1.0)),
         'fact-continents-atlantic': alone(800, 600, '<rect width="800" height="600" fill="#76c1e4"/>' + vmap(0, v2, 800, 600) + ''.join(wv(*q(x, y), .72) for x, y in ((-46, 32), (-36, 14), (-22, -2), (-20, -24), (-32, -40))) + arrow(*q(-58, -8), .95, 180) + arrow(*q(20, 6), .95, 0))}
    P = {n: s.replace('<svg ', '<svg xmlns:xlink="http://www.w3.org/1999/xlink" ', 1) if 'xlink' in s else s for n, s in P.items()}
    for n, s in P.items(): open(A + n + '.svg', 'w').write(s)
    # the shapes of the game go into js/drift.js, between two marks
    data = {'moves': {b: m for b, m in MOVES.items() if b != 'YOUNG'}, 'pieces': {p: {b: [' '.join(f'{x:.1f} {y:.1f}'.replace('.0 ', ' ').removesuffix('.0') for x, y in r) for r in shapes(.45, 9.)[b]] for b in BLOCKS if BLOCKS[b] == p} for p in PIECES}, 'hue': HUE, 'edge': EDGE}
    f = HERE + '/../../js/drift.js'
    if os.path.exists(f):
        s = open(f).read(); a, rest = s.split('/* shapes: written by tools/film/continents.py art */\n'); z = rest.split('\n', 1)[1]; open(f, 'w').write(a + '/* shapes: written by tools/film/continents.py art */\n  const MAP = ' + json.dumps(data, separators=(',', ':')) + ';\n' + z)
    c = 4; sh = Image.new('RGB', (c * 484, 2 * 366), '#88aacc')
    for i, (n, s) in enumerate(P.items()):
        w, h = map(int, s.split('viewBox="0 0 ')[1].split('"')[0].split()); W_ = min(476, 358 * w // h); im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(), output_width=W_, output_height=W_ * h // w))).convert('RGBA'); sh.paste(im, (i % c * 484, i // c * 366), im)
    sh.save('out/continents-art.png')
def raw(n): return film.frame(n / FPS, SHOTS, END).tobytes()
def still(t): return film.frame(t, SHOTS, END)
if __name__ == '__main__':
    masks(); art() if sys.argv[1] == 'art' else film.main(still, raw, END, 'continents')
