const { keys, strictOver } = require('./budget.cjs');
const over = strictOver('r1');
console.log('metrics=' + keys.length);
console.log('pass=' + (keys.length - over.length));
console.log('fail=' + over.length);
