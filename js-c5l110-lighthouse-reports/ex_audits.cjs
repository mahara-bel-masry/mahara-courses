const lh = require('./lh.cjs');
const r = lh.load('before.json');
console.log('audits=' + r.audits.length);
console.log('failing=' + lh.failing(r).length);
console.log('performance=' + lh.scoreOf(r, 'performance'));
console.log('accessibility=' + lh.scoreOf(r, 'accessibility'));
console.log('best_practices=' + lh.scoreOf(r, 'best-practices'));
console.log('seo=' + lh.scoreOf(r, 'seo'));
