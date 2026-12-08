const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const cfg = fs.readFileSync(path.join(__dirname, '..', 'proj', 'config.js'), 'utf8');
const cfgRetries = Number((cfg.match(/retries: (\d+)/) || [])[1]);
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--grep', 'rows appear after a fixed wait', '--retries=1'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const report = JSON.parse(fs.readFileSync(path.join(outDir, 'report.json'), 'utf8'));
function walk(suites, acc) {
  for (const s of suites || []) {
    for (const sp of s.specs || []) { acc.push(sp); }
    walk(s.suites, acc);
  }
  return acc;
}
const specs = walk(report.suites, []);
const statuses = [];
let attempts = 0;
for (const s of specs) { for (const t of s.tests) { for (const z of (t.results || [])) { statuses.push(z.status); attempts += 1; } } }
console.log('exit_code=' + run.status);
console.log('config_retries=' + cfgRetries);
console.log('cli_retries=1');
console.log('attempts=' + attempts);
console.log('flaky=' + report.stats.flaky);
console.log('statuses=' + statuses.join(','));
