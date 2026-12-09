const { spawnSync } = require('child_process');
const path = require('path');
const steps = ['ex_audits.cjs', 'ex_opportunities.cjs', 'ex_priorities.cjs', 'ex_compare.cjs'];
let lines = 0;
for (const s of steps) {
  const r = spawnSync(process.execPath, [path.join(__dirname, s)], { encoding: 'utf8' });
  if (r.status !== 0) { console.error(r.stderr); process.exit(1); }
  const n = r.stdout.split('\n').filter((x) => x.length > 0).length;
  console.log(s + '_lines=' + n);
  lines += n;
}
console.log('experiments=' + steps.length);
console.log('report_lines=' + lines);
