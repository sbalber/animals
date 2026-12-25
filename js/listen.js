'use strict';
// The listening game: the rabbit hears someone far away, and the child finds out who it was. A wrong card plays its own sound, so the two can be compared. No timer, no losing.
window.Listen = (() => {
  const W = 1000, H = 1150, CHOICES = 3; // the board's own units; tools/film/rabbit.py draws the field for them
  const shuffle = (a, rnd) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  // Every animal is heard once, and is always on one of its three cards.
  const plan = (who, rnd = Math.random) => shuffle(who, rnd).map(ask => ({ ask, cards: shuffle([ask, ...shuffle(who.filter(w => w !== ask), rnd).slice(0, CHOICES - 1)], rnd) }));
  // After two misses one wrong card goes away: not the one that was just pressed, because its sound is about to be heard.
  const fades = (turn, pressed) => turn.cards.find(c => c !== turn.ask && c !== pressed);
  const plain = s => s.replace(/[\u05B0-\u05BC\u05C1\u05C2\u05C7]/g, '');
  const ARCS = [[60, 1], [120, .8], [180, .6]].map(([r, o], i) => `<path style="--i:${i}" stroke-opacity="${o}" d="M${(r * .5).toFixed(0)} ${-r}A${r * 1.15} ${r * 1.15} 0 0 1 ${(r * .5).toFixed(0)} ${r}"/>`).join('');
  const WAVES = `<svg class="listen-waves" viewBox="0 0 ${W} 520" aria-hidden="true"><g transform="translate(80 270)">${ARCS}</g><g transform="translate(920 270) scale(-1 1)">${ARCS}</g></svg>`;
  const OFF = '<svg class="listen-off" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48" fill="#fff8ea"/><path d="M22 40h14l20-17v54l-20-17H22z" fill="#253b30"/><path d="M66 40l18 20M84 40l-18 20" stroke="#d2452f" stroke-width="7" stroke-linecap="round"/></svg>';
  function mount(root, cfg, ui, rnd = Math.random) {
    const turns = plan(cfg.who, rnd), animal = id => window.ANIMALS.find(a => a.id === id), sound = id => id === 'rabbit' ? cfg.thump : animal(id).call.src;
    root.innerHTML = `<div class="listen-board waiting" role="group" aria-label="הארנבון המקשיב" style="--ratio:${W / H};background-image:url('${cfg.field}')">${WAVES}<button class="listen-rabbit" aria-label="לחיצה על האוזניים משמיעה שוב את הקול" disabled><img class="listen-ear left" src="${cfg.ear}" alt=""><img class="listen-ear" src="${cfg.ear}" alt=""><img class="listen-body" src="${cfg.body}" alt=""></button>${OFF}<span class="listen-made" hidden>${cfg.madeNote}</span><div class="listen-cards">${'<button class="listen-card" disabled></button>'.repeat(CHOICES)}</div><button class="listen-start"><span aria-hidden="true">▶</span> מַתְחִילִים</button></div>`;
    const board = root.firstElementChild, rabbit = root.querySelector('.listen-rabbit'), cards = [...root.querySelectorAll('.listen-card')], made = root.querySelector('.listen-made'), start = root.querySelector('.listen-start');
    // flow counts what the game began: a pause or a sound that belongs to something older does not go on.
    let turn = 0, misses = 0, busy = false, heard = false, flow = 0;
    const wait = (ms, f) => { const mine = flow; setTimeout(() => { if (mine === flow && board.isConnected) f(); }, ms); };
    // Plays with `play`, and goes on when it was heard, but not before `least` ms: with the sound off it is over at once.
    function stage(play, least, then) {
      const mine = ++flow, from = Date.now(); board.classList.remove('hearing', 'muted'); cards.forEach(c => c.classList.remove('sounding')); made.hidden = true;
      play(() => { if (mine === flow) wait(Math.max(0, least - (Date.now() - from)), then); });
    }
    const label = id => { made.hidden = !cfg.made.includes(id); };
    function hear() {
      heard = true;
      stage(then => ui.sound(sound(turns[turn].ask), then), 1800, () => board.classList.remove('hearing', 'muted'));
      board.classList.add('hearing'); board.classList.toggle('muted', window.Store.muted);
      wait(9000, () => board.classList.remove('hearing', 'muted')); // another speaker button may have cut the sound off
    }
    function deal() {
      misses = 0; busy = false;
      cards.forEach((el, i) => { const a = animal(turns[turn].cards[i]); el.className = 'listen-card new'; el.disabled = false; el.setAttribute('aria-label', plain(a.name)); el.innerHTML = `<img src="${a.image}" alt="">`; });
    }
    function right(el, id) {
      busy = true; let gone = false; const next = () => { if (gone) return; gone = true; if (++turn < turns.length) { deal(); hear(); } else finish(); };
      stage(then => ui.say(cfg.rights[id], cfg.rightsAudio.replace('#', id), then), 1500, next);
      el.classList.add('right'); label(id); ui.show(turn + 1); wait(7000, next);
    }
    function wrong(el, id) {
      stage(then => ui.say(cfg.miss, cfg.missAudio, then), 900, () => {
        stage(then => ui.sound(sound(id), then), 1500, hear);
        el.classList.add('sounding'); label(id);
      });
      el.classList.remove('new', 'miss'); void el.offsetWidth; el.classList.add('miss');
      if (++misses === 2) { const out = cards[turns[turn].cards.indexOf(fades(turns[turn], id))]; out.disabled = true; out.classList.add('gone'); }
    }
    function finish() {
      if (cards.includes(document.activeElement)) rabbit.focus();
      flow++; busy = true; made.hidden = true; cards.forEach(c => { c.disabled = true; }); board.classList.add('done'); ui.done();
    }
    deal(); cards.forEach(c => { c.disabled = true; });
    board.addEventListener('click', e => {
      const el = e.target.closest('button'); if (!el || el.disabled) return;
      if (el === start) {
        board.classList.remove('waiting'); [rabbit, ...cards].forEach(b => { b.disabled = false; });
        if (!e.detail) rabbit.focus();
        start.remove(); stage(then => ui.say(cfg.say, cfg.audio, then), 600, hear);
      } else if (busy) return;
      else if (el === rabbit || !heard) hear(); // nobody can answer before the first sound
      else { const id = turns[turn].cards[cards.indexOf(el)]; (id === turns[turn].ask ? right : wrong)(el, id); }
    });
    board.addEventListener('dragstart', e => e.preventDefault());
  }
  return { mount, plan, fades, size: [W, H] };
})();
