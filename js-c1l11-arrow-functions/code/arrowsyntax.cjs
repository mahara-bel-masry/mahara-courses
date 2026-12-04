'use strict';
// شكل الـarrow: أربع صيغ بنفس الفكرة
const sqA = (n) => n * n;
const sqB = n => n * n;
const sqC = (n) => {
  return n * n;
};
const sum = (a, b) => a + b;
const zero = () => 0;
console.log(sqA(4), sqB(4), sqC(4));
console.log(sum(2, 3), zero());
console.log(sqA.length, sum.length, zero.length);
console.log(typeof sqA, sqA.name, sum.name);
