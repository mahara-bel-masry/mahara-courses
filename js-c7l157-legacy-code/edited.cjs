'use strict';
var base = require('./legacy.cjs');
function totalQty(list) {
  var s = 0;
  for (var i = 0; i < list.length; i++) { s += list[i].qty; }
  return s;
}
module.exports = { rows: base.rows, total: base.total, findById: base.findById, formatName: base.formatName, totalQty: totalQty };
