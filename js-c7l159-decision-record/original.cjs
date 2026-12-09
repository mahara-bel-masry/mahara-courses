'use strict';
const RATE = 0.1;
function lineTotal(item) {
  return item.price * item.qty;
}
function totalPrice(items) {
  let sum = 0;
  for (const item of items) {
    sum = sum + lineTotal(item);
  }
  return Math.round((sum - sum * RATE) * 100) / 100;
}
function labelFor(items) {
  return items.length + ' items';
}
module.exports = { totalPrice, labelFor };
