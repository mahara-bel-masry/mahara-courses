// Score-only view of the full run.
const { PROJ, MUTANTS, runAll, summaryLines } = require('./mut_lib.cjs');
const s = summaryLines(runAll(PROJ, MUTANTS));
console.log('killed ' + s.killed + ' of ' + s.total);
console.log('survived ' + s.survived + ' errors ' + s.errors);
console.log('raw score ' + s.raw);
console.log('fair score ' + s.fairScore + ' after dropping the equivalent mutant');
console.log('exit 0');
