'use strict';
// The big trip: a die moves the child's piece along the map, question squares open a card, and mistakes fill the volcano. The only game that can be lost: at five the volcano erupts, a balloon takes the piece away, and a new trip begins. Rules: docs/big-trip-game.md.
window.Trip = (() => {
  // The board's units, the middle of every square and the question squares; the next line is written by tools/film/bigtrip.py, do not edit it by hand.
  const WAY = [[462, 686], [498, 582], [516, 489], [444, 416], [364, 343], [413, 250], [280, 270], [316, 177], [200, 146], [89, 104], [302, 78], [578, 57], [609, 270], [831, 120], [820, 218], [982, 182], [889, 307], [782, 317], [751, 395], [858, 437], [907, 541], [1076, 530], [1111, 364], [1151, 265], [1102, 156], [1222, 135], [1271, 250], [1289, 400], [1360, 562], [1289, 697], [1138, 790]], ASK = [6, 18, 25, 29];
  const W = 1600, H = 850, FULL = 5, ROLLS = [1, 2, 3, 4, '?', 'X', 'X']; // seven equal chances, two of them an X (the user's choice)
  const AGAIN = '<button class="action trip-again">🎈 יוֹצְאִים לְטִיּוּל חָדָשׁ</button>';
  const api = { rnd: Math.random, way: WAY, ask: ASK, size: [W, H], full: FULL, rolls: ROLLS, mount };
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), pickOne = n => Math.floor(api.rnd() * n);
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = pickOne(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const face = f => `<b>${f === 'X' ? '✖' : f}</b>${typeof f === 'number' ? `<i>${'●'.repeat(f)}</i>` : ''}`;
  const picture = p => p[0] === '@' ? `<img src="assets/${p.slice(1)}.svg" alt="">` : `<span class="trip-emoji${/^\d+$/.test(p) ? ' trip-number' : ''}" aria-hidden="true">${p}</span>`;
  // say(text, file, onend, quiet) speaks a line and, unless quiet, shows it under the board; time() is the place in the sound that plays now, fact(id) finds a card.
  function mount(root, cfg, cues, { say, time, fact, onWin }) {
    const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const wait = (ms, f) => setTimeout(() => { if (game.isConnected) f(); }, calm ? Math.min(ms, 60) : ms);
    const file = n => cfg.audio.replace('#', n), line = (n, after) => say(cfg.lines[n], file(n), after);
    root.innerHTML = `<div class="trip-game"><div class="trip-view"><div class="trip-map" style="width:${W}px;height:${H}px"><span class="trip-ring" hidden></span><img class="trip-pawn" src="assets/trip-pawn-cat.svg" alt="" hidden></div><div class="trip-lava" aria-hidden="true"></div><button class="trip-whole" aria-pressed="false" aria-label="כל המפה"><span aria-hidden="true">🗺️</span></button></div>
      <div class="trip-side"><div class="trip-volcano" role="img"><img alt=""></div><button class="trip-die" aria-label="הטלת הקובייה"><span class="trip-face">${face(1)}</span></button></div><div class="trip-card"></div></div>`;
    const game = root.firstElementChild, $ = s => game.querySelector(s), view = $('.trip-view'), map = $('.trip-map'), ring = $('.trip-ring'), pawn = $('.trip-pawn'), wholeButton = $('.trip-whole'), volcano = $('.trip-volcano'), die = $('.trip-die'), card = $('.trip-card');
    let at = 0, level = 0, whole = true, busy = true, who = 'cat', deck = [], ticking = 0;

    // The camera follows the piece, or shows the whole map.
    function look() {
      const w = view.clientWidth, h = view.clientHeight, k = whole ? Math.min(w / W, h / H) : clamp(w / 760, .85, 1.3), [x, y] = WAY[at];
      const go = (size, full, p) => size >= full * k ? (size - full * k) / 2 : clamp(size / 2 - p * k, size - full * k, 0);
      map.style.transform = `translate(${go(w, W, x).toFixed(1)}px,${go(h, H, y).toFixed(1)}px) scale(${k.toFixed(4)})`;
      game.classList.toggle('whole', whole); wholeButton.setAttribute('aria-pressed', whole);
    }
    const stand = () => { const [x, y] = WAY[at]; pawn.style.left = ring.style.left = x + 'px'; pawn.style.top = ring.style.top = y + 'px'; look(); };
    function fill(n) {
      level = n; volcano.firstElementChild.src = `assets/trip-volcano-${n}.svg`; volcano.setAttribute('aria-label', `הר הגעש: שלב ${n} מתוך ${FULL}`); volcano.dataset.level = n;
      if (n) { volcano.classList.remove('up'); void volcano.offsetWidth; volcano.classList.add('up'); }
    }
    const show = f => { die.firstElementChild.innerHTML = face(f); die.dataset.face = f; };
    function ready() { busy = false; game.classList.add('ready'); if (document.activeElement === document.body || card.contains(document.activeElement)) die.focus({ preventScroll: true }); }
    const lock = () => { busy = true; game.classList.remove('ready'); };

    function choose() {
      card.className = 'trip-card open'; card.innerHTML = `<h3 tabindex="-1">מִי יוֹצֵא לְטַיֵּל?</h3><div class="trip-pawns">${Object.entries(cfg.pawns).map(([k, n]) => `<button data-pawn="${k}"><img src="assets/trip-pawn-${k}.svg" alt=""><span>${n}</span></button>`).join('')}</div>`;
    }
    function start(k) {
      who = k; pawn.src = `assets/trip-pawn-${k}.svg`; pawn.hidden = false; close(); at = 0; stand();
      const next = () => { if (at === 0 && !busy) line('how'); };
      wait(700, () => { whole = false; look(); });
      ready(); line(k, error => { if (!error) wait(150, next); });
    }
    const close = () => { clearInterval(ticking); card.className = 'trip-card'; card.innerHTML = ''; };

    function roll() {
      if (busy) return;
      lock(); ring.hidden = true; if (whole) { whole = false; look(); }
      const f = ROLLS[pickOne(ROLLS.length)]; let n = 0; die.classList.add('rolling');
      const spin = () => { if (!calm && n++ < 9) { show(ROLLS[n % 6]); wait(90, spin); } else { die.classList.remove('rolling'); show(f); wait(350, () => land(f)); } };
      spin();
    }
    function land(f) {
      if (f === '?') ask();
      else if (f === 'X') { line('x', error => { if (!error && level === FULL - 1 && !busy) line('full'); }); wait(900, () => rise(2400)); }
      else { line('step-' + f); walk(f); }
    }
    // One square at a time, never past the end.
    function walk(n) {
      if (!n || at === WAY.length - 1) return arrive();
      at++; pawn.classList.remove('hop'); void pawn.offsetWidth; pawn.classList.add('hop'); stand();
      wait(560, () => walk(n - 1));
    }
    function arrive() {
      if (at === WAY.length - 1) return win();
      if (ASK.includes(at)) return wait(250, ask);
      const stop = cfg.stops[at];
      if (stop) wait(300, () => { ring.hidden = false; say(stop[1], file('stop-' + at)); ready(); });
      else ready();
    }
    function rise(pause = 1300) {
      fill(level + 1);
      if (level === FULL) wait(pause, erupt); else ready();
    }

    function ask() {
      if (!deck.length) deck = shuffle(cfg.questions);
      const q = deck.pop(), answers = q.answers, tell = q.fact ? fact(q.fact) : { text: q.why, audio: file('why-' + q.id), image: null };
      card.className = 'trip-card open'; card.dataset.question = q.id;
      card.innerHTML = `<div class="heading"><h3 tabindex="-1">${q.text}</h3><button class="speaker" data-hear aria-label="לשמוע שוב"><span aria-hidden="true">🔊</span></button></div><div class="trip-answers">${answers.map(([p, t], i) => `<button data-answer="${i}">${picture(p)}<span>${t}</span></button>`).join('')}</div>`;
      card.firstElementChild.firstElementChild.focus({ preventScroll: true }); card.scrollIntoView({ block: 'nearest' });
      const buttons = [...card.querySelectorAll('[data-answer]')], mark = i => buttons.forEach((b, k) => b.classList.toggle('now', k === i));
      // While the question is read, the answer that is being said lights up.
      function read() {
        clearInterval(ticking); const c = cues[q.id] || [], mine = ticking = setInterval(() => mark(c.filter(t => t <= time() + .05).length - 1), 80);
        say(q.text + ' ' + answers.map(a => a[1]).join('? ') + '?', file('ask-' + q.id), () => { clearInterval(mine); mark(-1); }, true);
      }
      read();
      card.onclick = e => {
        const b = e.target.closest('button'); if (!b) return;
        if ('hear' in b.dataset) return read();
        if (!b.dataset.answer) return;
        const right = +b.dataset.answer === q.right, text = cfg.lines[right ? 'right-' + (1 + pickOne(3)) : 'wrong'], name = Object.keys(cfg.lines).find(n => cfg.lines[n] === text);
        clearInterval(ticking); mark(-1); card.onclick = null;
        buttons.forEach((x, i) => { x.disabled = true; x.classList.add(i === q.right ? 'right' : x === b ? 'wrong' : 'other'); });
        card.querySelector('.speaker').remove();
        card.insertAdjacentHTML('beforeend', `<p class="trip-verdict">${right ? '⭐' : '💡'} ${right ? text : 'לֹא נוֹרָא!'}</p><div class="trip-why">${tell.image ? `<img src="${tell.image}" alt="">` : ''}<p>${tell.text}</p></div><button class="action trip-next">מַמְשִׁיכִים ←</button>`);
        const next = card.querySelector('.trip-next'); next.focus({ preventScroll: true }); next.scrollIntoView({ block: 'nearest' });
        say(text, file(name), error => { if (!error && next.isConnected) say(tell.text, tell.audio, undefined, true); }, true);
        next.onclick = () => {
          close(); game.scrollIntoView({ block: 'nearest' });
          if (right) { line('step-1'); walk(1); return die.focus({ preventScroll: true }); }
          line(level + 1 === FULL - 1 ? 'full' : 'up'); wait(350, rise);
        };
      };
    }

    function win() {
      ring.hidden = false; pawn.classList.add('glad'); game.classList.add('won'); wait(700, () => { whole = true; look(); }); wait(300, () => { onWin(cfg.lines.win, file('win')); $('.trip-side').insertAdjacentHTML('beforeend', AGAIN); });
    }
    // The eruption: lava over the whole board, the balloon rises, the lava cools into new land with plants, and a new trip is offered. The times are those of the four spoken sentences.
    function erupt() {
      const [, cool = 3.6, grow = 7, again = 9.5] = cues.boom || []; whole = true; look();
      wait(200, () => {
        game.classList.add('boom'); line('boom');
        view.insertAdjacentHTML('beforeend', `<img class="trip-big" src="assets/trip-volcano-5.svg" alt=""><img class="trip-balloon" src="assets/trip-balloon-${who}.svg" alt=""><div class="trip-plants" aria-hidden="true">${['🌱', '🌿', '🌷', '🌳', '🌱', '🌼', '🌴'].map((p, i) => `<span style="left:${4 + i * 14}%;top:${58 + (i * 37) % 30}%">${p}</span>`).join('')}</div>`);
        pawn.hidden = true;
        wait(cool * 1000, () => game.classList.add('cool')); wait(grow * 1000, () => game.classList.add('green'));
        wait(again * 1000, () => { view.insertAdjacentHTML('beforeend', AGAIN); $('.trip-again').focus({ preventScroll: true }); });
      });
    }

    game.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b.dataset.pawn) start(b.dataset.pawn);
      else if (b === die) roll();
      else if (b === wholeButton) { whole = !whole; look(); }
      else if (b.classList.contains('trip-again')) mount(root, cfg, cues, { say, time, fact, onWin });
    });
    new ResizeObserver(look).observe(view);
    fill(0); show(1); choose(); stand();
  }
  return api;
})();
