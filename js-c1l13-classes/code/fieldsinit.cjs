'use strict';
// fields على الكائن، وmethods على prototype
class C {
  id = 7;
  tag = () => 'tag' + this.id;
  show() { return 'id' + this.id; }
}
const a = new C(), b = new C();
console.log(Object.keys(a));
console.log(Object.hasOwn(a, 'id'), Object.hasOwn(a, 'show'));
console.log(a.show === b.show, a.tag === b.tag);
console.log(Object.getOwnPropertyNames(C.prototype));
const t = a.tag, s = a.show;
console.log(t());
try { s(); } catch (e) { console.log(e.constructor.name); }
