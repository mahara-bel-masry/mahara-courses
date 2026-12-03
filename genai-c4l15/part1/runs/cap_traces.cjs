// cap_traces.cjs - re-capture the three saved production traces from real
// crashes of the shipped shop code, with absolute paths normalized to app/.
const { spawnSync } = require('child_process');
const fs = require('fs');
const ROOT = __dirname;
for (const [entry, log] of [['crash_a', 'err_a'], ['crash_b', 'err_b'], ['crash_c', 'err_c']]) {
  const r = spawnSync(process.execPath, [ROOT + '/proj_web/' + entry + '.js'], { cwd: ROOT, encoding: 'utf8' });
  if (r.status === 0) throw new Error(entry + ' did not crash');
  const norm = r.stderr.split(ROOT).join('app');
  fs.writeFileSync(ROOT + '/logs/' + log + '.log', norm);
}
console.log('exit 0');
