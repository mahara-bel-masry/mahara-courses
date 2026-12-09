'use strict';
const rows = [
  { criterion: 'tests_stay_green', optA: true, optB: true },
  { criterion: 'old_callers_safe', optA: false, optB: true },
  { criterion: 'rate_visible_to_callers', optA: true, optB: true },
  { criterion: 'old_api_kept', optA: false, optB: true }
];
let metA = 0, metB = 0;
for (const r of rows) { if (r.optA) metA++; if (r.optB) metB++; }
const chosen = metA >= metB ? 'optA' : 'optB';
console.log('cost_entries=' + rows.length);
console.log('criteria=' + rows.length);
console.log('optA_met=' + metA);
console.log('optB_met=' + metB);
console.log('chosen=' + chosen);
