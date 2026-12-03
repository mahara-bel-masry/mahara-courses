'use strict';
// the fixed review cases: same carts against both versions
module.exports = [
  { name: 'empty cart', items: [], base: 0, changed: 0 },
  { name: 'small cart', items: [{ price: 30, qty: 2 }], base: 85, changed: 85 },
  { name: 'discounted cart', items: [{ price: 80, qty: 2 }, { price: 40, qty: 1 }], base: 225, changed: 205 },
];
