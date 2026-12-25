'use strict';
// The tooth-cleaning game: a small fish follows the finger or the mouse and rubs the hippo's teeth clean. Every clean tooth is counted aloud; at the end the mouth closes and smiles. No timer, no losing.
window.Brush = (() => {
  // The board is 1000 x 1000, like the picture drawn by tools/film/hippo.py. Middles of the teeth; the lower ones point up.
  const SIZE = 1000, TEETH = [[230, 429], [410, 429], [590, 429], [770, 429], [230, 685], [410, 685], [590, 685], [770, 685]];
  const RUB = 420, REACH = [88, 98]; // how far the fish swims over a tooth to clean it, and how close it must be
  const under = ([x, y]) => TEETH.findIndex(([a, b]) => Math.abs(x - a) <= REACH[0] && Math.abs(y - b) <= REACH[1]);
  // How much of the way from a to b passes over each tooth. The way is cut into short steps, so a slow device that reports few points loses nothing.
  function rubbed(a, b) {
    const d = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(1, Math.ceil(d / 8)), out = TEETH.map(() => 0);
    for (let i = 0; i < n; i++) { const u = (i + .5) / n, k = under([a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u]); if (k >= 0) out[k] += d / n; }
    return out;
  }
  function mount(root, cfg, { onStart, onClean, onDone }) {
    const at = ([x, y]) => `left:${x / 10}%;top:${y / 10}%`;
    root.innerHTML = `<div class="brush-board" role="group" aria-label="הפה של ההיפופוטם"><img class="brush-back" src="${cfg.image}" alt="">${TEETH.map((p, i) => `<button class="brush-tooth${i > 3 ? ' lower' : ''}" data-tooth="${i}" aria-label="שן מלוכלכת" disabled style="${at(p)}"><img src="${cfg.tooth}" alt=""><img class="brush-dirt" src="${cfg.dirt}" alt=""></button>`).join('')}<div class="brush-fish" style="${at([500, 560])}"><img src="${cfg.fish}" alt=""></div><button class="brush-start"><span aria-hidden="true">▶️</span> מַתְחִילִים</button></div>`;
    const board = root.firstElementChild, fish = root.querySelector('.brush-fish'), teeth = [...root.querySelectorAll('.brush-tooth')], done = TEETH.map(() => 0);
    let last = null, held = null, started = false, clean = 0, turn = 1;
    function scrub(i, part) {
      if (!started || done[i] >= 1 || clean === TEETH.length) return;
      done[i] += part;
      if (done[i] < .999) { teeth[i].lastElementChild.style.opacity = (1 - done[i] * .8).toFixed(2); return; }
      done[i] = 1; clean++;
      teeth[i].classList.add('clean'); teeth[i].setAttribute('aria-label', 'שן נקייה');
      teeth[i].insertAdjacentHTML('beforeend', `<span class="brush-number" aria-hidden="true">${clean}</span>`);
      if (clean < TEETH.length) return onClean(clean);
      held = null; board.classList.add('done'); teeth.forEach(t => { t.disabled = true; });
      board.insertAdjacentHTML('beforeend', `<img class="brush-smile" src="${cfg.smile}" alt="היפופוטם מחייך">`);
      onDone();
    }
    function swim(p) {
      if (last && Math.abs(p[0] - last[0]) > 3) turn = p[0] < last[0] ? -1 : 1;
      fish.style.cssText = `${at([Math.min(950, Math.max(50, p[0])), Math.min(950, Math.max(50, p[1]))])};transform:translate(-50%,-50%) scaleX(${turn})`;
      if (last) rubbed(last, p).forEach((d, i) => { if (d) scrub(i, d / RUB); });
      last = p;
    }
    const point = e => { const b = board.getBoundingClientRect(); return [(e.clientX - b.left) / b.width * SIZE, (e.clientY - b.top) / b.height * SIZE]; };
    board.addEventListener('pointerdown', e => {
      if (!started || held !== null || clean === TEETH.length || (e.pointerType === 'mouse' && e.button)) return;
      held = e.pointerId; try { board.setPointerCapture(held); } catch (err) { /* pointer already gone */ }
      last = null; const p = point(e), i = under(p); swim(p);
      if (i >= 0) scrub(i, 1 / 3); // pressing a tooth a few times cleans it too
    });
    // A mouse leads the fish without holding the button: easier for small hands.
    board.addEventListener('pointermove', e => { if (started && clean < TEETH.length && (e.pointerId === held || (e.pointerType === 'mouse' && held === null))) swim(point(e)); });
    const end = e => { if (e.pointerId === held) held = null; };
    board.addEventListener('pointerup', end);
    board.addEventListener('pointercancel', end);
    board.addEventListener('pointerleave', () => { if (held === null) last = null; });
    board.addEventListener('dragstart', e => e.preventDefault());
    board.addEventListener('click', e => {
      const b = e.target.closest('button');
      // The start press also lets the browser play the counting later, when no new press happens.
      if (b?.classList.contains('brush-start')) { b.remove(); started = true; teeth.forEach(t => { t.disabled = false; }); onStart(); }
      else if (b && !e.detail) { const i = +b.dataset.tooth; last = null; swim(TEETH[i]); scrub(i, 1 / 3); } // keyboard and screen readers; pointers were handled above
    });
  }
  return { mount, rubbed, teeth: TEETH, rub: RUB };
})();
