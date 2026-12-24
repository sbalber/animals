'use strict';
// The diving game: lead the penguin with a finger, a mouse or the fish buttons. Every fish is counted aloud; with all of them caught, swim home to the chick. No timer, no losing.
window.Dive = (() => {
  // One fish in each cell of a loose grid under the ice, so they never overlap and the layout changes every time.
  function spots(n, rnd = Math.random) {
    const cols = Math.ceil(n / 2);
    return Array.from({ length: n }, (_, i) => [(i % cols + .5 + (rnd() - .5) * .36) / cols * .86 + .07, (i < cols ? .5 : .77) + (rnd() - .5) * .13]);
  }
  function mount(root, cfg, { onStart, onCatch, onDone }) {
    const n = cfg.count, HOME = [.83, .3], START = [.2, .36];
    const at = ([x, y]) => `left:${(x * 100).toFixed(2)}%;top:${(y * 100).toFixed(2)}%`;
    const fish = spots(n);
    root.innerHTML = `<div class="dive-board" role="group" aria-label="הים של הפינגווין" style="--ratio:${cfg.width / cfg.height}"><img class="dive-back" src="${cfg.image}" alt=""><button class="dive-chick" aria-label="הגוזל על הקרח" disabled><img src="${cfg.chick}" alt=""></button>${fish.map((p, i) => `<button class="dive-fish" data-fish="${i}" aria-label="דג" disabled style="${at(p)};--turn:${i % 2 ? -1 : 1};--wait:${-i * .4}s"><img src="${cfg.fish}" alt=""></button>`).join('')}<div class="dive-penguin" style="${at(START)}"><img src="${cfg.penguin}" alt=""></div><button class="dive-start"><span aria-hidden="true">▶️</span> מַתְחִילִים</button></div>`;
    const board = root.firstElementChild, penguin = root.querySelector('.dive-penguin'), chick = root.querySelector('.dive-chick'), buttons = [...root.querySelectorAll('.dive-fish')];
    const left = new Set(fish.keys());
    let pos = START.slice(), goal = null, held = null, last = 0, turn = 1, trail = 0, started = false, over = false, running = false;
    const k = cfg.height / cfg.width, far = (a, b) => Math.hypot(a[0] - b[0], (a[1] - b[1]) * k); // in board widths
    // Distance from a point to the stretch just swum, so nothing is skipped when a slow device draws few frames.
    function passed(p, a, b) {
      const dx = b[0] - a[0], dy = (b[1] - a[1]) * k, u = Math.max(0, Math.min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * k * dy) / (dx * dx + dy * dy || 1)));
      return far(p, [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]);
    }
    const clamp = p => [Math.min(.93, Math.max(.07, p[0])), Math.min(.92, Math.max(.27, p[1]))];
    function bubble() {
      const b = document.createElement('span');
      b.className = 'dive-bubble'; b.style.cssText = at([pos[0] - turn * .07, pos[1]]); board.insertBefore(b, penguin);
      setTimeout(() => b.remove(), 900);
    }
    function step(now) {
      if (over || !goal || !board.isConnected) { running = false; return; }
      const dt = Math.max(0, Math.min(.12, (now - last) / 1000)); last = now;
      const from = pos, d = far(goal, pos), move = Math.min(d, Math.max(.12, Math.min(1.1, d * 8)) * dt), dx = goal[0] - pos[0], dy = goal[1] - pos[1];
      if (d > .004) {
        pos = [pos[0] + dx / d * move, pos[1] + dy / d * move];
        if (Math.abs(dx) > .015) turn = dx < 0 ? -1 : 1;
        const tilt = Math.max(-50, Math.min(50, Math.atan2(dy * k, Math.abs(dx) + .02) * 180 / Math.PI));
        penguin.style.cssText = `${at(pos)};transform:translate(-50%,-50%) scaleX(${turn}) rotate(${(d > .03 ? tilt : 0).toFixed(1)}deg)`;
        if (now - trail > 130) { trail = now; bubble(); }
      } else goal = null;
      for (const i of left) if (passed(fish[i], from, pos) < .09) {
        left.delete(i); buttons[i].disabled = true; buttons[i].classList.add('caught');
        const caught = n - left.size;
        buttons[i].insertAdjacentHTML('afterend', `<span class="dive-number" aria-hidden="true" style="${at(fish[i])}">${caught}</span>`);
        if (!left.size) { chick.disabled = false; board.classList.add('go-home'); }
        onCatch(caught, n);
      }
      if (!left.size && far(HOME, pos) < .1) { over = true; held = null; board.classList.add('done'); chick.disabled = true; penguin.className = 'dive-adult'; penguin.style.cssText = ''; penguin.firstElementChild.src = cfg.adult; onDone(); }
      requestAnimationFrame(step);
    }
    function swim(p) {
      if (!started || over) return;
      goal = clamp(p);
      if (!running) { running = true; last = performance.now(); requestAnimationFrame(step); }
    }
    const point = e => { const b = board.getBoundingClientRect(); return [(e.clientX - b.left) / b.width, (e.clientY - b.top) / b.height]; };
    board.addEventListener('pointerdown', e => {
      if (!started || over || held !== null || (e.pointerType === 'mouse' && e.button)) return;
      held = e.pointerId; try { board.setPointerCapture(held); } catch (err) { /* pointer already gone */ }
      swim(point(e));
    });
    board.addEventListener('pointermove', e => { if (e.pointerId === held) swim(point(e)); });
    const end = e => { if (e.pointerId === held) held = null; };
    board.addEventListener('pointerup', end);
    board.addEventListener('pointercancel', end);
    board.addEventListener('dragstart', e => e.preventDefault());
    board.addEventListener('click', e => {
      const b = e.target.closest('button');
      // The start press also lets the browser play the counting later, when no new press happens.
      if (b?.classList.contains('dive-start')) { b.remove(); started = true; buttons.forEach(f => { f.disabled = false; }); onStart(); }
      else if (b && !e.detail) swim(b === chick ? HOME : fish[b.dataset.fish]); // keyboard and screen readers; pointers were handled above
    });
  }
  return { mount, spots };
})();
