// Full mutation run over the real project: verdict per mutant plus summary.
const { PROJ, MUTANTS, runAll, summaryLines } = require('./mut_lib.cjs');
const results = runAll(PROJ, MUTANTS);
for (const x of results) console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
const s = summaryLines(results);
console.log('mutants ' + s.total + ' killed ' + s.killed + ' survived ' + s.survived + ' errors ' + s.errors);
console.log('score ' + s.raw + ' raw over all mutants');
console.log('score ' + s.fairScore + ' fair without the equivalent one');
console.log('exit 0');
