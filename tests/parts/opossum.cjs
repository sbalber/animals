'use strict';
// The rules of the opossum game without a browser. c holds the globals of the site's scripts.
module.exports = (item, c, assert) => {
  const g = item.lamp, { plan, lit, radius, spots, slots, size: [W, H] } = c.Lamp, kinds = Object.keys(g.guests);
  assert.equal(g.words.length, g.total); assert.equal(slots.length, g.total); assert.equal(spots.length, 12);
  spots.forEach(([k]) => assert(g.names[k], 'no name for ' + k));
  for (const rnd of [() => 0, () => .999, ...Array(20).fill(Math.random)]) {
    const who = plan(g.total, kinds, rnd);
    assert.equal(who.length, spots.length); assert.equal(who.filter(w => w === 'baby').length, g.total);
    const rest = who.filter(w => w !== 'baby'); assert(rest.every(w => kinds.includes(w))); assert.equal(new Set(rest).size, rest.length, 'a guest sits in two places');
  }
  assert(new Set(Array.from({ length: 30 }, () => plan(g.total, kinds).join())).size > 5, 'the places do not change');
  // On the narrowest phone the board is 260 px wide and a place is 50 px: places must neither touch each other nor leave the board.
  const need = 50 * W / 260;
  spots.forEach(([, x, y], i) => {
    assert(x >= need / 2 && x <= W - need / 2 && y >= need / 2 && y <= H - need / 2, 'place outside the board: ' + i);
    spots.slice(i + 1).forEach(([, u, v]) => assert(Math.max(Math.abs(x - u), Math.abs(y - v)) >= need || Math.hypot(x - u, y - v) >= need, 'places touch: ' + i));
    assert(slots.every(([, v]) => v - y > need), 'a rider covers a place');
  });
  for (const w of [260, 330, 475, 700]) { const r = radius(w); assert(r * w / W >= 72); spots.forEach(s => assert(lit([s[1], s[2]], s, r) && !lit([s[1], s[2] + r], s, r))); }
};
