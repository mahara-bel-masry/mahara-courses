const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--project=wide', '--grep', 'fixed wait', '--retries=0'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const report = JSON.parse(fs.readFileSync(path.join(outDir, 'report.json'), 'utf8'));
const stats = report.stats;
const out = path.join(outDir, 'out');
const dirs = fs.existsSync(out) ? fs.readdirSync(out) : [];
const zips = [];
for (const d of dirs) {
  const p = path.join(out, d, 'trace.zip');
  if (fs.existsSync(p)) { zips.push(p); }
}

function readEntry(zip, name) {
  const r = spawnSync('python3', ['-c',
    'import sys,zipfile;z=zipfile.ZipFile(sys.argv[1]);sys.stdout.write(z.read(sys.argv[2]).decode("utf-8","replace"))',
    zip, name], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
  return r.stdout || '';
}

function listEntries(zip) {
  const r = spawnSync('python3', ['-c',
    'import sys,zipfile;z=zipfile.ZipFile(sys.argv[1]);sys.stdout.write("\\n".join(z.namelist()))',
    zip], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
  return (r.stdout || '').split('\n').filter(function (x) { return x.trim().length > 0; });
}

let trace = '';
let net = '';
let entries = [];
if (zips.length) {
  entries = listEntries(zips[0]);
  trace = readEntry(zips[0], 'test.trace');
  const netName = entries.filter(function (n) { return n.endsWith('trace.network'); })[0];
  if (netName) { net = readEntry(zips[0], netName); }
}

const plain = trace.replace(/\\u001b\[[0-9;]*m/g, '').replace(/\u001b\[[0-9;]*m/g, '');
let waitMs = '';
for (const line of plain.split('\n')) {
  if (line.indexOf('page.waitForTimeout') >= 0) {
    const obj = JSON.parse(line);
    waitMs = obj.params.timeout;
  }
}
const expected = (plain.match(/Expected: (\d+)/) || [])[1] || '';
const received = (plain.match(/Received: (\d+)/) || [])[1] || '';
const pending = net.split('\n').filter(function (l) { return l.indexOf('"time":-1') >= 0; }).length;

console.log('exit_code=' + run.status);
console.log('tests=' + (stats.expected + stats.unexpected + stats.skipped));
console.log('failed=' + stats.unexpected);
console.log('trace_zips=' + zips.length);
console.log('trace_has_steps=' + (trace.indexOf('page.waitForTimeout') >= 0));
console.log('trace_has_error=' + (trace.indexOf('"type":"error"') >= 0));
console.log('network_has_items=' + (net.indexOf('/items') >= 0));
console.log('network_pending=' + pending);
console.log('wait_ms=' + waitMs);
console.log('expected=' + expected);
console.log('received=' + received);
