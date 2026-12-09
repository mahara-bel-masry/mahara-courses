const fs = require('fs');
const files = ['ex_pass.cjs', 'ex_fail.cjs', 'ex_tolerance.cjs', 'ex_gate.cjs'];
let report = 0;
for (const f of files) {
  const n = fs.readFileSync(f, 'utf8').split('\n').filter(l => l.trim()).length;
  console.log(f + '_lines=' + n);
  report += n;
}
console.log('experiments=' + require('./tasks.json').experiments);
console.log('report_lines=' + report);
