'use strict';
// نفس السلوك بـclass وبدالة constructor
class A {
  constructor(n) { this.n = n; }
  hi() { return 'A' + this.n; }
}
function B(n) { this.n = n; }
B.prototype.hi = function () { return 'B' + this.n; };
const a = new A(1);
const b = new B(2);
console.log(a.hi(), b.hi());
console.log(Object.keys(a), Object.keys(b));
console.log(a instanceof A, b instanceof B);
console.log(typeof A, typeof B);
console.log(A.prototype.constructor === A, B.prototype.constructor === B);
console.log(Object.getPrototypeOf(A) === Function.prototype);
