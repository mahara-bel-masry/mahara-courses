'use strict';
var old = require('./legacy.cjs');
var ed = require('./edited.cjs');
var t = require('./tests.cjs');
var a = t.suite(old), b = t.suite(ed);
var diff = 0;
for (var i = 0; i < a.length; i++) { if (a[i] !== b[i]) { diff = diff + 1; } }
console.log('compared=' + a.length);
console.log('diff=' + diff);
console.log('legacy_total=' + old.total(old.rows));
console.log('edited_total=' + ed.total(ed.rows));
console.log('legacy_qty_known=' + (ed.totalQty(ed.rows) === 7));
