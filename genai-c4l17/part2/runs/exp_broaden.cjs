'use strict';
// measured mistake three of the author side: editing beyond what the notes asked
const fs = require('fs');
const path = require('path');
const source = fs.readFileSync(path.join(__dirname, 'proj_review', 'cart_pr.js'), 'utf8');
const cases = require('./proj_review/cases.js');
const broad = source.replace('items.length === 0 ? 0 : 25', 'items.length === 0 ? 0 : 0');
if (broad === source) throw new Error('the delivery fee line moved');
const mod = { exports: {} };
new Function('module', 'exports', broad)(mod, mod.exports);
let broke = 0;
for (const c of cases) {
  if (mod.exports.computeCart(c.items) !== c.changed) broke += 1;
}
if (broke === 0) throw new Error('the extra change broke nothing');
console.log('failing the author changed more than the notes asked and a fixed case broke');
const fixed = require('./proj_review/cart_fixed.js');
for (const c of cases) {
  if (fixed.computeCart(c.items) !== c.changed) throw new Error('the bounded edit broke a fixed case');
}
console.log('the fix is editing only what the notes asked and letting the cases prove the rest');
