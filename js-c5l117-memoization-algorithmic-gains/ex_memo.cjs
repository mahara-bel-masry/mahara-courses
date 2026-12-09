const m = require('./memo.cjs');
const rec = m.load();
const naive = m.naiveCalls(rec.fib_n);
const memo = m.memoCalls(rec.fib_n);
console.log('calls_memo=' + memo);
console.log('saved_calls=' + (naive - memo));
console.log('ratio=' + Math.round(naive / memo));
