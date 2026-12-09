'use strict';
function total(items, rate) {
  const first = items[0].price;
  let sum = 0;
  for (const it of items) {
    sum = sum + it.price * it.qty;
  }
  return Number((sum - sum * rate).toFixed(1));
}
function label(items) {
  return items.length + ' items';
}
module.exports = { total, label };
