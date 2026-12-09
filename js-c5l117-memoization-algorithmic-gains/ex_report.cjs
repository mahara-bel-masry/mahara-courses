const { spawnSync } = require('child_process');
const path = require('path');
const steps = ['ex_naive.cjs', 'ex_memo.cjs', 'ex_sum.cjs'];
let lines = 0;
for (const s of steps) {
  const r = spawnSync(process.execPath, [path.join(__dirname, s)], { encoding: 'utf8' });
  const out = r.stdout.trim().split('\n').filter(Boolean);
  console.log(s + '_lines=' + out.length);
  lines += out.length;
}
console.log('experiments=' + steps.length);
console.log('report_lines=' + lines);
