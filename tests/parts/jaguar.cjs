'use strict';
// The rules of the jaguar game without a browser. c holds the globals of the site's scripts.
module.exports = (item, c, assert) => {
  const g = item.pairs, { deal, table } = c.Pairs, plain = a => JSON.parse(JSON.stringify(a));
  assert.equal(g.cards.length, g.total); assert.equal(new Set(g.cards).size, 6);
  for (const k of g.cards) { assert(g.names[k], k + ': no name'); assert(/[\u05b0-\u05bc]/.test(g.finds[k]), k + ': no vowel marks'); }
  for (const rnd of [() => 0, () => .999, Math.random, Math.random]) assert.deepEqual(plain(deal(g.cards, rnd)).sort(), [...g.cards, ...g.cards].sort());
  assert.notDeepEqual(plain(deal(g.cards, () => 0)), plain(deal(g.cards, () => .5)));
  const t = table(['a', 'b', 'c', 'a', 'b', 'c'], 3), open = (...i) => i.map(k => t.open(k)).join();
  assert.equal(open(0, 0), 'first,'); assert.equal(t.open(1), 'miss');                    // the same card twice is nothing
  assert.deepEqual(plain(t.apart), [0, 1]); assert.equal(t.open(2), '');                   // nothing opens until the two are closed
  assert.deepEqual(plain(t.close()), [0, 1]); assert.equal(t.found.size, 0);
  assert.equal(open(0), 'first'); assert.equal(t.hint(), -1); t.open(2); t.close();
  assert.equal(open(3, 4), 'first,miss'); t.close(); assert.equal(t.hint(), -1);           // no card is open yet
  t.open(0); assert.equal(t.hint(), 3); assert.equal(t.open(3), 'pair'); assert.equal(open(0, 3), ',');
  t.open(1); assert.equal(t.hint(), -1); t.open(4); assert.equal(open(5, 2), 'first,pair'); assert.equal(t.found.size, 6);
};
