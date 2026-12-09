'use strict';
// The "after" version: what the pull request proposes.
const TAX = 0.14;
function total(items, rate = TAX) {
  return items.reduce((sum, item) => sum + item.price * item.qty, 0) * (1 + rate);
}
function names(items) {
  return items.map((item) => item.name);
}
module.exports = { total, names, TAX };
