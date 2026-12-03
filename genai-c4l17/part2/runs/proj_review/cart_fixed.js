'use strict';
// the cart module after the review notes: named constants and no leftover comment
const DISCOUNT_THRESHOLD = 100;
const DISCOUNT_RATE = 0.1;
function applyDiscount(subtotal) {
  if (subtotal >= DISCOUNT_THRESHOLD) {
    return subtotal - subtotal * DISCOUNT_RATE;
  }
  return subtotal;
}
function computeCart(items) {
  let subtotal = 0;
  for (const it of items) subtotal += it.price * it.qty;
  const delivery = items.length === 0 ? 0 : 25;
  return applyDiscount(subtotal) + delivery;
}
module.exports = { computeCart, applyDiscount };
