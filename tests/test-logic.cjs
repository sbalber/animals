'use strict';
// Data and puzzle-geometry checks without a browser. Screens and interaction are covered by browser_test.py.
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const root = path.join(__dirname, '..');
const exists = f => fs.existsSync(path.join(root, f)) && fs.statSync(path.join(root, f)).size > 0;
const read = f => fs.readFileSync(path.join(root, f), 'utf8');
function load(files, extra = {}) {
  const c = vm.createContext({ ...extra }); c.window = c;
  files.forEach(f => vm.runInContext(read(f), c));
  return c;
}
const NEW = ['opossum', 'tarantula', 'jaguar', 'rabbit', 'colosseum', 'temple'], NEW_GAMES = ['lamp', 'maze', 'pairs', 'listen', 'mosaic', 'band'];
const c = load(['data/animals.js', ...NEW.map(n => `data/items/${n}.js`), ...NEW_GAMES.map(g => `js/${g}.js`), 'data/trip.js', 'js/trip.js', 'js/puzzle.js', 'js/dive.js', 'js/build.js', 'js/brush.js', 'js/hop.js', 'js/drift.js']);
const voweled = (id, text) => { for (const word of text.match(/[א-ת\u05b0-\u05c7]+/g)) assert(/[\u05b0-\u05bc\u05c1\u05c2]/.test(word), `${id}: no vowel marks in ${word}`); };

