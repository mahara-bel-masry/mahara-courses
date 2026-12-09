const d = require('./tasks.json');
function compute(steps) { let s = 0; for (let i = 1; i <= steps; i++) s += i * i; return s; }
const r = compute(d.steps);
console.log('result=' + r);
console.log('steps=' + d.steps);
