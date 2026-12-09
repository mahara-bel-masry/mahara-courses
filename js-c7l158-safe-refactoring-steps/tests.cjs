'use strict';
function suite(mod) {
  var out = [];
  out.push(mod.total(mod.rows) === 65);
  out.push(mod.total([]) === 0);
  out.push(mod.total(mod.rows.slice(0, 2)) === 45);
  out.push(mod.rows.length === 3);
  out.push(mod.label(mod.rows[0]) === 'Hassan:2');
  out.push(mod.label(mod.rows[1]) === 'Mona:1');
  out.push(mod.label(mod.rows[2]) === 'Sami:4');
  out.push(mod.total([{ qty: 3, price: 3 }]) === 9);
  out.push(mod.label({ name: 'Nour', qty: 7 }) === 'Nour:7');
  return out;
}
module.exports = { suite: suite };
