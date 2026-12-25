#!/usr/bin/env python3
"""Real-browser checks in headless Firefox. Needs firefox and the Python package websocket-client.

usage: browser_test.py layout|flow|whale|penguin|dive|bear|sums|build|brush|hop|drift|trip|opossum|jaguar|tarantula|rabbit|colosseum|temple [--shots DIR] [--width N]   (layout takes one width, so that five can run side by side)
"""
import base64, functools, http.server, json, os, shutil, socket, subprocess, sys, tempfile, threading, time
import websocket

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PART = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
WIDTH = int(sys.argv[sys.argv.index('--width') + 1]) if '--width' in sys.argv else None
ENTER, TAB = '\ue007', '\ue004'


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def copyfile(self, src, dst):
        try: super().copyfile(src, dst)
        except ConnectionError: pass  # the page was closed while a file was loading


class Browser:
    def __init__(self, profile):
        srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=ROOT))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.url = 'http://127.0.0.1:%d/index.html' % srv.server_port
        with socket.socket() as s:
            s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]
        self.proc = subprocess.Popen(['firefox', '--headless', '--no-remote', '--profile', profile, '--remote-debugging-port', str(port), 'about:blank'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.n, self.errors, self.ws = 0, [], None
        for _ in range(100):
            try: self.ws = websocket.create_connection('ws://127.0.0.1:%d/session' % port, timeout=20, suppress_origin=True); break
            except OSError: time.sleep(.2)
            except websocket.WebSocketException: time.sleep(.2)
        if not self.ws: self.close(); sys.exit('Firefox did not start')
        self.cmd('session.new', capabilities={})
        self.cmd('session.subscribe', events=['log.entryAdded'])
        self.ctx = self.cmd('browsingContext.getTree')['contexts'][0]['context']
        self.cmd('browsingContext.navigate', context=self.ctx, url='about:blank', wait='complete')  # the first page may still be loading

    def close(self):
        self.proc.terminate()
        try: self.proc.wait(10)
        except subprocess.TimeoutExpired: self.proc.kill()

    def cmd(self, method, **params):
        self.n += 1
        self.ws.send(json.dumps({'id': self.n, 'method': method, 'params': params}))
        while True:
            r = json.loads(self.ws.recv())
            if r.get('method') == 'log.entryAdded' and r['params'].get('level') == 'error': self.errors.append(r['params'].get('text'))
            if r.get('id') == self.n:
                if 'error' in r: raise RuntimeError('%s: %s' % (method, r.get('message')))
                return r['result']

    def js(self, expr):
        # A promise is resolved to its value first.
        r = self.cmd('script.evaluate', expression='Promise.resolve(%s).then(JSON.stringify)' % expr, target={'context': self.ctx}, awaitPromise=True)
        if r['type'] != 'success': raise RuntimeError('%s -> %s' % (expr[:80], r['exceptionDetails']['text']))
        v = r['result'].get('value')
        return json.loads(v) if v else None

    def size(self, w, h): self.cmd('browsingContext.setViewport', context=self.ctx, viewport={'width': w, 'height': h})

    def go(self, route):
        self.cmd('browsingContext.navigate', context=self.ctx, url='about:blank', wait='complete')
        self.cmd('browsingContext.navigate', context=self.ctx, url=self.url + '#' + route, wait='complete')

    def shot(self, name):
        if not SHOTS: return
        os.makedirs(SHOTS, exist_ok=True)
        data = self.cmd('browsingContext.captureScreenshot', context=self.ctx, origin='document')['data']
        with open(os.path.join(SHOTS, name + '.png'), 'wb') as f: f.write(base64.b64decode(data))

    def pointer(self, kind, actions):
        self.cmd('input.performActions', context=self.ctx, actions=[{'type': 'pointer', 'id': kind, 'parameters': {'pointerType': kind}, 'actions': actions}])

    def centre(self, sel, scroll=True):
        p = self.js("(()=>{const e=document.querySelector(%s);if(!e)return null;%sconst r=e.getBoundingClientRect();return [Math.round(r.x+r.width/2),Math.round(r.y+r.height/2)]})()" % (json.dumps(sel), "e.scrollIntoView({block:'nearest',inline:'nearest'});" if scroll else ''))
        if not p: raise RuntimeError('not found: ' + sel)
        return p

    def click(self, sel, kind='mouse'):
        x, y = self.centre(sel)
        self.pointer(kind, [{'type': 'pointerMove', 'x': x, 'y': y}, {'type': 'pointerDown', 'button': 0}, {'type': 'pointerUp', 'button': 0}])
        time.sleep(.06)

    def drag(self, src, dst, kind='mouse', dy=0):
        x, y = self.centre(src)
        u, v = self.centre(dst, False)
        self.pointer(kind, [{'type': 'pointerMove', 'x': x, 'y': y}, {'type': 'pointerDown', 'button': 0}, {'type': 'pointerMove', 'x': (x + u) // 2, 'y': (y + v) // 2, 'duration': 20}, {'type': 'pointerMove', 'x': u, 'y': round(v + dy), 'duration': 20}, {'type': 'pointerUp', 'button': 0}])


fails = []
def check(name, ok, info=''):
    print('PASS' if ok else 'FAIL', name, '' if ok else info)
    if not ok: fails.append(name)


# Slots, dots and the chick are drawn smaller than 48px, but the board itself catches presses around them.
# Hiding places are left out of the cut-text check: their pictures are larger than the button on purpose. Sizes are the ones without a running animation.
LAYOUT = '''(()=>{const d=document.documentElement,o={overflow:d.scrollWidth-d.clientWidth,small:[],cut:[],images:[]};
document.querySelectorAll('a,button:not(.slot):not(.dot):not(.dive-chick)').forEach(e=>{if(e.hidden)return;const r=e.getBoundingClientRect(),W=Math.max(r.width,e.offsetWidth),H=Math.max(r.height,e.offsetHeight),t=(e.textContent.trim()||e.getAttribute('aria-label')).slice(0,30);
 if(W<47.5||H<47.5)o.small.push(t+' '+Math.round(W)+'x'+Math.round(H));
 if(!e.closest('.tray')&&(r.left<-1||r.right>d.clientWidth+1||!e.matches('.lamp-spot')&&e.scrollWidth>e.clientWidth+2))o.cut.push(t)});
return Promise.all([...document.images].map(i=>i.decode().catch(()=>o.images.push(i.src)))).then(()=>JSON.stringify(o))})()'''


# A stand-in player: it records what would be heard, because this Firefox may lack the AAC codec.
FAKE = "(Voice.stop(),window.played=[],window.Audio=function(){window.lastAudio=this;Object.defineProperty(this,'src',{set:s=>played.push(s)});this.play=()=>Promise.resolve();this.pause=()=>played.push('stop')},1)"
FILM = "new Promise(ok=>{setTimeout(()=>ok('no answer in 10 seconds'),10000);const f=document.querySelector('#film');f.muted=true;f.play().then(()=>setTimeout(()=>{const a=f.currentTime;f.currentTime=60;f.onseeked=()=>ok([a,f.duration,f.currentTime,f.videoWidth])},700),e=>ok(String(e)))})"


def layout(b):
    routes = ['home', 'habitats', 'countries', 'habitat/desert', 'album', 'trip', 'animal/camel', 'animal/camel+game', 'animal/camel+facts', 'animal/kangaroo', 'animal/kangaroo+game', 'animal/kangaroo+facts', 'habitat/sea', 'animal/whale', 'animal/whale+game', 'animal/whale+facts', 'habitat/polar', 'animal/penguin', 'animal/penguin+game', 'animal/penguin+facts', 'habitat/forest', 'animal/bear', 'animal/bear+game', 'animal/bear+facts', 'habitat/savanna', 'animal/hippo', 'animal/hippo+game', 'animal/hippo+facts', 'continent/africa', 'animal/pyramids', 'animal/pyramids+game', 'animal/pyramids+facts', 'habitat/field', 'continent/europe', 'continent/asia', *['animal/%s%s' % (n, t) for n in ('opossum', 'tarantula', 'jaguar', 'rabbit', 'colosseum', 'temple') for t in ('', '+game', '+facts')], 'continent/world', 'animal/continents', 'animal/continents+game', 'animal/continents+facts']
    for w, h in [(320, 640), (390, 844), (768, 1024), (1024, 768), (1366, 768)]:
        if WIDTH and w != WIDTH: continue
        b.size(w, h)
        for r in routes:
            route, _, tab = r.partition('+')
            b.go(route)
            if tab: b.js("document.querySelector('[data-tab=%s]').click()" % tab)
            o = json.loads(b.cmd('script.evaluate', expression=LAYOUT, target={'context': b.ctx}, awaitPromise=True)['result']['value'])
            check('layout %d %s' % (w, r), not (o['overflow'] > 0 or o['small'] or o['cut'] or o['images']), json.dumps(o, ensure_ascii=False))
            b.shot('%d-%s' % (w, r.replace('/', '_')))


def whale(b):
    where = lambda: b.js('location.hash')
    joined = lambda: b.js("document.querySelectorAll('.dot.joined').length")
    b.go('home'); points = b.js('ANIMALS[1].dots.points')
    n = len(points)
    def spot(i, dx=0, dy=0):
        r = b.js("(()=>{const r=document.querySelector('.dots-board').getBoundingClientRect();return [r.x,r.y,r.width]})()"); k = r[2] / 1200
        return round(r[0] + points[i][0] * k + dx), round(r[1] + points[i][1] * k + dy)
    def tap(i, kind='mouse', dx=0, dy=0):
        x, y = spot(i, dx, dy); b.pointer(kind, [{'type': 'pointerMove', 'x': x, 'y': y}, {'type': 'pointerDown', 'button': 0}, {'type': 'pointerUp', 'button': 0}])
    def openit():
        b.go('animal/whale'); b.click('[data-tab=game]'); b.js("(document.querySelector('.dots-board').scrollIntoView({block:'center'}),1)")
    hidden = "getComputedStyle(document.querySelector('.dots-picture')).visibility==='hidden'"

    b.size(1024, 768); b.go('home'); b.click('.tile-habitats'); b.click('main a.tile[href="#habitat/sea"]'); b.click('main a.tile'); check('sea to whale', where() == '#animal/whale', where())
    b.click('#back'); check('back to sea', where() == '#habitat/sea', where())
    b.go('gallery'); check('an old gallery link shows the habitats', b.js("document.querySelectorAll('main a.tile[href^=\"#habitat/\"]').length>=3"))
    b.go('animal/whale')
    film = b.js(FILM)
    check('whale film plays and seeks', isinstance(film, list) and film[0] > .2 and 110 < film[1] < 170 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]'); [b.click('[data-act=next]') for _ in range(5)]; check('six whale facts', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled"))

    openit(); b.js(FAKE); check('picture hidden, no puzzle', b.js(hidden) and not b.js("!!document.querySelector('.piece')")); b.shot('dots-start')
    b.click('.panel [data-say=panel]'); check('game speaker explains', b.js('played[0]===ANIMALS[1].dots.audio'), str(b.js('played')))
    b.click('.hero [data-say=screen]'); check('name speaker plays the whale', b.js('played.includes(ANIMALS[1].call.src)')); b.js('(Voice.stop(),1)')
    b.js("(document.querySelector('.dots-board').scrollIntoView({block:'center'}),1)")
    tap(4); check('wrong number is not joined', joined() == 0 and b.js("document.querySelector('#puzzle-note').textContent.includes('1')"))
    tap(0, dx=12, dy=-9); check('near press counts', joined() == 1); tap(0); check('same dot twice is harmless', joined() == 1)
    b.click('[data-act=help]'); check('help marks the next dot', b.js("!!document.querySelector('.help .dot.next[data-dot=\"1\"]')"))
    b.js("(document.querySelector('.dots-board').scrollIntoView({block:'center'}),1)")
    for i in range(1, n - 1): tap(i)
    check('all but one: still hidden', joined() == n - 1 and b.js(hidden), str(joined())); b.shot('dots-almost')
    tap(n - 1); time.sleep(2); check('finished: picture appears', b.js("!!document.querySelector('.dots-board.done')&&getComputedStyle(document.querySelector('.dots-picture')).opacity==='1'")); b.shot('dots-done')
    check('spoken well done', b.js('played.includes(ANIMALS[1].dots.doneAudio)'))
    b.click('.puzzle-note .action'); check('only the whale sticker is earned', where() == '#album' and b.js("document.querySelectorAll('.earned').length===1&&document.querySelectorAll('a.sticker').length===ANIMALS.length+PLACES.length")); b.shot('album-whale')
    b.click('a.sticker[href*=camel]'); check('album leads to the camel', where() == '#animal/camel', where())

    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        b.size(w, h); openit(); p = [spot(i) for i in range(n)]
        b.pointer(kind, [{'type': 'pointerMove', 'x': p[0][0], 'y': p[0][1]}, {'type': 'pointerDown', 'button': 0}] + [{'type': 'pointerMove', 'x': x, 'y': y, 'duration': 30} for x, y in p[1:]] + [{'type': 'pointerUp', 'button': 0}])
        check('one slide finishes at %d' % w, joined() == n, str(joined())); b.shot('dots-%d' % w)
        b.click('[data-act=restart]'); b.js("(document.querySelector('.dots-board').scrollIntoView({block:'center'}),1)")
        for i in range(n): tap(i, kind)
        check('presses finish at %d and stay on the page' % w, joined() == n and where() == '#animal/whale', where())
    b.click('[data-act=restart]'); check('restart hides the picture', joined() == 0 and b.js(hidden))
    b.js("(document.querySelectorAll('.dot').forEach(d=>d.click()),1)"); check('keyboard-style clicks finish', joined() == n)


class Dive:
    """Shared by the two parts that play the penguin's game."""
    def __init__(self, b): self.b = b
    def caught(self): return self.b.js("document.querySelectorAll('.dive-fish.caught').length")
    def has(self, i): return self.b.js("document.querySelector('[data-fish=\"%d\"]').classList.contains('caught')" % i)
    def done(self): return self.b.js("!!document.querySelector('.dive-board.done')")
    def until(self, test, seconds=6):
        end = time.time() + seconds
        while time.time() < end:
            if test(): return True
            time.sleep(.05)
        return False
    def open(self):
        self.b.go('animal/penguin'); self.b.click('[data-tab=game]'); self.b.js(FAKE); self.b.js("(document.querySelector('.dive-board').scrollIntoView({block:'center'}),1)")
    def press(self, sel, kind='mouse'):
        x, y = self.b.centre(sel, False); self.b.pointer(kind, [{'type': 'pointerMove', 'x': x, 'y': y}, {'type': 'pointerDown', 'button': 0}, {'type': 'pointerUp', 'button': 0}])


def penguin(b):
    where, d = (lambda: b.js('location.hash')), Dive(b)
    b.size(1024, 768); b.go('home'); b.click('.tile-habitats'); b.click('main a.tile[href="#habitat/polar"]'); b.click('main a.tile'); check('polar regions to penguin', where() == '#animal/penguin', where())
    b.click('#back'); check('back to the polar regions', where() == '#habitat/polar', where())
    b.go('animal/penguin'); film = b.js(FILM); check('penguin film plays and seeks', isinstance(film, list) and film[0] > .2 and 110 < film[1] < 180 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]'); [b.click('[data-act=next]') for _ in range(5)]; check('six penguin facts', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled"))

    d.open(); b.click('.hero [data-say=screen]'); check('name speaker plays the penguins', b.js('played.includes(ANIMALS[2].call.src)')); b.js('(Voice.stop(),played.length=0,1)')
    b.js("(document.querySelector('.dive-board').scrollIntoView({block:'center'}),1)"); b.shot('dive-start')
    d.press('[data-fish="0"]', 'mouse'); time.sleep(.5); check('nothing moves before the start button', d.caught() == 0)
    d.press('.dive-start', 'mouse'); check('start explains aloud', b.js("played.includes(ANIMALS[2].dive.audio)&&!document.querySelector('.dive-start')"), str(b.js('played')))
    d.press('[data-fish="7"]', 'mouse'); check('the penguin swims to a pressed fish', d.until(lambda: d.has(7)))
    check('counted aloud', b.js("played.includes('assets/audio/penguin-count-1.m4a')"), str(b.js('played'))); b.shot('dive-middle')
    b.click('[data-act=restart]'); check('restart brings the fish and the start button back', d.caught() == 0 and b.js("!!document.querySelector('.dive-start')"))

    d.open(); b.js("(document.querySelector('.dive-start').click(),1)")
    for i in range(10): b.js("(document.querySelector('[data-fish=\"%d\"]').click(),1)" % i); d.until(lambda: d.has(i))
    b.js("(document.querySelector('.dive-chick').click(),1)"); check('keyboard-style clicks finish', d.until(d.done))
    b.js("(location.hash='habitats',1)"); time.sleep(.3); check('leaving the game is clean', where() == '#habitats')


def brush(b):
    """The hippo page, and the teeth cleaned at four widths: rubbed with a finger, led by a mouse, pressed."""
    where, H = (lambda: b.js('location.hash')), "ANIMALS.find(a=>a.id==='hippo')"
    clean = lambda: b.js("document.querySelectorAll('.brush-tooth.clean').length"); has = lambda sel: b.js("!!document.querySelector('%s')" % sel); tooth = '[data-tooth="{}"]'.format; TOP = "Math.round(document.querySelector('.brush-board').getBoundingClientRect().top)"
    def open_(): b.go('animal/hippo'); b.click('[data-tab=game]'); b.js(FAKE); b.js("(document.querySelector('.brush-board').scrollIntoView({block:'center'}),1)")
    def rub(i, kind, times=5):
        x, y = b.centre(tooth(i), False); d = b.js("document.querySelector('.brush-board').offsetWidth") * .06
        b.pointer(kind, [{'type': 'pointerMove', 'x': x, 'y': round(y - d)}] + ([{'type': 'pointerDown', 'button': 0}] if kind == 'touch' else []) + [{'type': 'pointerMove', 'x': x, 'y': round(y + (d if k % 2 == 0 else -d)), 'duration': 40} for k in range(times)] + ([{'type': 'pointerUp', 'button': 0}] if kind == 'touch' else []))
    b.size(1024, 768); b.go('home'); b.click('.tile-habitats'); b.click('main a.tile[href="#habitat/savanna"]'); b.click('main a.tile'); check('savanna to hippo', where() == '#animal/hippo', where())
    b.click('#back'); check('back to the savanna', where() == '#habitat/savanna', where())
    b.go('animal/hippo'); film = b.js(FILM); check('hippo film plays and seeks', isinstance(film, list) and film[0] > .2 and 110 < film[1] < 190 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]'); [b.click('[data-act=next]') for _ in range(5)]; check('six hippo facts', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled"))
    open_(); b.click('.hero [data-say=screen]'); check('name speaker plays the hippo, marked as made up', b.js('played.includes(%s.call.src)' % H) and 'לְהַמְחָשָׁה' in b.js(H + '.call.note')); b.js('(Voice.stop(),played.length=0,1)')
    b.js("(document.querySelector('.brush-board').scrollIntoView({block:'center'}),1)"); rub(0, 'touch'); check('nothing is cleaned before the start button', clean() == 0)
    b.click('.brush-start'); check('start explains aloud', b.js('played.join()===%s.brush.audio' % H), str(b.js('played')))
    b.js("(document.querySelector('%s').click(),1)" % tooth(2)); check('one press is not enough', clean() == 0); [b.js("(document.querySelector('%s').click(),1)" % tooth(2)) for _ in range(2)]; check('three presses clean a tooth, and it is counted', clean() == 1 and b.js("played.at(-1)==='assets/audio/hippo-count-1.m4a'"))
    b.js("(document.querySelector('%s').click(),1)" % tooth(2)); check('a clean tooth is not counted twice', clean() == 1); b.click('[data-act=restart]'); check('restart', clean() == 0 and has('.brush-start'))
    b.js("(document.querySelector('.brush-start').click(),[...document.querySelectorAll('.brush-tooth')].forEach(t=>{t.click();t.click();t.click()}),1)"); check('keyboard-style clicks finish', clean() == 8 and has('.brush-board.done') and has('.brush-smile'))
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        b.size(w, h); open_(); b.shot('brush-start-%d' % w); b.click('.brush-start', kind); top = b.js(TOP)
        for i in range(8):
            rub(i, kind)
            if i == 3: b.shot('brush-middle-%d' % w)
            if i == 6: check('the board stays put while playing at %d' % w, b.js(TOP) == top, '%s %s' % (top, b.js(TOP)))
        check('eight teeth, counted in order at %d' % w, clean() == 8 and b.js("played.filter(x=>x.includes('count')).join()===Array.from({length:7},(_,i)=>`assets/audio/hippo-count-${i+1}.m4a`).join()"), '%s %s' % (clean(), b.js('played')))
        check('well done at %d' % w, b.js('played.at(-1)===%s.brush.doneAudio' % H) and where() == '#animal/hippo'); time.sleep(1.5); b.shot('brush-done-%d' % w)
    b.click('.puzzle-note .action'); check('the hippo sticker', where() == '#album' and b.js("document.querySelectorAll('.earned').length===1"))


def dive(b):
    TOP = "Math.round(document.querySelector('.dive-board').getBoundingClientRect().top)"
    where, d = (lambda: b.js('location.hash')), Dive(b)
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        b.size(w, h); d.open(); d.press('.dive-start', kind); top = b.js(TOP); order = sorted(range(10), key=lambda i: (i > 4, i if i < 5 else -i)); p = [b.centre('[data-fish="%d"]' % i, False) for i in order]
        b.pointer(kind, [{'type': 'pointerMove', 'x': p[0][0], 'y': p[0][1]}, {'type': 'pointerDown', 'button': 0}] + [{'type': 'pointerMove', 'x': x, 'y': y, 'duration': 420} for x, y in p] + [{'type': 'pause', 'duration': 900}, {'type': 'pointerUp', 'button': 0}])
        check('the sea stays still and one long drag catches every fish at %d' % w, d.caught() == 10 and top == b.js(TOP), '%s %s' % (d.caught(), top))
        for i in range(10):
            if not d.has(i): d.press('[data-fish="%d"]' % i, kind); d.until(lambda: d.has(i))
        check('all ten, counted in order at %d' % w, d.caught() == 10 and b.js("played.filter(x=>x.includes('count')).join()===Array.from({length:10},(_,i)=>`assets/audio/penguin-count-${i+1}.m4a`).join()"), str(b.js('played'))); check('not over before the chick at %d' % w, not d.done() and b.js("!!document.querySelector('.go-home')")); b.shot('dive-home-%d' % w)
        d.press('.dive-chick', kind); check('home to the chick at %d' % w, d.until(d.done) and where() == '#animal/penguin', where()); time.sleep(.3); b.shot('dive-done-%d' % w)
        check('spoken well done at %d' % w, b.js('played.includes(ANIMALS[2].dive.doneAudio)'))
    b.click('.puzzle-note .action'); check('penguin sticker', where() == '#album' and b.js("document.querySelectorAll('.earned').length===1")); b.shot('album-penguin')


class Cards:
    """Shared by the two parts that play the bear's sums."""
    B = 'ANIMALS[3]'
    def __init__(self, b): self.b = b; b.go('home'); self.answers = [t[t[3]] for t in b.js(self.B + '.sums.tasks')]
    def has(self, sel): return self.b.js("!!document.querySelector('%s')" % sel)
    def stars(self): return self.b.js("document.querySelectorAll('.stars .earned').length")
    def open(self): self.b.go('animal/bear'); self.b.click('[data-tab=game]'); self.b.js(FAKE); self.b.js("(document.querySelector('.sums').scrollIntoView({block:'center'}),1)")
    def go(self, kind='mouse'): time.sleep(.55); self.b.click('.sum-go', kind)


card = '[data-card="{}"]'.format


def bear(b):
    where, c = (lambda: b.js('location.hash')), Cards(b); has, stars, go, B = c.has, c.stars, c.go, c.B
    b.size(1024, 768); b.go('home'); b.click('.tile-habitats'); b.click('main a.tile[href="#habitat/forest"]'); b.click('main a.tile'); check('forest to bear', where() == '#animal/bear', where())
    b.click('#back'); check('back to the forest', where() == '#habitat/forest', where())
    b.go('animal/bear'); film = b.js(FILM); check('bear film plays and seeks', isinstance(film, list) and film[0] > .2 and 110 < film[1] < 190 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]'); [b.click('[data-act=next]') for _ in range(5)]; check('six bear facts', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled"))

    c.open(); b.click('.hero [data-say=screen]'); check('name speaker plays the bears', b.js('played.includes(%s.call.src)' % B)); b.js('(Voice.stop(),played.length=0,1)')
    check('nothing opens before the start button', b.js("[...document.querySelectorAll('.sum-tray button')].every(c=>c.disabled)")); go()
    check('start explains aloud', b.js('played.join()===%s.sums.audio' % B), str(b.js('played'))); b.js('(lastAudio.onended(),1)'); check('then the first sum is read', b.js("played.at(-1)==='assets/audio/bear-ask-1.m4a'"), str(b.js('played')))
    b.click(card('panda')); check('a wrong card: spoken, the dots are shown, nothing lost', b.js("played.at(-1)===%s.sums.missAudio" % B) and has('.count-them') and has('.sum-hole') and stars() == 0)
    b.click(card('penguin')); check('the right card: a star, spoken', stars() == 1 and has('.sum .found') and not has('.sum-hole') and b.js("played.at(-1)==='assets/audio/bear-right-1.m4a'"), str(b.js('played')))
    check('the way on waits a moment', b.js("document.querySelector('.sum-go').disabled")); go(); check('the second sum is read', b.js("played.at(-1)==='assets/audio/bear-ask-2.m4a'")); b.click(card('bear')); check('a miss keeps the star', stars() == 1)
    b.click('[data-act=restart]'); check('restart', stars() == 0 and has('.sum-go'))

    c.open()
    for i, a in enumerate(c.answers): b.js("(document.querySelector('.sum-go').disabled=false,document.querySelector('.sum-go').click(),document.querySelector('%s').click(),1)" % card(a))
    check('keyboard-style clicks finish', stars() == 5 and has('.sums.done'))


def sums(b):
    TOP = "Math.round(document.querySelector('.sum').getBoundingClientRect().top)"
    where, c = (lambda: b.js('location.hash')), Cards(b); has, stars, go, B = c.has, c.stars, c.go, c.B
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        b.size(w, h); c.open(); b.shot('sums-start-%d' % w); go(kind); tops = [b.js(TOP)]
        b.drag(card('whale'), '.sum-hole', kind); check('a wrong card dragged comes back at %d' % w, has('.sum-hole') and b.js("document.querySelector('%s').style.transform===''" % card('whale')))
        x, y = b.centre(card('penguin'), False); b.pointer(kind, [{'type': 'pointerMove', 'x': x, 'y': y}, {'type': 'pointerDown', 'button': 0}, {'type': 'pointerMove', 'x': x + 5, 'y': y + 40, 'duration': 40}, {'type': 'pointerUp', 'button': 0}]); check('a card let go elsewhere does nothing at %d' % w, stars() == 0)
        for i, a in enumerate(c.answers):
            if i: go(kind)
            if i == 1: b.shot('sums-second-%d' % w)
            tops.append(b.js(TOP)); (b.drag(card(a), '.sum-hole', kind) if i % 2 == 0 else b.click(card(a), kind)); time.sleep(.05)
            check('sum %d solved at %d' % (i + 1, w), stars() == i + 1, str(stars()))
            if i == 0: b.shot('sums-right-%d' % w)
        check('the cards stay still at %d' % w, len(set(tops)) == 1 or w < 400 and max(tops) - min(tops) < 200, str(tops))
        check('spoken well done at %d' % w, b.js('played.at(-1)===%s.sums.doneAudio' % B) and where() == '#animal/bear'); time.sleep(.5); b.shot('sums-done-%d' % w)
    b.click('.puzzle-note .action'); check('bear sticker', where() == '#album' and b.js("document.querySelectorAll('.earned').length===1")); b.shot('album-bear')


def flow(b):
    where = lambda: b.js('location.hash')
    left = lambda: b.js("document.querySelectorAll('.piece').length")
    b.size(1024, 768)
    for kind in ('mouse', 'touch'):
        b.go('home')
        check(kind + ' four ways in from home', b.js("[...document.querySelectorAll('main a.tile')].map(a=>a.hash).join()") == '#habitats,#countries,#album,#trip')
        b.click('.tile-countries', kind); b.click('.tile.future', kind); check(kind + ' countries: every continent, none claims content it lacks', where() == '#countries' and b.js("document.querySelectorAll('.tile').length===CONTINENTS.length&&document.querySelectorAll('main a.tile').length===CONTINENTS.filter(c=>PLACES.some(p=>p.continent===c.id)).length"))
        b.click('#back', kind); check(kind + ' back home', where() == '#home', where())
        b.click('.brand', kind); b.click('.tile-habitats', kind); b.click('.tile.future', kind); check(kind + ' unavailable habitat is inert', where() == '#habitats', where())
        b.click('main a.tile[href="#habitat/desert"]', kind); b.click('main a.tile', kind); b.click('#back', kind); check(kind + ' back to desert', where() == '#habitat/desert', where()); b.click('#back', kind); check(kind + ' back to the habitats', where() == '#habitats', where())
    b.go('habitat/mountains'); check('empty habitat route', b.js("document.querySelector('h1').textContent.includes('לֹא נִמְצָא')"))

    b.go('animal/camel'); b.click('[data-tab=facts]')
    for _ in range(5): b.click('[data-act=next]')
    check('six facts, last one disables next', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled"))
    b.click('[data-act=prev]'); b.click('[data-act=big]')
    check('previous fact and large text', b.js("document.querySelector('.count').textContent.startsWith('5 ')&&!!document.querySelector('.reading.large')"))

    b.click('[data-say=panel]'); time.sleep(.6); check('recorded fact plays', b.js("!!document.querySelector('.playing')")); b.click('[data-say=panel]')
    b.go('animal/camel')
    film = b.js(FILM)
    check('film plays and seeks', isinstance(film, list) and film[0] > .2 and 110 < film[1] < 130 and film[2] >= 59 and film[3] == 1280, str(film))
    b.js("(ANIMALS[0].video.sources.forEach(s=>s.src='missing.webm'),1)"); b.click('[data-tab=game]'); b.click('[data-tab=video]'); time.sleep(.6); check('film failure: message', b.js("document.querySelector('#film').hidden&&!!document.querySelector('#film-note.notice a')"))
    b.go('animal/camel'); b.click('[data-tab=facts]')
    b.js("(ANIMALS[0].facts.forEach(f=>f.audio=null),1)")
    for _ in range(4): b.click('[data-act=next]')

    # Narration, with a stand-in for the speech engine: this checks the logic, not the sound.
    b.js("(()=>{window.spoken=[];window.voices=[{lang:'he-IL',localService:true}];const s={getVoices:()=>[],cancel(){},speak(u){spoken.push(u.text);setTimeout(()=>u.onstart&&u.onstart(),0)}};for(const k in s)speechSynthesis[k]=s[k];window.SpeechSynthesisUtterance=function(t){this.text=t};return 1})()")
    b.click('[data-say=panel]'); check('speaker reads the shown fact', b.js("spoken.length===1&&spoken[0]===ANIMALS[0].facts[4].text&&!!document.querySelector('.playing')"), str(b.js('spoken')))
    b.click('[data-say=panel]'); check('second press stops', b.js("spoken.length===1&&!document.querySelector('.playing')"))
    b.click('#mute'); b.click('[data-say=panel]'); check('muted: silent, with a message', b.js("spoken.length===1&&document.querySelector('#status').textContent.includes('כָּבוּי')"))
    b.click('#mute')
    b.js("(speechSynthesis.getVoices=()=>[{lang:'en-US'}],1)"); b.click('[data-say=panel]'); check('no Hebrew voice: message', b.js("document.querySelector('#status').textContent.includes('קול עברי')"))

    # The camel call, with the stand-in player.
    b.go('animal/camel'); b.click('[data-tab=game]')
    b.js(FAKE)
    b.click('.puzzle-note'); b.click('.panel [data-say=panel]')
    check('game speaker plays the camel call', b.js("played.length===1&&played[0]===ANIMALS[0].call.src"), str(b.js('played')))
    check('call is labelled, and the label is in view', b.js("(()=>{const s=document.querySelector('#status'),r=s.getBoundingClientRect();return s.textContent.includes('להמחשה')&&r.top>=0&&r.bottom<=innerHeight})()"))
    b.js("(lastAudio.onended(),1)"); check('call ends cleanly', b.js("!document.querySelector('.playing')&&!document.querySelector('#status').textContent"))
    b.click('.hero [data-say=screen]'); check('name speaker plays the call too', b.js("played.length===2&&played[1]===ANIMALS[0].call.src")); b.js("(lastAudio.onerror(),1)")
    check('call failure: message', b.js("document.querySelector('#status').textContent.includes('לא נטען')"))

    b.go('animal/camel'); b.click('[data-tab=game]')
    check('30 pieces, no level choice', left() == 30 and not b.js("!!document.querySelector('[data-level]')"))
    b.click('[data-act=hint]'); check('hint picture off', not b.js("document.querySelector('#puzzle').classList.contains('with-hint')")); b.click('[data-act=hint]')
    b.js("(document.querySelector('.board').scrollIntoView({block:'center'}),1)")
    b.drag('[data-piece="0"]', '[data-slot="14"]'); check('wrong place returns the piece', left() == 30)
    b.click('[data-piece="7"]'); b.click('[data-slot="8"]'); check('press piece, wrong place', left() == 30)
    b.click('[data-slot="7"]'); check('press piece, right place', left() == 29)
    for i in [x for x in range(30) if x != 7]:
        if i == 15: b.shot('puzzle-half')
        b.drag('[data-piece="%d"]' % i, '[data-slot="%d"]' % i)
    check('mouse drag completes', b.js("!!document.querySelector('.done')&&document.querySelectorAll('.filled').length===30"), 'left %s' % left())
    b.shot('puzzle-done')
    b.click('.puzzle-note .action'); check('sticker in album', where() == '#album' and b.js("document.querySelectorAll('.earned').length===1")); b.shot('album-earned')
    b.go('album'); check('sticker survives reload', b.js("document.querySelectorAll('.earned').length===1"))

    for w, h in ((390, 844), (768, 1024)):
        b.size(w, h); b.go('animal/camel'); b.click('[data-tab=game]')
        b.js("(document.querySelector('.tray').scrollIntoView({block:'end'}),1)")
        for i in range(30):
            # The piece floats half a cell above the finger.
            dy = b.js("document.querySelector('.slot').getBoundingClientRect().height/2")
            b.drag('[data-piece="%d"]' % i, '[data-slot="%d"]' % i, 'touch', dy)
        check('touch drag completes at %d' % w, b.js("document.querySelectorAll('.filled').length===30"), 'left %s' % left())
    b.click('[data-act=restart]'); check('restart', left() == 30)
    check('no leftovers while dragging', b.js("document.querySelectorAll('.drag-ghost').length===0"))

    b.js("(Storage.prototype.setItem=()=>{throw new Error('blocked')},Store.muted=false,location.hash='album',1)"); time.sleep(.2)
    check('blocked storage: message', b.js("!!document.querySelector('.album-panel .notice')"))
    b.go('home'); b.click('.tile-trip'); check('the big trip opens', b.js('location.hash')=='#trip' and b.js("document.querySelectorAll('[data-pawn]').length===4")); b.click('#back'); check('back home from the big trip', b.js('location.hash')=='#home')


def build(b):
    P = 'PLACES[0].build'; TOP = "Math.round(document.querySelector('.build-board').getBoundingClientRect().top)"
    where = lambda: b.js('location.hash'); laid = lambda: b.js("document.querySelectorAll('.build-stone.laid').length"); heard = lambda k: b.js("played.filter(x=>x===%s.%s).length" % (P, k))
    stone, place = (lambda i: '[data-stone="%d"]' % i), (lambda i: '[data-place="%d"]' % i)
    home = lambda i: b.js("(()=>{const e=document.querySelector('[data-stone=\"%d\"]'),t=Build.tray(%d);return Math.abs(parseFloat(e.style.left)-t.x/10)<.1&&Math.abs(parseFloat(e.style.top)-t.y/13)<.1})()" % (i, i))
    def open_(): b.go('animal/pyramids'); b.click('[data-tab=game]'); b.js(FAKE); b.js("(document.querySelector('.build-board').scrollIntoView({block:'center'}),1)")
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        if WIDTH and w != WIDTH: continue
        b.size(w, h); open_(); top = b.js(TOP); b.shot('build-start-%d' % w)
        inside = b.js("(()=>{const r=document.querySelector('.build-board').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight})()"); check('whole board fits the screen at %d' % w, inside)
        b.drag(stone(3), place(9), kind); check('a stone in the air goes back, with the spoken hint, at %d' % w, laid() == 0 and home(3) and heard('hintAudio') == 1, str(b.js('played'))); b.shot('build-hint-%d' % w)
        x, y = b.centre(stone(0), False); b.pointer(kind, [{'type': 'pointerMove', 'x': x, 'y': y}, {'type': 'pointerDown', 'button': 0}, {'type': 'pointerMove', 'x': x + 20, 'y': y + 6, 'duration': 40}, {'type': 'pointerUp', 'button': 0}]); check('dropped on the sand: back without a hint at %d' % w, laid() == 0 and home(0) and heard('hintAudio') == 1)
        order = [7, 2, 9, 0, 4, 1, 8, 3, 6, 5]
        for i, s in enumerate(order):
            if i == 4: b.drag(stone(s), place(8), kind); check('still nothing in the air at %d' % w, laid() == 4 and home(s)); b.shot('build-middle-%d' % w)
            b.drag(stone(s), place(i), kind); time.sleep(.34)
        check('ten drags finish at %d' % w, laid() == 10 and b.js("!!document.querySelector('.build-board.done')"), str(laid())); check('the board never moved at %d' % w, top == b.js(TOP), '%s %s' % (top, b.js(TOP)))
        check('well done, once, at %d' % w, heard('doneAudio') == 1 and where() == '#animal/pyramids'); time.sleep(3.3); b.shot('build-done-%d' % w)
        b.click('[data-act=restart]'); check('restart at %d' % w, laid() == 0 and b.js("!document.querySelector('.build-board.done')"))
        # Press a stone, then its place.
        b.js("(document.querySelector('.build-board').scrollIntoView({block:'center'}),1)"); b.click(place(0), kind); check('a place without a stone shows the stones at %d' % w, laid() == 0 and b.js("document.querySelectorAll('.nudge').length") == 10)
        b.click(stone(1), kind); check('pressed stone is marked at %d' % w, b.js("document.querySelector('[data-stone=\"1\"]').getAttribute('aria-pressed')") == 'true'); b.click(place(5), kind); check('pressed, wrong place at %d' % w, laid() == 0 and heard('hintAudio') == 3, str(heard('hintAudio')))
        for i in range(10): b.click(stone(i), kind); b.click(place(i), kind)
        check('ten presses finish at %d' % w, laid() == 10 and heard('doneAudio') == 2)
    # Keyboard and screen readers click without a pointer; the focus leads from the stone to a free place and on to the next stone.
    b.js("(document.querySelector('[data-act=restart]').click(),1)"); b.js("(document.querySelector('[data-stone=\"0\"]').focus(),1)")
    path = [b.js("(()=>{document.activeElement.click();const e=document.activeElement;return e.dataset.place??('s'+e.dataset.stone)})()") for _ in range(19)]
    check('keyboard-style clicks lead the focus', path == [v for i in range(9) for v in (str(i), 's%d' % (i + 1))] + ['9'], str(path)); b.js("(document.activeElement.click(),1)"); check('keyboard-style clicks finish', laid() == 10)
    b.click('.puzzle-note .action'); check('pyramid sticker', where() == '#album' and b.js("document.querySelectorAll('.earned').length===1")); b.shot('album-pyramids')
    b.size(390, 844); b.go('home'); b.click('.tile-countries', 'touch'); b.click('a.tile[href="#continent/africa"]', 'touch'); b.click('a.tile[href="#animal/pyramids"]', 'touch'); check('home, countries, Africa, pyramids', where() == '#animal/pyramids'); b.shot('pyramids-page')
    b.js(FAKE); b.click('[data-say=screen]'); check('the title speaker says who they are', b.js("played.includes(PLACES[0].call.src)")); b.click('#back'); check('back to Africa', where() == '#continent/africa', where())


def hop(b):
    """The kangaroo page, and the hopping game at four widths: right and wrong stones, the repeat button, the way to the joey."""
    where, A = (lambda: b.js('location.hash')), "ANIMALS.find(a=>a.id==='kangaroo')"; TOP = "Math.round(document.querySelector('.hop-board').getBoundingClientRect().top)"; stone = '[data-stone="{}"]'.format
    has = lambda sel: b.js("!!document.querySelector('%s')" % sel); count = lambda: b.js("document.querySelector('#puzzle-count').textContent.match(/\\d+/)[0]"); last = lambda: b.js('played.at(-1)')
    asked = lambda: b.js("(()=>{const h=%s.hop,t=document.querySelector('#puzzle-note').textContent;return h.shapes.find(s=>h.asks[s]===t)||null})()" % A)
    find = lambda s, right=True: b.js("(()=>{const h=%s.hop,n=h.names['%s'];return [...document.querySelectorAll('button.hop-stone')].findIndex(e=>(e.getAttribute('aria-label')===n)===%s)})()" % (A, s, 'true' if right else 'false'))
    def until(test, limit=5):
        end = time.time() + limit
        while time.time() < end and not test(): time.sleep(.04)
        return test()
    def open_(): b.go('animal/kangaroo'); b.click('[data-tab=game]'); b.js(FAKE); b.js("(document.querySelector('.hop-board').scrollIntoView({block:'center'}),1)")
    b.size(1024, 768); b.go('animal/kangaroo'); film = b.js(FILM); check('kangaroo film plays and seeks', isinstance(film, list) and film[0] > .2 and 100 < film[1] < 190 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]'); [b.click('[data-act=next]') for _ in range(5)]; check('six kangaroo facts', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled")); b.click('[data-tab=video]')
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        if WIDTH and w != WIDTH: continue
        b.size(w, h); open_(); top = b.js(TOP); b.shot('hop-start-%d' % w)
        check('whole board fits the screen at %d' % w, b.js("(()=>{const r=document.querySelector('.hop-board').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight})()"))
        check('stones and repeat button are big enough at %d' % w, b.js("[...document.querySelectorAll('button.hop-stone,.hop-again')].every(e=>e.offsetWidth>=48&&e.offsetHeight>=48)"))
        check('stones wait for the start button at %d' % w, b.js("[...document.querySelectorAll('button.hop-stone')].every(e=>e.disabled)"))
        b.click('.hop-start', kind); check('start explains aloud at %d' % w, b.js('played.join()===%s.hop.audio' % A), str(b.js('played')))
        first = asked(); b.js('(lastAudio.onended(),1)'); until(lambda: first in last()); check('and then asks for the shape at %d' % w, last() == 'assets/audio/kangaroo-hop-%s.m4a' % first, str(b.js('played')))
        b.click('.hop-again', kind); check('repeat button at %d' % w, b.js("played.filter(x=>x.includes('kangaroo-hop-%s')).length" % first) == 2)
        for i in range(8):
            s = asked(); check('a shape is asked at %d, turn %d' % (w, i), bool(s), b.js("document.querySelector('#puzzle-note').textContent"))
            if i == 1:
                bad = find(s, False); b.click(stone(bad), kind); check('wrong stone: said, nothing moves at %d' % w, 'miss' in last() and count() == '1' and has(stone(bad) + '.miss')); b.shot('hop-miss-%d' % w)
                b.js('(lastAudio.onended(),1)'); until(lambda: s in last()); check('and the shape is asked again at %d' % w, asked() == s and s in last(), last())
                check('no hint yet at %d' % w, not has('.hint')); b.click(stone(bad), kind); check('second miss lights the right stone at %d' % w, has(stone(find(s)) + '.hint')); b.shot('hop-hint-%d' % w)
            b.click(stone(find(s)), kind); check('hop %d at %d' % (i + 1, w), count() == str(i + 1), count())
            if i == 2: b.click(stone(1), kind); check('a press in mid-hop does nothing at %d' % w, count() == '3' and 'miss' not in last()); b.shot('hop-air-%d' % w)
            if i < 7: check('next shape at %d' % w, until(lambda: asked() is not None and not has('.slide')), str(asked()))
            if i == 4: time.sleep(.4); b.shot('hop-middle-%d' % w)
        check('the joey gets home, once, at %d' % w, until(lambda: has('.hop-board.done')) and b.js("played.filter(x=>x===%s.hop.doneAudio).length" % A) == 1); check('the board never moved at %d' % w, top == b.js(TOP), '%s %s' % (top, b.js(TOP))); time.sleep(.3); b.shot('hop-done-%d' % w)
    b.click('[data-act=restart]'); check('restart', has('.hop-start') and count() == '0')
    # Keyboard and screen readers click without a pointer; the focus stays on the path.
    b.js("(document.querySelector('.hop-start').focus(),document.activeElement.click(),1)"); check('focus goes to the stones', b.js("document.activeElement.dataset.stone") == '0')
    for i in range(8):
        until(lambda: asked() is not None and not has('.slide')); b.js("(()=>{const e=document.querySelector('[data-stone=\"%d\"]');e.focus();e.click();return 1})()" % find(asked()))
        if i == 0: until(lambda: asked() is not None and not has('.slide')); check('focus stays on a stone', b.js("document.activeElement.classList.contains('hop-stone')"))
    check('keyboard-style clicks finish', until(lambda: has('.hop-board.done')))
    b.click('.puzzle-note .action'); check('the kangaroo sticker', where() == '#album' and b.js("document.querySelectorAll('.earned').length===1")); b.shot('album-kangaroo')
    b.size(390, 844); b.go('home'); b.click('.tile-habitats', 'touch'); b.click('main a.tile[href="#habitat/desert"]', 'touch'); b.shot('habitat-desert'); b.click('a.tile[href="#animal/kangaroo"]', 'touch'); check('home, habitats, desert, kangaroo', where() == '#animal/kangaroo'); b.shot('kangaroo-page')
    b.js(FAKE); b.click('.hero [data-say=screen]'); check('the name speaker says who it is', b.js('played.includes(%s.call.src)' % A)); b.click('#back'); check('back to the desert', where() == '#habitat/desert', where())
    b.go('animal/kangaroo'); b.click('[data-tab=facts]'); [b.js("(document.querySelector('[data-act=next]').click(),1)") for _ in range(5)]; check('six kangaroo facts', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled"))


def drift(b):
    P = "PLACES.find(p=>p.drift).drift"; TOP = "Math.round(document.querySelector('.drift-board').getBoundingClientRect().top)"
    where = lambda: b.js('location.hash'); laid = lambda: b.js("document.querySelectorAll('.drift-piece.laid').length"); heard = lambda k: b.js("played.filter(x=>x===%s.%s).length" % (P, k))
    names = ['north', 'south', 'africa', 'eurasia', 'india', 'antarctica', 'australia']; piece, place = (lambda i: '[data-piece="%d"]' % i), (lambda i: '[data-place="%d"]' % i)
    home = lambda i: b.js("(()=>{const e=document.querySelector('[data-piece=\"%d\"]'),t=Drift.tray(%d);return Math.abs(parseFloat(e.style.left)-t.x/10)<.1&&Math.abs(parseFloat(e.style.top)-t.y/12.9)<.1})()" % (i, i))
    middle = lambda i: b.js("(()=>{const q=Drift.homes[%d],r=document.querySelector('.drift-board').getBoundingClientRect();return [r.left+(q.x+q.w/2)*r.width/1000,r.top+(q.y+q.h/2)*r.width/1000]})()" % i)
    def drag(i, to, kind, dx=0, dy=0):
        (x, y), (u, v) = b.centre(piece(i), False), middle(to); u += dx; v += dy
        b.pointer(kind, [{'type': 'pointerMove', 'x': int(x), 'y': int(y)}, {'type': 'pointerDown', 'button': 0}, {'type': 'pointerMove', 'x': int((x + u) / 2), 'y': int((y + v) / 2), 'duration': 60}, {'type': 'pointerMove', 'x': int(u), 'y': int(v), 'duration': 60}, {'type': 'pointerUp', 'button': 0}])
    def open_(): b.go('animal/continents'); b.js("(%s.wait=300,%s.pause=200,%s.sail=1500,1)" % (P, P, P)); b.click('[data-tab=game]'); b.js(FAKE); b.js("(document.querySelector('.drift-board').scrollIntoView({block:'center'}),1)")
    b.size(1024, 768); b.go('animal/continents'); film = b.js(FILM); check('continents film plays and seeks', isinstance(film, list) and film[0] > .2 and 100 < film[1] < 190 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]'); [b.click('[data-act=next]') for _ in range(5)]; check('six continents facts', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled")); b.click('[data-tab=video]')
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        if WIDTH and w != WIDTH: continue
        b.size(w, h); open_(); top = b.js(TOP); b.shot('drift-start-%d' % w)
        inside = b.js("(()=>{const r=document.querySelector('.drift-board').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight})()"); check('whole board fits the screen at %d' % w, inside)
        small = b.js("[...document.querySelectorAll('.drift-piece,.drift-place')].map(e=>e.getBoundingClientRect()).filter(r=>r.width<48||r.height<48).length"); check('pieces and places are at least 48 px at %d' % w, small == 0, str(small))
        drag(2, 5, kind); check('a wrong shadow sends the piece back, with the spoken hint, at %d' % w, laid() == 0 and home(2) and heard('hintAudio') == 1, str(b.js('played'))); b.shot('drift-hint-%d' % w)
        x, y = b.centre(piece(0), False); b.pointer(kind, [{'type': 'pointerMove', 'x': int(x), 'y': int(y)}, {'type': 'pointerDown', 'button': 0}, {'type': 'pointerMove', 'x': int(x) - 24, 'y': int(y) + 6, 'duration': 40}, {'type': 'pointerUp', 'button': 0}]); time.sleep(.4); check('dropped on the sand: back without a hint at %d' % w, laid() == 0 and home(0) and heard('hintAudio') == 1)
        for k, i in enumerate([4, 2, 6, 0, 5, 3, 1]):
            if k == 6: before = b.js("document.querySelector('[data-land=\"4\"]').getAttribute('d')")
            drag(i, i, kind, 6, -6); time.sleep(.1); check('%s lands and its name is said at %d' % (names[i], w), laid() == k + 1 and heard("pieces.%s.audio" % names[i]) == 1, str(b.js('played')))
            if k == 3: b.shot('drift-middle-%d' % w)
        b.shot('drift-whole-%d' % w); time.sleep(.5); check('well done, once, at %d' % w, heard('doneAudio') == 1 and where() == '#animal/continents'); time.sleep(.9); b.shot('drift-sail-%d' % w)
        time.sleep(1.5); check('the pieces reached today at %d' % w, b.js("!!document.querySelector('.drift-board.done')") and b.js("document.querySelector('[data-land=\"4\"]').getAttribute('d')") != before); b.shot('drift-done-%d' % w); check('the board never moved at %d' % w, top == b.js(TOP), '%s %s' % (top, b.js(TOP)))
        b.click('[data-act=restart]'); check('restart at %d' % w, laid() == 0 and b.js("!document.querySelector('.drift-board.done')"))
        # Press a piece, then its shadow.
        b.js("(document.querySelector('.drift-board').scrollIntoView({block:'center'}),1)"); b.click(place(2), kind); check('a shadow without a piece points to the pieces at %d' % w, laid() == 0 and b.js("document.querySelectorAll('.nudge').length") == 7)
        b.click(piece(1), kind); check('pressed piece is marked at %d' % w, b.js("document.querySelector('[data-piece=\"1\"]').getAttribute('aria-pressed')") == 'true'); b.click(place(3), kind); check('pressed, wrong shadow at %d' % w, laid() == 0 and heard('hintAudio') == 2, str(heard('hintAudio')))
        for i in range(7): b.click(piece(i), kind); b.click(place(i), kind)
        time.sleep(.5); check('seven presses finish at %d' % w, laid() == 7 and heard('doneAudio') == 2)
    # Leaving in the middle of the trip must not leave anything running.
    b.go('home'); time.sleep(.6); check('leaving during the trip is quiet', where() == '#home')
    # Keyboard and screen readers click without a pointer; the focus leads from the piece to a shadow, and after landing to the next piece.
    b.size(390, 844); open_(); b.js("(window.matchMedia=()=>({matches:true}),%s.sail=60000,document.querySelector('[data-act=restart]').click(),1)" % P); b.js("(document.querySelector('[data-piece=\"0\"]').focus(),1)")
    path = [b.js("(()=>{document.activeElement.click();const e=document.activeElement;return e.dataset.place??('p'+e.dataset.piece)})()") for _ in range(13)]
    check('keyboard-style clicks lead the focus', path == [v for i in range(6) for v in (str(i), 'p%d' % (i + 1))] + ['6'], str(path)); b.js("(document.activeElement.click(),1)"); check('keyboard-style clicks finish', laid() == 7); time.sleep(.6); check('with less motion the map of today appears at once', b.js("!!document.querySelector('.drift-board.done')"))
    b.click('.puzzle-note .action'); check('continents sticker', where() == '#album' and b.js("document.querySelectorAll('.earned').length===1")); b.shot('album-continents')
    b.go('home'); b.click('.tile-countries', 'touch'); b.shot('countries'); b.click('a.tile[href="#continent/world"]', 'touch'); b.click('a.tile[href="#animal/continents"]', 'touch'); check('home, countries, the whole world, continents', where() == '#animal/continents'); b.shot('continents-page')
    b.js(FAKE); b.click('[data-say=screen]'); check('the title speaker says what it is', b.js("played.includes(PLACES.find(p=>p.drift).call.src)")); b.click('#back'); check('back to the whole world', where() == '#continent/world', where())

def trip(b):
    J = b.js; where = lambda: J('location.hash')
    def until(test, limit=8):
        t = time.time()
        while time.time() - t < limit:
            if J(test): return True
            time.sleep(.05)
        return False
    ready = "!!document.querySelector('.trip-game.ready')"; card = "document.querySelector('.trip-card.open[data-question]')"; at = "(()=>{const p=document.querySelector('.trip-pawn');return Trip.way.findIndex(([x,y])=>p.style.left===x+'px'&&p.style.top===y+'px')})()"; level = "+document.querySelector('.trip-volcano').dataset.level"
    def face(i): J('(Trip.rnd=()=>%f,1)' % ((i + .5) / 7))   # 0-3 are the numbers 1-4, 4 is the question, 5 and 6 are the X
    def heard(n): return J("played.includes('assets/audio/trip-%s.m4a')" % n)
    def open_(calm=False): b.go('trip'); J(FAKE); J("(window.matchMedia=()=>({matches:%s}),document.querySelector('[data-act=restart]').click(),document.querySelector('.trip').scrollIntoView({block:'center'}),1)" % ('true' if calm else 'false'))
    def answer(kind, right=True):
        n = J("(()=>{const q=TRIP.questions.find(q=>q.id===%s.dataset.question);return %s?q.right:(q.right+1)%%q.answers.length})()" % (card, 'true' if right else 'false')); b.click('[data-answer="%d"]' % n, kind)
    for w, h in [(320, 640), (390, 844), (768, 1024), (1366, 768)]:
        if WIDTH and w != WIDTH: continue
        kind = 'touch' if w < 1000 else 'mouse'; b.size(w, h)
        # One slow trip with every kind of face, as a child sees it.
        open_(); check('four pieces to choose at %d' % w, J("[...document.querySelectorAll('[data-pawn]')].map(e=>e.dataset.pawn).join()") == 'cat,dog,rabbit,hedgehog'); b.shot('trip-choose-%d' % w)
        b.click('[data-pawn=hedgehog]', kind); check('the piece says it leaves', until(ready) and heard('hedgehog') and J("document.querySelector('.trip-pawn').src.endsWith('pawn-hedgehog.svg')")); J('(lastAudio.onended(),1)'); time.sleep(.4); check('then the rules are told', heard('how')); time.sleep(.8)
        face(0); b.click('.trip-die', kind); b.click('.trip-die', kind); check('a 1 moves one square to the tarantula, which is told', until(ready + "&&!document.querySelector('.trip-ring').hidden") and J(at) == 1 and heard('step-1') and heard('stop-1'), str(J(at))); time.sleep(.6)
        check('the piece is inside the board', J("(()=>{const p=document.querySelector('.trip-pawn').getBoundingClientRect(),v=document.querySelector('.trip-view').getBoundingClientRect();return p.left>=v.left&&p.right<=v.right&&p.top>=v.top&&p.bottom<=v.bottom})()")); b.shot('trip-stop-%d' % w)
        b.click('.trip-whole', kind); time.sleep(.8); check('the whole map fits', J("(()=>{const p=document.querySelector('.trip-map').getBoundingClientRect(),v=document.querySelector('.trip-view').getBoundingClientRect();return p.left>=v.left-1&&p.right<=v.right+1&&p.height<=v.height+1})()")); b.shot('trip-whole-%d' % w)
        face(4); b.click('.trip-die', kind); check('a ? opens a question and reads it', until('!!' + card) and J("played.at(-1)==='assets/audio/trip-ask-'+%s.dataset.question+'.m4a'" % card))
        check('the answer being said lights up', J("(lastAudio.currentTime=TRIP_CUES[%s.dataset.question][1]+.1,new Promise(r=>setTimeout(()=>r([...document.querySelectorAll('[data-answer]')].map(e=>e.classList.contains('now')).join()),300)))" % card).startswith('false,true')); b.shot('trip-ask-%d' % w)
        answer(kind, False); check('a mistake shows the right answer and why', J("!!document.querySelector('.trip-answers .right')&&!!document.querySelector('.trip-answers .wrong')&&document.querySelector('.trip-why p').textContent.length>20") and heard('wrong')); J('(lastAudio.onended(),1)'); check('the explanation is read', J("/(fact-|trip-why-)/.test(played.at(-1))"), str(J('played.at(-1)'))); b.shot('trip-wrong-%d' % w)
        b.click('.trip-next', kind); check('and the volcano rises', until(ready) and J(level) == 1 and J(at) == 1 and heard('up'))
        face(4); b.click('.trip-die', kind); until('!!' + card); answer(kind); b.click('.trip-next', kind); check('a right answer moves one square', until(ready + "&&%s===2" % at) and J(level) == 1)
        face(5)
        for n in range(2, 5): b.click('.trip-die', kind); check('an X: no move, volcano at %d' % n, until(ready + '&&%s===%d' % (level, n)) and J(at) == 2)
        J('(lastAudio.onended(),1)'); check('a warning before the last stage', heard('full')); b.click('.trip-die', kind); check('the fifth erupts', until("!!document.querySelector('.trip-game.boom')") and heard('boom') and J(level) == 5); time.sleep(3.2); b.shot('trip-lava-%d' % w)
        check('the balloon carries the hedgehog, and a new trip is offered', J("document.querySelector('.trip-balloon').src.endsWith('balloon-hedgehog.svg')") and until("!!document.querySelector('.trip-again')", 20)); time.sleep(.6); b.shot('trip-balloon-%d' % w)
        b.click('.trip-again', kind); check('a new trip starts with choosing', J("document.querySelectorAll('[data-pawn]').length===4") and J(level) == 0)
        # The whole way with fours and right answers, without the long animations. Every question square on the way asks.
        open_(True); b.click('[data-pawn=cat]', kind); face(1); asked = 0  # three twos lead to the first question square
        for _ in range(60):
            if J("!!document.querySelector('.trip-game.won')"): break
            if J('!!' + card): asked += 1; face(3); answer(kind); b.click('.trip-next', kind)
            elif J(ready): b.click('.trip-die', kind)
            time.sleep(.12)
        check('the trip ends in Antarctica', until("!!document.querySelector('.trip-game.won')") and J(at) == 30 and until("!!document.querySelector('.puzzle-note .action')") and heard('win') and asked > 0, 'square %s, %d questions' % (J(at), asked)); time.sleep(1); b.shot('trip-won-%d' % w); b.click('.trip-again', kind); check('another trip can start', J("document.querySelectorAll('[data-pawn]').length===4"))
        # Every question fits its card, with large answers and pictures that load.
        bad = J("""(async()=>{const bad=[],all=TRIP.questions,pause=ms=>new Promise(r=>setTimeout(r,ms));Trip.rnd=()=>.64;
          for(const q of all){TRIP.questions=[q];document.querySelector('[data-act=restart]').click();document.querySelector('[data-pawn=dog]').click();document.querySelector('.trip-die').click();for(let i=0;i<60&&!%s;i++)await pause(15);
            const c=%s,look=t=>{const r=c.getBoundingClientRect();for(const e of c.querySelectorAll('button,h3,p,img,.trip-emoji')){if(getComputedStyle(e).display==='none'||!e.offsetParent)continue;const x=e.getBoundingClientRect();if(x.left<r.left-1||x.right>r.right+1||x.top<r.top-1||x.bottom>r.bottom+1||e.scrollWidth>e.clientWidth+2&&e.clientWidth||e.tagName==='BUTTON'&&(x.width<47.5||x.height<47.5))bad.push(q.id+' '+t+' '+e.className+e.tagName)}};
            if(!c){bad.push(q.id+' did not open');continue}
            if(c.querySelectorAll('[data-answer]').length!==q.answers.length)bad.push(q.id+' answers');look('ask');c.querySelector('[data-answer="'+(q.right?0:1)+'"]').click();await Promise.all([...c.querySelectorAll('img')].map(i=>i.decode().catch(()=>bad.push(q.id+' '+i.src))));look('why')}
          TRIP.questions=all;return bad})()""" % (card, card))
        check('all questions fit at %d' % w, not bad, str(bad))
    b.go('trip'); J(FAKE); b.click('[data-pawn=dog]'); face(3); time.sleep(.3); b.click('.trip-die'); time.sleep(1.2); b.go('home'); time.sleep(.6); check('leaving during a move is quiet', where() == '#home')
    # A keyboard click has no pointer; the focus follows the game.
    open_(True); J("(document.querySelector('[data-pawn=rabbit]').focus(),document.activeElement.click(),1)"); time.sleep(.3); check('focus goes to the die', J("document.activeElement.className") == 'trip-die')
    face(4); J("(document.activeElement.click(),1)"); until('!!' + card); check('then to the question', J("document.activeElement.tagName") == 'H3'); J("(document.querySelector('[data-answer]').click(),1)"); check('then to continue', J("document.activeElement.classList.contains('trip-next')")); J("(document.activeElement.click(),1)"); time.sleep(.5); check('and back to the die', J("document.activeElement.className") == 'trip-die')
    # With the sound off everything still works.
    J("(Store.muted=true,document.querySelector('[data-act=restart]').click(),1)"); b.click('[data-pawn=cat]'); face(5); time.sleep(.3)
    for n in range(1, 6): b.click('.trip-die'); until('%s===%d' % (level, n)); time.sleep(.2)
    check('silent eruption', until("!!document.querySelector('.trip-again')", 12)); J("(Store.muted=false,1)")
    b.go('album'); check('the traveller sticker', J("document.querySelectorAll('.earned').length===1&&document.querySelector('.earned img').src.endsWith('trip-sticker.svg')")); b.shot('album-trip')


profile = tempfile.mkdtemp(prefix='animals-test-')
b = Browser(profile)
try:
    if os.path.exists(os.path.join(ROOT, 'tests/parts', PART + '.py')):   # the pages of 1.3: each file has run(T, b), where T is this file
        sys.path.insert(0, os.path.join(ROOT, 'tests/parts')); __import__(PART).run(sys.modules['__main__'], b)
    else: {'layout': layout, 'flow': flow, 'whale': whale, 'penguin': penguin, 'dive': dive, 'bear': bear, 'sums': sums, 'build': build, 'brush': brush, 'hop': hop, 'drift': drift, 'trip': trip}[PART](b)
    check('no script errors', not b.errors, str(b.errors))
finally:
    b.close(); shutil.rmtree(profile, ignore_errors=True)
print('%s: %s' % (PART, 'ALL PASS' if not fails else '%d FAILED' % len(fails)))
sys.exit(bool(fails))
