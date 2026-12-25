'use strict';
// The memory game: twelve closed cards hide six pairs of coat patterns. A pair stays open and a voice says whose pattern it is. No timer, no losing.
window.Pairs = (() => {
  const shuffle = (a, rnd) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const deal = (cards, rnd = Math.random) => shuffle([...cards, ...cards], rnd);
  // The rules without a screen. open(i) says what a press on card i does: '' nothing, 'first', 'pair' or 'miss'. After a miss the two cards wait in `apart` until close().
  function table(cards, hint = 3) {
    const found = new Set();
    let first = -1, apart = [], misses = 0;
    return {
      cards, found,
      get apart() { return apart; },
      open(i) {
        if (apart.length || i === first || found.has(i)) return '';
        if (first < 0) { first = i; return 'first'; }
        const a = first; first = -1;
        if (cards[a] === cards[i]) { found.add(a).add(i); misses = 0; return 'pair'; }
        misses++; apart = [a, i]; return 'miss';
      },
      close() { const a = apart; apart = []; return a; },
      // The partner of the open card, once there were several misses in a row; -1 when no hint is due.
      hint: () => first >= 0 && misses >= hint ? cards.findIndex((c, i) => c === cards[first] && i !== first) : -1
    };
  }
  function mount(root, cfg, ui) {
    const t = table(deal(cfg.cards, cfg.rnd), cfg.hint), n = cfg.cards.length;
    const closed = i => `קלף סגור ${i + 1}`;
    root.innerHTML = `<div class="pairs-board waiting" role="group" aria-label="לוח הקלפים">${t.cards.map((c, i) => `<button class="pairs-card" data-card="${i}" aria-label="${closed(i)}" disabled><span class="pairs-turn"><img class="pairs-back" src="${cfg.back}" alt=""><img class="pairs-face" src="${cfg.card.replace('#', c)}" alt=""></span></button>`).join('')}<button class="pairs-start"><span aria-hidden="true">▶</span> מַתְחִילִים</button></div>`;
    const board = root.firstElementChild, cards = [...root.querySelectorAll('.pairs-card')], startButton = root.querySelector('.pairs-start');
    let timer = 0, since = 0, ended = false;
    const wait = (ms, f) => setTimeout(() => { if (board.isConnected) f(); }, ms);
    const turn = (i, open) => { cards[i].classList.toggle('open', open); cards[i].setAttribute('aria-label', open ? cfg.names[t.cards[i]] : closed(i)); };
    function close() { clearTimeout(timer); t.close().forEach(i => { cards[i].classList.remove('miss'); turn(i, false); }); }
    function end() { if (ended) return; ended = true; board.classList.add('done'); ui.done(); }
    function press(i) {
      // Two unlike cards stay long enough to look at. A press on another card meanwhile turns them back at once; the first moments are kept, for a quick double tap.
      if (t.apart.length) { if (Date.now() - since < 450) return; close(); }
      const c = t.cards[i], was = t.open(i);
      if (!was) return;
      turn(i, true); cards.forEach(el => el.classList.remove('hint'));
      if (was === 'first') { if (t.hint() >= 0) cards[t.hint()].classList.add('hint'); return; }
      if (was === 'miss') { since = Date.now(); t.apart.forEach(k => cards[k].classList.add('miss')); timer = wait(cfg.look || 1300, close); return; }
      cards.forEach((el, k) => { if (t.cards[k] === c) { el.classList.add('found'); el.setAttribute('aria-label', `${cfg.names[c]}, זוג`); } });
      const k = t.found.size / 2; ui.show(k, n);
      let rested = false, heard = false;
      ui.say(cfg.finds[c], cfg.findsAudio.replace('#', c), k < n ? undefined : () => { heard = true; if (rested) end(); });
      // The end waits for the last sentence, but not for ever: another speaker button may have cut it off.
      if (k === n) { wait(1500, () => { rested = true; if (heard) end(); }); wait(6000, end); }
    }
    board.addEventListener('click', e => {
      const el = e.target.closest('button'); if (!el || el.disabled) return;
      if (el !== startButton) return press(+el.dataset.card);
      board.classList.remove('waiting'); startButton.remove(); cards.forEach(b => { b.disabled = false; });
      if (!e.detail) cards[0].focus();
      ui.say(cfg.say, cfg.audio);
    });
    board.addEventListener('dragstart', e => e.preventDefault());
  }
  return { mount, deal, table };
})();
