'use strict';
// run the fixed cases against both versions before writing any note
const before = require('./proj_review/cart_base.js');
const after = require('./proj_review/cart_pr.js');
const cases = require('./proj_review/cases.js');
let changed = 0;
for (const c of cases) {
  if (before.computeCart(c.items) !== c.base) throw new Error('the base version drifted from a fixed case');
  if (after.computeCart(c.items) !== c.changed) throw new Error('the changed version broke a fixed case');
  if (c.base !== c.changed) changed += 1;
}
if (changed !== 1) throw new Error('the change touched more than the discounted cart');
console.log('the opened change kept every fixed case green and changed only the discounted cart');
console.log('exit 0');
