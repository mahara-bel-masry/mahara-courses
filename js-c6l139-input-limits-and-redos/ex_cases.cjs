const g = require('./guard.cjs');
const rows = g.run();
const acc = rows.filter(r => r.got === 'accept').length;
const rej = rows.filter(r => r.got === 'reject').length;
console.log('cases=' + rows.length + ' accepted=' + acc + ' rejected=' + rej);
for (const r of rows) console.log(r.id + ' got=' + r.got + ' expect=' + r.expect);
