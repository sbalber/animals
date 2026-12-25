'use strict';
// The mosaic game: the left half of a picture is laid, and the child fills the holes of the right half as in a mirror. Pick a stone and press a square, or drag it there. No timer, no losing.
window.Mosaic = (() => {
  // The board's own units, 1000 x 1350: 8 x 9 squares of 120, and under them the box with the stones.
  const W = 1000, H = 1350, CELL = 120, EDGE = 20, COLS = 8, ROWS = 9, TRAY = { y: 1132, size: 196, step: 240, x: 42 };
  // A stone's colour and the mark that tells it apart without colours: [colour, name, mark, colour of the mark].
  const STONES = {
    b: ['#62accf', 'כחול', '<circle cx="50" cy="50" r="17" fill="none" stroke-width="9"/>', '#2f7298'],
    o: ['#ef8d3e', 'כתום', '<path d="M50 31L70 66H30Z" stroke-width="9" fill="none"/>', '#a9520f'],
    w: ['#fbf4e2', 'לבן', '<path d="M50 32V68M32 50H68" stroke-width="10"/>', '#bba67a'],
    k: ['#413a49', 'שחור', '<path d="M50 32L68 50L50 68L32 50Z" stroke-width="8" fill="none"/>', '#a79fb3'],
    r: ['#db4f3f', 'אדום', '<path d="M34 34H66V66H34Z" stroke-width="9" fill="none"/>', '#8a2219'],
    y: ['#f4c343', 'צהוב', '<path d="M50 29L56 44L72 45L60 55L64 71L50 62L36 71L40 55L28 45L44 44Z" stroke-width="4"/>', '#a8770d'],
    g: ['#64a653', 'ירוק', '<path d="M32 68C30 44 46 32 68 32C70 54 56 70 32 68ZM32 68L54 46" stroke-width="7" fill="none"/>', '#2f6a26'],
    c: ['#8d95a4', 'אפור', '<path d="M36 34V66M50 34V66M64 34V66" stroke-width="8"/>', '#4d5463']
  };
  // The left half of every picture, row by row; the right half is its mirror. `holes` squares of the right half are left for the child.
  const PICTURES = {
    fish: { rows: ['bbbo', 'bboo', 'bbko', 'booo', 'ooww', 'booo', 'bboo', 'bbbo', 'boob'], back: 'b', holes: 8 },
    flower: { rows: ['brrb', 'rrry', 'bryy', 'rrry', 'brrg', 'bbbg', 'ggbg', 'bggg', 'bbbg'], back: 'b', holes: 9 },
    cat: { rows: ['ycyy', 'yccy', 'yccc', 'cccc', 'cckc', 'cccc', 'ccwk', 'ycww', 'yycc'], back: 'y', holes: 10 }
  };
  const colours = p => [...new Set(p.rows.join(''))];
  const colour = (p, row, col) => p.rows[row][col < COLS / 2 ? col : COLS - 1 - col];
  const spot = (row, col) => ({ x: EDGE + col * CELL, y: EDGE + row * CELL });
  // Chooses the empty squares: only on the right, never side by side, so a finger has room; every colour of the box is needed at least once.
  function plan(p, rnd = Math.random) {
    for (;;) {
      const free = []; for (let r = 0; r < ROWS; r++) for (let c = COLS / 2; c < COLS; c++) free.push([r, c]);
      const out = [], take = list => { const q = list[Math.floor(rnd() * list.length)]; out.push(q); for (let i = free.length - 1; i >= 0; i--) if (Math.abs(free[i][0] - q[0]) + Math.abs(free[i][1] - q[1]) < 2) free.splice(i, 1); };
      for (const k of colours(p)) { const same = free.filter(([r, c]) => colour(p, r, c) === k); if (same.length) take(same); }
      while (out.length < p.holes && free.length) take(free);
      if (out.length === p.holes && colours(p).every(k => out.some(([r, c]) => colour(p, r, c) === k))) return out.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    }
  }
  const at = (x, y) => `left:${x / W * 100}%;top:${y / H * 100}%`;
  // One stone; seed turns it a little, as stones laid by hand are never quite straight.
  function stone(k, seed = 0) {
    const [fill, , mark, ink] = STONES[k], j = n => ((seed * 37 + n * 53) % 9) - 4;
    return `<svg viewBox="0 0 100 100" aria-hidden="true"><path d="M${9 + j(1) / 2} ${8 + j(2) / 2}L${91 + j(3) / 2} ${9 + j(4) / 2}L${92 + j(5) / 2} ${91 + j(6) / 2}L${8 + j(7) / 2} ${92 + j(8) / 2}Z" fill="${fill}" stroke="${fill}" stroke-width="9" stroke-linejoin="round"/><path d="M12 84V12H84" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".45"/><path d="M90 20V91H18" fill="none" stroke="#2b1d10" stroke-width="5" stroke-linecap="round" opacity=".22"/><g fill="${ink}" stroke="${ink}" stroke-linecap="round" stroke-linejoin="round" opacity=".75">${mark}</g></svg>`;
  }
  const STAR = '<svg viewBox="-30 -30 60 60" aria-hidden="true"><path d="M0 -28L7 -7L28 0L7 7L0 28L-7 7L-28 0L-7 -7Z" fill="#ffd93b" stroke="#fff" stroke-width="3"/></svg>';
  const EXTRA = {
    fish: [[170, 300], [830, 220], [120, 660], [880, 700], [250, 900], [760, 930]].map(([x, y], i) => `<i class="mosaic-bubble" style="${at(x, y)};animation-delay:${i * .28}s"></i>`).join(''),
    flower: `<svg class="mosaic-bee" viewBox="-50 -40 100 80" style="${at(690, 90)}" aria-hidden="true"><ellipse cx="-6" cy="-20" rx="13" ry="20" fill="#fff" opacity=".9" transform="rotate(-24 -6 -20)"/><ellipse cx="12" cy="-20" rx="13" ry="20" fill="#fff" opacity=".9" transform="rotate(20 12 -20)"/><ellipse rx="30" ry="20" fill="#f4c343" stroke="#413a49" stroke-width="4"/><path d="M-10 -18V18M6 -19V19" stroke="#413a49" stroke-width="8"/><circle cx="21" cy="-4" r="4" fill="#413a49"/><path d="M14 7q6 5 11 0" stroke="#413a49" stroke-width="3" fill="none" stroke-linecap="round"/></svg>`,
    cat: `<svg class="mosaic-whiskers" viewBox="0 0 960 1080" style="${at(EDGE, EDGE)}" aria-hidden="true"><path d="M250 800L40 760M250 850L30 860M710 800L920 760M710 850L930 860" stroke="#fffdf6" stroke-width="16" stroke-linecap="round"/></svg>`
  };
  function mount(root, cfg, ui, rnd = Math.random) {
    const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, wait = (ms, f) => setTimeout(() => { if (board.isConnected) f(); }, calm ? Math.min(ms, 900) : ms);
    root.innerHTML = `<div class="mosaic-board waiting" role="group" aria-label="לוח הפסיפס" tabindex="-1" style="--ratio:${W / H}"><div class="mosaic-picture"></div><div class="mosaic-tray" role="group" aria-label="קופסת האבנים"></div><button class="mosaic-start"><span aria-hidden="true">▶</span> מַתְחִילִים</button></div>`;
    const board = root.firstElementChild, picture = root.querySelector('.mosaic-picture'), tray = root.querySelector('.mosaic-tray');
    let turn = 0, pic, holes = [], cells = [], stones = [], picked = null, misses = 0, left = 0, busy = true, keys = false, held = null, dragged = false;
    const again = (el, name, ms) => { el.classList.remove(name); void el.offsetWidth; el.classList.add(name); clearTimeout(el[name]); el[name] = setTimeout(() => el.classList.remove(name), ms); };
    function deal() {
      const name = cfg.pictures[turn]; pic = PICTURES[name]; holes = plan(pic, rnd); left = holes.length; misses = 0; picked = null; cells = [];
      board.dataset.picture = name; board.classList.remove('alive'); let html = '';
      for (let r = 0; r < ROWS; r++) for (let c = 0; c < COLS; c++) {
        const k = colour(pic, r, c), p = spot(r, c), i = r * COLS + c, hole = holes.some(q => q[0] === r && q[1] === c), look = `${at(p.x, p.y)};--row:${r};--col:${c}`;
        html += hole ? `<button class="mosaic-hole" data-hole="${i}" disabled aria-label="משבצת ריקה, שורה ${r + 1}, טור ${c - COLS / 2 + 1}. במראה: ${STONES[k][1]}" style="${at(p.x + CELL / 2, p.y + CELL / 2)};--row:${r};--col:${c}"></button><span class="mosaic-gap" style="${look}"></span>` : `<span class="mosaic-tile mosaic-${k}${k === pic.back ? '' : ' fig'}" data-cell="${i}" style="${look}">${stone(k, i)}</span>`;
      }
      picture.innerHTML = html + '<span class="mosaic-line"></span>';
      picture.querySelectorAll('[data-cell],[data-hole]').forEach(el => { cells[+(el.dataset.cell ?? el.dataset.hole)] = el; });
      tray.innerHTML = colours(pic).map((k, i) => `<button class="mosaic-stone" data-stone="${k}" aria-label="אבן ${STONES[k][1]}" aria-pressed="false" disabled style="left:${(TRAY.x + i * TRAY.step) / W * 100}%">${stone(k)}</button>`).join('');
      stones = [...tray.children]; if (!board.classList.contains('waiting')) open();
    }
    function open() { busy = false; [...stones, ...picture.querySelectorAll('.mosaic-hole')].forEach(b => { b.disabled = false; }); if (keys) stones[0].focus(); }
    const box = k => stones.find(b => b.dataset.stone === k);
    const free = () => [...picture.querySelectorAll('.mosaic-hole')];
    function pick(k) { picked = k; stones.forEach(b => { const on = b.dataset.stone === k; b.classList.toggle('picked', on); b.setAttribute('aria-pressed', String(on)); }); board.classList.toggle('choosing', k !== null); }
    // A stone that falls back into its box, from the middle of a square.
    function fall(k, x, y) {
      const el = document.createElement('span'), to = box(k); el.className = 'mosaic-fall'; el.innerHTML = stone(k); el.style.cssText = at(x - CELL / 2, y - CELL / 2); board.append(el); void el.offsetWidth;
      el.style.cssText = `${at(TRAY.x + stones.indexOf(to) * TRAY.step + (TRAY.size - CELL) / 2, TRAY.y + (TRAY.size - CELL) / 2)};transform:rotate(190deg)`; setTimeout(() => el.remove(), calm ? 0 : 620);
    }
    function lay(k, hole) {
      const i = +hole.dataset.hole, r = Math.floor(i / COLS), c = i % COLS, want = colour(pic, r, c), p = spot(r, c);
      if (k !== want) {
        fall(k, p.x + CELL / 2, p.y + CELL / 2); pick(null); if (keys) box(k).focus({ preventScroll: true }); again(hole, 'miss', 600); again(cells[r * COLS + COLS - 1 - c], 'glow', 2600);
        if (++misses > 1) { stones.forEach(b => b.classList.remove('hint')); box(want).classList.add('hint'); }
        return;
      }
      const list = free(), next = list[(list.indexOf(hole) + 1) % list.length], el = document.createElement('span');
      el.className = `mosaic-tile laid mosaic-${k}${k === pic.back ? '' : ' fig'}`; el.dataset.cell = i; el.style.cssText = `${at(p.x, p.y)};--row:${r};--col:${c}`; el.innerHTML = stone(k, i);
      const focused = document.activeElement === hole; hole.nextSibling.remove(); hole.replaceWith(el); cells[i] = el; misses = 0; stones.forEach(b => b.classList.remove('hint'));
      if (--left) { if (focused) next.focus({ preventScroll: true }); } else { if (focused) board.focus({ preventScroll: true }); finish(); }
    }
    // The picture sparkles and moves. The next one comes after its name was heard, or after a while if the sound was cut off.
    function finish() {
      busy = true; pick(null); stones.forEach(b => { b.disabled = true; }); const mine = turn, name = cfg.pictures[turn]; let seen = false, heard = false, gone = false;
      picture.insertAdjacentHTML('beforeend', EXTRA[name] + [[90, 90], [500, 60], [900, 130], [140, 560], [880, 520], [110, 1010], [520, 1050], [900, 980]].map(([x, y], i) => `<i class="mosaic-star" style="${at(x, y)};animation-delay:${i * .09}s">${STAR}</i>`).join(''));
      board.classList.add('alive'); ui.show(turn + 1);
      const go = () => { if (gone || turn !== mine) return; gone = true; if (++turn < cfg.pictures.length) { deal(); ui.note(cfg.say); } else { board.classList.add('done'); ui.done(); } };
      ui.say(cfg.words[turn], cfg.wordsAudio.replace('#', turn + 1), () => { heard = true; if (seen) go(); });
      wait(3200, () => { seen = true; if (heard) go(); }); wait(8000, go);
    }
    // The empty square nearest to a point of the board, if it is close enough to be meant.
    function nearest(x, y, reach) {
      let best = null, d = reach;
      free().forEach(el => { const i = +el.dataset.hole, p = spot(Math.floor(i / COLS), i % COLS), e = Math.hypot(p.x + CELL / 2 - x, p.y + CELL / 2 - y); if (e < d) { best = el; d = e; } });
      return best;
    }
    const point = e => { const b = board.getBoundingClientRect(); return [(e.clientX - b.left) / b.width * W, (e.clientY - b.top) / b.width * W]; };
    board.addEventListener('pointerdown', e => {
      dragged = false; keys = false; const el = e.target.closest('.mosaic-stone');
      if (!el || busy || held || (e.pointerType === 'mouse' && e.button)) return;
      held = { id: e.pointerId, k: el.dataset.stone, el, x: e.clientX, y: e.clientY, ghost: null };
      try { el.setPointerCapture(e.pointerId); } catch (err) { /* pointer already gone */ }
    });
    board.addEventListener('pointermove', e => {
      if (!held || e.pointerId !== held.id || (!held.ghost && Math.hypot(e.clientX - held.x, e.clientY - held.y) < 8)) return;
      if (!held.ghost) { dragged = true; pick(held.k); held.ghost = document.createElement('span'); held.ghost.className = 'mosaic-fall held'; held.ghost.innerHTML = stone(held.k); board.append(held.ghost); }
      const [x, y] = point(e), to = nearest(x, y, CELL); held.ghost.style.cssText = at(Math.min(W - CELL, Math.max(0, x - CELL / 2)), Math.min(H - CELL, Math.max(0, y - CELL / 2)));
      free().forEach(h => h.classList.toggle('over', h === to));
    });
    const release = drop => e => {
      if (!held || e.pointerId !== held.id) return;
      const { k, ghost } = held; held = null; if (!ghost) return;
      ghost.remove(); free().forEach(h => h.classList.remove('over')); const [x, y] = point(e), to = drop ? nearest(x, y, CELL) : null;
      if (to) lay(k, to); else fall(k, Math.min(W, Math.max(0, x)), Math.min(H, Math.max(0, y)));
      if (!busy) pick(null);
    };
    board.addEventListener('pointerup', release(true));
    board.addEventListener('pointercancel', release(false));
    board.addEventListener('dragstart', e => e.preventDefault());
    board.addEventListener('click', e => {
      if (dragged) { dragged = false; return; } // the end of a drag, handled above
      let el = e.target.closest('button'); keys = !e.detail;
      if (el?.classList.contains('mosaic-start')) { el.remove(); board.classList.remove('waiting'); open(); ui.say(cfg.say, cfg.audio); return; }
      if (busy) return;
      if (!el && !keys) el = nearest(...point(e), CELL * 1.1); // a press between the squares
      if (!el) return;
      if (el.dataset.stone) { pick(picked === el.dataset.stone ? null : el.dataset.stone); if (keys && picked) free()[0].focus({ preventScroll: true }); }
      else if (picked === null) stones.forEach(b => again(b, 'nudge', 900));
      else lay(picked, el);
    });
    board.addEventListener('keydown', e => { if (e.key === 'Escape' && picked !== null) { const b = box(picked); pick(null); b.focus({ preventScroll: true }); } });
    deal();
  }
  return { mount, plan, colour, colours, spot, pictures: PICTURES, stones: STONES, size: [W, H, CELL, COLS, ROWS], tray: TRAY };
})();
