'use strict';
// The building game: ten stones make a pyramid of four rows, from the bottom up. Drag a stone, or press it and then its place. No timer, no losing.
window.Build = (() => {
  // The board's own units, also used by the pictures (tools/film/pyramids.py): it is 1000 x 1300 and a stone is 190 x 176.
  const W = 1000, H = 1300, SW = 190, SH = 176, BASE = 930, ROWS = 4;
  // Places from the bottom row up; `under` lists the two places that must be full before a stone can rest here.
  function places() {
    const all = [], first = [];
    for (let r = 0; r < ROWS; r++) {
      first[r] = all.length;
      for (let i = 0; i < ROWS - r; i++) all.push({ row: r, x: 120 + r * SW / 2 + i * SW, y: BASE - (r + 1) * SH, under: r ? [first[r - 1] + i, first[r - 1] + i + 1] : [] });
    }
    return all;
  }
  const tray = i => ({ x: 13 + i % 5 * 196, y: i < 5 ? 938 : 1119 });
  function mount(root, cfg, { onLay, onHint, onDone }) {
    const spots = places(), n = spots.length, holds = Array(n).fill(null);
    const at = p => `left:${p.x / W * 100}%;top:${p.y / H * 100}%`, src = s => cfg.stone.replace('#', s);
    root.innerHTML = `<div class="build-board" role="group" aria-label="לוח בניית הפירמידה" style="--ratio:${W / H}"><span class="build-day"></span><img class="build-sun" src="${cfg.sun}" alt=""><img class="build-layer" src="${cfg.ground}" alt=""><img class="build-layer build-cap" src="${cfg.cap}" alt=""><span class="build-sphinx"><img src="${cfg.sphinx}" alt=""><img class="build-wink" src="${cfg.wink}" alt=""></span>${spots.map((p, i) => `<button class="build-place" data-place="${i}" aria-label="שורה ${p.row + 1}, מקום ${i - spots.findIndex(q => q.row === p.row) + 1}" style="${at(p)}"></button>`).join('')}${cfg.signs.map((s, i) => `<button class="build-stone" data-stone="${i}" aria-label="אבן ${i + 1}" aria-pressed="false" style="${at(tray(i))}"><img src="${src(s)}" alt=""></button>`).join('')}</div>`;
    const board = root.firstElementChild, spotEls = [...root.querySelectorAll('.build-place')], stones = [...root.querySelectorAll('.build-stone')];
    let picked = null, held = null, laid = 0;
    const open = i => holds[i] === null && spots[i].under.every(u => holds[u] !== null);
    const put = (s, p) => { stones[s].style.cssText = at(p); };
    function refresh() {
      spotEls.forEach((el, i) => el.classList.toggle('open', open(i)));
      stones.forEach((el, i) => { el.classList.toggle('picked', i === picked); el.setAttribute('aria-pressed', String(i === picked)); });
    }
    const pick = s => { picked = s; refresh(); };
    function flash(els, name) {
      els.forEach(el => { el.classList.remove(name); void el.offsetWidth; el.classList.add(name); });
      setTimeout(() => els.forEach(el => el.classList.remove(name)), 1600);
    }
    // Lays stone s in place i, or sends it back to the sand and shows which stones are needed below.
    function lay(s, i) {
      if (!open(i)) {
        put(s, tray(s)); pick(null);
        const need = [], look = k => spots[k].under.forEach(u => { if (holds[u] === null) { if (open(u)) need.push(spotEls[u]); else look(u); } });
        look(i); flash([...new Set(need)], 'need'); onHint(); return false;
      }
      holds[i] = s; put(s, spots[i]); stones[s].classList.add('laid'); stones[s].disabled = true; spotEls[i].disabled = true;
      picked = null; laid++; refresh(); onLay(laid, n);
      if (laid === n) { board.classList.add('done'); onDone(); }
      return true;
    }
    // The free place nearest to the middle of a dropped stone, if it is close enough to be meant.
    function nearest(p) {
      let best = -1, d = 130;
      spots.forEach((q, i) => { const e = Math.hypot(q.x - p.x, q.y - p.y); if (holds[i] === null && e < d) { best = i; d = e; } });
      return best;
    }
    board.addEventListener('pointerdown', e => {
      const el = e.target.closest('.build-stone');
      if (!el || el.disabled || held || (e.pointerType === 'mouse' && e.button)) return;
      // Its place on the screen, not in the tray: it may still be sliding back when it is caught again.
      const s = +el.dataset.stone, b = board.getBoundingClientRect(), r = el.getBoundingClientRect(), k = W / b.width;
      held = { id: e.pointerId, s, el, x: e.clientX, y: e.clientY, from: { x: (r.left - b.left) * k, y: (r.top - b.top) * k }, pos: null };
      try { el.setPointerCapture(e.pointerId); } catch (err) { /* pointer already gone */ }
    });
    board.addEventListener('pointermove', e => {
      if (!held || e.pointerId !== held.id) return;
      const k = W / board.getBoundingClientRect().width, dx = e.clientX - held.x, dy = e.clientY - held.y;
      if (!held.pos && Math.hypot(dx, dy) < 8) return;
      if (!held.pos) { if (picked !== null) pick(null); held.el.classList.add('held'); }
      held.pos = { x: Math.max(0, Math.min(W - SW, held.from.x + dx * k)), y: Math.max(0, Math.min(H - SH, held.from.y + dy * k)) };
      put(held.s, held.pos);
    });
    const release = drop => e => {
      if (!held || e.pointerId !== held.id) return;
      const { s, el, pos } = held; held = null; el.classList.remove('held');
      if (!pos) { if (drop) pick(picked === s ? null : s); return; } // a press without a drag
      const i = drop ? nearest(pos) : -1;
      if (i < 0) put(s, tray(s)); else lay(s, i);
    };
    board.addEventListener('pointerup', release(true));
    board.addEventListener('pointercancel', release(false));
    board.addEventListener('dragstart', e => e.preventDefault());
    board.addEventListener('click', e => {
      const el = e.target.closest('button'); if (!el) return;
      const keys = !e.detail; // keyboard and screen readers; pointer presses on stones were handled above
      if (el.dataset.stone) {
        if (!keys) return;
        pick(picked === +el.dataset.stone ? null : +el.dataset.stone);
        if (picked !== null) spotEls.find((_, i) => open(i)).focus();
      } else if (picked === null) flash(stones.filter(x => !x.disabled), 'nudge');
      else {
        const s = picked, ok = lay(s, +el.dataset.place);
        if (keys && laid < n) (ok ? stones.find(x => !x.disabled) : stones[s]).focus();
      }
    });
    board.addEventListener('keydown', e => { if (e.key === 'Escape' && picked !== null) { const s = picked; pick(null); stones[s].focus(); } });
    refresh();
  }
  return { mount, places, tray, size: [W, H, SW, SH] };
})();
