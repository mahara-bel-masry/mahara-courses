'use strict';
var m = require('./legacy.cjs');
function suite(mod) {
  var out = [];
  out.push(mod.total(mod.rows) === 65);
  out.push(mod.findById('b2').name === 'Mona');
  out.push(mod.findById('zz') === null);
  out.push(mod.formatName(mod.rows[0]) === 'HASSAN / 2');
  out.push(mod.rows.length === 3);
  out.push(mod.findById('a1').qty === 2);
  out.push(mod.total([]) === 0);
  out.push(mod.formatName(mod.rows[2]) === 'SAMI / 4');
  out.push(mod.total(mod.rows.slice(0, 2)) === 45);
  return out;
}
module.exports = { suite: suite };
