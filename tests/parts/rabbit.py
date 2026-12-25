"""The rabbit page in a real browser. T is browser_test.py: T.check, T.FAKE, T.FILM, T.WIDTH."""
import json, time


def run(T, b):
    """Six facts, and the listening game at four widths: right and wrong cards, comparing the sounds, the repeat, the hint, the ending."""
    check, A = T.check, "ANIMALS.find(a=>a.id==='rabbit')"; TOP = "(()=>{const r=document.querySelector('.listen-board').getBoundingClientRect();return [r.top,r.width,r.height].map(v=>Math.round(v*10)/10)})()"
    has = lambda sel: b.js("!!document.querySelector('%s')" % sel); count = lambda: b.js("document.querySelector('#puzzle-count').textContent.match(/\\d+/)[0]"); last = lambda: b.js('played.at(-1)'); where = lambda: b.js('location.hash')
    b.size(1024, 768); b.go('animal/rabbit'); who = b.js(A + '.listen.who'); made = b.js(A + '.listen.made'); names = b.js("Object.fromEntries(%s.listen.who.map(w=>[w,ANIMALS.find(a=>a.id===w).name.replace(/[\\u05B0-\\u05BC\\u05C1\\u05C2\\u05C7]/g,'')]))" % A)
    sounds = b.js("Object.fromEntries(%s.listen.who.map(w=>[w,w==='rabbit'?%s.listen.thump:ANIMALS.find(a=>a.id===w).call.src]))" % (A, A)); owner = {v: k for k, v in sounds.items()}
    asked = lambda: owner.get(last()); label = lambda: b.js("(()=>{const e=document.querySelector('.listen-made');return e.offsetWidth?e.textContent:''})()"); ended = lambda: b.js('(lastAudio.onended(),1)')
    cards = lambda: [next(k for k, v in names.items() if v == n) for n in b.js("[...document.querySelectorAll('.listen-card')].map(e=>e.getAttribute('aria-label'))")]
    card = lambda i: '.listen-card:nth-child(%d)' % (i + 1)
    def until(test, limit=5):
        end = time.time() + limit
        while time.time() < end and not test(): time.sleep(.04)
        return test()
    def open_(): b.go('animal/rabbit'); b.click('[data-tab=game]'); b.js(T.FAKE); b.js("(document.querySelector('.listen-board').scrollIntoView({block:'center'}),1)")
    def answer(press):
        """The right card, and the next sound. Returns who it was."""
        s = asked(); n = int(count()); press(cards().index(s)); time.sleep(.05); ok = count() == str(n + 1) and last().endswith('rabbit-right-%s.m4a' % s) and has('.listen-card.right') and (label() != '') == (s in made)
        ended(); until(lambda: last() != 'assets/audio/rabbit-right-%s.m4a' % s and last() != 'stop'); return s, ok
    film = b.js(T.FILM); check('rabbit film plays and seeks', isinstance(film, list) and film[0] > .2 and 100 < film[1] < 190 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]')
    for i in range(6):
        check('fact %d has its picture' % (i + 1), b.js("document.querySelector('.fact img').decode().then(()=>true,()=>false)")); b.shot('fact-%d' % (i + 1))
        if i < 5: b.click('[data-act=next]')
    check('six rabbit facts', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled"))
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        if T.WIDTH and w != T.WIDTH: continue
        b.size(w, h); open_(); top = b.js(TOP); b.shot('listen-start-%d' % w); press = lambda i: b.click(card(i), kind)
        check('whole board fits the screen at %d' % w, b.js("(()=>{const r=document.querySelector('.listen-board').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth})()"))
        small = b.js("[...document.querySelectorAll('.listen-board button')].map(e=>[e.className,e.offsetWidth,e.offsetHeight]).filter(e=>e[1]<48||e[2]<48)"); check('ears and cards are big enough at %d' % w, not small, str(small))
        check('all waits for the start button at %d' % w, b.js("[...document.querySelectorAll('.listen-board button:not(.listen-start)')].every(e=>e.disabled)"))
        b.click('.listen-start', kind); check('start explains aloud at %d' % w, b.js('played.join()===%s.listen.audio' % A), str(b.js('played')))
        b.click(card(0), kind); check('a card pressed before the first sound only brings the sound at %d' % w, asked() is not None and count() == '0' and not has('.miss'), last())
        s = asked(); check('ears move and waves come in at %d' % w, has('.hearing') and b.js("getComputedStyle(document.querySelector('.listen-waves')).visibility") == 'visible' and label() == ''); time.sleep(.3); b.shot('listen-hear-%d' % w)
        b.click('.listen-rabbit', kind); check('the ears repeat the sound at %d' % w, b.js("played.filter(x=>x===%s).length" % json.dumps(sounds[s])) == 2 and asked() == s)
        ended(); check('the ears rest after it at %d' % w, until(lambda: not has('.hearing')))
        c = cards(); check('three different cards, one of them right, at %d' % w, len(set(c)) == 3 and s in c, str(c)); bad = [i for i in range(3) if c[i] != s]
        press(bad[0]); check('a wrong card: said, nothing is counted at %d' % w, 'miss' in last() and count() == '0' and has(card(bad[0]) + '.miss'))
        ended(); check('then the sound of the chosen animal at %d' % w, until(lambda: asked() == c[bad[0]]) and has(card(bad[0]) + '.sounding')); check('its label only when it was made in a computer at %d' % w, (label() != '') == (c[bad[0]] in made), label()); b.shot('listen-miss-%d' % w)
        ended(); check('and the mystery again at %d' % w, until(lambda: asked() == s) and has('.hearing') and label() == ''); check('no hint yet at %d' % w, not has('.gone'))
        press(bad[0]); check('after two misses the other wrong card fades at %d' % w, has(card(bad[1]) + '.gone') and b.js("document.querySelector('%s').disabled" % card(bad[1])) and b.js("document.querySelectorAll('.gone').length") == 1); time.sleep(.5); b.shot('listen-hint-%d' % w)
        ended(); until(lambda: has('.sounding')); ended(); until(lambda: asked() == s); order = []
        for i in range(6):
            who_, ok = answer(press); order.append(who_); check('answer %d (%s) at %d' % (i + 1, who_, w), ok, str(b.js('played.slice(-4)')))
            if i == 2: time.sleep(.4); b.shot('listen-middle-%d' % w)
            if i < 5: check('the next sound comes by itself at %d' % w, asked() is not None and not has('.gone') and not has('.right'), last())
        check('each animal once at %d' % w, sorted(order) == sorted(who), str(order))
        check('well done, once, at %d' % w, until(lambda: has('.listen-board.done')) and b.js("played.filter(x=>x===%s.listen.doneAudio).length" % A) == 1); check('the board never moved at %d' % w, top == b.js(TOP), '%s %s' % (top, b.js(TOP))); time.sleep(.3); b.shot('listen-done-%d' % w)
    b.click('[data-act=restart]'); check('restart', has('.listen-start') and count() == '0')
    # Keyboard and screen readers click without a pointer; the focus stays in the game.
    focus = lambda: b.js("document.activeElement.className"); key = lambda i: b.js("(()=>{const e=document.querySelector('%s');e.focus();e.click();return 1})()" % card(i))
    b.js("(document.querySelector('.listen-start').focus(),document.activeElement.click(),1)"); check('focus goes to the ears', focus() == 'listen-rabbit'); b.js("(document.activeElement.click(),1)")
    for i in range(6):
        _, ok = answer(key); check('keyboard-style answer %d' % (i + 1), ok)
        if i == 0: check('focus stays on a card', 'listen-card' in focus(), focus())
    check('keyboard-style clicks finish', until(lambda: has('.listen-board.done'))); check('focus is not lost at the end', focus() == 'listen-rabbit', focus())
    b.click('.puzzle-note .action'); check('the rabbit sticker', where() == '#album' and b.js("document.querySelectorAll('.earned').length===1")); b.shot('album-rabbit')
    # With the sound off everything goes on, more slowly than at once, and a crossed speaker says why it is quiet.
    b.js('(Store.muted=true,1)'); b.size(390, 844); b.go('animal/rabbit'); b.js('(Store.muted=true,1)'); b.click('[data-tab=game]'); b.click('.listen-start', 'touch'); check('sound off: the ears still move', until(lambda: has('.hearing.muted'))); b.shot('listen-muted')
    for i in range(6):
        for k in range(3):
            if count() == str(i) and b.js("!document.querySelector('%s').disabled" % card(k)): b.click(card(k), 'touch'); time.sleep(.1)
        check('sound off: answer %d' % (i + 1), count() == str(i + 1), count()); until(lambda: not has('.right') or has('.done'))
    check('sound off: the end', until(lambda: has('.listen-board.done'))); b.js('(Store.muted=false,1)')
    b.go('habitat/field'); b.click('a.tile[href="#animal/rabbit"]'); check('field, rabbit', where() == '#animal/rabbit'); b.shot('rabbit-page'); b.js(T.FAKE); b.click('.hero [data-say=screen]'); check('the name speaker says who it is', b.js('played.includes(%s.call.src)' % A)); b.click('#back'); check('back to the field', where() == '#habitat/field', where())
