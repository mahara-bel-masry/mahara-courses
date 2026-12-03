// exp_gate: the mistake. The gate reads the raw score, which counts the
// equivalent mutant, so a suite that kills every fair mutant is rejected.
const { ALL, copyProj, strengthen, runAll, summaryLines } = require('./p2_lib.cjs');
const GATE = 95;
const strong = copyProj();
strengthen(strong);
const s = summaryLines(runAll(strong, ALL));
console.log('failing the gate counted the equivalent mutant in the score so a clean suite was rejected');
console.log('gate failed: raw score ' + s.raw + ' below ' + GATE);
console.log('fair score would be ' + s.fairScore);
console.log('exit 0');