for (const a of c.ANIMALS.concat(c.PLACES)) {
  assert(a.habitat ? c.HABITATS.some(h => h.id === a.habitat) : c.CONTINENTS.some(h => h.id === a.continent), a.id + ': unknown habitat or continent');
  for (const f of [a.image, a.call.src, a.puzzle?.image, a.dots?.image, a.dots?.audio, a.dots?.doneAudio, ...(a.dive ? [a.dive.image, a.dive.penguin, a.dive.fish, a.dive.chick, a.dive.adult, a.dive.audio, a.dive.doneAudio, ...a.dive.words.map((_, i) => a.dive.wordsAudio.replace('#', i + 1))] : []), ...(a.brush ? [a.brush.image, a.brush.tooth, a.brush.dirt, a.brush.fish, a.brush.smile, a.brush.audio, a.brush.doneAudio, ...a.brush.words.map((_, i) => a.brush.wordsAudio.replace('#', i + 1))] : []), ...(a.sums ? [...a.sums.cards.map(x => x.image), a.sums.audio, a.sums.missAudio, a.sums.doneAudio, ...a.sums.asks.map((_, i) => a.sums.asksAudio.replace('#', i + 1)), ...a.sums.rights.map((_, i) => a.sums.rightsAudio.replace('#', i + 1))] : []), ...(a.build ? [a.build.ground, a.build.sun, a.build.cap, a.build.sphinx, a.build.wink, a.build.audio, a.build.hintAudio, a.build.doneAudio, ...a.build.signs.map(x => a.build.stone.replace('#', x))] : []), ...(a.hop ? [a.hop.stone, a.hop.ground, a.hop.sit, a.hop.air, a.hop.home, a.hop.joey, a.hop.audio, a.hop.missAudio, a.hop.doneAudio, ...a.hop.shapes.flatMap(s => [a.hop.shape, a.hop.asksAudio].map(f => f.replace('#', s)))] : []), ...(a.drift ? [a.drift.globe, a.drift.audio, a.drift.hintAudio, a.drift.doneAudio, ...Object.values(a.drift.pieces).map(p => p.audio)] : []), ...a.video.sources.map(s => s.src), a.video.poster, ...a.facts.flatMap(x => [x.image, x.audio])].filter(Boolean)) assert(fs.existsSync(path.join(root, f)), 'missing ' + f);
  for (const f of a.facts) {
    assert(f.imageAlt, f.id + ': no alt text');
    voweled(f.id, f.text);
  }
  assert.equal([a.puzzle, a.dots, a.dive, a.sums, a.build, a.brush, a.hop, a.drift, ...NEW_GAMES.map(g => a[g])].filter(Boolean).length, 1, a.id + ': needs exactly one game');
  const g = NEW_GAMES.map(k => a[k]).find(Boolean);
  if (g) {
    // Every picture and sound that the game's settings name must exist; `#` stands for each member of one of its lists.
    const lists = [...Object.values(g).filter(Array.isArray), ...Object.values(g).filter(v => v && typeof v === 'object' && !Array.isArray(v)).map(Object.keys)], all = v => typeof v === 'string' ? [v] : v && typeof v === 'object' ? Object.values(v).flatMap(all) : [];
    for (const f of all(g).filter(v => v.startsWith('assets/'))) assert(f.includes('#') ? lists.some(q => q.length && (q.every(x => typeof x === 'string' && exists(f.replace('#', x))) || q.every((_, i) => exists(f.replace('#', i + 1))))) : exists(f), `${a.id}: missing ${f}`);
    [g.title, g.say, g.done, ...(g.words || [])].forEach(t => voweled(a.id, t));
    require(`./parts/${a.id}.cjs`)(a, c, assert);
  }
  if (a.dive) {
    assert.equal(a.dive.words.length, a.dive.count); [a.dive.title, a.dive.say, a.dive.done, ...a.dive.words].forEach(t => voweled(a.id, t));
    for (const rnd of [() => 0, () => .999, Math.random, Math.random, Math.random]) {
      const p = c.Dive.spots(a.dive.count, rnd); assert.equal(p.length, a.dive.count);
      p.forEach(([x, y], i) => { assert(x > .08 && x < .92 && y > .42 && y < .86, 'fish outside the sea'); p.slice(0, i).forEach(q => assert(Math.hypot(q[0] - x, (q[1] - y) * .75) > .1, 'fish too close')); });
    }
  }
  if (a.brush) {
    const { teeth, rubbed, rub } = c.Brush, sum = (a, b) => rubbed(a, b).reduce((s, x) => s + x, 0);
    assert.equal(a.brush.words.length, teeth.length - 1); [a.brush.title, a.brush.say, a.brush.done, ...a.brush.words].forEach(t => voweled(a.id, t));
    teeth.forEach(([x, y], i) => { const r = rubbed([x, y - 60], [x, y + 60]); assert(Math.abs(r[i] - 120) < 1 && Math.abs(sum([x, y - 60], [x, y + 60]) - 120) < 1, 'a rub counts for its own tooth only'); });
    assert.equal(sum([500, 557], [520, 557]), 0, 'the tongue is not a tooth'); assert(rubbed([100, 429], [900, 429]).slice(0, 4).every(d => d > 150 && d < rub / 2), 'one quick pass is not enough');
  }
  if (a.build) {
    const { places, tray, size: [w, h, sw, sh] } = c.Build, p = places(), box = q => assert(q.x >= 0 && q.y >= 0 && q.x + sw <= w && q.y + sh <= h, 'outside the board'), apart = (q, r) => Math.abs(q.x - r.x) >= sw || Math.abs(q.y - r.y) >= sh;
    assert.deepEqual([0, 1, 2, 3].map(r => p.filter(q => q.row === r).length), [4, 3, 2, 1]); assert.equal(a.build.signs.length, p.length);
    p.forEach((q, i) => { assert.equal(q.under.length, q.row ? 2 : 0); q.under.forEach(u => assert(p[u].row === q.row - 1 && p[u].y === q.y + sh && Math.abs(p[u].x - q.x) === sw / 2, 'no support')); p.slice(0, i).forEach(r => assert(apart(q, r))); });
    const all = p.concat(a.build.signs.map((_, i) => tray(i))); all.forEach((q, i) => { box(q); all.slice(0, i).forEach(r => assert(apart(q, r), 'stones overlap')); });
    [a.build.title, a.build.say, a.build.hint, a.build.done].forEach(t => voweled(a.id, t));
  }
  if (a.hop) {
    const h = a.hop, { plan, size: [w, , sw], columns } = c.Hop; let seed = 7; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
    for (let k = 0; k < 300; k++) {
      const p = plan(h.shapes, h.turns, rnd); assert.equal(p.length, 8);
      p.forEach((t, i) => { assert.equal(new Set(t.stones).size, 3); assert(t.stones.includes(t.ask), 'the asked shape is missing'); assert(!i || p[i - 1].ask !== t.ask, 'the same shape twice in a row'); });
      assert.equal(new Set(p.map(t => t.ask)).size, h.shapes.length, 'a shape is never asked');
    }
    columns.forEach((x, i) => assert(x >= 0 && x + sw <= w && (!i || x >= columns[i - 1] + sw), 'stones overlap'));
    h.shapes.forEach(s => assert(h.asks[s] && h.names[s], s)); [h.title, h.say, h.miss, h.done, ...Object.values(h.asks)].forEach(t => voweled(a.id, t));
  }
  if (a.drift) {
    const { names, homes, tray, rings, inside, size: [w, sea, h, least] } = c.Drift, d = a.drift, apart = (q, r) => q.x + q.w <= r.x || r.x + r.w <= q.x || q.y + q.h <= r.y || r.y + r.h <= q.y;
    assert.deepEqual(Object.keys(d.pieces), [...names]); assert.equal(names.length, 7); assert(least * 270 / w >= 48, 'a place is smaller than a finger');
    names.map((_, i) => tray(i)).forEach((q, i, all) => { assert(q.x >= 0 && q.y >= sea && q.x + q.w <= w && q.y + q.h <= h, 'outside the sand'); all.slice(0, i).forEach(r => assert(apart(q, r), 'pieces overlap')); });
    homes.forEach((q, i) => {
      assert(inside(q.list, q.cx, q.cy), q.name + ': its middle is outside it');
      q.list.flat().forEach(([x, y]) => assert(x >= 0 && x <= w && y >= 0 && y <= sea, q.name + ' leaves the map'));
      homes.slice(0, i).forEach(r => assert(!inside(r.list, q.cx, q.cy) && Math.hypot(q.cx - r.cx, q.cy - r.cy) > 125, q.name + ' and ' + r.name + ' cannot be told apart'));
    });
    // Today's map is today's: known places are on the right piece, 11 degrees being the middle of the map (Robinson keeps the equator straight).
    [['africa', 22 - 11, 0], ['south', -60 - 11, 0]].forEach(([n, x, y]) => assert(inside(rings(n, 0), x, y), n)); assert(!inside(rings('africa', 0), -25 - 11, 0) && !inside(rings('south', 0), -25 - 11, 0), 'no Atlantic today');
    const gap = age => { const s = rings('south', age)[0], f = rings('africa', age)[0]; return Math.min(...s.map(p => Math.min(...f.map(q => Math.hypot(p[0] - q[0], p[1] - q[1]))))); };
    assert(gap(220) < 2.5 && gap(0) > 20, 'the Atlantic does not open');
    [d.title, d.say, d.hint, d.done, ...Object.values(d.pieces).map(p => p.text)].forEach(t => voweled(a.id, t));
  }
  if (a.sums) {
    const { cards, tasks, asks, rights } = a.sums, n = Object.fromEntries(cards.map(x => [x.id, x.n])), words = { 2: 'שְׁתַּיִם', 3: 'שָׁלוֹשׁ', 4: 'אַרְבַּע', 7: 'שֶׁבַע', 9: 'תֵּשַׁע' };
    assert.equal(new Set(cards.map(x => x.n)).size, cards.length, 'two cards with one number'); assert(cards.every(x => x.n >= 1 && x.n <= 10));
    assert.equal(asks.length, tasks.length); assert.equal(rights.length, tasks.length - 1);
    tasks.forEach(([p, q, r, hole], i) => {
      assert.equal(n[p] + n[q], n[r], 'wrong sum ' + i); assert(hole === 1 || hole === 2);
      const said = (rights[i] || a.sums.done).match(/! (.*?) וְעוֹד (.*?), זֶה (.*?)\./).slice(1); assert.deepEqual([...said], [p, q, r].map(x => words[n[x]]), 'spoken sum ' + i);
      [p, q, r].forEach((x, k) => assert.equal(asks[i].split(/ וְעוֹד |, זֶה /)[k].replace('?', ''), k === hole ? (k === 1 ? 'מִי' : 'כַּמָּה') : cards.find(y => y.id === x).name, 'question ' + i));
    });
    [a.sums.title, a.sums.say, a.sums.miss, a.sums.done, ...asks, ...rights, ...cards.map(x => x.name)].forEach(t => voweled(a.id, t));
  }
  if (a.puzzle) assert.equal(a.puzzle.cols * a.puzzle.rows, 30);
  if (a.dots) {
    const p = a.dots.points, near = (q, r) => Math.hypot(q[0] - r[0], q[1] - r[1]);
    assert(p.reduce((s, [x, y], i) => s + x * p[(i + 1) % p.length][1] - p[(i + 1) % p.length][0] * y, 0) > 0, a.id + ': dots must run clockwise');
    p.forEach((q, i) => { assert(q[0] > 40 && q[0] < a.dots.width - 40 && q[1] > 40 && q[1] < a.dots.height - 40); p.slice(0, i).forEach(r => assert(near(q, r) > 85, a.id + ': dots too close')); });
    const drawn = read(a.dots.image); p.forEach(q => assert(drawn.includes(q.map(v => v.toFixed(1)).join(' ')), a.id + ': the picture does not pass through ' + q));
  }
}

