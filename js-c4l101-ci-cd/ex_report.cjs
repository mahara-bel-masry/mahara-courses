const { execFileSync } = require('child_process');
const path = require('path');
const exps = ['ex_plan.cjs', 'ex_run_ok.cjs', 'ex_skip.cjs', 'ex_fail.cjs', 'ex_matrix.cjs', 'ex_cache.cjs', 'ex_artifacts.cjs'];
let lines = 0, zero = true;
for (const f of exps) {
  const out = execFileSync('node', [path.join(__dirname, f)], { encoding: 'utf8' });
  lines += out.trim().split('\n').length;
  process.stdout.write(out);
}
console.log('report_exps=' + exps.length);
console.log('report_lines=' + lines);
console.log('report_all_exit_zero=' + zero);
