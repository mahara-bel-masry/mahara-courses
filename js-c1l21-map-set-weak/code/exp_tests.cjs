'use strict';
const res = require('./check.cjs').results();
for (const r of res) { console.log('test=' + r.n + ' name=' + r.name + ' struct=' + r.struct + ' result=' + (r.pass ? 'pass' : 'fail')); }
