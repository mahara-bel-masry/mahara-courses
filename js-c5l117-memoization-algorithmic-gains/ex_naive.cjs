const m = require('./memo.cjs');
const rec = m.load();
console.log('fib_n=' + rec.fib_n);
console.log('fib_value=' + m.naiveFib(rec.fib_n));
console.log('calls_naive=' + m.naiveCalls(rec.fib_n));
