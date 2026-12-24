'use strict';
// Jigsaw: drag a piece, or press a piece and then its place. Pieces lock only in the right place; no timer, no losing.
window.Puzzle = (() => {
  let serial = 0;
  const right = (c, r) => (c * 5 + r * 3 + c * r) % 2 ? 1 : -1;
  const below = (c, r) => (c * 3 + r * 7 + (c >> 1)) % 2 ? 1 : -1;
  // Tab direction on each side: 1 out, -1 in, 0 straight. Neighbours always get opposite signs.
  function sides(c, r, cols, rows) {
    return [r ? -below(c, r - 1) : 0, c < cols - 1 ? right(c, r) : 0, r < rows - 1 ? below(c, r) : 0, c ? -right(c - 1, r) : 0];
  }
  function outline(c, r, cols, rows, w, h) {
    const k = Math.min(w, h), x = c * w, y = r * h, s = sides(c, r, cols, rows);
    let d = `M${x} ${y}`;
    [[x, y, 1, 0, w], [x + w, y, 0, 1, h], [x + w, y + h, -1, 0, w], [x, y + h, 0, -1, h]].forEach(([px, py, dx, dy, len], i) => {
      const at = (u, o) => { const a = len / 2 + u * k, b = o * k * s[i]; return `${(px + dx * a + dy * b).toFixed(1)} ${(py + dy * a - dx * b).toFixed(1)}`; };
      if (s[i]) d += `L${at(-.1, 0)}C${at(-.04, 0)} ${at(-.07, .05)} ${at(-.1, .09)}C${at(-.17, .2)} ${at(.17, .2)} ${at(.1, .09)}C${at(.07, .05)} ${at(.04, 0)} ${at(.1, 0)}`;
      d += `L${px + dx * len} ${py + dy * len}`;
    });
    return d + 'Z';
  }
  function shuffle(n) {
    const a = Array.from({ length: n }, (_, i) => i);
    for (let i = n - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
    return a;
  }
  function mount(root, cfg, { onMessage, onDone }) {
    const { image, width: W, height: H, cols, rows } = cfg, w = W / cols, h = H / rows, m = Math.min(w, h) * .2, n = cols * rows, uid = ++serial;
    let selected = null, placed = 0;
    const art = i => {
      const c = i % cols, r = Math.floor(i / cols), id = `piece-${uid}-${i}-${++serial}`, d = outline(c, r, cols, rows, w, h);
      return `<svg class="piece-art" viewBox="${c * w - m} ${r * h - m} ${w + 2 * m} ${h + 2 * m}" aria-hidden="true"><clipPath id="${id}"><path d="${d}"/></clipPath><image href="${image}" width="${W}" height="${H}" clip-path="url(#${id})"/><path class="piece-line" d="${d}"/></svg>`;
    };
    root.style.setProperty('--cols', cols); root.style.setProperty('--rows', rows);
    root.style.setProperty('--ratio', W / H);
    root.style.setProperty('--mx', `${m / w * 100}%`); root.style.setProperty('--my', `${m / h * 100}%`);
    root.innerHTML = `<div class="board" role="group" aria-label="לוח הפאזל"><img class="board-hint" src="${image}" alt="">${Array.from({ length: n }, (_, i) => `<button class="slot" data-slot="${i}" aria-label="מקום בשורה ${Math.floor(i / cols) + 1}, טור ${i % cols + 1} משמאל"></button>`).join('')}</div><div class="tray" role="group" aria-label="חלקי הפאזל">${shuffle(n).map((i, k) => `<button class="piece" data-piece="${i}" aria-pressed="false" aria-label="חלק ${k + 1}">${art(i)}</button>`).join('')}</div>`;
    const board = root.querySelector('.board'), tray = root.querySelector('.tray');
    const pieceOf = i => tray.querySelector(`[data-piece="${i}"]`);
    function select(i) {
      if (selected !== null && pieceOf(selected)) pieceOf(selected).setAttribute('aria-pressed', 'false');
      selected = selected === i ? null : i;
      if (selected !== null) pieceOf(i).setAttribute('aria-pressed', 'true');
      board.classList.toggle('choosing', selected !== null);
    }
    function place(i) {
      if (selected !== null) select(selected);
      const slot = board.querySelector(`[data-slot="${i}"]`);
      slot.innerHTML = art(i); slot.disabled = true; slot.classList.add('filled');
      slot.setAttribute('aria-label', 'חלק במקום');
      pieceOf(i).remove(); placed++;
      onMessage(placed, n, true);
      if (placed === n) { board.classList.add('done'); tray.remove(); onDone(); }
    }
    function miss(i) {
      const p = pieceOf(i);
      p.classList.remove('miss'); void p.offsetWidth; p.classList.add('miss');
      onMessage(placed, n, false);
    }
    board.addEventListener('click', e => {
      const slot = e.target.closest('.slot');
      if (!slot || slot.disabled || selected === null) return;
      const i = selected;
      if (Number(slot.dataset.slot) !== i) return miss(i);
      place(i);
      const next = tray.querySelector('.piece');
      if (next) next.focus({ preventScroll: true });
    });
    let drag = null, justDragged = false;
    tray.addEventListener('click', e => {
      const p = e.target.closest('.piece');
      if (p && !justDragged) select(Number(p.dataset.piece));
      justDragged = false;
    });
    tray.addEventListener('pointerdown', e => {
      const p = e.target.closest('.piece');
      justDragged = false;
      if (!p || drag || (e.pointerType === 'mouse' && e.button)) return;
      drag = { p, i: Number(p.dataset.piece), id: e.pointerId, x: e.clientX, y: e.clientY, lift: e.pointerType === 'mouse' ? 0 : .5 };
    });
    const move = e => {
      const g = drag;
      if (!g || e.pointerId !== g.id) return;
      if (!g.ghost) {
        if (Math.hypot(e.clientX - g.x, e.clientY - g.y) < 8) return;
        g.p.setPointerCapture(g.id);
        const b = board.getBoundingClientRect();
        g.w = b.width / cols; g.h = b.height / rows;
        g.ghost = document.createElement('div');
        g.ghost.className = 'drag-ghost'; g.ghost.innerHTML = art(g.i);
        g.ghost.style.width = g.w * (1 + 2 * m / w) + 'px';
        g.ghost.style.height = g.h * (1 + 2 * m / h) + 'px';
        document.body.append(g.ghost); g.p.classList.add('dragging');
      }
      // On touch the piece floats above the finger so it stays visible.
      g.cx = e.clientX; g.cy = e.clientY - g.lift * g.h;
      g.ghost.style.transform = `translate(${g.cx}px,${g.cy}px) translate(-50%,-50%)`;
    };
    const end = e => {
      const g = drag;
      if (!g || e.pointerId !== g.id) return;
      drag = null;
      if (!g.ghost) return;
      g.ghost.remove(); g.p.classList.remove('dragging'); justDragged = true;
      if (e.type !== 'pointerup') return;
      const b = board.getBoundingClientRect(), dx = Math.abs(g.cx - b.left - (g.i % cols + .5) * g.w), dy = Math.abs(g.cy - b.top - (Math.floor(g.i / cols) + .5) * g.h);
      if (dx < g.w * .6 && dy < g.h * .6) place(g.i);
      else if (g.cx > b.left && g.cx < b.right && g.cy > b.top && g.cy < b.bottom) miss(g.i);
    };
    // Listen on the tray's parent: before capture starts, a fast mouse can already have left the piece.
    root.addEventListener('pointermove', move);
    root.addEventListener('pointerup', end);
    root.addEventListener('pointercancel', end);
    root.addEventListener('dragstart', e => e.preventDefault());
    onMessage(0, n, null);
  }
  return { mount, sides, outline, shuffle };
})();
