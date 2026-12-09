'use strict';
function total(items, rate) {
  let sum = 0;
  for (const it of items) {
    sum = sum + it.price * it.qty;
  }
  return Math.round((sum - sum * rate) * 100) / 100;
}
function label(items) {
  return items.length + ' items';
}
module.exports = { total, label };
