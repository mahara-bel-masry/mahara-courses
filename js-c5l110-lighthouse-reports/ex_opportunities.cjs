const lh = require('./lh.cjs');
const r = lh.load('before.json');
const list = lh.opportunities(r);
console.log('opportunities=' + list.length);
console.log('total_savings_ms=' + lh.totalSavings(r));
list.forEach((a, i) => console.log('rank' + (i + 1) + '=' + a.id + ':' + a.details.savings_ms));
