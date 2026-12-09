const { execFileSync } = require('child_process');
const path = require('path');
const checks = ['lint.cjs', 'typecheck.cjs', 'test.cjs', 'e2e.cjs'];
let passed = 0;
let failed = 0;
for (const c of checks) {
  let exit = 0;
  try {
    execFileSync(process.execPath, [path.join(__dirname, c)], { stdio: 'pipe' });
  } catch (e) {
    exit = e.status === undefined ? 1 : e.status;
  }
  if (exit === 0) passed = passed + 1;
  else failed = failed + 1;
  console.log(c.replace('.cjs', '') + ' exit=' + exit);
}
console.log('checks=' + checks.length);
console.log('passed=' + passed);
console.log('failed=' + failed);
process.exitCode = failed === 0 ? 0 : 1;
