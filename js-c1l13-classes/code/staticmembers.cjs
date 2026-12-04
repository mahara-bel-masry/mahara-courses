'use strict';
// static على الـclass نفسه، وبتتورث
class Base {
  static count = 0;
  static make() { Base.count++; return new this(); }
  hi() { return 'base'; }
}
class Child extends Base {}
const c = Child.make();
console.log(c instanceof Child, Base.count);
console.log(Object.getPrototypeOf(Child) === Base);
console.log(Object.keys(Base), Object.keys(Base.prototype));
console.log(typeof c.make, typeof Child.make);
console.log(Object.hasOwn(Child, 'make'), Object.hasOwn(Child, 'count'));
console.log(Child.count);
