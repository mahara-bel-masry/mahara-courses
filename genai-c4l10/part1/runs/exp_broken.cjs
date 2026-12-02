// Recorded slip: a mutant that never compiles counted as a kill, which
// inflates the score. The fix separates errors from kills.
const { PROJ, MUTANTS, classify } = require('./mut_lib.cjs');
const broken = { id: 'x1', file: 'src/pricing.js', find: 'return s - Math.round((s * pct) / 100);', replace: 'return s - Math.round((s * pct) / 100', note: 'unbalanced parens' };
const real = classify(PROJ, broken);
const naive = real.r.code !== 0 ? 'killed' : 'survived';
console.log('naive runner: mutant x1 ' + naive);
console.log('failing the broken mutant that never compiled was counted as killed');
console.log('fixed runner: mutant x1 ' + real.verdict);
console.log('exit 0');
