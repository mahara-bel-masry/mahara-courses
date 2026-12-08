const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--project=wide', '--grep', 'fixture setups'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const report = JSON.parse(fs.readFileSync(path.join(outDir, 'report.json'), 'utf8'));
const stats = report.stats;
function walk(suites, acc) {
  for (const s of suites || []) {
    for (const sp of s.specs || []) { acc.push(sp); }
    walk(s.suites, acc);
  }
  return acc;
}
const specs = walk(report.suites, []);
const ann = [];
for (const s of specs) { for (const t of s.tests) { for (const a of (t.annotations || [])) { ann.push(a); } } }
const pick = function (type) { return ann.filter(function (a) { return a.type === type; }).map(function (a) { return a.description; }); };
console.log('exit_code=' + run.status);
console.log('tests=' + specs.length);
console.log('passed=' + stats.expected);
console.log('worker_setups=' + pick('worker_setups').join(','));
console.log('test_setups=' + pick('test_setups').join(','));
