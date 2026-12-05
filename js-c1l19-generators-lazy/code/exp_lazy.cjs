'use strict';
const { makeIds, take } = require('./data.cjs');
const a = makeIds('id-', 'A'); const r3 = take(3, a);
console.log('take3 items=' + r3.length + ' exec=' + a.st.executed + ' next=' + a.st.nextCalls);
const b = makeIds('id-', 'A'); const r1000 = take(1000, b);
console.log('take1000 items=' + r1000.length + ' exec=' + b.st.executed);
const c = makeIds('id-', 'A'); const r0 = take(0, c);
console.log('take0 items=' + r0.length + ' exec=' + c.st.executed);
const d = makeIds('id-', 'A'); const out = [];
for (const v of d) { out.push(v); if (out.length === 2) break; }
console.log('break2 items=' + out.length + ' exec=' + d.st.executed);
