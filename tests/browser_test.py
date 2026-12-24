#!/usr/bin/env python3
"""Real-browser checks in headless Firefox. Needs firefox and the Python package websocket-client.

usage: browser_test.py layout|flow|whale [--shots DIR]
"""
import base64, functools, http.server, json, os, shutil, socket, subprocess, sys, tempfile, threading, time
import websocket

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PART = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
SHOTS = sys.argv[sys.argv.index('--shots') + 1] if '--shots' in sys.argv else None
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


LAYOUT = '''(()=>{const d=document.documentElement,o={overflow:d.scrollWidth-d.clientWidth,small:[],cut:[],images:[]};
document.querySelectorAll('a,button:not(.slot):not(.dot)').forEach(e=>{if(e.hidden)return;const r=e.getBoundingClientRect(),t=(e.textContent.trim()||e.getAttribute('aria-label')).slice(0,30);
 if(r.width<47.5||r.height<47.5)o.small.push(t+' '+Math.round(r.width)+'x'+Math.round(r.height));
 if(!e.closest('.tray')&&(r.left<-1||r.right>d.clientWidth+1||e.scrollWidth>e.clientWidth+2))o.cut.push(t)});
return Promise.all([...document.images].map(i=>i.decode().catch(()=>o.images.push(i.src)))).then(()=>JSON.stringify(o))})()'''


def layout(b):
    routes = ['home', 'gallery', 'habitats', 'habitat/desert', 'album', 'animal/camel/gallery', 'animal/camel/gallery+game', 'animal/camel/gallery+facts', 'habitat/sea', 'animal/whale/habitat', 'animal/whale/habitat+game', 'animal/whale/habitat+facts']
    for w, h in [(320, 640), (390, 844), (768, 1024), (1024, 768), (1366, 768)]:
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
        b.go('animal/whale/habitat'); b.click('[data-tab=game]'); b.js("(document.querySelector('.dots-board').scrollIntoView({block:'center'}),1)")
    hidden = "getComputedStyle(document.querySelector('.dots-picture')).visibility==='hidden'"
    fake = "(window.played=[],window.Audio=function(s){played.push(s);window.lastAudio=this;this.play=()=>Promise.resolve();this.pause=()=>played.push('stop')},1)"

    b.size(1024, 768); b.go('home'); b.click('.tile-habitats'); b.click('main a.tile[href="#habitat/sea"]'); b.click('main a.tile'); check('sea to whale', where() == '#animal/whale/habitat', where())
    b.click('#back'); check('back to sea', where() == '#habitat/sea', where())
    b.go('gallery'); check('two animals in the gallery', b.js("document.querySelectorAll('main a.tile').length===2"))
    b.go('animal/whale/gallery')
    film = b.js("new Promise(ok=>{setTimeout(()=>ok('no answer in 10 seconds'),10000);const f=document.querySelector('#film');f.muted=true;f.play().then(()=>setTimeout(()=>{const a=f.currentTime;f.currentTime=60;f.onseeked=()=>ok([a,f.duration,f.currentTime,f.videoWidth])},700),e=>ok(String(e)))})")
    check('whale film plays and seeks', isinstance(film, list) and film[0] > .2 and 110 < film[1] < 170 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]'); [b.click('[data-act=next]') for _ in range(5)]; check('six whale facts', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled"))

    openit(); b.js(fake); check('picture hidden, no puzzle', b.js(hidden) and not b.js("!!document.querySelector('.piece')")); b.shot('dots-start')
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
    b.click('.puzzle-note .action'); check('whale sticker, camel still missing', where() == '#album' and b.js("document.querySelectorAll('.earned').length===1&&document.querySelectorAll('a.sticker').length===1")); b.shot('album-whale')
    b.click('a.sticker'); check('album leads to the camel', where() == '#animal/camel/gallery', where())

    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        b.size(w, h); openit(); p = [spot(i) for i in range(n)]
        b.pointer(kind, [{'type': 'pointerMove', 'x': p[0][0], 'y': p[0][1]}, {'type': 'pointerDown', 'button': 0}] + [{'type': 'pointerMove', 'x': x, 'y': y, 'duration': 30} for x, y in p[1:]] + [{'type': 'pointerUp', 'button': 0}])
        check('one slide finishes at %d' % w, joined() == n, str(joined())); b.shot('dots-%d' % w)
        b.click('[data-act=restart]'); b.js("(document.querySelector('.dots-board').scrollIntoView({block:'center'}),1)")
        for i in range(n): tap(i, kind)
        check('presses finish at %d and stay on the page' % w, joined() == n and where() == '#animal/whale/habitat', where())
    b.click('[data-act=restart]'); check('restart hides the picture', joined() == 0 and b.js(hidden))
    b.js("(document.querySelectorAll('.dot').forEach(d=>d.click()),1)"); check('keyboard-style clicks finish', joined() == n)


