'use strict';
var a = require('./original.cjs');
var b = require('./step4.cjs');
var t = require('./tests.cjs');
var ra = t.suite(a), rb = t.suite(b);
var diff = 0;
for (var i = 0; i < ra.length; i++) { if (ra[i] !== rb[i]) { diff = diff + 1; } }
console.log('compared=' + ra.length);
console.log('diff=' + diff);
console.log('total_original=' + a.total(a.rows));
console.log('total_final=' + b.total(b.rows));
console.log('labels_same=' + (a.label(a.rows[0]) === b.label(b.rows[0])));
