"""The tarantula page in a real browser. T is browser_test.py: T.check, T.FAKE, T.FILM, T.WIDTH."""
import time

SEEDED = "(()=>{let s=%d;ANIMALS.find(a=>a.id==='tarantula').maze.rnd=()=>(s=s*16807%%2147483647)/2147483647;return 1})()"
PLAN = "(()=>{let s=%d;return Maze.plan(()=>(s=s*16807%%2147483647)/2147483647)})()"


def run(T, b):
    """Six facts, then the burrow maze at four widths: dragging, pressing, arrow buttons, a wall, the firefly, the silk thread, three mazes, the sticker."""
    check, A = T.check, "ANIMALS.find(a=>a.id==='tarantula')"
    where = lambda: b.js('location.hash'); has = lambda sel: b.js("!!document.querySelector('%s')" % sel); count = lambda: b.js("document.querySelector('#puzzle-count').textContent.match(/\\d+/)[0]")
    heard = lambda f: b.js("played.filter(x=>x===%s).length" % f); at = lambda: int(b.js("document.querySelector('.maze-board').dataset.at")); lit = lambda: b.js("!document.querySelector('.maze-fly').hidden")
    RECT = "(()=>{const r=document.querySelector('%s').getBoundingClientRect();return [r.left,r.top,r.width,r.height].map(Math.round)})()"
    def until(test, limit=6):
        end = time.time() + limit
        while time.time() < end and not test(): time.sleep(.04)
        return test()
    def settle():       # wait until she stands still
        a = None
        while a != (a := b.js("document.querySelector('.maze-spider').style.cssText")): time.sleep(.5)
    def open_(seed): b.go('animal/tarantula'); b.js(SEEDED % seed); b.click('[data-tab=game]'); b.js(T.FAKE); b.js("(document.querySelector('.maze-box').scrollIntoView({block:'center'}),1)"); b.js("Promise.all([...document.querySelectorAll('.maze img')].map(i=>i.decode())).then(()=>1)")
    def step(m, a, c): d = c - a; return 'right' if d == 1 else 'left' if d == -1 else 'down' if d == m['cols'] else 'up'
    def way(m, a, c): return b.js('Maze.way(%s,%d,%d)' % (T.json.dumps(m), a, c))
    def spot(m, c):
        x, y, w, h = b.js("(()=>{const r=document.querySelector('.maze-board').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()"); u, v = b.js('Maze.place(%s).at(%d)' % (T.json.dumps(m), c)); return round(x + u * w / 600), round(y + v * h / 900)
    def drag(kind, pts): b.pointer(kind, [{'type': 'pointerMove', 'x': pts[0][0], 'y': pts[0][1]}, {'type': 'pointerDown', 'button': 0}] + [{'type': 'pointerMove', 'x': x, 'y': y, 'duration': 50} for x, y in pts[1:]] + [{'type': 'pointerUp', 'button': 0}])
    def press(kind, p): b.pointer(kind, [{'type': 'pointerMove', 'x': p[0], 'y': p[1]}, {'type': 'pointerDown', 'button': 0}, {'type': 'pointerUp', 'button': 0}])
    b.size(1024, 768); b.go('animal/tarantula'); film = b.js(T.FILM); check('tarantula film plays and seeks', isinstance(film, list) and film[0] > .2 and 100 < film[1] < 190 and film[2] >= 59 and film[3] == 1280, str(film))
    b.click('[data-tab=facts]')
    for i in range(6):
        ok = b.js("document.querySelector('.fact img').decode().then(()=>1,()=>0)"); check('picture of fact %d' % (i + 1), ok == 1); b.shot('fact-tarantula-%d' % (i + 1))
        if i < 5: b.click('[data-act=next]')
    check('six tarantula facts', b.js("document.querySelector('.count').textContent.startsWith('6 ')&&document.querySelector('[data-act=next]').disabled")); b.click('[data-tab=video]')
    for w, h, kind in ((320, 640, 'touch'), (390, 844, 'touch'), (768, 1024, 'touch'), (1366, 768, 'mouse')):
        if T.WIDTH and w != T.WIDTH: continue
        b.size(w, h); open_(w); mazes = b.js(PLAN % w); box = b.js(RECT % '.maze-board'); b.shot('maze-start-%d' % w)
        check('maze and arrows fit the screen at %d' % w, b.js("(()=>{const r=document.querySelector('.maze-box').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth})()"), str(b.js(RECT % '.maze-box')))
        check('arrows and start are at least 48 px at %d' % w, b.js("[...document.querySelectorAll('.maze-arrow,.maze-start')].every(e=>e.offsetWidth>=48&&e.offsetHeight>=48)"))
        check('a cell is at least 44 px at %d' % w, box[2] * 100 / 600 >= 44, str(box)); check('arrows wait for the start at %d' % w, b.js("[...document.querySelectorAll('.maze-arrow')].every(e=>e.disabled)"))
        m = mazes[0]; press(kind, spot(m, m['doors'][m['start']][0])); check('nothing moves before the start at %d' % w, at() == m['start'])
        b.click('.maze-start', kind); check('start explains aloud at %d' % w, heard(A + '.maze.audio') == 1 and not has('.maze-start'), str(b.js('played')))
        # the first maze: along the way with a finger, a little beside the line
        p = way(m, m['start'], m['goal']); drag(kind, [spot(m, c) for c in p[:4]]); check('she follows the drag at %d' % w, until(lambda: at() == p[3]), '%s %s' % (at(), p))
        thread = "document.querySelector('.maze-thread').getAttribute('d').split('L').length"; n = b.js(thread); b.shot('maze-drag-%d' % w); drag(kind, [spot(m, c) for c in p[3:0:-1]]); check('walking back takes up the silk at %d' % w, until(lambda: at() == p[1]) and b.js(thread) < n, '%s %s' % (b.js(thread), n))
        wall = next(k for k in ('up', 'down', 'left', 'right') if k not in [step(m, p[1], c) for c in m['doors'][p[1]]]); b.click('.maze-' + wall, kind); check('a wall stops her at %d' % w, at() == p[1] and has('.maze-spider.bump') and not lit()); b.click('.maze-' + wall, kind); check('after two misses the firefly shows the way at %d' % w, lit() and at() == p[1]); b.shot('maze-hint-%d' % w)
        far = next(c for c in range(len(m['doors'])) if len(way(m, p[1], c)) > 6 and c not in p and not b.js('Maze.straight(%s,%d,%d)' % (T.json.dumps(m), p[1], c))); press(kind, spot(m, far)); time.sleep(.3); check('a far place behind walls does not pull her at %d' % w, at() == p[1])
        x, y = spot(m, p[1]); X, Y = spot(m, far); drag(kind, [(x, y), (X, Y)]); settle(); check('dragging over walls never lets her jump at %d' % w, at() in range(len(m['doors'])) and b.js("%s" % thread) == len(way(m, m['start'], at())) + 1)
        for a, c in zip(q := way(m, at(), m['goal']), q[1:]): b.click('.maze-' + step(m, a, c), kind); check('arrow button %s at %d' % (step(m, a, c), w), until(lambda: at() == c), '%s %s' % (at(), c))
        check('first maze done at %d' % w, until(lambda: has('.maze-bed.in')) and count() == '1' and heard(A + ".maze.wordsAudio.replace('#',1)") == 1, count()); time.sleep(.5); b.shot('maze-home-%d' % w)
        b.js('(lastAudio.onended(),1)'); m = mazes[1]; check('the second maze comes by itself at %d' % w, until(lambda: not has('.maze-bed.in') and at() == m['start']))
        # the second maze: pressing cells, and two dead ends on purpose
        p = way(m, m['start'], m['goal']); ends = sorted((c for c in range(len(m['doors'])) if len(m['doors'][c]) == 1 and c not in (m['start'], m['goal'])), key=lambda c: len(way(m, m['start'], c)))[:2]; here = m['start']
        for e in ends:
            for c in way(m, here, e)[1:]: press(kind, spot(m, c)); until(lambda: at() == c)
            check('a dead end is only a place to turn at %d' % w, at() == e); here = e
        check('two dead ends bring the firefly at %d' % w, lit()); b.shot('maze-second-%d' % w)
        for c in way(m, here, m['goal'])[1:]: press(kind, spot(m, c)); until(lambda: at() == c)
        check('second maze done at %d' % w, until(lambda: has('.maze-bed.in')) and count() == '2' and heard(A + ".maze.wordsAudio.replace('#',2)") == 1, count())
        check('it goes on even when the words never end at %d' % w, until(lambda: not has('.maze-bed.in'), 10)); m = mazes[2]
        # the third: one long drag to the bed, cutting the corners a little
        p = way(m, m['start'], m['goal']); pts = [spot(m, c) for c in p]; pts = [(x + (3 if i % 2 else -3), y + (4 if i % 3 else -4)) for i, (x, y) in enumerate(pts)]; b.shot('maze-third-%d' % w); drag(kind, pts); check('one long drag leads her home at %d' % w, until(lambda: has('.maze-box.done')), '%s of %s' % (at(), p))
        check('well done, once, at %d' % w, heard(A + '.maze.doneAudio') == 1 and count() == '3'); time.sleep(.5); b.shot('maze-done-%d' % w); check('the board never moved at %d' % w, b.js(RECT % '.maze-board') == box, '%s %s' % (b.js(RECT % '.maze-board'), box))
        b.click('[data-act=restart]'); check('restart at %d' % w, has('.maze-start') and count() == '0')
    # Keyboard and screen readers: the start is clicked without a pointer, then arrow keys on the maze. The sound is off, so the pauses are the game's own.
    b.size(1024, 768); open_(5); b.js("(document.querySelector('.maze-start').focus(),document.activeElement.click(),1)"); check('focus goes to the maze', b.js("document.activeElement.className") == 'maze-board'); b.js('(Store.muted=true,1)'); top = b.js('Math.round(scrollY)')
    for i, m in enumerate(b.js(PLAN % 5)):
        for a, c in zip(q := way(m, m['start'], m['goal']), q[1:]): key = {'up': '\ue013', 'down': '\ue015', 'left': '\ue012', 'right': '\ue014'}[step(m, a, c)]; b.cmd('input.performActions', context=b.ctx, actions=[{'type': 'key', 'id': 'keys', 'actions': [{'type': 'keyDown', 'value': key}, {'type': 'keyUp', 'value': key}]}]); until(lambda: at() == c)
        check('arrow keys lead her through maze %d' % (i + 1), until(lambda: count() == str(i + 1)), '%s %s' % (at(), q)); check('focus stays on the maze %d' % (i + 1), b.js("document.activeElement.className") == 'maze-board')
        if i < 2: until(lambda: not has('.maze-bed.in'), 10)
    check('the page did not scroll under the arrow keys', b.js('Math.round(scrollY)') == top); check('and the end came', has('.maze-box.done')); b.js('(Store.muted=false,1)')
    b.click('.puzzle-note .action'); check('the tarantula sticker', where() == '#album' and b.js("document.querySelectorAll('.earned').length===1")); b.shot('album-tarantula')
    b.size(390, 844); b.go('animal/tarantula'); b.shot('tarantula-page'); b.js(T.FAKE); b.click('.hero [data-say=screen]'); check('the name speaker says who it is', b.js('played.includes(%s.call.src)' % A)); b.click('#back'); check('back to the forest', where() == '#habitat/forest', where())
