const p = require('./prof.cjs');
const rec = p.load();
console.log('frames=' + rec.frames.length);
console.log('self_total_ms=' + p.selfTotal(rec));
console.log('hottest=' + p.hottest(rec).name);
console.log('hottest_self_ms=' + p.hottest(rec).self_ms);
console.log('root_total_ms=' + p.totalOf(rec, rec.frames.filter((f) => f.parent === null)[0]));
