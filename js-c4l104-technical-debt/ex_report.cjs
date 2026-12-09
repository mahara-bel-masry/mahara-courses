'use strict';
const { execFileSync } = require('child_process');
const SCRIPTS = ['ex_scan.cjs', 'ex_score.cjs', 'ex_sort.cjs', 'ex_interest.cjs', 'ex_list.cjs'];
let lines = 0;
let zero = true;
for (const s of SCRIPTS) {
  const out = execFileSync(process.execPath, [s], { encoding: 'utf8', cwd: __dirname });
  lines += out.trim().split('\n').length;
  if (out.trim().length === 0) zero = false;
}
console.log(`report_exps=${SCRIPTS.length}`);
console.log(`report_lines=${lines}`);
console.log(`report_all_exit_zero=${zero}`);
