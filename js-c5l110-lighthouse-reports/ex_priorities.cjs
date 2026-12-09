const lh = require('./lh.cjs');
const r = lh.load('before.json');
const list = lh.opportunities(r);
const top = list.slice(0, 3);
console.log('top=' + top.length);
top.forEach((a, i) => console.log('top' + (i + 1) + '=' + a.id));
console.log('top_savings_ms=' + top.reduce((s, a) => s + a.details.savings_ms, 0));
console.log('rest_savings_ms=' + (lh.totalSavings(r) - top.reduce((s, a) => s + a.details.savings_ms, 0)));
console.log('share_pct=' + Math.round((top.reduce((s, a) => s + a.details.savings_ms, 0) / lh.totalSavings(r)) * 100));
