const { execFileSync } = require('node:child_process');
const exps = ['ex_main', 'ex_worker', 'ex_transfer'];
let total = 0;
const counts = {};
for (const e of exps) {
  const s = execFileSync(process.execPath, [e + '.cjs'], { encoding: 'utf8' });
  const lines = s.trim().split('\n').filter(Boolean);
  counts[e] = lines.length;
  total += lines.length;
}
for (const e of exps) console.log(e + '.cjs_lines=' + counts[e]);
console.log('experiments=' + exps.length);
console.log('report_lines=' + (total + 2));
