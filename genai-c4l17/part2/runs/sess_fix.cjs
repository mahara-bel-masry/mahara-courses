'use strict';
// apply the three agreed changes and nothing else, then prove the fixed cases
const fs = require('fs');
const path = require('path');
const before = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_pr.js'), 'utf8');
let fixed = before;
const header = '// the cart module as the pull request changed it: a discount above a threshold';
if (fixed.split(header).length !== 2) throw new Error('the module header drifted');
fixed = fixed.replace(header, '// the cart module after the review notes: named constants and no leftover comment\nconst DISCOUNT_THRESHOLD = 100;\nconst DISCOUNT_RATE = 0.1;');
if (fixed.split('subtotal >= 100').length !== 2) throw new Error('the bare threshold moved');
fixed = fixed.replace('subtotal >= 100', 'subtotal >= DISCOUNT_THRESHOLD');
if (fixed.split('subtotal * 0.1').length !== 2) throw new Error('the bare rate moved');
fixed = fixed.replace('subtotal * 0.1', 'subtotal * DISCOUNT_RATE');
if (fixed.split('  // temporary until the sale ends\n').length !== 2) throw new Error('the leftover comment moved');
fixed = fixed.replace('  // temporary until the sale ends\n', '');
if (fixed.split('\n').length !== before.split('\n').length + 1) throw new Error('the edit changed more than the agreed lines');
fs.writeFileSync(path.join(__dirname, 'proj_review', 'cart_fixed.js'), fixed);
const saved = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_fixed.js'), 'utf8');
if (saved !== fixed) throw new Error('the fixed module changed on the way to the file');
if (saved.indexOf('const DISCOUNT_THRESHOLD') === -1 || saved.indexOf('const DISCOUNT_RATE') === -1) throw new Error('a named constant is missing');
if (saved.indexOf('temporary') !== -1) throw new Error('the leftover comment survived');
const base = require('./proj_review/cart_base.js');
const changed = require('./proj_review/cart_fixed.js');
const cases = require('./proj_review/cases.js');
for (const c of cases) {
  if (changed.computeCart(c.items) !== c.changed) throw new Error('the fixed module broke a fixed case');
  if (c.base === c.changed && changed.computeCart(c.items) !== base.computeCart(c.items)) throw new Error('the fix moved a case the notes never mentioned');
}
console.log('the author edited the module within the requested bounds and every fixed case stayed green');
console.log('exit 0');
