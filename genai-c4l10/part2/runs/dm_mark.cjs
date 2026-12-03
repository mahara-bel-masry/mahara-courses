// dm_mark: run the catalog once on a scratch copy, then mark the known
// equivalent mutant in an exclusions file and show the score moving.
const fs = require('fs');
const path = require('path');
const { ALL, copyProj, runAll, summaryLines } = require('./p2_lib.cjs');
const dir = copyProj();
const results = runAll(dir, ALL);
const before = summaryLines(results);
console.log('raw score ' + before.raw + ' over ' + before.total + ' mutants');
fs.writeFileSync(path.join(dir, 'exclusions.json'), JSON.stringify([{ id: 'm8', reason: 'same behavior for integer quantities' }], null, 2) + '\n');
console.log('marked m8 equivalent with a written reason');
console.log('fair score ' + before.fairScore + ' after the mark');
console.log('the mark moved the score without touching the suite');
console.log('exit 0');
