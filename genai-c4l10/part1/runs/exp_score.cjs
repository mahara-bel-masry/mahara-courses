// Recorded slip: a score computed over pricing.js alone looked perfect
// while fmt.js had no mutants at all. Widening the catalog drops the mask.
const { MUTANTS, FMT_MUTANTS, copyProj, runAll, summaryLines } = require('./mut_lib.cjs');
const edge = `import { test, expect } from 'vitest';
const { clampQty, discount } = require('../src/pricing');
test('discount is capped at thirty percent', () => {
  expect(discount(100, 50)).toBe(70);
});
test('quantities above twenty clamp to twenty', () => {
  expect(clampQty(50)).toBe(20);
});
`;
const dir = copyProj({ 'tests/edge.test.js': edge });
const pricingOnly = MUTANTS.filter((m) => !m.equivalent);
const s1 = summaryLines(runAll(dir, pricingOnly));
console.log('pricing only: mutants ' + s1.total + ' killed ' + s1.killed + ' score ' + s1.raw);
console.log('failing the score looked healthy while a whole file had no mutants at all');
const s2 = summaryLines(runAll(dir, pricingOnly.concat(FMT_MUTANTS)));
console.log('whole project: mutants ' + s2.total + ' killed ' + s2.killed + ' survived ' + s2.survived + ' score ' + s2.raw);
console.log('exit 0');
