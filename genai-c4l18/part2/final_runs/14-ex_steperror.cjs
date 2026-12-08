const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const cli = path.join(__dirname, 'node_modules', '@playwright', 'test', 'cli.js');
const outDir = path.join(__dirname, '..', '.reports');
fs.rmSync(outDir, { recursive: true, force: true });
fs.mkdirSync(outDir, { recursive: true });
const args = [cli, 'test', '-c', '../proj/config.js', '--grep', 'steps never reach nine', '--retries=0', '--trace=on'];
const run = spawnSync(process.execPath, args, { cwd: __dirname, encoding: 'utf8' });
const out = path.join(outDir, 'out');
const dirs = fs.existsSync(out) ? fs.readdirSync(out) : [];
const zips = [];
for (const d of dirs) {
  const p = path.join(out, d, 'trace.zip');
  if (fs.existsSync(p)) { zips.push(p); }
}
let trace = '';
if (zips.length) {
  const r = spawnSync('python3', ['-c',
    'import sys,zipfile;z=zipfile.ZipFile(sys.argv[1]);sys.stdout.write(z.read("test.trace").decode("utf-8","replace"))',
    zips[0]], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 });
  trace = r.stdout || '';
}
console.log('exit_code=' + run.status);
console.log('trace_zips=' + zips.length);
console.log('has_open_step=' + (trace.indexOf('open the page') >= 0));
console.log('has_count_step=' + (trace.indexOf('count the rows') >= 0));
console.log('has_error=' + (trace.indexOf('"type":"error"') >= 0));
console.log('mentions_toHaveCount=' + (trace.indexOf('toHaveCount') >= 0));
console.log('has_error_step=' + (trace.indexOf('count the rows') >= 0 && trace.indexOf('"type":"error"') >= 0));
