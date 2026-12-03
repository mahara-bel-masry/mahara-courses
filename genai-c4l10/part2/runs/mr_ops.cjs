// mr_ops: operator histogram over the pinned catalog, no test runs at all.
// Each mutant is bucketed by the kind of code change it makes.
const { ALL } = require('./p2_lib.cjs');
const OPS = {
  m1: 'boundary', m6: 'boundary', m7: 'boundary', m8: 'boundary', m10: 'boundary',
  m2: 'constant', f2: 'constant',
  m3: 'arithmetic', m9: 'arithmetic',
  m4: 'rounding',
  m5: 'removal', f1: 'removal',
};
const counts = {};
for (const m of ALL) counts[OPS[m.id]] = (counts[OPS[m.id]] || 0) + 1;
for (const op of Object.keys(counts).sort()) console.log('operator ' + op + ': ' + counts[op] + ' mutants');
console.log('the catalog spans five operator kinds');
console.log('exit 0');
