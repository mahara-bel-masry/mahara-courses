const p = require('./prof.cjs');
const rec = p.load();
console.log('functions=' + rec.functions.length);
console.log('hottest=' + p.hottest(rec).name);
console.log('hottest_self_ms=' + p.hottest(rec).self_ms);
console.log('self_total_ms=' + p.selfTotal(rec));
console.log('threshold_ms=40');
console.log('functions_over=' + p.over(rec, 40).length);
