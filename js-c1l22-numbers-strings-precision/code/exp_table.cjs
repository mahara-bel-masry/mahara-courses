'use strict';
for (const r of require('./check.cjs').table()) { console.log('case=' + r.id + ' measure=' + r.measure + ' value=' + r.value); }
