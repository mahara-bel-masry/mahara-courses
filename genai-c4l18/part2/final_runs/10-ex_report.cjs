const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--grep', 'page opens', '--workers=1'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const p = path.join(outDir, 'report.json');
const size = fs.statSync(p).size;
const report = JSON.parse(fs.readFileSync(p, 'utf8'));
function walk(suites, acc) {
  for (const s of suites || []) {
    for (const sp of s.specs || []) { acc.push(sp); }
    walk(s.suites, acc);
  }
  return acc;
}
const specs = walk(report.suites, []);
const titles = specs.map(function (s) { return s.title; }).join('|');
console.log('exit_code=' + run.status);
console.log('report_bytes_positive=' + (size > 0));
console.log('suites=' + report.suites.length);
console.log('tests=' + specs.length);
console.log('passed=' + report.stats.expected);
console.log('titles=' + titles);
