// mr_read: rebuild the report on a scratch copy and read back the triage
// view, one line per surviving mutant that still needs a decision.
const fs = require('fs');
const path = require('path');
const { ALL, copyProj, runAll, writeReport, triage } = require('./p2_lib.cjs');
const dir = copyProj();
const results = runAll(dir, ALL);
writeReport(dir, results);
const text = fs.readFileSync(path.join(dir, 'report_mut.md'), 'utf8');
console.log('report lines read back: ' + text.split('\n').filter(Boolean).length);
for (const r of triage(results)) console.log('triage survivor: ' + r.mut.id + ' ' + r.mut.note);
for (const r of results.filter((x) => x.mut.equivalent)) console.log('set aside as equivalent: ' + r.mut.id);
console.log('every survivor needs a kill, a mark, or a new test');
console.log('exit 0');