// The big trip: a path inside the map, stops and questions that are complete, and sounds and pictures that exist.
{
  assert.equal(c.Trip.rolls.join(), '1,2,3,4,?,X,X', 'an X comes up twice in seven');
  const t = c.TRIP, { way, ask, size: [w, h], full } = c.Trip, facts = c.ANIMALS.concat(c.PLACES).flatMap(a => a.facts), sound = n => assert(exists(t.audio.replace('#', n)), 'no sound: ' + n);
  assert.equal(way.length, 31); assert.equal(ask.length, 4); assert.equal(full, 5);
  way.forEach(([x, y], i) => { assert(x > 30 && x < w - 30 && y > 30 && y < h - 30, 'square outside the map'); way.slice(0, i).forEach(q => assert(Math.hypot(q[0] - x, q[1] - y) > 75, 'squares too close: ' + i)); });
  for (const [i, [name, text]] of Object.entries(t.stops)) { assert(+i > 0 && +i < 30 && !ask.includes(+i), 'stop on a wrong square'); voweled('stop ' + i, name + ' ' + text); sound('stop-' + i); }
  for (const [n, text] of Object.entries(t.lines)) { voweled(n, text); sound(n); }
  Object.keys(t.pawns).forEach(k => { assert(t.lines[k]); assert(exists(`assets/trip-pawn-${k}.svg`) && exists(`assets/trip-balloon-${k}.svg`)); });
  for (let i = 0; i <= full; i++) assert(exists(`assets/trip-volcano-${i}.svg`));
  [t.sticker.image, 'assets/trip-map.webp'].forEach(f => assert(exists(f), f));
  assert.equal(new Set(t.questions.map(q => q.id)).size, t.questions.length); assert(t.questions.length >= 40);
  for (const q of t.questions) {
    assert(q.answers.length === 3 && q.answers[q.right] && new Set(q.answers.map(a => a[1])).size === 3, q.id + ': three different answers'); sound('ask-' + q.id); voweled(q.id, q.text);
    assert(!q.fact !== !q.why, q.id + ': one explanation'); if (q.fact) assert(facts.some(f => f.id === q.fact), q.id + ': no such card'); else { voweled(q.id, q.why); sound('why-' + q.id); }
    q.answers.forEach(([p, a]) => { voweled(q.id, a); if (p[0] === '@') assert(exists(`assets/${p.slice(1)}.svg`), p); });
    const cues = c.TRIP_CUES[q.id]; assert(cues && cues.length === q.answers.length && cues.every((x, i) => x > (i ? cues[i - 1] : .5)), q.id + ': times of the answers');
  }
  assert.equal(c.TRIP_CUES.boom.length, 4);
  const right = [0, 1, 2].map(i => t.questions.filter(q => q.right === i).length); assert(Math.min(...right) > 5, 'the right answer is always in the same place: ' + right);
}

