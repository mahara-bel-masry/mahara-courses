'use strict';
function grow(base, rate, months) {
  let v = base;
  const steps = [];
  for (let m = 0; m < months; m += 1) {
    v = Math.round(v * (1 + rate) * 100) / 100;
    steps.push(v);
  }
  return steps;
}
module.exports = { grow };
