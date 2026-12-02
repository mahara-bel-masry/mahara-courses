// Show one mutant as a before/after pair.
const { MUTANTS } = require('./mut_lib.cjs');
const m = MUTANTS.find((x) => x.id === 'm4');
console.log('mutant ' + m.id + ' ' + m.note);
console.log('before ' + m.find);
console.log('after ' + (m.replace === '' ? '(line removed)' : m.replace));
