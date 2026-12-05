'use strict';
const rows = require('./check.cjs').table();
for (const r of rows) { console.log('struct=' + r.struct + ' measure=' + r.measure + ' value=' + r.value); }