def flow(b):
    where = lambda: b.js('location.hash')
    left = lambda: b.js("document.querySelectorAll('.piece').length")
    b.size(1024, 768)
    for kind in ('mouse', 'touch'):
        b.go('home')
        b.click('.tile-gallery', kind); b.click('main a.tile[href*=camel]', kind); check(kind + ' gallery to camel', where() == '#animal/camel/gallery', where())
        b.click('#back', kind); check(kind + ' back to gallery', where() == '#gallery', where())
        b.click('.brand', kind); b.click('.tile-habitats', kind); b.click('.tile.future', kind); check(kind + ' unavailable habitat is inert', where() == '#habitats', where())
        b.click('main a.tile[href="#habitat/desert"]', kind); b.click('main a.tile', kind); b.click('#back', kind); check(kind + ' back to desert', where() == '#habitat/desert', where())
    b.go('habitat/forest'); check('empty habitat route', b.js("document.querySelector('h1').textContent.includes('לֹא נִמְצָא')"))

    b.go('animal/camel/gallery'); b.click('[data-tab=facts]')
    for _ in range(5): b.click('[data-act=next]')
    check('six facts, last one disables next', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled"))
    b.click('[data-act=prev]'); b.click('[data-act=big]')
    check('previous fact and large text', b.js("document.querySelector('.count').textContent.startsWith('5 ')&&!!document.querySelector('.reading.large')"))

    b.click('[data-say=panel]'); time.sleep(.6); check('recorded fact plays', b.js("!!document.querySelector('.playing')")); b.click('[data-say=panel]')
    b.go('animal/camel/gallery')
    film = b.js("new Promise(ok=>{setTimeout(()=>ok('no answer in 10 seconds'),10000);const f=document.querySelector('#film');f.muted=true;f.play().then(()=>setTimeout(()=>{const a=f.currentTime;f.currentTime=60;f.onseeked=()=>ok([a,f.duration,f.currentTime,f.videoWidth])},700),e=>ok(String(e)))})")
    check('film plays and seeks', isinstance(film, list) and film[0] > .2 and 110 < film[1] < 130 and film[2] >= 59 and film[3] == 1280, str(film))
    b.js("(ANIMALS[0].video.sources.forEach(s=>s.src='missing.webm'),1)"); b.click('[data-tab=game]'); b.click('[data-tab=video]'); time.sleep(.6); check('film failure: message', b.js("document.querySelector('#film').hidden&&!!document.querySelector('#film-note.notice a')"))
    b.go('animal/camel/gallery'); b.click('[data-tab=facts]')
    b.js("(ANIMALS[0].facts.forEach(f=>f.audio=null),1)")
    for _ in range(4): b.click('[data-act=next]')

    # Narration, with a stand-in for the speech engine: this checks the logic, not the sound.
    b.js("(()=>{window.spoken=[];window.voices=[{lang:'he-IL',localService:true}];const s={getVoices:()=>[],cancel(){},speak(u){spoken.push(u.text);setTimeout(()=>u.onstart&&u.onstart(),0)}};for(const k in s)speechSynthesis[k]=s[k];window.SpeechSynthesisUtterance=function(t){this.text=t};return 1})()")
    b.click('[data-say=panel]'); check('speaker reads the shown fact', b.js("spoken.length===1&&spoken[0]===ANIMALS[0].facts[4].text&&!!document.querySelector('.playing')"), str(b.js('spoken')))
    b.click('[data-say=panel]'); check('second press stops', b.js("spoken.length===1&&!document.querySelector('.playing')"))
    b.click('#mute'); b.click('[data-say=panel]'); check('muted: silent, with a message', b.js("spoken.length===1&&document.querySelector('#status').textContent.includes('כָּבוּי')"))
    b.click('#mute')
    b.js("(speechSynthesis.getVoices=()=>[{lang:'en-US'}],1)"); b.click('[data-say=panel]'); check('no Hebrew voice: message', b.js("document.querySelector('#status').textContent.includes('קול עברי')"))

    # The camel call, with a stand-in player: this Firefox may lack the AAC codec.
    b.go('animal/camel/gallery'); b.click('[data-tab=game]')
    b.js("(window.played=[],window.Audio=function(s){played.push(s);window.lastAudio=this;this.play=()=>Promise.resolve();this.pause=()=>played.push('stop')},1)")
    b.click('.puzzle-note'); b.click('.panel [data-say=panel]')
    check('game speaker plays the camel call', b.js("played.length===1&&played[0]===ANIMALS[0].call.src"), str(b.js('played')))
    check('call is labelled, and the label is in view', b.js("(()=>{const s=document.querySelector('#status'),r=s.getBoundingClientRect();return s.textContent.includes('להמחשה')&&r.top>=0&&r.bottom<=innerHeight})()"))
    b.js("(lastAudio.onended(),1)"); check('call ends cleanly', b.js("!document.querySelector('.playing')&&!document.querySelector('#status').textContent"))
    b.click('.hero [data-say=screen]'); check('name speaker plays the call too', b.js("played.length===2&&played[1]===ANIMALS[0].call.src")); b.js("(lastAudio.onerror(),1)")
    check('call failure: message', b.js("document.querySelector('#status').textContent.includes('לא נטען')"))

    b.go('animal/camel/gallery'); b.click('[data-tab=game]')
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
        b.size(w, h); b.go('animal/camel/gallery'); b.click('[data-tab=game]')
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


profile = tempfile.mkdtemp(prefix='animals-test-')
b = Browser(profile)
try:
    {'layout': layout, 'flow': flow, 'whale': whale}[PART](b)
    check('no script errors', not b.errors, str(b.errors))
finally:
    b.close(); shutil.rmtree(profile, ignore_errors=True)
print('%s: %s' % (PART, 'ALL PASS' if not fails else '%d FAILED' % len(fails)))
sys.exit(bool(fails))
