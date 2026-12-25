'use strict';
// The hopping game: a voice names a shape, and the kangaroo hops to the stone that shows it. Eight hops lead to the joey. No timer, no losing.
window.Hop = (() => {
  // The board's own units, 1000 x 1150. A stone is 272 x 218 and the kangaroo's picture is 380 wide, standing on the point FOOT in it (see tools/film/kangaroo.py).
  const W = 1000, H = 1150, SW = 272, SH = 218, FOOT = [215, 337], ROW = 420, STEP = 471, COLS = [30, 364, 698];
  const base = { x: 364, y: ROW + STEP };
  const shuffle = (a, rnd) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  // Every shape is asked before one comes back, the same shape is never asked twice in a row, and the asked shape is always on one of the three stones.
  function plan(shapes, turns, rnd = Math.random) {
    const asked = [];
    while (asked.length < turns) {
      const more = shuffle(shapes, rnd);
      if (more[0] === asked.at(-1)) more.push(more.shift());
      asked.push(...more);
    }
    return asked.slice(0, turns).map(ask => ({ ask, stones: shuffle([ask, ...shuffle(shapes.filter(s => s !== ask), rnd).slice(0, 2)], rnd) }));
  }
  function mount(root, cfg, { onStart, onAsk, onMiss, onRight, onDone }) {
    const turns = plan(cfg.shapes, cfg.turns), n = turns.length;
    const calm = matchMedia('(prefers-reduced-motion: reduce)').matches, wait = (ms, f) => setTimeout(() => { if (board.isConnected) f(); }, calm ? 60 : ms);
    const at = (x, y) => `left:${(x / W * 100).toFixed(2)}%;top:${(y / H * 100).toFixed(2)}%`, src = s => cfg.shape.replace('#', s);
    const stand = p => at(p.x + SW / 2 - FOOT[0], p.y + 110 - FOOT[1]); // where the kangaroo's picture goes when it stands on the stone at p
    const face = shape => `<img src="${cfg.stone}" alt="">${shape ? `<img class="hop-shape" src="${src(shape)}" alt="">` : ''}`;
    root.innerHTML = `<div class="hop-board waiting" role="group" aria-label="שביל האבנים של הקנגורו" style="--ratio:${W / H};background-image:url('${cfg.ground}')"><img class="hop-joey" src="${cfg.joey}" alt="" style="--grow:.7"><span class="hop-stone hop-base" style="${at(base.x, base.y)}">${face('')}</span>${COLS.map((x, i) => `<button class="hop-stone" data-stone="${i}" aria-label="${cfg.names[turns[0].stones[i]]}" disabled style="${at(x, ROW)}">${face(turns[0].stones[i])}</button>`).join('')}<span class="hop-kangaroo" style="${stand(base)}"><img class="hop-sit" src="${cfg.sit}" alt=""><img class="hop-air" src="${cfg.air}" alt=""><img class="hop-home" src="${cfg.home}" alt=""></span><button class="hop-again" aria-label="לשמוע שוב" disabled><span aria-hidden="true">🔊</span></button><button class="hop-start"><span aria-hidden="true">▶</span> מַתְחִילִים</button></div>`;
    const board = root.firstElementChild, kangaroo = root.querySelector('.hop-kangaroo'), joey = root.querySelector('.hop-joey'), baseStone = root.querySelector('.hop-base'), stones = [...root.querySelectorAll('button.hop-stone')], again = root.querySelector('.hop-again'), startButton = root.querySelector('.hop-start');
    let turn = 0, misses = 0, busy = true;
    const deal = () => stones.forEach((el, i) => { const s = turns[turn].stones[i]; el.innerHTML = face(s); el.setAttribute('aria-label', cfg.names[s]); el.className = 'hop-stone new'; el.style.cssText = at(COLS[i], ROW); });
    function ask() { misses = 0; busy = false; onAsk(turn, turns[turn].ask); }
    // One hop: up to the stone, and then the whole path slides down until that stone is the new starting place.
    function leap(i) {
      busy = true; stones.forEach(el => el.classList.remove('hint'));
      kangaroo.classList.toggle('left', i === 0); kangaroo.classList.add('air'); kangaroo.style.cssText = stand({ x: COLS[i], y: ROW });
      onRight(turn + 1, n);
      wait(560, () => { kangaroo.classList.remove('air'); wait(280, () => slide(i)); });
    }
    function slide(i) {
      board.classList.add('slide'); turn++;
      stones.forEach((el, k) => { el.style.cssText = k === i ? at(base.x, base.y) : at(COLS[k], ROW + STEP); el.classList.toggle('gone', k !== i); });
      baseStone.style.cssText = at(base.x, base.y + STEP); kangaroo.style.cssText = stand(base); kangaroo.classList.remove('left');
      board.style.backgroundPositionY = `${turn * STEP / H * board.offsetHeight}px`; joey.style.setProperty('--grow', .7 + .3 * turn / n);
      wait(520, () => {
        board.classList.remove('slide'); baseStone.innerHTML = face(turns[turn - 1].ask); baseStone.style.cssText = at(base.x, base.y);
        if (turn < n) { deal(); ask(); } else finish();
      });
    }
    function finish() {
      stones.forEach(el => { el.disabled = true; el.classList.add('away'); }); again.disabled = true;
      joey.classList.add('in');
      wait(850, () => { board.classList.add('done'); onDone(); });
    }
    board.addEventListener('click', e => {
      const el = e.target.closest('button'); if (!el || el.disabled) return;
      if (el === startButton) {
        board.classList.remove('waiting'); startButton.remove(); [...stones, again].forEach(b => { b.disabled = false; });
        if (!e.detail) stones[0].focus();
        busy = false; onStart(turns[0].ask);
      } else if (busy) return;
      else if (el === again) onAsk(turn, turns[turn].ask);
      else if (turns[turn].stones[+el.dataset.stone] === turns[turn].ask) leap(+el.dataset.stone);
      else {
        el.classList.remove('miss', 'new'); void el.offsetWidth; el.classList.add('miss');
        if (++misses > 1) stones[turns[turn].stones.indexOf(turns[turn].ask)].classList.add('hint');
        onMiss(turn, turns[turn].ask);
      }
    });
    board.addEventListener('dragstart', e => e.preventDefault());
  }
  return { mount, plan, size: [W, H, SW, SH], columns: COLS };
})();
