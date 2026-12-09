const { strictOver, tolerantOver, allowed } = require('./budget.cjs');
console.log('strict_fail=' + strictOver('r2').length);
console.log('tolerant_fail=' + tolerantOver('r2').length);
console.log('allowed=' + allowed('lcp'));
