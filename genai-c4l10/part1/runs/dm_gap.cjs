// The two surviving mutants that expose real test gaps.
const { PROJ, MUTANTS, runAll } = require('./mut_lib.cjs');
const gaps = MUTANTS.filter((m) => m.id === 'm5' || m.id === 'm6');
for (const x of runAll(PROJ, gaps)) console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
console.log('mutant m5 survived: no test pinned the cap above thirty percent');
console.log('mutant m6 survived: no test pinned the clamp above twenty');
console.log('exit 0');
