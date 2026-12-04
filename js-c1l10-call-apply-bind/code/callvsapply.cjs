'use strict';
// الفرق الوحيد: طريقة تمرير الباقي
function sum(a, b, c) {
  return this.base + a + b + c;
}
const ctx = { base: 100 };
console.log(sum.call(ctx, 1, 2, 3));
console.log(sum.apply(ctx, [1, 2, 3]));
console.log(sum.call(ctx, [1, 2, 3]));
console.log(sum.apply(ctx, [1, 2]));
const spread = [1, 2, 3];
console.log(sum.call(ctx, ...spread));
