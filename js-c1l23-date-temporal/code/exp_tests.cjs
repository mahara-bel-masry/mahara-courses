'use strict';
const C = require('./check.cjs');
for (const r of C.results()) { console.log(r.family + ' ' + r.n + ' ' + r.name + '=' + (r.pass ? 'pass' : 'fail')); }
