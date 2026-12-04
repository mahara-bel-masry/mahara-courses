'use strict';
// الحقل الخاص مش خاصية، فلا Proxy ولا descriptor بيلمسوه
class Box {
  #v = 5;
  get() { return this.#v; }
}
const b = new Box();
console.log(Object.getOwnPropertyDescriptor(b, '#v'));
console.log('#v' in b);
const px = new Proxy(b, {});
console.log(b.get());
try { px.get(); } catch (e) { console.log(e.constructor.name); }
console.log(Object.isFrozen(Object.freeze(b)));
