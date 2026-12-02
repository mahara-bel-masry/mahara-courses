// The pinned mutant catalog, one line per mutant.
const { MUTANTS } = require('./mut_lib.cjs');
for (const m of MUTANTS) console.log('mutant ' + m.id + ' ' + m.file + ' ' + m.note + (m.equivalent ? ' (equivalent)' : ''));
console.log('total ' + MUTANTS.length + ' mutants pinned');
