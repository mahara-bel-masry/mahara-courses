'use strict';
const C = require('./check.cjs');
const fams = C.perFamily().slice().sort(function (a, b) { return b.passed - a.passed || (a.family < b.family ? -1 : 1); });
for (const f of fams) { console.log(f.family + ' passed=' + f.passed + '/' + f.total); }
