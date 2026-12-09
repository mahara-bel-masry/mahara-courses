const fs = require('fs');
const files = ['ex_delta.cjs', 'ex_percent.cjs', 'ex_budget.cjs', 'ex_check.cjs'];
let report = 0;
for (const f of files) {
  const n = fs.readFileSync(f, 'utf8').split('\n').filter(l => l.trim()).length;
  console.log(f + '_lines=' + n);
  report += n;
}
console.log('experiments=4');
console.log('report_lines=' + report);
