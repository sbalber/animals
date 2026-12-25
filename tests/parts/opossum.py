"""The opossum page in a real browser: the film, six facts and the lamp game. T is browser_test.py: T.check, T.FAKE, T.FILM, T.WIDTH."""
import time


def run(T, b):
    A = "ANIMALS.find(a=>a.id==='opossum')"; check = T.check; TOP = "[...document.querySelectorAll('.lamp-board')].map(e=>{const r=e.getBoundingClientRect();return [r.top,r.left,r.width,r.height].map(Math.round).join()})[0]"
    has = lambda sel: b.js("!!document.querySelector('%s')" % sel); count = lambda: b.js("document.querySelector('#puzzle-count').textContent.match(/\\d+/)[0]"); last = lambda: b.js('played.at(-1)'); spot = '[data-spot="{}"]'.format
    babies = lambda: b.js("[...document.querySelectorAll('.lamp-eyes')].map(e=>+e.dataset.eyes)"); empties = lambda: b.js("[...document.querySelectorAll('.lamp-spot:not(.empty)')].map(e=>+e.dataset.spot).filter(i=>!document.querySelector('[data-eyes=\"'+i+'\"]'))")
    is_open = lambda i: has('.open[data-spot="%d"]' % i)

    def until(test, limit=5):
        end = time.time() + limit
        while time.time() < end and not test(): time.sleep(.04)
        return test()

    def open_(): b.go('animal/opossum'); b.click('[data-tab=game]'); b.js(T.FAKE); b.js("(document.querySelector('.lamp-board').scrollIntoView({block:'center'}),1)")

    b.size(1024, 768); b.go('animal/opossum'); film = b.js(T.FILM); check('opossum film plays and seeks', isinstance(film, list) and film[0] > .2 and 100 < film[1] < 190 and film[2] >= 59 and film[3] == 1280, str(film)); b.shot('opossum-page')
    b.click('[data-tab=facts]')
    for i in range(6):
        check('picture of fact %d' % (i + 1), b.js("(e=>e.decode().then(()=>e.naturalWidth>0,()=>false))(document.querySelector('.fact img'))")); time.sleep(.1); b.shot('opossum-fact-%d' % (i + 1))
        if i < 5: b.click('[data-act=next]')
    check('six opossum facts', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled"))
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        if T.WIDTH and w != T.WIDTH: continue
        b.size(w, h); open_(); place = b.js(TOP); time.sleep(.2); b.shot('lamp-start-%d' % w)
        check('whole board fits the screen at %d' % w, b.js("(()=>{const r=document.querySelector('.lamp-board').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight})()"), place)
        check('hiding places are big enough at %d' % w, b.js("[...document.querySelectorAll('.lamp-spot,.lamp-start')].every(e=>e.getBoundingClientRect().width>=48&&e.getBoundingClientRect().height>=48)"))
        check('all pictures load at %d' % w, b.js("Promise.all([...document.querySelectorAll('.lamp-board img')].map(i=>i.decode())).then(()=>true,()=>false)"))
        check('places wait for the start button at %d' % w, b.js("[...document.querySelectorAll('.lamp-spot')].every(e=>e.disabled)"))
        b.click('.lamp-start', kind); check('start explains aloud at %d' % w, b.js('played.join()===%s.lamp.audio' % A), str(b.js('played')))
        b.click('.panel .speaker', kind); check('the instructions can be heard again at %d' % w, b.js('played.filter(x=>x===%s.lamp.audio).length' % A) == 2); b.js("(document.querySelector('.lamp-board').scrollIntoView({block:'center'}),1)"); place = b.js(TOP)
        check('seven are hidden at %d' % w, len(babies()) == 7 and len(empties()) == 5, str(babies()))
        # Move the light without pressing anything: whoever is in it looks out, the others do not.
        x, y = b.centre(spot(babies()[0]), False); u, v = b.centre('.lamp-board', False); step = [{'type': 'pointerMove', 'x': u, 'y': v}] + ([{'type': 'pointerDown', 'button': 0}] if kind == 'touch' else []) + [{'type': 'pointerMove', 'x': (x + u) // 2, 'y': (y + v) // 2, 'duration': 40}, {'type': 'pointerMove', 'x': x, 'y': y + (34 if kind == 'touch' else 0), 'duration': 40}]
        b.pointer(kind, step + [{'type': 'pointerUp', 'button': 0}] * (kind == 'touch')); check('a young one in the light looks out at %d' % w, until(lambda: is_open(babies()[0])) and count() == '0'); check('not everybody at once at %d' % w, b.js("document.querySelectorAll('.open').length") < 5); time.sleep(.4); b.shot('lamp-peek-%d' % w)
        e = empties(); b.click(spot(e[0]), kind); time.sleep(.5); b.shot('lamp-guest-%d' % w); check('an empty place shows a small guest at %d' % w, has('.boo') and count() == '0' and not has('.hint')); b.click(spot(e[1]), kind); check('second miss makes the eyes of one shine at %d' % w, has('.lamp-eyes.hint')); b.shot('lamp-hint-%d' % w)
        for k in range(7):
            i = babies()[0]
            if kind == 'touch' and not is_open(i): b.click(spot(i), kind); check('in the dark the first press brings the light at %d, %d' % (w, k), count() == str(k) and until(lambda: is_open(i)))
            b.click(spot(i), kind); check('young one %d is counted at %d' % (k + 1, w), count() == str(k + 1) and last().endswith('opossum-count-%d.m4a' % (k + 1)), count() + ' ' + str(last()))
            if k == 0: check('the hint goes away at %d' % w, not has('.hint')); b.click(spot(i), kind); check('an emptied place gives no second one at %d' % w, count() == '1')
            if k == 3: time.sleep(1); b.shot('lamp-middle-%d' % w)
        check('no praise before the last count was heard at %d' % w, not has('.done')); b.js('(lastAudio.onended(),1)')
        check('all seven ride, praise once at %d' % w, until(lambda: has('.lamp-board.done')) and b.js("document.querySelectorAll('.lamp-rider').length") == 7 and b.js("played.filter(x=>x===%s.lamp.doneAudio).length" % A) == 1)
        check('the board never moved at %d' % w, place == b.js(TOP), '%s %s' % (place, b.js(TOP))); time.sleep(1.4); b.shot('lamp-done-%d' % w)
        check('riders are on the mother at %d' % w, b.js("(()=>{const m=document.querySelector('.lamp-mother').getBoundingClientRect();return [...document.querySelectorAll('.lamp-rider')].every(e=>{const r=e.getBoundingClientRect();return r.bottom>m.top+m.height*.2&&r.bottom<m.top+m.height*.6&&r.left>m.left&&r.right<m.right})})()"))
    b.click('[data-act=restart]'); check('restart', has('.lamp-start') and count() == '0')
    # Keyboard and screen readers click without a pointer; the light follows the focus. The sound is off, so nothing may wait for it.
    # A page of headless Firefox has no focus of its own, so the event is sent by hand.
    b.js("(Store.muted||document.querySelector('#mute').click(),1)"); b.js("(document.querySelector('.lamp-start').focus(),document.activeElement.click(),1)"); check('focus goes to the first place', b.js("document.activeElement.dataset.spot") == '0')
    for k in range(7):
        i = babies()[0]; b.js("(e=>{e.focus();document.hasFocus()||e.dispatchEvent(new FocusEvent('focusin',{bubbles:true}));return 1})(document.querySelector('[data-spot=\"%d\"]'))" % i); check('the light follows the focus, %d' % k, is_open(i) and 'מציץ' in b.js("document.activeElement.getAttribute('aria-label')")); b.js('(document.activeElement.click(),1)')
        check('focus stays, %d' % k, b.js("document.activeElement.dataset.spot") == str(i) and count() == str(k + 1))
    check('keyboard-style clicks finish with the sound off', until(lambda: has('.lamp-board.done'), 7)); b.js("(document.querySelector('#mute').click(),1)")
    b.click('.puzzle-note .action'); check('the opossum sticker', b.js('location.hash') == '#album' and b.js("document.querySelectorAll('.earned').length===1")); b.shot('album-opossum')
    b.size(390, 844); b.go('animal/opossum'); b.js(T.FAKE); b.click('.hero [data-say=screen]'); check('the name speaker says who it is', b.js('played.includes(%s.call.src)' % A)); b.shot('opossum-page-390'); b.click('#back'); check('back to the forest', b.js('location.hash') == '#habitat/forest', b.js('location.hash'))
