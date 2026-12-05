'use strict';
const D = require('./data.cjs');
for (const r of D.table()) { console.log(r.id + ' ' + r.measure + '=' + r.value); }
