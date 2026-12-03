'use strict';
// measured mistake two of the review: an approval that went out before any run
const cases = require('./proj_review/cases.js');
function computeCartBad(items) {
  let subtotal = 0;
  for (const it of items) subtotal += it.price * it.qty;
  const delivery = items.length === 0 ? 0 : 25;
  if (subtotal >= 100) return Math.round((subtotal + delivery) * 0.9);
  return subtotal + delivery;
}
const approved = true;
if (!approved) throw new Error('the approval never left');
let caught = 0;
for (const c of cases) {
  if (computeCartBad(c.items) !== c.changed) caught += 1;
}
if (caught !== 1) throw new Error('the broken change hid from the fixed cases');
console.log('failing the approval went out before any run and the discounted total came out wrong');
const good = require('./proj_review/cart_pr.js');
for (const c of cases) {
  if (good.computeCart(c.items) !== c.changed) throw new Error('a fixed case turned red before approval');
}
console.log('the fix is running every fixed case before the approval leaves');
