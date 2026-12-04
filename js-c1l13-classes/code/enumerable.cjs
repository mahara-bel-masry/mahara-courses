'use strict';
// methods الـclass مش بتتعد، وmethods الدالة بتتعد
class K {
  m() {}
  n() {}
}
function F() {}
F.prototype.m = function () {};
F.prototype.n = function () {};
const k = new K();
const f = new F();
const ik = []; for (const key in k) ik.push(key);
const inF = []; for (const key in f) inF.push(key);
console.log(ik, inF);
console.log(Object.keys(K.prototype), Object.keys(F.prototype));
console.log(Object.getOwnPropertyNames(K.prototype));
const d = Object.getOwnPropertyDescriptor(K.prototype, 'm');
console.log(d.enumerable, d.writable, d.configurable);
