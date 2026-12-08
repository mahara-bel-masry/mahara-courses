const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--grep', 'tagged case'];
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
const tags = specs.length ? (specs[0].tags || []) : [];
console.log('exit_code=' + run.status);
console.log('specs=' + specs.length);
console.log('tags=' + tags.join(','));
console.log('has_smoke=' + (tags.indexOf('smoke') >= 0));
console.log('has_quality=' + (tags.indexOf('quality') >= 0));
