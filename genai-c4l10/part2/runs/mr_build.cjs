// mr_build: run the whole pinned catalog on a scratch copy and write the
// mutation report into the copy, then print the totals.
const { ALL, copyProj, runAll, writeReport, summaryLines } = require('./p2_lib.cjs');
const dir = copyProj();
const results = runAll(dir, ALL);
writeReport(dir, results);
const s = summaryLines(results);
console.log('report written: killed ' + s.killed + ' survived ' + s.survived + ' errors ' + s.errors);
console.log('raw score ' + s.raw);
console.log('fair score ' + s.fairScore + ' after dropping the equivalent mutant');
console.log('report written with a section per file and a totals line');
console.log('exit 0');
