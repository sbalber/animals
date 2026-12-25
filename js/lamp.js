'use strict';
// The night game: a round light follows the finger or the mouse through a dark forest. A young opossum in the light looks out; a press sends it to its mother's back. No timer, no losing.
window.Lamp = (() => {
  // The board's own units, 1000 x 1300, like the picture drawn by tools/film/opossum.py. Hiding places: what stands in front, and the middle.
  const W = 1000, H = 1300, SPOTS = [
    ['leaves', 262, 150], ['nest', 520, 184], ['leaves', 742, 140], ['hollow', 125, 388], ['leaves', 492, 412], ['hollow', 872, 388],
    ['fern', 215, 610], ['rock', 510, 640], ['bush', 795, 612], ['mushroom', 145, 838], ['log', 470, 856], ['flowers', 820, 838]
  ];
  // Where each rider's feet stand on the mother: four along her back, three lower on her side.
  const SLOTS = [[554, 1094], [498, 1083], [441, 1078], [386, 1092], [526, 1119], [469, 1112], [411, 1115]];
  const FACE = 16, OPEN = .8; // the face is a little above the middle of its place; how deep in the light it must be
  // The light is a fifth of the board, but never smaller than 72 pixels: a finger must not cover it.
  const radius = width => Math.max(W / 5, 72 * W / width);
  const lit = (light, [, x, y], r) => Math.hypot(light[0] - x, light[1] - y + FACE) <= r * OPEN;
  // Who sits where: `total` young ones and, in the empty places, one guest each.
  function plan(total, guests, rnd = Math.random) {
    const order = SPOTS.map((_, i) => i), out = [];
    for (let i = order.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; }
    order.forEach((spot, k) => { out[spot] = k < total ? 'baby' : guests[(k - total) % guests.length]; });
    return out;
  }
  function mount(root, cfg, ui) {
    const who = plan(cfg.total, Object.keys(cfg.guests), cfg.rnd), found = SPOTS.map(() => false);
    const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, wait = (ms, f) => setTimeout(() => { if (board.isConnected) f(); }, ms);
    const at = (x, y) => `left:${(x / W * 100).toFixed(2)}%;top:${(y / H * 100).toFixed(2)}%`;
    const label = (i, more = '') => `מחבוא ${i + 1}, ${cfg.names[SPOTS[i][0]]}${more}`;
    root.innerHTML = `<div class="lamp-board waiting" role="group" aria-label="היער בלילה" style="background-image:url('${cfg.forest}')">${SPOTS.map(([kind, x, y], i) => `<button class="lamp-spot" data-spot="${i}" aria-label="${label(i)}" disabled style="${at(x, y)}"><span class="lamp-box"><img class="lamp-${who[i] === 'baby' ? 'baby' : 'guest'}" src="${who[i] === 'baby' ? cfg.baby : cfg.guest.replace('#', who[i])}" alt=""><img class="lamp-hide" src="${cfg.hide.replace('#', kind)}" alt=""></span></button>`).join('')}<div class="lamp-dark"></div>${SPOTS.map(([, x, y], i) => who[i] === 'baby' ? `<span class="lamp-eyes" data-eyes="${i}" style="${at(x, y - 29)};--late:${-(i * 1.7 % 5).toFixed(1)}s"></span>` : '').join('')}<img class="lamp-torch" src="${cfg.torch}" alt=""><span class="lamp-mother"><img src="${cfg.mother}" alt="אימא אופוסום מחכה לגורים"><img class="lamp-glad" src="${cfg.motherGlad}" alt=""></span><button class="lamp-start"><span aria-hidden="true">▶</span> מַתְחִילִים</button></div>`;
    const board = root.firstElementChild, spots = [...root.querySelectorAll('.lamp-spot')], mother = root.querySelector('.lamp-mother'), eyes = i => root.querySelector(`[data-eyes="${i}"]`);
    let light = [500, 560], riders = 0, misses = 0, started = false, armed = -1, down = null, moved = false;
    const over = () => riders === cfg.total;
    function shine([x, y]) {
      light = [Math.min(W, Math.max(0, x)), Math.min(H, Math.max(0, y))];
      const r = radius(board.clientWidth), k = board.clientWidth / W;
      for (const [name, v] of [['--x', light[0]], ['--y', light[1]], ['--r', r]]) board.style.setProperty(name, (v * k).toFixed(1) + 'px');
      if (!started) return;
      spots.forEach((el, i) => {
        if (who[i] !== 'baby' || found[i]) return;
        const open = lit(light, SPOTS[i], r);
        if (el.classList.contains('open') === open) return;
        el.classList.toggle('open', open); eyes(i).classList.toggle('off', open); el.setAttribute('aria-label', label(i, open ? ': גור מציץ!' : ''));
      });
    }
    const centre = i => [SPOTS[i][1], SPOTS[i][2] - FACE];
    // Under a finger the light stands a little higher, so that it can be seen.
    const point = e => { const b = board.getBoundingClientRect(), k = W / b.width; return [(e.clientX - b.left) * k, (e.clientY - b.top) * k - (e.pointerType === 'mouse' ? 0 : radius(b.width) * .6)]; };
    function find(i) {
      const el = spots[i], [x, y] = SLOTS[riders], rider = document.createElement('img');
      found[i] = true; riders++; misses = 0; board.querySelectorAll('.hint').forEach(h => h.classList.remove('hint'));
      el.classList.remove('open'); el.classList.add('empty'); el.setAttribute('aria-label', label(i, ': הגור כבר על הגב')); eyes(i).remove();
      rider.className = 'lamp-rider'; rider.src = cfg.rider; rider.alt = ''; rider.style.cssText = at(SPOTS[i][1], SPOTS[i][2] + 40) + `;z-index:${7 + (riders > 4)}`;
      board.append(rider); void rider.offsetWidth; rider.style.cssText = at(x, y) + `;z-index:${7 + (riders > 4)}`;
      wait(calm ? 0 : 800, () => { rider.classList.add('home'); mother.classList.remove('glad'); void mother.offsetWidth; mother.classList.add('glad'); });
      ui.show(riders);
      // The last count is heard to its end before the praise; if something cut it off, the praise comes anyway.
      let ended = false; const end = () => { if (!ended) { ended = true; board.classList.add('done'); ui.done(); } }, early = Date.now() + 1500;
      ui.say(cfg.words[riders - 1], cfg.wordsAudio.replace('#', riders), () => { if (over()) wait(Math.max(0, early - Date.now()), end); });
      if (over()) wait(5000, end);
    }
    function boo(i) {
      const el = spots[i]; el.classList.remove('boo'); void el.offsetWidth; el.classList.add('boo'); wait(1600, () => el.classList.remove('boo'));
      if (found[i]) return;
      el.setAttribute('aria-label', label(i, ': ' + cfg.guests[who[i]]));
      if (++misses > 1) eyes(who.findIndex((w, k) => w === 'baby' && !found[k])).classList.add('hint');
    }
    board.addEventListener('pointerdown', e => {
      if (!started || down !== null || (e.pointerType === 'mouse' && e.button)) return;
      const el = e.target.closest('.lamp-spot'); down = e.pointerId; moved = [e.clientX, e.clientY];
      armed = el && el.classList.contains('open') ? +el.dataset.spot : -1; shine(point(e));
    });
    // A mouse leads the light without holding the button: easier for small hands.
    board.addEventListener('pointermove', e => {
      if (!started || (e.pointerType !== 'mouse' && e.pointerId !== down)) return;
      if (Array.isArray(moved) && down !== null && Math.hypot(e.clientX - moved[0], e.clientY - moved[1]) > 14) moved = true;
      shine(point(e));
    });
    for (const n of ['pointerup', 'pointercancel']) addEventListener(n, function up(e) { if (!board.isConnected) removeEventListener(n, up); else if (e.pointerId === down) down = null; });
    board.addEventListener('focusin', e => { const el = e.target.closest('.lamp-spot'); if (el && started && down === null) shine(centre(+el.dataset.spot)); });
    board.addEventListener('click', e => {
      const el = e.target.closest('button'); if (!el || el.disabled) return;
      if (el === board.querySelector('.lamp-start')) {
        started = true; board.classList.remove('waiting'); el.remove(); spots.forEach(b => { b.disabled = false; });
        shine(light); if (!e.detail) spots[0].focus();
        ui.say(cfg.say, cfg.audio); return;
      }
      if (over() || (e.detail && moved === true)) return;
      const i = +el.dataset.spot, ready = e.detail ? armed === i : el.classList.contains('open');
      shine(centre(i));
      if (who[i] !== 'baby' || found[i]) boo(i); else if (ready) find(i); // in the dark the first press only brings the light
    });
    board.addEventListener('dragstart', e => e.preventDefault());
    new ResizeObserver(() => shine(light)).observe(board);
    shine(light);
  }
  return { mount, plan, lit, radius, spots: SPOTS, slots: SLOTS, size: [W, H] };
})();
