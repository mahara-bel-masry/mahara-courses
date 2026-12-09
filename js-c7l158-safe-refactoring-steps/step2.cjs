'use strict';
var prev = require('./step1.cjs');
function priceOf(r) { return r.qty * r.price; }
function total(list) {
  var sum = 0;
  for (var i = 0; i < list.length; i++) { sum = sum + priceOf(list[i]); }
  return sum;
}
module.exports = { rows: prev.rows, total: total, label: prev.label };
