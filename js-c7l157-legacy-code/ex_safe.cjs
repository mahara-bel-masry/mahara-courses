'use strict';
var old = require('./legacy.cjs');
var ed = require('./edited.cjs');
var t = require('./tests.cjs');
var before = t.suite(old);
var after = t.suite(ed);
var passed = after.filter(function (x) { return x; }).length;
var same = 0;
for (var i = 0; i < before.length; i++) { if (before[i] === after[i]) { same = same + 1; } }
console.log('tests=' + after.length);
console.log('passed=' + passed);
console.log('failed=' + (after.length - passed));
console.log('added=' + (Object.keys(ed).length - Object.keys(old).length));
console.log('changed=' + (before.length - same));
console.log('same=' + same);
