const p = require('./parse.cjs');
const d = require('./decide.cjs');
const rows = p.adv.map(a => ({ id: a.id, action: d.decide(a) }));
const c = k => rows.filter(r => r.action === k).length;
console.log('upgrade=' + c('upgrade') + ' disable=' + c('disable') + ' hold=' + c('hold'));
console.log('paths=3');
for (const r of rows) console.log(r.id + ' action=' + r.action);
