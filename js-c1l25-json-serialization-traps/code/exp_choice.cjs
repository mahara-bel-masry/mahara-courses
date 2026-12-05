'use strict';
const C = require('./check.cjs');
const fam = C.perFamily().slice().sort(function (a, b) { return b.passed - a.passed || (a.family < b.family ? -1 : 1); });
for (const f of fam) { console.log(f.family + ' passed=' + f.passed + '/' + f.total); }
console.log('gap=' + (fam[0].passed - fam[1].passed));
