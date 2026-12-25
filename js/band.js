'use strict';
// The Levites' orchestra: the four players sound a short tune, and the child plays it after them. Every round adds one note. No timer, no losing.
window.Band = (() => {
  // The board's own units, 1000 x 1200, also those of its picture (tools/film/temple.py).
  const W = 1000, H = 1200, FIRST = 2;
  // The longest tune; a round plays its beginning. The first two notes differ, and no player sounds three times running.
  function plan(tools, rounds, rnd = Math.random) {
    const all = [];
    while (all.length < rounds + FIRST - 1) {
      const n = all.length, left = tools.filter(x => !(n === 1 && x === all[0]) && !(n > 1 && x === all[n - 1] && x === all[n - 2]));
      all.push(left[Math.floor(rnd() * left.length)]);
    }
    return all;
  }
  const part = (all, round) => all.slice(0, round + FIRST);
  const EAR = '<svg class="band-ear" viewBox="0 0 60 60"><path d="M18 28C16 10 44 6 45 25C46 37 34 37 34 47C33 56 21 55 21 46M26 28C26 19 37 19 36 27C35 32 30 31 30 37" fill="none" stroke="#7a3b10" stroke-width="5" stroke-linecap="round"/></svg>';
  const HAND = '<svg class="band-hand" viewBox="0 0 60 60"><path d="M24 34V12a5 5 0 0 1 10 0V28l12 3q6 2 5 8l-3 12q-1 4-5 4H28q-4 0-6-3L12 39q-2-5 3-6 3 0 9 6Z" fill="#fff8ea" stroke="#7a3b10" stroke-width="4" stroke-linejoin="round"/></svg>';
  const NOTE = '<svg viewBox="0 0 60 60" aria-hidden="true"><path d="M22 44V14L48 8V38M22 24L48 18" fill="none" stroke="#7a3b10" stroke-width="5" stroke-linejoin="round"/><ellipse cx="15" cy="45" rx="9" ry="7" fill="#7a3b10"/><ellipse cx="41" cy="39" rx="9" ry="7" fill="#7a3b10"/></svg>';
  function mount(root, cfg, ui) {
    const all = plan(cfg.tools, cfg.total, api.rnd), step = cfg.step || 720, longest = cfg.total + FIRST - 1;
    const src = (s, n) => s.replace('#', n);
    root.innerHTML = `<div class="band-board" role="group" aria-label="תזמורת הלוויים" data-mode="wait" style="--ratio:${W / H};background-image:url('${cfg.stage}')">${cfg.tools.map((n, i) => `<button class="band-tool band-${n}" data-tool="${n}" style="left:${i % 2 ? 51.5 : 2.5}%;top:${i < 2 ? 18 : 51.5}%" aria-label="${cfg.names[n]}" disabled><img class="band-rest" src="${src(cfg.image, n)}" alt=""><img class="band-play" src="${src(cfg.play, n)}" alt=""></button>`).join('')}<div class="band-bar"><button class="band-free" aria-label="נגינה חופשית" aria-pressed="false" disabled>${NOTE}</button><span class="band-signs" aria-hidden="true">${EAR}${HAND}<span class="band-dots">${'<i></i>'.repeat(longest)}</span></span><button class="band-again" aria-label="לשמוע שוב" disabled><span aria-hidden="true">🔊</span></button></div><button class="band-start"><span aria-hidden="true">▶</span> מַתְחִילִים</button></div><p class="band-made">${cfg.madeNote}</p>`;
    const board = root.firstElementChild, tools = Object.fromEntries([...root.querySelectorAll('.band-tool')].map(el => [el.dataset.tool, el])), dots = [...root.querySelectorAll('.band-dots i')], free = root.querySelector('.band-free'), again = root.querySelector('.band-again'), startButton = root.querySelector('.band-start');
    // mode: wait (for the start button), talk (a line is spoken and the tune comes next), listen (the tune is played), turn (the child plays), rest (between them), free, done
    let mode = 'wait', round = 0, tune = part(all, 0), at = 0, misses = 0, since = 0, run = 0;
    // Timers belong to a run: a new one ends what the last one had planned.
    const wait = (ms, f, mine = run) => setTimeout(() => { if (board.isConnected && mine === run) f(); }, ms);
    const set = m => { mode = board.dataset.mode = m; since = performance.now(); };
    // The files are fetched early, so that a note sounds as soon as it is pressed.
    if (location.protocol !== 'file:') cfg.tools.forEach(n => fetch(src(cfg.notes, n)).catch(() => {}));
    function sound(n) {
      const el = tools[n]; el.classList.remove('on', 'miss'); void el.offsetWidth; el.classList.add('on');
      clearTimeout(el.off); el.off = setTimeout(() => el.classList.remove('on'), Math.min(560, step * .8)); ui.sound(src(cfg.notes, n));
    }
    const show = k => dots.forEach((d, i) => { d.className = i < tune.length ? (i < k ? 'full' : '') : 'none'; });
    const hint = n => Object.values(tools).forEach(el => el.classList.toggle('hint', el.dataset.tool === n));
    // Says a line and goes on after it, but not sooner than ms: with the sound off it is over at once.
    function talk(text, file, ms, then) {
      run++; set('talk'); const mine = run;
      ui.say(text, file, () => wait(Math.max(250, ms - (performance.now() - since)), then, mine));
    }
    function listen() {
      run++; set('listen'); at = 0; show(0); hint(null); const mine = run;
      const next = i => {
        if (document.querySelector('.speaker.playing')) return wait(300, () => next(i), mine); // the page's own speaker talks now
        if (i === tune.length) { show(0); return turn(); }
        sound(tune[i]); show(i + 1); wait(step, () => next(i + 1), mine);
      };
      wait(200, () => next(0), mine);
    }
    function turn() { set('turn'); hint(misses > 1 ? tune[0] : null); ui.say(cfg.turn, cfg.turnAudio); }
    function press(n) {
      if (n !== tune[at]) {
        misses++; hint(null); const el = tools[n]; el.classList.remove('miss', 'on'); void el.offsetWidth; el.classList.add('miss');
        return talk(cfg.miss, cfg.missAudio, 1500, listen);
      }
      at++; sound(n); show(at); hint(misses > 1 && at < tune.length ? tune[at] : null);
      if (at < tune.length) return;
      run++; set('rest'); round++; misses = 0; ui.show(round, cfg.total);
      if (round === cfg.total) return wait(step + 200, finish);
      wait(step + 200, () => { tune = part(all, round); show(0); talk(cfg.more, cfg.moreAudio, 1500, listen); });
    }
    // All four, one after the other and then together.
    function finish() {
      cfg.tools.forEach((n, i) => wait(i * step * .45, () => sound(n)));
      wait(step * 2.2, () => { set('done'); again.disabled = free.disabled = true; ui.done(); });
    }
    function freely(on) {
      if (on) { run++; ui.quiet(); ui.note(''); hint(null); set('free'); } else { misses = 0; listen(); }
      free.setAttribute('aria-pressed', String(on));
    }
    board.addEventListener('click', e => {
      const el = e.target.closest('button'); if (!el || el.disabled) return;
      if (el === startButton) {
        startButton.remove(); [...Object.values(tools), free, again].forEach(b => { b.disabled = false; });
        if (!e.detail) tools[cfg.tools[0]].focus();
        show(0); talk(cfg.say, cfg.audio, 1800, listen);
      } else if (el === free) { if (mode !== 'rest') freely(mode !== 'free'); }
      else if (el === again) { if (mode === 'free') freely(false); else if (mode !== 'rest') listen(); }
      else if (mode === 'free' || mode === 'done') sound(el.dataset.tool);
      else if (mode === 'turn') press(el.dataset.tool);
      else if (mode === 'talk' && performance.now() - since > 5000) listen(); // the line was cut off by another one
    });
    board.addEventListener('dragstart', e => e.preventDefault());
    show(0);
  }
  const api = { mount, plan, part, size: [W, H], rnd: Math.random };
  return api;
})();
