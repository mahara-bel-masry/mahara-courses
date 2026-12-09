const fs = require('fs');
const path = require('path');
function load() { return JSON.parse(fs.readFileSync(path.join(__dirname, 'recording.json'), 'utf8')); }
function longTasks(rec) { return rec.tasks.filter((t) => t.duration_ms > 50); }
function blockingMs(rec) { return longTasks(rec).reduce((s, t) => s + (t.duration_ms - 50), 0); }
function longest(rec) { return rec.tasks.slice().sort((a, b) => (b.duration_ms - a.duration_ms) || (a.id < b.id ? -1 : 1))[0]; }
function children(rec, id) { return rec.frames.filter((f) => f.parent === id); }
function totalOf(rec, frame) {
  let total = frame.self_ms;
  for (const c of children(rec, frame.id)) total += totalOf(rec, c);
  return total;
}
function selfTotal(rec) { return rec.frames.reduce((s, f) => s + f.self_ms, 0); }
function hottest(rec) {
  return rec.frames.slice().sort((a, b) => (b.self_ms - a.self_ms) || (a.id < b.id ? -1 : 1))[0];
}
function over(rec, threshold) {
  return rec.frames.filter((f) => totalOf(rec, f) >= threshold).sort((a, b) => (totalOf(rec, b) - totalOf(rec, a)) || (a.id < b.id ? -1 : 1));
}
module.exports = { load, longTasks, blockingMs, longest, totalOf, selfTotal, hottest, over };
