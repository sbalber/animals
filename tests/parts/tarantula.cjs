'use strict';
// The rules of the tarantula game without a browser. c holds the globals of the site's scripts.
module.exports = (item, c, assert) => {
  const { plan, way, straight, place, levels, size: [W, H] } = c.Maze, g = item.maze;
  assert.equal(levels.length, g.total); assert.equal(g.words.length, g.total - 1, 'words after every maze but the last');
  assert.deepEqual([...g.looks].sort(), ['down', 'down2', 'side', 'side2', 'up', 'up2']);
  let seed = 7; const seeded = () => (seed = seed * 16807 % 2147483647) / 2147483647;
  for (let k = 0; k < 60; k++) {
    const mazes = plan(k < 30 ? seeded : undefined); let before = 0;
    assert.equal(mazes.length, 3);
    mazes.forEach((m, i) => {
      const n = m.cols * m.rows, links = m.doors.reduce((s, d) => s + d.length, 0) / 2;
      assert.equal(m.doors.length, n);
      m.doors.forEach((d, a) => { assert.equal(new Set(d).size, d.length); d.forEach(b => { assert(m.doors[b].includes(a), 'a door opens both ways'); assert(Math.abs(a % m.cols - b % m.cols) + Math.abs(Math.floor(a / m.cols) - Math.floor(b / m.cols)) === 1, 'doors join neighbours'); }); });
      // All cells joined with one door less than there are cells: exactly one way between any two.
      const seen = new Set([0]); for (const a of seen) m.doors[a].forEach(b => seen.add(b));
      assert.equal(seen.size, n, 'every cell can be reached'); assert.equal(links, n - 1, 'no loops');
      const p = way(m, m.start, m.goal), [lo, hi] = levels[i].way;
      assert(m.start < m.cols && m.goal >= n - m.cols, 'from the top row to the bottom row'); assert.equal(m.doors[m.goal].length, 1, 'home is a dead end');
      assert(p.length - 1 >= lo && p.length - 1 <= hi, `maze ${i}: ${p.length - 1} steps`); assert(p.length > before, 'each way is longer than the one before'); before = p.length;
      p.forEach((a, j) => { if (j) assert(m.doors[p[j - 1]].includes(a), 'the way uses doors'); }); assert.deepEqual(way(m, m.goal, m.start), [...p].reverse()); assert.deepEqual(way(m, 3, 3), [3]);
      m.doors.forEach((d, a) => d.forEach(b => assert(straight(m, a, b), 'a neighbour is straight ahead'))); assert(!straight(m, m.start, m.start));
      const { size, at } = place(m); assert(size * 270 / W >= 44, 'a cell is at least 44 px on a phone 320 px wide');
      for (let a = 0; a < n; a++) { const [x, y] = at(a); assert(x >= size / 2 - .01 && x <= W - size / 2 + .01 && y >= 90 && y <= H - size / 2 + .01, 'the maze fits the board'); }
    });
  }
  plan(() => 0); plan(() => .999); // odd dice still give mazes
};
