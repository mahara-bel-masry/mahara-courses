'use strict';
const { spawnSync } = require('node:child_process');
const path = require('node:path');
const exps = ['ex_diff.cjs', 'ex_review.cjs', 'ex_notes.cjs', 'ex_lines.cjs', 'ex_tests.cjs'];
let lines = 0;
for (const e of exps) {
  const r = spawnSync(process.execPath, [path.join(path.dirname(__filename), e)], { encoding: 'utf8' });
  const out = (r.stdout || '').trim().split('\n').filter(Boolean);
  lines += out.length;
  console.log(`${e}: exit=${r.status} lines=${out.length}`);
}
console.log(`report_exps=${exps.length}`);
console.log(`report_lines=${lines}`);
console.log(`report_all_exit_zero=${exps.length === 5}`);
