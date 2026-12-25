'use strict';
// Sums with animal cards: every animal has a number and as many dots; one card of a sum is missing. A right card earns a star, a wrong one costs nothing.
window.Sums = (() => {
  function mount(root, cfg, { onStart, onAsk, onRight, onMiss, onDone }) {
    const deck = Object.fromEntries(cfg.cards.map(c => [c.id, c]));
    const face = c => `<img src="${c.image}" alt=""><b>${c.n}</b><span class="sum-dots" aria-hidden="true">${'<i></i>'.repeat(c.n)}</span><span class="sum-name">${c.name}</span>`;
    const label = c => `${c.name}, ${c.n}`;
    let at = -1, open = false, drag = null, dragged = false;
    root.innerHTML = `<div class="sum" role="group" aria-label="התרגיל"></div><div class="sum-hand"><div class="sum-tray" role="group" aria-label="הקלפים">${cfg.cards.map(c => `<button class="sum-card" data-card="${c.id}" aria-label="${label(c)}" disabled>${face(c)}</button>`).join('')}</div><button class="sum-go"><span aria-hidden="true">▶️</span> מַתְחִילִים</button></div>`;
    const row = root.querySelector('.sum'), hand = root.querySelector('.sum-hand'), cards = [...root.querySelectorAll('.sum-card')], go = root.querySelector('.sum-go');
    function draw(i) {
      const [a, b, total, hole] = cfg.tasks[i];
      row.innerHTML = [a, b, total].map((id, k) => (k ? `<span class="sum-sign">${k === 1 ? '+' : '='}</span>` : '')
        + (k === hole ? '<div class="sum-hole" role="img" aria-label="הקלף החסר">?</div>' : `<div class="sum-card" role="img" aria-label="${label(deck[id])}">${face(deck[id])}</div>`)).join('');
    }
    function ready(on) { open = on; cards.forEach(c => { c.disabled = !on; }); hand.classList.toggle('waiting', !on); }
    function choose(card) {
      if (!open) return;
      const task = cfg.tasks[at], c = deck[card.dataset.card];
      if (c.id !== task[task[3]]) {
        row.classList.remove('count-them'); card.classList.remove('miss'); void row.offsetWidth; // restart both animations
        row.classList.add('count-them'); card.classList.add('miss');
        return onMiss();
      }
      row.classList.remove('count-them');
      row.querySelector('.sum-hole').outerHTML = `<div class="sum-card found" role="img" aria-label="${label(c)}">${face(c)}</div>`;
      ready(false);
      if (at === cfg.tasks.length - 1) { root.classList.add('done'); onRight(at); return onDone(); }
      // The way on appears where the finger just was, so it waits for a moment.
      go.innerHTML = 'הַבָּא <span aria-hidden="true">←</span>'; go.hidden = false; go.disabled = true;
      setTimeout(() => { go.disabled = false; if (document.activeElement === document.body) go.focus({ preventScroll: true }); }, 500);
      onRight(at);
    }
    go.addEventListener('click', () => {
      const first = at < 0;
      at++; draw(at); go.hidden = true; ready(true); cards[0].focus({ preventScroll: true });
      if (first) onStart(); else onAsk(at);
    });
    // A card can be pressed, or dragged up to the question mark.
    root.addEventListener('pointerdown', e => {
      dragged = false;
      const card = e.target.closest('.sum-tray .sum-card');
      if (!open || !card || drag || (e.pointerType === 'mouse' && e.button)) return;
      drag = { card, id: e.pointerId, x: e.clientX, y: e.clientY };
      try { card.setPointerCapture(e.pointerId); } catch (err) { /* pointer already gone */ }
    });
    root.addEventListener('pointermove', e => {
      if (!drag || e.pointerId !== drag.id) return;
      const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      if (!dragged && Math.hypot(dx, dy) < 10) return;
      dragged = true; drag.card.classList.add('dragging'); drag.card.style.transform = `translate(${dx}px,${dy}px)`;
    });
    function drop(e) {
      if (!drag || e.pointerId !== drag.id) return;
      const { card } = drag, r = row.getBoundingClientRect(); drag = null;
      card.classList.remove('dragging'); card.style.transform = '';
      if (dragged && e.type === 'pointerup' && e.clientY < r.bottom && e.clientY > r.top - 40 && e.clientX > r.left && e.clientX < r.right) choose(card);
    }
    root.addEventListener('pointerup', drop);
    root.addEventListener('pointercancel', drop);
    root.addEventListener('dragstart', e => e.preventDefault());
    root.querySelector('.sum-tray').addEventListener('click', e => {
      const card = e.target.closest('.sum-card');
      if (card && !(dragged && e.detail)) choose(card); // the click that ends a drag was handled above; keyboard clicks have no detail
    });
    draw(0); ready(false);
  }
  return { mount };
})();
