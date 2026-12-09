'use strict';
var base = require('./original.cjs');
function total(list) {
  var sum = 0;
  for (var i = 0; i < list.length; i++) { sum = sum + list[i].qty * list[i].price; }
  return sum;
}
module.exports = { rows: base.rows, total: total, label: base.label };
