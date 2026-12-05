'use strict';
const { table } = require('./check.cjs');
for (const r of table()) console.log('op=' + r.op + ' cfg=' + r.cfg + ' next=' + r.next + ' exec=' + r.exec + ' items=' + r.items + ' status=' + r.status);
