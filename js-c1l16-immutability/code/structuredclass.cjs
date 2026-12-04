'use strict';
// structuredClone بيحول الـclass لكائن عادي ويضيع الـprototype والحقول الخاصة
class User {
  #secret = 'x';
  name = 'Ali';
  get upper() { return this.name.toUpperCase(); }
  hello() { return 'hi ' + this.name; }
}
const u = new User();
const c = structuredClone(u);
console.log(c, c instanceof User, typeof c.hello);
console.log(Object.getPrototypeOf(c) === Object.prototype, c.upper);
console.log(Object.keys(c));
