'use strict';
const cp = require('child_process');
const path = require('path');
const EXPS = ['ex_versions', 'ex_compare', 'ex_changelog', 'ex_notes', 'ex_tag', 'ex_gate'];
let lines = 0, failed = 0;
for (const e of EXPS) {
  const out = cp.execFileSync(process.execPath, [path.join(__dirname, e + '.cjs')], { encoding: 'utf8' });
  const rows = out.split('\n').filter(Boolean);
  lines += rows.length;
  process.stdout.write(out);
  if (out.includes('failed=1')) failed++;
}
console.log('report_exps=' + EXPS.length);
console.log('report_lines=' + lines);
console.log('report_all_exit_zero=' + (failed === 0));
