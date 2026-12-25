"""The colosseum page in a real browser. T is browser_test.py: T.check, T.FAKE, T.FILM, T.WIDTH."""
import time
def run(T, b):
    check, J = T.check, b.js; P = "PLACES.find(p=>p.id==='colosseum')"; M = P + '.mosaic'; TOP = "(()=>{const r=document.querySelector('.mosaic-board').getBoundingClientRect();return [Math.round(r.top),Math.round(r.width),Math.round(r.height)].join()})()"
    has = lambda sel: J("!!document.querySelector('%s')" % sel); count = lambda: J("document.querySelector('#puzzle-count').textContent.match(/\\d+/)[0]"); last = lambda: J('played.at(-1)'); left = lambda: J("document.querySelectorAll('.mosaic-hole').length"); hole = '[data-hole="{}"]'.format; stone = '[data-stone="{}"]'.format
    holes = lambda: J("[...document.querySelectorAll('.mosaic-hole')].map(e=>{const i=+e.dataset.hole;return [i,Mosaic.colour(Mosaic.pictures[document.querySelector('.mosaic-board').dataset.picture],Math.floor(i/8),i%8)]})")
    wrong = lambda k: J("[...document.querySelectorAll('.mosaic-stone')].map(e=>e.dataset.stone).find(x=>x!=='%s')" % k); picked = lambda: J("document.querySelector('.mosaic-stone.picked')?.dataset.stone||''")
    def until(test, limit=5):
        end = time.time() + limit
        while time.time() < end and not test(): time.sleep(.05)
        return test()
    def open_(): b.go('animal/colosseum'); b.click('[data-tab=game]'); J(T.FAKE); J("(document.querySelector('.mosaic-board').scrollIntoView({block:'center'}),1)")
    def lay(i, k, kind):
        if picked() != k: b.click(stone(k), kind)
        b.click(hole(i), kind)
    b.size(1024, 768); b.go('animal/colosseum'); film = J(T.FILM); check('colosseum film plays and seeks', isinstance(film, list) and film[0] > .2 and 110 < film[1] < 170 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]'); [b.click('[data-act=next]') for _ in range(5)]; check('six colosseum facts', J("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled")); b.click('[data-tab=video]')
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        if T.WIDTH and w != T.WIDTH: continue
        b.size(w, h); open_(); top = J(TOP); b.shot('mosaic-start-%d' % w)
        check('whole board fits the screen at %d' % w, J("(()=>{const r=document.querySelector('.mosaic-board').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth})()"))
        small = J("[...document.querySelectorAll('.mosaic-board button')].map(e=>e.getBoundingClientRect()).filter(r=>r.width<48||r.height<48).length"); check('everything pressed is at least 48 px at %d' % w, small == 0, str(small))
        check('squares wait for the start button at %d' % w, J("[...document.querySelectorAll('.mosaic-hole,.mosaic-stone')].every(e=>e.disabled)"))
        b.click('.mosaic-start', kind); check('start explains aloud at %d' % w, J('played.join()===%s.audio' % M), str(J('played')))
        i, k = holes()[0]; b.click(hole(i), kind); check('a square without a stone calls the box at %d' % w, has('.mosaic-stone.nudge') and left() == 8)
        bad = wrong(k); lay(i, bad, kind); r, c = divmod(i, 8); mirror = '[data-cell="%d"].glow' % (r * 8 + 7 - c); check('a wrong stone falls back and the mirror square glows at %d' % w, left() == 8 and picked() == '' and has(mirror) and has('.mosaic-fall') and not has('.hint')); b.shot('mosaic-miss-%d' % w)
        lay(i, bad, kind); check('second miss lights the right stone at %d' % w, has('.mosaic-stone.hint' + stone(k))); time.sleep(.7); check('nothing is left lying about at %d' % w, not has('.mosaic-fall')); b.shot('mosaic-hint-%d' % w)
        lay(i, k, kind); check('the right stone stays at %d' % w, left() == 7 and has('[data-cell="%d"].laid' % i) and not has('.hint')); check('the stone in the hand stays the same at %d' % w, picked() == k)
        i, k = holes()[0]; b.drag(stone(k), hole(i), kind); check('dragging a stone at %d' % w, left() == 6 and picked() == '', str(left()))
        b.drag(stone(k), '.mosaic-tray', kind, 5); check('a stone dropped in the box goes back at %d' % w, left() == 6)
        i, k = holes()[0]; b.click(stone(k), kind); x, y = J("(()=>{const r=document.querySelector('%s').getBoundingClientRect();return [r.left+r.width/2,r.top-Math.max(2,r.width*.02)]})()" % hole(i)); b.pointer(kind, [{'type': 'pointerMove', 'x': int(x), 'y': int(y)}, {'type': 'pointerDown', 'button': 0}, {'type': 'pointerUp', 'button': 0}]); check('a press just beside a square counts at %d' % w, left() <= 5, str(left()))
        for n, name in enumerate(('fish', 'flower', 'cat')):
            check('picture %s at %d' % (name, w), until(lambda: J("document.querySelector('.mosaic-board').dataset.picture") == name and not has('.alive'), 9) and J("document.querySelector('#puzzle-note').textContent===%s.say" % M)); b.shot('mosaic-%s-%d' % (name, w))
            while left():
                i, k = holes()[0]; lay(i, k, kind)
            check('%s is finished and named at %d' % (name, w), has('.mosaic-board.alive') and count() == str(n + 1) and last() == 'assets/audio/colosseum-picture-%d.m4a' % (n + 1), str(J('played'))); time.sleep(.6); b.shot('mosaic-%s-alive-%d' % (name, w)); J('(lastAudio.onended(),1)')
        check('the end, once, at %d' % w, until(lambda: has('.mosaic-board.done'), 9) and J("played.filter(x=>x===%s.doneAudio).length" % M) == 1); check('the board never moved at %d' % w, top == J(TOP), '%s %s' % (top, J(TOP))); b.shot('mosaic-done-%d' % w)
    b.click('[data-act=restart]'); check('restart', has('.mosaic-start') and count() == '0')
    # Keyboard and screen readers click without a pointer. The sound is off, so the game goes on by its own clock.
    J('(Store.muted=true,1)'); J("(document.querySelector('.mosaic-start').focus(),document.activeElement.click(),1)"); check('focus goes to the stones', J("document.activeElement.classList.contains('mosaic-stone')"))
    for n in range(3):
        check('keyboard: picture %d' % (n + 1), until(lambda: left() > 0 and not has('.alive'), 9) and J("document.activeElement.classList.contains('mosaic-stone')"), J("document.activeElement.className"))
        first = True
        while left():
            i, k = holes()[0]; J("(()=>{const s=document.querySelector('%s');if(!s.matches('.picked')){s.focus();s.click()}const e=document.querySelector('%s');e.focus();e.click();return 1})()" % (stone(k), hole(i)))
            if first and n == 0:
                k2 = holes()[0]; J("(()=>{const s=document.querySelector('%s');s.focus();s.click();if(!document.querySelector('.mosaic-stone.picked'))s.click();const e=document.querySelector('%s');e.focus();e.click();return 1})()" % (stone(wrong(k2[1])), hole(k2[0]))); check('after a keyboard miss the focus is on the stones', J("document.activeElement.classList.contains('mosaic-stone')")); J("(document.querySelector('.mosaic-hole').focus(),1)")
            if first: check('focus stays on a square', J("document.activeElement.classList.contains('mosaic-hole')")); first = False
    check('keyboard-style clicks finish with the sound off', until(lambda: has('.mosaic-board.done'), 9))
    b.click('.puzzle-note .action'); check('the colosseum sticker', J('location.hash') == '#album' and J("document.querySelectorAll('.earned').length===1")); b.shot('album-colosseum')
    J('(Store.muted=false,1)'); b.size(390, 844); b.go('home'); b.click('.tile-countries', 'touch'); b.click('main a.tile[href="#continent/europe"]', 'touch'); b.shot('continent-europe'); b.click('a.tile[href="#animal/colosseum"]', 'touch'); check('home, countries, Europe, colosseum', J('location.hash') == '#animal/colosseum'); b.shot('colosseum-page')
    J(T.FAKE); b.click('[data-say=screen]'); check('the title speaker says what it is', J('played.includes(%s.call.src)' % P)); b.click('#back'); check('back to Europe', J('location.hash') == '#continent/europe')
