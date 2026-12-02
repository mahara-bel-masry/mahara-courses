// Recorded slip: a buggy runner that restores the file before running the
// suite, so every mutant looks like it survived.
const { PROJ, MUTANTS, runAll } = require('./mut_lib.cjs');
const sample = MUTANTS.filter((m) => ['m1', 'm3', 'm9'].includes(m.id));
console.log('buggy runner over three mutants:');
for (const x of runAll(PROJ, sample, true)) console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
console.log('failing the runner tested the original file so every mutant survived');
console.log('same mutants after fixing the order:');
for (const x of runAll(PROJ, sample)) console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
console.log('exit 0');
