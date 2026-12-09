const fs = require('fs');
const path = require('path');
function data() {
  return JSON.parse(fs.readFileSync(path.join(__dirname, 'recording.json'), 'utf8'));
}
function makeObjects(n) {
  const out = [];
  for (let i = 0; i < n; i += 1) out.push({ id: i, payload: 'x' + i });
  return out;
}
function keepNeeded(objs, k) {
  return objs.slice(0, k);
}
function attachHandlers(objs, h) {
  const list = [];
  for (let i = 0; i < h; i += 1) list.push(function onEvent() { return objs.length + i; });
  return list;
}
function mark(roots) {
  const seen = new Set();
  const counted = new Set();
  const stack = roots.slice();
  while (stack.length) {
    const item = stack.pop();
    if (!item || seen.has(item)) continue;
    seen.add(item);
    if (Array.isArray(item)) {
      for (const child of item) if (child && typeof child === 'object') stack.push(child);
    } else if (typeof item === 'object') {
      counted.add(item);
    }
  }
  return counted.size;
}
module.exports = { data, makeObjects, keepNeeded, attachHandlers, mark };
