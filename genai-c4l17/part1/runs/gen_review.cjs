'use strict';
// generate the review workspace: the module before and after the pull request,
// the fixed cases, and the written description
const fs = require('fs');
const path = require('path');
const dir = path.join(__dirname, 'proj_review');
fs.mkdirSync(dir, { recursive: true });
const cartBase = `'use strict';
// the cart module before the pull request
function computeCart(items) {
  let subtotal = 0;
  for (const it of items) subtotal += it.price * it.qty;
  const delivery = items.length === 0 ? 0 : 25;
  return subtotal + delivery;
}
module.exports = { computeCart };
`;
const cartPr = `'use strict';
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
`;
const cases = `'use strict';
// the fixed review cases: same carts against both versions
module.exports = [
  { name: 'empty cart', items: [], base: 0, changed: 0 },
  { name: 'small cart', items: [{ price: 30, qty: 2 }], base: 85, changed: 85 },
  { name: 'discounted cart', items: [{ price: 80, qty: 2 }, { price: 40, qty: 1 }], base: 225, changed: 205 },
];
`;
const pr = `pull request: cart discount
module: cart
summary: adds a discount above a threshold and keeps the delivery fee unchanged
`;
fs.writeFileSync(path.join(dir, 'cart_base.js'), cartBase);
fs.writeFileSync(path.join(dir, 'cart_pr.js'), cartPr);
fs.writeFileSync(path.join(dir, 'cases.js'), cases);
fs.writeFileSync(path.join(__dirname, 'pr.md'), pr);
const ok = fs.readFileSync(path.join(dir, 'cart_base.js'), 'utf8') === cartBase
  && fs.readFileSync(path.join(dir, 'cart_pr.js'), 'utf8') === cartPr
  && fs.readFileSync(path.join(dir, 'cases.js'), 'utf8') === cases
  && fs.readFileSync(path.join(__dirname, 'pr.md'), 'utf8') === pr;
if (!ok) throw new Error('the workspace was not written as verified');
console.log('the review workspace is ready with a base module a changed module the fixed cases and a written description');
console.log('exit 0');
