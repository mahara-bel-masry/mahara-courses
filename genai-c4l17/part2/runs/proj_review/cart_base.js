'use strict';
// the cart module before the pull request
function computeCart(items) {
  let subtotal = 0;
  for (const it of items) subtotal += it.price * it.qty;
  const delivery = items.length === 0 ? 0 : 25;
  return subtotal + delivery;
}
module.exports = { computeCart };
