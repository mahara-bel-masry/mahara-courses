const { execFileSync } = require('child_process');
const path = require('path');
const files = ['ex_weak.cjs', 'ex_registry.cjs', 'ex_limit.cjs'];
let total = 0;
for (const f of files) {
  const out = execFileSync(process.execPath, ['--expose-gc', path.join(__dirname, f)], { encoding: 'utf8' }).trim();
  const lines = out.split('\n').length;
  total += lines;
  console.log(f + '_lines=' + lines);
}
console.log('experiments=' + files.length);
console.log('report_lines=' + (total + 2));
