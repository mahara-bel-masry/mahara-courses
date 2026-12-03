// exp_mark: the mistake. A surviving mutant is marked equivalent on a
// hunch, the score climbs, and the real slip it found is ignored.
const { ALL, copyProj, runAll, summaryLines } = require('./p2_lib.cjs');
const dir = copyProj();
const results = runAll(dir, ALL);
const before = summaryLines(results);
for (const r of results) if (r.mut.id === 'm5') r.mut.equivalent = true;
const after = summaryLines(results);
console.log('failing the mutant was marked equivalent on a hunch and the real slip it found was ignored');
console.log('fair score moved ' + before.fairScore + ' to ' + after.fairScore + ' without a new test');
console.log('exit 0');
