const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const files = ['ex_leak.cjs', 'ex_fix.cjs', 'ex_snapshot.cjs'];
let total = 0;
for (const f of files) {
  const out = execFileSync('node', [path.join(__dirname, f)], { encoding: 'utf8' }).trim();
  const lines = out.split('\n').length;
  total += lines;
  console.log(f + '_lines=' + lines);
}
console.log('experiments=' + files.length);
console.log('report_lines=' + (total + 2));
