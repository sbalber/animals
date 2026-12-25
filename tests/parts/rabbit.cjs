'use strict';
// The rules of the rabbit game without a browser. c holds the globals of the site's scripts.
module.exports = (item, c, assert) => {
  const g = item.listen, { plan, fades } = c.Listen, animal = id => c.ANIMALS.find(a => a.id === id);
  assert.equal(g.who.length, g.total); assert.equal(new Set(g.who).size, g.who.length);
  for (const id of g.who) { assert(animal(id) && animal(id).image, id); assert(g.rights[id], id + ': no answer'); if (id !== 'rabbit') assert(animal(id).call.src.endsWith('-call.m4a'), id + ': no call of its own'); }
  // Everything that was made in a computer is on the list that gets the label.
  assert.deepEqual([...g.made].sort(), ['camel', 'hippo', 'rabbit']); g.made.forEach(id => assert(id === 'rabbit' || animal(id).call.note.replace(/[\u05B0-\u05C7]/g, '').includes('להמחשה'), id));
  const places = [0, 0, 0], firsts = new Set();
  for (let n = 0; n < 300; n++) {
    let seed = n * 7919 + 1; const turns = plan(g.who, () => (seed = seed * 16807 % 2147483647) / 2147483647);
    assert.deepEqual(turns.map(t => t.ask).sort(), [...g.who].sort(), 'each animal is heard once'); firsts.add(turns[0].ask);
    for (const t of turns) {
      assert(t.cards.length === 3 && new Set(t.cards).size === 3 && t.cards.includes(t.ask)); places[t.cards.indexOf(t.ask)]++;
      for (const pressed of t.cards.filter(x => x !== t.ask)) { const out = fades(t, pressed); assert(out && out !== t.ask && out !== pressed, 'the wrong card fades'); }
    }
  }
  assert.equal(firsts.size, 6); assert(Math.min(...places) > 500, 'the answer is always in the same place: ' + places);
};
