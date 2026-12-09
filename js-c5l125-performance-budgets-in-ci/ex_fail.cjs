const { keys, B, run, strictOver } = require('./budget.cjs');
const over = strictOver('r2');
console.log('metrics=' + keys.length);
console.log('fail=' + over.length);
console.log('broke=' + over.join(','));
console.log('over_by=' + (run('r2').lcp - B.lcp));
