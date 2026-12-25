"""The temple page in a real browser. T is browser_test.py: T.check, T.FAKE, T.FILM, T.WIDTH."""
import time
def run(T, b):
    """The orchestra at four widths: the tune is heard and repeated, right and wrong presses, the hint, free play, all four rounds; then the keyboard and no sound."""
    check, J = T.check, b.js; B = "PLACES.find(p=>p.id==='temple').band"; TOP = "(()=>{const r=document.querySelector('.band-board').getBoundingClientRect();return [Math.round(r.top),Math.round(r.width),Math.round(r.height)].join()})()"; tool = '[data-tool={}]'.format
    where = lambda: J('location.hash'); mode = lambda: J("document.querySelector('.band-board').dataset.mode"); has = lambda sel: J("!!document.querySelector('%s')" % sel); count = lambda: J("document.querySelector('#puzzle-count').textContent.match(/\\d+/)[0]"); last = lambda: J('played.at(-1)')
    full = lambda: J("document.querySelectorAll('.band-dots i.full').length"); notes = lambda: J("played.filter(x=>x.includes('temple-note')).map(x=>x.match(/note-(\\w+)/)[1])"); ended = lambda: J('(lastAudio.onended(),1)'); clear = lambda: J('(played.length=0,1)')
    def until(test, limit=6):
        end = time.time() + limit
        while time.time() < end and not test(): time.sleep(.03)
        return test()
    def open_(step=110, seed=7):       # a fixed tune, quicker than in life
        b.go('animal/temple'); J("(%s.step=%d,1)" % (B, step)); J("(Band.rnd=(s=>()=>(s=s*16807%%2147483647)/2147483647)(%d),1)" % seed)
        tune = J("Band.plan(%s.tools,%s.total,(s=>()=>(s=s*16807%%2147483647)/2147483647)(%d))" % (B, B, seed)); b.click('[data-tab=game]'); J(T.FAKE); J("(document.querySelector('.band-board').scrollIntoView({block:'center'}),1)"); return tune
    b.size(1024, 768); b.go('animal/temple'); check('the page opens', J("document.querySelector('h1').textContent.length>3")); film = J(T.FILM); check('temple film plays and seeks', isinstance(film, list) and film[0] > .2 and 100 < film[1] < 190 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]')
    for i in range(6):
        check('card %d has its picture' % (i + 1), J("document.querySelector('.fact img').decode().then(()=>true,()=>false)")); b.shot('temple-fact-%d' % (i + 1))
        if i < 5: b.click('[data-act=next]')
    check('six temple facts', J("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled")); b.click('[data-tab=video]')
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        if T.WIDTH and w != T.WIDTH: continue
        b.size(w, h); all_ = open_(); top = J(TOP); b.shot('band-start-%d' % w); other = lambda n: next(x for x in ('harp', 'lyre', 'cymbals', 'trumpet') if x != n)
        check('whole board fits the screen at %d' % w, J("(()=>{const r=document.querySelector('.band-board').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=document.documentElement.clientWidth})()"))
        check('everything is big enough at %d' % w, J("[...document.querySelectorAll('.band button')].every(e=>e.offsetWidth>=48&&e.offsetHeight>=48)"), str(J("[...document.querySelectorAll('.band button')].map(e=>e.offsetWidth+'x'+e.offsetHeight)")))
        check('nothing overlaps or leaves the board at %d' % w, J("(()=>{const e=[...document.querySelectorAll('.band-tool,.band-free,.band-signs,.band-again')].map(x=>x.getBoundingClientRect()),r=document.querySelector('.band-board').getBoundingClientRect();return e.every((p,i)=>p.left>=r.left&&p.right<=r.right&&p.bottom<=r.bottom&&e.slice(0,i).every(q=>p.left>=q.right||q.left>=p.right||p.top>=q.bottom||q.top>=p.bottom))})()"))
        check('the pictures load at %d' % w, J("Promise.all([...document.querySelectorAll('.band img')].map(i=>i.decode())).then(()=>true,()=>false)")); check('the players wait for the start at %d' % w, J("[...document.querySelectorAll('.band-tool')].every(e=>e.disabled)") and mode() == 'wait')
        check('the sounds are marked as made at %d' % w, J("document.querySelector('.band-made').textContent===%s.madeNote" % B))
        b.click('.band-start', kind); check('start explains aloud at %d' % w, J('played.join()===%s.audio' % B), str(J('played'))); b.click(tool(all_[0]), kind); check('and waits for the end of it at %d' % w, notes() == [])
        ended(); check('then the tune is played at %d' % w, until(lambda: mode() == 'turn') and notes() == all_[:2] and 'turn' in last(), str(J('played')))
        for r in range(4):
            t = all_[:r + 2]
            if r == 1:
                clear(); b.click(tool(t[0]), kind); check('a right press sounds and is counted at %d' % w, notes() == t[:1] and full() == 1); b.click(tool(other(t[1])), kind); check('a wrong one: said at %d' % w, 'miss' in last() and notes() == t[:1] and count() == '1' and mode() == 'talk'); b.shot('band-miss-%d' % w)
                clear(); ended(); check('and the tune comes again from its start at %d' % w, until(lambda: mode() == 'turn', 8) and notes() == t and full() == 0, str(J('played'))); check('no hint yet at %d' % w, not has('.hint'))
                b.click(tool(other(t[0])), kind); ended(); until(lambda: mode() == 'turn', 8); check('after two misses the next one glows at %d' % w, has(tool(t[0]) + '.hint') and J("document.querySelectorAll('.hint').length") == 1); b.shot('band-hint-%d' % w)
                b.click(tool(t[0]), kind); check('and then the one after it at %d' % w, has(tool(t[1]) + '.hint')); clear(); b.click('.band-again', kind); check('the tune can be heard again at %d' % w, until(lambda: mode() == 'turn') and notes() == t and full() == 0)
            if r == 2:
                clear(); b.click('.band-free', kind); check('free play at %d' % w, mode() == 'free' and J("document.querySelector('.band-free').getAttribute('aria-pressed')") == 'true'); [b.click(tool(x), kind) for x in ('harp', 'harp', 'harp', 'trumpet')]; check('every press sounds there at %d' % w, notes() == ['harp', 'harp', 'harp', 'trumpet'] and count() == '2'); b.shot('band-free-%d' % w)
                clear(); b.click('.band-free', kind); check('and back to the tune at %d' % w, until(lambda: mode() == 'turn') and notes() == t)
            clear()
            for i, n in enumerate(t):
                b.click(tool(n), kind)
                if r == 3 and i == 1: b.shot('band-play-%d' % w)
            check('round %d at %d' % (r + 1, w), count() == str(r + 1) and notes()[:r + 2] == t, '%s %s' % (count(), notes()))
            if r < 3: check('one more note at %d' % w, until(lambda: 'more' in last())); clear(); ended(); check('a longer tune at %d' % w, until(lambda: mode() == 'turn', 8) and notes() == all_[:r + 3], str(notes()))
        check('all four play, and it is done once at %d' % w, until(lambda: mode() == 'done') and notes()[5:] == ['harp', 'lyre', 'cymbals', 'trumpet'] and J("played.filter(x=>x===%s.doneAudio).length" % B) == 1, str(J('played'))); check('the board never moved at %d' % w, top == J(TOP), '%s %s' % (top, J(TOP))); time.sleep(.3); b.shot('band-done-%d' % w)
    b.click('[data-act=restart]'); check('restart', has('.band-start') and count() == '0'); b.go('album'); check('the temple sticker', J("document.querySelectorAll('.earned').length===1&&document.querySelector('.earned img').src.endsWith('temple.svg')")); b.shot('album-temple')
    # Keyboard and screen readers click without a pointer; the focus stays where it was.
    all_ = open_(60, 11); J("(document.querySelector('.band-start').focus(),document.activeElement.click(),1)"); check('focus goes to the first player', J("document.activeElement.dataset.tool") == 'harp'); ended()
    for r in range(4):
        until(lambda: mode() == 'turn', 8)
        for n in all_[:r + 2]: J("(()=>{const e=document.querySelector('[data-tool=%s]');e.focus();e.click();return 1})()" % n)
        if r < 3: until(lambda: 'more' in last()); check('focus stays on the player, round %d' % (r + 1), J("document.activeElement.dataset.tool") == all_[r + 1]); ended()
    check('keyboard-style clicks finish', until(lambda: mode() == 'done'))
    # With the sound off every line is over at once: the tune must still wait, and be seen.
    all_ = open_(80, 5); J("(Store.muted=true,1)"); b.click('.band-start'); time.sleep(.5); check('silent: time to look at the start', mode() == 'talk'); seen = []; end = time.time() + 6
    while time.time() < end and mode() != 'turn':
        x = J("[...document.querySelectorAll('.band-tool.on')].map(e=>e.dataset.tool).at(-1)||null")
        if x and (not seen or seen[-1] != x): seen.append(x)
    check('silent: the tune is seen', seen == all_[:2], '%s %s' % (seen, all_[:2])); [b.click(tool(n)) for n in all_[:2]]; check('silent: and goes on', until(lambda: mode() == 'turn' and J("document.querySelectorAll('.band-dots i:not(.none)').length") == 3, 8)); J("(Store.muted=false,1)")
    b.click('.band-again'); b.go('home'); time.sleep(.5); check('leaving during the tune is quiet', where() == '#home')
