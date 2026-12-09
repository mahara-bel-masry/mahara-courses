'use strict';
function run(mod) {
  const cases = [
    () => mod.totalPrice([]) === 0,
    () => mod.totalPrice([{ price: 100, qty: 1 }]) === 90,
    () => mod.totalPrice([{ price: 100, qty: 2 }]) === 180,
    () => mod.totalPrice([{ price: 50, qty: 2 }, { price: 25, qty: 2 }]) === 135,
    () => mod.totalPrice([{ price: 0, qty: 3 }]) === 0,
    () => mod.totalPrice([{ price: 9.99, qty: 3 }]) === 26.97,
    () => mod.totalPrice([{ price: 10, qty: 7 }, { price: 3, qty: 1 }]) === 65.7,
    () => mod.labelFor([]) === '0 items',
    () => mod.labelFor([{ price: 1, qty: 1 }, { price: 1, qty: 1 }]) === '2 items'
  ];
  let passed = 0;
  for (const c of cases) {
    try { if (c()) passed = passed + 1; } catch (e) { }
  }
  return { tests: cases.length, passed: passed, failed: cases.length - passed };
}
module.exports = { run };
