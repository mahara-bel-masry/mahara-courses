'use strict';
// ترتيب تهيئة الحقول الخاصة والعامة مع static block
const log = [];
class A {
  pub = log.push('pub');
  #priv = log.push('priv');
  constructor() { log.push('ctor'); }
  static { log.push('static'); }
}
console.log(log);
new A();
console.log(log);
class B extends A { #own = log.push('B own'); constructor() { super(); log.push('B ctor'); } }
new B();
console.log(log.slice(4));
