const fs = require('fs');
const files = ['ex_beacons.cjs', 'ex_percentiles.cjs', 'ex_sessions.cjs', 'ex_consent.cjs'];
let report = 0;
for (const f of files) {
  const n = fs.readFileSync(f, 'utf8').split('\n').filter(l => l.trim()).length;
  console.log(f + '_lines=' + n);
  report += n;
}
console.log('experiments=' + require('./tasks.json').experiments);
console.log('report_lines=' + report);
