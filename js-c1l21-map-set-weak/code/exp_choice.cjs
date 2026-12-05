'use strict';
const per = require('./check.cjs').perStruct();
const ranked = per.slice().sort(function (a, b) { return b.passed - a.passed || (a.struct < b.struct ? -1 : 1); });
console.log('choice=' + ranked[0].struct + ' passed=' + ranked[0].passed);
console.log('second=' + ranked[1].struct + ' passed=' + ranked[1].passed);
console.log('gap=' + (ranked[0].passed - ranked[1].passed));
console.log('structs=' + per.length);
