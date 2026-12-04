'use strict';
// الـclass مفتوح، ومفيش privacy ولا abstract بالـsyntax وحده
class Acc {
  constructor() { this._bal = 10; }
  get() { return this._bal; }
}
const a = new Acc();
a._bal = 999;
console.log(a.get());
Acc.prototype.double = function () { return this._bal * 2; };
console.log(a.double());
Acc.prototype.get = function () { return 'غيرتها'; };
console.log(a.get());
console.log(Object.getOwnPropertyDescriptor(Acc, 'prototype').writable);
try { Acc.prototype = {}; } catch (e) { console.log(e.constructor.name); }
