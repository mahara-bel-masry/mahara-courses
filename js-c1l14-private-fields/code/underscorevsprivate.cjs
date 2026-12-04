'use strict';
// الشرطة التحتية اتفاق، والـ# حماية حقيقية
class A { constructor() { this._n = 1; } }
class B { #n = 1; }
const a = new A(), b = new B();
a._n = 99;
console.log(a._n, Object.keys(a));
console.log(JSON.stringify(a), JSON.stringify(b));
console.log(Object.keys(b), Reflect.ownKeys(b));
console.log(Object.getOwnPropertyNames(b).length);
console.log(Object.entries(b).length);
