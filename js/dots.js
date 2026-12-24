'use strict';
// Join the dots: press the numbers in order, or slide a finger or mouse from one to the next. The picture appears only at the end; no timer, no losing.
window.Dots = (() => {
  const REACH = 30; // CSS pixels around a dot that count as touching it
  function mount(root, cfg, { onMessage, onDone }) {
    const { image, width: W, height: H, points } = cfg, n = points.length;
    // Points go clockwise, so each number can sit on the outer side of its dot. Where the outline folds, `inside` lists numbers that need the inner side.
    const label = ([x, y], i) => {
      const [ax, ay] = points[(i + n - 1) % n], [bx, by] = points[(i + 1) % n];
      const nx = by - ay, ny = ax - bx, k = (Math.hypot(nx, ny) || 1) * (cfg.inside?.includes(i + 1) ? -1 : 1);
      return `left:calc(${x / W * 100}% + ${(nx / k * 21).toFixed(1)}px);top:calc(${y / H * 100}% + ${(ny / k * 21).toFixed(1)}px)`;
    };
    root.innerHTML = `<div class="dots-board" role="group" aria-label="לוח הנקודות" style="--ratio:${W / H}"><img class="dots-picture" src="${image}" alt=""><svg viewBox="0 0 ${W} ${H}" aria-hidden="true"><path class="dots-line"/></svg>${points.map((p, i) => `<button class="dot" data-dot="${i}" aria-label="${i + 1}" style="left:${p[0] / W * 100}%;top:${p[1] / H * 100}%"></button><span class="dot-label" data-label="${i}" aria-hidden="true" style="${label(p, i)}">${i + 1}</span>`).join('')}</div>`;
    const board = root.querySelector('.dots-board'), line = root.querySelector('.dots-line');
    const dot = i => board.querySelector(`[data-dot="${i}"]`), tag = i => board.querySelector(`[data-label="${i}"]`);
    let next = 0, held = null;
    const draw = tip => {
      const p = points.slice(0, next).concat(tip ? [tip] : []);
      line.setAttribute('d', p.length ? 'M' + p.map(q => q.join(' ')).join('L') + (next === n ? 'Z' : '') : '');
    };
    function mark() {
      board.querySelectorAll('.next').forEach(e => e.classList.remove('next'));
      if (next < n) { dot(next).classList.add('next'); tag(next).classList.add('next'); }
    }
    function join() {
      dot(next).classList.add('joined'); tag(next).classList.add('joined');
      next++;
      board.classList.remove('help');
      draw(); mark();
      onMessage(next, n, true);
      if (next === n) { held = null; board.classList.add('done'); onDone(); }
    }
    function miss(i) {
      const d = tag(i);
      d.classList.remove('miss'); void d.offsetWidth; d.classList.add('miss');
      onMessage(next, n, false);
    }
    const at = e => { const b = board.getBoundingClientRect(); return [(e.clientX - b.left) / b.width * W, (e.clientY - b.top) / b.height * H, W / b.width]; };
    const gap = (i, [x, y, s]) => Math.hypot(points[i][0] - x, points[i][1] - y) / s;
    // The expected dot wins when it is within reach, because dots are close together on a phone.
    const reach = (p, r) => next < n && gap(next, p) <= r;
    board.addEventListener('pointerdown', e => {
      if (next === n || held !== null || (e.pointerType === 'mouse' && e.button)) return;
      const p = at(e);
      if (reach(p, REACH)) join();
      else {
        const near = points.map((_, i) => i).sort((a, b) => gap(a, p) - gap(b, p))[0];
        // Pressing the last joined dot starts a slide from it.
        if (near !== next - 1 && gap(near, p) <= REACH && near >= next) return miss(near);
      }
      if (next && next < n) { held = e.pointerId; try { board.setPointerCapture(held); } catch (err) { /* pointer already gone */ } }
    });
    board.addEventListener('pointermove', e => {
      if (e.pointerId !== held) return;
      const p = at(e);
      if (reach(p, 20)) join();
      if (held !== null) draw(p.slice(0, 2).map(Math.round));
    });
    const end = e => { if (e.pointerId === held) { held = null; draw(); } };
    board.addEventListener('pointerup', end);
    board.addEventListener('pointercancel', end);
    // Keyboard and screen readers press the buttons themselves; pointer presses were handled above.
    board.addEventListener('click', e => {
      const b = e.target.closest('.dot');
      if (!b || e.detail || next === n) return;
      const i = Number(b.dataset.dot);
      if (i === next) { join(); if (next < n) dot(next).focus({ preventScroll: true }); }
      else if (i > next) miss(i);
    });
    board.addEventListener('dragstart', e => e.preventDefault());
    mark();
    onMessage(0, n, null);
    return { help() { if (next < n) { board.classList.remove('help'); void board.offsetWidth; board.classList.add('help'); } } };
  }
  return { mount };
})();
