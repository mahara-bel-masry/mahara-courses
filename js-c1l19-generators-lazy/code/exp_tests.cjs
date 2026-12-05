'use strict';
const { results } = require('./check.cjs');
for (const r of results()) console.log('test=' + r.n + ' name=' + r.name + ' cfg=' + r.cfg + ' result=' + (r.pass ? 'pass' : 'fail'));
