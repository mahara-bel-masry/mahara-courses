'use strict';
var t = require('./tests.cjs');
var mods = [require('./original.cjs'), require('./step1.cjs'), require('./step2.cjs'), require('./step3.cjs')];
var failures = 0;
for (var i = 0; i < mods.length; i++) {
  var res = t.suite(mods[i]);
  var passed = res.filter(function (x) { return x; }).length;
  console.log('step' + (i + 1) + '_passed=' + passed);
  if (passed !== res.length) { failures = failures + 1; }
}
console.log('steps=' + mods.length);
console.log('tests=' + t.suite(mods[0]).length);
console.log('passed=' + t.suite(mods[3]).filter(function (x) { return x; }).length);
console.log('failed=' + (t.suite(mods[3]).length - t.suite(mods[3]).filter(function (x) { return x; }).length));
console.log('step_failures=' + failures);
