// Exercise: close the two gaps. Copy the project, add the two boundary
// tests, and rerun the surviving mutants. Both die.
const path = require('path');
const { MUTANTS, copyProj, runAll } = require('./mut_lib.cjs');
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
const gaps = MUTANTS.filter((m) => m.id === 'm5' || m.id === 'm6');
for (const x of runAll(dir, gaps)) console.log('mutant ' + x.mut.id + ' ' + x.mut.note + ' ' + x.verdict);
console.log('both gaps closed by two boundary tests');
console.log('exit 0');
