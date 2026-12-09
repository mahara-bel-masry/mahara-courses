'use strict';
var prev = require('./step2.cjs');
function priceOf(r) { return r.qty * r.price; }
function total(list) { return list.map(priceOf).reduce(function (a, b) { return a + b; }, 0); }
module.exports = { rows: prev.rows, total: total, label: prev.label };
