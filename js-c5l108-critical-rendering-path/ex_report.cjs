'use strict';
const { execFileSync } = require('child_process');
const path = require('path');
const names = ['ex_stages.cjs', 'ex_parse.cjs', 'ex_bottleneck.cjs', 'ex_defer.cjs'];
let lines = 0;
for (const n of names) {
  const out = execFileSync(process.execPath, [path.join(__dirname, n)], { encoding: 'utf8' });
  lines = lines + out.trim().split('\n').length;
}
console.log('experiments=' + names.length);
console.log('report_lines=' + lines);
