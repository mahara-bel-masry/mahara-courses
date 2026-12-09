const { data, strictOver } = require('./budget.cjs');
const names = data.runs.map(r => r.name);
const blocked = names.filter(n => strictOver(n).length > 0);
console.log('gates=' + names.length);
console.log('passed=' + (names.length - blocked.length));
console.log('blocked=' + blocked.length);
console.log('blocked_runs=' + blocked.join(','));
