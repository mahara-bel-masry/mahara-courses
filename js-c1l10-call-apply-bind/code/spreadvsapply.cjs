'use strict';
// spread بيشيل أغلب احتياج apply
const nums = [5, 1, 8];
console.log(Math.max.apply(null, nums));
console.log(Math.max(...nums));
const big = Array.from({ length: 5 }, (_, i) => i);
console.log(Math.max(...big, 100));
function who(a) {
  return this.tag + a;
}
console.log(who.apply({ tag: 'x' }, ['1']));
console.log(who.call({ tag: 'x' }, ...['1']));
