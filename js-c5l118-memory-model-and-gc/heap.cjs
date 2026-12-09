const fs = require('fs');
const path = require('path');
function load() { return JSON.parse(fs.readFileSync(path.join(__dirname, 'recording.json'), 'utf8')); }
function makeForest(total, roots) {
  const nodes = new Map();
  for (let i = 1; i <= total; i++) nodes.set(i, { id: i, next: [] });
  const per = Math.floor(total / roots);
  for (let r = 0; r < roots; r++) {
    const start = r * per + 1;
    const end = r === roots - 1 ? total : (r + 1) * per;
    for (let i = start; i <= end; i++) {
      const l = start + 2 * (i - start) + 1;
      const rr = start + 2 * (i - start) + 2;
      if (l <= end) nodes.get(i).next.push(l);
      if (rr <= end) nodes.get(i).next.push(rr);
    }
  }
  const rootIds = [];
  for (let r = 0; r < roots; r++) rootIds.push(r * per + 1);
  return { nodes, rootIds };
}
function mark(nodes, rootIds) {
  const seen = new Set();
  const stack = [...rootIds];
  while (stack.length) {
    const id = stack.pop();
    if (seen.has(id) || !nodes.has(id)) continue;
    seen.add(id);
    for (const n of nodes.get(id).next) stack.push(n);
  }
  return seen;
}
function makeCycle(size) {
  const nodes = new Map();
  for (let i = 1; i <= size; i++) nodes.set(i, { id: i, next: [] });
  for (let i = 1; i <= size; i++) nodes.get(i).next.push(i === size ? 1 : i + 1);
  return nodes;
}
module.exports = { load, makeForest, mark, makeCycle };
