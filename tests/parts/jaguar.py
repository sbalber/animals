"""The jaguar page in a real browser: six facts, and the memory game at four widths. T is browser_test.py: T.check, T.FAKE, T.FILM, T.WIDTH."""
import time


def run(T, b):
    check, J = T.check, b.js; G = "ANIMALS.find(a=>a.id==='jaguar').pairs"; card = '[data-card="{}"]'.format
    box = lambda: J("(()=>{const r=document.querySelector('.pairs-board').getBoundingClientRect();return [r.top,r.left,r.width,r.height].map(Math.round)})()")
    has = lambda sel: J("!!document.querySelector('%s')" % sel); count = lambda: J("document.querySelector('#puzzle-count').textContent.match(/\\d+/)[0]"); heard = lambda k: J("played.filter(x=>x.includes('%s')).length" % k)
    faces = lambda: J("[...document.querySelectorAll('.pairs-face')].map(e=>e.getAttribute('src').match(/card-(\\w+)/)[1])"); label = lambda i: J("document.querySelector('[data-card=\"%d\"]').getAttribute('aria-label')" % i); is_open = lambda i: has(card(i) + '.open')
    note = lambda: J("document.querySelector('#puzzle-note').textContent")

    def until(test, limit=5):
        end = time.time() + limit
        while time.time() < end and not test(): time.sleep(.04)
        return test()

    def open_(): b.go('animal/jaguar'); b.click('[data-tab=game]'); J(T.FAKE); J("(document.querySelector('.pairs-board').scrollIntoView({block:'center'}),1)")
    b.size(1024, 768); b.go('animal/jaguar'); film = J(T.FILM); check('jaguar film plays and seeks', isinstance(film, list) and film[0] > .2 and 100 < film[1] < 190 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]')
    for i in range(6):
        check('fact %d has its picture and sound' % (i + 1), J("document.querySelector('.fact img').decode().then(()=>true,()=>false)") and J("document.querySelector('.count').textContent.startsWith('%d ')" % (i + 1))); b.shot('jaguar-fact-%d' % (i + 1))
        if i < 5: b.click('[data-act=next]')
    check('six jaguar facts', J("document.querySelector('[data-act=next]').disabled")); b.click('[data-tab=video]')
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        if T.WIDTH and w != T.WIDTH: continue
        b.size(w, h); open_(); place = box(); b.shot('pairs-start-%d' % w)
        check('whole board fits the screen at %d' % w, place[0] >= 0 and place[0] + place[3] <= h, str(place))
        check('cards are big enough at %d' % w, J("[...document.querySelectorAll('.pairs-card')].every(e=>e.offsetWidth>=48&&e.offsetHeight>=48)"))
        check('%d cards in a row at %d' % (4 if w > h else 3, w), J("[...document.querySelectorAll('.pairs-card')].filter(e=>e.offsetTop===document.querySelector('.pairs-card').offsetTop).length") == (4 if w > h else 3))
        check('pictures load at %d' % w, J("Promise.all([...document.querySelectorAll('.pairs-board img')].map(i=>i.decode())).then(()=>true,()=>false)"))
        check('cards wait for the start button at %d' % w, J("[...document.querySelectorAll('.pairs-card')].every(e=>e.disabled)"))
        b.click('.pairs-start', kind); check('start explains aloud at %d' % w, J('played.join()===%s.audio' % G), str(J('played')))
        f = faces(); twin = lambda i: next(k for k in range(12) if k != i and f[k] == f[i]); other = lambda i: [k for k in range(12) if f[k] != f[i]]
        check('six pairs, closed, at %d' % w, sorted(f) == sorted(list(set(f)) * 2) and len(set(f)) == 6 and not has('.open') and label(4) == 'קלף סגור 5', str(f))
        b.click(card(0), kind); check('a card opens and says what it is at %d' % w, is_open(0) and label(0) == J("%s.names['%s']" % (G, f[0])), label(0))
        b.click(card(0), kind); check('pressing it again does nothing at %d' % w, is_open(0) and J("document.querySelectorAll('.open').length") == 1)
        x = other(0); b.click(card(x[0]), kind); time.sleep(.45); check('two unlike cards stay to be looked at, at %d' % w, is_open(0) and is_open(x[0]) and count() == '0'); b.shot('pairs-miss-%d' % w)
        check('and turn back at %d' % w, until(lambda: not has('.open')) and label(0) == 'קלף סגור 1')
        # A press during the look: too soon is ignored, later it turns the two back and opens the new one.
        b.click(card(0), kind); b.click(card(x[1]), kind); b.click(card(x[2]), kind); check('a quick press is ignored at %d' % w, is_open(0) and not is_open(x[2])); time.sleep(.5); b.click(card(x[2]), kind); check('a later press goes on at %d' % w, not is_open(0) and is_open(x[2]) and J("document.querySelectorAll('.open').length") == 1)
        check('no hint yet at %d' % w, not has('.hint')); bad = other(x[2])[0]; b.click(card(bad), kind); until(lambda: not has('.open'))
        b.click(card(0), kind); check('after three misses the partner glows at %d' % w, has(card(twin(0)) + '.hint') and J("document.querySelectorAll('.hint').length") == 1); time.sleep(.6); b.shot('pairs-hint-%d' % w)
        b.click(card(twin(0)), kind); check('a pair stays, is named and counted at %d' % w, is_open(0) and is_open(twin(0)) and count() == '1' and heard('jaguar-pair-' + f[0]) == 1 and note() == J("%s.finds['%s']" % (G, f[0])) and not has('.hint'), note())
        b.click(card(0), kind); check('a found card is at rest at %d' % w, is_open(0) and count() == '1' and label(0).endswith('זוג'))
        b.click('[data-say=panel]', kind); check('the speaker repeats how to play at %d' % w, J('played.at(-1)===%s.audio' % G)); J("(document.querySelector('.pairs-board').scrollIntoView({block:'center'}),1)")
        done = 1
        for i in range(12):
            if is_open(i): continue
            b.click(card(i), kind); b.click(card(twin(i)), kind); done += 1; check('pair %d at %d' % (done, w), count() == str(done), count())
            if done == 4: time.sleep(.6); b.shot('pairs-middle-%d' % w)
        check('the ending waits for the last sentence at %d' % w, not has('.pairs-board.done')); J('(lastAudio.onended(),1)')
        check('all pairs, the sticker once, at %d' % w, until(lambda: has('.pairs-board.done')) and heard('jaguar-done') == 1); check('the board never moved at %d' % w, place == box(), '%s %s' % (place, box())); time.sleep(.5); b.shot('pairs-done-%d' % w); time.sleep(4.5); check('and only once at %d' % w, heard('jaguar-done') == 1)
    b.click('[data-act=restart]'); check('restart', has('.pairs-start') and count() == '0')
    # Keyboard and screen readers click without a pointer; the focus stays on the card. The sound is off here.
    J("(Store.muted=true,document.querySelector('.pairs-start').focus(),document.activeElement.click(),1)"); check('focus goes to the first card', J("document.activeElement.dataset.card") == '0'); f = faces()
    for i in range(12):
        if is_open(i): continue
        for k in (i, next(k for k in range(12) if k != i and f[k] == f[i])): J("(()=>{const e=document.querySelector('[data-card=\"%d\"]');e.focus();e.click();return 1})()" % k); check('focus stays on card %d' % (k + 1), J("document.activeElement.dataset.card") == str(k))
    check('keyboard-style clicks finish, without sound', until(lambda: has('.pairs-board.done'))); J("(Store.muted=false,1)")
    b.click('.puzzle-note .action'); check('the jaguar sticker', J("location.hash==='#album'&&document.querySelectorAll('.earned').length===1&&document.querySelector('.earned img').src.endsWith('jaguar.svg')")); b.shot('album-jaguar')
    b.size(390, 844); b.go('home'); b.click('.tile-habitats', 'touch'); b.click('main a.tile[href="#habitat/forest"]', 'touch'); b.click('a.tile[href="#animal/jaguar"]', 'touch'); check('home, habitats, forest, jaguar', J("location.hash==='#animal/jaguar'")); b.shot('jaguar-page')
    J(T.FAKE); b.click('.hero [data-say=screen]'); check('the name speaker says who it is', J("played.includes(ANIMALS.find(a=>a.id==='jaguar').call.src)")); b.click('#back'); check('back to the forest', J("location.hash==='#habitat/forest'"))
