'use strict';
// Data and puzzle-geometry checks without a browser. Screens and interaction are covered by browser_test.py.
const fs = require('fs'), path = require('path'), vm = require('vm'), assert = require('assert');
const root = path.join(__dirname, '..');
const read = f => fs.readFileSync(path.join(root, f), 'utf8');
function load(files, extra = {}) {
  const c = vm.createContext({ ...extra }); c.window = c;
  files.forEach(f => vm.runInContext(read(f), c));
  return c;
}
const c = load(['data/animals.js', 'js/puzzle.js']);

for (const a of c.ANIMALS) {
  assert(c.HABITATS.some(h => h.id === a.habitat), a.id + ': unknown habitat');
  for (const f of [a.image, a.call.src, a.puzzle?.image, a.dots?.image, a.dots?.audio, a.dots?.doneAudio, ...a.video.sources.map(s => s.src), a.video.poster, ...a.facts.flatMap(x => [x.image, x.audio])].filter(Boolean)) assert(fs.existsSync(path.join(root, f)), 'missing ' + f);
  for (const f of a.facts) {
    assert(f.imageAlt, f.id + ': no alt text');
    for (const word of f.text.match(/[א-ת\u05b0-\u05c7]+/g)) assert(/[\u05b0-\u05bc\u05c1\u05c2]/.test(word), `${f.id}: no vowel marks in ${word}`);
  }
  assert(!a.puzzle !== !a.dots, a.id + ': needs exactly one game');
  if (a.puzzle) assert.equal(a.puzzle.cols * a.puzzle.rows, 30);
  if (a.dots) {
    const p = a.dots.points, near = (q, r) => Math.hypot(q[0] - r[0], q[1] - r[1]);
    assert(p.reduce((s, [x, y], i) => s + x * p[(i + 1) % p.length][1] - p[(i + 1) % p.length][0] * y, 0) > 0, a.id + ': dots must run clockwise');
    p.forEach((q, i) => { assert(q[0] > 40 && q[0] < a.dots.width - 40 && q[1] > 40 && q[1] < a.dots.height - 40); p.slice(0, i).forEach(r => assert(near(q, r) > 85, a.id + ': dots too close')); });
    const drawn = read(a.dots.image); p.forEach(q => assert(drawn.includes(q.map(v => v.toFixed(1)).join(' ')), a.id + ': the picture does not pass through ' + q));
  }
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

const mem = {}, storage = { getItem: k => mem[k] ?? null, setItem: (k, v) => { mem[k] = v; } };
let s = load(['js/storage.js'], { localStorage: storage }).Store;
assert(s.persistent && !s.hasSticker('camel') && s.addSticker('camel') && !s.addSticker('camel'));
assert(load(['js/storage.js'], { localStorage: storage }).Store.hasSticker('camel'), 'sticker lost after reload');
mem['animals-app-v1'] = '{broken'; assert(!load(['js/storage.js'], { localStorage: storage }).Store.hasSticker('camel'));
const blocked = { getItem() { throw new Error(); }, setItem() { throw new Error(); } };
s = load(['js/storage.js'], { localStorage: blocked }).Store;
assert(!s.persistent && s.addSticker('camel') && s.hasSticker('camel'), 'must work when storage is blocked');
console.log('Data, puzzle and dots geometry, storage: PASS');
