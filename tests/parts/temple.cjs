'use strict';
// The rules of the temple game without a browser. c holds the globals of the site's scripts.
const fs = require('fs'), path = require('path');
module.exports = (item, c, assert) => {
  const b = item.band, { plan, part, size } = c.Band, n = b.total + 1, tools = [...b.tools];
  assert.equal(tools.length, 4); assert.equal(b.total, 4); assert.deepEqual([...size], [1000, 1200]);
  tools.forEach(x => { assert(b.names[x], x + ' has no name'); [b.image, b.play, b.notes].forEach(f => assert(fs.existsSync(path.join(__dirname, '../..', f.replace('#', x))), f.replace('#', x))); });
  assert(fs.existsSync(path.join(__dirname, '../..', b.stage)));
  const seen = new Set(), first = new Set();
  for (let k = 0; k < 2000; k++) {
    const all = [...plan(tools, b.total)]; assert.equal(all.length, n); assert(all.every(x => tools.includes(x)));
    assert.notEqual(all[0], all[1], 'the first tune is one note twice');
    all.forEach((x, i) => { if (i > 1) assert(!(x === all[i - 1] && x === all[i - 2]), 'three times running: ' + all); });
    for (let r = 0; r < b.total; r++) { const t = [...part(all, r)]; assert.equal(t.length, r + 2); assert.deepEqual(t.slice(0, r + 1), r ? [...part(all, r - 1)] : [all[0]], 'a round does not begin like the last one'); }
    all.forEach(x => seen.add(x)); first.add(all[0]);
  }
  assert.equal(seen.size, 4); assert.equal(first.size, 4);
  // Fixed chance gives a fixed tune, and the edges of chance stay inside the list.
  assert.deepEqual([...plan(tools, 4, () => .5)], [...plan(tools, 4, () => .5)]); [0, .999999].forEach(v => assert(plan(tools, 4, () => v).every(x => tools.includes(x))));
};
