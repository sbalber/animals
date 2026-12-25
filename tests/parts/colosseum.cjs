'use strict';
// The rules of the colosseum game without a browser. c holds the globals of the site's scripts.
module.exports = (item, c, assert) => {
  const { pictures, plan, colour, colours, spot, stones, size: [w, h, cell, cols, rows], tray } = c.Mosaic, g = item.mosaic;
  let seed = 7; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
  assert.deepEqual([...g.pictures], ['fish', 'flower', 'cat']); assert.equal(g.total, g.pictures.length); assert.equal(g.words.length, g.pictures.length);
  for (const n of g.pictures) {
    const p = pictures[n], box = colours(p); assert(p, n);
    assert.equal(p.rows.length, rows, n); p.rows.forEach(r => assert.equal(r.length, cols / 2, n + ': a row of the wrong length'));
    for (let r = 0; r < rows; r++) for (let k = 0; k < cols; k++) { assert.equal(colour(p, r, k), colour(p, r, cols - 1 - k), n + ': not symmetric'); assert(box.includes(colour(p, r, k)), n + ': a colour that is not in the box'); }
    assert(box.length >= 3 && box.length <= 4 && box.every(k => stones[k]) && box.includes(p.back), n + ': colours'); assert(p.holes >= 8 && p.holes <= 12, n + ': holes');
    assert.equal(new Set(box.map(k => stones[k][2])).size, box.length, n + ': two colours with the same mark');
    for (let i = 0; i < 300; i++) {
      const q = plan(p, rnd); assert.equal(q.length, p.holes);
      q.forEach(([r, k], a) => { assert(k >= cols / 2 && k < cols && r >= 0 && r < rows, n + ': a hole on the ready side'); q.slice(0, a).forEach(([s, m]) => assert(Math.abs(r - s) + Math.abs(k - m) > 1, n + ': holes side by side')); });
      assert(box.every(k => q.some(([r, m]) => colour(p, r, m) === k)), n + ': a stone nobody needs');
    }
  }
  const last = spot(rows - 1, cols - 1); assert(spot(0, 0).x >= 0 && last.x + cell <= w && last.y + cell <= tray.y, 'the picture runs into the box');
  assert(tray.x + 3 * tray.step + tray.size <= w && tray.y + tray.size <= h && tray.size <= tray.step, 'the stones leave the box');
  assert(286 * cell / w >= 34 && 286 * tray.size / w >= 48, 'too small on a narrow phone');
};
