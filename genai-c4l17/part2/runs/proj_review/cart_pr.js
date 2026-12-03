'use strict';
// the cart module as the pull request changed it: a discount above a threshold
function applyDiscount(subtotal) {
  if (subtotal >= 100) {
    return subtotal - subtotal * 0.1;
  }
  return subtotal;
}
function computeCart(items) {
  // temporary until the sale ends
  let subtotal = 0;
  for (const it of items) subtotal += it.price * it.qty;
  const delivery = items.length === 0 ? 0 : 25;
  return applyDiscount(subtotal) + delivery;
}
module.exports = { computeCart, applyDiscount };
