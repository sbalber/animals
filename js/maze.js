'use strict';
// The burrow maze: the child leads the tarantula home through three mazes, with a finger, the mouse, the arrow keys or the arrow buttons. She never crosses a wall and leaves a silk thread behind her. No timer, no losing: a dead end is only a place to turn back.
window.Maze = (() => {
  // The board is 600 x 900, like the ground drawn by tools/film/tarantula.py: grass on top, mazes below TOP. Six columns at most, so a cell is still 45 px wide on the narrowest phone.
  const W = 600, H = 900, TOP = 96, STEP = 170;
  const LEVELS = [{ cols: 5, rows: 5, way: [7, 11] }, { cols: 6, rows: 7, way: [14, 19] }, { cols: 6, rows: 8, way: [22, 32] }];
  const DIRS = { up: [0, -1], down: [0, 1], left: [-1, 0], right: [1, 0] }, KEYS = { ArrowUp: 'up', ArrowDown: 'down', ArrowLeft: 'left', ArrowRight: 'right' };
  // One maze. A cell is a number, row * cols + column; doors[cell] lists the cells open to it. Growing it as a tree leaves exactly one way between any two cells.
  function grow({ cols, rows }, rnd) {
    const doors = Array.from({ length: cols * rows }, () => []), pick = a => a[Math.min(a.length - 1, Math.floor(rnd() * a.length))];
    const start = Math.min(cols - 1, Math.floor(rnd() * cols)), live = [start], seen = new Set(live);
    while (live.length) {
      const at = rnd() < .75 ? live.at(-1) : pick(live), x = at % cols, y = (at - x) / cols;
      const free = Object.values(DIRS).map(([a, b]) => [x + a, y + b]).filter(([a, b]) => a >= 0 && b >= 0 && a < cols && b < rows).map(([a, b]) => b * cols + a).filter(c => !seen.has(c));
      if (!free.length) { live.splice(live.indexOf(at), 1); continue; }
      const next = pick(free); doors[at].push(next); doors[next].push(at); seen.add(next); live.push(next);
    }
    return { cols, rows, doors, start };
  }
  // The only way from a to b, both ends included.
  function way(m, a, b) {
    const from = { [a]: a }, queue = [a];
    for (const c of queue) { if (c === b) break; for (const d of m.doors[c]) if (!(d in from)) { from[d] = c; queue.push(d); } }
    const out = [b]; while (out[0] !== a) out.unshift(from[out[0]]);
    return out;
  }
  // Three mazes, each way home longer than the one before; home is a dead end in the bottom row.
  function plan(rnd = Math.random) {
    return LEVELS.map(level => {
      let best = null, miss = Infinity;
      for (let i = 0; i < 300 && miss; i++) {
        const m = grow(level, rnd), [lo, hi] = level.way;
        for (let c = (m.rows - 1) * m.cols; c < m.rows * m.cols && miss; c++) {
          if (m.doors[c].length > 1) continue;
          const n = way(m, m.start, c).length - 1, d = Math.max(0, lo - n, n - hi);
          if (d < miss) { miss = d; best = { ...m, goal: c }; }
        }
      }
      return best || { ...grow(level, Math.random), goal: level.cols * level.rows - 1 };
    });
  }
  // Where the maze lies on the board: the size of a cell and the middle of every cell.
  function place({ cols, rows }) { const size = Math.min(W / cols, (H - TOP) / rows), x0 = (W - size * cols) / 2, y0 = TOP + (H - TOP - size * rows) / 3; return { size, at: c => [x0 + (c % cols + .5) * size, y0 + (Math.floor(c / cols) + .5) * size] }; }
  const between = (m, a, b) => Object.keys(DIRS).find(k => a % m.cols + DIRS[k][0] === b % m.cols && Math.floor(a / m.cols) + DIRS[k][1] === Math.floor(b / m.cols));
  // Can she walk straight from a to b, without a turn?
  const straight = (m, a, b) => { const p = way(m, a, b), d = p.length > 1 && between(m, p[0], p[1]); return !!d && p.every((c, i) => !i || between(m, p[i - 1], c) === d); };

  function mount(root, cfg, ui) {
    const mazes = plan(cfg.rnd), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, wait = (ms, f) => setTimeout(() => { if (board.isConnected) f(); }, ms);
    const arrow = (k, name, turn) => `<button class="maze-arrow maze-${k}" data-dir="${k}" aria-label="${name}" disabled><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 8L40 26H30V40H18V26H8Z" transform="rotate(${turn} 24 24)"/></svg></button>`;
    root.innerHTML = `<div class="maze-box waiting"><div class="maze-board" role="application" tabindex="-1" aria-label="המבוך. מובילים את הטרנטולה במקשי החצים אל החדר הרך" style="background-image:url('${cfg.ground}')"><div class="maze-stage"></div><button class="maze-start"><span aria-hidden="true">▶</span> מַתְחִילִים</button></div><div class="maze-pad" role="group" aria-label="חצים">${arrow('left', 'שמאלה', -90)}${arrow('up', 'למעלה', 0)}${arrow('down', 'למטה', 180)}${arrow('right', 'ימינה', 90)}</div><p class="maze-where" aria-live="polite"></p></div>`;
    const box = root.firstElementChild, board = box.firstElementChild, stage = board.firstElementChild, startButton = root.querySelector('.maze-start'), where = root.querySelector('.maze-where'), arrows = [...root.querySelectorAll('.maze-arrow')];
    let level = 0, m, spot, at, lead, queue = [], running = false, open = false, misses = 0, lit = null, held = null, moved = false, bed, spider, image, thread, fly, step = 0;
    const pct = ([x, y]) => `left:${(x / W * 100).toFixed(2)}%;top:${(y / H * 100).toFixed(2)}%`, line = p => 'M' + p.map(q => q.map(v => v.toFixed(1)).join(' ')).join('L');
    const look = name => { const src = cfg.spider.replace('#', name); if (image.getAttribute('src') !== src) image.src = src; };
    function build() {
      m = mazes[level]; spot = place(m); at = lead = m.start; queue = []; misses = 0; lit = null; step = 0;
      const tunnels = m.doors.flatMap((d, a) => d.filter(b => b > a).map(b => line([spot.at(a), spot.at(b)]))).join(''), s = spot.size, [x, y] = spot.at(m.start), door = `M${x} 78V${y}`, size = k => `width:${(s * k / W * 100).toFixed(2)}%`;
      const digs = (c, w) => `<path d="${door}" stroke="${c}" stroke-width="${s * w}"/><path d="${tunnels}" stroke="${c}" stroke-width="${s * w}" stroke-linecap="round" stroke-linejoin="round"/>`;
      stage.innerHTML = `<svg viewBox="0 0 ${W} ${H}" fill="none" aria-hidden="true">${digs('#4a2e1c', .8)}${digs('#c79d6b', .66)}<path d="${tunnels}" stroke="#d6b083" stroke-width="${s * .3}" stroke-linecap="round" stroke-linejoin="round"/><path class="maze-thread" stroke="#fff" stroke-width="${s * .075}" stroke-linecap="round" stroke-linejoin="round"/></svg><img class="maze-bed" src="${cfg.bed}" alt="" style="${pct(spot.at(m.goal))};${size(1.04)}"><img class="maze-fly" src="${cfg.firefly}" alt="" hidden style="${size(.62)}"><span class="maze-spider" style="${pct([x, y])};${size(1.16)}"><img src="${cfg.spider.replace('#', 'down')}" alt=""></span>`;
      [bed, fly, spider] = ['bed', 'fly', 'spider'].map(k => stage.querySelector('.maze-' + k)); image = spider.firstElementChild; thread = stage.querySelector('.maze-thread');
      draw(spot.at(at)); mark();
    }
    // The silk runs from the way in to her, so walking back takes it away again.
    function draw(p) { spider.style.left = p[0] / W * 100 + '%'; spider.style.top = p[1] / H * 100 + '%'; thread.setAttribute('d', line([...way(m, m.start, at).map(spot.at), p])); }
    function mark() {
      const free = m.doors[at].map(c => between(m, at, c)); board.dataset.at = at;
      arrows.forEach(b => b.classList.toggle('wall', !free.includes(b.dataset.dir)));
    }
    const say = () => { where.textContent = at === m.goal ? 'הגענו לחדר הרך' : 'פתוח: ' + arrows.filter(b => !b.classList.contains('wall')).map(b => b.getAttribute('aria-label')).join(', '); };
    // The firefly waits a little further on the way home, and flies on until she has followed it for three cells.
    function hint() { misses = 0; lit = { left: 3, to: null }; shine(); }
    function shine() {
      const p = way(m, at, m.goal); if (!lit || p.length < 2 || lit.left <= 0) { lit = null; fly.hidden = true; return; }
      lit.to = p.length - 1; fly.hidden = false; const q = spot.at(p[Math.min(2, p.length - 1)]); fly.style.left = q[0] / W * 100 + '%'; fly.style.top = q[1] / H * 100 + '%';
    }
    const miss = () => { if (++misses > 1) hint(); };
    function arrive() {
      mark();
      const far = way(m, at, m.goal).length - 1;
      if (at === m.goal) return home();
      if (lit && far !== lit.to) { if (far < lit.to) lit.left--; shine(); }
      if (m.doors[at].length === 1 && at !== m.start) miss(); // the end of a side tunnel
    }
    function run() {
      if (running || !queue.length || !open) return;
      running = true;
      const next = queue.shift(), a = spot.at(at), b = spot.at(next), d = between(m, at, next), back = way(m, m.start, next).length < way(m, m.start, at).length, name = d === 'left' || d === 'right' ? 'side' : d, long = calm ? 0 : queue.length > 3 ? STEP * .6 : STEP;
      spider.classList.toggle('left', d === 'left'); step++;
      if (back) at = next; // the thread is taken up from the first moment of the way back
      const t0 = performance.now();
      const tick = now => {
        if (!board.isConnected) return;
        const u = long ? Math.min(1, Math.max(0, (now - t0) / long)) : 1; look(name + ((step + (u > .5 ? 1 : 0)) % 2 ? '2' : '')); draw([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]);
        if (u < 1) return requestAnimationFrame(tick);
        at = next; running = false; look(name); draw(b); arrive(); run();
      };
      requestAnimationFrame(tick);
    }
    // Sends her on from the cell she was already led to.
    function go(to) { const p = way(m, lead, to).slice(1); if (p.length) { lead = to; queue.push(...p); run(); } return p.length; }
    function bump(count = true) { spider.classList.remove('bump'); void spider.offsetWidth; spider.classList.add('bump'); if (count) miss(); }
    function press(k) { if (!open) return; const next = m.doors[lead].find(c => between(m, lead, c) === k); if (next === undefined) bump(); else go(next); wait(STEP + 60, () => { if (!queue.length && !running) say(); }); }
    const near = (c, [x, y]) => { const [a, b] = spot.at(c); return Math.hypot(a - x, b - y) / spot.size; };
    const reach = (from, n) => { const out = [from]; let edge = [from]; const seen = new Set(edge); while (n--) { edge = edge.flatMap(c => m.doors[c]).filter(c => !seen.has(c)); edge.forEach(c => seen.add(c)); out.push(...edge); } return out; };
    // Dragging: she goes to the nearest cell that is at most three cells of tunnel ahead. A finger on the other side of a wall does not pull her through.
    function follow(p) {
      const best = reach(lead, 3).map(c => [near(c, p), c]).sort((a, b) => a[0] - b[0])[0];
      return best[0] < .8 && best[0] < near(lead, p) - .06 ? go(best[1]) : 0;
    }
    // Pressing: a cell a few steps away, any cell straight ahead, or a place on the thread.
    function tap(p) {
      const c = m.doors.map((_, i) => [near(i, p), i]).sort((a, b) => a[0] - b[0])[0][1];
      if (c === lead) return true;
      return reach(lead, 3).includes(c) || straight(m, lead, c) || way(m, m.start, lead).includes(c) ? go(c) > 0 : false;
    }
    function home() {
      open = false; held = null; queue = []; lit = null; fly.hidden = true; board.dataset.home = level + 1;
      bed.src = cfg.home; bed.classList.add('in'); spider.classList.add('in'); ui.show(level + 1, mazes.length); say();
      if (level === mazes.length - 1) { box.classList.add('done'); return ui.done(); }
      // Go on when the words were heard and there was time to look; also when something else cut the words off.
      let heard = false, seen = false, gone = false; const on = force => { if (gone || !(force || (heard && seen))) return; gone = true; level++; build(); open = true; delete board.dataset.home; say(); };
      wait(1500, () => { seen = true; on(); }); wait(8000, () => on(true));
      ui.say(cfg.words[level], cfg.wordsAudio.replace('#', level + 1), () => { heard = true; on(); });
    }
    const point = e => { const b = board.getBoundingClientRect(); return [(e.clientX - b.left) / b.width * W, (e.clientY - b.top) / b.height * H]; };
    let last = null, led = 0;
    board.addEventListener('pointerdown', e => {
      if (!open || held !== null || (e.pointerType === 'mouse' && e.button)) return;
      held = e.pointerId; try { board.setPointerCapture(held); } catch (err) { /* pointer already gone */ }
      last = point(e); moved = false; led = tap(last);
    });
    board.addEventListener('pointermove', e => {
      if (!open || e.pointerId !== held) return;
      const p = point(e), d = Math.hypot(p[0] - last[0], p[1] - last[1]) / spot.size, n = Math.ceil(d / .25); if (d < .12) return;
      moved = true; for (let i = 1; i <= n; i++) if (follow([last[0] + (p[0] - last[0]) * i / n, last[1] + (p[1] - last[1]) * i / n])) led = true; // short steps, so a slow device loses no turn
      last = p;
    });
    board.addEventListener('pointerup', e => { if (e.pointerId !== held) return; held = null; if (open && !led && !moved) bump(); });
    board.addEventListener('pointercancel', e => { if (e.pointerId === held) held = null; });
    board.addEventListener('dragstart', e => e.preventDefault());
    board.addEventListener('keydown', e => { const k = KEYS[e.key]; if (!k || !open || e.target !== board) return; e.preventDefault(); if (queue.length < 2) press(k); });
    box.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      if (b === startButton) {
        b.remove(); box.classList.remove('waiting'); board.tabIndex = 0; arrows.forEach(a => { a.disabled = false; }); open = true;
        if (!e.detail) board.focus();
        ui.say(cfg.say, cfg.audio);
      } else if (b.dataset.dir) press(b.dataset.dir);
    });
    build(); ui.show(0, mazes.length);
  }
  return { mount, plan, way, straight, place, levels: LEVELS, size: [W, H] };
})();
