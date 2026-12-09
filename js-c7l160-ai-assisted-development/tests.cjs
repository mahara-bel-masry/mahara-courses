'use strict';
function run(mod) {
  const cases = [
    () => mod.total([], 0.1) === 0,
    () => mod.total([{ price: 100, qty: 1 }], 0.1) === 90,
    () => mod.total([{ price: 100, qty: 2 }], 0.1) === 180,
    () => mod.total([{ price: 50, qty: 2 }, { price: 25, qty: 2 }], 0.1) === 135,
    () => mod.total([{ price: 100, qty: 2 }], 0) === 200,
    () => mod.total([{ price: 9.99, qty: 3 }], 0.1) === 26.97,
    () => mod.total([{ price: 100, qty: 2 }], 0.25) === 150,
    () => mod.label([]) === '0 items',
    () => mod.label([{ price: 1, qty: 1 }, { price: 1, qty: 1 }]) === '2 items'
  ];
  let passed = 0;
  for (const c of cases) {
    try { if (c()) passed = passed + 1; } catch (e) { }
  }
  return { tests: cases.length, passed: passed, failed: cases.length - passed };
}
module.exports = { run };
