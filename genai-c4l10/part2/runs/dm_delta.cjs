// dm_delta: incremental run. Only the files on the changed list get
// mutated; the rest of the catalog sits out.
const { MUTANTS, FMT_MUTANTS, copyProj, runAll, summaryLines } = require('./mut_lib.cjs');
const changed = ['src/pricing.js'];
const list = MUTANTS.concat(FMT_MUTANTS).filter((m) => changed.includes(m.file));
const dir = copyProj();
const results = runAll(dir, list);
const s = summaryLines(results);
console.log('changed files: ' + changed.join(', '));
console.log('ran ' + s.total + ' mutants, skipped ' + (MUTANTS.length + FMT_MUTANTS.length - s.total));
console.log('killed ' + s.killed + ' survived ' + s.survived + ' errors ' + s.errors);
console.log('only mutants over changed files ran');
console.log('exit 0');
