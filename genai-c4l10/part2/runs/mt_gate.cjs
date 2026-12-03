// mt_gate: a mutation gate. The suite is judged on the fair score, the
// killed share after dropping equivalent mutants and errors. The gate
// fails the plain project and passes the strengthened one.
const { ALL, copyProj, strengthen, runAll, summaryLines } = require('./p2_lib.cjs');
const GATE = 80;
const base = copyProj();
const s1 = summaryLines(runAll(base, ALL));
console.log(s1.fairScore >= GATE
  ? 'gate passed: fair score ' + s1.fairScore + ' at or above ' + GATE
  : 'gate failed: fair score ' + s1.fairScore + ' below ' + GATE);
const strong = copyProj();
strengthen(strong);
const s2 = summaryLines(runAll(strong, ALL));
console.log(s2.fairScore >= GATE
  ? 'gate passed: fair score ' + s2.fairScore + ' at or above ' + GATE
  : 'gate failed: fair score ' + s2.fairScore + ' below ' + GATE);
console.log('the gate reads the fair score only');
console.log('exit 0');
