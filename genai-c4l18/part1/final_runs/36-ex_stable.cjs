const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--project=wide', '--grep', 'rows appear after load', '--repeat-each=3', '--retries=0'];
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
const statuses = [];
for (const s of specs) { for (const t of s.tests) { for (const z of (t.results || [])) { statuses.push(z.status); } } }
console.log('exit_code=' + run.status);
console.log('tests=' + specs.length);
console.log('passed=' + stats.expected);
console.log('failed=' + stats.unexpected);
console.log('flaky=' + stats.flaky);
console.log('statuses=' + statuses.join(','));
