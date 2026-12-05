'use strict';
const per = require('./check.cjs').perFamily();
const ranked = per.slice().sort(function (a, b) { return b.passed - a.passed || (a.family < b.family ? -1 : 1); });
console.log('choice=' + ranked[0].family + ' passed=' + ranked[0].passed);
console.log('second=' + ranked[1].family + ' passed=' + ranked[1].passed);
console.log('gap=' + (ranked[0].passed - ranked[1].passed));
console.log('families=' + per.length);
