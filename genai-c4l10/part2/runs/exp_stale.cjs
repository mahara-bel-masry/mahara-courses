// exp_stale: the mistake. The report is read from a cache written before
// the gaps were closed, so the fresh kills never show up.
const fs = require('fs');
const path = require('path');
const { ALL, copyProj, strengthen, runAll, writeReport } = require('./p2_lib.cjs');
const dir = copyProj();
writeReport(dir, runAll(dir, ALL));
strengthen(dir);
const cached = fs.readFileSync(path.join(dir, 'report_mut.md'), 'utf8');
console.log('failing the report came from a cached run so the fresh kills never showed up');
for (const line of cached.split('\n')) if (line.startsWith('- ') && line.includes(' survived ')) console.log('cache still says:' + line);
console.log('exit 0');
