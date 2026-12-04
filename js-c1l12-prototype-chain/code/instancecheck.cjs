'use strict';
// instanceof بيمشي على السلسلة، وisPrototypeOf بيسأل نفس السؤال
class A {}
class B extends A {}
const b = new B();
console.log(b instanceof B, b instanceof A, b instanceof Object);
console.log(A.prototype.isPrototypeOf(b));
console.log(B.prototype.isPrototypeOf(b));
console.log(Object.prototype.isPrototypeOf(A));
console.log(b instanceof Array);
