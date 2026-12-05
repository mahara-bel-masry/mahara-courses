'use strict';
for (const r of require('./check.cjs').results()) { console.log('test=' + r.n + ' name=' + r.name + ' family=' + r.family + ' result=' + (r.pass ? 'pass' : 'fail')); }
