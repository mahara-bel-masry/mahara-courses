'use strict';
const { execFileSync } = require('child_process');
const SCRIPTS = ['ex_adr_parse.cjs', 'ex_adr_validate.cjs', 'ex_status.cjs', 'ex_index.cjs', 'ex_doc_lint.cjs'];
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
