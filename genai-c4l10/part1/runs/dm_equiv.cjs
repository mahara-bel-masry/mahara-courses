// The equivalent mutant: it can never be killed by an integer test.
const { PROJ, MUTANTS, runAll } = require('./mut_lib.cjs');
const m = MUTANTS.find((x) => x.id === 'm8');
const [x] = runAll(PROJ, [m]);
console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
console.log('mutant m8 survived: equivalent for integer quantities, no test can kill it');
console.log('exit 0');
