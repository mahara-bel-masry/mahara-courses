'use strict';
// اسم وطول الدالة المربوطة
function greet(a, b, c) {
  return this.n + a + b + c;
}
const once = greet.bind({ n: 1 });
const twice = once.bind(null, 2);
console.log(greet.name, greet.length);
console.log(once.name, once.length);
console.log(twice.name, twice.length);
console.log(Object.hasOwn(once, 'prototype'));
console.log(typeof once.call);
