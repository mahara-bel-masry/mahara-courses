'use strict';
function order(items) {
  return items
    .map((i) => ({ ...i, score: i.score }))
    .sort((a, b) => (b.score - a.score) || a.id.localeCompare(b.id));
}
function moved(original, sorted) {
  return original.filter((it, idx) => sorted[idx].id !== it.id).length;
}
module.exports = { order, moved };