const [cols, rows] = [6, 5];
for (let r = 0; r < rows; r++) for (let k = 0; k < cols; k++) {
  const s = c.Puzzle.sides(k, r, cols, rows);
  assert.equal(s[0] === 0, r === 0); assert.equal(s[3] === 0, k === 0);
  if (k < cols - 1) assert.equal(s[1], -c.Puzzle.sides(k + 1, r, cols, rows)[3]); else assert.equal(s[1], 0);
  if (r < rows - 1) assert.equal(s[2], -c.Puzzle.sides(k, r + 1, cols, rows)[0]); else assert.equal(s[2], 0);
  assert(!/NaN|undefined/.test(c.Puzzle.outline(k, r, cols, rows, 200, 180)));
}
assert.deepEqual([...c.Puzzle.shuffle(30)].sort((a, b) => a - b), Array.from({ length: 30 }, (_, i) => i));

// A game's own style sheet may only touch its own game: every selector names it. A bare `.open` once covered the board game's cards.
for (const [game, own] of Object.entries({ lamp: 'lamp', pairs: 'pair', maze: 'maze', listen: 'listen', mosaic: 'mosaic', band: 'band' })) {
  const css = read(`css/${game}.css`).replace(/\/\*[^]*?\*\//g, '').replace(/@keyframes[^{]+\{(?:[^{}]*\{[^{}]*\})*[^{}]*\}/g, '');
  for (const [, list] of css.matchAll(/([^{}]+)\{/g)) if (!list.trim().startsWith('@')) for (const one of list.split(/,(?![^(]*\))/))
    assert(one.includes(own) || (game === 'mosaic' && /^\s*\.alive\[data-picture/.test(one)), `css/${game}.css: "${one.trim()}" is not limited to its game`);
}

const mem = {}, storage = { getItem: k => mem[k] ?? null, setItem: (k, v) => { mem[k] = v; } };
let s = load(['js/storage.js'], { localStorage: storage }).Store;
assert(s.persistent && !s.hasSticker('camel') && s.addSticker('camel') && !s.addSticker('camel'));
assert(load(['js/storage.js'], { localStorage: storage }).Store.hasSticker('camel'), 'sticker lost after reload');
mem['animals-app-v1'] = '{broken'; assert(!load(['js/storage.js'], { localStorage: storage }).Store.hasSticker('camel'));
const blocked = { getItem() { throw new Error(); }, setItem() { throw new Error(); } };
s = load(['js/storage.js'], { localStorage: blocked }).Store;
assert(!s.persistent && s.addSticker('camel') && s.hasSticker('camel'), 'must work when storage is blocked');
console.log('Data, puzzle, dots and dive geometry, brushing, sums, the big trip, storage: PASS');
