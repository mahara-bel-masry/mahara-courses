'use strict';
var m = require('./legacy.cjs');
var t = require('./tests.cjs');
var res = t.suite(m);
var passed = res.filter(function (x) { return x; }).length;
console.log('tests=' + res.length);
console.log('passed=' + passed);
console.log('failed=' + (res.length - passed));
console.log('functions=' + Object.keys(m).filter(function (k) { return k !== 'rows'; }).length);
