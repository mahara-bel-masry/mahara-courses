'use strict';
const C = require('./check.cjs');
const res = C.results();
for (const r of res) { console.log(r.family + ' ' + r.n + ' ' + r.name + '=' + (r.pass ? 'pass' : 'fail')); }
const ok = res.filter(function (r) { return r.pass; }).length;
console.log('passed=' + ok + '/' + res.length);
