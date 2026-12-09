'use strict';
function lineTotal(item) {
  return item.price * item.qty;
}
function totalPrice(items, rate = 0.1) {
  let sum = 0;
  for (const item of items) {
    sum = sum + lineTotal(item);
  }
  return Math.round((sum - sum * rate) * 100) / 100;
}
function labelFor(items) {
  return items.length + ' items';
}
module.exports = { totalPrice, labelFor };
