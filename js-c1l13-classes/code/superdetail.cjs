'use strict';
// super في method وفي static، وقبل super لا this
class A {
  hi() { return 'A'; }
  static make() { return 'make A'; }
}
class B extends A {
  hi() { return super.hi() + 'B'; }
  static make() { return super.make() + ' ثم B'; }
}
console.log(new B().hi(), B.make());
class C extends A {
  constructor() { try { this.x = 1; } catch (e) { console.log(e.constructor.name); } super(); }
}
new C();
class D extends A { constructor() {} }
try { new D(); } catch (e) { console.log(e.constructor.name); }
