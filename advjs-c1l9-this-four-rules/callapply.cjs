'use strict';
// النداء الصريح: القيمة اللي بتمررها هي this
function who() {
  return this === undefined ? 'undefined' : this.name;
}
console.log(who.call({ name: 'أحمد' }));
console.log(who.apply({ name: 'بسمة' }));
console.log(who.call(undefined));

function sum(x, y) {
  return this.base + x + y;
}
const ctx = { base: 10 };
console.log(sum.call(ctx, 1, 2));
console.log(sum.apply(ctx, [1, 2]));
