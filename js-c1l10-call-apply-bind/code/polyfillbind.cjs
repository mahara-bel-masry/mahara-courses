'use strict';
// نسخة بسيطة من bind: تفهم الفكرة
function myBind(fn, ctx, ...preset) {
  return function (...later) {
    return fn.apply(ctx, [...preset, ...later]);
  };
}
function add(a, b) {
  return this.base + a + b;
}
const f = myBind(add, { base: 10 }, 1);
console.log(f(2));
console.log(f(5));
const real = add.bind({ base: 10 }, 1);
console.log(real(2) === f(2));
console.log(f.name, real.name);
